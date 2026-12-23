# KUNCI OPS-56: skenario rekaan pusat belanja dengan menara kantor (REKAAN)

Dihitung dari `KEBIJAKAN.md` OPS-56 dan `masukan/` apa adanya, tanpa membaca registry, mesin, atau hasilnya. Skrip: `/home/claude/skenario_ops56/kunci/`. Hitungan memakai pecahan penuh; angka di sini ditampilkan 2 desimal (ribuan titik, desimal koma), dan `kunci.csv` dibulatkan ke rupiah. Tafsiran ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Pengelola rekaan menyewakan 20.000 m² ruang ritel (penyewa anchor dan penyewa lini) dan 8.000 m² ruang kantor. Selain sewa pokok ada service charge, pemulihan listrik, bagi hasil omzet, parkir, dan area promosi. Januari ritel penuh sehingga sebagian permintaan ditolak. Februari sepi: banyak luas habis sewa, okupansi di bawah normal, dan sebagian biaya tetap menjadi beban kapasitas menganggur. Maret ada perjanjian baru di ketiga kategori, chiller baru siap pakai, kendaraan dilepas dengan rugi kecil, properti ditambah Rp2,5 miliar, THR dibayar, dan dividen Rp2,5 miliar dibagikan.

## 2. Masukan dalam bahasa biasa

**Kalender dan indeks (K-05, K-07)**

| Bulan | Hari | Indeks inflasi | Indeks upah |
|---|---|---|---|
| 2027-01 | 31 | 1,004 | 1 |
| 2027-02 | 28 | 1,007012 | 1,04 |
| 2027-03 | 31 | 1,01204706 | 1,04 |

**Luas dan tarif, Jan / Feb / Mar**

| Zona, kategori | Diminta | Baru dan perpanjangan | Habis | Diperpanjang | Tarif lama | Tarif baru | Porsi baru | Porsi bebas berjalan | Potongan |
|---|---|---|---|---|---|---|---|---|---|
| zona ritel, penyewa anchor | 8.000 / 8.000 / 8.000 | 0 / 0 / 500 | 300 / 500 / 2.000 | 300 / 0 / 2.000 | 95.000 / 95.000 / 95.000 | 105.000 / 105.000 / 105.000 | 0,1 / 0,1 / 0,35 | 0,03 / 0,03 / 0,03 | 0 / 0 / 0 |
| zona ritel, penyewa lini | 12.900 / 11.000 / 11.900 | 600 / 400 / 900 | 800 / 1.200 / 700 | 500 / 600 / 600 | 300.000 / 300.000 / 300.000 | 330.000 / 330.000 / 330.000 | 0,15 / 0,17 / 0,2 | 0,08 / 0,05 / 0,07 | 0 / 0,02 / 0 |
| zona kantor, penyewa kantor | 6.900 / 6.000 / 6.500 | 300 / 150 / 800 | 400 / 900 / 300 | 300 / 300 / 300 | 160.000 / 160.000 / 160.000 | 150.000 / 150.000 / 150.000 | 0,2 / 0,2 / 0,2 | 0,1 / 0,06 / 0,12 | 0,03 / 0,03 / 0,03 |

**Syarat per kategori penyewa**

| Syarat | penyewa anchor | penyewa lini | penyewa kantor |
|---|---|---|---|
| Masa sewa (bulan) | 120 | 36 | 36 |
| Bulan bebas sewa | 6 | 2 | 3 |
| Hari serah terima terlambat | 10 | 15 | 20 |
| Hari kosong | 90 | 45 | 60 |
| Kontribusi fit-out per m² | 1.000.000 | 300.000 | 500.000 |
| Uang jaminan (bulan sewa) | 3 | 3 | 3 |
| Porsi jaminan dipotong | 0,02 | 0,1 | 0,05 |
| Porsi sewa di muka | 0,5 | 0,1 | 0,3 |
| Bulan dibayar di muka | 6 | 3 | 3 |
| Komisi agen | 0,02 | 0,03 | 0,05 |
| Service charge per m² | 35.000 | 65.000 | 75.000 |
| Pemulihan listrik per kWh | 1.650 | 1.900 | 1.800 |
| Omzet per m² | 1.700.000 | 3.500.000 | 0 |
| Persen bagi hasil | 0,06 | 0,1 | 0 |
| Parkir per kendaraan | 5.000 | 5.000 | 4.000 |
| Area promosi per hari | 10.000.000 | 12.000.000 | 0 |

**Syarat per zona**

| Syarat | zona ritel | zona kantor |
|---|---|---|
| Luas sewa bersih | 20.000 | 8.000 |
| Porsi kena service charge | 0,7 | 1 |
| Listrik penyewa kWh per m² | 45 | 25 |
| Air penyewa m³ per m² | 0,3 | 0,15 |
| Kendaraan per m² | 4 | 1,5 |
| Bahan perawatan per m² | 0,05 | 0,03 |
| Jam orang per m² | 0,08 | 0,05 |
| Jam alat per m² | 0,03 | 0,02 |

Ritel 500 m² tidak dapat disewakan di Februari dan Maret. Hari atrium terjual 24, 18, 26. Porsi luas berbagi hasil 0,5. Harga listrik pemasok 1.450 per kWh dan air 12.000 per m³. Harga bahan 150.000, 150.000, 155.000; stok 30 hari. Upah jam 25.000 (zona ritel), juru parkir 250 per kendaraan. Semua masukan lain (SDM, aset, pendanaan, pajak, hari modal kerja) dibaca dari `masukan/isian.csv` dan muncul di langkah hitung di bawah.

Neraca pembuka: aset 473.392.000.000 = liabilitas 142.759.096.966 + ekuitas 330.632.903.034. Aset modal kerja 8.358.000.000; liabilitas modal kerja 22.759.096.966.

## 3. Langkah hitung per bulan

### 2027-01 (31 hari)

**Tarif (K-10a, K-10b): berlaku; efektif = berlaku × (masa − bebas) ÷ masa; tagih = berlaku × (1 − porsi bebas)**

| Zona, kategori | Berlaku | Sewa efektif | Tarif tagih |
|---|---|---|---|
| zona ritel, penyewa anchor | 96.000 | × 114 ÷ 120 = 91.200 | × 0,97 = 93.120 |
| zona ritel, penyewa lini | 304.500 | × 34 ÷ 36 = 287.583,33 | × 0,92 = 280.140 |
| zona kantor, penyewa kantor | 158.000 | × 33 ÷ 36 = 144.833,33 | × 0,9 = 142.200 |

**Luas (K-21a, K-21)**

| Zona, kategori | Permintaan = diminta − tertunda − kosong | Disewa | Ditolak |
|---|---|---|---|
| zona ritel, penyewa anchor | 8.000 − 0 − 0 = 8.000 | 7.930,92 | 69,08 |
| zona ritel, penyewa lini | 12.900 − 290,32 − 435,48 = 12.174,19 | 12.069,08 | 105,12 |
| zona kantor, penyewa kantor | 6.900 − 193,55 − 193,55 = 6.512,90 | 6.512,90 | 0 |

Kapasitas 20.000 ritel dan 8.000 kantor; permintaan ritel 20.174,19. Okupansi total = 26.512,90 ÷ 28.000 = 0,946889; faktor serap = min(1; ÷ 0,9) = 1.

**Sewa (K-10, K-11, K-14) dan selisih garis lurus (K-10b)**

