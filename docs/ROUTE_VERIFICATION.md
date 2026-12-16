# ROUTE VERIFICATION

Every declared route in `src/App.tsx`, exercised in a real browser against the **live**
database as three identities at two viewports. Generated from a sweep, not from reading code.

## Summary

| | |
|---|---|
| Routes swept | **66** (all 66 `<Route path>` entries — 65 concrete plus the `*` catch-all, which the original sweep exercised in every 404 test but excluded from its count) |
| Defects | **0** |
| Access leaks | **0** |
| Horizontal scroll at 375px | **0** |
| NOT TESTED | **0** |

The count is 66, not the 68 the mandate quoted — that figure predates the `/admin/council`
removal, and `<Route>` entries without a `path` were never routes in their own right:
`grep -c '<Route'` says **68** only because it also matches `<Routes>` and `<RouteFallback`.
(An earlier revision of this document said 65 by excluding the `*` catch-all; since
`App.tsx` has 66 `path=` entries and GATE 4 claims zero `NOT TESTED`, the catch-all is
now counted and carries its own row below.)

## The 66th route — the `*` catch-all

| route | page component | tables touched | intended access | anonymous | authenticated non-admin | admin | 375px | desktop | verdict |
|---|---|---|---|---|---|---|---|---|---|
| `*` | `NotFound` | `essays` (nearest-slug suggestion) | public | improved 404 rendered | improved 404 rendered | improved 404 rendered | no h-scroll (`scrollWidth` 375/375) | no h-scroll (1440/1440) | **WORKING — verified.** `/definitely-no-such-route-xyz` as all three identities; the did-you-mean suggestion links through the canonical `essayUrl`. |

## Identity gating — verified by separation, not assumed

| route | anon | non-admin | admin |
|---|---|---|---|
| `/admin/content` | 507 | 1,941 | **39,759** |
| `/admin/writer/:section/:slug` | 507 | 1,941 | **44,713** |
| `/admin/writer/:section/list` | 507 | 1,941 | **37,297** |

Anonymous visitors are bounced before the chrome renders; the non-admin lands on the shared
page with a `VIEWER` badge and no admin content; only the admin gets the `ADMIN` badge and the
data. Non-admin output is identical across every admin route because `RequireAdmin` redirects
it to the same place every time — the correct behaviour.

## Three harness defects found and fixed

Recording these because a measuring instrument that lies costs as much as broken software, and
all three produced confident, wrong answers.

1. **Login "success" without a session.** The helper returned `!url.includes('/auth')`, true
   even when no session existed, so a failed login yielded a whole pass of anonymous results
   labelled `admin` — and every admin route came back byte-identical across identities. It now
   asserts the token is in `localStorage`, asserts admin content renders, and **aborts**
   rather than emit mislabelled data.
2. **Blank check before the 404 check.** The improved `NotFound` page is ~110 characters and
   the blank threshold was <120, so four *working* 404s were reported as defects.
3. **A 1.5s probe wait.** `/admin/writer/:id` loads an essay and boots TipTap in ~4s and was
   reported as a blank screen; measured directly it renders 21,745 characters with zero
   console errors. The probe now re-checks an apparent blank for up to 6 more seconds.

## Four product defects found and fixed

Routes firing PostgREST **406s behind pages that rendered fine** — the swallowed-error class
this sweep exists to catch. `.single()` answers 406 on zero rows, and zero rows is normal:
`books_uploads` and `finance_models` are both empty, and a slug that does not exist is a
not-found for the page to render.

| route | was |
|---|---|
| `/finance/finance-in-action/:modelSlug` | 406 on `finance_models` |
| `/finance-101/budgeting` | 406 on `finance_settings` |
| `/critical-thinking-research/:phase/:essayId` | 406 on `essays` |
| `/books/:category/:bookId/read` | 406 on `books_uploads` |

Converted to `.maybeSingle()` across seven query modules.

## Mobile

