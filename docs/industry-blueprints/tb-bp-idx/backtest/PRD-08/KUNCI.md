# KUNCI PRD-08: tambak udang dan ikan terpadu dengan pabrik pembekuan (REKAAN)

Dihitung buta dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-08, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan masukan yang sudah ditetapkan di `masukan/` (tidak diubah), dengan pola lapis umum dari contoh PRD-01. Tidak ada rumus registry, skrip mesin, atau keluaran mesin yang dibaca. Semua angka rekaan.

Hitungan memakai pecahan penuh (K-01); hanya `kunci.csv` yang dibulatkan ke rupiah, dan `kunci_rinci.csv` ditulis 6 desimal. Angka di dokumen ini ditampilkan dengan pemisah ribuan titik dan desimal koma. Skrip: `/home/claude/skenario_prd08/kunci/hitung.py` (hitung), `tulis.py` (kunci.csv dan kunci_rinci.csv), `kunci_md.py` (dokumen ini). Tafsiran ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Sebuah entitas rekaan memiliki tambak dan pabrik pembekuan dalam satu badan usaha. **Tambak (E4)** memelihara tiga kohort: udang intensif (dipanen habis Januari, ditebar ulang Februari di 3 ha dengan 120 ekor/m²), udang tradisional (ditebar Januari di 15 ha dengan 12 ekor/m², dipanen 15% Maret), dan ikan (dipanen 40% Januari, habis Februari, ditebar ulang Maret di 2 ha). Hasil panen segar dijual ke pasar segar dan pengepul atau diserahkan ke pabrik sendiri pada biaya rata-rata per kg. **Pabrik (E3)** mengolah udang dan ikan segar dari tambak sendiri dan pemasok lewat empat tahap (cuci dan potong kepala atau kupas, sortir ukuran, pembekuan, glazing dan kemas) menjadi empat produk beku untuk pembeli ekspor dan distributor dalam negeri, dengan produk ikutan kepala dan kulit udang serta tulang dan kepala ikan.

Horizon Januari sampai Maret 2027, semua bulan BP. Upah naik 5% di Januari; inflasi 0,5% per bulan. Volume beku Februari menekan tahap pembekuan di atas kapasitas shift dasar sehingga satu shift tambahan dibuka (Rp30 jt × indeks upah). Januari berjalan di bawah kapasitas normal di kedua engine (beban kapasitas menganggur). Kincir dan pompa tambak baru dibangun Januari dan Februari, siap pakai Februari; cold storage disewa mulai Februari; truk berpendingin dijual Maret; THR dibayar Maret; dividen Rp1 miliar Maret. Biaya SDM langsung, tidak langsung, staf, dan penyusutan PABRIK dibagi 25% ke tambak dan 75% ke pabrik.

## 2. Angka masukan dalam bahasa biasa

### Kalender dan indeks (K-05, K-07)
| Bulan | Hari kalender | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|
| 2027-01 | 31 | 25 | 1,005 | 1,05 |
| 2027-02 | 28 | 23 | 1,010025 | 1,05 |
| 2027-03 | 31 | 26 | 1,015075125 | 1,05 |

Semua input skenario (L1.17) kosong, tanpa valas. Porsi biaya bersama E4 = 0,25, E3 = 0,75.

### E4: kohort, kelas kolam, bahan
| Kohort | Kelas kolam | Luas tebar Jan/Feb/Mar (m²) | Kepadatan | Ditolak tiba | Mortalitas | Dibuang | Porsi panen | ADG g/hari | FCR | Benur g | Umur tebar | Harga benur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| kohort kolam udang intensif | kolam udang intensif | 0 / 30.000 / 0 | 120 | 3% | 3,5% / 6% / 4% | 0,5% / 0% / 0,5% | 1 / 0 / 0 | 0,22 / 0,07 / 0,16 | 1,45 / 1 / 1,1 | 0,008 | 12 | 55 |
| kohort kolam udang tradisional | kolam udang tradisional | 150.000 / 0 / 0 | 12 | 5% | 15% / 6% / 5% | 0% / 0% / 0% | 0 / 0 / 0,15 | 0,12 / 0,12 / 0,12 | 0,7 / 0,8 / 0,9 | 0,01 | 12 | 40 |
| kohort kolam ikan | kolam ikan | 0 / 0 / 20.000 | 5 | 2% | 2% / 3% / 5% | 0% / 0% / 0% | 0,4 / 1 / 0 | 2 / 2,5 / 2,5 | 1,5 / 1,5 / 1,2 | 10 | 30 | 450 |

| Kohort | Populasi awal | Umur awal | Bobot awal (kg) | Aset biologis awal | Obat kg/ekor-hari | Jam orang/ekor-hari | Kapur kg/m² | Porsi bulan |
|---|---|---|---|---|---|---|---|---|
| kohort kolam udang intensif | 2.850.000 | 95 | 0,019 | 2.900.000.000 | 0,0000015 | 0,0000105 | 0,25 | 0,5 |
| kohort kolam udang tradisional | 0 | 0 | 0 | 0 | 0,0000005 | 0,000018 | 0,1 | 0,5 |
| kohort kolam ikan | 90.000 | 110 | 0,42 | 640.000.000 | 0,00002 | 0,00035 | 0,15 | 0,5 |

| Kelas kolam | Jumlah kolam | Kapasitas ekor/kolam | Hari kosong Jan/Feb/Mar | Teknisi per kolam | Jam per orang per hari |
|---|---|---|---|---|---|
| kolam udang intensif | 6 | 650.000 | 12 / 10 / 0 | 1,5 | 7 |
| kolam udang tradisional | 10 | 200.000 | 8 / 0 / 0 | 0,5 | 7 |
| kolam ikan | 4 | 30.000 | 0 / 8 / 10 | 0,5 | 7 |

| Bahan tambak | Harga Jan/Feb/Mar | Hari stok | Selisih pakai | Stok awal | Saldo awal |
|---|---|---|---|---|---|
| pakan pelet | 15.000 / 15.000 / 15.500 | 10 | 3% | 12.000 | 180.000.000 |
| kapur dan probiotik persiapan | 2.500 / 2.500 / 2.500 | 15 | 0% | 6.000 | 15.000.000 |
| obat dan kimia tambak | 60.000 / 60.000 / 60.000 | 20 | 0% | 400 | 24.000.000 |

| Hasil panen | Harga pasar Jan/Feb/Mar | Susut pengolahan | Hari stok | Susut stok | Stok awal kg | Saldo awal |
|---|---|---|---|---|---|---|
| udang panen segar | 74.000 / 74.000 / 70.000 | 1% | 1 | 2% | 1.500 | 75.000.000 |
| ikan panen segar | 26.000 / 26.000 / 26.000 | 0% | 1 | 2% | 500 | 9.500.000 |

Porsi kanal panen ke `pabrik pengolahan sendiri` (dipakai apa adanya, 34 angka desimal di masukan): udang panen segar: 0,745162298599 / 0,815756690863 / 0,830499549442; ikan panen segar: 0,847832015589 / 0,64122398831 / 0,873703396337. Potongan kanal pasar 1%. Ekor dibuang kohort intensif: 80% dijual pada Rp38.000/kg. Pool E4: aerator 48 unit × 0,75 kW × 620 jam × Rp1.450 = 32.364.000 (dasar listrik dan aerasi); pemeliharaan kolam 15 jt, sanitasi 8 jt, rumah tangga 6 jt, laboratorium 5 jt, asuransi 3 jt; tarif kegiatan listrik 0,06 dan sanitasi 0,03 per ekor-hari; porsi variabel SDM TL 20%, listrik 60%, sanitasi 40%; utilisasi normal 65%.

### E3: produk, tahap, bahan
| Produk | Kanal | Volume Jan/Feb/Mar (kg) | Harga | Potongan | Klaim | Retur |
|---|---|---|---|---|---|---|
| udang beku headless ukuran besar | pembeli ekspor | 28.000 / 24.000 / 33.000 | 168.000 | 1,5% | 0,5% | 0% |
| udang beku headless ukuran besar | distributor dalam negeri | 4.000 / 3.500 / 5.000 | 155.000 | 3% | 0% | 0,5% |
| udang beku headless ukuran kecil | pembeli ekspor | 14.000 / 12.000 / 16.500 | 146.000 | 1,5% | 0,5% | 0% |
| udang beku headless ukuran kecil | distributor dalam negeri | 6.000 / 5.000 / 7.000 | 138.000 | 3% | 0% | 0,5% |
| udang beku kupas | pembeli ekspor | 9.000 / 8.000 / 11.500 | 190.000 | 1,5% | 0% | 0% |
| udang beku kupas | distributor dalam negeri | 2.000 / 1.800 / 2.500 | 178.000 | 3% | 0% | 0,5% |
| fillet ikan beku | pembeli ekspor | 4.000 / 4.500 / 4.500 | 82.000 | 1,5% | 0% | 0% |
| fillet ikan beku | distributor dalam negeri | 3.000 / 3.500 / 3.000 | 76.000 | 3% | 0% | 0,5% |

| Produk | Rendemen cuci / sortir / beku / glazing | Hari stok jadi | Susut cold | Glazing | Karton/kg | Luas | Koef. ikutan | Stok jadi awal | Saldo jadi awal | WIP awal |
|---|---|---|---|---|---|---|---|---|---|---|
| udang beku headless ukuran besar | 0,65 / 0,995 / 0,985 / 0,998 | 20 | 0,2% | 10% | 0,1 | 400 | 0,33 | 21.000 | 2.583.000.000 | 110.000.000 |
| udang beku headless ukuran kecil | 0,63 / 0,995 / 0,985 / 0,998 | 20 | 0,2% | 12% | 0,1 | 300 | 0,35 | 13.000 | 1.261.000.000 | 70.000.000 |
| udang beku kupas | 0,55 / 0,995 / 0,985 / 0,998 | 20 | 0,2% | 15% | 0,1 | 300 | 0,43 | 7.000 | 994.000.000 | 45.000.000 |
| fillet ikan beku | 0,42 / 0,995 / 0,985 / 0,998 | 15 | 0,2% | 8% | 0,1 | 200 | 0,55 | 3.500 | 192.500.000 | 15.000.000 |

| Tahap | Lini | Shift | Jam/shift | Henti | Basis upah | Tarif borongan | Shift cadangan |
|---|---|---|---|---|---|---|---|
| cuci dan potong kepala atau kupas | 1 | 2 | 7,5 | 3% | BORONG | 800 | 0 |
| sortir ukuran | 1 | 2 | 7,5 | 4% | JAM | 0 | 0 |
| pembekuan | 1 | 2 | 7,5 | 6% | BULANAN | 0 | 1 |
| glazing dan kemas | 1 | 2 | 7,5 | 4% | BORONG | 150 | 0 |

| Bahan pabrik | Hari stok | Selisih pakai | Stok awal | Saldo awal | Harga Jan/Feb/Mar (hasil K-25) |
|---|---|---|---|---|---|
| udang segar tambak sendiri | 0 | 0% | 0 | 0 | 44.407,7858 / 44.407,7858 / 46.498,5521 |
| udang segar pemasok | 1 | 0% | 3.000 | 238.800.000 | 79.591,8367 / 79.591,8367 / 81.632,6531 |
| ikan segar tambak sendiri | 0 | 0% | 0 | 0 | 19.952,8777 / 20.772,6230 / 20.772,6230 |
| ikan segar pemasok | 1 | 0% | 600 | 14.220.000 | 23.711,3402 / 23.711,3402 / 23.711,3402 |
| karton dan kemasan | 25 | 1% | 8.000 | 96.000.000 | 12.000,0000 / 12.000,0000 / 12.000,0000 |
| air dan es glazing | 2 | 2% | 5.000 | 2.000.000 | 400,0000 / 400,0000 / 400,0000 |

Harga pemasok udang 78.000 / 78.000 / 80.000 ÷ (1 − 2%); ikan 23.000 ÷ (1 − 3%); karton 12.000; es 400; bahan tambak sendiri = biaya rata-rata per kg E4 bulan itu. Energi: listrik Rp1.450/kWh dan genset Rp4.800 × indeks inflasi. Pool E3 dasar: listrik 35 jt, air 12 jt, pemeliharaan mesin 15 jt, bangunan 5 jt, rumah tangga 6 jt, mutu 18 jt, asuransi 4 jt; tarif per jam mesin listrik 40.000, air 10.000, pemeliharaan mesin 15.000; kapasitas normal 85%.

### Lapis umum
| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | THR awal | Utang gaji awal | Utang BPJS awal |
|---|---|---|---|---|---|---|---|
| LANGSUNG | 142 | 3.300.000 | 300.000 | 10% | 380.000.000 | 75.000.000 | 18.000.000 |
| TIDAK_LANGSUNG | 14 | 3.600.000 | 300.000 | 5% | 40.000.000 | 8.000.000 | 2.000.000 |
| STAF_PABRIK | 10 | 7.500.000 | 1.000.000 | 0% | 60.000.000 | 12.000.000 | 3.000.000 |
| JUAL | 6 | 6.000.000 | 1.000.000 | 0% | 27.000.000 | 6.000.000 | 1.500.000 |
| UMUM | 8 | 9.000.000 | 2.000.000 | 0% | 55.000.000 | 11.000.000 | 2.500.000 |

