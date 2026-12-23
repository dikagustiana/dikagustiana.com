# REVISI 11, KEBIJAKAN OPS-46

Berkas ini boleh dibaca penyusun kunci. Status: USULAN. Jenis paket: **kalimat**.

**Tidak ada angka yang berubah.** Semua pos laporan, pos rinci, dan akun TB yang sudah ada tetap sama di ketiga bulan, jadi kunci tidak perlu dihitung ulang. Kebijakan yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
- **K-31 Beban kapasitas menganggur.** Bila jam orang semua proyek di suatu bulan nol, seluruh biaya SDM kelompok LANGSUNG masuk beban kapasitas menganggur bulan itu. Dulu biaya itu tidak sampai ke laba rugi. Sekaligus ditulis aturan yang sudah berlaku sejak dulu: isi pool yang basisnya nol juga masuk beban ini.
- **K-33 Upah langsung.** Kalimat bahwa biaya itu tidak masuk laba rugi, dan bahwa jam orang wajib tidak nol, diganti dengan rujukan ke K-31.
- **K-37 Beban pokok.** Keterangan isi beban menganggur ditambah. Kalimat kontrol overhead kini mengecualikan tenaga langsung tanpa jam orang.
- **K-14 dan K-32.** Hanya kalimat: beban menganggur bukan biaya kontrak, dan basis yang nol mengikuti K-31.

## Bagian O dan P
- **O:** pos rincian `L2.E7.IDLE` diberi definisi, dan hubungan kontrol TB ditulis: jumlah akun neraca nol; jumlah akun laba rugi = minus laba bersih kumulatif ditambah saldo `IDLE`, satu-satunya akun reklasifikasi.
- **P:** jumlah basis alokasi (jam orang, jam sumber daya, nilai terpasang, luas) dipindah dari daftar pembagi yang memberi galat, karena nilai nol diatur K-31 sampai K-33. Skenario tetap menjaganya tidak nol.
- **Pos rinci:** tetap 40 pos, tidak ada yang diganti.

## Akun TB
- Tidak ada akun baru dan tidak ada akun yang keluar. `IDLE` berganti isi secara definisi saja: beban kapasitas menganggur menurut K-31, dijumlah sejak Januari, debit. Isinya bagian tetap pool yang tidak terserap, ditambah isi pool yang basisnya nol, ditambah biaya tenaga langsung di bulan tanpa jam orang. Dua bagian terakhir nol di masukan ini, jadi saldonya tetap.

## Cabang yang tidak teruji masukan ini
- bulan tanpa jam orang sama sekali: jam orang tidak nol di setiap bulan;
- pool yang basisnya nol: semua basis pool tidak nol di setiap bulan.

## Masukan
Tidak ada berkas masukan yang berubah.
