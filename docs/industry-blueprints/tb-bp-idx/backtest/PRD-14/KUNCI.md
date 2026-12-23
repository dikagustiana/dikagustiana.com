# KUNCI PRD-14: pabrik semen terpadu dengan unit bata ringan dan mortar (REKAAN)

Dihitung tangan dari `KEBIJAKAN.md` PRD-14 dan masukan yang sudah ditetapkan di `masukan/` (tidak diubah), dengan pola lapis umum dari PRD-01. Tidak ada registry, rumus, skrip mesin, isi `paket/` atau `tertutup/`, atau keluaran mesin yang dibaca. Semua angka rekaan.

Rupiah ditampilkan dibulatkan (ribuan titik, desimal koma); hitungan memakai pecahan penuh dan hanya `kunci.csv` dibulatkan ke rupiah. Skrip: `/home/claude/skenario_prd14/kunci/hitung.py` (hitung), `tulis.py` (kunci.csv, kunci_rinci.csv), `kunci_md.py` (berkas ini). Tafsiran ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Sebuah pabrik semen terpadu rekaan menambang batu kapur sendiri, menggilingnya menjadi umpan kiln, membakar klinker (sebagian klinker dibeli), lalu menggiling semen dengan gypsum dan aditif. Semen keluar sebagai **semen kantong** (sak 50 kg) atau **semen curah**. Di unit terpisah pabrik membuat **bata ringan AAC** (pencetakan lalu autoklaf berbahan bakar boiler; reject potong sebagian dijual sebagai produk ikutan) dan **mortar instan** (pencampuran, sak 40 kg), keduanya memakai semen yang dibeli sebagai bahan. Tiga kanal: toko bangunan dan distributor, proyek dan kontraktor, pabrik beton.

Horizon Januari sampai Maret 2027, semua BP. Volume turun di Februari dan naik tajam di Maret. Januari kiln menjadi tahap penentu (sedikit di atas kapasitas normal 85%); Februari pencetakan bata ringan menjadi penentu di bawah 85% sehingga timbul beban kapasitas menganggur; Maret pengantongan melewati 100% jam shift dasar dan membuka satu shift tambahan. Maret: porsi klinker beli naik dari 8% ke 15%, harga klinker beli dan batubara naik, nilai kalor batubara turun, jam kiln per ton umpan naik, harga produk ikutan naik. Upah naik 5% di Januari; inflasi 0,5% per bulan. Mesin cetak bata ringan baru (capex Januari dan Februari, siap Februari); gudang semen disewa mulai Februari; truk curah dijual Maret dengan rugi; THR dibayar Maret; dividen Maret. Rekening koran lunas di Januari dari kas lebih.

## 2. Angka masukan dalam bahasa biasa

| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 25 | 1,005 | 1,05 |
| 2027-02 | 28 | 5 | 23 | 1,010025 | 1,05 |
| 2027-03 | 31 | 5 | 26 | 1,015075125 | 1,05 |

### Penjualan (K-10..K-14)
| Produk | Kanal | Volume Jan / Feb / Mar | Harga daftar | Potongan | Klaim | Retur |
|---|---|---|---|---|---|---|
| semen kantong | toko bangunan dan distributor | 8.450 / 5.000 / 9.800 | 1.060.000 | 2,5% | 0% | 0,3% |
| semen kantong | proyek dan kontraktor | 2.100 / 1.200 / 2.700 | 1.010.000 | 1% | 0,2% | 0% |
| semen curah | proyek dan kontraktor | 1.600 / 1.000 / 2.000 | 910.000 | 1% | 0,2% | 0% |
| semen curah | pabrik beton | 3.800 / 2.600 / 4.400 | 900.000 | 1,5% | 0% | 0% |
| bata ringan AAC | toko bangunan dan distributor | 2.600 / 2.000 / 3.200 | 640.000 | 2,5% | 0% | 0,3% |
| bata ringan AAC | proyek dan kontraktor | 2.400 / 1.900 / 3.000 | 610.000 | 1% | 0,2% | 0% |
| mortar instan | toko bangunan dan distributor | 700 / 550 / 850 | 1.380.000 | 2,5% | 0% | 0,3% |
| mortar instan | proyek dan kontraktor | 400 / 300 / 520 | 1.320.000 | 1% | 0,2% | 0% |

| Kanal | Ongkos kirim per unit | Komisi | DSO (hari) | Cadangan | Porsi kena PPN |
|---|---|---|---|---|---|
| toko bangunan dan distributor | 40.000 | 1% | 21 | 1% | 1 |
| proyek dan kontraktor | 60.000 | 0% | 60 | 2% | 1 |
| pabrik beton | 25.000 | 0% | 30 | 0,5% | 1 |

### Rute dan rendemen (K-21)
| Produk | Tahap dilalui | Rendemen per tahap dilalui (Jan; Maret bila beda) |
|---|---|---|
| semen kantong | penggilingan bahan baku, pembakaran klinker, penggilingan semen, pengantongan atau curah | penggilingan bahan baku 0,98; pembakaran klinker 0,863991 (Mar 0,935143); penggilingan semen 0,99; pengantongan atau curah 0,995 |
| semen curah | penggilingan bahan baku, pembakaran klinker, penggilingan semen, pengantongan atau curah | penggilingan bahan baku 0,98; pembakaran klinker 0,744655 (Mar 0,80598); penggilingan semen 0,99; pengantongan atau curah 0,998 |
| bata ringan AAC | pencetakan bata ringan, autoklaf | pencetakan bata ringan 0,95; autoklaf 0,99 |
| mortar instan | pencampuran mortar | pencampuran mortar 0,985 |

- Rendemen kiln semen kantong: ton klinker per ton umpan 0,62 ÷ [faktor klinker 0,78 (= 1 − gypsum 0,04 − aditif 0,18) × (1 − klinker beli)]: Januari klinker beli 0,08 → 0,863991081; Februari klinker beli 0,08 → 0,863991081; Maret klinker beli 0,15 → 0,935143288
- Rendemen kiln semen curah: ton klinker per ton umpan 0,62 ÷ [faktor klinker 0,905 (= 1 − gypsum 0,045 − aditif 0,05) × (1 − klinker beli)]: Januari klinker beli 0,08 → 0,744655297; Februari klinker beli 0,08 → 0,744655297; Maret klinker beli 0,15 → 0,805979851
- Pencetakan bata ringan: 1 − reject 0,02 − porsi reject dijual 0,03 = 0,95; autoklaf 0,99 (diisi); penggilingan semen 0,99 dan pencampuran 0,985 dipakai langsung sebagai rendemen.

### Kapasitas (K-20, K-22, K-22a)
| Tahap | Shift | Jam/shift | Lini | Henti | Basis upah | Shift cadangan | Biaya per shift (dasar) |
|---|---|---|---|---|---|---|---|
| penggilingan bahan baku | 3 | 8 | 1 | 10% | BULANAN | 0 | 0 |
| pembakaran klinker | 3 | 8 | 1 | 8% | BULANAN | 0 | 0 |
| penggilingan semen | 3 | 8 | 1 | 10% | BULANAN | 0 | 0 |
| pengantongan atau curah | 2 | 8 | 1 | 5% | BORONG | 1 | 45.000.000 |
| pencetakan bata ringan | 2 | 8 | 1 | 6% | JAM | 1 | 40.000.000 |
| autoklaf | 3 | 8 | 1 | 5% | BULANAN | 0 | 0 |
| pencampuran mortar | 2 | 8 | 1 | 5% | JAM | 0 | 0 |

| Produk | Tahap | Jam mesin per unit masuk (Jan / Feb / Mar) | Jam orang per unit masuk |
|---|---|---|---|
| semen kantong | penggilingan bahan baku | 0,016 / 0,016 / 0,016 | 0,03 |
| semen kantong | pembakaran klinker | 0,026 / 0,026 / 0,0268 | 0,045 |
| semen kantong | penggilingan semen | 0,021 / 0,021 / 0,021 | 0,03 |
| semen kantong | pengantongan atau curah | 0,032 / 0,032 / 0,032 | 0,12 |
| semen curah | penggilingan bahan baku | 0,016 / 0,016 / 0,016 | 0,03 |
| semen curah | pembakaran klinker | 0,026 / 0,026 / 0,0268 | 0,045 |
| semen curah | penggilingan semen | 0,019 / 0,019 / 0,019 | 0,03 |
| semen curah | pengantongan atau curah | 0,004 / 0,004 / 0,004 | 0,03 |
| bata ringan AAC | pencetakan bata ringan | 0,052 / 0,052 / 0,052 | 0,3 |
| bata ringan AAC | autoklaf | 0,042 / 0,042 / 0,042 | 0,1 |
| mortar instan | pencampuran mortar | 0,16 / 0,16 / 0,16 | 0,55 |

Jam mesin autoklaf per m³ masuk = siklus 0,0035 × 12 jam per siklus = 0,042. Kapasitas normal 85%. Tarif jam harian Rp22.000; tarif borongan pengantongan Rp2.650 per ton keluar, semen curah Rp660 (dasar Des 2026, × indeks upah).

