# KUNCI PRD-19: pabrik kertas kemasan dari kertas bekas dengan unit converting karton gelombang (REKAAN)

Dihitung tangan dari `KEBIJAKAN.md` PRD-19, `KONTRAK.md`, daftar pos, dan `masukan/` yang sudah ditetapkan (tidak diubah). Tidak ada rumus registry, skrip mesin, isi `paket/` atau `tertutup/`, atau keluaran mesin yang dibaca. Skrip: `/home/claude/skenario_prd19/kunci/hitung.py` (pecahan penuh), `tulis.py`, `kunci_md.py`. Rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hanya `kunci.csv` dibulatkan ke rupiah. Tafsiran: `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Sebuah pabrik rekaan membeli kertas bekas (OCC) basah dan kotor, menguraikannya di **pulping dan pembersihan stock** (rendemen = (1 − kadar air) × (1 − sampah)), membentuk lembaran di **mesin kertas** (kapasitas dari kecepatan × lebar × gramatur), lalu menggulung dan memotong di **rewinding dan potong**. Hasilnya **kertas kemasan** (dijual per ton ke pabrik karton dan konverter serta ke pabrik pengguna kemasan). Unit **converting karton gelombang** membeli kertas roll (tidak memakai produksi sendiri) dan menghasilkan **karton gelombang** yang hanya dijual ke pabrik pengguna kemasan. Trim rewinding dan corrugator menjadi **afal kertas dan trim** yang dijual. Uap boiler dihitung sebagai bahan bakar (bahan), bukan energi. Broke 3% kertas kemasan kembali ke pulper dan menghemat OCC. Volume naik di Maret sehingga converting membuka satu shift tambahan; Januari berjalan di bawah kapasitas normal (beban kapasitas menganggur). Corrugator baru dibeli Januari–Februari, gudang roll disewa mulai Februari, truk dijual Maret, THR dibayar Maret, dividen Maret.

## 2. Masukan dalam bahasa biasa

| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 25 | 1,005 | 1,05 |
| 2027-02 | 28 | 5 | 23 | 1,010025 | 1,05 |
| 2027-03 | 31 | 5 | 26 | 1,015075125 | 1,05 |

Inflasi 0,5% per bulan; kenaikan upah 5% diisi Januari (berlaku penuh Januari, K-07†). Semua input skenario kosong.

### Penjualan dan harga daftar (K-10..K-16)
| Produk | Kanal | Volume Jan/Feb/Mar (ton) | Harga dasar | Harga daftar = dasar × (1 − (1 − porsi A) × potongan B) | Potongan | Klaim | Retur |
|---|---|---|---|---|---|---|---|
| kertas kemasan | pabrik karton dan konverter | 820 / 700 / 1.000 | 8.400.000 | 8.400.000 × (1 − 0,08 × 0,1) = **8.332.800,00** | 1,5% | 0% | 0% |
| kertas kemasan | pabrik pengguna kemasan | 150 / 120 / 180 | 8.700.000 | 8.700.000 × (1 − 0,08 × 0,1) = **8.630.400,00** | 1% | 0,4% | 0,2% |
| karton gelombang | pabrik karton dan konverter | 0 / 0 / 0 | 0 | 0 × (1 − 0,03 × 0,15) = **0,00** | 0% | 0% | 0% |
| karton gelombang | pabrik pengguna kemasan | 260 / 230 / 390 | 13.200.000 | 13.200.000 × (1 − 0,03 × 0,15) = **13.140.600,00** | 1% | 0,4% | 0,2% |

Kanal: pabrik karton dan konverter: ongkos kirim 180.000/ton, komisi 0,5%, DSO 45 hari, cadangan 1%, kena PPN 100%; pabrik pengguna kemasan: ongkos kirim 300.000/ton, komisi 0%, DSO 60 hari, cadangan 1,5%, kena PPN 100%.
Afal: harga 2.300.000 / 2.300.000 / 2.450.000 per ton; biaya olah dan jual 10%; hari stok 10; trim rewinding 2% (kertas kemasan), trim corrugator 5% (karton).

### Tahap, rute, rendemen, jam (K-17, K-20..K-22a)
| Tahap | Lini × shift × jam | Henti | Basis upah | Shift cadangan / biaya dasar | Dilalui |
|---|---|---|---|---|---|
| pulping dan pembersihan stock | 1 × 3 × 8 | 6% | BULANAN | kosong | kertas kemasan |
| mesin kertas | 1 × 3 × 8 | 12% | BULANAN | kosong | kertas kemasan |
| rewinding dan potong | 1 × 2 × 8 | 5% | JAM | kosong | kertas kemasan |
| converting karton gelombang | 1 × 2 × 8 | 12% | JAM | 1 / 38.000.000 | karton gelombang |

| Produk | Tahap | Rendemen | Jam mesin per ton masuk | Jam orang per ton masuk | kWh per ton masuk |
|---|---|---|---|---|---|
| kertas kemasan | pulping dan pembersihan stock | 0,828 | 0,2 | 0,3 | 60 |
| kertas kemasan | mesin kertas | 0,96 | 0,411522634 | 0,5 | 350 |
| kertas kemasan | rewinding dan potong | 0,97 | 0,14 | 0,35 | 20 |
| karton gelombang | converting karton gelombang | 0,92 | 0,95 | 3,2 | 90 |

Rendemen stock kertas kemasan = (1 − 0,1) × (1 − 0,08) = 0,828; karton = 1. Kapasitas mesin kertas = 180 × 1,8 × 125 × 0,00006 = 2,43 ton/jam, jam per ton = 0,411522634. Kapasitas normal 85%; tarif jam harian 22.000 (× indeks upah). Tarif listrik 1.450/kWh (× indeks inflasi).

### Bahan (K-24..K-27)
Resep: OCC 1 ton per ton input produksi kertas kemasan × (1 − broke 3%); kertas roll karton = 1,25 × 560 × 1,2 ÷ 1.000 × 1190 ÷ 1000 = 0,9996; per ton jadi kertas kemasan: pulp 0,05, kimia 0,03, bahan bakar 2,2 ÷ (5,5 × (1 − 0,08)) = 0,434782609, lem 0,004; karton: lem 0,04.

| Bahan | Harga Jan/Feb/Mar (sesudah potongan lot) | Hari stok Jan/Feb/Mar | Stok awal (ton) | Saldo awal |
|---|---|---|---|---|
| kertas bekas OCC | 3.061.224,49 / 3.163.265,31 / 2.959.183,67 | 20 / 20 / 28 | 950 | 2.802.500.000 |
| pulp beli | 9.000.000,00 / 9.000.000,00 / 9.000.000,00 | 30 / 30 / 30 | 40 | 360.000.000 |
| pati dan bahan kimia | 8.000.000,00 / 8.000.000,00 / 8.000.000,00 | 30 / 30 / 30 | 30 | 240.000.000 |
| bahan bakar boiler | 1.300.000,00 / 1.300.000,00 / 1.300.000,00 | 20 / 20 / 20 | 380 | 494.000.000 |
| kertas roll untuk converting | 7.800.000,00 / 7.800.000,00 / 7.800.000,00 | 20 / 20 / 20 | 180 | 1.404.000.000 |
| lem tinta dan kemasan | 12.000.000,00 / 12.000.000,00 / 12.000.000,00 | 30 / 30 / 30 | 12 | 144.000.000 |

Harga OCC = harga landed ÷ (1 − 0,02).

### Overhead, SDM, lapis umum
| Pool | Dasar | Tarif per jam mesin | Porsi variabel | Basis |
|---|---|---|---|---|
| SDM tidak langsung | dihitung | - | 20% | jo |
| staf pabrik | dihitung | - | 0% | jo |
| penyusutan pabrik | dihitung | - | 0% | jm |
| listrik pabrik | 60.000.000 | 25.000 | 60% | jm |
| air dan utilitas | 25.000.000 | 15.000 | 50% | jm |
| pemeliharaan mesin | 90.000.000 | 60.000 | 40% | jm |
| pemeliharaan bangunan | 10.000.000 | - | 0% | luas |
| rumah tangga pabrik | 8.000.000 | - | 0% | jo |
| mutu dan sanitasi | 12.000.000 | - | 30% | prod |
| asuransi pabrik | 18.000.000 | - | 0% | jm |

| Kelompok | Orang | Gaji pokok + tunjangan | Lembur | Utang THR awal | Utang gaji awal | Utang BPJS awal |
|---|---|---|---|---|---|---|
| LANGSUNG | 44 | 5.300.000 | 10% | 160.000.000 | 34.000.000 | 6.500.000 |
| TIDAK_LANGSUNG | 14 | 4.500.000 | 5% | 46.000.000 | 10.500.000 | 2.000.000 |
| STAF_PABRIK | 7 | 8.000.000 | 0% | 42.000.000 | 9.000.000 | 1.700.000 |
| JUAL | 6 | 6.000.000 | 0% | 27.000.000 | 6.000.000 | 1.600.000 |
| UMUM | 9 | 10.000.000 | 0% | 67.000.000 | 14.500.000 | 2.900.000 |

THR bulan 3, bonus bulan 12, faktor 1. BPJS: KES 4% (batas 12.000.000), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10.000.000). Hari gaji 5, BPJS 10, akrual 5, DPO bahan 30, DPO lain 20.

- Aset **lini mesin kertas**: PABRIK, umur 240 bulan, sisa 0, harga awal 36.000.000.000, akumulasi awal 12.000.000.000, perolehan 2019-01.
- Aset **corrugator baru**: PABRIK, umur 120 bulan, sisa 100.000.000, harga awal 0, akumulasi awal 0, siap pakai 2027-02.
- Aset **truk angkut**: JUAL, umur 96 bulan, sisa 120.000.000, harga awal 1.200.000.000, akumulasi awal 500.000.000, perolehan 2023-01, dilepas 2027-03.
- Aset **peralatan kantor**: UMUM, umur 36 bulan, sisa 0, harga awal 150.000.000, akumulasi awal 70.000.000, perolehan 2025-07.
- Sewa gudang roll sewaan: PABRIK, mulai 2027-02, 24 bulan, bayar di muka 45.000.000/bulan, diskonto 12%.
- Biaya dibayar di muka: saldo awal 30.000.000 (÷ 12), bayar 48.000.000 Januari, masa 12 bulan.
- kredit investasi: awal 14.000.000.000, bunga 12%, angsuran 250.000.000/bulan. rekening koran: awal 1.500.000.000, bunga 15%, plafon 6.000.000.000; kas minimum 1.500.000.000.
- PPN 11%, porsi PPN masukan 95%; PPh 22%, koreksi fiskal 8.000.000/bulan, PPh 25 150.000.000/bulan.

### Neraca pembuka 31 Des 2026
Aset modal kerja 35.088.000.000,00; liabilitas modal kerja 9.880.700.000,00; aset tetap neto 24.780.000.000,00; jumlah aset 62.868.000.000,00 = liabilitas 25.380.700.000,00 + ekuitas 37.487.300.000,00. `tb_awal.csv` berjumlah 0.

## 3. Januari 2027 (2027-01, 31 hari, hari kerja 25)

### 3.1 Barang jadi dan alur massa (K-23, K-21)
- **kertas kemasan**: target stok = jual bulan berikut 820 × 14 ÷ 31 = 370,3226; dihapus = 700,0000 × 0,002 = 1,4000; produksi = 970 + 370,3226 + 1,4000 − 700,0000 = **641,7226** ton; stok akhir 370,3226.
- **karton gelombang**: target stok = jual bulan berikut 230 × 7 ÷ 31 = 51,9355; dihapus = 60,0000 × 0,003 = 0,1800; produksi = 260 + 51,9355 + 0,1800 − 60,0000 = **252,1155** ton; stok akhir 51,9355.
| Produk | Tahap | Ton masuk rantai | Ton masuk tahap | Keluar | Afal | Susut (memo) |
|---|---|---|---|---|---|---|
| kertas kemasan | pulping dan pembersihan stock | 641,7226 ÷ hasil kali rendemen hilir = 832,2887 | **832,2887** | 689,1351 | 0,0000 | 143,1537 |
| kertas kemasan | mesin kertas | 641,7226 ÷ hasil kali rendemen hilir = 689,1351 | **689,1351** | 661,5697 | 0,0000 | 27,5654 |
| kertas kemasan | rewinding dan potong | 641,7226 ÷ hasil kali rendemen hilir = 661,5697 | **661,5697** | 641,7226 | 13,2314 | 6,6157 |
| kertas kemasan | converting karton gelombang | 641,7226 ÷ hasil kali rendemen hilir = 641,7226 | 0 (tidak lewat) | 0,0000 | 0,0000 | 0,0000 |
| karton gelombang | pulping dan pembersihan stock | 252,1155 ÷ hasil kali rendemen hilir = 274,0386 | 0 (tidak lewat) | 0,0000 | 0,0000 | 0,0000 |
| karton gelombang | mesin kertas | 252,1155 ÷ hasil kali rendemen hilir = 274,0386 | 0 (tidak lewat) | 0,0000 | 0,0000 | 0,0000 |
| karton gelombang | rewinding dan potong | 252,1155 ÷ hasil kali rendemen hilir = 274,0386 | 0 (tidak lewat) | 0,0000 | 0,0000 | 0,0000 |
| karton gelombang | converting karton gelombang | 252,1155 ÷ hasil kali rendemen hilir = 274,0386 | **274,0386** | 252,1155 | 13,7019 | 8,2212 |

Input produksi: kertas kemasan 832,2887; karton gelombang 274,0386.

### 3.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
| Tahap | Jam per shift | Jam tersedia shift dasar | Jam mesin | Utilisasi | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|
| pulping dan pembersihan stock | 25 × 8 × 1 × 0,94 = 188,00 | 564,00 | 832,29 × 0,2 = **166,4577** | 0,295138 | 0 | 0 |
| mesin kertas | 25 × 8 × 1 × 0,88 = 176,00 | 528,00 | 689,14 × 0,411523 = **283,5947** | 0,537111 | 0 | 0 |
| rewinding dan potong | 25 × 8 × 1 × 0,95 = 190,00 | 380,00 | 661,57 × 0,14 = **92,6198** | 0,243736 | 0 | 0 |
| converting karton gelombang | 25 × 8 × 1 × 0,88 = 176,00 | 352,00 | 274,04 × 0,95 = **260,3366** | 0,739593 | min(1; ⌈0,0000 ÷ 176,00⌉) = **0** | 0 × 38.000.000 × 1,05 = 0,00 |

Utilisasi penentu = **0,739593** (converting karton gelombang); faktor serap = min(1; 0,739593 ÷ 0,85) = **0,870109**. Jam mesin per produk: kertas kemasan 542,6722; karton gelombang 260,3366 (jumlah 803,0088). Jam orang per produk: kertas kemasan 825,8035; karton gelombang 876,9234 (jumlah 1.702,7270).

### 3.3 Afal (K-23a, K-23b, K-15)
Terbentuk = 661,5697 × 0,02 + 274,0386 × 0,05 = **26,9333** ton; NRV = 2.300.000 × (1 − 0,1) = 2.070.000,00; nilai masuk = 55.751.976,31. Kredit: kertas kemasan 13,2314 × 2.070.000,00 = 27.388.984,37; karton gelombang 13,7019 × 2.070.000,00 = 28.362.991,94. Target stok = 36,4367 × 10 ÷ 31 = 11,7538; terjual = 25,0000 + 26,9333 − 11,7538 = **40,1795**; rata-rata = (50.000.000,00 + 55.751.976,31) ÷ (25,0000 + 26,9333) = 2.036.302,9451; beban pokok afal = **81.817.718,82**; saldo akhir 11,7538 ton, **23.934.257,48**. Penjualan afal = 40,1795 × 2.300.000 = **92.412.945,60**; beban olah dan jual = 9.241.294,56.

### 3.4 Bahan (K-24..K-27)
| Bahan | Pemakaian (ton) | Target stok | Stok awal | Beli (ton) | Beli (Rp) | Rata-rata | Pemakaian (Rp) | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| kertas bekas OCC | 807,3201 + 0,0000 = 807,3201 | 1.308,8995 × 20 ÷ 31 = 844,4513 | 950,0000 | 701,7714 | 701,7714 × 3.061.224,49 = **2.148.279.761,99** | (2.802.500.000,00 + 2.148.279.761,99) ÷ (950,0000 + 701,7714) = 2.997.254,8230 | 2.419.743.986,38 | **2.531.035.775,62** |
| pulp beli | 32,0861 + 0,0000 = 32,0861 | 52,0209 × 30 ÷ 31 = 50,3428 | 40,0000 | 42,4289 | 42,4289 × 9.000.000,00 = **381.860.447,45** | (360.000.000,00 + 381.860.447,45) ÷ (40,0000 + 42,4289) = 9.000.000,0000 | 288.775.161,29 | **453.085.286,16** |
| pati dan bahan kimia | 19,2517 + 0,0000 = 19,2517 | 31,2125 × 30 ÷ 31 = 30,2057 | 30,0000 | 19,4574 | 19,4574 × 8.000.000,00 = **155.658.905,31** | (240.000.000,00 + 155.658.905,31) ÷ (30,0000 + 19,4574) = 8.000.000,0000 | 154.013.419,35 | **241.645.485,95** |
| bahan bakar boiler | 279,0098 + 0,0000 = 279,0098 | 452,3557 × 20 ÷ 31 = 291,8424 | 380,0000 | 190,8522 | 190,8522 × 1.300.000,00 = **248.107.849,61** | (494.000.000,00 + 248.107.849,61) ÷ (380,0000 + 190,8522) = 1.300.000,0000 | 362.712.762,97 | **379.395.086,64** |
| kertas roll untuk converting | 0,0000 + 273,9290 = 273,9290 | 299,5761 × 20 ÷ 31 = 193,2749 | 180,0000 | 287,2039 | 287,2039 × 7.800.000,00 = **2.240.190.209,15** | (1.404.000.000,00 + 2.240.190.209,15) ÷ (180,0000 + 287,2039) = 7.800.000,0000 | 2.136.645.841,18 | **1.507.544.367,97** |
| lem tinta dan kemasan | 2,5669 + 10,0846 = 12,6515 | 15,1905 × 30 ÷ 31 = 14,7005 | 12,0000 | 15,3520 | 15,3520 × 12.000.000,00 = **184.223.750,26** | (144.000.000,00 + 184.223.750,26) ÷ (12,0000 + 15,3520) = 12.000.000,0000 | 151.818.116,13 | **176.405.634,13** |

OCC kertas kemasan = input produksi 832,2887 × 1 × (1 − 0,03); roll karton = 274,0386 × 0,9996. Jumlah pembelian 5.358.320.923,77.

### 3.5 Energi proses (K-28)
- kertas kemasan: 832,2887 × 60 × 1.450 × 1,005 = 72.771.165,66 + 689,1351 × 350 × 1.450 × 1,005 = 351.484.730,16 + 661,5697 × 20 × 1.450 × 1,005 = 19.281.448,05 → **443.537.343,88**
- karton gelombang: 274,0386 × 90 × 1.450 × 1,005 = 35.940.843,48 → **35.940.843,48**

### 3.6 SDM (K-51..K-58)
Upah harian engine (L2.E3.UPAH_VARIABEL) = jam orang tahap JAM (231,5494 + 876,9234) × 22.000 × 1,05 = **25.605.721,84**; ditambah biaya shift 0,00 → upah harian dan borongan LANGSUNG 25.605.721,84.
| Kelompok | Dasar upah | Gaji (× (1 + lembur)) | Upah harian + shift | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | THR dibayar | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.565.000,00 | 269.346.000,00 | 25.605.721,84 | 20.405.000,00 | 20.405.000,00 | 25.073.664,00 | **360.835.385,84** | 47.572.858,36 | 8.088.278,71 | 0,00 | 180.405.000,00 |
| TIDAK_LANGSUNG | 4.725.000,00 | 69.457.500,00 | 0,00 | 5.512.500,00 | 5.512.500,00 | 6.773.760,00 | **87.256.260,00** | 11.202.822,58 | 2.185.083,87 | 0,00 | 51.512.500,00 |
| STAF_PABRIK | 8.400.000,00 | 58.800.000,00 | 0,00 | 4.900.000,00 | 4.900.000,00 | 6.021.120,00 | **74.621.120,00** | 9.483.870,97 | 1.942.296,77 | 0,00 | 46.900.000,00 |
| JUAL | 6.300.000,00 | 37.800.000,00 | 0,00 | 3.150.000,00 | 3.150.000,00 | 3.870.720,00 | **47.970.720,00** | 6.096.774,19 | 1.248.619,35 | 0,00 | 30.150.000,00 |
| UMUM | 10.500.000,00 | 94.500.000,00 | 0,00 | 7.875.000,00 | 7.875.000,00 | 9.586.800,00 | **119.836.800,00** | 15.241.935,48 | 3.092.516,13 | 0,00 | 74.875.000,00 |

### 3.7 Overhead dan biaya produk (K-29..K-35)
| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap terserap | Alokasi kertas kemasan | Alokasi karton gelombang |
|---|---|---|---|---|---|---|
| SDM tidak langsung | 87.256.260,00 | 17.451.252,00 | 69.805.008,00 | 60.737.972,27 | 37.920.899,67 | 40.268.324,60 |
| staf pabrik | 74.621.120,00 | 0,00 | 74.621.120,00 | 64.928.515,12 | 31.489.603,98 | 33.438.911,15 |
| penyusutan pabrik | 150.000.000,00 | 0,00 | 150.000.000,00 | 130.516.364,11 | 88.202.766,97 | 42.313.597,14 |
| listrik pabrik | 60.300.000,00 | 36.180.000,00 | 24.120.000,00 | 20.987.031,35 | 38.633.395,73 | 18.533.635,61 |
| air dan utilitas | 25.125.000,00 | 12.562.500,00 | 12.562.500,00 | 10.930.745,49 | 15.876.700,76 | 7.616.544,73 |
| pemeliharaan mesin | 90.450.000,00 | 36.180.000,00 | 54.270.000,00 | 47.220.820,54 | 56.362.151,90 | 27.038.668,64 |
| pemeliharaan bangunan | 10.050.000,00 | 0,00 | 10.050.000,00 | 8.744.596,40 | 6.359.706,47 | 2.384.889,93 |
| rumah tangga pabrik | 8.040.000,00 | 0,00 | 8.040.000,00 | 6.995.677,12 | 3.392.825,19 | 3.602.851,92 |
| mutu dan sanitasi | 12.060.000,00 | 3.618.000,00 | 8.442.000,00 | 7.345.460,97 | 7.871.113,07 | 3.092.347,91 |
| asuransi pabrik | 18.090.000,00 | 0,00 | 18.090.000,00 | 15.740.273,51 | 10.637.253,70 | 5.103.019,82 |

Penyusutan pabrik = 150.000.000,00. Bagian mengikuti kegiatan = (25.000 + 15.000 + 60.000) × 803,0088 × 1,005 = 80.702.386,68 (listrik 20.175.596,67, air 12.105.358,00, pemeliharaan mesin 48.421.432,01). Beban kapasitas menganggur = jumlah (tetap − terserap) = **55.853.171,11**.

| Produk | Bahan | Upah langsung (jam orang) | Energi | Overhead (alokasi + gerak) | Kredit afal | Biaya produksi | WIP akhir | Biaya per ton | Beban pokok | Susut opname | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| kertas kemasan | 3.256.048.013,87 | 175.001.128,24 | 443.537.343,88 | 296.746.417,44 + 54.538.554,26 | 27.388.984,37 | **4.198.482.473,32** | 4.198.482.473,32 × 1 ÷ 31 = 135.434.918,49 | (4.830.000.000,00 + 4.303.047.554,83) ÷ (700,0000 + 641,7226) = 6.806.956,73 | 970 × = **6.602.748.031,51** | 9.529.739,43 | 2.520.769.783,89 |
| karton gelombang | 2.257.661.273,44 | 185.834.257,60 | 35.940.843,48 | 183.392.791,45 + 26.163.832,42 | 28.362.991,94 | **2.660.630.006,44** | 2.660.630.006,44 × 2 ÷ 31 = 171.653.548,80 | (636.000.000,00 + 2.638.976.457,64) ÷ (60,0000 + 252,1155) = 10.492.835,59 | 260 × = **2.728.137.253,64** | 1.888.710,41 | 544.950.493,59 |

### 3.8 Laba rugi (K-10..K-16, K-37, K-40..K-45, K-83..K-87)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| kertas kemasan | pabrik karton dan konverter | 6.832.896.000,00 | 102.493.440,00 | 0,00 | 0,00 | 6.730.402.560,00 |
| kertas kemasan | pabrik pengguna kemasan | 1.294.560.000,00 | 12.945.600,00 | 5.178.240,00 | 2.563.228,80 | 1.273.872.931,20 |
| karton gelombang | pabrik pengguna kemasan | 3.416.556.000,00 | 34.165.560,00 | 13.666.224,00 | 6.764.780,88 | 3.361.959.435,12 |

- Pendapatan bersih = neto 11.366.234.926,32 + afal 92.412.945,60 = **11.458.647.871,92**
- Beban pokok = produk 9.330.885.285,15 + menganggur 55.853.171,11 + susut opname 11.418.449,83 + afal 81.817.718,82 = **9.479.974.624,91**; laba kotor 1.978.673.247,01
- Beban penjualan = kirim 270.600.000,00 + komisi 33.652.012,80 + promosi 12.060.000,00 + SDM JUAL 47.970.720,00 + penyusutan JUAL 11.250.000,00 + kerugian piutang (257.839.761,70 − 292.500.000,00) -34.660.238,30 + olah afal 9.241.294,56 = **350.113.789,06**
- Beban umum = beban tunai 34.170.000,00 + SDM UMUM 119.836.800,00 + penyusutan UMUM 4.166.666,67 + imbalan 9.000.000,00 + amortisasi 6.500.000,00 = **173.673.466,67**
- Lain-lain = laba pelepasan 0,00 + input 0,00 = **0,00**; laba usaha **1.454.885.991,28**; penyusutan total 165.416.666,67; EBITDA 1.620.302.657,95
- Keuangan = bunga KI 14.000.000.000,00 × 0,12 ÷ 12 = 140.000.000,00 + bunga RK 1.500.000.000,00 × 0,15 ÷ 12 = 18.750.000,00 + bunga sewa 0,00 − pendapatan bunga 1.500.000,00 = **157.250.000,00**
- Laba sebelum pajak **1.297.635.991,28**; PKP kumulatif 1.305.635.991,28; PPh tahun berjalan 287.239.918,08; beban pajak kini **287.239.918,08**; laba bersih **1.010.396.073,20**

### 3.9 Pajak, modal kerja, neraca, arus kas (K-80..K-103)
- PPN keluaran = neto 11.366.234.926,32 × 0,11 + afal 92.412.945,60 × 0,11 = 1.260.451.265,91; dasar non-bahan 1.110.366.868,60; PPN masukan = (bahan 5.358.320.923,77 + non-bahan 1.110.366.868,60 + capex 900.000.000,00) × 0,11 × 0,95 = 770.027.874,30; setoran 300.000.000,00; saldo PPN = 300.000.000,00 + 1.260.451.265,91 − 770.027.874,30 − 300.000.000,00 = **490.423.391,61** (bertanda, di liabilitas)
- Utang PPh = 0,00 + 287.239.918,08 − 150.000.000,00 = **137.239.918,08**
- Piutang: pabrik karton dan konverter 6.730.402.560,00 × 1,11 × 45 ÷ 31 = 10.844.632.512,00; pabrik pengguna kemasan 4.635.832.366,32 × 1,11 × 60 ÷ 31 = 9.959.562.438,61. Utang bahan 5.727.353.671,26; utang lain 791.225.939,59; akrual 132.010.576,46; imbalan 909.000.000,00.
- Aset modal kerja **29.303.709.827,65**; liabilitas modal kerja **8.719.093.553,43**
- Kas: operasi = laba 1.010.396.073,20 + penyusutan 165.416.666,67 − laba lepas 0,00 − (ΔMK aset -5.784.290.172,35) + ΔMK liab -1.161.606.446,57 = **5.798.496.465,65**; investasi = 0,00 − 900.000.000,00 = **-900.000.000,00**; pendanaan dasar = −angsuran 250.000.000,00 − pokok sewa 0,00 − dividen 0,00 = -250.000.000,00; kas sebelum revolver 7.648.496.465,65; revolver -1.500.000.000,00; pendanaan **-1.750.000.000,00**; kas akhir **6.148.496.465,65** (metode langsung 6.148.496.465,65).
- Neraca: aset tetap neto 24.614.583.333,33 + AdP 900.000.000,00 + hak guna 0,00; jumlah aset **60.966.789.626,63** = liabilitas **22.469.093.553,43** (pinjaman 13.750.000.000,00, sewa 0,00) + ekuitas **38.497.696.073,20** (saldo laba 18.497.696.073,20).

## 4. Februari 2027 (2027-02, 28 hari, hari kerja 23)

### 4.1 Barang jadi dan alur massa (K-23, K-21)
- **kertas kemasan**: target stok = jual bulan berikut 1.180 × 14 ÷ 28 = 590,0000; dihapus = 370,3226 × 0,002 = 0,7406; produksi = 820 + 590,0000 + 0,7406 − 370,3226 = **1.040,4181** ton; stok akhir 590,0000.
- **karton gelombang**: target stok = jual bulan berikut 390 × 7 ÷ 28 = 97,5000; dihapus = 51,9355 × 0,003 = 0,1558; produksi = 230 + 97,5000 + 0,1558 − 51,9355 = **275,7203** ton; stok akhir 97,5000.
| Produk | Tahap | Ton masuk rantai | Ton masuk tahap | Keluar | Afal | Susut (memo) |
|---|---|---|---|---|---|---|
| kertas kemasan | pulping dan pembersihan stock | 1.040,4181 ÷ hasil kali rendemen hilir = 1.349,3810 | **1.349,3810** | 1.117,2874 | 0,0000 | 232,0935 |
| kertas kemasan | mesin kertas | 1.040,4181 ÷ hasil kali rendemen hilir = 1.117,2874 | **1.117,2874** | 1.072,5959 | 0,0000 | 44,6915 |
| kertas kemasan | rewinding dan potong | 1.040,4181 ÷ hasil kali rendemen hilir = 1.072,5959 | **1.072,5959** | 1.040,4181 | 21,4519 | 10,7260 |
| kertas kemasan | converting karton gelombang | 1.040,4181 ÷ hasil kali rendemen hilir = 1.040,4181 | 0 (tidak lewat) | 0,0000 | 0,0000 | 0,0000 |
| karton gelombang | pulping dan pembersihan stock | 275,7203 ÷ hasil kali rendemen hilir = 299,6960 | 0 (tidak lewat) | 0,0000 | 0,0000 | 0,0000 |
| karton gelombang | mesin kertas | 275,7203 ÷ hasil kali rendemen hilir = 299,6960 | 0 (tidak lewat) | 0,0000 | 0,0000 | 0,0000 |
| karton gelombang | rewinding dan potong | 275,7203 ÷ hasil kali rendemen hilir = 299,6960 | 0 (tidak lewat) | 0,0000 | 0,0000 | 0,0000 |
| karton gelombang | converting karton gelombang | 275,7203 ÷ hasil kali rendemen hilir = 299,6960 | **299,6960** | 275,7203 | 14,9848 | 8,9909 |

Input produksi: kertas kemasan 1.349,3810; karton gelombang 299,6960.

### 4.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
| Tahap | Jam per shift | Jam tersedia shift dasar | Jam mesin | Utilisasi | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|
| pulping dan pembersihan stock | 23 × 8 × 1 × 0,94 = 172,96 | 518,88 | 1.349,38 × 0,2 = **269,8762** | 0,520113 | 0 | 0 |
| mesin kertas | 23 × 8 × 1 × 0,88 = 161,92 | 485,76 | 1.117,29 × 0,411523 = **459,7891** | 0,946535 | 0 | 0 |
| rewinding dan potong | 23 × 8 × 1 × 0,95 = 174,80 | 349,60 | 1.072,60 × 0,14 = **150,1634** | 0,429529 | 0 | 0 |
| converting karton gelombang | 23 × 8 × 1 × 0,88 = 161,92 | 323,84 | 299,70 × 0,95 = **284,7112** | 0,879172 | min(1; ⌈0,0000 ÷ 161,92⌉) = **0** | 0 × 38.000.000 × 1,05 = 0,00 |

Utilisasi penentu = **0,946535** (mesin kertas); faktor serap = min(1; 0,946535 ÷ 0,85) = **1**. Jam mesin per produk: kertas kemasan 879,8287; karton gelombang 284,7112 (jumlah 1.164,5399). Jam orang per produk: kertas kemasan 1.338,8666; karton gelombang 959,0272 (jumlah 2.297,8938).

### 4.3 Afal (K-23a, K-23b, K-15)
Terbentuk = 1.072,5959 × 0,02 + 299,6960 × 0,05 = **36,4367** ton; NRV = 2.300.000 × (1 − 0,1) = 2.070.000,00; nilai masuk = 75.424.008,32. Kredit: kertas kemasan 21,4519 × 2.070.000,00 = 44.405.472,03; karton gelombang 14,9848 × 2.070.000,00 = 31.018.536,29. Target stok = 43,8757 × 10 ÷ 28 = 15,6699; terjual = 11,7538 + 36,4367 − 15,6699 = **32,5206**; rata-rata = (23.934.257,48 + 75.424.008,32) ÷ (11,7538 + 36,4367) = 2.061.781,2061; beban pokok afal = **67.050.357,09**; saldo akhir 15,6699 ton, **32.307.908,71**. Penjualan afal = 32,5206 × 2.300.000 = **74.797.374,65**; beban olah dan jual = 7.479.737,46.

### 4.4 Bahan (K-24..K-27)
| Bahan | Pemakaian (ton) | Target stok | Stok awal | Beli (ton) | Beli (Rp) | Rata-rata | Pemakaian (Rp) | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| kertas bekas OCC | 1.308,8995 + 0,0000 = 1.308,8995 | 1.414,1546 × 20 ÷ 28 = 1.010,1104 | 844,4513 | 1.474,5587 | 1.474,5587 × 3.163.265,31 = **4.664.420.273,86** | (2.531.035.775,62 + 4.664.420.273,86) ÷ (844,4513 + 1.474,5587) = 3.102.813,7463 | 4.061.271.478,04 | **3.134.184.571,44** |
| pulp beli | 52,0209 + 0,0000 = 52,0209 | 56,2042 × 30 ÷ 28 = 60,2187 | 50,3428 | 61,8968 | 61,8968 × 9.000.000,00 = **557.071.541,03** | (453.085.286,16 + 557.071.541,03) ÷ (50,3428 + 61,8968) = 9.000.000,0000 | 468.188.129,03 | **541.968.698,16** |
| pati dan bahan kimia | 31,2125 + 0,0000 = 31,2125 | 33,7225 × 30 ÷ 28 = 36,1312 | 30,2057 | 37,1381 | 37,1381 × 8.000.000,00 = **297.104.821,88** | (241.645.485,95 + 297.104.821,88) ÷ (30,2057 + 37,1381) = 8.000.000,0000 | 249.700.335,48 | **289.049.972,35** |
| bahan bakar boiler | 452,3557 + 0,0000 = 452,3557 | 488,7318 × 20 ÷ 28 = 349,0942 | 291,8424 | 509,6075 | 509,6075 × 1.300.000,00 = **662.489.718,01** | (379.395.086,64 + 662.489.718,01) ÷ (291,8424 + 509,6075) = 1.300.000,0000 | 588.062.384,29 | **453.822.420,36** |
| kertas roll untuk converting | 0,0000 + 299,5761 = 299,5761 | 413,8094 × 20 ÷ 28 = 295,5782 | 193,2749 | 401,8794 | 401,8794 × 7.800.000,00 = **3.134.659.070,02** | (1.507.544.367,97 + 3.134.659.070,02) ÷ (193,2749 + 401,8794) = 7.800.000,0000 | 2.336.693.770,35 | **2.305.509.667,64** |
| lem tinta dan kemasan | 4,1617 + 11,0288 = 15,1905 | 19,7306 × 30 ÷ 28 = 21,1399 | 14,7005 | 21,6300 | 21,6300 × 12.000.000,00 = **259.559.504,86** | (176.405.634,13 + 259.559.504,86) ÷ (14,7005 + 21,6300) = 12.000.000,0000 | 182.285.821,94 | **253.679.317,05** |

OCC kertas kemasan = input produksi 1.349,3810 × 1 × (1 − 0,03); roll karton = 299,6960 × 0,9996. Jumlah pembelian 9.575.304.929,65.

### 4.5 Energi proses (K-28)
- kertas kemasan: 1.349,3810 × 60 × 1.450 × 1,010025 = 118.573.040,45 + 1.117,2874 × 350 × 1.450 × 1,010025 = 572.707.785,36 + 1.072,5959 × 20 × 1.450 × 1,010025 = 31.417.112,80 → **722.697.938,60**
- karton gelombang: 299,6960 × 90 × 1.450 × 1,010025 = 39.502.409,41 → **39.502.409,41**

### 4.6 SDM (K-51..K-58)
Upah harian engine (L2.E3.UPAH_VARIABEL) = jam orang tahap JAM (375,4086 + 959,0272) × 22.000 × 1,05 = **30.825.466,72**; ditambah biaya shift 0,00 → upah harian dan borongan LANGSUNG 30.825.466,72.
| Kelompok | Dasar upah | Gaji (× (1 + lembur)) | Upah harian + shift | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | THR dibayar | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.565.000,00 | 269.346.000,00 | 30.825.466,72 | 20.405.000,00 | 20.405.000,00 | 25.073.664,00 | **366.055.130,72** | 53.602.047,63 | 8.954.880,00 | 0,00 | 200.810.000,00 |
| TIDAK_LANGSUNG | 4.725.000,00 | 69.457.500,00 | 0,00 | 5.512.500,00 | 5.512.500,00 | 6.773.760,00 | **87.256.260,00** | 12.403.125,00 | 2.419.200,00 | 0,00 | 57.025.000,00 |
| STAF_PABRIK | 8.400.000,00 | 58.800.000,00 | 0,00 | 4.900.000,00 | 4.900.000,00 | 6.021.120,00 | **74.621.120,00** | 10.500.000,00 | 2.150.400,00 | 0,00 | 51.800.000,00 |
| JUAL | 6.300.000,00 | 37.800.000,00 | 0,00 | 3.150.000,00 | 3.150.000,00 | 3.870.720,00 | **47.970.720,00** | 6.750.000,00 | 1.382.400,00 | 0,00 | 33.300.000,00 |
| UMUM | 10.500.000,00 | 94.500.000,00 | 0,00 | 7.875.000,00 | 7.875.000,00 | 9.586.800,00 | **119.836.800,00** | 16.875.000,00 | 3.423.857,14 | 0,00 | 82.750.000,00 |

### 4.7 Overhead dan biaya produk (K-29..K-35)
| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap terserap | Alokasi kertas kemasan | Alokasi karton gelombang |
|---|---|---|---|---|---|---|
| SDM tidak langsung | 87.256.260,00 | 17.451.252,00 | 69.805.008,00 | 69.805.008,00 | 50.839.813,11 | 36.416.446,89 |
| staf pabrik | 74.621.120,00 | 0,00 | 74.621.120,00 | 74.621.120,00 | 43.477.955,56 | 31.143.164,44 |
| penyusutan pabrik | 201.896.331,29 | 0,00 | 201.896.331,29 | 201.896.331,29 | 152.535.938,06 | 49.360.393,22 |
| listrik pabrik | 60.601.500,00 | 36.360.900,00 | 24.240.600,00 | 24.240.600,00 | 45.785.411,71 | 14.816.088,29 |
| air dan utilitas | 25.250.625,00 | 12.625.312,50 | 12.625.312,50 | 12.625.312,50 | 19.077.254,88 | 6.173.370,12 |
| pemeliharaan mesin | 90.902.250,00 | 36.360.900,00 | 54.541.350,00 | 54.541.350,00 | 68.678.117,56 | 22.224.132,44 |
| pemeliharaan bangunan | 10.100.250,00 | 0,00 | 10.100.250,00 | 10.100.250,00 | 7.345.636,36 | 2.754.613,64 |
| rumah tangga pabrik | 8.080.200,00 | 0,00 | 8.080.200,00 | 8.080.200,00 | 4.707.924,20 | 3.372.275,80 |
| mutu dan sanitasi | 12.120.300,00 | 3.636.090,00 | 8.484.210,00 | 8.484.210,00 | 9.581.195,41 | 2.539.104,59 |
| asuransi pabrik | 18.180.450,00 | 0,00 | 18.180.450,00 | 18.180.450,00 | 13.735.623,51 | 4.444.826,49 |

Penyusutan pabrik = 201.896.331,29. Bagian mengikuti kegiatan = (25.000 + 15.000 + 60.000) × 1.164,5399 × 1,010025 = 117.621.441,06 (listrik 29.405.360,27, air 17.643.216,16, pemeliharaan mesin 70.572.864,64). Beban kapasitas menganggur = jumlah (tetap − terserap) = **0,00**.

| Produk | Bahan | Upah langsung (jam orang) | Energi | Overhead (alokasi + gerak) | Kredit afal | Biaya produksi | WIP akhir | Biaya per ton | Beban pokok | Susut opname | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| kertas kemasan | 5.417.162.393,94 | 213.281.825,68 | 722.697.938,60 | 415.764.870,37 + 88.864.897,81 | 44.405.472,03 | **6.813.366.454,37** | 6.813.366.454,37 × 1 ÷ 28 = 243.334.516,23 | (2.520.769.783,89 + 6.705.466.856,64) ÷ (370,3226 + 1.040,4181) = 6.539.994,91 | 820 × = **5.362.795.827,27** | 4.843.815,59 | 3.858.596.997,67 |
| karton gelombang | 2.469.039.525,19 | 152.773.305,05 | 39.502.409,41 | 173.244.415,91 + 28.756.543,25 | 31.018.536,29 | **2.832.297.662,52** | 2.832.297.662,52 × 2 ÷ 28 = 202.306.975,89 | (544.950.493,59 + 2.801.644.235,43) ÷ (51,9355 + 275,7203) = 10.213.750,72 | 230 × = **2.349.162.665,57** | 1.591.368,26 | 995.840.695,19 |

### 4.8 Laba rugi (K-10..K-16, K-37, K-40..K-45, K-83..K-87)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| kertas kemasan | pabrik karton dan konverter | 5.832.960.000,00 | 87.494.400,00 | 0,00 | 0,00 | 5.745.465.600,00 |
| kertas kemasan | pabrik pengguna kemasan | 1.035.648.000,00 | 10.356.480,00 | 4.142.592,00 | 2.050.583,04 | 1.019.098.344,96 |
| karton gelombang | pabrik pengguna kemasan | 3.022.338.000,00 | 30.223.380,00 | 12.089.352,00 | 5.984.229,24 | 2.974.041.038,76 |

- Pendapatan bersih = neto 9.738.604.983,72 + afal 74.797.374,65 = **9.813.402.358,37**
- Beban pokok = produk 7.711.958.492,85 + menganggur 0,00 + susut opname 6.435.183,84 + afal 67.050.357,09 = **7.785.444.033,78**; laba kotor 2.027.958.324,58
- Beban penjualan = kirim 231.000.000,00 + komisi 28.727.328,00 + promosi 12.120.300,00 + SDM JUAL 47.970.720,00 + penyusutan JUAL 11.250.000,00 + kerugian piutang (244.964.511,13 − 257.839.761,70) -12.875.250,57 + olah afal 7.479.737,46 = **325.672.834,89**
- Beban umum = beban tunai 34.340.850,00 + SDM UMUM 119.836.800,00 + penyusutan UMUM 4.166.666,67 + imbalan 9.000.000,00 + amortisasi 6.500.000,00 = **173.844.316,67**
- Lain-lain = laba pelepasan 0,00 + input 4.000.000,00 = **4.000.000,00**; laba usaha **1.532.441.173,03**; penyusutan total 217.312.997,95; EBITDA 1.749.754.170,98
- Keuangan = bunga KI 13.750.000.000,00 × 0,12 ÷ 12 = 137.500.000,00 + bunga RK 0,00 × 0,15 ÷ 12 = 0,00 + bunga sewa 0,00 − pendapatan bunga 1.500.000,00 = **136.000.000,00**
- Laba sebelum pajak **1.396.441.173,03**; PKP kumulatif 2.710.077.164,31; PPh tahun berjalan 596.216.976,15; beban pajak kini **308.977.058,07**; laba bersih **1.087.464.114,96**

### 4.9 Pajak, modal kerja, neraca, arus kas (K-80..K-103)
- PPN keluaran = neto 9.738.604.983,72 × 0,11 + afal 74.797.374,65 × 0,11 = 1.079.474.259,42; dasar non-bahan 1.389.998.251,53; PPN masukan = (bahan 9.575.304.929,65 + non-bahan 1.389.998.251,53 + capex 600.000.000,00) × 0,11 × 0,95 = 1.208.574.182,43; setoran 490.423.391,61; saldo PPN = 490.423.391,61 + 1.079.474.259,42 − 1.208.574.182,43 − 490.423.391,61 = **-129.099.923,01** (bertanda, di liabilitas)
- Utang PPh = 137.239.918,08 + 308.977.058,07 − 150.000.000,00 = **296.216.976,15**
- Piutang: pabrik karton dan konverter 5.745.465.600,00 × 1,11 × 45 ÷ 28 = 10.249.500.240,00; pabrik pengguna kemasan 3.993.139.383,72 × 1,11 × 60 ÷ 28 = 9.497.967.248,42. Utang bahan 11.331.347.458,72; utang lain 1.096.609.334,87; akrual 203.463.966,80; imbalan 906.000.000,00.
- Aset modal kerja **31.878.104.717,98**; liabilitas modal kerja **14.332.368.723,29**
- Kas: operasi = laba 1.087.464.114,96 + penyusutan 217.312.997,95 − laba lepas 0,00 − (ΔMK aset 2.574.394.890,33) + ΔMK liab 5.613.275.169,86 = **4.343.657.392,45**; investasi = 0,00 − 600.000.000,00 = **-600.000.000,00**; pendanaan dasar = −angsuran 250.000.000,00 − pokok sewa 45.000.000,00 − dividen 0,00 = -295.000.000,00; kas sebelum revolver 9.597.153.858,09; revolver 0,00; pendanaan **-295.000.000,00**; kas akhir **9.597.153.858,09** (metode langsung 9.597.153.858,09).
- Neraca: aset tetap neto 25.937.500.000,00 + AdP 0,00 + hak guna 925.282.286,24; jumlah aset **68.338.040.862,31** = liabilitas **28.752.880.674,15** (pinjaman 13.500.000.000,00, sewa 920.511.950,86) + ekuitas **39.585.160.188,16** (saldo laba 19.585.160.188,16).

## 5. Maret 2027 (2027-03, 31 hari, hari kerja 26)

### 5.1 Barang jadi dan alur massa (K-23, K-21)
- **kertas kemasan**: target stok = jual bulan itu (K-03) 1.180 × 14 ÷ 31 = 532,9032; dihapus = 590,0000 × 0,002 = 1,1800; produksi = 1.180 + 532,9032 + 1,1800 − 590,0000 = **1.124,0832** ton; stok akhir 532,9032.
- **karton gelombang**: target stok = jual bulan itu (K-03) 390 × 7 ÷ 31 = 88,0645; dihapus = 97,5000 × 0,003 = 0,2925; produksi = 390 + 88,0645 + 0,2925 − 97,5000 = **380,8570** ton; stok akhir 88,0645.
| Produk | Tahap | Ton masuk rantai | Ton masuk tahap | Keluar | Afal | Susut (memo) |
|---|---|---|---|---|---|---|
| kertas kemasan | pulping dan pembersihan stock | 1.124,0832 ÷ hasil kali rendemen hilir = 1.457,8914 | **1.457,8914** | 1.207,1340 | 0,0000 | 250,7573 |
| kertas kemasan | mesin kertas | 1.124,0832 ÷ hasil kali rendemen hilir = 1.207,1340 | **1.207,1340** | 1.158,8487 | 0,0000 | 48,2854 |
| kertas kemasan | rewinding dan potong | 1.124,0832 ÷ hasil kali rendemen hilir = 1.158,8487 | **1.158,8487** | 1.124,0832 | 23,1770 | 11,5885 |
| kertas kemasan | converting karton gelombang | 1.124,0832 ÷ hasil kali rendemen hilir = 1.124,0832 | 0 (tidak lewat) | 0,0000 | 0,0000 | 0,0000 |
| karton gelombang | pulping dan pembersihan stock | 380,8570 ÷ hasil kali rendemen hilir = 413,9750 | 0 (tidak lewat) | 0,0000 | 0,0000 | 0,0000 |
| karton gelombang | mesin kertas | 380,8570 ÷ hasil kali rendemen hilir = 413,9750 | 0 (tidak lewat) | 0,0000 | 0,0000 | 0,0000 |
| karton gelombang | rewinding dan potong | 380,8570 ÷ hasil kali rendemen hilir = 413,9750 | 0 (tidak lewat) | 0,0000 | 0,0000 | 0,0000 |
| karton gelombang | converting karton gelombang | 380,8570 ÷ hasil kali rendemen hilir = 413,9750 | **413,9750** | 380,8570 | 20,6988 | 12,4193 |

Input produksi: kertas kemasan 1.457,8914; karton gelombang 413,9750.

### 5.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
| Tahap | Jam per shift | Jam tersedia shift dasar | Jam mesin | Utilisasi | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|
| pulping dan pembersihan stock | 26 × 8 × 1 × 0,94 = 195,52 | 586,56 | 1.457,89 × 0,2 = **291,5783** | 0,497099 | 0 | 0 |
| mesin kertas | 26 × 8 × 1 × 0,88 = 183,04 | 549,12 | 1.207,13 × 0,411523 = **496,7630** | 0,904653 | 0 | 0 |
| rewinding dan potong | 26 × 8 × 1 × 0,95 = 197,60 | 395,20 | 1.158,85 × 0,14 = **162,2388** | 0,410523 | 0 | 0 |
| converting karton gelombang | 26 × 8 × 1 × 0,88 = 183,04 | 366,08 | 413,98 × 0,95 = **393,2763** | 1,074291 | min(1; ⌈27,1963 ÷ 183,04⌉) = **1** | 1 × 38.000.000 × 1,05 = 39.900.000,00 |

Utilisasi penentu = **1,074291** (converting karton gelombang); faktor serap = min(1; 1,074291 ÷ 0,85) = **1**. Jam mesin per produk: kertas kemasan 950,5801; karton gelombang 393,2763 (jumlah 1.343,8563). Jam orang per produk: kertas kemasan 1.446,5315; karton gelombang 1.324,7201 (jumlah 2.771,2515).

### 5.3 Afal (K-23a, K-23b, K-15)
Terbentuk = 1.158,8487 × 0,02 + 413,9750 × 0,05 = **43,8757** ton; NRV = 2.450.000 × (1 − 0,1) = 2.205.000,00; nilai masuk = 96.745.972,75. Kredit: kertas kemasan 23,1770 × 2.205.000,00 = 51.105.227,07; karton gelombang 20,6988 × 2.205.000,00 = 45.640.745,68. Target stok = 43,8757 × 10 ÷ 31 = 14,1535; terjual = 15,6699 + 43,8757 − 14,1535 = **45,3922**; rata-rata = (32.307.908,71 + 96.745.972,75) ÷ (15,6699 + 43,8757) = 2.167.310,8437; beban pokok afal = **98.378.935,11**; saldo akhir 14,1535 ton, **30.674.946,36**. Penjualan afal = 45,3922 × 2.450.000 = **111.210.808,41**; beban olah dan jual = 11.121.080,84.

### 5.4 Bahan (K-24..K-27)
| Bahan | Pemakaian (ton) | Target stok | Stok awal | Beli (ton) | Beli (Rp) | Rata-rata | Pemakaian (Rp) | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| kertas bekas OCC | 1.414,1546 + 0,0000 = 1.414,1546 | 1.414,1546 × 28 ÷ 31 = 1.277,3009 | 1.010,1104 | 1.681,3451 | 1.681,3451 × 2.959.183,67 = **4.975.409.047,58** | (3.134.184.571,44 + 4.975.409.047,58) ÷ (1.010,1104 + 1.681,3451) = 3.013.088,4223 | 4.260.972.918,47 | **3.848.620.700,55** |
| pulp beli | 56,2042 + 0,0000 = 56,2042 | 56,2042 × 30 ÷ 31 = 54,3911 | 60,2187 | 50,3765 | 50,3765 × 9.000.000,00 = **453.388.867,92** | (541.968.698,16 + 453.388.867,92) ÷ (60,2187 + 50,3765) = 9.000.000,0000 | 505.837.451,61 | **489.520.114,46** |
| pati dan bahan kimia | 33,7225 + 0,0000 = 33,7225 | 33,7225 × 30 ÷ 31 = 32,6347 | 36,1312 | 30,2259 | 30,2259 × 8.000.000,00 = **241.807.396,22** | (289.049.972,35 + 241.807.396,22) ÷ (36,1312 + 30,2259) = 8.000.000,0000 | 269.779.974,19 | **261.077.394,38** |
| bahan bakar boiler | 488,7318 + 0,0000 = 488,7318 | 488,7318 × 20 ÷ 31 = 315,3109 | 349,0942 | 454,9485 | 454,9485 × 1.300.000,00 = **591.433.089,76** | (453.822.420,36 + 591.433.089,76) ÷ (349,0942 + 454,9485) = 1.300.000,0000 | 635.351.388,50 | **409.904.121,61** |
| kertas roll untuk converting | 0,0000 + 413,8094 = 413,8094 | 413,8094 × 20 ÷ 31 = 266,9738 | 295,5782 | 385,2051 | 385,2051 × 7.800.000,00 = **3.004.599.695,89** | (2.305.509.667,64 + 3.004.599.695,89) ÷ (295,5782 + 385,2051) = 7.800.000,0000 | 3.227.713.534,69 | **2.082.395.828,83** |
| lem tinta dan kemasan | 4,4963 + 15,2343 = 19,7306 | 19,7306 × 30 ÷ 31 = 19,0941 | 21,1399 | 17,6848 | 17,6848 × 12.000.000,00 = **212.217.751,25** | (253.679.317,05 + 212.217.751,25) ÷ (21,1399 + 17,6848) = 12.000.000,0000 | 236.767.362,58 | **229.129.705,72** |

OCC kertas kemasan = input produksi 1.457,8914 × 1 × (1 − 0,03); roll karton = 413,9750 × 0,9996. Jumlah pembelian 9.478.855.848,62.

### 5.5 Energi proses (K-28)
- kertas kemasan: 1.457,8914 × 60 × 1.450 × 1,015075125 = 128.748.625,38 + 1.207,1340 × 350 × 1.450 × 1,015075125 = 621.855.860,59 + 1.158,8487 × 20 × 1.450 × 1,015075125 = 34.113.235,78 → **784.717.721,75**
- karton gelombang: 413,9750 × 90 × 1.450 × 1,015075125 = 54.838.154,42 → **54.838.154,42**

### 5.6 SDM (K-51..K-58)
Upah harian engine (L2.E3.UPAH_VARIABEL) = jam orang tahap JAM (405,5970 + 1.324,7201) × 22.000 × 1,05 = **39.970.324,93**; ditambah biaya shift 39.900.000,00 → upah harian dan borongan LANGSUNG 79.870.324,93.
| Kelompok | Dasar upah | Gaji (× (1 + lembur)) | Upah harian + shift | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | THR dibayar | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.565.000,00 | 269.346.000,00 | 79.870.324,93 | 20.405.000,00 | 20.405.000,00 | 25.073.664,00 | **415.099.988,93** | 56.325.213,70 | 8.088.278,71 | 221.215.000,00 | 0,00 |
| TIDAK_LANGSUNG | 4.725.000,00 | 69.457.500,00 | 0,00 | 5.512.500,00 | 5.512.500,00 | 6.773.760,00 | **87.256.260,00** | 11.202.822,58 | 2.185.083,87 | 62.537.500,00 | 0,00 |
| STAF_PABRIK | 8.400.000,00 | 58.800.000,00 | 0,00 | 4.900.000,00 | 4.900.000,00 | 6.021.120,00 | **74.621.120,00** | 9.483.870,97 | 1.942.296,77 | 56.700.000,00 | 0,00 |
| JUAL | 6.300.000,00 | 37.800.000,00 | 0,00 | 3.150.000,00 | 3.150.000,00 | 3.870.720,00 | **47.970.720,00** | 6.096.774,19 | 1.248.619,35 | 36.450.000,00 | 0,00 |
| UMUM | 10.500.000,00 | 94.500.000,00 | 0,00 | 7.875.000,00 | 7.875.000,00 | 9.586.800,00 | **119.836.800,00** | 15.241.935,48 | 3.092.516,13 | 90.625.000,00 | 0,00 |

### 5.7 Overhead dan biaya produk (K-29..K-35)
| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap terserap | Alokasi kertas kemasan | Alokasi karton gelombang |
|---|---|---|---|---|---|---|
| SDM tidak langsung | 87.256.260,00 | 17.451.252,00 | 69.805.008,00 | 69.805.008,00 | 45.545.821,08 | 41.710.438,92 |
| staf pabrik | 74.621.120,00 | 0,00 | 74.621.120,00 | 74.621.120,00 | 38.950.559,88 | 35.670.560,12 |
| penyusutan pabrik | 201.896.331,29 | 0,00 | 201.896.331,29 | 201.896.331,29 | 142.811.864,32 | 59.084.466,97 |
| listrik pabrik | 60.904.507,50 | 36.542.704,50 | 24.361.803,00 | 24.361.803,00 | 43.080.952,52 | 17.823.554,98 |
| air dan utilitas | 25.376.878,12 | 12.688.439,06 | 12.688.439,06 | 12.688.439,06 | 17.950.396,88 | 7.426.481,24 |
| pemeliharaan mesin | 91.356.761,25 | 36.542.704,50 | 54.814.056,75 | 54.814.056,75 | 64.621.428,78 | 26.735.332,47 |
| pemeliharaan bangunan | 10.150.751,25 | 0,00 | 10.150.751,25 | 10.150.751,25 | 7.382.364,55 | 2.768.386,70 |
| rumah tangga pabrik | 8.120.601,00 | 0,00 | 8.120.601,00 | 8.120.601,00 | 4.238.772,56 | 3.881.828,44 |
| mutu dan sanitasi | 12.180.901,50 | 3.654.270,45 | 8.526.631,05 | 8.526.631,05 | 9.098.266,28 | 3.082.635,22 |
| asuransi pabrik | 18.271.352,25 | 0,00 | 18.271.352,25 | 18.271.352,25 | 12.924.285,76 | 5.347.066,49 |

Penyusutan pabrik = 201.896.331,29. Bagian mengikuti kegiatan = (25.000 + 15.000 + 60.000) × 1.343,8563 × 1,015075125 = 136.411.514,04 (listrik 34.102.878,51, air 20.461.727,11, pemeliharaan mesin 81.846.908,43). Beban kapasitas menganggur = jumlah (tetap − terserap) = **0,00**.

| Produk | Bahan | Upah langsung (jam orang) | Energi | Overhead (alokasi + gerak) | Kredit afal | Biaya produksi | WIP akhir | Biaya per ton | Beban pokok | Susut opname | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| kertas kemasan | 5.725.897.727,61 | 216.672.933,57 | 784.717.721,75 | 386.604.712,59 + 96.491.018,49 | 51.105.227,07 | **7.159.278.886,94** | 7.159.278.886,94 × 1 ÷ 31 = 230.944.480,22 | (3.858.596.997,67 + 7.171.668.922,95) ÷ (590,0000 + 1.124,0832) = 6.435.081,89 | 1.180 × = **7.593.396.627,64** | 7.593.396,63 | 3.429.275.896,35 |
| karton gelombang | 3.410.524.902,43 | 198.427.055,36 | 54.838.154,42 | 203.530.751,57 + 39.920.495,55 | 45.640.745,68 | **3.861.600.613,65** | 3.861.600.613,65 × 2 ÷ 31 = 249.135.523,46 | (995.840.695,19 + 3.814.772.066,08) ÷ (97,5000 + 380,8570) = 10.056.532,25 | 390 × = **3.922.047.578,77** | 2.941.535,68 | 885.623.646,82 |

### 5.8 Laba rugi (K-10..K-16, K-37, K-40..K-45, K-83..K-87)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| kertas kemasan | pabrik karton dan konverter | 8.332.800.000,00 | 124.992.000,00 | 0,00 | 0,00 | 8.207.808.000,00 |
| kertas kemasan | pabrik pengguna kemasan | 1.553.472.000,00 | 15.534.720,00 | 6.213.888,00 | 3.075.874,56 | 1.528.647.517,44 |
| karton gelombang | pabrik pengguna kemasan | 5.124.834.000,00 | 51.248.340,00 | 20.499.336,00 | 10.147.171,32 | 5.042.939.152,68 |

- Pendapatan bersih = neto 14.779.394.670,12 + afal 111.210.808,41 = **14.890.605.478,53**
- Beban pokok = produk 11.515.444.206,40 + menganggur 0,00 + susut opname 10.534.932,31 + afal 98.378.935,11 = **11.624.358.073,82**; laba kotor 3.266.247.404,71
- Beban penjualan = kirim 351.000.000,00 + komisi 41.039.040,00 + promosi 12.180.901,50 + SDM JUAL 47.970.720,00 + penyusutan JUAL 0,00 + kerugian piutang (344.026.296,11 − 244.964.511,13) 99.061.784,98 + olah afal 11.121.080,84 = **562.373.527,33**
- Beban umum = beban tunai 34.512.554,25 + SDM UMUM 119.836.800,00 + penyusutan UMUM 4.166.666,67 + imbalan 9.000.000,00 + amortisasi 6.500.000,00 = **174.016.020,92**
- Lain-lain = laba pelepasan -77.500.000,00 + input 0,00 = **-77.500.000,00**; laba usaha **2.452.357.856,47**; penyusutan total 206.062.997,95; EBITDA 2.658.420.854,42
- Keuangan = bunga KI 13.500.000.000,00 × 0,12 ÷ 12 = 135.000.000,00 + bunga RK 0,00 × 0,15 ÷ 12 = 0,00 + bunga sewa 9.205.119,51 − pendapatan bunga 1.500.000,00 = **142.705.119,51**
- Laba sebelum pajak **2.309.652.736,96**; PKP kumulatif 5.027.729.901,27; PPh tahun berjalan 1.106.100.578,28; beban pajak kini **509.883.602,13**; laba bersih **1.799.769.134,83**

### 5.9 Pajak, modal kerja, neraca, arus kas (K-80..K-103)
- PPN keluaran = neto 14.779.394.670,12 × 0,11 + afal 111.210.808,41 × 0,11 = 1.637.966.602,64; dasar non-bahan 1.611.143.679,68; PPN masukan = (bahan 9.478.855.848,62 + non-bahan 1.611.143.679,68 + capex 0,00) × 0,11 × 0,95 = 1.158.904.950,71; setoran 0,00; saldo PPN = -129.099.923,01 + 1.637.966.602,64 − 1.158.904.950,71 − 0,00 = **349.961.728,92** (bertanda, di liabilitas)
- Utang PPh = 296.216.976,15 + 509.883.602,13 − 150.000.000,00 = **656.100.578,28**
- Piutang: pabrik karton dan konverter 8.207.808.000,00 × 1,11 × 45 ÷ 31 = 13.225.161.600,00; pabrik pengguna kemasan 6.571.586.670,12 × 1,11 × 60 ÷ 31 = 14.118.312.007,42. Utang bahan 10.131.673.824,00; utang lain 1.148.069.802,71; akrual 199.490.596,34; imbalan 915.000.000,00.
- Aset modal kerja **39.204.249.670,09**; liabilitas modal kerja **13.640.731.442,02**
- Kas: operasi = laba 1.799.769.134,83 + penyusutan 206.062.997,95 − laba lepas -77.500.000,00 − (ΔMK aset 7.326.144.952,11) + ΔMK liab -691.637.281,27 = **-5.934.450.100,60**; investasi = 600.000.000,00 − 0,00 = **600.000.000,00**; pendanaan dasar = −angsuran 250.000.000,00 − pokok sewa 35.794.880,49 − dividen 800.000.000,00 = -1.085.794.880,49; kas sebelum revolver 3.176.908.877,00; revolver 0,00; pendanaan **-1.085.794.880,49**; kas akhir **3.176.908.877,00** (metode langsung 3.176.908.877,00).
- Neraca: aset tetap neto 25.094.166.666,67 + AdP 0,00 + hak guna 885.052.621,62; jumlah aset **68.360.377.835,38** = liabilitas **27.775.448.512,39** (pinjaman 13.250.000.000,00, sewa 884.717.070,37) + ekuitas **40.584.929.322,99** (saldo laba 20.584.929.322,99).

## 6. Ringkasan kunci (rupiah dibulatkan)
| Pos | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| L1.13.PPH_YTD | 287.239.918 | 596.216.976 | 1.106.100.578 |
| L1.13.PPH | 287.239.918 | 308.977.058 | 509.883.602 |
| L1.13.PAJAK_TANGGUHAN | 0 | 0 | 0 |
| L1.13.UTANG_PPH | 137.239.918 | 296.216.976 | 656.100.578 |
| L1.13.PPH_FINAL | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | 1.260.451.266 | 1.079.474.259 | 1.637.966.603 |
| L1.13.DASAR_BELI_LAIN | 1.110.366.869 | 1.389.998.252 | 1.611.143.680 |
| L1.13.PPN_MASUKAN | 770.027.874 | 1.208.574.182 | 1.158.904.951 |
| L1.13.SETOR_PPN | 300.000.000 | 490.423.392 | 0 |
| L1.13.SALDO_PPN | 490.423.392 | -129.099.923 | 349.961.729 |
| L1.13.OCI_UKUR_ULANG | 0 | 0 | 0 |
| L1.13.OCI_LINDUNG | 0 | 0 | 0 |
| L1.13.OCI | 0 | 0 | 0 |
| L1.13.AKUM_OCI | 0 | 0 | 0 |
| L1.13.MODAL | 20.000.000.000 | 20.000.000.000 | 20.000.000.000 |
| L1.13.SALDO_LABA | 18.497.696.073 | 19.585.160.188 | 20.584.929.323 |
| L1.15.PENDAPATAN | 11.458.647.872 | 9.813.402.358 | 14.890.605.479 |
| L1.15.HPP | 9.479.974.625 | 7.785.444.034 | 11.624.358.074 |
| L1.15.LABA_KOTOR | 1.978.673.247 | 2.027.958.325 | 3.266.247.405 |
| L1.15.BEBAN_JUAL | 350.113.789 | 325.672.835 | 562.373.527 |
| L1.15.BEBAN_UMUM | 173.673.467 | 173.844.317 | 174.016.021 |
| L1.15.LAIN | 0 | 4.000.000 | -77.500.000 |
| L1.15.EBIT | 1.454.885.991 | 1.532.441.173 | 2.452.357.856 |
| L1.15.PENY_TOTAL | 165.416.667 | 217.312.998 | 206.062.998 |
| L1.15.EBITDA | 1.620.302.658 | 1.749.754.171 | 2.658.420.854 |
| L1.15.KEUANGAN | 157.250.000 | 136.000.000 | 142.705.120 |
| L1.15.LSP | 1.297.635.991 | 1.396.441.173 | 2.309.652.737 |
| L1.15.LABA_BERSIH | 1.010.396.073 | 1.087.464.115 | 1.799.769.135 |
| L1.15.LABA_KOMPREHENSIF | 1.010.396.073 | 1.087.464.115 | 1.799.769.135 |
| L1.15.KAS | 6.148.496.466 | 9.597.153.858 | 3.176.908.877 |
| L1.15.MK_ASET | 29.303.709.828 | 31.878.104.718 | 39.204.249.670 |
| L1.15.MK_LIAB | 8.719.093.553 | 14.332.368.723 | 13.640.731.442 |
| L1.15.TOTAL_ASET | 60.966.789.627 | 68.338.040.862 | 68.360.377.835 |
| L1.15.TOTAL_LIAB | 22.469.093.553 | 28.752.880.674 | 27.775.448.512 |
| L1.15.EKUITAS | 38.497.696.073 | 39.585.160.188 | 40.584.929.323 |
| L1.15.AK_OPERASI | 5.798.496.466 | 4.343.657.392 | -5.934.450.101 |
| L1.15.AK_INVESTASI | -900.000.000 | -600.000.000 | 600.000.000 |
| L1.15.AK_PENDANAAN_DASAR | -250.000.000 | -295.000.000 | -1.085.794.880 |
| L1.15.AK_PENDANAAN | -1.750.000.000 | -295.000.000 | -1.085.794.880 |
| L1.15.ARUS_KAS_BERSIH | 3.148.496.466 | 3.448.657.392 | -6.420.244.981 |


## 7. Akun TB BIAYA_DISERAP (revisi 11; bagian O.2, K-34)

Pengurang beban, bersaldo kredit, tanpa saldo pembuka. Arus sebulan = minus jumlah semua produk dari upah langsung (K-33), energi proses (K-28), dan overhead per produk (K-32, K-29a). Bahan, beban menganggur, saldo WIP, dan kredit produk ikutan tidak ikut.

| Rp | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| Upah langsung ke produk | 360.835.386 | 366.055.131 | 415.099.989 |
| Energi proses | 479.478.187 | 762.200.348 | 839.555.876 |
| Overhead: alokasi sepuluh pool | 480.139.209 | 589.009.286 | 590.135.464 |
| Overhead: bagian mengikuti kegiatan | 80.702.387 | 117.621.441 | 136.411.514 |
| Biaya konversi bulan itu | 1.401.155.169 | 1.834.886.206 | 1.981.202.843 |
| **AKUN:BIAYA_DISERAP (kumulatif)** | -1.401.155.169 | -3.236.041.375 | -5.217.244.218 |
| Pemeriksaan arah kedua: SDM LANGSUNG + energi + sepuluh pool − menganggur | 1.401.155.169 | 1.834.886.206 | 1.981.202.843 |
| HPP + AFKIR + HPP_IKUTAN kumulatif | 9.424.121.454 | 17.209.565.488 | 28.833.923.561 |
| Pemakaian bahan kumulatif | 5.513.709.287 | 13.399.911.206 | 22.536.333.836 |
| Kenaikan WIP, barang jadi, dan ikutan sejak saldo pembuka | -2.509.256.998 | -573.612.906 | -1.080.345.507 |
| Akun laba rugi selain IDLE = − laba bersih kumulatif | -1.010.396.073 | -2.097.860.188 | -3.897.629.323 |

Kontrol TB (pecahan penuh, dijalankan `tulis.py` dan `hitung.py`): jumlah akun neraca termasuk saldo laba nol tiap bulan; jumlah akun laba rugi selain IDLE = minus laba bersih kumulatif; HPP + AFKIR + HPP_IKUTAN = bahan + biaya konversi − kenaikan persediaan; arus BIAYA_DISERAP cocok dari dua arah. Semua selisih nol.
