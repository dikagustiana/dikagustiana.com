/**
 * Industry Blueprints, database side (docs/prd/industry-blueprints §8): what readers are shown (published
 * blueprints, attested versions), the admin page (index entries merged with rows, Register, statuses), the
 * add-version form whose Add waits for both attestations and records the content's SHA-256, the publish
 * controls showing the server's refusal in a sentence, and the module page's "Blueprint:" line. Supabase and
 * the content registry are mocked at their modules: nothing here reaches a network or the build's JSON.
 */
import { createHash } from 'node:crypto';
import type { ReactNode } from 'react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { render, renderHook, screen, waitFor, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter } from 'react-router-dom';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { makeQueryResult } from './helpers/renderWithProviders';
import type { IndexEntry } from '@/lib/blueprints/content';

const { fromMock, invokeMock, registry } = vi.hoisted(() => ({
  fromMock: vi.fn(),
  invokeMock: vi.fn(),
  registry: { entries: [] as IndexEntry[], content: new Map<string, unknown>() },
}));
vi.mock('@/integrations/supabase/client', () => ({
  supabase: {
    from: (...a: unknown[]) => fromMock(...a),
    functions: { invoke: (...a: unknown[]) => invokeMock(...a) },
  },
}));
vi.mock('@/lib/blueprints/registry', () => ({
  indexEntries: () => registry.entries,
  entryOf: (code: string) => registry.entries.find((e) => e.code === code),
  hasContent: (code: string) => registry.content.has(code),
  loadBlueprint: async (code: string) => registry.content.get(code) ?? null,
  hasPlan: () => false,
}));
vi.mock('@/components/layouts/PageLayout', () => ({ PageLayout: ({ children }: { children: ReactNode }) => <div>{children}</div> }));
vi.mock('@/components/SEO', () => ({ SEO: () => null }));
vi.mock('@/hooks/queries/useFinance', () => ({
  useFinanceSectionBySlug: () => ({ data: { title: 'Financial Analytics' }, isLoading: false }),
  useFinanceModuleBySlug: () => ({
    data: { id: 'm7', slug: 't4-m07', title: 'Driver-Based Forecasting and Business Model Mapping', thesis: null, sort_order: 7, framing_content: null, module_meta: null },
    isLoading: false,
  }),
  useEssaysByModuleId: () => ({ data: [], isLoading: false, isError: false, refetch: vi.fn() }),
}));
vi.mock('@/contexts/AuthContext', () => ({ useAuth: () => ({ isAdmin: false }) }));

import AdminBlueprints, { CONTENT_NOTE } from '@/pages/AdminBlueprints';
import FinanceModulePage from '@/pages/FinanceModulePage';
import { AddVersionForm } from '@/components/blueprints/admin/AddVersionForm';
import { PublishControls } from '@/components/blueprints/admin/PublishControls';
import { mergeIndex } from '@/components/blueprints/admin/mergeIndex';
import {
  CHECK_LABELS,
  NO_CONTENT_MESSAGE,
  contentSha256,
  forReaders,
  moduleBlueprintsFor,
  refusalMessage,
  usePublishedBlueprints,
  versionErrors,
  type BlueprintRow,
  type BlueprintVersion,
} from '@/hooks/queries/useBlueprints';

// ── Fixtures ─────────────────────────────────────────────────────────────────

const BOTH = { no_client_data: true, verify_financial_model: true };

const version = (v: string, at: string, checks: Partial<typeof BOTH> = BOTH, path: string | null = null): BlueprintVersion => ({
  id: `id-${v}`,
  code: 'PRD-06',
  version: v,
  content_sha256: 'a'.repeat(64),
  xlsx_r2_path: path,
  changelog: null,
  checks,
  published_at: at,
});

const ROW: BlueprintRow = {
  code: 'PRD-06',
  name_id: 'Peternakan ayam pedaging',
  name_en: 'Broiler farming',
  group: 'Produksi',
  stage_count: 6,
  idx_ic_codes: [],
  process_status: 'ready',
  plan_status: 'segera',
  contribution_status: 'segera',
  published: true,
  current_version: '1.0',
  created_at: '2026-12-16T00:00:00Z',
  updated_at: '2026-12-16T00:00:00Z',
  blueprint_versions: [
    version('1.0', '2026-12-16T01:00:00Z', BOTH, 'blueprints/PRD-06/1.0/PRD-06-v1.0.xlsx'),
    version('1.1', '2026-12-16T02:00:00Z', { no_client_data: true }),
  ],
  blueprint_modules: [{ module_id: 'm7' }],
};

