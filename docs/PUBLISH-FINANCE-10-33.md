# Terbit Essay Finance 10–33: inventaris (langkah 1)

Dibuat 11 Des 2026. Langkah 1 hanya membaca. Belum ada yang ditulis ke database.

Sumber: salinan `Essay Finance 10-33 (11 Des 2026)` (zip yang diunggah). Folder `C:\Users\USER\writing\` tidak terjangkau dari sesi cloud ini. Sebelum impor, cocokkan dulu dengan sumber utama (misalnya md5 per file).

## Yang perlu diketahui dulu

1. **Database tidak bisa dibaca dari sesi ini.** Sesi ini tidak punya alat Supabase MCP, dan jaringannya menolak `asypkbkiebjvvpimewfp.supabase.co` dan `www.dikagustiana.com`. Jadi kolom "stub DB" di bawah adalah **perkiraan dari migration di repo**, bukan dari baris di database. Id dan status stub belum diperiksa.
2. **Code essay tidak sama dengan code stub.** Stub di `20260731070000_framework_v2_curriculum.sql` bernomor `ff-{urutan module}-{nn}`. Urutan itu adalah `sort_order`, bukan label module. M08A=8, M08B=9, M09=10, M10=11, M11=12. Essay memakai `fu-{label}-{nn}`. Kalau dicocokkan mentah lewat `code`, hasilnya salah: `fu-09-01` (Three-Statement Model) akan jatuh ke stub `ff-09-01` (DuPont). Saya mencocokkan lewat module + urutan, lalu memeriksa judulnya. **Ke-24 essay cocok satu-satu dengan stub `ff-05-01` … `ff-12-03`. Tidak ada essay tanpa stub dan tidak ada stub ganda.**
3. **Slug.** Migration `slug_unique_code_column_human_slugs` (sudah diterapkan di DB, tapi tidak ada di repo) mengganti slug stub menjadi bagian judul sebelum titik dua, di-slugify, maksimal 60 karakter. Code pindah ke `essays.code`. Saya menghitung ulang dengan aturan itu. **6 dari 24 slug essay sudah sama dengan slug stub; 18 berbeda.** URL kanonik sekarang tiga segmen, `/finance/fundamentals/{slug}` (route `FinanceTrackChild`), sama bentuknya dengan `url` di front matter. Di repo tidak ada yang bentrok dengan slug tujuan; di DB belum dicek.
4. **Ada pola impor yang lebih baru daripada IMPORT_TEST.** `scripts/accounting-import/` (12 Okt 2026) mengubah Markdown menjadi HTML/JSON TipTap memakai skema aplikasi sendiri. Skrip itu menolak seluruh batch kalau ada tabel, blockquote, teks atau angka yang hilang atau berubah, menulis SQL upsert per essay beserta satu revisi `migration`, dan tidak pernah menyetel status terbit. Saya usul memakai pola ini, disesuaikan untuk Finance (lihat "Penanganan").
5. Sebagian besar daftar perbaikan di IMPORT_TEST §6 sudah usang. Editor sekarang mendukung H1–H6, tabel (`@tiptap/extension-table`, dengan colspan/rowspan), blockquote, footnote, math (KaTeX) dan gambar (`src/lib/tiptap/extensions.ts`). Di halaman terbit, tabel lebar bergulir di wadahnya sendiri (`ArticleBody.tsx:382`).

## Tabel per essay

| No | code (essay) | stub DB (perkiraan) | slug essay → URL tujuan | slug stub saat ini (perkiraan) | module | kata (total / badan) | tabel (jml / kolom maks) | blockquote rumus / kutipan / lain | catatan |
|---|---|---|---|---|---|---|---|---|---|
| 10 | `fu-05-01` | `ff-05-01` | `/finance/fundamentals/fcff-vs-fcfe` | `fcff-vs-fcfe` ✓ | t1-m05 | 7,092 / 5,819 | 5 / 6 | 16 / 0 / 0 | badan 5.524 kata (di atas 4.800, sudah disetujui); model PGEO v0.5 |
| 11 | `fu-05-02` | `ff-05-02` | `/finance/fundamentals/terminal-value-architecture` | `terminal-value-architecture` ✓ | t1-m05 | 5,350 / 4,269 | 5 / 5 | 9 / 0 / 0 | model PGEO v0.5 |
| 12 | `fu-05-03` | `ff-05-03` | `/finance/fundamentals/multiples-as-compressed-dcf` | `multiples-as-compressed-dcf-models` | t1-m05 | 4,958 / 4,280 | 5 / 6 | 15 / 0 / 0 | slug beda |
| 13 | `fu-05-04` | `ff-05-04` | `/finance/fundamentals/sum-of-the-parts-holding-discount` | `sum-of-parts-valuation-in-conglomerate-and-holding-company-s` | t1-m05 | 4,815 / 4,154 | 3 / 6 | 14 / 0 / 0 | slug beda |
| 14 | `fu-06-01` | `ff-06-01` | `/finance/fundamentals/diversification-free-lunch` | `diversification-as-a-free-lunch` | t1-m06 | 4,859 / 4,347 | 4 / 7 | 19 / 0 / 0 | slug beda |
| 15 | `fu-06-02` | `ff-06-02` | `/finance/fundamentals/systematic-vs-idiosyncratic-risk` | `systematic-risk-vs-idiosyncratic-risk` | t1-m06 | 4,517 / 3,897 | 3 / 6 | 12 / 0 / 0 | slug beda |
| 16 | `fu-06-03` | `ff-06-03` | `/finance/fundamentals/portfolio-theory-under-non-normal-distributions` | `portfolio-theory-under-non-normal-distributions` ✓ | t1-m06 | 5,922 / 5,124 | 8 / 7 | 13 / 0 / 0 |  |
| 17 | `fu-07-01` | `ff-07-01` | `/finance/fundamentals/capital-asset-pricing-model` | `the-capital-asset-pricing-model` | t1-m07 | 5,995 / 5,296 | 6 / 6 | 7 / 0 / 0 | slug beda |
| 18 | `fu-07-02` | `ff-07-02` | `/finance/fundamentals/fama-french-factor-models` | `fama-french-three-factor-and-five-factor-models` | t1-m07 | 6,317 / 5,514 | 5 / 8 | 7 / 0 / 0 | slug beda; tabel lebar (8 kolom) |
| 19 | `fu-07-03` | `ff-07-03` | `/finance/fundamentals/beta-estimation-in-practice` | `beta-estimation-in-practice` ✓ | t1-m07 | 5,656 / 4,823 | 7 / 6 | 2 / 0 / 0 | label module front matter "T1-M07 Cost of Capital" ≠ judul module DB |
| 20 | `fu-08a-01` | `ff-08-01` | `/finance/fundamentals/revenue-recognition-accruals` | `revenue-recognition-and-accruals-engineering` | t1-m08a | 5,722 / 4,862 | 2 / 3 | 17 / 0 / 0 | slug beda; nomor code ≠ stub (fu-08a-01 vs ff-08-01) |
| 21 | `fu-08a-02` | `ff-08-02` | `/finance/fundamentals/off-balance-sheet-financing` | `off-balance-sheet-financing-and-liability-concealment` | t1-m08a | 5,676 / 4,829 | 2 / 6 | 10 / 0 / 0 | slug beda; nomor code ≠ stub (fu-08a-02 vs ff-08-02) |
| 22 | `fu-08a-03` | `ff-08-03` | `/finance/fundamentals/cash-flow-statement-truth-document` | `cash-flow-statement-as-the-truth-document` | t1-m08a | 5,201 / 4,488 | 4 / 6 | 4 / 0 / 0 | slug beda; nomor code ≠ stub (fu-08a-03 vs ff-08-03) |
| 23 | `fu-08b-01` | `ff-09-01` | `/finance/fundamentals/dupont-decomposition` | `dupont-decomposition-as-a-strategic-diagnostic` | t1-m08b | 5,136 / 4,498 | 7 / 8 | 1 / 0 / 0 | slug beda; tabel lebar (8 kolom); nomor code ≠ stub (fu-08b-01 vs ff-09-01) |
| 24 | `fu-08b-02` | `ff-09-02` | `/finance/fundamentals/profitability-across-income-statement` | `profitability-analysis-across-the-income-statement` | t1-m08b | 5,638 / 4,778 | 6 / 8 | 1 / 0 / 0 | slug beda; tabel lebar (8 kolom); nomor code ≠ stub (fu-08b-02 vs ff-09-02) |
| 25 | `fu-08b-03` | `ff-09-03` | `/finance/fundamentals/distress-prediction` | `distress-prediction-from-financial-statements` | t1-m08b | 5,268 / 4,427 | 5 / 9 | 1 / 0 / 0 | slug beda; tabel lebar (9 kolom); nomor code ≠ stub (fu-08b-03 vs ff-09-03) |
| 26 | `fu-09-01` | `ff-10-01` | `/finance/fundamentals/three-statement-model` | `the-three-statement-model-as-an-epistemological-framework` | t1-m09 | 6,269 / 5,173 | 8 / 7 | 0 / 4 / 1 | slug beda; References di H3; model PGEO v0.5; nomor code ≠ stub (fu-09-01 vs ff-10-01) |
| 27 | `fu-09-02` | `ff-10-02` | `/finance/fundamentals/free-cash-flow-derivation` | `free-cash-flow-derivation` ✓ | t1-m09 | 6,038 / 5,056 | 5 / 7 | 0 / 5 / 1 | References di H3; model PGEO v0.5; nomor code ≠ stub (fu-09-02 vs ff-10-02) |
| 28 | `fu-09-03` | `ff-10-03` | `/finance/fundamentals/integrated-forecasting-uncertainty` | `integrated-forecasting-under-uncertainty` | t1-m09 | 6,183 / 5,212 | 8 / 8 | 0 / 1 / 1 | slug beda; tabel lebar (8 kolom); References di H3; model PGEO v0.5; nomor code ≠ stub (fu-09-03 vs ff-10-03) |
| 29 | `fu-10-01` | `ff-11-01` | `/finance/fundamentals/cash-conversion-cycle` | `the-cash-conversion-cycle-as-a-capital-decision` | t1-m10 | 5,758 / 4,818 | 1 / 5 | 1 / 0 / 0 | slug beda; nomor code ≠ stub (fu-10-01 vs ff-11-01) |
| 30 | `fu-10-02` | `ff-11-02` | `/finance/fundamentals/working-capital-tradeoffs` | `receivables-payables-and-inventory-trade-offs` | t1-m10 | 5,778 / 4,793 | 2 / 6 | 1 / 0 / 0 | slug beda; line ending campur CRLF/LF; nomor code ≠ stub (fu-10-02 vs ff-11-02) |
| 31 | `fu-11-01` | `ff-12-01` | `/finance/fundamentals/npv-foundational-criterion` | `npv-as-the-foundational-capital-allocation-criterion` | t1-m11 | 6,273 / 5,128 | 6 / 9 | 0 / 0 / 1 | slug beda; tabel lebar (9 kolom); References di H3; judul panjang; In brief tanpa garis `---`; model PGEO v0.5; nomor code ≠ stub (fu-11-01 vs ff-12-01) |
| 32 | `fu-11-02` | `ff-12-02` | `/finance/fundamentals/incremental-cash-flow-analysis` | `incremental-cash-flow-analysis` ✓ | t1-m11 | 6,088 / 5,098 | 7 / 6 | 0 / 0 / 1 | References di H3; judul panjang; In brief tanpa garis `---`; model PGEO v0.5; nomor code ≠ stub (fu-11-02 vs ff-12-02) |
| 33 | `fu-11-03` | `ff-12-03` | `/finance/fundamentals/capital-rationing-mutually-exclusive` | `capital-rationing-and-mutually-exclusive-projects` | t1-m11 | 6,146 / 5,157 | 7 / 9 | 0 / 0 / 1 | slug beda; tabel lebar (9 kolom); References di H3; judul panjang; In brief tanpa garis `---`; model PGEO v0.5; nomor code ≠ stub (fu-11-03 vs ff-12-03) |

Total: 136.655 kata di luar front matter (sudah termasuk In brief, Least-confident dan References), 121 tabel.
Kolom "badan" = teks sebelum `### Least-confident assertions`.

