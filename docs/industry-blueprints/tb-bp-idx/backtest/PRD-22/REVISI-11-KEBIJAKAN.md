# REVISI 11: perubahan KEBIJAKAN PRD-22

Status: USULAN. Jenis paket: `tb`. Angka laporan, pos rinci, dan akun TB lama **tidak berubah**; yang bertambah hanya dua akun TB. Berkas ini boleh dibaca penyusun kunci.

## K-nn yang berubah
Tidak ada. Biaya produksi (K-34) tetap bahan + upah langsung + energi proses + overhead per produk.

## Bagian yang berubah: bagian O, bagian pendek baru "Isi akun TB laba rugi (tambahan revisi 11)" di akhir bagian O
- **Akun baru BIAYA_DISERAP** (pengurang beban, saldo kredit, ditulis negatif). Isi per bulan, semua produk: upah langsung per produk (K-33, ketiga bagian, termasuk biaya shift tambahan) + energi proses (K-28) + overhead per produk (K-32: alokasi pool variabel dan tetap terserap, ditambah bagian mengikuti kegiatan K-29a). Tidak termasuk biaya bahan dan beban kapasitas menganggur. Dihitung menurut produksi, bukan penjualan. Saldo akhir bulan = jumlah kumulatif sejak Januari. Semua komponennya sudah ada di pos rinci.
- **Akun baru KAPITALISASI_BIAYA** (pengurang beban): biaya SDM pabrik yang dikapitalisasi menjadi aset pengembangan. Nol di ketiga bulan, karena porsi dikapitalisasi kosong (K-17).
- Kebijakan lama tidak punya tabel isi akun TB. Bagian baru memuat dua akun di atas dan, supaya hubungan kontrolnya bisa dihitung, definisi akun biaya pabrik dan beban pokok yang isinya TIDAK berubah: HPP, IDLE, AFKIR, VARIANS, ENERGI, tujuh akun OVH_, akun SDM, PENY, PENY_ROU. Judul dan butir lama bagian O tidak berubah.
- Alur yang sekarang berlaku: biaya pabrik tercatat menurut sifat, dikeluarkan lewat BIAYA_DISERAP saat masuk persediaan, lalu menjadi beban lewat HPP saat barang terjual. Biaya konversi tidak lagi tercatat dua kali.

## Hubungan kontrol TB
- Jumlah akun neraca nol.
- Jumlah akun laba rugi (kumulatif, debit positif) sama dengan minus laba bersih kumulatif ditambah saldo IDLE. IDLE satu-satunya akun reklasifikasi tanpa akun lawan di paket ini.
- Dua pemeriksaan lain (BIAYA_DISERAP dari akun menurut sifat; HPP dari bahan, biaya diserap, dan perubahan persediaan) ditulis di bagian O.

## Yang perlu diperbarui di kunci
Hanya baris akun BIAYA_DISERAP dan KAPITALISASI_BIAYA, tiga bulan. Kapitalisasi pengembangan yang bernilai tidak teruji di masukan ini.

## Tidak berubah
`masukan/` dan `POS-RINCI.csv`.
