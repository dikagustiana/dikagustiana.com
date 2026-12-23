# KUNCI OPS-29: distributor farmasi dan alat kesehatan (REKAAN)

Semua angka REKAAN. Dihitung tangan (skrip `skenario_ops29/kunci/hitung.py`, pecahan penuh) dari `KEBIJAKAN.md` OPS-29 dan `masukan/` apa adanya, tanpa melihat registry, paket, atau hasil mesin. `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma = desimal, titik = ribuan.

## 1. Cerita bisnis

Distributor rekaan membeli empat kelompok barang (obat keras, obat bebas, alat kesehatan, produk rantai dingin) dari dua prinsipal (prinsipal obat, prinsipal alat kesehatan; produk rantai dingin 70/30) dan menjualnya ke tiga kanal: apotek, rumah sakit dan klinik, toko obat dan e-katalog. Sebagian pesanan tertahan batas kredit pelanggan dan hilang. Gudang (termasuk ruang pendingin) melayani lima aktivitas; armada sendiri mengantar ke apotek seluruhnya, ke rumah sakit 80%, ke toko obat 40%, sisanya pihak ketiga. Prinsipal memberi rabat atas pencapaian target, insentif per unit, kompensasi penurunan harga (obat bebas, Februari), dan menerima klaim barang kurang atau rusak; sebagian klaim ditolak. Alat kesehatan dan produk rantai dingin sebagian dibiayai fasilitas persediaan.

Januari dan Februari padat (ambil dan kemas di atas kapasitas normal), Maret turun tajam sehingga timbul beban kapasitas menganggur. Ruang pendingin tambahan dibangun Januari–Februari dan siap Februari; sewa gudang transit (PSAK 116, tujuan PABRIK) mulai Februari; kendaraan lama dilepas Maret; THR dan dividen dibayar Maret; rekening koran menjaga kas minimum 300 juta.

## 2. Masukan dalam bahasa biasa

| Bulan | Hari kalender | Libur | Hari kerja | Inflasi | Indeks inflasi | Kenaikan upah | Indeks upah |
|---|---|---|---|---|---|---|---|
| Januari | 31 | 5 | 26 | 0,4% | 1,004 | 5% | 1,05 |
| Februari | 28 | 4 | 24 | 0,6% | 1,010024 | 0% | 1,05 |
| Maret | 31 | 5 | 26 | 0,5% | 1,015074 | 0% | 1,05 |

Semua input skenario (L1.17) kosong; tidak ada valuta asing.

### Penjualan (K-10..K-14)
| Produk | Kanal | Unit dipesan J/F/M | Pemenuhan stok | Ditahan kredit | Harga daftar J/F/M | Diskon | Promo | Retur (3 alasan) |
|---|---|---|---|---|---|---|---|---|
| obat keras | apotek | 6.000 / 5.800 / 4.600 | 98% | 1% | 72.500 / 72.500 / 74.000 | 2% | 0% | 0,4% + 0,4% + 0% |
| obat keras | rumah sakit dan klinik | 4.000 / 3.900 / 3.200 | 98% | 6% | 70.000 / 70.000 / 70.000 | 4% | 0% | 0% + 0,4% + 0% |
| obat keras | toko obat dan e-katalog | 1.500 / 1.450 / 1.200 | 98% | 2% | 71.500 / 71.500 / 71.500 | 5% | 0% | 0,3% + 0,4% + 0,5% |
| obat bebas | apotek | 9.000 / 8.600 / 7.000 | 99% | 1% | 21.500 / 21.500 / 21.500 | 2% | 1% | 0,4% + 0,6% + 0,6% |
| obat bebas | rumah sakit dan klinik | 1.500 / 1.450 / 1.200 | 99% | 6% | 21.000 / 21.000 / 21.000 | 4% | 0% | 0% + 0,6% + 0% |
| obat bebas | toko obat dan e-katalog | 7.000 / 6.700 / 5.400 | 99% | 2% | 21.000 / 21.000 / 21.000 | 5% | 1,5% | 0,3% + 0,6% + 1% |
| alat kesehatan | apotek | 800 / 780 / 640 | 95% | 1% | 193.000 / 193.000 / 193.000 | 2% | 0% | 0,4% + 0,8% + 0% |
| alat kesehatan | rumah sakit dan klinik | 1.200 / 1.150 / 950 | 95% | 6% | 185.000 / 185.000 / 185.000 | 4% | 0% | 0% + 0,8% + 0% |
| alat kesehatan | toko obat dan e-katalog | 600 / 580 / 480 | 95% | 2% | 189.500 / 189.500 / 189.500 | 5% | 0% | 0,3% + 0,8% + 0% |
| produk rantai dingin | apotek | 300 / 290 / 240 | 93% | 1% | 322.000 / 322.000 / 322.000 | 2% | 0% | 0,4% + 1% + 0% |
| produk rantai dingin | rumah sakit dan klinik | 700 / 680 / 560 | 93% | 6% | 313.500 / 313.500 / 313.500 | 4% | 0% | 0% + 1% + 0% |
| produk rantai dingin | toko obat dan e-katalog | 100 / 95 / 80 | 93% | 2% | 316.000 / 316.000 / 316.000 | 5% | 0% | 0,3% + 1% + 0% |

Porsi retur layak jual: obat keras 70%; obat bebas 80%; alat kesehatan 60%; produk rantai dingin 10%. Komisi saluran toko obat dan e-katalog 1,5% dari pendapatan neto kanal.

### Pengiriman dan jam awak (K-15a, K-15b)
| Kanal | Ukuran drop | Porsi armada sendiri | Titik per rute | Kapasitas muat | Km per rute | Liter per km | Perawatan per km | Tol per trip | Jasa angkut per unit | Jam awak per trip |
|---|---|---|---|---|---|---|---|---|---|---|
| apotek | 20 | 100% | 15 | 600 | 50 | 0,12 | 600 | 25.000 | 0 | 8 |
| rumah sakit dan klinik | 60 | 80% | 5 | 900 | 70 | 0,15 | 800 | 50.000 | 1.500 | 6 |
| toko obat dan e-katalog | 40 | 40% | 8 | 700 | 60 | 0,13 | 700 | 35.000 | 1.000 | 7 |

Harga BBM 10.000 per liter (diindeks inflasi).

### Pembelian dan persediaan (K-24..K-28d)
| Produk | Tunggu + siklus + pengaman dasar | Stok tambahan J/F/M | Rusak + kurang terima | Opname | Kedaluwarsa | Harga faktur J/F/M | Diskon on-faktur | Angkut masuk | Insentif/unit | Klaim rusak diterima | Umur lama × NRV | Dibiayai |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| obat keras | 7 + 7 + 5 | 0 / 4 / 0 | 0,2% + 0,1% | 0,1% | 0,2% | 50.000 / 50.000 / 51.000 | 3% | 300 | 0 | 50% | 3% × 50% | 0% |
| obat bebas | 5 + 7 + 4 | 0 / 0 / 0 | 0,3% + 0,2% | 0,2% | 0,3% | 14.000 / 14.000 / 14.000 | 2% | 150 | 150 | 50% | 4% × 50% | 0% |
| alat kesehatan | 21 + 14 + 7 | 0 / 0 / 0 | 0,4% + 0,1% | 0,2% | 0% | 120.000 / 120.000 / 120.000 | 0% | 800 | 0 | 40% | 5% × 30% | 30% |
| produk rantai dingin | 10 + 7 + 6 | 2 / 2 / 2 | 0,6% + 0,2% | 0,1% | 0,8% | 210.000 / 210.000 / 210.000 | 4% | 2.500 | 2.000 | 30% | 6% × 80% | 40% |

| Prinsipal | Capai target × tarif = rabat | Klaim ditolak | Hari tagih | Uang muka (saldo akhir) J/F/M |
|---|---|---|---|---|
| prinsipal obat | 1,02 × 1,5% = 1,53% | 5% | 60 | 0 / 0 / 0 |
| prinsipal alat kesehatan | 0,95 × 2% = 1,9% | 8% | 45 | 30.000.000 / 40.000.000 / 25.000.000 |

Saldo pembuka: obat keras 6.000 unit / Rp 292.800.000 / penyisihan 4.400.000; obat bebas 9.000 unit / Rp 125.100.000 / penyisihan 2.500.000; alat kesehatan 2.000 unit / Rp 243.000.000 / penyisihan 3.600.000; produk rantai dingin 600 unit / Rp 122.160.000 / penyisihan 5.900.000. Utang pembiayaan persediaan 250.000.000, bunga 11% setahun.

### Lapis umum
SDM: LANGSUNG 8 orang × (4.000.000 + 500.000), lembur 10%; TIDAK_LANGSUNG 3 orang × (4.200.000 + 300.000), lembur 5%; STAF_PABRIK 4 orang × (7.000.000 + 1.000.000), lembur 0%; JUAL 9 orang × (4.500.000 + 500.000), lembur 0%; UMUM 6 orang × (8.000.000 + 2.000.000), lembur 0%. THR bulan 3, bonus bulan 12 (faktor 1). BPJS Kes 4% (batas 12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10 jt). Tarif jam harian 18.000; borongan terima 250 per unit.
Beban umum dasar: sewa kantor 12 jt, telepon 2 jt, ATK 1,5 jt, profesional 10 jt, TI 4 jt; promosi 25 jt (diindeks); listing apotek 2 jt (tidak diindeks). Pool: listrik ruang pendingin 15 jt + 9.000/jam alat; air 3 jt + 1.500/jam alat; pemeliharaan alat pendingin 6 jt + 4.000/jam alat; pemeliharaan bangunan 5 jt; keamanan 7 jt; mutu 5 jt; asuransi persediaan 4 jt. Porsi variabel: SDM tidak langsung 20%, listrik 50%, air 50%, pemeliharaan alat 40%. Kapasitas normal 0,85; kapasitas ruang 600.
Aset: rak (PABRIK) 720 jt/akum 360 jt, 120 bln; ruang pendingin tambahan (PABRIK) capex 100 jt Jan + 250 jt Feb, siap Feb, 60 bln, sisa 30 jt; kendaraan lama (JUAL) 240 jt/akum 96 jt, 96 bln, sisa 48 jt, dilepas Mar 150 jt; peralatan kantor (UMUM) 36 jt/akum 18 jt, 36 bln. Sewa gudang transit 15 jt/bln di muka, 24 bln, 12%, mulai Feb. Kredit investasi 300 jt 12%, angsuran 10 jt/bln; rekening koran 100 jt 15%, plafon 1,5 M, kas minimum 300 jt. PPN 11%, porsi PPN masukan 90%; PPh 22%, koreksi 2 jt/bln, PPh 25 12 jt/bln; pajak tangguhan saldo 10/12/9 jt. DSO 30/60/40, DPO bahan 45, DPO lain 20, hari akrual 5, hari gaji 5, hari BPJS 10. Dividen Maret 80 jt.

## 3. Langkah hitung per bulan

### Januari 2027

**Penjualan (K-10..K-14).** volume = dipesan × pemenuhan stok × (1 − ditahan); kotor = volume × harga; potongan = kotor × diskon; promo = (kotor − potongan) × promo; retur = (kotor − potongan − promo) × retur.
| Produk × kanal | Volume | Kotor | Potongan | Promo | Retur | Neto |
|---|---|---|---|---|---|---|
| obat keras × apotek | 6.000 × 0,9702 = 5.821,20 | 422.037.000 | 8.440.740 | 0 | 3.308.770 | 410.287.490 |
| obat keras × rumah sakit dan klinik | 4.000 × 0,9212 = 3.684,80 | 257.936.000 | 10.317.440 | 0 | 990.474 | 246.628.086 |
| obat keras × toko obat dan e-katalog | 1.500 × 0,9604 = 1.440,60 | 103.002.900 | 5.150.145 | 0 | 1.174.233 | 96.678.522 |
| obat bebas × apotek | 9.000 × 0,9801 = 8.820,90 | 189.649.350 | 3.792.987 | 1.858.564 | 2.943.965 | 181.053.835 |
| obat bebas × rumah sakit dan klinik | 1.500 × 0,9306 = 1.395,90 | 29.313.900 | 1.172.556 | 0 | 168.848 | 27.972.496 |
| obat bebas × toko obat dan e-katalog | 7.000 × 0,9702 = 6.791,40 | 142.619.400 | 7.130.970 | 2.032.326 | 2.535.666 | 130.920.438 |
| alat kesehatan × apotek | 800 × 0,9405 = 752,40 | 145.213.200 | 2.904.264 | 0 | 1.707.707 | 140.601.229 |
| alat kesehatan × rumah sakit dan klinik | 1.200 × 0,893 = 1.071,60 | 198.246.000 | 7.929.840 | 0 | 1.522.529 | 188.793.631 |
| alat kesehatan × toko obat dan e-katalog | 600 × 0,931 = 558,60 | 105.854.700 | 5.292.735 | 0 | 1.106.182 | 99.455.783 |
| produk rantai dingin × apotek | 300 × 0,9207 = 276,21 | 88.939.620 | 1.778.792 | 0 | 1.220.252 | 85.940.576 |
| produk rantai dingin × rumah sakit dan klinik | 700 × 0,8742 = 611,94 | 191.843.190 | 7.673.728 | 0 | 1.841.695 | 182.327.768 |
| produk rantai dingin × toko obat dan e-katalog | 100 × 0,9114 = 91,14 | 28.800.240 | 1.440.012 | 0 | 355.683 | 27.004.545 |

Pendapatan bersih = 817.883.129 + 645.721.980 + 354.059.288 = **1.817.664.397**.

**Pengiriman (K-15a) dan jam awak (K-15b).**
| Kanal | Unit terkirim | Titik antar | Trip (titik / muatan) | Km | BBM | Perawatan | Tol | Jasa angkut | Biaya kirim | Saluran |
|---|---|---|---|---|---|---|---|---|---|---|
| apotek | 15.670,71 | 783,54 | 52,2357 / 26,11785 | 2.611,78 | 3.146.679 | 1.573.339 | 1.305.892 | 0 | 6.025.910 | 0 |
| rumah sakit dan klinik | 6.764,24 | 112,74 | 18,037973 / 6,012658 | 1.262,66 | 1.901.563 | 1.014.167 | 901.899 | 2.029.272 | 5.846.901 | 0 |
| toko obat dan e-katalog | 8.881,74 | 222,04 | 11,102175 / 5,07528 | 666,13 | 869.434 | 468.157 | 388.576 | 5.329.044 | 7.055.210 | 5.310.889 |

Jam awak per unit = Σ(trip × jam per trip) 603,83 ÷ 28.185,02 unit ditangani `muat dan kirim` (= bobot × unit terkirim 31.316,69) = 0,021424.

**Pembelian dan persediaan (K-24..K-28b).** target = jual bulan berikut × hari ÷ hari kalender; kebutuhan = jual − retur layak + hapus + susut + target − stok lalu; beli = kebutuhan ÷ (1 − selisih terima); biaya rata-rata = (saldo lalu + beli Rp − klaim terima − rabat − kompensasi) ÷ (stok lalu + unit layak).
| Produk | Jual | Retur (layak) | Susut / hapus | Target | Beli unit | Harga perolehan | Beli Rp | Rabat | Klaim terima | Kompensasi | Biaya rata-rata | HPP barang | Saldo akhir Rp | Penyisihan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| obat keras | 10.946,60 | 78,60 (55,02) | 6,00 / 12,00 | 6.504,39 | 11.448,31 | 48.800,00 | 558.677.733 | 8.547.769 | 1.676.033 | 0 | 48.309,14 | 525.023.959 | 314.221.335 | 4.713.320 |
| obat bebas | 17.008,20 | 278,55 (222,84) | 18,00 / 27,00 | 8.401,84 | 16.313,77 | 13.870,00 | 226.272.050 | 3.461.962 | 1.131.360 | 0 | 13.743,50 | 229.923.936 | 115.470.694 | 2.309.414 |
| alat kesehatan | 2.382,60 | 23,75 (14,25) | 4,00 / 0,00 | 3.116,83 | 3.506,72 | 120.800,00 | 423.611.707 | 8.048.622 | 2.118.059 | 0 | 119.588,78 | 282.092.444 | 372.738.315 | 5.591.075 |
| produk rantai dingin | 979,29 | 11,17 (1,12) | 0,60 / 4,80 | 764,55 | 1.157,38 | 204.100,00 | 236.221.654 | 3.876.397 | 1.889.773 | 0 | 201.710,92 | 195.280.146 | 154.218.087 | 7.402.468 |

| Prinsipal | Bagian porsi (klaim+rusak+insentif+komp) | Rabat | Terhitung | Ditolak | Piutang akhir | Uang muka |
|---|---|---|---|---|---|---|
| prinsipal obat | 9.430.709 | 14.539.666 | 23.970.374 | 1.198.519 | 44.074.559 | 0 |
| prinsipal alat kesehatan | 3.909.450 | 9.395.086 | 13.304.536 | 1.064.363 | 17.767.993 | 30.000.000 |

Pembiayaan persediaan: saldo akhir 173.508.730; bunga = 250.000.000 × 11% ÷ 12 = 2.291.667.

**Kapasitas (K-20..K-23, K-31).**
| Aktivitas | Unit ditangani | Jam alat / tersedia | Unit / kapasitas | Jam orang / tersedia | Utilisasi |
|---|---|---|---|---|---|
| terima | 32.426,19 | 248,91 / 395,20 | 32.426,19 / 43.472,00 | 495,67 / 832,00 | 0,74591 |
| simpan | 32.622,22 | 130,38 / 208,00 | 32.622,22 / 47.840,00 | 209,64 / 416,00 | 0,681903 |
| ambil dan kemas | 31.316,69 | 400,37 / 561,60 | 31.316,69 / 36.504,00 | 1.081,06 / 1.872,00 | 0,857897 |
| muat dan kirim | 28.185,02 | 229,33 / 395,20 | 28.185,02 / 35.568,00 | 603,83 / 1.664,00 | 0,792426 |
| retur | 392,06 | 0,00 / 208,00 | 392,06 / 2.080,00 | 67,35 / 208,00 | 0,323787 |

Utilisasi penentu 0,857897, ruang 0,494454; faktor serap = min(1; 0,857897 ÷ 0,85) = 1.

**SDM (K-51..K-58).**
| Kelompok | Dasar upah | Gaji | Upah harian + borongan | THR | Bonus | BPJS | Total |
|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.725.000 | 41.580.000 | 41.629.090 | 3.150.000 | 3.150.000 | 3.870.720 | 93.379.810 |
| TIDAK_LANGSUNG | 4.725.000 | 14.883.750 | 0 | 1.181.250 | 1.181.250 | 1.451.520 | 18.697.770 |
| STAF_PABRIK | 8.400.000 | 33.600.000 | 0 | 2.800.000 | 2.800.000 | 3.440.640 | 42.640.640 |
| JUAL | 5.250.000 | 47.250.000 | 0 | 3.937.500 | 3.937.500 | 4.838.400 | 59.963.400 |
| UMUM | 10.500.000 | 63.000.000 | 0 | 5.250.000 | 5.250.000 | 6.391.200 | 79.891.200 |

Upah harian = jam orang JAM 1.752,23 × 18.000 × 1,05 = 33.117.215; borongan = 32.426,19 × 250 × 1,05 = 8.511.875.

**Pool dan alokasi (K-29..K-34).**
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 18.697.770 | 3.739.554 | 14.958.216 | 14.958.216 | 0 |
| staf gudang dan toko | 42.640.640 | 0 | 42.640.640 | 42.640.640 | 0 |
| penyusutan | 6.000.000 | 0 | 6.000.000 | 6.000.000 | 0 |
| listrik | 15.060.000 | 7.530.000 | 7.530.000 | 7.530.000 | 9.117.133 |
| air dan utilitas | 3.012.000 | 1.506.000 | 1.506.000 | 1.506.000 | 1.519.522 |
| pemeliharaan alat | 6.024.000 | 2.409.600 | 3.614.400 | 3.614.400 | 4.052.059 |
| pemeliharaan bangunan | 5.020.000 | 0 | 5.020.000 | 5.020.000 | 0 |
| keamanan dan kebersihan | 7.028.000 | 0 | 7.028.000 | 7.028.000 | 0 |
| mutu dan opname | 5.020.000 | 0 | 5.020.000 | 5.020.000 | 0 |
| asuransi persediaan | 4.016.000 | 0 | 4.016.000 | 4.016.000 | 0 |

| Produk | Jam alat | Jam orang | Alokasi pool | Mengikuti kegiatan | Biaya gudang | Upah layan |
|---|---|---|---|---|---|---|
| obat keras | 369,60 | 850,57 | 38.024.899 | 5.380.708 | 43.405.607 | 32.319.237 |
| obat bebas | 424,48 | 1.158,00 | 48.306.587 | 6.179.514 | 54.486.101 | 44.000.903 |
| alat kesehatan | 136,58 | 293,86 | 16.609.496 | 1.988.277 | 18.597.774 | 11.165.905 |
| produk rantai dingin | 78,32 | 155,11 | 9.577.427 | 1.140.215 | 10.717.642 | 5.893.765 |

Beban kapasitas menganggur = 0.

**Laba rugi (K-37, K-44, K-45, K-100).**
- Beban pokok = barang 1.232.320.485 + layan 220.586.934 + menganggur 0 + rusak 5.068.634 + susut 1.136.619 + hapus 1.918.997 + NRV 3.616.277 + ditolak 2.262.882 − insentif 4.509.810 − klaim rusak 2.015.124 = **1.460.385.893**
- Beban penjualan = promosi 25.100.000 + listing 2.000.000 + SDM JUAL 59.963.400 + penyusutan JUAL 2.000.000 + CKPN 808.129 + kirim 18.928.021 + saluran 5.310.889 = **114.110.440**
- Beban umum = GA 29.618.000 + SDM UMUM 79.891.200 + penyusutan UMUM 1.000.000 + imbalan 4.000.000 + amortisasi 1.500.000 = **116.009.200**
- Lain-lain = laba lepas 0 + lain 0 − provisi 2.000.000 = -2.000.000; laba usaha **125.158.865**; penyusutan total 9.000.000; EBITDA 134.158.865
- Keuangan = KI 3.000.000 + RK 1.250.000 + sewa 0 + stok 2.291.667 − pendapatan bunga 300.000 = 6.241.667; LSP **118.917.198**
- PPh tahun berjalan = (120.917.198) × 22% = 26.601.784; beban kini 26.601.784; tangguhan 10.000.000 − 10.000.000 = 0; laba bersih **92.315.414**; OCI 0

**Pajak dan modal kerja (K-80..K-96).**
- PPN keluaran 199.943.084; PPN masukan = (beli 1.444.783.143 + non-bahan 140.825.625 + capex 100.000.000) × 11% × 90% = 166.875.268; setor 60.000.000; saldo PPN 60.000.000 → **33.067.816**
- Utang PPh 0 + 26.601.784 − 12.000.000 = **14.601.784**
- Piutang 2.772.929.822, cadangan 16.408.129; persediaan 956.648.432 − 20.016.277; piutang prinsipal 61.842.553; UM prinsipal 30.000.000; UM pemasok 12.000.000; prepaid 16.500.000 → aset modal kerja **3.813.496.400**
- Utang usaha 2.304.895.172; utang lain 99.849.911; UM pelanggan 15.000.000; akrual 14.433.341; THR 179.818.750; gaji 39.023.039; BPJS 6.449.187; bonus 16.318.750; imbalan 104.000.000; PPh 14.601.784; PPN 33.067.816; provisi 7.000.000; pembiayaan 173.508.730 → liabilitas modal kerja **3.007.966.479**

**Arus kas dan neraca (K-102, K-103).**
- Operasi = 92.315.414 + 9.000.000 + 0 − 0 − (3.813.496.400 − 3.472.060.000) + (3.007.966.479 − 2.693.750.000) − 0 = **74.095.493**
- Investasi = 0 − 100.000.000 = **-100.000.000**; pendanaan dasar = −10.000.000 − pokok sewa 0 − dividen 0 = -10.000.000
- Kas sebelum revolver 364.095.493; revolver -64.095.493 (saldo 35.904.507); pendanaan **-74.095.493**; kas akhir 400.000.000 + -100.000.000 = **300.000.000**
- Aset = kas 300.000.000 + MK 3.813.496.400 + aset tetap neto 513.000.000 + AdP 100.000.000 + ROU 0 + pajak tangguhan 10.000.000 = **4.736.496.400**
- Liabilitas = MK 3.007.966.479 + KI 290.000.000 + RK 35.904.507 + sewa 0 = **3.333.870.986**; ekuitas = 1.000.000.000 + 402.625.414 + 0 = **1.402.625.414**; selisih 0

### Februari 2027

**Penjualan (K-10..K-14).** volume = dipesan × pemenuhan stok × (1 − ditahan); kotor = volume × harga; potongan = kotor × diskon; promo = (kotor − potongan) × promo; retur = (kotor − potongan − promo) × retur.
| Produk × kanal | Volume | Kotor | Potongan | Promo | Retur | Neto |
|---|---|---|---|---|---|---|
| obat keras × apotek | 5.800 × 0,9702 = 5.627,16 | 407.969.100 | 8.159.382 | 0 | 3.198.478 | 396.611.240 |
| obat keras × rumah sakit dan klinik | 3.900 × 0,9212 = 3.592,68 | 251.487.600 | 10.059.504 | 0 | 965.712 | 240.462.384 |
| obat keras × toko obat dan e-katalog | 1.450 × 0,9604 = 1.392,58 | 99.569.470 | 4.978.474 | 0 | 1.135.092 | 93.455.905 |
| obat bebas × apotek | 8.600 × 0,9801 = 8.428,86 | 181.220.490 | 3.624.410 | 1.775.961 | 2.813.122 | 173.006.997 |
| obat bebas × rumah sakit dan klinik | 1.450 × 0,9306 = 1.349,37 | 28.336.770 | 1.133.471 | 0 | 163.220 | 27.040.079 |
| obat bebas × toko obat dan e-katalog | 6.700 × 0,9702 = 6.500,34 | 136.507.140 | 6.825.357 | 1.945.227 | 2.426.995 | 125.309.562 |
| alat kesehatan × apotek | 780 × 0,9405 = 733,59 | 141.582.870 | 2.831.657 | 0 | 1.665.015 | 137.086.198 |
| alat kesehatan × rumah sakit dan klinik | 1.150 × 0,893 = 1.026,95 | 189.985.750 | 7.599.430 | 0 | 1.459.091 | 180.927.229 |
| alat kesehatan × toko obat dan e-katalog | 580 × 0,931 = 539,98 | 102.326.210 | 5.116.310 | 0 | 1.069.309 | 96.140.591 |
| produk rantai dingin × apotek | 290 × 0,9207 = 267,00 | 85.974.966 | 1.719.499 | 0 | 1.179.577 | 83.075.890 |
| produk rantai dingin × rumah sakit dan klinik | 680 × 0,8742 = 594,46 | 186.361.956 | 7.454.478 | 0 | 1.789.075 | 177.118.403 |
| produk rantai dingin × toko obat dan e-katalog | 95 × 0,9114 = 86,58 | 27.360.228 | 1.368.011 | 0 | 337.899 | 25.654.318 |

Pendapatan bersih = 789.780.326 + 625.548.095 + 340.560.375 = **1.755.888.796**.

**Pengiriman (K-15a) dan jam awak (K-15b).**
| Kanal | Unit terkirim | Titik antar | Trip (titik / muatan) | Km | BBM | Perawatan | Tol | Jasa angkut | Biaya kirim | Saluran |
|---|---|---|---|---|---|---|---|---|---|---|
| apotek | 15.056,61 | 752,83 | 50,18871 / 25,094355 | 2.509,44 | 3.041.508 | 1.520.754 | 1.254.718 | 0 | 5.816.980 | 0 |
| rumah sakit dan klinik | 6.563,46 | 109,39 | 17,502549 / 5,834183 | 1.225,18 | 1.856.189 | 989.968 | 875.127 | 1.969.037 | 5.690.321 | 0 |
| toko obat dan e-katalog | 8.519,48 | 212,99 | 10,649354 / 4,868276 | 638,96 | 838.976 | 451.756 | 372.727 | 5.111.690 | 6.775.150 | 5.108.406 |

Jam awak per unit = Σ(trip × jam per trip) 581,07 ÷ 27.125,60 unit ditangani `muat dan kirim` (= bobot × unit terkirim 30.139,55) = 0,021421.

**Pembelian dan persediaan (K-24..K-28b).** target = jual bulan berikut × hari ÷ hari kalender; kebutuhan = jual − retur layak + hapus + susut + target − stok lalu; beli = kebutuhan ÷ (1 − selisih terima); biaya rata-rata = (saldo lalu + beli Rp − klaim terima − rabat − kompensasi) ÷ (stok lalu + unit layak).
| Produk | Jual | Retur (layak) | Susut / hapus | Target | Beli unit | Harga perolehan | Beli Rp | Rabat | Klaim terima | Kompensasi | Biaya rata-rata | HPP barang | Saldo akhir Rp | Penyisihan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| obat keras | 10.612,42 | 76,10 (53,27) | 6,50 / 13,01 | 7.034,09 | 11.141,79 | 48.800,00 | 543.719.489 | 8.318.908 | 1.631.158 | 0 | 48.146,40 | 507.285.966 | 338.666.136 | 5.079.992 |
| obat bebas | 16.278,57 | 266,46 (213,17) | 16,80 / 25,21 | 7.552,29 | 15.334,52 | 13.870,00 | 212.689.840 | 3.254.155 | 1.063.449 | 2.520.553 | 13.581,00 | 217.460.461 | 102.567.618 | 2.051.352 |
| alat kesehatan | 2.300,52 | 22,96 (13,78) | 6,23 / 0,00 | 2.845,72 | 2.032,03 | 120.800,00 | 245.469.247 | 4.663.916 | 1.227.346 | 0 | 119.157,74 | 271.389.083 | 339.090.157 | 5.086.352 |
| produk rantai dingin | 948,04 | 10,81 (1,08) | 0,76 / 6,12 | 699,49 | 895,95 | 204.100,00 | 182.863.928 | 3.000.797 | 1.462.911 | 0 | 201.180,23 | 188.552.911 | 140.724.131 | 6.754.758 |

| Prinsipal | Bagian porsi (klaim+rusak+insentif+komp) | Rabat | Terhitung | Ditolak | Piutang akhir | Uang muka |
|---|---|---|---|---|---|---|
| prinsipal obat | 11.330.672 | 13.531.535 | 24.862.207 | 1.243.110 | 50.612.351 | 0 |
| prinsipal alat kesehatan | 2.848.879 | 5.706.240 | 8.555.119 | 684.410 | 12.649.355 | 40.000.000 |

Pembiayaan persediaan: saldo akhir 158.016.699; bunga = 173.508.730 × 11% ÷ 12 = 1.590.497.

**Kapasitas (K-20..K-23, K-31).**
| Aktivitas | Unit ditangani | Jam alat / tersedia | Unit / kapasitas | Jam orang / tersedia | Utilisasi |
|---|---|---|---|---|---|
| terima | 29.404,30 | 218,97 / 364,80 | 29.404,30 / 40.128,00 | 433,30 / 768,00 | 0,732763 |
| simpan | 29.592,46 | 114,20 / 192,00 | 29.592,46 / 44.160,00 | 182,88 / 384,00 | 0,670119 |
| ambil dan kemas | 30.139,55 | 385,81 / 518,40 | 30.139,55 / 33.696,00 | 1.041,18 / 1.728,00 | 0,894455 |
| muat dan kirim | 27.125,60 | 220,87 / 364,80 | 27.125,60 / 32.832,00 | 581,07 / 1.536,00 | 0,826194 |
| retur | 376,33 | 0,00 / 192,00 | 376,33 / 1.920,00 | 64,71 / 192,00 | 0,337041 |

Utilisasi penentu 0,894455, ruang 0,467796; faktor serap = min(1; 0,894455 ÷ 0,85) = 1.

**SDM (K-51..K-58).**
| Kelompok | Dasar upah | Gaji | Upah harian + borongan | THR | Bonus | BPJS | Total |
|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.725.000 | 41.580.000 | 39.602.232 | 3.150.000 | 3.150.000 | 3.870.720 | 91.352.952 |
| TIDAK_LANGSUNG | 4.725.000 | 14.883.750 | 0 | 1.181.250 | 1.181.250 | 1.451.520 | 18.697.770 |
| STAF_PABRIK | 8.400.000 | 33.600.000 | 0 | 2.800.000 | 2.800.000 | 3.440.640 | 42.640.640 |
| JUAL | 5.250.000 | 47.250.000 | 0 | 3.937.500 | 3.937.500 | 4.838.400 | 59.963.400 |
| UMUM | 10.500.000 | 63.000.000 | 0 | 5.250.000 | 5.250.000 | 6.391.200 | 79.891.200 |

Upah harian = jam orang JAM 1.686,96 × 18.000 × 1,05 = 31.883.603; borongan = 29.404,30 × 250 × 1,05 = 7.718.628.

**Pool dan alokasi (K-29..K-34).**
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 18.697.770 | 3.739.554 | 14.958.216 | 14.958.216 | 0 |
| staf gudang dan toko | 42.640.640 | 0 | 42.640.640 | 42.640.640 | 0 |
| penyusutan | 24.743.222 | 0 | 24.743.222 | 24.743.222 | 0 |
| listrik | 15.150.360 | 7.575.180 | 7.575.180 | 7.575.180 | 8.543.450 |
| air dan utilitas | 3.030.072 | 1.515.036 | 1.515.036 | 1.515.036 | 1.423.908 |
| pemeliharaan alat | 6.060.144 | 2.424.058 | 3.636.086 | 3.636.086 | 3.797.089 |
| pemeliharaan bangunan | 5.050.120 | 0 | 5.050.120 | 5.050.120 | 0 |
| keamanan dan kebersihan | 7.070.168 | 0 | 7.070.168 | 7.070.168 | 0 |
| mutu dan opname | 5.050.120 | 0 | 5.050.120 | 5.050.120 | 0 |
| asuransi persediaan | 4.040.096 | 0 | 4.040.096 | 4.040.096 | 0 |

| Produk | Jam alat | Jam orang | Alokasi pool | Mengikuti kegiatan | Biaya gudang | Upah layan |
|---|---|---|---|---|---|---|
| obat keras | 358,84 | 825,46 | 46.504.466 | 5.255.293 | 51.759.759 | 32.741.461 |
| obat bebas | 403,75 | 1.103,52 | 57.200.135 | 5.913.075 | 63.113.210 | 43.770.522 |
| alat kesehatan | 107,50 | 236,35 | 17.131.109 | 1.574.396 | 18.705.505 | 9.374.853 |
| produk rantai dingin | 69,76 | 137,81 | 10.697.002 | 1.021.683 | 11.718.685 | 5.466.116 |

Beban kapasitas menganggur = 0.

**Laba rugi (K-37, K-44, K-45, K-100).**
- Beban pokok = barang 1.184.688.421 + layan 236.650.110 + menganggur 0 + rusak 4.874.163 + susut 1.437.976 + hapus 2.199.141 + NRV -1.043.822 + ditolak 1.927.520 − insentif 4.337.870 − klaim rusak 1.936.264 = **1.424.459.375**
- Beban penjualan = promosi 25.250.600 + listing 2.000.000 + SDM JUAL 59.963.400 + penyusutan JUAL 2.000.000 + CKPN 1.171.136 + kirim 18.282.451 + saluran 5.108.406 = **113.775.993**
- Beban umum = GA 29.795.708 + SDM UMUM 79.891.200 + penyusutan UMUM 1.000.000 + imbalan 4.000.000 + amortisasi 1.500.000 = **116.186.908**
- Lain-lain = laba lepas 0 + lain 1.000.000 − provisi 2.000.000 = -1.000.000; laba usaha **100.466.520**; penyusutan total 27.743.222; EBITDA 128.209.741
- Keuangan = KI 2.900.000 + RK 448.806 + sewa 0 + stok 1.590.497 − pendapatan bunga 300.000 = 4.639.303; LSP **95.827.217**
- PPh tahun berjalan = (218.744.415) × 22% = 48.123.771; beban kini 21.521.988; tangguhan 10.000.000 − 12.000.000 = -2.000.000; laba bersih **76.305.229**; OCI 0

**Pajak dan modal kerja (K-80..K-96).**
- PPN keluaran 193.147.768; PPN masukan = (beli 1.184.742.504 + non-bahan 139.652.691 + capex 250.000.000) × 11% × 90% = 155.865.124; setor 33.067.816; saldo PPN 33.067.816 → **37.282.643**
- Utang PPh 14.601.784 + 21.521.988 − 12.000.000 = **24.123.771**
- Piutang 2.967.216.737, cadangan 17.579.266; persediaan 921.048.042 − 18.972.455; piutang prinsipal 63.261.706; UM prinsipal 40.000.000; UM pemasok 12.000.000; prepaid 15.000.000 → aset modal kerja **3.981.974.765**
- Utang usaha 2.092.551.448; utang lain 109.627.363; UM pelanggan 20.000.000; akrual 15.894.863; THR 196.137.500; gaji 42.842.140; BPJS 7.140.171; bonus 32.637.500; imbalan 102.000.000; PPh 24.123.771; PPN 37.282.643; provisi 9.000.000; pembiayaan 158.016.699 → liabilitas modal kerja **2.847.254.099**

**Arus kas dan neraca (K-102, K-103).**
- Operasi = 76.305.229 + 27.743.222 + -2.000.000 − 0 − (3.981.974.765 − 3.813.496.400) + (2.847.254.099 − 3.007.966.479) − 0 = **-227.142.294**
- Investasi = 0 − 250.000.000 = **-250.000.000**; pendanaan dasar = −10.000.000 − pokok sewa 15.000.000 − dividen 0 = -25.000.000
- Kas sebelum revolver -202.142.294; revolver 502.142.294 (saldo 538.046.801); pendanaan **477.142.294**; kas akhir 300.000.000 + 0 = **300.000.000**
- Aset = kas 300.000.000 + MK 3.981.974.765 + aset tetap neto 848.666.667 + AdP 0 + ROU 308.427.429 + pajak tangguhan 12.000.000 = **5.451.068.860**
- Liabilitas = MK 2.847.254.099 + KI 280.000.000 + RK 538.046.801 + sewa 306.837.317 = **3.972.138.217**; ekuitas = 1.000.000.000 + 478.930.643 + 0 = **1.478.930.643**; selisih 0

### Maret 2027

**Penjualan (K-10..K-14).** volume = dipesan × pemenuhan stok × (1 − ditahan); kotor = volume × harga; potongan = kotor × diskon; promo = (kotor − potongan) × promo; retur = (kotor − potongan − promo) × retur.
| Produk × kanal | Volume | Kotor | Potongan | Promo | Retur | Neto |
|---|---|---|---|---|---|---|
| obat keras × apotek | 4.600 × 0,9702 = 4.462,92 | 330.256.080 | 6.605.122 | 0 | 2.589.208 | 321.061.751 |
| obat keras × rumah sakit dan klinik | 3.200 × 0,9212 = 2.947,84 | 206.348.800 | 8.253.952 | 0 | 792.379 | 197.302.469 |
| obat keras × toko obat dan e-katalog | 1.200 × 0,9604 = 1.152,48 | 82.402.320 | 4.120.116 | 0 | 939.386 | 77.342.818 |
| obat bebas × apotek | 7.000 × 0,9801 = 6.860,70 | 147.505.050 | 2.950.101 | 1.445.549 | 2.289.750 | 140.819.649 |
| obat bebas × rumah sakit dan klinik | 1.200 × 0,9306 = 1.116,72 | 23.451.120 | 938.045 | 0 | 135.078 | 22.377.997 |
| obat bebas × toko obat dan e-katalog | 5.400 × 0,9702 = 5.239,08 | 110.020.680 | 5.501.034 | 1.567.795 | 1.956.085 | 100.995.766 |
| alat kesehatan × apotek | 640 × 0,9405 = 601,92 | 116.170.560 | 2.323.411 | 0 | 1.366.166 | 112.480.983 |
| alat kesehatan × rumah sakit dan klinik | 950 × 0,893 = 848,35 | 156.944.750 | 6.277.790 | 0 | 1.205.336 | 149.461.624 |
| alat kesehatan × toko obat dan e-katalog | 480 × 0,931 = 446,88 | 84.683.760 | 4.234.188 | 0 | 884.945 | 79.564.627 |
| produk rantai dingin × apotek | 240 × 0,9207 = 220,97 | 71.151.696 | 1.423.034 | 0 | 976.201 | 68.752.461 |
| produk rantai dingin × rumah sakit dan klinik | 560 × 0,8742 = 489,55 | 153.474.552 | 6.138.982 | 0 | 1.473.356 | 145.862.214 |
| produk rantai dingin × toko obat dan e-katalog | 80 × 0,9114 = 72,91 | 23.040.192 | 1.152.010 | 0 | 284.546 | 21.603.636 |

Pendapatan bersih = 643.114.844 + 515.004.304 + 279.506.846 = **1.437.625.994**.

**Pengiriman (K-15a) dan jam awak (K-15b).**
| Kanal | Unit terkirim | Titik antar | Trip (titik / muatan) | Km | BBM | Perawatan | Tol | Jasa angkut | Biaya kirim | Saluran |
|---|---|---|---|---|---|---|---|---|---|---|
| apotek | 12.146,51 | 607,33 | 40,48836 / 20,24418 | 2.024,42 | 2.465.921 | 1.232.961 | 1.012.209 | 0 | 4.711.091 | 0 |
| rumah sakit dan klinik | 5.402,46 | 90,04 | 14,406565 / 4,802188 | 1.008,46 | 1.535.492 | 818.929 | 720.328 | 1.620.739 | 4.695.488 | 0 |
| toko obat dan e-katalog | 6.911,35 | 172,78 | 8,63919 / 3,949344 | 518,35 | 684.015 | 368.316 | 302.372 | 4.146.811 | 5.501.513 | 4.192.603 |

Jam awak per unit = Σ(trip × jam per trip) 470,82 ÷ 22.014,29 unit ditangani `muat dan kirim` (= bobot × unit terkirim 24.460,32) = 0,021387.

**Pembelian dan persediaan (K-24..K-28b).** target = jual bulan berikut × hari ÷ hari kalender; kebutuhan = jual − retur layak + hapus + susut + target − stok lalu; beli = kebutuhan ÷ (1 − selisih terima); biaya rata-rata = (saldo lalu + beli Rp − klaim terima − rabat − kompensasi) ÷ (stok lalu + unit layak).
| Produk | Jual | Retur (layak) | Susut / hapus | Target | Beli unit | Harga perolehan | Beli Rp | Rabat | Klaim terima | Kompensasi | Biaya rata-rata | HPP barang | Saldo akhir Rp | Penyisihan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| obat keras | 8.563,24 | 61,32 (42,93) | 7,03 / 14,07 | 5.248,44 | 6.776,09 | 49.770,00 | 337.246.040 | 5.159.864 | 1.011.738 | 0 | 48.567,64 | 412.917.960 | 254.904.211 | 3.823.563 |
| obat bebas | 13.216,50 | 216,01 (172,81) | 15,10 / 22,66 | 6.821,42 | 12.412,65 | 13.870,00 | 172.163.415 | 2.634.100 | 860.817 | 0 | 13.627,99 | 177.170.498 | 92.962.238 | 1.859.245 |
| alat kesehatan | 1.897,15 | 18,93 (11,36) | 5,69 / 0,00 | 2.570,33 | 1.624,21 | 120.800,00 | 196.205.108 | 3.727.897 | 981.026 | 0 | 118.917,06 | 223.352.940 | 305.656.364 | 4.584.845 |
| produk rantai dingin | 783,43 | 8,94 (0,89) | 0,70 / 5,60 | 631,80 | 726,96 | 204.100,00 | 148.371.829 | 2.434.782 | 1.186.975 | 0 | 200.948,49 | 155.633.614 | 126.959.255 | 6.094.044 |

| Prinsipal | Bagian porsi (klaim+rusak+insentif+komp) | Rabat | Terhitung | Ditolak | Piutang akhir | Uang muka |
|---|---|---|---|---|---|---|
| prinsipal obat | 6.863.277 | 9.383.027 | 16.246.304 | 812.315 | 29.872.236 | 0 |
| prinsipal alat kesehatan | 2.312.733 | 4.573.616 | 6.886.349 | 550.908 | 9.196.608 | 25.000.000 |

Pembiayaan persediaan: saldo akhir 142.480.611; bunga = 158.016.699 × 11% ÷ 12 = 1.448.486.

**Kapasitas (K-20..K-23, K-31).**
| Aktivitas | Unit ditangani | Jam alat / tersedia | Unit / kapasitas | Jam orang / tersedia | Utilisasi |
|---|---|---|---|---|---|
| terima | 21.539,91 | 159,08 / 395,20 | 21.539,91 / 43.472,00 | 316,64 / 832,00 | 0,495489 |
| simpan | 21.692,51 | 83,37 / 208,00 | 21.692,51 / 47.840,00 | 134,41 / 416,00 | 0,453439 |
| ambil dan kemas | 24.460,32 | 313,50 / 561,60 | 24.460,32 / 36.504,00 | 845,91 / 1.872,00 | 0,670072 |
| muat dan kirim | 22.014,29 | 179,51 / 395,20 | 22.014,29 / 35.568,00 | 470,82 / 1.664,00 | 0,618935 |
| retur | 305,20 | 0,00 / 208,00 | 305,20 / 2.080,00 | 52,53 / 208,00 | 0,25253 |

Utilisasi penentu 0,670072, ruang 0,40411; faktor serap = min(1; 0,670072 ÷ 0,85) = 0,78832.

**SDM (K-51..K-58).**
| Kelompok | Dasar upah | Gaji | Upah harian + borongan | THR | Bonus | BPJS | Total |
|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.725.000 | 41.580.000 | 31.533.109 | 3.150.000 | 3.150.000 | 3.870.720 | 83.283.829 |
| TIDAK_LANGSUNG | 4.725.000 | 14.883.750 | 0 | 1.181.250 | 1.181.250 | 1.451.520 | 18.697.770 |
| STAF_PABRIK | 8.400.000 | 33.600.000 | 0 | 2.800.000 | 2.800.000 | 3.440.640 | 42.640.640 |
| JUAL | 5.250.000 | 47.250.000 | 0 | 3.937.500 | 3.937.500 | 4.838.400 | 59.963.400 |
| UMUM | 10.500.000 | 63.000.000 | 0 | 5.250.000 | 5.250.000 | 6.391.200 | 79.891.200 |

Upah harian = jam orang JAM 1.369,25 × 18.000 × 1,05 = 25.878.883; borongan = 21.539,91 × 250 × 1,05 = 5.654.226.

**Pool dan alokasi (K-29..K-34).**
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 18.697.770 | 3.739.554 | 14.958.216 | 11.791.867 | 0 |
| staf gudang dan toko | 42.640.640 | 0 | 42.640.640 | 33.614.488 | 0 |
| penyusutan | 24.743.222 | 0 | 24.743.222 | 19.505.587 | 0 |
| listrik | 15.226.112 | 7.613.056 | 7.613.056 | 6.001.528 | 6.718.865 |
| air dan utilitas | 3.045.222 | 1.522.611 | 1.522.611 | 1.200.306 | 1.119.811 |
| pemeliharaan alat | 6.090.445 | 2.436.178 | 3.654.267 | 2.880.733 | 2.986.162 |
| pemeliharaan bangunan | 5.075.371 | 0 | 5.075.371 | 4.001.018 | 0 |
| keamanan dan kebersihan | 7.105.519 | 0 | 7.105.519 | 5.601.426 | 0 |
| mutu dan opname | 5.075.371 | 0 | 5.075.371 | 4.001.018 | 0 |
| asuransi persediaan | 4.060.296 | 0 | 4.060.296 | 3.200.815 | 0 |

| Produk | Jam alat | Jam orang | Alokasi pool | Mengikuti kegiatan | Biaya gudang | Upah layan |
|---|---|---|---|---|---|---|
| obat keras | 262,98 | 619,29 | 36.039.105 | 3.870.638 | 39.909.743 | 28.334.114 |
| obat bebas | 327,47 | 894,85 | 47.849.235 | 4.819.844 | 52.669.079 | 40.941.706 |
| alat kesehatan | 87,72 | 193,05 | 14.272.907 | 1.291.185 | 15.564.092 | 8.832.468 |
| produk rantai dingin | 57,29 | 113,12 | 8.948.938 | 843.171 | 9.792.109 | 5.175.541 |

Beban kapasitas menganggur = 24.649.781.

**Laba rugi (K-37, K-44, K-45, K-100).**
- Beban pokok = barang 969.075.012 + layan 201.218.853 + menganggur 24.649.781 + rusak 3.998.786 + susut 1.364.847 + hapus 2.116.522 + NRV -2.610.757 + ditolak 1.363.223 − insentif 3.549.339 − klaim rusak 1.586.115 = **1.196.040.813**
- Beban penjualan = promosi 25.376.853 + listing 2.000.000 + SDM JUAL 59.963.400 + penyusutan JUAL 0 + CKPN -4.513.350 + kirim 14.908.091 + saluran 4.192.603 = **101.927.597**
- Beban umum = GA 29.944.687 + SDM UMUM 79.891.200 + penyusutan UMUM 1.000.000 + imbalan 4.000.000 + amortisasi 1.500.000 = **116.335.887**
- Lain-lain = laba lepas 10.000.000 + lain 0 − provisi 2.000.000 = 8.000.000; laba usaha **31.321.697**; penyusutan total 25.743.222; EBITDA 57.064.919
- Keuangan = KI 2.800.000 + RK 6.725.585 + sewa 3.068.373 + stok 1.448.486 − pendapatan bunga 300.000 = 13.742.445; LSP **17.579.253**
- PPh tahun berjalan = (238.323.667) × 22% = 52.431.207; beban kini 4.307.436; tangguhan 12.000.000 − 9.000.000 = 3.000.000; laba bersih **10.271.817**; OCI -6.000.000

**Pajak dan modal kerja (K-80..K-96).**
- PPN keluaran 158.138.859; PPN masukan = (beli 853.986.393 + non-bahan 132.925.408 + capex 0) × 11% × 90% = 97.704.268; setor 37.282.643; saldo PPN 37.282.643 → **60.434.591**
- Utang PPh 24.123.771 + 4.307.436 − 12.000.000 = **16.431.207**
- Piutang 2.197.584.352, cadangan 13.065.916; persediaan 780.482.069 − 16.361.698; piutang prinsipal 39.068.844; UM prinsipal 25.000.000; UM pemasok 8.000.000; prepaid 13.500.000 → aset modal kerja **3.034.207.652**
- Utang usaha 1.362.383.776; utang lain 94.248.402; UM pelanggan 10.000.000; akrual 13.943.203; THR 0; gaji 37.394.655; BPJS 6.449.187; bonus 48.956.250; imbalan 112.000.000; PPh 16.431.207; PPN 60.434.591; provisi 8.000.000; pembiayaan 142.480.611 → liabilitas modal kerja **1.912.721.882**

**Arus kas dan neraca (K-102, K-103).**
- Operasi = 10.271.817 + 25.743.222 + 3.000.000 − 10.000.000 − (3.034.207.652 − 3.981.974.765) + (1.912.721.882 − 2.847.254.099) − 6.000.000 = **36.249.935**
- Investasi = 150.000.000 − 0 = **150.000.000**; pendanaan dasar = −10.000.000 − pokok sewa 11.931.627 − dividen 80.000.000 = -101.931.627
- Kas sebelum revolver 384.318.308; revolver -84.318.308 (saldo 453.728.493); pendanaan **-186.249.935**; kas akhir 300.000.000 + 0 = **300.000.000**
- Aset = kas 300.000.000 + MK 3.034.207.652 + aset tetap neto 696.333.333 + AdP 0 + ROU 295.017.541 + pajak tangguhan 9.000.000 = **4.334.558.526**
- Liabilitas = MK 1.912.721.882 + KI 270.000.000 + RK 453.728.493 + sewa 294.905.690 = **2.931.356.065**; ekuitas = 1.000.000.000 + 409.202.461 + -6.000.000 = **1.403.202.461**; selisih 0

## 4. Pemeriksaan sendiri

90 identitas (neraca seimbang, kas langsung = kas tidak langsung, mutasi unit dan Rp persediaan, target stok, rabat dan klaim, pool habis teralokasi + menganggur, upah layan, jam orang `muat dan kirim` = jam awak semua trip, kas = kas minimum) semuanya nol dalam pecahan penuh. Neraca saldo akhir dari baris AKUN berjumlah nol tiap bulan.
