# KUNCI OPS-27: distributor barang dagang tiga kanal (REKAAN)

Semua angka REKAAN. Dihitung tangan (skrip aritmetika penyusun kunci, pecahan penuh) dari `KEBIJAKAN.md` OPS-27 dan `masukan/` apa adanya, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis: `kunci.csv` ke rupiah, `kunci_rinci.csv` enam desimal. Koma = desimal, titik = pemisah ribuan. Skrip: `/home/claude/skenario_ops27/kunci/hitung.py`, `tulis.py`, `kunci_md.py`.

## 1. Cerita bisnis

Sebuah distributor rekaan membeli empat kelompok barang (barang cepat laku, menengah, lambat, dan proyek; satuan pak) dari dua prinsipal (utama dan pendukung), menyimpannya di satu gudang, lalu mengambil, mengemas, dan mengirimnya ke tiga kanal: toko dan pengecer (armada sendiri penuh), proyek dan kontraktor (80% armada sendiri), dan grosir (50% armada sendiri, berkomisi 1%). Sebagian pesanan tertahan karena batas kredit pelanggan dan hilang. Prinsipal memberi rabat atas pencapaian target, insentif per pak terjual, kompensasi turun harga (barang menengah, Februari), dan menerima klaim barang kurang atau rusak; sebagian klaim ditolak. Barang lambat dan barang proyek dibiayai sebagian oleh fasilitas pembiayaan persediaan.

Januari gudang sudah di atas kapasitas normal (faktor serap 1); Februari perusahaan menambah hari stok barang cepat laku (stok tambahan 5 hari) sehingga pembelian naik dan utilisasi gudang tetap di atas normal (faktor serap 1); Maret permintaan turun dan muncul beban kapasitas menganggur. Rak tambahan gudang dibelanjakan Januari dan Februari, siap Februari; gudang transit disewa mulai Februari; kendaraan operasional lama dilepas Maret; THR dan dividen dibayar Maret; rekening koran menjaga kas minimum 300 juta.

## 2. Angka masukan dalam bahasa biasa

| Bulan | Hari kalender | Libur | Hari kerja | Inflasi | Indeks inflasi | Kenaikan upah | Indeks upah |
|---|---|---|---|---|---|---|---|
| Januari | 31 | 5 | 26 | 0,4% | 1,004 | 5% | 1,05 |
| Februari | 28 | 4 | 24 | 0,6% | 1,010024 | 0% | 1,05 |
| Maret | 31 | 5 | 26 | 0,5% | 1,01507412 | 0% | 1,05 |

Input skenario L1.17, valuta asing, blok K-17 (jasa, garansi, transfer internal, biaya proses), pengiriman dan komisi lapis umum: kosong (nol).

### Penjualan (K-10..K-14)
| Produk | Kanal | Dipesan Jan / Feb / Mar | Pemenuhan stok | Ditahan kredit | Harga daftar | Diskon | Promo | Retur (3 alasan) |
|---|---|---|---|---|---|---|---|---|
| barang cepat laku | toko dan pengecer | 12.000 / 11.400 / 9.540 | 98% | 1% | 29.500 / 29.500 / 30.500 | 2% | 1% | 1,5% |
| barang cepat laku | proyek dan kontraktor | 1.000 / 950 / 848 | 98% | 5% | 28.500 | 5% | 0% | 1% |
| barang cepat laku | grosir | 8.000 / 7.600 / 6.572 | 98% | 2% | 27.500 | 7% | 0% | 2,3% |
| barang menengah | toko dan pengecer | 5.000 / 4.800 / 4.134 | 96% | 1% | 68.000 | 2% | 0% | 1,3% |
| barang menengah | proyek dan kontraktor | 1.500 / 1.450 / 1.219 | 96% | 5% | 66.000 | 5% | 0% | 0,8% |
| barang menengah | grosir | 3.000 / 2.850 / 2.438 | 96% | 2% | 64.000 | 7% | 1,5% | 1,9% |
| barang lambat | toko dan pengecer | 1.200 / 1.150 / 1.007 | 92% | 1% | 138.000 | 2% | 0% | 1,1% |
| barang lambat | proyek dan kontraktor | 300 / 280 / 254 | 92% | 5% | 132.000 | 5% | 0% | 0,6% |
| barang lambat | grosir | 600 / 570 / 488 | 92% | 2% | 128.000 | 7% | 0% | 2,4% |
| barang proyek | toko dan pengecer | 200 / 190 / 170 | 95% | 1% | 228.000 | 2% | 0% | 1,7% |
| barang proyek | proyek dan kontraktor | 2.500 / 2.400 / 2.014 | 95% | 5% | 218.000 | 5% | 0% | 1,2% |
| barang proyek | grosir | 300 / 285 / 244 | 95% | 2% | 212.000 | 7% | 0% | 1,5% |

Porsi retur layak jual kembali: barang cepat laku 70%, barang menengah 60%, barang lambat 50%, barang proyek 60%.

### Pengiriman (K-15a, K-15b)
| Kanal | Pesanan Jan / Feb / Mar | Porsi armada sendiri | Titik per rute | Km per rute | Liter per km | Perawatan per km | Tol per trip | Kapasitas kg | Tarif angkut per kg | Jam awak per trip |
|---|---|---|---|---|---|---|---|---|---|---|
| toko dan pengecer | 3.000 / 2.850 / 2.440 | 100% | 20 | 60 | 0,12 | 700 | 30.000 | 2.000 | 0 | 8 |
| proyek dan kontraktor | 150 / 145 / 127 | 80% | 4 | 90 | 0,2 | 1.000 | 80.000 | 4.000 | 400 | 6 |
| grosir | 400 / 380 / 330 | 50% | 6 | 50 | 0,2 | 900 | 40.000 | 4.000 | 350 | 5 |

Harga BBM Rp 10.000 per liter (harga Desember 2026, diindeks inflasi). Berat per pak: barang cepat laku 5 kg, barang menengah 10 kg, barang lambat 15 kg, barang proyek 40 kg.

### Gudang (K-20..K-23, K-29..K-31)
| Aktivitas | Basis upah | Shift | Jam/shift | Lini | Henti | Unit/jam/lini | Orang/lini | Bobot masuk | Bobot keluar | Bobot retur |
|---|---|---|---|---|---|---|---|---|---|---|
| terima | BORONG | 1 | 8 | 2 | 5% | 120 | 2 | 1 | 0 | 0 |
| simpan | BULANAN | 1 | 8 | 1 | 0% | 250 | 2 | 1 | 0 | 0,5 |
| ambil dan kemas | JAM | 1 | 8 | 3 | 10% | 75 | 3 | 0 | 1 | 0 |
| muat dan kirim | JAM | 1 | 8 | 2 | 5% | 100 | 4 | 0 | 0,9 | 0 |
| retur | JAM | 1 | 8 | 1 | 0% | 10 | 1 | 0 | 0 | 1 |

