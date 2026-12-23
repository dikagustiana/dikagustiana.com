# KUNCI PRD-23: skenario rekaan pabrik kabel, panel listrik, dan lampu

Kunci dihitung tangan dari `KEBIJAKAN.md` PRD-23 dan masukan yang sudah ditetapkan di `masukan/` (tidak diubah). Tidak ada rumus registry, skrip mesin, paket, folder `tertutup/`, atau keluaran mesin yang dibaca. Hitungan pendamping: `/home/claude/skenario_prd23/kunci/hitung.py` (presisi pecahan penuh, pembulatan hanya saat menulis). Angka di dokumen ini ditampilkan 2 desimal (titik ribuan, koma desimal).

## 1. Cerita bisnis

Pabrik rekaan yang membuat empat produk: **kabel instalasi** dan **kabel daya** (dijual per meter, harga mengikuti harga acuan tembaga), **panel listrik** (pesanan, per unit, dirakit teknisi) dan **lampu dan perlengkapan** (per unit, upah borongan). Enam stasiun berurutan: drawing dan annealing → stranding dan ekstrusi → uji dan rilis kabel (rute kabel); fabrikasi box panel → perakitan dan FAT panel (rute panel); perakitan lampu (rute lampu). Empat kanal: distributor listrik, kontraktor dan proyek, pabrik pengguna, daring. Horizon Januari–Maret 2027, semua bulan BP. Harga acuan tembaga naik 150.000 → 152.000 → 156.000 per kg; harga pesanan rod naik 146.000 → 148.500 → 152.500. Februari volume turun sehingga stranding dan ekstrusi di bawah kapasitas normal (ada beban kapasitas menganggur); Maret volume naik sehingga satu shift tambahan dibuka di stranding dan ekstrusi. Lini ekstrusi baru dibangun Januari–Februari dan siap pakai Maret; gudang drum disewa mulai Februari; kendaraan distribusi dilepas Maret; THR dibayar Maret; dividen Maret.

## 2. Angka masukan dalam bahasa biasa

| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 25 | 1.003000000 | 1.0650 |
| 2027-02 | 28 | 5 | 23 | 1.006009000 | 1.0650 |
| 2027-03 | 31 | 8 | 23 | 1.009027027 | 1.0650 |

Volume jual (meter/unit) per produk × kanal:

| Produk | Kanal | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|---|
| kabel instalasi | distributor listrik | 532.000 | 315.000 | 574.000 |
| kabel instalasi | kontraktor dan proyek | 152.000 | 90.000 | 164.000 |
| kabel instalasi | daring | 76.000 | 45.000 | 82.000 |
| kabel daya | distributor listrik | 9.300 | 4.800 | 9.900 |
| kabel daya | kontraktor dan proyek | 15.500 | 8.000 | 16.500 |
| kabel daya | pabrik pengguna | 6.200 | 3.200 | 6.600 |
| panel listrik | kontraktor dan proyek | 14 | 11 | 18 |
| panel listrik | pabrik pengguna | 10 | 7 | 12 |
| lampu dan perlengkapan | distributor listrik | 6.000 | 4.800 | 7.200 |
| lampu dan perlengkapan | kontraktor dan proyek | 2.000 | 1.600 | 2.400 |
| lampu dan perlengkapan | daring | 2.000 | 1.600 | 2.400 |

Harga daftar per unit (K-10a) = harga konversi + kg tembaga × harga acuan:

| Produk | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| kabel instalasi | 1.600 + 0.0225 × 150.000 = 4.975,00 | 1.600 + 0.0225 × 152.000 = 5.020,00 | 1.600 + 0.0225 × 156.000 = 5.110,00 |
| kabel daya | 32.000 + 0.573 × 150.000 = 117.950,00 | 32.000 + 0.573 × 152.000 = 119.096,00 | 32.000 + 0.573 × 156.000 = 121.388,00 |
| panel listrik | 52.000.000 + 0.0 × 150.000 = 52.000.000,00 | 52.000.000 + 0.0 × 152.000 = 52.000.000,00 | 52.000.000 + 0.0 × 156.000 = 52.000.000,00 |
| lampu dan perlengkapan | 105.000 + 0.0 × 150.000 = 105.000,00 | 105.000 + 0.0 × 152.000 = 105.000,00 | 105.000 + 0.0 × 156.000 = 105.000,00 |

Potongan kanal: distributor listrik 4%, kontraktor dan proyek 3%, pabrik pengguna 2%, daring 8%. Retur, afal, rute, reject, jam, resep, harga bahan, energi, pool, SDM, aset, sewa, pajak: persis seperti `masukan/isian.csv`; dirangkum per langkah di bawah.

Saldo pembuka 31 Des 2026: kas 2.500.000.000,00; piutang 14.920.000.000,00; persediaan bahan 3.242.320.000,00, WIP 1.250.000.000,00, barang jadi 2.442.500.000,00; aset tetap neto 8.062.000.000,00; pinjaman 5.500.000.000,00; saldo PPN kurang bayar 260.000.000,00; modal 8.000.000.000,00; saldo laba 9.714.120.000,00. Neraca pembuka seimbang (selisih 0,00).

## 3. Langkah hitung per bulan

### Januari 2027

**Rencana barang jadi dan alur unit (K-23, K-21a).**

| Produk | Jual | Target stok = jual bulan berikut × hari FG ÷ hari | Stok awal | Produksi | Stok akhir | Input produksi | Reject total |
|---|---|---|---|---|---|---|---|
| kabel instalasi | 760.000,00 | 450.000,00 × 7 ÷ 31 = 101.612,90 | 170.000,00 | 691.612,90 | 101.612,90 | 691.612,90 ÷ 0.970274 = 712.801,46 | 21.188,56 |
| kabel daya | 31.000,00 | 16.000,00 × 10 ÷ 31 = 5.161,29 | 10.000,00 | 26.161,29 | 5.161,29 | 26.161,29 ÷ 0.974215 = 26.853,70 | 692,41 |
| panel listrik | 24,00 | 18,00 × 5 ÷ 31 = 2,90 | 4,00 | 22,90 | 2,90 | 22,90 ÷ 0.970200 = 23,61 | 0,70 |
| lampu dan perlengkapan | 10.000,00 | 8.000,00 × 20 ÷ 31 = 5.161,29 | 6.500,00 | 8.661,29 | 5.161,29 | 8.661,29 ÷ 0.985000 = 8.793,19 | 131,90 |

Unit masuk / keluar stasiun (hanya stasiun yang dilewati):
- kabel instalasi: drawing dan annealing masuk 712.801,46, keluar 705.673,45; stranding dan ekstrusi masuk 705.673,45, keluar 695.088,34; uji dan rilis kabel masuk 695.088,34, keluar 691.612,90
- kabel daya: drawing dan annealing masuk 26.853,70, keluar 26.638,87; stranding dan ekstrusi masuk 26.638,87, keluar 26.319,21; uji dan rilis kabel masuk 26.319,21, keluar 26.161,29
- panel listrik: fabrikasi box panel masuk 23,61, keluar 23,37; perakitan dan FAT panel masuk 23,37, keluar 22,90
- lampu dan perlengkapan: perakitan lampu masuk 8.793,19, keluar 8.661,29

**Kapasitas, jam, utilitas, shift (K-20, K-22, K-22a).**

| Stasiun | Jam kotor | Persen henti | Jam tersedia | Jam mesin | Jam orang | Utilisasi | Shift dibuka | Biaya shift | Operator |
|---|---|---|---|---|---|---|---|---|---|
| drawing dan annealing | 1.050,00 | 6.429% | 982,50 | 297,82 | 1.258,17 | 30.31% | 0 | 0,00 | 12 |
| stranding dan ekstrusi | 1.575,00 | 11.81% | 1.389,00 | 1.222,32 | 3.666,96 | 88% | 0 | 0,00 | 27 |
| uji dan rilis kabel | 700,00 | 5% | 665,00 | 152,68 | 819,26 | 22.96% | 0 | 0,00 | 8 |
| fabrikasi box panel | 200,00 | 11% | 178,00 | 118,03 | 472,13 | 66.31% | 0 | 0,00 | 6 |
| perakitan dan FAT panel | 200,00 | 5% | 190,00 | 46,74 | 1.495,72 | 24.6% | 0 | 0,00 | 14 |
| perakitan lampu | 400,00 | 6.5% | 374,00 | 109,91 | 1.318,98 | 29.39% | 0 | 0,00 | 12 |

