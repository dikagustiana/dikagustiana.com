# KUNCI PRD-13: skenario rekaan pengolah benih (REKAAN)

Semua angka di berkas ini REKAAN. Dihitung tangan (skrip aritmetika penyusun kunci, pecahan penuh) dari `KEBIJAKAN.md` PRD-13 dan `masukan/` apa adanya, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma adalah desimal, titik pemisah ribuan. Skrip: `/home/claude/skenario_prd13/kunci/hitung.py`, `tulis.py`, `kunci_md.py`.

## 1. Cerita bisnis

Sebuah pengolah benih rekaan membeli calon benih basah dari **penangkar kontrak** (harga kontrak, sebanyak kg calon benih dari luas yang lolos sertifikasi) dan dari **petani dan pengepul** (harga harian per kg basah, dipakai apa adanya). Calon benih dikeringkan, disortasi, diberi perlakuan, dikemas, disimpan, lalu dijual dalam empat produk: **benih padi dan jagung**, **benih kedelai dan hortikultura**, **komoditas kering asalan** (hasil sortasi yang dijual ke pabrik pakan), dan **produk kemasan eceran** (dibeli jadi, tanpa susut proses). Kanal: kios tani, distributor cabang (komisi 2%), pabrik pakan dan industri (jasa angkut pihak ketiga penuh).

Januari dan Februari ramai musim tanam: utilisasi gudang di atas kapasitas normal 85%, jadi faktor serap 1. Maret sepi untuk benih: utilisasi penentu turun ke sekitar 75%, faktor serap di bawah 1, timbul beban kapasitas menganggur. Mesin pengering baru dibelanjakan Januari dan Februari dan siap pakai Februari; sewa gudang cabang mulai Februari; kendaraan lama dilepas Maret dengan laba; THR dan dividen dibayar Maret. Saldo rekening koran pembuka dilunasi Januari. Saldo PPN bertanda akhir bulan: Januari 5.078.835; Februari 1.826.479; Maret 23.538.747 (positif kurang bayar, disetor bulan berikutnya).

## 2. Angka masukan dalam bahasa biasa

### Kalender dan indeks (K-05, K-07)
| Bulan | Hari kalender | Libur | Hari kerja | Inflasi | Indeks inflasi | Kenaikan upah | Indeks upah |
|---|---|---|---|---|---|---|---|
| Januari | 31 | 5 | 26 | 0,4% | 1,004 | 5% | 1,05 |
| Februari | 28 | 4 | 24 | 0,6% | 1,010024 | 0% | 1,05 |
| Maret | 31 | 5 | 26 | 0,5% | 1,015074 | 0% | 1,05 |

Semua input skenario (L1.17) kosong; tidak ada valuta asing.

### Penjualan (K-10..K-14)
| Produk | Kanal | Permintaan Jan / Feb / Mar (kg) | Pemenuhan | Harga daftar Jan / Feb / Mar | Diskon | Retur |
|---|---|---|---|---|---|---|
| benih padi dan jagung | kios tani | 30.000 / 34.000 / 18.000 | 98% | 18.000 / 18.000 / 18.000 | 2% | 3% |
| benih padi dan jagung | distributor cabang | 45.000 / 50.000 / 27.000 | 97% | 16.500 / 16.500 / 16.500 | 5% | 2% |
| benih kedelai dan hortikultura | kios tani | 8.000 / 9.000 / 6.000 | 97% | 32.000 / 32.000 / 32.000 | 2% | 3% |
| benih kedelai dan hortikultura | distributor cabang | 10.000 / 11.000 / 7.000 | 96% | 29.500 / 29.500 / 29.500 | 5% | 2% |
| komoditas kering asalan | pabrik pakan dan industri | 150.000 / 140.000 / 150.000 | 99% | 7.800 / 8.000 / 7.700 | 0,5% | 0,5% |
| produk kemasan eceran | kios tani | 2.000 / 2.200 / 1.600 | 98% | 48.000 / 48.000 / 48.000 | 2% | 2% |
| produk kemasan eceran | distributor cabang | 1.500 / 1.600 / 1.200 | 98% | 44.000 / 44.000 / 44.000 | 5% | 1% |

Porsi retur lolos uji daya kecambah (kembali ke stok): benih padi dan jagung 60%; benih kedelai dan hortikultura 50%; komoditas kering asalan 80%; produk kemasan eceran 70%. Promo kosong.

### Pengiriman (K-15a)
| Kanal | Kg per titik antar | Porsi armada sendiri | Titik antar per trip | Kapasitas muat | Km per trip | Liter per km | Perawatan per km | Tol per trip | Tarif jasa angkut per kg | Komisi saluran |
|---|---|---|---|---|---|---|---|---|---|---|
| kios tani | 500 | 100% | 4 | 4.000 | 90 | 0,12 | 700 | 0 | 0 | 0% |
| distributor cabang | 3.000 | 50% | 1 | 8.000 | 140 | 0,16 | 900 | 60.000 | 220 | 2% |
| pabrik pakan dan industri | 10.000 | 0% | 0 | 0 | 0 | 0 | 0 | 0 | 120 | 0% |

Harga BBM Rp 10.000 per liter (diindeks inflasi, seperti perawatan per km).

### Kapasitas (K-20..K-22)
| Aktivitas | Basis upah | Shift | Jam/shift | Lini | Henti | Kap. kg/jam/lini | Orang/lini | Bobot masuk / keluar / retur | Tarif borongan |
|---|---|---|---|---|---|---|---|---|---|
| terima | BORONG | 1 | 8 | 2 | 5% | 850 | 3 | 1 / 0 / 0 | 15 |
| simpan | BULANAN | 1 | 8 | 1 | 0% | 1.650 | 3 | 1 / 0 / 0,5 | 0 |
| ambil dan kemas | JAM | 1 | 8 | 2 | 10% | 750 | 4 | 0 / 1 / 0 | 0 |
| muat dan kirim | JAM | 1 | 8 | 2 | 5% | 700 | 4 | 0 / 1 / 0 | 0 |
| retur | JAM | 1 | 8 | 1 | 0% | 50 | 1 | 0 / 0 / 1 | 0 |

| Produk | terima: jam alat / jam orang per kg | simpan: jam alat / jam orang per kg | ambil dan kemas: jam alat / jam orang per kg | muat dan kirim: jam alat / jam orang per kg | retur: jam alat / jam orang per kg |
|---|---|---|---|---|---|
| benih padi dan jagung | 0,0011 / 0,003 | 0,0005 / 0,0012 | 0,0012 / 0,0035 | 0,001 / 0,003 | 0 / 0,04 |
| benih kedelai dan hortikultura | 0,0013 / 0,0035 | 0,0006 / 0,0015 | 0,0014 / 0,0043 | 0,0011 / 0,0035 | 0 / 0,05 |
| komoditas kering asalan | 0,001 / 0,0025 | 0,0004 / 0,001 | 0,0009 / 0,0026 | 0,0009 / 0,0025 | 0 / 0,03 |
| produk kemasan eceran | 0,0015 / 0,004 | 0,0006 / 0,0015 | 0,0026 / 0,0078 | 0,0012 / 0,004 | 0 / 0,05 |

Kapasitas normal 85%. Ruang simpan kosong (utilisasi ruang nol). Tarif jam harian Rp 18.000.

### Pembelian, proses, persediaan (K-24..K-28c)
| Produk | Tunggu + siklus + pengaman dasar | Stok tambahan J/F/M | Rusak + kurang terima | Kadar air awal → akhir | Rendemen sortasi | Opname | Hapus | Kemasan + angkut pindah | Energi + perlakuan |
|---|---|---|---|---|---|---|---|---|---|
| benih padi dan jagung | 10 + 7 + 7 | 0 / 5 / 0 | 0,5% + 0,3% | 22% → 11% | 90% | 0,2% | 0,4% | 350 + 120 | 250 + 450 |
| benih kedelai dan hortikultura | 14 + 14 + 10 | 0 / 3 / 0 | 0,6% + 0,3% | 18% → 10% | 85% | 0,2% | 0,6% | 500 + 150 | 300 + 700 |
| komoditas kering asalan | 3 + 3 + 3 | 0 / 0 / 0 | 0,4% + 0,6% | 25% → 15% | 97% | 0,5% | 0,2% | 60 + 80 | 180 + 0 |
| produk kemasan eceran | 7 + 7 + 5 | 0 / 0 / 0 | 0,2% + 0,1% | 10% → 10% | 100% | 0,1% | 0,5% | 1.800 + 100 | 0 + 0 |

