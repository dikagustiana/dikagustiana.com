# KUNCI OPS-30 (data rekaan): jaringan toko ritel tiga format dengan pusat distribusi sendiri

Dihitung tangan oleh penyusun kunci dari `KEBIJAKAN.md` OPS-30 dan `masukan/` apa adanya, dengan skrip pecahan presisi penuh `/home/claude/skenario_ops30/kunci/hitung.py`; pembulatan hanya saat menulis. Angka di bawah dibulatkan untuk dibaca; `kunci.csv` dan `kunci_rinci.csv` adalah acuan.

## 1. Cerita bisnis

Sebuah jaringan toko rekaan menjalankan tiga format toko: minimarket (6 toko di Januari, 7 mulai Februari), satu swalayan, dan tiga gerai segar. Barang dibeli per kg dari dua pemasok, dipotong dan dikemas ulang di pusat distribusi sendiri (susut trimming untuk barang segar dan berpendingin), disimpan, lalu dikirim ke toko dengan armada sendiri (gerai segar 40% lewat jasa angkut). Permintaan toko = toko × struk per hari × hari buka × unit per struk; yang terlayani dipotong fill rate pusat distribusi, rak kosong, dan kepatuhan planogram. Struk per hari turun di Maret. Listrik toko masuk pool listrik gudang; karyawan toko masuk kelompok SDM JUAL; luas area jual toko menjadi kapasitas ruang.

## 2. Masukan dalam bahasa biasa

- Kalender: hari kalender 31, 28, 31; hari libur 5, 4, 5 sehingga hari kerja 26, 24, 26. Semua bulan BP.
- Inflasi bulanan 0,4%, 0,6%, 0,5% (indeks 1,004000, 1,010024, 1,015074); kenaikan upah 5% di Januari (indeks upah 1,05).
- Kanal minimarket: toko 6,00/7,00/7,00, struk per hari 180,00/182,00/150,00, hari buka 31,00/28,00/31,00, rak kosong 3,00%, planogram 98,00%, komisi saluran 0,60%, porsi kena PPN 0,80, DSO 1,00 hari.
- Kanal swalayan: toko 1,00/1,00/1,00, struk per hari 520,00/525,00/430,00, hari buka 31,00/28,00/31,00, rak kosong 2,00%, planogram 97,00%, komisi saluran 0,70%, porsi kena PPN 0,75, DSO 2,00 hari.
- Kanal gerai segar: toko 3,00/3,00/3,00, struk per hari 120,00/122,00/100,00, hari buka 31,00/28,00/31,00, rak kosong 4,00%, planogram 99,00%, komisi saluran 0,50%, porsi kena PPN 0,30, DSO 1,00 hari.
- Produk barang kering: fill rate 98,00%, harga per kg 11.000,00/11.000,00/11.200,00 × 1,00 kg + ongkos masuk 300,00; selisih terima 0,40%, trimming 0,00%; stok pembuka 78.000 unit senilai 881.400.000.
- Produk barang segar: fill rate 95,00%, harga per kg 38.000,00/39.000,00/39.000,00 × 0,50 kg + ongkos masuk 250,00; selisih terima 1,50%, trimming 8,00%; stok pembuka 6.000 unit senilai 123.600.000.
- Produk barang berpendingin: fill rate 97,00%, harga per kg 60.000,00/60.000,00/60.000,00 × 0,40 kg + ongkos masuk 350,00; selisih terima 0,70%, trimming 2,00%; stok pembuka 12.500 unit senilai 306.250.000.
- Produk barang dagang lain: fill rate 96,00%, harga per kg 30.000,00/30.000,00/30.000,00 × 0,50 kg + ongkos masuk 100,00; selisih terima 0,50%, trimming 0,00%; stok pembuka 24.000 unit senilai 370.800.000.
- Rabat pemasok: utama 1,02 × 2% = 2,04%; pendukung 0,9 × 1% = 0,9%. Klaim ditolak 3% dan 8%; hari tagih 30 dan 45.
- Lapis umum: kas pembuka 2.600.000.000; kredit investasi 300 juta (12%, angsuran 10 juta); rekening koran 100 juta (15%), plafon 500 juta, kas minimum 400 juta; PPN 11% dengan porsi masukan 0,7; PPh 22%, PPh 25 sebesar 25 juta per bulan; dividen 200 juta di Maret; sewa toko baru 15 juta per bulan mulai Februari (24 bulan, 12%); perlengkapan toko baru 100 + 250 juta, siap Februari; kendaraan operasional lama dilepas Maret seharga 150 juta.

## 3. Langkah hitung per bulan

### Januari (2027-01)

**K-18.** Karyawan toko = 76,00; listrik toko + pusat distribusi = 189.000.000 (× indeks 1,004000 = 189.756.000); ruang jual = 2.340,00.

**K-10 s.d. K-14, penjualan per produk × kanal** (permintaan × pemenuhan = volume; × harga = kotor; − potongan − promo − retur = neto):

| produk | kanal | permintaan | pemenuhan | volume | harga | kotor | potongan | promo | retur | neto |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| barang kering | minimarket | 66.960,00 | 0,931588 | 62.379,13 | 16.000 | 998.066.120 | 9.980.661 | 29.642.564 | 1.916.886 | 956.526.009 |
| barang kering | swalayan | 56.420,00 | 0,931588 | 52.560,19 | 15.500 | 814.683.022 | 16.293.660 | 31.935.574 | 0 | 766.453.787 |
| barang kering | gerai segar | 4.464,00 | 0,931392 | 4.157,73 | 16.500 | 68.602.609 | 686.026 | 0 | 0 | 67.916.583 |
| barang segar | minimarket | 10.044,00 | 0,903070 | 9.070,44 | 30.000 | 272.113.052 | 2.721.131 | 0 | 0 | 269.391.922 |
| barang segar | swalayan | 24.180,00 | 0,903070 | 21.836,23 | 29.000 | 633.250.745 | 12.665.015 | 0 | 2.482.343 | 618.103.388 |
| barang segar | gerai segar | 27.900,00 | 0,902880 | 25.190,35 | 28.500 | 717.925.032 | 7.179.250 | 14.214.916 | 3.482.654 | 693.048.212 |
| barang berpendingin | minimarket | 20.088,00 | 0,922082 | 18.522,78 | 37.000 | 685.342.979 | 6.853.430 | 0 | 0 | 678.489.549 |
| barang berpendingin | swalayan | 19.344,00 | 0,922082 | 17.836,75 | 36.000 | 642.123.151 | 12.842.463 | 18.878.421 | 1.831.207 | 608.571.061 |
| barang berpendingin | gerai segar | 8.928,00 | 0,921888 | 8.230,62 | 37.500 | 308.648.102 | 3.086.481 | 0 | 0 | 305.561.621 |
| barang dagang lain | minimarket | 16.740,00 | 0,912576 | 15.276,52 | 25.000 | 381.913.056 | 3.819.131 | 7.561.879 | 741.064 | 369.790.983 |
| barang dagang lain | swalayan | 16.120,00 | 0,912576 | 14.710,73 | 24.000 | 353.057.403 | 7.061.148 | 0 | 1.037.989 | 344.958.266 |
| barang dagang lain | gerai segar | 1.116,00 | 0,912384 | 1.018,22 | 25.500 | 25.964.624 | 259.646 | 0 | 0 | 25.704.978 |