Utilisasi penentu = 88%; faktor serap = min(1; 0.880000 ÷ 0,85) = 1.000000. Jam mesin per produk: kabel instalasi 793,75, kabel daya 879,08, panel listrik 164,77, lampu dan perlengkapan 109,91. Jam orang per produk: kabel instalasi 3.175,62, kabel daya 2.568,77, panel listrik 1.967,85, lampu dan perlengkapan 1.318,98.

**Bahan (K-24..K-27).** Pemakaian = basis × resep × (1 + selisih); pembelian = pemakaian + target − stok awal; harga rata-rata tertimbang.

| Bahan | Basis | Harga landed | Pemakaian | Target stok | Stok awal | Beli (satuan) | Beli (Rp) | Harga rata | Pemakaian (Rp) | Saldo akhir (Rp) |
|---|---|---|---|---|---|---|---|---|---|---|
| rod tembaga | MASUK | 146.893,79 | 28.424,10 | 23.643,25 × 10 ÷ 31 = 7.626,85 | 10.500,00 | 25.550,95 | 3.753.276.017,04 | 146.779,10 | 4.172.063.230,56 | 1.119.462.786,48 |
| compound insulasi dan selubung | MASUK | 22.357,07 | 22.871,60 | 19.017,83 × 20 ÷ 31 = 12.269,57 | 16.500,00 | 18.641,16 | 416.761.776,40 | 22.330,27 | 510.729.000,75 | 273.982.775,64 |
| komponen panel | BAGUS | 214.350,00 | 2.914,66 | 2.602,97 × 30 ÷ 31 = 2.519,00 | 3.000,00 | 2.433,66 | 521.655.743,68 | 216.365,22 | 630.632.014,72 | 545.023.728,96 |
| pelat baja | MASUK | 14.371,86 | 875,34 | 781,73 × 20 ÷ 31 = 504,34 | 2.900,00 | 0,00 | 0,00 | 14.200,00 | 12.429.780,36 | 28.750.219,64 |
| cat | PROSES | 66.666,67 | 329,12 | 371,10 × 30 ÷ 31 = 359,13 | 240,00 | 448,25 | 29.883.563,04 | 66.434,19 | 21.864.962,81 | 23.858.600,23 |
| komponen lampu | MASUK | 11.969,85 | 28.419,58 | 37.439,15 × 30 ÷ 31 = 36.231,44 | 40.000,00 | 24.651,02 | 295.069.035,86 | 11.926,63 | 338.949.951,45 | 432.119.084,41 |
| kemasan dan drum | BAGUS | 355.000,00 | 594,26 | 570,60 × 20 ÷ 31 = 368,13 | 420,00 | 542,39 | 192.547.208,27 | 355.000,00 | 210.961.612,90 | 130.685.595,36 |

Pemakaian per produk × bahan (sesudah selisih): kabel instalasi/rod tembaga 14.506,40; kabel instalasi/compound insulasi dan selubung 11.778,33; kabel instalasi/kemasan dan drum 345,81; kabel daya/rod tembaga 13.917,70; kabel daya/compound insulasi dan selubung 11.093,26; kabel daya/kemasan dan drum 52,32; panel listrik/komponen panel 2.914,66; panel listrik/pelat baja 875,34; panel listrik/cat 147,24; panel listrik/kemasan dan drum 22,90; lampu dan perlengkapan/cat 181,89; lampu dan perlengkapan/komponen lampu 28.419,58; lampu dan perlengkapan/kemasan dan drum 173,23.

**Pool overhead (K-29..K-32).**

| Pool | Nilai (dasar) | Bagian gerak | Variabel | Tetap | Tetap terserap | Menganggur |
|---|---|---|---|---|---|---|
| SDM tidak langsung | 151.782.507,80 | 0,00 | 0,00 | 151.782.507,80 | 151.782.507,80 | 0,00 |
| staf pabrik | 197.017.120,50 | 0,00 | 0,00 | 197.017.120,50 | 197.017.120,50 | 0,00 |
| penyusutan pabrik | 158.333.333,33 | 0,00 | 0,00 | 158.333.333,33 | 158.333.333,33 | 0,00 |
| listrik pabrik | 70.210.000,00 | 17.580.251,29 | 35.105.000,00 | 35.105.000,00 | 35.105.000,00 | 0,00 |
| air dan utilitas | 12.036.000,00 | 2.344.033,51 | 3.610.800,00 | 8.425.200,00 | 8.425.200,00 | 0,00 |
| pemeliharaan mesin | 45.135.000,00 | 7.813.445,02 | 18.054.000,00 | 27.081.000,00 | 27.081.000,00 | 0,00 |
| pemeliharaan bangunan | 12.036.000,00 | 0,00 | 0,00 | 12.036.000,00 | 12.036.000,00 | 0,00 |
| rumah tangga pabrik | 15.045.000,00 | 0,00 | 0,00 | 15.045.000,00 | 15.045.000,00 | 0,00 |
| mutu dan sanitasi | 25.075.000,00 | 0,00 | 0,00 | 25.075.000,00 | 25.075.000,00 | 0,00 |
| asuransi pabrik | 14.042.000,00 | 0,00 | 0,00 | 14.042.000,00 | 14.042.000,00 | 0,00 |

Jam mesin semua produk = 1.947,52; bagian gerak = tarif × jam × indeks inflasi. Beban kapasitas menganggur = 0,00. Pool 3 = penyusutan PABRIK aset tetap + aset hak guna = 158.333.333,33.

**Upah langsung (K-33), energi (K-28), biaya produk (K-34, K-35).**

Biaya SDM LANGSUNG = 626.615.874,06; upah harian/borongan (bagian 1) = 21.836.454,06; biaya shift = 0,00; sisa dibagi jam orang = 604.779.420,00.

| Produk | Bahan | Upah b1 | Upah b2 (shift) | Upah b3 | Energi | Overhead pool | Overhead gerak | Biaya produksi | WIP awal | WIP akhir | Biaya selesai | Biaya/unit | HPP | FG akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| kabel instalasi | 2.515.011.034,84 | 0,00 | 0,00 | 212.656.374,99 | 56.828.296,64 | 277.365.999,53 | 11.305.028,03 | 3.073.166.734,04 | 290.000.000,00 | 297.403.232,33 | 3.065.763.501,72 | (722.500.000,00 + 3.065.763.501,72) ÷ (170.000,00 + 691.612,90) = 4.396,71 | 3.341.500.864,86 | 446.762.636,86 |
| kabel daya | 2.309.117.002,92 | 0,00 | 0,00 | 172.018.969,42 | 55.636.005,08 | 244.211.407,84 | 12.520.406,87 | 2.793.503.792,13 | 480.000.000,00 | 450.565.127,76 | 2.822.938.664,37 | (1.040.000.000,00 + 2.822.938.664,37) ÷ (10.000,00 + 26.161,29) = 106.825,24 | 3.311.582.565,97 | 551.356.098,39 |
| panel listrik | 660.973.880,35 | 13.073.393,58 | 0,00 | 131.778.181,25 | 5.898.396,05 | 106.898.979,16 | 2.346.821,64 | 920.969.652,04 | 440.000.000,00 | 445.630.476,79 | 915.339.175,24 | (160.000.000,00 + 915.339.175,24) ÷ (4,00 + 22,90) = 39.970.640,81 | 959.295.379,36 | 116.043.795,89 |
| lampu dan perlengkapan | 412.528.635,44 | 8.763.060,48 | 0,00 | 88.325.894,33 | 6.298.273,79 | 72.235.575,10 | 1.565.473,27 | 589.716.912,41 | 40.000.000,00 | 38.046.252,41 | 591.670.660,00 | (520.000.000,00 + 591.670.660,00) ÷ (6.500,00 + 8.661,29) = 73.322,96 | 733.229.584,26 | 378.441.075,74 |

**Pendapatan (K-10..K-16).**

