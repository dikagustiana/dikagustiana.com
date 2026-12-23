# REVISI 11: perubahan KEBIJAKAN OPS-58

Jenis paket: `tb`. Berkas ini boleh dibaca penyusun kunci. Tidak memuat rumus registry atau angka hasil mesin. Cara hitung lengkap ada di `KEBIJAKAN.md`; nomor yang tidak disebut di sini tidak berubah.

**Angka laporan, pos rinci, pos memo, dan saldo akun TB lama tidak berubah.** Yang perlu ditambahkan ke kunci hanya dua akun TB, untuk ketiga bulan: `HPP` (berisi) dan `KAPITALISASI_BUNGA` (nol).

## Akun TB (bagian O.2 dan O.3)
- **`HPP` (dulu tidak muncul atau nol, sekarang berisi):** nilai pemakaian **kelima** bahan pada harga rata-rata bulan itu (K-27): BBM, lumpur, mata bor, dan suku cadang kedua kelas rig, ditambah jasa sub-kontrak lini layanan. Volumenya menurut K-24, jadi hari siaga dan pindah ikut. Akun beban, bersaldo debit (positif), **kumulatif** sejak Januari, tanpa saldo pembuka.
  - Pembanding: saldo akun ini = saldo pembuka persediaan bahan E5 + pembelian bahan E5 kumulatif (K-26) − saldo akhir persediaan bahan E5.
  - Tidak termasuk upah, overhead, dan beban kapasitas menganggur. Jadi akun ini **bukan** beban pokok penjualan laporan.
- **`KAPITALISASI_BUNGA` (akun baru):** pengurang beban bunga untuk bunga pinjaman yang dikapitalisasi ke hak konsesi. Bila berisi, bersaldo kredit (ditulis negatif) dan kumulatif sejak Januari. **Nol** di masukan ini. `BUNGA_BANK` tetap memuat seluruh bunga pinjaman.
- **Akun `ENERGI`:** isinya tetap nol; keterangannya kini menyebut BBM masuk `HPP` saat dipakai.
- **O.3, penjumlah ulang upah crew (memo):** kini hanya jumlah upah langsung kedua kelas rig. Dulu upah harian ditambahkan lagi di atasnya. Upah harian nol di masukan ini, jadi angkanya sama. Pos ini tidak masuk kunci. Pos rinci biaya crew per hari rig (O.1) **tidak** berubah.
- **Hubungan kontrol TB, setiap akhir bulan:**
  - jumlah semua akun neraca = nol;
  - jumlah semua akun laba rugi (termasuk pajak) = − laba bersih kumulatif + saldo akun `IDLE`.
  - `IDLE` adalah satu-satunya akun reklasifikasi yang berisi: ia mencatat ulang biaya yang sudah ada di akun menurut sifat, tanpa akun lawan.
  - Kalimat lama bahwa pemakaian bahan tidak punya akun beban, dan bahwa jumlah akun laba rugi TB tidak bisa dicocokkan dengan laba, sudah dihapus.

## K-nn yang berubah
- **K-17 (blok yang tidak dipakai).** Ditambah aturan untuk kelengkapan: saldo utang kontraktor konsesi kini tidak bisa melebihi saldo bulan lalu ditambah tagihan bulan itu termasuk PPN. Ditambah juga nama akun TB untuk bunga yang dikapitalisasi. Keduanya **nol dan tidak teruji** di masukan ini, karena biaya konstruksi dan tingkat kapitalisasi kosong.

## Pos rinci dan masukan
`POS-RINCI.csv`, bagian P, dan semua berkas masukan tidak berubah.
