# KUNCI PRD-61: pabrik perakitan kendaraan bermotor rekaan (unit rakitan dan suku cadang purna jual)

Disusun dari `KONTRAK.md`, `PRD-61/KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan masukan yang sudah ditetapkan di `masukan/` (dibaca apa adanya, tidak diubah). Pola lapis umum disalin dari hitung tangan PRD-03 lalu disesuaikan butir demi butir dengan kebijakan PRD-61 (terutama yang bertanda †). Tidak ada registry, rumus, paket, folder `tertutup/`, mesin, atau keluaran mesin yang dibaca.

Hitungan memakai pecahan penuh (K-01); angka di dokumen ini ditampilkan 2 desimal (titik ribuan, koma desimal) dan hanya `kunci.csv` dibulatkan ke rupiah. Skrip: `/home/claude/skenario_prd61/kunci/hitung.py`, `tulis.py`, `kunci_md.py`.

## 1. Cerita bisnis

Sebuah pabrik perakitan kendaraan rekaan merakit satu model **unit rakitan** dari set komponen lokal, kit terurai impor (harga USD termasuk bea masuk 10%), dan cat, melalui tiga pusat kerja berurutan: press dan las (2 lini), cat, serta rakit dan uji akhir (titik sempit). Pabrik juga menjual kembali **suku cadang purna jual** yang dibeli jadi, tanpa melewati pusat kerja. Unit rakitan dijual ke dealer resmi dan penjualan armada; suku cadang hanya ke dealer resmi. Penjualan dipotong insentif dealer, ada retur kecil dari dealer, garansi dan kampanye recall, serta PPnBM 15% atas unit rakitan yang dipungut dari pembeli.

Horizon Januari sampai Maret 2027, semua BP. Volume naik dari Januari ke Maret sehingga rakit dan uji akhir melewati jam shift dasar mulai Februari dan satu shift cadangan dibuka (biaya melompat Rp191,7 jt per bulan). Harga daftar unit ke dealer naik di Maret, insentif dealer turun dari 5% ke 4% mulai Februari. Perkakas dan cetakan model baru dibangun Januari dan Februari, siap pakai Maret. Gudang suku cadang disewa mulai Februari (PSAK 116). THR dibayar Maret; dividen Rp8 miliar di Maret. Semua input skenario kosong; tidak ada utang atau kas valas.

## 2. Angka masukan dalam bahasa biasa

| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah | Kurs |
|---|---|---|---|---|---|---|
| 2027-01 | 31 | 10 | 21 | 1.003000000 | 1.0650 | 16.200 |
| 2027-02 | 28 | 8 | 20 | 1.006009000 | 1.0650 | 16.350 |
| 2027-03 | 31 | 13 | 18 | 1.009027027 | 1.0650 | 16.300 |

### Penjualan (K-10..K-16b)
| Produk | Kanal | Volume Jan / Feb / Mar | Harga daftar Jan / Feb / Mar | Insentif Jan / Feb / Mar | Retur |
|---|---|---|---|---|---|
| unit rakitan | dealer resmi | 230 / 280 / 310 | 198.000.000 / 198.000.000 / 201.000.000 | 5% / 4% / 4% | 0,2% |
| unit rakitan | penjualan armada | 40 / 50 / 50 | 190.000.000 / 190.000.000 / 190.000.000 | 6% / 6% / 6% | 0% |
| suku cadang purna jual | dealer resmi | 11.000 / 11.500 / 13.000 | 480.000 / 480.000 / 480.000 | 8% / 8% / 8% | 1,5% |
| suku cadang purna jual | penjualan armada | 0 / 0 / 0 | 0 / 0 / 0 | 0% / 0% / 0% | 0% |

Hari insentif terutang: unit rakitan 45, suku cadang 30; hari retur terutang 30 untuk keduanya. Porsi barang retur dapat dipulihkan: 95% / 80%. PPnBM unit rakitan 15%, hari setor 30. Provisi garansi + recall per unit: unit rakitan 1.532.000, suku cadang 6.000; pemakaian 8% / 10% dari saldo awal bulan. DSO dealer 30 hari, armada 45 hari; cadangan piutang 0,5% / 1%. Kirim armada Rp1,2 jt/unit, komisi armada 0,5%, promosi dasar Rp900 jt, listing dealer Rp400/300/500 jt.

### Produksi (K-20..K-23)
| Stasiun | Lini | Shift | Jam/shift | Henti | Jam mesin/unit masuk | Jam orang/unit masuk | Reject | Energi/unit keluar | Basis upah |
|---|---|---|---|---|---|---|---|---|---|
| press dan las | 2 | 2 | 7,5 | 8% | 1,2 | 6 | 0,3% | 120 | (kosong) |
| cat | 1 | 2 | 7,5 | 8% | 0,7 | 4 | 0,5% | 180 | JAM |
| rakit dan uji akhir | 1 | 2 | 7,5 | 6% | 0,8 | 16 | 0,2% | 60 | (kosong) |

Suku cadang tidak lewat stasiun mana pun (`YA` di ketiga stasiun). Shift cadangan rakit dan uji akhir 1, biaya Rp180 jt × indeks upah. Kapasitas normal 85%. Tarif jam harian Rp30.000 × indeks upah (hanya stasiun cat). Hari stok jadi 10 / 45; penghapusan suku cadang 0,2% per bulan dari stok awal; hari WIP unit rakitan 3.

### Bahan (K-24..K-27a)
| Bahan | Resep | Selisih pakai | Harga Jan / Feb / Mar | Hari stok | Porsi usang | Stok awal | Saldo awal |
|---|---|---|---|---|---|---|---|
| komponen lokal | 1 | 0,5% | 16.500.000 / 16.500.000 / 16.800.000 | 10 | 1% | 95 | 1.548.500.000 |
| kit terurai impor | 1 | 0% | 133.650.000 / 134.887.500 / 134.475.000 | 30 | 0,5% | 290 | 38.280.000.000 |
| suku cadang beli jadi | 1 | 0% | 345.000 / 345.000 / 345.000 | 10 | 2% | 4.000 | 1.380.000.000 |
| cat dan bahan habis | 14 | 3% | 160.000 / 160.000 / 160.000 | 15 | 0% | 2.000 | 316.000.000 |

Rework unit rakitan 1% mengurangi pemakaian semua bahan unit rakitan. Kit = 7.500 USD × 1,10 = 8.250 USD × kurs bulan itu.

### Overhead, SDM, lapis umum
Pool dasar (Rp/bulan, × indeks inflasi): listrik 350 jt, air 60 jt, pemeliharaan mesin 250 jt, pemeliharaan bangunan 80 jt, rumah tangga 60 jt, mutu 300 jt, asuransi 120 jt. Tarif per jam mesin: listrik 150.000, air 20.000, pemeliharaan mesin 80.000 (× indeks inflasi). Porsi variabel: listrik 40%, air 30%, pemeliharaan mesin 30%. Luas: unit rakitan 18.000, suku cadang 3.000.

| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur |
|---|---|---|---|---|
| LANGSUNG | 80 | 5.200.000 | 500.000 | 8% |
| TIDAK_LANGSUNG | 40 | 5.500.000 | 400.000 | 5% |
| STAF_PABRIK | 25 | 11.000.000 | 1.500.000 | 0% |
| JUAL | 30 | 8.000.000 | 2.000.000 | 0% |
| UMUM | 30 | 12.000.000 | 2.500.000 | 0% |

BPJS: Kes 4% (batas 12 jt), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10 jt). THR bulan 3, bonus bulan 12, faktor 1. Hari gaji 5, BPJS 10, akrual 5. Imbalan kerja Rp40 jt/bulan. Beban umum dasar: sewa kantor 60 jt, jasa profesional 120 jt, ATK 15 jt. DPO bahan 40, DPO lain 25. PPN 11%, porsi masukan 95%. PPh 22%, koreksi Rp25 jt/bulan, PPh 25 Rp900 jt/bulan. Pendapatan bunga Rp15 jt/bulan. Kredit investasi 9,5% (cair Jan 5 miliar, angsuran 800 jt/bulan); rekening koran 11,5% plafon 40 miliar, kas minimum 10 miliar. Sewa gudang Rp120 jt/bulan di muka, 36 bulan, diskonto 11%. Dibayar di muka Rp1,44 miliar Januari, 12 bulan.

Aset tetap: lini press, las, dan cat (PABRIK, harga 60.000.000.000, akum 30.000.000.000, umur 120, sisa 0); lini rakit dan fasilitas uji (PABRIK, harga 35.000.000.000, akum 14.000.000.000, umur 120, sisa 0); perkakas dan cetakan model berjalan (PABRIK, harga 20.000.000.000, akum 12.000.000.000, umur 60, sisa 0); perkakas dan cetakan model baru (PABRIK, harga 0, akum 0, umur 48, sisa 0); kendaraan operasional (JUAL, harga 2.000.000.000, akum 800.000.000, umur 96, sisa 200.000.000); peralatan kantor (UMUM, harga 1.000.000.000, akum 500.000.000, umur 48, sisa 0). Perkakas model baru: belanja 4 miliar (Jan) dan 3 miliar (Feb), siap pakai Maret.

## 3. Langkah hitung per bulan

### Januari 2027 (2027-01; 31 hari kalender, 21 hari kerja)

**Rencana barang jadi dan alur unit (K-23, K-21a)**
- unit rakitan: target = jual bulan berikut 330 × 10 ÷ 31 = 106,4516; dihapus = 100,0000 × 0% = 0,0000; produksi = 270 + 106,4516 + 0,0000 − 100,0000 = **276,4516**; stok akhir 106,4516; input produksi = 276,4516 ÷ 0,990031 = 279,2353; unit masuk press dan las 279,2353, cat 278,3976, rakit dan uji akhir 277,0056.
- suku cadang purna jual: target = jual bulan berikut 11.500 × 45 ÷ 31 = 16.693,5484; dihapus = 17.000,0000 × 0,2% = 34,0000; produksi = 11.000 + 16.693,5484 + 34,0000 − 17.000,0000 = **10.727,5484**; stok akhir 16.693,5484; input produksi = 10.727,5484 ÷ 1,000000 = 10.727,5484; unit masuk press dan las 0,0000, cat 0,0000, rakit dan uji akhir 0,0000.

**Kapasitas dan shift (K-20, K-22, K-22a, K-31)**
- press dan las: jam tersedia 21 × 2 × 7,5 × 2 × (1 − 8%) = 579,60; jam mesin 335,0824; utilisasi 0,578127; kekurangan 0,0000 ÷ jam satu shift 289,80 → shift dibuka 0, biaya 0.
- cat: jam tersedia 21 × 2 × 7,5 × 1 × (1 − 8%) = 289,80; jam mesin 194,8783; utilisasi 0,672458; kekurangan 0,0000 ÷ jam satu shift 144,90 → shift dibuka 0, biaya 0.
- rakit dan uji akhir: jam tersedia 21 × 2 × 7,5 × 1 × (1 − 6%) = 296,10; jam mesin 221,6045; utilisasi 0,748411; kekurangan 0,0000 ÷ jam satu shift 148,05 → shift dibuka 0, biaya 0.
- Utilisasi penentu 0,748411; faktor serap = min(1; 0,748411 ÷ 0,85) = 0,880484.

**Bahan (K-25..K-27a)**
- komponen lokal: pakai 277,8252; target 353,8693 × 10 ÷ 31 = 114,1514; beli = 277,8252 + 114,1514 − 95,0000 = 296,9766 × 16.500.000,00 = 4.900.113.591,95; rata-rata = (1.548.500.000,00 + 4.900.113.591,95) ÷ (95,0000 + 296,9766) = 16.451.527,7164; saldo akhir 1.877.964.945,98; cadangan usang 1.877.964.945,98 × 1% = 18.779.649,46.
- kit terurai impor: pakai 276,4430; target 352,1088 × 30 ÷ 31 = 340,7505; beli = 276,4430 + 340,7505 − 290,0000 = 327,1934 × 133.650.000,00 = 43.729.400.220,07; rata-rata = (38.280.000.000,00 + 43.729.400.220,07) ÷ (290,0000 + 327,1934) = 132.874.716,2938; saldo akhir 45.277.119.676,22; cadangan usang 45.277.119.676,22 × 0,5% = 226.385.598,38.
- suku cadang beli jadi: pakai 10.727,5484; target 15.732,6959 × 10 ÷ 31 = 5.075,0632; beli = 10.727,5484 + 5.075,0632 − 4.000,0000 = 11.802,6116 × 345.000,00 = 4.071.900.990,04; rata-rata = (1.380.000.000,00 + 4.071.900.990,04) ÷ (4.000,0000 + 11.802,6116) = 345.000,0000; saldo akhir 1.750.896.796,49; cadangan usang 1.750.896.796,49 × 2% = 35.017.935,93.
- cat dan bahan habis: pakai 3.986,3076; target 5.077,4089 × 15 ÷ 31 = 2.456,8108; beli = 3.986,3076 + 2.456,8108 − 2.000,0000 = 4.443,1183 × 160.000,00 = 710.898.930,59; rata-rata = (316.000.000,00 + 710.898.930,59) ÷ (2.000,0000 + 4.443,1183) = 159.379,1826; saldo akhir 391.564.490,89; cadangan usang 391.564.490,89 × 0% = 0,00.

**SDM (K-51..K-58)**
- LANGSUNG: dasar 6.070.500,00; gaji 524.491.200,00; harian+shift 35.579.214,84; THR 40.470.000,00; bonus 40.470.000,00; BPJS 51.186.456,00; jumlah 692.196.870,84; utang gaji 90.333.937,88; utang BPJS 16.511.760,00; THR dibayar 0,00, saldo THR 382.470.000,00.
- TIDAK_LANGSUNG: dasar 6.283.500,00; gaji 263.907.000,00; harian+shift 0,00; THR 20.945.000,00; bonus 20.945.000,00; BPJS 26.491.236,00; jumlah 332.288.236,00; utang gaji 42.565.645,16; utang BPJS 8.545.560,00; THR dibayar 0,00, saldo THR 197.945.000,00.
- STAF_PABRIK: dasar 13.312.500,00; gaji 332.812.500,00; harian+shift 0,00; THR 27.734.375,00; bonus 27.734.375,00; BPJS 32.109.687,50; jumlah 420.390.937,50; utang gaji 53.679.435,48; utang BPJS 10.357.963,71; THR dibayar 0,00, saldo THR 262.134.375,00.
- JUAL: dasar 10.650.000,00; gaji 319.500.000,00; harian+shift 0,00; THR 26.625.000,00; bonus 26.625.000,00; BPJS 33.285.300,00; jumlah 406.035.300,00; utang gaji 51.532.258,06; utang BPJS 10.737.193,55; THR dibayar 0,00, saldo THR 251.625.000,00.
- UMUM: dasar 15.442.500,00; gaji 463.275.000,00; harian+shift 0,00; THR 38.606.250,00; bonus 38.606.250,00; BPJS 41.432.685,00; jumlah 581.920.185,00; utang gaji 74.721.774,19; utang BPJS 13.365.382,26; THR dibayar 0,00, saldo THR 364.806.250,00.
- Upah variabel (cat: jam orang 1.113,5904 × 30.000 × 1.065) = 35.579.214,84; biaya shift 0,00.

**Pool overhead (K-29..K-32)**
| Pool | Nilai (dasar) | Bagian kegiatan | Variabel | Tetap | Tetap terserap | Ke unit rakitan | Ke suku cadang |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 332.288.236,00 | 0,00 | 0,00 | 332.288.236,00 | 292.574.321,75 | 292.574.321,75 | 0,00 |
| staf pabrik | 420.390.937,50 | 0,00 | 0,00 | 420.390.937,50 | 370.147.300,09 | 370.147.300,09 | 0,00 |
| penyusutan pabrik | 1.125.000.000,00 | 0,00 | 0,00 | 1.125.000.000,00 | 990.543.980,52 | 990.543.980,52 | 0,00 |
| listrik pabrik | 351.050.000,00 | 113.072.985,79 | 140.420.000,00 | 210.630.000,00 | 185.456.247,66 | 325.876.247,66 | 0,00 |
| air dan utilitas | 60.180.000,00 | 15.076.398,11 | 18.054.000,00 | 42.126.000,00 | 37.091.249,53 | 55.145.249,53 | 0,00 |
| pemeliharaan mesin | 250.750.000,00 | 60.305.592,42 | 75.225.000,00 | 175.525.000,00 | 154.546.873,05 | 229.771.873,05 | 0,00 |
| pemeliharaan bangunan | 80.240.000,00 | 0,00 | 0,00 | 80.240.000,00 | 70.649.999,11 | 60.557.142,09 | 10.092.857,02 |
| rumah tangga pabrik | 60.180.000,00 | 0,00 | 0,00 | 60.180.000,00 | 52.987.499,33 | 52.987.499,33 | 0,00 |
| mutu dan uji tipe | 300.900.000,00 | 0,00 | 0,00 | 300.900.000,00 | 264.937.496,66 | 6.655.979,49 | 258.281.517,17 |
| asuransi pabrik | 120.360.000,00 | 0,00 | 0,00 | 120.360.000,00 | 105.974.998,66 | 105.974.998,66 | 0,00 |
- Jumlah jam mesin 751,5652; bagian kegiatan seluruhnya ke unit rakitan 188.454.976,32. Beban kapasitas menganggur 342.730.207,15.

**Biaya produk (K-33..K-35a)**
- unit rakitan: bahan 41.938.263.629,52 + upah 692.196.870,84 (var 35.579.214,84, shift 0,00, sisa 656.617.656,00) + energi 150.233.085,08 + overhead 2.678.689.568,49 = biaya produksi 45.459.383.153,94; WIP 2.600.000.000,00 → 4.399.295.143,93; selesai 43.660.088.010,01; biaya/unit = (15.800.000.000,00 + 43.660.088.010,01) ÷ (100,0000 + 276,4516) = 157.948.819,9066; beban pokok 270 × = 42.646.181.374,79; afkir 0,00; saldo jadi 16.813.906.635,22; cadangan usang 84.069.533,18.
- suku cadang purna jual: bahan 3.701.004.193,55 + upah 0,00 (var 0,00, shift 0,00, sisa 0,00) + energi 0,00 + overhead 268.374.374,18 = biaya produksi 3.969.378.567,73; WIP 0,00 → 0,00; selesai 3.969.378.567,73; biaya/unit = (5.984.000.000,00 + 3.969.378.567,73) ÷ (17.000,0000 + 10.727,5484) = 358.970,7402; beban pokok 11.000 × = 3.948.678.141,92; afkir 12.205.005,17; saldo jadi 5.992.495.420,65; cadangan usang 179.774.862,62.
- Beban usang = (cad. bahan 280.183.183,77 − 234.485.000,00) + Δcad. jadi = 51.022.579,57.

**Pos engine penjualan (K-13a, K-13b, K-16a, K-16b)**
- unit rakitan: insentif 2.733.000.000,00 × 45 ÷ 31 = liab. insentif 3.967.258.064,52; retur 86.526.000,00 × 30 ÷ 31 = liab. retur 83.734.838,71; tagihan bruto 4.050.992.903,23; unit retur 0,4600 → aset hak 66.797.065,45 (beban 33.202.934,55); garansi 4.500.000.000,00 + 413.640.000,00 − pakai 360.000.000,00 = 4.553.640.000,00; PPnBM 7.548.071.100,00 → utang 7.304.584.935,48, piutang 7.823.101.064,52.
- suku cadang purna jual: insentif 422.400.000,00 × 30 ÷ 31 = liab. insentif 408.774.193,55; retur 72.864.000,00 × 30 ÷ 31 = liab. retur 70.513.548,39; tagihan bruto 479.287.741,94; unit retur 165,0000 → aset hak 45.855.617,13 (beban -855.617,13); garansi 20.000.000,00 + 66.000.000,00 − pakai 2.000.000,00 = 84.000.000,00; PPnBM 0,00 → utang 0,00, piutang 0,00.

**Laba rugi (K-100)**
- Pendapatan neto: dealer resmi 47.961.210.000,00, penjualan armada 7.144.000.000,00 → **55.105.210.000,00**.
- Beban pokok = produk 46.594.859.516,71 + menganggur 342.730.207,15 + afkir 12.205.005,17 + garansi 479.640.000,00 + hak kembali 32.347.317,42 + usang 51.022.579,57 = **47.512.804.626,00**.
- Beban penjualan = kirim 48.000.000,00 + komisi 35.720.000,00 + promosi 902.700.000,00 + listing 400.000.000,00 + SDM JUAL 406.035.300,00 + penyusutan JUAL 18.750.000,00 + kerugian piutang -67.291.307,58 = **1.743.913.992,42**.
- Beban umum = GA 195.585.000,00 + SDM UMUM 581.920.185,00 + penyusutan UMUM 20.833.333,33 + imbalan 40.000.000,00 + amortisasi dibayar di muka 153.333.333,33 = **991.671.851,67**.
- Laba usaha **4.856.819.529,91**; penyusutan total 1.164.583.333,33 (aset tetap 1.164.583.333,33 + hak guna 0,00); EBITDA 6.021.402.863,25.
- Beban keuangan = bunga KI 30.000.000.000,00 × 9,5% ÷ 12 = 237.500.000,00 + bunga rekening koran 0,00 + bunga sewa 0,00 − pendapatan bunga 15.000.000,00 = **222.500.000,00**.
- Laba sebelum pajak **4.634.319.529,91**; PKP kumulatif 4.659.319.529,91 × 22% = PPh YTD 1.025.050.296,58; beban bulan ini **1.025.050.296,58**; laba bersih **3.609.269.233,33**.

**Pajak dan modal kerja (K-80..K-96)**
- PPN keluaran 6.061.573.100,00; dasar non-bahan = GA 195.585.000,00 + pool 4–10 1.412.114.976,32 + energi 150.233.085,08 + kirim 48.000.000,00 + promosi 902.700.000,00 + listing 400.000.000,00 = 3.108.633.061,41; PPN masukan = (bahan 53.412.313.732,65 + 3.108.633.061,41 + capex 4.000.000.000,00) × 11% × 95% = 6.324.438.939,98; setoran 1.800.000.000,00; saldo PPN 1.800.000.000,00 → **-262.865.839,98**.
- Utang PPh 0,00 + 1.025.050.296,58 − PPh 25 900.000.000,00 = **125.050.296,58**.
- Piutang: dealer resmi 51.519.622.354,84 (cad. 257.598.111,77), penjualan armada 11.511.058.064,52 (cad. 115.110.580,65); utang bahan 76.121.161.958,34; utang lain 2.768.939.690,58; akrual 283.537.590,55.
- Persediaan neto = bahan 49.297.545.909,58 + WIP 4.399.295.143,93 + jadi 22.806.402.055,87 − cadangan 544.027.579,57 = 75.959.215.529,82; aset operasi lain engine 12.466.034.392,26; liabilitas operasi lain engine 16.472.505.580,65.
- Aset modal kerja **152.769.888.315,68** (bulan lalu 152.055.495.000,00); liabilitas modal kerja **100.034.041.437,02** (bulan lalu 85.764.100.000,00).

**Arus kas dan neraca (K-102, K-103)**
- Operasi = 3.609.269.233,33 + 1.164.583.333,33 − (152.769.888.315,68 − 152.055.495.000,00) + (100.034.041.437,02 − 85.764.100.000,00) = **18.329.400.688,01**; investasi = −capex 4.000.000.000,00 = **-4.000.000.000,00**; pendanaan sebelum rekening koran = cair 5.000.000.000,00 − angsuran 800.000.000,00 − pokok sewa 0,00 − dividen 0,00 = **4.200.000.000,00**; kas sebelum rekening koran 43.529.400.688,01 (minimum 10 miliar) → penarikan (pelunasan) 0,00; kas akhir **43.529.400.688,01**.
- Aset = kas 43.529.400.688,01 + MK 152.769.888.315,68 + aset tetap neto 59.535.416.666,67 + AdP 4.000.000.000,00 + hak guna 0,00 = **259.834.705.670,35**; liabilitas = MK 100.034.041.437,02 + pinjaman 34.200.000.000,00 + sewa 0,00 = **134.234.041.437,02**; ekuitas = 80.000.000.000,00 + saldo laba 45.600.664.233,33 = **125.600.664.233,33**.

### Februari 2027 (2027-02; 28 hari kalender, 20 hari kerja)

**Rencana barang jadi dan alur unit (K-23, K-21a)**
- unit rakitan: target = jual bulan berikut 360 × 10 ÷ 28 = 128,5714; dihapus = 106,4516 × 0% = 0,0000; produksi = 330 + 128,5714 + 0,0000 − 106,4516 = **352,1198**; stok akhir 128,5714; input produksi = 352,1198 ÷ 0,990031 = 355,6655; unit masuk press dan las 355,6655, cat 354,5985, rakit dan uji akhir 352,8255.
- suku cadang purna jual: target = jual bulan berikut 13.000 × 45 ÷ 28 = 20.892,8571; dihapus = 16.693,5484 × 0,2% = 33,3871; produksi = 11.500 + 20.892,8571 + 33,3871 − 16.693,5484 = **15.732,6959**; stok akhir 20.892,8571; input produksi = 15.732,6959 ÷ 1,000000 = 15.732,6959; unit masuk press dan las 0,0000, cat 0,0000, rakit dan uji akhir 0,0000.

**Kapasitas dan shift (K-20, K-22, K-22a, K-31)**
- press dan las: jam tersedia 20 × 2 × 7,5 × 2 × (1 − 8%) = 552,00; jam mesin 426,7985; utilisasi 0,773186; kekurangan 0,0000 ÷ jam satu shift 276,00 → shift dibuka 0, biaya 0.
- cat: jam tersedia 20 × 2 × 7,5 × 1 × (1 − 8%) = 276,00; jam mesin 248,2189; utilisasi 0,899344; kekurangan 0,0000 ÷ jam satu shift 138,00 → shift dibuka 0, biaya 0.
- rakit dan uji akhir: jam tersedia 20 × 2 × 7,5 × 1 × (1 − 6%) = 282,00; jam mesin 282,2604; utilisasi 1,000923; kekurangan 0,2604 ÷ jam satu shift 141,00 → shift dibuka 1, biaya 191.700.000.
- Utilisasi penentu 1,000923; faktor serap = min(1; 1,000923 ÷ 0,85) = 1,000000.

**Bahan (K-25..K-27a)**
- komponen lokal: pakai 353,8693; target 349,2845 × 10 ÷ 28 = 124,7445; beli = 353,8693 + 124,7445 − 114,1514 = 364,4624 × 16.500.000,00 = 6.013.629.517,72; rata-rata = (1.877.964.945,98 + 6.013.629.517,72) ÷ (114,1514 + 364,4624) = 16.488.439,1567; saldo akhir 2.056.841.303,99; cadangan usang 2.056.841.303,99 × 1% = 20.568.413,04.
- kit terurai impor: pakai 352,1088; target 347,5467 × 30 ÷ 28 = 372,3715; beli = 352,1088 + 372,3715 − 340,7505 = 383,7298 × 134.887.500,00 = 51.760.359.654,05; rata-rata = (45.277.119.676,22 + 51.760.359.654,05) ÷ (340,7505 + 383,7298) = 133.940.811,7884; saldo akhir 49.875.740.725,45; cadangan usang 49.875.740.725,45 × 0,5% = 249.378.703,63.
- suku cadang beli jadi: pakai 15.732,6959; target 11.019,8963 × 10 ÷ 28 = 3.935,6773; beli = 15.732,6959 + 3.935,6773 − 5.075,0632 = 14.593,3099 × 345.000,00 = 5.034.691.925,53; rata-rata = (1.750.896.796,49 + 5.034.691.925,53) ÷ (5.075,0632 + 14.593,3099) = 345.000,0000; saldo akhir 1.357.808.652,90; cadangan usang 1.357.808.652,90 × 2% = 27.156.173,06.
- cat dan bahan habis: pakai 5.077,4089; target 5.011,6239 × 15 ÷ 28 = 2.684,7985; beli = 5.077,4089 + 2.684,7985 − 2.456,8108 = 5.305,3966 × 160.000,00 = 848.863.463,29; rata-rata = (391.564.490,89 + 848.863.463,29) ÷ (2.456,8108 + 5.305,3966) = 159.803,5055; saldo akhir 429.040.211,99; cadangan usang 429.040.211,99 × 0% = 0,00.

**SDM (K-51..K-58)**
- LANGSUNG: dasar 6.070.500,00; gaji 524.491.200,00; harian+shift 237.017.683,05; THR 40.470.000,00; bonus 40.470.000,00; BPJS 51.186.456,00; jumlah 893.635.339,05; utang gaji 135.983.729,12; utang BPJS 18.280.877,14; THR dibayar 0,00, saldo THR 422.940.000,00.
- TIDAK_LANGSUNG: dasar 6.283.500,00; gaji 263.907.000,00; harian+shift 0,00; THR 20.945.000,00; bonus 20.945.000,00; BPJS 26.491.236,00; jumlah 332.288.236,00; utang gaji 47.126.250,00; utang BPJS 9.461.155,71; THR dibayar 0,00, saldo THR 218.890.000,00.
- STAF_PABRIK: dasar 13.312.500,00; gaji 332.812.500,00; harian+shift 0,00; THR 27.734.375,00; bonus 27.734.375,00; BPJS 32.109.687,50; jumlah 420.390.937,50; utang gaji 59.430.803,57; utang BPJS 11.467.745,54; THR dibayar 0,00, saldo THR 289.868.750,00.
- JUAL: dasar 10.650.000,00; gaji 319.500.000,00; harian+shift 0,00; THR 26.625.000,00; bonus 26.625.000,00; BPJS 33.285.300,00; jumlah 406.035.300,00; utang gaji 57.053.571,43; utang BPJS 11.887.607,14; THR dibayar 0,00, saldo THR 278.250.000,00.
- UMUM: dasar 15.442.500,00; gaji 463.275.000,00; harian+shift 0,00; THR 38.606.250,00; bonus 38.606.250,00; BPJS 41.432.685,00; jumlah 581.920.185,00; utang gaji 82.727.678,57; utang BPJS 14.797.387,50; THR dibayar 0,00, saldo THR 403.412.500,00.
- Upah variabel (cat: jam orang 1.418,3938 × 30.000 × 1.065) = 45.317.683,05; biaya shift 191.700.000,00.

**Pool overhead (K-29..K-32)**
| Pool | Nilai (dasar) | Bagian kegiatan | Variabel | Tetap | Tetap terserap | Ke unit rakitan | Ke suku cadang |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 332.288.236,00 | 0,00 | 0,00 | 332.288.236,00 | 332.288.236,00 | 332.288.236,00 | 0,00 |
| staf pabrik | 420.390.937,50 | 0,00 | 0,00 | 420.390.937,50 | 420.390.937,50 | 420.390.937,50 | 0,00 |
| penyusutan pabrik | 1.227.749.563,36 | 0,00 | 0,00 | 1.227.749.563,36 | 1.227.749.563,36 | 1.227.749.563,36 | 0,00 |
| listrik pabrik | 352.103.150,00 | 144.454.518,51 | 140.841.260,00 | 211.261.890,00 | 211.261.890,00 | 352.103.150,00 | 0,00 |
| air dan utilitas | 60.360.540,00 | 19.260.602,47 | 18.108.162,00 | 42.252.378,00 | 42.252.378,00 | 60.360.540,00 | 0,00 |
| pemeliharaan mesin | 251.502.250,00 | 77.042.409,87 | 75.450.675,00 | 176.051.575,00 | 176.051.575,00 | 251.502.250,00 | 0,00 |
| pemeliharaan bangunan | 80.480.720,00 | 0,00 | 0,00 | 80.480.720,00 | 80.480.720,00 | 68.983.474,29 | 11.497.245,71 |
| rumah tangga pabrik | 60.360.540,00 | 0,00 | 0,00 | 60.360.540,00 | 60.360.540,00 | 60.360.540,00 | 0,00 |
| mutu dan uji tipe | 301.802.700,00 | 0,00 | 0,00 | 301.802.700,00 | 301.802.700,00 | 6.606.896,42 | 295.195.803,58 |
| asuransi pabrik | 120.721.080,00 | 0,00 | 0,00 | 120.721.080,00 | 120.721.080,00 | 120.721.080,00 | 0,00 |
- Jumlah jam mesin 957,2778; bagian kegiatan seluruhnya ke unit rakitan 240.757.530,84. Beban kapasitas menganggur 0,00.

**Biaya produk (K-33..K-35a)**
- unit rakitan: bahan 53.807.879.506,73 + upah 893.635.339,05 (var 45.317.683,05, shift 191.700.000,00, sisa 656.617.656,00) + energi 191.927.787,32 + overhead 3.141.824.198,41 = biaya produksi 58.035.266.831,51; WIP 4.399.295.143,93 → 6.218.064.303,38; selesai 56.216.497.672,06; biaya/unit = (16.813.906.635,22 + 56.216.497.672,06) ÷ (106,4516 + 352,1198) = 159.256.333,3804; beban pokok 330 × = 52.554.590.015,52; afkir 0,00; saldo jadi 20.475.814.291,76; cadangan usang 102.379.071,46.
- suku cadang purna jual: bahan 5.427.780.069,12 + upah 0,00 (var 0,00, shift 0,00, sisa 0,00) + energi 0,00 + overhead 306.693.049,29 = biaya produksi 5.734.473.118,42; WIP 0,00 → 0,00; selesai 5.734.473.118,42; biaya/unit = (5.992.495.420,65 + 5.734.473.118,42) ÷ (16.693,5484 + 15.732,6959) = 361.650,5338; beban pokok 11.500 × = 4.158.981.138,94; afkir 12.074.461,37; saldo jadi 7.555.912.938,76; cadangan usang 226.677.388,16.
- Beban usang = (cad. bahan 297.103.289,73 − 280.183.183,77) + Δcad. jadi = 82.132.169,78.

**Pos engine penjualan (K-13a, K-13b, K-16a, K-16b)**
- unit rakitan: insentif 2.787.600.000,00 × 45 ÷ 28 = liab. insentif 4.480.071.428,57; retur 106.444.800,00 × 30 ÷ 28 = liab. retur 114.048.000,00; tagihan bruto 4.594.119.428,57; unit retur 0,5600 → aset hak 90.776.110,03 (beban -23.979.044,58); garansi 4.553.640.000,00 + 505.560.000,00 − pakai 364.291.200,00 = 4.694.908.800,00; PPnBM 9.306.893.280,00 → utang 9.971.671.371,43, piutang 10.689.260.657,14.
- suku cadang purna jual: insentif 441.600.000,00 × 30 ÷ 28 = liab. insentif 473.142.857,14; retur 76.176.000,00 × 30 ÷ 28 = liab. retur 81.617.142,86; tagihan bruto 554.760.000,00; unit retur 172,5000 → aset hak 53.472.614,64 (beban -7.616.997,51); garansi 84.000.000,00 + 69.000.000,00 − pakai 8.400.000,00 = 144.600.000,00; PPnBM 0,00 → utang 0,00, piutang 0,00.

**Laba rugi (K-100)**
- Pendapatan neto: dealer resmi 58.118.179.200,00, penjualan armada 8.930.000.000,00 → **67.048.179.200,00**.
- Beban pokok = produk 56.713.571.154,46 + menganggur 0,00 + afkir 12.074.461,37 + garansi 574.560.000,00 + hak kembali -31.596.042,09 + usang 82.132.169,78 = **57.350.741.743,53**.
- Beban penjualan = kirim 60.000.000,00 + komisi 44.650.000,00 + promosi 905.408.100,00 + listing 300.000.000,00 + SDM JUAL 406.035.300,00 + penyusutan JUAL 18.750.000,00 + kerugian piutang 132.191.730,32 = **1.867.035.130,32**.
- Beban umum = GA 196.171.755,00 + SDM UMUM 581.920.185,00 + penyusutan UMUM 20.833.333,33 + imbalan 40.000.000,00 + amortisasi dibayar di muka 153.333.333,33 = **992.258.606,67**.
- Laba usaha **6.838.143.719,48**; penyusutan total 1.267.332.896,70 (aset tetap 1.164.583.333,33 + hak guna 102.749.563,36); EBITDA 8.105.476.616,18.
- Beban keuangan = bunga KI 34.200.000.000,00 × 9,5% ÷ 12 = 270.750.000,00 + bunga rekening koran 0,00 + bunga sewa 0,00 − pendapatan bunga 15.000.000,00 = **255.750.000,00**.
- Laba sebelum pajak **6.582.393.719,48**; PKP kumulatif 11.266.713.249,40 × 22% = PPh YTD 2.478.676.914,87; beban bulan ini **1.453.626.618,29**; laba bersih **5.128.767.101,20**.

**Pajak dan modal kerja (K-80..K-96)**
- PPN keluaran 7.375.299.712,00; dasar non-bahan = GA 196.171.755,00 + pool 4–10 1.468.088.510,84 + energi 191.927.787,32 + kirim 60.000.000,00 + promosi 905.408.100,00 + listing 300.000.000,00 = 3.121.596.153,16; PPN masukan = (bahan 63.657.544.560,59 + 3.121.596.153,16 + capex 3.000.000.000,00) × 11% × 95% = 7.291.920.204,59; setoran 0,00; saldo PPN -262.865.839,98 → **-179.486.332,57**.
- Utang PPh 125.050.296,58 + 1.453.626.618,29 − PPh 25 900.000.000,00 = **678.676.914,87**.
- Piutang: dealer resmi 69.119.120.262,86 (cad. 345.595.601,31), penjualan armada 15.930.482.142,86 (cad. 159.304.821,43); utang bahan 100.442.511.381,67; utang lain 3.078.395.492,11; akrual 331.462.152,35.
- Persediaan neto = bahan 53.719.430.894,32 + WIP 6.218.064.303,38 + jadi 28.031.727.230,52 − cadangan 626.159.749,35 = 87.343.062.678,86; aset operasi lain engine 15.982.388.810,38; liabilitas operasi lain engine 19.960.059.600,00.
- Aset modal kerja **189.403.486.805,55** (bulan lalu 152.769.888.315,68); liabilitas modal kerja **129.261.958.514,15** (bulan lalu 100.034.041.437,02).

**Arus kas dan neraca (K-102, K-103)**
- Operasi = 5.128.767.101,20 + 1.267.332.896,70 − (189.403.486.805,55 − 152.769.888.315,68) + (129.261.958.514,15 − 100.034.041.437,02) = **-1.009.581.414,84**; investasi = −capex 3.000.000.000,00 = **-3.000.000.000,00**; pendanaan sebelum rekening koran = cair 0,00 − angsuran 800.000.000,00 − pokok sewa 120.000.000,00 − dividen 0,00 = **-920.000.000,00**; kas sebelum rekening koran 38.599.819.273,16 (minimum 10 miliar) → penarikan (pelunasan) 0,00; kas akhir **38.599.819.273,16**.
- Aset = kas 38.599.819.273,16 + MK 189.403.486.805,55 + aset tetap neto 58.370.833.333,33 + AdP 7.000.000.000,00 + hak guna 3.596.234.717,76 = **296.970.374.129,81**; liabilitas = MK 129.261.958.514,15 + pinjaman 33.400.000.000,00 + sewa 3.578.984.281,13 = **166.240.942.795,28**; ekuitas = 80.000.000.000,00 + saldo laba 50.729.431.334,53 = **130.729.431.334,53**.

### Maret 2027 (2027-03; 31 hari kalender, 18 hari kerja)

**Rencana barang jadi dan alur unit (K-23, K-21a)**
- unit rakitan: target = jual bulan berikut 360 × 10 ÷ 31 = 116,1290; dihapus = 128,5714 × 0% = 0,0000; produksi = 360 + 116,1290 + 0,0000 − 128,5714 = **347,5576**; stok akhir 116,1290; input produksi = 347,5576 ÷ 0,990031 = 351,0573; unit masuk press dan las 351,0573, cat 350,0041, rakit dan uji akhir 348,2541.
- suku cadang purna jual: target = jual bulan berikut 13.000 × 45 ÷ 31 = 18.870,9677; dihapus = 20.892,8571 × 0,2% = 41,7857; produksi = 13.000 + 18.870,9677 + 41,7857 − 20.892,8571 = **11.019,8963**; stok akhir 18.870,9677; input produksi = 11.019,8963 ÷ 1,000000 = 11.019,8963; unit masuk press dan las 0,0000, cat 0,0000, rakit dan uji akhir 0,0000.

**Kapasitas dan shift (K-20, K-22, K-22a, K-31)**
- press dan las: jam tersedia 18 × 2 × 7,5 × 2 × (1 − 8%) = 496,80; jam mesin 421,2688; utilisasi 0,847965; kekurangan 0,0000 ÷ jam satu shift 248,40 → shift dibuka 0, biaya 0.
- cat: jam tersedia 18 × 2 × 7,5 × 1 × (1 − 8%) = 248,40; jam mesin 245,0029; utilisasi 0,986324; kekurangan 0,0000 ÷ jam satu shift 124,20 → shift dibuka 0, biaya 0.
- rakit dan uji akhir: jam tersedia 18 × 2 × 7,5 × 1 × (1 − 6%) = 253,80; jam mesin 278,6033; utilisasi 1,097728; kekurangan 24,8033 ÷ jam satu shift 126,90 → shift dibuka 1, biaya 191.700.000.
- Utilisasi penentu 1,097728; faktor serap = min(1; 1,097728 ÷ 0,85) = 1,000000.

**Bahan (K-25..K-27a)**
- komponen lokal: pakai 349,2845; target 349,2845 × 10 ÷ 31 = 112,6724; beli = 349,2845 + 112,6724 − 124,7445 = 337,2124 × 16.800.000,00 = 5.665.168.679,09; rata-rata = (2.056.841.303,99 + 5.665.168.679,09) ÷ (124,7445 + 337,2124) = 16.715.867,7165; saldo akhir 1.883.417.069,04; cadangan usang 1.883.417.069,04 × 1% = 18.834.170,69.
- kit terurai impor: pakai 347,5467; target 347,5467 × 30 ÷ 31 = 336,3355; beli = 347,5467 + 336,3355 − 372,3715 = 311,5108 × 134.475.000,00 = 41.890.412.143,88; rata-rata = (49.875.740.725,45 + 41.890.412.143,88) ÷ (372,3715 + 311,5108) = 134.184.136,3953; saldo akhir 45.130.894.853,77; cadangan usang 45.130.894.853,77 × 0,5% = 225.654.474,27.
- suku cadang beli jadi: pakai 11.019,8963; target 11.019,8963 × 10 ÷ 31 = 3.554,8053; beli = 11.019,8963 + 3.554,8053 − 3.935,6773 = 10.639,0243 × 345.000,00 = 3.670.463.390,73; rata-rata = (1.357.808.652,90 + 3.670.463.390,73) ÷ (3.935,6773 + 10.639,0243) = 345.000,0000; saldo akhir 1.226.407.815,52; cadangan usang 1.226.407.815,52 × 2% = 24.528.156,31.
- cat dan bahan habis: pakai 5.011,6239; target 5.011,6239 × 15 ÷ 31 = 2.424,9793; beli = 5.011,6239 + 2.424,9793 − 2.684,7985 = 4.751,8047 × 160.000,00 = 760.288.745,23; rata-rata = (429.040.211,99 + 760.288.745,23) ÷ (2.684,7985 + 4.751,8047) = 159.929,0606; saldo akhir 387.824.659,96; cadangan usang 387.824.659,96 × 0% = 0,00.

**SDM (K-51..K-58)**
- LANGSUNG: dasar 6.070.500,00; gaji 524.491.200,00; harian+shift 236.430.528,14; THR 40.470.000,00; bonus 40.470.000,00; BPJS 51.186.456,00; jumlah 893.048.184,14; utang gaji 122.729.310,99; utang BPJS 16.511.760,00; THR dibayar 463.410.000,00, saldo THR 0,00.
- TIDAK_LANGSUNG: dasar 6.283.500,00; gaji 263.907.000,00; harian+shift 0,00; THR 20.945.000,00; bonus 20.945.000,00; BPJS 26.491.236,00; jumlah 332.288.236,00; utang gaji 42.565.645,16; utang BPJS 8.545.560,00; THR dibayar 239.835.000,00, saldo THR 0,00.
- STAF_PABRIK: dasar 13.312.500,00; gaji 332.812.500,00; harian+shift 0,00; THR 27.734.375,00; bonus 27.734.375,00; BPJS 32.109.687,50; jumlah 420.390.937,50; utang gaji 53.679.435,48; utang BPJS 10.357.963,71; THR dibayar 317.603.125,00, saldo THR 0,00.
- JUAL: dasar 10.650.000,00; gaji 319.500.000,00; harian+shift 0,00; THR 26.625.000,00; bonus 26.625.000,00; BPJS 33.285.300,00; jumlah 406.035.300,00; utang gaji 51.532.258,06; utang BPJS 10.737.193,55; THR dibayar 304.875.000,00, saldo THR 0,00.
- UMUM: dasar 15.442.500,00; gaji 463.275.000,00; harian+shift 0,00; THR 38.606.250,00; bonus 38.606.250,00; BPJS 41.432.685,00; jumlah 581.920.185,00; utang gaji 74.721.774,19; utang BPJS 13.365.382,26; THR dibayar 442.018.750,00, saldo THR 0,00.
- Upah variabel (cat: jam orang 1.400,0165 × 30.000 × 1.065) = 44.730.528,14; biaya shift 191.700.000,00.

**Pool overhead (K-29..K-32)**
| Pool | Nilai (dasar) | Bagian kegiatan | Variabel | Tetap | Tetap terserap | Ke unit rakitan | Ke suku cadang |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 332.288.236,00 | 0,00 | 0,00 | 332.288.236,00 | 332.288.236,00 | 332.288.236,00 | 0,00 |
| staf pabrik | 420.390.937,50 | 0,00 | 0,00 | 420.390.937,50 | 420.390.937,50 | 420.390.937,50 | 0,00 |
| penyusutan pabrik | 1.373.582.896,70 | 0,00 | 0,00 | 1.373.582.896,70 | 1.373.582.896,70 | 1.373.582.896,70 | 0,00 |
| listrik pabrik | 353.159.459,45 | 143.010.653,91 | 141.263.783,78 | 211.895.675,67 | 211.895.675,67 | 353.159.459,45 | 0,00 |
| air dan utilitas | 60.541.621,62 | 19.068.087,19 | 18.162.486,49 | 42.379.135,13 | 42.379.135,13 | 60.541.621,62 | 0,00 |
| pemeliharaan mesin | 252.256.756,75 | 76.272.348,75 | 75.677.027,03 | 176.579.729,72 | 176.579.729,72 | 252.256.756,75 | 0,00 |
| pemeliharaan bangunan | 80.722.162,16 | 0,00 | 0,00 | 80.722.162,16 | 80.722.162,16 | 69.190.424,71 | 11.531.737,45 |
| rumah tangga pabrik | 60.541.621,62 | 0,00 | 0,00 | 60.541.621,62 | 60.541.621,62 | 60.541.621,62 | 0,00 |
| mutu dan uji tipe | 302.708.108,10 | 0,00 | 0,00 | 302.708.108,10 | 302.708.108,10 | 9.255.239,16 | 293.452.868,94 |
| asuransi pabrik | 121.083.243,24 | 0,00 | 0,00 | 121.083.243,24 | 121.083.243,24 | 121.083.243,24 | 0,00 |
- Jumlah jam mesin 944,8749; bagian kegiatan seluruhnya ke unit rakitan 238.351.089,84. Beban kapasitas menganggur 0,00.

**Biaya produk (K-33..K-35a)**
- unit rakitan: bahan 53.275.355.226,85 + upah 893.048.184,14 (var 44.730.528,14, shift 191.700.000,00, sisa 656.617.656,00) + energi 190.009.413,70 + overhead 3.290.641.526,59 = biaya produksi 57.649.054.351,28; WIP 6.218.064.303,38 → 5.578.940.743,67; selesai 58.288.177.910,98; biaya/unit = (20.475.814.291,76 + 58.288.177.910,98) ÷ (128,5714 + 347,5576) = 165.425.728,8811; beban pokok 360 × = 59.553.262.397,20; afkir 0,00; saldo jadi 19.210.729.805,55; cadangan usang 96.053.649,03.
- suku cadang purna jual: bahan 3.801.864.228,11 + upah 0,00 (var 0,00, shift 0,00, sisa 0,00) + energi 0,00 + overhead 304.984.606,39 = biaya produksi 4.106.848.834,50; WIP 0,00 → 0,00; selesai 4.106.848.834,50; biaya/unit = (7.555.912.938,76 + 4.106.848.834,50) ÷ (20.892,8571 + 11.019,8963) = 365.457,7092; beban pokok 13.000 × = 4.750.950.219,96; afkir 15.270.911,42; saldo jadi 6.896.540.641,88; cadangan usang 206.896.219,26.
- Beban usang = (cad. bahan 269.016.801,27 − 297.103.289,73) + Δcad. jadi = -54.193.079,79.

**Pos engine penjualan (K-13a, K-13b, K-16a, K-16b)**
- unit rakitan: insentif 3.062.400.000,00 × 45 ÷ 31 = liab. insentif 4.445.419.354,84; retur 119.635.200,00 × 30 ÷ 31 = liab. retur 115.776.000,00; tagihan bruto 4.561.195.354,84; unit retur 0,6200 → aset hak 94.292.665,46 (beban -3.516.555,44); garansi 4.694.908.800,00 + 551.520.000,00 − pakai 375.592.704,00 = 4.870.836.096,00; PPnBM 10.294.194.720,00 → utang 9.962.123.922,58, piutang 10.610.269.083,87.
- suku cadang purna jual: insentif 499.200.000,00 × 30 ÷ 31 = liab. insentif 483.096.774,19; retur 86.112.000,00 × 30 ÷ 31 = liab. retur 83.334.193,55; tagihan bruto 566.430.967,74; unit retur 195,0000 → aset hak 55.172.325,14 (beban -1.699.710,49); garansi 144.600.000,00 + 78.000.000,00 − pakai 14.460.000,00 = 208.140.000,00; PPnBM 0,00 → utang 0,00, piutang 0,00.

**Laba rugi (K-100)**
- Pendapatan neto: dealer resmi 65.352.652.800,00, penjualan armada 8.930.000.000,00 → **74.282.652.800,00**.
- Beban pokok = produk 64.304.212.617,16 + menganggur 0,00 + afkir 15.270.911,42 + garansi 629.520.000,00 + hak kembali -5.216.265,93 + usang -54.193.079,79 = **64.889.594.182,86**.
- Beban penjualan = kirim 60.000.000,00 + komisi 44.650.000,00 + promosi 908.124.324,30 + listing 500.000.000,00 + SDM JUAL 406.035.300,00 + penyusutan JUAL 18.750.000,00 + kerugian piutang -10.005.206,90 = **1.927.554.417,40**.
- Beban umum = GA 196.760.270,26 + SDM UMUM 581.920.185,00 + penyusutan UMUM 20.833.333,33 + imbalan 40.000.000,00 + amortisasi dibayar di muka 153.333.333,33 = **992.847.121,93**.
- Laba usaha **6.472.657.077,81**; penyusutan total 1.413.166.230,03 (aset tetap 1.310.416.666,67 + hak guna 102.749.563,36); EBITDA 7.885.823.307,84.
- Beban keuangan = bunga KI 33.400.000.000,00 × 9,5% ÷ 12 = 264.416.666,67 + bunga rekening koran 0,00 + bunga sewa 32.807.355,91 − pendapatan bunga 15.000.000,00 = **282.224.022,58**.
- Laba sebelum pajak **6.190.433.055,23**; PKP kumulatif 17.482.146.304,63 × 22% = PPh YTD 3.846.072.187,02; beban bulan ini **1.367.395.272,15**; laba bersih **4.823.037.783,08**.

**Pajak dan modal kerja (K-80..K-96)**
- PPN keluaran 8.171.091.808,00; dasar non-bahan = GA 196.760.270,26 + pool 4–10 1.469.364.062,78 + energi 190.009.413,70 + kirim 60.000.000,00 + promosi 908.124.324,30 + listing 500.000.000,00 = 3.324.258.071,05; PPN masukan = (bahan 51.986.332.958,93 + 3.324.258.071,05 + capex 0,00) × 11% × 95% = 5.779.956.762,63; setoran 0,00; saldo PPN -179.486.332,57 → **2.211.648.712,80**.
- Utang PPh 678.676.914,87 + 1.367.395.272,15 − PPh 25 900.000.000,00 = **1.146.072.187,02**.
- Piutang: dealer resmi 70.201.398.007,74 (cad. 351.006.990,04), penjualan armada 14.388.822.580,65 (cad. 143.888.225,81); utang bahan 74.088.909.358,89; utang lain 2.961.002.451,19; akrual 299.376.410,77.
- Persediaan neto = bahan 48.628.544.398,29 + WIP 5.578.940.743,67 + jadi 26.107.270.447,42 − cadangan 571.966.669,55 = 79.742.788.919,83; aset operasi lain engine 15.887.360.397,05; liabilitas operasi lain engine 20.168.726.341,16.
- Aset modal kerja **181.105.474.689,42** (bulan lalu 189.403.486.805,55); liabilitas modal kerja **104.363.623.620,24** (bulan lalu 129.261.958.514,15).

**Arus kas dan neraca (K-102, K-103)**
- Operasi = 4.823.037.783,08 + 1.413.166.230,03 − (181.105.474.689,42 − 189.403.486.805,55) + (104.363.623.620,24 − 129.261.958.514,15) = **-10.364.118.764,68**; investasi = −capex 0,00 = **0,00**; pendanaan sebelum rekening koran = cair 0,00 − angsuran 800.000.000,00 − pokok sewa 87.192.644,09 − dividen 8.000.000.000,00 = **-8.887.192.644,09**; kas sebelum rekening koran 19.348.507.864,39 (minimum 10 miliar) → penarikan (pelunasan) 0,00; kas akhir **19.348.507.864,39**.
- Aset = kas 19.348.507.864,39 + MK 181.105.474.689,42 + aset tetap neto 64.060.416.666,67 + AdP 0,00 + hak guna 3.493.485.154,40 = **268.007.884.374,88**; liabilitas = MK 104.363.623.620,24 + pinjaman 32.600.000.000,00 + sewa 3.491.791.637,04 = **140.455.415.257,27**; ekuitas = 80.000.000.000,00 + saldo laba 47.552.469.117,61 = **127.552.469.117,61**.

## 4. Pemeriksaan

| Pemeriksaan | Selisih |
|---|---|
| tb_awal_nol | 0,000000 |
| neraca_pembuka | 0,000000 |
| 2027-01 neraca | 0,000000 |
| 2027-01 kas | 0,000000 |
| 2027-01 pool | 0,000000 |
| 2027-01 upah | 0,000000 |
| 2027-01 bahan komponen lokal | 0,000000 |
| 2027-01 bahan kit terurai impor | 0,000000 |
| 2027-01 bahan suku cadang beli jadi | 0,000000 |
| 2027-01 bahan cat dan bahan habis | 0,000000 |
| 2027-01 jadi unit rakitan | 0,000000 |
| 2027-01 garansi unit rakitan | 0,000000 |
| 2027-01 bruto unit rakitan | 0,000000 |
| 2027-01 jadi suku cadang purna jual | 0,000000 |
| 2027-01 garansi suku cadang purna jual | 0,000000 |
| 2027-01 bruto suku cadang purna jual | 0,000000 |
| 2027-02 neraca | 0,000000 |
| 2027-02 kas | 0,000000 |
| 2027-02 pool | 0,000000 |
| 2027-02 upah | 0,000000 |
| 2027-02 bahan komponen lokal | 0,000000 |
| 2027-02 bahan kit terurai impor | 0,000000 |
| 2027-02 bahan suku cadang beli jadi | 0,000000 |
| 2027-02 bahan cat dan bahan habis | 0,000000 |
| 2027-02 jadi unit rakitan | 0,000000 |
| 2027-02 garansi unit rakitan | 0,000000 |
| 2027-02 bruto unit rakitan | 0,000000 |
| 2027-02 jadi suku cadang purna jual | 0,000000 |
| 2027-02 garansi suku cadang purna jual | 0,000000 |
| 2027-02 bruto suku cadang purna jual | 0,000000 |
| 2027-03 neraca | 0,000000 |
| 2027-03 kas | 0,000000 |
| 2027-03 pool | 0,000000 |
| 2027-03 upah | 0,000000 |
| 2027-03 bahan komponen lokal | 0,000000 |
| 2027-03 bahan kit terurai impor | 0,000000 |
| 2027-03 bahan suku cadang beli jadi | 0,000000 |
| 2027-03 bahan cat dan bahan habis | 0,000000 |
| 2027-03 jadi unit rakitan | 0,000000 |
| 2027-03 garansi unit rakitan | 0,000000 |
| 2027-03 bruto unit rakitan | 0,000000 |
| 2027-03 jadi suku cadang purna jual | 0,000000 |
| 2027-03 garansi suku cadang purna jual | 0,000000 |
| 2027-03 bruto suku cadang purna jual | 0,000000 |
| 2027-01 kas langsung | 0,000000 |
| 2027-02 kas langsung | 0,000000 |
| 2027-03 kas langsung | 0,000000 |

## 5. Akun TB revisi 11

BIAYA_DISERAP = minus (upah langsung + energi proses + overhead per produk, semua produk), dijumlah sejak Januari (KEBIJAKAN O.2). Tanpa bahan dan tanpa beban kapasitas menganggur.

| Bulan | Upah langsung | Energi proses | Overhead | Biaya konversi bulan itu | AKUN:BIAYA_DISERAP (kumulatif) |
|---|---|---|---|---|---|
| 2027-01 | 692.196.870,84 | 150.233.085,08 | 2.947.063.942,68 | 3.789.493.898,60 | -3.789.493.898,60 |
| 2027-02 | 893.635.339,05 | 191.927.787,32 | 3.448.517.247,71 | 4.534.080.374,07 | -8.323.574.272,67 |
| 2027-03 | 893.048.184,14 | 190.009.413,70 | 3.595.626.132,98 | 4.678.683.730,82 | -13.002.258.003,50 |

KAPITALISASI_BIAYA nol di paket ini dan tidak ditulis di `kunci.csv`.

Kontrol tiap akhir bulan (selisih nol): jumlah akun neraca (dengan saldo laba) = 0; jumlah akun laba rugi = minus laba bersih kumulatif + IDLE; biaya konversi = biaya pabrik menurut sifat − menganggur; bahan dipakai + biaya konversi = beban pokok produk + afkir + kenaikan WIP + kenaikan barang jadi.
