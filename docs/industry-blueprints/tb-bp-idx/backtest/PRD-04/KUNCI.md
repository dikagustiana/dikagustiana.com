# KUNCI PRD-04: pabrik minuman rekaan dua lini (susu dan minuman nonsusu)

Semua angka REKAAN. Dihitung tangan (skrip aritmetika penyusun kunci, pecahan penuh) dari `KEBIJAKAN.md` PRD-04 dan `masukan/*.csv` apa adanya, tanpa membaca rumus registry, paket, folder `tertutup/`, atau hasil mesin. Skrip: `/home/claude/skenario_prd04/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Angka ditampilkan 2 desimal (titik ribuan, koma desimal); `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` 6 desimal.

## 1. Cerita bisnis

Sebuah pabrik minuman rekaan dengan dua lini dalam satu entitas. **Lini susu (E3)** menerima susu segar yang dibayar per kg padatan, menstandardisasi (krim terpisah dijual sebagai produk ikutan), memanaskan, mengisi, dan mengemas dua produk: susu pasteurisasi dan yoghurt, serta susu UHT dan kental. **Lini minuman nonsusu (E2)** membuat teh siap minum, sari buah, dan air minum dalam kemasan lewat tiga stasiun (pencampuran sirup, pengisian, pengemasan); air minum tidak lewat pencampuran sirup. Kedua lini menjual ke empat kanal yang sama. Seperempat penjualan susu di kanal horeka dan institusi diserahkan ke lini minuman dan dieliminasi. Biaya SDM pabrik dan penyusutan pabrik dibagi 55% susu dan 45% minuman.

Horizon Januari sampai Maret 2027, semua BP. Februari volume turun (perlakuan panas E3 di bawah kapasitas normal, timbul beban kapasitas menganggur), Maret naik (shift tambahan perlakuan panas E3 dibuka). Pengisian minuman E2 kelebihan beban di Februari dan Maret sehingga satu shift tambahan dibuka. Mesin pengisi aseptik baru dibeli Januari dan Februari, siap pakai Februari. Gudang dingin disewa mulai Februari (PSAK 116). Kendaraan berpendingin dijual Maret dengan rugi. THR dibayar Maret, dividen Maret. Skenario dasar: semua input SKEN_* kosong, tanpa valas.

## 2. Angka masukan dalam bahasa biasa

| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 25 | 1.005000000 | 1.0500 |
| 2027-02 | 28 | 5 | 23 | 1.010025000 | 1.0500 |
| 2027-03 | 31 | 5 | 26 | 1.015075125 | 1.0500 |

### Penjualan
| Engine | Produk | Kanal | Volume Jan / Feb / Mar (liter) | Harga/liter | Potongan | Klaim | Retur |
|---|---|---|---|---|---|---|---|
| E3 | susu pasteurisasi dan yoghurt | ritel modern | 16.000 / 11.200 / 17.900 | 24.000 | 8% | 0,5% | 2% |
| E3 | susu pasteurisasi dan yoghurt | distributor dan pasar tradisional | 9.000 / 6.300 / 10.100 | 22.000 | 10% | 0% | 1,5% |
| E3 | susu pasteurisasi dan yoghurt | horeka dan institusi | 6.000 / 4.200 / 6.700 | 21.500 | 3% | 0% | 0% |
| E3 | susu pasteurisasi dan yoghurt | daring | 2.500 / 1.800 / 2.800 | 25.000 | 5% | 0% | 0% |
| E3 | susu UHT dan kental | ritel modern | 22.000 / 15.400 / 24.600 | 19.500 | 8% | 0,5% | 0,5% |
| E3 | susu UHT dan kental | distributor dan pasar tradisional | 20.000 / 14.000 / 22.400 | 18.000 | 10% | 0% | 0% |
| E3 | susu UHT dan kental | horeka dan institusi | 12.000 / 8.400 / 13.400 | 17.500 | 3% | 0% | 0% |
| E3 | susu UHT dan kental | daring | 3.000 / 2.100 / 3.400 | 20.500 | 5% | 0% | 0% |
| E2 | teh dan minuman siap minum | ritel modern | 40.000 / 34.000 / 52.000 | 7.800 | 9% | 0,4% | 0,8% |
| E2 | teh dan minuman siap minum | distributor dan pasar tradisional | 42.000 / 36.000 / 54.000 | 7.000 | 11% | 0% | 0% |
| E2 | teh dan minuman siap minum | horeka dan institusi | 14.000 / 12.000 / 17.000 | 7.200 | 4% | 0% | 0% |
| E2 | teh dan minuman siap minum | daring | 4.000 / 3.500 / 5.000 | 8.200 | 6% | 0% | 0% |
| E2 | sari buah | ritel modern | 14.000 / 12.000 / 17.500 | 15.500 | 9% | 0,4% | 1,2% |
| E2 | sari buah | distributor dan pasar tradisional | 9.000 / 7.500 / 11.000 | 14.000 | 11% | 0% | 1% |
| E2 | sari buah | horeka dan institusi | 7.000 / 6.000 / 8.500 | 14.500 | 4% | 0% | 0% |
| E2 | sari buah | daring | 2.000 / 1.800 / 2.500 | 16.000 | 6% | 0% | 0% |
| E2 | air minum dalam kemasan | ritel modern | 60.000 / 55.000 / 70.000 | 3.000 | 9% | 0,4% | 0% |
| E2 | air minum dalam kemasan | distributor dan pasar tradisional | 90.000 / 82.000 / 105.000 | 2.600 | 11% | 0% | 0% |
| E2 | air minum dalam kemasan | horeka dan institusi | 45.000 / 41.000 / 52.000 | 2.700 | 4% | 0% | 0% |

Kanal lapis umum: ongkos kirim/liter ritel 260, distributor 180, horeka 220, daring 650; komisi distributor 2%, daring 6% (dari pendapatan neto sebelum eliminasi); promosi dasar Rp60 jt × indeks inflasi; listing ritel Rp25 jt/bulan; DSO ritel 45, distributor 30, horeka 30, daring 7 hari; cadangan kerugian 1%, 2%, 1,5%, 0,5%; semua kanal kena PPN penuh (11%). Porsi PPN masukan dapat dikreditkan 90%. Hari utang bahan dan utang lain 20.

Krim: harga jual 26.000 (Jan, Feb), 27.000 (Mar) per liter, beban olah dan jual 8%, hari stok 5. Susu segar: (0,038 + 0,082) × 1,03 = 0,1236 kg padatan/liter; harga per kg padatan 58.000 (Jan, Feb), 60.000 (Mar); potongan mutu 120/liter; susut timbang 0,4%.

SDM, aset, pendanaan, pajak: lihat `masukan/isian.csv`; ringkasnya LANGSUNG 34 orang (gaji pokok 4,4 jt + tunjangan 0,5 jt, lembur 10%), TIDAK_LANGSUNG 10, STAF_PABRIK 7, JUAL 9, UMUM 7; kenaikan upah 5% di Januari; tarif jam harian 23.000; THR Maret; kredit investasi Rp2 M (12%, angsuran Rp35 jt), rekening koran Rp300 jt (15%, plafon Rp1,5 M, kas minimum Rp600 jt); PPh 22%, koreksi Rp5 jt/bulan, PPh 25 Rp45 jt/bulan.

## 3.1 Januari 2027

### E3 lini susu

**Pendapatan (K-10..K-14).** Per produk × kanal: neto = kotor − potongan − klaim − retur.
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| susu pasteurisasi dan yoghurt | ritel modern | 16.000 × 24.000 = 384.000.000,00 | 30.720.000,00 | 1.920.000,00 | 7.065.600,00 | 344.294.400,00 |
| susu pasteurisasi dan yoghurt | distributor dan pasar tradisional | 9.000 × 22.000 = 198.000.000,00 | 19.800.000,00 | 0,00 | 2.673.000,00 | 175.527.000,00 |
| susu pasteurisasi dan yoghurt | horeka dan institusi | 6.000 × 21.500 = 129.000.000,00 | 3.870.000,00 | 0,00 | 0,00 | 125.130.000,00 |
| susu pasteurisasi dan yoghurt | daring | 2.500 × 25.000 = 62.500.000,00 | 3.125.000,00 | 0,00 | 0,00 | 59.375.000,00 |
| susu UHT dan kental | ritel modern | 22.000 × 19.500 = 429.000.000,00 | 34.320.000,00 | 2.145.000,00 | 1.973.400,00 | 390.561.600,00 |
| susu UHT dan kental | distributor dan pasar tradisional | 20.000 × 18.000 = 360.000.000,00 | 36.000.000,00 | 0,00 | 0,00 | 324.000.000,00 |
| susu UHT dan kental | horeka dan institusi | 12.000 × 17.500 = 210.000.000,00 | 6.300.000,00 | 0,00 | 0,00 | 203.700.000,00 |
| susu UHT dan kental | daring | 3.000 × 20.500 = 61.500.000,00 | 3.075.000,00 | 0,00 | 0,00 | 58.425.000,00 |
Penjualan internal (K-142) = 0,25 × neto E3 horeka 328.830.000,00 = **82.207.500,00**.

**Barang jadi dan alur liter (K-21, K-23).**
| Produk | Stok awal | Jual | Target = jual bln berikut × hari ÷ hari kal. | Dihapus | Produksi | Stok akhir | Input produksi | Krim terbentuk |
|---|---|---|---|---|---|---|---|---|
| susu pasteurisasi dan yoghurt | 4.500,00 | 33.500,00 | 3.032,26 | 4.500,00 × 1,2% = 54,00 | 32.086,26 | 3.032,26 | 34.908,28 | 34.908,28 × 4% = 1.396,33 |
| susu UHT dan kental | 17.000,00 | 57.000,00 | 10.296,77 | 17.000,00 × 0,3% = 51,00 | 50.347,77 | 10.296,77 | 53.876,76 | 53.876,76 × 2,5% = 1.346,92 |

Liter masuk tahap = produksi ÷ hasil kali rendemen dari tahap itu sampai pengemasan.
| Produk | masuk penerimaan dan standardisasi (rend. 0.9550, 0.9700) | masuk perlakuan panas (rend. 0.9900, 0.9850) | masuk pengisian (rend. 0.9840, 0.9820) | masuk pengemasan (rend. 0.9880, 0.9960) |
|---|---|---|---|---|
| susu pasteurisasi dan yoghurt | 34.908,28 | 33.337,41 | 33.004,03 | 32.475,97 |
| susu UHT dan kental | 53.876,76 | 52.260,46 | 51.476,55 | 50.549,97 |

**Kapasitas (K-20, K-22, K-22a, K-31).**
| Tahap | Jam tersedia | Jam mesin | Utilisasi | Kekurangan jam | Jam/shift | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| penerimaan dan standardisasi | 194,00 | 79,91 | 0.411889 | 0,00 | 194,00 | 0 | 0,00 |
| perlakuan panas | 376,00 | 340,50 | 0.905583 | 0,00 | 188,00 | 0 | 0,00 |
| pengisian | 372,00 | 205,66 | 0.552849 | 0,00 | 186,00 | 0 | 0,00 |
| pengemasan | 384,00 | 112,62 | 0.293285 | 0,00 | 192,00 | 0 | 0,00 |
Utilisasi penentu 0.905583; faktor serap = min(1; 0.905583 ÷ 0,90) = 1.000000. Jam orang: susu pasteurisasi dan yoghurt 412,91, susu UHT dan kental 484,46; jam mesin: susu pasteurisasi dan yoghurt 312,47, susu UHT dan kental 426,21.
Upah harian dan borongan E3 (K-33 butir 1) = (jam orang pengisian × 23.000 + liter keluar pengemasan × 140) × 1.05 = **17.492.525,98**.

**Bahan (K-24..K-27).** Harga susu dibayar per liter = 58.000 × 0,1236 − 120 = 7.048,80; harga bahan = 7.048,80 ÷ 0,996 = 7.077,11.
| Bahan | Stok awal | Pemakaian | Target | Beli (satuan) | Harga | Beli Rp | Harga rata-rata | Pemakaian Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| susu segar | 16.000,00 | 88.962,61 | 5.129,81 | 78.092,42 | 7.077,11 | 552.668.517,53 | 7.081,00 | 629.944.354,23 | 36.324.163,30 |
| kultur dan bahan penstabil | 800,00 | 531,92 | 430,13 | 162,05 | 85.000,00 | 13.774.000,44 | 85.000,00 | 45.213.151,06 | 36.560.849,38 |
| gula dan perisa susu | 2.500,00 | 3.395,33 | 1.917,90 | 2.813,24 | 16.000,00 | 45.011.774,58 | 16.000,00 | 54.325.345,13 | 30.686.429,44 |
| kemasan primer susu | 230.000,00 | 179.586,27 | 122.632,51 | 72.218,78 | 550,00 | 39.720.329,97 | 550,00 | 98.772.448,77 | 67.447.881,21 |
| karton dan palet susu | 1.500,00 | 2.780,12 | 2.053,00 | 3.333,12 | 4.200,00 | 13.999.101,53 | 4.200,00 | 11.676.500,10 | 8.622.601,43 |

**Krim (K-15, K-23a, K-23b).** NRV/liter = 26.000 × 0,92 = 23.920,00. Stok awal 800,00 liter (18.800.000,00); terbentuk 2.743,25 (nilai 65.618.546,77); target 388,04; terjual 3.155,21; rata-rata 23.825,17; beban pokok krim 75.173.345,43; saldo akhir 9.245.201,35. Pendapatan krim = 3.155,21 × 26.000 = **82.035.378,23**; beban olah dan jual 8% = 6.562.830,26.

**Overhead E3 (K-29..K-32).**
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap |
|---|---|---|---|---|
| SDM tidak langsung | 33.517.484,00 | 6.703.496,80 | 26.813.987,20 | 26.813.987,20 |
| staf pabrik | 41.041.616,00 | 0,00 | 41.041.616,00 | 41.041.616,00 |
| penyusutan pabrik | 19.250.000,00 | 0,00 | 19.250.000,00 | 19.250.000,00 |
| listrik pabrik | 16.080.000,00 | 9.648.000,00 | 6.432.000,00 | 6.432.000,00 |
| air dan utilitas | 7.035.000,00 | 3.517.500,00 | 3.517.500,00 | 3.517.500,00 |
| pemeliharaan mesin | 9.045.000,00 | 3.618.000,00 | 5.427.000,00 | 5.427.000,00 |
| pemeliharaan bangunan | 3.015.000,00 | 0,00 | 3.015.000,00 | 3.015.000,00 |
| rumah tangga pabrik | 2.512.500,00 | 0,00 | 2.512.500,00 | 2.512.500,00 |
| mutu dan sanitasi | 9.045.000,00 | 2.713.500,00 | 6.331.500,00 | 6.331.500,00 |
| asuransi pabrik | 2.512.500,00 | 0,00 | 2.512.500,00 | 2.512.500,00 |
Bagian mengikuti kegiatan = (30.000 + 9.000 + 12.000) × jam mesin 738,69 × indeks = 37.861.398,76. Beban kapasitas menganggur E3 = 0,00.

**Biaya produksi dan barang jadi E3 (K-33..K-35).** Upah langsung = biaya SDM LANGSUNG 276.703.669,44 × 0,55 menurut jam orang.
| Produk | Bahan | Upah | Energi | Overhead | − Kredit krim | Biaya produksi | WIP akhir | Biaya selesai | Rata-rata/liter | Beban pokok | Afkir | Saldo jadi akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| susu pasteurisasi dan yoghurt | 385.612.649,15 | 70.025.546,35 | 6.456.574,22 | 78.939.801,31 | 33.400.243,24 | 507.634.327,80 | 16.375.300,90 | 500.259.026,90 | 15.333,87 | 513.684.738,36 | 828.029,13 | 46.496.259,42 |
| susu UHT dan kental | 454.319.150,14 | 82.161.471,84 | 10.128.690,34 | 101.975.697,45 | 32.218.303,53 | 616.366.706,23 | 19.882.796,98 | 612.483.909,26 | 11.744,77 | 669.451.713,40 | 598.983,11 | 120.933.212,74 |
Beban pokok E3 (K-37) = 1.183.136.451,76 + idle 0,00 + afkir 1.427.012,24 + krim 75.173.345,43 = **1.259.736.809,43**.

### E2 lini minuman

| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| teh dan minuman siap minum | ritel modern | 40.000 × 7.800 = 312.000.000,00 | 28.080.000,00 | 1.248.000,00 | 2.271.360,00 | 280.400.640,00 |
| teh dan minuman siap minum | distributor dan pasar tradisional | 42.000 × 7.000 = 294.000.000,00 | 32.340.000,00 | 0,00 | 0,00 | 261.660.000,00 |
| teh dan minuman siap minum | horeka dan institusi | 14.000 × 7.200 = 100.800.000,00 | 4.032.000,00 | 0,00 | 0,00 | 96.768.000,00 |
| teh dan minuman siap minum | daring | 4.000 × 8.200 = 32.800.000,00 | 1.968.000,00 | 0,00 | 0,00 | 30.832.000,00 |
| sari buah | ritel modern | 14.000 × 15.500 = 217.000.000,00 | 19.530.000,00 | 868.000,00 | 2.369.640,00 | 194.232.360,00 |
| sari buah | distributor dan pasar tradisional | 9.000 × 14.000 = 126.000.000,00 | 13.860.000,00 | 0,00 | 1.121.400,00 | 111.018.600,00 |
| sari buah | horeka dan institusi | 7.000 × 14.500 = 101.500.000,00 | 4.060.000,00 | 0,00 | 0,00 | 97.440.000,00 |
| sari buah | daring | 2.000 × 16.000 = 32.000.000,00 | 1.920.000,00 | 0,00 | 0,00 | 30.080.000,00 |
| air minum dalam kemasan | ritel modern | 60.000 × 3.000 = 180.000.000,00 | 16.200.000,00 | 720.000,00 | 0,00 | 163.080.000,00 |
| air minum dalam kemasan | distributor dan pasar tradisional | 90.000 × 2.600 = 234.000.000,00 | 25.740.000,00 | 0,00 | 0,00 | 208.260.000,00 |
| air minum dalam kemasan | horeka dan institusi | 45.000 × 2.700 = 121.500.000,00 | 4.860.000,00 | 0,00 | 0,00 | 116.640.000,00 |

| Produk | Stok awal | Jual | Target | Dihapus | Produksi | Stok akhir | Input produksi | masuk pencampuran sirup | masuk pengisian minuman | masuk pengemasan minuman |
|---|---|---|---|---|---|---|---|---|---|---|
| teh dan minuman siap minum | 40.000,00 | 100.000,00 | 33.096,77 | 160,00 | 93.256,77 | 33.096,77 | 95.149,21 | 95.149,21 | 94.673,47 | 93.537,39 |
| sari buah | 15.000,00 | 32.000,00 | 13.209,68 | 120,00 | 30.329,68 | 13.209,68 | 31.196,20 | 31.196,20 | 30.946,63 | 30.451,48 |
| air minum dalam kemasan | 45.000,00 | 195.000,00 | 40.193,55 | 45,00 | 190.238,55 | 40.193,55 | 191.770,41 | 0,00 | 191.770,41 | 190.619,79 |

| Stasiun | Jam tersedia | Jam mesin | Utilisasi | Kekurangan jam | Jam/shift | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| pencampuran sirup | 190,00 | 94,68 | 0.498321 | 0,00 | 190,00 | 0 | 0,00 |
| pengisian minuman | 368,00 | 316,96 | 0.861317 | 0,00 | 368,00 | 0 | 0,00 |
| pengemasan minuman | 384,00 | 87,90 | 0.228898 | 0,00 | 192,00 | 0 | 0,00 |
Faktor serap E2 = min(1; 0.861317 ÷ 0,80) = 1.000000.

| Bahan | Harga landed | Stok awal | Pemakaian | Target | Beli | Beli Rp | Rata-rata | Pemakaian Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| gula dan pemanis | 13.668,34 | 14.000,00 | 9.499,77 | 7.083,56 | 2.583,34 | 35.309.952,42 | 13.610,65 | 129.298.067,50 | 96.411.884,92 |
| konsentrat dan perisa | 96.693,39 | 900,00 | 1.317,78 | 1.478,83 | 1.896,61 | 183.389.267,07 | 96.470,24 | 127.126.290,71 | 142.662.976,37 |
| air proses dan bahan curah | 35,00 | 12.000,00 | 318.099,48 | 10.995,21 | 317.094,69 | 11.098.314,20 | 35,00 | 11.133.481,78 | 384.832,42 |
| kemasan primer minuman | 617,17 | 380.000,00 | 441.533,11 | 398.142,57 | 459.675,68 | 283.698.830,04 | 609,40 | 269.070.525,65 | 242.628.304,39 |
| karton minuman | 3.939,70 | 5.500,00 | 14.301,19 | 12.038,91 | 20.840,10 | 82.103.710,12 | 3.931,41 | 56.223.848,16 | 47.329.861,96 |

Overhead E2: sepuluh pool (dasar) SDM tidak langsung 27.423.396,00, staf pabrik 33.579.504,00, penyusutan pabrik 15.750.000,00, listrik pabrik 12.060.000,00, air dan utilitas 9.045.000,00, pemeliharaan mesin 7.035.000,00, pemeliharaan bangunan 2.512.500,00, rumah tangga pabrik 2.010.000,00, mutu dan sanitasi 5.025.000,00, asuransi pabrik 2.010.000,00; bagian mengikuti kegiatan (25.000 + 10.000 + 8.000) × jam mesin 499,54 × indeks = 21.587.732,92; idle E2 0,00.

Upah langsung E2 (K-133): SDM LANGSUNG × 0,45 = 124.516.651,25; butir 1 upah harian dan borongan E2 = 19.720.311,46; butir 2 biaya shift E2 = 0,00; butir 3 sisa = 104.796.339,79 menurut jam orang.
| Produk | Butir 1 | Butir 2 | Butir 3 | Upah | Bahan | Energi | Overhead | Biaya produksi | WIP akhir | Rata-rata/liter | Beban pokok | Afkir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| teh dan minuman siap minum | 6.235.473,98 | 0,00 | 43.161.780,64 | 49.397.254,62 | 253.817.012,71 | 4.945.542,21 | 55.142.015,35 | 363.301.824,89 | 5.859.706,85 | 4.048,14 | 404.814.030,13 | 647.702,45 |
| sari buah | 2.180.438,36 | 0,00 | 17.890.203,41 | 20.070.641,77 | 204.720.357,07 | 2.112.964,37 | 22.535.401,63 | 249.439.364,83 | 4.023.215,56 | 8.237,79 | 263.609.128,87 | 988.534,23 |
| air minum dalam kemasan | 11.304.399,12 | 0,00 | 43.744.355,74 | 55.048.754,86 | 134.314.844,02 | 5.555.613,72 | 60.360.715,95 | 255.279.928,54 | 2.058.709,10 | 1.371,89 | 267.518.390,26 | 61.735,01 |
Beban pokok E2 (K-137) = 935.941.549,26 + idle 0,00 + afkir 1.697.971,69 = **937.639.520,95**.

### Lapis umum

**SDM (K-51..K-58).**
| Kelompok | Orang | Dasar upah | Gaji | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 34 | 5.145.000,00 | 192.423.000,00 | 37.212.837,44 | 14.577.500,00 | 14.577.500,00 | 17.912.832,00 | 276.703.669,44 | 37.038.038,30 | 5.778.332,90 | 112.577.500,00 |
| TIDAK_LANGSUNG | 10 | 4.620.000,00 | 48.510.000,00 | 0,00 | 3.850.000,00 | 3.850.000,00 | 4.730.880,00 | 60.940.880,00 | 7.824.193,55 | 1.526.090,32 | 30.850.000,00 |
| STAF_PABRIK | 7 | 8.400.000,00 | 58.800.000,00 | 0,00 | 4.900.000,00 | 4.900.000,00 | 6.021.120,00 | 74.621.120,00 | 9.483.870,97 | 1.942.296,77 | 44.900.000,00 |
| JUAL | 9 | 6.300.000,00 | 56.700.000,00 | 0,00 | 4.725.000,00 | 4.725.000,00 | 5.806.080,00 | 71.956.080,00 | 9.145.161,29 | 1.872.929,03 | 44.725.000,00 |
| UMUM | 7 | 10.500.000,00 | 73.500.000,00 | 0,00 | 6.125.000,00 | 6.125.000,00 | 7.456.400,00 | 93.206.400,00 | 11.854.838,71 | 2.405.290,32 | 58.125.000,00 |
Upah harian LANGSUNG = E3 17.492.525,98 + shift E3 0,00 + E2 19.720.311,46 + shift E2 0,00 = 37.212.837,44.

**Laba rugi (K-100, K-142).**
- Pendapatan bersih = neto E3 1.681.013.000,00 + neto E2 1.590.411.600,00 + krim 82.035.378,23 − internal 82.207.500,00 = **3.271.252.478,23**
- Beban pokok = E3 1.259.736.809,43 + E2 937.639.520,95 − internal 82.207.500,00 = **2.115.168.830,38**; laba kotor 1.156.083.647,85
- Beban penjualan = kirim 96.075.000,00 + komisi 32.332.032,00 + promosi 60.300.000,00 + listing 25.000.000,00 + SDM JUAL 71.956.080,00 + penyusutan JUAL 5.312.500,00 + beban kerugian piutang -23.014.910,29 + beban krim 6.562.830,26 = **274.523.531,97**
- Beban umum = GA 30.652.500,00 + SDM UMUM 93.206.400,00 + penyusutan UMUM 1.944.444,44 + imbalan 8.000.000,00 + amortisasi prepaid 3.750.000,00 = **137.553.344,44**
- Lain-lain = laba (rugi) pelepasan 0,00 + lain-lain 0,00 = **0,00**; laba usaha **744.006.771,44**; penyusutan total 42.256.944,44; EBITDA 786.263.715,88
- Beban keuangan = bunga KI 2.000.000.000,00 × 1% = 20.000.000,00 + bunga RK 300.000.000,00 × 1,25% = 3.750.000,00 + bunga sewa 0,00 − pendapatan bunga 700.000,00 = **23.050.000,00**
- Laba sebelum pajak **720.956.771,44**; PKP kumulatif 725.956.771,44; PPh tahun berjalan × 22% = 159.710.489,72; beban PPh bulan ini **159.710.489,72**; laba bersih **561.246.281,72**

**Pajak tidak langsung (K-80..K-82).**
- PPN keluaran = (dasar kanal 3.189.217.100,00 + krim 82.035.378,23) × 11% = 359.837.772,61
- Pembelian bersih = E3 665.173.724,05 + E2 595.600.073,85 − internal 82.207.500,00 = 1.178.566.297,90; dasar non-bahan = GA 30.652.500,00 + overhead tunai engine 177.591.016,54 + kirim + promosi + listing + beban krim = 396.181.346,80; capex 400.000.000,00
- PPN masukan = (1.178.566.297,90 + 396.181.346,80 + 400.000.000,00) × 11% × 90% = 195.500.016,83; setoran 70.000.000,00
- Saldo PPN = 70.000.000,00 + 359.837.772,61 − 195.500.016,83 − 70.000.000,00 = **164.337.755,78**; utang PPh = 0,00 + 159.710.489,72 − 45.000.000,00 = **114.710.489,72**

**Modal kerja dan neraca (K-90..K-96, K-102).**
- Piutang per kanal: ritel modern 1.372.569.000,00 × 1,11 × 45 ÷ 31 = 2.211.607.146,77; distributor dan pasar tradisional 1.080.465.600,00 × 1,11 × 30 ÷ 31 = 1.160.629.176,77; horeka dan institusi 557.470.500,00 × 1,11 × 30 ÷ 31 = 598.831.214,52; daring 178.712.000,00 × 1,11 × 7 ÷ 31 = 44.793.298,06
- Persediaan = bahan E3 179.641.924,76 + bahan E2 529.417.860,06 + WIP 48.199.729,39 + barang jadi 465.369.437,95 + krim 9.245.201,35 = 1.231.874.153,50
- Aset modal kerja = piutang 4.015.860.836,13 − cadangan 54.535.089,71 + persediaan + prepaid 41.250.000,00 = **5.234.449.899,92**
- Liabilitas modal kerja = utang bahan 835.641.523,48 + utang lain 280.905.354,92 + akrual 33.587.663,96 + THR 291.177.500,00 + gaji 75.346.102,81 + BPJS 13.524.939,35 + bonus 34.177.500,00 + imbalan 348.000.000,00 + PPh 114.710.489,72 + PPN 164.337.755,78 = **2.191.408.830,03**
- Aset tetap: harga 4.870.000.000,00 − akumulasi 1.817.256.944,44 + AdP 400.000.000,00; aset hak guna 0,00; liabilitas sewa 0,00
- **Jumlah aset 11.376.725.111,75 = liabilitas 4.156.408.830,03 + ekuitas 7.220.316.281,72** (saldo laba 4.159.070.000,00 + 561.246.281,72 − dividen 0,00 = 4.720.316.281,72)

**Arus kas (K-71, K-103).**
- Operasi = laba bersih 561.246.281,72 + penyusutan 42.256.944,44 − laba pelepasan 0,00 − kenaikan aset MK (5.234.449.899,92 − 7.091.070.000,00) + kenaikan liabilitas MK (2.191.408.830,03 − 2.327.000.000,00) = **2.324.532.156,27**
- Investasi = hasil jual 0,00 − capex 400.000.000,00 = **-400.000.000,00**; pendanaan sebelum revolver = − angsuran 35.000.000,00 − pokok sewa 0,00 − dividen 0,00 = **-35.000.000,00**
- Kas sebelum revolver = 1.100.000.000,00 + 2.324.532.156,27 + -400.000.000,00 + -35.000.000,00 = 2.989.532.156,27; kas minimum 600.000.000,00; penarikan (pelunasan) revolver -300.000.000,00; pendanaan **-335.000.000,00**; kas akhir **2.689.532.156,27** (cek metode langsung 2.689.532.156,27)

## 3.2 Februari 2027

### E3 lini susu

**Pendapatan (K-10..K-14).** Per produk × kanal: neto = kotor − potongan − klaim − retur.
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| susu pasteurisasi dan yoghurt | ritel modern | 11.200 × 24.000 = 268.800.000,00 | 21.504.000,00 | 1.344.000,00 | 4.945.920,00 | 241.006.080,00 |
| susu pasteurisasi dan yoghurt | distributor dan pasar tradisional | 6.300 × 22.000 = 138.600.000,00 | 13.860.000,00 | 0,00 | 1.871.100,00 | 122.868.900,00 |
| susu pasteurisasi dan yoghurt | horeka dan institusi | 4.200 × 21.500 = 90.300.000,00 | 2.709.000,00 | 0,00 | 0,00 | 87.591.000,00 |
| susu pasteurisasi dan yoghurt | daring | 1.800 × 25.000 = 45.000.000,00 | 2.250.000,00 | 0,00 | 0,00 | 42.750.000,00 |
| susu UHT dan kental | ritel modern | 15.400 × 19.500 = 300.300.000,00 | 24.024.000,00 | 1.501.500,00 | 1.381.380,00 | 273.393.120,00 |
| susu UHT dan kental | distributor dan pasar tradisional | 14.000 × 18.000 = 252.000.000,00 | 25.200.000,00 | 0,00 | 0,00 | 226.800.000,00 |
| susu UHT dan kental | horeka dan institusi | 8.400 × 17.500 = 147.000.000,00 | 4.410.000,00 | 0,00 | 0,00 | 142.590.000,00 |
| susu UHT dan kental | daring | 2.100 × 20.500 = 43.050.000,00 | 2.152.500,00 | 0,00 | 0,00 | 40.897.500,00 |
Penjualan internal (K-142) = 0,25 × neto E3 horeka 230.181.000,00 = **57.545.250,00**.

**Barang jadi dan alur liter (K-21, K-23).**
| Produk | Stok awal | Jual | Target = jual bln berikut × hari ÷ hari kal. | Dihapus | Produksi | Stok akhir | Input produksi | Krim terbentuk |
|---|---|---|---|---|---|---|---|---|
| susu pasteurisasi dan yoghurt | 3.032,26 | 23.500,00 | 5.357,14 | 3.032,26 × 1,2% = 36,39 | 25.861,27 | 5.357,14 | 28.135,80 | 28.135,80 × 4% = 1.125,43 |
| susu UHT dan kental | 10.296,77 | 39.900,00 | 18.228,57 | 10.296,77 × 0,3% = 30,89 | 47.862,69 | 18.228,57 | 51.217,49 | 51.217,49 × 2,5% = 1.280,44 |

Liter masuk tahap = produksi ÷ hasil kali rendemen dari tahap itu sampai pengemasan.
| Produk | masuk penerimaan dan standardisasi (rend. 0.9550, 0.9700) | masuk perlakuan panas (rend. 0.9900, 0.9850) | masuk pengisian (rend. 0.9840, 0.9820) | masuk pengemasan (rend. 0.9880, 0.9960) |
|---|---|---|---|---|
| susu pasteurisasi dan yoghurt | 28.135,80 | 26.869,69 | 26.600,99 | 26.175,38 |
| susu UHT dan kental | 51.217,49 | 49.680,97 | 48.935,75 | 48.054,91 |

**Kapasitas (K-20, K-22, K-22a, K-31).**
| Tahap | Jam tersedia | Jam mesin | Utilisasi | Kekurangan jam | Jam/shift | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| penerimaan dan standardisasi | 178,48 | 71,42 | 0.400145 | 0,00 | 178,48 | 0 | 0,00 |
| perlakuan panas | 345,92 | 303,92 | 0.878589 | 0,00 | 172,96 | 0 | 0,00 |
| pengisian | 342,24 | 182,14 | 0.532204 | 0,00 | 171,12 | 0 | 0,00 |
| pengemasan | 353,28 | 99,55 | 0.281778 | 0,00 | 176,64 | 0 | 0,00 |
Utilisasi penentu 0.878589; faktor serap = min(1; 0.878589 ÷ 0,90) = 0.976210. Jam orang: susu pasteurisasi dan yoghurt 332,80, susu UHT dan kental 460,55; jam mesin: susu pasteurisasi dan yoghurt 251,85, susu UHT dan kental 405,18.
Upah harian dan borongan E3 (K-33 butir 1) = (jam orang pengisian × 23.000 + liter keluar pengemasan × 140) × 1.05 = **15.600.980,04**.

**Bahan (K-24..K-27).** Harga susu dibayar per liter = 58.000 × 0,1236 − 120 = 7.048,80; harga bahan = 7.048,80 ÷ 0,996 = 7.077,11.
| Bahan | Stok awal | Pemakaian | Target | Beli (satuan) | Harga | Beli Rp | Harga rata-rata | Pemakaian Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| susu segar | 5.129,81 | 79.512,00 | 7.640,02 | 82.022,21 | 7.077,11 | 580.480.072,89 | 7.077,34 | 562.733.239,82 | 54.070.996,37 |
| kultur dan bahan penstabil | 430,13 | 444,47 | 667,18 | 681,52 | 85.000,00 | 57.928.843,88 | 85.000,00 | 37.779.544,36 | 56.710.148,90 |
| gula dan perisa susu | 1.917,90 | 2.972,75 | 2.891,84 | 3.946,68 | 16.000,00 | 63.146.904,74 | 16.000,00 | 47.563.965,64 | 46.269.368,55 |
| kemasan primer susu | 122.632,51 | 152.064,31 | 188.683,40 | 218.115,21 | 550,00 | 119.963.362,84 | 550,00 | 83.635.372,69 | 103.775.871,35 |
| karton dan palet susu | 2.053,00 | 2.545,72 | 3.014,01 | 3.506,73 | 4.200,00 | 14.728.271,92 | 4.200,00 | 10.692.025,77 | 12.658.847,57 |

**Krim (K-15, K-23a, K-23b).** NRV/liter = 26.000 × 0,92 = 23.920,00. Stok awal 388,04 liter (9.245.201,35); terbentuk 2.405,87 (nilai 57.548.392,56); target 584,51; terjual 2.209,41; rata-rata 23.906,83; beban pokok krim 52.819.921,39; saldo akhir 13.973.672,51. Pendapatan krim = 2.209,41 × 26.000 = **57.444.587,57**; beban olah dan jual 8% = 4.595.567,01.

**Overhead E3 (K-29..K-32).**
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap |
|---|---|---|---|---|
| SDM tidak langsung | 33.517.484,00 | 6.703.496,80 | 26.813.987,20 | 26.176.080,97 |
| staf pabrik | 41.041.616,00 | 0,00 | 41.041.616,00 | 40.065.233,70 |
| penyusutan pabrik | 36.613.377,03 | 0,00 | 36.613.377,03 | 35.742.342,78 |
| listrik pabrik | 16.160.400,00 | 9.696.240,00 | 6.464.160,00 | 6.310.377,28 |
| air dan utilitas | 7.070.175,00 | 3.535.087,50 | 3.535.087,50 | 3.450.987,57 |
| pemeliharaan mesin | 9.090.225,00 | 3.636.090,00 | 5.454.135,00 | 5.324.380,83 |
| pemeliharaan bangunan | 3.030.075,00 | 0,00 | 3.030.075,00 | 2.957.989,35 |
| rumah tangga pabrik | 2.525.062,50 | 0,00 | 2.525.062,50 | 2.464.991,12 |
| mutu dan sanitasi | 9.090.225,00 | 2.727.067,50 | 6.363.157,50 | 6.211.777,63 |
| asuransi pabrik | 2.525.062,50 | 0,00 | 2.525.062,50 | 2.464.991,12 |
Bagian mengikuti kegiatan = (30.000 + 9.000 + 12.000) × jam mesin 657,03 × indeks = 33.844.317,62. Beban kapasitas menganggur E3 = 3.196.567,85.

**Biaya produksi dan barang jadi E3 (K-33..K-35).** Upah langsung = biaya SDM LANGSUNG 297.377.672,44 × 0,55 menurut jam orang.
| Produk | Bahan | Upah | Energi | Overhead | − Kredit krim | Biaya produksi | WIP akhir | Biaya selesai | Rata-rata/liter | Beban pokok | Afkir | Saldo jadi akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| susu pasteurisasi dan yoghurt | 310.697.484,01 | 68.609.946,65 | 5.229.967,83 | 75.745.173,49 | 26.920.333,61 | 433.362.238,37 | 15.477.222,80 | 434.260.316,47 | 16.638,90 | 391.014.166,54 | 605.441,29 | 89.136.968,06 |
| susu UHT dan kental | 431.706.664,27 | 94.947.773,19 | 9.676.897,95 | 115.566.278,31 | 30.628.058,94 | 621.269.554,78 | 22.188.198,38 | 618.964.153,37 | 12.721,87 | 507.602.787,56 | 392.982,80 | 231.901.595,75 |
Beban pokok E3 (K-37) = 898.616.954,10 + idle 3.196.567,85 + afkir 998.424,09 + krim 52.819.921,39 = **955.631.867,44**.

### E2 lini minuman

| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| teh dan minuman siap minum | ritel modern | 34.000 × 7.800 = 265.200.000,00 | 23.868.000,00 | 1.060.800,00 | 1.930.656,00 | 238.340.544,00 |
| teh dan minuman siap minum | distributor dan pasar tradisional | 36.000 × 7.000 = 252.000.000,00 | 27.720.000,00 | 0,00 | 0,00 | 224.280.000,00 |
| teh dan minuman siap minum | horeka dan institusi | 12.000 × 7.200 = 86.400.000,00 | 3.456.000,00 | 0,00 | 0,00 | 82.944.000,00 |
| teh dan minuman siap minum | daring | 3.500 × 8.200 = 28.700.000,00 | 1.722.000,00 | 0,00 | 0,00 | 26.978.000,00 |
| sari buah | ritel modern | 12.000 × 15.500 = 186.000.000,00 | 16.740.000,00 | 744.000,00 | 2.031.120,00 | 166.484.880,00 |
| sari buah | distributor dan pasar tradisional | 7.500 × 14.000 = 105.000.000,00 | 11.550.000,00 | 0,00 | 934.500,00 | 92.515.500,00 |
| sari buah | horeka dan institusi | 6.000 × 14.500 = 87.000.000,00 | 3.480.000,00 | 0,00 | 0,00 | 83.520.000,00 |
| sari buah | daring | 1.800 × 16.000 = 28.800.000,00 | 1.728.000,00 | 0,00 | 0,00 | 27.072.000,00 |
| air minum dalam kemasan | ritel modern | 55.000 × 3.000 = 165.000.000,00 | 14.850.000,00 | 660.000,00 | 0,00 | 149.490.000,00 |
| air minum dalam kemasan | distributor dan pasar tradisional | 82.000 × 2.600 = 213.200.000,00 | 23.452.000,00 | 0,00 | 0,00 | 189.748.000,00 |
| air minum dalam kemasan | horeka dan institusi | 41.000 × 2.700 = 110.700.000,00 | 4.428.000,00 | 0,00 | 0,00 | 106.272.000,00 |

| Produk | Stok awal | Jual | Target | Dihapus | Produksi | Stok akhir | Input produksi | masuk pencampuran sirup | masuk pengisian minuman | masuk pengemasan minuman |
|---|---|---|---|---|---|---|---|---|---|---|
| teh dan minuman siap minum | 33.096,77 | 85.500,00 | 54.857,14 | 132,39 | 107.392,76 | 54.857,14 | 109.572,05 | 109.572,05 | 109.024,19 | 107.715,90 |
| sari buah | 13.209,68 | 27.300,00 | 21.160,71 | 105,68 | 35.356,71 | 21.160,71 | 36.366,86 | 36.366,86 | 36.075,92 | 35.498,71 |
| air minum dalam kemasan | 40.193,55 | 178.000,00 | 56.750,00 | 40,19 | 194.596,65 | 56.750,00 | 196.163,60 | 0,00 | 196.163,60 | 194.986,62 |

| Stasiun | Jam tersedia | Jam mesin | Utilisasi | Kekurangan jam | Jam/shift | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| pencampuran sirup | 174,80 | 109,43 | 0.626033 | 0,00 | 174,80 | 0 | 0,00 |
| pengisian minuman | 338,56 | 343,37 | 1.014215 | 4,81 | 338,56 | 1 | 21.000.000,00 |
| pengemasan minuman | 353,28 | 95,26 | 0.269647 | 0,00 | 176,64 | 0 | 0,00 |
Faktor serap E2 = min(1; 1.014215 ÷ 0,80) = 1.000000.

| Bahan | Harga landed | Stok awal | Pemakaian | Target | Beli | Beli Rp | Rata-rata | Pemakaian Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| gula dan pemanis | 13.668,34 | 7.083,56 | 10.979,52 | 8.787,72 | 12.683,68 | 173.364.813,15 | 13.647,67 | 149.844.887,91 | 119.931.810,15 |
| konsentrat dan perisa | 96.693,39 | 1.478,83 | 1.528,12 | 1.781,11 | 1.830,40 | 176.988.047,10 | 96.593,67 | 147.607.018,97 | 172.044.004,50 |
| air proses dan bahan curah | 35,00 | 10.995,21 | 340.851,57 | 13.796,25 | 343.652,61 | 12.027.841,30 | 35,00 | 11.929.805,08 | 482.868,64 |
| kemasan primer minuman | 617,17 | 398.142,57 | 493.696,79 | 493.448,97 | 589.003,19 | 363.516.109,17 | 614,04 | 303.148.290,45 | 302.996.123,11 |
| karton minuman | 3.939,70 | 12.038,91 | 14.928,24 | 15.163,00 | 18.052,34 | 71.120.782,55 | 3.936,38 | 58.763.265,98 | 59.687.378,53 |

Overhead E2: sepuluh pool (dasar) SDM tidak langsung 27.423.396,00, staf pabrik 33.579.504,00, penyusutan pabrik 29.956.399,39, listrik pabrik 12.120.300,00, air dan utilitas 9.090.225,00, pemeliharaan mesin 7.070.175,00, pemeliharaan bangunan 2.525.062,50, rumah tangga pabrik 2.020.050,00, mutu dan sanitasi 5.050.125,00, asuransi pabrik 2.020.050,00; bagian mengikuti kegiatan (25.000 + 10.000 + 8.000) × jam mesin 548,06 × indeks = 23.803.011,92; idle E2 0,00.

Upah langsung E2 (K-133): SDM LANGSUNG × 0,45 = 133.819.952,60; butir 1 upah harian dan borongan E2 = 21.285.860,40; butir 2 biaya shift E2 = 21.000.000,00; butir 3 sisa = 91.534.092,20 menurut jam orang.
| Produk | Butir 1 | Butir 2 | Butir 3 | Upah | Bahan | Energi | Overhead | Biaya produksi | WIP akhir | Rata-rata/liter | Beban pokok | Afkir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| teh dan minuman siap minum | 7.180.655,13 | 7.334.479,26 | 39.457.003,87 | 53.972.138,26 | 293.653.095,78 | 5.723.669,81 | 64.730.566,28 | 418.079.470,13 | 7.465.704,82 | 3.918,11 | 334.998.663,90 | 518.707,61 |
| sari buah | 2.541.838,31 | 2.868.233,67 | 16.555.775,91 | 21.965.847,90 | 239.576.053,51 | 2.475.496,65 | 26.740.170,68 | 290.757.568,74 | 5.192.099,44 | 8.203,35 | 223.951.489,64 | 866.908,99 |
| air minum dalam kemasan | 11.563.366,95 | 10.797.287,07 | 35.521.312,41 | 57.881.966,44 | 138.064.119,09 | 5.711.299,42 | 63.187.561,85 | 264.844.946,80 | 2.364.687,02 | 1.361,56 | 242.357.018,24 | 54.725,78 |
Beban pokok E2 (K-137) = 801.307.171,79 + idle 0,00 + afkir 1.440.342,38 = **802.747.514,17**.

### Lapis umum

**SDM (K-51..K-58).**
| Kelompok | Orang | Dasar upah | Gaji | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 34 | 5.145.000,00 | 192.423.000,00 | 57.886.840,44 | 14.577.500,00 | 14.577.500,00 | 17.912.832,00 | 297.377.672,44 | 44.698.185,79 | 6.397.440,00 | 127.155.000,00 |
| TIDAK_LANGSUNG | 10 | 4.620.000,00 | 48.510.000,00 | 0,00 | 3.850.000,00 | 3.850.000,00 | 4.730.880,00 | 60.940.880,00 | 8.662.500,00 | 1.689.600,00 | 34.700.000,00 |
| STAF_PABRIK | 7 | 8.400.000,00 | 58.800.000,00 | 0,00 | 4.900.000,00 | 4.900.000,00 | 6.021.120,00 | 74.621.120,00 | 10.500.000,00 | 2.150.400,00 | 49.800.000,00 |
| JUAL | 9 | 6.300.000,00 | 56.700.000,00 | 0,00 | 4.725.000,00 | 4.725.000,00 | 5.806.080,00 | 71.956.080,00 | 10.125.000,00 | 2.073.600,00 | 49.450.000,00 |
| UMUM | 7 | 10.500.000,00 | 73.500.000,00 | 0,00 | 6.125.000,00 | 6.125.000,00 | 7.456.400,00 | 93.206.400,00 | 13.125.000,00 | 2.663.000,00 | 64.250.000,00 |
Upah harian LANGSUNG = E3 15.600.980,04 + shift E3 0,00 + E2 21.285.860,40 + shift E2 21.000.000,00 = 57.886.840,44.

**Laba rugi (K-100, K-142).**
- Pendapatan bersih = neto E3 1.177.896.600,00 + neto E2 1.387.644.924,00 + krim 57.444.587,57 − internal 57.545.250,00 = **2.565.440.861,57**
- Beban pokok = E3 955.631.867,44 + E2 802.747.514,17 − internal 57.545.250,00 = **1.700.834.131,60**; laba kotor 864.606.729,97
- Beban penjualan = kirim 81.152.000,00 + komisi 25.386.098,00 + promosi 60.601.500,00 + listing 25.000.000,00 + SDM JUAL 71.956.080,00 + penyusutan JUAL 5.312.500,00 + beban kerugian piutang -6.968.191,49 + beban krim 4.595.567,01 = **267.035.553,51**
- Beban umum = GA 30.805.762,50 + SDM UMUM 93.206.400,00 + penyusutan UMUM 1.944.444,44 + imbalan 8.000.000,00 + amortisasi prepaid 3.750.000,00 = **137.706.606,94**
- Lain-lain = laba (rugi) pelepasan 0,00 + lain-lain 2.500.000,00 = **2.500.000,00**; laba usaha **462.364.569,52**; penyusutan total 73.826.720,86; EBITDA 536.191.290,37
- Beban keuangan = bunga KI 1.965.000.000,00 × 1% = 19.650.000,00 + bunga RK 0,00 × 1,25% = 0,00 + bunga sewa 0,00 − pendapatan bunga 700.000,00 = **18.950.000,00**
- Laba sebelum pajak **443.414.569,52**; PKP kumulatif 1.174.371.340,95; PPh tahun berjalan × 22% = 258.361.695,01; beban PPh bulan ini **98.651.205,29**; laba bersih **344.763.364,22**

**Pajak tidak langsung (K-80..K-82).**
- PPN keluaran = (dasar kanal 2.507.996.274,00 + krim 57.444.587,57) × 11% = 282.198.494,77
- Pembelian bersih = E3 836.247.456,27 + E2 797.017.593,26 − internal 57.545.250,00 = 1.575.719.799,53; dasar non-bahan = GA 30.805.762,50 + overhead tunai engine 175.851.873,70 + kirim + promosi + listing + beban krim = 378.006.703,21; capex 250.000.000,00
- PPN masukan = (1.575.719.799,53 + 378.006.703,21 + 250.000.000,00) × 11% × 90% = 218.168.923,77; setoran 164.337.755,78
- Saldo PPN = 164.337.755,78 + 282.198.494,77 − 218.168.923,77 − 164.337.755,78 = **64.029.571,00**; utang PPh = 114.710.489,72 + 98.651.205,29 − 45.000.000,00 = **168.361.695,01**

**Modal kerja dan neraca (K-90..K-96, K-102).**
- Piutang per kanal: ritel modern 1.068.714.624,00 × 1,11 × 45 ÷ 28 = 1.906.510.552,46; distributor dan pasar tradisional 856.212.400,00 × 1,11 × 30 ÷ 28 = 1.018.281.175,71; horeka dan institusi 445.371.750,00 × 1,11 × 30 ÷ 28 = 529.674.259,82; daring 137.697.500,00 × 1,11 × 7 ÷ 28 = 38.211.056,25
- Persediaan = bahan E3 273.485.232,74 + bahan E2 655.142.184,94 + WIP 52.687.912,47 + barang jadi 786.832.141,32 + krim 13.973.672,51 = 1.782.121.143,99
- Aset modal kerja = piutang 3.492.677.044,24 − cadangan 47.566.898,22 + persediaan + prepaid 37.500.000,00 = **5.264.731.290,01**
- Liabilitas modal kerja = utang bahan 1.236.940.042,63 + utang lain 296.735.262,02 + akrual 36.903.149,32 + THR 325.355.000,00 + gaji 87.110.685,79 + BPJS 14.974.040,00 + bonus 68.355.000,00 + imbalan 346.000.000,00 + PPh 168.361.695,01 + PPN 64.029.571,00 = **2.644.764.445,78**
- Aset tetap: harga 5.520.000.000,00 − akumulasi 1.864.263.888,89 + AdP 0,00; aset hak guna 616.854.857,49; liabilitas sewa 613.674.633,91
- **Jumlah aset 12.753.518.725,63 = liabilitas 5.188.439.079,68 + ekuitas 7.565.079.645,94** (saldo laba 4.720.316.281,72 + 344.763.364,22 − dividen 0,00 = 5.065.079.645,94)

**Arus kas (K-71, K-103).**
- Operasi = laba bersih 344.763.364,22 + penyusutan 73.826.720,86 − laba pelepasan 0,00 − kenaikan aset MK (5.264.731.290,01 − 5.234.449.899,92) + kenaikan liabilitas MK (2.644.764.445,78 − 2.191.408.830,03) = **841.664.310,74**
- Investasi = hasil jual 0,00 − capex 250.000.000,00 = **-250.000.000,00**; pendanaan sebelum revolver = − angsuran 35.000.000,00 − pokok sewa 30.000.000,00 − dividen 0,00 = **-65.000.000,00**
- Kas sebelum revolver = 2.689.532.156,27 + 841.664.310,74 + -250.000.000,00 + -65.000.000,00 = 3.216.196.467,01; kas minimum 600.000.000,00; penarikan (pelunasan) revolver 0,00; pendanaan **-65.000.000,00**; kas akhir **3.216.196.467,01** (cek metode langsung 3.216.196.467,01)

## 3.3 Maret 2027

### E3 lini susu

**Pendapatan (K-10..K-14).** Per produk × kanal: neto = kotor − potongan − klaim − retur.
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| susu pasteurisasi dan yoghurt | ritel modern | 17.900 × 24.000 = 429.600.000,00 | 34.368.000,00 | 2.148.000,00 | 7.904.640,00 | 385.179.360,00 |
| susu pasteurisasi dan yoghurt | distributor dan pasar tradisional | 10.100 × 22.000 = 222.200.000,00 | 22.220.000,00 | 0,00 | 2.999.700,00 | 196.980.300,00 |
| susu pasteurisasi dan yoghurt | horeka dan institusi | 6.700 × 21.500 = 144.050.000,00 | 4.321.500,00 | 0,00 | 0,00 | 139.728.500,00 |
| susu pasteurisasi dan yoghurt | daring | 2.800 × 25.000 = 70.000.000,00 | 3.500.000,00 | 0,00 | 0,00 | 66.500.000,00 |
| susu UHT dan kental | ritel modern | 24.600 × 19.500 = 479.700.000,00 | 38.376.000,00 | 2.398.500,00 | 2.206.620,00 | 436.718.880,00 |
| susu UHT dan kental | distributor dan pasar tradisional | 22.400 × 18.000 = 403.200.000,00 | 40.320.000,00 | 0,00 | 0,00 | 362.880.000,00 |
| susu UHT dan kental | horeka dan institusi | 13.400 × 17.500 = 234.500.000,00 | 7.035.000,00 | 0,00 | 0,00 | 227.465.000,00 |
| susu UHT dan kental | daring | 3.400 × 20.500 = 69.700.000,00 | 3.485.000,00 | 0,00 | 0,00 | 66.215.000,00 |
Penjualan internal (K-142) = 0,25 × neto E3 horeka 367.193.500,00 = **91.798.375,00**.

**Barang jadi dan alur liter (K-21, K-23).**
| Produk | Stok awal | Jual | Target = jual bln berikut × hari ÷ hari kal. | Dihapus | Produksi | Stok akhir | Input produksi | Krim terbentuk |
|---|---|---|---|---|---|---|---|---|
| susu pasteurisasi dan yoghurt | 5.357,14 | 37.500,00 | 4.838,71 | 5.357,14 × 1,2% = 64,29 | 37.045,85 | 4.838,71 | 40.304,08 | 40.304,08 × 4% = 1.612,16 |
| susu UHT dan kental | 18.228,57 | 63.800,00 | 16.464,52 | 18.228,57 × 0,3% = 54,69 | 62.090,63 | 16.464,52 | 66.442,70 | 66.442,70 × 2,5% = 1.661,07 |

Liter masuk tahap = produksi ÷ hasil kali rendemen dari tahap itu sampai pengemasan.
| Produk | masuk penerimaan dan standardisasi (rend. 0.9550, 0.9700) | masuk perlakuan panas (rend. 0.9900, 0.9850) | masuk pengisian (rend. 0.9840, 0.9820) | masuk pengemasan (rend. 0.9880, 0.9960) |
|---|---|---|---|---|
| susu pasteurisasi dan yoghurt | 40.304,08 | 38.490,39 | 38.105,49 | 37.495,80 |
| susu UHT dan kental | 66.442,70 | 64.449,42 | 63.482,68 | 62.339,99 |

**Kapasitas (K-20, K-22, K-22a, K-31).**
| Tahap | Jam tersedia | Jam mesin | Utilisasi | Kekurangan jam | Jam/shift | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| penerimaan dan standardisasi | 201,76 | 96,07 | 0.476170 | 0,00 | 201,76 | 0 | 0,00 |
| perlakuan panas | 391,04 | 409,16 | 1.046347 | 18,12 | 195,52 | 1 | 25.200.000,00 |
| pengisian | 386,88 | 246,36 | 0.636780 | 0,00 | 193,44 | 0 | 0,00 |
| pengemasan | 399,36 | 134,80 | 0.337543 | 0,00 | 199,68 | 0 | 0,00 |
Utilisasi penentu 1.046347; faktor serap = min(1; 1.046347 ÷ 0,90) = 1.000000. Jam orang: susu pasteurisasi dan yoghurt 476,73, susu UHT dan kental 597,46; jam mesin: susu pasteurisasi dan yoghurt 360,77, susu UHT dan kental 525,62.
Upah harian dan borongan E3 (K-33 butir 1) = (jam orang pengisian × 23.000 + liter keluar pengemasan × 140) × 1.05 = **21.013.261,80**.

**Bahan (K-24..K-27).** Harga susu dibayar per liter = 60.000 × 0,1236 − 120 = 7.296,00; harga bahan = 7.296,00 ÷ 0,996 = 7.325,30.
| Bahan | Stok awal | Pemakaian | Target | Beli (satuan) | Harga | Beli Rp | Harga rata-rata | Pemakaian Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| susu segar | 7.640,02 | 106.960,27 | 6.900,66 | 106.220,92 | 7.325,30 | 778.100.197,94 | 7.308,66 | 781.736.576,47 | 50.434.617,84 |
| kultur dan bahan penstabil | 667,18 | 622,70 | 602,61 | 558,13 | 85.000,00 | 47.441.393,38 | 85.000,00 | 52.929.472,31 | 51.222.069,98 |
| gula dan perisa susu | 2.891,84 | 4.048,57 | 2.611,98 | 3.768,71 | 16.000,00 | 60.299.435,14 | 16.000,00 | 64.777.115,96 | 41.791.687,72 |
| kemasan primer susu | 188.683,40 | 211.325,41 | 170.423,72 | 193.065,73 | 580,00 | 111.978.121,46 | 565,17 | 119.435.246,02 | 96.318.746,79 |
| karton dan palet susu | 3.014,01 | 3.375,69 | 2.722,33 | 3.084,01 | 4.200,00 | 12.952.859,52 | 4.200,00 | 14.177.909,28 | 11.433.797,81 |

**Krim (K-15, K-23a, K-23b).** NRV/liter = 27.000 × 0,92 = 24.840,00. Stok awal 584,51 liter (13.973.672,51); terbentuk 3.273,23 (nilai 81.307.048,60); target 527,94; terjual 3.329,80; rata-rata 24.698,61; beban pokok krim 82.241.326,24; saldo akhir 13.039.394,87. Pendapatan krim = 3.329,80 × 27.000 = **89.904.482,96**; beban olah dan jual 8% = 7.192.358,64.

**Overhead E3 (K-29..K-32).**
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap |
|---|---|---|---|---|
| SDM tidak langsung | 33.517.484,00 | 6.703.496,80 | 26.813.987,20 | 26.813.987,20 |
| staf pabrik | 41.041.616,00 | 0,00 | 41.041.616,00 | 41.041.616,00 |
| penyusutan pabrik | 36.613.377,03 | 0,00 | 36.613.377,03 | 36.613.377,03 |
| listrik pabrik | 16.241.202,00 | 9.744.721,20 | 6.496.480,80 | 6.496.480,80 |
| air dan utilitas | 7.105.525,88 | 3.552.762,94 | 3.552.762,94 | 3.552.762,94 |
| pemeliharaan mesin | 9.135.676,12 | 3.654.270,45 | 5.481.405,67 | 5.481.405,67 |
| pemeliharaan bangunan | 3.045.225,38 | 0,00 | 3.045.225,38 | 3.045.225,38 |
| rumah tangga pabrik | 2.537.687,81 | 0,00 | 2.537.687,81 | 2.537.687,81 |
| mutu dan sanitasi | 9.135.676,12 | 2.740.702,84 | 6.394.973,29 | 6.394.973,29 |
| asuransi pabrik | 2.537.687,81 | 0,00 | 2.537.687,81 | 2.537.687,81 |
Bagian mengikuti kegiatan = (30.000 + 9.000 + 12.000) × jam mesin 886,39 × indeks = 45.887.581,00. Beban kapasitas menganggur E3 = 0,00.

**Biaya produksi dan barang jadi E3 (K-33..K-35).** Upah langsung = biaya SDM LANGSUNG 330.792.861,64 × 0,55 menurut jam orang.
| Produk | Bahan | Upah | Energi | Overhead | − Kredit krim | Biaya produksi | WIP akhir | Biaya selesai | Rata-rata/liter | Beban pokok | Afkir | Saldo jadi akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| susu pasteurisasi dan yoghurt | 456.670.618,78 | 80.743.923,46 | 7.529.303,31 | 86.604.147,27 | 40.046.131,33 | 591.501.861,50 | 19.080.705,21 | 587.898.379,09 | 15.966,69 | 598.750.755,30 | 1.026.429,87 | 77.258.161,97 |
| susu UHT dan kental | 576.385.701,26 | 101.192.150,45 | 12.616.276,87 | 120.194.591,88 | 41.260.917,27 | 769.127.803,18 | 24.810.574,30 | 766.505.427,27 | 12.430,49 | 793.065.252,23 | 679.770,22 | 204.662.000,58 |
Beban pokok E3 (K-37) = 1.391.816.007,53 + idle 0,00 + afkir 1.706.200,08 + krim 82.241.326,24 = **1.475.763.533,85**.

### E2 lini minuman

| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| teh dan minuman siap minum | ritel modern | 52.000 × 7.800 = 405.600.000,00 | 36.504.000,00 | 1.622.400,00 | 2.952.768,00 | 364.520.832,00 |
| teh dan minuman siap minum | distributor dan pasar tradisional | 54.000 × 7.000 = 378.000.000,00 | 41.580.000,00 | 0,00 | 0,00 | 336.420.000,00 |
| teh dan minuman siap minum | horeka dan institusi | 17.000 × 7.200 = 122.400.000,00 | 4.896.000,00 | 0,00 | 0,00 | 117.504.000,00 |
| teh dan minuman siap minum | daring | 5.000 × 8.200 = 41.000.000,00 | 2.460.000,00 | 0,00 | 0,00 | 38.540.000,00 |
| sari buah | ritel modern | 17.500 × 15.500 = 271.250.000,00 | 24.412.500,00 | 1.085.000,00 | 2.962.050,00 | 242.790.450,00 |
| sari buah | distributor dan pasar tradisional | 11.000 × 14.000 = 154.000.000,00 | 16.940.000,00 | 0,00 | 1.370.600,00 | 135.689.400,00 |
| sari buah | horeka dan institusi | 8.500 × 14.500 = 123.250.000,00 | 4.930.000,00 | 0,00 | 0,00 | 118.320.000,00 |
| sari buah | daring | 2.500 × 16.000 = 40.000.000,00 | 2.400.000,00 | 0,00 | 0,00 | 37.600.000,00 |
| air minum dalam kemasan | ritel modern | 70.000 × 3.000 = 210.000.000,00 | 18.900.000,00 | 840.000,00 | 0,00 | 190.260.000,00 |
| air minum dalam kemasan | distributor dan pasar tradisional | 105.000 × 2.600 = 273.000.000,00 | 30.030.000,00 | 0,00 | 0,00 | 242.970.000,00 |
| air minum dalam kemasan | horeka dan institusi | 52.000 × 2.700 = 140.400.000,00 | 5.616.000,00 | 0,00 | 0,00 | 134.784.000,00 |

| Produk | Stok awal | Jual | Target | Dihapus | Produksi | Stok akhir | Input produksi | masuk pencampuran sirup | masuk pengisian minuman | masuk pengemasan minuman |
|---|---|---|---|---|---|---|---|---|---|---|
| teh dan minuman siap minum | 54.857,14 | 128.000,00 | 49.548,39 | 219,43 | 122.910,67 | 49.548,39 | 125.404,87 | 125.404,87 | 124.777,85 | 123.280,51 |
| sari buah | 21.160,71 | 39.500,00 | 19.112,90 | 169,29 | 37.621,47 | 19.112,90 | 38.696,32 | 38.696,32 | 38.386,75 | 37.772,56 |
| air minum dalam kemasan | 56.750,00 | 227.000,00 | 51.258,06 | 56,75 | 221.564,81 | 51.258,06 | 223.348,93 | 0,00 | 223.348,93 | 222.008,83 |

| Stasiun | Jam tersedia | Jam mesin | Utilisasi | Kekurangan jam | Jam/shift | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| pencampuran sirup | 197,60 | 122,61 | 0.620496 | 0,00 | 197,60 | 0 | 0,00 |
| pengisian minuman | 382,72 | 388,17 | 1.014247 | 5,45 | 382,72 | 1 | 21.000.000,00 |
| pengemasan minuman | 399,36 | 107,60 | 0.269420 | 0,00 | 199,68 | 0 | 0,00 |
Faktor serap E2 = min(1; 1.014247 ÷ 0,80) = 1.000000.

| Bahan | Harga landed | Stok awal | Pemakaian | Target | Beli | Beli Rp | Rata-rata | Pemakaian Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| gula dan pemanis | 14.371,86 | 8.787,72 | 12.302,80 | 7.937,29 | 11.452,38 | 164.591.958,10 | 14.057,43 | 172.945.819,92 | 111.577.948,34 |
| konsentrat dan perisa | 96.693,39 | 1.781,11 | 1.662,37 | 1.608,75 | 1.490,00 | 144.073.565,92 | 96.639,09 | 160.649.912,84 | 155.467.657,58 |
| air proses dan bahan curah | 35,00 | 13.796,25 | 386.294,91 | 12.461,13 | 384.959,79 | 13.473.592,73 | 35,00 | 13.520.321,96 | 436.139,42 |
| kemasan primer minuman | 617,17 | 493.448,97 | 552.662,85 | 445.695,85 | 504.909,72 | 311.616.000,13 | 615,62 | 340.231.711,08 | 274.380.412,16 |
| karton minuman | 3.939,70 | 15.163,00 | 16.982,56 | 13.695,62 | 15.515,18 | 61.125.120,47 | 3.938,06 | 66.878.347,66 | 53.934.151,34 |

Overhead E2: sepuluh pool (dasar) SDM tidak langsung 27.423.396,00, staf pabrik 33.579.504,00, penyusutan pabrik 29.956.399,39, listrik pabrik 12.180.901,50, air dan utilitas 9.135.676,12, pemeliharaan mesin 7.105.525,88, pemeliharaan bangunan 2.537.687,81, rumah tangga pabrik 2.030.150,25, mutu dan sanitasi 5.075.375,62, asuransi pabrik 2.030.150,25; bagian mengikuti kegiatan (25.000 + 10.000 + 8.000) × jam mesin 618,38 × indeks = 26.991.102,61; idle E2 0,00.

Upah langsung E2 (K-133): SDM LANGSUNG × 0,45 = 148.856.787,74; butir 1 upah harian dan borongan E2 = 24.088.767,85; butir 2 biaya shift E2 = 21.000.000,00; butir 3 sisa = 103.768.019,89 menurut jam orang.
| Produk | Butir 1 | Butir 2 | Butir 3 | Upah | Bahan | Energi | Overhead | Biaya produksi | WIP akhir | Rata-rata/liter | Beban pokok | Afkir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| teh dan minuman siap minum | 8.218.237,32 | 7.425.484,05 | 45.398.746,44 | 61.042.467,82 | 340.122.440,95 | 6.583.475,79 | 67.089.220,35 | 474.837.604,92 | 7.658.671,05 | 3.879,11 | 496.526.233,63 | 851.187,83 |
| sari buah | 2.704.654,76 | 2.699.723,71 | 17.710.001,69 | 23.114.380,17 | 256.644.501,22 | 2.647.233,93 | 25.791.355,86 | 308.197.471,18 | 4.970.926,95 | 8.199,89 | 323.895.609,84 | 1.388.124,04 |
| air minum dalam kemasan | 13.165.875,76 | 10.874.792,24 | 40.659.271,75 | 64.699.939,76 | 157.459.171,28 | 6.535.313,65 | 65.165.293,21 | 293.859.717,90 | 2.369.836,43 | 1.333,46 | 302.696.410,94 | 75.674,10 |
Beban pokok E2 (K-137) = 1.123.118.254,41 + idle 0,00 + afkir 2.314.985,97 = **1.125.433.240,38**.

### Lapis umum

**SDM (K-51..K-58).**
| Kelompok | Orang | Dasar upah | Gaji | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 34 | 5.145.000,00 | 192.423.000,00 | 91.302.029,64 | 14.577.500,00 | 14.577.500,00 | 17.912.832,00 | 330.792.861,64 | 45.762.101,56 | 5.778.332,90 | 0,00 |
| TIDAK_LANGSUNG | 10 | 4.620.000,00 | 48.510.000,00 | 0,00 | 3.850.000,00 | 3.850.000,00 | 4.730.880,00 | 60.940.880,00 | 7.824.193,55 | 1.526.090,32 | 0,00 |
| STAF_PABRIK | 7 | 8.400.000,00 | 58.800.000,00 | 0,00 | 4.900.000,00 | 4.900.000,00 | 6.021.120,00 | 74.621.120,00 | 9.483.870,97 | 1.942.296,77 | 0,00 |
| JUAL | 9 | 6.300.000,00 | 56.700.000,00 | 0,00 | 4.725.000,00 | 4.725.000,00 | 5.806.080,00 | 71.956.080,00 | 9.145.161,29 | 1.872.929,03 | 0,00 |
| UMUM | 7 | 10.500.000,00 | 73.500.000,00 | 0,00 | 6.125.000,00 | 6.125.000,00 | 7.456.400,00 | 93.206.400,00 | 11.854.838,71 | 2.405.290,32 | 0,00 |
Upah harian LANGSUNG = E3 21.013.261,80 + shift E3 25.200.000,00 + E2 24.088.767,85 + shift E2 21.000.000,00 = 91.302.029,64.

**Laba rugi (K-100, K-142).**
- Pendapatan bersih = neto E3 1.881.667.040,00 + neto E2 1.959.398.682,00 + krim 89.904.482,96 − internal 91.798.375,00 = **3.839.171.829,96**
- Beban pokok = E3 1.475.763.533,85 + E2 1.125.433.240,38 − internal 91.798.375,00 = **2.509.398.399,23**; laba kotor 1.329.773.430,73
- Beban penjualan = kirim 114.147.000,00 + komisi 38.030.094,00 + promosi 60.904.507,50 + listing 25.000.000,00 + SDM JUAL 71.956.080,00 + penyusutan JUAL 0,00 + beban kerugian piutang 16.588.825,79 + beban krim 7.192.358,64 = **333.818.865,92**
- Beban umum = GA 30.959.791,31 + SDM UMUM 93.206.400,00 + penyusutan UMUM 1.944.444,44 + imbalan 8.000.000,00 + amortisasi prepaid 3.750.000,00 = **137.860.635,76**
- Lain-lain = laba (rugi) pelepasan -19.375.000,00 + lain-lain 0,00 = **-19.375.000,00**; laba usaha **838.718.929,04**; penyusutan total 68.514.220,86; EBITDA 907.233.149,90
- Beban keuangan = bunga KI 1.930.000.000,00 × 1% = 19.300.000,00 + bunga RK 0,00 × 1,25% = 0,00 + bunga sewa 6.136.746,34 − pendapatan bunga 700.000,00 = **24.736.746,34**
- Laba sebelum pajak **813.982.182,71**; PKP kumulatif 1.993.353.523,66; PPh tahun berjalan × 22% = 438.537.775,20; beban PPh bulan ini **180.176.080,20**; laba bersih **633.806.102,51**

**Pajak tidak langsung (K-80..K-82).**
- PPN keluaran = (dasar kanal 3.749.267.347,00 + krim 89.904.482,96) × 11% = 422.308.901,30
- Pembelian bersih = E3 1.010.772.007,43 + E2 694.880.237,36 − internal 91.798.375,00 = 1.613.853.869,79; dasar non-bahan = GA 30.959.791,31 + overhead tunai engine 198.624.435,72 + kirim + promosi + listing + beban krim = 436.828.093,17; capex 0,00
- PPN masukan = (1.613.853.869,79 + 436.828.093,17 + 0,00) × 11% × 90% = 203.017.514,33; setoran 64.029.571,00
- Saldo PPN = 64.029.571,00 + 422.308.901,30 − 203.017.514,33 − 64.029.571,00 = **219.291.386,96**; utang PPh = 168.361.695,01 + 180.176.080,20 − 45.000.000,00 = **303.537.775,20**

**Modal kerja dan neraca (K-90..K-96, K-102).**
- Piutang per kanal: ritel modern 1.619.469.522,00 × 1,11 × 45 ÷ 31 = 2.609.435.568,51; distributor dan pasar tradisional 1.274.939.700,00 × 1,11 × 30 ÷ 31 = 1.369.532.000,32; horeka dan institusi 646.003.125,00 × 1,11 × 30 ÷ 31 = 693.932.389,11; daring 208.855.000,00 × 1,11 × 7 ÷ 31 = 52.348.495,16
- Persediaan = bahan E3 251.200.920,13 + bahan E2 595.796.308,84 + WIP 58.890.713,94 + barang jadi 699.198.350,54 + krim 13.039.394,87 = 1.618.125.688,32
- Aset modal kerja = piutang 4.725.248.453,11 − cadangan 64.155.724,00 + persediaan + prepaid 33.750.000,00 = **6.312.968.417,43**
- Liabilitas modal kerja = utang bahan 1.144.274.453,48 + utang lain 309.725.209,29 + akrual 37.029.714,04 + THR 0,00 + gaji 84.070.166,07 + BPJS 13.524.939,35 + bonus 102.532.500,00 + imbalan 354.000.000,00 + PPh 303.537.775,20 + PPN 219.291.386,96 = **2.567.986.144,40**
- Aset tetap: harga 4.920.000.000,00 − akumulasi 1.655.333.333,33 + AdP 0,00; aset hak guna 590.035.081,08; liabilitas sewa 589.811.380,25
- **Jumlah aset 13.001.683.273,10 = liabilitas 5.052.797.524,65 + ekuitas 7.948.885.748,45** (saldo laba 5.065.079.645,94 + 633.806.102,51 − dividen 250.000.000,00 = 5.448.885.748,45)

**Arus kas (K-71, K-103).**
- Operasi = laba bersih 633.806.102,51 + penyusutan 68.514.220,86 − laba pelepasan -19.375.000,00 − kenaikan aset MK (6.312.968.417,43 − 5.264.731.290,01) + kenaikan liabilitas MK (2.567.986.144,40 − 2.644.764.445,78) = **-403.320.105,42**
- Investasi = hasil jual 330.000.000,00 − capex 0,00 = **330.000.000,00**; pendanaan sebelum revolver = − angsuran 35.000.000,00 − pokok sewa 23.863.253,66 − dividen 250.000.000,00 = **-308.863.253,66**
- Kas sebelum revolver = 3.216.196.467,01 + -403.320.105,42 + 330.000.000,00 + -308.863.253,66 = 2.834.013.107,92; kas minimum 600.000.000,00; penarikan (pelunasan) revolver 0,00; pendanaan **-308.863.253,66**; kas akhir **2.834.013.107,92** (cek metode langsung 2.834.013.107,92)

## 4. Pemeriksaan

| Bulan | Butir | Nilai |
|---|---|---|
| - | tb_awal jumlah nol | 0,000000 |
| - | neraca pembuka seimbang | 0,000000 |
| 2027-01 | aset - liab - ekuitas | 0,000000 |
| 2027-01 | kas tak langsung - kas langsung | 0,000000 |
| 2027-01 | kas awal + arus bersih - kas akhir | 0,000000 |
| 2027-01 | alokasi overhead E3 habis | 0,000000 |
| 2027-01 | alokasi overhead E2 habis | 0,000000 |
| 2027-01 | upah E2 utuh | 0,000000 |
| 2027-01 | upah E3 utuh | 0,000000 |
| 2027-01 | mutasi bahan E3 susu segar | 0,000000 |
| 2027-01 | mutasi bahan E3 kultur dan bahan penstabil | 0,000000 |
| 2027-01 | mutasi bahan E3 gula dan perisa susu | 0,000000 |
| 2027-01 | mutasi bahan E3 kemasan primer susu | 0,000000 |
| 2027-01 | mutasi bahan E3 karton dan palet susu | 0,000000 |
| 2027-01 | mutasi krim | 0,000000 |
| 2027-01 | mutasi liter jadi susu pasteurisasi dan yoghurt | 0,000000 |
| 2027-01 | mutasi liter jadi susu UHT dan kental | 0,000000 |
| 2027-01 | mutasi liter jadi teh dan minuman siap minum | 0,000000 |
| 2027-01 | mutasi liter jadi sari buah | 0,000000 |
| 2027-01 | mutasi liter jadi air minum dalam kemasan | 0,000000 |
| 2027-02 | aset - liab - ekuitas | 0,000000 |
| 2027-02 | kas tak langsung - kas langsung | 0,000000 |
| 2027-02 | kas awal + arus bersih - kas akhir | 0,000000 |
| 2027-02 | alokasi overhead E3 habis | 0,000000 |
| 2027-02 | alokasi overhead E2 habis | 0,000000 |
| 2027-02 | upah E2 utuh | 0,000000 |
| 2027-02 | upah E3 utuh | 0,000000 |
| 2027-02 | mutasi bahan E3 susu segar | 0,000000 |
| 2027-02 | mutasi bahan E3 kultur dan bahan penstabil | 0,000000 |
| 2027-02 | mutasi bahan E3 gula dan perisa susu | 0,000000 |
| 2027-02 | mutasi bahan E3 kemasan primer susu | 0,000000 |
| 2027-02 | mutasi bahan E3 karton dan palet susu | 0,000000 |
| 2027-02 | mutasi krim | 0,000000 |
| 2027-02 | mutasi liter jadi susu pasteurisasi dan yoghurt | 0,000000 |
| 2027-02 | mutasi liter jadi susu UHT dan kental | 0,000000 |
| 2027-02 | mutasi liter jadi teh dan minuman siap minum | 0,000000 |
| 2027-02 | mutasi liter jadi sari buah | 0,000000 |
| 2027-02 | mutasi liter jadi air minum dalam kemasan | 0,000000 |
| 2027-03 | aset - liab - ekuitas | 0,000000 |
| 2027-03 | kas tak langsung - kas langsung | 0,000000 |
| 2027-03 | kas awal + arus bersih - kas akhir | 0,000000 |
| 2027-03 | alokasi overhead E3 habis | 0,000000 |
| 2027-03 | alokasi overhead E2 habis | 0,000000 |
| 2027-03 | upah E2 utuh | 0,000000 |
| 2027-03 | upah E3 utuh | 0,000000 |
| 2027-03 | mutasi bahan E3 susu segar | 0,000000 |
| 2027-03 | mutasi bahan E3 kultur dan bahan penstabil | 0,000000 |
| 2027-03 | mutasi bahan E3 gula dan perisa susu | 0,000000 |
| 2027-03 | mutasi bahan E3 kemasan primer susu | 0,000000 |
| 2027-03 | mutasi bahan E3 karton dan palet susu | 0,000000 |
| 2027-03 | mutasi krim | 0,000000 |
| 2027-03 | mutasi liter jadi susu pasteurisasi dan yoghurt | 0,000000 |
| 2027-03 | mutasi liter jadi susu UHT dan kental | 0,000000 |
| 2027-03 | mutasi liter jadi teh dan minuman siap minum | 0,000000 |
| 2027-03 | mutasi liter jadi sari buah | 0,000000 |
| 2027-03 | mutasi liter jadi air minum dalam kemasan | 0,000000 |

## 5. Akun TB `BIAYA_DISERAP` (revisi 11, O.2)

Isi per bulan = jumlah atas semua produk kedua engine dari upah langsung + energi proses + overhead per produk. Tanpa bahan, kredit krim, perubahan barang dalam proses, dan beban menganggur. Kredit, ditulis negatif, kumulatif.

| Bulan | E3 upah | E3 energi | E3 overhead | E2 upah | E2 energi | E2 overhead | Isi bulan itu | Uji jalan kedua (O.2, Pemeriksaan) | Saldo `AKUN:BIAYA_DISERAP` |
|---|---|---|---|---|---|---|---|---|---|
| 2027-01 | 152.187.018,19 | 16.585.264,56 | 180.915.498,76 | 124.516.651,25 | 12.614.120,30 | 138.038.132,92 | 624.856.685,98 | 624.856.685,98 | **-624.856.685,98** |
| 2027-02 | 163.557.719,84 | 14.906.865,78 | 191.311.451,80 | 133.819.952,60 | 13.910.465,88 | 154.658.298,80 | 672.164.754,70 | 672.164.754,70 | **-1.297.021.440,68** |
| 2027-03 | 181.936.073,90 | 20.145.580,18 | 206.798.739,15 | 148.856.787,74 | 15.766.023,38 | 158.045.869,43 | 731.549.073,78 | 731.549.073,78 | **-2.028.570.514,46** |

Kontrol TB tiap bulan (diuji di `tulis.py`, pecahan penuh): jumlah akun neraca (saldo laba dari pos `L1.13.SALDO_LABA`) = 0; jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE`.