Pendapatan bersih (K-16) = 2.274.198.463 + 2.338.086.502 + 1.092.231.394 = **5.704.516.358**.

**K-15, K-15a, K-15b, pengiriman per kanal:**

| kanal | unit dikirim | trip (titik / muat) | trip | km | BBM | perawatan | tol | jasa angkut | biaya kirim | saluran | selisih kas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| minimarket | 105.248,87 | 35,0830 / 30,0711 | 35,0830 | 1.403,32 | 1.690.718 | 845.359 | 877.074 | 0 | 3.413.151 | 13.645.191 | 1.200.000 |
| swalayan | 106.943,91 | 42,7776 / 21,3888 | 42,7776 | 1.069,44 | 1.610.575 | 858.973 | 641.663 | 0 | 3.111.212 | 16.366.606 | 800.000 |
| gerai segar | 38.596,92 | 9,6492 / 9,2633 | 9,6492 | 337,72 | 339.074 | 237.352 | 192.985 | 6.947.446 | 7.716.856 | 5.461.157 | 600.000 |

Jam awak per unit = Σ(trip × jam per trip) 429,8542 ÷ unit dikirim 250.789,70 = 0,001714.

**K-24 s.d. K-28a, pembelian dan persediaan per produk:**

| produk | terjual | retur (layak) | susut | hapus | target | faktor terima | dibeli | stok akhir | harga perolehan | biaya rata-rata | HPP barang | saldo Rp | penyisihan |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| barang kering | 119.097,06 | 124,76 (99,81) | 156,00 | 156,00 | 72.452,14 | 0,996000 | 114.218,26 | 72.452,14 | 11.300 | 11.178,0418 | 1.329.877.376 | 809.872.999 | 2.429.619 |
| barang segar | 56.097,02 | 213,30 (63,99) | 60,00 | 180,00 | 5.100,85 | 0,906200 | 61.105,58 | 5.100,85 | 19.250 | 20.719,7542 | 1.157.897.004 | 105.688.337 | 0 |
| barang berpendingin | 44.590,15 | 53,51 (26,76) | 50,00 | 125,00 | 11.241,04 | 0,973140 | 44.679,53 | 11.241,04 | 24.350 | 24.372,9997 | 1.085.491.591 | 273.977.918 | 0 |
| barang dagang lain | 31.005,47 | 74,69 (59,75) | 48,00 | 24,00 | 23.710,90 | 0,995000 | 30.883,04 | 23.710,90 | 15.100 | 15.128,2282 | 467.927.940 | 358.703.962 | 4.304.448 |

Target stok = terjual bulan berikut × (tunggu + siklus + pengaman + stok tambahan) ÷ hari kalender; dibeli = (terjual − retur layak + hapus + susut + target − stok lalu) ÷ faktor terima; biaya rata-rata = (saldo lalu + pembelian − klaim terima − rabat − kompensasi) ÷ (stok lalu + unit layak).

- barang kering: pembelian 1.290.666.375, klaim terima 5.162.665, rabat 23.386.875 (1,8120%), kompensasi 0, insentif 17.864.559, klaim rusak 83.673, beban rusak/susut/hapus 278.911 / 1.743.775 / 1.743.775.
- barang segar: pembelian 1.176.282.480, klaim terima 17.644.237, rabat 10.586.542 (0,9000%), kompensasi 0, insentif 0, klaim rusak 0, beban rusak/susut/hapus 3.093.618 / 1.243.185 / 3.729.556.
- barang berpendingin: pembelian 1.087.946.624, klaim terima 7.615.626, rabat 22.194.111 (2,0400%), kompensasi 0, insentif 13.377.046, klaim rusak 326.051, beban rusak/susut/hapus 652.103 / 1.218.650 / 3.046.625.
- barang dagang lain: pembelian 466.333.882, klaim terima 2.331.669, rabat 6.855.108 (1,4700%), kompensasi 0, insentif 0, klaim rusak 45.194, beban rusak/susut/hapus 225.971 / 726.155 / 363.077.
- Pemasok pemasok utama: klaim terhitung 40.995.874 + rabat 48.014.392 = 89.010.266; ditolak 2.670.308; piutang = 86.339.958 × hari ÷ 31 = 83.554.798; uang muka 60.000.000.
- Pemasok pemasok pendukung: klaim terhitung 23.454.849 + rabat 15.008.244 = 38.463.093; ditolak 3.077.047; piutang = 35.386.045 × hari ÷ 31 = 51.366.840; uang muka 0.
- Pembiayaan persediaan: saldo = 242.961.900; bunga = 264.420.000 × 10% ÷ 12 = 2.203.500.

**K-20 s.d. K-23, kapasitas:**

| aktivitas | unit ditangani | jam tersedia | jam alat | jam orang | jam orang tersedia | rasio alat / unit / orang | utilisasi |
|---|---:|---:|---:|---:|---:|---:|---:|
| terima | 250.886,42 | 395,20 | 331,4196 | 836,1046 | 1.248,00 | 0,8386 / 0,7935 / 0,6700 | 0,838612 |
| simpan | 251.119,54 | 208,00 | 158,7768 | 451,9917 | 624,00 | 0,7633 / 0,8624 / 0,7243 | 0,862361 |
| ambil dan kemas | 250.789,70 | 982,80 | 586,1726 | 2.463,0855 | 4.368,00 | 0,5964 / 0,8506 / 0,5639 | 0,850596 |
| muat dan kirim | 250.789,70 | 395,20 | 299,1067 | 429,8542 | 1.664,00 | 0,7568 / 0,9066 / 0,2583 | 0,906556 |
| retur | 466,25 | 208,00 | 0,0000 | 30,2465 | 208,00 | 0,0000 / 0,1121 / 0,1454 | 0,145416 |

Utilisasi penentu 0,906556; utilisasi ruang = 471,4625 ÷ 2.340,00 = 0,201480; faktor serap = min(1; 0,906556 ÷ 0,85) = **1,000000**.

**K-50 s.d. K-58, SDM per kelompok:**

| kelompok | orang | dasar upah | gaji | upah harian+borongan | THR | bonus | BPJS | jumlah |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LANGSUNG | 10,00 | 4.725.000 | 51.975.000 | 71.054.063 | 3.937.500 | 3.937.500 | 4.838.400 | 135.742.463 |
| TIDAK_LANGSUNG | 3,00 | 4.725.000 | 14.883.750 | 0 | 1.181.250 | 1.181.250 | 1.451.520 | 18.697.770 |
| STAF_PABRIK | 4,00 | 8.400.000 | 33.600.000 | 0 | 2.800.000 | 2.800.000 | 3.440.640 | 42.640.640 |
| JUAL | 81,00 | 5.250.000 | 425.250.000 | 0 | 35.437.500 | 35.437.500 | 43.545.600 | 539.670.600 |
| UMUM | 7,00 | 10.500.000 | 73.500.000 | 0 | 6.125.000 | 6.125.000 | 7.456.400 | 93.206.400 |

