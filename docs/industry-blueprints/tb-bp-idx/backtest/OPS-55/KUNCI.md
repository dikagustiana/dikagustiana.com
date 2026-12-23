# KUNCI OPS-55: taman rekreasi air dan wahana (REKAAN)

Kunci dihitung tangan dari `KEBIJAKAN.md` OPS-55 dan `masukan/` apa adanya. Rumus registry, skrip mesin, dan keluaran mesin tidak dibaca. Semua data rekaan.

Rupiah ditampilkan 2 desimal (titik ribuan, koma desimal), tetapi hitungannya memakai pecahan penuh (K-01). `kunci.csv` dibulatkan ke rupiah; `kunci_rinci.csv` 6 desimal. Skrip: `/home/claude/skenario_ops55/kunci/hitung.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`. Deret tiga angka berurutan Januari / Februari / Maret.

## 1. Cerita bisnis

Taman air rekaan menjual dua kapasitas: kuota 1.200 pengunjung per hari dan 3 slot venue acara per hari. Tiketnya lewat loket, online, dan agen; venue hanya lewat online dan agen. Pengunjung juga belanja makanan dan minuman, merchandise, dan wahana berbayar.

Januari ramai: 40.000 pengunjung diminta, kuota hanya 37.200, jadi 2.800 ditolak. Februari sepi: taman tutup 3 hari, wahana berhenti 40 jam, dan okupansi jatuh di bawah okupansi normal sehingga muncul beban kapasitas menganggur. Maret pulih: wahana baru siap pakai, kendaraan operasional dilepas, THR dan dividen dibayar. Upah naik 4% mulai Februari, dan kereta wisata disewa mulai Februari.

## 2. Angka masukan

| Bulan | Hari kalender | Hari libur | Inflasi | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 0,4% | 1,004 | 1 |
| 2027-02 | 28 | 5 | 0,3% | 1,007012 | 1,04 |
| 2027-03 | 31 | 5 | 0,5% | 1,01204706 | 1,04 |

| Per kanal | kanal loket | kanal online | kanal agen |
|---|---|---|---|
| Pengunjung diminta | 12.000 / 5.000 / 8.000 | 19.000 / 7.500 / 12.500 | 9.000 / 3.000 / 6.000 |
| Slot venue diminta | 0 / 0 / 0 | 30 / 20 / 35 | 40 / 25 / 45 |
| Harga tiket dasar | 100.000 / 100.000 / 100.000 | 95.000 / 95.000 / 95.000 | 85.000 / 85.000 / 85.000 |
| Premi musim | 15% / 0% / 5% | 15% / 0% / 5% | 15% / 0% / 5% |
| Diskon paket | 0% / 0% / 0% | 5% / 5% / 5% | 10% / 10% / 10% |
| Porsi tiket dikompensasi | 50% / 50% / 50% | 50% / 50% / 50% | 30% / 30% / 30% |
| Tarif venue | 0 / 0 / 0 | 7.500.000 / 7.500.000 / 7.500.000 | 7.000.000 / 7.000.000 / 7.000.000 |
| Porsi dibayar di muka | 0% / 0% / 0% | 50% / 50% / 50% | 30% / 30% / 30% |
| Masa uang muka (bulan) | 0 / 0 / 0 | 2 / 2 / 2 | 3 / 3 / 3 |
| Tiket tidak dipakai | 0% / 0% / 0% | 3% / 3% / 3% | 1% / 1% / 1% |
| Pajak hiburan | 10% / 10% / 10% | 10% / 10% / 10% | 10% / 10% / 10% |
| Hari belum bernota | 0 / 0 / 0 | 0 / 0 / 0 | 2 / 2 / 2 |
| Nilai transaksi makanan minuman | 45.000 / 45.000 / 45.000 | 45.000 / 45.000 / 45.000 | 40.000 / 40.000 / 40.000 |
| Nilai transaksi merchandise | 120.000 / 120.000 / 120.000 | 120.000 / 120.000 / 120.000 | 110.000 / 110.000 / 110.000 |
| Tarif wahana berbayar | 25.000 / 25.000 / 25.000 | 25.000 / 25.000 / 25.000 | 20.000 / 20.000 / 20.000 |
| Komisi | 0% / 0% / 0% | 0% / 0% / 0% | 10% / 10% / 10% |
| Hari piutang | 0 / 0 / 0 | 3 / 3 / 3 | 30 / 30 / 30 |
| Cadangan kerugian | 0% / 0% / 0% | 0,2% / 0,2% / 0,2% | 1,5% / 1,5% / 1,5% |
| Beban penjualan khusus | 0 / 0 / 0 | 0 / 0 / 0 | 6.000.000 / 4.000.000 / 6.000.000 |
| Listing | 0 / 0 / 0 | 0 / 0 / 12.000.000 | 0 / 0 / 0 |

| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Faktor THR | Faktor bonus |
|---|---|---|---|---|---|---|
| LANGSUNG | 60 | 4.600.000 | 400.000 | 10% | 1 | 1 |
| TIDAK_LANGSUNG | 35 | 4.500.000 | 400.000 | 5% | 1 | 1 |
| STAF_PABRIK | 8 | 9.500.000 | 1.500.000 | 0% | 1 | 1 |
| JUAL | 6 | 7.000.000 | 1.500.000 | 0% | 1 | 1 |
| UMUM | 9 | 10.000.000 | 2.500.000 | 0% | 1 | 2 |

| Aset | Tujuan | Umur (bulan) | Nilai sisa | Perolehan | Harga awal | Akumulasi awal |
|---|---|---|---|---|---|---|
| bangunan dan kolam | PABRIK | 300 | 0 | 2017-01 | 38.000.000.000 | 15.200.000.000 |
| wahana dan mesin | PABRIK | 120 | 1.200.000.000 | 2019-01 | 14.000.000.000 | 9.600.000.000 |
| wahana baru | PABRIK | 120 | 0 | siap 2027-03 | 0 | 0 |
| kendaraan operasional | JUAL | 96 | 50.000.000 | 2023-01 | 360.000.000 | 155.000.000 |
| peralatan kantor | UMUM | 48 | 0 | 2024-07 | 300.000.000 | 187.500.000 |

Neraca pembuka: aset 30.724.760.000 = liabilitas 18.666.326.130 + ekuitas 12.058.433.870. `tb_awal.csv` berjumlah nol.

Liabilitas sewa awal (K-64) = jumlah 15.000.000 ÷ (1 + 0,01)^n untuk n = 0 sampai 23 = **321.837.316,95**; penyusutan hak guna 13.409.888,21 per bulan.

## 3. Januari 2027 (31 hari; indeks inflasi 1,004; indeks upah 1)

### a. Kapasitas dan volume (K-20 sampai K-23a)

| Tipe | Kapasitas | Diminta | Terjual | Okupansi | Jam orang | Jam alat | Luas |
|---|---|---|---|---|---|---|---|
| kuota pengunjung | 1.200 × 31 hari = 37.200 | 40.000 | 37.200 | 100% | × 0,25 = 9.300,00 | × 0,05 = 1.860,00 | 30.000 |
| slot venue | 3 × 31 hari = 93 | 70 | 70 | 75,2688% | × 12 = 840,00 | × 6 = 420,00 | 1.200 |

| Tipe | Kanal | Terjual | Ditolak |
|---|---|---|---|
| kuota pengunjung | kanal loket | 12.000 × 37.200 ÷ 40.000 = 11.160,00 | 840,00 |
| kuota pengunjung | kanal online | 19.000 × 37.200 ÷ 40.000 = 17.670,00 | 1.330,00 |
| kuota pengunjung | kanal agen | 9.000 × 37.200 ÷ 40.000 = 8.370,00 | 630,00 |
| slot venue | kanal loket | 0,00 | 0,00 |
| slot venue | kanal online | 30,00 | 0,00 |
| slot venue | kanal agen | 40,00 | 0,00 |

