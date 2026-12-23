# KUNCI OPS-33: restoran satu outlet rekaan dengan gudang bahan, dapur, dan ruang makan (REKAAN)

Semua angka REKAAN. Dihitung tangan (skrip aritmetika penyusun, pecahan penuh) dari `KEBIJAKAN.md` OPS-33 dan `masukan/` apa adanya, tanpa melihat registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis: `kunci.csv` ke rupiah, `kunci_rinci.csv` enam desimal. Koma = desimal, titik = pemisah ribuan. Urutan langkah mengikuti K-248.

## 1. Cerita bisnis

Satu restoran punya tiga kegiatan dalam satu entitas. **Gudang** membeli daging, sayur, dan bahan kering, lalu mengirimnya ke dapur pada biaya rata-rata tanpa laba. **Dapur** memasak tiga kelompok menu untuk tamu dine-in, take-away, dan delivery online (platform memotong komisi 20%). **Ruang makan** menerima tamu di dua zona dan menagih biaya layanan per cover; jumlah tamu yang duduk menentukan porsi dine-in dapur. Penjualan gudang ke dapur dieliminasi sekali di lapis umum.

Januari normal, Februari sepi, Maret ramai. Ketiga engine bekerja di bawah kapasitas normal di Januari dan Februari sehingga timbul beban menganggur; di Maret ruang makan mencapai okupansi normal. Februari: oven baru dibeli dan dipakai, pinjaman 150 juta cair, pesangon dibayar. Maret: sewa ruko outlet kedua dimulai, kendaraan lama dijual rugi, THR, PPh 29, dan dividen dibayar.

## 2. Angka masukan dalam bahasa biasa

### 2.1 Kalender dan indeks (K-05, K-07)
| Bulan | Hari kalender | Hari kerja | Inflasi | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| Januari | 31 | 26 | 0,4% | 1,00400000 | 1,05 |
| Februari | 28 | 24 | 0,6% | 1,01002400 | 1,05 |
| Maret | 31 | 26 | 0,5% | 1,01507412 | 1,05 |

### 2.2 Ruang makan
| Zona | Transaksi Jan / Feb / Mar | Cover per transaksi | Kursi tersedia Jan / Feb / Mar | Hari jual Jan / Feb / Mar | Putaran per hari | Biaya layanan | Jam orang; jam alat per cover | Listrik per cover | Luas per kursi |
|---|---|---|---|---|---|---|---|---|---|
| area duduk utama | 3.600 / 3.150 / 3.900 | 2,5 | 100 / 100 / 100 | 31 / 28 / 30 | 8 | 5.000 | 0,1; 0,05 | 0,15 | 1,4 |
| teras dan area luar | 1.100 / 1.000 / 1.300 | 2 | 40 / 30 / 40 | 31 / 28 / 30 | 8 | 3.000 | 0,08; 0,03 | 0,05 | 1,6 |

Perlengkapan meja 0,5 satuan per cover, harga 1.200, stok 10 hari.

### 2.3 Menu dan resep
Transaksi take-away 2.400 / 2.100 / 2.600; delivery 3.000 / 2.700 / 3.300. Diskon 10% hanya delivery; void 0,5% hanya dine-in; komisi 20%.

| Menu | Porsi per cover / transaksi take-away / transaksi delivery | Harga dine-in / take-away / delivery | Susut persiapan | protein | sayur dan buah | bahan kering dan bumbu | susu dan minuman dasar | kemasan |
|---|---|---|---|---|---|---|---|---|
| menu makanan utama | 0,9 / 1,2 / 1,5 | 45.000 / 45.000 / 50.000 | 5% | 0,15 | 0,08 | 0,03 | 0 | 0,5 |
| menu minuman | 1,1 / 0,8 / 1 | 20.000 / 20.000 / 23.000 | 0% | 0 | 0 | 0,02 | 0,12 | 0,4 |
| camilan dan dessert | 0,4 / 0,3 / 0,4 | 25.000 / 25.000 / 28.000 | 2% | 0 | 0,05 | 0,06 | 0,03 | 0,5 |

| Bahan dapur | Asal | Porsi berlebih | Hari stok | Stok awal | Saldo awal Rp |
|---|---|---|---|---|---|
| protein | INTERNAL (daging dan ayam beku) | 2% | 2 | 90 | 7.560.000 |
| sayur dan buah | INTERNAL (sayur dan buah segar) | 4% | 1 | 30 | 525.000 |
| bahan kering dan bumbu | INTERNAL (bahan kering dan bumbu) | 0% | 4 | 60 | 1.860.000 |
| susu dan minuman dasar | BELI | 0% | 3 | 110 | 2.420.000 |
| kemasan | BELI | 0% | 10 | 9.000 | 13.500.000 |

### 2.4 Gudang
| Bahan | Harga beli Jan / Feb / Mar | Hari stok (tunggu + siklus + par) | Ditolak saat terima | Waste | Dibuang | Stok awal kg | Saldo awal Rp |
|---|---|---|---|---|---|---|---|
| daging dan ayam beku | 85.000 / 85.000 / 88.000 | 9 | 0,5% | 1% | 0% | 380 | 31.920.000 |
| sayur dan buah segar | 18.000 / 20.000 / 18.000 | 4 | 2% | 5% | 2% | 120 | 2.100.000 |
| bahan kering dan bumbu | 32.000 / 32.000 / 32.000 | 15 | 0% | 0,5% | 0% | 900 | 27.900.000 |

### 2.5 SDM
| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur |
|---|---|---|---|---|
| LANGSUNG | 58 | 3.900.000 | 400.000 | 8% |
| TIDAK_LANGSUNG | 6 | 4.200.000 | 400.000 | 0% |
| STAF_PABRIK | 4 | 7.000.000 | 1.000.000 | 0% |
| JUAL | 3 | 6.000.000 | 1.000.000 | 0% |
| UMUM | 5 | 8.500.000 | 1.500.000 | 0% |

### 2.6 Saldo pembuka
| Pos | Rp |
|---|---|
| Kas | 650.000.000 |
| Piutang − cadangan | 117.000.000 − 475.000 |
| Persediaan (gudang + dapur + ruang makan) | 90.425.000 |
| Biaya dibayar di muka | 3.000.000 |
| Nilai buku aset tetap | 1.233.000.000 |
| Pajak tangguhan | 5.000.000 |
| **Jumlah aset** | **2.097.950.000** |
| Liabilitas modal kerja (usaha + lain + akrual + THR + gaji + BPJS + bonus + imbalan + PPh + PPN) | 98.000.000 + 46.000.000 + 28.000.000 + 285.000.000 + 49.032.257 + 16.180.646 + 0 + 160.000.000 + 9.000.000 + 21.000.000 = 712.212.903 |
| Pinjaman | 600.000.000 |
| Modal + saldo laba | 700.000.000 + 85.737.097 |
| **Liabilitas + ekuitas** | **2.097.950.000** |

Input lain (tarif pajak, hari, aset, sewa, pinjaman, dan sebagainya) tampak di langkah hitung.

## 3. Hitungan Januari 2027 (31 hari kalender, 26 hari kerja)

### 3.1 Cover (K-210, K-211, K-220, K-221)
| Zona | Permintaan | Kapasitas = kursi × hari × putaran | Terlayani = min | Biaya layanan | Energi langsung (K-228) |
|---|---|---|---|---|---|
| area duduk utama | 3.600 × 2,5 = 9.000 | 100 × 31 × 8 = 24.800 | **9.000** | × 5.000 = **45.000.000** | 9.000 × 0,15 × 1.500 × indeks = 2.033.100 |
| teras dan area luar | 1.100 × 2 = 2.200 | 40 × 31 × 8 = 9.920 | **2.200** | × 3.000 = **6.600.000** | 2.200 × 0,05 × 1.500 × indeks = 165.660 |

Okupansi total = 11.200 ÷ 34.720 = **0,322581**.

### 3.2 Porsi dan pendapatan menu (K-110 sampai K-118)
| Menu | Saluran | Porsi | Kotor = porsi × harga | Diskon | Void | Neto |
|---|---|---|---|---|---|---|
| menu makanan utama | dine-in | 10.080 | × 45.000 = 453.600.000 | 0 | 2.268.000 | **451.332.000** |
| menu makanan utama | take-away | 2.880 | × 45.000 = 129.600.000 | 0 | 0 | **129.600.000** |
| menu makanan utama | delivery online | 4.500 | × 50.000 = 225.000.000 | 22.500.000 | 0 | **202.500.000** |
| menu minuman | dine-in | 12.320 | × 20.000 = 246.400.000 | 0 | 1.232.000 | **245.168.000** |
| menu minuman | take-away | 1.920 | × 20.000 = 38.400.000 | 0 | 0 | **38.400.000** |
| menu minuman | delivery online | 3.000 | × 23.000 = 69.000.000 | 6.900.000 | 0 | **62.100.000** |
| camilan dan dessert | dine-in | 4.480 | × 25.000 = 112.000.000 | 0 | 560.000 | **111.440.000** |
| camilan dan dessert | take-away | 720 | × 25.000 = 18.000.000 | 0 | 0 | **18.000.000** |
| camilan dan dessert | delivery online | 1.200 | × 28.000 = 33.600.000 | 3.360.000 | 0 | **30.240.000** |

Volume jual = produksi: menu makanan utama **17.460**; menu minuman **17.240**; camilan dan dessert **6.400**. Komisi platform = 294.840.000 × 20% = **58.968.000**.

### 3.3 Jam dan utilisasi dapur (K-120 sampai K-122)
| Menu | Masuk persiapan = produksi ÷ (1 − susut) | Jam alat | Jam kru | Energi proses (K-128) |
|---|---|---|---|---|
| menu makanan utama | 18.378,9474 | 707,5895 | 2.481,1579 | 23.402.336 |
| menu minuman | 17.240,0000 | 172,4000 | 862,0000 | 1.298.172 |
| camilan dan dessert | 6.530,6122 | 193,3061 | 579,9184 | 4.626.432 |

| Stasiun | Jam tersedia | Jam alat | Utilisasi |
|---|---|---|---|
| persiapan dapur sentral | 790,4 | 249,0956 | 0,315151 |
| masak dapur outlet | 1.580,8 | 824,2000 | 0,521382 |
| rakit dan kemas | 832 | 0,0000 | 0 |

### 3.4 Bahan dapur (K-124 sampai K-127, K-242)
| Bahan | Pemakaian | Target = pakai bulan berikut × hari ÷ kalender | Beli = pakai + target − stok awal | Harga | Beli Rp | Harga rata-rata = (saldo awal + beli) ÷ (stok awal + beli) | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| protein | 2.811,9789 | 2.489,4711 × 2 ÷ 31 = 160,6110 | 2.811,9789 + 160,6110 − 90,0000 = **2.882,5900** | 84.895,2182 | 244.718.106 | (7.560.000 + 244.718.106) ÷ (90,0000 + 2.882,5900) = 84.868,1140 | 238.647.350 | **13.630.756** |
| sayur dan buah | 1.868,7203 | 1.654,0781 × 1 ÷ 31 = 53,3574 | 1.868,7203 + 53,3574 − 30,0000 = **1.892,0776** | 17.971,6511 | 34.003.759 | (525.000 + 34.003.759) ÷ (30,0000 + 1.892,0776) = 17.964,2895 | 33.570.232 | **958.527** |
| bahan kering dan bumbu | 1.288,0052 | 1.139,5122 × 4 ÷ 31 = 147,0338 | 1.288,0052 + 147,0338 − 60,0000 = **1.375,0390** | 31.540,2679 | 43.369.098 | (1.860.000 + 43.369.098) ÷ (60,0000 + 1.375,0390) = 31.517,6789 | 40.594.933 | **4.634.165** |
| susu dan minuman dasar | 2.264,7184 | 2.002,3653 × 3 ÷ 31 = 193,7773 | 2.264,7184 + 193,7773 − 110,0000 = **2.348,4957** | 22.000,0000 | 51.666.904 | (2.420.000 + 51.666.904) ÷ (110,0000 + 2.348,4957) = 22.000,0000 | 49.823.804 | **4.263.100** |
| kemasan | 19.350,7798 | 17.120,2814 × 10 ÷ 31 = 5.522,6714 | 19.350,7798 + 5.522,6714 − 9.000,0000 = **15.873,4512** | 1.500,0000 | 23.810.177 | (13.500.000 + 23.810.177) ÷ (9.000,0000 + 15.873,4512) = 1.500,0000 | 29.026.170 | **8.284.007** |

