# Revisi 11: perubahan kebijakan OPS-39

Boleh dibaca penyusun kunci. Jenis paket: `penuh` (angka laporan berubah). Kebijakan yang tidak disebut di sini tidak berubah. Perubahan revisi 10 tetap berlaku.

## K-nn yang berubah

**Piutang klaim asuransi (mengubah angka)**
- **K-27.** Saldo piutang klaim kini jumlah dua bagian: klaim bulan itu yang belum cair, paling banyak sebesar klaim bulan itu; dan sisa klaim bulan lalu, yang hanya ada bila hari klaim lebih panjang daripada hari kalender bulan itu. Sebelumnya hanya klaim bulan itu × hari klaim ÷ hari kalender, tanpa batas. Saldo pembuka dianggap cair di Januari, dan klaim yang lebih lama dari bulan lalu tidak pernah ikut.
- Biaya perbaikan darurat dan klaim yang pulih (pendapatan lain-lain) di K-27 tidak berubah.

**Klaim selisih terima gudang (angka tidak berubah)**
- **K-122.** Ditambah ketentuan: bila harga beli kelak diisi, klaim selisih terima dinilai tanpa biaya proses sendiri. Di masukan ini harga beli kosong, jadi klaim itu tetap nol.

K-95 dan K-155 merujuk K-27 dan kalimatnya tetap.

Yang ikut bergerak, di Februari dan Maret saja: aset modal kerja, arus kas operasi, arus kas bersih, dan kas (termasuk kas sebelum revolver). Perubahan kas menutup perubahan piutang, jadi jumlah aset tetap. Laba rugi, liabilitas, dan ekuitas tidak berubah, dan revolver tetap tidak bergerak.

## Bagian O dan P
- **O.1.** Tidak ada pos rinci yang diganti dan tidak ada angka pos rinci yang berubah.
- **O.2.** Tidak ada akun TB baru atau dihapus. `ARM_PIUTANG_KLAIM` (aset, saldo akhir bulan, debit) berganti isi: klaim bulan itu ditambah sisa klaim bulan lalu yang belum cair, menurut K-27. Saldo `KAS` ikut berubah. Kontrol TB tetap: jumlah akun neraca nol; jumlah akun laba rugi tanpa `IDLE` sama dengan minus laba bersih kumulatif. `IDLE` satu-satunya akun reklasifikasi.
- **O.3.** Memo cek hari klaim ditambahkan; nilainya nol di ketiga bulan.
- **P.** Tidak berubah.

## Masukan
Tidak ada berkas masukan yang berubah. `POS-SALDO.csv` memuat satu baris baru, `L1.1.HARI_KAL` (hari kalender); baris itu tidak diisi dan tidak diperlukan, karena sisa klaim bulan lalu nol di Januari.
