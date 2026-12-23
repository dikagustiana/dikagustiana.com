# REVISI 11: perubahan KEBIJAKAN PRD-57

Jenis paket: `tb`. Berkas ini boleh dibaca penyusun kunci. Tidak memuat rumus registry atau angka hasil mesin. Cara hitung lengkap ada di `KEBIJAKAN.md`; nomor yang tidak disebut di sini tidak berubah.

**Tidak ada angka laporan, akun TB lama, atau pos rinci yang berubah.** Yang bertambah: satu akun TB yang bernilai dan dua akun TB yang nol. Kunci cukup ditambah baris akun itu.

## Akun TB (bagian O.2)
- **Baru dan bernilai: `BIAYA_DISERAP`** (pengurang beban: biaya konversi yang diserap ke persediaan).
  - Komponen bulanan: upah langsung (K-33), energi proses (K-28), dan overhead per produk (K-32: alokasi pool yang terserap + bagian mengikuti kegiatan), dijumlah untuk kedua produk.
  - Tidak termasuk: biaya bahan kimia dan jasa angkat, beban kapasitas menganggur, dan kredit produk ikutan. Tidak dikurangi perubahan barang dalam proses. Dasarnya produksi bulan itu, bukan penjualan.
  - Tanda dan sifat: bersaldo kredit, ditulis **negatif**; kumulatif sejak Januari, tanpa saldo pembuka.
  - Pemeriksaan silang: jumlah bulanannya juga sama dengan (biaya SDM kelompok LANGSUNG + energi proses + nilai kesepuluh pool + bagian mengikuti kegiatan) − beban kapasitas menganggur.
- **Baru dan nol di ketiga bulan:** `K3_HAK_BAHAN` (aset: uang muka hak ambil-atau-bayar bahan) dan `K3_BEBAN_HAK_BAHAN` (beban pokok ambil-atau-bayar bahan). Bloknya kosong di paket ini.
- **Kalimat pembuka O.2 diganti.** Keterangan lama bahwa biaya pabrik tercatat menurut sifat dan sekali lagi lewat beban pokok kini salah. Biaya gaji, BPJS, penyusutan, overhead, dan energi tetap dicatat penuh di akunnya; bagian yang diserap produk dikeluarkan lewat `BIAYA_DISERAP`, lalu kembali sebagai beban pokok saat barang terjual. Isi akun lama, termasuk `HPP` dan `IDLE`, tidak berubah.
- **Kontrol TB (baru ditulis):** jumlah akun neraca = nol; jumlah akun laba rugi = − laba bersih kumulatif + saldo `IDLE`. `IDLE` satu-satunya akun reklasifikasi yang bernilai: isinya overhead tetap yang tidak terserap (K-31), yang sudah tercatat menurut sifat dan belum punya akun lawan.

## K-nn yang kalimatnya berubah
- **K-19a (blok yang tidak dipakai).** Ditambah hak ambil-atau-bayar bahan: perlakuannya bila diisi, tiga isiannya, dan saldo awalnya. Semuanya kosong di paket ini, jadi cabang ini tidak teruji.
- **K-34 (biaya produksi).** Ditambah istilah biaya konversi dan rujukan ke akun `BIAYA_DISERAP`. Cara hitung biaya produksi sama.
- **K-95 (aset modal kerja).** Aset operasi lain engine kini juga menyebut hak ambil-atau-bayar bahan (nol).

K-39 dan K-101 (deplesi) diperiksa: kalimatnya tidak pernah memuat pembayaran ambil-atau-bayar, jadi tidak diubah. K-19 (ambil-atau-bayar gas pipa, sisi penjualan) juga tetap.

## Pos rinci dan masukan
`POS-RINCI.csv` dan semua berkas `masukan/` tidak berubah. Isian dan saldo baru di `DAFTAR-INPUT.csv` dan `POS-SALDO.csv` dibiarkan kosong.