const ENTRY_06: IndexEntry = {
  code: 'PRD-06', nameId: 'Peternakan ayam pedaging', nameEn: 'Broiler farming', group: 'Produksi', stageCount: 6, root: null, drivers: [],
};
const ENTRY_40: IndexEntry = {
  code: 'OPS-40', nameId: 'Angkutan truk', nameEn: 'Trucking', group: 'Logistik', stageCount: 5, root: null, drivers: [],
};

/** A Supabase query builder that records every call made on it. */
function table(data: unknown, error: unknown = null) {
  const b = makeQueryResult(data, error) as Record<string, unknown>;
  const calls: [string, unknown[]][] = [];
  for (const m of ['select', 'insert', 'update', 'upsert', 'delete', 'eq', 'in', 'order', 'single', 'maybeSingle']) {
    b[m] = (...a: unknown[]) => {
      calls.push([m, a]);
      return b;
    };
  }
  return Object.assign(b, { calls });
}
const callOf = (t: ReturnType<typeof table>, m: string) => t.calls.find(([name]) => name === m)?.[1];

const client = () => new QueryClient({ defaultOptions: { queries: { retry: false }, mutations: { retry: false } } });
const wrap = (ui: ReactNode, route = '/') =>
  render(
    <QueryClientProvider client={client()}>
      <MemoryRouter initialEntries={[route]}>{ui}</MemoryRouter>
    </QueryClientProvider>,
  );