Tarif borongan `terima` Rp 250 per unit ditangani, tarif jam harian Rp 18.000 (keduanya diindeks upah). Kapasitas ruang 900, kapasitas normal 85%. Pool dasar (harga Des 2026): listrik 12 jt, air 3 jt, pemeliharaan alat 5 jt, pemeliharaan bangunan 5 jt, keamanan 7 jt, mutu 3 jt, asuransi persediaan 3,5 jt; tarif per jam alat: listrik 8.000, air 1.500, pemeliharaan alat 5.000. Porsi variabel: SDM tidak langsung 20%, listrik 60%, air 50%, pemeliharaan alat 40%.

### Pembelian dan prinsipal (K-24..K-28d)
| Produk | Stok awal | Saldo awal Rp | Hari tunggu+siklus+pengaman Jan/Feb/Mar | Selisih terima | Opname | Hapus | Harga beli Jan/Feb/Mar | Ongkos masuk | Porsi utama/pendukung | Insentif/pak | Klaim rusak diterima | Umur lama × NRV | Dibiayai |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| barang cepat laku | 13.000 | 243.100.000 | 19 / 24 / 19 | 0,8% | 0,2% | 0% | 18.500 / 18.500 / 18.900 | 300 | 100% / 0% | 200 | 50% | 2% × 30% | 0% |
| barang menengah | 6.500 | 293.150.000 | 22 / 22 / 22 | 0,6% | 0,2% | 0% | 44.500 / 44.500 / 44.500 | 600 | 70% / 30% | 500 | 50% | 5% × 30% | 0% |
| barang lambat | 2.500 | 207.500.000 | 35 / 35 / 35 | 0,8% | 0,3% | 0,5% | 82.000 / 82.000 / 82.000 | 1.000 | 0% / 100% | 0 | 30% | 20% × 40% | 30% |
| barang proyek | 3.800 | 558.600.000 | 44 / 44 / 44 | 0,4% | 0,1% | 0% | 145.000 / 147.000 / 147.000 | 2.000 | 50% / 50% | 0 | 40% | 10% × 30% | 50% |

Persen rabat: prinsipal utama 1,05 × 2% = 2,1%; prinsipal pendukung 0,9 × 1,5% = 1,35%. Klaim ditolak: utama 5%, pendukung 10%; hari tagih 45 dan 30. Uang muka prinsipal utama 40 / 50 / 30 jt. Bunga pembiayaan 11% setahun. Kompensasi turun harga barang menengah Februari Rp 1.000 per pak stok awal bulan.

Lapis umum (SDM, aset, sewa, prepaid, provisi, pendanaan, pajak, modal kerja) memakai isian `masukan/isian.csv` apa adanya; angka-angkanya muncul di langkah hitung di bawah.

## 3. Langkah hitung engine per bulan

### Januari (2027-01)

**K-10..K-14 penjualan per produk × kanal**

| Produk | Kanal | Volume jual = dipesan × pemenuhan | Kotor | Potongan | Promo | Retur | Neto |
|---|---|---|---|---|---|---|---|
| barang cepat laku | toko dan pengecer | 12.000 × 0,9702 = 11642,4 | 343.450.800 | 6.869.016 | 3.365.818 | 4.998.239 | 328.217.727 |
| barang cepat laku | proyek dan kontraktor | 1.000 × 0,931 = 931 | 26.533.500 | 1.326.675 | 0 | 252.068 | 24.954.757 |
| barang cepat laku | grosir | 8.000 × 0,9604 = 7683,2 | 211.288.000 | 14.790.160 | 0 | 4.519.450 | 191.978.390 |
| barang menengah | toko dan pengecer | 5.000 × 0,9504 = 4.752 | 323.136.000 | 6.462.720 | 0 | 4.116.753 | 312.556.527 |
| barang menengah | proyek dan kontraktor | 1.500 × 0,912 = 1.368 | 90.288.000 | 4.514.400 | 0 | 686.189 | 85.087.411 |
| barang menengah | grosir | 3.000 × 0,9408 = 2822,4 | 180.633.600 | 12.644.352 | 2.519.839 | 3.143.919 | 162.325.491 |
| barang lambat | toko dan pengecer | 1.200 × 0,9108 = 1092,96 | 150.828.480 | 3.016.570 | 0 | 1.625.931 | 146.185.979 |
| barang lambat | proyek dan kontraktor | 300 × 0,874 = 262,2 | 34.610.400 | 1.730.520 | 0 | 197.279 | 32.682.601 |
| barang lambat | grosir | 600 × 0,9016 = 540,96 | 69.242.880 | 4.847.002 | 0 | 1.545.501 | 62.850.377 |
| barang proyek | toko dan pengecer | 200 × 0,9405 = 188,1 | 42.886.800 | 857.736 | 0 | 714.494 | 41.314.570 |
| barang proyek | proyek dan kontraktor | 2.500 × 0,9025 = 2256,25 | 491.862.500 | 24.593.125 | 0 | 5.607.232 | 461.662.142 |
| barang proyek | grosir | 300 × 0,931 = 279,3 | 59.211.600 | 4.144.812 | 0 | 826.002 | 54.240.786 |

**K-15, K-15a, K-15b pengiriman per kanal**

| Kanal | Unit terkirim | Berat rata (kg) | Muat (unit) | Trip = max(titik, muatan) | Km | BBM | Perawatan | Tol | Jasa angkut | Biaya kirim | Biaya saluran |
|---|---|---|---|---|---|---|---|---|---|---|---|
| toko dan pengecer | 17675,46 | 7,3351 | 272,6634 | max(150; 64,8252) = 150 | 9.000 | 10.843.200 | 6.325.200 | 4.500.000 | 0 | 21.668.400 | 0 |
| proyek dan kontraktor | 4817,45 | 23,3563 | 171,2597 | max(30; 22,5036) = 30 | 2.700 | 5.421.600 | 2.710.800 | 2.400.000 | 9.001.440 | 19.533.840 | 0 |
| grosir | 11325,86 | 7,5867 | 527,2354 | max(33,3333; 10,7408) = 33,3333 | 1666,67 | 3.346.667 | 1.506.000 | 1.333.333 | 15.037.120 | 21.223.120 | 4.713.950 |

Jam awak per unit = Σ(trip × jam per trip) 1546,6667 ÷ Σ unit ditangani `muat dan kirim` 30436,893 (= bobot × unit terkirim 33818,77) = 0,05081552.