Isi yang **tidak ada** di ke-24 essay: footnote (0), gambar (0), tautan (0), HTML mentah (0), heading H4+ (0). *Koreksi sesudah langkah 2:* sensus awal melewatkan persamaan LaTeX dalam blok ```` ```latex ```` (essay 10: 4, essay 12: 1) dan tanda `*` yang dipakai sebagai simbol (lihat bawah).

## Elemen dan usulan penanganan

| elemen | di mana | didukung? | usulan (hanya format, isi tidak diubah) |
|---|---|---|---|
| H1 judul + deck miring | semua | ya | Diangkat ke kolom `title` dan `snippet`/`presentation.deck`, lalu dibuang dari badan (pola accounting). Impor berhenti kalau H1/deck tidak sama persis dengan front matter (24/24 sama). |
| Heading `##` / `###` | semua | ya | **Tidak diturunkan.** IMPORT_TEST menurunkan H1→h2 karena sumbernya memakai H1 untuk bagian; essay ini memakai H1 hanya untuk judul, jadi `##`→h2 dan `###`→h3 sudah benar. Mengikuti IMPORT_TEST secara harfiah (H2→h3) akan membuat semua bagian jadi h3 tanpa h2. |
| Blok **In brief** | semua (3 butir; 26–28: 4 butir) | ya | Tetap di badan, dan butirnya juga disalin ke `presentation.key_takeaways` (lolos gate ≥3 takeaway, sama dengan pola accounting). 31–33 tidak punya garis `---` sesudah In brief, jadi pembacanya perlu dilonggarkan untuk itu. |
| Tabel (sampai 9 kolom) | semua | ya | Tabel Markdown → tabel TipTap. Jumlah baris × kolom diperiksa per tabel. Tabel 8–9 kolom (18, 23, 24, 25, 28, 31, 33) bergulir horizontal di ponsel. |
| Blockquote rumus (baris tebal) | 10–25, 29, 30 | ya | Tetap blockquote berisi paragraf tebal, seperti "formula block" accounting. Bukan KaTeX. |
| Blockquote kutipan berhalaman | 26 (4), 27 (5), 28 (1) | ya | Blockquote biasa, kutipan dan sitasi halaman utuh. **Bukan** dipindah ke References. |
| Blockquote berisi daftar | 26–28, 31–33 (1 masing-masing) | ya | Blockquote > daftar berbutir. |
| `### Least-confident assertions` | semua | ya | Tetap di badan (pola IMPORT_TEST §4: prosa yang perlu dibaca pembaca). |
| References | `##` di 10–25, 29, 30; `###` di 26–28, 31–33 | ya | Tetap di badan seperti di sumber, level heading tidak disamakan. `presentation.references` = `[]` (pola accounting). |
| `status: draft vX` | semua | — | Tidak pernah ke halaman pembaca; hanya dicatat di `essay_revisions.change_summary` (khusus admin). |
| Line ending CRLF | 22 file (30 campur) | — | Dinormalkan ke LF sebelum konversi. Dicatat. |
| `date` front matter | semua | — | Tidak dipakai. Tanggal terbit = hari terbit, kecuali Dika memutuskan lain. |

