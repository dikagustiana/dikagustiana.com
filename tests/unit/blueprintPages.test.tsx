/**
 * Industry Blueprints, reader side (docs/prd/industry-blueprints §4–§7), over the real content
 * (src/content/blueprints: the index, PRD-06's process, plan and contribution figures):
 *
 * - the addresses: one query-string order, an unknown tab dropped;
 * - the index: 56 cards in five groups, the group chips filtering by ?grup=, only a published row a link;
 * - the detail page: a row that is not published is not opened; the tabs are links in the URL;
 * - Process: ?stage=&step= opens the stage with the step highlighted, the hidden pair named, and a
 *   driver button opening its Assumptions cell in the Business plan;
 * - Business plan: the KPI strip as published, the scenario cell and a typed edit recalculating it,
 *   Reset, the refusal on a formula cell, the formula bar's meta, jumps and "Diukur di" link;
 * - Kontribusi: the three views and the reconciliation 617.9 → 249.9 with its check banner;
 * - the .xlsx: every sheet, live formulas as the plan holds them, edits in place, number formats.
 *
 * Supabase is mocked at its module; nothing here reaches a network.
 */
import type { ReactNode } from 'react';
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { render, screen, waitFor, within } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { MemoryRouter, Route, Routes, useLocation } from 'react-router-dom';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { makeQueryResult } from './helpers/renderWithProviders';

const { fromMock, auth } = vi.hoisted(() => ({ fromMock: vi.fn(), auth: { isAdmin: false } }));
vi.mock('@/integrations/supabase/client', () => ({ supabase: { from: (...a: unknown[]) => fromMock(...a) } }));
vi.mock('@/components/layouts/PageLayout', () => ({ PageLayout: ({ children }: { children: ReactNode }) => <div>{children}</div> }));
vi.mock('@/components/SEO', () => ({ SEO: () => null }));
vi.mock('@/contexts/AuthContext', () => ({ useAuth: () => ({ isAdmin: auth.isAdmin, isLoading: false }) }));

import BlueprintsIndex from '@/pages/blueprints/BlueprintsIndex';
import BlueprintDetail from '@/pages/blueprints/BlueprintDetail';
import { BP_COPY } from '@/lib/blueprints/copy';
import { blueprintPath, readDetailState } from '@/lib/blueprints/routes';
import { contributionTotals, productContribution } from '@/lib/blueprints/contribution';
import { buildPlan } from '@/lib/blueprints/plan/build';
import { evaluatePlan } from '@/lib/blueprints/plan/model';
import { NUM_FMT, buildPlanWorkbook, planFileName } from '@/lib/blueprints/plan/export/xlsx';
import PRD06 from '@/content/blueprints/plans/PRD-06';
import INDEX from '@/content/blueprints/index.json';

// ── Fixtures ─────────────────────────────────────────────────────────────────

const ROW = {
  code: 'PRD-06',
  name_id: 'Unggas dan telur',
  name_en: 'Poultry and eggs',
  group: 'Produksi',
  stage_count: 6,
  idx_ic_codes: [],
  process_status: 'ready',
  plan_status: 'ready',
  contribution_status: 'ready',
  published: true,
  current_version: '1.0',
  created_at: '2026-12-16T00:00:00Z',
  updated_at: '2026-12-16T00:00:00Z',
  blueprint_versions: [
    { id: 'v1', code: 'PRD-06', version: '1.0', content_sha256: 'a'.repeat(64), xlsx_r2_path: null, changelog: null, checks: { no_client_data: true, verify_financial_model: true }, published_at: '2026-12-16T00:00:00Z' },
  ],
  blueprint_modules: [],
};
let ROWS: Record<string, unknown>[] = [ROW];

beforeEach(() => {
  ROWS = [ROW];
  auth.isAdmin = false;
  fromMock.mockReset();
  fromMock.mockImplementation((table: string) => {
    const b = makeQueryResult(table === 'blueprints' ? ROWS : []) as Record<string, unknown>;
    b.maybeSingle = () => makeQueryResult(table === 'blueprints' ? ROWS[0] ?? null : null);
    return b;
  });
});

function Where() {
  const l = useLocation();
  return <output data-testid="where">{`${l.pathname}${l.search}`}</output>;
}