| Produk | Luas kontrak J/F/M (ha) | Luas lolos J/F/M | Hasil/ha | Harga kontrak | Harga harian J/F/M | Kadar air terima / standar |
|---|---|---|---|---|---|---|
| benih padi dan jagung | 15 / 18 / 10 | 13 / 16 / 9 | 5.000 | 7.800 | 7.000 / 7.200 / 6.900 | 22% / 12% |
| benih kedelai dan hortikultura | 4 / 5 / 3 | 3,6 / 4,5 / 2,7 | 2.000 | 13.000 | 12.000 / 12.000 / 12.000 | 18% / 11% |
| komoditas kering asalan | 0 / 0 / 0 | 0 / 0 / 0 | 0 | 0 | 4.600 / 4.800 / 4.500 | 25% / 15% |
| produk kemasan eceran | 0 / 0 / 0 | 0 / 0 / 0 | 0 | 0 | 21.000 / 21.000 / 21.000 | 10% / 10% |

| Produk | Lewat umur | Daya kecambah uji / minimum | Potongan NRV | Stok awal (kg) | Saldo awal Rp | Penyisihan awal |
|---|---|---|---|---|---|---|
| benih padi dan jagung | 3% | 84% / 85% | 50% | 62.000 | 706.800.000 | 14.840.000 |
| benih kedelai dan hortikultura | 5% | 78% / 80% | 60% | 24.000 | 458.400.000 | 20.630.000 |
| komoditas kering asalan | 0% | 0% / 0% | 20% | 42.000 | 268.800.000 | 0 |
| produk kemasan eceran | 4% | 88% / 85% | 50% | 2.600 | 60.840.000 | 1.220.000 |

Uang muka penangkar kontrak (saldo akhir): uang muka kontrak 250 / 300 / 150 juta + benih sumber 2.000 / 2.500 / 1.000 kg × Rp 12.000; petani dan pengepul 20 juta tiap bulan. Saldo awal 200 juta dan 15 juta. Rabat, kompensasi, insentif, klaim rusak, persen ditolak, hari tagih klaim, dan pembiayaan persediaan kosong.

### Pool gudang (K-29..K-32)
| Pool | Dasar (harga Des 2026) | Tarif per jam alat | Porsi variabel | Basis |
|---|---|---|---|---|
| SDM tidak langsung | dihitung | - | 20% | jam orang |
| staf gudang dan toko | dihitung | - | 0% | jam orang |
| penyusutan | dihitung | - | 0% | jam alat |
| listrik | 18.000.000 | 3.000 | 40% | jam alat |
| air dan utilitas | 3.000.000 | 300 | 50% | jam alat |
| pemeliharaan alat | 9.000.000 | 1.500 | 40% | jam alat |
| pemeliharaan bangunan | 6.000.000 | - | 0% | luas |
| keamanan dan kebersihan | 10.000.000 | - | 0% | luas |
| mutu dan opname | 8.000.000 | - | 0% | unit terjual |
| asuransi persediaan | 4.000.000 | - | 0% | luas |

Luas per produk: benih padi dan jagung 600; benih kedelai dan hortikultura 300; komoditas kering asalan 1.200; produk kemasan eceran 100. Porsi biaya bersama 1.

### Lapis umum
| Kelompok | Orang | Gaji pokok + tunjangan | Lembur |
|---|---|---|---|
| LANGSUNG | 14 | 4.500.000 | 10% |
| TIDAK_LANGSUNG | 4 | 4.500.000 | 5% |
| STAF_PABRIK | 4 | 8.000.000 | 0% |
| JUAL | 8 | 5.000.000 | 0% |
| UMUM | 7 | 10.000.000 | 0% |

THR bulan 3, bonus bulan 12, faktor 1. BPJS: Kes 4% (batas 12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10 jt). Hari gaji belum dibayar 5, BPJS 10, akrual 5, DSO kios 21 / distributor 30 / pabrik pakan 14, DPO bahan 14, DPO lain 20. PPN 11%, porsi PPN masukan 30%, porsi kena PPN kios 10% / distributor 10% / pabrik pakan 50%. PPh 22%, koreksi fiskal 2 juta per bulan, PPh 25 Rp 30 juta per bulan. Pajak tangguhan saldo 10 / 12 / 9 juta (awal 10 juta).
Beban umum dasar per bulan: sewa kantor 12 jt, telepon dan internet 2 jt, ATK 1,5 jt, jasa profesional 10 jt, TI 4 jt; promosi 20 jt. Aset: rak dan alat angkut (720 jt, akum 360 jt, 120 bln), mesin pengering baru (capex 150 jt Jan + 350 jt Feb, siap Feb, 60 bln, sisa 30 jt), kendaraan lama (240 jt, akum 96 jt, 96 bln, sisa 48 jt, dilepas Mar Rp 150 jt), peralatan kantor (36 jt, akum 18 jt, 36 bln). Sewa gudang cabang 12 jt/bln di muka mulai Feb, 24 bln, 12%. Prepaid awal 6 jt (÷ 12), bayar 12 jt Jan (12 bln). Provisi beban 2 jt/bln, pakai 3 jt Mar. Kredit investasi 300 jt (12%, angsuran 10 jt/bln); rekening koran 100 jt (15%, plafon 1,5 M, kas minimum 400 jt). Imbalan kerja 4 jt/bln, pesangon 6 jt Feb, pengukuran kembali 6 jt Mar. Pendapatan bunga 0,3 jt/bln, lain-lain 1 jt Feb, dividen 150 jt Mar.

## 3. Langkah hitung per bulan
### Januari 2027 (hari kalender 31, hari kerja 26, indeks inflasi 1,004, indeks upah 1,05)

**Penjualan (K-10..K-14).**
| Produk × kanal | Volume = minta × pemenuhan | Kotor = vol × harga | Potongan | Retur | Neto | Kg retur |
|---|---|---|---|---|---|---|
| benih padi dan jagung × kios tani | 30.000 × 0,98 = 29.400 | 29.400 × 18.000 = 529.200.000 | 529.200.000 × 2% = 10.584.000 | (529.200.000 − 10.584.000) × 3% = 15.558.480 | 503.057.520 | 882 |
| benih padi dan jagung × distributor cabang | 45.000 × 0,97 = 43.650 | 43.650 × 16.500 = 720.225.000 | 720.225.000 × 5% = 36.011.250 | (720.225.000 − 36.011.250) × 2% = 13.684.275 | 670.529.475 | 873 |
| benih kedelai dan hortikultura × kios tani | 8.000 × 0,97 = 7.760 | 7.760 × 32.000 = 248.320.000 | 248.320.000 × 2% = 4.966.400 | (248.320.000 − 4.966.400) × 3% = 7.300.608 | 236.052.992 | 232,8 |
| benih kedelai dan hortikultura × distributor cabang | 10.000 × 0,96 = 9.600 | 9.600 × 29.500 = 283.200.000 | 283.200.000 × 5% = 14.160.000 | (283.200.000 − 14.160.000) × 2% = 5.380.800 | 263.659.200 | 192 |
| komoditas kering asalan × pabrik pakan dan industri | 150.000 × 0,99 = 148.500 | 148.500 × 7.800 = 1.158.300.000 | 1.158.300.000 × 0,5% = 5.791.500 | (1.158.300.000 − 5.791.500) × 0,5% = 5.762.542 | 1.146.745.958 | 742,5 |
| produk kemasan eceran × kios tani | 2.000 × 0,98 = 1.960 | 1.960 × 48.000 = 94.080.000 | 94.080.000 × 2% = 1.881.600 | (94.080.000 − 1.881.600) × 2% = 1.843.968 | 90.354.432 | 39,2 |
| produk kemasan eceran × distributor cabang | 1.500 × 0,98 = 1.470 | 1.470 × 44.000 = 64.680.000 | 64.680.000 × 5% = 3.234.000 | (64.680.000 − 3.234.000) × 1% = 614.460 | 60.831.540 | 14,7 |

Pendapatan neto per kanal: kios tani 829.464.944; distributor cabang 995.020.215; pabrik pakan dan industri 1.146.745.958. **Pendapatan bersih (K-16) = 2.971.231.116.**

**Pengiriman dan biaya saluran (K-15, K-15a).**
| Kanal | Kg terkirim | Trip = max(titik×porsi÷titik/trip; kg×porsi÷muat) | Km | BBM | Perawatan | Tol | Jasa angkut | Biaya kirim | Biaya saluran |
|---|---|---|---|---|---|---|---|---|---|
| kios tani | 39.120 | max(19,56; 9,78) = 19,56 | 1760,4 | 2.120.929,92 | 1.237.209,12 | 0 | 0 | 3.358.139,04 | 0,00 |
| distributor cabang | 54.720 | max(9,12; 3,42) = 9,12 | 1276,8 | 2.051.051,52 | 1.153.716,48 | 547.200 | 6.019.200 | 9.771.168,00 | 19.900.404,30 |
| pabrik pakan dan industri | 148.500 | max(0; 0) = 0 | 0 | 0,00 | 0,00 | 0 | 17.820.000 | 17.820.000,00 | 0,00 |