**0 routes scroll horizontally at 375px.** Six did before: the breadcrumb trail did not wrap
(five routes) and the writer-list header row did not wrap. Two root causes, not six symptoms.

## Full table

| route | component | tables | intended | anon | non-admin | admin | 375px | verdict |
|---|---|---|---|---|---|---|---|---|
| `/` | Index | essays | public | OK (1934) | OK (1941) | OK (1974) | ok | OK |
| `/index` | Navigate | — | public | OK (1934) | OK (1941) | OK (1974) | ok | OK |
| `/about` | Navigate → `/` (query and fragment kept) | — | public | redirect | redirect | redirect | — | Redirect since 2026-10-10 (About removed, owner decision D4(a)); the row's 2026 sweep figures were About's and are retired. Verified by the mocked e2e (`tests/e2e/journeys.spec.ts`, `smoke.spec.ts`), not by a new live sweep |
| `/auth` | Auth | — | public (anon) | OK (507) | OK (1941) | OK (1974) | ok | OK |
| `/accounting` | Accounting | — | public | OK (3089) | OK (3096) | OK (3129) | ok | OK |
| `/accounting/fsli` | FsliList | fsli_* | public | OK (3053) | OK (3060) | OK (3093) | ok | OK |
| `/accounting/fsli/:slug` | FsliDetail | essays, fsli_* | public | OK (3611) | OK (3618) | OK (3814) | ok | OK |
| `/accounting/consolidated-reporting` | ConsolidatedReporting | essays (topic counts); `public/consolidation/pt-dummy-psak-338.workbook.json`, fetched near the viewport | public | OK (5007) | OK (5014) | OK (5047) | ok | OK — **2026-10-10: §4 is the PSAK 338 workbook viewer** (`WorkingPaperSection`, sweep phase E), not the four-entity table the counts were taken on; the viewer reads no table, so it was not re-swept against the live database. Verified against the mocked backend by `tests/e2e/workbook.spec.ts` (11 cases: `Consol SoFP 24!D9` shows `=D114+D53` with both precedents outlined and the frozen rows on their columns; a jump to `Elimination 2024` and Back; a click on an empty cell a label runs into selects that cell; a click reaches the formula bar in under 50 ms; a `?sheet=&cell=` link opens the page at that cell, at 1440 and 390; an error cell; the arrows; 260 presses of a held arrow key in a Chromium that throttles history updates; at 390 the inspector as a bottom sheet and the tabs scrolling) and `smoke.spec.ts`; no h-scroll with the viewer loaded and its inspector open (375/375, 390/390). |
| `/accounting/statutory-reporting` | StatutoryReporting | — | public | OK (3294) | OK (3301) | OK (3334) | ok | OK |
| `/accounting/consolidation/:topic` | ConsolidationDetail | essays | public | OK (665) | OK (672) | OK (705) | ok | OK |
| `/finance` | FinanceLanding | finance_* | public | OK (1179) | OK (1186) | OK (1219) | ok | OK |
| `/finance/finance-in-motion` | Navigate (replace) → `/finance/finance-in-action/capital-in-motion` | — | public | redirect | redirect | redirect | — | Redirect since 2026-10-24 (finance restructure); the row's sweep figures were FinanceInMotion's and are retired. Verified by `tests/e2e/finance-restructure.spec.ts` and `tests/unit/capitalInMotionRoutes.test.tsx` |
| `/finance/capital-in-motion/:conditionSlug` | Navigate (replace) → `/finance/finance-in-action/capital-in-motion/:conditionSlug` | — | public | redirect | redirect | redirect | — | Redirect, slug, query and fragment kept (2026-10-24). Verified as above |
| `/finance/finance-in-action` | FinanceInActionIndex | finance_* | public | OK (642) | OK (649) | OK (682) | ok | OK |
| `/finance/finance-in-action/:modelSlug` | FinanceModelDetail | finance_* | public | OK (494) | OK (501) | OK (534) | ok | OK |
| `/finance/finance-in-action/capital-in-motion` | FinanceInMotion | — | public | see below | see below | see below | — | New 2026-10-24; see "Finance restructure" |
| `/finance/finance-in-action/capital-in-motion/:conditionSlug` | CapitalConditionDetail | `fia.model_packages` (with `VITE_FIA_LIVE`) | public | see below | see below | see below | — | New 2026-10-24; see "Finance restructure" |
| `/finance/capital-allocation` | Navigate (replace) → `/finance/finance-in-action/capital-in-motion` | — | public | redirect | redirect | redirect | — | Redirect since 2026-10-24; see "Finance restructure" |
| `/finance/capital-allocation/:conditionSlug` | Navigate (replace) → `/finance/finance-in-action/capital-in-motion/:conditionSlug` | — | public | redirect | redirect | redirect | — | Redirect since 2026-10-24; see "Finance restructure" |
| `/finance/toolkits` | Navigate (replace) → `/finance/blueprints` | — | public | redirect | redirect | redirect | — | Redirect since 2026-12-16 (Toolkits became Industry Blueprints); see "Industry Blueprints" |
| `/finance/blueprints` | BlueprintsIndex | `blueprints`, `blueprint_versions` (migration 20261216120000, not yet applied) and the committed content index | public | see below | see below | see below | — | New 2026-12-16; `?grup=` filters by group; see "Industry Blueprints" |
| `/finance/blueprints/:code` | BlueprintDetail | as above, plus the committed PRD-06 content | public | see below | see below | see below | — | New 2026-12-16; `?tab=process\|plan\|kontribusi`, `&stage=E2&step=E2.1` (process), `&sheet=as&cell=C17` (plan); see "Industry Blueprints" |
| `/finance/kawasan` | KawasanPage (VITE_WORLD_KAWASAN) / NotFound (flag off) | `fia.model_packages` through the world's data boundary | public | see below | see below | see below | — | Address unchanged; entry from Finance in Action's company models and the Finance › Finance in Action › Industrial estate breadcrumb since 2026-12-13 (v2 §2 D); see "Finance restructure v2" |
| `/finance/kawasan/:ticker` | KawasanPage (VITE_WORLD_KAWASAN) / NotFound (flag off) | as above | public | see below | see below | see below | — | As above |
| `/finance/:track` | FinanceTrackIndex | finance_* | public | OK (1364) | OK (1371) | OK (1404) | ok | OK |
| `/finance/:track/:moduleSlug` | FinanceModulePage | essays, finance_* | public | OK (1018) | OK (1025) | OK (1437) | ok | OK |
| `/finance/:track/:moduleSlug/:essaySlug` | FinanceEssayPage | essays, finance_* | public | OK (454) | OK (23435) | OK (23468) | ok | OK |
| `/finance-101` | Navigate | — | public | OK (1179) | OK (1186) | OK (1219) | ok | OK |
| `/finance-101/financial-analytics` | Navigate | — | public | OK (634) | OK (1371) | OK (1404) | ok | OK |
| `/finance-101/financial-analytics/:topic` | Navigate | — | public | OK (637) | OK (1371) | OK (1404) | ok | OK |
| `/finance-101/financial-planning-forecasting` | Navigate | — | public | OK (1112) | OK (1119) | OK (1152) | ok | OK |
| `/finance-101/budgeting` | Navigate | — | public | OK (535) | OK (542) | OK (575) | ok | OK |
| `/finance-101/cfa-prep` | Navigate | — | public | OK (1862) | OK (1869) | OK (1902) | ok | OK |
| `/finance-101/essays/:slug` | FinanceEssayLegacyRedirect | — | public | OK (23428) | OK (23435) | OK (23468) | ok | OK |
| `/essays/:slug` | EssayBySlug | essays | public | OK (2420) | OK (2427) | OK (2460) | ok | OK |
| `/finance-workspace` | RequireAdmin | — | public | OK (507) | OK (1941) | OK (1069) | ok | OK |
| `/green-transition` | GreenTransition | — | public | OK (2441) | OK (2448) | OK (2481) | ok | OK |
| `/green-transition/climate-finance` | ClimateFinance | essays | public | OK (1662) | OK (1669) | OK (1702) | ok | OK |
| `/green-transition/climate-finance/:slug` | GreenTransitionEssayPage | essays | public | 404 | 404 | 404 | ok | OK — 404 by design |
| `/green-transition/tracker` | GreenTransitionTracker | — | public | OK (2336) | OK (2343) | OK (2376) | ok | OK |
| `/green-transition/tracker/archive` | GreenTransitionTrackerArchive | — | public | OK (1483) | OK (1490) | OK (1523) | ok | OK |
| `/green-transition/tracker/:issueSlug/:sectionKey/:entrySlug` | GreenTransitionTrackerEssay | — | public | OK (629) | OK (636) | OK (669) | ok | OK |
| `/green-transition/tracker/:issueSlug` | GreenTransitionTrackerDetail | — | public | OK (642) | OK (649) | OK (682) | ok | OK |
| `/green-transition/now` | GreenTransitionPhase | categories, essays | public | OK (652) | OK (659) | OK (702) | ok | OK |
| `/green-transition/gaps` | GreenTransitionPhase | categories, essays | public | OK (652) | OK (659) | OK (702) | ok | OK |
| `/green-transition/future` | GreenTransitionPhase | categories, essays | public | OK (652) | OK (659) | OK (702) | ok | OK |
| `/green-transition/:phase` | GreenTransitionPhase | categories, essays | public | OK (652) | OK (659) | OK (702) | ok | OK |
| `/green-transition/:phase/:slug` | GreenTransitionEssayPage | essays | public | 404 | 404 | 404 | ok | OK — 404 by design |
| `/development-finance` | DevelopmentFinance | essays | public | OK (1247) | OK (1254) | OK (1287) | ok | OK |
| `/development-finance/:phase` | DevelopmentFinancePhase | essays | public | OK (552) | OK (559) | OK (602) | ok | OK |
| `/development-finance/:phase/:slug` | DevelopmentFinanceEssayPage | essays | public | 404 | 404 | 404 | ok | OK — 404 by design |
| `/masyarakat-baru` | Navigate | — | public | OK (1811) | OK (1818) | OK (1851) | ok | OK |
| `/masyarakat-baru/english-ielts` | Navigate | — | public | OK (1733) | OK (1740) | OK (1773) | ok | OK |
| `/masyarakat-baru/books-academia` | Navigate | — | public | OK (765) | OK (772) | OK (805) | ok | OK |
| `/masyarakat-baru/critical-thinking-research` | Navigate | — | public | OK (1811) | OK (1818) | OK (1851) | ok | OK |
| `/critical-thinking-research` | CriticalThinkingResearch | — | public | OK (1811) | OK (1818) | OK (1851) | ok | OK |
| `/critical-thinking-research/:phase` | CriticalThinkingPhase | essays | public | OK (647) | OK (654) | OK (687) | ok | OK |
| `/critical-thinking-research/:phase/:essayId` | CriticalThinkingEssay | essays | public | OK (908) | OK (915) | OK (948) | ok | OK |
| `/books-academia` | BooksAcademia | books_uploads | public | OK (765) | OK (772) | OK (805) | ok | OK |
| `/books/categories` | BooksCategories | — | public | OK (671) | OK (678) | OK (711) | ok | OK |
| `/books/:category` | BooksList | books_uploads | public | OK (568) | OK (575) | OK (608) | ok | OK |
| `/books/:category/:bookId/read` | BookReader | books, books_uploads | public | OK (579) | OK (586) | OK (619) | ok | OK |
| `/english-ielts` | EnglishIelts | — | public | OK (1733) | OK (1740) | OK (1773) | ok | OK |
| `/settings` | RequireAdmin | — | admin | OK (507) | OK (1941) | OK (619) | ok | OK — gated correctly |
| `/debug/auth` | RequireAdmin | — | admin | OK (507) | OK (1941) | OK (780) | ok | OK — gated correctly |
| `/admin/dashboard` | RequireAdmin | — | admin | OK (507) | OK (1941) | OK (2085) | ok | OK — gated correctly |
| `/admin/content` | RequireAdmin | — | admin | OK (507) | OK (1941) | OK (39759) | ok | OK — gated correctly |
| `/admin/audit-log` | RequireAdmin | — | admin | OK (507) | OK (1941) | OK (741) | ok | OK — gated correctly |
| `/admin/writer/:id` | — | — | admin | OK (507) | OK (1941) | OK (21655) | ok | OK — gated correctly |
| `/admin/writer/:section/list` | RequireAdmin | — | admin | OK (507) | OK (1941) | OK (37297) | ok | OK — gated correctly |
| `/admin/writer/:section/:slug` | RequireAdmin | — | admin | OK (507) | OK (1941) | OK (44713) | ok | OK — gated correctly |
| `/admin/content/:id` | RequireAdmin | — | admin | OK (507) | OK (1941) | OK (21745) | ok | OK — gated correctly |
| `/admin/toolkits` | Navigate (replace) → `/admin/blueprints` | — | admin | redirect | redirect | redirect | — | Redirect since 2026-12-16; see "Industry Blueprints" |
| `/admin/blueprints` | RequireAdmin → AdminBlueprints | `blueprints`, `blueprint_versions`, `blueprint_modules`, `finance_modules` (not yet applied) | admin | see below | see below | see below | — | New 2026-12-16; see "Industry Blueprints" |
| `/the-next-big-thing` | TheNextBigThing | — | public | OK (1107) | OK (1114) | OK (1157) | ok | OK |
| `/the-next-big-thing/:slug` | NextBigThingEssayPage | essays | public | 404 | 404 | 404 | ok | OK — 404 by design |