Upah harian = jam orang JAM 2.923,1862 × 18.000 × 1,05 = 55.248.219; borongan = unit terima 250.886,42 × 60 × 1,05 = 15.805.844.

**K-29 s.d. K-34, pool dan biaya layan:**

| pool | nilai dasar | variabel | tetap | tetap terserap | bagian kegiatan |
|---|---:|---:|---:|---:|---:|
| SDM tidak langsung | 18.697.770 | 3.739.554 | 14.958.216 | 14.958.216 | 0 |
| staf gudang dan toko | 42.640.640 | 0 | 42.640.640 | 42.640.640 | 0 |
| penyusutan | 6.000.000 | 0 | 6.000.000 | 6.000.000 | 0 |
| listrik | 189.756.000 | 56.926.800 | 132.829.200 | 132.829.200 | 3.452.444 |
| air dan utilitas | 4.016.000 | 2.008.000 | 2.008.000 | 2.008.000 | 552.391 |
| pemeliharaan alat | 6.024.000 | 2.409.600 | 3.614.400 | 3.614.400 | 2.071.466 |
| pemeliharaan bangunan | 8.032.000 | 0 | 8.032.000 | 8.032.000 | 0 |
| keamanan dan kebersihan | 12.048.000 | 0 | 12.048.000 | 12.048.000 | 0 |
| mutu dan opname | 4.016.000 | 0 | 4.016.000 | 4.016.000 | 0 |
| asuransi persediaan | 5.020.000 | 0 | 5.020.000 | 5.020.000 | 0 |

Beban kapasitas menganggur = 0. Biaya layan per produk (upah layan + biaya gudang): barang kering 54.062.000 + 124.033.551 = 178.095.551; barang segar 40.788.316 + 81.569.593 = 122.357.910; barang berpendingin 25.582.849 + 60.755.142 = 86.337.990; barang dagang lain 15.309.298 + 35.968.425 = 51.277.723.

**Laba rugi (K-37, K-44, K-45, K-100):**

- Beban pokok = HPP barang 4.041.193.910 + layan 438.069.174 + menganggur 0 + rusak 4.250.603 + susut 4.931.765 + hapus 8.883.033 + NRV -359.733 + ditolak 5.747.355 − insentif 31.241.605 − klaim rusak 454.919 = **4.471.019.583**.
- Beban penjualan = promosi 30.120.000 + SDM JUAL 539.670.600 + penyusutan JUAL 2.000.000 + kirim 14.241.219 + saluran 35.472.953 + selisih kas 2.600.000 = **624.104.773**.
- Beban umum = GA 29.618.000 + SDM UMUM 93.206.400 + penyusutan UMUM 1.000.000 + imbalan 4.000.000 + amortisasi 1.500.000 = **129.324.400**.
- Lain-lain = laba lepas 0 + lain 0 − provisi 2.000.000 = -2.000.000.
- Laba usaha = 5.704.516.358 − 4.471.019.583 − 624.104.773 − 129.324.400 + -2.000.000 = **478.067.603**; penyusutan total 9.000.000; EBITDA 487.067.603.
- Keuangan = bunga KI 3.000.000 + RK 1.250.000 + sewa 0 + stok 2.203.500 − pendapatan bunga 300.000 = 6.153.500; laba sebelum pajak 471.914.103.
- PPh tahun berjalan = (LSP kumulatif + koreksi kumulatif) 473.914.103 × 22% = 104.261.103; beban bulan ini 104.261.103; pajak tangguhan 10.000.000 − 10.000.000 = 0; laba bersih **367.653.000**; OCI 0.

**Pajak dan modal kerja:**

- PPN keluaran 429.065.237; dasar non-bahan 347.040.474; PPN masukan = (4.021.229.361 + 347.040.474 + 100.000.000) × 11% × 0,7 = 344.056.777; setoran 60.000.000; saldo PPN 60.000.000 → **85.008.460**.
- Utang PPh 0 + 104.261.103 − 25.000.000 = **79.261.103**.
- Piutang 279.501.943; persediaan neto 1.541.509.149; utang usaha 2.933.811.112; utang lain 241.137.155; akrual 42.678.436; THR 467.356.250; bonus 49.481.250; gaji 108.106.905; BPJS 19.591.148; imbalan 104.000.000; provisi 7.000.000; pembiayaan 242.961.900.
- Aset modal kerja 2.030.956.200 → 2.044.432.730; liabilitas modal kerja 3.948.945.000 → 4.405.393.718.

**Arus kas dan neraca (K-71, K-102, K-103):**

- Operasi = laba bersih 367.653.000 + penyusutan 9.000.000 + pajak tangguhan 0 − laba lepas 0 − kenaikan aset MK 13.476.530 + kenaikan liabilitas MK 456.448.718 − pengukuran kembali 0 = **819.625.188**.
- Investasi = 0 − 100.000.000 = -100.000.000; pendanaan sebelum RK = −10.000.000 − pokok sewa 0 − dividen 0 = -10.000.000; kas sebelum RK 3.309.625.188; RK -100.000.000.
- Kas akhir = 2.600.000.000 + 609.625.188 = **3.209.625.188** (kas metode langsung: 3.209.625.188).
- Aset = kas 3.209.625.188 + MK 2.044.432.730 + aset tetap neto 513.000.000 + AdP 100.000.000 + hak guna 0 + pajak tangguhan 10.000.000 = **5.877.057.918**.
- Liabilitas = MK 4.405.393.718 + KI 290.000.000 + RK 0 + sewa 0 = 4.695.393.718; ekuitas = modal 500.000.000 + saldo laba 681.664.200 + OCI 0 = 1.181.664.200; liabilitas + ekuitas = **5.877.057.918**.

### Februari (2027-02)

**K-18.** Karyawan toko = 82,00; listrik toko + pusat distribusi = 201.000.000 (× indeks 1,010024 = 203.014.824); ruang jual = 2.490,00.

**K-10 s.d. K-14, penjualan per produk × kanal** (permintaan × pemenuhan = volume; × harga = kotor; − potongan − promo − retur = neto):