Okupansi total = 37.270 ÷ 37.293 = **0,9993832623**. Faktor serap = min(1; okupansi ÷ 0,65) = **1**.

### b. Pendapatan (K-10 sampai K-16)

Porsi jam henti = 20 ÷ (10 × 31) = 0,064516129.

| Kanal | Harga efektif | Tiket kotor | Potongan | Persen kompensasi | Kompensasi | Tiket neto | Venue |
|---|---|---|---|---|---|---|---|
| kanal loket | 115.000 | 1.283.400.000,00 | 0,00 | 0,0322580645 | 41.400.000,00 | 1.242.000.000,00 | 0 × 0 = 0 |
| kanal online | 109.250 | 1.930.447.500,00 | 96.522.375,00 | 0,0322580645 | 59.158.875,00 | 1.774.766.250,00 | 30 × 7.500.000 = 225.000.000 |
| kanal agen | 97.750 | 818.167.500,00 | 81.816.750,00 | 0,0193548387 | 14.251.950,00 | 722.098.800,00 | 40 × 7.000.000 = 280.000.000 |

| Lini | Kanal | Transaksi × nilai |
|---|---|---|
| makanan dan minuman | kanal loket | 11.160 × 1 × 45.000 = 502.200.000,00 |
| makanan dan minuman | kanal online | 17.670 × 1 × 45.000 = 795.150.000,00 |
| makanan dan minuman | kanal agen | 8.370 × 1 × 40.000 = 334.800.000,00 |
| merchandise | kanal loket | 11.160 × 0,1 × 120.000 = 133.920.000,00 |
| merchandise | kanal online | 17.670 × 0,1 × 120.000 = 212.040.000,00 |
| merchandise | kanal agen | 8.370 × 0,1 × 110.000 = 92.070.000,00 |
| wahana berbayar | kanal loket | 11.160 × 0,4 × 25.000 = 111.600.000,00 |
| wahana berbayar | kanal online | 17.670 × 0,4 × 25.000 = 176.700.000,00 |
| wahana berbayar | kanal agen | 8.370 × 0,4 × 20.000 = 66.960.000,00 |

| Kanal | Neto kapasitas | Belanja | Pendapatan neto kanal |
|---|---|---|---|
| kanal loket | 1.242.000.000,00 | 747.720.000,00 | **1.989.720.000,00** |
| kanal online | 1.999.766.250,00 | 1.183.890.000,00 | **3.183.656.250,00** |
| kanal agen | 1.002.098.800,00 | 493.830.000,00 | **1.495.928.800,00** |

**Pendapatan bersih** = **6.669.305.050,00**.

### c. Uang muka, tiket hangus, pungutan, aset kontrak (K-18 sampai K-19b)

| Kanal | Uang muka: lalu + diterima − diperhitungkan | Tiket hangus | Pajak hiburan = saldo akhir | Disetor | Aset kontrak |
|---|---|---|---|---|---|
| kanal loket | 0,00 + 0,00 − 0,00 = **0,00** | 0,00 | 128.340.000,00 | 110.000.000,00 | 0,00 |
| kanal online | 450.000.000,00 + 1.077.723.750,00 − 538.861.875,00 = **988.861.875,00** | 57.913.425,00 | 205.892.512,50 | 170.000.000,00 | 0,00 |
| kanal agen | 250.000.000,00 + 329.450.250,00 − 109.816.750,00 = **469.633.500,00** | 8.181.675,00 | 101.635.075,00 | 80.000.000,00 | 64.651.535,48 |

Diperhitungkan: kanal online = 1.077.723.750,00 ÷ 2; kanal agen = 329.450.250,00 ÷ 3.

### d. Bahan dan energi (K-24 sampai K-28)

| Bahan | Stok lalu | Pemakaian | Target akhir | Dibeli | Pembelian Rp | Harga rata-rata | Pemakaian Rp | Saldo Rp |
|---|---|---|---|---|---|---|---|---|
| bahan makanan minuman | 900 | 13020 | 5425 × 7 ÷ 31 = 1225 | 13345 | × 40.000 = 533.800.000,00 | 40.000,0000 | 520.800.000,00 | **49.000.000,00** |
| stok merchandise | 1500 | 3720 | 1550 × 45 ÷ 31 = 2250 | 4470 | × 55.000 = 245.850.000,00 | 55.000,0000 | 204.600.000,00 | **123.750.000,00** |
| bahan kimia kolam | 600 | 744 | 310 × 30 ÷ 31 = 300 | 444 | × 35.000 = 15.540.000,00 | 35.000,0000 | 26.040.000,00 | **10.500.000,00** |

Energi langsung: kuota pengunjung 37.200 × 3.135 × indeks = 117.088.488,00; slot venue 70 × 398.500 × indeks = 28.006.580,00. Jumlah **145.095.068,00**.

### e. SDM (K-50 sampai K-58)

Upah harian = 9.300,00 jam × 22.000 × 1 = **204.600.000,00**.

| Kelompok | Dasar upah | Gaji bulanan | Harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.000.000 | 330.000.000,00 | 204.600.000,00 | 25.000.000,00 | 25.000.000,00 | 31.620.000,00 | 616.220.000,00 | 68.980.645,16 | 12.240.000,00 | 250.000.000,00 | 25.000.000,00 |
| TIDAK_LANGSUNG | 4.900.000 | 180.075.000,00 | 0,00 | 14.291.666,67 | 14.291.666,67 | 18.076.100,00 | 226.734.433,33 | 23.235.483,87 | 6.997.200,00 | 142.916.666,67 | 14.291.666,67 |
| STAF_PABRIK | 11.000.000 | 88.000.000,00 | 0,00 | 7.333.333,33 | 7.333.333,33 | 9.115.200,00 | 111.781.866,67 | 11.354.838,71 | 3.528.464,52 | 73.333.333,33 | 7.333.333,33 |
| JUAL | 8.500.000 | 51.000.000,00 | 0,00 | 4.250.000,00 | 4.250.000,00 | 5.375.400,00 | 64.875.400,00 | 6.580.645,16 | 2.080.800,00 | 42.500.000,00 | 4.250.000,00 |
| UMUM | 12.500.000 | 112.500.000,00 | 0,00 | 9.375.000,00 | 18.750.000,00 | 11.227.500,00 | 151.852.500,00 | 14.516.129,03 | 4.346.129,03 | 93.750.000,00 | 18.750.000,00 |

### f. Aset dan sewa (K-60 sampai K-64)

| Aset | Harga akhir | Penyusutan | Akumulasi akhir | Belanja modal | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|
| bangunan dan kolam | 38.000.000.000,00 | 126.666.666,67 | 15.326.666.666,67 | 0,00 | 0,00 | 0,00 |
| wahana dan mesin | 14.000.000.000,00 | 106.666.666,67 | 9.706.666.666,67 | 0,00 | 0,00 | 0,00 |
| wahana baru | 0,00 | 0,00 | 0,00 | 700.000.000,00 | 700.000.000,00 | 0,00 |
| kendaraan operasional | 360.000.000,00 | 3.229.166,67 | 158.229.166,67 | 0,00 | 0,00 | 0,00 |
| peralatan kantor | 300.000.000,00 | 6.250.000,00 | 193.750.000,00 | 0,00 | 0,00 | 0,00 |

Sewa: 0,00 + 0,00 + bunga 0,00 − bayar 0,00 = 0,00; aset hak guna 0,00. **Penyusutan total** = 242.812.500,00 + 0,00 = **242.812.500,00**.

### g. Pool dan beban pokok (K-29 sampai K-37)