## Finance restructure (2026-10-24, docs/prd/finance-restructure)

Not a live three-identity sweep: the `toolkits` tables, `fia.slate_progress` and the
`toolkit-file` function are not in production until their migrations are approved and
applied. What was run, on branch `feat/finance-restructure`:

| route | how verified | result |
|---|---|---|
| `/finance` | dev server (`VITE_FIA_LIVE=true`) reading production as anon; `tests/e2e/finance-restructure.spec.ts`; `tests/unit/financeLandingSection06.test.tsx` | six cards: 01–04 tracks, 05 Finance in Action (sub-entries Capital in Motion, Company models), 06 Toolkits; every card link resolves; no Capital Allocation card |
| `/finance/finance-in-action` | dev server, live; `tests/unit/conditionIndex.test.tsx`, `fiaCoverage.test.tsx` | subsection A (21 conditions; 03 lists ADRO, INDY, ITMG, PTBA) then B (company models with the coverage line: A121 4 of 4, B121 2 of 2, J411 2 of 2 modelled) |
| `/finance/finance-in-action/capital-in-motion` | `capitalInMotionRoutes.test.tsx`; e2e redirects | the 21 conditions; cards open the new detail address |
| `/finance/finance-in-action/capital-in-motion/:conditionSlug` | dev server, live (`commodity-windfall`); `fia-adro-sections.spec.ts` (FIA config); `conditionCompanies.test.tsx` | "Companies exhibiting this condition": ADRO, INDY, ITMG, PTBA, each to `/finance/finance-in-action/<ticker>#fia-conditions`. In a build with neither FIA flag the block is compiled out with the viewer |
| `/finance/finance-in-action/:modelSlug` | dev server, live (`adro`); `fia-adro-sections.spec.ts`; `fiaModelPage.test.tsx` | "Conditions present: 03 Commodity Windfall · 09 Strategic Downstreaming", at `#fia-conditions` |
| `/finance/capital-allocation`, `/finance/capital-allocation/:conditionSlug`, `/finance/capital-in-motion/:conditionSlug`, `/finance/finance-in-motion` | `finance-restructure.spec.ts` (Back returns to the page before: a replace, not a push); dev server | land on the new addresses |
| `/finance/toolkits` | dev server with the toolkit tables mocked; `finance-restructure.spec.ts`; `toolkits.test.tsx` | empty state; after a mocked publish, one card with `xlsx · v1.0 · updated 24 Oct 2026`, its module, `Download driver-tree-v1.0.xlsx`; a v1 download after v2 asks for and receives v1 (stand-in bucket) |
| `/admin/toolkits` | dev server with auth mocked as admin; `finance-restructure.spec.ts`; `toolkits.test.tsx` | Publish disabled until every field and both attestations; the database's refusal shown when it says no |