| Produk | Kanal | Kotor | Potongan | Retur | Neto |
|---|---|---|---|---|---|
| kabel instalasi | distributor listrik | 2.646.700.000,00 | 105.868.000,00 | 12.704.160,00 | 2.528.127.840,00 |
| kabel instalasi | kontraktor dan proyek | 756.200.000,00 | 22.686.000,00 | 0,00 | 733.514.000,00 |
| kabel instalasi | daring | 378.100.000,00 | 30.248.000,00 | 6.957.040,00 | 340.894.960,00 |
| kabel daya | distributor listrik | 1.096.935.000,00 | 43.877.400,00 | 3.159.172,80 | 1.049.898.427,20 |
| kabel daya | kontraktor dan proyek | 1.828.225.000,00 | 54.846.750,00 | 3.546.756,50 | 1.769.831.493,50 |
| kabel daya | pabrik pengguna | 731.290.000,00 | 14.625.800,00 | 0,00 | 716.664.200,00 |
| panel listrik | kontraktor dan proyek | 728.000.000,00 | 21.840.000,00 | 0,00 | 706.160.000,00 |
| panel listrik | pabrik pengguna | 520.000.000,00 | 10.400.000,00 | 0,00 | 509.600.000,00 |
| lampu dan perlengkapan | distributor listrik | 630.000.000,00 | 25.200.000,00 | 12.096.000,00 | 592.704.000,00 |
| lampu dan perlengkapan | kontraktor dan proyek | 210.000.000,00 | 6.300.000,00 | 2.037.000,00 | 201.663.000,00 |
| lampu dan perlengkapan | daring | 210.000.000,00 | 16.800.000,00 | 7.728.000,00 | 185.472.000,00 |

Afal: kabel instalasi 21.188,56 × 0.9 × 2.600 = 49.581.225,81; kabel daya 692,41 × 0.9 × 66.000 = 41.129.231,85; panel listrik 0,70 × 0.0 × 0 = 0,00; lampu dan perlengkapan 131,90 × 0.3 × 6.000 = 237.416,08.

**Laba rugi (K-100).**

- Pendapatan bersih = neto 9.334.529.920,70 + afal 90.947.873,74 = **9.425.477.794,44**
- Beban pokok = HPP produk 8.345.608.394,45 + menganggur 0,00 = **8.345.608.394,45**
- Beban penjualan = kirim 60.351.180,00 + komisi 34.111.684,94 + promosi 35.105.000,00 + listing 8.000.000,00 + SDM JUAL 151.732.112,00 + penyusutan JUAL 6.250.000,00 + kerugian piutang 17.591.113,75 = **313.141.090,68**
- Beban umum = beban tunai 44.132.000,00 + SDM UMUM 189.395.480,40 + penyusutan UMUM 1.666.666,67 + imbalan 12.000.000,00 + amortisasi dibayar di muka 5.666.666,67 = **252.860.813,73**
- Lain-lain = laba pelepasan 0,00 + input 0,00 = **0,00**; laba usaha **513.867.495,58**; penyusutan total 166.250.000,00; EBITDA 680.117.495,58
- Beban keuangan = bunga kredit investasi 4.000.000.000,00 × 10.5% ÷ 12 = 35.000.000,00 + rekening koran 1.500.000.000,00 × 13% ÷ 12 = 16.250.000,00 + bunga sewa 0,00 − pendapatan bunga 800.000,00 = **50.450.000,00**
- Laba sebelum pajak **463.417.495,58**; PKP kumulatif 468.417.495,58; PPh tahun berjalan 103.051.849,03; beban pajak kini **103.051.849,03**; laba bersih **360.365.646,55**

**SDM (K-51..K-58).**

| Kelompok | Dasar upah | Gaji | Upah harian+shift | THR | Bonus | BPJS | Total | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.591.250,00 | 483.084.000,00 | 21.836.454,06 | 37.275.000,00 | 37.275.000,00 | 47.145.420,00 | 626.615.874,06 | 81.438.782,91 | 15.208.200,00 | 352.275.000,00 |
| TIDAK_LANGSUNG | 5.218.500,00 | 120.547.350,00 | 0,00 | 9.567.250,00 | 9.567.250,00 | 12.100.657,80 | 151.782.507,80 | 19.443.120,97 | 3.903.438,00 | 90.367.250,00 |
| STAF_PABRIK | 10.330.500,00 | 154.957.500,00 | 0,00 | 12.913.125,00 | 12.913.125,00 | 16.233.370,50 | 197.017.120,50 | 24.993.145,16 | 5.236.571,13 | 122.013.125,00 |
| JUAL | 8.520.000,00 | 119.280.000,00 | 0,00 | 9.940.000,00 | 9.940.000,00 | 12.572.112,00 | 151.732.112,00 | 19.238.709,68 | 4.055.520,00 | 93.940.000,00 |
| UMUM | 12.460.500,00 | 149.526.000,00 | 0,00 | 12.460.500,00 | 12.460.500,00 | 14.948.480,40 | 189.395.480,40 | 24.117.096,77 | 4.822.090,45 | 117.760.500,00 |

**Pajak dan modal kerja (K-80..K-96).**

- PPN keluaran = (neto 9.334.529.920,70 + afal 90.947.873,74) × 11% = 1.036.802.557,39
- Dasar pembelian non-bahan = beban umum tunai 44.132.000,00 + pool 4–10 221.316.729,81 + energi 124.660.971,56 + kirim 60.351.180,00 + promosi 35.105.000,00 + listing 8.000.000,00 = 493.565.881,37
- PPN masukan = (bahan 5.209.193.344,28 + non-bahan 493.565.881,37 + capex 900.000.000,00) × 11% × 95% = 689.988.339,08
- Saldo PPN = 260.000.000,00 + 1.036.802.557,39 − 689.988.339,08 − setoran 260.000.000,00 = **346.814.218,31**
- Utang PPh = 0,00 + 103.051.849,03 − PPh 25 60.000.000,00 = **43.051.849,03**
- Piutang per kanal = neto × 1,11 × DSO ÷ hari: distributor listrik 4.170.730.267,20 → 6.720.257.317,63 (cadangan 67.202.573,18); kontraktor dan proyek 3.411.168.493,50 → 7.328.510.376,36 (cadangan 146.570.207,53); pabrik pengguna 1.226.264.200,00 → 1.975.867.638,39 (cadangan 19.758.676,38); daring 526.366.960,00 → 131.931.331,59 (cadangan 659.656,66)
- Utang bahan 5.567.955.531,05; utang lain 351.705.494,18; akrual 62.920.919,58; utang gaji 169.230.855,49; utang BPJS 33.225.819,58; utang THR 776.355.875,00; utang bonus 82.155.875,00; imbalan kerja 532.000.000,00
- Aset modal kerja = piutang 16.156.566.663,97 − cadangan 234.191.113,75 + bahan 2.553.882.790,73 + WIP 1.231.645.089,30 + FG 1.492.603.606,88 + dibayar di muka 62.333.333,33 = **21.262.840.370,46**
- Liabilitas modal kerja (PPN dan PPh bertanda) = **7.965.416.437,22**

**Arus kas dan neraca (K-102, K-103).**

- Operasi = laba bersih 360.365.646,55 + penyusutan 166.250.000,00 − laba pelepasan 0,00 − kenaikan aset MK -395.379.629,54 + kenaikan liabilitas MK -1.040.683.562,78 = **-118.688.286,69**
- Investasi = hasil pelepasan 0,00 − capex 900.000.000,00 = **-900.000.000,00**
- Pendanaan sebelum revolver = cair 1.000.000.000,00 − angsuran 80.000.000,00 − pokok sewa 0,00 − dividen 0,00 = **920.000.000,00**
- Kas sebelum revolver = 2.500.000.000,00 + -118.688.286,69 + -900.000.000,00 + 920.000.000,00 = 2.401.311.713,31; kas minimum 1.000.000.000,00; revolver -1.401.311.713,31; pendanaan **-481.311.713,31**; kas akhir **1.000.000.000,00** (cek metode langsung: 1.000.000.000,00)
- Aset tetap: harga 19.180.000.000,00, akumulasi 11.284.250.000,00, AdP 900.000.000,00; aset hak guna 0,00; liabilitas sewa 0,00; pinjaman kredit investasi 4.920.000.000,00, rekening koran 98.688.286,69
- Jumlah aset **31.058.590.370,46** = liabilitas 12.984.104.723,91 + ekuitas 18.074.485.646,55 (modal 8.000.000.000,00 + saldo laba 9.714.120.000,00 + 360.365.646,55 − dividen 0,00 = 10.074.485.646,55)

### Februari 2027

**Rencana barang jadi dan alur unit (K-23, K-21a).**