Tarif jam harian Rp22.000; BPJS Kes 4% (batas 12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10 jt); hari bayar gaji 5, BPJS 10; THR bulan 3, bonus bulan 12. Imbalan kerja 12 jt per bulan; pesangon 15 jt Februari. Beban umum dasar: sewa kantor 15 jt, jasa profesional 25 jt, ATK 3 jt; promosi 20 jt; listing distributor 15 jt. Ongkos kirim per kg: ekspor 1.800, distributor 900, pasar 250; komisi ekspor 1%; hari piutang 45 / 21 / 0 / 3; cadangan 0,5% / 1% / 0 / 0,5%; kena PPN hanya distributor. PPN 11%, porsi PPN masukan 15%, PPh 22%, koreksi 5 jt/bulan, PPh 25 Rp60 jt/bulan. Hari utang bahan 7, utang lain 20, akrual 5. Kredit investasi Rp6 miliar 11% angsuran 100 jt/bulan; rekening koran Rp1,5 miliar 13%, plafon 6 miliar, kas minimum 2,5 miliar. Pendapatan bunga 1,5 jt/bulan; lain-lain 3 jt Februari; dividen 1 miliar Maret; biaya dibayar di muka 60 jt Januari, masa 12 bulan (saldo awal 30 jt juga ÷ 12).

| Aset | Tujuan | Umur | Nilai sisa | Mulai | Harga awal | Akum awal | Catatan |
|---|---|---|---|---|---|---|---|
| lini pembekuan dan cold storage | PABRIK | 120 | 0 | 2022-01 | 9.000.000.000 | 3.600.000.000 |  |
| kolam dan saluran tambak | PABRIK | 180 | 0 | 2021-07 | 6.000.000.000 | 1.800.000.000 |  |
| kincir dan pompa tambak baru | PABRIK | 60 | 20.000.000 | 2027-02 | 0 | 0 | capex 300 jt Jan + 200 jt Feb, siap Feb |
| truk berpendingin | JUAL | 96 | 90.000.000 | 2023-01 | 900.000.000 | 360.000.000 | dilepas Maret, hasil 480 jt |
| peralatan kantor | UMUM | 36 | 0 | 2025-07 | 120.000.000 | 60.000.000 |  |

## 3. Engine tambak (E4) per bulan

### Januari 2027 (E4)

**Populasi (K-119, K-120, K-121).**
| Kohort | Populasi awal | Ekor masuk | Tersedia | Mati | Dibuang | Dipanen | Populasi akhir | Ekor-hari | Bobot akhir (kg) | Panen kg |
|---|---|---|---|---|---|---|---|---|---|---|
| kohort kolam udang intensif | 2.850.000,00 | 0 × 120 = 0 | 2.850.000,00 | 0×0,03 + 2.850.000,00×0,035 = 99.750,00 | 14.250,00 | 2.736.000,00 | 0,00 | [2.850.000,00 + (0 − 99.750,00 − 14.250,00 − 2.736.000,00) × 0,5] × 31 = 44.175.000,00 | 0,02582 | 2.736.000,00 × 0,02582 = 70.643,5200 |
| kohort kolam udang tradisional | 0,00 | 150.000 × 12 = 1.800.000 | 1.710.000,00 | 1.800.000×0,05 + 1.710.000,00×0,15 = 346.500,00 | 0,00 | 0,00 | 1.453.500,00 | [0,00 + (1.800.000 − 346.500,00 − 0,00 − 0,00) × 0,5] × 31 = 22.529.250,00 | 0,00187 | 0,00 × 0,00187 = 0,0000 |
| kohort kolam ikan | 90.000,00 | 0 × 5 = 0 | 90.000,00 | 0×0,02 + 90.000,00×0,02 = 1.800,00 | 0,00 | 35.280,00 | 52.920,00 | [90.000,00 + (0 − 1.800,00 − 0,00 − 35.280,00) × 0,5] × 31 = 2.215.260,00 | 0,482 | 35.280,00 × 0,482 = 17.004,9600 |

Kapasitas ekor-hari: kolam udang intensif 74.100.000; kolam udang tradisional 46.000.000; kolam ikan 3.720.000. Utilisasi = 68.919.510,00 ÷ 123.820.000 = **0,55661**; faktor serap = min(1; 0,55661 ÷ 0,65) = **0,856324**.

Jam orang (K-123a): kolam udang intensif: butuh 463,84, tersedia 1.575,00, kurang **0,0000**; kolam udang tradisional: butuh 405,53, tersedia 875,00, kurang **0,0000**; kolam ikan: butuh 775,34, tersedia 350,00, kurang **425,3410**. Upah harian E4 = 425,3410 × 22.000 × 1,05 = **9.825.377,10**.

**Bahan tambak (K-124..K-127).**
| Bahan | Pakai per kohort (int / trad / ikan) | Pakai total | Target | Dibeli | Harga | Pembelian Rp | Harga rata-rata | Stok akhir | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| pakan pelet | 14.514,580 / 1.949,231 / 6.845,153 | 23.308,964 | 10.078,476 × 10 ÷ 31 = 3.251,121 | 14.560,085 | 15.000 | 218.401.277,28 | (180.000.000 + 218.401.277,28) ÷ (12.000,000 + 14.560,085) = 15.000,0000 | 3.251,121 | 48.766.819,38 |
| kapur dan probiotik persiapan | 0,000 / 15.000,000 / 0,000 | 15.000,000 | 7.500,000 × 15 ÷ 31 = 3.629,032 | 12.629,032 | 2.500 | 31.572.580,65 | (15.000.000 + 31.572.580,65) ÷ (6.000,000 + 12.629,032) = 2.500,0000 | 3.629,032 | 9.072.580,65 |
| obat dan kimia tambak | 66,263 / 11,265 / 44,305 | 121,832 | 103,488 × 20 ÷ 31 = 66,767 | 0,000 | 60.000 | 0,00 | (24.000.000 + 0,00) ÷ (400,000 + 0,000) = 60.000,0000 | 278,168 | 16.690.060,50 |

Pakan per ekor-hari = FCR × ADG ÷ 1.000, × 1,03; obat = isian per ekor-hari; kapur = luas-dosis ÷ kepadatan per ekor masuk bruto.

**Pool overhead E4 (K-129..K-132).**
| Pool | Nilai pool | Variabel | Tetap | Tetap terserap | Basis |
|---|---|---|---|---|---|
| SDM tidak langsung | 18.905.523,00 | 3.781.104,60 | 15.124.418,40 | 12.951.399,74 | jam orang |
| staf tambak | 28.316.050,00 | 0,00 | 28.316.050,00 | 24.247.708,10 | jam orang |
| penyusutan tambak | 27.083.333,33 | 0,00 | 27.083.333,33 | 23.192.103,46 | luas tebar |
| listrik dan aerasi | 32.525.820,00 | 19.515.492,00 | 13.010.328,00 | 11.141.053,77 | ekor-hari |
| pemeliharaan kolam | 15.075.000,00 | 0,00 | 15.075.000,00 | 12.909.081,59 | luas tebar |
| sanitasi dan biosekuriti | 8.040.000,00 | 3.216.000,00 | 4.824.000,00 | 4.130.906,11 | ekor-hari |
| rumah tangga tambak | 6.030.000,00 | 0,00 | 6.030.000,00 | 5.163.632,63 | jam orang |
| laboratorium kualitas air | 5.025.000,00 | 0,00 | 5.025.000,00 | 4.303.027,20 | panen kg |
| asuransi tambak | 3.015.000,00 | 0,00 | 3.015.000,00 | 2.581.816,32 | ekor-hari |

Pool 1 = SDM TIDAK_LANGSUNG 75.622.092,00 × 0,25; pool 2 = SDM STAF_PABRIK 113.264.200,00 × 0,25; pool 3 = penyusutan PABRIK 108.333.333,33 × 0,25; pool 4 = 32.364.000 × 1,005. Bagian mengikuti kegiatan: listrik 0,06 × 68.919.510,00 × 1,005 = 4.155.846,45; sanitasi 0,03 × ... = 2.077.923,23. Beban kapasitas menganggur E4 = Σ tetap × (1 − faktor serap) = **16.882.400,83**.

**Biaya kohort dan aset biologis (K-133..K-135).** Upah langsung E4 = SDM LANGSUNG 825.961.178,50 × 0,25 = 206.490.294,63, dibagi menurut jam orang.
| Kohort | Bahan | Upah langsung | Overhead | Biaya kohort | Benur | Biaya tersedia | Biaya per ekor | Beban kematian | Biaya dipanen | Aset biologis akhir | Jual ekor dibuang |
|---|---|---|---|---|---|---|---|---|---|---|---|
| kohort kolam udang intensif | 221.694.446,25 | 58.234.116,17 | 42.495.348,69 + 3.995.628,75 = 46.490.977,44 | 326.419.539,86 | 0,00 | 2.900.000.000,00 + 0,00 + 326.419.539,86 = 3.226.419.539,86 | ÷ (2.850.000,00 + 0) = 1132,077032 | 129.056.781,59 | 3.097.362.758,27 | 0,00 | 11.185.224,00 |
| kohort kolam udang tradisional | 67.414.338,15 | 50.913.255,85 | 60.745.644,38 + 2.037.770,66 = 62.783.415,04 | 181.111.009,05 | 72.000.000,00 | 0,00 + 72.000.000,00 + 181.111.009,05 = 253.111.009,05 | ÷ (0,00 + 1.800.000) = 140,617227 | 48.723.869,24 | 0,00 | 204.387.139,80 | 0,00 |
| kohort kolam ikan | 105.335.613,00 | 97.342.922,61 | 23.892.332,43 + 200.370,27 = 24.092.702,70 | 226.771.238,30 | 0,00 | 640.000.000,00 + 0,00 + 226.771.238,30 = 866.771.238,30 | ÷ (90.000,00 + 0) = 9630,791537 | 17.335.424,77 | 339.774.325,42 | 509.661.488,12 | 0,00 |

**Persediaan hasil panen dan pendapatan (K-136a, K-136b, K-110..K-113).**
| Produk | Stok awal | Kg masuk | Target | Susut | Volume jual | Biaya rata-rata (= harga transfer) | Beban pokok | Beban susut | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| udang panen segar | 1.500,000 | 69.937,085 | 2.256,035 | 30,000 | 1.500,000 + 69.937,085 − 2.256,035 − 30,000 = 69.151,050 | (75.000.000,00 + 3.097.362.758,27) ÷ (1.500,000 + 69.937,085) = 44.407,7858 | 3.070.845.006,00 | 1.332.233,57 | 100.185.518,70 |
| ikan panen segar | 500,000 | 17.004,960 | 548,547 | 10,000 | 500,000 + 17.004,960 − 548,547 − 10,000 = 16.946,413 | (9.500.000,00 + 339.774.325,42) ÷ (500,000 + 17.004,960) = 19.952,8777 | 338.129.703,52 | 199.528,78 | 10.945.093,12 |

| Produk | Kanal | Kg | Harga | Kotor | Potongan | Neto |
|---|---|---|---|---|---|---|
| udang panen segar | pabrik pengolahan sendiri | 51.528,7552 | 44.407,7858 | 2.288.277.923,31 | 0,00 | 2.288.277.923,31 |
| udang panen segar | pasar segar dan pengepul | 17.622,2946 | 74.000,0000 | 1.304.049.799,08 | 13.040.497,99 | 1.291.009.301,09 |
| ikan panen segar | pabrik pengolahan sendiri | 14.367,7114 | 19.952,8777 | 286.677.188,07 | 0,00 | 286.677.188,07 |
| ikan panen segar | pasar segar dan pengepul | 2.578,7015 | 26.000,0000 | 67.046.238,86 | 670.462,39 | 66.375.776,47 |

Penjualan internal = **2.574.955.111,38**. Beban pokok E4 = hasil 3.408.974.709,52 + menganggur 16.882.400,83 + kematian 195.116.075,60 + susut 1.531.762,35 = **3.622.504.948,30**. Pembelian E4 = bahan 249.973.857,92 + benur 72.000.000,00. Overhead tunai E4 (pool 4–9 + kegiatan) = 75.944.589,68.

### Februari 2027 (E4)

