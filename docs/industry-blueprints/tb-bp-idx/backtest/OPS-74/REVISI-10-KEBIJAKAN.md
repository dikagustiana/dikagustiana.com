# REVISI 10: perubahan kebijakan OPS-74 (untuk penyusun kunci)

Data rekaan. Berkas ini tidak memuat rumus registry dan tidak memuat angka hasil mesin. Teks lengkap ada di `KEBIJAKAN.md`; K-nn yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
- **K-02.** Utang gaji tenaga jasa engine tidak lagi disebut di daftar pos yang dihitung ulang dari hari, karena pos itu dihapus.
- **K-15.** Penagihan ulang biaya perjalanan kini hanya atas pekerjaan yang ditagih: hasil lama dikali unit ditagih ÷ unit dikerjakan per lini. Perjalanan untuk unit tanpa tagihan tetap menjadi beban pokok, tetapi tidak ditagihkan. Di masukan ini lini implementasi terpengaruh di ketiga bulan.
- **K-16.** Hanya kalimat penjelas: dasar piutang dan dasar PPN sekarang dua angka yang berbeda. Hitungannya tidak berubah.
- **K-19.** Butir 6 baru: dasar PPN keluaran = (dasar tagihan + uang muka kontrak diterima bulan itu) × (1 − porsi penjualan internal). Butir 7: dasar piutang tetap dari dasar tagihan saja × (1 − porsi penjualan internal). Saldo pembuka uang muka kontrak (400 juta) dianggap sudah dipungut PPN-nya sebelum horizon, jadi tidak pernah masuk dasar PPN.
- **K-28.** Amortisasi kini dua bagian: kapitalisasi baru (tidak berubah) dan saldo pembuka ÷ sisa masa saldo pembuka. Isian sisa masa itu baru dan kosong; kosong berarti saldo pembuka tidak diamortisasi. Saldo pembukanya juga nol di masukan ini, jadi hasilnya sama seperti sebelumnya.
- **K-34.** Dihapus. Engine E8 tidak lagi mencatat utang gaji tenaga jasa sendiri.
- **K-56.** Utang gaji lapis umum untuk kelima kelompok menjadi satu-satunya utang gaji. Cara hitungnya tidak berubah.
- **K-80.** PPN keluaran atas uang muka kontrak E8 terutang pada bulan uangnya diterima, dengan dasar K-19 butir 6. Pendapatan yang diakui dari uang muka tidak kena PPN lagi. Dasar kanal E10 tidak berubah.
- **K-96.** Liabilitas operasi lain E8 kini hanya liabilitas kontrak.
- **K-103.** Keterangan arus kas operasi: uang muka kontrak E8 masuk beserta PPN-nya. Susunan perhitungannya tidak berubah.
- **K-240, K-242.** Hanya kalimat penjelas tentang dasar PPN E8 yang memuat uang muka kontrak diterima.
- **K-241.** Butir tentang utang gaji tenaga jasa E8 dihapus.
- **K-243.** Tabel ekspor, baris liabilitas operasi lain, kolom E8: hanya liabilitas kontrak.

## Bagian O dan P
- **Pos rinci:** `L2.E8.UTANG_GAJI` diganti `L2.E8.IF_DASAR_PPN` (dasar PPN keluaran E8 per kanal, sesudah porsi internal dan sebelum porsi kena PPN). Kalimat definisi `L2.E8.PDPT_TAGIH_DINAS`, `L2.E8.TAGIHAN`, dan `L2.E8.AMORT_PENGEMBANGAN` diperjelas. Jumlah pos tetap 40.
- **Akun TB baru:** `KAPITALISASI_BIAYA`, kredit, satu akun gabungan: biaya tenaga teknologi dikapitalisasi E10 (K-229b butir 3) + biaya pengembangan dikapitalisasi E8 (K-28).
- **Akun TB berganti isi:** `K8_HPP` kini memuat nilai bahan E8 yang dipakai saja (K-25); sebelumnya nol.
- **Akun TB dihapus:** `K8_UTANG_GAJI`.
- **Hubungan TB dengan laba:** jumlah akun laba rugi TB = −(laba bersih kumulatif) + saldo `IDLE` + saldo `K8_BENCH` + saldo `K14_BEBAN_RD`.
- **Tidak berubah:** nilai pool, jumlah yang dikapitalisasi, beban penelitian dan pengembangan, dan beban pokok kedua engine.
- **Bagian P (b):** dua pembagi yang dijaga ditambahkan (unit dikerjakan per lini, sisa masa saldo pembuka aset pengembangan).

## Berkas masukan yang berubah
- `masukan/isian.csv`: baris `L3.OPS74.HARI_UTANG_GAJI_E8` (semua bulan, nilai 3) dibuang.
- `masukan/saldo_awal.csv`: baris `L2.E8.UTANG_GAJI` (220.000.000) dibuang; `L1.13.SALDO_LABA` dari 6.352.645.163 menjadi 6.572.645.163.
- `masukan/tb_awal.csv`: baris `K8_UTANG_GAJI` (−220.000.000) dibuang; `SALDO_LABA` dari −6.352.645.163 menjadi −6.572.645.163.
- `masukan/anggota.csv` dan `masukan/periode.csv` tidak berubah.
- `DAFTAR-INPUT.csv`: isian baru `L2.E8.SISA_MASA_PENGEMBANGAN` (tidak diisi di masukan); `POS-SALDO.csv` dan `AKUN-TB.csv` mengikuti butir di atas.