### 3.5 Gudang (K-10, K-24 sampai K-28)
| Bahan | Kiriman | Waste; dibuang (kg) | Target = kiriman bulan berikut × hari ÷ kalender | Layak | Dibeli | Beli Rp | Klaim ditolak |
|---|---|---|---|---|---|---|---|
| daging dan ayam beku | 2.882,5900 | 3,8000; 0,0000 | 2.549,5596 × 9 ÷ 31 = 740,1947 | 2.882,5900 + 3,8000 + 740,1947 − 380,0000 = 3.246,5847 | ÷ (1 − 0,5%) = **3.262,8992** | × 85.000 = 277.346.433 | 1.386.732 |
| sayur dan buah segar | 1.892,0776 | 6,0000; 2,4000 | 1.674,0691 × 4 ÷ 31 = 216,0089 | 1.892,0776 + 8,4000 + 216,0089 − 120,0000 = 1.996,4865 | ÷ (1 − 2%) = **2.037,2312** | × 18.000 = 36.670.161 | 733.403 |
| bahan kering dan bumbu | 1.375,0390 | 4,5000; 0,0000 | 1.194,7873 × 15 ÷ 31 = 578,1229 | 1.375,0390 + 4,5000 + 578,1229 − 900,0000 = 1.057,6619 | ÷ (1 − 0%) = **1.057,6619** | × 32.000 = 33.845.180 | 0 |

| Bahan | Biaya rata-rata per kg | Beban pokok terkirim = penjualan internal | Beban waste | Beban dibuang | Saldo akhir Rp |
|---|---|---|---|---|---|
| daging dan ayam beku | (31.920.000 + 277.346.433 − 1.386.732) ÷ (380,0000 + 3.246,5847) = **84.895,2182** | 244.718.106 | 322.602 | 0 | **62.838.994** |
| sayur dan buah segar | (2.100.000 + 36.670.161 − 733.403) ÷ (120,0000 + 1.996,4865) = **17.971,6511** | 34.003.759 | 107.830 | 43.132 | **3.882.037** |
| bahan kering dan bumbu | (27.900.000 + 33.845.180 − 0) ÷ (900,0000 + 1.057,6619) = **31.540,2679** | 43.369.098 | 141.931 | 0 | **18.234.151** |

Penjualan internal = 244.718.106 + 34.003.759 + 43.369.098 = **322.090.962** (dieliminasi sekali).

| Aktivitas | Unit ditangani | Rasio jam alat | Rasio unit | Rasio jam orang | Utilisasi = terbesar |
|---|---|---|---|---|---|
| terima dan periksa | 6.357,7922 | 0,061133 | 0,203775 | 0,061133 | **0,203775** |
| simpan dan opname | 6.253,7494 | 0,030066 | 0,075165 | 0,060132 | **0,075165** |
| keluarkan ke dapur | 6.149,7066 | 0,059132 | 0,147829 | 0,044349 | **0,147829** |

Utilisasi ruang = 5,9912 ÷ 60 = 0,099853.

### 3.6 Perlengkapan meja (K-224, K-226)
Pakai 5.600; target 1.592,7419; beli 5.600 + 1.592,7419 − 2.200,0000 = 4.992,7419 × 1.200 = **5.991.290**; pakai Rp 6.720.000; saldo akhir **1.911.290**.

### 3.7 Biaya SDM (K-51 sampai K-58)
| Kelompok | Dasar upah | Gaji = orang × dasar × (1 + lembur) | THR | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Jumlah | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.515.000 | 58 × 4.515.000 × 1,08 = 282.819.600 | 21.822.500 | 21.822.500 | 10.474.800 + 9.689.190 + 628.488 + 785.610 + 5.237.400 = 26.815.488 | **353.280.088** | 45.616.065 | 8.650.157 | 208.872.500 |
| TIDAK_LANGSUNG | 4.830.000 | 6 × 4.830.000 × 1 = 28.980.000 | 2.415.000 | 2.415.000 | 1.159.200 + 1.072.260 + 69.552 + 86.940 + 579.600 = 2.967.552 | **36.777.552** | 4.674.194 | 957.275 | 23.115.000 |
| STAF_PABRIK | 8.400.000 | 4 × 8.400.000 × 1 = 33.600.000 | 2.800.000 | 2.800.000 | 1.344.000 + 1.243.200 + 80.640 + 100.800 + 672.000 = 3.440.640 | **42.640.640** | 5.419.355 | 1.109.884 | 26.800.000 |
| JUAL | 7.350.000 | 3 × 7.350.000 × 1 = 22.050.000 | 1.837.500 | 1.837.500 | 882.000 + 815.850 + 52.920 + 66.150 + 441.000 = 2.257.920 | **27.982.920** | 3.556.452 | 728.361 | 17.587.500 |
| UMUM | 10.500.000 | 5 × 10.500.000 × 1 = 52.500.000 | 4.375.000 | 4.375.000 | 2.100.000 + 1.942.500 + 126.000 + 157.500 + 1.000.000 = 5.326.000 | **66.576.000** | 8.467.742 | 1.718.065 | 41.875.000 |

### 3.8 Aset tetap, sewa, biaya dibayar di muka (K-60 sampai K-65)
| Aset | Tujuan | Penyusutan = (harga − sisa) ÷ umur | Harga akhir | Akumulasi akhir | Laba (rugi) lepas |
|---|---|---|---|---|---|
| peralatan dapur sentral | PABRIK | (720.000.000 − 60.000.000) ÷ 96 = 6.875.000 | 720.000.000 | 366.875.000 | 0 |
| renovasi dan interior outlet | PABRIK | (900.000.000 − 0) ÷ 60 = 15.000.000 | 900.000.000 | 465.000.000 | 0 |
| ruang dingin dan rak gudang | PABRIK | (360.000.000 − 30.000.000) ÷ 96 = 3.437.500 | 360.000.000 | 149.687.500 | 0 |
| oven kombinasi baru | PABRIK | 0 | 0 | 0 | 0 |
| kendaraan belanja dan antar | JUAL | (240.000.000 − 30.000.000) ÷ 96 = 2.187.500 | 240.000.000 | 80.937.500 | 0 |
| peralatan kantor dan kasir | UMUM | (96.000.000 − 0) ÷ 48 = 2.000.000 | 96.000.000 | 50.000.000 | 0 |

Sewa ruko outlet kedua: belum mulai, nol.
Penyusutan bertujuan PABRIK = **25.312.500**. Biaya dibayar di muka = 3.000.000 + 18.000.000 − 1.750.000 = 19.250.000.

### 3.9 Pool, faktor serap, dan alokasi
**Gudang** (porsi biaya bersama 10%; faktor serap = min(1; 0,203775 ÷ 0,25) = **0,815102**)

| Pool | Nilai | Variabel | Tetap terserap | Menganggur | daging dan ayam beku | sayur dan buah segar | bahan kering dan bumbu |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 3.677.755 | 0 | 2.997.744 | 680.011 | 1.480.316 | 943.881 | 573.547 |
| staf gudang | 4.264.064 | 0 | 3.475.645 | 788.419 | 1.716.309 | 1.094.354 | 664.982 |
| penyusutan gudang | 2.531.250 | 0 | 2.063.226 | 468.024 | 1.013.754 | 648.175 | 401.296 |
| listrik | 6.024.000 | 1.807.200 | 3.437.120 | 779.680 | 2.576.767 | 1.647.536 | 1.020.017 |
| air dan utilitas | 502.000 | 0 | 409.181 | 92.819 | 201.049 | 128.547 | 79.585 |
| pemeliharaan alat | 1.506.000 | 0 | 1.227.543 | 278.457 | 603.146 | 385.640 | 238.756 |
| pemeliharaan bangunan | 702.800 | 0 | 572.853 | 129.947 | 245.509 | 122.754 | 204.590 |
| keamanan dan kebersihan | 1.004.000 | 0 | 818.362 | 185.638 | 350.727 | 175.363 | 292.272 |
| mutu dan opname | 803.200 | 0 | 654.690 | 148.510 | 306.877 | 201.428 | 146.385 |
| asuransi persediaan | 602.400 | 0 | 491.017 | 111.383 | 210.436 | 105.218 | 175.363 |
| **Jumlah** | 21.617.469 | 1.807.200 | 16.147.382 | **3.662.888** | **8.704.889** | **5.452.897** | **3.796.795** |

Jam orang: daging dan ayam beku 27,8449; sayur dan buah segar 17,7545; bahan kering dan bumbu 10,7885. Upah langsung = 353.280.088 × 0,1 × porsi jam orang: daging dan ayam beku **17.445.326**; sayur dan buah segar **11.123.507**; bahan kering dan bumbu **6.759.176**.

**Dapur** (porsi biaya bersama 60%; faktor serap = min(1; 0,521382 ÷ 0,6) = **0,868969**)

| Pool | Nilai | Variabel | Tetap terserap | Menganggur | menu makanan utama | menu minuman | camilan dan dessert |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 22.066.531 | 0 | 19.175.138 | 2.891.393 | 12.127.357 | 4.213.267 | 2.834.514 |
| staf dapur | 25.584.384 | 0 | 22.232.044 | 3.352.340 | 14.060.703 | 4.884.948 | 3.286.393 |
| penyusutan dapur | 15.187.500 | 0 | 13.197.471 | 1.990.029 | 8.700.671 | 2.119.867 | 2.376.933 |
| listrik dapur | 7.028.000 | 3.514.000 | 3.053.558 | 460.442 | 4.329.781 | 1.054.926 | 1.182.851 |
| air dan utilitas | 4.016.000 | 1.606.400 | 2.093.868 | 315.732 | 2.439.469 | 594.362 | 666.438 |
| pemeliharaan alat dapur | 3.514.000 | 1.054.200 | 2.137.491 | 322.309 | 2.104.180 | 512.671 | 574.840 |
| pemeliharaan bangunan | 2.008.000 | 0 | 1.744.890 | 263.110 | 872.445 | 290.815 | 581.630 |
| rumah tangga dapur | 1.506.000 | 0 | 1.308.668 | 197.332 | 827.670 | 287.548 | 193.450 |
| mutu dan higiene | 2.510.000 | 0 | 2.181.113 | 328.887 | 926.575 | 914.900 | 339.638 |
| asuransi dapur | 1.004.000 | 0 | 872.445 | 131.555 | 575.175 | 140.138 | 157.132 |
| **Jumlah** | 84.424.415 | 6.174.600 | 67.996.687 | **10.253.128** | **46.964.026** | **15.013.442** | **12.193.820** |

Jam orang: menu makanan utama 2.481,1579; menu minuman 862,0000; camilan dan dessert 579,9184. Upah langsung = 353.280.088 × 0,6 × porsi jam orang: menu makanan utama **134.059.644**; menu minuman **46.574.792**; camilan dan dessert **31.333.617**.

**Ruang makan** (porsi biaya bersama 30%; faktor serap = min(1; 0,322581 ÷ 0,35) = **0,921659**)

