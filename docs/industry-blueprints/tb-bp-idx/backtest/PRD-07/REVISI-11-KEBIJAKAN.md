# Revisi 11: perubahan kebijakan PRD-07

Jenis paket: `tb` (tidak ada pos laporan, pos rinci, atau akun TB lama yang berubah; hanya ada akun TB baru). Berkas ini boleh dibaca penyusun kunci. Status: USULAN. Yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
- **K-34 (kalimat saja).** Hitungannya tetap. Ditambah satu kalimat: upah langsung dan overhead kelompok bersama-sama disebut biaya konversi.

## Bagian O yang berubah
- **Paragraf baru di akhir bagian O:** isi akun TB `BIAYA_DISERAP` dan hubungan kontrol TB. Nomor dan kalimat lama bagian O tidak berubah.
- **Akun `BIAYA_DISERAP` (baru, bernilai).** Pengurang beban untuk biaya konversi yang diserap ke aset biologis dan persediaan hasil.
  - Isi per bulan = jumlah atas semua kelompok dari upah langsung per kelompok (K-33, pos rinci `L2.E4.UPAH_H`) + overhead per kelompok (K-32, pos rinci `L2.E4.OVH_H`, sudah termasuk bagian mengikuti kegiatan).
  - Dipakai seluruhnya: bagian yang dikapitalisasi ke aset biologis dan bagian yang langsung menjadi biaya hasil. Jangan dikali porsi dikapitalisasi.
  - Tidak termasuk: pakan, obat, bahan pemeliharaan, ternak yang dibeli, biaya kemitraan, beban kematian, amortisasi aset biologis, penyesuaian nilai wajar, dan beban kapasitas menganggur.
  - Bersaldo kredit, jadi ditulis negatif; kumulatif sejak Januari.
- **Hubungan kontrol TB (baru ditulis).** Setiap bulan jumlah akun neraca = nol, dan jumlah akun laba rugi = minus laba bersih kumulatif + saldo akun `IDLE`. `IDLE` satu-satunya akun yang mencatat ulang biaya tanpa akun lawan.

Daftar `POS-RINCI.csv` tidak berubah.

## Masukan
Tidak ada berkas masukan yang berubah.