## Keputusan yang dibutuhkan dari Dika

1. **Urutan dan cakupan** terbit (lihat pesan di sesi).
2. **Slug: pakai slug front matter atau slug stub?** Usul saya: slug front matter, karena itu URL yang Dika tulis di setiap essay. Di 18 essay, slug baris stub akan diganti lewat SQL (editor mengunci slug pada essay yang sudah ada). Ini aman karena stub belum pernah terbit. Code lama tetap bisa dicari lewat `essays.code`.
3. **Judul:** 10–30 memakai judul pendek ("FCFF vs. FCFE"), sedangkan stub menyimpan judul panjang dengan subjudul. 31–33 tetap panjang di front matter. Usul saya: ikuti front matter apa adanya.
4. **Jalan ke database.** Pilih salah satu:
   - (a) izinkan host `asypkbkiebjvvpimewfp.supabase.co` di environment sesi ini dan beri kredensial, atau sambungkan Supabase MCP;
   - (b) saya siapkan skrip impor dan SQL per essay di cabang, lalu Dika (atau sesi lokal di `C:\work\dikagustiana.com` yang punya Supabase MCP) menjalankannya;
   - (c) sambungkan folder lokal lewat Remote Control.
5. **Kode:** skrip impor Finance (turunan `scripts/accounting-import`) akan dibuat di cabang baru dari `main` dengan PR. Tidak ada perubahan pada editor atau skema yang dibutuhkan.

