# ATURAN SPEC: flowchart generik untuk sub-industri baru (IDX-IC)

Tugasmu menulis **spec flowchart** dalam format JSON. Strukturnya persis sama dengan entri di `/home/claude/kerja/spec56.json`, yang dibuat Flowchart Factory. Isinya proses value creation satu sub-industri, ditulis generik.

## Format (wajib sama)
Satu berkas per paket: `/home/claude/kerja/idx/spec/<KODE>-<slug-inggris>.json`. Berkas berisi satu objek dengan kunci-kunci berikut.

**Kunci tingkat atas:**
- `slug`, misalnya `ops58`
- `file_code`, misalnya `OPS-58-drilling-services`
- `title`
- `summary`, berisi `ringkasan`, `batas`, `varian`, `sumber`, dan `cara_baca`
- `connections`
- `pages`
- `ue_tree`
- `fsli_map`

**Halaman (`pages`):**
- Isi 6 sampai 8 halaman. pid memakai `OP-E<n>` untuk jasa atau operasi dan `PR-E<n>` untuk produksi, mengikuti awalan kode paket.
- Kunci tiap halaman: `pid`, `name`, `varian`, `tujuan`, `pemicu`, `frek`, `ue_ringkas`, `start`, `end`, `steps`, `_t: "P"`.
- Isi 5 sampai 7 langkah per halaman.
- Kunci tiap langkah: `n`, `lane`, `actor`, `text`, `doc`, `data`, `ue`, `sistem`, `_t: "S"`. Bila langkah menyentuh pos laporan keuangan, tambahkan `fsli`.

**Pohon unit ekonomi (`ue_tree`):**
- Kunci `inti` dan `nodes`.
- Kunci tiap node: `id`, `parent`, `label`, `formula`, `unit`, `lever`, `steps` (rujukan `PID.n`), `fsli`, `_t: "N"`, `i`.
- Isi paling sedikit 12 node.

**Peta FSLI (`fsli_map`):**
- Kunci `rows`, `tie`, dan `catatan`.
- Kunci tiap baris `rows`: `fsli`, `lk` (P&L atau BS), `steps`, `driver`, `var`. Isi paling sedikit 10 baris.
- Kunci tiap baris `tie`: `cek`, `model`, `lapor`, `selisih`, `status`. Isi paling sedikit 3 baris, dan semuanya **pembanding nyata**: model lawan data terukur atau buku besar, bukan identitas.

## Isi
1. **Contoh pembanding.** Buka 2–3 entri spec56 yang paling dekat sebagai contoh kedalaman dan gaya. Jangan menyalinnya.
2. **Generik.** Jangan menulis nama perusahaan, merek, orang, kota, ticker, atau data klien. Nama regulator, jenis izin, dan standar akuntansi umum boleh.
3. **Seluruh rantai nilai.** Tulis dari perencanaan sampai pendapatan diakui. Sertakan siklus khas industrinya, misalnya cukai, konsesi, kontrak jangka panjang, pelanggan berlangganan, atau properti dijual dengan uang muka.
4. **Langkah berangka itu boleh.** `text` di flowchart boleh memuat angka, karena itu deskripsi proses. Templat TB nanti tetap tanpa angka.
5. **Setiap pos FSLI terpetakan.** Setiap pos FSLI khas sub-industri harus muncul di `fsli_map.rows` dengan langkah sumbernya.
6. **Usul engine dan lapis 1.** Di `summary.cara_baca`, tulis engine mana (E1–E8, atau usul engine baru) yang menurutmu menggerakkan uangnya. Tulis juga apa yang mungkin perlu ditambah di lapis 1.

## Selesai
- Semua berkas JSON valid; cek dengan `python3 -I -c "import json;json.load(open(...))"`.
- Pindai nama terlarang: `/home/claude/alat/larangan.txt` tidak boleh muncul.
- Laporan pendek:
  - jumlah halaman, langkah, node, rows, dan tie per paket;
  - usul engine;
  - hal yang ragu.

Folder kerja sementara: `/home/claude/s<n>work`. Jangan membuka `/mnt/user-data/uploads` atau `/home/claude/bp`.
