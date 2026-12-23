# REVISI 11, KEBIJAKAN OPS-33

Berkas ini boleh dibaca penyusun kunci. Status: USULAN. Jenis paket: `tb`. Tidak ada angka laporan dan pos rinci yang berubah; hanya isi akun TB.

## Akun TB yang berubah (bagian O.2)
- **`BIAYA_DISERAP` (baru, dapur).** Pengurang beban bersaldo kredit, ditulis negatif. Arus bulan = minus jumlah ketiga menu dari: upah langsung dapur (K-133) + energi proses dapur (K-128) + overhead per menu (K-132). Tidak memuat biaya bahan, beban kapasitas menganggur dapur (K-131), komisi platform, dan biaya gudang atau ruang makan. Saldo = jumlah arus sejak Januari.
- **`HPP` (bertambah isi).** Dulu gudang + dapur. Sekarang arus bulan = beban pokok bahan terkirim gudang (K-28) + beban pokok ketiga menu (K-135) + pemakaian perlengkapan meja kedua zona dalam Rp (K-226). Debit, sebelum eliminasi, kumulatif. Upah, energi, dan overhead ruang makan tetap tidak masuk akun ini.
- **`KAPITALISASI_BIAYA` dan `KAPITALISASI_BUNGA` (baru di daftar akun).** Nol di ketiga bulan, karena kapitalisasi pengembangan (K-117) dan konsesi (K-217) tidak dipakai.
- Akun lain tidak berubah, termasuk `IDLE`.

## Hubungan kontrol TB
Tiap akhir bulan: jumlah akun neraca = 0; jumlah semua akun laba rugi = minus laba bersih kumulatif + saldo akun `IDLE`. `IDLE` satu-satunya akun reklasifikasi tanpa lawan. Kalimat lama bahwa jumlah akun laba rugi tidak sama dengan laba laporan sudah diganti.

## K-nn yang kalimatnya berubah
- **K-134:** upah langsung, energi proses, dan overhead per menu diberi nama biaya konversi dapur. Jumlah biaya produksi tetap.
- **K-226:** ditambah keterangan bahwa pemakaian perlengkapan meja masuk akun `HPP`.
- **K-27:** klaim bahan ditolak dihitung tanpa biaya proses sendiri. Biaya proses kosong, jadi angkanya sama.
- **K-217:** ditambah batas saldo utang kontraktor konsesi (paling banyak saldo bulan lalu + tagihan bulan itu) dan akun bunga dikapitalisasi. Blok ini kosong.
- **K-117:** ditambah nama akun kapitalisasi pengembangan yang nol.

Tidak teruji di masukan ini: biaya proses gudang yang terisi, konsesi, dan kapitalisasi.

## Pos rinci dan masukan
`POS-RINCI.csv` dan bagian O.1 tidak berubah. Tidak ada berkas masukan yang berubah.
