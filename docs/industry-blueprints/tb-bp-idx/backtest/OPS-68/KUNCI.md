# KUNCI OPS-68: agensi periklanan terpadu, dua engine (REKAAN)

Dihitung penyusun kunci dengan skrip aritmetika sendiri (`skenario_ops68/kunci/hitung.py`, pecahan penuh) dari `KEBIJAKAN.md` dan `masukan/` apa adanya, tanpa registry atau hasil mesin. Koma = desimal, titik = pemisah ribuan. Tiga angka berurutan berarti Januari / Februari / Maret. `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Baris `AKUN:` debit positif, kredit negatif; akun laba rugi kumulatif sejak Januari.

## 1. Cerita bisnis

Sebuah agensi periklanan rekaan menjalankan dua usaha. **Engine media** menjadi agen untuk televisi, digital, dan cetak (hanya menerima komisi, rebate, dan fee kinerja; uang pengiklan sebagian dititipkan) dan prinsipal untuk media luar ruang (membeli blok titik reklame lalu menjualnya). **Engine kreatif** menjual retainer bulanan dan proyek kampanye berbasis jam orang. Biaya SDM operasi dan penyusutan operasi dipakai bersama, 25% media dan 75% kreatif. Sebagian proyek (3%) dikerjakan untuk lini luar ruang sendiri dan dieliminasi.

Januari ramai: rekening koran 3 miliar dilunasi. Februari sepi: utilisasi kedua engine di bawah normal, timbul beban menganggur dan rugi, sehingga pajak tahun berjalan turun; bonus dan pesangon dibayar, sewa studio dimulai. Maret ramai lagi: THR, dividen, dan setoran kepada pemilik media menguras kas sampai di bawah kas minimum, sehingga rekening koran ditarik lagi; kendaraan pemasaran dijual.

## 2. Angka masukan

| Bulan | Hari kalender | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|
| Januari | 31 | 21 | 1,004 | 1,06 |
| Februari | 28 | 19 | 1,010024 | 1,06 |
| Maret | 31 | 21 | 1,01507412 | 1,06 |

### Kanal media
| Kanal | Peran | Unit | Nilai per unit | Komisi | Rebate | Fee per unit | Refund | Promo | Porsi kredit | Hari titip | Hari utang pemilik | Hari refund | Jam layanan/unit | Jam sistem/unit | Luas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| media televisi | AGEN | 300 / 230 / 340 | 22.000.000 / 20.000.000 / 23.000.000 | 8% | 2% | 0 | 2% | 0% / 0% / 0% | 85% | 5 | 30 | 21 | 4 | 0,5 | 40 |
| media digital dan performa | AGEN | 50.000 / 40.000 / 60.000 | 40.000 / 40.000 / 42.000 | 7% | 1% | 1.200 | 1,5% | 0,5% / 1% / 0,5% | 60% | 3 | 20 | 14 | 0,02 | 0,002 | 60 |
| media luar ruang | PRINSIPAL | 90 / 78 / 100 | 50.000.000 / 50.000.000 / 50.000.000 | 0% | 0% | 0 | 1% | 0% / 0% / 0% | 50% | 0 | 0 | 0 | 6 | 1 | 30 |
| media cetak dan radio | AGEN | 160 / 125 / 180 | 15.000.000 / 15.000.000 / 15.000.000 | 10% | 1,5% | 0 | 1% | 0% / 0% / 0% | 70% | 7 | 25 | 14 | 2 | 0,3 | 50 |

Luar ruang: tarif beli blok 38.000.000, hari stok 10, hangus 3%, porsi deposit 25%, deposit dibayar Februari 300.000.000, hari utang biaya 30, uang muka pengiklan 15 hari, biaya pemasangan 2.500.000 + 1.500.000 per unit (harga dasar). Selisih tagihan televisi 0,1%, cetak 0,2%.

### Engine kreatif
| Lini | Permintaan | Ditolak | Tanpa tagihan | Tarif | Diskon | Potongan KPI | Jam per unit (strategi / kreator / akun) | Ulang / mutu / tunggu | Jam alat per unit | Bahan per unit | Dinas per unit × biaya | Subkon per unit |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| retainer kreatif bulanan | 14 / 14 / 15 | 0 / 0 / 0 | 0 / 0 / 0 | 80.000.000 / 80.000.000 / 80.000.000 | 5% | 0% | 40 / 150 / 45 | 3% / 3% / 0% | 146 | 4 | 0,5 × 1.500.000 | 4.000.000 |
| proyek kampanye dan produksi konten | 12 / 6 / 15 | 0 / 0 / 2 | 0 / 0 / 1 | 200.000.000 / 200.000.000 / 210.000.000 | 0% | 2% | 50 / 230 / 50 | 6% / 4% / 2% | 244 | 40 | 2 × 3.500.000 | 65.000.000 |

### Lapis umum
| Kelompok | Orang | Gaji pokok + tunjangan | Lembur | Faktor THR / bonus |
|---|---|---|---|---|
| LANGSUNG | 80 / 80 / 80 | 15.000.000 | 10% | 1 / 0,5 |
| TIDAK_LANGSUNG | 8 / 8 / 8 | 8.500.000 | 5% | 1 / 0,5 |
| STAF_PABRIK | 8 / 8 / 8 | 28.000.000 | 0% | 1 / 1 |
| JUAL | 11 / 10 / 12 | 13.000.000 | 0% | 1 / 1 |
| UMUM | 20 / 20 / 20 | 14.500.000 | 0% | 1 / 1 |

| Aset | Tujuan | Umur | Nilai sisa | Harga awal | Akumulasi awal |
|---|---|---|---|---|---|
| komputer dan peralatan studio kreatif | PABRIK | 48 | 0 | 3.600.000.000 | 2.250.000.000 |
| kendaraan produksi | PABRIK | 96 | 80.000.000 | 720.000.000 | 290.000.000 |
| sistem manajemen aset digital | PABRIK | 48 | 0 | 0 | 0 |
| kendaraan pemasaran | JUAL | 96 | 48.000.000 | 360.000.000 | 156.000.000 |
| peralatan kantor | UMUM | 48 | 0 | 480.000.000 | 240.000.000 |

Neraca pembuka: aset 29.440.150.000 = liabilitas 22.905.616.130 + ekuitas 6.534.533.870. Aset modal kerja 22.206.150.000; liabilitas modal kerja 17.505.616.130. Isian lain seperti tertulis di `masukan/isian.csv`.

## 3. Januari 2027 (31 hari kalender, 21 hari kerja, indeks inflasi 1,004)

### 3.1 Pendapatan engine media (K-11 sampai K-16, K-20)
| Kanal | NTB = unit × nilai | Komisi | Rebate | Fee kinerja | Refund | Komisi batal | Komisi neto | Pengurang promo | Pendapatan neto | Tagihan kredit = (NTB − refund + fee) × porsi |
|---|---|---|---|---|---|---|---|---|---|---|
| media televisi | 300 × 22.000.000 = 6.600.000.000,00 | 528.000.000,00 | 132.000.000,00 | 0,00 | 132.000.000,00 | 10.560.000,00 | 649.440.000,00 | 0,00 | 649.440.000,00 | 6.468.000.000,00 × 85% = 5.497.800.000,00 |
| media digital dan performa | 50.000 × 40.000 = 2.000.000.000,00 | 140.000.000,00 | 20.000.000,00 | 60.000.000,00 | 30.000.000,00 | 2.100.000,00 | 157.900.000,00 | 10.000.000,00 | 207.900.000,00 | 2.030.000.000,00 × 60% = 1.218.000.000,00 |
| media luar ruang | 90 × 50.000.000 = 4.500.000.000,00 | 0,00 | 0,00 | 0,00 | 45.000.000,00 | 0,00 | 0,00 | 0,00 | 4.455.000.000,00 | 4.455.000.000,00 × 50% = 2.227.500.000,00 |
| media cetak dan radio | 160 × 15.000.000 = 2.400.000.000,00 | 240.000.000,00 | 36.000.000,00 | 0,00 | 24.000.000,00 | 2.400.000,00 | 273.600.000,00 | 0,00 | 273.600.000,00 | 2.376.000.000,00 × 70% = 1.663.200.000,00 |

### 3.2 Dana titipan, refund, dan utang pemilik media (K-21 sampai K-23)
| Kanal agen | Refund dibayar | Piutang refund = dibayar × hari ÷ hari kalender | Refund dikonfirmasi | Dana diterima | Komisi dipotong | Setoran = awal + diterima − dikonfirmasi − komisi − target | Saldo titipan | Kewajiban kredit baru | Saldo utang pemilik media |
|---|---|---|---|---|---|---|---|---|---|
| media televisi | 19.800.000,00 | 19.800.000,00 × 21 ÷ 31 = 13.412.903,23 | 13.000.000,00 + 19.800.000,00 − 13.412.903,23 = 19.387.096,77 | 990.000.000,00 | 97.416.000,00 | 140.000.000,00 + 990.000.000,00 − 19.387.096,77 − 97.416.000,00 − 143.965.161,29 = 869.231.741,94 | 143.965.161,29 | (6.600.000.000,00 − 132.000.000,00 − 649.440.000,00) × 85% = 4.945.776.000,00 | × 30 ÷ 31 = 4.786.234.838,71 |
| media digital dan performa | 12.000.000,00 | 12.000.000,00 × 14 ÷ 31 = 5.419.354,84 | 5.000.000,00 + 12.000.000,00 − 5.419.354,84 = 11.580.645,16 | 800.000.000,00 | 63.160.000,00 | 70.000.000,00 + 800.000.000,00 − 11.580.645,16 − 63.160.000,00 − 71.307.096,77 = 723.952.258,06 | 71.307.096,77 | (2.000.000.000,00 − 30.000.000,00 − 157.900.000,00) × 60% = 1.087.260.000,00 | × 20 ÷ 31 = 701.458.064,52 |
| media cetak dan radio | 7.200.000,00 | 7.200.000,00 × 14 ÷ 31 = 3.251.612,90 | 3.000.000,00 + 7.200.000,00 − 3.251.612,90 = 6.948.387,10 | 720.000.000,00 | 82.080.000,00 | 150.000.000,00 + 720.000.000,00 − 6.948.387,10 − 82.080.000,00 − 144.046.451,61 = 636.925.161,29 | 144.046.451,61 | (2.400.000.000,00 − 24.000.000,00 − 273.600.000,00) × 70% = 1.471.680.000,00 | × 25 ÷ 31 = 1.186.838.709,68 |

### 3.3 Blok titik reklame dan biaya langsung media (K-26, K-28 sampai K-29c)
- Unit dipakai 90 × (1 − 1%) = 89,1; hangus 28 × 3% = 0,84; target stok 24,909677; dibeli 89,1 + 0,84 + 24,909677 − 28 = 86,849677; stok akhir 24,909677.
- Nilai pembelian 3.300.287.741,94; harga rata-rata (1.064.000.000,00 + 3.300.287.741,94) ÷ (28 + 86,849677) = 38.000.000,00; blok terjual 3.385.800.000,00; hangus 31.920.000,00; saldo blok 946.567.741,94.
- Deposit 200.000.000,00 + 0,00 − dipakai min(tersedia; 25% pembelian 825.071.935,48) = 200.000.000,00, saldo 0,00. Biaya pemasangan 4.000.000 × 89,1 × 1,004 = 357.825.600,00.
- Utang biaya langsung (3.300.287.741,94 − 200.000.000,00 + 357.825.600,00) × 1,099 × 30 ÷ 31 = 3.677.870.867,21. Uang muka pengiklan = NTB prinsipal bulan berikut yang tidak dijual kredit = 3.900.000.000,00 × (1 − 50%) = 1.950.000.000,00; × 15 ÷ 31 = 943.548.387,10. Selisih tagihan: media televisi 6.600.000,00; media cetak dan radio 4.800.000,00.

### 3.4 Engine kreatif: volume, pendapatan, tagihan (K-112 sampai K-119)
| Lini | Ditagih | Dikerjakan | Kotor | Diskon | Potongan KPI | Neto | Biaya dinas | Ditagih ulang = dinas × porsi × ditagih ÷ dikerjakan | Subkon | Biaya lain | Bahan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| retainer kreatif bulanan | 14 | 14 | 1.120.000.000,00 | 56.000.000,00 | 0,00 | 1.064.000.000,00 | 10.542.000,00 | 0,00 | 56.224.000,00 | 0,00 | 20.793.640,00 |
| proyek kampanye dan produksi konten | 12 | 12 | 2.400.000.000,00 | 0,00 | 48.000.000,00 | 2.352.000.000,00 | 84.336.000,00 | 50.601.600,00 | 783.120.000,00 | 0,00 | 183.422.400,00 |

| Kanal | Aset kontrak akhir | Diakui dari uang muka | Liabilitas kontrak akhir | Dasar tagihan | Dasar piutang = dasar tagihan × (1 − internal) | Dasar PPN = (dasar tagihan + uang muka diterima) × (1 − internal) |
|---|---|---|---|---|---|---|
| retainer kreatif | 1.064.000.000,00 × 5 ÷ 31 = 171.612.903,23 | min(0,00 + 0,00; 1.064.000.000,00) = 0,00 | 0,00 | 1.064.000.000,00 − (171.612.903,23 − 170.000.000,00) − 0,00 = 1.062.387.096,77 | 1.062.387.096,77 | 1.062.387.096,77 |
| fee proyek kampanye | 2.352.000.000,00 × 20 ÷ 31 = 1.517.419.354,84 | min(400.000.000,00 + 600.000.000,00; 2.352.000.000,00) = 1.000.000.000,00 | 0,00 | 2.352.000.000,00 − (1.517.419.354,84 − 1.500.000.000,00) − 1.000.000.000,00 = 1.334.580.645,16 | 1.294.543.225,81 | 1.876.543.225,81 |

### 3.5 Jam, utilisasi, bahan (K-110, K-120 sampai K-125)
| Peran | Jam reguler = (orang + harian) × jam × hadir | Jam kapasitas | Jam dibutuhkan | Utilisasi |
|---|---|---|---|---|
| perencana strategi dan media | (10,4 + 0) × 8 × 20 = 1.664 | 1.664 | 1.265,6 | 0,760577 |
| kreator dan desainer | (40 + 4) × 8 × 19,5 = 6.864 | 7.064 | 5.317,2 | 0,77465 |
| manajer akun | (9,6 + 0) × 8 × 20 = 1.536 | 1.576 | 1.339,8 | 0,872266 |

- Peran penentu manajer akun 0,872265625. Terserap = min(1; 7.922,6 ÷ 10.304) = 0,76888587. Jam orang 3.487,4 / 4.435,2; jam alat 2.105,32 / 3.103,68.
- Bahan: pakai 583,4744, target stok 207,382194, dibeli 540,856594 × 350.000 = 189.299.807,74; harga rata-rata (87.500.000,00 + 189.299.807,74) ÷ (250 + 540,856594) = 350.000,000000; saldo akhir 207,382194 satuan, 72.583.767,74.

### 3.6 SDM, aset, sewa (H, I, J)
| Kelompok | Orang | Gaji bulanan | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 80 | 1.399.200.000,00 | 61.056.000,00 | 106.000.000,00 | 53.000.000,00 | 112.148.800,00 | 1.731.404.800,00 | 235.525.161,29 | 36.177.032,26 | 1.006.000.000,00 | 53.000.000,00 |
| TIDAK_LANGSUNG | 8 | 75.684.000,00 | 0,00 | 6.006.666,67 | 3.003.333,33 | 7.597.232,00 | 92.291.232,00 | 12.207.096,77 | 2.450.720,00 | 57.006.666,67 | 3.003.333,33 |
| STAF_PABRIK | 8 | 237.440.000,00 | 0,00 | 19.786.666,67 | 19.786.666,67 | 16.219.776,00 | 293.233.109,33 | 38.296.774,19 | 5.232.185,81 | 187.786.666,67 | 19.786.666,67 |
| JUAL | 11 | 151.580.000,00 | 0,00 | 12.631.666,67 | 12.631.666,67 | 14.361.732,00 | 191.205.065,33 | 24.448.387,10 | 4.632.816,77 | 90.631.666,67 | 12.631.666,67 |
| UMUM | 20 | 307.400.000,00 | 0,00 | 25.616.666,67 | 25.616.666,67 | 27.555.960,00 | 386.189.293,33 | 49.580.645,16 | 8.889.019,35 | 243.116.666,67 | 25.616.666,67 |

- Upah harian: media 336 jam × 63.600 = 21.369.600,00; kreatif 624 jam × 63.600 = 39.686.400,00. Orang pitch 3.
- Penyusutan: komputer dan peralatan studio kreatif 75.000.000,00; kendaraan produksi 6.666.666,67; sistem manajemen aset digital 0,00; kendaraan pemasaran 3.250.000,00; peralatan kantor 10.000.000,00; hak guna 0,00. Menurut tujuan: PABRIK 81.666.666,67, JUAL 3.250.000,00, UMUM 10.000.000,00.
- Sewa: awal 0,00 + tambahan 0,00 + bunga 0,00 − bayar 0,00 = 0,00; hak guna 0,00. Dibayar di muka: 18.000.000,00 + 72.000.000,00 − 12.000.000,00 = 78.000.000,00.

### 3.7 Pool dan beban pokok engine media (K-30 sampai K-37)
Jam layanan 3.060 ÷ jam tersedia 3.696 = utilisasi 0,827922078.

Faktor serap 0,974025974.

| Pool | Isi dasar | Variabel | Tetap | Bertarif | Basis | Alokasi media televisi | Alokasi media digital dan performa | Alokasi media luar ruang | Alokasi media cetak dan radio |
|---|---|---|---|---|---|---|---|---|---|
| upah tidak langsung | 23.072.808,00 | 6.921.842,40 | 16.150.965,60 | 0,00 | jam | 8.883.648,00 | 7.403.040,00 | 3.997.641,60 | 2.368.972,80 |
| gaji staf layanan | 73.308.277,33 | 0,00 | 73.308.277,33 | 0,00 | jam | 28.001.633,82 | 23.334.694,85 | 12.600.735,22 | 7.467.102,35 |
| penyusutan ruang dan peralatan layanan | 20.416.666,67 | 0,00 | 20.416.666,67 | 0,00 | luas | 4.419.191,92 | 6.628.787,88 | 3.314.393,94 | 5.523.989,90 |
| sistem reservasi dan distribusi | 40.160.000,00 | 20.080.000,00 | 20.080.000,00 | 3.045.132,00 | unit | 235.242,98 | 39.207.162,77 | 70.572,89 | 125.462,92 |
| pusat layanan pelanggan | 15.060.000,00 | 6.024.000,00 | 9.036.000,00 | 24.577.920,00 | jam | 5.813.842,63 | 4.844.868,86 | 2.616.229,18 | 1.550.358,03 |
| biaya tetap gerbang pembayaran dan bank | 5.020.000,00 | 0,00 | 5.020.000,00 | 0,00 | unit | 29.018,46 | 4.836.409,88 | 8.705,54 | 15.476,51 |
| pemeliharaan platform dan konten | 30.120.000,00 | 0,00 | 30.120.000,00 | 0,00 | sistem | 11.341.879,77 | 7.561.253,18 | 6.805.127,86 | 3.629.401,53 |
| asuransi dan jaminan usaha perjalanan | 12.048.000,00 | 0,00 | 12.048.000,00 | 0,00 | unit | 69.644,30 | 11.607.383,71 | 20.893,29 | 37.143,63 |
| utilitas dan perawatan ruang layanan | 18.072.000,00 | 0,00 | 18.072.000,00 | 0,00 | luas | 3.911.688,31 | 5.867.532,47 | 2.933.766,23 | 4.889.610,39 |

| Anggota | Upah langsung | Alokasi pool | Bagian bertarif | Overhead | Beban pokok langsung |
|---|---|---|---|---|---|
| media televisi | 169.745.568,63 | 62.705.790,18 | 9.656.472,00 | 72.362.262,18 | 248.707.830,81 |
| media digital dan performa | 141.454.640,52 | 111.291.133,59 | 11.044.000,00 | 122.335.133,59 | 263.789.774,12 |
| media luar ruang | 76.385.505,88 | 32.368.065,76 | 4.342.701,60 | 36.710.767,36 | 3.888.641.873,24 |
| media cetak dan radio | 45.265.484,97 | 25.607.518,06 | 2.579.878,40 | 28.187.396,46 | 78.252.881,43 |

Beban menganggur 5.305.244,41. **Beban pokok engine = 4.484.697.604,00**.

### 3.8 Pool dan beban pokok engine kreatif (K-129 sampai K-137)
Faktor serap 1.

| Pool | Isi dasar | Variabel | Tetap | Bertarif | Basis | Alokasi retainer kreatif bulanan | Alokasi proyek kampanye dan produksi konten |
|---|---|---|---|---|---|---|---|
| upah tidak langsung | 69.218.424,00 | 13.843.684,80 | 55.374.739,20 | 0,00 | orang | 30.468.827,39 | 38.749.596,61 |
| gaji staf penyelia | 219.924.832,00 | 0,00 | 219.924.832,00 | 0,00 | orang | 96.807.343,44 | 123.117.488,56 |
| penyusutan peralatan layanan | 61.250.000,00 | 0,00 | 61.250.000,00 | 0,00 | alat | 24.755.394,51 | 36.494.605,49 |
| pemeliharaan dan kalibrasi peralatan | 15.060.000,00 | 6.024.000,00 | 9.036.000,00 | 15.689.508,00 | alat | 6.086.795,78 | 8.973.204,22 |
| kendaraan operasional | 12.048.000,00 | 6.024.000,00 | 6.024.000,00 | 7.954.290,40 | orang | 5.303.334,16 | 6.744.665,84 |
| akreditasi dan lisensi layanan | 45.180.000,00 | 0,00 | 45.180.000,00 | 0,00 | unit | 24.327.692,31 | 20.852.307,69 |
| utilitas operasi | 20.080.000,00 | 10.040.000,00 | 10.040.000,00 | 13.074.590,00 | alat | 8.115.727,70 | 11.964.272,30 |
| asuransi operasi dan tanggung gugat | 8.032.000,00 | 0,00 | 8.032.000,00 | 0,00 | orang | 3.535.556,11 | 4.496.443,89 |
| pelatihan dan sertifikasi personel | 10.040.000,00 | 0,00 | 10.040.000,00 | 0,00 | orang | 4.419.445,13 | 5.620.554,87 |
| pemeliharaan fasilitas operasi | 9.036.000,00 | 0,00 | 9.036.000,00 | 0,00 | luas | 3.388.500,00 | 5.647.500,00 |

| Anggota | Upah langsung | Alokasi pool | Bagian bertarif | Overhead | Beban pokok langsung |
|---|---|---|---|---|---|
| retainer kreatif bulanan | 439.496.877,39 | 207.208.616,52 | 15.126.926,64 | 222.335.543,16 | 749.392.060,55 |
| proyek kampanye dan produksi konten | 558.942.636,52 | 262.660.639,48 | 21.591.461,76 | 284.252.101,24 | 1.894.073.137,77 |

Beban menganggur 0,00; tenaga menganggur 1.298.553.600,00 × (1 − 0,76888587) = 300.114.086,09. **Beban pokok engine = 2.943.579.284,40**.

### 3.9 Laba rugi (K-142, F, G, K-100)
- **Pendapatan bersih** = pendapatan neto enam kanal 9.001.940.000,00 + tagihan ulang dinas 50.601.600,00 − internal 70.560.000,00 = **8.981.981.600,00**.
- **Beban pokok** = 4.484.697.604,00 + 2.943.579.284,40 − 70.560.000,00 = **7.357.716.888,40**; laba kotor 1.624.264.711,60.
- **Beban penjualan** = komisi 47.040.000,00 + promosi 40.160.000,00 + SDM JUAL 191.205.065,33 + penyusutan JUAL 3.250.000,00 + kerugian piutang −11.342.929,84 + khusus engine 15.000.000,00 = **285.312.135,49**.
- **Beban umum** = tunai 132.528.000,00 + SDM UMUM 386.189.293,33 + penyusutan UMUM 10.000.000,00 + imbalan kerja 18.000.000,00 + amortisasi dibayar di muka 12.000.000,00 + biaya bersama 5.000.000,00 = **563.717.293,33**.
- Lain-lain = 0,00 + 0,00 − 8.000.000,00 = −8.000.000,00. **Laba usaha 767.235.282,78**; penyusutan 94.916.666,67; EBITDA 862.151.949,44.
- Beban keuangan = 20.000.000,00 + 30.000.000,00 + 0,00 − 4.000.000,00 = 46.000.000,00. **Laba sebelum pajak 721.235.282,78**.
- PPh: (721.235.282,78 + 6.000.000,00 − 50.000.000) = 677.235.282,78, × 22% = 148.991.762,21; beban kini 148.991.762,21 − 0,00 = 148.991.762,21; tangguhan −2.000.000,00. **Laba bersih 574.243.520,56**; OCI 0,00.

### 3.10 Pajak dan modal kerja (L, M)
| Kanal | Dasar piutang tanpa PPN | PPN di dalam piutang | Hari | Piutang = (dasar + PPN) × hari ÷ hari kalender | Cadangan | Dasar PPN keluaran |
|---|---|---|---|---|---|---|
| media televisi | 5.497.800.000,00 | 60.722.640,00 | 45 | 8.068.823.187,10 | 40.344.115,94 | 649.440.000,00 |
| media digital dan performa | 1.218.000.000,00 | 14.381.400,00 | 40 | 1.590.169.548,39 | 12.721.356,39 | 217.900.000,00 |
| media luar ruang | 2.227.500.000,00 | 245.025.000,00 | 30 | 2.392.766.129,03 | 23.927.661,29 | 4.455.000.000,00 |
| media cetak dan radio | 1.663.200.000,00 | 21.067.200,00 | 45 | 2.444.904.000,00 | 24.449.040,00 | 273.600.000,00 |
| retainer kreatif | 1.062.387.096,77 | 116.862.580,65 | 30 | 1.141.209.365,24 | 5.706.046,83 | 1.062.387.096,77 |
| fee proyek kampanye | 1.294.543.225,81 | 142.399.754,84 | 45 | 2.085.884.971,90 | 20.858.849,72 | 1.876.543.225,81 |

- PPN keluaran = (8.534.870.322,58 + 50.601.600,00) × 11% = 944.401.911,48.
- Overhead tunai = media 148.103.052,00 + kreatif 1.090.416.388,40 = 1.238.519.440,40. Dasar non-bahan = 132.528.000,00 + 1.238.519.440,40 + 40.160.000,00 + 15.000.000,00 = 1.426.207.440,40.
- PPN masukan = (bahan bersih 189.299.807,74 − 70.560.000,00 = 118.739.807,74; + 1.426.207.440,40 + capex 360.000.000,00 + blok dan pemasangan 3.658.113.341,94) × 11% × 90% = 550.742.998,42.
- **Saldo PPN** = 300.000.000,00 + 944.401.911,48 − 550.742.998,42 − setoran 300.000.000,00 = **393.658.913,07**. **Utang PPh** = 60.000.000,00 + 148.991.762,21 − 80.000.000,00 − 0,00 = **128.991.762,21**.
- Utang bahan 126.285.531,01; utang lain-lain 1.516.840.622,90; akrual (132.528.000,00 + 1.238.519.440,40) × 5 ÷ 31 = 221.136.683,94; imbalan kerja 668.000.000,00; provisi 38.000.000,00.
- **Aset modal kerja** = 17.723.757.201,66 − 128.007.070,16 + persediaan 1.019.151.509,68 + piutang refund 22.083.870,97 + deposit 0,00 + aset kontrak 1.689.032.258,06 + uang muka dinas 15.302.903,23 + uang muka pemasok 20.000.000,00 + dibayar di muka 78.000.000,00 = **20.439.320.673,44**.
- **Liabilitas modal kerja** = 126.285.531,01 + 1.516.840.622,90 + 221.136.683,94 + THR 1.584.541.666,67 + gaji 360.058.064,52 + BPJS 57.381.774,19 + bonus 114.038.333,33 + 668.000.000,00 + PPh 128.991.762,21 + PPN 393.658.913,07 + 38.000.000,00 + titipan 359.318.709,68 + pemilik media 6.674.531.612,90 + uang muka pengiklan 943.548.387,10 + utang biaya 3.677.870.867,21 + liabilitas kontrak 0,00 = **16.864.202.928,72**.

### 3.11 Arus kas dan neraca (K-71, K-102, K-103)
- **Operasi** = 574.243.520,56 + 94.916.666,67 + (−2.000.000,00) − 0,00 − (20.439.320.673,44 − 22.206.150.000,00) + (16.864.202.928,72 − 17.505.616.130,00) − 0,00 = **1.792.576.312,51**.
- **Investasi** = 0,00 − 360.000.000,00 = **−360.000.000,00**. **Pendanaan sebelum rekening koran** = 0,00 − 60.000.000,00 − 0,00 + 0,00 − 0,00 = **−60.000.000,00**.
- Kas sebelum rekening koran 5.000.000.000,00 + 1.792.576.312,51 + (−360.000.000,00) + (−60.000.000,00) = 6.372.576.312,51; penarikan (pelunasan) −3.000.000.000,00; **kas akhir 3.372.576.312,51**; saldo rekening koran 0,00.
- **Aset** = 3.372.576.312,51 + 20.439.320.673,44 + (5.160.000.000,00 − 3.030.916.666,67) + AdP 360.000.000,00 + hak guna 0,00 + pajak tangguhan 12.000.000,00 = **26.312.980.319,29**.
- **Liabilitas** = 16.864.202.928,72 + 2.340.000.000,00 + 0,00 + 0,00 = **19.204.202.928,72**. **Ekuitas** = 5.000.000.000,00 + 2.108.777.390,56 + (0,00) = **7.108.777.390,56**. Selisih 0.

## 4. Februari 2027 (28 hari kalender, 19 hari kerja, indeks inflasi 1,010024)

### 4.1 Pendapatan engine media (K-11 sampai K-16, K-20)
| Kanal | NTB = unit × nilai | Komisi | Rebate | Fee kinerja | Refund | Komisi batal | Komisi neto | Pengurang promo | Pendapatan neto | Tagihan kredit = (NTB − refund + fee) × porsi |
|---|---|---|---|---|---|---|---|---|---|---|
| media televisi | 230 × 20.000.000 = 4.600.000.000,00 | 368.000.000,00 | 92.000.000,00 | 0,00 | 92.000.000,00 | 7.360.000,00 | 452.640.000,00 | 0,00 | 452.640.000,00 | 4.508.000.000,00 × 85% = 3.831.800.000,00 |
| media digital dan performa | 40.000 × 40.000 = 1.600.000.000,00 | 112.000.000,00 | 16.000.000,00 | 48.000.000,00 | 24.000.000,00 | 1.680.000,00 | 126.320.000,00 | 16.000.000,00 | 158.320.000,00 | 1.624.000.000,00 × 60% = 974.400.000,00 |
| media luar ruang | 78 × 50.000.000 = 3.900.000.000,00 | 0,00 | 0,00 | 0,00 | 39.000.000,00 | 0,00 | 0,00 | 0,00 | 3.861.000.000,00 | 3.861.000.000,00 × 50% = 1.930.500.000,00 |
| media cetak dan radio | 125 × 15.000.000 = 1.875.000.000,00 | 187.500.000,00 | 28.125.000,00 | 0,00 | 18.750.000,00 | 1.875.000,00 | 213.750.000,00 | 0,00 | 213.750.000,00 | 1.856.250.000,00 × 70% = 1.299.375.000,00 |

### 4.2 Dana titipan, refund, dan utang pemilik media (K-21 sampai K-23)
| Kanal agen | Refund dibayar | Piutang refund = dibayar × hari ÷ hari kalender | Refund dikonfirmasi | Dana diterima | Komisi dipotong | Setoran = awal + diterima − dikonfirmasi − komisi − target | Saldo titipan | Kewajiban kredit baru | Saldo utang pemilik media |
|---|---|---|---|---|---|---|---|---|---|
| media televisi | 13.800.000,00 | 13.800.000,00 × 21 ÷ 28 = 10.350.000,00 | 13.412.903,23 + 13.800.000,00 − 10.350.000,00 = 16.862.903,23 | 690.000.000,00 | 67.896.000,00 | 143.965.161,29 + 690.000.000,00 − 16.862.903,23 − 67.896.000,00 − 111.090.000,00 = 638.116.258,06 | 111.090.000,00 | (4.600.000.000,00 − 92.000.000,00 − 452.640.000,00) × 85% = 3.447.056.000,00 | × 30 ÷ 28 = 3.693.274.285,71 |
| media digital dan performa | 9.600.000,00 | 9.600.000,00 × 14 ÷ 28 = 4.800.000,00 | 5.419.354,84 + 9.600.000,00 − 4.800.000,00 = 10.219.354,84 | 640.000.000,00 | 50.528.000,00 | 71.307.096,77 + 640.000.000,00 − 10.219.354,84 − 50.528.000,00 − 63.157.714,29 = 587.402.027,65 | 63.157.714,29 | (1.600.000.000,00 − 24.000.000,00 − 126.320.000,00) × 60% = 869.808.000,00 | × 20 ÷ 28 = 621.291.428,57 |
| media cetak dan radio | 5.625.000,00 | 5.625.000,00 × 14 ÷ 28 = 2.812.500,00 | 3.251.612,90 + 5.625.000,00 − 2.812.500,00 = 6.064.112,90 | 562.500.000,00 | 64.125.000,00 | 144.046.451,61 + 562.500.000,00 − 6.064.112,90 − 64.125.000,00 − 124.593.750,00 = 511.763.588,71 | 124.593.750,00 | (1.875.000.000,00 − 18.750.000,00 − 213.750.000,00) × 70% = 1.149.750.000,00 | × 25 ÷ 28 = 1.026.562.500,00 |

### 4.3 Blok titik reklame dan biaya langsung media (K-26, K-28 sampai K-29c)
- Unit dipakai 78 × (1 − 1%) = 77,22; hangus 24,909677 × 3% = 0,74729; target stok 35,357143; dibeli 77,22 + 0,74729 + 35,357143 − 24,909677 = 88,414756; stok akhir 35,357143.
- Nilai pembelian 3.359.760.718,89; harga rata-rata (946.567.741,94 + 3.359.760.718,89) ÷ (24,909677 + 88,414756) = 38.000.000,00; blok terjual 2.934.360.000,00; hangus 28.397.032,26; saldo blok 1.343.571.428,57.
- Deposit 0,00 + 300.000.000,00 − dipakai min(tersedia; 25% pembelian 839.940.179,72) = 300.000.000,00, saldo 0,00. Biaya pemasangan 4.000.000 × 77,22 × 1,010024 = 311.976.213,12.
- Utang biaya langsung (3.359.760.718,89 − 300.000.000,00 + 311.976.213,12) × 1,099 × 30 ÷ 28 = 3.970.220.237,45. Uang muka pengiklan = NTB prinsipal bulan berikut yang tidak dijual kredit = 5.000.000.000,00 × (1 − 50%) = 2.500.000.000,00; × 15 ÷ 28 = 1.339.285.714,29. Selisih tagihan: media televisi 4.600.000,00; media cetak dan radio 3.750.000,00.

### 4.4 Engine kreatif: volume, pendapatan, tagihan (K-112 sampai K-119)
| Lini | Ditagih | Dikerjakan | Kotor | Diskon | Potongan KPI | Neto | Biaya dinas | Ditagih ulang = dinas × porsi × ditagih ÷ dikerjakan | Subkon | Biaya lain | Bahan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| retainer kreatif bulanan | 14 | 14 | 1.120.000.000,00 | 56.000.000,00 | 0,00 | 1.064.000.000,00 | 10.605.252,00 | 0,00 | 56.561.344,00 | 0,00 | 20.793.640,00 |
| proyek kampanye dan produksi konten | 6 | 6 | 1.200.000.000,00 | 0,00 | 24.000.000,00 | 1.176.000.000,00 | 42.421.008,00 | 25.452.604,80 | 393.909.360,00 | 12.000.000,00 | 91.711.200,00 |

| Kanal | Aset kontrak akhir | Diakui dari uang muka | Liabilitas kontrak akhir | Dasar tagihan | Dasar piutang = dasar tagihan × (1 − internal) | Dasar PPN = (dasar tagihan + uang muka diterima) × (1 − internal) |
|---|---|---|---|---|---|---|
| retainer kreatif | 1.064.000.000,00 × 5 ÷ 28 = 190.000.000,00 | min(0,00 + 0,00; 1.064.000.000,00) = 0,00 | 0,00 | 1.064.000.000,00 − (190.000.000,00 − 171.612.903,23) − 0,00 = 1.045.612.903,23 | 1.045.612.903,23 | 1.045.612.903,23 |
| fee proyek kampanye | 1.176.000.000,00 × 20 ÷ 28 = 840.000.000,00 | min(0,00 + 0,00; 1.176.000.000,00) = 0,00 | 0,00 | 1.176.000.000,00 − (840.000.000,00 − 1.517.419.354,84) − 0,00 = 1.853.419.354,84 | 1.797.816.774,19 | 1.797.816.774,19 |

### 4.5 Jam, utilisasi, bahan (K-110, K-120 sampai K-125)
| Peran | Jam reguler = (orang + harian) × jam × hadir | Jam kapasitas | Jam dibutuhkan | Utilisasi |
|---|---|---|---|---|
| perencana strategi dan media | (10,4 + 0) × 8 × 18 = 1.497,6 | 1.497,6 | 929,6 | 0,620726 |
| kreator dan desainer | (40 + 4) × 8 × 17,5 = 6.160 | 6.360 | 3.771,6 | 0,612273 |
| manajer akun | (9,6 + 0) × 8 × 18 = 1.382,4 | 1.422,4 | 1.003,8 | 0,726128 |

- Peran penentu manajer akun 0,726128472. Terserap = min(1; 5.705 ÷ 9.280) = 0,614762931. Jam orang 3.487,4 / 2.217,6; jam alat 2.105,32 / 1.551,84.
- Bahan: pakai 321,4424, target stok 482,187143, dibeli 596,247349 × 350.000 = 208.686.572,26; harga rata-rata (72.583.767,74 + 208.686.572,26) ÷ (207,382194 + 596,247349) = 350.000,000000; saldo akhir 482,187143 satuan, 168.765.500,00.

### 4.6 SDM, aset, sewa (H, I, J)
| Kelompok | Orang | Gaji bulanan | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 80 | 1.399.200.000,00 | 54.950.400,00 | 106.000.000,00 | 53.000.000,00 | 112.148.800,00 | 1.725.299.200,00 | 259.669.714,29 | 40.053.142,86 | 1.112.000.000,00 | 0,00 |
| TIDAK_LANGSUNG | 8 | 75.684.000,00 | 0,00 | 6.006.666,67 | 3.003.333,33 | 7.597.232,00 | 92.291.232,00 | 13.515.000,00 | 2.713.297,14 | 63.013.333,33 | 0,00 |
| STAF_PABRIK | 8 | 237.440.000,00 | 0,00 | 19.786.666,67 | 19.786.666,67 | 16.219.776,00 | 293.233.109,33 | 42.400.000,00 | 5.792.777,14 | 207.573.333,33 | 0,00 |
| JUAL | 10 | 137.800.000,00 | 0,00 | 11.483.333,33 | 11.483.333,33 | 13.056.120,00 | 173.822.786,67 | 24.607.142,86 | 4.662.900,00 | 102.115.000,00 | 0,00 |
| UMUM | 20 | 307.400.000,00 | 0,00 | 25.616.666,67 | 25.616.666,67 | 27.555.960,00 | 386.189.293,33 | 54.892.857,14 | 9.841.414,29 | 268.733.333,33 | 0,00 |

- Upah harian: media 304 jam × 63.600 = 19.334.400,00; kreatif 560 jam × 63.600 = 35.616.000,00. Orang pitch 2.
- Penyusutan: komputer dan peralatan studio kreatif 75.000.000,00; kendaraan produksi 6.666.666,67; sistem manajemen aset digital 12.500.000,00; kendaraan pemasaran 3.250.000,00; peralatan kantor 10.000.000,00; hak guna 38.531.086,26. Menurut tujuan: PABRIK 132.697.752,93, JUAL 3.250.000,00, UMUM 10.000.000,00.
- Sewa: awal 0,00 + tambahan 1.387.119.105,42 + bunga 0,00 − bayar 45.000.000,00 = 1.342.119.105,42; hak guna 1.348.588.019,16. Dibayar di muka: 78.000.000,00 + 0,00 − 12.000.000,00 = 66.000.000,00.

### 4.7 Pool dan beban pokok engine media (K-30 sampai K-37)
Jam layanan 2.438 ÷ jam tersedia 3.344 = utilisasi 0,729066986.

Faktor serap 0,857725865.

| Pool | Isi dasar | Variabel | Tetap | Bertarif | Basis | Alokasi media televisi | Alokasi media digital dan performa | Alokasi media luar ruang | Alokasi media cetak dan radio |
|---|---|---|---|---|---|---|---|---|---|
| upah tidak langsung | 23.072.808,00 | 6.921.842,40 | 16.150.965,60 | 0,00 | jam | 7.839.601,26 | 6.817.044,58 | 3.987.971,08 | 2.130.326,43 |
| gaji staf layanan | 73.308.277,33 | 0,00 | 73.308.277,33 | 0,00 | jam | 23.727.700,23 | 20.632.782,81 | 12.070.177,95 | 6.447.744,63 |
| penyusutan ruang dan peralatan layanan | 33.174.438,23 | 0,00 | 33.174.438,23 | 0,00 | luas | 6.323.238,61 | 9.484.857,91 | 4.742.428,96 | 7.904.048,26 |
| sistem reservasi dan distribusi | 40.400.960,00 | 20.200.480,00 | 20.200.480,00 | 2.450.298,02 | unit | 213.469,18 | 37.125.075,25 | 72.393,90 | 116.015,86 |
| pusat layanan pelanggan | 15.150.360,00 | 6.060.144,00 | 9.090.216,00 | 19.699.508,10 | jam | 5.229.078,26 | 4.547.024,57 | 2.660.009,38 | 1.420.945,18 |
| biaya tetap gerbang pembayaran dan bank | 5.050.120,00 | 0,00 | 5.050.120,00 | 0,00 | unit | 24.640,08 | 4.285.230,92 | 8.356,20 | 13.391,35 |
| pemeliharaan platform dan konten | 30.300.720,00 | 0,00 | 30.300.720,00 | 0,00 | sistem | 9.625.818,99 | 6.696.221,91 | 6.528.816,36 | 3.138.854,02 |
| asuransi dan jaminan usaha perjalanan | 12.120.288,00 | 0,00 | 12.120.288,00 | 0,00 | unit | 59.136,19 | 10.284.554,22 | 20.054,88 | 32.139,23 |
| utilitas dan perawatan ruang layanan | 18.180.432,00 | 0,00 | 18.180.432,00 | 0,00 | luas | 3.465.294,84 | 5.197.942,26 | 2.598.971,13 | 4.331.618,55 |

| Anggota | Upah langsung | Alokasi pool | Bagian bertarif | Overhead | Beban pokok langsung |
|---|---|---|---|---|---|
| media televisi | 162.764.075,47 | 56.507.977,65 | 7.447.714,97 | 63.955.692,62 | 231.319.768,09 |
| media digital dan performa | 141.533.978,67 | 105.070.734,43 | 8.888.211,20 | 113.958.945,63 | 255.492.924,30 |
| media luar ruang | 82.797.377,52 | 32.689.179,82 | 3.786.256,77 | 36.475.436,59 | 3.394.006.059,49 |
| media cetak dan radio | 44.229.368,33 | 25.535.083,51 | 2.027.623,18 | 27.562.706,69 | 75.542.075,02 |

Beban menganggur 30.955.428,16. **Beban pokok engine = 3.987.316.255,06**.

### 4.8 Pool dan beban pokok engine kreatif (K-129 sampai K-137)
Faktor serap 0,854268791.

| Pool | Isi dasar | Variabel | Tetap | Bertarif | Basis | Alokasi retainer kreatif bulanan | Alokasi proyek kampanye dan produksi konten |
|---|---|---|---|---|---|---|---|
| upah tidak langsung | 69.218.424,00 | 13.843.684,80 | 55.374.739,20 | 0,00 | orang | 37.379.424,14 | 23.769.172,16 |
| gaji staf penyelia | 219.924.832,00 | 0,00 | 219.924.832,00 | 0,00 | orang | 114.845.748,83 | 73.029.171,48 |
| penyusutan peralatan layanan | 99.523.314,70 | 0,00 | 99.523.314,70 | 0,00 | alat | 48.943.331,49 | 36.076.330,22 |
| pemeliharaan dan kalibrasi peralatan | 15.150.360,00 | 6.060.144,00 | 9.090.216,00 | 11.081.458,12 | alat | 7.959.011,69 | 5.866.620,14 |
| kendaraan operasional | 12.120.288,00 | 6.060.144,00 | 6.060.144,00 | 5.762.186,92 | orang | 6.869.130,18 | 4.368.005,70 |
| akreditasi dan lisensi layanan | 45.451.080,00 | 0,00 | 45.451.080,00 | 0,00 | unit | 27.179.207,41 | 11.648.231,75 |
| utilitas operasi | 20.200.480,00 | 10.100.240,00 | 10.100.240,00 | 9.234.548,43 | alat | 10.781.483,87 | 7.947.075,94 |
| asuransi operasi dan tanggung gugat | 8.080.192,00 | 0,00 | 8.080.192,00 | 0,00 | orang | 4.219.513,06 | 2.683.142,79 |
| pelatihan dan sertifikasi personel | 10.100.240,00 | 0,00 | 10.100.240,00 | 0,00 | orang | 5.274.391,33 | 3.353.928,49 |
| pemeliharaan fasilitas operasi | 9.090.216,00 | 0,00 | 9.090.216,00 | 0,00 | luas | 2.912.057,94 | 4.853.429,89 |

| Anggota | Upah langsung | Alokasi pool | Bagian bertarif | Overhead | Beban pokok langsung |
|---|---|---|---|---|---|
| retainer kreatif bulanan | 486.272.233,03 | 266.363.299,94 | 15.217.688,20 | 281.580.988,14 | 855.813.457,17 |
| proyek kampanye dan produksi konten | 309.215.261,79 | 173.595.108,56 | 10.860.505,27 | 184.455.613,82 | 1.033.712.443,61 |

Beban menganggur 68.901.018,20; tenaga menganggur 1.293.974.400,00 × (1 − 0,614762931) = 498.486.905,17. **Beban pokok engine = 2.456.913.824,16**.

### 4.9 Laba rugi (K-142, F, G, K-100)
- **Pendapatan bersih** = pendapatan neto enam kanal 6.925.710.000,00 + tagihan ulang dinas 25.452.604,80 − internal 35.280.000,00 = **6.915.882.604,80**.
- **Beban pokok** = 3.987.316.255,06 + 2.456.913.824,16 − 35.280.000,00 = **6.408.950.079,22**; laba kotor 506.932.525,58.
- **Beban penjualan** = komisi 23.520.000,00 + promosi 40.400.960,00 + SDM JUAL 173.822.786,67 + penyusutan JUAL 3.250.000,00 + kerugian piutang −3.212.328,48 + khusus engine 10.000.000,00 = **247.781.418,19**.
- **Beban umum** = tunai 133.323.168,00 + SDM UMUM 386.189.293,33 + penyusutan UMUM 10.000.000,00 + imbalan kerja 18.000.000,00 + amortisasi dibayar di muka 12.000.000,00 + biaya bersama 5.000.000,00 = **564.512.461,33**.
- Lain-lain = 0,00 + 3.000.000,00 − 8.000.000,00 = −5.000.000,00. **Laba usaha −310.361.353,94**; penyusutan 145.947.752,93; EBITDA −164.413.601,02.
- Beban keuangan = 19.500.000,00 + 0,00 + 0,00 − 3.000.000,00 = 16.500.000,00. **Laba sebelum pajak −326.861.353,94**.
- PPh: (394.373.928,83 + 11.000.000,00 − 50.000.000) = 355.373.928,83, × 22% = 78.182.264,34; beban kini 78.182.264,34 − 148.991.762,21 = −70.809.497,87; tangguhan −2.000.000,00. **Laba bersih −254.051.856,08**; OCI 0,00.

### 4.10 Pajak dan modal kerja (L, M)
| Kanal | Dasar piutang tanpa PPN | PPN di dalam piutang | Hari | Piutang = (dasar + PPN) × hari ÷ hari kalender | Cadangan | Dasar PPN keluaran |
|---|---|---|---|---|---|---|
| media televisi | 3.831.800.000,00 | 42.321.840,00 | 45 | 6.226.267.242,86 | 31.131.336,21 | 452.640.000,00 |
| media digital dan performa | 974.400.000,00 | 11.505.120,00 | 40 | 1.408.435.885,71 | 11.267.487,09 | 174.320.000,00 |
| media luar ruang | 1.930.500.000,00 | 212.355.000,00 | 30 | 2.295.916.071,43 | 22.959.160,71 | 3.861.000.000,00 |
| media cetak dan radio | 1.299.375.000,00 | 16.458.750,00 | 45 | 2.114.732.812,50 | 21.147.328,13 | 213.750.000,00 |
| retainer kreatif | 1.045.612.903,23 | 115.017.419,35 | 30 | 1.243.532.488,48 | 6.217.662,44 | 1.045.612.903,23 |
| fee proyek kampanye | 1.797.816.774,19 | 197.759.845,16 | 45 | 3.207.176.709,68 | 32.071.767,10 | 1.797.816.774,19 |

- PPN keluaran = (7.545.139.677,42 + 25.452.604,80) × 11% = 832.765.151,04.
- Overhead tunai = media 143.352.686,12 + kreatif 661.768.013,47 = 805.120.699,58. Dasar non-bahan = 133.323.168,00 + 805.120.699,58 + 40.400.960,00 + 10.000.000,00 = 988.844.827,58.
- PPN masukan = (bahan bersih 208.686.572,26 − 35.280.000,00 = 173.406.572,26; + 988.844.827,58 + capex 240.000.000,00 + blok dan pemasangan 3.671.736.932,01) × 11% × 90% = 502.324.844,85.
- **Saldo PPN** = 393.658.913,07 + 832.765.151,04 − 502.324.844,85 − setoran 393.658.913,07 = **330.440.306,19**. **Utang PPh** = 128.991.762,21 + −70.809.497,87 − 80.000.000,00 − 0,00 = **−21.817.735,66**.
- Utang bahan 204.186.238,83; utang lain-lain 1.164.364.784,48; akrual (133.323.168,00 + 805.120.699,58) × 5 ÷ 28 = 167.579.262,07; imbalan kerja 646.000.000,00; provisi 46.000.000,00.
- **Aset modal kerja** = 16.496.061.210,66 − 124.794.741,68 + persediaan 1.512.336.928,57 + piutang refund 17.962.500,00 + deposit 0,00 + aset kontrak 1.030.000.000,00 + uang muka dinas 9.468.975,00 + uang muka pemasok 20.000.000,00 + dibayar di muka 66.000.000,00 = **19.027.034.872,55**.
- **Liabilitas modal kerja** = 204.186.238,83 + 1.164.364.784,48 + 167.579.262,07 + THR 1.753.435.000,00 + gaji 395.084.714,29 + BPJS 63.063.531,43 + bonus 0,00 + 646.000.000,00 + PPh −21.817.735,66 + PPN 330.440.306,19 + 46.000.000,00 + titipan 298.841.464,29 + pemilik media 5.341.128.214,29 + uang muka pengiklan 1.339.285.714,29 + utang biaya 3.970.220.237,45 + liabilitas kontrak 0,00 = **15.697.811.731,93**.

### 4.11 Arus kas dan neraca (K-71, K-102, K-103)
- **Operasi** = −254.051.856,08 + 145.947.752,93 + (−2.000.000,00) − 0,00 − (19.027.034.872,55 − 20.439.320.673,44) + (15.697.811.731,93 − 16.864.202.928,72) − 0,00 = **135.790.500,95**.
- **Investasi** = 0,00 − 240.000.000,00 = **−240.000.000,00**. **Pendanaan sebelum rekening koran** = 0,00 − 60.000.000,00 − 45.000.000,00 + 0,00 − 0,00 = **−105.000.000,00**.
- Kas sebelum rekening koran 3.372.576.312,51 + 135.790.500,95 + (−240.000.000,00) + (−105.000.000,00) = 3.163.366.813,47; penarikan (pelunasan) 0,00; **kas akhir 3.163.366.813,47**; saldo rekening koran 0,00.
- **Aset** = 3.163.366.813,47 + 19.027.034.872,55 + (5.760.000.000,00 − 3.138.333.333,33) + AdP 0,00 + hak guna 1.348.588.019,16 + pajak tangguhan 14.000.000,00 = **26.174.656.371,84**.
- **Liabilitas** = 15.697.811.731,93 + 2.280.000.000,00 + 0,00 + 1.342.119.105,42 = **19.319.930.837,36**. **Ekuitas** = 5.000.000.000,00 + 1.854.725.534,49 + (0,00) = **6.854.725.534,49**. Selisih 0.

## 5. Maret 2027 (31 hari kalender, 21 hari kerja, indeks inflasi 1,01507412)

### 5.1 Pendapatan engine media (K-11 sampai K-16, K-20)
| Kanal | NTB = unit × nilai | Komisi | Rebate | Fee kinerja | Refund | Komisi batal | Komisi neto | Pengurang promo | Pendapatan neto | Tagihan kredit = (NTB − refund + fee) × porsi |
|---|---|---|---|---|---|---|---|---|---|---|
| media televisi | 340 × 23.000.000 = 7.820.000.000,00 | 625.600.000,00 | 156.400.000,00 | 0,00 | 156.400.000,00 | 12.512.000,00 | 769.488.000,00 | 0,00 | 769.488.000,00 | 7.663.600.000,00 × 85% = 6.514.060.000,00 |
| media digital dan performa | 60.000 × 42.000 = 2.520.000.000,00 | 176.400.000,00 | 25.200.000,00 | 72.000.000,00 | 37.800.000,00 | 2.646.000,00 | 198.954.000,00 | 12.600.000,00 | 258.354.000,00 | 2.554.200.000,00 × 60% = 1.532.520.000,00 |
| media luar ruang | 100 × 50.000.000 = 5.000.000.000,00 | 0,00 | 0,00 | 0,00 | 50.000.000,00 | 0,00 | 0,00 | 0,00 | 4.950.000.000,00 | 4.950.000.000,00 × 50% = 2.475.000.000,00 |
| media cetak dan radio | 180 × 15.000.000 = 2.700.000.000,00 | 270.000.000,00 | 40.500.000,00 | 0,00 | 27.000.000,00 | 2.700.000,00 | 307.800.000,00 | 0,00 | 307.800.000,00 | 2.673.000.000,00 × 70% = 1.871.100.000,00 |

### 5.2 Dana titipan, refund, dan utang pemilik media (K-21 sampai K-23)
| Kanal agen | Refund dibayar | Piutang refund = dibayar × hari ÷ hari kalender | Refund dikonfirmasi | Dana diterima | Komisi dipotong | Setoran = awal + diterima − dikonfirmasi − komisi − target | Saldo titipan | Kewajiban kredit baru | Saldo utang pemilik media |
|---|---|---|---|---|---|---|---|---|---|
| media televisi | 23.460.000,00 | 23.460.000,00 × 21 ÷ 31 = 15.892.258,06 | 10.350.000,00 + 23.460.000,00 − 15.892.258,06 = 17.917.741,94 | 1.173.000.000,00 | 115.423.200,00 | 111.090.000,00 + 1.173.000.000,00 − 17.917.741,94 − 115.423.200,00 − 170.576.903,23 = 980.172.154,84 | 170.576.903,23 | (7.820.000.000,00 − 156.400.000,00 − 769.488.000,00) × 85% = 5.859.995.200,00 | × 30 ÷ 31 = 5.670.963.096,77 |
| media digital dan performa | 15.120.000,00 | 15.120.000,00 × 14 ÷ 31 = 6.828.387,10 | 4.800.000,00 + 15.120.000,00 − 6.828.387,10 = 13.091.612,90 | 1.008.000.000,00 | 79.581.600,00 | 63.157.714,29 + 1.008.000.000,00 − 13.091.612,90 − 79.581.600,00 − 89.846.941,94 = 888.637.559,45 | 89.846.941,94 | (2.520.000.000,00 − 37.800.000,00 − 198.954.000,00) × 60% = 1.369.947.600,00 | × 20 ÷ 31 = 883.837.161,29 |
| media cetak dan radio | 8.100.000,00 | 8.100.000,00 × 14 ÷ 31 = 3.658.064,52 | 2.812.500,00 + 8.100.000,00 − 3.658.064,52 = 7.254.435,48 | 810.000.000,00 | 92.340.000,00 | 124.593.750,00 + 810.000.000,00 − 7.254.435,48 − 92.340.000,00 − 162.052.258,06 = 672.947.056,45 | 162.052.258,06 | (2.700.000.000,00 − 27.000.000,00 − 307.800.000,00) × 70% = 1.655.640.000,00 | × 25 ÷ 31 = 1.335.193.548,39 |

### 5.3 Blok titik reklame dan biaya langsung media (K-26, K-28 sampai K-29c)
- Unit dipakai 100 × (1 − 1%) = 99; hangus 35,357143 × 3% = 1,060714; target stok 31,935484; dibeli 99 + 1,060714 + 31,935484 − 35,357143 = 96,639055; stok akhir 31,935484.
- Nilai pembelian 3.672.284.101,38; harga rata-rata (1.343.571.428,57 + 3.672.284.101,38) ÷ (35,357143 + 96,639055) = 38.000.000,00; blok terjual 3.762.000.000,00; hangus 40.307.142,86; saldo blok 1.213.548.387,10.
- Deposit 0,00 + 0,00 − dipakai min(tersedia; 25% pembelian 918.071.025,35) = 0,00, saldo 0,00. Biaya pemasangan 4.000.000 × 99 × 1,01507412 = 401.969.351,52.
- Utang biaya langsung (3.672.284.101,38 − 0,00 + 401.969.351,52) × 1,099 × 30 ÷ 31 = 4.333.165.688,46. Uang muka pengiklan = NTB prinsipal bulan berikut yang tidak dijual kredit = 5.000.000.000,00 × (1 − 50%) = 2.500.000.000,00; × 15 ÷ 31 = 1.209.677.419,35. Selisih tagihan: media televisi 7.820.000,00; media cetak dan radio 5.400.000,00.

### 5.4 Engine kreatif: volume, pendapatan, tagihan (K-112 sampai K-119)
| Lini | Ditagih | Dikerjakan | Kotor | Diskon | Potongan KPI | Neto | Biaya dinas | Ditagih ulang = dinas × porsi × ditagih ÷ dikerjakan | Subkon | Biaya lain | Bahan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| retainer kreatif bulanan | 15 | 15 | 1.200.000.000,00 | 60.000.000,00 | 0,00 | 1.140.000.000,00 | 11.419.583,85 | 0,00 | 60.904.447,20 | 0,00 | 22.639.071,09 |
| proyek kampanye dan produksi konten | 13 | 14 | 2.730.000.000,00 | 0,00 | 54.600.000,00 | 2.675.400.000,00 | 99.477.263,76 | 55.423.046,95 | 923.717.449,20 | 0,00 | 217.452.307,45 |

| Kanal | Aset kontrak akhir | Diakui dari uang muka | Liabilitas kontrak akhir | Dasar tagihan | Dasar piutang = dasar tagihan × (1 − internal) | Dasar PPN = (dasar tagihan + uang muka diterima) × (1 − internal) |
|---|---|---|---|---|---|---|
| retainer kreatif | 1.140.000.000,00 × 5 ÷ 31 = 183.870.967,74 | min(0,00 + 0,00; 1.140.000.000,00) = 0,00 | 0,00 | 1.140.000.000,00 − (183.870.967,74 − 190.000.000,00) − 0,00 = 1.146.129.032,26 | 1.146.129.032,26 | 1.146.129.032,26 |
| fee proyek kampanye | 2.675.400.000,00 × 20 ÷ 31 = 1.726.064.516,13 | min(0,00 + 900.000.000,00; 2.675.400.000,00) = 900.000.000,00 | 0,00 | 2.675.400.000,00 − (1.726.064.516,13 − 840.000.000,00) − 900.000.000,00 = 889.335.483,87 | 862.655.419,35 | 1.735.655.419,35 |

### 5.5 Jam, utilisasi, bahan (K-110, K-120 sampai K-125)
| Peran | Jam reguler = (orang + harian) × jam × hadir | Jam kapasitas | Jam dibutuhkan | Utilisasi |
|---|---|---|---|---|
| perencana strategi dan media | (10,4 + 0) × 8 × 20 = 1.664 | 1.664 | 1.420 | 0,853365 |
| kreator dan desainer | (40 + 4) × 8 × 19,5 = 6.864 | 7.064 | 5.991,4 | 0,872873 |
| manajer akun | (9,6 + 0) × 8 × 20 = 1.536 | 1.576 | 1.499,5 | 0,976237 |

- Peran penentu manajer akun 0,976236979. Terserap = min(1; 8.910,9 ÷ 10.304) = 0,864800078. Jam orang 3.736,5 / 5.174,4; jam alat 2.255,7 / 3.620,96.
- Bahan: pakai 675,062, target stok 435,523871, dibeli 628,398728 × 360.000 = 226.223.542,12; harga rata-rata (168.765.500,00 + 226.223.542,12) ÷ (482,187143 + 628,398728) = 355.658,263305; saldo akhir 435,523871 satuan, 154.897.663,58.

### 5.6 SDM, aset, sewa (H, I, J)
| Kelompok | Orang | Gaji bulanan | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 80 | 1.399.200.000,00 | 61.056.000,00 | 106.000.000,00 | 53.000.000,00 | 112.148.800,00 | 1.731.404.800,00 | 235.525.161,29 | 36.177.032,26 | 0,00 | 53.000.000,00 |
| TIDAK_LANGSUNG | 8 | 75.684.000,00 | 0,00 | 6.006.666,67 | 3.003.333,33 | 7.597.232,00 | 92.291.232,00 | 12.207.096,77 | 2.450.720,00 | 0,00 | 3.003.333,33 |
| STAF_PABRIK | 8 | 237.440.000,00 | 0,00 | 19.786.666,67 | 19.786.666,67 | 16.219.776,00 | 293.233.109,33 | 38.296.774,19 | 5.232.185,81 | 0,00 | 19.786.666,67 |
| JUAL | 12 | 165.360.000,00 | 0,00 | 13.780.000,00 | 13.780.000,00 | 15.667.344,00 | 208.587.344,00 | 26.670.967,74 | 5.053.981,94 | 0,00 | 13.780.000,00 |
| UMUM | 20 | 307.400.000,00 | 0,00 | 25.616.666,67 | 25.616.666,67 | 27.555.960,00 | 386.189.293,33 | 49.580.645,16 | 8.889.019,35 | 0,00 | 25.616.666,67 |

- Upah harian: media 336 jam × 63.600 = 21.369.600,00; kreatif 624 jam × 63.600 = 39.686.400,00. Orang pitch 4.
- Penyusutan: komputer dan peralatan studio kreatif 75.000.000,00; kendaraan produksi 6.666.666,67; sistem manajemen aset digital 12.500.000,00; kendaraan pemasaran 0,00; peralatan kantor 10.000.000,00; hak guna 38.531.086,26. Menurut tujuan: PABRIK 132.697.752,93, JUAL 0,00, UMUM 10.000.000,00.
- Sewa: awal 1.342.119.105,42 + tambahan 0,00 + bunga 12.302.758,47 − bayar 45.000.000,00 = 1.309.421.863,89; hak guna 1.310.056.932,90. Dibayar di muka: 66.000.000,00 + 0,00 − 12.000.000,00 = 54.000.000,00.

### 5.7 Pool dan beban pokok engine media (K-30 sampai K-37)
Jam layanan 3.520 ÷ jam tersedia 3.696 = utilisasi 0,952380952.

Faktor serap 1.

| Pool | Isi dasar | Variabel | Tetap | Bertarif | Basis | Alokasi media televisi | Alokasi media digital dan performa | Alokasi media luar ruang | Alokasi media cetak dan radio |
|---|---|---|---|---|---|---|---|---|---|
| upah tidak langsung | 23.072.808,00 | 6.921.842,40 | 16.150.965,60 | 0,00 | jam | 8.914.494,00 | 7.865.730,00 | 3.932.865,00 | 2.359.719,00 |
| gaji staf layanan | 73.308.277,33 | 0,00 | 73.308.277,33 | 0,00 | jam | 28.323.652,61 | 24.991.458,18 | 12.495.729,09 | 7.497.437,45 |
| penyusutan ruang dan peralatan layanan | 33.174.438,23 | 0,00 | 33.174.438,23 | 0,00 | luas | 7.372.097,38 | 11.058.146,08 | 5.529.073,04 | 9.215.121,73 |
| sistem reservasi dan distribusi | 40.602.964,80 | 20.301.482,40 | 20.301.482,40 | 3.692.027,59 | unit | 227.730,25 | 40.187.691,98 | 66.979,49 | 120.563,08 |
| pusat layanan pelanggan | 15.226.111,80 | 6.090.444,72 | 9.135.667,08 | 30.371.017,67 | jam | 5.882.815,92 | 5.190.719,93 | 2.595.359,97 | 1.557.215,98 |
| biaya tetap gerbang pembayaran dan bank | 5.075.370,60 | 0,00 | 5.075.370,60 | 0,00 | unit | 28.466,28 | 5.023.461,50 | 8.372,44 | 15.070,38 |
| pemeliharaan platform dan konten | 30.452.223,60 | 0,00 | 30.452.223,60 | 0,00 | sistem | 11.659.635,16 | 8.230.330,70 | 6.858.608,92 | 3.703.648,82 |
| asuransi dan jaminan usaha perjalanan | 12.180.889,44 | 0,00 | 12.180.889,44 | 0,00 | unit | 68.319,08 | 12.056.307,59 | 20.093,85 | 36.168,92 |
| utilitas dan perawatan ruang layanan | 18.271.334,16 | 0,00 | 18.271.334,16 | 0,00 | luas | 4.060.296,48 | 6.090.444,72 | 3.045.222,36 | 5.075.370,60 |

| Anggota | Upah langsung | Alokasi pool | Bagian bertarif | Overhead | Beban pokok langsung |
|---|---|---|---|---|---|
| media televisi | 167.237.963,64 | 66.537.507,17 | 11.754.964,34 | 78.292.471,51 | 253.350.435,14 |
| media digital dan performa | 147.562.909,09 | 120.694.290,69 | 14.008.022,86 | 134.702.313,55 | 282.265.222,64 |
| media luar ruang | 73.781.454,55 | 34.552.304,14 | 5.182.968,46 | 39.735.272,60 | 4.317.793.221,52 |
| media cetak dan radio | 44.268.872,73 | 29.580.315,96 | 3.117.089,61 | 32.697.405,57 | 82.366.278,30 |

Beban menganggur 0,00. **Beban pokok engine = 4.935.775.157,60**.

### 5.8 Pool dan beban pokok engine kreatif (K-129 sampai K-137)
Faktor serap 1.

| Pool | Isi dasar | Variabel | Tetap | Bertarif | Basis | Alokasi retainer kreatif bulanan | Alokasi proyek kampanye dan produksi konten |
|---|---|---|---|---|---|---|---|
| upah tidak langsung | 69.218.424,00 | 13.843.684,80 | 55.374.739,20 | 0,00 | orang | 29.024.525,16 | 40.193.898,84 |
| gaji staf penyelia | 219.924.832,00 | 0,00 | 219.924.832,00 | 0,00 | orang | 92.218.421,79 | 127.706.410,21 |
| penyusutan peralatan layanan | 99.523.314,70 | 0,00 | 99.523.314,70 | 0,00 | alat | 38.201.076,97 | 61.322.237,73 |
| pemeliharaan dan kalibrasi peralatan | 15.226.111,80 | 6.090.444,72 | 9.135.667,08 | 17.895.736,43 | alat | 5.844.398,07 | 9.381.713,73 |
| kendaraan operasional | 12.180.889,44 | 6.090.444,72 | 6.090.444,72 | 9.045.223,98 | orang | 5.107.665,15 | 7.073.224,29 |
| akreditasi dan lisensi layanan | 45.678.335,40 | 0,00 | 45.678.335,40 | 0,00 | unit | 23.626.725,21 | 22.051.610,19 |
| utilitas operasi | 20.301.482,40 | 10.150.741,20 | 10.150.741,20 | 16.106.162,79 | alat | 7.792.530,77 | 12.508.951,63 |
| asuransi operasi dan tanggung gugat | 8.120.592,96 | 0,00 | 8.120.592,96 | 0,00 | orang | 3.405.110,10 | 4.715.482,86 |
| pelatihan dan sertifikasi personel | 10.150.741,20 | 0,00 | 10.150.741,20 | 0,00 | orang | 4.256.387,63 | 5.894.353,57 |
| pemeliharaan fasilitas operasi | 9.135.667,08 | 0,00 | 9.135.667,08 | 0,00 | luas | 3.425.875,16 | 5.709.791,93 |

| Anggota | Upah langsung | Alokasi pool | Bagian bertarif | Overhead | Beban pokok langsung |
|---|---|---|---|---|---|
| retainer kreatif bulanan | 470.889.511,49 | 212.902.716,00 | 16.844.129,80 | 229.746.845,80 | 795.599.459,43 |
| proyek kampanye dan produksi konten | 652.099.742,61 | 296.557.674,97 | 26.202.993,40 | 322.760.668,38 | 2.215.507.431,40 |

Beban menganggur 0,00; tenaga menganggur 1.298.553.600,00 × (1 − 0,864800078) = 175.564.345,90. **Beban pokok engine = 3.186.671.236,73**.

### 5.9 Laba rugi (K-142, F, G, K-100)
- **Pendapatan bersih** = pendapatan neto enam kanal 10.101.042.000,00 + tagihan ulang dinas 55.423.046,95 − internal 80.262.000,00 = **10.076.203.046,95**.
- **Beban pokok** = 4.935.775.157,60 + 3.186.671.236,73 − 80.262.000,00 = **8.042.184.394,33**; laba kotor 2.034.018.652,62.
- **Beban penjualan** = komisi 53.508.000,00 + promosi 40.602.964,80 + SDM JUAL 208.587.344,00 + penyusutan JUAL 0,00 + kerugian piutang 13.158.248,26 + khusus engine 45.000.000,00 = **360.856.557,06**.
- **Beban umum** = tunai 133.989.783,84 + SDM UMUM 386.189.293,33 + penyusutan UMUM 10.000.000,00 + imbalan kerja 18.000.000,00 + amortisasi dibayar di muka 12.000.000,00 + biaya bersama 5.000.000,00 = **565.179.077,17**.
- Lain-lain = 2.500.000,00 + 0,00 − 12.000.000,00 = −9.500.000,00. **Laba usaha 1.098.483.018,39**; penyusutan 142.697.752,93; EBITDA 1.241.180.771,31.
- Beban keuangan = 19.000.000,00 + 0,00 + 12.302.758,47 − 4.000.000,00 = 27.302.758,47. **Laba sebelum pajak 1.071.180.259,92**.
- PPh: (1.465.554.188,75 + 18.000.000,00 − 50.000.000) = 1.433.554.188,75, × 22% = 315.381.921,52; beban kini 315.381.921,52 − 78.182.264,34 = 237.199.657,18; tangguhan −1.000.000,00. **Laba bersih 834.980.602,74**; OCI −15.000.000,00.

### 5.10 Pajak dan modal kerja (L, M)
| Kanal | Dasar piutang tanpa PPN | PPN di dalam piutang | Hari | Piutang = (dasar + PPN) × hari ÷ hari kalender | Cadangan | Dasar PPN keluaran |
|---|---|---|---|---|---|---|
| media televisi | 6.514.060.000,00 | 71.947.128,00 | 45 | 9.560.332.927,74 | 47.801.664,64 | 769.488.000,00 |
| media digital dan performa | 1.532.520.000,00 | 17.882.964,00 | 40 | 2.000.519.953,55 | 16.004.159,63 | 270.954.000,00 |
| media luar ruang | 2.475.000.000,00 | 272.250.000,00 | 30 | 2.658.629.032,26 | 26.586.290,32 | 4.950.000.000,00 |
| media cetak dan radio | 1.871.100.000,00 | 23.700.600,00 | 45 | 2.750.517.000,00 | 27.505.170,00 | 307.800.000,00 |
| retainer kreatif | 1.146.129.032,26 | 126.074.193,55 | 30 | 1.231.164.412,07 | 6.155.822,06 | 1.146.129.032,26 |
| fee proyek kampanye | 862.655.419,35 | 94.892.096,13 | 45 | 1.389.988.328,93 | 13.899.883,29 | 1.735.655.419,35 |

- PPN keluaran = (9.180.026.451,61 + 55.423.046,95) × 11% = 1.015.899.444,84.
- Overhead tunai = media 155.871.939,66 + kreatif 1.259.359.687,49 = 1.415.231.627,15. Dasar non-bahan = 133.989.783,84 + 1.415.231.627,15 + 40.602.964,80 + 45.000.000,00 = 1.634.824.375,79.
- PPN masukan = (bahan bersih 226.223.542,12 − 80.262.000,00 = 145.961.542,12; + 1.634.824.375,79 + capex 0,00 + blok dan pemasangan 4.074.253.452,90) × 11% × 90% = 579.648.897,71.
- **Saldo PPN** = 330.440.306,19 + 1.015.899.444,84 − 579.648.897,71 − setoran 330.440.306,19 = **436.250.547,13**. **Utang PPh** = −21.817.735,66 + 237.199.657,18 − 80.000.000,00 − 60.000.000,00 = **75.381.921,52**.
- Utang bahan 155.237.162,70; utang lain-lain 1.738.714.828,06; akrual (133.989.783,84 + 1.415.231.627,15) × 5 ÷ 31 = 249.874.421,13; imbalan kerja 679.000.000,00; provisi 43.000.000,00.
- **Aset modal kerja** = 19.591.151.654,55 − 137.952.989,94 + persediaan 1.368.446.050,67 + piutang refund 26.378.709,68 + deposit 0,00 + aset kontrak 1.909.935.483,87 + uang muka dinas 17.886.588,32 + uang muka pemasok 25.000.000,00 + dibayar di muka 54.000.000,00 = **22.854.845.497,15**.
- **Liabilitas modal kerja** = 155.237.162,70 + 1.738.714.828,06 + 249.874.421,13 + THR 0,00 + gaji 362.280.645,16 + BPJS 57.802.939,35 + bonus 115.186.666,67 + 679.000.000,00 + PPh 75.381.921,52 + PPN 436.250.547,13 + 43.000.000,00 + titipan 422.476.103,23 + pemilik media 7.889.993.806,45 + uang muka pengiklan 1.209.677.419,35 + utang biaya 4.333.165.688,46 + liabilitas kontrak 0,00 = **17.768.042.149,22**.

### 5.11 Arus kas dan neraca (K-71, K-102, K-103)
- **Operasi** = 834.980.602,74 + 142.697.752,93 + (−1.000.000,00) − 2.500.000,00 − (22.854.845.497,15 − 19.027.034.872,55) + (17.768.042.149,22 − 15.697.811.731,93) − 15.000.000,00 = **−798.401.851,66**.
- **Investasi** = 200.000.000,00 − 0,00 = **200.000.000,00**. **Pendanaan sebelum rekening koran** = 0,00 − 60.000.000,00 − 32.697.241,53 + 0,00 − 1.500.000.000,00 = **−1.592.697.241,53**.
- Kas sebelum rekening koran 3.163.366.813,47 + −798.401.851,66 + (200.000.000,00) + (−1.592.697.241,53) = 972.267.720,28; penarikan (pelunasan) 1.027.732.279,72; **kas akhir 2.000.000.000,00**; saldo rekening koran 1.027.732.279,72.
- **Aset** = 2.000.000.000,00 + 22.854.845.497,15 + (5.400.000.000,00 − 3.080.000.000,00) + AdP 0,00 + hak guna 1.310.056.932,90 + pajak tangguhan 15.000.000,00 = **28.499.902.430,05**.
- **Liabilitas** = 17.768.042.149,22 + 2.220.000.000,00 + 1.027.732.279,72 + 1.309.421.863,89 = **22.325.196.292,83**. **Ekuitas** = 5.000.000.000,00 + 1.189.706.137,22 + (−15.000.000,00) = **6.174.706.137,22**. Selisih 0.

## 6. Ringkasan pos laporan (sama dengan `kunci.csv`)

| Pos | Label | Januari | Februari | Maret |
|---|---|---|---|---|
| L1.13.PPH_YTD | PPh badan tahun berjalan | 148.991.762 | 78.182.264 | 315.381.922 |
| L1.13.PPH | Beban PPh badan bulan ini | 148.991.762 | −70.809.498 | 237.199.657 |
| L1.13.PAJAK_TANGGUHAN | Beban (manfaat) pajak tangguhan | −2.000.000 | −2.000.000 | −1.000.000 |
| L1.13.UTANG_PPH | Utang (lebih bayar) PPh badan | 128.991.762 | −21.817.736 | 75.381.922 |
| L1.13.PPH_FINAL | Beban PPh final | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | Utang (dibayar di muka) PPh final | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | PPN keluaran | 944.401.911 | 832.765.151 | 1.015.899.445 |
| L1.13.DASAR_BELI_LAIN | Pembelian non-bahan kena PPN | 1.426.207.440 | 988.844.828 | 1.634.824.376 |
| L1.13.PPN_MASUKAN | PPN masukan | 550.742.998 | 502.324.845 | 579.648.898 |
| L1.13.SETOR_PPN | Setoran PPN | 300.000.000 | 393.658.913 | 330.440.306 |
| L1.13.SALDO_PPN | Saldo PPN kurang (lebih) bayar | 393.658.913 | 330.440.306 | 436.250.547 |
| L1.13.OCI_UKUR_ULANG | OCI pengukuran kembali imbalan kerja | 0 | 0 | −15.000.000 |
| L1.13.OCI_LINDUNG | OCI lindung nilai arus kas | 0 | 0 | 0 |
| L1.13.OCI | Penghasilan komprehensif lain | 0 | 0 | −15.000.000 |
| L1.13.AKUM_OCI | Akumulasi penghasilan komprehensif lain | 0 | 0 | −15.000.000 |
| L1.13.MODAL | Modal disetor | 5.000.000.000 | 5.000.000.000 | 5.000.000.000 |
| L1.13.SALDO_LABA | Saldo laba | 2.108.777.391 | 1.854.725.534 | 1.189.706.137 |
| L1.15.PENDAPATAN | Pendapatan bersih | 8.981.981.600 | 6.915.882.605 | 10.076.203.047 |
| L1.15.HPP | Beban pokok penjualan | 7.357.716.888 | 6.408.950.079 | 8.042.184.394 |
| L1.15.LABA_KOTOR | Laba kotor | 1.624.264.712 | 506.932.526 | 2.034.018.653 |
| L1.15.BEBAN_JUAL | Beban penjualan | 285.312.135 | 247.781.418 | 360.856.557 |
| L1.15.BEBAN_UMUM | Beban umum dan administrasi | 563.717.293 | 564.512.461 | 565.179.077 |
| L1.15.LAIN | Pendapatan (beban) lain-lain | −8.000.000 | −5.000.000 | −9.500.000 |
| L1.15.EBIT | Laba usaha | 767.235.283 | −310.361.354 | 1.098.483.018 |
| L1.15.PENY_TOTAL | Penyusutan | 94.916.667 | 145.947.753 | 142.697.753 |
| L1.15.EBITDA | Laba usaha sebelum penyusutan (EBITDA) | 862.151.949 | −164.413.601 | 1.241.180.771 |
| L1.15.KEUANGAN | Beban keuangan bersih | 46.000.000 | 16.500.000 | 27.302.758 |
| L1.15.LSP | Laba sebelum pajak | 721.235.283 | −326.861.354 | 1.071.180.260 |
| L1.15.LABA_BERSIH | Laba bersih | 574.243.521 | −254.051.856 | 834.980.603 |
| L1.15.LABA_KOMPREHENSIF | Laba komprehensif | 574.243.521 | −254.051.856 | 819.980.603 |
| L1.15.KAS | Kas dan setara kas | 3.372.576.313 | 3.163.366.813 | 2.000.000.000 |
| L1.15.MK_ASET | Aset modal kerja | 20.439.320.673 | 19.027.034.873 | 22.854.845.497 |
| L1.15.MK_LIAB | Liabilitas modal kerja | 16.864.202.929 | 15.697.811.732 | 17.768.042.149 |
| L1.15.TOTAL_ASET | Jumlah aset | 26.312.980.319 | 26.174.656.372 | 28.499.902.430 |
| L1.15.TOTAL_LIAB | Jumlah liabilitas | 19.204.202.929 | 19.319.930.837 | 22.325.196.293 |
| L1.15.EKUITAS | Ekuitas | 7.108.777.391 | 6.854.725.534 | 6.174.706.137 |
| L1.15.AK_OPERASI | Arus kas operasi | 1.792.576.313 | 135.790.501 | −798.401.852 |
| L1.15.AK_INVESTASI | Arus kas investasi | −360.000.000 | −240.000.000 | 200.000.000 |
| L1.15.AK_PENDANAAN_DASAR | Arus kas pendanaan sebelum rekening koran | −60.000.000 | −105.000.000 | −1.592.697.242 |
| L1.15.AK_PENDANAAN | Arus kas pendanaan | −3.060.000.000 | −105.000.000 | −564.964.962 |
| L1.15.ARUS_KAS_BERSIH | Arus kas bersih | −1.627.423.687 | −209.209.499 | −1.163.366.813 |

## 7. Pemeriksaan sendiri

| Identitas | Januari | Februari | Maret |
|---|---|---|---|
| aset - liabilitas - ekuitas | 0 | 0 | 0 |
| kas awal + arus kas bersih - kas akhir | 0 | 0 | 0 |
| media: pool dasar - alokasi - menganggur | 0 | 0 | 0 |
| media: bagian bertarif - alokasi | 0 | 0 | 0 |
| kreatif: pool dasar - alokasi - menganggur | 0 | 0 | 0 |
| kreatif: bagian bertarif - alokasi | 0 | 0 | 0 |
| SDM LANGSUNG - upah kanal - upah lini - tenaga menganggur | 0 | 0 | 0 |
| SDM TL + SP - pool 1 dan 2 kedua engine | 0 | 0 | 0 |
| penyusutan total - pool 3 kedua engine - JUAL - UMUM | 0 | 0 | 0 |
| jam orang semua lini - jam dibutuhkan semua peran | 0 | 0 | 0 |
| mutasi stok bahan (satuan) | 0 | 0 | 0 |
| mutasi stok bahan (Rp) lawan biaya bahan lini | 0 | 0 | 0 |
| saldo Rp bahan - stok akhir x harga rata-rata | 0 | 0 | 0 |
| mutasi saldo PPN | 0 | 0 | 0 |
| mutasi utang PPh | 0 | 0 | 0 |
| mutasi liabilitas imbalan kerja | 0 | 0 | 0 |
| mutasi provisi | 0 | 0 | 0 |
| mutasi pinjaman | 0 | 0 | 0 |
| mutasi liabilitas sewa | 0 | 0 | 0 |
| mutasi biaya dibayar di muka | 0 | 0 | 0 |
| mutasi utang THR dan bonus | 0 | 0 | 0 |
| mutasi dana titipan media televisi | 0 | 0 | 0 |
| mutasi piutang refund media televisi | 0 | 0 | 0 |
| mutasi utang pemilik media media televisi | 0 | 0 | 0 |
| mutasi blok unit media televisi | 0 | 0 | 0 |
| saldo Rp blok - stok akhir x harga rata-rata media televisi | 0 | 0 | 0 |
| mutasi deposit media televisi | 0 | 0 | 0 |
| mutasi dana titipan media digital dan performa | 0 | 0 | 0 |
| mutasi piutang refund media digital dan performa | 0 | 0 | 0 |
| mutasi utang pemilik media media digital dan performa | 0 | 0 | 0 |
| mutasi blok unit media digital dan performa | 0 | 0 | 0 |
| saldo Rp blok - stok akhir x harga rata-rata media digital dan performa | 0 | 0 | 0 |
| mutasi deposit media digital dan performa | 0 | 0 | 0 |
| mutasi dana titipan media luar ruang | 0 | 0 | 0 |
| mutasi piutang refund media luar ruang | 0 | 0 | 0 |
| mutasi utang pemilik media media luar ruang | 0 | 0 | 0 |
| mutasi blok unit media luar ruang | 0 | 0 | 0 |
| saldo Rp blok - stok akhir x harga rata-rata media luar ruang | 0 | 0 | 0 |
| mutasi deposit media luar ruang | 0 | 0 | 0 |
| mutasi dana titipan media cetak dan radio | 0 | 0 | 0 |
| mutasi piutang refund media cetak dan radio | 0 | 0 | 0 |
| mutasi utang pemilik media media cetak dan radio | 0 | 0 | 0 |
| mutasi blok unit media cetak dan radio | 0 | 0 | 0 |
| saldo Rp blok - stok akhir x harga rata-rata media cetak dan radio | 0 | 0 | 0 |
| mutasi deposit media cetak dan radio | 0 | 0 | 0 |
| neto = tagihan + kenaikan aset kontrak + diakui dari uang muka retainer kreatif | 0 | 0 | 0 |
| mutasi liabilitas kontrak retainer kreatif | 0 | 0 | 0 |
| neto = tagihan + kenaikan aset kontrak + diakui dari uang muka fee proyek kampanye | 0 | 0 | 0 |
| mutasi liabilitas kontrak fee proyek kampanye | 0 | 0 | 0 |

Di `tulis.py` juga diuji: jumlah semua akun neraca TB nol tiap bulan; jumlah akun laba rugi menurut sifat (tanpa `IDLE` dan `K8_BENCH`) sama dengan minus laba bersih kumulatif; id dan jumlah anggota cocok dengan POS-LAPORAN, POS-RINCI, dan AKUN-TB.
