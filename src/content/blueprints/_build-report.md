# Industry Blueprints build report

Not yet built from the Flowchart Factory. `npm run build:blueprints` reads
`content-src/flowchart-factory/v3/56-sub-industri/` (never committed: the drawio
files are the owner's) and overwrites this file with its per-file report: codes
built, stages and steps found, files skipped and why.

Until that run, the content here is transcribed from the approved mockup
(`docs/prd/industry-blueprints/mockup/`), and every file says so
(`"origin": "mockup"`):

| File | What it holds | Source |
|---|---|---|
| `index.json` | the 56 sub-industries: code, names, group, stage count, tab status | the mockup's index page |
| `PRD-06.json` | Unggas dan telur: cycle map, six stages with their steps, hidden pairs, driver tree, FSLI map | the mockup's Process tab |
| `plans/PRD-06.ts` | the business plan: four sheets, every row, default and formula | the mockup's `buildWorkbook()` |
| `contribution/PRD-06.ts` | per produk, per kandang, the matrix and the reconciliation | the mockup's Kontribusi tab |

Files skipped: none read. The build skips any file whose name contains `BMG`
or `kasus` without opening it (client-derived), and `tests/unit/blueprintsBuild.test.ts`
proves the rule on synthetic placeholders.