function renderAt(url: string) {
  const qc = new QueryClient({ defaultOptions: { queries: { retry: false } } });
  return render(
    <QueryClientProvider client={qc}>
      <MemoryRouter initialEntries={[url]}>
        <Routes>
          <Route path="/finance/blueprints" element={<BlueprintsIndex />} />
          <Route path="/finance/blueprints/:code" element={<BlueprintDetail />} />
        </Routes>
        <Where />
      </MemoryRouter>
    </QueryClientProvider>,
  );
}
const where = () => screen.getByTestId('where').textContent ?? '';
const kpis = () => screen.getAllByTestId('bp-kpi-value').map((e) => e.textContent);
const grid = () => screen.getByRole('grid', { name: BP_COPY.plan.gridLabel });
const nameBox = () => screen.getByRole('textbox', { name: 'Cell address' }) as HTMLInputElement;

const BASE_KPIS = ['Rp 70.1 miliar', 'Rp 6.3 miliar', '14.7%', 'Rp 69.5 miliar', '7.40×', 'Rp 8.2 miliar'];

// ── Addresses ────────────────────────────────────────────────────────────────

describe('addresses', () => {
  it('writes tab, stage, step, sheet, cell in one order and leaves out what is not set', () => {
    expect(blueprintPath('PRD-06')).toBe('/finance/blueprints/PRD-06');
    expect(blueprintPath('PRD-06', { step: 'E2.1', stage: 'E2', tab: 'process' })).toBe('/finance/blueprints/PRD-06?tab=process&stage=E2&step=E2.1');
    expect(blueprintPath('PRD-06', { cell: 'C17', sheet: 'as', tab: 'plan' })).toBe('/finance/blueprints/PRD-06?tab=plan&sheet=as&cell=C17');
  });

  it('reads them back, dropping a tab it does not know', () => {
    expect(readDetailState(new URLSearchParams('tab=plan&sheet=as&cell=C17'))).toEqual({ tab: 'plan', stage: undefined, step: undefined, sheet: 'as', cell: 'C17' });
    expect(readDetailState(new URLSearchParams('tab=budget')).tab).toBeUndefined();
  });
});

// ── Index ────────────────────────────────────────────────────────────────────

describe('the index (§4)', () => {
  it('draws every sub-industry in its group; only a published one is a link', async () => {
    renderAt('/finance/blueprints');
    const card = await screen.findByTestId('bp-card-PRD-06');
    await waitFor(() => expect(screen.getByTestId('bp-card-PRD-06')).toHaveAttribute('data-linked', 'true'));
    expect(screen.getByTestId('bp-card-PRD-06').tagName).toBe('A');
    expect(screen.getByTestId('bp-card-PRD-06')).toHaveAttribute('href', '/finance/blueprints/PRD-06');
    expect(card).toHaveTextContent('Unggas dan telur');
    expect(document.querySelectorAll('[data-testid^="bp-card-"]')).toHaveLength(INDEX.entries.length);
    expect(INDEX.entries).toHaveLength(56);
    expect(screen.getByTestId('bp-card-PRD-01')).toHaveAttribute('data-linked', 'false');
    expect(screen.getByTestId('bp-card-PRD-01').tagName).not.toBe('A');
    expect(screen.getByTestId('bp-summary')).toHaveTextContent(BP_COPY.summary(56));
  });

  it('a group chip filters the cards and writes ?grup=', async () => {
    const user = userEvent.setup();
    renderAt('/finance/blueprints');
    await screen.findByTestId('bp-card-PRD-06');
    await user.click(screen.getByRole('button', { name: 'Logistik' }));
    expect(screen.getByRole('button', { name: 'Logistik' })).toHaveAttribute('aria-pressed', 'true');
    expect(where()).toBe('/finance/blueprints?grup=Logistik');
    const shown = Array.from(document.querySelectorAll('[data-testid^="bp-card-"]')).map((e) => e.getAttribute('data-testid'));
    expect(shown.length).toBe(INDEX.entries.filter((e) => e.group === 'Logistik').length);
    expect(shown.every((t) => /OPS-(3[7-9]|4[0-3])/.test(t ?? ''))).toBe(true);
  });

  it('no card is a link while nothing is published', async () => {
    ROWS = [];
    renderAt('/finance/blueprints');
    await screen.findByTestId('bp-card-PRD-06');
    await new Promise((r) => setTimeout(r, 20));
    expect(screen.getByTestId('bp-card-PRD-06')).toHaveAttribute('data-linked', 'false');
  });
});

// ── Detail ───────────────────────────────────────────────────────────────────