**Susut proses, harga beli, pembelian, dan persediaan (K-24..K-28a).**
| Produk | Kg terjual / retur / retur layak | Susut opname / hapus | Target = jual berikut × hari ÷ D | Kebutuhan layak | Faktor terima = (1−selisih)(1−susut proses) | Kg dibeli | Stok akhir |
|---|---|---|---|---|---|---|---|
| benih padi dan jagung | 73.050 / 1.755 / 1.053 | 124 / 248 | 81.820 × 24 ÷ 31 = 63344,516129 | 73713,516129 | (1 − 0,008) × (1 − 0,211236) = 0,782454 | 94208,122752 | 63344,516129 |
| benih kedelai dan hortikultura | 17.360 / 424,8 / 212,4 | 48 / 144 | 19.290 × 38 ÷ 31 = 23645,806452 | 16985,406452 | (1 − 0,009) × (1 − 0,225556) = 0,767474 | 22131,559656 | 23645,806452 |
| komoditas kering asalan | 148.500 / 742,5 / 594 | 210 / 84 | 138.600 × 9 ÷ 31 = 40238,709677 | 146438,709677 | (1 − 0,01) × (1 − 0,144118) = 0,847324 | 172825,024438 | 40238,709677 |
| produk kemasan eceran | 3.430 / 53,9 / 37,73 | 2,6 / 13 | 3.724 × 19 ÷ 31 = 2282,451613 | 3090,321613 | (1 − 0,003) × (1 − 0) = 0,997 | 3099,620474 | 2282,451613 |

| Produk | Kg calon benih = luas lolos × hasil/ha | Porsi kontrak = min(1; calon ÷ dibeli) | Harga beli per kg basah = pk × kontrak + (1−pk) × harian | Harga perolehan (+ masuk + proses) | Nilai pembelian | Biaya proses | Klaim saat terima (kg diklaim × harga perolehan tanpa biaya proses) |
|---|---|---|---|---|---|---|---|
| benih padi dan jagung | 65.000 | 0,689962 | 0,689962 × 7.800 + 0,310038 × 7.000 = 7.551,97 | 7.551,97 + 470 + 700 = 8.721,97 | 755.734.676,96 | 65.945.685,93 | 753,664982 × 8.021,97 = 6.045.877,42 |
| benih kedelai dan hortikultura | 7.200 | 0,325327 | 0,325327 × 13.000 + 0,674673 × 12.000 = 12.325,33 | 12.325,33 + 650 + 1.000 = 13.975,33 | 287.164.229,65 | 22.131.559,66 | 199,184037 × 12.975,33 = 2.584.478,07 |
| komoditas kering asalan | 0 | 0 | 0 × 0 + 1 × 4.600 = 4.600,00 | 4.600,00 + 140 + 180 = 4.920,00 | 819.190.615,84 | 31.108.504,40 | 1728,250244 × 4.740,00 = 8.191.906,16 |
| produk kemasan eceran | 0 | 0 | 0 × 0 + 1 × 21.000 = 21.000,00 | 21.000,00 + 1.900 + 0 = 22.900,00 | 70.981.308,86 | 0,00 | 9,298861 × 22.900,00 = 212.943,93 |

| Produk (tampilan dan cek saja, tidak masuk rupiah) | Faktor setara kering | Harga per kg setara kering | Cek kadar air jual |
|---|---|---|---|
| benih padi dan jagung | 0,886364 | 7.830,21 | 0 |
| benih kedelai dan hortikultura | 0,921348 | 13.016,46 | 0 |
| komoditas kering asalan | 0,882353 | 5.213,33 | 0 |
| produk kemasan eceran | 1 | 21.000,00 | 0 |

| Produk | Biaya rata-rata = (saldo lalu + beli + proses − klaim) ÷ (stok lalu + layak) | HPP barang = (jual − retur) × rata | Rusak retur | Susut | Hapus | Saldo akhir | Porsi berisiko | Penyisihan = saldo × berisiko × NRV |
|---|---|---|---|---|---|---|---|---|
| benih padi dan jagung | (706.800.000 + 755.734.677 + 65.945.686 − 6.045.877) ÷ (62.000 + 73713,516129) = 11.218,00 | 799.787.447 | 7.875.037 | 1.391.032 | 2.782.064 | 710.598.904 | 0,041765 | 710.598.904 × 0,041765 × 50% = 14.838.977 |
| benih kedelai dan hortikultura | (458.400.000 + 287.164.230 + 22.131.560 − 2.584.478) ÷ (24.000 + 16985,406452) = 18.667,90 | 316.144.555 | 3.965.061 | 896.059 | 2.688.177 | 441.417.459 | 0,075 | 441.417.459 × 0,075 × 60% = 19.863.786 |
| komoditas kering asalan | (268.800.000 + 819.190.616 + 31.108.504 − 8.191.906) ÷ (42.000 + 146438,709677) = 5.895,32 | 871.078.310 | 875.456 | 1.238.018 | 495.207 | 237.220.224 | 0 | 237.220.224 × 0 × 20% = 0 |
| produk kemasan eceran | (60.840.000 + 70.981.309 + 0 − 212.944) ÷ (2.600 + 3090,321613) = 23.128,46 | 78.083.987 | 373.987 | 60.134 | 300.670 | 52.789.586 | 0,04 | 52.789.586 × 0,04 × 50% = 1.055.792 |

Beban penurunan nilai = 35.758.555 − 36.690.000 = -931.445. Persediaan bersih = 1.442.026.173 − 35.758.555 = 1.406.267.619. Uang muka penangkar: penangkar kontrak 250.000.000 + 2.000 × 12.000 = 274.000.000; petani dan pengepul 20.000.000 + 0 × 0 = 20.000.000.

**Kapasitas (K-20..K-22, K-31).**
| Aktivitas | Kg ditangani | Jam tersedia | Jam alat | Jam orang | Rasio jam alat / kg / jam orang | Utilisasi |
|---|---|---|---|---|---|---|
| terima | 292264,327321 | 395,2 | 309,874418 | 804,54587 | 0,784095 / 0,870041 / 0,644668 | 0,870041 |
| simpan | 293752,427321 | 208 | 132,103639 | 325,504817 | 0,635114 / 0,855922 / 0,521642 | 0,855922 |
| ambil dan kemas | 242.340 | 374,4 | 254,532 | 743,177 | 0,67984 / 0,863034 / 0,446621 | 0,863034 |
| muat dan kirim | 242.340 | 395,2 | 229,912 | 664,88 | 0,581761 / 0,876012 / 0,399567 | 0,876012 |
| retur | 2976,2 | 208 | 0 | 116,41 | 0 / 0,286173 / 0,559663 | 0,559663 |

Utilisasi penentu 0,876012; faktor serap = min(1; 0,876012 ÷ 0,85) = 1. Jam alat total 926,422057, jam orang total 2654,517687.

**SDM (K-50..K-58).**
| Kelompok | Dasar upah | Gaji | Upah harian + borongan | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.725.000 | 72.765.000 | 33.415.589 | 5.512.500 | 5.512.500 | 6.773.760,00 | 123.979.349,46 | 17.125.901,53 | 2.185.083,87 | 39.262.500 |
| TIDAK_LANGSUNG | 4.725.000 | 19.845.000 | 0 | 1.575.000 | 1.575.000 | 1.935.360,00 | 24.930.360,00 | 3.200.806,45 | 624.309,68 | 11.700.000 |
| STAF_PABRIK | 8.400.000 | 33.600.000 | 0 | 2.800.000 | 2.800.000 | 3.440.640,00 | 42.640.640,00 | 5.419.354,84 | 1.109.883,87 | 26.800.000 |
| JUAL | 5.250.000 | 42.000.000 | 0 | 3.500.000 | 3.500.000 | 4.300.800,00 | 53.300.800,00 | 6.774.193,55 | 1.387.354,84 | 54.125.000 |
| UMUM | 10.500.000 | 73.500.000 | 0 | 6.125.000 | 6.125.000 | 7.456.400,00 | 93.206.400,00 | 11.854.838,71 | 2.405.290,32 | 51.125.000 |

Upah harian = jam orang aktivitas JAM 1524,467 × 18.000 × 1,05 = 28.812.426,30; borongan = kg terima 292264,327321 × 15 × 1,05 = 4.603.163,16.

**Pool, alokasi, upah layan (K-29..K-34).**
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian bertarif |
|---|---|---|---|---|---|
| SDM tidak langsung | 24.930.360,00 | 4.986.072,00 | 19.944.288,00 | 19.944.288,00 | 0,00 |
| staf gudang dan toko | 42.640.640,00 | 0,00 | 42.640.640,00 | 42.640.640,00 | 0,00 |
| penyusutan | 6.000.000,00 | 0,00 | 6.000.000,00 | 6.000.000,00 | 0,00 |
| listrik | 18.072.000,00 | 7.228.800,00 | 10.843.200,00 | 10.843.200,00 | 2.790.383,24 |
| air dan utilitas | 3.012.000,00 | 1.506.000,00 | 1.506.000,00 | 1.506.000,00 | 279.038,32 |
| pemeliharaan alat | 9.036.000,00 | 3.614.400,00 | 5.421.600,00 | 5.421.600,00 | 1.395.191,62 |
| pemeliharaan bangunan | 6.024.000,00 | 0,00 | 6.024.000,00 | 6.024.000,00 | 0,00 |
| keamanan dan kebersihan | 10.040.000,00 | 0,00 | 10.040.000,00 | 10.040.000,00 | 0,00 |
| mutu dan opname | 8.032.000,00 | 0,00 | 8.032.000,00 | 8.032.000,00 | 0,00 |
| asuransi persediaan | 4.016.000,00 | 0,00 | 4.016.000,00 | 4.016.000,00 | 0,00 |