## Keputusan Dika (11 Des 2026)

- Cakupan: **semua 24**, mulai dari **29** sebagai percobaan.
- Slug: **slug front matter**. 18 slug stub diganti lewat SQL.
- Jalan ke database: **(b)**. Skrip di repo menghasilkan SQL; SQL dijalankan dari mesin Dika atau sesi lokal yang punya Supabase MCP.

## Cara menjalankan (langkah 2–3)

```bash
npm ci
VITE_SUPABASE_URL=http://127.0.0.1:9 VITE_SUPABASE_PUBLISHABLE_KEY=x npx vite-node scripts/finance-import/import.ts -- --src "C:/Users/USER/writing" --out <folder di luar repo> --only 29
```

Lalu jalankan di database, berurutan: `sql/00-preflight.sql` (hanya baca; periksa bahwa stub `ff-11-01` kosong dan belum terbit), `sql/29-cash-conversion-cycle.sql`, `sql/99-verify.sql`. Kolom `source md5` di `report.md` harus sama dengan nilai di bawah. Kalau berbeda, file sumber utama sudah berubah sejak salinan 11 Des.

Untuk 23 essay lainnya caranya sama, tanpa `--only`. File `NN-*.sql` boleh dijalankan dalam urutan apa pun dan boleh diulang.

