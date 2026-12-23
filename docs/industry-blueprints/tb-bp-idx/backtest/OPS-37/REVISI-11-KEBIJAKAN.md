# Revisi 11: perubahan kebijakan OPS-37

Boleh dibaca penyusun kunci. Jenis paket: `penuh`. Kebijakan yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
- **K-27.** Saldo piutang klaim asuransi tidak lagi dihitung sebagai klaim bulan itu dikali hari klaim dibagi hari kalender tanpa batas. Sekarang ia terdiri dari klaim bulan itu (porsi paling banyak 1) ditambah klaim bulan lalu, sebesar kelebihan hari klaim di atas hari kalender bulan itu dibagi hari kalender bulan lalu (porsi paling banyak 1). Januari tidak punya bagian bulan lalu: saldo pembuka dianggap cair seluruhnya di Januari.
- **K-27, cek hari klaim (memo baru).** Hari kalender bulan itu ditambah bulan lalu dikurangi hari klaim, hanya bila negatif. Di masukan ini nol di ketiga bulan. Tidak masuk kunci.

K-95 (aset modal kerja), K-71 (revolver), K-70 (bunga), dan K-83 (PPh) tidak berubah cara hitungnya, tetapi angkanya ikut bergerak.

Yang ikut bergerak: piutang klaim, aset modal kerja, arus kas operasi, revolver, arus kas pendanaan, kas, dan neraca di ketiga bulan atau sebagian; bunga revolver, PPh, laba bersih, dan saldo laba sejak Februari. Pendapatan, beban pokok, beban usaha, dan laba usaha tidak berubah.

## Bagian O dan P
- **O.1.** Daftar pos rinci tetap 40 dan tidak ada yang diganti. Definisi `L2.E6.PIUTANG_KLAIM` ditulis ulang.
- **O.2.** Tidak ada akun baru, dihapus, atau berganti definisi; `ARM_PIUTANG_KLAIM` tetap saldo K-27. Kalimat hubungan TB dengan laba diperjelas: jumlah akun neraca nol, dan jumlah akun laba rugi tanpa `IDLE` sama dengan minus laba bersih kumulatif. `IDLE` satu-satunya akun reklasifikasi.
- **O.3.** Cek hari klaim ditambahkan ke daftar memo engine.
- **P.** Tidak berubah.

## Masukan
Tidak ada berkas masukan yang berubah.
`POS-SALDO.csv` memuat satu baris baru, `L1.1.HARI_KAL` (hari kalender Desember 2026); baris itu tidak diisi dan tidak dipakai, karena Januari tidak punya bagian klaim bulan lalu (K-27).
