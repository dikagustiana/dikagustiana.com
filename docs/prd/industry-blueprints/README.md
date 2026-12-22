# Claude Code prompt: Industry Blueprints on dikagustiana.com

Paste everything below the line into Claude Code, run from the root of `dikagustiana/dikagustiana.com`.

---

You are implementing **Industry Blueprints**, a new part of the Finance section of dikagustiana.com. Deliver it as **one branch and one PR** for the owner to review and merge. Use parallel agents where the work splits cleanly. Do not merge, do not deploy, do not run migrations or edge-function deploys against production yourself: where one is needed, stop and give the owner ready-to-paste commands with every value filled in.

## 0. Inputs you will find in the repo before you start

The owner places these before running you. If any is missing, stop and say which.

| Input | Path | What it is |
|---|---|---|
| Design mockup (4 files) | `docs/prd/industry-blueprints/mockup/Index.dc.html`, `Detail.dc.html`, `DetailPlan.dc.html`, `DetailKontribusi.dc.html` | The approved design. **Visual and interaction reference only**: these are canvas files with their own runtime (`<x-dc>`, `<sc-for>`, `renderVals()`), not code to copy. Read the markup for layout, copy, colours and states; read the script for the data shapes, formulas and interaction rules. `Detail` opens on the Process tab, `DetailPlan` on Business plan, `DetailKontribusi` on Kontribusi; they are the same page. |
| Flowchart Factory v3 sources | `content-src/flowchart-factory/v3/56-sub-industri/*.drawio` (56 files) | The owner's process flowcharts, one per sub-industry. Each file has pages: `0 Peta siklus`, `PR-E1…En` or `OP-E1…En` (stages), `P Pasangan tersembunyi per tahap`, `K Kontribusi per pelanggan`, `UE Pohon driver`, `FSLI map dan rekonsiliasi`. |
| Finance restructure PRD v2 | `docs/prd/finance-restructure/v2.md` | The rebase plan for `feat/finance-restructure`. This prompt **includes** that work and **replaces its §E (Toolkits)** with Industry Blueprints. |

**`content-src/` must never be committed.** The repo is public and the drawio files are the owner's IP. Add `content-src/` to `.gitignore` in your first commit. Only the generated JSON (which the site publishes anyway) goes into the repo. Skip any file whose name contains `BMG` or `kasus`: those are client-derived and must not be converted.

## 1. What Industry Blueprints is

One blueprint per sub-industry (56 from Flowchart Factory, grouped Produksi · Dagang & distribusi · Logistik · Jasa & properti · Tambang & konstruksi), each with three tabs:

1. **Value creation process**: how value is created stage by stage, rendered as flowcharts from the drawio files.
2. **Business plan**: a PTBA-style workbook (KPI strip, sheet tabs, Excel grid, formula bar, editable assumptions) whose driver cells link to the process step where each number is measured.
3. **Kontribusi**: contribution per product, per unit (customer, kandang, route, outlet, tenant: whatever the Factory file uses), and a product × unit matrix, all reconciling to the same operating profit.

The Finance landing becomes: 01–04 theory tracks · **05 Finance in Action** (dissects companies) · **06 Industry Blueprints** (blueprint per sub-industry). Card 06 copy: *"Cetak biru per sub-industri: bagaimana nilai tercipta, rencana bisnisnya, dan kontribusi per produk."*

## 2. Order of work (all in the same branch)