| Zona, kategori | Kotor = disewa × efektif | Potongan | Neto | Selisih = disewa × (efektif − tagih) |
|---|---|---|---|---|
| zona ritel, penyewa anchor | 723.300.287,82 | 0 | 723.300.287,82 | -15.227.374,48 |
| zona ritel, penyewa lini | 3.470.865.046,37 | 0 | 3.470.865.046,37 | 89.834.154,14 |
| zona kantor, penyewa kantor | 943.285.483,87 | 28.298.564,52 | 914.986.919,35 | 17.150.645,16 |

**Pendapatan pendukung (K-15, K-23): volume × tarif**

| Lini | penyewa anchor | penyewa lini | penyewa kantor |
|---|---|---|---|
| service charge | 5.551,65 × 35.000 = 194.307.643,11 | 8.448,35 × 65.000 = 549.142.948,51 | 6.512,90 × 75.000 = 488.467.741,94 |
| pemulihan utilitas | 356.891,59 × 1.650 = 588.871.122,48 | 543.108,41 × 1.900 = 1.031.905.980,17 | 162.822,58 × 1.800 = 293.080.645,16 |
| sewa bagi hasil omzet | 3.965,46 × 10.800 = 42.826.990,73 | 6.034,54 × 62.416,67 = 376.655.740,33 | 0 × 0 = 0 |
| parkir | 31.723,70 × 5.000 = 158.618.484,17 | 48.276,30 × 5.000 = 241.381.515,83 | 9.769,35 × 4.000 = 39.077.419,35 |
| area promosi | 9,52 × 10.000.000 = 95.171.090,50 | 14,48 × 12.000.000 = 173.794.691,40 | 0 × 0 = 0 |

**Pendapatan neto dan saldo per kategori (K-13, K-16 sampai K-19a)**

| Pos | penyewa anchor | penyewa lini | penyewa kantor |
|---|---|---|---|
| Pendapatan neto = sewa + pendukung − amortisasi | 723.300.287,82 + 1.079.795.330,99 − 0 = 1.803.095.618,80 | 3.470.865.046,37 + 2.372.880.876,24 − 5.000.000 = 5.838.745.922,61 | 914.986.919,35 + 820.625.806,45 − 4.166.666,67 = 1.731.446.059,14 |
| Aset sewa garis lurus | 600.000.000 + (-15.227.374,48) = 584.772.625,52 | 250.000.000 + (89.834.154,14) = 339.834.154,14 | 120.000.000 + (17.150.645,16) = 137.150.645,16 |
| Insentif = lalu + dibayar − amortisasi | 1.200.000.000 + 0 − 0 = 1.200.000.000 | 900.000.000 + 180.000.000 − 5.000.000 = 1.075.000.000 | 400.000.000 + 150.000.000 − 4.166.666,67 = 545.833.333,33 |
| Sewa di muka = lalu + diterima − diperhitungkan | 1.500.000.000 + 361.650.143,91 − 60.275.023,98 = 1.801.375.119,92 | 0 + 347.086.504,64 − 115.695.501,55 = 231.391.003,09 | 400.000.000 + 282.985.645,16 − 94.328.548,39 = 588.657.096,77 |
| Uang jaminan = lalu + diterima − keluar (dipotong) | 2.200.000.000 + 0 − 0 (dipotong 0) = 2.200.000.000 | 10.000.000.000 + 517.650.000 − 258.825.000 (dipotong 25.882.500) = 10.258.825.000 | 2.900.000.000 + 130.350.000 − 43.450.000 (dipotong 2.172.500) = 2.986.900.000 |
| Aset kontrak | 0 | 0 | 147.578.535,38 |
| Komisi agen = % × masa × luas baru × efektif | 0 | 186.354.000 | 78.210.000 |

- **Pendapatan bersih** = 1.803.095.618,80 + 5.838.745.922,61 + 1.731.446.059,14 = **9.373.287.600,55**
- Bahan (K-26, K-27): pakai 1.195,39; target 948,93 × 30 ÷ 31 = 918,32; beli 1.195,39 + 918,32 − 1.200 = 913,71 × 150.000 = 137.055.760,37; rata-rata (180.000.000 + 137.055.760,37) ÷ 2.113,71 = 150.000; pemakaian 179.308.064,52; saldo 137.747.695,85
- Energi penyewa (K-28, × indeks 1,004): ritel 1.382.508.000; kantor 248.807.231,61
- Upah variabel (K-52) = (40.000.000 + 89.769,35 kendaraan × 250) × 1 = 62.442.338,71

**SDM per kelompok (K-51 sampai K-58)**

| Kelompok | Orang × dasar upah | Gaji (dengan lembur) | Upah variabel | THR | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Jumlah | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 14 × 5.700.000 | 87.780.000 | 62.442.338,71 | 6.650.000 | 6.650.000 | 3.192.000 + 2.952.600 + 430.920 + 239.400 + 1.596.000 = 8.410.920 | 171.933.258,71 | 19.383.527,58 | 3.255.840 | 66.500.000 | 6.650.000 |
| TIDAK_LANGSUNG | 20 × 5.300.000 | 111.300.000 | 0 | 8.833.333,33 | 8.833.333,33 | 4.240.000 + 3.922.000 + 572.400 + 318.000 + 2.120.000 = 11.172.400 | 140.139.066,67 | 14.361.290,32 | 4.324.800 | 88.333.333,33 | 8.833.333,33 |
| STAF_PABRIK | 10 × 14.000.000 | 140.000.000 | 0 | 11.666.666,67 | 11.666.666,67 | 4.800.000 + 5.180.000 + 756.000 + 420.000 + 2.000.000 = 13.156.000 | 176.489.333,33 | 18.064.516,13 | 5.092.645,16 | 116.666.666,67 | 11.666.666,67 |
| JUAL | 8 × 12.000.000 | 96.000.000 | 0 | 8.000.000 | 8.000.000 | 3.840.000 + 3.552.000 + 518.400 + 288.000 + 1.600.000 = 9.798.400 | 121.798.400 | 12.387.096,77 | 3.792.929,03 | 80.000.000 | 8.000.000 |
| UMUM | 12 × 14.500.000 | 174.000.000 | 0 | 14.500.000 | 29.000.000 | 5.760.000 + 6.438.000 + 939.600 + 522.000 + 2.400.000 = 16.059.600 | 233.559.600 | 22.451.612,90 | 6.216.619,35 | 145.000.000 | 29.000.000 |

**Aset tetap (K-60 sampai K-63)**

| Aset | Belanja | Penyusutan | Harga perolehan | Akumulasi | AdP | Laba (rugi) lepas |
|---|---|---|---|---|---|---|
| mekanikal elektrikal gedung | 0 | 333.333.333,33 | 60.000.000.000 | 36.333.333.333,33 | 0 | 0 |
| eskalator dan lift | 0 | 183.333.333,33 | 24.000.000.000 | 15.583.333.333,33 | 0 | 0 |
| chiller baru | 1.500.000.000 | 0 | 0 | 0 | 1.500.000.000 | 0 |
| kendaraan operasional | 0 | 3.750.000 | 420.000.000 | 183.750.000 | 0 | 0 |
| peralatan kantor | 0 | 10.000.000 | 480.000.000 | 310.000.000 | 0 | 0 |

- Genset sewa (K-64): liabilitas 0 + 0 + bunga 0 − bayar 0 = 0; penyusutan hak guna 0; aset hak guna 0
- Biaya dibayar di muka (K-65): 60.000.000 + 180.000.000 − (5.000.000 + 15.000.000) = 220.000.000

**Pool overhead (K-29 sampai K-32)**