| Pool | Nilai | Variabel | Tetap terserap | Menganggur | area duduk utama | teras dan area luar |
|---|---|---|---|---|---|---|
| SDM tidak langsung | 11.033.266 | 0 | 10.168.908 | 864.357 | 8.505.593 | 1.663.316 |
| staf ruang makan | 12.792.192 | 0 | 11.790.039 | 1.002.153 | 9.861.557 | 1.928.482 |
| penyusutan ruang makan | 7.593.750 | 0 | 6.998.848 | 594.902 | 6.103.646 | 895.201 |
| listrik ruang makan | 9.036.000 | 3.614.400 | 4.996.866 | 424.734 | 7.509.825 | 1.101.441 |
| air dan utilitas | 2.510.000 | 753.000 | 1.619.355 | 137.645 | 1.906.357 | 465.998 |
| pemeliharaan peralatan | 1.506.000 | 0 | 1.388.018 | 117.982 | 1.210.481 | 177.537 |
| pemeliharaan bangunan | 3.012.000 | 0 | 2.776.037 | 235.963 | 1.905.123 | 870.914 |
| kebersihan dan keamanan | 4.016.000 | 0 | 3.701.382 | 314.618 | 2.540.164 | 1.161.218 |
| keselamatan dan mutu | 1.004.000 | 0 | 925.346 | 78.654 | 743.581 | 181.764 |
| asuransi ruang makan | 1.204.800 | 0 | 1.110.415 | 94.385 | 968.385 | 142.030 |
| **Jumlah** | 53.708.008 | 4.367.400 | 45.475.214 | **3.865.393** | **41.254.713** | **8.587.902** |

Jam orang: area duduk utama 900,0000; teras dan area luar 176,0000. Upah langsung = 353.280.088 × 0,3 × porsi jam orang: area duduk utama **88.648.349**; teras dan area luar **17.335.677**.

### 3.10 Beban pokok (K-37, K-137, K-237, K-243)
| Menu | Bahan | Upah | Energi | Overhead | Biaya produksi | Per porsi |
|---|---|---|---|---|---|---|
| menu makanan utama | 297.279.119 | 134.059.644 | 23.402.336 | 46.964.026 | 501.705.125 | **28.734,5432** |
| menu minuman | 66.724.896 | 46.574.792 | 1.298.172 | 15.013.442 | 129.611.301 | **7.518,0569** |
| camilan dan dessert | 27.658.474 | 31.333.617 | 4.626.432 | 12.193.820 | 75.812.342 | **11.845,6785** |

| Zona | Perlengkapan | Upah | Energi | Overhead | Beban pokok |
|---|---|---|---|---|---|
| area duduk utama | 5.400.000 | 88.648.349 | 2.033.100 | 41.254.713 | **137.336.162** |
| teras dan area luar | 1.320.000 | 17.335.677 | 165.660 | 8.587.902 | **27.409.239** |

- Gudang = terkirim 322.090.962 + waste 572.363 + dibuang 43.132 + layan 53.282.590 + menganggur 3.662.888 = **379.651.935**
- Dapur = menu 707.128.769 + menganggur 10.253.128 = **717.381.897**
- Ruang makan = zona 164.745.401 + menganggur 3.865.393 = **168.610.794**
- Beban pokok laporan = 379.651.935 + 717.381.897 + 168.610.794 − 322.090.962 = **943.553.664**

### 3.11 Beban penjualan, beban umum, laba rugi (K-42 sampai K-45, K-100)
- Beban penjualan = promosi 30.120.000 + listing 0 + SDM JUAL 27.982.920 + penyusutan 2.187.500 + kerugian piutang -105.499 + komisi platform 58.968.000 = **119.152.921**
- Beban umum = tunai 63.900.000 × indeks = 64.155.600 + SDM UMUM 66.576.000 + penyusutan 2.000.000 + imbalan kerja 4.000.000 + amortisasi 1.750.000 = **138.481.600**
- Pendapatan bersih = dine-in 859.540.000,00 + take-away 186.000.000,00 + delivery online 294.840.000,00 = **1.340.380.000,00**; laba kotor = **396.826.336**
- Lain-lain = pelepasan 0 + lain 0 = 0; laba usaha = 396.826.336 − 119.152.921 − 138.481.600 + (0) = **139.191.815**; penyusutan total 29.500.000; EBITDA **168.691.815**
- Beban keuangan = 600.000.000 × 11% ÷ 12 = 5.500.000 − 300.000 = **5.200.000**; laba sebelum pajak **133.991.815**
- PPh berjalan = (133.991.815 + koreksi 2.500.000) × 22% = 30.028.199; bulan ini **30.028.199**; pajak tangguhan 0; **laba bersih 103.963.616**

### 3.12 PPN dan utang PPh (K-80 sampai K-84)
- PPN keluaran = 1.340.380.000,00 × 11% = **147.441.800**
- Pembelian bersih = gudang 347.861.774 + dapur 397.568.044 + ruang makan 5.991.290 − internal 322.090.962 = **429.330.145**
- Biaya tunai engine = 11.144.400 + 50.912.940 + 24.487.560 = 86.544.900; dasar non-bahan = 64.155.600 + 86.544.900 + 30.120.000 + 0 + 58.968.000 = **239.788.500**
- PPN masukan = (429.330.145 + 239.788.500 + belanja modal 0) × 11% × 0,9 = **66.242.746**
- Saldo PPN = 21.000.000 + 147.441.800 − 66.242.746 − setoran 21.000.000 = **81.199.054**
- Utang PPh = 9.000.000 + 30.028.199 − 12.000.000 − 0 = **27.028.199**

### 3.13 Modal kerja (K-90 sampai K-96)
- Piutang: dine-in 859.540.000 × 1,11 × 2 ÷ 31 = 61.554.155; take-away 186.000.000 × 1,11 × 1 ÷ 31 = 6.660.000; delivery online 294.840.000 × 1,11 × 7 ÷ 31 = 73.900.219; jumlah **142.114.374**; cadangan 369.501
- Persediaan = gudang 84.955.181 + dapur 31.770.555 + perlengkapan 1.911.290 = **118.637.027**
- Aset modal kerja = 142.114.374 − 369.501 + 118.637.027 + 19.250.000 = **279.631.900**
- Utang usaha = 429.330.145 × 1,099 × 14 ÷ 31 = **213.086.246**; utang lain-lain = 239.788.500 × 1,099 × 30 ÷ 31 = **255.026.673**; akrual = (64.155.600 + 86.544.900) × 5 ÷ 31 = **24.306.532**
- Imbalan kerja = 160.000.000 + 4.000.000 − 0 = 164.000.000
- Liabilitas modal kerja (usaha + lain + akrual + THR + gaji + BPJS + bonus + imbalan + PPh + PPN) = 213.086.246 + 255.026.673 + 24.306.532 + 318.250.000 + 67.733.806 + 13.163.742 + 33.250.000 + 164.000.000 + 27.028.199 + 81.199.054 = **1.197.044.253**

### 3.14 Arus kas dan neraca (K-71, K-102, K-103)
- Operasi = 103.963.616 + penyusutan 29.500.000 + pajak tangguhan 0 − laba lepas (0) − kenaikan aset modal kerja (69.681.900) + kenaikan liabilitas modal kerja (484.831.350) = **548.613.066**
- Investasi = 0 − 0 = **0**; pendanaan = 0 − 20.000.000 − pokok sewa 0 − dividen 0 = **-20.000.000**; revolver 0 (kas sebelum revolver 1.178.613.066, di atas 250.000.000)
- Kas akhir = 650.000.000 + (528.613.066) = **1.178.613.066**; hitungan kas metode langsung = 1.178.613.066
- Aset = kas 1.178.613.066 + modal kerja 279.631.900 + aset tetap (2.316.000.000 − 1.112.500.000) + hak guna 0 + pajak tangguhan 5.000.000 = **2.666.744.965**
- Liabilitas = 1.197.044.253 + pinjaman 580.000.000 + sewa 0 = **1.777.044.253**; ekuitas = 700.000.000 + 189.700.713 = **889.700.713**; jumlah **2.666.744.965**

## 4. Hitungan Februari 2027 (28 hari kalender, 24 hari kerja)

### 4.1 Cover (K-210, K-211, K-220, K-221)
| Zona | Permintaan | Kapasitas = kursi × hari × putaran | Terlayani = min | Biaya layanan | Energi langsung (K-228) |
|---|---|---|---|---|---|
| area duduk utama | 3.150 × 2,5 = 7.875 | 100 × 28 × 8 = 22.400 | **7.875** | × 5.000 = **39.375.000** | 7.875 × 0,15 × 1.500 × indeks = 1.789.636 |
| teras dan area luar | 1.000 × 2 = 2.000 | 30 × 28 × 8 = 6.720 | **2.000** | × 3.000 = **6.000.000** | 2.000 × 0,05 × 1.500 × indeks = 151.504 |

Okupansi total = 9.875 ÷ 29.120 = **0,339114**.

### 4.2 Porsi dan pendapatan menu (K-110 sampai K-118)
| Menu | Saluran | Porsi | Kotor = porsi × harga | Diskon | Void | Neto |
|---|---|---|---|---|---|---|
| menu makanan utama | dine-in | 8.887,5 | × 45.000 = 399.937.500 | 0 | 1.999.688 | **397.937.813** |
| menu makanan utama | take-away | 2.520 | × 45.000 = 113.400.000 | 0 | 0 | **113.400.000** |
| menu makanan utama | delivery online | 4.050 | × 50.000 = 202.500.000 | 20.250.000 | 0 | **182.250.000** |
| menu minuman | dine-in | 10.862,5 | × 20.000 = 217.250.000 | 0 | 1.086.250 | **216.163.750** |
| menu minuman | take-away | 1.680 | × 20.000 = 33.600.000 | 0 | 0 | **33.600.000** |
| menu minuman | delivery online | 2.700 | × 23.000 = 62.100.000 | 6.210.000 | 0 | **55.890.000** |
| camilan dan dessert | dine-in | 3.950 | × 25.000 = 98.750.000 | 0 | 493.750 | **98.256.250** |
| camilan dan dessert | take-away | 630 | × 25.000 = 15.750.000 | 0 | 0 | **15.750.000** |
| camilan dan dessert | delivery online | 1.080 | × 28.000 = 30.240.000 | 3.024.000 | 0 | **27.216.000** |

Volume jual = produksi: menu makanan utama **15.457,5**; menu minuman **15.242,5**; camilan dan dessert **5.660**. Komisi platform = 265.356.000 × 20% = **53.071.200**.

### 4.3 Jam dan utilisasi dapur (K-120 sampai K-122)
| Menu | Masuk persiapan = produksi ÷ (1 − susut) | Jam alat | Jam kru | Energi proses (K-128) |
|---|---|---|---|---|
| menu makanan utama | 16.271,0526 | 626,4355 | 2.196,5921 | 20.842.615 |
| menu minuman | 15.242,5000 | 152,4250 | 762,1250 | 1.154.647 |
| camilan dan dessert | 5.775,5102 | 170,9551 | 512,8653 | 4.116.050 |

| Stasiun | Jam tersedia | Jam alat | Utilisasi |
|---|---|---|---|
| persiapan dapur sentral | 729,6 | 220,4656 | 0,302173 |
| masak dapur outlet | 1.459,2 | 729,3500 | 0,499829 |
| rakit dan kemas | 768 | 0,0000 | 0 |

### 4.4 Bahan dapur (K-124 sampai K-127, K-242)
| Bahan | Pemakaian | Target = pakai bulan berikut × hari ÷ kalender | Beli = pakai + target − stok awal | Harga | Beli Rp | Harga rata-rata = (saldo awal + beli) ÷ (stok awal + beli) | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| protein | 2.489,4711 | 3.089,7947 × 2 ÷ 28 = 220,6996 | 2.489,4711 + 220,6996 − 160,6110 = **2.549,5596** | 84.978,1108 | 216.656.762 | (13.630.756 + 216.656.762) ÷ (160,6110 + 2.549,5596) = 84.971,5921 | 211.534.319 | **18.753.198** |
| sayur dan buah | 1.654,0781 | 2.053,7531 × 1 ÷ 28 = 73,3483 | 1.654,0781 + 73,3483 − 53,3574 = **1.674,0691** | 19.778,8917 | 33.111.231 | (958.527 + 33.111.231) ÷ (53,3574 + 1.674,0691) = 19.722,8416 | 32.623.121 | **1.446.637** |
| bahan kering dan bumbu | 1.139,5122 | 1.416,1625 × 4 ÷ 28 = 202,3089 | 1.139,5122 + 202,3089 − 147,0338 = **1.194,7873** | 31.863,4109 | 38.069.998 | (4.634.165 + 38.069.998) ÷ (147,0338 + 1.194,7873) = 31.825,5263 | 36.265.575 | **6.438.588** |
| susu dan minuman dasar | 2.002,3653 | 2.491,3102 × 3 ÷ 28 = 266,9261 | 2.002,3653 + 266,9261 − 193,7773 = **2.075,5141** | 22.000,0000 | 45.661.310 | (4.263.100 + 45.661.310) ÷ (193,7773 + 2.075,5141) = 22.000,0000 | 44.052.037 | **5.872.374** |
| kemasan | 17.120,2814 | 21.275,2052 × 10 ÷ 28 = 7.598,2876 | 17.120,2814 + 7.598,2876 − 5.522,6714 = **19.195,8975** | 1.500,0000 | 28.793.846 | (8.284.007 + 28.793.846) ÷ (5.522,6714 + 19.195,8975) = 1.500,0000 | 25.680.422 | **11.397.431** |