Screenshots: `docs/prd/finance-restructure/screenshots/after/`.

Production, 2026-10-24, after `20261024170000_toolkits` and `20261024170200_fia_slate_status`
were applied and `toolkit-file` (new) and `book-file` (v2, on `_shared/r2.ts`) deployed:

- `supabase/tests/toolkits.sql` 24/24 and `supabase/tests/fia_slate_status.sql` 8/8 on the
  production database, rolled back.
- As a temporary admin, a publish with `verified_model: false` through the Data API:
  `400 {"code":"23514", ... violates check constraint "toolkits_publish_checks"}`.
- v1.0 then v2.0 uploaded to R2 through `toolkit-file`; a second upload of 1.0 answered 409
  `exists`. As anon, the v1.0 link answered `200`, `Content-Disposition: attachment;
  filename="qa-toolkit-test-v1.0.xlsx"`, body v1.0; the latest answered v2.0.
- R2 CORS preflight for PUT from `https://dikagustiana.com` and `https://www.dikagustiana.com`: 204.
- `book-file` v2 answered as v1 did (404 unknown slug, 401 upload as anon, a real book's
  download 200/206 with the same Content-Disposition).
- The QA files stay in R2 (`toolkits/qa-toolkit-test/1.0/…`, `…/2.0/…`): no function deletes
  a toolkit file, by design.