| Pool | Nilai dasar | Variabel | Tetap | Terserap | Ke kuota pengunjung | Ke slot venue | Mengikuti kegiatan |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 226.734.433,33 | 45.346.886,67 | 181.387.546,67 | 181.387.546,67 | 207.951.699,21 | 18.782.734,12 | 0,00 |
| staf operasi | 111.781.866,67 | 0,00 | 111.781.866,67 | 111.781.866,67 | 102.521.830,37 | 9.260.036,29 | 0,00 |
| penyusutan aset operasi | 233.333.333,33 | 0,00 | 233.333.333,33 | 233.333.333,33 | 190.350.877,19 | 42.982.456,14 | 0,00 |
| listrik fasilitas | 130.520.000,00 | 65.260.000,00 | 65.260.000,00 | 65.260.000,00 | 106.476.842,11 | 24.043.157,89 | 45.782.400,00 |
| air dan utilitas | 45.180.000,00 | 18.072.000,00 | 27.108.000,00 | 27.108.000,00 | 45.095.143,55 | 84.856,45 | 11.225.724,00 |
| pemeliharaan peralatan | 95.380.000,00 | 28.614.000,00 | 66.766.000,00 | 66.766.000,00 | 77.810.000,00 | 17.570.000,00 | 27.469.440,00 |
| pemeliharaan bangunan | 75.300.000,00 | 0,00 | 75.300.000,00 | 75.300.000,00 | 72.403.846,15 | 2.896.153,85 | 0,00 |
| kebersihan dan keamanan | 85.340.000,00 | 0,00 | 85.340.000,00 | 85.340.000,00 | 82.057.692,31 | 3.282.307,69 | 0,00 |
| keselamatan dan mutu | 25.100.000,00 | 0,00 | 25.100.000,00 | 25.100.000,00 | 25.052.857,53 | 47.142,47 | 0,00 |
| asuransi operasi | 40.160.000,00 | 0,00 | 40.160.000,00 | 40.160.000,00 | 32.762.105,26 | 7.397.894,74 | 0,00 |

**Beban kapasitas menganggur** = 911.536.746,67 × (1 − 1) = **0,00**.

| Tipe | Bahan | Upah langsung | Energi | Alokasi pool | Mengikuti kegiatan | Beban pokok |
|---|---|---|---|---|---|---|
| kuota pengunjung | 26.040.000,00 | 565.172.189,35 | 117.088.488,00 | 942.482.893,68 | 70.962.720,00 | **1.721.746.291,03** |
| slot venue | 0,00 | 51.047.810,65 | 28.006.580,00 | 126.346.739,65 | 13.514.844,00 | **218.915.974,30** |

Beban pokok belanja: makanan dan minuman 520.800.000,00; merchandise 204.600.000,00; wahana berbayar 0,00. **Beban pokok penjualan** = 1.940.662.265,33 + 725.400.000,00 + 0,00 = **2.666.062.265,33**.

### h. Beban, lain-lain, laba (K-40 sampai K-45, K-100)

| Kanal | Dasar tagihan | Piutang | Cadangan |
|---|---|---|---|
| kanal loket | 1.989.720.000,00 − 0,00 = 1.989.720.000,00 | × 0 ÷ 31 = 0,00 | 0,00 |
| kanal online | 3.183.656.250,00 − 538.861.875,00 = 2.644.794.375,00 | × 3 ÷ 31 = 255.947.842,74 | 511.895,69 |
| kanal agen | 1.495.928.800,00 − 109.816.750,00 = 1.386.112.050,00 | × 30 ÷ 31 = 1.341.398.758,06 | 20.120.981,37 |

**Beban penjualan** = komisi 149.592.880,00 + promosi 150.600.000,00 + listing 0,00 + SDM 64.875.400,00 + penyusutan 3.229.166,67 + kerugian piutang (9.892.877,06) + khusus 6.000.000,00 = **384.190.323,72**.

**Beban umum** = tunai 67.268.000,00 + SDM 151.852.500,00 + penyusutan 6.250.000,00 + imbalan kerja 10.000.000,00 + amortisasi 11.666.666,67 + biaya bersama 12.500.000,00 = **259.537.166,67**.

**Lain-lain** = pelepasan 0,00 + tiket hangus 66.095.100,00 + input 0,00 − provisi 15.000.000,00 = **51.095.100,00**.

**Laba usaha** = 6.669.305.050,00 − 2.666.062.265,33 − 384.190.323,72 − 259.537.166,67 + 51.095.100,00 = **3.410.610.394,28**. EBITDA **3.653.422.894,28**.

**Beban keuangan** = 131.250.000,00 + 4.166.666,67 + sewa 0,00 − pendapatan bunga 2.000.000,00 = **133.416.666,67**. **Laba sebelum pajak** = **3.277.193.727,61**.

### i. Pajak (K-80 sampai K-87)

PPh tahun berjalan = (3.277.193.727,61 + koreksi 6.000.000,00) × 22% = 722.302.620,07; beban kini **722.302.620,07**; tangguhan **-500.000,00**. **Laba bersih** = **2.555.391.107,54**; OCI 0,00. Utang PPh = 150.000.000,00 + 722.302.620,07 − 250.000.000,00 − 0,00 = **622.302.620,07**. Semua pos PPN nol.

Dasar pembelian non-bahan = beban umum tunai 67.268.000,00 + biaya operasi tunai 726.552.632,00 + promosi 150.600.000,00 + listing 0,00 + khusus 6.000.000,00 = **950.420.632,00**.

### j. Modal kerja, arus kas, neraca (K-90 sampai K-103)

**Aset modal kerja** = piutang 1.597.346.600,81 − cadangan 20.632.877,06 + persediaan 183.250.000,00 + aset kontrak 64.651.535,48 + dibayar di muka 128.333.333,33 = **1.952.948.592,57**.

**Liabilitas modal kerja** = utang usaha 769.538.709,68 + utang lain 766.468.251,61 + akrual 153.642.702,97 + THR 602.500.000,00 + gaji 124.667.741,94 + BPJS 29.192.593,55 + bonus 69.625.000,00 + imbalan kerja 760.000.000,00 + PPh 622.302.620,07 + provisi 45.000.000,00 + uang muka 1.458.495.375,00 + pungutan 435.867.587,50 = **5.837.300.582,32**.

**Operasi** = 2.555.391.107,54 + 242.812.500,00 + (-500.000,00) − 0,00 − (1.952.948.592,57 − 998.760.000,00) + (5.837.300.582,32 − 3.266.326.130,00) − 0,00 = **4.414.489.467,28**.

**Investasi** = 0,00 − 700.000.000,00 = **-700.000.000,00**. **Pendanaan sebelum revolver** = −250.000.000,00 − 0,00 − 0,00 = **-250.000.000,00**; revolver **-400.000.000,00** (kas sebelum revolver 5.664.489.467,28).

**Kas akhir** = 2.200.000.000,00 + 4.414.489.467,28 + (-700.000.000,00) + (-650.000.000,00) = **5.264.489.467,28**. Metode langsung: + 7.119.764.976,21 − 3.655.275.508,92 + revolver (-400.000.000,00) = 5.264.489.467,28.

**Aset** = kas 5.264.489.467,28 + modal kerja 1.952.948.592,57 + aset tetap (52.660.000.000,00 − 25.385.312.500,00) + AdP 700.000.000,00 + hak guna 0,00 + pajak tangguhan 9.000.000,00 = **35.201.125.559,85**.

**Liabilitas** = 5.837.300.582,32 + 14.750.000.000,00 + 0,00 + 0,00 = **20.587.300.582,32**. **Ekuitas** = 8.000.000.000,00 + 6.613.824.977,54 + (0,00) = **14.613.824.977,54**. Selisih 0,00.

### k. Pos memo (O.1)

