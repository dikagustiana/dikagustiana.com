# KUNCI OPS-38: skenario rekaan pelayaran barang (REKAAN)

Semua angka di berkas ini REKAAN. Dihitung tangan (skrip aritmetika penyusun kunci, pecahan penuh) dari `KEBIJAKAN.md` OPS-38 dan `masukan/`, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis.

## 1. Cerita bisnis

Sebuah pelayaran barang rekaan mengoperasikan tiga kelas kapal: **tug dan tongkang** (10 set), **kapal kontainer** (2), dan **kapal kargo umum** (4). Voyage dijual lewat kontrak angkut per ton, sewa berjangka per hari, dan voyage spot. Seperempat voyage spot kapal kargo umum dilayani kapal carteran masuk.

Januari ramai; rekening koran 5 miliar dilunasi. Februari sepi (utilisasi di bawah kapasitas normal, sebagian overhead tetap menganggur), satu set tug dan tongkang dibeli 34 miliar, ada docking dan perbaikan darurat, dan kredit investasi cair 25 miliar. Maret ramai lagi; satu set kelolaan dilepas dengan rugi, kapal kargo umum docking, THR dan dividen dibayar.

## 2. Angka masukan dalam bahasa biasa

| Bulan | Hari kalender | Hari libur | Hari kerja | Inflasi | Indeks inflasi | Kenaikan upah | Indeks upah |
|---|---|---|---|---|---|---|---|
| Januari | 31 | 5 | 26 | 0,4% | 1,004 | 5% | 1,05 |
| Februari | 28 | 4 | 24 | 0,6% | 1,010024 | 0% | 1,05 |
| Maret | 31 | 5 | 26 | 0,5% | 1,01507412 | 0% | 1,05 |

### Kelas kapal
| Kelas | Armada awal | Awak per kapal | Kapasitas (t) | Mil per hari layar | Ballast | Bunker (t per hari layar) | Pelumas per hari layar | Servis per hari layar | Perawatan per kapal per bulan | Premi per kapal per tahun | Porsi klaim pulih |
|---|---|---|---|---|---|---|---|---|---|---|---|
| tug dan tongkang | 10 | 9 | 8.000 | 130 | 45% | 3,5 | 40 | 0 | 90.000.000 | 450.000.000 | 70% |
| kapal kontainer | 2 | 22 | 11.000 | 300 | 15% | 14 | 120 | 0 | 300.000.000 | 2.200.000.000 | 0% |
| kapal kargo umum | 4 | 18 | 7.000 | 240 | 35% | 9 | 80 | 1.500.000 | 180.000.000 | 900.000.000 | 50% |

### Pasangan kelas × jenis kontrak yang berisi
| Kelas | Kontrak | Voyage Jan / Feb / Mar | Carteran masuk | Tonase muat | Tarif per ton | Tarif sewa per hari Jan / Feb / Mar | Laytime diizinkan (jam) | Demurrage per hari | Potongan | Susut × rasio klaim | Uang jalan | Pelabuhan dan agen | Penanganan per ton | Tarif carteran | Jam awak harian | Premi awak |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tug dan tongkang | kontrak angkut per ton | 22 / 16 / 24 | 0% | 7.800 | 95.000 | kosong | 72 | 60.000.000 | 2% | 0,5% × 1,5 | 8.000.000 | 45.000.000 | 0 | 0 | 0 | 3.000.000 |
| tug dan tongkang | sewa berjangka per hari | 8 / 8 / 9 | 0% | 7.600 | 0 | 110.000.000 / 110.000.000 / 115.000.000 | 0 | 0 | 0% | 0% × 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| tug dan tongkang | voyage spot | 6 / 2 / 7 | 0% | 7.500 | 115.000 | kosong | 96 | 60.000.000 | 0% | 0,4% × 1,5 | 9.000.000 | 55.000.000 | 0 | 0 | 0 | 0 |
| kapal kontainer | kontrak angkut per ton | 4 / 3 / 4 | 0% | 9.000 | 210.000 | kosong | 60 | 150.000.000 | 0% | 0% × 0 | 0 | 180.000.000 | 0 | 0 | 0 | 0 |
| kapal kontainer | sewa berjangka per hari | 5 / 5 / 5 | 0% | 8.500 | 0 | 260.000.000 / 260.000.000 / 260.000.000 | 0 | 0 | 0% | 0% × 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| kapal kargo umum | kontrak angkut per ton | 6 / 5 / 5 | 0% | 6.800 | 200.000 | kosong | 120 | 70.000.000 | 0% | 0% × 0 | 12.000.000 | 120.000.000 | 0 | 0 | 0 | 0 |
| kapal kargo umum | voyage spot | 6 / 4 / 5 | 25% | 7.200 | 232.000 | kosong | 132 | 75.000.000 | 0% | 0,3% × 2 | 14.000.000 | 140.000.000 | 25.000 | 1.000.000.000 | 40 | 0 |

### Input operasi, pool, SDM
| Input | Kelompok | Selisih pemakaian | Harga Jan / Feb / Mar | Hari stok | Stok awal | Saldo awal Rp |
|---|---|---|---|---|---|---|
| bunker | BBM | 2% | 13.000.000 / 13.000.000 / 13.600.000 | 10 | 1.200 | 15.360.000.000 |
| pelumas | PERAWATAN | 3% | 45.000 / 45.000 / 46.000 | 45 | 60.000 | 2.640.000.000 |

| Pool | Dasar per bulan | Tarif per unit-hari siap Jan / Feb / Mar | Porsi variabel | Basis |
|---|---|---|---|---|
| sdm tidak langsung | dihitung | - | 20% | orang-hari siap |
| staf armada | dihitung | - | 0% | orang-hari siap |
| penyusutan armada | dihitung | - | 0% | unit-hari siap |
| asuransi armada | dihitung | - | 0% | unit-hari siap |
| izin dan uji berkala | 350.000.000 | - | 0% | unit-hari siap |
| pemeliharaan pool | 400.000.000 | 150.000 / 150.000 / 150.000 | 40% | unit-hari siap |
| telematika | 150.000.000 | - | 0% | unit-hari siap |
| utilitas pool | 80.000.000 | 40.000 / 40.000 / 45.000 | 50% | unit-hari siap |
| rumah tangga pool | 60.000.000 | - | 0% | orang-hari siap |

| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Faktor THR | Faktor bonus |
|---|---|---|---|---|---|---|
| LANGSUNG | 210 | 9.500.000 | 3.000.000 | 10% | 1 | 0,5 |
| TIDAK_LANGSUNG | 20 | 6.000.000 | 1.000.000 | 5% | 1 | 0,5 |
| STAF_PABRIK | 15 | 12.000.000 | 2.500.000 | 0% | 1 | 1 |
| JUAL | 10 | 9.000.000 | 1.500.000 | 0% | 1 | 1 |
| UMUM | 20 | 11.000.000 | 2.500.000 | 0% | 1 | 1 |

Kapasitas normal 80%; THR dibayar bulan 3, bonus bulan 2. Masukan lain (aset register, sewa, pinjaman, pajak, hari modal kerja) muncul di samping hitungannya di bawah.

Neraca pembuka: aset 548.677.000.000 = liabilitas 192.433.690.322 + modal 300.000.000.000 + saldo laba 56.243.309.678. Aset modal kerja 56.035.000.000; liabilitas modal kerja 37.433.690.322.

## 3. Hitungan tangan Januari 2027 (2027-01, 31 hari, hari kerja 26, indeks inflasi 1,004, indeks upah 1,05)

### 3.1 Armada, hari siap, awak (K-10, K-11)
| Kelas | Tersedia | Dibeli | Dilepas | Armada akhir | Hari tidak siap = off-hire ÷ 24 + docking | Hari siap = kerja + libur berlayar − tidak siap | Unit-hari siap | Kebutuhan awak | Orang-hari siap |
|---|---|---|---|---|---|---|---|---|---|
| tug dan tongkang | 10 | 0 | 0 | 10 | 12 ÷ 24 + 0 = 0,5 | 26 + 5 − 0,5 = 30,5 | 10 × 30,5 = 305 | 10 × 9 = 90 | 2.745 |
| kapal kontainer | 2 | 0 | 0 | 2 | 18 ÷ 24 + 0 = 0,75 | 26 + 5 − 0,75 = 30,25 | 2 × 30,25 = 60,5 | 2 × 22 = 44 | 1.331 |
| kapal kargo umum | 4 | 0 | 0 | 4 | 24 ÷ 24 + 0 = 1 | 26 + 5 − 1 = 30 | 4 × 30 = 120 | 4 × 18 = 72 | 2.160 |

### 3.2 Hari voyage dan pendapatan (K-11b..K-16)
| Kelas | Kontrak | Hari layar = mil ÷ mil per hari | Laytime terpakai (jam) | Hari voyage = layar + laytime ÷ 24 + tunda ÷ 24 | Voyage: sendiri + carteran | Muatan efektif | Freight atau sewa per voyage |
|---|---|---|---|---|---|---|---|
| tug dan tongkang | kontrak angkut per ton | 500 ÷ 130 = 3,846154 | 6 + 30 + 18 + 30 = 84 | 3,846154 + 84 ÷ 24 + 6 ÷ 24 = 7,596154 | 22 + 0 = 22 | min(7.800; 8.000) = 7.800 | 95.000 × 7.800 = 741.000.000,00 |
| tug dan tongkang | sewa berjangka per hari | 400 ÷ 130 = 3,076923 | 4 + 24 + 12 + 24 = 64 | 3,076923 + 64 ÷ 24 + 4 ÷ 24 = 5,910256 | 8 + 0 = 8 | min(7.600; 8.000) = 7.600 | 110.000.000 × 5,910256 = 650.128.205,13 |
| tug dan tongkang | voyage spot | 650 ÷ 130 = 5 | 8 + 36 + 24 + 36 = 104 | 5 + 104 ÷ 24 + 8 ÷ 24 = 9,666667 | 6 + 0 = 6 | min(7.500; 8.000) = 7.500 | 115.000 × 7.500 = 862.500.000,00 |
| kapal kontainer | kontrak angkut per ton | 1.200 ÷ 300 = 4 | 4 + 20 + 10 + 20 = 54 | 4 + 54 ÷ 24 + 0 ÷ 24 = 6,25 | 4 + 0 = 4 | min(9.000; 11.000) = 9.000 | 210.000 × 9.000 = 1.890.000.000,00 |
| kapal kontainer | sewa berjangka per hari | 1.000 ÷ 300 = 3,333333 | 4 + 16 + 8 + 16 = 44 | 3,333333 + 44 ÷ 24 + 0 ÷ 24 = 5,166667 | 5 + 0 = 5 | min(8.500; 11.000) = 8.500 | 260.000.000 × 5,166667 = 1.343.333.333,33 |
| kapal kargo umum | kontrak angkut per ton | 900 ÷ 240 = 3,75 | 8 + 48 + 24 + 48 = 128 | 3,75 + 128 ÷ 24 + 4 ÷ 24 = 9,25 | 6 + 0 = 6 | min(6.800; 7.000) = 6.800 | 200.000 × 6.800 = 1.360.000.000,00 |
| kapal kargo umum | voyage spot | 1.100 ÷ 240 = 4,583333 | 10 + 54 + 30 + 54 = 148 | 4,583333 + 148 ÷ 24 + 6 ÷ 24 = 11 | 4,5 + 1,5 = 6 | min(7.200; 7.000) = 7.000 | 232.000 × 7.000 = 1.624.000.000,00 |

| Kelas | Kontrak | Tarif dasar | Jam lewat | Demurrage = voyage × jam lewat × tarif ÷ 24 | Potongan | Klaim susut | Pendapatan neto |
|---|---|---|---|---|---|---|---|
| tug dan tongkang | kontrak angkut per ton | 22 × 741.000.000,00 = 16.302.000.000,00 | maks(0; 84 − 72) = 12 | 22 × 12 × 60.000.000 ÷ 24 = 660.000.000,00 | 2% → 326.040.000,00 | 0,75% → 122.265.000,00 | 16.513.695.000,00 |
| tug dan tongkang | sewa berjangka per hari | 8 × 650.128.205,13 = 5.201.025.641,03 | maks(0; 64 − 0) = 64 | 8 × 64 × 0 ÷ 24 = 0,00 | 0% → 0,00 | 0% → 0,00 | 5.201.025.641,03 |
| tug dan tongkang | voyage spot | 6 × 862.500.000,00 = 5.175.000.000,00 | maks(0; 104 − 96) = 8 | 6 × 8 × 60.000.000 ÷ 24 = 120.000.000,00 | 0% → 0,00 | 0,6% → 31.050.000,00 | 5.263.950.000,00 |
| kapal kontainer | kontrak angkut per ton | 4 × 1.890.000.000,00 = 7.560.000.000,00 | maks(0; 54 − 60) = 0 | 4 × 0 × 150.000.000 ÷ 24 = 0,00 | 0% → 0,00 | 0% → 0,00 | 7.560.000.000,00 |
| kapal kontainer | sewa berjangka per hari | 5 × 1.343.333.333,33 = 6.716.666.666,67 | maks(0; 44 − 0) = 44 | 5 × 44 × 0 ÷ 24 = 0,00 | 0% → 0,00 | 0% → 0,00 | 6.716.666.666,67 |
| kapal kargo umum | kontrak angkut per ton | 6 × 1.360.000.000,00 = 8.160.000.000,00 | maks(0; 128 − 120) = 8 | 6 × 8 × 70.000.000 ÷ 24 = 140.000.000,00 | 0% → 0,00 | 0% → 0,00 | 8.300.000.000,00 |
| kapal kargo umum | voyage spot | 6 × 1.624.000.000,00 = 9.744.000.000,00 | maks(0; 148 − 132) = 16 | 6 × 16 × 75.000.000 ÷ 24 = 300.000.000,00 | 0% → 0,00 | 0,6% → 58.464.000,00 | 9.985.536.000,00 |

Pendapatan neto per jenis kontrak: kontrak angkut per ton 32.373.695.000,00; sewa berjangka per hari 11.917.692.307,69; voyage spot 15.249.486.000,00. **Pendapatan bersih = 59.540.873.307,69**.

### 3.3 Hari layar total dan pemakaian input (K-20, K-21)
| Kelas | Hari layar bermuatan = Σ voyage sendiri × hari layar | Hari layar total = bermuatan ÷ (1 − ballast) | Bunker (t) | Pelumas |
|---|---|---|---|---|
| tug dan tongkang | 22 × 3,846154 + 8 × 3,076923 + 6 × 5 = 139,230769 | 139,230769 ÷ 0,55 = 253,146853 | 253,146853 × 3,5 × 1,02 = 903,734266 | 253,146853 × 40 × 1,03 = 10.429,65035 |
| kapal kontainer | 4 × 4 + 5 × 3,333333 = 32,666667 | 32,666667 ÷ 0,85 = 38,431373 | 38,431373 × 14 × 1,02 = 548,8 | 38,431373 × 120 × 1,03 = 4.750,117647 |
| kapal kargo umum | 6 × 3,75 + 4,5 × 4,583333 = 43,125 | 43,125 ÷ 0,65 = 66,346154 | 66,346154 × 9 × 1,02 = 609,057692 | 66,346154 × 80 × 1,03 = 5.466,923077 |

