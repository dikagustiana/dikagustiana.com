# KUNCI PRD-20: kayu olahan (E3) dan mebel (E2) dalam satu entitas, skenario rekaan

Disusun dari `KONTRAK.md`, `PRD-20/KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan masukan `PRD-20/masukan/*.csv` apa adanya (tidak diubah). Pola lapis umum diambil dari hitung tangan PRD-03. Tidak ada registry, paket, mesin, keluaran mesin, atau folder `tertutup/` yang dibaca.

Angka ditampilkan dengan 2 desimal (pemisah ribuan titik, desimal koma). Hitungan memakai pecahan presisi penuh (K-01); hanya `kunci.csv` (rupiah bulat) dan `kunci_rinci.csv` (6 desimal) yang dibulatkan. Skrip: `/home/claude/skenario_prd20/kunci/hitung.py`, `tulis.py`, `kunci_md.py`.

## 1. Cerita bisnis

Sebuah industri kayu rekaan menjalankan dua unit dalam satu entitas. **Unit kayu olahan (E3)** menggergaji kayu bulat menjadi papan basah (rendemen 50%; 44% menjadi sebetan dan serbuk yang dijual, 6% susut ukur), lalu mengeringkannya di tiga kiln (susut pecah 4%). Papan kering dijual ke pihak luar dan diserahkan ke **unit mebel (E2)** pada biaya per m³. Unit mebel membuat mebel ruang makan, ruang tidur, serta lemari dan rak melalui stasiun komponen (CNC), perakitan, ampelas dan finishing, serta kemas; mebel diekspor per kontainer (harga USD × kurs), dijual ke pembeli lokal dan toko, dan ke proyek. Unit reject sebagian dijual sebagai produk KW. Stasiun komponen kekurangan jam di Februari dan Maret sehingga satu shift cadangan dibuka; kiln menganggur di Januari sehingga timbul beban kapasitas menganggur E3. Mesin komponen CNC baru dibeli Januari dan Februari, siap pakai Februari; gudang kontainer disewa mulai Februari; truk angkut dijual Maret dengan rugi kecil; THR dibayar Maret; dividen Rp600 juta di Maret membuat rekening koran ditarik kembali.

## 2. Angka masukan dalam bahasa biasa

| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah | Kurs |
|---|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 25 | 1.005000000 | 1.05 | 16.200 |
| 2027-02 | 28 | 5 | 23 | 1.010025000 | 1.05 | 16.250 |
| 2027-03 | 31 | 5 | 26 | 1.015075125 | 1.05 | 16.300 |

### E3 kayu olahan
- Penjualan papan ke pihak luar: 240, 150, 300 m³ @ Rp7.800.000; potongan 3%, klaim 0,4% dari kotor, retur 0,5% dari (kotor − potongan). Kanal transfer: volume = m³ papan dibeli E2, harga = biaya rata-rata per m³ papan bulan itu.
- Rendemen gergaji 0,5; susut kiln 4% (rendemen 0,96); sebetan 0,44 per m³ masuk gergaji; harga sebetan Rp160.000/m³, beban olah 15% (NRV Rp136.000/m³); hari stok sebetan 7.
- Jam mesin per m³ masuk: gergaji 0,25, kiln 2,5; jam orang: 1,2 dan 0,4. Gergaji 2 lini × 1 shift × 8 jam, henti 10%; kiln 3 × 3 shift × 8 jam, henti 5%. Kapasitas normal 0,85.
- Bahan: kayu bulat (resep 1 m³/m³ masuk, selisih pakai 1%, hari stok 20; harga pesanan 2.300.000/2.300.000/2.380.000 + ongkos 170.000 − potongan 90.000 × 0,4, susut terima 2%), bahan penolong (1 satuan/m³ masuk, Rp42.000, hari stok 30).
- Energi per m³ masuk: gergaji listrik 18 kWh; kiln listrik 30 kWh + panas boiler 1,2 satuan; harga listrik 1.450, panas 210.000; × indeks inflasi.
- Upah borongan gergaji Rp35.000 per m³ keluar gergaji × indeks upah; kiln BULANAN. Hari stok papan jadi 8, hari WIP 6, luas 6.000.
- Pool E3 dasar (Rp juta): listrik 30, air 6, pemeliharaan mesin 28, bangunan 6, rumah tangga 5, mutu 6, asuransi 7; tarif per jam mesin: listrik 12.000, air 2.000, pemeliharaan mesin 15.000. Porsi variabel: SDM tidak langsung 20%, listrik 50%, air 50%, pemeliharaan mesin 40%, mutu 20%. Porsi biaya bersama E3 0,35.

### E2 mebel
| Produk | Kanal | Volume Jan / Feb / Mar | Harga per buah |
|---|---|---|---|
| mebel ruang makan | ekspor per kontainer | 400 / 360 / 440 | 3.078.000 / 3.087.500 / 3.097.000 |
| mebel ruang makan | pembeli lokal dan toko mebel | 200 / 160 / 230 | 3.400.000 / 3.400.000 / 3.400.000 |
| mebel ruang makan | proyek dan institusi | 60 / 50 / 70 | 3.100.000 / 3.100.000 / 3.100.000 |
| mebel ruang tidur | ekspor per kontainer | 240 / 220 / 260 | 3.969.000 / 3.981.250 / 3.993.500 |
| mebel ruang tidur | pembeli lokal dan toko mebel | 140 / 110 / 160 | 4.300.000 / 4.300.000 / 4.300.000 |
| mebel ruang tidur | proyek dan institusi | 120 / 100 / 140 | 3.950.000 / 3.950.000 / 3.950.000 |
| lemari dan rak | ekspor per kontainer | 160 / 140 / 180 | 2.511.000 / 2.518.750 / 2.526.500 |
| lemari dan rak | pembeli lokal dan toko mebel | 240 / 190 / 280 | 2.700.000 / 2.700.000 / 2.700.000 |
| lemari dan rak | proyek dan institusi | 140 / 110 / 170 | 2.450.000 / 2.450.000 / 2.450.000 |

Potongan: ekspor 1%, lokal 12%, proyek 5%. Klaim ekspor 0,6%. Retur lokal: ruang makan 1%, ruang tidur 0,8%, lemari 1,2%. Reject (komponen/perakitan/finishing): ruang makan 3%/1,5%/2%, ruang tidur 3%/2%/2,5%, lemari 2,5%/1%/1,5%. KW: 50%/50%/40% @ 1.200.000/1.500.000/900.000. Daur ulang reject 3%/3%/2%. Hari stok jadi 15/15/12, hari WIP 6/6/5, luas 1.800/2.000/1.600. Kapasitas normal 0,80; shift cadangan komponen Rp40 juta.

| Bahan E2 | Kelompok | Harga landed Jan / Feb / Mar | Hari stok | Stok awal | Nilai awal |
|---|---|---|---|---|---|
| papan kayu kering | INTERNAL | 0,00 / 0,00 / 0,00 | 12 | 170 | 1.003.000.000 |
| hardware dan fitting | BELI | 6.500,00 / 6.500,00 / 6.500,00 | 30 | 52.000 | 338.000.000 |
| lem | BELI | 39.393,94 / 39.393,94 / 39.393,94 | 20 | 450 | 17.730.000 |
| cat dan bahan finishing | BELI | 86.734,69 / 86.734,69 / 89.795,92 | 25 | 2.400 | 208.800.000 |
| amplas dan thinner | BELI | 12.000,00 / 12.000,00 / 12.000,00 | 20 | 3.500 | 42.000.000 |
| kemasan dan karton mebel | BELI | 67.500,00 / 67.500,00 / 67.500,00 | 15 | 900 | 60.750.000 |

Pool E2 dasar (Rp juta): listrik 25, air 8, pemeliharaan mesin 20, bangunan 7, rumah tangga 6, mutu 9, asuransi 6; tarif per jam mesin 4.000/1.000/3.500. Porsi variabel: SDM tidak langsung 15%, listrik 50%, air 50%, pemeliharaan mesin 35%, mutu 20%. Porsi biaya bersama E2 0,65.

### Lapis umum
SDM: LANGSUNG 135 orang (4.250.000 dasar, lembur 10%), TIDAK_LANGSUNG 20 (4.300.000, lembur 5%), STAF_PABRIK 12 (8.000.000), JUAL 14 (6.000.000), UMUM 14 (10.000.000); tarif jam harian 23.000; THR Maret, bonus Desember; BPJS Kes 4% (batas 12 juta), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10 juta); hari gaji 5, BPJS 10, akrual 5. Beban umum dasar: sewa kantor 25 juta, jasa profesional 40 juta, ATK 4 juta. Promosi 120 juta, listing lokal 15 juta. Ongkos kirim: pihak luar 60.000/m³, ekspor 55.000, lokal 40.000, proyek 45.000/buah. Komisi ekspor 2%, lokal 1,5%. DSO 30/–/45/40/50; CKPN 1%/–/0,5%/1,5%/2%. DPO bahan 20, DPO lain 20. PPN 11%, porsi PPN masukan 0,9, ekspor tanpa PPN. PPh 22%, koreksi 8 juta/bulan, PPh 25 Rp110 juta/bulan. Kredit investasi Rp6 miliar 12% (angsuran 110 juta), rekening koran Rp600 juta 15% (plafon 3 miliar), kas minimum 1,2 miliar.

## 3. Langkah hitung per bulan

### Januari 2027 (31 hari kalender, 25 hari kerja)

#### E2: rencana produksi dan stasiun (K-121a, K-123)
| Produk | Stok awal | Jual | Target = jual bulan berikut × hari ÷ hari kalender | Produksi | Stok akhir | Input komponen | Reject | Penjualan KW |
|---|---|---|---|---|---|---|---|---|
| mebel ruang makan | 330,00 | 660,00 | 570 × 15 ÷ 31 = 275,81 | 605,81 | 275,81 | 646,99 | 41,19 | 24.712.171,89 |
| mebel ruang tidur | 230,00 | 500,00 | 430 × 15 ÷ 31 = 208,06 | 478,06 | 208,06 | 515,80 | 37,74 | 28.304.059,24 |
| lemari dan rak | 230,00 | 540,00 | 440 × 12 ÷ 31 = 170,32 | 480,32 | 170,32 | 505,19 | 24,87 | 8.953.199,72 |

| Stasiun | Jam mesin | Jam tersedia | Utilisasi | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|
| komponen | 1.387,03 | 1.472,00 | 0,9423 | 0 | 0,00 |
| perakitan | 536,18 | 760,00 | 0,7055 | 0 | 0,00 |
| ampelas dan finishing | 423,55 | 752,00 | 0,5632 | 0 | 0,00 |
| kemas | 156,42 | 380,00 | 0,4116 | 0 | 0,00 |
Utilisasi penentu E2 = 0,9423; faktor serap E2 = min(1; 0,9423 ÷ 0,80) = 1,0000.

#### E2: pemakaian dan pembelian bahan satuan (K-124, K-126)
| Bahan | Stok awal | Pemakaian | Target | Pembelian satuan | Harga | Pembelian Rp | Harga rata-rata | Pemakaian Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| papan kayu kering | 170,00 | 289,03 | 125,08 | 244,12 | 6.595.535,51 | 1.610.076.897,04 | 6.310.009,26 | 1.823.795.882,79 | 789.281.014,25 |
| hardware dan fitting | 52.000,00 | 28.419,06 | 30.743,42 | 7.162,47 | 6.500,00 | 46.556.075,13 | 6.500,00 | 184.723.874,79 | 199.832.200,33 |
| lem | 450,00 | 561,69 | 405,05 | 516,74 | 39.393,94 | 20.356.291,06 | 39.396,76 | 22.128.679,79 | 15.957.611,27 |
| cat dan bahan finishing | 2.400,00 | 2.111,87 | 1.904,42 | 1.616,29 | 86.734,69 | 140.188.013,50 | 86.893,23 | 183.507.175,02 | 165.480.838,48 |
| amplas dan thinner | 3.500,00 | 4.307,67 | 3.108,40 | 3.916,07 | 12.000,00 | 46.992.827,71 | 12.000,00 | 51.692.019,83 | 37.300.807,88 |
| kemasan dan karton mebel | 900,00 | 1.723,07 | 932,52 | 1.755,59 | 67.500,00 | 118.502.157,91 | 67.500,00 | 116.307.044,61 | 62.945.113,29 |
Pembelian papan E2 = **volume transfer** 244,12 m³ (K-142); harga papan = biaya per m³ papan E3 bulan ini (dihitung di bawah).

#### E3: rencana papan, rendemen, kapasitas (K-21..K-23)
- Jual = 240 + 244,12 = 484,12 m³; target = 492,42 × 8 ÷ 31 = 127,08; produksi = 484,12 + 127,08 − 120,00 = **491,19** m³; stok akhir 127,08.
- Masuk kiln = 491,19 ÷ 0,96 = 511,66; input produksi (kayu bulat masuk gergaji) = 491,19 ÷ 0,48 = **1.023,32** m³; sebetan terbentuk = × 0,44 = 450,26 m³.
- penggergajian: jam mesin 255,83, tersedia 360,00, utilisasi 0,7106, kekurangan jam 0,00, shift dibuka 0.
- pengeringan kiln: jam mesin 1.279,15, tersedia 1.710,00, utilisasi 0,7480, kekurangan jam 0,00, shift dibuka 0.
- Utilisasi penentu E3 = 0,7480; faktor serap = min(1; 0,7480 ÷ 0,85) = **0,880045**.
- Upah borongan E3 = m³ keluar gergaji 511,66 × 35.000 × 1.05 = **18.803.442,93**.

#### E3: bahan, sebetan, energi (K-23a, K-23b, K-24..K-28)
| Bahan | Stok awal | Pemakaian | Target | Beli | Landed | Harga | Beli Rp | Rata-rata | Pemakaian Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| kayu bulat | 750,00 | 1.033,55 | 737,56 | 1.021,11 | 2.434.000,00 | 2.483.673,47 | 2.536.103.308,77 | 2.499.056,42 | 2.582.899.235,61 | 1.843.204.073,16 |
| bahan penolong penggergajian | 1.100,00 | 1.023,32 | 1.095,39 | 1.018,70 | 42.000,00 | 42.000,00 | 42.785.516,41 | 42.000,00 | 42.979.298,12 | 46.006.218,29 |
- Sebetan: stok awal 90,00 m³ / Rp12.240.000,00; terbentuk 450,26 × 136.000 = kredit **61.235.266,66**; target 112,46; terjual 427,80 m³; rata-rata 136.000,00; beban pokok sebetan **58.180.754,98**; pendapatan = 427,80 × 160.000 = **68.447.947,04**; beban olah 15% = 10.267.192,06; saldo akhir 112,46 m³ / Rp15.294.511,68.
- Energi E3 = penggergajian/listrik 26.842.106,65 + pengeringan kiln/listrik 22.368.422,21 + pengeringan kiln/panas boiler 129.582.583,84 = **178.793.112,71**.

#### SDM lapis umum (K-51..K-58)
| Kelompok | Gaji | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 662.681.250,00 | 264.294.636,50 | 50.203.125,00 | 50.203.125,00 | 61.689.600,00 | 1.089.071.736,50 | 149.512.239,76 | 19.899.870,97 | 350.203.125,00 | 50.203.125,00 |
| TIDAK_LANGSUNG | 94.815.000,00 | 0,00 | 7.525.000,00 | 7.525.000,00 | 9.246.720,00 | 119.111.720,00 | 15.292.741,94 | 2.982.812,90 | 52.525.000,00 | 7.525.000,00 |
| STAF_PABRIK | 100.800.000,00 | 0,00 | 8.400.000,00 | 8.400.000,00 | 10.321.920,00 | 127.921.920,00 | 16.258.064,52 | 3.329.651,61 | 68.400.000,00 | 8.400.000,00 |
| JUAL | 88.200.000,00 | 0,00 | 7.350.000,00 | 7.350.000,00 | 9.031.680,00 | 111.931.680,00 | 14.225.806,45 | 2.913.445,16 | 47.350.000,00 | 7.350.000,00 |
| UMUM | 147.000.000,00 | 0,00 | 12.250.000,00 | 12.250.000,00 | 14.912.800,00 | 186.412.800,00 | 23.709.677,42 | 4.810.580,65 | 82.250.000,00 | 12.250.000,00 |
Upah harian LANGSUNG = borongan E3 18.803.442,93 + shift E3 0,00 + upah harian dan borongan E2 245.491.193,57 + shift E2 0,00.

#### E3: overhead, biaya produksi, barang jadi (K-29..K-35)
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 41.689.102,00 | 8.337.820,40 | 33.351.281,60 | 29.350.637,11 | 0,00 |
| staf pabrik | 44.772.672,00 | 0,00 | 44.772.672,00 | 39.401.977,53 | 0,00 |
| penyusutan pabrik | 27.222.222,22 | 0,00 | 27.222.222,22 | 23.956.787,48 | 0,00 |
| listrik pabrik | 30.150.000,00 | 15.075.000,00 | 15.075.000,00 | 13.266.682,21 | 18.511.797,69 |
| air dan utilitas | 6.030.000,00 | 3.015.000,00 | 3.015.000,00 | 2.653.336,44 | 3.085.299,62 |
| pemeliharaan mesin | 28.140.000,00 | 11.256.000,00 | 16.884.000,00 | 14.858.684,08 | 23.139.747,11 |
| pemeliharaan bangunan | 6.030.000,00 | 0,00 | 6.030.000,00 | 5.306.672,88 | 0,00 |
| rumah tangga pabrik | 5.025.000,00 | 0,00 | 5.025.000,00 | 4.422.227,40 | 0,00 |
| mutu dan laboratorium | 6.030.000,00 | 1.206.000,00 | 4.824.000,00 | 4.245.338,31 | 0,00 |
| asuransi pabrik | 7.035.000,00 | 0,00 | 7.035.000,00 | 6.191.118,37 | 0,00 |
- Overhead papan = 182.543.282,21 + 44.736.844,42 = **227.280.126,63**; beban kapasitas menganggur E3 **19.580.714,01**.
- Upah langsung papan = biaya SDM LANGSUNG 1.089.071.736,50 × 0,35 = **381.175.107,77**.
- Biaya produksi = bahan 2.625.878.533,73 + upah 381.175.107,77 + energi 178.793.112,71 + overhead 227.280.126,63 − kredit sebetan 61.235.266,66 = **3.351.891.614,19**.
- WIP akhir = 3.351.891.614,19 × 6 ÷ 31 = 648.753.215,65; biaya selesai = 3.351.891.614,19 + 620.000.000,00 − 648.753.215,65 = 3.323.138.398,54.
- Biaya per m³ = (708.000.000,00 + 3.323.138.398,54) ÷ (120,00 + 491,19) = **6.595.535,51** = harga transfer.
- Beban pokok papan = 484,12 × 6.595.535,51 = 3.193.005.419,66 (transfer 1.610.076.897,04); saldo jadi akhir 838.132.978,88.
- Beban pokok E3 ke lapis umum = 3.193.005.419,66 + 19.580.714,01 + 58.180.754,98 = **3.270.766.888,65**.

#### E3: pendapatan (K-10..K-14)
- penjualan kayu olahan ke pihak luar: 240,00 × 7.800.000,00 = 1.872.000.000,00; potongan 56.160.000,00; klaim 7.488.000,00; retur 9.079.200,00; neto **1.799.272.800,00**; dasar piutang/PPN 1.799.272.800,00.
- transfer ke produksi mebel: 244,12 × 6.595.535,51 = 1.610.076.897,04; potongan 0,00; klaim 0,00; retur 0,00; neto **1.610.076.897,04**; dasar piutang/PPN 0,00.

#### E2: overhead, upah, biaya produksi (K-128..K-135)
| Pool | Nilai (dasar) | Variabel | Tetap terserap | Mengikuti kegiatan |
|---|---|---|---|---|
| SDM tidak langsung | 77.422.618,00 | 11.613.392,70 | 65.809.225,30 | 0,00 |
| staf pabrik | 83.149.248,00 | 0,00 | 83.149.248,00 | 0,00 |
| penyusutan pabrik | 50.555.555,56 | 0,00 | 50.555.555,56 | 0,00 |
| listrik pabrik | 25.125.000,00 | 12.562.500,00 | 12.562.500,00 | 10.062.768,50 |
| air dan utilitas | 8.040.000,00 | 4.020.000,00 | 4.020.000,00 | 2.515.692,12 |
| pemeliharaan mesin | 20.100.000,00 | 7.035.000,00 | 13.065.000,00 | 8.804.922,43 |
| pemeliharaan bangunan | 7.035.000,00 | 0,00 | 7.035.000,00 | 0,00 |
| rumah tangga pabrik | 6.030.000,00 | 0,00 | 6.030.000,00 | 0,00 |
| mutu dan laboratorium | 9.045.000,00 | 1.809.000,00 | 7.236.000,00 | 0,00 |
| asuransi pabrik | 6.030.000,00 | 0,00 | 6.030.000,00 | 0,00 |
Biaya SDM LANGSUNG × 0,65 = 707.896.628,72; upah harian dan borongan E2 245.491.193,57; shift E2 0,00; sisa 462.405.435,15 dibagi menurut jam orang (jumlah 10.446,02). Beban kapasitas menganggur E2 0,00.

| Produk | Bahan | Upah b1 | Upah b2 (shift) | Upah b3 (sisa) | Energi | Overhead | Biaya produksi | WIP akhir | Biaya selesai | Biaya per buah | Beban pokok | Saldo jadi akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mebel ruang makan | 871.037.025,58 | 92.604.875,72 | 0,00 | 168.601.246,50 | 9.692.121,01 | 114.878.964,30 | 1.256.814.233,11 | 243.254.367,70 | 1.343.559.865,41 | 2.193.893,69 | 1.447.969.832,69 | 605.090.032,72 |
| mebel ruang tidur | 865.725.678,91 | 85.660.247,53 | 0,00 | 169.423.106,24 | 9.461.515,93 | 114.164.575,83 | 1.244.435.124,45 | 240.858.411,18 | 1.303.576.713,26 | 2.734.322,47 | 1.367.161.232,60 | 568.915.480,66 |
| lemari dan rak | 645.391.972,34 | 67.226.070,32 | 0,00 | 124.381.082,42 | 6.900.834,78 | 84.872.264,47 | 928.772.224,33 | 149.801.971,67 | 1.008.970.252,66 | 1.954.703,81 | 1.055.540.055,84 | 332.930.196,82 |

#### E2: pendapatan (K-110..K-114)
| Produk | Kanal | Volume | Harga | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|---|---|
| mebel ruang makan | ekspor per kontainer | 400 | 3.078.000,00 | 1.231.200.000,00 | 12.312.000,00 | 7.387.200,00 | 0,00 | 1.211.500.800,00 |
| mebel ruang makan | pembeli lokal dan toko mebel | 200 | 3.400.000,00 | 680.000.000,00 | 81.600.000,00 | 0,00 | 5.984.000,00 | 592.416.000,00 |
| mebel ruang makan | proyek dan institusi | 60 | 3.100.000,00 | 186.000.000,00 | 9.300.000,00 | 0,00 | 0,00 | 176.700.000,00 |
| mebel ruang tidur | ekspor per kontainer | 240 | 3.969.000,00 | 952.560.000,00 | 9.525.600,00 | 5.715.360,00 | 0,00 | 937.319.040,00 |
| mebel ruang tidur | pembeli lokal dan toko mebel | 140 | 4.300.000,00 | 602.000.000,00 | 72.240.000,00 | 0,00 | 4.238.080,00 | 525.521.920,00 |
| mebel ruang tidur | proyek dan institusi | 120 | 3.950.000,00 | 474.000.000,00 | 23.700.000,00 | 0,00 | 0,00 | 450.300.000,00 |
| lemari dan rak | ekspor per kontainer | 160 | 2.511.000,00 | 401.760.000,00 | 4.017.600,00 | 2.410.560,00 | 0,00 | 395.331.840,00 |
| lemari dan rak | pembeli lokal dan toko mebel | 240 | 2.700.000,00 | 648.000.000,00 | 77.760.000,00 | 0,00 | 6.842.880,00 | 563.397.120,00 |
| lemari dan rak | proyek dan institusi | 140 | 2.450.000,00 | 343.000.000,00 | 17.150.000,00 | 0,00 | 0,00 | 325.850.000,00 |

#### Laba rugi (K-100, K-142)
- Pendapatan bersih = neto kanal 8.587.686.417,04 + sebetan 68.447.947,04 + KW 61.969.430,85 − penjualan internal 1.610.076.897,04 = **7.108.026.897,88**.
- Beban pokok = E3 3.270.766.888,65 + E2 3.870.671.121,12 − internal 1.610.076.897,04 = **5.531.361.112,74**; laba kotor 1.576.665.785,14.
- Beban penjualan = kirim 96.000.000,00 + komisi 76.103.059,20 + promosi 120.600.000,00 + listing 15.000.000,00 + SDM JUAL 111.931.680,00 + penyusutan JUAL 7.812.500,00 + kerugian piutang 15.533.051,84 + beban olah sebetan 10.267.192,06 = **453.247.483,10**.
- Beban umum = GA 69.345.000,00 + SDM UMUM 186.412.800,00 + penyusutan UMUM 2.500.000,00 + imbalan 14.000.000,00 + amortisasi dibayar di muka 6.000.000,00 = **278.257.800,00**.
- Lain-lain = laba pelepasan 0,00 + lain-lain 0,00 = 0,00; laba usaha **845.160.502,05**; penyusutan total 88.090.277,78; EBITDA 933.250.779,83.
- Beban keuangan = bunga KI 60.000.000,00 + bunga RK 7.500.000,00 + bunga sewa 0,00 − pendapatan bunga 1.500.000,00 = 66.000.000,00; laba sebelum pajak **779.160.502,05**.
- PPh tahun berjalan = max(0; 787.160.502,05) × 22% = 173.175.310,45; beban bulan ini 173.175.310,45; laba bersih **605.985.191,60**.

#### Pajak dan modal kerja (K-80..K-96)
- PPN keluaran = (dasar kanal kena PPN 4.433.457.840,00 + sebetan + KW) × 11% = 502.026.273,97.
- Pembelian bersih = E3 2.578.888.825,18 + E2 1.982.672.262,33 − internal 1.610.076.897,04 = 2.951.484.190,48; dasar non-bahan 752.025.003,96 (overhead tunai kedua engine 440.812.811,90); capex 650.000.000,00.
- PPN masukan = (2.951.484.190,48 + 752.025.003,96 + 650.000.000,00) × 11% × 0,9 = 430.997.410,25; setoran 200.000.000,00; saldo PPN 200.000.000,00 → **71.028.863,72**.
- Utang PPh = 0,00 + 173.175.310,45 − 110.000.000,00 = **63.175.310,45**.
- Piutang: penjualan kayu olahan ke pihak luar 1.932.767.233,55 (CKPN 19.327.672,34); transfer ke produksi mebel 0,00 (CKPN 0,00); ekspor per kontainer 3.693.123.406,45 (CKPN 18.465.617,03); pembeli lokal dan toko mebel 2.408.105.670,19 (CKPN 36.121.585,05); proyek dan institusi 1.705.908.870,97 (CKPN 34.118.177,42).
- Persediaan = bahan E3 1.889.210.291,45 + bahan E2 1.270.797.585,51 + WIP 1.282.667.966,20 + jadi 2.345.068.689,09 + sebetan 15.294.511,68 = 6.803.039.043,92.
- Aset modal kerja **16.500.911.173,24**; liabilitas modal kerja = utang bahan 2.092.697.500,22 + utang lain 533.209.986,68 + akrual 82.283.518,05 + THR 600.728.125,00 + gaji 218.998.530,08 + BPJS 33.936.361,29 + bonus 85.728.125,00 + imbalan 634.000.000,00 + PPh 63.175.310,45 + PPN 71.028.863,72 = **4.415.786.320,48**.

#### Arus kas dan neraca (K-71, K-102, K-103)
- Operasi = 605.985.191,60 + 88.090.277,78 − 0,00 − (16.500.911.173,24 − 16.159.720.000,00) + (4.415.786.320,48 − 3.905.300.000,00) = **863.370.616,62**.
- Investasi = 0,00 − 650.000.000,00 = **-650.000.000,00**; pendanaan sebelum revolver = −110.000.000,00 − pokok sewa 0,00 − dividen 0,00 = **-110.000.000,00**.
- Kas sebelum revolver = 1.900.000.000,00 + 863.370.616,62 + -650.000.000,00 + -110.000.000,00 = 2.003.370.616,62; revolver -600.000.000,00; kas akhir **1.403.370.616,62** (cek metode langsung: 1.403.370.616,62).
- Aset = kas + modal kerja + aset tetap neto 9.896.909.722,22 + AdP 650.000.000,00 + hak guna 0,00 = **28.451.191.512,08**; liabilitas = 4.415.786.320,48 + pinjaman 5.890.000.000,00 + sewa 0,00 = **10.305.786.320,48**; ekuitas = 8.000.000.000,00 + saldo laba 10.145.405.191,60 = **18.145.405.191,60**.

### Februari 2027 (28 hari kalender, 23 hari kerja)

#### E2: rencana produksi dan stasiun (K-121a, K-123)
| Produk | Stok awal | Jual | Target = jual bulan berikut × hari ÷ hari kalender | Produksi | Stok akhir | Input komponen | Reject | Penjualan KW |
|---|---|---|---|---|---|---|---|---|
| mebel ruang makan | 275,81 | 570,00 | 740 × 15 ÷ 28 = 396,43 | 690,62 | 396,43 | 737,58 | 46,95 | 28.171.988,75 |
| mebel ruang tidur | 208,06 | 430,00 | 560 × 15 ÷ 28 = 300,00 | 521,94 | 300,00 | 563,14 | 41,20 | 30.901.462,78 |
| lemari dan rak | 170,32 | 440,00 | 630 × 12 ÷ 28 = 270,00 | 539,68 | 270,00 | 567,62 | 27,94 | 10.059.572,28 |

| Stasiun | Jam mesin | Jam tersedia | Utilisasi | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|
| komponen | 1.550,53 | 1.354,24 | 1,1449 | 1 | 42.000.000,00 |
| perakitan | 599,16 | 699,20 | 0,8569 | 0 | 0,00 |
| ampelas dan finishing | 473,75 | 691,84 | 0,6848 | 0 | 0,00 |
| kemas | 175,22 | 349,60 | 0,5012 | 0 | 0,00 |
Utilisasi penentu E2 = 1,1449; faktor serap E2 = min(1; 1,1449 ÷ 0,80) = 1,0000.

#### E2: pemakaian dan pembelian bahan satuan (K-124, K-126)
| Bahan | Stok awal | Pemakaian | Target | Pembelian satuan | Harga | Pembelian Rp | Harga rata-rata | Pemakaian Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| papan kayu kering | 125,08 | 323,13 | 144,37 | 342,42 | 6.552.835,29 | 2.243.813.611,30 | 6.487.865,31 | 2.096.447.215,49 | 936.647.410,05 |
| hardware dan fitting | 30.743,42 | 31.768,20 | 36.067,79 | 37.092,57 | 6.500,00 | 241.101.725,96 | 6.500,00 | 206.493.273,68 | 234.440.652,62 |
| lem | 405,05 | 627,83 | 470,13 | 692,91 | 39.393,94 | 27.296.505,02 | 39.394,98 | 24.733.179,70 | 18.520.936,59 |
| cat dan bahan finishing | 1.904,42 | 2.361,48 | 2.207,53 | 2.664,59 | 86.734,69 | 231.112.008,69 | 86.800,77 | 204.977.903,50 | 191.614.943,67 |
| amplas dan thinner | 3.108,40 | 4.818,02 | 3.600,23 | 5.309,85 | 12.000,00 | 63.718.200,93 | 12.000,00 | 57.816.252,21 | 43.202.756,60 |
| kemasan dan karton mebel | 932,52 | 1.927,21 | 1.080,07 | 2.074,76 | 67.500,00 | 140.046.105,93 | 67.500,00 | 130.086.567,47 | 72.904.651,75 |
Pembelian papan E2 = **volume transfer** 342,42 m³ (K-142); harga papan = biaya per m³ papan E3 bulan ini (dihitung di bawah).

#### E3: rencana papan, rendemen, kapasitas (K-21..K-23)
- Jual = 150 + 342,42 = 492,42 m³; target = 622,89 × 8 ÷ 28 = 177,97; produksi = 492,42 + 177,97 − 127,08 = **543,31** m³; stok akhir 177,97.
- Masuk kiln = 543,31 ÷ 0,96 = 565,95; input produksi (kayu bulat masuk gergaji) = 543,31 ÷ 0,48 = **1.131,90** m³; sebetan terbentuk = × 0,44 = 498,04 m³.
- penggergajian: jam mesin 282,97, tersedia 331,20, utilisasi 0,8544, kekurangan jam 0,00, shift dibuka 0.
- pengeringan kiln: jam mesin 1.414,87, tersedia 1.573,20, utilisasi 0,8994, kekurangan jam 0,00, shift dibuka 0.
- Utilisasi penentu E3 = 0,8994; faktor serap = min(1; 0,8994 ÷ 0,85) = **1,000000**.
- Upah borongan E3 = m³ keluar gergaji 565,95 × 35.000 × 1.05 = **20.798.644,52**.

#### E3: bahan, sebetan, energi (K-23a, K-23b, K-24..K-28)
| Bahan | Stok awal | Pemakaian | Target | Beli | Landed | Harga | Beli Rp | Rata-rata | Pemakaian Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| kayu bulat | 737,56 | 1.143,22 | 910,30 | 1.315,96 | 2.434.000,00 | 2.483.673,47 | 3.268.418.787,24 | 2.489.198,54 | 2.845.696.604,65 | 2.265.926.255,75 |
| bahan penolong penggergajian | 1.095,39 | 1.131,90 | 1.351,94 | 1.388,45 | 42.000,00 | 42.000,00 | 58.314.850,87 | 42.000,00 | 47.539.758,90 | 56.781.310,26 |
- Sebetan: stok awal 112,46 m³ / Rp15.294.511,68; terbentuk 498,04 × 136.000 = kredit **67.732.837,44**; target 138,80; terjual 471,70 m³; rata-rata 136.000,00; beban pokok sebetan **64.150.717,97**; pendapatan = 471,70 × 160.000 = **75.471.432,91**; beban olah 15% = 11.320.714,94; saldo akhir 138,80 m³ / Rp18.876.631,14.
- Energi E3 = penggergajian/listrik 29.838.728,67 + pengeringan kiln/listrik 24.865.607,22 + pengeringan kiln/panas boiler 144.049.034,94 = **198.753.370,82**.

#### SDM lapis umum (K-51..K-58)
| Kelompok | Gaji | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 662.681.250,00 | 337.423.121,06 | 50.203.125,00 | 50.203.125,00 | 61.689.600,00 | 1.162.200.221,06 | 178.590.066,26 | 22.032.000,00 | 400.406.250,00 | 100.406.250,00 |
| TIDAK_LANGSUNG | 94.815.000,00 | 0,00 | 7.525.000,00 | 7.525.000,00 | 9.246.720,00 | 119.111.720,00 | 16.931.250,00 | 3.302.400,00 | 60.050.000,00 | 15.050.000,00 |
| STAF_PABRIK | 100.800.000,00 | 0,00 | 8.400.000,00 | 8.400.000,00 | 10.321.920,00 | 127.921.920,00 | 18.000.000,00 | 3.686.400,00 | 76.800.000,00 | 16.800.000,00 |
| JUAL | 88.200.000,00 | 0,00 | 7.350.000,00 | 7.350.000,00 | 9.031.680,00 | 111.931.680,00 | 15.750.000,00 | 3.225.600,00 | 54.700.000,00 | 14.700.000,00 |
| UMUM | 147.000.000,00 | 0,00 | 12.250.000,00 | 12.250.000,00 | 14.912.800,00 | 186.412.800,00 | 26.250.000,00 | 5.326.000,00 | 94.500.000,00 | 24.500.000,00 |
Upah harian LANGSUNG = borongan E3 20.798.644,52 + shift E3 0,00 + upah harian dan borongan E2 274.624.476,55 + shift E2 42.000.000,00.

#### E3: overhead, biaya produksi, barang jadi (K-29..K-35)
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 41.689.102,00 | 8.337.820,40 | 33.351.281,60 | 33.351.281,60 | 0,00 |
| staf pabrik | 44.772.672,00 | 0,00 | 44.772.672,00 | 44.772.672,00 | 0,00 |
| penyusutan pabrik | 42.508.951,21 | 0,00 | 42.508.951,21 | 42.508.951,21 | 0,00 |
| listrik pabrik | 30.300.750,00 | 15.150.375,00 | 15.150.375,00 | 15.150.375,00 | 20.578.433,56 |
| air dan utilitas | 6.060.150,00 | 3.030.075,00 | 3.030.075,00 | 3.030.075,00 | 3.429.738,93 |
| pemeliharaan mesin | 28.280.700,00 | 11.312.280,00 | 16.968.420,00 | 16.968.420,00 | 25.723.041,95 |
| pemeliharaan bangunan | 6.060.150,00 | 0,00 | 6.060.150,00 | 6.060.150,00 | 0,00 |
| rumah tangga pabrik | 5.050.125,00 | 0,00 | 5.050.125,00 | 5.050.125,00 | 0,00 |
| mutu dan laboratorium | 6.060.150,00 | 1.212.030,00 | 4.848.120,00 | 4.848.120,00 | 0,00 |
| asuransi pabrik | 7.070.175,00 | 0,00 | 7.070.175,00 | 7.070.175,00 | 0,00 |
- Overhead papan = 217.852.925,21 + 49.731.214,44 = **267.584.139,66**; beban kapasitas menganggur E3 **0,00**.
- Upah langsung papan = biaya SDM LANGSUNG 1.162.200.221,06 × 0,35 = **406.770.077,37**.
- Biaya produksi = bahan 2.893.236.363,55 + upah 406.770.077,37 + energi 198.753.370,82 + overhead 267.584.139,66 − kredit sebetan 67.732.837,44 = **3.698.611.113,96**.
- WIP akhir = 3.698.611.113,96 × 6 ÷ 28 = 792.559.524,42; biaya selesai = 3.698.611.113,96 + 648.753.215,65 − 792.559.524,42 = 3.554.804.805,19.
- Biaya per m³ = (838.132.978,88 + 3.554.804.805,19) ÷ (127,08 + 543,31) = **6.552.835,29** = harga transfer.
- Beban pokok papan = 492,42 × 6.552.835,29 = 3.226.738.905,09 (transfer 2.243.813.611,30); saldo jadi akhir 1.166.198.878,97.
- Beban pokok E3 ke lapis umum = 3.226.738.905,09 + 0,00 + 64.150.717,97 = **3.290.889.623,07**.

#### E3: pendapatan (K-10..K-14)
- penjualan kayu olahan ke pihak luar: 150,00 × 7.800.000,00 = 1.170.000.000,00; potongan 35.100.000,00; klaim 4.680.000,00; retur 5.674.500,00; neto **1.124.545.500,00**; dasar piutang/PPN 1.124.545.500,00.
- transfer ke produksi mebel: 342,42 × 6.552.835,29 = 2.243.813.611,30; potongan 0,00; klaim 0,00; retur 0,00; neto **2.243.813.611,30**; dasar piutang/PPN 0,00.

#### E2: overhead, upah, biaya produksi (K-128..K-135)
| Pool | Nilai (dasar) | Variabel | Tetap terserap | Mengikuti kegiatan |
|---|---|---|---|---|
| SDM tidak langsung | 77.422.618,00 | 11.613.392,70 | 65.809.225,30 | 0,00 |
| staf pabrik | 83.149.248,00 | 0,00 | 83.149.248,00 | 0,00 |
| penyusutan pabrik | 78.945.195,11 | 0,00 | 78.945.195,11 | 0,00 |
| listrik pabrik | 25.250.625,00 | 12.625.312,50 | 12.625.312,50 | 11.306.887,24 |
| air dan utilitas | 8.080.200,00 | 4.040.100,00 | 4.040.100,00 | 2.826.721,81 |
| pemeliharaan mesin | 20.200.500,00 | 7.070.175,00 | 13.130.325,00 | 9.893.526,33 |
| pemeliharaan bangunan | 7.070.175,00 | 0,00 | 7.070.175,00 | 0,00 |
| rumah tangga pabrik | 6.060.150,00 | 0,00 | 6.060.150,00 | 0,00 |
| mutu dan laboratorium | 9.090.225,00 | 1.818.045,00 | 7.272.180,00 | 0,00 |
| asuransi pabrik | 6.060.150,00 | 0,00 | 6.060.150,00 | 0,00 |
Biaya SDM LANGSUNG × 0,65 = 755.430.143,69; upah harian dan borongan E2 274.624.476,55; shift E2 42.000.000,00; sisa 438.805.667,14 dibagi menurut jam orang (jumlah 11.677,72). Beban kapasitas menganggur E2 0,00.

| Produk | Bahan | Upah b1 | Upah b2 (shift) | Upah b3 (sisa) | Energi | Overhead | Biaya produksi | WIP akhir | Biaya selesai | Biaya per buah | Beban pokok | Saldo jadi akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mebel ruang makan | 1.015.036.705,73 | 105.569.980,99 | 15.983.243,51 | 163.158.405,84 | 11.104.307,49 | 128.884.073,72 | 1.439.736.717,28 | 308.515.010,84 | 1.374.476.074,13 | 2.048.331,52 | 1.167.548.967,68 | 812.017.139,17 |
| mebel ruang tidur | 965.906.255,58 | 93.521.106,95 | 15.253.969,83 | 157.016.407,19 | 10.381.428,10 | 122.713.962,40 | 1.364.793.130,05 | 292.455.670,73 | 1.313.195.870,51 | 2.578.234,73 | 1.108.640.932,88 | 773.470.418,29 |
| lemari dan rak | 739.611.430,75 | 75.533.388,61 | 10.762.786,66 | 118.630.854,12 | 7.792.358,68 | 93.758.185,37 | 1.046.089.004,18 | 186.801.607,89 | 1.009.089.367,96 | 1.890.168,40 | 831.674.096,48 | 510.345.468,30 |

#### E2: pendapatan (K-110..K-114)
| Produk | Kanal | Volume | Harga | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|---|---|
| mebel ruang makan | ekspor per kontainer | 360 | 3.087.500,00 | 1.111.500.000,00 | 11.115.000,00 | 6.669.000,00 | 0,00 | 1.093.716.000,00 |
| mebel ruang makan | pembeli lokal dan toko mebel | 160 | 3.400.000,00 | 544.000.000,00 | 65.280.000,00 | 0,00 | 4.787.200,00 | 473.932.800,00 |
| mebel ruang makan | proyek dan institusi | 50 | 3.100.000,00 | 155.000.000,00 | 7.750.000,00 | 0,00 | 0,00 | 147.250.000,00 |
| mebel ruang tidur | ekspor per kontainer | 220 | 3.981.250,00 | 875.875.000,00 | 8.758.750,00 | 5.255.250,00 | 0,00 | 861.861.000,00 |
| mebel ruang tidur | pembeli lokal dan toko mebel | 110 | 4.300.000,00 | 473.000.000,00 | 56.760.000,00 | 0,00 | 3.329.920,00 | 412.910.080,00 |
| mebel ruang tidur | proyek dan institusi | 100 | 3.950.000,00 | 395.000.000,00 | 19.750.000,00 | 0,00 | 0,00 | 375.250.000,00 |
| lemari dan rak | ekspor per kontainer | 140 | 2.518.750,00 | 352.625.000,00 | 3.526.250,00 | 2.115.750,00 | 0,00 | 346.983.000,00 |
| lemari dan rak | pembeli lokal dan toko mebel | 190 | 2.700.000,00 | 513.000.000,00 | 61.560.000,00 | 0,00 | 5.417.280,00 | 446.022.720,00 |
| lemari dan rak | proyek dan institusi | 110 | 2.450.000,00 | 269.500.000,00 | 13.475.000,00 | 0,00 | 0,00 | 256.025.000,00 |

#### Laba rugi (K-100, K-142)
- Pendapatan bersih = neto kanal 7.782.309.711,30 + sebetan 75.471.432,91 + KW 69.133.023,81 − penjualan internal 2.243.813.611,30 = **5.683.100.556,72**.
- Beban pokok = E3 3.290.889.623,07 + E2 3.107.863.997,04 − internal 2.243.813.611,30 = **4.154.940.008,81**; laba kotor 1.528.160.547,91.
- Beban penjualan = kirim 78.700.000,00 + komisi 66.044.184,00 + promosi 121.203.000,00 + listing 15.000.000,00 + SDM JUAL 111.931.680,00 + penyusutan JUAL 7.812.500,00 + kerugian piutang -13.590.162,87 + beban olah sebetan 11.320.714,94 = **398.421.916,06**.
- Beban umum = GA 69.691.725,00 + SDM UMUM 186.412.800,00 + penyusutan UMUM 2.500.000,00 + imbalan 14.000.000,00 + amortisasi dibayar di muka 6.000.000,00 = **278.604.525,00**.
- Lain-lain = laba pelepasan 0,00 + lain-lain 4.000.000,00 = 4.000.000,00; laba usaha **855.134.106,84**; penyusutan total 131.766.646,33; EBITDA 986.900.753,17.
- Beban keuangan = bunga KI 58.900.000,00 + bunga RK 0,00 + bunga sewa 0,00 − pendapatan bunga 1.500.000,00 = 57.400.000,00; laba sebelum pajak **797.734.106,84**.
- PPh tahun berjalan = max(0; 1.592.894.608,89) × 22% = 350.436.813,96; beban bulan ini 177.261.503,51; laba bersih **620.472.603,34**.

#### Pajak dan modal kerja (K-80..K-96)
- PPN keluaran = (dasar kanal kena PPN 3.235.936.100,00 + sebetan + KW) × 11% = 371.859.461,24.
- Pembelian bersih = E3 3.326.733.638,11 + E2 2.947.088.157,83 − internal 2.243.813.611,30 = 4.030.008.184,64; dasar non-bahan 768.399.479,85 (overhead tunai kedua engine 472.484.039,91); capex 400.000.000,00.
- PPN masukan = (4.030.008.184,64 + 768.399.479,85 + 400.000.000,00) × 11% × 0,9 = 514.642.358,78; setoran 71.028.863,72; saldo PPN 71.028.863,72 → **-142.782.897,55**.
- Utang PPh = 63.175.310,45 + 177.261.503,51 − 110.000.000,00 = **130.436.813,96**.
- Piutang: penjualan kayu olahan ke pihak luar 1.337.405.898,21 (CKPN 13.374.058,98); transfer ke produksi mebel 0,00 (CKPN 0,00); ekspor per kontainer 3.700.542.857,14 (CKPN 18.502.714,29); pembeli lokal dan toko mebel 2.113.544.022,86 (CKPN 31.703.160,34); proyek dan institusi 1.543.147.767,86 (CKPN 30.862.955,36).
- Persediaan = bahan E3 2.322.707.566,01 + bahan E2 1.497.331.351,28 + WIP 1.580.331.813,88 + jadi 3.262.031.904,74 + sebetan 18.876.631,14 = 8.681.279.267,05.
- Aset modal kerja **17.341.476.924,16**; liabilitas modal kerja = utang bahan 3.163.556.424,94 + utang lain 603.193.591,68 + akrual 96.817.100,88 + THR 686.456.250,00 + gaji 255.521.316,26 + BPJS 37.572.400,00 + bonus 171.456.250,00 + imbalan 633.000.000,00 + PPh 130.436.813,96 + PPN -142.782.897,55 = **5.635.227.250,17**.

#### Arus kas dan neraca (K-71, K-102, K-103)
- Operasi = 620.472.603,34 + 131.766.646,33 − 0,00 − (17.341.476.924,16 − 16.500.911.173,24) + (5.635.227.250,17 − 4.415.786.320,48) = **1.131.114.428,44**.
- Investasi = 0,00 − 400.000.000,00 = **-400.000.000,00**; pendanaan sebelum revolver = −110.000.000,00 − pokok sewa 40.000.000,00 − dividen 0,00 = **-150.000.000,00**.
- Kas sebelum revolver = 1.403.370.616,62 + 1.131.114.428,44 + -400.000.000,00 + -150.000.000,00 = 1.984.485.045,06; revolver 0,00; kas akhir **1.984.485.045,06** (cek metode langsung: 1.984.485.045,06).
- Aset = kas + modal kerja + aset tetap neto 10.850.902.777,78 + AdP 0,00 + hak guna 822.473.143,32 = **30.999.337.890,32**; liabilitas = 5.635.227.250,17 + pinjaman 5.780.000.000,00 + sewa 818.232.845,21 = **12.233.460.095,38**; ekuitas = 8.000.000.000,00 + saldo laba 10.765.877.794,94 = **18.765.877.794,94**.

### Maret 2027 (31 hari kalender, 26 hari kerja)

#### E2: rencana produksi dan stasiun (K-121a, K-123)
| Produk | Stok awal | Jual | Target = jual bulan berikut × hari ÷ hari kalender | Produksi | Stok akhir | Input komponen | Reject | Penjualan KW |
|---|---|---|---|---|---|---|---|---|
| mebel ruang makan | 396,43 | 740,00 | 740 × 15 ÷ 31 = 358,06 | 701,64 | 358,06 | 749,34 | 47,70 | 28.621.266,78 |
| mebel ruang tidur | 300,00 | 560,00 | 560 × 15 ÷ 31 = 270,97 | 530,97 | 270,97 | 572,88 | 41,91 | 31.436.222,34 |
| lemari dan rak | 270,00 | 630,00 | 630 × 12 ÷ 31 = 243,87 | 603,87 | 243,87 | 635,14 | 31,27 | 11.256.138,26 |

| Stasiun | Jam mesin | Jam tersedia | Utilisasi | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|
| komponen | 1.616,95 | 1.530,88 | 1,0562 | 1 | 42.000.000,00 |
| perakitan | 626,11 | 790,40 | 0,7921 | 0 | 0,00 |
| ampelas dan finishing | 495,63 | 782,08 | 0,6337 | 0 | 0,00 |
| kemas | 183,65 | 395,20 | 0,4647 | 0 | 0,00 |
Utilisasi penentu E2 = 1,0562; faktor serap E2 = min(1; 1,0562 ÷ 0,80) = 1,0000.

#### E2: pemakaian dan pembelian bahan satuan (K-124, K-126)
| Bahan | Stok awal | Pemakaian | Target | Pembelian satuan | Harga | Pembelian Rp | Harga rata-rata | Pemakaian Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| papan kayu kering | 144,37 | 336,86 | 130,40 | 322,89 | 6.732.594,34 | 2.173.887.902,51 | 6.656.980,39 | 2.242.478.946,27 | 868.056.366,30 |
| hardware dan fitting | 36.067,79 | 33.663,27 | 32.577,36 | 30.172,84 | 6.500,00 | 196.123.470,69 | 6.500,00 | 218.811.275,78 | 211.752.847,53 |
| lem | 470,13 | 658,19 | 424,64 | 612,69 | 39.393,94 | 24.136.324,87 | 39.394,39 | 25.928.923,64 | 16.728.337,83 |
| cat dan bahan finishing | 2.207,53 | 2.472,43 | 1.993,89 | 2.258,80 | 89.795,92 | 202.830.778,04 | 88.315,54 | 218.353.881,66 | 176.091.840,05 |
| amplas dan thinner | 3.600,23 | 5.040,32 | 3.251,82 | 4.691,91 | 12.000,00 | 56.302.947,30 | 12.000,00 | 60.483.859,23 | 39.021.844,67 |
| kemasan dan karton mebel | 1.080,07 | 2.016,13 | 975,55 | 1.911,61 | 67.500,00 | 129.033.394,40 | 67.500,00 | 136.088.683,27 | 65.849.362,87 |
Pembelian papan E2 = **volume transfer** 322,89 m³ (K-142); harga papan = biaya per m³ papan E3 bulan ini (dihitung di bawah).

#### E3: rencana papan, rendemen, kapasitas (K-21..K-23)
- Jual = 300 + 322,89 = 622,89 m³; target = 622,89 × 8 ÷ 31 = 160,75; produksi = 622,89 + 160,75 − 177,97 = **605,67** m³; stok akhir 160,75.
- Masuk kiln = 605,67 ÷ 0,96 = 630,90; input produksi (kayu bulat masuk gergaji) = 605,67 ÷ 0,48 = **1.261,81** m³; sebetan terbentuk = × 0,44 = 555,20 m³.
- penggergajian: jam mesin 315,45, tersedia 374,40, utilisasi 0,8426, kekurangan jam 0,00, shift dibuka 0.
- pengeringan kiln: jam mesin 1.577,26, tersedia 1.778,40, utilisasi 0,8869, kekurangan jam 0,00, shift dibuka 0.
- Utilisasi penentu E3 = 0,8869; faktor serap = min(1; 0,8869 ÷ 0,85) = **1,000000**.
- Upah borongan E3 = m³ keluar gergaji 630,90 × 35.000 × 1.05 = **23.185.701,69**.

#### E3: bahan, sebetan, energi (K-23a, K-23b, K-24..K-28)
| Bahan | Stok awal | Pemakaian | Target | Beli | Landed | Harga | Beli Rp | Rata-rata | Pemakaian Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| kayu bulat | 910,30 | 1.274,42 | 822,21 | 1.186,33 | 2.514.000,00 | 2.565.306,12 | 3.043.302.362,47 | 2.532.262,21 | 3.227.178.179,71 | 2.082.050.438,52 |
| bahan penolong penggergajian | 1.351,94 | 1.261,81 | 1.221,10 | 1.130,97 | 42.000,00 | 42.000,00 | 47.500.924,07 | 42.000,00 | 52.995.889,57 | 51.286.344,75 |
- Sebetan: stok awal 138,80 m³ / Rp18.876.631,14; terbentuk 555,20 × 136.000 = kredit **75.506.524,57**; target 125,37; terjual 568,63 m³; rata-rata 136.000,00; beban pokok sebetan **77.333.295,33**; pendapatan = 568,63 × 160.000 = **90.980.347,45**; beban olah 15% = 13.647.052,12; saldo akhir 125,37 m³ / Rp17.049.860,39.
- Energi E3 = penggergajian/listrik 33.429.631,45 + pengeringan kiln/listrik 27.858.026,21 + pengeringan kiln/panas boiler 161.384.427,70 = **222.672.085,37**.

#### SDM lapis umum (K-51..K-58)
| Kelompok | Gaji | Upah harian | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 662.681.250,00 | 352.096.732,73 | 50.203.125,00 | 50.203.125,00 | 61.689.600,00 | 1.176.873.832,73 | 163.673.868,18 | 19.899.870,97 | 0,00 | 150.609.375,00 |
| TIDAK_LANGSUNG | 94.815.000,00 | 0,00 | 7.525.000,00 | 7.525.000,00 | 9.246.720,00 | 119.111.720,00 | 15.292.741,94 | 2.982.812,90 | 0,00 | 22.575.000,00 |
| STAF_PABRIK | 100.800.000,00 | 0,00 | 8.400.000,00 | 8.400.000,00 | 10.321.920,00 | 127.921.920,00 | 16.258.064,52 | 3.329.651,61 | 0,00 | 25.200.000,00 |
| JUAL | 88.200.000,00 | 0,00 | 7.350.000,00 | 7.350.000,00 | 9.031.680,00 | 111.931.680,00 | 14.225.806,45 | 2.913.445,16 | 0,00 | 22.050.000,00 |
| UMUM | 147.000.000,00 | 0,00 | 12.250.000,00 | 12.250.000,00 | 14.912.800,00 | 186.412.800,00 | 23.709.677,42 | 4.810.580,65 | 0,00 | 36.750.000,00 |
Upah harian LANGSUNG = borongan E3 23.185.701,69 + shift E3 0,00 + upah harian dan borongan E2 286.911.031,04 + shift E2 42.000.000,00.

#### E3: overhead, biaya produksi, barang jadi (K-29..K-35)
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 41.689.102,00 | 8.337.820,40 | 33.351.281,60 | 33.351.281,60 | 0,00 |
| staf pabrik | 44.772.672,00 | 0,00 | 44.772.672,00 | 44.772.672,00 | 0,00 |
| penyusutan pabrik | 42.508.951,21 | 0,00 | 42.508.951,21 | 42.508.951,21 | 0,00 |
| listrik pabrik | 30.452.253,75 | 15.226.126,88 | 15.226.126,88 | 15.226.126,88 | 23.054.918,24 |
| air dan utilitas | 6.090.450,75 | 3.045.225,38 | 3.045.225,38 | 3.045.225,38 | 3.842.486,37 |
| pemeliharaan mesin | 28.422.103,50 | 11.368.841,40 | 17.053.262,10 | 17.053.262,10 | 28.818.647,80 |
| pemeliharaan bangunan | 6.090.450,75 | 0,00 | 6.090.450,75 | 6.090.450,75 | 0,00 |
| rumah tangga pabrik | 5.075.375,62 | 0,00 | 5.075.375,62 | 5.075.375,62 | 0,00 |
| mutu dan laboratorium | 6.090.450,75 | 1.218.090,15 | 4.872.360,60 | 4.872.360,60 | 0,00 |
| asuransi pabrik | 7.105.525,88 | 0,00 | 7.105.525,88 | 7.105.525,88 | 0,00 |
- Overhead papan = 218.297.336,21 + 55.716.052,42 = **274.013.388,64**; beban kapasitas menganggur E3 **0,00**.
- Upah langsung papan = biaya SDM LANGSUNG 1.176.873.832,73 × 0,35 = **411.905.841,46**.
- Biaya produksi = bahan 3.280.174.069,28 + upah 411.905.841,46 + energi 222.672.085,37 + overhead 274.013.388,64 − kredit sebetan 75.506.524,57 = **4.113.258.860,16**.
- WIP akhir = 4.113.258.860,16 × 6 ÷ 31 = 796.114.618,10; biaya selesai = 4.113.258.860,16 + 792.559.524,42 − 796.114.618,10 = 4.109.703.766,49.
- Biaya per m³ = (1.166.198.878,97 + 4.109.703.766,49) ÷ (177,97 + 605,67) = **6.732.594,34** = harga transfer.
- Beban pokok papan = 622,89 × 6.732.594,34 = 4.193.666.205,37 (transfer 2.173.887.902,51); saldo jadi akhir 1.082.236.440,10.
- Beban pokok E3 ke lapis umum = 4.193.666.205,37 + 0,00 + 77.333.295,33 = **4.270.999.500,70**.

#### E3: pendapatan (K-10..K-14)
- penjualan kayu olahan ke pihak luar: 300,00 × 7.800.000,00 = 2.340.000.000,00; potongan 70.200.000,00; klaim 9.360.000,00; retur 11.349.000,00; neto **2.249.091.000,00**; dasar piutang/PPN 2.249.091.000,00.
- transfer ke produksi mebel: 322,89 × 6.732.594,34 = 2.173.887.902,51; potongan 0,00; klaim 0,00; retur 0,00; neto **2.173.887.902,51**; dasar piutang/PPN 0,00.

#### E2: overhead, upah, biaya produksi (K-128..K-135)
| Pool | Nilai (dasar) | Variabel | Tetap terserap | Mengikuti kegiatan |
|---|---|---|---|---|
| SDM tidak langsung | 77.422.618,00 | 11.613.392,70 | 65.809.225,30 | 0,00 |
| staf pabrik | 83.149.248,00 | 0,00 | 83.149.248,00 | 0,00 |
| penyusutan pabrik | 78.945.195,11 | 0,00 | 78.945.195,11 | 0,00 |
| listrik pabrik | 25.376.878,12 | 12.688.439,06 | 12.688.439,06 | 11.865.583,26 |
| air dan utilitas | 8.120.601,00 | 4.060.300,50 | 4.060.300,50 | 2.966.395,82 |
| pemeliharaan mesin | 20.301.502,50 | 7.105.525,88 | 13.195.976,62 | 10.382.385,35 |
| pemeliharaan bangunan | 7.105.525,88 | 0,00 | 7.105.525,88 | 0,00 |
| rumah tangga pabrik | 6.090.450,75 | 0,00 | 6.090.450,75 | 0,00 |
| mutu dan laboratorium | 9.135.676,12 | 1.827.135,23 | 7.308.540,90 | 0,00 |
| asuransi pabrik | 6.090.450,75 | 0,00 | 6.090.450,75 | 0,00 |
Biaya SDM LANGSUNG × 0,65 = 764.967.991,27; upah harian dan borongan E2 286.911.031,04; shift E2 42.000.000,00; sisa 436.056.960,23 dibagi menurut jam orang (jumlah 12.194,81). Beban kapasitas menganggur E2 0,00.

| Produk | Bahan | Upah b1 | Upah b2 (shift) | Upah b3 (sisa) | Energi | Overhead | Biaya produksi | WIP akhir | Biaya selesai | Biaya per buah | Beban pokok | Saldo jadi akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mebel ruang makan | 1.053.909.548,77 | 107.253.577,92 | 15.571.144,67 | 157.737.523,59 | 11.337.802,48 | 126.025.938,14 | 1.471.835.535,57 | 284.871.393,98 | 1.495.479.152,43 | 2.101.421,42 | 1.555.051.848,69 | 752.444.442,92 |
| mebel ruang tidur | 1.004.000.381,62 | 95.139.519,19 | 14.880.532,57 | 152.002.443,23 | 10.613.887,39 | 120.157.983,18 | 1.396.794.747,18 | 270.347.370,42 | 1.418.903.047,48 | 2.638.337,63 | 1.477.469.074,76 | 714.904.391,01 |
| lemari dan rak | 844.235.639,46 | 84.517.933,94 | 11.548.322,76 | 126.316.993,41 | 8.762.840,36 | 100.768.589,35 | 1.176.150.319,28 | 189.701.664,40 | 1.173.250.262,77 | 1.926.595,34 | 1.213.755.061,93 | 469.840.669,13 |

#### E2: pendapatan (K-110..K-114)
| Produk | Kanal | Volume | Harga | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|---|---|
| mebel ruang makan | ekspor per kontainer | 440 | 3.097.000,00 | 1.362.680.000,00 | 13.626.800,00 | 8.176.080,00 | 0,00 | 1.340.877.120,00 |
| mebel ruang makan | pembeli lokal dan toko mebel | 230 | 3.400.000,00 | 782.000.000,00 | 93.840.000,00 | 0,00 | 6.881.600,00 | 681.278.400,00 |
| mebel ruang makan | proyek dan institusi | 70 | 3.100.000,00 | 217.000.000,00 | 10.850.000,00 | 0,00 | 0,00 | 206.150.000,00 |
| mebel ruang tidur | ekspor per kontainer | 260 | 3.993.500,00 | 1.038.310.000,00 | 10.383.100,00 | 6.229.860,00 | 0,00 | 1.021.697.040,00 |
| mebel ruang tidur | pembeli lokal dan toko mebel | 160 | 4.300.000,00 | 688.000.000,00 | 82.560.000,00 | 0,00 | 4.843.520,00 | 600.596.480,00 |
| mebel ruang tidur | proyek dan institusi | 140 | 3.950.000,00 | 553.000.000,00 | 27.650.000,00 | 0,00 | 0,00 | 525.350.000,00 |
| lemari dan rak | ekspor per kontainer | 180 | 2.526.500,00 | 454.770.000,00 | 4.547.700,00 | 2.728.620,00 | 0,00 | 447.493.680,00 |
| lemari dan rak | pembeli lokal dan toko mebel | 280 | 2.700.000,00 | 756.000.000,00 | 90.720.000,00 | 0,00 | 7.983.360,00 | 657.296.640,00 |
| lemari dan rak | proyek dan institusi | 170 | 2.450.000,00 | 416.500.000,00 | 20.825.000,00 | 0,00 | 0,00 | 395.675.000,00 |

#### Laba rugi (K-100, K-142)
- Pendapatan bersih = neto kanal 10.299.393.262,51 + sebetan 90.980.347,45 + KW 71.313.627,38 − penjualan internal 2.173.887.902,51 = **8.287.799.334,83**.
- Beban pokok = E3 4.270.999.500,70 + E2 4.246.275.985,38 − internal 2.173.887.902,51 = **6.343.387.583,57**; laba kotor 1.944.411.751,26.
- Beban penjualan = kirim 110.300.000,00 + komisi 85.288.929,60 + promosi 121.809.015,00 + listing 15.000.000,00 + SDM JUAL 111.931.680,00 + penyusutan JUAL 0,00 + kerugian piutang 32.133.402,95 + beban olah sebetan 13.647.052,12 = **490.110.079,66**.
- Beban umum = GA 70.040.183,62 + SDM UMUM 186.412.800,00 + penyusutan UMUM 2.500.000,00 + imbalan 14.000.000,00 + amortisasi dibayar di muka 6.000.000,00 = **278.952.983,62**.
- Lain-lain = laba pelepasan -4.375.000,00 + lain-lain 0,00 = -4.375.000,00; laba usaha **1.170.973.687,97**; penyusutan total 123.954.146,33; EBITDA 1.294.927.834,30.
- Beban keuangan = bunga KI 57.800.000,00 + bunga RK 0,00 + bunga sewa 8.182.328,45 − pendapatan bunga 1.500.000,00 = 64.482.328,45; laba sebelum pajak **1.106.491.359,52**.
- PPh tahun berjalan = max(0; 2.707.385.968,41) × 22% = 595.624.913,05; beban bulan ini 245.188.099,09; laba bersih **861.303.260,43**.

#### Pajak dan modal kerja (K-80..K-96)
- PPN keluaran = (dasar kanal kena PPN 5.315.437.520,00 + sebetan + KW) × 11% = 602.550.464,43.
- Pembelian bersih = E3 3.090.803.286,54 + E2 2.782.314.817,81 − internal 2.173.887.902,51 = 3.699.230.201,84; dasar non-bahan 836.660.979,32 (overhead tunai kedua engine 505.864.728,58); capex 0,00.
- PPN masukan = (3.699.230.201,84 + 836.660.979,32 + 0,00) × 11% × 0,9 = 449.053.226,93; setoran 0,00; saldo PPN -142.782.897,55 → **10.714.339,95**.
- Utang PPh = 130.436.813,96 + 245.188.099,09 − 110.000.000,00 = **265.624.913,05**.
- Piutang: penjualan kayu olahan ke pihak luar 2.415.959.041,94 (CKPN 24.159.590,42); transfer ke produksi mebel 0,00 (CKPN 0,00); ekspor per kontainer 4.079.130.735,48 (CKPN 20.395.653,68); pembeli lokal dan toko mebel 2.777.394.048,00 (CKPN 41.660.910,72); proyek dan institusi 2.018.006.854,84 (CKPN 40.360.137,10).
- Persediaan = bahan E3 2.133.336.783,27 + bahan E2 1.377.500.599,24 + WIP 1.541.035.046,90 + jadi 3.019.425.943,16 + sebetan 17.049.860,39 = 8.088.348.232,96.
- Aset modal kerja **19.306.262.621,30**; liabilitas modal kerja = utang bahan 2.622.873.543,11 + utang lain 593.219.623,40 + akrual 92.887.889,07 + THR 0,00 + gaji 233.160.158,50 + BPJS 33.936.361,29 + bonus 257.184.375,00 + imbalan 647.000.000,00 + PPh 265.624.913,05 + PPN 10.714.339,95 = **4.756.601.203,38**.

#### Arus kas dan neraca (K-71, K-102, K-103)
- Operasi = 861.303.260,43 + 123.954.146,33 − -4.375.000,00 − (19.306.262.621,30 − 17.341.476.924,16) + (4.756.601.203,38 − 5.635.227.250,17) = **-1.853.779.337,19**.
- Investasi = 520.000.000,00 − 0,00 = **520.000.000,00**; pendanaan sebelum revolver = −110.000.000,00 − pokok sewa 31.817.671,55 − dividen 600.000.000,00 = **-741.817.671,55**.
- Kas sebelum revolver = 1.984.485.045,06 + -1.853.779.337,19 + 520.000.000,00 + -741.817.671,55 = -91.111.963,68; revolver 1.291.111.963,68; kas akhir **1.200.000.000,00** (cek metode langsung: 1.200.000.000,00).
- Aset = kas + modal kerja + aset tetap neto 10.238.333.333,33 + AdP 0,00 + hak guna 786.713.441,44 = **31.531.309.396,08**; liabilitas = 4.756.601.203,38 + pinjaman 6.961.111.963,68 + sewa 786.415.173,66 = **12.504.128.340,72**; ekuitas = 8.000.000.000,00 + saldo laba 11.027.181.055,36 = **19.027.181.055,36**.

## 4. Ringkasan pos laporan
Lihat `kunci.csv` (pos laporan dan `AKUN:` TB) dan `kunci_rinci.csv` (pos rinci per anggota, 6 desimal).

## 5. Akun BIAYA_DISERAP dan kontrol TB (revisi 11)

Biaya konversi yang bulan itu dibebankan ke produk (K-33 butir 2 dan K-133, K-28 dan K-128, K-32 dan K-132; bagian O.2): pengurang beban, saldo kredit, kumulatif sejak Januari. Tidak termasuk bahan, beban kapasitas menganggur, dan perubahan barang dalam proses. Rp, dibulatkan ke rupiah untuk tampilan.

| Butir | 2027-01 | 2027-02 | 2027-03 |
|---|---:|---:|---:|
| Upah langsung E3 (papan) | 381.175.108 | 406.770.077 | 411.905.841 |
| Energi proses E3 | 178.793.113 | 198.753.371 | 222.672.085 |
| Overhead per produk E3 | 227.280.127 | 267.584.140 | 274.013.389 |
| Upah langsung E2 (mebel) | 707.896.629 | 755.430.144 | 764.967.991 |
| Energi proses E2 | 26.054.472 | 29.278.094 | 30.714.530 |
| Overhead per produk E2 | 313.915.805 | 345.356.221 | 346.952.511 |
| Diserap bulan itu | 1.835.115.252 | 2.003.172.047 | 2.051.226.348 |
| **AKUN:BIAYA_DISERAP (kumulatif)** | **-1.835.115.252** | **-3.838.287.299** | **-5.889.513.647** |
| Jumlah akun neraca | 0 | 0 | 0 |
| Jumlah akun laba rugi | -586.404.478 | -1.206.877.081 | -2.068.180.341 |
| Laba bersih kumulatif | 605.985.192 | 1.226.457.795 | 2.087.761.055 |
| Saldo akun IDLE | 19.580.714 | 19.580.714 | 19.580.714 |
| Selisih: jumlah laba rugi + laba bersih kumulatif − IDLE | 0 | 0 | 0 |
| Selisih: BIAYA_DISERAP lawan SDM pabrik + penyusutan PABRIK + OVH_ + ENERGI − IDLE | 0 | 0 | 0 |
| Selisih: HPP kedua engine lawan bahan dipakai (termasuk papan) − kredit sebetan + BIAYA_DISERAP − kenaikan barang dalam proses dan barang jadi | 0 | 0 | 0 |

Semua selisih diuji nol dalam pecahan tepat. Kontrol memakai SALDO_LABA dari hitungan yang sama; akun itu tidak ditulis di `kunci.csv`.