Tiket neto = (tiket neto − komisi) ÷ pengunjung = 96.485,81. Biaya tetap per hari = 911.536.746,67 ÷ 31 = 29.404.411,18. Margin per pengunjung = (6.669.305.050,00 − 1.342.905.518,67) ÷ 37.200 = 143.182,78. Pengunjung impas per hari = 205,36.

## 4. Februari 2027 (28 hari; indeks inflasi 1,007012; indeks upah 1,04)

### a. Kapasitas dan volume (K-20 sampai K-23a)

| Tipe | Kapasitas | Diminta | Terjual | Okupansi | Jam orang | Jam alat | Luas |
|---|---|---|---|---|---|---|---|
| kuota pengunjung | 1.200 × 25 hari = 30.000 | 15.500 | 15.500 | 51,6667% | × 0,25 = 3.875,00 | × 0,05 = 775,00 | 30.000 |
| slot venue | 3 × 25 hari = 75 | 45 | 45 | 60% | × 12 = 540,00 | × 6 = 270,00 | 1.200 |

| Tipe | Kanal | Terjual | Ditolak |
|---|---|---|---|
| kuota pengunjung | kanal loket | 5.000,00 | 0,00 |
| kuota pengunjung | kanal online | 7.500,00 | 0,00 |
| kuota pengunjung | kanal agen | 3.000,00 | 0,00 |
| slot venue | kanal loket | 0,00 | 0,00 |
| slot venue | kanal online | 20,00 | 0,00 |
| slot venue | kanal agen | 25,00 | 0,00 |

Okupansi total = 15.545 ÷ 30.075 = **0,5168744805**. Faktor serap = min(1; okupansi ÷ 0,65) = **0,7951915084**.

### b. Pendapatan (K-10 sampai K-16)

Porsi jam henti = 40 ÷ (10 × 25) = 0,16.

| Kanal | Harga efektif | Tiket kotor | Potongan | Persen kompensasi | Kompensasi | Tiket neto | Venue |
|---|---|---|---|---|---|---|---|
| kanal loket | 100.000 | 500.000.000,00 | 0,00 | 0,08 | 40.000.000,00 | 460.000.000,00 | 0 × 0 = 0 |
| kanal online | 95.000 | 712.500.000,00 | 35.625.000,00 | 0,08 | 54.150.000,00 | 622.725.000,00 | 20 × 7.500.000 = 150.000.000 |
| kanal agen | 85.000 | 255.000.000,00 | 25.500.000,00 | 0,048 | 11.016.000,00 | 218.484.000,00 | 25 × 7.000.000 = 175.000.000 |

| Lini | Kanal | Transaksi × nilai |
|---|---|---|
| makanan dan minuman | kanal loket | 5.000 × 1 × 45.000 = 225.000.000,00 |
| makanan dan minuman | kanal online | 7.500 × 1 × 45.000 = 337.500.000,00 |
| makanan dan minuman | kanal agen | 3.000 × 1 × 40.000 = 120.000.000,00 |
| merchandise | kanal loket | 5.000 × 0,1 × 120.000 = 60.000.000,00 |
| merchandise | kanal online | 7.500 × 0,1 × 120.000 = 90.000.000,00 |
| merchandise | kanal agen | 3.000 × 0,1 × 110.000 = 33.000.000,00 |
| wahana berbayar | kanal loket | 5.000 × 0,4 × 25.000 = 50.000.000,00 |
| wahana berbayar | kanal online | 7.500 × 0,4 × 25.000 = 75.000.000,00 |
| wahana berbayar | kanal agen | 3.000 × 0,4 × 20.000 = 24.000.000,00 |

| Kanal | Neto kapasitas | Belanja | Pendapatan neto kanal |
|---|---|---|---|
| kanal loket | 460.000.000,00 | 335.000.000,00 | **795.000.000,00** |
| kanal online | 772.725.000,00 | 502.500.000,00 | **1.275.225.000,00** |
| kanal agen | 393.484.000,00 | 177.000.000,00 | **570.484.000,00** |

**Pendapatan bersih** = **2.640.709.000,00**.

### c. Uang muka, tiket hangus, pungutan, aset kontrak (K-18 sampai K-19b)

| Kanal | Uang muka: lalu + diterima − diperhitungkan | Tiket hangus | Pajak hiburan = saldo akhir | Disetor | Aset kontrak |
|---|---|---|---|---|---|
| kanal loket | 0,00 + 0,00 − 0,00 = **0,00** | 0,00 | 50.000.000,00 | 128.340.000,00 | 0,00 |
| kanal online | 988.861.875,00 + 431.250.000,00 − 754.486.875,00 = **665.625.000,00** | 21.375.000,00 | 82.687.500,00 | 205.892.512,50 | 0,00 |
| kanal agen | 469.633.500,00 + 129.000.000,00 − 152.816.750,00 = **445.816.750,00** | 2.550.000,00 | 40.450.000,00 | 101.635.075,00 | 28.106.000,00 |

Diperhitungkan: kanal online = 1.077.723.750,00 ÷ 2 + 431.250.000,00 ÷ 2; kanal agen = 329.450.250,00 ÷ 3 + 129.000.000,00 ÷ 3.

### d. Bahan dan energi (K-24 sampai K-28)

| Bahan | Stok lalu | Pemakaian | Target akhir | Dibeli | Pembelian Rp | Harga rata-rata | Pemakaian Rp | Saldo Rp |
|---|---|---|---|---|---|---|---|---|
| bahan makanan minuman | 1225 | 5425 | 9275 × 7 ÷ 28 = 2318,75 | 6518,75 | × 40.000 = 260.750.000,00 | 40.000,0000 | 217.000.000,00 | **92.750.000,00** |
| stok merchandise | 2250 | 1550 | 2650 × 45 ÷ 28 = 4258,9286 | 3558,9286 | × 55.000 = 195.741.071,43 | 55.000,0000 | 85.250.000,00 | **234.241.071,43** |
| bahan kimia kolam | 300 | 310 | 530 × 30 ÷ 28 = 567,8571 | 577,8571 | × 35.000 = 20.225.000,00 | 35.000,0000 | 10.850.000,00 | **19.875.000,00** |

Energi langsung: kuota pengunjung 15.500 × 3.135 × indeks = 48.933.230,61; slot venue 45 × 398.500 × indeks = 18.058.242,69. Jumlah **66.991.473,30**.

### e. SDM (K-50 sampai K-58)

Upah harian = 3.875,00 jam × 22.000 × 1,04 = **88.660.000,00**.

| Kelompok | Dasar upah | Gaji bulanan | Harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.200.000 | 343.200.000,00 | 88.660.000,00 | 26.000.000,00 | 26.000.000,00 | 32.884.800,00 | 516.744.800,00 | 61.694.285,71 | 14.093.485,71 | 276.000.000,00 | 51.000.000,00 |
| TIDAK_LANGSUNG | 5.096.000 | 187.278.000,00 | 0,00 | 14.863.333,33 | 14.863.333,33 | 18.799.144,00 | 235.803.810,67 | 26.754.000,00 | 8.056.776,00 | 157.780.000,00 | 29.155.000,00 |
| STAF_PABRIK | 11.440.000 | 91.520.000,00 | 0,00 | 7.626.666,67 | 7.626.666,67 | 9.415.808,00 | 116.189.141,33 | 13.074.285,71 | 4.035.346,29 | 80.960.000,00 | 14.960.000,00 |
| JUAL | 8.840.000 | 53.040.000,00 | 0,00 | 4.420.000,00 | 4.420.000,00 | 5.590.416,00 | 67.470.416,00 | 7.577.142,86 | 2.395.892,57 | 46.920.000,00 | 8.670.000,00 |
| UMUM | 13.000.000 | 117.000.000,00 | 0,00 | 9.750.000,00 | 19.500.000,00 | 11.431.800,00 | 157.681.800,00 | 16.714.285,71 | 4.899.342,86 | 103.500.000,00 | 38.250.000,00 |

