# Revisi 11: perubahan kebijakan PRD-12

Status: USULAN. Jenis paket: `tb`. Angka laporan, pos rinci, dan akun TB lama tidak berubah. Masukan tidak berubah. Satu baris akun baru perlu ditambahkan di kunci: `AKUN:BIAYA_DISERAP`.

## K-nn yang kalimatnya berubah
- **K-34:** jumlah upah langsung, energi proses, dan overhead per produk kini diberi nama "biaya konversi", dan disebut bahwa TB mencatatnya di akun pengurang beban BIAYA_DISERAP. Cara menghitung biaya produksi tetap.
- **K-17:** daftar blok yang tidak dipakai ditambah blok hak ambil-atau-bayar bahan. Semua isiannya kosong, jadi nol.

## Bagian O yang berubah (bagian O, subbagian baru "Isi akun TB laba rugi" (di akhir bagian O))
- Subbagian "Isi akun TB laba rugi" ditambahkan di akhir bagian O, karena paket ini belum punya daftar isi akun. Isinya menegaskan akun yang sudah ada; satu-satunya akun baru yang bernilai adalah BIAYA_DISERAP.
- Kunci lama tidak menulis semua akun laba rugi (misalnya gaji, energi, dan overhead per pos). Baris yang tidak ditulis itu tidak perlu ditambahkan; hitung di dalam skrip untuk kontrol di bawah.
- **BIAYA_DISERAP (baru, bernilai).** Pengurang beban, bersaldo kredit, ditulis negatif, kumulatif sejak Januari 2027, tanpa saldo pembuka. Arus sebulan = minus jumlah semua produk dari:
  1. upah langsung yang dibebankan ke produk (K-33);
  2. energi proses (K-28);
  3. overhead per produk: alokasi sepuluh pool ditambah bagian mengikuti kegiatan (K-32, K-29a).

  Tidak termasuk: bahan, beban kapasitas menganggur, saldo barang dalam proses, dan kredit produk ikutan. Nilainya mengikuti produksi, bukan penjualan.
- **IDLE (isi tetap, keterangan ditambah).** Beban kapasitas menganggur (K-31). Akun ini mencatat ulang biaya yang sudah ada di akun gaji, penyusutan, dan overhead, dan tidak punya akun lawan.
- **K3_HAK_BAHAN dan K3_BEBAN_HAK_BAHAN (baru, nol).** Tidak perlu baris di kunci.

## Kontrol TB yang sekarang berlaku
1. Jumlah akun neraca nol tiap bulan.
2. Jumlah akun laba rugi selain IDLE = minus laba bersih kumulatif. IDLE satu-satunya akun reklasifikasi yang masih tanpa lawan di paket ini.
3. HPP + AFKIR + HPP_IKUTAN = pemakaian bahan kumulatif + biaya konversi kumulatif − kenaikan barang dalam proses, barang jadi, dan persediaan produk ikutan sejak saldo pembuka.
4. Arus BIAYA_DISERAP sebulan (tanpa tanda) = biaya SDM LANGSUNG + energi proses + jumlah sepuluh pool (bagian dasar dan bagian mengikuti kegiatan) − beban kapasitas menganggur.

## Yang tidak berubah
`POS-RINCI.csv` dan definisinya, semua berkas `masukan/`, dan semua K-nn lain.
