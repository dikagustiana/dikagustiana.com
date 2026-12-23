# Revisi 11: perubahan kebijakan OPS-42

Boleh dibaca penyusun kunci. Jenis paket: `penuh` (angka laporan berubah). Kebijakan yang tidak disebut di sini tidak berubah. Perubahan revisi 10 tetap berlaku.

## K-nn yang berubah

**Piutang klaim asuransi armada (mengubah angka)**
- **K-127.** Saldo piutang klaim asuransi kini jumlah dua bagian: klaim bulan itu yang belum cair, paling banyak sebesar klaim bulan itu; dan sisa klaim bulan lalu, yang hanya ada bila hari klaim lebih panjang daripada hari kalender bulan itu. Sebelumnya hanya klaim bulan itu × hari klaim ÷ hari kalender, tanpa batas. Saldo pembuka dianggap cair di Januari, dan klaim yang lebih lama dari bulan lalu tidak pernah ikut.
- Biaya perbaikan darurat dan klaim yang pulih (pendapatan lain-lain) di K-127 tidak berubah.
- **K-84.** Aturannya tetap; hanya angka penanda utang PPh Maret yang diganti.

**Klaim saat terima dari pemasok (angka tidak berubah)**
- **K-27.** Klaim saat terima dinilai tanpa biaya proses sendiri per unit. Di masukan ini biaya proses kosong, jadi nilainya sama seperti sebelumnya.

K-28c (piutang klaim **pemasok**) tidak berubah: hari tagihnya tetap tidak dibatasi. Jangan disamakan dengan K-127. K-95 merujuk K-127 dan kalimatnya tetap.

Yang ikut bergerak:
- Februari: aset modal kerja, jumlah aset, arus kas operasi dan pendanaan, revolver, dan jumlah liabilitas.
- Maret: bunga revolver, laba sebelum pajak, pajak kini, utang PPh, laba bersih dan komprehensif, saldo laba, ekuitas, liabilitas modal kerja, jumlah liabilitas, revolver, serta arus kas operasi dan pendanaan.

Januari, kas akhir, beban pokok, EBITDA, dan laba usaha tidak berubah.

## Bagian O dan P
- **O.1.** Tidak ada pos rinci yang diganti dan tidak ada angka pos rinci yang berubah.
- **O.2.** Tidak ada akun TB baru atau dihapus. `ARM_PIUTANG_KLAIM` (aset, saldo akhir bulan, debit) berganti isi: klaim bulan itu ditambah sisa klaim bulan lalu yang belum cair, menurut K-127. Saldo `UTANG_BANK` berubah sejak Februari; `BUNGA_BANK`, `PAJAK_KINI`, `UTANG_PPH`, dan `SALDO_LABA` di Maret.
- **O.2, kontrol TB** kini dinyatakan: jumlah akun neraca nol; jumlah akun laba rugi tanpa `IDLE` sama dengan minus laba bersih kumulatif. `IDLE` satu-satunya akun reklasifikasi. Ini penegasan, bukan perubahan hitungan.
- **O.3.** Memo cek hari klaim ditambahkan; nilainya nol di ketiga bulan.
- **P.** Tidak berubah.

## Masukan
Tidak ada berkas masukan yang berubah. `POS-SALDO.csv` memuat satu baris baru, `L1.1.HARI_KAL` (hari kalender); baris itu tidak diisi dan tidak diperlukan, karena sisa klaim bulan lalu nol di Januari.
