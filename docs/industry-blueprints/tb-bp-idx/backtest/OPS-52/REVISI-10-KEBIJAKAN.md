# REVISI 10: PERUBAHAN KEBIJAKAN OPS-52

Data rekaan. Boleh dibaca penyusun kunci. Yang mengikat tetap `KEBIJAKAN.md`; berkas ini hanya daftar perubahannya. Nomor yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
- **K-02.** Utang gaji tenaga jasa di engine keluar dari daftar pos yang dihitung ulang dari hari, karena pos itu tidak ada lagi.
- **K-15.** Penagihan ulang biaya perjalanan kini hanya atas bagian unit yang ditagih; perjalanan untuk pekerjaan tanpa tagihan tidak ditagih ulang. Di masukan ini tetap nol.
- **K-19.** Uang muka kontrak yang diterima sekarang ikut dasar PPN keluaran pada bulan diterima. Dasar tagihan, piutang, dan pengakuan pendapatan dari uang muka tidak berubah. Saldo pembuka uang muka kontrak dianggap sudah dipungut PPN-nya sebelum horizon.
- **K-28.** Ada isian baru: sisa masa saldo pembuka aset pengembangan. Bila diisi, saldo pembuka dicicil garis lurus atas sisa masa itu. Di masukan ini isian itu kosong, jadi saldo pembuka tetap tidak diamortisasi dan angkanya tidak berubah.
- **K-34 dihapus.** Engine tidak lagi mencatat utang gaji tenaga langsung tersendiri. Isian hari gaji terutang engine dan saldo pembukanya ikut hilang.
- **K-56.** Utang gaji lapis umum kini satu-satunya utang gaji. Cara hitungnya tidak berubah.
- **K-80.** Dasar PPN keluaran = dasar tagihan + uang muka kontrak diterima bulan itu, dikali porsi kena PPN. Pendapatan yang diakui dari uang muka tidak kena PPN lagi. PPN atas uang muka diterima tunai pada bulan itu dan disetor bulan berikutnya.
- **K-90.** Hanya penegasan: uang muka kontrak tidak masuk dasar piutang.
- **K-96.** Liabilitas operasi lain engine kini hanya liabilitas kontrak.
- **K-103.** Kenaikan liabilitas modal kerja tidak lagi memuat utang gaji engine; PPN atas uang muka kontrak masuk arus kas operasi.

## Bagian O dan P
- **Akun TB dihapus:** K8_UTANG_GAJI.
- **Akun TB baru:** KAPITALISASI_BIAYA (kredit), yaitu pengurang beban sebesar biaya SDM yang dikapitalisasi.
- **Akun TB yang kini berisi:** K8_HPP, yaitu nilai seragam yang dipakai (sebelumnya akun ini tidak muncul).
- **O.2, kalimat pembuka:** jumlah akun laba rugi TB kini berbeda dari laba laporan hanya sebesar beban tenaga menganggur dan beban kapasitas menganggur yang tercatat dua kali.
- **Pos rinci dihapus:** L2.E8.UTANG_GAJI.
- **Pos rinci baru:** L3.OPS52.UTANG_GAJI_BPJS (utang gaji dan utang BPJS kelompok LANGSUNG) dan L3.OPS52.SELISIH_HARI_KAS (hari piutang dikurangi hari gaji belum dibayar, per klien). Jumlah pos rinci menjadi 40.
- **Definisi yang dipertegas:** L2.E8.TAGIHAN dan L2.E8.AMORT_PENGEMBANGAN.
- **O.3:** daftar memo disesuaikan.
- **P (b):** sisa masa saldo pembuka aset pengembangan masuk daftar pembagi yang dijaga; kosong di masukan ini.

## Masukan yang berubah
| Berkas | Baris | Perubahan |
|---|---|---|
| `isian.csv` | L2.E8.HARI_UTANG_GAJI (nilai 3) | dibuang |
| `saldo_awal.csv` | L2.E8.UTANG_GAJI (240.000.000) | dibuang |
| `saldo_awal.csv` | L1.13.SALDO_LABA | 977.150.000 menjadi 1.217.150.000 |
| `tb_awal.csv` | K8_UTANG_GAJI (kredit 240.000.000) | dibuang |
| `tb_awal.csv` | SALDO_LABA | kredit 977.150.000 menjadi kredit 1.217.150.000 |

`anggota.csv` dan `periode.csv` tidak berubah.