**K-24..K-28 persediaan per produk**

| Produk | Stok lalu | Terjual | Retur (layak) | Susut + hapus | Target = jual berikut × hari ÷ hari kal. | Beli = butuh ÷ faktor terima | Stok akhir | Harga perolehan | Pembelian Rp | Rabat | Klaim terima | Kompensasi | Biaya rata-rata | HPP barang | Saldo Rp | Penyisihan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| barang cepat laku | 13.000 | 20256,6 | 360,6596 (252,4617) | 26 | 19243,77 × 19 ÷ 31 = 11794,5687 | 18824,707 ÷ 0,992 = 18976,5191 | 11794,5687 | 18.800 | 356.758.560 | 7.491.930 | 2.854.068 | 0 | 18.523,74 | 368.547.204 | 218.479.511 | 1.310.877 |
| barang menengah | 6.500 | 8942,4 | 126,3456 (75,8074) | 13 | 8565,6 × 22 ÷ 31 = 6078,8129 | 8458,4055 ÷ 0,994 = 8509,4623 | 6078,8129 | 45.100 | 383.776.751 | 7.195.814 | 2.302.661 | 0 | 44.618,95 | 393.363.047 | 271.230.219 | 4.068.453 |
| barang lambat | 2.500 | 1896,12 | 26,5788 (13,2894) | 20 | 1806,052 × 35 ÷ 31 = 2039,091 | 1441,9216 ÷ 0,992 = 1453,55 | 2039,091 | 83.000 | 120.644.647 | 1.628.703 | 965.157 | 0 | 82.586,83 | 154.399.472 | 168.402.049 | 13.472.164 |
| barang proyek | 3.800 | 2723,65 | 34,4622 (20,6773) | 3,8 | 2610,03 × 44 ÷ 31 = 3704,5587 | 2611,3314 ÷ 0,996 = 2621,8187 | 3704,5587 | 147.000 | 385.407.344 | 6.648.277 | 1.541.629 | 0 | 145.963,04 | 392.522.034 | 540.728.661 | 16.221.860 |

| Prinsipal | Bagian porsi (klaim, rusak, insentif, kompensasi) | Pembelian berporsi × rabat | Terhitung | Ditolak | Piutang akhir | Uang muka |
|---|---|---|---|---|---|---|
| prinsipal utama | 14.611.674 | 818.105.957 × 2,1% = 17.180.225 | 31.791.899 | 1.589.595 | 43.842.054 | 40.000.000 |
| prinsipal pendukung | 4.838.050 | 428.481.344 × 1,35% = 5.784.498 | 10.622.548 | 1.062.255 | 9.251.897 | 0 |

K-28d: utang pembiayaan akhir = 320.884.945; bunga = 350.000.000 × 11% ÷ 12 = 3.208.333.

**K-20..K-23 kapasitas**

| Aktivitas | Unit ditangani | Jam tersedia | Jam alat | Jam orang | Jam orang tersedia | Rasio alat / unit / orang | Utilisasi |
|---|---|---|---|---|---|---|---|
| terima | 31561,3501 | 395,2 | 245,4551 | 463,0857 | 832 | 0,6211 / 0,6655 / 0,5566 | 0,665514 |
| simpan | 31835,3732 | 208 | 120,2077 | 190,6234 | 416 | 0,5779 / 0,6122 / 0,4582 | 0,612219 |
| ambil dan kemas | 33818,77 | 561,6 | 437,503 | 1169,4264 | 1.872 | 0,779 / 0,8029 / 0,6247 | 0,802915 |
| muat dan kirim | 30436,893 | 395,2 | 267,8473 | 1546,6667 | 1.664 | 0,6778 / 0,7702 / 0,9295 | 0,929487 |
| retur | 548,0462 | 208 | 0 | 96,3514 | 208 | 0 / 0,2635 / 0,4632 | 0,463228 |

Utilisasi penentu 0,929487 (`muat dan kirim`); utilisasi ruang 597,0594 ÷ 900 = 0,663399; faktor serap = min(1; 0,929487 ÷ 0,85) = 1.

**K-29..K-34 pool dan alokasi**

| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 18.697.770 | 3.739.554 | 14.958.216 | 14.958.216 | 0 |
| staf gudang dan toko | 42.640.640 | 0 | 42.640.640 | 42.640.640 | 0 |
| penyusutan | 6.000.000 | 0 | 6.000.000 | 6.000.000 | 0 |
| listrik | 12.048.000 | 7.228.800 | 4.819.200 | 4.819.200 | 8.602.377 |
| air dan utilitas | 3.012.000 | 1.506.000 | 1.506.000 | 1.506.000 | 1.612.946 |
| pemeliharaan alat | 5.020.000 | 2.008.000 | 3.012.000 | 3.012.000 | 5.376.486 |
| pemeliharaan bangunan | 5.020.000 | 0 | 5.020.000 | 5.020.000 | 0 |
| keamanan dan kebersihan | 7.028.000 | 0 | 7.028.000 | 7.028.000 | 0 |
| mutu dan opname | 3.012.000 | 0 | 3.012.000 | 3.012.000 | 0 |
| asuransi persediaan | 3.514.000 | 0 | 3.514.000 | 3.514.000 | 0 |

Beban kapasitas menganggur = 0.

| Produk | Jam alat | Jam orang | Upah layan langsung | Alokasi pool | Mengikuti kegiatan | Biaya gudang |
|---|---|---|---|---|---|---|
| barang cepat laku | 540,7454 | 1911,7142 | 62.428.974 | 52.393.355 | 7.872.171 | 60.265.526 |
| barang menengah | 291,0509 | 926,3023 | 30.249.346 | 27.867.191 | 4.237.119 | 32.104.310 |
| barang lambat | 69,5257 | 219,4929 | 7.167.765 | 8.140.264 | 1.012.154 | 9.152.419 |
| barang proyek | 169,6912 | 408,6441 | 13.344.691 | 17.591.600 | 2.470.364 | 20.061.964 |

K-52: upah harian = jam orang JAM 2812,4445 × 18.000 × 1,05 = 53.155.201; borongan = 31561,3501 × 250 × 1,05 = 8.284.854.


### Februari (2027-02)

**K-10..K-14 penjualan per produk × kanal**

