/**
 * The blueprint-file edge function's pure parts, offline (supabase/functions/blueprint-file), the shared R2
 * signer it uses with book-file (supabase/functions/_shared/r2.ts), and the site's side of it
 * (src/lib/blueprintFile.ts): requests, object keys, which version a link opens, the attachment header, and
 * how the client asks. Supabase is mocked at the client module: nothing here reaches a network.
 */
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';

const { invokeMock } = vi.hoisted(() => ({ invokeMock: vi.fn() }));
vi.mock('@/integrations/supabase/client', () => ({
  supabase: { functions: { invoke: (...a: unknown[]) => invokeMock(...a) } },
}));

import { presign, r2Configured, r2FromEnv, signR2 } from '../../supabase/functions/_shared/r2';
import {
  CODE_SHAPE,
  FILE_MAX_BYTES,
  XLSX_TYPE,
  attachment,
  fileName,
  objectKey,
  parseRequest,
  pickVersion,
} from '../../supabase/functions/blueprint-file/rules';
import { DOWNLOAD_FALLBACK_MESSAGE, signedBlueprintUrl, uploadBlueprintFile } from '@/lib/blueprintFile';

/** blueprint_versions_path_shape, 20261216120000_industry_blueprints.sql. */
const DB_PATH_SHAPE = /^blueprints\/(PRD|OPS)-[0-9]{2}\/[0-9]+\.[0-9]+(\.[0-9]+)?\/[A-Za-z0-9_.-]{1,120}\.xlsx$/;

describe('the shared R2 signer', () => {
  const env: Record<string, string> = { R2_ACCOUNT_ID: 'acct', R2_BUCKET: 'dg-books-public', R2_ACCESS_KEY_ID: 'AKID', R2_SECRET_ACCESS_KEY: 'SECRET' };
  const r2 = r2FromEnv((k) => env[k]);

  it('reads the four secrets and is configured only with all four', () => {
    expect(r2).toEqual({ account: 'acct', bucket: 'dg-books-public', keyId: 'AKID', secret: 'SECRET' });
    expect(r2Configured(r2)).toBe(true);
    expect(r2Configured(r2FromEnv((k) => (k === 'R2_BUCKET' ? undefined : env[k])))).toBe(false);
  });

  it('signs path-style against the account host, exactly as presign does', async () => {
    const now = new Date('2026-12-16T00:00:00Z');
    const key = objectKey('PRD-06', '1.0');
    const viaR2 = await signR2(r2, 'GET', key, 3600, { 'response-content-disposition': attachment(key) }, now);
    const direct = await presign({
      method: 'GET', host: 'acct.r2.cloudflarestorage.com', path: `/dg-books-public/${key}`, region: 'auto', service: 's3',
      accessKeyId: 'AKID', secretAccessKey: 'SECRET', expires: 3600, now, query: { 'response-content-disposition': attachment(key) },
    });
    expect(viaR2).toBe(direct);
    expect(new URL(viaR2).searchParams.get('response-content-disposition')).toBe('attachment; filename="PRD-06-v1.0.xlsx"');
  });
});