### 3.4 Pembelian dan persediaan input (K-22, K-23)
| Input | Pemakaian | Target = pemakaian bulan berikut × hari stok ÷ hari kalender | Dibeli = maks(0; pemakaian + target − stok awal) | Stok akhir | Nilai pembelian | Harga rata-rata | Nilai dipakai | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| bunker | 2.061,591958 | 1.564,725874 × 10 ÷ 31 = 504,750282 | maks(0; 2.061,591958 + 504,750282 − 1.200 = 1.366,34224) = 1.366,34224 | 504,750282 | 1.366,34224 × 13.000.000 = 17.762.449.120,23 | (15.360.000.000,00 + 17.762.449.120,23) ÷ (1.200 + 1.366,34224) = 12.906.481,685779 | 26.607.898.850,02 | 6.514.550.270,22 |
| pelumas | 20.646,691074 | 15.491,267791 × 45 ÷ 31 = 22.487,324213 | maks(0; 20.646,691074 + 22.487,324213 − 60.000 = -16.865,984714) = 0 | 39.353,308926 | 0 × 45.000 = 0,00 | (2.640.000.000,00 + 0,00) ÷ (60.000 + 0) = 44.000 | 908.454.407,24 | 1.731.545.592,76 |

Pembelian input operasi = 17.762.449.120,23. Persediaan akhir = 8.246.095.862,98.

### 3.5 Biaya kapal per kelas (K-23..K-27)
| Kelas | Bunker | Pelumas | Uang jalan (× indeks) | Pelabuhan dan agen (× indeks) | Penanganan (× indeks) | Carteran masuk | Servis = (hari layar total × per hari + kapal × per bulan) × indeks | Perbaikan darurat | Klaim pulih |
|---|---|---|---|---|---|---|---|---|---|
| tug dan tongkang | 903,734266 × 12.906.481,685779 = 11.664.029.749,51 | 10.429,65035 × 44.000 = 458.904.615,38 | (22 × 8.000.000 + 6 × 9.000.000) → 230.920.000,00 | (22 × 45.000.000 + 6 × 55.000.000) → 1.325.280.000,00 | (0) → 0,00 | 0 = 0,00 | (253,146853 × 0 + 10 × 90.000.000) → 903.600.000,00 | 0 | × 70% = 0 |
| kapal kontainer | 548,8 × 12.906.481,685779 = 7.083.077.149,16 | 4.750,117647 × 44.000 = 209.005.176,47 | (0) → 0,00 | (4 × 180.000.000) → 722.880.000,00 | (0) → 0,00 | 0 = 0,00 | (38,431373 × 0 + 2 × 300.000.000) → 602.400.000,00 | 0 | × 0% = 0 |
| kapal kargo umum | 609,057692 × 12.906.481,685779 = 7.860.791.951,35 | 5.466,923077 × 44.000 = 240.544.615,38 | (6 × 12.000.000 + 4,5 × 14.000.000) → 135.540.000,00 | (6 × 120.000.000 + 4,5 × 140.000.000) → 1.355.400.000,00 | (4,5 × 7.000 × 25.000) → 790.650.000,00 | 1,5 × 1.000.000.000 = 1.500.000.000,00 | (66,346154 × 1.500.000 + 4 × 180.000.000) → 822.797.307,69 | 0 | × 50% = 0 |

Kasbon = 366.460.000,00 × 7 ÷ 31 = 82.749.032,26.
Piutang klaim asuransi (K-27) = klaim bulan ini 0,00 × min(1; 60 ÷ 31) = 0,00, tanpa bagian bulan lalu (saldo pembuka dianggap cair seluruhnya); saldo **0,00**. Cek hari klaim (memo) 0.

### 3.6 Aset kelolaan engine (K-28, K-28a, K-28b)
| Kelas | Docking: saldo awal | Pengeluaran | Amortisasi pengeluaran baru | Amortisasi saldo pembuka = min(saldo pembuka ÷ sisa umur; sisa belum diamortisasi) | Saldo akhir |
|---|---|---|---|---|---|
| tug dan tongkang | 6.000.000.000,00 | 0 | 0 | min(6.000.000.000 ÷ 18; 6.000.000.000,00) = 333.333.333,33 | 6.000.000.000,00 + 0 − 333.333.333,33 = 5.666.666.666,67 |
| kapal kontainer | 9.000.000.000,00 | 0 | 0 | min(9.000.000.000 ÷ 20; 9.000.000.000,00) = 450.000.000,00 | 9.000.000.000,00 + 0 − 450.000.000,00 = 8.550.000.000,00 |
| kapal kargo umum | 5.000.000.000,00 | 0 | 0 | min(5.000.000.000 ÷ 12; 5.000.000.000,00) = 416.666.666,67 | 5.000.000.000,00 + 0 − 416.666.666,67 = 4.583.333.333,33 |

| Kelas | Unit kelolaan awal | Dibeli × harga | Dilepas = min(isian; unit awal) | Nilai buku per unit | Nilai buku dilepas | Hasil kas | Laba (rugi) pelepasan |
|---|---|---|---|---|---|---|---|
| tug dan tongkang | 2 | 0 | min(0; 2) = 0 | 44.000.000.000,00 ÷ 2 = 22.000.000.000,00 | 0,00 | 0 | 0,00 |
| kapal kontainer | 0 | 0 | min(0; 0) = 0 | 0 (unit awal nol) | 0,00 | 0 | 0,00 |
| kapal kargo umum | 0 | 0 | min(0; 0) = 0 | 0 (unit awal nol) | 0,00 | 0 | 0,00 |

| Kelas | Penyusutan saldo pembuka = min(dasar ÷ sisa umur; sisa pembuka; nilai buku awal − dilepas) | Penyusutan pembelian baru = min(Σ cicilan − cicilan yang dilepas; batas) | Penyusutan kapal kelolaan | Nilai buku akhir = awal + beli − penyusutan − dilepas | Unit kelolaan akhir |
|---|---|---|---|---|---|
| tug dan tongkang | min(44.000.000.000,00 ÷ 110 = 400.000.000,00; 44.000.000.000,00; 44.000.000.000,00) = 400.000.000,00 | 0 | 400.000.000,00 | 44.000.000.000,00 + 0 − 400.000.000,00 − 0,00 = 43.600.000.000,00 | 2 |
| kapal kontainer | 0 | 0 | 0,00 | 0,00 + 0 − 0,00 − 0,00 = 0,00 | 0 |
| kapal kargo umum | 0 | 0 | 0,00 | 0,00 + 0 − 0,00 − 0,00 = 0,00 | 0 |

Aset tetap kelolaan engine = docking 18.800.000.000,00 + kapal kelolaan 43.600.000.000,00 = 62.400.000.000,00.

### 3.7 SDM per kelompok (K-50..K-58)
Upah harian dan premi awak (K-52): jam awak harian = 4,5 × 40 = 180 jam; upah harian = 180 × 30.000 × 1,05 = 5.670.000,00; premi = (22 × 3.000.000) × 1,05 = 69.300.000,00; jumlah 74.970.000,00.

| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | Upah harian dan premi | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = (gaji + harian) × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 13.125.000 | 210 × 13.125.000 × 1,1 = 3.031.875.000 | 74.970.000,00 | 229.687.500,00 | 114.843.750,00 | 100.800.000 + 101.981.250 + 14.883.750 + 8.268.750 + 42.000.000 = 267.933.750 | 3.719.310.000,00 | 3.106.845.000,00 × 5 ÷ 31 = 501.104.032,26 | 267.933.750 × 10 ÷ 31 = 86.430.241,94 |
| TIDAK_LANGSUNG | 7.350.000 | 20 × 7.350.000 × 1,05 = 154.350.000 | 0,00 | 12.250.000,00 | 6.125.000,00 | 5.880.000 + 5.439.000 + 793.800 + 441.000 + 2.940.000 = 15.493.800 | 188.218.800,00 | 154.350.000,00 × 5 ÷ 31 = 24.895.161,29 | 15.493.800 × 10 ÷ 31 = 4.998.000,00 |
| STAF_PABRIK | 15.225.000 | 15 × 15.225.000 × 1 = 228.375.000 | 0,00 | 19.031.250,00 | 19.031.250,00 | 7.200.000 + 8.449.875 + 1.233.225 + 685.125 + 3.000.000 = 20.568.225 | 287.005.725,00 | 228.375.000,00 × 5 ÷ 31 = 36.834.677,42 | 20.568.225 × 10 ÷ 31 = 6.634.911,29 |
| JUAL | 11.025.000 | 10 × 11.025.000 × 1 = 110.250.000 | 0,00 | 9.187.500,00 | 9.187.500,00 | 4.410.000 + 4.079.250 + 595.350 + 330.750 + 2.000.000 = 11.415.350 | 140.040.350,00 | 110.250.000,00 × 5 ÷ 31 = 17.782.258,06 | 11.415.350 × 10 ÷ 31 = 3.682.370,97 |
| UMUM | 14.175.000 | 20 × 14.175.000 × 1 = 283.500.000 | 0,00 | 23.625.000,00 | 23.625.000,00 | 9.600.000 + 10.489.500 + 1.530.900 + 850.500 + 4.000.000 = 26.470.900 | 357.220.900,00 | 283.500.000,00 × 5 ÷ 31 = 45.725.806,45 | 26.470.900 × 10 ÷ 31 = 8.539.000,00 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 1.968.750.000,00 | 229.687.500,00 | 0,00 | 2.198.437.500,00 | 656.250.000,00 | 114.843.750,00 | 0,00 | 771.093.750,00 |
| TIDAK_LANGSUNG | 105.000.000,00 | 12.250.000,00 | 0,00 | 117.250.000,00 | 35.000.000,00 | 6.125.000,00 | 0,00 | 41.125.000,00 |
| STAF_PABRIK | 163.125.000,00 | 19.031.250,00 | 0,00 | 182.156.250,00 | 54.375.000,00 | 19.031.250,00 | 0,00 | 73.406.250,00 |
| JUAL | 78.750.000,00 | 9.187.500,00 | 0,00 | 87.937.500,00 | 26.250.000,00 | 9.187.500,00 | 0,00 | 35.437.500,00 |
| UMUM | 202.500.000,00 | 23.625.000,00 | 0,00 | 226.125.000,00 | 67.500.000,00 | 23.625.000,00 | 0,00 | 91.125.000,00 |

### 3.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan = (harga − nilai sisa) ÷ umur | Dilepas (harga / akumulasi) | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| armada lama tug dan tongkang | 256.000.000.000 | 107.520.000.000,00 | 0 | 0 | (256.000.000.000 − 25.600.000.000) ÷ 180 = 1.280.000.000,00 | - | 0 | 256.000.000.000 | 108.800.000.000,00 | 0 |
| armada lama kapal kontainer | 220.000.000.000 | 79.200.000.000,00 | 0 | 0 | (220.000.000.000 − 22.000.000.000) ÷ 240 = 825.000.000,00 | - | 0 | 220.000.000.000 | 80.025.000.000,00 | 0 |
| armada lama kapal kargo umum | 180.000.000.000 | 81.000.000.000,00 | 0 | 0 | (180.000.000.000 − 18.000.000.000) ÷ 240 = 675.000.000,00 | - | 0 | 180.000.000.000 | 81.675.000.000,00 | 0 |
| peralatan bengkel baru | 0 | 0,00 | 900.000.000 | 0 | 0 | - | 0 | 0 | 0,00 | 900.000.000 |
| kendaraan pemasaran | 240.000.000 | 96.000.000,00 | 0 | 0 | (240.000.000 − 48.000.000) ÷ 96 = 2.000.000,00 | - | 0 | 240.000.000 | 98.000.000,00 | 0 |
| peralatan kantor | 36.000.000 | 18.000.000,00 | 0 | 0 | (36.000.000 − 0) ÷ 36 = 1.000.000,00 | - | 0 | 36.000.000 | 19.000.000,00 | 0 |

Sewa belum mulai: aset hak guna dan liabilitas sewa nol.

Biaya dibayar di muka: amortisasi saldo pembuka = min(300.000.000 ÷ 2; sisa 300.000.000) = 150.000.000; amortisasi pembayaran baru = 2.000.000; saldo akhir = 300.000.000 + 24.000.000 − 152.000.000 = 172.000.000.

Penyusutan per tujuan: PABRIK 2.780.000.000,00 (ke pool 3), JUAL 2.000.000,00, UMUM 1.000.000,00.

### 3.9 Pool, utilisasi, faktor serap, alokasi, upah awak, beban pokok (K-29..K-37)
Asuransi armada = (10 × 450.000.000 + 2 × 2.200.000.000 + 4 × 900.000.000) ÷ 12 × 1,004 = 1.045.833.333,33.

Bagian mengikuti kegiatan (K-29a): pemeliharaan pool 150.000 × 485,5 × 1,004 = 73.116.300,00; utilitas pool 40.000 × 485,5 × 1,004 = 19.497.680,00; jumlah 92.613.980,00.

Utilisasi armada (K-31) = unit-hari terpakai (272,397436 + 50,833333 + 105 = 428,230769) ÷ unit-hari siap 485,5 = 0,882040719. Faktor serap = min(1; 0,882040719 ÷ 0,8) = 1.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | tug dan tongkang | kapal kontainer | kapal kargo umum |
|---|---|---|---|---|---|---|---|---|
| sdm tidak langsung | 188.218.800,00 | 37.643.760,00 | 150.575.040,00 | 150.575.040,00 | 0,00 | 82.851.283,84 | 40.173.063,31 | 65.194.452,85 |
| staf armada | 287.005.725,00 | 0,00 | 287.005.725,00 | 287.005.725,00 | 0,00 | 126.335.906,85 | 61.257.957,02 | 99.411.861,13 |
| penyusutan armada | 2.780.000.000,00 | 0,00 | 2.780.000.000,00 | 2.780.000.000,00 | 0,00 | 1.746.446.961,89 | 346.426.364,57 | 687.126.673,53 |
| asuransi armada | 1.045.833.333,33 | 0,00 | 1.045.833.333,33 | 1.045.833.333,33 | 0,00 | 657.011.671,82 | 130.325.266,05 | 258.496.395,47 |
| izin dan uji berkala | 351.400.000,00 | 0,00 | 351.400.000,00 | 351.400.000,00 | 0,00 | 220.755.921,73 | 43.789.289,39 | 86.854.788,88 |
| pemeliharaan pool | 401.600.000,00 | 160.640.000,00 | 240.960.000,00 | 240.960.000,00 | 0,00 | 252.292.481,98 | 50.044.902,16 | 99.262.615,86 |
| telematika | 150.600.000,00 | 0,00 | 150.600.000,00 | 150.600.000,00 | 0,00 | 94.609.680,74 | 18.766.838,31 | 37.223.480,95 |
| utilitas pool | 80.320.000,00 | 40.160.000,00 | 40.160.000,00 | 40.160.000,00 | 0,00 | 50.458.496,40 | 10.008.980,43 | 19.852.523,17 |
| rumah tangga pool | 60.240.000,00 | 0,00 | 60.240.000,00 | 60.240.000,00 | 0,00 | 26.516.805,64 | 12.857.511,23 | 20.865.683,13 |
| **Jumlah** | 5.345.217.858,33 | 238.443.760,00 | 5.106.774.098,33 | 5.106.774.098,33 | 0,00 | 3.257.279.210,89 | 713.650.172,47 | 1.374.288.474,97 |