| Produk | Jual | Target stok = jual bulan berikut × hari FG ÷ hari | Stok awal | Produksi | Stok akhir | Input produksi | Reject total |
|---|---|---|---|---|---|---|---|
| kabel instalasi | 450.000,00 | 820.000,00 × 7 ÷ 28 = 205.000,00 | 101.612,90 | 553.387,10 | 205.000,00 | 553.387,10 ÷ 0.970274 = 570.340,91 | 16.953,81 |
| kabel daya | 16.000,00 | 33.000,00 × 10 ÷ 28 = 11.785,71 | 5.161,29 | 22.624,42 | 11.785,71 | 22.624,42 ÷ 0.974215 = 23.223,22 | 598,80 |
| panel listrik | 18,00 | 30,00 × 5 ÷ 28 = 5,36 | 2,90 | 20,45 | 5,36 | 20,45 ÷ 0.970200 = 21,08 | 0,63 |
| lampu dan perlengkapan | 8.000,00 | 12.000,00 × 20 ÷ 28 = 8.571,43 | 5.161,29 | 11.410,14 | 8.571,43 | 11.410,14 ÷ 0.985000 = 11.583,90 | 173,76 |

Unit masuk / keluar stasiun (hanya stasiun yang dilewati):
- kabel instalasi: drawing dan annealing masuk 570.340,91, keluar 564.637,50; stranding dan ekstrusi masuk 564.637,50, keluar 556.167,94; uji dan rilis kabel masuk 556.167,94, keluar 553.387,10
- kabel daya: drawing dan annealing masuk 23.223,22, keluar 23.037,44; stranding dan ekstrusi masuk 23.037,44, keluar 22.760,99; uji dan rilis kabel masuk 22.760,99, keluar 22.624,42
- panel listrik: fabrikasi box panel masuk 21,08, keluar 20,87; perakitan dan FAT panel masuk 20,87, keluar 20,45
- lampu dan perlengkapan: perakitan lampu masuk 11.583,90, keluar 11.410,14

**Kapasitas, jam, utilitas, shift (K-20, K-22, K-22a).**

| Stasiun | Jam kotor | Persen henti | Jam tersedia | Jam mesin | Jam orang | Utilisasi | Shift dibuka | Biaya shift | Operator |
|---|---|---|---|---|---|---|---|---|---|
| drawing dan annealing | 966,00 | 6.553% | 902,70 | 249,88 | 1.032,76 | 27.68% | 0 | 0,00 | 12 |
| stranding dan ekstrusi | 1.449,00 | 12.14% | 1.273,08 | 1.019,04 | 3.057,13 | 80.05% | 0 | 0,00 | 27 |
| uji dan rilis kabel | 644,00 | 5% | 611,80 | 126,42 | 672,54 | 20.66% | 0 | 0,00 | 8 |
| fabrikasi box panel | 184,00 | 11.43% | 162,96 | 105,41 | 421,64 | 64.69% | 0 | 0,00 | 6 |
| perakitan dan FAT panel | 184,00 | 5% | 174,80 | 41,74 | 1.335,77 | 23.88% | 0 | 0,00 | 14 |
| perakitan lampu | 368,00 | 6.717% | 343,28 | 144,80 | 1.737,58 | 42.18% | 0 | 0,00 | 12 |

Utilisasi penentu = 80.05%; faktor serap = min(1; 0.800454 ÷ 0,85) = 0.941710. Jam mesin per produk: kabel instalasi 635,11, kabel daya 760,23, panel listrik 147,15, lampu dan perlengkapan 144,80. Jam orang per produk: kabel instalasi 2.540,94, kabel daya 2.221,49, panel listrik 1.757,41, lampu dan perlengkapan 1.737,58.

**Bahan (K-24..K-27).** Pemakaian = basis × resep × (1 + selisih); pembelian = pemakaian + target − stok awal; harga rata-rata tertimbang.

| Bahan | Basis | Harga landed | Pemakaian | Target stok | Stok awal | Beli (satuan) | Beli (Rp) | Harga rata | Pemakaian (Rp) | Saldo akhir (Rp) |
|---|---|---|---|---|---|---|---|---|---|---|
| rod tembaga | MASUK | 149.398,80 | 23.643,25 | 33.732,27 × 10 ÷ 28 = 12.047,24 | 7.626,85 | 28.063,63 | 4.192.672.913,06 | 148.838,98 | 3.519.037.055,50 | 1.793.098.644,04 |
| compound insulasi dan selubung | MASUK | 22.357,07 | 19.017,83 | 27.136,41 × 20 ÷ 28 = 19.383,15 | 12.269,57 | 26.131,41 | 584.221.818,75 | 22.348,51 | 425.020.092,14 | 433.184.502,26 |
| komponen panel | BAGUS | 214.350,00 | 2.602,97 | 3.751,82 × 30 ÷ 28 = 4.019,81 | 2.519,00 | 4.103,78 | 879.644.870,99 | 215.116,49 | 559.940.811,01 | 864.727.788,93 |
| pelat baja | MASUK | 14.371,86 | 781,73 | 1.126,75 × 20 ÷ 28 = 804,82 | 2.024,66 | 0,00 | 0,00 | 14.200,00 | 11.100.519,14 | 17.649.700,50 |
| cat | PROSES | 66.666,67 | 371,10 | 424,11 × 30 ÷ 28 = 454,40 | 359,13 | 466,37 | 31.091.284,13 | 66.565,53 | 24.702.626,04 | 30.247.258,32 |
| komponen lampu | MASUK | 11.969,85 | 37.439,15 | 36.652,87 × 30 ÷ 28 = 39.270,93 | 36.231,44 | 40.478,65 | 484.523.317,91 | 11.949,44 | 447.376.833,66 | 469.265.568,66 |
| kemasan dan drum | BAGUS | 355.000,00 | 570,60 | 716,69 × 20 ÷ 28 = 511,92 | 368,13 | 714,39 | 253.609.500,10 | 355.000,00 | 202.562.672,81 | 181.732.422,65 |

Pemakaian per produk × bahan (sesudah selisih): kabel instalasi/rod tembaga 11.607,15; kabel instalasi/compound insulasi dan selubung 9.424,31; kabel instalasi/kemasan dan drum 276,69; kabel daya/rod tembaga 12.036,10; kabel daya/compound insulasi dan selubung 9.593,51; kabel daya/kemasan dan drum 45,25; panel listrik/komponen panel 2.602,97; panel listrik/pelat baja 781,73; panel listrik/cat 131,49; panel listrik/kemasan dan drum 20,45; lampu dan perlengkapan/cat 239,61; lampu dan perlengkapan/komponen lampu 37.439,15; lampu dan perlengkapan/kemasan dan drum 228,20.

**Pool overhead (K-29..K-32).**

| Pool | Nilai (dasar) | Bagian gerak | Variabel | Tetap | Tetap terserap | Menganggur |
|---|---|---|---|---|---|---|
| SDM tidak langsung | 151.782.507,80 | 0,00 | 0,00 | 151.782.507,80 | 142.935.156,43 | 8.847.351,37 |
| staf pabrik | 197.017.120,50 | 0,00 | 0,00 | 197.017.120,50 | 185.533.058,75 | 11.484.061,75 |
| penyusutan pabrik | 179.739.492,37 | 0,00 | 0,00 | 179.739.492,37 | 169.262.537,76 | 10.476.954,61 |
| listrik pabrik | 70.420.630,00 | 15.276.912,07 | 35.210.315,00 | 35.210.315,00 | 33.157.917,57 | 2.052.397,43 |
| air dan utilitas | 12.072.108,00 | 2.036.921,61 | 3.621.632,40 | 8.450.475,60 | 7.957.900,22 | 492.575,38 |
| pemeliharaan mesin | 45.270.405,00 | 6.789.738,70 | 18.108.162,00 | 27.162.243,00 | 25.578.964,98 | 1.583.278,02 |
| pemeliharaan bangunan | 12.072.108,00 | 0,00 | 0,00 | 12.072.108,00 | 11.368.428,88 | 703.679,12 |
| rumah tangga pabrik | 15.090.135,00 | 0,00 | 0,00 | 15.090.135,00 | 14.210.536,10 | 879.598,90 |
| mutu dan sanitasi | 25.150.225,00 | 0,00 | 0,00 | 25.150.225,00 | 23.684.226,84 | 1.465.998,16 |
| asuransi pabrik | 14.084.126,00 | 0,00 | 0,00 | 14.084.126,00 | 13.263.167,03 | 820.958,97 |

Jam mesin semua produk = 1.687,30; bagian gerak = tarif × jam × indeks inflasi. Beban kapasitas menganggur = 38.806.853,71. Pool 3 = penyusutan PABRIK aset tetap + aset hak guna = 179.739.492,37.

**Upah langsung (K-33), energi (K-28), biaya produk (K-34, K-35).**

Biaya SDM LANGSUNG = 627.998.930,67; upah harian/borongan (bagian 1) = 23.219.510,67; biaya shift = 0,00; sisa dibagi jam orang = 604.779.420,00.

