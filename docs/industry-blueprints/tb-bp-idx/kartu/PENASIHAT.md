# PENASIHAT P1 — tinjau skema BP setingkat rencana acuan

Peran: PENASIHAT. Kamu hanya membaca dan menasihati. Jangan menulis atau mengubah berkas, dan jangan memutuskan.

## Tujuan pemilik
Flowchart value creation (Flowchart Factory: 56 sub-industri dengan 8 engine E1–E8) dipakai sebagai toolkit di website pemilik. Setiap flowchart harus bisa diterjemahkan ke model business plan bulanan yang **sedetail rencana acuan**. Rencana acuan adalah rencana klien manufaktur makanan ringan yang tidak boleh disalin. Strukturnya (tanpa angka):
- Asumsi umum: makro (inflasi, indeks upah, kurs), hari kalender/libur/hari kerja.
- Asumsi operasi per stasiun (cuci, potong, goreng): kapasitas per hari dan per bulan, personel per stasiun, jam operasi mesin, kapasitas dari jam, tahap penentu, utilisasi, cek kapasitas.
- Volume, harga rata-rata, pendapatan, klaim dan diskon per produk × pelanggan.
- Pool biaya pabrik per akun L/R; sifat tetap vs variabel; pengelompokan pool per driver; basis alokasi per produk (jam orang, jam mesin); alokasi; jembatan pemakaian bahan kartu CoGM vs GL.
- Bahan per item: pemakaian per kg × harga.
- Per produk (3 produk): komposisi output dan target, biaya produksi (sekitar 11 sub-pos), unit economics, rekon COGS, dan mutasi WIP.
- Struktur biaya pada volume aktual, biaya marjinal vs penuh, biaya per kg pada berbagai volume, leverage operasi.
- Delivery, gaji kantor, opex. Register aset tetap per aset sampai akun GL. Neraca dan laporan bulanan, aktual vs BP dari GL, kalkulator satu bulan, sensitivitas.
- Rencana acuan kedua (grup logistik trucking dan warehouse) menambah: input opex per departemen, gaji per orang, capex per unit armada, liabilitas sewa, pinjaman bank, prepaid dan akrual, neraca dan arus kas, serta konsolidasi multi-entitas.

## Berkas yang ditinjau (folder /home/claude/kerja)
- `BP-SKEMA.md`: standar tiga lapis, kolom registry, aturan validator.
- `registry/registry-L1.csv` (lapis 1 umum), `registry/registry-L2-E2.csv` (engine BOM), `registry/registry-L3-PRD-03.csv` (pilot makanan ringan dan roti).
- `AUDIT-56.csv`: kesiapan 56 spec flowchart.
- `spec56.json`: isi flowchart yang diekstrak. Contoh: kunci `PRD-03-snacks-and-bakery`, `OPS-37-trucking`.
- Validator: `/home/claude/alat/periksa_bp.py`. Pembangun: `/home/claude/alat/bangun_registry.py`. Ini dibaca sebagai teks saja.

## Prinsip yang tidak ditawar
1. Setiap driver punya minimal satu akun penampung. Driver yang menggerakkan pendapatan dan biaya sekaligus punya dua.
2. Berlapis: lapis 1 generik, lapis 2 keluarga/engine, lapis 3 khusus.
3. Templat tanpa angka.
4. Tanpa nama perusahaan, orang, merek, atau kota.
5. Tidak menetapkan toleransi atau ambang, dan tidak melonggarkan validator.
6. Yang belum selesai ditulis sebagai belum selesai.

## Pertanyaan
1. Apakah skema tiga lapis dan kolom registry cukup untuk mencapai kedalaman rencana acuan? Apa yang hilang?
2. Apakah rumus di lapis 1 dan E2 benar secara akuntansi? Perhatikan khusus: hitung ganda upah langsung (L1.9 vs L2.UPAH_*), alokasi overhead dan kapasitas menganggur, rata-rata tertimbang HPP dan WIP, THR/bonus akrual vs bayar, PPN, revolver dan sirkularitas bunga, serta kas di neraca vs arus kas.
3. Apakah ada baris yang melanggar prinsip 1 (driver tanpa akun penampung) atau prinsip 3?
4. Apakah validator punya celah yang membuatnya lulus padahal seharusnya gagal?
5. Untuk tujuh engine lain (E1, E3–E8): blok minimum apa yang wajib ada agar setara E2? Sebutkan baris intinya.
6. Urutan kerja yang disarankan untuk 56 sub-industri. Mana yang perlu dikerjakan manual dan mana yang bisa dibangkitkan dari spec? Bagaimana pembagian kartu kuli (Sonnet)?

## Format jawaban
Temuan bernomor. Untuk tiap temuan: **berkas dan baris (id)**, **masalah**, **tingkat** (wajib / sebaiknya / catatan), dan **cara memeriksanya**. Setelah itu, jawaban singkat untuk pertanyaan 5 dan 6. Maksimal sekitar 1.500 kata.