| produk | kanal | permintaan | pemenuhan | volume | harga | kotor | potongan | promo | retur | neto |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| barang kering | minimarket | 71.344,00 | 0,931588 | 66.463,21 | 16.000 | 1.063.411.428 | 10.634.114 | 31.583.319 | 2.042.388 | 1.019.151.607 |
| barang kering | swalayan | 51.450,00 | 0,931588 | 47.930,20 | 15.500 | 742.918.140 | 14.858.363 | 29.122.391 | 0 | 698.937.386 |
| barang kering | gerai segar | 4.099,20 | 0,931392 | 3.817,96 | 16.500 | 62.996.374 | 629.964 | 0 | 0 | 62.366.411 |
| barang segar | minimarket | 10.701,60 | 0,903070 | 9.664,29 | 30.000 | 289.928.817 | 2.899.288 | 0 | 0 | 287.029.529 |
| barang segar | swalayan | 22.050,00 | 0,903070 | 19.912,69 | 29.000 | 577.468.112 | 11.549.362 | 0 | 2.263.675 | 563.655.074 |
| barang segar | gerai segar | 25.620,00 | 0,902880 | 23.131,79 | 28.500 | 659.255.890 | 6.592.559 | 13.053.267 | 3.198.050 | 636.412.014 |
| barang berpendingin | minimarket | 21.403,20 | 0,922082 | 19.735,51 | 37.000 | 730.213.702 | 7.302.137 | 0 | 0 | 722.911.565 |
| barang berpendingin | swalayan | 17.640,00 | 0,922082 | 16.265,53 | 36.000 | 585.558.953 | 11.711.179 | 17.215.433 | 1.669.897 | 554.962.444 |
| barang berpendingin | gerai segar | 8.198,40 | 0,921888 | 7.558,01 | 37.500 | 283.425.247 | 2.834.252 | 0 | 0 | 280.590.994 |
| barang dagang lain | minimarket | 17.836,00 | 0,912576 | 16.276,71 | 25.000 | 406.917.638 | 4.069.176 | 8.056.969 | 789.583 | 394.001.910 |
| barang dagang lain | swalayan | 14.700,00 | 0,912576 | 13.414,87 | 24.000 | 321.956.813 | 6.439.136 | 0 | 946.553 | 314.571.124 |
| barang dagang lain | gerai segar | 1.024,80 | 0,912384 | 935,01 | 25.500 | 23.842.784 | 238.428 | 0 | 0 | 23.604.356 |

Pendapatan bersih (K-16) = 2.423.094.611 + 2.132.126.028 + 1.002.973.775 = **5.558.194.413**.

**K-15, K-15a, K-15b, pengiriman per kanal:**

| kanal | unit dikirim | trip (titik / muat) | trip | km | BBM | perawatan | tol | jasa angkut | biaya kirim | saluran | selisih kas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| minimarket | 112.139,72 | 37,3799 / 32,0399 | 37,3799 | 1.495,20 | 1.812.221 | 906.110 | 934.498 | 0 | 3.652.829 | 14.538.568 | 1.400.000 |
| swalayan | 97.523,29 | 39,0093 / 19,5047 | 39,0093 | 975,23 | 1.477.513 | 788.007 | 585.140 | 0 | 2.850.660 | 14.924.882 | 800.000 |
| gerai segar | 35.442,77 | 8,8607 / 8,5063 | 8,8607 | 310,12 | 313.233 | 219.263 | 177.214 | 6.379.698 | 7.089.407 | 5.014.869 | 600.000 |

Jam awak per unit = Σ(trip × jam per trip) 424,6202 ÷ unit dikirim 245.105,77 = 0,001732.

**K-24 s.d. K-28a, pembelian dan persediaan per produk:**

| produk | terjual | retur (layak) | susut | hapus | target | faktor terima | dibeli | stok akhir | harga perolehan | biaya rata-rata | HPP barang | saldo Rp | penyisihan |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| barang kering | 118.211,38 | 132,93 (106,34) | 144,90 | 144,90 | 84.522,74 | 0,996000 | 130.989,41 | 84.522,74 | 11.300 | 11.124,2784 | 1.313.537.581 | 940.254.482 | 2.820.763 |
| barang segar | 52.708,77 | 195,31 (58,59) | 51,01 | 153,03 | 5.128,64 | 0,906200 | 58.355,78 | 5.128,64 | 19.750 | 21.222,7272 | 1.114.478.906 | 108.843.765 | 0 |
| barang berpendingin | 43.559,04 | 48,80 (24,40) | 44,96 | 112,41 | 11.319,07 | 0,973140 | 44.978,15 | 11.319,07 | 24.350 | 24.282,6465 | 1.056.543.823 | 274.856.884 | 0 |
| barang dagang lain | 30.626,58 | 72,80 (58,24) | 47,42 | 23,71 | 23.884,57 | 0,995000 | 30.967,98 | 23.884,57 | 15.100 | 14.986,2035 | 457.885.252 | 357.939.000 | 4.295.268 |

Target stok = terjual bulan berikut × (tunggu + siklus + pengaman + stok tambahan) ÷ hari kalender; dibeli = (terjual − retur layak + hapus + susut + target − stok lalu) ÷ faktor terima; biaya rata-rata = (saldo lalu + pembelian − klaim terima − rabat − kompensasi) ÷ (stok lalu + unit layak).

- barang kering: pembelian 1.480.180.306, klaim terima 5.920.721, rabat 26.820.867 (1,8120%), kompensasi 0, insentif 17.731.707, klaim rusak 88.723, beban rusak/susut/hapus 295.742 / 1.611.955 / 1.611.955.
- barang segar: pembelian 1.152.526.633, klaim terima 17.287.899, rabat 10.372.740 (0,9000%), kompensasi 0, insentif 0, klaim rusak 0, beban rusak/susut/hapus 2.901.503 / 1.082.539 / 3.247.618.
- barang berpendingin: pembelian 1.095.218.002, klaim terima 7.666.526, rabat 22.342.447 (2,0400%), kompensasi 3.372.313, insentif 13.067.712, klaim rusak 296.228, beban rusak/susut/hapus 592.455 / 1.091.849 / 2.729.623.
- barang dagang lain: pembelian 467.616.538, klaim terima 2.338.083, rabat 6.873.963 (1,4700%), kompensasi 0, insentif 0, klaim rusak 43.639, beban rusak/susut/hapus 218.193 / 710.673 / 355.336.
- Pemasok pemasok utama: klaim terhitung 44.586.559 + rabat 51.268.679 = 95.855.237; ditolak 2.875.657; piutang = 92.979.580 × hari ÷ 28 = 99.620.979; uang muka 80.000.000.
- Pemasok pemasok pendukung: klaim terhitung 23.226.990 + rabat 15.141.339 = 38.368.329; ditolak 3.069.466; piutang = 35.298.863 × hari ÷ 28 = 56.730.315; uang muka 0.
- Pembiayaan persediaan: saldo = 282.076.345; bunga = 242.961.900 × 10% ÷ 12 = 2.024.682.

**K-20 s.d. K-23, kapasitas:**

| aktivitas | unit ditangani | jam tersedia | jam alat | jam orang | jam orang tersedia | rasio alat / unit / orang | utilisasi |
|---|---:|---:|---:|---:|---:|---:|---:|
| terima | 265.291,32 | 364,80 | 347,9487 | 876,7188 | 1.152,00 | 0,9538 / 0,9090 / 0,7610 | 0,953807 |
| simpan | 265.516,24 | 192,00 | 165,5503 | 472,5036 | 576,00 | 0,8622 / 0,9878 / 0,8203 | 0,987784 |
| ambil dan kemas | 245.105,77 | 907,20 | 570,8252 | 2.394,8435 | 4.032,00 | 0,6292 / 0,9006 / 0,5940 | 0,900594 |
| muat dan kirim | 245.105,77 | 364,80 | 291,9326 | 424,6202 | 1.536,00 | 0,8003 / 0,9598 / 0,2764 | 0,959844 |
| retur | 449,83 | 192,00 | 0,0000 | 28,8388 | 192,00 | 0,0000 / 0,1171 / 0,1502 | 0,150202 |