| Pool | Nilai dasar | Variabel | Tetap | Mengikuti kegiatan | Alokasi ritel | Alokasi kantor |
|---|---|---|---|---|---|---|
| SDM tidak langsung | 140.139.066,67 | 14.013.906,67 | 126.125.160 | 0 | 116.440.199,46 | 23.698.867,21 |
| staf operasi | 176.489.333,33 | 0 | 176.489.333,33 | 0 | 146.643.285,59 | 29.846.047,74 |
| penyusutan aset operasi | 516.666.666,67 | 0 | 516.666.666,67 | 0 | 424.507.465,32 | 92.159.201,34 |
| listrik fasilitas | 903.600.000 | 361.440.000 | 542.160.000 | 109.976.864,52 | 742.422.475,48 | 161.177.524,52 |
| air dan utilitas | 120.480.000 | 36.144.000 | 84.336.000 | 26.618.954,84 | 90.884.049,15 | 29.595.950,85 |
| pemeliharaan peralatan | 251.000.000 | 50.200.000 | 200.800.000 | 43.990.745,81 | 206.228.465,41 | 44.771.534,59 |
| pemeliharaan bangunan | 180.720.000 | 0 | 180.720.000 | 0 | 129.085.714,29 | 51.634.285,71 |
| kebersihan dan keamanan | 652.600.000 | 0 | 652.600.000 | 0 | 466.142.857,14 | 186.457.142,86 |
| keselamatan dan mutu | 45.180.000 | 0 | 45.180.000 | 0 | 34.081.518,43 | 11.098.481,57 |
| asuransi operasi | 90.360.000 | 0 | 90.360.000 | 0 | 74.242.247,55 | 16.117.752,45 |

Beban kapasitas menganggur = 2.615.437.160 × (1 − 1) = 0.

**Beban pokok per zona (K-34)**

| Zona | Bahan | Upah langsung | Energi | Overhead (alokasi + kegiatan) | Beban pokok |
|---|---|---|---|---|---|
| zona ritel | 150.000.000 | 142.857.687,11 | 1.382.508.000 | 2.430.678.277,83 + 146.584.000 | 4.252.627.964,94 |
| zona kantor | 29.308.064,52 | 29.075.571,60 | 248.807.231,61 | 646.556.788,83 + 34.002.565,16 | 987.750.221,72 |

- **Beban pokok penjualan** = 4.252.627.964,94 + 987.750.221,72 + 0 = **5.240.378.186,67**; laba kotor 4.132.909.413,89
- Memo: biaya operasi gedung 4.099.609.861,29; NOI 5.273.677.739,26
- Dasar tagihan (K-90) = neto − diperhitungkan − selisih: penyewa anchor 1.758.047.969,30; penyewa lini 5.633.216.266,92; penyewa kantor 1.619.966.865,59
- Piutang = dasar × 1,11 × hari ÷ 31: penyewa anchor 1.888.483.786,38 (cadangan 3.776.967,57); penyewa lini 3.025.582.285,30 (cadangan 30.255.822,85); penyewa kantor 1.160.105.303,75 (cadangan 5.800.526,52). Beban kerugian = 39.833.316,94 − 32.000.000 = 7.833.316,94
- **Beban penjualan** = promosi 120.480.000 + listing 0 + SDM 121.798.400 + penyusutan 3.750.000 + kerugian piutang 7.833.316,94 + komisi agen 264.564.000 = **518.425.716,94**
- **Beban umum** = tunai 96.384.000 + SDM 233.559.600 + penyusutan 10.000.000 + imbalan kerja 12.000.000 + amortisasi 20.000.000 + biaya bersama 15.000.000 = **386.943.600**
- **Lain-lain** = pelepasan aset 0 + jaminan dipotong 28.055.000 + lain 0 − provisi 20.000.000 = **8.055.000**
- **Laba usaha** = 9.373.287.600,55 − 5.240.378.186,67 − 518.425.716,94 − 386.943.600 + (8.055.000) = **3.235.595.096,94**; penyusutan 530.416.666,67; EBITDA 3.766.011.763,61
- **Beban keuangan** = 120.000.000.000 × 10,5% ÷ 12 = 1.050.000.000; revolver 0; sewa 0; − pendapatan bunga 8.000.000 → **1.042.000.000**. Laba sebelum pajak **2.193.595.096,94**
- **Pajak** (K-83, K-85): kena pajak kumulatif 2.203.595.096,94 × 22% = 484.790.921,33; bulan ini 484.790.921,33; tangguhan -1.000.000. **Laba bersih 1.709.804.175,61**; komprehensif 1.709.804.175,61
- **PPN**: keluaran = 11% × (2.119.698.113,21 + 5.980.302.771,56 + 1.902.952.510,75) = 1.100.324.873,51; dasar non-bahan beban umum 96.384.000 + biaya operasi tunai 4.055.841.796,77 + promosi 120.480.000 + listing 0 + komisi agen 264.564.000 = 4.537.269.796,77; masukan = (137.055.760,37 + 4.537.269.796,77 + 1.500.000.000 + 0) × 11% × 0,95 = 645.217.020,72; setoran 700.000.000; saldo 700.000.000 + 1.100.324.873,51 − 645.217.020,72 − 700.000.000 = **455.107.852,79**
- **Utang PPh** = 300.000.000 + 484.790.921,33 − 300.000.000 − 0 = **484.790.921,33**
- Utang usaha 137.055.760,37 × 1,1045 × 30 ÷ 31 = 146.494.923,22; utang lain 4.537.269.796,77 × 1,1045 × 30 ÷ 31 = 4.849.755.958,58; akrual (96.384.000 + 4.055.841.796,77) × 6 ÷ 31 = 803.656.605,83; imbalan kerja 1.112.000.000; provisi 70.000.000
- **Aset modal kerja** = piutang 6.074.171.375,42 − cadangan 39.833.316,94 + bahan 137.747.695,85 + aset kontrak 147.578.535,38 + insentif 2.820.833.333,33 + sewa garis lurus 1.061.757.424,82 + dibayar di muka 220.000.000 = **10.422.255.047,87**
- **Liabilitas modal kerja** = utang usaha 146.494.923,22 + utang lain 4.849.755.958,58 + akrual 803.656.605,83 + THR 496.500.000 + gaji 86.648.043,70 + BPJS 22.682.833,55 + bonus 64.150.000 + imbalan 1.112.000.000 + PPh 484.790.921,33 + PPN 455.107.852,79 + provisi 70.000.000 + sewa di muka 2.621.423.219,79 + jaminan 15.445.725.000 = **26.658.935.358,79**
- **Arus kas operasi** = laba bersih 1.709.804.175,61 + penyusutan 530.416.666,67 − tangguhan 1.000.000 + pelepasan 0 − aset modal kerja 2.064.255.047,87 + liabilitas modal kerja 3.899.838.392,79 + pengukuran kembali 0 = **4.074.804.187,20**
- **Investasi** = 0 − 1.500.000.000 − 0 = **-1.500.000.000**; **pendanaan** = −1.500.000.000 − pokok sewa 0 − dividen 0 + revolver 0 = **-1.500.000.000**
- **Kas akhir** = 12.000.000.000 + (4.074.804.187,20) + (-1.500.000.000) + (-1.500.000.000) = **13.074.804.187,20** (di atas kas minimum 5 miliar)
- **Neraca**: aset = kas 13.074.804.187,20 + modal kerja 10.422.255.047,87 + nilai buku 32.489.583.333,33 + AdP 1.500.000.000 + hak guna 0 + properti investasi 420.000.000.000 + pajak tangguhan 15.000.000 = **477.501.642.568,40**; liabilitas = modal kerja 26.658.935.358,79 + pinjaman 118.500.000.000 + sewa 0 = **145.158.935.358,79**; ekuitas = modal 250.000.000.000 + saldo laba 82.342.707.209,61 + OCI 0 = **332.342.707.209,61**; selisih 0