### 4.5 Gudang (K-10, K-24 sampai K-28)
| Bahan | Kiriman | Waste; dibuang (kg) | Target = kiriman bulan berikut × hari ÷ kalender | Layak | Dibeli | Beli Rp | Klaim ditolak |
|---|---|---|---|---|---|---|---|
| daging dan ayam beku | 2.549,5596 | 7,4019; 0,0000 | 3.068,4367 × 9 ÷ 28 = 986,2832 | 2.549,5596 + 7,4019 + 986,2832 − 740,1947 = 2.803,0501 | ÷ (1 − 0,5%) = **2.817,1358** | × 85.000 = 239.456.540 | 1.197.283 |
| sayur dan buah segar | 1.674,0691 | 10,8004; 4,3202 | 2.046,6549 × 4 ÷ 28 = 292,3793 | 1.674,0691 + 15,1206 + 292,3793 − 216,0089 = 1.765,5601 | ÷ (1 − 2%) = **1.801,5919** | × 20.000 = 36.031.838 | 720.637 |
| bahan kering dan bumbu | 1.194,7873 | 2,8906; 0,0000 | 1.396,5842 × 15 ÷ 28 = 748,1701 | 1.194,7873 + 2,8906 + 748,1701 − 578,1229 = 1.367,7251 | ÷ (1 − 0%) = **1.367,7251** | × 32.000 = 43.767.205 | 0 |

| Bahan | Biaya rata-rata per kg | Beban pokok terkirim = penjualan internal | Beban waste | Beban dibuang | Saldo akhir Rp |
|---|---|---|---|---|---|
| daging dan ayam beku | (62.838.994 + 239.456.540 − 1.197.283) ÷ (740,1947 + 2.803,0501) = **84.978,1108** | 216.656.762 | 629.004 | 0 | **83.812.485** |
| sayur dan buah segar | (3.882.037 + 36.031.838 − 720.637) ÷ (216,0089 + 1.765,5601) = **19.778,8917** | 33.111.231 | 213.621 | 85.448 | **5.782.938** |
| bahan kering dan bumbu | (18.234.151 + 43.767.205 − 0) ÷ (578,1229 + 1.367,7251) = **31.863,4109** | 38.069.998 | 92.105 | 0 | **23.839.252** |

Penjualan internal = 216.656.762 + 33.111.231 + 38.069.998 = **287.837.991** (dieliminasi sekali).

| Aktivitas | Unit ditangani | Rasio jam alat | Rasio unit | Rasio jam orang | Utilisasi = terbesar |
|---|---|---|---|---|---|
| terima dan periksa | 5.986,4528 | 0,062359 | 0,207863 | 0,062359 | **0,207863** |
| simpan dan opname | 5.702,4344 | 0,0297 | 0,07425 | 0,0594 | **0,07425** |
| keluarkan ke dapur | 5.418,4160 | 0,056442 | 0,141105 | 0,042331 | **0,141105** |

Utilisasi ruang = 7,9439 ÷ 60 = 0,132399.

### 4.6 Perlengkapan meja (K-224, K-226)
Pakai 4.937,5; target 2.205,3571; beli 4.937,5 + 2.205,3571 − 1.592,7419 = 5.550,1152 × 1.200 = **6.660.138**; pakai Rp 5.925.000; saldo akhir **2.646.429**.

### 4.7 Biaya SDM (K-51 sampai K-58)
| Kelompok | Dasar upah | Gaji = orang × dasar × (1 + lembur) | THR | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Jumlah | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.515.000 | 58 × 4.515.000 × 1,08 = 282.819.600 | 21.822.500 | 21.822.500 | 10.474.800 + 9.689.190 + 628.488 + 785.610 + 5.237.400 = 26.815.488 | **353.280.088** | 50.503.500 | 9.576.960 | 230.695.000 |
| TIDAK_LANGSUNG | 4.830.000 | 6 × 4.830.000 × 1 = 28.980.000 | 2.415.000 | 2.415.000 | 1.159.200 + 1.072.260 + 69.552 + 86.940 + 579.600 = 2.967.552 | **36.777.552** | 5.175.000 | 1.059.840 | 25.530.000 |
| STAF_PABRIK | 8.400.000 | 4 × 8.400.000 × 1 = 33.600.000 | 2.800.000 | 2.800.000 | 1.344.000 + 1.243.200 + 80.640 + 100.800 + 672.000 = 3.440.640 | **42.640.640** | 6.000.000 | 1.228.800 | 29.600.000 |
| JUAL | 7.350.000 | 3 × 7.350.000 × 1 = 22.050.000 | 1.837.500 | 1.837.500 | 882.000 + 815.850 + 52.920 + 66.150 + 441.000 = 2.257.920 | **27.982.920** | 3.937.500 | 806.400 | 19.425.000 |
| UMUM | 10.500.000 | 5 × 10.500.000 × 1 = 52.500.000 | 4.375.000 | 4.375.000 | 2.100.000 + 1.942.500 + 126.000 + 157.500 + 1.000.000 = 5.326.000 | **66.576.000** | 9.375.000 | 1.902.143 | 46.250.000 |

### 4.8 Aset tetap, sewa, biaya dibayar di muka (K-60 sampai K-65)
| Aset | Tujuan | Penyusutan = (harga − sisa) ÷ umur | Harga akhir | Akumulasi akhir | Laba (rugi) lepas |
|---|---|---|---|---|---|
| peralatan dapur sentral | PABRIK | (720.000.000 − 60.000.000) ÷ 96 = 6.875.000 | 720.000.000 | 373.750.000 | 0 |
| renovasi dan interior outlet | PABRIK | (900.000.000 − 0) ÷ 60 = 15.000.000 | 900.000.000 | 480.000.000 | 0 |
| ruang dingin dan rak gudang | PABRIK | (360.000.000 − 30.000.000) ÷ 96 = 3.437.500 | 360.000.000 | 153.125.000 | 0 |
| oven kombinasi baru | PABRIK | (180.000.000 − 20.000.000) ÷ 96 = 1.666.667 | 180.000.000 | 1.666.667 | 0 |
| kendaraan belanja dan antar | JUAL | (240.000.000 − 30.000.000) ÷ 96 = 2.187.500 | 240.000.000 | 83.125.000 | 0 |
| peralatan kantor dan kasir | UMUM | (96.000.000 − 0) ÷ 48 = 2.000.000 | 96.000.000 | 52.000.000 | 0 |

Sewa ruko outlet kedua: belum mulai, nol.
Penyusutan bertujuan PABRIK = **26.979.167**. Biaya dibayar di muka = 19.250.000 + 0 − 1.750.000 = 17.500.000.

### 4.9 Pool, faktor serap, dan alokasi
**Gudang** (porsi biaya bersama 10%; faktor serap = min(1; 0,207863 ÷ 0,25) = **0,831452**)

| Pool | Nilai | Variabel | Tetap terserap | Menganggur | daging dan ayam beku | sayur dan buah segar | bahan kering dan bumbu |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 3.677.755 | 0 | 3.057.876 | 619.879 | 1.438.928 | 930.544 | 688.404 |
| staf gudang | 4.264.064 | 0 | 3.545.364 | 718.700 | 1.668.322 | 1.078.892 | 798.149 |
| penyusutan gudang | 2.697.917 | 0 | 2.243.188 | 454.729 | 1.055.558 | 683.617 | 504.012 |
| listrik | 6.060.144 | 1.818.043 | 3.527.102 | 714.999 | 2.515.221 | 1.628.946 | 1.200.978 |
| air dan utilitas | 505.012 | 0 | 419.893 | 85.119 | 197.586 | 127.963 | 94.344 |
| pemeliharaan alat | 1.515.036 | 0 | 1.259.679 | 255.357 | 592.757 | 383.890 | 283.032 |
| pemeliharaan bangunan | 707.017 | 0 | 587.850 | 119.166 | 251.936 | 125.968 | 209.947 |
| keamanan dan kebersihan | 1.010.024 | 0 | 839.786 | 170.238 | 359.908 | 179.954 | 299.924 |
| mutu dan opname | 808.019 | 0 | 671.829 | 136.190 | 316.120 | 207.568 | 148.142 |
| asuransi persediaan | 606.014 | 0 | 503.872 | 102.143 | 215.945 | 107.973 | 179.954 |
| **Jumlah** | 21.851.002 | 1.818.043 | 16.656.439 | **3.376.520** | **8.612.281** | **5.455.315** | **4.406.886** |

Jam orang: daging dan ayam beku 24,2839; sayur dan buah segar 15,7042; bahan kering dan bumbu 11,6178. Upah langsung = 353.280.088 × 0,1 × porsi jam orang: daging dan ayam beku **16.624.107**; sayur dan buah segar **10.750.691**; bahan kering dan bumbu **7.953.211**.

**Dapur** (porsi biaya bersama 60%; faktor serap = min(1; 0,499829 ÷ 0,6) = **0,833048**)

| Pool | Nilai | Variabel | Tetap terserap | Menganggur | menu makanan utama | menu minuman | camilan dan dessert |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 22.066.531 | 0 | 18.382.475 | 3.684.056 | 11.631.237 | 4.035.550 | 2.715.688 |
| staf dapur | 25.584.384 | 0 | 21.313.015 | 4.271.369 | 13.485.493 | 4.678.898 | 3.148.623 |
| penyusutan dapur | 16.187.500 | 0 | 13.484.961 | 2.702.539 | 8.893.788 | 2.164.047 | 2.427.127 |
| listrik dapur | 7.070.168 | 3.535.084 | 2.944.894 | 590.190 | 4.273.765 | 1.039.897 | 1.166.316 |
| air dan utilitas | 4.040.096 | 1.616.038 | 2.019.356 | 404.702 | 2.397.665 | 583.403 | 654.326 |
| pemeliharaan alat dapur | 3.535.084 | 1.060.525 | 2.061.426 | 413.133 | 2.059.032 | 501.006 | 561.913 |
| pemeliharaan bangunan | 2.020.048 | 0 | 1.682.797 | 337.251 | 841.398 | 280.466 | 560.932 |
| rumah tangga dapur | 1.515.036 | 0 | 1.262.097 | 252.939 | 798.573 | 277.071 | 186.453 |
| mutu dan higiene | 2.525.060 | 0 | 2.103.496 | 421.564 | 894.246 | 881.808 | 327.442 |
| asuransi dapur | 1.010.024 | 0 | 841.398 | 168.626 | 554.931 | 135.026 | 151.441 |
| **Jumlah** | 85.553.931 | 6.211.648 | 66.095.914 | **13.246.370** | **45.830.128** | **14.577.172** | **11.900.261** |

Jam orang: menu makanan utama 2.196,5921; menu minuman 762,1250; camilan dan dessert 512,8653. Upah langsung = 353.280.088 × 0,6 × porsi jam orang: menu makanan utama **134.119.631**; menu minuman **46.533.866**; camilan dan dessert **31.314.556**.

