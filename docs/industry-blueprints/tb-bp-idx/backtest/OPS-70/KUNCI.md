# KUNCI OPS-70: platform belanja daring, ritel sendiri dan marketplace (REKAAN)

Semua angka REKAAN. Dihitung dengan skrip aritmetika penyusun (pecahan penuh) dari `KEBIJAKAN.md` dan `masukan/` OPS-70, tanpa melihat rumus registry atau hasil mesin. Koma adalah desimal, titik pemisah ribuan. Angka di sini dibulatkan untuk ditampilkan; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal.

## 1. Cerita bisnis

Satu entitas rekaan menjalankan dua usaha. Engine ritel (E1) menjual tiga kelompok barang sendiri lewat situs dan aplikasi serta siaran langsung dan homeshop, dan melayani jasa pemenuhan untuk penjual. Engine marketplace (E12) mempertemukan pembeli dan penjual di dua kanal (peran agen: yang diakui hanya komisi dan biaya layanan) dan menjual iklan kepada penjual (peran prinsipal). Dari iklan itu 12% dibeli ritel sendiri dan dieliminasi. Biaya SDM gudang dan layanan serta penyusutan sarana dibagi 60% ke E1 dan 40% ke E12.

Februari sepi: kedua engine di bawah kapasitas normal 80% sehingga timbul beban kapasitas menganggur, dan acuan utilisasi E1 berpindah dari ambil dan kemas ke aktivitas terima. Maret ramai. Sistem sortir siap Februari, sewa gudang tambahan mulai Februari, THR dan dividen dibayar Maret, dan kendaraan pemasaran dilepas Maret.

## 2. Angka masukan dalam bahasa biasa

| Bulan | Hari kalender | Hari kerja | Indeks inflasi | Indeks upah | Kurs Rp/USD |
|---|---|---|---|---|---|
| Januari | 31 | 26 | 1,004 | 1,05 | 15.900 |
| Februari | 28 | 24 | 1,010024 | 1,05 | 16.000 |
| Maret | 31 | 26 | 1,01507412 | 1,05 | 16.200 |

### Ritel per produk dan kanal
| Produk | Kanal | Pesanan Jan / Feb / Mar | Pemenuhan | Harga Jan / Feb / Mar | Diskon | Promo | Retur |
|---|---|---|---|---|---|---|---|
| barang konsumen cepat laku | penjualan langsung situs dan aplikasi | 30.000 / 24.000 / 36.000 | 97% | 45.000 / 45.000 / 45.000 | 3% | 2% | 1% |
| barang konsumen cepat laku | penjualan langsung siaran langsung dan homeshop | 8.000 / 6.500 / 10.000 | 95% | 44.000 / 44.000 / 44.000 | 5% | 3% | 1,5% |
| elektronik dan rumah tangga | penjualan langsung situs dan aplikasi | 2.500 / 1.900 / 2.800 | 98% | 850.000 / 850.000 / 850.000 | 2% | 1% | 3% |
| elektronik dan rumah tangga | penjualan langsung siaran langsung dan homeshop | 900 / 700 / 1.100 | 96% | 830.000 / 830.000 / 830.000 | 4% | 2% | 4% |
| fashion dan perlengkapan | penjualan langsung situs dan aplikasi | 6.000 / 4.800 / 7.500 | 96% | 180.000 / 180.000 / 185.000 | 8% | 3% | 8% |
| fashion dan perlengkapan | penjualan langsung siaran langsung dan homeshop | 3.000 / 2.400 / 3.800 | 94% | 175.000 / 175.000 / 180.000 | 12% | 4% | 10% |

| Produk | Retur layak jual | Hari stok (tunggu + siklus + pengaman) | Kurang/rusak terima | Susut | Dihapus | Usang × selisih NRV | Klaim barang rusak |
|---|---|---|---|---|---|---|---|
| barang konsumen cepat laku | 50% | 15 | 0,5% | 0,2% | 0,5% | 5% × 30% | 60% |
| elektronik dan rumah tangga | 70% | 35 | 0,3% | 0,1% | 0,1% | 8% × 25% | 80% |
| fashion dan perlengkapan | 85% | 29 | 0,5% | 0,3% | 0,2% | 12% × 40% | 50% |

### Marketplace dan iklan per kanal
| Masukan (Jan / Feb / Mar bila berbeda) | marketplace barang konsumen | marketplace elektronik dan rumah tangga | iklan penjual |
|---|---|---|---|
| Unit terjual | 220.000 / 175.000 / 255.000 | 45.000 / 36.000 / 52.000 | 40.000 / 34.000 / 48.000 |
| Nilai per unit | 120.000 / 118.000 / 125.000 | 1.400.000 | 25.000 / 25.000 / 27.000 |
| Tingkat komisi | 0,08 | 0,04 | 0 |
| Biaya layanan per pesanan | 2.000 | 2.500 | 0 |
| Pembatalan | 0,02 | 0,03 | 0,01 |
| Porsi komisi dibalik | 1 | 1 | 0 |
| Voucher pembeli | 0,01 / 0,01 / 0,02 | 0,005 | 0 |
| Insentif penjual | 0,005 | 0,002 | 0,03 |
| Poin diterbitkan | 0,003 | 0,002 | 0 |
| Porsi kredit | 0,3 | 0,45 | 0,3 |
| Hari dana titipan | 7 | 9 | 0 |
| Hari utang penjual | 5 | 7 | 0 |
| Hari refund | 7 | 10 | 0 |
| Hari iklan prabayar | 0 | 0 | 15 |
| Pungutan | 0,005 | 0,005 | 0 |
| Dompet | 0,08 | 0,05 | 0 |
| Jam layanan per unit | 0,017 | 0,04 | 0,01 |

| Kelompok SDM | Orang | Gaji pokok | Tunjangan | Lembur |
|---|---|---|---|---|
| LANGSUNG | 70 | 4.800.000 | 600.000 | 10% |
| TIDAK_LANGSUNG | 12 | 5.500.000 | 700.000 | 5% |
| STAF_PABRIK | 18 | 8.500.000 | 1.500.000 | 0% |
| JUAL | 22 | 9.000.000 | 2.000.000 | 0% |
| UMUM | 28 | 11.000.000 | 2.500.000 | 0% |

Masukan lain dibaca apa adanya dari `masukan/isian.csv`. Neraca pembuka: aset 61.058.810.000 = liabilitas 41.213.740.000 + ekuitas 19.845.070.000.

## 3. Januari 2027

### 3.1 Pendapatan ritel (K-201 sampai K-205)
| Produk | Kanal | Terjual = pesanan × pemenuhan | Kotor = × harga | Potongan | Promo | Retur | Neto |
|---|---|---|---|---|---|---|---|
| barang konsumen cepat laku | penjualan langsung situs dan aplikasi | 30.000 × 0,97 = 29.100,00 | × 45.000 = 1.309.500.000,00 | 39.285.000,00 | 25.404.300,00 | 12.448.107,00 | 1.232.362.593,00 |
| barang konsumen cepat laku | penjualan langsung siaran langsung dan homeshop | 8.000 × 0,95 = 7.600,00 | × 44.000 = 334.400.000,00 | 16.720.000,00 | 9.530.400,00 | 4.622.244,00 | 303.527.356,00 |
| elektronik dan rumah tangga | penjualan langsung situs dan aplikasi | 2.500 × 0,98 = 2.450,00 | × 850.000 = 2.082.500.000,00 | 41.650.000,00 | 20.408.500,00 | 60.613.245,00 | 1.959.828.255,00 |
| elektronik dan rumah tangga | penjualan langsung siaran langsung dan homeshop | 900 × 0,96 = 864,00 | × 830.000 = 717.120.000,00 | 28.684.800,00 | 13.768.704,00 | 26.986.659,84 | 647.679.836,16 |
| fashion dan perlengkapan | penjualan langsung situs dan aplikasi | 6.000 × 0,96 = 5.760,00 | × 180.000 = 1.036.800.000,00 | 82.944.000,00 | 28.615.680,00 | 74.019.225,60 | 851.221.094,40 |
| fashion dan perlengkapan | penjualan langsung siaran langsung dan homeshop | 3.000 × 0,94 = 2.820,00 | × 175.000 = 493.500.000,00 | 59.220.000,00 | 17.371.200,00 | 41.690.880,00 | 375.217.920,00 |

- Jasa pemenuhan: 6.000 × 12.000 = **72.000.000,00**; beban pokoknya 6.000 × 7.000 × 1,004 = **42.168.000,00**.

### 3.2 Pengiriman, saluran, garansi (K-206, K-207)
- **penjualan langsung situs dan aplikasi**: unit 37.310,00; titik antar 23.318,7500; trip = max(0,0000; 0,0000) = 0,0000; jarak 0,00 km; BBM 0,00 + perawatan 0,00 + trip lain 0,00 + kurir 335.790.000,00 = **335.790.000,00**; saluran 4.043.411.942,40 × 1,5% = 60.651.179,14; beban khusus 0.
- **penjualan langsung siaran langsung dan homeshop**: unit 11.284,00; titik antar 8.680,0000; trip = max(65,1000; 42,3150) = 65,1000; jarak 4.557,00 km; BBM 6.862.842,00 + perawatan 2.745.136,80 + trip lain 2.604.000,00 + kurir 86.886.800,00 = **99.098.778,80**; saluran 1.326.425.112,16 × 2% = 26.528.502,24; beban khusus 45.000.000.
- Garansi elektronik 0,5% × pendapatan neto produk = 13.037.540,46.

### 3.3 Pembelian dan persediaan (K-214 sampai K-222)
| Unit | barang konsumen cepat laku | elektronik dan rumah tangga | fashion dan perlengkapan |
|---|---|---|---|
| Stok awal | 15.000,0000 | 3.100,0000 | 6.900,0000 |
| Susut | 30,0000 | 3,1000 | 20,7000 |
| Dihapus | 75,0000 | 3,1000 | 13,8000 |
| Target = terjual bulan berikut × hari ÷ 31 | 14.252,4194 | 2.860,9677 | 6.421,1613 |
| Kebutuhan layak | 35.854,9194 | 3.005,5257 | 7.504,2813 |
| Dibeli = kebutuhan ÷ faktor terima | 36.035,0948 | 3.014,5695 | 7.541,9912 |
| Diklaim saat terima | 180,1755 | 9,0437 | 37,7100 |
| Stok akhir | 14.252,4194 | 2.860,9677 | 6.421,1613 |
| Terjual | 36.700,0000 | 3.314,0000 | 8.580,0000 |
| Retur layak / rusak | 202,5000 / 202,5000 | 75,6420 / 32,4180 | 631,3800 / 111,4200 |

| Rupiah | barang konsumen cepat laku | elektronik dan rumah tangga | fashion dan perlengkapan |
|---|---|---|---|
| Saldo awal | 541.500.000,00 | 2.170.000.000,00 | 690.000.000,00 |
| Harga perolehan per unit | 35.900,00 | 691.700,00 | 100.000,00 |
| Pembelian = dibeli × harga perolehan | 1.293.659.904,36 | 2.085.177.688,76 | 754.199.124,66 |
| − Klaim saat terima | 6.468.299,52 | 6.255.533,07 | 3.770.995,62 |
| − Rabat | 21.992.218,37 | 41.703.553,78 | 9.050.389,50 |
| − Kompensasi penurunan harga | 0,00 | 0,00 | 0,00 |
| Biaya rata-rata per unit | 35.526,54 | 689.083,75 | 99.371,69 |
| Beban pokok = (terjual − retur) × rata-rata | 1.289.435.811,98 | 2.209.161.172,15 | 778.795.789,54 |
| Barang rusak dari retur | 7.194.124,59 | 22.338.717,16 | 11.071.993,43 |
| Susut | 1.065.796,24 | 2.136.159,64 | 2.056.993,93 |
| Penghapusan | 2.664.490,59 | 2.136.159,64 | 1.371.329,29 |
| **Saldo akhir** | 506.339.163,07 | 1.971.446.393,34 | 638.081.633,35 |
| Penyisihan | 7.595.087,45 | 39.428.927,87 | 30.627.918,40 |
| Insentif | 11.010.000,00 | 0,00 | 0,00 |
| Klaim barang rusak | 4.316.474,75 | 17.870.973,72 | 5.535.996,71 |

- **pemasok utama**: klaim 41.244.247,25 + rabat 62.831.588,93 = terhitung 104.075.836,19; ditolak 5.203.791,81; piutang = sisanya × 30 ÷ 31 = **95.682.623,59**; uang muka 300.000.000.
- **pemasok lokal**: klaim 13.984.026,15 + rabat 9.914.572,71 = terhitung 23.898.598,86; ditolak 2.389.859,89; piutang = sisanya × 20 ÷ 31 = **13.876.605,79**; uang muka 50.000.000.
- Penurunan nilai = 77.651.933,71 − 84.000.000,00 = **-6.348.066,29**. Pembiayaan persediaan = 40% × saldo elektronik = **788.578.557,34**; bunga 868.000.000,00 × 10% ÷ 12 = 7.233.333,33.

