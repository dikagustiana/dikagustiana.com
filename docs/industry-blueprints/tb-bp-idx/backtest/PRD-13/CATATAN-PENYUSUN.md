# CATATAN PENYUSUN KUNCI PRD-13

Kunci dihitung dari `KEBIJAKAN.md` PRD-13 dan `masukan/` apa adanya (masukan tidak dibuat ulang atau diubah). Skrip: `/home/claude/skenario_prd13/kunci/hitung.py` (pecahan penuh), `tulis.py` (kunci.csv, kunci_rinci.csv, pemeriksaan berkas), `kunci_md.py` (KUNCI.md). Lapis umum diadaptasi dari `skenario_ops31/hitung.py` lalu dibaca ulang per butir; bagian B–E ditulis baru.

## Tafsiran atas kalimat yang ambigu atau kurang

1. **Akun TB yang ditulis (O.2).** Ditulis: semua akun neraca yang punya saldo atau baris saldo (termasuk yang nol: ADP, ROU, LIAB_SEWA, UTANG_BONUS, PIUTANG_PRINSIPAL, UTANG_PEMBIAYAAN), semua akun laba rugi yang diisi, dan akun nol yang disebut eksplisit di O.2 (PROMO_RAFAKSI, JUAL_KHUSUS, BEBAN_GARANSI, BEBAN_KLAIM_TOLAK, PENGURANG_PRINSIPAL, BEBAN_BUNGA_STOK, VARIANS_GUDANG, PDPT_JASA, HPP_JASA, KIRIM, KOMISI, LISTING, JASA_MANAJEMEN, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR). **Tidak ditulis:** `SALDO_LABA` (sampai revisi 10; sejak revisi 11 DITULIS, lihat bagian Revisi 11; alasan dulu: O.2 tidak jelas apakah saldo TB = saldo laba awal − dividen atau saldo neraca termasuk laba berjalan; yang kedua menghitung ganda dengan akun laba rugi), sembilan akun GA yang tidak diisi (nol), PIUTANG_TALANGAN, UTANG_PPH_FINAL, DERIVATIF, KAS_DIBATASI_LAIN (nol, tanpa saldo awal), dan ELIMINASI, MAP (memo). Pos terpengaruh: baris `AKUN:` saja.
2. **AKUN:IDLE.** Ditulis sebagai beban kapasitas menganggur kumulatif (O.2), padahal TB dicatat menurut sifat. Uji silang neraca saldo nol mengecualikan IDLE (reklasifikasi dari GAJI_*, PENY, GDG_*), sama seperti kunci OPS-31.
3. **UTANG_PPN dan UTANG_PPH.** UTANG_PPN = −(saldo PPN bertanda + PPN_MASUK kumulatif); UTANG_PPH = −(utang PPh bertanda + PPH25 kumulatif), persis O.2.
4. **Klaim saat terima tanpa piutang prinsipal (K-28c).** Hari tagih kosong, jadi klaim dianggap diterima tunai bulan itu. Utang usaha (K-91) tetap memakai pembelian bruto (nilai beli + biaya proses) sebelum klaim. Arus kas operasi menangkap penerimaan klaim lewat penurunan persediaan; kas metode langsung (pemeriksaan) memperlakukan klaim sebagai kas masuk.
5. **Sewa (K-64).** Nilai kini anuitas di muka dengan pembayaran bulan mulai (12 juta), 24 bulan, 1% per bulan; bunga Februari nol (saldo lalu nol), bunga Maret = saldo akhir Februari × 1%. Pembayaran Februari dan Maret diambil dari isian.
6. **Biaya dibayar di muka (K-65).** Saldo pembuka 6 juta ÷ masa manfaat 12 (sisa masa kosong) = 0,5 juta per bulan, ditambah 12 juta ÷ 12 dari pembayaran Januari.
7. **Porsi gagal uji (K-28a).** Memakai DAYA_KECAMBAH_PCT sebagai "daya kecambah uji ulang". Produk kemasan eceran (88% > minimum 85%) memberi porsi gagal negatif yang dibatasi nol; porsi berisiko = 4% lewat umur saja.
8. **Faktor setara kering (K-26b).** Sejak revisi 10 faktor ini hanya tampilan dan cek; harga harian dipakai apa adanya (komoditas Januari 4.600). Produk kemasan: faktor 1.
9. **Jam alat retur.** JAM_MESIN_UNIT aktivitas `retur` kosong → jam alat retur nol; utilisasi retur dari rasio kg dan jam orang.
10. **Utang THR pembuka.** Saldo awal THR per kelompok dipakai apa adanya (tidak sama dengan jumlah orang × dasar × 9/12); seluruh saldo + akrual dibayar Maret, jadi saldo akhir Maret nol.
11. **Bulan terakhir (K-03).** Target stok Maret memakai penjualan Maret. Kebutuhan unit layak positif di semua produk dan bulan, sehingga stok akhir = target.
12. **Neraca pembuka (K-02).** Saldo PPN pembuka +20 juta (kurang bayar) disetor Januari; utang PPh pembuka nol; pajak tangguhan pembuka +10 juta di aset. Aset 5.939.700.000 = liabilitas 1.932.750.000 + ekuitas 4.006.950.000.

