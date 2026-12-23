# TB-BP-IDX: layered trial-balance and business-plan templates

Source material for Industry Blueprints. Nothing here is wired into the site: no route, build step or test reads this folder.

## What this is
- A verbatim copy of `RILIS-TB-BP-IDX-FASE7-KERJA-11.zip` (save point "Fase 7 kerja 11", 22 December 2026): 6,719 files. This `README.md` is the only file added.
- 80 sub-industry packages (56 original, 24 new) covering 113 of 130 IDX-IC codes. Out of scope: banks, financing, securities, insurance and investment products.
- Three layers: one general layer, 12 engines (distribution, job-order manufacturing, process, biological assets, capacity-bound services, fleet, projects, outsourced labour, holding, subscription, property development, agency and client money), and one sub-industry layer per package.
- Each package has a three-statement workbook (`workbook/`, 81 files) and a three-month hand-computed answer key prepared apart from the calculation engine.
- The contents are in Indonesian. Start with `BACA-RILIS.md`, then `STATUS.md`. Open findings are in `kerja/TEMUAN-KERJA-11.md`.

## Status
- Everything is a PROPOSAL. Every figure is DUMMY data. There is no real company data.
- The owner has not yet ruled on the decision list in `STATUS.md`.
- The answer keys show that the engine computes what the written policy says. They do not show that each formula is right as accounting.

## Checks run on 22 December 2026
- Registry built twice with the same checksum; 80 packages, 0 failures.
- Statement lines and accounts against the keys: 35,235 of 35,304 match. Detail cells: 39,055 of 39,060. The differences are older, classified ones.
- Mutation test: 1,927 of 1,927 deliberately broken formulas caught, across 73 packages.
- Workbooks against the engine: 89 workbooks, 0 formula errors, 259,755 of 259,755 cells match.
- Forbidden-name scan of the release, workbook contents included: 8,464 files, 0 hits.

## Notes
- The scripts write the path `/home/claude`. To run them, place the folder's contents at that path (see `BACA-RILIS.md`).
- The working save point and its four sensitive files are not part of this release.
