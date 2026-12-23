# REVISI 10: perubahan kebijakan OPS-53 (untuk penyusun kunci)

Data rekaan. Berkas ini tidak memuat rumus registry dan tidak memuat angka hasil mesin. Teks lengkap ada di `KEBIJAKAN.md`; K-nn yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
- **K-02.** Utang gaji tenaga jasa engine tidak lagi disebut di daftar pos yang dihitung ulang dari hari, karena pos itu dihapus.
- **K-15.** Penagihan ulang biaya dinas kini hanya atas order yang ditagih: hasil lama dikali unit ditagih ÷ unit dikerjakan per lingkup. Biaya dinas order tanpa tagihan tetap menjadi beban, tetapi tidak ditagihkan. Di masukan ini hanya pekerjaan tambahan yang terpengaruh.
- **K-16.** Caranya tidak berubah; angka contoh penagihan ulang Januari mengikuti K-15.
- **K-19.** Butir 6 baru: dasar PPN keluaran = dasar tagihan + uang muka kontrak diterima bulan itu. Dasar piutang tetap dasar tagihan saja. Saldo pembuka uang muka kontrak dianggap sudah dipungut PPN-nya sebelum horizon, jadi tidak pernah masuk dasar PPN.
- **K-28.** Amortisasi kini dua bagian: kapitalisasi baru (tidak berubah) dan saldo pembuka ÷ sisa masa saldo pembuka. Isian sisa masa itu baru dan kosong di masukan; kosong berarti saldo pembuka tidak diamortisasi, jadi hasilnya sama seperti sebelumnya.
- **K-34.** Dihapus. Engine tidak lagi mencatat utang gaji tenaga jasa sendiri. Nomornya tidak dipakai lagi.
- **K-56.** Utang gaji lapis umum untuk kelima kelompok menjadi satu-satunya utang gaji. Cara hitungnya tidak berubah.
- **K-80.** PPN keluaran atas uang muka kontrak terutang pada bulan uangnya diterima. Pendapatan yang diakui dari uang muka tidak kena PPN lagi.
- **K-83.** Caranya tidak berubah; angka contoh pajak Februari mengikuti perubahan laba.
- **K-96.** Liabilitas operasi lain engine kini hanya liabilitas kontrak; utang gaji tenaga jasa keluar.
- **K-103.** Keterangan arus kas operasi menyesuaikan: utang gaji tenaga jasa tidak ada lagi, dan PPN atas uang muka berada di operasi. Susunan perhitungannya tidak berubah.

## Bagian O dan P
- **Pos rinci:** `L2.E8.UTANG_GAJI` diganti `L2.E8.IF_DASAR_PPN` (dasar PPN keluaran per lokasi, sebelum porsi kena PPN). Kalimat definisi `L2.E8.PDPT_TAGIH_DINAS`, `L2.E8.BIAYA_DINAS`, dan `L2.E8.AMORT_PENGEMBANGAN` diperjelas. Jumlah pos tetap 40.
- **Akun TB baru:** `KAPITALISASI_BIAYA`, kredit, sebesar biaya SDM yang dikapitalisasi (K-28).
- **Akun TB berganti isi:** `K8_HPP` kini muncul dan memuat biaya material yang dipakai saja (K-25).
- **Akun TB dihapus:** `K8_UTANG_GAJI`.
- **Hubungan TB dengan laba:** jumlah akun laba rugi TB = −(laba bersih kumulatif) + saldo `IDLE` + saldo `K8_BENCH`.
- **Bagian P (b):** dua pembagi yang dijaga ditambahkan (unit dikerjakan per lingkup, sisa masa saldo pembuka aset pengembangan).

## Berkas masukan yang berubah
- `masukan/isian.csv`: baris `L2.E8.HARI_UTANG_GAJI` (semua bulan, nilai 3) dibuang.
- `masukan/saldo_awal.csv`: baris `L2.E8.UTANG_GAJI` (85.000.000) dibuang; `L1.13.SALDO_LABA` dari 2.581.500.000 menjadi 2.666.500.000.
- `masukan/tb_awal.csv`: baris `K8_UTANG_GAJI` (−85.000.000) dibuang; `SALDO_LABA` dari −2.581.500.000 menjadi −2.666.500.000.
- `masukan/anggota.csv` dan `masukan/periode.csv` tidak berubah.