## Syarat bagian P
Masukan tidak disusun penyusun kunci (TAMBAHAN-KUNCI-G butir 1); tidak ada syarat P yang dinilai di sini. Pengamatan dari hitungan: faktor serap 1 di Januari dan Februari, 0,8829 di Maret (sesuai K-31); saldo PPN Februari +1.826.479 (revisi 10; dulu negatif −2.137.194, kalimat K-82 tentang itu sudah dicabut); rekening koran pembuka dilunasi Januari (sesuai K-71); semua pembagi yang wajib tidak nol memang tidak nol.

## Pos yang dilewati / belum selesai
Tidak ada pos POS-LAPORAN atau POS-RINCI yang dilewati. Hanya akun TB yang disebut di butir 1 yang tidak ditulis.

## Revisi 10
**K-nn yang diubah di hitungan:** hanya K-26b. Harga beli per kg basah = porsi kontrak × harga kontrak + (1 − porsi kontrak) × harga harian, tanpa faktor setara kering. Seluruh rantai (K-26, K-27, K-28, K-28a, K-37, K-81 sampai K-84, K-87, K-91, K-94 sampai K-96, K-102, K-103) dihitung ulang dari masukan, bukan ditambal. Faktor setara kering, harga per kg setara kering, dan cek kadar air jual dihitung terpisah untuk tampilan di KUNCI.md; ceknya nol di keempat produk, sesuai kebijakan. K-82: rumus sama. Masukan tidak berubah.

**Kunci rinci:** `L3.PRD13.HARGA_BELI_KERING` diganti `L3.PRD13.HARGA_BELI_BASAH`; jumlah tetap 576 baris, 40 pos. Daftar akun TB dan jumlah baris `kunci.csv` (417) tetap; akun yang dulu tidak ditulis tetap tidak ditulis.