### Bahan (K-24..K-27)
| Bahan | Harga isian Jan / Feb / Mar | Refraksi | Harga bersih Jan / Feb / Mar | Hari stok | Stok awal | Saldo awal |
|---|---|---|---|---|---|---|
| batu kapur dan tanah liat | 38.000 / 38.000 / 38.000 | 5% | 40.000,0000 / 40.000,0000 / 40.000,0000 | 20 | 22.000 | 880.000.000 |
| klinker beli | 880.000 / 880.000 / 910.000 | 0% | 880.000,0000 / 880.000,0000 / 910.000,0000 | 15 | 1.200 | 1.044.000.000 |
| gypsum | 950.000 / 950.000 / 950.000 | 2% | 969.387,7551 / 969.387,7551 / 969.387,7551 | 30 | 900 | 868.500.000 |
| aditif dan fly ash | 240.000 / 240.000 / 240.000 | 0% | 240.000,0000 / 240.000,0000 / 240.000,0000 | 20 | 2.400 | 576.000.000 |
| pasir dan kapur | 175.000 / 175.000 / 175.000 | 3% | 180.412,3711 / 180.412,3711 / 180.412,3711 | 15 | 2.500 | 450.000.000 |
| semen untuk bata ringan | 1.020.000 / 1.020.000 / 1.020.000 | 0% | 1.020.000,0000 / 1.020.000,0000 / 1.020.000,0000 | 7 | 90 | 90.900.000 |
| kantong dan kemasan | 4.200 / 4.200 / 4.200 | 0% | 4.200,0000 / 4.200,0000 / 4.200,0000 | 30 | 220.000 | 913.000.000 |

Resep: batu kapur 1 ton per ton input produksi semen; semen untuk bata ringan 0,075 per m³ masuk pencetakan dan 0,24 per ton masuk pencampuran; pasir dan kapur 0,52 dan 0,77; gypsum, aditif, dan klinker beli per ton semen jadi; kantong = produksi ÷ isi per sak × (1 + pecah).
| Produk | Kantong per unit (KANTONG_RESEP) | Klinker beli per ton (Jan / Feb / Mar) |
|---|---|---|
| semen kantong | 20,24 | 0,0624 / 0,0624 / 0,117 |
| semen curah | 0,033333333 | 0,0724 / 0,0724 / 0,13575 |
| bata ringan AAC | 0,51 | 0 / 0 / 0 |
| mortar instan | 25,25 | 0 / 0 / 0 |

### Energi (K-28)
Batubara per ton umpan kiln = panas spesifik 760.000 ÷ nilai kalor × 0,62: Januari 0,090615385; Februari 0,090615385; Maret 0,096163265. Harga batubara 1.250.000 / 1.250.000 / 1.320.000 per ton, listrik 1.450 per kWh, bahan bakar boiler 9.500 per satuan (dasar Des 2026, × indeks inflasi). Listrik per ton masuk: penggilingan bahan baku 24, kiln 22, penggilingan semen 36 (kantong) dan 40 (curah), pengantongan 1,5 dan 1; bata ringan 9 (cetak) dan 3 (autoklaf); mortar 6. Boiler 6 per m³ masuk autoklaf.

### Overhead (K-29..K-31)
| Pool | Dasar per bulan | Tarif per jam mesin | Porsi variabel | Basis |
|---|---|---|---|---|
| SDM tidak langsung | dari SDM/penyusutan |  | 20% | jam orang |
| staf pabrik | dari SDM/penyusutan |  | 0% | jam orang |
| penyusutan pabrik | dari SDM/penyusutan |  | 0% | jam mesin |
| listrik pabrik | 140.000.000 | 150.000 | 60% | jam mesin |
| air dan utilitas | 30.000.000 | 12.000 | 50% | jam mesin |
| pemeliharaan mesin | 220.000.000 | 140.000 | 40% | jam mesin |
| pemeliharaan bangunan | 35.000.000 |  | 0% | luas |
| rumah tangga pabrik | 30.000.000 |  | 0% | jam orang |
| mutu dan sanitasi | 55.000.000 |  | 30% | volume produksi |
| asuransi pabrik | 75.000.000 |  | 0% | jam mesin |

### Lapis umum
SDM (orang / gaji pokok / tunjangan / lembur): LANGSUNG 50 / 4.300.000 / 500.000 / 10%; TIDAK_LANGSUNG 15 / 4.000.000 / 300.000 / 5%; STAF_PABRIK 12 / 9.000.000 / 1.000.000 / 0%; JUAL 10 / 5.000.000 / 1.000.000 / 0%; UMUM 12 / 8.000.000 / 2.000.000 / 0%. THR Maret, bonus Desember (faktor 1). BPJS: Kesehatan 4% (batas 12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10 jt). Gaji terutang 5 hari, BPJS 10 hari, akrual 5 hari, DPO bahan dan lain 20 hari.

Aset: kiln dan penggilingan (PABRIK, 95 M, akum 30 M, 240 bulan sejak 2019-07); mesin cetak bata ringan baru (capex 2,5 M Januari + 1,5 M Februari, siap Februari, 120 bulan, sisa 200 jt); truk curah (JUAL, 3 M, akum 1,2 M, 96 bulan, sisa 300 jt, dijual Maret Rp1 M); peralatan kantor (UMUM, 400 jt, akum 200 jt, 36 bulan). Sewa gudang semen (PABRIK) mulai Februari, 24 bulan, Rp60 jt di muka, diskonto 12%. Prepaid 120 jt dibayar Januari, 12 bulan; saldo pembuka 60 jt ÷ 12. Kredit investasi 30 M, 12%, angsuran 800 jt; rekening koran 2 M, 15%, plafon 10 M, kas minimum 3 M. PPN 11%, porsi PPN masukan 85%, PPh 22%, koreksi 15 jt, PPh 25 Rp350 jt per bulan. Beban umum dasar: sewa kantor 25 jt, jasa profesional 40 jt, ATK 5 jt; promosi 60 jt. Imbalan kerja 18 jt per bulan, pesangon 25 jt Februari. Pendapatan bunga 3 jt; lain-lain 10 jt Februari; dividen 2,5 M Maret.

## 3. Langkah hitung per bulan
### Januari 2027-01

**Rencana produksi (K-23) dan alur massa (K-21).**
| Produk | Stok awal | Jual | Target stok | Dihapus | Produksi = jual + target + hapus − awal | Stok akhir | Unit masuk tahap (= produksi ÷ hasil kali rendemen hilir) |
|---|---|---|---|---|---|---|---|
| semen kantong | 2.300,000 | 10.550,000 | 6.200,000 × 6 ÷ 31 = 1.200,000 | 2.300,000 × 0,002 = 4,600 | 9.454,600 | 1.200,000 | penggilingan bahan baku 11.335,731; pembakaran klinker 11.109,017; penggilingan semen 9.598,091; pengantongan atau curah 9.502,111 |
| semen curah | 500,000 | 5.400,000 | 3.600,000 × 3 ÷ 31 = 348,387 | 500,000 × 0,001 = 0,500 | 5.248,887 | 348,387 | penggilingan bahan baku 7.279,812; pembakaran klinker 7.134,215; penggilingan semen 5.312,531; pengantongan atau curah 5.259,406 |
| bata ringan AAC | 1.700,000 | 5.000,000 | 3.900,000 × 10 ÷ 31 = 1.258,065 | 1.700,000 × 0,004 = 6,800 | 4.564,865 | 1.258,065 | pencetakan bata ringan 4.853,657; autoklaf 4.610,974 |
| mortar instan | 300,000 | 1.100,000 | 850,000 × 8 ÷ 31 = 219,355 | 300,000 × 0,002 = 0,600 | 1.019,955 | 219,355 | pencampuran mortar 1.035,487 |

**Jam dan utilisasi (K-20, K-22, K-22a, K-31).**
| Tahap | Jam tersedia = hk × shift × jam × lini × (1 − henti) | Jam mesin | Utilisasi | Jam orang | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|
| penggilingan bahan baku | 25 × 3 × 8 × 1 × 0,9 = 540,00 | 297,8487 | 0,551572 | 558,4663 | 0 | 0 |
| pembakaran klinker | 25 × 3 × 8 × 1 × 0,92 = 552,00 | 474,3240 | 0,859283 | 820,9454 | 0 | 0 |
| penggilingan semen | 25 × 3 × 8 × 1 × 0,9 = 540,00 | 302,4980 | 0,560182 | 447,3187 | 0 | 0 |
| pengantongan atau curah | 25 × 2 × 8 × 1 × 0,95 = 380,00 | 325,1052 | 0,85554 | 1.298,0354 | 0 | 0 |
| pencetakan bata ringan | 25 × 2 × 8 × 1 × 0,94 = 376,00 | 252,3902 | 0,67125 | 1.456,0971 | 0 | 0 |
| autoklaf | 25 × 3 × 8 × 1 × 0,95 = 570,00 | 193,6609 | 0,339756 | 461,0974 | 0 | 0 |
| pencampuran mortar | 25 × 2 × 8 × 1 × 0,95 = 380,00 | 165,6779 | 0,435995 | 569,5179 | 0 | 0 |

Utilisasi penentu 0,859283 (pembakaran klinker); faktor serap = min(1; 0,859283 ÷ 0,85) = 1.
Jam mesin per produk: semen kantong 975,8336; semen curah 423,9423; bata ringan AAC 446,0511; mortar instan 165,6779 (jumlah 2.011,5049). Jam orang per produk: semen kantong 2.268,1737; semen curah 856,5921; bata ringan AAC 1.917,1946; mortar instan 569,5179 (jumlah 5.611,4784).

**Produk ikutan (K-23a, K-23b, K-15).** Terbentuk = m³ masuk pencetakan 4.853,6571 × 0,03 = 145,6097 m³. NRV = 55.000 × (1 − 0,25) = 41.250,00; nilai masuk (= kredit ke bata ringan) = 6.006.400,68. Target stok = 155,0639 × 10 ÷ 31 = 50,0206; terjual = 60,0000 + 145,6097 − 50,0206 = 155,5891. Rata-rata = (2.460.000,00 + 6.006.400,68) ÷ (60,0000 + 145,6097) = 41.177,0462; beban pokok = 6.406.699,51; pendapatan = 155,5891 × 55.000 = 8.557.400,42; biaya olah dan jual = 2.139.350,11; saldo akhir 2.059.701,17 (50,0206 m³).