Beban kapasitas menganggur = 0,00. Bagian bertarif total 4.464.613,18 dibagi menurut jam alat produk.
| Produk | Alokasi pool | Bagian bertarif | Biaya gudang | Upah layan | Biaya layan |
|---|---|---|---|---|---|
| benih padi dan jagung | 44.029.753,84 | 1.503.020,51 | 45.532.774,35 | 43.984.568,35 | 89.517.342,70 |
| benih kedelai dan hortikultura | 13.462.510,25 | 412.414,62 | 13.874.924,87 | 12.499.407,69 | 26.374.332,56 |
| komoditas kering asalan | 70.987.875,42 | 2.454.917,51 | 73.442.792,93 | 64.681.052,17 | 138.123.845,10 |
| produk kemasan eceran | 3.322.860,50 | 94.260,53 | 3.417.121,03 | 2.814.321,24 | 6.231.442,27 |

**Laba rugi (K-37, K-44, K-45, K-100).**
- Beban pokok = HPP barang 2.065.094.299 + layan 260.246.963 + menganggur 0 + rusak retur 13.089.541 + susut 3.585.243 + hapus 6.266.119 + NRV -931.445 = **2.347.350.719**; laba kotor 623.880.397.
- Beban penjualan = promosi 20.000.000 × 1,004 = 20.080.000 + SDM JUAL 53.300.800 + penyusutan JUAL 2.000.000 + kerugian piutang -901.661 + biaya kirim 30.949.307 + biaya saluran 19.900.404 = **125.328.851**.
- Beban umum = beban tunai 29.618.000 + SDM UMUM 93.206.400 + penyusutan UMUM 1.000.000 + imbalan 4.000.000 + amortisasi 1.500.000 = **129.324.400**.
- Lain-lain = laba lepas 0 + lain 0 − provisi 2.000.000 = -2.000.000. Laba usaha **367.227.146**; penyusutan total 9.000.000; EBITDA 376.227.146.
- Keuangan = bunga KI 300.000.000 × 1% = 3.000.000 + bunga RK 100.000.000 × 1,25% = 1.250.000 + bunga sewa 0,00 − pendapatan bunga 300.000 = 3.950.000,00. Laba sebelum pajak **363.277.146**.
- PPh: PKP kumulatif 365.277.146 × 22% = 80.360.972; beban bulan ini 80.360.972. Pajak tangguhan 10.000.000 − 10.000.000 = 0. **Laba bersih 282.916.174**; OCI 0; laba komprehensif 282.916.174.

**PPN dan modal kerja (K-80..K-96).**
- PPN keluaran 83.140.364. Pembelian barang dagang (nilai beli + proses) 2.052.256.581; dasar non-bahan = beban umum tunai 29.618.000 + pool tunai 62.696.613 + promosi 20.080.000 + beban jual engine 50.849.711 = 163.244.325; capex 150.000.000. PPN masukan = (2.052.256.581 + 163.244.325 + 150.000.000) × 11% × 30% = 78.061.530. Setoran 20.000.000. Saldo PPN 20.000.000 + 83.140.364 − 78.061.530 − 20.000.000 = **5.078.835**.
- Utang PPh 0 + 80.360.972 − 30.000.000 = **50.360.972**.
- Piutang kios tani 568.076.459; distributor cabang 973.514.939; pabrik pakan dan industri 546.368.961; cadangan 10.548.339. Utang usaha = 2.052.256.581 × 1,033 × 14 ÷ 31 = 957.410.796. Utang lain = 163.244.325 × 1,033 × 20 ÷ 31 = 108.794.443. Akrual = (29.618.000 + 62.696.613) × 5 ÷ 31 = 14.889.454.
- Aset modal kerja 3.806.179.639 (piutang − cadangan + persediaan bersih + uang muka penangkar 294.000.000 + uang muka pemasok 12.000.000 + prepaid 16.500.000). Liabilitas modal kerja 1.542.146.518 (termasuk PPN dan PPh bertanda, THR 183.012.500, bonus 19.512.500, imbalan 104.000.000, provisi 7.000.000, uang muka pelanggan 40.000.000).

**Arus kas dan neraca (K-102, K-103).**
- Operasi = laba bersih 282.916.174 + penyusutan 9.000.000 + pajak tangguhan 0 − laba lepas 0 − Δaset MK -101.520.361 + Δliab MK 9.396.518 − ukur ulang 0 = **402.833.053**.
- Investasi = 0 − 150.000.000 = **-150.000.000**. Pendanaan sebelum RK = −angsuran 10.000.000 − pokok sewa 0,00 − dividen 0 = -10.000.000.
- Kas sebelum RK 1.742.833.053 vs minimum 400.000.000: RK -100.000.000; pendanaan **-110.000.000**. Kas akhir 1.500.000.000 + 142.833.053 = **1.642.833.053** (sama dengan kas metode langsung 1.642.833.053).
- Aset tetap 996.000.000 − akum 483.000.000, AdP 150.000.000, aset hak guna 0,00, pajak tangguhan 10.000.000. **Jumlah aset 6.122.012.692**; liabilitas 1.832.146.518 (MK + KI 290.000.000 + RK 0 + sewa 0,00); ekuitas 4.289.866.174 (modal 1.500.000.000 + saldo laba 2.789.866.174 + OCI 0). Liabilitas + ekuitas = 6.122.012.692.

### Februari 2027 (hari kalender 28, hari kerja 24, indeks inflasi 1,010024, indeks upah 1,05)

**Penjualan (K-10..K-14).**
| Produk × kanal | Volume = minta × pemenuhan | Kotor = vol × harga | Potongan | Retur | Neto | Kg retur |
|---|---|---|---|---|---|---|
| benih padi dan jagung × kios tani | 34.000 × 0,98 = 33.320 | 33.320 × 18.000 = 599.760.000 | 599.760.000 × 2% = 11.995.200 | (599.760.000 − 11.995.200) × 3% = 17.632.944 | 570.131.856 | 999,6 |
| benih padi dan jagung × distributor cabang | 50.000 × 0,97 = 48.500 | 48.500 × 16.500 = 800.250.000 | 800.250.000 × 5% = 40.012.500 | (800.250.000 − 40.012.500) × 2% = 15.204.750 | 745.032.750 | 970 |
| benih kedelai dan hortikultura × kios tani | 9.000 × 0,97 = 8.730 | 8.730 × 32.000 = 279.360.000 | 279.360.000 × 2% = 5.587.200 | (279.360.000 − 5.587.200) × 3% = 8.213.184 | 265.559.616 | 261,9 |
| benih kedelai dan hortikultura × distributor cabang | 11.000 × 0,96 = 10.560 | 10.560 × 29.500 = 311.520.000 | 311.520.000 × 5% = 15.576.000 | (311.520.000 − 15.576.000) × 2% = 5.918.880 | 290.025.120 | 211,2 |
| komoditas kering asalan × pabrik pakan dan industri | 140.000 × 0,99 = 138.600 | 138.600 × 8.000 = 1.108.800.000 | 1.108.800.000 × 0,5% = 5.544.000 | (1.108.800.000 − 5.544.000) × 0,5% = 5.516.280 | 1.097.739.720 | 693 |
| produk kemasan eceran × kios tani | 2.200 × 0,98 = 2.156 | 2.156 × 48.000 = 103.488.000 | 103.488.000 × 2% = 2.069.760 | (103.488.000 − 2.069.760) × 2% = 2.028.365 | 99.389.875 | 43,12 |
| produk kemasan eceran × distributor cabang | 1.600 × 0,98 = 1.568 | 1.568 × 44.000 = 68.992.000 | 68.992.000 × 5% = 3.449.600 | (68.992.000 − 3.449.600) × 1% = 655.424 | 64.886.976 | 15,68 |

Pendapatan neto per kanal: kios tani 935.081.347; distributor cabang 1.099.944.846; pabrik pakan dan industri 1.097.739.720. **Pendapatan bersih (K-16) = 3.132.765.913.**

