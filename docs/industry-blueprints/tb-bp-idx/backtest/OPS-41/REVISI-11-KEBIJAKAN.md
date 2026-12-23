# REVISI 11, KEBIJAKAN OPS-41

Berkas ini boleh dibaca penyusun kunci. Status: USULAN. Jenis paket: **kalimat**.

**Tidak ada angka yang berubah.** Semua pos laporan, pos rinci, dan akun TB yang sudah ada tetap sama di ketiga bulan, jadi kunci tidak perlu dihitung ulang. Kebijakan yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
- **K-27 Kerusakan, klaim yang pulih, dan piutang klaim.** Saldo piutang klaim kini terdiri dari bagian klaim bulan itu (paling banyak seluruh klaim bulan itu) dan bagian klaim bulan lalu yang belum diterima, bila hari klaim lebih panjang daripada hari kalender bulan itu. Saldo pembuka dianggap seluruhnya diterima di Januari, dan klaim yang lebih tua dari bulan lalu tidak ikut. Hari klaim di masukan ini 20, jadi hasilnya sama dengan cara lama. Biaya perbaikan dan klaim yang pulih tidak berubah.
- **K-95 Aset modal kerja.** Hanya kalimat: piutang klaim di dalamnya mengikuti K-27 yang baru.

## Bagian O dan P
- **O, pos rincian `L2.E6.PIUTANG_KLAIM`:** diberi definisi. Isinya saldo akhir bulan menurut K-27, semua kelas dijumlah, tanpa PPN; bukan klaim yang pulih selama bulan itu.
- **O, hubungan kontrol TB:** ditulis. Jumlah akun neraca nol; jumlah akun laba rugi = minus laba bersih kumulatif ditambah saldo `IDLE`.
- **O, memo:** ditambah cek hari klaim, nol di masukan ini.
- **P:** tidak berubah. **Pos rinci:** tetap 40 pos, tidak ada yang diganti.

## Akun TB
- Tidak ada akun baru dan tidak ada akun yang keluar. `ARM_PIUTANG_KLAIM` (aset, debit) = saldo piutang klaim menurut K-27; cara hitungnya lebih lengkap, saldonya tetap.
- Akun reklasifikasi tanpa lawan di paket ini hanya `IDLE`.

## Cabang yang tidak teruji masukan ini
- hari klaim lebih panjang daripada hari kalender bulan itu, sehingga sebagian klaim bulan lalu masih menjadi piutang;
- hari klaim lebih panjang daripada dua bulan.

## Masukan
Tidak ada berkas masukan yang berubah. `POS-SALDO.csv` disegarkan mandor; tidak ada saldo pembuka baru yang perlu diisi untuk perubahan ini.
