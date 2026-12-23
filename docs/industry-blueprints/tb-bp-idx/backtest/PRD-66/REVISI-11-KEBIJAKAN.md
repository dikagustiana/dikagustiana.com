# Revisi 11: perubahan kebijakan PRD-66

Jenis paket: `penuh` (angka laporan berubah). Status: USULAN. Berkas ini boleh dibaca penyusun kunci; rinciannya ada di `KEBIJAKAN.md`.

## Kebijakan yang berubah
- **K-33 bagian 1 (upah borongan per produk).** Upah borongan produk kini memakai tarif per pak produk itu sendiri, bukan tarif rata-rata stasiun linting. Hanya kretek lintingan tangan yang memikul upah borongan; kretek mesin dan rokok putih mesin nol. Jumlah upah borongan semua produk tidak berubah, begitu juga bagian 2 (shift) dan bagian 3 (sisa menurut jam orang).
- **K-33, tarif rata-rata stasiun linting.** Cara hitungnya tetap, tetapi kini hanya tampilan (tetap pos rinci) dan pembanding; tidak dipakai untuk membayar atau membebankan upah.
- **K-52.** Upah borongan = pak keluar linting tiap produk × tarif produk itu. Tarif stasiun di engine kosong. Jumlah yang dibayar tidak berubah.
- **K-17.** Yang kosong sekarang tarif borongan stasiun, bukan tarif borongan per produk.
- **K-34.** Ditambah definisi biaya konversi = upah langsung + energi proses + overhead per produk. Biaya produksi tetap bahan + biaya konversi, jadi cara menghitungnya sama.

Akibat K-33, yang perlu dihitung ulang: biaya produksi, barang dalam proses, biaya per pak, beban pokok, afkir, saldo barang jadi, dan cadangan NRV (K-35e) per produk; lalu beban pokok, laba, PPh, persediaan, dan ekuitas. Arus kas bersih dan kas tidak terpengaruh, karena upah yang dibayar sama.

## Bagian O dan P yang berubah
- **O.1:** tarif rata-rata stasiun linting masuk daftar tampilan.
- **O.2, akun baru `BIAYA_DISERAP`:** jumlah semua produk dari upah langsung (K-33, ketiga bagian) + energi proses (K-28) + overhead per produk (K-32, termasuk bagian mengikuti kegiatan) bulan itu. Kredit, jadi ditulis negatif; kumulatif sejak Januari. Menurut produksi, bukan penjualan. Tidak termasuk bahan, cukai, dan beban kapasitas menganggur.
- **O.2, akun baru `KAPITALISASI_BIAYA`:** nol di paket ini.
- **O.2, kalimat yang dibetulkan:** biaya pabrik tidak lagi tercatat dua kali di TB. Isi `HPP`, `AFKIR`, dan `IDLE` menurut definisinya tetap; saldo `HPP`, `AFKIR`, dan `BEBAN_NRV` berubah mengikuti K-33.
- **O.2, hubungan kontrol:** jumlah akun neraca nol; jumlah akun laba rugi = minus laba bersih kumulatif + saldo akun `IDLE`. `IDLE` satu-satunya akun reklasifikasi tanpa lawan di paket ini.
- **O.3:** definisi `L2.E2.UPAH_VARIABEL`, `L2.E2.UPAH_VAR_PRODUK`, dan `L3.PRD66.TARIF_BORONG_LINTING` disesuaikan. Daftar `POS-RINCI.csv` tidak berubah (40 pos).
- **P(b):** pembagi jumlah unit keluar linting kini hanya menyangkut tarif tampilan.

## Masukan
Tidak ada berkas masukan yang berubah. `DAFTAR-INPUT.csv` dan `POS-SALDO.csv` tetap; `AKUN-TB.csv` bertambah dua akun di atas.
