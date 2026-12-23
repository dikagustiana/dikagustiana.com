# CATATAN PENYUSUN: kunci OPS-51 (REKAAN)

Skrip: `/home/claude/skenario_ops51/kunci/` (`hitung.py`, `tulis.py`, `kunci_md.py`). `masukan/` dibaca apa adanya dan tidak diubah.

## A. Independensi

1. Yang dibaca: `KONTRAK.md`; `KEBIJAKAN.md`, `POS-*.csv`, `AKUN-TB.csv`, dan `masukan/` OPS-51; cuplikan `DAFTAR-INPUT.csv`; serta contoh OPS-40 yang diizinkan (`hitung.py`, sebagian `tulis.py`, `KUNCI.md`, kunci, catatan).
2. Tidak ada berkas terlarang yang dibuka. Satu `ls` pada `skenario_ops51/` memperlihatkan nama dan ukuran `tulis_masukan.py`; isinya tidak dibaca. Dari `TAMBAHAN-KUNCI-G.md` terbaca judul-judul bagiannya dan isi bagian penyusun kunci saja.
3. KEBIJAKAN merujuk BP-SKEMA §1–§3 sebagai bacaan pendamping. Berkas itu berada di folder terlarang, jadi tidak dibaca.
4. Lapis umum memakai pola hitung tangan OPS-40, dengan perubahan menurut butir bertanda †. Kesalahan pola yang sama di kedua paket tidak akan terlihat dari kunci ini.

## B. Tafsiran

1. **F_GURU (O.1).** Sejak revisi 11: upah langsung kursi kelas saja; honor jam lebih tidak ditambahkan lagi (lihat E).
2. **Masa uang pangkal (K-18).** Tiap penerimaan dibagi masa pada bulan penerimaannya; masa sama (36) di semua bulan, jadi beda tafsiran tidak tampak. Pengaruh: `DIAKUI_MUKA`, `SALDO_MUKA`, piutang.
3. **Pendapatan uang pangkal (K-10, K-18).** Pendapatan memuat uang pangkal per bulan untuk semua siswa, sedangkan piutang hanya dikurangi bagian yang diperhitungkan, dan saldo pembuka 3,75 miliar tidak pernah turun. Diikuti apa adanya. Pengaruh: pendapatan, piutang, kas, liabilitas modal kerja.
4. **Bagian mengikuti kegiatan (K-29a).** Tidak dikenai faktor serap maupun pemisahan variabel dan tetap, tetapi masuk overhead tunai, akrual, dan utang lain-lain. Pengaruh: `IDLE`, `OVH_T`, `AKRUAL`, `UTANG_LAIN`.
5. **Beban kapasitas menganggur (K-31).** Dasarnya bagian tetap sepuluh pool, termasuk 90% SDM tidak langsung dan seluruh penyusutan. Hanya timbul di Maret.
6. **Akun PPh (O.2).** `UTANG_PPH` = −(utang PPh bertanda + PPh 25 kumulatif), dan `PPH25` disajikan bruto di debit. PPh 29 langsung mengurangi utang.
7. **Akun SALDO_LABA.** Ditulis sebagai saldo laba neraca, yaitu sudah memuat laba berjalan dan dikurangi dividen ("akun neraca lain"). Karena itu akun neraca saja berjumlah nol, sedangkan akun laba rugi TB terbuka di samping itu. Bila TB pembanding belum menutup laba ke saldo laba, hanya baris ini yang berbeda. Kunci OPS-40 tidak menulis akun ini, jadi polanya belum teruji di sana.
8. **Akun bernilai nol.** Akun yang disebut nol di O.2, dan akun neraca tanpa saldo (`PIUTANG_TALANGAN`, `UM_BELI`, `DERIVATIF`, `KAS_DIBATASI_LAIN`, `UTANG_PPH_FINAL`), ditulis nol.
9. **LAIN_LAIN.** Hanya input lain-lain (2 juta, Februari). Laba pelepasan dan beban provisi berada di akunnya sendiri.
10. **Tanda akun.** Debit positif, kredit negatif. Akun laba rugi kumulatif sejak Januari.
11. **Sewa (K-64).** Nilai kini memakai 24 pembayaran 14 juta, walaupun pembayaran hanya diisi untuk Februari dan Maret.

## C. Yang dilewati

- Semua pos `POS-LAPORAN.csv` dan `POS-RINCI.csv` terisi.
- Tiga akun tidak ditulis: `ELIMINASI` dan `MAP` (akun memo tanpa isi menurut kebijakan), serta `KAPITALISASI_BUNGA` (baru di revisi 11, nol di ketiga bulan).

## D. Yang tidak teruji oleh masukan ini

PPN (seluruhnya nol), skenario, valuta asing, penarikan atau pelunasan rekening koran, minimum ditagih, unit tidak dapat dijual, klaim, uang jaminan, porsi lulus, pembayaran bonus, pajak lebih bayar, pajak tangguhan negatif, pembelian bahan yang terpotong menjadi nol, dan cicilan uang pangkal yang habis masa. Hari tutup asrama di Maret diisi, tetapi menurut K-20 tidak berpengaruh.

Syarat skenario di kartu tidak berlaku karena masukan sudah ditetapkan.

## E. Revisi 11 (jenis `tb`)

1. **Yang diubah di hitungan.** O.2 (dengan K-24 dan K-27): `AKUN:HPP` = pemakaian bahan katering + buku dan seragam × harga rata-rata, kumulatif. O.1: `L3.OPS51.F_GURU` = upah langsung kursi kelas (K-33) saja. K-17 tidak menghasilkan angka.

| Baris | Januari | Februari | Maret |
|---|---|---|---|
| `AKUN:HPP` (baris baru) | 181.080.000 | 331.923.197 | 483.716.546 |
| `F_GURU` lama | 419.000.955,923567 | 442.423.423,154221 | 469.219.236,693891 |
| `F_GURU` baru | 404.600.955,923567 | 425.044.399,154221 | 448.907.140,693891 |
| `F_GURU` selisih | −14.400.000 | −17.379.024 | −20.312.096 |

   Selisih itu = kursi terisi × honor jam lebih per kursi, yaitu tambahan yang dibuang. Nilai baru sama dengan `L2.E5.UPAH_T`, `t=kursi kelas`.
2. Kontrol sesudah perubahan, tepat nol dalam pecahan penuh di ketiga bulan: (a) jumlah akun neraca; (b) jumlah akun laba rugi + laba bersih kumulatif − `IDLE`; (c) `HPP` − (saldo pembuka `PERS_BAHAN` + pembelian sejak Januari − saldo `PERS_BAHAN` akhir). Ketiganya kini menjadi syarat di `tulis.py`. Kontrol (b) sebelumnya tidak ada di skrip.
3. **Bukti pos lain tidak berubah.** Dibandingkan baris demi baris: ke-483 baris `kunci.csv` lama sama semua, ditambah tiga baris `AKUN:HPP`; di `kunci_rinci.csv` 264 dari 267 baris sama, yang berbeda hanya tiga baris `F_GURU`. Salinan kunci dan skrip sebelum revisi: `/home/claude/skenario_ops51/kunci/lama10/`. Sebelum diubah, skrip lama dijalankan dan menghasilkan kunci lama persis. Pembanding: `/home/claude/skenario_ops49/kunci/banding_lama10.py`.
4. Biaya guru per kursi (O.3) ikut berubah menurut kebijakan, tetapi memo itu tidak dinilai dan tidak ditulis. Tidak ada tafsiran baru yang berisiko.