**Pos `kunci.csv` yang berubah (baru dikurangi lama, Rp):** 103 dari 417 baris, 35 pos. Baris `AKUN:` laba rugi, PPN_MASUK, dan UTANG_* bertanda debit positif; akun laba rugi kumulatif. Selisih Rp 1 antarbaris hanya dari pembulatan tulis.

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| L1.13.PPH_YTD | +22.760.465 | +48.050.030 | +73.085.384 |
| L1.13.PPH | +22.760.465 | +25.289.565 | +25.035.353 |
| L1.13.UTANG_PPH | +22.760.465 | +48.050.030 | +73.085.384 |
| L1.13.PPN_MASUKAN | -4.867.748 | -3.963.673 | -3.593.833 |
| L1.13.SALDO_PPN | +4.867.748 | +3.963.673 | +5.731.028 |
| L1.13.SALDO_LABA | +80.696.192 | +170.359.198 | +259.120.905 |
| L1.15.HPP | -103.456.657 | -114.952.571 | -113.797.061 |
| L1.15.LABA_KOTOR | +103.456.658 | +114.952.571 | +113.797.060 |
| L1.15.EBIT | +103.456.657 | +114.952.570 | +113.797.061 |
| L1.15.EBITDA | +103.456.657 | +114.952.571 | +113.797.060 |
| L1.15.LSP | +103.456.657 | +114.952.570 | +113.797.060 |
| L1.15.LABA_BERSIH | +80.696.192 | +89.663.005 | +88.761.707 |
| L1.15.LABA_KOMPREHENSIF | +80.696.192 | +89.663.005 | +88.761.707 |
| L1.15.KAS | +82.153.270 | +206.947.059 | +327.768.607 |
| L1.15.MK_ASET | -42.643.498 | -46.611.646 | -40.636.775 |
| L1.15.MK_LIAB | -41.186.420 | -10.023.785 | +28.010.926 |
| L1.15.TOTAL_ASET | +39.509.773 | +160.335.413 | +287.131.831 |
| L1.15.TOTAL_LIAB | -41.186.420 | -10.023.785 | +28.010.927 |
| L1.15.EKUITAS | +80.696.192 | +170.359.198 | +259.120.905 |
| L1.15.AK_OPERASI | +82.153.270 | +124.793.788 | +120.821.547 |
| L1.15.ARUS_KAS_BERSIH | +82.153.270 | +124.793.788 | +120.821.548 |
| AKUN:KAS | +82.153.270 | +206.947.059 | +327.768.607 |
| AKUN:PERS_DAGANG | -43.290.477 | -47.103.923 | -41.074.238 |
| AKUN:PENYISIHAN_PERS | +646.979 | +492.278 | +437.463 |
| AKUN:UTANG_USAHA | +68.814.633 | +62.037.489 | +50.805.485 |
| AKUN:PPN_MASUK | -4.867.748 | -8.831.421 | -12.425.254 |
| AKUN:UTANG_PPH | -22.760.465 | -48.050.030 | -73.085.384 |
| AKUN:HPP | -102.207.913 | -216.696.430 | -329.996.046 |
| AKUN:AFKIR | -147.553 | -298.029 | -438.804 |
| AKUN:RUSAK_RETUR | -295.755 | -586.448 | -803.942 |
| AKUN:SUSUT_SELISIH | -158.458 | -336.043 | -530.033 |
| AKUN:BEBAN_NRV | -646.979 | -492.278 | -437.463 |
| AKUN:PAJAK_KINI | +22.760.465 | +48.050.030 | +73.085.384 |
| L1.13.SETOR_PPN | +0 | +4.867.748 | +1.826.479 |
| AKUN:UTANG_PPN | +0 | +4.867.747 | +6.694.226 |

**Pos `kunci_rinci.csv` yang berubah (baru dikurangi lama; HARGA_BELI_BASAH dibandingkan dengan HARGA_BELI_KERING):** produk kemasan eceran tidak berubah (faktor 1), padi Maret hanya berubah lewat saldo awal bulan (porsi kontrak 1).

| Pos | Indeks | Januari | Februari | Maret |
|---|---|---|---|---|
| L2.E1.HARGA_BELI | p=benih padi dan jagung | -278,24 | -6,92 | +0,00 |
| L2.E1.BELI_RP | p=benih padi dan jagung | -26.212.417,85 | -557.811,36 | +0,00 |
| L2.E1.KLAIM_TERIMA_RP | p=benih padi dan jagung | -209.699,34 | -4.462,49 | +0,00 |
| L2.E1.HPP_UNIT | p=benih padi dan jagung | -191,60 | -100,39 | -58,87 |
| L2.E1.HPP_BARANG | p=benih padi dan jagung | -13.660.126,63 | -8.015.862,37 | -2.518.456,51 |
| L2.E1.SALDO_DAGANG | p=benih padi dan jagung | -12.136.813,41 | -4.557.058,39 | -1.997.768,45 |
| L2.E1.PENYISIHAN_SALDO | p=benih padi dan jagung | -253.445,22 | -95.162,10 | -41.718,11 |
| L2.E1.HARGA_BELI | p=benih kedelai dan hortikultura | -691,13 | -517,49 | -579,46 |
| L2.E1.BELI_RP | p=benih kedelai dan hortikultura | -15.295.744,04 | -9.412.267,96 | -7.204.346,28 |
| L2.E1.KLAIM_TERIMA_RP | p=benih kedelai dan hortikultura | -137.661,70 | -84.710,41 | -64.839,12 |
| L2.E1.HPP_UNIT | p=benih kedelai dan hortikultura | -369,84 | -480,60 | -572,12 |
| L2.E1.HPP_BARANG | p=benih kedelai dan hortikultura | -6.263.330,74 | -9.043.351,17 | -6.997.538,82 |
| L2.E1.SALDO_DAGANG | p=benih kedelai dan hortikultura | -8.745.187,92 | -8.824.796,12 | -8.794.330,63 |
| L2.E1.PENYISIHAN_SALDO | p=benih kedelai dan hortikultura | -393.533,46 | -397.115,83 | -395.744,88 |
| L2.E1.HARGA_BELI | p=komoditas kering asalan | -613,33 | -640,00 | -600,00 |
| L2.E1.BELI_RP | p=komoditas kering asalan | -105.999.348,32 | -110.141.224,00 | -101.699.679,32 |
| L2.E1.KLAIM_TERIMA_RP | p=komoditas kering asalan | -1.059.993,48 | -1.101.412,24 | -1.016.996,79 |
| L2.E1.HPP_UNIT | p=komoditas kering asalan | -556,89 | -706,49 | -702,39 |
| L2.E1.HPP_BARANG | p=komoditas kering asalan | -82.284.456,04 | -97.429.302,80 | -103.783.620,73 |
| L2.E1.SALDO_DAGANG | p=komoditas kering asalan | -22.408.475,63 | -33.722.069,22 | -30.282.139,29 |
| L3.PRD13.HARGA_BELI_BASAH | p=benih padi dan jagung | -278,24 | -6,92 | +0,00 |
| L3.PRD13.HARGA_BELI_BASAH | p=benih kedelai dan hortikultura | -691,13 | -517,49 | -579,46 |
| L3.PRD13.HARGA_BELI_BASAH | p=komoditas kering asalan | -613,33 | -640,00 | -600,00 |