describe('the detail page', () => {
  it('does not open a blueprint that is not published, unless the reader is the admin', async () => {
    ROWS = [{ ...ROW, published: false }];
    const first = renderAt('/finance/blueprints/PRD-06');
    expect(await screen.findByText(BP_COPY.notPublished)).toBeInTheDocument();
    first.unmount();
    auth.isAdmin = true;
    renderAt('/finance/blueprints/PRD-06');
    expect(await screen.findByRole('heading', { level: 1, name: 'Unggas dan telur' })).toBeInTheDocument();
  });

  it('says so for a code that is not a blueprint', async () => {
    renderAt('/finance/blueprints/PRD-99');
    expect(await screen.findByText(BP_COPY.notFound)).toBeInTheDocument();
  });

  it('heads the page with the code line, the names and the three tabs; a tab is an address', async () => {
    const user = userEvent.setup();
    renderAt('/finance/blueprints/PRD-06');
    expect(await screen.findByRole('heading', { level: 1, name: 'Unggas dan telur' })).toBeInTheDocument();
    expect(screen.getByTestId('bp-code-line')).toHaveTextContent('PRD-06 · 6 tahap · v1.0');
    // The scope comes with the content, a moment after the row.
    await waitFor(() => expect(screen.getByRole('heading', { level: 1 }).parentElement).toHaveTextContent('Poultry and eggs · ayam petelur, pedaging, dan breeder'));
    const tabs = screen.getAllByRole('tab').filter((t) => Object.values(BP_COPY.tabs).includes(t.textContent as never));
    expect(tabs.map((t) => t.textContent)).toEqual(['Value creation process', 'Business plan', 'Kontribusi']);
    expect(tabs[0]).toHaveAttribute('aria-selected', 'true');
    await user.click(tabs[2]);
    expect(where()).toBe('/finance/blueprints/PRD-06?tab=kontribusi');
  });
});

describe('Process (§5)', () => {
  it('opens the stage and highlights the step the address names, with its hidden pair', async () => {
    renderAt('/finance/blueprints/PRD-06?tab=process&stage=E2&step=E2.1');
    expect(await screen.findByTestId('bp-stage-title')).toHaveTextContent('PR-E2 Pemeliharaan harian');
    const step = document.querySelector('[data-step="E2.1"]');
    expect(step).toHaveAttribute('data-highlighted', 'true');
    expect(document.querySelectorAll('[data-highlighted]')).toHaveLength(1);
    expect(screen.getByTestId('bp-pair-card')).toHaveTextContent('Pasangan tersembunyi di tahap ini. PRD-06-02');
    expect(screen.getByTestId('bp-cycle-E2')).toHaveAttribute('aria-pressed', 'true');
    // Data lahir, FSLI and Rumus UE under the diagram; no Dokumen row (owner, §5).
    expect(screen.getAllByText(/^Data lahir$/i).length).toBeGreaterThan(0);
    expect(screen.queryByText(/^Dokumen$/i)).toBeNull();
  });

  it('a stage on the cycle map opens it in the address', async () => {
    const user = userEvent.setup();
    renderAt('/finance/blueprints/PRD-06?tab=process&stage=E2');
    await user.click(await screen.findByTestId('bp-cycle-E4'));
    expect(where()).toBe('/finance/blueprints/PRD-06?tab=process&stage=E4');
    expect(screen.getByTestId('bp-stage-title')).toHaveTextContent('PR-E4');
  });

  it('a driver button opens its Assumptions cell in the Business plan', async () => {
    const user = userEvent.setup();
    renderAt('/finance/blueprints/PRD-06?tab=process&stage=E2');
    const feeds = await screen.findByTestId('bp-feeds');
    await user.click(within(feeds).getByRole('button', { name: /^FCR .*→ Business plan$/ }));
    await waitFor(() => expect(where()).toMatch(/^\/finance\/blueprints\/PRD-06\?tab=plan&sheet=as&cell=C\d+$/));
    const cell = where().split('cell=')[1];
    expect(await screen.findByRole('tab', { name: 'Assumptions' })).toHaveAttribute('aria-selected', 'true');
    expect(nameBox().value).toBe(cell);
  });

  it('three overlays, all on; switching one off hides it', async () => {
    const user = userEvent.setup();
    renderAt('/finance/blueprints/PRD-06?tab=process&stage=E2');
    const pairs = await screen.findByRole('button', { name: BP_COPY.overlays.pairs });
    for (const name of Object.values(BP_COPY.overlays)) expect(screen.getByRole('button', { name })).toHaveAttribute('aria-pressed', 'true');
    expect(screen.getByTestId('bp-pair-card')).toBeInTheDocument();
    await user.click(pairs);
    expect(pairs).toHaveAttribute('aria-pressed', 'false');
    expect(screen.queryByTestId('bp-pair-card')).toBeNull();
  });
});