**Populasi (K-119, K-120, K-121).**
| Kohort | Populasi awal | Ekor masuk | Tersedia | Mati | Dibuang | Dipanen | Populasi akhir | Ekor-hari | Bobot akhir (kg) | Panen kg |
|---|---|---|---|---|---|---|---|---|---|---|
| kohort kolam udang intensif | 0,00 | 30.000 × 120 = 3.600.000 | 3.492.000,00 | 3.600.000×0,03 + 3.492.000,00×0,06 = 317.520,00 | 0,00 | 0,00 | 3.282.480,00 | [0,00 + (3.600.000 − 317.520,00 − 0,00 − 0,00) × 0,5] × 28 = 45.954.720,00 | 0,000988 | 0,00 × 0,000988 = 0,0000 |
| kohort kolam udang tradisional | 1.453.500,00 | 0 × 12 = 0 | 1.453.500,00 | 0×0,05 + 1.453.500,00×0,06 = 87.210,00 | 0,00 | 0,00 | 1.366.290,00 | [1.453.500,00 + (0 − 87.210,00 − 0,00 − 0,00) × 0,5] × 28 = 39.477.060,00 | 0,00523 | 0,00 × 0,00523 = 0,0000 |
| kohort kolam ikan | 52.920,00 | 0 × 5 = 0 | 52.920,00 | 0×0,02 + 52.920,00×0,03 = 1.587,60 | 0,00 | 51.332,40 | 0,00 | [52.920,00 + (0 − 1.587,60 − 0,00 − 51.332,40) × 0,5] × 28 = 740.880,00 | 0,552 | 51.332,40 × 0,552 = 28.335,4848 |

Kapasitas ekor-hari: kolam udang intensif 70.200.000; kolam udang tradisional 56.000.000; kolam ikan 2.400.000. Utilisasi = 86.172.660,00 ÷ 128.600.000 = **0,670083**; faktor serap = min(1; 0,670083 ÷ 0,65) = **1**.

Jam orang (K-123a): kolam udang intensif: butuh 482,52, tersedia 1.449,00, kurang **0,0000**; kolam udang tradisional: butuh 710,59, tersedia 805,00, kurang **0,0000**; kolam ikan: butuh 259,31, tersedia 322,00, kurang **0,0000**. Upah harian E4 = 0,0000 × 22.000 × 1,05 = **0,00**.

**Bahan tambak (K-124..K-127).**
| Bahan | Pakai per kohort (int / trad / ikan) | Pakai total | Target | Dibeli | Harga | Pembelian Rp | Harga rata-rata | Stok akhir | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| pakan pelet | 3.313,335 / 3.903,492 / 2.861,649 | 10.078,476 | 26.748,546 × 10 ÷ 28 = 9.553,052 | 16.380,407 | 15.000 | 245.706.104,48 | (48.766.819 + 245.706.104,48) ÷ (3.251,121 + 16.380,407) = 15.000,0000 | 9.553,052 | 143.295.783,79 |
| kapur dan probiotik persiapan | 7.500,000 / 0,000 / 0,000 | 7.500,000 | 3.000,000 × 15 ÷ 28 = 1.607,143 | 5.478,111 | 2.500 | 13.695.276,50 | (9.072.581 + 13.695.276,50) ÷ (3.629,032 + 5.478,111) = 2.500,0000 | 1.607,143 | 4.017.857,14 |
| obat dan kimia tambak | 68,932 / 19,739 / 14,818 | 103,488 | 197,201 × 20 ÷ 28 = 140,858 | 0,000 | 60.000 | 0,00 | (16.690.060 + 0,00) ÷ (278,168 + 0,000) = 60.000,0000 | 174,679 | 10.480.767,90 |

Pakan per ekor-hari = FCR × ADG ÷ 1.000, × 1,03; obat = isian per ekor-hari; kapur = luas-dosis ÷ kepadatan per ekor masuk bruto.

**Pool overhead E4 (K-129..K-132).**
| Pool | Nilai pool | Variabel | Tetap | Tetap terserap | Basis |
|---|---|---|---|---|---|
| SDM tidak langsung | 18.905.523,00 | 3.781.104,60 | 15.124.418,40 | 15.124.418,40 | jam orang |
| staf tambak | 28.316.050,00 | 0,00 | 28.316.050,00 | 28.316.050,00 | jam orang |
| penyusutan tambak | 42.493.221,54 | 0,00 | 42.493.221,54 | 42.493.221,54 | luas tebar |
| listrik dan aerasi | 32.688.449,10 | 19.613.069,46 | 13.075.379,64 | 13.075.379,64 | ekor-hari |
| pemeliharaan kolam | 15.150.375,00 | 0,00 | 15.150.375,00 | 15.150.375,00 | luas tebar |
| sanitasi dan biosekuriti | 8.080.200,00 | 3.232.080,00 | 4.848.120,00 | 4.848.120,00 | ekor-hari |
| rumah tangga tambak | 6.060.150,00 | 0,00 | 6.060.150,00 | 6.060.150,00 | jam orang |
| laboratorium kualitas air | 5.050.125,00 | 0,00 | 5.050.125,00 | 5.050.125,00 | panen kg |
| asuransi tambak | 3.030.075,00 | 0,00 | 3.030.075,00 | 3.030.075,00 | ekor-hari |

Pool 1 = SDM TIDAK_LANGSUNG 75.622.092,00 × 0,25; pool 2 = SDM STAF_PABRIK 113.264.200,00 × 0,25; pool 3 = penyusutan PABRIK 169.972.886,16 × 0,25; pool 4 = 32.364.000 × 1,010025. Bagian mengikuti kegiatan: listrik 0,06 × 86.172.660,00 × 1,010025 = 5.222.192,45; sanitasi 0,03 × ... = 2.611.096,23. Beban kapasitas menganggur E4 = Σ tetap × (1 − faktor serap) = **0,00**.

**Biaya kohort dan aset biologis (K-133..K-135).** Upah langsung E4 = SDM LANGSUNG 869.030.701,41 × 0,25 = 217.257.675,35, dibagi menurut jam orang.
| Kohort | Bahan | Upah langsung | Overhead | Biaya kohort | Benur | Biaya tersedia | Biaya per ekor | Beban kematian | Biaya dipanen | Aset biologis akhir | Jual ekor dibuang |
|---|---|---|---|---|---|---|---|---|---|---|---|
| kohort kolam udang intensif | 72.585.954,48 | 72.177.600,27 | 98.702.183,37 + 4.177.387,45 = 102.879.570,82 | 247.643.125,57 | 198.000.000,00 | 0,00 + 198.000.000,00 + 247.643.125,57 = 445.643.125,57 | ÷ (0,00 + 3.600.000) = 123,789757 | 39.305.723,68 | 0,00 | 406.337.401,90 | 0,00 |
| kohort kolam udang tradisional | 59.736.687,19 | 106.291.937,18 | 46.132.633,44 + 3.588.553,58 = 49.721.187,01 | 215.749.811,39 | 0,00 | 204.387.139,80 + 0,00 + 215.749.811,39 = 420.136.951,19 | ÷ (1.453.500,00 + 0) = 289,05191 | 25.208.217,07 | 0,00 | 394.928.734,12 | 0,00 |
| kohort kolam ikan | 43.813.791,00 | 38.788.137,90 | 14.939.351,83 + 67.347,66 = 15.006.699,49 | 97.608.628,39 | 0,00 | 509.661.488,12 + 0,00 + 97.608.628,39 = 607.270.116,51 | ÷ (52.920,00 + 0) = 11475,247855 | 18.218.103,50 | 589.052.013,02 | 0,00 | 0,00 |

**Persediaan hasil panen dan pendapatan (K-136a, K-136b, K-110..K-113).**
| Produk | Stok awal | Kg masuk | Target | Susut | Volume jual | Biaya rata-rata (= harga transfer) | Beban pokok | Beban susut | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| udang panen segar | 2.256,035 | 0,000 | 0,000 | 45,121 | 2.256,035 + 0,000 − 0,000 − 45,121 = 2.210,914 | (100.185.518,70 + 0,00) ÷ (2.256,035 + 0,000) = 44.407,7858 | 98.181.808,32 | 2.003.710,37 | 0,00 |
| ikan panen segar | 548,547 | 28.335,485 | 1.011,982 | 10,971 | 548,547 + 28.335,485 − 1.011,982 − 10,971 = 27.861,079 | (10.945.093,12 + 589.052.013,02) ÷ (548,547 + 28.335,485) = 20.772,6230 | 578.747.698,60 | 227.895,24 | 21.021.512,29 |

| Produk | Kanal | Kg | Harga | Kotor | Potongan | Neto |
|---|---|---|---|---|---|---|
| udang panen segar | pabrik pengolahan sendiri | 1.803,5681 | 44.407,7858 | 80.092.467,06 | 0,00 | 80.092.467,06 |
| udang panen segar | pasar segar dan pengepul | 407,3462 | 74.000,0000 | 30.143.616,26 | 301.436,16 | 29.842.180,10 |
| ikan panen segar | pabrik pengolahan sendiri | 17.865,1924 | 20.772,6230 | 371.106.907,52 | 0,00 | 371.106.907,52 |
| ikan panen segar | pasar segar dan pengepul | 9.995,8869 | 26.000,0000 | 259.893.060,24 | 2.598.930,60 | 257.294.129,64 |

Penjualan internal = **451.199.374,58**. Beban pokok E4 = hasil 676.929.506,93 + menganggur 0,00 + kematian 82.732.044,24 + susut 2.231.605,62 = **761.893.156,78**. Pembelian E4 = bahan 259.401.380,98 + benur 198.000.000,00. Overhead tunai E4 (pool 4–9 + kegiatan) = 77.892.662,78.

### Maret 2027 (E4)

**Populasi (K-119, K-120, K-121).**
| Kohort | Populasi awal | Ekor masuk | Tersedia | Mati | Dibuang | Dipanen | Populasi akhir | Ekor-hari | Bobot akhir (kg) | Panen kg |
|---|---|---|---|---|---|---|---|---|---|---|
| kohort kolam udang intensif | 3.282.480,00 | 0 × 120 = 0 | 3.282.480,00 | 0×0,03 + 3.282.480,00×0,04 = 131.299,20 | 16.412,40 | 0,00 | 3.134.768,40 | [3.282.480,00 + (0 − 131.299,20 − 16.412,40 − 0,00) × 0,5] × 31 = 99.467.350,20 | 0,005948 | 0,00 × 0,005948 = 0,0000 |
| kohort kolam udang tradisional | 1.366.290,00 | 0 × 12 = 0 | 1.366.290,00 | 0×0,05 + 1.366.290,00×0,05 = 68.314,50 | 0,00 | 194.696,33 | 1.103.279,18 | [1.366.290,00 + (0 − 68.314,50 − 0,00 − 194.696,33) × 0,5] × 31 = 38.278.322,21 | 0,00895 | 194.696,33 × 0,00895 = 1.742,5321 |
| kohort kolam ikan | 0,00 | 20.000 × 5 = 100.000 | 98.000,00 | 100.000×0,02 + 98.000,00×0,05 = 6.900,00 | 0,00 | 0,00 | 93.100,00 | [0,00 + (100.000 − 6.900,00 − 0,00 − 0,00) × 0,5] × 31 = 1.443.050,00 | 0,04875 | 0,00 × 0,04875 = 0,0000 |

Kapasitas ekor-hari: kolam udang intensif 120.900.000; kolam udang tradisional 62.000.000; kolam ikan 2.520.000. Utilisasi = 139.188.722,41 ÷ 185.420.000 = **0,750667**; faktor serap = min(1; 0,750667 ÷ 0,65) = **1**.

Jam orang (K-123a): kolam udang intensif: butuh 1.044,41, tersedia 1.638,00, kurang **0,0000**; kolam udang tradisional: butuh 689,01, tersedia 910,00, kurang **0,0000**; kolam ikan: butuh 505,07, tersedia 364,00, kurang **141,0675**. Upah harian E4 = 141,0675 × 22.000 × 1,05 = **3.258.659,25**.

**Bahan tambak (K-124..K-127).**
| Bahan | Pakai per kohort (int / trad / ikan) | Pakai total | Target | Dibeli | Harga | Pembelian Rp | Harga rata-rata | Stok akhir | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| pakan pelet | 18.031,441 / 4.258,081 / 4.459,025 | 26.748,546 | 26.748,546 × 10 ÷ 31 = 8.628,563 | 25.824,057 | 15.500 | 400.272.889,38 | (143.295.784 + 400.272.889,38) ÷ (9.553,052 + 25.824,057) = 15.364,9826 | 8.628,563 | 132.577.725,16 |
| kapur dan probiotik persiapan | 0,000 / 0,000 / 3.000,000 | 3.000,000 | 3.000,000 × 15 ÷ 31 = 1.451,613 | 2.844,470 | 2.500 | 7.111.175,12 | (4.017.857 + 7.111.175,12) ÷ (1.607,143 + 2.844,470) = 2.500,0000 | 1.451,613 | 3.629.032,26 |
| obat dan kimia tambak | 149,201 / 19,139 / 28,861 | 197,201 | 197,201 × 20 ÷ 31 = 127,227 | 149,748 | 60.000 | 8.984.897,60 | (10.480.768 + 8.984.897,60) ÷ (174,679 + 149,748) = 60.000,0000 | 127,227 | 7.633.594,31 |

Pakan per ekor-hari = FCR × ADG ÷ 1.000, × 1,03; obat = isian per ekor-hari; kapur = luas-dosis ÷ kepadatan per ekor masuk bruto.