**Ruang makan** (porsi biaya bersama 30%; faktor serap = min(1; 0,339114 ÷ 0,35) = **0,968897**)

| Pool | Nilai | Variabel | Tetap terserap | Menganggur | area duduk utama | teras dan area luar |
|---|---|---|---|---|---|---|
| SDM tidak langsung | 11.033.266 | 0 | 10.690.100 | 343.166 | 8.884.911 | 1.805.188 |
| staf ruang makan | 12.792.192 | 0 | 12.394.319 | 397.873 | 10.301.347 | 2.092.972 |
| penyusutan ruang makan | 8.093.750 | 0 | 7.842.012 | 251.738 | 6.805.051 | 1.036.960 |
| listrik ruang makan | 9.090.216 | 3.636.086 | 5.284.491 | 169.639 | 7.740.997 | 1.179.580 |
| air dan utilitas | 2.525.060 | 757.518 | 1.712.566 | 54.976 | 1.969.814 | 500.270 |
| pemeliharaan peralatan | 1.515.036 | 0 | 1.467.914 | 47.122 | 1.273.810 | 194.104 |
| pemeliharaan bangunan | 3.030.072 | 0 | 2.935.828 | 94.244 | 2.186.255 | 749.573 |
| kebersihan dan keamanan | 4.040.096 | 0 | 3.914.438 | 125.658 | 2.915.007 | 999.431 |
| keselamatan dan mutu | 1.010.024 | 0 | 978.609 | 31.415 | 780.410 | 198.199 |
| asuransi ruang makan | 1.212.029 | 0 | 1.174.331 | 37.698 | 1.019.048 | 155.283 |
| **Jumlah** | 54.341.740 | 4.393.604 | 48.394.608 | **1.553.528** | **43.876.650** | **8.911.563** |

Jam orang: area duduk utama 787,5000; teras dan area luar 160,0000. Upah langsung = 353.280.088 × 0,3 × porsi jam orang: area duduk utama **88.086.988**; teras dan area luar **17.897.039**.

### 4.10 Beban pokok (K-37, K-137, K-237, K-243)
| Menu | Bahan | Upah | Energi | Overhead | Biaya produksi | Per porsi |
|---|---|---|---|---|---|---|
| menu makanan utama | 265.972.481 | 134.119.631 | 20.842.615 | 45.830.128 | 466.764.855 | **30.196,6589** |
| menu minuman | 59.087.712 | 46.533.866 | 1.154.647 | 14.577.172 | 121.353.397 | **7.961,5153** |
| camilan dan dessert | 25.095.281 | 31.314.556 | 4.116.050 | 11.900.261 | 72.426.147 | **12.796,1391** |

| Zona | Perlengkapan | Upah | Energi | Overhead | Beban pokok |
|---|---|---|---|---|---|
| area duduk utama | 4.725.000 | 88.086.988 | 1.789.636 | 43.876.650 | **138.478.274** |
| teras dan area luar | 1.200.000 | 17.897.039 | 151.504 | 8.911.563 | **28.160.105** |

- Gudang = terkirim 287.837.991 + waste 934.729 + dibuang 85.448 + layan 53.802.491 + menganggur 3.376.520 = **346.037.179**
- Dapur = menu 660.544.400 + menganggur 13.246.370 = **673.790.769**
- Ruang makan = zona 166.638.379 + menganggur 1.553.528 = **168.191.907**
- Beban pokok laporan = 346.037.179 + 673.790.769 + 168.191.907 − 287.837.991 = **900.181.865**

### 4.11 Beban penjualan, beban umum, laba rugi (K-42 sampai K-45, K-100)
- Beban penjualan = promosi 30.300.720 + listing 6.000.000 + SDM JUAL 27.982.920 + penyusutan 2.187.500 + kerugian piutang -1.320 + komisi platform 53.071.200 = **119.541.020**
- Beban umum = tunai 63.900.000 × indeks = 64.540.534 + SDM UMUM 66.576.000 + penyusutan 2.000.000 + imbalan kerja 4.000.000 + amortisasi 1.750.000 = **138.866.534**
- Pendapatan bersih = dine-in 757.732.812,50 + take-away 162.750.000,00 + delivery online 265.356.000,00 = **1.185.838.812,50**; laba kotor = **285.656.948**
- Lain-lain = pelepasan 0 + lain 1.500.000 = 1.500.000; laba usaha = 285.656.948 − 119.541.020 − 138.866.534 + (1.500.000) = **28.749.394**; penyusutan total 31.166.667; EBITDA **59.916.060**
- Beban keuangan = 580.000.000 × 11% ÷ 12 = 5.316.667 − 300.000 = **5.016.667**; laba sebelum pajak **23.732.727**
- PPh berjalan = (157.724.542 + koreksi 5.000.000) × 22% = 35.799.399; bulan ini **5.771.200**; pajak tangguhan 500.000; **laba bersih 17.461.527**

### 4.12 PPN dan utang PPh (K-80 sampai K-84)
- PPN keluaran = 1.185.838.812,50 × 11% = **130.442.269**
- Pembelian bersih = gudang 319.255.582 + dapur 362.293.148 + ruang makan 6.660.138 − internal 287.837.991 = **400.370.877**
- Biaya tunai engine = 11.211.266 + 47.828.828 + 24.363.673 = 83.403.767; dasar non-bahan = 64.540.534 + 83.403.767 + 30.300.720 + 6.000.000 + 53.071.200 = **237.316.221**
- PPN masukan = (400.370.877 + 237.316.221 + belanja modal 180.000.000) × 11% × 0,9 = **80.951.023**
- Saldo PPN = 81.199.054 + 130.442.269 − 80.951.023 − setoran 81.199.054 = **49.491.247**
- Utang PPh = 27.028.199 + 5.771.200 − 12.000.000 − 0 = **20.799.399**

### 4.13 Modal kerja (K-90 sampai K-96)
- Piutang: dine-in 757.732.813 × 1,11 × 2 ÷ 28 = 60.077.387; take-away 162.750.000 × 1,11 × 1 ÷ 28 = 6.451.875; delivery online 265.356.000 × 1,11 × 7 ÷ 28 = 73.636.290; jumlah **140.165.552**; cadangan 368.181
- Persediaan = gudang 113.434.675 + dapur 43.908.229 + perlengkapan 2.646.429 = **159.989.333**
- Aset modal kerja = 140.165.552 − 368.181 + 159.989.333 + 17.500.000 = **317.286.704**
- Utang usaha = 400.370.877 × 1,099 × 14 ÷ 28 = **220.003.797**; utang lain-lain = 237.316.221 × 1,099 × 30 ÷ 28 = **279.439.850**; akrual = (64.540.534 + 83.403.767) × 5 ÷ 28 = **26.418.625**
- Imbalan kerja = 164.000.000 + 4.000.000 − 6.000.000 = 162.000.000
- Liabilitas modal kerja (usaha + lain + akrual + THR + gaji + BPJS + bonus + imbalan + PPh + PPN) = 220.003.797 + 279.439.850 + 26.418.625 + 351.500.000 + 74.991.000 + 14.574.143 + 66.500.000 + 162.000.000 + 20.799.399 + 49.491.247 = **1.265.718.061**

### 4.14 Arus kas dan neraca (K-71, K-102, K-103)
- Operasi = 17.461.527 + penyusutan 31.166.667 + pajak tangguhan 500.000 − laba lepas (0) − kenaikan aset modal kerja (37.654.805) + kenaikan liabilitas modal kerja (68.673.808) = **80.147.198**
- Investasi = 0 − 180.000.000 = **-180.000.000**; pendanaan = 150.000.000 − 20.000.000 − pokok sewa 0 − dividen 0 = **130.000.000**; revolver 0 (kas sebelum revolver 1.208.760.263, di atas 250.000.000)
- Kas akhir = 1.178.613.066 + (30.147.198) = **1.208.760.263**; hitungan kas metode langsung = 1.208.760.263
- Aset = kas 1.208.760.263 + modal kerja 317.286.704 + aset tetap (2.496.000.000 − 1.143.666.667) + hak guna 0 + pajak tangguhan 4.500.000 = **2.882.880.301**
- Liabilitas = 1.265.718.061 + pinjaman 710.000.000 + sewa 0 = **1.975.718.061**; ekuitas = 700.000.000 + 207.162.240 = **907.162.240**; jumlah **2.882.880.301**

## 5. Hitungan Maret 2027 (31 hari kalender, 26 hari kerja)

### 5.1 Cover (K-210, K-211, K-220, K-221)
| Zona | Permintaan | Kapasitas = kursi × hari × putaran | Terlayani = min | Biaya layanan | Energi langsung (K-228) |
|---|---|---|---|---|---|
| area duduk utama | 3.900 × 2,5 = 9.750 | 100 × 30 × 8 = 24.000 | **9.750** | × 5.000 = **48.750.000** | 9.750 × 0,15 × 1.500 × indeks = 2.226.819 |
| teras dan area luar | 1.300 × 2 = 2.600 | 40 × 30 × 8 = 9.600 | **2.600** | × 3.000 = **7.800.000** | 2.600 × 0,05 × 1.500 × indeks = 197.939 |

Okupansi total = 12.350 ÷ 33.600 = **0,36756**.

### 5.2 Porsi dan pendapatan menu (K-110 sampai K-118)
| Menu | Saluran | Porsi | Kotor = porsi × harga | Diskon | Void | Neto |
|---|---|---|---|---|---|---|
| menu makanan utama | dine-in | 11.115 | × 45.000 = 500.175.000 | 0 | 2.500.875 | **497.674.125** |
| menu makanan utama | take-away | 3.120 | × 45.000 = 140.400.000 | 0 | 0 | **140.400.000** |
| menu makanan utama | delivery online | 4.950 | × 50.000 = 247.500.000 | 24.750.000 | 0 | **222.750.000** |
| menu minuman | dine-in | 13.585 | × 20.000 = 271.700.000 | 0 | 1.358.500 | **270.341.500** |
| menu minuman | take-away | 2.080 | × 20.000 = 41.600.000 | 0 | 0 | **41.600.000** |
| menu minuman | delivery online | 3.300 | × 23.000 = 75.900.000 | 7.590.000 | 0 | **68.310.000** |
| camilan dan dessert | dine-in | 4.940 | × 25.000 = 123.500.000 | 0 | 617.500 | **122.882.500** |
| camilan dan dessert | take-away | 780 | × 25.000 = 19.500.000 | 0 | 0 | **19.500.000** |
| camilan dan dessert | delivery online | 1.320 | × 28.000 = 36.960.000 | 3.696.000 | 0 | **33.264.000** |

Volume jual = produksi: menu makanan utama **19.185**; menu minuman **18.965**; camilan dan dessert **7.040**. Komisi platform = 324.324.000 × 20% = **64.864.800**.

### 5.3 Jam dan utilisasi dapur (K-120 sampai K-122)
| Menu | Masuk persiapan = produksi ÷ (1 − susut) | Jam alat | Jam kru | Energi proses (K-128) |
|---|---|---|---|---|
| menu makanan utama | 20.194,7368 | 777,4974 | 2.726,2895 | 25.998.053 |
| menu minuman | 18.965,0000 | 189,6500 | 948,2500 | 1.443.816 |
| camilan dan dessert | 7.183,6735 | 212,6367 | 637,9102 | 5.145.208 |

| Stasiun | Jam tersedia | Jam alat | Utilisasi |
|---|---|---|---|
| persiapan dapur sentral | 790,4 | 273,7841 | 0,346387 |
| masak dapur outlet | 1.580,8 | 906,0000 | 0,573128 |
| rakit dan kemas | 832 | 0,0000 | 0 |

