# Revisi 11 kebijakan PRD-03

Status: USULAN. Data rekaan. Jenis paket: `tb`. Tidak ada angka laporan yang berubah. Tidak ada akun TB lama yang berubah nilai atau isi. Yang bertambah hanya dua akun TB.

## K-nn
- K-01 sampai K-104 dan bagian O: tidak berubah.
- K-110 (baru): tanda saldo TB dan sifat kumulatif akun laba rugi.
- K-111 (baru): isi akun `BIAYA_DISERAP` dan `KAPITALISASI_BIAYA`.
- K-112 (baru): hubungan kontrol TB.

Ketiganya ada di bagian P, yang ditambahkan di akhir dokumen. Nomor lama tidak digeser.

## Akun TB
- **`BIAYA_DISERAP`** (baru, pengurang beban). Nilai satu bulan = jumlah semua produk dari upah langsung (seluruh biaya SDM kelompok LANGSUNG), energi proses, dan overhead teralokasi (bagian variabel dan bagian tetap yang terserap dari sepuluh pool). Tidak termasuk biaya bahan, beban kapasitas menganggur, dan perubahan barang dalam proses. Sama dengan biaya produksi bulan itu dikurangi biaya bahan. Saldonya kredit, ditulis negatif, dan kumulatif sejak Januari 2027.
- **`KAPITALISASI_BIAYA`** (masuk daftar akun, pengurang beban). Nol di ketiga bulan, karena tidak ada biaya pengembangan yang dikapitalisasi.
- Akun yang dihapus atau berganti isi: tidak ada.

## Hubungan kontrol TB
- Jumlah akun neraca sama dengan nol.
- Jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE`. `IDLE` adalah satu-satunya akun reklasifikasi yang masih tanpa lawan di paket ini.

## Kunci
`kunci.csv` memuat 26 akun TB, semuanya akun neraca. Akun laba rugi memang tidak pernah dimuat. Kedua akun baru adalah akun laba rugi, jadi tidak ada baris lama yang salah dan tidak ada baris baru yang wajib.

Bila mandor tetap ingin menguji akun baru, barisnya `AKUN:BIAYA_DISERAP` untuk tiga bulan. Semua komponennya bisa dihitung dari K-28 sampai K-33.

## Masukan dan pos rinci
Masukan tidak berubah. Paket ini tidak punya daftar pos rinci atau daftar mutasi versi baru, dan keduanya tidak dibuat.