| Produk | Bahan | Upah b1 | Upah b2 (shift) | Upah b3 | Energi | Overhead pool | Overhead gerak | Biaya produksi | WIP awal | WIP akhir | Biaya selesai | Biaya/unit | HPP | FG akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| kabel instalasi | 2.036.442.010,72 | 0,00 | 0,00 | 186.100.064,59 | 45.607.000,80 | 246.197.017,58 | 9.072.741,10 | 2.523.418.834,79 | 297.403.232,33 | 270.366.303,73 | 2.550.455.763,39 | (446.762.636,86 + 2.550.455.763,39) ÷ (101.612,90 + 553.387,10) = 4.575,91 | 2.059.157.679,56 | 938.060.720,69 |
| kabel daya | 2.021.904.687,61 | 0,00 | 0,00 | 162.703.497,09 | 48.258.658,07 | 235.310.904,08 | 10.860.198,05 | 2.479.037.944,90 | 450.565.127,76 | 442.685.347,30 | 2.486.917.725,36 | (551.356.098,39 + 2.486.917.725,36) ÷ (5.161,29 + 22.624,42) = 109.346,62 | 1.749.545.852,24 | 1.288.727.971,51 |
| panel listrik | 587.055.136,78 | 11.675.303,30 | 0,00 | 128.713.921,12 | 5.283.414,68 | 101.765.071,12 | 2.102.136,21 | 836.594.983,21 | 445.630.476,79 | 448.175.883,86 | 834.049.576,14 | (116.043.795,89 + 834.049.576,14) ÷ (2,90 + 20,45) = 40.676.780,45 | 732.182.048,17 | 217.911.323,86 |
| lampu dan perlengkapan | 544.338.775,19 | 11.544.207,37 | 0,00 | 127.261.937,19 | 8.322.058,78 | 100.619.011,19 | 2.068.497,02 | 794.154.486,75 | 38.046.252,41 | 56.725.320,48 | 775.475.418,68 | (378.441.075,74 + 775.475.418,68) ÷ (5.161,29 + 11.410,14) = 69.632,89 | 557.063.135,24 | 596.853.359,18 |

**Pendapatan (K-10..K-16).**

| Produk | Kanal | Kotor | Potongan | Retur | Neto |
|---|---|---|---|---|---|
| kabel instalasi | distributor listrik | 1.581.300.000,00 | 63.252.000,00 | 7.590.240,00 | 1.510.457.760,00 |
| kabel instalasi | kontraktor dan proyek | 451.800.000,00 | 13.554.000,00 | 0,00 | 438.246.000,00 |
| kabel instalasi | daring | 225.900.000,00 | 18.072.000,00 | 4.156.560,00 | 203.671.440,00 |
| kabel daya | distributor listrik | 571.660.800,00 | 22.866.432,00 | 1.646.383,10 | 547.147.984,90 |
| kabel daya | kontraktor dan proyek | 952.768.000,00 | 28.583.040,00 | 1.848.369,92 | 922.336.590,08 |
| kabel daya | pabrik pengguna | 381.107.200,00 | 7.622.144,00 | 0,00 | 373.485.056,00 |
| panel listrik | kontraktor dan proyek | 572.000.000,00 | 17.160.000,00 | 0,00 | 554.840.000,00 |
| panel listrik | pabrik pengguna | 364.000.000,00 | 7.280.000,00 | 0,00 | 356.720.000,00 |
| lampu dan perlengkapan | distributor listrik | 504.000.000,00 | 20.160.000,00 | 9.676.800,00 | 474.163.200,00 |
| lampu dan perlengkapan | kontraktor dan proyek | 168.000.000,00 | 5.040.000,00 | 1.629.600,00 | 161.330.400,00 |
| lampu dan perlengkapan | daring | 168.000.000,00 | 13.440.000,00 | 6.182.400,00 | 148.377.600,00 |

Afal: kabel instalasi 16.953,81 × 0.9 × 2.600 = 39.671.918,32; kabel daya 598,80 × 0.9 × 66.000 = 35.568.779,95; panel listrik 0,63 × 0.0 × 0 = 0,00; lampu dan perlengkapan 173,76 × 0.3 × 6.000 = 312.765,21.

**Laba rugi (K-100).**

- Pendapatan bersih = neto 5.690.776.030,98 + afal 75.553.463,48 = **5.766.329.494,45**
- Beban pokok = HPP produk 5.097.948.715,20 + menganggur 38.806.853,71 = **5.136.755.568,91**
- Beban penjualan = kirim 35.638.370,00 + komisi 20.767.529,90 + promosi 35.210.315,00 + listing 8.000.000,00 + SDM JUAL 151.732.112,00 + penyusutan JUAL 6.250.000,00 + kerugian piutang -76.717.252,98 = **180.881.073,92**
- Beban umum = beban tunai 44.264.396,00 + SDM UMUM 189.395.480,40 + penyusutan UMUM 1.666.666,67 + imbalan 12.000.000,00 + amortisasi dibayar di muka 5.666.666,67 = **252.993.209,73**
- Lain-lain = laba pelepasan 0,00 + input 3.000.000,00 = **3.000.000,00**; laba usaha **198.699.641,89**; penyusutan total 187.656.159,03; EBITDA 386.355.800,93
- Beban keuangan = bunga kredit investasi 4.920.000.000,00 × 10.5% ÷ 12 = 43.050.000,00 + rekening koran 98.688.286,69 × 13% ÷ 12 = 1.069.123,11 + bunga sewa 0,00 − pendapatan bunga 800.000,00 = **43.319.123,11**
- Laba sebelum pajak **155.380.518,79**; PKP kumulatif 628.798.014,37; PPh tahun berjalan 138.335.563,16; beban pajak kini **35.283.714,13**; laba bersih **120.096.804,65**

**SDM (K-51..K-58).**

| Kelompok | Dasar upah | Gaji | Upah harian+shift | THR | Bonus | BPJS | Total | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.591.250,00 | 483.084.000,00 | 23.219.510,67 | 37.275.000,00 | 37.275.000,00 | 47.145.420,00 | 627.998.930,67 | 90.411.341,19 | 16.837.650,00 | 389.550.000,00 |
| TIDAK_LANGSUNG | 5.218.500,00 | 120.547.350,00 | 0,00 | 9.567.250,00 | 9.567.250,00 | 12.100.657,80 | 151.782.507,80 | 21.526.312,50 | 4.321.663,50 | 99.934.500,00 |
| STAF_PABRIK | 10.330.500,00 | 154.957.500,00 | 0,00 | 12.913.125,00 | 12.913.125,00 | 16.233.370,50 | 197.017.120,50 | 27.670.982,14 | 5.797.632,32 | 134.926.250,00 |
| JUAL | 8.520.000,00 | 119.280.000,00 | 0,00 | 9.940.000,00 | 9.940.000,00 | 12.572.112,00 | 151.732.112,00 | 21.300.000,00 | 4.490.040,00 | 103.880.000,00 |
| UMUM | 12.460.500,00 | 149.526.000,00 | 0,00 | 12.460.500,00 | 12.460.500,00 | 14.948.480,40 | 189.395.480,40 | 26.701.071,43 | 5.338.743,00 | 130.221.000,00 |

**Pajak dan modal kerja (K-80..K-96).**

- PPN keluaran = (neto 5.690.776.030,98 + afal 75.553.463,48) × 11% = 634.296.244,39
- Dasar pembelian non-bahan = beban umum tunai 44.264.396,00 + pool 4–10 218.263.309,38 + energi 107.471.132,33 + kirim 35.638.370,00 + promosi 35.210.315,00 + listing 8.000.000,00 = 448.847.522,71
- PPN masukan = (bahan 6.425.763.704,93 + non-bahan 448.847.522,71 + capex 600.000.000,00) × 11% × 95% = 781.096.873,29
- Saldo PPN = 346.814.218,31 + 634.296.244,39 − 781.096.873,29 − setoran 346.814.218,31 = **-146.800.628,90**
- Utang PPh = 43.051.849,03 + 35.283.714,13 − PPh 25 60.000.000,00 = **18.335.563,16**
- Piutang per kanal = neto × 1,11 × DSO ÷ hari: distributor listrik 2.531.768.944,90 → 4.516.494.957,06 (cadangan 45.164.949,57); kontraktor dan proyek 2.076.752.990,08 → 4.939.705.326,40 (cadangan 98.794.106,53); pabrik pengguna 730.205.056,00 → 1.302.633.662,40 (cadangan 13.026.336,62); daring 352.049.040,00 → 97.693.608,60 (cadangan 488.468,04)
- Utang bahan 7.604.202.870,11; utang lain 354.108.634,88; akrual 66.071.221,02; utang gaji 187.609.707,26; utang BPJS 36.785.728,82; utang THR 858.511.750,00; utang bonus 164.311.750,00; imbalan kerja 529.000.000,00
- Aset modal kerja = piutang 10.856.527.554,46 − cadangan 157.473.860,77 + bahan 3.789.905.885,36 + WIP 1.217.952.855,38 + FG 3.041.553.375,25 + dibayar di muka 56.666.666,67 = **18.805.132.476,34**
- Liabilitas modal kerja (PPN dan PPh bertanda) = **9.672.136.596,35**