### 2027-02 (28 hari)

**Tarif (K-10a, K-10b): berlaku; efektif = berlaku × (masa − bebas) ÷ masa; tagih = berlaku × (1 − porsi bebas)**

| Zona, kategori | Berlaku | Sewa efektif | Tarif tagih |
|---|---|---|---|
| zona ritel, penyewa anchor | 96.000 | × 114 ÷ 120 = 91.200 | × 0,97 = 93.120 |
| zona ritel, penyewa lini | 305.100 | × 34 ÷ 36 = 288.150 | × 0,95 = 289.845 |
| zona kantor, penyewa kantor | 158.000 | × 33 ÷ 36 = 144.833,33 | × 0,94 = 148.520 |

**Luas (K-21a, K-21)**

| Zona, kategori | Permintaan = diminta − tertunda − kosong | Disewa | Ditolak |
|---|---|---|---|
| zona ritel, penyewa anchor | 8.000 − 0 − 1.607,14 = 6.392,86 | 6.392,86 | 0 |
| zona ritel, penyewa lini | 11.000 − 214,29 − 964,29 = 9.821,43 | 9.821,43 | 0 |
| zona kantor, penyewa kantor | 6.000 − 107,14 − 1.285,71 = 4.607,14 | 4.607,14 | 0 |

Kapasitas 19.500 ritel dan 8.000 kantor; permintaan ritel 16.214,29. Okupansi total = 20.821,43 ÷ 27.500 = 0,757143; faktor serap = min(1; ÷ 0,9) = 0,84127.

**Sewa (K-10, K-11, K-14) dan selisih garis lurus (K-10b)**

| Zona, kategori | Kotor = disewa × efektif | Potongan | Neto | Selisih = disewa × (efektif − tagih) |
|---|---|---|---|---|
| zona ritel, penyewa anchor | 583.028.571,43 | 0 | 583.028.571,43 | -12.274.285,71 |
| zona ritel, penyewa lini | 2.830.044.642,86 | 56.600.892,86 | 2.773.443.750 | -16.647.321,43 |
| zona kantor, penyewa kantor | 667.267.857,14 | 20.018.035,71 | 647.249.821,43 | -16.985.000 |

**Pendapatan pendukung (K-15, K-23): volume × tarif**

| Lini | penyewa anchor | penyewa lini | penyewa kantor |
|---|---|---|---|
| service charge | 4.475 × 35.000 = 156.625.000 | 6.875 × 65.000 = 446.875.000 | 4.607,14 × 75.000 = 345.535.714,29 |
| pemulihan utilitas | 287.678,57 × 1.650 = 474.669.642,86 | 441.964,29 × 1.900 = 839.732.142,86 | 115.178,57 × 1.800 = 207.321.428,57 |
| sewa bagi hasil omzet | 3.196,43 × 10.800 = 34.521.428,57 | 4.910,71 × 61.850 = 303.727.678,57 | 0 × 0 = 0 |
| parkir | 25.571,43 × 5.000 = 127.857.142,86 | 39.285,71 × 5.000 = 196.428.571,43 | 6.910,71 × 4.000 = 27.642.857,14 |
| area promosi | 7,10 × 10.000.000 = 70.969.163 | 10,90 × 12.000.000 = 130.837.004,41 | 0 × 0 = 0 |

**Pendapatan neto dan saldo per kategori (K-13, K-16 sampai K-19a)**

| Pos | penyewa anchor | penyewa lini | penyewa kantor |
|---|---|---|---|
| Pendapatan neto = sewa + pendukung − amortisasi | 583.028.571,43 + 864.642.377,28 − 0 = 1.447.670.948,71 | 2.773.443.750 + 1.917.600.397,26 − 8.333.333,33 = 4.682.710.813,93 | 647.249.821,43 + 580.500.000 − 6.250.000 = 1.221.499.821,43 |
| Aset sewa garis lurus | 584.772.625,52 + (-12.274.285,71) = 572.498.339,81 | 339.834.154,14 + (-16.647.321,43) = 323.186.832,71 | 137.150.645,16 + (-16.985.000) = 120.165.645,16 |
| Insentif = lalu + dibayar − amortisasi | 1.200.000.000 + 0 − 0 = 1.200.000.000 | 1.075.000.000 + 120.000.000 − 8.333.333,33 = 1.186.666.666,67 | 545.833.333,33 + 75.000.000 − 6.250.000 = 614.583.333,33 |
| Sewa di muka = lalu + diterima − diperhitungkan | 1.801.375.119,92 + 291.514.285,71 − 108.860.738,27 = 1.984.028.667,37 | 231.391.003,09 + 283.004.464,29 − 210.030.322,97 = 304.365.144,40 | 588.657.096,77 + 200.180.357,14 − 161.055.334,10 = 627.782.119,82 |
| Uang jaminan = lalu + diterima − keluar (dipotong) | 2.200.000.000 + 0 − 136.800.000 (dipotong 2.736.000) = 2.063.200.000 | 10.258.825.000 + 345.780.000 − 518.670.000 (dipotong 51.867.000) = 10.085.935.000 | 2.986.900.000 + 65.175.000 − 260.700.000 (dipotong 13.035.000) = 2.791.375.000 |
| Aset kontrak | 0 | 0 | 115.580.325,26 |
| Komisi agen = % × masa × luas baru × efektif | 0 | 124.480.800 | 39.105.000 |

- **Pendapatan bersih** = 1.447.670.948,71 + 4.682.710.813,93 + 1.221.499.821,43 = **7.351.881.584,07**
- Bahan (K-26, K-27): pakai 948,93; target 1.137,42 × 30 ÷ 28 = 1.218,66; beli 948,93 + 1.218,66 − 918,32 = 1.249,27 × 150.000 = 187.391.129,03; rata-rata (137.747.695,85 + 187.391.129,03) ÷ 2.167,59 = 150.000; pemakaian 142.339.285,71; saldo 182.799.539,17
- Energi penyewa (K-28, × indeks 1,007012): ritel 1.124.181.442,67; kantor 176.531.001,84
- Upah variabel (K-52) = (32.428.571,43 + 71.767,86 kendaraan × 250) × 1,04 = 52.385.357,14

**SDM per kelompok (K-51 sampai K-58)**

| Kelompok | Orang × dasar upah | Gaji (dengan lembur) | Upah variabel | THR | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Jumlah | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 14 × 5.928.000 | 91.291.200 | 52.385.357,14 | 6.916.000 | 6.916.000 | 3.319.680 + 3.070.704 + 448.156,80 + 248.976 + 1.659.840 = 8.747.356,80 | 166.255.913,94 | 20.525.222,45 | 3.748.867,20 | 73.416.000 | 13.566.000 |
| TIDAK_LANGSUNG | 20 × 5.512.000 | 115.752.000 | 0 | 9.186.666,67 | 9.186.666,67 | 4.409.600 + 4.078.880 + 595.296 + 330.720 + 2.204.800 = 11.619.296 | 145.744.629,33 | 16.536.000 | 4.979.698,29 | 97.520.000 | 18.020.000 |
| STAF_PABRIK | 10 × 14.560.000 | 145.600.000 | 0 | 12.133.333,33 | 12.133.333,33 | 4.800.000 + 5.387.200 + 786.240 + 436.800 + 2.000.000 = 13.410.240 | 183.276.906,67 | 20.800.000 | 5.747.245,71 | 128.800.000 | 23.800.000 |
| JUAL | 8 × 12.480.000 | 99.840.000 | 0 | 8.320.000 | 8.320.000 | 3.840.000 + 3.694.080 + 539.136 + 299.520 + 1.600.000 = 9.972.736 | 126.452.736 | 14.262.857,14 | 4.274.029,71 | 88.320.000 | 16.320.000 |
| UMUM | 12 × 15.080.000 | 180.960.000 | 0 | 15.080.000 | 30.160.000 | 5.760.000 + 6.695.520 + 977.184 + 542.880 + 2.400.000 = 16.375.584 | 242.575.584 | 25.851.428,57 | 7.018.107,43 | 160.080.000 | 59.160.000 |