Utilisasi penentu 0,987784; utilisasi ruang = 520,9964 ÷ 2.490,00 = 0,209236; faktor serap = min(1; 0,987784 ÷ 0,85) = **1,000000**.

**K-50 s.d. K-58, SDM per kelompok:**

| kelompok | orang | dasar upah | gaji | upah harian+borongan | THR | bonus | BPJS | jumlah |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LANGSUNG | 10,00 | 4.725.000 | 51.975.000 | 70.546.269 | 3.937.500 | 3.937.500 | 4.838.400 | 135.234.669 |
| TIDAK_LANGSUNG | 3,00 | 4.725.000 | 14.883.750 | 0 | 1.181.250 | 1.181.250 | 1.451.520 | 18.697.770 |
| STAF_PABRIK | 4,00 | 8.400.000 | 33.600.000 | 0 | 2.800.000 | 2.800.000 | 3.440.640 | 42.640.640 |
| JUAL | 87,00 | 5.250.000 | 456.750.000 | 0 | 38.062.500 | 38.062.500 | 46.771.200 | 579.646.200 |
| UMUM | 7,00 | 10.500.000 | 73.500.000 | 0 | 6.125.000 | 6.125.000 | 7.456.400 | 93.206.400 |

Upah harian = jam orang JAM 2.848,3024 × 18.000 × 1,05 = 53.832.916; borongan = unit terima 265.291,32 × 60 × 1,05 = 16.713.353.

**K-29 s.d. K-34, pool dan biaya layan:**

| pool | nilai dasar | variabel | tetap | tetap terserap | bagian kegiatan |
|---|---:|---:|---:|---:|---:|
| SDM tidak langsung | 18.697.770 | 3.739.554 | 14.958.216 | 14.958.216 | 0 |
| staf gudang dan toko | 42.640.640 | 0 | 42.640.640 | 42.640.640 | 0 |
| penyusutan | 6.000.000 | 0 | 6.000.000 | 6.000.000 | 0 |
| listrik | 203.014.824 | 60.904.447 | 142.110.377 | 142.110.377 | 3.475.131 |
| air dan utilitas | 4.040.096 | 2.020.048 | 2.020.048 | 2.020.048 | 556.021 |
| pemeliharaan alat | 6.060.144 | 2.424.058 | 3.636.086 | 3.636.086 | 2.085.079 |
| pemeliharaan bangunan | 8.080.192 | 0 | 8.080.192 | 8.080.192 | 0 |
| keamanan dan kebersihan | 12.120.288 | 0 | 12.120.288 | 12.120.288 | 0 |
| mutu dan opname | 4.040.096 | 0 | 4.040.096 | 4.040.096 | 0 |
| asuransi persediaan | 5.050.120 | 0 | 5.050.120 | 5.050.120 | 0 |

Beban kapasitas menganggur = 0. Biaya layan per produk (upah layan + biaya gudang): barang kering 56.273.986 + 134.871.906 = 191.145.892; barang segar 38.506.294 + 80.839.210 = 119.345.504; barang berpendingin 25.255.777 + 62.782.915 = 88.038.692; barang dagang lain 15.198.613 + 37.366.370 = 52.564.982.

**Laba rugi (K-37, K-44, K-45, K-100):**

- Beban pokok = HPP barang 3.942.445.562 + layan 451.095.070 + menganggur 0 + rusak 4.007.893 + susut 4.497.017 + hapus 7.944.532 + NRV 381.965 + ditolak 5.945.123 − insentif 30.799.418 − klaim rusak 428.589 = **4.385.089.155**.
- Beban penjualan = promosi 30.300.720 + SDM JUAL 579.646.200 + penyusutan JUAL 20.743.222 + kirim 13.592.896 + saluran 34.478.319 + selisih kas 2.800.000 = **681.561.356**.
- Beban umum = GA 29.795.708 + SDM UMUM 93.206.400 + penyusutan UMUM 1.000.000 + imbalan 4.000.000 + amortisasi 1.500.000 = **129.502.108**.
- Lain-lain = laba lepas 0 + lain 1.000.000 − provisi 2.000.000 = -1.000.000.
- Laba usaha = 5.558.194.413 − 4.385.089.155 − 681.561.356 − 129.502.108 + -1.000.000 = **361.041.794**; penyusutan total 27.743.222; EBITDA 388.785.015.
- Keuangan = bunga KI 2.900.000 + RK 0 + sewa 0 + stok 2.024.682 − pendapatan bunga 300.000 = 4.624.682; laba sebelum pajak 356.417.111.
- PPh tahun berjalan = (LSP kumulatif + koreksi kumulatif) 832.331.214 × 22% = 183.112.867; beban bulan ini 78.851.764; pajak tangguhan 10.000.000 − 12.000.000 = -2.000.000; laba bersih **279.565.347**; OCI 0.

**Pajak dan modal kerja:**

- PPN keluaran 422.230.858; dasar non-bahan 359.489.633; PPN masukan = (4.195.541.479 + 359.489.633 + 250.000.000) × 11% × 0,7 = 369.987.396; setoran 85.008.460; saldo PPN 85.008.460 → **52.243.462**.
- Utang PPh 79.261.103 + 78.851.764 − 25.000.000 = **133.112.867**.
- Piutang 296.016.132; persediaan neto 1.674.778.099; utang usaha 3.388.948.630; utang lain 276.550.239; akrual 49.699.589; THR 519.462.500; bonus 101.587.500; gaji 125.224.111; BPJS 22.842.200; imbalan 102.000.000; provisi 9.000.000; pembiayaan 282.076.345.
- Aset modal kerja 2.044.432.730 → 2.234.145.525; liabilitas modal kerja 4.405.393.718 → 5.092.747.442.

**Arus kas dan neraca (K-71, K-102, K-103):**

- Operasi = laba bersih 279.565.347 + penyusutan 27.743.222 + pajak tangguhan -2.000.000 − laba lepas 0 − kenaikan aset MK 189.712.795 + kenaikan liabilitas MK 687.353.724 − pengukuran kembali 0 = **802.949.497**.
- Investasi = 0 − 250.000.000 = -250.000.000; pendanaan sebelum RK = −10.000.000 − pokok sewa 15.000.000 − dividen 0 = -25.000.000; kas sebelum RK 3.737.574.685; RK 0.
- Kas akhir = 3.209.625.188 + 527.949.497 = **3.737.574.685** (kas metode langsung: 3.737.574.685).
- Aset = kas 3.737.574.685 + MK 2.234.145.525 + aset tetap neto 848.666.667 + AdP 0 + hak guna 308.427.429 + pajak tangguhan 12.000.000 = **7.140.814.306**.
- Liabilitas = MK 5.092.747.442 + KI 280.000.000 + RK 0 + sewa 306.837.317 = 5.679.584.759; ekuitas = modal 500.000.000 + saldo laba 961.229.547 + OCI 0 = 1.461.229.547; liabilitas + ekuitas = **7.140.814.306**.

### Maret (2027-03)

**K-18.** Karyawan toko = 82,00; listrik toko + pusat distribusi = 201.000.000 (× indeks 1,015074 = 204.029.898); ruang jual = 2.490,00.

