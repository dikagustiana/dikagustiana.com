# Revisi 11: perubahan kebijakan PRD-18

Jenis paket: `tb`. Tidak ada pos laporan, pos rinci, atau akun TB lama yang berubah nilainya; hanya ada akun TB baru. Berkas ini boleh dibaca penyusun kunci. Status: USULAN. Yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
- **K-34 (kalimat saja).** Hitungannya tetap. Ditambah istilah biaya konversi: upah langsung + energi proses + overhead per produk.

## Bagian O yang berubah
- **Akun `BIAYA_DISERAP` (baru, bernilai).** Pengurang beban untuk biaya konversi pabrik yang diserap ke persediaan.
  - Isi per bulan, dijumlah atas semua produk = upah langsung per produk (K-33, seluruhnya, termasuk biaya shift tambahan) + energi proses (K-28) + overhead per produk (K-32: alokasi pool variabel dan tetap terserap + bagian mengikuti kegiatan K-29a). Ketiga angka itu sudah menjadi pos rinci: `L2.E2.UPAH_PRODUK`, `L2.E2.ENERGI`, `L2.E2.OVH_PRODUK`.
  - Tidak termasuk: biaya bahan, beban kapasitas menganggur, dan perubahan barang dalam proses.
  - Menurut produksi bulan itu, bukan penjualan. Bersaldo kredit, jadi ditulis negatif; kumulatif sejak Januari.
- **Akun `KAPITALISASI_BIAYA` (baru di daftar, nol di ketiga bulan).** Pengurang beban untuk gaji pabrik yang dikapitalisasi menjadi aset pengembangan; porsi kapitalisasinya kosong.
- **Tabel isi akun TB laba rugi (baru ditulis).** Dokumen lama tidak menjelaskan isi akun biaya menurut sifat (gaji, upah, THR, bonus, BPJS, penyusutan, energi, overhead). Sekarang tiap akun yang terisi punya satu baris. Ini penjelasan, bukan perubahan hitungan: akun menurut sifat memuat biaya **penuh**, tanpa dikurangi bagian yang masuk persediaan; pengurangnya seluruhnya di `BIAYA_DISERAP`. Akun menurut sifat itu dibutuhkan untuk kontrol di bawah.
- **Hubungan kontrol TB (baru ditulis).** Setiap akhir bulan jumlah akun neraca = nol, dan jumlah akun laba rugi = minus laba bersih kumulatif + saldo akun `IDLE`. `IDLE` (beban kapasitas menganggur) satu-satunya akun reklasifikasi yang terisi: biayanya sudah ada di akun menurut sifat dan belum punya akun lawan. Bagian O juga memuat pemeriksaan silang besar `BIAYA_DISERAP` dari biaya SDM, penyusutan, overhead, dan energi.

Daftar `POS-RINCI.csv` tidak berubah.

## Masukan
Tidak ada berkas masukan yang berubah.