### 3.4 Kapasitas gudang (K-210 sampai K-213, K-234)
| Aktivitas | Unit ditangani | Jam alat ÷ tersedia | Unit ÷ kapasitas | Jam orang ÷ tersedia | Utilisasi |
|---|---|---|---|---|---|
| terima | 46.591,6555 | 196,9120 ÷ 395,20 = 0,498259 | ÷ 79.040,00 = 0,589469 | 511,1240 ÷ 1.248,00 = 0,409554 | 0,589469 |
| simpan | 48.220,7578 | 51,4391 ÷ 208,00 = 0,247303 | ÷ 83.200,00 = 0,579576 | 154,3172 ÷ 832,00 = 0,185477 | 0,579576 |
| ambil dan kemas | 48.594,0000 | 635,3800 ÷ 1.497,60 = 0,424265 | ÷ 59.904,00 = 0,811198 | 3.286,0800 ÷ 6.656,00 = 0,493702 | 0,811198 |
| muat dan kirim | 48.594,0000 | 207,6320 ÷ 592,80 = 0,350256 | ÷ 65.208,00 = 0,745215 | 519,0800 ÷ 1.872,00 = 0,277286 | 0,745215 |
| retur | 1.255,8600 | 0,0000 ÷ 208,00 = 0,000000 | ÷ 3.120,00 = 0,402519 | 252,5340 ÷ 624,00 = 0,404702 | 0,404702 |

- Ruang terpakai 409,9286 ÷ 1.000 = 0,409929. Acuan 0,811198; faktor serap = min(1; acuan ÷ 0,8) = **1,000000**.

### 3.5 Marketplace dan iklan: pendapatan (K-10 sampai K-16)
| Pos | marketplace barang konsumen | marketplace elektronik dan rumah tangga | iklan penjual |
|---|---|---|---|
| NTB = unit × nilai per unit | 26.400.000.000,00 | 63.000.000.000,00 | 1.000.000.000,00 |
| Komisi | 2.112.000.000,00 | 2.520.000.000,00 | 0,00 |
| Biaya layanan | 440.000.000,00 | 112.500.000,00 | 0,00 |
| Penjualan iklan bruto | 0,00 | 0,00 | 1.000.000.000,00 |
| Refund | 528.000.000,00 | 1.890.000.000,00 | 10.000.000,00 |
| Komisi batal | 42.240.000,00 | 75.600.000,00 | 0,00 |
| Refund iklan | 0,00 | 0,00 | 10.000.000,00 |
| Poin kedaluwarsa | 3.600.000,00 | 5.400.000,00 | 0,00 |
| Pendapatan sebelum imbalan | 2.513.360.000,00 | 2.562.300.000,00 | 990.000.000,00 |
| Insentif penjual | 132.000.000,00 | 126.000.000,00 | 30.000.000,00 |
| Pengurang pendapatan | 132.000.000,00 | 126.000.000,00 | 30.000.000,00 |
| **Pendapatan neto** | 2.381.360.000,00 | 2.436.300.000,00 | 960.000.000,00 |
| Voucher pembeli | 264.000.000,00 | 315.000.000,00 | 0,00 |
| Poin diterbitkan | 79.200.000,00 | 126.000.000,00 | 0,00 |
| Beban promo | 343.200.000,00 | 441.000.000,00 | 0,00 |
| Beban khusus | 80.000.000,00 | 0,00 | 0,00 |
| Penjualan internal | 0,00 | 0,00 | 115.200.000,00 |

### 3.6 Dana penjual, tagihan, dan kewajiban (K-20 sampai K-27a, K-29c)
| Pos | marketplace barang konsumen | marketplace elektronik dan rumah tangga | iklan penjual |
|---|---|---|---|
| Nilai ditagih | 26.312.000.000,00 | 61.222.500.000,00 | 990.000.000,00 |
| Tagihan kredit | 7.893.600.000,00 | 27.550.125.000,00 | 297.000.000,00 |
| Penerimaan tunai | 18.788.000.000,00 | 34.711.875.000,00 | 700.000.000,00 |
| Refund dibayar | 369.600.000,00 | 1.039.500.000,00 | 0,00 |
| **Piutang refund** | 83.458.064,52 | 335.322.580,65 | 0,00 |
| Refund dikonfirmasi | 406.141.935,48 | 1.004.177.419,35 | 0,00 |
| Dana diterima | 18.480.000.000,00 | 34.650.000.000,00 | 0,00 |
| Komisi dipotong | 1.448.832.000,00 | 1.344.420.000,00 | 0,00 |
| Target titipan | 3.845.747.612,90 | 9.669.361.935,48 | 0,00 |
| Pencairan | 17.499.278.451,61 | 33.832.040.645,16 | 0,00 |
| **Dana titipan** | 3.845.747.612,90 | 9.669.361.935,48 | 0,00 |
| Kewajiban baru kepada penjual | 7.140.672.000,00 | 26.399.520.000,00 | 0,00 |
| Dibayar kepada penjual | 7.188.950.709,68 | 26.638.338.064,52 | 0,00 |
| **Utang kepada penjual** | 1.151.721.290,32 | 5.961.181.935,48 | 0,00 |
| **Kas dibatasi** | 3.762.289.548,39 | 9.334.039.354,84 | 0,00 |
| NTB iklan bulan berikut | 0,00 | 0,00 | 850.000.000,00 |
| Bagian yang tidak dijual kredit = NTB × (1 − porsi kredit) | 0,00 | 0,00 | 595.000.000,00 |
| **Saldo iklan prabayar** = bagian itu × hari ÷ 31 | 0,00 | 0,00 | 287.903.225,81 |
| Poin ditebus | 30.000.000,00 | 45.000.000,00 | 0,00 |
| **Liabilitas poin** | 165.600.000,00 | 255.600.000,00 | 0,00 |
| **Saldo dompet** | 817.548.387,10 | 1.016.129.032,26 | 0,00 |
| Pungutan dipungut | 132.000.000,00 | 315.000.000,00 | 0,00 |
| Pungutan disetor | 128.129.032,26 | 302.580.645,16 | 0,00 |
| **Utang pungutan** | 63.870.967,74 | 152.419.354,84 | 0,00 |
| **Utang biaya langsung** | 0,00 | 48.051.116,13 | 155.044.934,71 |

### 3.7 Upah dan SDM (K-50 sampai K-58)
- Tarif jam 23.100,00. Upah E1 = 3.538,6140 jam × tarif + borongan 12.230.309,58 = **93.972.292,98**. Tenaga lepas E12 = 1.248 jam × tarif = **28.828.800,00**.

| Kelompok | Dasar upah | Gaji | Harian dan borongan | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | THR dibayar | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.670.000,00 | 436.590.000,00 | 122.801.092,98 | 33.075.000,00 | 33.075.000,00 | 40.642.560,00 | 666.183.652,98 | 90.224.369,83 | 13.110.503,23 | 0,00 | 316.575.000,00 | 33.075.000,00 |
| TIDAK_LANGSUNG | 6.510.000,00 | 82.026.000,00 | 0,00 | 6.510.000,00 | 6.510.000,00 | 7.999.488,00 | 103.045.488,00 | 13.230.000,00 | 2.580.480,00 | 0,00 | 62.310.000,00 | 6.510.000,00 |
| STAF_PABRIK | 10.500.000,00 | 189.000.000,00 | 0,00 | 15.750.000,00 | 15.750.000,00 | 19.173.600,00 | 239.673.600,00 | 30.483.870,97 | 6.185.032,26 | 0,00 | 150.750.000,00 | 15.750.000,00 |
| JUAL | 11.550.000,00 | 254.100.000,00 | 0,00 | 21.175.000,00 | 21.175.000,00 | 25.337.840,00 | 321.787.840,00 | 40.983.870,97 | 8.173.496,77 | 0,00 | 202.675.000,00 | 21.175.000,00 |
| UMUM | 14.175.000,00 | 396.900.000,00 | 0,00 | 33.075.000,00 | 33.075.000,00 | 35.868.560,00 | 498.918.560,00 | 64.016.129,03 | 11.570.503,23 | 0,00 | 316.575.000,00 | 33.075.000,00 |

### 3.8 Aset tetap, sewa, biaya dibayar di muka (K-60 sampai K-65)
| Aset | Belanja modal | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|
| rak dan konveyor gudang pemenuhan | 0,00 | 37.500.000,00 | 4.800.000.000,00 | 2.287.500.000,00 | 0,00 | 0,00 |
| server dan perangkat platform | 0,00 | 75.000.000,00 | 3.600.000.000,00 | 1.875.000.000,00 | 0,00 | 0,00 |
| van pengiriman | 0,00 | 11.250.000,00 | 1.200.000.000,00 | 348.750.000,00 | 0,00 | 0,00 |
| sistem sortir otomatis | 600.000.000,00 | 0,00 | 0,00 | 0,00 | 600.000.000,00 | 0,00 |
| kendaraan pemasaran | 0,00 | 2.000.000,00 | 240.000.000,00 | 98.000.000,00 | 0,00 | 0,00 |
| peralatan kantor | 0,00 | 12.500.000,00 | 600.000.000,00 | 237.500.000,00 | 0,00 | 0,00 |

- Sewa: awal 0,00 + nilai kini 0,00 + bunga 0,00 − bayar 0 = **0,00**; penyusutan hak guna 0,00, saldo hak guna 0,00.
- Biaya dibayar di muka: 30.000.000,00 + 240.000.000 − 22.500.000,00 = **247.500.000,00**.

### 3.9 Pool gudang E1 (K-230 sampai K-235)
| Pool | Dasar | Mengikuti kegiatan | Variabel | Tetap | Tetap terserap | barang konsumen cepat laku | elektronik dan rumah tangga | fashion dan perlengkapan |
|---|---|---|---|---|---|---|---|---|
| upah tidak langsung | 61.827.292,80 | 0,00 | 12.365.458,56 | 49.461.834,24 | 49.461.834,24 | 40.577.480,98 | 8.075.816,25 | 13.173.995,57 |
| gaji staf gudang dan toko | 143.804.160,00 | 0,00 | 0,00 | 143.804.160,00 | 143.804.160,00 | 94.379.202,19 | 18.783.548,81 | 30.641.409,00 |
| penyusutan gudang toko dan armada | 74.250.000,00 | 0,00 | 0,00 | 74.250.000,00 | 74.250.000,00 | 52.244.159,75 | 8.801.876,64 | 13.203.963,61 |
| listrik gudang dan toko | 60.240.000,00 | 21.914.571,45 | 30.120.000,00 | 30.120.000,00 | 30.120.000,00 | 42.386.372,84 | 7.141.078,10 | 10.712.549,06 |
| air dan utilitas gudang | 8.032.000,00 | 2.191.457,15 | 4.016.000,00 | 4.016.000,00 | 4.016.000,00 | 5.651.516,38 | 952.143,75 | 1.428.339,88 |
| pemeliharaan alat angkut dan rak | 15.060.000,00 | 8.765.828,58 | 6.024.000,00 | 9.036.000,00 | 9.036.000,00 | 10.596.593,21 | 1.785.269,52 | 2.678.137,27 |
| pemeliharaan bangunan gudang dan toko | 12.048.000,00 | 0,00 | 0,00 | 12.048.000,00 | 12.048.000,00 | 4.252.235,29 | 5.315.294,12 | 2.480.470,59 |
| keamanan dan kebersihan | 35.140.000,00 | 0,00 | 0,00 | 35.140.000,00 | 35.140.000,00 | 12.402.352,94 | 15.502.941,18 | 7.234.705,88 |
| pengendalian mutu tanggal kedaluwarsa dan opname | 10.040.000,00 | 0,00 | 0,00 | 10.040.000,00 | 10.040.000,00 | 7.582.582,21 | 684.705,11 | 1.772.712,68 |
| asuransi persediaan dan gudang | 9.036.000,00 | 0,00 | 0,00 | 9.036.000,00 | 9.036.000,00 | 3.189.176,47 | 3.986.470,59 | 1.860.352,94 |

- **barang konsumen cepat laku**: alokasi 273.261.672,26 + mengikuti kegiatan 23.129.462,05 = **296.391.134,31**; upah langsung 262.331.277,53.
- **elektronik dan rumah tangga**: alokasi 71.029.144,06 + mengikuti kegiatan 3.896.754,64 = **74.925.898,70**; upah langsung 52.209.726,74.
- **fashion dan perlengkapan**: alokasi 85.186.636,48 + mengikuti kegiatan 5.845.640,49 = **91.032.276,96**; upah langsung 85.169.187,52.
- Beban kapasitas menganggur = **0,00**. Pool tunai = 182.467.857,18.

### 3.10 Pool layanan E12 (K-30 sampai K-35)
- Jam layanan 5.940,0000 ÷ jam tersedia (34 orang × 8 × 26 = 7.072,00) = 0,839932; faktor serap **1,000000**.

