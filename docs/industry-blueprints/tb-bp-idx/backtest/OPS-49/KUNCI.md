# KUNCI OPS-49: rumah sakit umum rekaan (kamar rawat inap E5 + layanan jam tenaga E8)

Data REKAAN. Dihitung dari `KEBIJAKAN.md` dan `masukan/` apa adanya, tanpa membaca registry atau hasil mesin. Hitungan memakai pecahan penuh (K-01); angka di sini dibulatkan untuk dibaca. Skrip: `/home/claude/skenario_ops49/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Tafsiran dan kejanggalan ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Sebuah rumah sakit umum rekaan menjual hari rawat di empat tipe kamar (E5) serta lima lini layanan berbasis jam tenaga (E8) kepada empat penjamin. Biaya SDM operasi dan penyusutan operasi dihitung sekali, lalu dibagi 45% ke E5 dan 55% ke E8. Februari sepi: 8 tempat tidur kelas menengah ditutup, okupansi dan utilisasi dokter di bawah normal, dan bulan itu rugi. Maret ramai: permintaan ruang intensif melebihi kapasitas dan dipenuhi pro rata, sebagian operasi dan kunjungan BPJS ditolak, THR dan dividen dibayar, CT scan baru mulai dipakai, kendaraan dilepas, dan rekening koran ditarik sampai kas tepat di batas minimum.

## 2. Masukan dalam bahasa biasa

| Bulan | Hari kalender | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|
| Januari | 31 | 25 | 1,004 | 1 |
| Februari | 28 | 23 | 1,007012 | 1,04 |
| Maret | 31 | 26 | 1,01204706 | 1,04 |

| Kamar | Tempat tidur | Lama rawat | Jam perawat per hari | Jam alat per hari | m² per tempat tidur | Admisi Jan / Feb / Mar (BPJS; asuransi; perusahaan; umum) |
|---|---|---|---|---|---|---|
| kamar kelas standar | 80 | 4 | 2,4 | 6 | 9 | 399 / 297 / 456; 0 / 0 / 0; 24 / 16 / 27; 57 / 40 / 64 |
| kamar kelas menengah | 40 | 3,6 | 3 | 8 | 14 | 96 / 50 / 112; 83 / 50 / 97; 52 / 32 / 63; 39 / 23 / 45 |
| kamar kelas utama | 20 | 3,2 | 3,6 | 10 | 22 | 0 / 0 / 0; 82 / 58 / 99; 47 / 34 / 58; 26 / 18 / 32 |
| ruang intensif | 10 | 5 | 10 | 24 | 18 | 25 / 18 / 36; 15 / 11 / 21; 8 / 5 / 10; 6 / 4 / 8 |

| Lini | Jam per layanan (dokter; perawat; analis) | Ulang; mutu; tunggu | Porsi jasa medis | Tarif (BPJS; asuransi; perusahaan; umum) | Luas m² |
|---|---|---|---|---|---|
| kunjungan rawat jalan | 0,12; 0,25; 0 | 0%; 0%; 8% | 35% | 190.000; 320.000; 300.000; 280.000 | 900 |
| pemeriksaan laboratorium | 0; 0; 0,12 | 2%; 5%; 0% | 5% | 95.000; 150.000; 140.000; 135.000 | 300 |
| pemeriksaan radiologi | 0,08; 0; 0,4 | 3%; 0%; 0% | 12% | 300.000; 450.000; 430.000; 420.000 | 350 |
| tindakan operasi | 2; 4,5; 0 | 0%; 10%; 0% | 30% | 7.500.000; 13.000.000; 12.500.000; 12.000.000 | 600 |
| resep farmasi | 0; 0,12; 0 | 0%; 0%; 0% | 0% | 140.000; 230.000; 220.000; 200.000 | 250 |

| Kelompok | Orang | Gaji + tunjangan | Lembur | Faktor THR | Faktor bonus |
|---|---|---|---|---|---|
| LANGSUNG | 150 | 7.100.000 | 10% | 1 | 1 |
| TIDAK_LANGSUNG | 70 | 4.900.000 | 5% | 1 | 1 |
| STAF_PABRIK | 16 | 14.000.000 | 0% | 1 | 1 |
| JUAL | 6 | 9.000.000 | 0% | 1 | 1 |
| UMUM | 24 | 12.500.000 | 0% | 1 | 2 |

Neraca pembuka: aset 107.029.566.667 = liabilitas 49.140.323.227 + ekuitas 57.889.243.440; aset modal kerja 14.339.900.000, liabilitas modal kerja 7.140.323.227. Semua angka masukan lain dibaca langsung dari `masukan/isian.csv` dan muncul di langkah bulanannya.

Sewa (K-64): nilai kini 24 pembayaran 25.000.000 di muka, tarif 1% per bulan = 25.000.000 × (1 − 1,01^−24) ÷ 0,01 × 1,01 = **536.395.528,26**; penyusutan = ÷ 24 = 22.349.813,68 per bulan.

## 3. Januari 2027 (31 hari; indeks inflasi 1,004; indeks upah 1)

### a. Kamar: kapasitas, hari rawat, pendapatan (K-10 sampai K-21)
| Kamar | Kapasitas | Diminta | Terisi | Jam orang | Jam alat | Luas |
|---|---|---|---|---|---|---|
| kamar kelas standar | 80 × 31 = 2.480 | 1.920,00 | 1.920,00 | 4.608,00 | 11.520,00 | 720 |
| kamar kelas menengah | 40 × 31 = 1.240 | 972,00 | 972,00 | 2.916,00 | 7.776,00 | 560 |
| kamar kelas utama | 20 × 31 = 620 | 496,00 | 496,00 | 1.785,60 | 4.960,00 | 440 |
| ruang intensif | 10 × 31 = 310 | 270,00 | 270,00 | 2.700,00 | 6.480,00 | 180 |

Okupansi total = 3.658,00 ÷ 4.650 = **0,786666667**.

| Kamar | Penjamin | Hari terisi | Kotor = hari × tarif | Potongan | Selisih tarif | Selisih klaim = (kotor − potongan) × % | Neto |
|---|---|---|---|---|---|---|---|
| kamar kelas standar | pasien BPJS | 1.596 | × 300.000 = 478.800.000,00 | 0,00 | 12,5% | × 14,5% = 69.426.000,00 | 409.374.000,00 |
| kamar kelas standar | perusahaan | 96 | × 360.000 = 34.560.000,00 | 1.728.000,00 | 0% | × 0% = 0,00 | 32.832.000,00 |
| kamar kelas standar | pasien umum | 228 | × 380.000 = 86.640.000,00 | 0,00 | 0% | × 0% = 0,00 | 86.640.000,00 |
| kamar kelas menengah | pasien BPJS | 345,6 | × 520.000 = 179.712.000,00 | 0,00 | 11,85897% | × 13,85897% = 24.906.240,00 | 154.805.760,00 |
| kamar kelas menengah | asuransi swasta | 298,8 | × 650.000 = 194.220.000,00 | 9.711.000,00 | 0% | × 1% = 1.845.090,00 | 182.663.910,00 |
| kamar kelas menengah | perusahaan | 187,2 | × 620.000 = 116.064.000,00 | 8.124.480,00 | 0% | × 0% = 0,00 | 107.939.520,00 |
| kamar kelas menengah | pasien umum | 140,4 | × 600.000 = 84.240.000,00 | 0,00 | 0% | × 0% = 0,00 | 84.240.000,00 |
| kamar kelas utama | asuransi swasta | 262,4 | × 1.250.000 = 328.000.000,00 | 16.400.000,00 | 0% | × 1% = 3.116.000,00 | 308.484.000,00 |
| kamar kelas utama | perusahaan | 150,4 | × 1.200.000 = 180.480.000,00 | 12.633.600,00 | 0% | × 0% = 0,00 | 167.846.400,00 |
| kamar kelas utama | pasien umum | 83,2 | × 1.150.000 = 95.680.000,00 | 0,00 | 0% | × 0% = 0,00 | 95.680.000,00 |
| ruang intensif | pasien BPJS | 125 | × 1.800.000 = 225.000.000,00 | 0,00 | 15% | × 18% = 40.500.000,00 | 184.500.000,00 |
| ruang intensif | asuransi swasta | 75 | × 2.600.000 = 195.000.000,00 | 5.850.000,00 | 0% | × 1,5% = 2.837.250,00 | 186.312.750,00 |
| ruang intensif | perusahaan | 40 | × 2.500.000 = 100.000.000,00 | 5.000.000,00 | 0% | × 0% = 0,00 | 95.000.000,00 |
| ruang intensif | pasien umum | 30 | × 2.400.000 = 72.000.000,00 | 0,00 | 0% | × 0% = 0,00 | 72.000.000,00 |

| Layanan harian | pasien BPJS | asuransi swasta | perusahaan | pasien umum | Volume | Jasa dokter per layanan (K-15a) |
|---|---|---|---|---|---|---|
| visite dokter rawat inap | 2.191,60 → 241.076.000,00 | 711,20 → 128.016.000,00 | 513,60 → 87.312.000,00 | 511,60 → 81.856.000,00 | 3.928,00 | 137.031,57 × 60% = 82.218,94 |
| tindakan keperawatan harian | 6.824,80 → 238.868.000,00 | 2.283,60 → 137.016.000,00 | 1.620,80 → 89.144.000,00 | 1.594,80 → 79.740.000,00 | 12.324,00 | 44.203,83 × 0% = 0,00 |

### b. Layanan: volume, jam, pendapatan (K-110 sampai K-122)
| Lini | Ditagih | Dikerjakan | Jam orang | Jam alat | Jasa medis per layanan | Beban jasa medis = dikerjakan × jasa × indeks |
|---|---|---|---|---|---|---|
| kunjungan rawat jalan | 7.100 | 7.160 | 2.861,136 | 0 | 84.591,55 | 608.098.194,93 |
| pemeriksaan laboratorium | 10.300 | 10.300 | 1.322,52 | 630,36 | 5.939,32 | 61.419.700,00 |
| pemeriksaan radiologi | 1.800 | 1.800 | 889,92 | 407,88 | 44.213,33 | 79.902.336,00 |
| tindakan operasi | 263 | 263 | 1.880,45 | 526 | 3.034.220,53 | 801.192.000,00 |
| resep farmasi | 9.300 | 9.300 | 1.116 | 0 | 0,00 | 0,00 |

| Lini | Penjamin | Ditagih × tarif = kotor | Potongan | Selisih klaim | Neto |
|---|---|---|---|---|---|
| kunjungan rawat jalan | pasien BPJS | 3.800 × 190.000 = 722.000.000 | 0 | × 12,52632% = 90.440.000,00 | 631.560.000,00 |
| kunjungan rawat jalan | asuransi swasta | 1.300 × 320.000 = 416.000.000 | 20.800.000 | × 0% = 0,00 | 395.200.000,00 |
| kunjungan rawat jalan | perusahaan | 900 × 300.000 = 270.000.000 | 21.600.000 | × 0% = 0,00 | 248.400.000,00 |
| kunjungan rawat jalan | pasien umum | 1.100 × 280.000 = 308.000.000 | 0 | × 0% = 0,00 | 308.000.000,00 |
| pemeriksaan laboratorium | pasien BPJS | 5.200 × 95.000 = 494.000.000 | 0 | × 5,26316% = 26.000.000,00 | 468.000.000,00 |
| pemeriksaan laboratorium | asuransi swasta | 2.200 × 150.000 = 330.000.000 | 16.500.000 | × 0% = 0,00 | 313.500.000,00 |
| pemeriksaan laboratorium | perusahaan | 1.600 × 140.000 = 224.000.000 | 17.920.000 | × 0% = 0,00 | 206.080.000,00 |
| pemeriksaan laboratorium | pasien umum | 1.300 × 135.000 = 175.500.000 | 0 | × 0% = 0,00 | 175.500.000,00 |
| pemeriksaan radiologi | pasien BPJS | 900 × 300.000 = 270.000.000 | 0 | × 6,66667% = 18.000.000,00 | 252.000.000,00 |
| pemeriksaan radiologi | asuransi swasta | 420 × 450.000 = 189.000.000 | 9.450.000 | × 1% = 1.795.500,00 | 177.754.500,00 |
| pemeriksaan radiologi | perusahaan | 260 × 430.000 = 111.800.000 | 8.944.000 | × 0% = 0,00 | 102.856.000,00 |
| pemeriksaan radiologi | pasien umum | 220 × 420.000 = 92.400.000 | 0 | × 0% = 0,00 | 92.400.000,00 |
| tindakan operasi | pasien BPJS | 130 × 7.500.000 = 975.000.000 | 0 | × 15% = 146.250.000,00 | 828.750.000,00 |
| tindakan operasi | asuransi swasta | 70 × 13.000.000 = 910.000.000 | 45.500.000 | × 1,5% = 12.967.500,00 | 851.532.500,00 |
| tindakan operasi | perusahaan | 38 × 12.500.000 = 475.000.000 | 38.000.000 | × 0% = 0,00 | 437.000.000,00 |
| tindakan operasi | pasien umum | 25 × 12.000.000 = 300.000.000 | 0 | × 0% = 0,00 | 300.000.000,00 |
| resep farmasi | pasien BPJS | 4.600 × 140.000 = 644.000.000 | 0 | × 5,57143% = 35.880.000,00 | 608.120.000,00 |
| resep farmasi | asuransi swasta | 1.900 × 230.000 = 437.000.000 | 21.850.000 | × 0% = 0,00 | 415.150.000,00 |
| resep farmasi | perusahaan | 1.300 × 220.000 = 286.000.000 | 22.880.000 | × 0% = 0,00 | 263.120.000,00 |
| resep farmasi | pasien umum | 1.500 × 200.000 = 300.000.000 | 0 | × 0% = 0,00 | 300.000.000,00 |

| Peran | Jam reguler | Jam kapasitas (+ lembur) | Jam dibutuhkan | Utilisasi |
|---|---|---|---|---|
| dokter spesialis | (15 + 0) × jam × 24 = 2.160,00 | 2.200,00 | 1.654,856 | 0,766137 |
| perawat poli dan penunjang | (37,5 + 4) × jam × 23,5 = 6.826,75 | 7.126,75 | 4.351,05 | 0,6373531 |
| analis dan radiografer | (16,5 + 2) × jam × 24 = 3.108,00 | 3.228,00 | 2.064,12 | 0,6641313 |

Utilisasi peran penentu = **0,766137037**. Porsi terserap = 8.070,026 ÷ 12.554,75 = **0,642786674**.

### c. Pendapatan bersih, uang muka, deposit, aset kontrak, piutang
| Penjamin | E5 = kamar + layanan harian | E8 | Jumlah |
|---|---|---|---|
| pasien BPJS | 748.679.760,00 + 479.944.000,00 = 1.228.623.760,00 | 2.788.430.000,00 | 4.017.053.760,00 |
| asuransi swasta | 677.460.660,00 + 265.032.000,00 = 942.492.660,00 | 2.153.137.000,00 | 3.095.629.660,00 |
| perusahaan | 403.617.920,00 + 176.456.000,00 = 580.073.920,00 | 1.257.456.000,00 | 1.837.529.920,00 |
| pasien umum | 338.560.000,00 + 161.596.000,00 = 500.156.000,00 | 1.175.900.000,00 | 1.676.056.000,00 |

**Pendapatan bersih = 10.626.269.340,00**.

| Penjamin | Uang muka E5 | Deposit | Aset kontrak E5 (kamar × hari ÷ hari kalender) | Aset kontrak E8 | Diakui dari uang muka E8 | Dasar tagihan E8 |
|---|---|---|---|---|---|---|
| pasien BPJS | 0 + 0 − 0 = 0 | 0 + 0 − 0 = 0 | × 6 ÷ 31 = 144.905.760,00 | × 20 ÷ 31 = 1.798.987.096,77 | min(0; neto) = 0 | 2.788.430.000,00 − (1.798.987.096,77 − 1.600.000.000,00) − 0 = 2.589.442.903,23 |
| asuransi swasta | 0 + 0 − 0 = 0 | 0 + 0 − 0 = 0 | × 3 ÷ 31 = 65.560.709,03 | × 8 ÷ 31 = 555.648.258,06 | min(0; neto) = 0 | 2.153.137.000,00 − (555.648.258,06 − 450.000.000,00) − 0 = 2.047.488.741,94 |
| perusahaan | 40.000.000 + 120.000.000 − 20.000.000 = 140.000.000 | 0 + 0 − 0 = 0 | × 3 ÷ 31 = 39.059.798,71 | × 5 ÷ 31 = 202.815.483,87 | min(400.000.000; neto) = 400.000.000 | 1.257.456.000,00 − (202.815.483,87 − 250.000.000,00) − 400.000.000 = 904.640.516,13 |
| pasien umum | 0 + 0 − 0 = 0 | 160.000.000 + 180.000.000 − 170.000.000 = 170.000.000 | × 0 ÷ 31 = 0,00 | × 0 ÷ 31 = 0,00 | min(0; neto) = 0 | 1.175.900.000,00 − (0,00 − 0,00) − 0 = 1.175.900.000,00 |

| Penjamin | Dasar piutang | Piutang | Cadangan |
|---|---|---|---|
| pasien BPJS | 1.228.623.760,00 − 0 + 2.589.442.903,23 = 3.818.066.663,23 | × 35 ÷ 31 = 4.310.720.426,22 | × 1% = 43.107.204,26 |
| asuransi swasta | 942.492.660,00 − 0 + 2.047.488.741,94 = 2.989.981.401,94 | × 40 ÷ 31 = 3.858.040.518,63 | × 1% = 38.580.405,19 |
| perusahaan | 580.073.920,00 − 20.000.000 + 904.640.516,13 = 1.464.714.436,13 | × 45 ÷ 31 = 2.126.198.375,03 | × 2% = 42.523.967,50 |
| pasien umum | 500.156.000,00 − 0 + 1.175.900.000,00 = 1.676.056.000,00 | × 2 ÷ 31 = 108.132.645,16 | × 0,5% = 540.663,23 |

### d. Bahan dan energi (K-24 sampai K-28, K-123 sampai K-125)
| Bahan | Pemakaian | Target stok | Dibeli | Pembelian Rp | Harga rata-rata | Beban Rp | Saldo Rp |
|---|---|---|---|---|---|---|---|
| BMHP bangsal | 18.314 | 12.579 × 20 ÷ 31 = 8.115,4839 | 18.314 + 8.115,4839 − 6.000 = 20.429,4839 | × 14.000 = 286.012.774,19 | (84.000.000,00 + 286.012.774,19) ÷ (6.000 + 20.429,4839) = 14.000,0000 | 256.396.000,00 | 113.616.774,19 |
| makanan pasien | 10.434 | 7.156 × 3 ÷ 31 = 692,5161 | 10.434 + 692,5161 − 1.100 = 10.026,5161 | × 32.000 = 320.848.516,13 | (35.200.000,00 + 320.848.516,13) ÷ (1.100 + 10.026,5161) = 32.000,0000 | 333.888.000,00 | 22.160.516,13 |
| reagen laboratorium | 10.821,18 | 8.667,45 × 30 ÷ 31 = 8.387,8548 | 10.821,18 + 8.387,8548 − 10.000 = 9.209,0348 | × 32.000 = 294.689.114,84 | (320.000.000,00 + 294.689.114,84) ÷ (10.000 + 9.209,0348) = 32.000,0000 | 346.277.760,00 | 268.411.354,84 |
| obat farmasi | 9.439,5 | 7.561,75 × 25 ÷ 31 = 6.098,1855 | 9.439,5 + 6.098,1855 − 7.500 = 8.037,6855 | × 78.000 = 626.939.467,74 | (585.000.000,00 + 626.939.467,74) ÷ (7.500 + 8.037,6855) = 78.000,0000 | 736.281.000,00 | 475.658.467,74 |
| BMHP kamar operasi | 303,0808 | 237,0106 × 20 ÷ 31 = 152,9101 | 303,0808 + 152,9101 − 170 = 285,9909 | × 1.100.000 = 314.589.979,35 | (187.000.000,00 + 314.589.979,35) ÷ (170 + 285,9909) = 1.100.000,0000 | 333.388.880,00 | 168.201.099,35 |
| implan | 39,45 | 30,75 × 45 ÷ 31 = 44,6371 | 39,45 + 44,6371 − 50 = 34,0871 | × 14.000.000 = 477.219.354,84 | (700.000.000,00 + 477.219.354,84) ÷ (50 + 34,0871) = 14.000.000,0000 | 552.300.000,00 | 624.919.354,84 |

Energi langsung per kamar: kamar kelas standar 40.674.048,00; kamar kelas menengah 29.081.462,40; kamar kelas utama 21.712.102,40; ruang intensif 51.437.430,00; tindakan keperawatan 5.382.383,76. Jumlah 148.287.426,56.

### e. SDM (K-50 sampai K-58)
Upah variabel E5 = (2.700,00 jam × 32.000 + 3.928,00 × 82.218,94) × 1 = **409.356.000,00**. Upah harian E8 = 994,00 jam × 32.000 × 1 = **31.808.000,00**.

| Kelompok | Gaji bulanan | Harian dan jasa visite | THR | Bonus | Iuran BPJS | Biaya SDM | Utang gaji (× 4 ÷ hari) | Utang BPJS (× 12 ÷ hari) | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 1.171.500.000,00 | 441.164.000,00 | 88.750.000,00 | 88.750.000,00 | 112.251.000,00 | 1.902.415.000,00 | 208.085.677,42 | 43.452.000,00 | 887.500.000,00 | 88.750.000,00 |
| TIDAK_LANGSUNG | 360.150.000,00 | 0,00 | 28.583.333,33 | 28.583.333,33 | 36.152.200,00 | 453.468.866,67 | 46.470.967,74 | 13.994.400,00 | 285.833.333,33 | 28.583.333,33 |
| STAF_PABRIK | 224.000.000,00 | 0,00 | 18.666.666,67 | 18.666.666,67 | 21.049.600,00 | 282.382.933,33 | 28.903.225,81 | 8.148.232,26 | 186.666.666,67 | 18.666.666,67 |
| JUAL | 54.000.000,00 | 0,00 | 4.500.000,00 | 4.500.000,00 | 5.691.600,00 | 68.691.600,00 | 6.967.741,94 | 2.203.200,00 | 45.000.000,00 | 4.500.000,00 |
| UMUM | 300.000.000,00 | 0,00 | 25.000.000,00 | 50.000.000,00 | 29.940.000,00 | 404.940.000,00 | 38.709.677,42 | 11.589.677,42 | 250.000.000,00 | 50.000.000,00 |

### f. Aset tetap, sewa, biaya dibayar di muka
| Aset | Belanja modal | Pindah dari AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba (rugi) pelepasan |
|---|---|---|---|---|---|---|---|
| gedung rumah sakit | 0,00 | 0,00 | 305.555.555,56 | 110.000.000.000,00 | 40.638.888.888,56 | 0,00 | 0,00 |
| alat medis dan instalasi gedung | 0,00 | 0,00 | 354.166.666,67 | 36.000.000.000,00 | 21.354.166.666,67 | 0,00 | 0,00 |
| CT scan baru | 3.000.000.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 3.000.000.000,00 | 0,00 |
| kendaraan operasional | 0,00 | 0,00 | 4.375.000,00 | 480.000.000,00 | 214.375.000,00 | 0,00 | 0,00 |
| peralatan kantor | 0,00 | 0,00 | 12.500.000,00 | 600.000.000,00 | 387.500.000,00 | 0,00 | 0,00 |

Sewa: liabilitas 0,00 + 0,00 + bunga 0,00 − bayar 0,00 = 0,00; hak guna 0,00, penyusutan 0,00. Biaya dibayar di muka: 40.000.000,00 + 240.000.000,00 − 23.333.333,33 = 256.666.666,67.

### g. Beban pokok E5 dan E8 (K-29 sampai K-38, K-129 sampai K-138)
Biaya bersama: LANGSUNG 1.902.415.000,00; TIDAK_LANGSUNG 453.468.866,67; STAF_PABRIK 282.382.933,33; penyusutan operasi 659.722.222,22; masing-masing × 45% dan × 55%.

E5: faktor serap = min(1; 0,786666667 ÷ 0,72) = **1**.

| Pool E5 | Bagian dasar | Variabel | Tetap | Tetap terserap | Mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 204.060.990,00 | 51.015.247,50 | 153.045.742,50 | 153.045.742,50 | 0,00 |
| staf operasi | 127.072.320,00 | 0,00 | 127.072.320,00 | 127.072.320,00 | 0,00 |
| penyusutan aset operasi | 296.875.000,00 | 0,00 | 296.875.000,00 | 296.875.000,00 | 0,00 |
| listrik fasilitas | 55.220.000,00 | 27.610.000,00 | 27.610.000,00 | 27.610.000,00 | 27.773.049,60 |
| air dan utilitas | 35.140.000,00 | 14.056.000,00 | 21.084.000,00 | 21.084.000,00 | 22.035.792,00 |
| pemeliharaan peralatan | 30.120.000,00 | 9.036.000,00 | 21.084.000,00 | 21.084.000,00 | 9.257.683,20 |
| pemeliharaan bangunan | 40.160.000,00 | 0,00 | 40.160.000,00 | 40.160.000,00 | 0,00 |
| kebersihan dan keamanan | 65.260.000,00 | 13.052.000,00 | 52.208.000,00 | 52.208.000,00 | 0,00 |
| keselamatan dan mutu | 15.060.000,00 | 0,00 | 15.060.000,00 | 15.060.000,00 | 0,00 |
| asuransi operasi | 18.072.000,00 | 0,00 | 18.072.000,00 | 18.072.000,00 | 0,00 |

E8: faktor serap = min(1; 0,766137037 ÷ 0,80) = **0,957671296**.

| Pool E8 | Bagian dasar | Variabel | Tetap | Tetap terserap | Mengikuti kegiatan |
|---|---|---|---|---|---|
| upah tidak langsung | 249.407.876,67 | 49.881.575,33 | 199.526.301,33 | 191.080.611,64 | 0,00 |
| gaji staf penyelia | 155.310.613,33 | 0,00 | 155.310.613,33 | 148.736.516,40 | 0,00 |
| penyusutan peralatan layanan | 362.847.222,22 | 0,00 | 362.847.222,22 | 347.488.369,66 | 0,00 |
| pemeliharaan dan kalibrasi peralatan | 60.240.000,00 | 24.096.000,00 | 36.144.000,00 | 34.614.071,33 | 39.262.424,00 |
| kendaraan operasional | 18.072.000,00 | 9.036.000,00 | 9.036.000,00 | 8.653.517,83 | 12.153.459,16 |
| akreditasi dan lisensi layanan | 22.088.000,00 | 0,00 | 22.088.000,00 | 21.153.043,59 | 0,00 |
| utilitas operasi | 35.140.000,00 | 17.570.000,00 | 17.570.000,00 | 16.826.284,68 | 28.268.945,28 |
| asuransi operasi dan tanggung gugat | 25.100.000,00 | 0,00 | 25.100.000,00 | 24.037.549,54 | 0,00 |
| pelatihan dan sertifikasi personel | 12.048.000,00 | 0,00 | 12.048.000,00 | 11.538.023,78 | 0,00 |
| pemeliharaan fasilitas operasi | 15.060.000,00 | 0,00 | 15.060.000,00 | 14.422.529,72 | 0,00 |

| Kamar | Bahan | Upah langsung | Energi | Overhead | Beban pokok |
|---|---|---|---|---|---|
| kamar kelas standar | 251.520.000,00 | 328.474.532,37 | 40.674.048,00 | 368.825.864,92 | 989.494.445,29 |
| kamar kelas menengah | 134.136.000,00 | 207.862.790,02 | 29.081.462,40 | 241.305.078,70 | 612.385.331,12 |
| kamar kelas utama | 71.920.000,00 | 127.283.881,29 | 21.712.102,40 | 154.012.822,33 | 374.928.806,03 |
| ruang intensif | 46.440.000,00 | 192.465.546,31 | 51.437.430,00 | 181.963.068,85 | 472.306.045,16 |

Beban pokok E5 = kamar 2.449.114.627,60 + tindakan (86.268.000,00 + 5.382.383,76) + visite 0 + menganggur 0,00 = **2.540.765.011,36**.

| Lini | Bahan | Upah terserap | Jasa medis | Biaya lain | Overhead | Beban pokok |
|---|---|---|---|---|---|---|
| kunjungan rawat jalan | 0,00 | 238.450.580,37 | 608.098.194,93 | 0,00 | 172.019.783,61 | 1.018.568.558,91 |
| pemeriksaan laboratorium | 346.277.760,00 | 110.220.437,46 | 61.419.700,00 | 0,00 | 288.712.266,28 | 806.630.163,74 |
| pemeriksaan radiologi | 41.195.880,00 | 74.167.023,34 | 79.902.336,00 | 0,00 | 186.107.546,63 | 381.372.785,97 |
| tindakan operasi | 844.493.000,00 | 156.719.007,36 | 801.192.000,00 | 0,00 | 280.713.813,62 | 2.083.117.820,99 |
| resep farmasi | 736.281.000,00 | 93.008.807,58 | 0,00 | 0,00 | 71.265.511,80 | 900.555.319,38 |

Beban tenaga menganggur = 1.046.328.250,00 × (1 − 0,642786674) = 373.762.393,89. Beban pokok E8 = lini 5.190.244.648,99 + menganggur 36.179.618,71 + tenaga menganggur 373.762.393,89 = **5.600.186.661,59**.

Overhead tunai: E5 466.385.951,36; E8 1.818.045.059,37.

### h. Laba rugi
| Pos | Hitungan | Nilai |
|---|---|---|
| Pendapatan bersih | tabel c | 10.626.269.340,00 |
| Beban pokok penjualan | 2.540.765.011,36 + 5.600.186.661,59 | 8.140.951.672,95 |
| Laba kotor | pendapatan − beban pokok | 2.485.317.667,05 |
| Beban penjualan | komisi 61.912.593,20 + promosi 45.180.000,00 + listing 0,00 + SDM 68.691.600,00 + penyusutan 4.375.000,00 + kerugian piutang (8.452.240,17) + khusus 6.000.000,00 | 194.611.433,37 |
| Beban umum | tunai 92.368.000,00 + SDM 404.940.000,00 + penyusutan 12.500.000,00 + imbalan kerja 20.000.000,00 + amortisasi 23.333.333,33 + alokasi entitas 15.000.000,00 | 568.141.333,33 |
| Lain-lain | pelepasan (0,00) + input 0,00 − provisi 25.000.000,00 | −25.000.000,00 |
| Laba usaha |  | 1.697.564.900,34 |
| Penyusutan total; EBITDA | aset tetap 676.597.222,22 + hak guna 0,00 | 676.597.222,22; 2.374.162.122,57 |
| Beban keuangan bersih | 42.000.000.000,00 × 10% ÷ 12 + 0,00 × 12% ÷ 12 + sewa 0,00 − bunga 2.500.000,00 | 347.500.000,00 |
| Laba sebelum pajak |  | 1.350.064.900,34 |
| Beban pajak kini | (1.350.064.900,34 + 15.000.000,00) × 22% = 300.314.278,08; dikurangi bulan lalu 0,00 | 300.314.278,08 |
| Beban pajak tangguhan | 28.000.000,00 − 30.000.000,00 | −2.000.000,00 |
| **Laba bersih** |  | **1.051.750.622,27** |
| Penghasilan komprehensif lain; laba komprehensif |  | 0,00; 1.051.750.622,27 |

### i. Modal kerja, pajak, neraca
Dasar PPN keluaran E8 (tagihan + uang muka diterima): pasien BPJS 2.589.442.903,23 + 0 = 2.589.442.903,23; asuransi swasta 2.047.488.741,94 + 0 = 2.047.488.741,94; perusahaan 904.640.516,13 + 300.000.000 = 1.204.640.516,13; pasien umum 1.175.900.000,00 + 0 = 1.175.900.000,00. Dikalikan porsi kena PPN nol.

PPN keluaran, masukan, setoran, dan saldonya nol. Dasar pembelian non-bahan = 92.368.000,00 + 466.385.951,36 + 1.818.045.059,37 + 45.180.000,00 + 0,00 + 6.000.000,00 = **2.427.979.010,73**.

| Aset modal kerja | Nilai |
|---|---|
| Piutang bruto | 10.403.091.965,04 |
| Cadangan | −124.752.240,17 |
| Persediaan E5; E8 | 135.777.290,32; 1.537.190.276,77 |
| Aset kontrak E5; E8 | 249.526.267,74; 2.557.450.838,71 |
| Biaya dibayar di muka | 256.666.666,67 |
| **Jumlah** | **15.014.951.065,08** |

| Liabilitas modal kerja | Hitungan | Nilai |
|---|---|---|
| Utang usaha | 2.320.299.207,10 × 35 ÷ 31 | 2.619.692.653,17 |
| Utang lain-lain | 2.427.979.010,73 × 25 ÷ 31 | 1.958.047.589,29 |
| Akrual | (92.368.000,00 + 466.385.951,36 + 1.818.045.059,37) × 6 ÷ 31 | 460.025.614,98 |
| Utang THR; bonus |  | 1.655.000.000,00; 190.500.000,00 |
| Utang gaji (kelima kelompok) |  | 329.137.290,32 |
| Utang BPJS |  | 79.387.509,68 |
| Imbalan kerja | 2.400.000.000,00 + 20.000.000,00 − 0,00 + 0,00 | 2.420.000.000,00 |
| Utang PPh (bertanda) | 420.000.000,00 + (300.314.278,08) − 450.000.000,00 − 0,00 | 270.314.278,08 |
| Provisi | 60.000.000,00 + 25.000.000,00 − 0,00 | 85.000.000,00 |
| Uang muka E5; deposit; liabilitas kontrak E8 |  | 140.000.000,00; 170.000.000,00; 0,00 |
| **Jumlah** |  | **10.377.104.935,52** |

| Neraca | Hitungan | Nilai |
|---|---|---|
| Jumlah aset | kas 8.188.078.487,94 + modal kerja 15.014.951.065,08 + aset tetap (147.080.000.000,00 − 62.594.930.555,22) + AdP 3.000.000.000,00 + hak guna 0,00 + pajak tangguhan 30.000.000,00 | **110.718.098.997,79** |
| Jumlah liabilitas | modal kerja 10.377.104.935,52 + pinjaman 41.400.000.000,00 + rekening koran 0,00 + sewa 0,00 | 51.777.104.935,52 |
| Ekuitas | modal 50.000.000.000,00 + saldo laba (7.889.243.440,00 + 1.051.750.622,27 − 0,00) + akumulasi OCI 0,00 | 58.940.994.062,27 |
| Liabilitas + ekuitas |  | **110.718.098.997,79** |

### j. Arus kas
| Pos | Hitungan | Nilai |
|---|---|---|
| Operasi | laba 1.051.750.622,27 + penyusutan 676.597.222,22 + pajak tangguhan (−2.000.000,00) − laba pelepasan (0,00) − kenaikan aset MK (675.051.065,08) + kenaikan liabilitas MK (3.236.781.708,52) − pengukuran kembali 0,00 | 4.288.078.487,94 |
| Investasi | 0,00 − 3.000.000.000,00 | −3.000.000.000,00 |
| Pendanaan sebelum rekening koran | −600.000.000,00 − pokok sewa 0,00 − dividen 0,00 | −600.000.000,00 |
| Rekening koran | kas sebelumnya 8.188.078.487,94; minimum 2.000.000.000 | 0,00 |
| Pendanaan |  | −600.000.000,00 |
| Arus kas bersih |  | 688.078.487,94 |
| **Kas akhir** | 7.500.000.000,00 + arus kas bersih | **8.188.078.487,94** |

## 4. Februari 2027 (28 hari; indeks inflasi 1,007012; indeks upah 1,04)

### a. Kamar: kapasitas, hari rawat, pendapatan (K-10 sampai K-21)
| Kamar | Kapasitas | Diminta | Terisi | Jam orang | Jam alat | Luas |
|---|---|---|---|---|---|---|
| kamar kelas standar | 80 × 28 = 2.240 | 1.412,00 | 1.412,00 | 3.388,80 | 8.472,00 | 720 |
| kamar kelas menengah | 32 × 28 = 896 | 558,00 | 558,00 | 1.674,00 | 4.464,00 | 448 |
| kamar kelas utama | 20 × 28 = 560 | 352,00 | 352,00 | 1.267,20 | 3.520,00 | 440 |
| ruang intensif | 10 × 28 = 280 | 190,00 | 190,00 | 1.900,00 | 4.560,00 | 180 |

Okupansi total = 2.512,00 ÷ 3.976 = **0,631790744**.

| Kamar | Penjamin | Hari terisi | Kotor = hari × tarif | Potongan | Selisih tarif | Selisih klaim = (kotor − potongan) × % | Neto |
|---|---|---|---|---|---|---|---|
| kamar kelas standar | pasien BPJS | 1.188 | × 300.000 = 356.400.000,00 | 0,00 | 12,5% | × 14,5% = 51.678.000,00 | 304.722.000,00 |
| kamar kelas standar | perusahaan | 64 | × 360.000 = 23.040.000,00 | 1.152.000,00 | 0% | × 0% = 0,00 | 21.888.000,00 |
| kamar kelas standar | pasien umum | 160 | × 380.000 = 60.800.000,00 | 0,00 | 0% | × 0% = 0,00 | 60.800.000,00 |
| kamar kelas menengah | pasien BPJS | 180 | × 520.000 = 93.600.000,00 | 0,00 | 11,85897% | × 13,85897% = 12.972.000,00 | 80.628.000,00 |
| kamar kelas menengah | asuransi swasta | 180 | × 650.000 = 117.000.000,00 | 5.850.000,00 | 0% | × 1% = 1.111.500,00 | 110.038.500,00 |
| kamar kelas menengah | perusahaan | 115,2 | × 620.000 = 71.424.000,00 | 4.999.680,00 | 0% | × 0% = 0,00 | 66.424.320,00 |
| kamar kelas menengah | pasien umum | 82,8 | × 600.000 = 49.680.000,00 | 0,00 | 0% | × 0% = 0,00 | 49.680.000,00 |
| kamar kelas utama | asuransi swasta | 185,6 | × 1.250.000 = 232.000.000,00 | 11.600.000,00 | 0% | × 1% = 2.204.000,00 | 218.196.000,00 |
| kamar kelas utama | perusahaan | 108,8 | × 1.200.000 = 130.560.000,00 | 9.139.200,00 | 0% | × 0% = 0,00 | 121.420.800,00 |
| kamar kelas utama | pasien umum | 57,6 | × 1.150.000 = 66.240.000,00 | 0,00 | 0% | × 0% = 0,00 | 66.240.000,00 |
| ruang intensif | pasien BPJS | 90 | × 1.800.000 = 162.000.000,00 | 0,00 | 15% | × 18% = 29.160.000,00 | 132.840.000,00 |
| ruang intensif | asuransi swasta | 55 | × 2.600.000 = 143.000.000,00 | 4.290.000,00 | 0% | × 1,5% = 2.080.650,00 | 136.629.350,00 |
| ruang intensif | perusahaan | 25 | × 2.500.000 = 62.500.000,00 | 3.125.000,00 | 0% | × 0% = 0,00 | 59.375.000,00 |
| ruang intensif | pasien umum | 20 | × 2.400.000 = 48.000.000,00 | 0,00 | 0% | × 0% = 0,00 | 48.000.000,00 |

| Layanan harian | pasien BPJS | asuransi swasta | perusahaan | pasien umum | Volume | Jasa dokter per layanan (K-15a) |
|---|---|---|---|---|---|---|
| visite dokter rawat inap | 1.548,00 → 170.280.000,00 | 475,60 → 85.608.000,00 | 338,00 → 57.460.000,00 | 340,40 → 54.464.000,00 | 2.702,00 | 136.125,83 × 60% = 81.675,50 |
| tindakan keperawatan harian | 4.824,00 → 168.840.000,00 | 1.536,80 → 92.208.000,00 | 1.064,00 → 58.520.000,00 | 1.061,20 → 53.060.000,00 | 8.486,00 | 43.910,91 × 0% = 0,00 |

### b. Layanan: volume, jam, pendapatan (K-110 sampai K-122)
| Lini | Ditagih | Dikerjakan | Jam orang | Jam alat | Jasa medis per layanan | Beban jasa medis = dikerjakan × jasa × indeks |
|---|---|---|---|---|---|---|
| kunjungan rawat jalan | 5.750 | 5.800 | 2.317,68 | 0 | 84.450,43 | 493.247.087,14 |
| pemeriksaan laboratorium | 8.250 | 8.250 | 1.059,3 | 504,9 | 5.928,79 | 49.255.474,45 |
| pemeriksaan radiologi | 1.440 | 1.440 | 711,936 | 326,304 | 44.200,00 | 64.094.299,78 |
| tindakan operasi | 205 | 205 | 1.465,75 | 410 | 3.043.902,44 | 628.375.488,00 |
| resep farmasi | 7.450 | 7.450 | 894 | 0 | 0,00 | 0,00 |

| Lini | Penjamin | Ditagih × tarif = kotor | Potongan | Selisih klaim | Neto |
|---|---|---|---|---|---|
| kunjungan rawat jalan | pasien BPJS | 3.100 × 190.000 = 589.000.000 | 0 | × 12,52632% = 73.780.000,00 | 515.220.000,00 |
| kunjungan rawat jalan | asuransi swasta | 1.050 × 320.000 = 336.000.000 | 16.800.000 | × 0% = 0,00 | 319.200.000,00 |
| kunjungan rawat jalan | perusahaan | 720 × 300.000 = 216.000.000 | 17.280.000 | × 0% = 0,00 | 198.720.000,00 |
| kunjungan rawat jalan | pasien umum | 880 × 280.000 = 246.400.000 | 0 | × 0% = 0,00 | 246.400.000,00 |
| pemeriksaan laboratorium | pasien BPJS | 4.200 × 95.000 = 399.000.000 | 0 | × 5,26316% = 21.000.000,00 | 378.000.000,00 |
| pemeriksaan laboratorium | asuransi swasta | 1.750 × 150.000 = 262.500.000 | 13.125.000 | × 0% = 0,00 | 249.375.000,00 |
| pemeriksaan laboratorium | perusahaan | 1.250 × 140.000 = 175.000.000 | 14.000.000 | × 0% = 0,00 | 161.000.000,00 |
| pemeriksaan laboratorium | pasien umum | 1.050 × 135.000 = 141.750.000 | 0 | × 0% = 0,00 | 141.750.000,00 |
| pemeriksaan radiologi | pasien BPJS | 720 × 300.000 = 216.000.000 | 0 | × 6,66667% = 14.400.000,00 | 201.600.000,00 |
| pemeriksaan radiologi | asuransi swasta | 330 × 450.000 = 148.500.000 | 7.425.000 | × 1% = 1.410.750,00 | 139.664.250,00 |
| pemeriksaan radiologi | perusahaan | 210 × 430.000 = 90.300.000 | 7.224.000 | × 0% = 0,00 | 83.076.000,00 |
| pemeriksaan radiologi | pasien umum | 180 × 420.000 = 75.600.000 | 0 | × 0% = 0,00 | 75.600.000,00 |
| tindakan operasi | pasien BPJS | 100 × 7.500.000 = 750.000.000 | 0 | × 15% = 112.500.000,00 | 637.500.000,00 |
| tindakan operasi | asuransi swasta | 55 × 13.000.000 = 715.000.000 | 35.750.000 | × 1,5% = 10.188.750,00 | 669.061.250,00 |
| tindakan operasi | perusahaan | 30 × 12.500.000 = 375.000.000 | 30.000.000 | × 0% = 0,00 | 345.000.000,00 |
| tindakan operasi | pasien umum | 20 × 12.000.000 = 240.000.000 | 0 | × 0% = 0,00 | 240.000.000,00 |
| resep farmasi | pasien BPJS | 3.700 × 140.000 = 518.000.000 | 0 | × 5,57143% = 28.860.000,00 | 489.140.000,00 |
| resep farmasi | asuransi swasta | 1.500 × 230.000 = 345.000.000 | 17.250.000 | × 0% = 0,00 | 327.750.000,00 |
| resep farmasi | perusahaan | 1.050 × 220.000 = 231.000.000 | 18.480.000 | × 0% = 0,00 | 212.520.000,00 |
| resep farmasi | pasien umum | 1.200 × 200.000 = 240.000.000 | 0 | × 0% = 0,00 | 240.000.000,00 |

| Peran | Jam reguler | Jam kapasitas (+ lembur) | Jam dibutuhkan | Utilisasi |
|---|---|---|---|---|
| dokter spesialis | (15 + 0) × jam × 22 = 1.980,00 | 2.020,00 | 1.321,336 | 0,6673414 |
| perawat poli dan penunjang | (37,5 + 4) × jam × 21,5 = 6.245,75 | 6.545,75 | 3.474,75 | 0,5563383 |
| analis dan radiografer | (16,5 + 2) × jam × 22 = 2.849,00 | 2.969,00 | 1.652,58 | 0,5800562 |

Utilisasi peran penentu = **0,667341414**. Porsi terserap = 6.448,666 ÷ 11.534,75 = **0,559064219**.

### c. Pendapatan bersih, uang muka, deposit, aset kontrak, piutang
| Penjamin | E5 = kamar + layanan harian | E8 | Jumlah |
|---|---|---|---|
| pasien BPJS | 518.190.000,00 + 339.120.000,00 = 857.310.000,00 | 2.221.460.000,00 | 3.078.770.000,00 |
| asuransi swasta | 464.863.850,00 + 177.816.000,00 = 642.679.850,00 | 1.705.050.500,00 | 2.347.730.350,00 |
| perusahaan | 269.108.120,00 + 115.980.000,00 = 385.088.120,00 | 1.000.316.000,00 | 1.385.404.120,00 |
| pasien umum | 224.720.000,00 + 107.524.000,00 = 332.244.000,00 | 943.750.000,00 | 1.275.994.000,00 |

**Pendapatan bersih = 8.087.898.470,00**.

| Penjamin | Uang muka E5 | Deposit | Aset kontrak E5 (kamar × hari ÷ hari kalender) | Aset kontrak E8 | Diakui dari uang muka E8 | Dasar tagihan E8 |
|---|---|---|---|---|---|---|
| pasien BPJS | 0 + 0 − 0 = 0 | 0 + 0 − 0 = 0 | × 6 ÷ 28 = 111.040.714,29 | × 20 ÷ 28 = 1.586.757.142,86 | min(0; neto) = 0 | 2.221.460.000,00 − (1.586.757.142,86 − 1.798.987.096,77) − 0 = 2.433.689.953,92 |
| asuransi swasta | 0 + 0 − 0 = 0 | 0 + 0 − 0 = 0 | × 3 ÷ 28 = 49.806.841,07 | × 8 ÷ 28 = 487.157.285,71 | min(0; neto) = 0 | 1.705.050.500,00 − (487.157.285,71 − 555.648.258,06) − 0 = 1.773.541.472,35 |
| perusahaan | 140.000.000 + 0 − 20.000.000 = 120.000.000 | 0 + 0 − 0 = 0 | × 3 ÷ 28 = 28.833.012,86 | × 5 ÷ 28 = 178.627.857,14 | min(0; neto) = 0 | 1.000.316.000,00 − (178.627.857,14 − 202.815.483,87) − 0 = 1.024.503.626,73 |
| pasien umum | 0 + 0 − 0 = 0 | 170.000.000 + 130.000.000 − 140.000.000 = 160.000.000 | × 0 ÷ 28 = 0,00 | × 0 ÷ 28 = 0,00 | min(0; neto) = 0 | 943.750.000,00 − (0,00 − 0,00) − 0 = 943.750.000,00 |

| Penjamin | Dasar piutang | Piutang | Cadangan |
|---|---|---|---|
| pasien BPJS | 857.310.000,00 − 0 + 2.433.689.953,92 = 3.290.999.953,92 | × 35 ÷ 28 = 4.113.749.942,40 | × 1% = 41.137.499,42 |
| asuransi swasta | 642.679.850,00 − 0 + 1.773.541.472,35 = 2.416.221.322,35 | × 40 ÷ 28 = 3.451.744.746,21 | × 1% = 34.517.447,46 |
| perusahaan | 385.088.120,00 − 20.000.000 + 1.024.503.626,73 = 1.389.591.746,73 | × 45 ÷ 28 = 2.233.272.450,10 | × 2% = 44.665.449,00 |
| pasien umum | 332.244.000,00 − 0 + 943.750.000,00 = 1.275.994.000,00 | × 2 ÷ 28 = 91.142.428,57 | × 0,5% = 455.712,14 |

### d. Bahan dan energi (K-24 sampai K-28, K-123 sampai K-125)
| Bahan | Pemakaian | Target stok | Dibeli | Pembelian Rp | Harga rata-rata | Beban Rp | Saldo Rp |
|---|---|---|---|---|---|---|---|
| BMHP bangsal | 12.579 | 21.251,4 × 20 ÷ 28 = 15.179,5714 | 12.579 + 15.179,5714 − 8.115,4839 = 19.643,0876 | × 14.000 = 275.003.225,81 | (113.616.774,19 + 275.003.225,81) ÷ (8.115,4839 + 19.643,0876) = 14.000,0000 | 176.106.000,00 | 212.514.000,00 |
| makanan pasien | 7.156 | 12.112 × 3 ÷ 28 = 1.297,7143 | 7.156 + 1.297,7143 − 692,5161 = 7.761,1982 | × 32.000 = 248.358.341,01 | (22.160.516,13 + 248.358.341,01) ÷ (692,5161 + 7.761,1982) = 32.000,0000 | 228.992.000,00 | 41.526.857,14 |
| reagen laboratorium | 8.667,45 | 12.081,9 × 30 ÷ 28 = 12.944,8929 | 8.667,45 + 12.944,8929 − 8.387,8548 = 13.224,488 | × 32.000 = 423.183.616,59 | (268.411.354,84 + 423.183.616,59) ÷ (8.387,8548 + 13.224,488) = 32.000,0000 | 277.358.400,00 | 414.236.571,43 |
| obat farmasi | 7.561,75 | 10.454,5 × 25 ÷ 28 = 9.334,375 | 7.561,75 + 9.334,375 − 6.098,1855 = 10.797,9395 | × 78.000 = 842.239.282,26 | (475.658.467,74 + 842.239.282,26) ÷ (6.098,1855 + 10.797,9395) = 78.000,0000 | 589.816.500,00 | 728.081.250,00 |
| BMHP kamar operasi | 237,0106 | 346,2765 × 20 ÷ 28 = 247,3403 | 237,0106 + 247,3403 − 152,9101 = 331,4409 | × 1.100.000 = 364.584.981,79 | (168.201.099,35 + 364.584.981,79) ÷ (152,9101 + 331,4409) = 1.100.000,0000 | 260.711.704,00 | 272.074.377,14 |
| implan | 30,75 | 45 × 45 ÷ 28 = 72,3214 | 30,75 + 72,3214 − 44,6371 = 58,4343 | × 14.000.000 = 818.080.645,16 | (624.919.354,84 + 818.080.645,16) ÷ (44,6371 + 58,4343) = 14.000.000,0000 | 430.500.000,00 | 1.012.500.000,00 |

Energi langsung per kamar: kamar kelas standar 30.002.109,92; kamar kelas menengah 16.744.998,34; kamar kelas utama 15.454.814,57; ruang intensif 36.305.300,13; tindakan keperawatan 3.717.294,17. Jumlah 102.224.517,12.

### e. SDM (K-50 sampai K-58)
Upah variabel E5 = (1.900,00 jam × 32.000 + 2.702,00 × 81.675,50) × 1,04 = **292.746.688,00**. Upah harian E8 = 910,00 jam × 32.000 × 1,04 = **30.284.800,00**.

| Kelompok | Gaji bulanan | Harian dan jasa visite | THR | Bonus | Iuran BPJS | Biaya SDM | Utang gaji (× 4 ÷ hari) | Utang BPJS (× 12 ÷ hari) | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 1.218.360.000,00 | 323.031.488,00 | 92.300.000,00 | 92.300.000,00 | 116.741.040,00 | 1.842.732.528,00 | 220.198.784,00 | 50.031.874,29 | 979.800.000,00 | 181.050.000,00 |
| TIDAK_LANGSUNG | 374.556.000,00 | 0,00 | 29.726.666,67 | 29.726.666,67 | 37.598.288,00 | 471.607.621,33 | 53.508.000,00 | 16.113.552,00 | 315.560.000,00 | 58.310.000,00 |
| STAF_PABRIK | 232.960.000,00 | 0,00 | 19.413.333,33 | 19.413.333,33 | 21.456.384,00 | 293.243.050,67 | 33.280.000,00 | 9.195.593,14 | 206.080.000,00 | 38.080.000,00 |
| JUAL | 56.160.000,00 | 0,00 | 4.680.000,00 | 4.680.000,00 | 5.919.264,00 | 71.439.264,00 | 8.022.857,14 | 2.536.827,43 | 49.680.000,00 | 9.180.000,00 |
| UMUM | 312.000.000,00 | 0,00 | 26.000.000,00 | 52.000.000,00 | 30.484.800,00 | 420.484.800,00 | 44.571.428,57 | 13.064.914,29 | 276.000.000,00 | 102.000.000,00 |

### f. Aset tetap, sewa, biaya dibayar di muka
| Aset | Belanja modal | Pindah dari AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba (rugi) pelepasan |
|---|---|---|---|---|---|---|---|
| gedung rumah sakit | 0,00 | 0,00 | 305.555.555,56 | 110.000.000.000,00 | 40.944.444.444,11 | 0,00 | 0,00 |
| alat medis dan instalasi gedung | 0,00 | 0,00 | 354.166.666,67 | 36.000.000.000,00 | 21.708.333.333,33 | 0,00 | 0,00 |
| CT scan baru | 5.000.000.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 8.000.000.000,00 | 0,00 |
| kendaraan operasional | 0,00 | 0,00 | 4.375.000,00 | 480.000.000,00 | 218.750.000,00 | 0,00 | 0,00 |
| peralatan kantor | 0,00 | 0,00 | 12.500.000,00 | 600.000.000,00 | 400.000.000,00 | 0,00 | 0,00 |

Sewa: liabilitas 0,00 + 536.395.528,26 + bunga 0,00 − bayar 25.000.000,00 = 511.395.528,26; hak guna 514.045.714,58, penyusutan 22.349.813,68. Biaya dibayar di muka: 256.666.666,67 + 0,00 − 23.333.333,33 = 233.333.333,33.

### g. Beban pokok E5 dan E8 (K-29 sampai K-38, K-129 sampai K-138)
Biaya bersama: LANGSUNG 1.842.732.528,00; TIDAK_LANGSUNG 471.607.621,33; STAF_PABRIK 293.243.050,67; penyusutan operasi 682.072.035,90; masing-masing × 45% dan × 55%.

E5: faktor serap = min(1; 0,631790744 ÷ 0,72) = **0,877487145**.

| Pool E5 | Bagian dasar | Variabel | Tetap | Tetap terserap | Mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 212.223.429,60 | 53.055.857,40 | 159.167.572,20 | 139.667.498,52 | 0,00 |
| staf operasi | 131.959.372,80 | 0,00 | 131.959.372,80 | 115.792.653,31 | 0,00 |
| penyusutan aset operasi | 306.932.416,15 | 0,00 | 306.932.416,15 | 269.329.249,59 | 0,00 |
| listrik fasilitas | 55.385.660,00 | 27.692.830,00 | 27.692.830,00 | 24.300.102,34 | 19.047.027,77 |
| air dan utilitas | 35.245.420,00 | 14.098.168,00 | 21.147.252,00 | 18.556.441,78 | 15.177.684,86 |
| pemeliharaan peralatan | 30.210.360,00 | 9.063.108,00 | 21.147.252,00 | 18.556.441,78 | 6.349.009,26 |
| pemeliharaan bangunan | 40.280.480,00 | 0,00 | 40.280.480,00 | 35.345.603,40 | 0,00 |
| kebersihan dan keamanan | 65.455.780,00 | 13.091.156,00 | 52.364.624,00 | 45.949.284,42 | 0,00 |
| keselamatan dan mutu | 15.105.180,00 | 0,00 | 15.105.180,00 | 13.254.601,27 | 0,00 |
| asuransi operasi | 18.126.216,00 | 0,00 | 18.126.216,00 | 15.905.521,53 | 0,00 |

E8: faktor serap = min(1; 0,667341414 ÷ 0,80) = **0,834176768**.

| Pool E8 | Bagian dasar | Variabel | Tetap | Tetap terserap | Mengikuti kegiatan |
|---|---|---|---|---|---|
| upah tidak langsung | 259.384.191,73 | 51.876.838,35 | 207.507.353,39 | 173.097.813,32 | 0,00 |
| gaji staf penyelia | 161.283.677,87 | 0,00 | 161.283.677,87 | 134.539.097,08 | 0,00 |
| penyusutan peralatan layanan | 375.139.619,74 | 0,00 | 375.139.619,74 | 312.932.755,43 | 0,00 |
| pemeliharaan dan kalibrasi peralatan | 60.420.720,00 | 24.168.288,00 | 36.252.432,00 | 30.240.936,55 | 31.247.683,06 |
| kendaraan operasional | 18.126.216,00 | 9.063.108,00 | 9.063.108,00 | 7.560.234,14 | 9.740.826,07 |
| akreditasi dan lisensi layanan | 22.154.264,00 | 0,00 | 22.154.264,00 | 18.480.572,33 | 0,00 |
| utilitas operasi | 35.245.420,00 | 17.622.710,00 | 17.622.710,00 | 14.700.455,27 | 22.498.331,80 |
| asuransi operasi dan tanggung gugat | 25.175.300,00 | 0,00 | 25.175.300,00 | 21.000.650,38 | 0,00 |
| pelatihan dan sertifikasi personel | 12.084.144,00 | 0,00 | 12.084.144,00 | 10.080.312,18 | 0,00 |
| pemeliharaan fasilitas operasi | 15.105.180,00 | 0,00 | 15.105.180,00 | 12.600.390,23 | 0,00 |

| Kamar | Bahan | Upah langsung | Energi | Overhead | Beban pokok |
|---|---|---|---|---|---|
| kamar kelas standar | 184.972.000,00 | 341.445.127,08 | 30.002.109,92 | 356.695.419,29 | 913.114.656,29 |
| kamar kelas menengah | 77.004.000,00 | 168.667.121,91 | 16.744.998,34 | 182.863.010,70 | 445.279.130,95 |
| kamar kelas utama | 51.040.000,00 | 127.679.197,66 | 15.454.814,57 | 144.652.564,91 | 338.826.577,14 |
| ruang intensif | 32.680.000,00 | 191.438.190,94 | 36.305.300,13 | 170.021.244,34 | 430.444.735,41 |

Beban pokok E5 = kamar 2.127.665.099,79 + tindakan (59.402.000,00 + 3.717.294,17) + visite 0 + menganggur 97.265.797,22 = **2.288.050.191,17**.

| Lini | Bahan | Upah terserap | Jasa medis | Biaya lain | Overhead | Beban pokok |
|---|---|---|---|---|---|---|
| kunjungan rawat jalan | 0,00 | 203.643.371,47 | 493.247.087,14 | 0,00 | 159.213.193,18 | 856.103.651,79 |
| pemeriksaan laboratorium | 277.358.400,00 | 93.075.585,67 | 49.255.474,45 | 0,00 | 261.094.510,85 | 680.783.970,97 |
| pemeriksaan radiologi | 32.956.704,00 | 62.554.385,12 | 64.094.299,78 | 0,00 | 168.218.502,09 | 327.823.890,99 |
| tindakan operasi | 658.255.000,00 | 128.788.388,27 | 628.375.488,00 | 15.000.000,00 | 247.859.263,75 | 1.678.278.140,02 |
| resep farmasi | 589.816.500,00 | 78.551.471,34 | 0,00 | 0,00 | 65.065.532,31 | 733.433.503,64 |

Beban tenaga menganggur = 1.013.502.890,40 × (1 − 0,559064219) = 446.889.688,53. Beban pokok E8 = lini 4.276.423.157,41 + menganggur 146.154.572,10 + tenaga menganggur 446.889.688,53 = **4.869.467.418,05**.

Overhead tunai: E5 402.607.335,02; E8 1.501.770.434,30.

### h. Laba rugi
| Pos | Hitungan | Nilai |
|---|---|---|
| Pendapatan bersih | tabel c | 8.087.898.470,00 |
| Beban pokok penjualan | 2.288.050.191,17 + 4.869.467.418,05 | 7.157.517.609,22 |
| Laba kotor | pendapatan − beban pokok | 930.380.860,78 |
| Beban penjualan | komisi 46.954.607,00 + promosi 45.315.540,00 + listing 0,00 + SDM 71.439.264,00 + penyusutan 4.375.000,00 + kerugian piutang (−3.976.132,14) + khusus 5.000.000,00 | 169.108.278,86 |
| Beban umum | tunai 92.645.104,00 + SDM 420.484.800,00 + penyusutan 12.500.000,00 + imbalan kerja 20.000.000,00 + amortisasi 23.333.333,33 + alokasi entitas 15.000.000,00 | 583.963.237,33 |
| Lain-lain | pelepasan (0,00) + input 4.000.000,00 − provisi 0,00 | 4.000.000,00 |
| Laba usaha |  | 181.309.344,59 |
| Penyusutan total; EBITDA | aset tetap 676.597.222,22 + hak guna 22.349.813,68 | 698.947.035,90; 880.256.380,49 |
| Beban keuangan bersih | 41.400.000.000,00 × 10% ÷ 12 + 0,00 × 12% ÷ 12 + sewa 0,00 − bunga 2.500.000,00 | 342.500.000,00 |
| Laba sebelum pajak |  | −161.190.655,41 |
| Beban pajak kini | (1.188.874.244,94 + 30.000.000,00) × 22% = 268.152.333,89; dikurangi bulan lalu 300.314.278,08 | −32.161.944,19 |
| Beban pajak tangguhan | 30.000.000,00 − 32.000.000,00 | −2.000.000,00 |
| **Laba bersih** |  | **−127.028.711,22** |
| Penghasilan komprehensif lain; laba komprehensif |  | 0,00; −127.028.711,22 |

### i. Modal kerja, pajak, neraca
Dasar PPN keluaran E8 (tagihan + uang muka diterima): pasien BPJS 2.433.689.953,92 + 0 = 2.433.689.953,92; asuransi swasta 1.773.541.472,35 + 0 = 1.773.541.472,35; perusahaan 1.024.503.626,73 + 0 = 1.024.503.626,73; pasien umum 943.750.000,00 + 0 = 943.750.000,00. Dikalikan porsi kena PPN nol.

PPN keluaran, masukan, setoran, dan saldonya nol. Dasar pembelian non-bahan = 92.645.104,00 + 402.607.335,02 + 1.501.770.434,30 + 45.315.540,00 + 0,00 + 5.000.000,00 = **2.047.338.413,32**.

| Aset modal kerja | Nilai |
|---|---|
| Piutang bruto | 9.889.909.567,28 |
| Cadangan | −120.776.108,03 |
| Persediaan E5; E8 | 254.040.857,14; 2.426.892.198,57 |
| Aset kontrak E5; E8 | 189.680.568,21; 2.252.542.285,71 |
| Biaya dibayar di muka | 233.333.333,33 |
| **Jumlah** | **15.125.622.702,23** |

| Liabilitas modal kerja | Hitungan | Nilai |
|---|---|---|
| Utang usaha | 2.971.450.092,62 × 35 ÷ 28 | 3.714.312.615,77 |
| Utang lain-lain | 2.047.338.413,32 × 25 ÷ 28 | 1.827.980.726,18 |
| Akrual | (92.645.104,00 + 402.607.335,02 + 1.501.770.434,30) × 6 ÷ 28 | 427.933.472,85 |
| Utang THR; bonus |  | 1.827.120.000,00; 388.620.000,00 |
| Utang gaji (kelima kelompok) |  | 359.581.069,71 |
| Utang BPJS |  | 90.942.761,14 |
| Imbalan kerja | 2.420.000.000,00 + 20.000.000,00 − 15.000.000,00 + 0,00 | 2.425.000.000,00 |
| Utang PPh (bertanda) | 270.314.278,08 + (−32.161.944,19) − 450.000.000,00 − 0,00 | −211.847.666,11 |
| Provisi | 85.000.000,00 + 0,00 − 0,00 | 85.000.000,00 |
| Uang muka E5; deposit; liabilitas kontrak E8 |  | 120.000.000,00; 160.000.000,00; 0,00 |
| **Jumlah** |  | **11.214.642.979,55** |

| Neraca | Hitungan | Nilai |
|---|---|---|
| Jumlah aset | kas 3.859.863.219,49 + modal kerja 15.125.622.702,23 + aset tetap (147.080.000.000,00 − 63.271.527.777,44) + AdP 8.000.000.000,00 + hak guna 514.045.714,58 + pajak tangguhan 32.000.000,00 | **111.340.003.858,85** |
| Jumlah liabilitas | modal kerja 11.214.642.979,55 + pinjaman 40.800.000.000,00 + rekening koran 0,00 + sewa 511.395.528,26 | 52.526.038.507,80 |
| Ekuitas | modal 50.000.000.000,00 + saldo laba (8.940.994.062,27 + −127.028.711,22 − 0,00) + akumulasi OCI 0,00 | 58.813.965.351,05 |
| Liabilitas + ekuitas |  | **111.340.003.858,85** |

### j. Arus kas
| Pos | Hitungan | Nilai |
|---|---|---|
| Operasi | laba −127.028.711,22 + penyusutan 698.947.035,90 + pajak tangguhan (−2.000.000,00) − laba pelepasan (0,00) − kenaikan aset MK (110.671.637,15) + kenaikan liabilitas MK (837.538.044,02) − pengukuran kembali 0,00 | 1.296.784.731,55 |
| Investasi | 0,00 − 5.000.000.000,00 | −5.000.000.000,00 |
| Pendanaan sebelum rekening koran | −600.000.000,00 − pokok sewa 25.000.000,00 − dividen 0,00 | −625.000.000,00 |
| Rekening koran | kas sebelumnya 3.859.863.219,49; minimum 2.000.000.000 | 0,00 |
| Pendanaan |  | −625.000.000,00 |
| Arus kas bersih |  | −4.328.215.268,45 |
| **Kas akhir** | 8.188.078.487,94 + arus kas bersih | **3.859.863.219,49** |

## 5. Maret 2027 (31 hari; indeks inflasi 1,01204706; indeks upah 1,04)

### a. Kamar: kapasitas, hari rawat, pendapatan (K-10 sampai K-21)
| Kamar | Kapasitas | Diminta | Terisi | Jam orang | Jam alat | Luas |
|---|---|---|---|---|---|---|
| kamar kelas standar | 80 × 31 = 2.480 | 2.188,00 | 2.188,00 | 5.251,20 | 13.128,00 | 720 |
| kamar kelas menengah | 40 × 31 = 1.240 | 1.141,20 | 1.141,20 | 3.423,60 | 9.129,60 | 560 |
| kamar kelas utama | 20 × 31 = 620 | 604,80 | 604,80 | 2.177,28 | 6.048,00 | 440 |
| ruang intensif | 10 × 31 = 310 | 375,00 | 310,00 | 3.100,00 | 7.440,00 | 180 |

Okupansi total = 4.244,00 ÷ 4.650 = **0,912688172**.

| Kamar | Penjamin | Hari terisi | Kotor = hari × tarif | Potongan | Selisih tarif | Selisih klaim = (kotor − potongan) × % | Neto |
|---|---|---|---|---|---|---|---|
| kamar kelas standar | pasien BPJS | 1.824 | × 300.000 = 547.200.000,00 | 0,00 | 12,5% | × 14,5% = 79.344.000,00 | 467.856.000,00 |
| kamar kelas standar | perusahaan | 108 | × 360.000 = 38.880.000,00 | 1.944.000,00 | 0% | × 0% = 0,00 | 36.936.000,00 |
| kamar kelas standar | pasien umum | 256 | × 380.000 = 97.280.000,00 | 0,00 | 0% | × 0% = 0,00 | 97.280.000,00 |
| kamar kelas menengah | pasien BPJS | 403,2 | × 520.000 = 209.664.000,00 | 0,00 | 11,85897% | × 13,85897% = 29.057.280,00 | 180.606.720,00 |
| kamar kelas menengah | asuransi swasta | 349,2 | × 650.000 = 226.980.000,00 | 11.349.000,00 | 0% | × 1% = 2.156.310,00 | 213.474.690,00 |
| kamar kelas menengah | perusahaan | 226,8 | × 620.000 = 140.616.000,00 | 9.843.120,00 | 0% | × 0% = 0,00 | 130.772.880,00 |
| kamar kelas menengah | pasien umum | 162 | × 600.000 = 97.200.000,00 | 0,00 | 0% | × 0% = 0,00 | 97.200.000,00 |
| kamar kelas utama | asuransi swasta | 316,8 | × 1.250.000 = 396.000.000,00 | 19.800.000,00 | 0% | × 1% = 3.762.000,00 | 372.438.000,00 |
| kamar kelas utama | perusahaan | 185,6 | × 1.200.000 = 222.720.000,00 | 15.590.400,00 | 0% | × 0% = 0,00 | 207.129.600,00 |
| kamar kelas utama | pasien umum | 102,4 | × 1.150.000 = 117.760.000,00 | 0,00 | 0% | × 0% = 0,00 | 117.760.000,00 |
| ruang intensif | pasien BPJS | 148,8 | × 1.800.000 = 267.840.000,00 | 0,00 | 15% | × 18% = 48.211.200,00 | 219.628.800,00 |
| ruang intensif | asuransi swasta | 86,8 | × 2.600.000 = 225.680.000,00 | 6.770.400,00 | 0% | × 1,5% = 3.283.644,00 | 215.625.956,00 |
| ruang intensif | perusahaan | 41,333333 | × 2.500.000 = 103.333.333,33 | 5.166.666,67 | 0% | × 0% = 0,00 | 98.166.666,67 |
| ruang intensif | pasien umum | 33,066667 | × 2.400.000 = 79.360.000,00 | 0,00 | 0% | × 0% = 0,00 | 79.360.000,00 |

| Layanan harian | pasien BPJS | asuransi swasta | perusahaan | pasien umum | Volume | Jasa dokter per layanan (K-15a) |
|---|---|---|---|---|---|---|
| visite dokter rawat inap | 2.524,80 → 277.728.000,00 | 839,60 → 151.128.000,00 | 603,07 → 102.521.333,33 | 586,53 → 93.845.333,33 | 4.554,00 | 137.290,88 × 60% = 82.374,53 |
| tindakan keperawatan harian | 7.872,00 → 275.520.000,00 | 2.692,40 → 161.544.000,00 | 1.891,87 → 104.052.666,67 | 1.825,73 → 91.286.666,67 | 14.282,00 | 44.279,75 × 0% = 0,00 |

### b. Layanan: volume, jam, pendapatan (K-110 sampai K-122)
| Lini | Ditagih | Dikerjakan | Jam orang | Jam alat | Jasa medis per layanan | Beban jasa medis = dikerjakan × jasa × indeks |
|---|---|---|---|---|---|---|
| kunjungan rawat jalan | 7.700 | 7.770 | 3.104,892 | 0 | 84.977,27 | 668.227.762,47 |
| pemeriksaan laboratorium | 11.500 | 11.500 | 1.476,6 | 703,8 | 5.940,22 | 69.135.464,79 |
| pemeriksaan radiologi | 2.080 | 2.080 | 1.028,352 | 471,328 | 44.134,62 | 92.905.920,11 |
| tindakan operasi | 300 | 300 | 2.145 | 600 | 3.061.000,00 | 929.362.815,20 |
| resep farmasi | 10.300 | 10.300 | 1.236 | 0 | 0,00 | 0,00 |

| Lini | Penjamin | Ditagih × tarif = kotor | Potongan | Selisih klaim | Neto |
|---|---|---|---|---|---|
| kunjungan rawat jalan | pasien BPJS | 4.050 × 190.000 = 769.500.000 | 0 | × 12,52632% = 96.390.000,00 | 673.110.000,00 |
| kunjungan rawat jalan | asuransi swasta | 1.450 × 320.000 = 464.000.000 | 23.200.000 | × 0% = 0,00 | 440.800.000,00 |
| kunjungan rawat jalan | perusahaan | 1.000 × 300.000 = 300.000.000 | 24.000.000 | × 0% = 0,00 | 276.000.000,00 |
| kunjungan rawat jalan | pasien umum | 1.200 × 280.000 = 336.000.000 | 0 | × 0% = 0,00 | 336.000.000,00 |
| pemeriksaan laboratorium | pasien BPJS | 5.800 × 95.000 = 551.000.000 | 0 | × 5,26316% = 29.000.000,00 | 522.000.000,00 |
| pemeriksaan laboratorium | asuransi swasta | 2.450 × 150.000 = 367.500.000 | 18.375.000 | × 0% = 0,00 | 349.125.000,00 |
| pemeriksaan laboratorium | perusahaan | 1.800 × 140.000 = 252.000.000 | 20.160.000 | × 0% = 0,00 | 231.840.000,00 |
| pemeriksaan laboratorium | pasien umum | 1.450 × 135.000 = 195.750.000 | 0 | × 0% = 0,00 | 195.750.000,00 |
| pemeriksaan radiologi | pasien BPJS | 1.050 × 300.000 = 315.000.000 | 0 | × 6,66667% = 21.000.000,00 | 294.000.000,00 |
| pemeriksaan radiologi | asuransi swasta | 480 × 450.000 = 216.000.000 | 10.800.000 | × 1% = 2.052.000,00 | 203.148.000,00 |
| pemeriksaan radiologi | perusahaan | 300 × 430.000 = 129.000.000 | 10.320.000 | × 0% = 0,00 | 118.680.000,00 |
| pemeriksaan radiologi | pasien umum | 250 × 420.000 = 105.000.000 | 0 | × 0% = 0,00 | 105.000.000,00 |
| tindakan operasi | pasien BPJS | 143 × 7.500.000 = 1.072.500.000 | 0 | × 15% = 160.875.000,00 | 911.625.000,00 |
| tindakan operasi | asuransi swasta | 82 × 13.000.000 = 1.066.000.000 | 53.300.000 | × 1,5% = 15.190.500,00 | 997.509.500,00 |
| tindakan operasi | perusahaan | 45 × 12.500.000 = 562.500.000 | 45.000.000 | × 0% = 0,00 | 517.500.000,00 |
| tindakan operasi | pasien umum | 30 × 12.000.000 = 360.000.000 | 0 | × 0% = 0,00 | 360.000.000,00 |
| resep farmasi | pasien BPJS | 5.100 × 140.000 = 714.000.000 | 0 | × 5,57143% = 39.780.000,00 | 674.220.000,00 |
| resep farmasi | asuransi swasta | 2.100 × 230.000 = 483.000.000 | 24.150.000 | × 0% = 0,00 | 458.850.000,00 |
| resep farmasi | perusahaan | 1.450 × 220.000 = 319.000.000 | 25.520.000 | × 0% = 0,00 | 293.480.000,00 |
| resep farmasi | pasien umum | 1.650 × 200.000 = 330.000.000 | 0 | × 0% = 0,00 | 330.000.000,00 |

| Peran | Jam reguler | Jam kapasitas (+ lembur) | Jam dibutuhkan | Utilisasi |
|---|---|---|---|---|
| dokter spesialis | (15 + 0) × jam × 25 = 2.250,00 | 2.290,00 | 1.838,384 | 0,8170596 |
| perawat poli dan penunjang | (37,5 + 4) × jam × 24,5 = 7.117,25 | 7.417,25 | 4.818,9 | 0,6770733 |
| analis dan radiografer | (16,5 + 2) × jam × 25 = 3.237,50 | 3.357,50 | 2.333,56 | 0,7207907 |

Utilisasi peran penentu = **0,817059556**. Porsi terserap = 8.990,844 ÷ 13.064,75 = **0,68817574**.

### c. Pendapatan bersih, uang muka, deposit, aset kontrak, piutang
| Penjamin | E5 = kamar + layanan harian | E8 | Jumlah |
|---|---|---|---|
| pasien BPJS | 868.091.520,00 + 553.248.000,00 = 1.421.339.520,00 | 3.074.955.000,00 | 4.496.294.520,00 |
| asuransi swasta | 801.538.646,00 + 312.672.000,00 = 1.114.210.646,00 | 2.449.432.500,00 | 3.563.643.146,00 |
| perusahaan | 473.005.146,67 + 206.574.000,00 = 679.579.146,67 | 1.437.500.000,00 | 2.117.079.146,67 |
| pasien umum | 391.600.000,00 + 185.132.000,00 = 576.732.000,00 | 1.326.750.000,00 | 1.903.482.000,00 |

**Pendapatan bersih = 12.080.498.812,67**.

| Penjamin | Uang muka E5 | Deposit | Aset kontrak E5 (kamar × hari ÷ hari kalender) | Aset kontrak E8 | Diakui dari uang muka E8 | Dasar tagihan E8 |
|---|---|---|---|---|---|---|
| pasien BPJS | 0 + 0 − 0 = 0 | 0 + 0 − 0 = 0 | × 6 ÷ 31 = 168.017.713,55 | × 20 ÷ 31 = 1.983.841.935,48 | min(0; neto) = 0 | 3.074.955.000,00 − (1.983.841.935,48 − 1.586.757.142,86) − 0 = 2.677.870.207,37 |
| asuransi swasta | 0 + 0 − 0 = 0 | 0 + 0 − 0 = 0 | × 3 ÷ 31 = 77.568.256,06 | × 8 ÷ 31 = 632.111.612,90 | min(0; neto) = 0 | 2.449.432.500,00 − (632.111.612,90 − 487.157.285,71) − 0 = 2.304.478.172,81 |
| perusahaan | 120.000.000 + 0 − 20.000.000 = 100.000.000 | 0 + 0 − 0 = 0 | × 3 ÷ 31 = 45.774.691,61 | × 5 ÷ 31 = 231.854.838,71 | min(0; neto) = 0 | 1.437.500.000,00 − (231.854.838,71 − 178.627.857,14) − 0 = 1.384.273.018,43 |
| pasien umum | 0 + 0 − 0 = 0 | 160.000.000 + 210.000.000 − 190.000.000 = 180.000.000 | × 0 ÷ 31 = 0,00 | × 0 ÷ 31 = 0,00 | min(0; neto) = 0 | 1.326.750.000,00 − (0,00 − 0,00) − 0 = 1.326.750.000,00 |

| Penjamin | Dasar piutang | Piutang | Cadangan |
|---|---|---|---|
| pasien BPJS | 1.421.339.520,00 − 0 + 2.677.870.207,37 = 4.099.209.727,37 | × 35 ÷ 31 = 4.628.140.014,78 | × 1% = 46.281.400,15 |
| asuransi swasta | 1.114.210.646,00 − 0 + 2.304.478.172,81 = 3.418.688.818,81 | × 40 ÷ 31 = 4.411.211.379,11 | × 1% = 44.112.113,79 |
| perusahaan | 679.579.146,67 − 20.000.000 + 1.384.273.018,43 = 2.043.852.165,10 | × 45 ÷ 31 = 2.966.882.175,14 | × 2% = 59.337.643,50 |
| pasien umum | 576.732.000,00 − 0 + 1.326.750.000,00 = 1.903.482.000,00 | × 2 ÷ 31 = 122.805.290,32 | × 0,5% = 614.026,45 |

### d. Bahan dan energi (K-24 sampai K-28, K-123 sampai K-125)
| Bahan | Pemakaian | Target stok | Dibeli | Pembelian Rp | Harga rata-rata | Beban Rp | Saldo Rp |
|---|---|---|---|---|---|---|---|
| BMHP bangsal | 21.251,4 | 21.251,4 × 20 ÷ 31 = 13.710,5806 | 21.251,4 + 13.710,5806 − 15.179,5714 = 19.782,4092 | × 14.000 = 276.953.729,03 | (212.514.000,00 + 276.953.729,03) ÷ (15.179,5714 + 19.782,4092) = 14.000,0000 | 297.519.600,00 | 191.948.129,03 |
| makanan pasien | 12.112 | 12.112 × 3 ÷ 31 = 1.172,129 | 12.112 + 1.172,129 − 1.297,7143 = 11.986,4147 | × 33.500 = 401.544.894,01 | (41.526.857,14 + 401.544.894,01) ÷ (1.297,7143 + 11.986,4147) = 33.353,4664 | 403.977.184,87 | 39.094.566,28 |
| reagen laboratorium | 12.081,9 | 12.081,9 × 30 ÷ 31 = 11.692,1613 | 12.081,9 + 11.692,1613 − 12.944,8929 = 10.829,1684 | × 32.000 = 346.533.389,86 | (414.236.571,43 + 346.533.389,86) ÷ (12.944,8929 + 10.829,1684) = 32.000,0000 | 386.620.800,00 | 374.149.161,29 |
| obat farmasi | 10.454,5 | 10.454,5 × 25 ÷ 31 = 8.431,0484 | 10.454,5 + 8.431,0484 − 9.334,375 = 9.551,1734 | × 81.000 = 773.645.044,35 | (728.081.250,00 + 773.645.044,35) ÷ (9.334,375 + 9.551,1734) = 79.517,2194 | 831.312.770,09 | 670.413.524,27 |
| BMHP kamar operasi | 346,2765 | 346,2765 × 20 ÷ 31 = 223,4042 | 346,2765 + 223,4042 − 247,3403 = 322,3403 | × 1.100.000 = 354.574.349,57 | (272.074.377,14 + 354.574.349,57) ÷ (247,3403 + 322,3403) = 1.100.000,0000 | 380.904.128,00 | 245.744.598,71 |
| implan | 45 | 45 × 45 ÷ 31 = 65,3226 | 45 + 65,3226 − 72,3214 = 38,0012 | × 14.000.000 = 532.016.129,03 | (1.012.500.000,00 + 532.016.129,03) ÷ (72,3214 + 38,0012) = 14.000.000,0000 | 630.000.000,00 | 914.516.129,03 |

Energi langsung per kamar: kamar kelas standar 46.722.974,21; kamar kelas menengah 34.417.453,53; kamar kelas utama 26.686.952,30; ruang intensif 59.531.138,19; tindakan keperawatan 6.287.514,41. Jumlah 173.646.032,63.

### e. SDM (K-50 sampai K-58)
Upah variabel E5 = (3.100,00 jam × 32.000 + 4.554,00 × 82.374,53) × 1,04 = **493.306.944,00**. Upah harian E8 = 1.036,00 jam × 32.000 × 1,04 = **34.478.080,00**.

| Kelompok | Gaji bulanan | Harian dan jasa visite | THR | Bonus | Iuran BPJS | Biaya SDM | Utang gaji (× 4 ÷ hari) | Utang BPJS (× 12 ÷ hari) | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 1.218.360.000,00 | 527.785.024,00 | 92.300.000,00 | 92.300.000,00 | 116.741.040,00 | 2.047.486.064,00 | 225.309.035,35 | 45.190.080,00 | 0,00 | 273.350.000,00 |
| TIDAK_LANGSUNG | 374.556.000,00 | 0,00 | 29.726.666,67 | 29.726.666,67 | 37.598.288,00 | 471.607.621,33 | 48.329.806,45 | 14.554.176,00 | 0,00 | 88.036.666,67 |
| STAF_PABRIK | 232.960.000,00 | 0,00 | 19.413.333,33 | 19.413.333,33 | 21.456.384,00 | 293.243.050,67 | 30.059.354,84 | 8.305.697,03 | 0,00 | 57.493.333,33 |
| JUAL | 56.160.000,00 | 0,00 | 4.680.000,00 | 4.680.000,00 | 5.919.264,00 | 71.439.264,00 | 7.246.451,61 | 2.291.328,00 | 0,00 | 13.860.000,00 |
| UMUM | 312.000.000,00 | 0,00 | 26.000.000,00 | 52.000.000,00 | 30.484.800,00 | 420.484.800,00 | 40.258.064,52 | 11.800.567,74 | 0,00 | 154.000.000,00 |

THR dibayar bulan ini 1.999.240.000,00.

### f. Aset tetap, sewa, biaya dibayar di muka
| Aset | Belanja modal | Pindah dari AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba (rugi) pelepasan |
|---|---|---|---|---|---|---|---|
| gedung rumah sakit | 0,00 | 0,00 | 305.555.555,56 | 110.000.000.000,00 | 41.249.999.999,67 | 0,00 | 0,00 |
| alat medis dan instalasi gedung | 0,00 | 0,00 | 354.166.666,67 | 36.000.000.000,00 | 22.062.500.000,00 | 0,00 | 0,00 |
| CT scan baru | 0,00 | 8.000.000.000,00 | 83.333.333,33 | 8.000.000.000,00 | 83.333.333,33 | 0,00 | 0,00 |
| kendaraan operasional | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | −1.250.000,00 |
| peralatan kantor | 0,00 | 0,00 | 12.500.000,00 | 600.000.000,00 | 412.500.000,00 | 0,00 | 0,00 |

Sewa: liabilitas 511.395.528,26 + 0,00 + bunga 5.113.955,28 − bayar 25.000.000,00 = 491.509.483,54; hak guna 491.695.900,90, penyusutan 22.349.813,68. Biaya dibayar di muka: 233.333.333,33 + 0,00 − 23.333.333,33 = 210.000.000,00.

### g. Beban pokok E5 dan E8 (K-29 sampai K-38, K-129 sampai K-138)
Biaya bersama: LANGSUNG 2.047.486.064,00; TIDAK_LANGSUNG 471.607.621,33; STAF_PABRIK 293.243.050,67; penyusutan operasi 765.405.369,23; masing-masing × 45% dan × 55%.

E5: faktor serap = min(1; 0,912688172 ÷ 0,72) = **1**.

| Pool E5 | Bagian dasar | Variabel | Tetap | Tetap terserap | Mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 212.223.429,60 | 53.055.857,40 | 159.167.572,20 | 159.167.572,20 | 0,00 |
| staf operasi | 131.959.372,80 | 0,00 | 131.959.372,80 | 131.959.372,80 | 0,00 |
| penyusutan aset operasi | 344.432.416,15 | 0,00 | 344.432.416,15 | 344.432.416,15 | 0,00 |
| listrik fasilitas | 55.662.588,30 | 27.831.294,15 | 27.831.294,15 | 27.831.294,15 | 32.558.606,45 |
| air dan utilitas | 35.421.647,10 | 14.168.658,84 | 21.252.988,26 | 21.252.988,26 | 25.770.766,34 |
| pemeliharaan peralatan | 30.361.411,80 | 9.108.423,54 | 21.252.988,26 | 21.252.988,26 | 10.852.868,82 |
| pemeliharaan bangunan | 40.481.882,40 | 0,00 | 40.481.882,40 | 40.481.882,40 | 0,00 |
| kebersihan dan keamanan | 65.783.058,90 | 13.156.611,78 | 52.626.447,12 | 52.626.447,12 | 0,00 |
| keselamatan dan mutu | 15.180.705,90 | 0,00 | 15.180.705,90 | 15.180.705,90 | 0,00 |
| asuransi operasi | 18.216.847,08 | 0,00 | 18.216.847,08 | 18.216.847,08 | 0,00 |

E8: faktor serap = min(1; 0,817059556 ÷ 0,80) = **1**.

| Pool E8 | Bagian dasar | Variabel | Tetap | Tetap terserap | Mengikuti kegiatan |
|---|---|---|---|---|---|
| upah tidak langsung | 259.384.191,73 | 51.876.838,35 | 207.507.353,39 | 207.507.353,39 | 0,00 |
| gaji staf penyelia | 161.283.677,87 | 0,00 | 161.283.677,87 | 161.283.677,87 | 0,00 |
| penyusutan peralatan layanan | 420.972.953,08 | 0,00 | 420.972.953,08 | 420.972.953,08 | 0,00 |
| pemeliharaan dan kalibrasi peralatan | 60.722.823,60 | 24.289.129,44 | 36.433.694,16 | 36.433.694,16 | 44.912.826,84 |
| kendaraan operasional | 18.216.847,08 | 9.108.423,54 | 9.108.423,54 | 9.108.423,54 | 13.648.735,86 |
| akreditasi dan lisensi layanan | 22.265.035,32 | 0,00 | 22.265.035,32 | 22.265.035,32 | 0,00 |
| utilitas operasi | 35.421.647,10 | 17.710.823,55 | 17.710.823,55 | 17.710.823,55 | 34.133.748,40 |
| asuransi operasi dan tanggung gugat | 25.301.176,50 | 0,00 | 25.301.176,50 | 25.301.176,50 | 0,00 |
| pelatihan dan sertifikasi personel | 12.144.564,72 | 0,00 | 12.144.564,72 | 12.144.564,72 | 0,00 |
| pemeliharaan fasilitas operasi | 15.180.705,90 | 0,00 | 15.180.705,90 | 15.180.705,90 | 0,00 |

| Kamar | Bahan | Upah langsung | Energi | Overhead | Beban pokok |
|---|---|---|---|---|---|
| kamar kelas standar | 295.512.153,36 | 346.779.223,50 | 46.722.974,21 | 389.908.557,82 | 1.078.922.908,89 |
| kamar kelas menengah | 162.119.327,52 | 226.088.008,38 | 34.417.453,53 | 261.994.079,05 | 684.618.868,47 |
| kamar kelas utama | 90.151.729,41 | 143.783.414,79 | 26.686.952,30 | 172.462.184,50 | 433.084.281,00 |
| ruang intensif | 53.739.574,58 | 204.718.082,13 | 59.531.138,19 | 194.540.780,27 | 512.529.575,17 |

Beban pokok E5 = kamar 2.709.155.633,53 + tindakan (99.974.000,00 + 6.287.514,41) + visite 0 + menganggur 0,00 = **2.815.417.147,94**.

| Lini | Bahan | Upah terserap | Jasa medis | Biaya lain | Overhead | Beban pokok |
|---|---|---|---|---|---|---|
| kunjungan rawat jalan | 0,00 | 267.626.453,25 | 668.227.762,47 | 0,00 | 180.316.538,19 | 1.116.170.753,91 |
| pemeriksaan laboratorium | 386.620.800,00 | 127.275.673,64 | 69.135.464,79 | 0,00 | 326.748.905,17 | 909.780.843,59 |
| pemeriksaan radiologi | 47.604.128,00 | 88.638.895,80 | 92.905.920,11 | 0,00 | 217.998.161,31 | 447.147.105,22 |
| tindakan operasi | 963.300.000,00 | 184.888.473,49 | 929.362.815,20 | 0,00 | 322.407.229,77 | 2.399.958.518,46 |
| resep farmasi | 831.312.770,09 | 106.537.134,37 | 0,00 | 0,00 | 76.118.099,55 | 1.013.968.004,01 |

Beban tenaga menganggur = 1.126.117.335,20 × (1 − 0,68817574) = 351.150.704,65. Beban pokok E8 = lini 5.887.025.225,19 + menganggur 0,00 + tenaga menganggur 351.150.704,65 = **6.238.175.929,84**.

Overhead tunai: E5 503.936.415,71; E8 2.041.580.073,87.

### h. Laba rugi
| Pos | Hitungan | Nilai |
|---|---|---|
| Pendapatan bersih | tabel c | 12.080.498.812,67 |
| Beban pokok penjualan | 2.815.417.147,94 + 6.238.175.929,84 | 9.053.593.077,78 |
| Laba kotor | pendapatan − beban pokok | 3.026.905.734,89 |
| Beban penjualan | komisi 71.272.862,92 + promosi 45.542.117,70 + listing 12.000.000,00 + SDM 71.439.264,00 + penyusutan 0,00 + kerugian piutang (29.569.075,86) + khusus 7.000.000,00 | 236.823.320,48 |
| Beban umum | tunai 93.108.329,52 + SDM 420.484.800,00 + penyusutan 12.500.000,00 + imbalan kerja 20.000.000,00 + amortisasi 23.333.333,33 + alokasi entitas 15.000.000,00 | 584.426.462,85 |
| Lain-lain | pelepasan (−1.250.000,00) + input 0,00 − provisi 0,00 | −1.250.000,00 |
| Laba usaha |  | 2.204.405.951,56 |
| Penyusutan total; EBITDA | aset tetap 755.555.555,56 + hak guna 22.349.813,68 | 777.905.369,23; 2.982.311.320,79 |
| Beban keuangan bersih | 40.800.000.000,00 × 10% ÷ 12 + 0,00 × 12% ÷ 12 + sewa 5.113.955,28 − bunga 2.500.000,00 | 342.613.955,28 |
| Laba sebelum pajak |  | 1.861.791.996,27 |
| Beban pajak kini | (3.050.666.241,21 + 45.000.000,00) × 22% = 681.046.573,07; dikurangi bulan lalu 268.152.333,89 | 412.894.239,18 |
| Beban pajak tangguhan | 32.000.000,00 − 31.000.000,00 | 1.000.000,00 |
| **Laba bersih** |  | **1.447.897.757,09** |
| Penghasilan komprehensif lain; laba komprehensif |  | −5.000.000,00; 1.442.897.757,09 |

### i. Modal kerja, pajak, neraca
Dasar PPN keluaran E8 (tagihan + uang muka diterima): pasien BPJS 2.677.870.207,37 + 0 = 2.677.870.207,37; asuransi swasta 2.304.478.172,81 + 0 = 2.304.478.172,81; perusahaan 1.384.273.018,43 + 0 = 1.384.273.018,43; pasien umum 1.326.750.000,00 + 0 = 1.326.750.000,00. Dikalikan porsi kena PPN nol.

PPN keluaran, masukan, setoran, dan saldonya nol. Dasar pembelian non-bahan = 93.108.329,52 + 503.936.415,71 + 2.041.580.073,87 + 45.542.117,70 + 12.000.000,00 + 7.000.000,00 = **2.703.166.936,80**.

| Aset modal kerja | Nilai |
|---|---|
| Piutang bruto | 12.129.038.859,35 |
| Cadangan | −150.345.183,89 |
| Persediaan E5; E8 | 231.042.695,31; 2.204.823.413,30 |
| Aset kontrak E5; E8 | 291.360.661,23; 2.847.808.387,10 |
| Biaya dibayar di muka | 210.000.000,00 |
| **Jumlah** | **17.763.728.832,39** |

| Liabilitas modal kerja | Hitungan | Nilai |
|---|---|---|
| Utang usaha | 2.685.267.535,86 × 35 ÷ 31 | 3.031.753.669,52 |
| Utang lain-lain | 2.703.166.936,80 × 25 ÷ 31 | 2.179.973.336,13 |
| Akrual | (93.108.329,52 + 503.936.415,71 + 2.041.580.073,87) × 6 ÷ 31 | 510.701.577,89 |
| Utang THR; bonus |  | 0,00; 586.740.000,00 |
| Utang gaji (kelima kelompok) |  | 351.202.712,77 |
| Utang BPJS |  | 82.141.848,77 |
| Imbalan kerja | 2.425.000.000,00 + 20.000.000,00 − 0,00 + 5.000.000,00 | 2.450.000.000,00 |
| Utang PPh (bertanda) | −211.847.666,11 + (412.894.239,18) − 450.000.000,00 − 300.000.000,00 | −548.953.426,93 |
| Provisi | 85.000.000,00 + 0,00 − 10.000.000,00 | 75.000.000,00 |
| Uang muka E5; deposit; liabilitas kontrak E8 |  | 100.000.000,00; 180.000.000,00; 0,00 |
| **Jumlah** |  | **8.998.559.718,15** |

| Neraca | Hitungan | Nilai |
|---|---|---|
| Jumlah aset | kas 2.000.000.000,00 + modal kerja 17.763.728.832,39 + aset tetap (154.600.000.000,00 − 63.808.333.333,00) + AdP 0,00 + hak guna 491.695.900,90 + pajak tangguhan 31.000.000,00 | **111.078.091.400,29** |
| Jumlah liabilitas | modal kerja 8.998.559.718,15 + pinjaman 40.200.000.000,00 + rekening koran 3.631.159.090,46 + sewa 491.509.483,54 | 53.321.228.292,15 |
| Ekuitas | modal 50.000.000.000,00 + saldo laba (8.813.965.351,05 + 1.447.897.757,09 − 2.500.000.000,00) + akumulasi OCI −5.000.000,00 | 57.756.863.108,14 |
| Liabilitas + ekuitas |  | **111.078.091.400,29** |

### j. Arus kas
| Pos | Hitungan | Nilai |
|---|---|---|
| Operasi | laba 1.447.897.757,09 + penyusutan 777.905.369,23 + pajak tangguhan (1.000.000,00) − laba pelepasan (−1.250.000,00) − kenaikan aset MK (2.638.106.130,17) + kenaikan liabilitas MK (−2.216.083.261,40) − pengukuran kembali 5.000.000,00 | −2.631.136.265,24 |
| Investasi | 260.000.000,00 − 0,00 | 260.000.000,00 |
| Pendanaan sebelum rekening koran | −600.000.000,00 − pokok sewa 19.886.044,72 − dividen 2.500.000.000,00 | −3.119.886.044,72 |
| Rekening koran | kas sebelumnya −1.631.159.090,46; minimum 2.000.000.000 | 3.631.159.090,46 |
| Pendanaan |  | 511.273.045,75 |
| Arus kas bersih |  | −1.859.863.219,49 |
| **Kas akhir** | 3.859.863.219,49 + arus kas bersih | **2.000.000.000,00** |

## 6. Ringkasan `kunci.csv` per pos

| Pos | Nama | Januari | Februari | Maret |
|---|---|---|---|---|
| `L1.13.PPH_YTD` | PPh badan tahun berjalan | 300.314.278 | 268.152.334 | 681.046.573 |
| `L1.13.PPH` | Beban PPh badan bulan ini | 300.314.278 | −32.161.944 | 412.894.239 |
| `L1.13.PAJAK_TANGGUHAN` | Beban (manfaat) pajak tangguhan | −2.000.000 | −2.000.000 | 1.000.000 |
| `L1.13.UTANG_PPH` | Utang (lebih bayar) PPh badan | 270.314.278 | −211.847.666 | −548.953.427 |
| `L1.13.PPH_FINAL` | Beban PPh final | 0 | 0 | 0 |
| `L1.13.SALDO_PPH_FINAL` | Utang (dibayar di muka) PPh final | 0 | 0 | 0 |
| `L1.13.PPN_KELUARAN` | PPN keluaran | 0 | 0 | 0 |
| `L1.13.DASAR_BELI_LAIN` | Pembelian non-bahan kena PPN | 2.427.979.011 | 2.047.338.413 | 2.703.166.937 |
| `L1.13.PPN_MASUKAN` | PPN masukan | 0 | 0 | 0 |
| `L1.13.SETOR_PPN` | Setoran PPN | 0 | 0 | 0 |
| `L1.13.SALDO_PPN` | Saldo PPN kurang (lebih) bayar | 0 | 0 | 0 |
| `L1.13.OCI_UKUR_ULANG` | OCI pengukuran kembali imbalan kerja | 0 | 0 | −5.000.000 |
| `L1.13.OCI_LINDUNG` | OCI lindung nilai arus kas | 0 | 0 | 0 |
| `L1.13.OCI` | Penghasilan komprehensif lain | 0 | 0 | −5.000.000 |
| `L1.13.AKUM_OCI` | Akumulasi penghasilan komprehensif lain | 0 | 0 | −5.000.000 |
| `L1.13.MODAL` | Modal disetor | 50.000.000.000 | 50.000.000.000 | 50.000.000.000 |
| `L1.13.SALDO_LABA` | Saldo laba | 8.940.994.062 | 8.813.965.351 | 7.761.863.108 |
| `L1.15.PENDAPATAN` | Pendapatan bersih | 10.626.269.340 | 8.087.898.470 | 12.080.498.813 |
| `L1.15.HPP` | Beban pokok penjualan | 8.140.951.673 | 7.157.517.609 | 9.053.593.078 |
| `L1.15.LABA_KOTOR` | Laba kotor | 2.485.317.667 | 930.380.861 | 3.026.905.735 |
| `L1.15.BEBAN_JUAL` | Beban penjualan | 194.611.433 | 169.108.279 | 236.823.320 |
| `L1.15.BEBAN_UMUM` | Beban umum dan administrasi | 568.141.333 | 583.963.237 | 584.426.463 |
| `L1.15.LAIN` | Pendapatan (beban) lain-lain | −25.000.000 | 4.000.000 | −1.250.000 |
| `L1.15.EBIT` | Laba usaha | 1.697.564.900 | 181.309.345 | 2.204.405.952 |
| `L1.15.PENY_TOTAL` | Penyusutan | 676.597.222 | 698.947.036 | 777.905.369 |
| `L1.15.EBITDA` | Laba usaha sebelum penyusutan (EBITDA) | 2.374.162.123 | 880.256.380 | 2.982.311.321 |
| `L1.15.KEUANGAN` | Beban keuangan bersih | 347.500.000 | 342.500.000 | 342.613.955 |
| `L1.15.LSP` | Laba sebelum pajak | 1.350.064.900 | −161.190.655 | 1.861.791.996 |
| `L1.15.LABA_BERSIH` | Laba bersih | 1.051.750.622 | −127.028.711 | 1.447.897.757 |
| `L1.15.LABA_KOMPREHENSIF` | Laba komprehensif | 1.051.750.622 | −127.028.711 | 1.442.897.757 |
| `L1.15.KAS` | Kas dan setara kas | 8.188.078.488 | 3.859.863.219 | 2.000.000.000 |
| `L1.15.MK_ASET` | Aset modal kerja | 15.014.951.065 | 15.125.622.702 | 17.763.728.832 |
| `L1.15.MK_LIAB` | Liabilitas modal kerja | 10.377.104.936 | 11.214.642.980 | 8.998.559.718 |
| `L1.15.TOTAL_ASET` | Jumlah aset | 110.718.098.998 | 111.340.003.859 | 111.078.091.400 |
| `L1.15.TOTAL_LIAB` | Jumlah liabilitas | 51.777.104.936 | 52.526.038.508 | 53.321.228.292 |
| `L1.15.EKUITAS` | Ekuitas | 58.940.994.062 | 58.813.965.351 | 57.756.863.108 |
| `L1.15.AK_OPERASI` | Arus kas operasi | 4.288.078.488 | 1.296.784.732 | −2.631.136.265 |
| `L1.15.AK_INVESTASI` | Arus kas investasi | −3.000.000.000 | −5.000.000.000 | 260.000.000 |
| `L1.15.AK_PENDANAAN_DASAR` | Arus kas pendanaan sebelum rekening koran | −600.000.000 | −625.000.000 | −3.119.886.045 |
| `L1.15.AK_PENDANAAN` | Arus kas pendanaan | −600.000.000 | −625.000.000 | 511.273.046 |
| `L1.15.ARUS_KAS_BERSIH` | Arus kas bersih | 688.078.488 | −4.328.215.268 | −1.859.863.219 |

## 7. Saldo akun TB (`AKUN:`; debit positif, kredit negatif; akun laba rugi kumulatif)

| Akun | Januari | Februari | Maret |
|---|---|---|---|
| `KAS` | 8.188.078.488 | 3.859.863.219 | 2.000.000.000 |
| `PIUTANG` | 10.403.091.965 | 9.889.909.567 | 12.129.038.859 |
| `CKPN` | −124.752.240 | −120.776.108 | −150.345.184 |
| `PREPAID` | 256.666.667 | 233.333.333 | 210.000.000 |
| `PPH25` | 450.000.000 | 900.000.000 | 1.350.000.000 |
| `ASET_TETAP` | 147.080.000.000 | 147.080.000.000 | 154.600.000.000 |
| `AKUM` | −62.594.930.555 | −63.271.527.777 | −63.808.333.333 |
| `ADP` | 3.000.000.000 | 8.000.000.000 | 0 |
| `ROU` | 0 | 514.045.715 | 491.695.901 |
| `UTANG_USAHA` | −2.619.692.653 | −3.714.312.616 | −3.031.753.670 |
| `UTANG_LAIN` | −1.958.047.589 | −1.827.980.726 | −2.179.973.336 |
| `UM_JUAL` | −140.000.000 | −120.000.000 | −100.000.000 |
| `AKRUAL` | −460.025.615 | −427.933.473 | −510.701.578 |
| `UTANG_THR` | −1.655.000.000 | −1.827.120.000 | 0 |
| `UTANG_GAJI` | −329.137.290 | −359.581.070 | −351.202.713 |
| `UTANG_BPJS` | −79.387.510 | −90.942.761 | −82.141.849 |
| `ASET_PAJAK_TANGGUHAN` | 30.000.000 | 32.000.000 | 31.000.000 |
| `UTANG_BONUS` | −190.500.000 | −388.620.000 | −586.740.000 |
| `LIAB_IMBALAN` | −2.420.000.000 | −2.425.000.000 | −2.450.000.000 |
| `UTANG_PPH` | −720.314.278 | −688.152.334 | −801.046.573 |
| `UTANG_BANK` | −41.400.000.000 | −40.800.000.000 | −43.831.159.090 |
| `LIAB_SEWA` | 0 | −511.395.528 | −491.509.484 |
| `PROVISI` | −85.000.000 | −85.000.000 | −75.000.000 |
| `MODAL` | −50.000.000.000 | −50.000.000.000 | −50.000.000.000 |
| `AKUM_OCI` | 0 | 0 | 5.000.000 |
| `SALDO_LABA` | −8.940.994.062 | −8.813.965.351 | −7.761.863.108 |
| `GAJI_POKOK` | 2.109.650.000 | 4.303.686.000 | 6.497.722.000 |
| `UPAH_HARIAN` | 441.164.000 | 764.195.488 | 1.291.980.512 |
| `THR` | 165.500.000 | 337.620.000 | 509.740.000 |
| `BONUS` | 190.500.000 | 388.620.000 | 586.740.000 |
| `BPJS_KES` | 77.680.000 | 157.699.200 | 237.718.400 |
| `BPJS_JHT` | 73.482.000 | 149.903.280 | 226.324.560 |
| `BPJS_JKK` | 10.724.400 | 21.877.776 | 33.031.152 |
| `BPJS_JKM` | 5.958.000 | 12.154.320 | 18.350.640 |
| `BPJS_JP` | 37.240.000 | 75.649.600 | 114.059.200 |
| `IMBALAN` | 20.000.000 | 40.000.000 | 60.000.000 |
| `KOMISI` | 61.912.593 | 108.867.200 | 180.140.063 |
| `PROMOSI` | 45.180.000 | 90.495.540 | 136.037.658 |
| `LISTING` | 0 | 0 | 12.000.000 |
| `CKPN_BEBAN` | 8.452.240 | 4.476.108 | 34.045.184 |
| `PENY` | 676.597.222 | 1.353.194.444 | 2.108.750.000 |
| `PENY_ROU` | 0 | 22.349.814 | 44.699.627 |
| `BUNGA_SEWA` | 0 | 0 | 5.113.955 |
| `BUNGA_BANK` | 350.000.000 | 695.000.000 | 1.035.000.000 |
| `PDPT_BUNGA` | −2.500.000 | −5.000.000 | −7.500.000 |
| `LABA_JUAL_ASET` | 0 | 0 | 1.250.000 |
| `LAIN_LAIN` | 0 | −4.000.000 | −4.000.000 |
| `PROVISI_BEBAN` | 25.000.000 | 25.000.000 | 25.000.000 |
| `PAJAK_KINI` | 300.314.278 | 268.152.334 | 681.046.573 |
| `PAJAK_TANGGUHAN` | −2.000.000 | −4.000.000 | −3.000.000 |
| `JASA_MANAJEMEN` | 15.000.000 | 30.000.000 | 45.000.000 |
| `AMORT_PREPAID` | 23.333.333 | 46.666.667 | 70.000.000 |
| `PENJUALAN` | −2.370.396.000 | −3.986.640.000 | −6.757.153.333 |
| `POTONGAN` | 282.891.080 | 500.380.960 | 825.669.547 |
| `KLAIM` | 142.630.580 | 241.836.730 | 407.651.164 |
| `PERS_BAHAN` | 135.777.290 | 254.040.857 | 231.042.695 |
| `HPP` | 590.284.000 | 995.382.000 | 1.696.878.785 |
| `IDLE` | 36.179.619 | 279.599.988 | 279.599.988 |
| `ENERGI` | 148.287.427 | 250.511.944 | 424.157.976 |
| `JUAL_KHUSUS` | 6.000.000 | 11.000.000 | 18.000.000 |
| `GA_UTIL_KANTOR` | 8.032.000 | 16.088.096 | 24.184.472 |
| `GA_KOMUNIKASI` | 6.024.000 | 12.066.072 | 18.138.354 |
| `GA_ATK` | 6.024.000 | 12.066.072 | 18.138.354 |
| `GA_PERJALANAN` | 4.016.000 | 8.044.048 | 12.092.236 |
| `GA_PROFESIONAL` | 35.140.000 | 70.385.420 | 105.807.067 |
| `GA_IZIN` | 8.032.000 | 16.088.096 | 24.184.472 |
| `GA_TI` | 25.100.000 | 50.275.300 | 75.576.477 |
| `K5_OPS_LISTRIK` | 82.993.050 | 157.425.737 | 245.646.932 |
| `K5_OPS_AIR` | 57.175.792 | 107.598.897 | 168.791.310 |
| `K5_OPS_PEML_ALAT` | 39.377.683 | 75.937.052 | 117.151.333 |
| `K5_OPS_PEML_BANG` | 40.160.000 | 80.440.480 | 120.922.362 |
| `K5_OPS_KEBERSIHAN` | 65.260.000 | 130.715.780 | 196.498.839 |
| `K5_OPS_MUTU` | 15.060.000 | 30.165.180 | 45.345.886 |
| `K5_OPS_ASURANSI` | 18.072.000 | 36.198.216 | 54.415.063 |
| `K5_PDPT_LAYANAN` | −1.083.028.000 | −1.823.468.000 | −3.081.094.000 |
| `K5_JAMINAN` | −170.000.000 | −160.000.000 | −180.000.000 |
| `K5_ASET_KONTRAK` | 249.526.268 | 189.680.568 | 291.360.661 |
| `K8_PDPT_JASA` | −7.929.700.000 | −14.239.750.000 | −23.147.500.000 |
| `K8_POT_SLA` | 331.333.000 | 593.472.500 | 957.760.000 |
| `K8_ASET_KONTRAK` | 2.557.450.839 | 2.252.542.286 | 2.847.808.387 |
| `K8_PERS_HABIS` | 1.537.190.277 | 2.426.892.199 | 2.204.823.413 |
| `K8_HPP` | 1.968.247.640 | 3.526.634.244 | 5.755.471.942 |
| `K8_BENCH` | 373.762.394 | 820.652.082 | 1.171.802.787 |
| `K8_SUBKON` | 1.550.612.231 | 2.785.584.580 | 4.545.216.543 |
| `K8_LAIN` | 0 | 15.000.000 | 15.000.000 |
| `K8_OVH_PEML_ALAT` | 99.502.424 | 191.170.827 | 296.806.477 |
| `K8_OVH_KENDARAAN` | 30.225.459 | 58.092.501 | 89.958.084 |
| `K8_OVH_LISENSI` | 22.088.000 | 44.242.264 | 66.507.299 |
| `K8_OVH_UTIL_OPS` | 63.408.945 | 121.152.697 | 190.708.093 |
| `K8_OVH_ASURANSI_OPS` | 25.100.000 | 50.275.300 | 75.576.477 |
| `K8_OVH_PELATIHAN` | 12.048.000 | 24.132.144 | 36.276.709 |
| `K8_OVH_PEML_FASILITAS` | 15.060.000 | 30.165.180 | 45.345.886 |

`HPP` hanya berisi pemakaian bahan bangsal (O.2, K-27), kumulatif. Pemeriksaan silang: saldo pembuka persediaan + pembelian sejak Januari − saldo akhir persediaan.

| Bulan | Pemakaian bulan itu | Pemeriksaan silang | `HPP` kumulatif |
|---|---|---|---|
| Januari | kamar 504.016.000,00 + tindakan 86.268.000,00 | 119.200.000,00 + 606.861.290,32 − 135.777.290,32 | 590.284.000,00 |
| Februari | kamar 345.696.000,00 + tindakan 59.402.000,00 | 119.200.000,00 + 1.130.222.857,14 − 254.040.857,14 | 995.382.000,00 |
| Maret | kamar 601.522.784,87 + tindakan 99.974.000,00 | 119.200.000,00 + 1.808.721.480,18 − 231.042.695,31 | 1.696.878.784,87 |

Jumlah semua akun laba rugi = − laba bersih kumulatif + `IDLE` + `K8_BENCH`. `KAPITALISASI_BUNGA` (akun baru, nol di ketiga bulan) tidak ditulis di `kunci.csv`.

Akun lain yang nol di ketiga bulan ditulis di `kunci.csv` tetapi tidak ditampilkan di sini.

## 8. Pemeriksaan sendiri

103 identitas persis nol dalam pecahan penuh: neraca, kas metode langsung lawan tidak langsung, mutasi rupiah tiap bahan, pool ditambah bagian mengikuti kegiatan = overhead + menganggur, SDM LANGSUNG habis terbagi, jam lini = jam peran, dan beban pokok = jumlah biaya menurut sifat. Kontrol TB (O.2) nol di ketiga bulan. 163 angka penanda yang tertulis di KEBIJAKAN dibandingkan sesudah hitungan jadi; yang berbeda: 0.