**Bahan (K-24..K-27).**
| Bahan | Pemakaian | Target stok = pakai bulan berikut × hari ÷ hari kalender | Beli = pakai + target − stok awal | Harga | Beli Rp | Rata-rata = (saldo + beli Rp) ÷ (stok + beli) | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| batu kapur dan tanah liat | 18.615,5430 | 14.670,4733 × 20 ÷ 31 = 9.464,8215 | 18.615,5430 + 9.464,8215 − 22.000,0000 = 6.080,3645 | 40.000,0000 | 243.214.578 | 40.000,0000 | 744.621.720 | 378.592.858 |
| klinker beli | 969,9865 | 764,3803 × 15 ÷ 31 = 369,8614 | 969,9865 + 369,8614 − 1.200,0000 = 139,8479 | 880.000,0000 | 123.066.165 | 871.043,7596 | 844.900.658 | 322.165.507 |
| gypsum | 614,3839 | 484,4343 × 30 ÷ 31 = 468,8073 | 614,3839 + 468,8073 − 900,0000 = 183,1913 | 969.387,7551 | 177.583.370 | 965.742,0651 | 593.336.395 | 452.746.975 |
| aditif dan fly ash | 1.964,2724 | 1.579,4586 × 20 ÷ 31 = 1.019,0056 | 1.964,2724 + 1.019,0056 − 2.400,0000 = 583,2779 | 240.000,0000 | 139.986.702 | 240.000,0000 | 471.425.365 | 244.561.337 |
| pasir dan kapur | 3.321,2268 | 3.487,0988 × 15 ÷ 31 = 1.687,3059 | 3.321,2268 + 1.687,3059 − 2.500,0000 = 2.508,5327 | 180.412,3711 | 452.570.329 | 180.206,5368 | 598.506.780 | 304.063.549 |
| semen untuk bata ringan | 612,5412 | 636,7999 × 7 ÷ 31 = 143,7935 | 612,5412 + 143,7935 − 90,0000 = 666,3347 | 1.020.000,0000 | 679.661.408 | 1.018.810,0507 | 624.063.130 | 146.498.278 |
| kantong dan kemasan | 219.618,0075 | 183.891,7960 × 30 ÷ 31 = 177.959,8026 | 219.618,0075 + 177.959,8026 − 220.000,0000 = 177.577,8101 | 4.200,0000 | 745.826.802 | 4.172,3325 | 916.319.341 | 742.507.461 |

**Energi (K-28)** (unit masuk × pemakaian per unit × harga × indeks inflasi 1,005):
- semen kantong: penggilingan bahan baku/listrik 11.335,731 × 24 × 1.450 × 1,005 = 396.455.872; pembakaran klinker/batubara 11.109,017 × 0,090615385 × 1.250.000 × 1,005 = 1.264.601.340; pembakaran klinker/listrik 11.109,017 × 22 × 1.450 × 1,005 = 356.149.525; penggilingan semen/listrik 9.598,091 × 36 × 1.450 × 1,005 = 503.525.476; pengantongan atau curah/listrik 9.502,111 × 1,5 × 1.450 × 1,005 = 20.770.426; jumlah **2.541.502.640**
- semen curah: penggilingan bahan baku/listrik 7.279,812 × 24 × 1.450 × 1,005 = 254.604.129; pembakaran klinker/batubara 7.134,215 × 0,090615385 × 1.250.000 × 1,005 = 812.127.516; pembakaran klinker/listrik 7.134,215 × 22 × 1.450 × 1,005 = 228.719.376; penggilingan semen/listrik 5.312,531 × 40 × 1.450 × 1,005 = 309.667.445; pengantongan atau curah/listrik 5.259,406 × 1 × 1.450 × 1,005 = 7.664.269; jumlah **1.612.782.735**
- bata ringan AAC: pencetakan bata ringan/listrik 4.853,657 × 9 × 1.450 × 1,005 = 63.656.926; autoklaf/listrik 4.610,974 × 3 × 1.450 × 1,005 = 20.158.027; autoklaf/bahan bakar boiler 4.610,974 × 6 × 9.500 × 1,005 = 264.139.660; jumlah **347.954.614**
- mortar instan: pencampuran mortar/listrik 1.035,487 × 6 × 1.450 × 1,005 = 9.053.782; jumlah **9.053.782**

**SDM (K-51..K-58).** Upah harian = jam orang tahap JAM 2.025,6151 × 22.000 × 1,05 = 46.791.708; borongan = semen kantong 9.454,600 × 2.650 × 1,05 + semen curah 5.248,887 × 660 × 1,05 = 29.944.903; upah variabel engine 76.736.611; ditambah biaya shift 0.
| Kelompok | Orang | Dasar upah | Gaji (× (1+lembur)) | Upah harian/borongan/shift | THR akrual | Bonus akrual | BPJS | Jumlah biaya | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 50 | 5.040.000 | 277.200.000 | 76.736.611 | 21.000.000 | 21.000.000 | 25.804.800 | 421.741.411 | 57.086.550 | 8.324.129 | 181.000.000 |
| TIDAK_LANGSUNG | 15 | 4.515.000 | 71.111.250 | 0 | 5.643.750 | 5.643.750 | 6.935.040 | 89.333.790 | 11.469.556 | 2.237.110 | 50.643.750 |
| STAF_PABRIK | 12 | 10.500.000 | 126.000.000 | 0 | 10.500.000 | 10.500.000 | 12.782.400 | 159.782.400 | 20.322.581 | 4.123.355 | 85.500.000 |
| JUAL | 10 | 6.300.000 | 63.000.000 | 0 | 5.250.000 | 5.250.000 | 6.451.200 | 79.951.200 | 10.161.290 | 2.081.032 | 50.250.000 |
| UMUM | 12 | 10.500.000 | 126.000.000 | 0 | 10.500.000 | 10.500.000 | 12.782.400 | 159.782.400 | 20.322.581 | 4.123.355 | 95.500.000 |

**Overhead (K-29..K-32).**
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian gerak = tarif × jam mesin × indeks |
|---|---|---|---|---|---|
| SDM tidak langsung | 89.333.790 | 17.866.758 | 71.467.032 | 71.467.032 |  |
| staf pabrik | 159.782.400 | 0 | 159.782.400 | 159.782.400 |  |
| penyusutan pabrik | 395.833.333 | 0 | 395.833.333 | 395.833.333 |  |
| listrik pabrik | 140.700.000 | 84.420.000 | 56.280.000 | 56.280.000 | 150.000 × 2.011,5049 × 1,005 = 303.234.368 |
| air dan utilitas | 30.150.000 | 15.075.000 | 15.075.000 | 15.075.000 | 12.000 × 2.011,5049 × 1,005 = 24.258.749 |
| pemeliharaan mesin | 221.100.000 | 88.440.000 | 132.660.000 | 132.660.000 | 140.000 × 2.011,5049 × 1,005 = 283.018.744 |
| pemeliharaan bangunan | 35.175.000 | 0 | 35.175.000 | 35.175.000 |  |
| rumah tangga pabrik | 30.150.000 | 0 | 30.150.000 | 30.150.000 |  |
| mutu dan sanitasi | 55.275.000 | 16.582.500 | 38.692.500 | 38.692.500 |  |
| asuransi pabrik | 75.375.000 | 0 | 75.375.000 | 75.375.000 |  |

Penyusutan pabrik = kiln 395.833.333 + mesin cetak 0 + hak guna gudang 0 = 395.833.333. Beban kapasitas menganggur = jumlah tetap × (1 − faktor serap) = 0.

**Biaya produk (K-33..K-35).**
| Produk | Bahan | Upah langsung (jam orang) | Energi | Overhead (alokasi + gerak) | Kredit ikutan | Biaya produksi | WIP akhir | Biaya selesai | Biaya per unit = (saldo jadi + selesai) ÷ (stok + produksi) | Beban pokok | Susut opname | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| semen kantong | 2.539.405.430 | 170.468.943 | 2.541.502.640 | 571.039.782 + 296.175.256 = 867.215.038 | 0 | 6.118.592.051 | 6.118.592.051 × 4 ÷ 31 = 789.495.749 | 6.629.096.303 | (1.587.000.000 + 6.629.096.303) ÷ (2.300,000 + 9.454,600) = 698.968,5997 | 10.550,000 × 698.968,5997 = 7.374.118.727 | 3.215.256 | 838.762.320 |
| semen curah | 914.030.858 | 64.378.825 | 1.612.782.735 | 247.386.256 + 128.670.727 = 376.056.984 | 0 | 2.967.249.401 | 2.967.249.401 × 4 ÷ 31 = 382.870.890 | 3.234.378.511 | (320.000.000 + 3.234.378.511) ÷ (500,000 + 5.248,887) = 618.272,4501 | 5.400,000 × 618.272,4501 = 3.338.671.231 | 309.136 | 215.398.144 |
| bata ringan AAC | 835.408.711 | 144.090.432 | 347.954.614 | 309.500.248 + 135.380.966 = 444.881.214 | 6.006.401 | 1.766.328.570 | 1.766.328.570 × 1 ÷ 31 = 56.978.341 | 1.754.350.229 | (680.000.000 + 1.754.350.229) ÷ (1.700,000 + 4.564,865) = 388.571,8874 | 5.000,000 × 388.571,8874 = 1.942.859.437 | 2.642.289 | 488.848.503 |
| mortar instan | 504.328.391 | 42.803.212 | 9.053.782 | 104.948.236 + 50.284.913 = 155.233.149 | 0 | 711.418.533 | 711.418.533 × 0,5 ÷ 31 = 11.474.492 | 711.944.041 | (216.000.000 + 711.944.041) ÷ (300,000 + 1.019,955) = 703.011,9618 | 1.100,000 × 703.011,9618 = 773.313.158 | 421.807 | 154.209.075 |