describe('Business plan (§6)', () => {
  it('opens on Summary with the KPIs as published and every check at zero', async () => {
    renderAt('/finance/blueprints/PRD-06?tab=plan');
    expect(await screen.findAllByTestId('bp-kpi-value')).toHaveLength(6);
    expect(kpis()).toEqual(BASE_KPIS);
    expect(screen.getByRole('tab', { name: 'Summary' })).toHaveAttribute('aria-selected', 'true');
    expect(screen.getAllByRole('tab', { name: /Summary|Model details|Assumptions|Investasi/ }).map((t) => t.textContent)).toEqual([
      'Summary',
      'Model details',
      'Assumptions',
      'Investasi',
    ]);
    expect(screen.getByTestId('bp-sheet-note')).toHaveTextContent('Output saja.');
    expect(screen.getByTestId('bp-checks')).toHaveTextContent('Checks = 0 (18 sel)');
    expect(nameBox().value).toBe('C6');
    expect(screen.getByTestId('bp-formula-meta')).toHaveTextContent('Produksi telur, Q1 27E = 477.6.');
    expect(screen.queryByText(/Catatan dan risiko/)).toBeNull();
  });

  it('the scenario cell changes the KPIs: 1 Bear, 3 Bull, back to 2 Base', async () => {
    const user = userEvent.setup();
    renderAt('/finance/blueprints/PRD-06?tab=plan&sheet=as&cell=C6');
    await screen.findAllByTestId('bp-kpi-value');
    const scenario = within(grid()).getByRole('button', { name: /^Skenario aktif.*, Q1 27E: 2, asumsi$/ });
    await user.click(scenario);
    await user.keyboard('1{Enter}');
    expect(kpis()[0]).toBe('Rp 65.3 miliar');
    expect(kpis()[5]).toBe('Rp 8.2 miliar');
    expect(screen.getByTestId('bp-plan-status')).toHaveTextContent(BP_COPY.plan.recalculated);
    await user.click(within(grid()).getByRole('button', { name: /^Skenario aktif.*, Q1 27E: 1, asumsi, sudah diubah/ }));
    await user.keyboard('3{Enter}');
    expect(kpis()[0]).toBe('Rp 74.4 miliar');
    await user.click(within(grid()).getByRole('button', { name: /^Skenario aktif.*, Q1 27E: 3/ }));
    await user.keyboard('2{Enter}');
    expect(kpis()).toEqual(BASE_KPIS);
  });

  it('a typed edit recalculates, Tab moves across, Reset puts the defaults back', async () => {
    const user = userEvent.setup();
    renderAt('/finance/blueprints/PRD-06?tab=plan&sheet=as');
    await screen.findAllByTestId('bp-kpi-value');
    const fcr = within(grid()).getAllByRole('button', { name: /^FCR.*, Q1 27E: / })[0];
    await user.click(fcr);
    expect(screen.getByTestId('bp-formula-meta')).toHaveTextContent('Ketik angka baru untuk mengubah.');
    await user.keyboard('2.4{Tab}');
    expect(nameBox().value).toMatch(/^D\d+$/);
    expect(kpis()[3]).not.toBe(BASE_KPIS[3]);
    expect(screen.getByTestId('bp-plan-status')).toHaveTextContent(BP_COPY.plan.recalculated);
    await user.click(screen.getByRole('button', { name: BP_COPY.plan.reset }));
    expect(screen.getByTestId('bp-plan-status')).toHaveTextContent(BP_COPY.plan.resetDone(1));
    expect(kpis()).toEqual(BASE_KPIS);
    await user.click(screen.getByRole('button', { name: BP_COPY.plan.reset }));
    expect(screen.getByTestId('bp-plan-status')).toHaveTextContent(BP_COPY.plan.atDefault);
  });

  it('refuses a figure typed on a formula, says what an entry must be, and Escape gives the typing up', async () => {
    const user = userEvent.setup();
    renderAt('/finance/blueprints/PRD-06?tab=plan');
    await screen.findAllByTestId('bp-kpi-value');
    await user.click(within(grid()).getByRole('button', { name: /^Produksi telur, Q1 27E: 477.6, rumus$/ }));
    await user.keyboard('5');
    expect(screen.getByTestId('bp-plan-status')).toHaveTextContent(BP_COPY.plan.assumptionsElsewhere);
    await user.click(screen.getByRole('tab', { name: 'Assumptions' }));
    const fcr = within(grid()).getAllByRole('button', { name: /^FCR.*, Q1 27E: / })[0];
    await user.click(fcr);
    await user.keyboard('{Enter}');
    const input = within(grid()).getByRole('textbox');
    await user.clear(input);
    await user.type(input, 'abc{Enter}');
    expect(screen.getByRole('alert')).toHaveTextContent(BP_COPY.plan.badEntry);
    await user.keyboard('{Escape}');
    expect(within(grid()).queryByRole('textbox')).toBeNull();
    expect(kpis()).toEqual(BASE_KPIS);
  });

  it('a formula names its other-sheet inputs as buttons that go there', async () => {
    const user = userEvent.setup();
    renderAt('/finance/blueprints/PRD-06?tab=plan&sheet=md');
    await screen.findAllByTestId('bp-kpi-value');
    await user.click(within(grid()).getByRole('button', { name: /^Populasi hidup rata-rata, Q1 27E: / }));
    expect(screen.getByRole('textbox', { name: 'Cell address' })).toHaveValue('C6');
    await user.click(screen.getByRole('button', { name: /^Buka Assumptions C\d+$/ }));
    expect(screen.getByRole('tab', { name: 'Assumptions' })).toHaveAttribute('aria-selected', 'true');
    expect(nameBox().value).toMatch(/^C\d+$/);
  });

  it('columns A and B are cells too; the name box goes to a typed address', async () => {
    const user = userEvent.setup();
    renderAt('/finance/blueprints/PRD-06?tab=plan');
    await screen.findAllByTestId('bp-kpi-value');
    await user.click(within(grid()).getByRole('button', { name: /^Produksi telur, Q1 27E/ }));
    await user.keyboard('{ArrowLeft}{ArrowLeft}');
    expect(nameBox().value).toBe('A6');
    expect(screen.getByTestId('bp-formula-meta')).toHaveTextContent(BP_COPY.plan.labelMeta);
    await user.clear(nameBox());
    await user.type(nameBox(), "'Investasi'!H5{Enter}");
    expect(screen.getByRole('tab', { name: 'Investasi' })).toHaveAttribute('aria-selected', 'true');
    expect(nameBox().value).toBe('H5');
  });

  it('a driver cell says where it is measured, and the link opens that step in Process', async () => {
    const user = userEvent.setup();
    renderAt('/finance/blueprints/PRD-06?tab=plan&sheet=as');
    await screen.findAllByTestId('bp-kpi-value');
    await user.click(within(grid()).getAllByRole('button', { name: /^FCR.*, Q1 27E: / })[0]);
    const link = screen.getByTestId('bp-measured-at');
    expect(link).toHaveTextContent('Diukur di PR-E2.1 · Mencatat sak pakan yang diberikan dan sisanya →');
    await user.click(link);
    await waitFor(() => expect(where()).toBe('/finance/blueprints/PRD-06?tab=process&stage=E2&step=E2.1'));
    expect(document.querySelector('[data-step="E2.1"]')).toHaveAttribute('data-highlighted', 'true');
  });

  it('keeps the edits while the reader visits another tab', async () => {
    const user = userEvent.setup();
    renderAt('/finance/blueprints/PRD-06?tab=plan&sheet=as&cell=C6');
    await screen.findAllByTestId('bp-kpi-value');
    await user.click(within(grid()).getByRole('button', { name: /^Skenario aktif.*, Q1 27E/ }));
    await user.keyboard('1{Enter}');
    await user.click(screen.getByRole('tab', { name: 'Kontribusi' }));
    await user.click(screen.getByRole('tab', { name: 'Business plan' }));
    expect((await screen.findAllByTestId('bp-kpi-value'))[0]).toHaveTextContent('Rp 65.3 miliar');
  });
});

