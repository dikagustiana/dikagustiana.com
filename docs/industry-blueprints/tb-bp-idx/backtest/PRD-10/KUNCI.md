# KUNCI PRD-10: kebun dan pabrik pengolahan hasil perkebunan (REKAAN)

Dihitung tangan dari `KEBIJAKAN.md` PRD-10 dan `masukan/` yang sudah ditetapkan (tidak diubah), tanpa membaca rumus registry, mesin, atau berkas `tertutup/`. Pola lapis umum diambil dari hitung tangan PRD-01 yang sudah cocok penuh, lalu dibaca ulang per butir PRD-10. Semua angka rekaan. Hitungan memakai pecahan penuh (K-01); angka di sini ditampilkan 2 desimal (ribuan titik, desimal koma), dan hanya `kunci.csv` yang dibulatkan ke rupiah. Skrip: `/home/claude/skenario_prd10/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Tafsiran atas kalimat kebijakan yang ambigu ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Sebuah entitas perkebunan rekaan mengelola kebun dan pabrik pengolahan dalam satu badan usaha. **Kebun (E4)** punya lima kohort: blok karet belum menghasilkan (300 ha, disisip 20 ha di Februari), blok karet menghasilkan (1.200 ha, disadap; hasil turun Februari–Maret karena gugur daun), petak tebu tanaman pertama (120 ha ditanam Januari, belum ditebang), petak tebu keprasan (400 ha, ditebang 17%, 15%, dan 20% per bulan), dan blok kakao menghasilkan (250 ha). Hasil kebun (karet kering, tebu tebang, biji kakao basah) sebagian besar diserahkan ke pabrik sendiri pada harga pokok per kg, sisanya dijual ke pembeli luar. **Pabrik (E3)** mengolah karet remah (3 tahap), gula kristal (2 tahap, menghasilkan tetes serta ampas dan blotong), dan biji kakao kering (2 tahap), dari bahan kebun sendiri ditambah bahan petani (karet per kg kering dengan refaksi 3%, tebu rakyat dengan bagi hasil gula, kakao basah dengan refaksi 2%). Produk olahan dijual ke pembeli domestik dan pembeli ekspor.

Biaya SDM langsung, tidak langsung, staf, serta penyusutan aset bertujuan PABRIK dipikul bersama: 62% kebun, 38% pabrik (K-141). Upah naik 5% di Januari; inflasi 0,5% per bulan. Dryer karet baru dibangun Januari–Februari, siap Februari. Gudang penyangga disewa mulai Februari (PSAK 116). Truk angkut dijual Maret dengan rugi. THR dibayar Maret; dividen Rp3 miliar di Maret. Kas lebih di Januari melunasi rekening koran. Semua bulan BP, skenario L1.17 kosong.

## 2. Angka masukan dalam bahasa biasa

### Kalender dan indeks (K-05, K-07)
| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 25 | 1,005 | 1,05 |
| 2027-02 | 28 | 5 | 23 | 1,010025 | 1,05 |
| 2027-03 | 31 | 5 | 26 | 1,015075125 | 1,05 |

### Kebun: kohort (K-118 .. K-122, K-128, K-134, K-135)
| Kohort | Hamparan | Kepadatan | Populasi awal | Biaya awal | Mati/bln | Porsi bulan | Produktif | Kapital | Umur awal | Umur ekonomis | HK/ha/th | Harga bibit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| blok karet belum menghasilkan | hamparan karet | 500 | 145.000 | 9.000.000.000 | 0,1% | 0,5 | 0 | 1 | 900 | 9125 | 40 | 18.000 |
| blok karet menghasilkan | hamparan karet | 450 | 520.000 | 36.000.000.000 | 0,04% | 0 | 1 | 0 | 4380 | 9125 | 100 | 0 |
| petak tebu tanaman pertama | hamparan tebu | 1 | 0 | 0 | 0,2% | 0,5 | 0 | 1 | 0 | 365 | 120 | 16.000.000 |
| petak tebu keprasan | hamparan tebu | 1 | 400 | 9.600.000.000 | 0,1% | 0 | 0 | 1 | 300 | 365 | 70 | 0 |
| blok kakao menghasilkan | hamparan kakao | 1000 | 240.000 | 10.000.000.000 | 0,08% | 0 | 1 | 0 | 3285 | 9125 | 120 | 0 |

Tanam/sisip: 20 ha karet belum menghasilkan di Februari (× 500 pokok), 120 ha tebu tanaman pertama di Januari. Target hasil per pokok per hari: karet 0,0166 / 0,013 / 0,0136 × 0,55 kg kering; kakao 0,075 / 0,052 / 0,046 buah × 0,11 kg basah. Pertambahan biomassa tebu (kg/ha/hari): tanaman pertama 150 / 200 / 230, keprasan 110 / 100 / 90 (biomassa awal keprasan 82.000 kg/ha). Jam per HK 7.

| Hamparan | Hanca | Populasi per hanca | Pekerja per hanca | Jam/orang/hari | Borongan rawat Rp/pop-hari | Premi Rp/kg |
|---|---|---|---|---|---|---|
| hamparan karet | 400 | 1700 | 1,15 | 7 | 1,5 | 800 |
| hamparan tebu | 60 | 12 | 2,5 | 7 | 2000 | 5 |
| hamparan kakao | 50 | 5000 | 2 | 7 | 2 | 600 |

Utilisasi normal kebun 85%. Pupuk Rp9.500 (Maret Rp9.800), pestisida Rp90.000 per kg, hari stok 30; selisih pakai pupuk 2%. Harga jual luar: karet 20.500 / 20.800 / 21.000, tebu 600, kakao 23.000 per kg; potongan 1% untuk karet dan kakao di pembeli luar. Hari stok hasil: karet 3, tebu 0,5, kakao 0,5; susut 0,5%, 3%, 1%. Porsi kanal kebun diisi per bulan (dengan desimal panjang) dan dipakai apa adanya.

### Pabrik (K-10 .. K-38)
| Produk | Kanal | Volume Jan / Feb / Mar (kg) | Harga | Potongan mutu | Klaim | Retur |
|---|---|---|---|---|---|---|
| karet remah | pembeli domestik | 40.000 / 25.000 / 38.000 | 28.800 | 1% | 0% | 0,2% |
| karet remah | pembeli ekspor | 200.000 / 120.000 / 185.000 | 29.500 | 0,5% | 0,3% | 0% |
| gula kristal | pembeli domestik | 720.000 / 400.000 / 750.000 | 13.800 | 1% | 0% | 0,2% |
| biji kakao kering | pembeli domestik | 8.000 / 5.000 / 7.000 | 80.000 | 1% | 0% | 0,2% |
| biji kakao kering | pembeli ekspor | 25.000 / 14.000 / 18.000 | 84.000 | 0,5% | 0,4% | 0% |

| Produk | Rute dan rendemen | Hari stok jadi | Susut gudang | Hari WIP | Luas |
|---|---|---|---|---|---|
| karet remah | penggilingan dan pencucian karet (97%) → pengeringan karet (98,5%) → pengepresan dan kemas karet (99,8%) | 15 | 0,1% | 1 | 1500 |
| gula kristal | penggilingan tebu dan ekstraksi nira (64%) → pemurnian dan kristalisasi gula (11,7%) | 5 | 0,2% | 0,5 | 4000 |
| biji kakao kering | fermentasi kakao (82%) → pengeringan kakao (47%) | 20 | 0,3% | 5 | 800 |

Porsi pabrik 0,38; utilisasi normal pabrik 80%; tarif jam harian Rp21.000 (tahap JAM: pengepresan dan kemas karet, fermentasi kakao). Pool dasar pabrik per bulan: listrik 120 jt, air 40 jt, pemeliharaan mesin 150 jt, bangunan 20 jt, rumah tangga 25 jt, mutu 30 jt, asuransi 25 jt; tarif per jam mesin: listrik 50.000, air 15.000, pemeliharaan mesin 40.000. Pool dasar kebun: listrik 25 jt, jalan 60 jt, hama 15 jt, rumah tangga 45 jt, laboratorium 12 jt, asuransi 20 jt; tarif per populasi-hari: listrik 0,02, hama 0,01.

## 3. Langkah hitung per bulan
### 3.1 Januari 2027 (31 hari, 25 hari kerja)

**Kebun: populasi, populasi-hari, hasil (K-118a .. K-122)**
| Kohort | Awal | Masuk | Mati | Tebang | Akhir | Populasi-hari | Umur | Bobot | Kg tebang | Hasil berulang (kg) |
|---|---|---|---|---|---|---|---|---|---|---|
| blok karet belum menghasilkan | 145.000,00 | 0,00 | 145.000,00 × 0,1% = 145,00 | 0,00 | 144.855,00 | (145.000,00 + -145,00 × 0,5) × 31 = 4.492.752,50 | 931 | 0,00 | 0,00 | 0,00 |
| blok karet menghasilkan | 520.000,00 | 0,00 | 520.000,00 × 0,04% = 208,00 | 0,00 | 519.792,00 | (520.000,00 + -208,00 × 0) × 31 = 16.120.000,00 | 4411 | 0,00 | 0,00 | 147.175,60 |
| petak tebu tanaman pertama | 0,00 | 120,00 | 120,00 × 0,2% = 0,24 | 0,00 | 119,76 | (0,00 + 119,76 × 0,5) × 31 = 1.856,28 | 15,5 | 2.325,00 | 0,00 | 0,00 |
| petak tebu keprasan | 400,00 | 0,00 | 400,00 × 0,1% = 0,40 | 67,93 | 331,67 | (400,00 + -68,33 × 0) × 31 = 12.400,00 | 331 | 85.410,00 | 5.802.072,12 | 0,00 |
| blok kakao menghasilkan | 240.000,00 | 0,00 | 240.000,00 × 0,08% = 192,00 | 0,00 | 239.808,00 | (240.000,00 + -192,00 × 0) × 31 = 7.440.000,00 | 3316 | 0,00 | 0,00 | 61.380,00 |

| Hamparan | Kapasitas pop-hari | Pop-hari terisi | Jam dibutuhkan | Jam tersedia | Jam kurang | Hasil rata per pop-hari | Tarif borongan + premi |
|---|---|---|---|---|---|---|---|
| hamparan karet | 21.080.000,00 | 20.612.752,50 | 74.170,69 | 460,00 × 7 × 25 = 80.500,00 | 0,00 | 0,00714003 | 7,212021 |
| hamparan tebu | 22.320,00 | 14.256,28 | 20.524,93 | 150,00 × 7 × 25 = 26.250,00 | 0,00 | 406,9835974 | 4034,917987 |
| hamparan kakao | 7.750.000,00 | 7.440.000,00 | 16.800,00 | 100,00 × 7 × 25 = 17.500,00 | 0,00 | 0,00825 | 6,95 |

Utilisasi rata-rata = 28.067.008,78 ÷ 28.852.320,00 = 97,2782%; faktor serap kebun = min(1; 0,972782 ÷ 0,85) = 1. Upah harian dan borongan kebun = (0,00 × 21.000 + 257.890.529,35) × 1,05 = **270.785.055,82**.

**Pabrik: produksi, rute, jam (K-20 .. K-23)**
| Produk | Stok awal | Jual | Target stok | Susut gudang | Produksi | Input produksi (kg masuk tahap 1) |
|---|---|---|---|---|---|---|
| karet remah | 120.000,00 | 240.000,00 | 145.000,00 × 15 ÷ 31 = 70.161,29 | 120,00 | 190.281,29 | 199.552,69 |
| gula kristal | 150.000,00 | 720.000,00 | 400.000,00 × 5 ÷ 31 = 64.516,13 | 300,00 | 634.816,13 | 8.477.779,50 |
| biji kakao kering | 20.000,00 | 33.000,00 | 19.000,00 × 20 ÷ 31 = 12.258,06 | 60,00 | 25.318,06 | 65.692,95 |

| Tahap | Kg masuk (semua produk) | Jam mesin | Jam tersedia | Utilisasi | Jam orang |
|---|---|---|---|---|---|
| penggilingan dan pencucian karet | 199.552,69 | 159,64 | 337,50 | 47,3014% | 239,46 |
| pengeringan karet | 193.566,11 | 212,92 | 345,00 | 61,7167% | 116,14 |
| pengepresan dan kemas karet | 190.662,62 | 133,46 | 356,25 | 37,4635% | 152,53 |
| penggilingan tebu dan ekstraksi nira | 8.477.779,50 | 425,58 | 528,00 | 80,6031% | 508,67 |
| pemurnian dan kristalisasi gula | 5.425.778,88 | 379,80 | 540,00 | 70,3342% | 542,58 |
| fermentasi kakao | 65.692,95 | 91,97 | 178,12 | 51,6324% | 262,77 |
| pengeringan kakao | 53.868,22 | 242,41 | 356,25 | 68,0441% | 161,60 |

Tahap penentu: penggilingan tebu dan ekstraksi nira (80,6031%); faktor serap pabrik = min(1; 0,806031 ÷ 0,8) = 1. Upah harian pabrik = jam orang tahap JAM 415,30 × 21.000 × 1,05 = **9.157.407,09**.

**Biaya SDM (K-51 .. K-58)**
| Kelompok | Dasar upah | Gaji | Upah harian/borongan | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 3.307.500,00 | 3.019.747.500,00 | 279.942.462,91 | 228.768.750,00 | 228.768.750,00 | 281.111.040,00 | 4.038.338.502,91 | 532.208.058,53 | 90.680.980,65 |
| TIDAK_LANGSUNG | 3.990.000,00 | 188.527.500,00 | 0,00 | 14.962.500,00 | 14.962.500,00 | 18.385.920,00 | 236.838.420,00 | 30.407.661,29 | 5.930.941,94 |
| STAF_PABRIK | 9.450.000,00 | 283.500.000,00 | 0,00 | 23.625.000,00 | 23.625.000,00 | 29.030.400,00 | 359.780.400,00 | 45.725.806,45 | 9.364.645,16 |
| JUAL | 8.400.000,00 | 67.200.000,00 | 0,00 | 5.600.000,00 | 5.600.000,00 | 6.881.280,00 | 85.281.280,00 | 10.838.709,68 | 2.219.767,74 |
| UMUM | 12.600.000,00 | 226.800.000,00 | 0,00 | 18.900.000,00 | 18.900.000,00 | 21.856.320,00 | 286.456.320,00 | 36.580.645,16 | 7.050.425,81 |

Penyusutan PABRIK (register + hak guna) = 458.333.333,33; bagian kebun × 0,62 = 284.166.666,67, bagian pabrik × 0,38 = 174.166.666,67.

**Kebun: bahan (K-124 .. K-127)**
| Bahan | Stok awal | Pakai | Pakai bulan berikut | Target | Dibeli | Harga | Nilai beli | Rata-rata | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| pupuk | 60.000,00 | 111.504,87 | 112.233,45 | 108.613,01 | 160.117,88 | 9.500,00 | 1.521.119.893,68 | 9.500,00 | 1.031.823.628,68 |
| pestisida dan herbisida | 3.000,00 | 2.468,91 | 2.485,56 | 2.405,38 | 1.874,28 | 90.000,00 | 168.685.579,32 | 90.000,00 | 216.484.091,82 |

**Kebun: pool overhead (K-129 .. K-132)**
| Pool | Nilai pool (dasar) | Variabel | Tetap | Tetap terserap | Basis |
|---|---|---|---|---|---|
| SDM tidak langsung kebun | 146.839.820,40 | 29.367.964,08 | 117.471.856,32 | 117.471.856,32 | jo |
| staf kebun | 223.063.848,00 | 0,00 | 223.063.848,00 | 223.063.848,00 | jo |
| penyusutan kebun | 284.166.666,67 | 0,00 | 284.166.666,67 | 284.166.666,67 | luas |
| listrik dan air kebun | 25.125.000,00 | 12.562.500,00 | 12.562.500,00 | 12.562.500,00 | eh |
| pemeliharaan jalan dan saluran | 60.300.000,00 | 0,00 | 60.300.000,00 | 60.300.000,00 | luas |
| pengendalian hama dan limbah | 15.075.000,00 | 6.030.000,00 | 9.045.000,00 | 9.045.000,00 | eh |
| rumah tangga dan keamanan kebun | 45.225.000,00 | 0,00 | 45.225.000,00 | 45.225.000,00 | jo |
| laboratorium tanah dan daun | 12.060.000,00 | 0,00 | 12.060.000,00 | 12.060.000,00 | keluaran |
| asuransi tanaman | 20.100.000,00 | 0,00 | 20.100.000,00 | 20.100.000,00 | eh |

Bagian mengikuti kegiatan: listrik 0,02 × 28.067.008,78 × 1,005 = 564.146,88; hama 0,01 × 28.067.008,78 × 1,005 = 282.073,44. Beban kapasitas menganggur kebun = 0,00. Upah langsung kebun = SDM LANGSUNG 4.038.338.502,91 × 0,62 = 2.503.769.871,80, dibagi menurut jam orang.

**Kebun: biaya kohort dan aset biologis (K-133 .. K-135)**
| Kohort | Bahan | Upah langsung | Overhead | Biaya kohort | Dikapitalisasi | Bibit | Biaya tersedia | Biaya per populasi | Kematian | Ditebang | Porsi amortisasi | Amortisasi | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| blok karet belum menghasilkan | 126.231.852,50 | 151.877.754,71 | 80.493.600,77 | 358.603.207,98 | 358.603.207,98 | 0,00 | 9.000.000.000,00 + 0,00 + 358.603.207,98 = 9.358.603.207,98 | ÷ 145.000,00 = 64542,0911 | 9.358.603,21 | 0,00 | 0 × 31 ÷ 8225 | 0,00 | 9.349.244.604,77 |
| blok karet menghasilkan | 581.880.000,00 | 1.513.715.333,72 | 468.487.116,78 | 2.564.082.450,50 | 0,00 | 0,00 | 36.000.000.000,00 + 0,00 + 0,00 = 36.000.000.000,00 | ÷ 520.000,00 = 69230,7692 | 14.400.000,00 | 0,00 | 1 × 31 ÷ 4745 | 235.100.864,07 | 35.750.499.135,93 |
| petak tebu tanaman pertama | 51.945.900,00 | 94.127.477,04 | 33.820.207,61 | 179.893.584,64 | 179.893.584,64 | 1.920.000.000,00 | 0,00 + 1.920.000.000,00 + 179.893.584,64 = 2.099.893.584,64 | ÷ 120,00 = 17499113,2053 | 4.199.787,17 | 0,00 | 0 × 31 ÷ 380,5 | 0,00 | 2.095.693.797,47 |
| petak tebu keprasan | 276.400.000,00 | 366.784.869,32 | 133.180.993,11 | 776.365.862,44 | 776.365.862,44 | 0,00 | 9.600.000.000,00 + 0,00 + 776.365.862,44 = 10.376.365.862,44 | ÷ 400,00 = 25940914,6561 | 10.376.365,86 | 1.762.218.214,42 | 0 × 31 ÷ 65 | 0,00 | 8.603.771.282,16 |
| blok kakao menghasilkan | 245.040.000,00 | 377.264.437,02 | 116.819.637,11 | 739.124.074,13 | 0,00 | 0,00 | 10.000.000.000,00 + 0,00 + 0,00 = 10.000.000.000,00 | ÷ 240.000,00 = 41666,6667 | 8.000.000,00 | 0,00 | 1 × 31 ÷ 5840 | 53.039.726,03 | 9.938.960.273,97 |

**Kebun: persediaan hasil dan pendapatan (K-136a, K-136b, K-110 .. K-113)**
| Produk | Stok awal kg | Saldo awal | Hasil masuk kg | Biaya masuk | Harga pokok per kg | Target | Susut kg | Volume jual | Beban pokok | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| karet kering kebun | 15.000,00 | 135.000.000,00 | 147.175,60 | 2.799.183.314,57 | (135.000.000,00 + 2.799.183.314,57) ÷ (15.000,00 + 147.175,60) = 18.092,63 | 14.242,80 | 75,00 | 147.857,80 | 2.675.136.640,09 | 257.689.727,14 |
| tebu tebang kebun | 80.000,00 | 26.400.000,00 | 5.802.072,12 | 1.762.218.214,42 | (26.400.000,00 + 1.762.218.214,42) ÷ (80.000,00 + 5.802.072,12) = 304,08 | 93.581,81 | 2.400,00 | 5.786.090,31 | 1.759.432.103,26 | 28.456.320,09 |
| biji kakao basah kebun | 1.500,00 | 18.000.000,00 | 61.380,00 | 792.163.800,16 | (18.000.000,00 + 792.163.800,16) ÷ (1.500,00 + 61.380,00) = 12.884,28 | 990,00 | 15,00 | 61.875,00 | 797.215.094,38 | 12.755.441,51 |

| Produk | Kanal | Kg | Harga | Kotor | Potongan | Neto |
|---|---|---|---|---|---|---|
| karet kering kebun | pabrik pengolahan sendiri | 131.109,47 | 18.092,63 | 2.372.115.219,33 | 0,00 | 2.372.115.219,33 |
| karet kering kebun | pembeli luar | 16.748,33 | 20.500,00 | 343.340.836,90 | 3.433.408,37 | 339.907.428,53 |
| tebu tebang kebun | pabrik pengolahan sendiri | 5.374.912,20 | 304,08 | 1.634.401.223,27 | 0,00 | 1.634.401.223,27 |
| tebu tebang kebun | pembeli luar | 411.178,11 | 600,00 | 246.706.864,80 | 0,00 | 246.706.864,80 |
| biji kakao basah kebun | pabrik pengolahan sendiri | 52.554,36 | 12.884,28 | 677.125.360,68 | 0,00 | 677.125.360,68 |
| biji kakao basah kebun | pembeli luar | 9.320,64 | 23.000,00 | 214.374.644,27 | 2.143.746,44 | 212.230.897,83 |

**Pabrik: bahan (K-24 .. K-27)**
| Bahan | Stok awal | Pakai | Target | Dibeli | Harga | Nilai beli | Rata-rata | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| karet kebun sendiri | 8.000,00 | 132.902,09 | 6.207,38 | 131.109,47 | 18.092,63 | 2.372.115.219,33 | 17.569,73 | 109.061.903,30 |
| karet petani | 30.000,00 | 66.650,60 | 17.359,61 | 54.010,21 | 20.222,05 | 1.092.196.945,76 | 20.214,17 | 350.910.207,33 |
| tebu kebun sendiri | 0,00 | 5.374.912,20 | 0,00 | 5.374.912,20 | 304,08 | 1.634.401.223,27 | 304,08 | 0,00 |
| tebu rakyat | 70.000,00 | 3.102.867,30 | 35.196,19 | 3.068.063,49 | 632,59 | 1.940.814.746,82 | 631,86 | 22.239.042,90 |
| biji kakao basah kebun sendiri | 0,00 | 52.554,36 | 0,00 | 52.554,36 | 12.884,28 | 677.125.360,68 | 12.884,28 | 0,00 |
| biji kakao basah petani | 1.000,00 | 13.138,59 | 2.004,29 | 14.142,88 | 21.938,78 | 310.277.477,01 | 21.942,82 | 43.979.761,52 |
| jasa tebang dan angkut tebu | 0,00 | 5.374.912,20 | 0,00 | 5.374.912,20 | 95,00 | 510.616.659,34 | 95,00 | 0,00 |
| bahan penolong olah | 20.000,00 | 13.920,68 | 10.228,98 | 4.149,67 | 4.200,00 | 17.428.600,11 | 4.200,00 | 42.961.728,93 |
| kemasan dan karung | 15.000,00 | 18.728,89 | 14.997,60 | 18.726,49 | 7.500,00 | 140.448.655,30 | 7.500,00 | 112.481.972,19 |

Harga tebu rakyat = 0,66 × rendemen gula (0,07488) × 12.800; karet petani = 10.200 ÷ 0,52 ÷ 0,97; kakao petani = 21.500 ÷ 0,98. Harga bahan kebun sendiri = harga pokok per kg hasil kebun bulan itu.

**Pabrik: produk ikutan (K-23a, K-23b, K-15)**
| Jenis | Stok awal | Terbentuk | NRV | Nilai masuk | Target | Terjual | Rata-rata | Beban pokok | Pendapatan | Beban olah dan jual | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| tetes tebu | 200.000,00 | 379.804,52 | 1.710,00 | 649.465.732,01 | 135.930,12 | 443.874,40 | 1.672,06 | 742.182.933,74 | 798.973.921,40 | 39.948.696,07 | 227.282.798,27 |
| ampas dan blotong | 300.000,00 | 3.011.307,28 | 54,00 | 162.610.593,05 | 215.546,33 | 3.095.760,94 | 53,64 | 166.049.203,82 | 185.745.656,65 | 18.574.565,67 | 11.561.389,23 |

**Pabrik: pool overhead (K-29 .. K-32)**
| Pool | Nilai pool (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 89.998.599,60 | 17.999.719,92 | 71.998.879,68 | 71.998.879,68 | 0,00 |
| staf pabrik | 136.716.552,00 | 0,00 | 136.716.552,00 | 136.716.552,00 | 0,00 |
| penyusutan pabrik | 174.166.666,67 | 0,00 | 174.166.666,67 | 174.166.666,67 | 0,00 |
| listrik pabrik | 120.600.000,00 | 72.360.000,00 | 48.240.000,00 | 48.240.000,00 | 82.701.193,12 |
| air dan utilitas | 40.200.000,00 | 20.100.000,00 | 20.100.000,00 | 20.100.000,00 | 24.810.357,94 |
| pemeliharaan mesin | 150.750.000,00 | 60.300.000,00 | 90.450.000,00 | 90.450.000,00 | 66.160.954,50 |
| pemeliharaan bangunan | 20.100.000,00 | 0,00 | 20.100.000,00 | 20.100.000,00 | 0,00 |
| rumah tangga pabrik | 25.125.000,00 | 0,00 | 25.125.000,00 | 25.125.000,00 | 0,00 |
| mutu dan laboratorium | 30.150.000,00 | 9.045.000,00 | 21.105.000,00 | 21.105.000,00 | 0,00 |
| asuransi pabrik | 25.125.000,00 | 0,00 | 25.125.000,00 | 25.125.000,00 | 0,00 |

Beban kapasitas menganggur pabrik = jumlah tetap × (1 − 1) = **0,00**. Upah langsung pabrik = 4.038.338.502,91 × 0,38 = 1.534.568.631,11.

**Pabrik: biaya produksi dan barang jadi (K-33 .. K-35)**
| Produk | Bahan | Upah langsung | Energi | Overhead | Kredit ikutan | Biaya produksi | WIP awal → akhir | Biaya selesai | Biaya per kg | Beban pokok | Susut gudang | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| karet remah | 3.727.639.369,83 | 393.075.394,47 | 154.023.358,23 | 286.505.914,39 | 0,00 | 4.561.244.036,92 | 200.000.000,00 → 147.136.904,42 | 4.614.107.132,50 | (2.520.000.000,00 + 4.614.107.132,50) ÷ (120.000,00 + 190.281,29) = 22.992,39 | 5.518.172.591,14 | 2.759.086,30 | 1.613.175.455,07 |
| gula kristal | 4.256.159.276,02 | 813.209.185,86 | 421.407.528,99 | 503.700.121,43 | 812.076.325,06 | 5.182.399.787,24 | 150.000.000,00 → 83.587.093,34 | 5.248.812.693,90 | (1.425.000.000,00 + 5.248.812.693,90) ÷ (150.000,00 + 634.816,13) = 8.503,66 | 6.122.638.108,28 | 2.551.099,21 | 548.623.486,40 |
| biji kakao kering | 968.491.625,60 | 328.284.050,77 | 45.900.071,05 | 196.398.288,01 | 0,00 | 1.539.074.035,42 | 300.000.000,00 → 248.237.747,65 | 1.590.836.287,78 | (1.040.000.000,00 + 1.590.836.287,78) ÷ (20.000,00 + 25.318,06) = 58.052,71 | 1.915.739.306,69 | 3.483.162,38 | 711.613.818,71 |

| Produk | Kanal | Kg | Kotor | Potongan mutu | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|---|
| karet remah | pembeli domestik | 40.000 | 1.152.000.000,00 | 11.520.000,00 | 0,00 | 2.280.960,00 | 1.138.199.040,00 |
| karet remah | pembeli ekspor | 200.000 | 5.900.000.000,00 | 29.500.000,00 | 17.700.000,00 | 0,00 | 5.852.800.000,00 |
| gula kristal | pembeli domestik | 720.000 | 9.936.000.000,00 | 99.360.000,00 | 0,00 | 19.673.280,00 | 9.816.966.720,00 |
| biji kakao kering | pembeli domestik | 8.000 | 640.000.000,00 | 6.400.000,00 | 0,00 | 1.267.200,00 | 632.332.800,00 |
| biji kakao kering | pembeli ekspor | 25.000 | 2.100.000.000,00 | 10.500.000,00 | 8.400.000,00 | 0,00 | 2.081.100.000,00 |

**Laba rugi (K-100, K-142)**
| Pos | Aritmetika | Nilai |
|---|---|---|
| Pendapatan bersih | neto kanal 25.003.885.554,45 + produk ikutan 984.719.578,05 − internal 4.683.641.803,28 | 21.304.963.329,21 |
| Beban pokok | pabrik (13.556.550.006,11 + susut gudang 8.793.347,88 + menganggur 0,00 + ikutan 908.232.137,56) + kebun (5.231.783.837,73 + menganggur 0,00 + kematian 46.334.756,24 + susut 2.280.002,67) − internal 4.683.641.803,28 | 15.070.332.284,91 |
| Beban penjualan | kirim 293.250.000,00 + komisi 39.669.500,00 + promosi 15.075.000,00 + listing 10.000.000,00 + SDM JUAL 85.281.280,00 + penyusutan 16.875.000,00 + kerugian piutang -7.377.954,45 + olah ikutan 58.523.261,74 | 511.296.087,28 |
| Beban umum | beban tunai 96.480.000,00 + SDM UMUM 286.456.320,00 + penyusutan 8.333.333,33 + imbalan 40.000.000,00 + amortisasi dibayar di muka 30.000.000,00 | 461.269.653,33 |
| Lain-lain | laba pelepasan 0,00 + lain-lain 0,00 | 0,00 |
| Laba usaha | pendapatan − beban pokok − beban penjualan − beban umum + lain-lain | 5.262.065.303,69 |
| Penyusutan total | register 483.541.666,67 + hak guna 0,00 | 483.541.666,67 |
| Beban keuangan | bunga pinjaman 206.250.000,00 + bunga sewa 0,00 − pendapatan bunga 4.000.000,00 | 202.250.000,00 |
| Laba sebelum pajak |  | 5.059.815.303,69 |
| PPh badan | max(0; 5.079.815.303,69) × 22% = 1.117.559.366,81 − PPh kumulatif bulan lalu | 1.117.559.366,81 |
| Laba bersih |  | 3.942.255.936,88 |

**Pajak, modal kerja, kas, neraca (K-80 .. K-103)**
| Pos | Aritmetika | Nilai |
|---|---|---|
| PPN keluaran | (domestik 11.587.498.560,00 + pembeli luar 798.845.191,16 + ikutan 984.719.578,05) × 11% | 1.470.816.966,21 |
| Pembelian bersih | pabrik 8.695.424.887,62 + kebun 1.689.805.473,00 + bibit 1.920.000.000,00 − internal 4.683.641.803,28 | 7.621.588.557,34 |
| Dasar non-bahan | beban tunai 96.480.000,00 + overhead pabrik 585.722.505,56 + energi 621.330.958,27 + overhead kebun 178.731.220,31 + kirim + promosi + listing + olah ikutan | 1.859.112.945,88 |
| PPN masukan | (7.621.588.557,34 + 1.859.112.945,88 + capex 450.000.000,00) × 11% × 35% | 382.332.007,87 |
| Saldo PPN | 600.000.000,00 + 1.470.816.966,21 − 382.332.007,87 − setoran 600.000.000,00 | 1.088.484.958,34 |
| Utang PPh | 0,00 + 1.117.559.366,81 − PPh 25 350.000.000,00 | 767.559.366,81 |
| Piutang | pembeli domestik 5.808.700.891,05 + pembeli ekspor 7.677.967.741,94 + pabrik pengolahan sendiri 0,00 + pembeli luar 200.226.681,79 | 13.686.895.314,77 |
| Utang usaha | 7.621.588.557,34 × 1,0385 × 7 ÷ 31 | 1.787.262.516,70 |
| Utang lain-lain | 1.859.112.945,88 × 1,0385 × 20 ÷ 31 | 1.245.605.673,74 |
| Akrual | (96.480.000,00 + 1.385.784.684,14) × 5 ÷ 31 | 239.074.949,06 |
| Persediaan | bahan pabrik 681.634.616,18 + WIP 478.961.745,41 + jadi 2.873.412.760,19 + ikutan 238.844.187,50 + bahan kebun 1.248.307.720,50 + hasil kebun 298.901.488,74 | 5.820.062.518,51 |
| Aset biologis |  | 65.738.169.094,31 |
| Aset modal kerja | piutang − cadangan + persediaan + aset biologis + dibayar di muka | 85.493.004.882,03 |
| Liabilitas modal kerja | utang usaha + lain + akrual + THR + gaji + BPJS + bonus + imbalan + PPh + PPN | 11.199.707.607,04 |
| Arus kas operasi | 3.942.255.936,88 + 483.541.666,67 − (0,00) − (85.493.004.882,03 − 85.858.400.000,00) + (11.199.707.607,04 − 11.528.500.000,00) | 4.462.400.328,56 |
| Arus kas investasi | hasil jual 0,00 − capex 450.000.000,00 | -450.000.000,00 |
| Pendanaan sebelum rekening koran | − angsuran 400.000.000,00 − pokok sewa 0,00 − dividen 0,00 | -400.000.000,00 |
| Rekening koran | kas sebelum revolver 9.612.400.328,56, kas minimum 4.000.000.000 | -3.000.000.000,00 |
| Kas akhir | 6.000.000.000,00 + 4.462.400.328,56 + -450.000.000,00 + -3.400.000.000,00 (kas metode langsung 6.612.400.328,56) | 6.612.400.328,56 |
| Jumlah aset | kas + modal kerja + aset tetap neto 36.746.458.333,33 + AdP 450.000.000,00 + hak guna 0,00 | 129.301.863.543,92 |
| Jumlah liabilitas | modal kerja + pinjaman 19.600.000.000,00 + liabilitas sewa 0,00 | 30.799.707.607,04 |
| Ekuitas | modal + saldo laba 38.502.155.936,88 | 98.502.155.936,88 |

### 3.2 Februari 2027 (28 hari, 23 hari kerja)

**Kebun: populasi, populasi-hari, hasil (K-118a .. K-122)**
| Kohort | Awal | Masuk | Mati | Tebang | Akhir | Populasi-hari | Umur | Bobot | Kg tebang | Hasil berulang (kg) |
|---|---|---|---|---|---|---|---|---|---|---|
| blok karet belum menghasilkan | 144.855,00 | 10.000,00 | 154.855,00 × 0,1% = 154,85 | 0,00 | 154.700,14 | (144.855,00 + 9.845,15 × 0,5) × 28 = 4.193.772,03 | 134 | 0,00 | 0,00 | 0,00 |
| blok karet menghasilkan | 519.792,00 | 0,00 | 519.792,00 × 0,04% = 207,92 | 0,00 | 519.584,08 | (519.792,00 + -207,92 × 0) × 28 = 14.554.176,00 | 4439 | 0,00 | 0,00 | 104.062,36 |
| petak tebu tanaman pertama | 119,76 | 0,00 | 119,76 × 0,2% = 0,24 | 0,00 | 119,52 | (119,76 + -0,24 × 0,5) × 28 = 3.349,93 | 43,5 | 7.925,00 | 0,00 | 0,00 |
| petak tebu keprasan | 331,67 | 0,00 | 331,67 × 0,1% = 0,33 | 49,70 | 281,64 | (331,67 + -50,03 × 0) × 28 = 9.286,70 | 359 | 88.210,00 | 4.384.076,68 | 0,00 |
| blok kakao menghasilkan | 239.808,00 | 0,00 | 239.808,00 × 0,08% = 191,85 | 0,00 | 239.616,15 | (239.808,00 + -191,85 × 0) × 28 = 6.714.624,00 | 3344 | 0,00 | 0,00 | 38.407,65 |

| Hamparan | Kapasitas pop-hari | Pop-hari terisi | Jam dibutuhkan | Jam tersedia | Jam kurang | Hasil rata per pop-hari | Tarif borongan + premi |
|---|---|---|---|---|---|---|---|
| hamparan karet | 19.040.000,00 | 18.747.948,03 | 74.370,06 | 460,00 × 7 × 23 = 74.060,00 | 310,06 | 0,0055506 | 5,94048 |
| hamparan tebu | 20.160,00 | 12.636,63 | 21.917,93 | 150,00 × 7 × 23 = 24.150,00 | 0,00 | 346,93398691 | 3734,669935 |
| hamparan kakao | 7.000.000,00 | 6.714.624,00 | 16.786,56 | 100,00 × 7 × 23 = 16.100,00 | 686,56 | 0,00572 | 5,432 |

Utilisasi rata-rata = 25.475.208,66 ÷ 26.060.160,00 = 97,7554%; faktor serap kebun = min(1; 0,977554 ÷ 0,85) = 1. Upah harian dan borongan kebun = (996,62 × 21.000 + 195.039.291,16) × 1,05 = **226.766.825,82**.

**Pabrik: produksi, rute, jam (K-20 .. K-23)**
| Produk | Stok awal | Jual | Target stok | Susut gudang | Produksi | Input produksi (kg masuk tahap 1) |
|---|---|---|---|---|---|---|
| karet remah | 70.161,29 | 145.000,00 | 223.000,00 × 15 ÷ 28 = 119.464,29 | 70,16 | 194.373,16 | 203.843,93 |
| gula kristal | 64.516,13 | 400.000,00 | 750.000,00 × 5 ÷ 28 = 133.928,57 | 129,03 | 469.541,47 | 6.270.585,93 |
| biji kakao kering | 12.258,06 | 19.000,00 | 25.000,00 × 20 ÷ 28 = 17.857,14 | 36,77 | 24.635,85 | 63.922,81 |

| Tahap | Kg masuk (semua produk) | Jam mesin | Jam tersedia | Utilisasi | Jam orang |
|---|---|---|---|---|---|
| penggilingan dan pencucian karet | 203.843,93 | 163,08 | 310,50 | 52,5202% | 244,61 |
| pengeringan karet | 197.728,61 | 217,50 | 317,40 | 68,526% | 118,64 |
| pengepresan dan kemas karet | 194.762,68 | 136,33 | 327,75 | 41,5969% | 155,81 |
| penggilingan tebu dan ekstraksi nira | 6.270.585,93 | 314,78 | 485,76 | 64,8023% | 376,24 |
| pemurnian dan kristalisasi gula | 4.013.175,00 | 280,92 | 496,80 | 56,5463% | 401,32 |
| fermentasi kakao | 63.922,81 | 89,49 | 163,88 | 54,6099% | 255,69 |
| pengeringan kakao | 52.416,71 | 235,88 | 327,75 | 71,968% | 157,25 |

Tahap penentu: pengeringan kakao (71,968%); faktor serap pabrik = min(1; 0,71968 ÷ 0,8) = 0,8996. Upah harian pabrik = jam orang tahap JAM 411,50 × 21.000 × 1,05 = **9.073.605,91**.

**Biaya SDM (K-51 .. K-58)**
| Kelompok | Dasar upah | Gaji | Upah harian/borongan | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 3.307.500,00 | 3.019.747.500,00 | 235.840.431,73 | 228.768.750,00 | 228.768.750,00 | 281.111.040,00 | 3.994.236.471,73 | 581.354.987,81 | 100.396.800,00 |
| TIDAK_LANGSUNG | 3.990.000,00 | 188.527.500,00 | 0,00 | 14.962.500,00 | 14.962.500,00 | 18.385.920,00 | 236.838.420,00 | 33.665.625,00 | 6.566.400,00 |
| STAF_PABRIK | 9.450.000,00 | 283.500.000,00 | 0,00 | 23.625.000,00 | 23.625.000,00 | 29.030.400,00 | 359.780.400,00 | 50.625.000,00 | 10.368.000,00 |
| JUAL | 8.400.000,00 | 67.200.000,00 | 0,00 | 5.600.000,00 | 5.600.000,00 | 6.881.280,00 | 85.281.280,00 | 12.000.000,00 | 2.457.600,00 |
| UMUM | 12.600.000,00 | 226.800.000,00 | 0,00 | 18.900.000,00 | 18.900.000,00 | 21.856.320,00 | 286.456.320,00 | 40.500.000,00 | 7.805.828,57 |

Penyusutan PABRIK (register + hak guna) = 546.605.162,57; bagian kebun × 0,62 = 338.895.200,79, bagian pabrik × 0,38 = 207.709.961,78.

**Kebun: bahan (K-124 .. K-127)**
| Bahan | Stok awal | Pakai | Pakai bulan berikut | Target | Dibeli | Harga | Nilai beli | Rata-rata | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| pupuk | 108.613,01 | 112.233,45 | 109.106,15 | 116.899,44 | 120.519,88 | 9.500,00 | 1.144.938.826,76 | 9.500,00 | 1.110.544.705,80 |
| pestisida dan herbisida | 2.405,38 | 2.485,56 | 2.471,35 | 2.647,87 | 2.728,05 | 90.000,00 | 245.524.855,55 | 90.000,00 | 238.308.719,15 |

**Kebun: pool overhead (K-129 .. K-132)**
| Pool | Nilai pool (dasar) | Variabel | Tetap | Tetap terserap | Basis |
|---|---|---|---|---|---|
| SDM tidak langsung kebun | 146.839.820,40 | 29.367.964,08 | 117.471.856,32 | 117.471.856,32 | jo |
| staf kebun | 223.063.848,00 | 0,00 | 223.063.848,00 | 223.063.848,00 | jo |
| penyusutan kebun | 338.895.200,79 | 0,00 | 338.895.200,79 | 338.895.200,79 | luas |
| listrik dan air kebun | 25.250.625,00 | 12.625.312,50 | 12.625.312,50 | 12.625.312,50 | eh |
| pemeliharaan jalan dan saluran | 60.601.500,00 | 0,00 | 60.601.500,00 | 60.601.500,00 | luas |
| pengendalian hama dan limbah | 15.150.375,00 | 6.060.150,00 | 9.090.225,00 | 9.090.225,00 | eh |
| rumah tangga dan keamanan kebun | 45.451.125,00 | 0,00 | 45.451.125,00 | 45.451.125,00 | jo |
| laboratorium tanah dan daun | 12.120.300,00 | 0,00 | 12.120.300,00 | 12.120.300,00 | keluaran |
| asuransi tanaman | 20.200.500,00 | 0,00 | 20.200.500,00 | 20.200.500,00 | eh |

Bagian mengikuti kegiatan: listrik 0,02 × 25.475.208,66 × 1,010025 = 514.611,95; hama 0,01 × 25.475.208,66 × 1,010025 = 257.305,98. Beban kapasitas menganggur kebun = 0,00. Upah langsung kebun = SDM LANGSUNG 3.994.236.471,73 × 0,62 = 2.476.426.612,47, dibagi menurut jam orang.

**Kebun: biaya kohort dan aset biologis (K-133 .. K-135)**
| Kohort | Bahan | Upah langsung | Overhead | Biaya kohort | Dikapitalisasi | Bibit | Biaya tersedia | Biaya per populasi | Kematian | Ditebang | Porsi amortisasi | Amortisasi | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| blok karet belum menghasilkan | 130.456.265,65 | 153.078.485,87 | 91.603.113,00 | 375.137.864,52 | 375.137.864,52 | 180.000.000,00 | 9.349.244.604,77 + 180.000.000,00 + 375.137.864,52 = 9.904.382.469,29 | ÷ 154.855,00 = 63959,0744 | 9.904.382,47 | 0,00 | 0 × 28 ÷ 9019 | 0,00 | 9.894.478.086,83 |
| blok karet menghasilkan | 581.647.248,00 | 1.475.687.711,09 | 492.192.397,90 | 2.549.527.357,00 | 0,00 | 0,00 | 35.750.499.135,93 + 0,00 + 0,00 = 35.750.499.135,93 | ÷ 519.792,00 = 68778,4713 | 14.300.199,65 | 0,00 | 1 × 28 ÷ 4714 | 212.264.227,88 | 35.523.934.708,40 |
| petak tebu tanaman pertama | 103.787.908,20 | 183.415.445,48 | 51.705.465,08 | 338.908.818,76 | 338.908.818,76 | 0,00 | 2.095.693.797,47 + 0,00 + 338.908.818,76 = 2.434.602.616,23 | ÷ 119,76 = 20329013,1616 | 4.869.205,23 | 0,00 | 0 × 28 ÷ 349,5 | 0,00 | 2.429.733.411,00 |
| petak tebu keprasan | 229.182.588,00 | 296.605.360,23 | 131.289.949,53 | 657.077.897,76 | 657.077.897,76 | 0,00 | 8.603.771.282,16 + 0,00 + 657.077.897,76 = 9.260.849.179,92 | ÷ 331,67 = 27922046,082 | 9.260.849,18 | 1.387.738.249,61 | 0 × 28 ÷ 34 | 0,00 | 7.863.850.081,13 |
| blok kakao menghasilkan | 244.843.968,00 | 367.639.609,80 | 121.554.286,61 | 734.037.864,41 | 0,00 | 0,00 | 9.938.960.273,97 + 0,00 + 0,00 = 9.938.960.273,97 | ÷ 239.808,00 = 41445,4909 | 7.951.168,22 | 0,00 | 1 × 28 ÷ 5809 | 47.868.523,84 | 9.883.140.581,92 |

**Kebun: persediaan hasil dan pendapatan (K-136a, K-136b, K-110 .. K-113)**
| Produk | Stok awal kg | Saldo awal | Hasil masuk kg | Biaya masuk | Harga pokok per kg | Target | Susut kg | Volume jual | Beban pokok | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| karet kering kebun | 14.242,80 | 257.689.727,14 | 104.062,36 | 2.761.791.584,87 | (257.689.727,14 + 2.761.791.584,87) ÷ (14.242,80 + 104.062,36) = 25.522,82 | 11.149,54 | 71,21 | 107.084,41 | 2.733.096.063,59 | 284.567.666,29 |
| tebu tebang kebun | 93.581,81 | 28.456.320,09 | 4.384.076,68 | 1.387.738.249,61 | (28.456.320,09 + 1.387.738.249,61) ÷ (93.581,81 + 4.384.076,68) = 316,28 | 78.287,08 | 2.807,45 | 4.396.563,95 | 1.390.545.975,82 | 24.760.651,78 |
| biji kakao basah kebun | 990,00 | 12.755.441,51 | 38.407,65 | 781.906.388,24 | (12.755.441,51 + 781.906.388,24) ÷ (990,00 + 38.407,65) = 20.170,29 | 685,85 | 9,90 | 38.701,90 | 780.628.335,94 | 13.833.807,99 |

| Produk | Kanal | Kg | Harga | Kotor | Potongan | Neto |
|---|---|---|---|---|---|---|
| karet kering kebun | pabrik pengolahan sendiri | 97.708,90 | 25.522,82 | 2.493.806.604,72 | 0,00 | 2.493.806.604,72 |
| karet kering kebun | pembeli luar | 9.375,51 | 20.800,00 | 195.010.608,68 | 1.950.106,09 | 193.060.502,59 |
| tebu tebang kebun | pabrik pengolahan sendiri | 4.088.422,03 | 316,28 | 1.293.086.798,40 | 0,00 | 1.293.086.798,40 |
| tebu tebang kebun | pembeli luar | 308.141,92 | 600,00 | 184.885.151,54 | 0,00 | 184.885.151,54 |
| biji kakao basah kebun | pabrik pengolahan sendiri | 32.856,33 | 20.170,29 | 662.721.480,85 | 0,00 | 662.721.480,85 |
| biji kakao basah kebun | pembeli luar | 5.845,57 | 23.000,00 | 134.448.155,51 | 1.344.481,56 | 133.103.673,96 |

**Pabrik: bahan (K-24 .. K-27)**
| Bahan | Stok awal | Pakai | Target | Dibeli | Harga | Nilai beli | Rata-rata | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| karet kebun sendiri | 6.207,38 | 96.214,33 | 7.701,94 | 97.708,90 | 25.522,82 | 2.493.806.604,72 | 25.047,75 | 192.916.191,51 |
| karet petani | 17.359,61 | 107.629,59 | 20.364,18 | 110.634,16 | 20.618,56 | 2.281.116.696,80 | 20.563,71 | 418.763.051,30 |
| tebu kebun sendiri | 0,00 | 4.088.422,03 | 0,00 | 4.088.422,03 | 316,28 | 1.293.086.798,40 | 316,28 | 0,00 |
| tebu rakyat | 35.196,19 | 2.182.163,90 | 90.904,43 | 2.237.872,14 | 632,59 | 1.415.647.125,07 | 632,57 | 57.503.869,19 |
| biji kakao basah kebun sendiri | 0,00 | 32.856,33 | 0,00 | 32.856,33 | 20.170,29 | 662.721.480,85 | 20.170,29 | 0,00 |
| biji kakao basah petani | 2.004,29 | 31.066,49 | 2.040,48 | 31.102,68 | 22.448,98 | 698.223.401,07 | 22.418,34 | 45.744.182,73 |
| jasa tebang dan angkut tebu | 0,00 | 4.088.422,03 | 0,00 | 4.088.422,03 | 95,00 | 388.400.092,68 | 95,00 | 0,00 |
| bahan penolong olah | 10.228,98 | 10.569,95 | 17.271,44 | 17.612,41 | 4.200,00 | 73.972.108,15 | 4.200,00 | 72.540.050,52 |
| kemasan dan karung | 14.997,60 | 15.497,52 | 22.908,88 | 23.408,80 | 7.500,00 | 175.565.968,06 | 7.500,00 | 171.816.568,99 |

Harga tebu rakyat = 0,66 × rendemen gula (0,07488) × 12.800; karet petani = 10.400 ÷ 0,52 ÷ 0,97; kakao petani = 22.000 ÷ 0,98. Harga bahan kebun sendiri = harga pokok per kg hasil kebun bulan itu.

**Pabrik: produk ikutan (K-23a, K-23b, K-15)**
| Jenis | Stok awal | Terbentuk | NRV | Nilai masuk | Target | Terjual | Rata-rata | Beban pokok | Pendapatan | Beban olah dan jual | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| tetes tebu | 135.930,12 | 280.922,25 | 1.710,00 | 480.377.047,15 | 236.316,36 | 180.536,02 | 1.697,63 | 306.482.817,22 | 324.964.828,16 | 16.248.241,41 | 401.177.028,20 |
| ampas dan blotong | 215.546,33 | 2.227.312,12 | 54,00 | 120.274.854,66 | 374.730,22 | 2.068.128,24 | 53,97 | 111.612.794,38 | 124.087.694,27 | 12.408.769,43 | 20.223.449,51 |

**Pabrik: pool overhead (K-29 .. K-32)**
| Pool | Nilai pool (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 89.998.599,60 | 17.999.719,92 | 71.998.879,68 | 64.770.209,69 | 0,00 |
| staf pabrik | 136.716.552,00 | 0,00 | 136.716.552,00 | 122.990.243,47 | 0,00 |
| penyusutan pabrik | 207.709.961,78 | 0,00 | 207.709.961,78 | 186.855.932,19 | 0,00 |
| listrik pabrik | 121.203.000,00 | 72.721.800,00 | 48.481.200,00 | 43.613.699,32 | 72.619.953,13 |
| air dan utilitas | 40.401.000,00 | 20.200.500,00 | 20.200.500,00 | 18.172.374,72 | 21.785.985,94 |
| pemeliharaan mesin | 151.503.750,00 | 60.601.500,00 | 90.902.250,00 | 81.775.686,23 | 58.095.962,50 |
| pemeliharaan bangunan | 20.200.500,00 | 0,00 | 20.200.500,00 | 18.172.374,72 | 0,00 |
| rumah tangga pabrik | 25.250.625,00 | 0,00 | 25.250.625,00 | 22.715.468,40 | 0,00 |
| mutu dan laboratorium | 30.300.750,00 | 9.090.225,00 | 21.210.525,00 | 19.080.993,45 | 0,00 |
| asuransi pabrik | 25.250.625,00 | 0,00 | 25.250.625,00 | 22.715.468,40 | 0,00 |

Beban kapasitas menganggur pabrik = jumlah tetap × (1 − 0,8996) = **67.059.167,86**. Upah langsung pabrik = 3.994.236.471,73 × 0,38 = 1.517.809.859,26.

**Pabrik: biaya produksi dan barang jadi (K-33 .. K-35)**
| Produk | Bahan | Upah langsung | Energi | Overhead | Kredit ikutan | Biaya produksi | WIP awal → akhir | Biaya selesai | Biaya per kg | Beban pokok | Susut gudang | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| karet remah | 4.669.489.614,89 | 460.842.066,70 | 158.122.200,67 | 318.596.987,51 | 0,00 | 5.607.050.869,78 | 147.136.904,42 → 200.251.816,78 | 5.553.935.957,42 | (1.613.175.455,07 + 5.553.935.957,42) ÷ (70.161,29 + 194.373,16) = 27.093,30 | 3.928.528.653,18 | 1.900.900,96 | 3.236.681.858,35 |
| gula kristal | 3.173.235.036,82 | 690.342.068,33 | 313.252.365,62 | 407.732.034,69 | 600.651.901,81 | 3.983.909.603,66 | 83.587.093,34 → 71.141.242,92 | 3.996.355.454,08 | (548.623.486,40 + 3.996.355.454,08) ÷ (64.516,13 + 469.541,47) = 8.510,28 | 3.404.111.398,55 | 1.098.100,45 | 1.139.769.441,48 |
| biji kakao kering | 1.362.166.326,03 | 366.625.724,22 | 44.886.579,62 | 207.649.074,89 | 0,00 | 1.981.327.704,76 | 248.237.747,65 → 353.808.518,71 | 1.875.756.933,71 | (711.613.818,71 + 1.875.756.933,71) ÷ (12.258,06 + 24.635,85) = 70.130,01 | 1.332.470.180,07 | 2.578.974,54 | 1.252.321.597,81 |

| Produk | Kanal | Kg | Kotor | Potongan mutu | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|---|
| karet remah | pembeli domestik | 25.000 | 720.000.000,00 | 7.200.000,00 | 0,00 | 1.425.600,00 | 711.374.400,00 |
| karet remah | pembeli ekspor | 120.000 | 3.540.000.000,00 | 17.700.000,00 | 10.620.000,00 | 0,00 | 3.511.680.000,00 |
| gula kristal | pembeli domestik | 400.000 | 5.520.000.000,00 | 55.200.000,00 | 0,00 | 10.929.600,00 | 5.453.870.400,00 |
| biji kakao kering | pembeli domestik | 5.000 | 400.000.000,00 | 4.000.000,00 | 0,00 | 792.000,00 | 395.208.000,00 |
| biji kakao kering | pembeli ekspor | 14.000 | 1.176.000.000,00 | 5.880.000,00 | 4.704.000,00 | 0,00 | 1.165.416.000,00 |

**Laba rugi (K-100, K-142)**
| Pos | Aritmetika | Nilai |
|---|---|---|
| Pendapatan bersih | neto kanal 16.198.213.012,07 + produk ikutan 449.052.522,43 − internal 4.449.614.883,98 | 12.197.650.650,52 |
| Beban pokok | pabrik (8.665.110.231,80 + susut gudang 5.577.975,95 + menganggur 67.059.167,86 + ikutan 418.095.611,59) + kebun (4.904.270.375,34 + menganggur 0,00 + kematian 46.285.804,76 + susut 2.905.210,06) − internal 4.449.614.883,98 | 9.659.689.493,39 |
| Beban penjualan | kirim 167.800.000,00 + komisi 23.385.480,00 + promosi 15.150.375,00 + listing 10.000.000,00 + SDM JUAL 85.281.280,00 + penyusutan 16.875.000,00 + kerugian piutang -29.968.928,71 + olah ikutan 28.657.010,83 | 317.180.217,13 |
| Beban umum | beban tunai 96.962.400,00 + SDM UMUM 286.456.320,00 + penyusutan 8.333.333,33 + imbalan 40.000.000,00 + amortisasi dibayar di muka 30.000.000,00 | 461.752.053,33 |
| Lain-lain | laba pelepasan 0,00 + lain-lain 10.000.000,00 | 10.000.000,00 |
| Laba usaha | pendapatan − beban pokok − beban penjualan − beban umum + lain-lain | 1.769.028.886,67 |
| Penyusutan total | register 491.354.166,67 + hak guna 80.459.329,24 | 571.813.495,90 |
| Beban keuangan | bunga pinjaman 171.500.000,00 + bunga sewa 0,00 − pendapatan bunga 4.000.000,00 | 167.500.000,00 |
| Laba sebelum pajak |  | 1.601.528.886,67 |
| PPh badan | max(0; 6.701.344.190,36) × 22% = 1.474.295.721,88 − PPh kumulatif bulan lalu | 356.736.355,07 |
| Laba bersih |  | 1.244.792.531,60 |

**Pajak, modal kerja, kas, neraca (K-80 .. K-103)**
| Pos | Aritmetika | Nilai |
|---|---|---|
| PPN keluaran | (domestik 6.560.452.800,00 + pembeli luar 511.049.328,09 + ikutan 449.052.522,43) × 11% | 827.261.011,56 |
| Pembelian bersih | pabrik 9.482.540.275,82 + kebun 1.390.463.682,31 + bibit 180.000.000,00 − internal 4.449.614.883,98 | 6.603.389.074,15 |
| Dasar non-bahan | beban tunai 96.962.400,00 + overhead pabrik 566.612.151,57 + energi 516.261.145,91 + overhead kebun 179.546.342,93 + kirim + promosi + listing + olah ikutan | 1.580.989.426,25 |
| PPN masukan | (6.603.389.074,15 + 1.580.989.426,25 + capex 350.000.000,00) × 11% × 35% | 328.573.572,27 |
| Saldo PPN | 1.088.484.958,34 + 827.261.011,56 − 328.573.572,27 − setoran 1.088.484.958,34 | 498.687.439,29 |
| Utang PPh | 767.559.366,81 + 356.736.355,07 − PPh 25 350.000.000,00 | 774.295.721,88 |
| Piutang | pembeli domestik 3.641.051.304,00 + pembeli ekspor 5.011.174.285,71 + pabrik pengolahan sendiri 0,00 + pembeli luar 141.816.188,55 | 8.794.041.778,26 |
| Utang usaha | 6.603.389.074,15 × 1,0385 × 7 ÷ 28 | 1.714.404.888,38 |
| Utang lain-lain | 1.580.989.426,25 × 1,0385 × 20 ÷ 28 | 1.172.755.370,83 |
| Akrual | (96.962.400,00 + 1.262.419.640,41) × 5 ÷ 28 | 242.746.792,93 |
| Persediaan | bahan pabrik 959.283.914,24 + WIP 625.201.578,41 + jadi 5.628.772.897,63 + ikutan 421.400.477,71 + bahan kebun 1.348.853.424,96 + hasil kebun 323.162.126,06 | 9.306.674.419,02 |
| Aset biologis |  | 65.595.136.869,27 |
| Aset modal kerja | piutang − cadangan + persediaan + aset biologis + dibayar di muka | 83.943.699.949,70 |
| Liabilitas modal kerja | utang usaha + lain + akrual + THR + gaji + BPJS + bonus + imbalan + PPh + PPN | 11.113.055.454,68 |
| Arus kas operasi | 1.244.792.531,60 + 571.813.495,90 − (0,00) − (83.943.699.949,70 − 85.493.004.882,03) + (11.113.055.454,68 − 11.199.707.607,04) | 3.279.258.807,47 |
| Arus kas investasi | hasil jual 0,00 − capex 350.000.000,00 | -350.000.000,00 |
| Pendanaan sebelum rekening koran | − angsuran 400.000.000,00 − pokok sewa 90.000.000,00 − dividen 0,00 | -490.000.000,00 |
| Rekening koran | kas sebelum revolver 9.051.659.136,03, kas minimum 4.000.000.000 | 0,00 |
| Kas akhir | 6.612.400.328,56 + 3.279.258.807,47 + -350.000.000,00 + -490.000.000,00 (kas metode langsung 9.051.659.136,03) | 9.051.659.136,03 |
| Jumlah aset | kas + modal kerja + aset tetap neto 37.055.104.166,67 + AdP 0,00 + hak guna 1.850.564.572,48 | 131.901.027.824,88 |
| Jumlah liabilitas | modal kerja + pinjaman 19.200.000.000,00 + liabilitas sewa 1.841.023.901,72 | 32.154.079.356,40 |
| Ekuitas | modal + saldo laba 39.746.948.468,48 | 99.746.948.468,48 |

### 3.3 Maret 2027 (31 hari, 26 hari kerja)

**Kebun: populasi, populasi-hari, hasil (K-118a .. K-122)**
| Kohort | Awal | Masuk | Mati | Tebang | Akhir | Populasi-hari | Umur | Bobot | Kg tebang | Hasil berulang (kg) |
|---|---|---|---|---|---|---|---|---|---|---|
| blok karet belum menghasilkan | 154.700,14 | 0,00 | 154.700,14 × 0,1% = 154,70 | 0,00 | 154.545,44 | (154.700,14 + -154,70 × 0,5) × 31 = 4.793.306,64 | 165 | 0,00 | 0,00 | 0,00 |
| blok karet menghasilkan | 519.584,08 | 0,00 | 519.584,08 × 0,04% = 207,83 | 0,00 | 519.376,25 | (519.584,08 + -207,83 × 0) × 31 = 16.107.106,58 | 4470 | 0,00 | 0,00 | 120.481,16 |
| petak tebu tanaman pertama | 119,52 | 0,00 | 119,52 × 0,2% = 0,24 | 0,00 | 119,28 | (119,52 + -0,24 × 0,5) × 31 = 3.701,43 | 74,5 | 15.055,00 | 0,00 | 0,00 |
| petak tebu keprasan | 281,64 | 0,00 | 281,64 × 0,1% = 0,28 | 56,27 | 225,08 | (281,64 + -56,55 × 0) × 31 = 8.730,71 | 390 | 91.000,00 | 5.120.647,28 | 0,00 |
| blok kakao menghasilkan | 239.616,15 | 0,00 | 239.616,15 × 0,08% = 191,69 | 0,00 | 239.424,46 | (239.616,15 + -191,69 × 0) × 31 = 7.428.100,76 | 3375 | 0,00 | 0,00 | 37.586,19 |

| Hamparan | Kapasitas pop-hari | Pop-hari terisi | Jam dibutuhkan | Jam tersedia | Jam kurang | Hasil rata per pop-hari | Tarif borongan + premi |
|---|---|---|---|---|---|---|---|
| hamparan karet | 21.080.000,00 | 20.900.413,22 | 74.569,22 | 460,00 × 7 × 26 = 83.720,00 | 0,00 | 0,00576453 | 6,111628 |
| hamparan tebu | 22.320,00 | 12.432,14 | 19.858,20 | 150,00 × 7 × 26 = 27.300,00 | 0,00 | 411,88776999 | 4059,43885 |
| hamparan kakao | 7.750.000,00 | 7.428.100,76 | 16.773,13 | 100,00 × 7 × 26 = 18.200,00 | 0,00 | 0,00506 | 5,036 |

Utilisasi rata-rata = 28.340.946,13 ÷ 28.852.320,00 = 98,2276%; faktor serap kebun = min(1; 0,982276 ÷ 0,85) = 1. Upah harian dan borongan kebun = (0,00 × 21.000 + 215.610.981,64) × 1,05 = **226.391.530,72**.

**Pabrik: produksi, rute, jam (K-20 .. K-23)**
| Produk | Stok awal | Jual | Target stok | Susut gudang | Produksi | Input produksi (kg masuk tahap 1) |
|---|---|---|---|---|---|---|
| karet remah | 119.464,29 | 223.000,00 | 223.000,00 × 15 ÷ 31 = 107.903,23 | 119,46 | 211.558,40 | 221.866,52 |
| gula kristal | 133.928,57 | 750.000,00 | 750.000,00 × 5 ÷ 31 = 120.967,74 | 267,86 | 737.307,03 | 9.846.514,79 |
| biji kakao kering | 17.857,14 | 25.000,00 | 25.000,00 × 20 ÷ 31 = 16.129,03 | 53,57 | 23.325,46 | 60.522,73 |

| Tahap | Kg masuk (semua produk) | Jam mesin | Jam tersedia | Utilisasi | Jam orang |
|---|---|---|---|---|---|
| penggilingan dan pencucian karet | 221.866,52 | 177,49 | 351,00 | 50,5679% | 266,24 |
| pengeringan karet | 215.210,53 | 236,73 | 358,80 | 65,9787% | 129,13 |
| pengepresan dan kemas karet | 211.982,37 | 148,39 | 370,50 | 40,0507% | 169,59 |
| penggilingan tebu dan ekstraksi nira | 9.846.514,79 | 494,30 | 549,12 | 90,0159% | 590,79 |
| pemurnian dan kristalisasi gula | 6.301.769,47 | 441,12 | 561,60 | 78,5477% | 630,18 |
| fermentasi kakao | 60.522,73 | 84,73 | 185,25 | 45,7392% | 242,09 |
| pengeringan kakao | 49.628,64 | 223,33 | 370,50 | 60,2777% | 148,89 |

Tahap penentu: penggilingan tebu dan ekstraksi nira (90,0159%); faktor serap pabrik = min(1; 0,900159 ÷ 0,8) = 1. Upah harian pabrik = jam orang tahap JAM 411,68 × 21.000 × 1,05 = **9.077.473,93**.

**Biaya SDM (K-51 .. K-58)**
| Kelompok | Dasar upah | Gaji | Upah harian/borongan | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 3.307.500,00 | 3.019.747.500,00 | 235.469.004,66 | 228.768.750,00 | 228.768.750,00 | 281.111.040,00 | 3.993.865.044,66 | 525.034.920,11 | 90.680.980,65 |
| TIDAK_LANGSUNG | 3.990.000,00 | 188.527.500,00 | 0,00 | 14.962.500,00 | 14.962.500,00 | 18.385.920,00 | 236.838.420,00 | 30.407.661,29 | 5.930.941,94 |
| STAF_PABRIK | 9.450.000,00 | 283.500.000,00 | 0,00 | 23.625.000,00 | 23.625.000,00 | 29.030.400,00 | 359.780.400,00 | 45.725.806,45 | 9.364.645,16 |
| JUAL | 8.400.000,00 | 67.200.000,00 | 0,00 | 5.600.000,00 | 5.600.000,00 | 6.881.280,00 | 85.281.280,00 | 10.838.709,68 | 2.219.767,74 |
| UMUM | 12.600.000,00 | 226.800.000,00 | 0,00 | 18.900.000,00 | 18.900.000,00 | 21.856.320,00 | 286.456.320,00 | 36.580.645,16 | 7.050.425,81 |

Penyusutan PABRIK (register + hak guna) = 546.605.162,57; bagian kebun × 0,62 = 338.895.200,79, bagian pabrik × 0,38 = 207.709.961,78.

**Kebun: bahan (K-124 .. K-127)**
| Bahan | Stok awal | Pakai | Pakai bulan berikut | Target | Dibeli | Harga | Nilai beli | Rata-rata | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| pupuk | 116.899,44 | 109.106,15 | 109.106,15 | 105.586,59 | 97.793,30 | 9.800,00 | 958.374.312,95 | 9.636,65 | 1.017.501.156,76 |
| pestisida dan herbisida | 2.647,87 | 2.471,35 | 2.471,35 | 2.391,63 | 2.215,10 | 90.000,00 | 199.359.337,10 | 90.000,00 | 215.246.585,04 |

**Kebun: pool overhead (K-129 .. K-132)**
| Pool | Nilai pool (dasar) | Variabel | Tetap | Tetap terserap | Basis |
|---|---|---|---|---|---|
| SDM tidak langsung kebun | 146.839.820,40 | 29.367.964,08 | 117.471.856,32 | 117.471.856,32 | jo |
| staf kebun | 223.063.848,00 | 0,00 | 223.063.848,00 | 223.063.848,00 | jo |
| penyusutan kebun | 338.895.200,79 | 0,00 | 338.895.200,79 | 338.895.200,79 | luas |
| listrik dan air kebun | 25.376.878,12 | 12.688.439,06 | 12.688.439,06 | 12.688.439,06 | eh |
| pemeliharaan jalan dan saluran | 60.904.507,50 | 0,00 | 60.904.507,50 | 60.904.507,50 | luas |
| pengendalian hama dan limbah | 15.226.126,88 | 6.090.450,75 | 9.135.676,12 | 9.135.676,12 | eh |
| rumah tangga dan keamanan kebun | 45.678.380,62 | 0,00 | 45.678.380,62 | 45.678.380,62 | jo |
| laboratorium tanah dan daun | 12.180.901,50 | 0,00 | 12.180.901,50 | 12.180.901,50 | keluaran |
| asuransi tanaman | 20.301.502,50 | 0,00 | 20.301.502,50 | 20.301.502,50 | eh |

Bagian mengikuti kegiatan: listrik 0,02 × 28.340.946,13 × 1,015075125 = 575.363,79; hama 0,01 × 28.340.946,13 × 1,015075125 = 287.681,89. Beban kapasitas menganggur kebun = 0,00. Upah langsung kebun = SDM LANGSUNG 3.993.865.044,66 × 0,62 = 2.476.196.327,69, dibagi menurut jam orang.

**Kebun: biaya kohort dan aset biologis (K-133 .. K-135)**
| Kohort | Bahan | Upah langsung | Overhead | Biaya kohort | Dikapitalisasi | Bibit | Biaya tersedia | Biaya per populasi | Kematian | Ditebang | Porsi amortisasi | Amortisasi | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| blok karet belum menghasilkan | 136.113.251,40 | 160.678.744,80 | 93.280.804,47 | 390.072.800,67 | 390.072.800,67 | 0,00 | 9.894.478.086,83 + 0,00 + 390.072.800,67 = 10.284.550.887,50 | ÷ 154.700,14 = 66480,5511 | 10.284.550,89 | 0,00 | 0 × 31 ÷ 8991 | 0,00 | 10.274.266.336,61 |
| blok karet menghasilkan | 588.656.763,78 | 1.499.816.920,88 | 496.600.108,04 | 2.585.073.792,70 | 0,00 | 0,00 | 35.523.934.708,40 + 0,00 + 0,00 = 35.523.934.708,40 | ÷ 519.584,08 = 68369,9441 | 14.209.573,88 | 0,00 | 1 × 31 ÷ 4686 | 234.912.820,99 | 35.274.812.313,52 |
| petak tebu tanaman pertama | 104.967.215,07 | 186.116.118,71 | 52.194.290,10 | 343.277.623,88 | 343.277.623,88 | 0,00 | 2.429.733.411,00 + 0,00 + 343.277.623,88 = 2.773.011.034,88 | ÷ 119,52 = 23201137,0342 | 5.546.022,07 | 0,00 | 0 × 31 ÷ 321,5 | 0,00 | 2.767.465.012,81 |
| petak tebu keprasan | 197.227.431,73 | 256.083.118,64 | 124.647.830,02 | 577.958.380,38 | 577.958.380,38 | 0,00 | 7.863.850.081,13 + 0,00 + 577.958.380,38 = 8.441.808.461,51 | ÷ 281,64 = 29974193,6133 | 8.441.808,46 | 1.686.673.330,61 | 0 × 31 ÷ 31 | 0,00 | 6.746.693.322,44 |
| blok kakao menghasilkan | 246.874.671,22 | 373.501.424,67 | 122.607.179,36 | 742.983.275,25 | 0,00 | 0,00 | 9.883.140.581,92 + 0,00 + 0,00 = 9.883.140.581,92 | ÷ 239.616,15 = 41245,7192 | 7.906.512,47 | 0,00 | 1 × 31 ÷ 5781 | 52.954.896,41 | 9.822.279.173,04 |

**Kebun: persediaan hasil dan pendapatan (K-136a, K-136b, K-110 .. K-113)**
| Produk | Stok awal kg | Saldo awal | Hasil masuk kg | Biaya masuk | Harga pokok per kg | Target | Susut kg | Volume jual | Beban pokok | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| karet kering kebun | 11.149,54 | 284.567.666,29 | 120.481,16 | 2.819.986.613,69 | (284.567.666,29 + 2.819.986.613,69) ÷ (11.149,54 + 120.481,16) = 23.585,34 | 11.659,47 | 55,75 | 119.915,48 | 2.828.247.000,69 | 274.992.451,20 |
| tebu tebang kebun | 78.287,08 | 24.760.651,78 | 5.120.647,28 | 1.686.673.330,61 | (24.760.651,78 + 1.686.673.330,61) ÷ (78.287,08 + 5.120.647,28) = 329,19 | 82.591,09 | 2.348,61 | 5.113.994,67 | 1.683.472.735,94 | 27.188.108,16 |
| biji kakao basah kebun | 685,85 | 13.833.807,99 | 37.586,19 | 795.938.171,66 | (13.833.807,99 + 795.938.171,66) ÷ (685,85 + 37.586,19) = 21.158,32 | 606,23 | 6,86 | 37.658,95 | 796.800.082,41 | 12.826.782,73 |

| Produk | Kanal | Kg | Harga | Kotor | Potongan | Neto |
|---|---|---|---|---|---|---|
| karet kering kebun | pabrik pengolahan sendiri | 107.081,78 | 23.585,34 | 2.525.559.867,42 | 0,00 | 2.525.559.867,42 |
| karet kering kebun | pembeli luar | 12.833,70 | 21.000,00 | 269.507.697,59 | 2.695.076,98 | 266.812.620,61 |
| tebu tebang kebun | pabrik pengolahan sendiri | 4.755.866,64 | 329,19 | 1.565.580.793,62 | 0,00 | 1.565.580.793,62 |
| tebu tebang kebun | pembeli luar | 358.128,02 | 600,00 | 214.876.814,45 | 0,00 | 214.876.814,45 |
| biji kakao basah kebun | pabrik pengolahan sendiri | 31.956,00 | 21.158,32 | 676.135.236,44 | 0,00 | 676.135.236,44 |
| biji kakao basah kebun | pembeli luar | 5.702,95 | 23.000,00 | 131.167.872,41 | 1.311.678,72 | 129.856.193,69 |

**Pabrik: bahan (K-24 .. K-27)**
| Bahan | Stok awal | Pakai | Target | Dibeli | Harga | Nilai beli | Rata-rata | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| karet kebun sendiri | 7.701,94 | 107.827,13 | 6.956,59 | 107.081,78 | 23.585,34 | 2.525.559.867,42 | 23.683,46 | 164.756.124,78 |
| karet petani | 20.364,18 | 114.039,39 | 18.393,45 | 112.068,67 | 21.015,07 | 2.355.130.566,76 | 20.945,66 | 385.263.002,51 |
| tebu kebun sendiri | 0,00 | 4.755.866,64 | 0,00 | 4.755.866,64 | 329,19 | 1.565.580.793,62 | 329,19 | 0,00 |
| tebu rakyat | 90.904,43 | 5.090.648,15 | 82.107,23 | 5.081.850,94 | 642,47 | 3.264.938.809,13 | 642,30 | 52.737.185,37 |
| biji kakao basah kebun sendiri | 0,00 | 31.956,00 | 0,00 | 31.956,00 | 21.158,32 | 676.135.236,44 | 21.158,32 | 0,00 |
| biji kakao basah petani | 2.040,48 | 28.566,73 | 1.843,01 | 28.369,26 | 22.959,18 | 651.335.132,08 | 22.922,89 | 42.247.231,20 |
| jasa tebang dan angkut tebu | 0,00 | 4.755.866,64 | 0,00 | 4.755.866,64 | 95,00 | 451.807.331,25 | 95,00 | 0,00 |
| bahan penolong olah | 17.271,44 | 16.120,01 | 15.600,01 | 14.448,58 | 4.200,00 | 60.684.042,26 | 4.200,00 | 65.520.045,63 |
| kemasan dan karung | 22.908,88 | 21.381,62 | 20.691,89 | 19.164,63 | 7.500,00 | 143.734.721,16 | 7.500,00 | 155.189.159,09 |

Harga tebu rakyat = 0,66 × rendemen gula (0,07488) × 13.000; karet petani = 10.600 ÷ 0,52 ÷ 0,97; kakao petani = 22.500 ÷ 0,98. Harga bahan kebun sendiri = harga pokok per kg hasil kebun bulan itu.

**Pabrik: produk ikutan (K-23a, K-23b, K-15)**
| Jenis | Stok awal | Terbentuk | NRV | Nilai masuk | Target | Terjual | Rata-rata | Beban pokok | Pendapatan | Beban olah dan jual | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| tetes tebu | 236.316,36 | 441.123,86 | 1.710,00 | 754.321.805,21 | 213.447,03 | 463.993,19 | 1.705,68 | 791.425.682,60 | 835.187.737,28 | 41.759.386,86 | 364.073.150,81 |
| ampas dan blotong | 374.730,22 | 3.497.482,05 | 54,00 | 188.864.030,93 | 338.466,01 | 3.533.746,27 | 54,00 | 190.811.363,52 | 212.024.776,15 | 21.202.477,61 | 18.276.116,92 |

**Pabrik: pool overhead (K-29 .. K-32)**
| Pool | Nilai pool (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 89.998.599,60 | 17.999.719,92 | 71.998.879,68 | 71.998.879,68 | 0,00 |
| staf pabrik | 136.716.552,00 | 0,00 | 136.716.552,00 | 136.716.552,00 | 0,00 |
| penyusutan pabrik | 207.709.961,78 | 0,00 | 207.709.961,78 | 207.709.961,78 | 0,00 |
| listrik pabrik | 121.809.015,00 | 73.085.409,00 | 48.723.606,00 | 48.723.606,00 | 91.665.956,50 |
| air dan utilitas | 40.603.005,00 | 20.301.502,50 | 20.301.502,50 | 20.301.502,50 | 27.499.786,95 |
| pemeliharaan mesin | 152.261.268,75 | 60.904.507,50 | 91.356.761,25 | 91.356.761,25 | 73.332.765,20 |
| pemeliharaan bangunan | 20.301.502,50 | 0,00 | 20.301.502,50 | 20.301.502,50 | 0,00 |
| rumah tangga pabrik | 25.376.878,12 | 0,00 | 25.376.878,12 | 25.376.878,12 | 0,00 |
| mutu dan laboratorium | 30.452.253,75 | 9.135.676,12 | 21.316.577,62 | 21.316.577,62 | 0,00 |
| asuransi pabrik | 25.376.878,12 | 0,00 | 25.376.878,12 | 25.376.878,12 | 0,00 |

Beban kapasitas menganggur pabrik = jumlah tetap × (1 − 1) = **0,00**. Upah langsung pabrik = 3.993.865.044,66 × 0,38 = 1.517.668.716,97.

**Pabrik: biaya produksi dan barang jadi (K-33 .. K-35)**
| Produk | Bahan | Upah langsung | Energi | Overhead | Kredit ikutan | Biaya produksi | WIP awal → akhir | Biaya selesai | Biaya per kg | Beban pokok | Susut gudang | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| karet remah | 4.992.715.201,24 | 393.868.036,00 | 172.962.879,48 | 307.480.390,47 | 0,00 | 5.867.026.507,18 | 200.251.816,78 → 189.258.919,59 | 5.878.019.404,38 | (3.236.681.858,35 + 5.878.019.404,38) ÷ (119.464,29 + 211.558,40) = 27.534,97 | 6.140.299.267,77 | 3.289.446,04 | 2.971.112.548,92 |
| gula kristal | 5.461.968.098,63 | 851.223.059,49 | 494.350.337,48 | 560.774.882,52 | 943.185.836,14 | 6.425.130.541,97 | 71.141.242,92 → 103.631.137,77 | 6.392.640.647,12 | (1.139.769.441,48 + 6.392.640.647,12) ÷ (133.928,57 + 737.307,03) = 8.645,66 | 6.484.247.857,21 | 2.315.802,81 | 1.045.846.428,58 |
| biji kakao kering | 1.333.794.365,90 | 272.577.621,48 | 42.711.538,15 | 174.849.150,29 | 0,00 | 1.823.932.675,83 | 353.808.518,71 → 294.182.689,65 | 1.883.558.504,88 | (1.252.321.597,81 + 1.883.558.504,88) ÷ (17.857,14 + 23.325,46) = 76.145,75 | 1.903.643.663,81 | 4.079.236,42 | 1.228.157.202,46 |

| Produk | Kanal | Kg | Kotor | Potongan mutu | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|---|
| karet remah | pembeli domestik | 38.000 | 1.094.400.000,00 | 10.944.000,00 | 0,00 | 2.166.912,00 | 1.081.289.088,00 |
| karet remah | pembeli ekspor | 185.000 | 5.457.500.000,00 | 27.287.500,00 | 16.372.500,00 | 0,00 | 5.413.840.000,00 |
| gula kristal | pembeli domestik | 750.000 | 10.350.000.000,00 | 103.500.000,00 | 0,00 | 20.493.000,00 | 10.226.007.000,00 |
| biji kakao kering | pembeli domestik | 7.000 | 560.000.000,00 | 5.600.000,00 | 0,00 | 1.108.800,00 | 553.291.200,00 |
| biji kakao kering | pembeli ekspor | 18.000 | 1.512.000.000,00 | 7.560.000,00 | 6.048.000,00 | 0,00 | 1.498.392.000,00 |

**Laba rugi (K-100, K-142)**
| Pos | Aritmetika | Nilai |
|---|---|---|
| Pendapatan bersih | neto kanal 24.151.640.814,22 + produk ikutan 1.047.212.513,42 − internal 4.767.275.897,47 | 20.431.577.430,17 |
| Beban pokok | pabrik (14.528.190.788,78 + susut gudang 9.684.485,26 + menganggur 0,00 + ikutan 982.237.046,12) + kebun (5.308.519.819,05 + menganggur 0,00 + kematian 46.388.467,77 + susut 2.233.080,89) − internal 4.767.275.897,47 | 16.109.977.790,41 |
| Beban penjualan | kirim 290.100.000,00 + komisi 34.561.160,00 + promosi 15.226.126,88 + listing 10.000.000,00 + SDM JUAL 85.281.280,00 + penyusutan 0,00 + kerugian piutang 28.137.034,52 + olah ikutan 62.961.864,48 | 526.267.465,88 |
| Beban umum | beban tunai 97.447.212,00 + SDM UMUM 286.456.320,00 + penyusutan 8.333.333,33 + imbalan 40.000.000,00 + amortisasi dibayar di muka 30.000.000,00 | 462.236.865,33 |
| Lain-lain | laba pelepasan -96.250.000,00 + lain-lain 0,00 | -96.250.000,00 |
| Laba usaha | pendapatan − beban pokok − beban penjualan − beban umum + lain-lain | 3.236.845.308,56 |
| Penyusutan total | register 474.479.166,67 + hak guna 80.459.329,24 | 554.938.495,90 |
| Beban keuangan | bunga pinjaman 168.000.000,00 + bunga sewa 18.410.239,02 − pendapatan bunga 4.000.000,00 | 182.410.239,02 |
| Laba sebelum pajak |  | 3.054.435.069,54 |
| PPh badan | max(0; 9.775.779.259,90) × 22% = 2.150.671.437,18 − PPh kumulatif bulan lalu | 676.375.715,30 |
| Laba bersih |  | 2.378.059.354,24 |

**Pajak, modal kerja, kas, neraca (K-80 .. K-103)**
| Pos | Aritmetika | Nilai |
|---|---|---|
| PPN keluaran | (domestik 11.860.587.288,00 + pembeli luar 611.545.628,75 + ikutan 1.047.212.513,42) × 11% | 1.487.127.997,32 |
| Pembelian bersih | pabrik 11.694.906.500,10 + kebun 1.157.733.650,05 + bibit 0,00 − internal 4.767.275.897,47 | 8.085.364.252,68 |
| Dasar non-bahan | beban tunai 97.447.212,00 + overhead pabrik 608.679.309,90 + energi 710.024.755,11 + overhead kebun 180.531.342,81 + kirim + promosi + listing + olah ikutan | 1.974.970.611,17 |
| PPN masukan | (8.085.364.252,68 + 1.974.970.611,17 + capex 0,00) × 11% × 35% | 387.322.892,26 |
| Saldo PPN | 498.687.439,29 + 1.487.127.997,32 − 387.322.892,26 − setoran 498.687.439,29 | 1.099.805.105,06 |
| Utang PPh | 774.295.721,88 + 676.375.715,30 − PPh 25 350.000.000,00 | 1.100.671.437,18 |
| Piutang | pembeli domestik 5.945.597.627,60 + pembeli ekspor 6.689.256.774,19 + pabrik pengolahan sendiri 0,00 + pembeli luar 153.280.952,75 | 12.788.135.354,55 |
| Utang usaha | 8.085.364.252,68 × 1,0385 × 7 ÷ 31 | 1.896.017.917,25 |
| Utang lain-lain | 1.974.970.611,17 × 1,0385 × 20 ÷ 31 | 1.323.230.309,48 |
| Akrual | (97.447.212,00 + 1.499.235.407,82) × 5 ÷ 31 | 257.529.454,81 |
| Persediaan | bahan pabrik 865.712.748,58 + WIP 587.072.747,01 + jadi 5.245.116.179,96 + ikutan 382.349.267,73 + bahan kebun 1.232.747.741,81 + hasil kebun 315.007.342,09 | 8.628.006.027,18 |
| Aset biologis |  | 64.885.516.158,42 |
| Aset modal kerja | piutang − cadangan + persediaan + aset biologis + dibayar di muka | 86.491.367.388,78 |
| Liabilitas modal kerja | utang usaha + lain + akrual + THR + gaji + BPJS + bonus + imbalan + PPh + PPN | 9.876.657.477,76 |
| Arus kas operasi | 2.378.059.354,24 + 554.938.495,90 − (-96.250.000,00) − (86.491.367.388,78 − 83.943.699.949,70) + (9.876.657.477,76 − 11.113.055.454,68) | -754.817.565,86 |
| Arus kas investasi | hasil jual 950.000.000,00 − capex 0,00 | 950.000.000,00 |
| Pendanaan sebelum rekening koran | − angsuran 400.000.000,00 − pokok sewa 71.589.760,98 − dividen 3.000.000.000,00 | -3.471.589.760,98 |
| Rekening koran | kas sebelum revolver 5.775.251.809,19, kas minimum 4.000.000.000 | 0,00 |
| Kas akhir | 9.051.659.136,03 + -754.817.565,86 + 950.000.000,00 + -3.471.589.760,98 (kas metode langsung 5.775.251.809,19) | 5.775.251.809,19 |
| Jumlah aset | kas + modal kerja + aset tetap neto 35.534.375.000,00 + AdP 0,00 + hak guna 1.770.105.243,24 | 129.571.099.441,21 |
| Jumlah liabilitas | modal kerja + pinjaman 18.800.000.000,00 + liabilitas sewa 1.769.434.140,74 | 30.446.091.618,50 |
| Ekuitas | modal + saldo laba 39.125.007.822,72 | 99.125.007.822,72 |

## 4. Pemeriksaan identitas

107 butir diperiksa (neraca pembuka dan tb_awal, aset = liabilitas + ekuitas, kas tidak langsung = kas langsung, mutasi kas, kg keluar tahap terakhir = produksi, kredit ikutan = nilai masuk persediaan ikutan, pool habis teralokasi + menganggur di kedua engine, upah langsung habis terbagi, mutasi populasi, aset biologis, dan kg hasil kebun, transfer kuantitas dan harga kebun ke pabrik, penjualan internal = pembelian bahan kebun sendiri). Selisih di atas 1e-12: 0. Selisih transfer kuantitas berorde 1e-22 kg karena porsi kanal diisi 34 digit.

## 5. Akun TB BIAYA_DISERAP (O.2, revisi 11)

Biaya konversi yang dibebankan bulan itu ke produk pabrik dan ke objek budidaya, dicatat kredit (negatif) dan kumulatif sejak Januari. Sebelum kredit produk ikutan; tanpa bahan, tanpa bibit atau benur, tanpa beban kapasitas menganggur.

| Komponen | Januari | Februari | Maret |
|---|---|---|---|
| E3 upah langsung (K-33) | 1.534.568.631,11 | 1.517.809.859,26 | 1.517.668.716,97 |
| E3 energi proses (K-28) | 621.330.958,27 | 516.261.145,91 | 710.024.755,11 |
| E3 overhead per produk (K-32) | 986.604.323,83 | 933.978.097,08 | 1.043.104.423,28 |
| E4 upah langsung (K-133) | 2.503.769.871,80 | 2.476.426.612,47 | 2.476.196.327,69 |
| E4 overhead per kohort (K-132) | 832.801.555,38 | 888.345.212,12 | 889.330.212,00 |
| Jumlah bulan itu | 6.479.075.340,38 | 6.332.820.926,85 | 6.636.324.435,04 |
| **AKUN:BIAYA_DISERAP** (− kumulatif) | -6.479.075.340,38 | -12.811.896.267,23 | -19.448.220.702,27 |
| AKUN:IDLE (kumulatif) | 0,00 | 67.059.167,86 | 67.059.167,86 |
| Laba bersih kumulatif | 3.942.255.936,88 | 5.187.048.468,48 | 7.565.107.822,72 |
| Jumlah akun laba rugi = − laba bersih kumulatif + IDLE | -3.942.255.936,88 | -5.119.989.300,61 | -7.498.048.654,85 |

Kontrol di `tulis.py` atas semua akun yang ditulis (presisi penuh, ditambah saldo laba dan OCI yang tidak ditulis sebagai baris `AKUN:`): jumlah akun neraca nol dan jumlah akun laba rugi sama dengan baris terakhir tabel, tiap bulan.