**Laba rugi.**
- Pendapatan: kotor 20.576.000.000 − potongan 396.665.000 − klaim 11.138.000 − retur 33.891.975 = neto 20.134.305.025; + produk ikutan 8.557.400 = **20.142.862.425**.
- Beban pokok = produk 13.428.962.553 + kapasitas menganggur 0 + susut opname 6.588.488 + produk ikutan 6.406.700 = **13.441.957.740**.
- Beban penjualan = kirim 955.000.000 (11.750,000 × 40.000 + 6.500,000 × 60.000 + 3.800,000 × 25.000) + komisi 112.634.330 + promosi 60.300.000 + SDM JUAL 79.951.200 + penyusutan truk 28.125.000 + kerugian piutang 42.202.835 + olah ikutan 2.139.350 = **1.280.352.716**.
- Beban umum = GA tunai 70.350.000 + SDM UMUM 159.782.400 + penyusutan 11.111.111 + imbalan 18.000.000 + amortisasi prepaid 15.000.000 = **274.243.511**.
- Lain-lain = laba pelepasan 0 + input 0 = 0. Laba usaha **5.146.308.459**; penyusutan total 435.069.444; EBITDA 5.581.377.903.
- Keuangan = bunga kredit investasi 30.000.000.000 × 12% ÷ 12 = 300.000.000 + rekening koran 2.000.000.000 × 15% ÷ 12 = 25.000.000 + bunga sewa 0,00 − pendapatan bunga 3.000.000 = 322.000.000.
- Laba sebelum pajak **4.824.308.459**; PPh tahun berjalan = max(0; LSP kumulatif + koreksi kumulatif 4.839.308.459) × 22% = 1.064.647.861; beban bulan ini 1.064.647.861; laba bersih **3.759.660.598**.
**Pajak dan modal kerja.**
- PPN keluaran = (neto 20.134.305.025 + ikutan 8.557.400) × 11% = 2.215.714.867. Dasar non-bahan = GA 70.350.000 + pool tunai 1.198.436.862 + energi 4.511.293.771 + kirim 955.000.000 + promosi 60.300.000 + olah ikutan 2.139.350 = 6.797.519.982. PPN masukan = (bahan 2.561.909.356 + non-bahan + capex 2.500.000.000) × 11% × 85% = 1.108.856.643. Setoran 900.000.000; saldo PPN = 900.000.000 + 2.215.714.867 − 1.108.856.643 − 900.000.000 = **1.106.858.224**.
- Utang PPh = 0 + 1.064.647.861 − PPh 25 350.000.000 = **714.647.861**.
- Piutang = toko bangunan dan distributor 11.263.433.025 × 1,11 × 21 ÷ 31 = 8.469.374.962; proyek dan kontraktor 5.502.172.000 × 1,11 × 60 ÷ 31 = 11.820.795.329; pabrik beton 3.368.700.000 × 1,11 × 30 ÷ 31 = 3.618.635.806; cadangan 339.202.835.
- Utang bahan = 2.561.909.356 × 1,0935 × 20 ÷ 31 = 1.807.385.729; utang lain = 6.797.519.982 × 1,0935 × 20 ÷ 31 = 4.795.540.710; akrual = (70.350.000 + 1.198.436.862 + 4.511.293.771) × 5 ÷ 31 = 932.271.070.
- Persediaan = bahan 2.591.135.966 + WIP 1.240.819.472 + jadi 1.697.218.043 + ikutan 2.059.701. Aset modal kerja **29.265.836.445**; liabilitas modal kerja **11.830.742.633** (termasuk THR 462.893.750, gaji 119.362.558, BPJS 20.888.981, bonus 52.893.750, imbalan 1.818.000.000).
**Arus kas dan neraca.**
- Operasi = laba bersih 3.759.660.598 + penyusutan 435.069.444 − laba pelepasan 0 − kenaikan aset MK -3.032.023.555 + kenaikan liabilitas MK 302.542.633 = **7.529.296.230**.
- Investasi = hasil jual 0 − capex 2.500.000.000 = -2.500.000.000. Pendanaan sebelum revolver = − angsuran 800.000.000 − pokok sewa 0,00 − dividen 0 = -800.000.000.
- Kas sebelum revolver 12.229.296.230 vs kas minimum 3.000.000.000 → revolver -2.000.000.000; kas akhir **10.229.296.230** (cek kas metode langsung: 10.229.296.230).
- Aset tetap 98.400.000.000 − akumulasi 31.835.069.444 + AdP 2.500.000.000 + hak guna 0,00; liabilitas sewa 0,00; pinjaman 29.200.000.000. Jumlah aset **108.560.063.230** = liabilitas 41.030.742.633 + ekuitas 67.529.320.598 (saldo laba 23.769.660.000 + 3.759.660.598 − 0 = 27.529.320.598).

### Februari 2027-02

**Rencana produksi (K-23) dan alur massa (K-21).**
| Produk | Stok awal | Jual | Target stok | Dihapus | Produksi = jual + target + hapus − awal | Stok akhir | Unit masuk tahap (= produksi ÷ hasil kali rendemen hilir) |
|---|---|---|---|---|---|---|---|
| semen kantong | 1.200,000 | 6.200,000 | 12.500,000 × 6 ÷ 28 = 2.678,571 | 1.200,000 × 0,002 = 2,400 | 7.680,971 | 2.678,571 | penggilingan bahan baku 9.209,213; pembakaran klinker 9.025,029; penggilingan semen 7.797,545; pengantongan atau curah 7.719,569 |
| semen curah | 348,387 | 3.600,000 | 6.400,000 × 3 ÷ 28 = 685,714 | 348,387 × 0,001 = 0,348 | 3.937,676 | 685,714 | penggilingan bahan baku 5.461,260; pembakaran klinker 5.352,035; penggilingan semen 3.985,421; pengantongan atau curah 3.945,567 |
| bata ringan AAC | 1.258,065 | 3.900,000 | 6.200,000 × 10 ÷ 28 = 2.214,286 | 1.258,065 × 0,004 = 5,032 | 4.861,253 | 2.214,286 | pencetakan bata ringan 5.168,797; autoklaf 4.910,357 |
| mortar instan | 219,355 | 850,000 | 1.370,000 × 8 ÷ 28 = 391,429 | 219,355 × 0,002 = 0,439 | 1.022,512 | 391,429 | pencampuran mortar 1.038,084 |

**Jam dan utilisasi (K-20, K-22, K-22a, K-31).**
| Tahap | Jam tersedia = hk × shift × jam × lini × (1 − henti) | Jam mesin | Utilisasi | Jam orang | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|
| penggilingan bahan baku | 23 × 3 × 8 × 1 × 0,9 = 496,80 | 234,7276 | 0,472479 | 440,1142 | 0 | 0 |
| pembakaran klinker | 23 × 3 × 8 × 1 × 0,92 = 507,84 | 373,8037 | 0,736066 | 646,9679 | 0 | 0 |
| penggilingan semen | 23 × 3 × 8 × 1 × 0,9 = 496,80 | 239,4714 | 0,482028 | 353,4890 | 0 | 0 |
| pengantongan atau curah | 23 × 2 × 8 × 1 × 0,95 = 349,60 | 262,8085 | 0,751741 | 1.044,7153 | 0 | 0 |
| pencetakan bata ringan | 23 × 2 × 8 × 1 × 0,94 = 345,92 | 268,7774 | 0,776993 | 1.550,6391 | 0 | 0 |
| autoklaf | 23 × 3 × 8 × 1 × 0,95 = 524,40 | 206,2350 | 0,393278 | 491,0357 | 0 | 0 |
| pencampuran mortar | 23 × 2 × 8 × 1 × 0,95 = 349,60 | 166,0934 | 0,475096 | 570,9460 | 0 | 0 |

Utilisasi penentu 0,776993 (pencetakan bata ringan); faktor serap = min(1; 0,776993 ÷ 0,85) = 0,914109475.
Jam mesin per produk: semen kantong 792,7728; semen curah 318,0383; bata ringan AAC 475,0124; mortar instan 166,0934 (jumlah 1.751,9170). Jam orang per produk: semen kantong 1.842,6774; semen curah 642,6090; bata ringan AAC 2.041,6748; mortar instan 570,9460 (jumlah 5.097,9071).

**Produk ikutan (K-23a, K-23b, K-15).** Terbentuk = m³ masuk pencetakan 5.168,7969 × 0,03 = 155,0639 m³. NRV = 55.000 × (1 − 0,25) = 41.250,00; nilai masuk (= kredit ke bata ringan) = 6.396.386,13. Target stok = 191,2144 × 10 ÷ 28 = 68,2909; terjual = 50,0206 + 155,0639 − 68,2909 = 136,7937. Rata-rata = (2.059.701,17 + 6.396.386,13) ÷ (50,0206 + 155,0639) = 41.232,2064; beban pokok = 5.640.304,59; pendapatan = 136,7937 × 55.000 = 7.523.651,52; biaya olah dan jual = 1.880.912,88; saldo akhir 2.815.782,71 (68,2909 m³).

