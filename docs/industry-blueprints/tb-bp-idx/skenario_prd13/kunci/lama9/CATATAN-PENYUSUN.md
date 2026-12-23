# CATATAN PENYUSUN KUNCI PRD-13

Kunci dihitung dari `KEBIJAKAN.md` PRD-13 dan `masukan/` apa adanya (masukan tidak dibuat ulang atau diubah). Skrip: `/home/claude/skenario_prd13/kunci/hitung.py` (pecahan penuh), `tulis.py` (kunci.csv, kunci_rinci.csv, pemeriksaan berkas), `kunci_md.py` (KUNCI.md). Lapis umum diadaptasi dari `skenario_ops31/hitung.py` lalu dibaca ulang per butir; bagian B–E ditulis baru.

## Tafsiran atas kalimat yang ambigu atau kurang

1. **Akun TB yang ditulis (O.2).** Ditulis: semua akun neraca yang punya saldo atau baris saldo (termasuk yang nol: ADP, ROU, LIAB_SEWA, UTANG_BONUS, PIUTANG_PRINSIPAL, UTANG_PEMBIAYAAN), semua akun laba rugi yang diisi, dan akun nol yang disebut eksplisit di O.2 (PROMO_RAFAKSI, JUAL_KHUSUS, BEBAN_GARANSI, BEBAN_KLAIM_TOLAK, PENGURANG_PRINSIPAL, BEBAN_BUNGA_STOK, VARIANS_GUDANG, PDPT_JASA, HPP_JASA, KIRIM, KOMISI, LISTING, JASA_MANAJEMEN, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR). **Tidak ditulis:** `SALDO_LABA` (O.2 tidak jelas apakah saldo TB = saldo laba awal − dividen atau saldo neraca termasuk laba berjalan; yang kedua menghitung ganda dengan akun laba rugi), sembilan akun GA yang tidak diisi (nol), PIUTANG_TALANGAN, UTANG_PPH_FINAL, DERIVATIF, KAS_DIBATASI_LAIN (nol, tanpa saldo awal), dan ELIMINASI, MAP (memo). Pos terpengaruh: baris `AKUN:` saja.
2. **AKUN:IDLE.** Ditulis sebagai beban kapasitas menganggur kumulatif (O.2), padahal TB dicatat menurut sifat. Uji silang neraca saldo nol mengecualikan IDLE (reklasifikasi dari GAJI_*, PENY, GDG_*), sama seperti kunci OPS-31.
3. **UTANG_PPN dan UTANG_PPH.** UTANG_PPN = −(saldo PPN bertanda + PPN_MASUK kumulatif); UTANG_PPH = −(utang PPh bertanda + PPH25 kumulatif), persis O.2.
4. **Klaim saat terima tanpa piutang prinsipal (K-28c).** Hari tagih kosong, jadi klaim dianggap diterima tunai bulan itu. Utang usaha (K-91) tetap memakai pembelian bruto (nilai beli + biaya proses) sebelum klaim. Arus kas operasi menangkap penerimaan klaim lewat penurunan persediaan; kas metode langsung (pemeriksaan) memperlakukan klaim sebagai kas masuk.
5. **Sewa (K-64).** Nilai kini anuitas di muka dengan pembayaran bulan mulai (12 juta), 24 bulan, 1% per bulan; bunga Februari nol (saldo lalu nol), bunga Maret = saldo akhir Februari × 1%. Pembayaran Februari dan Maret diambil dari isian.
6. **Biaya dibayar di muka (K-65).** Saldo pembuka 6 juta ÷ masa manfaat 12 (sisa masa kosong) = 0,5 juta per bulan, ditambah 12 juta ÷ 12 dari pembayaran Januari.
7. **Porsi gagal uji (K-28a).** Memakai DAYA_KECAMBAH_PCT sebagai "daya kecambah uji ulang". Produk kemasan eceran (88% > minimum 85%) memberi porsi gagal negatif yang dibatasi nol; porsi berisiko = 4% lewat umur saja.
8. **Faktor setara kering (K-26b).** Bagian harian = (1 − porsi kontrak) × harga harian ÷ faktor kering, persis contoh komoditas (4.600 ÷ (0,75 ÷ 0,85) = 5.213,33). Produk kemasan: faktor 1.
9. **Jam alat retur.** JAM_MESIN_UNIT aktivitas `retur` kosong → jam alat retur nol; utilisasi retur dari rasio kg dan jam orang.
10. **Utang THR pembuka.** Saldo awal THR per kelompok dipakai apa adanya (tidak sama dengan jumlah orang × dasar × 9/12); seluruh saldo + akrual dibayar Maret, jadi saldo akhir Maret nol.
11. **Bulan terakhir (K-03).** Target stok Maret memakai penjualan Maret. Kebutuhan unit layak positif di semua produk dan bulan, sehingga stok akhir = target.
12. **Neraca pembuka (K-02).** Saldo PPN pembuka +20 juta (kurang bayar) disetor Januari; utang PPh pembuka nol; pajak tangguhan pembuka +10 juta di aset. Aset 5.939.700.000 = liabilitas 1.932.750.000 + ekuitas 4.006.950.000.

## Syarat bagian P
Masukan tidak disusun penyusun kunci (TAMBAHAN-KUNCI-G butir 1); tidak ada syarat P yang dinilai di sini. Pengamatan dari hitungan: faktor serap 1 di Januari dan Februari, 0,8829 di Maret (sesuai K-31); saldo PPN Februari negatif −2.137.194 (sesuai K-82); rekening koran pembuka dilunasi Januari (sesuai K-71); semua pembagi yang wajib tidak nol memang tidak nol.

## Pos yang dilewati / belum selesai
Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati. Hanya akun TB yang disebut di butir 1 yang tidak ditulis.
