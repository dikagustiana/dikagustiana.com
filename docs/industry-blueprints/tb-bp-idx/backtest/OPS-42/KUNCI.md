# KUNCI OPS-42: distributor BBM industri dan gas (REKAAN)

Semua angka rekaan. Dihitung dengan skrip aritmetika penyusun (pecahan penuh) dari `KEBIJAKAN.md` OPS-42 dan `masukan/`, tanpa melihat rumus registry atau hasil mesin. `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma adalah desimal, titik pemisah ribuan. Tiga angka dipisah garis miring berarti Januari / Februari / Maret.

## 1. Cerita bisnis

Sebuah distributor rekaan menebus BBM industri, LPG tabung, dan gas curah dari dua pemasok, menimbunnya di depot sendiri, lalu mengantarnya dengan truk sendiri ke pelanggan industri dan ke agen. Januari normal. Februari sepi: depot dan armada turun di bawah kapasitas normal, sehingga keduanya punya beban menganggur dan bulan itu rugi; perusahaan membeli satu truk tangki dan 300 tabung, mulai menyewa lahan pool, dan membayar bonus. Maret ramai, tetapi alokasi LPG dipotong sehingga permintaan hanya terpenuhi 89,29%. Di bulan itu THR, dividen, dan PPh 29 dibayar, kendaraan pemasaran dilepas, dan rekening koran ditarik lagi untuk menjaga kas 3 miliar.

## 2. Angka masukan

Daftar lengkap ada di `masukan/isian.csv` dan `masukan/saldo_awal.csv`; di sini angka penggerak utama.

| Bulan | Hari kalender | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|
| Januari | 31 | 26 | 1,00400000 | 1,05 |
| Februari | 28 | 24 | 1,01002400 | 1,05 |
| Maret | 31 | 26 | 1,01507412 | 1,05 |

| Produk | Segmen | Volume dibutuhkan | Harga jual | Diskon |
|---|---|---|---|---|
| BBM industri | pelanggan industri | 1.400.000 / 1.150.000 / 1.500.000 | 14.250 / 14.250 / 14.500 | 0,3% |
| BBM industri | agen dan pangkalan | 150.000 / 120.000 / 170.000 | 14.050 / 14.050 / 14.300 | 0% |
| LPG tabung | pelanggan industri | 120.000 / 100.000 / 135.000 | 12.950 | 0% |
| LPG tabung | agen dan pangkalan | 380.000 / 320.000 / 425.000 | 12.400 | 0% |
| gas curah | pelanggan industri | 250.000 / 210.000 / 270.000 | 11.150 | 0% |
| gas curah | agen dan pangkalan | 0 | 0 | 0% |

| Produk | Alokasi pemasok | Harga beli | Susut terima | Susut tangki | Susut angkut | Hari tunggu + siklus + pengaman | Stok awal | Nilai awal |
|---|---|---|---|---|---|---|---|---|
| BBM industri | 1.800.000 | 13.450 / 13.450 / 13.700 | 0,2% | 0,1% | 0,15% | 7 | 330.000 | 4.422.000.000 |
| LPG tabung | 560.000 / 560.000 / 500.000 | 10.900 / 10.900 / 10.750 | 0,1% | 0,05% | 0,05% | 5 | 75.000 | 817.500.000 |
| gas curah | 320.000 | 9.400 | 0,15% | 0,1% | 0,1% | 5 | 38.000 | 357.200.000 |

| Pemasok | Rabat | Klaim ditolak | Hari tagih | Porsi BBM industri | Porsi LPG tabung | Porsi gas curah |
|---|---|---|---|---|---|---|
| pemasok utama | 0,2% | 30% | 30 | 100% | 80% | 60% |
| pemasok pendukung | 0% | 50% | 45 | 0% | 20% | 40% |

| Kelas armada | Unit awal | Masuk | Keluar | Awak per unit | Trip per hari | Km kosong | Solar per km | Ban per km | Servis per km | Servis per unit | Premi asuransi per tahun |
|---|---|---|---|---|---|---|---|---|---|---|---|
| truk tangki BBM | 6 | 0 / 1 / 0 | 0 | 2 | 1,5 | 0,5 | 0,3 | 0,0002 | 450 | 1.500.000 | 18.000.000 |
| truk dan skid gas | 5 | 0 | 0 | 2 | 2 | 0,45 | 0,22 | 0,00015 | 400 | 1.200.000 | 12.000.000 |
| tabung beredar | 4.000 | 0 / 300 / 0 | 40 | 0 | 0 | 0 | 0 | 0 | 0 | 2.500 | 30.000 |

| Kelas | Segmen | Isi per trip | Km per trip | Uang jalan | Premi trip |
|---|---|---|---|---|---|
| truk tangki BBM | pelanggan industri | 8.000 | 90 | 250.000 | 75.000 |
| truk tangki BBM | agen dan pangkalan | 5.000 | 60 | 180.000 | 60.000 |
| truk dan skid gas | pelanggan industri | 4.000 | 70 | 200.000 | 60.000 |
| truk dan skid gas | agen dan pangkalan | 3.000 | 45 | 150.000 | 50.000 |

| Kelompok SDM | Orang | Gaji pokok | Tunjangan | Lembur | Faktor THR | Faktor bonus |
|---|---|---|---|---|---|---|
| LANGSUNG | 48 | 4.800.000 | 600.000 | 10% | 1 | 0,5 |
| TIDAK_LANGSUNG | 8 | 5.500.000 | 700.000 | 5% | 1 | 0,5 |
| STAF_PABRIK | 12 | 8.000.000 | 1.200.000 | 0% | 1 | 1 |
| JUAL | 10 | 7.500.000 | 1.500.000 | 0% | 1 | 1 |
| UMUM | 14 | 9.500.000 | 2.000.000 | 0% | 1 | 1 |

## 3. Januari 2027

### 3.1 Penjualan (K-10, K-11, K-14)

- Pemenuhan BBM industri = min(1; 1.800.000 ÷ 1.550.000) = 1,000000
- Pemenuhan LPG tabung = min(1; 560.000 ÷ 500.000) = 1,000000
- Pemenuhan gas curah = min(1; 320.000 ÷ 250.000) = 1,000000

| Produk | Segmen | Volume jual | × harga = kotor | − potongan | = neto |
|---|---|---|---|---|---|
| BBM industri | pelanggan industri | 1.400.000,00 | × 14.250 = 19.950.000.000,00 | 59.850.000,00 | 19.890.150.000,00 |
| BBM industri | agen dan pangkalan | 150.000,00 | × 14.050 = 2.107.500.000,00 | 0,00 | 2.107.500.000,00 |
| LPG tabung | pelanggan industri | 120.000,00 | × 12.950 = 1.554.000.000,00 | 0,00 | 1.554.000.000,00 |
| LPG tabung | agen dan pangkalan | 380.000,00 | × 12.400 = 4.712.000.000,00 | 0,00 | 4.712.000.000,00 |
| gas curah | pelanggan industri | 250.000,00 | × 11.150 = 2.787.500.000,00 | 0,00 | 2.787.500.000,00 |
| gas curah | agen dan pangkalan | 0,00 | × 0 = 0,00 | 0,00 | 0,00 |

Pendapatan bersih = 24.231.650.000,00 + 6.819.500.000,00 = **31.051.150.000,00**

### 3.2 Tebusan dan persediaan depot (K-24 sampai K-28b)

**BBM industri**

- Unit susut = 0,25% × 1.550.000,00 = 3.875,00
- Target stok = 1.270.000,00 × 7 ÷ 31 = 286.774,19
- Unit layak = 1.550.000,00 + 3.875,00 + 286.774,19 − 330.000,00 = 1.510.649,19; ditebus = ÷ (1 − 0,2%) = 1.513.676,55; diklaim 3.027,35
- Pembelian = 1.513.676,55 × 13.450 = 20.358.949.552,33; rabat 0,2% = 40.717.899,10; klaim terima = 40.717.899,10; kompensasi = 0,00
- Rata-rata = (4.422.000.000,00 + 20.358.949.552,33 − 40.717.899,10 − 40.717.899,10 − 0,00) ÷ (330.000,00 + 1.510.649,19) = 13.418,914283
- Beban pokok barang = 20.799.317.139,34; beban susut = 51.998.292,85; saldo akhir = 286.774,19 × rata-rata = 3.848.198.321,93; insentif = 23.250.000,00

**LPG tabung**

- Unit susut = 0,1% × 500.000,00 = 500,00
- Target stok = 420.000,00 × 5 ÷ 31 = 67.741,94
- Unit layak = 500.000,00 + 500,00 + 67.741,94 − 75.000,00 = 493.241,94; ditebus = ÷ (1 − 0,1%) = 493.735,67; diklaim 493,74
- Pembelian = 493.735,67 × 10.900 = 5.381.718.815,59; rabat 0,16% = 8.610.750,10; klaim terima = 5.381.718,82; kompensasi = 0,00
- Rata-rata = (817.500.000,00 + 5.381.718.815,59 − 5.381.718,82 − 8.610.750,10 − 0,00) ÷ (75.000,00 + 493.241,94) = 10.884,846683
- Beban pokok barang = 5.442.423.341,57; beban susut = 5.442.423,34; saldo akhir = 67.741,94 × rata-rata = 737.360.581,76; insentif = 0,00

**gas curah**

- Unit susut = 0,2% × 250.000,00 = 500,00
- Target stok = 210.000,00 × 5 ÷ 31 = 33.870,97
- Unit layak = 250.000,00 + 500,00 + 33.870,97 − 38.000,00 = 246.370,97; ditebus = ÷ (1 − 0,15%) = 246.741,08; diklaim 370,11
- Pembelian = 246.741,08 × 9.400 = 2.319.366.145,99; rabat 0,12% = 2.783.239,38; klaim terima = 3.479.049,22; kompensasi = 0,00
- Rata-rata = (357.200.000,00 + 2.319.366.145,99 − 3.479.049,22 − 2.783.239,38 − 0,00) ÷ (38.000,00 + 246.370,97) = 9.390,212646
- Beban pokok barang = 2.347.553.161,46; beban susut = 4.695.106,32; saldo akhir = 33.870,97 × rata-rata = 318.055.589,62; insentif = 0,00

### 3.3 Klaim pemasok dan pembiayaan stok (K-28c, K-28d)

| Pemasok | Klaim, insentif, kompensasi | + rabat | = terhitung | Ditolak | Piutang = bersih × hari ÷ 31 | Uang muka tebusan |
|---|---|---|---|---|---|---|
| pemasok utama | 70.360.703,69 | 52.111.888,58 | 122.472.592,27 | 36.741.777,68 | (85.730.814,59) × 30 ÷ 31 = 82.965.304,44 | 2.500.000.000,00 |
| pemasok pendukung | 2.467.963,45 | 0,00 | 2.467.963,45 | 1.233.981,73 | (1.233.981,73) × 45 ÷ 31 = 1.791.263,79 | 300.000.000,00 |

Bunga pembiayaan stok = 2.211.000.000,00 × 9,5% ÷ 12 = 17.503.750,00; saldo akhir = 50% × persediaan BBM industri = 1.924.099.160,97

### 3.4 Kapasitas depot (K-20 sampai K-23, K-31)

| Aktivitas | Unit ditangani | Jam pompa ÷ tersedia | Unit ÷ kapasitas | Jam orang ÷ tersedia | Utilisasi |
|---|---|---|---|---|---|
| bongkar dan terima | 2.254.153,30 | 114,85 ÷ 395,20 = 0,2906 | ÷ 2.964.000,00 = 0,7605 | 600,56 ÷ 832,00 = 0,7218 | 0,760511 |
| timbun dan dipping | 2.277.076,65 | 30,22 ÷ 624,00 = 0,0484 | ÷ 12.480.000,00 = 0,1825 | 455,42 ÷ 624,00 = 0,7298 | 0,729832 |
| pengisian dan muat | 2.300.000,00 | 218,00 ÷ 1.004,64 = 0,2170 | ÷ 2.712.528,00 = 0,8479 | 1.520,00 ÷ 2.184,00 = 0,6960 | 0,847918 |

Ruang tangki = 503.548,39 ÷ 1.100.000 = 0,457771. Faktor serap = min(1; 0,847918 ÷ 0,8) = 1,000000

### 3.5 Trip dan armada (K-150, K-110, K-111, K-120, K-124, K-126, K-131)

| Kelas | Segmen | Volume dimuat ÷ muatan | Trip |
|---|---|---|---|
| truk tangki BBM | pelanggan industri | 1.402.103,15 ÷ 8.000 | 175,262894 |
| truk tangki BBM | agen dan pangkalan | 150.225,34 ÷ 5.000 | 30,045068 |
| truk dan skid gas | pelanggan industri | 370.310,28 ÷ 4.000 | 92,577570 |
| truk dan skid gas | agen dan pangkalan | 380.190,10 ÷ 3.000 | 126,730032 |

| Kelas | Unit tersedia → akhir | Hari siap | Unit-hari siap | Unit-hari terpakai | Awak | Km bermuatan | Km total | Uang jalan | Premi trip | Servis | Darurat |
|---|---|---|---|---|---|---|---|---|---|---|---|
| truk tangki BBM | 6 → 6 | 27 | 162 | 136,8720 | 12 | 17.576,36 | 35.152,73 | 49.420.731,10 | 15.694.792,19 | 24.918.003,00 | 0,00 |
| truk dan skid gas | 5 → 5 | 27 | 135 | 109,6538 | 10 | 12.183,28 | 22.151,42 | 37.675.118,84 | 12.485.713,58 | 14.920.010,51 | 0,00 |
| tabung beredar | 4.000 → 3.960 | 0 | 0 | 0,0000 | 0 | 0,00 | 0,00 | 0,00 | 0,00 | 10.040.000,00 | 0,00 |

Utilisasi armada = 246,5258 ÷ 297 = 0,830053; faktor serap = min(1; ÷ 0,8) = 1,000000

### 3.6 Solar, ban, pelumas (K-121 sampai K-123) dan unit baru (K-128)

| Input | Pakai | Target stok | Beli = pakai + target − stok lalu | × harga | Rata-rata | Nilai pakai | Saldo akhir |
|---|---|---|---|---|---|---|---|
| solar | 15.881,7052 | 1.269,1170 | 15.150,8222 | × 13.000 = 196.960.688,01 | 13.000,0000 | 206.462.167,57 | 16.498.520,44 |
| ban | 10,3533 | 8,2744 | 6,6276 | × 3.200.000 = 21.208.382,76 | 3.200.000,0000 | 33.130.428,51 | 26.477.954,25 |
| pelumas | 171,9124 | 137,6180 | 9,5304 | × 55.000 = 524.174,20 | 55.000,0000 | 9.455.184,70 | 7.568.989,50 |

| Kelas | Pembelian unit | Penyusutan | Nilai buku akhir |
|---|---|---|---|
| truk tangki BBM | 0,00 | 0,00 | 0,00 |
| truk dan skid gas | 0,00 | 0,00 | 0,00 |
| tabung beredar | 0,00 | 0,00 | 0,00 |

### 3.7 SDM (K-50 sampai K-58)

Borongan depot = 2.300.000,00 × 12 × 1,05 = 28.980.000,00; premi trip = 28.180.505,77.

| Kelompok | Dasar upah | Gaji | Borongan + premi | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.670.000,00 | 299.376.000,00 | 57.160.505,77 | 22.680.000,00 | 11.340.000,00 | 28.685.664,00 | 419.242.169,77 | 57.505.888,03 | 9.253.440,00 | 217.080.000,00 | 76.140.000,00 |
| TIDAK_LANGSUNG | 6.510.000,00 | 54.684.000,00 | 0,00 | 4.340.000,00 | 2.170.000,00 | 5.489.232,00 | 66.683.232,00 | 8.820.000,00 | 1.770.720,00 | 41.540.000,00 | 14.570.000,00 |
| STAF_PABRIK | 9.660.000,00 | 115.920.000,00 | 0,00 | 9.660.000,00 | 9.660.000,00 | 12.217.968,00 | 147.457.968,00 | 18.696.774,19 | 3.941.280,00 | 92.460.000,00 | 37.260.000,00 |
| JUAL | 9.450.000,00 | 94.500.000,00 | 0,00 | 7.875.000,00 | 7.875.000,00 | 9.960.300,00 | 120.210.300,00 | 15.241.935,48 | 3.213.000,00 | 75.375.000,00 | 30.375.000,00 |
| UMUM | 12.075.000,00 | 169.050.000,00 | 0,00 | 14.087.500,00 | 14.087.500,00 | 17.194.870,00 | 214.419.870,00 | 27.266.129,03 | 5.546.732,26 | 134.837.500,00 | 54.337.500,00 |

### 3.8 Aset register, sewa, dibayar di muka (K-60 sampai K-65)

| Aset | Tujuan | Belanja modal | Penyusutan | Harga akhir | Akumulasi akhir | Dalam penyelesaian | Laba pelepasan |
|---|---|---|---|---|---|---|---|
| tangki timbun dan pipa depot | PABRIK | 0,00 | 40.000.000,00 | 9.600.000.000,00 | 3.880.000.000,00 | 0,00 | 0,00 |
| pompa, meter, dan filling plant | PABRIK | 0,00 | 30.000.000,00 | 3.600.000.000,00 | 1.830.000.000,00 | 0,00 | 0,00 |
| truk tangki dan truk gas | PABRIK | 0,00 | 77.916.666,67 | 9.350.000.000,00 | 3.817.916.666,67 | 0,00 | 0,00 |
| tabung gas lama | PABRIK | 0,00 | 40.000.000,00 | 4.800.000.000,00 | 2.200.000.000,00 | 0,00 | 0,00 |
| sistem otomasi tangki | PABRIK | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 |
| kendaraan pemasaran | JUAL | 0,00 | 3.000.000,00 | 360.000.000,00 | 147.000.000,00 | 0,00 | 0,00 |
| peralatan kantor dan sistem | UMUM | 0,00 | 10.000.000,00 | 480.000.000,00 | 250.000.000,00 | 0,00 | 0,00 |

Sewa: liabilitas 0,00 + tambahan 0,00 + bunga 0,00 − bayar 0,00 = 0,00; penyusutan 0,00; aset hak guna 0,00.

Dibayar di muka: 6.000.000,00 + 24.000.000,00 − 5.000.000,00 = 25.000.000,00.

### 3.9 Pool depot (K-29 sampai K-34)

| Pool | Dasar | Variabel | Tetap | Tetap terserap | Bagian bertarif |
|---|---|---|---|---|---|
| SDM tidak langsung | 26.673.292,80 | 5.334.658,56 | 21.338.634,24 | 21.338.634,24 | 0,00 |
| staf depot | 58.983.187,20 | 0,00 | 58.983.187,20 | 58.983.187,20 | 0,00 |
| penyusutan depot | 75.166.666,67 | 0,00 | 75.166.666,67 | 75.166.666,67 | 0,00 |
| listrik | 25.100.000,00 | 10.040.000,00 | 15.060.000,00 | 15.060.000,00 | 12.758.403,86 |
| air dan utilitas | 2.510.000,00 | 1.255.000,00 | 1.255.000,00 | 1.255.000,00 | 729.051,65 |
| pemeliharaan pompa | 10.040.000,00 | 4.016.000,00 | 6.024.000,00 | 6.024.000,00 | 4.374.309,90 |
| pemeliharaan tangki | 8.032.000,00 | 0,00 | 8.032.000,00 | 8.032.000,00 | 0,00 |
| keamanan depot | 18.072.000,00 | 0,00 | 18.072.000,00 | 18.072.000,00 | 0,00 |
| tera dan dipping | 6.024.000,00 | 0,00 | 6.024.000,00 | 6.024.000,00 | 0,00 |
| asuransi stok dan depot | 15.060.000,00 | 0,00 | 15.060.000,00 | 15.060.000,00 | 0,00 |

| Produk | Jam orang | Jam pompa | Upah layan | Biaya gudang | Jumlah |
|---|---|---|---|---|---|
| BBM industri | 1.304,7868 | 168,8654 | 84.941.991,50 | 128.806.980,44 | 213.748.971,94 |
| LPG tabung | 997,4943 | 149,4362 | 64.937.160,80 | 101.985.102,87 | 166.922.263,67 |
| gas curah | 273,6964 | 44,7719 | 17.817.715,61 | 32.730.828,77 | 50.548.544,38 |

Beban menganggur depot = jumlah tetap × (1 − 1,000000) = 0,00

Beban pokok depot = barang 28.589.293.642,37 + susut 62.135.822,51 + layan 431.219.779,98 + menganggur 0,00 + klaim ditolak 37.975.759,41 − insentif 23.250.000,00 = **29.097.375.004,27**

### 3.10 Pool armada (K-129 sampai K-137)

| Pool | Dasar | Variabel | Tetap | Tetap terserap | Bagian bertarif |
|---|---|---|---|---|---|
| sdm tidak langsung | 40.009.939,20 | 8.001.987,84 | 32.007.951,36 | 32.007.951,36 | 0,00 |
| staf armada | 88.474.780,80 | 0,00 | 88.474.780,80 | 88.474.780,80 | 0,00 |
| penyusutan armada | 112.750.000,00 | 0,00 | 112.750.000,00 | 112.750.000,00 | 0,00 |
| asuransi armada | 24.096.000,00 | 0,00 | 24.096.000,00 | 24.096.000,00 | 0,00 |
| izin dan uji berkala | 15.060.000,00 | 0,00 | 15.060.000,00 | 15.060.000,00 | 0,00 |
| pemeliharaan pool | 12.048.000,00 | 4.819.200,00 | 7.228.800,00 | 7.228.800,00 | 5.963.760,00 |
| telematika | 9.036.000,00 | 0,00 | 9.036.000,00 | 9.036.000,00 | 0,00 |
| utilitas pool | 6.024.000,00 | 3.012.000,00 | 3.012.000,00 | 3.012.000,00 | 1.490.940,00 |
| rumah tangga pool | 5.020.000,00 | 0,00 | 5.020.000,00 | 5.020.000,00 | 0,00 |

| Kelas | Upah awak | Solar | Ban dan pelumas | Uang jalan | Servis | Darurat | Penyusutan unit baru | Overhead | Beban pokok |
|---|---|---|---|---|---|---|---|---|---|
| truk tangki BBM | 137.206.528,29 | 141.208.512,77 | 28.297.946,92 | 49.420.731,10 | 24.918.003,00 | 0,00 | 0,00 | 174.530.956,36 | 555.582.678,44 |
| truk dan skid gas | 114.338.773,57 | 65.253.654,81 | 14.287.666,29 | 37.675.118,84 | 14.920.010,51 | 0,00 | 0,00 | 145.442.463,64 | 391.917.687,66 |
| tabung beredar | 0,00 | 0,00 | 0,00 | 0,00 | 10.040.000,00 | 0,00 | 0,00 | 0,00 | 10.040.000,00 |

Beban menganggur armada = 0,00; beban pokok armada = **957.540.366,10**. Overhead tunai gabungan = 102.699.765,41 + 78.738.700,00 + servis, darurat = 231.316.478,93 (tanpa uang jalan, yang dibayar tunai lewat kasbon: tidak berakrual, tidak berutang, tidak berPPN masukan)

### 3.11 Laba rugi (K-44, K-45, K-100) dan PPh (K-83)

- Beban pokok penjualan = 29.097.375.004,27 + 957.540.366,10 = 30.054.915.370,37; laba kotor = 996.234.629,63
- Beban penjualan = komisi 13.639.000,00 + promosi 20.080.000,00 + listing 12.000.000,00 + SDM 120.210.300,00 + penyusutan 3.000.000,00 + kerugian piutang -1.134.040,16 = 167.795.259,84
- Beban umum = tunai 93.372.000,00 + SDM 214.419.870,00 + penyusutan 10.000.000,00 + imbalan kerja 12.000.000,00 + amortisasi 5.000.000,00 + biaya entitas 5.000.000,00 = 339.791.870,00
- Lain-lain = pelepasan 0,00 + lain 0,00 − provisi 5.000.000,00 + klaim asuransi 0,00 = -5.000.000,00
- Laba usaha = 483.647.499,79; penyusutan total = 200.916.666,67 + 0,00 + 0,00 = 200.916.666,67
- Beban keuangan = kredit investasi 50.000.000,00 + rekening koran 90.000.000,00 + sewa 0,00 + stok 17.503.750,00 − pendapatan bunga 1.500.000,00 = 156.003.750,00
- Laba sebelum pajak = 327.643.749,79; PPh berjalan = 22% × (327.643.749,79 + 5.000.000,00) = 73.181.624,95; beban kini = 73.181.624,95; tangguhan = 2.000.000,00
- Laba bersih = **252.462.124,84**; penghasilan komprehensif lain = 0,00

### 3.12 Pajak dan modal kerja (K-80 sampai K-96)

- PPN keluaran = 11% × 31.051.150.000,00 = 3.415.626.500,00
- PPN masukan = (pembelian 28.060.034.513,91 + 218.693.244,97 + non-bahan 356.768.478,93 + belanja modal 0,00 + unit baru 0,00) × 11% × 90% = 2.834.914.127,54
- Saldo PPN = 210.000.000,00 + 3.415.626.500,00 − 2.834.914.127,54 − setoran 210.000.000,00 = 580.712.372,46
- Utang PPh = 160.000.000,00 + 73.181.624,95 − 180.000.000,00 − 0,00 = 53.181.624,95
- Piutang = 26.029.482.096,77 + 1.709.274.677,42 = 27.738.756.774,19; cadangan = 133.565.959,84
- Utang usaha = 28.278.727.758,89 × 1,099 × 7 ÷ 31 = 7.017.685.569,33; utang lain = 356.768.478,93 × 1,099 × 30 ÷ 31 = 379.440.540,33
- Akrual = (93.372.000,00 + 231.316.478,93) × 5 ÷ 31 = 52.369.109,50; imbalan kerja = 532.000.000,00; provisi = 35.000.000,00
- Kasbon = 87.095.849,94 × 2 ÷ 31 = 5.619.087,09; piutang klaim asuransi = klaim bulan ini min(0,00; 0,00 × 30 ÷ 31) = 0,00 + sisa klaim bulan lalu 0,00 = 0,00
- Aset modal kerja = piutang 27.738.756.774,19 − 133.565.959,84 + persediaan 4.903.614.493,31 + 50.545.464,19 + piutang pemasok 84.756.568,24 + uang muka tebusan 2.800.000.000,00 + kasbon 5.619.087,09 + klaim asuransi 0,00 + uang muka pemasok 60.000.000,00 + dibayar di muka 25.000.000,00 = **35.534.726.427,19**
- Liabilitas modal kerja = utang usaha 7.017.685.569,33 + utang lain 379.440.540,33 + uang muka pelanggan 450.000.000,00 + akrual 52.369.109,50 + THR 561.292.500,00 + gaji 127.530.726,74 + BPJS 23.725.172,26 + bonus 212.682.500,00 + imbalan 532.000.000,00 + PPh 53.181.624,95 + PPN 580.712.372,46 + provisi 35.000.000,00 + pembiayaan stok 1.924.099.160,97 = **11.949.719.276,53**

### 3.13 Arus kas, rekening koran, neraca (K-71, K-102, K-103)

- Operasi = laba 252.462.124,84 + penyusutan 200.916.666,67 + pajak tangguhan 2.000.000,00 − laba pelepasan 0,00 − kenaikan aset -462.173.572,81 + kenaikan liabilitas 553.504.309,53 − pengukuran kembali 0,00 = 1.471.056.673,85
- Investasi = 0,00 − 0,00 − 0,00 = 0,00
- Pendanaan sebelum revolver = 0,00 − 200.000.000,00 − pokok sewa 0,00 − dividen 0,00 = -200.000.000,00
- Kas sebelum revolver = 6.271.056.673,85; kas minimum 3.000.000.000; tarik (lunasi) = -3.271.056.673,85; saldo revolver = 5.728.943.326,15; kas akhir = **3.000.000.000,00**
- Jumlah aset = kas 3.000.000.000,00 + modal kerja 35.534.726.427,19 + register 16.065.083.333,33 + dalam penyelesaian 0,00 + hak guna 0,00 + unit baru 0,00 + pajak tangguhan 30.000.000,00 = **54.629.809.760,52**
- Liabilitas = 11.949.719.276,53 + pinjaman 5.800.000.000,00 + 5.728.943.326,15 + sewa 0,00 = 23.478.662.602,68; ekuitas = 20.000.000.000,00 + 11.151.147.157,84 + (0,00) = 31.151.147.157,84; jumlah = **54.629.809.760,52**

## 4. Februari 2027

### 4.1 Penjualan (K-10, K-11, K-14)

- Pemenuhan BBM industri = min(1; 1.800.000 ÷ 1.270.000) = 1,000000
- Pemenuhan LPG tabung = min(1; 560.000 ÷ 420.000) = 1,000000
- Pemenuhan gas curah = min(1; 320.000 ÷ 210.000) = 1,000000

| Produk | Segmen | Volume jual | × harga = kotor | − potongan | = neto |
|---|---|---|---|---|---|
| BBM industri | pelanggan industri | 1.150.000,00 | × 14.250 = 16.387.500.000,00 | 49.162.500,00 | 16.338.337.500,00 |
| BBM industri | agen dan pangkalan | 120.000,00 | × 14.050 = 1.686.000.000,00 | 0,00 | 1.686.000.000,00 |
| LPG tabung | pelanggan industri | 100.000,00 | × 12.950 = 1.295.000.000,00 | 0,00 | 1.295.000.000,00 |
| LPG tabung | agen dan pangkalan | 320.000,00 | × 12.400 = 3.968.000.000,00 | 0,00 | 3.968.000.000,00 |
| gas curah | pelanggan industri | 210.000,00 | × 11.150 = 2.341.500.000,00 | 0,00 | 2.341.500.000,00 |
| gas curah | agen dan pangkalan | 0,00 | × 0 = 0,00 | 0,00 | 0,00 |

Pendapatan bersih = 19.974.837.500,00 + 5.654.000.000,00 = **25.628.837.500,00**

### 4.2 Tebusan dan persediaan depot (K-24 sampai K-28b)

**BBM industri**

- Unit susut = 0,25% × 1.270.000,00 = 3.175,00
- Target stok = 1.670.000,00 × 7 ÷ 28 = 417.500,00
- Unit layak = 1.270.000,00 + 3.175,00 + 417.500,00 − 286.774,19 = 1.403.900,81; ditebus = ÷ (1 − 0,2%) = 1.406.714,23; diklaim 2.813,43
- Pembelian = 1.406.714,23 × 13.450 = 18.920.306.459,69; rabat 0,2% = 37.840.612,92; klaim terima = 37.840.612,92; kompensasi = 0,00
- Rata-rata = (3.848.198.321,93 + 18.920.306.459,69 − 37.840.612,92 − 37.840.612,92 − 0,00) ÷ (286.774,19 + 1.403.900,81) = 13.422,345250
- Beban pokok barang = 17.046.378.467,68; beban susut = 42.615.946,17; saldo akhir = 417.500,00 × rata-rata = 5.603.829.141,93; insentif = 19.050.000,00

**LPG tabung**

- Unit susut = 0,1% × 420.000,00 = 420,00
- Target stok = 500.000,00 × 5 ÷ 28 = 89.285,71
- Unit layak = 420.000,00 + 420,00 + 89.285,71 − 67.741,94 = 441.963,78; ditebus = ÷ (1 − 0,1%) = 442.406,18; diklaim 442,41
- Pembelian = 442.406,18 × 10.900 = 4.822.227.416,36; rabat 0,16% = 7.715.563,87; klaim terima = 4.822.227,42; kompensasi = 0,00
- Rata-rata = (737.360.581,76 + 4.822.227.416,36 − 4.822.227,42 − 7.715.563,87 − 0,00) ÷ (67.741,94 + 441.963,78) = 10.882,848772
- Beban pokok barang = 4.570.796.484,27; beban susut = 4.570.796,48; saldo akhir = 89.285,71 × rata-rata = 971.682.926,08; insentif = 0,00

**gas curah**

- Unit susut = 0,2% × 210.000,00 = 420,00
- Target stok = 270.000,00 × 5 ÷ 28 = 48.214,29
- Unit layak = 210.000,00 + 420,00 + 48.214,29 − 33.870,97 = 224.763,32; ditebus = ÷ (1 − 0,15%) = 225.100,97; diklaim 337,65
- Pembelian = 225.100,97 × 9.400 = 2.115.949.112,61; rabat 0,12% = 2.539.138,94; klaim terima = 3.173.923,67; kompensasi = 0,00
- Rata-rata = (318.055.589,62 + 2.115.949.112,61 − 3.173.923,67 − 2.539.138,94 − 0,00) ÷ (33.870,97 + 224.763,32) = 9.388,900752
- Beban pokok barang = 1.971.669.157,91; beban susut = 3.943.338,32; saldo akhir = 48.214,29 × rata-rata = 452.679.143,40; insentif = 0,00

### 4.3 Klaim pemasok dan pembiayaan stok (K-28c, K-28d)

| Pemasok | Klaim, insentif, kompensasi | + rabat | = terhitung | Ditolak | Piutang = bersih × hari ÷ 28 | Uang muka tebusan |
|---|---|---|---|---|---|---|
| pemasok utama | 62.652.749,05 | 48.095.315,72 | 110.748.064,77 | 33.224.419,43 | (77.523.645,34) × 30 ÷ 28 = 83.061.048,58 | 2.100.000.000,00 |
| pemasok pendukung | 2.234.014,95 | 0,00 | 2.234.014,95 | 1.117.007,48 | (1.117.007,48) × 45 ÷ 28 = 1.795.190,59 | 250.000.000,00 |

Bunga pembiayaan stok = 1.924.099.160,97 × 9,5% ÷ 12 = 15.232.451,69; saldo akhir = 50% × persediaan BBM industri = 2.801.914.570,97

### 4.4 Kapasitas depot (K-20 sampai K-23, K-31)

| Aktivitas | Unit ditangani | Jam pompa ÷ tersedia | Unit ÷ kapasitas | Jam orang ÷ tersedia | Utilisasi |
|---|---|---|---|---|---|
| bongkar dan terima | 2.074.221,39 | 105,17 ÷ 364,80 = 0,2883 | ÷ 2.736.000,00 = 0,7581 | 551,93 ÷ 768,00 = 0,7187 | 0,758122 |
| timbun dan dipping | 1.987.110,69 | 26,36 ÷ 576,00 = 0,0458 | ÷ 11.520.000,00 = 0,1725 | 397,42 ÷ 576,00 = 0,6900 | 0,689969 |
| pengisian dan muat | 1.900.000,00 | 181,20 ÷ 927,36 = 0,1954 | ÷ 2.503.872,00 = 0,7588 | 1.264,00 ÷ 2.016,00 = 0,6270 | 0,758825 |

Ruang tangki = 710.357,14 ÷ 1.100.000 = 0,645779. Faktor serap = min(1; 0,758825 ÷ 0,8) = 0,948531

### 4.5 Trip dan armada (K-150, K-110, K-111, K-120, K-124, K-126, K-131)

| Kelas | Segmen | Volume dimuat ÷ muatan | Trip |
|---|---|---|---|
| truk tangki BBM | pelanggan industri | 1.151.727,59 ÷ 8.000 | 143,965949 |
| truk tangki BBM | agen dan pangkalan | 120.180,27 ÷ 5.000 | 24,036054 |
| truk dan skid gas | pelanggan industri | 310.260,24 ÷ 4.000 | 77,565059 |
| truk dan skid gas | agen dan pangkalan | 320.160,08 ÷ 3.000 | 106,720027 |

| Kelas | Unit tersedia → akhir | Hari siap | Unit-hari siap | Unit-hari terpakai | Awak | Km bermuatan | Km total | Uang jalan | Premi trip | Servis | Darurat |
|---|---|---|---|---|---|---|---|---|---|---|---|
| truk tangki BBM | 6 → 7 | 24,5 | 147 | 112,0013 | 12 | 14.399,10 | 28.798,20 | 40.722.124,37 | 12.851.589,88 | 22.179.307,69 | 8.000.000,00 |
| truk dan skid gas | 5 → 5 | 24 | 120 | 92,1425 | 10 | 10.231,96 | 18.603,56 | 31.836.982,43 | 10.489.400,11 | 13.576.158,86 | 0,00 |
| tabung beredar | 3.960 → 4.220 | 0 | 0 | 0,0000 | 0 | 0,00 | 0,00 | 0,00 | 0,00 | 9.999.237,60 | 0,00 |

Utilisasi armada = 204,1439 ÷ 267 = 0,764584; faktor serap = min(1; ÷ 0,8) = 0,955730

### 4.6 Solar, ban, pelumas (K-121 sampai K-123) dan unit baru (K-128)

| Input | Pakai | Target stok | Beli = pakai + target − stok lalu | × harga | Rata-rata | Nilai pakai | Saldo akhir |
|---|---|---|---|---|---|---|---|
| solar | 13.114,2086 | 1.807,6542 | 13.652,7458 | × 13.000 = 177.485.694,90 | 13.000,0000 | 170.484.711,22 | 23.499.504,13 |
| ban | 8,5502 | 11,7814 | 12,0572 | × 3.200.000 = 38.583.151,65 | 3.200.000,0000 | 27.360.552,73 | 37.700.553,18 |
| pelumas | 142,2053 | 195,0354 | 199,6227 | × 55.000 = 10.979.248,02 | 55.000,0000 | 7.821.289,15 | 10.726.948,37 |

| Kelas | Pembelian unit | Penyusutan | Nilai buku akhir |
|---|---|---|---|
| truk tangki BBM | 1.150.000.000,00 | 11.979.166,67 | 1.138.020.833,33 |
| truk dan skid gas | 0,00 | 0,00 | 0,00 |
| tabung beredar | 420.000.000,00 | 3.500.000,00 | 416.500.000,00 |

### 4.7 SDM (K-50 sampai K-58)

Borongan depot = 1.900.000,00 × 12 × 1,05 = 23.940.000,00; premi trip = 23.340.989,99.

| Kelompok | Dasar upah | Gaji | Borongan + premi | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.670.000,00 | 299.376.000,00 | 47.280.989,99 | 22.680.000,00 | 11.340.000,00 | 28.685.664,00 | 409.362.653,99 | 61.903.033,93 | 10.244.880,00 | 239.760.000,00 | 0,00 |
| TIDAK_LANGSUNG | 6.510.000,00 | 54.684.000,00 | 0,00 | 4.340.000,00 | 2.170.000,00 | 5.489.232,00 | 66.683.232,00 | 9.765.000,00 | 1.960.440,00 | 45.880.000,00 | 0,00 |
| STAF_PABRIK | 9.660.000,00 | 115.920.000,00 | 0,00 | 9.660.000,00 | 9.660.000,00 | 12.217.968,00 | 147.457.968,00 | 20.700.000,00 | 4.363.560,00 | 102.120.000,00 | 0,00 |
| JUAL | 9.450.000,00 | 94.500.000,00 | 0,00 | 7.875.000,00 | 7.875.000,00 | 9.960.300,00 | 120.210.300,00 | 16.875.000,00 | 3.557.250,00 | 83.250.000,00 | 0,00 |
| UMUM | 12.075.000,00 | 169.050.000,00 | 0,00 | 14.087.500,00 | 14.087.500,00 | 17.194.870,00 | 214.419.870,00 | 30.187.500,00 | 6.141.025,00 | 148.925.000,00 | 0,00 |

### 4.8 Aset register, sewa, dibayar di muka (K-60 sampai K-65)

| Aset | Tujuan | Belanja modal | Penyusutan | Harga akhir | Akumulasi akhir | Dalam penyelesaian | Laba pelepasan |
|---|---|---|---|---|---|---|---|
| tangki timbun dan pipa depot | PABRIK | 0,00 | 40.000.000,00 | 9.600.000.000,00 | 3.920.000.000,00 | 0,00 | 0,00 |
| pompa, meter, dan filling plant | PABRIK | 0,00 | 30.000.000,00 | 3.600.000.000,00 | 1.860.000.000,00 | 0,00 | 0,00 |
| truk tangki dan truk gas | PABRIK | 0,00 | 77.916.666,67 | 9.350.000.000,00 | 3.895.833.333,33 | 0,00 | 0,00 |
| tabung gas lama | PABRIK | 0,00 | 40.000.000,00 | 4.800.000.000,00 | 2.240.000.000,00 | 0,00 | 0,00 |
| sistem otomasi tangki | PABRIK | 150.000.000,00 | 0,00 | 0,00 | 0,00 | 150.000.000,00 | 0,00 |
| kendaraan pemasaran | JUAL | 0,00 | 3.000.000,00 | 360.000.000,00 | 150.000.000,00 | 0,00 | 0,00 |
| peralatan kantor dan sistem | UMUM | 0,00 | 10.000.000,00 | 480.000.000,00 | 260.000.000,00 | 0,00 | 0,00 |

Sewa: liabilitas 0,00 + tambahan 937.484.876,46 + bunga 0,00 − bayar 30.000.000,00 = 907.484.876,46; penyusutan 26.041.246,57; aset hak guna 911.443.629,89.

Dibayar di muka: 25.000.000,00 + 0,00 − 5.000.000,00 = 20.000.000,00.

### 4.9 Pool depot (K-29 sampai K-34)

| Pool | Dasar | Variabel | Tetap | Tetap terserap | Bagian bertarif |
|---|---|---|---|---|---|
| SDM tidak langsung | 26.673.292,80 | 5.334.658,56 | 21.338.634,24 | 20.240.354,27 | 0,00 |
| staf depot | 58.983.187,20 | 0,00 | 58.983.187,20 | 55.947.376,54 | 0,00 |
| penyusutan depot | 85.583.165,29 | 0,00 | 85.583.165,29 | 81.178.278,11 | 0,00 |
| listrik | 25.250.600,00 | 10.100.240,00 | 15.150.360,00 | 14.370.584,84 | 11.055.118,49 |
| air dan utilitas | 2.525.060,00 | 1.262.530,00 | 1.262.530,00 | 1.197.548,74 | 631.721,06 |
| pemeliharaan pompa | 10.100.240,00 | 4.040.096,00 | 6.060.144,00 | 5.748.233,94 | 3.790.326,34 |
| pemeliharaan tangki | 8.080.192,00 | 0,00 | 8.080.192,00 | 7.664.311,91 | 0,00 |
| keamanan depot | 18.180.432,00 | 0,00 | 18.180.432,00 | 17.244.701,81 | 0,00 |
| tera dan dipping | 6.060.144,00 | 0,00 | 6.060.144,00 | 5.748.233,94 | 0,00 |
| asuransi stok dan depot | 15.150.360,00 | 0,00 | 15.150.360,00 | 14.370.584,84 | 0,00 |

| Produk | Jam orang | Jam pompa | Upah layan | Biaya gudang | Jumlah |
|---|---|---|---|---|---|
| BBM industri | 1.127,3500 | 145,8521 | 83.401.972,16 | 127.209.288,24 | 210.611.260,40 |
| LPG tabung | 848,9625 | 128,0166 | 62.806.711,08 | 100.230.805,77 | 163.037.516,85 |
| gas curah | 237,0404 | 38,8571 | 17.536.378,35 | 32.484.805,36 | 50.021.183,71 |

Beban menganggur depot = jumlah tetap × (1 − 0,948531) = 12.138.939,81

Beban pokok depot = barang 23.588.844.109,86 + susut 51.130.080,97 + layan 423.669.960,96 + menganggur 12.138.939,81 + klaim ditolak 34.341.426,91 − insentif 19.050.000,00 = **24.091.074.518,51**

### 4.10 Pool armada (K-129 sampai K-137)

| Pool | Dasar | Variabel | Tetap | Tetap terserap | Bagian bertarif |
|---|---|---|---|---|---|
| sdm tidak langsung | 40.009.939,20 | 8.001.987,84 | 32.007.951,36 | 30.590.951,87 | 0,00 |
| staf armada | 88.474.780,80 | 0,00 | 88.474.780,80 | 84.557.981,58 | 0,00 |
| penyusutan armada | 128.374.747,94 | 0,00 | 128.374.747,94 | 122.691.567,85 | 0,00 |
| asuransi armada | 24.139.573,60 | 0,00 | 24.139.573,60 | 23.070.909,04 | 0,00 |
| izin dan uji berkala | 15.150.360,00 | 0,00 | 15.150.360,00 | 14.479.650,02 | 0,00 |
| pemeliharaan pool | 12.120.288,00 | 4.848.115,20 | 7.272.172,80 | 6.950.232,01 | 5.393.528,16 |
| telematika | 9.090.216,00 | 0,00 | 9.090.216,00 | 8.687.790,01 | 0,00 |
| utilitas pool | 6.060.144,00 | 3.030.072,00 | 3.030.072,00 | 2.895.930,00 | 1.348.382,04 |
| rumah tangga pool | 5.050.120,00 | 0,00 | 5.050.120,00 | 4.826.550,01 | 0,00 |

| Kelas | Upah awak | Solar | Ban dan pelumas | Uang jalan | Servis | Darurat | Penyusutan unit baru | Overhead | Beban pokok |
|---|---|---|---|---|---|---|---|---|---|
| truk tangki BBM | 133.973.232,22 | 115.682.358,54 | 23.182.548,82 | 40.722.124,37 | 22.179.307,69 | 8.000.000,00 | 11.979.166,67 | 176.936.053,19 | 532.654.791,49 |
| truk dan skid gas | 111.644.360,18 | 54.802.352,68 | 11.999.293,05 | 31.836.982,43 | 13.576.158,86 | 0,00 | 0,00 | 144.437.594,44 | 368.296.741,64 |
| tabung beredar | 0,00 | 0,00 | 0,00 | 0,00 | 9.999.237,60 | 0,00 | 3.500.000,00 | 0,00 | 13.499.237,60 |

Beban menganggur armada = 13.838.432,11; beban pokok armada = **928.289.202,84**. Overhead tunai gabungan = 100.824.193,88 + 78.352.611,80 + servis, darurat = 232.931.509,83 (tanpa uang jalan, yang dibayar tunai lewat kasbon: tidak berakrual, tidak berutang, tidak berPPN masukan)

### 4.11 Laba rugi (K-44, K-45, K-100) dan PPh (K-83)

- Beban pokok penjualan = 24.091.074.518,51 + 928.289.202,84 = 25.019.363.721,35; laba kotor = 609.473.778,65
- Beban penjualan = komisi 11.308.000,00 + promosi 20.200.480,00 + listing 0,00 + SDM 120.210.300,00 + penyusutan 3.000.000,00 + kerugian piutang -11.649.045,42 = 143.069.734,58
- Beban umum = tunai 93.932.232,00 + SDM 214.419.870,00 + penyusutan 10.000.000,00 + imbalan kerja 12.000.000,00 + amortisasi 5.000.000,00 + biaya entitas 5.000.000,00 = 340.352.102,00
- Lain-lain = pelepasan 0,00 + lain 6.000.000,00 − provisi 25.000.000,00 + klaim asuransi 4.800.000,00 = -14.200.000,00
- Laba usaha = 111.851.942,07; penyusutan total = 200.916.666,67 + 26.041.246,57 + 15.479.166,67 = 242.437.079,90
- Beban keuangan = kredit investasi 48.333.333,33 + rekening koran 57.289.433,26 + sewa 0,00 + stok 15.232.451,69 − pendapatan bunga 1.500.000,00 = 119.355.218,29
- Laba sebelum pajak = -7.503.276,22; PPh berjalan = 22% × (320.140.473,58 + 10.000.000,00) = 72.630.904,19; beban kini = -550.720,77; tangguhan = 4.000.000,00
- Laba bersih = **-10.952.555,45**; penghasilan komprehensif lain = 0,00

### 4.12 Pajak dan modal kerja (K-80 sampai K-96)

- PPN keluaran = 11% × 25.628.837.500,00 = 2.819.172.125,00
- PPN masukan = (pembelian 25.858.482.988,66 + 227.048.094,58 + non-bahan 347.064.221,83 + belanja modal 150.000.000,00 + unit baru 1.570.000.000,00) × 11% × 90% = 2.787.106.935,20
- Saldo PPN = 580.712.372,46 + 2.819.172.125,00 − 2.787.106.935,20 − setoran 580.712.372,46 = 32.065.189,80
- Utang PPh = 53.181.624,95 + -550.720,77 − 180.000.000,00 − 0,00 = -127.369.095,81
- Piutang = 23.755.788.883,93 + 1.568.985.000,00 = 25.324.773.883,93; cadangan = 121.916.914,42
- Utang usaha = 26.085.531.083,24 × 1,099 × 7 ÷ 28 = 7.166.999.665,12; utang lain = 347.064.221,83 × 1,099 × 30 ÷ 28 = 408.668.121,21
- Akrual = (93.932.232,00 + 232.931.509,83) × 5 ÷ 28 = 58.368.525,33; imbalan kerja = 514.000.000,00; provisi = 60.000.000,00
- Kasbon = 72.559.106,79 × 2 ÷ 28 = 5.182.793,34; piutang klaim asuransi = klaim bulan ini min(4.800.000,00; 4.800.000,00 × 30 ÷ 28) = 4.800.000,00 + sisa klaim bulan lalu 0,00 = 4.800.000,00
- Aset modal kerja = piutang 25.324.773.883,93 − 121.916.914,42 + persediaan 7.028.191.211,41 + 71.927.005,68 + piutang pemasok 84.856.239,17 + uang muka tebusan 2.350.000.000,00 + kasbon 5.182.793,34 + klaim asuransi 4.800.000,00 + uang muka pemasok 50.000.000,00 + dibayar di muka 20.000.000,00 = **34.817.814.219,11**
- Liabilitas modal kerja = utang usaha 7.166.999.665,12 + utang lain 408.668.121,21 + uang muka pelanggan 380.000.000,00 + akrual 58.368.525,33 + THR 619.935.000,00 + gaji 139.430.533,93 + BPJS 26.267.155,00 + bonus 0,00 + imbalan 514.000.000,00 + PPh -127.369.095,81 + PPN 32.065.189,80 + provisi 60.000.000,00 + pembiayaan stok 2.801.914.570,97 = **12.080.279.665,54**

### 4.13 Arus kas, rekening koran, neraca (K-71, K-102, K-103)

- Operasi = laba -10.952.555,45 + penyusutan 242.437.079,90 + pajak tangguhan 4.000.000,00 − laba pelepasan 0,00 − kenaikan aset -716.912.208,08 + kenaikan liabilitas 130.560.389,00 − pengukuran kembali 0,00 = 1.082.957.121,54
- Investasi = 0,00 − 150.000.000,00 − 1.570.000.000,00 = -1.720.000.000,00
- Pendanaan sebelum revolver = 900.000.000,00 − 200.000.000,00 − pokok sewa 30.000.000,00 − dividen 0,00 = 670.000.000,00
- Kas sebelum revolver = 3.032.957.121,54; kas minimum 3.000.000.000; tarik (lunasi) = -32.957.121,54; saldo revolver = 5.695.986.204,61; kas akhir = **3.000.000.000,00**
- Jumlah aset = kas 3.000.000.000,00 + modal kerja 34.817.814.219,11 + register 15.864.166.666,67 + dalam penyelesaian 150.000.000,00 + hak guna 911.443.629,89 + unit baru 1.554.520.833,33 + pajak tangguhan 26.000.000,00 = **56.323.945.348,99**
- Liabilitas = 12.080.279.665,54 + pinjaman 6.500.000.000,00 + 5.695.986.204,61 + sewa 907.484.876,46 = 25.183.750.746,60; ekuitas = 20.000.000.000,00 + 11.140.194.602,39 + (0,00) = 31.140.194.602,39; jumlah = **56.323.945.348,99**

## 5. Maret 2027

### 5.1 Penjualan (K-10, K-11, K-14)

- Pemenuhan BBM industri = min(1; 1.800.000 ÷ 1.670.000) = 1,000000
- Pemenuhan LPG tabung = min(1; 500.000 ÷ 560.000) = 0,892857
- Pemenuhan gas curah = min(1; 320.000 ÷ 270.000) = 1,000000

| Produk | Segmen | Volume jual | × harga = kotor | − potongan | = neto |
|---|---|---|---|---|---|
| BBM industri | pelanggan industri | 1.500.000,00 | × 14.500 = 21.750.000.000,00 | 65.250.000,00 | 21.684.750.000,00 |
| BBM industri | agen dan pangkalan | 170.000,00 | × 14.300 = 2.431.000.000,00 | 0,00 | 2.431.000.000,00 |
| LPG tabung | pelanggan industri | 120.535,71 | × 12.950 = 1.560.937.500,00 | 0,00 | 1.560.937.500,00 |
| LPG tabung | agen dan pangkalan | 379.464,29 | × 12.400 = 4.705.357.142,86 | 0,00 | 4.705.357.142,86 |
| gas curah | pelanggan industri | 270.000,00 | × 11.150 = 3.010.500.000,00 | 0,00 | 3.010.500.000,00 |
| gas curah | agen dan pangkalan | 0,00 | × 0 = 0,00 | 0,00 | 0,00 |

Pendapatan bersih = 26.256.187.500,00 + 7.136.357.142,86 = **33.392.544.642,86**

### 5.2 Tebusan dan persediaan depot (K-24 sampai K-28b)

**BBM industri**

- Unit susut = 0,25% × 1.670.000,00 = 4.175,00
- Target stok = 1.670.000,00 × 7 ÷ 31 = 377.096,77
- Unit layak = 1.670.000,00 + 4.175,00 + 377.096,77 − 417.500,00 = 1.633.771,77; ditebus = ÷ (1 − 0,2%) = 1.637.045,87; diklaim 3.274,09
- Pembelian = 1.637.045,87 × 13.700 = 22.427.528.363,18; rabat 0,2% = 44.855.056,73; klaim terima = 44.855.056,73; kompensasi = 0,00
- Rata-rata = (5.603.829.141,93 + 22.427.528.363,18 − 44.855.056,73 − 44.855.056,73 − 0,00) ÷ (417.500,00 + 1.633.771,77) = 13.621,621349
- Beban pokok barang = 22.748.107.652,59; beban susut = 56.870.269,13; saldo akhir = 377.096,77 × rata-rata = 5.136.669.469,94; insentif = 25.050.000,00

**LPG tabung**

- Unit susut = 0,1% × 500.000,00 = 500,00
- Target stok = 500.000,00 × 5 ÷ 31 = 80.645,16
- Unit layak = 500.000,00 + 500,00 + 80.645,16 − 89.285,71 = 491.859,45; ditebus = ÷ (1 − 0,1%) = 492.351,80; diklaim 492,35
- Pembelian = 492.351,80 × 10.750 = 5.292.781.837,14; rabat 0,16% = 8.468.450,94; klaim terima = 5.292.781,84; kompensasi = 13.392.857,14
- Rata-rata = (971.682.926,08 + 5.292.781.837,14 − 5.292.781,84 − 8.468.450,94 − 13.392.857,14) ÷ (89.285,71 + 491.859,45) = 10.732,792921
- Beban pokok barang = 5.366.396.460,61; beban susut = 5.366.396,46; saldo akhir = 80.645,16 × rata-rata = 865.547.816,23; insentif = 0,00

**gas curah**

- Unit susut = 0,2% × 270.000,00 = 540,00
- Target stok = 270.000,00 × 5 ÷ 31 = 43.548,39
- Unit layak = 270.000,00 + 540,00 + 43.548,39 − 48.214,29 = 265.874,10; ditebus = ÷ (1 − 0,15%) = 266.273,51; diklaim 399,41
- Pembelian = 266.273,51 × 9.400 = 2.502.971.009,51; rabat 0,12% = 3.003.565,21; klaim terima = 3.754.456,51; kompensasi = 0,00
- Rata-rata = (452.679.143,40 + 2.502.971.009,51 − 3.754.456,51 − 3.003.565,21 − 0,00) ÷ (48.214,29 + 265.874,10) = 9.388,733402
- Beban pokok barang = 2.534.958.018,60; beban susut = 5.069.916,04; saldo akhir = 43.548,39 × rata-rata = 408.864.196,55; insentif = 0,00

### 5.3 Klaim pemasok dan pembiayaan stok (K-28c, K-28d)

| Pemasok | Klaim, insentif, kompensasi | + rabat | = terhitung | Ditolak | Piutang = bersih × hari ÷ 31 | Uang muka tebusan |
|---|---|---|---|---|---|---|
| pemasok utama | 87.106.241,82 | 56.327.072,88 | 143.433.314,70 | 43.029.994,41 | (100.403.320,29) × 30 ÷ 31 = 97.164.503,50 | 2.800.000.000,00 |
| pemasok pendukung | 5.238.910,40 | 0,00 | 5.238.910,40 | 2.619.455,20 | (2.619.455,20) × 45 ÷ 31 = 3.802.434,97 | 340.000.000,00 |

Bunga pembiayaan stok = 2.801.914.570,97 × 9,5% ÷ 12 = 22.181.823,69; saldo akhir = 50% × persediaan BBM industri = 2.568.334.734,97

### 5.4 Kapasitas depot (K-20 sampai K-23, K-31)

| Aktivitas | Unit ditangani | Jam pompa ÷ tersedia | Unit ÷ kapasitas | Jam orang ÷ tersedia | Utilisasi |
|---|---|---|---|---|---|
| bongkar dan terima | 2.395.671,18 | 120,85 ÷ 395,20 = 0,3058 | ÷ 2.964.000,00 = 0,8083 | 636,85 ÷ 832,00 = 0,7654 | 0,808256 |
| timbun dan dipping | 2.417.835,59 | 31,82 ÷ 624,00 = 0,0510 | ÷ 12.480.000,00 = 0,1937 | 483,57 ÷ 624,00 = 0,7749 | 0,774947 |
| pengisian dan muat | 2.440.000,00 | 227,20 ÷ 1.004,64 = 0,2262 | ÷ 2.712.528,00 = 0,8995 | 1.580,00 ÷ 2.184,00 = 0,7234 | 0,899530 |

Ruang tangki = 641.612,90 ÷ 1.100.000 = 0,583284. Faktor serap = min(1; 0,899530 ÷ 0,8) = 1,000000

### 5.5 Trip dan armada (K-150, K-110, K-111, K-120, K-124, K-126, K-131)

| Kelas | Segmen | Volume dimuat ÷ muatan | Trip |
|---|---|---|---|
| truk tangki BBM | pelanggan industri | 1.502.253,38 ÷ 8.000 | 187,781673 |
| truk tangki BBM | agen dan pangkalan | 170.255,38 ÷ 5.000 | 34,051077 |
| truk dan skid gas | pelanggan industri | 390.866,28 ÷ 4.000 | 97,716571 |
| truk dan skid gas | agen dan pangkalan | 379.654,11 ÷ 3.000 | 126,551371 |

| Kelas | Unit tersedia → akhir | Hari siap | Unit-hari siap | Unit-hari terpakai | Awak | Km bermuatan | Km total | Uang jalan | Premi trip | Servis | Darurat |
|---|---|---|---|---|---|---|---|---|---|---|---|
| truk tangki BBM | 7 → 7 | 27 | 189 | 147,8885 | 14 | 18.943,42 | 37.886,83 | 53.874.664,99 | 16.933.024,54 | 27.964.351,65 | 0,00 |
| truk dan skid gas | 5 → 5 | 27 | 135 | 112,1340 | 10 | 12.534,97 | 22.790,86 | 39.106.765,61 | 12.800.090,92 | 15.344.208,58 | 0,00 |
| tabung beredar | 4.220 → 4.180 | 0 | 0 | 0,0000 | 0 | 0,00 | 0,00 | 0,00 | 0,00 | 10.709.031,97 | 0,00 |

Utilisasi armada = 260,0225 ÷ 324 = 0,802538; faktor serap = min(1; ÷ 0,8) = 1,000000

### 5.6 Solar, ban, pelumas (K-121 sampai K-123) dan unit baru (K-128)

| Input | Pakai | Target stok | Beli = pakai + target − stok lalu | × harga | Rata-rata | Nilai pakai | Saldo akhir |
|---|---|---|---|---|---|---|---|
| solar | 16.871,4389 | 1.632,7199 | 16.696,5046 | × 13.400 = 223.733.161,45 | 13.360,9244 | 225.418.018,62 | 21.814.646,96 |
| ban | 10,9960 | 10,6413 | 9,8559 | × 3.200.000 = 31.538.742,34 | 3.200.000,0000 | 35.187.182,97 | 34.052.112,55 |
| pelumas | 182,0331 | 176,1610 | 163,1587 | × 55.000 = 8.973.726,70 | 55.000,0000 | 10.011.818,48 | 9.688.856,59 |

| Kelas | Pembelian unit | Penyusutan | Nilai buku akhir |
|---|---|---|---|
| truk tangki BBM | 0,00 | 11.979.166,67 | 1.126.041.666,67 |
| truk dan skid gas | 0,00 | 0,00 | 0,00 |
| tabung beredar | 0,00 | 3.500.000,00 | 413.000.000,00 |

### 5.7 SDM (K-50 sampai K-58)

Borongan depot = 2.440.000,00 × 12 × 1,05 = 30.744.000,00; premi trip = 29.733.115,46.

| Kelompok | Dasar upah | Gaji | Borongan + premi | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.670.000,00 | 299.376.000,00 | 60.477.115,46 | 22.680.000,00 | 11.340.000,00 | 28.685.664,00 | 422.558.779,46 | 58.040.825,07 | 9.253.440,00 | 0,00 | 11.340.000,00 |
| TIDAK_LANGSUNG | 6.510.000,00 | 54.684.000,00 | 0,00 | 4.340.000,00 | 2.170.000,00 | 5.489.232,00 | 66.683.232,00 | 8.820.000,00 | 1.770.720,00 | 0,00 | 2.170.000,00 |
| STAF_PABRIK | 9.660.000,00 | 115.920.000,00 | 0,00 | 9.660.000,00 | 9.660.000,00 | 12.217.968,00 | 147.457.968,00 | 18.696.774,19 | 3.941.280,00 | 0,00 | 9.660.000,00 |
| JUAL | 9.450.000,00 | 94.500.000,00 | 0,00 | 7.875.000,00 | 7.875.000,00 | 9.960.300,00 | 120.210.300,00 | 15.241.935,48 | 3.213.000,00 | 0,00 | 7.875.000,00 |
| UMUM | 12.075.000,00 | 169.050.000,00 | 0,00 | 14.087.500,00 | 14.087.500,00 | 17.194.870,00 | 214.419.870,00 | 27.266.129,03 | 5.546.732,26 | 0,00 | 14.087.500,00 |

### 5.8 Aset register, sewa, dibayar di muka (K-60 sampai K-65)

| Aset | Tujuan | Belanja modal | Penyusutan | Harga akhir | Akumulasi akhir | Dalam penyelesaian | Laba pelepasan |
|---|---|---|---|---|---|---|---|
| tangki timbun dan pipa depot | PABRIK | 0,00 | 40.000.000,00 | 9.600.000.000,00 | 3.960.000.000,00 | 0,00 | 0,00 |
| pompa, meter, dan filling plant | PABRIK | 0,00 | 30.000.000,00 | 3.600.000.000,00 | 1.890.000.000,00 | 0,00 | 0,00 |
| truk tangki dan truk gas | PABRIK | 0,00 | 77.916.666,67 | 9.350.000.000,00 | 3.973.750.000,00 | 0,00 | 0,00 |
| tabung gas lama | PABRIK | 0,00 | 40.000.000,00 | 4.800.000.000,00 | 2.280.000.000,00 | 0,00 | 0,00 |
| sistem otomasi tangki | PABRIK | 200.000.000,00 | 5.833.333,33 | 350.000.000,00 | 5.833.333,33 | 0,00 | 0,00 |
| kendaraan pemasaran | JUAL | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 20.000.000,00 |
| peralatan kantor dan sistem | UMUM | 0,00 | 10.000.000,00 | 480.000.000,00 | 270.000.000,00 | 0,00 | 0,00 |

Sewa: liabilitas 907.484.876,46 + tambahan 0,00 + bunga 7.562.373,97 − bayar 30.000.000,00 = 885.047.250,43; penyusutan 26.041.246,57; aset hak guna 885.402.383,32.

Dibayar di muka: 20.000.000,00 + 0,00 − 2.000.000,00 = 18.000.000,00.

### 5.9 Pool depot (K-29 sampai K-34)

| Pool | Dasar | Variabel | Tetap | Tetap terserap | Bagian bertarif |
|---|---|---|---|---|---|
| SDM tidak langsung | 26.673.292,80 | 5.334.658,56 | 21.338.634,24 | 21.338.634,24 | 0,00 |
| staf depot | 58.983.187,20 | 0,00 | 58.983.187,20 | 58.983.187,20 | 0,00 |
| penyusutan depot | 87.916.498,63 | 0,00 | 87.916.498,63 | 87.916.498,63 | 0,00 |
| listrik | 25.376.853,00 | 10.150.741,20 | 15.226.111,80 | 15.226.111,80 | 13.495.791,59 |
| air dan utilitas | 2.537.685,30 | 1.268.842,65 | 1.268.842,65 | 1.268.842,65 | 771.188,09 |
| pemeliharaan pompa | 10.150.741,20 | 4.060.296,48 | 6.090.444,72 | 6.090.444,72 | 4.627.128,55 |
| pemeliharaan tangki | 8.120.592,96 | 0,00 | 8.120.592,96 | 8.120.592,96 | 0,00 |
| keamanan depot | 18.271.334,16 | 0,00 | 18.271.334,16 | 18.271.334,16 | 0,00 |
| tera dan dipping | 6.090.444,72 | 0,00 | 6.090.444,72 | 6.090.444,72 | 0,00 |
| asuransi stok dan depot | 15.226.111,80 | 0,00 | 15.226.111,80 | 15.226.111,80 | 0,00 |

| Produk | Jam orang | Jam pompa | Upah layan | Biaya gudang | Jumlah |
|---|---|---|---|---|---|
| BBM industri | 1.407,9661 | 182,2171 | 88.126.922,35 | 139.132.631,23 | 227.259.553,58 |
| LPG tabung | 996,9407 | 149,3117 | 62.400.167,38 | 103.688.634,55 | 166.088.801,93 |
| gas curah | 295,5094 | 48,3391 | 18.496.422,06 | 35.419.584,22 | 53.916.006,27 |

Beban menganggur depot = jumlah tetap × (1 − 1,000000) = 0,00

Beban pokok depot = barang 30.649.462.131,79 + susut 67.306.581,63 + layan 447.264.361,78 + menganggur 0,00 + klaim ditolak 45.649.449,61 − insentif 25.050.000,00 = **31.184.632.524,82**

### 5.10 Pool armada (K-129 sampai K-137)

| Pool | Dasar | Variabel | Tetap | Tetap terserap | Bagian bertarif |
|---|---|---|---|---|---|
| sdm tidak langsung | 40.009.939,20 | 8.001.987,84 | 32.007.951,36 | 32.007.951,36 | 0,00 |
| staf armada | 88.474.780,80 | 0,00 | 88.474.780,80 | 88.474.780,80 | 0,00 |
| penyusutan armada | 131.874.747,94 | 0,00 | 131.874.747,94 | 131.874.747,94 | 0,00 |
| asuransi armada | 26.442.680,83 | 0,00 | 26.442.680,83 | 26.442.680,83 | 0,00 |
| izin dan uji berkala | 15.226.111,80 | 0,00 | 15.226.111,80 | 15.226.111,80 | 0,00 |
| pemeliharaan pool | 12.180.889,44 | 4.872.355,78 | 7.308.533,66 | 7.308.533,66 | 6.577.680,30 |
| telematika | 9.135.667,08 | 0,00 | 9.135.667,08 | 9.135.667,08 | 0,00 |
| utilitas pool | 6.090.444,72 | 3.045.222,36 | 3.045.222,36 | 3.045.222,36 | 1.808.862,08 |
| rumah tangga pool | 5.075.370,60 | 0,00 | 5.075.370,60 | 5.075.370,60 | 0,00 |

| Kelas | Upah awak | Solar | Ban dan pelumas | Uang jalan | Servis | Darurat | Penyusutan unit baru | Overhead | Beban pokok |
|---|---|---|---|---|---|---|---|---|---|
| truk tangki BBM | 147.895.572,81 | 156.416.749,72 | 30.498.898,35 | 53.874.664,99 | 27.964.351,65 | 0,00 | 11.979.166,67 | 200.023.351,96 | 628.652.756,14 |
| truk dan skid gas | 105.639.694,87 | 69.001.268,90 | 14.700.103,10 | 39.106.765,61 | 15.344.208,58 | 0,00 | 0,00 | 142.873.822,83 | 386.665.863,88 |
| tabung beredar | 0,00 | 0,00 | 0,00 | 0,00 | 10.709.031,97 | 0,00 | 3.500.000,00 | 0,00 | 14.209.031,97 |

Beban menganggur armada = 0,00; beban pokok armada = **1.029.527.651,99**. Overhead tunai gabungan = 104.667.871,37 + 82.537.706,85 + servis, darurat = 241.223.170,41 (tanpa uang jalan, yang dibayar tunai lewat kasbon: tidak berakrual, tidak berutang, tidak berPPN masukan)

### 5.11 Laba rugi (K-44, K-45, K-100) dan PPh (K-83)

- Beban pokok penjualan = 31.184.632.524,82 + 1.029.527.651,99 = 32.214.160.176,80; laba kotor = 1.178.384.466,05
- Beban penjualan = komisi 14.272.714,29 + promosi 20.301.482,40 + listing 0,00 + SDM 120.210.300,00 + penyusutan 0,00 + kerugian piutang 22.681.608,44 = 177.466.105,13
- Beban umum = tunai 94.401.893,16 + SDM 214.419.870,00 + penyusutan 10.000.000,00 + imbalan kerja 12.000.000,00 + amortisasi 2.000.000,00 + biaya entitas 5.000.000,00 = 337.821.763,16
- Lain-lain = pelepasan 20.000.000,00 + lain 0,00 − provisi 5.000.000,00 + klaim asuransi 0,00 = 15.000.000,00
- Laba usaha = 678.096.597,76; penyusutan total = 203.750.000,00 + 26.041.246,57 + 15.479.166,67 = 245.270.413,23
- Beban keuangan = kredit investasi 54.166.666,67 + rekening koran 56.959.862,05 + sewa 7.562.373,97 + stok 22.181.823,69 − pendapatan bunga 1.500.000,00 = 139.370.726,37
- Laba sebelum pajak = 538.725.871,39; PPh berjalan = 22% × (858.866.344,97 + 15.000.000,00) = 192.250.595,89; beban kini = 119.619.691,71; tangguhan = 2.000.000,00
- Laba bersih = **417.106.179,69**; penghasilan komprehensif lain = -15.000.000,00

### 5.12 Pajak dan modal kerja (K-80 sampai K-96)

- PPN keluaran = 11% × 33.392.544.642,86 = 3.673.179.910,71
- PPN masukan = (pembelian 30.223.281.209,82 + 264.245.630,49 + non-bahan 355.926.545,97 + belanja modal 200.000.000,00 + unit baru 0,00) × 11% × 90% = 3.073.301.885,24
- Saldo PPN = 32.065.189,80 + 3.673.179.910,71 − 3.073.301.885,24 − setoran 32.065.189,80 = 599.878.025,47
- Utang PPh = -127.369.095,81 + 119.619.691,71 − 180.000.000,00 − 140.000.000,00 = -327.749.404,11
- Piutang = 28.204.227.217,74 + 1.788.693.387,10 = 29.992.920.604,84; cadangan = 144.598.522,86
- Utang usaha = 30.487.526.840,32 × 1,099 × 7 ÷ 31 = 7.565.823.999,44; utang lain = 355.926.545,97 × 1,099 × 30 ÷ 31 = 378.545.103,89
- Akrual = (94.401.893,16 + 241.223.170,41) × 5 ÷ 31 = 54.133.074,77; imbalan kerja = 541.000.000,00; provisi = 53.000.000,00
- Kasbon = 92.981.430,60 × 2 ÷ 31 = 5.998.801,97; piutang klaim asuransi = klaim bulan ini min(0,00; 0,00 × 30 ÷ 31) = 0,00 + sisa klaim bulan lalu 0,00 = 0,00
- Aset modal kerja = piutang 29.992.920.604,84 − 144.598.522,86 + persediaan 6.411.081.482,71 + 65.555.616,11 + piutang pemasok 100.966.938,47 + uang muka tebusan 3.140.000.000,00 + kasbon 5.998.801,97 + klaim asuransi 0,00 + uang muka pemasok 70.000.000,00 + dibayar di muka 18.000.000,00 = **39.659.924.921,24**
- Liabilitas modal kerja = utang usaha 7.565.823.999,44 + utang lain 378.545.103,89 + uang muka pelanggan 500.000.000,00 + akrual 54.133.074,77 + THR 0,00 + gaji 128.065.663,78 + BPJS 23.725.172,26 + bonus 45.132.500,00 + imbalan 541.000.000,00 + PPh -327.749.404,11 + PPN 599.878.025,47 + provisi 53.000.000,00 + pembiayaan stok 2.568.334.734,97 = **12.129.888.870,48**

### 5.13 Arus kas, rekening koran, neraca (K-71, K-102, K-103)

- Operasi = laba 417.106.179,69 + penyusutan 245.270.413,23 + pajak tangguhan 2.000.000,00 − laba pelepasan 20.000.000,00 − kenaikan aset 4.842.110.702,14 + kenaikan liabilitas 49.609.204,94 − pengukuran kembali 15.000.000,00 = -4.163.124.904,27
- Investasi = 230.000.000,00 − 200.000.000,00 − 0,00 = 30.000.000,00
- Pendanaan sebelum revolver = 0,00 − 220.000.000,00 − pokok sewa 22.437.626,03 − dividen 1.500.000.000,00 = -1.742.437.626,03
- Kas sebelum revolver = -2.875.562.530,30; kas minimum 3.000.000.000; tarik (lunasi) = 5.875.562.530,30; saldo revolver = 11.571.548.734,91; kas akhir = **3.000.000.000,00**
- Jumlah aset = kas 3.000.000.000,00 + modal kerja 39.659.924.921,24 + register 15.800.416.666,67 + dalam penyelesaian 0,00 + hak guna 885.402.383,32 + unit baru 1.539.041.666,67 + pajak tangguhan 24.000.000,00 = **60.908.785.637,90**
- Liabilitas = 12.129.888.870,48 + pinjaman 6.280.000.000,00 + 11.571.548.734,91 + sewa 885.047.250,43 = 30.866.484.855,82; ekuitas = 20.000.000.000,00 + 10.057.300.782,08 + (-15.000.000,00) = 30.042.300.782,08; jumlah = **60.908.785.637,90**

## 6. Ringkasan pos laporan (sama dengan `kunci.csv`)

| Pos | Nama | Januari | Februari | Maret |
|---|---|---|---|---|
| L1.13.PPH_YTD | PPh badan tahun berjalan | 73.181.625 | 72.630.904 | 192.250.596 |
| L1.13.PPH | Beban PPh badan bulan ini | 73.181.625 | -550.721 | 119.619.692 |
| L1.13.PAJAK_TANGGUHAN | Beban (manfaat) pajak tangguhan | 2.000.000 | 4.000.000 | 2.000.000 |
| L1.13.UTANG_PPH | Utang (lebih bayar) PPh badan | 53.181.625 | -127.369.096 | -327.749.404 |
| L1.13.PPH_FINAL | Beban PPh final | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | Utang (dibayar di muka) PPh final | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | PPN keluaran | 3.415.626.500 | 2.819.172.125 | 3.673.179.911 |
| L1.13.DASAR_BELI_LAIN | Pembelian non-bahan kena PPN | 356.768.479 | 347.064.222 | 355.926.546 |
| L1.13.PPN_MASUKAN | PPN masukan | 2.834.914.128 | 2.787.106.935 | 3.073.301.885 |
| L1.13.SETOR_PPN | Setoran PPN | 210.000.000 | 580.712.372 | 32.065.190 |
| L1.13.SALDO_PPN | Saldo PPN kurang (lebih) bayar | 580.712.372 | 32.065.190 | 599.878.025 |
| L1.13.OCI_UKUR_ULANG | OCI pengukuran kembali imbalan kerja | 0 | 0 | -15.000.000 |
| L1.13.OCI_LINDUNG | OCI lindung nilai arus kas | 0 | 0 | 0 |
| L1.13.OCI | Penghasilan komprehensif lain | 0 | 0 | -15.000.000 |
| L1.13.AKUM_OCI | Akumulasi penghasilan komprehensif lain | 0 | 0 | -15.000.000 |
| L1.13.MODAL | Modal disetor | 20.000.000.000 | 20.000.000.000 | 20.000.000.000 |
| L1.13.SALDO_LABA | Saldo laba | 11.151.147.158 | 11.140.194.602 | 10.057.300.782 |
| L1.15.PENDAPATAN | Pendapatan bersih | 31.051.150.000 | 25.628.837.500 | 33.392.544.643 |
| L1.15.HPP | Beban pokok penjualan | 30.054.915.370 | 25.019.363.721 | 32.214.160.177 |
| L1.15.LABA_KOTOR | Laba kotor | 996.234.630 | 609.473.779 | 1.178.384.466 |
| L1.15.BEBAN_JUAL | Beban penjualan | 167.795.260 | 143.069.735 | 177.466.105 |
| L1.15.BEBAN_UMUM | Beban umum dan administrasi | 339.791.870 | 340.352.102 | 337.821.763 |
| L1.15.LAIN | Pendapatan (beban) lain-lain | -5.000.000 | -14.200.000 | 15.000.000 |
| L1.15.EBIT | Laba usaha | 483.647.500 | 111.851.942 | 678.096.598 |
| L1.15.PENY_TOTAL | Penyusutan | 200.916.667 | 242.437.080 | 245.270.413 |
| L1.15.EBITDA | Laba usaha sebelum penyusutan (EBITDA) | 684.564.166 | 354.289.022 | 923.367.011 |
| L1.15.KEUANGAN | Beban keuangan bersih | 156.003.750 | 119.355.218 | 139.370.726 |
| L1.15.LSP | Laba sebelum pajak | 327.643.750 | -7.503.276 | 538.725.871 |
| L1.15.LABA_BERSIH | Laba bersih | 252.462.125 | -10.952.555 | 417.106.180 |
| L1.15.LABA_KOMPREHENSIF | Laba komprehensif | 252.462.125 | -10.952.555 | 402.106.180 |
| L1.15.KAS | Kas dan setara kas | 3.000.000.000 | 3.000.000.000 | 3.000.000.000 |
| L1.15.MK_ASET | Aset modal kerja | 35.534.726.427 | 34.817.814.219 | 39.659.924.921 |
| L1.15.MK_LIAB | Liabilitas modal kerja | 11.949.719.277 | 12.080.279.666 | 12.129.888.870 |
| L1.15.TOTAL_ASET | Jumlah aset | 54.629.809.761 | 56.323.945.349 | 60.908.785.638 |
| L1.15.TOTAL_LIAB | Jumlah liabilitas | 23.478.662.603 | 25.183.750.747 | 30.866.484.856 |
| L1.15.EKUITAS | Ekuitas | 31.151.147.158 | 31.140.194.602 | 30.042.300.782 |
| L1.15.AK_OPERASI | Arus kas operasi | 1.471.056.674 | 1.082.957.122 | -4.163.124.904 |
| L1.15.AK_INVESTASI | Arus kas investasi | 0 | -1.720.000.000 | 30.000.000 |
| L1.15.AK_PENDANAAN_DASAR | Arus kas pendanaan sebelum rekening koran | -200.000.000 | 670.000.000 | -1.742.437.626 |
| L1.15.AK_PENDANAAN | Arus kas pendanaan | -3.471.056.674 | 637.042.878 | 4.133.124.904 |
| L1.15.ARUS_KAS_BERSIH | Arus kas bersih | -2.000.000.000 | 0 | 0 |

## 7. Pemeriksaan identitas

77 butir dihitung dengan pecahan penuh, semuanya tepat nol:

- tb_awal berjumlah nol
- aset - liab - ekuitas
- kas - kas metode langsung
- kas awal + arus bersih - kas akhir
- mutasi unit BBM industri
- stok akhir = target BBM industri
- saldo Rp = unit x rata-rata BBM industri
- mutasi unit LPG tabung
- stok akhir = target LPG tabung
- saldo Rp = unit x rata-rata LPG tabung
- mutasi unit gas curah
- stok akhir = target gas curah
- saldo Rp = unit x rata-rata gas curah
- saldo Rp input solar
- stok input = target solar
- saldo Rp input ban
- stok input = target ban
- saldo Rp input pelumas
- stok input = target pelumas
- rabat produk - rabat pemasok
- klaim terhitung - komponen
- pool depot habis
- pool armada habis
- upah langsung habis
- biaya bersama habis
- beban input kelas = nilai pakai