| Pool | Dasar | Mengikuti kegiatan | Variabel | Tetap | Tetap terserap | marketplace barang konsumen | marketplace elektronik dan rumah tangga | iklan penjual |
|---|---|---|---|---|---|---|---|---|
| upah tidak langsung | 41.218.195,20 | 0,00 | 12.365.458,56 | 28.852.736,64 | 28.852.736,64 | 25.952.196,98 | 12.490.362,18 | 2.775.636,04 |
| gaji staf layanan | 95.869.440,00 | 0,00 | 0,00 | 95.869.440,00 | 95.869.440,00 | 60.362.240,00 | 29.051.345,45 | 6.455.854,55 |
| penyusutan ruang dan peralatan layanan | 49.500.000,00 | 0,00 | 0,00 | 49.500.000,00 | 49.500.000,00 | 23.951.612,90 | 15.967.741,94 | 9.580.645,16 |
| sistem reservasi dan distribusi | 351.400.000,00 | 183.732.000,00 | 140.560.000,00 | 210.840.000,00 | 210.840.000,00 | 253.468.852,46 | 51.845.901,64 | 46.085.245,90 |
| pusat layanan pelanggan | 251.000.000,00 | 149.094.000,00 | 100.400.000,00 | 150.600.000,00 | 150.600.000,00 | 158.037.037,04 | 76.060.606,06 | 16.902.356,90 |
| biaya tetap gerbang pembayaran dan bank | 120.480.000,00 | 0,00 | 0,00 | 120.480.000,00 | 120.480.000,00 | 86.903.606,56 | 17.775.737,70 | 15.800.655,74 |
| pemeliharaan platform dan konten | 401.600.000,00 | 0,00 | 0,00 | 401.600.000,00 | 401.600.000,00 | 267.733.333,33 | 109.527.272,73 | 24.339.393,94 |
| asuransi dan jaminan usaha perjalanan | 40.160.000,00 | 0,00 | 0,00 | 40.160.000,00 | 40.160.000,00 | 28.967.868,85 | 5.925.245,90 | 5.266.885,25 |
| utilitas dan perawatan ruang layanan | 80.320.000,00 | 0,00 | 0,00 | 80.320.000,00 | 80.320.000,00 | 38.864.516,13 | 25.909.677,42 | 15.545.806,45 |

- **marketplace barang konsumen**: alokasi 944.241.264,25 + mengikuti kegiatan 226.402.000,00 = **1.170.643.264,25**; upah langsung 167.779.586,68.
- **marketplace elektronik dan rumah tangga**: alokasi 344.553.891,02 + mengikuti kegiatan 72.288.000,00 = **416.841.891,02**; upah langsung 80.749.533,69.
- **iklan penjual**: alokasi 142.752.479,93 + mengikuti kegiatan 34.136.000,00 = **176.888.479,93**; upah langsung 17.944.340,82.
- Beban kapasitas menganggur = **0,00**. Pool tunai = 1.577.786.000,00.

### 3.11 Beban pokok E12 (K-29, K-29a, K-37)
| Pos | marketplace barang konsumen | marketplace elektronik dan rumah tangga | iklan penjual |
|---|---|---|---|
| Biaya penayangan | 0,00 | 0,00 | 218.671.200,00 |
| Pihak ketiga | 0,00 | 67.770.000,00 | 0,00 |
| Biaya pembayaran | 131.516.000,00 | 173.559.375,00 | 3.500.000,00 |
| Kompensasi | 7.920.000,00 | 31.500.000,00 | 0,00 |
| Penipuan | 13.200.000,00 | 50.400.000,00 | 0,00 |
| Upah layanan | 167.779.586,68 | 80.749.533,69 | 17.944.340,82 |
| Overhead | 1.170.643.264,25 | 416.841.891,02 | 176.888.479,93 |
| **Biaya langsung** | 1.491.058.850,92 | 820.820.799,72 | 417.004.020,75 |

### 3.12 Laba rugi (K-243, K-44, K-45, K-100, K-83)
- **Pendapatan bersih** = 4.043.411.942,40 + 1.326.425.112,16 + 2.381.360.000,00 + 2.436.300.000,00 + 960.000.000,00 + jasa 72.000.000,00 − internal 115.200.000,00 = **11.104.297.054,56**.
- **Beban pokok E1** = barang 4.277.392.773,68 + gudang dan layan 862.059.501,76 + menganggur 0,00 + rusak 40.604.835,17 + susut 5.258.949,81 + penghapusan 6.171.979,52 + penurunan nilai -6.348.066,29 + klaim ditolak 7.593.651,70 − insentif 11.010.000,00 − klaim rusak 27.723.445,19 + jasa 42.168.000,00 = 5.196.168.180,15.
- **Beban pokok penjualan** = 5.196.168.180,15 + E12 (2.728.883.671,39 + menganggur 0,00) − internal 115.200.000,00 = **7.809.851.851,54**.
- **Beban penjualan** = komisi 55.328.502,24 + promosi 301.200.000,00 + listing 60.000.000,00 + SDM JUAL 321.787.840,00 + penyusutan JUAL 2.000.000,00 + kerugian piutang 323.961,21 + E1 580.106.000,63 + E12 864.200.000,00 = **2.184.946.304,09**.
- **Beban umum** = tunai 298.000.000 × 1,004 = 299.192.000,00 + SDM UMUM 498.918.560,00 + penyusutan UMUM 12.500.000,00 + imbalan kerja 25.000.000 + amortisasi 22.500.000,00 = **858.110.560,00**.
- Lain-lain = 0,00 + 0 − 30.000.000 = -30.000.000,00. **Laba usaha 221.388.338,93**; EBITDA = + 138.250.000,00 = 359.638.338,93.
- Beban keuangan = 40.000.000,00 + 0,00 + sewa 0,00 + persediaan 7.233.333,33 − 9.000.000 = 38.233.333,33. **Laba sebelum pajak 183.155.005,60**.
- PPh tahun berjalan = max(0; 198.155.005,60) × 22% = 43.594.101,23; beban kini 43.594.101,23; tangguhan -2.000.000,00. **Laba bersih 141.560.904,36**; OCI 0.

### 3.13 PPN, PPh, dan modal kerja (K-80 sampai K-96)
- PPN keluaran = (4.043.411.942,40 + 1.326.425.112,16 + 2.509.760.000,00 + 2.556.900.000,00 + 871.200.000,00 + 72.000.000,00) × 11% = **1.251.766.676,00**.
- Pembelian bersih = 4.133.036.717,78 − 115.200.000,00 = 4.017.836.717,78. Dasar non-bahan = 299.192.000,00 + pool 1.760.253.857,18 + 301.200.000,00 + 60.000.000,00 + 580.106.000,63 + 80.000.000,00 = **3.080.751.857,81**.
- PPN masukan = (4.017.836.717,78 + 3.080.751.857,81 + 600.000.000 + 286.441.200,00) × 11% × 90% = **790.517.947,78**. Setoran 210.000.000,00. Saldo PPN = 210.000.000,00 + 1.251.766.676,00 − 790.517.947,78 − 210.000.000,00 = **461.248.728,22**.
- Utang PPh = 120.000.000,00 + 43.594.101,23 − 90.000.000 = **73.594.101,23**.

| Kanal | Dasar tagihan | PPN di dalam tagihan | Piutang = (dasar + PPN) × hari ÷ 31 | Cadangan |
|---|---|---|---|---|
| penjualan langsung situs dan aplikasi | 4.043.411.942,40 | 4.043.411.942,40 × 11% = 444.775.313,66 | × 2 ÷ 31 = 289.560.468,13 | 579.120,94 |
| penjualan langsung siaran langsung dan homeshop | 1.326.425.112,16 | 1.326.425.112,16 × 11% = 145.906.762,34 | × 3 ÷ 31 = 142.483.729,79 | 427.451,19 |
| marketplace barang konsumen | 7.893.600.000,00 | 2.509.760.000,00 × 0,3 × 11% = 82.822.080,00 | × 3 ÷ 31 = 771.911.814,19 | 771.911,81 |
| marketplace elektronik dan rumah tangga | 27.550.125.000,00 | 2.556.900.000,00 × 0,45 × 11% = 126.566.550,00 | × 5 ÷ 31 = 4.463.982.508,06 | 8.927.965,02 |
| iklan penjual | 261.360.000,00 | 871.200.000,00 × 0,3 × 11% = 28.749.600,00 | × 30 ÷ 31 = 280.751.225,81 | 2.807.512,26 |

- Utang usaha = 4.017.836.717,78 × 1,099 × 30 ÷ 31 = **4.273.163.760,81**; utang lain-lain = 3.080.751.857,81 × 1,099 × 30 ÷ 31 = **3.276.528.669,42**; akrual = (299.192.000,00 + 1.760.253.857,18) × 5 ÷ 31 = **332.168.686,64**.
- **Aset modal kerja** = 5.948.689.745,99 − 13.513.961,21 + 3.115.867.189,75 − 77.651.933,71 + 109.559.229,38 + 350.000.000,00 + 418.780.645,16 + 150.000.000,00 + 247.500.000,00 = **10.249.230.915,36** (piutang, cadangan, persediaan, penyisihan, piutang pemasok, uang muka pemasok E1, piutang refund, uang muka pemasok umum, dibayar di muka).
- **Liabilitas modal kerja** = 4.273.163.760,81 + 3.276.528.669,42 + 332.168.686,64 + THR 1.048.885.000,00 + gaji 238.938.240,80 + BPJS 41.620.015,48 + bonus 109.585.000,00 + imbalan kerja 925.000.000,00 + PPh 73.594.101,23 + PPN 461.248.728,22 + provisi 150.000.000,00 + pembiayaan 788.578.557,34 + E12 23.590.179.792,77 = **35.309.490.552,72**.

### 3.14 Arus kas dan neraca (K-103, K-71, K-102)
- **Operasi** = 141.560.904,36 + 138.250.000,00 + (-2.000.000,00) − 0,00 − (10.249.230.915,36 − 9.789.310.000,00) + (35.309.490.552,72 − 37.213.740.000,00) − 0 − (13.096.328.903,23 − 15.500.000.000,00) = **317.311.638,50**.
- **Investasi** = 0 − 600.000.000 = **-600.000.000,00**. **Pendanaan** = 0 − 125.000.000 − 0,00 − 0 = **-125.000.000,00**; rekening koran 0.
- **Kas akhir** = 30.000.000.000,00 + -407.688.361,50 = **29.592.311.638,50**.
- **Aset** = kas 29.592.311.638,50 + modal kerja 10.249.230.915,36 + aset tetap (10.440.000.000,00 − 4.846.750.000,00) + AdP 600.000.000,00 + hak guna 0,00 + pajak tangguhan 40.000.000 + kas dibatasi 13.096.328.903,23 = **59.171.121.457,08**.
- **Liabilitas** = 35.309.490.552,72 + 3.875.000.000,00 + 0 + 0,00 = **39.184.490.552,72**. **Ekuitas** = 15.000.000.000 + 4.986.630.904,36 + (0) = **19.986.630.904,36**. Selisih 0,00.

## 4. Februari 2027

### 4.1 Pendapatan ritel (K-201 sampai K-205)
| Produk | Kanal | Terjual = pesanan × pemenuhan | Kotor = × harga | Potongan | Promo | Retur | Neto |
|---|---|---|---|---|---|---|---|
| barang konsumen cepat laku | penjualan langsung situs dan aplikasi | 24.000 × 0,97 = 23.280,00 | × 45.000 = 1.047.600.000,00 | 31.428.000,00 | 20.323.440,00 | 9.958.485,60 | 985.890.074,40 |
| barang konsumen cepat laku | penjualan langsung siaran langsung dan homeshop | 6.500 × 0,95 = 6.175,00 | × 44.000 = 271.700.000,00 | 13.585.000,00 | 7.743.450,00 | 3.755.573,25 | 246.615.976,75 |
| elektronik dan rumah tangga | penjualan langsung situs dan aplikasi | 1.900 × 0,98 = 1.862,00 | × 850.000 = 1.582.700.000,00 | 31.654.000,00 | 15.510.460,00 | 46.066.066,20 | 1.489.469.473,80 |
| elektronik dan rumah tangga | penjualan langsung siaran langsung dan homeshop | 700 × 0,96 = 672,00 | × 830.000 = 557.760.000,00 | 22.310.400,00 | 10.708.992,00 | 20.989.624,32 | 503.750.983,68 |
| fashion dan perlengkapan | penjualan langsung situs dan aplikasi | 4.800 × 0,96 = 4.608,00 | × 180.000 = 829.440.000,00 | 66.355.200,00 | 22.892.544,00 | 59.215.380,48 | 680.976.875,52 |
| fashion dan perlengkapan | penjualan langsung siaran langsung dan homeshop | 2.400 × 0,94 = 2.256,00 | × 175.000 = 394.800.000,00 | 47.376.000,00 | 13.896.960,00 | 33.352.704,00 | 300.174.336,00 |

- Jasa pemenuhan: 5.000 × 12.000 = **60.000.000,00**; beban pokoknya 5.000 × 7.000 × 1,010024 = **35.350.840,00**.

### 4.2 Pengiriman, saluran, garansi (K-206, K-207)
- **penjualan langsung situs dan aplikasi**: unit 29.750,00; titik antar 18.593,7500; trip = max(0,0000; 0,0000) = 0,0000; jarak 0,00 km; BBM 0,00 + perawatan 0,00 + trip lain 0,00 + kurir 267.750.000,00 = **267.750.000,00**; saluran 3.156.336.423,72 × 1,5% = 47.345.046,36; beban khusus 0.
- **penjualan langsung siaran langsung dan homeshop**: unit 9.103,00; titik antar 7.002,3077; trip = max(52,5173; 34,1362) = 52,5173; jarak 3.676,21 km; BBM 5.569.592,82 + perawatan 2.227.837,13 + trip lain 2.100.692,31 + kurir 70.093.100,00 = **79.991.222,26**; saluran 1.050.541.296,43 × 2% = 21.010.825,93; beban khusus 45.000.000.
- Garansi elektronik 0,5% × pendapatan neto produk = 9.966.102,29.