### f. Aset dan sewa (K-60 sampai K-64)

| Aset | Harga akhir | Penyusutan | Akumulasi akhir | Belanja modal | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|
| bangunan dan kolam | 38.000.000.000,00 | 126.666.666,67 | 15.453.333.333,33 | 0,00 | 0,00 | 0,00 |
| wahana dan mesin | 14.000.000.000,00 | 106.666.666,67 | 9.813.333.333,33 | 0,00 | 0,00 | 0,00 |
| wahana baru | 0,00 | 0,00 | 0,00 | 1.100.000.000,00 | 1.800.000.000,00 | 0,00 |
| kendaraan operasional | 360.000.000,00 | 3.229.166,67 | 161.458.333,33 | 0,00 | 0,00 | 0,00 |
| peralatan kantor | 300.000.000,00 | 6.250.000,00 | 200.000.000,00 | 0,00 | 0,00 | 0,00 |

Sewa: 0,00 + 321.837.316,95 + bunga 0,00 − bayar 15.000.000,00 = 306.837.316,95; aset hak guna 308.427.428,75. **Penyusutan total** = 242.812.500,00 + 13.409.888,21 = **256.222.388,21**.

### g. Pool dan beban pokok (K-29 sampai K-37)

| Pool | Nilai dasar | Variabel | Tetap | Terserap | Ke kuota pengunjung | Ke slot venue | Mengikuti kegiatan |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 235.803.810,67 | 47.160.762,13 | 188.643.048,53 | 150.007.350,31 | 173.052.420,32 | 24.115.692,12 | 0,00 |
| staf operasi | 116.189.141,33 | 0,00 | 116.189.141,33 | 92.392.618,56 | 81.092.049,13 | 11.300.569,43 | 0,00 |
| penyusutan aset operasi | 246.743.221,54 | 0,00 | 246.743.221,54 | 196.208.114,53 | 145.513.194,98 | 50.694.919,54 | 0,00 |
| listrik fasilitas | 130.911.560,00 | 65.455.780,00 | 65.455.780,00 | 52.049.880,43 | 87.145.346,25 | 30.360.314,18 | 21.046.550,80 |
| air dan utilitas | 45.315.540,00 | 18.126.216,00 | 27.189.324,00 | 21.620.719,56 | 39.631.875,28 | 115.060,28 | 4.696.200,46 |
| pemeliharaan peralatan | 95.666.140,00 | 28.699.842,00 | 66.966.298,00 | 53.251.031,52 | 60.776.963,61 | 21.173.909,90 | 12.627.930,48 |
| pemeliharaan bangunan | 75.525.900,00 | 0,00 | 75.525.900,00 | 60.057.554,34 | 57.747.648,41 | 2.309.905,94 | 0,00 |
| kebersihan dan keamanan | 85.596.020,00 | 0,00 | 85.596.020,00 | 68.065.228,26 | 65.447.334,86 | 2.617.893,39 | 0,00 |
| keselamatan dan mutu | 25.175.300,00 | 0,00 | 25.175.300,00 | 20.019.184,78 | 19.961.232,82 | 57.951,97 | 0,00 |
| asuransi operasi | 40.280.480,00 | 0,00 | 40.280.480,00 | 32.030.695,65 | 23.754.822,13 | 8.275.873,52 | 0,00 |

**Beban kapasitas menganggur** = 937.764.513,41 × (1 − 0,7951915084) = **192.062.135,46**.

| Tipe | Bahan | Upah langsung | Energi | Alokasi pool | Mengikuti kegiatan | Beban pokok |
|---|---|---|---|---|---|---|
| kuota pengunjung | 10.850.000,00 | 453.541.585,50 | 48.933.230,61 | 754.122.887,81 | 29.656.503,40 | **1.297.104.207,32** |
| slot venue | 0,00 | 63.203.214,50 | 18.058.242,69 | 151.022.090,27 | 8.714.178,34 | **240.997.725,80** |

Beban pokok belanja: makanan dan minuman 217.000.000,00; merchandise 85.250.000,00; wahana berbayar 0,00. **Beban pokok penjualan** = 1.538.101.933,12 + 302.250.000,00 + 192.062.135,46 = **2.032.414.068,58**.

### h. Beban, lain-lain, laba (K-40 sampai K-45, K-100)

| Kanal | Dasar tagihan | Piutang | Cadangan |
|---|---|---|---|
| kanal loket | 795.000.000,00 − 0,00 = 795.000.000,00 | × 0 ÷ 28 = 0,00 | 0,00 |
| kanal online | 1.275.225.000,00 − 754.486.875,00 = 520.738.125,00 | × 3 ÷ 28 = 55.793.370,54 | 111.586,74 |
| kanal agen | 570.484.000,00 − 152.816.750,00 = 417.667.250,00 | × 30 ÷ 28 = 447.500.625,00 | 6.712.509,38 |

**Beban penjualan** = komisi 57.048.400,00 + promosi 70.490.840,00 + listing 0,00 + SDM 67.470.416,00 + penyusutan 3.229.166,67 + kerugian piutang (-13.808.780,94) + khusus 4.000.000,00 = **188.430.041,73**.

**Beban umum** = tunai 67.469.804,00 + SDM 157.681.800,00 + penyusutan 6.250.000,00 + imbalan kerja 10.000.000,00 + amortisasi 11.666.666,67 + biaya bersama 12.500.000,00 = **265.568.270,67**.

**Lain-lain** = pelepasan 0,00 + tiket hangus 23.925.000,00 + input 0,00 − provisi 0,00 = **23.925.000,00**.

**Laba usaha** = 2.640.709.000,00 − 2.032.414.068,58 − 188.430.041,73 − 265.568.270,67 + 23.925.000,00 = **178.221.619,03**. EBITDA **434.444.007,23**.

**Beban keuangan** = 129.062.500,00 + 0,00 + sewa 0,00 − pendapatan bunga 2.000.000,00 = **127.062.500,00**. **Laba sebelum pajak** = **51.159.119,03**.

### i. Pajak (K-80 sampai K-87)

PPh tahun berjalan = (3.328.352.846,64 + koreksi 12.000.000,00) × 22% = 734.877.626,26; beban kini **12.575.006,19**; tangguhan **-500.000,00**. **Laba bersih** = **39.084.112,84**; OCI 0,00. Utang PPh = 622.302.620,07 + 12.575.006,19 − 250.000.000,00 − 0,00 = **384.877.626,26**. Semua pos PPN nol.

Dasar pembelian non-bahan = beban umum tunai 67.469.804,00 + biaya operasi tunai 603.833.095,04 + promosi 70.490.840,00 + listing 0,00 + khusus 4.000.000,00 = **745.793.739,04**.

### j. Modal kerja, arus kas, neraca (K-90 sampai K-103)

**Aset modal kerja** = piutang 503.293.995,54 − cadangan 6.824.096,12 + persediaan 346.866.071,43 + aset kontrak 28.106.000,00 + dibayar di muka 116.666.666,67 = **988.108.637,51**.

**Liabilitas modal kerja** = utang usaha 510.767.219,39 + utang lain 665.887.267,00 + akrual 143.850.621,22 + THR 665.160.000,00 + gaji 125.814.000,00 + BPJS 33.480.843,43 + bonus 142.035.000,00 + imbalan kerja 764.000.000,00 + PPh 384.877.626,26 + provisi 39.000.000,00 + uang muka 1.111.441.750,00 + pungutan 173.137.500,00 = **4.759.451.827,30**.

**Operasi** = 39.084.112,84 + 256.222.388,21 + (-500.000,00) − 0,00 − (988.108.637,51 − 1.952.948.592,57) + (4.759.451.827,30 − 5.837.300.582,32) − 0,00 = **181.797.701,08**.

