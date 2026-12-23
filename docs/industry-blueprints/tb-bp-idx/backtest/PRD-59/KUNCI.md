# KUNCI PRD-59: hutan tanaman industri dengan pembibitan dan pabrik chip (REKAAN)

Dihitung tangan dari `KEBIJAKAN.md` PRD-59 dan `masukan/` yang sudah ada (tidak diubah). Tidak ada registry, paket, mesin, atau keluaran mesin yang dibaca. Semua angka rekaan. Hitungan memakai pecahan penuh; hanya `kunci.csv` dibulatkan ke rupiah. Angka di sini ditampilkan dengan ribuan titik dan desimal koma. Skrip: `/home/claude/skenario_prd59/kunci/hitung.py` (hitung), `tulis.py` (kunci.csv, kunci_rinci.csv), `kunci_md.py` (berkas ini). Tafsiran: `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Satu entitas hutan tanaman industri rekaan dengan dua engine. **Kebun (E4)** mengelola tiga kohort pohon: blok tanam muda (ditanami tiap bulan, dengan sulam 5% dan afkir bibit saat tanam 3%), blok tanam menengah (dijarangkan 1% di Februari; 60% kayu jarangan dijual), dan blok siap tebang (ditebang 4%, 3,2%, 5% dari sisa hidup). Biaya kohort dikapitalisasi penuh ke aset biologis; blok menengah dan siap tebang diukur pada nilai wajar. Kayu tebang (susut tebang 5%) masuk persediaan kayu dan dijual ke pabrik chip sendiri pada harga pokok per m3 dan ke pembeli log. **Pabrik (E3)** punya pembibitan (bibit hanya dijual ke kebun pada biaya per bibit bulan lalu) dan pengolahan log menjadi chip kayu, dengan produk ikutan kulit kayu; pabrik memikul pungutan hasil hutan atas m3 tebang dan mengelola jalan hutan. Biaya SDM langsung, tidak langsung, staf, dan penyusutan PABRIK dibagi 85% kebun dan 15% pabrik.

Horizon Januari–Maret 2027, semua BP. Februari musim hujan: volume chip turun, faktor serap pabrik di bawah 1. Maret volume chip naik, jam mesin pengolahan log melebihi jam shift dasar, satu shift tambahan dibuka. Alat berat kebun baru dibangun Januari–Februari, siap Februari. Lapangan penimbunan disewa mulai Februari. Truk pengangkut chip dijual Maret. THR dibayar Maret; dividen Maret. Skenario (L1.17) kosong.

## 2. Masukan dalam bahasa biasa

| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 25 | 1,005 | 1,05 |
| 2027-02 | 28 | 5 | 23 | 1,010025 | 1,05 |
| 2027-03 | 31 | 5 | 26 | 1,015075125 | 1,05 |

### Kebun (E4)
| Kohort | Hamparan | Pop. awal | Umur/volume awal | Riap m3/pohon/hari | Mati bulanan | Harga wajar; biaya jual; porsi NW | Biaya akumulasi awal | Penyesuaian NW awal |
|---|---|---|---|---|---|---|---|---|
| blok tanam muda | hamparan tanam dan pemeliharaan | 0 | 0 hari / 0 | 0,00001 | 1% / 0,8% / 1% | 300.000; 35%; 0 | 0 | 0 |
| blok tanam menengah | hamparan tanam dan pemeliharaan | 3.000.000 | 900 hari / 0,06 | 0,0001 | 0,2% / 0,2% / 0,2% | 400.000; 30%; 1 | 48.000.000.000 | 2.400.000.000 |
| blok tanam siap tebang | hamparan tebang | 1.417.500 | 2190 hari / 0,19 | 0,00007 | 0,2% / 0,2% / 0,2% | 420.000; 30%; 1 | 42.000.000.000 | 37.181.550.000 |

Blok muda: luas tanam 60 / 45 / 70 ha × 1.111 pohon/ha × 1,05 (sulam); umur saat tanam 120 hari, volume saat tanam 0,0003 m3; dosis tanam pupuk 0,15 dan herbisida 0,005 per pohon. Dosis per pohon per tahun: muda pupuk 0,25 herbisida 0,02; menengah 0,1 / 0,01; siap tebang herbisida 0,003. Selisih pemakaian pupuk 2%. Harga pupuk 6.500 / 6.500 / 6.800, herbisida 85.000; hari stok 20 / 30. Porsi bulan 0,5 untuk semua kohort. HK per ha per tahun 60 / 20 / 8, 7 jam per HK. Hamparan tanam: 10 × 350.000 pohon, 22 pekerja, tarif borongan 0,4 per pohon-hari; hamparan tebang: 4 × 380.000, 10 pekerja, tarif 14 per pohon-hari, hari kosong Feb 2. Persediaan kayu awal 2.000 m3 senilai 600.000.000; hari stok 5, susut 1% per bulan. Harga log luar 620.000 / 620.000 / 640.000, potongan 2%, retur 0,5%. Pool kebun: listrik dasar 10 jt + 0,05/pohon-hari; pemeliharaan jalan 80 jt; perlindungan hutan 120 jt + 0,3/pohon-hari; kamp 90 jt; plot ukur 25 jt; asuransi 30 jt (× indeks inflasi). Porsi variabel: SDM TL 0,2; pemeliharaan jalan 0,3; perlindungan 0,2. Utilisasi normal 0,85.

### Pabrik (E3)
Volume chip 4.200 / 2.600 / 4.600 ton, harga 1.550.000 / 1.550.000 / 1.600.000, potongan 1,5%, retur 0,3%. Rendemen bibit 0,85, chip 0,88; kulit 0,08 ton per ton masuk, harga 150.000, biaya jual 10%, hari stok 5. Jam mesin per satuan masuk: bibit 0,0004, chip 0,07; jam orang 0,005 dan 0,6. Pembibitan 1 lini × 1 shift × 7 jam, henti 5%; pengolahan log 1 lini × 2 shift × 7,5 jam, henti 10%, cadangan 1 shift @ 45 jt. Bahan: media 1 per bibit jadi @380 (selisih 2%, hari stok 30); kayu bulat 2 m3 per ton masuk @ harga pokok kebun (refaksi 2% dinetralkan, hari stok 3); jasa angkut 2 m3 @80.000 (hari stok 0); penolong 1 per ton chip jadi @12.000 (selisih 1%, hari stok 20). Energi 45 kWh/ton masuk @1.600 × indeks. Pool pabrik: listrik 60 jt + 50.000/jam mesin; air 8 jt + 5.000; pemeliharaan alat 70 jt + 60.000; bangunan 10 jt; izin+keamanan 120 jt; mutu 8 jt; asuransi 12 jt. Hari stok jadi bibit 30, chip 7; afkir bibit di pembibitan 3% stok awal; hari WIP 20 dan 1. Pungutan 12.000/m3 tebang, hari bayar 30. Jalan: belanja 300 / 150 / 400 jt, sisa umur 90 / 89 / 88 bulan (termasuk bulan berjalan), saldo awal 9 M.

## 3. Langkah hitung per bulan

### Januari 2027 (31 hari, hari kerja 25)

**Kebun: populasi (K-118a..K-121)**

| Kohort | Masuk (luas×pohon/ha×(1+sulam)) | Tersedia | Mati | Jarang | Tebang | Pop. akhir | Pohon-hari | Vol/pohon | Vol tegakan | M3 tebang |
|---|---|---|---|---|---|---|---|---|---|---|
| blok tanam muda | 60×1111×1,05 = 69.993,00 | 67.893,21 | 2.099,79 + 67.893,21×0,01 = 2.778,72 | 0,00 | 67.214,28×0 = 0,00 | 67.214,28 | (0,00 + (67.214,28)×0,5)×31 = 1.041.821,31 | 0,000455 | 30,58 | 0,0000 |
| blok tanam menengah | 0×1111×1 = 0,00 | 3.000.000,00 | 0,00 + 3.000.000,00×0,002 = 6.000,00 | 0,00 | 2.994.000,00×0 = 0,00 | 2.994.000,00 | (3.000.000,00 + (-6.000,00)×0,5)×31 = 92.907.000,00 | 0,0631 | 188.921,40 | 0,0000 |
| blok tanam siap tebang | 0×1111×1 = 0,00 | 1.417.500,00 | 0,00 + 1.417.500,00×0,002 = 2.835,00 | 0,00 | 1.414.665,00×0,04 = 56.586,60 | 1.358.078,40 | (1.417.500,00 + (-59.421,60)×0,5)×31 = 43.021.465,20 | 0,19217 | 260.981,93 | 10.874,2469 |

Utilisasi hamparan = Σ pohon-hari 136.970.287 ÷ Σ kapasitas 155.620.000 = 0,880159; faktor serap kebun 1. hamparan tanam dan pemeliharaan: jam dibutuhkan 32.530,38, tersedia 38.500, kurang 0,00; hamparan tebang: jam dibutuhkan 5.829,30, tersedia 7.000, kurang 0,00.

Upah harian dan borongan kebun = (0,00×21.000 + 93.948.821,31×0,4 + 43.021.465,20×14) × 1,05 = **671.874.043,39**

**Pabrik: kuantitas (K-10, K-20..K-23b)**

| Produk | Jual | Target stok (jual bln berikut×hari÷D) | Afkir | Stok awal | Produksi | Stok akhir | Satuan masuk | Jam mesin | Jam orang |
|---|---|---|---|---|---|---|---|---|---|
| bibit siap tanam | 69.993,00 | 52.494,75×30÷31 = 50.801,37 | 2.250,00 | 75.000,00 | 48.044,37 | 50.801,37 | 56.522,79 | 22,61 | 282,61 |
| chip kayu | 4.200,00 | 2.600,00×7÷31 = 587,10 | 0,00 | 900,00 | 3.887,10 | 587,10 | 4.417,16 | 309,20 | 2.650,29 |

pembibitan: jam tersedia 166,25, jam mesin 22,61, utilisasi 0,135995, shift dibuka 0, biaya shift 0,00; pengolahan log menjadi chip: jam tersedia 337,50, jam mesin 309,20, utilisasi 0,916151, shift dibuka 0, biaya shift 0,00. Faktor serap = min(1; 0,916151 ÷ 0,85) = 1. Upah harian pabrik = 2.650,29 jam × 21.000 × 1,05 = **58.438.966,28**.

**Biaya SDM (K-51..K-58)**

| Kelompok | Orang | Dasar upah | Gaji (×(1+lembur)) | Upah harian+borongan+shift | THR | Bonus | BPJS | Jumlah |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 285 | 3.517.500,00 | 1.102.736.250,00 | 730.313.009,66 | 83.540.625,00 | 83.540.625,00 | 102.654.720,00 | 2.102.785.229,66 |
| TIDAK_LANGSUNG | 25 | 4.305.000,00 | 113.006.250,00 | 0,00 | 8.968.750,00 | 8.968.750,00 | 11.020.800,00 | 141.964.550,00 |
| STAF_PABRIK | 15 | 9.450.000,00 | 141.750.000,00 | 0,00 | 11.812.500,00 | 11.812.500,00 | 14.515.200,00 | 179.890.200,00 |
| JUAL | 5 | 7.875.000,00 | 39.375.000,00 | 0,00 | 3.281.250,00 | 3.281.250,00 | 4.032.000,00 | 49.969.500,00 |
| UMUM | 12 | 12.075.000,00 | 144.900.000,00 | 0,00 | 12.075.000,00 | 12.075.000,00 | 14.303.760,00 | 183.353.760,00 |

SDM LANGSUNG 2.102.785.229,66: ×0,85 ke kohort = 1.787.367.445,22; ×0,15 ke produk = 315.417.784,45. Penyusutan PABRIK (register + hak guna) 133.333.333,33.

**Kebun: bahan, pool, kohort, aset biologis, nilai wajar (K-124..K-135a)**

| Bahan | Pakai | Target | Stok awal | Beli | Harga | Beli Rp | Harga rata-rata | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| pupuk | 36.897,5807 | 22.765,9928 | 45.000,0000 | 14.663,5735 | 6.500 | 95.313.227,46 | 6.500,0000 | 147.978.952,89 |
| herbisida dan pestisida | 3.250,4242 | 3.125,7405 | 900,0000 | 5.476,1647 | 85.000 | 465.474.001,24 | 85.000,0000 | 265.687.944,39 |

| Pool kebun | Nilai (dasar) | Variabel | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|
| SDM tidak langsung | 120.669.867,50 | 24.133.973,50 | 96.535.894,00 | 0,00 |
| staf kebun | 152.906.670,00 | 0,00 | 152.906.670,00 | 0,00 |
| penyusutan kebun dan pabrik | 113.333.333,33 | 0,00 | 113.333.333,33 | 0,00 |
| listrik dan air kebun | 10.050.000,00 | 0,00 | 10.050.000,00 | 6.882.756,90 |
| pemeliharaan jalan dan alat kebun | 80.400.000,00 | 24.120.000,00 | 56.280.000,00 | 0,00 |
| perlindungan hutan | 120.600.000,00 | 24.120.000,00 | 96.480.000,00 | 41.296.541,38 |
| kamp dan logistik | 90.450.000,00 | 0,00 | 90.450.000,00 | 0,00 |
| inventarisasi dan plot ukur | 25.125.000,00 | 0,00 | 25.125.000,00 | 0,00 |
| asuransi tanaman | 30.150.000,00 | 0,00 | 30.150.000,00 | 0,00 |

| Kohort | Bahan | Upah langsung | Overhead | Bibit (masuk×harga) | Biaya tersedia | Biaya/pohon | Kematian+jarang | Biaya tebang | Saldo biaya | NW terukur | Adj. dilepas | Untung NW | Saldo adj. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| blok tanam muda | 108.758.060,92 | 49.331.514,20 | 14.185.825,57 | 69.993,00×1.400,0000 = 97.990.200,00 | 270.265.600,69 | 3.861,3233 | 10.729.544,35 | 0,00 | 259.536.056,34 | 5.963.586,81 | 0,00 | 0,00 | 0,00 |
| blok tanam menengah | 377.871.750,00 | 1.466.420.059,06 | 567.867.248,48 | 0,00×1.400,0000 = 0,00 | 50.412.159.057,54 | 16.804,0530 | 100.824.318,12 | 0,00 | 50.311.334.739,42 | 52.897.992.000,00 | 0,00 | 186.657.260,58 | 2.586.657.260,58 |
| blok tanam siap tebang | 29.490.520,50 | 271.615.871,96 | 209.811.095,06 | 0,00×1.400,0000 = 0,00 | 42.510.917.487,52 | 29.990,0652 | 85.021.834,98 | 1.697.035.826,10 | 40.728.859.826,44 | 76.728.686.281,63 | 1.499.992.768,97 | 318.269.224,16 | 35.999.826.455,19 |

Persediaan kayu: m3 masuk 10.330,5346 (tebang × 0,95), biaya masuk 3.197.028.595,07; target 1.666,2153; susut 2.000,0000×1% = 20,0000; jual = 2.000,0000 + 10.330,5346 − 1.666,2153 − 20,0000 = 10.644,3193 m3. Harga pokok per m3 = (600.000.000,00 + 3.197.028.595,07) ÷ (2.000,0000 + 10.330,5346) = **307.937,0624**. Beban pokok kayu 3.277.780.423,13; susut 6.158.741,25; saldo akhir 513.089.430,69 (1.666,2153 m3).

| Kanal kebun | Porsi | Volume m3 | Harga | Kotor | Potongan | Retur | Neto |
|---|---|---|---|---|---|---|---|
| pabrik chip sendiri | 0,8201524 | 8.729,9641 | 307.937,0624 | 2.688.279.485,17 | 0,00 | 0,00 | 2.688.279.485,17 |
| pembeli log pihak ketiga | 0,1798476 | 1.914,3553 | 620.000,0000 | 1.186.900.266,86 | 23.738.005,34 | 5.815.811,31 | 1.157.346.450,21 |

Kayu jarangan dijual 0,00. Beban pokok kebun = 3.277.780.423,13 + menganggur 0,00 + kematian 196.575.697,44 + susut 6.158.741,25 = **3.480.514.861,82**.

**Pabrik: biaya dan beban pokok (K-17a..K-37)**

Pungutan = 12.000 × 10.874,2469 m3 = 130.490.963,06; utang akhir = ×30÷31 = 126.281.577,16. Deplesi jalan = (9.000.000.000,00 + 300.000.000,00) ÷ 90 = 103.333.333,33; saldo jalan 9.196.666.666,67.
Kulit kayu: terbentuk 353,3724 ton × NRV 135.000 = kredit 47.705.278,59; terjual 506,9956 ton; pendapatan 76.049.333,08; beban pokok 68.444.399,77; biaya jual 7.604.933,31.

| Bahan pabrik | Pakai | Target | Stok awal | Beli | Harga | Beli Rp | Harga rata-rata | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| media tanam dan bahan bibit | 49.005,2584 | 89.538,2357 | 100.000,0000 | 38.543,4941 | 380,0000 | 14.646.527,76 | 380,0000 | 34.024.529,57 |
| kayu bulat kebun sendiri | 8.834,3109 | 695,6532 | 800,0000 | 8.729,9641 | 307.937,0624 | 2.688.279.485,17 | 307.270,7797 | 213.753.901,84 |
| jasa angkut dan penimbunan kayu | 8.834,3109 | 0,0000 | 0,0000 | 8.834,3109 | 80.000,0000 | 706.744.868,04 | 80.000,0000 | 0,00 |
| bahan penolong pabrik chip | 3.925,9677 | 2.060,9886 | 3.000,0000 | 2.986,9563 | 12.000,0000 | 35.843.475,55 | 12.000,0000 | 24.731.862,64 |

| Pool pabrik | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 21.294.682,50 | 4.258.936,50 | 17.035.746,00 | 17.035.746,00 | 0,00 |
| staf pabrik | 26.983.530,00 | 0,00 | 26.983.530,00 | 26.983.530,00 | 0,00 |
| penyusutan kebun dan pabrik | 20.000.000,00 | 0,00 | 20.000.000,00 | 20.000.000,00 | 0,00 |
| listrik pabrik | 60.300.000,00 | 30.150.000,00 | 30.150.000,00 | 30.150.000,00 | 16.673.452,27 |
| air dan utilitas | 8.040.000,00 | 0,00 | 8.040.000,00 | 8.040.000,00 | 1.667.345,23 |
| pemeliharaan alat | 70.350.000,00 | 28.140.000,00 | 42.210.000,00 | 42.210.000,00 | 20.008.142,73 |
| pemeliharaan bangunan | 10.050.000,00 | 0,00 | 10.050.000,00 | 10.050.000,00 | 0,00 |
| rumah tangga, izin, dan keamanan | 120.600.000,00 | 0,00 | 120.600.000,00 | 120.600.000,00 | 0,00 |
| mutu dan uji kadar air | 8.040.000,00 | 2.412.000,00 | 5.628.000,00 | 5.628.000,00 | 0,00 |
| asuransi pabrik | 12.060.000,00 | 0,00 | 12.060.000,00 | 12.060.000,00 | 0,00 |

Beban kapasitas menganggur pabrik = Σ tetap × (1 − 1) = **0,00**.

| Produk | Bahan | Upah langsung | Energi | Overhead | Kredit ikutan | Biaya produksi | WIP awal → akhir | Biaya/satuan | Beban pokok | Afkir | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bibit siap tanam | 18.621.998,19 | 30.393.551,12 | 0,00 | 41.308.988,18 | 0,00 | 90.324.537,49 | 60.000.000,00 → 58.273.895,16 | 1.601,4600 | 112.090.992,06 | 3.603.285,07 | 81.356.365,20 |
| chip kayu | 3.468.382.064,27 | 285.024.233,33 | 319.625.366,57 | 354.758.164,55 | 47.705.278,59 | 4.380.084.550,12 | 120.000.000,00 → 141.293.050,00 | 1.107.934,8821 | 4.653.326.504,82 | 0,00 | 650.464.995,30 |

Beban pokok pabrik = produk 4.765.417.496,88 + afkir 3.603.285,07 + menganggur 0,00 + ikutan 68.444.399,77 + deplesi 103.333.333,33 + pungutan 130.490.963,06 = **5.071.289.478,12**.

**Lapis umum (K-40..K-103)**

| Pos | Aritmetika | Nilai |
|---|---|---|
| Pendapatan bersih | neto kanal 10.336.729.085,39 + sampingan 76.049.333,08 − internal 2.786.269.685,17 | 7.626.508.733,29 |
| Beban pokok | pabrik 5.071.289.478,12 + kebun 3.480.514.861,82 − internal 2.786.269.685,17 | 5.765.534.654,76 |
| Beban penjualan | kirim 301.715.329,04 + komisi 11.573.464,50 + promosi 5.025.000,00 + SDM JUAL 49.969.500,00 + peny. JUAL 14.062.500,00 + CKPN 3.138.869,18 + ikutan 7.604.933,31 | 393.089.596,03 |
| Beban umum | GA 64.320.000,00 + SDM UMUM 183.353.760,00 + peny. UMUM 4.166.666,67 + imbalan 15.000.000,00 + amortisasi 12.500.000,00 | 279.340.426,67 |
| Lain-lain | laba lepas 0,00 + input 0,00 + untung NW 504.926.484,73 | 504.926.484,73 |
| Laba usaha |  | 1.693.470.540,57 |
| Penyusutan total | register 151.562.500,00 + hak guna 0,00 + deplesi jalan 103.333.333,33 | 254.895.833,33 |
| Beban keuangan | bunga kredit investasi 131.250.000,00 + bunga rekening koran 20.833.333,33 + bunga sewa 0,00 − pdpt bunga 2.500.000,00 | 149.583.333,33 |
| Laba sebelum pajak |  | 1.543.887.207,24 |
| PPh tahun berjalan | max(0; LSP kum. + koreksi kum. = 1.553.887.207,24) × 22% | 341.855.185,59 |
| Beban PPh bulan ini |  | 341.855.185,59 |
| Laba bersih |  | 1.202.032.021,65 |
| PPN keluaran | (dasar kanal kena PPN 7.550.459.400,21 + sampingan 76.049.333,08) × 11% | 838.915.960,66 |
| Dasar pembelian non-bahan | GA 64.320.000,00 + overhead tunai 1.052.368.605,08 + kirim + promosi + listing + ikutan | 1.431.033.867,42 |
| PPN masukan | (beli bersih 1.318.022.100,04 + non-bahan 1.431.033.867,42 + capex 1.200.000.000,00 + jalan 300.000.000,00) × 11% × 60% | 280.437.693,85 |
| Setoran PPN | saldo PPN bulan lalu bila positif | 350.000.000,00 |
| Saldo PPN | 350.000.000,00 + keluaran − masukan − setoran | 558.478.266,81 |
| Utang PPh | 0,00 + beban − PPh 25 250.000.000,00 | 91.855.185,59 |
| Aset modal kerja | piutang neto 7.407.468.391,19 + persediaan 2.136.915.806,51 + aset biologis 129.886.214.337,97 + prepaid 137.500.000,00 | 139.568.098.535,67 |
| Liabilitas modal kerja | utang bahan 1.359.688.605,13 + lain 984.182.001,73 + akrual 180.111.065,34 + THR 1.171.678.125,00 + gaji 366.464.598,33 + BPJS 47.266.606,45 + bonus 119.678.125,00 + imbalan 915.000.000,00 + PPh 91.855.185,59 + PPN 558.478.266,81 + pungutan 126.281.577,16 | 5.920.684.156,54 |
| Arus kas operasi | laba bersih + penyusutan − laba lepas − Δaset MK (473.548.535,67) + Δliab MK (722.184.156,54) | 1.705.563.475,85 |
| Arus kas investasi | hasil lepas 0,00 − capex 1.200.000.000,00 − jalan 300.000.000,00 | -1.500.000.000,00 |
| Pendanaan sebelum revolver | − angsuran 250.000.000,00 − pokok sewa 0,00 − dividen 0,00 | -250.000.000,00 |
| Revolver | kas sebelum revolver 3.955.563.475,85 vs kas minimum 2.000.000.000,00 | -1.955.563.475,85 |
| Kas akhir | 4.000.000.000,00 + op + inv + pendanaan; metode langsung = 2.000.000.000,00 | 2.000.000.000,00 |
| Jumlah aset | kas + MK + aset tetap neto 12.823.437.500,00 + AdP 1.200.000.000,00 + hak guna 0,00 + jalan 9.196.666.666,67 | 164.788.202.702,33 |
| Jumlah liabilitas | MK + pinjaman 14.794.436.524,15 + liabilitas sewa 0,00 | 20.715.120.680,69 |
| Ekuitas | modal + saldo laba 104.073.082.021,65 | 144.073.082.021,65 |


### Februari 2027 (28 hari, hari kerja 23)

**Kebun: populasi (K-118a..K-121)**

| Kohort | Masuk (luas×pohon/ha×(1+sulam)) | Tersedia | Mati | Jarang | Tebang | Pop. akhir | Pohon-hari | Vol/pohon | Vol tegakan | M3 tebang |
|---|---|---|---|---|---|---|---|---|---|---|
| blok tanam muda | 45×1111×1,05 = 52.494,75 | 118.134,19 | 1.574,84 + 118.134,19×0,008 = 2.519,92 | 0,00 | 117.189,11×0 = 0,00 | 117.189,11 | (67.214,28 + (49.974,83)×0,5)×28 = 2.581.647,46 | 0,00044 | 51,56 | 0,0000 |
| blok tanam menengah | 0×1111×1 = 0,00 | 2.994.000,00 | 0,00 + 2.994.000,00×0,002 = 5.988,00 | 29.940,00 | 2.958.072,00×0 = 0,00 | 2.958.072,00 | (2.994.000,00 + (-35.928,00)×0,5)×28 = 83.329.008,00 | 0,0659 | 194.936,94 | 0,0000 |
| blok tanam siap tebang | 0×1111×1 = 0,00 | 1.358.078,40 | 0,00 + 1.358.078,40×0,002 = 2.716,16 | 0,00 | 1.355.362,24×0,032 = 43.371,59 | 1.311.990,65 | (1.358.078,40 + (-46.087,75)×0,5)×28 = 37.380.966,72 | 0,19413 | 254.696,75 | 8.419,7271 |

Utilisasi hamparan = Σ pohon-hari 123.291.622 ÷ Σ kapasitas 137.520.000 = 0,896536; faktor serap kebun 1. hamparan tanam dan pemeliharaan: jam dibutuhkan 34.156,15, tersedia 35.420, kurang 0,00; hamparan tebang: jam dibutuhkan 5.607,71, tersedia 6.440, kurang 0,00.

Upah harian dan borongan kebun = (0,00×21.000 + 85.910.655,46×0,4 + 37.380.966,72×14) × 1,05 = **585.582.686,07**

**Pabrik: kuantitas (K-10, K-20..K-23b)**

| Produk | Jual | Target stok (jual bln berikut×hari÷D) | Afkir | Stok awal | Produksi | Stok akhir | Satuan masuk | Jam mesin | Jam orang |
|---|---|---|---|---|---|---|---|---|---|
| bibit siap tanam | 52.494,75 | 81.658,50×30÷28 = 87.491,25 | 1.524,04 | 50.801,37 | 90.708,67 | 87.491,25 | 106.716,08 | 42,69 | 533,58 |
| chip kayu | 2.600,00 | 4.600,00×7÷28 = 1.150,00 | 0,00 | 587,10 | 3.162,90 | 1.150,00 | 3.594,21 | 251,59 | 2.156,52 |

pembibitan: jam tersedia 152,95, jam mesin 42,69, utilisasi 0,279087, shift dibuka 0, biaya shift 0,00; pengolahan log menjadi chip: jam tersedia 310,50, jam mesin 251,59, utilisasi 0,810288, shift dibuka 0, biaya shift 0,00. Faktor serap = min(1; 0,810288 ÷ 0,85) = 0,953281. Upah harian pabrik = 2.156,52 jam × 21.000 × 1,05 = **47.551.374,63**.

**Biaya SDM (K-51..K-58)**

| Kelompok | Orang | Dasar upah | Gaji (×(1+lembur)) | Upah harian+borongan+shift | THR | Bonus | BPJS | Jumlah |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 285 | 3.517.500,00 | 1.102.736.250,00 | 633.134.060,71 | 83.540.625,00 | 83.540.625,00 | 102.654.720,00 | 2.005.606.280,71 |
| TIDAK_LANGSUNG | 25 | 4.305.000,00 | 113.006.250,00 | 0,00 | 8.968.750,00 | 8.968.750,00 | 11.020.800,00 | 141.964.550,00 |
| STAF_PABRIK | 15 | 9.450.000,00 | 141.750.000,00 | 0,00 | 11.812.500,00 | 11.812.500,00 | 14.515.200,00 | 179.890.200,00 |
| JUAL | 5 | 7.875.000,00 | 39.375.000,00 | 0,00 | 3.281.250,00 | 3.281.250,00 | 4.032.000,00 | 49.969.500,00 |
| UMUM | 12 | 12.075.000,00 | 144.900.000,00 | 0,00 | 12.075.000,00 | 12.075.000,00 | 14.303.760,00 | 183.353.760,00 |

SDM LANGSUNG 2.005.606.280,71: ×0,85 ke kohort = 1.704.765.338,60; ×0,15 ke produk = 300.840.942,11. Penyusutan PABRIK (register + hak guna) 190.750.497,95.

**Kebun: bahan, pool, kohort, aset biologis, nilai wajar (K-124..K-135a)**

| Bahan | Pakai | Target | Stok awal | Beli | Harga | Beli Rp | Harga rata-rata | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| pupuk | 35.287,2888 | 29.230,8665 | 22.765,9928 | 41.752,1626 | 6.500 | 271.389.056,62 | 6.500,0000 | 190.000.632,53 |
| herbisida dan pestisida | 3.229,9319 | 3.696,4922 | 3.125,7405 | 3.800,6836 | 85.000 | 323.058.102,00 | 85.000,0000 | 314.201.837,19 |

| Pool kebun | Nilai (dasar) | Variabel | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|
| SDM tidak langsung | 120.669.867,50 | 24.133.973,50 | 96.535.894,00 | 0,00 |
| staf kebun | 152.906.670,00 | 0,00 | 152.906.670,00 | 0,00 |
| penyusutan kebun dan pabrik | 162.137.923,26 | 0,00 | 162.137.923,26 | 0,00 |
| listrik dan air kebun | 10.100.250,00 | 0,00 | 10.100.250,00 | 6.226.381,03 |
| pemeliharaan jalan dan alat kebun | 80.802.000,00 | 24.240.600,00 | 56.561.400,00 | 0,00 |
| perlindungan hutan | 121.203.000,00 | 24.240.600,00 | 96.962.400,00 | 37.358.286,21 |
| kamp dan logistik | 90.902.250,00 | 0,00 | 90.902.250,00 | 0,00 |
| inventarisasi dan plot ukur | 25.250.625,00 | 0,00 | 25.250.625,00 | 0,00 |
| asuransi tanaman | 30.300.750,00 | 0,00 | 30.300.750,00 | 0,00 |

| Kohort | Bahan | Upah langsung | Overhead | Bibit (masuk×harga) | Biaya tersedia | Biaya/pohon | Kematian+jarang | Biaya tebang | Saldo biaya | NW terukur | Adj. dilepas | Untung NW | Saldo adj. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| blok tanam muda | 100.313.563,51 | 124.528.581,03 | 36.533.200,07 | 52.494,75×1.601,4600 = 84.068.244,04 | 604.979.645,00 | 5.053,7512 | 12.735.028,46 | 0,00 | 592.244.616,54 | 10.054.825,80 | 0,00 | 0,00 | 0,00 |
| blok tanam menengah | 375.228.539,00 | 1.339.821.863,86 | 585.490.963,53 | 0,00×1.601,4600 = 0,00 | 52.611.876.105,81 | 17.572,4369 | 631.342.513,27 | 0,00 | 51.980.533.592,54 | 54.582.344.544,00 | 0,00 | 15.153.690,88 | 2.601.810.951,46 |
| blok tanam siap tebang | 28.369.483,67 | 240.414.893,71 | 215.833.839,40 | 0,00×1.601,4600 = 0,00 | 41.213.478.043,23 | 30.346,9064 | 82.426.956,09 | 1.316.193.634,79 | 39.814.857.452,35 | 74.880.843.076,95 | 1.159.206.136,35 | 225.365.305,76 | 35.065.985.624,60 |

Persediaan kayu: m3 masuk 7.998,7408 (tebang × 0,95), biaya masuk 2.475.399.771,14; target 1.428,3466; susut 1.666,2153×1% = 16,6622; jual = 1.666,2153 + 7.998,7408 − 1.428,3466 − 16,6622 = 8.219,9473 m3. Harga pokok per m3 = (513.089.430,69 + 2.475.399.771,14) ÷ (1.666,2153 + 7.998,7408) = **309.208,7743**. Beban pokok kayu 2.541.679.827,82; susut 5.152.083,76; saldo akhir 441.657.290,25 (1.428,3466 m3).

| Kanal kebun | Porsi | Volume m3 | Harga | Kotor | Potongan | Retur | Neto |
|---|---|---|---|---|---|---|---|
| pabrik chip sendiri | 0,9228518 | 7.585,7932 | 309.208,7743 | 2.345.593.809,38 | 0,00 | 0,00 | 2.345.593.809,38 |
| pembeli log pihak ketiga | 0,0771482 | 634,1541 | 620.000,0000 | 393.175.554,96 | 7.863.511,10 | 1.926.560,22 | 383.385.483,64 |

Kayu jarangan dijual 295.956.900,00. Beban pokok kebun = 2.541.679.827,82 + menganggur 0,00 + kematian 726.504.497,81 + susut 5.152.083,76 = **3.273.336.409,40**.

**Pabrik: biaya dan beban pokok (K-17a..K-37)**

Pungutan = 12.000 × 8.419,7271 m3 = 101.036.725,35; utang akhir = ×30÷28 = 108.253.634,31. Deplesi jalan = (9.196.666.666,67 + 150.000.000,00) ÷ 89 = 105.018.726,59; saldo jalan 9.241.647.940,07.
Kulit kayu: terbentuk 287,5367 ton × NRV 135.000 = kredit 38.817.448,68; terjual 261,0449 ton; pendapatan 39.156.731,02; beban pokok 35.241.057,91; biaya jual 3.915.673,10.

| Bahan pabrik | Pakai | Target | Stok awal | Beli | Harga | Beli Rp | Harga rata-rata | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| media tanam dan bahan bibit | 92.522,8436 | 82.856,4313 | 89.538,2357 | 85.841,0391 | 380,0000 | 32.619.594,87 | 380,0000 | 31.485.443,88 |
| kayu bulat kebun sendiri | 7.188,4164 | 1.093,0300 | 695,6532 | 7.585,7932 | 309.208,7743 | 2.345.593.809,38 | 309.045,9800 | 337.796.513,29 |
| jasa angkut dan penimbunan kayu | 7.188,4164 | 0,0000 | 0,0000 | 7.188,4164 | 80.000,0000 | 575.073.313,78 | 80.000,0000 | 0,00 |
| bahan penolong pabrik chip | 3.194,5323 | 3.238,2834 | 2.060,9886 | 4.371,8271 | 12.000,0000 | 52.461.925,38 | 12.000,0000 | 38.859.400,92 |

| Pool pabrik | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 21.294.682,50 | 4.258.936,50 | 17.035.746,00 | 16.239.845,68 | 0,00 |
| staf pabrik | 26.983.530,00 | 0,00 | 26.983.530,00 | 25.722.874,89 | 0,00 |
| penyusutan kebun dan pabrik | 28.612.574,69 | 0,00 | 28.612.574,69 | 27.275.811,55 | 0,00 |
| listrik pabrik | 60.601.500,00 | 30.300.750,00 | 30.300.750,00 | 28.885.116,27 | 14.861.558,75 |
| air dan utilitas | 8.080.200,00 | 0,00 | 8.080.200,00 | 7.702.697,67 | 1.486.155,87 |
| pemeliharaan alat | 70.701.750,00 | 28.280.700,00 | 42.421.050,00 | 40.439.162,78 | 17.833.870,49 |
| pemeliharaan bangunan | 10.100.250,00 | 0,00 | 10.100.250,00 | 9.628.372,09 | 0,00 |
| rumah tangga, izin, dan keamanan | 121.203.000,00 | 0,00 | 121.203.000,00 | 115.540.465,08 | 0,00 |
| mutu dan uji kadar air | 8.080.200,00 | 2.424.060,00 | 5.656.140,00 | 5.391.888,37 | 0,00 |
| asuransi pabrik | 12.120.300,00 | 0,00 | 12.120.300,00 | 11.554.046,51 | 0,00 |

Beban kapasitas menganggur pabrik = Σ tetap × (1 − 0,953281) = **14.133.259,80**.

| Produk | Bahan | Upah langsung | Energi | Overhead | Kredit ikutan | Biaya produksi | WIP awal → akhir | Biaya/satuan | Beban pokok | Afkir | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bibit siap tanam | 35.158.680,55 | 59.671.579,29 | 0,00 | 73.108.455,20 | 0,00 | 167.938.715,05 | 58.273.895,16 → 119.956.225,03 | 1.325,7911 | 69.597.071,34 | 2.020.560,14 | 115.995.118,90 |
| chip kayu | 2.834.958.898,82 | 241.169.362,82 | 261.377.290,69 | 314.717.857,31 | 38.817.448,68 | 3.613.405.960,95 | 141.293.050,00 → 129.050.212,89 | 1.140.297,0116 | 2.964.772.230,06 | 0,00 | 1.311.341.563,30 |

Beban pokok pabrik = produk 3.034.369.301,40 + afkir 2.020.560,14 + menganggur 14.133.259,80 + ikutan 35.241.057,91 + deplesi 105.018.726,59 + pungutan 101.036.725,35 = **3.291.819.631,19**.

**Lapis umum (K-40..K-103)**

| Pos | Aritmetika | Nilai |
|---|---|---|
| Pendapatan bersih | neto kanal 6.770.688.887,07 + sampingan 335.113.631,02 − internal 2.429.662.053,42 | 4.676.140.464,66 |
| Beban pokok | pabrik 3.291.819.631,19 + kebun 3.273.336.409,40 − internal 2.429.662.053,42 | 4.135.493.987,16 |
| Beban penjualan | kirim 178.512.311,81 + komisi 3.833.854,84 + promosi 5.050.125,00 + SDM JUAL 49.969.500,00 + peny. JUAL 14.062.500,00 + CKPN -14.477.248,15 + ikutan 3.915.673,10 | 240.866.716,61 |
| Beban umum | GA 64.641.600,00 + SDM UMUM 183.353.760,00 + peny. UMUM 4.166.666,67 + imbalan 15.000.000,00 + amortisasi 12.500.000,00 | 279.662.026,67 |
| Lain-lain | laba lepas 0,00 + input 4.000.000,00 + untung NW 240.518.996,64 | 244.518.996,64 |
| Laba usaha |  | 264.636.730,86 |
| Penyusutan total | register 168.750.000,00 + hak guna 40.229.664,62 + deplesi jalan 105.018.726,59 | 313.998.391,21 |
| Beban keuangan | bunga kredit investasi 129.062.500,00 + bunga rekening koran 462.880,46 + bunga sewa 0,00 − pdpt bunga 2.500.000,00 | 127.025.380,46 |
| Laba sebelum pajak |  | 137.611.350,40 |
| PPh tahun berjalan | max(0; LSP kum. + koreksi kum. = 1.701.498.557,64) × 22% | 374.329.682,68 |
| Beban PPh bulan ini |  | 32.474.497,09 |
| Laba bersih |  | 105.136.853,31 |
| PPN keluaran | (dasar kanal kena PPN 4.341.026.833,64 + sampingan 335.113.631,02) × 11% | 514.375.451,11 |
| Dasar pembelian non-bahan | GA 64.641.600,00 + overhead tunai 988.589.618,04 + kirim + promosi + listing + ikutan | 1.240.709.327,96 |
| PPN masukan | (beli bersih 1.254.601.992,64 + non-bahan 1.240.709.327,96 + capex 600.000.000,00 + jalan 150.000.000,00) × 11% × 60% | 214.190.547,16 |
| Setoran PPN | saldo PPN bulan lalu bila positif | 558.478.266,81 |
| Saldo PPN | 558.478.266,81 + keluaran − masukan − setoran | 300.184.903,95 |
| Utang PPh | 91.855.185,59 + beban − PPh 25 250.000.000,00 | -125.670.317,32 |
| Aset modal kerja | piutang neto 4.893.883.642,21 + persediaan 3.040.181.507,76 + aset biologis 130.055.432.237,49 + prepaid 125.000.000,00 | 138.114.497.387,46 |
| Liabilitas modal kerja | utang bahan 1.432.934.704,46 + lain 944.711.531,15 + akrual 188.077.003,22 + THR 1.291.356.250,00 + gaji 388.375.278,70 + BPJS 52.330.885,71 + bonus 239.356.250,00 + imbalan 910.000.000,00 + PPh -125.670.317,32 + PPN 300.184.903,95 + pungutan 108.253.634,31 | 5.729.910.124,18 |
| Arus kas operasi | laba bersih + penyusutan − laba lepas − Δaset MK (-1.453.601.148,21) + Δliab MK (-190.774.032,37) | 1.681.962.360,37 |
| Arus kas investasi | hasil lepas 0,00 − capex 600.000.000,00 − jalan 150.000.000,00 | -750.000.000,00 |
| Pendanaan sebelum revolver | − angsuran 250.000.000,00 − pokok sewa 45.000.000,00 − dividen 0,00 | -295.000.000,00 |
| Revolver | kas sebelum revolver 2.636.962.360,37 vs kas minimum 2.000.000.000,00 | -44.436.524,15 |
| Kas akhir | 2.000.000.000,00 + op + inv + pendanaan; metode langsung = 2.592.525.836,22 | 2.592.525.836,22 |
| Jumlah aset | kas + MK + aset tetap neto 14.454.687.500,00 + AdP 0,00 + hak guna 925.282.286,24 + jalan 9.241.647.940,07 | 165.328.640.949,99 |
| Jumlah liabilitas | MK + pinjaman 14.500.000.000,00 + liabilitas sewa 920.511.950,86 | 21.150.422.075,04 |
| Ekuitas | modal + saldo laba 104.178.218.874,96 | 144.178.218.874,96 |


### Maret 2027 (31 hari, hari kerja 26)

**Kebun: populasi (K-118a..K-121)**

| Kohort | Masuk (luas×pohon/ha×(1+sulam)) | Tersedia | Mati | Jarang | Tebang | Pop. akhir | Pohon-hari | Vol/pohon | Vol tegakan | M3 tebang |
|---|---|---|---|---|---|---|---|---|---|---|
| blok tanam muda | 70×1111×1,05 = 81.658,50 | 196.397,86 | 2.449,76 + 196.397,86×0,01 = 4.413,73 | 0,00 | 194.433,88×0 = 0,00 | 194.433,88 | (117.189,11 + (77.244,77)×0,5)×31 = 4.830.156,35 | 0,000455 | 88,47 | 0,0000 |
| blok tanam menengah | 0×1111×1 = 0,00 | 2.958.072,00 | 0,00 + 2.958.072,00×0,002 = 5.916,14 | 0,00 | 2.952.155,86×0 = 0,00 | 2.952.155,86 | (2.958.072,00 + (-5.916,14)×0,5)×31 = 91.608.531,77 | 0,069 | 203.698,75 | 0,0000 |
| blok tanam siap tebang | 0×1111×1 = 0,00 | 1.311.990,65 | 0,00 + 1.311.990,65×0,002 = 2.623,98 | 0,00 | 1.309.366,67×0,05 = 65.468,33 | 1.243.898,34 | (1.311.990,65 + (-68.092,31)×0,5)×31 = 39.616.279,31 | 0,1963 | 244.177,24 | 12.851,4339 |

Utilisasi hamparan = Σ pohon-hari 136.054.967 ÷ Σ kapasitas 155.620.000 = 0,874277; faktor serap kebun 1. hamparan tanam dan pemeliharaan: jam dibutuhkan 35.940,35, tersedia 40.040, kurang 0,00; hamparan tebang: jam dibutuhkan 5.367,90, tersedia 7.280, kurang 0,00.

Upah harian dan borongan kebun = (0,00×21.000 + 96.438.688,12×0,4 + 39.616.279,31×14) × 1,05 = **622.863.554,93**

**Pabrik: kuantitas (K-10, K-20..K-23b)**

| Produk | Jual | Target stok (jual bln berikut×hari÷D) | Afkir | Stok awal | Produksi | Stok akhir | Satuan masuk | Jam mesin | Jam orang |
|---|---|---|---|---|---|---|---|---|---|
| bibit siap tanam | 81.658,50 | 81.658,50×30÷31 = 79.024,35 | 2.624,74 | 87.491,25 | 75.816,34 | 79.024,35 | 89.195,70 | 35,68 | 445,98 |
| chip kayu | 4.600,00 | 4.600,00×7÷31 = 1.038,71 | 0,00 | 1.150,00 | 4.488,71 | 1.038,71 | 5.100,81 | 357,06 | 3.060,48 |

pembibitan: jam tersedia 172,90, jam mesin 35,68, utilisasi 0,206352, shift dibuka 0, biaya shift 0,00; pengolahan log menjadi chip: jam tersedia 351,00, jam mesin 357,06, utilisasi 1,017255, shift dibuka 1, biaya shift 47.250.000,00. Faktor serap = min(1; 1,017255 ÷ 0,85) = 1. Upah harian pabrik = 3.060,48 jam × 21.000 × 1,05 = **67.483.669,35**.

**Biaya SDM (K-51..K-58)**

| Kelompok | Orang | Dasar upah | Gaji (×(1+lembur)) | Upah harian+borongan+shift | THR | Bonus | BPJS | Jumlah |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 285 | 3.517.500,00 | 1.102.736.250,00 | 737.597.224,29 | 83.540.625,00 | 83.540.625,00 | 102.654.720,00 | 2.110.069.444,29 |
| TIDAK_LANGSUNG | 25 | 4.305.000,00 | 113.006.250,00 | 0,00 | 8.968.750,00 | 8.968.750,00 | 11.020.800,00 | 141.964.550,00 |
| STAF_PABRIK | 15 | 9.450.000,00 | 141.750.000,00 | 0,00 | 11.812.500,00 | 11.812.500,00 | 14.515.200,00 | 179.890.200,00 |
| JUAL | 5 | 7.875.000,00 | 39.375.000,00 | 0,00 | 3.281.250,00 | 3.281.250,00 | 4.032.000,00 | 49.969.500,00 |
| UMUM | 12 | 12.075.000,00 | 144.900.000,00 | 0,00 | 12.075.000,00 | 12.075.000,00 | 14.303.760,00 | 183.353.760,00 |

SDM LANGSUNG 2.110.069.444,29: ×0,85 ke kohort = 1.793.559.027,64; ×0,15 ke produk = 316.510.416,64. Penyusutan PABRIK (register + hak guna) 190.750.497,95.

**Kebun: bahan, pool, kohort, aset biologis, nilai wajar (K-124..K-135a)**

| Bahan | Pakai | Target | Stok awal | Beli | Harga | Beli Rp | Harga rata-rata | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| pupuk | 40.923,2132 | 26.402,0730 | 29.230,8665 | 38.094,4196 | 6.800 | 259.042.053,44 | 6.669,7479 | 176.095.170,97 |
| herbisida dan pestisida | 3.450,0594 | 3.338,7672 | 3.696,4922 | 3.092,3343 | 85.000 | 262.848.418,64 | 85.000,0000 | 283.795.207,78 |

| Pool kebun | Nilai (dasar) | Variabel | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|
| SDM tidak langsung | 120.669.867,50 | 24.133.973,50 | 96.535.894,00 | 0,00 |
| staf kebun | 152.906.670,00 | 0,00 | 152.906.670,00 | 0,00 |
| penyusutan kebun dan pabrik | 162.137.923,26 | 0,00 | 162.137.923,26 | 0,00 |
| listrik dan air kebun | 10.150.751,25 | 0,00 | 10.150.751,25 | 6.905.300,65 |
| pemeliharaan jalan dan alat kebun | 81.206.010,00 | 24.361.803,00 | 56.844.207,00 | 0,00 |
| perlindungan hutan | 121.809.015,00 | 24.361.803,00 | 97.447.212,00 | 41.431.803,92 |
| kamp dan logistik | 91.356.761,25 | 0,00 | 91.356.761,25 | 0,00 |
| inventarisasi dan plot ukur | 25.376.878,12 | 0,00 | 25.376.878,12 | 0,00 |
| asuransi tanaman | 30.452.253,75 | 0,00 | 30.452.253,75 | 0,00 |

| Kohort | Bahan | Upah langsung | Overhead | Bibit (masuk×harga) | Biaya tersedia | Biaya/pohon | Kematian+jarang | Biaya tebang | Saldo biaya | NW terukur | Adj. dilepas | Untung NW | Saldo adj. |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| blok tanam muda | 162.191.820,88 | 213.123.968,51 | 60.144.065,14 | 81.658,50×1.325,7911 = 108.262.110,97 | 1.135.966.582,04 | 5.712,7494 | 25.214.553,94 | 0,00 | 1.110.752.028,10 | 17.251.145,86 | 0,00 | 0,00 | 0,00 |
| blok tanam menengah | 376.854.421,66 | 1.347.366.588,06 | 575.444.251,31 | 0,00×1.325,7911 = 0,00 | 54.280.198.853,57 | 18.349,8572 | 108.560.397,71 | 0,00 | 54.171.638.455,86 | 57.035.651.137,92 | 0,00 | 262.201.730,60 | 2.864.012.682,06 |
| blok tanam siap tebang | 27.156.320,50 | 233.068.471,07 | 208.814.918,27 | 0,00×1.325,7911 = 0,00 | 40.283.897.162,19 | 30.704,4087 | 80.567.794,32 | 2.010.166.468,39 | 38.193.162.899,47 | 71.788.109.582,05 | 1.768.155.088,56 | 297.116.146,53 | 33.594.946.682,57 |

Persediaan kayu: m3 masuk 12.208,8622 (tebang × 0,95), biaya masuk 3.778.321.556,95; target 1.969,1713; susut 1.428,3466×1% = 14,2835; jual = 1.428,3466 + 12.208,8622 − 1.969,1713 − 14,2835 = 11.653,7540 m3. Harga pokok per m3 = (441.657.290,25 + 3.778.321.556,95) ÷ (1.428,3466 + 12.208,8622) = **309.445,9378**. Beban pokok kayu 3.606.206.821,42; susut 4.419.960,42; saldo akhir 609.352.065,36 (1.969,1713 m3).

| Kanal kebun | Porsi | Volume m3 | Harga | Kotor | Potongan | Retur | Neto |
|---|---|---|---|---|---|---|---|
| pabrik chip sendiri | 0,8663162 | 10.095,8358 | 309.445,9378 | 3.124.115.380,69 | 0,00 | 0,00 | 3.124.115.380,69 |
| pembeli log pihak ketiga | 0,1336838 | 1.557,9181 | 640.000,0000 | 997.067.611,31 | 19.941.352,23 | 4.885.631,30 | 972.240.627,79 |

Kayu jarangan dijual 0,00. Beban pokok kebun = 3.606.206.821,42 + menganggur 0,00 + kematian 214.342.745,97 + susut 4.419.960,42 = **3.824.969.527,81**.

**Pabrik: biaya dan beban pokok (K-17a..K-37)**

Pungutan = 12.000 × 12.851,4339 m3 = 154.217.206,41; utang akhir = ×30÷31 = 149.242.457,81. Deplesi jalan = (9.241.647.940,07 + 400.000.000,00) ÷ 88 = 109.564.181,14; saldo jalan 9.532.083.758,94.
Kulit kayu: terbentuk 408,0645 ton × NRV 135.000 = kredit 55.088.709,68; terjual 415,1163 ton; pendapatan 62.267.448,34; beban pokok 56.040.703,51; biaya jual 6.226.744,83.

| Bahan pabrik | Pakai | Target | Stok awal | Beli | Harga | Beli Rp | Harga rata-rata | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| media tanam dan bahan bibit | 77.332,6692 | 74.838,0670 | 82.856,4313 | 69.314,3049 | 380,0000 | 26.339.435,85 | 380,0000 | 28.438.465,44 |
| kayu bulat kebun sendiri | 10.201,6129 | 987,2529 | 1.093,0300 | 10.095,8358 | 309.445,9378 | 3.124.115.380,69 | 309.406,8663 | 305.462.814,17 |
| jasa angkut dan penimbunan kayu | 10.201,6129 | 0,0000 | 0,0000 | 10.201,6129 | 80.000,0000 | 816.129.032,26 | 80.000,0000 | 0,00 |
| bahan penolong pabrik chip | 4.533,5968 | 2.924,9011 | 3.238,2834 | 4.220,2145 | 12.000,0000 | 50.642.574,10 | 12.000,0000 | 35.098.813,74 |

| Pool pabrik | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 21.294.682,50 | 4.258.936,50 | 17.035.746,00 | 17.035.746,00 | 0,00 |
| staf pabrik | 26.983.530,00 | 0,00 | 26.983.530,00 | 26.983.530,00 | 0,00 |
| penyusutan kebun dan pabrik | 28.612.574,69 | 0,00 | 28.612.574,69 | 28.612.574,69 | 0,00 |
| listrik pabrik | 60.904.507,50 | 30.452.253,75 | 30.452.253,75 | 30.452.253,75 | 19.932.762,78 |
| air dan utilitas | 8.120.601,00 | 0,00 | 8.120.601,00 | 8.120.601,00 | 1.993.276,28 |
| pemeliharaan alat | 71.055.258,75 | 28.422.103,50 | 42.633.155,25 | 42.633.155,25 | 23.919.315,33 |
| pemeliharaan bangunan | 10.150.751,25 | 0,00 | 10.150.751,25 | 10.150.751,25 | 0,00 |
| rumah tangga, izin, dan keamanan | 121.809.015,00 | 0,00 | 121.809.015,00 | 121.809.015,00 | 0,00 |
| mutu dan uji kadar air | 8.120.601,00 | 2.436.180,30 | 5.684.420,70 | 5.684.420,70 | 0,00 |
| asuransi pabrik | 12.180.901,50 | 0,00 | 12.180.901,50 | 12.180.901,50 | 0,00 |

Beban kapasitas menganggur pabrik = Σ tetap × (1 − 1) = **0,00**.

| Produk | Bahan | Upah langsung | Energi | Overhead | Kredit ikutan | Biaya produksi | WIP awal → akhir | Biaya/satuan | Beban pokok | Afkir | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| bibit siap tanam | 29.386.414,29 | 40.256.196,01 | 0,00 | 53.279.735,97 | 0,00 | 122.922.346,28 | 119.956.225,03 → 79.304.739,53 | 1.711,9164 | 139.792.527,90 | 4.493.331,25 | 135.283.091,52 |
| chip kayu | 4.026.981.273,35 | 276.254.220,63 | 372.794.525,75 | 361.798.041,60 | 55.088.709,68 | 4.982.739.351,66 | 129.050.212,89 → 160.733.527,47 | 1.110.608,2701 | 5.108.798.042,41 | 0,00 | 1.153.599.557,96 |

Beban pokok pabrik = produk 5.248.590.570,31 + afkir 4.493.331,25 + menganggur 0,00 + ikutan 56.040.703,51 + deplesi 109.564.181,14 + pungutan 154.217.206,41 = **5.572.905.992,62**.

**Lapis umum (K-40..K-103)**

| Pos | Aritmetika | Nilai |
|---|---|---|
| Pendapatan bersih | neto kanal 11.432.469.319,46 + sampingan 62.267.448,34 − internal 3.232.377.491,67 | 8.262.359.276,13 |
| Beban pokok | pabrik 5.572.905.992,62 + kebun 3.824.969.527,81 − internal 3.232.377.491,67 | 6.165.498.028,76 |
| Beban penjualan | kirim 322.368.772,14 + komisi 9.722.406,28 + promosi 5.075.375,62 + SDM JUAL 49.969.500,00 + peny. JUAL 0,00 + CKPN 18.032.682,78 + ikutan 6.226.744,83 | 411.395.481,66 |
| Beban umum | GA 64.964.808,00 + SDM UMUM 183.353.760,00 + peny. UMUM 4.166.666,67 + imbalan 15.000.000,00 + amortisasi 12.500.000,00 | 279.985.234,67 |
| Lain-lain | laba lepas -71.875.000,00 + input 0,00 + untung NW 559.317.877,13 | 487.442.877,13 |
| Laba usaha |  | 1.892.923.408,18 |
| Penyusutan total | register 154.687.500,00 + hak guna 40.229.664,62 + deplesi jalan 109.564.181,14 | 304.481.345,76 |
| Beban keuangan | bunga kredit investasi 126.875.000,00 + bunga rekening koran 0,00 + bunga sewa 9.205.119,51 − pdpt bunga 2.500.000,00 | 133.580.119,51 |
| Laba sebelum pajak |  | 1.759.343.288,67 |
| PPh tahun berjalan | max(0; LSP kum. + koreksi kum. = 3.470.841.846,31) × 22% | 763.585.206,19 |
| Beban PPh bulan ini |  | 389.255.523,51 |
| Laba bersih |  | 1.370.087.765,16 |
| PPN keluaran | (dasar kanal kena PPN 8.200.091.827,79 + sampingan 62.267.448,34) × 11% | 908.859.520,37 |
| Dasar pembelian non-bahan | GA 64.964.808,00 + overhead tunai 1.119.670.290,08 + kirim + promosi + listing + ikutan | 1.518.305.990,68 |
| PPN masukan | (beli bersih 1.415.001.514,29 + non-bahan 1.518.305.990,68 + capex 0,00 + jalan 400.000.000,00) × 11% × 60% | 219.998.295,33 |
| Setoran PPN | saldo PPN bulan lalu bila positif | 300.184.903,95 |
| Saldo PPN | 300.184.903,95 + keluaran − masukan − setoran | 688.861.225,05 |
| Utang PPh | -125.670.317,32 + beban − PPh 25 250.000.000,00 | 13.585.206,19 |
| Aset modal kerja | piutang neto 8.207.791.641,86 + persediaan 2.976.048.729,70 + aset biologis 129.934.512.748,07 + prepaid 112.500.000,00 | 141.230.853.119,62 |
| Liabilitas modal kerja | utang bahan 1.459.733.820,22 + lain 1.044.202.700,69 + akrual 191.070.177,11 + THR 0,00 + gaji 367.639.471,66 + BPJS 47.266.606,45 + bonus 359.034.375,00 + imbalan 925.000.000,00 + PPh 13.585.206,19 + PPN 688.861.225,05 + pungutan 149.242.457,81 | 5.245.636.040,18 |
| Arus kas operasi | laba bersih + penyusutan − laba lepas − Δaset MK (3.116.355.732,17) + Δliab MK (-484.274.084,00) | -1.854.185.705,25 |
| Arus kas investasi | hasil lepas 800.000.000,00 − capex 0,00 − jalan 400.000.000,00 | 400.000.000,00 |
| Pendanaan sebelum revolver | − angsuran 250.000.000,00 − pokok sewa 35.794.880,49 − dividen 3.000.000.000,00 | -3.285.794.880,49 |
| Revolver | kas sebelum revolver -2.147.454.749,52 vs kas minimum 2.000.000.000,00 | 4.147.454.749,52 |
| Kas akhir | 2.592.525.836,22 + op + inv + pendanaan; metode langsung = 2.000.000.000,00 | 2.000.000.000,00 |
| Jumlah aset | kas + MK + aset tetap neto 13.428.125.000,00 + AdP 0,00 + hak guna 885.052.621,62 + jalan 9.532.083.758,94 | 167.076.114.500,18 |
| Jumlah liabilitas | MK + pinjaman 18.397.454.749,52 + liabilitas sewa 884.717.070,37 | 24.527.807.860,06 |
| Ekuitas | modal + saldo laba 102.548.306.640,12 | 142.548.306.640,12 |

## 4. Pemeriksaan sendiri

Untuk tiap bulan: aset − (liabilitas + ekuitas) = 0; kas metode tidak langsung = kas metode langsung; kas awal + arus kas bersih = kas akhir; pool dasar = alokasi + beban menganggur dan bagian mengikuti kegiatan habis teralokasi (kedua engine); SDM LANGSUNG = upah produk + upah kohort; mutasi populasi, biaya akumulasi, penyesuaian NW, kayu (m3 dan Rp), bahan, barang jadi, ikutan, jalan menutup; cek transfer bibit nol. Semua selisih tepat nol dalam pecahan (`periksa()` di hitung.py). Cek transfer kayu (kuantitas dan nilai) di bawah 1e-17 karena porsi kanal 34 digit.

| Bulan | Jumlah aset | Liabilitas + ekuitas | Kas akhir |
|---|---|---|---|
| 2027-01 | 164.788.202.702,33 | 164.788.202.702,33 | 2.000.000.000,00 |
| 2027-02 | 165.328.640.949,99 | 165.328.640.949,99 | 2.592.525.836,22 |
| 2027-03 | 167.076.114.500,18 | 167.076.114.500,18 | 2.000.000.000,00 |


## 5. Akun TB yang ditambah atau berubah di revisi 11 (saldo kumulatif, debit positif)

| Akun | Isi | Januari | Februari | Maret |
|---|---|---|---|---|
| BIAYA_DISERAP | minus (upah langsung, energi, dan overhead produk pabrik; upah langsung dan overhead kohort kebun) | -3.610.341.918 | -7.103.009.805 | -10.845.354.787 |
| K3_DEPLESI | deplesi jalan hutan, sisa umur 90 / 89 / 88 | 103.333.333 | 208.352.060 | 317.916.241 |
| K3_ASET_ENGINE | saldo jalan hutan | 9.196.666.667 | 9.241.647.940 | 9.532.083.759 |
| PAJAK_KINI | beban PPh kumulatif | 341.855.186 | 374.329.683 | 763.585.206 |
| UTANG_PPH | saldo awal + beban PPh kumulatif, bruto | -341.855.186 | -374.329.683 | -763.585.206 |
| SALDO_LABA | saldo laba akhir termasuk laba berjalan | -104.073.082.022 | -104.178.218.875 | -102.548.306.640 |
| IDLE | beban kapasitas menganggur, tidak berubah | 0 | 14.133.260 | 14.133.260 |

Kontrol di tulis.py, presisi penuh: jumlah akun neraca nol; jumlah akun laba rugi = minus laba bersih kumulatif + saldo IDLE. Akun K3_HAK_BAHAN dan K3_BEBAN_HAK_BAHAN bernilai nol dan tidak ditulis di kunci.csv.