### 5.4 Bahan dapur (K-124 sampai K-127, K-242)
| Bahan | Pemakaian | Target = pakai bulan berikut × hari ÷ kalender | Beli = pakai + target − stok awal | Harga | Beli Rp | Harga rata-rata = (saldo awal + beli) ÷ (stok awal + beli) | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| protein | 3.089,7947 | 3.089,7947 × 2 ÷ 31 = 199,3416 | 3.089,7947 + 199,3416 − 220,6996 = **3.068,4367** | 87.249,0964 | 267.718.330 | (18.753.198 + 267.718.330) ÷ (220,6996 + 3.068,4367) = 87.096,2768 | 269.109.618 | **17.361.911** |
| sayur dan buah | 2.053,7531 | 2.053,7531 × 1 ÷ 31 = 66,2501 | 2.053,7531 + 66,2501 − 73,3483 = **2.046,6549** | 18.223,1081 | 37.296.414 | (1.446.637 + 37.296.414) ÷ (73,3483 + 2.046,6549) = 18.274,9962 | 37.532.331 | **1.210.720** |
| bahan kering dan bumbu | 1.416,1625 | 1.416,1625 × 4 ÷ 31 = 182,7306 | 1.416,1625 + 182,7306 − 202,3089 = **1.396,5842** | 31.950,7768 | 44.621.951 | (6.438.588 + 44.621.951) ÷ (202,3089 + 1.396,5842) = 31.934,9288 | 45.225.049 | **5.835.490** |
| susu dan minuman dasar | 2.491,3102 | 2.491,3102 × 3 ÷ 31 = 241,0945 | 2.491,3102 + 241,0945 − 266,9261 = **2.465,4786** | 23.000,0000 | 56.706.009 | (5.872.374 + 56.706.009) ÷ (266,9261 + 2.465,4786) = 22.902,3109 | 57.056.761 | **5.521.622** |
| kemasan | 21.275,2052 | 21.275,2052 × 10 ÷ 31 = 6.862,9694 | 21.275,2052 + 6.862,9694 − 7.598,2876 = **20.539,8870** | 1.500,0000 | 30.809.831 | (11.397.431 + 30.809.831) ÷ (7.598,2876 + 20.539,8870) = 1.500,0000 | 31.912.808 | **10.294.454** |

### 5.5 Gudang (K-10, K-24 sampai K-28)
| Bahan | Kiriman | Waste; dibuang (kg) | Target = kiriman bulan berikut × hari ÷ kalender | Layak | Dibeli | Beli Rp | Klaim ditolak |
|---|---|---|---|---|---|---|---|
| daging dan ayam beku | 3.068,4367 | 9,8628; 0,0000 | 3.068,4367 × 9 ÷ 31 = 890,8365 | 3.068,4367 + 9,8628 + 890,8365 − 986,2832 = 2.982,8528 | ÷ (1 − 0,5%) = **2.997,8420** | × 88.000 = 263.810.095 | 1.319.050 |
| sayur dan buah segar | 2.046,6549 | 14,6190; 5,8476 | 2.046,6549 × 4 ÷ 31 = 264,0845 | 2.046,6549 + 20,4665 + 264,0845 − 292,3793 = 2.038,8267 | ÷ (1 − 2%) = **2.080,4354** | × 18.000 = 37.447.837 | 748.957 |
| bahan kering dan bumbu | 1.396,5842 | 3,7409; 0,0000 | 1.396,5842 × 15 ÷ 31 = 675,7666 | 1.396,5842 + 3,7409 + 675,7666 − 748,1701 = 1.327,9215 | ÷ (1 − 0%) = **1.327,9215** | × 32.000 = 42.493.489 | 0 |

| Bahan | Biaya rata-rata per kg | Beban pokok terkirim = penjualan internal | Beban waste | Beban dibuang | Saldo akhir Rp |
|---|---|---|---|---|---|
| daging dan ayam beku | (83.812.485 + 263.810.095 − 1.319.050) ÷ (986,2832 + 2.982,8528) = **87.249,0964** | 267.718.330 | 860.523 | 0 | **77.724.676** |
| sayur dan buah segar | (5.782.938 + 37.447.837 − 748.957) ÷ (292,3793 + 2.038,8267) = **18.223,1081** | 37.296.414 | 266.403 | 106.561 | **4.812.440** |
| bahan kering dan bumbu | (23.839.252 + 42.493.489 − 0) ÷ (748,1701 + 1.327,9215) = **31.950,7768** | 44.621.951 | 119.523 | 0 | **21.591.267** |

Penjualan internal = 267.718.330 + 37.296.414 + 44.621.951 = **349.636.695** (dieliminasi sekali).

| Aktivitas | Unit ditangani | Rasio jam alat | Rasio unit | Rasio jam orang | Utilisasi = terbesar |
|---|---|---|---|---|---|
| terima dan periksa | 6.406,1989 | 0,061598 | 0,205327 | 0,061598 | **0,205327** |
| simpan dan opname | 6.458,9374 | 0,031053 | 0,077631 | 0,062105 | **0,077631** |
| keluarkan ke dapur | 6.511,6758 | 0,062612 | 0,156531 | 0,046959 | **0,156531** |

Utilisasi ruang = 7,1752 ÷ 60 = 0,119586.

### 5.6 Perlengkapan meja (K-224, K-226)
Pakai 6.175; target 1.991,9355; beli 6.175 + 1.991,9355 − 2.205,3571 = 5.961,5783 × 1.200 = **7.153.894**; pakai Rp 7.410.000; saldo akhir **2.390.323**.

### 5.7 Biaya SDM (K-51 sampai K-58)
| Kelompok | Dasar upah | Gaji = orang × dasar × (1 + lembur) | THR | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Jumlah | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.515.000 | 58 × 4.515.000 × 1,08 = 282.819.600 | 21.822.500 | 21.822.500 | 10.474.800 + 9.689.190 + 628.488 + 785.610 + 5.237.400 = 26.815.488 | **353.280.088** | 45.616.065 | 8.650.157 | 0 |
| TIDAK_LANGSUNG | 4.830.000 | 6 × 4.830.000 × 1 = 28.980.000 | 2.415.000 | 2.415.000 | 1.159.200 + 1.072.260 + 69.552 + 86.940 + 579.600 = 2.967.552 | **36.777.552** | 4.674.194 | 957.275 | 0 |
| STAF_PABRIK | 8.400.000 | 4 × 8.400.000 × 1 = 33.600.000 | 2.800.000 | 2.800.000 | 1.344.000 + 1.243.200 + 80.640 + 100.800 + 672.000 = 3.440.640 | **42.640.640** | 5.419.355 | 1.109.884 | 0 |
| JUAL | 7.350.000 | 3 × 7.350.000 × 1 = 22.050.000 | 1.837.500 | 1.837.500 | 882.000 + 815.850 + 52.920 + 66.150 + 441.000 = 2.257.920 | **27.982.920** | 3.556.452 | 728.361 | 0 |
| UMUM | 10.500.000 | 5 × 10.500.000 × 1 = 52.500.000 | 4.375.000 | 4.375.000 | 2.100.000 + 1.942.500 + 126.000 + 157.500 + 1.000.000 = 5.326.000 | **66.576.000** | 8.467.742 | 1.718.065 | 0 |

### 5.8 Aset tetap, sewa, biaya dibayar di muka (K-60 sampai K-65)
| Aset | Tujuan | Penyusutan = (harga − sisa) ÷ umur | Harga akhir | Akumulasi akhir | Laba (rugi) lepas |
|---|---|---|---|---|---|
| peralatan dapur sentral | PABRIK | (720.000.000 − 60.000.000) ÷ 96 = 6.875.000 | 720.000.000 | 380.625.000 | 0 |
| renovasi dan interior outlet | PABRIK | (900.000.000 − 0) ÷ 60 = 15.000.000 | 900.000.000 | 495.000.000 | 0 |
| ruang dingin dan rak gudang | PABRIK | (360.000.000 − 30.000.000) ÷ 96 = 3.437.500 | 360.000.000 | 156.562.500 | 0 |
| oven kombinasi baru | PABRIK | (180.000.000 − 20.000.000) ÷ 96 = 1.666.667 | 180.000.000 | 3.333.333 | 0 |
| kendaraan belanja dan antar | JUAL | 0 | 0 | 0 | -6.875.000 |
| peralatan kantor dan kasir | UMUM | (96.000.000 − 0) ÷ 48 = 2.000.000 | 96.000.000 | 54.000.000 | 0 |

Sewa ruko outlet kedua: nilai kini 36 × 25.000.000 di muka pada 11% ÷ 12 = 770.621.725; penyusutan ÷ 36 = 21.406.159; aset hak guna akhir **749.215.566**; liabilitas 770.621.725 − 25.000.000 = **745.621.725**; bunga 0.
Penyusutan bertujuan PABRIK = **48.385.326**. Biaya dibayar di muka = 17.500.000 + 0 − 1.750.000 = 15.750.000.

### 5.9 Pool, faktor serap, dan alokasi
**Gudang** (porsi biaya bersama 10%; faktor serap = min(1; 0,205327 ÷ 0,25) = **0,821308**)

| Pool | Nilai | Variabel | Tetap terserap | Menganggur | daging dan ayam beku | sayur dan buah segar | bahan kering dan bumbu |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 3.677.755 | 0 | 3.020.568 | 657.187 | 1.417.922 | 966.786 | 635.860 |
| staf gudang | 4.264.064 | 0 | 3.502.108 | 761.956 | 1.643.967 | 1.120.912 | 737.229 |
| penyusutan gudang | 4.838.533 | 0 | 3.973.923 | 864.609 | 1.866.168 | 1.269.616 | 838.139 |
| listrik | 6.090.445 | 1.827.133 | 3.501.490 | 761.822 | 2.502.340 | 1.702.425 | 1.123.859 |
| air dan utilitas | 507.537 | 0 | 416.844 | 90.693 | 195.751 | 133.176 | 87.916 |
| pemeliharaan alat | 1.522.611 | 0 | 1.250.532 | 272.079 | 587.254 | 399.528 | 263.749 |
| pemeliharaan bangunan | 710.552 | 0 | 583.582 | 126.970 | 250.106 | 125.053 | 208.422 |
| keamanan dan kebersihan | 1.015.074 | 0 | 833.688 | 181.386 | 357.295 | 178.647 | 297.746 |
| mutu dan opname | 812.059 | 0 | 666.950 | 145.109 | 314.281 | 209.626 | 143.043 |
| asuransi persediaan | 609.044 | 0 | 500.213 | 108.832 | 214.377 | 107.188 | 178.647 |
| **Jumlah** | 24.047.675 | 1.827.133 | 18.249.898 | **3.970.643** | **9.349.461** | **6.212.959** | **4.514.612** |

Jam orang: daging dan ayam beku 27,2630; sayur dan buah segar 18,5888; bahan kering dan bumbu 12,2259. Upah langsung = 353.280.088 × 0,1 × porsi jam orang: daging dan ayam beku **16.583.749**; sayur dan buah segar **11.307.355**; bahan kering dan bumbu **7.436.904**.

**Dapur** (porsi biaya bersama 60%; faktor serap = min(1; 0,573128 ÷ 0,6) = **0,955213**)

| Pool | Nilai | Variabel | Tetap terserap | Menganggur | menu makanan utama | menu minuman | camilan dan dessert |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 22.066.531 | 0 | 21.078.228 | 988.304 | 13.325.454 | 4.634.820 | 3.117.953 |
| staf dapur | 25.584.384 | 0 | 24.438.525 | 1.145.859 | 15.449.802 | 5.373.705 | 3.615.018 |
| penyusutan dapur | 29.031.195 | 0 | 27.730.962 | 1.300.233 | 18.275.166 | 4.457.745 | 4.998.051 |
| listrik dapur | 7.105.519 | 3.552.759 | 3.393.640 | 159.119 | 4.577.793 | 1.116.632 | 1.251.975 |
| air dan utilitas | 4.060.296 | 1.624.119 | 2.327.068 | 109.110 | 2.603.898 | 635.152 | 712.137 |
| pemeliharaan alat dapur | 3.552.759 | 1.065.828 | 2.375.548 | 111.383 | 2.267.924 | 553.200 | 620.252 |
| pemeliharaan bangunan | 2.030.148 | 0 | 1.939.223 | 90.925 | 969.612 | 323.204 | 646.408 |
| rumah tangga dapur | 1.522.611 | 0 | 1.454.417 | 68.194 | 919.469 | 319.807 | 215.142 |
| mutu dan higiene | 2.537.685 | 0 | 2.424.029 | 113.656 | 1.029.099 | 1.017.298 | 377.631 |
| asuransi dapur | 1.015.074 | 0 | 969.612 | 45.463 | 638.990 | 155.865 | 174.757 |
| **Jumlah** | 98.506.204 | 6.242.706 | 88.131.252 | **4.132.247** | **60.057.206** | **18.587.429** | **15.729.323** |