| Produk | Kanal | Volume jual = dipesan × pemenuhan | Kotor | Potongan | Promo | Retur | Neto |
|---|---|---|---|---|---|---|---|
| barang cepat laku | toko dan pengecer | 11.400 × 0,9702 = 11060,28 | 326.278.260 | 6.525.565 | 3.197.527 | 4.748.328 | 311.806.840 |
| barang cepat laku | proyek dan kontraktor | 950 × 0,931 = 884,45 | 25.206.825 | 1.260.341 | 0 | 239.465 | 23.707.019 |
| barang cepat laku | grosir | 7.600 × 0,9604 = 7299,04 | 200.723.600 | 14.050.652 | 0 | 4.293.478 | 182.379.470 |
| barang menengah | toko dan pengecer | 4.800 × 0,9504 = 4561,92 | 310.210.560 | 6.204.211 | 0 | 3.952.083 | 300.054.266 |
| barang menengah | proyek dan kontraktor | 1.450 × 0,912 = 1322,4 | 87.278.400 | 4.363.920 | 0 | 663.316 | 82.251.164 |
| barang menengah | grosir | 2.850 × 0,9408 = 2681,28 | 171.601.920 | 12.012.134 | 2.393.847 | 2.986.723 | 154.209.216 |
| barang lambat | toko dan pengecer | 1.150 × 0,9108 = 1047,42 | 144.543.960 | 2.890.879 | 0 | 1.558.184 | 140.094.897 |
| barang lambat | proyek dan kontraktor | 280 × 0,874 = 244,72 | 32.303.040 | 1.615.152 | 0 | 184.127 | 30.503.761 |
| barang lambat | grosir | 570 × 0,9016 = 513,912 | 65.780.736 | 4.604.652 | 0 | 1.468.226 | 59.707.858 |
| barang proyek | toko dan pengecer | 190 × 0,9405 = 178,695 | 40.742.460 | 814.849 | 0 | 678.769 | 39.248.841 |
| barang proyek | proyek dan kontraktor | 2.400 × 0,9025 = 2.166 | 472.188.000 | 23.609.400 | 0 | 5.382.943 | 443.195.657 |
| barang proyek | grosir | 285 × 0,931 = 265,335 | 56.251.020 | 3.937.571 | 0 | 784.702 | 51.528.747 |

**K-15, K-15a, K-15b pengiriman per kanal**

| Kanal | Unit terkirim | Berat rata (kg) | Muat (unit) | Trip = max(titik, muatan) | Km | BBM | Perawatan | Tol | Jasa angkut | Biaya kirim | Biaya saluran |
|---|---|---|---|---|---|---|---|---|---|---|---|
| toko dan pengecer | 16848,315 | 7,3467 | 272,2307 | max(142,5; 61,8899) = 142,5 | 8.550 | 10.362.846 | 6.044.994 | 4.275.000 | 0 | 20.682.840 | 0 |
| proyek dan kontraktor | 4617,57 | 23,3796 | 171,0892 | max(29; 21,5914) = 29 | 2.610 | 5.272.325 | 2.636.163 | 2.320.000 | 8.636.564 | 18.865.052 | 0 |
| grosir | 10759,567 | 7,5867 | 527,2354 | max(31,6667; 10,2038) = 31,6667 | 1583,33 | 3.198.409 | 1.439.284 | 1.266.667 | 14.285.264 | 20.189.624 | 4.478.253 |

Jam awak per unit = Σ(trip × jam per trip) 1472,3333 ÷ Σ unit ditangani `muat dan kirim` 29002,9068 (= bobot × unit terkirim 32225,452) = 0,05076503.

**K-24..K-28 persediaan per produk**

| Produk | Stok lalu | Terjual | Retur (layak) | Susut + hapus | Target = jual berikut × hari ÷ hari kal. | Beli = butuh ÷ faktor terima | Stok akhir | Harga perolehan | Pembelian Rp | Rabat | Klaim terima | Kompensasi | Biaya rata-rata | HPP barang | Saldo Rp | Penyisihan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| barang cepat laku | 11794,5687 | 19243,77 | 342,6266 (239,8386) | 23,5891 | 16356,9448 × 24 ÷ 28 = 14020,2384 | 21253,1902 ÷ 0,992 = 21424,5869 | 14020,2384 | 18.800 | 402.782.234 | 8.458.427 | 3.222.258 | 0 | 18.445,46 | 348.640.252 | 258.609.723 | 1.551.658 |
| barang menengah | 6078,8129 | 8565,6 | 120,8285 (72,4971) | 12,1576 | 7334,352 × 22 ÷ 28 = 5762,7051 | 8189,1528 ÷ 0,994 = 8238,5843 | 5762,7051 | 45.100 | 371.560.151 | 6.966.753 | 2.229.361 | 6.078.813 | 43.980,72 | 371.407.156 | 253.447.938 | 3.801.719 |
| barang lambat | 2039,091 | 1806,052 | 25,3238 (12,6619) | 16,3127 | 1579,1524 × 35 ÷ 28 = 1973,9405 | 1744,5523 ÷ 0,992 = 1758,6213 | 1973,9405 | 83.000 | 145.965.569 | 1.970.535 | 1.167.725 | 0 | 82.256,53 | 146.476.515 | 162.369.490 | 12.989.559 |
| barang proyek | 3704,5587 | 2610,03 | 33,0098 (19,8059) | 3,7046 | 2204,684 × 44 ÷ 28 = 3464,5034 | 2353,8734 ÷ 0,996 = 2363,3267 | 3464,5034 | 149.000 | 352.135.675 | 6.074.340 | 1.408.543 | 0 | 146.140,36 | 376.606.657 | 506.303.783 | 15.189.113 |

| Prinsipal | Bagian porsi (klaim, rusak, insentif, kompensasi) | Pembelian berporsi × rabat | Terhitung | Ditolak | Piutang akhir | Uang muka |
|---|---|---|---|---|---|---|
| prinsipal utama | 18.666.854 | 838.942.177 × 2,1% = 17.617.786 | 36.284.639 | 1.814.232 | 55.398.869 | 50.000.000 |
| prinsipal pendukung | 6.666.519 | 433.501.452 × 1,35% = 5.852.270 | 12.518.788 | 1.251.879 | 12.071.689 | 0 |

K-28d: utang pembiayaan akhir = 301.862.738; bunga = 320.884.945 × 11% ÷ 12 = 2.941.445.

**K-20..K-23 kapasitas**

| Aktivitas | Unit ditangani | Jam tersedia | Jam alat | Jam orang | Jam orang tersedia | Rasio alat / unit / orang | Utilisasi |
|---|---|---|---|---|---|---|---|
| terima | 33785,1192 | 364,8 | 260,0683 | 486,746 | 768 | 0,7129 / 0,7718 / 0,6338 | 0,771773 |
| simpan | 34046,0136 | 192 | 125,8788 | 200,5017 | 384 | 0,6556 / 0,7093 / 0,5221 | 0,709292 |
| ambil dan kemas | 32225,452 | 518,4 | 417,1819 | 1114,9832 | 1.728 | 0,8047 / 0,8288 / 0,6452 | 0,828844 |
| muat dan kirim | 29002,9068 | 364,8 | 255,4776 | 1472,3333 | 1.536 | 0,7003 / 0,795 / 0,9586 | 0,95855 |
| retur | 521,7888 | 192 | 0 | 91,7936 | 192 | 0 / 0,2718 / 0,4781 | 0,478092 |