**Investasi** = 0,00 − 1.100.000.000,00 = **-1.100.000.000,00**. **Pendanaan sebelum revolver** = −250.000.000,00 − 15.000.000,00 − 0,00 = **-265.000.000,00**; revolver **0,00** (kas sebelum revolver 4.081.287.168,37).

**Kas akhir** = 5.264.489.467,28 + 181.797.701,08 + (-1.100.000.000,00) + (-265.000.000,00) = **4.081.287.168,37**. Metode langsung: + 3.623.316.015,75 − 4.806.518.314,67 + revolver (0,00) = 4.081.287.168,37.

**Aset** = kas 4.081.287.168,37 + modal kerja 988.108.637,51 + aset tetap (52.660.000.000,00 − 25.628.125.000,00) + AdP 1.800.000.000,00 + hak guna 308.427.428,75 + pajak tangguhan 9.500.000,00 = **34.219.198.234,63**.

**Liabilitas** = 4.759.451.827,30 + 14.500.000.000,00 + 0,00 + 306.837.316,95 = **19.566.289.144,25**. **Ekuitas** = 8.000.000.000,00 + 6.652.909.090,38 + (0,00) = **14.652.909.090,38**. Selisih 0,00.

### k. Pos memo (O.1)

Tiket neto = (tiket neto − komisi) ÷ pengunjung = 80.268,43. Biaya tetap per hari = 937.764.513,41 ÷ 25 = 37.510.580,54. Margin per pengunjung = (2.640.709.000,00 − 666.564.755,18) ÷ 15.500 = 127.364,14. Pengunjung impas per hari = 294,51.

## 5. Maret 2027 (31 hari; indeks inflasi 1,01204706; indeks upah 1,04)

### a. Kapasitas dan volume (K-20 sampai K-23a)

| Tipe | Kapasitas | Diminta | Terjual | Okupansi | Jam orang | Jam alat | Luas |
|---|---|---|---|---|---|---|---|
| kuota pengunjung | 1.200 × 31 hari = 37.200 | 26.500 | 26.500 | 71,2366% | × 0,25 = 6.625,00 | × 0,05 = 1.325,00 | 30.000 |
| slot venue | 3 × 31 hari = 93 | 80 | 80 | 86,0215% | × 12 = 960,00 | × 6 = 480,00 | 1.200 |

| Tipe | Kanal | Terjual | Ditolak |
|---|---|---|---|
| kuota pengunjung | kanal loket | 8.000,00 | 0,00 |
| kuota pengunjung | kanal online | 12.500,00 | 0,00 |
| kuota pengunjung | kanal agen | 6.000,00 | 0,00 |
| slot venue | kanal loket | 0,00 | 0,00 |
| slot venue | kanal online | 35,00 | 0,00 |
| slot venue | kanal agen | 45,00 | 0,00 |

Okupansi total = 26.580 ÷ 37.293 = **0,7127342933**. Faktor serap = min(1; okupansi ÷ 0,65) = **1**.

### b. Pendapatan (K-10 sampai K-16)

Porsi jam henti = 10 ÷ (10 × 31) = 0,0322580645.

| Kanal | Harga efektif | Tiket kotor | Potongan | Persen kompensasi | Kompensasi | Tiket neto | Venue |
|---|---|---|---|---|---|---|---|
| kanal loket | 105.000 | 840.000.000,00 | 0,00 | 0,0161290323 | 13.548.387,10 | 826.451.612,90 | 0 × 0 = 0 |
| kanal online | 99.750 | 1.246.875.000,00 | 62.343.750,00 | 0,0161290323 | 19.105.342,74 | 1.165.425.907,26 | 35 × 7.500.000 = 262.500.000 |
| kanal agen | 89.250 | 535.500.000,00 | 53.550.000,00 | 0,0096774194 | 4.664.032,26 | 477.285.967,74 | 45 × 7.000.000 = 315.000.000 |

| Lini | Kanal | Transaksi × nilai |
|---|---|---|
| makanan dan minuman | kanal loket | 8.000 × 1 × 45.000 = 360.000.000,00 |
| makanan dan minuman | kanal online | 12.500 × 1 × 45.000 = 562.500.000,00 |
| makanan dan minuman | kanal agen | 6.000 × 1 × 40.000 = 240.000.000,00 |
| merchandise | kanal loket | 8.000 × 0,1 × 120.000 = 96.000.000,00 |
| merchandise | kanal online | 12.500 × 0,1 × 120.000 = 150.000.000,00 |
| merchandise | kanal agen | 6.000 × 0,1 × 110.000 = 66.000.000,00 |
| wahana berbayar | kanal loket | 8.000 × 0,4 × 25.000 = 80.000.000,00 |
| wahana berbayar | kanal online | 12.500 × 0,4 × 25.000 = 125.000.000,00 |
| wahana berbayar | kanal agen | 6.000 × 0,4 × 20.000 = 48.000.000,00 |

| Kanal | Neto kapasitas | Belanja | Pendapatan neto kanal |
|---|---|---|---|
| kanal loket | 826.451.612,90 | 536.000.000,00 | **1.362.451.612,90** |
| kanal online | 1.427.925.907,26 | 837.500.000,00 | **2.265.425.907,26** |
| kanal agen | 792.285.967,74 | 354.000.000,00 | **1.146.285.967,74** |

**Pendapatan bersih** = **4.774.163.487,90**.

### c. Uang muka, tiket hangus, pungutan, aset kontrak (K-18 sampai K-19b)

| Kanal | Uang muka: lalu + diterima − diperhitungkan | Tiket hangus | Pajak hiburan = saldo akhir | Disetor | Aset kontrak |
|---|---|---|---|---|---|
| kanal loket | 0,00 + 0,00 − 0,00 = **0,00** | 0,00 | 84.000.000,00 | 50.000.000,00 | 0,00 |
| kanal online | 665.625.000,00 + 754.687.500,00 − 592.968.750,00 = **827.343.750,00** | 37.406.250,00 | 144.703.125,00 | 82.687.500,00 | 0,00 |
| kanal agen | 445.816.750,00 + 255.150.000,00 − 237.866.750,00 = **463.100.000,00** | 5.355.000,00 | 79.695.000,00 | 40.450.000,00 | 51.115.223,73 |

Diperhitungkan: kanal online = 431.250.000,00 ÷ 2 + 754.687.500,00 ÷ 2; kanal agen = 329.450.250,00 ÷ 3 + 129.000.000,00 ÷ 3 + 255.150.000,00 ÷ 3.

### d. Bahan dan energi (K-24 sampai K-28)

| Bahan | Stok lalu | Pemakaian | Target akhir | Dibeli | Pembelian Rp | Harga rata-rata | Pemakaian Rp | Saldo Rp |
|---|---|---|---|---|---|---|---|---|
| bahan makanan minuman | 2318,75 | 9275 | 9275 × 7 ÷ 31 = 2094,3548 | 9050,6048 | × 41.500 = 375.600.100,81 | 41.194,0789 | 382.075.082,24 | **86.275.018,57** |
| stok merchandise | 4258,9286 | 2650 | 2650 × 45 ÷ 31 = 3846,7742 | 2237,8456 | × 55.000 = 123.081.509,22 | 55.000,0000 | 145.750.000,00 | **211.572.580,65** |
| bahan kimia kolam | 567,8571 | 530 | 530 × 30 ÷ 31 = 512,9032 | 475,0461 | × 35.000 = 16.626.612,90 | 35.000,0000 | 18.550.000,00 | **17.951.612,90** |

Energi langsung: kuota pengunjung 26.500 × 3.135 × indeks = 84.078.339,63; slot venue 80 × 398.500 × indeks = 32.264.060,27. Jumlah **116.342.399,90**.

