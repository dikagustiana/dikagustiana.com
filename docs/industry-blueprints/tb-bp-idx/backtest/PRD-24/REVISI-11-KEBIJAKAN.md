# REVISI 11: perubahan KEBIJAKAN PRD-24

Status: USULAN. Jenis paket: `tb`. Angka laporan, pos rinci, dan akun TB lama **tidak berubah**; yang bertambah hanya dua akun TB. Berkas ini boleh dibaca penyusun kunci.

## K-nn yang berubah
Tidak ada. Biaya produksi (K-34) tetap bahan + upah langsung + energi proses + overhead per produk.

## Bagian yang berubah: bagian O.2
- **Akun baru BIAYA_DISERAP** (pengurang beban, saldo kredit, ditulis negatif). Isi per bulan, semua produk: upah langsung per produk (K-33, ketiga bagian, termasuk biaya shift tambahan) + energi proses (K-28) + overhead per produk (K-32: alokasi pool variabel dan tetap terserap, ditambah bagian mengikuti kegiatan K-29a). Tidak termasuk biaya bahan dan beban kapasitas menganggur. Dihitung menurut produksi, bukan penjualan. Saldo akhir bulan = jumlah kumulatif sejak Januari. Semua komponennya sudah ada di pos rinci.
- **Akun baru KAPITALISASI_BIAYA** (pengurang beban): biaya SDM pabrik yang dikapitalisasi menjadi aset pengembangan. Nol di ketiga bulan, karena porsi dikapitalisasi kosong (K-17).
- Kalimat lama bahwa biaya pabrik dicatat menurut sifat "dan juga" lewat beban pokok sehingga jumlah akun laba rugi tidak sama dengan laporan, dihapus dan diganti. Definisi akun lain di tabel (termasuk HPP, IDLE, AFKIR) tidak berubah.
- Alur yang sekarang berlaku: biaya pabrik tercatat menurut sifat, dikeluarkan lewat BIAYA_DISERAP saat masuk persediaan, lalu menjadi beban lewat HPP dan AFKIR saat barang terjual atau dihapus. Biaya konversi tidak lagi tercatat dua kali.

## Hubungan kontrol TB
- Jumlah akun neraca nol.
- Jumlah akun laba rugi (kumulatif, debit positif) sama dengan minus laba bersih kumulatif ditambah saldo IDLE. IDLE satu-satunya akun reklasifikasi tanpa akun lawan di paket ini.
- Dua pemeriksaan lain (BIAYA_DISERAP dari akun menurut sifat; HPP + AFKIR dari bahan, biaya diserap, dan perubahan persediaan) ditulis di bagian O.

## Yang perlu diperbarui di kunci
Hanya baris akun BIAYA_DISERAP dan KAPITALISASI_BIAYA, tiga bulan. Kapitalisasi pengembangan yang bernilai tidak teruji di masukan ini.

## Tidak berubah
`masukan/` dan `POS-RINCI.csv`.