Utilisasi penentu 0,95855 (`muat dan kirim`); utilisasi ruang 591,835 ÷ 900 = 0,657594; faktor serap = min(1; 0,95855 ÷ 0,85) = 1.

**K-29..K-34 pool dan alokasi**

| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 18.697.770 | 3.739.554 | 14.958.216 | 14.958.216 | 0 |
| staf gudang dan toko | 42.640.640 | 0 | 42.640.640 | 42.640.640 | 0 |
| penyusutan | 24.743.222 | 0 | 24.743.222 | 24.743.222 | 0 |
| listrik | 12.120.288 | 7.272.173 | 4.848.115 | 4.848.115 | 8.553.744 |
| air dan utilitas | 3.030.072 | 1.515.036 | 1.515.036 | 1.515.036 | 1.603.827 |
| pemeliharaan alat | 5.050.120 | 2.020.048 | 3.030.072 | 3.030.072 | 5.346.090 |
| pemeliharaan bangunan | 5.050.120 | 0 | 5.050.120 | 5.050.120 | 0 |
| keamanan dan kebersihan | 7.070.168 | 0 | 7.070.168 | 7.070.168 | 0 |
| mutu dan opname | 3.030.072 | 0 | 3.030.072 | 3.030.072 | 0 |
| asuransi persediaan | 3.535.084 | 0 | 3.535.084 | 3.535.084 | 0 |

Beban kapasitas menganggur = 0.

| Produk | Jam alat | Jam orang | Upah layan langsung | Alokasi pool | Mengikuti kegiatan | Biaya gudang |
|---|---|---|---|---|---|---|
| barang cepat laku | 547,677 | 1873,0011 | 61.900.664 | 62.802.091 | 8.020.921 | 70.823.012 |
| barang menengah | 279,8388 | 888,6841 | 29.370.049 | 32.491.598 | 4.098.337 | 36.589.935 |
| barang lambat | 71,4608 | 219,4618 | 7.252.977 | 9.611.056 | 1.046.568 | 10.657.623 |
| barang proyek | 159,6299 | 385,2109 | 12.730.806 | 20.062.811 | 2.337.835 | 22.400.646 |

K-52: upah harian = jam orang JAM 2679,1102 × 18.000 × 1,05 = 50.635.182; borongan = 33785,1192 × 250 × 1,05 = 8.868.594.


### Maret (2027-03)

**K-10..K-14 penjualan per produk × kanal**

| Produk | Kanal | Volume jual = dipesan × pemenuhan | Kotor | Potongan | Promo | Retur | Neto |
|---|---|---|---|---|---|---|---|
| barang cepat laku | toko dan pengecer | 9.540 × 0,9702 = 9255,708 | 282.299.094 | 5.645.982 | 2.766.531 | 4.108.299 | 269.778.282 |
| barang cepat laku | proyek dan kontraktor | 848 × 0,931 = 789,488 | 22.500.408 | 1.125.020 | 0 | 213.754 | 21.161.634 |
| barang cepat laku | grosir | 6.572 × 0,9604 = 6311,7488 | 173.573.092 | 12.150.116 | 0 | 3.712.728 | 157.710.247 |
| barang menengah | toko dan pengecer | 4.134 × 0,9504 = 3928,9536 | 267.168.845 | 5.343.377 | 0 | 3.403.731 | 258.421.737 |
| barang menengah | proyek dan kontraktor | 1.219 × 0,912 = 1111,728 | 73.374.048 | 3.668.702 | 0 | 557.643 | 69.147.703 |
| barang menengah | grosir | 2.438 × 0,9408 = 2293,6704 | 146.794.906 | 10.275.643 | 2.047.789 | 2.554.958 | 131.916.515 |
| barang lambat | toko dan pengecer | 1.007 × 0,9108 = 917,1756 | 126.570.233 | 2.531.405 | 0 | 1.364.427 | 122.674.401 |
| barang lambat | proyek dan kontraktor | 254 × 0,874 = 221,996 | 29.303.472 | 1.465.174 | 0 | 167.030 | 27.671.269 |
| barang lambat | grosir | 488 × 0,9016 = 439,9808 | 56.317.542 | 3.942.228 | 0 | 1.257.008 | 51.118.307 |
| barang proyek | toko dan pengecer | 170 × 0,9405 = 159,885 | 36.453.780 | 729.076 | 0 | 607.320 | 35.117.384 |
| barang proyek | proyek dan kontraktor | 2.014 × 0,9025 = 1817,635 | 396.244.430 | 19.812.222 | 0 | 4.517.187 | 371.915.022 |
| barang proyek | grosir | 244 × 0,931 = 227,164 | 48.158.768 | 3.371.114 | 0 | 671.815 | 44.115.839 |

**K-15, K-15a, K-15b pengiriman per kanal**

| Kanal | Unit terkirim | Berat rata (kg) | Muat (unit) | Trip = max(titik, muatan) | Km | BBM | Perawatan | Tol | Jasa angkut | Biaya kirim | Biaya saluran |
|---|---|---|---|---|---|---|---|---|---|---|---|
| toko dan pengecer | 14261,7222 | 7,4129 | 269,7989 | max(122; 52,8606) = 122 | 7.320 | 8.916.411 | 5.201.240 | 3.660.000 | 0 | 17.777.651 | 0 |
| proyek dan kontraktor | 3940,847 | 23,1169 | 173,0338 | max(25,4; 18,22) = 25,4 | 2.286 | 4.640.919 | 2.320.459 | 2.032.000 | 7.288.005 | 16.281.383 | 0 |
| grosir | 9272,564 | 7,5688 | 528,4888 | max(27,5; 8,7727) = 27,5 | 1.375 | 2.791.454 | 1.256.154 | 1.100.000 | 12.281.801 | 17.429.409 | 3.848.609 |

Jam awak per unit = Σ(trip × jam per trip) 1265,9 ÷ Σ unit ditangani `muat dan kirim` 24727,6199 (= bobot × unit terkirim 27475,1332) = 0,05119377.

**K-24..K-28 persediaan per produk**

