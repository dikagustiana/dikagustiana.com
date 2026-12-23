# CATATAN PENYUSUN: kunci OPS-42 (REKAAN)

Bahan: `KONTRAK.md`, `KEBIJAKAN.md`, `DAFTAR-INPUT.csv` (hanya beberapa baris pertama), `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan `masukan/` OPS-42; contoh OPS-31 (`hitung.py`, `tulis.py`, sebagian `kunci_md.py`, sebagian `CATATAN-PENYUSUN.md`, tiga baris pertama kunci).
Skrip: `/home/claude/skenario_ops42/kunci/hitung.py`, `tulis.py`, `kunci_md.py` (jalankan berurutan dengan `python3 -I`).

## A. Independensi
1. Tidak ada berkas terlarang yang dibuka, dicari isinya, atau dijalankan. `masukan/` hanya dibaca, tidak diubah.
2. `KEBIJAKAN.md` sendiri memuat banyak angka hasil sebagai contoh (faktor serap, beban menganggur, beban pokok Januari, trip, saldo utang PPh, saldo revolver). Rumus ditulis dari kalimat kebijakan, lalu hasilnya dicocokkan dengan contoh itu; yang diperiksa cocok sejak hitungan pertama, tanpa penyesuaian. Bila contoh itu berasal dari mesin, kecocokannya bukan bukti independen.

## B. Tafsiran yang dipakai
1. **K-128, awal penyusutan unit baru.** Mulai bulan pembelian (Februari), sesuai kalimat kebijakan, walau unit baru beroperasi Maret. Terpengaruh: beban pokok armada, `ASET_UNIT_SALDO`, penyusutan total.
2. **K-28c, klaim ditolak.** Persen tolak dikenakan pada seluruh klaim terhitung termasuk rabat dan insentif, dan menambah beban pokok. Rabat di biaya rata-rata tidak dikoreksi.
3. **K-133, upah awak.** Dasar pembagian adalah kebutuhan awak (12 : 10, lalu 14 : 10), bukan orang-hari siap. Pool 1, 2, dan 9 armada memakai orang-hari siap.
4. **K-31 dan K-131, beban menganggur.** Mencakup bagian tetap semua pool, termasuk SDM tidak langsung, staf, dan penyusutan. Faktor serap tidak dikenakan pada bagian bertarif dan upah.
5. **K-129, asuransi tabung.** Premi 4.000 tabung ikut pool 4 dan dibebankan ke dua kelas truk; memakai unit tersedia (armada akhir bulan lalu).
6. **K-81, dasar PPN masukan.** Unit armada baru dan belanja modal register masuk dasar PPN masukan, tetapi tidak masuk dasar utang lain-lain. Servis dan perbaikan darurat masuk keduanya; uang jalan tidak masuk keduanya (berubah di revisi 10, lihat bagian E).
7. **K-84 dan K-82.** Saldo PPh lebih bayar (Februari dan Maret) tetap negatif di liabilitas modal kerja, tidak dipindah ke aset.
8. **K-64.** Nilai kini dihitung sebagai jumlah 36 pembayaran, pembayaran pertama tanpa diskonto. Bunga Februari nol.
9. **K-122, target stok input.** Pemakaian bulan berikut dibagi hari kalender bulan berjalan; hari stok pelumas dan ban 30, solar 3.
10. **Akun TB.** Menurut bagian O.2. `IDLE` memuat kedua engine dan merupakan pencatatan kedua atas biaya yang sudah ada di akun menurut sifat. `SALDO_LABA` memuat laba berjalan. Akun yang disebut nol oleh O.2, dan pos GA_ tanpa isian, ditulis 0. Uji: akun neraca berjumlah nol; akun laba rugi tanpa `IDLE` = −laba bersih kumulatif, tiap bulan.
11. **Pembulatan.** Setengah dibulatkan menjauhi nol; `kunci.csv` ke rupiah, `kunci_rinci.csv` enam desimal.

## C. Pos yang dilewati
Tidak ada. Semua 41 pos laporan, 143 akun, dan 40 pos rinci terisi. Pos memo O.3 (tabung di pelanggan, margin, cek) tidak diminta di berkas kunci dan tidak ditulis.

## D. Tidak teruji oleh skenario ini
- Semua faktor skenario (K-08), kurs, retur, promo, penghapusan stok, docking, penjualan internal, pihak ketiga, dan setoran modal: kosong.
- Batas minimal nol pada pembelian produk dan input, plafon revolver, kapasitas isi truk, batas nilai buku pada penyusutan unit, saldo PPN lebih bayar, dan rugi fiskal: tidak pernah mengikat.
- Utilisasi depot selalu ditentukan rasio unit ditangani di `pengisian dan muat`; ruang tangki tidak pernah menjadi acuan.
- Isian yang tidak memengaruhi angka: `L2.E1.HC_HARIAN`, `L1.9.TARIF_JAM_HARIAN`, `L2.E6.PORSI_ENERGI`, `L3.OPS42.TABUNG_KELUAR`, `L3.OPS42.TABUNG_KEMBALI`, saldo awal `L3.OPS42.TABUNG_DI_PELANGGAN`.

## E. Revisi 10
Masukan tidak berubah. Kunci dan skrip lama disimpan di `/home/claude/skenario_ops42/kunci/lama9/`; pembanding lama lawan baru: `beda_lama9.py` di folder skrip.

1. **Yang diubah di hitungan.**
   - K-124, K-152, K-66, K-81, K-92: uang jalan keluar dari overhead tunai gabungan, jadi tidak berakrual, tidak berutang, dan tidak berPPN masukan. Di uji kas metode langsung uang jalan menjadi pembayaran tunai tersendiri. Beban pokok dan kasbon tetap.
   - K-150, K-112, K-08: trip dasar dari volume jual sebelum skenario volume; faktor skenario dikalikan sekali di trip armada. Pos `TRIP_BBM` dan `TRIP_GAS` memakai trip dasar.
   - K-128, K-128a: cicilan pembelian dikurangi bagian yang dilepas (porsi rata-rata per kelas), minimal nol, batas atas dikurangi nilai buku unit dilepas.
2. **Pos kunci yang berubah** (baru dikurangi lama, rupiah; Januari / Februari / Maret).

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| L2.IF.OVH_TUNAI dan L1.13.DASAR_BELI_LAIN | -87.095.850 | -72.559.107 | -92.981.431 |
| L1.13.PPN_MASUKAN | -8.622.489 | -7.183.352 | -9.205.162 |
| L1.13.SALDO_PPN | 8.622.489 | 7.183.352 | 9.205.161 |
| L1.13.SETOR_PPN | 0 | 8.622.489 | 7.183.352 |
| Saldo utang lain-lain (turun) | -92.630.651 | -85.438.348 | -98.890.250 |
| Saldo akrual (turun) | -14.047.717 | -12.956.984 | -14.997.005 |
| L1.15.MK_LIAB | -98.055.879 | -91.427.703 | -105.100.641 |
| Saldo pinjaman bank (naik) | 98.055.879 | 92.192.539 | 106.584.578 |
| L1.15.AK_OPERASI (AK_PENDANAAN kebalikannya) | -98.055.879 | 5.863.340 | -14.392.040 |
| L1.15.KEUANGAN (LSP kebalikannya) | 0 | 980.559 | 921.925 |
| L1.13.PPH | 0 | -215.723 | -202.824 |
| L1.13.PPH_YTD dan L1.13.UTANG_PPH | 0 | -215.723 | -418.546 |
| L1.15.LABA_BERSIH dan LABA_KOMPREHENSIF | 0 | -764.835 | -719.102 |
| L1.15.EKUITAS dan L1.13.SALDO_LABA | 0 | -764.836 | -1.483.937 |
| L1.15.TOTAL_LIAB | 0 | 764.836 | 1.483.938 |

   Akun TB yang ikut: AKRUAL, UTANG_LAIN, PPN_MASUK, UTANG_BANK sejak Januari; UTANG_PPN, UTANG_PPH, SALDO_LABA, BUNGA_BANK, PAJAK_KINI sejak Februari. Kas akhir dan jumlah aset tidak berubah. Di `kunci_rinci.csv` hanya `L2.IF.OVH_TUNAI` yang berubah.
3. **Tidak teruji.** Skenario volume dan pelepasan unit kelolaan kosong. Uji coba di luar kunci: dengan skenario volume 10%, volume jual dan trip sama-sama naik tepat 10% dan semua identitas tetap nol. Cabang pelepasan baru diuji hitungan nilai bukunya saja; hasil kas dan laba rugi pelepasannya tidak dihitung, dan skrip berhenti bila isiannya terisi.
4. **Tafsiran.** Tidak ada tafsiran baru yang memengaruhi angka. `KEBIJAKAN.md` memuat angka penanda baru yang terlihat sebelum menghitung; hasilnya cocok tanpa penyesuaian, tetapi itu bukan bukti independen.
5. **Independensi.** Tidak ada berkas terlarang yang dibuka.

## F. Revisi 11
Masukan tidak berubah (md5 kelima berkas sama sebelum dan sesudah). Kunci dan skrip lama disimpan di `/home/claude/skenario_ops42/kunci/lama10/`.

1. **Yang diubah di hitungan.**
   - K-127: piutang klaim asuransi = klaim bulan itu × 30 ÷ hari kalender, paling banyak sebesar klaimnya, ditambah klaim bulan lalu × (30 − hari kalender bulan itu, minimal nol) ÷ hari kalender bulan lalu, paling banyak sebesar klaim bulan lalu; bagian kedua nol di Januari.
   - K-27: klaim saat terima = unit diklaim × harga beli, tanpa biaya proses. Hitungan lama sudah begitu; skrip kini berhenti bila biaya proses terisi, karena pengaruhnya ke nilai persediaan tidak ditulis.
   - K-28c (piutang klaim pemasok) tidak diubah dan tetap tidak dibatasi.
2. **Pos kunci yang berubah** (baru dikurangi lama, rupiah; Januari tidak berubah).

| Pos | Februari | Maret |
|---|---|---|
| AKUN:ARM_PIUTANG_KLAIM (kini 4.800.000 dan 0) | -342.857 | 0 |
| L1.15.MK_ASET dan TOTAL_ASET | -342.857 | 0 |
| L1.15.TOTAL_LIAB | -342.857 | -2.674 |
| L1.15.AK_OPERASI (AK_PENDANAAN kebalikannya) | 342.858 | -339.428 |
| Saldo pinjaman bank (turun; AKUN:UTANG_BANK) | -342.857 | -3.428 |
| L1.15.KEUANGAN dan AKUN:BUNGA_BANK | 0 | -3.429 |
| L1.15.LSP | 0 | 3.428 |
| L1.13.PPH | 0 | 755 |
| L1.13.PPH_YTD, L1.13.UTANG_PPH, L1.15.MK_LIAB, AKUN:PAJAK_KINI; AKUN:UTANG_PPH kebalikannya | 0 | 754 |
| L1.15.LABA_BERSIH dan LABA_KOMPREHENSIF | 0 | 2.675 |
| L1.15.EKUITAS, L1.13.SALDO_LABA; AKUN:SALDO_LABA kebalikannya | 0 | 2.674 |

   Beda satu rupiah berasal dari pembulatan. Kas akhir dan seluruh `kunci_rinci.csv` tidak berubah.
3. **Kontrol.** 77 pemeriksaan bernilai nol pada presisi penuh. Tiap bulan jumlah akun neraca nol dan jumlah akun laba rugi tanpa `IDLE` sama dengan minus laba bersih kumulatif.
4. **Tidak teruji.** Sisa klaim bulan lalu (nol di ketiga bulan), saldo pembuka klaim (nol), dan klaim saat terima dengan biaya proses terisi.
5. **Tafsiran.** Hari klaim untuk sisa klaim bulan lalu adalah isian bulan berjalan; isiannya sama di semua bulan. Angka penanda di K-127 dan K-84 terlihat sebelum menghitung, jadi kecocokannya bukan bukti independen.
6. **Independensi.** Tidak ada isi berkas terlarang yang dibuka. Satu perintah `ls` menampilkan nama berkas di folder `/home/claude/kerja/`, dan satu lagi nama berkas di akar folder paket ini.