**Pool overhead E4 (K-129..K-132).**
| Pool | Nilai pool | Variabel | Tetap | Tetap terserap | Basis |
|---|---|---|---|---|---|
| SDM tidak langsung | 18.905.523,00 | 3.781.104,60 | 15.124.418,40 | 15.124.418,40 | jam orang |
| staf tambak | 28.316.050,00 | 0,00 | 28.316.050,00 | 28.316.050,00 | jam orang |
| penyusutan tambak | 42.493.221,54 | 0,00 | 42.493.221,54 | 42.493.221,54 | luas tebar |
| listrik dan aerasi | 32.851.891,35 | 19.711.134,81 | 13.140.756,54 | 13.140.756,54 | ekor-hari |
| pemeliharaan kolam | 15.226.126,88 | 0,00 | 15.226.126,88 | 15.226.126,88 | luas tebar |
| sanitasi dan biosekuriti | 8.120.601,00 | 3.248.240,40 | 4.872.360,60 | 4.872.360,60 | ekor-hari |
| rumah tangga tambak | 6.090.450,75 | 0,00 | 6.090.450,75 | 6.090.450,75 | jam orang |
| laboratorium kualitas air | 5.075.375,62 | 0,00 | 5.075.375,62 | 5.075.375,62 | panen kg |
| asuransi tambak | 3.045.225,38 | 0,00 | 3.045.225,38 | 3.045.225,38 | ekor-hari |

Pool 1 = SDM TIDAK_LANGSUNG 75.622.092,00 × 0,25; pool 2 = SDM STAF_PABRIK 113.264.200,00 × 0,25; pool 3 = penyusutan PABRIK 169.972.886,16 × 0,25; pool 4 = 32.364.000 × 1,015075125. Bagian mengikuti kegiatan: listrik 0,06 × 139.188.722,41 × 1,015075125 = 8.477.220,59; sanitasi 0,03 × ... = 4.238.610,29. Beban kapasitas menganggur E4 = Σ tetap × (1 − faktor serap) = **0,00**.

**Biaya kohort dan aset biologis (K-133..K-135).** Upah langsung E4 = SDM LANGSUNG 835.893.621,05 × 0,25 = 208.973.405,26, dibagi menurut jam orang.
| Kohort | Bahan | Upah langsung | Overhead | Biaya kohort | Benur | Biaya tersedia | Biaya per ekor | Beban kematian | Biaya dipanen | Aset biologis akhir | Jual ekor dibuang |
|---|---|---|---|---|---|---|---|---|---|---|---|
| kohort kolam udang intensif | 286.004.842,10 | 97.500.485,94 | 56.329.768,79 + 9.087.014,96 = 65.416.783,76 | 448.922.111,80 | 0,00 | 406.337.401,90 + 0,00 + 448.922.111,80 = 855.259.513,70 | ÷ (3.282.480,00 + 0) = 260,552848 | 38.486.678,12 | 0,00 | 816.772.835,58 | 2.967.677,04 |
| kohort kolam udang tradisional | 66.573.683,33 | 64.322.413,50 | 33.590.240,98 + 3.496.983,54 = 37.087.224,52 | 167.983.321,35 | 0,00 | 394.928.734,12 + 0,00 + 167.983.321,35 = 562.912.055,47 | ÷ (1.366.290,00 + 0) = 412,000421 | 28.145.602,77 | 80.214.967,90 | 454.551.484,79 | 0,00 |
| kohort kolam ikan | 77.744.493,76 | 47.150.505,82 | 70.204.455,74 + 131.832,37 = 70.336.288,11 | 195.231.287,69 | 45.000.000,00 | 0,00 + 45.000.000,00 + 195.231.287,69 = 240.231.287,69 | ÷ (0,00 + 100.000) = 2402,312877 | 16.575.958,85 | 0,00 | 223.655.328,84 | 0,00 |

**Persediaan hasil panen dan pendapatan (K-136a, K-136b, K-110..K-113).**
| Produk | Stok awal | Kg masuk | Target | Susut | Volume jual | Biaya rata-rata (= harga transfer) | Beban pokok | Beban susut | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| udang panen segar | 0,000 | 1.725,107 | 55,649 | 0,000 | 0,000 + 1.725,107 − 55,649 − 0,000 = 1.669,458 | (0,00 + 80.214.967,90) ÷ (0,000 + 1.725,107) = 46.498,5521 | 77.627.388,29 | 0,00 | 2.587.579,61 |
| ikan panen segar | 1.011,982 | 0,000 | 0,000 | 20,240 | 1.011,982 + 0,000 − 0,000 − 20,240 = 991,742 | (21.021.512,29 + 0,00) ÷ (1.011,982 + 0,000) = 20.772,6230 | 20.601.082,04 | 420.430,25 | 0,00 |

| Produk | Kanal | Kg | Harga | Kotor | Potongan | Neto |
|---|---|---|---|---|---|---|
| udang panen segar | pabrik pengolahan sendiri | 1.386,4843 | 46.498,5521 | 64.469.511,00 | 0,00 | 64.469.511,00 |
| udang panen segar | pasar segar dan pengepul | 282,9739 | 70.000,0000 | 19.808.173,98 | 198.081,74 | 19.610.092,24 |
| ikan panen segar | pabrik pengolahan sendiri | 866,4883 | 20.772,6230 | 17.999.235,35 | 0,00 | 17.999.235,35 |
| ikan panen segar | pasar segar dan pengepul | 125,2536 | 26.000,0000 | 3.256.594,70 | 32.565,95 | 3.224.028,75 |

Penjualan internal = **82.468.746,35**. Beban pokok E4 = hasil 98.228.470,34 + menganggur 0,00 + kematian 83.208.239,74 + susut 420.430,25 = **181.857.140,32**. Pembelian E4 = bahan 416.368.962,09 + benur 45.000.000,00. Overhead tunai E4 (pool 4–9 + kegiatan) = 83.125.501,85.

## 4. Engine pabrik (E3) per bulan

### Januari 2027 (E3)

**Rencana barang jadi dan alur massa (K-23, K-21).**
| Produk | Stok awal | Jual | Target | Dihapus | Produksi | Stok akhir | Kg masuk cuci / sortir / beku / glazing |
|---|---|---|---|---|---|---|---|
| udang beku headless ukuran besar | 21.000,000 | 32.000 | 27.500 × 20 ÷ 31 = 17.741,935 | 42,000 | 32.000 + 17.741,935 + 42,000 − 21.000,000 = 28.783,935 | 17.741,935 | 45.273,802 / 29.427,971 / 29.280,831 / 28.841,619 |
| udang beku headless ukuran kecil | 13.000,000 | 20.000 | 17.000 × 20 ÷ 31 = 10.967,742 | 26,000 | 20.000 + 10.967,742 + 26,000 − 13.000,000 = 17.993,742 | 10.967,742 | 29.200,554 / 18.396,349 / 18.304,367 / 18.029,802 |
| udang beku kupas | 7.000,000 | 11.000 | 9.800 × 20 ÷ 31 = 6.322,581 | 14,000 | 11.000 + 6.322,581 + 14,000 − 7.000,000 = 10.336,581 | 6.322,581 | 19.214,291 / 10.567,860 / 10.515,021 / 10.357,295 |
| fillet ikan beku | 3.500,000 | 7.000 | 8.000 × 15 ÷ 31 = 3.870,968 | 7,000 | 7.000 + 3.870,968 + 7,000 − 3.500,000 = 7.377,968 | 3.870,968 | 17.959,639 / 7.543,048 / 7.505,333 / 7.392,753 |

**Jam dan shift (K-20, K-22, K-22a, K-31).**
| Tahap | Jam tersedia shift dasar | Jam mesin | Utilisasi | Jam orang | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|
| cuci dan potong kepala atau kupas | 363,75 | 0,0000 | 0 | 12.516,1463 | 0 | 0,00 |
| sortir ukuran | 360,00 | 26,3741 | 0,073261 | 681,0589 | 0 | 0,00 |
| pembekuan | 352,50 | 275,5433 | 0,781683 | 262,4222 | 0 | 0,00 |
| glazing dan kemas | 360,00 | 77,5458 | 0,215405 | 775,4576 | 0 | 0,00 |

Utilisasi penentu 0,781683; faktor serap = min(1; 0,781683 ÷ 0,85) = **0,919627**. Upah harian dan borongan E3 = (jam orang sortir 681,0589 × 22.000 + borongan 62.422.016,40) × 1,05 = **81.275.577,40**.

**Produk ikutan (K-23a, K-23b, K-15).**
| Jenis | Stok awal | Terbentuk | Target | Terjual | NRV/kg | Rata-rata/kg | Beban pokok | Pendapatan | Beban olah | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| kepala dan kulit udang | 5.000,000 | 33.422,693 | 4.154,266 | 34.268,427 | 4.050 | 4.043,4934 | 138.564.159,69 | 154.207.921,84 | 15.420.792,18 | 16.797.748,05 |
| tulang dan kepala ikan | 1.000,000 | 9.877,802 | 1.056,544 | 9.821,258 | 2.250 | 2.245,4035 | 22.052.686,82 | 24.553.144,89 | 2.455.314,49 | 2.372.366,76 |

**Bahan pabrik (K-24..K-27).**
| Bahan | Pakai | Target | Dibeli | Harga | Pembelian Rp | Harga rata-rata | Stok akhir | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| udang segar tambak sendiri | 51.528,7552 | 0,0000 | 51.528,7552 | 44.407,7858 | 2.288.277.923,31 | 44.407,7858 | 0,0000 | 0,00 |
| udang segar pemasok | 42.159,8906 | 3.820,4615 | 42.980,3522 | 79.591,8367 | 3.420.885.171,64 | 79.592,3693 | 3.820,4615 | 304.079.584,26 |
| ikan segar tambak sendiri | 14.367,7114 | 0,0000 | 14.367,7114 | 19.952,8777 | 286.677.188,07 | 19.952,8777 | 0,0000 | 0,00 |
| ikan segar pemasok | 3.591,9279 | 64,0329 | 3.055,9608 | 23.711,3402 | 72.460.926,18 | 23.709,4791 | 64,0329 | 1.518.187,84 |
| karton dan kemasan | 6.513,7148 | 6.631,8725 | 5.145,5873 | 12.000,0000 | 61.747.047,98 | 12.000,0000 | 6.631,8725 | 79.582.470,30 |
| air dan es glazing | 8.279,9235 | 678,3511 | 3.958,2745 | 400,0000 | 1.583.309,81 | 400,0000 | 678,3511 | 271.340,42 |

**Pool overhead E3 (K-29..K-32).**
| Pool | Nilai pool | Variabel | Tetap | Tetap terserap |
|---|---|---|---|---|
| SDM tidak langsung | 56.716.569,00 | 11.343.313,80 | 45.373.255,20 | 41.726.482,47 |
| staf pabrik | 84.948.150,00 | 0,00 | 84.948.150,00 | 78.120.634,63 |
| penyusutan pabrik | 81.250.000,00 | 0,00 | 81.250.000,00 | 74.719.715,07 |
| listrik pabrik | 35.175.000,00 | 21.105.000,00 | 14.070.000,00 | 12.939.155,58 |
| air dan utilitas | 12.060.000,00 | 6.030.000,00 | 6.030.000,00 | 5.545.352,39 |
| pemeliharaan mesin | 15.075.000,00 | 6.030.000,00 | 9.045.000,00 | 8.318.028,59 |
| pemeliharaan bangunan | 5.025.000,00 | 0,00 | 5.025.000,00 | 4.621.126,99 |
| rumah tangga pabrik | 6.030.000,00 | 0,00 | 6.030.000,00 | 5.545.352,39 |
| mutu dan sanitasi | 18.090.000,00 | 5.427.000,00 | 12.663.000,00 | 11.645.240,02 |
| asuransi pabrik | 4.020.000,00 | 0,00 | 4.020.000,00 | 3.696.901,59 |

Bagian mengikuti kegiatan: listrik pabrik 15.254.419,52; air dan utilitas 3.813.604,88; pemeliharaan mesin 5.720.407,32 (tarif × jam mesin 379,4632 × 1,005). Beban kapasitas menganggur E3 = **21.576.415,46**. Upah langsung E3 = SDM LANGSUNG × 0,75 = 619.470.883,88.