Alokasi memakai porsi orang-hari siap (44,018602% / 21,34381% / 34,637588%) untuk pool 1, 2, 9 dan porsi unit-hari siap (62,821833% / 12,46138% / 24,716787%) untuk pool 3–8. **Beban kapasitas menganggur = 0,00**.

| Kelas | Upah awak = SDM LANGSUNG × porsi kebutuhan awak | Overhead alokasi | Overhead mengikuti kegiatan | Overhead per kelas | Bunker | Pelumas | Servis | Perbaikan darurat | Uang jalan + rute + penanganan | Carteran masuk | Amortisasi docking | Penyusutan kapal kelolaan | Beban pokok per kelas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tug dan tongkang | 3.719.310.000,00 × 90 ÷ 206 = 1.624.941.262,14 | 3.257.279.210,89 | 92.613.980,00 × 305 ÷ 485,5 = 58.181.800,00 | 3.315.461.010,89 | 11.664.029.749,51 | 458.904.615,38 | 903.600.000,00 | 0 | 1.556.200.000,00 | 0,00 | 333.333.333,33 | 400.000.000,00 | 20.256.469.971,25 |
| kapal kontainer | 3.719.310.000,00 × 44 ÷ 206 = 794.415.728,16 | 713.650.172,47 | 92.613.980,00 × 60,5 ÷ 485,5 = 11.540.980,00 | 725.191.152,47 | 7.083.077.149,16 | 209.005.176,47 | 602.400.000,00 | 0 | 722.880.000,00 | 0,00 | 450.000.000,00 | 0,00 | 10.586.969.206,26 |
| kapal kargo umum | 3.719.310.000,00 × 72 ÷ 206 = 1.299.953.009,71 | 1.374.288.474,97 | 92.613.980,00 × 120 ÷ 485,5 = 22.891.200,00 | 1.397.179.674,97 | 7.860.791.951,35 | 240.544.615,38 | 822.797.307,69 | 0 | 2.281.590.000,00 | 1.500.000.000,00 | 416.666.666,67 | 0,00 | 15.819.523.225,78 |

**Beban pokok penjualan = 20.256.469.971,25 + 10.586.969.206,26 + 15.819.523.225,78 + menganggur 0,00 = 46.662.962.403,28**.

### 3.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)
- Pengiriman (K-40) = 0 = 0,00; komisi (K-41) = 15.249.486.000,00 × 1,25% = 190.618.575,00; promosi = 50.000.000 × 1,004 = 50.200.000,00; listing 0; beban penjualan khusus engine 150.000.000.
- Cadangan kerugian piutang akhir 551.760.358,05 − awal 365.000.000,00 = beban 186.760.358,05.
- **Beban penjualan** = 0,00 + 190.618.575,00 + 50.200.000,00 + 0 + SDM JUAL 140.040.350,00 + penyusutan JUAL 2.000.000,00 + kerugian piutang 186.760.358,05 + khusus engine 150.000.000 = **719.619.283,05**.
- Beban umum tunai = jumlah dasar 61.000.000 × 1,004 = 61.244.000,00. **Beban umum** = 61.244.000,00 + SDM UMUM 357.220.900,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 12.000.000 + amortisasi dibayar di muka 152.000.000 + biaya bersama 5.000.000 = **588.464.900,00**.
- **Lain-lain** = laba pelepasan register 0,00 + lain-lain 0 − provisi 3.000.000 + klaim pulih 0,00 + laba (rugi) pelepasan kapal kelolaan 0,00 = **-3.000.000,00**.
- **Laba usaha** = 59.540.873.307,69 − 46.662.962.403,28 − 719.619.283,05 − 588.464.900,00 + -3.000.000,00 = **11.566.826.721,36**.
- Penyusutan total (K-101) = register 2.783.000.000,00 + hak guna 0,00 + docking 1.200.000.000,00 + kapal kelolaan 400.000.000,00 = 4.383.000.000,00; EBITDA = 15.949.826.721,36.
- Beban keuangan = bunga kredit investasi 150.000.000.000 × 10% ÷ 12 = 1.250.000.000,00 + bunga rekening koran 5.000.000.000,00 × 12% ÷ 12 = 50.000.000,00 + bunga sewa 0,00 − pendapatan bunga 1.500.000 = **1.298.500.000,00**.
- **Laba sebelum pajak** = 11.566.826.721,36 − 1.298.500.000,00 = **10.268.326.721,36**.
- PPh (K-83): penghasilan kena pajak kumulatif = laba sebelum pajak kumulatif 10.268.326.721,36 + koreksi kumulatif 5.000.000 − rugi fiskal awal 60.000.000 = 10.213.326.721,36; PPh tahun berjalan = max(0; itu) × 22% = 2.246.931.878,70; beban pajak kini bulan ini = 2.246.931.878,70 − 0,00 = **2.246.931.878,70**.
- Pajak tangguhan (K-85): beban = saldo bulan lalu 200.000.000 − saldo bulan ini 180.000.000 = 20.000.000.
- **Laba bersih** = 10.268.326.721,36 − 2.246.931.878,70 − 20.000.000 = **8.001.394.842,66**. Penghasilan komprehensif lain 0; laba komprehensif 8.001.394.842,66.

### 3.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran = (32.373.695.000,00 × 100% + 11.917.692.307,69 × 100% + 15.249.486.000,00 × 100%) × 11% = 6.549.496.063,85.
- Overhead tunai engine (K-66) = pool 4–9 termasuk bagian bertarif 2.182.607.313,33 + servis 2.328.797.307,69 + rute 3.403.560.000,00 + penanganan 790.650.000,00 + carteran masuk 1.500.000.000,00 + perbaikan darurat 0 = 10.205.614.621,03. Uang jalan 366.460.000,00 tidak termasuk (dibayar tunai lewat kasbon, K-24).
- Dasar pembelian non-bahan = beban umum tunai 61.244.000,00 + overhead tunai engine 10.205.614.621,03 + pengiriman 0,00 + promosi 50.200.000,00 + listing 0 + khusus engine 150.000.000 = 10.467.058.621,03.
- PPN masukan = (input 17.762.449.120,23 + non-bahan 10.467.058.621,03 + capex register 900.000.000 + docking 0 + pembelian unit 0) × 11% × 90% = 2.883.821.266,38.
- Setoran = saldo kurang bayar bulan lalu = 3.000.000.000,00. **Saldo PPN** = 3.000.000.000,00 + 6.549.496.063,85 − 2.883.821.266,38 − 3.000.000.000,00 = **3.665.674.797,46** (kurang bayar).
- **Utang PPh** = 1.500.000.000,00 + 2.246.931.878,70 − PPh 25 1.200.000.000 − PPh 29 0 = **2.546.931.878,70**.

### 3.12 Modal kerja (K-90..K-96)
- Piutang: kontrak angkut per ton 32.373.695.000,00 × (1 + 100% × 11%) × 30 ÷ 31 = 34.775.614.306,45; sewa berjangka per hari 11.917.692.307,69 × (1 + 100% × 11%) × 15 ÷ 31 = 6.400.954.094,29; voyage spot 15.249.486.000,00 × (1 + 100% × 11%) × 21 ÷ 31 = 11.466.629.634,19; jumlah 52.643.198.034,94; cadangan 551.760.358,05.
- Utang usaha = 17.762.449.120,23 × (1 + 11% × 90%) × 14 ÷ 31 = 8.815.904.585,93. Utang lain-lain = 10.467.058.621,03 × 1,099 × 21 ÷ 31 = 7.792.556.319,83. Akrual = (61.244.000,00 + 10.205.614.621,03) × 5 ÷ 31 = 1.655.944.938,88.
- Liabilitas imbalan kerja = 6.000.000.000 + 12.000.000 − 0 + 0 = 6.012.000.000. Provisi = 500.000.000 + 3.000.000 − 0 = 503.000.000.
- **Aset modal kerja** = piutang 52.643.198.034,94 − cadangan 551.760.358,05 + persediaan 8.246.095.862,98 + kasbon 82.749.032,26 + piutang klaim 0,00 + uang muka pemasok 1.500.000.000 + dibayar di muka 172.000.000 = **62.092.282.572,12**.
- **Liabilitas modal kerja** = utang usaha 8.815.904.585,93 + utang lain 7.792.556.319,83 + uang muka pelanggan 6.000.000.000 + akrual 1.655.944.938,88 + THR 2.811.906.250,00 + gaji 626.341.935,48 + BPJS 110.284.524,19 + bonus 1.012.187.500,00 + imbalan kerja 6.012.000.000 + utang PPh 2.546.931.878,70 + saldo PPN 3.665.674.797,46 + provisi 503.000.000 = **41.552.732.730,47**.

### 3.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 8.001.394.842,66 + penyusutan 4.383.000.000,00 + beban pajak tangguhan 20.000.000 − laba pelepasan register 0,00 − laba (rugi) pelepasan unit 0,00 − kenaikan aset modal kerja (62.092.282.572,12 − 56.035.000.000,00) + kenaikan liabilitas modal kerja (41.552.732.730,47 − 37.433.690.322,00) − pengukuran kembali nonkas 0 = **10.466.154.679,01**.
- **Investasi** = hasil pelepasan register 0 + hasil pelepasan unit 0 − capex 900.000.000 − docking 0 − pembelian unit 0 = **-900.000.000**.
- **Pendanaan sebelum rekening koran** = pencairan 0 − angsuran 2.500.000.000 − pokok sewa 0,00 + setoran modal 0 − dividen 0 = **-2.500.000.000,00**.
- Kas sebelum rekening koran = 40.000.000.000,00 + 10.466.154.679,01 + -900.000.000 + -2.500.000.000,00 = 47.066.154.679,01; di atas kas minimum 15.000.000.000: kelebihan 32.066.154.679,01, saldo rekening koran 5.000.000.000,00; dilunasi 5.000.000.000,00. Saldo rekening koran akhir 0,00.
- **Pendanaan** = -7.500.000.000,00; arus kas bersih = 2.066.154.679,01; **kas akhir = 42.066.154.679,01**. Uji kas metode langsung: penerimaan 50.248.671.336,60 − pengeluaran 48.182.516.657,59 memberi kas akhir 42.066.154.679,01 (selisih 0,00).

### 3.14 Neraca (K-102)
- **Jumlah aset** = kas 42.066.154.679,01 + aset modal kerja 62.092.282.572,12 + aset tetap register (656.276.000.000 − 270.617.000.000,00) + AdP 900.000.000 + hak guna 0,00 + aset kelolaan engine 62.400.000.000,00 + pajak tangguhan 180.000.000 = **553.297.437.251,13**.
- **Jumlah liabilitas** = liabilitas modal kerja 41.552.732.730,47 + kredit investasi 147.500.000.000 + rekening koran 0,00 + liabilitas sewa 0,00 = **189.052.732.730,47**.
- **Ekuitas** = modal 300.000.000.000 + saldo laba (56.243.309.678,00 + 8.001.394.842,66 − 0 = 64.244.704.520,66) + akumulasi OCI 0 = **364.244.704.520,66**. Aset − liabilitas − ekuitas = 0,00.

## 4. Hitungan tangan Februari 2027 (2027-02, 28 hari, hari kerja 24, indeks inflasi 1,010024, indeks upah 1,05)

### 4.1 Armada, hari siap, awak (K-10, K-11)
| Kelas | Tersedia | Dibeli | Dilepas | Armada akhir | Hari tidak siap = off-hire ÷ 24 + docking | Hari siap = kerja + libur berlayar − tidak siap | Unit-hari siap | Kebutuhan awak | Orang-hari siap |
|---|---|---|---|---|---|---|---|---|---|
| tug dan tongkang | 10 | 1 | 0 | 11 | 12 ÷ 24 + 2 = 2,5 | 24 + 4 − 2,5 = 25,5 | 10 × 25,5 = 255 | 10 × 9 = 90 | 2.295 |
| kapal kontainer | 2 | 0 | 0 | 2 | 18 ÷ 24 + 0 = 0,75 | 24 + 4 − 0,75 = 27,25 | 2 × 27,25 = 54,5 | 2 × 22 = 44 | 1.199 |
| kapal kargo umum | 4 | 0 | 0 | 4 | 24 ÷ 24 + 0 = 1 | 24 + 4 − 1 = 27 | 4 × 27 = 108 | 4 × 18 = 72 | 1.944 |

### 4.2 Hari voyage dan pendapatan (K-11b..K-16)
| Kelas | Kontrak | Hari layar = mil ÷ mil per hari | Laytime terpakai (jam) | Hari voyage = layar + laytime ÷ 24 + tunda ÷ 24 | Voyage: sendiri + carteran | Muatan efektif | Freight atau sewa per voyage |
|---|---|---|---|---|---|---|---|
| tug dan tongkang | kontrak angkut per ton | 500 ÷ 130 = 3,846154 | 6 + 30 + 18 + 30 = 84 | 3,846154 + 84 ÷ 24 + 6 ÷ 24 = 7,596154 | 16 + 0 = 16 | min(7.800; 8.000) = 7.800 | 95.000 × 7.800 = 741.000.000,00 |
| tug dan tongkang | sewa berjangka per hari | 400 ÷ 130 = 3,076923 | 4 + 24 + 12 + 24 = 64 | 3,076923 + 64 ÷ 24 + 4 ÷ 24 = 5,910256 | 8 + 0 = 8 | min(7.600; 8.000) = 7.600 | 110.000.000 × 5,910256 = 650.128.205,13 |
| tug dan tongkang | voyage spot | 650 ÷ 130 = 5 | 8 + 36 + 24 + 36 = 104 | 5 + 104 ÷ 24 + 8 ÷ 24 = 9,666667 | 2 + 0 = 2 | min(7.500; 8.000) = 7.500 | 115.000 × 7.500 = 862.500.000,00 |
| kapal kontainer | kontrak angkut per ton | 1.200 ÷ 300 = 4 | 4 + 20 + 10 + 20 = 54 | 4 + 54 ÷ 24 + 0 ÷ 24 = 6,25 | 3 + 0 = 3 | min(9.000; 11.000) = 9.000 | 210.000 × 9.000 = 1.890.000.000,00 |
| kapal kontainer | sewa berjangka per hari | 1.000 ÷ 300 = 3,333333 | 4 + 16 + 8 + 16 = 44 | 3,333333 + 44 ÷ 24 + 0 ÷ 24 = 5,166667 | 5 + 0 = 5 | min(8.500; 11.000) = 8.500 | 260.000.000 × 5,166667 = 1.343.333.333,33 |
| kapal kargo umum | kontrak angkut per ton | 900 ÷ 240 = 3,75 | 8 + 48 + 24 + 48 = 128 | 3,75 + 128 ÷ 24 + 4 ÷ 24 = 9,25 | 5 + 0 = 5 | min(6.800; 7.000) = 6.800 | 200.000 × 6.800 = 1.360.000.000,00 |
| kapal kargo umum | voyage spot | 1.100 ÷ 240 = 4,583333 | 10 + 54 + 30 + 54 = 148 | 4,583333 + 148 ÷ 24 + 6 ÷ 24 = 11 | 3 + 1 = 4 | min(7.200; 7.000) = 7.000 | 232.000 × 7.000 = 1.624.000.000,00 |