### 4.3 Pembelian dan persediaan (K-214 sampai K-222)
| Unit | barang konsumen cepat laku | elektronik dan rumah tangga | fashion dan perlengkapan |
|---|---|---|---|
| Stok awal | 14.252,4194 | 2.860,9677 | 6.421,1613 |
| Susut | 28,5048 | 2,8610 | 19,2635 |
| Dihapus | 71,2621 | 2,8610 | 12,8423 |
| Target = terjual bulan berikut × hari ÷ 28 | 23.796,4286 | 4.750,0000 | 11.156,7143 |
| Kebutuhan layak | 38.936,0637 | 4.370,8362 | 11.126,5548 |
| Dibeli = kebutuhan ÷ faktor terima | 39.131,7223 | 4.383,9882 | 11.182,4671 |
| Diklaim saat terima | 195,6586 | 13,1520 | 55,9123 |
| Stok akhir | 23.796,4286 | 4.750,0000 | 11.156,7143 |
| Terjual | 29.455,0000 | 2.534,0000 | 6.864,0000 |
| Retur layak / rusak | 162,7125 / 162,7125 | 57,9180 / 24,8220 | 505,1040 / 89,1360 |

| Rupiah | barang konsumen cepat laku | elektronik dan rumah tangga | fashion dan perlengkapan |
|---|---|---|---|
| Saldo awal | 506.339.163,07 | 1.971.446.393,34 | 638.081.633,35 |
| Harga perolehan per unit | 35.900,00 | 696.000,00 | 100.000,00 |
| Pembelian = dibeli × harga perolehan | 1.404.828.829,26 | 3.051.255.757,98 | 1.118.246.713,75 |
| − Klaim saat terima | 7.024.144,15 | 9.153.767,27 | 5.591.233,57 |
| − Rabat | 23.882.090,10 | 61.025.115,16 | 13.418.960,57 |
| − Kompensasi penurunan harga | 0,00 | 0,00 | 0,00 |
| Biaya rata-rata per unit | 35.350,92 | 684.825,43 | 99.005,37 |
| Beban pokok = (terjual − retur) × rata-rata | 1.029.757.248,28 | 1.678.685.193,40 | 620.739.918,83 |
| Barang rusak dari retur | 5.752.036,42 | 16.998.736,92 | 8.824.942,81 |
| Susut | 1.007.672,25 | 1.959.263,48 | 1.907.188,38 |
| Penghapusan | 2.519.180,62 | 1.959.263,48 | 1.271.458,92 |
| **Saldo akhir** | 841.225.620,52 | 3.252.920.811,61 | 1.104.574.644,03 |
| Penyisihan | 12.618.384,31 | 65.058.416,23 | 53.019.582,91 |
| Insentif | 8.836.500,00 | 0,00 | 0,00 |
| Klaim barang rusak | 3.451.221,85 | 13.598.989,54 | 4.412.471,40 |

- **pemasok utama**: klaim 38.271.804,01 + rabat 85.165.705,62 = terhitung 123.437.509,63; ditolak 6.171.875,48; piutang = sisanya × 30 ÷ 28 = **125.641.750,87**; uang muka 250.000.000.
- **pemasok lokal**: klaim 13.796.523,78 + rabat 13.160.460,20 = terhitung 26.956.983,97; ditolak 2.695.698,40; piutang = sisanya × 20 ÷ 28 = **17.329.489,70**; uang muka 50.000.000.
- Penurunan nilai = 130.696.383,45 − 77.651.933,71 = **53.044.449,74**. Pembiayaan persediaan = 40% × saldo elektronik = **1.301.168.324,64**; bunga 788.578.557,34 × 10% ÷ 12 = 6.571.487,98.

### 4.4 Kapasitas gudang (K-210 sampai K-213, K-234)
| Aktivitas | Unit ditangani | Jam alat ÷ tersedia | Unit ÷ kapasitas | Jam orang ÷ tersedia | Utilisasi |
|---|---|---|---|---|---|
| terima | 54.698,1776 | 233,9142 ÷ 364,80 = 0,641212 | ÷ 72.960,00 = 0,749701 | 612,2966 ÷ 1.152,00 = 0,531507 | 0,749701 |
| simpan | 47.276,7913 | 50,7772 ÷ 192,00 = 0,264464 | ÷ 76.800,00 = 0,615583 | 152,3315 ÷ 768,00 = 0,198348 | 0,615583 |
| ambil dan kemas | 38.853,0000 | 507,1000 ÷ 1.382,40 = 0,366826 | ÷ 55.296,00 = 0,702637 | 2.620,5000 ÷ 6.144,00 = 0,426514 | 0,702637 |
| muat dan kirim | 38.853,0000 | 165,5480 ÷ 547,20 = 0,302537 | ÷ 60.192,00 = 0,645484 | 413,8700 ÷ 1.728,00 = 0,239508 | 0,645484 |
| retur | 1.002,4050 | 0,0000 ÷ 192,00 = 0,000000 | ÷ 2.880,00 = 0,348057 | 200,7577 ÷ 576,00 = 0,348538 | 0,348538 |

- Ruang terpakai 684,9046 ÷ 1.000 = 0,684905. Acuan 0,749701; faktor serap = min(1; acuan ÷ 0,8) = **0,937126**.

### 4.5 Marketplace dan iklan: pendapatan (K-10 sampai K-16)
| Pos | marketplace barang konsumen | marketplace elektronik dan rumah tangga | iklan penjual |
|---|---|---|---|
| NTB = unit × nilai per unit | 20.650.000.000,00 | 50.400.000.000,00 | 850.000.000,00 |
| Komisi | 1.652.000.000,00 | 2.016.000.000,00 | 0,00 |
| Biaya layanan | 350.000.000,00 | 90.000.000,00 | 0,00 |
| Penjualan iklan bruto | 0,00 | 0,00 | 850.000.000,00 |
| Refund | 413.000.000,00 | 1.512.000.000,00 | 8.500.000,00 |
| Komisi batal | 33.040.000,00 | 60.480.000,00 | 0,00 |
| Refund iklan | 0,00 | 0,00 | 8.500.000,00 |
| Poin kedaluwarsa | 4.968.000,00 | 7.668.000,00 | 0,00 |
| Pendapatan sebelum imbalan | 1.973.928.000,00 | 2.053.188.000,00 | 841.500.000,00 |
| Insentif penjual | 103.250.000,00 | 100.800.000,00 | 25.500.000,00 |
| Pengurang pendapatan | 103.250.000,00 | 100.800.000,00 | 25.500.000,00 |
| **Pendapatan neto** | 1.870.678.000,00 | 1.952.388.000,00 | 816.000.000,00 |
| Voucher pembeli | 206.500.000,00 | 252.000.000,00 | 0,00 |
| Poin diterbitkan | 61.950.000,00 | 100.800.000,00 | 0,00 |
| Beban promo | 268.450.000,00 | 352.800.000,00 | 0,00 |
| Beban khusus | 60.000.000,00 | 0,00 | 0,00 |
| Penjualan internal | 0,00 | 0,00 | 97.920.000,00 |

### 4.6 Dana penjual, tagihan, dan kewajiban (K-20 sampai K-27a, K-29c)
| Pos | marketplace barang konsumen | marketplace elektronik dan rumah tangga | iklan penjual |
|---|---|---|---|
| Nilai ditagih | 20.587.000.000,00 | 48.978.000.000,00 | 841.500.000,00 |
| Tagihan kredit | 6.176.100.000,00 | 22.040.100.000,00 | 252.450.000,00 |
| Penerimaan tunai | 14.700.000.000,00 | 27.769.500.000,00 | 595.000.000,00 |
| Refund dibayar | 289.100.000,00 | 831.600.000,00 | 0,00 |
| **Piutang refund** | 72.275.000,00 | 297.000.000,00 | 0,00 |
| Refund dikonfirmasi | 300.283.064,52 | 869.922.580,65 | 0,00 |
| Dana diterima | 14.455.000.000,00 | 27.720.000.000,00 | 0,00 |
| Komisi dipotong | 1.133.272.000,00 | 1.075.536.000,00 | 0,00 |
| Target titipan | 3.330.432.000,00 | 8.564.292.000,00 | 0,00 |
| Pencairan | 13.536.760.548,39 | 26.879.611.354,84 | 0,00 |
| **Dana titipan** | 3.330.432.000,00 | 8.564.292.000,00 | 0,00 |
| Kewajiban baru kepada penjual | 5.585.412.000,00 | 21.119.616.000,00 | 0,00 |
| Dibayar kepada penjual | 5.739.738.290,32 | 21.800.893.935,48 | 0,00 |
| **Utang kepada penjual** | 997.395.000,00 | 5.279.904.000,00 | 0,00 |
| **Kas dibatasi** | 3.258.157.000,00 | 8.267.292.000,00 | 0,00 |
| NTB iklan bulan berikut | 0,00 | 0,00 | 1.296.000.000,00 |
| Bagian yang tidak dijual kredit = NTB × (1 − porsi kredit) | 0,00 | 0,00 | 907.200.000,00 |
| **Saldo iklan prabayar** = bagian itu × hari ÷ 28 | 0,00 | 0,00 | 486.000.000,00 |
| Poin ditebus | 41.400.000,00 | 63.900.000,00 | 0,00 |
| **Liabilitas poin** | 181.182.000,00 | 284.832.000,00 | 0,00 |
| **Saldo dompet** | 708.000.000,00 | 900.000.000,00 | 0,00 |
| Pungutan dipungut | 103.250.000,00 | 252.000.000,00 | 0,00 |
| Pungutan disetor | 111.808.467,74 | 269.419.354,84 | 0,00 |
| **Utang pungutan** | 55.312.500,00 | 135.000.000,00 | 0,00 |
| **Utang biaya langsung** | 0,00 | 42.814.917,36 | 146.783.808,35 |

### 4.7 Upah dan SDM (K-50 sampai K-58)
- Tarif jam 23.100,00. Upah E1 = 2.821,2578 jam × tarif + borongan 14.358.271,61 = **79.529.325,63**. Tenaga lepas E12 = 1.152 jam × tarif = **26.611.200,00**.

| Kelompok | Dasar upah | Gaji | Harian dan borongan | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | THR dibayar | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.670.000,00 | 436.590.000,00 | 106.140.525,63 | 33.075.000,00 | 33.075.000,00 | 40.642.560,00 | 649.523.085,63 | 96.916.165,29 | 14.515.200,00 | 0,00 | 349.650.000,00 | 66.150.000,00 |
| TIDAK_LANGSUNG | 6.510.000,00 | 82.026.000,00 | 0,00 | 6.510.000,00 | 6.510.000,00 | 7.999.488,00 | 103.045.488,00 | 14.647.500,00 | 2.856.960,00 | 0,00 | 68.820.000,00 | 13.020.000,00 |
| STAF_PABRIK | 10.500.000,00 | 189.000.000,00 | 0,00 | 15.750.000,00 | 15.750.000,00 | 19.173.600,00 | 239.673.600,00 | 33.750.000,00 | 6.847.714,29 | 0,00 | 166.500.000,00 | 31.500.000,00 |
| JUAL | 11.550.000,00 | 254.100.000,00 | 0,00 | 21.175.000,00 | 21.175.000,00 | 25.337.840,00 | 321.787.840,00 | 45.375.000,00 | 9.049.228,57 | 0,00 | 223.850.000,00 | 42.350.000,00 |
| UMUM | 14.175.000,00 | 396.900.000,00 | 0,00 | 33.075.000,00 | 33.075.000,00 | 35.868.560,00 | 498.918.560,00 | 70.875.000,00 | 12.810.200,00 | 0,00 | 349.650.000,00 | 66.150.000,00 |

### 4.8 Aset tetap, sewa, biaya dibayar di muka (K-60 sampai K-65)
| Aset | Belanja modal | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|
| rak dan konveyor gudang pemenuhan | 0,00 | 37.500.000,00 | 4.800.000.000,00 | 2.325.000.000,00 | 0,00 | 0,00 |
| server dan perangkat platform | 0,00 | 75.000.000,00 | 3.600.000.000,00 | 1.950.000.000,00 | 0,00 | 0,00 |
| van pengiriman | 0,00 | 11.250.000,00 | 1.200.000.000,00 | 360.000.000,00 | 0,00 | 0,00 |
| sistem sortir otomatis | 900.000.000,00 | 14.583.333,33 | 1.500.000.000,00 | 14.583.333,33 | 0,00 | 0,00 |
| kendaraan pemasaran | 0,00 | 2.000.000,00 | 240.000.000,00 | 100.000.000,00 | 0,00 | 0,00 |
| peralatan kantor | 0,00 | 12.500.000,00 | 600.000.000,00 | 250.000.000,00 | 0,00 | 0,00 |

- Sewa: awal 0,00 + nilai kini 2.620.113.865,80 + bunga 0,00 − bayar 85.000.000 = **2.535.113.865,80**; penyusutan hak guna 72.780.940,72, saldo hak guna 2.547.332.925,08.
- Biaya dibayar di muka: 247.500.000,00 + 0 − 22.500.000,00 = **225.000.000,00**.