**Bahan (K-24..K-27).**
| Bahan | Pemakaian | Target stok = pakai bulan berikut × hari ÷ hari kalender | Beli = pakai + target − stok awal | Harga | Beli Rp | Rata-rata = (saldo + beli Rp) ÷ (stok + beli) | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| batu kapur dan tanah liat | 14.670,4733 | 21.682,3211 × 20 ÷ 28 = 15.487,3722 | 14.670,4733 + 15.487,3722 − 9.464,8215 = 20.693,0240 | 40.000,0000 | 827.720.960 | 40.000,0000 | 586.818.930 | 619.494.888 |
| klinker beli | 764,3803 | 2.292,6832 × 15 ÷ 28 = 1.228,2232 | 764,3803 + 1.228,2232 − 369,8614 = 1.622,7420 | 880.000,0000 | 1.428.012.996 | 878.337,5679 | 671.383.959 | 1.078.794.545 |
| gypsum | 484,4343 | 774,8903 × 30 ÷ 28 = 830,2396 | 484,4343 + 830,2396 − 468,8073 = 845,8665 | 969.387,7551 | 819.972.650 | 968.087,7169 | 468.974.855 | 803.744.770 |
| aditif dan fly ash | 1.579,4586 | 2.521,0216 × 20 ÷ 28 = 1.800,7297 | 1.579,4586 + 1.800,7297 − 1.019,0056 = 2.361,1828 | 240.000,0000 | 566.683.869 | 240.000,0000 | 379.070.073 | 432.175.134 |
| pasir dan kapur | 3.487,0988 | 4.356,3475 × 15 ÷ 28 = 2.333,7576 | 3.487,0988 + 2.333,7576 − 1.687,3059 = 4.133,5505 | 180.412,3711 | 745.743.648 | 180.352,7054 | 628.907.706 | 420.899.491 |
| semen untuk bata ringan | 636,7999 | 802,8042 × 7 ÷ 28 = 200,7010 | 636,7999 + 200,7010 − 143,7935 = 693,7074 | 1.020.000,0000 | 707.581.526 | 1.019.795,6934 | 649.405.747 | 204.674.057 |
| kantong dan kemasan | 183.891,7960 | 284.786,0529 × 30 ÷ 28 = 305.127,9138 | 183.891,7960 + 305.127,9138 − 177.959,8026 = 311.059,9073 | 4.200,0000 | 1.306.451.610 | 4.189,9315 | 770.494.023 | 1.278.465.048 |

**Energi (K-28)** (unit masuk × pemakaian per unit × harga × indeks inflasi 1,010025):
- semen kantong: penggilingan bahan baku/listrik 9.209,213 × 24 × 1.450 × 1,010025 = 323.693.446; pembakaran klinker/batubara 9.025,029 × 0,090615385 × 1.250.000 × 1,010025 = 1.032.506.251; pembakaran klinker/listrik 9.025,029 × 22 × 1.450 × 1,010025 = 290.784.613; penggilingan semen/listrik 7.797,545 × 36 × 1.450 × 1,010025 = 411.112.329; pengantongan atau curah/listrik 7.719,569 × 1,5 × 1.450 × 1,010025 = 16.958.384; jumlah **2.075.055.022**
- semen curah: penggilingan bahan baku/listrik 5.461,260 × 24 × 1.450 × 1,010025 = 191.957.111; pembakaran klinker/batubara 5.352,035 × 0,090615385 × 1.250.000 × 1,010025 = 612.298.207; pembakaran klinker/listrik 5.352,035 × 22 × 1.450 × 1,010025 = 172.441.471; penggilingan semen/listrik 3.985,421 × 40 × 1.450 × 1,010025 = 233.471.736; pengantongan atau curah/listrik 3.945,567 × 1 × 1.450 × 1,010025 = 5.778.425; jumlah **1.215.946.951**
- bata ringan AAC: pencetakan bata ringan/listrik 5.168,797 × 9 × 1.450 × 1,010025 = 68.129.013; autoklaf/listrik 4.910,357 × 3 × 1.450 × 1,010025 = 21.574.188; autoklaf/bahan bakar boiler 4.910,357 × 6 × 9.500 × 1,010025 = 282.696.251; jumlah **372.399.452**
- mortar instan: pencampuran mortar/listrik 1.038,084 × 6 × 1.450 × 1,010025 = 9.121.867; jumlah **9.121.867**

**SDM (K-51..K-58).** Upah harian = jam orang tahap JAM 2.121,5851 × 22.000 × 1,05 = 49.008.616; borongan = semen kantong 7.680,971 × 2.650 × 1,05 + semen curah 3.937,676 × 660 × 1,05 = 24.101.112; upah variabel engine 73.109.728; ditambah biaya shift 0.
| Kelompok | Orang | Dasar upah | Gaji (× (1+lembur)) | Upah harian/borongan/shift | THR akrual | Bonus akrual | BPJS | Jumlah biaya | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 50 | 5.040.000 | 277.200.000 | 73.109.728 | 21.000.000 | 21.000.000 | 25.804.800 | 418.114.528 | 62.555.309 | 9.216.000 | 202.000.000 |
| TIDAK_LANGSUNG | 15 | 4.515.000 | 71.111.250 | 0 | 5.643.750 | 5.643.750 | 6.935.040 | 89.333.790 | 12.698.438 | 2.476.800 | 56.287.500 |
| STAF_PABRIK | 12 | 10.500.000 | 126.000.000 | 0 | 10.500.000 | 10.500.000 | 12.782.400 | 159.782.400 | 22.500.000 | 4.565.143 | 96.000.000 |
| JUAL | 10 | 6.300.000 | 63.000.000 | 0 | 5.250.000 | 5.250.000 | 6.451.200 | 79.951.200 | 11.250.000 | 2.304.000 | 55.500.000 |
| UMUM | 12 | 10.500.000 | 126.000.000 | 0 | 10.500.000 | 10.500.000 | 12.782.400 | 159.782.400 | 22.500.000 | 4.565.143 | 106.000.000 |

**Overhead (K-29..K-32).**
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian gerak = tarif × jam mesin × indeks |
|---|---|---|---|---|---|
| SDM tidak langsung | 89.333.790 | 17.866.758 | 71.467.032 | 65.328.691 |  |
| staf pabrik | 159.782.400 | 0 | 159.782.400 | 146.058.606 |  |
| penyusutan pabrik | 481.139.553 | 0 | 481.139.553 | 439.814.224 |  |
| listrik pabrik | 141.403.500 | 84.842.100 | 56.561.400 | 51.703.312 | 150.000 × 1.751,9170 × 1,010025 = 265.421.991 |
| air dan utilitas | 30.300.750 | 15.150.375 | 15.150.375 | 13.849.101 | 12.000 × 1.751,9170 × 1,010025 = 21.233.759 |
| pemeliharaan mesin | 222.205.500 | 88.882.200 | 133.323.300 | 121.872.092 | 140.000 × 1.751,9170 × 1,010025 = 247.727.192 |
| pemeliharaan bangunan | 35.350.875 | 0 | 35.350.875 | 32.314.570 |  |
| rumah tangga pabrik | 30.300.750 | 0 | 30.300.750 | 27.698.203 |  |
| mutu dan sanitasi | 55.551.375 | 16.665.412 | 38.885.962 | 35.546.027 |  |
| asuransi pabrik | 75.751.875 | 0 | 75.751.875 | 69.245.507 |  |

Penyusutan pabrik = kiln 395.833.333 + mesin cetak 31.666.667 + hak guna gudang 53.639.553 = 481.139.553. Beban kapasitas menganggur = jumlah tetap × (1 − faktor serap) = 94.283.190.

**Biaya produk (K-33..K-35).**
| Produk | Bahan | Upah langsung (jam orang) | Energi | Overhead (alokasi + gerak) | Kredit ikutan | Biaya produksi | WIP akhir | Biaya selesai | Biaya per unit = (saldo jadi + selesai) ÷ (stok + produksi) | Beban pokok | Susut opname | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| semen kantong | 2.069.980.116 | 151.130.681 | 2.075.055.022 | 528.980.070 + 241.817.554 = 770.797.624 | 0 | 5.066.963.443 | 5.066.963.443 × 4 ÷ 28 = 723.851.920 | 5.132.607.271 | (838.762.320 + 5.132.607.271) ÷ (1.200,000 + 7.680,971) = 672.377,9756 | 6.200,000 × 672.377,9756 = 4.168.743.449 | 1.613.707 | 1.801.012.435 |
| semen curah | 688.196.391 | 52.704.795 | 1.215.946.951 | 212.705.237 + 97.010.450 = 309.715.687 | 0 | 2.266.563.823 | 2.266.563.823 × 4 ÷ 28 = 323.794.832 | 2.325.639.882 | (215.398.144 + 2.325.639.882) ÷ (348,387 + 3.937,676) = 592.860,6788 | 3.600,000 × 592.860,6788 = 2.134.298.444 | 206.545 | 406.533.037 |
| bata ringan AAC | 890.468.981 | 167.451.830 | 372.399.452 | 366.876.160 + 144.891.878 = 511.768.038 | 6.396.386 | 1.935.691.915 | 1.935.691.915 × 1 ÷ 28 = 69.131.854 | 1.923.538.402 | (488.848.503 + 1.923.538.402) ÷ (1.258,065 + 4.861,253) = 394.224,8003 | 3.900,000 × 394.224,8003 = 1.537.476.721 | 1.983.841 | 872.926.344 |
| mortar instan | 506.409.806 | 46.827.222 | 9.121.867 | 118.275.711 + 50.663.060 = 168.938.771 | 0 | 731.297.667 | 731.297.667 × 0,5 ÷ 28 = 13.058.887 | 729.713.272 | (154.209.075 + 729.713.272) ÷ (219,355 + 1.022,512) = 711.768,7703 | 850,000 × 711.768,7703 = 605.003.455 | 312.260 | 278.606.633 |