| Kelas | Kontrak | Tarif dasar | Jam lewat | Demurrage = voyage × jam lewat × tarif ÷ 24 | Potongan | Klaim susut | Pendapatan neto |
|---|---|---|---|---|---|---|---|
| tug dan tongkang | kontrak angkut per ton | 16 × 741.000.000,00 = 11.856.000.000,00 | maks(0; 84 − 72) = 12 | 16 × 12 × 60.000.000 ÷ 24 = 480.000.000,00 | 2% → 237.120.000,00 | 0,75% → 88.920.000,00 | 12.009.960.000,00 |
| tug dan tongkang | sewa berjangka per hari | 8 × 650.128.205,13 = 5.201.025.641,03 | maks(0; 64 − 0) = 64 | 8 × 64 × 0 ÷ 24 = 0,00 | 0% → 0,00 | 0% → 0,00 | 5.201.025.641,03 |
| tug dan tongkang | voyage spot | 2 × 862.500.000,00 = 1.725.000.000,00 | maks(0; 104 − 96) = 8 | 2 × 8 × 60.000.000 ÷ 24 = 40.000.000,00 | 0% → 0,00 | 0,6% → 10.350.000,00 | 1.754.650.000,00 |
| kapal kontainer | kontrak angkut per ton | 3 × 1.890.000.000,00 = 5.670.000.000,00 | maks(0; 54 − 60) = 0 | 3 × 0 × 150.000.000 ÷ 24 = 0,00 | 0% → 0,00 | 0% → 0,00 | 5.670.000.000,00 |
| kapal kontainer | sewa berjangka per hari | 5 × 1.343.333.333,33 = 6.716.666.666,67 | maks(0; 44 − 0) = 44 | 5 × 44 × 0 ÷ 24 = 0,00 | 0% → 0,00 | 0% → 0,00 | 6.716.666.666,67 |
| kapal kargo umum | kontrak angkut per ton | 5 × 1.360.000.000,00 = 6.800.000.000,00 | maks(0; 128 − 120) = 8 | 5 × 8 × 70.000.000 ÷ 24 = 116.666.666,67 | 0% → 0,00 | 0% → 0,00 | 6.916.666.666,67 |
| kapal kargo umum | voyage spot | 4 × 1.624.000.000,00 = 6.496.000.000,00 | maks(0; 148 − 132) = 16 | 4 × 16 × 75.000.000 ÷ 24 = 200.000.000,00 | 0% → 0,00 | 0,6% → 38.976.000,00 | 6.657.024.000,00 |

Pendapatan neto per jenis kontrak: kontrak angkut per ton 24.596.626.666,67; sewa berjangka per hari 11.917.692.307,69; voyage spot 8.411.674.000,00. **Pendapatan bersih = 44.925.992.974,36**.

### 4.3 Hari layar total dan pemakaian input (K-20, K-21)
| Kelas | Hari layar bermuatan = Σ voyage sendiri × hari layar | Hari layar total = bermuatan ÷ (1 − ballast) | Bunker (t) | Pelumas |
|---|---|---|---|---|
| tug dan tongkang | 16 × 3,846154 + 8 × 3,076923 + 2 × 5 = 96,153846 | 96,153846 ÷ 0,55 = 174,825175 | 174,825175 × 3,5 × 1,02 = 624,125874 | 174,825175 × 40 × 1,03 = 7.202,797203 |
| kapal kontainer | 3 × 4 + 5 × 3,333333 = 28,666667 | 28,666667 ÷ 0,85 = 33,72549 | 33,72549 × 14 × 1,02 = 481,6 | 33,72549 × 120 × 1,03 = 4.168,470588 |
| kapal kargo umum | 5 × 3,75 + 3 × 4,583333 = 32,5 | 32,5 ÷ 0,65 = 50 | 50 × 9 × 1,02 = 459 | 50 × 80 × 1,03 = 4.120 |

### 4.4 Pembelian dan persediaan input (K-22, K-23)
| Input | Pemakaian | Target = pemakaian bulan berikut × hari stok ÷ hari kalender | Dibeli = maks(0; pemakaian + target − stok awal) | Stok akhir | Nilai pembelian | Harga rata-rata | Nilai dipakai | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| bunker | 1.564,725874 | 2.062,438986 × 10 ÷ 28 = 736,585352 | maks(0; 1.564,725874 + 736,585352 − 504,750282 = 1.796,560944) = 1.796,560944 | 736,585352 | 1.796,560944 × 13.000.000 = 23.355.292.275,87 | (6.514.550.270,22 + 23.355.292.275,87) ÷ (504,750282 + 1.796,560944) = 12.979.488,478162 | 20.309.341.454,70 | 9.560.501.091,39 |
| pelumas | 15.491,267791 | 20.916,795969 × 45 ÷ 28 = 33.616,279235 | maks(0; 15.491,267791 + 33.616,279235 − 39.353,308926 = 9.754,2381) = 9.754,2381 | 33.616,279235 | 9.754,2381 × 45.000 = 438.940.714,51 | (1.731.545.592,76 + 438.940.714,51) ÷ (39.353,308926 + 9.754,2381) = 44.198,630123 | 684.692.815,23 | 1.485.793.492,04 |

Pembelian input operasi = 23.794.232.990,38. Persediaan akhir = 11.046.294.583,42.

### 4.5 Biaya kapal per kelas (K-23..K-27)
| Kelas | Bunker | Pelumas | Uang jalan (× indeks) | Pelabuhan dan agen (× indeks) | Penanganan (× indeks) | Carteran masuk | Servis = (hari layar total × per hari + kapal × per bulan) × indeks | Perbaikan darurat | Klaim pulih |
|---|---|---|---|---|---|---|---|---|---|
| tug dan tongkang | 624,125874 × 12.979.488,478162 = 8.100.834.592,14 | 7.202,797203 × 44.198,630123 = 318.353.769,42 | (16 × 8.000.000 + 2 × 9.000.000) → 147.463.504,00 | (16 × 45.000.000 + 2 × 55.000.000) → 838.319.920,00 | (0) → 0,00 | 0 = 0,00 | (174,825175 × 0 + 10 × 90.000.000) → 909.021.600,00 | 1.500.000.000 | × 70% = 1.050.000.000 |
| kapal kontainer | 481,6 × 12.979.488,478162 = 6.250.921.651,08 | 4.168,470588 × 44.198,630123 = 184.240.689,71 | (0) → 0,00 | (3 × 180.000.000) → 545.412.960,00 | (0) → 0,00 | 0 = 0,00 | (33,72549 × 0 + 2 × 300.000.000) → 606.014.400,00 | 0 | × 0% = 0 |
| kapal kargo umum | 459 × 12.979.488,478162 = 5.957.585.211,48 | 4.120 × 44.198,630123 = 182.098.356,11 | (5 × 12.000.000 + 3 × 14.000.000) → 103.022.448,00 | (5 × 120.000.000 + 3 × 140.000.000) → 1.030.224.480,00 | (3 × 7.000 × 25.000) → 530.262.600,00 | 1 × 1.000.000.000 = 1.000.000.000,00 | (50 × 1.500.000 + 4 × 180.000.000) → 802.969.080,00 | 0 | × 50% = 0 |

Kasbon = 250.485.952,00 × 7 ÷ 28 = 62.621.488,00.
Piutang klaim asuransi (K-27) = klaim bulan ini 1.050.000.000,00 × min(1; 60 ÷ 28) = 1.050.000.000,00, ditambah klaim bulan lalu 0,00 × min(1; 32 ÷ 31) = 0,00; saldo **1.050.000.000,00**. Cek hari klaim (memo) -1.

### 4.6 Aset kelolaan engine (K-28, K-28a, K-28b)
| Kelas | Docking: saldo awal | Pengeluaran | Amortisasi pengeluaran baru | Amortisasi saldo pembuka = min(saldo pembuka ÷ sisa umur; sisa belum diamortisasi) | Saldo akhir |
|---|---|---|---|---|---|
| tug dan tongkang | 5.666.666.666,67 | 4.500.000.000 | 4.500.000.000 ÷ 30 = 150.000.000,00 | min(6.000.000.000 ÷ 18; 5.666.666.666,67) = 333.333.333,33 | 5.666.666.666,67 + 4.500.000.000 − 483.333.333,33 = 9.683.333.333,33 |
| kapal kontainer | 8.550.000.000,00 | 0 | 0 | min(9.000.000.000 ÷ 20; 8.550.000.000,00) = 450.000.000,00 | 8.550.000.000,00 + 0 − 450.000.000,00 = 8.100.000.000,00 |
| kapal kargo umum | 4.583.333.333,33 | 0 | 0 | min(5.000.000.000 ÷ 12; 4.583.333.333,33) = 416.666.666,67 | 4.583.333.333,33 + 0 − 416.666.666,67 = 4.166.666.666,67 |

| Kelas | Unit kelolaan awal | Dibeli × harga | Dilepas = min(isian; unit awal) | Nilai buku per unit | Nilai buku dilepas | Hasil kas | Laba (rugi) pelepasan |
|---|---|---|---|---|---|---|---|
| tug dan tongkang | 2 | 1 × 34.000.000.000 = 34.000.000.000 | min(0; 2) = 0 | 43.600.000.000,00 ÷ 2 = 21.800.000.000,00 | 0,00 | 0 | 0,00 |
| kapal kontainer | 0 | 0 | min(0; 0) = 0 | 0 (unit awal nol) | 0,00 | 0 | 0,00 |
| kapal kargo umum | 0 | 0 | min(0; 0) = 0 | 0 (unit awal nol) | 0,00 | 0 | 0,00 |

| Kelas | Penyusutan saldo pembuka = min(dasar ÷ sisa umur; sisa pembuka; nilai buku awal − dilepas) | Penyusutan pembelian baru = min(Σ cicilan − cicilan yang dilepas; batas) | Penyusutan kapal kelolaan | Nilai buku akhir = awal + beli − penyusutan − dilepas | Unit kelolaan akhir |
|---|---|---|---|---|---|
| tug dan tongkang | min(44.000.000.000,00 ÷ 110 = 400.000.000,00; 43.600.000.000,00; 43.600.000.000,00) = 400.000.000,00 | min(34.000.000.000 ÷ 180 = 188.888.888,89; 77.200.000.000,00) = 188.888.888,89 | 588.888.888,89 | 43.600.000.000,00 + 34.000.000.000 − 588.888.888,89 − 0,00 = 77.011.111.111,11 | 3 |
| kapal kontainer | 0 | 0 | 0,00 | 0,00 + 0 − 0,00 − 0,00 = 0,00 | 0 |
| kapal kargo umum | 0 | 0 | 0,00 | 0,00 + 0 − 0,00 − 0,00 = 0,00 | 0 |

Aset tetap kelolaan engine = docking 21.950.000.000,00 + kapal kelolaan 77.011.111.111,11 = 98.961.111.111,11.

### 4.7 SDM per kelompok (K-50..K-58)
Upah harian dan premi awak (K-52): jam awak harian = 3 × 40 = 120 jam; upah harian = 120 × 30.000 × 1,05 = 3.780.000,00; premi = (16 × 3.000.000) × 1,05 = 50.400.000,00; jumlah 54.180.000,00.

| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | Upah harian dan premi | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = (gaji + harian) × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 13.125.000 | 210 × 13.125.000 × 1,1 = 3.031.875.000 | 54.180.000,00 | 229.687.500,00 | 114.843.750,00 | 100.800.000 + 101.981.250 + 14.883.750 + 8.268.750 + 42.000.000 = 267.933.750 | 3.698.520.000,00 | 3.086.055.000,00 × 5 ÷ 28 = 551.081.250,00 | 267.933.750 × 10 ÷ 28 = 95.690.625,00 |
| TIDAK_LANGSUNG | 7.350.000 | 20 × 7.350.000 × 1,05 = 154.350.000 | 0,00 | 12.250.000,00 | 6.125.000,00 | 5.880.000 + 5.439.000 + 793.800 + 441.000 + 2.940.000 = 15.493.800 | 188.218.800,00 | 154.350.000,00 × 5 ÷ 28 = 27.562.500,00 | 15.493.800 × 10 ÷ 28 = 5.533.500,00 |
| STAF_PABRIK | 15.225.000 | 15 × 15.225.000 × 1 = 228.375.000 | 0,00 | 19.031.250,00 | 19.031.250,00 | 7.200.000 + 8.449.875 + 1.233.225 + 685.125 + 3.000.000 = 20.568.225 | 287.005.725,00 | 228.375.000,00 × 5 ÷ 28 = 40.781.250,00 | 20.568.225 × 10 ÷ 28 = 7.345.794,64 |
| JUAL | 11.025.000 | 10 × 11.025.000 × 1 = 110.250.000 | 0,00 | 9.187.500,00 | 9.187.500,00 | 4.410.000 + 4.079.250 + 595.350 + 330.750 + 2.000.000 = 11.415.350 | 140.040.350,00 | 110.250.000,00 × 5 ÷ 28 = 19.687.500,00 | 11.415.350 × 10 ÷ 28 = 4.076.910,71 |
| UMUM | 14.175.000 | 20 × 14.175.000 × 1 = 283.500.000 | 0,00 | 23.625.000,00 | 23.625.000,00 | 9.600.000 + 10.489.500 + 1.530.900 + 850.500 + 4.000.000 = 26.470.900 | 357.220.900,00 | 283.500.000,00 × 5 ÷ 28 = 50.625.000,00 | 26.470.900 × 10 ÷ 28 = 9.453.892,86 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 2.198.437.500,00 | 229.687.500,00 | 0,00 | 2.428.125.000,00 | 771.093.750,00 | 114.843.750,00 | 885.937.500,00 | 0,00 |
| TIDAK_LANGSUNG | 117.250.000,00 | 12.250.000,00 | 0,00 | 129.500.000,00 | 41.125.000,00 | 6.125.000,00 | 47.250.000,00 | 0,00 |
| STAF_PABRIK | 182.156.250,00 | 19.031.250,00 | 0,00 | 201.187.500,00 | 73.406.250,00 | 19.031.250,00 | 92.437.500,00 | 0,00 |
| JUAL | 87.937.500,00 | 9.187.500,00 | 0,00 | 97.125.000,00 | 35.437.500,00 | 9.187.500,00 | 44.625.000,00 | 0,00 |
| UMUM | 226.125.000,00 | 23.625.000,00 | 0,00 | 249.750.000,00 | 91.125.000,00 | 23.625.000,00 | 114.750.000,00 | 0,00 |