### 4.9 Pool gudang E1 (K-230 sampai K-235)
| Pool | Dasar | Mengikuti kegiatan | Variabel | Tetap | Tetap terserap | barang konsumen cepat laku | elektronik dan rumah tangga | fashion dan perlengkapan |
|---|---|---|---|---|---|---|---|---|
| upah tidak langsung | 61.827.292,80 | 0,00 | 12.365.458,56 | 49.461.834,24 | 46.351.976,97 | 38.247.190,62 | 7.932.884,35 | 12.537.360,56 |
| gaji staf gudang dan toko | 143.804.160,00 | 0,00 | 0,00 | 143.804.160,00 | 134.762.634,96 | 87.781.289,17 | 18.206.796,47 | 28.774.549,32 |
| penyusutan gudang toko dan armada | 126.668.564,43 | 0,00 | 0,00 | 126.668.564,43 | 118.704.420,72 | 82.116.694,78 | 15.101.564,07 | 21.486.161,87 |
| listrik gudang dan toko | 60.601.440,00 | 19.338.713,94 | 30.300.720,00 | 30.300.720,00 | 28.395.596,26 | 40.604.616,56 | 7.467.339,25 | 10.624.360,45 |
| air dan utilitas gudang | 8.080.192,00 | 1.933.871,39 | 4.040.096,00 | 4.040.096,00 | 3.786.079,50 | 5.413.948,87 | 995.645,23 | 1.416.581,39 |
| pemeliharaan alat angkut dan rak | 15.150.360,00 | 7.735.485,57 | 6.060.144,00 | 9.090.216,00 | 8.518.678,88 | 10.085.258,34 | 1.854.716,33 | 2.638.848,21 |
| pemeliharaan bangunan gudang dan toko | 12.120.288,00 | 0,00 | 0,00 | 12.120.288,00 | 11.358.238,51 | 4.008.790,06 | 5.010.987,58 | 2.338.460,87 |
| keamanan dan kebersihan | 35.350.840,00 | 0,00 | 0,00 | 35.350.840,00 | 33.128.195,64 | 11.692.304,34 | 14.615.380,43 | 6.820.510,87 |
| pengendalian mutu tanggal kedaluwarsa dan opname | 10.100.240,00 | 0,00 | 0,00 | 10.100.240,00 | 9.465.198,75 | 7.175.698,90 | 617.322,05 | 1.672.177,80 |
| asuransi persediaan dan gudang | 9.090.216,00 | 0,00 | 0,00 | 9.090.216,00 | 8.518.678,88 | 3.006.592,55 | 3.758.240,68 | 1.753.845,65 |

- **barang konsumen cepat laku**: alokasi 290.132.384,19 + mengikuti kegiatan 20.067.044,60 = **310.199.428,79**; upah langsung 253.850.663,38.
- **elektronik dan rumah tangga**: alokasi 75.560.876,44 + mengikuti kegiatan 3.690.403,77 = **79.251.280,21**; upah langsung 52.651.395,35.
- **fashion dan perlengkapan**: alokasi 90.062.857,00 + mengikuti kegiatan 5.250.622,54 = **95.313.479,54**; upah langsung 83.211.792,65.
- Beban kapasitas menganggur = **27.037.475,60**. Pool tunai = 179.501.646,90.

### 4.10 Pool layanan E12 (K-30 sampai K-35)
- Jam layanan 4.755,0000 ÷ jam tersedia (34 orang × 8 × 24 = 6.528,00) = 0,728401; faktor serap **0,910501**.

| Pool | Dasar | Mengikuti kegiatan | Variabel | Tetap | Tetap terserap | marketplace barang konsumen | marketplace elektronik dan rumah tangga | iklan penjual |
|---|---|---|---|---|---|---|---|---|
| upah tidak langsung | 41.218.195,20 | 0,00 | 12.365.458,56 | 28.852.736,64 | 26.270.443,23 | 24.172.830,25 | 11.700.462,37 | 2.762.609,17 |
| gaji staf layanan | 95.869.440,00 | 0,00 | 0,00 | 95.869.440,00 | 87.289.213,24 | 54.613.125,00 | 26.434.588,24 | 6.241.500,00 |
| penyusutan ruang dan peralatan layanan | 84.445.709,62 | 0,00 | 0,00 | 84.445.709,62 | 76.887.896,22 | 37.203.820,75 | 24.802.547,17 | 14.881.528,30 |
| sistem reservasi dan distribusi | 353.508.400,00 | 148.473.528,00 | 141.403.360,00 | 212.105.040,00 | 193.121.833,87 | 238.946.567,05 | 49.154.722,36 | 46.423.904,46 |
| pusat layanan pelanggan | 252.506.000,00 | 120.066.603,00 | 101.002.400,00 | 151.503.600,00 | 137.944.167,05 | 149.498.640,79 | 72.362.367,31 | 17.085.558,95 |
| biaya tetap gerbang pembayaran dan bank | 121.202.880,00 | 0,00 | 0,00 | 121.202.880,00 | 110.355.333,64 | 78.825.238,31 | 16.215.477,60 | 15.314.617,73 |
| pemeliharaan platform dan konten | 404.009.600,00 | 0,00 | 0,00 | 404.009.600,00 | 367.851.112,13 | 243.840.699,33 | 100.323.030,58 | 23.687.382,22 |
| asuransi dan jaminan usaha perjalanan | 40.400.960,00 | 0,00 | 0,00 | 40.400.960,00 | 36.785.111,21 | 26.275.079,44 | 5.405.159,20 | 5.104.872,58 |
| utilitas dan perawatan ruang layanan | 80.801.920,00 | 0,00 | 0,00 | 80.801.920,00 | 73.570.222,43 | 35.598.494,72 | 23.732.329,81 | 14.239.397,89 |

- **marketplace barang konsumen**: alokasi 888.974.495,65 + mengikuti kegiatan 181.173.055,00 = **1.070.147.550,65**; upah langsung 162.551.518,80.
- **marketplace elektronik dan rumah tangga**: alokasi 330.130.684,64 + mengikuti kegiatan 58.177.382,40 = **388.308.067,04**; upah langsung 78.680.399,02.
- **iklan penjual**: alokasi 145.741.371,29 + mengikuti kegiatan 29.189.693,60 = **174.931.064,89**; upah langsung 18.577.316,43.
- Beban kapasitas menganggur = **109.116.553,24**. Pool tunai = 1.520.969.891,00.

### 4.11 Beban pokok E12 (K-29, K-29a, K-37)
| Pos | marketplace barang konsumen | marketplace elektronik dan rumah tangga | iklan penjual |
|---|---|---|---|
| Biaya penayangan | 0,00 | 0,00 | 186.985.743,12 |
| Pihak ketiga | 0,00 | 54.541.296,00 | 0,00 |
| Biaya pembayaran | 102.900.000,00 | 138.847.500,00 | 2.975.000,00 |
| Kompensasi | 6.195.000,00 | 25.200.000,00 | 0,00 |
| Penipuan | 10.325.000,00 | 40.320.000,00 | 0,00 |
| Upah layanan | 162.551.518,80 | 78.680.399,02 | 18.577.316,43 |
| Overhead | 1.070.147.550,65 | 388.308.067,04 | 174.931.064,89 |
| **Biaya langsung** | 1.352.119.069,45 | 725.897.262,06 | 383.469.124,45 |

### 4.12 Laba rugi (K-243, K-44, K-45, K-100, K-83)
- **Pendapatan bersih** = 3.156.336.423,72 + 1.050.541.296,43 + 1.870.678.000,00 + 1.952.388.000,00 + 816.000.000,00 + jasa 60.000.000,00 − internal 97.920.000,00 = **8.808.023.720,15**.
- **Beban pokok E1** = barang 3.329.182.360,52 + gudang dan layan 874.478.039,91 + menganggur 27.037.475,60 + rusak 31.575.716,15 + susut 4.874.124,10 + penghapusan 5.749.903,01 + penurunan nilai 53.044.449,74 + klaim ditolak 8.867.573,88 − insentif 8.836.500,00 − klaim rusak 21.462.682,79 + jasa 35.350.840,00 = 4.339.861.300,12.
- **Beban pokok penjualan** = 4.339.861.300,12 + E12 (2.461.485.455,95 + menganggur 109.116.553,24) − internal 97.920.000,00 = **6.812.543.309,32**.
- **Beban penjualan** = komisi 45.490.825,93 + promosi 303.007.200,00 + listing 60.000.000,00 + SDM JUAL 321.787.840,00 + penyusutan JUAL 2.000.000,00 + kerugian piutang -1.420.255,90 + E1 471.063.196,83 + E12 681.250.000,00 = **1.883.178.806,86**.
- **Beban umum** = tunai 298.000.000 × 1,010024 = 300.987.152,00 + SDM UMUM 498.918.560,00 + penyusutan UMUM 12.500.000,00 + imbalan kerja 25.000.000 + amortisasi 22.500.000,00 = **859.905.712,00**.
- Lain-lain = 0,00 + 5.000.000 − 25.000.000 = -20.000.000,00. **Laba usaha -767.604.108,02**; EBITDA = + 225.614.274,05 = -541.989.833,98.
- Beban keuangan = 38.750.000,00 + 0,00 + sewa 0,00 + persediaan 6.571.487,98 − 8.000.000 = 37.321.487,98. **Laba sebelum pajak -804.925.596,00**.
- PPh tahun berjalan = max(0; -594.770.590,41) × 22% = 0,00; beban kini -43.594.101,23; tangguhan -2.000.000,00. **Laba bersih -759.331.494,77**; OCI 0.

### 4.13 PPN, PPh, dan modal kerja (K-80 sampai K-96)
- PPN keluaran = (3.156.336.423,72 + 1.050.541.296,43 + 1.968.960.000,00 + 2.045.520.000,00 + 740.520.000,00 + 60.000.000,00) × 11% = **992.406.549,22**.
- Pembelian bersih = 5.574.331.300,99 − 97.920.000,00 = 5.476.411.300,99. Dasar non-bahan = 300.987.152,00 + pool 1.700.471.537,90 + 303.007.200,00 + 60.000.000,00 + 471.063.196,83 + 60.000.000,00 = **2.895.529.086,74**.
- PPN masukan = (5.476.411.300,99 + 2.895.529.086,74 + 900.000.000 + 241.527.039,12) × 11% × 90% = **941.833.275,26**. Setoran 461.248.728,22. Saldo PPN = 461.248.728,22 + 992.406.549,22 − 941.833.275,26 − 461.248.728,22 = **50.573.273,96**.
- Utang PPh = 73.594.101,23 + -43.594.101,23 − 90.000.000 = **-60.000.000,00**.

| Kanal | Dasar tagihan | PPN di dalam tagihan | Piutang = (dasar + PPN) × hari ÷ 28 | Cadangan |
|---|---|---|---|---|
| penjualan langsung situs dan aplikasi | 3.156.336.423,72 | 3.156.336.423,72 × 11% = 347.197.006,61 | × 2 ÷ 28 = 250.252.387,88 | 500.504,78 |
| penjualan langsung siaran langsung dan homeshop | 1.050.541.296,43 | 1.050.541.296,43 × 11% = 115.559.542,61 | × 3 ÷ 28 = 124.939.375,61 | 374.818,13 |
| marketplace barang konsumen | 6.176.100.000,00 | 1.968.960.000,00 × 0,3 × 11% = 64.975.680,00 | × 3 ÷ 28 = 668.686.680,00 | 668.686,68 |
| marketplace elektronik dan rumah tangga | 22.040.100.000,00 | 2.045.520.000,00 × 0,45 × 11% = 101.253.240,00 | × 5 ÷ 28 = 3.953.813.078,57 | 7.907.626,16 |
| iklan penjual | 222.156.000,00 | 740.520.000,00 × 0,3 × 11% = 24.437.160,00 | × 30 ÷ 28 = 264.206.957,14 | 2.642.069,57 |

- Utang usaha = 5.476.411.300,99 × 1,099 × 30 ÷ 28 = **6.448.474.306,92**; utang lain-lain = 2.895.529.086,74 × 1,099 × 30 ÷ 28 = **3.409.485.499,63**; akrual = (300.987.152,00 + 1.700.471.537,90) × 5 ÷ 28 = **357.403.337,48**.
- **Aset modal kerja** = 5.261.898.479,21 − 12.093.705,31 + 5.198.721.076,15 − 130.696.383,45 + 142.971.240,57 + 300.000.000,00 + 369.275.000,00 + 120.000.000,00 + 225.000.000,00 = **11.475.075.707,17** (piutang, cadangan, persediaan, penyisihan, piutang pemasok, uang muka pemasok E1, piutang refund, uang muka pemasok umum, dibayar di muka).
- **Liabilitas modal kerja** = 6.448.474.306,92 + 3.409.485.499,63 + 357.403.337,48 + THR 1.158.470.000,00 + gaji 261.563.665,29 + BPJS 46.079.302,86 + bonus 219.170.000,00 + imbalan kerja 920.000.000,00 + PPh -60.000.000,00 + PPN 50.573.273,96 + provisi 175.000.000,00 + pembiayaan 1.301.168.324,64 + E12 21.111.948.225,71 = **35.399.335.936,50**.

### 4.14 Arus kas dan neraca (K-103, K-71, K-102)
- **Operasi** = -759.331.494,77 + 225.614.274,05 + (-2.000.000,00) − 0,00 − (11.475.075.707,17 − 10.249.230.915,36) + (35.399.335.936,50 − 35.309.490.552,72) − 0 − (11.525.449.000,00 − 13.096.328.903,23) = **-100.836.725,53**.
- **Investasi** = 0 − 900.000.000 = **-900.000.000,00**. **Pendanaan** = 1.200.000.000 − 125.000.000 − 85.000.000,00 − 0 = **990.000.000,00**; rekening koran 0.
- **Kas akhir** = 29.592.311.638,50 + -10.836.725,53 = **29.581.474.912,97**.
- **Aset** = kas 29.581.474.912,97 + modal kerja 11.475.075.707,17 + aset tetap (11.940.000.000,00 − 4.999.583.333,33) + AdP 0,00 + hak guna 2.547.332.925,08 + pajak tangguhan 42.000.000 + kas dibatasi 11.525.449.000,00 = **62.111.749.211,89**.
- **Liabilitas** = 35.399.335.936,50 + 4.950.000.000,00 + 0 + 2.535.113.865,80 = **42.884.449.802,29**. **Ekuitas** = 15.000.000.000 + 4.227.299.409,59 + (0) = **19.227.299.409,59**. Selisih 0,00.