1. **Rebase** `feat/finance-restructure` onto current `main` exactly as `docs/prd/finance-restructure/v2.md` §2 A–D and §3 describe (main's behaviour wins on conflicts; Capital in Motion move; FiA index subsections; Kawasan link behind its flag). Keep that PRD's preconditions and acceptance.
2. **Retire Toolkits**, keep its plumbing: reuse the branch's R2 storage path pattern, signed-download edge function, versioning (versions never overwrite) and the two server-enforced publish checks. Rename the concept everywhere to Blueprints. `/finance/toolkits` redirects to `/finance/blueprints`.
3. **Content pipeline** (§3).
4. **Pages** (§4–§7).
5. **Data model and admin** (§8).
6. **Docs, tests, verification** (§9–§10).

## 3. Content pipeline: drawio → JSON

Write `scripts/blueprints/build.ts` (run with `npx tsx scripts/blueprints/build.ts content-src/flowchart-factory/v3/56-sub-industri`). It decodes each drawio page (pages are deflate-raw + base64 + URI-encoded mxGraph XML, or plain XML) and writes `src/content/blueprints/<code>.json` plus `src/content/blueprints/index.json`.

Per blueprint, extract:

- `code` (e.g. `PRD-06`), `nameId`, `nameEn` (from the UE root label `Unggas dan telur (Poultry and eggs)`), `group` (PRD-01…26 Produksi; PRD-45, PRD-47, OPS-44, OPS-46 Tambang & konstruksi; OPS-27…36 Dagang & distribusi; OPS-37…43 Logistik; OPS-48…56 Jasa & properti), `stageCount`.
- **Cycle map** (`0 Peta siklus`): nodes (stages and external cycles P2P/INV/R2C/FA/etc.) and edges **with their drawio geometry** (x, y, w, h, waypoints, dashed or solid, labels).
- **Stages** (`PR-E1…`): every vertex and edge with geometry, plus parsed steps: number, role, action, document, data born, FSLI, UE formula, decisions (diamonds) with Yes/No edges, and swimlane bands.
- **Hidden pairs** (`P …`): id (`PRD-06-02`), stage, type, A, B, loss rule.
- **Driver tree** (`UE …`): nodes with formula, unit, `Langkah:` step refs and `FSLI:` refs; edges; geometry.
- **FSLI map** (`FSLI …`): rows (FSLI, statement, source steps, driver/formula, UE variable, page) and the reconciliation checks.
- **Contribution** (`K …`): unit table, counterfactuals, reconciliation lines, waterfall of the worst unit.

Rules: keep the owner's wording; strip HTML; no invented values. If a page is missing or unparsable, write `null` for that part and list it in `src/content/blueprints/_build-report.md` (counts per code, missing pages, unparsed cells). The build must be deterministic (same input → byte-identical output). Add a unit test that runs the parser on a small fixture drawio checked into `scripts/blueprints/__fixtures__/` (write a tiny synthetic one; do not copy owner files).

## 4. `/finance/blueprints` (index)

Match `Index.dc.html`:

- Site header, breadcrumb `Home › Finance › Industry Blueprints`, H1 "Industry Blueprints", lede, "Semua angka ilustratif, bukan data perusahaan mana pun."
- Group filter chips (Semua + 5 groups), summary line.
- Card per blueprint, grouped, `grid auto-fill minmax(260px,1fr)`: code, stage count, Indonesian name (Spectral), English name, `root ← 3 drivers` from the driver tree, badges **Process ✓** (always, from Factory) · **Business plan ✓ / segera** · **Kontribusi ✓ / segera**. Card links to the detail page.
- "Cross-industry · segera" section at the bottom (text only for now).
- Only blueprints with `published = true` in the database are linkable; unpublished ones render as non-link cards with the same badges (they are the progress tracker).

## 5. `/finance/blueprints/:code` — tab Value creation process

URL state: `?tab=process|plan|kontribusi&stage=E2&step=E2.1` (deep-linkable, back button works).

Match `Detail.dc.html`:

- Header: breadcrumb `Finance › Industry Blueprints › <group> › <name>`, code · stage count · version, H1, English subtitle, note on Finance in Action companies in this sub-industry (from the IDX-IC mapping, §8) or "belum ada model", illustrative disclaimer.
- Overlay toggles: **Pasangan tersembunyi** (default on), **Pohon driver** (default on), **Peta FSLI** (default on).
- **Peta siklus** as a flowchart, rendered natively (React + SVG/positioned elements) **from the drawio geometry**, styled with site tokens as in the mockup: stage nodes as buttons (selected = dark), external cycles grey, dashed edges for fixed-cost allocation. Hidden-pair code badges sit on their stage nodes when the overlay is on. Clicking a stage opens it below.
- **Stage flowchart (swimlane)** from the drawio geometry of that stage page, with step boxes, decision diamonds, Yes/No labels. Under the lanes: rows **Data lahir**, **FSLI** (when overlay on), **Rumus UE** (when overlay on). **No Dokumen row** (owner removed it). A step targeted by `step=` is highlighted (amber fill, navy border) and scrolled into view.
- Hidden-pair card for the open stage; "Driver business plan yang lahir di tahap ini" buttons → Business plan tab, Assumptions sheet, that driver row.
- **Pohon driver** section: tree from drawio geometry; nodes born in the open stage are amber; root dark; clicking a leaf opens its Assumptions cell.
- **Peta FSLI** section: table (FSLI, LK, source-step chips, driver/formula, UE variable); rows touched by the open stage are amber; step chips open that step; reconciliation table below.
- Do not use a diagrams.net viewer or iframe. If a drawio construct can't be rendered, fall back to a plain list for that stage and log it in the build report.

## 6. Tab Business plan

Match `DetailPlan.dc.html`, which follows the owner's PTBA prototype. **Reuse the existing Finance in Action viewer** (`src/components/finance-in-action/viewer/model/`: `ModelGrid`, `FormulaBar`, `CellEditor`, `DownloadButton`, `Inspector`, and their formula engine) instead of writing a new grid. Extend it where the plan needs more; do not fork it.

- KPI strip (6): Pendapatan 2031E, Laba bersih 2031E, Margin EBITDA 2031E, Nilai usaha (DCF), DSCR terendah, Total capex 2027–2031 (sub-lines as in the mockup).
- Toolbar: legend (rumus / asumsi), status line, Reset asumsi, Full screen, Download .xlsx (live formulas, as the PTBA viewer already does).
- Sheet tabs: **Summary · Model details · Assumptions · Investasi**, each with its sheet note.
- Grid: row numbers, column letters, 4 sticky header rows (Budget/Plan · period · period end · days), navy section rows, FY 2027 column shaded, navy rule at 2028E, precedent outline, other-sheet references as jump buttons, type-to-edit on green cells (Enter/Esc/Tab), arrow-key navigation.
- Columns: Q1–Q4 2027E (budget), 2027E (FY = Σ quarters), 2028E–2031E (annual plan).
- Scenario is a cell: Assumptions row "Skenario aktif: 1 Bear, 2 Base, 3 Bull" drives four adjustment rows (egg price, HDP, FCR, feed price) referenced by Model details.
- Every operating driver cell carries a step link; the formula bar shows `Diukur di PR-E2.1 · <step text> →` which opens the Process tab at that step.
- Checks at the bottom of Summary (revenue tie, loan roll-forward, FY − Σ quarters) must evaluate to 0.
- Number format follows the site: `1,234.5`, negatives in parentheses.
- **No "Catatan dan risiko" section** (owner removed it).

**Workbook content.** Define each plan as a typed spec (`src/content/blueprints/plans/<code>.ts`: rows, cell formulas in A1 notation, assumption defaults, basis text, step links), the same way the mockup's `buildWorkbook()` does. Ship **PRD-06** first by porting the mockup's spec exactly (rows, formulas, defaults). Then build **OPS-27, OPS-37, OPS-40** on the same four-sheet skeleton, deriving drivers from each file's driver tree; values are illustrative and must be labelled so. Every plan must pass the `verify-financial-model` skill (formula coverage, tie-outs, checks = 0, no hard-coded outputs) before you mark its `plan_status` ready; include the verification output in the PR description. All other codes stay `segera`.

## 7. Tab Kontribusi

Match `DetailKontribusi.dc.html`:

- View chips: **Per produk · Per <unit> · Matriks produk × <unit>** (unit label from the Factory file: kandang, pelanggan, rute, outlet, tenant…). Default view: per produk for PRD-*, per unit for OPS-*.
- Per-unit table, worst-unit waterfall, counterfactual actions and reconciliation (Σ contribution − idle cost − unallocated overhead = operating profit) come from the K page.
- Per-product and matrix data do not exist in Factory v3 yet. For PRD-06 use the mockup's illustrative figures (they reconcile to 617.9). For every other code, hide the product and matrix views and show only the unit view until a `contribution` JSON with products is provided.
- Check banner: Σ per product = Σ per unit = Σ matrix. Loss causes link to their hidden pair and stage.
- In the live version contribution must be computed from the selected Business plan year so operating profit matches the plan; for now show the mockup's note that figures come from the K page.

## 8. Data model and admin

Migration `supabase/migrations/<timestamp>_industry_blueprints.sql` (write it; do not apply it):

- `blueprints`: `code` (pk), `name_id`, `name_en`, `group`, `stage_count`, `idx_ic_codes text[]`, `process_status`, `plan_status`, `contribution_status` (`ready|segera`), `published bool`, `current_version`, timestamps.
- `blueprint_versions`: `code`, `version`, `content_sha256`, `xlsx_r2_path`, `changelog`, `checks jsonb` (`no_client_data`, `verify_financial_model`), `published_at`; versions are immutable.
- `blueprint_modules`: many-to-many to `finance_modules`.
- RLS: public read of published rows; admin write. Publish refused server-side unless both checks are true (port the Toolkits trigger).
- Migrate or drop the `toolkits` / `toolkit_versions` tables: if production has no published toolkit rows, drop them in the same migration; otherwise keep them and write nothing destructive. Check with a read-only query first and report.
- **IDX-IC mapping**: seed `idx_ic_codes` from the IDX-IC-style codes in Factory v2 file names (`PRD-A121`, etc.). On Finance in Action company pages, show a "Blueprint for this sub-industry" link when a published blueprint matches the company's sub-industry.

Admin → Blueprints: list with the three statuses, version history, upload of the plan `.xlsx` to R2, the two mandatory checkboxes, publish/unpublish. JSON content comes from the build script, not from the admin.

## 9. Docs

- `docs/ROUTE_VERIFICATION.md`: add `/finance/blueprints`, `/finance/blueprints/:code` with tab/stage/step params, the `/finance/toolkits` redirect.
- `docs/DECISIONS.md` entry dated today: Toolkits renamed to Industry Blueprints and moved to card 06; flowcharts rendered from drawio geometry, not a viewer; Business plan reuses the FiA viewer; Factory sources stay out of the repo; BMG files excluded; three tabs; Dokumen row and risk notes removed by owner.
- Copy this prompt to `docs/prd/industry-blueprints/README.md`.

## 10. Acceptance and verification

- `npm run lint`, `tsc --noEmit`, `vitest`, `vite build` green; test-count floor raised for the new tests.
- Build script: 56 JSON files minus excluded ones, build report committed, determinism test passes.
- Playwright: index filter; card → detail; stage click opens its swimlane; Plan driver cell → "Diukur di" → Process with the step highlighted; Process driver button → Plan cell selected; editing a green cell recalculates KPIs; scenario 1/2/3 changes KPIs; Kontribusi views switch and the reconciliation reads 617.9 → 249.9 for PRD-06; `/finance/toolkits` redirects.
- Screenshots of each mockup state next to the built page (index, process with E2, plan Summary and Assumptions, kontribusi per produk and per kandang) in the PR description, with any deliberate difference explained.
- `verify-financial-model` output for each shipped plan in the PR description.
- PR description lists: preconditions checked, commands the owner must run (migration, edge function), files skipped by the build, and anything not done.

## 11. Out of scope

Business plans for the remaining 52 sub-industries; Factory v4 (per-product data); the cross-industry templates; any course or third-party template files; merging `feat/mcp-endpoint` or `claude/sharp-gates-qn1zk3` (rebase on top if either lands first); site-wide restyle.