### 4.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan = (harga − nilai sisa) ÷ umur | Dilepas (harga / akumulasi) | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| armada lama tug dan tongkang | 256.000.000.000 | 108.800.000.000,00 | 0 | 0 | (256.000.000.000 − 25.600.000.000) ÷ 180 = 1.280.000.000,00 | - | 0 | 256.000.000.000 | 110.080.000.000,00 | 0 |
| armada lama kapal kontainer | 220.000.000.000 | 80.025.000.000,00 | 0 | 0 | (220.000.000.000 − 22.000.000.000) ÷ 240 = 825.000.000,00 | - | 0 | 220.000.000.000 | 80.850.000.000,00 | 0 |
| armada lama kapal kargo umum | 180.000.000.000 | 81.675.000.000,00 | 0 | 0 | (180.000.000.000 − 18.000.000.000) ÷ 240 = 675.000.000,00 | - | 0 | 180.000.000.000 | 82.350.000.000,00 | 0 |
| peralatan bengkel baru | 0 | 0,00 | 600.000.000 | 1.500.000.000 | (1.500.000.000 − 50.000.000) ÷ 60 = 24.166.666,67 | - | 0 | 1.500.000.000 | 24.166.666,67 | 0 |
| kendaraan pemasaran | 240.000.000 | 98.000.000,00 | 0 | 0 | (240.000.000 − 48.000.000) ÷ 96 = 2.000.000,00 | - | 0 | 240.000.000 | 100.000.000,00 | 0 |
| peralatan kantor | 36.000.000 | 19.000.000,00 | 0 | 0 | (36.000.000 − 0) ÷ 36 = 1.000.000,00 | - | 0 | 36.000.000 | 20.000.000,00 | 0 |

Sewa mulai bulan ini: nilai kini anuitas di muka = 25.000.000 × (1 − (1 + 0,01)^−36) ÷ 0,01 × (1 + 0,01) = 760.214.502,19. Liabilitas akhir = 760.214.502,19 − 25.000.000 = 735.214.502,19; bunga 0. Penyusutan hak guna = 760.214.502,19 ÷ 36 = 21.117.069,51; aset hak guna akhir 739.097.432,69. Porsi pokok 25.000.000,00.

Biaya dibayar di muka: amortisasi saldo pembuka = min(300.000.000 ÷ 2; sisa 150.000.000) = 150.000.000; amortisasi pembayaran baru = 2.000.000; saldo akhir = 172.000.000 + 0 − 152.000.000 = 20.000.000.

Penyusutan per tujuan: PABRIK 2.825.283.736,17 (ke pool 3), JUAL 2.000.000,00, UMUM 1.000.000,00.

### 4.9 Pool, utilisasi, faktor serap, alokasi, upah awak, beban pokok (K-29..K-37)
Asuransi armada = (10 × 450.000.000 + 2 × 2.200.000.000 + 4 × 900.000.000) ÷ 12 × 1,010024 = 1.052.108.333,33.

Bagian mengikuti kegiatan (K-29a): pemeliharaan pool 150.000 × 417,5 × 1,010024 = 63.252.753,00; utilitas pool 40.000 × 417,5 × 1,010024 = 16.867.400,80; jumlah 80.120.153,80.

Utilisasi armada (K-31) = unit-hari terpakai (188,153846 + 44,583333 + 79,25 = 311,987179) ÷ unit-hari siap 417,5 = 0,747274681. Faktor serap = min(1; 0,747274681 ÷ 0,8) = 0,934093352.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | tug dan tongkang | kapal kontainer | kapal kargo umum |
|---|---|---|---|---|---|---|---|---|
| sdm tidak langsung | 188.218.800,00 | 37.643.760,00 | 150.575.040,00 | 140.651.143,80 | 9.923.896,20 | 75.245.826,45 | 39.311.436,13 | 63.737.641,23 |
| staf armada | 287.005.725,00 | 0,00 | 287.005.725,00 | 268.090.139,64 | 18.915.585,36 | 113.142.124,03 | 59.109.981,14 | 95.838.034,47 |
| penyusutan armada | 2.825.283.736,17 | 0,00 | 2.825.283.736,17 | 2.639.078.754,79 | 186.204.981,38 | 1.611.892.413,10 | 344.502.496,13 | 682.683.845,55 |
| asuransi armada | 1.052.108.333,33 | 0,00 | 1.052.108.333,33 | 982.767.399,50 | 69.340.933,84 | 600.253.142,21 | 128.289.397,06 | 254.224.860,23 |
| izin dan uji berkala | 353.508.400,00 | 0,00 | 353.508.400,00 | 330.209.846,23 | 23.298.553,77 | 201.685.055,78 | 43.105.237,41 | 85.419.553,04 |
| pemeliharaan pool | 404.009.600,00 | 161.603.840,00 | 242.405.760,00 | 226.429.608,84 | 15.976.151,16 | 237.002.465,76 | 50.653.468,17 | 100.377.514,91 |
| telematika | 151.503.600,00 | 0,00 | 151.503.600,00 | 141.518.505,53 | 9.985.094,47 | 86.436.452,48 | 18.473.673,18 | 36.608.379,87 |
| utilitas pool | 80.801.920,00 | 40.400.960,00 | 40.400.960,00 | 37.738.268,14 | 2.662.691,86 | 47.725.756,11 | 10.200.210,62 | 20.213.261,41 |
| rumah tangga pool | 60.601.440,00 | 0,00 | 60.601.440,00 | 56.607.402,21 | 3.994.037,79 | 23.890.030,91 | 12.481.109,83 | 20.236.261,47 |
| **Jumlah** | 5.403.041.554,51 | 239.648.560,00 | 5.163.392.994,51 | 4.823.091.068,68 | 340.301.925,82 | 2.997.273.266,83 | 706.127.009,67 | 1.359.339.352,18 |

Alokasi memakai porsi orang-hari siap (42,203016% / 22,048547% / 35,748437%) untuk pool 1, 2, 9 dan porsi unit-hari siap (61,077844% / 13,053892% / 25,868263%) untuk pool 3–8. **Beban kapasitas menganggur = 340.301.925,82**.

| Kelas | Upah awak = SDM LANGSUNG × porsi kebutuhan awak | Overhead alokasi | Overhead mengikuti kegiatan | Overhead per kelas | Bunker | Pelumas | Servis | Perbaikan darurat | Uang jalan + rute + penanganan | Carteran masuk | Amortisasi docking | Penyusutan kapal kelolaan | Beban pokok per kelas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tug dan tongkang | 3.698.520.000,00 × 90 ÷ 206 = 1.615.858.252,43 | 2.997.273.266,83 | 80.120.153,80 × 255 ÷ 417,5 = 48.935.662,80 | 3.046.208.929,63 | 8.100.834.592,14 | 318.353.769,42 | 909.021.600,00 | 1.500.000.000 | 985.783.424,00 | 0,00 | 483.333.333,33 | 588.888.888,89 | 17.548.282.789,83 |
| kapal kontainer | 3.698.520.000,00 × 44 ÷ 206 = 789.975.145,63 | 706.127.009,67 | 80.120.153,80 × 54,5 ÷ 417,5 = 10.458.798,52 | 716.585.808,19 | 6.250.921.651,08 | 184.240.689,71 | 606.014.400,00 | 0 | 545.412.960,00 | 0,00 | 450.000.000,00 | 0,00 | 9.543.150.654,61 |
| kapal kargo umum | 3.698.520.000,00 × 72 ÷ 206 = 1.292.686.601,94 | 1.359.339.352,18 | 80.120.153,80 × 108 ÷ 417,5 = 20.725.692,48 | 1.380.065.044,66 | 5.957.585.211,48 | 182.098.356,11 | 802.969.080,00 | 0 | 1.663.509.528,00 | 1.000.000.000,00 | 416.666.666,67 | 0,00 | 12.695.580.488,86 |

**Beban pokok penjualan = 17.548.282.789,83 + 9.543.150.654,61 + 12.695.580.488,86 + menganggur 340.301.925,82 = 40.127.315.859,12**.

### 4.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)
- Pengiriman (K-40) = 0 = 0,00; komisi (K-41) = 8.411.674.000,00 × 1,25% = 105.145.925,00; promosi = 50.000.000 × 1,010024 = 50.501.200,00; listing 75.000.000; beban penjualan khusus engine 90.000.000.
- Cadangan kerugian piutang akhir 432.998.799,24 − awal 551.760.358,05 = beban -118.761.558,81.
- **Beban penjualan** = 0,00 + 105.145.925,00 + 50.501.200,00 + 75.000.000 + SDM JUAL 140.040.350,00 + penyusutan JUAL 2.000.000,00 + kerugian piutang -118.761.558,81 + khusus engine 90.000.000 = **343.925.916,19**.
- Beban umum tunai = jumlah dasar 61.000.000 × 1,010024 = 61.611.464,00. **Beban umum** = 61.611.464,00 + SDM UMUM 357.220.900,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 12.000.000 + amortisasi dibayar di muka 152.000.000 + biaya bersama 5.000.000 = **588.832.364,00**.
- **Lain-lain** = laba pelepasan register 0,00 + lain-lain 2.000.000 − provisi 40.000.000 + klaim pulih 1.050.000.000,00 + laba (rugi) pelepasan kapal kelolaan 0,00 = **1.012.000.000,00**.
- **Laba usaha** = 44.925.992.974,36 − 40.127.315.859,12 − 343.925.916,19 − 588.832.364,00 + 1.012.000.000,00 = **4.877.918.835,04**.
- Penyusutan total (K-101) = register 2.807.166.666,67 + hak guna 21.117.069,51 + docking 1.350.000.000,00 + kapal kelolaan 588.888.888,89 = 4.767.172.625,06; EBITDA = 9.645.091.460,11.
- Beban keuangan = bunga kredit investasi 147.500.000.000 × 10% ÷ 12 = 1.229.166.666,67 + bunga rekening koran 0,00 × 12% ÷ 12 = 0,00 + bunga sewa 0,00 − pendapatan bunga 1.500.000 = **1.227.666.666,67**.
- **Laba sebelum pajak** = 4.877.918.835,04 − 1.227.666.666,67 = **3.650.252.168,38**.
- PPh (K-83): penghasilan kena pajak kumulatif = laba sebelum pajak kumulatif 13.918.578.889,74 + koreksi kumulatif 10.000.000 − rugi fiskal awal 60.000.000 = 13.868.578.889,74; PPh tahun berjalan = max(0; itu) × 22% = 3.051.087.355,74; beban pajak kini bulan ini = 3.051.087.355,74 − 2.246.931.878,70 = **804.155.477,04**.
- Pajak tangguhan (K-85): beban = saldo bulan lalu 180.000.000 − saldo bulan ini 150.000.000 = 30.000.000.
- **Laba bersih** = 3.650.252.168,38 − 804.155.477,04 − 30.000.000 = **2.816.096.691,33**. Penghasilan komprehensif lain 0; laba komprehensif 2.816.096.691,33.

### 4.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran = (24.596.626.666,67 × 100% + 11.917.692.307,69 × 100% + 8.411.674.000,00 × 100%) × 11% = 4.941.859.227,18.
- Overhead tunai engine (K-66) = pool 4–9 termasuk bagian bertarif 2.182.653.447,13 + servis 2.318.005.080,00 + rute 2.413.957.360,00 + penanganan 530.262.600,00 + carteran masuk 1.000.000.000,00 + perbaikan darurat 1.500.000.000 = 9.944.878.487,13. Uang jalan 250.485.952,00 tidak termasuk (dibayar tunai lewat kasbon, K-24).
- Dasar pembelian non-bahan = beban umum tunai 61.611.464,00 + overhead tunai engine 9.944.878.487,13 + pengiriman 0,00 + promosi 50.501.200,00 + listing 75.000.000 + khusus engine 90.000.000 = 10.221.991.151,13.
- PPN masukan = (input 23.794.232.990,38 + non-bahan 10.221.991.151,13 + capex register 600.000.000 + docking 4.500.000.000 + pembelian unit 34.000.000.000) × 11% × 90% = 7.238.506.190,01.
- Setoran = saldo kurang bayar bulan lalu = 3.665.674.797,46. **Saldo PPN** = 3.665.674.797,46 + 4.941.859.227,18 − 7.238.506.190,01 − 3.665.674.797,46 = **-2.296.646.962,83** (**lebih bayar**, tetap di liabilitas modal kerja sebagai angka negatif, K-82 dan K-96).
- **Utang PPh** = 2.546.931.878,70 + 804.155.477,04 − PPh 25 1.200.000.000 − PPh 29 0 = **2.151.087.355,74**.

### 4.12 Modal kerja (K-90..K-96)
- Piutang: kontrak angkut per ton 24.596.626.666,67 × (1 + 100% × 11%) × 30 ÷ 28 = 29.252.416.714,29; sewa berjangka per hari 11.917.692.307,69 × (1 + 100% × 11%) × 15 ÷ 28 = 7.086.770.604,40; voyage spot 8.411.674.000,00 × (1 + 100% × 11%) × 21 ÷ 28 = 7.002.718.605,00; jumlah 43.341.905.923,68; cadangan 432.998.799,24.
- Utang usaha = 23.794.232.990,38 × (1 + 11% × 90%) × 14 ÷ 28 = 13.074.931.028,21. Utang lain-lain = 10.221.991.151,13 × 1,099 × 21 ÷ 28 = 8.425.476.206,32. Akrual = (61.611.464,00 + 9.944.878.487,13) × 5 ÷ 28 = 1.786.873.205,56.
- Liabilitas imbalan kerja = 6.012.000.000 + 12.000.000 − 30.000.000 + 0 = 5.994.000.000. Provisi = 503.000.000 + 40.000.000 − 0 = 543.000.000.
- **Aset modal kerja** = piutang 43.341.905.923,68 − cadangan 432.998.799,24 + persediaan 11.046.294.583,42 + kasbon 62.621.488,00 + piutang klaim 1.050.000.000,00 + uang muka pemasok 1.500.000.000 + dibayar di muka 20.000.000 = **56.587.823.195,86**.
- **Liabilitas modal kerja** = utang usaha 13.074.931.028,21 + utang lain 8.425.476.206,32 + uang muka pelanggan 6.000.000.000 + akrual 1.786.873.205,56 + THR 3.105.687.500,00 + gaji 689.737.500,00 + BPJS 122.100.723,21 + bonus 0,00 + imbalan kerja 5.994.000.000 + utang PPh 2.151.087.355,74 + saldo PPN -2.296.646.962,83 + provisi 543.000.000 = **39.596.246.556,22**.

### 4.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 2.816.096.691,33 + penyusutan 4.767.172.625,06 + beban pajak tangguhan 30.000.000 − laba pelepasan register 0,00 − laba (rugi) pelepasan unit 0,00 − kenaikan aset modal kerja (56.587.823.195,86 − 62.092.282.572,12) + kenaikan liabilitas modal kerja (39.596.246.556,22 − 41.552.732.730,47) − pengukuran kembali nonkas 0 = **11.161.242.518,40**.
- **Investasi** = hasil pelepasan register 0 + hasil pelepasan unit 0 − capex 600.000.000 − docking 4.500.000.000 − pembelian unit 34.000.000.000 = **-39.100.000.000**.
- **Pendanaan sebelum rekening koran** = pencairan 25.000.000.000 − angsuran 2.500.000.000 − pokok sewa 25.000.000,00 + setoran modal 0 − dividen 0 = **22.475.000.000,00**.
- Kas sebelum rekening koran = 42.066.154.679,01 + 11.161.242.518,40 + -39.100.000.000 + 22.475.000.000,00 = 36.602.397.197,41; tidak ada penarikan atau pelunasan. Saldo rekening koran akhir 0,00.
- **Pendanaan** = 22.475.000.000,00; arus kas bersih = -5.463.757.481,60; **kas akhir = 36.602.397.197,41**. Uji kas metode langsung: penerimaan 84.172.644.312,80 − pengeluaran 89.636.401.794,39 memberi kas akhir 36.602.397.197,41 (selisih 0,00).