## 5. Maret 2027

### 5.1 Pendapatan ritel (K-201 sampai K-205)
| Produk | Kanal | Terjual = pesanan × pemenuhan | Kotor = × harga | Potongan | Promo | Retur | Neto |
|---|---|---|---|---|---|---|---|
| barang konsumen cepat laku | penjualan langsung situs dan aplikasi | 36.000 × 0,97 = 34.920,00 | × 45.000 = 1.571.400.000,00 | 47.142.000,00 | 30.485.160,00 | 14.937.728,40 | 1.478.835.111,60 |
| barang konsumen cepat laku | penjualan langsung siaran langsung dan homeshop | 10.000 × 0,95 = 9.500,00 | × 44.000 = 418.000.000,00 | 20.900.000,00 | 11.913.000,00 | 5.777.805,00 | 379.409.195,00 |
| elektronik dan rumah tangga | penjualan langsung situs dan aplikasi | 2.800 × 0,98 = 2.744,00 | × 850.000 = 2.332.400.000,00 | 46.648.000,00 | 22.857.520,00 | 67.886.834,40 | 2.195.007.645,60 |
| elektronik dan rumah tangga | penjualan langsung siaran langsung dan homeshop | 1.100 × 0,96 = 1.056,00 | × 830.000 = 876.480.000,00 | 35.059.200,00 | 16.828.416,00 | 32.983.695,36 | 791.608.688,64 |
| fashion dan perlengkapan | penjualan langsung situs dan aplikasi | 7.500 × 0,96 = 7.200,00 | × 185.000 = 1.332.000.000,00 | 106.560.000,00 | 36.763.200,00 | 95.094.144,00 | 1.093.582.656,00 |
| fashion dan perlengkapan | penjualan langsung siaran langsung dan homeshop | 3.800 × 0,94 = 3.572,00 | × 180.000 = 642.960.000,00 | 77.155.200,00 | 22.632.192,00 | 54.317.260,80 | 488.855.347,20 |

- Jasa pemenuhan: 7.000 × 12.000 = **84.000.000,00**; beban pokoknya 7.000 × 7.000 × 1,01507412 = **49.738.631,88**.

### 5.2 Pengiriman, saluran, garansi (K-206, K-207)
- **penjualan langsung situs dan aplikasi**: unit 44.864,00; titik antar 28.040,0000; trip = max(0,0000; 0,0000) = 0,0000; jarak 0,00 km; BBM 0,00 + perawatan 0,00 + trip lain 0,00 + kurir 403.776.000,00 = **403.776.000,00**; saluran 4.767.425.413,20 × 1,5% = 71.511.381,20; beban khusus 0.
- **penjualan langsung siaran langsung dan homeshop**: unit 14.128,00; titik antar 10.867,6923; trip = max(81,5077; 52,9800) = 81,5077; jarak 5.705,54 km; BBM 8.687.316,65 + perawatan 3.474.926,66 + trip lain 3.260.307,69 + kurir 108.785.600,00 = **124.208.151,00**; saluran 1.659.873.230,84 × 2% = 33.197.464,62; beban khusus 45.000.000.
- Garansi elektronik 0,5% × pendapatan neto produk = 14.933.081,67.

### 5.3 Pembelian dan persediaan (K-214 sampai K-222)
| Unit | barang konsumen cepat laku | elektronik dan rumah tangga | fashion dan perlengkapan |
|---|---|---|---|
| Stok awal | 23.796,4286 | 4.750,0000 | 11.156,7143 |
| Susut | 47,5929 | 4,7500 | 33,4701 |
| Dihapus | 118,9821 | 4,7500 | 22,3134 |
| Target = terjual bulan berikut × hari ÷ 31 | 21.493,5484 | 4.290,3226 | 10.077,0323 |
| Kebutuhan layak | 42.037,8448 | 3.262,6306 | 8.954,8815 |
| Dibeli = kebutuhan ÷ faktor terima | 42.249,0903 | 3.272,4479 | 8.999,8809 |
| Diklaim saat terima | 211,2455 | 9,8173 | 44,9994 |
| Stok akhir | 21.493,5484 | 4.290,3226 | 10.077,0323 |
| Terjual | 44.420,0000 | 3.800,0000 | 10.772,0000 |
| Retur layak / rusak | 245,8500 / 245,8500 | 87,1920 / 37,3680 | 793,2200 / 139,9800 |

| Rupiah | barang konsumen cepat laku | elektronik dan rumah tangga | fashion dan perlengkapan |
|---|---|---|---|
| Saldo awal | 841.225.620,52 | 3.252.920.811,61 | 1.104.574.644,03 |
| Harga perolehan per unit | 36.400,00 | 704.600,00 | 100.000,00 |
| Pembelian = dibeli × harga perolehan | 1.537.866.885,72 | 2.305.766.807,55 | 899.988.094,85 |
| − Klaim saat terima | 7.689.334,43 | 6.917.300,42 | 4.499.940,47 |
| − Rabat | 26.143.737,06 | 46.115.336,15 | 10.799.857,14 |
| − Kompensasi penurunan harga | 0,00 | 38.000.000,00 | 0,00 |
| Biaya rata-rata per unit | 35.623,69 | 682.379,52 | 98.911,24 |
| Beban pokok = (terjual − retur) × rata-rata | 1.564.887.933,40 | 2.508.044.970,61 | 973.167.937,17 |
| Barang rusak dari retur | 8.758.083,02 | 25.499.157,78 | 13.845.595,79 |
| Susut | 1.695.432,96 | 3.241.302,70 | 3.310.573,43 |
| Penghapusan | 4.238.582,41 | 3.241.302,70 | 2.207.048,95 |
| **Saldo akhir** | 765.679.402,96 | 2.927.628.248,78 | 996.731.785,93 |
| Penyisihan | 11.485.191,04 | 58.552.564,98 | 47.843.125,72 |
| Insentif | 13.326.000,00 | 0,00 | 0,00 |
| Klaim barang rusak | 5.254.849,81 | 20.399.326,22 | 6.922.797,89 |

- **pemasok utama**: klaim 85.990.303,29 + rabat 71.245.424,93 = terhitung 157.235.728,22; ditolak 7.861.786,41; piutang = sisanya × 30 ÷ 31 = **144.555.427,56**; uang muka 350.000.000.
- **pemasok lokal**: klaim 17.019.245,97 + rabat 11.813.505,42 = terhitung 28.832.751,38; ditolak 2.883.275,14; piutang = sisanya × 20 ÷ 31 = **16.741.597,58**; uang muka 50.000.000.
- Penurunan nilai = 117.880.881,74 − 130.696.383,45 = **-12.815.501,71**. Pembiayaan persediaan = 40% × saldo elektronik = **1.171.051.299,51**; bunga 1.301.168.324,64 × 10% ÷ 12 = 10.843.069,37.

### 5.4 Kapasitas gudang (K-210 sampai K-213, K-234)
| Aktivitas | Unit ditangani | Jam alat ÷ tersedia | Unit ÷ kapasitas | Jam orang ÷ tersedia | Utilisasi |
|---|---|---|---|---|---|
| terima | 54.521,4191 | 228,7205 ÷ 395,20 = 0,578746 | ÷ 79.040,00 = 0,689795 | 592,6634 ÷ 1.248,00 = 0,474891 | 0,689795 |
| simpan | 57.531,4396 | 61,1299 ÷ 208,00 = 0,293894 | ÷ 83.200,00 = 0,691484 | 183,3898 ÷ 832,00 = 0,220420 | 0,691484 |
| ambil dan kemas | 58.992,0000 | 770,6200 ÷ 1.497,60 = 0,514570 | ÷ 59.904,00 = 0,984776 | 3.982,9600 ÷ 6.656,00 = 0,598401 | 0,984776 |
| muat dan kirim | 58.992,0000 | 251,1680 ÷ 592,80 = 0,423698 | ÷ 65.208,00 = 0,904674 | 627,9200 ÷ 1.872,00 = 0,335427 | 0,904674 |
| retur | 1.549,4600 | 0,0000 ÷ 208,00 = 0,000000 | ÷ 3.120,00 = 0,496622 | 310,2190 ÷ 624,00 = 0,497146 | 0,497146 |

- Ruang terpakai 618,6235 ÷ 1.000 = 0,618623. Acuan 0,984776; faktor serap = min(1; acuan ÷ 0,8) = **1,000000**.

### 5.5 Marketplace dan iklan: pendapatan (K-10 sampai K-16)
| Pos | marketplace barang konsumen | marketplace elektronik dan rumah tangga | iklan penjual |
|---|---|---|---|
| NTB = unit × nilai per unit | 31.875.000.000,00 | 72.800.000.000,00 | 1.296.000.000,00 |
| Komisi | 2.550.000.000,00 | 2.912.000.000,00 | 0,00 |
| Biaya layanan | 510.000.000,00 | 130.000.000,00 | 0,00 |
| Penjualan iklan bruto | 0,00 | 0,00 | 1.296.000.000,00 |
| Refund | 637.500.000,00 | 2.184.000.000,00 | 12.960.000,00 |
| Komisi batal | 51.000.000,00 | 87.360.000,00 | 0,00 |
| Refund iklan | 0,00 | 0,00 | 12.960.000,00 |
| Poin kedaluwarsa | 5.435.460,00 | 8.544.960,00 | 0,00 |
| Pendapatan sebelum imbalan | 3.014.435.460,00 | 2.963.184.960,00 | 1.283.040.000,00 |
| Insentif penjual | 159.375.000,00 | 145.600.000,00 | 38.880.000,00 |
| Pengurang pendapatan | 159.375.000,00 | 145.600.000,00 | 38.880.000,00 |
| **Pendapatan neto** | 2.855.060.460,00 | 2.817.584.960,00 | 1.244.160.000,00 |
| Voucher pembeli | 637.500.000,00 | 364.000.000,00 | 0,00 |
| Poin diterbitkan | 95.625.000,00 | 145.600.000,00 | 0,00 |
| Beban promo | 733.125.000,00 | 509.600.000,00 | 0,00 |
| Beban khusus | 150.000.000,00 | 0,00 | 0,00 |
| Penjualan internal | 0,00 | 0,00 | 149.299.200,00 |

### 5.6 Dana penjual, tagihan, dan kewajiban (K-20 sampai K-27a, K-29c)
| Pos | marketplace barang konsumen | marketplace elektronik dan rumah tangga | iklan penjual |
|---|---|---|---|
| Nilai ditagih | 31.747.500.000,00 | 70.746.000.000,00 | 1.283.040.000,00 |
| Tagihan kredit | 9.524.250.000,00 | 31.835.700.000,00 | 384.912.000,00 |
| Penerimaan tunai | 22.669.500.000,00 | 40.111.500.000,00 | 907.200.000,00 |
| Refund dibayar | 446.250.000,00 | 1.201.200.000,00 | 0,00 |
| **Piutang refund** | 100.766.129,03 | 387.483.870,97 | 0,00 |
| Refund dikonfirmasi | 417.758.870,97 | 1.110.716.129,03 | 0,00 |
| Dana diterima | 22.312.500.000,00 | 40.040.000.000,00 | 0,00 |
| Komisi dipotong | 1.749.300.000,00 | 1.553.552.000,00 | 0,00 |
| Target titipan | 4.643.303.225,81 | 11.173.484.903,23 | 0,00 |
| Pencairan | 18.832.569.903,23 | 34.766.538.967,74 | 0,00 |
| **Dana titipan** | 4.643.303.225,81 | 11.173.484.903,23 | 0,00 |
| Kewajiban baru kepada penjual | 8.621.550.000,00 | 30.506.112.000,00 | 0,00 |
| Dibayar kepada penjual | 8.228.372.419,35 | 28.897.539.096,77 | 0,00 |
| **Utang kepada penjual** | 1.390.572.580,65 | 6.888.476.903,23 | 0,00 |
| **Kas dibatasi** | 4.542.537.096,77 | 10.786.001.032,26 | 0,00 |
| NTB iklan bulan berikut | 0,00 | 0,00 | 1.296.000.000,00 |
| Bagian yang tidak dijual kredit = NTB × (1 − porsi kredit) | 0,00 | 0,00 | 907.200.000,00 |
| **Saldo iklan prabayar** = bagian itu × hari ÷ 31 | 0,00 | 0,00 | 438.967.741,94 |
| Poin ditebus | 45.295.500,00 | 71.208.000,00 | 0,00 |
| **Liabilitas poin** | 226.076.040,00 | 350.679.040,00 | 0,00 |
| **Saldo dompet** | 987.096.774,19 | 1.174.193.548,39 | 0,00 |
| Pungutan dipungut | 159.375.000,00 | 364.000.000,00 | 0,00 |
| Pungutan disetor | 137.570.564,52 | 322.870.967,74 | 0,00 |
| **Utang pungutan** | 77.116.935,48 | 176.129.032,26 | 0,00 |
| **Utang biaya langsung** | 0,00 | 56.138.183,04 | 188.106.096,41 |

