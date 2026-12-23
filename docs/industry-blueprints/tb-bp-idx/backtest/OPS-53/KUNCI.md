# KUNCI OPS-53: jasa manajemen fasilitas terpadu (REKAAN)

Semua angka REKAAN. Dihitung tangan (skrip aritmetika penyusun, pecahan penuh) dari `KEBIJAKAN.md` OPS-53 dan `masukan/` apa adanya, tanpa melihat rumus registry atau hasil mesin. `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma = desimal, titik = pemisah ribuan. Singkatan lingkup: KB = kebersihan, KA = keamanan, ME = mekanikal elektrikal, TM = taman, PC = pest control, PT = pekerjaan tambahan. Singkatan lokasi: gedung = lokasi gedung perkantoran, pabrik = lokasi pabrik, kawasan = lokasi kawasan komersial.

## 1. Cerita bisnis

Perusahaan jasa fasilitas rekaan melayani tiga lokasi pelanggan dengan lima lingkup kontrak bertarif per m² per bulan dan pekerjaan tambahan per order. Tim lokasi 150 orang ditambah 7 pekerja harian. Januari: upah naik 6%, kawasan komersial membayar uang muka 300 juta yang habis diakui bulan itu, rekening koran dilunasi. Februari: luas kawasan komersial turun separuh sementara jumlah orang tetap, sehingga beban tenaga menganggur melonjak dan muncul beban kapasitas menganggur; bulan ini rugi, bonus dibayar, sewa gudang dimulai, peralatan baru siap pakai, modal disetor. Maret: luas pulih, 10 order ditolak, 5 order dikerjakan tanpa tagihan, uang muka pabrik 150 juta diterima dan habis diakui, THR dan dividen dibayar, kendaraan pemasaran dilepas dengan laba.

## 2. Angka masukan dalam bahasa biasa

### Kalender (K-05) dan indeks (K-07)
| Bulan | Hari kalender | Libur | Hari kerja | Inflasi | Indeks inflasi | Kenaikan upah | Indeks upah |
|---|---|---|---|---|---|---|---|
| Januari | 31 | 5 | 26 | 0,4% | 1,004 | 6% | 1,06 |
| Februari | 28 | 4 | 24 | 0,6% | 1,010024 | 0% | 1,06 |
| Maret | 31 | 5 | 26 | 0,5% | 1,01507412 | 0% | 1,06 |

### Peran (K-10)
| Peran | Orang bulanan | Harian | Jam per hari | Hari tidak hadir | Jam lembur Jan / Feb / Mar |
|---|---|---|---|---|---|
| petugas kebersihan | 84 | 5 | 8 | 1,5 | 300 / 0 / 500 |
| petugas keamanan | 28,5 | 2 | 12 | 1,5 | 400 / 200 / 450 |
| teknisi mekanikal elektrikal | 21 | 0 | 8 | 1 | 120 / 0 / 260 |
| petugas taman dan pest control | 16,5 | 0 | 8 | 1,5 | 60 / 0 / 80 |

### Lingkup (K-20, K-22, K-23, K-26, K-27, K-29)
| Lingkup | Jam operasi per hari | Produktivitas m² | Jam per order | Ulang | Mutu | Tunggu | Jam alat per satuan | Bahan kimia per satuan | Suku cadang per satuan | Subkon per satuan | Dinas per satuan | Dinas ditagihkan | Luas fasilitas m² |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| kebersihan | 8 | petugas kebersihan 1.250 | - | 2% | 3% | 0% | 0,004 | 0,012 | 0 | 0 | 0 | 0% | 120 |
| keamanan | 24 | petugas keamanan 12.000 | - | 0% | 2% | 0% | 0,001 | 0 | 0 | 0 | 0 | 0% | 40 |
| mekanikal elektrikal | 16 | teknisi mekanikal elektrikal 12.000 | - | 0% | 3% | 0% | 0,002 | 0 | 0,0025 | 300 | 0 | 0% | 90 |
| taman | 8 | petugas taman dan pest control 2.000 | - | 1% | 2% | 0% | 0,004 | 0 | 0,003 | 0 | 0 | 0% | 60 |
| pest control | 8 | petugas taman dan pest control 40.000 | - | 0% | 2% | 0% | 0,002 | 0,003 | 0 | 400 | 0 | 0% | 30 |
| pekerjaan tambahan | 0 | - | petugas kebersihan 4, teknisi mekanikal elektrikal 6 | 5% | 0% | 8% | 6,5 | 2 | 1,5 | 0 | 60.000 | 50% | 50 |

### Lokasi (K-18, K-19, K-90)
| Lokasi | Hari belum ditagih | Uang muka kontrak Jan / Feb / Mar | Aset kontrak awal | Liabilitas kontrak awal | Hari piutang | Cadangan | Kena PPN | Beban penjualan khusus | Piutang awal | Cadangan awal |
|---|---|---|---|---|---|---|---|---|---|---|
| lokasi gedung perkantoran | 10 | 0 / 0 / 0 | 220.000.000 | 0 | 45 | 1% | 100% | 0 / 0 / 0 | 1.500.000.000 | 15.000.000 |
| lokasi pabrik | 12 | 0 / 0 / 150.000.000 | 300.000.000 | 100.000.000 | 60 | 1% | 100% | 0 / 6.000.000 / 0 | 1.900.000.000 | 19.000.000 |
| lokasi kawasan komersial | 8 | 300.000.000 / 0 / 0 | 180.000.000 | 50.000.000 | 40 | 1,5% | 100% | 0 / 0 / 8.000.000 | 950.000.000 | 14.250.000 |

### Pool (K-29, K-29a, K-30)
| Pool | Dasar | Tarif Jan / Feb / Mar | Porsi variabel | Basis |
|---|---|---|---|---|
| upah tidak langsung | dihitung | - | 20% | jam orang |
| gaji staf penyelia | dihitung | - | 0% | jam orang |
| penyusutan peralatan layanan | dihitung | - | 0% | jam alat |
| pemeliharaan dan kalibrasi peralatan | 12.000.000 | 15.000 / 15.000 / 15.000 | 40% | jam alat |
| kendaraan operasional | 15.000.000 | 600 / 600 / 600 | 50% | jam orang |
| akreditasi dan lisensi layanan | 8.000.000 | - | 0% | unit dikerjakan |
| utilitas operasi | 10.000.000 | 9.000 / 9.000 / 9.500 | 50% | jam alat |
| asuransi operasi dan tanggung gugat | 18.000.000 | - | 0% | jam orang |
| pelatihan dan sertifikasi personel | 12.000.000 | - | 0% | jam orang |
| pemeliharaan fasilitas operasi | 6.000.000 | - | 0% | luas area |

### SDM (K-50..K-55)
| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Faktor THR | Faktor bonus |
|---|---|---|---|---|---|---|
| LANGSUNG | 150 | 5.000.000 | 600.000 | 10% | 1 | 0,5 |
| TIDAK_LANGSUNG | 8 | 5.500.000 | 500.000 | 5% | 1 | 0,5 |
| STAF_PABRIK | 6 | 9.000.000 | 1.000.000 | 0% | 1 | 1 |
| JUAL | 6 | 6.000.000 | 1.000.000 | 0% | 1 | 1 |
| UMUM | 10 | 10.000.000 | 2.000.000 | 0% | 1 | 1 |

Neraca pembuka 31 Des 2026: aset 10.750.500.000 = liabilitas 6.084.000.000 + modal 2.000.000.000 + saldo laba 2.666.500.000. Aset modal kerja pembuka 5.098.500.000; liabilitas modal kerja pembuka 2.784.000.000. Masukan lain (beban umum, aset register, sewa, pendanaan, pajak) tertulis langsung di langkah hitung yang memakainya.

## 3. Hitungan tangan Januari 2027 (31 hari, hari kerja 26, indeks inflasi 1,004, indeks upah 1,06)

### 3.1 Tenaga dan alat (K-10, K-11)
| Peran | Jam tersedia reguler = (orang + harian) × jam × hari hadir | Jam kapasitas = reguler + lembur | Jam pekerja harian |
|---|---|---|---|
| petugas kebersihan | (84 + 5) × 8 × (26 − 1,5) = 17.444 | 17.444 + 300 = 17.744 | 980 |
| petugas keamanan | (28,5 + 2) × 12 × (26 − 1,5) = 8.967 | 8.967 + 400 = 9.367 | 588 |
| teknisi mekanikal elektrikal | (21 + 0) × 8 × (26 − 1) = 4.200 | 4.200 + 120 = 4.320 | 0 |
| petugas taman dan pest control | (16,5 + 0) × 8 × (26 − 1,5) = 3.234 | 3.234 + 60 = 3.294 | 0 |

Jam alat tersedia (memo): mesin poles dan peralatan kebersihan 592,8; genset portabel dan peralatan teknik 574,08; kendaraan operasional lokasi 741.

### 3.2 Volume, tarif, pendapatan (K-12..K-16)
| Lingkup | Lokasi | Volume layanan | Ditolak | Ditagih | Tanpa tagihan | Tarif = dasar × (1 + markup) | Pendapatan kotor | Potongan KPI = jam kosong × potongan | Persen potongan | Neto |
|---|---|---|---|---|---|---|---|---|---|---|
| KB | gedung | 40.000 | 0 | 40.000 | 0 | 8.600 × 1,3 = 11.180 | 447.200.000,00 | 0 | 0% | 447.200.000,00 |
| KB | pabrik | 25.000 | 0 | 25.000 | 0 | 8.600 × 1,26 = 10.836 | 270.900.000,00 | 0 | 0% | 270.900.000,00 |
| KB | kawasan | 30.000 | 0 | 30.000 | 0 | 9.030 × 1,32 = 11.919,6 | 357.588.000,00 | 16 × 100.000 = 1.600.000 | 0,447442% | 355.988.000,00 |
| KA | gedung | 40.000 | 0 | 40.000 | 0 | 2.600 × 1,28 = 3.328 | 133.120.000,00 | 0 | 0% | 133.120.000,00 |
| KA | pabrik | 60.000 | 0 | 60.000 | 0 | 2.600 × 1,25 = 3.250 | 195.000.000,00 | 24 × 150.000 = 3.600.000 | 1,846154% | 191.400.000,00 |
| KA | kawasan | 50.000 | 0 | 50.000 | 0 | 2.730 × 1,3 = 3.549 | 177.450.000,00 | 0 | 0% | 177.450.000,00 |
| ME | gedung | 40.000 | 0 | 40.000 | 0 | 2.700 × 1,32 = 3.564 | 142.560.000,00 | 0 | 0% | 142.560.000,00 |
| ME | pabrik | 25.000 | 0 | 25.000 | 0 | 2.700 × 1,28 = 3.456 | 86.400.000,00 | 0 | 0% | 86.400.000,00 |
| ME | kawasan | 30.000 | 0 | 30.000 | 0 | 2.835 × 1,32 = 3.742,2 | 112.266.000,00 | 0 | 0% | 112.266.000,00 |
| TM | gedung | 5.000 | 0 | 5.000 | 0 | 5.400 × 1,3 = 7.020 | 35.100.000,00 | 0 | 0% | 35.100.000,00 |
| TM | pabrik | 8.000 | 0 | 8.000 | 0 | 5.400 × 1,25 = 6.750 | 54.000.000,00 | 0 | 0% | 54.000.000,00 |
| TM | kawasan | 12.000 | 0 | 12.000 | 0 | 5.670 × 1,3 = 7.371 | 88.452.000,00 | 0 | 0% | 88.452.000,00 |
| PC | gedung | 40.000 | 0 | 40.000 | 0 | 900 × 1,35 = 1.215 | 48.600.000,00 | 0 | 0% | 48.600.000,00 |
| PC | pabrik | 25.000 | 0 | 25.000 | 0 | 900 × 1,3 = 1.170 | 29.250.000,00 | 0 | 0% | 29.250.000,00 |
| PC | kawasan | 30.000 | 0 | 30.000 | 0 | 945 × 1,35 = 1.275,75 | 38.272.500,00 | 0 | 0% | 38.272.500,00 |
| PT | gedung | 25 | 0 | 25 | 2 | 1.300.000 × 1,4 = 1.820.000 | 45.500.000,00 | 0 | 0% | 45.500.000,00 |
| PT | pabrik | 30 | 0 | 30 | 0 | 1.300.000 × 1,35 = 1.755.000 | 52.650.000,00 | 0 | 0% | 52.650.000,00 |
| PT | kawasan | 20 | 0 | 20 | 1 | 1.365.000 × 1,4 = 1.911.000 | 38.220.000,00 | 0 | 0% | 38.220.000,00 |

| Lingkup | Ditagih | Tanpa tagihan | Dikerjakan | Biaya dinas | Penagihan ulang | Subkontraktor = unit × tarif × indeks | Biaya langsung lain |
|---|---|---|---|---|---|---|---|
| KB | 95.000 | 0 | 95.000 | 0 | 0 | 0 | 0 |
| KA | 150.000 | 0 | 150.000 | 0 | 0 | 0 | 0 |
| ME | 95.000 | 0 | 95.000 | 0 | 0 | 95.000 × 300 × 1,004 = 28.614.000,00 | 0 |
| TM | 25.000 | 0 | 25.000 | 0 | 0 | 0 | 0 |
| PC | 95.000 | 0 | 95.000 | 0 | 0 | 95.000 × 400 × 1,004 = 38.152.000,00 | 0 |
| PT | 75 | 3 | 78 | 78 × 60.000 × 1,004 = 4.698.720,00 | 4.698.720,00 × 50% × 75 ÷ 78 = 2.259.000,00 | 0 | 0 |

Pendapatan neto per lokasi: gedung 852.080.000,00; pabrik 684.600.000,00; kawasan 810.648.500,00. Penagihan ulang dinas 2.259.000,00. **Pendapatan bersih = 2.349.587.500,00**.

### 3.3 Aset kontrak, uang muka kontrak, dasar tagihan (K-19)
| Lokasi | Aset kontrak = neto × hari ÷ hari kalender | Liabilitas awal + uang muka | Diakui = min(itu; neto) | Liabilitas akhir | Dasar tagihan = neto − kenaikan aset kontrak − diakui | Dasar PPN = dasar tagihan + uang muka diterima |
|---|---|---|---|---|---|---|
| gedung | 852.080.000,00 × 10 ÷ 31 = 274.864.516,13 | 0,00 + 0 = 0,00 | 0,00 | 0,00 | 852.080.000,00 − (274.864.516,13 − 220.000.000,00) − 0,00 = 797.215.483,87 | 797.215.483,87 + 0 = 797.215.483,87 |
| pabrik | 684.600.000,00 × 12 ÷ 31 = 265.006.451,61 | 100.000.000,00 + 0 = 100.000.000,00 | 100.000.000,00 | 0,00 | 684.600.000,00 − (265.006.451,61 − 300.000.000,00) − 100.000.000,00 = 619.593.548,39 | 619.593.548,39 + 0 = 619.593.548,39 |
| kawasan | 810.648.500,00 × 8 ÷ 31 = 209.199.612,90 | 50.000.000,00 + 300.000.000 = 350.000.000,00 | 350.000.000,00 | 0,00 | 810.648.500,00 − (209.199.612,90 − 180.000.000,00) − 350.000.000,00 = 431.448.887,10 | 431.448.887,10 + 300.000.000 = 731.448.887,10 |

### 3.4 Jam orang dan jam alat (K-20..K-22)
Jam orang per satuan lingkup: KB × petugas kebersihan 8 × 26 ÷ 1.250 = 0,1664; KA × petugas keamanan 24 × 26 ÷ 12.000 = 0,052; ME × teknisi mekanikal elektrikal 16 × 26 ÷ 12.000 = 0,034666667; TM × petugas taman dan pest control 8 × 26 ÷ 2.000 = 0,104; PC × petugas taman dan pest control 8 × 26 ÷ 40.000 = 0,0052; PT × petugas kebersihan 4; PT × teknisi mekanikal elektrikal 6.

| Peran | Tertagih | Tanpa tagihan | Ulang | Mutu | Tunggu | Jam dibutuhkan | Utilisasi = dibutuhkan ÷ reguler |
|---|---|---|---|---|---|---|---|
| petugas kebersihan | 16.108,00 | 12,00 | 331,76 | 474,24 | 24,96 | 16.950,96 | 16.950,96 ÷ 17.444 = 0,971736 |
| petugas keamanan | 7.800,00 | 0,00 | 0,00 | 156,00 | 0,00 | 7.956,00 | 7.956,00 ÷ 8.967 = 0,887253 |
| teknisi mekanikal elektrikal | 3.743,33 | 18,00 | 23,40 | 98,80 | 37,44 | 3.920,97 | 3.920,97 ÷ 4.200 = 0,933565 |
| petugas taman dan pest control | 3.094,00 | 0,00 | 26,00 | 61,88 | 0,00 | 3.181,88 | 3.181,88 ÷ 3.234 = 0,983884 |

Peran penentu: **petugas taman dan pest control**, utilisasi 0,983883735. Porsi kapasitas orang terserap = min(1; 32.009,81 ÷ 34.725) = 0,921808879.

| Lingkup | Jam orang = unit × jam per satuan × (1 + ulang + mutu + tunggu) | Jam alat = unit × jam alat per satuan × (1 + ulang) |
|---|---|---|
| KB | 95.000 × 0,1664 × 1,05 = 16.598,40 | 95.000 × 0,004 × 1,02 = 387,60 |
| KA | 150.000 × 0,052 × 1,02 = 7.956,00 | 150.000 × 0,001 × 1 = 150,00 |
| ME | 95.000 × 0,034666667 × 1,03 = 3.392,13 | 95.000 × 0,002 × 1 = 190,00 |
| TM | 25.000 × 0,104 × 1,03 = 2.678,00 | 25.000 × 0,004 × 1,01 = 101,00 |
| PC | 95.000 × 0,0052 × 1,02 = 503,88 | 95.000 × 0,002 × 1 = 190,00 |
| PT | 78 × 10 × 1,13 = 881,40 | 78 × 6,5 × 1,05 = 532,35 |

Jumlah jam orang 32.009,81; jumlah jam alat 1.550,95; jumlah unit dikerjakan 460.078; jumlah luas fasilitas 390.

### 3.5 Material (K-23..K-25)
- **bahan kimia kebersihan**. Pemakaian = unit × per satuan × (1 + ulang) × (1 + 3%): KB 95.000 × 0,012 × 1,02 × 1,03 = 1.197,684; PC 95.000 × 0,003 × 1 × 1,03 = 293,55; PT 78 × 2 × 1,05 × 1,03 = 168,714; jumlah 1.659,948. Target stok = 1.361,763 × 20 ÷ 31 = 878,556774. Dibeli = max(0; 1.659,948 + 878,556774 − 900) = 1.638,504774; nilai pembelian × 26.000 = 42.601.124,13. Harga rata-rata = (22.950.000,00 + 42.601.124,13) ÷ (900 + 1.638,504774) = 25.822,730292. Nilai dipakai 42.864.389,50; saldo akhir 22.686.734,63.
- **material dan suku cadang**. Pemakaian = unit × per satuan × (1 + ulang) × (1 + 2%): ME 95.000 × 0,0025 × 1 × 1,02 = 242,25; TM 25.000 × 0,003 × 1,01 × 1,02 = 77,265; PT 78 × 1,5 × 1,05 × 1,02 = 125,307; jumlah 444,822. Target stok = 341,4399 × 45 ÷ 31 = 495,638565. Dibeli = max(0; 444,822 + 495,638565 − 350) = 590,460565; nilai pembelian × 150.000 = 88.569.084,68. Harga rata-rata = (51.800.000,00 + 88.569.084,68) ÷ (350 + 590,460565) = 149.255,683836. Nilai dipakai 66.392.211,80; saldo akhir 73.976.872,88.

### 3.6 SDM per kelompok (K-50..K-58)
Upah harian (K-52) = jam pekerja harian 1.568 × 28.000 × 1,06 = 46.538.240,00.

| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | Upah harian | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = (gaji + harian) × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.936.000 | 150 × 5.936.000 × 1,1 = 979.440.000 | 46.538.240,00 | 74.200.000,00 | 37.100.000,00 | 35.616.000 + 32.944.800 + 4.808.160 + 2.671.200 + 17.808.000 = 93.848.160 | 1.231.126.400,00 | 1.025.978.240,00 × 5 ÷ 31 = 165.480.361,29 | 93.848.160 × 10 ÷ 31 = 30.273.600,00 |
| TIDAK_LANGSUNG | 6.360.000 | 8 × 6.360.000 × 1,05 = 53.424.000 | 0,00 | 4.240.000,00 | 2.120.000,00 | 2.035.200 + 1.882.560 + 274.752 + 152.640 + 1.017.600 = 5.362.752 | 65.146.752,00 | 53.424.000,00 × 5 ÷ 31 = 8.616.774,19 | 5.362.752 × 10 ÷ 31 = 1.729.920,00 |
| STAF_PABRIK | 10.600.000 | 6 × 10.600.000 × 1 = 63.600.000 | 0,00 | 5.300.000,00 | 5.300.000,00 | 2.544.000 + 2.353.200 + 343.440 + 190.800 + 1.200.000 = 6.631.440 | 80.831.440,00 | 63.600.000,00 × 5 ÷ 31 = 10.258.064,52 | 6.631.440 × 10 ÷ 31 = 2.139.174,19 |
| JUAL | 7.420.000 | 6 × 7.420.000 × 1 = 44.520.000 | 0,00 | 3.710.000,00 | 3.710.000,00 | 1.780.800 + 1.647.240 + 240.408 + 133.560 + 890.400 = 4.692.408 | 56.632.408,00 | 44.520.000,00 × 5 ÷ 31 = 7.180.645,16 | 4.692.408 × 10 ÷ 31 = 1.513.680,00 |
| UMUM | 12.720.000 | 10 × 12.720.000 × 1 = 127.200.000 | 0,00 | 10.600.000,00 | 10.600.000,00 | 4.800.000 + 4.706.400 + 686.880 + 381.600 + 2.000.000 = 12.574.880 | 160.974.880,00 | 127.200.000,00 × 5 ÷ 31 = 20.516.129,03 | 12.574.880 × 10 ÷ 31 = 4.056.412,90 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 720.000.000,00 | 74.200.000,00 | 0,00 | 794.200.000,00 | 400.000.000,00 | 37.100.000,00 | 0,00 | 437.100.000,00 |
| TIDAK_LANGSUNG | 36.000.000,00 | 4.240.000,00 | 0,00 | 40.240.000,00 | 20.000.000,00 | 2.120.000,00 | 0,00 | 22.120.000,00 |
| STAF_PABRIK | 45.000.000,00 | 5.300.000,00 | 0,00 | 50.300.000,00 | 50.000.000,00 | 5.300.000,00 | 0,00 | 55.300.000,00 |
| JUAL | 31.500.000,00 | 3.710.000,00 | 0,00 | 35.210.000,00 | 35.000.000,00 | 3.710.000,00 | 0,00 | 38.710.000,00 |
| UMUM | 90.000.000,00 | 10.600.000,00 | 0,00 | 100.600.000,00 | 100.000.000,00 | 10.600.000,00 | 0,00 | 110.600.000,00 |

### 3.7 Aset pengembangan (K-28)
Dikapitalisasi = (SDM TIDAK_LANGSUNG 65.146.752,00 + STAF_PABRIK 80.831.440,00) × 1 × 5% = 7.298.909,60. Amortisasi = 7.298.909,60 ÷ 36 = 202.747,49 (saldo pembuka tidak diamortisasi). Saldo akhir = 60.000.000,00 + 7.298.909,60 − 202.747,49 = 67.096.162,11.

### 3.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan = (harga − nilai sisa) ÷ umur | Dilepas (harga / akumulasi) | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| peralatan layanan lama | 4.800.000.000 | 2.400.000.000,00 | 0 | 0 | (4.800.000.000 − 0) ÷ 96 = 50.000.000,00 | - | 0 | 4.800.000.000 | 2.450.000.000,00 | 0 |
| kendaraan operasi | 660.000.000 | 240.000.000,00 | 0 | 0 | (660.000.000 − 60.000.000) ÷ 60 = 10.000.000,00 | - | 0 | 660.000.000 | 250.000.000,00 | 0 |
| peralatan layanan baru | 0 | 0,00 | 300.000.000 | 0 | 0 | - | 0 | 0 | 0,00 | 300.000.000 |
| kendaraan pemasaran | 240.000.000 | 96.000.000,00 | 0 | 0 | (240.000.000 − 48.000.000) ÷ 96 = 2.000.000,00 | - | 0 | 240.000.000 | 98.000.000,00 | 0 |
| peralatan kantor | 36.000.000 | 18.000.000,00 | 0 | 0 | (36.000.000 − 0) ÷ 36 = 1.000.000,00 | - | 0 | 36.000.000 | 19.000.000,00 | 0 |

Sewa belum mulai: aset hak guna dan liabilitas sewa nol.

Biaya dibayar di muka: amortisasi saldo pembuka = min(9.000.000 ÷ 3; sisa 9.000.000) = 3.000.000; amortisasi pembayaran baru = 3.000.000; saldo akhir = 9.000.000 + 36.000.000 − 6.000.000 = 39.000.000.

Penyusutan per tujuan: PABRIK 60.000.000,00 (ke pool 3), JUAL 2.000.000,00, UMUM 1.000.000,00.

### 3.9 Pool, faktor serap, alokasi, upah langsung, beban pokok (K-29..K-37)
Pool 1 = SDM TIDAK_LANGSUNG 65.146.752,00 × (1 − 5%) = 61.889.414,40; pool 2 = SDM STAF_PABRIK 80.831.440,00 × (1 − 5%) = 76.789.868,00; pool 3 = penyusutan PABRIK 60.000.000,00; pool 4–10 = dasar × 1,004.

Bagian mengikuti kegiatan (K-29a): pemeliharaan dan kalibrasi peralatan 15.000 × 1.550,95 × 1,004 = 23.357.307,00; kendaraan operasional 600 × 32.009,81 × 1,004 = 19.282.711,55; utilitas operasi 9.000 × 1.550,95 × 1,004 = 14.014.384,20; jumlah 56.654.402,75.

Faktor serap (K-31) = min(1; 0,983883735 ÷ 0,9) = 1.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | KB | KA | ME | TM | PC | PT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| upah tidak langsung | 61.889.414,40 | 12.377.882,88 | 49.511.531,52 | 49.511.531,52 | 0,00 | 32.092.197,64 | 15.382.538,34 | 6.558.524,52 | 5.177.782,51 | 974.227,43 | 1.704.143,95 |
| gaji staf penyelia | 76.789.868,00 | 0,00 | 76.789.868,00 | 76.789.868,00 | 0,00 | 39.818.693,47 | 19.086.027,88 | 8.137.550,45 | 6.424.381,93 | 1.208.781,77 | 2.114.432,50 |
| penyusutan peralatan layanan | 60.000.000,00 | 0,00 | 60.000.000,00 | 60.000.000,00 | 0,00 | 14.994.680,68 | 5.802.895,00 | 7.350.333,67 | 3.907.282,63 | 7.350.333,67 | 20.594.474,35 |
| pemeliharaan dan kalibrasi peralatan | 12.048.000,00 | 4.819.200,00 | 7.228.800,00 | 7.228.800,00 | 0,00 | 3.010.931,88 | 1.165.221,32 | 1.475.947,00 | 784.582,35 | 1.475.947,00 | 4.135.370,45 |
| kendaraan operasional | 15.060.000,00 | 7.530.000,00 | 7.530.000,00 | 7.530.000,00 | 0,00 | 7.809.227,17 | 3.743.144,60 | 1.595.933,33 | 1.259.947,37 | 237.065,82 | 414.681,71 |
| akreditasi dan lisensi layanan | 8.032.000,00 | 0,00 | 8.032.000,00 | 8.032.000,00 | 0,00 | 1.658.501,38 | 2.618.686,40 | 1.658.501,38 | 436.447,73 | 1.658.501,38 | 1.361,72 |
| utilitas operasi | 10.040.000,00 | 5.020.000,00 | 5.020.000,00 | 5.020.000,00 | 0,00 | 2.509.109,90 | 971.017,76 | 1.229.955,83 | 653.818,63 | 1.229.955,83 | 3.446.142,04 |
| asuransi operasi dan tanggung gugat | 18.072.000,00 | 0,00 | 18.072.000,00 | 18.072.000,00 | 0,00 | 9.371.072,60 | 4.491.773,52 | 1.915.120,00 | 1.511.936,84 | 284.478,99 | 497.618,05 |
| pelatihan dan sertifikasi personel | 12.048.000,00 | 0,00 | 12.048.000,00 | 12.048.000,00 | 0,00 | 6.247.381,74 | 2.994.515,68 | 1.276.746,66 | 1.007.957,89 | 189.652,66 | 331.745,36 |
| pemeliharaan fasilitas operasi | 6.024.000,00 | 0,00 | 6.024.000,00 | 6.024.000,00 | 0,00 | 1.853.538,46 | 617.846,15 | 1.390.153,85 | 926.769,23 | 463.384,62 | 772.307,69 |
| **Jumlah** | 280.003.282,40 | 29.747.082,88 | 250.256.199,52 | 250.256.199,52 | 0,00 | 119.365.334,93 | 56.873.666,66 | 32.588.766,69 | 22.090.907,12 | 15.072.329,17 | 34.012.277,83 |

Porsi basis per lingkup (urutan KB / KA / ME / TM / PC / PT): jam orang 51,854098% / 24,854878% / 10,597167% / 8,366184% / 1,574142% / 2,753531%; jam alat 24,991134% / 9,671492% / 12,250556% / 6,512138% / 12,250556% / 34,324124%; unit dikerjakan 20,648673% / 32,603167% / 20,648673% / 5,433861% / 20,648673% / 0,016954%; luas 30,769231% / 10,25641% / 23,076923% / 15,384615% / 7,692308% / 12,820513%. **Beban kapasitas menganggur = 0,00**.

Upah langsung (K-33): SDM LANGSUNG 1.231.126.400,00 × terserap 0,921808879 = 1.134.863.247,05 dibagi menurut jam orang; **beban tenaga menganggur** = 1.231.126.400,00 × (1 − 0,921808879) = **96.263.152,95**.

| Lingkup | Bahan | Upah langsung | Dinas | Subkon + lain | Overhead alokasi | Overhead mengikuti kegiatan | Beban pokok per lingkup |
|---|---|---|---|---|---|---|---|
| KB | 30.927.470,91 | 588.473.101,16 | 0,00 | 0,00 | 119.365.334,93 | 19.338.485,76 | 758.104.392,75 |
| KA | 0,00 | 282.068.873,68 | 0,00 | 0,00 | 56.873.666,66 | 8.407.094,40 | 347.349.634,74 |
| ME | 36.157.189,41 | 120.263.352,02 | 0,00 | 28.614.000,00 | 32.588.766,69 | 6.621.661,12 | 224.244.969,24 |
| TM | 11.532.240,41 | 94.944.751,60 | 0,00 | 0,00 | 22.090.907,12 | 4.046.923,20 | 132.614.822,33 |
| PC | 7.580.262,48 | 17.864.362,00 | 0,00 | 38.152.000,00 | 15.072.329,17 | 4.881.777,31 | 83.550.730,96 |
| PT | 23.059.438,09 | 31.248.806,59 | 4.698.720,00 | 0,00 | 34.012.277,83 | 13.358.460,96 | 106.377.703,47 |

**Beban pokok penjualan = 758.104.392,75 + 347.349.634,74 + 224.244.969,24 + 132.614.822,33 + 83.550.730,96 + 106.377.703,47 + kapasitas menganggur 0,00 + tenaga menganggur 96.263.152,95 + amortisasi pengembangan 202.747,49 = 1.748.708.153,94**.

### 3.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)
- Pengiriman (K-40) = 165.025 × 0 + 143.030 × 0 + 152.020 × 0 = 0,00; komisi (K-41) = 852.080.000,00 × 0% + 684.600.000,00 × 0% + 810.648.500,00 × 0% = 0,00; promosi = 20.000.000 × 1,004 = 20.080.000,00; listing 0; beban penjualan khusus engine 0.
- Piutang (K-90) per lokasi = dasar tagihan × (1 + porsi kena PPN × PPN) × hari piutang ÷ hari kalender: lokasi gedung perkantoran 797.215.483,87 × (1 + 100% × 11%) × 45 ÷ 31 = 1.284.545.594,17; lokasi pabrik 619.593.548,39 × (1 + 100% × 11%) × 60 ÷ 31 = 1.331.126.784,60; lokasi kawasan komersial 431.448.887,10 × (1 + 100% × 11%) × 40 ÷ 31 = 617.946.147,97. Cadangan akhir 35.425.916,01 − awal 48.250.000,00 = beban kerugian piutang -12.824.083,99.
- **Beban penjualan** = 0,00 + 0,00 + 20.080.000,00 + 0 + SDM JUAL 56.632.408,00 + penyusutan JUAL 2.000.000,00 + kerugian piutang -12.824.083,99 + khusus engine 0 = **65.888.324,01**.
- Beban umum tunai = jumlah dasar 57.500.000 × 1,004 = 57.730.000,00. **Beban umum** = 57.730.000,00 + SDM UMUM 160.974.880,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 9.000.000 + amortisasi dibayar di muka 6.000.000 + biaya bersama 5.000.000 = **239.704.880,00**.
- **Lain-lain** = laba pelepasan register 0,00 + lain-lain 0 − provisi 2.000.000 = **-2.000.000,00**.
- **Laba usaha** = 2.349.587.500,00 − 1.748.708.153,94 − 65.888.324,01 − 239.704.880,00 + -2.000.000,00 = **293.286.142,05**.
- Penyusutan total (K-101) = register 63.000.000,00 + hak guna 0,00 + amortisasi pengembangan 202.747,49 = 63.202.747,49; EBITDA = 356.488.889,54.
- Beban keuangan = bunga kredit investasi 3.000.000.000 × 10% ÷ 12 = 25.000.000,00 + bunga rekening koran 300.000.000,00 × 12% ÷ 12 = 3.000.000,00 + bunga sewa 0,00 − pendapatan bunga 1.000.000 = **27.000.000,00**.
- **Laba sebelum pajak** = 293.286.142,05 − 27.000.000,00 = **266.286.142,05**.
- PPh (K-83): penghasilan kena pajak kumulatif = 266.286.142,05 + koreksi 4.000.000 − rugi fiskal awal 50.000.000 = 220.286.142,05; PPh tahun berjalan = max(0; itu) × 22% = 48.462.951,25; beban pajak kini = 48.462.951,25 − 0,00 = **48.462.951,25**.
- Pajak tangguhan (K-85): beban = 10.000.000 − 8.000.000 = 2.000.000.
- **Laba bersih** = 266.286.142,05 − 48.462.951,25 − 2.000.000 = **215.823.190,80**. Penghasilan komprehensif lain 0; laba komprehensif 215.823.190,80.

### 3.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran = (797.215.483,87 × 100% + 619.593.548,39 × 100% + 731.448.887,10 × 100% + penagihan ulang dinas 2.259.000,00) × 11% = 236.556.861,13.
- Overhead tunai engine (K-66) = pool 4–10 termasuk bagian bertarif 137.978.402,75 + dinas 4.698.720,00 + subkontraktor 66.766.000,00 + biaya lain 0 = 209.443.122,75.
- Dasar pembelian non-bahan = beban umum tunai 57.730.000,00 + overhead tunai engine 209.443.122,75 + pengiriman 0,00 + promosi 20.080.000,00 + listing 0 + khusus engine 0 = 287.253.122,75.
- PPN masukan = (bahan 131.170.208,81 + non-bahan 287.253.122,75 + capex register 300.000.000) × 11% × 90% = 71.123.909,82. Kapitalisasi pengembangan tidak masuk dasar.
- Setoran = saldo kurang bayar bulan lalu = 120.000.000,00. **Saldo PPN** = 120.000.000,00 + 236.556.861,13 − 71.123.909,82 − 120.000.000,00 = **165.432.951,30**.
- **Utang PPh** = 25.000.000,00 + 48.462.951,25 − PPh 25 40.000.000 − PPh 29 0 = **33.462.951,25**.

### 3.12 Modal kerja (K-90..K-96)
- Utang usaha bahan = 131.170.208,81 × (1 + 11% × 90%) × 30 ÷ 31 = 139.505.864,01. Utang lain-lain = 287.253.122,75 × 1,099 × 20 ÷ 31 = 203.671.730,26. Akrual = (57.730.000,00 + 209.443.122,75) × 5 ÷ 31 = 43.092.439,15.
- Uang muka dinas = 4.698.720,00 × 5 ÷ 31 = 757.858,06. Liabilitas imbalan kerja = 300.000.000 + 9.000.000 − 0 + 0 = 309.000.000. Provisi = 15.000.000 + 2.000.000 − 0 = 17.000.000.
- **Aset modal kerja** = piutang 3.233.618.526,74 − cadangan 35.425.916,01 + persediaan 96.663.607,51 + aset kontrak 749.070.580,65 + uang muka dinas 757.858,06 + uang muka pemasok 15.000.000 + dibayar di muka 39.000.000 = **4.098.684.656,95**.
- **Liabilitas modal kerja** = utang bahan 139.505.864,01 + utang lain 203.671.730,26 + akrual 43.092.439,15 + THR 1.020.550.000,00 + gaji 212.051.974,19 + BPJS 39.712.787,10 + bonus 663.830.000,00 + imbalan kerja 309.000.000 + utang PPh 33.462.951,25 + saldo PPN 165.432.951,30 + provisi 17.000.000 + liabilitas kontrak 0,00 = **2.847.310.697,27**.

### 3.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 215.823.190,80 + penyusutan 63.202.747,49 + beban pajak tangguhan 2.000.000 − laba pelepasan 0,00 − kenaikan aset modal kerja (4.098.684.656,95 − 5.098.500.000,00) + kenaikan liabilitas modal kerja (2.847.310.697,27 − 2.784.000.000,00) − pengukuran kembali nonkas 0 = **1.344.151.978,61**.
- **Investasi** = hasil pelepasan 0 − capex 300.000.000 − kapitalisasi pengembangan 7.298.909,60 = **-307.298.909,60**.
- **Pendanaan sebelum rekening koran** = pencairan 0 − angsuran 50.000.000 − pokok sewa 0,00 + setoran modal 0 − dividen 0 = **-50.000.000,00**.
- Kas sebelum rekening koran = 2.600.000.000,00 + 1.344.151.978,61 + -307.298.909,60 + -50.000.000,00 = 3.586.853.069,01; di atas kas minimum 1.000.000.000: kelebihan 2.586.853.069,01, saldo rekening koran 300.000.000,00; dilunasi 300.000.000,00. Saldo rekening koran akhir 0,00.
- **Pendanaan** = -350.000.000,00; arus kas bersih = 686.853.069,01; **kas akhir = 3.286.853.069,01**. Uji kas metode langsung: penerimaan 3.504.455.253,74 − pengeluaran 2.817.602.184,73 memberi kas akhir 3.286.853.069,01 (selisih 0,00).

### 3.14 Neraca (K-102)
- **Jumlah aset** = kas 3.286.853.069,01 + aset modal kerja 4.098.684.656,95 + aset tetap register (5.736.000.000 − 2.817.000.000,00) + AdP 300.000.000 + hak guna 0,00 + aset pengembangan 67.096.162,11 + pajak tangguhan 8.000.000 = **10.679.633.888,07**.
- **Jumlah liabilitas** = liabilitas modal kerja 2.847.310.697,27 + kredit investasi 2.950.000.000 + rekening koran 0,00 + liabilitas sewa 0,00 = **5.797.310.697,27**.
- **Ekuitas** = modal 2.000.000.000 + saldo laba (2.666.500.000,00 + 215.823.190,80 − 0 = 2.882.323.190,80) + akumulasi OCI 0 = **4.882.323.190,80**. Aset − liabilitas − ekuitas = 0,00.

## 4. Hitungan tangan Februari 2027 (28 hari, hari kerja 24, indeks inflasi 1,010024, indeks upah 1,06)

### 4.1 Tenaga dan alat (K-10, K-11)
| Peran | Jam tersedia reguler = (orang + harian) × jam × hari hadir | Jam kapasitas = reguler + lembur | Jam pekerja harian |
|---|---|---|---|
| petugas kebersihan | (84 + 5) × 8 × (24 − 1,5) = 16.020 | 16.020 + 0 = 16.020 | 900 |
| petugas keamanan | (28,5 + 2) × 12 × (24 − 1,5) = 8.235 | 8.235 + 200 = 8.435 | 540 |
| teknisi mekanikal elektrikal | (21 + 0) × 8 × (24 − 1) = 3.864 | 3.864 + 0 = 3.864 | 0 |
| petugas taman dan pest control | (16,5 + 0) × 8 × (24 − 1,5) = 2.970 | 2.970 + 0 = 2.970 | 0 |

Jam alat tersedia (memo): mesin poles dan peralatan kebersihan 547,2; genset portabel dan peralatan teknik 529,92; kendaraan operasional lokasi 684.

### 4.2 Volume, tarif, pendapatan (K-12..K-16)
| Lingkup | Lokasi | Volume layanan | Ditolak | Ditagih | Tanpa tagihan | Tarif = dasar × (1 + markup) | Pendapatan kotor | Potongan KPI = jam kosong × potongan | Persen potongan | Neto |
|---|---|---|---|---|---|---|---|---|---|---|
| KB | gedung | 40.000 | 0 | 40.000 | 0 | 8.600 × 1,3 = 11.180 | 447.200.000,00 | 0 | 0% | 447.200.000,00 |
| KB | pabrik | 25.000 | 0 | 25.000 | 0 | 8.600 × 1,26 = 10.836 | 270.900.000,00 | 0 | 0% | 270.900.000,00 |
| KB | kawasan | 15.000 | 0 | 15.000 | 0 | 9.030 × 1,32 = 11.919,6 | 178.794.000,00 | 0 | 0% | 178.794.000,00 |
| KA | gedung | 40.000 | 0 | 40.000 | 0 | 2.600 × 1,28 = 3.328 | 133.120.000,00 | 0 | 0% | 133.120.000,00 |
| KA | pabrik | 60.000 | 0 | 60.000 | 0 | 2.600 × 1,25 = 3.250 | 195.000.000,00 | 36 × 150.000 = 5.400.000 | 2,769231% | 189.600.000,00 |
| KA | kawasan | 25.000 | 0 | 25.000 | 0 | 2.730 × 1,3 = 3.549 | 88.725.000,00 | 0 | 0% | 88.725.000,00 |
| ME | gedung | 40.000 | 0 | 40.000 | 0 | 2.700 × 1,32 = 3.564 | 142.560.000,00 | 0 | 0% | 142.560.000,00 |
| ME | pabrik | 25.000 | 0 | 25.000 | 0 | 2.700 × 1,28 = 3.456 | 86.400.000,00 | 0 | 0% | 86.400.000,00 |
| ME | kawasan | 15.000 | 0 | 15.000 | 0 | 2.835 × 1,32 = 3.742,2 | 56.133.000,00 | 0 | 0% | 56.133.000,00 |
| TM | gedung | 5.000 | 0 | 5.000 | 0 | 5.400 × 1,3 = 7.020 | 35.100.000,00 | 0 | 0% | 35.100.000,00 |
| TM | pabrik | 8.000 | 0 | 8.000 | 0 | 5.400 × 1,25 = 6.750 | 54.000.000,00 | 0 | 0% | 54.000.000,00 |
| TM | kawasan | 6.000 | 0 | 6.000 | 0 | 5.670 × 1,3 = 7.371 | 44.226.000,00 | 0 | 0% | 44.226.000,00 |
| PC | gedung | 40.000 | 0 | 40.000 | 0 | 900 × 1,35 = 1.215 | 48.600.000,00 | 0 | 0% | 48.600.000,00 |
| PC | pabrik | 25.000 | 0 | 25.000 | 0 | 900 × 1,3 = 1.170 | 29.250.000,00 | 0 | 0% | 29.250.000,00 |
| PC | kawasan | 15.000 | 0 | 15.000 | 0 | 945 × 1,35 = 1.275,75 | 19.136.250,00 | 0 | 0% | 19.136.250,00 |
| PT | gedung | 18 | 0 | 18 | 1 | 1.300.000 × 1,4 = 1.820.000 | 32.760.000,00 | 0 | 0% | 32.760.000,00 |
| PT | pabrik | 22 | 0 | 22 | 0 | 1.300.000 × 1,35 = 1.755.000 | 38.610.000,00 | 0 | 0% | 38.610.000,00 |
| PT | kawasan | 8 | 0 | 8 | 0 | 1.365.000 × 1,4 = 1.911.000 | 15.288.000,00 | 0 | 0% | 15.288.000,00 |

| Lingkup | Ditagih | Tanpa tagihan | Dikerjakan | Biaya dinas | Penagihan ulang | Subkontraktor = unit × tarif × indeks | Biaya langsung lain |
|---|---|---|---|---|---|---|---|
| KB | 80.000 | 0 | 80.000 | 0 | 0 | 0 | 0 |
| KA | 125.000 | 0 | 125.000 | 0 | 0 | 0 | 0 |
| ME | 80.000 | 0 | 80.000 | 0 | 0 | 80.000 × 300 × 1,010024 = 24.240.576,00 | 15.000.000 |
| TM | 19.000 | 0 | 19.000 | 0 | 0 | 0 | 0 |
| PC | 80.000 | 0 | 80.000 | 0 | 0 | 80.000 × 400 × 1,010024 = 32.320.768,00 | 0 |
| PT | 48 | 1 | 49 | 49 × 60.000 × 1,010024 = 2.969.470,56 | 2.969.470,56 × 50% × 48 ÷ 49 = 1.454.434,56 | 0 | 0 |

Pendapatan neto per lokasi: gedung 839.340.000,00; pabrik 668.760.000,00; kawasan 402.302.250,00. Penagihan ulang dinas 1.454.434,56. **Pendapatan bersih = 1.911.856.684,56**.

### 4.3 Aset kontrak, uang muka kontrak, dasar tagihan (K-19)
| Lokasi | Aset kontrak = neto × hari ÷ hari kalender | Liabilitas awal + uang muka | Diakui = min(itu; neto) | Liabilitas akhir | Dasar tagihan = neto − kenaikan aset kontrak − diakui | Dasar PPN = dasar tagihan + uang muka diterima |
|---|---|---|---|---|---|---|
| gedung | 839.340.000,00 × 10 ÷ 28 = 299.764.285,71 | 0,00 + 0 = 0,00 | 0,00 | 0,00 | 839.340.000,00 − (299.764.285,71 − 274.864.516,13) − 0,00 = 814.440.230,41 | 814.440.230,41 + 0 = 814.440.230,41 |
| pabrik | 668.760.000,00 × 12 ÷ 28 = 286.611.428,57 | 0,00 + 0 = 0,00 | 0,00 | 0,00 | 668.760.000,00 − (286.611.428,57 − 265.006.451,61) − 0,00 = 647.155.023,04 | 647.155.023,04 + 0 = 647.155.023,04 |
| kawasan | 402.302.250,00 × 8 ÷ 28 = 114.943.500,00 | 0,00 + 0 = 0,00 | 0,00 | 0,00 | 402.302.250,00 − (114.943.500,00 − 209.199.612,90) − 0,00 = 496.558.362,90 | 496.558.362,90 + 0 = 496.558.362,90 |

### 4.4 Jam orang dan jam alat (K-20..K-22)
Jam orang per satuan lingkup: KB × petugas kebersihan 8 × 24 ÷ 1.250 = 0,1536; KA × petugas keamanan 24 × 24 ÷ 12.000 = 0,048; ME × teknisi mekanikal elektrikal 16 × 24 ÷ 12.000 = 0,032; TM × petugas taman dan pest control 8 × 24 ÷ 2.000 = 0,096; PC × petugas taman dan pest control 8 × 24 ÷ 40.000 = 0,0048; PT × petugas kebersihan 4; PT × teknisi mekanikal elektrikal 6.

| Peran | Tertagih | Tanpa tagihan | Ulang | Mutu | Tunggu | Jam dibutuhkan | Utilisasi = dibutuhkan ÷ reguler |
|---|---|---|---|---|---|---|---|
| petugas kebersihan | 12.480,00 | 4,00 | 255,56 | 368,64 | 15,68 | 13.123,88 | 13.123,88 ÷ 16.020 = 0,819218 |
| petugas keamanan | 6.000,00 | 0,00 | 0,00 | 120,00 | 0,00 | 6.120,00 | 6.120,00 ÷ 8.235 = 0,743169 |
| teknisi mekanikal elektrikal | 2.848,00 | 6,00 | 14,70 | 76,80 | 23,52 | 2.969,02 | 2.969,02 ÷ 3.864 = 0,76838 |
| petugas taman dan pest control | 2.208,00 | 0,00 | 18,24 | 44,16 | 0,00 | 2.270,40 | 2.270,40 ÷ 2.970 = 0,764444 |

Peran penentu: **petugas kebersihan**, utilisasi 0,819218477. Porsi kapasitas orang terserap = min(1; 24.483,30 ÷ 31.289) = 0,782489054.

| Lingkup | Jam orang = unit × jam per satuan × (1 + ulang + mutu + tunggu) | Jam alat = unit × jam alat per satuan × (1 + ulang) |
|---|---|---|
| KB | 80.000 × 0,1536 × 1,05 = 12.902,40 | 80.000 × 0,004 × 1,02 = 326,40 |
| KA | 125.000 × 0,048 × 1,02 = 6.120,00 | 125.000 × 0,001 × 1 = 125,00 |
| ME | 80.000 × 0,032 × 1,03 = 2.636,80 | 80.000 × 0,002 × 1 = 160,00 |
| TM | 19.000 × 0,096 × 1,03 = 1.878,72 | 19.000 × 0,004 × 1,01 = 76,76 |
| PC | 80.000 × 0,0048 × 1,02 = 391,68 | 80.000 × 0,002 × 1 = 160,00 |
| PT | 49 × 10 × 1,13 = 553,70 | 49 × 6,5 × 1,05 = 334,43 |

Jumlah jam orang 24.483,30; jumlah jam alat 1.182,59; jumlah unit dikerjakan 384.049; jumlah luas fasilitas 390.

### 4.5 Material (K-23..K-25)
- **bahan kimia kebersihan**. Pemakaian = unit × per satuan × (1 + ulang) × (1 + 3%): KB 80.000 × 0,012 × 1,02 × 1,03 = 1.008,576; PC 80.000 × 0,003 × 1 × 1,03 = 247,2; PT 49 × 2 × 1,05 × 1,03 = 105,987; jumlah 1.361,763. Target stok = 1.701,045 × 20 ÷ 28 = 1.215,032143. Dibeli = max(0; 1.361,763 + 1.215,032143 − 878,556774) = 1.698,238369; nilai pembelian × 26.000 = 44.154.197,59. Harga rata-rata = (22.686.734,63 + 44.154.197,59) ÷ (878,556774 + 1.698,238369) = 25.939,559998. Nilai dipakai 35.323.533,04; saldo akhir 31.517.399,17.
- **material dan suku cadang**. Pemakaian = unit × per satuan × (1 + ulang) × (1 + 2%): ME 80.000 × 0,0025 × 1 × 1,02 = 204; TM 19.000 × 0,003 × 1,01 × 1,02 = 58,7214; PT 49 × 1,5 × 1,05 × 1,02 = 78,7185; jumlah 341,4399. Target stok = 475,3455 × 45 ÷ 28 = 763,948125. Dibeli = max(0; 341,4399 + 763,948125 − 495,638565) = 609,74946; nilai pembelian × 150.000 = 91.462.419,07. Harga rata-rata = (73.976.872,88 + 91.462.419,07) ÷ (495,638565 + 609,74946) = 149.666,260366. Nilai dipakai 51.102.032,97; saldo akhir 114.337.258,98.

### 4.6 SDM per kelompok (K-50..K-58)
Upah harian (K-52) = jam pekerja harian 1.440 × 28.000 × 1,06 = 42.739.200,00.

| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | Upah harian | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = (gaji + harian) × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.936.000 | 150 × 5.936.000 × 1,1 = 979.440.000 | 42.739.200,00 | 74.200.000,00 | 37.100.000,00 | 35.616.000 + 32.944.800 + 4.808.160 + 2.671.200 + 17.808.000 = 93.848.160 | 1.227.327.360,00 | 1.022.179.200,00 × 5 ÷ 28 = 182.532.000,00 | 93.848.160 × 10 ÷ 28 = 33.517.200,00 |
| TIDAK_LANGSUNG | 6.360.000 | 8 × 6.360.000 × 1,05 = 53.424.000 | 0,00 | 4.240.000,00 | 2.120.000,00 | 2.035.200 + 1.882.560 + 274.752 + 152.640 + 1.017.600 = 5.362.752 | 65.146.752,00 | 53.424.000,00 × 5 ÷ 28 = 9.540.000,00 | 5.362.752 × 10 ÷ 28 = 1.915.268,57 |
| STAF_PABRIK | 10.600.000 | 6 × 10.600.000 × 1 = 63.600.000 | 0,00 | 5.300.000,00 | 5.300.000,00 | 2.544.000 + 2.353.200 + 343.440 + 190.800 + 1.200.000 = 6.631.440 | 80.831.440,00 | 63.600.000,00 × 5 ÷ 28 = 11.357.142,86 | 6.631.440 × 10 ÷ 28 = 2.368.371,43 |
| JUAL | 7.420.000 | 6 × 7.420.000 × 1 = 44.520.000 | 0,00 | 3.710.000,00 | 3.710.000,00 | 1.780.800 + 1.647.240 + 240.408 + 133.560 + 890.400 = 4.692.408 | 56.632.408,00 | 44.520.000,00 × 5 ÷ 28 = 7.950.000,00 | 4.692.408 × 10 ÷ 28 = 1.675.860,00 |
| UMUM | 12.720.000 | 10 × 12.720.000 × 1 = 127.200.000 | 0,00 | 10.600.000,00 | 10.600.000,00 | 4.800.000 + 4.706.400 + 686.880 + 381.600 + 2.000.000 = 12.574.880 | 160.974.880,00 | 127.200.000,00 × 5 ÷ 28 = 22.714.285,71 | 12.574.880 × 10 ÷ 28 = 4.491.028,57 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 794.200.000,00 | 74.200.000,00 | 0,00 | 868.400.000,00 | 437.100.000,00 | 37.100.000,00 | 474.200.000,00 | 0,00 |
| TIDAK_LANGSUNG | 40.240.000,00 | 4.240.000,00 | 0,00 | 44.480.000,00 | 22.120.000,00 | 2.120.000,00 | 24.240.000,00 | 0,00 |
| STAF_PABRIK | 50.300.000,00 | 5.300.000,00 | 0,00 | 55.600.000,00 | 55.300.000,00 | 5.300.000,00 | 60.600.000,00 | 0,00 |
| JUAL | 35.210.000,00 | 3.710.000,00 | 0,00 | 38.920.000,00 | 38.710.000,00 | 3.710.000,00 | 42.420.000,00 | 0,00 |
| UMUM | 100.600.000,00 | 10.600.000,00 | 0,00 | 111.200.000,00 | 110.600.000,00 | 10.600.000,00 | 121.200.000,00 | 0,00 |

### 4.7 Aset pengembangan (K-28)
Dikapitalisasi = (SDM TIDAK_LANGSUNG 65.146.752,00 + STAF_PABRIK 80.831.440,00) × 1 × 5% = 7.298.909,60. Amortisasi = 7.298.909,60 ÷ 36 + 7.298.909,60 ÷ 36 = 405.494,98 (saldo pembuka tidak diamortisasi). Saldo akhir = 67.096.162,11 + 7.298.909,60 − 405.494,98 = 73.989.576,73.

### 4.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan = (harga − nilai sisa) ÷ umur | Dilepas (harga / akumulasi) | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| peralatan layanan lama | 4.800.000.000 | 2.450.000.000,00 | 0 | 0 | (4.800.000.000 − 0) ÷ 96 = 50.000.000,00 | - | 0 | 4.800.000.000 | 2.500.000.000,00 | 0 |
| kendaraan operasi | 660.000.000 | 250.000.000,00 | 0 | 0 | (660.000.000 − 60.000.000) ÷ 60 = 10.000.000,00 | - | 0 | 660.000.000 | 260.000.000,00 | 0 |
| peralatan layanan baru | 0 | 0,00 | 150.000.000 | 450.000.000 | (450.000.000 − 0) ÷ 60 = 7.500.000,00 | - | 0 | 450.000.000 | 7.500.000,00 | 0 |
| kendaraan pemasaran | 240.000.000 | 98.000.000,00 | 0 | 0 | (240.000.000 − 48.000.000) ÷ 96 = 2.000.000,00 | - | 0 | 240.000.000 | 100.000.000,00 | 0 |
| peralatan kantor | 36.000.000 | 19.000.000,00 | 0 | 0 | (36.000.000 − 0) ÷ 36 = 1.000.000,00 | - | 0 | 36.000.000 | 20.000.000,00 | 0 |

Sewa mulai bulan ini: nilai kini anuitas di muka = 30.000.000 × (1 − (1 + 0,01)^−36) ÷ 0,01 × (1 + 0,01) = 912.257.402,63. Liabilitas akhir = 912.257.402,63 − 30.000.000 = 882.257.402,63; bunga 0. Penyusutan hak guna = 912.257.402,63 ÷ 36 = 25.340.483,41; aset hak guna akhir 886.916.919,22. Porsi pokok 30.000.000,00.

Biaya dibayar di muka: amortisasi saldo pembuka = min(9.000.000 ÷ 3; sisa 6.000.000) = 3.000.000; amortisasi pembayaran baru = 3.000.000; saldo akhir = 39.000.000 + 0 − 6.000.000 = 33.000.000.

Penyusutan per tujuan: PABRIK 92.840.483,41 (ke pool 3), JUAL 2.000.000,00, UMUM 1.000.000,00.

### 4.9 Pool, faktor serap, alokasi, upah langsung, beban pokok (K-29..K-37)
Pool 1 = SDM TIDAK_LANGSUNG 65.146.752,00 × (1 − 5%) = 61.889.414,40; pool 2 = SDM STAF_PABRIK 80.831.440,00 × (1 − 5%) = 76.789.868,00; pool 3 = penyusutan PABRIK 92.840.483,41; pool 4–10 = dasar × 1,010024.

Bagian mengikuti kegiatan (K-29a): pemeliharaan dan kalibrasi peralatan 15.000 × 1.182,59 × 1,010024 = 17.916.588,48; kendaraan operasional 600 × 24.483,30 × 1,010024 = 14.837.232,36; utilitas operasi 9.000 × 1.182,59 × 1,010024 = 10.749.953,09; jumlah 43.503.773,93.

Faktor serap (K-31) = min(1; 0,819218477 ÷ 0,9) = 0,910242752.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | KB | KA | ME | TM | PC | PT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| upah tidak langsung | 61.889.414,40 | 12.377.882,88 | 49.511.531,52 | 45.067.512,71 | 4.444.018,81 | 30.273.021,70 | 14.359.413,19 | 6.186.748,48 | 4.408.058,29 | 919.002,44 | 1.299.151,48 |
| gaji staf penyelia | 76.789.868,00 | 0,00 | 76.789.868,00 | 69.897.420,78 | 6.892.447,22 | 36.835.086,85 | 17.471.999,90 | 7.527.805,45 | 5.363.561,38 | 1.118.207,99 | 1.580.759,21 |
| penyusutan peralatan layanan | 92.840.483,41 | 0,00 | 92.840.483,41 | 84.507.377,12 | 8.333.106,28 | 23.324.503,43 | 8.932.484,46 | 11.433.580,11 | 5.485.260,06 | 11.433.580,11 | 23.897.968,94 |
| pemeliharaan dan kalibrasi peralatan | 12.120.288,00 | 4.848.115,20 | 7.272.172,80 | 6.619.442,58 | 652.730,22 | 3.165.109,37 | 1.212.128,28 | 1.551.524,20 | 744.343,73 | 1.551.524,20 | 3.242.928,00 |
| kendaraan operasional | 15.150.360,00 | 7.575.180,00 | 7.575.180,00 | 6.895.252,69 | 679.927,31 | 7.625.741,25 | 3.617.120,57 | 1.558.435,22 | 1.110.385,09 | 231.495,72 | 327.254,85 |
| akreditasi dan lisensi layanan | 8.080.192,00 | 0,00 | 8.080.192,00 | 7.354.936,20 | 725.255,80 | 1.532.082,88 | 2.393.879,49 | 1.532.082,88 | 363.869,68 | 1.532.082,88 | 938,40 |
| utilitas operasi | 10.100.240,00 | 5.050.120,00 | 5.050.120,00 | 4.596.835,13 | 453.284,87 | 2.662.612,97 | 1.019.689,40 | 1.305.202,43 | 626.170,87 | 1.305.202,43 | 2.728.077,02 |
| asuransi operasi dan tanggung gugat | 18.180.432,00 | 0,00 | 18.180.432,00 | 16.548.606,46 | 1.631.825,54 | 8.720.913,44 | 4.136.593,99 | 1.782.250,17 | 1.269.853,24 | 264.742,02 | 374.253,61 |
| pelatihan dan sertifikasi personel | 12.120.288,00 | 0,00 | 12.120.288,00 | 11.032.404,31 | 1.087.883,69 | 5.813.942,29 | 2.757.729,32 | 1.188.166,78 | 846.568,83 | 176.494,68 | 249.502,41 |
| pemeliharaan fasilitas operasi | 6.060.144,00 | 0,00 | 6.060.144,00 | 5.516.202,15 | 543.941,85 | 1.697.292,97 | 565.764,32 | 1.272.969,73 | 848.646,49 | 424.323,24 | 707.205,40 |
| **Jumlah** | 313.331.709,81 | 29.851.298,08 | 283.480.411,73 | 258.035.990,14 | 25.444.421,59 | 121.650.307,14 | 56.466.802,94 | 35.338.765,44 | 21.066.717,67 | 18.956.655,71 | 34.408.039,32 |

Porsi basis per lingkup (urutan KB / KA / ME / TM / PC / PT): jam orang 52,698778% / 24,99663% / 10,76979% / 7,673475% / 1,599784% / 2,261542%; jam alat 27,600553% / 10,570065% / 13,529683% / 6,490865% / 13,529683% / 28,279151%; unit dikerjakan 20,830675% / 32,54793% / 20,830675% / 4,947285% / 20,830675% / 0,012759%; luas 30,769231% / 10,25641% / 23,076923% / 15,384615% / 7,692308% / 12,820513%. **Beban kapasitas menganggur = 25.444.421,59**.

Upah langsung (K-33): SDM LANGSUNG 1.227.327.360,00 × terserap 0,782489054 = 960.370.224,46 dibagi menurut jam orang; **beban tenaga menganggur** = 1.227.327.360,00 × (1 − 0,782489054) = **266.957.135,54**.

| Lingkup | Bahan | Upah langsung | Dinas | Subkon + lain | Overhead alokasi | Overhead mengikuti kegiatan | Beban pokok per lingkup |
|---|---|---|---|---|---|---|---|
| KB | 26.162.017,66 | 506.103.375,94 | 0,00 | 0,00 | 121.650.307,14 | 15.731.164,20 | 669.646.864,94 |
| KA | 0,00 | 240.060.195,06 | 0,00 | 0,00 | 56.466.802,94 | 6.738.880,13 | 303.265.878,12 |
| ME | 30.531.917,11 | 103.429.856,59 | 0,00 | 39.240.576,00 | 35.338.765,44 | 5.476.430,93 | 214.017.546,08 |
| TM | 8.788.612,34 | 73.693.772,82 | 0,00 | 0,00 | 21.066.717,67 | 2.999.237,99 | 106.548.340,82 |
| PC | 6.412.259,23 | 15.363.852,48 | 0,00 | 32.320.768,00 | 18.956.655,71 | 4.115.855,88 | 77.169.391,31 |
| PT | 14.530.759,66 | 21.719.171,57 | 2.969.470,56 | 0,00 | 34.408.039,32 | 8.442.204,80 | 82.069.645,92 |

**Beban pokok penjualan = 669.646.864,94 + 303.265.878,12 + 214.017.546,08 + 106.548.340,82 + 77.169.391,31 + 82.069.645,92 + kapasitas menganggur 25.444.421,59 + tenaga menganggur 266.957.135,54 + amortisasi pengembangan 405.494,98 = 1.745.524.719,29**.

### 4.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)
- Pengiriman (K-40) = 165.018 × 0 + 143.022 × 0 + 76.008 × 0 = 0,00; komisi (K-41) = 839.340.000,00 × 0% + 668.760.000,00 × 0% + 402.302.250,00 × 0% = 0,00; promosi = 20.000.000 × 1,010024 = 20.200.480,00; listing 0; beban penjualan khusus engine 6.000.000.
- Piutang (K-90) per lokasi = dasar tagihan × (1 + porsi kena PPN × PPN) × hari piutang ÷ hari kalender: lokasi gedung perkantoran 814.440.230,41 × (1 + 100% × 11%) × 45 ÷ 28 = 1.452.903.196,76; lokasi pabrik 647.155.023,04 × (1 + 100% × 11%) × 60 ÷ 28 = 1.539.304.447,66; lokasi kawasan komersial 496.558.362,90 × (1 + 100% × 11%) × 40 ÷ 28 = 787.399.689,75. Cadangan akhir 41.733.071,79 − awal 35.425.916,01 = beban kerugian piutang 6.307.155,78.
- **Beban penjualan** = 0,00 + 0,00 + 20.200.480,00 + 0 + SDM JUAL 56.632.408,00 + penyusutan JUAL 2.000.000,00 + kerugian piutang 6.307.155,78 + khusus engine 6.000.000 = **91.140.043,78**.
- Beban umum tunai = jumlah dasar 57.500.000 × 1,010024 = 58.076.380,00. **Beban umum** = 58.076.380,00 + SDM UMUM 160.974.880,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 9.000.000 + amortisasi dibayar di muka 6.000.000 + biaya bersama 5.000.000 = **240.051.260,00**.
- **Lain-lain** = laba pelepasan register 0,00 + lain-lain 3.000.000 − provisi 2.000.000 = **1.000.000,00**.
- **Laba usaha** = 1.911.856.684,56 − 1.745.524.719,29 − 91.140.043,78 − 240.051.260,00 + 1.000.000,00 = **-163.859.338,51**.
- Penyusutan total (K-101) = register 70.500.000,00 + hak guna 25.340.483,41 + amortisasi pengembangan 405.494,98 = 96.245.978,38; EBITDA = -67.613.360,13.
- Beban keuangan = bunga kredit investasi 2.950.000.000 × 10% ÷ 12 = 24.583.333,33 + bunga rekening koran 0,00 × 12% ÷ 12 = 0,00 + bunga sewa 0,00 − pendapatan bunga 1.000.000 = **23.583.333,33**.
- **Laba sebelum pajak** = -163.859.338,51 − 23.583.333,33 = **-187.442.671,84**.
- PPh (K-83): penghasilan kena pajak kumulatif = 78.843.470,21 + koreksi 8.000.000 − rugi fiskal awal 50.000.000 = 36.843.470,21; PPh tahun berjalan = max(0; itu) × 22% = 8.105.563,45; beban pajak kini = 8.105.563,45 − 48.462.951,25 = **-40.357.387,81**.
- Pajak tangguhan (K-85): beban = 8.000.000 − 5.000.000 = 3.000.000.
- **Laba bersih** = -187.442.671,84 − -40.357.387,81 − 3.000.000 = **-150.085.284,04**. Penghasilan komprehensif lain 0; laba komprehensif -150.085.284,04.

### 4.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran = (814.440.230,41 × 100% + 647.155.023,04 × 100% + 496.558.362,90 × 100% + penagihan ulang dinas 1.454.434,56) × 11% = 215.556.885,60.
- Overhead tunai engine (K-66) = pool 4–10 termasuk bagian bertarif 125.315.717,93 + dinas 2.969.470,56 + subkontraktor 56.561.344,00 + biaya lain 15.000.000 = 199.846.532,49.
- Dasar pembelian non-bahan = beban umum tunai 58.076.380,00 + overhead tunai engine 199.846.532,49 + pengiriman 0,00 + promosi 20.200.480,00 + listing 0 + khusus engine 6.000.000 = 284.123.392,49.
- PPN masukan = (bahan 135.616.616,66 + non-bahan 284.123.392,49 + capex register 150.000.000) × 11% × 90% = 56.404.260,91. Kapitalisasi pengembangan tidak masuk dasar.
- Setoran = saldo kurang bayar bulan lalu = 165.432.951,30. **Saldo PPN** = 165.432.951,30 + 215.556.885,60 − 56.404.260,91 − 165.432.951,30 = **159.152.624,70**.
- **Utang PPh** = 33.462.951,25 + -40.357.387,81 − PPh 25 40.000.000 − PPh 29 0 = **-46.894.436,55**.

### 4.12 Modal kerja (K-90..K-96)
- Utang usaha bahan = 135.616.616,66 × (1 + 11% × 90%) × 30 ÷ 28 = 159.688.566,11. Utang lain-lain = 284.123.392,49 × 1,099 × 20 ÷ 28 = 223.036.863,10. Akrual = (58.076.380,00 + 199.846.532,49) × 5 ÷ 28 = 46.057.662,94.
- Uang muka dinas = 2.969.470,56 × 5 ÷ 28 = 530.262,60. Liabilitas imbalan kerja = 309.000.000 + 9.000.000 − 25.000.000 + 0 = 293.000.000. Provisi = 17.000.000 + 2.000.000 − 4.000.000 = 15.000.000.
- **Aset modal kerja** = piutang 3.779.607.334,17 − cadangan 41.733.071,79 + persediaan 145.854.658,15 + aset kontrak 701.319.214,29 + uang muka dinas 530.262,60 + uang muka pemasok 15.000.000 + dibayar di muka 33.000.000 = **4.633.578.397,41**.
- **Liabilitas modal kerja** = utang bahan 159.688.566,11 + utang lain 223.036.863,10 + akrual 46.057.662,94 + THR 1.118.600.000,00 + gaji 234.093.428,57 + BPJS 43.967.728,57 + bonus 0,00 + imbalan kerja 293.000.000 + utang PPh -46.894.436,55 + saldo PPN 159.152.624,70 + provisi 15.000.000 + liabilitas kontrak 0,00 = **2.245.702.437,45**.

### 4.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih -150.085.284,04 + penyusutan 96.245.978,38 + beban pajak tangguhan 3.000.000 − laba pelepasan 0,00 − kenaikan aset modal kerja (4.633.578.397,41 − 4.098.684.656,95) + kenaikan liabilitas modal kerja (2.245.702.437,45 − 2.847.310.697,27) − pengukuran kembali nonkas 0 = **-1.187.341.305,94**.
- **Investasi** = hasil pelepasan 0 − capex 150.000.000 − kapitalisasi pengembangan 7.298.909,60 = **-157.298.909,60**.
- **Pendanaan sebelum rekening koran** = pencairan 0 − angsuran 50.000.000 − pokok sewa 30.000.000,00 + setoran modal 300.000.000 − dividen 0 = **220.000.000,00**.
- Kas sebelum rekening koran = 3.286.853.069,01 + -1.187.341.305,94 + -157.298.909,60 + 220.000.000,00 = 2.162.212.853,47; di atas kas minimum, saldo rekening koran 0,00: tidak ada penarikan atau pelunasan. Saldo rekening koran akhir 0,00.
- **Pendanaan** = 220.000.000,00; arus kas bersih = -1.124.640.215,54; **kas akhir = 2.162.212.853,47**. Uji kas metode langsung: penerimaan 1.933.176.129,10 − pengeluaran 3.057.816.344,64 memberi kas akhir 2.162.212.853,47 (selisih 0,00).

### 4.14 Neraca (K-102)
- **Jumlah aset** = kas 2.162.212.853,47 + aset modal kerja 4.633.578.397,41 + aset tetap register (6.186.000.000 − 2.887.500.000,00) + AdP 0 + hak guna 886.916.919,22 + aset pengembangan 73.989.576,73 + pajak tangguhan 5.000.000 = **11.060.197.746,84**.
- **Jumlah liabilitas** = liabilitas modal kerja 2.245.702.437,45 + kredit investasi 2.900.000.000 + rekening koran 0,00 + liabilitas sewa 882.257.402,63 = **6.027.959.840,08**.
- **Ekuitas** = modal 2.300.000.000 + saldo laba (2.882.323.190,80 + -150.085.284,04 − 0 = 2.732.237.906,76) + akumulasi OCI 0 = **5.032.237.906,76**. Aset − liabilitas − ekuitas = 0,00.

## 5. Hitungan tangan Maret 2027 (31 hari, hari kerja 26, indeks inflasi 1,01507412, indeks upah 1,06)

### 5.1 Tenaga dan alat (K-10, K-11)
| Peran | Jam tersedia reguler = (orang + harian) × jam × hari hadir | Jam kapasitas = reguler + lembur | Jam pekerja harian |
|---|---|---|---|
| petugas kebersihan | (84 + 5) × 8 × (26 − 1,5) = 17.444 | 17.444 + 500 = 17.944 | 980 |
| petugas keamanan | (28,5 + 2) × 12 × (26 − 1,5) = 8.967 | 8.967 + 450 = 9.417 | 588 |
| teknisi mekanikal elektrikal | (21 + 0) × 8 × (26 − 1) = 4.200 | 4.200 + 260 = 4.460 | 0 |
| petugas taman dan pest control | (16,5 + 0) × 8 × (26 − 1,5) = 3.234 | 3.234 + 80 = 3.314 | 0 |

Jam alat tersedia (memo): mesin poles dan peralatan kebersihan 592,8; genset portabel dan peralatan teknik 574,08; kendaraan operasional lokasi 741.

### 5.2 Volume, tarif, pendapatan (K-12..K-16)
| Lingkup | Lokasi | Volume layanan | Ditolak | Ditagih | Tanpa tagihan | Tarif = dasar × (1 + markup) | Pendapatan kotor | Potongan KPI = jam kosong × potongan | Persen potongan | Neto |
|---|---|---|---|---|---|---|---|---|---|---|
| KB | gedung | 40.000 | 0 | 40.000 | 0 | 8.600 × 1,3 = 11.180 | 447.200.000,00 | 0 | 0% | 447.200.000,00 |
| KB | pabrik | 25.000 | 0 | 25.000 | 0 | 8.600 × 1,26 = 10.836 | 270.900.000,00 | 0 | 0% | 270.900.000,00 |
| KB | kawasan | 30.000 | 0 | 30.000 | 0 | 9.030 × 1,32 = 11.919,6 | 357.588.000,00 | 20 × 100.000 = 2.000.000 | 0,559303% | 355.588.000,00 |
| KA | gedung | 40.000 | 0 | 40.000 | 0 | 2.600 × 1,28 = 3.328 | 133.120.000,00 | 12 × 175.000 = 2.100.000 | 1,577524% | 131.020.000,00 |
| KA | pabrik | 60.000 | 0 | 60.000 | 0 | 2.600 × 1,25 = 3.250 | 195.000.000,00 | 12 × 150.000 = 1.800.000 | 0,923077% | 193.200.000,00 |
| KA | kawasan | 50.000 | 0 | 50.000 | 0 | 2.730 × 1,3 = 3.549 | 177.450.000,00 | 0 | 0% | 177.450.000,00 |
| ME | gedung | 40.000 | 0 | 40.000 | 0 | 2.700 × 1,32 = 3.564 | 142.560.000,00 | 0 | 0% | 142.560.000,00 |
| ME | pabrik | 25.000 | 0 | 25.000 | 0 | 2.700 × 1,28 = 3.456 | 86.400.000,00 | 0 | 0% | 86.400.000,00 |
| ME | kawasan | 30.000 | 0 | 30.000 | 0 | 2.835 × 1,32 = 3.742,2 | 112.266.000,00 | 0 | 0% | 112.266.000,00 |
| TM | gedung | 5.000 | 0 | 5.000 | 0 | 5.400 × 1,3 = 7.020 | 35.100.000,00 | 0 | 0% | 35.100.000,00 |
| TM | pabrik | 8.000 | 0 | 8.000 | 0 | 5.400 × 1,25 = 6.750 | 54.000.000,00 | 0 | 0% | 54.000.000,00 |
| TM | kawasan | 12.000 | 0 | 12.000 | 0 | 5.670 × 1,3 = 7.371 | 88.452.000,00 | 0 | 0% | 88.452.000,00 |
| PC | gedung | 40.000 | 0 | 40.000 | 0 | 900 × 1,35 = 1.215 | 48.600.000,00 | 0 | 0% | 48.600.000,00 |
| PC | pabrik | 25.000 | 0 | 25.000 | 0 | 900 × 1,3 = 1.170 | 29.250.000,00 | 0 | 0% | 29.250.000,00 |
| PC | kawasan | 30.000 | 0 | 30.000 | 0 | 945 × 1,35 = 1.275,75 | 38.272.500,00 | 0 | 0% | 38.272.500,00 |
| PT | gedung | 32 | 4 | 28 | 2 | 1.300.000 × 1,4 = 1.820.000 | 50.960.000,00 | 0 | 0% | 50.960.000,00 |
| PT | pabrik | 36 | 0 | 36 | 0 | 1.300.000 × 1,35 = 1.755.000 | 63.180.000,00 | 0 | 0% | 63.180.000,00 |
| PT | kawasan | 34 | 6 | 28 | 3 | 1.365.000 × 1,4 = 1.911.000 | 53.508.000,00 | 0 | 0% | 53.508.000,00 |

| Lingkup | Ditagih | Tanpa tagihan | Dikerjakan | Biaya dinas | Penagihan ulang | Subkontraktor = unit × tarif × indeks | Biaya langsung lain |
|---|---|---|---|---|---|---|---|
| KB | 95.000 | 0 | 95.000 | 0 | 0 | 0 | 0 |
| KA | 150.000 | 0 | 150.000 | 0 | 0 | 0 | 9.000.000 |
| ME | 95.000 | 0 | 95.000 | 0 | 0 | 95.000 × 300 × 1,01507412 = 28.929.612,42 | 0 |
| TM | 25.000 | 0 | 25.000 | 0 | 0 | 0 | 0 |
| PC | 95.000 | 0 | 95.000 | 0 | 0 | 95.000 × 400 × 1,01507412 = 38.572.816,56 | 0 |
| PT | 92 | 5 | 97 | 97 × 60.000 × 1,01507412 = 5.907.731,38 | 5.907.731,38 × 50% × 92 ÷ 97 = 2.801.604,57 | 0 | 0 |

Pendapatan neto per lokasi: gedung 855.440.000,00; pabrik 696.930.000,00; kawasan 825.536.500,00. Penagihan ulang dinas 2.801.604,57. **Pendapatan bersih = 2.380.708.104,57**.

### 5.3 Aset kontrak, uang muka kontrak, dasar tagihan (K-19)
| Lokasi | Aset kontrak = neto × hari ÷ hari kalender | Liabilitas awal + uang muka | Diakui = min(itu; neto) | Liabilitas akhir | Dasar tagihan = neto − kenaikan aset kontrak − diakui | Dasar PPN = dasar tagihan + uang muka diterima |
|---|---|---|---|---|---|---|
| gedung | 855.440.000,00 × 10 ÷ 31 = 275.948.387,10 | 0,00 + 0 = 0,00 | 0,00 | 0,00 | 855.440.000,00 − (275.948.387,10 − 299.764.285,71) − 0,00 = 879.255.898,62 | 879.255.898,62 + 0 = 879.255.898,62 |
| pabrik | 696.930.000,00 × 12 ÷ 31 = 269.779.354,84 | 0,00 + 150.000.000 = 150.000.000,00 | 150.000.000,00 | 0,00 | 696.930.000,00 − (269.779.354,84 − 286.611.428,57) − 150.000.000,00 = 563.762.073,73 | 563.762.073,73 + 150.000.000 = 713.762.073,73 |
| kawasan | 825.536.500,00 × 8 ÷ 31 = 213.041.677,42 | 0,00 + 0 = 0,00 | 0,00 | 0,00 | 825.536.500,00 − (213.041.677,42 − 114.943.500,00) − 0,00 = 727.438.322,58 | 727.438.322,58 + 0 = 727.438.322,58 |

### 5.4 Jam orang dan jam alat (K-20..K-22)
Jam orang per satuan lingkup: KB × petugas kebersihan 8 × 26 ÷ 1.250 = 0,1664; KA × petugas keamanan 24 × 26 ÷ 12.000 = 0,052; ME × teknisi mekanikal elektrikal 16 × 26 ÷ 12.000 = 0,034666667; TM × petugas taman dan pest control 8 × 26 ÷ 2.000 = 0,104; PC × petugas taman dan pest control 8 × 26 ÷ 40.000 = 0,0052; PT × petugas kebersihan 4; PT × teknisi mekanikal elektrikal 6.

| Peran | Tertagih | Tanpa tagihan | Ulang | Mutu | Tunggu | Jam dibutuhkan | Utilisasi = dibutuhkan ÷ reguler |
|---|---|---|---|---|---|---|---|
| petugas kebersihan | 16.176,00 | 20,00 | 335,56 | 474,24 | 31,04 | 17.036,84 | 17.036,84 ÷ 17.444 = 0,976659 |
| petugas keamanan | 7.800,00 | 0,00 | 0,00 | 156,00 | 0,00 | 7.956,00 | 7.956,00 ÷ 8.967 = 0,887253 |
| teknisi mekanikal elektrikal | 3.845,33 | 30,00 | 29,10 | 98,80 | 46,56 | 4.049,79 | 4.049,79 ÷ 4.200 = 0,964237 |
| petugas taman dan pest control | 3.094,00 | 0,00 | 26,00 | 61,88 | 0,00 | 3.181,88 | 3.181,88 ÷ 3.234 = 0,983884 |

Peran penentu: **petugas taman dan pest control**, utilisasi 0,983883735. Porsi kapasitas orang terserap = min(1; 32.224,51 ÷ 35.135) = 0,917162753.

| Lingkup | Jam orang = unit × jam per satuan × (1 + ulang + mutu + tunggu) | Jam alat = unit × jam alat per satuan × (1 + ulang) |
|---|---|---|
| KB | 95.000 × 0,1664 × 1,05 = 16.598,40 | 95.000 × 0,004 × 1,02 = 387,60 |
| KA | 150.000 × 0,052 × 1,02 = 7.956,00 | 150.000 × 0,001 × 1 = 150,00 |
| ME | 95.000 × 0,034666667 × 1,03 = 3.392,13 | 95.000 × 0,002 × 1 = 190,00 |
| TM | 25.000 × 0,104 × 1,03 = 2.678,00 | 25.000 × 0,004 × 1,01 = 101,00 |
| PC | 95.000 × 0,0052 × 1,02 = 503,88 | 95.000 × 0,002 × 1 = 190,00 |
| PT | 97 × 10 × 1,13 = 1.096,10 | 97 × 6,5 × 1,05 = 662,02 |

Jumlah jam orang 32.224,51; jumlah jam alat 1.680,62; jumlah unit dikerjakan 460.097; jumlah luas fasilitas 390.

### 5.5 Material (K-23..K-25)
- **bahan kimia kebersihan**. Pemakaian = unit × per satuan × (1 + ulang) × (1 + 3%): KB 95.000 × 0,012 × 1,02 × 1,03 = 1.197,684; PC 95.000 × 0,003 × 1 × 1,03 = 293,55; PT 97 × 2 × 1,05 × 1,03 = 209,811; jumlah 1.701,045. Target stok = 1.701,045 × 20 ÷ 31 = 1.097,448387. Dibeli = max(0; 1.701,045 + 1.097,448387 − 1.215,032143) = 1.583,461244; nilai pembelian × 27.000 = 42.753.453,59. Harga rata-rata = (31.517.399,17 + 42.753.453,59) ÷ (1.215,032143 + 1.583,461244) = 26.539,584873. Nilai dipakai 45.145.028,15; saldo akhir 29.125.824,61.
- **material dan suku cadang**. Pemakaian = unit × per satuan × (1 + ulang) × (1 + 2%): ME 95.000 × 0,0025 × 1 × 1,02 = 242,25; TM 25.000 × 0,003 × 1,01 × 1,02 = 77,265; PT 97 × 1,5 × 1,05 × 1,02 = 155,8305; jumlah 475,3455. Target stok = 475,3455 × 45 ÷ 31 = 690,017661. Dibeli = max(0; 475,3455 + 690,017661 − 763,948125) = 401,415036; nilai pembelian × 150.000 = 60.212.255,44. Harga rata-rata = (114.337.258,98 + 60.212.255,44) ÷ (763,948125 + 401,415036) = 149.781,218614. Nilai dipakai 71.197.828,25; saldo akhir 103.351.686,17.

### 5.6 SDM per kelompok (K-50..K-58)
Upah harian (K-52) = jam pekerja harian 1.568 × 28.000 × 1,06 = 46.538.240,00.

| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | Upah harian | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = (gaji + harian) × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.936.000 | 150 × 5.936.000 × 1,1 = 979.440.000 | 46.538.240,00 | 74.200.000,00 | 37.100.000,00 | 35.616.000 + 32.944.800 + 4.808.160 + 2.671.200 + 17.808.000 = 93.848.160 | 1.231.126.400,00 | 1.025.978.240,00 × 5 ÷ 31 = 165.480.361,29 | 93.848.160 × 10 ÷ 31 = 30.273.600,00 |
| TIDAK_LANGSUNG | 6.360.000 | 8 × 6.360.000 × 1,05 = 53.424.000 | 0,00 | 4.240.000,00 | 2.120.000,00 | 2.035.200 + 1.882.560 + 274.752 + 152.640 + 1.017.600 = 5.362.752 | 65.146.752,00 | 53.424.000,00 × 5 ÷ 31 = 8.616.774,19 | 5.362.752 × 10 ÷ 31 = 1.729.920,00 |
| STAF_PABRIK | 10.600.000 | 6 × 10.600.000 × 1 = 63.600.000 | 0,00 | 5.300.000,00 | 5.300.000,00 | 2.544.000 + 2.353.200 + 343.440 + 190.800 + 1.200.000 = 6.631.440 | 80.831.440,00 | 63.600.000,00 × 5 ÷ 31 = 10.258.064,52 | 6.631.440 × 10 ÷ 31 = 2.139.174,19 |
| JUAL | 7.420.000 | 6 × 7.420.000 × 1 = 44.520.000 | 0,00 | 3.710.000,00 | 3.710.000,00 | 1.780.800 + 1.647.240 + 240.408 + 133.560 + 890.400 = 4.692.408 | 56.632.408,00 | 44.520.000,00 × 5 ÷ 31 = 7.180.645,16 | 4.692.408 × 10 ÷ 31 = 1.513.680,00 |
| UMUM | 12.720.000 | 10 × 12.720.000 × 1 = 127.200.000 | 0,00 | 10.600.000,00 | 10.600.000,00 | 4.800.000 + 4.706.400 + 686.880 + 381.600 + 2.000.000 = 12.574.880 | 160.974.880,00 | 127.200.000,00 × 5 ÷ 31 = 20.516.129,03 | 12.574.880 × 10 ÷ 31 = 4.056.412,90 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 868.400.000,00 | 74.200.000,00 | 942.600.000,00 | 0,00 | 0,00 | 37.100.000,00 | 0,00 | 37.100.000,00 |
| TIDAK_LANGSUNG | 44.480.000,00 | 4.240.000,00 | 48.720.000,00 | 0,00 | 0,00 | 2.120.000,00 | 0,00 | 2.120.000,00 |
| STAF_PABRIK | 55.600.000,00 | 5.300.000,00 | 60.900.000,00 | 0,00 | 0,00 | 5.300.000,00 | 0,00 | 5.300.000,00 |
| JUAL | 38.920.000,00 | 3.710.000,00 | 42.630.000,00 | 0,00 | 0,00 | 3.710.000,00 | 0,00 | 3.710.000,00 |
| UMUM | 111.200.000,00 | 10.600.000,00 | 121.800.000,00 | 0,00 | 0,00 | 10.600.000,00 | 0,00 | 10.600.000,00 |

### 5.7 Aset pengembangan (K-28)
Dikapitalisasi = (SDM TIDAK_LANGSUNG 65.146.752,00 + STAF_PABRIK 80.831.440,00) × 1 × 8% = 11.678.255,36. Amortisasi = 7.298.909,60 ÷ 36 + 7.298.909,60 ÷ 36 + 11.678.255,36 ÷ 36 = 729.890,96 (saldo pembuka tidak diamortisasi). Saldo akhir = 73.989.576,73 + 11.678.255,36 − 729.890,96 = 84.937.941,13.

### 5.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan = (harga − nilai sisa) ÷ umur | Dilepas (harga / akumulasi) | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| peralatan layanan lama | 4.800.000.000 | 2.500.000.000,00 | 0 | 0 | (4.800.000.000 − 0) ÷ 96 = 50.000.000,00 | - | 0 | 4.800.000.000 | 2.550.000.000,00 | 0 |
| kendaraan operasi | 660.000.000 | 260.000.000,00 | 0 | 0 | (660.000.000 − 60.000.000) ÷ 60 = 10.000.000,00 | - | 0 | 660.000.000 | 270.000.000,00 | 0 |
| peralatan layanan baru | 450.000.000 | 7.500.000,00 | 0 | 0 | (450.000.000 − 0) ÷ 60 = 7.500.000,00 | - | 0 | 450.000.000 | 15.000.000,00 | 0 |
| kendaraan pemasaran | 240.000.000 | 100.000.000,00 | 0 | 0 | 0 | 240.000.000 / 100.000.000,00 | 150.000.000 − (240.000.000 − 100.000.000,00) = 10.000.000,00 | 0 | 0,00 | 0 |
| peralatan kantor | 36.000.000 | 20.000.000,00 | 0 | 0 | (36.000.000 − 0) ÷ 36 = 1.000.000,00 | - | 0 | 36.000.000 | 21.000.000,00 | 0 |

Sewa: bunga = 882.257.402,63 × 0,01 = 8.822.574,03; liabilitas akhir = 882.257.402,63 + 8.822.574,03 − 30.000.000 = 861.079.976,66; penyusutan hak guna 25.340.483,41; aset hak guna akhir 861.576.435,82; porsi pokok = 30.000.000 − 8.822.574,03 = 21.177.425,97.

Biaya dibayar di muka: amortisasi saldo pembuka = min(9.000.000 ÷ 3; sisa 3.000.000) = 3.000.000; amortisasi pembayaran baru = 3.000.000; saldo akhir = 33.000.000 + 0 − 6.000.000 = 27.000.000.

Penyusutan per tujuan: PABRIK 92.840.483,41 (ke pool 3), JUAL 0,00, UMUM 1.000.000,00.

### 5.9 Pool, faktor serap, alokasi, upah langsung, beban pokok (K-29..K-37)
Pool 1 = SDM TIDAK_LANGSUNG 65.146.752,00 × (1 − 8%) = 59.935.011,84; pool 2 = SDM STAF_PABRIK 80.831.440,00 × (1 − 8%) = 74.364.924,80; pool 3 = penyusutan PABRIK 92.840.483,41; pool 4–10 = dasar × 1,01507412.

Bagian mengikuti kegiatan (K-29a): pemeliharaan dan kalibrasi peralatan 15.000 × 1.680,62 × 1,01507412 = 25.589.384,14; kendaraan operasional 600 × 32.224,51 × 1,01507412 = 19.626.161,71; utilitas operasi 9.500 × 1.680,62 × 1,01507412 = 16.206.609,96; jumlah 61.422.155,81.

Faktor serap (K-31) = min(1; 0,983883735 ÷ 0,9) = 1.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | KB | KA | ME | TM | PC | PT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| upah tidak langsung | 59.935.011,84 | 11.987.002,37 | 47.948.009,47 | 47.948.009,47 | 0,00 | 30.871.693,55 | 14.797.522,29 | 6.309.096,10 | 4.980.865,34 | 937.176,41 | 2.038.658,14 |
| gaji staf penyelia | 74.364.924,80 | 0,00 | 74.364.924,80 | 74.364.924,80 | 0,00 | 38.304.341,64 | 18.360.163,75 | 7.828.069,82 | 6.180.055,12 | 1.162.810,37 | 2.529.484,10 |
| penyusutan peralatan layanan | 92.840.483,41 | 0,00 | 92.840.483,41 | 92.840.483,41 | 0,00 | 21.411.660,17 | 8.286.246,19 | 10.495.911,85 | 5.579.405,77 | 10.495.911,85 | 36.571.347,58 |
| pemeliharaan dan kalibrasi peralatan | 12.180.889,44 | 4.872.355,78 | 7.308.533,66 | 7.308.533,66 | 0,00 | 2.809.260,09 | 1.087.174,96 | 1.377.088,28 | 732.031,14 | 1.377.088,28 | 4.798.246,68 |
| kendaraan operasional | 15.226.111,80 | 7.613.055,90 | 7.613.055,90 | 7.613.055,90 | 0,00 | 7.842.759,07 | 3.759.217,22 | 1.602.786,08 | 1.265.357,43 | 238.083,76 | 517.908,24 |
| akreditasi dan lisensi layanan | 8.120.592,96 | 0,00 | 8.120.592,96 | 8.120.592,96 | 0,00 | 1.676.725,41 | 2.647.461,17 | 1.676.725,41 | 441.243,53 | 1.676.725,41 | 1.712,02 |
| utilitas operasi | 10.150.741,20 | 5.075.370,60 | 5.075.370,60 | 5.075.370,60 | 0,00 | 2.341.050,08 | 905.979,13 | 1.147.573,57 | 610.025,95 | 1.147.573,57 | 3.998.538,90 |
| asuransi operasi dan tanggung gugat | 18.271.334,16 | 0,00 | 18.271.334,16 | 18.271.334,16 | 0,00 | 9.411.310,88 | 4.511.060,67 | 1.923.343,29 | 1.518.428,92 | 285.700,51 | 621.489,89 |
| pelatihan dan sertifikasi personel | 12.180.889,44 | 0,00 | 12.180.889,44 | 12.180.889,44 | 0,00 | 6.274.207,25 | 3.007.373,78 | 1.282.228,86 | 1.012.285,94 | 190.467,01 | 414.326,60 |
| pemeliharaan fasilitas operasi | 6.090.444,72 | 0,00 | 6.090.444,72 | 6.090.444,72 | 0,00 | 1.873.982,99 | 624.661,00 | 1.405.487,24 | 936.991,50 | 468.495,75 | 780.826,25 |
| **Jumlah** | 309.361.423,77 | 29.547.784,64 | 279.813.639,12 | 279.813.639,12 | 0,00 | 122.816.991,13 | 57.986.860,16 | 35.048.310,51 | 23.256.690,64 | 17.980.032,91 | 52.272.538,41 |

Porsi basis per lingkup (urutan KB / KA / ME / TM / PC / PT): jam orang 51,508613% / 24,689279% / 10,526562% / 8,310444% / 1,563654% / 3,401448%; jam alat 23,062849% / 8,925251% / 11,305318% / 6,009669% / 11,305318% / 39,391595%; unit dikerjakan 20,64782% / 32,601821% / 20,64782% / 5,433637% / 20,64782% / 0,021083%; luas 30,769231% / 10,25641% / 23,076923% / 15,384615% / 7,692308% / 12,820513%. **Beban kapasitas menganggur = 0,00**.

Upah langsung (K-33): SDM LANGSUNG 1.231.126.400,00 × terserap 0,917162753 = 1.129.143.278,55 dibagi menurut jam orang; **beban tenaga menganggur** = 1.231.126.400,00 × (1 − 0,917162753) = **101.983.121,45**.

| Lingkup | Bahan | Upah langsung | Dinas | Subkon + lain | Overhead alokasi | Overhead mengikuti kegiatan | Beban pokok per lingkup |
|---|---|---|---|---|---|---|---|
| KB | 31.786.036,17 | 581.606.046,33 | 0,00 | 0,00 | 122.816.991,13 | 19.748.510,62 | 755.957.584,25 |
| KA | 0,00 | 278.777.334,24 | 0,00 | 9.000.000,00 | 57.986.860,16 | 8.575.955,21 | 354.340.149,61 |
| ME | 36.284.500,21 | 118.859.965,82 | 0,00 | 28.929.612,42 | 35.048.310,51 | 6.791.130,08 | 225.913.519,04 |
| TM | 11.572.845,86 | 93.836.815,12 | 0,00 | 0,00 | 23.256.690,64 | 4.142.822,01 | 132.809.173,62 |
| PC | 7.790.695,14 | 17.655.897,83 | 0,00 | 38.572.816,56 | 17.980.032,91 | 5.032.055,36 | 87.031.497,80 |
| PT | 28.908.779,03 | 38.407.219,21 | 5.907.731,38 | 0,00 | 52.272.538,41 | 17.131.682,53 | 142.627.950,56 |

**Beban pokok penjualan = 755.957.584,25 + 354.340.149,61 + 225.913.519,04 + 132.809.173,62 + 87.031.497,80 + 142.627.950,56 + kapasitas menganggur 0,00 + tenaga menganggur 101.983.121,45 + amortisasi pengembangan 729.890,96 = 1.801.392.887,30**.

### 5.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)
- Pengiriman (K-40) = 165.028 × 0 + 143.036 × 0 + 152.028 × 0 = 0,00; komisi (K-41) = 855.440.000,00 × 0% + 696.930.000,00 × 0% + 825.536.500,00 × 0% = 0,00; promosi = 20.000.000 × 1,01507412 = 20.301.482,40; listing 0; beban penjualan khusus engine 8.000.000.
- Piutang (K-90) per lokasi = dasar tagihan × (1 + porsi kena PPN × PPN) × hari piutang ÷ hari kalender: lokasi gedung perkantoran 879.255.898,62 × (1 + 100% × 11%) × 45 ÷ 31 = 1.416.736.520,51; lokasi pabrik 563.762.073,73 × (1 + 100% × 11%) × 60 ÷ 31 = 1.211.179.164,86; lokasi kawasan komersial 727.438.322,58 × (1 + 100% × 11%) × 40 ÷ 31 = 1.041.879.403,95. Cadangan akhir 41.907.347,91 − awal 41.733.071,79 = beban kerugian piutang 174.276,12.
- **Beban penjualan** = 0,00 + 0,00 + 20.301.482,40 + 0 + SDM JUAL 56.632.408,00 + penyusutan JUAL 0,00 + kerugian piutang 174.276,12 + khusus engine 8.000.000 = **85.108.166,52**.
- Beban umum tunai = jumlah dasar 57.500.000 × 1,01507412 = 58.366.761,90. **Beban umum** = 58.366.761,90 + SDM UMUM 160.974.880,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 9.000.000 + amortisasi dibayar di muka 6.000.000 + biaya bersama 5.000.000 = **240.341.641,90**.
- **Lain-lain** = laba pelepasan register 10.000.000,00 + lain-lain 0 − provisi 10.000.000 = **0,00**.
- **Laba usaha** = 2.380.708.104,57 − 1.801.392.887,30 − 85.108.166,52 − 240.341.641,90 + 0,00 = **253.865.408,85**.
- Penyusutan total (K-101) = register 68.500.000,00 + hak guna 25.340.483,41 + amortisasi pengembangan 729.890,96 = 94.570.374,37; EBITDA = 348.435.783,22.
- Beban keuangan = bunga kredit investasi 2.900.000.000 × 10% ÷ 12 = 24.166.666,67 + bunga rekening koran 0,00 × 12% ÷ 12 = 0,00 + bunga sewa 8.822.574,03 − pendapatan bunga 1.000.000 = **31.989.240,69**.
- **Laba sebelum pajak** = 253.865.408,85 − 31.989.240,69 = **221.876.168,16**.
- PPh (K-83): penghasilan kena pajak kumulatif = 300.719.638,37 + koreksi 12.000.000 − rugi fiskal awal 50.000.000 = 262.719.638,37; PPh tahun berjalan = max(0; itu) × 22% = 57.798.320,44; beban pajak kini = 57.798.320,44 − 8.105.563,45 = **49.692.756,99**.
- Pajak tangguhan (K-85): beban = 5.000.000 − -2.000.000 = 7.000.000.
- **Laba bersih** = 221.876.168,16 − 49.692.756,99 − 7.000.000 = **165.183.411,16**. Penghasilan komprehensif lain -12.000.000; laba komprehensif 153.183.411,16.

### 5.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran = (879.255.898,62 × 100% + 713.762.073,73 × 100% + 727.438.322,58 × 100% + penagihan ulang dinas 2.801.604,57) × 11% = 255.558.368,95.
- Overhead tunai engine (K-66) = pool 4–10 termasuk bagian bertarif 143.643.159,53 + dinas 5.907.731,38 + subkontraktor 67.502.428,98 + biaya lain 9.000.000 = 226.053.319,89.
- Dasar pembelian non-bahan = beban umum tunai 58.366.761,90 + overhead tunai engine 226.053.319,89 + pengiriman 0,00 + promosi 20.301.482,40 + listing 0 + khusus engine 8.000.000 = 312.721.564,19.
- PPN masukan = (bahan 102.965.709,04 + non-bahan 312.721.564,19 + capex register 0) × 11% × 90% = 41.153.040,05. Kapitalisasi pengembangan tidak masuk dasar.
- Setoran = saldo kurang bayar bulan lalu = 159.152.624,70. **Saldo PPN** = 159.152.624,70 + 255.558.368,95 − 41.153.040,05 − 159.152.624,70 = **214.405.328,90**.
- **Utang PPh** = -46.894.436,55 + 49.692.756,99 − PPh 25 40.000.000 − PPh 29 20.000.000 = **-57.201.679,56**.

### 5.12 Modal kerja (K-90..K-96)
- Utang usaha bahan = 102.965.709,04 × (1 + 11% × 90%) × 30 ÷ 31 = 109.509.013,77. Utang lain-lain = 312.721.564,19 × 1,099 × 20 ÷ 31 = 221.729.676,80. Akrual = (58.366.761,90 + 226.053.319,89) × 5 ÷ 31 = 45.874.206,74.
- Uang muka dinas = 5.907.731,38 × 5 ÷ 31 = 952.859,90. Liabilitas imbalan kerja = 293.000.000 + 9.000.000 − 0 + 12.000.000 = 314.000.000. Provisi = 15.000.000 + 10.000.000 − 0 = 25.000.000.
- **Aset modal kerja** = piutang 3.669.795.089,33 − cadangan 41.907.347,91 + persediaan 132.477.510,79 + aset kontrak 758.769.419,35 + uang muka dinas 952.859,90 + uang muka pemasok 10.000.000 + dibayar di muka 27.000.000 = **4.557.087.531,45**.
- **Liabilitas modal kerja** = utang bahan 109.509.013,77 + utang lain 221.729.676,80 + akrual 45.874.206,74 + THR 0,00 + gaji 212.051.974,19 + BPJS 39.712.787,10 + bonus 58.830.000,00 + imbalan kerja 314.000.000 + utang PPh -57.201.679,56 + saldo PPN 214.405.328,90 + provisi 25.000.000 + liabilitas kontrak 0,00 = **1.183.911.307,94**.

### 5.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 165.183.411,16 + penyusutan 94.570.374,37 + beban pajak tangguhan 7.000.000 − laba pelepasan 10.000.000,00 − kenaikan aset modal kerja (4.557.087.531,45 − 4.633.578.397,41) + kenaikan liabilitas modal kerja (1.183.911.307,94 − 2.245.702.437,45) − pengukuran kembali nonkas 12.000.000 = **-740.546.478,02**.
- **Investasi** = hasil pelepasan 150.000.000 − capex 0 − kapitalisasi pengembangan 11.678.255,36 = **138.321.744,64**.
- **Pendanaan sebelum rekening koran** = pencairan 0 − angsuran 50.000.000 − pokok sewa 21.177.425,97 + setoran modal 0 − dividen 400.000.000 = **-471.177.425,97**.
- Kas sebelum rekening koran = 2.162.212.853,47 + -740.546.478,02 + 138.321.744,64 + -471.177.425,97 = 1.088.810.694,12; di atas kas minimum, saldo rekening koran 0,00: tidak ada penarikan atau pelunasan. Saldo rekening koran akhir 0,00.
- **Pendanaan** = -471.177.425,97; arus kas bersih = -1.073.402.159,35; **kas akhir = 1.088.810.694,12**. Uji kas metode langsung: penerimaan 2.839.628.513,29 − pengeluaran 3.913.030.672,64 memberi kas akhir 1.088.810.694,12 (selisih 0,00).

### 5.14 Neraca (K-102)
- **Jumlah aset** = kas 1.088.810.694,12 + aset modal kerja 4.557.087.531,45 + aset tetap register (5.946.000.000 − 2.856.000.000,00) + AdP 0 + hak guna 861.576.435,82 + aset pengembangan 84.937.941,13 + pajak tangguhan -2.000.000 = **9.680.412.602,53**.
- **Jumlah liabilitas** = liabilitas modal kerja 1.183.911.307,94 + kredit investasi 2.850.000.000 + rekening koran 0,00 + liabilitas sewa 861.079.976,66 = **4.894.991.284,60**.
- **Ekuitas** = modal 2.300.000.000 + saldo laba (2.732.237.906,76 + 165.183.411,16 − 400.000.000 = 2.497.421.317,93) + akumulasi OCI -12.000.000 = **4.785.421.317,93**. Aset − liabilitas − ekuitas = 0,00.

## 6. Ringkasan pos laporan (sama dengan `kunci.csv`, dibulatkan)

| Pos | Label | Januari | Februari | Maret |
|---|---|---|---|---|
| L1.13.PPH_YTD | PPh badan tahun berjalan | 48.462.951 | 8.105.563 | 57.798.320 |
| L1.13.PPH | Beban PPh badan bulan ini | 48.462.951 | -40.357.388 | 49.692.757 |
| L1.13.PAJAK_TANGGUHAN | Beban (manfaat) pajak tangguhan | 2.000.000 | 3.000.000 | 7.000.000 |
| L1.13.UTANG_PPH | Utang (lebih bayar) PPh badan | 33.462.951 | -46.894.437 | -57.201.680 |
| L1.13.PPH_FINAL | Beban PPh final | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | Utang (dibayar di muka) PPh final | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | PPN keluaran | 236.556.861 | 215.556.886 | 255.558.369 |
| L1.13.DASAR_BELI_LAIN | Pembelian non-bahan kena PPN | 287.253.123 | 284.123.392 | 312.721.564 |
| L1.13.PPN_MASUKAN | PPN masukan | 71.123.910 | 56.404.261 | 41.153.040 |
| L1.13.SETOR_PPN | Setoran PPN | 120.000.000 | 165.432.951 | 159.152.625 |
| L1.13.SALDO_PPN | Saldo PPN kurang (lebih) bayar | 165.432.951 | 159.152.625 | 214.405.329 |
| L1.13.OCI_UKUR_ULANG | OCI pengukuran kembali imbalan kerja | 0 | 0 | -12.000.000 |
| L1.13.OCI_LINDUNG | OCI lindung nilai arus kas | 0 | 0 | 0 |
| L1.13.OCI | Penghasilan komprehensif lain | 0 | 0 | -12.000.000 |
| L1.13.AKUM_OCI | Akumulasi penghasilan komprehensif lain | 0 | 0 | -12.000.000 |
| L1.13.MODAL | Modal disetor | 2.000.000.000 | 2.300.000.000 | 2.300.000.000 |
| L1.13.SALDO_LABA | Saldo laba | 2.882.323.191 | 2.732.237.907 | 2.497.421.318 |
| L1.15.PENDAPATAN | Pendapatan bersih | 2.349.587.500 | 1.911.856.685 | 2.380.708.105 |
| L1.15.HPP | Beban pokok penjualan | 1.748.708.154 | 1.745.524.719 | 1.801.392.887 |
| L1.15.LABA_KOTOR | Laba kotor | 600.879.346 | 166.331.965 | 579.315.217 |
| L1.15.BEBAN_JUAL | Beban penjualan | 65.888.324 | 91.140.044 | 85.108.167 |
| L1.15.BEBAN_UMUM | Beban umum dan administrasi | 239.704.880 | 240.051.260 | 240.341.642 |
| L1.15.LAIN | Pendapatan (beban) lain-lain | -2.000.000 | 1.000.000 | 0 |
| L1.15.EBIT | Laba usaha | 293.286.142 | -163.859.339 | 253.865.409 |
| L1.15.PENY_TOTAL | Penyusutan | 63.202.747 | 96.245.978 | 94.570.374 |
| L1.15.EBITDA | Laba usaha sebelum penyusutan (EBITDA) | 356.488.890 | -67.613.360 | 348.435.783 |
| L1.15.KEUANGAN | Beban keuangan bersih | 27.000.000 | 23.583.333 | 31.989.241 |
| L1.15.LSP | Laba sebelum pajak | 266.286.142 | -187.442.672 | 221.876.168 |
| L1.15.LABA_BERSIH | Laba bersih | 215.823.191 | -150.085.284 | 165.183.411 |
| L1.15.LABA_KOMPREHENSIF | Laba komprehensif | 215.823.191 | -150.085.284 | 153.183.411 |
| L1.15.KAS | Kas dan setara kas | 3.286.853.069 | 2.162.212.853 | 1.088.810.694 |
| L1.15.MK_ASET | Aset modal kerja | 4.098.684.657 | 4.633.578.397 | 4.557.087.531 |
| L1.15.MK_LIAB | Liabilitas modal kerja | 2.847.310.697 | 2.245.702.437 | 1.183.911.308 |
| L1.15.TOTAL_ASET | Jumlah aset | 10.679.633.888 | 11.060.197.747 | 9.680.412.603 |
| L1.15.TOTAL_LIAB | Jumlah liabilitas | 5.797.310.697 | 6.027.959.840 | 4.894.991.285 |
| L1.15.EKUITAS | Ekuitas | 4.882.323.191 | 5.032.237.907 | 4.785.421.318 |
| L1.15.AK_OPERASI | Arus kas operasi | 1.344.151.979 | -1.187.341.306 | -740.546.478 |
| L1.15.AK_INVESTASI | Arus kas investasi | -307.298.910 | -157.298.910 | 138.321.745 |
| L1.15.AK_PENDANAAN_DASAR | Arus kas pendanaan sebelum rekening koran | -50.000.000 | 220.000.000 | -471.177.426 |
| L1.15.AK_PENDANAAN | Arus kas pendanaan | -350.000.000 | 220.000.000 | -471.177.426 |
| L1.15.ARUS_KAS_BERSIH | Arus kas bersih | 686.853.069 | -1.124.640.216 | -1.073.402.159 |

## 7. Pemeriksaan identitas (semua harus nol)

| Identitas | Januari | Februari | Maret |
|---|---|---|---|
| aset - liabilitas - ekuitas | 0 | 0 | 0 |
| kas tidak langsung - kas langsung | 0 | 0 | 0 |
| kas awal + arus kas bersih - kas akhir | 0 | 0 | 0 |
| mutasi stok bahan kimia kebersihan | 0 | 0 | 0 |
| mutasi saldo Rp bahan kimia kebersihan | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata bahan kimia kebersihan | 0 | 0 | 0 |
| nilai dipakai = biaya bahan semua lini bahan kimia kebersihan | 0 | 0 | 0 |
| mutasi stok material dan suku cadang | 0 | 0 | 0 |
| mutasi saldo Rp material dan suku cadang | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata material dan suku cadang | 0 | 0 | 0 |
| nilai dipakai = biaya bahan semua lini material dan suku cadang | 0 | 0 | 0 |
| mutasi liabilitas kontrak lokasi gedung perkantoran | 0 | 0 | 0 |
| neto = tagihan + kenaikan aset kontrak + diakui dari uang muka lokasi gedung perkantoran | 0 | 0 | 0 |
| mutasi liabilitas kontrak lokasi pabrik | 0 | 0 | 0 |
| neto = tagihan + kenaikan aset kontrak + diakui dari uang muka lokasi pabrik | 0 | 0 | 0 |
| mutasi liabilitas kontrak lokasi kawasan komersial | 0 | 0 | 0 |
| neto = tagihan + kenaikan aset kontrak + diakui dari uang muka lokasi kawasan komersial | 0 | 0 | 0 |
| mutasi saldo PPN | 0 | 0 | 0 |
| mutasi utang PPh | 0 | 0 | 0 |
| mutasi aset pengembangan | 0 | 0 | 0 |
| pool dasar - (alokasi + menganggur) | 0 | 0 | 0 |
| bagian bertarif - overhead mengikuti kegiatan | 0 | 0 | 0 |
| kontrol K-37: overhead lini + menganggur - (pool + bertarif) | 0 | 0 | 0 |
| kontrol K-37: upah lini + tenaga menganggur - SDM LANGSUNG | 0 | 0 | 0 |
| kontrol K-22: jam orang semua lini - jam dibutuhkan semua peran | 0 | 0 | 0 |
| kontrol K-28: SDM TL + SP - (pool 1 + pool 2 + kapitalisasi) | 0 | 0 | 0 |
| K-38: biaya semua lokasi - beban pokok semua lingkup | 0 | 0 | 0 |
| K-38: jam semua lokasi - jam orang semua lingkup | 0 | 0 | 0 |

84 butir, semua nol dalam pecahan penuh. Selain itu, di `tulis.py`: `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`; jumlah semua baris `AKUN:` (tanpa `IDLE`, `K8_BENCH`, dan `SALDO_LABA`) + saldo laba pembuka (kredit) − dividen kumulatif = nol tiap bulan; jumlah akun laba rugi = −(laba bersih kumulatif) + `IDLE` + `K8_BENCH`; `AKUN:UTANG_PPN` + `AKUN:PPN_MASUK` = −saldo PPN; `AKUN:UTANG_PPH` + `AKUN:PPH25` = −utang PPh.

## 8. Rincian per lokasi (K-38, tidak memengaruhi laporan)

| Bulan | Lokasi | Jam orang rencana | Biaya langsung | Pendapatan neto | Margin |
|---|---|---|---|---|---|
| Januari | gedung | 11.580,23 | 603.408.807,36 | 852.080.000,00 | 248.671.192,64 |
| Januari | pabrik | 9.785,19 | 504.427.702,89 | 684.600.000,00 | 180.172.297,11 |
| Januari | kawasan | 10.644,40 | 544.405.743,25 | 810.648.500,00 | 266.242.756,75 |
| Februari | gedung | 10.625,88 | 636.277.136,44 | 839.340.000,00 | 203.062.863,56 |
| Februari | pabrik | 8.960,82 | 528.305.898,40 | 668.760.000,00 | 140.454.101,60 |
| Februari | kawasan | 4.896,60 | 288.134.632,35 | 402.302.250,00 | 114.167.617,65 |
| Maret | gedung | 11.620,02 | 614.525.301,07 | 855.440.000,00 | 240.914.698,93 |
| Maret | pabrik | 9.861,54 | 521.336.090,76 | 696.930.000,00 | 175.593.909,24 |
| Maret | kawasan | 10.742,96 | 562.818.483,05 | 825.536.500,00 | 262.718.016,95 |