**Pengiriman dan biaya saluran (K-15, K-15a).**
| Kanal | Kg terkirim | Trip = max(titik×porsi÷titik/trip; kg×porsi÷muat) | Km | BBM | Perawatan | Tol | Jasa angkut | Biaya kirim | Biaya saluran |
|---|---|---|---|---|---|---|---|---|---|
| kios tani | 44.206 | max(22,103; 11,0515) = 22,103 | 1989,27 | 2.411.052,53 | 1.406.447,31 | 0 | 0 | 3.817.499,84 | 0,00 |
| distributor cabang | 60.628 | max(10,104667; 3,78925) = 10,104667 | 1414,653333 | 2.286.134,11 | 1.285.950,44 | 606.280 | 6.669.080 | 10.847.444,55 | 21.998.896,92 |
| pabrik pakan dan industri | 138.600 | max(0; 0) = 0 | 0 | 0,00 | 0,00 | 0 | 16.632.000 | 16.632.000,00 | 0,00 |

**Susut proses, harga beli, pembelian, dan persediaan (K-24..K-28a).**
| Produk | Kg terjual / retur / retur layak | Susut opname / hapus | Target = jual berikut × hari ÷ D | Kebutuhan layak | Faktor terima = (1−selisih)(1−susut proses) | Kg dibeli | Stok akhir |
|---|---|---|---|---|---|---|---|
| benih padi dan jagung | 81.820 / 1969,6 / 1181,76 | 126,689032 / 253,378065 | 43.830 × 29 ÷ 28 = 45395,357143 | 63069,148111 | (1 − 0,008) × (1 − 0,211236) = 0,782454 | 80604,295645 | 45395,357143 |
| benih kedelai dan hortikultura | 19.290 / 473,1 / 236,55 | 47,291613 / 141,874839 | 12.540 × 41 ÷ 28 = 18362,142857 | 13958,952857 | (1 − 0,009) × (1 − 0,225556) = 0,767474 | 18188,16634 | 18362,142857 |
| komoditas kering asalan | 138.600 / 693 / 554,4 | 201,193548 / 80,477419 | 148.500 × 9 ÷ 28 = 47732,142857 | 145820,704147 | (1 − 0,01) × (1 − 0,144118) = 0,847324 | 172095,662502 | 47732,142857 |
| produk kemasan eceran | 3.724 / 58,8 / 41,16 | 2,282452 / 11,412258 | 2.744 × 19 ÷ 28 = 1.862 | 3276,083097 | (1 − 0,003) × (1 − 0) = 0,997 | 3285,94092 | 1.862 |

| Produk | Kg calon benih = luas lolos × hasil/ha | Porsi kontrak = min(1; calon ÷ dibeli) | Harga beli per kg basah = pk × kontrak + (1−pk) × harian | Harga perolehan (+ masuk + proses) | Nilai pembelian | Biaya proses | Klaim saat terima (kg diklaim × harga perolehan tanpa biaya proses) |
|---|---|---|---|---|---|---|---|
| benih padi dan jagung | 80.000 | 0,992503 | 0,992503 × 7.800 + 0,007497 × 7.200 = 7.795,50 | 7.795,50 + 470 + 700 = 8.965,50 | 666.234.947,60 | 56.423.006,95 | 644,834365 × 8.265,50 = 5.329.879,58 |
| benih kedelai dan hortikultura | 9.000 | 0,494827 | 0,494827 × 13.000 + 0,505173 × 12.000 = 12.494,83 | 12.494,83 + 650 + 1.000 = 14.144,83 | 239.080.304,20 | 18.188.166,34 | 163,693497 × 13.144,83 = 2.151.722,74 |
| komoditas kering asalan | 0 | 0 | 0 × 0 + 1 × 4.800 = 4.800,00 | 4.800,00 + 140 + 180 = 5.120,00 | 850.152.572,76 | 30.977.219,25 | 1720,956625 × 4.940,00 = 8.501.525,73 |
| produk kemasan eceran | 0 | 0 | 0 × 0 + 1 × 21.000 = 21.000,00 | 21.000,00 + 1.900 + 0 = 22.900,00 | 75.248.047,06 | 0,00 | 9,857823 × 22.900,00 = 225.744,14 |

| Produk (tampilan dan cek saja, tidak masuk rupiah) | Faktor setara kering | Harga per kg setara kering | Cek kadar air jual |
|---|---|---|---|
| benih padi dan jagung | 0,886364 | 7.802,42 | 0 |
| benih kedelai dan hortikultura | 0,921348 | 13.012,32 | 0 |
| komoditas kering asalan | 0,882353 | 5.440,00 | 0 |
| produk kemasan eceran | 1 | 21.000,00 | 0 |

| Produk | Biaya rata-rata = (saldo lalu + beli + proses − klaim) ÷ (stok lalu + layak) | HPP barang = (jual − retur) × rata | Rusak retur | Susut | Hapus | Saldo akhir | Porsi berisiko | Penyisihan = saldo × berisiko × NRV |
|---|---|---|---|---|---|---|---|---|
| benih padi dan jagung | (710.598.904 + 666.234.948 + 56.423.007 − 5.329.880) ÷ (63344,516129 + 63069,148111) = 11.295,67 | 901.963.733 | 8.899.180 | 1.431.037 | 2.862.075 | 512.770.954 | 0,041765 | 512.770.954 × 0,041765 × 50% = 10.707.864 |
| benih kedelai dan hortikultura | (441.417.459 + 239.080.304 + 18.188.166 − 2.151.723) ÷ (23645,806452 + 13958,952857) = 18.522,50 | 348.536.057 | 4.381.498 | 875.959 | 2.627.877 | 340.112.817 | 0,075 | 340.112.817 × 0,075 × 60% = 15.305.077 |
| komoditas kering asalan | (237.220.224 + 850.152.573 + 30.977.219 − 8.501.526) ÷ (40238,709677 + 145820,704147) = 5.965,02 | 822.618.284 | 826.752 | 1.200.124 | 480.050 | 284.723.281 | 0 | 284.723.281 × 0 × 20% = 0 |
| produk kemasan eceran | (52.789.586 + 75.248.047 + 0 − 225.744) ÷ (2282,451613 + 3276,083097) = 22.993,81 | 84.276.911 | 405.611 | 52.482 | 262.411 | 42.814.474 | 0,04 | 42.814.474 × 0,04 × 50% = 856.289 |

Beban penurunan nilai = 26.869.230 − 35.758.555 = -8.889.324. Persediaan bersih = 1.180.421.525 − 26.869.230 = 1.153.552.295. Uang muka penangkar: penangkar kontrak 300.000.000 + 2.500 × 12.000 = 330.000.000; petani dan pengepul 20.000.000 + 0 × 0 = 20.000.000.

**Kapasitas (K-20..K-22, K-31).**
| Aktivitas | Kg ditangani | Jam tersedia | Jam alat | Jam orang | Rasio jam alat / kg / jam orang | Utilisasi |
|---|---|---|---|---|---|---|
| terima | 274174,065406 | 364,8 | 289,333915 | 748,854389 | 0,79313 / 0,884204 / 0,650047 | 0,884204 |
| simpan | 275771,315406 | 192 | 122,815447 | 302,959163 | 0,639664 / 0,87049 / 0,525971 | 0,87049 |
| ambil dan kemas | 243.434 | 345,6 | 259,6124 | 758,7242 | 0,751193 / 0,939174 / 0,493961 | 0,939174 |
| muat dan kirim | 243.434 | 364,8 | 232,2478 | 674,371 | 0,636644 / 0,953297 / 0,439044 | 0,953297 |
| retur | 3194,5 | 192 | 0 | 126,169 | 0 / 0,33276 / 0,65713 | 0,65713 |

Utilisasi penentu 0,953297; faktor serap = min(1; 0,953297 ÷ 0,85) = 1. Jam alat total 904,009563, jam orang total 2611,077752.

**SDM (K-50..K-58).**
| Kelompok | Dasar upah | Gaji | Upah harian + borongan | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.725.000 | 72.765.000 | 33.788.335 | 5.512.500 | 5.512.500 | 6.773.760,00 | 124.352.094,91 | 19.027.381,23 | 2.419.200,00 | 44.775.000 |
| TIDAK_LANGSUNG | 4.725.000 | 19.845.000 | 0 | 1.575.000 | 1.575.000 | 1.935.360,00 | 24.930.360,00 | 3.543.750,00 | 691.200,00 | 13.275.000 |
| STAF_PABRIK | 8.400.000 | 33.600.000 | 0 | 2.800.000 | 2.800.000 | 3.440.640,00 | 42.640.640,00 | 6.000.000,00 | 1.228.800,00 | 29.600.000 |
| JUAL | 5.250.000 | 42.000.000 | 0 | 3.500.000 | 3.500.000 | 4.300.800,00 | 53.300.800,00 | 7.500.000,00 | 1.536.000,00 | 57.625.000 |
| UMUM | 10.500.000 | 73.500.000 | 0 | 6.125.000 | 6.125.000 | 7.456.400,00 | 93.206.400,00 | 13.125.000,00 | 2.663.000,00 | 57.250.000 |

Upah harian = jam orang aktivitas JAM 1559,2642 × 18.000 × 1,05 = 29.470.093,38; borongan = kg terima 274174,065406 × 15 × 1,05 = 4.318.241,53.

