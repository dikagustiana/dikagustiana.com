/**
 * blueprint-file's rules, with no I/O: what a request may ask, the object key a
 * version's business plan is stored at, and the headers a download carries.
 * index.ts is auth and wiring; tests/unit/blueprintFile.test.ts covers this file.
 *
 * A version's plan lives at blueprints/<code>/<version>/<code>-v<version>.xlsx
 * in dg-books-public (the Toolkits key pattern, renamed: docs/prd/
 * industry-blueprints §2 step 2), so the name a reader saves names the
 * blueprint and the version: "PRD-06-v1.0.xlsx". The key shape is the one
 * blueprint_versions_path_shape checks (20261216120000_industry_blueprints.sql).
 */

export const FILE_MAX_BYTES = 25 * 1024 * 1024;
export const READ_TTL_SECONDS = 60 * 60;
export const WRITE_TTL_SECONDS = 10 * 60;

export const XLSX_TYPE = 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet';

/** PRD-06, OPS-40: as blueprints_code_shape. */
export const CODE_SHAPE = /^(PRD|OPS)-[0-9]{2}$/;
/** MAJOR.MINOR or MAJOR.MINOR.PATCH, as blueprint_versions_version_shape. */
export const VERSION_SHAPE = /^[0-9]+\.[0-9]+(\.[0-9]+)?$/;

export type Request =
  | { action: 'read'; code: string; version: string | null }
  | { action: 'upload'; code: string; version: string; size: number };

export type Parsed = { ok: true; req: Request } | { ok: false; message: string };

const str = (v: unknown) => (typeof v === 'string' ? v : '');

export function parseRequest(body: unknown): Parsed {
  const b = (body && typeof body === 'object' ? body : {}) as Record<string, unknown>;
  const action = str(b.action);
  const code = str(b.code);
  if (action === 'read') {
    if (!CODE_SHAPE.test(code)) return { ok: false, message: 'A blueprint code (PRD-06, OPS-40) is needed.' };
    const version = b.version == null || b.version === '' ? null : str(b.version);
    if (version !== null && !VERSION_SHAPE.test(version)) return { ok: false, message: 'Not a version.' };
    return { ok: true, req: { action, code, version } };
  }
  if (action === 'upload') {
    const version = str(b.version);
    const filename = str(b.filename);
    const contentType = str(b.contentType);
    const size = typeof b.size === 'number' ? b.size : NaN;
    if (!CODE_SHAPE.test(code)) return { ok: false, message: 'A blueprint code (PRD-06, OPS-40) is needed.' };
    if (!VERSION_SHAPE.test(version)) return { ok: false, message: 'The version is MAJOR.MINOR or MAJOR.MINOR.PATCH.' };
    if (!/\.xlsx$/i.test(filename)) return { ok: false, message: 'An .xlsx file.' };
    if (contentType && contentType !== XLSX_TYPE) return { ok: false, message: 'The file type does not match its name.' };
    if (!Number.isFinite(size) || size <= 0) return { ok: false, message: 'The file is empty.' };
    if (size > FILE_MAX_BYTES) return { ok: false, message: 'At most 25 MB.' };
    return { ok: true, req: { action, code, version, size } };
  }
  return { ok: false, message: 'action must be read or upload.' };
}

export const fileName = (code: string, version: string) => `${code}-v${version}.xlsx`;

/** blueprints/<code>/<version>/<code>-v<version>.xlsx */
export const objectKey = (code: string, version: string) => `blueprints/${code}/${version}/${fileName(code, version)}`;

export interface VersionRow {
  version: string;
  xlsx_r2_path: string | null;
  published_at: string;
}

/**
 * The asked version; with none asked, the blueprint's current_version, or the latest published when it has
 * none (or names a version RLS does not show). Null when there is no such version; the caller answers 404,
 * as it does for a version with no plan file.
 */
export function pickVersion(rows: VersionRow[], version: string | null, current: string | null = null): VersionRow | null {
  if (version) return rows.find((r) => r.version === version) ?? null;
  const cur = current ? rows.find((r) => r.version === current) : undefined;
  if (cur) return cur;
  return [...rows].sort((a, b) => (a.published_at < b.published_at ? 1 : a.published_at > b.published_at ? -1 : 0))[0] ?? null;
}

/** Content-Disposition: attachment, with an ASCII name (the keys are ASCII already). */
export const attachment = (key: string) => `attachment; filename="${key.split('/').pop()!.replace(/["\\]/g, '')}"`;

/** A token PostgREST and Auth will take as a Bearer: a JWT (three base64url parts), never an API key. */
export const isJwt = (token: string) => /^[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]*$/.test(token);