describe('blueprint-file requests', () => {
  it('reads by code, the current version unless one is asked for', () => {
    expect(parseRequest({ action: 'read', code: 'PRD-06' })).toEqual({ ok: true, req: { action: 'read', code: 'PRD-06', version: null } });
    expect(parseRequest({ action: 'read', code: 'OPS-40', version: '1.0' })).toMatchObject({ ok: true, req: { code: 'OPS-40', version: '1.0' } });
    expect(parseRequest({ action: 'read', code: 'PRD-06', version: '../x' }).ok).toBe(false);
    expect(parseRequest({ action: 'read', code: 'prd-06' }).ok).toBe(false);
    expect(parseRequest({ action: 'read', code: 'PRD-6' }).ok).toBe(false);
    expect(parseRequest({ action: 'read', code: '../etc' }).ok).toBe(false);
    expect(parseRequest({ action: 'read', slug: 'driver-tree' }).ok).toBe(false);
    expect(parseRequest(null).ok).toBe(false);
    expect(parseRequest({ action: 'remove', code: 'PRD-06' }).ok).toBe(false);
  });

  it('takes an .xlsx upload up to 25 MB under a MAJOR.MINOR[.PATCH] version', () => {
    const ok = { action: 'upload', code: 'PRD-06', version: '1.2', filename: 'Plan PRD-06.XLSX', contentType: XLSX_TYPE, size: 10 };
    expect(parseRequest(ok)).toEqual({ ok: true, req: { action: 'upload', code: 'PRD-06', version: '1.2', size: 10 } });
    expect(parseRequest({ ...ok, version: '1.2.3' }).ok).toBe(true);
    expect(parseRequest({ ...ok, version: 'v1' }).ok).toBe(false);
    expect(parseRequest({ ...ok, code: 'XYZ-06' }).ok).toBe(false);
    expect(parseRequest({ ...ok, filename: 'x.xls' }).ok).toBe(false);
    expect(parseRequest({ ...ok, contentType: 'application/pdf' }).ok).toBe(false);
    expect(parseRequest({ ...ok, size: 0 }).ok).toBe(false);
    expect(parseRequest({ ...ok, size: FILE_MAX_BYTES }).ok).toBe(true);
    expect(parseRequest({ ...ok, size: FILE_MAX_BYTES + 1 }).ok).toBe(false);
  });

  it('stores each version at its own key under blueprints/<code>/<version>/, named for the download', () => {
    expect(fileName('PRD-06', '1.2')).toBe('PRD-06-v1.2.xlsx');
    expect(objectKey('PRD-06', '1.2')).toBe('blueprints/PRD-06/1.2/PRD-06-v1.2.xlsx');
    expect(objectKey('PRD-06', '1.3')).not.toBe(objectKey('PRD-06', '1.2'));
    for (const [code, v] of [['PRD-06', '1.0'], ['OPS-56', '12.3.4']]) {
      // The table's path shape, and the guard's prefix rule (blueprint_versions_path_matches).
      expect(objectKey(code, v)).toMatch(DB_PATH_SHAPE);
      expect(objectKey(code, v).startsWith(`blueprints/${code}/${v}/`)).toBe(true);
    }
    expect(CODE_SHAPE.test('OPS-40')).toBe(true);
  });

  it('opens the asked version, else the current one, else the latest', () => {
    const rows = [
      { version: '1.0', xlsx_r2_path: objectKey('PRD-06', '1.0'), published_at: '2026-12-16T01:00:00+00:00' },
      { version: '2.0', xlsx_r2_path: null, published_at: '2026-12-16T03:00:00+00:00' },
      { version: '1.1', xlsx_r2_path: objectKey('PRD-06', '1.1'), published_at: '2026-12-16T02:00:00+00:00' },
    ];
    expect(pickVersion(rows, '1.0')?.xlsx_r2_path).toBe('blueprints/PRD-06/1.0/PRD-06-v1.0.xlsx');
    expect(pickVersion(rows, null, '1.1')?.version).toBe('1.1');
    expect(pickVersion(rows, null)?.version).toBe('2.0');
    // A current_version RLS does not show falls back to the latest it does.
    expect(pickVersion(rows, null, '9.9')?.version).toBe('2.0');
    // The latest has no plan file: index.ts answers 404 for it rather than another version's file.
    expect(pickVersion(rows, null)?.xlsx_r2_path).toBeNull();
    expect(pickVersion(rows, '3.0')).toBeNull();
    expect(pickVersion([], null)).toBeNull();
  });
});

describe('src/lib/blueprintFile', () => {
  beforeEach(() => {
    invokeMock.mockReset();
  });
  afterEach(() => vi.unstubAllGlobals());

  it('asks blueprint-file for the named version by code', async () => {
    invokeMock.mockResolvedValue({ data: { ok: true, url: 'https://r2.example/x', filename: 'PRD-06-v1.0.xlsx' }, error: null });
    expect(await signedBlueprintUrl('PRD-06', '1.0')).toEqual({ ok: true, url: 'https://r2.example/x', filename: 'PRD-06-v1.0.xlsx' });
    expect(invokeMock).toHaveBeenCalledWith('blueprint-file', { body: { action: 'read', code: 'PRD-06', version: '1.0' } });
  });

  it('says so when the version has no file or RLS hides it', async () => {
    invokeMock.mockResolvedValue({ data: null, error: { context: new Response(JSON.stringify({ ok: false, reason: 'not_found' }), { status: 404 }) } });
    expect(await signedBlueprintUrl('PRD-06')).toEqual({ ok: false, message: 'This version has no file to download.' });
  });

  it('never throws when the function cannot be reached', async () => {
    invokeMock.mockImplementation(() => {
      throw new Error('offline');
    });
    const r = await signedBlueprintUrl('PRD-06');
    expect(r).toEqual({ ok: false, message: DOWNLOAD_FALLBACK_MESSAGE });
  });

  it('uploads with a signed PUT and returns the key for xlsx_r2_path', async () => {
    const key = objectKey('PRD-06', '1.0');
    invokeMock.mockResolvedValue({ data: { ok: true, url: 'https://r2.example/put', key }, error: null });
    const fetchMock = vi.fn().mockResolvedValue(new Response(null, { status: 200 }));
    vi.stubGlobal('fetch', fetchMock);
    const file = new File(['x'], 'plan.xlsx', { type: XLSX_TYPE });
    expect(await uploadBlueprintFile('PRD-06', '1.0', file)).toBe(key);
    expect(invokeMock).toHaveBeenCalledWith('blueprint-file', {
      body: { action: 'upload', code: 'PRD-06', version: '1.0', filename: 'plan.xlsx', contentType: XLSX_TYPE, size: 1 },
    });
    expect(fetchMock).toHaveBeenCalledWith('https://r2.example/put', expect.objectContaining({ method: 'PUT', body: file }));
  });

  it("shows the function's own refusal when an upload is refused (409: the key exists)", async () => {
    invokeMock.mockResolvedValue({
      data: null,
      error: { context: new Response(JSON.stringify({ ok: false, reason: 'exists', message: 'Version 1.0 already has a file; add a new version.' }), { status: 409 }) },
    });
    await expect(uploadBlueprintFile('PRD-06', '1.0', new File(['x'], 'p.xlsx'))).rejects.toThrow('Version 1.0 already has a file; add a new version.');
  });
});