| Produk | Stok lalu | Terjual | Retur (layak) | Susut + hapus | Target = jual berikut × hari ÷ hari kal. | Beli = butuh ÷ faktor terima | Stok akhir | Harga perolehan | Pembelian Rp | Rabat | Klaim terima | Kompensasi | Biaya rata-rata | HPP barang | Saldo Rp | Penyisihan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| barang cepat laku | 14020,2384 | 16356,9448 | 291,9007 (204,3305) | 28,0405 | 16356,9448 × 19 ÷ 31 = 10025,2242 | 12185,6406 ÷ 0,992 = 12283,9119 | 10025,2242 | 19.200 | 235.851.108 | 4.952.873 | 1.886.809 | 0 | 18.607,32 | 298.927.399 | 186.542.545 | 1.119.255 |
| barang menengah | 5762,7051 | 7334,352 | 103,55 (62,13) | 11,5254 | 7334,352 × 22 ÷ 31 = 5205,024 | 6726,0663 ÷ 0,994 = 6766,6663 | 5205,024 | 45.100 | 305.176.650 | 5.722.062 | 1.831.060 | 0 | 44.125,35 | 319.061.702 | 229.673.528 | 3.445.103 |
| barang lambat | 1973,9405 | 1579,1524 | 21,9804 (10,9902) | 15,7915 | 1579,1524 × 35 ÷ 31 = 1782,914 | 1392,9272 ÷ 0,992 = 1404,1605 | 1782,914 | 83.000 | 116.545.320 | 1.573.362 | 932.363 | 0 | 82.096,81 | 127.838.845 | 146.371.546 | 11.709.724 |
| barang proyek | 3464,5034 | 2204,684 | 27,9371 (16,7623) | 3,4645 | 2204,684 × 44 ÷ 31 = 3129,2289 | 1856,1117 ÷ 0,996 = 1863,566 | 3129,2289 | 149.000 | 277.671.329 | 4.789.830 | 1.110.685 | 0 | 146.237,71 | 318.322.488 | 457.611.283 | 13.728.338 |

| Prinsipal | Bagian porsi (klaim, rusak, insentif, kompensasi) | Pembelian berporsi × rabat | Terhitung | Ditolak | Piutang akhir | Uang muka |
|---|---|---|---|---|---|---|
| prinsipal utama | 11.343.551 | 588.310.428 × 2,1% = 12.354.519 | 23.698.070 | 1.184.903 | 32.680.403 | 30.000.000 |
| prinsipal pendukung | 4.008.842 | 346.933.980 × 1,35% = 4.683.609 | 8.692.451 | 869.245 | 7.570.844 | 0 |

K-28d: utang pembiayaan akhir = 272.717.105; bunga = 301.862.738 × 11% ÷ 12 = 2.767.075.

**K-20..K-23 kapasitas**

| Aktivitas | Unit ditangani | Jam tersedia | Jam alat | Jam orang | Jam orang tersedia | Rasio alat / unit / orang | Utilisasi |
|---|---|---|---|---|---|---|---|
| terima | 22318,3046 | 395,2 | 175,1209 | 332,8971 | 832 | 0,4431 / 0,4706 / 0,4001 | 0,470612 |
| simpan | 22540,9888 | 208 | 86,6594 | 136,9116 | 416 | 0,4166 / 0,4335 / 0,3291 | 0,433481 |
| ambil dan kemas | 27475,1332 | 561,6 | 355,6565 | 950,7536 | 1.872 | 0,6333 / 0,6523 / 0,5079 | 0,652306 |
| muat dan kirim | 24727,6199 | 395,2 | 217,7749 | 1265,9 | 1.664 | 0,551 / 0,6257 / 0,7608 | 0,760757 |
| retur | 445,3683 | 208 | 0 | 78,3713 | 208 | 0 / 0,2141 / 0,3768 | 0,376785 |

Utilisasi penentu 0,760757 (`muat dan kirim`); utilisasi ruang 508,1785 ÷ 900 = 0,564643; faktor serap = min(1; 0,760757 ÷ 0,85) = 0,895008.

**K-29..K-34 pool dan alokasi**

| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 18.697.770 | 3.739.554 | 14.958.216 | 13.387.730 | 0 |
| staf gudang dan toko | 42.640.640 | 0 | 42.640.640 | 38.163.735 | 0 |
| penyusutan | 24.743.222 | 0 | 24.743.222 | 22.145.393 | 0 |
| listrik | 12.180.889 | 7.308.534 | 4.872.356 | 4.360.800 | 6.782.415 |
| air dan utilitas | 3.045.222 | 1.522.611 | 1.522.611 | 1.362.750 | 1.271.703 |
| pemeliharaan alat | 5.075.371 | 2.030.148 | 3.045.222 | 2.725.500 | 4.239.009 |
| pemeliharaan bangunan | 5.075.371 | 0 | 5.075.371 | 4.542.500 | 0 |
| keamanan dan kebersihan | 7.105.519 | 0 | 7.105.519 | 6.359.500 | 0 |
| mutu dan opname | 3.045.222 | 0 | 3.045.222 | 2.725.500 | 0 |
| asuransi persediaan | 3.552.759 | 0 | 3.552.759 | 3.179.750 | 0 |

Beban kapasitas menganggur = 11.607.981.

| Produk | Jam alat | Jam orang | Upah layan langsung | Alokasi pool | Mengikuti kegiatan | Biaya gudang |
|---|---|---|---|---|---|---|
| barang cepat laku | 406,2521 | 1497,686 | 54.702.816 | 54.987.204 | 5.979.452 | 60.966.656 |
| barang menengah | 236,1619 | 757,7487 | 27.676.690 | 30.852.516 | 3.475.967 | 34.328.483 |
| barang lambat | 60,6132 | 188,7199 | 6.892.973 | 9.105.623 | 892.141 | 9.997.763 |
| barang proyek | 132,1845 | 320,679 | 11.712.767 | 18.608.661 | 1.945.567 | 20.554.228 |

K-52: upah harian = jam orang JAM 2295,0249 × 18.000 × 1,05 = 43.375.971; borongan = 22318,3046 × 250 × 1,05 = 5.858.555.

## 4. Lapis umum: SDM, aset, sewa, biaya dibayar di muka

| Kelompok | Orang | Dasar upah | Gaji (+lembur) | Upah harian+borongan | THR | Bonus | BPJS | Total per bulan |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 8 | 4.725.000 | 41.580.000 | 61.440.055 / 59.503.776 / 49.234.526 | 3.150.000 | 3.150.000 | 3.870.720 | 113.190.775 / 111.254.496 / 100.985.246 |
| TIDAK_LANGSUNG | 3 | 4.725.000 | 14.883.750 | 0 / 0 / 0 | 1.181.250 | 1.181.250 | 1.451.520 | 18.697.770 / 18.697.770 / 18.697.770 |
| STAF_PABRIK | 4 | 8.400.000 | 33.600.000 | 0 / 0 / 0 | 2.800.000 | 2.800.000 | 3.440.640 | 42.640.640 / 42.640.640 / 42.640.640 |
| JUAL | 8 | 5.250.000 | 42.000.000 | 0 / 0 / 0 | 3.500.000 | 3.500.000 | 4.300.800 | 53.300.800 / 53.300.800 / 53.300.800 |
| UMUM | 6 | 10.500.000 | 63.000.000 | 0 / 0 / 0 | 5.250.000 | 5.250.000 | 6.391.200 | 79.891.200 / 79.891.200 / 79.891.200 |