**K-10 s.d. K-14, penjualan per produk × kanal** (permintaan × pemenuhan = volume; × harga = kotor; − potongan − promo − retur = neto):

| produk | kanal | permintaan | pemenuhan | volume | harga | kotor | potongan | promo | retur | neto |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| barang kering | minimarket | 65.100,00 | 0,931588 | 60.646,38 | 16.000 | 970.342.061 | 9.703.421 | 28.819.159 | 1.863.639 | 929.955.842 |
| barang kering | swalayan | 46.655,00 | 0,931588 | 43.463,24 | 15.500 | 673.680.191 | 13.473.604 | 26.408.263 | 0 | 633.798.324 |
| barang kering | gerai segar | 3.720,00 | 0,931392 | 3.464,78 | 16.500 | 57.168.841 | 571.688 | 0 | 0 | 56.597.153 |
| barang segar | minimarket | 9.765,00 | 0,903070 | 8.818,48 | 30.000 | 264.554.357 | 2.645.544 | 0 | 0 | 261.908.813 |
| barang segar | swalayan | 19.995,00 | 0,903070 | 18.056,88 | 29.000 | 523.649.655 | 10.472.993 | 0 | 2.052.707 | 511.123.955 |
| barang segar | gerai segar | 23.250,00 | 0,902880 | 20.991,96 | 29.500 | 619.262.820 | 6.192.628 | 12.261.404 | 3.004.044 | 597.804.744 |
| barang berpendingin | minimarket | 19.530,00 | 0,922082 | 18.008,26 | 37.000 | 666.305.674 | 6.663.057 | 0 | 0 | 659.642.617 |
| barang berpendingin | swalayan | 15.996,00 | 0,922082 | 14.749,62 | 36.000 | 530.986.452 | 10.619.729 | 15.611.002 | 1.514.267 | 503.241.454 |
| barang berpendingin | gerai segar | 7.440,00 | 0,921888 | 6.858,85 | 37.500 | 257.206.752 | 2.572.068 | 0 | 0 | 254.634.684 |
| barang dagang lain | minimarket | 16.275,00 | 0,912576 | 14.852,17 | 25.000 | 371.304.360 | 3.713.044 | 7.351.826 | 720.479 | 359.519.011 |
| barang dagang lain | swalayan | 13.330,00 | 0,912576 | 12.164,64 | 24.000 | 291.951.314 | 5.839.026 | 0 | 858.337 | 285.253.951 |
| barang dagang lain | gerai segar | 930,00 | 0,912384 | 848,52 | 25.500 | 21.637.187 | 216.372 | 0 | 0 | 21.420.815 |

Pendapatan bersih (K-16) = 2.211.026.283 + 1.933.417.684 + 930.457.396 = **5.074.901.363**.

**K-15, K-15a, K-15b, pengiriman per kanal:**

| kanal | unit dikirim | trip (titik / muat) | trip | km | BBM | perawatan | tol | jasa angkut | biaya kirim | saluran | selisih kas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| minimarket | 102.325,29 | 34,1084 / 29,2358 | 34,1084 | 1.364,34 | 1.661.884 | 830.942 | 852.711 | 0 | 3.345.537 | 13.266.158 | 1.100.000 |
| swalayan | 88.434,38 | 35,3738 / 17,6869 | 35,3738 | 884,34 | 1.346.512 | 718.140 | 530.606 | 0 | 2.595.258 | 13.533.924 | 800.000 |
| gerai segar | 32.164,10 | 8,0410 / 7,7194 | 8,0410 | 281,44 | 285.678 | 199.975 | 160.821 | 5.789.538 | 6.436.012 | 4.652.287 | 600.000 |

Jam awak per unit = Σ(trip × jam per trip) 386,3507 ÷ unit dikirim 222.923,78 = 0,001733.

**K-24 s.d. K-28a, pembelian dan persediaan per produk:**

| produk | terjual | retur (layak) | susut | hapus | target | faktor terima | dibeli | stok akhir | harga perolehan | biaya rata-rata | HPP barang | saldo Rp | penyisihan |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| barang kering | 107.574,40 | 121,29 (97,03) | 169,05 | 169,05 | 65.932,69 | 0,996000 | 89.583,74 | 65.932,69 | 11.500 | 11.209,7841 | 1.204.526.077 | 739.091.262 | 2.217.274 |
| barang segar | 47.867,32 | 177,19 (53,16) | 51,29 | 153,86 | 4.632,32 | 0,906200 | 52.442,06 | 4.632,32 | 19.750 | 21.266,5168 | 1.014.203.076 | 98.513.345 | 0 |
| barang berpendingin | 39.616,73 | 44,25 (22,12) | 45,28 | 113,19 | 10.223,67 | 0,973140 | 39.724,69 | 10.223,67 | 24.350 | 24.324,2937 | 962.572.697 | 248.683.618 | 0 |
| barang dagang lain | 27.865,33 | 66,20 (52,96) | 47,77 | 23,88 | 21.573,16 | 0,995000 | 25.701,12 | 21.573,16 | 15.100 | 14.929,6939 | 415.032.522 | 322.080.652 | 3.864.968 |

Target stok = terjual bulan berikut × (tunggu + siklus + pengaman + stok tambahan) ÷ hari kalender; dibeli = (terjual − retur layak + hapus + susut + target − stok lalu) ÷ faktor terima; biaya rata-rata = (saldo lalu + pembelian − klaim terima − rabat − kompensasi) ÷ (stok lalu + unit layak).

- barang kering: pembelian 1.030.213.029, klaim terima 4.120.852, rabat 18.667.460 (1,8120%), kompensasi 0, insentif 16.136.159, klaim rusak 81.580, beban rusak/susut/hapus 271.933 / 1.894.963 / 1.894.963.
- barang segar: pembelian 1.035.730.635, klaim terima 15.535.960, rabat 9.321.576 (0,9000%), kompensasi 0, insentif 0, klaim rusak 0, beban rusak/susut/hapus 2.637.710 / 1.090.683 / 3.272.050.
- barang berpendingin: pembelian 967.296.102, klaim terima 6.771.073, rabat 19.732.840 (2,0400%), kompensasi 0, insentif 11.885.020, klaim rusak 269.081, beban rusak/susut/hapus 538.161 / 1.101.313 / 2.753.283.
- barang dagang lain: pembelian 388.086.919, klaim terima 1.940.435, rabat 5.704.878 (1,4700%), kompensasi 0, insentif 0, klaim rusak 39.533, beban rusak/susut/hapus 197.664 / 713.179 / 356.589.
- Pemasok pemasok utama: klaim terhitung 36.186.030 + rabat 40.504.404 = 76.690.433; ditolak 2.300.713; piutang = 74.389.720 × hari ÷ 31 = 71.990.052; uang muka 50.000.000.
- Pemasok pemasok pendukung: klaim terhitung 20.593.661 + rabat 12.922.350 = 33.516.012; ditolak 2.681.281; piutang = 30.834.731 × hari ÷ 31 = 44.760.093; uang muka 0.
- Pembiayaan persediaan: saldo = 221.727.379; bunga = 282.076.345 × 10% ÷ 12 = 2.350.636.

**K-20 s.d. K-23, kapasitas:**

