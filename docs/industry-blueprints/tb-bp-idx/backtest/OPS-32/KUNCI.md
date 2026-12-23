# KUNCI OPS-32: jaringan toko elektronik dan gadget dengan gudang pusat (REKAAN)

Semua angka REKAAN. Dihitung tangan (skrip aritmetika penyusun kunci, pecahan penuh) dari `KEBIJAKAN.md` OPS-32 dan `masukan/` apa adanya, tanpa membaca rumus registry, paket, atau hasil mesin. `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma = desimal, titik = pemisah ribuan. Skrip: `/home/claude/skenario_ops32/kunci/hitung.py`, `tulis.py`, `kunci_md.py`.

## 1. Cerita bisnis

Jaringan toko rekaan menjual empat kelompok barang (ponsel; televisi dan audio; peralatan rumah tangga; komputer dan aksesoris) lewat tiga cara bayar: tunai dan kartu, cicilan lewat perusahaan pembiayaan, dan cicilan kartu bank. Toko bertambah dari 8 menjadi 9 di Februari; penjualan per toko turun di Maret. Barang dibeli dari distributor utama dan distributor pendukung, disimpan di satu gudang pusat (lima aktivitas: terima, simpan, ambil dan kemas, muat dan kirim, retur), lalu dikirim ke toko dengan armada sendiri dan jasa angkut. Toko juga menjual servis berbayar, garansi tambahan, dan pemasangan; teknisinya dihitung sebagai orang kelompok JUAL. Harga ponsel turun di Februari (sebagian ditutup price protection distributor) dan televisi turun di Maret (ditutup penuh), sehingga timbul penyisihan model lama.

Februari adalah puncak (toko ke-9 dan stok tambahan): aktivitas ambil dan kemas hampir penuh. Maret sepi: faktor serap di bawah 1 dan timbul beban kapasitas menganggur. Perlengkapan toko baru siap Februari, sewa toko baru mulai Februari, kendaraan lama dilepas Maret, THR dan dividen dibayar Maret, rekening koran 100 juta dilunasi Januari.

## 2. Angka masukan pokok

| Bulan | Hari kalender | Hari kerja | Indeks inflasi | Indeks upah | Jumlah toko |
|---|---|---|---|---|---|
| Januari | 31 | 26 | 1,004 | 1,05 | 8 |
| Februari | 28 | 24 | 1,010024 | 1,05 | 9 |
| Maret | 31 | 26 | 1,01507412 | 1,05 | 9 |

Skenario (L1.17) kosong; tidak ada valuta asing. Semua isian lain persis seperti `masukan/isian.csv`; tabel di bawah menampilkan hasil antara.

## 3. Penjualan (K-10..K-14)

Volume jual = unit per toko × jumlah toko × pemenuhan. Pendapatan kotor = volume × harga daftar. Diskon = kotor × % diskon; promo = (kotor − diskon) × % promo; retur = (kotor − diskon − promo) × % retur; neto = kotor − diskon − promo − retur.

### Januari
| Produk | Kanal | Unit/toko × toko | Pemenuhan | Volume | Harga daftar | Kotor | Diskon | Promo | Retur | Neto |
|---|---|---|---|---|---|---|---|---|---|---|
| ponsel | tunai dan kartu | 95 × 8 = 760 | 0,98 | 744,8 | 3.000.000 | 2.234.400.000 | 67.032.000 | 43.347.360 | 21.240.206 | 2.102.780.434 |
| ponsel | cicilan lewat pembiayaan | 42 × 8 = 336 | 0,97 | 325,92 | 3.150.000 | 1.026.648.000 | 0 | 0 | 5.133.240 | 1.021.514.760 |
| ponsel | cicilan kartu bank | 30 × 8 = 240 | 0,97 | 232,8 | 3.100.000 | 721.680.000 | 7.216.800 | 0 | 5.715.706 | 708.747.494 |
| televisi dan audio | tunai dan kartu | 24 × 8 = 192 | 0,96 | 184,32 | 5.400.000 | 995.328.000 | 29.859.840 | 9.654.682 | 5.734.881 | 950.078.598 |
| televisi dan audio | cicilan lewat pembiayaan | 20 × 8 = 160 | 0,95 | 152 | 5.650.000 | 858.800.000 | 0 | 0 | 3.435.200 | 855.364.800 |
| televisi dan audio | cicilan kartu bank | 12 × 8 = 96 | 0,95 | 91,2 | 5.600.000 | 510.720.000 | 5.107.200 | 0 | 2.528.064 | 503.084.736 |
| peralatan rumah tangga | tunai dan kartu | 34 × 8 = 272 | 0,97 | 263,84 | 3.150.000 | 831.096.000 | 24.932.880 | 0 | 6.449.305 | 799.713.815 |
| peralatan rumah tangga | cicilan lewat pembiayaan | 26 × 8 = 208 | 0,96 | 199,68 | 3.300.000 | 658.944.000 | 0 | 0 | 3.953.664 | 654.990.336 |
| peralatan rumah tangga | cicilan kartu bank | 10 × 8 = 80 | 0,96 | 76,8 | 3.250.000 | 249.600.000 | 2.496.000 | 0 | 1.482.624 | 245.621.376 |
| komputer dan aksesoris | tunai dan kartu | 12 × 8 = 96 | 0,95 | 91,2 | 6.950.000 | 633.840.000 | 19.015.200 | 0 | 7.377.898 | 607.446.902 |
| komputer dan aksesoris | cicilan lewat pembiayaan | 7 × 8 = 56 | 0,94 | 52,64 | 7.250.000 | 381.640.000 | 0 | 0 | 3.053.120 | 378.586.880 |
| komputer dan aksesoris | cicilan kartu bank | 11 × 8 = 88 | 0,95 | 83,6 | 7.200.000 | 601.920.000 | 6.019.200 | 8.938.512 | 5.869.623 | 581.092.665 |

### Februari
| Produk | Kanal | Unit/toko × toko | Pemenuhan | Volume | Harga daftar | Kotor | Diskon | Promo | Retur | Neto |
|---|---|---|---|---|---|---|---|---|---|---|
| ponsel | tunai dan kartu | 88 × 9 = 792 | 0,98 | 776,16 | 2.800.000 | 2.173.248.000 | 65.197.440 | 42.161.011 | 20.658.895 | 2.045.230.653 |
| ponsel | cicilan lewat pembiayaan | 39 × 9 = 351 | 0,97 | 340,47 | 2.950.000 | 1.004.386.500 | 0 | 0 | 5.021.932 | 999.364.568 |
| ponsel | cicilan kartu bank | 28 × 9 = 252 | 0,97 | 244,44 | 2.900.000 | 708.876.000 | 7.088.760 | 0 | 5.614.298 | 696.172.942 |
| televisi dan audio | tunai dan kartu | 22 × 9 = 198 | 0,96 | 190,08 | 5.400.000 | 1.026.432.000 | 30.792.960 | 9.956.390 | 5.914.096 | 979.768.554 |
| televisi dan audio | cicilan lewat pembiayaan | 19 × 9 = 171 | 0,95 | 162,45 | 5.650.000 | 917.842.500 | 0 | 0 | 3.671.370 | 914.171.130 |
| televisi dan audio | cicilan kartu bank | 11 × 9 = 99 | 0,95 | 94,05 | 5.600.000 | 526.680.000 | 5.266.800 | 0 | 2.607.066 | 518.806.134 |
| peralatan rumah tangga | tunai dan kartu | 32 × 9 = 288 | 0,97 | 279,36 | 3.150.000 | 879.984.000 | 26.399.520 | 0 | 6.828.676 | 846.755.804 |
| peralatan rumah tangga | cicilan lewat pembiayaan | 24 × 9 = 216 | 0,96 | 207,36 | 3.300.000 | 684.288.000 | 0 | 0 | 4.105.728 | 680.182.272 |
| peralatan rumah tangga | cicilan kartu bank | 9 × 9 = 81 | 0,96 | 77,76 | 3.250.000 | 252.720.000 | 2.527.200 | 0 | 1.501.157 | 248.691.643 |
| komputer dan aksesoris | tunai dan kartu | 11 × 9 = 99 | 0,95 | 94,05 | 6.950.000 | 653.647.500 | 19.609.425 | 0 | 7.608.457 | 626.429.618 |
| komputer dan aksesoris | cicilan lewat pembiayaan | 7 × 9 = 63 | 0,94 | 59,22 | 7.250.000 | 429.345.000 | 0 | 0 | 3.434.760 | 425.910.240 |
| komputer dan aksesoris | cicilan kartu bank | 10 × 9 = 90 | 0,95 | 85,5 | 7.200.000 | 615.600.000 | 6.156.000 | 9.141.660 | 6.003.023 | 594.299.317 |

### Maret
| Produk | Kanal | Unit/toko × toko | Pemenuhan | Volume | Harga daftar | Kotor | Diskon | Promo | Retur | Neto |
|---|---|---|---|---|---|---|---|---|---|---|
| ponsel | tunai dan kartu | 78 × 9 = 702 | 0,98 | 687,96 | 2.800.000 | 1.926.288.000 | 57.788.640 | 37.369.987 | 18.311.294 | 1.812.818.079 |
| ponsel | cicilan lewat pembiayaan | 34 × 9 = 306 | 0,97 | 296,82 | 2.950.000 | 875.619.000 | 0 | 0 | 4.378.095 | 871.240.905 |
| ponsel | cicilan kartu bank | 25 × 9 = 225 | 0,97 | 218,25 | 2.900.000 | 632.925.000 | 6.329.250 | 0 | 5.012.766 | 621.582.984 |
| televisi dan audio | tunai dan kartu | 20 × 9 = 180 | 0,96 | 172,8 | 5.100.000 | 881.280.000 | 26.438.400 | 8.548.416 | 5.077.759 | 841.215.425 |
| televisi dan audio | cicilan lewat pembiayaan | 16 × 9 = 144 | 0,95 | 136,8 | 5.350.000 | 731.880.000 | 0 | 0 | 2.927.520 | 728.952.480 |
| televisi dan audio | cicilan kartu bank | 10 × 9 = 90 | 0,95 | 85,5 | 5.300.000 | 453.150.000 | 4.531.500 | 0 | 2.243.092 | 446.375.408 |
| peralatan rumah tangga | tunai dan kartu | 28 × 9 = 252 | 0,97 | 244,44 | 3.150.000 | 769.986.000 | 23.099.580 | 0 | 5.975.091 | 740.911.329 |
| peralatan rumah tangga | cicilan lewat pembiayaan | 21 × 9 = 189 | 0,96 | 181,44 | 3.300.000 | 598.752.000 | 0 | 0 | 3.592.512 | 595.159.488 |
| peralatan rumah tangga | cicilan kartu bank | 8 × 9 = 72 | 0,96 | 69,12 | 3.250.000 | 224.640.000 | 2.246.400 | 0 | 1.334.362 | 221.059.238 |
| komputer dan aksesoris | tunai dan kartu | 10 × 9 = 90 | 0,95 | 85,5 | 6.950.000 | 594.225.000 | 17.826.750 | 0 | 6.916.779 | 569.481.471 |
| komputer dan aksesoris | cicilan lewat pembiayaan | 6 × 9 = 54 | 0,94 | 50,76 | 7.250.000 | 368.010.000 | 0 | 0 | 2.944.080 | 365.065.920 |
| komputer dan aksesoris | cicilan kartu bank | 9 × 9 = 81 | 0,95 | 76,95 | 7.200.000 | 554.040.000 | 5.540.400 | 8.227.494 | 5.402.721 | 534.869.385 |

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Unit terjual ponsel | 1.303,52 | 1.361,07 | 1.203,03 |
| Unit terjual televisi dan audio | 427,52 | 446,58 | 395,1 |
| Unit terjual peralatan rumah tangga | 540,32 | 564,48 | 495 |
| Unit terjual komputer dan aksesoris | 227,44 | 238,77 | 213,21 |
| Unit dikirim tunai dan kartu | 1.284,16 | 1.339,65 | 1.190,7 |
| Unit dikirim cicilan lewat pembiayaan | 730,24 | 769,5 | 665,82 |
| Unit dikirim cicilan kartu bank | 484,4 | 501,75 | 449,82 |
| Unit retur ponsel | 10,94 | 11,41947 | 10,1097 |
| Unit retur televisi dan audio | 2,16992 | 2,26053 | 2,0115 |
| Unit retur peralatan rumah tangga | 3,7696 | 3,9456 | 3,45888 |
| Unit retur komputer dan aksesoris | 2,35152 | 2,45736 | 2,20158 |
| Neto barang kanal tunai dan kartu | 4.460.019.749 | 4.498.184.629 | 3.964.426.304 |
| Neto barang kanal cicilan lewat pembiayaan | 2.910.456.776 | 3.019.628.210 | 2.560.418.793 |
| Neto barang kanal cicilan kartu bank | 2.038.546.272 | 2.057.970.036 | 1.823.887.015 |
| Unit terjual semua | 2.498,8 | 2.610,9 | 2.306,34 |

## 4. Jasa pendukung, teknisi, garansi (K-14a, K-14b, K-18)

- Januari: servis berbayar: volume 99,952 = attach × 2.498,8, pendapatan 24.988.000, beban pokok 9.031.663 (× indeks 1,004), jam teknisi 199,904; garansi tambahan: volume 374,82 = attach × 2.498,8, pendapatan 131.187.000, beban pokok 22.579.157 (× indeks 1,004), jam teknisi 112,446; pemasangan dan aksesoris: volume 499,76 = attach × 2.498,8, pendapatan 74.964.000, beban pokok 35.123.133 (× indeks 1,004), jam teknisi 499,76. Teknisi = 812,11 ÷ 173 = 4,694277 orang.
- Februari: servis berbayar: volume 104,436 = attach × 2.610,9, pendapatan 26.109.000, beban pokok 9.493.458 (× indeks 1,010024), jam teknisi 208,872; garansi tambahan: volume 391,635 = attach × 2.610,9, pendapatan 137.072.250, beban pokok 23.733.645 (× indeks 1,010024), jam teknisi 117,4905; pemasangan dan aksesoris: volume 522,18 = attach × 2.610,9, pendapatan 78.327.000, beban pokok 36.919.003 (× indeks 1,010024), jam teknisi 522,18. Teknisi = 848,5425 ÷ 173 = 4,90487 orang.
- Maret: servis berbayar: volume 92,2536 = attach × 2.306,34, pendapatan 23.063.400, beban pokok 8.427.982 (× indeks 1,01507412), jam teknisi 184,5072; garansi tambahan: volume 345,951 = attach × 2.306,34, pendapatan 121.082.850, beban pokok 21.069.954 (× indeks 1,01507412), jam teknisi 103,7853; pemasangan dan aksesoris: volume 461,268 = attach × 2.306,34, pendapatan 69.190.200, beban pokok 32.775.485 (× indeks 1,01507412), jam teknisi 461,268. Teknisi = 749,5605 ÷ 173 = 4,33272 orang.

| Produk | Garansi Januari (Rp; % neto) | Garansi Februari (Rp; % neto) | Garansi Maret (Rp; % neto) |
|---|---|---|---|
| ponsel | 1.875.000; 0,0489% | 2.100.000; 0,0561% | 1.650.000; 0,0499% |
| televisi dan audio | 2.500.000; 0,1083% | 2.750.000; 0,114% | 2.250.000; 0,1116% |
| peralatan rumah tangga | 2.400.000; 0,1411% | 2.600.000; 0,1464% | 2.000.000; 0,1284% |
| komputer dan aksesoris | 800.000; 0,051% | 800.000; 0,0486% | 700.000; 0,0476% |

## 5. Pengiriman, MDR, subsidi cicilan (K-15, K-15a)

| Kanal Januari | Unit dikirim | Titik antar | Trip (titik) / (muat) | Km | BBM | Perawatan | Tol | Jasa angkut | Biaya kirim | MDR | Subsidi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| tunai dan kartu | 1.284,16 | 513,664 | 35,95648 / 22,4728 | 898,912 | 1.083.009 | 812.257 | 179.782 | 13.483.680 | 15.558.728 | 31.220.138 | 0 |
| cicilan lewat pembiayaan | 730,24 | 365,12 | 25,5584 / 12,7792 | 766,752 | 923.783 | 692.837 | 127.792 | 7.667.520 | 9.411.932 | 0 | 109.536.000 |
| cicilan kartu bank | 484,4 | 193,76 | 11,6256 / 7,266 | 290,64 | 350.163 | 262.622 | 58.128 | 6.781.600 | 7.452.513 | 50.963.657 | 48.440.000 |

| Kanal Februari | Unit dikirim | Titik antar | Trip (titik) / (muat) | Km | BBM | Perawatan | Tol | Jasa angkut | Biaya kirim | MDR | Subsidi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| tunai dan kartu | 1.339,65 | 535,86 | 37,5102 / 23,443875 | 937,755 | 1.136.586 | 852.440 | 187.551 | 14.066.325 | 16.242.902 | 31.487.292 | 0 |
| cicilan lewat pembiayaan | 769,5 | 384,75 | 26,9325 / 13,46625 | 807,975 | 979.289 | 734.467 | 134.662 | 8.079.750 | 9.928.168 | 0 | 115.425.000 |
| cicilan kartu bank | 501,75 | 200,7 | 12,042 / 7,52625 | 301,05 | 364.881 | 273.661 | 60.210 | 7.024.500 | 7.723.252 | 51.449.251 | 50.175.000 |

| Kanal Maret | Unit dikirim | Titik antar | Trip (titik) / (muat) | Km | BBM | Perawatan | Tol | Jasa angkut | Biaya kirim | MDR | Subsidi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| tunai dan kartu | 1.190,7 | 476,28 | 33,3396 / 20,83725 | 833,49 | 1.015.265 | 761.449 | 166.698 | 12.502.350 | 14.445.762 | 27.750.984 | 0 |
| cicilan lewat pembiayaan | 665,82 | 332,91 | 23,3037 / 11,65185 | 699,111 | 851.579 | 638.685 | 116.518 | 6.991.110 | 8.597.892 | 0 | 99.873.000 |
| cicilan kartu bank | 449,82 | 179,928 | 10,79568 / 6,7473 | 269,892 | 328.752 | 246.564 | 53.978 | 6.297.480 | 6.926.775 | 45.597.175 | 44.982.000 |

## 6. Pembelian dan persediaan (K-24..K-28d)

Target = unit terjual bulan berikut × hari (tunggu + siklus + pengaman + tambahan) ÷ hari kalender (Maret memakai Maret). Kebutuhan layak = terjual − retur layak + dihapus + susut + target − stok lalu. Dibeli = kebutuhan ÷ (1 − selisih terima). Biaya rata-rata = (saldo lalu + beli − klaim terima − rabat − price protection) ÷ (stok lalu + unit layak).

| Produk Januari | Stok lalu | Terjual | Retur layak / rusak | Susut / dihapus | Hari | Target | Dibeli | Stok akhir | Harga perolehan | Nilai beli | Klaim terima | Rabat | Price protection | Biaya rata-rata | HPP barang | Saldo akhir | NRV % = max(0; turun − PP kumulatif) ÷ rata-rata | Penyisihan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ponsel | 1.300 | 1.303,52 | 6,564 / 4,376 | 2,6 / 1,3 | 17 | 746,393226 | 749,497719 | 746,393226 | 2.555.000 | 1.914.966.672 | 5.744.900 | 35.618.380 | 0 | 2.528.076,86 | 3.267.741.586 | 1.886.939.442 | max(0; 0 − 0) ÷ 2.528.076,86 = 0% | 0 |
| televisi dan audio | 520 | 427,52 | 1,08496 / 1,08496 | 0,52 / 0 | 31 | 446,58 | 355,311598 | 446,58 | 4.640.000 | 1.648.645.815 | 8.243.229 | 34.621.562 | 0 | 4.582.507,67 | 1.949.170.005 | 2.046.456.277 | max(0; 0 − 0) ÷ 4.582.507,67 = 0% | 0 |
| peralatan rumah tangga | 620 | 540,32 | 2,26176 / 1,50784 | 0,62 / 0 | 31 | 564,48 | 486,564189 | 564,48 | 2.685.000 | 1.306.424.848 | 9.144.974 | 21.164.083 | 0 | 2.657.384,67 | 1.425.820.806 | 1.500.040.497 | max(0; 0 − 0) ÷ 2.657.384,67 = 0% | 0 |
| komputer dan aksesoris | 300 | 227,44 | 1,646064 / 0,705456 | 0,9 / 0,6 | 35 | 269,579032 | 197,465364 | 269,579032 | 6.115.000 | 1.207.500.703 | 3.622.502 | 10.867.506 | 0 | 6.071.996,04 | 1.366.736.359 | 1.636.882.816 | max(0; 400.000 − 0) ÷ 6.071.996,04 = 6,5876% | 12.939.794 |

| Produk Februari | Stok lalu | Terjual | Retur layak / rusak | Susut / dihapus | Hari | Target | Dibeli | Stok akhir | Harga perolehan | Nilai beli | Klaim terima | Rabat | Price protection | Biaya rata-rata | HPP barang | Saldo akhir | NRV % = max(0; turun − PP kumulatif) ÷ rata-rata | Penyisihan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ponsel | 746,393226 | 1.361,07 | 6,851682 / 4,567788 | 1,492786 / 0,746393 | 20 | 859,307143 | 1.473,792793 | 859,307143 | 2.405.000 | 3.544.471.667 | 10.633.415 | 65.927.173 | 111.958.984 | 2.366.177,09 | 3.193.512.168 | 2.033.272.878 | max(0; 200.000 − 150.000) ÷ 2.366.177,09 = 2,1131% | 3.437.229 |
| televisi dan audio | 446,58 | 446,58 | 1,130265 / 1,130265 | 0,44658 / 0 | 31 | 437,432143 | 438,943174 | 437,432143 | 4.640.000 | 2.036.696.326 | 10.183.482 | 42.770.623 | 0 | 4.562.514,05 | 2.027.213.824 | 1.995.790.297 | max(0; 0 − 0) ÷ 4.562.514,05 = 0% | 0 |
| peralatan rumah tangga | 564,48 | 564,48 | 2,36736 / 1,57824 | 0,56448 / 0 | 33 | 583,392857 | 585,689806 | 583,392857 | 2.685.000 | 1.572.577.129 | 11.008.040 | 25.475.749 | 0 | 2.649.169,68 | 1.484.950.738 | 1.545.506.669 | max(0; 0 − 0) ÷ 2.649.169,68 = 0% | 0 |
| komputer dan aksesoris | 269,579032 | 238,77 | 1,720152 / 0,737208 | 0,808737 / 0,539158 | 35 | 266,5125 | 236,039329 | 266,5125 | 6.115.000 | 1.443.380.496 | 4.330.141 | 12.990.424 | 0 | 6.066.311,36 | 1.433.546.054 | 1.616.747.807 | max(0; 400.000 − 0) ÷ 6.066.311,36 = 6,5938% | 12.792.600 |

| Produk Maret | Stok lalu | Terjual | Retur layak / rusak | Susut / dihapus | Hari | Target | Dibeli | Stok akhir | Harga perolehan | Nilai beli | Klaim terima | Rabat | Price protection | Biaya rata-rata | HPP barang | Saldo akhir | NRV % = max(0; turun − PP kumulatif) ÷ rata-rata | Penyisihan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ponsel | 859,307143 | 1.203,03 | 6,06582 / 4,04388 | 1,718614 / 0,859307 | 17 | 659,726129 | 1.002,969998 | 659,726129 | 2.405.000 | 2.412.142.844 | 7.236.429 | 44.865.857 | 0 | 2.362.926,10 | 2.818.782.517 | 1.558.884.092 | max(0; 200.000 − 150.000) ÷ 2.362.926,10 = 2,116% | 2.638.905 |
| televisi dan audio | 437,432143 | 395,1 | 1,00575 / 1,00575 | 0,437432 / 0 | 31 | 395,1 | 353,969386 | 395,1 | 4.690.000 | 1.660.116.421 | 8.300.582 | 34.862.445 | 131.229.643 | 4.409.035,41 | 1.733.141.116 | 1.742.009.891 | max(0; 300.000 − 300.000) ÷ 4.409.035,41 = 0% | 0 |
| peralatan rumah tangga | 583,392857 | 495 | 2,075328 / 1,383552 | 0,583393 / 0 | 31 | 495 | 407,971005 | 495 | 2.685.000 | 1.095.402.148 | 7.667.815 | 17.745.515 | 0 | 2.645.902,02 | 1.300.569.643 | 1.309.721.501 | max(0; 0 − 0) ÷ 2.645.902,02 = 0% | 0 |
| komputer dan aksesoris | 266,5125 | 213,21 | 1,541106 / 0,660474 | 0,799538 / 0,533025 | 35 | 240,720968 | 187,773244 | 240,720968 | 6.115.000 | 1.148.233.387 | 3.444.700 | 10.334.100 | 0 | 6.063.624,47 | 1.279.475.819 | 1.459.641.550 | max(0; 400.000 − 0) ÷ 6.063.624,47 = 6,5967% | 11.554.606 |

Persen rabat: distributor utama 2,1%; distributor pendukung 0,9%.

- Januari: distributor utama: terhitung 179.858.358 (rabat 83.253.955), ditolak 3.597.167, piutang 255.863.019, uang muka 150.000.000; distributor pendukung: terhitung 57.505.476 (rabat 19.017.576), ditolak 3.450.329, piutang 52.311.433, uang muka 0. Pembiayaan persediaan: saldo 1.063.949.032, bunga 1.215.780.000 × 10% ÷ 12 = 10.131.500.
- Februari: distributor utama: terhitung 318.236.564 (rabat 122.132.219), ditolak 6.364.731, piutang 501.222.588, uang muka 250.000.000; distributor pendukung: terhitung 89.616.587 (rabat 25.031.751), ditolak 5.376.995, piutang 90.256.705, uang muka 0. Pembiayaan persediaan: saldo 1.062.389.090, bunga 1.063.949.032 × 10% ÷ 12 = 8.866.242.
- Maret: distributor utama: terhitung 310.756.199 (rabat 89.188.512), ditolak 6.215.124, piutang 442.075.753, uang muka 100.000.000; distributor pendukung: terhitung 54.363.987 (rabat 18.619.405), ditolak 3.261.839, piutang 49.453.692, uang muka 0. Pembiayaan persediaan: saldo 915.519.418, bunga 1.062.389.090 × 10% ÷ 12 = 8.853.242.

## 7. Kapasitas gudang, pool, dan biaya layan (K-20..K-34)

| Aktivitas Januari | Jam tersedia | Unit ditangani | Jam alat | Jam orang | Rasio alat | Rasio unit | Rasio orang | Utilisasi |
|---|---|---|---|---|---|---|---|---|
| terima | 197,6 | 1.788,838871 | 49,984958 | 143,114578 | 0,25296 | 0,565802 | 0,344025 | 0,565802 |
| simpan | 208 | 1.798,454391 | 35,991106 | 58,649267 | 0,173034 | 0,432321 | 0,140984 | 0,432321 |
| ambil dan kemas | 374,4 | 2.498,8 | 96,3672 | 244,7568 | 0,257391 | 0,866772 | 0,294179 | 0,866772 |
| muat dan kirim | 197,6 | 2.498,8 | 71,3792 | 177,4248 | 0,361231 | 0,790359 | 0,426502 | 0,790359 |
| retur | 208 | 19,23104 | 0 | 7,78632 | 0 | 0,046228 | 0,037434 | 0,046228 |

Utilisasi penentu 0,866772, ruang 0,445839, faktor serap = min(1; 0,866772 ÷ 0,85) = 1.

| Pool Januari | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian bertarif |
|---|---|---|---|---|---|
| SDM tidak langsung | 18.697.770 | 3.739.554 | 14.958.216 | 14.958.216 | 0 |
| staf gudang dan toko | 42.640.640 | 0 | 42.640.640 | 42.640.640 | 0 |
| penyusutan | 6.000.000 | 0 | 6.000.000 | 6.000.000 | 0 |
| listrik | 18.072.000 | 7.228.800 | 10.843.200 | 10.843.200 | 2.292.636 |
| air dan utilitas | 3.012.000 | 1.506.000 | 1.506.000 | 1.506.000 | 382.106 |
| pemeliharaan alat | 5.020.000 | 2.008.000 | 3.012.000 | 3.012.000 | 1.018.949 |
| pemeliharaan bangunan | 6.024.000 | 0 | 6.024.000 | 6.024.000 | 0 |
| keamanan dan kebersihan | 15.060.000 | 0 | 15.060.000 | 15.060.000 | 0 |
| mutu dan opname | 4.016.000 | 0 | 4.016.000 | 4.016.000 | 0 |
| asuransi persediaan | 12.048.000 | 0 | 12.048.000 | 12.048.000 | 0 |

Beban kapasitas menganggur 0. Biaya layan per produk (upah langsung + alokasi pool + bertarif): ponsel 16.152.256 + 24.590.268 + 733.365 = 41.475.890; televisi dan audio 20.799.772 + 39.417.577 + 1.047.180 = 61.264.528; peralatan rumah tangga 31.998.563 + 55.578.979 + 1.661.181 = 89.238.723; komputer dan aksesoris 5.206.576 + 11.003.585 + 251.966 = 16.462.127.

| Aktivitas Februari | Jam tersedia | Unit ditangani | Jam alat | Jam orang | Rasio alat | Rasio unit | Rasio orang | Utilisasi |
|---|---|---|---|---|---|---|---|---|
| terima | 182,4 | 2.734,465102 | 66,300932 | 190,685504 | 0,363492 | 0,936974 | 0,496577 | 0,936974 |
| simpan | 192 | 2.744,506582 | 46,4789 | 76,803814 | 0,242078 | 0,714715 | 0,20001 | 0,714715 |
| ambil dan kemas | 345,6 | 2.610,9 | 100,6929 | 255,7485 | 0,291357 | 0,981128 | 0,333006 | 0,981128 |
| muat dan kirim | 182,4 | 2.610,9 | 74,5839 | 185,3874 | 0,408903 | 0,894634 | 0,48278 | 0,894634 |
| retur | 192 | 20,08296 | 0 | 8,132463 | 0 | 0,052299 | 0,042357 | 0,052299 |

Utilisasi penentu 0,981128, ruang 0,450985, faktor serap = min(1; 0,981128 ÷ 0,85) = 1.

| Pool Februari | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian bertarif |
|---|---|---|---|---|---|
| SDM tidak langsung | 18.697.770 | 3.739.554 | 14.958.216 | 14.958.216 | 0 |
| staf gudang dan toko | 42.640.640 | 0 | 42.640.640 | 42.640.640 | 0 |
| penyusutan | 6.000.000 | 0 | 6.000.000 | 6.000.000 | 0 |
| listrik | 18.180.432 | 7.272.173 | 10.908.259 | 10.908.259 | 2.618.497 |
| air dan utilitas | 3.030.072 | 1.515.036 | 1.515.036 | 1.515.036 | 436.416 |
| pemeliharaan alat | 5.050.120 | 2.020.048 | 3.030.072 | 3.030.072 | 1.163.776 |
| pemeliharaan bangunan | 6.060.144 | 0 | 6.060.144 | 6.060.144 | 0 |
| keamanan dan kebersihan | 15.150.360 | 0 | 15.150.360 | 15.150.360 | 0 |
| mutu dan opname | 4.040.096 | 0 | 4.040.096 | 4.040.096 | 0 |
| asuransi persediaan | 12.120.288 | 0 | 12.120.288 | 12.120.288 | 0 |

Beban kapasitas menganggur 0. Biaya layan per produk (upah langsung + alokasi pool + bertarif): ponsel 18.369.665 + 26.596.847 + 922.182 = 45.888.694; televisi dan audio 21.081.312 + 38.961.979 + 1.169.925 = 61.213.216; peralatan rumah tangga 32.194.828 + 54.587.273 + 1.847.853 = 88.629.954; komputer dan aksesoris 5.207.916 + 10.823.824 + 278.730 = 16.310.469.

| Aktivitas Maret | Jam tersedia | Unit ditangani | Jam alat | Jam orang | Rasio alat | Rasio unit | Rasio orang | Utilisasi |
|---|---|---|---|---|---|---|---|---|
| terima | 197,6 | 1.952,683633 | 48,342491 | 139,070029 | 0,244648 | 0,617625 | 0,334303 | 0,617625 |
| simpan | 208 | 1.961,574463 | 33,966136 | 56,188513 | 0,163299 | 0,471532 | 0,135069 | 0,471532 |
| ambil dan kemas | 374,4 | 2.306,34 | 88,8129 | 225,5733 | 0,237214 | 0,800012 | 0,271122 | 0,800012 |
| muat dan kirim | 197,6 | 2.306,34 | 65,7495 | 163,4634 | 0,33274 | 0,729485 | 0,392941 | 0,729485 |
| retur | 208 | 17,78166 | 0 | 7,19577 | 0 | 0,042744 | 0,034595 | 0,042744 |

Utilisasi penentu 0,800012, ruang 0,39263, faktor serap = min(1; 0,800012 ÷ 0,85) = 0,941191.

| Pool Maret | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian bertarif |
|---|---|---|---|---|---|
| SDM tidak langsung | 18.697.770 | 3.739.554 | 14.958.216 | 14.078.541 | 0 |
| staf gudang dan toko | 42.640.640 | 0 | 42.640.640 | 40.132.994 | 0 |
| penyusutan | 6.000.000 | 0 | 6.000.000 | 5.647.147 | 0 |
| listrik | 18.271.334 | 7.308.534 | 10.962.800 | 10.318.091 | 2.163.975 |
| air dan utilitas | 3.045.222 | 1.522.611 | 1.522.611 | 1.433.068 | 360.662 |
| pemeliharaan alat | 5.075.371 | 2.030.148 | 3.045.222 | 2.866.136 | 961.767 |
| pemeliharaan bangunan | 6.090.445 | 0 | 6.090.445 | 5.732.273 | 0 |
| keamanan dan kebersihan | 15.226.112 | 0 | 15.226.112 | 14.330.682 | 0 |
| mutu dan opname | 4.060.296 | 0 | 4.060.296 | 3.821.515 | 0 |
| asuransi persediaan | 12.180.889 | 0 | 12.180.889 | 11.464.545 | 0 |

Beban kapasitas menganggur 6.862.241. Biaya layan per produk (upah langsung + alokasi pool + bertarif): ponsel 17.495.922 + 25.005.408 + 753.013 = 43.254.343; televisi dan audio 21.092.393 + 37.918.691 + 1.004.823 = 60.015.907; peralatan rumah tangga 30.385.136 + 50.973.205 + 1.488.586 = 82.846.927; komputer dan aksesoris 5.240.079 + 10.528.535 + 239.982 = 16.008.596.

## 8. SDM (K-50..K-58)

| Kelompok Januari | Orang | Dasar upah | Gaji | Upah harian+borongan | THR | Bonus | BPJS | Jumlah |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 10 | 4.725.000 | 51.975.000 | 9.468.767 | 3.937.500 | 3.937.500 | 4.838.400 | 74.157.167 |
| TIDAK_LANGSUNG | 3 | 4.725.000 | 14.883.750 | 0 | 1.181.250 | 1.181.250 | 1.451.520 | 18.697.770 |
| STAF_PABRIK | 4 | 8.400.000 | 33.600.000 | 0 | 2.800.000 | 2.800.000 | 3.440.640 | 42.640.640 |
| JUAL | 70,694277 | 5.250.000 | 371.144.957 | 0 | 30.928.746 | 30.928.746 | 38.005.244 | 471.007.693 |
| UMUM | 8 | 10.500.000 | 84.000.000 | 0 | 7.000.000 | 7.000.000 | 8.521.600 | 106.521.600 |

| Kelompok Februari | Orang | Dasar upah | Gaji | Upah harian+borongan | THR | Bonus | BPJS | Jumlah |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 10 | 4.725.000 | 51.975.000 | 12.165.321 | 3.937.500 | 3.937.500 | 4.838.400 | 76.853.721 |
| TIDAK_LANGSUNG | 3 | 4.725.000 | 14.883.750 | 0 | 1.181.250 | 1.181.250 | 1.451.520 | 18.697.770 |
| STAF_PABRIK | 4 | 8.400.000 | 33.600.000 | 0 | 2.800.000 | 2.800.000 | 3.440.640 | 42.640.640 |
| JUAL | 70,90487 | 5.250.000 | 372.250.567 | 0 | 31.020.881 | 31.020.881 | 38.118.458 | 472.410.786 |
| UMUM | 8 | 10.500.000 | 84.000.000 | 0 | 7.000.000 | 7.000.000 | 8.521.600 | 106.521.600 |

| Kelompok Maret | Orang | Dasar upah | Gaji | Upah harian+borongan | THR | Bonus | BPJS | Jumlah |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 10 | 4.725.000 | 51.975.000 | 9.525.130 | 3.937.500 | 3.937.500 | 4.838.400 | 74.213.530 |
| TIDAK_LANGSUNG | 3 | 4.725.000 | 14.883.750 | 0 | 1.181.250 | 1.181.250 | 1.451.520 | 18.697.770 |
| STAF_PABRIK | 4 | 8.400.000 | 33.600.000 | 0 | 2.800.000 | 2.800.000 | 3.440.640 | 42.640.640 |
| JUAL | 70,33272 | 5.250.000 | 369.246.778 | 0 | 30.770.565 | 30.770.565 | 37.810.870 | 468.598.778 |
| UMUM | 8 | 10.500.000 | 84.000.000 | 0 | 7.000.000 | 7.000.000 | 8.521.600 | 106.521.600 |

## 9. Laporan per bulan

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Pendapatan neto barang | 9.409.022.796 | 9.575.782.875 | 8.348.732.111 |
| Pendapatan jasa | 231.139.000 | 241.508.250 | 213.336.450 |
| **Pendapatan bersih** | 9.640.161.796 | 9.817.291.125 | 8.562.068.561 |
| HPP barang | 8.009.468.756 | 8.139.222.783 | 7.131.969.095 |
| Biaya gudang dan layan | 208.441.269 | 212.042.333 | 202.125.773 |
| Menganggur | 0 | 0 | 6.862.241 |
| Barang rusak retur | 24.325.139 | 24.618.204 | 21.655.386 |
| Susut | 16.068.279 | 11.971.179 | 12.381.308 |
| Penghapusan | 6.929.698 | 5.036.799 | 5.262.543 |
| Beban NRV | -1.377.786 | 3.290.035 | -2.036.318 |
| Klaim ditolak | 7.047.496 | 11.741.726 | 9.476.963 |
| − Insentif | 89.636.800 | 93.677.400 | 82.832.400 |
| − Klaim barang rusak | 18.699.898 | 18.897.719 | 16.600.700 |
| Beban pokok jasa | 66.733.952 | 70.146.106 | 62.273.421 |
| **Beban pokok penjualan** | 8.229.300.103 | 8.365.494.047 | 7.350.537.312 |
| Laba kotor | 1.410.861.693 | 1.451.797.078 | 1.211.531.250 |
| Promosi | 90.360.000 | 90.902.160 | 91.356.671 |
| SDM JUAL | 471.007.693 | 472.410.786 | 468.598.778 |
| Penyusutan JUAL | 2.000.000 | 29.683.147 | 27.683.147 |
| Beban kerugian piutang | 926.951 | 650.730 | -1.177.141 |
| Biaya kirim engine | 32.423.174 | 33.894.322 | 29.970.429 |
| MDR | 82.183.795 | 82.936.543 | 73.348.159 |
| Subsidi cicilan | 157.976.000 | 165.600.000 | 144.855.000 |
| Garansi | 7.575.000 | 8.250.000 | 6.600.000 |
| **Beban penjualan** | 844.452.613 | 884.327.688 | 841.235.043 |
| Beban umum tunai | 37.650.000 | 37.875.900 | 38.065.280 |
| SDM UMUM | 106.521.600 | 106.521.600 | 106.521.600 |
| Penyusutan UMUM | 1.000.000 | 1.000.000 | 1.000.000 |
| Imbalan kerja | 4.000.000 | 4.000.000 | 4.000.000 |
| Amortisasi prepaid | 1.500.000 | 1.500.000 | 1.500.000 |
| **Beban umum** | 150.671.600 | 150.897.500 | 151.086.880 |
| Laba pelepasan | 0 | 0 | 10.000.000 |
| Lain-lain input | 0 | 1.000.000 | 0 |
| − Provisi | 2.000.000 | 2.000.000 | 2.000.000 |
| **Lain-lain** | -2.000.000 | -1.000.000 | 8.000.000 |
| **Laba usaha** | 413.737.480 | 415.571.889 | 227.209.327 |
| Penyusutan total | 9.000.000 | 36.683.147 | 34.683.147 |
| EBITDA | 422.737.480 | 452.255.036 | 261.892.474 |
| Bunga kredit investasi | 3.000.000 | 2.900.000 | 2.800.000 |
| Bunga rekening koran | 1.250.000 | 0 | 0 |
| Bunga sewa | 0 | 0 | 5.113.955 |
| Bunga pembiayaan stok | 10.131.500 | 8.866.242 | 8.853.242 |
| − Pendapatan bunga | 300.000 | 300.000 | 300.000 |
| **Beban keuangan** | 14.081.500 | 11.466.242 | 16.467.198 |
| **Laba sebelum pajak** | 399.655.980 | 404.105.647 | 210.742.129 |
| PKP kumulatif | 401.655.980 | 807.761.627 | 1.020.503.757 |
| PPh tahun berjalan | 88.364.316 | 177.707.558 | 224.510.826 |
| Beban pajak kini | 88.364.316 | 89.343.242 | 46.803.268 |
| Beban pajak tangguhan | 0 | -2.000.000 | 3.000.000 |
| **Laba bersih** | 311.291.664 | 316.762.405 | 160.938.861 |
| OCI | 0 | 0 | -6.000.000 |
| PPN keluaran | 1.060.417.798 | 1.079.902.024 | 941.827.542 |
| Dasar non-bahan | 475.113.660 | 487.309.127 | 451.631.613 |
| Pembelian barang | 6.077.538.038 | 8.597.125.618 | 6.315.894.800 |
| Belanja modal | 100.000.000 | 250.000.000 | 0 |
| PPN masukan | 695.202.102 | 975.448.431 | 707.206.510 |
| Setoran PPN | 180.000.000 | 365.215.695 | 104.453.593 |
| Saldo PPN | 365.215.695 | 104.453.593 | 234.621.032 |
| Utang PPh | 28.364.316 | 57.707.558 | 44.510.826 |

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Piutang usaha | 2.143.344.321 | 2.440.454.498 | 1.893.951.851 |
| − CKPN | 4.376.951 | 5.027.681 | 3.850.539 |
| Persediaan bruto | 7.070.319.031 | 7.191.317.651 | 6.070.257.034 |
| − Penyisihan | 12.939.794 | 16.229.829 | 14.193.511 |
| Piutang distributor | 308.174.453 | 591.479.294 | 491.529.445 |
| Uang muka distributor | 150.000.000 | 250.000.000 | 100.000.000 |
| Uang muka pemasok | 12.000.000 | 12.000.000 | 8.000.000 |
| Prepaid | 16.500.000 | 15.000.000 | 13.500.000 |
| **Aset modal kerja** | 9.683.021.059 | 10.478.993.934 | 8.559.194.279 |
| Utang usaha | 6.496.103.964 | 10.173.777.049 | 6.750.876.587 |
| Utang lain-lain | 338.556.799 | 384.452.093 | 321.823.946 |
| Uang muka pelanggan | 40.000.000 | 70.000.000 | 30.000.000 |
| Akrual | 16.870.273 | 18.879.661 | 17.016.347 |
| Utang THR | 424.972.496 | 470.912.127 | 0 |
| Utang gaji | 91.140.722 | 101.584.757 | 90.843.655 |
| Utang BPJS | 18.147.550 | 20.132.364 | 18.084.848 |
| Utang bonus | 45.847.496 | 91.787.127 | 137.476.442 |
| Liabilitas imbalan | 104.000.000 | 102.000.000 | 112.000.000 |
| Utang PPh | 28.364.316 | 57.707.558 | 44.510.826 |
| Saldo PPN | 365.215.695 | 104.453.593 | 234.621.032 |
| Provisi | 7.000.000 | 9.000.000 | 8.000.000 |
| Utang pembiayaan | 1.063.949.032 | 1.062.389.090 | 915.519.418 |
| **Liabilitas modal kerja** | 9.040.168.342 | 12.667.075.418 | 8.680.773.101 |
| Kas | 2.628.731.851 | 5.526.111.605 | 3.362.344.905 |
| Nilai buku aset tetap | 513.000.000 | 848.666.667 | 696.333.333 |
| AdP | 100.000.000 | 0 | 0 |
| Aset hak guna | 0 | 514.045.715 | 491.695.901 |
| Pajak tangguhan | 10.000.000 | 12.000.000 | 9.000.000 |
| **Jumlah aset** | 12.934.752.911 | 17.379.817.920 | 13.118.568.419 |
| Kredit investasi | 290.000.000 | 280.000.000 | 270.000.000 |
| Rekening koran | 0 | 0 | 0 |
| Liabilitas sewa | 0 | 511.395.528 | 491.509.484 |
| **Jumlah liabilitas** | 9.330.168.342 | 13.458.470.946 | 9.442.282.584 |
| Modal | 2.500.000.000 | 2.500.000.000 | 2.500.000.000 |
| Saldo laba | 1.104.584.568 | 1.421.346.973 | 1.182.285.834 |
| Akumulasi OCI | 0 | 0 | -6.000.000 |
| **Ekuitas** | 3.604.584.568 | 3.921.346.973 | 3.676.285.834 |
| Aset − liabilitas − ekuitas | 0 | 0 | 0 |

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Laba bersih | 311.291.664 | 316.762.405 | 160.938.861 |
| + Penyusutan | 9.000.000 | 36.683.147 | 34.683.147 |
| + Pajak tangguhan | 0 | -2.000.000 | 3.000.000 |
| − Laba pelepasan | 0 | 0 | 10.000.000 |
| − Kenaikan aset MK | -1.403.811.361 | 795.972.874 | -1.919.799.655 |
| + Kenaikan liabilitas MK | -1.885.371.174 | 3.626.907.076 | -3.986.302.317 |
| − Pengukuran kembali | 0 | 0 | 6.000.000 |
| **Arus kas operasi** | -161.268.149 | 3.182.379.753 | -1.883.880.655 |
| Hasil pelepasan | 0 | 0 | 150.000.000 |
| − Belanja modal | 100.000.000 | 250.000.000 | 0 |
| **Arus kas investasi** | -100.000.000 | -250.000.000 | 150.000.000 |
| − Angsuran | 10.000.000 | 10.000.000 | 10.000.000 |
| − Pokok sewa | 0 | 25.000.000 | 19.886.045 |
| − Dividen | 0 | 0 | 400.000.000 |
| **Pendanaan sebelum revolver** | -10.000.000 | -35.000.000 | -429.886.045 |
| Kas sebelum revolver | 2.728.731.851 | 5.526.111.605 | 3.362.344.905 |
| Revolver (tarik + / lunas −) | -100.000.000 | 0 | 0 |
| **Arus kas pendanaan** | -110.000.000 | -35.000.000 | -429.886.045 |
| Kas awal | 3.000.000.000 | 2.628.731.851 | 5.526.111.605 |
| **Kas akhir** | 2.628.731.851 | 5.526.111.605 | 3.362.344.905 |
| Kas metode langsung (pemeriksaan) | 2.628.731.851 | 5.526.111.605 | 3.362.344.905 |

Sewa toko baru: nilai kini awal = 25.000.000 × anuitas di muka 24 bulan pada 1% = 536.395.528; penyusutan hak guna 22.349.814 per bulan.

## 10. Pemeriksaan sendiri

Semua butir pemeriksaan di `hitung.py` (neraca pembuka seimbang, tb_awal nol, aset = liabilitas + ekuitas, kas tidak langsung = kas langsung, kas awal + arus kas bersih = kas akhir, mutasi unit, saldo Rp = stok × biaya rata-rata, target stok tercapai, garansi = unit servis × biaya kirim, rabat dan klaim per distributor, pool = alokasi + menganggur, alokasi bertarif, upah langsung, mutasi aset tetap) bernilai nol persis dalam pecahan. Neraca saldo dari baris `AKUN:` (tanpa `SALDO_LABA` dan `IDLE`) + saldo laba pembuka − dividen = nol tiap bulan. Kontrol O.2: jumlah akun neraca termasuk `SALDO_LABA` nol tiap bulan; jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE`.
