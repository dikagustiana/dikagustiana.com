# Revisi 11: perubahan kebijakan PRD-08

Boleh dibaca penyusun kunci. Jenis paket: `tb`. Tidak ada angka laporan dan pos rinci yang berubah; yang berubah hanya akun TB. Kebijakan yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
Tidak ada. K-28, K-32, K-33, K-34, K-132, K-133, dan K-134 sudah diperiksa: cara hitung dan nilainya tetap, dan sekarang juga menjadi komponen akun BIAYA_DISERAP.

## Bagian O.2: akun TB
**Akun baru BIAYA_DISERAP** (pengurang beban, kredit, ditulis negatif, kumulatif sejak Januari). Isi per bulan = jumlah dua sumber:
1. pabrik pembekuan (E3), semua produk: upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32), sebelum kredit produk ikutan;
2. tambak (E4), semua kohort kolam: upah langsung (K-133) + overhead per kohort (K-132), baik yang dikapitalisasi maupun tidak.

Tidak termasuk bahan tambak (K-127) dan bahan pabrik (K-27), pembelian benur dan bibit (K-128), dan beban kapasitas menganggur. Nilainya menurut produksi dan pekerjaan bulan itu, bukan penjualan.

**Akun baru bernilai nol:** K3_HAK_BAHAN (neraca) dan K3_BEBAN_HAK_BAHAN (laba rugi). Paket ini tidak punya kontrak ambil-atau-bayar bahan; isian dan saldo awalnya kosong.

**Akun lama:** isinya tidak berubah, termasuk HPP dan IDLE. Tidak ada akun yang dihapus.

**Hubungan kontrol TB (baru dinyatakan).** Jumlah akun neraca nol. Jumlah akun laba rugi = minus laba bersih kumulatif + saldo IDLE. IDLE satu-satunya akun reklasifikasi tanpa lawan di paket ini.

## Pos rinci dan masukan
`POS-RINCI.csv` dan semua berkas masukan tidak berubah.
