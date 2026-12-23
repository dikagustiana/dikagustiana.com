# Revisi 11: perubahan kebijakan PRD-15

Jenis paket: `tb` (tidak ada pos laporan, pos rinci, atau akun TB lama yang berubah; hanya ada akun TB baru). Berkas ini boleh dibaca penyusun kunci. Status: USULAN. Yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
- **K-34 dan K-134 (kalimat saja).** Hitungannya tetap. Ditambah istilah biaya konversi: upah langsung + energi proses + overhead per produk.
- **K-17 (daftar saja).** Blok hak ambil-atau-bayar bahan E3 ditambahkan ke daftar blok yang tidak hidup, dengan tiga input dan satu saldo awalnya; semuanya kosong.

## Bagian O yang berubah
- **O.2, akun `BIAYA_DISERAP` (baru, bernilai).** Pengurang beban untuk biaya konversi yang diserap ke persediaan.
  - Isi per bulan = jumlah atas semua produk kedua engine dari upah langsung (K-33 butir 2, K-133) + energi proses (K-28, K-128) + overhead per produk (K-32, K-132). Keenam angka itu sudah menjadi pos rinci: `L2.E3.UPAH_PRODUK`, `L2.E3.ENERGI`, `L2.E3.OVH_PRODUK`, `L2.E2.UPAH_PRODUK`, `L2.E2.ENERGI`, `L2.E2.OVH_PRODUK`.
  - Tidak termasuk: biaya bahan, kredit ikutan (tidak dikurangkan di sini), perubahan barang dalam proses, dan beban kapasitas menganggur.
  - Bersaldo kredit, jadi ditulis negatif; kumulatif sejak Januari.
- **O.2, akun yang masuk daftar dengan nilai nol di ketiga bulan:** `KAPITALISASI_BIAYA`, `K3_HAK_BAHAN`, `K3_BEBAN_HAK_BAHAN`. Isiannya kosong.
- **O.2, kalimat yang dicabut:** bahwa TB tidak seimbang menurut fungsi karena overhead dan energi tercatat menurut sifat dan sekali lagi di beban pokok. Itu tidak berlaku lagi.
- **Hubungan kontrol TB (baru ditulis).** Setiap bulan jumlah akun neraca = nol, dan jumlah akun laba rugi = minus laba bersih kumulatif + saldo akun `IDLE`. `IDLE` satu-satunya akun yang mencatat ulang biaya tanpa akun lawan.

Daftar `POS-RINCI.csv` tidak berubah.

## Masukan
Tidak ada berkas masukan yang berubah.