const xlsx = (size = 1) =>
  new File([new Uint8Array(size)], 'plan.xlsx', { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' });

beforeEach(() => {
  fromMock.mockReset();
  invokeMock.mockReset();
  registry.entries = [];
  registry.content = new Map();
});
afterEach(() => {
  vi.unstubAllGlobals();
});

// ── What readers are shown ──────────────────────────────────────────────────────

describe('what readers are shown', () => {
  it('keeps published blueprints only, and their attested versions newest first', () => {
    const rows = [
      { ...ROW, blueprint_versions: [...ROW.blueprint_versions, version('2.0', '2026-12-16T03:00:00Z')] },
      { ...ROW, code: 'OPS-40', published: false },
    ];
    const shown = forReaders(rows);
    expect(shown.map((b) => b.code)).toEqual(['PRD-06']);
    // 1.1 lacks verify_financial_model; the string "true" would not count either.
    expect(shown[0].blueprint_versions.map((v) => v.version)).toEqual(['2.0', '1.0']);
    expect(forReaders([{ ...ROW, blueprint_versions: [version('1.0', 'x', { no_client_data: 'true' as unknown as boolean, verify_financial_model: true })] }])[0].blueprint_versions).toEqual([]);
    expect(forReaders(null)).toEqual([]);
  });

  it("the module line takes published blueprints linked to that module, in code order", () => {
    const rows = [
      { code: 'PRD-26', name_id: 'B', name_en: '', published: true, current_version: '1.0', blueprint_modules: [{ module_id: 'm7' }] },
      { code: 'PRD-06', name_id: 'A', name_en: '', published: true, current_version: '1.0', blueprint_modules: [{ module_id: 'm7' }, { module_id: 'm8' }] },
      { code: 'OPS-40', name_id: 'Draft', name_en: '', published: false, current_version: null, blueprint_modules: [{ module_id: 'm7' }] },
      { code: 'OPS-41', name_id: 'Other module', name_en: '', published: true, current_version: '1.0', blueprint_modules: [{ module_id: 'm8' }] },
    ];
    expect(moduleBlueprintsFor(rows, 'm7').map((b) => b.code)).toEqual(['PRD-06', 'PRD-26']);
  });

  it('usePublishedBlueprints asks for published rows, and a failed read is an error state, not a throw', async () => {
    const t = table([ROW]);
    fromMock.mockImplementation(() => t);
    const wrapper = ({ children }: { children: ReactNode }) => <QueryClientProvider client={client()}>{children}</QueryClientProvider>;
    const ok = renderHook(() => usePublishedBlueprints(), { wrapper });
    await waitFor(() => expect(ok.result.current.isSuccess).toBe(true));
    expect(fromMock).toHaveBeenCalledWith('blueprints');
    expect(callOf(t, 'eq')).toEqual(['published', true]);
    expect(ok.result.current.data?.[0].blueprint_versions.map((v) => v.version)).toEqual(['1.0']);

    fromMock.mockImplementation(() => makeQueryResult(null, { message: 'relation "public.blueprints" does not exist' }));
    const failed = renderHook(() => usePublishedBlueprints(), { wrapper });
    await waitFor(() => expect(failed.result.current.isError).toBe(true));
    expect(failed.result.current.data).toBeUndefined();
  });
});

// ── The admin page ──────────────────────────────────────────────────────────────

describe('/admin/blueprints', () => {
  it('merges the content index with the registered rows', () => {
    const lines = mergeIndex([ENTRY_06, ENTRY_40], [ROW, { ...ROW, code: 'OPS-99' }]);
    expect(lines.map((l) => [l.code, !!l.entry, !!l.row])).toEqual([
      ['PRD-06', true, true],
      ['OPS-40', true, false],
      ['OPS-99', false, true],
    ]);
    expect(mergeIndex([], [])).toEqual([]);
  });

  it('lists every index entry with its row: statuses, published, version, and Register for an unregistered code', async () => {
    registry.entries = [ENTRY_06, ENTRY_40];
    const blueprints = table([ROW]);
    fromMock.mockImplementation((t: string) => (t === 'blueprints' ? blueprints : table([])));
    wrap(<AdminBlueprints />);
    expect(screen.getByText(CONTENT_NOTE)).toBeInTheDocument();
    const prd = (await screen.findByText('PRD-06')).closest('tr')!;
    expect(within(prd).getByText('Registered')).toBeInTheDocument();
    expect(within(prd).getByText('Published')).toBeInTheDocument();
    expect(within(prd).getByText('v1.0')).toBeInTheDocument();
    expect(within(prd).getByLabelText('PRD-06 Process status')).toHaveValue('ready');
    expect(within(prd).getByLabelText('PRD-06 Plan status')).toHaveValue('segera');
    const ops = screen.getByText('OPS-40').closest('tr')!;
    expect(within(ops).getByLabelText('OPS-40 Kontribusi status')).toBeDisabled();
    expect(within(ops).getByRole('button', { name: 'Show OPS-40 versions' })).toBeDisabled();

    const upsert = table(null);
    fromMock.mockImplementation((t: string) => (t === 'blueprints' ? upsert : table([])));
    await userEvent.click(within(ops).getByRole('button', { name: 'Register' }));
    await waitFor(() => expect(callOf(upsert, 'upsert')).toBeDefined());
    expect(callOf(upsert, 'upsert')).toEqual([
      { code: 'OPS-40', name_id: 'Angkutan truk', name_en: 'Trucking', group: 'Logistik', stage_count: 5 },
      { onConflict: 'code' },
    ]);
  });

  it('saves a status as soon as it is chosen', async () => {
    registry.entries = [ENTRY_06];
    fromMock.mockImplementation(() => table([ROW]));
    wrap(<AdminBlueprints />);
    const select = await screen.findByLabelText('PRD-06 Plan status');
    const update = table(null);
    fromMock.mockImplementation(() => update);
    await userEvent.selectOptions(select, 'ready');
    await waitFor(() => expect(callOf(update, 'update')).toEqual([{ plan_status: 'ready' }]));
    expect(callOf(update, 'eq')).toEqual(['code', 'PRD-06']);
  });

  it('says what to do when the index is empty and nothing is registered', async () => {
    fromMock.mockImplementation(() => table([]));
    wrap(<AdminBlueprints />);
    expect(await screen.findByText(/The content index is empty: run npm run build:blueprints/)).toBeInTheDocument();
  });

  it('opens a row on its version history (newest first, with the checks as recorded) and its controls', async () => {
    registry.entries = [ENTRY_06];
    const MODULES = [
      { id: 'm8', slug: 't4-m08', title: 'Another module', track_slug: 'analytics', sort_order: 8 },
      { id: 'm7', slug: 't4-m07', title: 'Driver-Based Forecasting and Business Model Mapping', track_slug: 'analytics', sort_order: 7 },
    ];
    fromMock.mockImplementation((t: string) =>
      t === 'blueprints'
        ? table([{ ...ROW, blueprint_versions: [...ROW.blueprint_versions].reverse() }])
        : t === 'finance_modules'
          ? table(MODULES)
          : table([]),
    );
    wrap(<AdminBlueprints />);
    await userEvent.click(await screen.findByRole('button', { name: 'Show PRD-06 versions' }));
    const history = screen.getByRole('list', { name: 'PRD-06 versions' });
    const items = within(history).getAllByRole('listitem');
    expect(items.map((li) => li.getAttribute('data-version'))).toEqual(['1.1', '1.0']);
    expect(items[0]).toHaveTextContent('No client data: yes · verify-financial-model: no');
    expect(within(items[0]).getByText('No plan file')).toBeInTheDocument();
    expect(within(items[1]).getByRole('button', { name: 'PRD-06-v1.0.xlsx' })).toBeInTheDocument();
    expect(screen.getByRole('option', { name: 'v1.1 (checks missing)' })).toBeInTheDocument();
    // No content JSON for PRD-06 in this test: no version can be added.
    expect(screen.getByText(NO_CONTENT_MESSAGE('PRD-06'))).toBeInTheDocument();
    // Linked modules, in track then module order, the linked one ticked.
    const links = await screen.findAllByRole('checkbox', { name: /^T4 · / });
    expect(links.map((c) => c.closest('label')!.textContent)).toEqual(['T4 · Driver-Based Forecasting and Business Model Mapping', 'T4 · Another module']);
    expect(links.map((c) => (c as HTMLInputElement).checked)).toEqual([true, false]);
    expect(screen.getByRole('button', { name: 'Save module links' })).toBeDisabled();
    const save = table(null);
    fromMock.mockImplementation(() => save);
    await userEvent.click(links[1]);
    await userEvent.click(screen.getByRole('button', { name: 'Save module links' }));
    await waitFor(() => expect(callOf(save, 'insert')).toEqual([[{ blueprint_code: 'PRD-06', module_id: 'm8' }]]));
    expect(callOf(save, 'delete')).toBeUndefined();
  });

  it('downloads a version through blueprint-file by code and version', async () => {
    registry.entries = [ENTRY_06];
    fromMock.mockImplementation((t: string) => (t === 'blueprints' ? table([ROW]) : table([])));
    invokeMock.mockResolvedValue({ data: { ok: false }, error: null });
    wrap(<AdminBlueprints />);
    await userEvent.click(await screen.findByRole('button', { name: 'Show PRD-06 versions' }));
    await userEvent.click(screen.getByRole('button', { name: 'PRD-06-v1.0.xlsx' }));
    expect(invokeMock).toHaveBeenCalledWith('blueprint-file', { body: { action: 'read', code: 'PRD-06', version: '1.0' } });
  });
});

// ── Adding a version ─────────────────────────────────────────────────────────────

describe('adding a version', () => {
  const CONTENT = { schema: 1, code: 'PRD-06', nameId: 'Peternakan ayam pedaging', stages: [] };

  it('keeps Add disabled until the version is valid and BOTH boxes are ticked', async () => {
    wrap(<AddVersionForm code="PRD-06" takenVersions={['1.0']} hasContent />);
    const add = screen.getByRole('button', { name: 'Add version' });
    expect(add).toBeDisabled();
    await userEvent.type(screen.getByLabelText('Version'), '1.1');
    expect(add).toBeDisabled();
    await userEvent.click(screen.getByRole('checkbox', { name: CHECK_LABELS.no_client_data }));
    expect(add).toBeDisabled();
    await userEvent.click(screen.getByRole('checkbox', { name: CHECK_LABELS.verify_financial_model }));
    expect(add).toBeEnabled();
    await userEvent.click(screen.getByRole('checkbox', { name: CHECK_LABELS.no_client_data }));
    expect(add).toBeDisabled();
    await userEvent.click(screen.getByRole('checkbox', { name: CHECK_LABELS.no_client_data }));
    await userEvent.clear(screen.getByLabelText('Version'));
    await userEvent.type(screen.getByLabelText('Version'), '1.0');
    expect(add).toBeDisabled();
  });

  it('checks the version and the optional file as the database and blueprint-file do', () => {
    const d = { version: '1.1', changelog: '', file: null, checks: BOTH };
    expect(versionErrors(d, ['1.0'])).toEqual({});
    expect(versionErrors({ ...d, version: '1.0' }, ['1.0']).version).toMatch(/already exists/);
    expect(versionErrors({ ...d, version: 'v2' }, []).version).toMatch(/MAJOR.MINOR/);
    expect(versionErrors({ ...d, file: new File(['x'], 'plan.xls') }, []).file).toBe('An .xlsx file.');
    expect(versionErrors({ ...d, file: xlsx(25 * 1024 * 1024 + 1) }, []).file).toBe('At most 25 MB.');
    expect(versionErrors({ ...d, file: xlsx(25 * 1024 * 1024) }, [])).toEqual({});
  });

  it('cannot add a version for a code with no content, and says so', () => {
    wrap(<AddVersionForm code="OPS-40" takenVersions={[]} hasContent={false} />);
    expect(screen.getByText(NO_CONTENT_MESSAGE('OPS-40'))).toBeInTheDocument();
    expect(screen.queryByRole('button', { name: 'Add version' })).toBeNull();
  });

  it("hashes the committed content as the build writes it (JSON, two-space indent, final newline)", async () => {
    const expected = createHash('sha256').update(JSON.stringify(CONTENT, null, 2) + '\n').digest('hex');
    expect(await contentSha256(CONTENT)).toBe(expected);
  });

  it('uploads the plan first, then inserts the version with its content hash, file key and both checks', async () => {
    registry.content.set('PRD-06', CONTENT);
    const key = 'blueprints/PRD-06/1.1/PRD-06-v1.1.xlsx';
    const order: string[] = [];
    invokeMock.mockImplementation(async () => {
      order.push('upload');
      return { data: { ok: true, url: 'https://r2.example/put', key }, error: null };
    });
    vi.stubGlobal('fetch', vi.fn().mockResolvedValue(new Response(null, { status: 200 })));
    const insert = table({ ...version('1.1', '2026-12-16T02:00:00Z'), xlsx_r2_path: key });
    fromMock.mockImplementation(() => {
      order.push('insert');
      return insert;
    });
    wrap(<AddVersionForm code="PRD-06" takenVersions={['1.0']} hasContent />);
    await userEvent.type(screen.getByLabelText('Version'), '1.1');
    await userEvent.type(screen.getByLabelText('Changelog'), '  First plan.  ');
    await userEvent.upload(screen.getByLabelText('Business plan file'), xlsx());
    await userEvent.click(screen.getByRole('checkbox', { name: CHECK_LABELS.no_client_data }));
    await userEvent.click(screen.getByRole('checkbox', { name: CHECK_LABELS.verify_financial_model }));
    await userEvent.click(screen.getByRole('button', { name: 'Add version' }));
    await waitFor(() => expect(callOf(insert, 'insert')).toBeDefined());
    expect(order).toEqual(['upload', 'insert']);
    expect(fromMock).toHaveBeenCalledWith('blueprint_versions');
    expect(callOf(insert, 'insert')).toEqual([
      {
        code: 'PRD-06',
        version: '1.1',
        content_sha256: createHash('sha256').update(JSON.stringify(CONTENT, null, 2) + '\n').digest('hex'),
        xlsx_r2_path: key,
        changelog: 'First plan.',
        checks: BOTH,
      },
    ]);
  });

  it("shows the database's refusal when the version already exists", async () => {
    registry.content.set('PRD-06', CONTENT);
    fromMock.mockImplementation(() =>
      table(null, { code: '23505', message: 'duplicate key value violates unique constraint "blueprint_versions_code_version_key"' }),
    );
    wrap(<AddVersionForm code="PRD-06" takenVersions={[]} hasContent />);
    await userEvent.type(screen.getByLabelText('Version'), '1.0');
    await userEvent.click(screen.getByRole('checkbox', { name: CHECK_LABELS.no_client_data }));
    await userEvent.click(screen.getByRole('checkbox', { name: CHECK_LABELS.verify_financial_model }));
    await userEvent.click(screen.getByRole('button', { name: 'Add version' }));
    expect(await screen.findByRole('alert')).toHaveTextContent('That version already exists for this blueprint; a new version needs a new number.');
    // No file chosen: nothing was uploaded.
    expect(invokeMock).not.toHaveBeenCalled();
  });
});

// ── Publishing ───────────────────────────────────────────────────────────────────

describe('publishing', () => {
  it('maps each server refusal, by the constraint name in its message, to a sentence', () => {
    const gate = { code: '23514', message: 'blueprints_publish_checks: a blueprint is published only at a version whose …' };
    expect(refusalMessage(gate)).toBe(
      'The server refused to publish: the chosen version does not carry both checks (no client data, verify-financial-model).',
    );
    expect(refusalMessage({ code: '23514', message: 'blueprints_current_version_exists: PRD-06 has no version 9.0' })).toBe(
      'The server refused: that version does not exist for this blueprint.',
    );
    expect(refusalMessage({ code: '23514', message: 'blueprints_code_fixed: …' })).toMatch(/keeps its code/);
    expect(refusalMessage({ code: '23514', message: 'blueprint_versions_path_matches: …' })).toMatch(/blueprints\/<code>\/<version>\//);
    expect(refusalMessage({ code: '23514', message: 'blueprint_versions_insert_only: …' })).toMatch(/never changed or deleted/);
    expect(refusalMessage({ code: '42501', message: 'new row violates row-level security policy for table "blueprints"' })).toBe(
      'Only the site owner can change blueprints.',
    );
    expect(refusalMessage(null, 'Fallback.')).toBe('Fallback.');
  });

  it('publishes at the chosen version (current_version and published together) and shows the refusal', async () => {
    const draft: BlueprintRow = { ...ROW, published: false, current_version: null };
    const refused = table(null, { code: '23514', message: 'blueprints_publish_checks: a blueprint is published only at …' });
    fromMock.mockImplementation(() => refused);
    wrap(<PublishControls row={draft} />);
    // Defaults to the newest attested version.
    expect(screen.getByLabelText('Publish version')).toHaveValue('1.0');
    await userEvent.selectOptions(screen.getByLabelText('Publish version'), '1.1');
    await userEvent.click(screen.getByRole('button', { name: 'Publish v1.1' }));
    expect(await screen.findByRole('alert')).toHaveTextContent('The server refused to publish: the chosen version does not carry both checks');
    expect(callOf(refused, 'update')).toEqual([{ current_version: '1.1', published: true }]);
    expect(callOf(refused, 'eq')).toEqual(['code', 'PRD-06']);
  });

  it('unpublishes a published blueprint and keeps its current version', async () => {
    const update = table(null);
    fromMock.mockImplementation(() => update);
    wrap(<PublishControls row={ROW} />);
    expect(screen.getByRole('button', { name: 'Make v1.0 current' })).toBeDisabled();
    await userEvent.click(screen.getByRole('button', { name: 'Unpublish' }));
    await waitFor(() => expect(callOf(update, 'update')).toEqual([{ published: false }]));
  });
});

// ── The module page ────────────────────────────────────────────────────────────

describe('the module page', () => {
  it('shows a Blueprint line for each published blueprint linked to the module', async () => {
    const t = table([{ code: 'PRD-06', name_id: 'Peternakan ayam pedaging', name_en: '', published: true, current_version: '1.0', blueprint_modules: [{ module_id: 'm7' }] }]);
    fromMock.mockImplementation(() => t);
    wrap(<FinanceModulePage />, '/finance/analytics/t4-m07');
    const link = await screen.findByRole('link', { name: 'Peternakan ayam pedaging (PRD-06)' });
    expect(link).toHaveAttribute('href', '/finance/blueprints/PRD-06');
    expect(link.closest('p')).toHaveTextContent('Blueprint: Peternakan ayam pedaging (PRD-06)');
    expect(callOf(t, 'eq')).toEqual(['published', true]);
  });

  it('shows nothing when the module has no published blueprint', async () => {
    fromMock.mockImplementation(() =>
      table([{ code: 'OPS-40', name_id: 'Draft', name_en: '', published: false, current_version: null, blueprint_modules: [{ module_id: 'm7' }] }]),
    );
    wrap(<FinanceModulePage />, '/finance/analytics/t4-m07');
    await screen.findByRole('heading', { name: 'Lessons' });
    expect(screen.queryByText(/^Blueprint:/)).toBeNull();
  });
});