THR dibayar Maret: saldo awal + akrual tiga bulan; bonus diakru (dibayar bulan 12). Utang gaji = (gaji + upah harian) × 5 ÷ hari kalender; utang BPJS = iuran × 10 ÷ hari kalender.

| Aset | Tujuan | Peny. Januari | Peny. Februari | Peny. Maret | Catatan |
|---|---|---|---|---|---|
| rak dan alat angkut gudang | PABRIK | 6.000.000 | 6.000.000 | 6.000.000 |  |
| rak tambahan gudang | PABRIK | 0 | 5.333.333 | 5.333.333 | capex Januari 100.000.000; capex Februari 250.000.000 |
| kendaraan operasional lama | JUAL | 2.000.000 | 2.000.000 | 0 | lepas Maret: hasil 150.000.000 − NBV 140.000.000 = laba 10.000.000 |
| peralatan kantor | UMUM | 1.000.000 | 1.000.000 | 1.000.000 |  |

Sewa gudang transit (PABRIK): nilai kini = 15.000.000 × [1 − 1,01^−24] ÷ 0,01 × 1,01 = 321.837.316,95; penyusutan hak guna 13.409.888,21 per bulan masuk pool penyusutan.
| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Bunga sewa | 0 | 0 | 3.068.373 |
| Pembayaran | 0 | 15.000.000 | 15.000.000 |
| Liabilitas akhir | 0 | 306.837.317 | 294.905.690 |
| Aset hak guna akhir | 0 | 308.427.429 | 295.017.541 |
| Amortisasi prepaid | 1.500.000 | 1.500.000 | 1.500.000 |
| Saldo prepaid | 16.500.000 | 15.000.000 | 13.500.000 |

## 5. Laba rugi

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Pendapatan bersih (Σ neto) | 1.904.056.758 | 1.818.687.737 | 1.560.748.340 |
|   HPP barang | 1.308.831.758 | 1.243.130.580 | 1.064.150.434 |
|   + biaya gudang dan layan | 234.774.993 | 251.725.712 | 226.832.376 |
|   + kapasitas menganggur | 0 | 0 | 11.607.981 |
|   + rusak retur + susut + hapus | 10.636.864 | 9.845.802 | 8.826.961 |
|   + beban (pemulihan) NRV | -5.426.646 | -1.541.304 | -3.529.630 |
|   + klaim ditolak | 2.651.850 | 3.066.111 | 2.054.149 |
|   − insentif − klaim rusak | -11.786.208 | -11.226.673 | -9.591.477 |
| Beban pokok penjualan | 1.539.682.611 | 1.495.000.227 | 1.300.350.795 |
| Laba kotor | 364.374.147 | 323.687.510 | 260.397.546 |
|   promosi (dasar × indeks) | 25.100.000 | 25.250.600 | 25.376.853 |
|   listing | 3.000.000 | 3.000.000 | 3.000.000 |
|   SDM JUAL | 53.300.800 | 53.300.800 | 53.300.800 |
|   penyusutan JUAL | 2.000.000 | 2.000.000 | 0 |
|   beban kerugian piutang | 910.721 | 694.029 | -2.864.157 |
|   biaya kirim engine | 62.425.360 | 59.737.516 | 51.488.443 |
|   biaya saluran | 4.713.950 | 4.478.253 | 3.848.609 |
| Beban penjualan | 151.450.832 | 148.461.198 | 134.150.548 |
|   beban umum tunai (5 pos × indeks) | 29.618.000 | 29.795.708 | 29.944.687 |
|   SDM UMUM | 79.891.200 | 79.891.200 | 79.891.200 |
|   penyusutan UMUM | 1.000.000 | 1.000.000 | 1.000.000 |
|   imbalan kerja | 4.000.000 | 4.000.000 | 4.000.000 |
|   amortisasi prepaid | 1.500.000 | 1.500.000 | 1.500.000 |
| Beban umum | 116.009.200 | 116.186.908 | 116.335.887 |
| Lain-lain (laba lepas + lain − provisi) | 0 + 0 − 2.000.000 = -2.000.000 | 0 + 1.000.000 − 2.000.000 = -1.000.000 | 10.000.000 + 0 − 2.000.000 = 8.000.000 |
| Laba usaha | 94.914.115 | 58.039.404 | 17.911.111 |
| Penyusutan total | 9.000.000 | 27.743.222 | 25.743.222 |
| EBITDA | 103.914.115 | 85.782.625 | 43.654.332 |
| Beban keuangan (KI + RK + sewa + stok − bunga) | 3.000.000 + 1.250.000 + 0 + 3.208.333 − 300.000 = 7.158.333 | 2.900.000 + 2.398.590 + 0 + 2.941.445 − 300.000 = 7.940.035 | 2.800.000 + 4.764.904 + 3.068.373 + 2.767.075 − 300.000 = 13.100.352 |
| Laba sebelum pajak | 87.755.782 | 50.099.368 | 4.810.758 |
| PPh tahun berjalan = max(0; LSP kum. + koreksi kum.) × 22% | 89.755.782 × 22% = 19.746.272 | 141.855.151 × 22% = 31.208.133 | 148.665.909 × 22% = 32.706.500 |
| Beban pajak kini | 19.746.272 | 11.461.861 | 1.498.367 |
| Beban pajak tangguhan (saldo lalu − saldo) | 10.000.000 − 10.000.000 = 0 | 10.000.000 − 12.000.000 = -2.000.000 | 12.000.000 − 9.000.000 = 3.000.000 |
| Laba bersih | 68.009.510 | 40.637.507 | 312.391 |
| OCI (− pengukuran kembali) | 0 | 0 | -6.000.000 |
| Laba komprehensif | 68.009.510 | 40.637.507 | -5.687.609 |