**Pool, alokasi, upah layan (K-29..K-34).**
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian bertarif |
|---|---|---|---|---|---|
| SDM tidak langsung | 24.930.360,00 | 4.986.072,00 | 19.944.288,00 | 19.944.288,00 | 0,00 |
| staf gudang dan toko | 42.640.640,00 | 0,00 | 42.640.640,00 | 42.640.640,00 | 0,00 |
| penyusutan | 13.833.333,33 | 0,00 | 13.833.333,33 | 13.833.333,33 | 0,00 |
| listrik | 18.180.432,00 | 7.272.172,80 | 10.908.259,20 | 10.908.259,20 | 2.739.214,06 |
| air dan utilitas | 3.030.072,00 | 1.515.036,00 | 1.515.036,00 | 1.515.036,00 | 273.921,41 |
| pemeliharaan alat | 9.090.216,00 | 3.636.086,40 | 5.454.129,60 | 5.454.129,60 | 1.369.607,03 |
| pemeliharaan bangunan | 6.060.144,00 | 0,00 | 6.060.144,00 | 6.060.144,00 | 0,00 |
| keamanan dan kebersihan | 10.100.240,00 | 0,00 | 10.100.240,00 | 10.100.240,00 | 0,00 |
| mutu dan opname | 8.080.192,00 | 0,00 | 8.080.192,00 | 8.080.192,00 | 0,00 |
| asuransi persediaan | 4.040.096,00 | 0,00 | 4.040.096,00 | 4.040.096,00 | 0,00 |

Beban kapasitas menganggur = 0,00. Bagian bertarif total 4.382.742,50 dibagi menurut jam alat produk.
| Produk | Alokasi pool | Bagian bertarif | Biaya gudang | Upah layan | Biaya layan |
|---|---|---|---|---|---|
| benih padi dan jagung | 47.926.432,04 | 1.500.313,60 | 49.426.745,64 | 45.259.471,50 | 94.686.217,14 |
| benih kedelai dan hortikultura | 14.311.798,76 | 402.027,27 | 14.713.826,03 | 12.640.228,67 | 27.354.054,70 |
| komoditas kering asalan | 73.994.963,30 | 2.378.255,16 | 76.373.218,47 | 63.356.782,95 | 139.730.001,41 |
| produk kemasan eceran | 3.752.531,23 | 102.146,47 | 3.854.677,70 | 3.095.611,79 | 6.950.289,49 |

**Laba rugi (K-37, K-44, K-45, K-100).**
- Beban pokok = HPP barang 2.157.394.984 + layan 268.720.563 + menganggur 0 + rusak retur 14.513.041 + susut 3.559.603 + hapus 6.232.413 + NRV -8.889.324 = **2.441.531.279**; laba kotor 691.234.634.
- Beban penjualan = promosi 20.000.000 × 1,010024 = 20.200.480 + SDM JUAL 53.300.800 + penyusutan JUAL 12.727.911 + kerugian piutang 2.499.295 + biaya kirim 31.296.944 + biaya saluran 21.998.897 = **142.024.327**.
- Beban umum = beban tunai 29.795.708 + SDM UMUM 93.206.400 + penyusutan UMUM 1.000.000 + imbalan 4.000.000 + amortisasi 1.500.000 = **129.502.108**.
- Lain-lain = laba lepas 0 + lain 1.000.000 − provisi 2.000.000 = -1.000.000. Laba usaha **418.708.199**; penyusutan total 27.561.244; EBITDA 446.269.443.
- Keuangan = bunga KI 290.000.000 × 1% = 2.900.000 + bunga RK 0 × 1,25% = 0 + bunga sewa 0,00 − pendapatan bunga 300.000 = 2.600.000,00. Laba sebelum pajak **416.108.199**.
- PPh: PKP kumulatif 783.385.346 × 22% = 172.344.776; beban bulan ini 91.983.804. Pajak tangguhan 10.000.000 − 12.000.000 = -2.000.000. **Laba bersih 326.124.396**; OCI 0; laba komprehensif 326.124.396.

**PPN dan modal kerja (K-80..K-96).**
- PPN keluaran 82.760.973. Pembelian barang dagang (nilai beli + proses) 1.936.304.264; dasar non-bahan = beban umum tunai 29.795.708 + pool tunai 62.964.135 + promosi 20.200.480 + beban jual engine 53.295.841 = 166.256.164; capex 350.000.000. PPN masukan = (1.936.304.264 + 166.256.164 + 350.000.000) × 11% × 30% = 80.934.494. Setoran 5.078.835. Saldo PPN 5.078.835 + 82.760.973 − 80.934.494 − 5.078.835 = **1.826.479**.
- Utang PPh 50.360.972 + 91.983.804 − 30.000.000 = **112.344.776**.
- Piutang kios tani 709.025.432; distributor cabang 1.191.475.971; pabrik pakan dan industri 579.057.702; cadangan 13.047.634. Utang usaha = 1.936.304.264 × 1,033 × 14 ÷ 28 = 1.000.101.152. Utang lain = 166.256.164 × 1,033 × 20 ÷ 28 = 122.673.298. Akrual = (29.795.708 + 62.964.135) × 5 ÷ 28 = 16.564.258.
- Aset modal kerja 3.997.063.765 (piutang − cadangan + persediaan bersih + uang muka penangkar 350.000.000 + uang muka pemasok 12.000.000 + prepaid 15.000.000). Liabilitas modal kerja 1.723.794.294 (termasuk PPN dan PPh bertanda, THR 202.525.000, bonus 39.025.000, imbalan 102.000.000, provisi 9.000.000, uang muka pelanggan 60.000.000).

**Arus kas dan neraca (K-102, K-103).**
- Operasi = laba bersih 326.124.396 + penyusutan 27.561.244 + pajak tangguhan -2.000.000 − laba lepas 0 − Δaset MK 190.884.126 + Δliab MK 181.647.776 − ukur ulang 0 = **342.449.290**.
- Investasi = 0 − 350.000.000 = **-350.000.000**. Pendanaan sebelum RK = −angsuran 10.000.000 − pokok sewa 12.000.000,00 − dividen 0 = -22.000.000.
- Kas sebelum RK 1.613.282.343 vs minimum 400.000.000: RK 0; pendanaan **-22.000.000**. Kas akhir 1.642.833.053 + -29.550.710 = **1.613.282.343** (sama dengan kas metode langsung 1.613.282.343).
- Aset tetap 1.496.000.000 − akum 499.833.333, AdP 0, aset hak guna 246.741.943,00, pajak tangguhan 12.000.000. **Jumlah aset 6.865.254.717**; liabilitas 2.249.264.148 (MK + KI 280.000.000 + RK 0 + sewa 245.469.853,56); ekuitas 4.615.990.570 (modal 1.500.000.000 + saldo laba 3.115.990.570 + OCI 0). Liabilitas + ekuitas = 6.865.254.717.

### Maret 2027 (hari kalender 31, hari kerja 26, indeks inflasi 1,015074, indeks upah 1,05)

**Penjualan (K-10..K-14).**
| Produk × kanal | Volume = minta × pemenuhan | Kotor = vol × harga | Potongan | Retur | Neto | Kg retur |
|---|---|---|---|---|---|---|
| benih padi dan jagung × kios tani | 18.000 × 0,98 = 17.640 | 17.640 × 18.000 = 317.520.000 | 317.520.000 × 2% = 6.350.400 | (317.520.000 − 6.350.400) × 3% = 9.335.088 | 301.834.512 | 529,2 |
| benih padi dan jagung × distributor cabang | 27.000 × 0,97 = 26.190 | 26.190 × 16.500 = 432.135.000 | 432.135.000 × 5% = 21.606.750 | (432.135.000 − 21.606.750) × 2% = 8.210.565 | 402.317.685 | 523,8 |
| benih kedelai dan hortikultura × kios tani | 6.000 × 0,97 = 5.820 | 5.820 × 32.000 = 186.240.000 | 186.240.000 × 2% = 3.724.800 | (186.240.000 − 3.724.800) × 3% = 5.475.456 | 177.039.744 | 174,6 |
| benih kedelai dan hortikultura × distributor cabang | 7.000 × 0,96 = 6.720 | 6.720 × 29.500 = 198.240.000 | 198.240.000 × 5% = 9.912.000 | (198.240.000 − 9.912.000) × 2% = 3.766.560 | 184.561.440 | 134,4 |
| komoditas kering asalan × pabrik pakan dan industri | 150.000 × 0,99 = 148.500 | 148.500 × 7.700 = 1.143.450.000 | 1.143.450.000 × 0,5% = 5.717.250 | (1.143.450.000 − 5.717.250) × 0,5% = 5.688.664 | 1.132.044.086 | 742,5 |
| produk kemasan eceran × kios tani | 1.600 × 0,98 = 1.568 | 1.568 × 48.000 = 75.264.000 | 75.264.000 × 2% = 1.505.280 | (75.264.000 − 1.505.280) × 2% = 1.475.174 | 72.283.546 | 31,36 |
| produk kemasan eceran × distributor cabang | 1.200 × 0,98 = 1.176 | 1.176 × 44.000 = 51.744.000 | 51.744.000 × 5% = 2.587.200 | (51.744.000 − 2.587.200) × 1% = 491.568 | 48.665.232 | 11,76 |