### 4.14 Neraca (K-102)
- **Jumlah aset** = kas 36.602.397.197,41 + aset modal kerja 56.587.823.195,86 + aset tetap register (657.776.000.000 − 273.424.166.666,67) + AdP 0 + hak guna 739.097.432,69 + aset kelolaan engine 98.961.111.111,11 + pajak tangguhan 150.000.000 = **577.392.262.270,41**.
- **Jumlah liabilitas** = liabilitas modal kerja 39.596.246.556,22 + kredit investasi 170.000.000.000 + rekening koran 0,00 + liabilitas sewa 735.214.502,19 = **210.331.461.058,41**.
- **Ekuitas** = modal 300.000.000.000 + saldo laba (64.244.704.520,66 + 2.816.096.691,33 − 0 = 67.060.801.211,99) + akumulasi OCI 0 = **367.060.801.211,99**. Aset − liabilitas − ekuitas = 0,00.

## 5. Hitungan tangan Maret 2027 (2027-03, 31 hari, hari kerja 26, indeks inflasi 1,01507412, indeks upah 1,05)

### 5.1 Armada, hari siap, awak (K-10, K-11)
| Kelas | Tersedia | Dibeli | Dilepas | Armada akhir | Hari tidak siap = off-hire ÷ 24 + docking | Hari siap = kerja + libur berlayar − tidak siap | Unit-hari siap | Kebutuhan awak | Orang-hari siap |
|---|---|---|---|---|---|---|---|---|---|
| tug dan tongkang | 11 | 0 | 1 | 10 | 12 ÷ 24 + 0,5 = 1 | 26 + 5 − 1 = 30 | 11 × 30 = 330 | 11 × 9 = 99 | 2.970 |
| kapal kontainer | 2 | 0 | 0 | 2 | 18 ÷ 24 + 0 = 0,75 | 26 + 5 − 0,75 = 30,25 | 2 × 30,25 = 60,5 | 2 × 22 = 44 | 1.331 |
| kapal kargo umum | 4 | 0 | 0 | 4 | 24 ÷ 24 + 5 = 6 | 26 + 5 − 6 = 25 | 4 × 25 = 100 | 4 × 18 = 72 | 1.800 |

### 5.2 Hari voyage dan pendapatan (K-11b..K-16)
| Kelas | Kontrak | Hari layar = mil ÷ mil per hari | Laytime terpakai (jam) | Hari voyage = layar + laytime ÷ 24 + tunda ÷ 24 | Voyage: sendiri + carteran | Muatan efektif | Freight atau sewa per voyage |
|---|---|---|---|---|---|---|---|
| tug dan tongkang | kontrak angkut per ton | 500 ÷ 130 = 3,846154 | 6 + 30 + 18 + 30 = 84 | 3,846154 + 84 ÷ 24 + 6 ÷ 24 = 7,596154 | 24 + 0 = 24 | min(7.800; 8.000) = 7.800 | 95.000 × 7.800 = 741.000.000,00 |
| tug dan tongkang | sewa berjangka per hari | 400 ÷ 130 = 3,076923 | 4 + 24 + 12 + 24 = 64 | 3,076923 + 64 ÷ 24 + 4 ÷ 24 = 5,910256 | 9 + 0 = 9 | min(7.600; 8.000) = 7.600 | 115.000.000 × 5,910256 = 679.679.487,18 |
| tug dan tongkang | voyage spot | 650 ÷ 130 = 5 | 8 + 36 + 24 + 36 = 104 | 5 + 104 ÷ 24 + 8 ÷ 24 = 9,666667 | 7 + 0 = 7 | min(7.500; 8.000) = 7.500 | 115.000 × 7.500 = 862.500.000,00 |
| kapal kontainer | kontrak angkut per ton | 1.200 ÷ 300 = 4 | 4 + 20 + 10 + 20 = 54 | 4 + 54 ÷ 24 + 0 ÷ 24 = 6,25 | 4 + 0 = 4 | min(9.000; 11.000) = 9.000 | 210.000 × 9.000 = 1.890.000.000,00 |
| kapal kontainer | sewa berjangka per hari | 1.000 ÷ 300 = 3,333333 | 4 + 16 + 8 + 16 = 44 | 3,333333 + 44 ÷ 24 + 0 ÷ 24 = 5,166667 | 5 + 0 = 5 | min(8.500; 11.000) = 8.500 | 260.000.000 × 5,166667 = 1.343.333.333,33 |
| kapal kargo umum | kontrak angkut per ton | 900 ÷ 240 = 3,75 | 8 + 48 + 24 + 48 = 128 | 3,75 + 128 ÷ 24 + 4 ÷ 24 = 9,25 | 5 + 0 = 5 | min(6.800; 7.000) = 6.800 | 200.000 × 6.800 = 1.360.000.000,00 |
| kapal kargo umum | voyage spot | 1.100 ÷ 240 = 4,583333 | 10 + 54 + 30 + 54 = 148 | 4,583333 + 148 ÷ 24 + 6 ÷ 24 = 11 | 3,75 + 1,25 = 5 | min(7.200; 7.000) = 7.000 | 232.000 × 7.000 = 1.624.000.000,00 |

| Kelas | Kontrak | Tarif dasar | Jam lewat | Demurrage = voyage × jam lewat × tarif ÷ 24 | Potongan | Klaim susut | Pendapatan neto |
|---|---|---|---|---|---|---|---|
| tug dan tongkang | kontrak angkut per ton | 24 × 741.000.000,00 = 17.784.000.000,00 | maks(0; 84 − 72) = 12 | 24 × 12 × 60.000.000 ÷ 24 = 720.000.000,00 | 2% → 355.680.000,00 | 0,75% → 133.380.000,00 | 18.014.940.000,00 |
| tug dan tongkang | sewa berjangka per hari | 9 × 679.679.487,18 = 6.117.115.384,62 | maks(0; 64 − 0) = 64 | 9 × 64 × 0 ÷ 24 = 0,00 | 0% → 0,00 | 0% → 0,00 | 6.117.115.384,62 |
| tug dan tongkang | voyage spot | 7 × 862.500.000,00 = 6.037.500.000,00 | maks(0; 104 − 96) = 8 | 7 × 8 × 60.000.000 ÷ 24 = 140.000.000,00 | 0% → 0,00 | 0,6% → 36.225.000,00 | 6.141.275.000,00 |
| kapal kontainer | kontrak angkut per ton | 4 × 1.890.000.000,00 = 7.560.000.000,00 | maks(0; 54 − 60) = 0 | 4 × 0 × 150.000.000 ÷ 24 = 0,00 | 0% → 0,00 | 0% → 0,00 | 7.560.000.000,00 |
| kapal kontainer | sewa berjangka per hari | 5 × 1.343.333.333,33 = 6.716.666.666,67 | maks(0; 44 − 0) = 44 | 5 × 44 × 0 ÷ 24 = 0,00 | 0% → 0,00 | 0% → 0,00 | 6.716.666.666,67 |
| kapal kargo umum | kontrak angkut per ton | 5 × 1.360.000.000,00 = 6.800.000.000,00 | maks(0; 128 − 120) = 8 | 5 × 8 × 70.000.000 ÷ 24 = 116.666.666,67 | 0% → 0,00 | 0% → 0,00 | 6.916.666.666,67 |
| kapal kargo umum | voyage spot | 5 × 1.624.000.000,00 = 8.120.000.000,00 | maks(0; 148 − 132) = 16 | 5 × 16 × 75.000.000 ÷ 24 = 250.000.000,00 | 0% → 0,00 | 0,6% → 48.720.000,00 | 8.321.280.000,00 |

Pendapatan neto per jenis kontrak: kontrak angkut per ton 32.491.606.666,67; sewa berjangka per hari 12.833.782.051,28; voyage spot 14.462.555.000,00. **Pendapatan bersih = 59.787.943.717,95**.

### 5.3 Hari layar total dan pemakaian input (K-20, K-21)
| Kelas | Hari layar bermuatan = Σ voyage sendiri × hari layar | Hari layar total = bermuatan ÷ (1 − ballast) | Bunker (t) | Pelumas |
|---|---|---|---|---|
| tug dan tongkang | 24 × 3,846154 + 9 × 3,076923 + 7 × 5 = 155 | 155 ÷ 0,55 = 281,818182 | 281,818182 × 3,5 × 1,02 = 1.006,090909 | 281,818182 × 40 × 1,03 = 11.610,909091 |
| kapal kontainer | 4 × 4 + 5 × 3,333333 = 32,666667 | 32,666667 ÷ 0,85 = 38,431373 | 38,431373 × 14 × 1,02 = 548,8 | 38,431373 × 120 × 1,03 = 4.750,117647 |
| kapal kargo umum | 5 × 3,75 + 3,75 × 4,583333 = 35,9375 | 35,9375 ÷ 0,65 = 55,288462 | 55,288462 × 9 × 1,02 = 507,548077 | 55,288462 × 80 × 1,03 = 4.555,769231 |

### 5.4 Pembelian dan persediaan input (K-22, K-23)
| Input | Pemakaian | Target = pemakaian bulan berikut × hari stok ÷ hari kalender | Dibeli = maks(0; pemakaian + target − stok awal) | Stok akhir | Nilai pembelian | Harga rata-rata | Nilai dipakai | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| bunker | 2.062,438986 | 2.062,438986 × 10 ÷ 31 = 665,302899 | maks(0; 2.062,438986 + 665,302899 − 736,585352 = 1.991,156533) = 1.991,156533 | 665,302899 | 1.991,156533 × 13.600.000 = 27.079.728.843,09 | (9.560.501.091,39 + 27.079.728.843,09) ÷ (736,585352 + 1.991,156533) = 13.432.440,268493 | 27.703.588.487,04 | 8.936.641.447,43 |
| pelumas | 20.916,795969 | 20.916,795969 × 45 ÷ 31 = 30.363,090922 | maks(0; 20.916,795969 + 30.363,090922 − 33.616,279235 = 17.663,607656) = 17.663,607656 | 30.363,090922 | 17.663,607656 × 46.000 = 812.525.952,16 | (1.485.793.492,04 + 812.525.952,16) ÷ (33.616,279235 + 17.663,607656) = 44.819,120781 | 937.472.404,87 | 1.360.847.039,33 |

Pembelian input operasi = 27.892.254.795,25. Persediaan akhir = 10.297.488.486,76.

### 5.5 Biaya kapal per kelas (K-23..K-27)
| Kelas | Bunker | Pelumas | Uang jalan (× indeks) | Pelabuhan dan agen (× indeks) | Penanganan (× indeks) | Carteran masuk | Servis = (hari layar total × per hari + kapal × per bulan) × indeks | Perbaikan darurat | Klaim pulih |
|---|---|---|---|---|---|---|---|---|---|
| tug dan tongkang | 1.006,090909 × 13.432.440,268493 = 13.514.256.041,04 | 11.610,909091 × 44.819,120781 = 520.390.736,92 | (24 × 8.000.000 + 7 × 9.000.000) → 258.843.900,60 | (24 × 45.000.000 + 7 × 55.000.000) → 1.487.083.585,80 | (0) → 0,00 | 0 = 0,00 | (281,818182 × 0 + 11 × 90.000.000) → 1.004.923.378,80 | 0 | × 70% = 0 |
| kapal kontainer | 548,8 × 13.432.440,268493 = 7.371.723.219,35 | 4.750,117647 × 44.819,120781 = 212.896.096,55 | (0) → 0,00 | (4 × 180.000.000) → 730.853.366,40 | (0) → 0,00 | 0 = 0,00 | (38,431373 × 0 + 2 × 300.000.000) → 609.044.472,00 | 0 | × 0% = 0 |
| kapal kargo umum | 507,548077 × 13.432.440,268493 = 6.817.609.226,66 | 4.555,769231 × 44.819,120781 = 204.185.571,40 | (5 × 12.000.000 + 3,75 × 14.000.000) → 114.195.838,50 | (5 × 120.000.000 + 3,75 × 140.000.000) → 1.141.958.385,00 | (3,75 × 7.000 × 25.000) → 666.142.391,25 | 1,25 × 1.000.000.000 = 1.250.000.000,00 | (55,288462 × 1.500.000 + 4 × 180.000.000) → 815.036.196,06 | 600.000.000 | × 50% = 300.000.000 |

Kasbon = 373.039.739,10 × 7 ÷ 31 = 84.234.779,80.
Piutang klaim asuransi (K-27) = klaim bulan ini 300.000.000,00 × min(1; 60 ÷ 31) = 300.000.000,00, ditambah klaim bulan lalu 1.050.000.000,00 × min(1; 29 ÷ 28) = 1.050.000.000,00; saldo **1.350.000.000,00**. Cek hari klaim (memo) -1.

### 5.6 Aset kelolaan engine (K-28, K-28a, K-28b)
| Kelas | Docking: saldo awal | Pengeluaran | Amortisasi pengeluaran baru | Amortisasi saldo pembuka = min(saldo pembuka ÷ sisa umur; sisa belum diamortisasi) | Saldo akhir |
|---|---|---|---|---|---|
| tug dan tongkang | 9.683.333.333,33 | 0 | 4.500.000.000 ÷ 30 = 150.000.000,00 | min(6.000.000.000 ÷ 18; 5.333.333.333,33) = 333.333.333,33 | 9.683.333.333,33 + 0 − 483.333.333,33 = 9.200.000.000,00 |
| kapal kontainer | 8.100.000.000,00 | 0 | 0 | min(9.000.000.000 ÷ 20; 8.100.000.000,00) = 450.000.000,00 | 8.100.000.000,00 + 0 − 450.000.000,00 = 7.650.000.000,00 |
| kapal kargo umum | 4.166.666.666,67 | 7.000.000.000 | 7.000.000.000 ÷ 30 = 233.333.333,33 | min(5.000.000.000 ÷ 12; 4.166.666.666,67) = 416.666.666,67 | 4.166.666.666,67 + 7.000.000.000 − 650.000.000,00 = 10.516.666.666,67 |

| Kelas | Unit kelolaan awal | Dibeli × harga | Dilepas = min(isian; unit awal) | Nilai buku per unit | Nilai buku dilepas | Hasil kas | Laba (rugi) pelepasan |
|---|---|---|---|---|---|---|---|
| tug dan tongkang | 3 | 0 | min(1; 3) = 1 | 77.011.111.111,11 ÷ 3 = 25.670.370.370,37 | 25.670.370.370,37 | 1 × 22.800.000.000 = 22.800.000.000 | -2.870.370.370,37 |
| kapal kontainer | 0 | 0 | min(0; 0) = 0 | 0 (unit awal nol) | 0,00 | 0 | 0,00 |
| kapal kargo umum | 0 | 0 | min(0; 0) = 0 | 0 (unit awal nol) | 0,00 | 0 | 0,00 |

