/**
 * blueprint-file — short-lived signed URLs for the Industry Blueprints'
 * business-plan files in Cloudflare R2 (docs/prd/industry-blueprints §2 step 2,
 * §8). It replaces toolkit-file with the same plumbing. The bucket is private
 * (dg-books-public, prefix blueprints/); this function hands out URLs, never
 * bytes.
 *
 *   read   { code, version? }  anyone the rows' RLS lets see the version
 *          (an attested version of a published blueprint, or anything for the
 *          admin): a GET URL for one hour with Content-Disposition attachment,
 *          for the asked version, else the blueprint's current_version, else
 *          the latest. 404 when RLS hides the blueprint or the version, or the
 *          version has no plan file.
 *   upload { code, version, filename, contentType, size }  admin: a PUT URL
 *          for ten minutes and the key to store as the version row's
 *          xlsx_r2_path. The key is new for every version; a key that already
 *          holds an object is refused (409), so no upload overwrites a
 *          published file.
 *
 * Authorisation as book-file (config.toml): verify_jwt = true, and every check
 * again here from the caller's own token. Rows are read through PostgREST WITH
 * THAT TOKEN, so RLS decides what a reader may download; the admin check reads
 * the caller's own public.user_roles row. No service-role client. The R2
 * credentials are the Edge Function secrets book-file already uses
 * (R2_ACCOUNT_ID, R2_BUCKET, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY), never
 * logged; without all four every action answers 503 not_configured.
 */

import { r2Configured, r2FromEnv, signR2 } from '../_shared/r2.ts';
import {
  READ_TTL_SECONDS,
  WRITE_TTL_SECONDS,
  XLSX_TYPE,
  attachment,
  isJwt,
  objectKey,
  parseRequest,
  pickVersion,
  type VersionRow,
} from './rules.ts';

const SUPABASE_URL = Deno.env.get('SUPABASE_URL') ?? '';

/** The project's public key, on `apikey` only; see link-preview/index.ts. */
function publicApiKey(): string {
  try {
    const keys = JSON.parse(Deno.env.get('SUPABASE_PUBLISHABLE_KEYS') ?? '{}');
    if (typeof keys?.default === 'string' && keys.default) return keys.default;
  } catch {
    // fall through to the legacy key
  }
  return Deno.env.get('SUPABASE_ANON_KEY') ?? '';
}
const API_KEY = publicApiKey();

const R2 = r2FromEnv((name) => Deno.env.get(name));

const CORS = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type',
  'Access-Control-Allow-Methods': 'POST, OPTIONS',
};

function json(status: number, body: unknown): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: { ...CORS, 'Content-Type': 'application/json', 'Cache-Control': 'no-store' },
  });
}

/** Headers that make PostgREST and Auth act as the caller: their JWT, or anon. */
const asCaller = (token: string | undefined): Record<string, string> =>
  token && isJwt(token) ? { apikey: API_KEY, Authorization: `Bearer ${token}` } : { apikey: API_KEY };

type Caller = 'admin' | 'not_admin' | 'no_user' | 'error';

async function callerRole(token: string | undefined): Promise<Caller> {
  if (!token || !isJwt(token)) return 'no_user';
  const headers = asCaller(token);
  const userRes = await fetch(`${SUPABASE_URL}/auth/v1/user`, { headers });
  if (!userRes.ok) {
    await userRes.body?.cancel();
    return 'no_user';
  }
  const user = await userRes.json().catch(() => null);
  const id = typeof user?.id === 'string' ? user.id : '';
  if (!id) return 'no_user';
  const rolesRes = await fetch(
    `${SUPABASE_URL}/rest/v1/user_roles?select=role&role=eq.admin&user_id=eq.${encodeURIComponent(id)}`,
    { headers: { ...headers, Accept: 'application/json' } },
  );
  if (!rolesRes.ok) {
    await rolesRes.body?.cancel();
    return 'error';
  }
  const rows = await rolesRes.json().catch(() => null);
  return Array.isArray(rows) && rows.length > 0 ? 'admin' : 'not_admin';
}