Pendapatan neto per kanal: kios tani 551.157.802; distributor cabang 635.544.357; pabrik pakan dan industri 1.132.044.086. **Pendapatan bersih (K-16) = 2.318.746.245.**

**Pengiriman dan biaya saluran (K-15, K-15a).**
| Kanal | Kg terkirim | Trip = max(titik×porsi÷titik/trip; kg×porsi÷muat) | Km | BBM | Perawatan | Tol | Jasa angkut | Biaya kirim | Biaya saluran |
|---|---|---|---|---|---|---|---|---|---|
| kios tani | 25.028 | max(12,514; 6,257) = 12,514 | 1126,26 | 1.371.884,85 | 800.266,16 | 0 | 0 | 2.172.151,02 | 0,00 |
| distributor cabang | 34.086 | max(5,681; 2,130375) = 5,681 | 795,34 | 1.291.726,48 | 726.596,15 | 340.860 | 3.749.460 | 6.108.642,63 | 12.710.887,14 |
| pabrik pakan dan industri | 148.500 | max(0; 0) = 0 | 0 | 0,00 | 0,00 | 0 | 17.820.000 | 17.820.000,00 | 0,00 |

**Susut proses, harga beli, pembelian, dan persediaan (K-24..K-28a).**
| Produk | Kg terjual / retur / retur layak | Susut opname / hapus | Target = jual berikut × hari ÷ D | Kebutuhan layak | Faktor terima = (1−selisih)(1−susut proses) | Kg dibeli | Stok akhir |
|---|---|---|---|---|---|---|---|
| benih padi dan jagung | 43.830 / 1.053 / 631,8 | 90,790714 / 181,581429 | 43.830 × 24 ÷ 31 = 33932,903226 | 32008,118226 | (1 − 0,008) × (1 − 0,211236) = 0,782454 | 40907,351721 | 33932,903226 |
| benih kedelai dan hortikultura | 12.540 / 309 / 154,5 | 36,724286 / 110,172857 | 12.540 × 38 ÷ 31 = 15371,612903 | 9541,867189 | (1 − 0,009) × (1 − 0,225556) = 0,767474 | 12432,814223 | 15371,612903 |
| komoditas kering asalan | 148.500 / 742,5 / 594 | 238,660714 / 95,464286 | 148.500 × 9 ÷ 31 = 43112,903226 | 143620,885369 | (1 − 0,01) × (1 − 0,144118) = 0,847324 | 169499,465533 | 43112,903226 |
| produk kemasan eceran | 2.744 / 43,12 / 30,184 | 1,862 / 9,31 | 2.744 × 19 ÷ 31 = 1681,806452 | 2544,794452 | (1 − 0,003) × (1 − 0) = 0,997 | 2552,451807 | 1681,806452 |

| Produk | Kg calon benih = luas lolos × hasil/ha | Porsi kontrak = min(1; calon ÷ dibeli) | Harga beli per kg basah = pk × kontrak + (1−pk) × harian | Harga perolehan (+ masuk + proses) | Nilai pembelian | Biaya proses | Klaim saat terima (kg diklaim × harga perolehan tanpa biaya proses) |
|---|---|---|---|---|---|---|---|
| benih padi dan jagung | 45.000 | 1 | 1 × 7.800 + 0 × 6.900 = 7.800,00 | 7.800,00 + 470 + 700 = 8.970,00 | 338.303.798,73 | 28.635.146,20 | 327,258814 × 8.270,00 = 2.706.430,39 |
| benih kedelai dan hortikultura | 5.400 | 0,434334 | 0,434334 × 13.000 + 0,565666 × 12.000 = 12.434,33 | 12.434,33 + 650 + 1.000 = 14.084,33 | 162.675.099,93 | 12.432.814,22 | 111,895328 × 13.084,33 = 1.464.075,90 |
| komoditas kering asalan | 0 | 0 | 0 × 0 + 1 × 4.500 = 4.500,00 | 4.500,00 + 140 + 180 = 4.820,00 | 786.477.520,07 | 30.509.903,80 | 1694,994655 × 4.640,00 = 7.864.775,20 |
| produk kemasan eceran | 0 | 0 | 0 × 0 + 1 × 21.000 = 21.000,00 | 21.000,00 + 1.900 + 0 = 22.900,00 | 58.451.146,38 | 0,00 | 7,657355 × 22.900,00 = 175.353,44 |

| Produk (tampilan dan cek saja, tidak masuk rupiah) | Faktor setara kering | Harga per kg setara kering | Cek kadar air jual |
|---|---|---|---|
| benih padi dan jagung | 0,886364 | 7.800,00 | 0 |
| benih kedelai dan hortikultura | 0,921348 | 13.013,80 | 0 |
| komoditas kering asalan | 0,882353 | 5.100,00 | 0 |
| produk kemasan eceran | 1 | 21.000,00 | 0 |

| Produk | Biaya rata-rata = (saldo lalu + beli + proses − klaim) ÷ (stok lalu + layak) | HPP barang = (jual − retur) × rata | Rusak retur | Susut | Hapus | Saldo akhir | Porsi berisiko | Penyisihan = saldo × berisiko × NRV |
|---|---|---|---|---|---|---|---|---|
| benih padi dan jagung | (512.770.954 + 338.303.799 + 28.635.146 − 2.706.430) ÷ (45395,357143 + 32008,118226) = 11.330,29 | 484.675.619 | 4.772.316 | 1.028.685 | 2.057.369 | 384.469.479 | 0,041765 | 384.469.479 × 0,041765 × 50% = 8.028.627 |
| benih kedelai dan hortikultura | (340.112.817 + 162.675.100 + 12.432.814 − 1.464.076) ÷ (18362,142857 + 9541,867189) = 18.411,57 | 225.191.922 | 2.844.588 | 676.152 | 2.028.455 | 283.015.538 | 0,075 | 283.015.538 × 0,075 × 60% = 12.735.699 |
| komoditas kering asalan | (284.723.281 + 786.477.520 + 30.509.904 − 7.864.775) ÷ (47732,142857 + 143620,885369) = 5.716,38 | 844.637.482 | 848.882 | 1.364.274 | 545.710 | 246.449.581 | 0 | 246.449.581 × 0 × 20% = 0 |
| produk kemasan eceran | (42.814.474 + 58.451.146 + 0 − 175.353) ÷ (1.862 + 2544,794452) = 22.939,64 | 61.957.208 | 296.747 | 42.714 | 213.568 | 38.580.030 | 0,04 | 38.580.030 × 0,04 × 50% = 771.601 |

Beban penurunan nilai = 21.535.927 − 26.869.230 = -5.333.303. Persediaan bersih = 952.514.628 − 21.535.927 = 930.978.701. Uang muka penangkar: penangkar kontrak 150.000.000 + 1.000 × 12.000 = 162.000.000; petani dan pengepul 20.000.000 + 0 × 0 = 20.000.000.

**Kapasitas (K-20..K-22, K-31).**
| Aktivitas | Kg ditangani | Jam tersedia | Jam alat | Jam orang | Rasio jam alat / kg / jam orang | Utilisasi |
|---|---|---|---|---|---|---|
| terima | 225392,083284 | 395,2 | 234,488889 | 600,195376 | 0,593342 / 0,67097 / 0,480926 | 0,67097 |
| simpan | 226465,893284 | 208 | 97,762008 | 242,333327 | 0,47001 / 0,659866 / 0,388355 | 0,659866 |
| ambil dan kemas | 207.614 | 374,4 | 210,9364 | 614,8302 | 0,563399 / 0,739366 / 0,369489 | 0,739366 |
| muat dan kirim | 207.614 | 395,2 | 194,5668 | 557,606 | 0,492325 / 0,750484 / 0,3351 | 0,750484 |
| retur | 2147,62 | 208 | 0 | 82,001 | 0 / 0,206502 / 0,394236 | 0,394236 |

Utilisasi penentu 0,750484; faktor serap = min(1; 0,750484 ÷ 0,85) = 0,882923. Jam alat total 737,754096, jam orang total 2096,965903.

**SDM (K-50..K-58).**
| Kelompok | Dasar upah | Gaji | Upah harian + borongan | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.725.000 | 72.765.000 | 27.258.788 | 5.512.500 | 5.512.500 | 6.773.760,00 | 117.822.548,39 | 16.132.869,10 | 2.185.083,87 | 0 |
| TIDAK_LANGSUNG | 4.725.000 | 19.845.000 | 0 | 1.575.000 | 1.575.000 | 1.935.360,00 | 24.930.360,00 | 3.200.806,45 | 624.309,68 | 0 |
| STAF_PABRIK | 8.400.000 | 33.600.000 | 0 | 2.800.000 | 2.800.000 | 3.440.640,00 | 42.640.640,00 | 5.419.354,84 | 1.109.883,87 | 0 |
| JUAL | 5.250.000 | 42.000.000 | 0 | 3.500.000 | 3.500.000 | 4.300.800,00 | 53.300.800,00 | 6.774.193,55 | 1.387.354,84 | 0 |
| UMUM | 10.500.000 | 73.500.000 | 0 | 6.125.000 | 6.125.000 | 7.456.400,00 | 93.206.400,00 | 11.854.838,71 | 2.405.290,32 | 0 |