**Aset tetap (K-60 sampai K-63)**

| Aset | Belanja | Penyusutan | Harga perolehan | Akumulasi | AdP | Laba (rugi) lepas |
|---|---|---|---|---|---|---|
| mekanikal elektrikal gedung | 0 | 333.333.333,33 | 60.000.000.000 | 36.666.666.666,67 | 0 | 0 |
| eskalator dan lift | 0 | 183.333.333,33 | 24.000.000.000 | 15.766.666.666,67 | 0 | 0 |
| chiller baru | 2.000.000.000 | 0 | 0 | 0 | 3.500.000.000 | 0 |
| kendaraan operasional | 0 | 3.750.000 | 420.000.000 | 187.500.000 | 0 | 0 |
| peralatan kantor | 0 | 10.000.000 | 480.000.000 | 320.000.000 | 0 | 0 |

- Genset sewa (K-64): liabilitas 0 + 750.953.739,56 + bunga 0 − bayar 35.000.000 = 715.953.739,56; penyusutan hak guna 31.289.739,15; aset hak guna 719.664.000,41
- Biaya dibayar di muka (K-65): 220.000.000 + 0 − (5.000.000 + 15.000.000) = 200.000.000

**Pool overhead (K-29 sampai K-32)**

| Pool | Nilai dasar | Variabel | Tetap | Mengikuti kegiatan | Alokasi ritel | Alokasi kantor |
|---|---|---|---|---|---|---|
| SDM tidak langsung | 145.744.629,33 | 14.574.462,93 | 131.170.166,40 | 0 | 106.084.604,11 | 18.839.363,89 |
| staf operasi | 183.276.906,67 | 0 | 183.276.906,67 | 0 | 130.933.161,97 | 23.252.172,21 |
| penyusutan aset operasi | 547.956.405,81 | 0 | 547.956.405,81 | 0 | 387.563.992,85 | 73.415.205,69 |
| listrik fasilitas | 906.310.800 | 362.524.320 | 543.786.480 | 87.394.255,71 | 689.403.612,06 | 130.591.873,65 |
| air dan utilitas | 120.841.440 | 36.252.432 | 84.589.008 | 20.967.428,43 | 83.647.057,38 | 23.767.555,95 |
| pemeliharaan peralatan | 251.753.000 | 50.350.600 | 201.402.400 | 34.957.702,29 | 184.781.669,90 | 35.002.695,18 |
| pemeliharaan bangunan | 181.262.160 | 0 | 181.262.160 | 0 | 108.129.548,26 | 44.360.840,31 |
| kebersihan dan keamanan | 654.557.800 | 0 | 654.557.800 | 0 | 390.467.813,16 | 160.191.923,35 |
| keselamatan dan mutu | 45.315.540 | 0 | 45.315.540 | 0 | 29.687.236,88 | 8.435.360,26 |
| asuransi operasi | 90.631.080 | 0 | 90.631.080 | 0 | 64.102.441,12 | 12.142.753,16 |

Beban kapasitas menganggur = 2.663.947.946,88 × (1 − 0,84127) = 422.848.880,46.

**Beban pokok per zona (K-34)**

| Zona | Bahan | Upah langsung | Energi | Overhead (alokasi + kegiatan) | Beban pokok |
|---|---|---|---|---|---|
| zona ritel | 121.607.142,86 | 141.183.418,15 | 1.124.181.442,67 | 2.174.801.137,70 + 119.194.256,09 | 3.680.967.397,46 |
| zona kantor | 20.732.142,86 | 25.072.495,79 | 176.531.001,84 | 529.999.743,66 + 24.125.130,34 | 776.460.514,49 |

- **Beban pokok penjualan** = 3.680.967.397,46 + 776.460.514,49 + 422.848.880,46 = **4.880.276.792,41**; laba kotor 2.471.604.791,66
- Memo: biaya operasi gedung 3.701.096.316,65; NOI 3.650.785.267,42
- Dasar tagihan (K-90) = neto − diperhitungkan − selisih: penyewa anchor 1.351.084.496,15; penyewa lini 4.489.327.812,38; penyewa kantor 1.077.429.487,33
- Piutang = dasar × 1,11 × hari ÷ 28: penyewa anchor 1.606.825.490,07 (cadangan 3.213.650,98); penyewa lini 2.669.546.717,01 (cadangan 26.695.467,17); penyewa kantor 854.247.664,95 (cadangan 4.271.238,32). Beban kerugian = 34.180.356,47 − 39.833.316,94 = -5.652.960,47
- **Beban penjualan** = promosi 90.631.080 + listing 8.000.000 + SDM 126.452.736 + penyusutan 3.750.000 − kerugian piutang 5.652.960,47 + komisi agen 163.585.800 = **386.766.655,53**
- **Beban umum** = tunai 96.673.152 + SDM 242.575.584 + penyusutan 10.000.000 + imbalan kerja 12.000.000 + amortisasi 20.000.000 + biaya bersama 15.000.000 = **396.248.736**
- **Lain-lain** = pelepasan aset 0 + jaminan dipotong 67.638.000 + lain 5.000.000 + provisi 0 = **72.638.000**
- **Laba usaha** = 7.351.881.584,07 − 4.880.276.792,41 − 386.766.655,53 − 396.248.736 + (72.638.000) = **1.761.227.400,13**; penyusutan 561.706.405,81; EBITDA 2.322.933.805,94
- **Beban keuangan** = 118.500.000.000 × 10,5% ÷ 12 = 1.036.875.000; revolver 0; sewa 0; − pendapatan bunga 8.000.000 → **1.028.875.000**. Laba sebelum pajak **732.352.400,13**
- **Pajak** (K-83, K-85): kena pajak kumulatif 2.945.947.497,07 × 22% = 648.108.449,36; bulan ini 163.317.528,03; tangguhan -1.000.000. **Laba bersih 570.034.872,10**; komprehensif 570.034.872,10
- **PPN**: keluaran = 11% × (1.642.598.781,87 + 4.772.332.276,67 + 1.277.609.844,47) = 846.179.499,33; dasar non-bahan beban umum 96.673.152 + biaya operasi tunai 3.694.703.650,94 + promosi 90.631.080 + listing 8.000.000 + komisi agen 163.585.800 = 4.053.593.682,94; masukan = (187.391.129,03 + 4.053.593.682,94 + 2.000.000.000 + 0) × 11% × 0,95 = 652.182.912,85; setoran 455.107.852,79; saldo 455.107.852,79 + 846.179.499,33 − 652.182.912,85 − 455.107.852,79 = **193.996.586,48**
- **Utang PPh** = 484.790.921,33 + 163.317.528,03 − 300.000.000 − 0 = **348.108.449,36**
- Utang usaha 187.391.129,03 × 1,1045 × 30 ÷ 28 = 221.757.323,59; utang lain 4.053.593.682,94 × 1,1045 × 30 ÷ 28 = 4.796.993.810,15; akrual (96.673.152 + 3.694.703.650,94) × 6 ÷ 28 = 812.437.886,34; imbalan kerja 1.118.000.000; provisi 70.000.000
- **Aset modal kerja** = piutang 5.130.619.872,03 − cadangan 34.180.356,47 + bahan 182.799.539,17 + aset kontrak 115.580.325,26 + insentif 3.001.250.000 + sewa garis lurus 1.015.850.817,68 + dibayar di muka 200.000.000 = **9.611.920.197,66**
- **Liabilitas modal kerja** = utang usaha 221.757.323,59 + utang lain 4.796.993.810,15 + akrual 812.437.886,34 + THR 548.136.000 + gaji 97.975.508,16 + BPJS 25.767.948,34 + bonus 130.866.000 + imbalan 1.118.000.000 + PPh 348.108.449,36 + PPN 193.996.586,48 + provisi 70.000.000 + sewa di muka 2.916.175.931,59 + jaminan 14.940.510.000 = **26.220.725.444,01**
- **Arus kas operasi** = laba bersih 570.034.872,10 + penyusutan 561.706.405,81 − tangguhan 1.000.000 + pelepasan 0 + aset modal kerja 810.334.850,21 − liabilitas modal kerja 438.209.914,78 + pengukuran kembali 0 = **1.502.866.213,34**
- **Investasi** = 0 − 2.000.000.000 − 0 = **-2.000.000.000**; **pendanaan** = −1.500.000.000 − pokok sewa 35.000.000 − dividen 0 + revolver 0 = **-1.535.000.000**
- **Kas akhir** = 13.074.804.187,20 + (1.502.866.213,34) + (-2.000.000.000) + (-1.535.000.000) = **11.042.670.400,54** (di atas kas minimum 5 miliar)
- **Neraca**: aset = kas 11.042.670.400,54 + modal kerja 9.611.920.197,66 + nilai buku 31.959.166.666,67 + AdP 3.500.000.000 + hak guna 719.664.000,41 + properti investasi 420.000.000.000 + pajak tangguhan 16.000.000 = **476.849.421.265,28**; liabilitas = modal kerja 26.220.725.444,01 + pinjaman 117.000.000.000 + sewa 715.953.739,56 = **143.936.679.183,56**; ekuitas = modal 250.000.000.000 + saldo laba 82.912.742.081,72 + OCI 0 = **332.912.742.081,72**; selisih 0

