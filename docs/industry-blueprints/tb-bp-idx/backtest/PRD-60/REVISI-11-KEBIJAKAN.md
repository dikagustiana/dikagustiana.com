# REVISI 11, KEBIJAKAN PRD-60

Berkas ini boleh dibaca penyusun kunci. Status: USULAN. Jenis paket: **kalimat**.

**Tidak ada angka yang berubah.** Semua pos laporan, pos rinci, dan akun TB yang sudah ada tetap sama di ketiga bulan, jadi kunci tidak perlu dihitung ulang. Kebijakan yang tidak disebut di sini tidak berubah.

## K-nn yang berubah
- **K-17 Blok yang tidak dipakai.** Isian porsi penjualan kepada pihak berelasi di lapis khusus dihapus. Isian itu selalu kosong. Yang tersisa hanya porsi penjualan ke engine lain di engine, juga kosong.
- **K-31 Beban kapasitas menganggur.** Bila jam orang ketiga kontrak di suatu bulan nol, seluruh biaya SDM kelompok LANGSUNG masuk beban kapasitas menganggur bulan itu. Dulu biaya itu tidak sampai ke laba rugi.
- **K-33 Upah langsung.** Ditambah rujukan ke K-31 untuk bulan tanpa jam orang.
- **K-37 Beban pokok.** Keterangan isi beban menganggur ditambah. Kalimat kontrol overhead kini mengecualikan tenaga langsung tanpa jam orang.
- **K-14.** Hanya kalimat: tambahan itu bukan biaya kontrak dan tidak masuk EAC.

## Bagian O dan P
- **O.1:** definisi `L2.E7.IDLE` diperjelas. **O.2:** isi akun `IDLE` diperjelas; hubungan TB dengan laporan tetap (beda hanya `IDLE`; jumlah akun neraca nol).
- **O.3, porsi penjualan internal:** ditulis ulang. Penjualan ke pelanggan berelasi diperlakukan seperti penjualan biasa.
- **P(b):** keterangan upah langsung bila jam orang nol diperjelas.
- **Pos rinci:** tetap 40 pos, tidak ada yang diganti.

## Akun TB
- Tidak ada akun baru dan tidak ada akun yang keluar. `IDLE` berganti isi secara definisi saja: beban kapasitas menganggur menurut K-31, dijumlah sejak Januari, debit. Isinya bagian tetap pool yang tidak terserap, ditambah isi pool yang basisnya nol, ditambah biaya tenaga langsung di bulan tanpa jam orang. Dua bagian terakhir nol di masukan ini, jadi saldonya tetap.

## Cabang yang tidak teruji masukan ini
- bulan tanpa jam orang sama sekali: jam orang tidak nol di setiap bulan;
- pool yang basisnya nol: semua basis pool tidak nol di setiap bulan.

## Masukan
Tidak ada berkas masukan yang berubah. `DAFTAR-INPUT.csv` tidak lagi memuat `L3.PRD60.PORSI_INTERNAL_C`; isian itu memang tidak pernah ada di `isian.csv`.