**Arus kas dan neraca (K-102, K-103).**

- Operasi = laba bersih 120.096.804,65 + penyusutan 187.656.159,03 − laba pelepasan 0,00 − kenaikan aset MK -2.457.707.894,12 + kenaikan liabilitas MK 1.706.720.159,13 = **4.472.181.016,94**
- Investasi = hasil pelepasan 0,00 − capex 600.000.000,00 = **-600.000.000,00**
- Pendanaan sebelum revolver = cair 0,00 − angsuran 80.000.000,00 − pokok sewa 25.000.000,00 − dividen 0,00 = **-105.000.000,00**
- Kas sebelum revolver = 1.000.000.000,00 + 4.472.181.016,94 + -600.000.000,00 + -105.000.000,00 = 4.767.181.016,94; kas minimum 1.000.000.000,00; revolver -98.688.286,69; pendanaan **-203.688.286,69**; kas akhir **4.668.492.730,25** (cek metode langsung: 4.668.492.730,25)
- Aset tetap: harga 19.180.000.000,00, akumulasi 11.450.500.000,00, AdP 1.500.000.000,00; aset hak guna 749.215.566,20; liabilitas sewa 745.621.725,23; pinjaman kredit investasi 4.840.000.000,00, rekening koran 0,00
- Jumlah aset **33.452.340.772,79** = liabilitas 15.257.758.321,59 + ekuitas 18.194.582.451,21 (modal 8.000.000.000,00 + saldo laba 10.074.485.646,55 + 120.096.804,65 − dividen 0,00 = 10.194.582.451,21)

### Maret 2027

**Rencana barang jadi dan alur unit (K-23, K-21a).**

| Produk | Jual | Target stok = jual bulan berikut × hari FG ÷ hari | Stok awal | Produksi | Stok akhir | Input produksi | Reject total |
|---|---|---|---|---|---|---|---|
| kabel instalasi | 820.000,00 | 820.000,00 × 7 ÷ 31 = 185.161,29 | 205.000,00 | 800.161,29 | 185.161,29 | 800.161,29 ÷ 0.970274 = 824.675,38 | 24.514,09 |
| kabel daya | 33.000,00 | 33.000,00 × 10 ÷ 31 = 10.645,16 | 11.785,71 | 31.859,45 | 10.645,16 | 31.859,45 ÷ 0.974215 = 32.702,67 | 843,22 |
| panel listrik | 30,00 | 30,00 × 5 ÷ 31 = 4,84 | 5,36 | 29,48 | 4,84 | 29,48 ÷ 0.970200 = 30,39 | 0,91 |
| lampu dan perlengkapan | 12.000,00 | 12.000,00 × 20 ÷ 31 = 7.741,94 | 8.571,43 | 11.170,51 | 7.741,94 | 11.170,51 ÷ 0.985000 = 11.340,62 | 170,11 |

Unit masuk / keluar stasiun (hanya stasiun yang dilewati):
- kabel instalasi: drawing dan annealing masuk 824.675,38, keluar 816.428,63; stranding dan ekstrusi masuk 816.428,63, keluar 804.182,20; uji dan rilis kabel masuk 804.182,20, keluar 800.161,29
- kabel daya: drawing dan annealing masuk 32.702,67, keluar 32.441,05; stranding dan ekstrusi masuk 32.441,05, keluar 32.051,76; uji dan rilis kabel masuk 32.051,76, keluar 31.859,45
- panel listrik: fabrikasi box panel masuk 30,39, keluar 30,08; perakitan dan FAT panel masuk 30,08, keluar 29,48
- lampu dan perlengkapan: perakitan lampu masuk 11.340,62, keluar 11.170,51

**Kapasitas, jam, utilitas, shift (K-20, K-22, K-22a).**

| Stasiun | Jam kotor | Persen henti | Jam tersedia | Jam mesin | Jam orang | Utilisasi | Shift dibuka | Biaya shift | Operator |
|---|---|---|---|---|---|---|---|---|---|
| drawing dan annealing | 966,00 | 6.553% | 902,70 | 355,46 | 1.480,15 | 39.38% | 0 | 0,00 | 12 |
| stranding dan ekstrusi | 1.449,00 | 12.14% | 1.273,08 | 1.452,76 | 4.358,29 | 114.1% | 1 | 101.175.000,00 | 36 |
| uji dan rilis kabel | 644,00 | 5% | 611,80 | 180,65 | 963,86 | 29.53% | 0 | 0,00 | 8 |
| fabrikasi box panel | 184,00 | 11.43% | 162,96 | 151,94 | 607,74 | 93.23% | 0 | 0,00 | 6 |
| perakitan dan FAT panel | 184,00 | 5% | 174,80 | 60,17 | 1.925,33 | 34.42% | 0 | 0,00 | 14 |
| perakitan lampu | 368,00 | 6.717% | 343,28 | 141,76 | 1.701,09 | 41.3% | 0 | 0,00 | 12 |

Utilisasi penentu = 114.1%; faktor serap = min(1; 1.141141 ÷ 0,85) = 1.000000. Jam mesin per produk: kabel instalasi 918,33, kabel daya 1.070,55, panel listrik 212,10, lampu dan perlengkapan 141,76. Jam orang per produk: kabel instalasi 3.674,03, kabel daya 3.128,28, panel listrik 2.533,07, lampu dan perlengkapan 1.701,09.

**Bahan (K-24..K-27).** Pemakaian = basis × resep × (1 + selisih); pembelian = pemakaian + target − stok awal; harga rata-rata tertimbang.

| Bahan | Basis | Harga landed | Pemakaian | Target stok | Stok awal | Beli (satuan) | Beli (Rp) | Harga rata | Pemakaian (Rp) | Saldo akhir (Rp) |
|---|---|---|---|---|---|---|---|---|---|---|
| rod tembaga | MASUK | 153.406,81 | 33.732,27 | 33.732,27 × 10 ÷ 31 = 10.881,38 | 12.047,24 | 32.566,40 | 4.995.908.379,52 | 152.173,34 | 5.133.151.651,96 | 1.655.855.371,60 |
| compound insulasi dan selubung | MASUK | 22.357,07 | 27.136,41 | 27.136,41 × 20 ÷ 31 = 17.507,36 | 19.383,15 | 25.260,62 | 564.753.502,06 | 22.353,35 | 606.589.767,33 | 391.348.236,99 |
| komponen panel | BAGUS | 219.300,00 | 3.751,82 | 3.751,82 × 30 ÷ 31 = 3.630,80 | 4.019,81 | 3.362,81 | 737.464.269,02 | 217.022,10 | 814.228.750,76 | 787.963.307,19 |
| pelat baja | MASUK | 14.371,86 | 1.126,75 | 1.126,75 × 20 ÷ 31 = 726,94 | 1.242,94 | 610,76 | 8.777.685,13 | 14.256,62 | 16.063.704,99 | 10.363.680,64 |
| cat | PROSES | 66.666,67 | 424,11 | 424,11 × 30 ÷ 31 = 410,42 | 454,40 | 380,13 | 25.342.065,48 | 66.611,60 | 28.250.312,10 | 27.339.011,71 |
| komponen lampu | MASUK | 11.969,85 | 36.652,87 | 36.652,87 × 30 ÷ 31 = 35.470,52 | 39.270,93 | 32.852,46 | 393.238.975,35 | 11.958,74 | 438.321.981,38 | 424.182.562,62 |
| kemasan dan drum | BAGUS | 355.000,00 | 716,69 | 716,69 × 20 ÷ 31 = 462,38 | 511,92 | 667,15 | 236.838.383,06 | 355.000,00 | 254.425.391,71 | 164.145.414,00 |