### 2027-03 (31 hari)

**Tarif (K-10a, K-10b): berlaku; efektif = berlaku × (masa − bebas) ÷ masa; tagih = berlaku × (1 − porsi bebas)**

| Zona, kategori | Berlaku | Sewa efektif | Tarif tagih |
|---|---|---|---|
| zona ritel, penyewa anchor | 98.500 | × 114 ÷ 120 = 93.575 | × 0,97 = 95.545 |
| zona ritel, penyewa lini | 306.000 | × 34 ÷ 36 = 289.000 | × 0,93 = 284.580 |
| zona kantor, penyewa kantor | 158.000 | × 33 ÷ 36 = 144.833,33 | × 0,88 = 139.040 |

**Luas (K-21a, K-21)**

| Zona, kategori | Permintaan = diminta − tertunda − kosong | Disewa | Ditolak |
|---|---|---|---|
| zona ritel, penyewa anchor | 8.000 − 161,29 − 0 = 7.838,71 | 7.838,71 | 0 |
| zona ritel, penyewa lini | 11.900 − 435,48 − 145,16 = 11.319,35 | 11.319,35 | 0 |
| zona kantor, penyewa kantor | 6.500 − 516,13 − 0 = 5.983,87 | 5.983,87 | 0 |

Kapasitas 19.500 ritel dan 8.000 kantor; permintaan ritel 19.158,06. Okupansi total = 25.141,94 ÷ 27.500 = 0,914252; faktor serap = min(1; ÷ 0,9) = 1.

**Sewa (K-10, K-11, K-14) dan selisih garis lurus (K-10b)**

| Zona, kategori | Kotor = disewa × efektif | Potongan | Neto | Selisih = disewa × (efektif − tagih) |
|---|---|---|---|---|
| zona ritel, penyewa anchor | 733.507.258,06 | 0 | 733.507.258,06 | -15.442.258,06 |
| zona ritel, penyewa lini | 3.271.293.548,39 | 0 | 3.271.293.548,39 | 50.031.548,39 |
| zona kantor, penyewa kantor | 866.663.978,49 | 25.999.919,35 | 840.664.059,14 | 34.666.559,14 |

**Pendapatan pendukung (K-15, K-23): volume × tarif**

| Lini | penyewa anchor | penyewa lini | penyewa kantor |
|---|---|---|---|
| service charge | 5.487,10 × 35.000 = 192.048.387,10 | 7.923,55 × 65.000 = 515.030.645,16 | 5.983,87 × 75.000 = 448.790.322,58 |
| pemulihan utilitas | 352.741,94 × 1.650 = 582.024.193,55 | 509.370,97 × 1.900 = 967.804.838,71 | 149.596,77 × 1.800 = 269.274.193,55 |
| sewa bagi hasil omzet | 3.919,35 × 8.425 = 33.020.564,52 | 5.659,68 × 61.000 = 345.240.322,58 | 0 × 0 = 0 |
| parkir | 31.354,84 × 5.000 = 156.774.193,55 | 45.277,42 × 5.000 = 226.387.096,77 | 8.975,81 × 4.000 = 35.903.225,81 |
| area promosi | 10,64 × 10.000.000 = 106.381.545,71 | 15,36 × 12.000.000 = 184.342.145,14 | 0 × 0 = 0 |

**Pendapatan neto dan saldo per kategori (K-13, K-16 sampai K-19a)**

| Pos | penyewa anchor | penyewa lini | penyewa kantor |
|---|---|---|---|
| Pendapatan neto = sewa + pendukung − amortisasi | 733.507.258,06 + 1.070.248.884,42 − 4.166.666,67 = 1.799.589.475,82 | 3.271.293.548,39 + 2.238.805.048,37 − 15.833.333,33 = 5.494.265.263,42 | 840.664.059,14 + 753.967.741,94 − 17.361.111,11 = 1.577.270.689,96 |
| Aset sewa garis lurus | 572.498.339,81 + (-15.442.258,06) = 557.056.081,74 | 323.186.832,71 + (50.031.548,39) = 373.218.381,10 | 120.165.645,16 + (34.666.559,14) = 154.832.204,30 |
| Insentif = lalu + dibayar − amortisasi | 1.200.000.000 + 500.000.000 − 4.166.666,67 = 1.695.833.333,33 | 1.186.666.666,67 + 270.000.000 − 15.833.333,33 = 1.440.833.333,33 | 614.583.333,33 + 400.000.000 − 17.361.111,11 = 997.222.222,22 |
| Sewa di muka = lalu + diterima − diperhitungkan | 1.984.028.667,37 + 366.753.629,03 − 169.986.343,11 = 2.180.795.953,29 | 304.365.144,40 + 327.129.354,84 − 319.073.441,25 = 312.421.057,99 | 627.782.119,82 + 259.999.193,55 − 247.721.731,95 = 640.059.581,41 |
| Uang jaminan = lalu + diterima − keluar (dipotong) | 2.063.200.000 + 140.362.500 − 0 (dipotong 0) = 2.203.562.500 | 10.085.935.000 + 780.300.000 − 86.700.000 (dipotong 8.670.000) = 10.779.535.000 | 2.791.375.000 + 347.600.000 − 0 (dipotong 0) = 3.138.975.000 |
| Aset kontrak | 0 | 0 | 135.590.977,28 |
| Komisi agen = % × masa × luas baru × efektif | 112.290.000 | 280.908.000 | 208.560.000 |

