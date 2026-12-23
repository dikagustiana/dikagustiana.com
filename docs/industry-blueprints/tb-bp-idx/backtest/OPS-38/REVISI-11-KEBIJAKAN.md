# Revisi 11: perubahan kebijakan OPS-38

Boleh dibaca penyusun kunci. Jenis paket: `penuh`. Kebijakan yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
- **K-27.** Saldo piutang klaim asuransi tidak lagi dihitung sebagai klaim bulan itu dikali hari klaim dibagi hari kalender tanpa batas. Sekarang ia terdiri dari klaim bulan itu (porsi paling banyak 1) ditambah klaim bulan lalu, sebesar kelebihan hari klaim di atas hari kalender bulan itu dibagi hari kalender bulan lalu (porsi paling banyak 1). Januari tidak punya bagian bulan lalu: saldo pembuka dianggap cair seluruhnya di Januari.
- **K-27, cek hari klaim (memo baru).** Hari kalender bulan itu ditambah bulan lalu dikurangi hari klaim, hanya bila negatif. **Nilainya minus 1 hari di Februari dan Maret**, karena hari klaim 60 melebihi 59 hari kalender kedua bulan itu. Ini bukan salah hitung dan tidak perlu dikoreksi. Tidak masuk kunci.
- **K-71.** Hanya angka contoh kas akhir Februari dan Maret yang diperbarui; cara hitung tetap.

K-95 (aset modal kerja) tidak berubah cara hitungnya, tetapi angkanya ikut bergerak.

Yang ikut bergerak: piutang klaim, aset modal kerja, arus kas operasi, arus kas bersih, dan kas, di Februari dan Maret saja. Laba rugi, pajak, revolver, bunga, total aset, liabilitas, dan ekuitas tidak berubah.

## Bagian O dan P
- **O.1.** Daftar pos rinci tetap 40 dan tidak ada yang diganti. Definisi `L2.E6.PIUTANG_KLAIM` ditulis ulang.
- **O.2.** Tidak ada akun baru, dihapus, atau berganti definisi; `ARM_PIUTANG_KLAIM` tetap saldo K-27. Kontrol TB yang tertulis di sana tetap berlaku.
- **O.3.** Cek hari klaim ditambahkan ke daftar memo engine.
- **P.** Tidak berubah.

## Masukan
Tidak ada berkas masukan yang berubah.
`POS-SALDO.csv` memuat satu baris baru, `L1.1.HARI_KAL` (hari kalender Desember 2026); baris itu tidak diisi dan tidak dipakai, karena Januari tidak punya bagian klaim bulan lalu (K-27).
