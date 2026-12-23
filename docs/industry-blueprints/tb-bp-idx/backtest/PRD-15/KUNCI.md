# KUNCI PRD-15: pabrik keramik rekaan dua lini (ubin E3 dan sanitasi E2)

Disusun dari `KEBIJAKAN.md` PRD-15, `KONTRAK.md`, daftar pos (`POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, `DAFTAR-INPUT.csv`) dan masukan yang sudah ditetapkan di `masukan/` (tidak diubah). Tidak ada rumus registry, skrip mesin, isi `paket/` atau `tertutup/`, maupun keluaran mesin yang dibaca. Hitungan pendamping: `/home/claude/skenario_prd15/kunci/hitung.py` (pecahan presisi penuh); angka di dokumen ini dibulatkan untuk tampilan (titik ribuan, koma desimal), dan hanya angka akhir di `kunci.csv` yang dibulatkan ke rupiah.

## 1. Cerita bisnis

Sebuah pabrik keramik rekaan dengan dua lini dalam satu entitas. **Lini ubin (E3)** membuat ubin keramik dan ubin granit porselen (m² setara) melalui lima tahap: giling dan spray dryer, press, glasir dan dekorasi, kiln, sortir. Sortir menghasilkan ubin grade kedua dan afal sebagai produk ikutan. Stok barang jadi awal ubin besar, sehingga produksi Januari rendah dan press menganggur (beban kapasitas menganggur); Februari press kurang jam dan satu shift tambahan dibuka. **Lini sanitasi (E2)** membuat kloset, wastafel dan perlengkapan, serta paket kloset dan ubin proyek (buah) melalui slip casting, pengeringan, glasir, pembakaran, dan sortir; unit reject sebagian dijual sebagai produk KW. Paket proyek memakai 3 m² ubin lantai yang dibeli dari lini ubin pada harga transfer neto Rp49.600/m² (penjualan internal yang dieliminasi). Sortir sanitasi membuka shift tambahan Februari dan Maret.

Lapis umum: biaya SDM pabrik dan penyusutan pabrik dibagi 60% ke E3 dan 40% ke E2. Kiln sanitasi baru dibangun Januari–Februari dan siap Februari; gudang barang jadi disewa mulai Februari (PSAK 116); truk pengiriman dijual Maret dengan rugi kecil; THR dibayar Maret; dividen Rp600 juta di Maret. Kas lebih di Januari melunasi rekening koran; Maret kas turun ke bawah minimum dan rekening koran ditarik lagi. Skenario dasar, tanpa valas.

## 2. Angka masukan dalam bahasa biasa

| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 25 | 1.005000000 | 1.0500 |
| 2027-02 | 28 | 5 | 23 | 1.010025000 | 1.0500 |
| 2027-03 | 31 | 5 | 26 | 1.015075125 | 1.0500 |

### Penjualan E3 (m²) dan E2 (buah)
| Engine | Produk | Kanal | Volume Jan / Feb / Mar | Harga | Potongan | Klaim | Retur |
|---|---|---|---|---|---|---|---|
| E3 | ubin keramik | toko bangunan dan distributor | 30.000,00 / 24.000,00 / 33.600,00 | 62.000 | 12% | 0% | 1% |
| E3 | ubin keramik | proyek dan pengembang | 12.000,00 / 9.600,00 / 13.400,00 | 62.000 | 6% | 0% | 0% |
| E3 | ubin keramik | transfer ke lini sanitasi | 1.016,92 / 1.270,48 / 1.355,60 | 62.000 | 20% | 0% | 0% |
| E3 | ubin granit porselen | toko bangunan dan distributor | 7.000,00 / 5.600,00 / 7.800,00 | 115.000 | 12% | 0% | 0.6% |
| E3 | ubin granit porselen | proyek dan pengembang | 5.000,00 / 4.000,00 / 5.600,00 | 115.000 | 6% | 0.5% | 0.4% |
| E2 | kloset | toko bangunan dan distributor | 1.400 / 1.120 / 1.570 | 620.000 | 10% | 0% | 0.8% |
| E2 | kloset | proyek dan pengembang | 700 / 560 / 780 | 590.000 | 5% | 0.4% | 0% |
| E2 | wastafel dan perlengkapan | toko bangunan dan distributor | 1.200 / 960 / 1.340 | 280.000 | 10% | 0% | 1% |
| E2 | wastafel dan perlengkapan | proyek dan pengembang | 500 / 400 / 560 | 265.000 | 5% | 0% | 0% |
| E2 | paket kloset dan ubin proyek | proyek dan pengembang | 400 / 300 / 480 | 900.000 | 5% | 0.4% | 0% |

Harga ubin = harga dasar seri × (1 + premi): keramik 62.000 × 1 = 62.000; granit 100.000 × 1,15 = 115.000, sama untuk semua kanal (K-10). Kanal transfer: potongan 20%, harga neto 49.600/m², porsi internal 1 (tanpa piutang, tanpa PPN keluaran). Ongkos kirim per unit: toko 1.800, proyek 2.500; komisi toko 1,5%; promosi dasar Rp220 juta × indeks inflasi; listing toko Rp20 juta/bulan. Hari piutang toko 40, proyek 45; cadangan 1,5% dan 2%.

### Produksi E3
| Produk | Rendemen giling / press / glasir / kiln / sortir | Hilir giling (hasil kali) | Hari stok jadi | Hari WIP |
|---|---|---|---|---|
| ubin keramik | 0.94 / 0.98 / 0.99 / 0.985 / 0.928 | 0.833629991 | 20 | 1.0 |
| ubin granit porselen | 0.93 / 0.97 / 0.995 / 0.98 / 0.913 | 0.803109229 | 20 | 1.5 |

| Tahap | Shift | Henti | Basis upah | Jam mesin/m² (keramik; granit) | Jam orang/m² (keramik; granit) |
|---|---|---|---|---|---|
| giling dan spray dryer | 3 | 5% | BULANAN | 0.0035; 0.0042 | 0.0012; 0.0014 |
| press | 2 | 8% | BULANAN | 0.0054; 0.0074 | 0.001; 0.0012 |
| glasir dan dekorasi | 2 | 6% | JAM | 0.0045; 0.0045 | 0.0018; 0.002 |
| kiln | 3 | 5% | BULANAN | 0.0066; 0.0083 | 0.0008; 0.001 |
| sortir | 2 | 4% | BORONG | 0.0042; 0.005 | 0.003; 0.0036 |

### Produksi E2
| Produk | Reject slip / kering / glasir / bakar / sortir | Faktor hilir slip | Daur slip | KW porsi × harga | Hari stok jadi | Hari WIP |
|---|---|---|---|---|---|---|
| kloset | 4% / 5% / 2% / 6% / 3% | 0.814930368 | 6% | 35% × 380.000 | 20 | 4 |
| wastafel dan perlengkapan | 3% / 3% / 1.5% / 4% / 2% | 0.871920739 | 4.5% | 30% × 140.000 | 20 | 3 |
| paket kloset dan ubin proyek | 4% / 5% / 2% / 6% / 2% | 0.823331712 | 6% | 35% × 380.000 | 10 | 4 |

### Bahan
| Engine | Bahan | Harga landed Jan / Feb / Mar | Harga bahan Jan / Feb / Mar | Hari stok | Stok awal | Nilai awal |
|---|---|---|---|---|---|---|
| E3 | tanah liat | 390,00 / 390,00 / 390,00 | 402,06 / 402,06 / 402,06 | 25 | 950.000 | 380.000.000 |
| E3 | feldspar | 950,00 / 950,00 / 990,00 | 959,60 / 959,60 / 1.000,00 | 30 | 330.000 | 313.500.000 |
| E3 | pasir silika dan frit | 1.210,00 / 1.210,00 / 1.210,00 | 1.222,22 / 1.222,22 / 1.222,22 | 30 | 190.000 | 233.700.000 |
| E3 | glasir | 9.020,00 / 9.020,00 / 9.020,00 | 9.020,00 / 9.020,00 / 9.020,00 | 20 | 26.000 | 232.700.000 |
| E3 | tinta digital | 180.000,00 / 180.000,00 / 180.000,00 | 180.000,00 / 180.000,00 / 180.000,00 | 30 | 550 | 99.000.000 |
| E3 | kemasan dan karton ubin | 3.450,00 / 3.450,00 / 3.450,00 | 3.450,00 / 3.450,00 / 3.450,00 | 15 | 24.000 | 82.800.000 |
| E2 | slip tanah liat dan kaolin | 918,37 / 918,37 / 948,98 | 918,37 / 918,37 / 948,98 | 25 | 60.000 | 54.900.000 |
| E2 | feldspar dan silika sanitasi | 1.696,97 / 1.696,97 / 1.696,97 | 1.696,97 / 1.696,97 / 1.696,97 | 30 | 24.000 | 40.800.000 |
| E2 | glasir sanitasi | 14.950,00 / 14.950,00 / 14.950,00 | 14.950,00 / 14.950,00 / 14.950,00 | 20 | 3.000 | 45.000.000 |
| E2 | cetakan gips | 1.500.000,00 / 1.500.000,00 / 1.500.000,00 | 1.500.000,00 / 1.500.000,00 / 1.500.000,00 | 30 | 45 | 67.500.000 |
| E2 | kemasan sanitasi | 22.500,00 / 22.500,00 / 22.500,00 | 22.500,00 / 22.500,00 / 22.500,00 | 15 | 1.600 | 36.000.000 |
| E2 | ubin lantai paket proyek | 49.600,00 / 49.600,00 / 49.600,00 | 49.600,00 / 49.600,00 / 49.600,00 | 10 | 400 | 19.840.000 |

Harga bahan E3 = harga landed ÷ (1 − susut terima) (K-25); harga landed E2 sudah dibagi susut (K-125). Resep body E3 per m² masuk: ubin keramik tanah liat 11.16, feldspar 4.32, pasir silika dan frit 2.52; ubin granit porselen tanah liat 9.9, feldspar 8.36, pasir silika dan frit 3.74; porsi daur ulang body keramik 0.026, granit 0.036. Resep E2 per unit dituang (dikali 1 − daur slip): kloset slip tanah liat dan kaolin 17.28, feldspar dan silika sanitasi 6.72, glasir sanitasi 1.3, cetakan gips 0.0111111, kemasan sanitasi 1; wastafel dan perlengkapan slip tanah liat dan kaolin 7.2, feldspar dan silika sanitasi 2.8, glasir sanitasi 0.6, cetakan gips 0.00909091, kemasan sanitasi 1; paket kloset dan ubin proyek slip tanah liat dan kaolin 17.28, feldspar dan silika sanitasi 6.72, glasir sanitasi 1.3, cetakan gips 0.0111111, kemasan sanitasi 1; ubin lantai 3 m² per paket bagus (basis BAGUS).

### SDM, aset, pendanaan, pajak
| Kelompok | Orang | Gaji pokok + tunjangan | Lembur | Dasar upah (× 1,05) |
|---|---|---|---|---|
| LANGSUNG | 70 | 4.700.000 | 10% | 4.935.000 |
| TIDAK_LANGSUNG | 16 | 4.400.000 | 5% | 4.620.000 |
| STAF_PABRIK | 10 | 8.000.000 | 0% | 8.400.000 |
| JUAL | 20 | 6.000.000 | 0% | 6.300.000 |
| UMUM | 14 | 10.000.000 | 0% | 10.500.000 |

THR dan bonus faktor 1 (diakru 1/12 per bulan; THR dibayar Maret, bonus Desember). BPJS: Kesehatan 4% (batas 12 juta), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10 juta). Utang gaji 5 hari, utang BPJS 10 hari, akrual 5 hari, hari utang bahan dan utang lain 20. Tarif jam harian 24.000; borongan sortir ubin 450/m², slip casting 9.000/unit keluar. Aset: lini press dan kiln (16 miliar, umur 180 bulan, mulai 2021-01), kiln sanitasi baru (capex 700 juta Januari + 450 juta Februari, siap Februari, sisa 100 juta, umur 120), truk pengiriman (900 juta, sisa 150 juta, umur 96, dijual Maret Rp520 juta), peralatan kantor (90 juta, umur 36). Sewa gudang 45 juta/bulan 24 bulan, diskonto 12%/tahun, mulai Februari. Kredit investasi 6 miliar 12% (angsuran 110 juta/bulan); rekening koran 600 juta 15%, plafon 3 miliar, kas minimum 1,2 miliar. PPN 11%, porsi PPN masukan 90%; PPh 22%, koreksi fiskal 8 juta/bulan, PPh 25 110 juta/bulan. Biaya dibayar di muka: saldo awal 24 juta (÷ 12 bulan) dan bayar 48 juta Januari (÷ 12 bulan).

## 3.1 Langkah hitung Januari 2027

### E3: rencana produksi, rendemen, kapasitas (K-20..K-23)
- **ubin keramik**: jual 43.016,92 m²; target stok = jual bulan berikut 34.870,48 × 20 ÷ 31 = 22.497,09; produksi = 43.016,92 + 22.497,09 − 32.400,00 = **33.114,01**; input produksi = produksi ÷ 0.833629991 = **39.722,67**; masuk sortir 35.683,20; stok akhir 22.497,09.
- **ubin granit porselen**: jual 12.000,00 m²; target stok = jual bulan berikut 9.600,00 × 20 ÷ 31 = 6.193,55; produksi = 12.000,00 + 6.193,55 − 9.000,00 = **9.193,55**; input produksi = produksi ÷ 0.803109229 = **11.447,44**; masuk sortir 10.069,60; stok akhir 6.193,55.

| Tahap | Jam tersedia | Jam mesin | Utilisasi |
|---|---|---|---|
| giling dan spray dryer | 570,00 | 187,11 | 0,328261 |
| press | 368,00 | 280,41 | 0,761993 |
| glasir dan dekorasi | 376,00 | 211,14 | 0,561534 |
| kiln | 570,00 | 324,38 | 0,569086 |
| sortir | 384,00 | 200,22 | 0,521400 |

Utilisasi penentu E3 = 0,761993; faktor serap = min(1; 0,761993 ÷ 0,85) = **0,896463**. Shift tambahan press: kekurangan jam 0,00 ÷ jam per shift 184,00 → dibuka 0 → biaya 0,00.

### E3: ikutan (K-23a, K-23b, K-15)
- **ubin grade kedua**: terbentuk 2.388,34 m² × NRV 30.400,00 = 72.605.417,13; target stok 2.180,98; terjual = 2.500,00 + 2.388,34 − 2.180,98 = 2.707,36; nilai rata-rata = (75.000.000,00 + 72.605.417,13) ÷ (2.500,00 + 2.388,34) = 30.195,43; beban pokok 81.749.785,82; pendapatan 2.707,36 × 32.000 = 86.635.395,61; beban olah jual 5% = 4.331.769,78; saldo akhir 65.855.631,31.
- **afal dan pecahan**: terbentuk 477,67 m² × NRV 1.200,00 = 573.200,66; target stok 218,10; terjual = 300,00 + 477,67 − 218,10 = 559,57; nilai rata-rata = (360.000,00 + 573.200,66) ÷ (300,00 + 477,67) = 1.200,00; beban pokok 671.483,06; pendapatan 559,57 × 1.500 = 839.353,83; beban olah jual 20% = 167.870,77; saldo akhir 261.717,60.
- Kredit ikutan: ubin keramik 54.666.657,92; ubin granit porselen 18.511.959,86.

### E3: bahan (K-24..K-27)
| Bahan | Pakai | Target stok | Beli | Harga | Beli Rp | Harga rata-rata | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| tanah liat | 546.439,16 | 623.860,81 | 220.299,97 | 402,06 | 88.574.216,46 | 400,39 | 218.787.752,61 | 249.786.463,86 |
| feldspar | 260.692,67 | 356.957,11 | 287.649,77 | 959,60 | 276.027.559,80 | 954,47 | 248.823.067,14 | 340.704.492,67 |
| pasir silika dan frit | 138.770,65 | 190.053,45 | 138.824,10 | 1.222,22 | 169.673.904,34 | 1.226,72 | 170.232.227,20 | 233.141.677,14 |
| glasir | 21.644,75 | 19.772,85 | 15.417,60 | 9.020,00 | 139.066.741,61 | 8.976,06 | 194.284.518,46 | 177.482.223,15 |
| tinta digital | 375,23 | 513,91 | 339,14 | 180.000,00 | 61.045.884,68 | 180.000,00 | 67.542.234,44 | 92.503.650,25 |
| kemasan dan karton ubin | 31.665,92 | 21.686,17 | 29.352,09 | 3.450,00 | 101.264.723,73 | 3.450,00 | 109.247.440,68 | 74.817.283,05 |

### E3: overhead, upah, biaya produk (K-28..K-37)
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 58.503.244,80 | 11.700.648,96 | 46.802.595,84 | 41.956.787,54 | 0,00 |
| staf pabrik | 63.960.960,00 | 0,00 | 63.960.960,00 | 57.338.623,25 | 0,00 |
| penyusutan pabrik | 53.333.333,33 | 0,00 | 53.333.333,33 | 47.811.350,96 | 0,00 |
| listrik pabrik | 48.240.000,00 | 24.120.000,00 | 24.120.000,00 | 21.622.683,47 | 18.139.072,33 |
| air dan utilitas | 14.070.000,00 | 7.035.000,00 | 7.035.000,00 | 6.306.616,01 | 3.627.814,47 |
| pemeliharaan mesin | 36.180.000,00 | 14.472.000,00 | 21.708.000,00 | 19.460.415,13 | 24.185.429,77 |
| pemeliharaan bangunan | 8.040.000,00 | 0,00 | 8.040.000,00 | 7.207.561,16 | 0,00 |
| rumah tangga pabrik | 7.035.000,00 | 0,00 | 7.035.000,00 | 6.306.616,01 | 0,00 |
| mutu dan laboratorium | 14.070.000,00 | 2.814.000,00 | 11.256.000,00 | 10.090.585,62 | 0,00 |
| asuransi pabrik | 9.045.000,00 | 0,00 | 9.045.000,00 | 8.108.506,30 | 0,00 |

Beban kapasitas menganggur E3 = jumlah (tetap − terserap) = **26.126.143,72**. Upah harian dan borongan E3 = 22.170.624,31 (jam orang glasir × 24.000 + m² keluar sortir × 450, × 1,05). SDM LANGSUNG total 531.507.078,91 × 0,6 = 318.904.247,34, dibagi jam orang (keramik 286,90, granit 95,98).

| Produk | Bahan | Upah | Energi | Overhead | − Kredit ikutan | Biaya produksi | WIP akhir | Biaya selesai | Biaya/m² | Beban pokok | Barang jadi akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ubin keramik | 747.068.394,54 | 238.961.865,89 | 515.220.466,18 | 247.280.112,45 | 54.666.657,92 | 1.693.864.181,12 | 54.640.780,04 | 1.694.223.401,09 | 48.115,26 | 2.069.770.253,47 | 1.082.453.147,62 |
| ubin granit porselen | 261.848.845,98 | 79.942.381,46 | 192.411.319,51 | 85.023.598,53 | 18.511.959,86 | 600.714.185,61 | 29.066.815,43 | 601.647.370,18 | 67.696,93 | 812.363.159,05 | 419.284.211,12 |

Beban pokok E3 = produk 2.882.133.412,52 + menganggur 26.126.143,72 + ikutan 82.421.268,89 = **2.990.680.825,12**. Penjualan internal (neto kanal transfer) = **50.439.244,24**.

### E2: rencana produksi, stasiun, kapasitas, KW (K-120..K-123, K-115)
- **kloset**: jual 2.100; target 1.083,87; produksi = 2.100 + 1.083,87 − 1.600,00 = **1.583,87**; unit dituang = produksi ÷ 0.814930368 = **1.943,57**; reject 359,70; KW = 359,70 × 35% × 380.000 = 47.839.441,27; stok akhir 1.083,87.
- **wastafel dan perlengkapan**: jual 1.700; target 877,42; produksi = 1.700 + 877,42 − 1.250,00 = **1.327,42**; unit dituang = produksi ÷ 0.871920739 = **1.522,41**; reject 194,99; KW = 194,99 × 30% × 140.000 = 8.189.534,95; stok akhir 877,42.
- **paket kloset dan ubin proyek**: jual 400; target 96,77; produksi = 400 + 96,77 − 150,00 = **346,77**; unit dituang = produksi ÷ 0.823331712 = **421,18**; reject 74,41; KW = 74,41 × 35% × 380.000 = 9.896.512,30; stok akhir 96,77.

| Stasiun | Jam tersedia | Jam mesin | Utilisasi |
|---|---|---|---|
| slip casting | 380,00 | 219,17 | 0,576769 |
| pengeringan dan rapikan | 388,00 | 195,17 | 0,503013 |
| glasir sanitasi | 380,00 | 226,90 | 0,597107 |
| pembakaran sanitasi | 570,00 | 366,50 | 0,642989 |
| sortir sanitasi | 194,00 | 175,15 | 0,902846 |

Utilisasi penentu E2 = 0,902846; faktor serap = **1,000000**. Shift sortir sanitasi: kekurangan 0,00 ÷ 194,00 → dibuka 0 → biaya 0,00, dibagi menurut jam mesin sortir: kloset 0,00; wastafel dan perlengkapan 0,00; paket kloset dan ubin proyek 0,00.

### E2: bahan (K-124..K-127)
| Bahan | Pakai | Target stok | Beli | Harga | Beli Rp | Harga rata-rata | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| slip tanah liat dan kaolin | 49.367,98 | 54.767,16 | 44.135,14 | 918,37 | 40.532.275,57 | 916,43 | 45.242.157,78 | 50.190.117,79 |
| feldspar dan silika sanitasi | 19.008,57 | 25.304,96 | 20.313,53 | 1.696,97 | 34.471.451,10 | 1.698,61 | 32.288.169,23 | 42.983.281,87 |
| glasir sanitasi | 3.818,50 | 3.389,46 | 4.207,96 | 14.950,00 | 62.908.952,17 | 14.970,81 | 57.165.971,99 | 50.742.980,19 |
| cetakan gips | 37,92 | 50,54 | 43,46 | 1.500.000,00 | 65.183.336,84 | 1.500.000,00 | 56.873.659,04 | 75.809.677,80 |
| kemasan sanitasi | 3.676,76 | 2.451,56 | 4.528,33 | 22.500,00 | 101.887.416,48 | 22.500,00 | 82.727.212,06 | 55.160.204,42 |
| ubin lantai paket proyek | 1.050,73 | 366,19 | 1.016,92 | 49.600,00 | 50.439.244,24 | 49.600,00 | 52.116.000,00 | 18.163.244,24 |

### E2: overhead, upah, biaya produk (K-128..K-137)
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 39.002.163,20 | 5.850.324,48 | 33.151.838,72 | 33.151.838,72 | 0,00 |
| staf pabrik | 42.640.640,00 | 0,00 | 42.640.640,00 | 42.640.640,00 | 0,00 |
| penyusutan pabrik | 35.555.555,56 | 0,00 | 35.555.555,56 | 35.555.555,56 | 0,00 |
| listrik pabrik | 22.110.000,00 | 11.055.000,00 | 11.055.000,00 | 11.055.000,00 | 10.699.311,37 |
| air dan utilitas | 10.050.000,00 | 5.025.000,00 | 5.025.000,00 | 5.025.000,00 | 2.972.030,94 |
| pemeliharaan mesin | 15.075.000,00 | 5.276.250,00 | 9.798.750,00 | 9.798.750,00 | 9.510.499,00 |
| pemeliharaan bangunan | 6.030.000,00 | 0,00 | 6.030.000,00 | 6.030.000,00 | 0,00 |
| rumah tangga pabrik | 5.025.000,00 | 0,00 | 5.025.000,00 | 5.025.000,00 | 0,00 |
| mutu dan laboratorium | 10.050.000,00 | 2.010.000,00 | 8.040.000,00 | 8.040.000,00 | 0,00 |
| asuransi pabrik | 5.527.500,00 | 0,00 | 5.527.500,00 | 5.527.500,00 | 0,00 |

Upah E2: SDM LANGSUNG × 0,4 = 212.602.831,56; butir 1 (jam orang pengeringan × 24.000 + unit keluar slip casting × 9.000, × 1,05) = 36.392.374,59 (kloset 18.196.255,88; wastafel dan perlengkapan 14.252.865,50; paket kloset dan ubin proyek 3.943.253,21); butir 2 shift 0,00; sisa = 212.602.831,56 − 36.392.374,59 − 0,00 = 176.210.456,97, dibagi jam orang: kloset 99.320.417,10; wastafel dan perlengkapan 54.854.692,03; paket kloset dan ubin proyek 22.035.347,84.

| Produk | Bahan | Upah | Energi | Overhead | Biaya produksi | WIP akhir | Biaya selesai | Biaya/buah | Beban pokok | Barang jadi akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| kloset | 157.719.923,47 | 117.516.672,97 | 71.801.417,16 | 119.660.133,00 | 466.698.146,60 | 60.219.115,69 | 501.479.030,91 | 323.341,94 | 679.018.084,22 | 350.460.946,69 |
| wastafel dan perlengkapan | 82.398.259,51 | 69.107.557,54 | 27.909.470,81 | 68.065.533,25 | 247.480.821,10 | 23.949.756,88 | 245.531.064,22 | 163.159,74 | 277.371.552,99 | 143.159.511,22 |
| paket kloset dan ubin proyek | 86.294.987,11 | 25.978.601,05 | 15.559.858,63 | 26.522.033,82 | 154.355.480,62 | 19.916.836,21 | 152.438.644,41 | 451.792,08 | 180.716.830,56 | 43.721.813,85 |

Beban pokok E2 = 1.137.106.467,77 (beban menganggur E2 0,00).

### SDM (K-51..K-58)
| Kelompok | Gaji | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 379.995.000,00 | 58.562.998,91 | 28.787.500,00 | 28.787.500,00 | 35.374.080,00 | 531.507.078,91 | 70.735.161,11 | 11.410.993,55 | 188.787.500,00 |
| TIDAK_LANGSUNG | 77.616.000,00 | 0,00 | 6.160.000,00 | 6.160.000,00 | 7.569.408,00 | 97.505.408,00 | 12.518.709,68 | 2.441.744,52 | 51.160.000,00 |
| STAF_PABRIK | 84.000.000,00 | 0,00 | 7.000.000,00 | 7.000.000,00 | 8.601.600,00 | 106.601.600,00 | 13.548.387,10 | 2.774.709,68 | 67.000.000,00 |
| JUAL | 126.000.000,00 | 0,00 | 10.500.000,00 | 10.500.000,00 | 12.902.400,00 | 159.902.400,00 | 20.322.580,65 | 4.162.064,52 | 62.500.000,00 |
| UMUM | 147.000.000,00 | 0,00 | 12.250.000,00 | 12.250.000,00 | 14.912.800,00 | 186.412.800,00 | 23.709.677,42 | 4.810.580,65 | 82.250.000,00 |

Upah harian LANGSUNG = upah E3 22.170.624,31 + shift E3 0,00 + upah E2 36.392.374,59 + shift E2 0,00 = 58.562.998,91.

### Laba rugi (K-100, K-142)
- Pendapatan neto per kanal (sebelum eliminasi): toko bangunan dan distributor 3.398.908.000,00; proyek dan pengembang 2.091.956.000,00; transfer ke lini sanitasi 50.439.244,24.
- Pendapatan bersih = 5.541.303.244,24 + ikutan 87.474.749,44 + KW 65.925.488,52 − internal 50.439.244,24 = **5.644.264.237,96**.
- Beban pokok = E3 2.990.680.825,12 + E2 1.137.106.467,77 − internal 50.439.244,24 = **4.077.348.048,66**; laba kotor **1.566.916.189,31**.
- Beban penjualan = kirim 117.780.000,00 (unit toko bangunan dan distributor 39.600,00, proyek dan pengembang 18.600,00, transfer ke lini sanitasi 1.016,92) + komisi 50.983.620,00 + promosi 221.100.000,00 + listing 20.000.000,00 + SDM JUAL 159.902.400,00 + penyusutan JUAL 7.812.500,00 + kerugian piutang 7.936.670,06 + olah jual ikutan 4.499.640,55 = **590.014.830,61**.
- Beban umum = GA 69.345.000,00 + SDM UMUM 186.412.800,00 + penyusutan UMUM 2.500.000,00 + imbalan 12.000.000,00 + amortisasi dibayar di muka 6.000.000,00 = **276.257.800,00**.
- Lain-lain = laba pelepasan 0,00 + lain-lain 0,00 = **0,00**; laba usaha **700.643.558,69**; penyusutan total 99.201.388,89; EBITDA 799.844.947,58.
- Beban keuangan = bunga kredit investasi 60.000.000,00 (saldo 6.000.000.000,00) + rekening koran 7.500.000,00 (saldo 600.000.000,00) + bunga sewa 0,00 − pendapatan bunga 1.500.000,00 = **66.000.000,00**.
- Laba sebelum pajak **634.643.558,69**; PKP kumulatif 642.643.558,69 × 22% = PPh tahun berjalan 141.381.582,91; beban pajak kini **141.381.582,91**; laba bersih **493.261.975,78**.

### Pajak, modal kerja, kas, neraca
- PPN keluaran = (dasar 3.398.908.000,00 + 2.091.956.000,00 + 0,00 + sampingan 153.400.237,96) × 11% = 620.869.066,18.
- Pembelian bersih = E3 835.653.030,64 + E2 355.422.676,40 − internal 50.439.244,24 = 1.140.636.462,79; dasar non-bahan = GA 69.345.000,00 + overhead tunai E3 890.264.102,24 + E2 212.320.087,90 + kirim + promosi + listing + olah ikutan = 1.535.308.830,69; capex 700.000.000,00; PPN masukan = jumlah × 11% × 90% = 334.218.584,05.
- Saldo PPN = 250.000.000,00 + 620.869.066,18 − 334.218.584,05 − setor 250.000.000,00 = **286.650.482,12**; utang PPh = 0,00 + 141.381.582,91 − 110.000.000,00 = **31.381.582,91**.
- Piutang: toko bangunan dan distributor 4.868.113.393,55 (cadangan 73.021.700,90); proyek dan pengembang 3.370.748.458,06 (cadangan 67.414.969,16); transfer ke lini sanitasi 0,00 (cadangan 0,00). Utang bahan 808.748.046,84; utang lain 1.088.583.487,05; akrual 189.020.837,12.
- Persediaan: bahan 1.461.485.296,42, WIP 187.793.304,25, barang jadi 2.039.079.630,51, ikutan 66.117.348,90. Biaya dibayar di muka 66.000.000,00.
- Aset modal kerja **11.918.900.761,62** (bulan lalu 12.355.600.000,00); liabilitas modal kerja **3.719.214.044,90** (bulan lalu 3.518.400.000,00).
- Arus kas operasi = 493.261.975,78 + 99.201.388,89 − 0,00 − (11.918.900.761,62 − 12.355.600.000,00) + (3.719.214.044,90 − 3.518.400.000,00) = **1.229.976.647,95**; investasi = 0,00 − 700.000.000,00 = **-700.000.000,00**; pendanaan sebelum rekening koran = − angsuran 110.000.000,00 − pokok sewa 0,00 − dividen 0,00 = **-110.000.000,00**.
- Kas sebelum rekening koran = 1.900.000.000,00 + 1.229.976.647,95 + -700.000.000,00 + -110.000.000,00 = 2.319.976.647,95; terhadap kas minimum 1.200.000.000,00 → rekening koran -600.000.000,00; pendanaan **-710.000.000,00**; kas akhir **1.719.976.647,95** (cek metode langsung: 1.719.976.647,95).
- Aset tetap: harga 16.990.000.000,00, akumulasi 5.804.201.388,89, AdP 700.000.000,00; aset hak guna 0,00; liabilitas sewa 0,00; pinjaman kredit investasi 5.890.000.000,00, rekening koran 0,00.
- Jumlah aset **25.524.676.020,68** = liabilitas **9.609.214.044,90** + ekuitas **15.915.461.975,78** (modal 8.000.000.000,00 + saldo laba 7.915.461.975,78).

## 3.2 Langkah hitung Februari 2027

### E3: rencana produksi, rendemen, kapasitas (K-20..K-23)
- **ubin keramik**: jual 34.870,48 m²; target stok = jual bulan berikut 48.355,60 × 20 ÷ 28 = 34.539,72; produksi = 34.870,48 + 34.539,72 − 22.497,09 = **46.913,11**; input produksi = produksi ÷ 0.833629991 = **56.275,70**; masuk sortir 50.552,92; stok akhir 34.539,72.
- **ubin granit porselen**: jual 9.600,00 m²; target stok = jual bulan berikut 13.400,00 × 20 ÷ 28 = 9.571,43; produksi = 9.600,00 + 9.571,43 − 6.193,55 = **12.977,88**; input produksi = produksi ÷ 0.803109229 = **16.159,55**; masuk sortir 14.214,55; stok akhir 9.571,43.

| Tahap | Jam tersedia | Jam mesin | Utilisasi |
|---|---|---|---|
| giling dan spray dryer | 524,40 | 264,84 | 0,505025 |
| press | 338,56 | 396,87 | 1,172216 |
| glasir dan dekorasi | 345,92 | 298,88 | 0,864027 |
| kiln | 524,40 | 459,12 | 0,875512 |
| sortir | 353,28 | 283,40 | 0,802182 |

Utilisasi penentu E3 = 1,172216; faktor serap = min(1; 1,172216 ÷ 0,85) = **1,000000**. Shift tambahan press: kekurangan jam 58,31 ÷ jam per shift 169,28 → dibuka 1 → biaya 47.250.000,00.

### E3: ikutan (K-23a, K-23b, K-15)
- **ubin grade kedua**: terbentuk 3.380,52 m² × NRV 30.400,00 = 102.767.776,51; target stok 2.317,87; terjual = 2.180,98 + 3.380,52 − 2.317,87 = 3.243,63; nilai rata-rata = (65.855.631,31 + 102.767.776,51) ÷ (2.180,98 + 3.380,52) = 30.319,78; beban pokok 98.346.202,83; pendapatan 3.243,63 × 32.000 = 103.796.228,05; beban olah jual 5% = 5.189.811,40; saldo akhir 70.277.204,98.
- **afal dan pecahan**: terbentuk 676,10 m² × NRV 1.200,00 = 811.324,55; target stok 231,79; terjual = 218,10 + 676,10 − 231,79 = 662,42; nilai rata-rata = (261.717,60 + 811.324,55) ÷ (218,10 + 676,10) = 1.200,00; beban pokok 794.898,13; pendapatan 662,42 × 1.500 = 993.622,66; beban olah jual 20% = 198.724,53; saldo akhir 278.144,02.
- Kredit ikutan: ubin keramik 77.447.080,32; ubin granit porselen 26.132.020,73.

### E3: bahan (K-24..K-27)
| Bahan | Pakai | Target stok | Beli | Harga | Beli Rp | Harga rata-rata | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| tanah liat | 773.587,41 | 662.958,53 | 812.685,12 | 402,06 | 326.749.688,29 | 401,33 | 310.467.697,01 | 266.068.455,14 |
| feldspar | 368.855,68 | 379.428,20 | 391.326,77 | 959,60 | 375.515.591,74 | 957,15 | 353.050.294,10 | 363.169.790,30 |
| pasir silika dan frit | 196.388,57 | 201.997,40 | 208.332,52 | 1.222,22 | 254.628.633,36 | 1.224,37 | 240.451.520,67 | 247.318.789,83 |
| glasir | 30.647,92 | 21.010,15 | 31.885,22 | 9.020,00 | 287.604.678,22 | 9.003,18 | 275.928.709,28 | 189.158.192,09 |
| tinta digital | 531,04 | 546,20 | 563,33 | 180.000,00 | 101.399.941,54 | 180.000,00 | 95.587.105,26 | 98.316.486,53 |
| kemasan dan karton ubin | 44.818,08 | 23.047,96 | 46.179,87 | 3.450,00 | 159.320.564,19 | 3.450,00 | 154.622.384,97 | 79.515.462,27 |

### E3: overhead, upah, biaya produk (K-28..K-37)
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 58.503.244,80 | 11.700.648,96 | 46.802.595,84 | 46.802.595,84 | 0,00 |
| staf pabrik | 63.960.960,00 | 0,00 | 63.960.960,00 | 63.960.960,00 | 0,00 |
| penyusutan pabrik | 82.721.132,10 | 0,00 | 82.721.132,10 | 82.721.132,10 | 0,00 |
| listrik pabrik | 48.481.200,00 | 24.240.600,00 | 24.240.600,00 | 24.240.600,00 | 25.802.580,14 |
| air dan utilitas | 14.140.350,00 | 7.070.175,00 | 7.070.175,00 | 7.070.175,00 | 5.160.516,03 |
| pemeliharaan mesin | 36.360.900,00 | 14.544.360,00 | 21.816.540,00 | 21.816.540,00 | 34.403.440,18 |
| pemeliharaan bangunan | 8.080.200,00 | 0,00 | 8.080.200,00 | 8.080.200,00 | 0,00 |
| rumah tangga pabrik | 7.070.175,00 | 0,00 | 7.070.175,00 | 7.070.175,00 | 0,00 |
| mutu dan laboratorium | 14.140.350,00 | 2.828.070,00 | 11.312.280,00 | 11.312.280,00 | 0,00 |
| asuransi pabrik | 9.090.225,00 | 0,00 | 9.090.225,00 | 9.090.225,00 | 0,00 |

Beban kapasitas menganggur E3 = jumlah (tetap − terserap) = **0,00**. Upah harian dan borongan E3 = 31.384.717,86 (jam orang glasir × 24.000 + m² keluar sortir × 450, × 1,05). SDM LANGSUNG total 627.975.529,52 × 0,6 = 376.785.317,71, dibagi jam orang (keramik 406,46, granit 135,49).

| Produk | Bahan | Upah | Energi | Overhead | − Kredit ikutan | Biaya produksi | WIP akhir | Biaya selesai | Biaya/m² | Beban pokok | Barang jadi akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ubin keramik | 1.059.988.350,23 | 282.587.718,84 | 733.570.222,77 | 303.760.222,09 | 77.447.080,32 | 2.302.459.433,61 | 82.230.694,06 | 2.274.869.519,59 | 48.369,30 | 1.686.660.842,04 | 1.670.661.825,16 |
| ubin granit porselen | 370.119.361,07 | 94.197.598,87 | 272.971.479,59 | 104.155.051,15 | 26.132.020,73 | 815.311.469,95 | 43.677.400,18 | 800.700.885,21 | 63.635,59 | 610.901.627,97 | 609.083.468,36 |

Beban pokok E3 = produk 2.297.562.470,01 + menganggur 0,00 + ikutan 99.141.100,96 = **2.396.703.570,97**. Penjualan internal (neto kanal transfer) = **63.016.021,07**.

### E2: rencana produksi, stasiun, kapasitas, KW (K-120..K-123, K-115)
- **kloset**: jual 1.680; target 1.678,57; produksi = 1.680 + 1.678,57 − 1.083,87 = **2.274,70**; unit dituang = produksi ÷ 0.814930368 = **2.791,28**; reject 516,58; KW = 516,58 × 35% × 380.000 = 68.705.343,63; stok akhir 1.678,57.
- **wastafel dan perlengkapan**: jual 1.360; target 1.357,14; produksi = 1.360 + 1.357,14 − 877,42 = **1.839,72**; unit dituang = produksi ÷ 0.871920739 = **2.109,97**; reject 270,24; KW = 270,24 × 30% × 140.000 = 11.350.203,59; stok akhir 1.357,14.
- **paket kloset dan ubin proyek**: jual 300; target 171,43; produksi = 300 + 171,43 − 96,77 = **374,65**; unit dituang = produksi ÷ 0.823331712 = **455,05**; reject 80,39; KW = 80,39 × 35% × 380.000 = 10.692.178,73; stok akhir 171,43.

| Stasiun | Jam tersedia | Jam mesin | Utilisasi |
|---|---|---|---|
| slip casting | 349,60 | 301,74 | 0,863100 |
| pengeringan dan rapikan | 356,96 | 268,76 | 0,752920 |
| glasir sanitasi | 349,60 | 312,43 | 0,893679 |
| pembakaran sanitasi | 524,40 | 504,68 | 0,962386 |
| sortir sanitasi | 178,48 | 240,64 | 1,348293 |

Utilisasi penentu E2 = 1,348293; faktor serap = **1,000000**. Shift sortir sanitasi: kekurangan 62,16 ÷ 178,48 → dibuka 1 → biaya 26.250.000,00, dibagi menurut jam mesin sortir: kloset 15.348.257,67; wastafel dan perlengkapan 8.191.092,34; paket kloset dan ubin proyek 2.710.649,99.

### E2: bahan (K-124..K-127)
| Bahan | Pakai | Target stok | Beli | Harga | Beli Rp | Harga rata-rata | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| slip tanah liat dan kaolin | 67.911,28 | 60.142,44 | 73.286,56 | 918,37 | 67.303.986,73 | 917,54 | 62.311.153,79 | 55.182.950,73 |
| feldspar dan silika sanitasi | 26.148,46 | 27.788,59 | 28.632,09 | 1.696,97 | 48.587.783,26 | 1.697,74 | 44.393.276,93 | 47.177.788,20 |
| glasir sanitasi | 5.253,66 | 3.719,53 | 5.583,73 | 14.950,00 | 83.476.821,20 | 14.957,86 | 78.583.586,38 | 55.636.215,01 |
| cetakan gips | 52,22 | 55,21 | 56,89 | 1.500.000,00 | 85.336.562,89 | 1.500.000,00 | 78.336.667,06 | 82.809.573,63 |
| kemasan sanitasi | 5.066,57 | 2.672,97 | 5.287,98 | 22.500,00 | 118.979.472,63 | 22.500,00 | 113.997.755,80 | 60.141.921,25 |
| ubin lantai paket proyek | 1.135,20 | 501,48 | 1.270,48 | 49.600,00 | 63.016.021,07 | 49.600,00 | 56.306.057,14 | 24.873.208,16 |

### E2: overhead, upah, biaya produk (K-128..K-137)
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 39.002.163,20 | 5.850.324,48 | 33.151.838,72 | 33.151.838,72 | 0,00 |
| staf pabrik | 42.640.640,00 | 0,00 | 42.640.640,00 | 42.640.640,00 | 0,00 |
| penyusutan pabrik | 55.147.421,40 | 0,00 | 55.147.421,40 | 55.147.421,40 | 0,00 |
| listrik pabrik | 22.220.550,00 | 11.110.275,00 | 11.110.275,00 | 11.110.275,00 | 14.801.169,88 |
| air dan utilitas | 10.100.250,00 | 5.050.125,00 | 5.050.125,00 | 5.050.125,00 | 4.111.436,08 |
| pemeliharaan mesin | 15.150.375,00 | 5.302.631,25 | 9.847.743,75 | 9.847.743,75 | 13.156.595,45 |
| pemeliharaan bangunan | 6.060.150,00 | 0,00 | 6.060.150,00 | 6.060.150,00 | 0,00 |
| rumah tangga pabrik | 5.050.125,00 | 0,00 | 5.050.125,00 | 5.050.125,00 | 0,00 |
| mutu dan laboratorium | 10.100.250,00 | 2.020.050,00 | 8.080.200,00 | 8.080.200,00 | 0,00 |
| asuransi pabrik | 5.555.137,50 | 0,00 | 5.555.137,50 | 5.555.137,50 | 0,00 |

Upah E2: SDM LANGSUNG × 0,4 = 251.190.211,81; butir 1 (jam orang pengeringan × 24.000 + unit keluar slip casting × 9.000, × 1,05) = 50.146.731,66 (kloset 26.132.830,56; wastafel dan perlengkapan 19.753.615,58; paket kloset dan ubin proyek 4.260.285,53); butir 2 shift 26.250.000,00; sisa = 251.190.211,81 − 50.146.731,66 − 26.250.000,00 = 174.793.480,14, dibagi jam orang: kloset 102.826.522,92; wastafel dan perlengkapan 54.805.026,28; paket kloset dan ubin proyek 17.161.930,95.

| Produk | Bahan | Upah | Energi | Overhead | Biaya produksi | WIP akhir | Biaya selesai | Biaya/buah | Beban pokok | Barang jadi akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| kloset | 226.502.528,31 | 144.307.611,15 | 103.634.294,48 | 141.637.849,53 | 616.082.283,47 | 88.011.754,78 | 588.289.644,38 | 279.508,90 | 469.574.944,75 | 469.175.646,32 |
| wastafel dan perlengkapan | 114.194.503,12 | 82.749.734,19 | 38.874.254,57 | 77.660.539,46 | 313.479.031,34 | 33.587.039,07 | 303.841.749,15 | 164.511,50 | 223.735.646,62 | 223.265.613,75 |
| paket kloset dan ubin proyek | 93.231.465,67 | 24.132.866,46 | 16.894.904,84 | 23.797.874,52 | 158.057.111,49 | 22.579.587,36 | 155.394.360,35 | 422.367,64 | 126.710.292,67 | 72.405.881,52 |

Beban pokok E2 = 820.020.884,04 (beban menganggur E2 0,00).

### SDM (K-51..K-58)
| Kelompok | Gaji | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 379.995.000,00 | 155.031.449,52 | 28.787.500,00 | 28.787.500,00 | 35.374.080,00 | 627.975.529,52 | 95.540.437,41 | 12.633.600,00 | 217.575.000,00 |
| TIDAK_LANGSUNG | 77.616.000,00 | 0,00 | 6.160.000,00 | 6.160.000,00 | 7.569.408,00 | 97.505.408,00 | 13.860.000,00 | 2.703.360,00 | 57.320.000,00 |
| STAF_PABRIK | 84.000.000,00 | 0,00 | 7.000.000,00 | 7.000.000,00 | 8.601.600,00 | 106.601.600,00 | 15.000.000,00 | 3.072.000,00 | 74.000.000,00 |
| JUAL | 126.000.000,00 | 0,00 | 10.500.000,00 | 10.500.000,00 | 12.902.400,00 | 159.902.400,00 | 22.500.000,00 | 4.608.000,00 | 73.000.000,00 |
| UMUM | 147.000.000,00 | 0,00 | 12.250.000,00 | 12.250.000,00 | 14.912.800,00 | 186.412.800,00 | 26.250.000,00 | 5.326.000,00 | 94.500.000,00 |

Upah harian LANGSUNG = upah E3 31.384.717,86 + shift E3 47.250.000,00 + upah E2 50.146.731,66 + shift E2 26.250.000,00 = 155.031.449,52.

### Laba rugi (K-100, K-142)
- Pendapatan neto per kanal (sebelum eliminasi): toko bangunan dan distributor 2.719.126.400,00; proyek dan pengembang 1.656.536.800,00; transfer ke lini sanitasi 63.016.021,07.
- Pendapatan bersih = 4.438.679.221,07 + ikutan 104.789.850,71 + KW 90.747.725,95 − internal 63.016.021,07 = **4.571.200.776,66**.
- Beban pokok = E3 2.396.703.570,97 + E2 820.020.884,04 − internal 63.016.021,07 = **3.153.708.433,94**; laba kotor **1.417.492.342,72**.
- Beban penjualan = kirim 94.174.000,00 (unit toko bangunan dan distributor 31.680,00, proyek dan pengembang 14.860,00, transfer ke lini sanitasi 1.270,48) + komisi 40.786.896,00 + promosi 222.205.500,00 + listing 20.000.000,00 + SDM JUAL 159.902.400,00 + penyusutan JUAL 7.812.500,00 + kerugian piutang -16.657.439,86 + olah jual ikutan 5.388.535,94 = **533.612.392,07**.
- Beban umum = GA 69.691.725,00 + SDM UMUM 186.412.800,00 + penyusutan UMUM 2.500.000,00 + imbalan 12.000.000,00 + amortisasi dibayar di muka 6.000.000,00 = **276.604.525,00**.
- Lain-lain = laba pelepasan 0,00 + lain-lain 4.000.000,00 = **4.000.000,00**; laba usaha **611.275.425,65**; penyusutan total 148.181.053,51; EBITDA 759.456.479,16.
- Beban keuangan = bunga kredit investasi 58.900.000,00 (saldo 5.890.000.000,00) + rekening koran 0,00 (saldo 0,00) + bunga sewa 0,00 − pendapatan bunga 1.500.000,00 = **57.400.000,00**.
- Laba sebelum pajak **553.875.425,65**; PKP kumulatif 1.204.518.984,35 × 22% = PPh tahun berjalan 264.994.176,56; beban pajak kini **123.612.593,64**; laba bersih **430.262.832,01**.

### Pajak, modal kerja, kas, neraca
- PPN keluaran = (dasar 2.719.126.400,00 + 1.656.536.800,00 + 0,00 + sampingan 195.537.576,66) × 11% = 502.832.085,43.
- Pembelian bersih = E3 1.505.219.097,34 + E2 466.700.647,77 − internal 63.016.021,07 = 1.908.903.724,05; dasar non-bahan = GA 69.691.725,00 + overhead tunai E3 1.209.271.638,70 + E2 265.709.492,80 + kirim + promosi + listing + olah ikutan = 1.886.440.892,43; capex 450.000.000,00; PPN masukan = jumlah × 11% × 90% = 420.289.117,03.
- Saldo PPN = 286.650.482,12 + 502.832.085,43 − 420.289.117,03 − setor 286.650.482,12 = **82.542.968,40**; utang PPh = 31.381.582,91 + 123.612.593,64 − 110.000.000,00 = **44.994.176,56**.
- Piutang: toko bangunan dan distributor 4.311.757.577,14 (cadangan 64.676.363,66); proyek dan pengembang 2.955.143.327,14 (cadangan 59.102.866,54); transfer ke lini sanitasi 0,00 (cadangan 0,00). Utang bahan 1.498.489.423,38; utang lain 1.480.856.100,56; akrual 275.834.438,66.
- Persediaan: bahan 1.569.368.833,14, WIP 270.086.475,44, barang jadi 3.044.592.435,12, ikutan 70.555.349,00. Biaya dibayar di muka 60.000.000,00.
- Aset modal kerja **12.157.724.766,79** (bulan lalu 11.918.900.761,62); liabilitas modal kerja **4.859.000.504,97** (bulan lalu 3.719.214.044,90).
- Arus kas operasi = 430.262.832,01 + 148.181.053,51 − 0,00 − (12.157.724.766,79 − 11.918.900.761,62) + (4.859.000.504,97 − 3.719.214.044,90) = **1.479.406.340,41**; investasi = 0,00 − 450.000.000,00 = **-450.000.000,00**; pendanaan sebelum rekening koran = − angsuran 110.000.000,00 − pokok sewa 45.000.000,00 − dividen 0,00 = **-155.000.000,00**.
- Kas sebelum rekening koran = 1.719.976.647,95 + 1.479.406.340,41 + -450.000.000,00 + -155.000.000,00 = 2.594.382.988,37; terhadap kas minimum 1.200.000.000,00 → rekening koran 0,00; pendanaan **-155.000.000,00**; kas akhir **2.594.382.988,37** (cek metode langsung: 2.594.382.988,37).
- Aset tetap: harga 18.140.000.000,00, akumulasi 5.912.152.777,78, AdP 0,00; aset hak guna 925.282.286,24; liabilitas sewa 920.511.950,86; pinjaman kredit investasi 5.780.000.000,00, rekening koran 0,00.
- Jumlah aset **27.905.237.263,62** = liabilitas **11.559.512.455,83** + ekuitas **16.345.724.807,79** (modal 8.000.000.000,00 + saldo laba 8.345.724.807,79).

## 3.3 Langkah hitung Maret 2027

### E3: rencana produksi, rendemen, kapasitas (K-20..K-23)
- **ubin keramik**: jual 48.355,60 m²; target stok = jual bulan berikut 48.355,60 × 20 ÷ 31 = 31.197,16; produksi = 48.355,60 + 31.197,16 − 34.539,72 = **45.013,05**; input produksi = produksi ÷ 0.833629991 = **53.996,44**; masuk sortir 48.505,44; stok akhir 31.197,16.
- **ubin granit porselen**: jual 13.400,00 m²; target stok = jual bulan berikut 13.400,00 × 20 ÷ 31 = 8.645,16; produksi = 13.400,00 + 8.645,16 − 9.571,43 = **12.473,73**; input produksi = produksi ÷ 0.803109229 = **15.531,80**; masuk sortir 13.662,36; stok akhir 8.645,16.

| Tahap | Jam tersedia | Jam mesin | Utilisasi |
|---|---|---|---|
| giling dan spray dryer | 592,80 | 254,22 | 0,428848 |
| press | 382,72 | 380,98 | 0,995443 |
| glasir dan dekorasi | 391,04 | 286,89 | 0,733652 |
| kiln | 592,80 | 440,72 | 0,743460 |
| sortir | 399,36 | 272,03 | 0,681176 |

Utilisasi penentu E3 = 0,995443; faktor serap = min(1; 0,995443 ÷ 0,85) = **1,000000**. Shift tambahan press: kekurangan jam 0,00 ÷ jam per shift 191,36 → dibuka 0 → biaya 0,00.

### E3: ikutan (K-23a, K-23b, K-15)
- **ubin grade kedua**: terbentuk 3.245,01 m² × NRV 30.400,00 = 98.648.411,62; target stok 2.093,56; terjual = 2.317,87 + 3.245,01 − 2.093,56 = 3.469,32; nilai rata-rata = (70.277.204,98 + 98.648.411,62) ÷ (2.317,87 + 3.245,01) = 30.366,57; beban pokok 105.351.459,81; pendapatan 3.469,32 × 32.000 = 111.018.343,41; beban olah jual 5% = 5.550.917,17; saldo akhir 63.574.156,78.
- **afal dan pecahan**: terbentuk 649,00 m² × NRV 1.200,00 = 778.803,25; target stok 209,36; terjual = 231,79 + 649,00 − 209,36 = 671,43; nilai rata-rata = (278.144,02 + 778.803,25) ÷ (231,79 + 649,00) = 1.200,00; beban pokok 805.720,41; pendapatan 671,43 × 1.500 = 1.007.150,52; beban olah jual 20% = 201.430,10; saldo akhir 251.226,85.
- Kredit ikutan: ubin keramik 74.310.336,19; ubin granit porselen 25.116.878,68.

### E3: bahan (K-24..K-27)
| Bahan | Pakai | Target stok | Beli | Harga | Beli Rp | Harga rata-rata | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| tanah liat | 742.513,55 | 598.801,25 | 678.356,27 | 402,06 | 272.741.182,00 | 401,70 | 298.269.620,56 | 240.540.016,58 |
| feldspar | 354.132,99 | 342.709,35 | 317.414,13 | 1.000,00 | 317.414.132,20 | 976,67 | 345.870.517,99 | 334.713.404,51 |
| pasir silika dan frit | 188.530,91 | 182.449,27 | 168.982,77 | 1.222,22 | 206.534.501,32 | 1.223,39 | 230.646.754,52 | 223.206.536,63 |
| glasir | 29.414,21 | 18.976,91 | 27.380,97 | 9.020,00 | 246.976.376,45 | 9.012,70 | 265.101.404,40 | 171.033.164,13 |
| tinta digital | 509,79 | 493,34 | 456,93 | 180.000,00 | 82.247.555,40 | 180.000,00 | 91.762.054,09 | 88.801.987,83 |
| kemasan dan karton ubin | 43.022,86 | 20.817,51 | 40.792,41 | 3.450,00 | 140.733.818,17 | 3.450,00 | 148.428.862,90 | 71.820.417,53 |

### E3: overhead, upah, biaya produk (K-28..K-37)
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 58.503.244,80 | 11.700.648,96 | 46.802.595,84 | 46.802.595,84 | 0,00 |
| staf pabrik | 63.960.960,00 | 0,00 | 63.960.960,00 | 63.960.960,00 | 0,00 |
| penyusutan pabrik | 82.721.132,10 | 0,00 | 82.721.132,10 | 82.721.132,10 | 0,00 |
| listrik pabrik | 48.723.606,00 | 24.361.803,00 | 24.361.803,00 | 24.361.803,00 | 24.892.308,59 |
| air dan utilitas | 14.211.051,75 | 7.105.525,88 | 7.105.525,88 | 7.105.525,88 | 4.978.461,72 |
| pemeliharaan mesin | 36.542.704,50 | 14.617.081,80 | 21.925.622,70 | 21.925.622,70 | 33.189.744,79 |
| pemeliharaan bangunan | 8.120.601,00 | 0,00 | 8.120.601,00 | 8.120.601,00 | 0,00 |
| rumah tangga pabrik | 7.105.525,88 | 0,00 | 7.105.525,88 | 7.105.525,88 | 0,00 |
| mutu dan laboratorium | 14.211.051,75 | 2.842.210,35 | 11.368.841,40 | 11.368.841,40 | 0,00 |
| asuransi pabrik | 9.135.676,12 | 0,00 | 9.135.676,12 | 9.135.676,12 | 0,00 |

Beban kapasitas menganggur E3 = jumlah (tetap − terserap) = **0,00**. Upah harian dan borongan E3 = 30.124.946,28 (jam orang glasir × 24.000 + m² keluar sortir × 450, × 1,05). SDM LANGSUNG total 578.710.893,26 × 0,6 = 347.226.535,95, dibagi jam orang (keramik 390,00, granit 130,23).

| Produk | Bahan | Upah | Energi | Overhead | − Kredit ikutan | Biaya produksi | WIP akhir | Biaya selesai | Biaya/m² | Beban pokok | Barang jadi akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ubin keramik | 1.021.840.106,89 | 260.306.475,70 | 707.378.624,14 | 302.423.871,65 | 74.310.336,19 | 2.217.638.742,19 | 71.536.733,62 | 2.228.332.702,63 | 49.011,43 | 2.369.977.065,92 | 1.529.017.461,88 |
| ubin granit porselen | 358.239.107,57 | 86.920.060,25 | 263.679.283,06 | 103.872.197,35 | 25.116.878,68 | 787.593.769,56 | 38.109.375,95 | 793.161.793,79 | 63.607,85 | 852.345.159,35 | 549.900.102,81 |

Beban pokok E3 = produk 3.222.322.225,26 + menganggur 0,00 + ikutan 106.157.180,23 = **3.328.479.405,49**. Penjualan internal (neto kanal transfer) = **67.237.898,20**.

### E2: rencana produksi, stasiun, kapasitas, KW (K-120..K-123, K-115)
- **kloset**: jual 2.350; target 1.516,13; produksi = 2.350 + 1.516,13 − 1.678,57 = **2.187,56**; unit dituang = produksi ÷ 0.814930368 = **2.684,35**; reject 496,79; KW = 496,79 × 35% × 380.000 = 66.073.269,63; stok akhir 1.516,13.
- **wastafel dan perlengkapan**: jual 1.900; target 1.225,81; produksi = 1.900 + 1.225,81 − 1.357,14 = **1.768,66**; unit dituang = produksi ÷ 0.871920739 = **2.028,47**; reject 259,80; KW = 259,80 × 30% × 140.000 = 10.911.798,35; stok akhir 1.225,81.
- **paket kloset dan ubin proyek**: jual 480; target 154,84; produksi = 480 + 154,84 − 171,43 = **463,41**; unit dituang = produksi ÷ 0.823331712 = **562,85**; reject 99,44; KW = 99,44 × 35% × 380.000 = 13.225.159,82; stok akhir 154,84.

| Stasiun | Jam tersedia | Jam mesin | Utilisasi |
|---|---|---|---|
| slip casting | 395,20 | 298,29 | 0,754787 |
| pengeringan dan rapikan | 403,52 | 265,41 | 0,657740 |
| glasir sanitasi | 395,20 | 308,65 | 0,781005 |
| pembakaran sanitasi | 592,80 | 498,50 | 0,840921 |
| sortir sanitasi | 201,76 | 238,24 | 1,180807 |

Utilisasi penentu E2 = 1,180807; faktor serap = **1,000000**. Shift sortir sanitasi: kekurangan 36,48 ÷ 201,76 → dibuka 1 → biaya 26.250.000,00, dibagi menurut jam mesin sortir: kloset 14.909.202,34; wastafel dan perlengkapan 7.954.164,11; paket kloset dan ubin proyek 3.386.633,55.

### E2: bahan (K-124..K-127)
| Bahan | Pakai | Target stok | Beli | Harga | Beli Rp | Harga rata-rata | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| slip tanah liat dan kaolin | 67.359,54 | 54.322,21 | 61.539,30 | 948,98 | 58.399.540,29 | 933,44 | 62.876.021,81 | 50.706.469,20 |
| feldspar dan silika sanitasi | 25.936,02 | 25.099,37 | 23.246,80 | 1.696,97 | 39.449.110,35 | 1.697,39 | 44.023.505,82 | 42.603.392,73 |
| glasir sanitasi | 5.207,34 | 3.359,58 | 4.847,39 | 14.950,00 | 72.468.447,18 | 14.953,41 | 77.867.539,76 | 50.237.122,43 |
| cetakan gips | 51,53 | 49,86 | 46,18 | 1.500.000,00 | 69.275.105,68 | 1.500.000,00 | 77.288.935,39 | 74.795.743,92 |
| kemasan sanitasi | 4.989,55 | 2.414,30 | 4.730,88 | 22.500,00 | 106.444.733,75 | 22.500,00 | 112.264.919,67 | 54.321.735,33 |
| ubin lantai paket proyek | 1.404,13 | 452,95 | 1.355,60 | 49.600,00 | 67.237.898,20 | 49.600,00 | 69.644.982,86 | 22.466.123,50 |

### E2: overhead, upah, biaya produk (K-128..K-137)
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 39.002.163,20 | 5.850.324,48 | 33.151.838,72 | 33.151.838,72 | 0,00 |
| staf pabrik | 42.640.640,00 | 0,00 | 42.640.640,00 | 42.640.640,00 | 0,00 |
| penyusutan pabrik | 55.147.421,40 | 0,00 | 55.147.421,40 | 55.147.421,40 | 0,00 |
| listrik pabrik | 22.331.652,75 | 11.165.826,38 | 11.165.826,38 | 11.165.826,38 | 14.700.159,31 |
| air dan utilitas | 10.150.751,25 | 5.075.375,62 | 5.075.375,62 | 5.075.375,62 | 4.083.377,59 |
| pemeliharaan mesin | 15.226.126,88 | 5.329.144,41 | 9.896.982,47 | 9.896.982,47 | 13.066.808,27 |
| pemeliharaan bangunan | 6.090.450,75 | 0,00 | 6.090.450,75 | 6.090.450,75 | 0,00 |
| rumah tangga pabrik | 5.075.375,62 | 0,00 | 5.075.375,62 | 5.075.375,62 | 0,00 |
| mutu dan laboratorium | 10.150.751,25 | 2.030.150,25 | 8.120.601,00 | 8.120.601,00 | 0,00 |
| asuransi pabrik | 5.582.913,19 | 0,00 | 5.582.913,19 | 5.582.913,19 | 0,00 |

Upah E2: SDM LANGSUNG × 0,4 = 231.484.357,30; butir 1 (jam orang pengeringan × 24.000 + unit keluar slip casting × 9.000, × 1,05) = 49.391.866,97 (kloset 25.131.692,36; wastafel dan perlengkapan 18.990.625,86; paket kloset dan ubin proyek 5.269.548,75); butir 2 shift 26.250.000,00; sisa = 231.484.357,30 − 49.391.866,97 − 26.250.000,00 = 155.842.490,33, dibagi jam orang: kloset 89.181.531,17; wastafel dan perlengkapan 47.516.841,22; paket kloset dan ubin proyek 19.144.117,94.

| Produk | Bahan | Upah | Energi | Overhead | Biaya produksi | WIP akhir | Biaya selesai | Biaya/buah | Beban pokok | Barang jadi akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| kloset | 218.504.828,67 | 129.222.425,87 | 100.162.426,99 | 138.002.510,87 | 585.892.192,41 | 75.598.992,57 | 598.304.954,62 | 276.110,96 | 648.860.757,44 | 418.619.843,51 |
| wastafel dan perlengkapan | 110.000.562,16 | 74.461.631,19 | 37.559.587,69 | 75.659.643,82 | 297.681.424,86 | 28.807.879,83 | 302.460.584,11 | 168.188,98 | 319.559.061,44 | 206.167.136,41 |
| paket kloset dan ubin proyek | 115.460.514,48 | 27.800.300,24 | 21.001.800,60 | 29.586.436,77 | 193.849.052,08 | 25.012.780,91 | 191.415.858,52 | 415.572,86 | 199.474.974,18 | 64.346.765,87 |

Beban pokok E2 = 1.167.894.793,06 (beban menganggur E2 0,00).

### SDM (K-51..K-58)
| Kelompok | Gaji | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 379.995.000,00 | 105.766.813,26 | 28.787.500,00 | 28.787.500,00 | 35.374.080,00 | 578.710.893,26 | 78.348.679,56 | 11.410.993,55 | 0,00 |
| TIDAK_LANGSUNG | 77.616.000,00 | 0,00 | 6.160.000,00 | 6.160.000,00 | 7.569.408,00 | 97.505.408,00 | 12.518.709,68 | 2.441.744,52 | 0,00 |
| STAF_PABRIK | 84.000.000,00 | 0,00 | 7.000.000,00 | 7.000.000,00 | 8.601.600,00 | 106.601.600,00 | 13.548.387,10 | 2.774.709,68 | 0,00 |
| JUAL | 126.000.000,00 | 0,00 | 10.500.000,00 | 10.500.000,00 | 12.902.400,00 | 159.902.400,00 | 20.322.580,65 | 4.162.064,52 | 0,00 |
| UMUM | 147.000.000,00 | 0,00 | 12.250.000,00 | 12.250.000,00 | 14.912.800,00 | 186.412.800,00 | 23.709.677,42 | 4.810.580,65 | 0,00 |

Upah harian LANGSUNG = upah E3 30.124.946,28 + shift E3 0,00 + upah E2 49.391.866,97 + shift E2 26.250.000,00 = 105.766.813,26.

### Laba rugi (K-100, K-142)
- Pendapatan neto per kanal (sebelum eliminasi): toko bangunan dan distributor 3.802.862.400,00; proyek dan pengembang 2.365.671.760,00; transfer ke lini sanitasi 67.237.898,20.
- Pendapatan bersih = 6.235.772.058,20 + ikutan 112.025.493,93 + KW 90.210.227,80 − internal 67.237.898,20 = **6.370.769.881,73**.
- Beban pokok = E3 3.328.479.405,49 + E2 1.167.894.793,06 − internal 67.237.898,20 = **4.429.136.300,36**; laba kotor **1.941.633.581,37**.
- Beban penjualan = kirim 131.808.000,00 (unit toko bangunan dan distributor 44.310,00, proyek dan pengembang 20.820,00, transfer ke lini sanitasi 1.355,60) + komisi 57.042.936,00 + promosi 223.316.527,50 + listing 20.000.000,00 + SDM JUAL 159.902.400,00 + penyusutan JUAL 0,00 + kerugian piutang 34.156.655,18 + olah jual ikutan 5.752.347,27 = **631.978.865,95**.
- Beban umum = GA 70.040.183,62 + SDM UMUM 186.412.800,00 + penyusutan UMUM 2.500.000,00 + imbalan 12.000.000,00 + amortisasi dibayar di muka 6.000.000,00 = **276.952.983,62**.
- Lain-lain = laba pelepasan -4.375.000,00 + lain-lain 0,00 = **-4.375.000,00**; laba usaha **1.028.326.731,80**; penyusutan total 140.368.553,51; EBITDA 1.168.695.285,30.
- Beban keuangan = bunga kredit investasi 57.800.000,00 (saldo 5.780.000.000,00) + rekening koran 0,00 (saldo 0,00) + bunga sewa 9.205.119,51 − pendapatan bunga 1.500.000,00 = **65.505.119,51**.
- Laba sebelum pajak **962.821.612,29**; PKP kumulatif 2.175.340.596,63 × 22% = PPh tahun berjalan 478.574.931,26; beban pajak kini **213.580.754,70**; laba bersih **749.240.857,58**.

### Pajak, modal kerja, kas, neraca
- PPN keluaran = (dasar 3.802.862.400,00 + 2.365.671.760,00 + 0,00 + sampingan 202.235.721,73) × 11% = 700.784.686,99.
- Pembelian bersih = E3 1.266.647.565,52 + E2 413.274.835,44 − internal 67.237.898,20 = 1.612.684.502,77; dasar non-bahan = GA 70.040.183,62 + overhead tunai E3 1.172.168.639,30 + E2 265.182.182,13 + kirim + promosi + listing + olah ikutan = 1.888.267.879,83; capex 0,00; PPN masukan = jumlah × 11% × 90% = 346.594.285,88.
- Saldo PPN = 82.542.968,40 + 700.784.686,99 − 346.594.285,88 − setor 82.542.968,40 = **354.190.401,11**; utang PPh = 44.994.176,56 + 213.580.754,70 − 110.000.000,00 = **148.574.931,26**.
- Piutang: toko bangunan dan distributor 5.446.680.340,65 (cadangan 81.700.205,11); proyek dan pengembang 3.811.784.013,29 (cadangan 76.235.680,27); transfer ke lini sanitasi 0,00 (cadangan 0,00). Utang bahan 1.143.445.334,54; utang lain 1.338.842.838,67; akrual 243.127.581,46.
- Persediaan: bahan 1.425.246.114,32, WIP 239.065.762,87, barang jadi 2.768.051.310,47, ikutan 63.825.383,64. Biaya dibayar di muka 54.000.000,00.
- Aset modal kerja **13.650.717.039,87** (bulan lalu 12.157.724.766,79); liabilitas modal kerja **4.237.321.714,34** (bulan lalu 4.859.000.504,97).
- Arus kas operasi = 749.240.857,58 + 140.368.553,51 − -4.375.000,00 − (13.650.717.039,87 − 12.157.724.766,79) + (4.237.321.714,34 − 4.859.000.504,97) = **-1.220.686.652,61**; investasi = 520.000.000,00 − 0,00 = **520.000.000,00**; pendanaan sebelum rekening koran = − angsuran 110.000.000,00 − pokok sewa 35.794.880,49 − dividen 600.000.000,00 = **-745.794.880,49**.
- Kas sebelum rekening koran = 2.594.382.988,37 + -1.220.686.652,61 + 520.000.000,00 + -745.794.880,49 = 1.147.901.455,26; terhadap kas minimum 1.200.000.000,00 → rekening koran 52.098.544,74; pendanaan **-693.696.335,75**; kas akhir **1.200.000.000,00** (cek metode langsung: 1.200.000.000,00).
- Aset tetap: harga 17.240.000.000,00, akumulasi 5.636.666.666,67, AdP 0,00; aset hak guna 885.052.621,62; liabilitas sewa 884.717.070,37; pinjaman kredit investasi 5.670.000.000,00, rekening koran 52.098.544,74.
- Jumlah aset **27.339.102.994,82** = liabilitas **10.844.137.329,45** + ekuitas **16.494.965.665,37** (modal 8.000.000.000,00 + saldo laba 8.494.965.665,37).

## 4. Pemeriksaan

Neraca pembuka: jumlah `tb_awal.csv` = 0,00; aset − liabilitas − ekuitas pembuka = 0,00.

| Bulan | Aset − (liab + ekuitas) | Kas tidak langsung − kas langsung | Cek alokasi overhead E3 | Cek alokasi overhead E2 | Upah E2 utuh | Upah E3 utuh |
|---|---|---|---|---|---|---|
| 2027-01 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 |
| 2027-02 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 |
| 2027-03 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 |

Pembelian ubin lantai E2 (Rp) sama dengan penjualan internal E3 di ketiga bulan: 2027-01 50.439.244,24 lawan 50.439.244,24; 2027-02 63.016.021,07 lawan 63.016.021,07; 2027-03 67.237.898,20 lawan 67.237.898,20.

## 5. Akun TB `BIAYA_DISERAP` (revisi 11, O.2)

Isi per bulan = jumlah atas semua produk kedua engine dari upah langsung + energi proses + overhead per produk. Tanpa bahan, kredit ikutan, perubahan barang dalam proses, dan beban menganggur. Kredit, ditulis negatif, kumulatif.

| Bulan | E3 upah | E3 energi | E3 overhead | E2 upah | E2 energi | E2 overhead | Isi bulan itu | Uji jalan kedua (O.2, Pemeriksaan) | Saldo `AKUN:BIAYA_DISERAP` |
|---|---|---|---|---|---|---|---|---|---|
| 2027-01 | 318.904.247,34 | 707.631.785,68 | 332.303.710,97 | 212.602.831,56 | 115.270.746,59 | 214.247.700,06 | 1.900.961.022,22 | 1.900.961.022,22 | **-1.900.961.022,22** |
| 2027-02 | 376.785.317,71 | 1.006.541.702,36 | 407.915.273,25 | 251.190.211,81 | 159.403.453,89 | 243.096.263,51 | 2.444.932.222,53 | 2.444.932.222,53 | **-4.345.893.244,75** |
| 2027-03 | 347.226.535,95 | 971.057.907,20 | 406.296.069,00 | 231.484.357,30 | 158.723.815,28 | 243.248.591,45 | 2.358.037.276,20 | 2.358.037.276,20 | **-6.703.930.520,94** |

Kontrol TB tiap bulan (diuji di `tulis.py`, pecahan penuh): jumlah akun neraca (saldo laba dari pos `L1.13.SALDO_LABA`) = 0; jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE`.