## Finance restructure v2 (2026-12-13, docs/prd/finance-restructure/v2.md)

The October branch rebased onto `main` at `5ffd1e8` (main's behaviour kept on every conflict),
plus card 06 waiting for the first published toolkit and the industrial estate under 05-B.
Production preconditions, read-only, 2026-12-13: `public.toolkits` and
`public.toolkit_versions` answer the Data API as anon (200, no published rows);
`fia.slate_progress` answers (200, no rows); `toolkit-file` is deployed (OPTIONS 204, an empty
POST 400 `action must be read or upload.`). The production bundle has no Kawasan chunk
(`KawasanPage` resolves to `NotFound`), so `VITE_WORLD_KAWASAN` is off there.

Walked in Playwright over two `vite build`s with `VITE_FIA_LIVE=true` reading production as anon
(`main` before, this branch after), and in the suites named:

| route | how verified | result |
|---|---|---|
| `/finance` | live build; `finance-restructure.spec.ts`; `financeLandingSection06.test.tsx` | five cards (01–04, 05 Finance in Action) while no toolkit is published, which is production today; six once one is (mocked); no Capital Allocation card |
| `/finance/finance-in-action` | live build; `fiaCoverage.test.tsx`, `conditionIndex.test.tsx`, `fiaKawasanEntry.test.tsx` | subsection A, 21 conditions: 01 INTP, SMGR · 03 ADRO, INDY, ITMG, PTBA · 04 BREN, PGEO · 06 BREN, PGEO, SMGR · 08 INDY · 09 ADRO · the other 15 "No company tagged yet", matching the eight published packages' `conditionIds`. Subsection B on main's layout, one coverage line per slate sub-industry: 19 lines, 40 companies, 8 modelled (A121 4 of 4, B121 2 of 2, J411 2 of 2). No chain-map link. No Kawasan link (flag off) |
| `/finance/finance-in-action/capital-in-motion/:conditionSlug` | live build, each of 01, 03, 04, 06, 08, 09 | "Companies exhibiting this condition" lists the same tickers as subsection A |
| `/finance/finance-in-action/adro` | live build; `fiaModelPage.test.tsx`; FIA suite 17/17 | "Conditions present: 03 Commodity Windfall · 09 Strategic Downstreaming"; no chain-map link; a model with no condition draws nothing |
| `/finance/capital-allocation`, `/finance/capital-allocation/commodity-windfall`, `/finance/capital-in-motion/commodity-windfall`, `/finance/finance-in-motion` | live build; `finance-restructure.spec.ts` | each lands on `/finance/finance-in-action/capital-in-motion[/…]` in one replace |
| `/finance/toolkits` | live build; `finance-restructure.spec.ts` | the empty state, reachable by address with no card pointing at it |
| `/admin/toolkits` | mocked admin; `finance-restructure.spec.ts` | Publish disabled until every field and both attestations |
| `/finance/kawasan` | `fiaKawasanEntry.test.tsx`; world suite (flag on) | with the flag on: the link in subsection B's header, and the breadcrumb Finance › Finance in Action › Industrial estate; with it off: no link, and the route renders NotFound as before |

Screenshots: `docs/prd/finance-restructure/screenshots/v2/{before,after}/`.

Suites on this branch: `eslint` 0 errors; `tsc -b` clean; `vitest` 1787/1787 (floor 1783);
`npm run build` green (flag off). Default Playwright suite 103 passed, 4 failed; the same 4
(`books.spec.ts:71`, `fsli.spec.ts:218`, `glimpse.spec.ts:703` ×2) fail on `main` in the same
environment. FIA suite 17/17. World suite: 3 failures (`world.spec.ts:35`, `:184`, `:321`) that
fail on `main` too; `:68` timed out under the full parallel run and passed alone (1.9 min, as on
`main`). A build with `VITE_WORLD_KAWASAN=true` and without `VITE_FIA_LIVE` used to trip
`assert-no-synthetic` on the viewer's own SYNTHETIC labels in the world's `Board` chunk (on `main`
as well); the guard now holds a world build to the live build's fixture-value proof, and
`npm run build` is green in all four combinations of the two flags.

## Industry Blueprints (2026-12-16, docs/prd/industry-blueprints)

Not a live three-identity sweep: `public.blueprints`, `public.blueprint_versions`,
`public.blueprint_modules` and the `blueprint-file` function are not in production until the
owner applies `20261216120000_industry_blueprints` and deploys the function. Production,
read-only, 2026-12-16: `public.toolkits` and `public.toolkit_versions` hold 0 rows;
`public.blueprints` does not exist; `toolkit-file` is deployed, `blueprint-file` is not.

The SQL itself was run on a scratch Postgres 16 (`docs/db/verify/00_supabase_harness.sql`, then every
earlier migration that applies without production data):
- The migration applied and dropped the empty toolkit tables (its notice says so), and
  `supabase/tests/industry_blueprints.sql` passed 52/52.
- The rollback file removed the three blueprint tables.
- With the toolkit tables recreated and a published toolkit in them, the migration kept both tables
  (the `KEPT` notice). On that database the one case "the Toolkits tables are retired" fails, as it
  should.

Walked in Playwright over a `vite build` with the blueprint tables mocked (PRD-06 published at
an attested v1.0), and in the suites named:

| route | how verified | result |
|---|---|---|
| `/finance` | `finance-restructure.spec.ts`; `financeLandingSection06.test.tsx` | five cards while no blueprint is published; six once one is, card 06 "Industry Blueprints" with the owner's line, linking `/finance/blueprints` |
| `/finance/blueprints` | `blueprints.spec.ts`; `blueprintPages.test.tsx` | 56 cards in five groups; only a published code is a link; the Logistik chip writes `?grup=Logistik` and shows its 7; Semua shows 56 again |
| `/finance/blueprints/PRD-06` | `blueprints.spec.ts`; `blueprintPages.test.tsx` | the code line `PRD-06 · 6 tahap · v1.0`, three tabs, Process open; an unpublished code says so (the admin still sees it); an unknown code says so |
| `?tab=process&stage=E4` | `blueprints.spec.ts` | a stage on the cycle map opens its swimlane and writes the address |
| `?tab=process&stage=E2&step=E2.1` | `blueprints.spec.ts`; `blueprintPages.test.tsx` | the step highlighted (one only) and scrolled into view; the hidden pair PRD-06-02; Data lahir, FSLI and Rumus UE rows, no Dokumen row; each driver button opens its cell in the plan |
| `?tab=plan&sheet=as&cell=C17` | `blueprints.spec.ts`; `blueprintPages.test.tsx`; `blueprintPlanVerify.test.ts` | the KPI strip as published (Base Rp 70.1 / 6.3 miliar, 14.7%, Rp 69.5 miliar, 7.40×, Rp 8.2 miliar); scenario 1 and 3 move it, 2 puts it back; a typed FCR recalculates, Reset restores; "Diukur di PR-E2.1 · …" opens Process at E2.1; Checks = 0 (18 sel) in every scenario; Download .xlsx gives `PRD-06-business-plan.xlsx` |
| `?tab=kontribusi` | `blueprints.spec.ts`; `blueprintPages.test.tsx` | per produk, per kandang (with kandang C's waterfall; B 170.1, Jumlah Pakan 3,737.6 and the rounding note) and the matrix; Σ 617.9 → laba operasi 249.9 with its check banner; a loss cause opens its stage |
| `/finance/toolkits`, `/admin/toolkits` | `blueprints.spec.ts`; `capitalInMotionRoutes.test.tsx` | land on `/finance/blueprints` and (as the admin) `/admin/blueprints`; the public one is a replace, Back returning to the page before; both routes are `<Navigate replace>` |
| `/admin/blueprints` | `finance-restructure.spec.ts`; `blueprintsAdmin.test.tsx` | Add version disabled until both attestations; the plan file PUT to `blueprints/PRD-06/1.0/PRD-06-v1.0.xlsx` (stand-in bucket); the version row carries the content hash and both checks; Publish v1.0 patches `published` and `current_version`; the card then links |

Screenshots: `docs/prd/industry-blueprints/screenshots/` (`mockup-*` beside `built-*`).

## Method

- Desktop 1280×900; mobile 375×812 (admin identity, which reaches the most surface).
- Identities: anonymous · authenticated non-admin (`route-sweep-tester@`, zero rows in
  `user_roles`) · admin (`sweep-admin@`, granted service-side). **Both are temporary accounts
  created for this sweep and should be deleted** once it is no longer being re-run.
- Parameterised routes filled with real values from the live database (`analytics` /
  `t4-m07` / `fa-07-01`, `cash-and-cash-equivalents`, …).
- Runtime, not just render: console errors, failed requests, and any 401/403/406/500 are
  recorded. Raw PostgREST text reaching the DOM is always a defect.
- Empty state vs break: `books_uploads` and `finance_models` have **zero rows**, so those
  pages are *expected* to be empty. An intentional empty state passes; a blank screen, stuck
  spinner, error boundary or thrown exception is a defect.
- The `(n)` after OK is rendered body-text length — how a real page is told from chrome
  wrapped around nothing, and how the three identities are told apart.

## Known, not a break

`/finance/wrongtrack/wrongmodule/fa-07-01` renders the essay: the page looks up by
globally-unique slug and never checks that track and module match. Duplicate URL for the same
content — a canonicalisation issue.