**Laba rugi.**
- Pendapatan: kotor 13.356.000.000 − potongan 255.345.000 − klaim 7.354.000 − retur 21.466.575 = neto 13.071.834.425; + produk ikutan 7.523.652 = **13.079.358.077**.
- Beban pokok = produk 8.445.522.068 + kapasitas menganggur 94.283.190 + susut opname 4.116.353 + produk ikutan 5.640.305 = **8.549.561.916**.
- Beban penjualan = kirim 631.000.000 (7.550,000 × 40.000 + 4.400,000 × 60.000 + 2.600,000 × 25.000) + komisi 71.340.584 + promosi 60.601.500 + SDM JUAL 79.951.200 + penyusutan truk 28.125.000 + kerugian piutang -93.284.774 + olah ikutan 1.880.913 = **779.614.423**.
- Beban umum = GA tunai 70.701.750 + SDM UMUM 159.782.400 + penyusutan 11.111.111 + imbalan 18.000.000 + amortisasi prepaid 15.000.000 = **274.595.261**.
- Lain-lain = laba pelepasan 0 + input 10.000.000 = 10.000.000. Laba usaha **3.485.586.476**; penyusutan total 520.375.664; EBITDA 4.005.962.140.
- Keuangan = bunga kredit investasi 29.200.000.000 × 12% ÷ 12 = 292.000.000 + rekening koran 0 × 15% ÷ 12 = 0 + bunga sewa 0,00 − pendapatan bunga 3.000.000 = 289.000.000.
- Laba sebelum pajak **3.196.586.476**; PPh tahun berjalan = max(0; LSP kumulatif + koreksi kumulatif 8.050.894.935) × 22% = 1.771.196.886; beban bulan ini 706.549.025; laba bersih **2.490.037.452**.
**Pajak dan modal kerja.**
- PPN keluaran = (neto 13.071.834.425 + ikutan 7.523.652) × 11% = 1.438.729.388. Dasar non-bahan = GA 70.701.750 + pool tunai 1.125.247.568 + energi 3.672.523.292 + kirim 631.000.000 + promosi 60.601.500 + olah ikutan 1.880.913 = 5.561.955.023. PPN masukan = (bahan 6.402.167.260 + non-bahan + capex 1.500.000.000) × 11% × 85% = 1.258.895.433. Setoran 1.106.858.224; saldo PPN = 1.106.858.224 + 1.438.729.388 − 1.258.895.433 − 1.106.858.224 = **179.833.955**.
- Utang PPh = 714.647.861 + 706.549.025 − PPh 25 350.000.000 = **1.071.196.886**.
- Piutang = toko bangunan dan distributor 7.134.058.425 × 1,11 × 21 ÷ 28 = 5.939.103.639; proyek dan kontraktor 3.632.876.000 × 1,11 × 60 ÷ 28 = 8.641.055.057; pabrik beton 2.304.900.000 × 1,11 × 30 ÷ 28 = 2.741.184.643; cadangan 245.918.061.
- Utang bahan = 6.402.167.260 × 1,0935 × 20 ÷ 28 = 5.000.549.928; utang lain = 5.561.955.023 × 1,0935 × 20 ÷ 28 = 4.344.284.155; akrual = (70.701.750 + 1.125.247.568 + 3.672.523.292) × 5 ÷ 28 = 869.370.109.
- Persediaan = bahan 4.838.247.933 + WIP 1.129.837.493 + jadi 3.359.078.448 + ikutan 2.815.783. Aset modal kerja **26.555.404.935**; liabilitas modal kerja **14.052.440.864** (termasuk THR 515.787.500, gaji 131.503.746, BPJS 23.127.086, bonus 105.787.500, imbalan 1.811.000.000).
**Arus kas dan neraca.**
- Operasi = laba bersih 2.490.037.452 + penyusutan 520.375.664 − laba pelepasan 0 − kenaikan aset MK -2.710.431.510 + kenaikan liabilitas MK 2.221.698.232 = **7.942.542.857**.
- Investasi = hasil jual 0 − capex 1.500.000.000 = -1.500.000.000. Pendanaan sebelum revolver = − angsuran 800.000.000 − pokok sewa 60.000.000,00 − dividen 0 = -860.000.000.
- Kas sebelum revolver 15.811.839.087 vs kas minimum 3.000.000.000 → revolver 0; kas akhir **15.811.839.087** (cek kas metode langsung: 15.811.839.087).
- Aset tetap 102.400.000.000 − akumulasi 32.301.805.556 + AdP 0 + hak guna 1.233.709.714,99; liabilitas sewa 1.227.349.267,81; pinjaman 28.400.000.000. Jumlah aset **113.699.148.182** = liabilitas 43.679.790.132 + ekuitas 70.019.358.049 (saldo laba 27.529.320.598 + 2.490.037.452 − 0 = 30.019.358.049).

### Maret 2027-03

**Rencana produksi (K-23) dan alur massa (K-21).**
| Produk | Stok awal | Jual | Target stok | Dihapus | Produksi = jual + target + hapus − awal | Stok akhir | Unit masuk tahap (= produksi ÷ hasil kali rendemen hilir) |
|---|---|---|---|---|---|---|---|
| semen kantong | 2.678,571 | 12.500,000 | 12.500,000 × 6 ÷ 31 = 2.419,355 | 2.678,571 × 0,002 = 5,357 | 12.246,141 | 2.419,355 | penggilingan bahan baku 13.565,529; pembakaran klinker 13.294,218; penggilingan semen 12.431,999; pengantongan atau curah 12.307,679 |
| semen curah | 685,714 | 6.400,000 | 6.400,000 × 3 ÷ 31 = 619,355 | 685,714 × 0,001 = 0,686 | 6.334,326 | 619,355 | penggilingan bahan baku 8.116,792; pembakaran klinker 7.954,456; penggilingan semen 6.411,132; pengantongan atau curah 6.347,020 |
| bata ringan AAC | 2.214,286 | 6.200,000 | 6.200,000 × 10 ÷ 31 = 2.000,000 | 2.214,286 × 0,004 = 8,857 | 5.994,571 | 2.000,000 | pencetakan bata ringan 6.373,813; autoklaf 6.055,123 |
| mortar instan | 391,429 | 1.370,000 | 1.370,000 × 8 ÷ 31 = 353,548 | 391,429 × 0,002 = 0,783 | 1.332,903 | 353,548 | pencampuran mortar 1.353,201 |

**Jam dan utilisasi (K-20, K-22, K-22a, K-31).**
| Tahap | Jam tersedia = hk × shift × jam × lini × (1 − henti) | Jam mesin | Utilisasi | Jam orang | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|
| penggilingan bahan baku | 26 × 3 × 8 × 1 × 0,9 = 561,60 | 346,9171 | 0,61773 | 650,4696 | 0 | 0 |
| pembakaran klinker | 26 × 3 × 8 × 1 × 0,92 = 574,08 | 569,4645 | 0,99196 | 956,1904 | 0 | 0 |
| penggilingan semen | 26 × 3 × 8 × 1 × 0,9 = 561,60 | 382,8835 | 0,681773 | 565,2939 | 0 | 0 |
| pengantongan atau curah | 26 × 2 × 8 × 1 × 0,95 = 395,20 | 419,2338 | 1,060814 | 1.667,3321 | 1 | 47.250.000 |
| pencetakan bata ringan | 26 × 2 × 8 × 1 × 0,94 = 391,04 | 331,4383 | 0,847582 | 1.912,1440 | 0 | 0 |
| autoklaf | 26 × 3 × 8 × 1 × 0,95 = 592,80 | 254,3152 | 0,429007 | 605,5123 | 0 | 0 |
| pencampuran mortar | 26 × 2 × 8 × 1 × 0,95 = 395,20 | 216,5121 | 0,547855 | 744,2604 | 0 | 0 |

Utilisasi penentu 1,060814 (pengantongan atau curah); faktor serap = min(1; 1,060814 ÷ 0,85) = 1.
Shift tambahan pengantongan atau curah: kekurangan 24,0338 jam ÷ jam per shift 197,60 → dibulatkan ke atas 1; biaya 1 × 45.000.000 × 1,05 = 47.250.000.
Jam mesin per produk: semen kantong 1.228,2512; semen curah 490,2477; bata ringan AAC 585,7534; mortar instan 216,5121 (jumlah 2.520,7645). Jam orang per produk: semen kantong 2.855,0871; semen curah 984,1989; bata ringan AAC 2.517,6563; mortar instan 744,2604 (jumlah 7.101,2026).

**Produk ikutan (K-23a, K-23b, K-15).** Terbentuk = m³ masuk pencetakan 6.373,8133 × 0,03 = 191,2144 m³. NRV = 60.000 × (1 − 0,25) = 45.000,00; nilai masuk (= kredit ke bata ringan) = 8.604.647,98. Target stok = 191,2144 × 10 ÷ 31 = 61,6821; terjual = 68,2909 + 191,2144 − 61,6821 = 197,8232. Rata-rata = (2.815.782,71 + 8.604.647,98) ÷ (68,2909 + 191,2144) = 44.008,4754; beban pokok = 8.705.897,08; pendapatan = 197,8232 × 60.000 = 11.869.391,53; biaya olah dan jual = 2.967.347,88; saldo akhir 2.714.533,61 (61,6821 m³).

**Bahan (K-24..K-27).**
| Bahan | Pemakaian | Target stok = pakai bulan berikut × hari ÷ hari kalender | Beli = pakai + target − stok awal | Harga | Beli Rp | Rata-rata = (saldo + beli Rp) ÷ (stok + beli) | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| batu kapur dan tanah liat | 21.682,3211 | 21.682,3211 × 20 ÷ 31 = 13.988,5943 | 21.682,3211 + 13.988,5943 − 15.487,3722 = 20.183,5431 | 40.000,0000 | 807.341.726 | 40.000,0000 | 867.292.844 | 559.543.770 |
| klinker beli | 2.292,6832 | 2.292,6832 × 15 ÷ 31 = 1.109,3629 | 2.292,6832 + 1.109,3629 − 1.228,2232 = 2.173,8229 | 910.000,0000 | 1.978.178.866 | 898.569,0754 | 2.060.134.255 | 996.839.156 |
| gypsum | 774,8903 | 774,8903 × 30 ÷ 31 = 749,8938 | 774,8903 + 749,8938 − 830,2396 = 694,5445 | 969.387,7551 | 673.282.968 | 968.679,8889 | 750.620.654 | 726.407.084 |
| aditif dan fly ash | 2.521,0216 | 2.521,0216 × 20 ÷ 31 = 1.626,4656 | 2.521,0216 + 1.626,4656 − 1.800,7297 = 2.346,7574 | 240.000,0000 | 563.221.787 | 240.000,0000 | 605.045.187 | 390.351.734 |
| pasir dan kapur | 4.356,3475 | 4.356,3475 × 15 ÷ 31 = 2.107,9101 | 4.356,3475 + 2.107,9101 − 2.333,7576 = 4.130,4999 | 180.412,3711 | 745.193.289 | 180.390,8303 | 785.845.134 | 380.247.646 |
| semen untuk bata ringan | 802,8042 | 802,8042 × 7 ÷ 31 = 181,2784 | 802,8042 + 181,2784 − 200,7010 = 783,3815 | 1.020.000,0000 | 799.049.111 | 1.019.958,3322 | 818.826.795 | 184.896.373 |
| kantong dan kemasan | 284.786,0529 | 284.786,0529 × 30 ÷ 31 = 275.599,4061 | 284.786,0529 + 275.599,4061 − 305.127,9138 = 255.257,5451 | 4.200,0000 | 1.072.081.690 | 4.194,5177 | 1.194.540.145 | 1.156.006.592 |

