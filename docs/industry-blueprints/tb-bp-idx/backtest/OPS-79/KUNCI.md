# KUNCI OPS-79: skenario rekaan angkutan penyeberangan (REKAAN)

Dihitung dari `KEBIJAKAN.md` OPS-79 dan `masukan/*.csv` apa adanya. Masukan tidak dibuat atau diubah penyusun kunci. Semua angka rekaan. Tampilan di sini dibulatkan; hitungan memakai pecahan penuh (K-01) di `/home/claude/skenario_ops79/kunci/hitung.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Sebuah usaha penyeberangan rekaan menjual tempat penumpang dan ruang kendaraan dalam satuan kapasitas-km (engine E5), dengan armada sendiri ditambah satu kapal roro sewa (engine E6). Ada tiga kanal: penumpang berjadwal, barang kendaraan dan pos, serta layanan publik bersubsidi yang mendapat kompensasi per unit layanan. Seluruh pendapatan ada di E5; armada adalah pusat biaya.

Februari sepi: okupansi dan utilisasi jatuh di bawah normal sehingga muncul beban menganggur di kedua engine, ada perbaikan darurat yang 70%-nya pulih dari asuransi, satu kapal dibeli Rp21 M dengan pinjaman baru Rp14 M, dan kumulatif laba menjadi rugi sehingga pajak kini berbalik. Maret ramai: 250 tempat tutup karena docking Rp2,4 M, THR dibayar, dividen Rp3 M dibayar, dan rekening koran ditarik agar kas tetap Rp6 M. Upah naik 4% mulai Februari.

## 2. Masukan utama dalam bahasa biasa

| Hal | Januari | Februari | Maret |
|---|---|---|---|
| Hari kalender | 31 | 28 | 31 |
| Hari kerja (K-05) | 25 | 23 | 26 |
| Indeks inflasi (K-07) | 1,00400000 | 1,00701200 | 1,01204706 |
| Indeks upah (K-07) | 1,00 | 1,04 | 1,04 |
| Kurs Rp per USD | 16.100 | 16.350 | 16.250 |
| Harga bahan bakar USD | 0,78 | 0,80 | 0,82 |
| Harga makanan per porsi | 0 | 0 | 0 |
| Unit layanan publik | 60 | 56 | 60 |
| Jam operasi kapal sewa | 420 | 330 | 430 |
| Uang muka pemasok akhir bulan | 5.000.000.000 | 1.500.000.000 | 1.600.000.000 |
| Promosi dasar | 80.000.000 | 60.000.000 | 90.000.000 |
| Belanja modal register | 1.500.000.000 | 0 | 0 |
| Pembelian kapal | 0 | 21.000.000.000 | 0 |
| Pengeluaran docking | 0 | 0 | 2.400.000.000 |
| Pencairan pinjaman | 0 | 14.000.000.000 | 0 |
| Dividen | 0 | 0 | 3.000.000.000 |

| Kelompok SDM | Orang | Gaji pokok + tunjangan | Lembur | Faktor THR | Faktor bonus |
|---|---|---|---|---|---|
| LANGSUNG | 262 | 8.000.000 | 0,10 | 1 | 1 |
| TIDAK_LANGSUNG | 40 | 5.400.000 | 0,05 | 1 | 1 |
| STAF_PABRIK | 15 | 14.000.000 | 0,00 | 1 | 1 |
| JUAL | 25 | 8.500.000 | 0,00 | 1 | 1 |
| UMUM | 20 | 16.000.000 | 0,00 | 1 | 2 |

Neraca pembuka 31 Des 2026: aset 202.503.572.508 = liabilitas 103.194.956.106 + ekuitas 99.308.616.402. Aset modal kerja 18.163.080.000; liabilitas modal kerja 21.725.066.612. Rincian masukan lengkap ada di `masukan/isian.csv` dan `masukan/saldo_awal.csv`.

## 3. Januari (2027-01)

### Kapasitas dan pendapatan E5

| Tipe | Tempat tersedia | Hari jual | Km per tempat per hari | Kapasitas (K-20) | Terjual (K-21) | Jam orang | Jam alat | Luas |
|---|---|---|---|---|---|---|---|---|
| kapasitas penumpang | 1.500 − 0 = 1.500 | 31 | 200 | 9.300.000 | 6.400.000 | 6.400 | 1.280 | 3.000 |
| kapasitas barang dan kendaraan | 200 − 0 = 200 | 31 | 180 | 1.116.000 | 732.000 | 2.196 | 732 | 6.000 |

Permintaan tidak melebihi kapasitas, jadi terjual = permintaan. Okupansi = 7.132.000 ÷ 10.416.000 = 0,684716.

| Tipe / kanal | Terjual × yield | Kotor (K-10) | Potongan (K-11) | Neto angkutan (K-14) |
|---|---|---|---|---|
| kapasitas penumpang / penumpang berjadwal | 5.800.000 × 1.550 | 8.990.000.000 | 359.600.000 | 8.630.400.000 |
| kapasitas penumpang / layanan publik bersubsidi | 600.000 × 500 | 300.000.000 | 0 | 300.000.000 |
| kapasitas barang dan kendaraan / barang kendaraan dan pos | 696.000 × 10.000 | 6.960.000.000 | 139.200.000 | 6.820.800.000 |
| kapasitas barang dan kendaraan / layanan publik bersubsidi | 36.000 × 3.500 | 126.000.000 | 0 | 126.000.000 |

| Nontarif (K-15) / kanal | Volume × tarif | Pendapatan |
|---|---|---|
| pendapatan tambahan penumpang / penumpang berjadwal | 23.200,00 × 35.000 | 812.000.000 |
| pendapatan tambahan penumpang / layanan publik bersubsidi | 2.400,00 × 10.000 | 24.000.000 |
| biaya administrasi dan penalti refund / penumpang berjadwal | 1.740,00 × 25.000 | 43.500.000 |
| biaya administrasi dan penalti refund / barang kendaraan dan pos | 139,20 × 50.000 | 6.960.000 |
| tiket kedaluwarsa tidak terpakai / penumpang berjadwal | 580,00 × 145.000 | 84.100.000 |
| tiket kedaluwarsa tidak terpakai / layanan publik bersubsidi | 60,00 × 50.000 | 3.000.000 |

| Kanal | Angkutan + nontarif = neto kanal (K-16) | Kompensasi (K-17) | Pendapatan bersih | Beban penjualan kanal (K-13) | Pungutan (K-19b) | Aset kontrak (K-19a) |
|---|---|---|---|---|---|---|
| penumpang berjadwal | 8.630.400.000 + 939.600.000 = 9.570.000.000 | 0 | 9.570.000.000 | 8.990.000.000 × 0,052 = 467.480.000 | 517.824.000 | 0 |
| barang kendaraan dan pos | 6.820.800.000 + 6.960.000 = 6.827.760.000 | 0 | 6.827.760.000 | 6.960.000.000 × 0,020 = 139.200.000 | 0 | 1.320.154.839 |
| layanan publik bersubsidi | 426.000.000 + 27.000.000 = 453.000.000 | 840.000.000 | 1.293.000.000 | 426.000.000 × 0,000 = 0 | 12.780.000 | 0 |

| Tiket di muka (K-18) | Saldo lalu | + Penerimaan | − Diperhitungkan | = Saldo |
|---|---|---|---|---|
| penumpang berjadwal | 0 | 4.796.165.000,00 | 2.398.082.500,00 | 2.398.082.500,00 |
| barang kendaraan dan pos | 0 | 1.033.560.000,00 | 1.033.560.000,00 | 0,00 |
| layanan publik bersubsidi | 0 | 83.496.000,00 | 41.748.000,00 | 41.748.000,00 |

- Piutang kompensasi (K-17): 2.400.000.000 + 840.000.000 − 0 = 3.240.000.000.
- Penyisihan pengembalian (K-17a): 5.000.000.000 × 420 ÷ 24.000 = 87.500.000; akresi 520.000.000 × 7% ÷ 12 = 3.033.333; saldo 520.000.000 + 87.500.000 + 3.033.333 − 0 = 610.533.333.
- Kompensasi penumpang (K-17b): 12.000.000. Uang jaminan (K-19): 600.000.000 + 300.000.000 − 0 − 0 = 900.000.000.

### Armada E6

| Kelas | Perjalanan | Unit tersedia × hari siap = unit-hari siap (K-118) | Unit-hari terpakai (K-119) | Awak | Km bermuatan → km total (K-120) | Jasa prasarana (K-124) | Tunjangan awak (K-124) | Servis (K-126) |
|---|---|---|---|---|---|---|---|---|
| armada penumpang | 330 | 6 × 28 = 168 | 165,00 | 108 | 33.000 → 35.106,38 | 476.900.000 | 132.528.000 | 387.074.043 |
| armada barang dan kendaraan | 310 | 4 × 28 = 112 | 103,33 | 88 | 18.600 → 20.217,39 | 764.044.000 | 155.620.000 | 342.887.826 |

- Utilisasi = 268,33 ÷ 280 = 0,958333. Premi awak (K-52) = 111.500.000. Kasbon = 288.148.000 × 5 ÷ 31 = 46.475.484.
- Perbaikan darurat 0; klaim pulih 0; piutang klaim = 0 × min(1; 45 ÷ 31) + sisa klaim bulan lalu 0 = 0 (K-127).

### Persediaan (K-24, K-26, K-27, K-121 sampai K-123)

| Bahan | Stok lalu | Pemakaian | Target = pemakaian berikut × hari ÷ hari kalender | Dibeli | Harga beli | Nilai beli | Harga rata-rata | Beban | Saldo Rp |
|---|---|---|---|---|---|---|---|---|---|
| makanan dan minuman penumpang | 2.600,00 | 12.800,00 | 9.114,00 × 7 ÷ 31 = 2.058,00 | 12.258,00 | 15.000 | 183.870.000 | 14.965,0020 | 191.552.026 | 30.797.974 |
| bahan bakar | 54.000,00 | 344.016,47 | 288.026,86 × 5 ÷ 31 = 46.455,95 | 336.472,41 | 12.558 | 4.225.420.550 | 12.536,1495 | 4.312.641.867 | 582.378.684 |
| komponen perawatan | 900,00 | 593,67 | 494,85 × 45 ÷ 31 = 718,32 | 412,00 | 450.000 | 185.398.496 | 443.140,2264 | 263.080.177 | 318.318.319 |

### Docking dan kapal kelolaan (K-128, K-128a)

| Kelas | Docking: lalu + bayar − amortisasi lama − baru | Saldo docking | Kapal: lalu + beli − penyusutan lama − baru | Nilai buku |
|---|---|---|---|---|
| armada penumpang | 2.200.000.000 + 0 − 146.666.667 − 0 | 2.053.333.333 | 78.000.000.000 + 0 − 520.000.000 − 0 | 77.480.000.000 |
| armada barang dan kendaraan | 3.600.000.000 + 0 − 180.000.000 − 0 | 3.420.000.000 | 54.000.000.000 + 0 − 300.000.000 − 0 | 53.700.000.000 |

### SDM (K-51 sampai K-58)

| Kelompok | Dasar upah | Gaji | Premi awak | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 8.000.000 | 2.305.600.000 | 111.500.000 | 174.666.667 | 174.666.667 | 220.918.400 | 2.987.351.733 | 311.883.871 | 85.516.800 | 1.746.666.667 | 174.666.667 |
| TIDAK_LANGSUNG | 5.400.000 | 226.800.000 | 0 | 18.000.000 | 18.000.000 | 22.766.400 | 285.566.400 | 29.264.516 | 8.812.800 | 180.000.000 | 18.000.000 |
| STAF_PABRIK | 14.000.000 | 210.000.000 | 0 | 17.500.000 | 17.500.000 | 19.734.000 | 264.734.000 | 27.096.774 | 7.638.968 | 175.000.000 | 17.500.000 |
| JUAL | 8.500.000 | 212.500.000 | 0 | 17.708.333 | 17.708.333 | 22.397.500 | 270.314.167 | 27.419.355 | 8.670.000 | 177.083.333 | 17.708.333 |
| UMUM | 16.000.000 | 320.000.000 | 0 | 26.666.667 | 53.333.333 | 28.128.000 | 428.128.000 | 41.290.323 | 10.888.258 | 266.666.667 | 53.333.333 |

### Aset register, sewa, biaya dibayar di muka (K-60 sampai K-65)

| Aset | Tujuan | Harga | Penyusutan | Akumulasi | AdP |
|---|---|---|---|---|---|
| dermaga dan terminal | PABRIK | 24.000.000.000 | 100.000.000 | 8.500.000.000 | 0 |
| peralatan terminal dan tiket | PABRIK | 3.000.000.000 | 50.000.000 | 1.850.000.000 | 0 |
| gangway dan peralatan sandar baru | PABRIK | 0 | 0 | 0 | 1.500.000.000 |
| kendaraan operasional | JUAL | 1.200.000.000 | 11.458.333 | 611.458.333 | 0 |
| peralatan kantor | UMUM | 800.000.000 | 16.666.667 | 416.666.667 | 0 |

- Sewa: bunga 16.469.889.494 × 10% ÷ 12 = 137.249.079; pokok 380.000.000 − bunga = 242.750.921; liabilitas akhir 16.227.138.573; nilai kini 18.033.880.564 ÷ 60 = penyusutan 300.564.676; aset hak guna akhir 15.929.927.832.
- Biaya dibayar di muka: 200.000.000 + 1.200.000.000 − 116.666.667 = 1.283.333.333.

### Pool E5 (K-29 sampai K-32)

Faktor serap 1,000000. Alokasi = (variabel + tetap × faktor serap) × porsi basis.

| Pool | Bagian dasar | Variabel | Tetap | Tidak terserap | Ke kapasitas penumpang | Ke kapasitas barang dan kendaraan | Bagian bertarif |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 85.669.920 | 17.133.984 | 68.535.936 | 0 | 63.784.026 | 21.885.894 | 0 |
| staf operasi | 79.420.200 | 0 | 79.420.200 | 0 | 59.130.907 | 20.289.293 | 0 |
| penyusutan aset operasi | 135.169.403 | 0 | 135.169.403 | 0 | 85.992.463 | 49.176.940 | 0 |
| listrik terminal | 80.320.000 | 32.128.000 | 48.192.000 | 0 | 51.098.211 | 29.221.789 | 121.202.880 |
| air dan utilitas | 15.060.000 | 6.024.000 | 9.036.000 | 0 | 13.514.302 | 1.545.698 | 14.321.056 |
| pemeliharaan peralatan | 40.160.000 | 12.048.000 | 28.112.000 | 0 | 25.549.105 | 14.610.895 | 90.902.160 |
| pemeliharaan terminal | 60.240.000 | 0 | 60.240.000 | 0 | 20.080.000 | 40.160.000 | 0 |
| kebersihan dan keamanan | 70.280.000 | 14.056.000 | 56.224.000 | 0 | 23.426.667 | 46.853.333 | 0 |
| keselamatan dan mutu | 30.120.000 | 0 | 30.120.000 | 0 | 27.028.603 | 3.091.397 | 0 |
| asuransi operasi | 25.100.000 | 0 | 25.100.000 | 0 | 15.968.191 | 9.131.809 | 0 |

Beban menganggur E5 = 0. Overhead tunai E5 = 615.604.608.

### Pool E6 (K-129 sampai K-132)

Faktor serap 1,000000. Alokasi = (variabel + tetap × faktor serap) × porsi basis.

| Pool | Bagian dasar | Variabel | Tetap | Tidak terserap | Ke armada penumpang | Ke armada barang dan kendaraan | Bagian bertarif |
|---|---|---|---|---|---|---|---|
| sdm tidak langsung | 199.896.480 | 39.979.296 | 159.917.184 | 0 | 110.147.040 | 89.749.440 | 0 |
| staf armada | 185.313.800 | 0 | 185.313.800 | 0 | 102.111.686 | 83.202.114 | 0 |
| penyusutan armada | 315.395.273 | 0 | 315.395.273 | 0 | 189.237.164 | 126.158.109 | 0 |
| asuransi armada | 291.160.000 | 0 | 291.160.000 | 0 | 174.696.000 | 116.464.000 | 0 |
| izin dan kelaikan | 55.220.000 | 0 | 55.220.000 | 0 | 33.132.000 | 22.088.000 | 0 |
| hangar galangan dan bengkel | 110.440.000 | 44.176.000 | 66.264.000 | 0 | 66.264.000 | 44.176.000 | 11.244.800 |
| sistem operasi | 70.280.000 | 0 | 70.280.000 | 0 | 42.168.000 | 28.112.000 | 0 |
| utilitas pool | 25.100.000 | 12.550.000 | 12.550.000 | 0 | 15.060.000 | 10.040.000 | 4.216.800 |
| rumah tangga pool | 15.060.000 | 0 | 15.060.000 | 0 | 8.298.367 | 6.761.633 | 0 |

Beban menganggur E6 = 0. Overhead tunai E6 = 2.553.627.469.

### Beban pokok (K-34, K-37, K-137)

| Tipe | Upah | Listrik langsung | Overhead | di antaranya bertarif | Beban pokok |
|---|---|---|---|---|---|
| kapasitas penumpang | 667.253.993 | 46.585.600 | 533.361.275 | 147.788.800 | 1.247.200.869 |
| kapasitas barang dan kendaraan | 228.951.527 | 21.312.912 | 314.604.343 | 78.637.296 | 564.868.782 |

Beban pokok E5 = 1.812.069.651 + makanan 191.552.026 + menganggur 0 + penyisihan 87.500.000 = **2.091.121.677**.

| Kelas | Upah awak | Bahan bakar | Komponen | Servis | Darurat | Tunjangan | Prasarana | Docking | Penyusutan kapal | Overhead | Beban pokok |
|---|---|---|---|---|---|---|---|---|---|---|---|
| armada penumpang | 1.152.264.240 | 2.244.504.222 | 155.570.505 | 387.074.043 | 0 | 132.528.000 | 476.900.000 | 146.666.667 | 520.000.000 | 750.391.217 | 5.965.898.893 |
| armada barang dan kendaraan | 938.881.973 | 2.068.137.645 | 107.509.672 | 342.887.826 | 0 | 155.620.000 | 764.044.000 | 180.000.000 | 300.000.000 | 532.935.936 | 5.390.017.053 |

Beban pokok E6 = 11.355.915.946 + menganggur 0 = **11.355.915.946**.

### Laba rugi (K-100)

- Pendapatan bersih 17.690.760.000 − beban pokok 13.447.037.622 = laba kotor 4.243.722.378; ÷ 640 perjalanan = 6.630.816,21. Perawatan per perjalanan = 2.062.044,86.
- Beban penjualan (K-44) = promosi 80.320.000 + SDM 270.314.167 + penyusutan 11.458.333 + kerugian piutang -2.057.575 + kanal 606.680.000 = 966.714.925.
- Beban umum (K-45) = tunai 364.452.000 + SDM 428.128.000 + penyusutan 16.666.667 + imbalan kerja 45.000.000 + amortisasi 116.666.667 + alokasi 62.500.000 = 1.033.413.333.
- Lain-lain = 0 − 0 + 0 − 12.000.000 + 0 = -12.000.000. Laba usaha = 2.231.594.119.
- Penyusutan total (K-101) = register 178.125.000 + hak guna 300.564.676 + docking 326.666.667 + kapal 820.000.000 = 1.625.356.343; EBITDA = 3.856.950.462.
- Beban keuangan = pinjaman 65.000.000.000 × 9,5% ÷ 12 = 514.583.333 + rekening koran 0 + sewa 137.249.079 + akresi 3.033.333 − bunga diterima 20.000.000 = 634.865.746. Laba sebelum pajak = 1.596.728.374.
- PPh (K-83): max(0; 1.596.728.374 + 40.000.000) × 22% = 360.080.242; beban kini = 360.080.242 − 0 = 360.080.242. Pajak tangguhan 510.000.000 − 520.000.000 = -10.000.000. **Laba bersih = 1.246.648.131**. OCI = 0.

### Pajak dan modal kerja

| Kanal | Dasar piutang = neto − diperhitungkan | Piutang (K-90) | Cadangan | Dasar PPN = dasar piutang + penerimaan (K-80) |
|---|---|---|---|---|
| penumpang berjadwal | 9.570.000.000 − 2.398.082.500 = 7.171.917.500 | 1.797.606.419 | 8.988.032 | 11.968.082.500 |
| barang kendaraan dan pos | 6.827.760.000 − 1.033.560.000 = 5.794.200.000 | 6.224.092.258 | 124.481.845 | 6.827.760.000 |
| layanan publik bersubsidi | 453.000.000 − 41.748.000 = 411.252.000 | 147.254.748 | 1.472.547 | 494.748.000 |

- PPN keluaran = 19.290.590.500 × 11% = 2.121.964.955.
- Dasar pembelian non-bahan = 364.452.000 + 615.604.608 + 2.553.627.469 + 80.320.000 + 606.680.000 = 4.220.684.077.
- PPN masukan (K-81) = (bahan 4.594.689.046 + non-bahan 4.220.684.077 + belanja modal 1.500.000.000 + docking 0 + kapal 0 + pekerjaan pengembalian 0) × 11% × 90% = 1.021.221.939.
- Saldo PPN = 900.000.000 + 2.121.964.955 − 1.021.221.939 − setoran 900.000.000 = 1.100.743.016. Utang PPh = 600.000.000 + 360.080.242 − 350.000.000 − 0 = 610.080.242.
- Utang usaha = 4.594.689.046 × 1,099 × 30 ÷ 31 = 4.886.674.125; utang lain-lain = 4.220.684.077 × 1,099 × 30 ÷ 31 = 4.488.901.742; akrual = (364.452.000 + 3.169.232.077) × 6 ÷ 31 = 683.938.854.
- Imbalan kerja = 5.000.000.000 + 45.000.000 − 0 + 0 = 5.045.000.000; provisi umum = 250.000.000 + 0 − 0 = 250.000.000.
- Aset modal kerja (K-95) = piutang 8.168.953.425 − cadangan 134.942.425 + persediaan 931.494.977 + aset kontrak 1.320.154.839 + kompensasi 3.240.000.000 + kasbon 46.475.484 + klaim 0 + uang muka 5.000.000.000 + dibayar di muka 1.283.333.333 = 19.855.469.633.
- Liabilitas modal kerja (K-96) = utang usaha 4.886.674.125 + utang lain-lain 4.488.901.742 + akrual 683.938.854 + THR 2.545.416.667 + gaji 436.954.839 + BPJS 121.526.826 + bonus 281.208.333 + imbalan kerja 5.045.000.000 + PPh 610.080.242 + PPN 1.100.743.016 + provisi umum 250.000.000 + tiket di muka 2.439.830.500 + uang jaminan 900.000.000 + pungutan 530.604.000 + provisi pengembalian 610.533.333 = 24.931.412.476.

### Arus kas (K-103), rekening koran (K-71), dan neraca (K-102)

- Operasi = laba 1.246.648.131 + penyusutan 1.625.356.343 + pajak tangguhan -10.000.000 − (19.855.469.633 − 18.163.080.000) + (24.931.412.476 − 21.725.066.612) − pengukuran kembali 0 = 4.375.960.705.
- Investasi = −1.500.000.000 − 0 − 0 = -1.500.000.000. Pendanaan sebelum rekening koran = 0 − 1.000.000.000 − 242.750.921 − 0 = -1.242.750.921.
- Kas sebelum rekening koran = 12.000.000.000 + 4.375.960.705 + -1.500.000.000 + -1.242.750.921 = 13.633.209.785; penarikan (pelunasan) = 0. **Kas akhir = 13.633.209.785**; metode langsung memberi 13.633.209.785.
- Jumlah aset = kas + 19.855.469.633 + register 17.621.875.000 + AdP 1.500.000.000 + hak guna 15.929.927.832 + docking 5.473.333.333 + kapal 131.180.000.000 + pajak tangguhan 520.000.000 = **205.713.815.583**.
- Jumlah liabilitas = 24.931.412.476 + pinjaman 64.000.000.000 + rekening koran 0 + sewa 16.227.138.573 = 105.158.551.049. Ekuitas = 60.000.000.000 + 40.555.264.533 + (0) = 100.555.264.533. Jumlah = **205.713.815.583**.

## 4. Februari (2027-02)

### Kapasitas dan pendapatan E5

| Tipe | Tempat tersedia | Hari jual | Km per tempat per hari | Kapasitas (K-20) | Terjual (K-21) | Jam orang | Jam alat | Luas |
|---|---|---|---|---|---|---|---|---|
| kapasitas penumpang | 1.500 − 0 = 1.500 | 28 | 200 | 8.400.000 | 4.557.000 | 4.557 | 911 | 3.000 |
| kapasitas barang dan kendaraan | 200 − 0 = 200 | 27 | 180 | 972.000 | 552.000 | 1.656 | 552 | 6.000 |

Permintaan tidak melebihi kapasitas, jadi terjual = permintaan. Okupansi = 5.109.000 ÷ 9.372.000 = 0,545134.

| Tipe / kanal | Terjual × yield | Kotor (K-10) | Potongan (K-11) | Neto angkutan (K-14) |
|---|---|---|---|---|
| kapasitas penumpang / penumpang berjadwal | 4.025.000 × 1.550 | 6.238.750.000 | 249.550.000 | 5.989.200.000 |
| kapasitas penumpang / layanan publik bersubsidi | 532.000 × 500 | 266.000.000 | 0 | 266.000.000 |
| kapasitas barang dan kendaraan / barang kendaraan dan pos | 525.000 × 10.000 | 5.250.000.000 | 105.000.000 | 5.145.000.000 |
| kapasitas barang dan kendaraan / layanan publik bersubsidi | 27.000 × 3.500 | 94.500.000 | 0 | 94.500.000 |

| Nontarif (K-15) / kanal | Volume × tarif | Pendapatan |
|---|---|---|
| pendapatan tambahan penumpang / penumpang berjadwal | 16.100,00 × 35.000 | 563.500.000 |
| pendapatan tambahan penumpang / layanan publik bersubsidi | 2.128,00 × 10.000 | 21.280.000 |
| biaya administrasi dan penalti refund / penumpang berjadwal | 1.207,50 × 25.000 | 30.187.500 |
| biaya administrasi dan penalti refund / barang kendaraan dan pos | 105,00 × 50.000 | 5.250.000 |
| tiket kedaluwarsa tidak terpakai / penumpang berjadwal | 402,50 × 145.000 | 58.362.500 |
| tiket kedaluwarsa tidak terpakai / layanan publik bersubsidi | 53,20 × 50.000 | 2.660.000 |

| Kanal | Angkutan + nontarif = neto kanal (K-16) | Kompensasi (K-17) | Pendapatan bersih | Beban penjualan kanal (K-13) | Pungutan (K-19b) | Aset kontrak (K-19a) |
|---|---|---|---|---|---|---|
| penumpang berjadwal | 5.989.200.000 + 652.050.000 = 6.641.250.000 | 0 | 6.641.250.000 | 6.238.750.000 × 0,052 = 324.415.000 | 359.352.000 | 0 |
| barang kendaraan dan pos | 5.145.000.000 + 5.250.000 = 5.150.250.000 | 0 | 5.150.250.000 | 5.250.000.000 × 0,020 = 105.000.000 | 0 | 1.102.500.000 |
| layanan publik bersubsidi | 360.500.000 + 23.940.000 = 384.440.000 | 784.000.000 | 1.168.440.000 | 360.500.000 × 0,000 = 0 | 10.815.000 | 0 |

| Tiket di muka (K-18) | Saldo lalu | + Penerimaan | − Diperhitungkan | = Saldo |
|---|---|---|---|---|
| penumpang berjadwal | 2.398.082.500 | 3.328.373.125,00 | 4.062.269.062,50 | 1.664.186.562,50 |
| barang kendaraan dan pos | 0 | 779.625.000,00 | 779.625.000,00 | 0,00 |
| layanan publik bersubsidi | 41.748.000 | 70.658.000,00 | 77.077.000,00 | 35.329.000,00 |

- Piutang kompensasi (K-17): 3.240.000.000 + 784.000.000 − 2.400.000.000 = 1.624.000.000.
- Penyisihan pengembalian (K-17a): 5.000.000.000 × 330 ÷ 24.000 = 68.750.000; akresi 610.533.333 × 7% ÷ 12 = 3.561.444; saldo 610.533.333 + 68.750.000 + 3.561.444 − 0 = 682.844.778.
- Kompensasi penumpang (K-17b): 36.000.000. Uang jaminan (K-19): 900.000.000 + 0 − 0 − 15.000.000 = 885.000.000.

### Armada E6

| Kelas | Perjalanan | Unit tersedia × hari siap = unit-hari siap (K-118) | Unit-hari terpakai (K-119) | Awak | Km bermuatan → km total (K-120) | Jasa prasarana (K-124) | Tunjangan awak (K-124) | Servis (K-126) |
|---|---|---|---|---|---|---|---|---|
| armada penumpang | 268 | 6 × 26 = 156 | 134,00 | 108 | 26.800 → 28.510,64 | 385.685.596 | 107.951.686 | 355.025.294 |
| armada barang dan kendaraan | 268 | 4 × 25 = 100 | 89,33 | 88 | 16.080 → 17.478,26 | 662.009.689 | 134.939.608 | 324.608.129 |

- Utilisasi = 223,33 ÷ 256 = 0,872396. Premi awak (K-52) = 97.552.000. Kasbon = 242.891.294 × 5 ÷ 28 = 43.373.445.
- Perbaikan darurat 120.000.000; klaim pulih 84.000.000; piutang klaim = 84.000.000 × min(1; 45 ÷ 28) + sisa klaim bulan lalu 0 (0 × (45 − 28) ÷ 31) = 84.000.000 (K-127).

### Persediaan (K-24, K-26, K-27, K-121 sampai K-123)

| Bahan | Stok lalu | Pemakaian | Target = pemakaian berikut × hari ÷ hari kalender | Dibeli | Harga beli | Nilai beli | Harga rata-rata | Beban | Saldo Rp |
|---|---|---|---|---|---|---|---|---|---|
| makanan dan minuman penumpang | 2.058,00 | 9.114,00 | 13.800,00 × 7 ÷ 28 = 3.450,00 | 10.506,00 | 15.000 | 157.590.000 | 14.994,2673 | 136.657.752 | 51.730.222 |
| bahan bakar | 46.455,95 | 288.026,86 | 354.763,74 × 5 ÷ 28 = 63.350,67 | 304.921,59 | 13.080 | 3.988.374.339 | 13.008,0970 | 3.746.681.395 | 824.071.628 |
| komponen perawatan | 718,32 | 494,85 | 612,14 × 45 ÷ 28 = 983,79 | 760,31 | 450.000 | 342.140.780 | 446.667,5114 | 221.031.414 | 439.427.684 |

### Docking dan kapal kelolaan (K-128, K-128a)

| Kelas | Docking: lalu + bayar − amortisasi lama − baru | Saldo docking | Kapal: lalu + beli − penyusutan lama − baru | Nilai buku |
|---|---|---|---|---|
| armada penumpang | 2.053.333.333 + 0 − 146.666.667 − 0 | 1.906.666.667 | 77.480.000.000 + 21.000.000.000 − 520.000.000 − 87.500.000 | 97.872.500.000 |
| armada barang dan kendaraan | 3.420.000.000 + 0 − 180.000.000 − 0 | 3.240.000.000 | 53.700.000.000 + 0 − 300.000.000 − 0 | 53.400.000.000 |

### SDM (K-51 sampai K-58)

| Kelompok | Dasar upah | Gaji | Premi awak | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 8.320.000 | 2.397.824.000 | 97.552.000 | 181.653.333 | 181.653.333 | 229.755.136 | 3.088.437.803 | 356.482.286 | 98.466.487 | 1.928.320.000 | 356.320.000 |
| TIDAK_LANGSUNG | 5.616.000 | 235.872.000 | 0 | 18.720.000 | 18.720.000 | 23.677.056 | 296.989.056 | 33.696.000 | 10.147.310 | 198.720.000 | 36.720.000 |
| STAF_PABRIK | 14.560.000 | 218.400.000 | 0 | 18.200.000 | 18.200.000 | 20.115.360 | 274.915.360 | 31.200.000 | 8.620.869 | 193.200.000 | 35.700.000 |
| JUAL | 8.840.000 | 221.000.000 | 0 | 18.416.667 | 18.416.667 | 23.293.400 | 281.126.733 | 31.571.429 | 9.982.886 | 195.500.000 | 36.125.000 |
| UMUM | 16.640.000 | 332.800.000 | 0 | 27.733.333 | 55.466.667 | 28.709.120 | 444.709.120 | 47.542.857 | 12.303.909 | 294.400.000 | 108.800.000 |

### Aset register, sewa, biaya dibayar di muka (K-60 sampai K-65)

| Aset | Tujuan | Harga | Penyusutan | Akumulasi | AdP |
|---|---|---|---|---|---|
| dermaga dan terminal | PABRIK | 24.000.000.000 | 100.000.000 | 8.600.000.000 | 0 |
| peralatan terminal dan tiket | PABRIK | 3.000.000.000 | 50.000.000 | 1.900.000.000 | 0 |
| gangway dan peralatan sandar baru | PABRIK | 1.500.000.000 | 14.583.333 | 14.583.333 | 0 |
| kendaraan operasional | JUAL | 1.200.000.000 | 11.458.333 | 622.916.667 | 0 |
| peralatan kantor | UMUM | 800.000.000 | 16.666.667 | 433.333.333 | 0 |

- Sewa: bunga 16.227.138.573 × 10% ÷ 12 = 135.226.155; pokok 380.000.000 − bunga = 244.773.845; liabilitas akhir 15.982.364.728; nilai kini 18.033.880.564 ÷ 60 = penyusutan 300.564.676; aset hak guna akhir 15.629.363.156.
- Biaya dibayar di muka: 1.283.333.333 + 0 − 116.666.667 = 1.166.666.667.

### Pool E5 (K-29 sampai K-32)

Faktor serap 0,908557. Alokasi = (variabel + tetap × faktor serap) × porsi basis.

| Pool | Bagian dasar | Variabel | Tetap | Tidak terserap | Ke kapasitas penumpang | Ke kapasitas barang dan kendaraan | Bagian bertarif |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 89.096.717 | 17.819.343 | 71.277.373 | 6.517.788 | 60.568.514 | 22.010.415 | 0 |
| staf operasi | 82.474.608 | 0 | 82.474.608 | 7.541.692 | 54.960.453 | 19.972.462 | 0 |
| penyusutan aset operasi | 139.544.403 | 0 | 139.544.403 | 12.760.302 | 78.960.660 | 47.823.441 | 0 |
| listrik terminal | 80.560.960 | 32.224.384 | 48.336.576 | 4.420.022 | 47.420.289 | 28.720.649 | 88.419.682 |
| air dan utilitas | 15.105.180 | 6.042.072 | 9.063.108 | 828.754 | 12.733.935 | 1.542.491 | 10.289.649 |
| pemeliharaan peralatan | 40.280.480 | 12.084.144 | 28.196.336 | 2.578.346 | 23.480.747 | 14.221.387 | 66.314.761 |
| pemeliharaan terminal | 60.420.720 | 0 | 60.420.720 | 5.525.027 | 18.298.564 | 36.597.128 | 0 |
| kebersihan dan keamanan | 70.490.840 | 14.098.168 | 56.392.672 | 5.156.692 | 21.778.049 | 43.556.098 | 0 |
| keselamatan dan mutu | 30.210.360 | 0 | 30.210.360 | 2.762.514 | 24.482.254 | 2.965.592 | 0 |
| asuransi operasi | 25.175.300 | 0 | 25.175.300 | 2.302.095 | 14.245.346 | 8.627.859 | 0 |

Beban menganggur E5 = 50.393.233. Overhead tunai E5 = 536.658.094.

### Pool E6 (K-129 sampai K-132)

Faktor serap 0,969329. Alokasi = (variabel + tetap × faktor serap) × porsi basis.

| Pool | Bagian dasar | Variabel | Tetap | Tidak terserap | Ke armada penumpang | Ke armada barang dan kendaraan | Bagian bertarif |
|---|---|---|---|---|---|---|---|
| sdm tidak langsung | 207.892.339 | 41.578.468 | 166.313.871 | 5.101.062 | 113.705.652 | 89.085.625 | 0 |
| staf armada | 192.440.752 | 0 | 192.440.752 | 5.902.407 | 104.592.586 | 81.945.758 | 0 |
| penyusutan armada | 325.603.607 | 0 | 325.603.607 | 9.986.685 | 192.329.062 | 123.287.860 | 0 |
| asuransi armada | 292.033.480 | 0 | 292.033.480 | 8.957.045 | 172.499.702 | 110.576.732 | 0 |
| izin dan kelaikan | 55.385.660 | 0 | 55.385.660 | 1.698.750 | 32.715.461 | 20.971.449 | 0 |
| hangar galangan dan bengkel | 110.771.320 | 44.308.528 | 66.462.792 | 2.038.500 | 66.259.062 | 42.473.758 | 10.311.803 |
| sistem operasi | 70.490.840 | 0 | 70.490.840 | 2.162.045 | 41.637.859 | 26.690.935 | 0 |
| utilitas pool | 25.175.300 | 12.587.650 | 12.587.650 | 386.080 | 15.105.931 | 9.683.289 | 3.866.926 |
| rumah tangga pool | 15.105.180 | 0 | 15.105.180 | 463.295 | 8.209.747 | 6.432.138 | 0 |

Beban menganggur E6 = 36.695.870. Overhead tunai E6 = 2.430.469.217.

### Beban pokok (K-34, K-37, K-137)

| Tipe | Upah | Listrik langsung | Overhead | di antaranya bertarif | Beban pokok |
|---|---|---|---|---|---|
| kapasitas penumpang | 679.575.619 | 33.269.914 | 462.474.746 | 105.545.935 | 1.175.320.279 |
| kapasitas barang dan kendaraan | 246.955.722 | 16.120.248 | 285.515.680 | 59.478.157 | 548.591.650 |

Beban pokok E5 = 1.723.911.929 + makanan 136.657.752 + menganggur 50.393.233 + penyisihan 68.750.000 = **1.979.712.914**.

| Kelas | Upah awak | Bahan bakar | Komponen | Servis | Darurat | Tunjangan | Prasarana | Docking | Penyusutan kapal | Overhead | Beban pokok |
|---|---|---|---|---|---|---|---|---|---|---|---|
| armada penumpang | 1.191.254.581 | 1.891.432.662 | 127.347.759 | 355.025.294 | 0 | 107.951.686 | 385.685.596 | 146.666.667 | 607.500.000 | 755.695.226 | 5.568.559.471 |
| armada barang dan kendaraan | 970.651.881 | 1.855.248.733 | 93.683.655 | 324.608.129 | 120.000.000 | 134.939.608 | 662.009.689 | 180.000.000 | 300.000.000 | 516.686.111 | 5.157.827.806 |

Beban pokok E6 = 10.726.387.277 + menganggur 36.695.870 = **10.763.083.147**.

### Laba rugi (K-100)

- Pendapatan bersih 12.959.940.000 − beban pokok 12.742.796.061 = laba kotor 217.143.939; ÷ 536 perjalanan = 405.119,29. Perawatan per perjalanan = 2.289.797,58.
- Beban penjualan (K-44) = promosi 60.420.720 + SDM 281.126.733 + penyusutan 11.458.333 + kerugian piutang -26.187.176 + kanal 429.415.000 = 756.233.610.
- Beban umum (K-45) = tunai 365.545.356 + SDM 444.709.120 + penyusutan 16.666.667 + imbalan kerja 45.000.000 + amortisasi 116.666.667 + alokasi 62.500.000 = 1.051.087.809.
- Lain-lain = 15.000.000 − 80.000.000 + 15.000.000 − 36.000.000 + 84.000.000 = -2.000.000. Laba usaha = -1.592.177.481.
- Penyusutan total (K-101) = register 192.708.333 + hak guna 300.564.676 + docking 326.666.667 + kapal 907.500.000 = 1.727.439.676; EBITDA = 135.262.195.
- Beban keuangan = pinjaman 64.000.000.000 × 9,5% ÷ 12 = 506.666.667 + rekening koran 0 + sewa 135.226.155 + akresi 3.561.444 − bunga diterima 20.000.000 = 625.454.266. Laba sebelum pajak = -2.217.631.747.
- PPh (K-83): max(0; -620.903.373 + 80.000.000) × 22% = 0; beban kini = 0 − 360.080.242 = -360.080.242. Pajak tangguhan 520.000.000 − 530.000.000 = -10.000.000. **Laba bersih = -1.847.551.504**. OCI = 0.

### Pajak dan modal kerja

| Kanal | Dasar piutang = neto − diperhitungkan | Piutang (K-90) | Cadangan | Dasar PPN = dasar piutang + penerimaan (K-80) |
|---|---|---|---|---|
| penumpang berjadwal | 6.641.250.000 − 4.062.269.062 = 2.578.980.938 | 715.667.210 | 3.578.336 | 5.907.354.062 |
| barang kendaraan dan pos | 5.150.250.000 − 779.625.000 = 4.370.625.000 | 5.197.921.875 | 103.958.438 | 5.150.250.000 |
| layanan publik bersubsidi | 384.440.000 − 77.077.000 = 307.363.000 | 121.847.475 | 1.218.475 | 378.021.000 |

- PPN keluaran = 11.435.625.062 × 11% = 1.257.918.757.
- Dasar pembelian non-bahan = 365.545.356 + 536.658.094 + 2.430.469.217 + 60.420.720 + 429.415.000 = 3.822.508.387.
- PPN masukan (K-81) = (bahan 4.488.105.119 + non-bahan 3.822.508.387 + belanja modal 0 + docking 0 + kapal 21.000.000.000 + pekerjaan pengembalian 0) × 11% × 90% = 2.901.750.737.
- Saldo PPN = 1.100.743.016 + 1.257.918.757 − 2.901.750.737 − setoran 1.100.743.016 = -1.643.831.980. Utang PPh = 610.080.242 + -360.080.242 − 350.000.000 − 0 = -100.000.000.
- Utang usaha = 4.488.105.119 × 1,099 × 30 ÷ 28 = 5.284.743.778; utang lain-lain = 3.822.508.387 × 1,099 × 30 ÷ 28 = 4.501.003.626; akrual = (365.545.356 + 2.967.127.311) × 6 ÷ 28 = 714.144.143.
- Imbalan kerja = 5.045.000.000 + 45.000.000 − 60.000.000 + 0 = 5.030.000.000; provisi umum = 250.000.000 + 80.000.000 − 0 = 330.000.000.
- Aset modal kerja (K-95) = piutang 6.035.436.560 − cadangan 108.755.248 + persediaan 1.315.229.535 + aset kontrak 1.102.500.000 + kompensasi 1.624.000.000 + kasbon 43.373.445 + klaim 84.000.000 + uang muka 1.500.000.000 + dibayar di muka 1.166.666.667 = 12.762.450.959.
- Liabilitas modal kerja (K-96) = utang usaha 5.284.743.778 + utang lain-lain 4.501.003.626 + akrual 714.144.143 + THR 2.810.140.000 + gaji 500.492.571 + BPJS 139.521.459 + bonus 573.665.000 + imbalan kerja 5.030.000.000 + PPh -100.000.000 + PPN -1.643.831.980 + provisi umum 330.000.000 + tiket di muka 1.699.515.562 + uang jaminan 885.000.000 + pungutan 370.167.000 + provisi pengembalian 682.844.778 = 21.777.405.937.

### Arus kas (K-103), rekening koran (K-71), dan neraca (K-102)

- Operasi = laba -1.847.551.504 + penyusutan 1.727.439.676 + pajak tangguhan -10.000.000 − (12.762.450.959 − 19.855.469.633) + (21.777.405.937 − 24.931.412.476) − pengukuran kembali 0 = 3.808.900.307.
- Investasi = −0 − 0 − 21.000.000.000 = -21.000.000.000. Pendanaan sebelum rekening koran = 14.000.000.000 − 1.000.000.000 − 244.773.845 − 0 = 12.755.226.155.
- Kas sebelum rekening koran = 13.633.209.785 + 3.808.900.307 + -21.000.000.000 + 12.755.226.155 = 9.197.336.246; penarikan (pelunasan) = 0. **Kas akhir = 9.197.336.246**; metode langsung memberi 9.197.336.246.
- Jumlah aset = kas + 12.762.450.959 + register 18.929.166.667 + AdP 0 + hak guna 15.629.363.156 + docking 5.146.666.667 + kapal 151.272.500.000 + pajak tangguhan 530.000.000 = **213.467.483.694**.
- Jumlah liabilitas = 21.777.405.937 + pinjaman 77.000.000.000 + rekening koran 0 + sewa 15.982.364.728 = 114.759.770.665. Ekuitas = 60.000.000.000 + 38.707.713.029 + (0) = 98.707.713.029. Jumlah = **213.467.483.694**.

## 5. Maret (2027-03)

### Kapasitas dan pendapatan E5

| Tipe | Tempat tersedia | Hari jual | Km per tempat per hari | Kapasitas (K-20) | Terjual (K-21) | Jam orang | Jam alat | Luas |
|---|---|---|---|---|---|---|---|---|
| kapasitas penumpang | 1.750 − 250 = 1.500 | 31 | 200 | 9.300.000 | 6.900.000 | 6.900 | 1.380 | 3.000 |
| kapasitas barang dan kendaraan | 200 − 0 = 200 | 31 | 180 | 1.116.000 | 792.000 | 2.376 | 792 | 6.000 |

Permintaan tidak melebihi kapasitas, jadi terjual = permintaan. Okupansi = 7.692.000 ÷ 10.416.000 = 0,738479.

| Tipe / kanal | Terjual × yield | Kotor (K-10) | Potongan (K-11) | Neto angkutan (K-14) |
|---|---|---|---|---|
| kapasitas penumpang / penumpang berjadwal | 6.300.000 × 1.550 | 9.765.000.000 | 390.600.000 | 9.374.400.000 |
| kapasitas penumpang / layanan publik bersubsidi | 600.000 × 500 | 300.000.000 | 0 | 300.000.000 |
| kapasitas barang dan kendaraan / barang kendaraan dan pos | 756.000 × 10.000 | 7.560.000.000 | 151.200.000 | 7.408.800.000 |
| kapasitas barang dan kendaraan / layanan publik bersubsidi | 36.000 × 3.500 | 126.000.000 | 0 | 126.000.000 |

| Nontarif (K-15) / kanal | Volume × tarif | Pendapatan |
|---|---|---|
| pendapatan tambahan penumpang / penumpang berjadwal | 25.200,00 × 35.000 | 882.000.000 |
| pendapatan tambahan penumpang / layanan publik bersubsidi | 2.400,00 × 10.000 | 24.000.000 |
| biaya administrasi dan penalti refund / penumpang berjadwal | 1.890,00 × 25.000 | 47.250.000 |
| biaya administrasi dan penalti refund / barang kendaraan dan pos | 151,20 × 50.000 | 7.560.000 |
| tiket kedaluwarsa tidak terpakai / penumpang berjadwal | 630,00 × 145.000 | 91.350.000 |
| tiket kedaluwarsa tidak terpakai / layanan publik bersubsidi | 60,00 × 50.000 | 3.000.000 |

| Kanal | Angkutan + nontarif = neto kanal (K-16) | Kompensasi (K-17) | Pendapatan bersih | Beban penjualan kanal (K-13) | Pungutan (K-19b) | Aset kontrak (K-19a) |
|---|---|---|---|---|---|---|
| penumpang berjadwal | 9.374.400.000 + 1.020.600.000 = 10.395.000.000 | 0 | 10.395.000.000 | 9.765.000.000 × 0,052 = 507.780.000 | 562.464.000 | 0 |
| barang kendaraan dan pos | 7.408.800.000 + 7.560.000 = 7.416.360.000 | 0 | 7.416.360.000 | 7.560.000.000 × 0,020 = 151.200.000 | 0 | 1.433.961.290 |
| layanan publik bersubsidi | 426.000.000 + 27.000.000 = 453.000.000 | 840.000.000 | 1.293.000.000 | 426.000.000 × 0,000 = 0 | 12.780.000 | 0 |

| Tiket di muka (K-18) | Saldo lalu | + Penerimaan | − Diperhitungkan | = Saldo |
|---|---|---|---|---|
| penumpang berjadwal | 1.664.186.562 | 5.209.627.500,00 | 4.269.000.312,50 | 2.604.813.750,00 |
| barang kendaraan dan pos | 0 | 1.122.660.000,00 | 1.122.660.000,00 | 0,00 |
| layanan publik bersubsidi | 35.329.000 | 83.496.000,00 | 77.077.000,00 | 41.748.000,00 |

- Piutang kompensasi (K-17): 1.624.000.000 + 840.000.000 − 0 = 2.464.000.000.
- Penyisihan pengembalian (K-17a): 5.000.000.000 × 430 ÷ 24.000 = 89.583.333; akresi 682.844.778 × 7% ÷ 12 = 3.983.261; saldo 682.844.778 + 89.583.333 + 3.983.261 − 60.000.000 = 716.411.372.
- Kompensasi penumpang (K-17b): 8.000.000. Uang jaminan (K-19): 885.000.000 + 0 − 100.000.000 − 0 = 785.000.000.

### Armada E6

| Kelas | Perjalanan | Unit tersedia × hari siap = unit-hari siap (K-118) | Unit-hari terpakai (K-119) | Awak | Km bermuatan → km total (K-120) | Jasa prasarana (K-124) | Tunjangan awak (K-124) | Servis (K-126) |
|---|---|---|---|---|---|---|---|---|
| armada penumpang | 340 | 7 × 25 = 175 | 170,00 | 126 | 34.000 → 36.170,21 | 495.903.059 | 137.638.400 | 430.981.317 |
| armada barang dan kendaraan | 320 | 4 × 29 = 116 | 106,67 | 88 | 19.200 → 20.869,57 | 795.468.989 | 161.927.530 | 350.256.287 |

- Utilisasi = 276,67 ÷ 291 = 0,950745. Premi awak (K-52) = 119.600.000. Kasbon = 299.565.930 × 5 ÷ 31 = 48.317.085.
- Perbaikan darurat 0; klaim pulih 0; piutang klaim = 0 × min(1; 45 ÷ 31) + sisa klaim bulan lalu 42.000.000 (84.000.000 × (45 − 31) ÷ 28) = 42.000.000 (K-127).

### Persediaan (K-24, K-26, K-27, K-121 sampai K-123)

| Bahan | Stok lalu | Pemakaian | Target = pemakaian berikut × hari ÷ hari kalender | Dibeli | Harga beli | Nilai beli | Harga rata-rata | Beban | Saldo Rp |
|---|---|---|---|---|---|---|---|---|---|
| makanan dan minuman penumpang | 3.450,00 | 13.800,00 | 13.800,00 × 7 ÷ 31 = 3.116,13 | 13.466,13 | 15.500 | 208.725.000 | 15.396,8571 | 212.476.629 | 47.978.594 |
| bahan bakar | 63.350,67 | 354.763,74 | 354.763,74 × 5 ÷ 31 = 57.219,96 | 348.633,03 | 13.325 | 4.645.535.092 | 13.276,2699 | 4.709.939.120 | 759.667.600 |
| komponen perawatan | 983,79 | 612,14 | 612,14 × 45 ÷ 31 = 888,59 | 516,93 | 450.000 | 232.619.078 | 447.815,4034 | 274.124.337 | 397.922.425 |

### Docking dan kapal kelolaan (K-128, K-128a)

| Kelas | Docking: lalu + bayar − amortisasi lama − baru | Saldo docking | Kapal: lalu + beli − penyusutan lama − baru | Nilai buku |
|---|---|---|---|---|
| armada penumpang | 1.906.666.667 + 2.400.000.000 − 146.666.667 − 80.000.000 | 4.080.000.000 | 97.872.500.000 + 0 − 520.000.000 − 87.500.000 | 97.265.000.000 |
| armada barang dan kendaraan | 3.240.000.000 + 0 − 180.000.000 − 0 | 3.060.000.000 | 53.400.000.000 + 0 − 300.000.000 − 0 | 53.100.000.000 |

### SDM (K-51 sampai K-58)

| Kelompok | Dasar upah | Gaji | Premi awak | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 8.320.000 | 2.397.824.000 | 119.600.000 | 181.653.333 | 181.653.333 | 229.755.136 | 3.110.485.803 | 324.828.903 | 88.937.472 | 0 | 537.973.333 |
| TIDAK_LANGSUNG | 5.616.000 | 235.872.000 | 0 | 18.720.000 | 18.720.000 | 23.677.056 | 296.989.056 | 30.435.097 | 9.165.312 | 0 | 55.440.000 |
| STAF_PABRIK | 14.560.000 | 218.400.000 | 0 | 18.200.000 | 18.200.000 | 20.115.360 | 274.915.360 | 28.180.645 | 7.786.591 | 0 | 53.900.000 |
| JUAL | 8.840.000 | 221.000.000 | 0 | 18.416.667 | 18.416.667 | 23.293.400 | 281.126.733 | 28.516.129 | 9.016.800 | 0 | 54.541.667 |
| UMUM | 16.640.000 | 332.800.000 | 0 | 27.733.333 | 55.466.667 | 28.709.120 | 444.709.120 | 42.941.935 | 11.113.208 | 0 | 164.266.667 |

### Aset register, sewa, biaya dibayar di muka (K-60 sampai K-65)

| Aset | Tujuan | Harga | Penyusutan | Akumulasi | AdP |
|---|---|---|---|---|---|
| dermaga dan terminal | PABRIK | 24.000.000.000 | 100.000.000 | 8.700.000.000 | 0 |
| peralatan terminal dan tiket | PABRIK | 3.000.000.000 | 50.000.000 | 1.950.000.000 | 0 |
| gangway dan peralatan sandar baru | PABRIK | 1.500.000.000 | 14.583.333 | 29.166.667 | 0 |
| kendaraan operasional | JUAL | 1.200.000.000 | 11.458.333 | 634.375.000 | 0 |
| peralatan kantor | UMUM | 800.000.000 | 16.666.667 | 450.000.000 | 0 |

- Sewa: bunga 15.982.364.728 × 10% ÷ 12 = 133.186.373; pokok 380.000.000 − bunga = 246.813.627; liabilitas akhir 15.735.551.101; nilai kini 18.033.880.564 ÷ 60 = penyusutan 300.564.676; aset hak guna akhir 15.328.798.480.
- Biaya dibayar di muka: 1.166.666.667 + 0 − 116.666.667 = 1.050.000.000.

### Pool E5 (K-29 sampai K-32)

Faktor serap 1,000000. Alokasi = (variabel + tetap × faktor serap) × porsi basis.

| Pool | Bagian dasar | Variabel | Tetap | Tidak terserap | Ke kapasitas penumpang | Ke kapasitas barang dan kendaraan | Bagian bertarif |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 89.096.717 | 17.819.343 | 71.277.373 | 0 | 66.275.048 | 22.821.669 | 0 |
| staf operasi | 82.474.608 | 0 | 82.474.608 | 0 | 61.349.159 | 21.125.449 | 0 |
| penyusutan aset operasi | 139.544.403 | 0 | 139.544.403 | 0 | 88.660.808 | 50.883.594 | 0 |
| listrik terminal | 80.963.765 | 32.385.506 | 48.578.259 | 0 | 51.441.066 | 29.522.699 | 131.889.973 |
| air dan utilitas | 15.180.706 | 6.072.282 | 9.108.424 | 0 | 13.617.638 | 1.563.068 | 15.569.332 |
| pemeliharaan peralatan | 40.481.882 | 12.144.565 | 28.337.318 | 0 | 25.720.533 | 14.761.349 | 98.917.480 |
| pemeliharaan terminal | 60.722.824 | 0 | 60.722.824 | 0 | 20.240.941 | 40.481.882 | 0 |
| kebersihan dan keamanan | 70.843.294 | 14.168.659 | 56.674.635 | 0 | 23.614.431 | 47.228.863 | 0 |
| keselamatan dan mutu | 30.361.412 | 0 | 30.361.412 | 0 | 27.235.276 | 3.126.136 | 0 |
| asuransi operasi | 25.301.176 | 0 | 25.301.176 | 0 | 16.075.333 | 9.225.843 | 0 |

Beban menganggur E5 = 0. Overhead tunai E5 = 644.104.195.

### Pool E6 (K-129 sampai K-132)

Faktor serap 1,000000. Alokasi = (variabel + tetap × faktor serap) × porsi basis.

| Pool | Bagian dasar | Variabel | Tetap | Tidak terserap | Ke armada penumpang | Ke armada barang dan kendaraan | Bagian bertarif |
|---|---|---|---|---|---|---|---|
| sdm tidak langsung | 207.892.339 | 41.578.468 | 166.313.871 | 0 | 114.847.574 | 93.044.765 | 0 |
| staf armada | 192.440.752 | 0 | 192.440.752 | 0 | 106.311.534 | 86.129.218 | 0 |
| penyusutan armada | 325.603.607 | 0 | 325.603.607 | 0 | 195.809.729 | 129.793.878 | 0 |
| asuransi armada | 318.794.824 | 0 | 318.794.824 | 0 | 191.715.100 | 127.079.724 | 0 |
| izin dan kelaikan | 55.662.588 | 0 | 55.662.588 | 0 | 33.474.065 | 22.188.523 | 0 |
| hangar galangan dan bengkel | 111.325.177 | 44.530.071 | 66.795.106 | 0 | 66.948.130 | 44.377.046 | 11.780.228 |
| sistem operasi | 70.843.294 | 0 | 70.843.294 | 0 | 42.603.356 | 28.239.939 | 0 |
| utilitas pool | 25.301.176 | 12.650.588 | 12.650.588 | 0 | 15.215.484 | 10.085.692 | 4.417.585 |
| rumah tangga pool | 15.180.706 | 0 | 15.180.706 | 0 | 8.386.395 | 6.794.311 | 0 |

Beban menganggur E6 = 0. Overhead tunai E6 = 2.685.915.231.

### Beban pokok (K-34, K-37, K-137)

| Tipe | Upah | Listrik langsung | Overhead | di antaranya bertarif | Beban pokok |
|---|---|---|---|---|---|
| kapasitas penumpang | 694.125.228 | 50.627.654 | 554.842.102 | 160.611.868 | 1.299.594.984 |
| kapasitas barang dan kendaraan | 239.020.513 | 23.244.697 | 326.505.469 | 85.764.916 | 588.770.679 |

Beban pokok E5 = 1.888.365.663 + makanan 212.476.629 + menganggur 0 + penyisihan 89.583.333 = **2.190.425.625**.

| Kelas | Upah awak | Bahan bakar | Komponen | Servis | Darurat | Tunjangan | Prasarana | Docking | Penyusutan kapal | Overhead | Beban pokok |
|---|---|---|---|---|---|---|---|---|---|---|---|
| armada penumpang | 1.281.985.270 | 2.449.048.082 | 161.975.784 | 430.981.317 | 0 | 137.638.400 | 495.903.059 | 226.666.667 | 607.500.000 | 785.052.321 | 6.576.750.901 |
| armada barang dan kendaraan | 895.354.792 | 2.260.891.038 | 112.148.553 | 350.256.287 | 0 | 161.927.530 | 795.468.989 | 180.000.000 | 300.000.000 | 554.189.955 | 5.610.237.144 |

Beban pokok E6 = 12.186.988.045 + menganggur 0 = **12.186.988.045**.

### Laba rugi (K-100)

- Pendapatan bersih 19.104.360.000 − beban pokok 14.377.413.670 = laba kotor 4.726.946.330; ÷ 660 perjalanan = 7.162.039,89. Perawatan per perjalanan = 2.215.194,86.
- Beban penjualan (K-44) = promosi 91.084.235 + SDM 281.126.733 + penyusutan 11.458.333 + kerugian piutang 35.481.098 + kanal 658.980.000 = 1.078.130.400.
- Beban umum (K-45) = tunai 367.373.083 + SDM 444.709.120 + penyusutan 16.666.667 + imbalan kerja 45.000.000 + amortisasi 116.666.667 + alokasi 62.500.000 = 1.052.915.536.
- Lain-lain = 0 − 0 + 0 − 8.000.000 + 0 = -8.000.000. Laba usaha = 2.587.900.394.
- Penyusutan total (K-101) = register 192.708.333 + hak guna 300.564.676 + docking 406.666.667 + kapal 907.500.000 = 1.807.439.676; EBITDA = 4.395.340.070.
- Beban keuangan = pinjaman 77.000.000.000 × 9,5% ÷ 12 = 609.583.333 + rekening koran 0 + sewa 133.186.373 + akresi 3.983.261 − bunga diterima 20.000.000 = 726.752.967. Laba sebelum pajak = 1.861.147.427.
- PPh (K-83): max(0; 1.240.244.054 + 120.000.000) × 22% = 299.253.692; beban kini = 299.253.692 − 0 = 299.253.692. Pajak tangguhan 530.000.000 − 545.000.000 = -15.000.000. **Laba bersih = 1.576.893.735**. OCI = -20.000.000.

### Pajak dan modal kerja

| Kanal | Dasar piutang = neto − diperhitungkan | Piutang (K-90) | Cadangan | Dasar PPN = dasar piutang + penerimaan (K-80) |
|---|---|---|---|---|
| penumpang berjadwal | 10.395.000.000 − 4.269.000.312 = 6.125.999.688 | 1.535.452.180 | 7.677.261 | 11.335.627.188 |
| barang kendaraan dan pos | 7.416.360.000 − 1.122.660.000 = 6.293.700.000 | 6.760.651.935 | 135.213.039 | 7.416.360.000 |
| layanan publik bersubsidi | 453.000.000 − 77.077.000 = 375.923.000 | 134.604.687 | 1.346.047 | 459.419.000 |

- PPN keluaran = 19.211.406.188 × 11% = 2.113.254.681.
- Dasar pembelian non-bahan = 367.373.083 + 644.104.195 + 2.685.915.231 + 91.084.235 + 658.980.000 = 4.447.456.744.
- PPN masukan (K-81) = (bahan 5.086.879.170 + non-bahan 4.447.456.744 + belanja modal 0 + docking 2.400.000.000 + kapal 0 + pekerjaan pengembalian 60.000.000) × 11% × 90% = 1.187.439.255.
- Saldo PPN = -1.643.831.980 + 2.113.254.681 − 1.187.439.255 − setoran 0 = -718.016.555. Utang PPh = -100.000.000 + 299.253.692 − 350.000.000 − 600.000.000 = -750.746.308.
- Utang usaha = 5.086.879.170 × 1,099 × 30 ÷ 31 = 5.410.142.137; utang lain-lain = 4.447.456.744 × 1,099 × 30 ÷ 31 = 4.730.085.447; akrual = (367.373.083 + 3.330.019.426) × 6 ÷ 31 = 715.624.357.
- Imbalan kerja = 5.030.000.000 + 45.000.000 − 0 + 20.000.000 = 5.095.000.000; provisi umum = 330.000.000 + 0 − 30.000.000 = 300.000.000.
- Aset modal kerja (K-95) = piutang 8.430.708.802 − cadangan 144.236.346 + persediaan 1.205.568.619 + aset kontrak 1.433.961.290 + kompensasi 2.464.000.000 + kasbon 48.317.085 + klaim 42.000.000 + uang muka 1.600.000.000 + dibayar di muka 1.050.000.000 = 16.130.319.450.
- Liabilitas modal kerja (K-96) = utang usaha 5.410.142.137 + utang lain-lain 4.730.085.447 + akrual 715.624.357 + THR 0 + gaji 454.902.710 + BPJS 126.019.383 + bonus 866.121.667 + imbalan kerja 5.095.000.000 + PPh -750.746.308 + PPN -718.016.555 + provisi umum 300.000.000 + tiket di muka 2.646.561.750 + uang jaminan 785.000.000 + pungutan 575.244.000 + provisi pengembalian 716.411.372 = 20.952.349.958.

### Arus kas (K-103), rekening koran (K-71), dan neraca (K-102)

- Operasi = laba 1.576.893.735 + penyusutan 1.807.439.676 + pajak tangguhan -15.000.000 − (16.130.319.450 − 12.762.450.959) + (20.952.349.958 − 21.777.405.937) − pengukuran kembali 20.000.000 = -843.591.060.
- Investasi = −0 − 2.400.000.000 − 0 = -2.400.000.000. Pendanaan sebelum rekening koran = 0 − 1.000.000.000 − 246.813.627 − 3.000.000.000 = -4.246.813.627.
- Kas sebelum rekening koran = 9.197.336.246 + -843.591.060 + -2.400.000.000 + -4.246.813.627 = 1.706.931.559; penarikan (pelunasan) = 4.293.068.441. **Kas akhir = 6.000.000.000**; metode langsung memberi 6.000.000.000.
- Jumlah aset = kas + 16.130.319.450 + register 18.736.458.333 + AdP 0 + hak guna 15.328.798.480 + docking 7.140.000.000 + kapal 150.365.000.000 + pajak tangguhan 545.000.000 = **214.245.576.264**.
- Jumlah liabilitas = 20.952.349.958 + pinjaman 76.000.000.000 + rekening koran 4.293.068.441 + sewa 15.735.551.101 = 116.980.969.500. Ekuitas = 60.000.000.000 + 37.284.606.764 + (-20.000.000) = 97.264.606.764. Jumlah = **214.245.576.264**.

## 6. Ringkasan pos laporan

| Pos | Label | Januari | Februari | Maret |
|---|---|---|---|---|
| L1.13.PPH_YTD | PPh badan tahun berjalan | 360.080.242 | 0 | 299.253.692 |
| L1.13.PPH | Beban PPh badan bulan ini | 360.080.242 | -360.080.242 | 299.253.692 |
| L1.13.PAJAK_TANGGUHAN | Beban (manfaat) pajak tangguhan | -10.000.000 | -10.000.000 | -15.000.000 |
| L1.13.UTANG_PPH | Utang (lebih bayar) PPh badan | 610.080.242 | -100.000.000 | -750.746.308 |
| L1.13.PPH_FINAL | Beban PPh final | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | Utang (dibayar di muka) PPh final | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | PPN keluaran | 2.121.964.955 | 1.257.918.757 | 2.113.254.681 |
| L1.13.DASAR_BELI_LAIN | Pembelian non-bahan kena PPN | 4.220.684.077 | 3.822.508.387 | 4.447.456.744 |
| L1.13.PPN_MASUKAN | PPN masukan | 1.021.221.939 | 2.901.750.737 | 1.187.439.255 |
| L1.13.SETOR_PPN | Setoran PPN | 900.000.000 | 1.100.743.016 | 0 |
| L1.13.SALDO_PPN | Saldo PPN kurang (lebih) bayar | 1.100.743.016 | -1.643.831.980 | -718.016.555 |
| L1.13.OCI_UKUR_ULANG | OCI pengukuran kembali imbalan kerja | 0 | 0 | -20.000.000 |
| L1.13.OCI_LINDUNG | OCI lindung nilai arus kas | 0 | 0 | 0 |
| L1.13.OCI | Penghasilan komprehensif lain | 0 | 0 | -20.000.000 |
| L1.13.AKUM_OCI | Akumulasi penghasilan komprehensif lain | 0 | 0 | -20.000.000 |
| L1.13.MODAL | Modal disetor | 60.000.000.000 | 60.000.000.000 | 60.000.000.000 |
| L1.13.SALDO_LABA | Saldo laba | 40.555.264.533 | 38.707.713.029 | 37.284.606.764 |
| L1.15.PENDAPATAN | Pendapatan bersih | 17.690.760.000 | 12.959.940.000 | 19.104.360.000 |
| L1.15.HPP | Beban pokok penjualan | 13.447.037.622 | 12.742.796.061 | 14.377.413.670 |
| L1.15.LABA_KOTOR | Laba kotor | 4.243.722.378 | 217.143.939 | 4.726.946.330 |
| L1.15.BEBAN_JUAL | Beban penjualan | 966.714.925 | 756.233.610 | 1.078.130.400 |
| L1.15.BEBAN_UMUM | Beban umum dan administrasi | 1.033.413.333 | 1.051.087.809 | 1.052.915.536 |
| L1.15.LAIN | Pendapatan (beban) lain-lain | -12.000.000 | -2.000.000 | -8.000.000 |
| L1.15.EBIT | Laba usaha | 2.231.594.119 | -1.592.177.481 | 2.587.900.394 |
| L1.15.PENY_TOTAL | Penyusutan | 1.625.356.343 | 1.727.439.676 | 1.807.439.676 |
| L1.15.EBITDA | Laba usaha sebelum penyusutan (EBITDA) | 3.856.950.462 | 135.262.195 | 4.395.340.070 |
| L1.15.KEUANGAN | Beban keuangan bersih | 634.865.746 | 625.454.266 | 726.752.967 |
| L1.15.LSP | Laba sebelum pajak | 1.596.728.374 | -2.217.631.747 | 1.861.147.427 |
| L1.15.LABA_BERSIH | Laba bersih | 1.246.648.131 | -1.847.551.504 | 1.576.893.735 |
| L1.15.LABA_KOMPREHENSIF | Laba komprehensif | 1.246.648.131 | -1.847.551.504 | 1.556.893.735 |
| L1.15.KAS | Kas dan setara kas | 13.633.209.785 | 9.197.336.246 | 6.000.000.000 |
| L1.15.MK_ASET | Aset modal kerja | 19.855.469.633 | 12.762.450.959 | 16.130.319.450 |
| L1.15.MK_LIAB | Liabilitas modal kerja | 24.931.412.476 | 21.777.405.937 | 20.952.349.958 |
| L1.15.TOTAL_ASET | Jumlah aset | 205.713.815.583 | 213.467.483.694 | 214.245.576.264 |
| L1.15.TOTAL_LIAB | Jumlah liabilitas | 105.158.551.049 | 114.759.770.665 | 116.980.969.500 |
| L1.15.EKUITAS | Ekuitas | 100.555.264.533 | 98.707.713.029 | 97.264.606.764 |
| L1.15.AK_OPERASI | Arus kas operasi | 4.375.960.705 | 3.808.900.307 | -843.591.060 |
| L1.15.AK_INVESTASI | Arus kas investasi | -1.500.000.000 | -21.000.000.000 | -2.400.000.000 |
| L1.15.AK_PENDANAAN_DASAR | Arus kas pendanaan sebelum rekening koran | -1.242.750.921 | 12.755.226.155 | -4.246.813.627 |
| L1.15.AK_PENDANAAN | Arus kas pendanaan | -1.242.750.921 | 12.755.226.155 | 46.254.814 |
| L1.15.ARUS_KAS_BERSIH | Arus kas bersih | 1.633.209.785 | -4.435.873.538 | -3.197.336.246 |

## 7. Saldo akun TB (debit positif, kredit negatif; akun yang nol di ketiga bulan tidak ditampilkan)

| Akun | Januari | Februari | Maret |
|---|---|---|---|
| KAS | 13.633.209.785 | 9.197.336.246 | 6.000.000.000 |
| PIUTANG | 8.168.953.425 | 6.035.436.560 | 8.430.708.802 |
| CKPN | -134.942.425 | -108.755.248 | -144.236.346 |
| UM_BELI | 5.000.000.000 | 1.500.000.000 | 1.600.000.000 |
| PREPAID | 1.283.333.333 | 1.166.666.667 | 1.050.000.000 |
| PPH25 | 350.000.000 | 700.000.000 | 1.050.000.000 |
| PPN_MASUK | 1.021.221.939 | 3.922.972.676 | 5.110.411.932 |
| ASET_TETAP | 29.000.000.000 | 30.500.000.000 | 30.500.000.000 |
| AKUM | -11.378.125.000 | -11.570.833.333 | -11.763.541.667 |
| ADP | 1.500.000.000 | 0 | 0 |
| ROU | 15.929.927.832 | 15.629.363.156 | 15.328.798.480 |
| UTANG_USAHA | -4.886.674.125 | -5.284.743.778 | -5.410.142.137 |
| UTANG_LAIN | -4.488.901.742 | -4.501.003.626 | -4.730.085.447 |
| UM_JUAL | -2.439.830.500 | -1.699.515.563 | -2.646.561.750 |
| AKRUAL | -683.938.854 | -714.144.143 | -715.624.357 |
| UTANG_THR | -2.545.416.667 | -2.810.140.000 | 0 |
| UTANG_GAJI | -436.954.839 | -500.492.571 | -454.902.710 |
| UTANG_BPJS | -121.526.826 | -139.521.459 | -126.019.383 |
| ASET_PAJAK_TANGGUHAN | 520.000.000 | 530.000.000 | 545.000.000 |
| UTANG_BONUS | -281.208.333 | -573.665.000 | -866.121.667 |
| LIAB_IMBALAN | -5.045.000.000 | -5.030.000.000 | -5.095.000.000 |
| UTANG_PPH | -960.080.242 | -600.000.000 | -299.253.692 |
| UTANG_PPN | -2.121.964.955 | -2.279.140.696 | -4.392.395.377 |
| UTANG_BANK | -64.000.000.000 | -77.000.000.000 | -80.293.068.441 |
| LIAB_SEWA | -16.227.138.573 | -15.982.364.728 | -15.735.551.101 |
| PROVISI | -250.000.000 | -330.000.000 | -300.000.000 |
| MODAL | -60.000.000.000 | -60.000.000.000 | -60.000.000.000 |
| AKUM_OCI | 0 | 0 | 20.000.000 |
| SALDO_LABA | -40.555.264.533 | -38.707.713.029 | -37.284.606.764 |
| GAJI_POKOK | 3.274.900.000 | 6.680.796.000 | 10.086.692.000 |
| UPAH_HARIAN | 111.500.000 | 209.052.000 | 328.652.000 |
| THR | 254.541.667 | 519.265.000 | 783.988.333 |
| BONUS | 281.208.333 | 573.665.000 | 866.121.667 |
| BPJS_KES | 117.780.000 | 239.599.200 | 361.418.400 |
| BPJS_JHT | 113.016.500 | 230.553.660 | 348.090.820 |
| BPJS_JKK | 16.494.300 | 33.648.372 | 50.802.444 |
| BPJS_JKM | 9.163.500 | 18.693.540 | 28.223.580 |
| BPJS_JP | 57.490.000 | 116.999.600 | 176.509.200 |
| IMBALAN | 45.000.000 | 90.000.000 | 135.000.000 |
| PROMOSI | 80.320.000 | 140.740.720 | 231.824.955 |
| CKPN_BEBAN | -2.057.575 | -28.244.752 | 7.236.346 |
| PENY | 178.125.000 | 370.833.333 | 563.541.667 |
| PENY_ROU | 300.564.676 | 601.129.352 | 901.694.028 |
| BUNGA_SEWA | 137.249.079 | 272.475.234 | 405.661.607 |
| BUNGA_BANK | 514.583.333 | 1.021.250.000 | 1.630.833.333 |
| PDPT_BUNGA | -20.000.000 | -40.000.000 | -60.000.000 |
| LAIN_LAIN | 0 | -30.000.000 | -30.000.000 |
| PROVISI_BEBAN | 0 | 80.000.000 | 80.000.000 |
| PAJAK_KINI | 360.080.242 | 0 | 299.253.692 |
| PAJAK_TANGGUHAN | -10.000.000 | -20.000.000 | -35.000.000 |
| JASA_MANAJEMEN | 62.500.000 | 125.000.000 | 187.500.000 |
| AMORT_PREPAID | 116.666.667 | 233.333.333 | 350.000.000 |
| PENJUALAN | -16.376.000.000 | -28.225.250.000 | -45.976.250.000 |
| POTONGAN | 498.800.000 | 853.350.000 | 1.395.150.000 |
| PERS_BAHAN | 30.797.974 | 51.730.222 | 47.978.594 |
| HPP | 191.552.026 | 328.209.778 | 540.686.406 |
| IDLE | 0 | 87.089.103 | 87.089.103 |
| ENERGI | 67.898.512 | 117.288.674 | 191.161.025 |
| JUAL_KHUSUS | 606.680.000 | 1.036.095.000 | 1.695.075.000 |
| GA_SEWA_KANTOR | 60.240.000 | 120.660.720 | 181.383.544 |
| GA_UTIL_KANTOR | 20.080.000 | 40.220.240 | 60.461.181 |
| GA_KOMUNIKASI | 15.060.000 | 30.165.180 | 45.345.886 |
| GA_ATK | 10.040.000 | 20.110.120 | 30.230.591 |
| GA_PERJALANAN | 30.120.000 | 60.330.360 | 90.691.772 |
| GA_PROFESIONAL | 120.480.000 | 241.321.440 | 362.767.087 |
| GA_IZIN | 25.100.000 | 50.275.300 | 75.576.477 |
| GA_ASURANSI | 15.060.000 | 30.165.180 | 45.345.886 |
| GA_TI | 60.240.000 | 120.660.720 | 181.383.544 |
| GA_BANK | 8.032.000 | 16.088.096 | 24.184.472 |
| K17_PIUT_KOMPENSASI | 3.240.000.000 | 1.624.000.000 | 2.464.000.000 |
| K17_PROVISI_PEML | -610.533.333 | -682.844.778 | -716.411.372 |
| K17_PDPT_KOMPENSASI | -840.000.000 | -1.624.000.000 | -2.464.000.000 |
| K17_BEBAN_PEML_PERIODIK | 87.500.000 | 156.250.000 | 245.833.333 |
| K17_BEBAN_AKRESI_PROVISI | 3.033.333 | 6.594.778 | 10.578.039 |
| K17_BEBAN_DENDA | 12.000.000 | 48.000.000 | 56.000.000 |
| K5_OPS_LISTRIK | 201.522.880 | 370.503.522 | 583.357.259 |
| K5_OPS_AIR | 29.381.056 | 54.775.885 | 85.525.922 |
| K5_OPS_PEML_ALAT | 131.062.160 | 237.657.401 | 377.056.763 |
| K5_OPS_PEML_BANG | 60.240.000 | 120.660.720 | 181.383.544 |
| K5_OPS_KEBERSIHAN | 70.280.000 | 140.770.840 | 211.614.134 |
| K5_OPS_MUTU | 30.120.000 | 60.330.360 | 90.691.772 |
| K5_OPS_ASURANSI | 25.100.000 | 50.275.300 | 75.576.477 |
| K5_PDPT_LAYANAN | -973.560.000 | -1.654.800.000 | -2.709.960.000 |
| K5_JAMINAN | -900.000.000 | -885.000.000 | -785.000.000 |
| K5_UTANG_PUNGUT | -530.604.000 | -370.167.000 | -575.244.000 |
| K5_ASET_KONTRAK | 1.320.154.839 | 1.102.500.000 | 1.433.961.290 |
| ARM_PDPT_KLAIM | 0 | -84.000.000 | -84.000.000 |
| ARM_PERS_OPS | 900.697.003 | 1.263.499.313 | 1.157.590.025 |
| ARM_UM_OPS | 46.475.484 | 43.373.445 | 48.317.085 |
| ARM_PIUTANG_KLAIM | 0 | 84.000.000 | 42.000.000 |
| ARM_DOCKING | 5.473.333.333 | 5.146.666.667 | 7.140.000.000 |
| ARM_BBM | 4.312.641.867 | 8.059.323.262 | 12.769.262.382 |
| ARM_BAHAN_AWAT | 263.080.177 | 484.111.591 | 758.235.929 |
| ARM_SERVIS | 729.961.869 | 1.409.595.292 | 2.190.832.896 |
| ARM_DARURAT | 0 | 120.000.000 | 120.000.000 |
| ARM_UJ | 288.148.000 | 531.039.294 | 830.605.224 |
| ARM_RUTE | 1.240.944.000 | 2.288.639.285 | 3.580.011.333 |
| ARM_AMORT_DOCKING | 326.666.667 | 653.333.333 | 1.060.000.000 |
| ARM_ASET_UNIT | 131.180.000.000 | 151.272.500.000 | 150.365.000.000 |
| ARM_PENY_UNIT | 820.000.000 | 1.727.500.000 | 2.635.000.000 |
| OVH_ARM_ASURANSI | 291.160.000 | 583.193.480 | 901.988.304 |
| OVH_ARM_IZIN | 55.220.000 | 110.605.660 | 166.268.248 |
| OVH_ARM_BENGKEL | 121.684.800 | 242.767.923 | 365.873.327 |
| OVH_ARM_TELEMATIKA | 70.280.000 | 140.770.840 | 211.614.134 |
| OVH_ARM_UTILITAS | 29.316.800 | 58.359.026 | 88.077.788 |
| OVH_ARM_RT | 15.060.000 | 30.165.180 | 45.345.886 |

## 8. Pemeriksaan sendiri

89 identitas dihitung dengan pecahan penuh; yang tidak nol: 0. Isinya: neraca seimbang, kas metode tidak langsung sama dengan metode langsung, mutasi tiap persediaan, docking, kapal, tiket di muka, uang jaminan, provisi, dan piutang kompensasi menutup, pool kedua engine habis teralokasi ditambah beban menganggur, biaya bersama habis terbagi 30 : 70, akun neraca TB berjumlah nol, dan akun laba rugi TB tanpa IDLE (akun HPP berisi biaya makanan saja) sama dengan minus laba kumulatif.