### e. SDM (K-50 sampai K-58)

Upah harian = 6.625,00 jam × 22.000 × 1,04 = **151.580.000,00**.

| Kelompok | Dasar upah | Gaji bulanan | Harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.200.000 | 343.200.000,00 | 151.580.000,00 | 26.000.000,00 | 26.000.000,00 | 32.884.800,00 | 579.664.800,00 | 63.842.580,65 | 12.729.600,00 | 0,00 | 77.000.000,00 |
| TIDAK_LANGSUNG | 5.096.000 | 187.278.000,00 | 0,00 | 14.863.333,33 | 14.863.333,33 | 18.799.144,00 | 235.803.810,67 | 24.164.903,23 | 7.277.088,00 | 0,00 | 44.018.333,33 |
| STAF_PABRIK | 11.440.000 | 91.520.000,00 | 0,00 | 7.626.666,67 | 7.626.666,67 | 9.415.808,00 | 116.189.141,33 | 11.809.032,26 | 3.644.828,90 | 0,00 | 22.586.666,67 |
| JUAL | 8.840.000 | 53.040.000,00 | 0,00 | 4.420.000,00 | 4.420.000,00 | 5.590.416,00 | 67.470.416,00 | 6.843.870,97 | 2.164.032,00 | 0,00 | 13.090.000,00 |
| UMUM | 13.000.000 | 117.000.000,00 | 0,00 | 9.750.000,00 | 19.500.000,00 | 11.431.800,00 | 157.681.800,00 | 15.096.774,19 | 4.425.212,90 | 0,00 | 57.750.000,00 |

THR dibayar: 727.820.000,00.

### f. Aset dan sewa (K-60 sampai K-64)

| Aset | Harga akhir | Penyusutan | Akumulasi akhir | Belanja modal | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|
| bangunan dan kolam | 38.000.000.000,00 | 126.666.666,67 | 15.580.000.000,00 | 0,00 | 0,00 | 0,00 |
| wahana dan mesin | 14.000.000.000,00 | 106.666.666,67 | 9.920.000.000,00 | 0,00 | 0,00 | 0,00 |
| wahana baru | 1.800.000.000,00 | 15.000.000,00 | 15.000.000,00 | 0,00 | 0,00 | 0,00 |
| kendaraan operasional | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 1.458.333,33 |
| peralatan kantor | 300.000.000,00 | 6.250.000,00 | 206.250.000,00 | 0,00 | 0,00 | 0,00 |

Sewa: 306.837.316,95 + 0,00 + bunga 3.068.373,17 − bayar 15.000.000,00 = 294.905.690,12; aset hak guna 295.017.540,54. **Penyusutan total** = 254.583.333,33 + 13.409.888,21 = **267.993.221,54**.

### g. Pool dan beban pokok (K-29 sampai K-37)

| Pool | Nilai dasar | Variabel | Tetap | Terserap | Ke kuota pengunjung | Ke slot venue | Mengikuti kegiatan |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 235.803.810,67 | 47.160.762,13 | 188.643.048,53 | 188.643.048,53 | 205.959.162,25 | 29.844.648,42 | 0,00 |
| staf operasi | 116.189.141,33 | 0,00 | 116.189.141,33 | 116.189.141,33 | 101.483.594,11 | 14.705.547,22 | 0,00 |
| penyusutan aset operasi | 261.743.221,54 | 0,00 | 261.743.221,54 | 261.743.221,54 | 192.138.375,92 | 69.604.845,62 | 0,00 |
| listrik fasilitas | 131.566.117,80 | 65.783.058,90 | 65.783.058,90 | 65.783.058,90 | 96.579.006,14 | 34.987.111,66 | 36.534.898,87 |
| air dan utilitas | 45.542.117,70 | 18.216.847,08 | 27.325.270,62 | 27.325.270,62 | 45.405.045,86 | 137.071,84 | 8.070.063,26 |
| pemeliharaan peralatan | 96.144.470,70 | 28.843.341,21 | 67.301.129,49 | 67.301.129,49 | 70.576.966,03 | 25.567.504,67 | 21.920.939,32 |
| pemeliharaan bangunan | 75.903.529,50 | 0,00 | 75.903.529,50 | 75.903.529,50 | 72.984.162,98 | 2.919.366,52 | 0,00 |
| kebersihan dan keamanan | 86.024.000,10 | 0,00 | 86.024.000,10 | 86.024.000,10 | 82.715.384,71 | 3.308.615,39 | 0,00 |
| keselamatan dan mutu | 25.301.176,50 | 0,00 | 25.301.176,50 | 25.301.176,50 | 25.225.025,48 | 76.151,02 | 0,00 |
| asuransi operasi | 40.481.882,40 | 0,00 | 40.481.882,40 | 40.481.882,40 | 29.716.617,27 | 10.765.265,13 | 0,00 |

**Beban kapasitas menganggur** = 954.695.458,92 × (1 − 1) = **0,00**.

| Tipe | Bahan | Upah langsung | Energi | Alokasi pool | Mengikuti kegiatan | Beban pokok |
|---|---|---|---|---|---|---|
| kuota pengunjung | 18.550.000,00 | 506.299.182,60 | 84.078.339,63 | 922.783.340,76 | 50.956.569,47 | **1.582.667.432,46** |
| slot venue | 0,00 | 73.365.617,40 | 32.264.060,27 | 191.916.127,48 | 15.569.331,97 | **313.115.137,13** |

Beban pokok belanja: makanan dan minuman 382.075.082,24; merchandise 145.750.000,00; wahana berbayar 0,00. **Beban pokok penjualan** = 1.895.782.569,58 + 527.825.082,24 + 0,00 = **2.423.607.651,82**.

### h. Beban, lain-lain, laba (K-40 sampai K-45, K-100)

| Kanal | Dasar tagihan | Piutang | Cadangan |
|---|---|---|---|
| kanal loket | 1.362.451.612,90 − 0,00 = 1.362.451.612,90 | × 0 ÷ 31 = 0,00 | 0,00 |
| kanal online | 2.265.425.907,26 − 592.968.750,00 = 1.672.457.157,26 | × 3 ÷ 31 = 161.850.692,64 | 323.701,39 |
| kanal agen | 1.146.285.967,74 − 237.866.750,00 = 908.419.217,74 | × 30 ÷ 31 = 879.115.372,01 | 13.186.730,58 |

**Beban penjualan** = komisi 114.628.596,77 + promosi 111.325.176,60 + listing 12.000.000,00 + SDM 67.470.416,00 + penyusutan 0,00 + kerugian piutang (6.686.335,85) + khusus 6.000.000,00 = **318.110.525,22**.

**Beban umum** = tunai 67.807.153,02 + SDM 157.681.800,00 + penyusutan 6.250.000,00 + imbalan kerja 10.000.000,00 + amortisasi 11.666.666,67 + biaya bersama 12.500.000,00 = **265.905.619,69**.

**Lain-lain** = pelepasan 1.458.333,33 + tiket hangus 42.761.250,00 + input 4.000.000,00 − provisi 0,00 = **48.219.583,33**.

**Laba usaha** = 4.774.163.487,90 − 2.423.607.651,82 − 318.110.525,22 − 265.905.619,69 + 48.219.583,33 = **1.814.759.274,51**. EBITDA **2.082.752.496,05**.

**Beban keuangan** = 126.875.000,00 + 0,00 + sewa 3.068.373,17 − pendapatan bunga 2.000.000,00 = **127.943.373,17**. **Laba sebelum pajak** = **1.686.815.901,34**.

### i. Pajak (K-80 sampai K-87)