## Apa yang dicek skrip (setiap essay, sebelum menulis SQL)

- Judul dan deck di badan sama dengan front matter. `url` = `/finance/fundamentals/{slug}`. `code` dan `module` menunjuk module yang sama.
- Heading (level dan jumlah), tabel (baris × kolom), blockquote beserta paragrafnya, dan persamaan (sumber LaTeX byte demi byte; tiap persamaan di-parse KaTeX mode ketat) utuh.
- Teks kata demi kata dan angka berurutan sama dengan sumber. Ini dicek di dokumen yang disimpan **dan** di halaman yang dirender komponen `ArticleBody`, komponen yang sama yang dipakai halaman essay (artinya preview = sumber).
- HTML ↔ JSON stabil.

SQL per essay hanya mengisi stub yang ditemukan lewat `essays.code`. SQL itu batal tanpa mengubah apa pun kalau stub tidak ada, sudah terbit, ada di module atau urutan lain, sudah berisi konten lain, atau slug-nya dipakai baris lain. Kolom `published`, `status` dan `date` tidak pernah disentuh. Setiap pengisian menulis satu revisi `migration`. Label `draft vX` hanya disimpan di `change_summary` revisi itu (khusus admin).

**Uji lokal, diulang 12 Des sesudah aturan path** (Postgres 16 dari migration repo, ditambah kolom `code` dan slug judul seperti migration live): 24/24 terisi sebagai draf, md5 konten 24/24 cocok, `anon` melihat 0 baris, jalan ulang tidak mengubah apa pun. Empat pengaman (konten lain, sudah terbit, slug terpakai, module salah) masing-masing membatalkan tanpa perubahan. Stub 29 yang berisi versi 11 Des ditimpa versi baru; stub 30 yang berisi konten lain ditolak. Tidak ada `_referensi` di konten tersimpan.

