# REVISI 10: perubahan kebijakan OPS-54 (untuk penyusun kunci)

Data rekaan, status USULAN. Berkas ini tidak memuat rumus registry dan tidak memuat angka hasil mesin. Teks lengkap ada di `KEBIJAKAN.md`; K-nn yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
- **K-02.** Utang gaji tenaga jasa engine tidak lagi disebut di daftar pos yang dihitung ulang dari hari, karena pos itu dihapus.
- **K-15.** Penagihan ulang biaya perjalanan kini hanya atas hari-inspektur yang ditagih: hasil lama dikali unit ditagih ÷ unit dikerjakan per lini. Perjalanan untuk pekerjaan tanpa tagihan tetap menjadi beban, tetapi tidak ditagihkan. Di masukan ini hanya lini `pengujian tanpa rusak` yang terpengaruh.
- **K-19.** Butir 6 baru: dasar PPN keluaran = dasar tagihan + uang muka kontrak diterima bulan itu. Dasar piutang tetap dasar tagihan saja. Saldo pembuka uang muka kontrak dianggap sudah dipungut PPN-nya sebelum horizon, jadi tidak pernah masuk dasar PPN.
- **K-28.** Amortisasi kini dua bagian: kapitalisasi baru (tidak berubah) dan saldo pembuka ÷ sisa masa saldo pembuka. Isian sisa masa itu baru dan kosong di masukan; kosong berarti saldo pembuka tidak diamortisasi, jadi hasilnya sama seperti sebelumnya.
- **K-34.** Dihapus. Engine tidak lagi mencatat utang gaji tenaga jasa sendiri.
- **K-56.** Utang gaji lapis umum untuk kelima kelompok menjadi satu-satunya utang gaji. Cara hitungnya tidak berubah.
- **K-80.** PPN keluaran atas uang muka kontrak terutang pada bulan uangnya diterima. Pendapatan yang diakui dari uang muka tidak kena PPN lagi.
- **K-96.** Liabilitas operasi lain engine kini hanya liabilitas kontrak; utang gaji tenaga jasa keluar.
- **K-103.** Keterangan arus kas operasi menyesuaikan: utang gaji tenaga jasa tidak ada lagi, dan PPN atas uang muka kontrak berada di operasi. Susunan perhitungannya tidak berubah.

## Bagian O dan P
- **Pos rinci:** `L2.E8.UTANG_GAJI` diganti `L2.E8.IF_DASAR_PPN` (dasar PPN keluaran per jenis penugasan, sebelum porsi kena PPN). Jumlah pos tetap 40. Bagian O kini memuat definisi enam pos rinci yang terkait revisi ini.
- **Daftar isi akun TB** baru ditulis di bagian O, hanya untuk akun yang terkait revisi ini. Akun lain tidak berubah isinya.
- **Akun TB baru:** `KAPITALISASI_BIAYA`, kredit, sebesar biaya SDM yang dikapitalisasi (K-28). Akun SDM tetap dicatat penuh.
- **Akun TB berganti isi:** `K8_HPP` kini berisi biaya bahan yang dipakai saja (K-25).
- **Akun TB dihapus:** `K8_UTANG_GAJI`.
- **Akun TB yang ikut berubah nilainya tanpa berganti arti:** `K8_PDPT_ULANG`, `UTANG_PPN`, `KAS`, `PAJAK_KINI`, `UTANG_PPH`, `SALDO_LABA`.
- **Hubungan TB dengan laba:** jumlah akun laba rugi TB = −(laba bersih kumulatif) + saldo `IDLE` + saldo `K8_BENCH`.
- **Bagian P:** ditambah catatan dua pembagi yang dijaga (unit dikerjakan per lini di K-15, sisa masa saldo pembuka di K-28). Syarat 3, 6, 14, dan 15 disesuaikan; masukan yang ada sudah memenuhinya.

## Berkas masukan yang berubah
- `masukan/isian.csv`: baris `L2.E8.HARI_UTANG_GAJI` (semua bulan, nilai 3) dibuang.
- `masukan/saldo_awal.csv`: baris `L2.E8.UTANG_GAJI` (50.000.000) dibuang; `L1.13.SALDO_LABA` dari 429.000.000 menjadi 479.000.000.
- `masukan/tb_awal.csv`: baris `K8_UTANG_GAJI` (−50.000.000) dibuang; `SALDO_LABA` dari −429.000.000 menjadi −479.000.000.
- `masukan/anggota.csv` dan `masukan/periode.csv` tidak berubah.
- Input baru di `DAFTAR-INPUT.csv`: `L2.E8.SISA_MASA_PENGEMBANGAN`, sengaja kosong di masukan.