**Biaya produksi, barang jadi, beban pokok (K-33..K-37).**
| Produk | Bahan | Upah | Energi | Overhead | Kredit ikutan | Biaya produksi | Biaya selesai | Biaya per kg | Beban pokok | Susut cold | Saldo jadi akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| udang beku headless ukuran besar | 2.763.523.219,90 | 210.281.350,29 | 27.860.527,77 | 128.401.983,89 | 60.508.435,85 | 3.069.558.646,01 | 3.069.558.646,01 + 110.000.000,00 − 99.018.020,84 = 3.080.540.625,18 | (2.583.000.000,00 + 3.080.540.625,18) ÷ (21.000,000 + 28.783,935) = 113.762,4129 | 3.640.397.213,36 | 4.778.021,34 | 2.018.365.390,47 |
| udang beku headless ukuran kecil | 1.781.875.645,67 | 161.988.043,87 | 17.442.676,94 | 87.200.350,82 | 41.391.784,77 | 2.007.114.932,52 | 2.007.114.932,52 + 70.000.000,00 − 64.745.642,98 = 2.012.369.289,54 | (1.261.000.000,00 + 2.012.369.289,54) ÷ (13.000,000 + 17.993,742) = 105.613,8783 | 2.112.277.566,45 | 2.745.960,84 | 1.158.345.762,25 |
| udang beku kupas | 1.170.757.337,81 | 145.622.123,41 | 10.091.130,22 | 62.187.435,69 | 33.461.687,12 | 1.355.196.340,01 | 1.355.196.340,01 + 45.000.000,00 − 43.716.010,97 = 1.356.480.329,04 | (994.000.000,00 + 1.356.480.329,04) ÷ (7.000,000 + 10.336,581) = 135.579,2343 | 1.491.371.577,17 | 1.898.109,28 | 857.210.642,59 |
| fillet ikan beku | 381.043.780,78 | 101.579.366,30 | 7.326.492,65 | 43.811.964,86 | 22.225.053,59 | 511.536.551,01 | 511.536.551,01 + 15.000.000,00 − 16.501.179,06 = 510.035.371,94 | (192.500.000,00 + 510.035.371,94) ÷ (3.500,000 + 7.377,968) = 64.583,3292 | 452.083.304,55 | 452.083,30 | 249.999.984,08 |

| Produk | Kanal | Kg | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|---|
| udang beku headless ukuran besar | pembeli ekspor | 28.000 | 4.704.000.000,00 | 70.560.000,00 | 23.520.000,00 | 0,00 | 4.609.920.000,00 |
| udang beku headless ukuran besar | distributor dalam negeri | 4.000 | 620.000.000,00 | 18.600.000,00 | 0,00 | 3.007.000,00 | 598.393.000,00 |
| udang beku headless ukuran kecil | pembeli ekspor | 14.000 | 2.044.000.000,00 | 30.660.000,00 | 10.220.000,00 | 0,00 | 2.003.120.000,00 |
| udang beku headless ukuran kecil | distributor dalam negeri | 6.000 | 828.000.000,00 | 24.840.000,00 | 0,00 | 4.015.800,00 | 799.144.200,00 |
| udang beku kupas | pembeli ekspor | 9.000 | 1.710.000.000,00 | 25.650.000,00 | 0,00 | 0,00 | 1.684.350.000,00 |
| udang beku kupas | distributor dalam negeri | 2.000 | 356.000.000,00 | 10.680.000,00 | 0,00 | 1.726.600,00 | 343.593.400,00 |
| fillet ikan beku | pembeli ekspor | 4.000 | 328.000.000,00 | 4.920.000,00 | 0,00 | 0,00 | 323.080.000,00 |
| fillet ikan beku | distributor dalam negeri | 3.000 | 228.000.000,00 | 6.840.000,00 | 0,00 | 1.105.800,00 | 220.054.200,00 |

Beban pokok E3 = produk 7.696.129.661,53 + menganggur 21.576.415,46 + susut cold 9.874.174,76 + ikutan 160.616.846,51 = **7.888.197.098,27**. Overhead tunai E3 = pool 4–10 + kegiatan 120.263.431,73 + energi 62.720.827,57.

### Februari 2027 (E3)

**Rencana barang jadi dan alur massa (K-23, K-21).**
| Produk | Stok awal | Jual | Target | Dihapus | Produksi | Stok akhir | Kg masuk cuci / sortir / beku / glazing |
|---|---|---|---|---|---|---|---|
| udang beku headless ukuran besar | 17.741,935 | 27.500 | 38.000 × 20 ÷ 28 = 27.142,857 | 35,484 | 27.500 + 27.142,857 + 35,484 − 17.741,935 = 36.936,406 | 27.142,857 | 58.096,694 / 37.762,851 / 37.574,037 / 37.010,426 |
| udang beku headless ukuran kecil | 10.967,742 | 17.000 | 23.500 × 20 ÷ 28 = 16.785,714 | 21,935 | 17.000 + 16.785,714 + 21,935 − 10.967,742 = 22.839,908 | 16.785,714 | 37.064,995 / 23.350,947 / 23.234,192 / 22.885,679 |
| udang beku kupas | 6.322,581 | 9.800 | 14.000 × 20 ÷ 28 = 10.000,000 | 12,645 | 9.800 + 10.000,000 + 12,645 − 6.322,581 = 13.490,065 | 10.000,000 | 25.076,186 / 13.791,902 / 13.722,943 / 13.517,099 |
| fillet ikan beku | 3.870,968 | 8.000 | 7.500 × 15 ÷ 28 = 4.017,857 | 7,742 | 8.000 + 4.017,857 + 7,742 − 3.870,968 = 8.154,631 | 4.017,857 | 19.850,214 / 8.337,090 / 8.295,404 / 8.170,973 |

**Jam dan shift (K-20, K-22, K-22a, K-31).**
| Tahap | Jam tersedia shift dasar | Jam mesin | Utilisasi | Jam orang | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|
| cuci dan potong kepala atau kupas | 334,65 | 0,0000 | 0 | 15.700,0674 | 0 | 0,00 |
| sortir ukuran | 331,20 | 33,2971 | 0,100535 | 862,4556 | 0 | 0,00 |
| pembekuan | 324,30 | 347,8716 | 1,072685 | 331,3063 | 1 | 31.500.000,00 |
| glazing dan kemas | 331,20 | 97,9010 | 0,295595 | 979,0101 | 0 | 0,00 |

Utilisasi penentu 1,072685; faktor serap = min(1; 1,072685 ÷ 0,85) = **1**. Upah harian dan borongan E3 = (jam orang sortir 862,4556 × 22.000 + borongan 78.807.383,52) × 1,05 = **102.670.477,41**.

**Produk ikutan (K-23a, K-23b, K-15).**
| Jenis | Stok awal | Terbentuk | Target | Terjual | NRV/kg | Rata-rata/kg | Beban pokok | Pendapatan | Beban olah | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| kepala dan kulit udang | 4.154,266 | 42.927,417 | 4.421,319 | 42.660,364 | 4.050 | 4.049,4259 | 172.749.984,35 | 191.971.640,07 | 19.197.164,01 | 17.903.803,87 |
| tulang dan kepala ikan | 1.056,544 | 10.917,618 | 1.021,218 | 10.952,943 | 2.250 | 2.249,5944 | 24.639.679,16 | 27.382.357,11 | 2.738.235,71 | 2.297.327,18 |

**Bahan pabrik (K-24..K-27).**
| Bahan | Pakai | Target | Dibeli | Harga | Pembelian Rp | Harga rata-rata | Stok akhir | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| udang segar tambak sendiri | 1.803,5681 | 0,0000 | 1.803,5681 | 44.407,7858 | 80.092.467,06 | 44.407,7858 | 0,0000 | 0,00 |
| udang segar pemasok | 118.434,3071 | 4.076,9240 | 118.690,7695 | 79.591,8367 | 9.446.816.350,39 | 79.591,8533 | 4.076,9240 | 324.489.935,31 |
| ikan segar tambak sendiri | 17.865,1924 | 0,0000 | 17.865,1924 | 20.772,6230 | 371.106.907,52 | 20.772,6230 | 0,0000 | 0,00 |
| ikan segar pemasok | 1.985,0214 | 587,9742 | 2.508,9627 | 23.711,3402 | 59.490.867,04 | 23.711,2939 | 587,9742 | 13.941.629,55 |
| karton dan kemasan | 8.223,5219 | 6.989,5764 | 8.581,2258 | 12.000,0000 | 102.974.709,70 | 12.000,0000 | 6.989,5764 | 83.874.916,82 |
| air dan es glazing | 10.514,4415 | 717,3811 | 10.553,4715 | 400,0000 | 4.221.388,62 | 400,0000 | 717,3811 | 286.952,46 |

**Pool overhead E3 (K-29..K-32).**
| Pool | Nilai pool | Variabel | Tetap | Tetap terserap |
|---|---|---|---|---|
| SDM tidak langsung | 56.716.569,00 | 11.343.313,80 | 45.373.255,20 | 45.373.255,20 |
| staf pabrik | 84.948.150,00 | 0,00 | 84.948.150,00 | 84.948.150,00 |
| penyusutan pabrik | 127.479.664,62 | 0,00 | 127.479.664,62 | 127.479.664,62 |
| listrik pabrik | 35.350.875,00 | 21.210.525,00 | 14.140.350,00 | 14.140.350,00 |
| air dan utilitas | 12.120.300,00 | 6.060.150,00 | 6.060.150,00 | 6.060.150,00 |
| pemeliharaan mesin | 15.150.375,00 | 6.060.150,00 | 9.090.225,00 | 9.090.225,00 |
| pemeliharaan bangunan | 5.050.125,00 | 0,00 | 5.050.125,00 | 5.050.125,00 |
| rumah tangga pabrik | 6.060.150,00 | 0,00 | 6.060.150,00 | 6.060.150,00 |
| mutu dan sanitasi | 18.180.450,00 | 5.454.135,00 | 12.726.315,00 | 12.726.315,00 |
| asuransi pabrik | 4.040.100,00 | 0,00 | 4.040.100,00 | 4.040.100,00 |

Bagian mengikuti kegiatan: listrik pabrik 19.354.896,94; air dan utilitas 4.838.724,23; pemeliharaan mesin 7.258.086,35 (tarif × jam mesin 479,0697 × 1,010025). Beban kapasitas menganggur E3 = **0,00**. Upah langsung E3 = SDM LANGSUNG × 0,75 = 651.773.026,06.

**Biaya produksi, barang jadi, beban pokok (K-33..K-37).**
| Produk | Bahan | Upah | Energi | Overhead | Kredit ikutan | Biaya produksi | Biaya selesai | Biaya per kg | Beban pokok | Susut cold | Saldo jadi akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| udang beku headless ukuran besar | 4.639.803.763,68 | 226.124.286,47 | 35.930.218,49 | 163.521.753,53 | 77.646.231,72 | 4.987.733.790,45 | 4.987.733.790,45 + 99.018.020,84 − 178.133.349,66 = 4.908.618.461,63 | (2.018.365.390,47 + 4.908.618.461,63) ÷ (17.741,935 + 36.936,406) = 126.686,0648 | 3.483.866.781,63 | 4.495.311,98 | 3.438.621.758,49 |
| udang beku headless ukuran kecil | 2.959.462.879,31 | 172.304.974,43 | 22.251.129,35 | 108.697.984,51 | 52.539.630,32 | 3.210.177.337,27 | 3.210.177.337,27 + 64.745.642,98 − 114.649.190,62 = 3.160.273.789,64 | (1.158.345.762,25 + 3.160.273.789,64) ÷ (10.967,742 + 22.839,908) = 127.740,8983 | 2.171.595.271,56 | 2.802.058,41 | 2.144.222.221,92 |
| udang beku kupas | 1.999.947.137,85 | 159.259.916,63 | 13.235.580,73 | 77.747.999,22 | 43.670.178,14 | 2.206.520.456,30 | 2.206.520.456,30 + 43.716.010,97 − 78.804.302,01 = 2.171.432.165,26 | (857.210.642,59 + 2.171.432.165,26) ÷ (6.322,581 + 13.490,065) = 152.864,1321 | 1.498.068.494,91 | 1.932.991,61 | 1.528.641.321,34 |
| fillet ikan beku | 428.347.058,17 | 94.083.848,53 | 8.138.226,25 | 46.580.728,89 | 24.564.639,58 | 552.585.222,25 | 552.585.222,25 + 16.501.179,06 − 19.735.186,51 = 549.351.214,81 | (249.999.984,08 + 549.351.214,81) ÷ (3.870,968 + 8.154,631) = 66.470,8006 | 531.766.405,10 | 514.612,65 | 267.070.181,13 |

| Produk | Kanal | Kg | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|---|
| udang beku headless ukuran besar | pembeli ekspor | 24.000 | 4.032.000.000,00 | 60.480.000,00 | 20.160.000,00 | 0,00 | 3.951.360.000,00 |
| udang beku headless ukuran besar | distributor dalam negeri | 3.500 | 542.500.000,00 | 16.275.000,00 | 0,00 | 2.631.125,00 | 523.593.875,00 |
| udang beku headless ukuran kecil | pembeli ekspor | 12.000 | 1.752.000.000,00 | 26.280.000,00 | 8.760.000,00 | 0,00 | 1.716.960.000,00 |
| udang beku headless ukuran kecil | distributor dalam negeri | 5.000 | 690.000.000,00 | 20.700.000,00 | 0,00 | 3.346.500,00 | 665.953.500,00 |
| udang beku kupas | pembeli ekspor | 8.000 | 1.520.000.000,00 | 22.800.000,00 | 0,00 | 0,00 | 1.497.200.000,00 |
| udang beku kupas | distributor dalam negeri | 1.800 | 320.400.000,00 | 9.612.000,00 | 0,00 | 1.553.940,00 | 309.234.060,00 |
| fillet ikan beku | pembeli ekspor | 4.500 | 369.000.000,00 | 5.535.000,00 | 0,00 | 0,00 | 363.465.000,00 |
| fillet ikan beku | distributor dalam negeri | 3.500 | 266.000.000,00 | 7.980.000,00 | 0,00 | 1.290.100,00 | 256.729.900,00 |