## Konversi format yang dicatat

| konversi | essay | isi berubah? |
|---|---|---|
| CRLF → LF | 22 file | tidak |
| H1 + deck → `title` + `snippet`/`presentation.deck` | semua | tidak; dipindah |
| butir In brief → juga ke `presentation.key_takeaways` | semua | tidak; disalin. **Catatan:** di halaman, Key Takeaways tampil lagi di akhir essay, jadi In brief terbaca dua kali (sama dengan pola accounting). |
| ```` ```latex ```` → persamaan tampilan (blockMath, KaTeX) | 10 (4), 12 (1) | tidak; sumber LaTeX identik |
| path `_referensi/…` dibuang, nama file disisakan (keputusan Dika 12 Des) | 20 essay, 42× | **ya, sesuai keputusan Dika**; tercatat per path |
| `*` simbol di baris rumus tebal di-escape (`x_1*` → `x_1\*`) | 14 (2 baris) | tidak; tanpa escape, pembaca akan melihat "x_1" dan `*` nyasar di ujung baris. Essay 17 sudah menulis `s\*`. |

## Rujukan ke file lokal penulis: keputusan Dika (12 Des 2026)

Pertanyaannya: ke-24 essay menyebut file kerja penulis. Keputusan Dika: **(c) hapus path `_referensi`, sisakan nama file.**

Diterapkan oleh `stripLocalPaths` (`scripts/finance-import/convert.ts`). Hanya code span yang diawali `_referensi/` yang diubah:
- `_referensi/calc/29-30-data.py` → `29-30-data.py`
- folder: `_referensi/renewables/src/capm45/` → `capm45/` (17), `…/src/french/` → `french/` (18). Folder tidak punya nama file, jadi aturan yang sama dipakai untuk nama foldernya sendiri. **Mohon konfirmasi** dua kasus ini.

Nama file yang sejak awal ditulis tanpa path (`10-calc.py`, `fakta-pgeo.md`, `29-30-data.out.txt`, …) tidak diubah. Impor berhenti kalau masih ada `_referensi` atau `_arsip` di badan. Aturan ini juga dicek tidak menghapus angka apa pun selain yang ada di nama folder yang dibuang.

| essay | 10 | 11 | 12 | 13–16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 | 33 | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| path dibuang | 2 | 1 | 1 | 0 | 1 | 1 | 1 | 2 | 2 | 1 | 3 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 5 | 3 | 4 | **42** |

Setiap perubahan tercatat per essay di `report.json` (`local_paths`) dan di `change_summary` revisi `migration`.

## Langkah 2: status essay 29

SQL siap dan sudah diuji lokal. **Belum dijalankan di database produksi.** Menunggu Dika menjalankannya, melihat draf di `/admin/writer`, lalu memberi kata "terbitkan".

| | nilai |
|---|---|
| stub | `ff-11-01` (t1-m10, urutan 1) |
| slug | `the-cash-conversion-cycle-as-a-capital-decision` → `cash-conversion-cycle` |
| md5 sumber (salinan zip) | `41288d5473190346cafc24e1b61644a5` |
| md5 `content` | `696dfd2594ad3e2fb6f2662afe1274b9` (versi 11 Des sebelum aturan path: `fb8eac32…`; SQL baru boleh menimpa versi itu saja) |
| sumber lawan tampilan | 5.642 kata, 739 angka, 11 h2 / 1 h3, 1 tabel (9 baris), 1 blockquote; **selisih 0** di luar 2 path yang dibuang |

## Log hasil terbit

(belum ada; diisi di langkah 4)

| No | URL | anonim bisa baca | sitemap | navigasi | hasil |
|---|---|---|---|---|---|