interface Found {
  current: string | null;
  versions: VersionRow[];
}

/** The blueprint's current_version and the versions RLS lets this caller see, or null when it sees no such blueprint. */
async function findVersions(token: string | undefined, code: string): Promise<Found | null | 'error'> {
  const res = await fetch(
    `${SUPABASE_URL}/rest/v1/blueprints?select=code,current_version,blueprint_versions(version,xlsx_r2_path,published_at)&code=eq.${encodeURIComponent(code)}&limit=1`,
    { headers: { ...asCaller(token), Accept: 'application/json' } },
  );
  if (!res.ok) {
    await res.body?.cancel();
    return 'error';
  }
  const rows = await res.json().catch(() => null);
  const row = Array.isArray(rows)
    ? (rows[0] as { current_version?: string | null; blueprint_versions?: VersionRow[] } | undefined)
    : undefined;
  return row ? { current: row.current_version ?? null, versions: row.blueprint_versions ?? [] } : null;
}

const log = (fields: Record<string, unknown>) => console.log(JSON.stringify({ event: 'blueprint-file', ...fields }));

Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: CORS });
  if (req.method !== 'POST') return json(405, { ok: false, reason: 'method_not_allowed', message: 'Use POST.' });
  if (!r2Configured(R2)) return json(503, { ok: false, reason: 'not_configured', message: 'Blueprint files are not set up yet.' });

  if (Number(req.headers.get('content-length') ?? '0') > 4096) {
    return json(413, { ok: false, reason: 'bad_request', message: 'Request too large.' });
  }
  const parsed = parseRequest(await req.json().catch(() => null));
  if (!parsed.ok) return json(400, { ok: false, reason: 'bad_request', message: parsed.message });
  const r = parsed.req;
  const token = /^Bearer\s+(\S+)$/i.exec(req.headers.get('Authorization') ?? '')?.[1];

  try {
    if (r.action === 'read') {
      const found = await findVersions(token, r.code);
      if (found === 'error') return json(503, { ok: false, reason: 'lookup_failed', message: 'Could not look the blueprint up. Try again.' });
      const v = found ? pickVersion(found.versions, r.version, found.current) : null;
      if (!v || !v.xlsx_r2_path) return json(404, { ok: false, reason: 'not_found' });
      const url = await signR2(R2, 'GET', v.xlsx_r2_path, READ_TTL_SECONDS, {
        'response-content-type': XLSX_TYPE,
        'response-content-disposition': attachment(v.xlsx_r2_path),
      });
      log({ action: 'read', latest: r.version === null });
      return json(200, { ok: true, url, version: v.version, filename: v.xlsx_r2_path.split('/').pop(), expiresIn: READ_TTL_SECONDS });
    }

    const caller = await callerRole(token);
    if (caller === 'no_user') return json(401, { ok: false, reason: 'unauthorized', message: 'Sign in first.' });
    if (caller === 'not_admin') return json(403, { ok: false, reason: 'forbidden', message: 'Only the site owner can upload blueprint files.' });
    if (caller === 'error') return json(503, { ok: false, reason: 'auth_check_failed', message: 'Could not confirm who is asking. Try again.' });

    const key = objectKey(r.code, r.version);
    const head = await fetch(await signR2(R2, 'HEAD', key, 60), { method: 'HEAD' });
    await head.body?.cancel();
    if (head.ok) return json(409, { ok: false, reason: 'exists', message: `Version ${r.version} already has a file; add a new version.` });
    if (head.status !== 404) return json(502, { ok: false, reason: 'storage_failed', message: 'Could not check the bucket. Try again.' });
    const url = await signR2(R2, 'PUT', key, WRITE_TTL_SECONDS);
    log({ action: 'upload', size: r.size });
    return json(200, { ok: true, key, url, contentType: XLSX_TYPE, expiresIn: WRITE_TTL_SECONDS });
  } catch (e) {
    log({ action: r.action, error: e instanceof Error ? e.name : 'unknown' });
    return json(500, { ok: false, reason: 'internal', message: 'Something went wrong. Try again.' });
  }
});
