# KUNCI PRD-21: pabrik garmen dan kain rekaan (hitung tangan)

Disusun dari `KEBIJAKAN.md` PRD-21, `KONTRAK.md`, daftar pos (`POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `DAFTAR-INPUT.csv`) dan masukan yang sudah ditetapkan di `masukan/` (dibaca apa adanya, tidak diubah). Tidak membaca registry, paket, folder `tertutup/`, mesin, atau keluaran mesin. Hitungan: `/home/claude/skenario_prd21/kunci/hitung.py` (pecahan eksak); angka di dokumen ini ditampilkan 2 desimal (titik ribuan, koma desimal), `kunci.csv` dibulatkan ke rupiah.

## 1. Cerita bisnis

Pabrik garmen dan kain rekaan dengan enam stasiun berurutan: potong, jahit, washing dan finishing, tenun atau rajut, celup kain, uji dan kemas. Empat produk: **garmen FOB atasan** dan **garmen FOB bawahan** (kain dan aksesori milik sendiri, dijual ke pembeli merek FOB dan ke ritel dan daring), **garmen CMT** (jasa jahit atas kain titipan pembeli CMT; yang diakui hanya ongkos jahit, dengan klaim kelebihan konsumsi kain 3,6%), dan **kain jadi** (dirajut dari benang, dicelup, dijual per meter ke distributor kain dan ke ritel dan daring). Horizon Januari–Maret 2027, semua bulan BP. Februari volume turun, Maret naik tajam sehingga lini jahit kekurangan jam dan **satu shift tambahan jahit dibuka di Maret** (biaya 180 jt × indeks upah). Upah naik 6,5% di Januari, inflasi 0,3% per bulan. Mesin stenter baru dibeli Januari dan Februari dan siap pakai Februari; gudang barang jadi disewa mulai Februari (PSAK 116); kendaraan distribusi dijual Maret; THR dibayar Maret; dividen 400 jt di Maret. Kas Maret jatuh di bawah kas minimum sehingga rekening koran ditarik.

## 2. Angka masukan dalam bahasa biasa

| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 25 | 1.003000000 | 1.065000 |
| 2027-02 | 28 | 5 | 23 | 1.006009000 | 1.065000 |
| 2027-03 | 31 | 8 | 23 | 1.009027027 | 1.065000 |

### Penjualan (K-10..K-15)
| Produk | Kanal | Volume Jan / Feb / Mar | Harga | Potongan | Klaim | Retur |
|---|---|---|---|---|---|---|
| garmen FOB atasan | pembeli merek FOB | 17.000 / 12.325 / 21.675 | 74.000 | 2% | 0% | 0.5% |
| garmen FOB atasan | ritel dan daring | 3.000 / 2.175 / 3.825 | 98.000 | 12% | 0% | 3% |
| garmen FOB bawahan | pembeli merek FOB | 10.200 / 7.480 / 13.175 | 108.000 | 2% | 0% | 0.5% |
| garmen FOB bawahan | ritel dan daring | 1.800 / 1.320 / 2.325 | 139.000 | 12% | 0% | 3.5% |
| garmen CMT | pembeli CMT | 15.000 / 11.000 / 18.500 | 25.000 | 0% | 3.6% | 0.2% |
| kain jadi | distributor kain | 48.000 / 41.600 / 52.800 | 22.500 | 3% | 0% | 1% |
| kain jadi | ritel dan daring | 12.000 / 10.400 / 13.200 | 27.500 | 12% | 0% | 2% |

Afal: porsi reject dijual garmen FOB atasan 50% @15.000, bawahan 50% @22.000, kain jadi 60% @6.000 per meter; garmen CMT tanpa afal. Ongkos kirim per unit: pembeli merek FOB 600, pembeli CMT 300, distributor kain 250, ritel dan daring 2.500. Komisi distributor kain 1%. Promosi dasar 25 jt × indeks inflasi; listing ritel dan daring 10 jt per bulan. DSO: FOB 45, CMT 30, distributor 45, ritel 30 hari; cadangan 1%, 1%, 1,5%, 2%. Semua kanal kena PPN penuh (11%), porsi PPN masukan dapat dikreditkan 90%.

### Stasiun (K-20, K-22, K-22a, K-33)
| Stasiun | Lini | Shift | Jam/shift | Henti lain | Setup jam × kali | Golongan | Basis upah |
|---|---|---|---|---|---|---|---|
| potong | 2 | 1 | 7.5 | 5% | 0.5 × 40 | LAIN | JAM |
| jahit | 6 | 1 | 7.5 | 5% | 2.0 × 30 | JAHIT | BULANAN |
| washing dan finishing | 2 | 2 | 7.0 | 6% | 1.0 × 20 | LAIN | BULANAN |
| tenun atau rajut | 14 | 3 | 7.0 | 8% | 3.0 × 10 | LAIN | BULANAN |
| celup kain | 2 | 3 | 7.0 | 6% | 1.5 × 40 | LAIN | BULANAN |
| uji dan kemas | 2 | 1 | 7.5 | 3% | 0.0 × 0 | LAIN | BORONG |

Rute (K-21): garmen FOB potong → jahit → washing → uji dan kemas; garmen CMT jahit → washing → uji dan kemas; kain jadi tenun atau rajut → celup → uji dan kemas. Utilisasi normal 85%. Tarif jam harian 23.000 (potong), borongan uji dan kemas 220 per unit keluar (keduanya × indeks upah). Jahit punya satu shift cadangan, biaya 180 jt per shift per bulan (tingkat Des 2026).

### Bahan (K-24..K-27)
| Bahan | Basis pakai | Selisih pakai | Harga PO Jan/Feb/Mar | Potongan lot | Angkut | Susut terima | Hari stok | Stok awal | Nilai awal |
|---|---|---|---|---|---|---|---|---|---|
| kain utama | MASUK | 1.5% | 26.000 / 26.500 / 26.500 | 1% | 300 | 0.5% | 20 | 27.000 | 703.350.000 |
| benang | MASUK | 1% | 48.000 / 46.500 / 47.000 | 0.5% | 400 | 0.3% | 25 | 7.700 | 371.910.000 |
| aksesori | BAGUS | 2% | 450 / 450 / 450 | 2% | 10 | 1% | 30 | 220.000 | 100.100.000 |
| zat warna dan kimia | PROSES | 3% | 38.000 / 38.000 / 38.000 | 0% | 500 | 1% | 30 | 3.100 | 120.590.000 |
| karton dan kemasan | BAGUS | 1% | 9.500 / 9.500 / 9.500 | 0% | 300 | 0% | 20 | 1.100 | 10.780.000 |

| Produk | Resep kain utama | benang | aksesori | zat warna | karton | Rework | Hari FG | Hari BDP | Luas |
|---|---|---|---|---|---|---|---|---|---|
| garmen FOB atasan | 1.250000 | 0.0 | 6.0 | 0.005000 | 0.016667 | 30% | 10 | 4 | 800 |
| garmen FOB bawahan | 1.395349 | 0.0 | 9.0 | 0.061800 | 0.025000 | 30% | 12 | 5 | 900 |
| garmen CMT | 0.000000 | 0.0 | 0.0 | 0.004000 | 0.020000 | 30% | 3 | 3 | 500 |
| kain jadi | 0.000000 | 0.16 | 0.0 | 0.037100 | 0.012500 | 10% | 15 | 3 | 2.500 |

Overhead: pool dasar listrik 60 jt (var 50%, tarif kegiatan 8.000/jam mesin), air 15 jt (40%, 1.500/jam), pemeliharaan mesin 35 jt (30%, 3.000/jam), pemeliharaan bangunan 10 jt, rumah tangga 12 jt, mutu 18 jt, asuransi 8 jt; semua × indeks inflasi. SDM: LANGSUNG 180 orang, TIDAK_LANGSUNG 25, STAF_PABRIK 12, JUAL 8, UMUM 10.

## 3.1 Januari 2027

### Rencana produksi dan alur unit (K-23, K-21a)
| Produk | Jual | Jual bulan berikut | Target stok | Stok awal | Produksi | Stok akhir | Input produksi | Reject total |
|---|---|---|---|---|---|---|---|---|
| garmen FOB atasan | 20.000,00 | 14.500,00 | 4.677,42 (= 14.500 × 10 ÷ 31) | 6.500,00 | 18.177,42 | 4.677,42 | 18.829,42 | 652,00 |
| garmen FOB bawahan | 12.000,00 | 8.800,00 | 3.406,45 (= 8.800 × 12 ÷ 31) | 4.600,00 | 10.806,45 | 3.406,45 | 11.365,70 | 559,25 |
| garmen CMT | 15.000,00 | 11.000,00 | 1.064,52 (= 11.000 × 3 ÷ 31) | 1.450,00 | 14.614,52 | 1.064,52 | 14.987,71 | 373,19 |
| kain jadi | 60.000,00 | 52.000,00 | 25.161,29 (= 52.000 × 15 ÷ 31) | 29.000,00 | 56.161,29 | 25.161,29 | 59.376,72 | 3.215,43 |

| Produk | potong masuk/keluar | jahit masuk/keluar | washing dan finishing masuk/keluar | tenun atau rajut masuk/keluar | celup kain masuk/keluar | uji dan kemas masuk/keluar |
|---|---|---|---|---|---|---|
| garmen FOB atasan | 18.829,42 / 18.735,27 | 18.735,27 / 18.360,57 | 18.360,57 / 18.268,76 | – | – | 18.268,76 / 18.177,42 |
| garmen FOB bawahan | 11.365,70 / 11.308,87 | 11.308,87 / 11.026,15 | 11.026,15 / 10.860,76 | – | – | 10.860,76 / 10.806,45 |
| garmen CMT | – | 14.987,71 / 14.687,96 | 14.687,96 / 14.687,96 | – | – | 14.687,96 / 14.614,52 |
| kain jadi | – | – | – | 59.376,72 / 58.189,18 | 58.189,18 / 56.443,51 | 56.443,51 / 56.161,29 |

### Kapasitas dan shift (K-20, K-22, K-22a, K-31)
| Stasiun | Jam kotor | Henti | Jam tersedia | Jam mesin | Utilisasi | Jam satu shift | Kurang | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|---|---|
| potong | 375,00 | 10.3333% | 336,25 | 126,46 | 37.6099% | 336,25 | 0,00 | 0 | 0,00 |
| jahit | 1.125,00 | 10.3333% | 1.008,75 | 832,39 | 82.5173% | 1.008,75 | 0,00 | 0 | 0,00 |
| washing dan finishing | 700,00 | 8.85714% | 638,00 | 404,13 | 63.3427% | 319,00 | 0,00 | 0 | 0,00 |
| tenun atau rajut | 7.350,00 | 8.40816% | 6.732,00 | 4.948,06 | 73.5006% | 2.244,00 | 0,00 | 0 | 0,00 |
| celup kain | 1.050,00 | 11.7143% | 927,00 | 581,89 | 62.7715% | 309,00 | 0,00 | 0 | 0,00 |
| uji dan kemas | 375,00 | 3% | 363,75 | 144,08 | 39.6092% | 363,75 | 0,00 | 0 | 0,00 |

Utilisasi penentu = 82.5173%; faktor serap = min(1; 0.825173 ÷ 0,85) = **0.970791**.

| Produk | Jam mesin | Jam orang |
|---|---|---|
| garmen FOB atasan | 554,42 | 8.129,07 |
| garmen FOB bawahan | 585,86 | 7.015,74 |
| garmen CMT | 310,34 | 4.782,02 |
| kain jadi | 5.586,40 | 3.821,07 |

### Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| garmen FOB atasan | pembeli merek FOB | 1.258.000.000,00 | 25.160.000,00 | 0,00 | 6.164.200,00 | 1.226.675.800,00 |
| garmen FOB atasan | ritel dan daring | 294.000.000,00 | 35.280.000,00 | 0,00 | 7.761.600,00 | 250.958.400,00 |
| garmen FOB bawahan | pembeli merek FOB | 1.101.600.000,00 | 22.032.000,00 | 0,00 | 5.397.840,00 | 1.074.170.160,00 |
| garmen FOB bawahan | ritel dan daring | 250.200.000,00 | 30.024.000,00 | 0,00 | 7.706.160,00 | 212.469.840,00 |
| garmen CMT | pembeli CMT | 375.000.000,00 | 0,00 | 13.500.000,00 | 750.000,00 | 360.750.000,00 |
| kain jadi | distributor kain | 1.080.000.000,00 | 32.400.000,00 | 0,00 | 10.476.000,00 | 1.037.124.000,00 |
| kain jadi | ritel dan daring | 330.000.000,00 | 39.600.000,00 | 0,00 | 5.808.000,00 | 284.592.000,00 |

Afal: garmen FOB atasan 652,00 × 50% × 15.000 = 4.889.993,75; garmen FOB bawahan 559,25 × 50% × 22.000 = 6.151.708,35; garmen CMT 373,19 × 0% × 0 = 0,00; kain jadi 3.215,43 × 60% × 6.000 = 11.575.538,62.
**Pendapatan bersih** = Σ neto 4.446.740.200,00 + afal 22.617.240,72 = **4.469.357.440,72**.

### Bahan (K-25..K-27)
| Bahan | Harga landed | Pemakaian | Pakai bln berikut | Target stok | Stok awal | Beli | Beli Rp | Harga rata | Pakai Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|---|
| kain utama | 26.170,85 | 27.990,78 | 29.965,36 | 19.332,49 | 27.000,00 | 20.323,27 | 531.877.225,82 | 26.101,90 | 730.612.514,59 | 504.614.711,23 |
| benang | 48.304,91 | 8.635,75 | 9.563,67 | 7.712,63 | 7.700,00 | 8.648,38 | 417.759.437,00 | 48.302,60 | 417.129.168,85 | 372.540.268,15 |
| aksesori | 455,56 | 210.449,03 | 226.344,11 | 219.042,69 | 220.000,00 | 209.491,72 | 95.435.116,86 | 455,27 | 95.811.337,46 | 99.723.779,40 |
| zat warna dan kimia | 38.888,89 | 3.002,80 | 3.305,97 | 3.199,33 | 3.100,00 | 3.102,13 | 120.638.564,40 | 38.894,44 | 116.792.418,66 | 124.436.145,74 |
| karton dan kemasan | 9.800,00 | 1.583,10 | 1.648,53 | 1.063,57 | 1.100,00 | 1.546,67 | 15.157.323,01 | 9.800,00 | 15.514.369,99 | 10.422.953,02 |

### SDM (K-51..K-58)
| Kelompok | Dasar upah | Gaji+lembur | Harian/borongan+shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.005.500,00 | 973.069.200,00 | 46.954.587,51 | 75.082.500,00 | 75.082.500,00 | 92.261.376,00 | 1.262.450.163,51 | 164.519.965,73 | 29.761.734,19 |
| TIDAK_LANGSUNG | 4.579.500,00 | 120.211.875,00 | 0,00 | 9.540.625,00 | 9.540.625,00 | 11.723.520,00 | 151.016.645,00 | 19.389.012,10 | 3.781.780,65 |
| STAF_PABRIK | 9.052.500,00 | 108.630.000,00 | 0,00 | 9.052.500,00 | 9.052.500,00 | 11.123.712,00 | 137.858.712,00 | 17.520.967,74 | 3.588.294,19 |
| JUAL | 7.135.500,00 | 57.084.000,00 | 0,00 | 4.757.000,00 | 4.757.000,00 | 5.845.401,60 | 72.443.401,60 | 9.207.096,77 | 1.885.613,42 |
| UMUM | 11.182.500,00 | 111.825.000,00 | 0,00 | 9.318.750,00 | 9.318.750,00 | 11.214.380,00 | 141.676.880,00 | 18.036.290,32 | 3.617.541,94 |

Upah variabel engine (tanpa shift) = 46.954.587,51; biaya shift = 0,00; sisa upah LANGSUNG dibagi jam orang = 1.215.495.576,00.

### Overhead (K-29..K-32)
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 151.016.645,00 | 0,00 | 151.016.645,00 | 146.605.646,95 | 0,00 |
| staf pabrik | 137.858.712,00 | 0,00 | 137.858.712,00 | 133.832.039,91 | 0,00 |
| penyusutan pabrik | 71.250.000,00 | 0,00 | 71.250.000,00 | 69.168.880,99 | 0,00 |
| listrik pabrik | 60.180.000,00 | 30.090.000,00 | 30.090.000,00 | 29.211.110,58 | 56.464.987,64 |
| air dan utilitas | 15.045.000,00 | 6.018.000,00 | 9.027.000,00 | 8.763.333,17 | 10.587.185,18 |
| pemeliharaan mesin | 35.105.000,00 | 10.531.500,00 | 24.573.500,00 | 23.855.740,31 | 21.174.370,37 |
| pemeliharaan bangunan | 10.030.000,00 | 0,00 | 10.030.000,00 | 9.737.036,86 | 0,00 |
| rumah tangga pabrik | 12.036.000,00 | 0,00 | 12.036.000,00 | 11.684.444,23 | 0,00 |
| mutu dan sanitasi | 18.054.000,00 | 0,00 | 18.054.000,00 | 17.526.666,35 | 0,00 |
| asuransi pabrik | 8.024.000,00 | 0,00 | 8.024.000,00 | 7.789.629,49 | 0,00 |

Jam mesin total = 7.037,01; beban kapasitas menganggur = Σ (tetap − terserap) = **13.785.328,15**.

### Biaya produk (K-33..K-35)
| Produk | Bahan | Upah var | Shift | Sisa upah | Energi | Alokasi pool | Kegiatan | Biaya prod | WIP awal | WIP akhir | Selesai | Biaya/unit | HPP | FG akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| garmen FOB atasan | 493.803.904,06 | 18.095.767,56 | 0,00 | 416.072.633,68 | 20.797.763,60 | 119.455.545,56 | 6.951.022,86 | 1.075.176.637,32 | 150.000.000,00 | 138.732.469,33 | 1.086.444.167,99 | 60.093,16 | 1.201.863.247,26 | 281.080.920,73 |
| garmen FOB bawahan | 368.840.937,84 | 12.276.048,50 | 0,00 | 359.088.388,81 | 30.224.379,83 | 105.501.115,75 | 7.345.230,55 | 883.276.101,29 | 150.000.000,00 | 142.463.887,31 | 890.812.213,99 | 82.303,98 | 987.647.704,36 | 280.364.509,63 |
| garmen CMT | 5.246.762,62 | 3.424.181,13 | 0,00 | 244.759.687,67 | 12.564.276,73 | 70.604.507,96 | 3.890.860,56 | 340.490.276,67 | 28.000.000,00 | 32.950.671,94 | 335.539.604,73 | 22.601,96 | 339.029.450,20 | 24.060.154,53 |
| kain jadi | 507.968.205,02 | 13.158.590,32 | 0,00 | 195.574.865,84 | 195.248.322,42 | 209.252.859,58 | 70.039.429,21 | 1.191.242.272,39 | 85.000.000,00 | 115.281.510,23 | 1.160.960.762,16 | 18.910,71 | 1.134.642.809,70 | 475.817.952,46 |

**Beban pokok penjualan** = HPP produk 3.663.183.211,53 + kapasitas menganggur 13.785.328,15 = **3.676.968.539,68**.

### Laba rugi (K-40..K-87, K-100)
- Beban penjualan = kirim 74.820.000,00 + komisi 10.371.240,00 + promosi 25.075.000,00 + listing 10.000.000,00 + SDM JUAL 72.443.401,60 + penyusutan JUAL 3.000.000,00 + beban kerugian piutang 7.435.449,80 = **203.145.091,40**.
- Beban umum = beban umum tunai 35.105.000,00 + SDM UMUM 141.676.880,00 + penyusutan UMUM 1.333.333,33 + imbalan kerja 9.000.000,00 + amortisasi dibayar di muka 4.250.000,00 = **191.365.213,33**.
- Lain-lain = laba pelepasan 0,00 + input lain-lain 0,00 = **0,00**.
- Laba usaha = 4.469.357.440,72 − 3.676.968.539,68 − 203.145.091,40 − 191.365.213,33 + 0,00 = **397.878.596,31**; penyusutan total 75.583.333,33 (aset tetap 75.583.333,33 + hak guna 0,00); EBITDA **473.461.929,64**.
- Beban keuangan = bunga bank kredit investasi 2.000.000.000,00 × 11% ÷ 12 = 18.333.333,33 + rekening koran 0,00 × 14% ÷ 12 = 0,00 + bunga sewa 0,00 − pendapatan bunga 500.000,00 = **17.833.333,33**.
- Laba sebelum pajak **380.045.262,97**; PKP kumulatif 384.045.262,97; PPh tahun berjalan 84.489.957,85; beban pajak kini **84.489.957,85**; laba bersih **295.555.305,12**.

### Pajak tidak langsung dan modal kerja (K-80..K-96)
- PPN keluaran = (Σ neto 4.446.740.200,00 + afal 22.617.240,72) × 11% = 491.629.318,48.
- Dasar pembelian non-bahan = beban umum tunai 35.105.000,00 + overhead pool 4–10 246.700.543,19 + energi 258.834.742,58 + kirim 74.820.000,00 + promosi 25.075.000,00 + listing 10.000.000,00 = 650.535.285,77.
- PPN masukan = (beli bahan 1.180.867.667,09 + non-bahan 650.535.285,77 + capex 500.000.000,00) × 11% × 90% = 230.808.892,33.
- Saldo PPN = 140.000.000,00 + 491.629.318,48 − 230.808.892,33 − setor 140.000.000,00 = **260.820.426,15**.
- Utang PPh = 0,00 + 84.489.957,85 − PPh 25 20.000.000,00 = **64.489.957,85**.
- Piutang: pembeli merek FOB 2.300.845.960,00 × 1,11 × 45 ÷ 31 = 3.707.330.829,10; pembeli CMT 360.750.000,00 × 1,11 × 30 ÷ 31 = 387.515.322,58; distributor kain 1.037.124.000,00 × 1,11 × 45 ÷ 31 = 1.671.107.864,52; ritel dan daring 748.020.240,00 × 1,11 × 30 ÷ 31 = 803.518.515,87.
- Utang bahan = 1.180.867.667,09 × 1,099 × 30 ÷ 31 = 1.255.909.902,71; utang lain = 650.535.285,77 × 1,099 × 20 ÷ 31 = 461.250.502,62; akrual = (35.105.000,00 + 246.700.543,19 + 258.834.742,58) × 5 ÷ 31 = 87.200.046,09.
- Persediaan = bahan 1.111.737.857,54 + BDP 429.428.538,80 + jadi 1.061.323.537,34; dibayar di muka 46.750.000,00.
- Aset modal kerja **9.136.627.015,95**; liabilitas modal kerja (utang bahan, lain, akrual, THR 1.018.351.375,00, gaji 228.673.332,66, BPJS 42.634.964,39, bonus 107.751.375,00, imbalan 429.000.000,00, PPh, PPN bertanda) **3.956.081.882,47**.

### Arus kas dan neraca (K-102, K-103)
- Operasi = laba bersih 295.555.305,12 + penyusutan 75.583.333,33 − laba pelepasan 0,00 − kenaikan aset MK (9.136.627.015,95 − 9.080.830.000,00) + kenaikan liabilitas MK (3.956.081.882,47 − 4.492.900.000,00) = **-221.476.495,03**.
- Investasi = hasil pelepasan 0,00 − capex 500.000.000,00 = **-500.000.000,00**.
- Pendanaan sebelum revolver = cair 400.000.000,00 − angsuran 40.000.000,00 − pokok sewa 0,00 − dividen 0,00 = **360.000.000,00**.
- Kas sebelum revolver = 1.500.000.000,00 + -221.476.495,03 + -500.000.000,00 + 360.000.000,00 = 1.138.523.504,97; kas minimum 500.000.000,00 → revolver 0,00; pendanaan **360.000.000,00**; kas akhir **1.138.523.504,97** (cek metode langsung: 1.138.523.504,97).
- Aset = kas + MK aset + nilai buku aset tetap 3.584.416.666,67 + AdP 500.000.000,00 + hak guna 0,00 = **14.359.567.187,59**; liabilitas = MK 3.956.081.882,47 + pinjaman 2.360.000.000,00 + sewa 0,00 = **6.316.081.882,47**; ekuitas = modal 5.000.000.000,00 + saldo laba 3.043.485.305,12 = **8.043.485.305,12**. Selisih neraca: 0.0.

## 3.2 Februari 2027

### Rencana produksi dan alur unit (K-23, K-21a)
| Produk | Jual | Jual bulan berikut | Target stok | Stok awal | Produksi | Stok akhir | Input produksi | Reject total |
|---|---|---|---|---|---|---|---|---|
| garmen FOB atasan | 14.500,00 | 25.500,00 | 9.107,14 (= 25.500 × 10 ÷ 28) | 4.677,42 | 18.929,72 | 9.107,14 | 19.608,71 | 678,98 |
| garmen FOB bawahan | 8.800,00 | 15.500,00 | 6.642,86 (= 15.500 × 12 ÷ 28) | 3.406,45 | 12.036,41 | 6.642,86 | 12.659,30 | 622,90 |
| garmen CMT | 11.000,00 | 18.500,00 | 1.982,14 (= 18.500 × 3 ÷ 28) | 1.064,52 | 11.917,63 | 1.982,14 | 12.221,95 | 304,33 |
| kain jadi | 52.000,00 | 66.000,00 | 35.357,14 (= 66.000 × 15 ÷ 28) | 25.161,29 | 62.195,85 | 35.357,14 | 65.756,78 | 3.560,93 |

| Produk | potong masuk/keluar | jahit masuk/keluar | washing dan finishing masuk/keluar | tenun atau rajut masuk/keluar | celup kain masuk/keluar | uji dan kemas masuk/keluar |
|---|---|---|---|---|---|---|
| garmen FOB atasan | 19.608,71 / 19.510,66 | 19.510,66 / 19.120,45 | 19.120,45 / 19.024,85 | – | – | 19.024,85 / 18.929,72 |
| garmen FOB bawahan | 12.659,30 / 12.596,01 | 12.596,01 / 12.281,11 | 12.281,11 / 12.096,89 | – | – | 12.096,89 / 12.036,41 |
| garmen CMT | – | 12.221,95 / 11.977,51 | 11.977,51 / 11.977,51 | – | – | 11.977,51 / 11.917,63 |
| kain jadi | – | – | – | 65.756,78 / 64.441,64 | 64.441,64 / 62.508,39 | 62.508,39 / 62.195,85 |

### Kapasitas dan shift (K-20, K-22, K-22a, K-31)
| Stasiun | Jam kotor | Henti | Jam tersedia | Jam mesin | Utilisasi | Jam satu shift | Kurang | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|---|---|
| potong | 345,00 | 10.7971% | 307,75 | 135,40 | 43.9973% | 307,75 | 0,00 | 0 | 0,00 |
| jahit | 1.035,00 | 10.7971% | 923,25 | 841,14 | 91.1067% | 923,25 | 0,00 | 0 | 0,00 |
| washing dan finishing | 644,00 | 9.10559% | 585,36 | 420,23 | 71.7904% | 292,68 | 0,00 | 0 | 0,00 |
| tenun atau rajut | 6.762,00 | 8.44366% | 6.191,04 | 5.479,73 | 88.5107% | 2.063,68 | 0,00 | 0 | 0,00 |
| celup kain | 966,00 | 12.2112% | 848,04 | 644,42 | 75.9889% | 282,68 | 0,00 | 0 | 0,00 |
| uji dan kemas | 345,00 | 3% | 334,65 | 148,71 | 44.4365% | 334,65 | 0,00 | 0 | 0,00 |

Utilisasi penentu = 91.1067%; faktor serap = min(1; 0.911067 ÷ 0,85) = **1.000000**.

| Produk | Jam mesin | Jam orang |
|---|---|---|
| garmen FOB atasan | 577,36 | 8.465,51 |
| garmen FOB bawahan | 652,54 | 7.814,24 |
| garmen CMT | 253,07 | 3.899,57 |
| kain jadi | 6.186,66 | 4.231,65 |

### Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| garmen FOB atasan | pembeli merek FOB | 912.050.000,00 | 18.241.000,00 | 0,00 | 4.469.045,00 | 889.339.955,00 |
| garmen FOB atasan | ritel dan daring | 213.150.000,00 | 25.578.000,00 | 0,00 | 5.627.160,00 | 181.944.840,00 |
| garmen FOB bawahan | pembeli merek FOB | 807.840.000,00 | 16.156.800,00 | 0,00 | 3.958.416,00 | 787.724.784,00 |
| garmen FOB bawahan | ritel dan daring | 183.480.000,00 | 22.017.600,00 | 0,00 | 5.651.184,00 | 155.811.216,00 |
| garmen CMT | pembeli CMT | 275.000.000,00 | 0,00 | 9.900.000,00 | 550.000,00 | 264.550.000,00 |
| kain jadi | distributor kain | 936.000.000,00 | 28.080.000,00 | 0,00 | 9.079.200,00 | 898.840.800,00 |
| kain jadi | ritel dan daring | 286.000.000,00 | 34.320.000,00 | 0,00 | 5.033.600,00 | 246.646.400,00 |

Afal: garmen FOB atasan 678,98 × 50% × 15.000 = 5.092.374,66; garmen FOB bawahan 622,90 × 50% × 22.000 = 6.851.875,07; garmen CMT 304,33 × 0% × 0 = 0,00; kain jadi 3.560,93 × 60% × 6.000 = 12.819.336,75.
**Pendapatan bersih** = Σ neto 3.424.857.995,00 + afal 24.763.586,48 = **3.449.621.581,48**.

### Bahan (K-25..K-27)
| Bahan | Harga landed | Pemakaian | Pakai bln berikut | Target stok | Stok awal | Beli | Beli Rp | Harga rata | Pakai Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|---|
| kain utama | 26.668,34 | 29.965,36 | 38.140,26 | 27.243,04 | 19.332,49 | 37.875,91 | 1.010.087.733,02 | 26.476,92 | 793.390.484,45 | 721.311.959,80 |
| benang | 46.807,92 | 9.563,67 | 9.622,48 | 8.591,50 | 7.712,63 | 10.442,53 | 488.793.251,23 | 47.442,89 | 453.727.939,48 | 407.605.579,90 |
| aksesori | 455,56 | 226.344,11 | 287.054,79 | 307.558,71 | 219.042,69 | 314.860,13 | 143.436.281,13 | 455,44 | 103.085.891,07 | 140.074.169,46 |
| zat warna dan kimia | 38.888,89 | 3.305,97 | 3.557,02 | 3.811,10 | 3.199,33 | 3.917,74 | 152.356.598,13 | 38.891,39 | 128.573.910,51 | 148.218.833,36 |
| karton dan kemasan | 9.800,00 | 1.648,53 | 1.949,43 | 1.392,45 | 1.063,57 | 1.977,41 | 19.378.660,85 | 9.800,00 | 16.155.577,18 | 13.646.036,69 |

### SDM (K-51..K-58)
| Kelompok | Dasar upah | Gaji+lembur | Harian/borongan+shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.005.500,00 | 973.069.200,00 | 49.882.747,58 | 75.082.500,00 | 75.082.500,00 | 92.261.376,00 | 1.265.378.323,58 | 182.669.990,64 | 32.950.491,43 |
| TIDAK_LANGSUNG | 4.579.500,00 | 120.211.875,00 | 0,00 | 9.540.625,00 | 9.540.625,00 | 11.723.520,00 | 151.016.645,00 | 21.466.406,25 | 4.186.971,43 |
| STAF_PABRIK | 9.052.500,00 | 108.630.000,00 | 0,00 | 9.052.500,00 | 9.052.500,00 | 11.123.712,00 | 137.858.712,00 | 19.398.214,29 | 3.972.754,29 |
| JUAL | 7.135.500,00 | 57.084.000,00 | 0,00 | 4.757.000,00 | 4.757.000,00 | 5.845.401,60 | 72.443.401,60 | 10.193.571,43 | 2.087.643,43 |
| UMUM | 11.182.500,00 | 111.825.000,00 | 0,00 | 9.318.750,00 | 9.318.750,00 | 11.214.380,00 | 141.676.880,00 | 19.968.750,00 | 4.005.135,71 |

Upah variabel engine (tanpa shift) = 49.882.747,58; biaya shift = 0,00; sisa upah LANGSUNG dibagi jam orang = 1.215.495.576,00.

### Overhead (K-29..K-32)
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 151.016.645,00 | 0,00 | 151.016.645,00 | 151.016.645,00 | 0,00 |
| staf pabrik | 137.858.712,00 | 0,00 | 137.858.712,00 | 137.858.712,00 | 0,00 |
| penyusutan pabrik | 95.154.365,85 | 0,00 | 95.154.365,85 | 95.154.365,85 | 0,00 |
| listrik pabrik | 60.360.540,00 | 30.180.270,00 | 30.180.270,00 | 30.180.270,00 | 61.725.749,10 |
| air dan utilitas | 15.090.135,00 | 6.036.054,00 | 9.054.081,00 | 9.054.081,00 | 11.573.577,96 |
| pemeliharaan mesin | 35.210.315,00 | 10.563.094,50 | 24.647.220,50 | 24.647.220,50 | 23.147.155,91 |
| pemeliharaan bangunan | 10.060.090,00 | 0,00 | 10.060.090,00 | 10.060.090,00 | 0,00 |
| rumah tangga pabrik | 12.072.108,00 | 0,00 | 12.072.108,00 | 12.072.108,00 | 0,00 |
| mutu dan sanitasi | 18.108.162,00 | 0,00 | 18.108.162,00 | 18.108.162,00 | 0,00 |
| asuransi pabrik | 8.048.072,00 | 0,00 | 8.048.072,00 | 8.048.072,00 | 0,00 |

Jam mesin total = 7.669,63; beban kapasitas menganggur = Σ (tetap − terserap) = **0,00**.

### Biaya produk (K-33..K-35)
| Produk | Bahan | Upah var | Shift | Sisa upah | Energi | Alokasi pool | Kegiatan | Biaya prod | WIP awal | WIP akhir | Selesai | Biaya/unit | HPP | FG akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| garmen FOB atasan | 520.790.990,80 | 18.844.692,40 | 0,00 | 421.523.116,42 | 21.723.490,80 | 125.439.876,15 | 7.260.419,16 | 1.115.582.585,73 | 138.732.469,33 | 159.368.940,82 | 1.094.946.114,24 | 58.288,59 | 845.184.532,83 | 530.842.502,15 |
| garmen FOB bawahan | 415.544.032,54 | 13.673.266,99 | 0,00 | 389.094.651,74 | 33.765.410,17 | 118.533.248,00 | 8.205.783,67 | 978.816.393,11 | 142.463.887,31 | 174.788.641,63 | 946.491.638,79 | 79.444,89 | 699.115.066,99 | 527.741.081,42 |
| garmen CMT | 4.278.400,54 | 2.792.299,94 | 0,00 | 194.171.474,59 | 10.276.465,39 | 58.256.051,28 | 3.182.379,28 | 272.957.071,03 | 32.950.671,94 | 29.245.400,47 | 276.662.342,50 | 23.164,32 | 254.807.507,80 | 45.914.989,23 |
| kain jadi | 554.320.378,81 | 14.572.488,25 | 0,00 | 210.706.333,24 | 216.876.548,00 | 240.749.969,42 | 77.797.900,86 | 1.315.023.618,59 | 115.281.510,23 | 140.895.387,71 | 1.289.409.741,11 | 20.207,02 | 1.050.765.135,66 | 714.462.557,90 |

**Beban pokok penjualan** = HPP produk 2.849.872.243,29 + kapasitas menganggur 0,00 = **2.849.872.243,29**.

### Laba rugi (K-40..K-87, K-100)
- Beban penjualan = kirim 60.320.500,00 + komisi 8.988.408,00 + promosi 25.150.225,00 + listing 10.000.000,00 + SDM JUAL 72.443.401,60 + penyusutan JUAL 3.000.000,00 + beban kerugian piutang -11.069.110,79 = **168.833.423,81**.
- Beban umum = beban umum tunai 35.210.315,00 + SDM UMUM 141.676.880,00 + penyusutan UMUM 1.333.333,33 + imbalan kerja 9.000.000,00 + amortisasi dibayar di muka 4.250.000,00 = **191.470.528,33**.
- Lain-lain = laba pelepasan 0,00 + input lain-lain 2.000.000,00 = **2.000.000,00**.
- Laba usaha = 3.449.621.581,48 − 2.849.872.243,29 − 168.833.423,81 − 191.470.528,33 + 2.000.000,00 = **241.445.386,05**; penyusutan total 99.487.699,18 (aset tetap 83.395.833,33 + hak guna 16.091.865,85); EBITDA **340.933.085,23**.
- Beban keuangan = bunga bank kredit investasi 2.360.000.000,00 × 11% ÷ 12 = 21.633.333,33 + rekening koran 0,00 × 14% ÷ 12 = 0,00 + bunga sewa 0,00 − pendapatan bunga 500.000,00 = **21.133.333,33**.
- Laba sebelum pajak **220.312.052,72**; PKP kumulatif 608.357.315,69; PPh tahun berjalan 133.838.609,45; beban pajak kini **49.348.651,60**; laba bersih **170.963.401,12**.

### Pajak tidak langsung dan modal kerja (K-80..K-96)
- PPN keluaran = (Σ neto 3.424.857.995,00 + afal 24.763.586,48) × 11% = 379.458.373,96.
- Dasar pembelian non-bahan = beban umum tunai 35.210.315,00 + overhead pool 4–10 255.395.904,97 + energi 282.641.914,37 + kirim 60.320.500,00 + promosi 25.150.225,00 + listing 10.000.000,00 = 668.718.859,34.
- PPN masukan = (beli bahan 1.814.052.524,36 + non-bahan 668.718.859,34 + capex 300.000.000,00) × 11% × 90% = 275.494.366,99.
- Saldo PPN = 260.820.426,15 + 379.458.373,96 − 275.494.366,99 − setor 260.820.426,15 = **103.964.006,98**.
- Utang PPh = 64.489.957,85 + 49.348.651,60 − PPh 25 20.000.000,00 = **93.838.609,45**.
- Piutang: pembeli merek FOB 1.677.064.739,00 × 1,11 × 45 ÷ 28 = 2.991.763.704,04; pembeli CMT 264.550.000,00 × 1,11 × 30 ÷ 28 = 314.625.535,71; distributor kain 898.840.800,00 × 1,11 × 45 ÷ 28 = 1.603.467.784,29; ritel dan daring 584.402.456,00 × 1,11 × 30 ÷ 28 = 695.021.492,31.
- Utang bahan = 1.814.052.524,36 × 1,099 × 30 ÷ 28 = 2.136.046.847,44; utang lain = 668.718.859,34 × 1,099 × 20 ÷ 28 = 524.944.304,58; akrual = (35.210.315,00 + 255.395.904,97 + 282.641.914,37) × 5 ÷ 28 = 102.365.738,27.
- Persediaan = bahan 1.430.856.579,21 + BDP 504.298.370,62 + jadi 1.818.961.130,70; dibayar di muka 42.500.000,00.
- Aset modal kerja **9.330.478.257,87**; liabilitas modal kerja (utang bahan, lain, akrual, THR 1.126.102.750,00, gaji 253.696.932,60, BPJS 47.202.996,29, bonus 215.502.750,00, imbalan 426.000.000,00, PPh, PPN bertanda) **5.029.664.935,61**.

### Arus kas dan neraca (K-102, K-103)
- Operasi = laba bersih 170.963.401,12 + penyusutan 99.487.699,18 − laba pelepasan 0,00 − kenaikan aset MK (9.330.478.257,87 − 9.136.627.015,95) + kenaikan liabilitas MK (5.029.664.935,61 − 3.956.081.882,47) = **1.150.182.911,52**.
- Investasi = hasil pelepasan 0,00 − capex 300.000.000,00 = **-300.000.000,00**.
- Pendanaan sebelum revolver = cair 0,00 − angsuran 40.000.000,00 − pokok sewa 18.000.000,00 − dividen 0,00 = **-58.000.000,00**.
- Kas sebelum revolver = 1.138.523.504,97 + 1.150.182.911,52 + -300.000.000,00 + -58.000.000,00 = 1.930.706.416,49; kas minimum 500.000.000,00 → revolver 0,00; pendanaan **-58.000.000,00**; kas akhir **1.930.706.416,49** (cek metode langsung: 1.930.706.416,49).
- Aset = kas + MK aset + nilai buku aset tetap 4.301.020.833,33 + AdP 0,00 + hak guna 370.112.914,50 = **15.932.318.422,19**; liabilitas = MK 5.029.664.935,61 + pinjaman 2.320.000.000,00 + sewa 368.204.780,34 = **7.717.869.715,96**; ekuitas = modal 5.000.000.000,00 + saldo laba 3.214.448.706,24 = **8.214.448.706,24**. Selisih neraca: 0.0.

## 3.3 Maret 2027

### Rencana produksi dan alur unit (K-23, K-21a)
| Produk | Jual | Jual bulan berikut | Target stok | Stok awal | Produksi | Stok akhir | Input produksi | Reject total |
|---|---|---|---|---|---|---|---|---|
| garmen FOB atasan | 25.500,00 | 25.500,00 | 8.225,81 (= 25.500 × 10 ÷ 31) | 9.107,14 | 24.618,66 | 8.225,81 | 25.501,70 | 883,04 |
| garmen FOB bawahan | 15.500,00 | 15.500,00 | 6.000,00 (= 15.500 × 12 ÷ 31) | 6.642,86 | 14.857,14 | 6.000,00 | 15.626,02 | 768,87 |
| garmen CMT | 18.500,00 | 18.500,00 | 1.790,32 (= 18.500 × 3 ÷ 31) | 1.982,14 | 18.308,18 | 1.790,32 | 18.775,69 | 467,51 |
| kain jadi | 66.000,00 | 66.000,00 | 31.935,48 (= 66.000 × 15 ÷ 31) | 35.357,14 | 62.578,34 | 31.935,48 | 66.161,17 | 3.582,83 |

| Produk | potong masuk/keluar | jahit masuk/keluar | washing dan finishing masuk/keluar | tenun atau rajut masuk/keluar | celup kain masuk/keluar | uji dan kemas masuk/keluar |
|---|---|---|---|---|---|---|
| garmen FOB atasan | 25.501,70 / 25.374,19 | 25.374,19 / 24.866,71 | 24.866,71 / 24.742,38 | – | – | 24.742,38 / 24.618,66 |
| garmen FOB bawahan | 15.626,02 / 15.547,89 | 15.547,89 / 15.159,19 | 15.159,19 / 14.931,80 | – | – | 14.931,80 / 14.857,14 |
| garmen CMT | – | 18.775,69 / 18.400,18 | 18.400,18 / 18.400,18 | – | – | 18.400,18 / 18.308,18 |
| kain jadi | – | – | – | 66.161,17 / 64.837,94 | 64.837,94 / 62.892,81 | 62.892,81 / 62.578,34 |

### Kapasitas dan shift (K-20, K-22, K-22a, K-31)
| Stasiun | Jam kotor | Henti | Jam tersedia | Jam mesin | Utilisasi | Jam satu shift | Kurang | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|---|---|
| potong | 345,00 | 10.7971% | 307,75 | 172,32 | 55.9948% | 307,75 | 0,00 | 0 | 0,00 |
| jahit | 1.035,00 | 10.7971% | 923,25 | 1.112,26 | 120.472% | 923,25 | 189,01 | 1 | 191.700.000,00 |
| washing dan finishing | 644,00 | 9.10559% | 585,36 | 544,38 | 93% | 292,68 | 0,00 | 0 | 0,00 |
| tenun atau rajut | 6.762,00 | 8.44366% | 6.191,04 | 5.513,43 | 89.055% | 2.063,68 | 0,00 | 0 | 0,00 |
| celup kain | 966,00 | 12.2112% | 848,04 | 648,38 | 76.4562% | 282,68 | 0,00 | 0 | 0,00 |
| uji dan kemas | 345,00 | 3% | 334,65 | 179,04 | 53.5011% | 334,65 | 0,00 | 0 | 0,00 |

Utilisasi penentu = 120.472%; faktor serap = min(1; 1.204721 ÷ 0,85) = **1.000000**.

| Produk | Jam mesin | Jam orang |
|---|---|---|
| garmen FOB atasan | 750,88 | 11.009,65 |
| garmen FOB bawahan | 805,46 | 9.645,52 |
| garmen CMT | 388,77 | 5.990,63 |
| kain jadi | 6.224,70 | 4.257,67 |

### Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| garmen FOB atasan | pembeli merek FOB | 1.603.950.000,00 | 32.079.000,00 | 0,00 | 7.859.355,00 | 1.564.011.645,00 |
| garmen FOB atasan | ritel dan daring | 374.850.000,00 | 44.982.000,00 | 0,00 | 9.896.040,00 | 319.971.960,00 |
| garmen FOB bawahan | pembeli merek FOB | 1.422.900.000,00 | 28.458.000,00 | 0,00 | 6.972.210,00 | 1.387.469.790,00 |
| garmen FOB bawahan | ritel dan daring | 323.175.000,00 | 38.781.000,00 | 0,00 | 9.953.790,00 | 274.440.210,00 |
| garmen CMT | pembeli CMT | 462.500.000,00 | 0,00 | 16.650.000,00 | 925.000,00 | 444.925.000,00 |
| kain jadi | distributor kain | 1.188.000.000,00 | 35.640.000,00 | 0,00 | 11.523.600,00 | 1.140.836.400,00 |
| kain jadi | ritel dan daring | 363.000.000,00 | 43.560.000,00 | 0,00 | 6.388.800,00 | 313.051.200,00 |

Afal: garmen FOB atasan 883,04 × 50% × 15.000 = 6.622.783,40; garmen FOB bawahan 768,87 × 50% × 22.000 = 8.457.615,23; garmen CMT 467,51 × 0% × 0 = 0,00; kain jadi 3.582,83 × 60% × 6.000 = 12.898.172,37.
**Pendapatan bersih** = Σ neto 5.444.706.205,00 + afal 27.978.571,00 = **5.472.684.776,00**.

### Bahan (K-25..K-27)
| Bahan | Harga landed | Pemakaian | Pakai bln berikut | Target stok | Stok awal | Beli | Beli Rp | Harga rata | Pakai Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|---|
| kain utama | 26.668,34 | 38.140,26 | 38.140,26 | 24.606,62 | 27.243,04 | 35.503,84 | 946.828.420,93 | 26.585,23 | 1.013.967.682,41 | 654.172.698,33 |
| benang | 47.306,92 | 9.622,48 | 9.622,48 | 7.760,06 | 8.591,50 | 8.791,04 | 415.877.249,84 | 47.374,12 | 455.856.566,46 | 367.626.263,27 |
| aksesori | 455,56 | 287.054,79 | 287.054,79 | 277.794,96 | 307.558,71 | 257.291,05 | 117.210.365,79 | 455,49 | 130.751.157,26 | 126.533.377,99 |
| zat warna dan kimia | 38.888,89 | 3.557,02 | 3.557,02 | 3.442,28 | 3.811,10 | 3.188,21 | 123.985.860,30 | 38.890,25 | 138.333.532,84 | 133.871.160,82 |
| karton dan kemasan | 9.800,00 | 1.949,43 | 1.949,43 | 1.257,70 | 1.392,45 | 1.814,68 | 17.783.867,17 | 9.800,00 | 19.104.451,37 | 12.325.452,50 |

### SDM (K-51..K-58)
| Kelompok | Dasar upah | Gaji+lembur | Harian/borongan+shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.005.500,00 | 973.069.200,00 | 252.037.393,52 | 75.082.500,00 | 75.082.500,00 | 92.261.376,00 | 1.467.532.969,52 | 197.597.837,66 | 29.761.734,19 |
| TIDAK_LANGSUNG | 4.579.500,00 | 120.211.875,00 | 0,00 | 9.540.625,00 | 9.540.625,00 | 11.723.520,00 | 151.016.645,00 | 19.389.012,10 | 3.781.780,65 |
| STAF_PABRIK | 9.052.500,00 | 108.630.000,00 | 0,00 | 9.052.500,00 | 9.052.500,00 | 11.123.712,00 | 137.858.712,00 | 17.520.967,74 | 3.588.294,19 |
| JUAL | 7.135.500,00 | 57.084.000,00 | 0,00 | 4.757.000,00 | 4.757.000,00 | 5.845.401,60 | 72.443.401,60 | 9.207.096,77 | 1.885.613,42 |
| UMUM | 11.182.500,00 | 111.825.000,00 | 0,00 | 9.318.750,00 | 9.318.750,00 | 11.214.380,00 | 141.676.880,00 | 18.036.290,32 | 3.617.541,94 |

Upah variabel engine (tanpa shift) = 60.337.393,52; biaya shift = 191.700.000,00; sisa upah LANGSUNG dibagi jam orang = 1.215.495.576,00.

### Overhead (K-29..K-32)
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 151.016.645,00 | 0,00 | 151.016.645,00 | 151.016.645,00 | 0,00 |
| staf pabrik | 137.858.712,00 | 0,00 | 137.858.712,00 | 137.858.712,00 | 0,00 |
| penyusutan pabrik | 95.154.365,85 | 0,00 | 95.154.365,85 | 95.154.365,85 | 0,00 |
| listrik pabrik | 60.541.621,62 | 30.270.810,81 | 30.270.810,81 | 30.270.810,81 | 65.948.547,95 |
| air dan utilitas | 15.135.405,40 | 6.054.162,16 | 9.081.243,24 | 9.081.243,24 | 12.365.352,74 |
| pemeliharaan mesin | 35.315.945,95 | 10.594.783,78 | 24.721.162,16 | 24.721.162,16 | 24.730.705,48 |
| pemeliharaan bangunan | 10.090.270,27 | 0,00 | 10.090.270,27 | 10.090.270,27 | 0,00 |
| rumah tangga pabrik | 12.108.324,32 | 0,00 | 12.108.324,32 | 12.108.324,32 | 0,00 |
| mutu dan sanitasi | 18.162.486,49 | 0,00 | 18.162.486,49 | 18.162.486,49 | 0,00 |
| asuransi pabrik | 8.072.216,22 | 0,00 | 8.072.216,22 | 8.072.216,22 | 0,00 |

Jam mesin total = 8.169,82; beban kapasitas menganggur = Σ (tetap − terserap) = **0,00**.

### Biaya produk (K-33..K-35)
| Produk | Bahan | Upah var | Shift | Sisa upah | Energi | Alokasi pool | Kegiatan | Biaya prod | WIP awal | WIP akhir | Selesai | Biaya/unit | HPP | FG akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| garmen FOB atasan | 679.764.968,77 | 24.508.078,14 | 77.590.656,79 | 433.031.591,22 | 28.336.796,47 | 132.349.326,83 | 9.470.716,37 | 1.385.052.134,59 | 159.368.940,82 | 178.716.404,46 | 1.365.704.670,95 | 56.234,30 | 1.433.974.691,85 | 462.572.481,24 |
| garmen FOB bawahan | 514.611.023,04 | 16.877.603,57 | 69.302.808,31 | 379.377.639,55 | 41.803.385,06 | 119.236.394,21 | 10.159.199,39 | 1.151.368.053,13 | 174.788.641,63 | 185.704.524,70 | 1.140.452.170,06 | 77.590,38 | 1.202.650.948,74 | 465.542.302,74 |
| garmen CMT | 6.572.508,14 | 4.289.606,51 | 44.806.534,90 | 235.623.605,96 | 15.834.344,35 | 72.375.683,72 | 4.903.523,48 | 384.405.807,05 | 29.245.400,47 | 37.200.561,97 | 376.450.645,55 | 20.816,11 | 385.098.078,77 | 37.267.556,01 |
| kain jadi | 557.064.890,39 | 14.662.105,30 | 0,00 | 167.462.739,27 | 218.864.913,78 | 219.494.588,36 | 78.511.166,93 | 1.256.060.404,04 | 140.895.387,71 | 121.554.232,65 | 1.275.401.559,09 | 20.318,11 | 1.340.995.383,19 | 648.868.733,80 |

**Beban pokok penjualan** = HPP produk 4.362.719.102,55 + kapasitas menganggur 0,00 = **4.362.719.102,55**.

### Laba rugi (K-40..K-87, K-100)
- Beban penjualan = kirim 88.035.000,00 + komisi 11.408.364,00 + promosi 25.225.675,68 + listing 10.000.000,00 + SDM JUAL 72.443.401,60 + penyusutan JUAL 0,00 + beban kerugian piutang 28.389.057,09 = **235.501.498,36**.
- Beban umum = beban umum tunai 35.315.945,95 + SDM UMUM 141.676.880,00 + penyusutan UMUM 1.333.333,33 + imbalan kerja 9.000.000,00 + amortisasi dibayar di muka 4.250.000,00 = **191.576.159,28**.
- Lain-lain = laba pelepasan 20.000.000,00 + input lain-lain 0,00 = **20.000.000,00**.
- Laba usaha = 5.472.684.776,00 − 4.362.719.102,55 − 235.501.498,36 − 191.576.159,28 + 20.000.000,00 = **702.888.015,82**; penyusutan total 96.487.699,18 (aset tetap 80.395.833,33 + hak guna 16.091.865,85); EBITDA **799.375.715,00**.
- Beban keuangan = bunga bank kredit investasi 2.320.000.000,00 × 11% ÷ 12 = 21.266.666,67 + rekening koran 0,00 × 14% ÷ 12 = 0,00 + bunga sewa 3.682.047,80 − pendapatan bunga 500.000,00 = **24.448.714,47**.
- Laba sebelum pajak **678.439.301,35**; PKP kumulatif 1.290.796.617,04; PPh tahun berjalan 283.975.255,75; beban pajak kini **150.136.646,30**; laba bersih **528.302.655,05**.

### Pajak tidak langsung dan modal kerja (K-80..K-96)
- PPN keluaran = (Σ neto 5.444.706.205,00 + afal 27.978.571,00) × 11% = 601.995.325,36.
- Dasar pembelian non-bahan = beban umum tunai 35.315.945,95 + overhead pool 4–10 262.470.876,44 + energi 304.839.439,67 + kirim 88.035.000,00 + promosi 25.225.675,68 + listing 10.000.000,00 = 725.886.937,73.
- PPN masukan = (beli bahan 1.621.685.764,03 + non-bahan 725.886.937,73 + capex 0,00) × 11% × 90% = 232.409.697,47.
- Saldo PPN = 103.964.006,98 + 601.995.325,36 − 232.409.697,47 − setor 103.964.006,98 = **369.585.627,89**.
- Utang PPh = 93.838.609,45 + 150.136.646,30 − PPh 25 20.000.000,00 = **223.975.255,75**.
- Piutang: pembeli merek FOB 2.951.481.435,00 × 1,11 × 45 ÷ 31 = 4.755.693.473,49; pembeli CMT 444.925.000,00 × 1,11 × 30 ÷ 31 = 477.935.564,52; distributor kain 1.140.836.400,00 × 1,11 × 45 ÷ 31 = 1.838.218.650,97; ritel dan daring 907.463.370,00 × 1,11 × 30 ÷ 31 = 974.791.297,45.
- Utang bahan = 1.621.685.764,03 × 1,099 × 30 ÷ 31 = 1.724.741.278,71; utang lain = 725.886.937,73 × 1,099 × 20 ÷ 31 = 514.677.254,56; akrual = (35.315.945,95 + 262.470.876,44 + 304.839.439,67) × 5 ÷ 31 = 97.197.784,20.
- Persediaan = bahan 1.294.528.952,90 + BDP 523.175.723,78 + jadi 1.614.251.073,79; dibayar di muka 38.250.000,00.
- Aset modal kerja **11.417.439.340,81**; liabilitas modal kerja (utang bahan, lain, akrual, THR 0,00, gaji 261.751.204,60, BPJS 42.634.964,39, bonus 323.254.125,00, imbalan 435.000.000,00, PPh, PPN bertanda) **3.992.817.495,09**.

### Arus kas dan neraca (K-102, K-103)
- Operasi = laba bersih 528.302.655,05 + penyusutan 96.487.699,18 − laba pelepasan 20.000.000,00 − kenaikan aset MK (11.417.439.340,81 − 9.330.478.257,87) + kenaikan liabilitas MK (3.992.817.495,09 − 5.029.664.935,61) = **-2.519.018.169,23**.
- Investasi = hasil pelepasan 230.000.000,00 − capex 0,00 = **230.000.000,00**.
- Pendanaan sebelum revolver = cair 0,00 − angsuran 40.000.000,00 − pokok sewa 14.317.952,20 − dividen 400.000.000,00 = **-454.317.952,20**.
- Kas sebelum revolver = 1.930.706.416,49 + -2.519.018.169,23 + 230.000.000,00 + -454.317.952,20 = -812.629.704,94; kas minimum 500.000.000,00 → revolver 1.312.629.704,94; pendanaan **858.311.752,74**; kas akhir **500.000.000,00** (cek metode langsung: 500.000.000,00).
- Aset = kas + MK aset + nilai buku aset tetap 4.010.625.000,00 + AdP 0,00 + hak guna 354.021.048,65 = **16.282.085.389,46**; liabilitas = MK 3.992.817.495,09 + pinjaman 3.592.629.704,94 + sewa 353.886.828,15 = **7.939.334.028,17**; ekuitas = modal 5.000.000.000,00 + saldo laba 3.342.751.361,29 = **8.342.751.361,29**. Selisih neraca: 0.0.

## 4. Aset tetap, sewa, dibayar di muka
| Aset | Tujuan | Peny 2027-01 | Peny 2027-02 | Peny 2027-03 | Catatan |
|---|---|---|---|---|---|
| mesin jahit dan potong | PABRIK | 31.250.000,00 | 31.250.000,00 | 31.250.000,00 |  |
| mesin rajut dan celup | PABRIK | 40.000.000,00 | 40.000.000,00 | 40.000.000,00 |  |
| mesin stenter baru | PABRIK | 0,00 | 7.812.500,00 | 7.812.500,00 | capex 2027-01 500.000.000; capex 2027-02 300.000.000; siap pakai 2027-02 (800.000.000) |
| kendaraan distribusi | JUAL | 3.000.000,00 | 3.000.000,00 | 0,00 | dilepas 2027-03: harga 360.000.000, akum 150.000.000, hasil 230.000.000, laba 20.000.000 |
| peralatan kantor | UMUM | 1.333.333,33 | 1.333.333,33 | 1.333.333,33 |  |

Sewa gudang barang jadi: pembayaran 18.000.000 di muka × 24 bulan, tarif 1% per bulan → PV = 386.204.780,34; penyusutan 16.091.865,85 per bulan. 2027-01: bunga 0,00, liabilitas akhir 0,00, hak guna 0,00; 2027-02: bunga 0,00, liabilitas akhir 368.204.780,34, hak guna 370.112.914,50; 2027-03: bunga 3.682.047,80, liabilitas akhir 353.886.828,15, hak guna 354.021.048,65.

Biaya dibayar di muka: 2027-01 awal 15.000.000,00 + bayar 36.000.000,00 − amortisasi 4.250.000,00 = 46.750.000,00; 2027-02 awal 46.750.000,00 + bayar 0,00 − amortisasi 4.250.000,00 = 42.500.000,00; 2027-03 awal 42.500.000,00 + bayar 0,00 − amortisasi 4.250.000,00 = 38.250.000,00.

## 5. Pemeriksaan sendiri
- Neraca pembuka: aset − liabilitas − ekuitas = 0.0; jumlah tb_awal = 0.0.
- 2027-01: neraca 0.0; kas tutup 0.0; kas langsung − tidak langsung 0.0; upah langsung habis terbagi 0.0; pool habis (alokasi + kegiatan + menganggur − nilai) 0.0.
- 2027-02: neraca 0.0; kas tutup 0.0; kas langsung − tidak langsung 0.0; upah langsung habis terbagi 0.0; pool habis (alokasi + kegiatan + menganggur − nilai) 0.0.
- 2027-03: neraca 0.0; kas tutup 0.0; kas langsung − tidak langsung 0.0; upah langsung habis terbagi 0.0; pool habis (alokasi + kegiatan + menganggur − nilai) 0.0.
- Mutasi bahan dan barang jadi menutup karena saldo akhir = saldo awal + beli/selesai − pakai/HPP, dan dengan rata-rata tertimbang saldo Rp = unit × harga rata-rata.

## 6. Akun BIAYA_DISERAP dan kontrol TB (revisi 11)

Biaya konversi yang bulan itu dibebankan ke produk (K-33, K-28, K-32; bagian O.2): pengurang beban, saldo kredit, kumulatif sejak Januari. Tidak termasuk bahan, beban kapasitas menganggur, dan perubahan barang dalam proses. Rp, dibulatkan ke rupiah untuk tampilan.

| Butir | 2027-01 | 2027-02 | 2027-03 |
|---|---:|---:|---:|
| Upah langsung per produk | 1.262.450.164 | 1.265.378.324 | 1.467.532.970 |
| Energi proses | 258.834.743 | 282.641.914 | 304.839.440 |
| Overhead per produk | 593.040.572 | 639.425.628 | 646.500.599 |
| Diserap bulan itu | 2.114.325.478 | 2.187.445.866 | 2.418.873.008 |
| **AKUN:BIAYA_DISERAP (kumulatif)** | **-2.114.325.478** | **-4.301.771.344** | **-6.720.644.352** |
| Jumlah akun neraca | 0 | 0 | 0 |
| Jumlah akun laba rugi | -281.769.977 | -452.733.378 | -981.036.033 |
| Laba bersih kumulatif | 295.555.305 | 466.518.706 | 994.821.361 |
| Saldo akun IDLE | 13.785.328 | 13.785.328 | 13.785.328 |
| Selisih: jumlah laba rugi + laba bersih kumulatif − IDLE | 0 | 0 | 0 |
| Selisih: BIAYA_DISERAP lawan SDM pabrik + penyusutan PABRIK + OVH_ + ENERGI − IDLE | 0 | 0 | 0 |
| Selisih: HPP lawan bahan dipakai + BIAYA_DISERAP − kenaikan barang dalam proses dan barang jadi | 0 | 0 | 0 |

Semua selisih diuji nol dalam pecahan tepat. Kontrol memakai SALDO_LABA dari hitungan yang sama; akun itu tidak ditulis di `kunci.csv`.