Jam orang: menu makanan utama 2.726,2895; menu minuman 948,2500; camilan dan dessert 637,9102. Upah langsung = 353.280.088 × 0,6 × porsi jam orang: menu makanan utama **134.004.177**; menu minuman **46.608.939**; camilan dan dessert **31.354.936**.

**Ruang makan** (porsi biaya bersama 30%; faktor serap = min(1; 0,36756 ÷ 0,35) = **1**)

| Pool | Nilai | Variabel | Tetap terserap | Menganggur | area duduk utama | teras dan area luar |
|---|---|---|---|---|---|---|
| SDM tidak langsung | 11.033.266 | 0 | 11.033.266 | 0 | 9.093.351 | 1.939.915 |
| staf ruang makan | 12.792.192 | 0 | 12.792.192 | 0 | 10.543.015 | 2.249.177 |
| penyusutan ruang makan | 14.515.598 | 0 | 14.515.598 | 0 | 12.513.446 | 2.002.151 |
| listrik ruang makan | 9.135.667 | 3.654.267 | 5.481.400 | 0 | 7.875.575 | 1.260.092 |
| air dan utilitas | 2.537.685 | 761.306 | 1.776.380 | 0 | 2.003.436 | 534.250 |
| pemeliharaan peralatan | 1.522.611 | 0 | 1.522.611 | 0 | 1.312.596 | 210.015 |
| pemeliharaan bangunan | 3.045.222 | 0 | 3.045.222 | 0 | 2.089.858 | 955.364 |
| kebersihan dan keamanan | 4.060.296 | 0 | 4.060.296 | 0 | 2.786.478 | 1.273.819 |
| keselamatan dan mutu | 1.015.074 | 0 | 1.015.074 | 0 | 801.374 | 213.700 |
| asuransi ruang makan | 1.218.089 | 0 | 1.218.089 | 0 | 1.050.077 | 168.012 |
| **Jumlah** | 60.875.701 | 4.415.572 | 56.460.128 | **0** | **50.069.207** | **10.806.494** |

Jam orang: area duduk utama 975,0000; teras dan area luar 208,0000. Upah langsung = 353.280.088 × 0,3 × porsi jam orang: area duduk utama **87.349.472**; teras dan area luar **18.634.554**.

### 5.10 Beban pokok (K-37, K-137, K-237, K-243)
| Menu | Bahan | Upah | Energi | Overhead | Biaya produksi | Per porsi |
|---|---|---|---|---|---|---|
| menu makanan utama | 334.308.882 | 134.004.177 | 25.998.053 | 60.057.206 | 554.368.318 | **28.895,9249** |
| menu minuman | 75.612.998 | 46.608.939 | 1.443.816 | 18.587.429 | 142.253.182 | **7.500,8269** |
| camilan dan dessert | 30.914.686 | 31.354.936 | 5.145.208 | 15.729.323 | 83.144.153 | **11.810,2490** |

| Zona | Perlengkapan | Upah | Energi | Overhead | Beban pokok |
|---|---|---|---|---|---|
| area duduk utama | 5.850.000 | 87.349.472 | 2.226.819 | 50.069.207 | **145.495.498** |
| teras dan area luar | 1.560.000 | 18.634.554 | 197.939 | 10.806.494 | **31.198.988** |

- Gudang = terkirim 349.636.695 + waste 1.246.449 + dibuang 106.561 + layan 55.405.040 + menganggur 3.970.643 = **410.365.388**
- Dapur = menu 779.765.653 + menganggur 4.132.247 = **783.897.900**
- Ruang makan = zona 176.694.485 + menganggur 0 = **176.694.485**
- Beban pokok laporan = 410.365.388 + 783.897.900 + 176.694.485 − 349.636.695 = **1.021.321.079**

### 5.11 Beban penjualan, beban umum, laba rugi (K-42 sampai K-45, K-100)
- Beban penjualan = promosi 30.452.224 + listing 0 + SDM JUAL 27.982.920 + penyusutan 0 + kerugian piutang 38.270 + komisi platform 64.864.800 = **123.338.213**
- Beban umum = tunai 63.900.000 × indeks = 64.863.236 + SDM UMUM 66.576.000 + penyusutan 2.000.000 + imbalan kerja 4.000.000 + amortisasi 1.750.000 = **139.189.236**
- Pendapatan bersih = dine-in 947.448.125,00 + take-away 201.500.000,00 + delivery online 324.324.000,00 = **1.473.272.125,00**; laba kotor = **451.951.046**
- Lain-lain = pelepasan -6.875.000 + lain 0 = -6.875.000; laba usaha = 451.951.046 − 123.338.213 − 139.189.236 + (-6.875.000) = **182.548.596**; penyusutan total 50.385.326; EBITDA **232.933.922**
- Beban keuangan = 710.000.000 × 11% ÷ 12 = 6.508.333 − 300.000 = **6.208.333**; laba sebelum pajak **176.340.263**
- PPh berjalan = (334.064.805 + koreksi 7.500.000) × 22% = 75.144.257; bulan ini **39.344.858**; pajak tangguhan 500.000; **laba bersih 136.495.405**

### 5.12 PPN dan utang PPh (K-80 sampai K-84)
- PPN keluaran = 1.473.272.125,00 × 11% = **162.059.934**
- Pembelian bersih = gudang 343.751.421 + dapur 437.152.534 + ruang makan 7.153.894 − internal 349.636.695 = **438.421.154**
- Biaya tunai engine = 11.267.323 + 54.411.170 + 24.959.404 = 90.637.897; dasar non-bahan = 64.863.236 + 90.637.897 + 30.452.224 + 0 + 64.864.800 = **250.818.157**
- PPN masukan = (438.421.154 + 250.818.157 + belanja modal 0) × 11% × 0,9 = **68.234.692**
- Saldo PPN = 49.491.247 + 162.059.934 − 68.234.692 − setoran 49.491.247 = **93.825.242**
- Utang PPh = 20.799.399 + 39.344.858 − 12.000.000 − 9.000.000 = **39.144.257**

### 5.13 Modal kerja (K-90 sampai K-96)
- Piutang: dine-in 947.448.125 × 1,11 × 2 ÷ 31 = 67.849.511; take-away 201.500.000 × 1,11 × 1 ÷ 31 = 7.215.000; delivery online 324.324.000 × 1,11 × 7 ÷ 31 = 81.290.241; jumlah **156.354.752**; cadangan 406.451
- Persediaan = gudang 104.128.384 + dapur 40.224.197 + perlengkapan 2.390.323 = **146.742.904**
- Aset modal kerja = 156.354.752 − 406.451 + 146.742.904 + 15.750.000 = **318.441.205**
- Utang usaha = 438.421.154 × 1,099 × 14 ÷ 31 = **217.598.319**; utang lain-lain = 250.818.157 × 1,099 × 30 ÷ 31 = **266.757.246**; akrual = (64.863.236 + 90.637.897) × 5 ÷ 31 = **25.080.828**
- Imbalan kerja = 162.000.000 + 4.000.000 − 0 = 166.000.000
- Liabilitas modal kerja (usaha + lain + akrual + THR + gaji + BPJS + bonus + imbalan + PPh + PPN) = 217.598.319 + 266.757.246 + 25.080.828 + 0 + 67.733.806 + 13.163.742 + 99.750.000 + 166.000.000 + 39.144.257 + 93.825.242 = **989.053.440**

### 5.14 Arus kas dan neraca (K-71, K-102, K-103)
- Operasi = 136.495.405 + penyusutan 50.385.326 + pajak tangguhan 500.000 − laba lepas (-6.875.000) − kenaikan aset modal kerja (1.154.500) + kenaikan liabilitas modal kerja (-276.664.621) = **-83.563.390**
- Investasi = 150.000.000 − 0 = **150.000.000**; pendanaan = 0 − 22.000.000 − pokok sewa 25.000.000 − dividen 200.000.000 = **-247.000.000**; revolver 0 (kas sebelum revolver 1.028.196.873, di atas 250.000.000)
- Kas akhir = 1.208.760.263 + (-180.563.390) = **1.028.196.873**; hitungan kas metode langsung = 1.028.196.873
- Aset = kas 1.028.196.873 + modal kerja 318.441.205 + aset tetap (2.256.000.000 − 1.089.520.833) + hak guna 749.215.566 + pajak tangguhan 4.000.000 = **3.266.332.810**
- Liabilitas = 989.053.440 + pinjaman 688.000.000 + sewa 745.621.725 = **2.422.675.165**; ekuitas = 700.000.000 + 143.657.645 = **843.657.645**; jumlah **3.266.332.810**

## 6. Ringkasan pos laporan

| Pos | Nama | Januari | Februari | Maret |
|---|---|---|---|---|
| L1.13.PPH_YTD | PPh badan tahun berjalan | 30.028.199 | 35.799.399 | 75.144.257 |
| L1.13.PPH | Beban PPh badan bulan ini | 30.028.199 | 5.771.200 | 39.344.858 |
| L1.13.PAJAK_TANGGUHAN | Beban (manfaat) pajak tangguhan | 0 | 500.000 | 500.000 |
| L1.13.UTANG_PPH | Utang (lebih bayar) PPh badan | 27.028.199 | 20.799.399 | 39.144.257 |
| L1.13.PPH_FINAL | Beban PPh final | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | Utang (dibayar di muka) PPh final | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | PPN keluaran | 147.441.800 | 130.442.269 | 162.059.934 |
| L1.13.DASAR_BELI_LAIN | Pembelian non-bahan kena PPN | 239.788.500 | 237.316.221 | 250.818.157 |
| L1.13.PPN_MASUKAN | PPN masukan | 66.242.746 | 80.951.023 | 68.234.692 |
| L1.13.SETOR_PPN | Setoran PPN | 21.000.000 | 81.199.054 | 49.491.247 |
| L1.13.SALDO_PPN | Saldo PPN kurang (lebih) bayar | 81.199.054 | 49.491.247 | 93.825.242 |
| L1.13.OCI_UKUR_ULANG | OCI pengukuran kembali imbalan kerja | 0 | 0 | 0 |
| L1.13.OCI_LINDUNG | OCI lindung nilai arus kas | 0 | 0 | 0 |
| L1.13.OCI | Penghasilan komprehensif lain | 0 | 0 | 0 |
| L1.13.AKUM_OCI | Akumulasi penghasilan komprehensif lain | 0 | 0 | 0 |
| L1.13.MODAL | Modal disetor | 700.000.000 | 700.000.000 | 700.000.000 |
| L1.13.SALDO_LABA | Saldo laba | 189.700.713 | 207.162.240 | 143.657.645 |
| L1.15.PENDAPATAN | Pendapatan bersih | 1.340.380.000 | 1.185.838.813 | 1.473.272.125 |
| L1.15.HPP | Beban pokok penjualan | 943.553.664 | 900.181.865 | 1.021.321.079 |
| L1.15.LABA_KOTOR | Laba kotor | 396.826.336 | 285.656.948 | 451.951.046 |
| L1.15.BEBAN_JUAL | Beban penjualan | 119.152.921 | 119.541.020 | 123.338.213 |
| L1.15.BEBAN_UMUM | Beban umum dan administrasi | 138.481.600 | 138.866.534 | 139.189.236 |
| L1.15.LAIN | Pendapatan (beban) lain-lain | 0 | 1.500.000 | -6.875.000 |
| L1.15.EBIT | Laba usaha | 139.191.815 | 28.749.394 | 182.548.596 |
| L1.15.PENY_TOTAL | Penyusutan | 29.500.000 | 31.166.667 | 50.385.326 |
| L1.15.EBITDA | Laba usaha sebelum penyusutan (EBITDA) | 168.691.815 | 59.916.060 | 232.933.922 |
| L1.15.KEUANGAN | Beban keuangan bersih | 5.200.000 | 5.016.667 | 6.208.333 |
| L1.15.LSP | Laba sebelum pajak | 133.991.815 | 23.732.727 | 176.340.263 |
| L1.15.LABA_BERSIH | Laba bersih | 103.963.616 | 17.461.527 | 136.495.405 |
| L1.15.LABA_KOMPREHENSIF | Laba komprehensif | 103.963.616 | 17.461.527 | 136.495.405 |
| L1.15.KAS | Kas dan setara kas | 1.178.613.066 | 1.208.760.263 | 1.028.196.873 |
| L1.15.MK_ASET | Aset modal kerja | 279.631.900 | 317.286.704 | 318.441.205 |
| L1.15.MK_LIAB | Liabilitas modal kerja | 1.197.044.253 | 1.265.718.061 | 989.053.440 |
| L1.15.TOTAL_ASET | Jumlah aset | 2.666.744.965 | 2.882.880.301 | 3.266.332.810 |
| L1.15.TOTAL_LIAB | Jumlah liabilitas | 1.777.044.253 | 1.975.718.061 | 2.422.675.165 |
| L1.15.EKUITAS | Ekuitas | 889.700.713 | 907.162.240 | 843.657.645 |
| L1.15.AK_OPERASI | Arus kas operasi | 548.613.066 | 80.147.198 | -83.563.390 |
| L1.15.AK_INVESTASI | Arus kas investasi | 0 | -180.000.000 | 150.000.000 |
| L1.15.AK_PENDANAAN_DASAR | Arus kas pendanaan sebelum rekening koran | -20.000.000 | 130.000.000 | -247.000.000 |
| L1.15.AK_PENDANAAN | Arus kas pendanaan | -20.000.000 | 130.000.000 | -247.000.000 |
| L1.15.ARUS_KAS_BERSIH | Arus kas bersih | 528.613.066 | 30.147.198 | -180.563.390 |