Beban pokok E3 = produk 7.685.296.953,20 + menganggur 0,00 + susut cold 9.744.974,65 + ikutan 197.389.663,52 = **7.892.431.591,37**. Overhead tunai E3 = pool 4–10 + kegiatan 127.404.082,53 + energi 79.555.154,82.

### Maret 2027 (E3)

**Rencana barang jadi dan alur massa (K-23, K-21).**
| Produk | Stok awal | Jual | Target | Dihapus | Produksi | Stok akhir | Kg masuk cuci / sortir / beku / glazing |
|---|---|---|---|---|---|---|---|
| udang beku headless ukuran besar | 27.142,857 | 38.000 | 38.000 × 20 ÷ 31 = 24.516,129 | 54,286 | 38.000 + 24.516,129 + 54,286 − 27.142,857 = 35.427,558 | 24.516,129 | 55.723,451 / 36.220,243 / 36.039,142 / 35.498,555 |
| udang beku headless ukuran kecil | 16.785,714 | 23.500 | 23.500 × 20 ÷ 31 = 15.161,290 | 33,571 | 23.500 + 15.161,290 + 33,571 − 16.785,714 = 21.909,147 | 15.161,290 | 35.554,541 / 22.399,361 / 22.287,364 / 21.953,054 |
| udang beku kupas | 10.000,000 | 14.000 | 14.000 × 20 ÷ 31 = 9.032,258 | 20,000 | 14.000 + 9.032,258 + 20,000 − 10.000,000 = 13.052,258 | 9.032,258 | 24.262,364 / 13.344,300 / 13.277,579 / 13.078,415 |
| fillet ikan beku | 4.017,857 | 7.500 | 7.500 × 15 ÷ 31 = 3.629,032 | 8,036 | 7.500 + 3.629,032 + 8,036 − 4.017,857 = 7.119,211 | 3.629,032 | 17.329,767 / 7.278,502 / 7.242,109 / 7.133,478 |

**Jam dan shift (K-20, K-22, K-22a, K-31).**
| Tahap | Jam tersedia shift dasar | Jam mesin | Utilisasi | Jam orang | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|
| cuci dan potong kepala atau kupas | 378,30 | 0,0000 | 0 | 14.887,6603 | 0 | 0,00 |
| sortir ukuran | 374,40 | 31,6970 | 0,084661 | 822,6658 | 0 | 0,00 |
| pembekuan | 366,60 | 331,1540 | 0,903312 | 315,3848 | 0 | 0,00 |
| glazing dan kemas | 374,40 | 93,1962 | 0,248921 | 931,9620 | 0 | 0,00 |

Utilisasi penentu 0,903312; faktor serap = min(1; 0,903312 ÷ 0,85) = **1**. Upah harian dan borongan E3 = (jam orang sortir 822,6658 × 22.000 + borongan 75.020.150,82) × 1,05 = **97.774.737,80**.

**Produk ikutan (K-23a, K-23b, K-15).**
| Jenis | Stok awal | Terbentuk | Target | Terjual | NRV/kg | Rata-rata/kg | Beban pokok | Pendapatan | Beban olah | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| kepala dan kulit udang | 4.421,319 | 41.265,645 | 3.993,449 | 41.693,514 | 4.050 | 4.049,9444 | 168.856.415,83 | 187.620.813,65 | 18.762.081,36 | 16.173.248,49 |
| tulang dan kepala ikan | 1.021,218 | 9.531,372 | 922,391 | 9.630,199 | 2.250 | 2.249,9608 | 21.667.570,15 | 24.075.497,92 | 2.407.549,79 | 2.075.343,09 |

**Bahan pabrik (K-24..K-27).**
| Bahan | Pakai | Target | Dibeli | Harga | Pembelian Rp | Harga rata-rata | Stok akhir | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| udang segar tambak sendiri | 1.386,4843 | 0,0000 | 1.386,4843 | 46.498,5521 | 64.469.511,00 | 46.498,5521 | 0,0000 | 0,00 |
| udang segar pemasok | 114.153,8714 | 3.682,3829 | 113.759,3303 | 81.632,6531 | 9.286.475.946,02 | 81.562,0450 | 3.682,3829 | 300.342.683,79 |
| ikan segar tambak sendiri | 866,4883 | 0,0000 | 866,4883 | 20.772,6230 | 17.999.235,35 | 20.772,6230 | 0,0000 | 0,00 |
| ikan segar pemasok | 16.463,2782 | 531,0735 | 16.406,3775 | 23.711,3402 | 389.017.197,45 | 23.711,3386 | 531,0735 | 12.592.463,34 |
| karton dan kemasan | 7.828,3256 | 6.313,1658 | 7.151,9150 | 12.000,0000 | 85.822.979,41 | 12.000,0000 | 6.313,1658 | 75.757.989,39 |
| air dan es glazing | 10.043,3359 | 647,9572 | 9.973,9120 | 400,0000 | 3.989.564,78 | 400,0000 | 647,9572 | 259.182,86 |

**Pool overhead E3 (K-29..K-32).**
| Pool | Nilai pool | Variabel | Tetap | Tetap terserap |
|---|---|---|---|---|
| SDM tidak langsung | 56.716.569,00 | 11.343.313,80 | 45.373.255,20 | 45.373.255,20 |
| staf pabrik | 84.948.150,00 | 0,00 | 84.948.150,00 | 84.948.150,00 |
| penyusutan pabrik | 127.479.664,62 | 0,00 | 127.479.664,62 | 127.479.664,62 |
| listrik pabrik | 35.527.629,38 | 21.316.577,62 | 14.211.051,75 | 14.211.051,75 |
| air dan utilitas | 12.180.901,50 | 6.090.450,75 | 6.090.450,75 | 6.090.450,75 |
| pemeliharaan mesin | 15.226.126,88 | 6.090.450,75 | 9.135.676,12 | 9.135.676,12 |
| pemeliharaan bangunan | 5.075.375,62 | 0,00 | 5.075.375,62 | 5.075.375,62 |
| rumah tangga pabrik | 6.090.450,75 | 0,00 | 6.090.450,75 | 6.090.450,75 |
| mutu dan sanitasi | 18.271.352,25 | 5.481.405,67 | 12.789.946,57 | 12.789.946,57 |
| asuransi pabrik | 4.060.300,50 | 0,00 | 4.060.300,50 | 4.060.300,50 |

Bagian mengikuti kegiatan: listrik pabrik 18.516.885,84; air dan utilitas 4.629.221,46; pemeliharaan mesin 6.943.832,19 (tarif × jam mesin 456,0472 × 1,015075125). Beban kapasitas menganggur E3 = **0,00**. Upah langsung E3 = SDM LANGSUNG × 0,75 = 626.920.215,79.

**Biaya produksi, barang jadi, beban pokok (K-33..K-37).**
| Produk | Bahan | Upah | Energi | Overhead | Kredit ikutan | Biaya produksi | Biaya selesai | Biaya per kg | Beban pokok | Susut cold | Saldo jadi akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| udang beku headless ukuran besar | 4.566.016.551,40 | 219.875.573,27 | 34.634.785,55 | 164.508.803,88 | 74.474.392,07 | 4.910.561.322,03 | 4.910.561.322,03 + 178.133.349,66 − 158.405.203,94 = 4.930.289.467,75 | (3.438.621.758,49 + 4.930.289.467,75) ÷ (27.142,857 + 35.427,558) = 133.751,8899 | 5.082.571.817,46 | 7.260.816,88 | 3.279.078.591,91 |
| udang beku headless ukuran kecil | 2.912.713.910,46 | 167.560.689,71 | 21.451.084,40 | 109.402.397,79 | 50.398.561,88 | 3.160.729.520,46 | 3.160.729.520,46 + 114.649.190,62 − 101.959.016,79 = 3.173.419.694,29 | (2.144.222.221,92 + 3.173.419.694,29) ÷ (16.785,714 + 21.909,147) = 137.425,0140 | 3.229.487.827,98 | 4.613.554,04 | 2.083.540.534,18 |
| udang beku kupas | 1.985.438.427,15 | 156.214.485,03 | 12.870.063,46 | 78.979.321,88 | 42.252.906,50 | 2.191.249.391,03 | 2.191.249.391,03 + 78.804.302,01 − 70.685.464,23 = 2.199.368.228,81 | (1.528.641.321,34 + 2.199.368.228,81) ÷ (10.000,000 + 13.052,258) = 161.719,9295 | 2.264.079.013,69 | 3.234.398,59 | 1.460.696.137,87 |
| fillet ikan beku | 417.246.659,76 | 83.269.467,78 | 7.140.413,20 | 42.775.936,43 | 21.445.586,06 | 528.986.891,11 | 528.986.891,11 + 19.735.186,51 − 17.064.093,26 = 531.657.984,36 | (267.070.181,13 + 531.657.984,36) ÷ (4.017,857 + 7.119,211) = 71.717,9932 | 537.884.949,26 | 576.305,30 | 260.266.910,93 |

| Produk | Kanal | Kg | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|---|
| udang beku headless ukuran besar | pembeli ekspor | 33.000 | 5.544.000.000,00 | 83.160.000,00 | 27.720.000,00 | 0,00 | 5.433.120.000,00 |
| udang beku headless ukuran besar | distributor dalam negeri | 5.000 | 775.000.000,00 | 23.250.000,00 | 0,00 | 3.758.750,00 | 747.991.250,00 |
| udang beku headless ukuran kecil | pembeli ekspor | 16.500 | 2.409.000.000,00 | 36.135.000,00 | 12.045.000,00 | 0,00 | 2.360.820.000,00 |
| udang beku headless ukuran kecil | distributor dalam negeri | 7.000 | 966.000.000,00 | 28.980.000,00 | 0,00 | 4.685.100,00 | 932.334.900,00 |
| udang beku kupas | pembeli ekspor | 11.500 | 2.185.000.000,00 | 32.775.000,00 | 0,00 | 0,00 | 2.152.225.000,00 |
| udang beku kupas | distributor dalam negeri | 2.500 | 445.000.000,00 | 13.350.000,00 | 0,00 | 2.158.250,00 | 429.491.750,00 |
| fillet ikan beku | pembeli ekspor | 4.500 | 369.000.000,00 | 5.535.000,00 | 0,00 | 0,00 | 363.465.000,00 |
| fillet ikan beku | distributor dalam negeri | 3.000 | 228.000.000,00 | 6.840.000,00 | 0,00 | 1.105.800,00 | 220.054.200,00 |

Beban pokok E3 = produk 11.114.023.608,39 + menganggur 0,00 + susut cold 15.685.074,82 + ikutan 190.523.985,99 = **11.320.232.669,19**. Overhead tunai E3 = pool 4–10 + kegiatan 126.522.076,36 + energi 76.096.346,60.

## 5. Lapis umum per bulan

### Januari 2027

| Kelompok | Dasar upah | Gaji (× (1+lembur)) | Upah harian | THR | BPJS | Biaya SDM | Utang gaji | Utang BPJS | THR akhir |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 3.780.000 | 590.436.000,00 | 91.100.954,50 | 44.730.000,00 | 54.964.224,00 | 825.961.178,50 | 109.925.315,24 | 17.730.394,84 | 424.730.000,00 |
| TIDAK_LANGSUNG | 4.095.000 | 60.196.500,00 | 0,00 | 4.777.500,00 | 5.870.592,00 | 75.622.092,00 | 9.709.112,90 | 1.893.739,35 | 44.777.500,00 |
| STAF_PABRIK | 8.925.000 | 89.250.000,00 | 0,00 | 7.437.500,00 | 9.139.200,00 | 113.264.200,00 | 14.395.161,29 | 2.948.129,03 | 67.437.500,00 |
| JUAL | 7.350.000 | 44.100.000,00 | 0,00 | 3.675.000,00 | 4.515.840,00 | 55.965.840,00 | 7.112.903,23 | 1.456.722,58 | 30.675.000,00 |
| UMUM | 11.550.000 | 92.400.000,00 | 0,00 | 7.700.000,00 | 9.213.760,00 | 117.013.760,00 | 14.903.225,81 | 2.972.180,65 | 62.700.000,00 |

Upah harian LANGSUNG = E3 81.275.577,40 + shift 0,00 + E4 9.825.377,10 = 91.100.954,50.