describe('Kontribusi (§7)', () => {
  it('opens per produk for a PRD code and reconciles 617.9 to an operating profit of 249.9', async () => {
    renderAt('/finance/blueprints/PRD-06?tab=kontribusi');
    const table = await screen.findByTestId('bp-k-produk');
    expect(screen.queryByTestId('bp-rounding-note')).toBeNull();
    expect(within(table).getByText('Telur grade A')).toBeInTheDocument();
    const recon = screen.getByTestId('bp-recon');
    expect(recon).toHaveTextContent('Jumlah kontribusi');
    expect(recon).toHaveTextContent('617.9');
    expect(screen.getByTestId('bp-operating-profit')).toHaveTextContent('249.9');
    expect(screen.getByTestId('bp-check-banner')).toHaveTextContent('Σ per produk = Σ per kandang = Σ matriks = 617.9');
  });

  it('switches to per kandang and to the matrix; a loss cause opens its stage', async () => {
    const user = userEvent.setup();
    renderAt('/finance/blueprints/PRD-06?tab=kontribusi');
    await screen.findByTestId('bp-k-produk');
    await user.click(screen.getByRole('button', { name: 'Per kandang' }));
    const unit = screen.getByTestId('bp-k-unit');
    const rowB = within(unit).getByText('B · closed house blok 2').closest('tr')!;
    expect(within(rowB).getAllByRole('cell').at(-1)).toHaveTextContent('170.1');
    const total = within(unit).getByText('Jumlah').closest('tr')!;
    expect(total).toHaveTextContent('3,737.6');
    expect(within(total).getAllByRole('cell').at(-1)).toHaveTextContent('617.9');
    expect(screen.getByTestId('bp-rounding-note')).toHaveTextContent('Angka dibulatkan; jumlah dapat berbeda 0.1 dari penjumlahan baris.');
    expect(screen.getByTestId('bp-waterfall')).toBeInTheDocument();
    await user.click(screen.getByRole('button', { name: /Matriks/ }));
    expect(screen.getByTestId('bp-k-matriks')).toHaveTextContent('Kotoran ayam');
    expect(screen.getByTestId('bp-rounding-note')).toBeInTheDocument();
    await user.click(screen.getByRole('button', { name: 'Per produk' }));
    await user.click(screen.getByRole('button', { name: /PRD-06-05 → E4/ }));
    expect(where()).toBe('/finance/blueprints/PRD-06?tab=process&stage=E4');
  });

  it('the figures foot: rows, columns and the three views', () => {
    const c = productContribution('PRD-06')!;
    const t = contributionTotals(c);
    expect(t.products).toBe(617.9);
    expect(t.units).toBe(617.9);
    expect(t.matrix).toBe(617.9);
    expect(t.ties).toBe(true);
    expect(t.operatingProfit).toBe(249.9);
  });
});