## 7. Saldo akun TB (debit positif, kredit negatif; laba rugi kumulatif)

Hanya akun berisi. Akun lain ditulis nol di `kunci.csv` (KEBIJAKAN O.2). Akun baru KAPITALISASI_BIAYA dan KAPITALISASI_BUNGA bernilai nol dan tidak diberi baris. Jumlah akun neraca = 0 setiap bulan.

| Akun | Januari | Februari | Maret |
|---|---|---|---|
| KAS | 1.178.613.066 | 1.208.760.263 | 1.028.196.873 |
| PIUTANG | 142.114.374 | 140.165.552 | 156.354.752 |
| CKPN | -369.501 | -368.181 | -406.451 |
| PREPAID | 19.250.000 | 17.500.000 | 15.750.000 |
| PPH25 | 12.000.000 | 24.000.000 | 36.000.000 |
| PPN_MASUK | 66.242.746 | 147.193.769 | 215.428.460 |
| ASET_TETAP | 2.316.000.000 | 2.496.000.000 | 2.256.000.000 |
| AKUM | -1.112.500.000 | -1.143.666.667 | -1.089.520.833 |
| ROU | 0 | 0 | 749.215.566 |
| UTANG_USAHA | -213.086.246 | -220.003.797 | -217.598.319 |
| UTANG_LAIN | -255.026.673 | -279.439.850 | -266.757.246 |
| AKRUAL | -24.306.532 | -26.418.625 | -25.080.828 |
| UTANG_THR | -318.250.000 | -351.500.000 | 0 |
| UTANG_GAJI | -67.733.806 | -74.991.000 | -67.733.806 |
| UTANG_BPJS | -13.163.742 | -14.574.143 | -13.163.742 |
| ASET_PAJAK_TANGGUHAN | 5.000.000 | 4.500.000 | 4.000.000 |
| UTANG_BONUS | -33.250.000 | -66.500.000 | -99.750.000 |
| LIAB_IMBALAN | -164.000.000 | -162.000.000 | -166.000.000 |
| UTANG_PPH | -39.028.199 | -44.799.399 | -75.144.257 |
| UTANG_PPN | -147.441.800 | -196.685.015 | -309.253.702 |
| UTANG_BANK | -580.000.000 | -710.000.000 | -688.000.000 |
| LIAB_SEWA | 0 | 0 | -745.621.725 |
| MODAL | -700.000.000 | -700.000.000 | -700.000.000 |
| SALDO_LABA | -189.700.713 | -207.162.240 | -143.657.645 |
| GAJI_POKOK | 419.949.600 | 839.899.200 | 1.259.848.800 |
| THR | 33.250.000 | 66.500.000 | 99.750.000 |
| BONUS | 33.250.000 | 66.500.000 | 99.750.000 |
| BPJS_KES | 15.960.000 | 31.920.000 | 47.880.000 |
| BPJS_JHT | 14.763.000 | 29.526.000 | 44.289.000 |
| BPJS_JKK | 957.600 | 1.915.200 | 2.872.800 |
| BPJS_JKM | 1.197.000 | 2.394.000 | 3.591.000 |
| BPJS_JP | 7.930.000 | 15.860.000 | 23.790.000 |
| IMBALAN | 4.000.000 | 8.000.000 | 12.000.000 |
| PROMOSI | 30.120.000 | 60.420.720 | 90.872.944 |
| LISTING | 0 | 6.000.000 | 6.000.000 |
| CKPN_BEBAN | -105.499 | -106.819 | -68.549 |
| PENY | 29.500.000 | 60.666.667 | 89.645.833 |
| PENY_ROU | 0 | 0 | 21.406.159 |
| BUNGA_BANK | 5.500.000 | 10.816.667 | 17.325.000 |
| PDPT_BUNGA | -300.000 | -600.000 | -900.000 |
| LABA_JUAL_ASET | 0 | 0 | 6.875.000 |
| LAIN_LAIN | 0 | -1.500.000 | -1.500.000 |
| PAJAK_KINI | 30.028.199 | 35.799.399 | 75.144.257 |
| PAJAK_TANGGUHAN | 0 | 500.000 | 1.000.000 |
| AMORT_PREPAID | 1.750.000 | 3.500.000 | 5.250.000 |
| PENJUALAN | -1.377.200.000 | -2.596.102.500 | -4.109.887.500 |
| POTONGAN | 32.760.000 | 62.244.000 | 98.280.000 |
| RETUR | 4.060.000 | 7.639.688 | 12.116.563 |
| PERS_BAHAN | 33.681.846 | 46.554.658 | 42.614.520 |
| HPP | 1.035.939.731 | 1.990.247.122 | 3.127.059.469 |
| IDLE | 17.781.409 | 35.957.827 | 44.060.716 |
| AFKIR | 43.132 | 128.580 | 235.141 |
| ENERGI | 31.525.700 | 59.580.152 | 94.591.987 |
| JUAL_KHUSUS | 58.968.000 | 112.039.200 | 176.904.000 |
| GA_SEWA_KANTOR | 45.180.000 | 90.631.080 | 136.309.415 |
| GA_UTIL_KANTOR | 2.510.000 | 5.035.060 | 7.572.745 |
| GA_KOMUNIKASI | 1.807.200 | 3.625.243 | 5.452.377 |
| GA_ATK | 1.204.800 | 2.416.829 | 3.634.918 |
| GA_PROFESIONAL | 9.036.000 | 18.126.216 | 27.261.883 |
| GA_TI | 3.514.000 | 7.049.084 | 10.601.843 |
| GA_BANK | 903.600 | 1.812.622 | 2.726.188 |
| OVH_LISTRIK | 7.028.000 | 14.098.168 | 21.203.687 |
| OVH_AIR | 4.016.000 | 8.056.096 | 12.116.392 |
| OVH_PEML_MESIN | 3.514.000 | 7.049.084 | 10.601.843 |
| OVH_PEML_BANG | 2.008.000 | 4.028.048 | 6.058.196 |
| OVH_RT_PABRIK | 1.506.000 | 3.021.036 | 4.543.647 |
| OVH_MUTU | 2.510.000 | 5.035.060 | 7.572.745 |
| OVH_ASURANSI_PABRIK | 1.004.000 | 2.014.024 | 3.029.098 |
| PERS_DAGANG | 84.955.181 | 113.434.675 | 104.128.384 |
| PENJ_DAGANG | -322.090.962 | -609.928.953 | -959.565.648 |
| SUSUT_SELISIH | 572.363 | 1.507.092 | 2.753.541 |
| GDG_LISTRIK | 6.024.000 | 12.084.144 | 18.174.589 |
| GDG_AIR | 502.000 | 1.007.012 | 1.514.549 |
| GDG_PEML_ALAT | 1.506.000 | 3.021.036 | 4.543.647 |
| GDG_PEML_BANG | 702.800 | 1.409.817 | 2.120.369 |
| GDG_KEAMANAN | 1.004.000 | 2.014.024 | 3.029.098 |
| GDG_MUTU | 803.200 | 1.611.219 | 2.423.278 |
| GDG_ASURANSI | 602.400 | 1.208.414 | 1.817.459 |
| K5_OPS_LISTRIK | 9.036.000 | 18.126.216 | 27.261.883 |
| K5_OPS_AIR | 2.510.000 | 5.035.060 | 7.572.745 |
| K5_OPS_PEML_ALAT | 1.506.000 | 3.021.036 | 4.543.647 |
| K5_OPS_PEML_BANG | 3.012.000 | 6.042.072 | 9.087.294 |
| K5_OPS_KEBERSIHAN | 4.016.000 | 8.056.096 | 12.116.392 |
| K5_OPS_MUTU | 1.004.000 | 2.014.024 | 3.029.098 |
| K5_OPS_ASURANSI | 1.204.800 | 2.416.829 | 3.634.918 |
| BIAYA_DISERAP | -315.466.280 | -625.855.207 | -964.784.293 |

Isi dua akun yang berubah di revisi 11, arus bulan itu:

| Bagian | Januari | Februari | Maret |
|---|---|---|---|
| HPP: beban pokok bahan terkirim gudang (K-28) | 322.090.962 | 287.837.991 | 349.636.695 |
| HPP: beban pokok ketiga menu (K-135) | 707.128.769 | 660.544.400 | 779.765.653 |
| HPP: pemakaian perlengkapan meja (K-226) | 6.720.000 | 5.925.000 | 7.410.000 |
| BIAYA_DISERAP: upah langsung dapur (K-133) | -211.968.053 | -211.968.053 | -211.968.053 |
| BIAYA_DISERAP: energi proses dapur (K-128) | -29.326.940 | -26.113.312 | -32.587.077 |
| BIAYA_DISERAP: overhead per menu (K-132) | -74.171.287 | -72.307.562 | -94.373.957 |

Kontrol TB (KEBIJAKAN O.2), kumulatif: jumlah akun laba rugi = − laba bersih + akun IDLE.

| Butir | Januari | Februari | Maret |
|---|---|---|---|
| Jumlah akun neraca | 0 | 0 | 0 |
| Jumlah akun laba rugi | -86.182.207 | -85.467.316 | -213.859.832 |
| − laba bersih kumulatif | -103.963.616 | -121.425.143 | -257.920.548 |
| Akun IDLE | 17.781.409 | 35.957.827 | 44.060.716 |
| Selisih | 0 | 0 | 0 |

## 8. Pemeriksaan sendiri

114 pemeriksaan identitas, semua bernilai tepat nol: aset = liabilitas + ekuitas; kas akhir = kas awal + arus kas bersih = kas metode langsung; mutasi unit dan rupiah persediaan gudang, dapur, dan ruang makan; pool = alokasi + menganggur; upah langsung habis terbagi; pembelian dapur dari gudang = penjualan internal; biaya bahan menu = pemakaian bahan.