**Tafsiran baru yang berisiko:** tidak ada; butir 5 K-26b tidak ambigu. Saldo pembuka persediaan dipakai apa adanya (masukan tidak berubah), jadi biaya rata-rata Januari sampai Maret masih membawa nilai pembuka itu.

**Pemeriksaan:** 80 identitas bernilai nol pada pecahan penuh; neraca saldo dari baris `AKUN:` berjumlah nol tiap bulan. Kunci lama disimpan di `/home/claude/skenario_prd13/kunci/lama9/`; perbandingan lama dan baru di `banding9.py`.

## Revisi 11
**K-nn yang diubah di hitungan:** hanya K-27. Klaim saat terima = kg diklaim × (harga perolehan − biaya proses per kg). Biaya proses dikapitalisasi tetap atas seluruh kg dibeli. Rantai K-28, K-28a, K-37, K-83, K-84, K-94 sampai K-96, K-102, K-103 dihitung ulang dari masukan. Masukan tidak berubah.

**Akun TB:** baris `AKUN:SALDO_LABA` ditambahkan (tiga baris, kredit, = saldo laba neraca termasuk laba berjalan) karena O.2 kini menyatakannya tegas: -2.789.866.174; -3.115.990.570; -3.107.332.836. `kunci.csv` 417 menjadi 420 baris. Akun lain yang dulu tidak ditulis tetap tidak ditulis (nol atau memo).

**Kontrol O.2 (pecahan penuh):** jumlah akun neraca 0 tiap bulan. Jumlah akun laba rugi -282.916.174; -609.040.570; -736.004.919 = minus laba bersih kumulatif (282.916.174; 609.040.570; 750.382.836) + IDLE (0; 0; 14.377.917).