## 6. Pajak, modal kerja, neraca, arus kas

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| PPN keluaran = Σ neto × 11% | 209.446.243 | 200.055.651 | 171.682.317 |
| Dasar pembelian non-bahan | GA 29.618.000 + pool tunai 54.245.808 + promosi 25.100.000 + listing 3.000.000 + engine 67.139.310 = 179.103.119 | GA 29.795.708 + pool tunai 54.389.584 + promosi 25.250.600 + listing 3.000.000 + engine 64.215.769 = 176.651.661 | GA 29.944.687 + pool tunai 51.373.480 + promosi 25.376.853 + listing 3.000.000 + engine 55.337.052 = 165.032.072 |
| PPN masukan = (beli + non-bahan + capex) × 11% × 90% | (1.246.587.301 + 179.103.119 + 100.000.000) × 0,099 = 151.043.352 | (1.272.443.629 + 176.651.661 + 250.000.000) × 0,099 = 168.210.434 | (935.244.407 + 165.032.072 + 0) × 0,099 = 108.927.371 |
| Setoran (kurang bayar bulan lalu) | 60.000.000 | 58.402.892 | 31.845.217 |
| Saldo PPN bertanda | 58.402.892 | 31.845.217 | 62.754.946 |
| Utang PPh = awal + kini − PPh 25 | 0 + 19.746.272 − 15.000.000 = 4.746.272 | 4.746.272 + 11.461.861 − 15.000.000 = 1.208.133 | 1.208.133 + 1.498.367 − 15.000.000 = -12.293.500 |
| Piutang usaha (neto × 1,11 × DSO ÷ hari) | 1.624.877.258 | 1.720.538.517 | 1.324.383.980 |
| Cadangan kerugian | 11.510.721 | 12.204.750 | 9.340.594 |
| Persediaan bruto − penyisihan | 1.198.840.441 − 35.073.354 = 1.163.767.086 | 1.180.730.934 − 33.532.050 = 1.147.198.884 | 1.020.198.902 − 30.002.420 = 990.196.481 |
| Piutang + uang muka prinsipal | 53.093.951 + 40.000.000 | 67.470.558 + 50.000.000 | 40.251.247 + 30.000.000 |
| Uang muka pemasok; prepaid | 12.000.000; 16.500.000 | 12.000.000; 15.000.000 | 8.000.000; 13.500.000 |
| Aset modal kerja | 2.898.727.574 | 3.000.003.208 | 2.396.991.115 |
| Utang usaha = beli × 1,099 × 20 ÷ hari | 883.870.609 | 998.868.249 | 663.118.454 |
| Utang lain = non-bahan × 1,099 × 20 ÷ hari | 126.989.889 | 138.671.554 | 117.013.063 |
| Akrual = (GA + pool tunai) × 5 ÷ hari | 13.526.421 | 15.033.088 | 13.115.833 |
| Uang muka pelanggan | 20.000.000 | 25.000.000 | 15.000.000 |
| Utang THR / gaji / BPJS / bonus | 179.381.250 / 41.371.581 / 6.275.768 / 15.881.250 | 195.262.500 / 45.458.487 / 6.948.171 / 31.762.500 | 0 / 39.402.948 / 6.275.768 / 47.643.750 |
| Liabilitas imbalan; provisi | 104.000.000; 7.000.000 | 102.000.000; 9.000.000 | 112.000.000; 8.000.000 |
| Utang pembiayaan persediaan | 320.884.945 | 301.862.738 | 272.717.105 |
| Liabilitas modal kerja (termasuk PPN dan PPh bertanda) | 1.782.330.877 | 1.902.920.638 | 1.344.748.366 |
| Aset tetap neto + AdP + hak guna | 513.000.000 + 100.000.000 + 0 | 848.666.667 + 0 + 308.427.429 | 696.333.333 + 0 + 295.017.541 |
| Pajak tangguhan (bertanda) | 10.000.000 | 12.000.000 | 9.000.000 |
| Jumlah aset | 3.821.727.574 | 4.469.097.303 | 3.697.341.989 |
| Pinjaman KI + rekening koran; liabilitas sewa | 290.000.000 + 191.887.187; 0 | 280.000.000 + 381.192.331; 306.837.317 | 270.000.000 + 295.228.524; 294.905.690 |
| Jumlah liabilitas | 2.264.218.064 | 2.870.950.286 | 2.204.882.581 |
| Ekuitas = modal + saldo laba + OCI | 1.000.000.000 + 557.509.510 + 0 = 1.557.509.510 | 1.000.000.000 + 598.147.017 + 0 = 1.598.147.017 | 1.000.000.000 + 498.459.409 + -6.000.000 = 1.492.459.409 |
| Arus kas operasi | LB 68.009.510 + peny 9.000.000 + PT 0 − lepas 0 − ΔMKA 41.477.574 + ΔMKL -117.419.123 − ukur 0 = -81.887.187 | LB 40.637.507 + peny 27.743.222 + PT -2.000.000 − lepas 0 − ΔMKA 101.275.633 + ΔMKL 120.589.761 − ukur 0 = 85.694.856 | LB 312.391 + peny 25.743.222 + PT 3.000.000 − lepas 10.000.000 − ΔMKA -603.012.092 + ΔMKL -558.172.272 − ukur 6.000.000 = 57.895.434 |
| Arus kas investasi | -100.000.000 | -250.000.000 | 150.000.000 |
| Pendanaan sebelum RK | -10.000.000 | -25.000.000 | -121.931.627 |
| Kas sebelum RK → tarik (lunasi) RK | 208.112.813 → 91.887.187 | 110.694.856 → 189.305.144 | 385.963.807 → -85.963.807 |
| Arus kas pendanaan | 81.887.187 | 164.305.144 | -207.895.434 |
| Kas akhir = awal + bersih | 400.000.000 + -100.000.000 = 300.000.000 | 300.000.000 + 0 = 300.000.000 | 300.000.000 + 0 = 300.000.000 |

## 7. Pemeriksaan sendiri

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Jumlah aset | 3.821.727.574 | 4.469.097.303 | 3.697.341.989 |
| Liabilitas + ekuitas | 3.821.727.574 | 4.469.097.303 | 3.697.341.989 |
| Kas akhir (tidak langsung) | 300.000.000 | 300.000.000 | 300.000.000 |
| Kas akhir (metode langsung) | 300.000.000 | 300.000.000 | 300.000.000 |

Neraca pembuka: aset 3.789.250.000 = liabilitas 2.299.750.000 + ekuitas 1.489.500.000; `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`. 
Identitas yang diuji skrip (semua selisih tepat nol dalam pecahan): 80 butir, termasuk mutasi unit persediaan, saldo Rp = stok × biaya rata-rata, pool habis teralokasi + beban menganggur, upah langsung habis teralokasi, klaim terhitung = komponennya, jam orang `muat dan kirim` = jam awak semua trip, dan neraca saldo dari baris `AKUN:` berjumlah nol tiap bulan (tanpa `IDLE`).

