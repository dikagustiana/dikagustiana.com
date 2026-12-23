# Revisi 11: perubahan kebijakan OPS-30

Boleh dibaca penyusun kunci. Kebijakan yang tidak disebut di sini tidak berubah. Jenis paket: `kalimat`.

**Tidak ada angka kunci yang berubah di paket ini; kunci tidak perlu dihitung ulang.** Yang berubah nilainya hanya satu baris memo lapis khusus (penjualan hilang, bagian O.3), yang tidak ada di pos laporan, akun TB, maupun pos rinci.

## K-nn yang berubah
- **K-27, klaim saat terima.** Klaim kini dinilai pada harga perolehan per unit **dikurangi biaya proses sendiri per unit**, karena biaya proses sendiri tidak ditagihkan ke pemasok. Di masukan ini biaya proses per unit kosong (nol) untuk semua produk, jadi hasilnya sama dengan cara lama.

K-25, K-26, K-28, K-28c, dan K-31 sudah diperiksa dan tidak berubah.

## Bagian O dan P
- **O.1.** Daftar pos rinci tetap 40 dan tidak ada yang diganti. Definisi `L2.E1.KLAIM_TERIMA_RP` mengikuti K-27.
- **O.2.** Tidak ada akun TB baru, dihapus, atau berganti isi. Yang dibetulkan kalimat pengantarnya:
  - Biaya layan yang dibebankan ke beban pokok laporan tidak punya akun sendiri, jadi biaya gudang **tidak** tercatat dua kali di TB. Kalimat lama menyebut sebaliknya.
  - Hubungan kontrol di tiap akhir bulan: jumlah semua akun neraca nol; jumlah semua akun laba rugi sama dengan minus laba bersih kumulatif sejak Januari ditambah saldo akun `IDLE`.
  - `IDLE` (beban kapasitas menganggur, K-31; debit, kumulatif sejak Januari) adalah satu-satunya akun reklasifikasi di paket ini: ia mencatat ulang biaya tetap yang sudah ada di akun menurut sifat, tanpa akun lawan. Isinya tidak berubah.
- **O.3.** Memo penjualan hilang lapis khusus kini jumlah penjualan hilang keempat produk, sekali saja. Sebelumnya hasil itu masih dikali jumlah kanal (tiga), sehingga tercatat tiga kali lipat. Memo ini tidak masuk kunci.
- **P.** Tidak berubah.

## Cabang yang tidak teruji di masukan ini
Biaya proses sendiri per unit yang tidak nol, bersama unit yang diklaim saat terima. Cara lama dan cara baru tidak bisa dibedakan oleh kunci paket ini.

## Masukan
Tidak ada berkas masukan yang berubah.