**Energi (K-28)** (unit masuk × pemakaian per unit × harga × indeks inflasi 1,015075125):
- semen kantong: penggilingan bahan baku/listrik 13.565,529 × 24 × 1.450 × 1,015075 = 479.197.073; pembakaran klinker/batubara 13.294,218 × 0,096163265 × 1.320.000 × 1,015075 = 1.712.947.772; pembakaran klinker/listrik 13.294,218 × 22 × 1.450 × 1,015075 = 430.478.704; penggilingan semen/listrik 12.431,999 × 36 × 1.450 × 1,015075 = 658.733.352; pengantongan atau curah/listrik 12.307,679 × 1,5 × 1.450 × 1,015075 = 27.172.751; jumlah **3.308.529.652**
- semen curah: penggilingan bahan baku/listrik 8.116,792 × 24 × 1.450 × 1,015075 = 286.722.558; pembakaran klinker/batubara 7.954,456 × 0,096163265 × 1.320.000 × 1,015075 = 1.024.924.387; pembakaran klinker/listrik 7.954,456 × 22 × 1.450 × 1,015075 = 257.572.431; penggilingan semen/listrik 6.411,132 × 40 × 1.450 × 1,015075 = 377.451.254; pengantongan atau curah/listrik 6.347,020 × 1 × 1.450 × 1,015075 = 9.341.919; jumlah **1.956.012.548**
- bata ringan AAC: pencetakan bata ringan/listrik 6.373,813 × 9 × 1.450 × 1,015075 = 84.432.187; autoklaf/listrik 6.055,123 × 3 × 1.450 × 1,015075 = 26.736.859; autoklaf/bahan bakar boiler 6.055,123 × 6 × 9.500 × 1,015075 = 350.345.050; jumlah **461.514.096**
- mortar instan: pencampuran mortar/listrik 1.353,201 × 6 × 1.450 × 1,015075 = 11.950.323; jumlah **11.950.323**

**SDM (K-51..K-58).** Upah harian = jam orang tahap JAM 2.656,4044 × 22.000 × 1,05 = 61.362.941; borongan = semen kantong 12.246,141 × 2.650 × 1,05 + semen curah 6.334,326 × 660 × 1,05 = 38.464.574; upah variabel engine 99.827.515; ditambah biaya shift 47.250.000.
| Kelompok | Orang | Dasar upah | Gaji (× (1+lembur)) | Upah harian/borongan/shift | THR akrual | Bonus akrual | BPJS | Jumlah biaya | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 50 | 5.040.000 | 277.200.000 | 147.077.515 | 21.000.000 | 21.000.000 | 25.804.800 | 492.082.315 | 68.431.857 | 8.324.129 | 0 |
| TIDAK_LANGSUNG | 15 | 4.515.000 | 71.111.250 | 0 | 5.643.750 | 5.643.750 | 6.935.040 | 89.333.790 | 11.469.556 | 2.237.110 | 0 |
| STAF_PABRIK | 12 | 10.500.000 | 126.000.000 | 0 | 10.500.000 | 10.500.000 | 12.782.400 | 159.782.400 | 20.322.581 | 4.123.355 | 0 |
| JUAL | 10 | 6.300.000 | 63.000.000 | 0 | 5.250.000 | 5.250.000 | 6.451.200 | 79.951.200 | 10.161.290 | 2.081.032 | 0 |
| UMUM | 12 | 10.500.000 | 126.000.000 | 0 | 10.500.000 | 10.500.000 | 12.782.400 | 159.782.400 | 20.322.581 | 4.123.355 | 0 |

**Overhead (K-29..K-32).**
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian gerak = tarif × jam mesin × indeks |
|---|---|---|---|---|---|
| SDM tidak langsung | 89.333.790 | 17.866.758 | 71.467.032 | 71.467.032 |  |
| staf pabrik | 159.782.400 | 0 | 159.782.400 | 159.782.400 |  |
| penyusutan pabrik | 481.139.553 | 0 | 481.139.553 | 481.139.553 |  |
| listrik pabrik | 142.110.518 | 85.266.310 | 56.844.207 | 56.844.207 | 150.000 × 2.520,7645 × 1,015075 = 383.814.795 |
| air dan utilitas | 30.452.254 | 15.226.127 | 15.226.127 | 15.226.127 | 12.000 × 2.520,7645 × 1,015075 = 30.705.184 |
| pemeliharaan mesin | 223.316.528 | 89.326.611 | 133.989.916 | 133.989.916 | 140.000 × 2.520,7645 × 1,015075 = 358.227.142 |
| pemeliharaan bangunan | 35.527.629 | 0 | 35.527.629 | 35.527.629 |  |
| rumah tangga pabrik | 30.452.254 | 0 | 30.452.254 | 30.452.254 |  |
| mutu dan sanitasi | 55.829.132 | 16.748.740 | 39.080.392 | 39.080.392 |  |
| asuransi pabrik | 76.130.634 | 0 | 76.130.634 | 76.130.634 |  |

Penyusutan pabrik = kiln 395.833.333 + mesin cetak 31.666.667 + hak guna gudang 53.639.553 = 481.139.553. Beban kapasitas menganggur = jumlah tetap × (1 − faktor serap) = 0.

**Biaya produk (K-33..K-35).**
| Produk | Bahan | Upah langsung (jam orang) | Energi | Overhead (alokasi + gerak) | Kredit ikutan | Biaya produksi | WIP akhir | Biaya selesai | Biaya per unit = (saldo jadi + selesai) ÷ (stok + produksi) | Beban pokok | Susut opname | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| semen kantong | 3.873.287.468 | 197.845.063 | 3.308.529.652 | 617.014.193 + 376.523.711 = 993.537.903 | 0 | 8.373.200.086 | 8.373.200.086 × 4 ÷ 31 = 1.080.412.914 | 8.016.639.092 | (1.801.012.435 + 8.016.639.092) ÷ (2.678,571 + 12.246,141) = 657.811,7915 | 12.500,000 × 657.811,7915 = 8.222.647.394 | 3.523.992 | 1.591.480.141 |
| semen curah | 1.450.352.188 | 68.200.681 | 1.956.012.548 | 246.392.243 + 150.286.748 = 396.678.990 | 0 | 3.871.244.407 | 3.871.244.407 × 4 ÷ 31 = 499.515.407 | 3.695.523.832 | (406.533.037 + 3.695.523.832) ÷ (685,714 + 6.334,326) = 584.335,2097 | 6.400,000 × 584.335,2097 = 3.739.745.342 | 400.687 | 361.910.840 |
| bata ringan AAC | 1.098.284.700 | 174.462.579 | 461.514.096 | 343.868.249 + 179.564.293 = 523.432.542 | 8.604.648 | 2.249.089.268 | 2.249.089.268 × 1 ÷ 31 = 72.551.267 | 2.245.669.855 | (872.926.344 + 2.245.669.855) ÷ (2.214,286 + 5.994,571) = 379.906,2579 | 6.200,000 × 379.906,2579 = 2.355.418.799 | 3.364.884 | 759.812.516 |
| mortar instan | 660.380.659 | 51.573.992 | 11.950.323 | 116.800.007 + 66.372.369 = 183.172.376 | 0 | 907.077.350 | 907.077.350 × 0,5 ÷ 31 = 14.630.280 | 905.505.957 | (278.606.633 + 905.505.957) ÷ (391,429 + 1.332,903) = 686.708,3073 | 1.370,000 × 686.708,3073 = 940.790.381 | 537.595 | 242.784.614 |

