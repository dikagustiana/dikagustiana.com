# Revisi 11: perubahan kebijakan PRD-10

Boleh dibaca penyusun kunci. Jenis paket: `tb`. Tidak ada angka laporan dan pos rinci yang berubah; yang berubah hanya akun TB. Kebijakan yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
Tidak ada. K-28, K-32, K-33, K-34, K-132, K-133, dan K-134 sudah diperiksa: cara hitung dan nilainya tetap, dan sekarang juga menjadi komponen akun BIAYA_DISERAP.

## Bagian O.2: akun TB
**Akun baru BIAYA_DISERAP** (pengurang beban, kredit, ditulis negatif, kumulatif sejak Januari). Isi per bulan = jumlah dua sumber:
1. pabrik (E3), semua produk: upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32), sebelum kredit produk ikutan;
2. kebun (E4), semua kohort: upah langsung (K-133) + overhead per kohort (K-132), baik yang dikapitalisasi maupun tidak.

Tidak termasuk pupuk dan pestisida (K-127) serta bahan pabrik (K-27), pembelian bibit (K-128) dan amortisasi aset biologis (K-135), dan beban kapasitas menganggur. Nilainya menurut produksi dan pekerjaan bulan itu, bukan penjualan.

**Akun baru bernilai nol:** K3_HAK_BAHAN (neraca) dan K3_BEBAN_HAK_BAHAN (laba rugi). Paket ini tidak punya kontrak ambil-atau-bayar bahan; isian dan saldo awalnya kosong.

**Akun lama:** isinya tidak berubah, termasuk HPP dan IDLE. Tidak ada akun yang dihapus.

**Hubungan kontrol TB (baru dinyatakan).** Jumlah akun neraca nol. Jumlah akun laba rugi = minus laba bersih kumulatif + saldo IDLE. IDLE satu-satunya akun reklasifikasi tanpa lawan di paket ini. Kalimat lama bahwa TB tidak seimbang menurut fungsi sudah dihapus karena kini salah.

## Pos rinci dan masukan
`POS-RINCI.csv` dan semua berkas masukan tidak berubah.