Pemakaian per produk × bahan (sesudah selisih): kabel instalasi/rod tembaga 16.783,17; kabel instalasi/compound insulasi dan selubung 13.626,94; kabel instalasi/kemasan dan drum 400,08; kabel daya/rod tembaga 16.949,09; kabel daya/compound insulasi dan selubung 13.509,47; kabel daya/kemasan dan drum 63,72; panel listrik/komponen panel 3.751,82; panel listrik/pelat baja 1.126,75; panel listrik/cat 189,52; panel listrik/kemasan dan drum 29,48; lampu dan perlengkapan/cat 234,58; lampu dan perlengkapan/komponen lampu 36.652,87; lampu dan perlengkapan/kemasan dan drum 223,41.

**Pool overhead (K-29..K-32).**

| Pool | Nilai (dasar) | Bagian gerak | Variabel | Tetap | Tetap terserap | Menganggur |
|---|---|---|---|---|---|---|
| SDM tidak langsung | 151.782.507,80 | 0,00 | 0,00 | 151.782.507,80 | 151.782.507,80 | 0,00 |
| staf pabrik | 197.017.120,50 | 0,00 | 0,00 | 197.017.120,50 | 197.017.120,50 | 0,00 |
| penyusutan pabrik | 191.406.159,03 | 0,00 | 0,00 | 191.406.159,03 | 191.406.159,03 | 0,00 |
| listrik pabrik | 70.631.891,89 | 21.274.980,01 | 35.315.945,95 | 35.315.945,95 | 35.315.945,95 | 0,00 |
| air dan utilitas | 12.108.324,32 | 2.836.664,00 | 3.632.497,30 | 8.475.827,03 | 8.475.827,03 | 0,00 |
| pemeliharaan mesin | 45.406.216,22 | 9.455.546,67 | 18.162.486,49 | 27.243.729,73 | 27.243.729,73 | 0,00 |
| pemeliharaan bangunan | 12.108.324,32 | 0,00 | 0,00 | 12.108.324,32 | 12.108.324,32 | 0,00 |
| rumah tangga pabrik | 15.135.405,40 | 0,00 | 0,00 | 15.135.405,40 | 15.135.405,40 | 0,00 |
| mutu dan sanitasi | 25.225.675,68 | 0,00 | 0,00 | 25.225.675,68 | 25.225.675,68 | 0,00 |
| asuransi pabrik | 14.126.378,38 | 0,00 | 0,00 | 14.126.378,38 | 14.126.378,38 | 0,00 |

Jam mesin semua produk = 2.342,74; bagian gerak = tarif × jam × indeks inflasi. Beban kapasitas menganggur = 0,00. Pool 3 = penyusutan PABRIK aset tetap + aset hak guna = 191.406.159,03.

**Upah langsung (K-33), energi (K-28), biaya produk (K-34, K-35).**

Biaya SDM LANGSUNG = 734.084.557,72; upah harian/borongan (bagian 1) = 28.130.137,72; biaya shift = 101.175.000,00; sisa dibagi jam orang = 604.779.420,00.

| Produk | Bahan | Upah b1 | Upah b2 (shift) | Upah b3 | Energi | Overhead pool | Overhead gerak | Biaya produksi | WIP awal | WIP akhir | Biaya selesai | Biaya/unit | HPP | FG akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| kabel instalasi | 3.000.588.135,28 | 0,00 | 47.382.217,12 | 201.330.451,55 | 66.142.553,18 | 279.294.792,86 | 13.157.941,77 | 3.607.896.091,76 | 270.366.303,73 | 349.151.234,69 | 3.529.111.160,80 | (938.060.720,69 + 3.529.111.160,80) ÷ (205.000,00 + 800.161,29) = 4.444,23 | 3.644.271.798,06 | 822.900.083,43 |
| kabel daya | 2.903.802.120,42 | 0,00 | 53.792.782,88 | 171.424.158,07 | 68.161.144,97 | 261.130.886,45 | 15.339.082,43 | 3.473.650.175,22 | 442.685.347,30 | 560.266.157,29 | 3.356.069.365,23 | (1.288.727.971,51 + 3.356.069.365,23) ÷ (11.785,71 + 31.859,45) = 106.421,82 | 3.511.919.937,53 | 1.132.877.399,20 |
| panel listrik | 853.382.932,38 | 16.828.377,35 | 0,00 | 138.807.849,49 | 7.638.176,71 | 116.010.814,41 | 3.039.036,08 | 1.135.707.186,42 | 448.175.883,86 | 549.535.735,37 | 1.034.347.334,92 | (217.911.323,86 + 1.034.347.334,92) ÷ (5,36 + 29,48) = 35.944.461,50 | 1.078.333.845,06 | 173.924.813,72 |
| lampu dan perlengkapan | 533.258.372,15 | 11.301.760,37 | 0,00 | 93.216.960,89 | 8.171.723,95 | 78.511.509,83 | 2.031.130,41 | 726.491.457,59 | 56.725.320,48 | 46.870.416,62 | 736.346.361,45 | (596.853.359,18 + 736.346.361,45) ÷ (8.571,43 + 11.170,51) = 67.531,36 | 810.376.300,78 | 522.823.419,86 |

**Pendapatan (K-10..K-16).**

| Produk | Kanal | Kotor | Potongan | Retur | Neto |
|---|---|---|---|---|---|
| kabel instalasi | distributor listrik | 2.933.140.000,00 | 117.325.600,00 | 14.079.072,00 | 2.801.735.328,00 |
| kabel instalasi | kontraktor dan proyek | 838.040.000,00 | 25.141.200,00 | 0,00 | 812.898.800,00 |
| kabel instalasi | daring | 419.020.000,00 | 33.521.600,00 | 7.709.968,00 | 377.788.432,00 |
| kabel daya | distributor listrik | 1.201.741.200,00 | 48.069.648,00 | 3.461.014,66 | 1.150.210.537,34 |
| kabel daya | kontraktor dan proyek | 2.002.902.000,00 | 60.087.060,00 | 3.885.629,88 | 1.938.929.310,12 |
| kabel daya | pabrik pengguna | 801.160.800,00 | 16.023.216,00 | 0,00 | 785.137.584,00 |
| panel listrik | kontraktor dan proyek | 936.000.000,00 | 28.080.000,00 | 0,00 | 907.920.000,00 |
| panel listrik | pabrik pengguna | 624.000.000,00 | 12.480.000,00 | 0,00 | 611.520.000,00 |
| lampu dan perlengkapan | distributor listrik | 756.000.000,00 | 30.240.000,00 | 14.515.200,00 | 711.244.800,00 |
| lampu dan perlengkapan | kontraktor dan proyek | 252.000.000,00 | 7.560.000,00 | 2.444.400,00 | 241.995.600,00 |
| lampu dan perlengkapan | daring | 252.000.000,00 | 20.160.000,00 | 9.273.600,00 | 222.566.400,00 |

Afal: kabel instalasi 24.514,09 × 0.9 × 2.600 = 57.362.980,70; kabel daya 843,22 × 0.9 × 66.000 = 50.087.536,45; panel listrik 0,91 × 0.0 × 0 = 0,00; lampu dan perlengkapan 170,11 × 0.3 × 6.000 = 306.196,64.

**Laba rugi (K-100).**

- Pendapatan bersih = neto 10.561.946.791,46 + afal 107.756.713,78 = **10.669.703.505,24**
- Beban pokok = HPP produk 9.044.901.881,43 + menganggur 0,00 = **9.044.901.881,43**
- Beban penjualan = kirim 65.159.960,00 + komisi 39.017.437,10 + promosi 35.315.945,95 + listing 8.000.000,00 + SDM JUAL 151.732.112,00 + penyusutan JUAL 0,00 + kerugian piutang 108.569.384,64 = **407.794.839,69**
- Beban umum = beban tunai 44.397.189,19 + SDM UMUM 189.395.480,40 + penyusutan UMUM 1.666.666,67 + imbalan 12.000.000,00 + amortisasi dibayar di muka 5.666.666,67 = **253.126.002,92**
- Lain-lain = laba pelepasan 500.000,00 + input 0,00 = **500.000,00**; laba usaha **964.380.781,20**; penyusutan total 193.072.825,70; EBITDA 1.157.453.606,90
- Beban keuangan = bunga kredit investasi 4.840.000.000,00 × 10.5% ÷ 12 = 42.350.000,00 + rekening koran 0,00 × 13% ÷ 12 = 0,00 + bunga sewa 6.834.865,81 − pendapatan bunga 800.000,00 = **48.384.865,81**
- Laba sebelum pajak **915.995.915,39**; PKP kumulatif 1.549.793.929,75; PPh tahun berjalan 340.954.664,55; beban pajak kini **202.619.101,39**; laba bersih **713.376.814,00**

