# Revisi 11: perubahan kebijakan OPS-34

Jenis paket: `kalimat`. Boleh dibaca penyusun kunci. Status: USULAN. Tidak ada angka laporan, akun TB, atau pos rinci yang berubah, jadi kunci tidak perlu dihitung ulang. Satu baris memo di luar pos yang dinilai berubah (lihat O.3). Yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
- **K-27 Klaim saat terima.** Dinilai atas harga beli per unit di luar biaya proses sendiri, karena biaya itu tidak ditagihkan ke prinsipal. Biaya proses sendiri kosong di paket ini (K-17a), jadi dasarnya tetap harga beli penuh.

## Bagian O yang berubah
- **O.1** `L2.E1.KLAIM_TERIMA_RP`: definisinya mengikuti K-27.
- **O.2, kalimat pembuka.** Kalimat lama bahwa jumlah akun laba rugi TB tidak sama dengan laba dicabut dan diganti hubungan kontrol. Jumlah semua akun neraca nol. Jumlah semua akun laba rugi (kumulatif sejak Januari, debit positif, kredit negatif) = minus laba bersih kumulatif + saldo akun `IDLE`. `IDLE` satu-satunya akun reklasifikasi tanpa lawan: isinya beban kapasitas menganggur (K-31), yang sudah ada di akun SDM, penyusutan, dan pool. Isi tiap akun tidak berubah.
- **O.3, laba per unit baru (memo, tidak dinilai).** Selisih BBN tidak dikurangkan lagi, karena sudah ada di harga beli dan karena itu di biaya rata-rata. Nilai memo ini berubah; tidak ada pos kunci yang memakainya.

## Akun, pos rinci, dan masukan
Tidak ada akun TB yang baru, dihapus, atau berganti isi. `POS-RINCI.csv` dan semua berkas masukan tidak berubah.

## Cabang yang tidak teruji di masukan ini
- Biaya proses sendiri per unit yang terisi (K-27).
