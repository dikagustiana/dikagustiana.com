# Revisi 11: perubahan kebijakan PRD-71

Boleh dibaca penyusun kunci. Jenis paket: `tb`. **Tidak ada angka laporan, saldo neraca, atau pos rinci yang berubah.** Yang berubah hanya isi akun TB laba rugi. Kebijakan yang tidak disebut di sini tidak berubah.

## Akun TB yang berubah (O.2)

Kedua akun adalah pengurang beban: saldonya kredit, ditulis negatif, dan kumulatif sejak Januari seperti akun laba rugi lain.

- **BIAYA_DISERAP (akun baru, bernilai).** Isi per bulan, semua produk: upah langsung per produk (K-33, ketiga bagian) + energi proses per produk (K-28) + overhead per produk (K-32, alokasi pool ditambah bagian mengikuti kegiatan). Tidak termasuk biaya bahan dan beban kapasitas menganggur. Mengikuti produksi, bukan penjualan. Semua komponennya sudah ada di kunci rinci (pos upah langsung, energi, dan overhead per produk).
- **KAPITALISASI_BIAYA (kini bernilai).** Isi per bulan: kapitalisasi pengembangan K-29b, yaitu (biaya SDM TIDAK_LANGSUNG + biaya SDM STAF_PABRIK) × porsi biaya bersama × porsi dikapitalisasi. Amortisasinya tetap di akun amortisasi pengembangan. Akun SDM tetap mencatat biaya penuh.
- **ENERGI:** isinya tetap (energi proses seluruhnya); keterangannya kini menunjuk BIAYA_DISERAP sebagai pengurangnya.

Akun lain tidak berubah isi, termasuk HPP, IDLE, akun SDM, akun overhead, dan penyusutan.

## Hubungan kontrol TB (O.2)

Kalimat lama bahwa biaya pabrik tercatat dua kali sehingga jumlah akun laba rugi tidak sama dengan laba dihapus. Yang berlaku sekarang, tiap akhir bulan:
- jumlah semua akun neraca = nol;
- jumlah semua akun laba rugi = minus laba bersih kumulatif + saldo akun IDLE. IDLE satu-satunya akun reklasifikasi tanpa akun lawan di paket ini;
- BIAYA_DISERAP bulan itu = seluruh biaya pabrik menurut sifat (sesudah dikurangi kapitalisasi pengembangan) − beban kapasitas menganggur;
- biaya bahan dipakai + biaya konversi = beban pokok produk + afkir + kenaikan saldo barang dalam proses + kenaikan saldo barang jadi (sebelum cadangan usang).

## K-nn yang kalimatnya berubah (hitungan tetap)

- **K-16.** Baris isian porsi penjualan internal di lapis khusus dihapus; satu-satunya isian adalah porsi penjualan internal di engine, yang kosong. Eliminasi tetap nol. Daftar Input diperbarui.
- **K-29b.** Ditambah satu kalimat: di TB, bagian yang dikapitalisasi dikurangkan lewat KAPITALISASI_BIAYA.
- **K-34.** Ditambah istilah "biaya konversi" (upah langsung + energi proses + overhead per produk) dan rujukan ke akun BIAYA_DISERAP.

## Pos rinci dan masukan

`POS-RINCI.csv` tidak berubah. Berkas di `masukan/` tidak berubah. `DAFTAR-INPUT.csv` tidak lagi memuat baris porsi penjualan internal lapis khusus; baris itu memang tidak pernah diisi.
