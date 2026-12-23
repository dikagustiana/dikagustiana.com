# KUNCI PRD-09: kebun kelapa sawit dan PKS dalam satu entitas (REKAAN)

Dihitung buta dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-09, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, masukan yang sudah ada di `masukan/` (tidak diubah), dan pola lapis umum PRD-01. Tidak ada registry, rumus, mesin, keluaran mesin, atau isi `tertutup/` yang dibaca. Semua angka rekaan.

Angka rupiah ditampilkan 2 desimal (ribuan titik, desimal koma). Hitungan memakai pecahan penuh (K-01); hanya `kunci.csv` dibulatkan ke rupiah dan `kunci_rinci.csv` ke 6 desimal. Skrip: `/home/claude/skenario_prd09/kunci/hitung.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Satu entitas perkebunan sawit rekaan dengan kebun inti dan pabrik kelapa sawit (PKS) sendiri. **Kebun (E4)** punya empat blok: satu blok tanaman belum menghasilkan (TBM, 53.000 pokok, ditambah tanam 50 ha pada Februari) dan tiga blok tanaman menghasilkan (muda, prima, tua). TBS yang dipanen disimpan setengah hari di kebun, lalu dijual: hampir seluruhnya ke PKS sendiri pada harga sama dengan biaya rata-rata per kg, sisanya ke pabrik pihak ketiga. **PKS (E3)** mengolah TBS kebun sendiri, plasma, dan pihak ketiga dalam tiga tahap menjadi CPO, dengan tandan kosong, inti sawit, dan cangkang sebagai produk ikutan. CPO dijual ke kilang domestik dan pembeli ekspor. Februari musim trek: panen turun, pengapalan ekspor kecil, stok CPO naik, dan PKS berjalan di bawah kapasitas normal sehingga timbul beban kapasitas menganggur. Biaya SDM pabrik (LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK) dan penyusutan PABRIK dipikul kebun 65% dan PKS 35%. Lapis umum: boiler dan turbin baru (belanja Januari dan Februari, siap Februari), tangki timbun sewaan mulai Februari, truk tangki CPO dijual Maret, THR dibayar Maret, dividen Rp12 miliar Maret yang membuat rekening koran ditarik lagi.

## 2. Angka masukan dalam bahasa biasa

| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| Januari | 31 | 6 | 25 | 1,005 | 1,05 |
| Februari | 28 | 5 | 23 | 1,010025 | 1,05 |
| Maret | 31 | 5 | 26 | 1,015075125 | 1,05 |

Semua input skenario (L1.17) kosong; tanpa valas. Porsi biaya bersama kebun 0,65 dan PKS 0,35. Tarif jam harian Rp18.000 (× indeks upah).

### Kebun (E4)
| Blok | Hamparan | Pokok awal | Pokok/ha | Luas ha (Jan/Feb/Mar) | Mortalitas/bln | Porsi TM | Kapitalisasi | HK/ha/thn | Pupuk kg/pokok/thn | Herbisida l/pokok/thn | Janjang/pokok/hari | BJR kg | Umur awal | Aset bio awal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| blok tanaman belum menghasilkan | hamparan tanaman belum menghasilkan | 53.000 | 136 | 400 / 450 / 450 | 0,08% | 0 | 1 | 60 | 3 | 0,4 | 0 / 0 / 0 | 0 | 540 | 28.000.000.000 |
| blok tanaman menghasilkan muda | hamparan tanaman menghasilkan | 94.500 | 136 | 700 / 700 / 700 | 0,03% | 1 | 0 | 45 | 6 | 0,12 | 0,028 / 0,024 / 0,03 | 11 | 2.000 | 38.500.000.000 |
| blok tanaman menghasilkan prima | hamparan tanaman menghasilkan | 165.000 | 130 | 1.300 / 1.300 / 1.300 | 0,03% | 1 | 0 | 50 | 8 | 0,12 | 0,024 / 0,02 / 0,026 | 20 | 4.000 | 52.000.000.000 |
| blok tanaman menghasilkan tua | hamparan tanaman menghasilkan | 70.000 | 120 | 600 / 600 / 600 | 0,06% | 1 | 0 | 45 | 6 | 0,15 | 0,016 / 0,013 / 0,017 | 26 | 7.300 | 7.200.000.000 |

Tanam Februari di blok TBM: 50 ha × 136 = 6.800 pokok, bibit Rp45.000/pokok, afkir bibit 3%, umur tanam 365 hari. Umur ekonomis 9.125 hari. Porsi bulan 0,5 untuk semua blok. Jam per HK 7.
| Hamparan | Ancak | Pokok/ancak | Orang/ancak | Jam/orang/hari | Borongan rawat/pokok-hari | Premi/janjang |
|---|---|---|---|---|---|---|
| hamparan tanaman belum menghasilkan | 100 | 600 | 0,5 | 7 | 4 | 0 |
| hamparan tanaman menghasilkan | 1000 | 350 | 0,4 | 7 | 2 | 400 |

Pupuk Rp7.200/7.200/7.500 per kg (selisih pemakaian 2%, hari stok 20; awal 150.000 kg senilai Rp1,08 miliar); herbisida Rp85.000/l (hari stok 30; awal 3.000 l senilai Rp255 juta). Harga TBS ke pihak ketiga Rp2.620/2.580/2.680. Hari stok TBS kebun 0,5, susut persediaan 1%, susut pengolahan 1%. Stok TBS awal 80.000 kg senilai Rp92 juta. Utilisasi normal kebun 0,90.
Pool kebun dasar per bulan (× indeks inflasi): listrik dan air 30 jt (tarif 0,02/pokok-hari), pemeliharaan jalan 180 jt, sanitasi 60 jt (tarif 1/pokok-hari), rumah tangga dan keamanan 120 jt, riset agronomi 25 jt, asuransi 40 jt. Porsi variabel: SDM tidak langsung 20%, listrik 50%, sanitasi 50%.

### PKS (E3)
| Kanal | Volume Jan/Feb/Mar (kg) | Harga Jan/Feb/Mar | Potongan FFA | Klaim |
|---|---|---|---|---|
| kilang dan pembeli domestik | 1.140.000 / 540.000 / 1.100.000 | 12.400 / 12.200 / 12.600 | 0,5% | 0% |
| pembeli ekspor | 760.000 / 230.000 / 740.000 | 12.700 / 12.500 / 12.900 | 1% | 0,2% |

| Tahap | Basis upah | Rendemen | Jam mesin/kg masuk | Jam orang/kg masuk | Jam tersedia/bln (hari kerja × 14 × (1−henti)) |
|---|---|---|---|---|---|
| sterilisasi dan perontokan | BULANAN | 1 − Σkoef − loss = 0,68 | 0,000033333333 | 0,0004 | 322 / 296,24 / 334,88 |
| pengepresan dan pemisahan inti | JAM | 1 − Σkoef − loss = 0,4 | 0,000045454545 | 0,0006 | 322 / 296,24 / 334,88 |
| klarifikasi dan pemurnian minyak | BORONG | 1 − Σkoef − loss = 0,772 | 0,0001 | 0,0012 | 332,5 / 305,9 / 345,8 |

Hari stok CPO 12, susut tangki 0,1%/bln, hari WIP 0,5, kapasitas normal 0,75, borongan klarifikasi Rp25/kg keluar. Stok CPO awal 600.000 kg senilai Rp4,56 miliar; WIP awal Rp190 juta.
| Produk ikutan | Tahap | Koefisien | Harga/kg | Biaya olah dan jual | NRV/kg | Hari stok | Stok awal | Saldo awal |
|---|---|---|---|---|---|---|---|---|
| tandan kosong | sterilisasi dan perontokan | 0,22 | 40 | 30% | 28,00 | 5 | 300.000 | 8.400.000 |
| inti sawit | pengepresan dan pemisahan inti | 0,074 | 7.800 | 3% | 7.566,00 | 10 | 120.000 | 876.000.000 |
| cangkang | pengepresan dan pemisahan inti | 0,088 | 1.100 | 5% | 1.045,00 | 10 | 200.000 | 200.000.000 |

| Bahan | Porsi per kg TBS diolah (Jan/Feb/Mar) | Harga bersih Jan/Feb/Mar | Hari stok | Stok awal | Saldo awal |
|---|---|---|---|---|---|
| TBS kebun sendiri | 0,52 / 0,5 / 0,53 | 1.127,9049 / 1.504,1616 / 1.074,1508 | 0,5 | 120.000 | 138.000.000 |
| TBS plasma | 0,25 / 0,25 / 0,25 | 2.626,8041 / 2.586,3918 / 2.677,3196 | 0,5 | 60.000 | 157.800.000 |
| TBS pihak ketiga | 0,23 / 0,25 / 0,22 | 2.576,8421 / 2.546,5263 / 2.627,3684 | 0,5 | 50.000 | 127.500.000 |
| jasa angkut TBS | 0,77 / 0,75 / 0,78 | 120,0000 / 120,0000 / 120,0000 | 0 | 0 | 0 |
| bahan kimia dan penolong PKS | 0,0003 / 0,0003 / 0,0003 | 25.000,0000 / 25.000,0000 / 25.000,0000 | 30 | 2.000 | 50.000.000 |

Harga TBS plasma = harga × (1 − 2%) ÷ (1 − 3%); pihak ketiga = harga × (1 − 4%) ÷ (1 − 5%); TBS kebun sendiri = biaya rata-rata per kg TBS kebun bulan itu (K-25). Bahan kimia: selisih pemakaian 2%. Energi: listrik 0,004/0,008/0,006 kWh per kg masuk tiga tahap @Rp1.450; solar 0,0006 l/kg masuk sterilisasi @Rp13.500 (× indeks inflasi).
Pool PKS dasar (× indeks inflasi): listrik 120 jt (tarif 150.000/jam mesin), air 60 jt (40.000), pemeliharaan mesin 250 jt (200.000), bangunan 40 jt, rumah tangga 50 jt, mutu 45 jt, asuransi 60 jt. Porsi variabel: SDM tidak langsung 20%, listrik 50%, air 50%, pemeliharaan mesin 40%, mutu 30%.

### Lapis umum
| Kelompok | Orang | Gaji pokok + tunjangan | Lembur | Dasar upah (× 1,05) |
|---|---|---|---|---|
| LANGSUNG | 440 | 3.600.000 | 10% | 3.780.000 |
| TIDAK_LANGSUNG | 40 | 3.900.000 | 5% | 4.095.000 |
| STAF_PABRIK | 35 | 9.000.000 | 0% | 9.450.000 |
| JUAL | 6 | 8.000.000 | 0% | 8.400.000 |
| UMUM | 25 | 12.000.000 | 0% | 12.600.000 |

THR dan bonus faktor 1 (THR dibayar Maret, bonus Desember). BPJS: Kesehatan 4% (batas 12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10 jt). Hari gaji belum dibayar 5, BPJS 10, akrual 5, DPO bahan 7, DPO lain 15. Imbalan kerja 60 jt/bln, pesangon Februari 80 jt. Beban umum dasar: sewa kantor 40 jt, jasa profesional 75 jt, ATK 8 jt. Promosi 10 jt. Ongkos kirim/kg: domestik 120, ekspor 250, pabrik pihak ketiga 60. Komisi ekspor 0,5%. DSO 14/30/7 hari, cadangan 0,3%/0,2%/0,5%, porsi kena PPN 1/0/1 (domestik/ekspor/pihak ketiga). PPN 11%, porsi PPN masukan 0,6. PPh 22%, koreksi 40 jt/bln, PPh 25 900 jt/bln. Kredit investasi Rp25 miliar 10% (angsuran 400 jt/bln); rekening koran Rp5 miliar 12%, plafon 20 miliar, kas minimum 8 miliar.

| Aset | Tujuan | Umur (bln) | Nilai sisa | Harga awal | Akum awal | Penyusutan Jan/Feb/Mar |
|---|---|---|---|---|---|---|
| mesin dan instalasi PKS | PABRIK | 240 | 0 | 85.000.000.000 | 34.000.000.000 | 354.166.666,67 / 354.166.666,67 / 354.166.666,67 |
| jalan jembatan dan bangunan kebun | PABRIK | 240 | 0 | 30.000.000.000 | 17.000.000.000 | 125.000.000,00 / 125.000.000,00 / 125.000.000,00 |
| boiler dan turbin baru | PABRIK | 120 | 100.000.000 | 0 | 0 | 0,00 / 20.000.000,00 / 20.000.000,00 |
| truk tangki CPO | JUAL | 96 | 240.000.000 | 2.400.000.000 | 960.000.000 | 22.500.000,00 / 22.500.000,00 / 0,00 |
| peralatan kantor | UMUM | 36 | 0 | 300.000.000 | 150.000.000 | 8.333.333,33 / 8.333.333,33 / 8.333.333,33 |

Sewa tangki: 24 × Rp150 jt di muka, 12%/thn. Nilai kini = 150.000.000 × (1 − 1,01^−24) ÷ 0,01 × 1,01 = 3.218.373.169,53; penyusutan 134.098.882,06/bln. Laba (rugi) pelepasan truk Maret = 1.300.000.000 − (2.400.000.000 − 1.005.000.000,00) = -95.000.000,00.

## 3. Kebun (E4) per bulan

### Januari (31 hari, 25 hari kerja)
| Blok | Pokok akhir (awal + masuk − mati) [POP] | Pokok-hari terisi [EKOR_HARI] | Umur [UMUR] | Kg TBS dipanen [HASIL_KG] | Jam orang [JAM_ORANG_H] |
|---|---|---|---|---|---|
| blok tanaman belum menghasilkan | 53.000,0000 + 0 − 42,4000 = **52.957,6000** | [53.000,0000 + (0 − 42,4000) × 0,5] × 31 = **1.642.342,8000** | **571** | 0,00 × 0 = 0,0000 jjg × 0 = **0,0000** | 1.642.342,80 × 0,0083017078 = **13.634,2500** |
| blok tanaman menghasilkan muda | 94.500,0000 + 0 − 28,3500 = **94.471,6500** | [94.500,0000 + (0 − 28,3500) × 0,5] × 31 = **2.929.060,5750** | **2.031** | 2.929.060,58 × 0,028 = 82.013,6961 jjg × 11 = **902.150,6571** | 2.929.060,58 × 0,0062262808 = **18.237,1537** |
| blok tanaman menghasilkan prima | 165.000,0000 + 0 − 49,5000 = **164.950,5000** | [165.000,0000 + (0 − 49,5000) × 0,5] × 31 = **5.114.232,7500** | **4.031** | 5.114.232,75 × 0,024 = 122.741,5860 jjg × 20 = **2.454.831,7200** | 5.114.232,75 × 0,0072373863 = **37.013,6779** |
| blok tanaman menghasilkan tua | 70.000,0000 + 0 − 42,0000 = **69.958,0000** | [70.000,0000 + (0 − 42,0000) × 0,5] × 31 = **2.169.349,0000** | **7.331** | 2.169.349,00 × 0,016 = 34.709,5840 jjg × 26 = **902.449,1840** | 2.169.349,00 × 0,0070564516 = **15.307,9062** |

Pokok mati = masuk × afkir + (awal + masuk × (1 − afkir)) × mortalitas. Jam orang per pokok-hari = HK/ha/thn × 7 ÷ pokok/ha ÷ 12 ÷ hari kalender.

| Hamparan | Kapasitas pokok-hari | Jam dibutuhkan | Jam tersedia (orang × 7 × hari kerja) | Jam kurang [JAM_KURANG] | Janjang rata-rata | Tarif borongan/pokok-hari |
|---|---|---|---|---|---|---|
| hamparan tanaman belum menghasilkan | 1.860.000 | 13.634,2500 | 50 × 7 × 25 = 8.750 | **4.884,2500** | 0 | 4,000000 |
| hamparan tanaman menghasilkan | 10.850.000 | 70.558,7379 | 400 × 7 × 25 = 70.000 | **558,7379** | 0,02344789 | 11,379154 |

Utilisasi rata-rata kebun [UTIL_RATA] = 11.854.985,12 ÷ 12.710.000 = **0,93272896**; faktor serap = min(1; 0,932729 ÷ 0,9) = 1.
Upah harian dan borongan kebun [E4.UPAH_VARIABEL] = (5.442,9879 × 18.000 + 1.642.342,80 × 4,000000 + 10.212.642,32 × 11,379154) × 1,05 = **231.792.102,90**.

| Bahan | Pemakaian [PAKAI_M] | Target stok | Stok awal | Pembelian | Harga | Pembelian Rp [BELI_RP] | Harga rata-rata | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| pupuk | 209.569,8247 | 135.696,6512 | 150.000,0000 | 195.266,4760 | 7.200 | **1.405.918.627,15** | 7.200,000000 | 977.015.888,95 |
| herbisida dan pestisida | 5.235,3083 | 5.170,1009 | 3.000,0000 | 7.405,4092 | 85.000 | **629.459.781,56** | 85.000,000000 | 439.458.580,31 |

| Pool kebun | Nilai (dasar) | Variabel | Tetap | Bagian mengikuti kegiatan |
|---|---|---|---|---|
| SDM tidak langsung | 140.441.028,00 | 28.088.205,60 | 112.352.822,40 | 0,00 |
| staf kebun | 272.833.470,00 | 0,00 | 272.833.470,00 | 0,00 |
| penyusutan kebun | 311.458.333,33 | 0,00 | 311.458.333,33 | 0,00 |
| listrik dan air emplasemen | 30.150.000,00 | 15.075.000,00 | 15.075.000,00 | 238.285,20 |
| pemeliharaan jalan dan jembatan | 180.900.000,00 | 0,00 | 180.900.000,00 | 0,00 |
| pengendalian hama dan sanitasi | 60.300.000,00 | 30.150.000,00 | 30.150.000,00 | 11.914.260,05 |
| rumah tangga dan keamanan kebun | 120.600.000,00 | 0,00 | 120.600.000,00 | 0,00 |
| riset agronomi dan analisa daun | 25.125.000,00 | 0,00 | 25.125.000,00 | 0,00 |
| asuransi tanaman | 40.200.000,00 | 0,00 | 40.200.000,00 | 0,00 |

Pool 1–2 = biaya SDM kelompok × 0,65; pool 3 = penyusutan PABRIK (479.166.666,67) × 0,65. Beban kapasitas menganggur kebun = 0,00. Biaya SDM LANGSUNG × 0,65 = 2.609.496.160,43 × 0,65 = 1.696.172.504,28 dibagi menurut jam orang blok.

| Blok | Pupuk + herbisida | Upah langsung [UPAH_H] | Overhead [OVH_H] | Biaya blok | Dikapitalisasi [KAPITAL] | Biaya tersedia (awal + bibit + kapital) | Beban kematian [KEMATIAN_RP] | Amortisasi (tersedia − kematian) [AMORT] | Aset bio akhir [BIO_BIAYA] |
|---|---|---|---|---|---|---|---|---|---|
| blok tanaman belum menghasilkan | 247.375.676,80 | **274.678.931,76** | **171.886.952,47** | 693.941.561,04 | **693.941.561,04** | 28.000.000.000,00 + 0,00 + 693.941.561,04 = 28.693.941.561,04 | 42,4000 × 541.395,1238 = **22.955.153,25** | × 0 × 31 ÷ 8.585 = **0,00** | **28.670.986.407,79** |
| blok tanaman menghasilkan muda | 427.264.900,65 | **367.410.154,78** | **271.131.180,51** | 1.065.806.235,95 | **0,00** | 38.500.000.000,00 + 0,00 + 0,00 = 38.500.000.000,00 | 28,3500 × 407.407,4074 = **11.550.000,00** | × 1 × 31 ÷ 7.125 = **167.458.519,30** | **38.320.991.480,70** |
| blok tanaman menghasilkan prima | 947.947.786,50 | **745.686.598,23** | **524.147.158,76** | 2.217.781.543,49 | **0,00** | 52.000.000.000,00 + 0,00 + 0,00 = 52.000.000.000,00 | 49,5000 × 315.151,5152 = **15.600.000,00** | × 1 × 31 ÷ 5.125 = **314.442.224,39** | **51.669.957.775,61** |
| blok tanaman menghasilkan tua | 331.315.575,50 | **308.396.819,50** | **226.995.084,84** | 866.707.479,84 | **0,00** | 7.200.000.000,00 + 0,00 + 0,00 = 7.200.000.000,00 | 42,0000 × 102.857,1429 = **4.320.000,00** | × 1 × 31 ÷ 1.825 = **122.227.989,04** | **7.073.452.010,96** |

Sisa hari produksi = 9.125 − umur akhir + 31. TBS jadi = Σ kg × (1 − 1%) = 4.216.837,2455 kg; biaya masuk = Σ (biaya blok TM + amortisasi) = 4.754.423.992,01.
Persediaan TBS: target = 4.216.837,2455 × 0,5 ÷ 31 = 68.013,5040; susut = 80.000,0000 × 1% = 800,0000; volume jual [JUAL_P] = 80.000,0000 + 4.216.837,2455 − 68.013,5040 − 800,0000 = **4.228.023,7415** kg.
Biaya rata-rata per kg TBS [HPP_KG] = (92.000.000,00 + 4.754.423.992,01) ÷ (80.000,0000 + 4.216.837,2455) = **1.127,904948**. Beban pokok TBS = 4.768.808.900,37; susut = 902.323,96; saldo akhir [SALDO_HASIL] = **76.712.767,68**.
Kanal: PKS sendiri 3.887.321,1790 kg × 1.127,904948 = 4.384.528.794,18 (penjualan internal [PDPT_INTERNAL]); pihak ketiga 340.702,5625 kg × 2.620 = 892.640.713,72.
Beban pokok kebun [E4.IF_HPP] = 4.768.808.900,37 + 0,00 + 54.425.153,25 + 902.323,96 = **4.824.136.377,58**.

### Februari (28 hari, 23 hari kerja)
| Blok | Pokok akhir (awal + masuk − mati) [POP] | Pokok-hari terisi [EKOR_HARI] | Umur [UMUR] | Kg TBS dipanen [HASIL_KG] | Jam orang [JAM_ORANG_H] |
|---|---|---|---|---|---|
| blok tanaman belum menghasilkan | 52.957,6000 + 6.800 − 251,6429 = **59.505,9571** | [52.957,6000 + (6.800 − 251,6429) × 0,5] × 28 = **1.574.489,7997** | **379** | 0,00 × 0 = 0,0000 jjg × 0 = **0,0000** | 1.574.489,80 × 0,0091911765 = **14.471,4136** |
| blok tanaman menghasilkan muda | 94.471,6500 + 0 − 28,3415 = **94.443,3085** | [94.471,6500 + (0 − 28,3415) × 0,5] × 28 = **2.644.809,4191** | **2.059** | 2.644.809,42 × 0,024 = 63.475,4261 jjg × 11 = **698.229,6866** | 2.644.809,42 × 0,0068933824 = **18.231,6826** |
| blok tanaman menghasilkan prima | 164.950,5000 + 0 − 49,4851 = **164.901,0149** | [164.950,5000 + (0 − 49,4851) × 0,5] × 28 = **4.617.921,2079** | **4.059** | 4.617.921,21 × 0,02 = 92.358,4242 jjg × 20 = **1.847.168,4832** | 4.617.921,21 × 0,0080128205 = **37.002,5738** |
| blok tanaman menghasilkan tua | 69.958,0000 + 0 − 41,9748 = **69.916,0252** | [69.958,0000 + (0 − 41,9748) × 0,5] × 28 = **1.958.236,3528** | **7.359** | 1.958.236,35 × 0,013 = 25.457,0726 jjg × 26 = **661.883,8872** | 1.958.236,35 × 0,0078125 = **15.298,7215** |

Pokok mati = masuk × afkir + (awal + masuk × (1 − afkir)) × mortalitas. Jam orang per pokok-hari = HK/ha/thn × 7 ÷ pokok/ha ÷ 12 ÷ hari kalender.

| Hamparan | Kapasitas pokok-hari | Jam dibutuhkan | Jam tersedia (orang × 7 × hari kerja) | Jam kurang [JAM_KURANG] | Janjang rata-rata | Tarif borongan/pokok-hari |
|---|---|---|---|---|---|---|
| hamparan tanaman belum menghasilkan | 1.680.000 | 14.471,4136 | 50 × 7 × 23 = 8.050 | **6.421,4136** | 0 | 4,000000 |
| hamparan tanaman menghasilkan | 9.800.000 | 70.532,9779 | 400 × 7 × 23 = 64.400 | **6.132,9779** | 0,01966073 | 9,864291 |

Utilisasi rata-rata kebun [UTIL_RATA] = 10.795.456,78 ÷ 11.480.000 = **0,9403708**; faktor serap = min(1; 0,940371 ÷ 0,9) = 1.
Upah harian dan borongan kebun [E4.UPAH_VARIABEL] = (12.554,3915 × 18.000 + 1.574.489,80 × 4,000000 + 9.220.966,98 × 9,864291) × 1,05 = **339.397.074,06**.

| Bahan | Pemakaian [PAKAI_M] | Target stok | Stok awal | Pembelian | Harga | Pembelian Rp [BELI_RP] | Harga rata-rata | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| pupuk | 210.329,8094 | 150.777,9698 | 135.696,6512 | 225.411,1280 | 7.200 | **1.622.960.121,78** | 7.200,000000 | 1.085.601.382,85 |
| herbisida dan pestisida | 5.342,4376 | 5.838,7295 | 5.170,1009 | 6.011,0662 | 85.000 | **510.940.624,25** | 85.000,000000 | 496.292.004,91 |

| Pool kebun | Nilai (dasar) | Variabel | Tetap | Bagian mengikuti kegiatan |
|---|---|---|---|---|
| SDM tidak langsung | 140.441.028,00 | 28.088.205,60 | 112.352.822,40 | 0,00 |
| staf kebun | 272.833.470,00 | 0,00 | 272.833.470,00 | 0,00 |
| penyusutan kebun | 411.622.606,67 | 0,00 | 411.622.606,67 | 0,00 |
| listrik dan air emplasemen | 30.300.750,00 | 15.150.375,00 | 15.150.375,00 | 218.073,62 |
| pemeliharaan jalan dan jembatan | 181.804.500,00 | 0,00 | 181.804.500,00 | 0,00 |
| pengendalian hama dan sanitasi | 60.601.500,00 | 30.300.750,00 | 30.300.750,00 | 10.903.681,23 |
| rumah tangga dan keamanan kebun | 121.203.000,00 | 0,00 | 121.203.000,00 | 0,00 |
| riset agronomi dan analisa daun | 25.250.625,00 | 0,00 | 25.250.625,00 | 0,00 |
| asuransi tanaman | 40.401.000,00 | 0,00 | 40.401.000,00 | 0,00 |

Pool 1–2 = biaya SDM kelompok × 0,65; pool 3 = penyusutan PABRIK (633.265.548,73) × 0,65. Beban kapasitas menganggur kebun = 0,00. Biaya SDM LANGSUNG × 0,65 = 2.695.825.171,10 × 0,65 = 1.752.286.361,21 dibagi menurut jam orang blok.

| Blok | Pupuk + herbisida | Upah langsung [UPAH_H] | Overhead [OVH_H] | Biaya blok | Dikapitalisasi [KAPITAL] | Biaya tersedia (awal + bibit + kapital) | Beban kematian [KEMATIAN_RP] | Amortisasi (tersedia − kematian) [AMORT] | Aset bio akhir [BIO_BIAYA] |
|---|---|---|---|---|---|---|---|---|---|
| blok tanaman belum menghasilkan | 262.564.918,02 | **298.314.713,42** | **199.318.263,98** | 760.197.895,42 | **760.197.895,42** | 28.670.986.407,79 + 306.000.000,00 + 760.197.895,42 = 29.737.184.303,21 | 251,6429 × 497.630,1643 = **125.225.087,71** | × 0 × 28 ÷ 8.774 = **0,00** | **29.611.959.215,50** |
| blok tanaman menghasilkan muda | 427.136.721,18 | **375.829.156,24** | **291.220.945,43** | 1.094.186.822,84 | **0,00** | 38.320.991.480,70 + 0,00 + 0,00 = 38.320.991.480,70 | 28,3415 × 405.634,8278 = **11.496.297,44** | × 1 × 28 ÷ 7.094 = **151.207.480,28** | **38.158.287.702,97** |
| blok tanaman menghasilkan prima | 947.663.402,16 | **762.773.596,17** | **561.062.266,30** | 2.271.499.264,63 | **0,00** | 51.669.957.775,61 + 0,00 + 0,00 = 51.669.957.775,61 | 49,4851 × 313.245,2328 = **15.500.987,33** | × 1 × 28 ÷ 5.094 = **283.927.128,01** | **51.370.529.660,27** |
| blok tanaman menghasilkan tua | 331.116.786,15 | **315.368.895,39** | **243.978.758,83** | 890.464.440,37 | **0,00** | 7.073.452.010,96 + 0,00 + 0,00 = 7.073.452.010,96 | 41,9748 × 101.109,9804 = **4.244.071,21** | × 1 × 28 ÷ 1.794 = **110.333.234,29** | **6.958.874.705,46** |

Sisa hari produksi = 9.125 − umur akhir + 28. TBS jadi = Σ kg × (1 − 1%) = 3.175.209,2365 kg; biaya masuk = Σ (biaya blok TM + amortisasi) = 4.801.618.370,43.
Persediaan TBS: target = 3.175.209,2365 × 0,5 ÷ 28 = 56.700,1649; susut = 68.013,5040 × 1% = 680,1350; volume jual [JUAL_P] = 68.013,5040 + 3.175.209,2365 − 56.700,1649 − 680,1350 = **3.185.842,4405** kg.
Biaya rata-rata per kg TBS [HPP_KG] = (76.712.767,68 + 4.801.618.370,43) ÷ (68.013,5040 + 3.175.209,2365) = **1.504,161610**. Beban pokok TBS = 4.792.021.893,73; susut = 1.023.033,02; saldo akhir [SALDO_HASIL] = **85.286.211,37**.
Kanal: PKS sendiri 3.033.251,1234 kg × 1.504,161610 = 4.562.499.892,70 (penjualan internal [PDPT_INTERNAL]); pihak ketiga 152.591,3170 kg × 2.580 = 393.685.597,88.
Beban pokok kebun [E4.IF_HPP] = 4.792.021.893,73 + 0,00 + 156.466.443,69 + 1.023.033,02 = **4.949.511.370,43**.

### Maret (31 hari, 26 hari kerja)
| Blok | Pokok akhir (awal + masuk − mati) [POP] | Pokok-hari terisi [EKOR_HARI] | Umur [UMUR] | Kg TBS dipanen [HASIL_KG] | Jam orang [JAM_ORANG_H] |
|---|---|---|---|---|---|
| blok tanaman belum menghasilkan | 59.505,9571 + 0 − 47,6048 = **59.458,3524** | [59.505,9571 + (0 − 47,6048) × 0,5] × 31 = **1.843.946,7969** | **410** | 0,00 × 0 = 0,0000 jjg × 0 = **0,0000** | 1.843.946,80 × 0,0083017078 = **15.307,9075** |
| blok tanaman menghasilkan muda | 94.443,3085 + 0 − 28,3330 = **94.414,9755** | [94.443,3085 + (0 − 28,3330) × 0,5] × 31 = **2.927.303,4023** | **2.090** | 2.927.303,40 × 0,03 = 87.819,1021 jjg × 11 = **966.010,1227** | 2.927.303,40 × 0,0062262808 = **18.226,2131** |
| blok tanaman menghasilkan prima | 164.901,0149 + 0 − 49,4703 = **164.851,5445** | [164.901,0149 + (0 − 49,4703) × 0,5] × 31 = **5.111.164,6706** | **4.090** | 5.111.164,67 × 0,026 = 132.890,2814 jjg × 20 = **2.657.805,6287** | 5.111.164,67 × 0,0072373863 = **36.991,4730** |
| blok tanaman menghasilkan tua | 69.916,0252 + 0 − 41,9496 = **69.874,0756** | [69.916,0252 + (0 − 41,9496) × 0,5] × 31 = **2.166.746,5622** | **7.390** | 2.166.746,56 × 0,017 = 36.834,6916 jjg × 26 = **957.701,9805** | 2.166.746,56 × 0,0070564516 = **15.289,5423** |

Pokok mati = masuk × afkir + (awal + masuk × (1 − afkir)) × mortalitas. Jam orang per pokok-hari = HK/ha/thn × 7 ÷ pokok/ha ÷ 12 ÷ hari kalender.

| Hamparan | Kapasitas pokok-hari | Jam dibutuhkan | Jam tersedia (orang × 7 × hari kerja) | Jam kurang [JAM_KURANG] | Janjang rata-rata | Tarif borongan/pokok-hari |
|---|---|---|---|---|---|---|
| hamparan tanaman belum menghasilkan | 1.860.000 | 15.307,9075 | 50 × 7 × 26 = 9.100 | **6.207,9075** | 0 | 4,000000 |
| hamparan tanaman menghasilkan | 10.850.000 | 70.507,2284 | 400 × 7 × 26 = 72.800 | **0,0000** | 0,02523652 | 12,094607 |

Utilisasi rata-rata kebun [UTIL_RATA] = 12.049.161,43 ÷ 12.710.000 = **0,94800641**; faktor serap = min(1; 0,948006 ÷ 0,9) = 1.
Upah harian dan borongan kebun [E4.UPAH_VARIABEL] = (6.207,9075 × 18.000 + 1.843.946,80 × 4,000000 + 10.205.214,64 × 12,094607) × 1,05 = **254.673.489,97**.

| Bahan | Pemakaian [PAKAI_M] | Target stok | Stok awal | Pembelian | Harga | Pembelian Rp [BELI_RP] | Harga rata-rata | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| pupuk | 211.089,1578 | 136.186,5534 | 150.777,9698 | 196.497,7413 | 7.500 | **1.473.733.060,06** | 7.369,747899 | 1.003.660.565,85 |
| herbisida dan pestisida | 5.449,4808 | 5.273,6911 | 5.838,7295 | 4.884,4425 | 85.000 | **415.177.612,71** | 85.000,000000 | 448.263.746,37 |

| Pool kebun | Nilai (dasar) | Variabel | Tetap | Bagian mengikuti kegiatan |
|---|---|---|---|---|
| SDM tidak langsung | 140.441.028,00 | 28.088.205,60 | 112.352.822,40 | 0,00 |
| staf kebun | 272.833.470,00 | 0,00 | 272.833.470,00 | 0,00 |
| penyusutan kebun | 411.622.606,67 | 0,00 | 411.622.606,67 | 0,00 |
| listrik dan air emplasemen | 30.452.253,75 | 15.226.126,88 | 15.226.126,88 | 244.616,08 |
| pemeliharaan jalan dan jembatan | 182.713.522,50 | 0,00 | 182.713.522,50 | 0,00 |
| pengendalian hama dan sanitasi | 60.904.507,50 | 30.452.253,75 | 30.452.253,75 | 12.230.804,05 |
| rumah tangga dan keamanan kebun | 121.809.015,00 | 0,00 | 121.809.015,00 | 0,00 |
| riset agronomi dan analisa daun | 25.376.878,12 | 0,00 | 25.376.878,12 | 0,00 |
| asuransi tanaman | 40.603.005,00 | 0,00 | 40.603.005,00 | 0,00 |

Pool 1–2 = biaya SDM kelompok × 0,65; pool 3 = penyusutan PABRIK (633.265.548,73) × 0,65. Beban kapasitas menganggur kebun = 0,00. Biaya SDM LANGSUNG × 0,65 = 2.642.819.110,65 × 0,65 = 1.717.832.421,93 dibagi menurut jam orang blok.

| Blok | Pupuk + herbisida | Upah langsung [UPAH_H] | Overhead [OVH_H] | Biaya blok | Dikapitalisasi [KAPITAL] | Biaya tersedia (awal + bibit + kapital) | Beban kematian [KEMATIAN_RP] | Amortisasi (tersedia − kematian) [AMORT] | Aset bio akhir [BIO_BIAYA] |
|---|---|---|---|---|---|---|---|---|---|
| blok tanaman belum menghasilkan | 280.316.735,41 | **306.431.021,87** | **205.242.082,51** | 791.989.839,79 | **791.989.839,79** | 29.611.959.215,50 + 0,00 + 791.989.839,79 = 30.403.949.055,29 | 47,6048 × 510.939,5853 = **24.323.159,24** | × 0 × 31 ÷ 8.746 = **0,00** | **30.379.625.896,04** |
| blok tanaman menghasilkan muda | 435.183.445,89 | **364.849.154,44** | **290.491.747,23** | 1.090.524.347,55 | **0,00** | 38.158.287.702,97 + 0,00 + 0,00 = 38.158.287.702,97 | 28,3330 × 404.033,7882 = **11.447.486,31** | × 1 × 31 ÷ 7.066 = **167.358.059,26** | **37.979.482.157,41** |
| blok tanaman menghasilkan prima | 966.410.536,57 | **740.488.855,03** | **559.966.529,74** | 2.266.865.921,34 | **0,00** | 51.370.529.660,27 + 0,00 + 0,00 = 51.370.529.660,27 | 49,4703 × 311.523,4294 = **15.411.158,90** | × 1 × 31 ÷ 5.066 = **314.253.587,36** | **51.040.864.914,02** |
| blok tanaman menghasilkan tua | 336.969.030,45 | **306.063.390,59** | **243.531.347,20** | 886.563.768,23 | **0,00** | 6.958.874.705,46 + 0,00 + 0,00 = 6.958.874.705,46 | 41,9496 × 99.531,8982 = **4.175.324,82** | × 1 × 31 ÷ 1.766 = **122.081.359,46** | **6.832.618.021,18** |

Sisa hari produksi = 9.125 − umur akhir + 31. TBS jadi = Σ kg × (1 − 1%) = 4.535.702,5546 kg; biaya masuk = Σ (biaya blok TM + amortisasi) = 4.847.647.043,19.
Persediaan TBS: target = 4.535.702,5546 × 0,5 ÷ 31 = 73.156,4928; susut = 56.700,1649 × 1% = 567,0016; volume jual [JUAL_P] = 56.700,1649 + 4.535.702,5546 − 73.156,4928 − 567,0016 = **4.518.679,2251** kg.
Biaya rata-rata per kg TBS [HPP_KG] = (85.286.211,37 + 4.847.647.043,19) ÷ (56.700,1649 + 4.535.702,5546) = **1.074,150843**. Beban pokok TBS = 4.853.743.100,80; susut = 609.045,30; saldo akhir [SALDO_HASIL] = **78.581.108,46**.
Kanal: PKS sendiri 4.445.842,4428 kg × 1.074,150843 = 4.775.505.409,63 (penjualan internal [PDPT_INTERNAL]); pihak ketiga 72.836,7823 kg × 2.680 = 195.202.576,63.
Beban pokok kebun [E4.IF_HPP] = 4.853.743.100,80 + 0,00 + 55.357.129,28 + 609.045,30 = **4.909.709.275,38**.

## 4. PKS (E3) per bulan

### Januari
Produksi CPO [VOL_PROD] = jual 1.900.000 + target 770.000 × 12 ÷ 31 = 298.064,5161 + susut tangki 600.000,0000 × 0,1% = 600,0000 − stok awal 600.000,0000 = **1.598.664,5161** kg; stok akhir 298.064,5161.
TBS diolah [INPUT_UNIT] = 1.598.664,5161 ÷ (0,772 × 0,40 × 0,68) = **7.613.268,2306** kg.
| Tahap | Kg masuk | Kg keluar | Jam mesin | Jam tersedia | Utilisasi | Jam orang |
|---|---|---|---|---|---|---|
| sterilisasi dan perontokan | 7.613.268,2306 | 5.177.022,3968 | 253,7756 | 322,00 | 0,788123 | 3.045,3073 |
| pengepresan dan pemisahan inti | 5.177.022,3968 | 2.070.808,9587 | 235,3192 | 322,00 | 0,73080496 | 3.106,2134 |
| klarifikasi dan pemurnian minyak | 2.070.808,9587 | 1.598.664,5161 | 207,0809 | 332,50 | 0,62279969 | 2.484,9708 |

Utilisasi penentu [UTIL_PENENTU] = **0,788123** (sterilisasi dan perontokan); faktor serap [FAKTOR_SERAP] = min(1; 0,788123 ÷ 0,75) = **1**.
Upah harian dan borongan PKS [E3.UPAH_VARIABEL] = (3.106,2134 × 18.000 + 1.598.664,5161 × 25) × 1,05 = **100.672.377,53**.

| Produk ikutan | Terbentuk [VOL_IKUTAN] | Nilai masuk (× NRV) | Target stok | Terjual | Pendapatan [PDPT_IKUTAN] | Rata-rata/kg | Beban pokok | Saldo akhir [SALDO_IKUTAN] |
|---|---|---|---|---|---|---|---|---|
| tandan kosong | 1.674.919,0107 | 46.897.732,30 | 213.055,4762 | 1.761.863,5345 | 70.474.541,38 | 28,000000 | 49.332.178,97 | 5.965.553,33 |
| inti sawit | 383.099,6574 | 2.898.532.007,60 | 97.463,1960 | 405.636,4613 | 3.163.964.398,40 | 7.502,553326 | 3.043.309.182,08 | 731.222.825,52 |
| cangkang | 455.577,9709 | 476.078.979,61 | 115.902,1791 | 539.675,7919 | 593.643.371,04 | 1.031,271656 | 556.552.347,49 | 119.526.632,12 |

Kredit produk ikutan [KREDIT_IKUTAN] = **3.421.508.719,51**; beban olah dan jual = 145.743.462,92.

| Bahan | Pemakaian [PAKAI_M] | Harga [HARGA_BAHAN] | Target stok | Pembelian kg | Pembelian Rp [BELI_RP] | Harga rata-rata | Nilai dipakai | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| TBS kebun sendiri | 3.958.899,4799 | 1.127,904948 | 48.421,6991 | 3.887.321,1790 | 4.384.528.794,18 | 1.128,566589 | 4.467.881.682,34 | 54.647.111,83 |
| TBS plasma | 1.903.317,0576 | 2.626,804124 | 24.210,8496 | 1.867.527,9072 | 4.905.630.007,82 | 2.626,903605 | 4.999.830.439,80 | 63.599.568,01 |
| TBS pihak ketiga | 1.751.051,6930 | 2.576,842105 | 24.210,8496 | 1.725.262,5426 | 4.445.729.162,41 | 2.576,086101 | 4.510.859.929,33 | 62.369.233,08 |
| jasa angkut TBS | 5.862.216,5375 | 120,000000 | 0,0000 | 5.862.216,5375 | 703.465.984,51 | 120,000000 | 703.465.984,51 | 0,00 |
| bahan kimia dan penolong PKS | 2.329,6601 | 25.000,000000 | 1.778,0448 | 2.107,7049 | 52.692.621,77 | 25.000,000000 | 58.241.501,96 | 44.451.119,81 |

| Pool PKS | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 75.622.092,00 | 15.124.418,40 | 60.497.673,60 | 60.497.673,60 | 0,00 |
| staf PKS | 146.910.330,00 | 0,00 | 146.910.330,00 | 146.910.330,00 | 0,00 |
| penyusutan PKS | 167.708.333,33 | 0,00 | 167.708.333,33 | 167.708.333,33 | 0,00 |
| listrik PKS | 120.600.000,00 | 60.300.000,00 | 60.300.000,00 | 60.300.000,00 | 104.948.486,55 |
| air dan utilitas | 60.300.000,00 | 30.150.000,00 | 30.150.000,00 | 30.150.000,00 | 27.986.263,08 |
| pemeliharaan mesin | 251.250.000,00 | 100.500.000,00 | 150.750.000,00 | 150.750.000,00 | 139.931.315,40 |
| pemeliharaan bangunan | 40.200.000,00 | 0,00 | 40.200.000,00 | 40.200.000,00 | 0,00 |
| rumah tangga PKS | 50.250.000,00 | 0,00 | 50.250.000,00 | 50.250.000,00 | 0,00 |
| mutu dan laboratorium | 45.225.000,00 | 13.567.500,00 | 31.657.500,00 | 31.657.500,00 | 0,00 |
| asuransi PKS | 60.300.000,00 | 0,00 | 60.300.000,00 | 60.300.000,00 | 0,00 |

Overhead CPO [OVH_PRODUK] = Σ (variabel + tetap terserap) 1.018.365.755,33 + bagian mengikuti kegiatan 272.866.065,04 = **1.291.231.820,37**. Beban kapasitas menganggur [E3.IDLE] = Σ tetap × (1 − 1) = **0,00**.
Energi = 184.813.395,78; upah langsung = SDM LANGSUNG × 0,35 = 913.323.656,15; bahan = 14.740.279.537,95.
Biaya produksi [BIAYA_PROD] = 14.740.279.537,95 + 913.323.656,15 + 184.813.395,78 + 1.291.231.820,37 − 3.421.508.719,51 = **13.708.139.690,73**. WIP akhir = × 0,5 ÷ 31 = 221.099.027,27; biaya selesai = 13.677.040.663,46.
Biaya per kg [HPP_UNIT] = (4.560.000.000,00 + 13.677.040.663,46) ÷ (600.000,0000 + 1.598.664,5161) = **8.294,599076**; beban pokok CPO = 15.759.738.244,00; susut tangki = 4.976.759,45; saldo jadi akhir = 2.472.325.660,01.
Beban pokok PKS [E3.IF_HPP] = 15.759.738.244,00 + 0,00 + 4.976.759,45 + 3.649.193.708,54 = **19.413.908.711,99**.

### Februari
Produksi CPO [VOL_PROD] = jual 770.000 + target 1.840.000 × 12 ÷ 28 = 788.571,4286 + susut tangki 298.064,5161 × 0,1% = 298,0645 − stok awal 298.064,5161 = **1.260.804,9770** kg; stok akhir 788.571,4286.
TBS diolah [INPUT_UNIT] = 1.260.804,9770 ÷ (0,772 × 0,40 × 0,68) = **6.004.290,6934** kg.
| Tahap | Kg masuk | Kg keluar | Jam mesin | Jam tersedia | Utilisasi | Jam orang |
|---|---|---|---|---|---|---|
| sterilisasi dan perontokan | 6.004.290,6934 | 4.082.917,6715 | 200,1430 | 296,24 | 0,67561106 | 2.401,7163 |
| pengepresan dan pemisahan inti | 4.082.917,6715 | 1.633.167,0686 | 185,5872 | 296,24 | 0,62647571 | 2.449,7506 |
| klarifikasi dan pemurnian minyak | 1.633.167,0686 | 1.260.804,9770 | 163,3167 | 305,90 | 0,5338892 | 1.959,8005 |

Utilisasi penentu [UTIL_PENENTU] = **0,67561106** (sterilisasi dan perontokan); faktor serap [FAKTOR_SERAP] = min(1; 0,67561106 ÷ 0,75) = **0,90081475**.
Upah harian dan borongan PKS [E3.UPAH_VARIABEL] = (2.449,7506 × 18.000 + 1.260.804,9770 × 25) × 1,05 = **79.396.417,04**.

| Produk ikutan | Terbentuk [VOL_IKUTAN] | Nilai masuk (× NRV) | Target stok | Terjual | Pendapatan [PDPT_IKUTAN] | Rata-rata/kg | Beban pokok | Saldo akhir [SALDO_IKUTAN] |
|---|---|---|---|---|---|---|---|---|
| tandan kosong | 1.320.943,9525 | 36.986.430,67 | 330.114,0509 | 1.203.885,3779 | 48.155.415,11 | 28,000000 | 33.708.790,58 | 9.243.193,42 |
| inti sawit | 302.135,9077 | 2.285.960.277,59 | 151.012,1731 | 248.586,9306 | 1.938.978.058,87 | 7.550,525201 | 1.876.961.884,43 | 1.140.221.218,68 |
| cangkang | 359.296,7551 | 375.465.109,07 | 179.582,0437 | 295.616,8905 | 325.178.579,52 | 1.041,651623 | 307.929.813,86 | 187.061.927,33 |

Kredit produk ikutan [KREDIT_IKUTAN] = **2.698.411.817,33**; beban olah dan jual = 88.874.895,28.

| Bahan | Pemakaian [PAKAI_M] | Harga [HARGA_BAHAN] | Target stok | Pembelian kg | Pembelian Rp [BELI_RP] | Harga rata-rata | Nilai dipakai | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| TBS kebun sendiri | 3.002.145,3467 | 1.504,161610 | 79.527,4759 | 3.033.251,1234 | 4.562.499.892,70 | 1.498,259962 | 4.497.994.171,56 | 119.152.832,97 |
| TBS plasma | 1.501.072,6733 | 2.586,391753 | 37.512,9603 | 1.514.374,7841 | 3.916.766.451,91 | 2.587,029238 | 3.883.318.894,74 | 97.047.125,18 |
| TBS pihak ketiga | 1.501.072,6733 | 2.546,526316 | 33.011,4051 | 1.509.873,2289 | 3.844.931.910,81 | 2.546,992827 | 3.823.221.331,92 | 84.079.811,97 |
| jasa angkut TBS | 4.503.218,0200 | 120,000000 | 0,0000 | 4.503.218,0200 | 540.386.162,40 | 120,000000 | 540.386.162,40 | 0,00 |
| bahan kimia dan penolong PKS | 1.837,3130 | 25.000,000000 | 2.754,9518 | 2.814,2200 | 70.355.499,16 | 25.000,000000 | 45.932.823,80 | 68.873.795,16 |

| Pool PKS | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 75.622.092,00 | 15.124.418,40 | 60.497.673,60 | 54.497.196,71 | 0,00 |
| staf PKS | 146.910.330,00 | 0,00 | 146.910.330,00 | 132.338.992,16 | 0,00 |
| penyusutan PKS | 221.642.942,06 | 0,00 | 221.642.942,06 | 199.659.231,39 | 0,00 |
| listrik PKS | 121.203.000,00 | 60.601.500,00 | 60.601.500,00 | 54.590.725,06 | 83.182.663,22 |
| air dan utilitas | 60.601.500,00 | 30.300.750,00 | 30.300.750,00 | 27.295.362,53 | 22.182.043,52 |
| pemeliharaan mesin | 252.506.250,00 | 101.002.500,00 | 151.503.750,00 | 136.476.812,65 | 110.910.217,62 |
| pemeliharaan bangunan | 40.401.000,00 | 0,00 | 40.401.000,00 | 36.393.816,71 | 0,00 |
| rumah tangga PKS | 50.501.250,00 | 0,00 | 50.501.250,00 | 45.492.270,88 | 0,00 |
| mutu dan laboratorium | 45.451.125,00 | 13.635.337,50 | 31.815.787,50 | 28.660.130,66 | 0,00 |
| asuransi PKS | 60.601.500,00 | 0,00 | 60.601.500,00 | 54.590.725,06 | 0,00 |

Overhead CPO [OVH_PRODUK] = Σ (variabel + tetap terserap) 990.659.769,71 + bagian mengikuti kegiatan 216.274.924,36 = **1.206.934.694,07**. Beban kapasitas menganggur [E3.IDLE] = Σ tetap × (1 − 0,90081475) = **84.781.219,34**.
Energi = 146.483.965,27; upah langsung = SDM LANGSUNG × 0,35 = 943.538.809,88; bahan = 12.790.853.384,42.
Biaya produksi [BIAYA_PROD] = 12.790.853.384,42 + 943.538.809,88 + 146.483.965,27 + 1.206.934.694,07 − 2.698.411.817,33 = **12.389.399.036,32**. WIP akhir = × 0,5 ÷ 28 = 221.239.268,51; biaya selesai = 12.389.258.795,08.
Biaya per kg [HPP_UNIT] = (2.472.325.660,01 + 12.389.258.795,08) ÷ (298.064,5161 + 1.260.804,9770) = **9.533,565524**; beban pokok CPO = 7.340.845.453,17; susut tangki = 2.841.617,59; saldo jadi akhir = 7.517.897.384,32.
Beban pokok PKS [E3.IF_HPP] = 7.340.845.453,17 + 84.781.219,34 + 2.841.617,59 + 2.218.600.488,87 = **9.647.068.778,98**.

### Maret
Produksi CPO [VOL_PROD] = jual 1.840.000 + target 1.840.000 × 12 ÷ 31 = 712.258,0645 + susut tangki 788.571,4286 × 0,1% = 788,5714 − stok awal 788.571,4286 = **1.764.475,2074** kg; stok akhir 712.258,0645.
TBS diolah [INPUT_UNIT] = 1.764.475,2074 ÷ (0,772 × 0,40 × 0,68) = **8.402.903,1134** kg.
| Tahap | Kg masuk | Kg keluar | Jam mesin | Jam tersedia | Utilisasi | Jam orang |
|---|---|---|---|---|---|---|
| sterilisasi dan perontokan | 8.402.903,1134 | 5.713.974,1171 | 280,0968 | 334,88 | 0,83640936 | 3.361,1612 |
| pengepresan dan pemisahan inti | 5.713.974,1171 | 2.285.589,6469 | 259,7261 | 334,88 | 0,77557959 | 3.428,3845 |
| klarifikasi dan pemurnian minyak | 2.285.589,6469 | 1.764.475,2074 | 228,5590 | 345,80 | 0,6609571 | 2.742,7076 |

Utilisasi penentu [UTIL_PENENTU] = **0,83640936** (sterilisasi dan perontokan); faktor serap [FAKTOR_SERAP] = min(1; 0,83640936 ÷ 0,75) = **1**.
Upah harian dan borongan PKS [E3.UPAH_VARIABEL] = (3.428,3845 × 18.000 + 1.764.475,2074 × 25) × 1,05 = **111.113.940,68**.

| Produk ikutan | Terbentuk [VOL_IKUTAN] | Nilai masuk (× NRV) | Target stok | Terjual | Pendapatan [PDPT_IKUTAN] | Rata-rata/kg | Beban pokok | Saldo akhir [SALDO_IKUTAN] |
|---|---|---|---|---|---|---|---|---|
| tandan kosong | 1.848.638,6850 | 51.761.883,18 | 298.167,5298 | 1.880.585,2060 | 75.223.408,24 | 28,000000 | 52.656.385,77 | 8.348.690,84 |
| inti sawit | 422.834,0847 | 3.199.162.684,60 | 136.398,0918 | 437.448,1659 | 3.412.095.694,30 | 7.561,927685 | 3.307.951.396,56 | 1.031.432.506,72 |
| cangkang | 502.829,7223 | 525.457.059,81 | 162.203,1362 | 520.208,6298 | 572.229.492,74 | 1.044,118848 | 543.159.635,36 | 169.359.351,78 |

Kredit produk ikutan [KREDIT_IKUTAN] = **3.776.381.627,59**; beban olah dan jual = 153.541.367,94.

| Bahan | Pemakaian [PAKAI_M] | Harga [HARGA_BAHAN] | Target stok | Pembelian kg | Pembelian Rp [BELI_RP] | Harga rata-rata | Nilai dipakai | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| TBS kebun sendiri | 4.453.538,6501 | 1.074,150843 | 71.831,2686 | 4.445.842,4428 | 4.775.505.409,63 | 1.081,604008 | 4.816.965.254,63 | 77.692.987,98 |
| TBS plasma | 2.100.725,7784 | 2.677,319588 | 33.882,6738 | 2.097.095,4919 | 5.614.594.837,53 | 2.675,732852 | 5.620.980.979,18 | 90.660.983,54 |
| TBS pihak ketiga | 1.848.638,6850 | 2.627,368421 | 29.816,7530 | 1.845.444,0329 | 4.848.661.374,74 | 2.625,955925 | 4.854.443.707,55 | 78.297.479,15 |
| jasa angkut TBS | 6.554.264,4285 | 120,000000 | 0,0000 | 6.554.264,4285 | 786.511.731,42 | 120,000000 | 786.511.731,42 | 0,00 |
| bahan kimia dan penolong PKS | 2.571,2884 | 25.000,000000 | 2.488,3436 | 2.304,6801 | 57.617.002,83 | 25.000,000000 | 64.282.208,82 | 62.208.589,18 |

| Pool PKS | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 75.622.092,00 | 15.124.418,40 | 60.497.673,60 | 60.497.673,60 | 0,00 |
| staf PKS | 146.910.330,00 | 0,00 | 146.910.330,00 | 146.910.330,00 | 0,00 |
| penyusutan PKS | 221.642.942,06 | 0,00 | 221.642.942,06 | 221.642.942,06 | 0,00 |
| listrik PKS | 121.809.015,00 | 60.904.507,50 | 60.904.507,50 | 60.904.507,50 | 116.994.791,71 |
| air dan utilitas | 60.904.507,50 | 30.452.253,75 | 30.452.253,75 | 30.452.253,75 | 31.198.611,12 |
| pemeliharaan mesin | 253.768.781,25 | 101.507.512,50 | 152.261.268,75 | 152.261.268,75 | 155.993.055,61 |
| pemeliharaan bangunan | 40.603.005,00 | 0,00 | 40.603.005,00 | 40.603.005,00 | 0,00 |
| rumah tangga PKS | 50.753.756,25 | 0,00 | 50.753.756,25 | 50.753.756,25 | 0,00 |
| mutu dan laboratorium | 45.678.380,62 | 13.703.514,19 | 31.974.866,44 | 31.974.866,44 | 0,00 |
| asuransi PKS | 60.904.507,50 | 0,00 | 60.904.507,50 | 60.904.507,50 | 0,00 |

Overhead CPO [OVH_PRODUK] = Σ (variabel + tetap terserap) 1.078.597.317,18 + bagian mengikuti kegiatan 304.186.458,44 = **1.382.783.775,62**. Beban kapasitas menganggur [E3.IDLE] = Σ tetap × (1 − 1) = **0,00**.
Energi = 206.026.837,11; upah langsung = SDM LANGSUNG × 0,35 = 924.986.688,73; bahan = 16.143.183.881,60.
Biaya produksi [BIAYA_PROD] = 16.143.183.881,60 + 924.986.688,73 + 206.026.837,11 + 1.382.783.775,62 − 3.776.381.627,59 = **14.880.599.555,46**. WIP akhir = × 0,5 ÷ 31 = 240.009.670,25; biaya selesai = 14.861.829.153,72.
Biaya per kg [HPP_UNIT] = (7.517.897.384,32 + 14.861.829.153,72) ÷ (788.571,4286 + 1.764.475,2074) = **8.765,890220**; beban pokok CPO = 16.129.238.005,38; susut tangki = 6.912.530,57; saldo jadi akhir = 6.243.576.002,08.
Beban pokok PKS [E3.IF_HPP] = 16.129.238.005,38 + 0,00 + 6.912.530,57 + 3.903.767.417,69 = **20.039.917.953,65**.

## 5. SDM per bulan (K-50..K-58)

### Januari
| Kelompok | Gaji | Upah harian dan borongan | THR | Bonus | BPJS | Jumlah biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 1.829.520.000,00 | 332.464.480,43 | 138.600.000,00 | 138.600.000,00 | 170.311.680,00 | 2.609.496.160,43 | 348.707.174,26 | 54.939.251,61 | 1.338.600.000,00 |
| TIDAK_LANGSUNG | 171.990.000,00 | 0,00 | 13.650.000,00 | 13.650.000,00 | 16.773.120,00 | 216.063.120,00 | 27.740.322,58 | 5.410.683,87 | 123.650.000,00 |
| STAF_PABRIK | 330.750.000,00 | 0,00 | 27.562.500,00 | 27.562.500,00 | 33.868.800,00 | 419.743.800,00 | 53.346.774,19 | 10.925.419,35 | 237.562.500,00 |
| JUAL | 50.400.000,00 | 0,00 | 4.200.000,00 | 4.200.000,00 | 5.160.960,00 | 63.960.960,00 | 8.129.032,26 | 1.664.825,81 | 36.200.000,00 |
| UMUM | 315.000.000,00 | 0,00 | 26.250.000,00 | 26.250.000,00 | 30.356.000,00 | 397.856.000,00 | 50.806.451,61 | 9.792.258,06 | 216.250.000,00 |

Upah harian kelompok LANGSUNG [IF.UPAH_VARIABEL] = PKS 100.672.377,53 + kebun 231.792.102,90 = **332.464.480,43**.

### Februari
| Kelompok | Gaji | Upah harian dan borongan | THR | Bonus | BPJS | Jumlah biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 1.829.520.000,00 | 418.793.491,10 | 138.600.000,00 | 138.600.000,00 | 170.311.680,00 | 2.695.825.171,10 | 401.484.551,98 | 60.825.600,00 | 1.477.200.000,00 |
| TIDAK_LANGSUNG | 171.990.000,00 | 0,00 | 13.650.000,00 | 13.650.000,00 | 16.773.120,00 | 216.063.120,00 | 30.712.500,00 | 5.990.400,00 | 137.300.000,00 |
| STAF_PABRIK | 330.750.000,00 | 0,00 | 27.562.500,00 | 27.562.500,00 | 33.868.800,00 | 419.743.800,00 | 59.062.500,00 | 12.096.000,00 | 265.125.000,00 |
| JUAL | 50.400.000,00 | 0,00 | 4.200.000,00 | 4.200.000,00 | 5.160.960,00 | 63.960.960,00 | 9.000.000,00 | 1.843.200,00 | 40.400.000,00 |
| UMUM | 315.000.000,00 | 0,00 | 26.250.000,00 | 26.250.000,00 | 30.356.000,00 | 397.856.000,00 | 56.250.000,00 | 10.841.428,57 | 242.500.000,00 |

Upah harian kelompok LANGSUNG [IF.UPAH_VARIABEL] = PKS 79.396.417,04 + kebun 339.397.074,06 = **418.793.491,10**.

### Maret
| Kelompok | Gaji | Upah harian dan borongan | THR | Bonus | BPJS | Jumlah biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 1.829.520.000,00 | 365.787.430,65 | 138.600.000,00 | 138.600.000,00 | 170.311.680,00 | 2.642.819.110,65 | 354.081.843,65 | 54.939.251,61 | 0,00 |
| TIDAK_LANGSUNG | 171.990.000,00 | 0,00 | 13.650.000,00 | 13.650.000,00 | 16.773.120,00 | 216.063.120,00 | 27.740.322,58 | 5.410.683,87 | 0,00 |
| STAF_PABRIK | 330.750.000,00 | 0,00 | 27.562.500,00 | 27.562.500,00 | 33.868.800,00 | 419.743.800,00 | 53.346.774,19 | 10.925.419,35 | 0,00 |
| JUAL | 50.400.000,00 | 0,00 | 4.200.000,00 | 4.200.000,00 | 5.160.960,00 | 63.960.960,00 | 8.129.032,26 | 1.664.825,81 | 0,00 |
| UMUM | 315.000.000,00 | 0,00 | 26.250.000,00 | 26.250.000,00 | 30.356.000,00 | 397.856.000,00 | 50.806.451,61 | 9.792.258,06 | 0,00 |

Upah harian kelompok LANGSUNG [IF.UPAH_VARIABEL] = PKS 111.113.940,68 + kebun 254.673.489,97 = **365.787.430,65**.

## 6. Laporan per bulan

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Pendapatan neto kanal (Σ 4 kanal) | 28.878.665.507,90 | 14.351.745.490,58 | 28.192.855.986,27 |
| + Penjualan produk ikutan | 3.828.082.310,82 | 2.312.312.053,50 | 4.059.548.595,28 |
| − Penjualan internal | 4.384.528.794,18 | 4.562.499.892,70 | 4.775.505.409,63 |
| **Pendapatan bersih** | 28.322.219.024,55 | 12.101.557.651,39 | 27.476.899.171,91 |
| Beban pokok PKS | 19.413.908.711,99 | 9.647.068.778,98 | 20.039.917.953,65 |
| + Beban pokok kebun | 4.824.136.377,58 | 4.949.511.370,43 | 4.909.709.275,38 |
| − Penjualan internal | 4.384.528.794,18 | 4.562.499.892,70 | 4.775.505.409,63 |
| **Beban pokok penjualan** | 19.853.516.295,39 | 10.034.080.256,71 | 20.174.121.819,39 |
| **Laba kotor** | 8.468.702.729,16 | 2.067.477.394,67 | 7.302.777.352,52 |
| Pengiriman | 347.242.153,75 | 131.455.479,02 | 321.370.206,94 |
| Komisi | 47.680.880,00 | 14.202.500,00 | 47.157.240,00 |
| Promosi | 10.050.000,00 | 10.100.250,00 | 10.150.751,25 |
| SDM JUAL | 63.960.960,00 | 63.960.960,00 | 63.960.960,00 |
| Penyusutan JUAL | 22.500.000,00 | 22.500.000,00 | 0,00 |
| Beban kerugian piutang | 478.221,62 | -23.181.022,24 | 21.691.282,36 |
| Beban olah dan jual produk ikutan | 145.743.462,92 | 88.874.895,28 | 153.541.367,94 |
| **Beban penjualan** | 637.655.678,28 | 307.913.062,06 | 617.871.808,49 |
| Beban umum tunai | 123.615.000,00 | 124.233.075,00 | 124.854.240,38 |
| SDM UMUM | 397.856.000,00 | 397.856.000,00 | 397.856.000,00 |
| Penyusutan UMUM | 8.333.333,33 | 8.333.333,33 | 8.333.333,33 |
| Imbalan kerja | 60.000.000,00 | 60.000.000,00 | 60.000.000,00 |
| Amortisasi dibayar di muka | 32.500.000,00 | 32.500.000,00 | 32.500.000,00 |
| **Beban umum** | 622.304.333,33 | 622.922.408,33 | 623.543.573,71 |
| Laba pelepasan aset | 0,00 | 0,00 | -95.000.000,00 |
| Lain-lain | 0,00 | 12.000.000,00 | 0,00 |
| **Lain-lain bersih** | 0,00 | 12.000.000,00 | -95.000.000,00 |
| **Laba usaha** | 7.208.742.717,54 | 1.148.641.924,28 | 5.966.361.970,32 |
| Penyusutan total | 510.000.000,00 | 664.098.882,06 | 641.598.882,06 |
| **EBITDA** | 7.718.742.717,54 | 1.812.740.806,34 | 6.607.960.852,38 |
| Bunga kredit investasi (saldo awal × 10% ÷ 12) | 208.333.333,33 | 205.000.000,00 | 201.666.666,67 |
| Bunga rekening koran (× 12% ÷ 12) | 50.000.000,00 | 0,00 | 0,00 |
| Bunga sewa | 0,00 | 0,00 | 30.683.731,70 |
| − Pendapatan bunga | 8.000.000,00 | 8.000.000,00 | 8.000.000,00 |
| **Beban keuangan bersih** | 250.333.333,33 | 197.000.000,00 | 224.350.398,36 |
| **Laba sebelum pajak** | 6.958.409.384,20 | 951.641.924,28 | 5.742.011.571,96 |
| PPh tahun berjalan (max(0; LSP kum + koreksi kum) × 22%) | 1.539.650.064,52 | 1.757.811.287,87 | 3.029.853.833,70 |
| **Beban pajak kini** | 1.539.650.064,52 | 218.161.223,34 | 1.272.042.545,83 |
| **Laba bersih** | 5.418.759.319,68 | 733.480.700,94 | 4.469.969.026,13 |

### Pajak dan modal kerja
| Pos | Januari | Februari | Maret |
|---|---|---|---|
| PPN keluaran ((dasar domestik + pihak ketiga + produk ikutan) × 11%) | 2.066.464.732,70 | 1.018.716.341,65 | 1.984.999.628,91 |
| Pembelian bersih (bahan PKS + pupuk/herbisida + bibit − internal) | 12.142.896.185,21 | 10.812.340.770,31 | 13.196.295.619,28 |
| Dasar pembelian non-bahan | 2.181.882.622,73 | 1.819.371.343,78 | 2.228.886.417,18 |
| Belanja modal | 1.500.000.000,00 | 1.000.000.000,00 | 0,00 |
| PPN masukan ((beli + non-bahan + capex) × 11% × 0,6) | 1.044.435.401,32 | 899.692.999,53 | 1.018.062.014,41 |
| Setoran PPN | 600.000.000,00 | 1.022.029.331,38 | 119.023.342,12 |
| **Saldo PPN** (awal + keluaran − masukan − setoran) | 1.022.029.331,38 | 119.023.342,12 | 966.937.614,50 |
| **Utang PPh** (awal + beban − PPh 25) | 639.650.064,52 | -42.188.712,13 | 329.853.833,70 |
| Piutang (Σ dasar × (1 + kena × 11%) × DSO ÷ hari) | 16.503.102.295,02 | 6.790.698.910,56 | 16.089.278.774,85 |
| Cadangan kerugian | 40.728.221,62 | 17.547.199,38 | 39.238.481,75 |
| Persediaan (PKS + kebun) | 5.268.393.967,93 | 11.111.996.156,69 | 9.532.091.682,20 |
| Aset biologis | 125.735.387.675,06 | 126.099.651.284,21 | 126.232.590.988,65 |
| Biaya dibayar di muka | 357.500.000,00 | 325.000.000,00 | 292.500.000,00 |
| **Aset modal kerja** | 147.823.655.716,39 | 144.309.799.152,07 | 152.107.222.963,95 |
| Utang usaha bahan (beli bersih × 1,066 × 7 ÷ hari) | 2.922.912.623,68 | 2.881.488.815,29 | 3.176.476.061,65 |
| Utang lain (non-bahan × 1,066 × 15 ÷ hari) | 1.125.429.133,47 | 1.038.990.992,40 | 1.149.673.993,89 |
| Akrual ((umum tunai + overhead tunai) × 5 ÷ hari) | 270.781.775,17 | 283.739.414,19 | 281.261.950,17 |
| Utang THR | 1.952.262.500,00 | 2.162.525.000,00 | 0,00 |
| Utang gaji | 488.729.754,91 | 556.509.551,98 | 494.104.424,30 |
| Utang BPJS | 82.732.438,71 | 91.596.628,57 | 82.732.438,71 |
| Utang bonus | 210.262.500,00 | 420.525.000,00 | 630.787.500,00 |
| Liabilitas imbalan | 3.560.000.000,00 | 3.540.000.000,00 | 3.600.000.000,00 |
| **Liabilitas modal kerja** (termasuk saldo PPN dan utang PPh bertanda) | 12.274.790.121,84 | 11.052.210.032,42 | 10.711.827.816,92 |

### Arus kas dan neraca
| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Laba bersih | 5.418.759.319,68 | 733.480.700,94 | 4.469.969.026,13 |
| + Penyusutan total | 510.000.000,00 | 664.098.882,06 | 641.598.882,06 |
| − Laba pelepasan | 0,00 | 0,00 | -95.000.000,00 |
| − Kenaikan aset modal kerja | -1.970.794.283,61 | -3.513.856.564,32 | 7.797.423.811,89 |
| + Kenaikan liabilitas modal kerja | 2.075.290.121,84 | -1.222.580.089,42 | -340.382.215,50 |
| **Arus kas operasi** | 9.974.843.725,13 | 3.688.856.057,90 | -2.931.238.119,20 |
| **Arus kas investasi** (hasil jual − capex) | -1.500.000.000,00 | -1.000.000.000,00 | 1.300.000.000,00 |
| **Pendanaan sebelum rekening koran** (− angsuran − pokok sewa − dividen) | -400.000.000,00 | -550.000.000,00 | -12.519.316.268,30 |
| Kas sebelum rekening koran | 23.074.843.725,13 | 20.213.699.783,03 | 6.063.145.395,53 |
| Penarikan (pelunasan) rekening koran | -5.000.000.000,00 | 0,00 | 1.936.854.604,47 |
| **Arus kas pendanaan** | -5.400.000.000,00 | -550.000.000,00 | -10.582.461.663,84 |
| **Arus kas bersih** | 3.074.843.725,13 | 2.138.856.057,90 | -12.213.699.783,03 |
| **Kas akhir** | 18.074.843.725,13 | 20.213.699.783,03 | 8.000.000.000,00 |
| Kas metode langsung (cek) | 18.074.843.725,13 | 20.213.699.783,03 | 8.000.000.000,00 |
| Aset tetap neto + AdP + hak guna | 66.580.000.000,00 | 70.134.274.287,47 | 68.097.675.405,40 |
| **Jumlah aset** | 232.478.499.441,52 | 234.657.773.222,57 | 228.204.898.369,36 |
| Pinjaman (kredit investasi + rekening koran) | 24.600.000.000,00 | 24.200.000.000,00 | 25.736.854.604,47 |
| Liabilitas sewa | 0,00 | 3.068.373.169,53 | 2.949.056.901,23 |
| **Jumlah liabilitas** | 36.874.790.121,84 | 38.320.583.201,95 | 39.397.739.322,61 |
| Saldo laba (awal + laba − dividen) | 75.603.709.319,68 | 76.337.190.020,62 | 68.807.159.046,74 |
| **Ekuitas** | 195.603.709.319,68 | 196.337.190.020,62 | 188.807.159.046,74 |
| Aset − liabilitas − ekuitas | 0,00 | 0,00 | 0,00 |

## 7. Pemeriksaan sendiri

Semua butir berikut bernilai tepat nol (pecahan): SDM LANGSUNG - (upah CPO + upah blok); aset - liab - ekuitas; aset awal - liab awal - ekuitas awal; barang jadi CPO kg; gerak kebun - alokasi gerak; kas awal + arus kas bersih - kas akhir; kas tidak langsung - kas langsung; kredit ikutan - nilai masuk ikutan; massa klarifikasi dan pemurnian minyak; massa pengepresan dan pemisahan inti; massa sterilisasi dan perontokan; mutasi TBS Rp; mutasi TBS kg; mutasi aset biologis blok tanaman belum menghasilkan; mutasi aset biologis blok tanaman menghasilkan muda; mutasi aset biologis blok tanaman menghasilkan prima; mutasi aset biologis blok tanaman menghasilkan tua; mutasi pokok blok tanaman belum menghasilkan; mutasi pokok blok tanaman menghasilkan muda; mutasi pokok blok tanaman menghasilkan prima; mutasi pokok blok tanaman menghasilkan tua; pool PKS dasar - (alokasi + menganggur); pool kebun dasar - (alokasi + menganggur); porsi bersama - 1; tb_awal berjumlah.

Cek transfer TBS (kg ke PKS sendiri − kg TBS kebun sendiri dibeli PKS; Rp penjualan internal − pembelian): Januari 1.77e-22 kg / 2.00e-19 Rp; Februari 1.09e-21 kg / 1.64e-18 Rp; Maret -2.41e-21 kg / -2.59e-18 Rp (sisa dari porsi kanal 34 digit; ikut menjadi pembelian bersih menurut K-142).

## 8. Akun TB BIAYA_DISERAP (O.2, revisi 11)

Biaya konversi yang dibebankan bulan itu ke produk pabrik dan ke objek budidaya, dicatat kredit (negatif) dan kumulatif sejak Januari. Sebelum kredit produk ikutan; tanpa bahan, tanpa bibit atau benur, tanpa beban kapasitas menganggur.

| Komponen | Januari | Februari | Maret |
|---|---|---|---|
| E3 upah langsung (K-33) | 913.323.656,15 | 943.538.809,88 | 924.986.688,73 |
| E3 energi proses (K-28) | 184.813.395,78 | 146.483.965,27 | 206.026.837,11 |
| E3 overhead per produk (K-32) | 1.291.231.820,37 | 1.206.934.694,07 | 1.382.783.775,62 |
| E4 upah langsung (K-133) | 1.696.172.504,28 | 1.752.286.361,21 | 1.717.832.421,93 |
| E4 overhead per blok (K-132) | 1.194.160.376,58 | 1.295.580.234,53 | 1.299.231.706,68 |
| Jumlah bulan itu | 5.279.701.753,16 | 5.344.824.064,97 | 5.530.861.430,06 |
| **AKUN:BIAYA_DISERAP** (− kumulatif) | -5.279.701.753,16 | -10.624.525.818,13 | -16.155.387.248,19 |
| AKUN:IDLE (kumulatif) | 0,00 | 84.781.219,34 | 84.781.219,34 |
| Laba bersih kumulatif | 5.418.759.319,68 | 6.152.240.020,62 | 10.622.209.046,74 |
| Jumlah akun laba rugi = − laba bersih kumulatif + IDLE | -5.418.759.319,68 | -6.067.458.801,27 | -10.537.427.827,40 |

Kontrol di `tulis.py` atas semua akun yang ditulis (presisi penuh, ditambah saldo laba dan OCI yang tidak ditulis sebagai baris `AKUN:`): jumlah akun neraca nol dan jumlah akun laba rugi sama dengan baris terakhir tabel, tiap bulan.