| aktivitas | unit ditangani | jam tersedia | jam alat | jam orang | jam orang tersedia | rasio alat / unit / orang | utilisasi |
|---|---:|---:|---:|---:|---:|---:|---:|
| terima | 207.451,61 | 395,20 | 275,1896 | 694,6592 | 1.248,00 | 0,6963 / 0,6562 / 0,5566 | 0,696330 |
| simpan | 207.656,07 | 208,00 | 132,8063 | 377,4962 | 624,00 | 0,6385 / 0,7131 / 0,6050 | 0,713105 |
| ambil dan kemas | 222.923,78 | 982,80 | 519,0963 | 2.177,6930 | 4.368,00 | 0,5282 / 0,7561 / 0,4986 | 0,756084 |
| muat dan kirim | 222.923,78 | 395,20 | 265,4995 | 386,3507 | 1.664,00 | 0,6718 / 0,8058 / 0,2322 | 0,805826 |
| retur | 408,93 | 208,00 | 0,0000 | 26,2045 | 208,00 | 0,0000 / 0,0983 / 0,1260 | 0,125983 |

Utilisasi penentu 0,805826; utilisasi ruang = 428,9357 ÷ 2.490,00 = 0,172263; faktor serap = min(1; 0,805826 ÷ 0,85) = **0,948031**.

**K-50 s.d. K-58, SDM per kelompok:**

| kelompok | orang | dasar upah | gaji | upah harian+borongan | THR | bonus | BPJS | jumlah |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| LANGSUNG | 10,00 | 4.725.000 | 51.975.000 | 62.025.142 | 3.937.500 | 3.937.500 | 4.838.400 | 126.713.542 |
| TIDAK_LANGSUNG | 3,00 | 4.725.000 | 14.883.750 | 0 | 1.181.250 | 1.181.250 | 1.451.520 | 18.697.770 |
| STAF_PABRIK | 4,00 | 8.400.000 | 33.600.000 | 0 | 2.800.000 | 2.800.000 | 3.440.640 | 42.640.640 |
| JUAL | 87,00 | 5.250.000 | 456.750.000 | 0 | 38.062.500 | 38.062.500 | 46.771.200 | 579.646.200 |
| UMUM | 7,00 | 10.500.000 | 73.500.000 | 0 | 6.125.000 | 6.125.000 | 7.456.400 | 93.206.400 |

Upah harian = jam orang JAM 2.590,2482 × 18.000 × 1,05 = 48.955.690; borongan = unit terima 207.451,61 × 60 × 1,05 = 13.069.451.

**K-29 s.d. K-34, pool dan biaya layan:**

| pool | nilai dasar | variabel | tetap | tetap terserap | bagian kegiatan |
|---|---:|---:|---:|---:|---:|
| SDM tidak langsung | 18.697.770 | 3.739.554 | 14.958.216 | 14.180.851 | 0 |
| staf gudang dan toko | 42.640.640 | 0 | 42.640.640 | 40.424.645 | 0 |
| penyusutan | 6.000.000 | 0 | 6.000.000 | 5.688.185 | 0 |
| listrik | 204.029.898 | 61.208.969 | 142.820.929 | 135.398.655 | 3.026.422 |
| air dan utilitas | 4.060.296 | 2.030.148 | 2.030.148 | 1.924.643 | 484.228 |
| pemeliharaan alat | 6.090.445 | 2.436.178 | 3.654.267 | 3.464.358 | 1.815.853 |
| pemeliharaan bangunan | 8.120.593 | 0 | 8.120.593 | 7.698.573 | 0 |
| keamanan dan kebersihan | 12.180.889 | 0 | 12.180.889 | 11.547.860 | 0 |
| mutu dan opname | 4.060.296 | 0 | 4.060.296 | 3.849.287 | 0 |
| asuransi persediaan | 5.075.371 | 0 | 5.075.371 | 4.811.608 | 0 |

Beban kapasitas menganggur = 12.552.685. Biaya layan per produk (upah layan + biaya gudang): barang kering 50.386.281 + 124.107.530 = 174.493.811; barang segar 37.439.214 + 80.834.169 = 118.273.383; barang berpendingin 24.422.561 + 62.323.131 = 86.745.692; barang dagang lain 14.465.485 + 36.465.188 = 50.930.673.

**Laba rugi (K-37, K-44, K-45, K-100):**

- Beban pokok = HPP barang 3.596.334.373 + layan 430.443.559 + menganggur 12.552.685 + rusak 3.645.469 + susut 4.800.139 + hapus 8.276.886 + NRV -1.033.790 + ditolak 4.981.994 − insentif 28.021.179 − klaim rusak 390.193 = **4.031.589.942**.
- Beban penjualan = promosi 30.452.224 + SDM JUAL 579.646.200 + penyusutan JUAL 18.743.222 + kirim 12.376.807 + saluran 31.452.368 + selisih kas 2.500.000 = **675.170.820**.
- Beban umum = GA 29.944.687 + SDM UMUM 93.206.400 + penyusutan UMUM 1.000.000 + imbalan 4.000.000 + amortisasi 1.500.000 = **129.651.087**.
- Lain-lain = laba lepas 10.000.000 + lain 0 − provisi 2.000.000 = 8.000.000.
- Laba usaha = 5.074.901.363 − 4.031.589.942 − 675.170.820 − 129.651.087 + 8.000.000 = **246.489.514**; penyusutan total 25.743.222; EBITDA 272.232.736.
- Keuangan = bunga KI 2.800.000 + RK 0 + sewa 3.068.373 + stok 2.350.636 − pendapatan bunga 300.000 = 7.919.009; laba sebelum pajak 238.570.505.
- PPh tahun berjalan = (LSP kumulatif + koreksi kumulatif) 1.072.901.719 × 22% = 236.038.378; beban bulan ini 52.925.511; pajak tangguhan 12.000.000 − 9.000.000 = 3.000.000; laba bersih **182.644.994**; OCI -6.000.000.

**Pajak dan modal kerja:**

- PPN keluaran 384.782.366; dasar non-bahan 355.670.378; PPN masukan = (3.421.326.685 + 355.670.378 + 0) × 11% × 0,7 = 290.828.774; setoran 52.243.462; saldo PPN 52.243.462 → **93.953.592**.
- Utang PPh 133.112.867 + 52.925.511 − 25.000.000 = **161.038.378**.
- Piutang 243.632.528; persediaan neto 1.402.286.635; utang usaha 2.496.133.730; utang lain 247.133.546; akrual 44.982.093; THR 0; bonus 153.693.750; gaji 111.731.273; BPJS 20.631.665; imbalan 112.000.000; provisi 8.000.000; pembiayaan 221.727.379.
- Aset modal kerja 2.234.145.525 → 1.834.169.309; liabilitas modal kerja 5.092.747.442 → 3.691.025.406.

**Arus kas dan neraca (K-71, K-102, K-103):**