| Langkah | Hitungan | Nilai |
|---|---|---|
| Pendapatan bersih | neto kanal 14.513.994.988,94 + ikutan 178.761.066,73 + ekor dibuang 11.185.224,00 − internal 2.574.955.111,38 | 12.128.986.168,29 |
| Beban pokok | E3 7.888.197.098,27 + E4 3.622.504.948,30 − internal 2.574.955.111,38 | 8.935.746.935,19 |
| Laba kotor | pendapatan − beban pokok | 3.193.239.233,10 |
| Beban penjualan | kirim 117.550.249,02 + komisi 86.204.700,00 + promosi 20.100.000,00 + listing 15.000.000,00 + SDM JUAL 55.965.840,00 + penyusutan JUAL 8.437.500,00 + kerugian piutang 10.321.571,07 + olah ikutan 17.876.106,67 | 331.455.966,76 |
| Beban umum | beban umum tunai 43.215.000,00 + SDM UMUM 117.013.760,00 + penyusutan UMUM 3.333.333,33 + imbalan 12.000.000,00 + amortisasi 7.500.000,00 | 183.062.093,33 |
| Lain-lain | laba pelepasan 0,00 + input 0,00 | 0,00 |
| Laba usaha | laba kotor − beban penjualan − beban umum + lain-lain | 2.678.721.173,01 |
| Penyusutan total | register 120.104.166,67 + hak guna 0,00 | 120.104.166,67 |
| EBITDA | laba usaha + penyusutan total | 2.798.825.339,67 |
| Beban keuangan | bunga KI 55.000.000,00 + bunga RK 16.250.000,00 + bunga sewa 0,00 − pendapatan bunga 1.500.000,00 | 69.750.000,00 |
| Laba sebelum pajak | laba usaha − beban keuangan | 2.608.971.173,01 |
| PPh tahun berjalan | max(0; 2.613.971.173,01) × 22% | 575.073.658,06 |
| Beban PPh bulan ini | PPh tahun berjalan − bulan lalu | 575.073.658,06 |
| Laba bersih | laba sebelum pajak − pajak | 2.033.897.514,95 |
| PPN keluaran | (distributor 1.961.184.800,00 + sampingan 189.946.290,73) × 11% | 236.624.419,98 |
| Dasar pembelian non-bahan | beban umum tunai 43.215.000,00 + overhead tunai 258.928.848,98 + kirim + promosi + listing + olah ikutan | 472.670.204,67 |
| PPN masukan | (pembelian bersih 3.878.650.313,53 + non-bahan 472.670.204,67 + capex 300.000.000,00) × 11% × 15% | 76.746.788,55 |
| Setoran PPN | saldo kurang bayar bulan lalu | 120.000.000,00 |
| Saldo PPN | 120.000.000,00 + keluaran − masukan − setoran | 159.877.631,43 |
| Utang PPh | 0,00 + beban − PPh 25 60.000.000,00 | 515.073.658,06 |
| Piutang usaha | pembeli ekspor 12.513.585.483,87 + distributor dalam negeri 1.474.684.441,55 + pabrik pengolahan sendiri 0,00 + pasar segar dan pengepul 131.359.846,22 | 14.119.629.771,63 |
| Cadangan kerugian | akhir 77.971.571,07 (awal 67.650.000,00) | 77.971.571,07 |
| Persediaan | E3 4.912.524.330,89 + bahan tambak 74.529.460,52 + hasil panen 111.130.611,81 | 5.098.184.403,23 |
| Aset biologis | jumlah saldo kohort | 714.048.627,93 |
| Biaya dibayar di muka | 30.000.000,00 + 60.000.000,00 − 7.500.000,00 | 82.500.000,00 |
| Aset modal kerja | piutang − cadangan + persediaan + aset biologis + dibayar di muka | 19.936.391.231,72 |
| Utang usaha bahan | 3.878.650.313,53 × 1,0165 × 7 ÷ 31 | 890.275.364,71 |
| Utang lain-lain | 472.670.204,67 × 1,0165 × 20 ÷ 31 | 309.980.169,71 |
| Akrual | (43.215.000,00 + 258.928.848,98) × 5 ÷ 31 | 48.732.878,87 |
| Liabilitas imbalan | 450.000.000,00 + 12.000.000,00 − 0,00 | 462.000.000,00 |
| Liabilitas modal kerja | utang bahan + lain + akrual + THR + gaji + BPJS + bonus + imbalan + PPh (bertanda) + PPN (bertanda) | 3.267.626.587,69 |
| Arus kas operasi | laba bersih + penyusutan 120.104.166,67 − laba pelepasan − Δ aset MK (-2.043.178.768,28) + Δ liab MK (-63.373.412,31) | 4.133.807.037,58 |
| Arus kas investasi | hasil pelepasan 0,00 − capex 300.000.000,00 | -300.000.000,00 |
| Pendanaan sebelum rekening koran | − angsuran − pokok sewa 0,00 − dividen 0,00 | -100.000.000,00 |
| Rekening koran (tarik + / lunas −) | kas sebelum revolver 7.233.807.037,58 vs kas minimum 2.500.000.000 | -1.500.000.000,00 |
| Arus kas pendanaan | sebelum revolver + revolver | -1.600.000.000,00 |
| Kas akhir | 3.500.000.000,00 + operasi + investasi + pendanaan | 5.733.807.037,58 |
| Aset tetap neto + AdP + hak guna | harga 16.020.000.000,00 − akum 5.940.104.166,67 + AdP 300.000.000,00 + hak guna 0,00 | 10.379.895.833,33 |
| Jumlah aset | kas + aset MK + aset tetap | 36.050.094.102,64 |
| Jumlah liabilitas | liab MK + KI 5.900.000.000,00 + RK 0,00 + liabilitas sewa 0,00 | 9.167.626.587,69 |
| Ekuitas | modal 15.000.000.000,00 + saldo laba 11.882.467.514,95 | 26.882.467.514,95 |

Pemeriksaan: aset − liabilitas − ekuitas = 0; kas metode langsung − kas = 0.

### Februari 2027

| Kelompok | Dasar upah | Gaji (× (1+lembur)) | Upah harian | THR | BPJS | Biaya SDM | Utang gaji | Utang BPJS | THR akhir |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 3.780.000 | 590.436.000,00 | 134.170.477,41 | 44.730.000,00 | 54.964.224,00 | 869.030.701,41 | 129.394.013,82 | 19.630.080,00 | 469.460.000,00 |
| TIDAK_LANGSUNG | 4.095.000 | 60.196.500,00 | 0,00 | 4.777.500,00 | 5.870.592,00 | 75.622.092,00 | 10.749.375,00 | 2.096.640,00 | 49.555.000,00 |
| STAF_PABRIK | 8.925.000 | 89.250.000,00 | 0,00 | 7.437.500,00 | 9.139.200,00 | 113.264.200,00 | 15.937.500,00 | 3.264.000,00 | 74.875.000,00 |
| JUAL | 7.350.000 | 44.100.000,00 | 0,00 | 3.675.000,00 | 4.515.840,00 | 55.965.840,00 | 7.875.000,00 | 1.612.800,00 | 34.350.000,00 |
| UMUM | 11.550.000 | 92.400.000,00 | 0,00 | 7.700.000,00 | 9.213.760,00 | 117.013.760,00 | 16.500.000,00 | 3.290.628,57 | 70.400.000,00 |

Upah harian LANGSUNG = E3 102.670.477,41 + shift 31.500.000,00 + E4 0,00 = 134.170.477,41.

| Langkah | Hitungan | Nilai |
|---|---|---|
| Pendapatan bersih | neto kanal 10.022.832.019,32 + ikutan 219.353.997,18 + ekor dibuang 0,00 − internal 451.199.374,58 | 9.790.986.641,92 |
| Beban pokok | E3 7.892.431.591,37 + E4 761.893.156,78 − internal 451.199.374,58 | 8.203.125.373,57 |
| Laba kotor | pendapatan − beban pokok | 1.587.861.268,35 |
| Beban penjualan | kirim 102.320.808,27 + komisi 75.289.850,00 + promosi 20.200.500,00 + listing 15.000.000,00 + SDM JUAL 55.965.840,00 + penyusutan JUAL 8.437.500,00 + kerugian piutang -2.702.343,86 + olah ikutan 21.935.399,72 | 296.447.554,14 |
| Beban umum | beban umum tunai 43.431.075,00 + SDM UMUM 117.013.760,00 + penyusutan UMUM 3.333.333,33 + imbalan 12.000.000,00 + amortisasi 7.500.000,00 | 183.278.168,33 |
| Lain-lain | laba pelepasan 0,00 + input 3.000.000,00 | 3.000.000,00 |
| Laba usaha | laba kotor − beban penjualan − beban umum + lain-lain | 1.111.135.545,88 |
| Penyusutan total | register 128.104.166,67 + hak guna 53.639.552,83 | 181.743.719,49 |
| EBITDA | laba usaha + penyusutan total | 1.292.879.265,38 |
| Beban keuangan | bunga KI 54.083.333,33 + bunga RK 0,00 + bunga sewa 0,00 − pendapatan bunga 1.500.000,00 | 52.583.333,33 |
| Laba sebelum pajak | laba usaha − beban keuangan | 1.058.552.212,55 |
| PPh tahun berjalan | max(0; 3.677.523.385,56) × 22% | 809.055.144,82 |
| Beban PPh bulan ini | PPh tahun berjalan − bulan lalu | 233.981.486,76 |
| Laba bersih | laba sebelum pajak − pajak | 824.570.725,79 |
| PPN keluaran | (distributor 1.755.511.335,00 + sampingan 219.353.997,18) × 11% | 217.235.186,54 |
| Dasar pembelian non-bahan | beban umum tunai 43.431.075,00 + overhead tunai 284.851.900,13 + kirim + promosi + listing + olah ikutan | 487.739.683,12 |
| PPN masukan | (pembelian bersih 10.070.904.696,72 + non-bahan 487.739.683,12 + capex 200.000.000,00) × 11% × 15% | 177.517.632,27 |
| Setoran PPN | saldo kurang bayar bulan lalu | 159.877.631,43 |
| Saldo PPN | 159.877.631,43 + keluaran − masukan − setoran | 39.717.554,27 |
| Utang PPh | 515.073.658,06 + beban − PPh 25 60.000.000,00 | 689.055.144,82 |
| Piutang usaha | pembeli ekspor 12.100.154.464,29 + distributor dalam negeri 1.461.463.186,39 + pabrik pengolahan sendiri 0,00 + pasar segar dan pengepul 30.764.604,61 | 13.592.382.255,29 |
| Cadangan kerugian | akhir 75.269.227,21 (awal 77.971.571,07) | 75.269.227,21 |
| Persediaan | E3 8.212.672.076,88 + bahan tambak 157.794.408,83 + hasil panen 21.021.512,29 | 8.391.487.997,99 |
| Aset biologis | jumlah saldo kohort | 801.266.136,02 |
| Biaya dibayar di muka | 82.500.000,00 + 0,00 − 7.500.000,00 | 75.000.000,00 |
| Aset modal kerja | piutang − cadangan + persediaan + aset biologis + dibayar di muka | 22.784.867.162,09 |
| Utang usaha bahan | 10.070.904.696,72 × 1,0165 × 7 ÷ 28 | 2.559.268.656,05 |
| Utang lain-lain | 487.739.683,12 × 1,0165 × 20 ÷ 28 | 354.133.848,49 |
| Akrual | (43.431.075,00 + 284.851.900,13) × 5 ÷ 28 | 58.621.959,84 |
| Liabilitas imbalan | 462.000.000,00 + 12.000.000,00 − 15.000.000,00 | 459.000.000,00 |
| Liabilitas modal kerja | utang bahan + lain + akrual + THR + gaji + BPJS + bonus + imbalan + PPh (bertanda) + PPN (bertanda) | 5.205.427.200,88 |
| Arus kas operasi | laba bersih + penyusutan 181.743.719,49 − laba pelepasan − Δ aset MK (2.848.475.930,37) + Δ liab MK (1.937.800.613,19) | 95.639.128,11 |
| Arus kas investasi | hasil pelepasan 0,00 − capex 200.000.000,00 | -200.000.000,00 |
| Pendanaan sebelum rekening koran | − angsuran − pokok sewa 60.000.000,00 − dividen 0,00 | -160.000.000,00 |
| Rekening koran (tarik + / lunas −) | kas sebelum revolver 5.469.446.165,69 vs kas minimum 2.500.000.000 | 0,00 |
| Arus kas pendanaan | sebelum revolver + revolver | -160.000.000,00 |
| Kas akhir | 5.733.807.037,58 + operasi + investasi + pendanaan | 5.469.446.165,69 |
| Aset tetap neto + AdP + hak guna | harga 16.520.000.000,00 − akum 6.068.208.333,33 + AdP 0,00 + hak guna 1.233.709.714,99 | 11.685.501.381,65 |
| Jumlah aset | kas + aset MK + aset tetap | 39.939.814.709,43 |
| Jumlah liabilitas | liab MK + KI 5.800.000.000,00 + RK 0,00 + liabilitas sewa 1.227.349.267,81 | 12.232.776.468,70 |
| Ekuitas | modal 15.000.000.000,00 + saldo laba 12.707.038.240,74 | 27.707.038.240,74 |