**Laba rugi.**
- Pendapatan: kotor 24.632.400.000 − potongan 470.259.000 − klaim 14.126.800 − retur 39.806.325 = neto 24.108.207.875; + produk ikutan 11.869.392 = **24.120.077.267**.
- Beban pokok = produk 15.258.601.917 + kapasitas menganggur 0 + susut opname 7.827.157 + produk ikutan 8.705.897 = **15.275.134.971**.
- Beban penjualan = kirim 1.157.200.000 (13.850,000 × 40.000 + 8.220,000 × 60.000 + 4.400,000 × 25.000) + komisi 132.289.687 + promosi 60.904.508 + SDM JUAL 79.951.200 + penyusutan truk 0 + kerugian piutang 174.361.614 + olah ikutan 2.967.348 = **1.607.674.356**.
- Beban umum = GA tunai 71.055.259 + SDM UMUM 159.782.400 + penyusutan 11.111.111 + imbalan 18.000.000 + amortisasi prepaid 15.000.000 = **274.948.770**.
- Lain-lain = laba pelepasan -743.750.000 + input 0 = -743.750.000. Laba usaha **6.218.569.170**; penyusutan total 492.250.664; EBITDA 6.710.819.834.
- Keuangan = bunga kredit investasi 28.400.000.000 × 12% ÷ 12 = 284.000.000 + rekening koran 0 × 15% ÷ 12 = 0 + bunga sewa 12.273.492,68 − pendapatan bunga 3.000.000 = 293.273.493.
- Laba sebelum pajak **5.925.295.677**; PPh tahun berjalan = max(0; LSP kumulatif + koreksi kumulatif 13.991.190.612) × 22% = 3.078.061.935; beban bulan ini 1.306.865.049; laba bersih **4.618.430.628**.
**Pajak dan modal kerja.**
- PPN keluaran = (neto 24.108.207.875 + ikutan 11.869.392) × 11% = 2.653.208.499. Dasar non-bahan = GA 71.055.259 + pool tunai 1.366.566.068 + energi 5.738.006.619 + kirim 1.157.200.000 + promosi 60.904.508 + olah ikutan 2.967.348 = 8.396.699.801. PPN masukan = (bahan 6.638.349.437 + non-bahan + capex 0) × 11% × 85% = 1.405.777.104. Setoran 179.833.955; saldo PPN = 179.833.955 + 2.653.208.499 − 1.405.777.104 − 179.833.955 = **1.247.431.396**.
- Utang PPh = 1.071.196.886 + 1.306.865.049 − PPh 25 350.000.000 = **2.028.061.935**.
- Piutang = toko bangunan dan distributor 13.228.968.675 × 1,11 × 21 ÷ 31 = 9.947.330.962; proyek dan kontraktor 6.978.639.200 × 1,11 × 60 ÷ 31 = 14.992.818.410; pabrik beton 3.900.600.000 × 1,11 × 30 ÷ 31 = 4.189.999.355; cadangan 420.279.675.
- Utang bahan = 6.638.349.437 × 1,0935 × 20 ÷ 31 = 4.683.248.457; utang lain = 8.396.699.801 × 1,0935 × 20 ÷ 31 = 5.923.736.279; akrual = (71.055.259 + 1.366.566.068 + 5.738.006.619) × 5 ÷ 31 = 1.157.359.346.
- Persediaan = bahan 4.394.292.355 + WIP 1.667.109.868 + jadi 2.955.988.111 + ikutan 2.714.534. Aset modal kerja **37.864.973.920**; liabilitas modal kerja **17.179.115.509** (termasuk THR 0, gaji 130.707.865, BPJS 20.888.981, bonus 158.681.250, imbalan 1.829.000.000).
**Arus kas dan neraca.**
- Operasi = laba bersih 4.618.430.628 + penyusutan 492.250.664 − laba pelepasan -743.750.000 − kenaikan aset MK 11.309.568.985 + kenaikan liabilitas MK 3.126.674.644 = **-2.328.463.048**.
- Investasi = hasil jual 1.000.000.000 − capex 0 = 1.000.000.000. Pendanaan sebelum revolver = − angsuran 800.000.000 − pokok sewa 47.726.507,32 − dividen 2.500.000.000 = -3.347.726.507.
- Kas sebelum revolver 11.135.649.532 vs kas minimum 3.000.000.000 → revolver 0; kas akhir **11.135.649.532** (cek kas metode langsung: 11.135.649.532).
- Aset tetap 99.400.000.000 − akumulasi 31.484.166.667 + AdP 0 + hak guna 1.180.070.162,16; liabilitas sewa 1.179.622.760,49; pinjaman 27.600.000.000. Jumlah aset **118.096.526.947** = liabilitas 45.958.738.269 + ekuitas 72.137.788.678 (saldo laba 30.019.358.049 + 4.618.430.628 − 2.500.000.000 = 32.137.788.678).

## 4. Ringkasan kunci
| Pos | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| L1.13.PPH_YTD | 1.064.647.861 | 1.771.196.886 | 3.078.061.935 |
| L1.13.PPH | 1.064.647.861 | 706.549.025 | 1.306.865.049 |
| L1.13.PAJAK_TANGGUHAN | 0 | 0 | 0 |
| L1.13.UTANG_PPH | 714.647.861 | 1.071.196.886 | 2.028.061.935 |
| L1.13.PPH_FINAL | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | 2.215.714.867 | 1.438.729.388 | 2.653.208.499 |
| L1.13.DASAR_BELI_LAIN | 6.797.519.982 | 5.561.955.023 | 8.396.699.801 |
| L1.13.PPN_MASUKAN | 1.108.856.643 | 1.258.895.433 | 1.405.777.104 |
| L1.13.SETOR_PPN | 900.000.000 | 1.106.858.224 | 179.833.955 |
| L1.13.SALDO_PPN | 1.106.858.224 | 179.833.955 | 1.247.431.396 |
| L1.13.OCI_UKUR_ULANG | 0 | 0 | 0 |
| L1.13.OCI_LINDUNG | 0 | 0 | 0 |
| L1.13.OCI | 0 | 0 | 0 |
| L1.13.AKUM_OCI | 0 | 0 | 0 |
| L1.13.MODAL | 40.000.000.000 | 40.000.000.000 | 40.000.000.000 |
| L1.13.SALDO_LABA | 27.529.320.598 | 30.019.358.049 | 32.137.788.678 |
| L1.15.PENDAPATAN | 20.142.862.425 | 13.079.358.077 | 24.120.077.267 |
| L1.15.HPP | 13.441.957.740 | 8.549.561.916 | 15.275.134.971 |
| L1.15.LABA_KOTOR | 6.700.904.685 | 4.529.796.160 | 8.844.942.296 |
| L1.15.BEBAN_JUAL | 1.280.352.716 | 779.614.423 | 1.607.674.356 |
| L1.15.BEBAN_UMUM | 274.243.511 | 274.595.261 | 274.948.770 |
| L1.15.LAIN | 0 | 10.000.000 | -743.750.000 |
| L1.15.EBIT | 5.146.308.459 | 3.485.586.476 | 6.218.569.170 |
| L1.15.PENY_TOTAL | 435.069.444 | 520.375.664 | 492.250.664 |
| L1.15.EBITDA | 5.581.377.903 | 4.005.962.140 | 6.710.819.834 |
| L1.15.KEUANGAN | 322.000.000 | 289.000.000 | 293.273.493 |
| L1.15.LSP | 4.824.308.459 | 3.196.586.476 | 5.925.295.677 |
| L1.15.LABA_BERSIH | 3.759.660.598 | 2.490.037.452 | 4.618.430.628 |
| L1.15.LABA_KOMPREHENSIF | 3.759.660.598 | 2.490.037.452 | 4.618.430.628 |
| L1.15.KAS | 10.229.296.230 | 15.811.839.087 | 11.135.649.532 |
| L1.15.MK_ASET | 29.265.836.445 | 26.555.404.935 | 37.864.973.920 |
| L1.15.MK_LIAB | 11.830.742.633 | 14.052.440.864 | 17.179.115.509 |
| L1.15.TOTAL_ASET | 108.560.063.230 | 113.699.148.182 | 118.096.526.947 |
| L1.15.TOTAL_LIAB | 41.030.742.633 | 43.679.790.132 | 45.958.738.269 |
| L1.15.EKUITAS | 67.529.320.598 | 70.019.358.049 | 72.137.788.678 |
| L1.15.AK_OPERASI | 7.529.296.230 | 7.942.542.857 | -2.328.463.048 |
| L1.15.AK_INVESTASI | -2.500.000.000 | -1.500.000.000 | 1.000.000.000 |
| L1.15.AK_PENDANAAN_DASAR | -800.000.000 | -860.000.000 | -3.347.726.507 |
| L1.15.AK_PENDANAAN | -2.800.000.000 | -860.000.000 | -3.347.726.507 |
| L1.15.ARUS_KAS_BERSIH | 2.229.296.230 | 5.582.542.857 | -4.676.189.556 |


## 5. Akun TB BIAYA_DISERAP (revisi 11; bagian O.2, K-34)

Pengurang beban, bersaldo kredit, tanpa saldo pembuka. Arus sebulan = minus jumlah semua produk dari upah langsung (K-33), energi proses (K-28), dan overhead per produk (K-32, K-29a). Bahan, beban menganggur, saldo WIP, dan kredit produk ikutan tidak ikut.

| Rp | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| Upah langsung ke produk | 421.741.411 | 418.114.528 | 492.082.315 |
| Energi proses | 4.511.293.771 | 3.672.523.292 | 5.738.006.619 |
| Overhead: alokasi sepuluh pool | 1.232.874.523 | 1.226.837.177 | 1.324.074.691 |
| Overhead: bagian mengikuti kegiatan | 610.511.862 | 534.382.943 | 772.747.120 |
| Biaya konversi bulan itu | 6.776.421.567 | 5.851.857.940 | 8.326.910.745 |
| **AKUN:BIAYA_DISERAP (kumulatif)** | -6.776.421.567 | -12.628.279.507 | -20.955.190.252 |
| Pemeriksaan arah kedua: SDM LANGSUNG + energi + sepuluh pool − menganggur | 6.776.421.567 | 5.851.857.940 | 8.326.910.745 |
| HPP + AFKIR + HPP_IKUTAN kumulatif | 13.441.957.740 | 21.897.236.466 | 37.172.371.437 |
| Pemakaian bahan kumulatif | 4.793.173.389 | 8.948.228.683 | 16.030.533.697 |
| Kenaikan WIP, barang jadi, dan ikutan sejak saldo pembuka | -1.872.362.784 | -320.728.276 | -186.647.487 |
| Akun laba rugi selain IDLE = − laba bersih kumulatif | -3.759.660.598 | -6.249.698.049 | -10.868.128.678 |

Kontrol TB (pecahan penuh, dijalankan `tulis.py` dan `hitung.py`): jumlah akun neraca termasuk saldo laba nol tiap bulan; jumlah akun laba rugi selain IDLE = minus laba bersih kumulatif; HPP + AFKIR + HPP_IKUTAN = bahan + biaya konversi − kenaikan persediaan; arus BIAYA_DISERAP cocok dari dua arah. Semua selisih nol.