### 5.7 Upah dan SDM (K-50 sampai K-58)
- Tarif jam 23.100,00. Upah E1 = 4.293,1790 jam × tarif + borongan 14.311.872,52 = **113.484.307,42**. Tenaga lepas E12 = 1.248 jam × tarif = **28.828.800,00**.

| Kelompok | Dasar upah | Gaji | Harian dan borongan | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | THR dibayar | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.670.000,00 | 436.590.000,00 | 142.313.107,42 | 33.075.000,00 | 33.075.000,00 | 40.642.560,00 | 685.695.667,42 | 93.371.468,94 | 13.110.503,23 | 382.725.000,00 | 0,00 | 99.225.000,00 |
| TIDAK_LANGSUNG | 6.510.000,00 | 82.026.000,00 | 0,00 | 6.510.000,00 | 6.510.000,00 | 7.999.488,00 | 103.045.488,00 | 13.230.000,00 | 2.580.480,00 | 75.330.000,00 | 0,00 | 19.530.000,00 |
| STAF_PABRIK | 10.500.000,00 | 189.000.000,00 | 0,00 | 15.750.000,00 | 15.750.000,00 | 19.173.600,00 | 239.673.600,00 | 30.483.870,97 | 6.185.032,26 | 182.250.000,00 | 0,00 | 47.250.000,00 |
| JUAL | 11.550.000,00 | 254.100.000,00 | 0,00 | 21.175.000,00 | 21.175.000,00 | 25.337.840,00 | 321.787.840,00 | 40.983.870,97 | 8.173.496,77 | 245.025.000,00 | 0,00 | 63.525.000,00 |
| UMUM | 14.175.000,00 | 396.900.000,00 | 0,00 | 33.075.000,00 | 33.075.000,00 | 35.868.560,00 | 498.918.560,00 | 64.016.129,03 | 11.570.503,23 | 382.725.000,00 | 0,00 | 99.225.000,00 |

### 5.8 Aset tetap, sewa, biaya dibayar di muka (K-60 sampai K-65)
| Aset | Belanja modal | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|
| rak dan konveyor gudang pemenuhan | 0,00 | 37.500.000,00 | 4.800.000.000,00 | 2.362.500.000,00 | 0,00 | 0,00 |
| server dan perangkat platform | 0,00 | 75.000.000,00 | 3.600.000.000,00 | 2.025.000.000,00 | 0,00 | 0,00 |
| van pengiriman | 0,00 | 11.250.000,00 | 1.200.000.000,00 | 371.250.000,00 | 0,00 | 0,00 |
| sistem sortir otomatis | 0,00 | 14.583.333,33 | 1.500.000.000,00 | 29.166.666,67 | 0,00 | 0,00 |
| kendaraan pemasaran | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 10.000.000,00 |
| peralatan kantor | 0,00 | 12.500.000,00 | 600.000.000,00 | 262.500.000,00 | 0,00 | 0,00 |

- Sewa: awal 2.535.113.865,80 + nilai kini 0,00 + bunga 23.238.543,77 − bayar 85.000.000 = **2.473.352.409,57**; penyusutan hak guna 72.780.940,72, saldo hak guna 2.474.551.984,36.
- Biaya dibayar di muka: 225.000.000,00 + 0 − 22.500.000,00 = **202.500.000,00**.

### 5.9 Pool gudang E1 (K-230 sampai K-235)
| Pool | Dasar | Mengikuti kegiatan | Variabel | Tetap | Tetap terserap | barang konsumen cepat laku | elektronik dan rumah tangga | fashion dan perlengkapan |
|---|---|---|---|---|---|---|---|---|
| upah tidak langsung | 61.827.292,80 | 0,00 | 12.365.458,56 | 49.461.834,24 | 49.461.834,24 | 40.548.451,16 | 7.613.859,27 | 13.664.982,37 |
| gaji staf gudang dan toko | 143.804.160,00 | 0,00 | 0,00 | 143.804.160,00 | 143.804.160,00 | 94.311.681,70 | 17.709.082,63 | 31.783.395,67 |
| penyusutan gudang toko dan armada | 126.668.564,43 | 0,00 | 0,00 | 126.668.564,43 | 126.668.564,43 | 89.165.331,14 | 14.130.672,26 | 23.372.561,04 |
| listrik gudang dan toko | 60.904.447,20 | 26.628.204,43 | 30.452.223,60 | 30.452.223,60 | 30.452.223,60 | 42.872.240,85 | 6.794.272,80 | 11.237.933,55 |
| air dan utilitas gudang | 8.120.592,96 | 2.662.820,44 | 4.060.296,48 | 4.060.296,48 | 4.060.296,48 | 5.716.298,78 | 905.903,04 | 1.498.391,14 |
| pemeliharaan alat angkut dan rak | 15.226.111,80 | 11.982.692,00 | 6.090.444,72 | 9.135.667,08 | 9.135.667,08 | 10.718.060,21 | 1.698.568,20 | 2.809.483,39 |
| pemeliharaan bangunan gudang dan toko | 12.180.889,44 | 0,00 | 0,00 | 12.180.889,44 | 12.180.889,44 | 4.299.137,45 | 5.373.921,81 | 2.507.830,18 |
| keamanan dan kebersihan | 35.527.594,20 | 0,00 | 0,00 | 35.527.594,20 | 35.527.594,20 | 12.539.150,89 | 15.673.938,62 | 7.314.504,69 |
| pengendalian mutu tanggal kedaluwarsa dan opname | 10.150.741,20 | 0,00 | 0,00 | 10.150.741,20 | 10.150.741,20 | 7.643.340,18 | 653.865,21 | 1.853.535,80 |
| asuransi persediaan dan gudang | 9.135.667,08 | 0,00 | 0,00 | 9.135.667,08 | 9.135.667,08 | 3.224.353,09 | 4.030.441,36 | 1.880.872,63 |

- **barang konsumen cepat laku**: alokasi 311.038.045,46 + mengikuti kegiatan 29.053.653,91 = **340.091.699,37**; upah langsung 269.821.588,73.
- **elektronik dan rumah tangga**: alokasi 74.584.525,20 + mengikuti kegiatan 4.604.341,80 = **79.188.866,99**; upah langsung 50.664.909,41.
- **fashion dan perlengkapan**: alokasi 97.923.490,45 + mengikuti kegiatan 7.615.721,16 = **105.539.211,62**; upah langsung 90.930.902,32.
- Beban kapasitas menganggur = **0,00**. Pool tunai = 192.519.760,75.

### 5.10 Pool layanan E12 (K-30 sampai K-35)
- Jam layanan 6.895,0000 ÷ jam tersedia (34 orang × 8 × 26 = 7.072,00) = 0,974972; faktor serap **1,000000**.

| Pool | Dasar | Mengikuti kegiatan | Variabel | Tetap | Tetap terserap | marketplace barang konsumen | marketplace elektronik dan rumah tangga | iklan penjual |
|---|---|---|---|---|---|---|---|---|
| upah tidak langsung | 41.218.195,20 | 0,00 | 12.365.458,56 | 28.852.736,64 | 28.852.736,64 | 25.914.557,82 | 12.434.205,37 | 2.869.432,01 |
| gaji staf layanan | 95.869.440,00 | 0,00 | 0,00 | 95.869.440,00 | 95.869.440,00 | 60.274.695,05 | 28.920.730,27 | 6.674.014,68 |
| penyusutan ruang dan peralatan layanan | 84.445.709,62 | 0,00 | 0,00 | 84.445.709,62 | 84.445.709,62 | 40.860.827,24 | 27.240.551,49 | 16.344.330,89 |
| sistem reservasi dan distribusi | 355.275.942,00 | 216.210.787,56 | 142.110.376,80 | 213.165.565,20 | 213.165.565,20 | 255.198.211,86 | 52.040.419,67 | 48.037.310,47 |
| pusat layanan pelanggan | 253.768.530,00 | 188.971.273,55 | 101.507.412,00 | 152.261.118,00 | 152.261.118,00 | 159.548.452,15 | 76.553.813,26 | 17.666.264,60 |
| biaya tetap gerbang pembayaran dan bank | 121.808.894,40 | 0,00 | 0,00 | 121.808.894,40 | 121.808.894,40 | 87.496.529,78 | 17.842.429,60 | 16.469.935,02 |
| pemeliharaan platform dan konten | 406.029.648,00 | 0,00 | 0,00 | 406.029.648,00 | 406.029.648,00 | 270.333.055,46 | 110.253.481,44 | 25.443.111,10 |
| asuransi dan jaminan usaha perjalanan | 40.602.964,80 | 0,00 | 0,00 | 40.602.964,80 | 40.602.964,80 | 29.165.509,93 | 5.947.476,53 | 5.489.978,34 |
| utilitas dan perawatan ruang layanan | 81.205.929,60 | 0,00 | 0,00 | 81.205.929,60 | 81.205.929,60 | 39.293.191,74 | 26.195.461,16 | 15.717.276,70 |

- **marketplace barang konsumen**: alokasi 968.085.031,02 + mengikuti kegiatan 274.115.690,74 = **1.242.200.721,76**; upah langsung 172.443.261,39.
- **marketplace elektronik dan rumah tangga**: alokasi 357.428.568,80 + mengikuti kegiatan 88.676.875,12 = **446.105.443,92**; upah langsung 82.740.942,03.
- **iklan penjual**: alokasi 154.711.653,80 + mengikuti kegiatan 42.389.495,25 = **197.101.149,05**; upah langsung 19.094.063,55.
- Beban kapasitas menganggur = **0,00**. Pool tunai = 1.663.873.969,91.

### 5.11 Beban pokok E12 (K-29, K-29a, K-37)
| Pos | marketplace barang konsumen | marketplace elektronik dan rumah tangga | iklan penjual |
|---|---|---|---|
| Biaya penayangan | 0,00 | 0,00 | 265.299.772,00 |
| Pihak ketiga | 0,00 | 79.175.781,36 | 0,00 |
| Biaya pembayaran | 158.686.500,00 | 200.557.500,00 | 4.536.000,00 |
| Kompensasi | 9.562.500,00 | 36.400.000,00 | 0,00 |
| Penipuan | 15.937.500,00 | 58.240.000,00 | 0,00 |
| Upah layanan | 172.443.261,39 | 82.740.942,03 | 19.094.063,55 |
| Overhead | 1.242.200.721,76 | 446.105.443,92 | 197.101.149,05 |
| **Biaya langsung** | 1.598.830.483,15 | 903.219.667,31 | 486.030.984,60 |

### 5.12 Laba rugi (K-243, K-44, K-45, K-100, K-83)
- **Pendapatan bersih** = 4.767.425.413,20 + 1.659.873.230,84 + 2.855.060.460,00 + 2.817.584.960,00 + 1.244.160.000,00 + jasa 84.000.000,00 − internal 149.299.200,00 = **13.278.804.864,04**.
- **Beban pokok E1** = barang 5.046.100.841,18 + gudang dan layan 936.237.178,44 + menganggur 0,00 + rusak 48.102.836,59 + susut 8.247.309,10 + penghapusan 9.686.934,07 + penurunan nilai -12.815.501,71 + klaim ditolak 10.745.061,55 − insentif 13.326.000,00 − klaim rusak 32.576.973,93 + jasa 49.738.631,88 = 6.050.140.317,17.
- **Beban pokok penjualan** = 6.050.140.317,17 + E12 (2.988.081.135,06 + menganggur 0,00) − internal 149.299.200,00 = **8.888.922.252,23**.
- **Beban penjualan** = komisi 70.522.264,62 + promosi 304.522.236,00 + listing 90.000.000,00 + SDM JUAL 321.787.840,00 + penyusutan JUAL 0,00 + kerugian piutang 4.010.627,03 + E1 692.626.078,49 + E12 1.392.725.000,00 = **2.876.194.046,14**.
- **Beban umum** = tunai 298.000.000 × 1,01507412 = 302.492.087,76 + SDM UMUM 498.918.560,00 + penyusutan UMUM 12.500.000,00 + imbalan kerja 25.000.000 + amortisasi 22.500.000,00 = **861.410.647,76**.
- Lain-lain = 10.000.000,00 + 0 − 35.000.000 = -25.000.000,00. **Laba usaha 627.277.917,91**; EBITDA = + 223.614.274,05 = 850.892.191,96.
- Beban keuangan = 49.500.000,00 + 0,00 + sewa 23.238.543,77 + persediaan 10.843.069,37 − 9.000.000 = 74.581.613,14. **Laba sebelum pajak 552.696.304,77**.
- PPh tahun berjalan = max(0; -24.074.285,63) × 22% = 0,00; beban kini 0,00; tangguhan -3.000.000,00. **Laba bersih 555.696.304,77**; OCI -20.000.000.

### 5.13 PPN, PPh, dan modal kerja (K-80 sampai K-96)
- PPN keluaran = (4.767.425.413,20 + 1.659.873.230,84 + 3.009.000.000,00 + 2.954.640.000,00 + 1.129.075.200,00 + 84.000.000,00) × 11% = **1.496.441.522,84**.
- Pembelian bersih = 4.743.621.788,12 − 149.299.200,00 = 4.594.322.588,12. Dasar non-bahan = 302.492.087,76 + pool 1.856.393.730,66 + 304.522.236,00 + 90.000.000,00 + 692.626.078,49 + 150.000.000,00 = **3.396.034.132,91**.
- PPN masukan = (4.594.322.588,12 + 3.396.034.132,91 + 0 + 344.475.553,36) × 11% × 90% = **825.148.395,16**. Setoran 50.573.273,96. Saldo PPN = 50.573.273,96 + 1.496.441.522,84 − 825.148.395,16 − 50.573.273,96 = **671.293.127,68**.
- Utang PPh = -60.000.000,00 + 0,00 − 90.000.000 = **-150.000.000,00**.

