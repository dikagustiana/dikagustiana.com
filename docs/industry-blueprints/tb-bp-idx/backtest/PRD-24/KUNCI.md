# KUNCI PRD-24: pabrik rekaan alat kesehatan sekali pakai

Disusun dari `KEBIJAKAN.md` PRD-24, `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan masukan yang sudah ditetapkan (`masukan/*.csv`, tidak diubah). Pola hitung lapis umum mengikuti hitung tangan PRD-03 (sudah teruji), disesuaikan butir bertanda †. Tidak ada rumus registry, paket, folder tertutup, skrip mesin, atau keluaran mesin yang dibaca.

Angka ditampilkan 2 desimal (titik = ribuan, koma = desimal); hitungan dilakukan dengan pecahan penuh (K-01) dan hanya dibulatkan saat ditulis ke `kunci.csv` (rupiah) dan `kunci_rinci.csv` (6 desimal). Skrip: `/home/claude/skenario_prd24/kunci/hitung.py`, `tulis.py`, `kunci_md.py`.

## 1. Cerita bisnis

Pabrik rekaan alat kesehatan sekali pakai dengan empat produk (satuan box): **sarung tangan** (compounding → lini celup → inspeksi dan kemas), **masker medis** (perakitan masker → inspeksi dan kemas), **kasa dan perban** (potong dan lipat kasa → inspeksi dan kemas), dan **produk steril** (potong dan lipat kasa → sterilisasi EO dengan jasa luar per siklus → inspeksi dan kemas, lalu karantina 7 hari). Empat kanal: distributor alat kesehatan, rumah sakit dan klinik, ritel dan apotek, dan ekspor (tanpa PPN). Sebagian SKU produk steril tertahan izin edar (20% Januari, 10% Februari, pulih Maret), dan 2% SKU masker tertahan setiap bulan; penjualan itu hilang. Permintaan sarung tangan naik tajam di Maret sehingga stok target Februari menaikkan produksi Februari; lini celup kekurangan jam di Februari dan membuka satu shift cadangan. Januari utilisasi penentu di bawah normal sehingga sebagian overhead tetap menjadi beban kapasitas menganggur. Ruang aerasi steril baru dibangun Januari–Februari, siap pakai Februari; gudang karantina dan barang jadi disewa mulai Februari (PSAK 116); kendaraan distribusi dijual Maret. THR dibayar Maret dan dividen Rp500 juta dibagikan Maret, sehingga rekening koran ditarik untuk menjaga kas minimum Rp700 juta.

## 2. Angka masukan dalam bahasa biasa

| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 5 | 26 | 1.003000000 | 1.0650 |
| 2027-02 | 28 | 4 | 24 | 1.006009000 | 1.0650 |
| 2027-03 | 31 | 7 | 24 | 1.009027027 | 1.0650 |

Inflasi 0,3% per bulan; kenaikan upah 6,5% diisi Januari (berlaku penuh mulai Januari, K-07). Semua input skenario kosong.

### Permintaan, SKU tertahan, harga (K-10..K-15)
| Produk | Kanal | Permintaan Jan / Feb / Mar | Tertahan Jan / Feb / Mar | Harga per box Jan / Feb / Mar | Potongan | Klaim | Retur |
|---|---|---|---|---|---|---|---|
| sarung tangan | distributor alat kesehatan | 33.000 / 35.000 / 42.000 | 0% / 0% / 0% | 44.000 / 44.000 / 44.000 | 5% | 0% | 0,5% |
| sarung tangan | rumah sakit dan klinik | 16.500 / 17.500 / 21.000 | 0% / 0% / 0% | 47.000 / 47.000 / 47.000 | 2% | 0,4% | 0,3% |
| sarung tangan | ritel dan apotek | 6.600 / 7.000 / 8.400 | 0% / 0% / 0% | 53.000 / 53.000 / 53.000 | 8% | 0% | 1% |
| sarung tangan | ekspor | 9.900 / 10.500 / 12.600 | 0% / 0% / 0% | 42.000 / 42.000 / 43.500 | 0% | 0% | 0,2% |
| masker medis | distributor alat kesehatan | 38.250 / 36.000 / 42.750 | 2% / 2% / 2% | 15.000 / 15.000 / 15.000 | 5% | 0% | 0,5% |
| masker medis | rumah sakit dan klinik | 25.500 / 24.000 / 28.500 | 2% / 2% / 2% | 16.500 / 16.500 / 16.500 | 2% | 0% | 0% |
| masker medis | ritel dan apotek | 17.000 / 16.000 / 19.000 | 2% / 2% / 2% | 19.500 / 19.500 / 19.500 | 8% | 0% | 1,5% |
| masker medis | ekspor | 4.250 / 4.000 / 4.750 | 2% / 2% / 2% | 14.000 / 14.000 / 14.000 | 0% | 0% | 0% |
| kasa dan perban | distributor alat kesehatan | 15.000 / 14.000 / 16.500 | 0% / 0% / 0% | 27.500 / 27.500 / 27.500 | 5% | 0% | 0,4% |
| kasa dan perban | rumah sakit dan klinik | 10.500 / 9.800 / 11.550 | 0% / 0% / 0% | 29.500 / 29.500 / 29.500 | 2% | 0% | 0% |
| kasa dan perban | ritel dan apotek | 4.500 / 4.200 / 4.950 | 0% / 0% / 0% | 33.500 / 33.500 / 33.500 | 8% | 0% | 1% |
| produk steril | distributor alat kesehatan | 2.400 / 2.550 / 3.000 | 20% / 10% / 0% | 48.000 / 48.000 / 48.000 | 5% | 0% | 0,3% |
| produk steril | rumah sakit dan klinik | 5.600 / 5.950 / 7.000 | 20% / 10% / 0% | 52.000 / 52.000 / 52.000 | 2% | 0% | 0,2% |

Afal: porsi reject terjual sarung tangan 60% @ Rp15.000, masker 30% @ Rp4.000, kasa 40% @ Rp6.000; produk steril tidak dijual (dimusnahkan).

### Stasiun (K-20..K-22a)
| Stasiun | Lini | Shift | Jam/shift | Henti lain | Setup jam × kali | Basis upah |
|---|---|---|---|---|---|---|
| compounding | 1 | 3 | 8 | 4% | 1/2 × 30 | BULANAN |
| lini celup | 2 | 2 | 8 | 6% | 2 × 8 | BULANAN |
| perakitan masker | 3 | 2 | 8 | 5% | 1/2 × 20 | JAM |
| potong dan lipat kasa | 2 | 1 | 8 | 5% | 1/2 × 20 | JAM |
| sterilisasi | 1 | 1 | 8 | 5% | 1 × 10 | BULANAN |
| inspeksi dan kemas | 4 | 1 | 8 | 3% | 0 × 0 | BORONG |

Lini celup punya 1 shift cadangan, biaya Rp75 juta per shift per bulan (dasar Des 2026, × indeks upah). Utilisasi normal 85%. Tarif jam harian Rp24.000, tarif borongan inspeksi dan kemas Rp350 per box keluar (keduanya × indeks upah).

| Produk | Stasiun | Jam mesin / unit masuk | Jam orang / unit masuk | Reject |
|---|---|---|---|---|
| sarung tangan | compounding | 0.0025 | 0.005 | 0,5% |
| sarung tangan | lini celup | 0.008333333333 | 0.03 | 4% |
| sarung tangan | inspeksi dan kemas | 0.0015 | 0.02 | 1% |
| masker medis | perakitan masker | 0.009090909091 | 0.02 | 2% |
| masker medis | inspeksi dan kemas | 0.001 | 0.01 | 0,5% |
| kasa dan perban | potong dan lipat kasa | 0.006 | 0.05 | 1% |
| kasa dan perban | inspeksi dan kemas | 0.0015 | 0.02 | 0,5% |
| produk steril | potong dan lipat kasa | 0.01 | 0.08 | 1% |
| produk steril | sterilisasi | 0.005 | 0.02 | 0,5% |
| produk steril | inspeksi dan kemas | 0.003 | 0.04 | 1% |

| Produk | Hari stok jadi | Penghapusan | Hari proses + karantina | Luas | Stok jadi awal (box) | Saldo jadi awal |
|---|---|---|---|---|---|---|
| sarung tangan | 20 | 0,2% | 2 + 1 | 600 | 48.000 | 1.488.000.000 |
| masker medis | 20 | 0,3% | 1 + 0 | 500 | 60.000 | 750.000.000 |
| kasa dan perban | 15 | 0,2% | 1 + 0 | 300 | 14.000 | 336.000.000 |
| produk steril | 25 | 0,5% | 2 + 7 | 200 | 6.000 | 216.000.000 |

### Bahan (K-24..K-27)
| Bahan | Kelompok | Basis pakai | Harga landed Jan / Feb / Mar | Hari stok | Selisih pakai | Stok awal | Saldo awal |
|---|---|---|---|---|---|---|---|
| lateks atau nitril | FORMULA | MASUK | 34.162,4875 / 35.155,4664 / 35.651,9559 | 25 | 1,5% | 30.000 | 1.044.000.000 |
| bahan kimia compound | FORMULA | MASUK | 48.743,7186 / 48.743,7186 / 48.743,7186 | 30 | 2% | 3.000 | 145.500.000 |
| non-woven dan komponen masker | FORMULA | MASUK | 41.177,3547 / 41.177,3547 / 41.177,3547 | 20 | 1% | 9.300 | 385.950.000 |
| kain kasa dan kapas | FORMULA | MASUK | 60.040,1606 / 60.040,1606 / 61.034,1365 | 25 | 1,5% | 6.500 | 393.250.000 |
| jasa sterilisasi EO | LAIN | BAGUS | 15.500.000,0000 / 15.500.000,0000 / 15.500.000,0000 | 0 | 0% | 0 | 0 |
| kemasan primer | LAIN | BAGUS | 299,0000 / 299,0000 / 299,0000 | 30 | 1% | 875.000 | 262.500.000 |
| box dan karton | LAIN | BAGUS | 1.527,6382 / 1.527,6382 / 1.527,6382 | 20 | 1% | 140.000 | 212.800.000 |

Harga landed = (harga pesanan × (1 − potongan lot) + angkut) ÷ (1 − susut terima). Contoh lateks Januari: (34.000 × 0,99 + 400) ÷ 0,997 = 34.162,4875. Jasa sterilisasi EO: 15.000.000 + 500.000 = 15.500.000 per siklus.

Resep per box: sarung tangan: lateks atau nitril 0,400000, bahan kimia compound 0,040000, kemasan primer 1,000000, box dan karton 1,100000; masker medis: non-woven dan komponen masker 0,160000, kemasan primer 5,000000, box dan karton 1,050000; kasa dan perban: kain kasa dan kapas 0,220000, kemasan primer 10,000000, box dan karton 1,100000; produk steril: non-woven dan komponen masker 0,030000, kain kasa dan kapas 0,150000, jasa sterilisasi EO 0,000833, kemasan primer 10,000000, box dan karton 1,200000.

### Lapis umum
SDM: jumlah orang LANGSUNG 72, TIDAK_LANGSUNG 20, STAF_PABRIK 10, JUAL 10, UMUM 10; lembur LANGSUNG 8%, TIDAK_LANGSUNG 5%; THR dibayar bulan 3, bonus bulan 12; BPJS Kesehatan 4% (batas 12 juta), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10 juta). Hari gaji belum dibayar 5, BPJS 10. Imbalan kerja 9 juta per bulan, pesangon Februari 10 juta. Beban umum dasar: sewa kantor 12 juta, jasa profesional 30 juta, ATK 3 juta. Ongkos kirim per box: distributor 400, rumah sakit 900, ritel 1.500, ekspor 1.200. Komisi rumah sakit 1%. Promosi dasar 60 juta. Listing ritel 8 juta per bulan. Piutang (DSO): 45/60/30/45 hari; cadangan 1%/2%/1%/0,5%. Utang bahan 30 hari, utang lain 20 hari, akrual 5 hari. PPN 11%, porsi masukan 90%; PPh 22%, koreksi fiskal 4 juta per bulan, PPh 25 30 juta per bulan. Pendapatan bunga 0,6 juta per bulan; lain-lain Februari 2 juta.

Aset tetap: lini celup dan compounding 5.000 juta, umur 120 bulan sejak 2022-01; mesin masker dan kasa 1.800 juta, 60 bulan sejak 2024-01; ruang aerasi steril baru belanja 400 juta (Jan) + 200 juta (Feb), siap Februari, umur 96, sisa 60 juta; kendaraan distribusi 400 juta, 96 bulan sejak 2023-01, sisa 80 juta, dijual Maret 250 juta; peralatan kantor 60 juta, 36 bulan sejak 2025-07. Sewa gudang mulai Februari, 24 bulan, 15 juta di muka per bulan, diskonto 12% per tahun. Biaya dibayar di muka: saldo awal 15 juta (÷ 12 bulan) dan bayar Januari 36 juta (12 bulan). Kredit investasi saldo awal 2.500 juta, cair Januari 400 juta, angsuran 45 juta per bulan, bunga 11%; rekening koran plafon 2.500 juta, bunga 14%, kas minimum 700 juta. Dividen Maret 500 juta.

## 3. Langkah hitung per bulan

### 3.1 Januari 2027 (2027-01)

**Volume jual dan pendapatan (K-10..K-16).**
| Produk | Kanal | Volume | × Harga = Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|---|
| sarung tangan | distributor alat kesehatan | 33.000,00 | 44.000 → 1.452.000.000,00 | 72.600.000,00 | 0,00 | 6.897.000,00 | 1.372.503.000,00 |
| sarung tangan | rumah sakit dan klinik | 16.500,00 | 47.000 → 775.500.000,00 | 15.510.000,00 | 3.102.000,00 | 2.279.970,00 | 754.608.030,00 |
| sarung tangan | ritel dan apotek | 6.600,00 | 53.000 → 349.800.000,00 | 27.984.000,00 | 0,00 | 3.218.160,00 | 318.597.840,00 |
| sarung tangan | ekspor | 9.900,00 | 42.000 → 415.800.000,00 | 0,00 | 0,00 | 831.600,00 | 414.968.400,00 |
| masker medis | distributor alat kesehatan | 37.485,00 | 15.000 → 562.275.000,00 | 28.113.750,00 | 0,00 | 2.670.806,25 | 531.490.443,75 |
| masker medis | rumah sakit dan klinik | 24.990,00 | 16.500 → 412.335.000,00 | 8.246.700,00 | 0,00 | 0,00 | 404.088.300,00 |
| masker medis | ritel dan apotek | 16.660,00 | 19.500 → 324.870.000,00 | 25.989.600,00 | 0,00 | 4.483.206,00 | 294.397.194,00 |
| masker medis | ekspor | 4.165,00 | 14.000 → 58.310.000,00 | 0,00 | 0,00 | 0,00 | 58.310.000,00 |
| kasa dan perban | distributor alat kesehatan | 15.000,00 | 27.500 → 412.500.000,00 | 20.625.000,00 | 0,00 | 1.567.500,00 | 390.307.500,00 |
| kasa dan perban | rumah sakit dan klinik | 10.500,00 | 29.500 → 309.750.000,00 | 6.195.000,00 | 0,00 | 0,00 | 303.555.000,00 |
| kasa dan perban | ritel dan apotek | 4.500,00 | 33.500 → 150.750.000,00 | 12.060.000,00 | 0,00 | 1.386.900,00 | 137.303.100,00 |
| produk steril | distributor alat kesehatan | 1.920,00 | 48.000 → 92.160.000,00 | 4.608.000,00 | 0,00 | 262.656,00 | 87.289.344,00 |
| produk steril | rumah sakit dan klinik | 4.480,00 | 52.000 → 232.960.000,00 | 4.659.200,00 | 0,00 | 456.601,60 | 227.844.198,40 |

Afal: sarung tangan: reject 3.635,7717 × 60% × 15.000 = 32.721.945,37; masker medis: reject 1.891,2010 × 30% × 4.000 = 2.269.441,16; kasa dan perban: reject 448,8777 × 40% × 6.000 = 1.077.306,50; produk steril: reject 167,8296 × 0% × 0 = 0,00.
Pendapatan bersih = Σ neto 5.295.262.350,15 + afal 36.068.693,03 = **5.331.331.043,18**.

**Rencana barang jadi dan alur unit (K-21a, K-23).**
| Produk | Stok awal | Jual | Target akhir = jual bln berikut × hari ÷ hari kal. | Dihapus | Produksi | Input produksi | Stok akhir |
|---|---|---|---|---|---|---|---|
| sarung tangan | 48.000,0000 | 66.000,00 | 70.000,00 × 20 ÷ 31 = 45.161,2903 | 96,0000 | 63.257,2903 | 66.893,0620 | 45.161,2903 |
| masker medis | 60.000,0000 | 83.300,00 | 78.400,00 × 20 ÷ 31 = 50.580,6452 | 180,0000 | 74.060,6452 | 75.951,8461 | 50.580,6452 |
| kasa dan perban | 14.000,0000 | 30.000,00 | 28.000,00 × 15 ÷ 31 = 13.548,3871 | 28,0000 | 29.576,3871 | 30.025,2648 | 13.548,3871 |
| produk steril | 6.000,0000 | 6.400,00 | 7.650,00 × 25 ÷ 31 = 6.169,3548 | 30,0000 | 6.599,3548 | 6.767,1844 | 6.169,3548 |

Unit masuk stasiun = produksi ÷ faktor hilir (hasil kali (1 − reject) stasiun yang dilewati dari stasiun itu ke hilir):
| Produk | compounding | lini celup | perakitan masker | potong dan lipat kasa | sterilisasi | inspeksi dan kemas |
|---|---|---|---|---|---|---|
| sarung tangan | 66.893,0620 | 66.558,5967 | 0,0000 | 0,0000 | 0,0000 | 63.896,2529 |
| masker medis | 0,0000 | 0,0000 | 75.951,8461 | 0,0000 | 0,0000 | 74.432,8092 |
| kasa dan perban | 0,0000 | 0,0000 | 0,0000 | 30.025,2648 | 0,0000 | 29.725,0122 |
| produk steril | 0,0000 | 0,0000 | 0,0000 | 6.767,1844 | 6.699,5126 | 6.666,0150 |

**Kapasitas, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31).**
| Stasiun | Jam kotor | Persen henti | Jam tersedia | Jam mesin | Utilisasi | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| compounding | 624,00 | 6,404% | 584,0400 | 167,2327 | 0,286338 | 0 | 0,00 |
| lini celup | 832,00 | 7,923% | 766,0800 | 554,6550 | 0,724017 | 0 | 0,00 |
| perakitan masker | 1.248,00 | 5,801% | 1.175,6000 | 690,4713 | 0,587335 | 0 | 0,00 |
| potong dan lipat kasa | 416,00 | 7,404% | 385,2000 | 247,8234 | 0,643363 | 0 | 0,00 |
| sterilisasi | 208,00 | 9,808% | 187,6000 | 33,4976 | 0,178558 | 0 | 0,00 |
| inspeksi dan kemas | 832,00 | 3% | 807,0400 | 234,8628 | 0,291017 | 0 | 0,00 |

Utilisasi penentu = 0,724017; faktor serap = min(1; 0,724017 ÷ 0,85) = 0,851785.

**Bahan (K-25..K-27).**
| Bahan | Pakai | Pakai bln berikut × hari stok ÷ hari kal. = target | Stok awal | Beli | Harga | Beli Rp | Harga rata-rata | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| lateks atau nitril | 27.158,5832 | 36.463,0255 × 25 ÷ 31 = 29.405,6657 | 30.000,0000 | 26.564,2489 | 34.162,4875 | 907.500.819,13 | 34.500,6052 | 936.987.556,36 | 1.014.513.262,78 |
| bahan kimia compound | 2.729,2369 | 3.664,2646 × 30 ÷ 31 = 3.546,0625 | 3.000,0000 | 3.275,2995 | 48.743,7186 | 159.650.275,83 | 48.627,2053 | 132.715.164,56 | 172.435.111,27 |
| non-woven dan komponen masker | 12.478,8640 | 15.980,7516 × 20 ÷ 31 = 10.310,1623 | 9.300,0000 | 13.489,0263 | 41.177,3547 | 555.442.422,41 | 41.309,0234 | 515.489.685,85 | 425.902.736,56 |
| kain kasa dan kapas | 7.734,9455 | 8.919,6245 × 25 ÷ 31 = 7.193,2455 | 6.500,0000 | 8.428,1910 | 60.040,1606 | 506.029.940,61 | 60.240,3829 | 465.956.075,79 | 433.323.864,82 |
| jasa sterilisasi EO | 5,4995 | 8,7001 × 0 ÷ 31 = 0,0000 | 0,0000 | 5,4995 | 15.500.000,0000 | 85.241.666,67 | 15.500.000,0000 | 85.241.666,67 | 0,00 |
| kemasan primer | 803.271,1148 | 993.090,5404 × 30 ÷ 31 = 961.055,3617 | 875.000,0000 | 889.326,4766 | 299,0000 | 265.908.616,49 | 299,4959 | 240.576.437,58 | 287.832.178,91 |
| box dan karton | 189.677,9479 | 242.922,8491 × 20 ÷ 31 = 156.724,4188 | 140.000,0000 | 206.402,3666 | 1.527,6382 | 315.308.137,96 | 1.524,5512 | 289.173.739,89 | 238.934.398,08 |

**SDM (K-51..K-58).**
| Kelompok | Dasar upah | Gaji (+lembur) | Upah harian/borongan (+shift) | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.005.500,00 | 389.227.680,00 | 155.706.179,07 | 30.033.000,00 | 30.033.000,00 | 37.985.738,40 | 642.985.597,47 | 87.892.557,91 | 12.253.464,00 |
| TIDAK_LANGSUNG | 4.686.000,00 | 98.406.000,00 | 0,00 | 7.810.000,00 | 7.810.000,00 | 9.878.088,00 | 123.904.088,00 | 15.871.935,48 | 3.186.480,00 |
| STAF_PABRIK | 10.330.500,00 | 103.305.000,00 | 0,00 | 8.608.750,00 | 8.608.750,00 | 10.822.247,00 | 131.344.747,00 | 16.662.096,77 | 3.491.047,42 |
| JUAL | 7.987.500,00 | 79.875.000,00 | 0,00 | 6.656.250,00 | 6.656.250,00 | 8.418.825,00 | 101.606.325,00 | 12.883.064,52 | 2.715.750,00 |
| UMUM | 11.715.000,00 | 117.150.000,00 | 0,00 | 9.762.500,00 | 9.762.500,00 | 12.004.610,00 | 148.679.610,00 | 18.895.161,29 | 3.872.454,84 |

Upah variabel engine (K-33 bagian 1, tanpa shift) = jam harian 91.036.410,81 + borongan 64.669.768,26 = 155.706.179,07; ditambah biaya shift 0,00 = 155.706.179,07 dikirim ke lapis umum (K-38, K-52).

**Pool overhead (K-29..K-32).** Penyusutan pabrik = aset PABRIK 71.666.666,67 + aset hak guna 0,00.
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 123.904.088,00 | 0,00 | 123.904.088,00 | 105.539.612,73 | 0,00 |
| staf pabrik | 131.344.747,00 | 0,00 | 131.344.747,00 | 111.877.452,60 | 0,00 |
| penyusutan pabrik | 71.666.666,67 | 0,00 | 71.666.666,67 | 61.044.573,81 | 0,00 |
| listrik pabrik | 50.150.000,00 | 25.075.000,00 | 25.075.000,00 | 21.358.502,63 | 29.014.924,97 |
| air dan utilitas | 15.045.000,00 | 6.018.000,00 | 9.027.000,00 | 7.689.060,95 | 5.802.984,99 |
| pemeliharaan mesin | 35.105.000,00 | 10.531.500,00 | 24.573.500,00 | 20.931.332,58 | 15.474.626,65 |
| pemeliharaan bangunan | 10.030.000,00 | 0,00 | 10.030.000,00 | 8.543.401,05 | 0,00 |
| rumah tangga pabrik | 10.030.000,00 | 0,00 | 10.030.000,00 | 8.543.401,05 | 0,00 |
| mutu dan sanitasi | 30.090.000,00 | 0,00 | 30.090.000,00 | 25.630.203,15 | 0,00 |
| asuransi pabrik | 8.024.000,00 | 0,00 | 8.024.000,00 | 6.834.720,84 | 0,00 |

Jumlah jam mesin semua produk = 1.928,5427; bagian mengikuti kegiatan = tarif × jam mesin × indeks inflasi. Beban kapasitas menganggur = Σ (tetap − terserap) = **65.772.740,28**.

**Biaya produk (K-28, K-33..K-35).**
| Produk | Bahan | Upah b1 | Shift b2 | Sisa b3 | Energi | Alokasi pool | Ovh gerak | Biaya produksi | WIP akhir | Biaya per box | HPP | Afkir | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sarung tangan | 1.195.981.178,80 | 23.579.154,97 | 0,00 | 197.374.628,15 | 374.908.049,62 | 171.698.162,56 | 21.324.815,28 | 1.984.865.989,38 | 1.984.865.989,38 × 3 ÷ 31 = 192.083.805,42 | (1.488.000.000,00 + 1.892.782.183,96) ÷ (48.000,0000 + 63.257,2903) = 30.387,0620 | 2.005.546.094,95 | 2.917.157,96 | 1.372.318.931,05 |
| masker medis | 738.773.058,07 | 66.432.689,23 | 0,00 | 123.777.355,45 | 41.119.277,60 | 134.263.112,42 | 19.947.170,10 | 1.124.312.662,87 | 1.124.312.662,87 × 1 ÷ 31 = 36.268.150,42 | (750.000.000,00 + 1.118.044.512,45) ÷ (60.000,0000 + 74.060,6452) = 13.934,3244 | 1.160.729.218,48 | 2.508.178,38 | 704.807.115,59 |
| kasa dan perban | 543.451.843,69 | 49.396.886,71 | 0,00 | 114.611.677,72 | 10.796.835,21 | 77.703.772,44 | 5.860.746,43 | 801.821.762,21 | 801.821.762,21 × 1 ÷ 31 = 25.865.218,14 | (336.000.000,00 + 795.956.544,07) ÷ (14.000,0000 + 29.576,3871) = 25.976,3744 | 779.291.230,52 | 727.338,48 | 351.937.975,07 |
| produk steril | 187.934.246,14 | 16.297.448,17 | 0,00 | 51.515.757,07 | 8.250.278,86 | 35.951.713,97 | 3.159.804,80 | 303.109.249,01 | 303.109.249,01 × 9 ÷ 31 = 87.999.459,39 | (216.000.000,00 + 275.109.789,62) ÷ (6.000,0000 + 6.599,3548) = 38.978,9633 | 249.465.365,00 | 1.169.368,90 | 240.475.055,72 |

Sisa upah LANGSUNG (bagian 3) = biaya SDM LANGSUNG 642.985.597,47 − 155.706.179,07 = 487.279.418,40, dibagi menurut jam orang (jumlah 8.910,2824).

**Beban pokok penjualan (K-37)** = HPP produk 4.195.031.908,95 + kapasitas menganggur 65.772.740,28 + afkir 7.322.043,72 = **4.268.126.692,95**.

**Beban penjualan (K-44)** = kirim 144.303.000,00 + komisi 16.900.955,28 + promosi 60.000.000 × 1.003000000 = 60.180.000,00 + listing 8.000.000,00 + SDM JUAL 101.606.325,00 + penyusutan JUAL 3.333.333,33 + beban kerugian piutang 988.661,65 = **335.312.275,27**.

**Beban umum (K-45)** = beban tunai 45.135.000,00 + SDM UMUM 148.679.610,00 + penyusutan UMUM 1.666.666,67 + imbalan kerja 9.000.000,00 + amortisasi dibayar di muka 4.250.000,00 = **208.731.276,67**.

**Lain-lain** = laba pelepasan 0,00 + input lain-lain 0,00 = 0,00. **Laba usaha** = 5.331.331.043,18 − 4.268.126.692,95 − 335.312.275,27 − 208.731.276,67 + 0,00 = **519.160.798,29**. Penyusutan total = aset tetap 76.666.666,67 + hak guna 0,00 = 76.666.666,67; EBITDA = 595.827.464,96.

**Beban keuangan** = bunga KI 2.500.000.000,00 × 11% ÷ 12 = 22.916.666,67 + bunga RK 0,00 × 14% ÷ 12 = 0,00 + bunga sewa 0,00 − pendapatan bunga 600.000,00 = 22.316.666,67. **Laba sebelum pajak** = 496.844.131,63.

**PPh (K-83, K-84)**: PKP kumulatif = 500.844.131,63; PPh tahun berjalan = 22% × 500.844.131,63 = 110.185.708,96; beban bulan ini = 110.185.708,96. Utang PPh = 0,00 + 110.185.708,96 − 30.000.000,00 = 80.185.708,96. **Laba bersih** = 386.658.422,67.

**PPN (K-80..K-82)**: keluaran = 11% × (Σ neto kanal × porsi kena + afal) = 534.385.790,75. Dasar non-bahan = beban umum tunai 45.135.000,00 + overhead pool 4–10 208.766.536,62 + energi 435.074.441,30 + kirim 144.303.000,00 + promosi 60.180.000,00 + listing 8.000.000,00 = 901.458.977,92. Masukan = (beli bahan 2.795.081.879,10 + 901.458.977,92 + capex 400.000.000,00) × 11% × 0,9 = 405.557.544,85. Saldo PPN = 150.000.000,00 + 534.385.790,75 − 405.557.544,85 − setoran 150.000.000,00 = **128.828.245,90**.

**Modal kerja (K-90..K-96).**
| Kanal | Neto | Piutang = neto × (1 + porsi × 11%) × DSO ÷ hari | Cadangan |
|---|---|---|---|
| distributor alat kesehatan | 2.381.590.287,75 | 3.837.433.383,00 | 38.374.333,83 |
| rumah sakit dan klinik | 1.690.095.528,40 | 3.630.979.425,53 | 72.619.588,51 |
| ritel dan apotek | 750.298.134,00 | 805.965.414,91 | 8.059.654,15 |
| ekspor | 473.278.400,00 | 687.017.032,26 | 3.435.085,16 |

Persediaan: bahan 2.572.941.552,41 + WIP 342.216.633,36 + jadi 2.669.539.077,44; dibayar di muka 46.750.000,00. Aset modal kerja = **14.470.353.857,26**.
Utang bahan = 2.795.081.879,10 × 1,099 × 30 ÷ 31 = 2.972.704.824,32; utang lain = 901.458.977,92 × 1,099 × 20 ÷ 31 = 639.163.494,67; akrual = (45.135.000,00 + 208.766.536,62 + 435.074.441,30) × 5 ÷ 31 = 111.125.157,73; THR 594.170.500,00; gaji 152.204.815,98; BPJS 25.519.196,26; bonus 62.870.500,00; imbalan 389.000.000,00; PPh 80.185.708,96; PPN 128.828.245,90. Liabilitas modal kerja = **5.155.772.443,82**.

**Arus kas (K-103)**: operasi = laba bersih 386.658.422,67 + penyusutan 76.666.666,67 − laba lepas 0,00 − (aset MK 14.470.353.857,26 − 14.237.500.000,00) + (liab MK 5.155.772.443,82 − 5.271.300.000,00) = **114.943.675,89**. Investasi = hasil 0,00 − capex 400.000.000,00 = **-400.000.000,00**. Pendanaan sebelum revolver = cair 400.000.000,00 − angsuran 45.000.000,00 − pokok sewa 0,00 − dividen 0,00 = **355.000.000,00**. Kas sebelum revolver = 1.800.000.000,00 + 114.943.675,89 + -400.000.000,00 + 355.000.000,00 = 1.869.943.675,89; revolver 0,00 → pendanaan **355.000.000,00**, kas akhir **1.869.943.675,89** (diperiksa dengan metode langsung: 1.869.943.675,89).

**Neraca (K-102)**: aset = kas 1.869.943.675,89 + MK 14.470.353.857,26 + nilai buku aset tetap 3.413.333.333,33 + AdP 400.000.000,00 + hak guna 0,00 = **20.153.630.866,49**. Liabilitas = MK 5.155.772.443,82 + KI 2.855.000.000,00 + RK 0,00 + sewa 0,00 = **8.010.772.443,82**. Ekuitas = modal 5.000.000.000,00 + saldo laba 6.756.200.000,00 + 386.658.422,67 − 0,00 = **12.142.858.422,67**. Selisih = 0,00.

### 3.2 Februari 2027 (2027-02)

**Volume jual dan pendapatan (K-10..K-16).**
| Produk | Kanal | Volume | × Harga = Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|---|
| sarung tangan | distributor alat kesehatan | 35.000,00 | 44.000 → 1.540.000.000,00 | 77.000.000,00 | 0,00 | 7.315.000,00 | 1.455.685.000,00 |
| sarung tangan | rumah sakit dan klinik | 17.500,00 | 47.000 → 822.500.000,00 | 16.450.000,00 | 3.290.000,00 | 2.418.150,00 | 800.341.850,00 |
| sarung tangan | ritel dan apotek | 7.000,00 | 53.000 → 371.000.000,00 | 29.680.000,00 | 0,00 | 3.413.200,00 | 337.906.800,00 |
| sarung tangan | ekspor | 10.500,00 | 42.000 → 441.000.000,00 | 0,00 | 0,00 | 882.000,00 | 440.118.000,00 |
| masker medis | distributor alat kesehatan | 35.280,00 | 15.000 → 529.200.000,00 | 26.460.000,00 | 0,00 | 2.513.700,00 | 500.226.300,00 |
| masker medis | rumah sakit dan klinik | 23.520,00 | 16.500 → 388.080.000,00 | 7.761.600,00 | 0,00 | 0,00 | 380.318.400,00 |
| masker medis | ritel dan apotek | 15.680,00 | 19.500 → 305.760.000,00 | 24.460.800,00 | 0,00 | 4.219.488,00 | 277.079.712,00 |
| masker medis | ekspor | 3.920,00 | 14.000 → 54.880.000,00 | 0,00 | 0,00 | 0,00 | 54.880.000,00 |
| kasa dan perban | distributor alat kesehatan | 14.000,00 | 27.500 → 385.000.000,00 | 19.250.000,00 | 0,00 | 1.463.000,00 | 364.287.000,00 |
| kasa dan perban | rumah sakit dan klinik | 9.800,00 | 29.500 → 289.100.000,00 | 5.782.000,00 | 0,00 | 0,00 | 283.318.000,00 |
| kasa dan perban | ritel dan apotek | 4.200,00 | 33.500 → 140.700.000,00 | 11.256.000,00 | 0,00 | 1.294.440,00 | 128.149.560,00 |
| produk steril | distributor alat kesehatan | 2.295,00 | 48.000 → 110.160.000,00 | 5.508.000,00 | 0,00 | 313.956,00 | 104.338.044,00 |
| produk steril | rumah sakit dan klinik | 5.355,00 | 52.000 → 278.460.000,00 | 5.569.200,00 | 0,00 | 545.781,60 | 272.345.018,40 |

Afal: sarung tangan: reject 4.881,3753 × 60% × 15.000 = 43.932.377,43; masker medis: reject 2.412,3990 × 30% × 4.000 = 2.894.878,86; kasa dan perban: reject 488,0477 × 40% × 6.000 = 1.171.314,40; produk steril: reject 265,5034 × 0% × 0 = 0,00.
Pendapatan bersih = Σ neto 5.398.993.684,40 + afal 47.998.570,68 = **5.446.992.255,08**.

**Rencana barang jadi dan alur unit (K-21a, K-23).**
| Produk | Stok awal | Jual | Target akhir = jual bln berikut × hari ÷ hari kal. | Dihapus | Produksi | Input produksi | Stok akhir |
|---|---|---|---|---|---|---|---|
| sarung tangan | 45.161,2903 | 70.000,00 | 84.000,00 × 20 ÷ 28 = 60.000,0000 | 90,3226 | 84.929,0323 | 89.810,4075 | 60.000,0000 |
| masker medis | 50.580,6452 | 78.400,00 | 93.100,00 × 20 ÷ 28 = 66.500,0000 | 151,7419 | 94.471,0968 | 96.883,4958 | 66.500,0000 |
| kasa dan perban | 13.548,3871 | 28.000,00 | 33.000,00 × 15 ÷ 28 = 17.678,5714 | 27,0968 | 32.157,2811 | 32.645,3288 | 17.678,5714 |
| produk steril | 6.169,3548 | 7.650,00 | 10.000,00 × 25 ÷ 28 = 8.928,5714 | 30,8468 | 10.440,0634 | 10.705,5668 | 8.928,5714 |

Unit masuk stasiun = produksi ÷ faktor hilir (hasil kali (1 − reject) stasiun yang dilewati dari stasiun itu ke hilir):
| Produk | compounding | lini celup | perakitan masker | potong dan lipat kasa | sterilisasi | inspeksi dan kemas |
|---|---|---|---|---|---|---|
| sarung tangan | 89.810,4075 | 89.361,3555 | 0,0000 | 0,0000 | 0,0000 | 85.786,9013 |
| masker medis | 0,0000 | 0,0000 | 96.883,4958 | 0,0000 | 0,0000 | 94.945,8259 |
| kasa dan perban | 0,0000 | 0,0000 | 0,0000 | 32.645,3288 | 0,0000 | 32.318,8755 |
| produk steril | 0,0000 | 0,0000 | 0,0000 | 10.705,5668 | 10.598,5111 | 10.545,5185 |

**Kapasitas, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31).**
| Stasiun | Jam kotor | Persen henti | Jam tersedia | Jam mesin | Utilisasi | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| compounding | 576,00 | 6,604% | 537,9600 | 224,5260 | 0,417366 | 0 | 0,00 |
| lini celup | 768,00 | 8,083% | 705,9200 | 744,6780 | 1,054904 | 1 | 79.875.000,00 |
| perakitan masker | 1.152,00 | 5,868% | 1.084,4000 | 880,7591 | 0,812209 | 0 | 0,00 |
| potong dan lipat kasa | 384,00 | 7,604% | 354,8000 | 302,9276 | 0,853798 | 0 | 0,00 |
| sterilisasi | 192,00 | 10,21% | 172,4000 | 52,9926 | 0,307381 | 0 | 0,00 |
| inspeksi dan kemas | 768,00 | 3% | 744,9600 | 303,7410 | 0,407728 | 0 | 0,00 |

Utilisasi penentu = 1,054904; faktor serap = min(1; 1,054904 ÷ 0,85) = 1,000000.
Lini celup: kekurangan jam = 744,6780 − 705,9200 = 38,7580; jam satu shift = 24 × 8 × 2 × (1 − 8,083%) = 352,9600; shift = min(1; ⌈0,109808⌉) = 1; biaya = 1 × 75.000.000 × 1.065 = 79.875.000,00.

**Bahan (K-25..K-27).**
| Bahan | Pakai | Pakai bln berikut × hari stok ÷ hari kal. = target | Stok awal | Beli | Harga | Beli Rp | Harga rata-rata | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| lateks atau nitril | 36.463,0255 | 33.622,7652 × 25 ÷ 28 = 30.020,3261 | 29.405,6657 | 37.077,6858 | 35.155,4664 | 1.303.483.337,92 | 34.865,8205 | 1.271.313.300,87 | 1.046.683.299,83 |
| bahan kimia compound | 3.664,2646 | 3.378,8395 × 30 ÷ 28 = 3.620,1851 | 3.546,0625 | 3.738,3872 | 48.743,7186 | 182.222.894,47 | 48.687,0000 | 178.402.052,07 | 176.255.953,68 |
| non-woven dan komponen masker | 15.980,7516 | 14.680,9234 × 20 ÷ 28 = 10.486,3739 | 10.310,1623 | 16.156,9631 | 41.177,3547 | 665.301.002,59 | 41.228,6457 | 658.864.745,92 | 432.338.993,23 |
| kain kasa dan kapas | 8.919,6245 | 8.534,2166 × 25 ÷ 28 = 7.619,8363 | 7.193,2455 | 9.346,2152 | 60.040,1606 | 561.148.263,28 | 60.127,2401 | 536.312.401,50 | 458.159.726,60 |
| jasa sterilisasi EO | 8,7001 | 7,6505 × 0 ÷ 28 = 0,0000 | 0,0000 | 8,7001 | 15.500.000,0000 | 134.850.818,45 | 15.500.000,0000 | 134.850.818,45 | 0,00 |
| kemasan primer | 993.090,5404 | 926.861,6289 × 30 ÷ 28 = 993.066,0310 | 961.055,3617 | 1.025.101,2097 | 299,0000 | 306.505.261,70 | 299,2400 | 297.172.387,41 | 297.165.053,20 |
| box dan karton | 242.922,8491 | 225.054,0637 × 20 ÷ 28 = 160.752,9026 | 156.724,4188 | 246.951,3330 | 1.527,6382 | 377.252.287,54 | 1.526,4397 | 370.807.076,21 | 245.379.609,41 |

**SDM (K-51..K-58).**
| Kelompok | Dasar upah | Gaji (+lembur) | Upah harian/borongan (+shift) | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.005.500,00 | 389.227.680,00 | 275.762.874,42 | 30.033.000,00 | 30.033.000,00 | 37.985.738,40 | 763.042.292,82 | 118.748.313,29 | 13.566.335,14 |
| TIDAK_LANGSUNG | 4.686.000,00 | 98.406.000,00 | 0,00 | 7.810.000,00 | 7.810.000,00 | 9.878.088,00 | 123.904.088,00 | 17.572.500,00 | 3.527.888,57 |
| STAF_PABRIK | 10.330.500,00 | 103.305.000,00 | 0,00 | 8.608.750,00 | 8.608.750,00 | 10.822.247,00 | 131.344.747,00 | 18.447.321,43 | 3.865.088,21 |
| JUAL | 7.987.500,00 | 79.875.000,00 | 0,00 | 6.656.250,00 | 6.656.250,00 | 8.418.825,00 | 101.606.325,00 | 14.263.392,86 | 3.006.723,21 |
| UMUM | 11.715.000,00 | 117.150.000,00 | 0,00 | 9.762.500,00 | 9.762.500,00 | 12.004.610,00 | 148.679.610,00 | 20.919.642,86 | 4.287.360,71 |

Upah variabel engine (K-33 bagian 1, tanpa shift) = jam harian 113.138.316,17 + borongan 82.749.558,25 = 195.887.874,42; ditambah biaya shift 79.875.000,00 = 275.762.874,42 dikirim ke lapis umum (K-38, K-52).

**Pool overhead (K-29..K-32).** Penyusutan pabrik = aset PABRIK 77.291.666,67 + aset hak guna 13.409.888,21.
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 123.904.088,00 | 0,00 | 123.904.088,00 | 123.904.088,00 | 0,00 |
| staf pabrik | 131.344.747,00 | 0,00 | 131.344.747,00 | 131.344.747,00 | 0,00 |
| penyusutan pabrik | 90.701.554,87 | 0,00 | 90.701.554,87 | 90.701.554,87 | 0,00 |
| listrik pabrik | 50.300.450,00 | 25.150.225,00 | 25.150.225,00 | 25.150.225,00 | 37.870.569,13 |
| air dan utilitas | 15.090.135,00 | 6.036.054,00 | 9.054.081,00 | 9.054.081,00 | 7.574.113,83 |
| pemeliharaan mesin | 35.210.315,00 | 10.563.094,50 | 24.647.220,50 | 24.647.220,50 | 20.197.636,87 |
| pemeliharaan bangunan | 10.060.090,00 | 0,00 | 10.060.090,00 | 10.060.090,00 | 0,00 |
| rumah tangga pabrik | 10.060.090,00 | 0,00 | 10.060.090,00 | 10.060.090,00 | 0,00 |
| mutu dan sanitasi | 30.180.270,00 | 0,00 | 30.180.270,00 | 30.180.270,00 | 0,00 |
| asuransi pabrik | 8.048.072,00 | 0,00 | 8.048.072,00 | 8.048.072,00 | 0,00 |

Jumlah jam mesin semua produk = 2.509,6243; bagian mengikuti kegiatan = tarif × jam mesin × indeks inflasi. Beban kapasitas menganggur = Σ (tetap − terserap) = **0,00**.

**Biaya produk (K-28, K-33..K-35).**
| Produk | Bahan | Upah b1 | Shift b2 | Sisa b3 | Energi | Alokasi pool | Ovh gerak | Biaya produksi | WIP akhir | Biaya per box | HPP | Afkir | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sarung tangan | 1.619.412.634,83 | 31.657.296,77 | 79.875.000,00 | 205.290.401,70 | 504.860.379,11 | 214.302.744,60 | 28.716.519,52 | 2.684.114.976,54 | 2.684.114.976,54 × 3 ÷ 28 = 287.583.747,49 | (1.372.318.931,05 + 2.588.615.034,47) ÷ (45.161,2903 + 84.929,0323) = 30.447,5682 | 2.131.329.772,17 | 2.750.102,93 | 1.826.854.090,43 |
| masker medis | 941.180.970,50 | 84.740.944,39 | 0,00 | 122.316.316,74 | 52.608.737,00 | 160.089.084,29 | 25.520.765,13 | 1.386.456.818,04 | 1.386.456.818,04 × 1 ÷ 28 = 49.516.314,93 | (704.807.115,59 + 1.373.208.653,52) ÷ (50.580,6452 + 94.471,0968) = 14.326,0311 | 1.123.160.839,88 | 2.173.859,69 | 952.681.069,54 |
| kasa dan perban | 590.034.084,01 | 53.707.356,70 | 0,00 | 96.537.222,45 | 11.774.205,37 | 78.229.430,54 | 6.391.283,25 | 836.673.582,32 | 836.673.582,32 × 1 ÷ 28 = 29.881.199,37 | (351.937.975,07 + 832.657.601,09) ÷ (13.548,3871 + 32.157,2811) = 25.917,9140 | 725.701.591,00 | 702.291,86 | 458.191.693,30 |
| produk steril | 297.095.093,10 | 25.782.276,56 | 0,00 | 63.135.477,52 | 13.090.951,54 | 52.278.552,44 | 5.013.751,93 | 456.396.103,08 | 456.396.103,08 × 9 ÷ 28 = 146.698.747,42 | (240.475.055,72 + 397.696.815,05) ÷ (6.169,3548 + 10.440,0634) = 38.422,2893 | 293.930.512,91 | 1.185.203,68 | 343.056.154,19 |

Sisa upah LANGSUNG (bagian 3) = biaya SDM LANGSUNG 763.042.292,82 − 275.762.874,42 = 487.279.418,40, dibagi menurut jam orang (jumlah 11.501,6392).

**Beban pokok penjualan (K-37)** = HPP produk 4.274.122.715,95 + kapasitas menganggur 0,00 + afkir 6.811.458,17 = **4.280.934.174,12**.

**Beban penjualan (K-44)** = kirim 142.811.500,00 + komisi 17.363.232,68 + promosi 60.000.000 × 1.006009000 = 60.360.540,00 + listing 8.000.000,00 + SDM JUAL 101.606.325,00 + penyusutan JUAL 3.333.333,33 + beban kerugian piutang 16.178.386,90 = **349.653.317,91**.

**Beban umum (K-45)** = beban tunai 45.270.405,00 + SDM UMUM 148.679.610,00 + penyusutan UMUM 1.666.666,67 + imbalan kerja 9.000.000,00 + amortisasi dibayar di muka 4.250.000,00 = **208.866.681,67**.

**Lain-lain** = laba pelepasan 0,00 + input lain-lain 2.000.000,00 = 2.000.000,00. **Laba usaha** = 5.446.992.255,08 − 4.280.934.174,12 − 349.653.317,91 − 208.866.681,67 + 2.000.000,00 = **609.538.081,38**. Penyusutan total = aset tetap 82.291.666,67 + hak guna 13.409.888,21 = 95.701.554,87; EBITDA = 705.239.636,26.

**Beban keuangan** = bunga KI 2.855.000.000,00 × 11% ÷ 12 = 26.170.833,33 + bunga RK 0,00 × 14% ÷ 12 = 0,00 + bunga sewa 0,00 − pendapatan bunga 600.000,00 = 25.570.833,33. **Laba sebelum pajak** = 583.967.248,05.

**PPh (K-83, K-84)**: PKP kumulatif = 1.088.811.379,68; PPh tahun berjalan = 22% × 1.088.811.379,68 = 239.538.503,53; beban bulan ini = 129.352.794,57. Utang PPh = 80.185.708,96 + 129.352.794,57 − 30.000.000,00 = 179.538.503,53. **Laba bersih** = 454.614.453,48.

**PPN (K-80..K-82)**: keluaran = 11% × (Σ neto kanal × porsi kena + afal) = 544.719.368,06. Dasar non-bahan = beban umum tunai 45.270.405,00 + overhead pool 4–10 224.591.741,83 + energi 582.334.273,01 + kirim 142.811.500,00 + promosi 60.360.540,00 + listing 8.000.000,00 = 1.063.368.459,85. Masukan = (beli bahan 3.530.763.865,96 + 1.063.368.459,85 + capex 200.000.000,00) × 11% × 0,9 = 474.619.100,26. Saldo PPN = 128.828.245,90 + 544.719.368,06 − 474.619.100,26 − setoran 128.828.245,90 = **70.100.267,80**.

**Modal kerja (K-90..K-96).**
| Kanal | Neto | Piutang = neto × (1 + porsi × 11%) × DSO ÷ hari | Cadangan |
|---|---|---|---|
| distributor alat kesehatan | 2.424.536.344,00 | 4.325.199.656,53 | 43.251.996,57 |
| rumah sakit dan klinik | 1.736.323.268,40 | 4.129.968.916,98 | 82.599.378,34 |
| ritel dan apotek | 743.136.072,00 | 883.801.114,20 | 8.838.011,14 |
| ekspor | 494.998.000,00 | 795.532.500,00 | 3.977.662,50 |

Persediaan: bahan 2.655.982.635,94 + WIP 513.680.009,20 + jadi 3.580.783.007,45; dibayar di muka 42.500.000,00. Aset modal kerja = **16.788.780.791,75**.
Utang bahan = 3.530.763.865,96 × 1,099 × 30 ÷ 28 = 4.157.474.452,17; utang lain = 1.063.368.459,85 × 1,099 × 20 ÷ 28 = 834.744.240,98; akrual = (45.270.405,00 + 224.591.741,83 + 582.334.273,01) × 5 ÷ 28 = 152.177.932,12; THR 657.041.000,00; gaji 189.951.170,43; BPJS 28.253.395,86; bonus 125.741.000,00; imbalan 388.000.000,00; PPh 179.538.503,53; PPN 70.100.267,80. Liabilitas modal kerja = **6.783.021.962,89**.

**Arus kas (K-103)**: operasi = laba bersih 454.614.453,48 + penyusutan 95.701.554,87 − laba lepas 0,00 − (aset MK 16.788.780.791,75 − 14.470.353.857,26) + (liab MK 6.783.021.962,89 − 5.155.772.443,82) = **-140.861.407,07**. Investasi = hasil 0,00 − capex 200.000.000,00 = **-200.000.000,00**. Pendanaan sebelum revolver = cair 0,00 − angsuran 45.000.000,00 − pokok sewa 15.000.000,00 − dividen 0,00 = **-60.000.000,00**. Kas sebelum revolver = 1.869.943.675,89 + -140.861.407,07 + -200.000.000,00 + -60.000.000,00 = 1.469.082.268,82; revolver 0,00 → pendanaan **-60.000.000,00**, kas akhir **1.469.082.268,82** (diperiksa dengan metode langsung: 1.469.082.268,82).

**Neraca (K-102)**: aset = kas 1.469.082.268,82 + MK 16.788.780.791,75 + nilai buku aset tetap 3.931.041.666,67 + AdP 0,00 + hak guna 308.427.428,75 = **22.497.332.155,99**. Liabilitas = MK 6.783.021.962,89 + KI 2.810.000.000,00 + RK 0,00 + sewa 306.837.316,95 = **9.899.859.279,84**. Ekuitas = modal 5.000.000.000,00 + saldo laba 7.142.858.422,67 + 454.614.453,48 − 0,00 = **12.597.472.876,15**. Selisih = 0,00.

### 3.3 Maret 2027 (2027-03)

**Volume jual dan pendapatan (K-10..K-16).**
| Produk | Kanal | Volume | × Harga = Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|---|
| sarung tangan | distributor alat kesehatan | 42.000,00 | 44.000 → 1.848.000.000,00 | 92.400.000,00 | 0,00 | 8.778.000,00 | 1.746.822.000,00 |
| sarung tangan | rumah sakit dan klinik | 21.000,00 | 47.000 → 987.000.000,00 | 19.740.000,00 | 3.948.000,00 | 2.901.780,00 | 960.410.220,00 |
| sarung tangan | ritel dan apotek | 8.400,00 | 53.000 → 445.200.000,00 | 35.616.000,00 | 0,00 | 4.095.840,00 | 405.488.160,00 |
| sarung tangan | ekspor | 12.600,00 | 43.500 → 548.100.000,00 | 0,00 | 0,00 | 1.096.200,00 | 547.003.800,00 |
| masker medis | distributor alat kesehatan | 41.895,00 | 15.000 → 628.425.000,00 | 31.421.250,00 | 0,00 | 2.985.018,75 | 594.018.731,25 |
| masker medis | rumah sakit dan klinik | 27.930,00 | 16.500 → 460.845.000,00 | 9.216.900,00 | 0,00 | 0,00 | 451.628.100,00 |
| masker medis | ritel dan apotek | 18.620,00 | 19.500 → 363.090.000,00 | 29.047.200,00 | 0,00 | 5.010.642,00 | 329.032.158,00 |
| masker medis | ekspor | 4.655,00 | 14.000 → 65.170.000,00 | 0,00 | 0,00 | 0,00 | 65.170.000,00 |
| kasa dan perban | distributor alat kesehatan | 16.500,00 | 27.500 → 453.750.000,00 | 22.687.500,00 | 0,00 | 1.724.250,00 | 429.338.250,00 |
| kasa dan perban | rumah sakit dan klinik | 11.550,00 | 29.500 → 340.725.000,00 | 6.814.500,00 | 0,00 | 0,00 | 333.910.500,00 |
| kasa dan perban | ritel dan apotek | 4.950,00 | 33.500 → 165.825.000,00 | 13.266.000,00 | 0,00 | 1.525.590,00 | 151.033.410,00 |
| produk steril | distributor alat kesehatan | 3.000,00 | 48.000 → 144.000.000,00 | 7.200.000,00 | 0,00 | 410.400,00 | 136.389.600,00 |
| produk steril | rumah sakit dan klinik | 7.000,00 | 52.000 → 364.000.000,00 | 7.280.000,00 | 0,00 | 713.440,00 | 356.006.560,00 |

Afal: sarung tangan: reject 4.501,1442 × 60% × 15.000 = 40.510.297,53; masker medis: reject 2.218,1458 × 30% × 4.000 = 2.661.775,00; kasa dan perban: reject 475,4091 × 40% × 6.000 = 1.140.981,73; produk steril: reject 233,4734 × 0% × 0 = 0,00.
Pendapatan bersih = Σ neto 6.506.251.489,25 + afal 44.313.054,26 = **6.550.564.543,51**.

**Rencana barang jadi dan alur unit (K-21a, K-23).**
| Produk | Stok awal | Jual | Target akhir = jual bln berikut × hari ÷ hari kal. | Dihapus | Produksi | Input produksi | Stok akhir |
|---|---|---|---|---|---|---|---|
| sarung tangan | 60.000,0000 | 84.000,00 | 84.000,00 × 20 ÷ 31 = 54.193,5484 | 120,0000 | 78.313,5484 | 82.814,6926 | 54.193,5484 |
| masker medis | 66.500,0000 | 93.100,00 | 93.100,00 × 20 ÷ 31 = 60.064,5161 | 199,5000 | 86.864,0161 | 89.082,1620 | 60.064,5161 |
| kasa dan perban | 17.678,5714 | 33.000,00 | 33.000,00 × 15 ÷ 31 = 15.967,7419 | 35,3571 | 31.324,5276 | 31.799,9367 | 15.967,7419 |
| produk steril | 8.928,5714 | 10.000,00 | 10.000,00 × 25 ÷ 31 = 8.064,5161 | 44,6429 | 9.180,5876 | 9.414,0610 | 8.064,5161 |

Unit masuk stasiun = produksi ÷ faktor hilir (hasil kali (1 − reject) stasiun yang dilewati dari stasiun itu ke hilir):
| Produk | compounding | lini celup | perakitan masker | potong dan lipat kasa | sterilisasi | inspeksi dan kemas |
|---|---|---|---|---|---|---|
| sarung tangan | 82.814,6926 | 82.400,6191 | 0,0000 | 0,0000 | 0,0000 | 79.104,5943 |
| masker medis | 0,0000 | 0,0000 | 89.082,1620 | 0,0000 | 0,0000 | 87.300,5187 |
| kasa dan perban | 0,0000 | 0,0000 | 0,0000 | 31.799,9367 | 0,0000 | 31.481,9373 |
| produk steril | 0,0000 | 0,0000 | 0,0000 | 9.414,0610 | 9.319,9204 | 9.273,3208 |

**Kapasitas, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31).**
| Stasiun | Jam kotor | Persen henti | Jam tersedia | Jam mesin | Utilisasi | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| compounding | 576,00 | 6,604% | 537,9600 | 207,0367 | 0,384855 | 0 | 0,00 |
| lini celup | 768,00 | 8,083% | 705,9200 | 686,6718 | 0,972733 | 0 | 0,00 |
| perakitan masker | 1.152,00 | 5,868% | 1.084,4000 | 809,8378 | 0,746807 | 0 | 0,00 |
| potong dan lipat kasa | 384,00 | 7,604% | 354,8000 | 284,9402 | 0,803101 | 0 | 0,00 |
| sterilisasi | 192,00 | 10,21% | 172,4000 | 46,5996 | 0,270299 | 0 | 0,00 |
| inspeksi dan kemas | 768,00 | 3% | 744,9600 | 281,0003 | 0,377202 | 0 | 0,00 |

Utilisasi penentu = 0,972733; faktor serap = min(1; 0,972733 ÷ 0,85) = 1,000000.

**Bahan (K-25..K-27).**
| Bahan | Pakai | Pakai bln berikut × hari stok ÷ hari kal. = target | Stok awal | Beli | Harga | Beli Rp | Harga rata-rata | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| lateks atau nitril | 33.622,7652 | 33.622,7652 × 25 ÷ 31 = 27.115,1332 | 30.020,3261 | 30.717,5723 | 35.651,9559 | 1.095.141.533,23 | 35.263,4004 | 1.185.653.032,58 | 956.171.800,47 |
| bahan kimia compound | 3.378,8395 | 3.378,8395 × 30 ÷ 31 = 3.269,8446 | 3.620,1851 | 3.028,4990 | 48.743,7186 | 147.620.301,05 | 48.712,8355 | 164.592.850,76 | 159.283.403,96 |
| non-woven dan komponen masker | 14.680,9234 | 14.680,9234 × 20 ÷ 31 = 9.471,5635 | 10.486,3739 | 13.666,1130 | 41.177,3547 | 562.734.384,39 | 41.199,6239 | 604.848.523,65 | 390.224.853,97 |
| kain kasa dan kapas | 8.534,2166 | 8.534,2166 × 25 ÷ 31 = 6.882,4328 | 7.619,8363 | 7.796,8131 | 61.034,1365 | 475.871.757,64 | 60.585,8937 | 517.053.143,06 | 416.978.341,18 |
| jasa sterilisasi EO | 7,6505 | 7,6505 × 0 ÷ 31 = 0,0000 | 0,0000 | 7,6505 | 15.500.000,0000 | 118.582.589,29 | 15.500.000,0000 | 118.582.589,29 | 0,00 |
| kemasan primer | 926.861,6289 | 926.861,6289 × 30 ÷ 31 = 896.962,8667 | 993.066,0310 | 830.758,4646 | 299,0000 | 248.396.780,92 | 299,1307 | 277.252.735,38 | 268.309.098,75 |
| box dan karton | 225.054,0637 | 225.054,0637 × 20 ÷ 31 = 145.196,1701 | 160.752,9026 | 209.497,3312 | 1.527,6382 | 320.036.124,03 | 1.527,1178 | 343.684.073,26 | 221.731.660,17 |

**SDM (K-51..K-58).**
| Kelompok | Dasar upah | Gaji (+lembur) | Upah harian/borongan (+shift) | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.005.500,00 | 389.227.680,00 | 182.097.211,05 | 30.033.000,00 | 30.033.000,00 | 37.985.738,40 | 669.376.629,45 | 92.149.175,98 | 12.253.464,00 |
| TIDAK_LANGSUNG | 4.686.000,00 | 98.406.000,00 | 0,00 | 7.810.000,00 | 7.810.000,00 | 9.878.088,00 | 123.904.088,00 | 15.871.935,48 | 3.186.480,00 |
| STAF_PABRIK | 10.330.500,00 | 103.305.000,00 | 0,00 | 8.608.750,00 | 8.608.750,00 | 10.822.247,00 | 131.344.747,00 | 16.662.096,77 | 3.491.047,42 |
| JUAL | 7.987.500,00 | 79.875.000,00 | 0,00 | 6.656.250,00 | 6.656.250,00 | 8.418.825,00 | 101.606.325,00 | 12.883.064,52 | 2.715.750,00 |
| UMUM | 11.715.000,00 | 117.150.000,00 | 0,00 | 9.762.500,00 | 9.762.500,00 | 12.004.610,00 | 148.679.610,00 | 18.895.161,29 | 3.872.454,84 |

Upah variabel engine (K-33 bagian 1, tanpa shift) = jam harian 105.428.992,19 + borongan 76.668.218,87 = 182.097.211,05; ditambah biaya shift 0,00 = 182.097.211,05 dikirim ke lapis umum (K-38, K-52).

**Pool overhead (K-29..K-32).** Penyusutan pabrik = aset PABRIK 77.291.666,67 + aset hak guna 13.409.888,21.
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 123.904.088,00 | 0,00 | 123.904.088,00 | 123.904.088,00 | 0,00 |
| staf pabrik | 131.344.747,00 | 0,00 | 131.344.747,00 | 131.344.747,00 | 0,00 |
| penyusutan pabrik | 90.701.554,87 | 0,00 | 90.701.554,87 | 90.701.554,87 | 0,00 |
| listrik pabrik | 50.451.351,35 | 25.225.675,68 | 25.225.675,68 | 25.225.675,68 | 35.054.908,18 |
| air dan utilitas | 15.135.405,40 | 6.054.162,16 | 9.081.243,24 | 9.081.243,24 | 7.010.981,64 |
| pemeliharaan mesin | 35.315.945,95 | 10.594.783,78 | 24.721.162,16 | 24.721.162,16 | 18.695.951,03 |
| pemeliharaan bangunan | 10.090.270,27 | 0,00 | 10.090.270,27 | 10.090.270,27 | 0,00 |
| rumah tangga pabrik | 10.090.270,27 | 0,00 | 10.090.270,27 | 10.090.270,27 | 0,00 |
| mutu dan sanitasi | 30.270.810,81 | 0,00 | 30.270.810,81 | 30.270.810,81 | 0,00 |
| asuransi pabrik | 8.072.216,22 | 0,00 | 8.072.216,22 | 8.072.216,22 | 0,00 |

Jumlah jam mesin semua produk = 2.316,0865; bagian mengikuti kegiatan = tarif × jam mesin × indeks inflasi. Beban kapasitas menganggur = Σ (tetap − terserap) = **0,00**.

**Biaya produk (K-28, K-33..K-35).**
| Produk | Bahan | Upah b1 | Shift b2 | Sisa b3 | Energi | Alokasi pool | Ovh gerak | Biaya produksi | WIP akhir | Biaya per box | HPP | Afkir | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| sarung tangan | 1.506.775.078,79 | 29.191.375,16 | 0,00 | 204.380.886,73 | 466.931.258,92 | 213.880.256,04 | 26.559.106,57 | 2.447.717.962,22 | 2.447.717.962,22 × 3 ÷ 31 = 236.875.931,83 | (1.826.854.090,43 + 2.498.425.777,88) ÷ (60.000,0000 + 78.313,5484) = 31.271,5560 | 2.626.810.700,57 | 3.752.586,72 | 1.694.716.581,01 |
| masker medis | 864.991.141,66 | 77.917.363,21 | 0,00 | 121.427.275,33 | 48.517.649,89 | 159.403.074,35 | 23.536.158,02 | 1.295.792.662,46 | 1.295.792.662,46 × 1 ÷ 31 = 41.799.763,31 | (952.681.069,54 + 1.303.509.214,08) ÷ (66.500,0000 + 86.864,0161) = 14.711,3406 | 1.369.625.813,84 | 2.934.912,46 | 883.629.557,32 |
| kasa dan perban | 578.000.288,31 | 52.316.536,79 | 0,00 | 101.529.188,67 | 11.503.705,32 | 82.308.502,08 | 6.244.450,21 | 831.902.671,38 | 831.902.671,38 × 1 ÷ 31 = 26.835.570,04 | (458.191.693,30 + 834.948.300,71) ÷ (17.678,5714 + 31.324,5276) = 26.388,9431 | 870.835.122,77 | 933.037,63 | 421.371.833,60 |
| produk steril | 261.900.439,22 | 22.671.935,90 | 0,00 | 59.942.067,67 | 11.546.211,02 | 49.784.827,67 | 4.422.126,05 | 410.267.607,53 | 410.267.607,53 × 9 ÷ 31 = 119.109.950,57 | (343.056.154,19 + 437.856.404,37) ÷ (8.928,5714 + 9.180,5876) = 43.122,5193 | 431.225.193,37 | 1.925.112,47 | 347.762.252,72 |

Sisa upah LANGSUNG (bagian 3) = biaya SDM LANGSUNG 669.376.629,45 − 182.097.211,05 = 487.279.418,40, dibagi menurut jam orang (jumlah 10.652,9240).

**Beban pokok penjualan (K-37)** = HPP produk 5.298.496.830,56 + kapasitas menganggur 0,00 + afkir 9.545.649,28 = **5.308.042.479,84**.

**Beban penjualan (K-44)** = kirim 170.751.000,00 + komisi 21.019.553,80 + promosi 60.000.000 × 1.009027027 = 60.541.621,62 + listing 8.000.000,00 + SDM JUAL 101.606.325,00 + penyusutan JUAL 0,00 + beban kerugian piutang 12.438.244,00 = **374.356.744,42**.

**Beban umum (K-45)** = beban tunai 45.406.216,22 + SDM UMUM 148.679.610,00 + penyusutan UMUM 1.666.666,67 + imbalan kerja 9.000.000,00 + amortisasi dibayar di muka 4.250.000,00 = **209.002.492,88**.

**Lain-lain** = laba pelepasan 16.666.666,67 + input lain-lain 0,00 = 16.666.666,67. **Laba usaha** = 6.550.564.543,51 − 5.308.042.479,84 − 374.356.744,42 − 209.002.492,88 + 16.666.666,67 = **675.829.493,04**. Penyusutan total = aset tetap 78.958.333,33 + hak guna 13.409.888,21 = 92.368.221,54; EBITDA = 768.197.714,58.

**Beban keuangan** = bunga KI 2.810.000.000,00 × 11% ÷ 12 = 25.758.333,33 + bunga RK 0,00 × 14% ÷ 12 = 0,00 + bunga sewa 3.068.373,17 − pendapatan bunga 600.000,00 = 28.226.706,50. **Laba sebelum pajak** = 647.602.786,53.

**PPh (K-83, K-84)**: PKP kumulatif = 1.740.414.166,21; PPh tahun berjalan = 22% × 1.740.414.166,21 = 382.891.116,57; beban bulan ini = 143.352.613,04. Utang PPh = 179.538.503,53 + 143.352.613,04 − 30.000.000,00 = 292.891.116,57. **Laba bersih** = 504.250.173,50.

**PPN (K-80..K-82)**: keluaran = 11% × (Σ neto kanal × porsi kena + afal) = 653.222.981,79. Dasar non-bahan = beban umum tunai 45.406.216,22 + overhead pool 4–10 220.188.111,12 + energi 538.498.825,15 + kirim 170.751.000,00 + promosi 60.541.621,62 + listing 8.000.000,00 = 1.043.385.774,11. Masukan = (beli bahan 2.968.383.470,55 + 1.043.385.774,11 + capex 0,00) × 11% × 0,9 = 397.165.155,22. Saldo PPN = 70.100.267,80 + 653.222.981,79 − 397.165.155,22 − setoran 70.100.267,80 = **256.057.826,56**.

**Modal kerja (K-90..K-96).**
| Kanal | Neto | Piutang = neto × (1 + porsi × 11%) × DSO ÷ hari | Cadangan |
|---|---|---|---|
| distributor alat kesehatan | 2.906.568.581,25 | 4.683.325.826,89 | 46.833.258,27 |
| rumah sakit dan klinik | 2.101.955.380,00 | 4.515.813.816,39 | 90.316.276,33 |
| ritel dan apotek | 885.553.728,00 | 951.256.101,37 | 9.512.561,01 |
| ekspor | 612.173.800,00 | 888.639.387,10 | 4.443.196,94 |

Persediaan: bahan 2.412.699.158,50 + WIP 424.621.215,75 + jadi 3.347.480.224,65; dibayar di muka 38.250.000,00. Aset modal kerja = **17.110.980.438,09**.
Utang bahan = 2.968.383.470,55 × 1,099 × 30 ÷ 31 = 3.157.019.452,39; utang lain = 1.043.385.774,11 × 1,099 × 20 ÷ 31 = 739.794.171,45; akrual = (45.406.216,22 + 220.188.111,12 + 538.498.825,15) × 5 ÷ 31 = 129.692.443,95; THR 0,00; gaji 156.461.434,04; BPJS 25.519.196,26; bonus 188.611.500,00; imbalan 397.000.000,00; PPh 292.891.116,57; PPN 256.057.826,56. Liabilitas modal kerja = **5.343.047.141,21**.

**Arus kas (K-103)**: operasi = laba bersih 504.250.173,50 + penyusutan 92.368.221,54 − laba lepas 16.666.666,67 − (aset MK 17.110.980.438,09 − 16.788.780.791,75) + (liab MK 5.343.047.141,21 − 6.783.021.962,89) = **-1.182.222.739,65**. Investasi = hasil 250.000.000,00 − capex 0,00 = **250.000.000,00**. Pendanaan sebelum revolver = cair 0,00 − angsuran 45.000.000,00 − pokok sewa 11.931.626,83 − dividen 500.000.000,00 = **-556.931.626,83**. Kas sebelum revolver = 1.469.082.268,82 + -1.182.222.739,65 + 250.000.000,00 + -556.931.626,83 = -20.072.097,65; revolver 720.072.097,65 → pendanaan **163.140.470,82**, kas akhir **700.000.000,00** (diperiksa dengan metode langsung: 700.000.000,00).

**Neraca (K-102)**: aset = kas 700.000.000,00 + MK 17.110.980.438,09 + nilai buku aset tetap 3.618.750.000,00 + AdP 0,00 + hak guna 295.017.540,54 = **21.724.747.978,63**. Liabilitas = MK 5.343.047.141,21 + KI 2.765.000.000,00 + RK 720.072.097,65 + sewa 294.905.690,12 = **9.123.024.928,99**. Ekuitas = modal 5.000.000.000,00 + saldo laba 7.597.472.876,15 + 504.250.173,50 − 500.000.000,00 = **12.601.723.049,64**. Selisih = 0,00.

## 4. Pemeriksaan sendiri

- Neraca pembuka: aset − liabilitas − ekuitas = 0,00; jumlah `tb_awal.csv` = 0,00.
- 2027-01: neraca 0,00; kas tidak langsung − langsung 0,00; kas awal + arus bersih − kas akhir 0,00; pool + gerak − (alokasi + menganggur) 0,00; upah langsung terbagi − biaya SDM LANGSUNG 0,00.
- 2027-02: neraca 0,00; kas tidak langsung − langsung 0,00; kas awal + arus bersih − kas akhir 0,00; pool + gerak − (alokasi + menganggur) 0,00; upah langsung terbagi − biaya SDM LANGSUNG 0,00.
- 2027-03: neraca 0,00; kas tidak langsung − langsung 0,00; kas awal + arus bersih − kas akhir 0,00; pool + gerak − (alokasi + menganggur) 0,00; upah langsung terbagi − biaya SDM LANGSUNG 0,00.

## Akun TB pengurang beban (revisi 11)

BIAYA_DISERAP = biaya konversi yang dibebankan ke produk menurut produksi (bagian O): upah langsung + energi proses + overhead per produk, tanpa bahan dan tanpa kapasitas menganggur. Kredit, kumulatif sejak Januari. KAPITALISASI_BIAYA nol (K-17), tidak ditulis sebagai baris.

| Komponen | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| Upah langsung per produk (K-33) | 642.985.597,47 | 763.042.292,82 | 669.376.629,45 |
| Energi proses (K-28) | 435.074.441,30 | 582.334.273,01 | 538.498.825,15 |
| Overhead per produk (K-32, K-29a) | 469.909.298,00 | 570.542.131,71 | 566.138.500,99 |
| Biaya diserap bulan ini | 1.547.969.336,77 | 1.915.918.697,54 | 1.774.013.955,60 |
| **Saldo AKUN:BIAYA_DISERAP** | -1.547.969.336,77 | -3.463.888.034,31 | -5.237.901.989,91 |

Kontrol TB (kumulatif; semua selisih tepat nol pada pecahan penuh):

- 2027-01: jumlah akun neraca 0,00; jumlah akun laba rugi -320.885.682,38 = − laba bersih 386.658.422,67 + IDLE 65.772.740,28; biaya diserap = SDM pabrik + penyusutan pabrik + OVH + energi − IDLE = 1.547.969.336,77; HPP + AFKIR 4.202.353.952,67 = bahan dipakai 2.666.140.326,69 + diserap 1.547.969.336,77 − kenaikan BDP dan barang jadi 11.755.710,80.
- 2027-02: jumlah akun neraca 0,00; jumlah akun laba rugi -775.500.135,86 = − laba bersih 841.272.876,15 + IDLE 65.772.740,28; biaya diserap = SDM pabrik + penyusutan pabrik + OVH + energi − IDLE = 3.463.888.034,31; HPP + AFKIR 8.483.288.126,79 = bahan dipakai 6.113.863.109,13 + diserap 3.463.888.034,31 − kenaikan BDP dan barang jadi 1.094.463.016,65.
- 2027-03: jumlah akun neraca 0,00; jumlah akun laba rugi -1.279.750.309,36 = − laba bersih 1.345.523.049,64 + IDLE 65.772.740,28; biaya diserap = SDM pabrik + penyusutan pabrik + OVH + energi − IDLE = 5.237.901.989,91; HPP + AFKIR 13.791.330.606,62 = bahan dipakai 9.325.530.057,11 + diserap 5.237.901.989,91 − kenaikan BDP dan barang jadi 772.101.440,40.
