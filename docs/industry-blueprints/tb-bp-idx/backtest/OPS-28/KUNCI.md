# KUNCI OPS-28: distributor barang konsumsi dengan salesman kanvas (REKAAN)

Semua angka REKAAN. Dihitung tangan oleh penyusun kunci (skrip aritmetika `skenario_ops28/kunci/hitung.py`, pecahan penuh) dari `KEBIJAKAN.md` OPS-28 dan `masukan/` apa adanya, tanpa melihat rumus registry, paket, atau hasil mesin. `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma desimal, titik pemisah ribuan.

## 1. Cerita bisnis

Sebuah distributor rekaan membeli empat kelompok barang konsumsi (barang cepat laku, menengah, lambat, dan promo) dari dua prinsipal (utama dan pendukung), menyimpannya di satu gudang, lalu menjual lewat tiga kanal: toko tradisional (dikunjungi 6 salesman, dikirim armada sendiri), modern trade (2 salesman, 70% armada sendiri), dan grosir dan sub-distributor (2 salesman, 50% armada sendiri, komisi saluran 1%). Pesanan lahir dari kunjungan salesman: outlet dikunjungi × effective call × unit per kunjungan. Sebagian pesanan kembali tidak terkirim; sebagian yang terkirim diretur (salah kirim, rusak, kelebihan stok).

Januari gudang sudah di atas kapasitas normal (faktor serap 1), Februari stok barang cepat laku dinaikkan (hari stok tambahan 5) dan barang menengah mendapat kompensasi penurunan harga Rp 1.000 per unit stok; gudang paling sibuk (faktor serap dibatasi 1). Maret kunjungan turun tajam, harga barang cepat laku naik di toko tradisional, utilisasi turun sehingga timbul beban kapasitas menganggur, THR dan dividen dibayar, kendaraan operasional lama dilepas, dan rekening koran dilunasi sebagian. Rak tambahan gudang dibelanjakan Januari dan Februari, siap Februari; gudang transit disewa mulai Februari.

## 2. Angka masukan pokok

| Bulan | Hari kalender | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|
| Januari | 31 | 26 | 1,004 | 1,05 |
| Februari | 28 | 24 | 1,010024 | 1,05 |
| Maret | 31 | 26 | 1,015074 | 1,05 |

| Kanal | Outlet dikunjungi Jan/Feb/Mar | Outlet berbelanja Jan/Feb/Mar | Salesman | Porsi armada sendiri | Unit per titik antar | Titik per rute | Kapasitas kg | Km per rute | Jam awak per trip |
|---|---|---|---|---|---|---|---|---|---|
| toko tradisional | 6.000 / 5.800 / 4.600 | 3.600 / 3.400 / 2.600 | 6 | 100% | 4,5 | 25 | 1.500 | 50 | 8 |
| modern trade | 120 / 120 / 100 | 110 / 110 / 90 | 2 | 70% | 120 | 4 | 4.000 | 80 | 7 |
| grosir dan sub-distributor | 300 / 290 / 230 | 240 / 230 / 175 | 2 | 50% | 45 | 4 | 5.000 | 60 | 6 |

| Produk | Kanal | Unit per kunjungan efektif | Tidak terkirim | Harga daftar Jan/Feb/Mar | Diskon | Promo | Retur (3 alasan) |
|---|---|---|---|---|---|---|---|
| barang cepat laku | toko tradisional | 3 | 2% | 31.000 / 31.000 / 32.000 | 2% | 1% | 0,5% + 1% + 0% = 1,5% |
| barang cepat laku | modern trade | 70 | 1% | 30.000 / 30.000 / 30.000 | 6% | 0% | 0% + 1% + 1% = 2% |
| barang cepat laku | grosir dan sub-distributor | 30 | 0,5% | 29.000 / 29.000 / 29.000 | 7% | 0% | 0,3% + 1% + 0% = 1,3% |
| barang menengah | toko tradisional | 1,2 | 2% | 71.500 / 71.500 / 71.500 | 2% | 0% | 0,5% + 0,8% + 0% = 1,3% |
| barang menengah | modern trade | 40 | 1% | 69.500 / 69.500 / 69.500 | 6% | 0% | 0% + 0,8% + 0,8% = 1,6% |
| barang menengah | grosir dan sub-distributor | 12 | 0,5% | 67.500 / 67.500 / 67.500 | 7% | 1,5% | 0,3% + 0,8% + 0% = 1,1% |
| barang lambat | toko tradisional | 0,3 | 2% | 145.000 / 145.000 / 145.000 | 2% | 0% | 0,5% + 0,6% + 0% = 1,1% |
| barang lambat | modern trade | 10 | 1% | 139.000 / 139.000 / 139.000 | 6% | 0% | 0% + 0,6% + 1,5% = 2,1% |
| barang lambat | grosir dan sub-distributor | 2,5 | 0,5% | 134.500 / 134.500 / 134.500 | 7% | 0% | 0,3% + 0,6% + 0% = 0,9% |
| barang promo | toko tradisional | 0,1 | 4% | 48.500 / 48.500 / 48.500 | 2% | 5% | 0,5% + 1,2% + 0% = 1,7% |
| barang promo | modern trade | 8 | 1% | 47.000 / 47.000 / 47.000 | 6% | 5% | 0% + 1,2% + 3% = 4,2% |
| barang promo | grosir dan sub-distributor | 1,5 | 0,5% | 45.500 / 45.500 / 45.500 | 7% | 5% | 0,3% + 1,2% + 0% = 1,5% |

| Produk | Stok awal (unit) | Saldo awal Rp | Harga beli prinsipal Jan/Feb/Mar | Ongkos masuk | Tunggu+siklus+pengaman Jan/Feb/Mar | Selisih terima | Opname | Hapus | Layak jual retur | Insentif/unit |
|---|---|---|---|---|---|---|---|---|---|---|
| barang cepat laku | 16.000 | 299.200.000 | 18.500 / 18.500 / 18.900 | 300 | 19 / 24 / 19 | 0,8% | 0,2% | 0% | 70% | 200 |
| barang menengah | 7.000 | 315.700.000 | 44.500 / 44.500 / 44.500 | 600 | 22 / 22 / 22 | 0,6% | 0,2% | 0% | 60% | 500 |
| barang lambat | 2.500 | 207.500.000 | 82.000 / 82.000 / 82.000 | 1.000 | 35 / 35 / 35 | 0,8% | 0,3% | 0,5% | 50% | 0 |
| barang promo | 1.500 | 46.200.000 | 30.000 / 30.500 / 30.500 | 500 | 32 / 32 / 29 | 0,6% | 0,2% | 1% | 40% | 1.500 |

Rabat prinsipal (K-27): prinsipal utama 1,05 × 2% = 2,1%; prinsipal pendukung 0,9 × 1,5% = 1,35%.

Lapis umum: lihat `masukan/isian.csv`; ringkasnya gaji 5 kelompok (JUAL = 2 penyelia + 10 salesman), kenaikan upah 5% Januari, THR bulan 3, PPN 11% (porsi masukan 90%), PPh 22%, PPh 25 Rp 15 juta per bulan, kas minimum Rp 300 juta, plafon rekening koran Rp 500 juta, dividen Rp 100 juta di Maret.

## 3. Langkah hitung per bulan

### Januari 2027

**Penjualan (K-10..K-14).**
| Produk | Kanal | Pesanan = od × EC × u | Volume jual | Kotor | Potongan | Promo | Retur | Neto |
|---|---|---|---|---|---|---|---|---|
| barang cepat laku | toko tradisional | 6.000 × 0,6 × 3 = 10.800,00 | × 0,98 = 10.584,00 | 328.104.000 | 6.562.080 | 3.215.419 | 4.774.898 | 313.551.603 |
| barang cepat laku | modern trade | 120 × 0,916667 × 70 = 7.700,00 | × 0,99 = 7.623,00 | 228.690.000 | 13.721.400 | 0 | 4.299.372 | 210.669.228 |
| barang cepat laku | grosir dan sub-distributor | 300 × 0,8 × 30 = 7.200,00 | × 0,995 = 7.164,00 | 207.756.000 | 14.542.920 | 0 | 2.511.770 | 190.701.310 |
| barang menengah | toko tradisional | 6.000 × 0,6 × 1,2 = 4.320,00 | × 0,98 = 4.233,60 | 302.702.400 | 6.054.048 | 0 | 3.856.429 | 292.791.923 |
| barang menengah | modern trade | 120 × 0,916667 × 40 = 4.400,00 | × 0,99 = 4.356,00 | 302.742.000 | 18.164.520 | 0 | 4.553.240 | 280.024.240 |
| barang menengah | grosir dan sub-distributor | 300 × 0,8 × 12 = 2.880,00 | × 0,995 = 2.865,60 | 193.428.000 | 13.539.960 | 2.698.321 | 1.949.087 | 175.240.632 |
| barang lambat | toko tradisional | 6.000 × 0,6 × 0,3 = 1.080,00 | × 0,98 = 1.058,40 | 153.468.000 | 3.069.360 | 0 | 1.654.385 | 148.744.255 |
| barang lambat | modern trade | 120 × 0,916667 × 10 = 1.100,00 | × 0,99 = 1.089,00 | 151.371.000 | 9.082.260 | 0 | 2.988.064 | 139.300.676 |
| barang lambat | grosir dan sub-distributor | 300 × 0,8 × 2,5 = 600,00 | × 0,995 = 597,00 | 80.296.500 | 5.620.755 | 0 | 672.082 | 74.003.663 |
| barang promo | toko tradisional | 6.000 × 0,6 × 0,1 = 360,00 | × 0,96 = 345,60 | 16.761.600 | 335.232 | 821.318 | 265.286 | 15.339.764 |
| barang promo | modern trade | 120 × 0,916667 × 8 = 880,00 | × 0,99 = 871,20 | 40.946.400 | 2.456.784 | 1.924.481 | 1.535.736 | 35.029.400 |
| barang promo | grosir dan sub-distributor | 300 × 0,8 × 1,5 = 360,00 | × 0,995 = 358,20 | 16.298.100 | 1.140.867 | 757.862 | 215.991 | 14.183.381 |

Pendapatan bersih = 1.889.580.076.

**Pengiriman (K-15, K-15a, K-15b).**
| Kanal | Unit terkirim | Berat rata (kg) | Muat/trip (unit) | Trip a (titik) | Trip b (muatan) | Trip | BBM | Perawatan | Tol | Jasa angkut | Biaya kirim | Biaya saluran |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| toko tradisional | 16.221,60 | 7,021305 | 213,64 | 144,19 | 75,93 | 144,19 | 7.238.438 | 4.343.063 | 2.883.840 | 0 | 14.465.341 | 0 |
| modern trade | 13.939,20 | 7,53125 | 531,12 | 20,33 | 18,37 | 20,33 | 3.265.490 | 1.632.745 | 1.626.240 | 8.363.520 | 14.887.995 | 0 |
| grosir dan sub-distributor | 10.984,80 | 6,945652 | 719,87 | 30,51 | 7,63 | 30,51 | 3.676.246 | 1.654.311 | 1.525.667 | 13.731.000 | 20.587.224 | 4.541.290 |

Jam awak per unit ditangani = Σ(trip × jam per trip) ÷ Σ unit ditangani `muat dan kirim` = 1.478,91 ÷ 37.031,04 (= bobot × unit terkirim 41.145,60) = 0,039937.

**Pembelian dan persediaan (K-24..K-28b).**
| Produk | Terjual | Retur (layak) | Susut | Hapus | Target | Butuh layak | Dibeli | Harga perolehan | Rabat | Klaim terima | Kompensasi | Biaya rata-rata | Beban pokok barang | Stok akhir | Saldo Rp | Penyisihan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| barang cepat laku | 25.371,00 | 404,35 (283,05) | 32,00 | 0,00 | 15.006,63 | 24.126,58 | 24.321,15 | 18.800 | 9.601.991 | 3.657.901 | 0 | 18.520,83 | 462.403.135 | 15.006,63 | 277.935.280 | 1.667.612 |
| barang menengah | 11.455,20 | 156,25 (93,75) | 14,00 | 0,00 | 7.877,85 | 12.253,29 | 12.327,26 | 45.100 | 10.424.236 | 3.335.755 | 0 | 44.558,57 | 503.464.902 | 7.877,85 | 351.025.545 | 5.265.383 |
| barang lambat | 2.744,40 | 39,88 (19,94) | 7,50 | 12,50 | 3.004,04 | 3.248,50 | 3.274,70 | 83.000 | 3.669.301 | 2.174.401 | 0 | 82.361,69 | 222.748.487 | 3.004,04 | 247.418.183 | 19.793.455 |
| barang promo | 1.575,00 | 47,84 (19,14) | 3,00 | 15,00 | 1.590,58 | 1.664,45 | 1.674,49 | 30.500 | 919.296 | 306.432 | 0 | 30.351,70 | 46.351.940 | 1.590,58 | 48.276.822 | 3.620.762 |

| Prinsipal | Klaim terhitung | Ditolak | Piutang klaim | Uang muka |
|---|---|---|---|---|
| prinsipal utama | 37.507.623 | 1.875.381 | 51.724.222 | 40.000.000 |
| prinsipal pendukung | 13.277.281 | 1.327.728 | 11.564.083 | 0 |

Utang pembiayaan persediaan = 144.430.564; bunga = 150.000.000 × 11% ÷ 12 = 1.375.000.

**Kapasitas (K-20..K-23, K-31).**
| Aktivitas | Unit ditangani | Jam alat | Jam orang | Jam tersedia | Kapasitas unit | Jam orang tersedia | Utilisasi |
|---|---|---|---|---|---|---|---|
| terima | 41.597,60 | 290,76 | 514,78 | 395,20 | 55.328,00 | 832,00 | 0,751836 |
| simpan | 41.921,76 | 149,86 | 212,47 | 208,00 | 62.400,00 | 416,00 | 0,720458 |
| ambil dan kemas | 41.145,60 | 441,21 | 1.237,45 | 561,60 | 50.544,00 | 1.872,00 | 0,814055 |
| muat dan kirim | 37.031,04 | 263,66 | 1.478,91 | 395,20 | 47.424,00 | 1.664,00 | 0,888769 |
| retur | 648,33 | 0,00 | 98,58 | 208,00 | 2.496,00 | 208,00 | 0,473936 |

Utilisasi ruang = 445,46 ÷ 1.000 = 0,445462. Faktor serap = min(1; 0,888769 ÷ 0,85) = 1.

**SDM (K-50..K-58).**
| Kelompok | Orang | Dasar upah | Gaji | Upah harian+borongan | THR | Bonus | BPJS | Jumlah |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 8 | 4.725.000 | 41.580.000 | 64.121.845 | 3.150.000 | 3.150.000 | 3.870.720 | 115.872.565 |
| TIDAK_LANGSUNG | 3 | 4.725.000 | 14.883.750 | 0 | 1.181.250 | 1.181.250 | 1.451.520 | 18.697.770 |
| STAF_PABRIK | 4 | 8.400.000 | 33.600.000 | 0 | 2.800.000 | 2.800.000 | 3.440.640 | 42.640.640 |
| JUAL | 12 | 5.250.000 | 63.000.000 | 0 | 5.250.000 | 5.250.000 | 6.451.200 | 79.951.200 |
| UMUM | 6 | 10.500.000 | 63.000.000 | 0 | 5.250.000 | 5.250.000 | 6.391.200 | 79.891.200 |

**Pool dan biaya layan (K-29..K-34).**
| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap terserap | Bagian ikut kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 18.697.770 | 3.739.554 | 14.958.216 | 14.958.216 | 0 |
| staf gudang dan toko | 42.640.640 | 0 | 42.640.640 | 42.640.640 | 0 |
| penyusutan | 6.000.000 | 0 | 6.000.000 | 6.000.000 | 0 |
| listrik | 12.048.000 | 7.228.800 | 4.819.200 | 4.819.200 | 9.200.572 |
| air dan utilitas | 3.012.000 | 1.506.000 | 1.506.000 | 1.506.000 | 1.725.107 |
| pemeliharaan alat | 5.020.000 | 2.008.000 | 3.012.000 | 3.012.000 | 5.750.358 |
| pemeliharaan bangunan | 5.020.000 | 0 | 5.020.000 | 5.020.000 | 0 |
| keamanan dan kebersihan | 7.028.000 | 0 | 7.028.000 | 7.028.000 | 0 |
| mutu dan opname | 3.012.000 | 0 | 3.012.000 | 3.012.000 | 0 |
| asuransi persediaan | 3.514.000 | 0 | 3.514.000 | 3.514.000 | 0 |

| Produk | Upah layan | Biaya gudang | Biaya layan |
|---|---|---|---|
| barang cepat laku | 63.331.333 | 63.436.632 | 126.767.965 |
| barang menengah | 35.584.560 | 38.086.738 | 73.671.298 |
| barang lambat | 10.597.518 | 13.291.253 | 23.888.771 |
| barang promo | 6.359.154 | 7.853.825 | 14.212.979 |

Beban kapasitas menganggur = 0.

**Laba rugi (K-37, K-44, K-45, K-100).**
- Beban pokok = barang 1.234.968.465 + layan 238.541.012 + menganggur 0 + rusak retur 7.545.333 + susut 1.925.255 + hapus 1.484.797 + NRV 3.147.211 + ditolak 3.203.109 − insentif 13.164.300 − klaim rusak 3.531.291 = **1.474.119.591**
- Beban penjualan = promosi 25.100.000 + listing 6.000.000 + SDM JUAL 79.951.200 + penyusutan JUAL 2.000.000 + kerugian piutang 822.487 + kirim engine 49.940.560 + saluran 4.541.290 = **168.355.537**
- Beban umum = GA tunai 29.618.000 + SDM UMUM 79.891.200 + penyusutan UMUM 1.000.000 + imbalan 4.000.000 + amortisasi 1.500.000 = **116.009.200**
- Lain-lain = laba lepas 0 + lain 0 − provisi 2.000.000 = -2.000.000; laba usaha 129.095.748; penyusutan 9.000.000; EBITDA 138.095.748
- Keuangan = bunga bank 4.250.000 + bunga sewa 0 + bunga stok 1.375.000 − pendapatan bunga 300.000 = 5.325.000; LSP 123.770.748
- PPh tahun berjalan = max(0; 125.770.748) × 22% = 27.669.565; beban kini 27.669.565; tangguhan 0; laba bersih **96.101.184**; OCI 0

**Pajak, modal kerja, kas, neraca.**
- PPN: awal 60.000.000 + keluaran 207.853.808 − masukan (1.336.068.993 + 170.529.887 + capex 100.000.000) × 11% × 90% = 159.053.289 − setor 60.000.000 = **48.800.519**
- Utang PPh: 0 + 27.669.565 − PPh 25 15.000.000 = **12.669.565**
- Aset modal kerja 2.623.450.075 (piutang 1.606.125.637 − CKPN 8.772.487 + persediaan neto 894.308.620 + piutang prinsipal 63.288.306 + UM prinsipal 40.000.000 + UM pemasok 12.000.000 + dibayar di muka 16.500.000)
- Liabilitas modal kerja 1.674.752.321 (utang usaha 947.316.015, utang lain 120.911.191, UM pelanggan 25.000.000, akrual 13.701.296, THR 181.131.250, gaji 45.191.225, BPJS 6.969.445, bonus 17.631.250, imbalan 104.000.000, PPh 12.669.565, PPN 48.800.519, provisi 7.000.000, pembiayaan 144.430.564)
- Arus kas operasi -37.896.571; investasi -100.000.000; pendanaan sebelum revolver -10.000.000; kas sebelum revolver 252.103.429; revolver 47.896.571; pendanaan 37.896.571; kas akhir **300.000.000** (= 400.000.000 + -100.000.000)
- Neraca: aset **3.546.450.075** = liabilitas 2.112.648.892 + ekuitas 1.433.801.184 (modal 1.000.000.000, saldo laba 433.801.184, OCI 0)

### Februari 2027

**Penjualan (K-10..K-14).**
| Produk | Kanal | Pesanan = od × EC × u | Volume jual | Kotor | Potongan | Promo | Retur | Neto |
|---|---|---|---|---|---|---|---|---|
| barang cepat laku | toko tradisional | 5.800 × 0,586207 × 3 = 10.200,00 | × 0,98 = 9.996,00 | 309.876.000 | 6.197.520 | 3.036.785 | 4.509.625 | 296.132.070 |
| barang cepat laku | modern trade | 120 × 0,916667 × 70 = 7.700,00 | × 0,99 = 7.623,00 | 228.690.000 | 13.721.400 | 0 | 4.299.372 | 210.669.228 |
| barang cepat laku | grosir dan sub-distributor | 290 × 0,793103 × 30 = 6.900,00 | × 0,995 = 6.865,50 | 199.099.500 | 13.936.965 | 0 | 2.407.113 | 182.755.422 |
| barang menengah | toko tradisional | 5.800 × 0,586207 × 1,2 = 4.080,00 | × 0,98 = 3.998,40 | 285.885.600 | 5.717.712 | 0 | 3.642.183 | 276.525.705 |
| barang menengah | modern trade | 120 × 0,916667 × 40 = 4.400,00 | × 0,99 = 4.356,00 | 302.742.000 | 18.164.520 | 0 | 4.553.240 | 280.024.240 |
| barang menengah | grosir dan sub-distributor | 290 × 0,793103 × 12 = 2.760,00 | × 0,995 = 2.746,20 | 185.368.500 | 12.975.795 | 2.585.891 | 1.867.875 | 167.938.939 |
| barang lambat | toko tradisional | 5.800 × 0,586207 × 0,3 = 1.020,00 | × 0,98 = 999,60 | 144.942.000 | 2.898.840 | 0 | 1.562.475 | 140.480.685 |
| barang lambat | modern trade | 120 × 0,916667 × 10 = 1.100,00 | × 0,99 = 1.089,00 | 151.371.000 | 9.082.260 | 0 | 2.988.064 | 139.300.676 |
| barang lambat | grosir dan sub-distributor | 290 × 0,793103 × 2,5 = 575,00 | × 0,995 = 572,12 | 76.950.812 | 5.386.557 | 0 | 644.078 | 70.920.177 |
| barang promo | toko tradisional | 5.800 × 0,586207 × 0,1 = 340,00 | × 0,96 = 326,40 | 15.830.400 | 316.608 | 775.690 | 250.548 | 14.487.555 |
| barang promo | modern trade | 120 × 0,916667 × 8 = 880,00 | × 0,99 = 871,20 | 40.946.400 | 2.456.784 | 1.924.481 | 1.535.736 | 35.029.400 |
| barang promo | grosir dan sub-distributor | 290 × 0,793103 × 1,5 = 345,00 | × 0,995 = 343,27 | 15.619.012 | 1.093.331 | 726.284 | 206.991 | 13.592.407 |

Pendapatan bersih = 1.827.856.505.

**Pengiriman (K-15, K-15a, K-15b).**
| Kanal | Unit terkirim | Berat rata (kg) | Muat/trip (unit) | Trip a (titik) | Trip b (muatan) | Trip | BBM | Perawatan | Tol | Jasa angkut | Biaya kirim | Biaya saluran |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| toko tradisional | 15.320,40 | 7,021305 | 213,64 | 136,18 | 71,71 | 136,18 | 6.877.321 | 4.126.392 | 2.723.627 | 0 | 13.727.340 | 0 |
| modern trade | 13.939,20 | 7,53125 | 531,12 | 20,33 | 18,37 | 20,33 | 3.285.083 | 1.642.541 | 1.626.240 | 8.363.520 | 14.917.384 | 0 |
| grosir dan sub-distributor | 10.527,10 | 6,945652 | 719,87 | 29,24 | 7,31 | 29,24 | 3.544.208 | 1.594.894 | 1.462.097 | 13.158.875 | 19.760.074 | 4.352.069 |

Jam awak per unit ditangani = Σ(trip × jam per trip) ÷ Σ unit ditangani `muat dan kirim` = 1.407,20 ÷ 35.808,03 (= bobot × unit terkirim 39.786,70) = 0,039298.

**Pembelian dan persediaan (K-24..K-28b).**
| Produk | Terjual | Retur (layak) | Susut | Hapus | Target | Butuh layak | Dibeli | Harga perolehan | Rabat | Klaim terima | Kompensasi | Biaya rata-rata | Beban pokok barang | Stok akhir | Saldo Rp | Penyisihan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| barang cepat laku | 24.484,50 | 391,65 (274,16) | 30,01 | 0,00 | 16.375,50 | 25.609,23 | 25.815,75 | 18.800 | 10.192.060 | 3.882.689 | 0 | 18.445,92 | 444.414.671 | 16.375,50 | 302.061.105 | 1.812.367 |
| barang menengah | 11.100,60 | 151,88 (91,13) | 15,76 | 0,00 | 6.844,44 | 9.991,82 | 10.052,13 | 45.100 | 8.500.332 | 2.720.106 | 7.877.845 | 43.944,78 | 481.138.907 | 6.844,44 | 300.777.200 | 4.511.658 |
| barang lambat | 2.660,72 | 39,01 (19,51) | 9,01 | 15,02 | 2.613,39 | 2.274,60 | 2.292,94 | 83.000 | 2.569.240 | 1.522.512 | 0 | 82.150,02 | 215.373.634 | 2.613,39 | 214.690.093 | 17.175.207 |
| barang promo | 1.540,88 | 47,29 (18,92) | 3,18 | 15,91 | 1.398,39 | 1.348,85 | 1.356,99 | 31.000 | 757.202 | 252.401 | 0 | 30.391,59 | 45.392.474 | 1.398,39 | 42.499.165 | 3.187.437 |

| Prinsipal | Klaim terhitung | Ditolak | Piutang klaim | Uang muka |
|---|---|---|---|---|
| prinsipal utama | 41.336.466 | 2.066.823 | 63.111.926 | 50.000.000 |
| prinsipal pendukung | 13.113.113 | 1.311.311 | 12.644.787 | 0 |

Utang pembiayaan persediaan = 124.562.468; bunga = 144.430.564 × 11% ÷ 12 = 1.323.947.

**Kapasitas (K-20..K-23, K-31).**
| Aktivitas | Unit ditangani | Jam alat | Jam orang | Jam tersedia | Kapasitas unit | Jam orang tersedia | Utilisasi |
|---|---|---|---|---|---|---|---|
| terima | 39.517,82 | 269,52 | 471,89 | 364,80 | 51.072,00 | 768,00 | 0,773767 |
| simpan | 39.832,74 | 138,39 | 194,36 | 192,00 | 57.600,00 | 384,00 | 0,720797 |
| ambil dan kemas | 39.786,70 | 426,96 | 1.197,41 | 518,40 | 46.656,00 | 1.728,00 | 0,852767 |
| muat dan kirim | 35.808,03 | 255,12 | 1.407,20 | 364,80 | 43.776,00 | 1.536,00 | 0,916145 |
| retur | 629,84 | 0,00 | 95,91 | 192,00 | 2.304,00 | 192,00 | 0,499545 |

Utilisasi ruang = 421,00 ÷ 1.000 = 0,420997. Faktor serap = min(1; 0,916145 ÷ 0,85) = 1.

**SDM (K-50..K-58).**
| Kelompok | Orang | Dasar upah | Gaji | Upah harian+borongan | THR | Bonus | BPJS | Jumlah |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 8 | 4.725.000 | 41.580.000 | 61.413.272 | 3.150.000 | 3.150.000 | 3.870.720 | 113.163.992 |
| TIDAK_LANGSUNG | 3 | 4.725.000 | 14.883.750 | 0 | 1.181.250 | 1.181.250 | 1.451.520 | 18.697.770 |
| STAF_PABRIK | 4 | 8.400.000 | 33.600.000 | 0 | 2.800.000 | 2.800.000 | 3.440.640 | 42.640.640 |
| JUAL | 12 | 5.250.000 | 63.000.000 | 0 | 5.250.000 | 5.250.000 | 6.451.200 | 79.951.200 |
| UMUM | 6 | 10.500.000 | 63.000.000 | 0 | 5.250.000 | 5.250.000 | 6.391.200 | 79.891.200 |

**Pool dan biaya layan (K-29..K-34).**
| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap terserap | Bagian ikut kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 18.697.770 | 3.739.554 | 14.958.216 | 14.958.216 | 0 |
| staf gudang dan toko | 42.640.640 | 0 | 42.640.640 | 42.640.640 | 0 |
| penyusutan | 24.743.222 | 0 | 24.743.222 | 24.743.222 | 0 |
| listrik | 12.120.288 | 7.272.173 | 4.848.115 | 4.848.115 | 8.807.337 |
| air dan utilitas | 3.030.072 | 1.515.036 | 1.515.036 | 1.515.036 | 1.651.376 |
| pemeliharaan alat | 5.050.120 | 2.020.048 | 3.030.072 | 3.030.072 | 5.504.586 |
| pemeliharaan bangunan | 5.050.120 | 0 | 5.050.120 | 5.050.120 | 0 |
| keamanan dan kebersihan | 7.070.168 | 0 | 7.070.168 | 7.070.168 | 0 |
| mutu dan opname | 3.030.072 | 0 | 3.030.072 | 3.030.072 | 0 |
| asuransi persediaan | 3.535.084 | 0 | 3.535.084 | 3.535.084 | 0 |

| Produk | Upah layan | Biaya gudang | Biaya layan |
|---|---|---|---|
| barang cepat laku | 63.435.931 | 75.228.253 | 138.664.184 |
| barang menengah | 33.947.201 | 42.609.249 | 76.556.449 |
| barang lambat | 9.678.611 | 14.229.770 | 23.908.381 |
| barang promo | 6.102.249 | 8.863.583 | 14.965.832 |

Beban kapasitas menganggur = 0.

**Laba rugi (K-37, K-44, K-45, K-100).**
- Beban pokok = barang 1.186.319.686 + layan 254.094.847 + menganggur 0 + rusak retur 7.301.894 + susut 2.083.030 + hapus 1.717.314 + NRV -3.660.542 + ditolak 3.378.135 − insentif 12.758.512 − klaim rusak 3.416.679 = **1.435.059.172**
- Beban penjualan = promosi 25.250.600 + listing 6.000.000 + SDM JUAL 79.951.200 + penyusutan JUAL 2.000.000 + kerugian piutang 782.383 + kirim engine 48.404.798 + saluran 4.352.069 = **166.741.051**
- Beban umum = GA tunai 29.795.708 + SDM UMUM 79.891.200 + penyusutan UMUM 1.000.000 + imbalan 4.000.000 + amortisasi 1.500.000 = **116.186.908**
- Lain-lain = laba lepas 0 + lain 1.000.000 − provisi 2.000.000 = -1.000.000; laba usaha 108.869.374; penyusutan 27.743.222; EBITDA 136.612.596
- Keuangan = bunga bank 4.748.707 + bunga sewa 0 + bunga stok 1.323.947 − pendapatan bunga 300.000 = 5.772.654; LSP 103.096.720
- PPh tahun berjalan = max(0; 230.867.468) × 22% = 50.790.843; beban kini 23.121.278; tangguhan -2.000.000; laba bersih **81.975.442**; OCI 0

**Pajak, modal kerja, kas, neraca.**
- PPN: awal 48.800.519 + keluaran 201.064.216 − masukan (1.171.068.043 + 168.652.398 + capex 250.000.000) × 11% × 90% = 157.382.324 − setor 48.800.519 = **43.681.892**
- Utang PPh: 12.669.565 + 23.121.278 − PPh 25 15.000.000 = **20.790.843**
- Aset modal kerja 2.727.123.239 (piutang 1.750.580.503 − CKPN 9.554.870 + persediaan neto 833.340.894 + piutang prinsipal 75.756.713 + UM prinsipal 50.000.000 + UM pemasok 12.000.000 + dibayar di muka 15.000.000)
- Liabilitas modal kerja 1.683.121.555 (utang usaha 919.288.414, utang lain 132.392.132, UM pelanggan 25.000.000, akrual 15.115.166, THR 198.762.500, gaji 49.549.468, BPJS 7.716.171, bonus 35.262.500, imbalan 102.000.000, PPh 20.790.843, PPN 43.681.892, provisi 9.000.000, pembiayaan 124.562.468)
- Arus kas operasi 12.414.734; investasi -250.000.000; pendanaan sebelum revolver -25.000.000; kas sebelum revolver 37.414.734; revolver 262.585.266; pendanaan 237.585.266; kas akhir **300.000.000** (= 300.000.000 + 0)
- Neraca: aset **4.196.217.334** = liabilitas 2.680.440.709 + ekuitas 1.515.776.625 (modal 1.000.000.000, saldo laba 515.776.625, OCI 0)

### Maret 2027

**Penjualan (K-10..K-14).**
| Produk | Kanal | Pesanan = od × EC × u | Volume jual | Kotor | Potongan | Promo | Retur | Neto |
|---|---|---|---|---|---|---|---|---|
| barang cepat laku | toko tradisional | 4.600 × 0,565217 × 3 = 7.800,00 | × 0,98 = 7.644,00 | 244.608.000 | 4.892.160 | 2.397.158 | 3.559.780 | 233.758.901 |
| barang cepat laku | modern trade | 100 × 0,9 × 70 = 6.300,00 | × 0,99 = 6.237,00 | 187.110.000 | 11.226.600 | 0 | 3.517.668 | 172.365.732 |
| barang cepat laku | grosir dan sub-distributor | 230 × 0,76087 × 30 = 5.250,00 | × 0,995 = 5.223,75 | 151.488.750 | 10.604.212 | 0 | 1.831.499 | 139.053.039 |
| barang menengah | toko tradisional | 4.600 × 0,565217 × 1,2 = 3.120,00 | × 0,98 = 3.057,60 | 218.618.400 | 4.372.368 | 0 | 2.785.198 | 211.460.834 |
| barang menengah | modern trade | 100 × 0,9 × 40 = 3.600,00 | × 0,99 = 3.564,00 | 247.698.000 | 14.861.880 | 0 | 3.725.378 | 229.110.742 |
| barang menengah | grosir dan sub-distributor | 230 × 0,76087 × 12 = 2.100,00 | × 0,995 = 2.089,50 | 141.041.250 | 9.872.888 | 1.967.525 | 1.421.209 | 127.779.628 |
| barang lambat | toko tradisional | 4.600 × 0,565217 × 0,3 = 780,00 | × 0,98 = 764,40 | 110.838.000 | 2.216.760 | 0 | 1.194.834 | 107.426.406 |
| barang lambat | modern trade | 100 × 0,9 × 10 = 900,00 | × 0,99 = 891,00 | 123.849.000 | 7.430.940 | 0 | 2.444.779 | 113.973.281 |
| barang lambat | grosir dan sub-distributor | 230 × 0,76087 × 2,5 = 437,50 | × 0,995 = 435,31 | 58.549.531 | 4.098.467 | 0 | 490.060 | 53.961.004 |
| barang promo | toko tradisional | 4.600 × 0,565217 × 0,1 = 260,00 | × 0,96 = 249,60 | 12.105.600 | 242.112 | 593.174 | 191.595 | 11.078.718 |
| barang promo | modern trade | 100 × 0,9 × 8 = 720,00 | × 0,99 = 712,80 | 33.501.600 | 2.010.096 | 1.574.575 | 1.256.511 | 28.660.418 |
| barang promo | grosir dan sub-distributor | 230 × 0,76087 × 1,5 = 262,50 | × 0,995 = 261,19 | 11.884.031 | 831.882 | 552.607 | 157.493 | 10.342.048 |

Pendapatan bersih = 1.438.970.752.

**Pengiriman (K-15, K-15a, K-15b).**
| Kanal | Unit terkirim | Berat rata (kg) | Muat/trip (unit) | Trip a (titik) | Trip b (muatan) | Trip | BBM | Perawatan | Tol | Jasa angkut | Biaya kirim | Biaya saluran |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| toko tradisional | 11.715,60 | 7,021305 | 213,64 | 104,14 | 54,84 | 104,14 | 5.285.423 | 3.171.254 | 2.082.773 | 0 | 10.539.451 | 0 |
| modern trade | 11.404,80 | 7,53125 | 531,12 | 16,63 | 15,03 | 16,63 | 2.701.234 | 1.350.617 | 1.330.560 | 6.842.880 | 12.225.291 | 0 |
| grosir dan sub-distributor | 8.009,75 | 6,945652 | 719,87 | 22,25 | 5,56 | 22,25 | 2.710.163 | 1.219.573 | 1.112.465 | 10.012.188 | 15.054.390 | 3.311.357 |

Jam awak per unit ditangani = Σ(trip × jam per trip) ÷ Σ unit ditangani `muat dan kirim` = 1.083,03 ÷ 28.017,13 (= bobot × unit terkirim 31.130,15) = 0,038656.

**Pembelian dan persediaan (K-24..K-28b).**
| Produk | Terjual | Retur (layak) | Susut | Hapus | Target | Butuh layak | Dibeli | Harga perolehan | Rabat | Klaim terima | Kompensasi | Biaya rata-rata | Beban pokok barang | Stok akhir | Saldo Rp | Penyisihan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| barang cepat laku | 19.104,75 | 307,31 (215,12) | 32,75 | 0,00 | 11.709,36 | 14.256,25 | 14.371,22 | 19.200 | 5.794.475 | 2.207.419 | 0 | 18.607,71 | 349.777.279 | 11.709,36 | 217.884.394 | 1.307.306 |
| barang menengah | 8.711,10 | 119,76 (71,85) | 13,69 | 0,00 | 6.182,07 | 7.990,57 | 8.038,80 | 45.100 | 6.797.812 | 2.175.300 | 0 | 44.108,79 | 378.953.697 | 6.182,07 | 272.683.646 | 4.090.255 |
| barang lambat | 2.090,71 | 31,04 (15,52) | 7,84 | 13,07 | 2.360,48 | 1.843,19 | 1.858,06 | 83.000 | 2.081.953 | 1.233.750 | 0 | 82.034,40 | 168.964.224 | 2.360,48 | 193.640.710 | 15.491.257 |
| barang promo | 1.223,59 | 38,10 (15,24) | 2,80 | 13,98 | 1.144,65 | 971,39 | 977,25 | 31.000 | 545.307 | 181.769 | 0 | 30.410,87 | 36.051.752 | 1.144,65 | 34.809.695 | 2.610.727 |

| Prinsipal | Klaim terhitung | Ditolak | Piutang klaim | Uang muka |
|---|---|---|---|---|
| prinsipal utama | 25.163.465 | 1.258.173 | 34.701.230 | 30.000.000 |
| prinsipal pendukung | 8.579.436 | 857.944 | 7.472.412 | 0 |

Utang pembiayaan persediaan = 112.628.942; bunga = 124.562.468 × 11% ÷ 12 = 1.141.823.

**Kapasitas (K-20..K-23, K-31).**
| Aktivitas | Unit ditangani | Jam alat | Jam orang | Jam tersedia | Kapasitas unit | Jam orang tersedia | Utilisasi |
|---|---|---|---|---|---|---|---|
| terima | 25.245,33 | 177,03 | 312,96 | 395,20 | 55.328,00 | 832,00 | 0,456285 |
| simpan | 25.493,43 | 91,32 | 129,65 | 208,00 | 62.400,00 | 416,00 | 0,439015 |
| ambil dan kemas | 31.130,15 | 334,40 | 937,77 | 561,60 | 50.544,00 | 1.872,00 | 0,615902 |
| muat dan kirim | 28.017,13 | 199,80 | 1.083,03 | 395,20 | 47.424,00 | 1.664,00 | 0,650859 |
| retur | 496,20 | 0,00 | 75,72 | 208,00 | 2.496,00 | 208,00 | 0,364026 |

Utilisasi ruang = 345,89 ÷ 1.000 = 0,345889. Faktor serap = min(1; 0,650859 ÷ 0,85) = 0,765716.

**SDM (K-50..K-58).**
| Kelompok | Orang | Dasar upah | Gaji | Upah harian+borongan | THR | Bonus | BPJS | Jumlah |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 8 | 4.725.000 | 41.580.000 | 46.251.036 | 3.150.000 | 3.150.000 | 3.870.720 | 98.001.756 |
| TIDAK_LANGSUNG | 3 | 4.725.000 | 14.883.750 | 0 | 1.181.250 | 1.181.250 | 1.451.520 | 18.697.770 |
| STAF_PABRIK | 4 | 8.400.000 | 33.600.000 | 0 | 2.800.000 | 2.800.000 | 3.440.640 | 42.640.640 |
| JUAL | 12 | 5.250.000 | 63.000.000 | 0 | 5.250.000 | 5.250.000 | 6.451.200 | 79.951.200 |
| UMUM | 6 | 10.500.000 | 63.000.000 | 0 | 5.250.000 | 5.250.000 | 6.391.200 | 79.891.200 |

**Pool dan biaya layan (K-29..K-34).**
| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap terserap | Bagian ikut kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 18.697.770 | 3.739.554 | 14.958.216 | 11.453.750 | 0 |
| staf gudang dan toko | 42.640.640 | 0 | 42.640.640 | 32.650.634 | 0 |
| penyusutan | 24.743.222 | 0 | 24.743.222 | 18.946.289 | 0 |
| listrik | 12.180.889 | 7.308.534 | 4.872.356 | 3.730.842 | 6.517.143 |
| air dan utilitas | 3.045.222 | 1.522.611 | 1.522.611 | 1.165.888 | 1.221.964 |
| pemeliharaan alat | 5.075.371 | 2.030.148 | 3.045.222 | 2.331.776 | 4.073.215 |
| pemeliharaan bangunan | 5.075.371 | 0 | 5.075.371 | 3.886.294 | 0 |
| keamanan dan kebersihan | 7.105.519 | 0 | 7.105.519 | 5.440.812 | 0 |
| mutu dan opname | 3.045.222 | 0 | 3.045.222 | 2.331.776 | 0 |
| asuransi persediaan | 3.552.759 | 0 | 3.552.759 | 2.720.406 | 0 |

| Produk | Upah layan | Biaya gudang | Biaya layan |
|---|---|---|---|
| barang cepat laku | 53.300.733 | 56.916.785 | 110.217.518 |
| barang menengah | 30.516.133 | 35.230.876 | 65.747.010 |
| barang lambat | 8.750.927 | 11.722.209 | 20.473.135 |
| barang promo | 5.433.964 | 7.201.768 | 12.635.731 |

Beban kapasitas menganggur = 25.902.670.

**Laba rugi (K-37, K-44, K-45, K-100).**
- Beban pokok = barang 933.746.953 + layan 209.073.393 + menganggur 25.902.670 + rusak retur 5.796.660 + susut 1.941.437 + hapus 1.497.201 + NRV -3.187.124 + ditolak 2.116.117 − insentif 10.011.881 − klaim rusak 2.713.235 = **1.164.162.190**
- Beban penjualan = promosi 25.376.853 + listing 6.000.000 + SDM JUAL 79.951.200 + penyusutan JUAL 0 + kerugian piutang -2.681.346 + kirim engine 37.819.131 + saluran 3.311.357 = **149.777.195**
- Beban umum = GA tunai 29.944.687 + SDM UMUM 79.891.200 + penyusutan UMUM 1.000.000 + imbalan 4.000.000 + amortisasi 1.500.000 = **116.335.887**
- Lain-lain = laba lepas 10.000.000 + lain 0 − provisi 2.000.000 = 8.000.000; laba usaha 16.695.480; penyusutan 25.743.222; EBITDA 42.438.702
- Keuangan = bunga bank 7.931.023 + bunga sewa 3.068.373 + bunga stok 1.141.823 − pendapatan bunga 300.000 = 11.841.219; LSP 4.854.261
- PPh tahun berjalan = max(0; 237.721.730) × 22% = 52.298.781; beban kini 1.507.937; tangguhan 3.000.000; laba bersih **346.324**; OCI -6.000.000

**Pajak, modal kerja, kas, neraca.**
- PPN: awal 43.681.892 + keluaran 158.286.783 − masukan (822.990.917 + 153.344.704 + capex 0) × 11% × 90% = 96.657.226 − setor 43.681.892 = **61.629.556**
- Utang PPh: 20.790.843 + 1.507.937 − PPh 25 15.000.000 = **7.298.781**
- Aset modal kerja 2.049.326.079 (piutang 1.267.007.061 − CKPN 6.873.524 + persediaan neto 695.518.900 + piutang prinsipal 42.173.641 + UM prinsipal 30.000.000 + UM pemasok 8.000.000 + dibayar di muka 13.500.000)
- Liabilitas modal kerja 1.129.021.045 (utang usaha 583.527.108, utang lain 108.726.342, UM pelanggan 20.000.000, akrual 13.038.284, THR 0, gaji 42.308.836, BPJS 6.969.445, bonus 52.893.750, imbalan 112.000.000, PPh 7.298.781, PPN 61.629.556, provisi 8.000.000, pembiayaan 112.628.942)
- Arus kas operasi 136.786.195; investasi 150.000.000; pendanaan sebelum revolver -121.931.627; kas sebelum revolver 464.854.568; revolver -164.854.568; pendanaan -286.786.195; kas akhir **300.000.000** (= 300.000.000 + 0)
- Neraca: aset **3.349.676.953** = liabilitas 1.939.554.003 + ekuitas 1.410.122.949 (modal 1.000.000.000, saldo laba 416.122.949, OCI -6.000.000)

## 4. Pemeriksaan identitas

Semua butir berikut bernilai nol persis (pecahan) di ketiga bulan: neraca pembuka seimbang dan tb_awal berjumlah nol; aset − liabilitas − ekuitas; kas awal + arus kas bersih − kas akhir; kas metode tidak langsung − kas metode langsung; mutasi unit dan Rp tiap produk; unit dibeli = layak + diklaim; saldo Rp = stok × biaya rata-rata; target stok tercapai; rabat per produk = per prinsipal; klaim terhitung = komponen; pool = alokasi + menganggur; bagian ikut kegiatan habis teralokasi; SDM LANGSUNG = upah layan; jam orang `muat dan kirim` = jam awak semua trip; neraca saldo dari baris `AKUN:` (tanpa IDLE) + saldo laba awal − dividen = nol.
