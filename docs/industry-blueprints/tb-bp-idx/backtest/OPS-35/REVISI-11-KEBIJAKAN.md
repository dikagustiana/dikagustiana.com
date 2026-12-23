# Revisi 11: perubahan kebijakan OPS-35

Jenis paket: `kalimat`. Boleh dibaca penyusun kunci. Status: USULAN. Tidak ada angka laporan, akun TB, atau pos rinci yang berubah, jadi kunci tidak perlu dihitung ulang. Yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
- **K-27 Klaim saat terima.** Dinilai atas harga beli per unit di luar biaya proses sendiri, karena biaya itu tidak ditagihkan ke pemasok. Biaya proses sendiri kosong di paket ini (K-17), jadi dasarnya tetap harga beli penuh.
- **K-10 Landed cost penawaran.** Ditambah harga beli dalam rupiah (harga lokal), apa adanya tanpa kurs dan tanpa bea. Harga lokal kosong untuk keempat produk (K-17), jadi landed cost penawaran, harga jual, dan contoh angkanya tetap.

## Bagian O yang berubah
- **O.1** `L2.E1.KLAIM_TERIMA_RP`: definisinya mengikuti K-27. `L3.OPS35.LANDED_ASUMSI`: definisinya mengikuti K-10.
- **O.2, kalimat pembuka.** Kalimat lama bahwa jumlah akun laba rugi TB tidak sama dengan laba dicabut dan diganti hubungan kontrol. Jumlah semua akun neraca nol. Jumlah semua akun laba rugi (kumulatif sejak Januari, debit positif, kredit negatif) = minus laba bersih kumulatif + saldo akun `IDLE`. `IDLE` satu-satunya akun reklasifikasi tanpa lawan: isinya beban kapasitas menganggur (K-31), yang sudah ada di akun SDM, penyusutan, dan pool. Isi tiap akun tidak berubah.

## Akun, pos rinci, dan masukan
Tidak ada akun TB yang baru, dihapus, atau berganti isi. `POS-RINCI.csv` dan semua berkas masukan tidak berubah.

## Cabang yang tidak teruji di masukan ini
- Biaya proses sendiri per unit yang terisi (K-27).
- Produk yang dibeli dalam rupiah (harga lokal terisi, K-10).