| Kelas | Penyusutan saldo pembuka = min(dasar ÷ sisa umur; sisa pembuka; nilai buku awal − dilepas) | Penyusutan pembelian baru = min(Σ cicilan − cicilan yang dilepas; batas) | Penyusutan kapal kelolaan | Nilai buku akhir = awal + beli − penyusutan − dilepas | Unit kelolaan akhir |
|---|---|---|---|---|---|
| tug dan tongkang | min(29.333.333.333,33 ÷ 110 = 266.666.666,67; 28.800.000.000,00; 51.340.740.740,74) = 266.666.666,67 | min(34.000.000.000 ÷ 180 = 188.888.888,89 − 62.962.962,96; 51.074.074.074,07) = 125.925.925,93 | 392.592.592,59 | 77.011.111.111,11 + 0 − 392.592.592,59 − 25.670.370.370,37 = 50.948.148.148,15 | 2 |
| kapal kontainer | 0 | 0 | 0,00 | 0,00 + 0 − 0,00 − 0,00 = 0,00 | 0 |
| kapal kargo umum | 0 | 0 | 0,00 | 0,00 + 0 − 0,00 − 0,00 = 0,00 | 0 |

Pelepasan tug dan tongkang: porsi unit dilepas = 1 ÷ 3 = 0,333333; dasar saldo pembuka 44.000.000.000,00 × (1 − porsi) = 29.333.333.333,33; sisa saldo pembuka 43.200.000.000,00 × (1 − porsi) = 28.800.000.000,00; harga perolehan pembelian yang ikut dilepas = porsi × 34.000.000.000,00 = 11.333.333.333,33. Porsi yang dilepas tidak disusutkan sejak bulan ini (K-28a).

Aset tetap kelolaan engine = docking 27.366.666.666,67 + kapal kelolaan 50.948.148.148,15 = 78.314.814.814,81.

### 5.7 SDM per kelompok (K-50..K-58)
Upah harian dan premi awak (K-52): jam awak harian = 3,75 × 40 = 150 jam; upah harian = 150 × 30.000 × 1,05 = 4.725.000,00; premi = (24 × 3.000.000) × 1,05 = 75.600.000,00; jumlah 80.325.000,00.

| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | Upah harian dan premi | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = (gaji + harian) × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 13.125.000 | 210 × 13.125.000 × 1,1 = 3.031.875.000 | 80.325.000,00 | 229.687.500,00 | 114.843.750,00 | 100.800.000 + 101.981.250 + 14.883.750 + 8.268.750 + 42.000.000 = 267.933.750 | 3.724.665.000,00 | 3.112.200.000,00 × 5 ÷ 31 = 501.967.741,94 | 267.933.750 × 10 ÷ 31 = 86.430.241,94 |
| TIDAK_LANGSUNG | 7.350.000 | 20 × 7.350.000 × 1,05 = 154.350.000 | 0,00 | 12.250.000,00 | 6.125.000,00 | 5.880.000 + 5.439.000 + 793.800 + 441.000 + 2.940.000 = 15.493.800 | 188.218.800,00 | 154.350.000,00 × 5 ÷ 31 = 24.895.161,29 | 15.493.800 × 10 ÷ 31 = 4.998.000,00 |
| STAF_PABRIK | 15.225.000 | 15 × 15.225.000 × 1 = 228.375.000 | 0,00 | 19.031.250,00 | 19.031.250,00 | 7.200.000 + 8.449.875 + 1.233.225 + 685.125 + 3.000.000 = 20.568.225 | 287.005.725,00 | 228.375.000,00 × 5 ÷ 31 = 36.834.677,42 | 20.568.225 × 10 ÷ 31 = 6.634.911,29 |
| JUAL | 11.025.000 | 10 × 11.025.000 × 1 = 110.250.000 | 0,00 | 9.187.500,00 | 9.187.500,00 | 4.410.000 + 4.079.250 + 595.350 + 330.750 + 2.000.000 = 11.415.350 | 140.040.350,00 | 110.250.000,00 × 5 ÷ 31 = 17.782.258,06 | 11.415.350 × 10 ÷ 31 = 3.682.370,97 |
| UMUM | 14.175.000 | 20 × 14.175.000 × 1 = 283.500.000 | 0,00 | 23.625.000,00 | 23.625.000,00 | 9.600.000 + 10.489.500 + 1.530.900 + 850.500 + 4.000.000 = 26.470.900 | 357.220.900,00 | 283.500.000,00 × 5 ÷ 31 = 45.725.806,45 | 26.470.900 × 10 ÷ 31 = 8.539.000,00 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 2.428.125.000,00 | 229.687.500,00 | 2.657.812.500,00 | 0,00 | 0,00 | 114.843.750,00 | 0,00 | 114.843.750,00 |
| TIDAK_LANGSUNG | 129.500.000,00 | 12.250.000,00 | 141.750.000,00 | 0,00 | 0,00 | 6.125.000,00 | 0,00 | 6.125.000,00 |
| STAF_PABRIK | 201.187.500,00 | 19.031.250,00 | 220.218.750,00 | 0,00 | 0,00 | 19.031.250,00 | 0,00 | 19.031.250,00 |
| JUAL | 97.125.000,00 | 9.187.500,00 | 106.312.500,00 | 0,00 | 0,00 | 9.187.500,00 | 0,00 | 9.187.500,00 |
| UMUM | 249.750.000,00 | 23.625.000,00 | 273.375.000,00 | 0,00 | 0,00 | 23.625.000,00 | 0,00 | 23.625.000,00 |

### 5.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan = (harga − nilai sisa) ÷ umur | Dilepas (harga / akumulasi) | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| armada lama tug dan tongkang | 256.000.000.000 | 110.080.000.000,00 | 0 | 0 | (256.000.000.000 − 25.600.000.000) ÷ 180 = 1.280.000.000,00 | - | 0 | 256.000.000.000 | 111.360.000.000,00 | 0 |
| armada lama kapal kontainer | 220.000.000.000 | 80.850.000.000,00 | 0 | 0 | (220.000.000.000 − 22.000.000.000) ÷ 240 = 825.000.000,00 | - | 0 | 220.000.000.000 | 81.675.000.000,00 | 0 |
| armada lama kapal kargo umum | 180.000.000.000 | 82.350.000.000,00 | 0 | 0 | (180.000.000.000 − 18.000.000.000) ÷ 240 = 675.000.000,00 | - | 0 | 180.000.000.000 | 83.025.000.000,00 | 0 |
| peralatan bengkel baru | 1.500.000.000 | 24.166.666,67 | 0 | 0 | (1.500.000.000 − 50.000.000) ÷ 60 = 24.166.666,67 | - | 0 | 1.500.000.000 | 48.333.333,33 | 0 |
| kendaraan pemasaran | 240.000.000 | 100.000.000,00 | 0 | 0 | 0 | 240.000.000 / 100.000.000,00 | 150.000.000 − (240.000.000 − 100.000.000,00) = 10.000.000,00 | 0 | 0,00 | 0 |
| peralatan kantor | 36.000.000 | 20.000.000,00 | 0 | 0 | (36.000.000 − 0) ÷ 36 = 1.000.000,00 | - | 0 | 36.000.000 | 21.000.000,00 | 0 |

Sewa: bunga = 735.214.502,19 × 0,01 = 7.352.145,02; liabilitas akhir = 735.214.502,19 + 7.352.145,02 − 25.000.000 = 717.566.647,21; penyusutan hak guna 21.117.069,51; aset hak guna akhir 717.980.363,18; porsi pokok = 25.000.000 − 7.352.145,02 = 17.647.854,98.

Biaya dibayar di muka: amortisasi saldo pembuka = min(300.000.000 ÷ 2; sisa 0) = 0; amortisasi pembayaran baru = 2.000.000; saldo akhir = 20.000.000 + 0 − 2.000.000 = 18.000.000.

Penyusutan per tujuan: PABRIK 2.825.283.736,17 (ke pool 3), JUAL 0,00, UMUM 1.000.000,00.

### 5.9 Pool, utilisasi, faktor serap, alokasi, upah awak, beban pokok (K-29..K-37)
Asuransi armada = (11 × 450.000.000 + 2 × 2.200.000.000 + 4 × 900.000.000) ÷ 12 × 1,01507412 = 1.095.434.154,50.

Bagian mengikuti kegiatan (K-29a): pemeliharaan pool 150.000 × 490,5 × 1,01507412 = 74.684.078,38; utilitas pool 45.000 × 490,5 × 1,01507412 = 22.405.223,51; jumlah 97.089.301,89.

Utilisasi armada (K-31) = unit-hari terpakai (303,166667 + 50,833333 + 87,5 = 441,5) ÷ unit-hari siap 490,5 = 0,900101937. Faktor serap = min(1; 0,900101937 ÷ 0,8) = 1.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | tug dan tongkang | kapal kontainer | kapal kargo umum |
|---|---|---|---|---|---|---|---|---|
| sdm tidak langsung | 188.218.800,00 | 37.643.760,00 | 150.575.040,00 | 150.575.040,00 | 0,00 | 91.625.936,08 | 41.061.993,57 | 55.530.870,35 |
| staf armada | 287.005.725,00 | 0,00 | 287.005.725,00 | 287.005.725,00 | 0,00 | 139.715.948,74 | 62.613.443,69 | 84.676.332,57 |
| penyusutan armada | 2.825.283.736,17 | 0,00 | 2.825.283.736,17 | 2.825.283.736,17 | 0,00 | 1.900.802.513,63 | 348.480.460,83 | 576.000.761,71 |
| asuransi armada | 1.095.434.154,50 | 0,00 | 1.095.434.154,50 | 1.095.434.154,50 | 0,00 | 736.989.339,42 | 135.114.712,23 | 223.330.102,85 |
| izin dan uji berkala | 355.275.942,00 | 0,00 | 355.275.942,00 | 355.275.942,00 | 0,00 | 239.023.569,54 | 43.820.987,75 | 72.431.384,71 |
| pemeliharaan pool | 406.029.648,00 | 162.411.859,20 | 243.617.788,80 | 243.617.788,80 | 0,00 | 273.169.793,76 | 50.081.128,86 | 82.778.725,38 |
| telematika | 152.261.118,00 | 0,00 | 152.261.118,00 | 152.261.118,00 | 0,00 | 102.438.672,66 | 18.780.423,32 | 31.042.022,02 |
| utilitas pool | 81.205.929,60 | 40.602.964,80 | 40.602.964,80 | 40.602.964,80 | 0,00 | 54.633.958,75 | 10.016.225,77 | 16.555.745,08 |
| rumah tangga pool | 60.904.447,20 | 0,00 | 60.904.447,20 | 60.904.447,20 | 0,00 | 29.648.616,32 | 13.286.972,50 | 17.968.858,38 |
| **Jumlah** | 5.451.619.500,47 | 240.658.584,00 | 5.210.960.916,47 | 5.210.960.916,47 | 0,00 | 3.568.048.348,90 | 723.256.348,53 | 1.160.314.803,04 |

Alokasi memakai porsi orang-hari siap (48,680544% / 21,816096% / 29,50336%) untuk pool 1, 2, 9 dan porsi unit-hari siap (67,278287% / 12,334353% / 20,38736%) untuk pool 3–8. **Beban kapasitas menganggur = 0,00**.

| Kelas | Upah awak = SDM LANGSUNG × porsi kebutuhan awak | Overhead alokasi | Overhead mengikuti kegiatan | Overhead per kelas | Bunker | Pelumas | Servis | Perbaikan darurat | Uang jalan + rute + penanganan | Carteran masuk | Amortisasi docking | Penyusutan kapal kelolaan | Beban pokok per kelas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tug dan tongkang | 3.724.665.000,00 × 99 ÷ 215 = 1.715.078.302,33 | 3.568.048.348,90 | 97.089.301,89 × 330 ÷ 490,5 = 65.320.019,62 | 3.633.368.368,53 | 13.514.256.041,04 | 520.390.736,92 | 1.004.923.378,80 | 0 | 1.745.927.486,40 | 0,00 | 483.333.333,33 | 392.592.592,59 | 23.009.870.239,93 |
| kapal kontainer | 3.724.665.000,00 × 44 ÷ 215 = 762.257.023,26 | 723.256.348,53 | 97.089.301,89 × 60,5 ÷ 490,5 = 11.975.336,93 | 735.231.685,46 | 7.371.723.219,35 | 212.896.096,55 | 609.044.472,00 | 0 | 730.853.366,40 | 0,00 | 450.000.000,00 | 0,00 | 10.872.005.863,01 |
| kapal kargo umum | 3.724.665.000,00 × 72 ÷ 215 = 1.247.329.674,42 | 1.160.314.803,04 | 97.089.301,89 × 100 ÷ 490,5 = 19.793.945,34 | 1.180.108.748,38 | 6.817.609.226,66 | 204.185.571,40 | 815.036.196,06 | 600.000.000 | 1.922.296.614,75 | 1.250.000.000,00 | 650.000.000,00 | 0,00 | 14.686.566.031,68 |

**Beban pokok penjualan = 23.009.870.239,93 + 10.872.005.863,01 + 14.686.566.031,68 + menganggur 0,00 = 48.568.442.134,62**.

### 5.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)
- Pengiriman (K-40) = 0 = 0,00; komisi (K-41) = 14.462.555.000,00 × 1,25% = 180.781.937,50; promosi = 50.000.000 × 1,01507412 = 50.753.706,00; listing 0; beban penjualan khusus engine 160.000.000.
- Cadangan kerugian piutang akhir 546.611.281,66 − awal 432.998.799,24 = beban 113.612.482,42.
- **Beban penjualan** = 0,00 + 180.781.937,50 + 50.753.706,00 + 0 + SDM JUAL 140.040.350,00 + penyusutan JUAL 0,00 + kerugian piutang 113.612.482,42 + khusus engine 160.000.000 = **645.188.475,92**.
- Beban umum tunai = jumlah dasar 61.000.000 × 1,01507412 = 61.919.521,32. **Beban umum** = 61.919.521,32 + SDM UMUM 357.220.900,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 12.000.000 + amortisasi dibayar di muka 2.000.000 + biaya bersama 5.000.000 = **439.140.421,32**.
- **Lain-lain** = laba pelepasan register 10.000.000,00 + lain-lain 0 − provisi 3.000.000 + klaim pulih 300.000.000,00 + laba (rugi) pelepasan kapal kelolaan -2.870.370.370,37 = **-2.563.370.370,37**.
- **Laba usaha** = 59.787.943.717,95 − 48.568.442.134,62 − 645.188.475,92 − 439.140.421,32 + -2.563.370.370,37 = **7.571.802.315,72**.
- Penyusutan total (K-101) = register 2.805.166.666,67 + hak guna 21.117.069,51 + docking 1.583.333.333,33 + kapal kelolaan 392.592.592,59 = 4.802.209.662,10; EBITDA = 12.374.011.977,82.
- Beban keuangan = bunga kredit investasi 170.000.000.000 × 10% ÷ 12 = 1.416.666.666,67 + bunga rekening koran 0,00 × 12% ÷ 12 = 0,00 + bunga sewa 7.352.145,02 − pendapatan bunga 1.500.000 = **1.422.518.811,69**.
- **Laba sebelum pajak** = 7.571.802.315,72 − 1.422.518.811,69 = **6.149.283.504,03**.
- PPh (K-83): penghasilan kena pajak kumulatif = laba sebelum pajak kumulatif 20.067.862.393,77 + koreksi kumulatif 15.000.000 − rugi fiskal awal 60.000.000 = 20.022.862.393,77; PPh tahun berjalan = max(0; itu) × 22% = 4.405.029.726,63; beban pajak kini bulan ini = 4.405.029.726,63 − 3.051.087.355,74 = **1.353.942.370,89**.
- Pajak tangguhan (K-85): beban = saldo bulan lalu 150.000.000 − saldo bulan ini 120.000.000 = 30.000.000.
- **Laba bersih** = 6.149.283.504,03 − 1.353.942.370,89 − 30.000.000 = **4.765.341.133,14**. Penghasilan komprehensif lain -15.000.000; laba komprehensif 4.750.341.133,14.