PPh tahun berjalan = (5.015.168.747,97 + koreksi 18.000.000,00) × 22% = 1.107.297.124,55; beban kini **372.419.498,29**; tangguhan **-500.000,00**. **Laba bersih** = **1.314.896.403,04**; OCI -5.000.000,00. Utang PPh = 384.877.626,26 + 372.419.498,29 − 250.000.000,00 − 120.000.000,00 = **387.297.124,55**. Semua pos PPN nol.

Dasar pembelian non-bahan = beban umum tunai 67.807.153,02 + biaya operasi tunai 683.831.596,04 + promosi 111.325.176,60 + listing 12.000.000,00 + khusus 6.000.000,00 = **880.963.925,66**.

### j. Modal kerja, arus kas, neraca (K-90 sampai K-103)

**Aset modal kerja** = piutang 1.040.966.064,65 − cadangan 13.510.431,97 + persediaan 315.799.212,12 + aset kontrak 51.115.223,73 + dibayar di muka 105.000.000,00 = **1.499.370.068,52**.

**Liabilitas modal kerja** = utang usaha 498.685.377,03 + utang lain 710.454.778,76 + akrual 145.478.467,56 + THR 0,00 + gaji 121.757.161,29 + BPJS 30.240.761,81 + bonus 214.445.000,00 + imbalan kerja 779.000.000,00 + PPh 387.297.124,55 + provisi 39.000.000,00 + uang muka 1.290.443.750,00 + pungutan 308.398.125,00 = **4.525.200.546,00**.

**Operasi** = 1.314.896.403,04 + 267.993.221,54 + (-500.000,00) − 1.458.333,33 − (1.499.370.068,52 − 988.108.637,51) + (4.525.200.546,00 − 4.759.451.827,30) − 5.000.000,00 = **830.418.578,94**.

**Investasi** = 200.000.000,00 − 0,00 = **200.000.000,00**. **Pendanaan sebelum revolver** = −250.000.000,00 − 11.931.626,83 − 3.000.000.000,00 = **-3.261.931.626,83**; revolver **0,00** (kas sebelum revolver 1.849.774.120,47).

**Kas akhir** = 4.081.287.168,37 + 830.418.578,94 + (200.000.000,00) + (-3.261.931.626,83) = **1.849.774.120,47**. Metode langsung: + 4.949.643.570,07 − 7.181.156.617,96 + revolver (0,00) = 1.849.774.120,47.

**Aset** = kas 1.849.774.120,47 + modal kerja 1.499.370.068,52 + aset tetap (54.100.000.000,00 − 25.721.250.000,00) + AdP 0,00 + hak guna 295.017.540,54 + pajak tangguhan 10.000.000,00 = **32.032.911.729,54**.

**Liabilitas** = 4.525.200.546,00 + 14.250.000.000,00 + 0,00 + 294.905.690,12 = **19.070.106.236,12**. **Ekuitas** = 8.000.000.000,00 + 4.967.805.493,42 + (-5.000.000,00) = **12.962.805.493,42**. Selisih 0,00.

### k. Pos memo (O.1)

Tiket neto = (tiket neto − komisi) ÷ pengunjung = 88.850,37. Biaya tetap per hari = 954.695.458,92 ÷ 31 = 30.796.627,71. Margin per pengunjung = (4.774.163.487,90 − 1.040.827.392,90) ÷ 26.500 = 140.880,61. Pengunjung impas per hari = 218,60.

## 6. Pemeriksaan

- aset - liabilitas - ekuitas: selisih terbesar 0,00
- kas awal + arus kas bersih - kas akhir: selisih terbesar 0,00
- kas tidak langsung - kas langsung: selisih terbesar 0,00
- pool dasar - alokasi - menganggur: selisih terbesar 0,00
- bagian mengikuti kegiatan - dibebankan ke tipe: selisih terbesar 0,00
- SDM LANGSUNG - upah langsung tipe: selisih terbesar 0,00
- pemakaian bahan Rp - biaya bahan tipe dan lini: selisih terbesar 0,00
- permintaan - terjual - ditolak: selisih terbesar 0,00
- beban pokok = seluruh sumber biaya: selisih terbesar 0,00
- mutasi Rp bahan makanan minuman: selisih terbesar 0,00
- stok x rata-rata bahan makanan minuman: selisih terbesar 0,00
- mutasi Rp stok merchandise: selisih terbesar 0,00
- stok x rata-rata stok merchandise: selisih terbesar 0,00
- mutasi Rp bahan kimia kolam: selisih terbesar 0,00
- stok x rata-rata bahan kimia kolam: selisih terbesar 0,00
- mutasi uang muka kanal loket: selisih terbesar 0,00
- saldo pungutan = pungutan bulan itu kanal loket: selisih terbesar 0,00
- deposit nol kanal loket: selisih terbesar 0,00
- mutasi uang muka kanal online: selisih terbesar 0,00
- saldo pungutan = pungutan bulan itu kanal online: selisih terbesar 0,00
- deposit nol kanal online: selisih terbesar 0,00
- mutasi uang muka kanal agen: selisih terbesar 0,00
- saldo pungutan = pungutan bulan itu kanal agen: selisih terbesar 0,00
- deposit nol kanal agen: selisih terbesar 0,00

## 7. Ringkasan

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Pendapatan bersih | 6.669.305.050,00 | 2.640.709.000,00 | 4.774.163.487,90 |
| Beban pokok penjualan | 2.666.062.265,33 | 2.032.414.068,58 | 2.423.607.651,82 |
| Beban penjualan | 384.190.323,72 | 188.430.041,73 | 318.110.525,22 |
| Beban umum | 259.537.166,67 | 265.568.270,67 | 265.905.619,69 |
| Lain-lain | 51.095.100,00 | 23.925.000,00 | 48.219.583,33 |
| Laba usaha | 3.410.610.394,28 | 178.221.619,03 | 1.814.759.274,51 |
| Beban keuangan | 133.416.666,67 | 127.062.500,00 | 127.943.373,17 |
| Laba bersih | 2.555.391.107,54 | 39.084.112,84 | 1.314.896.403,04 |
| Arus kas operasi | 4.414.489.467,28 | 181.797.701,08 | 830.418.578,94 |
| Kas akhir | 5.264.489.467,28 | 4.081.287.168,37 | 1.849.774.120,47 |
| Jumlah aset | 35.201.125.559,85 | 34.219.198.234,63 | 32.032.911.729,54 |
| Jumlah liabilitas | 20.587.300.582,32 | 19.566.289.144,25 | 19.070.106.236,12 |
| Ekuitas | 14.613.824.977,54 | 14.652.909.090,38 | 12.962.805.493,42 |

## 8. Akun `HPP` (O.2)

Hanya pemakaian bahan dalam rupiah (K-24, K-27), debit dan kumulatif. Pemeriksaan silang: saldo pembuka persediaan + pembelian sejak Januari − saldo akhir persediaan.

| Bulan | Pemakaian bulan itu | Pemeriksaan silang | `HPP` kumulatif |
|---|---|---|---|
| Januari | 520.800.000,00 + 204.600.000,00 + 26.040.000,00 | 139.500.000,00 + 795.190.000,00 − 183.250.000,00 | 751.440.000,00 |
| Februari | 217.000.000,00 + 85.250.000,00 + 10.850.000,00 | 139.500.000,00 + 1.271.906.071,43 − 346.866.071,43 | 1.064.540.000,00 |
| Maret | 382.075.082,24 + 145.750.000,00 + 18.550.000,00 | 139.500.000,00 + 1.787.214.294,35 − 315.799.212,12 | 1.610.915.082,24 |

Kontrol TB, tepat nol di ketiga bulan: jumlah akun neraca; dan jumlah akun laba rugi + laba bersih kumulatif − `IDLE`. `KAPITALISASI_BUNGA` (akun baru, nol di ketiga bulan) tidak ditulis di `kunci.csv`.