**SDM (K-51..K-58).**

| Kelompok | Dasar upah | Gaji | Upah harian+shift | THR | Bonus | BPJS | Total | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.591.250,00 | 483.084.000,00 | 129.305.137,72 | 37.275.000,00 | 37.275.000,00 | 47.145.420,00 | 734.084.557,72 | 98.772.441,57 | 15.208.200,00 | 0,00 |
| TIDAK_LANGSUNG | 5.218.500,00 | 120.547.350,00 | 0,00 | 9.567.250,00 | 9.567.250,00 | 12.100.657,80 | 151.782.507,80 | 19.443.120,97 | 3.903.438,00 | 0,00 |
| STAF_PABRIK | 10.330.500,00 | 154.957.500,00 | 0,00 | 12.913.125,00 | 12.913.125,00 | 16.233.370,50 | 197.017.120,50 | 24.993.145,16 | 5.236.571,13 | 0,00 |
| JUAL | 8.520.000,00 | 119.280.000,00 | 0,00 | 9.940.000,00 | 9.940.000,00 | 12.572.112,00 | 151.732.112,00 | 19.238.709,68 | 4.055.520,00 | 0,00 |
| UMUM | 12.460.500,00 | 149.526.000,00 | 0,00 | 12.460.500,00 | 12.460.500,00 | 14.948.480,40 | 189.395.480,40 | 24.117.096,77 | 4.822.090,45 | 0,00 |

**Pajak dan modal kerja (K-80..K-96).**

- PPN keluaran = (neto 10.561.946.791,46 + afal 107.756.713,78) × 11% = 1.173.667.385,58
- Dasar pembelian non-bahan = beban umum tunai 44.397.189,19 + pool 4–10 228.309.406,89 + energi 150.113.598,82 + kirim 65.159.960,00 + promosi 35.315.945,95 + listing 8.000.000,00 = 531.296.100,84
- PPN masukan = (bahan 6.962.323.259,62 + non-bahan 531.296.100,84 + capex 0,00) × 11% × 95% = 783.083.223,17
- Saldo PPN = -146.800.628,90 + 1.173.667.385,58 − 783.083.223,17 − setoran 0,00 = **243.783.533,51**
- Utang PPh = 18.335.563,16 + 202.619.101,39 − PPh 25 60.000.000,00 = **160.954.664,55**
- Piutang per kanal = neto × 1,11 × DSO ÷ hari: distributor listrik 4.663.190.665,34 → 7.513.753.991,42 (cadangan 75.137.539,91); kontraktor dan proyek 3.901.743.710,12 → 8.382.455.841,74 (cadangan 167.649.116,83); pabrik pengguna 1.396.657.584,00 → 2.250.420.849,06 (cadangan 22.504.208,49); daring 600.354.832,00 → 150.476.033,70 (cadangan 752.380,17)
- Utang bahan 7.441.825.200,24; utang lain 378.591.318,31; akrual 68.196.805,63; utang gaji 186.564.514,15; utang BPJS 33.225.819,58; utang THR 0,00; utang bonus 246.467.625,00; imbalan kerja 541.000.000,00
- Aset modal kerja = piutang 18.297.106.715,91 − cadangan 266.043.245,41 + bahan 3.461.197.584,75 + WIP 1.505.823.543,96 + FG 2.652.525.716,21 + dibayar di muka 51.000.000,00 = **25.701.610.315,44**
- Liabilitas modal kerja (PPN dan PPh bertanda) = **9.300.609.480,96**

**Arus kas dan neraca (K-102, K-103).**

- Operasi = laba bersih 713.376.814,00 + penyusutan 193.072.825,70 − laba pelepasan 500.000,00 − kenaikan aset MK 6.896.477.839,09 + kenaikan liabilitas MK -371.527.115,39 = **-6.362.055.314,78**
- Investasi = hasil pelepasan 420.000.000,00 − capex 0,00 = **420.000.000,00**
- Pendanaan sebelum revolver = cair 0,00 − angsuran 80.000.000,00 − pokok sewa 18.165.134,19 − dividen 600.000.000,00 = **-698.165.134,19**
- Kas sebelum revolver = 4.668.492.730,25 + -6.362.055.314,78 + 420.000.000,00 + -698.165.134,19 = -1.971.727.718,72; kas minimum 1.000.000.000,00; revolver 2.971.727.718,72; pendanaan **2.273.562.584,53**; kas akhir **1.000.000.000,00** (cek metode langsung: 1.000.000.000,00)
- Aset tetap: harga 19.960.000.000,00, akumulasi 11.321.666.666,67, AdP 0,00; aset hak guna 727.809.407,17; liabilitas sewa 727.456.591,05; pinjaman kredit investasi 4.760.000.000,00, rekening koran 2.971.727.718,72
- Jumlah aset **36.067.753.055,94** = liabilitas 17.759.793.790,73 + ekuitas 18.307.959.265,21 (modal 8.000.000.000,00 + saldo laba 10.194.582.451,21 + 713.376.814,00 − dividen 600.000.000,00 = 10.307.959.265,21)

## 4. Pemeriksaan

- 2027-01: aset − liabilitas − ekuitas = 0,00; kas tak langsung − langsung = 0,00; kas awal + arus − kas akhir = 0,00; pool − alokasi − menganggur = 0,00; upah langsung terbagi − biaya SDM LANGSUNG = 0,00
- 2027-02: aset − liabilitas − ekuitas = 0,00; kas tak langsung − langsung = 0,00; kas awal + arus − kas akhir = 0,00; pool − alokasi − menganggur = 0,00; upah langsung terbagi − biaya SDM LANGSUNG = 0,00
- 2027-03: aset − liabilitas − ekuitas = 0,00; kas tak langsung − langsung = 0,00; kas awal + arus − kas akhir = 0,00; pool − alokasi − menganggur = 0,00; upah langsung terbagi − biaya SDM LANGSUNG = 0,00

## Akun TB pengurang beban (revisi 11)

BIAYA_DISERAP = biaya konversi yang dibebankan ke produk menurut produksi (bagian O): upah langsung + energi proses + overhead per produk, tanpa bahan dan tanpa kapasitas menganggur. Kredit, kumulatif sejak Januari. KAPITALISASI_BIAYA nol (K-17), tidak ditulis sebagai baris.

| Komponen | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| Upah langsung per produk (K-33) | 626.615.874,06 | 627.998.930,67 | 734.084.557,72 |
| Energi proses (K-28) | 124.660.971,56 | 107.471.132,33 | 150.113.598,82 |
| Overhead per produk (K-32, K-29a) | 728.449.691,45 | 707.995.576,34 | 768.515.194,23 |
| Biaya diserap bulan ini | 1.479.726.537,07 | 1.443.465.639,35 | 1.652.713.350,76 |
| **Saldo AKUN:BIAYA_DISERAP** | -1.479.726.537,07 | -2.923.192.176,42 | -4.575.905.527,18 |

Kontrol TB (kumulatif; semua selisih tepat nol pada pecahan penuh):

- 2027-01: jumlah akun neraca 0,00; jumlah akun laba rugi -360.365.646,55 = − laba bersih 360.365.646,55 + IDLE 0,00; biaya diserap = SDM pabrik + penyusutan pabrik + OVH + energi − IDLE = 1.479.726.537,07; HPP 8.345.608.394,45 = bahan dipakai 5.897.630.553,55 + diserap 1.479.726.537,07 − kenaikan BDP dan barang jadi -968.251.303,82.
- 2027-02: jumlah akun neraca 0,00; jumlah akun laba rugi -441.655.597,50 = − laba bersih 480.462.451,21 + IDLE 38.806.853,71; biaya diserap = SDM pabrik + penyusutan pabrik + OVH + energi − IDLE = 2.923.192.176,42; HPP 13.443.557.109,65 = bahan dipakai 11.087.371.163,85 + diserap 2.923.192.176,42 − kenaikan BDP dan barang jadi 567.006.230,62.
- 2027-03: jumlah akun neraca 0,00; jumlah akun laba rugi -1.155.032.411,50 = − laba bersih 1.193.839.265,21 + IDLE 38.806.853,71; biaya diserap = SDM pabrik + penyusutan pabrik + OVH + energi − IDLE = 4.575.905.527,18; HPP 22.488.458.991,08 = bahan dipakai 18.378.402.724,08 + diserap 4.575.905.527,18 − kenaikan BDP dan barang jadi 465.849.260,18.