// ── The download ─────────────────────────────────────────────────────────────

describe('Download .xlsx (§6)', () => {
  it('writes every sheet with live formulas, the reader’s edits, frozen headers and the site’s number format', async () => {
    const wb = buildPlan(PRD06);
    const scenarioKey = 'assumptions!C6';
    const edits = { [scenarioKey]: 1 };
    const values = evaluatePlan(wb, edits);
    const book = await buildPlanWorkbook(wb, values, edits, 'PRD-06', { assumptionBg: 'FFDFF6E8', navy: 'FF1D3059', edited: 'FFB35309' });
    expect(book.worksheets.map((w) => w.name)).toEqual(['Summary', 'Model details', 'Assumptions', 'Investasi']);
    let formulas = 0;
    for (const [key, cell] of wb.cells) {
      if (cell.kind !== 'f') continue;
      const ws = book.getWorksheet(wb.sheetById[cell.sheet].def.name)!;
      const xc = ws.getCell(`${cell.col.L}${cell.r}`);
      expect((xc.value as { formula: string }).formula, key).toBe(cell.f);
      expect(xc.numFmt, key).toBe(NUM_FMT[cell.fmt]);
      formulas++;
    }
    expect(formulas).toBeGreaterThan(500);
    const as = book.getWorksheet('Assumptions')!;
    expect(as.getCell('C6').value).toBe(1);
    expect(String(as.getCell('C6').note ?? '')).toMatch(/Diubah di viewer; default 2/);
    expect(as.views[0]).toMatchObject({ state: 'frozen', xSplit: 2, ySplit: 4 });
    expect(NUM_FMT.d1).toBe('#,##0.0;(#,##0.0)');
    // It opens: written and read back.
    const buffer = await book.xlsx.writeBuffer();
    const { default: ExcelJS } = await import('exceljs');
    const back = new ExcelJS.Workbook();
    await back.xlsx.load(buffer);
    expect(back.worksheets).toHaveLength(4);
    expect(planFileName('PRD-06')).toBe('PRD-06-business-plan.xlsx');
  });
});