| Kanal | Dasar tagihan | PPN di dalam tagihan | Piutang = (dasar + PPN) × hari ÷ 31 | Cadangan |
|---|---|---|---|---|
| penjualan langsung situs dan aplikasi | 4.767.425.413,20 | 4.767.425.413,20 × 11% = 524.416.795,45 | × 2 ÷ 31 = 341.409.174,75 | 682.818,35 |
| penjualan langsung siaran langsung dan homeshop | 1.659.873.230,84 | 1.659.873.230,84 × 11% = 182.586.055,39 | × 3 ÷ 31 = 178.302.511,57 | 534.907,53 |
| marketplace barang konsumen | 9.524.250.000,00 | 3.009.000.000,00 × 0,3 × 11% = 99.297.000,00 | × 3 ÷ 31 = 931.311.000,00 | 931.311,00 |
| marketplace elektronik dan rumah tangga | 31.835.700.000,00 | 2.954.640.000,00 × 0,45 × 11% = 146.254.680,00 | × 5 ÷ 31 = 5.158.379.787,10 | 10.316.759,57 |
| iklan penjual | 338.722.560,00 | 1.129.075.200,00 × 0,3 × 11% = 37.259.481,60 | × 30 ÷ 31 = 363.853.588,65 | 3.638.535,89 |

- Utang usaha = 4.594.322.588,12 × 1,099 × 30 ÷ 31 = **4.886.284.378,39**; utang lain-lain = 3.396.034.132,91 × 1,099 × 30 ÷ 31 = **3.611.846.624,58**; akrual = (302.492.087,76 + 1.856.393.730,66) × 5 ÷ 31 = **348.207.390,07**.
- **Aset modal kerja** = 6.973.256.062,06 − 16.104.332,34 + 4.690.039.437,66 − 117.880.881,74 + 161.297.025,13 + 400.000.000,00 + 488.250.000,00 + 180.000.000,00 + 202.500.000,00 = **12.961.357.310,77** (piutang, cadangan, persediaan, penyisihan, piutang pemasok, uang muka pemasok E1, piutang refund, uang muka pemasok umum, dibayar di muka).
- **Liabilitas modal kerja** = 4.886.284.378,39 + 3.611.846.624,58 + 348.207.390,07 + THR 0,00 + gaji 242.085.339,91 + BPJS 41.620.015,48 + bonus 328.755.000,00 + imbalan kerja 965.000.000,00 + PPh -150.000.000,00 + PPN 671.293.127,68 + provisi 170.000.000,00 + pembiayaan 1.171.051.299,51 + E12 27.770.341.004,61 = **40.056.484.180,24**.

### 5.14 Arus kas dan neraca (K-103, K-71, K-102)
- **Operasi** = 555.696.304,77 + 223.614.274,05 + (-3.000.000,00) − 10.000.000,00 − (12.961.357.310,77 − 11.475.075.707,17) + (40.056.484.180,24 − 35.399.335.936,50) − 20.000.000 − (15.328.538.129,03 − 11.525.449.000,00) = **114.088.089,93**.
- **Investasi** = 150.000.000 − 0 = **150.000.000,00**. **Pendanaan** = 0 − 150.000.000 − 61.761.456,23 − 1.000.000.000 = **-1.211.761.456,23**; rekening koran 0.
- **Kas akhir** = 29.581.474.912,97 + -947.673.366,30 = **28.633.801.546,67**.
- **Aset** = kas 28.633.801.546,67 + modal kerja 12.961.357.310,77 + aset tetap (11.700.000.000,00 − 5.050.416.666,67) + AdP 0,00 + hak guna 2.474.551.984,36 + pajak tangguhan 45.000.000 + kas dibatasi 15.328.538.129,03 = **66.092.832.304,17**.
- **Liabilitas** = 40.056.484.180,24 + 4.800.000.000,00 + 0 + 2.473.352.409,57 = **47.329.836.589,81**. **Ekuitas** = 15.000.000.000 + 3.782.995.714,37 + (-20.000.000) = **18.762.995.714,37**. Selisih 0,00.

## 6. Ringkasan

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Pendapatan bersih | 11.104.297.055 | 8.808.023.720 | 13.278.804.864 |
| Beban pokok penjualan | 7.809.851.852 | 6.812.543.309 | 8.888.922.252 |
| Beban penjualan | 2.184.946.304 | 1.883.178.807 | 2.876.194.046 |
| Beban umum | 858.110.560 | 859.905.712 | 861.410.648 |
| Laba usaha | 221.388.339 | -767.604.108 | 627.277.918 |
| Laba sebelum pajak | 183.155.006 | -804.925.596 | 552.696.305 |
| Laba bersih | 141.560.904 | -759.331.495 | 555.696.305 |
| Arus kas operasi | 317.311.639 | -100.836.726 | 114.088.090 |
| Arus kas investasi | -600.000.000 | -900.000.000 | 150.000.000 |
| Arus kas pendanaan | -125.000.000 | 990.000.000 | -1.211.761.456 |
| Kas akhir | 29.592.311.639 | 29.581.474.913 | 28.633.801.547 |
| Kas dibatasi | 13.096.328.903 | 11.525.449.000 | 15.328.538.129 |
| Jumlah aset | 59.171.121.457 | 62.111.749.212 | 66.092.832.304 |
| Jumlah liabilitas | 39.184.490.553 | 42.884.449.802 | 47.329.836.590 |
| Ekuitas | 19.986.630.904 | 19.227.299.410 | 18.762.995.714 |

## 7. Pemeriksaan identitas (semua harus nol)

| Bulan | Identitas | Selisih |
|---|---|---|
| awal | jumlah tb_awal | 0,000000 |
| awal | aset - liabilitas - ekuitas | 0,000000 |
| Januari | aset - liabilitas - ekuitas | 0,000000 |
| Januari | kas awal + arus kas bersih - kas akhir | 0,000000 |
| Januari | utang PPh - (pembuka + beban kini - PPh 25 - PPh 29, kumulatif) | 0,000000 |
| Januari | saldo PPN - (pembuka + keluaran - masukan - setoran, kumulatif) | 0,000000 |
| Januari | imbalan kerja, mutasi kumulatif | 0,000000 |
| Januari | provisi, mutasi kumulatif | 0,000000 |
| Januari | pinjaman, mutasi kumulatif | 0,000000 |
| Januari | saldo laba, mutasi kumulatif | 0,000000 |
| Januari | arus kas operasi tidak langsung - metode langsung | 0,000000 |
| Januari | piutang iklan - tagihan kredit neto internal x (1 + PPN) x hari (K-90) | 0,000000 |
| Januari | stok akhir - target (barang konsumen cepat laku) | 0,000000 |
| Januari | saldo Rp - stok akhir x biaya rata-rata (barang konsumen cepat laku) | 0,000000 |
| Januari | stok akhir - target (elektronik dan rumah tangga) | 0,000000 |
| Januari | saldo Rp - stok akhir x biaya rata-rata (elektronik dan rumah tangga) | 0,000000 |
| Januari | stok akhir - target (fashion dan perlengkapan) | 0,000000 |
| Januari | saldo Rp - stok akhir x biaya rata-rata (fashion dan perlengkapan) | 0,000000 |
| Januari | pool E1 habis (alokasi + menganggur - pool - bagian kegiatan) | 0,000000 |
| Januari | pool E12 habis (alokasi + menganggur - pool - bagian kegiatan) | 0,000000 |
| Januari | upah langsung E1 + E12 - SDM LANGSUNG | 0,000000 |
| Januari | dana titipan - target (marketplace barang konsumen) | 0,000000 |
| Januari | kas dibatasi + piutang refund - dana titipan, tetap terhadap awal (marketplace barang konsumen) | 0,000000 |
| Januari | dana titipan - target (marketplace elektronik dan rumah tangga) | 0,000000 |
| Januari | kas dibatasi + piutang refund - dana titipan, tetap terhadap awal (marketplace elektronik dan rumah tangga) | 0,000000 |
| Januari | rabat dan klaim per pemasok - per produk | 0,000000 |
| Februari | aset - liabilitas - ekuitas | 0,000000 |
| Februari | kas awal + arus kas bersih - kas akhir | 0,000000 |
| Februari | utang PPh - (pembuka + beban kini - PPh 25 - PPh 29, kumulatif) | 0,000000 |
| Februari | saldo PPN - (pembuka + keluaran - masukan - setoran, kumulatif) | 0,000000 |
| Februari | imbalan kerja, mutasi kumulatif | 0,000000 |
| Februari | provisi, mutasi kumulatif | 0,000000 |
| Februari | pinjaman, mutasi kumulatif | 0,000000 |
| Februari | saldo laba, mutasi kumulatif | 0,000000 |
| Februari | arus kas operasi tidak langsung - metode langsung | 0,000000 |
| Februari | piutang iklan - tagihan kredit neto internal x (1 + PPN) x hari (K-90) | 0,000000 |
| Februari | stok akhir - target (barang konsumen cepat laku) | 0,000000 |
| Februari | saldo Rp - stok akhir x biaya rata-rata (barang konsumen cepat laku) | 0,000000 |
| Februari | stok akhir - target (elektronik dan rumah tangga) | 0,000000 |
| Februari | saldo Rp - stok akhir x biaya rata-rata (elektronik dan rumah tangga) | 0,000000 |
| Februari | stok akhir - target (fashion dan perlengkapan) | 0,000000 |
| Februari | saldo Rp - stok akhir x biaya rata-rata (fashion dan perlengkapan) | 0,000000 |
| Februari | pool E1 habis (alokasi + menganggur - pool - bagian kegiatan) | 0,000000 |
| Februari | pool E12 habis (alokasi + menganggur - pool - bagian kegiatan) | 0,000000 |
| Februari | upah langsung E1 + E12 - SDM LANGSUNG | 0,000000 |
| Februari | dana titipan - target (marketplace barang konsumen) | 0,000000 |
| Februari | kas dibatasi + piutang refund - dana titipan, tetap terhadap awal (marketplace barang konsumen) | 0,000000 |
| Februari | dana titipan - target (marketplace elektronik dan rumah tangga) | 0,000000 |
| Februari | kas dibatasi + piutang refund - dana titipan, tetap terhadap awal (marketplace elektronik dan rumah tangga) | 0,000000 |
| Februari | rabat dan klaim per pemasok - per produk | 0,000000 |
| Maret | aset - liabilitas - ekuitas | 0,000000 |
| Maret | kas awal + arus kas bersih - kas akhir | 0,000000 |
| Maret | utang PPh - (pembuka + beban kini - PPh 25 - PPh 29, kumulatif) | 0,000000 |
| Maret | saldo PPN - (pembuka + keluaran - masukan - setoran, kumulatif) | 0,000000 |
| Maret | imbalan kerja, mutasi kumulatif | 0,000000 |
| Maret | provisi, mutasi kumulatif | 0,000000 |
| Maret | pinjaman, mutasi kumulatif | 0,000000 |
| Maret | saldo laba, mutasi kumulatif | 0,000000 |
| Maret | arus kas operasi tidak langsung - metode langsung | 0,000000 |
| Maret | piutang iklan - tagihan kredit neto internal x (1 + PPN) x hari (K-90) | 0,000000 |
| Maret | stok akhir - target (barang konsumen cepat laku) | 0,000000 |
| Maret | saldo Rp - stok akhir x biaya rata-rata (barang konsumen cepat laku) | 0,000000 |
| Maret | stok akhir - target (elektronik dan rumah tangga) | 0,000000 |
| Maret | saldo Rp - stok akhir x biaya rata-rata (elektronik dan rumah tangga) | 0,000000 |
| Maret | stok akhir - target (fashion dan perlengkapan) | 0,000000 |
| Maret | saldo Rp - stok akhir x biaya rata-rata (fashion dan perlengkapan) | 0,000000 |
| Maret | pool E1 habis (alokasi + menganggur - pool - bagian kegiatan) | 0,000000 |
| Maret | pool E12 habis (alokasi + menganggur - pool - bagian kegiatan) | 0,000000 |
| Maret | upah langsung E1 + E12 - SDM LANGSUNG | 0,000000 |
| Maret | dana titipan - target (marketplace barang konsumen) | 0,000000 |
| Maret | kas dibatasi + piutang refund - dana titipan, tetap terhadap awal (marketplace barang konsumen) | 0,000000 |
| Maret | dana titipan - target (marketplace elektronik dan rumah tangga) | 0,000000 |
| Maret | kas dibatasi + piutang refund - dana titipan, tetap terhadap awal (marketplace elektronik dan rumah tangga) | 0,000000 |
| Maret | rabat dan klaim per pemasok - per produk | 0,000000 |

Baris `AKUN:` di `kunci.csv`: akun neraca = saldo akhir, akun laba rugi = kumulatif sejak Januari; debit positif, kredit negatif. Diuji di `tulis.py`: akun neraca berjumlah nol tiap bulan, dan akun laba rugi tanpa `IDLE` berjumlah sama dengan laba bersih kumulatif dengan tanda terbalik.