- **Pendapatan bersih** = 1.799.589.475,82 + 5.494.265.263,42 + 1.577.270.689,96 = **8.871.125.429,21**
- Bahan (K-26, K-27): pakai 1.137,42; target 1.137,42 × 30 ÷ 31 = 1.100,73; beli 1.137,42 + 1.100,73 − 1.218,66 = 1.019,48 × 155.000 = 158.020.046,08; rata-rata (182.799.539,17 + 158.020.046,08) ÷ 2.238,15 = 152.277,52; pemakaian 173.203.395,78; saldo 167.616.189,47
- Energi penyewa (K-28, × indeks 1,012047): ritel 1.334.923.208,52; kantor 230.429.240,72
- Upah variabel (K-52) = (38.316.129,03 + 85.608,06 kendaraan × 250) × 1,04 = 62.106.870,97

**SDM per kelompok (K-51 sampai K-58)**

| Kelompok | Orang × dasar upah | Gaji (dengan lembur) | Upah variabel | THR | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Jumlah | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 14 × 5.928.000 | 91.291.200 | 62.106.870,97 | 6.916.000 | 6.916.000 | 3.319.680 + 3.070.704 + 448.156,80 + 248.976 + 1.659.840 = 8.747.356,80 | 175.977.427,77 | 19.793.299,48 | 3.386.073,60 | 0 | 20.482.000 |
| TIDAK_LANGSUNG | 20 × 5.512.000 | 115.752.000 | 0 | 9.186.666,67 | 9.186.666,67 | 4.409.600 + 4.078.880 + 595.296 + 330.720 + 2.204.800 = 11.619.296 | 145.744.629,33 | 14.935.741,94 | 4.497.792 | 0 | 27.206.666,67 |
| STAF_PABRIK | 10 × 14.560.000 | 145.600.000 | 0 | 12.133.333,33 | 12.133.333,33 | 4.800.000 + 5.387.200 + 786.240 + 436.800 + 2.000.000 = 13.410.240 | 183.276.906,67 | 18.787.096,77 | 5.191.060,65 | 0 | 35.933.333,33 |
| JUAL | 8 × 12.480.000 | 99.840.000 | 0 | 8.320.000 | 8.320.000 | 3.840.000 + 3.694.080 + 539.136 + 299.520 + 1.600.000 = 9.972.736 | 126.452.736 | 12.882.580,65 | 3.860.413,94 | 0 | 24.640.000 |
| UMUM | 12 × 15.080.000 | 180.960.000 | 0 | 15.080.000 | 30.160.000 | 5.760.000 + 6.695.520 + 977.184 + 542.880 + 2.400.000 = 16.375.584 | 242.575.584 | 23.349.677,42 | 6.338.935,74 | 0 | 89.320.000 |

**Aset tetap (K-60 sampai K-63)**

| Aset | Belanja | Penyusutan | Harga perolehan | Akumulasi | AdP | Laba (rugi) lepas |
|---|---|---|---|---|---|---|
| mekanikal elektrikal gedung | 0 | 333.333.333,33 | 60.000.000.000 | 37.000.000.000 | 0 | 0 |
| eskalator dan lift | 0 | 183.333.333,33 | 24.000.000.000 | 15.950.000.000 | 0 | 0 |
| chiller baru | 0 | 29.166.666,67 | 3.500.000.000 | 29.166.666,67 | 0 | 0 |
| kendaraan operasional | 0 | 0 | 0 | 0 | 0 | -2.500.000 |
| peralatan kantor | 0 | 10.000.000 | 480.000.000 | 330.000.000 | 0 | 0 |

- Genset sewa (K-64): liabilitas 715.953.739,56 + 0 + bunga 7.159.537,40 − bayar 35.000.000 = 688.113.276,95; penyusutan hak guna 31.289.739,15; aset hak guna 688.374.261,26
- Biaya dibayar di muka (K-65): 200.000.000 + 0 − (5.000.000 + 15.000.000) = 180.000.000

**Pool overhead (K-29 sampai K-32)**

| Pool | Nilai dasar | Variabel | Tetap | Mengikuti kegiatan | Alokasi ritel | Alokasi kantor |
|---|---|---|---|---|---|---|
| SDM tidak langsung | 145.744.629,33 | 14.574.462,93 | 131.170.166,40 | 0 | 121.940.212,18 | 23.804.417,16 |
| staf operasi | 183.276.906,67 | 0 | 183.276.906,67 | 0 | 153.342.356,34 | 29.934.550,33 |
| penyusutan aset operasi | 577.123.072,48 | 0 | 577.123.072,48 | 0 | 477.660.695,05 | 99.462.377,43 |
| listrik fasilitas | 910.842.354 | 364.336.941,60 | 546.505.412,40 | 105.417.759,97 | 753.866.224,80 | 156.976.129,20 |
| air dan utilitas | 121.445.647,20 | 36.433.694,16 | 85.011.953,04 | 25.444.821,89 | 92.541.146,87 | 28.904.500,33 |
| pemeliharaan peralatan | 253.011.765 | 50.602.353 | 202.409.412 | 42.167.103,99 | 209.407.284,67 | 43.604.480,33 |
| pemeliharaan bangunan | 182.168.470,80 | 0 | 182.168.470,80 | 0 | 129.174.006,57 | 52.994.464,23 |
| kebersihan dan keamanan | 657.830.589 | 0 | 657.830.589 | 0 | 466.461.690,38 | 191.368.898,62 |
| keselamatan dan mutu | 45.542.117,70 | 0 | 45.542.117,70 | 0 | 34.702.930,08 | 10.839.187,62 |
| asuransi operasi | 91.084.235,40 | 0 | 91.084.235,40 | 0 | 75.386.622,48 | 15.697.612,92 |

Beban kapasitas menganggur = 2.702.122.335,89 × (1 − 1) = 0.

**Beban pokok per zona (K-34)**

| Zona | Bahan | Upah langsung | Energi | Overhead (alokasi + kegiatan) | Beban pokok |
|---|---|---|---|---|---|
| zona ritel | 145.867.125,29 | 147.235.098,67 | 1.334.923.208,52 | 2.514.483.169,41 + 141.538.698,94 | 4.284.047.300,84 |
| zona kantor | 27.336.270,49 | 28.742.329,10 | 230.429.240,72 | 653.586.618,17 + 31.490.986,91 | 971.585.445,39 |

