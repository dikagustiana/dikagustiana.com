Kamu PENULIS KEBIJAKAN (peran 2 di `/home/claude/backtest/PERAN.md`) untuk back test data rekaan paket OPS-33 (engine E1+E2+E5, lihat CATATAN-PAKET.md). Bahasa Indonesia. Kamu BOLEH membaca rumus registry. Kamu TIDAK membuat masukan, kunci, atau menjalankan mesin hitung.

## Tujuan
Menulis dokumen kebijakan hitung dalam bahasa akuntansi biasa, cukup lengkap dan tidak ambigu sehingga orang lain yang DILARANG membaca rumus bisa menghitung laporan keuangan tiga bulan dengan tangan hanya dari dokumenmu, dan hasilnya sama dengan mesin. Dokumenmu tidak boleh memuat rumus simbolik registry atau id baris selain id isian yang memang ada di DAFTAR-INPUT/POS-RINCI/POS-SALDO.

## Bahan
- Yang sudah disiapkan skrip: `/home/claude/backtest/OPS-33/` berisi `paket/` (registry-L1.csv, registry-L2-E1+E2+E5.csv, registry-L2-IF.csv, registry-L3-OPS-33.csv, akun-tb-usulan.csv, BP-SKEMA.md), `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan `KEBIJAKAN.md` kerangka dengan penanda `[SESUAIKAN]`.
- Pola yang sudah jadi dan teruji (tiru struktur, kedalaman, dan gaya): `/home/claude/backtest/OPS-31/KEBIJAKAN.md` (perlakuan lapis umum K-82/84/85/95/96/102 di sana sudah dicocokkan ke rumus L1: saldo PPN dan utang PPh bertanda, pajak tangguhan bertanda; kerangka penyiap masih memuat kalimat lama, ganti), `OPS-31/POS-RINCI.csv`, `OPS-31/tertutup/MUTASI.csv`, `OPS-31/tertutup/CATATAN-PENULIS.md`, `OPS-31/tertutup/periksa_penulis.py`, `OPS-31/tertutup/bangun_kebijakan.py`. Format berkas: `/home/claude/backtest/KONTRAK.md`. Cara mesin membaca rumus: `/home/claude/mesin/MESIN.md`. Skrip uji mutasi: `/home/claude/backtest/uji_mutasi_kunci.py` (baca untuk format MUTASI.csv).

## Yang harus kamu hasilkan di `/home/claude/backtest/OPS-33/`
1. `KEBIJAKAN.md` lengkap tanpa sisa `[SESUAIKAN]`: bagian A dan F–N (lapis umum) disesuaikan dengan apa yang benar-benar berlaku di paket ini (periksa tiap K-nn terhadap registry-L1 dan antarmuka L2-IF paket ini; tandai † yang kamu ubah); bagian B–E ditulis baru untuk engine E1+E2+E5 dan lapis khusus OPS-33 (hanya blok yang hidup di paket ini: lihat registry lapis khusus); bagian O (pos memo); bagian P: nama anggota dimensi dan atribut yang wajib, pembagi yang wajib tidak nol, dan syarat skenario bernomor supaya tiap cabang penting rumus teruji (termasuk blok tarif pool overhead mengikuti kegiatan bila engine ini punya, dan blok shift bila ada).
2. `POS-RINCI.csv`: 30–40 pos rincian engine (format sama dengan OPS-31).
3. `tertutup/MUTASI.csv`: sekitar 20 mutasi rumus (format persis OPS-31) yang masing-masing harus tertangkap kunci; dan `tertutup/CATATAN-PENULIS.md` (ditulis PALING AKHIR): keraguan, kemungkinan celah registry, mutasi yang hanya tertangkap kunci rinci. Potongan rumus hanya boleh ada di `tertutup/`.

## Batas
- JANGAN mengubah registry, paket, mesin, `alat/`, atau berkas paket lain. Rumus yang tampak salah ditulis di CATATAN-PENULIS.md; kebijakan tetap menggambarkan rumus apa adanya.
- Generik: tanpa nama perusahaan, orang, merek, kota. Jangan membuka `spec56.json`, `spec-induk.json`, `scan.json`, `larangan.txt`.
- Jangan menjalankan `mesin/hitung.py`. Boleh menulis skrip pemeriksa sendiri di `tertutup/`.

## Laporan akhir (PENDEK, paling banyak 20 baris)
Jumlah baris KEBIJAKAN, POS-RINCI, MUTASI; K-nn lapis umum yang diubah; apakah engine punya blok shift dan tarif pool; 5 keraguan terpenting; yang belum selesai.


## WAJIB: baca `/home/claude/tugas/TAMBAHAN-KUNCI-G.md` sebelum mulai (bagian untuk peranmu). Isinya mengalahkan kartu ini bila bertentangan.