**Pos `kunci.csv` yang berubah (baru dikurangi lama, Rp; 87 baris, 29 pos).** Penurunan kas Januari 1.037.834 sama dengan penurunan klaim yang diterima tunai. Selisih Rp 1 antarbaris hanya dari pembulatan tulis.

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| L1.13.PPH_YTD | -136.524 | -328.012 | -480.035 |
| L1.13.PPH | -136.524 | -191.488 | -152.022 |
| L1.13.UTANG_PPH | -136.524 | -328.012 | -480.035 |
| L1.13.SALDO_LABA | -484.038 | -1.162.952 | -1.701.942 |
| L1.15.HPP | +620.561 | +870.403 | +691.013 |
| L1.15.LABA_KOTOR | -620.562 | -870.403 | -691.012 |
| L1.15.EBIT | -620.562 | -870.403 | -691.013 |
| L1.15.EBITDA | -620.562 | -870.403 | -691.012 |
| L1.15.LSP | -620.562 | -870.403 | -691.012 |
| L1.15.LABA_BERSIH | -484.038 | -678.914 | -538.990 |
| L1.15.LABA_KOMPREHENSIF | -484.038 | -678.914 | -538.990 |
| L1.15.KAS | -1.037.834 | -1.962.684 | -2.608.760 |
| L1.15.MK_ASET | +417.273 | +471.720 | +426.783 |
| L1.15.MK_LIAB | -136.523 | -328.012 | -480.034 |
| L1.15.TOTAL_ASET | -620.562 | -1.490.965 | -2.181.977 |
| L1.15.TOTAL_LIAB | -136.523 | -328.012 | -480.035 |
| L1.15.EKUITAS | -484.038 | -1.162.952 | -1.701.942 |
| L1.15.AK_OPERASI | -1.037.834 | -924.850 | -646.075 |
| L1.15.ARUS_KAS_BERSIH | -1.037.834 | -924.850 | -646.076 |
| AKUN:KAS | -1.037.834 | -1.962.684 | -2.608.760 |
| AKUN:PERS_DAGANG | +427.586 | +483.073 | +437.319 |
| AKUN:PENYISIHAN_PERS | -10.314 | -11.353 | -10.537 |
| AKUN:UTANG_PPH | +136.524 | +328.012 | +480.035 |
| AKUN:HPP | +603.377 | +1.462.292 | +2.146.132 |
| AKUN:AFKIR | +1.803 | +4.414 | +6.719 |
| AKUN:RUSAK_RETUR | +4.006 | +10.387 | +14.681 |
| AKUN:SUSUT_SELISIH | +1.062 | +2.518 | +3.908 |
| AKUN:BEBAN_NRV | +10.314 | +11.353 | +10.537 |
| AKUN:PAJAK_KINI | -136.524 | -328.012 | -480.035 |

**Pos `kunci_rinci.csv` yang berubah (42 baris, 5 pos).** Produk kemasan eceran tidak berubah.

| Pos | Indeks | Januari | Februari | Maret |
|---|---|---|---|---|
| L2.E1.KLAIM_TERIMA_RP | p=benih padi dan jagung | -527.565,49 | -451.384,06 | -229.081,17 |
| L2.E1.HPP_UNIT | p=benih padi dan jagung | +3,89 | +5,52 | +6,20 |
| L2.E1.HPP_BARANG | p=benih padi dan jagung | +277.148,38 | +440.662,23 | +265.050,68 |
| L2.E1.SALDO_DAGANG | p=benih padi dan jagung | +246.242,09 | +250.518,71 | +210.251,75 |
| L2.E1.PENYISIHAN_SALDO | p=benih padi dan jagung | +5.142,11 | +5.231,42 | +4.390,55 |
| L2.E1.KLAIM_TERIMA_RP | p=benih kedelai dan hortikultura | -199.184,04 | -163.693,50 | -111.895,33 |
| L2.E1.HPP_UNIT | p=benih kedelai dan hortikultura | +4,86 | +7,41 | +8,89 |
| L2.E1.HPP_BARANG | p=benih kedelai dan hortikultura | +82.302,99 | +139.412,18 | +108.677,32 |
| L2.E1.SALDO_DAGANG | p=benih kedelai dan hortikultura | +114.915,71 | +136.042,94 | +136.582,92 |
| L2.E1.PENYISIHAN_SALDO | p=benih kedelai dan hortikultura | +5.171,21 | +6.121,93 | +6.146,23 |
| L2.E1.KLAIM_TERIMA_RP | p=komoditas kering asalan | -311.085,04 | -309.772,19 | -305.099,04 |
| L2.E1.HPP_UNIT | p=komoditas kering asalan | +1,65 | +2,02 | +2,10 |
| L2.E1.HPP_BARANG | p=komoditas kering asalan | +243.926,25 | +278.839,32 | +310.112,44 |
| L2.E1.SALDO_DAGANG | p=komoditas kering asalan | +66.428,29 | +96.511,40 | +90.485,07 |

**Tafsiran baru yang berisiko:** tidak ada. **Pemeriksaan:** 80 identitas nol pada pecahan penuh. Kunci lama di `/home/claude/skenario_prd13/kunci/lama10/`; perbandingan di `banding10.py`.
