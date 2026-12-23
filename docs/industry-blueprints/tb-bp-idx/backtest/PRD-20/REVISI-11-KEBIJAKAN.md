# Revisi 11: perubahan kebijakan PRD-20

Jenis paket: `tb`. Tidak ada pos laporan, pos rinci, atau akun TB lama yang berubah nilainya; hanya ada akun TB baru. Berkas ini boleh dibaca penyusun kunci. Status: USULAN. Yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
- **K-34 dan K-134 (kalimat saja).** Hitungannya tetap. Ditambah istilah biaya konversi: upah langsung + energi proses + overhead per produk; di E3 sebelum kredit sebetan.
- **K-17 (daftar saja).** Blok hak ambil-atau-bayar bahan E3 masuk daftar blok yang tidak hidup, dengan tiga input dan satu saldo awalnya; semuanya kosong.

## Bagian O.2 yang berubah
- **Akun `BIAYA_DISERAP` (baru, bernilai).** Pengurang beban untuk biaya konversi pabrik yang diserap ke persediaan.
  - Isi per bulan, dijumlah atas semua produk kedua engine = upah langsung (K-33 butir 2, K-133) + energi proses (K-28, K-128) + overhead per produk (K-32, K-132). Keenam angka itu sudah menjadi pos rinci: `L2.E3.UPAH_PRODUK`, `L2.E3.ENERGI`, `L2.E3.OVH_PRODUK`, `L2.E2.UPAH_PRODUK`, `L2.E2.ENERGI`, `L2.E2.OVH_PRODUK`.
  - Tidak termasuk: biaya bahan (juga papan dari E3), beban kapasitas menganggur, dan perubahan barang dalam proses. Kredit sebetan tidak dikurangkan di sini.
  - Menurut produksi bulan itu, bukan penjualan. Bersaldo kredit, jadi ditulis negatif; kumulatif sejak Januari.
- **Akun baru di daftar dengan nilai nol di ketiga bulan:** `KAPITALISASI_BIAYA` (gaji pabrik yang dikapitalisasi menjadi aset pengembangan; porsinya kosong), `K3_HAK_BAHAN` (akun neraca, uang muka hak ambil-atau-bayar bahan) dan `K3_BEBAN_HAK_BAHAN` (akun beban, hak yang dipakai atau hangus). Isiannya kosong.
- **Kalimat yang dicabut:** bahwa TB tidak seimbang atau tidak sama dengan laba karena biaya pabrik tercatat menurut sifat dan sekali lagi di beban pokok. Itu tidak berlaku lagi.
- **Hubungan kontrol TB (baru ditulis).** Setiap akhir bulan jumlah akun neraca = nol, dan jumlah akun laba rugi = minus laba bersih kumulatif + saldo akun `IDLE`. `IDLE` (beban kapasitas menganggur) satu-satunya akun reklasifikasi yang terisi: biayanya sudah ada di akun menurut sifat dan belum punya akun lawan. Bagian O.2 juga memuat pemeriksaan silang besar `BIAYA_DISERAP` dari biaya SDM, penyusutan, overhead, dan energi.

Daftar `POS-RINCI.csv` tidak berubah.

## Masukan
Tidak ada berkas masukan yang berubah. `DAFTAR-INPUT.csv` bertambah tiga baris dan `POS-SALDO.csv` satu baris (hak ambil-atau-bayar bahan E3); tidak ada isiannya.
