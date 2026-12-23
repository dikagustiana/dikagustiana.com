# KUNCI OPS-44: skenario rekaan jasa pertambangan dengan armada alat sendiri (REKAAN)

Semua angka REKAAN. Dihitung dengan skrip aritmetika penyusun kunci (pecahan penuh) dari `KEBIJAKAN.md` dan `masukan/` apa adanya, tanpa melihat rumus registry atau hasil mesin. `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma = desimal, titik = ribuan. Angka di tabel sudah dibulatkan; hitungannya tidak.

## 1. Cerita bisnis

Sebuah kontraktor tambang rekaan mengerjakan tiga kontrak dengan armada sendiri (6 excavator, 36 dump truck, 6 alat bantu): kontrak pengupasan dan penambangan yang sudah berjalan sejak April 2026, kontrak hauling yang baru ditandatangani Januari 2027 dengan uang muka 10%, dan kontrak sewa alat kecil yang selesai Maret 2027. Sebagian pekerjaan memakai alat sewa pihak ketiga.

Januari: uang muka hauling 6,18 miliar masuk dan peralatan bengkel dibeli. Februari: bulan pendek, kedua engine di bawah kapasitas normal sehingga timbul beban menganggur; 4 dump truck baru dibeli 9,6 miliar, pinjaman 8 miliar cair, bonus dibayar, sewa base camp dimulai, ada pekerjaan tambah yang baru 70% disahkan, dan satu dump truck rusak. Maret: indeks harga solar naik ke 1,08 sehingga tarif naik untuk volume yang belum dikerjakan (volume yang sudah dikerjakan tetap pada nilai lamanya), kontrak sewa alat diserahterimakan dan retensinya ditagih, THR dan dividen dibayar, satu kendaraan sarana dijual.

## 2. Angka masukan dalam bahasa biasa

Tabel ini merangkum masukan yang paling menentukan; daftar lengkapnya `masukan/isian.csv` dan `masukan/saldo_awal.csv`.

| Lapis umum | Januari | Februari | Maret |
|---|---|---|---|
| Hari kalender | 31 | 28 | 31 |
| Hari kerja (K-05) | 25 | 23 | 25 |
| Indeks inflasi (K-07) | 1,004 | 1,007012 | 1,01204706 |
| Indeks upah | 1,06 | 1,06 | 1,06 |
| Indeks harga solar kontrak | 1,04 | 1,04 | 1,08 |
| Harga solar per liter | 13.500 | 13.500 | 14.200 |

| Kelas alat | Unit awal | Hari siap Jan/Feb/Mar | Jam per hari siap | Operator per unit | Solar/ban/pelumas per jam | Servis per jam | Premi asuransi per unit-tahun |
|---|---|---|---|---|---|---|---|
| excavator | 6 | 27 / 24,5 / 27,5 | 15 | 2,5 | 62 / 0 / 0,25 | 180.000 | 60.000.000 |
| dump truck | 36 | 27 / 24 / 27 | 14 | 2,2 | 30 / 0,0015 / 0,12 | 48.000 | 18.000.000 |
| alat bantu | 6 | 25 / 23 / 25,5 | 11 | 2 | 26 / 0,0004 / 0,15 | 80.000 | 30.000.000 |

| Kontrak | Item | Volume kontrak | Tarif dasar | Biaya anggaran per satuan (termasuk alat sewa) | Porsi volume Jan/Feb/Mar | Porsi alat sewa | Tarif sewa per satuan |
|---|---|---|---|---|---|---|---|
| kontrak pengupasan dan penambangan | pengupasan overburden | 10.000.000 | 28.000 | 21.000 | 4,0000% / 3,0000% / 4,4000% | 0,0000% | 0 |
| kontrak pengupasan dan penambangan | coal getting | 2.000.000 | 9.500 | 7.200 | 4,2000% / 3,2000% / 4,6000% | 10,0000% | 9.000 |
| kontrak hauling | hauling batubara | 1.500.000 | 39.000 | 31.000 | 3,5000% / 3,0000% / 4,5000% | 0,0000% | 0 |
| kontrak hauling | mobilisasi | 1 | 2.500.000.000 | 0 | 100,0000% / 0,0000% / 0,0000% | 0,0000% | 0 |
| kontrak sewa alat | pengupasan overburden | 900.000 | 29.000 | 22.500 | 7,0000% / 5,0000% / 6,0000% | 50,0000% | 24.000 |

| Kontrak | Anggaran overhead | Mobilisasi | Uang muka | Retensi | Termin Jan/Feb/Mar | Pemilik |
|---|---|---|---|---|---|---|
| kontrak pengupasan dan penambangan | 7.200.000.000 | 3.000.000.000 | 5,0000% | 5,0000% | 3,6000% / 3,6000% / 3,0000% | pemilik tambang swasta |
| kontrak hauling | 2.700.000.000 | 1.800.000.000 | 10,0000% | 5,0000% | 4,0000% / 2,8000% / 4,2000% | pemilik tambang badan usaha |
| kontrak sewa alat | 450.000.000 | 600.000.000 | 0,0000% | 5,0000% | 7,0000% / 5,0000% / 6,5000% | pemilik tambang badan usaha |

| Kelompok SDM | Orang | Gaji + tunjangan (Des 2026) | Lembur | Faktor THR | Faktor bonus |
|---|---|---|---|---|---|
| LANGSUNG | 115 | 7.200.000 | 15,0000% | 1 | 0,5 |
| TIDAK_LANGSUNG | 30 | 8.000.000 | 10,0000% | 1 | 0,5 |
| STAF_PABRIK | 22 | 12.500.000 | 0,0000% | 1 | 1 |
| JUAL | 4 | 14.000.000 | 0,0000% | 1 | 1 |
| UMUM | 14 | 14.500.000 | 0,0000% | 1 | 1 |

Neraca pembuka: aset 101.362.566.466 = liabilitas 51.242.419.421 + ekuitas 50.120.147.045; neraca saldo pembuka berjumlah nol.

## 3. Armada (E6)

### Januari

**Unit, jam, dan pemakaian (K-10 sampai K-12, K-21, K-31).**

- excavator: unit tersedia 6 × 27 hari = 162 unit-hari siap; jam operasi 431.500 ÷ 280 + 75.600 ÷ 200 = 1.919,0714; ÷ 15 jam = 127,9381 unit-hari terpakai. Unit akhir 6.
- dump truck: unit tersedia 36 × 27 hari = 972 unit-hari siap; jam operasi 431.500 ÷ 45 + 52.500 ÷ 26 = 11.608,1197; ÷ 14 jam = 829,1514 unit-hari terpakai. Unit akhir 36.
- alat bantu: unit tersedia 6 × 25 hari = 150 unit-hari siap; jam operasi 431.500 ÷ 600 = 719,1667; ÷ 11 jam = 65,3788 unit-hari terpakai. Unit akhir 6.
- Utilisasi = 1.022,4683 ÷ 1.284 = 79,6315%; faktor serap = min(1; ÷ 0,78) = 1,000000.

**Input (K-22, K-23).** Harga rata-rata = (saldo lalu + pembelian) ÷ (stok lalu + dibeli).

| Input | Stok lalu | Saldo lalu | Pemakaian | Target akhir | Dibeli | Harga beli | Pembelian | Harga rata-rata | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| solar | 90.000,00 | 1.197.000.000 | 495.642,8387 | 65.495,1292 | 471.137,9679 | 13.500 | 6.360.362.567 | 13.467,9223 | 882.083.313 |
| ban | 30,00 | 525.000.000 | 17,6998 | 14,1108 | 1,8106 | 18.000.000 | 32.591.524 | 17.528.459,6630 | 247.340.484 |
| pelumas | 2.500,00 | 110.000.000 | 1.980,6172 | 1.046,8061 | 527,4233 | 45.000 | 23.734.049 | 44.174,2153 | 46.241.838 |

**Upah harian dan premi (K-33a).** (201,9231 jam × 25.000 + premi 128.123.529) × 1,06 = 141.161.902.

**Pool (K-29 sampai K-32).** Bagian mengikuti kegiatan = (pemeliharaan 32.228.400 + utilitas 10.313.088) = 42.541.488. Menganggur = 1.829.072.746 × (1 − 1,000000) = 0.

| Pool | Jumlah dasar | Variabel | Tetap | excavator | dump truck | alat bantu |
|---|---|---|---|---|---|---|
| sdm tidak langsung | 290.280.576 | 58.056.115 | 232.224.461 | 41.346.147 | 218.307.654 | 30.626.775 |
| staf armada | 316.009.118 | 0 | 316.009.118 | 45.010.794 | 237.656.995 | 33.341.329 |
| penyusutan armada | 1.064.979.167 | 0 | 1.064.979.167 | 134.366.530 | 806.199.182 | 124.413.454 |
| asuransi armada | 99.396.000 | 0 | 99.396.000 | 12.540.617 | 75.243.701 | 11.611.682 |
| izin dan uji berkala | 30.120.000 | 0 | 30.120.000 | 3.800.187 | 22.801.121 | 3.518.692 |
| pemeliharaan pool | 60.240.000 | 24.096.000 | 36.144.000 | 7.600.374 | 45.602.243 | 7.037.383 |
| telematika | 25.100.000 | 0 | 25.100.000 | 3.166.822 | 19.000.935 | 2.932.243 |
| utilitas pool | 20.080.000 | 10.040.000 | 10.040.000 | 2.533.458 | 15.200.748 | 2.345.794 |
| rumah tangga pool | 15.060.000 | 0 | 15.060.000 | 2.145.073 | 11.325.984 | 1.588.943 |
| mengikuti kegiatan | 42.541.488 |  |  | 5.367.384 | 32.204.304 | 4.969.800 |
| **overhead per kelas** |  |  |  | 257.877.386 | 1.483.542.867 | 222.386.096 |

**Beban pokok per kelas (K-37).** Upah = biaya SDM LANGSUNG 1.363.243.534 × 0,85 × porsi operator (15 : 79,2 : 12).

| Unsur | excavator | dump truck | alat bantu | Jumlah |
|---|---|---|---|---|
| upah operator | 163.666.243 | 864.157.766 | 130.932.995 | 1.158.757.004 |
| solar | 1.634.495.028 | 4.783.919.970 | 256.864.255 | 6.675.279.254 |
| ban dan pelumas | 21.193.369 | 366.742.235 | 9.807.647 | 397.743.251 |
| servis (jam × tarif × indeks) | 346.814.589 | 559.418.503 | 57.763.467 | 963.996.558 |
| perbaikan kerusakan | 0 | 0 | 0 | 0 |
| penyusutan unit baru | 0 | 0 | 0 | 0 |
| overhead | 257.877.386 | 1.483.542.867 | 222.386.096 | 1.963.806.349 |
| **beban pokok kelas** | 2.424.046.615 | 8.057.781.340 | 677.754.459 | 11.159.582.415 |

Beban pokok armada = 11.159.582.415 + menganggur 0 = **11.159.582.415**. Overhead tunai (K-38) = 1.256.534.046. Klaim pulih 0; piutang klaim (K-27) = 0 × 1 + klaim bulan lalu 0 × 0 = 0; cek hari klaim (memo) 0 hari. Unit baru: beli 0, susut 0, nilai buku 0.

### Februari

**Unit, jam, dan pemakaian (K-10 sampai K-12, K-21, K-31).**

- excavator: unit tersedia 6 × 24,5 hari = 147 unit-hari siap; jam operasi 352.500 ÷ 280 + 57.600 ÷ 200 = 1.546,9286; ÷ 15 jam = 103,1286 unit-hari terpakai. Unit akhir 6.
- dump truck: unit tersedia 36 × 24 hari = 864 unit-hari siap; jam operasi 352.500 ÷ 45 + 45.000 ÷ 26 = 9.564,1026; ÷ 14 jam = 683,1502 unit-hari terpakai. Unit akhir 40.
- alat bantu: unit tersedia 6 × 23 hari = 138 unit-hari siap; jam operasi 352.500 ÷ 600 = 587,5000; ÷ 11 jam = 53,4091 unit-hari terpakai. Unit akhir 6.
- Utilisasi = 839,6878 ÷ 1.149 = 73,0799%; faktor serap = min(1; ÷ 0,78) = 0,936922.

**Input (K-22, K-23).** Harga rata-rata = (saldo lalu + pembelian) ÷ (stok lalu + dibeli).

| Input | Stok lalu | Saldo lalu | Pemakaian | Target akhir | Dibeli | Harga beli | Pembelian | Harga rata-rata | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| solar | 65.495,13 | 882.083.313 | 406.069,8013 | 98.089,3488 | 438.664,0209 | 13.500 | 5.921.964.282 | 13.495,8328 | 1.323.797.451 |
| ban | 14,11 | 247.340.484 | 14,5812 | 21,1845 | 21,6549 | 18.000.000 | 389.788.070 | 17.813.961,1127 | 377.380.446 |
| pelumas | 1.046,81 | 46.241.838 | 1.622,5495 | 1.567,2043 | 2.142,9477 | 45.000 | 96.432.646 | 44.728,9959 | 70.099.477 |

**Upah harian dan premi (K-33a).** (173,0769 jam × 25.000 + premi 105.004.249) × 1,06 = 115.891.042.

**Pool (K-29 sampai K-32).** Bagian mengikuti kegiatan = (pemeliharaan 28.926.420 + utilitas 9.256.454) = 38.182.874. Menganggur = 1.885.230.612 × (1 − 0,936922) = 118.917.396.

| Pool | Jumlah dasar | Variabel | Tetap | excavator | dump truck | alat bantu |
|---|---|---|---|---|---|---|
| sdm tidak langsung | 290.280.576 | 58.056.115 | 232.224.461 | 39.812.460 | 205.919.791 | 29.899.970 |
| staf armada | 316.009.118 | 0 | 316.009.118 | 42.765.335 | 221.192.784 | 32.117.639 |
| penyusutan armada | 1.120.489.453 | 0 | 1.120.489.453 | 134.309.989 | 789.413.815 | 126.086.929 |
| asuransi armada | 99.694.188 | 0 | 99.694.188 | 11.950.068 | 70.237.135 | 11.218.431 |
| izin dan uji berkala | 30.210.360 | 0 | 30.210.360 | 3.621.233 | 21.283.980 | 3.399.525 |
| pemeliharaan pool | 60.420.720 | 24.168.288 | 36.252.432 | 7.437.506 | 43.714.319 | 6.982.148 |
| telematika | 25.175.300 | 0 | 25.175.300 | 3.017.694 | 17.736.650 | 2.832.937 |
| utilitas pool | 20.140.240 | 10.070.120 | 10.070.120 | 2.495.422 | 14.666.970 | 2.342.641 |
| rumah tangga pool | 15.105.180 | 0 | 15.105.180 | 2.044.175 | 10.572.976 | 1.535.217 |
| mengikuti kegiatan | 38.182.874 |  |  | 4.885.015 | 28.711.926 | 4.585.933 |
| **overhead per kelas** |  |  |  | 252.338.897 | 1.423.450.347 | 221.001.370 |

**Beban pokok per kelas (K-37).** Upah = biaya SDM LANGSUNG 1.337.972.674 × 0,85 × porsi operator (15 : 79,2 : 12).

| Unsur | excavator | dump truck | alat bantu | Jumlah |
|---|---|---|---|---|
| upah operator | 160.632.313 | 848.138.611 | 128.505.850 | 1.137.276.773 |
| solar | 1.320.267.131 | 3.949.711.190 | 210.271.823 | 5.480.250.144 |
| ban dan pelumas | 17.298.140 | 306.896.951 | 8.128.024 | 332.323.115 |
| servis (jam × tarif × indeks) | 280.399.614 | 462.295.970 | 47.329.564 | 790.025.149 |
| perbaikan kerusakan | 0 | 160.000.000 | 0 | 160.000.000 |
| penyusutan unit baru | 0 | 160.000.000 | 0 | 160.000.000 |
| overhead | 252.338.897 | 1.423.450.347 | 221.001.370 | 1.896.790.614 |
| **beban pokok kelas** | 2.030.936.095 | 7.310.493.070 | 615.236.631 | 9.956.665.796 |

Beban pokok armada = 9.956.665.796 + menganggur 118.917.396 = **10.075.583.191**. Overhead tunai (K-38) = 1.238.954.011. Klaim pulih 96.000.000; piutang klaim (K-27) = 96.000.000 × 1 + klaim bulan lalu 0 × 1 = 96.000.000; cek hari klaim (memo) -1 hari. Unit baru: beli 9.600.000.000, susut 160.000.000, nilai buku 9.440.000.000.

### Maret

**Unit, jam, dan pemakaian (K-10 sampai K-12, K-21, K-31).**

- excavator: unit tersedia 6 × 27,5 hari = 165 unit-hari siap; jam operasi 467.000 ÷ 280 + 82.800 ÷ 200 = 2.081,8571; ÷ 15 jam = 138,7905 unit-hari terpakai. Unit akhir 6.
- dump truck: unit tersedia 40 × 27 hari = 1.080 unit-hari siap; jam operasi 467.000 ÷ 45 + 67.500 ÷ 26 = 12.973,9316; ÷ 14 jam = 926,7094 unit-hari terpakai. Unit akhir 40.
- alat bantu: unit tersedia 6 × 25,5 hari = 153 unit-hari siap; jam operasi 467.000 ÷ 600 = 778,3333; ÷ 11 jam = 70,7576 unit-hari terpakai. Unit akhir 5.
- Utilisasi = 1.136,2575 ÷ 1.398 = 81,2774%; faktor serap = min(1; ÷ 0,78) = 1,000000.

**Input (K-22, K-23).** Harga rata-rata = (saldo lalu + pembelian) ÷ (stok lalu + dibeli).

| Input | Stok lalu | Saldo lalu | Pemakaian | Target akhir | Dibeli | Harga beli | Pembelian | Harga rata-rata | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| solar | 98.089,35 | 1.323.797.451 | 549.300,3534 | 88.596,8312 | 539.807,8358 | 14.200 | 7.665.271.268 | 14.091,7203 | 1.248.481.767 |
| ban | 21,18 | 377.380.446 | 19,7722 | 19,1344 | 17,7221 | 18.000.000 | 318.998.064 | 17.898.702,4794 | 342.481.235 |
| pelumas | 1.567,20 | 70.099.477 | 2.194,0861 | 1.415,5394 | 2.042,4211 | 45.000 | 91.908.951 | 44.882,3371 | 63.532.717 |

**Upah harian dan premi (K-33a).** (259,6154 jam × 25.000 + premi 142.024.310) × 1,06 = 157.425.576.

**Pool (K-29 sampai K-32).** Bagian mengikuti kegiatan = (pemeliharaan 35.371.045 + utilitas 12.026.155) = 47.397.200. Menganggur = 1.862.281.266 × (1 − 1,000000) = 0.

| Pool | Jumlah dasar | Variabel | Tetap | excavator | dump truck | alat bantu |
|---|---|---|---|---|---|---|
| sdm tidak langsung | 290.280.576 | 58.056.115 | 232.224.461 | 38.694.696 | 222.881.451 | 28.704.429 |
| staf armada | 316.009.118 | 0 | 316.009.118 | 42.124.337 | 242.636.182 | 31.248.599 |
| penyusutan armada | 1.090.385.287 | 0 | 1.090.385.287 | 128.693.542 | 842.357.732 | 119.334.012 |
| asuransi armada | 106.264.941 | 0 | 106.264.941 | 12.542.000 | 82.093.088 | 11.629.854 |
| izin dan uji berkala | 30.361.412 | 0 | 30.361.412 | 3.583.428 | 23.455.168 | 3.322.815 |
| pemeliharaan pool | 60.722.824 | 24.289.129 | 36.433.694 | 7.166.857 | 46.910.336 | 6.645.631 |
| telematika | 25.301.177 | 0 | 25.301.177 | 2.986.190 | 19.545.973 | 2.769.013 |
| utilitas pool | 20.240.941 | 10.120.471 | 10.120.471 | 2.388.952 | 15.636.779 | 2.215.210 |
| rumah tangga pool | 15.180.706 | 0 | 15.180.706 | 2.023.604 | 11.655.956 | 1.501.146 |
| mengikuti kegiatan | 47.397.200 |  |  | 5.594.090 | 36.615.863 | 5.187.247 |
| **overhead per kelas** |  |  |  | 245.797.697 | 1.543.788.527 | 212.557.957 |

**Beban pokok per kelas (K-37).** Upah = biaya SDM LANGSUNG 1.379.507.208 × 0,85 × porsi operator (15 : 88 : 12).

| Unsur | excavator | dump truck | alat bantu | Jumlah |
|---|---|---|---|---|
| upah operator | 152.945.364 | 897.279.471 | 122.356.292 | 1.172.581.127 |
| solar | 1.855.268.630 | 5.594.445.487 | 290.872.836 | 7.740.586.953 |
| ban dan pelumas | 23.359.654 | 418.200.858 | 10.812.476 | 452.372.987 |
| servis (jam × tarif × indeks) | 379.248.732 | 630.251.009 | 63.016.797 | 1.072.516.538 |
| perbaikan kerusakan | 220.000.000 | 0 | 0 | 220.000.000 |
| penyusutan unit baru | 0 | 160.000.000 | 0 | 160.000.000 |
| overhead | 245.797.697 | 1.543.788.527 | 212.557.957 | 2.002.144.181 |
| **beban pokok kelas** | 2.876.620.077 | 9.243.965.352 | 699.616.357 | 12.820.201.786 |

Beban pokok armada = 12.820.201.786 + menganggur 0 = **12.820.201.786**. Overhead tunai (K-38) = 1.597.985.738. Klaim pulih 110.000.000; piutang klaim (K-27) = 110.000.000 × 1 + klaim bulan lalu 96.000.000 × 1 = 206.000.000; cek hari klaim (memo) -1 hari. Unit baru: beli 0, susut 160.000.000, nilai buku 9.280.000.000.

## 4. Kontrak (E7)

### Januari

**kontrak pengupasan dan penambangan**

- Nilai kontrak awal (K-111, seluruh volume) = 10.000.000 × 28.336 + 2.000.000 × 9.595 = 302.550.000.000.
- Nilai kontrak efektif = 302.550.000.000 + 0 = 302.550.000.000.
- Nilai terpasang (K-113) = 400.000 × 21.000 + 84.000 × 7.200 = 9.004.800.000; kumulatif 80.928.000.000 + 9.004.800.000 = 89.932.800.000; ÷ 224.400.000.000 = progres fisik 40,0770%.
- Biaya kontrak (K-134) = upah 182.345.165 (jam orang 1.902,40 dari 2.133,40) + alat sewa 75.600.000 + overhead 424.275.314 + mobilisasi 120.385.027 = 802.605.506.
- Biaya armada dibagikan (K-142) = 11.159.582.415 × 9.004.800.000 ÷ 12.049.800.000 = 8.339.541.547.
- Biaya kumulatif = 83.355.840.000 + 802.605.506 + 8.339.541.547 = 92.497.987.053; EAC (K-114) = 92.497.987.053 + sisa langsung 137.156.544.000 + sisa overhead 4.314.455.615 = 233.968.986.668; penyelesaian 39,5343%.
- Pendapatan (K-115) = 302.550.000.000 × 39,5343% − 107.636.527.471 = **11.974.479.019**.
- Termin (K-119) = 302.550.000.000 × 3,6000% = 10.891.800.000; uang muka diterima 0, dilunasi 544.590.000, saldo 9.362.538.418; retensi ditahan 544.590.000, ditagih 0, saldo 5.764.961.582.
- Dasar piutang = 10.891.800.000 − 544.590.000 − 544.590.000 + 0 = 9.802.620.000; dasar PPN = 0 + 10.891.800.000 − 544.590.000 = 10.347.210.000.
- Posisi neto (K-119a) = 3.229.095.824 + 11.974.479.019 − 10.891.800.000 = 4.311.774.843: aset kontrak 4.311.774.843, liabilitas kontrak 0. Beban pemeliharaan 0; kerugian kontrak 0.

**kontrak hauling**

- Nilai kontrak awal (K-111, seluruh volume) = 1.500.000 × 39.546 + 1 × 2.500.000.000 = 61.819.000.000.
- Nilai kontrak efektif = 61.819.000.000 + 0 = 61.819.000.000.
- Nilai terpasang (K-113) = 52.500 × 31.000 + 1 × 0 = 1.627.500.000; kumulatif 0 + 1.627.500.000 = 1.627.500.000; ÷ 46.500.000.000 = progres fisik 3,5000%.
- Biaya kontrak (K-134) = upah 10.064.257 (jam orang 105,00 dari 2.133,40) + alat sewa 0 + overhead 46.279.713 + mobilisasi 63.000.000 = 119.343.970.
- Biaya armada dibagikan (K-142) = 11.159.582.415 × 1.627.500.000 ÷ 12.049.800.000 = 1.507.263.223.
- Biaya kumulatif = 0 + 119.343.970 + 1.507.263.223 = 1.626.607.193; EAC (K-114) = 1.626.607.193 + sisa langsung 44.872.500.000 + sisa overhead 2.605.500.000 = 49.104.607.193; penyelesaian 3,3125%.
- Pendapatan (K-115) = 61.819.000.000 × 3,3125% − 0 = **2.047.775.877**.
- Termin (K-119) = 61.819.000.000 × 4,0000% = 2.472.760.000; uang muka diterima 6.181.900.000, dilunasi 247.276.000, saldo 5.934.624.000; retensi ditahan 123.638.000, ditagih 0, saldo 123.638.000.
- Dasar piutang = 2.472.760.000 − 247.276.000 − 123.638.000 + 0 = 2.101.846.000; dasar PPN = 6.181.900.000 + 2.472.760.000 − 247.276.000 = 8.407.384.000.
- Posisi neto (K-119a) = 0 + 2.047.775.877 − 2.472.760.000 = -424.984.123: aset kontrak 0, liabilitas kontrak 424.984.123. Beban pemeliharaan 0; kerugian kontrak 0.

**kontrak sewa alat**

- Nilai kontrak awal (K-111, seluruh volume) = 900.000 × 29.348 = 26.413.200.000.
- Nilai kontrak efektif = 26.413.200.000 + 0 = 26.413.200.000.
- Nilai terpasang (K-113) = 63.000 × 22.500 = 1.417.500.000; kumulatif 16.605.000.000 + 1.417.500.000 = 18.022.500.000; ÷ 20.250.000.000 = progres fisik 89,0000%.
- Biaya kontrak (K-134) = upah 12.077.108 (jam orang 126,00 dari 2.133,40) + alat sewa 756.000.000 + overhead 50.093.971 + mobilisasi 42.000.000 = 860.171.080.
- Biaya armada dibagikan (K-142) = 11.159.582.415 × 1.417.500.000 ÷ 12.049.800.000 = 1.312.777.646.
- Biaya kumulatif = 16.771.050.000 + 860.171.080 + 1.312.777.646 = 18.943.998.725; EAC (K-114) = 18.943.998.725 + sisa langsung 2.227.500.000 + sisa overhead 49.500.000 = 21.220.998.725; penyelesaian 89,2701%.
- Pendapatan (K-115) = 26.413.200.000 × 89,2701% − 21.611.748.903 = **1.967.331.121**.
- Termin (K-119) = 26.413.200.000 × 7,0000% = 1.848.924.000; uang muka diterima 0, dilunasi 0, saldo 0; retensi ditahan 92.446.200, ditagih 0, saldo 1.162.227.771.
- Dasar piutang = 1.848.924.000 − 0 − 92.446.200 + 0 = 1.756.477.800; dasar PPN = 0 + 1.848.924.000 − 0 = 1.848.924.000.
- Posisi neto (K-119a) = 216.117.489 + 1.967.331.121 − 1.848.924.000 = 334.524.610: aset kontrak 334.524.610, liabilitas kontrak 0. Beban pemeliharaan 9.836.656; kerugian kontrak 0.

Regu (K-125): regu survei 458,60 ÷ 600 jam = 76,4333%; regu pengawas lapangan 910,90 ÷ 1.600 jam = 56,9313%. Faktor serap = min(1; 76,4333% ÷ 0,7) = 1,000000; menganggur = 493.014.602 × (1 − 1,000000) + tenaga langsung tanpa jam orang 0 = 0.

| Pool lapangan (K-129) | Jumlah dasar | Variabel | Tetap | kontrak pengupasan dan penambangan | kontrak hauling | kontrak sewa alat |
|---|---|---|---|---|---|---|
| sdm tidak langsung lapangan | 51.225.984 | 10.245.197 | 40.980.787 | 45.679.344 | 2.521.200 | 3.025.440 |
| staf proyek | 55.766.315 | 0 | 55.766.315 | 49.728.057 | 2.744.663 | 3.293.595 |
| penyusutan lapangan | 187.937.500 | 0 | 187.937.500 | 157.101.752 | 10.086.459 | 20.749.288 |
| kantor lapangan | 90.360.000 | 0 | 90.360.000 | 63.783.529 | 15.945.882 | 10.630.588 |
| keselamatan kerja | 60.240.000 | 0 | 60.240.000 | 53.717.341 | 2.964.845 | 3.557.814 |
| pengamanan lokasi | 45.180.000 | 0 | 45.180.000 | 31.891.765 | 7.972.941 | 5.315.294 |
| survei dan uji mutu | 25.100.000 | 12.550.000 | 12.550.000 | 18.757.198 | 3.390.119 | 2.952.684 |
| mengikuti kegiatan | 4.839.200 |  |  | 3.616.328 | 653.604 | 569.268 |
| **overhead kontrak** |  |  |  | 424.275.314 | 46.279.713 | 50.093.971 |

Beban pokok kontrak (K-137) = biaya kontrak 1.782.120.556 + pemeliharaan 9.836.656 + kerugian 0 + menganggur 0 = **1.791.957.211**.

### Februari

**kontrak pengupasan dan penambangan**

- Nilai kontrak awal (K-111) = nilai bulan lalu 302.550.000.000 + 10.000.000 × (1 − 0,4) × (28.336 − 28.336) + 2.000.000 × (1 − 0,412) × (9.595 − 9.595) = 302.550.000.000.
- VO sah (K-112) = 30.000 × tarif efektif 28.336 × 0,7 = 595.056.000.
- Nilai kontrak efektif = 302.550.000.000 + 595.056.000 = 303.145.056.000.
- Nilai terpasang (K-113) = 330.000 × 21.000 + 64.000 × 7.200 = 7.390.800.000; kumulatif 89.932.800.000 + 7.390.800.000 = 97.323.600.000; ÷ 225.030.000.000 = progres fisik 43,2492%.
- Biaya kontrak (K-134) = upah 179.819.074 (jam orang 1.550,40 dari 1.730,40) + alat sewa 57.600.000 + overhead 416.627.169 + mobilisasi 98.530.863 = 752.577.105.
- Biaya armada dibagikan (K-142) = 9.956.665.796 × 7.390.800.000 ÷ 9.798.300.000 = 7.510.254.387.
- Biaya kumulatif = 92.497.987.053 + 752.577.105 + 7.510.254.387 = 100.760.818.545; EAC (K-114) = 100.760.818.545 + sisa langsung 130.260.528.000 + sisa overhead 4.086.059.992 = 235.107.406.537; penyelesaian 42,8574%.
- Pendapatan (K-115) = 303.145.056.000 × 42,8574% − 119.611.006.490 = **10.308.949.798**.
- Termin (K-119) = 303.145.056.000 × 3,6000% = 10.913.222.016; uang muka diterima 0, dilunasi 545.661.101, saldo 8.816.877.317; retensi ditahan 545.661.101, ditagih 0, saldo 6.310.622.683.
- Dasar piutang = 10.913.222.016 − 545.661.101 − 545.661.101 + 0 = 9.821.899.814; dasar PPN = 0 + 10.913.222.016 − 545.661.101 = 10.367.560.915.
- Posisi neto (K-119a) = 4.311.774.843 + 10.308.949.798 − 10.913.222.016 = 3.707.502.626: aset kontrak 3.707.502.626, liabilitas kontrak 0. Beban pemeliharaan 0; kerugian kontrak 0.

**kontrak hauling**

- Nilai kontrak awal (K-111) = nilai bulan lalu 61.819.000.000 + 1.500.000 × (1 − 0,035) × (39.546 − 39.546) + 1 × (1 − 1) × (2.500.000.000 − 2.500.000.000) = 61.819.000.000.
- Nilai kontrak efektif = 61.819.000.000 + 0 = 61.819.000.000.
- Nilai terpasang (K-113) = 45.000 × 31.000 + 0 × 0 = 1.395.000.000; kumulatif 1.627.500.000 + 1.395.000.000 = 3.022.500.000; ÷ 46.500.000.000 = progres fisik 6,5000%.
- Biaya kontrak (K-134) = upah 10.438.414 (jam orang 90,00 dari 1.730,40) + alat sewa 0 + overhead 46.115.903 + mobilisasi 54.000.000 = 110.554.317.
- Biaya armada dibagikan (K-142) = 9.956.665.796 × 1.395.000.000 ÷ 9.798.300.000 = 1.417.546.797.
- Biaya kumulatif = 1.626.607.193 + 110.554.317 + 1.417.546.797 = 3.154.708.307; EAC (K-114) = 3.154.708.307 + sisa langsung 43.477.500.000 + sisa overhead 2.524.500.000 = 49.156.708.307; penyelesaian 6,4177%.
- Pendapatan (K-115) = 61.819.000.000 × 6,4177% − 2.047.775.877 = **1.919.554.718**.
- Termin (K-119) = 61.819.000.000 × 2,8000% = 1.730.932.000; uang muka diterima 0, dilunasi 173.093.200, saldo 5.761.530.800; retensi ditahan 86.546.600, ditagih 0, saldo 210.184.600.
- Dasar piutang = 1.730.932.000 − 173.093.200 − 86.546.600 + 0 = 1.471.292.200; dasar PPN = 0 + 1.730.932.000 − 173.093.200 = 1.557.838.800.
- Posisi neto (K-119a) = -424.984.123 + 1.919.554.718 − 1.730.932.000 = -236.361.405: aset kontrak 0, liabilitas kontrak 236.361.405. Beban pemeliharaan 0; kerugian kontrak 0.

**kontrak sewa alat**

- Nilai kontrak awal (K-111) = nilai bulan lalu 26.413.200.000 + 900.000 × (1 − 0,89) × (29.348 − 29.348) = 26.413.200.000.
- Nilai kontrak efektif = 26.413.200.000 + 0 = 26.413.200.000.
- Nilai terpasang (K-113) = 45.000 × 22.500 = 1.012.500.000; kumulatif 18.022.500.000 + 1.012.500.000 = 19.035.000.000; ÷ 20.250.000.000 = progres fisik 94,0000%.
- Biaya kontrak (K-134) = upah 10.438.414 (jam orang 90,00 dari 1.730,40) + alat sewa 540.000.000 + overhead 45.062.447 + mobilisasi 30.000.000 = 625.500.860.
- Biaya armada dibagikan (K-142) = 9.956.665.796 × 1.012.500.000 ÷ 9.798.300.000 = 1.028.864.611.
- Biaya kumulatif = 18.943.998.725 + 625.500.860 + 1.028.864.611 = 20.598.364.196; EAC (K-114) = 20.598.364.196 + sisa langsung 1.215.000.000 + sisa overhead 27.000.000 = 21.840.364.196; penyelesaian 94,3133%.
- Pendapatan (K-115) = 26.413.200.000 × 94,3133% − 23.579.080.024 = **1.332.075.683**.
- Termin (K-119) = 26.413.200.000 × 5,0000% = 1.320.660.000; uang muka diterima 0, dilunasi 0, saldo 0; retensi ditahan 66.033.000, ditagih 0, saldo 1.228.260.771.
- Dasar piutang = 1.320.660.000 − 0 − 66.033.000 + 0 = 1.254.627.000; dasar PPN = 0 + 1.320.660.000 − 0 = 1.320.660.000.
- Posisi neto (K-119a) = 334.524.610 + 1.332.075.683 − 1.320.660.000 = 345.940.293: aset kontrak 345.940.293, liabilitas kontrak 0. Beban pemeliharaan 6.660.378; kerugian kontrak 0.

Regu (K-125): regu survei 369,20 ÷ 552 jam = 66,8841%; regu pengawas lapangan 734,60 ÷ 1.472 jam = 49,9049%. Faktor serap = min(1; 66,8841% ÷ 0,7) = 0,955487; menganggur = 503.435.525 × (1 − 0,955487) + tenaga langsung tanpa jam orang 0 = 22.409.656.

| Pool lapangan (K-129) | Jumlah dasar | Variabel | Tetap | kontrak pengupasan dan penambangan | kontrak hauling | kontrak sewa alat |
|---|---|---|---|---|---|---|
| sdm tidak langsung lapangan | 51.225.984 | 10.245.197 | 40.980.787 | 44.262.905 | 2.569.441 | 2.569.441 |
| staf proyek | 55.766.315 | 0 | 55.766.315 | 47.741.249 | 2.771.357 | 2.771.357 |
| penyusutan lapangan | 197.733.433 | 0 | 197.733.433 | 159.662.465 | 10.783.378 | 18.485.791 |
| kantor lapangan | 90.631.080 | 0 | 90.631.080 | 61.127.137 | 15.281.784 | 10.187.856 |
| keselamatan kerja | 60.420.720 | 0 | 60.420.720 | 51.725.860 | 3.002.662 | 3.002.662 |
| pengamanan lokasi | 45.315.540 | 0 | 45.315.540 | 30.563.568 | 7.640.892 | 5.093.928 |
| survei dan uji mutu | 25.175.300 | 12.587.650 | 12.587.650 | 18.566.935 | 3.504.475 | 2.543.571 |
| mengikuti kegiatan | 3.946.802 |  |  | 2.977.050 | 561.913 | 407.840 |
| **overhead kontrak** |  |  |  | 416.627.169 | 46.115.903 | 45.062.447 |

Beban pokok kontrak (K-137) = biaya kontrak 1.488.632.282 + pemeliharaan 6.660.378 + kerugian 0 + menganggur 22.409.656 = **1.517.702.316**.

### Maret

**kontrak pengupasan dan penambangan**

- Nilai kontrak awal (K-111) = nilai bulan lalu 302.550.000.000 + 10.000.000 × (1 − 0,43) × (28.672 − 28.336) + 2.000.000 × (1 − 0,444) × (9.690 − 9.595) = 304.570.840.000.
- Nilai kontrak efektif = 304.570.840.000 + 595.056.000 = 305.165.896.000.
- Nilai terpasang (K-113) = 440.000 × 21.000 + 92.000 × 7.200 = 9.902.400.000; kumulatif 97.323.600.000 + 9.902.400.000 = 107.226.000.000; ÷ 225.030.000.000 = progres fisik 47,6496%.
- Biaya kontrak (K-134) = upah 185.384.209 (jam orang 2.091,20 dari 2.334,20) + alat sewa 82.800.000 + overhead 433.006.240 + mobilisasi 132.014.398 = 833.204.847.
- Biaya armada dibagikan (K-142) = 12.820.201.786 × 9.902.400.000 ÷ 13.209.900.000 = 9.610.274.580.
- Biaya kumulatif = 100.760.818.545 + 833.204.847 + 9.610.274.580 = 111.204.297.972; EAC (K-114) = 111.204.297.972 + sisa langsung 120.160.080.000 + sisa overhead 3.769.225.437 = 235.133.603.408; penyelesaian 47,2941%.
- Pendapatan (K-115) = 305.165.896.000 × 47,2941% − 129.919.956.289 = **14.405.477.157**.
- Termin (K-119) = 305.165.896.000 × 3,0000% = 9.154.976.880; uang muka diterima 0, dilunasi 457.748.844, saldo 8.359.128.473; retensi ditahan 457.748.844, ditagih 0, saldo 6.768.371.527.
- Dasar piutang = 9.154.976.880 − 457.748.844 − 457.748.844 + 0 = 8.239.479.192; dasar PPN = 0 + 9.154.976.880 − 457.748.844 = 8.697.228.036.
- Posisi neto (K-119a) = 3.707.502.626 + 14.405.477.157 − 9.154.976.880 = 8.958.002.903: aset kontrak 8.958.002.903, liabilitas kontrak 0. Beban pemeliharaan 0; kerugian kontrak 0.

**kontrak hauling**

- Nilai kontrak awal (K-111) = nilai bulan lalu 61.819.000.000 + 1.500.000 × (1 − 0,065) × (40.092 − 39.546) + 1 × (1 − 1) × (2.500.000.000 − 2.500.000.000) = 62.584.765.000.
- Nilai kontrak efektif = 62.584.765.000 + 0 = 62.584.765.000.
- Nilai terpasang (K-113) = 67.500 × 31.000 + 0 × 0 = 2.092.500.000; kumulatif 3.022.500.000 + 2.092.500.000 = 5.115.000.000; ÷ 46.500.000.000 = progres fisik 11,0000%.
- Biaya kontrak (K-134) = upah 11.967.707 (jam orang 135,00 dari 2.334,20) + alat sewa 0 + overhead 50.930.955 + mobilisasi 81.000.000 = 143.898.661.
- Biaya armada dibagikan (K-142) = 12.820.201.786 × 2.092.500.000 ÷ 13.209.900.000 = 2.030.770.274.
- Biaya kumulatif = 3.154.708.307 + 143.898.661 + 2.030.770.274 = 5.329.377.241; EAC (K-114) = 5.329.377.241 + sisa langsung 41.385.000.000 + sisa overhead 2.403.000.000 = 49.117.377.241; penyelesaian 10,8503%.
- Pendapatan (K-115) = 62.584.765.000 × 10,8503% − 3.967.330.595 = **2.823.297.101**.
- Termin (K-119) = 62.584.765.000 × 4,2000% = 2.628.560.130; uang muka diterima 0, dilunasi 262.856.013, saldo 5.498.674.787; retensi ditahan 131.428.007, ditagih 0, saldo 341.612.607.
- Dasar piutang = 2.628.560.130 − 262.856.013 − 131.428.007 + 0 = 2.234.276.111; dasar PPN = 0 + 2.628.560.130 − 262.856.013 = 2.365.704.117.
- Posisi neto (K-119a) = -236.361.405 + 2.823.297.101 − 2.628.560.130 = -41.624.434: aset kontrak 0, liabilitas kontrak 41.624.434. Beban pemeliharaan 0; kerugian kontrak 0.

**kontrak sewa alat**

- Nilai kontrak awal (K-111) = nilai bulan lalu 26.413.200.000 + 900.000 × (1 − 0,94) × (29.696 − 29.348) = 26.431.992.000.
- Nilai kontrak efektif = 26.431.992.000 + 0 = 26.431.992.000.
- Nilai terpasang (K-113) = 54.000 × 22.500 = 1.215.000.000; kumulatif 19.035.000.000 + 1.215.000.000 = 20.250.000.000; ÷ 20.250.000.000 = progres fisik 100,0000%.
- Biaya kontrak (K-134) = upah 9.574.165 (jam orang 108,00 dari 2.334,20) + alat sewa 648.000.000 + overhead 43.474.007 + mobilisasi 386.000.000 = 1.087.048.172.
- Biaya armada dibagikan (K-142) = 12.820.201.786 × 1.215.000.000 ÷ 13.209.900.000 = 1.179.156.933.
- Biaya kumulatif = 20.598.364.196 + 1.087.048.172 + 1.179.156.933 = 22.864.569.302; EAC (K-114) = 22.864.569.302 + sisa langsung 0 + sisa overhead 0 = 22.864.569.302; penyelesaian 100,0000%.
- Pendapatan (K-115) = 26.431.992.000 × 100,0000% − 24.911.155.707 = **1.520.836.293**.
- Termin (K-119) = 26.431.992.000 × 6,5000% = 1.718.079.480; uang muka diterima 0, dilunasi 0, saldo 0; retensi ditahan 85.903.974, ditagih 1.314.164.745, saldo 0.
- Dasar piutang = 1.718.079.480 − 0 − 85.903.974 + 1.314.164.745 = 2.946.340.251; dasar PPN = 0 + 1.718.079.480 − 0 = 1.718.079.480.
- Posisi neto (K-119a) = 345.940.293 + 1.520.836.293 − 1.718.079.480 = 148.697.106: aset kontrak 148.697.106, liabilitas kontrak 0. Beban pemeliharaan 7.604.181; kerugian kontrak 0.

Regu (K-125): regu survei 495,80 ÷ 600 jam = 82,6333%; regu pengawas lapangan 986,70 ÷ 1.600 jam = 61,6688%. Faktor serap = min(1; 82,6333% ÷ 0,7) = 1,000000; menganggur = 499.167.800 × (1 − 1,000000) + tenaga langsung tanpa jam orang 0 = 0.

| Pool lapangan (K-129) | Jumlah dasar | Variabel | Tetap | kontrak pengupasan dan penambangan | kontrak hauling | kontrak sewa alat |
|---|---|---|---|---|---|---|
| sdm tidak langsung lapangan | 51.225.984 | 10.245.197 | 40.980.787 | 45.893.144 | 2.962.689 | 2.370.151 |
| staf proyek | 55.766.315 | 0 | 55.766.315 | 49.960.808 | 3.225.282 | 2.580.225 |
| penyusutan lapangan | 192.420.933 | 0 | 192.420.933 | 163.333.897 | 12.265.618 | 16.821.418 |
| kantor lapangan | 91.084.235 | 0 | 91.084.235 | 64.294.754 | 16.073.689 | 10.715.792 |
| keselamatan kerja | 60.722.824 | 0 | 60.722.824 | 54.401.323 | 3.511.945 | 2.809.556 |
| pengamanan lokasi | 45.542.118 | 0 | 45.542.118 | 32.147.377 | 8.036.844 | 5.357.896 |
| survei dan uji mutu | 25.301.177 | 12.650.588 | 12.650.588 | 18.966.258 | 4.007.806 | 2.327.113 |
| mengikuti kegiatan | 5.347.616 |  |  | 4.008.678 | 847.083 | 491.855 |
| **overhead kontrak** |  |  |  | 433.006.240 | 50.930.955 | 43.474.007 |

Beban pokok kontrak (K-137) = biaya kontrak 2.064.151.681 + pemeliharaan 7.604.181 + kerugian 0 + menganggur 0 = **2.071.755.862**.

## 5. Lapis umum

### SDM (K-50 sampai K-58)

| Januari | Dasar upah per orang | Gaji | Upah harian + premi | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 7.632.000 | 1.009.332.000 | 141.161.902 | 73.140.000 | 36.570.000 | 103.039.632 | 1.363.243.534 | 185.563.533 | 33.238.591 | 694.140.000 | 243.570.000 |
| TIDAK_LANGSUNG | 8.480.000 | 279.840.000 | 0 | 21.200.000 | 10.600.000 | 29.866.560 | 341.506.560 | 45.135.484 | 9.634.374 | 201.200.000 | 70.600.000 |
| STAF_PABRIK | 13.250.000 | 291.500.000 | 0 | 24.291.667 | 24.291.667 | 31.692.100 | 371.775.433 | 47.016.129 | 10.223.258 | 230.541.667 | 93.041.667 |
| JUAL | 14.840.000 | 59.360.000 | 0 | 4.946.667 | 4.946.667 | 6.127.264 | 75.380.597 | 9.574.194 | 1.976.537 | 46.946.667 | 18.946.667 |
| UMUM | 15.370.000 | 215.180.000 | 0 | 17.931.667 | 17.931.667 | 21.871.332 | 272.914.665 | 34.706.452 | 7.055.268 | 170.181.667 | 68.681.667 |

| Februari | Dasar upah per orang | Gaji | Upah harian + premi | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 7.632.000 | 1.009.332.000 | 115.891.042 | 73.140.000 | 36.570.000 | 103.039.632 | 1.337.972.674 | 200.932.686 | 36.799.869 | 767.280.000 | 0 |
| TIDAK_LANGSUNG | 8.480.000 | 279.840.000 | 0 | 21.200.000 | 10.600.000 | 29.866.560 | 341.506.560 | 49.971.429 | 10.666.629 | 222.400.000 | 0 |
| STAF_PABRIK | 13.250.000 | 291.500.000 | 0 | 24.291.667 | 24.291.667 | 31.692.100 | 371.775.433 | 52.053.571 | 11.318.607 | 254.833.333 | 0 |
| JUAL | 14.840.000 | 59.360.000 | 0 | 4.946.667 | 4.946.667 | 6.127.264 | 75.380.597 | 10.600.000 | 2.188.309 | 51.893.333 | 0 |
| UMUM | 15.370.000 | 215.180.000 | 0 | 17.931.667 | 17.931.667 | 21.871.332 | 272.914.665 | 38.425.000 | 7.811.190 | 188.113.333 | 0 |

| Maret | Dasar upah per orang | Gaji | Upah harian + premi | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 7.632.000 | 1.009.332.000 | 157.425.576 | 73.140.000 | 36.570.000 | 103.039.632 | 1.379.507.208 | 188.186.706 | 33.238.591 | 0 | 36.570.000 |
| TIDAK_LANGSUNG | 8.480.000 | 279.840.000 | 0 | 21.200.000 | 10.600.000 | 29.866.560 | 341.506.560 | 45.135.484 | 9.634.374 | 0 | 10.600.000 |
| STAF_PABRIK | 13.250.000 | 291.500.000 | 0 | 24.291.667 | 24.291.667 | 31.692.100 | 371.775.433 | 47.016.129 | 10.223.258 | 0 | 24.291.667 |
| JUAL | 14.840.000 | 59.360.000 | 0 | 4.946.667 | 4.946.667 | 6.127.264 | 75.380.597 | 9.574.194 | 1.976.537 | 0 | 4.946.667 |
| UMUM | 15.370.000 | 215.180.000 | 0 | 17.931.667 | 17.931.667 | 21.871.332 | 272.914.665 | 34.706.452 | 7.055.268 | 0 | 17.931.667 |

### Aset tetap, sewa, biaya dibayar di muka (K-60 sampai K-65)

| Januari | Harga awal | Akumulasi awal | Belanja | Penyusutan | Laba lepas | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|
| armada alat berat | 95.000.000.000 | 38.000.000.000 | 0 | 1.187.500.000 | 0 | 95.000.000.000 | 39.187.500.000 | 0 |
| bengkel dan workshop | 3.600.000.000 | 1.080.000.000 | 0 | 30.000.000 | 0 | 3.600.000.000 | 1.110.000.000 | 0 |
| peralatan bengkel baru | 0 | 0 | 750.000.000 | 0 | 0 | 0 | 0 | 750.000.000 |
| kendaraan sarana lapangan | 1.800.000.000 | 1.200.000.000 | 0 | 35.416.667 | 0 | 1.800.000.000 | 1.235.416.667 | 0 |
| kendaraan pemasaran | 240.000.000 | 96.000.000 | 0 | 2.000.000 | 0 | 240.000.000 | 98.000.000 | 0 |
| peralatan kantor | 360.000.000 | 180.000.000 | 0 | 10.000.000 | 0 | 360.000.000 | 190.000.000 | 0 |

| Februari | Harga awal | Akumulasi awal | Belanja | Penyusutan | Laba lepas | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|
| armada alat berat | 95.000.000.000 | 39.187.500.000 | 0 | 1.187.500.000 | 0 | 95.000.000.000 | 40.375.000.000 | 0 |
| bengkel dan workshop | 3.600.000.000 | 1.110.000.000 | 0 | 30.000.000 | 0 | 3.600.000.000 | 1.140.000.000 | 0 |
| peralatan bengkel baru | 0 | 0 | 0 | 11.666.667 | 0 | 750.000.000 | 11.666.667 | 0 |
| kendaraan sarana lapangan | 1.800.000.000 | 1.235.416.667 | 0 | 35.416.667 | 0 | 1.800.000.000 | 1.270.833.333 | 0 |
| kendaraan pemasaran | 240.000.000 | 98.000.000 | 0 | 2.000.000 | 0 | 240.000.000 | 100.000.000 | 0 |
| peralatan kantor | 360.000.000 | 190.000.000 | 0 | 10.000.000 | 0 | 360.000.000 | 200.000.000 | 0 |

| Maret | Harga awal | Akumulasi awal | Belanja | Penyusutan | Laba lepas | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|
| armada alat berat | 95.000.000.000 | 40.375.000.000 | 0 | 1.187.500.000 | 0 | 95.000.000.000 | 41.562.500.000 | 0 |
| bengkel dan workshop | 3.600.000.000 | 1.140.000.000 | 0 | 30.000.000 | 0 | 3.600.000.000 | 1.170.000.000 | 0 |
| peralatan bengkel baru | 750.000.000 | 11.666.667 | 0 | 11.666.667 | 0 | 750.000.000 | 23.333.333 | 0 |
| kendaraan sarana lapangan | 1.800.000.000 | 1.270.833.333 | 0 | 0 | 120.833.333 | 0 | 0 | 0 |
| kendaraan pemasaran | 240.000.000 | 100.000.000 | 0 | 2.000.000 | 0 | 240.000.000 | 102.000.000 | 0 |
| peralatan kantor | 360.000.000 | 200.000.000 | 0 | 10.000.000 | 0 | 360.000.000 | 210.000.000 | 0 |

Sewa: nilai kini 24 × 60.000.000 di muka pada 1% per bulan = 1.287.349.268.

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Bunga sewa | 0 | 0 | 12.273.493 |
| Penyusutan hak guna | 0 | 53.639.553 | 53.639.553 |
| Liabilitas sewa | 0 | 1.227.349.268 | 1.179.622.760 |
| Aset hak guna | 0 | 1.233.709.715 | 1.180.070.162 |
| Amortisasi dibayar di muka | 6.000.000 | 6.000.000 | 6.000.000 |
| Saldo dibayar di muka | 39.000.000 | 33.000.000 | 27.000.000 |

### Laba rugi (K-40 sampai K-45, K-100, K-101)

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Pendapatan bersih | 15.989.586.016 | 13.560.580.200 | 18.749.610.552 |
| Beban pokok armada | 11.159.582.415 | 10.075.583.191 | 12.820.201.786 |
| Beban pokok kontrak | 1.791.957.211 | 1.517.702.316 | 2.071.755.862 |
| Laba kotor | 3.038.046.391 | 1.967.294.692 | 3.857.652.903 |
| Promosi (10 juta × indeks) | 10.040.000 | 10.070.120 | 10.120.471 |
| SDM JUAL | 75.380.597 | 75.380.597 | 75.380.597 |
| Penyusutan JUAL | 2.000.000 | 2.000.000 | 2.000.000 |
| Kerugian piutang (cadangan akhir − lalu) | -2.247.320 | 5.022.746 | -11.934.521 |
| Tender dan jaminan (K-118) | 52.500.000 | 90.000.000 | 62.000.000 |
| **Beban penjualan** | 137.673.277 | 182.473.463 | 137.566.546 |
| Beban umum tunai (146 juta × indeks) | 146.584.000 | 147.023.752 | 147.758.871 |
| SDM UMUM | 272.914.665 | 272.914.665 | 272.914.665 |
| Penyusutan UMUM | 10.000.000 | 10.000.000 | 10.000.000 |
| Imbalan kerja | 15.000.000 | 15.000.000 | 15.000.000 |
| Amortisasi dibayar di muka | 6.000.000 | 6.000.000 | 6.000.000 |
| Biaya bersama 80 juta × 25% | 20.000.000 | 20.000.000 | 20.000.000 |
| **Beban umum** | 470.498.665 | 470.938.417 | 471.673.536 |
| Laba pelepasan aset | 0 | 0 | 120.833.333 |
| Input lain-lain | 0 | 3.000.000 | 0 |
| Beban provisi | 5.000.000 | 0 | 0 |
| Klaim yang pulih | 0 | 96.000.000 | 110.000.000 |
| **Pendapatan (beban) lain-lain** | -5.000.000 | 99.000.000 | 230.833.333 |
| **Laba usaha** | 2.424.874.448 | 1.412.882.812 | 3.479.246.154 |
| Penyusutan total | 1.264.916.667 | 1.490.222.886 | 1.454.806.219 |
| EBITDA | 3.689.791.115 | 2.903.105.698 | 4.934.052.373 |
| Bunga pinjaman (saldo lalu × 10% ÷ 12) | 250.000.000 | 239.583.333 | 295.833.333 |
| Beban keuangan bersih | 248.000.000 | 237.583.333 | 306.106.826 |
| **Laba sebelum pajak** | 2.176.874.448 | 1.175.299.479 | 3.173.139.328 |
| PPh tahun berjalan = (LSP kumulatif + koreksi) × 22% | 481.112.379 | 741.878.264 | 1.442.168.916 |
| Beban pajak kini | 481.112.379 | 260.765.885 | 700.290.652 |
| Beban pajak tangguhan | 2.000.000 | 3.000.000 | 5.000.000 |
| **Laba bersih** | 1.693.762.070 | 911.533.593 | 2.467.848.676 |
| Penghasilan komprehensif lain | 0 | 0 | -20.000.000 |

### PPN dan PPh (K-80 sampai K-84)

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| PPN keluaran = dasar × 11% | 2.266.386.980 | 1.457.066.569 | 1.405.911.280 |
| Pembelian armada | 6.416.688.140 | 6.408.184.998 | 8.076.178.284 |
| Alat sewa pihak ketiga | 831.600.000 | 597.600.000 | 730.800.000 |
| Overhead tunai kedua engine | 1.482.253.245 | 1.464.443.453 | 1.825.983.708 |
| Dasar pembelian non-bahan | 1.691.377.245 | 1.711.537.325 | 2.045.863.049 |
| Belanja modal register | 750.000.000 | 0 | 0 |
| Pembelian unit armada | 0 | 9.600.000.000 | 0 |
| PPN masukan = jumlah dasar × 11% × 0,9 | 959.276.873 | 1.813.414.910 | 1.074.431.292 |
| Setoran PPN (kurang bayar lalu) | 1.600.000.000 | 1.307.110.107 | 0 |
| Saldo PPN (bertanda) | 1.307.110.107 | -356.348.341 | -24.868.354 |
| PPh 25 | 280.000.000 | 280.000.000 | 280.000.000 |
| PPh 29 | 0 | 0 | 150.000.000 |
| Utang PPh (bertanda) | 601.112.379 | 581.878.264 | 852.168.916 |

### Modal kerja (K-90 sampai K-96)

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Piutang pemilik tambang swasta | 15.794.866.742 | 17.521.567.705 | 13.276.193.085 |
| Piutang pemilik tambang badan usaha | 8.289.173.067 | 6.483.793.526 | 11.129.969.344 |
| Cadangan kerugian | 95.552.680 | 100.575.426 | 88.640.904 |
| Persediaan input | 1.175.665.636 | 1.771.277.374 | 1.654.495.718 |
| Piutang klaim | 0 | 96.000.000 | 206.000.000 |
| Aset kontrak | 4.646.299.453 | 4.053.442.919 | 9.106.700.009 |
| Piutang retensi | 7.050.827.353 | 7.749.068.054 | 7.109.984.133 |
| Uang muka pemasok | 300.000.000 | 250.000.000 | 350.000.000 |
| Dibayar di muka | 39.000.000 | 33.000.000 | 27.000.000 |
| **Aset modal kerja** | 37.200.279.571 | 37.857.574.151 | 42.771.701.386 |
| Utang usaha | 7.708.905.160 | 8.249.311.835 | 9.366.647.549 |
| Utang lain-lain | 1.199.241.028 | 1.343.556.800 | 1.450.582.897 |
| Akrual | 315.258.822 | 345.314.401 | 382.014.693 |
| Utang THR | 1.343.010.000 | 1.484.520.000 | 0 |
| Utang bonus | 494.840.000 | 0 | 94.340.000 |
| Utang gaji | 321.995.791 | 351.982.686 | 324.618.964 |
| Utang BPJS | 62.128.028 | 68.784.603 | 62.128.028 |
| Imbalan kerja | 1.515.000.000 | 1.490.000.000 | 1.525.000.000 |
| Utang PPh | 601.112.379 | 581.878.264 | 852.168.916 |
| Saldo PPN | 1.307.110.107 | -356.348.341 | -24.868.354 |
| Provisi umum | 65.000.000 | 65.000.000 | 62.000.000 |
| Liabilitas kontrak | 424.984.123 | 236.361.405 | 41.624.434 |
| Uang muka kontrak | 15.297.162.418 | 14.578.408.117 | 13.857.803.260 |
| Provisi pemeliharaan | 117.895.401 | 124.555.779 | 132.159.960 |
| **Liabilitas modal kerja** | 30.773.643.256 | 28.563.325.550 | 28.126.220.348 |

### Arus kas (K-103, K-71)

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Laba bersih | 1.693.762.070 | 911.533.593 | 2.467.848.676 |
| + Penyusutan total | 1.264.916.667 | 1.490.222.886 | 1.454.806.219 |
| + Pajak tangguhan | 2.000.000 | 3.000.000 | 5.000.000 |
| − Laba pelepasan | 0 | 0 | 120.833.333 |
| − Kenaikan aset modal kerja | 5.321.713.105 | 657.294.581 | 4.914.127.234 |
| + Kenaikan liabilitas modal kerja | 9.531.223.835 | -2.210.317.706 | -437.105.201 |
| − Pengukuran kembali imbalan | 0 | 0 | 20.000.000 |
| **Operasi** | 7.170.189.466 | -462.855.808 | -1.564.410.874 |
| **Investasi** | -750.000.000 | -9.600.000.000 | 650.000.000 |
| Pencairan | 0 | 8.000.000.000 | 0 |
| Angsuran | 1.250.000.000 | 1.250.000.000 | 1.400.000.000 |
| Pokok sewa | 0 | 60.000.000 | 47.726.507 |
| Dividen | 0 | 0 | 2.500.000.000 |
| **Pendanaan sebelum revolver** | -1.250.000.000 | 6.690.000.000 | -3.947.726.507 |
| Revolver | 0 | 0 | 0 |
| Arus kas bersih | 5.170.189.466 | -3.372.855.808 | -4.862.137.381 |
| Kas awal | 9.000.000.000 | 14.170.189.466 | 10.797.333.659 |
| **Kas akhir** | 14.170.189.466 | 10.797.333.659 | 5.935.196.278 |

### Neraca (K-102)

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Kas | 14.170.189.466 | 10.797.333.659 | 5.935.196.278 |
| Aset modal kerja | 37.200.279.571 | 37.857.574.151 | 42.771.701.386 |
| Aset tetap register neto | 59.179.083.333 | 58.652.500.000 | 56.882.166.667 |
| Aset dalam penyelesaian | 750.000.000 | 0 | 0 |
| Aset hak guna | 0 | 1.233.709.715 | 1.180.070.162 |
| Unit armada baru | 0 | 9.440.000.000 | 9.280.000.000 |
| Pajak tangguhan | 38.000.000 | 35.000.000 | 30.000.000 |
| **Jumlah aset** | 111.337.552.371 | 118.016.117.525 | 116.079.134.492 |
| Liabilitas modal kerja | 30.773.643.256 | 28.563.325.550 | 28.126.220.348 |
| Pinjaman | 28.750.000.000 | 35.500.000.000 | 34.100.000.000 |
| Liabilitas sewa | 0 | 1.227.349.268 | 1.179.622.760 |
| **Jumlah liabilitas** | 59.523.643.256 | 65.290.674.817 | 63.405.843.109 |
| Modal | 25.000.000.000 | 25.000.000.000 | 25.000.000.000 |
| Saldo laba | 26.813.909.115 | 27.725.442.708 | 27.693.291.384 |
| Akumulasi OCI | 0 | 0 | -20.000.000 |
| **Ekuitas** | 51.813.909.115 | 52.725.442.708 | 52.673.291.384 |

## 6. Pemeriksaan sendiri

111 identitas bernilai nol persis (pecahan penuh): SDM LANGSUNG - upah armada - upah kontrak; aset - liabilitas - ekuitas; aset - liabilitas kontrak kontrak hauling; aset - liabilitas kontrak kontrak pengupasan dan penambangan; aset - liabilitas kontrak kontrak sewa alat; biaya armada dibagikan; kas awal + arus bersih - kas akhir; kas tidak langsung - kas langsung; nilai kontrak awal jalan kedua kontrak hauling; nilai kontrak awal jalan kedua kontrak pengupasan dan penambangan; nilai kontrak awal jalan kedua kontrak sewa alat; nilai pakai ban; nilai pakai pelumas; nilai pakai solar; pendapatan kelas pemilik - kontrak; pendapatan kumulatif kontrak hauling; pendapatan kumulatif kontrak pengupasan dan penambangan; pendapatan kumulatif kontrak sewa alat; pool armada - alokasi - menganggur; pool kontrak - alokasi - menganggur; retensi kontrak hauling; retensi kontrak pengupasan dan penambangan; retensi kontrak sewa alat; saldo = stok x rata-rata ban; saldo = stok x rata-rata pelumas; saldo = stok x rata-rata solar; target stok tercapai ban; target stok tercapai pelumas; target stok tercapai solar; uang muka kontrak hauling; uang muka kontrak pengupasan dan penambangan; uang muka kontrak sewa alat; volume armada alat bantu pengupasan; volume armada dump truck hauling; volume armada dump truck pengupasan; volume armada excavator coal getting; volume armada excavator pengupasan. Kas dihitung ulang dengan metode langsung dan sama. Baris `AKUN:` neraca berjumlah nol tiap bulan; akun laba rugi tanpa `IDLE` berjumlah minus laba bersih kumulatif.
