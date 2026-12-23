# KUNCI OPS-43: terminal bongkar muat curah dan umum (REKAAN)

Dihitung dari `KEBIJAKAN.md` OPS-43 dan `masukan/*.csv` apa adanya, tanpa rumus registry atau keluaran mesin. Semua angka rekaan. Rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh dan hanya `kunci.csv` dibulatkan ke rupiah. Skrip: `/home/claude/skenario_ops43/kunci/hitung.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Sebuah terminal rekaan menjual tiga kapasitas: dermaga tambat (meter-jam), alat bongkar muat (jam alat), dan lapangan penumpukan (m²-hari). Dermaga ditagih menurut GT per etmal dan lapangan menurut hari tumpuk sesudah hari bebas. Pemakaian alat tidak ditagih sendiri; imbalannya ada di tarif bongkar muat per ton. Selain itu ada jasa kapal per kunjungan serta timbang dan gerbang per truk. Pelanggannya pemilik barang kontrak (diskon nota, bayar 30 hari, membayar di muka Rp300 juta di Januari) dan pemilik barang spot (komisi 1,5%, bayar 14 hari).

Februari ramai: permintaan lapangan melebihi kapasitas dan dipenuhi pro rata. Maret sepi: lapangan tutup 2 hari, okupansi di bawah normal, dan timbul beban kapasitas menganggur. Upah naik 4% di Februari. Perlengkapan lapangan baru siap pakai Februari, alat angkat disewa mulai Februari, kendaraan operasional dilepas Maret. THR dan dividen dibayar Maret. Rekening koran lunas di Januari.

## 2. Angka masukan

| Bulan | Hari kalender | Hari libur | Indeks inflasi (K-07) | Indeks upah |
|---|---|---|---|---|
| Januari | 31 | 6 | 1,004 | 1 |
| Februari | 28 | 5 | 1,007012 | 1,04 |
| Maret | 31 | 5 | 1,01204706 | 1,04 |

| Tipe | Kapasitas fisik | Jam operasi/hari | Luas per satuan | Jam turun Jan/Feb/Mar | Jam henti Jan/Feb/Mar | Porsi henti pelanggan | Hari tutup Jan/Feb/Mar |
|---|---|---|---|---|---|---|---|
| dermaga tambat | 250 | 24 | 20 | 0 / 24 / 0 | 0 / 0 / 0 | 0% | 0 / 0 / 0 |
| alat bongkar muat | 3 | 20 | 200 | 40 / 25 / 60 | 30 / 20 / 35 | 40% | 0 / 0 / 0 |
| lapangan penumpukan | 12.000 | 1 | 1 | 0 / 0 / 0 | 0 / 0 / 0 | 0% | 0 / 0 / 2 |

| Pelanggan | Tambat per GT-etmal | Hari bebas | Porsi hari lanjut | Tumpuk dasar / lanjut | Jasa kapal | Bongkar muat per ton | Gerbang per truk | Hari belum bernota | DSO | Cadangan | Komisi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| pemilik barang kontrak | 110 | 3 | 30% | 1.500 / 3.000 | 3.000.000 | 15.000 | 50.000 | 4 | 30 | 1% | 0% |
| pemilik barang spot | 130 | 2 | 40% | 1.800 / 3.600 | 3.500.000 | 18.000 | 60.000 | 2 | 14 | 2,5% | 1,5% |

Pola kunjungan: 30 jam tambat × 120 meter per kapal; 65 GT per meter; 24 jam per etmal. Alat: 120 ton per jam; regu 4 orang + 0,3 jam mekanik; solar 20 liter × Rp13.000; suku cadang 0,5 × Rp250.000 per jam. Lapangan: 2 ton per m², dwell 7 hari. Truk 30 ton. Air 20 ton per kunjungan. TKBM Rp6.000 per ton; tarif jam harian Rp25.000.

| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Faktor THR | Faktor bonus |
|---|---|---|---|---|---|---|
| LANGSUNG | 14 | 5.000.000 | 600.000 | 10% | 1 | 1 |
| TIDAK_LANGSUNG | 8 | 4.500.000 | 400.000 | 5% | 1 | 1 |
| STAF_PABRIK | 6 | 9.000.000 | 1.500.000 | 0% | 1 | 1 |
| JUAL | 4 | 7.000.000 | 1.500.000 | 0% | 1 | 1 |
| UMUM | 8 | 10.000.000 | 2.500.000 | 0% | 1 | 2 |

Seluruh masukan lain dipakai persis seperti di `masukan/isian.csv`; tiap baris isian terbukti terbaca oleh skrip.

Neraca pembuka 31 Des 2026: kas 1.500.000.000 + aset modal kerja 3.753.100.000 + aset tetap neto 19.734.000.000 + pajak tangguhan 8.000.000 = **24.995.100.000**; liabilitas modal kerja 1.934.939.421 + pinjaman 8.300.000.000 = **10.234.939.421**; ekuitas 10.000.000.000 + 4.760.160.579 = **14.760.160.579**.

## 3. Besaran tetap

- pemilik barang kontrak: tarif dermaga = 110 × 65 ÷ 24 = 297,916667 per meter-jam. Porsi hari bebas = 3 ÷ 7 = 0,428571; tarif rata-rata hari berbayar = 1.950; tarif tumpuk efektif = (1 − 0,428571) × 1.950 = 1114,285714 per m²-hari.

- pemilik barang spot: tarif dermaga = 130 × 65 ÷ 24 = 352,083333 per meter-jam. Porsi hari bebas = 2 ÷ 7 = 0,285714; tarif rata-rata hari berbayar = 2.520; tarif tumpuk efektif = (1 − 0,285714) × 2.520 = 1800 per m²-hari.

Intensitas (K-23): kunjungan per meter-jam = 1 ÷ (30 × 120) = 0,000277778; ton per jam alat = 120; truk per jam alat = 120 ÷ 30 = 4; truk per m²-hari = 2 ÷ (7 × 30) = 0,00952381.

Sewa (K-64): nilai kini 24 × Rp12.000.000 di muka, 1% per bulan = **257.469.853,56**; penyusutan hak guna = 10.727.910,57 per bulan.

## 4. Januari 2027 (31 hari; indeks inflasi 1,004; indeks upah 1)

### a. Kapasitas dan volume (K-20..K-23a)

| Tipe | Hari jual | Jam turun + hilang terminal | Ketersediaan | Tidak siap | Kapasitas | Permintaan | Terjual | Ditolak | Luas tersedia | Jam orang | Jam alat |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dermaga tambat | 31 | 0 + 0 | 1 | 0 | 186.000,00 | 145.000 | 145.000,00 | 0,00 | 5.000,00 | × 0,002 = 290,00 | 0,00 |
| alat bongkar muat | 31 | 40 + 18 | 0,906451613 | 0,280645 | 1.686,00 | 1.300 | 1.300,00 | 0,00 | 543,87 | × 4,3 = 5.590,00 | 1.300,00 |
| lapangan penumpukan | 31 | 0 + 0 | 1 | 0 | 372.000,00 | 330.000 | 330.000,00 | 0,00 | 12.000,00 | × 0,0005 = 165,00 | 0,00 |

Okupansi total = 476.300,00 ÷ 559.686,00 = **0,851012889**; faktor serap = min(1; okupansi ÷ 0,75) = **1**.

### b. Pendapatan (K-10..K-16)

| Tipe | Pelanggan | Kotor (terjual × tarif) | Potongan | Klaim | Neto |
|---|---|---|---|---|---|
| dermaga tambat | pemilik barang kontrak | 95.000,00 × 297,916667 = 28.302.083,33 | × 5% = 1.415.104,17 | × 0% = 0,00 | 26.886.979,17 |
| dermaga tambat | pemilik barang spot | 50.000,00 × 352,083333 = 17.604.166,67 | × 0% = 0,00 | × 0% = 0,00 | 17.604.166,67 |
| lapangan penumpukan | pemilik barang kontrak | 200.000,00 × 1114,285714 = 222.857.142,86 | × 5% = 11.142.857,14 | × 0,3% = 635.142,86 | 211.079.142,86 |
| lapangan penumpukan | pemilik barang spot | 130.000,00 × 1800 = 234.000.000,00 | × 0% = 0,00 | × 0,5% = 1.170.000,00 | 232.830.000,00 |

| Lini | Pelanggan | Volume | Tarif | Pendapatan |
|---|---|---|---|---|
| jasa kapal | pemilik barang kontrak | 26,3889 | 3.000.000 | 79.166.666,67 |
| jasa kapal | pemilik barang spot | 13,8889 | 3.500.000 | 48.611.111,11 |
| bongkar muat | pemilik barang kontrak | 102.000,0000 | 15.000 | 1.530.000.000,00 |
| bongkar muat | pemilik barang spot | 54.000,0000 | 18.000 | 972.000.000,00 |
| timbang dan gerbang | pemilik barang kontrak | 5.304,7619 | 50.000 | 265.238.095,24 |
| timbang dan gerbang | pemilik barang spot | 3.038,0952 | 60.000 | 182.285.714,29 |

pemilik barang kontrak: 237.966.122,02 + 1.874.404.761,90 = 2.112.370.883,93; pemilik barang spot: 250.434.166,67 + 1.202.896.825,40 = 1.453.330.992,06. **Pendapatan bersih** = **3.565.701.875,99**.

| Pelanggan | Diterima di muka: awal + terima − diperhitungkan | Uang jaminan: awal + terima − kembali − potong | Aset kontrak (kapasitas × hari ÷ hari kalender) |
|---|---|---|---|
| pemilik barang kontrak | 0 + 300.000.000 − 100.000.000 = 200.000.000 | 150.000.000 + 0 − 0 − 0 = 150.000.000 | 237.966.122,02 × 4 ÷ 31 = 30.705.306,07 |
| pemilik barang spot | 0 + 0 − 0 = 0 | 60.000.000 + 100.000.000 − 0 − 0 = 160.000.000 | 250.434.166,67 × 2 ÷ 31 = 16.157.043,01 |

### c. Bahan dan solar (K-24..K-28)

| Bahan | Pakai | Target stok | Beli | Beli (Rp) | Harga rata-rata | Pakai (Rp) | Saldo akhir |
|---|---|---|---|---|---|---|---|
| air bersih | 805,555556 | 888,888889 × 5 ÷ 31 = 143,369176 | 805,555556 + 143,369176 − 120 = 828,924731 | × 30.000 = 24.867.741,94 | (3.600.000,00 + 24.867.741,94) ÷ 948,924731 = 30000 | 24.166.666,67 | 4.301.075,27 |
| suku cadang alat | 650 | 700 × 45 ÷ 31 = 1016,129032 | 650 + 1016,129032 − 900 = 766,129032 | × 250.000 = 191.532.258,06 | (225.000.000,00 + 191.532.258,06) ÷ 1666,129032 = 250000 | 162.500.000,00 | 254.032.258,06 |

Solar = 1.300 × 20 × 13.000 × 1,004 = **339.352.000,00**.

### d. SDM (K-50..K-58)

Upah harian = 5.590,00 × 25.000 × 1 = 139.750.000,00; TKBM = 156.000 × 6.000 × 1 = 936.000.000,00; jumlah **1.075.750.000,00**.

| Kelompok | Dasar upah | Gaji | Harian + TKBM | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.600.000,00 | 86.240.000,00 | 1.075.750.000,00 | 6.533.333,33 | 6.533.333,33 | 8.263.360,00 | 1.183.320.026,67 | 149.934.193,55 | 3.198.720,00 | 65.333.333,33 | 6.533.333,33 |
| TIDAK_LANGSUNG | 4.900.000,00 | 41.160.000,00 | 0,00 | 3.266.666,67 | 3.266.666,67 | 4.131.680,00 | 51.825.013,33 | 5.310.967,74 | 1.599.360,00 | 32.666.666,67 | 3.266.666,67 |
| STAF_PABRIK | 10.500.000,00 | 63.000.000,00 | 0,00 | 5.250.000,00 | 5.250.000,00 | 6.580.200,00 | 80.080.200,00 | 8.129.032,26 | 2.547.174,19 | 52.500.000,00 | 5.250.000,00 |
| JUAL | 8.500.000,00 | 34.000.000,00 | 0,00 | 2.833.333,33 | 2.833.333,33 | 3.583.600,00 | 43.250.266,67 | 4.387.096,77 | 1.387.200,00 | 28.333.333,33 | 2.833.333,33 |
| UMUM | 12.500.000,00 | 100.000.000,00 | 0,00 | 8.333.333,33 | 16.666.666,67 | 9.980.000,00 | 134.980.000,00 | 12.903.225,81 | 3.863.225,81 | 83.333.333,33 | 16.666.666,67 |

### e. Pool dan beban pokok (K-29..K-37)

| Pool | Dasar | Variabel | Tetap | Tetap terserap | Menganggur | Ke dermaga tambat | Ke alat bongkar muat | Ke lapangan penumpukan |
|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 51.825.013,33 | 20% = 10.365.002,67 | 41.460.010,67 | 41.460.010,67 | 0,00 | 2.486.228,93 | 47.924.205,88 | 1.414.578,53 |
| staf operasi | 80.080.200,00 | 0% = 0,00 | 80.080.200,00 | 80.080.200,00 | 0,00 | 3.841.730,02 | 74.052.658,06 | 2.185.811,91 |
| penyusutan aset operasi | 150.000.000,00 | 0% = 0,00 | 150.000.000,00 | 150.000.000,00 | 0,00 | 0,00 | 150.000.000,00 | 0,00 |
| listrik fasilitas | 80.320.000,00 | 50% = 40.160.000,00 | 40.160.000,00 | 40.160.000,00 | 0,00 | 0,00 | 80.320.000,00 | 0,00 |
| air dan utilitas | 15.060.000,00 | 40% = 6.024.000,00 | 9.036.000,00 | 9.036.000,00 | 0,00 | 4.584.715,52 | 41.104,35 | 10.434.180,14 |
| pemeliharaan peralatan | 60.240.000,00 | 30% = 18.072.000,00 | 42.168.000,00 | 42.168.000,00 | 0,00 | 0,00 | 60.240.000,00 | 0,00 |
| pemeliharaan bangunan | 40.160.000,00 | 0% = 0,00 | 40.160.000,00 | 40.160.000,00 | 0,00 | 11.445.592,62 | 1.244.985,11 | 27.469.422,28 |
| kebersihan dan keamanan | 50.200.000,00 | 0% = 0,00 | 50.200.000,00 | 50.200.000,00 | 0,00 | 14.306.990,77 | 1.556.231,38 | 34.336.777,85 |
| keselamatan dan mutu | 15.060.000,00 | 0% = 0,00 | 15.060.000,00 | 15.060.000,00 | 0,00 | 4.584.715,52 | 41.104,35 | 10.434.180,14 |
| asuransi operasi | 40.160.000,00 | 0% = 0,00 | 40.160.000,00 | 40.160.000,00 | 0,00 | 0,00 | 40.160.000,00 | 0,00 |

Bagian mengikuti kegiatan (K-29a): listrik 15.000 × 1.300 × indeks = 19.578.000,00; air 2 × 476.300,00 × indeks = 956.410,40; pemeliharaan 40.000 × 1.300 × indeks = 52.208.000,00.

| Tipe | Suku cadang | Upah langsung | Solar | Overhead alokasi | Overhead kegiatan | Beban pokok |
|---|---|---|---|---|---|---|
| dermaga tambat | 0,00 | 1.183.320.026,67 × 290,00 ÷ 6.045,00 = 56.768.040,98 | 0,00 | 41.249.973,37 | 291.160,00 | 98.309.174,35 |
| alat bongkar muat | 162.500.000,00 | 1.183.320.026,67 × 5.590,00 ÷ 6.045,00 = 1.094.252.927,89 | 339.352.000,00 | 455.580.289,12 | 71.788.610,40 | 2.123.473.827,41 |
| lapangan penumpukan | 0,00 | 1.183.320.026,67 × 165,00 ÷ 6.045,00 = 32.299.057,80 | 0,00 | 86.274.950,84 | 662.640,00 | 119.236.648,64 |

**Beban pokok penjualan** = tipe 2.341.019.650,40 + jasa kapal (air) 24.166.666,67 + menganggur 0,00 = **2.365.186.317,07**. Laba kotor = **1.200.515.558,93**.

### f. Beban penjualan, beban umum, lain-lain, keuangan

| Pelanggan | Piutang (K-90) | Cadangan |
|---|---|---|
| pemilik barang kontrak | (2.112.370.883,93 − 100.000.000) × 1,11 × 30 ÷ 31 = 2.161.675.820,48 | 21.616.758,20 |
| pemilik barang spot | (1.453.330.992,06 − 0) × 1,11 × 14 ÷ 31 = 728.540.761,83 | 18.213.519,05 |

**Beban penjualan** = komisi 21.799.964,88 + promosi 12.048.000,00 + listing 0,00 + SDM 43.250.266,67 + penyusutan 2.000.000,00 + kerugian piutang (39.830.277,25 − 45.500.000,00 = -5.669.722,75) + khusus 5.000.000,00 = **78.428.508,80**.

**Beban umum** = tunai 68.774.000,00 + SDM 134.980.000,00 + penyusutan 1.666.666,67 + imbalan kerja 4.000.000,00 + amortisasi 6.666.666,67 + biaya bersama 10.000.000,00 = **226.087.333,33**.

Lain-lain = pelepasan 0,00 + jaminan dipotong 0,00 + input 0,00 − provisi 15.000.000,00 = **-15.000.000,00**. **Laba usaha** = **880.999.716,79**; penyusutan total 153.666.666,67; EBITDA **1.034.666.383,46**.

| Aset | Harga awal | Capex | Penyusutan | Dilepas (harga / akumulasi) | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|
| dermaga dan lapangan | 18.000.000.000 | 0 | 60.000.000,00 | 0 / 0 | 18.000.000.000 | 5.100.000.000,00 | 0 |
| alat bongkar muat utama | 12.000.000.000 | 0 | 90.000.000,00 | 0 / 0 | 12.000.000.000 | 5.490.000.000,00 | 0 |
| perlengkapan lapangan baru | 0 | 400.000.000 | 0,00 | 0 / 0 | 0 | 0,00 | 400.000.000 |
| kendaraan operasional | 240.000.000 | 0 | 2.000.000,00 | 0 / 0 | 240.000.000 | 98.000.000,00 | 0 |
| peralatan kantor | 60.000.000 | 0 | 1.666.666,67 | 0 / 0 | 60.000.000 | 31.666.666,67 | 0 |

Sewa: 0,00 + 0,00 + bunga 0,00 − 0,00 = 0,00; hak guna 0,00. **Beban keuangan bersih** = 70.000.000,00 + 3.250.000,00 + 0,00 − 300.000,00 = **72.950.000,00**. **Laba sebelum pajak** = **808.049.716,79**.

### g. Pajak (K-80..K-87)

PPh tahun berjalan = 813.049.716,79 × 22% = 178.870.937,69; beban kini 178.870.937,69; tangguhan 8.000.000 − 8.000.000 = 0,00. **Laba bersih** = **629.178.779,10**; OCI 0,00. Utang PPh = 120.000.000,00 + 178.870.937,69 − 150.000.000 − 0 = **148.870.937,69**.

PPN keluaran = 3.765.701.875,99 × 11% = 414.227.206,36. Dasar non-bahan = 68.774.000,00 + operasi tunai 713.294.410,40 + 12.048.000,00 + 0,00 + 5.000.000,00 = 799.116.410,40. PPN masukan = (216.400.000,00 + 799.116.410,40 + 400.000.000,00) × 9,9% = 140.136.124,63. Saldo PPN = 90.000.000,00 + 414.227.206,36 − 140.136.124,63 − setoran 90.000.000,00 = **274.091.081,73**.

### h. Modal kerja, arus kas, neraca (K-90..K-103)

Utang usaha = 216.400.000,00 × 1,099 × 30 ÷ 31 = 230.151.870,97. Utang lain-lain = 799.116.410,40 × 1,099 × 25 ÷ 31 = 708.249.141,15. Akrual = (68.774.000,00 + 713.294.410,40) × 6 ÷ 31 = 151.368.079,43.

**Aset modal kerja** = 2.890.216.582,31 − 39.830.277,25 + persediaan 258.333.333,33 + aset kontrak 46.862.349,08 + dibayar di muka 73.333.333,33 = **3.228.915.320,80**.

**Liabilitas modal kerja** = 230.151.870,97 + 708.249.141,15 + akrual 151.368.079,43 + THR 262.166.666,67 + gaji 180.664.516,13 + BPJS 12.595.680,00 + bonus 34.550.000,00 + imbalan kerja 304.000.000,00 + PPh 148.870.937,69 + PPN 274.091.081,73 + provisi 40.000.000,00 + diterima di muka 200.000.000,00 + jaminan 310.000.000,00 = **2.856.707.973,77**.

**Operasi** = 629.178.779,10 + 153.666.666,67 + (0,00) − 0,00 − (3.228.915.320,80 − 3.753.100.000,00) + (2.856.707.973,77 − 1.934.939.421,00) − 0,00 = **2.228.798.677,74**. **Investasi** = 0,00 − 400.000.000,00 = **-400.000.000,00**. **Pendanaan dasar** = −150.000.000,00 − 0,00 − 0,00 = **-150.000.000,00**; rekening koran -300.000.000,00; **pendanaan** **-450.000.000,00**.

**Kas akhir** = 1.500.000.000,00 + 1.378.798.677,74 = **2.878.798.677,74** (metode langsung: 1.500.000.000,00 + 4.893.150.150,97 − 3.514.351.473,23 = 2.878.798.677,74).

**Jumlah aset** = 2.878.798.677,74 + 3.228.915.320,80 + (30.300.000.000,00 − 10.719.666.666,67) + AdP 400.000.000,00 + hak guna 0,00 + pajak tangguhan 8.000.000,00 = **26.096.047.331,87**. **Liabilitas** = 2.856.707.973,77 + 7.850.000.000,00 + 0,00 + 0,00 = **10.706.707.973,77**. **Ekuitas** = 10.000.000.000,00 + 5.389.339.358,10 + (0,00) = **15.389.339.358,10**. Selisih 0,00.

## 5. Februari 2027 (28 hari; indeks inflasi 1,007012; indeks upah 1,04)

### a. Kapasitas dan volume (K-20..K-23a)

| Tipe | Hari jual | Jam turun + hilang terminal | Ketersediaan | Tidak siap | Kapasitas | Permintaan | Terjual | Ditolak | Luas tersedia | Jam orang | Jam alat |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dermaga tambat | 28 | 24 + 0 | 0,964285714 | 8,928571 | 162.000,00 | 160.000 | 160.000,00 | 0,00 | 4.821,43 | × 0,002 = 320,00 | 0,00 |
| alat bongkar muat | 28 | 25 + 12 | 0,933928571 | 0,198214 | 1.569,00 | 1.400 | 1.400,00 | 0,00 | 560,36 | × 4,3 = 6.020,00 | 1.400,00 |
| lapangan penumpukan | 28 | 0 + 0 | 1 | 0 | 336.000,00 | 360.000 | 336.000,00 | 24.000,00 | 12.000,00 | × 0,0005 = 168,00 | 0,00 |

Lapangan penuh, pro rata: pemilik barang kontrak 210.000 × 336.000 ÷ 360.000 = 196.000,00; pemilik barang spot 150.000 × 336.000 ÷ 360.000 = 140.000,00.

Okupansi total = 497.400,00 ÷ 499.569,00 = **0,995658257**; faktor serap = min(1; okupansi ÷ 0,75) = **1**.

### b. Pendapatan (K-10..K-16)

| Tipe | Pelanggan | Kotor (terjual × tarif) | Potongan | Klaim | Neto |
|---|---|---|---|---|---|
| dermaga tambat | pemilik barang kontrak | 100.000,00 × 297,916667 = 29.791.666,67 | × 5% = 1.489.583,33 | × 0% = 0,00 | 28.302.083,33 |
| dermaga tambat | pemilik barang spot | 60.000,00 × 352,083333 = 21.125.000,00 | × 0% = 0,00 | × 0% = 0,00 | 21.125.000,00 |
| lapangan penumpukan | pemilik barang kontrak | 196.000,00 × 1114,285714 = 218.400.000,00 | × 5% = 10.920.000,00 | × 0,3% = 622.440,00 | 206.857.560,00 |
| lapangan penumpukan | pemilik barang spot | 140.000,00 × 1800 = 252.000.000,00 | × 0% = 0,00 | × 0,5% = 1.260.000,00 | 250.740.000,00 |

| Lini | Pelanggan | Volume | Tarif | Pendapatan |
|---|---|---|---|---|
| jasa kapal | pemilik barang kontrak | 27,7778 | 3.000.000 | 83.333.333,33 |
| jasa kapal | pemilik barang spot | 16,6667 | 3.500.000 | 58.333.333,33 |
| bongkar muat | pemilik barang kontrak | 108.000,0000 | 15.000 | 1.620.000.000,00 |
| bongkar muat | pemilik barang spot | 60.000,0000 | 18.000 | 1.080.000.000,00 |
| timbang dan gerbang | pemilik barang kontrak | 5.466,6667 | 50.000 | 273.333.333,33 |
| timbang dan gerbang | pemilik barang spot | 3.333,3333 | 60.000 | 200.000.000,00 |

pemilik barang kontrak: 235.159.643,33 + 1.976.666.666,67 = 2.211.826.310,00; pemilik barang spot: 271.865.000,00 + 1.338.333.333,33 = 1.610.198.333,33. **Pendapatan bersih** = **3.822.024.643,33**.

| Pelanggan | Diterima di muka: awal + terima − diperhitungkan | Uang jaminan: awal + terima − kembali − potong | Aset kontrak (kapasitas × hari ÷ hari kalender) |
|---|---|---|---|
| pemilik barang kontrak | 200.000.000 + 0 − 100.000.000 = 100.000.000 | 150.000.000 + 0 − 0 − 0 = 150.000.000 | 235.159.643,33 × 4 ÷ 28 = 33.594.234,76 |
| pemilik barang spot | 0 + 0 − 0 = 0 | 160.000.000 + 0 − 40.000.000 − 0 = 120.000.000 | 271.865.000,00 × 2 ÷ 28 = 19.418.928,57 |

### c. Bahan dan solar (K-24..K-28)

| Bahan | Pakai | Target stok | Beli | Beli (Rp) | Harga rata-rata | Pakai (Rp) | Saldo akhir |
|---|---|---|---|---|---|---|---|
| air bersih | 888,888889 | 638,888889 × 5 ÷ 28 = 114,087302 | 888,888889 + 114,087302 − 143,369176 = 859,607015 | × 30.000 = 25.788.210,45 | (4.301.075,27 + 25.788.210,45) ÷ 1002,97619 = 30000 | 26.666.666,67 | 3.422.619,05 |
| suku cadang alat | 700 | 500 × 45 ÷ 28 = 803,571429 | 700 + 803,571429 − 1016,129032 = 487,442396 | × 250.000 = 121.860.599,08 | (254.032.258,06 + 121.860.599,08) ÷ 1503,571429 = 250000 | 175.000.000,00 | 200.892.857,14 |

Solar = 1.400 × 20 × 13.000 × 1,007012 = **366.552.368,00**.

### d. SDM (K-50..K-58)

Upah harian = 6.020,00 × 25.000 × 1,04 = 156.520.000,00; TKBM = 168.000 × 6.000 × 1,04 = 1.048.320.000,00; jumlah **1.204.840.000,00**.

| Kelompok | Dasar upah | Gaji | Harian + TKBM | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.824.000,00 | 89.689.600,00 | 1.204.840.000,00 | 6.794.666,67 | 6.794.666,67 | 8.593.894,40 | 1.316.712.827,73 | 184.932.800,00 | 3.683.097,60 | 72.128.000,00 | 13.328.000,00 |
| TIDAK_LANGSUNG | 5.096.000,00 | 42.806.400,00 | 0,00 | 3.397.333,33 | 3.397.333,33 | 4.296.947,20 | 53.898.013,87 | 6.115.200,00 | 1.841.548,80 | 36.064.000,00 | 6.664.000,00 |
| STAF_PABRIK | 10.920.000,00 | 65.520.000,00 | 0,00 | 5.460.000,00 | 5.460.000,00 | 6.795.408,00 | 83.235.408,00 | 9.360.000,00 | 2.912.317,71 | 57.960.000,00 | 10.710.000,00 |
| JUAL | 8.840.000,00 | 35.360.000,00 | 0,00 | 2.946.666,67 | 2.946.666,67 | 3.726.944,00 | 44.980.277,33 | 5.051.428,57 | 1.597.261,71 | 31.280.000,00 | 5.780.000,00 |
| UMUM | 13.000.000,00 | 104.000.000,00 | 0,00 | 8.666.666,67 | 17.333.333,33 | 10.161.600,00 | 140.161.600,00 | 14.857.142,86 | 4.354.971,43 | 92.000.000,00 | 34.000.000,00 |

### e. Pool dan beban pokok (K-29..K-37)

| Pool | Dasar | Variabel | Tetap | Tetap terserap | Menganggur | Ke dermaga tambat | Ke alat bongkar muat | Ke lapangan penumpukan |
|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 53.898.013,87 | 20% = 10.779.602,77 | 43.118.411,09 | 43.118.411,09 | 0,00 | 2.650.178,92 | 49.856.491,01 | 1.391.343,94 |
| staf operasi | 83.235.408,00 | 0% = 0,00 | 83.235.408,00 | 83.235.408,00 | 0,00 | 4.092.705,99 | 76.994.031,37 | 2.148.670,64 |
| penyusutan aset operasi | 170.227.910,57 | 0% = 0,00 | 170.227.910,57 | 170.227.910,57 | 0,00 | 0,00 | 170.227.910,57 | 0,00 |
| listrik fasilitas | 80.560.960,00 | 50% = 40.280.480,00 | 40.280.480,00 | 40.280.480,00 | 0,00 | 0,00 | 80.560.960,00 | 0,00 |
| air dan utilitas | 15.105.180,00 | 40% = 6.042.072,00 | 9.063.108,00 | 9.063.108,00 | 0,00 | 4.858.924,00 | 42.515,59 | 10.203.740,41 |
| pemeliharaan peralatan | 60.420.720,00 | 30% = 18.126.216,00 | 42.294.504,00 | 42.294.504,00 | 0,00 | 0,00 | 60.420.720,00 | 0,00 |
| pemeliharaan bangunan | 40.280.480,00 | 0% = 0,00 | 40.280.480,00 | 40.280.480,00 | 0,00 | 11.173.159,10 | 1.298.569,38 | 27.808.751,53 |
| kebersihan dan keamanan | 50.350.600,00 | 0% = 0,00 | 50.350.600,00 | 50.350.600,00 | 0,00 | 13.966.448,87 | 1.623.211,72 | 34.760.939,41 |
| keselamatan dan mutu | 15.105.180,00 | 0% = 0,00 | 15.105.180,00 | 15.105.180,00 | 0,00 | 4.858.924,00 | 42.515,59 | 10.203.740,41 |
| asuransi operasi | 40.280.480,00 | 0% = 0,00 | 40.280.480,00 | 40.280.480,00 | 0,00 | 0,00 | 40.280.480,00 | 0,00 |

Bagian mengikuti kegiatan (K-29a): listrik 15.000 × 1.400 × indeks = 21.147.252,00; air 2 × 497.400,00 × indeks = 1.001.775,54; pemeliharaan 40.000 × 1.400 × indeks = 56.392.672,00.

| Tipe | Suku cadang | Upah langsung | Solar | Overhead alokasi | Overhead kegiatan | Beban pokok |
|---|---|---|---|---|---|---|
| dermaga tambat | 0,00 | 1.316.712.827,73 × 320,00 ÷ 6.508,00 = 64.743.101,55 | 0,00 | 41.600.340,88 | 322.243,84 | 106.665.686,27 |
| alat bongkar muat | 175.000.000,00 | 1.316.712.827,73 × 6.020,00 ÷ 6.508,00 = 1.217.979.597,87 | 366.552.368,00 | 481.347.405,22 | 77.542.743,63 | 2.318.422.114,72 |
| lapangan penumpukan | 0,00 | 1.316.712.827,73 × 168,00 ÷ 6.508,00 = 33.990.128,31 | 0,00 | 86.517.186,33 | 676.712,06 | 121.184.026,71 |

**Beban pokok penjualan** = tipe 2.546.271.827,70 + jasa kapal (air) 26.666.666,67 + menganggur 0,00 = **2.572.938.494,37**. Laba kotor = **1.249.086.148,96**.

### f. Beban penjualan, beban umum, lain-lain, keuangan

| Pelanggan | Piutang (K-90) | Cadangan |
|---|---|---|
| pemilik barang kontrak | (2.211.826.310,00 − 100.000.000) × 1,11 × 30 ÷ 28 = 2.511.564.861,54 | 25.115.648,62 |
| pemilik barang spot | (1.610.198.333,33 − 0) × 1,11 × 14 ÷ 28 = 893.660.075,00 | 22.341.501,88 |

**Beban penjualan** = komisi 24.152.975,00 + promosi 12.084.144,00 + listing 8.000.000,00 + SDM 44.980.277,33 + penyusutan 2.000.000,00 + kerugian piutang (47.457.150,49 − 39.830.277,25 = 7.626.873,24) + khusus 5.000.000,00 = **103.844.269,57**.

**Beban umum** = tunai 68.980.322,00 + SDM 140.161.600,00 + penyusutan 1.666.666,67 + imbalan kerja 4.000.000,00 + amortisasi 6.666.666,67 + biaya bersama 10.000.000,00 = **231.475.255,33**.

Lain-lain = pelepasan 0,00 + jaminan dipotong 0,00 + input 2.500.000,00 − provisi 0,00 = **2.500.000,00**. **Laba usaha** = **916.266.624,06**; penyusutan total 173.894.577,23; EBITDA **1.090.161.201,29**.

| Aset | Harga awal | Capex | Penyusutan | Dilepas (harga / akumulasi) | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|
| dermaga dan lapangan | 18.000.000.000 | 0 | 60.000.000,00 | 0 / 0 | 18.000.000.000 | 5.160.000.000,00 | 0 |
| alat bongkar muat utama | 12.000.000.000 | 0 | 90.000.000,00 | 0 / 0 | 12.000.000.000 | 5.580.000.000,00 | 0 |
| perlengkapan lapangan baru | 0 | 200.000.000 | 9.500.000,00 | 0 / 0 | 600.000.000 | 9.500.000,00 | 0 |
| kendaraan operasional | 240.000.000 | 0 | 2.000.000,00 | 0 / 0 | 240.000.000 | 100.000.000,00 | 0 |
| peralatan kantor | 60.000.000 | 0 | 1.666.666,67 | 0 / 0 | 60.000.000 | 33.333.333,33 | 0 |

Sewa: 0,00 + 257.469.853,56 + bunga 0,00 − 12.000.000,00 = 245.469.853,56; hak guna 246.741.943,00. **Beban keuangan bersih** = 68.687.500,00 + 0,00 + 0,00 − 300.000,00 = **68.387.500,00**. **Laba sebelum pajak** = **847.879.124,06**.

### g. Pajak (K-80..K-87)

PPh tahun berjalan = 1.665.928.840,85 × 22% = 366.504.344,99; beban kini 187.633.407,29; tangguhan 8.000.000 − 9.500.000 = -1.500.000,00. **Laba bersih** = **661.745.716,76**; OCI 0,00. Utang PPh = 148.870.937,69 + 187.633.407,29 − 150.000.000 − 0 = **186.504.344,99**.

PPN keluaran = 3.722.024.643,33 × 11% = 409.422.710,77. Dasar non-bahan = 68.980.322,00 + operasi tunai 747.197.667,54 + 12.084.144,00 + 8.000.000,00 + 5.000.000,00 = 841.262.133,54. PPN masukan = (147.648.809,52 + 841.262.133,54 + 200.000.000,00) × 9,9% = 117.702.183,36. Saldo PPN = 274.091.081,73 + 409.422.710,77 − 117.702.183,36 − setoran 274.091.081,73 = **291.720.527,40**.

### h. Modal kerja, arus kas, neraca (K-90..K-103)

Utang usaha = 147.648.809,52 × 1,099 × 30 ÷ 28 = 173.856.473,21. Utang lain-lain = 841.262.133,54 × 1,099 × 25 ÷ 28 = 825.488.468,53. Akrual = (68.980.322,00 + 747.197.667,54) × 6 ÷ 28 = 174.895.283,47.

**Aset modal kerja** = 3.405.224.936,54 − 47.457.150,49 + persediaan 204.315.476,19 + aset kontrak 53.013.163,33 + dibayar di muka 66.666.666,67 = **3.681.763.092,24**.

**Liabilitas modal kerja** = 173.856.473,21 + 825.488.468,53 + akrual 174.895.283,47 + THR 289.432.000,00 + gaji 220.316.571,43 + BPJS 14.389.197,26 + bonus 70.482.000,00 + imbalan kerja 302.000.000,00 + PPh 186.504.344,99 + PPN 291.720.527,40 + provisi 40.000.000,00 + diterima di muka 100.000.000,00 + jaminan 270.000.000,00 = **2.959.084.866,30**.

**Operasi** = 661.745.716,76 + 173.894.577,23 + (-1.500.000,00) − 0,00 − (3.681.763.092,24 − 3.228.915.320,80) + (2.959.084.866,30 − 2.856.707.973,77) − 0,00 = **483.669.415,09**. **Investasi** = 0,00 − 200.000.000,00 = **-200.000.000,00**. **Pendanaan dasar** = −150.000.000,00 − 12.000.000,00 − 0,00 = **-162.000.000,00**; rekening koran 0,00; **pendanaan** **-162.000.000,00**.

**Kas akhir** = 2.878.798.677,74 + 121.669.415,09 = **3.000.468.092,82** (metode langsung: 2.878.798.677,74 + 3.573.088.185,62 − 3.451.418.770,53 = 3.000.468.092,82).

**Jumlah aset** = 3.000.468.092,82 + 3.681.763.092,24 + (30.900.000.000,00 − 10.882.833.333,33) + AdP 0,00 + hak guna 246.741.943,00 + pajak tangguhan 9.500.000,00 = **26.955.639.794,72**. **Liabilitas** = 2.959.084.866,30 + 7.700.000.000,00 + 0,00 + 245.469.853,56 = **10.904.554.719,86**. **Ekuitas** = 10.000.000.000,00 + 6.051.085.074,86 + (0,00) = **16.051.085.074,86**. Selisih 0,00.

## 6. Maret 2027 (31 hari; indeks inflasi 1,01204706; indeks upah 1,04)

### a. Kapasitas dan volume (K-20..K-23a)

| Tipe | Hari jual | Jam turun + hilang terminal | Ketersediaan | Tidak siap | Kapasitas | Permintaan | Terjual | Ditolak | Luas tersedia | Jam orang | Jam alat |
|---|---|---|---|---|---|---|---|---|---|---|---|
| dermaga tambat | 31 | 0 + 0 | 1 | 0 | 186.000,00 | 115.000 | 115.000,00 | 0,00 | 5.000,00 | × 0,002 = 230,00 | 0,00 |
| alat bongkar muat | 31 | 60 + 21 | 0,869354839 | 0,391935 | 1.617,00 | 1.000 | 1.000,00 | 0,00 | 521,61 | × 4,3 = 4.300,00 | 1.000,00 |
| lapangan penumpukan | 29 | 0 + 0 | 1 | 0 | 348.000,00 | 250.000 | 250.000,00 | 0,00 | 12.000,00 | × 0,0005 = 125,00 | 0,00 |

Okupansi total = 366.000,00 ÷ 535.617,00 = **0,683324092**; faktor serap = min(1; okupansi ÷ 0,75) = **0,911098789**.

### b. Pendapatan (K-10..K-16)

| Tipe | Pelanggan | Kotor (terjual × tarif) | Potongan | Klaim | Neto |
|---|---|---|---|---|---|
| dermaga tambat | pemilik barang kontrak | 80.000,00 × 297,916667 = 23.833.333,33 | × 5% = 1.191.666,67 | × 0% = 0,00 | 22.641.666,67 |
| dermaga tambat | pemilik barang spot | 35.000,00 × 352,083333 = 12.322.916,67 | × 0% = 0,00 | × 0% = 0,00 | 12.322.916,67 |
| lapangan penumpukan | pemilik barang kontrak | 160.000,00 × 1114,285714 = 178.285.714,29 | × 5% = 8.914.285,71 | × 0,3% = 508.114,29 | 168.863.314,29 |
| lapangan penumpukan | pemilik barang spot | 90.000,00 × 1800 = 162.000.000,00 | × 0% = 0,00 | × 0,5% = 810.000,00 | 161.190.000,00 |

| Lini | Pelanggan | Volume | Tarif | Pendapatan |
|---|---|---|---|---|
| jasa kapal | pemilik barang kontrak | 22,2222 | 3.000.000 | 66.666.666,67 |
| jasa kapal | pemilik barang spot | 9,7222 | 3.500.000 | 34.027.777,78 |
| bongkar muat | pemilik barang kontrak | 84.000,0000 | 15.000 | 1.260.000.000,00 |
| bongkar muat | pemilik barang spot | 36.000,0000 | 18.000 | 648.000.000,00 |
| timbang dan gerbang | pemilik barang kontrak | 4.323,8095 | 50.000 | 216.190.476,19 |
| timbang dan gerbang | pemilik barang spot | 2.057,1429 | 60.000 | 123.428.571,43 |

pemilik barang kontrak: 191.504.980,95 + 1.542.857.142,86 = 1.734.362.123,81; pemilik barang spot: 173.512.916,67 + 805.456.349,21 = 978.969.265,87. **Pendapatan bersih** = **2.713.331.389,68**.

| Pelanggan | Diterima di muka: awal + terima − diperhitungkan | Uang jaminan: awal + terima − kembali − potong | Aset kontrak (kapasitas × hari ÷ hari kalender) |
|---|---|---|---|
| pemilik barang kontrak | 100.000.000 + 0 − 100.000.000 = 0 | 150.000.000 + 0 − 0 − 0 = 150.000.000 | 191.504.980,95 × 4 ÷ 31 = 24.710.320,12 |
| pemilik barang spot | 0 + 0 − 0 = 0 | 120.000.000 + 0 − 0 − 10.000.000 = 110.000.000 | 173.512.916,67 × 2 ÷ 31 = 11.194.381,72 |

### c. Bahan dan solar (K-24..K-28)

| Bahan | Pakai | Target stok | Beli | Beli (Rp) | Harga rata-rata | Pakai (Rp) | Saldo akhir |
|---|---|---|---|---|---|---|---|
| air bersih | 638,888889 | 638,888889 × 5 ÷ 31 = 103,046595 | 638,888889 + 103,046595 − 114,087302 = 627,848182 | × 32.000 = 20.091.141,83 | (3.422.619,05 + 20.091.141,83) ÷ 741,935484 = 31692,460317 | 20.247.960,76 | 3.265.800,12 |
| suku cadang alat | 500 | 500 × 45 ÷ 31 = 725,806452 | 500 + 725,806452 − 803,571429 = 422,235023 | × 250.000 = 105.558.755,76 | (200.892.857,14 + 105.558.755,76) ÷ 1225,806452 = 250000 | 125.000.000,00 | 181.451.612,90 |

Solar = 1.000 × 20 × 13.000 × 1,01204706 = **263.132.235,60**.

### d. SDM (K-50..K-58)

Upah harian = 4.300,00 × 25.000 × 1,04 = 111.800.000,00; TKBM = 120.000 × 6.000 × 1,04 = 748.800.000,00; jumlah **860.600.000,00**.

| Kelompok | Dasar upah | Gaji | Harian + TKBM | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.824.000,00 | 89.689.600,00 | 860.600.000,00 | 6.794.666,67 | 6.794.666,67 | 8.593.894,40 | 972.472.827,73 | 122.618.012,90 | 3.326.668,80 | 0,00 | 20.122.666,67 |
| TIDAK_LANGSUNG | 5.096.000,00 | 42.806.400,00 | 0,00 | 3.397.333,33 | 3.397.333,33 | 4.296.947,20 | 53.898.013,87 | 5.523.406,45 | 1.663.334,40 | 0,00 | 10.061.333,33 |
| STAF_PABRIK | 10.920.000,00 | 65.520.000,00 | 0,00 | 5.460.000,00 | 5.460.000,00 | 6.795.408,00 | 83.235.408,00 | 8.454.193,55 | 2.630.480,52 | 0,00 | 16.170.000,00 |
| JUAL | 8.840.000,00 | 35.360.000,00 | 0,00 | 2.946.666,67 | 2.946.666,67 | 3.726.944,00 | 44.980.277,33 | 4.562.580,65 | 1.442.688,00 | 0,00 | 8.726.666,67 |
| UMUM | 13.000.000,00 | 104.000.000,00 | 0,00 | 8.666.666,67 | 17.333.333,33 | 10.161.600,00 | 140.161.600,00 | 13.419.354,84 | 3.933.522,58 | 0,00 | 51.333.333,33 |

### e. Pool dan beban pokok (K-29..K-37)

| Pool | Dasar | Variabel | Tetap | Tetap terserap | Menganggur | Ke dermaga tambat | Ke alat bongkar muat | Ke lapangan penumpukan |
|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 53.898.013,87 | 20% = 10.779.602,77 | 43.118.411,09 | 39.285.132,13 | 3.833.278,97 | 2.473.660,37 | 46.246.693,89 | 1.344.380,64 |
| staf operasi | 83.235.408,00 | 0% = 0,00 | 83.235.408,00 | 75.835.679,42 | 7.399.728,58 | 3.746.983,09 | 70.052.292,48 | 2.036.403,85 |
| penyusutan aset operasi | 170.227.910,57 | 0% = 0,00 | 170.227.910,57 | 155.094.443,15 | 15.133.467,42 | 0,00 | 155.094.443,15 | 0,00 |
| listrik fasilitas | 80.963.764,80 | 50% = 40.481.882,40 | 40.481.882,40 | 36.882.994,03 | 3.598.888,37 | 0,00 | 77.364.876,43 | 0,00 |
| air dan utilitas | 15.180.705,90 | 40% = 6.072.282,36 | 9.108.423,54 | 8.298.673,66 | 809.749,88 | 4.515.464,32 | 39.264,91 | 9.816.226,79 |
| pemeliharaan peralatan | 60.722.823,60 | 30% = 18.216.847,08 | 42.505.976,52 | 38.727.143,73 | 3.778.832,79 | 0,00 | 56.943.990,81 | 0,00 |
| pemeliharaan bangunan | 40.481.882,40 | 0% = 0,00 | 40.481.882,40 | 36.882.994,03 | 3.598.888,37 | 10.524.999,68 | 1.097.995,13 | 25.259.999,22 |
| kebersihan dan keamanan | 50.602.353,00 | 0% = 0,00 | 50.602.353,00 | 46.103.742,53 | 4.498.610,47 | 13.156.249,60 | 1.372.493,91 | 31.574.999,03 |
| keselamatan dan mutu | 15.180.705,90 | 0% = 0,00 | 15.180.705,90 | 13.831.122,76 | 1.349.583,14 | 4.345.844,58 | 37.789,95 | 9.447.488,22 |
| asuransi operasi | 40.481.882,40 | 0% = 0,00 | 40.481.882,40 | 36.882.994,03 | 3.598.888,37 | 0,00 | 36.882.994,03 | 0,00 |

Bagian mengikuti kegiatan (K-29a): listrik 15.000 × 1.000 × indeks = 15.180.705,90; air 2 × 366.000,00 × indeks = 740.818,45; pemeliharaan 40.000 × 1.000 × indeks = 40.481.882,40.

| Tipe | Suku cadang | Upah langsung | Solar | Overhead alokasi | Overhead kegiatan | Beban pokok |
|---|---|---|---|---|---|---|
| dermaga tambat | 0,00 | 972.472.827,73 × 230,00 ÷ 4.655,00 = 48.049.140,79 | 0,00 | 38.763.201,63 | 232.770,82 | 87.045.113,25 |
| alat bongkar muat | 125.000.000,00 | 972.472.827,73 × 4.300,00 ÷ 4.655,00 = 898.310.023,47 | 263.132.235,60 | 445.132.834,68 | 55.664.612,39 | 1.787.239.706,14 |
| lapangan penumpukan | 0,00 | 972.472.827,73 × 125,00 ÷ 4.655,00 = 26.113.663,47 | 0,00 | 79.479.497,75 | 506.023,53 | 106.099.184,75 |

**Beban pokok penjualan** = tipe 1.980.384.004,14 + jasa kapal (air) 20.247.960,76 + menganggur 47.599.916,37 = **2.048.231.881,27**. Laba kotor = **665.099.508,41**.

### f. Beban penjualan, beban umum, lain-lain, keuangan

| Pelanggan | Piutang (K-90) | Cadangan |
|---|---|---|
| pemilik barang kontrak | (1.734.362.123,81 − 100.000.000) × 1,11 × 30 ÷ 31 = 1.755.621.249,12 | 17.556.212,49 |
| pemilik barang spot | (978.969.265,87 − 0) × 1,11 × 14 ÷ 31 = 490.747.819,09 | 12.268.695,48 |

**Beban penjualan** = komisi 14.684.538,99 + promosi 12.144.564,72 + listing 0,00 + SDM 44.980.277,33 + penyusutan 0,00 + kerugian piutang (29.824.907,97 − 47.457.150,49 = -17.632.242,52) + khusus 6.000.000,00 = **60.177.138,52**.

**Beban umum** = tunai 69.325.223,61 + SDM 140.161.600,00 + penyusutan 1.666.666,67 + imbalan kerja 4.000.000,00 + amortisasi 6.666.666,67 + biaya bersama 10.000.000,00 = **231.820.156,94**.

Lain-lain = pelepasan 10.000.000,00 + jaminan dipotong 10.000.000,00 + input 0,00 − provisi 0,00 = **20.000.000,00**. **Laba usaha** = **393.102.212,95**; penyusutan total 171.894.577,23; EBITDA **564.996.790,18**.

| Aset | Harga awal | Capex | Penyusutan | Dilepas (harga / akumulasi) | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|
| dermaga dan lapangan | 18.000.000.000 | 0 | 60.000.000,00 | 0 / 0 | 18.000.000.000 | 5.220.000.000,00 | 0 |
| alat bongkar muat utama | 12.000.000.000 | 0 | 90.000.000,00 | 0 / 0 | 12.000.000.000 | 5.670.000.000,00 | 0 |
| perlengkapan lapangan baru | 600.000.000 | 0 | 9.500.000,00 | 0 / 0 | 600.000.000 | 19.000.000,00 | 0 |
| kendaraan operasional | 240.000.000 | 0 | 0,00 | 240.000.000 / 100.000.000 | 0 | 0,00 | 0 |
| peralatan kantor | 60.000.000 | 0 | 1.666.666,67 | 0 / 0 | 60.000.000 | 35.000.000,00 | 0 |

Sewa: 245.469.853,56 + 0,00 + bunga 2.454.698,54 − 12.000.000,00 = 235.924.552,10; hak guna 236.014.032,43. **Beban keuangan bersih** = 67.375.000,00 + 0,00 + 2.454.698,54 − 300.000,00 = **69.529.698,54**. **Laba sebelum pajak** = **323.572.514,41**.

### g. Pajak (K-80..K-87)

PPh tahun berjalan = 1.994.501.355,26 × 22% = 438.790.298,16; beban kini 72.285.953,17; tangguhan 9.500.000 − 9.000.000 = 500.000,00. **Laba bersih** = **250.786.561,24**; OCI -5.000.000,00. Utang PPh = 186.504.344,99 + 72.285.953,17 − 150.000.000 − 100.000.000 = **8.790.298,16**.

PPN keluaran = 2.613.331.389,68 × 11% = 287.466.452,87. Dasar non-bahan = 69.325.223,61 + operasi tunai 623.149.760,35 + 12.144.564,72 + 0,00 + 6.000.000,00 = 710.619.548,68. PPN masukan = (125.649.897,59 + 710.619.548,68 + 0,00) × 9,9% = 82.790.675,18. Saldo PPN = 291.720.527,40 + 287.466.452,87 − 82.790.675,18 − setoran 291.720.527,40 = **204.675.777,68**.

### h. Modal kerja, arus kas, neraca (K-90..K-103)

Utang usaha = 125.649.897,59 × 1,099 × 30 ÷ 31 = 133.634.745,92. Utang lain-lain = 710.619.548,68 × 1,099 × 25 ÷ 31 = 629.815.229,03. Akrual = (69.325.223,61 + 623.149.760,35) × 6 ÷ 31 = 134.027.416,25.

**Aset modal kerja** = 2.246.369.068,21 − 29.824.907,97 + persediaan 184.717.413,03 + aset kontrak 35.904.701,84 + dibayar di muka 60.000.000,00 = **2.497.166.275,11**.

**Liabilitas modal kerja** = 133.634.745,92 + 629.815.229,03 + akrual 134.027.416,25 + THR 0,00 + gaji 154.577.548,39 + BPJS 12.996.694,30 + bonus 106.414.000,00 + imbalan kerja 311.000.000,00 + PPh 8.790.298,16 + PPN 204.675.777,68 + provisi 34.000.000,00 + diterima di muka 0,00 + jaminan 260.000.000,00 = **1.989.931.709,73**.

**Operasi** = 250.786.561,24 + 171.894.577,23 + (500.000,00) − 10.000.000,00 − (2.497.166.275,11 − 3.681.763.092,24) + (1.989.931.709,73 − 2.959.084.866,30) − 5.000.000,00 = **623.624.799,03**. **Investasi** = 150.000.000,00 − 0,00 = **150.000.000,00**. **Pendanaan dasar** = −150.000.000,00 − 9.545.301,46 − 2.500.000.000,00 = **-2.659.545.301,46**; rekening koran 0,00; **pendanaan** **-2.659.545.301,46**.

**Kas akhir** = 3.000.468.092,82 + -1.885.920.502,43 = **1.114.547.590,39** (metode langsung: 3.000.468.092,82 + 4.227.062.172,36 − 6.112.982.674,80 = 1.114.547.590,39).

**Jumlah aset** = 1.114.547.590,39 + 2.497.166.275,11 + (30.660.000.000,00 − 10.944.000.000,00) + AdP 0,00 + hak guna 236.014.032,43 + pajak tangguhan 9.000.000,00 = **23.572.727.897,93**. **Liabilitas** = 1.989.931.709,73 + 7.550.000.000,00 + 0,00 + 235.924.552,10 = **9.775.856.261,83**. **Ekuitas** = 10.000.000.000,00 + 3.801.871.636,11 + (-5.000.000,00) = **13.796.871.636,11**. Selisih 0,00.

## 7. Pemeriksaan silang

- jumlah tb_awal: 1 butir, selisih terbesar 0,00
- aset - liabilitas - ekuitas pembuka: 1 butir, selisih terbesar 0,00
- tb_awal lawan saldo_awal: 23 butir, selisih terbesar 0,00
- aset - liabilitas - ekuitas: 3 butir, selisih terbesar 0,00
- kas tidak langsung - kas langsung: 3 butir, selisih terbesar 0,00
- kas awal + arus kas bersih - kas akhir: 3 butir, selisih terbesar 0,00
- pool dasar - (alokasi + menganggur): 3 butir, selisih terbesar 0,00
- bagian mengikuti kegiatan - pembebanan ke tipe: 3 butir, selisih terbesar 0,00
- SDM LANGSUNG - upah langsung tipe: 3 butir, selisih terbesar 0,00
- pemakaian bahan Rp - bahan di beban pokok: 3 butir, selisih terbesar 0,00
- beban pokok menurut sifat - menurut fungsi: 3 butir, selisih terbesar 0,00
- mutasi aset tetap: 3 butir, selisih terbesar 0,00
- mutasi bahan Rp: 6 butir, selisih terbesar 0,00
- mutasi bahan satuan: 6 butir, selisih terbesar 0,00
- saldo bahan - stok x harga rata-rata: 6 butir, selisih terbesar 0,00
- mutasi diterima di muka: 6 butir, selisih terbesar 0,00
- mutasi uang jaminan: 6 butir, selisih terbesar 0,00
- terjual + ditolak - permintaan: 9 butir, selisih terbesar 0,00


Selain itu `tulis.py` memastikan jumlah akun neraca TB nol tiap bulan, dan jumlah akun laba rugi = −laba bersih kumulatif + saldo `IDLE`.

## 8. Ringkasan

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Pendapatan bersih | 3.565.701.876 | 3.822.024.643 | 2.713.331.390 |
| Beban pokok penjualan | 2.365.186.317 | 2.572.938.494 | 2.048.231.881 |
| Beban penjualan | 78.428.509 | 103.844.270 | 60.177.139 |
| Beban umum | 226.087.333 | 231.475.255 | 231.820.157 |
| Lain-lain | -15.000.000 | 2.500.000 | 20.000.000 |
| Laba usaha | 880.999.717 | 916.266.624 | 393.102.213 |
| Beban keuangan bersih | 72.950.000 | 68.387.500 | 69.529.699 |
| Laba bersih | 629.178.779 | 661.745.717 | 250.786.561 |
| Kas | 2.878.798.678 | 3.000.468.093 | 1.114.547.590 |
| Jumlah aset | 26.096.047.332 | 26.955.639.795 | 23.572.727.898 |
| Jumlah liabilitas | 10.706.707.974 | 10.904.554.720 | 9.775.856.262 |
| Ekuitas | 15.389.339.358 | 16.051.085.075 | 13.796.871.636 |
| Saldo PPN | 274.091.082 | 291.720.527 | 204.675.778 |
| Utang PPh | 148.870.938 | 186.504.345 | 8.790.298 |

## 9. Akun `HPP` di TB (O.2, revisi 11)

Hanya nilai bahan yang dipakai (K-24, K-27), kumulatif sejak Januari; bukan beban pokok penjualan di laporan (K-37).

| Bulan | Suku cadang alat | Air bersih, jasa kapal | Dipakai bulan ini | Saldo `HPP` | Kontrol: stok pembuka + pembelian kumulatif − `PERS_BAHAN` |
|---|---|---|---|---|---|
| Januari | 162.500.000,00 | 24.166.666,67 | 186.666.666,67 | 186.666.666,67 | 228.600.000,00 + 216.400.000,00 − 258.333.333,33 = 186.666.666,67 |
| Februari | 175.000.000,00 | 26.666.666,67 | 201.666.666,67 | 388.333.333,33 | 228.600.000,00 + 364.048.809,52 − 204.315.476,19 = 388.333.333,33 |
| Maret | 125.000.000,00 | 20.247.960,76 | 145.247.960,76 | 533.581.294,09 | 228.600.000,00 + 489.698.707,12 − 184.717.413,03 = 533.581.294,09 |

Tanda: beban positif = beban; baris `AKUN:` debit positif, kredit negatif, akun laba rugi kumulatif sejak Januari.
