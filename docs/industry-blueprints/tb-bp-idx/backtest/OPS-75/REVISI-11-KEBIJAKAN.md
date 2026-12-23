# Revisi 11: perubahan kebijakan OPS-75

Jenis paket: `penuh` (angka laporan dan akun TB berubah). Berkas ini boleh dibaca penyusun kunci. Status: USULAN. Yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
- **K-35b Utang kontraktor (hitungan berubah).** Saldo per perjanjian sekarang dibatasi: paling banyak saldo perjanjian itu akhir bulan lalu ditambah tagihan bulan itu, keduanya termasuk PPN. Dulu saldo hanya dihitung dari hari utang tanpa batas. Batas diuji per perjanjian, bukan atas jumlah ketiganya, dan untuk Januari memakai saldo pembuka.
- **K-35c Bunga dikapitalisasi (kalimat saja).** Hitungannya tetap. Ditambah keterangan bahwa pengurangnya punya akun TB sendiri.
- **K-71 Rekening koran (contoh angka saja).** Aturannya tetap; perkiraan penarikan Maret di kalimat contoh diperbarui karena utang kontraktor berubah.

Pos yang ikut bergerak lewat aturan lama: liabilitas modal kerja (K-96), arus kas operasi dan pendanaan (K-103), penarikan dan saldo revolver (K-71), jumlah pinjaman. Laba, kas akhir, jumlah aset, dan jumlah liabilitas tidak bergerak karena batas ini.

## Bagian O yang berubah
- **O.1** `L2.E5.UTANG_KONTRAKTOR`: definisi memuat batas K-35b. Daftar `POS-RINCI.csv` tidak berubah (40 pos).
- **O.2, akun `HPP` (kini bernilai; dulu dinyatakan tidak muncul).** Isi = nilai material pemeliharaan yang dipakai: pemakaian satuan tipe × harga rata-rata bulan itu (K-24, K-27), dijumlah untuk tipe lajur dan terminal. Debit, kumulatif sejak Januari. Bukan pembelian dan bukan beban pokok laporan.
- **O.2, akun `KAPITALISASI_BUNGA` (baru).** Isi = bunga dikapitalisasi semua perjanjian (K-35c), sama dengan jumlah pos rinci `L2.E5.BUNGA_KAPITAL`. Pengurang beban, jadi kredit dan ditulis negatif; kumulatif sejak Januari.
- **O.2, akun `BUNGA_BANK`.** Isinya tetap: bunga kedua fasilitas secara penuh, tidak dikurangi bagian yang dikapitalisasi.
- **O.2, akun `K17_UTANG_KONTRAKTOR` dan `UTANG_BANK`.** Definisinya tetap; nilainya mengikuti K-35b dan K-71.
- **O.2, hubungan kontrol (baru ditulis).** Jumlah akun neraca nol. Jumlah akun laba rugi = minus laba bersih kumulatif ditambah saldo akun `IDLE`; `IDLE` satu-satunya akun yang mencatat ulang biaya tanpa lawan. Kalimat lama bahwa jumlah akun laba rugi tidak sama dengan laba karena bahan dan bunga sudah dicabut.

## Masukan
Tidak ada berkas masukan yang berubah.
