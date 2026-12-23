# REVISI 11: perubahan KEBIJAKAN OPS-76

Jenis paket: `tb`. Berkas ini boleh dibaca penyusun kunci. Tidak memuat rumus registry atau angka hasil mesin. Cara hitung lengkap ada di `KEBIJAKAN.md`; nomor yang tidak disebut di sini tidak berubah.

**Angka laporan, pos rinci dan saldo akun TB lama tidak berubah.** Yang perlu ditambahkan ke kunci hanya dua akun TB, untuk ketiga bulan: `HPP` (berisi) dan `KAPITALISASI_BUNGA` (nol).

## Akun TB (bagian O.3)
- **`HPP` (dulu tidak muncul atau nol, sekarang berisi):** nilai pemakaian suku cadang situs **kedua tipe** E5 (K-24) pada harga rata-rata bulan itu (K-27). Akun beban, bersaldo debit (positif), **kumulatif** sejak Januari, tanpa saldo pembuka.
  - Pembanding: saldo akun ini = saldo pembuka persediaan bahan E5 + pembelian bahan E5 kumulatif (K-26) − saldo akhir persediaan bahan E5.
  - Tidak termasuk upah, energi langsung, overhead, beban kapasitas menganggur, dan perangkat E10 (perangkat bundel tetap di `K14_HPP_PERANGKAT`). Jadi akun ini **bukan** beban pokok penjualan laporan.
- **`KAPITALISASI_BUNGA` (akun baru):** pengurang beban bunga untuk bunga pinjaman yang dikapitalisasi ke hak konsesi. Bila berisi, bersaldo kredit (ditulis negatif) dan kumulatif sejak Januari. **Nol** di masukan ini. `BUNGA_BANK` tetap memuat seluruh bunga pinjaman.
- **Hubungan kontrol TB, setiap akhir bulan:**
  - jumlah semua akun neraca = nol;
  - jumlah semua akun laba rugi (termasuk pajak) = − laba bersih kumulatif + saldo akun `IDLE`.
  - `IDLE` adalah satu-satunya akun reklasifikasi yang berisi: ia mencatat ulang biaya yang sudah ada di akun menurut sifat, tanpa akun lawan. `K14_BEBAN_RD` bersifat sama, tetapi nol di masukan ini.
  - Kalimat lama bahwa pemakaian bahan tidak punya akun beban, dan bahwa jumlah akun laba rugi TB tidak bisa dicocokkan dengan laba, sudah dihapus.

## K-nn yang berubah
- **K-25c (blok yang tidak dipakai).** Ditambah aturan untuk kelengkapan: saldo utang kontraktor konsesi kini tidak bisa melebihi saldo bulan lalu ditambah tagihan bulan itu termasuk PPN. Ditambah juga nama akun TB untuk bunga yang dikapitalisasi. Keduanya **nol dan tidak teruji** di masukan ini, karena biaya konstruksi dan tingkat kapitalisasi kosong.

## Pos rinci dan masukan
`POS-RINCI.csv`, bagian P, dan semua berkas masukan tidak berubah.