### 5.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran = (32.491.606.666,67 × 100% + 12.833.782.051,28 × 100% + 14.462.555.000,00 × 100%) × 11% = 6.576.673.808,97.
- Overhead tunai engine (K-66) = pool 4–9 termasuk bagian bertarif 2.248.200.541,19 + servis 2.429.004.046,86 + rute 3.359.895.337,20 + penanganan 666.142.391,25 + carteran masuk 1.250.000.000,00 + perbaikan darurat 600.000.000 = 10.553.242.316,51. Uang jalan 373.039.739,10 tidak termasuk (dibayar tunai lewat kasbon, K-24).
- Dasar pembelian non-bahan = beban umum tunai 61.919.521,32 + overhead tunai engine 10.553.242.316,51 + pengiriman 0,00 + promosi 50.753.706,00 + listing 0 + khusus engine 160.000.000 = 10.825.915.543,83.
- PPN masukan = (input 27.892.254.795,25 + non-bahan 10.825.915.543,83 + capex register 0 + docking 7.000.000.000 + pembelian unit 0) × 11% × 90% = 4.526.098.863,57.
- Setoran = saldo kurang bayar bulan lalu = 0,00. **Saldo PPN** = -2.296.646.962,83 + 6.576.673.808,97 − 4.526.098.863,57 − 0,00 = **-246.072.017,42** (**lebih bayar**, tetap di liabilitas modal kerja sebagai angka negatif, K-82 dan K-96).
- **Utang PPh** = 2.151.087.355,74 + 1.353.942.370,89 − PPh 25 1.200.000.000 − PPh 29 2.000.000.000 = **305.029.726,63**.

### 5.12 Modal kerja (K-90..K-96)
- Piutang: kontrak angkut per ton 32.491.606.666,67 × (1 + 100% × 11%) × 30 ÷ 31 = 34.902.274.258,06; sewa berjangka per hari 12.833.782.051,28 × (1 + 100% × 11%) × 15 ÷ 31 = 6.892.982.940,45; voyage spot 14.462.555.000,00 × (1 + 100% × 11%) × 21 ÷ 31 = 10.874.908.291,94; jumlah 52.670.165.490,45; cadangan 546.611.281,66.
- Utang usaha = 27.892.254.795,25 × (1 + 11% × 90%) × 14 ÷ 31 = 13.843.555.879,99. Utang lain-lain = 10.825.915.543,83 × 1,099 × 21 ÷ 31 = 8.059.719.510,84. Akrual = (61.919.521,32 + 10.553.242.316,51) × 5 ÷ 31 = 1.712.122.877,07.
- Liabilitas imbalan kerja = 5.994.000.000 + 12.000.000 − 0 + 15.000.000 = 6.021.000.000. Provisi = 543.000.000 + 3.000.000 − 5.000.000 = 541.000.000.
- **Aset modal kerja** = piutang 52.670.165.490,45 − cadangan 546.611.281,66 + persediaan 10.297.488.486,76 + kasbon 84.234.779,80 + piutang klaim 1.350.000.000,00 + uang muka pemasok 1.200.000.000 + dibayar di muka 18.000.000 = **65.073.277.475,34**.
- **Liabilitas modal kerja** = utang usaha 13.843.555.879,99 + utang lain 8.059.719.510,84 + uang muka pelanggan 6.500.000.000 + akrual 1.712.122.877,07 + THR 0,00 + gaji 627.205.645,16 + BPJS 110.284.524,19 + bonus 172.812.500,00 + imbalan kerja 6.021.000.000 + utang PPh 305.029.726,63 + saldo PPN -246.072.017,42 + provisi 541.000.000 = **37.646.658.646,46**.

### 5.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 4.765.341.133,14 + penyusutan 4.802.209.662,10 + beban pajak tangguhan 30.000.000 − laba pelepasan register 10.000.000,00 − laba (rugi) pelepasan unit -2.870.370.370,37 − kenaikan aset modal kerja (65.073.277.475,34 − 56.587.823.195,86) + kenaikan liabilitas modal kerja (37.646.658.646,46 − 39.596.246.556,22) − pengukuran kembali nonkas 15.000.000 = **2.007.878.976,37**.
- **Investasi** = hasil pelepasan register 150.000.000 + hasil pelepasan unit 22.800.000.000 − capex 0 − docking 7.000.000.000 − pembelian unit 0 = **15.950.000.000**.
- **Pendanaan sebelum rekening koran** = pencairan 0 − angsuran 2.700.000.000 − pokok sewa 17.647.854,98 + setoran modal 0 − dividen 12.000.000.000 = **-14.717.647.854,98**.
- Kas sebelum rekening koran = 36.602.397.197,41 + 2.007.878.976,37 + 15.950.000.000 + -14.717.647.854,98 = 39.842.628.318,81; tidak ada penarikan atau pelunasan. Saldo rekening koran akhir 0,00.
- **Pendanaan** = -14.717.647.854,98; arus kas bersih = 3.240.231.121,39; **kas akhir = 39.842.628.318,81**. Uji kas metode langsung: penerimaan 80.487.857.960,16 − pengeluaran 77.247.626.838,76 memberi kas akhir 39.842.628.318,81 (selisih 0,00).

### 5.14 Neraca (K-102)
- **Jumlah aset** = kas 39.842.628.318,81 + aset modal kerja 65.073.277.475,34 + aset tetap register (657.536.000.000 − 276.129.333.333,33) + AdP 0 + hak guna 717.980.363,18 + aset kelolaan engine 78.314.814.814,81 + pajak tangguhan 120.000.000 = **565.475.367.638,81**.
- **Jumlah liabilitas** = liabilitas modal kerja 37.646.658.646,46 + kredit investasi 167.300.000.000 + rekening koran 0,00 + liabilitas sewa 717.566.647,21 = **205.664.225.293,67**.
- **Ekuitas** = modal 300.000.000.000 + saldo laba (67.060.801.211,99 + 4.765.341.133,14 − 12.000.000.000 = 59.826.142.345,14) + akumulasi OCI -15.000.000 = **359.811.142.345,14**. Aset − liabilitas − ekuitas = 0,00.

## 6. Ringkasan pos laporan (sama dengan `kunci.csv`, dibulatkan)

| Pos | Label | Januari | Februari | Maret |
|---|---|---|---|---|
| L1.13.PPH_YTD | PPh badan tahun berjalan | 2.246.931.879 | 3.051.087.356 | 4.405.029.727 |
| L1.13.PPH | Beban PPh badan bulan ini | 2.246.931.879 | 804.155.477 | 1.353.942.371 |
| L1.13.PAJAK_TANGGUHAN | Beban (manfaat) pajak tangguhan | 20.000.000 | 30.000.000 | 30.000.000 |
| L1.13.UTANG_PPH | Utang (lebih bayar) PPh badan | 2.546.931.879 | 2.151.087.356 | 305.029.727 |
| L1.13.PPH_FINAL | Beban PPh final | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | Utang (dibayar di muka) PPh final | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | PPN keluaran | 6.549.496.064 | 4.941.859.227 | 6.576.673.809 |
| L1.13.DASAR_BELI_LAIN | Pembelian non-bahan kena PPN | 10.467.058.621 | 10.221.991.151 | 10.825.915.544 |
| L1.13.PPN_MASUKAN | PPN masukan | 2.883.821.266 | 7.238.506.190 | 4.526.098.864 |
| L1.13.SETOR_PPN | Setoran PPN | 3.000.000.000 | 3.665.674.797 | 0 |
| L1.13.SALDO_PPN | Saldo PPN kurang (lebih) bayar | 3.665.674.797 | -2.296.646.963 | -246.072.017 |
| L1.13.OCI_UKUR_ULANG | OCI pengukuran kembali imbalan kerja | 0 | 0 | -15.000.000 |
| L1.13.OCI_LINDUNG | OCI lindung nilai arus kas | 0 | 0 | 0 |
| L1.13.OCI | Penghasilan komprehensif lain | 0 | 0 | -15.000.000 |
| L1.13.AKUM_OCI | Akumulasi penghasilan komprehensif lain | 0 | 0 | -15.000.000 |
| L1.13.MODAL | Modal disetor | 300.000.000.000 | 300.000.000.000 | 300.000.000.000 |
| L1.13.SALDO_LABA | Saldo laba | 64.244.704.521 | 67.060.801.212 | 59.826.142.345 |
| L1.15.PENDAPATAN | Pendapatan bersih | 59.540.873.308 | 44.925.992.974 | 59.787.943.718 |
| L1.15.HPP | Beban pokok penjualan | 46.662.962.403 | 40.127.315.859 | 48.568.442.135 |
| L1.15.LABA_KOTOR | Laba kotor | 12.877.910.904 | 4.798.677.115 | 11.219.501.583 |
| L1.15.BEBAN_JUAL | Beban penjualan | 719.619.283 | 343.925.916 | 645.188.476 |
| L1.15.BEBAN_UMUM | Beban umum dan administrasi | 588.464.900 | 588.832.364 | 439.140.421 |
| L1.15.LAIN | Pendapatan (beban) lain-lain | -3.000.000 | 1.012.000.000 | -2.563.370.370 |
| L1.15.EBIT | Laba usaha | 11.566.826.721 | 4.877.918.835 | 7.571.802.316 |
| L1.15.PENY_TOTAL | Penyusutan | 4.383.000.000 | 4.767.172.625 | 4.802.209.662 |
| L1.15.EBITDA | Laba usaha sebelum penyusutan (EBITDA) | 15.949.826.721 | 9.645.091.460 | 12.374.011.978 |
| L1.15.KEUANGAN | Beban keuangan bersih | 1.298.500.000 | 1.227.666.667 | 1.422.518.812 |
| L1.15.LSP | Laba sebelum pajak | 10.268.326.721 | 3.650.252.168 | 6.149.283.504 |
| L1.15.LABA_BERSIH | Laba bersih | 8.001.394.843 | 2.816.096.691 | 4.765.341.133 |
| L1.15.LABA_KOMPREHENSIF | Laba komprehensif | 8.001.394.843 | 2.816.096.691 | 4.750.341.133 |
| L1.15.KAS | Kas dan setara kas | 42.066.154.679 | 36.602.397.197 | 39.842.628.319 |
| L1.15.MK_ASET | Aset modal kerja | 62.092.282.572 | 56.587.823.196 | 65.073.277.475 |
| L1.15.MK_LIAB | Liabilitas modal kerja | 41.552.732.730 | 39.596.246.556 | 37.646.658.646 |
| L1.15.TOTAL_ASET | Jumlah aset | 553.297.437.251 | 577.392.262.270 | 565.475.367.639 |
| L1.15.TOTAL_LIAB | Jumlah liabilitas | 189.052.732.730 | 210.331.461.058 | 205.664.225.294 |
| L1.15.EKUITAS | Ekuitas | 364.244.704.521 | 367.060.801.212 | 359.811.142.345 |
| L1.15.AK_OPERASI | Arus kas operasi | 10.466.154.679 | 11.161.242.518 | 2.007.878.976 |
| L1.15.AK_INVESTASI | Arus kas investasi | -900.000.000 | -39.100.000.000 | 15.950.000.000 |
| L1.15.AK_PENDANAAN_DASAR | Arus kas pendanaan sebelum rekening koran | -2.500.000.000 | 22.475.000.000 | -14.717.647.855 |
| L1.15.AK_PENDANAAN | Arus kas pendanaan | -7.500.000.000 | 22.475.000.000 | -14.717.647.855 |
| L1.15.ARUS_KAS_BERSIH | Arus kas bersih | 2.066.154.679 | -5.463.757.482 | 3.240.231.121 |

## 7. Pemeriksaan identitas (semua harus nol)

| Identitas | Januari | Februari | Maret |
|---|---|---|---|
| aset - liabilitas - ekuitas | 0 | 0 | 0 |
| kas tidak langsung - kas langsung | 0 | 0 | 0 |
| kas awal + arus kas bersih - kas akhir | 0 | 0 | 0 |
| mutasi saldo PPN | 0 | 0 | 0 |
| mutasi utang PPh | 0 | 0 | 0 |
| mutasi armada tug dan tongkang | 0 | 0 | 0 |
| mutasi nilai buku kapal kelolaan tug dan tongkang | 0 | 0 | 0 |
| mutasi unit kelolaan tug dan tongkang | 0 | 0 | 0 |
| mutasi docking tug dan tongkang | 0 | 0 | 0 |
| unit-hari terpakai = jumlah voyage sendiri x hari voyage tug dan tongkang | 0 | 0 | 0 |
| mutasi harga perolehan pembelian tug dan tongkang | 0 | 0 | 0 |
| mutasi armada kapal kontainer | 0 | 0 | 0 |
| mutasi nilai buku kapal kelolaan kapal kontainer | 0 | 0 | 0 |
| mutasi unit kelolaan kapal kontainer | 0 | 0 | 0 |
| mutasi docking kapal kontainer | 0 | 0 | 0 |
| unit-hari terpakai = jumlah voyage sendiri x hari voyage kapal kontainer | 0 | 0 | 0 |
| mutasi harga perolehan pembelian kapal kontainer | 0 | 0 | 0 |
| mutasi armada kapal kargo umum | 0 | 0 | 0 |
| mutasi nilai buku kapal kelolaan kapal kargo umum | 0 | 0 | 0 |
| mutasi unit kelolaan kapal kargo umum | 0 | 0 | 0 |
| mutasi docking kapal kargo umum | 0 | 0 | 0 |
| unit-hari terpakai = jumlah voyage sendiri x hari voyage kapal kargo umum | 0 | 0 | 0 |
| mutasi harga perolehan pembelian kapal kargo umum | 0 | 0 | 0 |
| mutasi stok bunker | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata bunker | 0 | 0 | 0 |
| stok akhir = target, atau di atasnya bila pembelian nol bunker | 0 | 0 | 0 |
| nilai dipakai = beban per kelas bunker | 0 | 0 | 0 |
| mutasi stok pelumas | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata pelumas | 0 | 0 | 0 |
| stok akhir = target, atau di atasnya bila pembelian nol pelumas | 0 | 0 | 0 |
| nilai dipakai = beban per kelas pelumas | 0 | 0 | 0 |
| pool dasar - (alokasi + menganggur) | 0 | 0 | 0 |
| kontrol K-37: overhead kelas + menganggur - (pool + bertarif) | 0 | 0 | 0 |
| SDM langsung - upah awak kelas | 0 | 0 | 0 |
| voyage = sendiri + carteran masuk | 0 | 0 | 0 |
| mutasi aset register | 0 | 0 | 0 |

108 butir, semua nol dalam pecahan penuh. Selain itu, di `tulis.py`: `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`; jumlah akun neraca = nol dan jumlah akun laba rugi (tanpa `IDLE`) = −laba bersih kumulatif tiap bulan; `AKUN:UTANG_PPN` + `AKUN:PPN_MASUK` = −saldo PPN; `AKUN:UTANG_PPH` + `AKUN:PPH25` = −utang PPh.