Pemeriksaan: aset − liabilitas − ekuitas = 0; kas metode langsung − kas = 0.

### Maret 2027

| Kelompok | Dasar upah | Gaji (× (1+lembur)) | Upah harian | THR | BPJS | Biaya SDM | Utang gaji | Utang BPJS | THR akhir |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 3.780.000 | 590.436.000,00 | 101.033.397,05 | 44.730.000,00 | 54.964.224,00 | 835.893.621,05 | 111.527.322,11 | 17.730.394,84 | 0,00 |
| TIDAK_LANGSUNG | 4.095.000 | 60.196.500,00 | 0,00 | 4.777.500,00 | 5.870.592,00 | 75.622.092,00 | 9.709.112,90 | 1.893.739,35 | 0,00 |
| STAF_PABRIK | 8.925.000 | 89.250.000,00 | 0,00 | 7.437.500,00 | 9.139.200,00 | 113.264.200,00 | 14.395.161,29 | 2.948.129,03 | 0,00 |
| JUAL | 7.350.000 | 44.100.000,00 | 0,00 | 3.675.000,00 | 4.515.840,00 | 55.965.840,00 | 7.112.903,23 | 1.456.722,58 | 0,00 |
| UMUM | 11.550.000 | 92.400.000,00 | 0,00 | 7.700.000,00 | 9.213.760,00 | 117.013.760,00 | 14.903.225,81 | 2.972.180,65 | 0,00 |

Upah harian LANGSUNG = E3 97.774.737,80 + shift 0,00 + E4 3.258.659,25 = 101.033.397,05.

| Langkah | Hitungan | Nilai |
|---|---|---|
| Pendapatan bersih | neto kanal 12.744.804.967,34 + ikutan 211.696.311,57 + ekor dibuang 2.967.677,04 − internal 82.468.746,35 | 12.877.000.209,60 |
| Beban pokok | E3 11.320.232.669,19 + E4 181.857.140,32 − internal 82.468.746,35 | 11.419.621.063,16 |
| Laba kotor | pendapatan − beban pokok | 1.457.379.146,43 |
| Beban penjualan | kirim 133.752.056,89 + komisi 103.096.300,00 + promosi 20.301.502,50 + listing 15.000.000,00 + SDM JUAL 55.965.840,00 + penyusutan JUAL 0,00 + kerugian piutang 17.088.916,29 + olah ikutan 21.169.631,16 | 366.374.246,83 |
| Beban umum | beban umum tunai 43.648.230,38 + SDM UMUM 117.013.760,00 + penyusutan UMUM 3.333.333,33 + imbalan 12.000.000,00 + amortisasi 7.500.000,00 | 183.495.323,71 |
| Lain-lain | laba pelepasan -43.125.000,00 + input 0,00 | -43.125.000,00 |
| Laba usaha | laba kotor − beban penjualan − beban umum + lain-lain | 864.384.575,89 |
| Penyusutan total | register 119.666.666,67 + hak guna 53.639.552,83 | 173.306.219,49 |
| EBITDA | laba usaha + penyusutan total | 1.037.690.795,38 |
| Beban keuangan | bunga KI 53.166.666,67 + bunga RK 0,00 + bunga sewa 12.273.492,68 − pendapatan bunga 1.500.000,00 | 63.940.159,34 |
| Laba sebelum pajak | laba usaha − beban keuangan | 800.444.416,55 |
| PPh tahun berjalan | max(0; 4.482.967.802,11) × 22% | 986.252.916,46 |
| Beban PPh bulan ini | PPh tahun berjalan − bulan lalu | 177.197.771,64 |
| Laba bersih | laba sebelum pajak − pajak | 623.246.644,91 |
| PPN keluaran | (distributor 2.329.872.100,00 + sampingan 214.663.988,61) × 11% | 279.898.969,75 |
| Dasar pembelian non-bahan | beban umum tunai 43.648.230,38 + overhead tunai 285.743.924,82 + kirim + promosi + listing + olah ikutan | 519.615.345,74 |
| PPN masukan | (pembelian bersih 10.226.674.649,76 + non-bahan 519.615.345,74 + capex 0,00) × 11% × 15% | 177.313.784,93 |
| Setoran PPN | saldo kurang bayar bulan lalu | 39.717.554,27 |
| Saldo PPN | 39.717.554,27 + keluaran − masukan − setoran | 102.585.184,82 |
| Utang PPh | 689.055.144,82 + beban − PPh 25 60.000.000,00 | 806.252.916,46 |
| Piutang usaha | pembeli ekspor 14.965.591.935,48 + distributor dalam negeri 1.751.913.504,87 + pabrik pengolahan sendiri 0,00 + pasar segar dan pengepul 2.209.753,64 | 16.719.715.194,00 |
| Cadangan kerugian | akhir 92.358.143,49 (awal 75.269.227,21) | 92.358.143,49 |
| Persediaan | E3 7.838.896.864,08 + bahan tambak 143.840.351,73 + hasil panen 2.587.579,61 | 7.985.324.795,42 |
| Aset biologis | jumlah saldo kohort | 1.494.979.649,22 |
| Biaya dibayar di muka | 75.000.000,00 + 0,00 − 7.500.000,00 | 67.500.000,00 |
| Aset modal kerja | piutang − cadangan + persediaan + aset biologis + dibayar di muka | 26.175.161.495,14 |
| Utang usaha bahan | 10.226.674.649,76 × 1,0165 × 7 ÷ 31 | 2.347.351.724,85 |
| Utang lain-lain | 519.615.345,74 × 1,0165 × 20 ÷ 31 | 340.767.096,10 |
| Akrual | (43.648.230,38 + 285.743.924,82) × 5 ÷ 31 | 53.127.766,97 |
| Liabilitas imbalan | 459.000.000,00 + 12.000.000,00 − 0,00 | 471.000.000,00 |
| Liabilitas modal kerja | utang bahan + lain + akrual + THR + gaji + BPJS + bonus + imbalan + PPh (bertanda) + PPN (bertanda) | 4.510.693.580,98 |
| Arus kas operasi | laba bersih + penyusutan 173.306.219,49 − laba pelepasan − Δ aset MK (3.390.294.333,05) + Δ liab MK (-694.733.619,90) | -3.245.350.088,56 |
| Arus kas investasi | hasil pelepasan 480.000.000,00 − capex 0,00 | 480.000.000,00 |
| Pendanaan sebelum rekening koran | − angsuran − pokok sewa 47.726.507,32 − dividen 1.000.000.000,00 | -1.147.726.507,32 |
| Rekening koran (tarik + / lunas −) | kas sebelum revolver 1.556.369.569,81 vs kas minimum 2.500.000.000 | 943.630.430,19 |
| Arus kas pendanaan | sebelum revolver + revolver | -204.096.077,13 |
| Kas akhir | 5.469.446.165,69 + operasi + investasi + pendanaan | 2.500.000.000,00 |
| Aset tetap neto + AdP + hak guna | harga 15.620.000.000,00 − akum 5.811.000.000,00 + AdP 0,00 + hak guna 1.180.070.162,16 | 10.989.070.162,16 |
| Jumlah aset | kas + aset MK + aset tetap | 39.664.231.657,30 |
| Jumlah liabilitas | liab MK + KI 5.700.000.000,00 + RK 943.630.430,19 + liabilitas sewa 1.179.622.760,49 | 12.333.946.771,66 |
| Ekuitas | modal 15.000.000.000,00 + saldo laba 12.330.284.885,64 | 27.330.284.885,64 |

Pemeriksaan: aset − liabilitas − ekuitas = 0; kas metode langsung − kas = 0.

## 6. Aset tetap, sewa, biaya dibayar di muka

| Bulan | Aset | Penyusutan | Harga akhir | Akum akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|
| 2027-01 | lini pembekuan dan cold storage | 75.000.000,00 | 9.000.000.000 | 3.675.000.000,00 | 0 | 0,00 |
| 2027-01 | kolam dan saluran tambak | 33.333.333,33 | 6.000.000.000 | 1.833.333.333,33 | 0 | 0,00 |
| 2027-01 | kincir dan pompa tambak baru | 0,00 | 0 | 0,00 | 300.000.000 | 0,00 |
| 2027-01 | truk berpendingin | 8.437.500,00 | 900.000.000 | 368.437.500,00 | 0 | 0,00 |
| 2027-01 | peralatan kantor | 3.333.333,33 | 120.000.000 | 63.333.333,33 | 0 | 0,00 |
| 2027-02 | lini pembekuan dan cold storage | 75.000.000,00 | 9.000.000.000 | 3.750.000.000,00 | 0 | 0,00 |
| 2027-02 | kolam dan saluran tambak | 33.333.333,33 | 6.000.000.000 | 1.866.666.666,67 | 0 | 0,00 |
| 2027-02 | kincir dan pompa tambak baru | 8.000.000,00 | 500.000.000 | 8.000.000,00 | 0 | 0,00 |
| 2027-02 | truk berpendingin | 8.437.500,00 | 900.000.000 | 376.875.000,00 | 0 | 0,00 |
| 2027-02 | peralatan kantor | 3.333.333,33 | 120.000.000 | 66.666.666,67 | 0 | 0,00 |
| 2027-03 | lini pembekuan dan cold storage | 75.000.000,00 | 9.000.000.000 | 3.825.000.000,00 | 0 | 0,00 |
| 2027-03 | kolam dan saluran tambak | 33.333.333,33 | 6.000.000.000 | 1.900.000.000,00 | 0 | 0,00 |
| 2027-03 | kincir dan pompa tambak baru | 8.000.000,00 | 500.000.000 | 16.000.000,00 | 0 | 0,00 |
| 2027-03 | truk berpendingin | 0,00 | 0 | 0,00 | 0 | -43.125.000,00 |
| 2027-03 | peralatan kantor | 3.333.333,33 | 120.000.000 | 70.000.000,00 | 0 | 0,00 |

Sewa: nilai kini = 60.000.000 × (1 − 1,01^−24) ÷ 0,01 × 1,01 = 1.287.349.267,81; penyusutan hak guna = ÷ 24 = 53.639.552,83 per bulan mulai Februari; bunga Maret = 1.227.349.267,81 × 1% = 12.273.492,68.

## 7. Pemeriksaan sendiri

104 identitas diperiksa (neraca seimbang tiap bulan, kas tidak langsung = kas langsung, kas akhir = kas awal + arus kas bersih, pool habis teralokasi + beban menganggur di kedua engine, mutasi bahan, barang jadi, aset biologis, dan persediaan hasil menutup, porsi kanal menutup, transfer kg dan Rp E4 = E3); yang selisihnya di atas 10⁻⁶: tidak ada. Selisih transfer antar-engine hanya berorde 10⁻¹⁹ rupiah (akibat porsi kanal 34 desimal).

## 8. Akun TB BIAYA_DISERAP (O.2, revisi 11)

Biaya konversi yang dibebankan bulan itu ke produk pabrik dan ke objek budidaya, dicatat kredit (negatif) dan kumulatif sejak Januari. Sebelum kredit produk ikutan; tanpa bahan, tanpa bibit atau benur, tanpa beban kapasitas menganggur.

| Komponen | Januari | Februari | Maret |
|---|---|---|---|
| E3 upah langsung (K-33) | 619.470.883,88 | 651.773.026,06 | 626.920.215,79 |
| E3 energi proses (K-28) | 62.720.827,57 | 79.555.154,82 | 76.096.346,60 |
| E3 overhead per produk (K-32) | 321.601.735,27 | 396.548.466,15 | 395.666.459,98 |
| E4 upah langsung (K-133) | 206.490.294,63 | 217.257.675,35 | 208.973.405,26 |
| E4 overhead per kohort (K-132) | 133.367.095,19 | 167.607.457,32 | 172.840.296,39 |
| Jumlah bulan itu | 1.343.650.836,53 | 1.512.741.779,70 | 1.480.496.724,03 |
| **AKUN:BIAYA_DISERAP** (− kumulatif) | -1.343.650.836,53 | -2.856.392.616,23 | -4.336.889.340,26 |
| AKUN:IDLE (kumulatif) | 38.458.816,29 | 38.458.816,29 | 38.458.816,29 |
| Laba bersih kumulatif | 2.033.897.514,95 | 2.858.468.240,74 | 3.481.714.885,64 |
| Jumlah akun laba rugi = − laba bersih kumulatif + IDLE | -1.995.438.698,66 | -2.820.009.424,45 | -3.443.256.069,35 |

Kontrol di `tulis.py` atas semua akun yang ditulis (presisi penuh, ditambah saldo laba dan OCI yang tidak ditulis sebagai baris `AKUN:`): jumlah akun neraca nol dan jumlah akun laba rugi sama dengan baris terakhir tabel, tiap bulan.