Upah harian = jam orang aktivitas JAM 1254,4372 × 18.000 × 1,05 = 23.708.863,08; borongan = kg terima 225392,083284 × 15 × 1,05 = 3.549.925,31.

**Pool, alokasi, upah layan (K-29..K-34).**
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian bertarif |
|---|---|---|---|---|---|
| SDM tidak langsung | 24.930.360,00 | 4.986.072,00 | 19.944.288,00 | 17.609.266,70 | 0,00 |
| staf gudang dan toko | 42.640.640,00 | 0,00 | 42.640.640,00 | 37.648.393,47 | 0,00 |
| penyusutan | 13.833.333,33 | 0,00 | 13.833.333,33 | 12.213.765,47 | 0,00 |
| listrik | 18.271.334,16 | 7.308.533,66 | 10.962.800,50 | 9.679.306,56 | 2.246.625,27 |
| air dan utilitas | 3.045.222,36 | 1.522.611,18 | 1.522.611,18 | 1.344.348,13 | 224.662,53 |
| pemeliharaan alat | 9.135.667,08 | 3.654.266,83 | 5.481.400,25 | 4.839.653,28 | 1.123.312,64 |
| pemeliharaan bangunan | 6.090.444,72 | 0,00 | 6.090.444,72 | 5.377.392,53 | 0,00 |
| keamanan dan kebersihan | 10.150.741,20 | 0,00 | 10.150.741,20 | 8.962.320,89 | 0,00 |
| mutu dan opname | 8.120.592,96 | 0,00 | 8.120.592,96 | 7.169.856,71 | 0,00 |
| asuransi persediaan | 4.060.296,48 | 0,00 | 4.060.296,48 | 3.584.928,36 | 0,00 |

Beban kapasitas menganggur = 14.377.916,52. Bagian bertarif total 3.594.600,43 dibagi menurut jam alat produk.
| Produk | Alokasi pool | Bagian bertarif | Biaya gudang | Upah layan | Biaya layan |
|---|---|---|---|---|---|
| benih padi dan jagung | 29.665.788,43 | 790.008,70 | 30.455.797,13 | 28.063.105,97 | 58.518.903,10 |
| benih kedelai dan hortikultura | 10.951.339,44 | 268.296,50 | 11.219.635,94 | 9.869.713,24 | 21.089.349,18 |
| komoditas kering asalan | 82.108.950,14 | 2.459.310,62 | 84.568.260,77 | 77.158.694,92 | 161.726.955,69 |
| produk kemasan eceran | 3.174.637,76 | 76.984,61 | 3.251.622,37 | 2.731.034,26 | 5.982.656,63 |

**Laba rugi (K-37, K-44, K-45, K-100).**
- Beban pokok = HPP barang 1.616.462.231 + layan 247.317.865 + menganggur 14.377.917 + rusak retur 8.762.533 + susut 3.111.825 + hapus 4.845.103 + NRV -5.333.303 = **1.889.544.169**; laba kotor 429.202.076.
- Beban penjualan = promosi 20.000.000 × 1,015074 = 20.301.482 + SDM JUAL 53.300.800 + penyusutan JUAL 10.727.911 + kerugian piutang -6.163.872 + biaya kirim 26.100.794 + biaya saluran 12.710.887 = **116.978.001**.
- Beban umum = beban tunai 29.944.687 + SDM UMUM 93.206.400 + penyusutan UMUM 1.000.000 + imbalan 4.000.000 + amortisasi 1.500.000 = **129.651.087**.
- Lain-lain = laba lepas 10.000.000 + lain 0 − provisi 2.000.000 = 8.000.000. Laba usaha **190.572.988**; penyusutan total 25.561.244; EBITDA 216.134.232.
- Keuangan = bunga KI 280.000.000 × 1% = 2.800.000 + bunga RK 0 × 1,25% = 0 + bunga sewa 2.454.698,54 − pendapatan bunga 300.000 = 4.954.698,54. Laba sebelum pajak **185.618.290**.
- PPh: PKP kumulatif 971.003.635 × 22% = 213.620.800; beban bulan ini 41.276.024. Pajak tangguhan 12.000.000 − 9.000.000 = 3.000.000. **Laba bersih 141.342.266**; OCI -6.000.000; laba komprehensif 135.342.266.

**PPN dan modal kerja (K-80..K-96).**
- PPN keluaran 75.316.148. Pembelian barang dagang (nilai beli + proses) 1.417.485.429; dasar non-bahan = beban umum tunai 29.944.687 + pool tunai 62.468.899 + promosi 20.301.482 + beban jual engine 38.811.681 = 151.526.749; capex 0. PPN masukan = (1.417.485.429 + 151.526.749 + 0) × 11% × 30% = 51.777.402. Setoran 1.826.479. Saldo PPN 1.826.479 + 75.316.148 − 51.777.402 − 1.826.479 = **23.538.747**.
- Utang PPh 112.344.776 + 41.276.024 − 30.000.000 = **123.620.800**.
- Piutang kios tani 377.471.977; distributor cabang 621.808.398; pabrik pakan dan industri 539.364.231; cadangan 6.883.762. Utang usaha = 1.417.485.429 × 1,033 × 14 ÷ 31 = 661.279.815. Utang lain = 151.526.749 × 1,033 × 20 ÷ 31 = 100.985.246. Akrual = (29.944.687 + 62.468.899) × 5 ÷ 31 = 14.905.417.
- Aset modal kerja 2.666.239.546 (piutang − cadangan + persediaan bersih + uang muka penangkar 182.000.000 + uang muka pemasok 8.000.000 + prepaid 13.500.000). Liabilitas modal kerja 1.178.961.511 (termasuk PPN dan PPh bertanda, THR 0, bonus 58.537.500, imbalan 112.000.000, provisi 8.000.000, uang muka pelanggan 25.000.000).

**Arus kas dan neraca (K-102, K-103).**
- Operasi = laba bersih 141.342.266 + penyusutan 25.561.244 + pajak tangguhan 3.000.000 − laba lepas 10.000.000 − Δaset MK -1.330.824.219 + Δliab MK -544.832.783 − ukur ulang 6.000.000 = **939.894.946**.
- Investasi = 150.000.000 − 0 = **150.000.000**. Pendanaan sebelum RK = −angsuran 10.000.000 − pokok sewa 9.545.301,46 − dividen 150.000.000 = -169.545.301.
- Kas sebelum RK 2.533.631.987 vs minimum 400.000.000: RK 0; pendanaan **-169.545.301**. Kas akhir 1.613.282.343 + 920.349.644 = **2.533.631.987** (sama dengan kas metode langsung 2.533.631.987).
- Aset tetap 1.256.000.000 − akum 414.666.667, AdP 0, aset hak guna 236.014.032,43, pajak tangguhan 9.000.000. **Jumlah aset 6.286.218.898**; liabilitas 1.684.886.063 (MK + KI 270.000.000 + RK 0 + sewa 235.924.552,10); ekuitas 4.601.332.836 (modal 1.500.000.000 + saldo laba 3.107.332.836 + OCI -6.000.000). Liabilitas + ekuitas = 6.286.218.898.

## 4. Pemeriksaan sendiri

Neraca pembuka: aset 5.939.700.000 = liabilitas 1.932.750.000 + ekuitas 4.006.950.000; `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`.
| Bulan | Jumlah aset | Liabilitas + ekuitas | Kas awal + arus kas bersih | Kas akhir |
|---|---|---|---|---|
| Januari | 6.122.012.692 | 6.122.012.692 | 1.642.833.053 | 1.642.833.053 |
| Februari | 6.865.254.717 | 6.865.254.717 | 1.613.282.343 | 1.613.282.343 |
| Maret | 6.286.218.898 | 6.286.218.898 | 2.533.631.987 | 2.533.631.987 |

Semua 80 identitas di `hitung.py` (neraca, kas tidak langsung = kas langsung, mutasi unit dan Rp tiap produk, kg dibeli = layak + diklaim + susut proses, pool = alokasi + menganggur, bagian bertarif teralokasi habis, SDM langsung = upah produk) bernilai nol pada pecahan penuh. Neraca saldo akhir dari baris `AKUN:` (tanpa SALDO_LABA dan tanpa IDLE, yang merupakan reklasifikasi) + saldo laba awal − dividen berjumlah nol tiap bulan. Kontrol O.2: jumlah akun neraca termasuk `SALDO_LABA` nol tiap bulan; jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE`.