- **Beban pokok penjualan** = 4.284.047.300,84 + 971.585.445,39 + 0 = **5.255.632.746,22**; laba kotor 3.615.492.682,98
- Memo: biaya operasi gedung 4.036.884.356,88; NOI 4.834.241.072,33
- Dasar tagihan (K-90) = neto − diperhitungkan − selisih: penyewa anchor 1.645.045.390,78; penyewa lini 5.125.160.273,78; penyewa kantor 1.294.882.398,87
- Piutang = dasar × 1,11 × hari ÷ 31: penyewa anchor 1.767.097.145,58 (cadangan 3.534.194,29); penyewa lini 2.752.707.050,27 (cadangan 27.527.070,50); penyewa kantor 927.302.879,19 (cadangan 4.636.514,40). Beban kerugian = 35.697.779,19 − 34.180.356,47 = 1.517.422,71
- **Beban penjualan** = promosi 141.686.588,40 + listing 0 + SDM 126.452.736 + penyusutan 0 + kerugian piutang 1.517.422,71 + komisi agen 601.758.000 = **871.414.747,11**
- **Beban umum** = tunai 97.156.517,76 + SDM 242.575.584 + penyusutan 10.000.000 + imbalan kerja 12.000.000 + amortisasi 20.000.000 + biaya bersama 15.000.000 = **396.732.101,76**
- **Lain-lain** = −pelepasan aset 2.500.000 + jaminan dipotong 8.670.000 + lain 0 + provisi 0 = **6.170.000**
- **Laba usaha** = 8.871.125.429,21 − 5.255.632.746,22 − 871.414.747,11 − 396.732.101,76 + (6.170.000) = **2.353.515.834,11**; penyusutan 587.123.072,48; EBITDA 2.940.638.906,59
- **Beban keuangan** = 117.000.000.000 × 10,5% ÷ 12 = 1.023.750.000; revolver 0; sewa 7.159.537,40; − pendapatan bunga 8.000.000 → **1.022.909.537,40**. Laba sebelum pajak **1.330.606.296,71**
- **Pajak** (K-83, K-85): kena pajak kumulatif 4.286.553.793,78 × 22% = 943.041.834,63; bulan ini 294.933.385,28; tangguhan -1.000.000. **Laba bersih 1.036.672.911,44**; komprehensif 1.031.672.911,44
- **PPN**: keluaran = 11% × (2.011.799.019,81 + 5.452.289.628,62 + 1.554.881.592,42) = 992.086.726,49; dasar non-bahan beban umum 97.156.517,76 + biaya operasi tunai 4.000.307.314,19 + promosi 141.686.588,40 + listing 0 + komisi agen 601.758.000 = 4.840.908.420,35; masukan = (158.020.046,08 + 4.840.908.420,35 + 0 + 2.500.000.000) × 11% × 0,95 = 783.638.024,74; setoran 193.996.586,48; saldo 193.996.586,48 + 992.086.726,49 − 783.638.024,74 − 193.996.586,48 = **208.448.701,75**
- **Utang PPh** = 348.108.449,36 + 294.933.385,28 − 300.000.000 − 300.000.000 = **43.041.834,63**
- Utang usaha 158.020.046,08 × 1,1045 × 30 ÷ 31 = 168.903.039,58; utang lain 4.840.908.420,35 × 1,1045 × 30 ÷ 31 = 5.174.306.468,01; akrual (97.156.517,76 + 4.000.307.314,19) × 6 ÷ 31 = 793.057.515,86; imbalan kerja 1.135.000.000; provisi 62.000.000
- **Aset modal kerja** = piutang 5.447.107.075,04 − cadangan 35.697.779,19 + bahan 167.616.189,47 + aset kontrak 135.590.977,28 + insentif 4.133.888.888,89 + sewa garis lurus 1.085.106.667,14 + dibayar di muka 180.000.000 = **11.113.612.018,63**
- **Liabilitas modal kerja** = utang usaha 168.903.039,58 + utang lain 5.174.306.468,01 + akrual 793.057.515,86 + THR 0 + gaji 89.748.396,25 + BPJS 23.274.275,92 + bonus 197.582.000 + imbalan 1.135.000.000 + PPh 43.041.834,63 + PPN 208.448.701,75 + provisi 62.000.000 + sewa di muka 3.133.276.592,69 + jaminan 16.122.072.500 = **27.150.711.324,70**
- **Arus kas operasi** = laba bersih 1.036.672.911,44 + penyusutan 587.123.072,48 − tangguhan 1.000.000 + pelepasan 2.500.000 − aset modal kerja 1.501.691.820,98 + liabilitas modal kerja 929.985.880,70 − pengukuran kembali 5.000.000 = **1.048.590.043,64**
- **Investasi** = 230.000.000 − 0 − 2.500.000.000 = **-2.270.000.000**; **pendanaan** = −1.500.000.000 − pokok sewa 27.840.462,60 − dividen 2.500.000.000 + revolver 0 = **-4.027.840.462,60**
- **Kas akhir** = 11.042.670.400,54 + (1.048.590.043,64) + (-2.270.000.000) + (-4.027.840.462,60) = **5.793.419.981,58** (di atas kas minimum 5 miliar)
- **Neraca**: aset = kas 5.793.419.981,58 + modal kerja 11.113.612.018,63 + nilai buku 34.670.833.333,33 + AdP 0 + hak guna 688.374.261,26 + properti investasi 422.500.000.000 + pajak tangguhan 17.000.000 = **474.783.239.594,81**; liabilitas = modal kerja 27.150.711.324,70 + pinjaman 115.500.000.000 + sewa 688.113.276,95 = **143.338.824.601,66**; ekuitas = modal 250.000.000.000 + saldo laba 81.449.414.993,15 − OCI 5.000.000 = **331.444.414.993,15**; selisih 0

## 4. Akun TB

Baris `AKUN:` memakai debit positif dan kredit negatif. Akun neraca adalah saldo akhir dan akun laba rugi kumulatif sejak Januari, dengan isi menurut KEBIJAKAN O.2. Tiap bulan jumlah semua akun neraca tepat nol. Jumlah semua akun laba rugi sama dengan negatif laba bersih kumulatif ditambah saldo IDLE, yang dicatat dobel.

Akun `HPP` hanya berisi nilai bahan perawatan gedung yang dipakai kedua zona (K-24, K-27), kumulatif; ini bukan beban pokok penjualan laporan. Akun `KAPITALISASI_BUNGA` nol dan tidak diberi baris.

**Akun HPP**

| Bulan | Pemakaian Rp bulan itu | Saldo akun | Pembanding: saldo awal + pembelian kumulatif − saldo akhir |
|---|---|---|---|
| 2027-01 | 150.000.000 + 29.308.064,52 = 179.308.064,52 | 179.308.064,52 | 180.000.000 + 137.055.760,37 − 137.747.695,85 = 179.308.064,52 |
| 2027-02 | 121.607.142,86 + 20.732.142,86 = 142.339.285,71 | 321.647.350,23 | 180.000.000 + 324.446.889,40 − 182.799.539,17 = 321.647.350,23 |
| 2027-03 | 145.867.125,29 + 27.336.270,49 = 173.203.395,78 | 494.850.746,01 | 180.000.000 + 482.466.935,48 − 167.616.189,47 = 494.850.746,01 |

## 5. Pemeriksaan sendiri

66 identitas dihitung dengan pecahan penuh dan semuanya tepat nol:

- aset - liabilitas - ekuitas
- kas awal + arus bersih - kas akhir
- kas tidak langsung - kas langsung
- mutasi bahan Rp
- mutasi bahan satuan
- pool dasar - alokasi - menganggur
- bagian gerak - beban zona
- SDM langsung - upah zona
- disewa + ditolak - permintaan
- HPP = seluruh biaya operasi
- mutasi aset sewa GL penyewa anchor
- mutasi insentif penyewa anchor
- mutasi di muka penyewa anchor
- mutasi jaminan penyewa anchor
- mutasi aset sewa GL penyewa lini
- mutasi insentif penyewa lini
- mutasi di muka penyewa lini
- mutasi jaminan penyewa lini
- mutasi aset sewa GL penyewa kantor
- mutasi insentif penyewa kantor
- mutasi di muka penyewa kantor
- mutasi jaminan penyewa kantor

**Angka penutup**

| Bulan | Jumlah aset | Liabilitas + ekuitas | Kas akhir |
|---|---|---|---|
| 2027-01 | 477.501.642.568,40 | 477.501.642.568,40 | 13.074.804.187,20 |
| 2027-02 | 476.849.421.265,28 | 476.849.421.265,28 | 11.042.670.400,54 |
| 2027-03 | 474.783.239.594,81 | 474.783.239.594,81 | 5.793.419.981,58 |