- Operasi = laba bersih 182.644.994 + penyusutan 25.743.222 + pajak tangguhan 3.000.000 − laba lepas 10.000.000 − kenaikan aset MK -399.976.217 + kenaikan liabilitas MK -1.401.722.036 − pengukuran kembali 6.000.000 = **-806.357.604**.
- Investasi = 150.000.000 − 0 = 150.000.000; pendanaan sebelum RK = −10.000.000 − pokok sewa 11.931.627 − dividen 200.000.000 = -221.931.627; kas sebelum RK 2.859.285.454; RK 0.
- Kas akhir = 3.737.574.685 + -878.289.231 = **2.859.285.454** (kas metode langsung: 2.859.285.454).
- Aset = kas 2.859.285.454 + MK 1.834.169.309 + aset tetap neto 696.333.333 + AdP 0 + hak guna 295.017.541 + pajak tangguhan 9.000.000 = **5.693.805.637**.
- Liabilitas = MK 3.691.025.406 + KI 270.000.000 + RK 0 + sewa 294.905.690 = 4.255.931.096; ekuitas = modal 500.000.000 + saldo laba 943.874.541 + OCI -6.000.000 = 1.437.874.541; liabilitas + ekuitas = **5.693.805.637**.

## 4. Pemeriksaan identitas

| bulan | butir | selisih |
|---|---|---:|
| 2027-01 | aset - liab - ekuitas | 0,000000 |
| 2027-01 | kas tidak langsung - kas langsung | 0,000000 |
| 2027-01 | kas awal + arus kas bersih - kas akhir | 0,000000 |
| 2027-01 | mutasi unit barang kering | 0,000000 |
| 2027-01 | unit layak = kebutuhan barang kering | 0,000000 |
| 2027-01 | saldo Rp = stok akhir x biaya rata-rata barang kering | 0,000000 |
| 2027-01 | target stok tercapai barang kering | 0,000000 |
| 2027-01 | mutasi unit barang segar | 0,000000 |
| 2027-01 | unit layak = kebutuhan barang segar | 0,000000 |
| 2027-01 | saldo Rp = stok akhir x biaya rata-rata barang segar | 0,000000 |
| 2027-01 | target stok tercapai barang segar | 0,000000 |
| 2027-01 | mutasi unit barang berpendingin | 0,000000 |
| 2027-01 | unit layak = kebutuhan barang berpendingin | 0,000000 |
| 2027-01 | saldo Rp = stok akhir x biaya rata-rata barang berpendingin | 0,000000 |
| 2027-01 | target stok tercapai barang berpendingin | 0,000000 |
| 2027-01 | mutasi unit barang dagang lain | 0,000000 |
| 2027-01 | unit layak = kebutuhan barang dagang lain | 0,000000 |
| 2027-01 | saldo Rp = stok akhir x biaya rata-rata barang dagang lain | 0,000000 |
| 2027-01 | target stok tercapai barang dagang lain | 0,000000 |
| 2027-01 | rabat per produk - rabat per pemasok | 0,000000 |
| 2027-01 | klaim terhitung - komponen | 0,000000 |
| 2027-01 | pool dasar - (alokasi + menganggur) | 0,000000 |
| 2027-01 | gerak - alokasi gerak | 0,000000 |
| 2027-01 | SDM langsung - upah produk | 0,000000 |
| 2027-01 | jam awak = jam orang muat dan kirim | 0,000000 |
| 2027-02 | aset - liab - ekuitas | 0,000000 |
| 2027-02 | kas tidak langsung - kas langsung | 0,000000 |
| 2027-02 | kas awal + arus kas bersih - kas akhir | 0,000000 |
| 2027-02 | mutasi unit barang kering | 0,000000 |
| 2027-02 | unit layak = kebutuhan barang kering | 0,000000 |
| 2027-02 | saldo Rp = stok akhir x biaya rata-rata barang kering | 0,000000 |
| 2027-02 | target stok tercapai barang kering | 0,000000 |
| 2027-02 | mutasi unit barang segar | 0,000000 |
| 2027-02 | unit layak = kebutuhan barang segar | 0,000000 |
| 2027-02 | saldo Rp = stok akhir x biaya rata-rata barang segar | 0,000000 |
| 2027-02 | target stok tercapai barang segar | 0,000000 |
| 2027-02 | mutasi unit barang berpendingin | 0,000000 |
| 2027-02 | unit layak = kebutuhan barang berpendingin | 0,000000 |
| 2027-02 | saldo Rp = stok akhir x biaya rata-rata barang berpendingin | 0,000000 |
| 2027-02 | target stok tercapai barang berpendingin | 0,000000 |
| 2027-02 | mutasi unit barang dagang lain | 0,000000 |
| 2027-02 | unit layak = kebutuhan barang dagang lain | 0,000000 |
| 2027-02 | saldo Rp = stok akhir x biaya rata-rata barang dagang lain | 0,000000 |
| 2027-02 | target stok tercapai barang dagang lain | 0,000000 |
| 2027-02 | rabat per produk - rabat per pemasok | 0,000000 |
| 2027-02 | klaim terhitung - komponen | 0,000000 |
| 2027-02 | pool dasar - (alokasi + menganggur) | 0,000000 |
| 2027-02 | gerak - alokasi gerak | 0,000000 |
| 2027-02 | SDM langsung - upah produk | 0,000000 |
| 2027-02 | jam awak = jam orang muat dan kirim | 0,000000 |
| 2027-03 | aset - liab - ekuitas | 0,000000 |
| 2027-03 | kas tidak langsung - kas langsung | 0,000000 |
| 2027-03 | kas awal + arus kas bersih - kas akhir | 0,000000 |
| 2027-03 | mutasi unit barang kering | 0,000000 |
| 2027-03 | unit layak = kebutuhan barang kering | 0,000000 |
| 2027-03 | saldo Rp = stok akhir x biaya rata-rata barang kering | 0,000000 |
| 2027-03 | target stok tercapai barang kering | 0,000000 |
| 2027-03 | mutasi unit barang segar | 0,000000 |
| 2027-03 | unit layak = kebutuhan barang segar | 0,000000 |
| 2027-03 | saldo Rp = stok akhir x biaya rata-rata barang segar | 0,000000 |
| 2027-03 | target stok tercapai barang segar | 0,000000 |
| 2027-03 | mutasi unit barang berpendingin | 0,000000 |
| 2027-03 | unit layak = kebutuhan barang berpendingin | 0,000000 |
| 2027-03 | saldo Rp = stok akhir x biaya rata-rata barang berpendingin | 0,000000 |
| 2027-03 | target stok tercapai barang berpendingin | 0,000000 |
| 2027-03 | mutasi unit barang dagang lain | 0,000000 |
| 2027-03 | unit layak = kebutuhan barang dagang lain | 0,000000 |
| 2027-03 | saldo Rp = stok akhir x biaya rata-rata barang dagang lain | 0,000000 |
| 2027-03 | target stok tercapai barang dagang lain | 0,000000 |
| 2027-03 | rabat per produk - rabat per pemasok | 0,000000 |
| 2027-03 | klaim terhitung - komponen | 0,000000 |
| 2027-03 | pool dasar - (alokasi + menganggur) | 0,000000 |
| 2027-03 | gerak - alokasi gerak | 0,000000 |
| 2027-03 | SDM langsung - upah produk | 0,000000 |
| 2027-03 | jam awak = jam orang muat dan kirim | 0,000000 |
