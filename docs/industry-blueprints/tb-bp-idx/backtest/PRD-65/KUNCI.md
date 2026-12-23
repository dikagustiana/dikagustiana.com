# KUNCI PRD-65: pabrik minuman beralkohol rekaan (bir dan malt, anggur, spirit dan minuman campuran)

Disusun dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-65, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, masukan yang sudah ditetapkan di `masukan/` (dibaca apa adanya, tidak diubah), dan pola hitung lapis umum PRD-01. Rumus registry, paket, mesin, dan berkas tertutup tidak dibaca. Data rekaan; bisnisnya tidak nyata.

Angka rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), hanya `kunci.csv` yang dibulatkan ke rupiah. Skrip: `/home/claude/skenario_prd65/kunci/hitung.py` (hitung), `tulis.py` (kunci.csv, kunci_rinci.csv), `kunci_md.py` (berkas ini). Tafsiran atas kalimat yang ambigu ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Sebuah pabrik minuman beralkohol rekaan dengan tiga produk dalam botol: **bir dan malt** (0,62 l), **anggur** (0,75 l), dan **spirit dan minuman campuran** (0,7 l). Cairan dibuat di tiga stasiun berurutan: **fermentasi dan distilasi** (menghasilkan ampas dan ragi bekas serta karbon dioksida yang dijual), **pematangan** (ada susut penguapan), dan **pembotolan dan pita** (pekerja harian per jam; stasiun ini penentu kapasitas). Malt dan ragi diimpor dalam USD dengan bea dan angkut; molase, buah, serta tutup dan label dibeli lokal. Dua kanal berizin: **distributor berizin** (diskon 3%, komisi 1%, bayar 30 hari) dan **pengecer berizin** (diskon 1%, listing, bayar 21 hari).

Cukai per liter: bir dilunasi saat barang keluar pabrik (langsung beban, ditunda 30 hari dengan jaminan bank), sedangkan anggur dan spirit memakai pita yang ditebus di muka, melekat pada botol, dan baru menjadi beban saat botol dijual (80% ditunda 60 hari). Botol afkir bir dan anggur mendapat refund 50% cukai melekat. Botol, krat, dan keg beredar adalah aset dengan uang jaminan dari pembeli. Anggur dijual murah di Februari (cuci gudang) sehingga NRV Februari di bawah biaya plus cukai melekat dan timbul cadangan penurunan nilai, yang dibalik di Maret. Stok bir pembuka besar membuat produksi Januari rendah sehingga utilisasi pembotolan ±76% dan ada beban kapasitas menganggur. Lini pembotolan baru (capex Januari dan Februari) siap pakai Februari; gudang barang jadi disewa mulai Februari (PSAK 116); truk distribusi dijual Maret; THR dibayar Maret; dividen Maret. Kas lebih di Januari melunasi seluruh rekening koran. Semua input skenario (L1.17) kosong.

## 2. Angka masukan dalam bahasa biasa

Hari kalender Januari 31, Februari 28, Maret 31; hari libur Januari 6, Februari 5, Maret 5. Inflasi 0,5% per bulan; kenaikan upah 5% di Januari. Indeks inflasi: Januari 1,005, Februari 1,010025, Maret 1,015075125; indeks upah 1,05. Kurs: Januari 16.200, Februari 16.350, Maret 16.100 (pembuka 16.000).

| Produk | Kanal | Januari botol × harga | Februari botol × harga | Maret botol × harga | Diskon | Retur |
|---|---|---|---|---|---|---|
| bir dan malt | distributor berizin | 150.000 × 20.000 | 135.000 × 20.000 | 170.000 × 20.000 | 3% | 0,4% |
| bir dan malt | pengecer berizin | 40.000 × 21.500 | 36.000 × 21.500 | 46.000 × 21.500 | 1% | 0,6% |
| anggur | distributor berizin | 8.000 × 80.000 | 7.000 × 56.000 | 9.000 × 80.000 | 3% | 0% |
| anggur | pengecer berizin | 4.000 × 86.000 | 3.500 × 60.000 | 4.500 × 86.000 | 1% | 0,3% |
| spirit dan minuman campuran | distributor berizin | 15.000 × 150.000 | 13.500 × 150.000 | 17.000 × 150.000 | 3% | 0% |
| spirit dan minuman campuran | pengecer berizin | 6.000 × 158.000 | 5.500 × 158.000 | 7.000 × 158.000 | 1% | 0,2% |

| Produk | Liter/botol | Cukai/liter | Cukai/botol (rinci CUKAI_BOTOL) | Porsi lunas keluar | Pita rusak | Hari pita | Tunda | Hari tunda | Refund | NRV/botol J/F/M |
|---|---|---|---|---|---|---|---|---|---|---|
| bir dan malt | 0,62 | 15.000 | 9.300,00 | 1 | 0% | 0 | 100% | 30 | 50% | 9.000 / 9.000 / 9.000 |
| anggur | 0,75 | 35.000 | 26.250,00 | 0 | 0,5% | 30 | 80% | 60 | 50% | 75.000 / 40.000 / 76.000 |
| spirit dan minuman campuran | 0,7 | 140.000 | 98.000,00 | 0 | 0,3% | 30 | 80% | 60 | 0% | 130.000 / 130.000 / 130.000 |

Persen jaminan penundaan cukai 1,2% per tahun.

| Produk | Rendemen fermentasi | Rendemen pematangan (1 − susut) | Yield botol | Koef. ampas | Koef. CO2 | Hari barang jadi | Afkir/bulan | Hari BDP total |
|---|---|---|---|---|---|---|---|---|
| bir dan malt | 0,88 | 0,99 | 0,98 | 0,06 | 0,03 | 12 | 0,5% | 26 |
| anggur | 0,86 | 0,98 | 0,985 | 0,08 | 0,02 | 30 | 0,2% | 49 |
| spirit dan minuman campuran | 0,85 | 0,97 | 0,99 | 0,1 | 0,02 | 25 | 0% | 40 |

| Produk | Molase/unit masuk | Malt/unit masuk | Buah/unit masuk | Ragi/unit masuk | Tutup dan label/botol | fermentasi dan distilasi: jam mesin / jam orang per unit masuk | pematangan: jam mesin / jam orang per unit masuk | pembotolan dan pita: jam mesin / jam orang per unit masuk |
|---|---|---|---|---|---|---|---|---|
| bir dan malt | 0,0155 | 0,087833 | 0 | 0,002 | 1 | 0,0004 / 0,001 | 0,0002 / 0,0005 | 0,000588235 / 0,004 |
| anggur | 0,053571 | 0 | 1,017857 | 0,0015 | 3 | 0,0008 / 0,002 | 0,0004 / 0,001 | 0,00125 / 0,0086 |
| spirit dan minuman campuran | 1,081818 | 0,190909 | 0 | 0,003 | 3 | 0,0025 / 0,003 | 0,0006 / 0,001 | 0,00125 / 0,0086 |

Kebutuhan per unit bahan cair = liter per botol × porsi bahan ÷ yield cairan per kg (K-24). Harga bahan (K-25):

| Bahan | Harga Januari | Harga Februari | Harga Maret | Selisih pakai | Hari stok | Stok awal / saldo awal Rp |
|---|---|---|---|---|---|---|
| molase dan gula | 4.500,00 | 4.500,00 | 4.500,00 | 0,5% | 30 | 35.000 / 154.000.000 |
| malt dan biji-bijian | 14.400,00 | 14.533,33 | 14.311,11 | 1% | 45 | 32.000 / 448.000.000 |
| buah dan anggur | 12.000,00 | 12.000,00 | 12.000,00 | 2% | 20 | 10.000 / 120.000.000 |
| ragi dan bahan pembantu | 165.681,82 | 167.215,91 | 164.659,09 | 0% | 60 | 1.000 / 160.000.000 |
| tutup dan label | 700,00 | 700,00 | 720,00 | 0,5% | 30 | 260.000 / 182.000.000 |

Malt: 0,8 USD × kurs ÷ (1 − 10%); ragi: 9 USD × kurs ÷ (1 − 12%). Energi proses: uap Rp 450, listrik Rp 1.450 / 1.450 / 1.500 per satuan, × indeks inflasi.

Kapasitas (K-20): fermentasi dan distilasi: 3 shift × 8 jam × 2 lini × (1 − 5%); pematangan: 3 shift × 8 jam × 4 lini × (1 − 3%); pembotolan dan pita: 1 shift × 8 jam × 1 lini × (1 − 8%). Kapasitas normal 85%. Basis upah: fermentasi dan distilasi BULANAN, pematangan BULANAN, pembotolan dan pita JAM; tarif jam harian Rp 22.000 (dasar).

Pool overhead dasar per bulan (sebelum indeks): listrik 30 jt, air 15 jt, pemeliharaan mesin 45 jt, bangunan 8 jt, rumah tangga 6 jt, mutu 25 jt, asuransi 10 jt; tarif per jam mesin listrik 40.000, air 15.000, pemeliharaan mesin 25.000; porsi variabel SDM TL 20%, listrik 60%, air 50%, pemeliharaan mesin 40%, mutu 30%; luas bir 1.200, anggur 500, spirit 800.

| Kemasan | Keluar per botol terjual | Harga | Dibeli J/F/M | Kembali | Hilang | Putaran | Jaminan/unit | Awal: di pasar / dimiliki / Rp / jaminan |
|---|---|---|---|---|---|---|---|---|
| botol beredar | 0,85 | 3.000 | 20000 / 15000 / 25000 | 80% | 4% | 20 | 1.000 | 220.000 / 300.000 / 540.000.000 / 220.000.000 |
| krat | 0,070833333333 | 45.000 | 1500 / 0 / 1000 | 85% | 2% | 50 | 20.000 | 18.000 / 25.000 / 750.000.000 / 360.000.000 |
| keg | 0,0005 | 1.500.000 | 0 / 0 / 20 | 70% | 1% | 100 | 1.000.000 | 150 / 220 / 242.000.000 / 150.000.000 |

Lapis umum: SDM 5 kelompok (LANGSUNG 22 orang, TIDAK_LANGSUNG 8, STAF_PABRIK 6, JUAL 8, UMUM 7), BPJS (Kes 4% batas 12 jt, JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% batas 10 jt), THR bulan 3, bonus bulan 12, utang gaji 5 hari, BPJS 10 hari, akrual 5 hari, DPO bahan 30, DPO lain 20, PPN 11% (porsi masukan 95%), PPh 22% dengan koreksi 40 jt per bulan, PPh 25 150 jt per bulan, pinjaman berjangka 12% (angsuran 150 jt), rekening koran 15% (plafon 6 M, kas minimum 1,5 M), imbalan kerja 6 jt/bulan, pesangon Februari 8 jt, prepaid Januari 60 jt (12 bulan), sewa 40 jt/bulan di muka 24 bulan 12% mulai Februari, capex lini 600 jt + 400 jt, truk dijual Maret 600 jt, lain-lain Februari 3 jt, pendapatan bunga 1 jt/bulan, dividen Maret 1 M.

Neraca pembuka 31 Des 2026: aset 31.896.292.750,00 = liabilitas 18.987.000.000,00 + ekuitas 12.909.292.750,00; `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`.

## 3. Langkah hitung per bulan

### 3.1 Januari 2027 (31 hari, indeks inflasi 1,005)

**Penjualan (K-10..K-14).**

| Produk | Kanal | Kotor | Potongan | Retur | Neto (rinci PDPT_NETO) |
|---|---|---|---|---|---|
| bir dan malt | distributor berizin | 150.000 × 20.000 = 3.000.000.000,00 | 90.000.000,00 | 0,004 × (3.000.000.000,00 − 90.000.000,00) = 11.640.000,00 | 2.898.360.000,00 |
| bir dan malt | pengecer berizin | 40.000 × 21.500 = 860.000.000,00 | 8.600.000,00 | 0,006 × (860.000.000,00 − 8.600.000,00) = 5.108.400,00 | 846.291.600,00 |
| anggur | distributor berizin | 8.000 × 80.000 = 640.000.000,00 | 19.200.000,00 | 0 × (640.000.000,00 − 19.200.000,00) = 0,00 | 620.800.000,00 |
| anggur | pengecer berizin | 4.000 × 86.000 = 344.000.000,00 | 3.440.000,00 | 0,003 × (344.000.000,00 − 3.440.000,00) = 1.021.680,00 | 339.538.320,00 |
| spirit dan minuman campuran | distributor berizin | 15.000 × 150.000 = 2.250.000.000,00 | 67.500.000,00 | 0 × (2.250.000.000,00 − 67.500.000,00) = 0,00 | 2.182.500.000,00 |
| spirit dan minuman campuran | pengecer berizin | 6.000 × 158.000 = 948.000.000,00 | 9.480.000,00 | 0,002 × (948.000.000,00 − 9.480.000,00) = 1.877.040,00 | 936.642.960,00 |

**Rencana barang jadi dan alur unit (K-23, K-21).**

| Produk | Stok awal | Jual | Target akhir | Dihapus | Produksi (VOL_PROD) | Stok akhir | Masuk fermentasi dan distilasi | Masuk pematangan | Masuk pembotolan dan pita |
|---|---|---|---|---|---|---|---|---|---|
| bir dan malt | 90.000,00 | 190.000 | 171.000 × 12 ÷ 31 = 66.193,55 | 450,00 | 190.000 + 66.193,55 + 450,00 − 90.000,00 = 166.643,55 | 66.193,55 | 195.184,16 | 171.762,06 | 170.044,44 |
| anggur | 11.000,00 | 12.000 | 10.500 × 30 ÷ 31 = 10.161,29 | 22,00 | 12.000 + 10.161,29 + 22,00 − 11.000,00 = 11.183,29 | 10.161,29 | 13.471,28 | 11.585,30 | 11.353,59 |
| spirit dan minuman campuran | 16.000,00 | 21.000 | 19.000 × 25 ÷ 31 = 15.322,58 | 0,00 | 21.000 + 15.322,58 + 0,00 − 16.000,00 = 20.322,58 | 15.322,58 | 24.897,34 | 21.162,74 | 20.527,86 |

Unit masuk tahap = produksi ÷ hasil kali rendemen tahap itu sampai hilir.

**Jam dan utilitas (K-20, K-22, K-31).**

| Tahap | Jam tersedia | Jam mesin | Jam orang | Utilisasi |
|---|---|---|---|---|
| fermentasi dan distilasi | 25 hari → 1.140,00 | 151,09 | 296,82 | 0,132539 |
| pematangan | 25 hari → 2.328,00 | 51,68 | 118,63 | 0,022201 |
| pembotolan dan pita | 25 hari → 184,00 | 139,88 | 954,36 | 0,760206 |

Utilisasi penentu 0,760206; faktor serap = min(1; 0,760206 ÷ 0,85) = 0,89436. Jam orang per produk: bir dan malt 961,24, anggur 136,17, spirit dan minuman campuran 272,39; jam mesin per produk: bir dan malt 212,45, anggur 29,60, spirit dan minuman campuran 100,60.

**Produk ikutan (K-23a, K-23b, K-15).**

| Jenis | Terbentuk | NRV/unit | Nilai masuk | Target akhir | Terjual | Rata-rata | Beban pokok | Pendapatan | Biaya olah | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| ampas dan ragi bekas | 15.278,49 | 150,00 × (1 − 10%) = 135,00 | 2.062.595,61 | 18.398,43 × 5 ÷ 31 = 2.967,49 | 2.000,00 + 15.278,49 − 2.967,49 = 14.311,00 | (280.000,00 + 2.062.595,61) ÷ (2.000,00 + 15.278,49) = 135,578754 | 1.940.267,17 | 2.146.649,58 | 214.664,96 | 402.328,44 |
| karbon dioksida | 6.622,90 | 250,00 × (1 − 10%) = 225,00 | 1.490.151,86 | 7.919,37 × 5 ÷ 31 = 1.277,32 | 500,00 + 6.622,90 − 1.277,32 = 5.845,58 | (115.000,00 + 1.490.151,86) ÷ (500,00 + 6.622,90) = 225,350981 | 1.317.307,09 | 1.461.394,89 | 146.139,49 | 287.844,77 |

Kredit produk ikutan per produk (KREDIT_IKUTAN): bir dan malt 2.898.484,72, anggur 206.110,57, spirit dan minuman campuran 448.152,17.

**Bahan (K-24..K-27).**

| Bahan | Pakai (sesudah selisih) | Target akhir | Beli satuan | Beli Rp | Harga rata-rata | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|
| molase dan gula | 30.834,84 | 38.009,07 × 30 ÷ 31 = 36.782,97 | 30.834,84 + 36.782,97 − 35.000,00 = 32.617,80 | × 4.500,00 = 146.780.109,82 | (154.000.000,00 + 146.780.109,82) ÷ (35.000,00 + 32.617,80) = 4448,238483 | 137.160.701,88 | 163.619.407,94 |
| malt dan biji-bijian | 22.115,77 | 26.473,57 × 45 ÷ 31 = 38.429,37 | 22.115,77 + 38.429,37 − 32.000,00 = 28.545,14 | × 14.400,00 = 411.050.050,66 | (448.000.000,00 + 411.050.050,66) ÷ (32.000,00 + 28.545,14) = 14188,587499 | 313.791.569,28 | 545.258.481,37 |
| buah dan anggur | 13.986,07 | 18.538,38 × 20 ÷ 31 = 11.960,24 | 13.986,07 + 11.960,24 − 10.000,00 = 15.946,32 | × 12.000,00 = 191.355.800,80 | (120.000.000,00 + 191.355.800,80) ÷ (10.000,00 + 15.946,32) = 12000 | 167.832.896,02 | 143.522.904,79 |
| ragi dan bahan pembantu | 485,27 | 582,20 × 60 ÷ 31 = 1.126,83 | 485,27 + 1.126,83 − 1.000,00 = 612,10 | × 165.681,82 = 101.413.704,62 | (160.000.000,00 + 101.413.704,62) ÷ (1.000,00 + 612,10) = 162157,333918 | 78.689.645,24 | 182.724.059,38 |
| tutup dan label | 262.466,97 | 319.084,26 × 30 ÷ 31 = 308.791,22 | 262.466,97 + 308.791,22 − 260.000,00 = 311.258,18 | × 700,00 = 217.880.729,20 | (182.000.000,00 + 217.880.729,20) ÷ (260.000,00 + 311.258,18) = 700 | 183.726.876,97 | 216.153.852,24 |

**SDM (K-51..K-58).**

| Kelompok | Orang × dasar upah | Gaji + lembur | Upah harian | THR akru | Bonus akru | BPJS | Biaya SDM | THR dibayar | Utang THR | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 22 × 5.250.000,00 | 127.050.000,00 | 22.045.675,54 | 9.625.000,00 | 9.625.000,00 | 11.827.200,00 | 180.172.875,54 | 0,00 | 89.625.000,00 | 24.047.689,60 | 3.815.225,81 |
| TIDAK_LANGSUNG | 8 × 4.515.000,00 | 37.926.000,00 | 0,00 | 3.010.000,00 | 3.010.000,00 | 3.698.688,00 | 47.644.688,00 | 0,00 | 27.010.000,00 | 6.117.096,77 | 1.193.125,16 |
| STAF_PABRIK | 6 × 8.400.000,00 | 50.400.000,00 | 0,00 | 4.200.000,00 | 4.200.000,00 | 5.160.960,00 | 63.960.960,00 | 0,00 | 40.200.000,00 | 8.129.032,26 | 1.664.825,81 |
| JUAL | 8 × 6.300.000,00 | 50.400.000,00 | 0,00 | 4.200.000,00 | 4.200.000,00 | 5.160.960,00 | 63.960.960,00 | 0,00 | 36.200.000,00 | 8.129.032,26 | 1.664.825,81 |
| UMUM | 7 × 10.500.000,00 | 73.500.000,00 | 0,00 | 6.125.000,00 | 6.125.000,00 | 7.456.400,00 | 93.206.400,00 | 0,00 | 58.125.000,00 | 11.854.838,71 | 2.405.290,32 |

Upah harian engine (UPAH_VARIABEL) = jam orang pembotolan 954,36 × 22.000 × 1,05 = 22.045.675,54.

**Overhead pabrik (K-29..K-32).**

| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Menganggur | Alokasi bir dan malt | Alokasi anggur | Alokasi spirit dan minuman campuran |
|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 47.644.688,00 | 9.528.937,60 | 38.115.750,40 | 34.089.215,28 | 4.026.535,12 | 30.608.450,62 | 4.335.964,31 | 8.673.737,94 |
| staf pabrik | 63.960.960,00 | 0,00 | 63.960.960,00 | 57.204.145,58 | 6.756.814,42 | 40.142.237,81 | 5.686.511,63 | 11.375.396,14 |
| penyusutan pabrik | 83.333.333,33 | 0,00 | 83.333.333,33 | 74.530.027,87 | 8.803.305,46 | 46.209.788,41 | 6.438.881,69 | 21.881.357,77 |
| listrik pabrik | 30.150.000,00 | 18.090.000,00 | 12.060.000,00 | 10.785.985,63 | 1.274.014,37 | 17.903.564,84 | 2.494.686,51 | 8.477.734,29 |
| air dan utilitas | 15.075.000,00 | 7.537.500,00 | 7.537.500,00 | 6.741.241,02 | 796.258,98 | 8.853.043,80 | 1.233.585,00 | 4.192.112,22 |
| pemeliharaan mesin | 45.225.000,00 | 18.090.000,00 | 27.135.000,00 | 24.268.467,68 | 2.866.532,32 | 26.262.915,56 | 3.659.480,21 | 12.436.071,91 |
| pemeliharaan bangunan | 8.040.000,00 | 0,00 | 8.040.000,00 | 7.190.657,09 | 849.342,91 | 3.451.515,40 | 1.438.131,42 | 2.301.010,27 |
| rumah tangga pabrik | 6.030.000,00 | 0,00 | 6.030.000,00 | 5.392.992,82 | 637.007,18 | 3.784.459,99 | 536.103,04 | 1.072.429,79 |
| mutu dan sanitasi | 25.125.000,00 | 7.537.500,00 | 17.587.500,00 | 15.729.562,38 | 1.857.937,62 | 19.567.586,16 | 1.313.162,13 | 2.386.314,09 |
| asuransi pabrik | 10.050.000,00 | 0,00 | 10.050.000,00 | 8.988.321,36 | 1.061.678,64 | 5.572.900,48 | 776.529,13 | 2.638.891,75 |

Penyusutan pabrik = tangki + lini + hak guna gudang = 83.333.333,33. Bagian mengikuti kegiatan = tarif × jam mesin 342,66 × 1,005: listrik pabrik 13.774.778,28, air dan utilitas 5.165.541,86, pemeliharaan mesin 8.609.236,43; jumlah 27.549.556,57, dibagi menurut jam mesin: bir dan malt 17.081.157,97, anggur 2.380.092,16, spirit dan minuman campuran 8.088.306,43. Beban kapasitas menganggur (IDLE) = 28.929.427,03.

**Biaya produksi, WIP, barang jadi (K-28, K-33..K-35).**

| Produk | Bahan | Upah langsung | Energi | Overhead | Kredit ikutan | Biaya produksi | WIP akhir | Biaya selesai | Biaya/botol | Beban pokok | Afkir | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bir dan malt | 439.736.585,87 | 126.433.885,91 | 122.877.967,89 | 219.437.621,05 | 2.898.484,72 | 905.587.576,00 | 905.587.576,00 × 26 ÷ 31 = 759.525.063,74 | 905.587.576,00 + 780.000.000,00 − 759.525.063,74 = 926.062.512,26 | (423.000.000,00 + 926.062.512,26) ÷ (90.000,00 + 166.643,55) = 5256,561175 | 998.746.623,24 | 2.365.452,53 | 347.950.436,49 |
| anggur | 197.938.166,81 | 17.910.505,29 | 4.666.594,45 | 30.293.127,23 | 206.110,57 | 250.602.283,20 | 250.602.283,20 × 49 ÷ 31 = 396.113.286,36 | 250.602.283,20 + 330.000.000,00 − 396.113.286,36 = 184.488.996,85 | (286.000.000,00 + 184.488.996,85) ÷ (11.000,00 + 11.183,29) = 21209,161942 | 254.509.943,30 | 466.601,56 | 215.512.451,99 |
| spirit dan minuman campuran | 243.526.936,70 | 35.828.484,33 | 39.242.686,25 | 83.523.362,59 | 448.152,17 | 401.673.317,70 | 401.673.317,70 × 40 ÷ 31 = 518.288.151,87 | 401.673.317,70 + 450.000.000,00 − 518.288.151,87 = 333.385.165,83 | (336.000.000,00 + 333.385.165,83) ÷ (16.000,00 + 20.322,58) = 18428,898882 | 387.006.876,51 | 0,00 | 282.378.289,31 |

**Pita, cukai melekat, utang cukai, NRV (K-18..K-19).**

| Produk | Pita terpakai | Target pita | Pita ditebus | Nilai tebus | Rata-rata pita | Nilai terpakai | Saldo pita | Cukai melekat/botol | Beban cukai jual | Beban lunas keluar | Beban cukai musnah | Saldo cukai melekat |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bir dan malt | 0,00 | 0,00 × 0 ÷ 31 = 0,00 | 0,00 + 0,00 − 0,00 = 0,00 | 0,00 | 0 | 0,00 | 0,00 | (0,00 + 0,00) ÷ (90.000,00 + 166.643,55) = 0 | 0,00 | 1.767.000.000,00 | 0,00 | 0,00 |
| anggur | 11.239,21 | 14.897,43 × 30 ÷ 31 = 14.416,87 | 11.239,21 + 14.416,87 − 12.000,00 = 13.656,08 | 358.472.071,94 | 26250 | 295.029.177,82 | 378.442.894,12 | (290.193.750,00 + 295.029.177,82) ÷ (11.000,00 + 11.183,29) = 26381,25 | 316.575.000,00 | 0,00 | 290.193,75 | 268.067.540,32 |
| spirit dan minuman campuran | 20.383,55 | 25.181,31 × 30 ÷ 31 = 24.369,01 | 20.383,55 + 24.369,01 − 21.000,00 = 23.752,56 | 2.327.750.572,32 | 98000 | 1.997.587.741,94 | 2.388.162.830,39 | (1.572.704.000,00 + 1.997.587.741,94) ÷ (16.000,00 + 20.322,58) = 98294 | 2.064.174.000,00 | 0,00 | 0,00 | 1.506.117.741,94 |

| Produk | Cukai timbul | Utang cukai akhir | Cadangan NRV | Beban NRV |
|---|---|---|---|---|
| bir dan malt | (0,00 + 190.000 × 1) × 9.300,00 = 1.767.000.000,00 | × 1 × 30 ÷ 31 = 1.710.000.000,00 | 66.193,55 × max(0; 5256,561175 + 0 − 9.000) = 0,00 | 0,00 |
| anggur | (13.656,08 + 12.000 × 0) × 26.250,00 = 358.472.071,94 | × 0,8 × 60 ÷ 31 = 555.053.530,75 | 10.161,29 × max(0; 21209,161942 + 26381,25 − 75.000) = 0,00 | 0,00 |
| spirit dan minuman campuran | (23.752,56 + 21.000 × 0) × 98.000,00 = 2.327.750.572,32 | × 0,8 × 60 ÷ 31 = 3.604.258.950,69 | 15.322,58 × max(0; 18428,898882 + 98294 − 130.000) = 0,00 | 0,00 |

Biaya jaminan penundaan = 5.869.312.481,44 × 1,2% ÷ 12 = 5.869.312,48 (beban keuangan).

**Kemasan beredar (K-19a).**

| Kemasan | Keluar | Kembali | Hilang | Beli Rp | Penyusutan | Nilai buku/unit | Penghapusan | Saldo neto | Jaminan akhir | Hangus |
|---|---|---|---|---|---|---|---|---|---|---|
| botol beredar | 189.550,00 | 176.000,00 | 8.800,00 | 60.000.000,00 | 189.550,00 × 3.000 ÷ 20 = 28.432.500,00 | (540.000.000,00 + 60.000.000,00 − 28.432.500,00) ÷ (300.000,00 + 20.000,00) = 1786,148438 | 15.718.106,25 | 555.849.393,75 | 220.000.000,00 + (189.550,00 − 176.000,00 − 8.800,00) × 1.000 = 224.750.000,00 | 8.800.000,00 |
| krat | 15.795,83 | 15.300,00 | 360,00 | 67.500.000,00 | 15.795,83 × 45.000 ÷ 50 = 14.216.250,00 | (750.000.000,00 + 67.500.000,00 − 14.216.250,00) ÷ (25.000,00 + 1.500,00) = 30312,59434 | 10.912.533,96 | 792.371.216,04 | 360.000.000,00 + (15.795,83 − 15.300,00 − 360,00) × 20.000 = 362.716.666,67 | 7.200.000,00 |
| keg | 111,50 | 105,00 | 1,50 | 0,00 | 111,50 × 1.500.000 ÷ 100 = 1.672.500,00 | (242.000.000,00 + 0,00 − 1.672.500,00) ÷ (220,00 + 0,00) = 1092397,727273 | 1.638.596,59 | 238.688.903,41 | 150.000.000,00 + (111,50 − 105,00 − 1,50) × 1.000.000 = 155.000.000,00 | 1.500.000,00 |

**Laba rugi (K-37, K-44, K-45, K-100).**

| Pos | Rincian | Nilai |
|---|---|---|
| Pendapatan bersih | neto 7.824.132.880,00 + produk ikutan 3.608.044,47 | 7.827.740.924,47 |
| Beban pokok penjualan | produk 1.640.263.443,06 + menganggur 28.929.427,03 + afkir 2.832.054,09 + ikutan 3.257.574,26 + cukai 4.148.039.193,75 + NRV 0,00 + penyusutan kemasan 44.321.250,00 + penghapusan kemasan 28.269.236,80 | 5.895.912.178,99 |
| Laba kotor |  | 1.931.828.745,48 |
| Beban penjualan | kirim 76.900.000,00 + komisi 57.016.600,00 + promosi 120.600.000,00 + listing 15.000.000,00 + SDM JUAL 63.960.960,00 + penyusutan truk 11.458.333,33 + kerugian piutang -12.833.882,69 + olah ikutan 360.804,45 | 332.462.815,09 |
| Beban umum | beban tunai 39.195.000,00 + SDM UMUM 93.206.400,00 + penyusutan 4.166.666,67 + imbalan 6.000.000,00 + amortisasi 8.333.333,33 | 150.901.400,00 |
| Lain-lain | laba lepas 0,00 + input 0,00 + jaminan hangus 17.500.000,00 | 17.500.000,00 |
| Laba usaha |  | 1.465.964.530,39 |
| Penyusutan total | aset tetap 98.958.333,33 + hak guna 0,00 + kemasan 72.590.486,80 | 171.548.820,14 |
| EBITDA |  | 1.637.513.350,52 |
| Beban keuangan bersih | bunga berjangka 80.000.000,00 + bunga RK 18.750.000,00 + bunga sewa 0,00 + jaminan cukai 5.869.312,48 − bunga 1.000.000,00 | 103.619.312,48 |
| Laba sebelum pajak |  | 1.362.345.217,91 |
| PPh tahun berjalan | max(0; 1.402.345.217,91) × 22% | 308.515.947,94 |
| Beban pajak kini | selisih PPh tahun berjalan | 308.515.947,94 |
| Laba bersih = laba komprehensif |  | 1.053.829.269,97 |

**Pajak dan modal kerja (K-80..K-96).**

| Pos | Rincian | Nilai |
|---|---|---|
| PPN keluaran | (7.824.132.880,00 + 3.608.044,47) × 11% | 861.051.501,69 |
| Dasar non-bahan | beban umum 39.195.000,00 + pool tunai 167.244.556,57 + energi 166.787.248,58 + kirim 76.900.000,00 + promosi 120.600.000,00 + listing 15.000.000,00 + olah 360.804,45 | 586.087.609,60 |
| PPN masukan | (bahan 1.068.480.395,10 + non-bahan 586.087.609,60 + capex 600.000.000,00 + kemasan 127.500.000,00) × 11% × 95% | 248.926.106,49 |
| Saldo PPN | 700.000.000,00 + 861.051.501,69 − 248.926.106,49 − setor 700.000.000,00 | 612.125.395,20 |
| Utang PPh | 0,00 + 308.515.947,94 − 150.000.000,00 | 158.515.947,94 |
| Piutang | 5.701.660.000,00 × 1,11 × 30 ÷ 31 + 2.122.472.880,00 × 1,11 × 21 ÷ 31 | 7.720.649.059,12 |
| Cadangan kerugian piutang |  | 93.166.117,31 |
| Persediaan | bahan 1.251.278.705,71 + WIP 1.673.926.501,97 + jadi 845.841.177,79 + ikutan 690.173,21 + pita 2.766.605.724,51 + cukai melekat 1.774.185.282,26 − cadangan 0,00 | 8.312.527.565,44 |
| Biaya dibayar di muka | 40.000.000,00 + 60.000.000,00 − 8.333.333,33 | 91.666.666,67 |
| Aset modal kerja |  | 16.031.677.173,92 |
| Utang usaha bahan | 1.068.480.395,10 × 1,1045 × 30 ÷ 31 | 1.142.067.673,92 |
| Utang lain-lain | 586.087.609,60 × 1,1045 × 20 ÷ 31 | 417.634.686,97 |
| Akrual | (39.195.000,00 + 167.244.556,57 + 166.787.248,58) × 5 ÷ 31 | 60.197.871,80 |
| Utang THR / gaji / BPJS / bonus | 251.160.000,00 / 58.277.689,60 / 10.743.292,90 / 27.160.000,00 | 347.340.982,51 |
| Liabilitas imbalan | 700.000.000,00 + 6.000.000,00 − 0,00 | 706.000.000,00 |
| Utang cukai + jaminan kemasan | 5.869.312.481,44 + 742.466.666,67 | 6.611.779.148,11 |
| Liabilitas modal kerja | termasuk saldo PPN dan utang PPh bertanda | 10.055.661.706,44 |

**Arus kas dan neraca (K-71, K-102, K-103).**

| Pos | Rincian | Nilai |
|---|---|---|
| Arus kas operasi | 1.053.829.269,97 + 171.548.820,14 − 0,00 − (16.031.677.173,92 − 16.539.292.750,00) + (10.055.661.706,44 − 9.487.000.000,00) | 2.301.655.372,62 |
| Arus kas investasi | hasil 0,00 − capex 600.000.000,00 − kemasan 127.500.000,00 | -727.500.000,00 |
| Pendanaan sebelum RK | − angsuran 150.000.000,00 − pokok sewa 0,00 − dividen 0,00 | -150.000.000,00 |
| Kas sebelum RK | 3.000.000.000,00 + 2.301.655.372,62 + -727.500.000,00 + -150.000.000,00 | 4.424.155.372,62 |
| Penarikan (pelunasan) RK | kas minimum 1,5 M; saldo RK awal 1.500.000.000,00 | -1.500.000.000,00 |
| Arus kas pendanaan |  | -1.650.000.000,00 |
| Arus kas bersih |  | -75.844.627,38 |
| Kas akhir | sama dengan kas metode langsung 2.924.155.372,62 | 2.924.155.372,62 |
| Aset tetap neto + AdP + hak guna + kemasan | 16.350.000.000,00 − 5.623.958.333,33 + 600.000.000,00 + 0,00 + 1.586.909.513,20 | 12.912.951.179,86 |
| Jumlah aset |  | 31.868.783.726,41 |
| Jumlah liabilitas | MK 10.055.661.706,44 + berjangka 7.850.000.000,00 + RK 0,00 + sewa 0,00 | 17.905.661.706,44 |
| Ekuitas | modal 11.000.000.000,00 + saldo laba 1.909.292.750,00 + 1.053.829.269,97 − 0,00 | 13.963.122.019,97 |
| Selisih aset − liabilitas − ekuitas |  | 0,00 |


### 3.2 Februari 2027 (28 hari, indeks inflasi 1,010025)

**Penjualan (K-10..K-14).**

| Produk | Kanal | Kotor | Potongan | Retur | Neto (rinci PDPT_NETO) |
|---|---|---|---|---|---|
| bir dan malt | distributor berizin | 135.000 × 20.000 = 2.700.000.000,00 | 81.000.000,00 | 0,004 × (2.700.000.000,00 − 81.000.000,00) = 10.476.000,00 | 2.608.524.000,00 |
| bir dan malt | pengecer berizin | 36.000 × 21.500 = 774.000.000,00 | 7.740.000,00 | 0,006 × (774.000.000,00 − 7.740.000,00) = 4.597.560,00 | 761.662.440,00 |
| anggur | distributor berizin | 7.000 × 56.000 = 392.000.000,00 | 11.760.000,00 | 0 × (392.000.000,00 − 11.760.000,00) = 0,00 | 380.240.000,00 |
| anggur | pengecer berizin | 3.500 × 60.000 = 210.000.000,00 | 2.100.000,00 | 0,003 × (210.000.000,00 − 2.100.000,00) = 623.700,00 | 207.276.300,00 |
| spirit dan minuman campuran | distributor berizin | 13.500 × 150.000 = 2.025.000.000,00 | 60.750.000,00 | 0 × (2.025.000.000,00 − 60.750.000,00) = 0,00 | 1.964.250.000,00 |
| spirit dan minuman campuran | pengecer berizin | 5.500 × 158.000 = 869.000.000,00 | 8.690.000,00 | 0,002 × (869.000.000,00 − 8.690.000,00) = 1.720.620,00 | 858.589.380,00 |

**Rencana barang jadi dan alur unit (K-23, K-21).**

| Produk | Stok awal | Jual | Target akhir | Dihapus | Produksi (VOL_PROD) | Stok akhir | Masuk fermentasi dan distilasi | Masuk pematangan | Masuk pembotolan dan pita |
|---|---|---|---|---|---|---|---|---|---|
| bir dan malt | 66.193,55 | 171.000 | 216.000 × 12 ÷ 28 = 92.571,43 | 330,97 | 171.000 + 92.571,43 + 330,97 − 66.193,55 = 197.708,85 | 92.571,43 | 231.569,93 | 203.781,54 | 201.743,72 |
| anggur | 10.161,29 | 10.500 | 13.500 × 30 ÷ 28 = 14.464,29 | 20,32 | 10.500 + 14.464,29 + 20,32 − 10.161,29 = 14.823,32 | 14.464,29 | 17.856,02 | 15.356,18 | 15.049,05 |
| spirit dan minuman campuran | 15.322,58 | 19.000 | 24.000 × 25 ÷ 28 = 21.428,57 | 0,00 | 19.000 + 21.428,57 + 0,00 − 15.322,58 = 25.105,99 | 21.428,57 | 30.757,53 | 26.143,90 | 25.359,59 |

Unit masuk tahap = produksi ÷ hasil kali rendemen tahap itu sampai hilir.

**Jam dan utilitas (K-20, K-22, K-31).**

| Tahap | Jam tersedia | Jam mesin | Jam orang | Utilisasi |
|---|---|---|---|---|
| fermentasi dan distilasi | 23 hari → 1.048,80 | 183,81 | 359,55 | 0,175254 |
| pematangan | 23 hari → 2.141,76 | 62,59 | 143,39 | 0,029221 |
| pembotolan dan pita | 23 hari → 169,28 | 169,18 | 1.154,49 | 0,99943 |

Utilisasi penentu 0,99943; faktor serap = min(1; 0,99943 ÷ 0,85) = 1. Jam orang per produk: bir dan malt 1.140,44, anggur 180,49, spirit dan minuman campuran 336,51; jam mesin per produk: bir dan malt 252,06, anggur 39,24, spirit dan minuman campuran 124,28.

**Produk ikutan (K-23a, K-23b, K-15).**

| Jenis | Terbentuk | NRV/unit | Nilai masuk | Target akhir | Terjual | Rata-rata | Beban pokok | Pendapatan | Biaya olah | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| ampas dan ragi bekas | 18.398,43 | 150,00 × (1 − 10%) = 135,00 | 2.483.788,15 | 18.437,64 × 5 ÷ 28 = 3.292,44 | 2.967,49 + 18.398,43 − 3.292,44 = 18.073,48 | (402.328,44 + 2.483.788,15) ÷ (2.967,49 + 18.398,43) = 135,080383 | 2.441.373,12 | 2.711.022,59 | 271.102,26 | 444.743,47 |
| karbon dioksida | 7.919,37 | 250,00 × (1 − 10%) = 225,00 | 1.781.858,02 | 8.120,75 × 5 ÷ 28 = 1.450,13 | 1.277,32 + 7.919,37 − 1.450,13 = 7.746,55 | (287.844,77 + 1.781.858,02) ÷ (1.277,32 + 7.919,37) = 225,048747 | 1.743.352,13 | 1.936.638,34 | 193.663,83 | 326.350,65 |

Kredit produk ikutan per produk (KREDIT_IKUTAN): bir dan malt 3.438.813,45, anggur 273.197,11, spirit dan minuman campuran 553.635,61.

**Bahan (K-24..K-27).**

| Bahan | Pakai (sesudah selisih) | Target akhir | Beli satuan | Beli Rp | Harga rata-rata | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|
| molase dan gula | 38.009,07 | 33.777,76 × 30 ÷ 28 = 36.190,46 | 38.009,07 + 36.190,46 − 36.782,97 = 37.416,56 | × 4.500,00 = 168.374.520,81 | (163.619.407,94 + 168.374.520,81) ÷ (36.782,97 + 37.416,56) = 4474,340239 | 170.065.491,54 | 161.928.437,21 |
| malt dan biji-bijian | 26.473,57 | 26.740,24 × 45 ÷ 28 = 42.975,39 | 26.473,57 + 42.975,39 − 38.429,37 = 31.019,59 | × 14.533,33 = 450.817.989,27 | (545.258.481,37 + 450.817.989,27) ÷ (38.429,37 + 31.019,59) = 14342,569268 | 379.698.955,94 | 616.377.514,71 |
| buah dan anggur | 18.538,38 | 15.169,00 × 20 ÷ 28 = 10.835,00 | 18.538,38 + 10.835,00 − 11.960,24 = 17.413,13 | × 12.000,00 = 208.957.591,76 | (143.522.904,79 + 208.957.591,76) ÷ (11.960,24 + 17.413,13) = 12000 | 222.460.502,42 | 130.019.994,13 |
| ragi dan bahan pembantu | 582,20 | 588,59 × 60 ÷ 28 = 1.261,26 | 582,20 + 1.261,26 − 1.126,83 = 716,63 | × 167.215,91 = 119.831.104,43 | (182.724.059,38 + 119.831.104,43) ÷ (1.126,83 + 716,63) = 164123,803255 | 95.552.302,22 | 207.002.861,59 |
| tutup dan label | 319.084,26 | 311.218,96 × 30 ÷ 28 = 333.448,89 | 319.084,26 + 333.448,89 − 308.791,22 = 343.741,93 | × 700,00 = 240.619.351,15 | (216.153.852,24 + 240.619.351,15) ÷ (308.791,22 + 343.741,93) = 700 | 223.358.980,65 | 233.414.222,74 |

**SDM (K-51..K-58).**

| Kelompok | Orang × dasar upah | Gaji + lembur | Upah harian | THR akru | Bonus akru | BPJS | Biaya SDM | THR dibayar | Utang THR | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 22 × 5.250.000,00 | 127.050.000,00 | 26.668.700,45 | 9.625.000,00 | 9.625.000,00 | 11.827.200,00 | 184.795.900,45 | 0,00 | 99.250.000,00 | 27.449.767,94 | 4.224.000,00 |
| TIDAK_LANGSUNG | 8 × 4.515.000,00 | 37.926.000,00 | 0,00 | 3.010.000,00 | 3.010.000,00 | 3.698.688,00 | 47.644.688,00 | 0,00 | 30.020.000,00 | 6.772.500,00 | 1.320.960,00 |
| STAF_PABRIK | 6 × 8.400.000,00 | 50.400.000,00 | 0,00 | 4.200.000,00 | 4.200.000,00 | 5.160.960,00 | 63.960.960,00 | 0,00 | 44.400.000,00 | 9.000.000,00 | 1.843.200,00 |
| JUAL | 8 × 6.300.000,00 | 50.400.000,00 | 0,00 | 4.200.000,00 | 4.200.000,00 | 5.160.960,00 | 63.960.960,00 | 0,00 | 40.400.000,00 | 9.000.000,00 | 1.843.200,00 |
| UMUM | 7 × 10.500.000,00 | 73.500.000,00 | 0,00 | 6.125.000,00 | 6.125.000,00 | 7.456.400,00 | 93.206.400,00 | 0,00 | 64.250.000,00 | 13.125.000,00 | 2.663.000,00 |

Upah harian engine (UPAH_VARIABEL) = jam orang pembotolan 1.154,49 × 22.000 × 1,05 = 26.668.700,45.

**Overhead pabrik (K-29..K-32).**

| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Menganggur | Alokasi bir dan malt | Alokasi anggur | Alokasi spirit dan minuman campuran |
|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 47.644.688,00 | 9.528.937,60 | 38.115.750,40 | 38.115.750,40 | 0,00 | 32.783.011,26 | 5.188.375,73 | 9.673.301,00 |
| staf pabrik | 63.960.960,00 | 0,00 | 63.960.960,00 | 63.960.960,00 | 0,00 | 44.009.793,33 | 6.965.172,97 | 12.985.993,71 |
| penyusutan pabrik | 128.468.035,22 | 0,00 | 128.468.035,22 | 128.468.035,22 | 0,00 | 77.919.147,77 | 12.129.946,45 | 38.418.941,00 |
| listrik pabrik | 30.300.750,00 | 18.180.450,00 | 12.120.300,00 | 12.120.300,00 | 0,00 | 18.378.179,54 | 2.860.995,53 | 9.061.574,92 |
| air dan utilitas | 15.150.375,00 | 7.575.187,50 | 7.575.187,50 | 7.575.187,50 | 0,00 | 9.189.089,77 | 1.430.497,77 | 4.530.787,46 |
| pemeliharaan mesin | 45.451.125,00 | 18.180.450,00 | 27.270.675,00 | 27.270.675,00 | 0,00 | 27.567.269,31 | 4.291.493,30 | 13.592.362,39 |
| pemeliharaan bangunan | 8.080.200,00 | 0,00 | 8.080.200,00 | 8.080.200,00 | 0,00 | 3.878.496,00 | 1.616.040,00 | 2.585.664,00 |
| rumah tangga pabrik | 6.060.150,00 | 0,00 | 6.060.150,00 | 6.060.150,00 | 0,00 | 4.169.824,05 | 659.933,70 | 1.230.392,25 |
| mutu dan sanitasi | 25.250.625,00 | 7.575.187,50 | 17.675.437,50 | 17.675.437,50 | 0,00 | 21.007.872,00 | 1.575.075,52 | 2.667.677,48 |
| asuransi pabrik | 10.100.250,00 | 0,00 | 10.100.250,00 | 10.100.250,00 | 0,00 | 6.126.059,85 | 953.665,18 | 3.020.524,97 |

Penyusutan pabrik = tangki + lini + hak guna gudang = 128.468.035,22. Bagian mengikuti kegiatan = tarif × jam mesin 415,58 × 1,010025: listrik pabrik 16.789.658,57, air dan utilitas 6.296.121,96, pemeliharaan mesin 10.493.536,60; jumlah 33.579.317,13, dibagi menurut jam mesin: bir dan malt 20.366.714,33, anggur 3.170.557,70, spirit dan minuman campuran 10.042.045,10. Beban kapasitas menganggur (IDLE) = 0,00.

**Biaya produksi, WIP, barang jadi (K-28, K-33..K-35).**

| Produk | Bahan | Upah langsung | Energi | Overhead | Kredit ikutan | Biaya produksi | WIP akhir | Biaya selesai | Biaya/botol | Beban pokok | Afkir | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bir dan malt | 525.879.396,24 | 127.153.022,52 | 146.513.513,49 | 265.395.457,21 | 3.438.813,45 | 1.061.502.576,01 | 1.061.502.576,01 × 26 ÷ 28 = 985.680.963,44 | 1.061.502.576,01 + 759.525.063,74 − 985.680.963,44 = 835.346.676,32 | (347.950.436,49 + 835.346.676,32) ÷ (66.193,55 + 197.708,85) = 4483,843759 | 766.737.282,86 | 1.484.007,64 | 415.075.822,30 |
| anggur | 262.442.442,92 | 20.123.766,28 | 6.216.442,87 | 40.841.753,85 | 273.197,11 | 329.351.208,81 | 329.351.208,81 × 49 ÷ 28 = 576.364.615,42 | 329.351.208,81 + 396.113.286,36 − 576.364.615,42 = 149.099.879,75 | (215.512.451,99 + 149.099.879,75) ÷ (10.161,29 + 14.823,32) = 14593,47801 | 153.231.519,10 | 296.577,13 | 211.084.235,50 |
| spirit dan minuman campuran | 302.814.393,60 | 37.519.111,66 | 48.721.797,15 | 107.809.264,29 | 553.635,61 | 496.310.931,09 | 496.310.931,09 × 40 ÷ 28 = 709.015.615,84 | 496.310.931,09 + 518.288.151,87 − 709.015.615,84 = 305.583.467,12 | (282.378.289,31 + 305.583.467,12) ÷ (15.322,58 + 25.105,99) = 14543,223657 | 276.321.249,49 | 0,00 | 311.640.506,94 |

**Pita, cukai melekat, utang cukai, NRV (K-18..K-19).**

| Produk | Pita terpakai | Target pita | Pita ditebus | Nilai tebus | Rata-rata pita | Nilai terpakai | Saldo pita | Cukai melekat/botol | Beban cukai jual | Beban lunas keluar | Beban cukai musnah | Saldo cukai melekat |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bir dan malt | 0,00 | 0,00 × 0 ÷ 28 = 0,00 | 0,00 + 0,00 − 0,00 = 0,00 | 0,00 | 0 | 0,00 | 0,00 | (0,00 + 0,00) ÷ (66.193,55 + 197.708,85) = 0 | 0,00 | 1.590.300.000,00 | 0,00 | 0,00 |
| anggur | 14.897,43 | 12.189,80 × 30 ÷ 28 = 13.060,51 | 14.897,43 + 13.060,51 − 14.416,87 = 13.541,07 | 355.453.022,61 | 26250 | 391.057.657,26 | 342.838.259,47 | (268.067.540,32 + 391.057.657,26) ÷ (10.161,29 + 14.823,32) = 26381,25 | 277.003.125,00 | 0,00 | 268.067,54 | 381.585.937,50 |
| spirit dan minuman campuran | 25.181,31 | 21.992,05 × 30 ÷ 28 = 23.562,91 | 25.181,31 + 23.562,91 − 24.369,01 = 24.375,21 | 2.388.770.266,39 | 98000 | 2.467.768.258,06 | 2.309.164.838,71 | (1.506.117.741,94 + 2.467.768.258,06) ÷ (15.322,58 + 25.105,99) = 98294 | 1.867.586.000,00 | 0,00 | 0,00 | 2.106.300.000,00 |

| Produk | Cukai timbul | Utang cukai akhir | Cadangan NRV | Beban NRV |
|---|---|---|---|---|
| bir dan malt | (0,00 + 171.000 × 1) × 9.300,00 = 1.590.300.000,00 | × 1 × 30 ÷ 28 = 1.703.892.857,14 | 92.571,43 × max(0; 4483,843759 + 0 − 9.000) = 0,00 | 0,00 |
| anggur | (13.541,07 + 10.500 × 0) × 26.250,00 = 355.453.022,61 | × 0,8 × 60 ÷ 28 = 609.348.038,75 | 14.464,29 × max(0; 14593,47801 + 26381,25 − 40.000) = 14.098.744,43 | 14.098.744,43 |
| spirit dan minuman campuran | (24.375,21 + 19.000 × 0) × 98.000,00 = 2.388.770.266,39 | × 0,8 × 60 ÷ 28 = 4.095.034.742,38 | 21.428,57 × max(0; 14543,223657 + 98294 − 130.000) = 0,00 | 0,00 |

Biaya jaminan penundaan = 6.408.275.638,28 × 1,2% ÷ 12 = 6.408.275,64 (beban keuangan).

**Kemasan beredar (K-19a).**

| Kemasan | Keluar | Kembali | Hilang | Beli Rp | Penyusutan | Nilai buku/unit | Penghapusan | Saldo neto | Jaminan akhir | Hangus |
|---|---|---|---|---|---|---|---|---|---|---|
| botol beredar | 170.425,00 | 179.800,00 | 8.990,00 | 45.000.000,00 | 170.425,00 × 3.000 ÷ 20 = 25.563.750,00 | (555.849.393,75 + 45.000.000,00 − 25.563.750,00) ÷ (311.200,00 + 15.000,00) = 1763,597927 | 15.854.745,36 | 559.430.898,39 | 224.750.000,00 + (170.425,00 − 179.800,00 − 8.990,00) × 1.000 = 206.385.000,00 | 8.990.000,00 |
| krat | 14.202,08 | 15.415,46 | 362,72 | 0,00 | 14.202,08 × 45.000 ÷ 50 = 12.781.875,00 | (792.371.216,04 + 0,00 − 12.781.875,00) ÷ (26.140,00 + 0,00) = 29823,616719 | 10.817.522,84 | 768.771.818,19 | 362.716.666,67 + (14.202,08 − 15.415,46 − 362,72) × 20.000 = 331.194.833,33 | 7.254.333,33 |
| keg | 100,25 | 108,50 | 1,55 | 0,00 | 100,25 × 1.500.000 ÷ 100 = 1.503.750,00 | (238.688.903,41 + 0,00 − 1.503.750,00) ÷ (218,50 + 0,00) = 1085515,576243 | 1.682.549,14 | 235.502.604,27 | 155.000.000,00 + (100,25 − 108,50 − 1,55) × 1.000.000 = 145.200.000,00 | 1.550.000,00 |

**Laba rugi (K-37, K-44, K-45, K-100).**

| Pos | Rincian | Nilai |
|---|---|---|
| Pendapatan bersih | neto 6.780.542.120,00 + produk ikutan 4.647.660,93 | 6.785.189.780,93 |
| Beban pokok penjualan | produk 1.196.290.051,45 + menganggur 0,00 + afkir 1.780.584,78 + ikutan 4.184.725,25 + cukai 3.735.157.192,54 + NRV 14.098.744,43 + penyusutan kemasan 39.849.375,00 + penghapusan kemasan 28.354.817,35 | 5.019.715.490,80 |
| Laba kotor |  | 1.765.474.290,13 |
| Beban penjualan | kirim 69.150.000,00 + komisi 49.530.140,00 + promosi 121.203.000,00 + listing 15.000.000,00 + SDM JUAL 63.960.960,00 + penyusutan truk 11.458.333,33 + kerugian piutang -3.832.286,18 + olah ikutan 464.766,09 | 326.934.913,24 |
| Beban umum | beban tunai 39.390.975,00 + SDM UMUM 93.206.400,00 + penyusutan 4.166.666,67 + imbalan 6.000.000,00 + amortisasi 8.333.333,33 | 151.097.375,00 |
| Lain-lain | laba lepas 0,00 + input 3.000.000,00 + jaminan hangus 17.794.333,33 | 20.794.333,33 |
| Laba usaha |  | 1.308.236.335,22 |
| Penyusutan total | aset tetap 108.333.333,33 + hak guna 35.759.701,88 + kemasan 68.204.192,35 | 212.297.227,57 |
| EBITDA |  | 1.520.533.562,79 |
| Beban keuangan bersih | bunga berjangka 78.500.000,00 + bunga RK 0,00 + bunga sewa 0,00 + jaminan cukai 6.408.275,64 − bunga 1.000.000,00 | 83.908.275,64 |
| Laba sebelum pajak |  | 1.224.328.059,58 |
| PPh tahun berjalan | max(0; 2.666.673.277,49) × 22% | 586.668.121,05 |
| Beban pajak kini | selisih PPh tahun berjalan | 278.152.173,11 |
| Laba bersih = laba komprehensif |  | 946.175.886,47 |

**Pajak dan modal kerja (K-80..K-96).**

| Pos | Rincian | Nilai |
|---|---|---|
| PPN keluaran | (6.780.542.120,00 + 4.647.660,93) × 11% | 746.370.875,90 |
| Dasar non-bahan | beban umum 39.390.975,00 + pool tunai 173.972.792,13 + energi 201.451.753,51 + kirim 69.150.000,00 + promosi 121.203.000,00 + listing 15.000.000,00 + olah 464.766,09 | 620.633.286,73 |
| PPN masukan | (bahan 1.188.600.557,42 + non-bahan 620.633.286,73 + capex 400.000.000,00 + kemasan 45.000.000,00) × 11% × 95% | 235.567.436,71 |
| Saldo PPN | 612.125.395,20 + 746.370.875,90 − 235.567.436,71 − setor 612.125.395,20 | 510.803.439,19 |
| Utang PPh | 158.515.947,94 + 278.152.173,11 − 150.000.000,00 | 286.668.121,05 |
| Piutang | 4.953.014.000,00 × 1,11 × 30 ÷ 28 + 1.827.528.120,00 × 1,11 × 21 ÷ 28 | 7.411.965.952,76 |
| Cadangan kerugian piutang |  | 89.333.831,13 |
| Persediaan | bahan 1.348.743.030,37 + WIP 2.271.061.194,70 + jadi 937.800.564,74 + ikutan 771.094,12 + pita 2.652.003.098,18 + cukai melekat 2.487.885.937,50 − cadangan 14.098.744,43 | 9.684.166.175,18 |
| Biaya dibayar di muka | 91.666.666,67 + 0,00 − 8.333.333,33 | 83.333.333,33 |
| Aset modal kerja |  | 17.090.131.630,15 |
| Utang usaha bahan | 1.188.600.557,42 × 1,1045 × 30 ÷ 28 | 1.406.581.409,65 |
| Utang lain-lain | 620.633.286,73 × 1,1045 × 20 ÷ 28 | 489.635.332,28 |
| Akrual | (39.390.975,00 + 173.972.792,13 + 201.451.753,51) × 5 ÷ 28 | 74.074.200,11 |
| Utang THR / gaji / BPJS / bonus | 278.320.000,00 / 65.347.267,94 / 11.894.360,00 / 54.320.000,00 | 409.881.627,94 |
| Liabilitas imbalan | 706.000.000,00 + 6.000.000,00 − 8.000.000,00 | 704.000.000,00 |
| Utang cukai + jaminan kemasan | 6.408.275.638,28 + 682.779.833,33 | 7.091.055.471,61 |
| Liabilitas modal kerja | termasuk saldo PPN dan utang PPh bertanda | 10.972.699.601,83 |

**Arus kas dan neraca (K-71, K-102, K-103).**

| Pos | Rincian | Nilai |
|---|---|---|
| Arus kas operasi | 946.175.886,47 + 212.297.227,57 − 0,00 − (17.090.131.630,15 − 16.031.677.173,92) + (10.972.699.601,83 − 10.055.661.706,44) | 1.017.056.553,21 |
| Arus kas investasi | hasil 0,00 − capex 400.000.000,00 − kemasan 45.000.000,00 | -445.000.000,00 |
| Pendanaan sebelum RK | − angsuran 150.000.000,00 − pokok sewa 40.000.000,00 − dividen 0,00 | -190.000.000,00 |
| Kas sebelum RK | 2.924.155.372,62 + 1.017.056.553,21 + -445.000.000,00 + -190.000.000,00 | 3.306.211.925,83 |
| Penarikan (pelunasan) RK | kas minimum 1,5 M; saldo RK awal 0,00 | 0,00 |
| Arus kas pendanaan |  | -190.000.000,00 |
| Arus kas bersih |  | 382.056.553,21 |
| Kas akhir | sama dengan kas metode langsung 3.306.211.925,83 | 3.306.211.925,83 |
| Aset tetap neto + AdP + hak guna + kemasan | 17.350.000.000,00 − 5.732.291.666,67 + 0,00 + 822.473.143,32 + 1.563.705.320,85 | 14.003.886.797,50 |
| Jumlah aset |  | 34.400.230.353,48 |
| Jumlah liabilitas | MK 10.972.699.601,83 + berjangka 7.700.000.000,00 + RK 0,00 + sewa 818.232.845,21 | 19.490.932.447,04 |
| Ekuitas | modal 11.000.000.000,00 + saldo laba 2.963.122.019,97 + 946.175.886,47 − 0,00 | 14.909.297.906,44 |
| Selisih aset − liabilitas − ekuitas |  | 0,00 |

Sewa: nilai kini 40 jt × anuitas di muka 24 bulan 1% = 858.232.845,21; penyusutan hak guna 35.759.701,88 per bulan; liabilitas akhir Februari 818.232.845,21.


### 3.3 Maret 2027 (31 hari, indeks inflasi 1,015075125)

**Penjualan (K-10..K-14).**

| Produk | Kanal | Kotor | Potongan | Retur | Neto (rinci PDPT_NETO) |
|---|---|---|---|---|---|
| bir dan malt | distributor berizin | 170.000 × 20.000 = 3.400.000.000,00 | 102.000.000,00 | 0,004 × (3.400.000.000,00 − 102.000.000,00) = 13.192.000,00 | 3.284.808.000,00 |
| bir dan malt | pengecer berizin | 46.000 × 21.500 = 989.000.000,00 | 9.890.000,00 | 0,006 × (989.000.000,00 − 9.890.000,00) = 5.874.660,00 | 973.235.340,00 |
| anggur | distributor berizin | 9.000 × 80.000 = 720.000.000,00 | 21.600.000,00 | 0 × (720.000.000,00 − 21.600.000,00) = 0,00 | 698.400.000,00 |
| anggur | pengecer berizin | 4.500 × 86.000 = 387.000.000,00 | 3.870.000,00 | 0,003 × (387.000.000,00 − 3.870.000,00) = 1.149.390,00 | 381.980.610,00 |
| spirit dan minuman campuran | distributor berizin | 17.000 × 150.000 = 2.550.000.000,00 | 76.500.000,00 | 0 × (2.550.000.000,00 − 76.500.000,00) = 0,00 | 2.473.500.000,00 |
| spirit dan minuman campuran | pengecer berizin | 7.000 × 158.000 = 1.106.000.000,00 | 11.060.000,00 | 0,002 × (1.106.000.000,00 − 11.060.000,00) = 2.189.880,00 | 1.092.750.120,00 |

**Rencana barang jadi dan alur unit (K-23, K-21).**

| Produk | Stok awal | Jual | Target akhir | Dihapus | Produksi (VOL_PROD) | Stok akhir | Masuk fermentasi dan distilasi | Masuk pematangan | Masuk pembotolan dan pita |
|---|---|---|---|---|---|---|---|---|---|
| bir dan malt | 92.571,43 | 216.000 | 216.000 × 12 ÷ 31 = 83.612,90 | 462,86 | 216.000 + 83.612,90 + 462,86 − 92.571,43 = 207.504,33 | 83.612,90 | 243.043,06 | 213.877,89 | 211.739,11 |
| anggur | 14.464,29 | 13.500 | 13.500 × 30 ÷ 31 = 13.064,52 | 28,93 | 13.500 + 13.064,52 + 28,93 − 14.464,29 = 12.129,16 | 13.064,52 | 14.610,66 | 12.565,17 | 12.313,87 |
| spirit dan minuman campuran | 21.428,57 | 24.000 | 24.000 × 25 ÷ 31 = 19.354,84 | 0,00 | 24.000 + 19.354,84 + 0,00 − 21.428,57 = 21.926,27 | 19.354,84 | 26.862,03 | 22.832,73 | 22.147,74 |

Unit masuk tahap = produksi ÷ hasil kali rendemen tahap itu sampai hilir.

**Jam dan utilitas (K-20, K-22, K-31).**

| Tahap | Jam tersedia | Jam mesin | Jam orang | Utilisasi |
|---|---|---|---|---|
| fermentasi dan distilasi | 26 hari → 1.185,60 | 176,06 | 352,85 | 0,148499 |
| pematangan | 26 hari → 2.421,12 | 61,50 | 142,34 | 0,025402 |
| pembotolan dan pita | 26 hari → 191,36 | 167,63 | 1.143,33 | 0,87599 |

Utilisasi penentu 0,87599; faktor serap = min(1; 0,87599 ÷ 0,85) = 1. Jam orang per produk: bir dan malt 1.196,94, anggur 147,69, spirit dan minuman campuran 293,89; jam mesin per produk: bir dan malt 264,55, anggur 32,11, spirit dan minuman campuran 108,54.

**Produk ikutan (K-23a, K-23b, K-15).**

| Jenis | Terbentuk | NRV/unit | Nilai masuk | Target akhir | Terjual | Rata-rata | Beban pokok | Pendapatan | Biaya olah | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| ampas dan ragi bekas | 18.437,64 | 150,00 × (1 − 10%) = 135,00 | 2.489.081,37 | 18.437,64 × 5 ÷ 31 = 2.973,81 | 3.292,44 + 18.437,64 − 2.973,81 = 18.756,26 | (444.743,47 + 2.489.081,37) ÷ (3.292,44 + 18.437,64) = 135,012179 | 2.532.323,89 | 2.813.439,39 | 281.343,94 | 401.500,96 |
| karbon dioksida | 8.120,75 | 250,00 × (1 − 10%) = 225,00 | 1.827.167,78 | 8.120,75 × 5 ÷ 31 = 1.309,80 | 1.450,13 + 8.120,75 − 1.309,80 = 8.261,08 | (326.350,65 + 1.827.167,78) ÷ (1.450,13 + 8.120,75) = 225,007386 | 1.858.804,28 | 2.065.270,29 | 206.527,03 | 294.714,16 |

Kredit produk ikutan per produk (KREDIT_IKUTAN): bir dan malt 3.609.189,44, anggur 223.543,15, spirit dan minuman campuran 483.516,56.

**Bahan (K-24..K-27).**

| Bahan | Pakai (sesudah selisih) | Target akhir | Beli satuan | Beli Rp | Harga rata-rata | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|
| molase dan gula | 33.777,76 | 33.777,76 × 30 ÷ 31 = 32.688,16 | 33.777,76 + 32.688,16 − 36.190,46 = 30.275,46 | × 4.500,00 = 136.239.575,24 | (161.928.437,21 + 136.239.575,24) ÷ (36.190,46 + 30.275,46) = 4486,02835 | 151.528.006,33 | 146.640.006,13 |
| malt dan biji-bijian | 26.740,24 | 26.740,24 × 45 ÷ 31 = 38.816,48 | 26.740,24 + 38.816,48 − 42.975,39 = 22.581,33 | × 14.311,11 = 323.163.982,87 | (616.377.514,71 + 323.163.982,87) ÷ (42.975,39 + 22.581,33) = 14331,733352 | 383.234.031,90 | 556.307.465,67 |
| buah dan anggur | 15.169,00 | 15.169,00 × 20 ÷ 31 = 9.786,45 | 15.169,00 + 9.786,45 − 10.835,00 = 14.120,45 | × 12.000,00 = 169.445.411,70 | (130.019.994,13 + 169.445.411,70) ÷ (10.835,00 + 14.120,45) = 12000 | 182.027.991,78 | 117.437.414,05 |
| ragi dan bahan pembantu | 588,59 | 588,59 × 60 ÷ 31 = 1.139,20 | 588,59 + 1.139,20 − 1.261,26 = 466,53 | × 164.659,09 = 76.818.528,56 | (207.002.861,59 + 76.818.528,56) ÷ (1.261,26 + 466,53) = 164268,339325 | 96.686.407,63 | 187.134.982,52 |
| tutup dan label | 311.218,96 | 311.218,96 × 30 ÷ 31 = 301.179,64 | 311.218,96 + 301.179,64 − 333.448,89 = 278.949,72 | × 720,00 = 200.843.795,71 | (233.414.222,74 + 200.843.795,71) ÷ (333.448,89 + 278.949,72) = 709,11007 | 220.688.501,18 | 213.569.517,27 |

**SDM (K-51..K-58).**

| Kelompok | Orang × dasar upah | Gaji + lembur | Upah harian | THR akru | Bonus akru | BPJS | Biaya SDM | THR dibayar | Utang THR | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 22 × 5.250.000,00 | 127.050.000,00 | 26.410.837,93 | 9.625.000,00 | 9.625.000,00 | 11.827.200,00 | 184.538.037,93 | 108.875.000,00 | 0,00 | 24.751.748,05 | 3.815.225,81 |
| TIDAK_LANGSUNG | 8 × 4.515.000,00 | 37.926.000,00 | 0,00 | 3.010.000,00 | 3.010.000,00 | 3.698.688,00 | 47.644.688,00 | 33.030.000,00 | 0,00 | 6.117.096,77 | 1.193.125,16 |
| STAF_PABRIK | 6 × 8.400.000,00 | 50.400.000,00 | 0,00 | 4.200.000,00 | 4.200.000,00 | 5.160.960,00 | 63.960.960,00 | 48.600.000,00 | 0,00 | 8.129.032,26 | 1.664.825,81 |
| JUAL | 8 × 6.300.000,00 | 50.400.000,00 | 0,00 | 4.200.000,00 | 4.200.000,00 | 5.160.960,00 | 63.960.960,00 | 44.600.000,00 | 0,00 | 8.129.032,26 | 1.664.825,81 |
| UMUM | 7 × 10.500.000,00 | 73.500.000,00 | 0,00 | 6.125.000,00 | 6.125.000,00 | 7.456.400,00 | 93.206.400,00 | 70.375.000,00 | 0,00 | 11.854.838,71 | 2.405.290,32 |

Upah harian engine (UPAH_VARIABEL) = jam orang pembotolan 1.143,33 × 22.000 × 1,05 = 26.410.837,93.

**Overhead pabrik (K-29..K-32).**

| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Menganggur | Alokasi bir dan malt | Alokasi anggur | Alokasi spirit dan minuman campuran |
|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 47.644.688,00 | 9.528.937,60 | 38.115.750,40 | 38.115.750,40 | 0,00 | 34.804.568,12 | 4.294.405,28 | 8.545.714,60 |
| staf pabrik | 63.960.960,00 | 0,00 | 63.960.960,00 | 63.960.960,00 | 0,00 | 46.723.647,12 | 5.765.055,78 | 11.472.257,10 |
| penyusutan pabrik | 128.468.035,22 | 0,00 | 128.468.035,22 | 128.468.035,22 | 0,00 | 83.875.404,07 | 10.179.665,73 | 34.412.965,41 |
| listrik pabrik | 30.452.253,75 | 18.271.352,25 | 12.180.901,50 | 12.180.901,50 | 0,00 | 19.881.950,28 | 2.413.003,07 | 8.157.300,40 |
| air dan utilitas | 15.226.126,88 | 7.613.063,44 | 7.613.063,44 | 7.613.063,44 | 0,00 | 9.940.975,14 | 1.206.501,54 | 4.078.650,20 |
| pemeliharaan mesin | 45.678.380,62 | 18.271.352,25 | 27.407.028,38 | 27.407.028,38 | 0,00 | 29.822.925,41 | 3.619.504,61 | 12.235.950,60 |
| pemeliharaan bangunan | 8.120.601,00 | 0,00 | 8.120.601,00 | 8.120.601,00 | 0,00 | 3.897.888,48 | 1.624.120,20 | 2.598.592,32 |
| rumah tangga pabrik | 6.090.450,75 | 0,00 | 6.090.450,75 | 6.090.450,75 | 0,00 | 4.449.090,06 | 548.956,56 | 1.092.404,13 |
| mutu dan sanitasi | 25.376.878,12 | 7.613.063,44 | 17.763.814,69 | 17.763.814,69 | 0,00 | 21.799.211,01 | 1.274.219,65 | 2.303.447,47 |
| asuransi pabrik | 10.150.751,25 | 0,00 | 10.150.751,25 | 10.150.751,25 | 0,00 | 6.627.316,76 | 804.334,36 | 2.719.100,13 |

Penyusutan pabrik = tangki + lini + hak guna gudang = 128.468.035,22. Bagian mengikuti kegiatan = tarif × jam mesin 405,19 × 1,015075125: listrik pabrik 16.451.994,53, air dan utilitas 6.169.497,95, pemeliharaan mesin 10.282.496,58; jumlah 32.903.989,07, dibagi menurut jam mesin: bir dan malt 21.482.662,00, anggur 2.607.275,88, spirit dan minuman campuran 8.814.051,18. Beban kapasitas menganggur (IDLE) = 0,00.

**Biaya produksi, WIP, barang jadi (K-28, K-33..K-35).**

| Produk | Bahan | Upah langsung | Energi | Overhead | Kredit ikutan | Biaya produksi | WIP akhir | Biaya selesai | Biaya/botol | Beban pokok | Afkir | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bir dan malt | 553.714.796,89 | 134.805.515,18 | 155.807.290,17 | 283.305.638,46 | 3.609.189,44 | 1.124.024.051,26 | 1.124.024.051,26 × 26 ÷ 31 = 942.729.849,44 | 1.124.024.051,26 + 985.680.963,44 − 942.729.849,44 = 1.166.975.165,26 | (415.075.822,30 + 1.166.975.165,26) ÷ (92.571,43 + 207.504,33) = 5272,171886 | 1.138.789.127,43 | 2.440.262,42 | 440.821.597,71 |
| anggur | 215.088.669,88 | 16.633.147,51 | 5.199.869,15 | 34.337.042,65 | 223.543,15 | 271.035.186,05 | 271.035.186,05 × 49 ÷ 31 = 428.410.455,37 | 271.035.186,05 + 576.364.615,42 − 428.410.455,37 = 418.989.346,10 | (211.084.235,50 + 418.989.346,10) ÷ (14.464,29 + 12.129,16) = 23692,815605 | 319.853.010,67 | 685.399,31 | 309.535.171,62 |
| spirit dan minuman campuran | 265.361.472,06 | 33.099.375,23 | 42.934.245,37 | 96.430.433,55 | 483.516,56 | 437.342.009,65 | 437.342.009,65 × 40 ÷ 31 = 564.312.270,51 | 437.342.009,65 + 709.015.615,84 − 564.312.270,51 = 582.045.354,98 | (311.640.506,94 + 582.045.354,98) ÷ (21.428,57 + 21.926,27) = 20613,28997 | 494.718.959,28 | 0,00 | 398.966.902,65 |

**Pita, cukai melekat, utang cukai, NRV (K-18..K-19).**

| Produk | Pita terpakai | Target pita | Pita ditebus | Nilai tebus | Rata-rata pita | Nilai terpakai | Saldo pita | Cukai melekat/botol | Beban cukai jual | Beban lunas keluar | Beban cukai musnah | Saldo cukai melekat |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| bir dan malt | 0,00 | 0,00 × 0 ÷ 31 = 0,00 | 0,00 + 0,00 − 0,00 = 0,00 | 0,00 | 0 | 0,00 | 0,00 | (0,00 + 0,00) ÷ (92.571,43 + 207.504,33) = 0 | 0,00 | 2.008.800.000,00 | 0,00 | 0,00 |
| anggur | 12.189,80 | 12.189,80 × 30 ÷ 31 = 11.796,59 | 12.189,80 + 11.796,59 − 13.060,51 = 10.925,88 | 286.804.479,43 | 26250 | 319.982.375,50 | 309.660.363,39 | (381.585.937,50 + 319.982.375,50) ÷ (14.464,29 + 12.129,16) = 26381,25 | 356.146.875,00 | 0,00 | 381.585,94 | 344.658.266,13 |
| spirit dan minuman campuran | 21.992,05 | 21.992,05 × 30 ÷ 31 = 21.282,63 | 21.992,05 + 21.282,63 − 23.562,91 = 19.711,76 | 1.931.752.951,09 | 98000 | 2.155.220.516,13 | 2.085.697.273,67 | (2.106.300.000,00 + 2.155.220.516,13) ÷ (21.428,57 + 21.926,27) = 98294 | 2.359.056.000,00 | 0,00 | 0,00 | 1.902.464.516,13 |

| Produk | Cukai timbul | Utang cukai akhir | Cadangan NRV | Beban NRV |
|---|---|---|---|---|
| bir dan malt | (0,00 + 216.000 × 1) × 9.300,00 = 2.008.800.000,00 | × 1 × 30 ÷ 31 = 1.944.000.000,00 | 83.612,90 × max(0; 5272,171886 + 0 − 9.000) = 0,00 | 0,00 |
| anggur | (10.925,88 + 13.500 × 0) × 26.250,00 = 286.804.479,43 | × 0,8 × 60 ÷ 31 = 444.084.355,24 | 13.064,52 × max(0; 23692,815605 + 26381,25 − 76.000) = 0,00 | -14.098.744,43 |
| spirit dan minuman campuran | (19.711,76 + 24.000 × 0) × 98.000,00 = 1.931.752.951,09 | × 0,8 × 60 ÷ 31 = 2.991.101.343,63 | 19.354,84 × max(0; 20613,28997 + 98294 − 130.000) = 0,00 | 0,00 |

Biaya jaminan penundaan = 5.379.185.698,87 × 1,2% ÷ 12 = 5.379.185,70 (beban keuangan).

**Kemasan beredar (K-19a).**

| Kemasan | Keluar | Kembali | Hilang | Beli Rp | Penyusutan | Nilai buku/unit | Penghapusan | Saldo neto | Jaminan akhir | Hangus |
|---|---|---|---|---|---|---|---|---|---|---|
| botol beredar | 215.475,00 | 165.108,00 | 8.255,40 | 75.000.000,00 | 215.475,00 × 3.000 ÷ 20 = 32.321.250,00 | (559.430.898,39 + 75.000.000,00 − 32.321.250,00) ÷ (317.210,00 + 25.000,00) = 1759,474149 | 14.525.162,89 | 587.584.485,50 | 206.385.000,00 + (215.475,00 − 165.108,00 − 8.255,40) × 1.000 = 248.496.600,00 | 8.255.400,00 |
| krat | 17.956,25 | 14.075,78 | 331,19 | 45.000.000,00 | 17.956,25 × 45.000 ÷ 50 = 16.160.625,00 | (768.771.818,19 + 45.000.000,00 − 16.160.625,00) ÷ (25.777,28 + 1.000,00) = 29786,860126 | 9.865.254,17 | 787.745.939,02 | 331.194.833,33 + (17.956,25 − 14.075,78 − 331,19) × 20.000 = 402.180.328,33 | 6.623.896,67 |
| keg | 126,75 | 101,64 | 1,45 | 30.000.000,00 | 126,75 × 1.500.000 ÷ 100 = 1.901.250,00 | (235.502.604,27 + 30.000.000,00 − 1.901.250,00) ÷ (216,95 + 20,00) = 1112476,700848 | 1.615.316,17 | 261.986.038,10 | 145.200.000,00 + (126,75 − 101,64 − 1,45) × 1.000.000 = 168.858.000,00 | 1.452.000,00 |

**Laba rugi (K-37, K-44, K-45, K-100).**

| Pos | Rincian | Nilai |
|---|---|---|
| Pendapatan bersih | neto 8.904.674.070,00 + produk ikutan 4.878.709,68 | 8.909.552.779,68 |
| Beban pokok penjualan | produk 1.953.361.097,38 + menganggur 0,00 + afkir 3.125.661,72 + ikutan 4.391.128,16 + cukai 4.724.384.460,94 + NRV -14.098.744,43 + penyusutan kemasan 50.383.125,00 + penghapusan kemasan 26.005.733,23 | 6.747.552.462,01 |
| Laba kotor |  | 2.162.000.317,67 |
| Beban penjualan | kirim 87.550.000,00 + komisi 64.567.080,00 + promosi 121.809.015,00 + listing 15.000.000,00 + SDM JUAL 63.960.960,00 + penyusutan truk 0,00 + kerugian piutang 16.837.960,67 + olah ikutan 487.870,97 | 370.212.886,64 |
| Beban umum | beban tunai 39.587.929,88 + SDM UMUM 93.206.400,00 + penyusutan 4.166.666,67 + imbalan 6.000.000,00 + amortisasi 8.333.333,33 | 151.294.329,88 |
| Lain-lain | laba lepas -127.083.333,33 + input 0,00 + jaminan hangus 16.331.296,67 | -110.752.036,67 |
| Laba usaha |  | 1.529.741.064,49 |
| Penyusutan total | aset tetap 96.875.000,00 + hak guna 35.759.701,88 + kemasan 76.388.858,23 | 209.023.560,11 |
| EBITDA |  | 1.738.764.624,60 |
| Beban keuangan bersih | bunga berjangka 77.000.000,00 + bunga RK 0,00 + bunga sewa 8.182.328,45 + jaminan cukai 5.379.185,70 − bunga 1.000.000,00 | 89.561.514,15 |
| Laba sebelum pajak |  | 1.440.179.550,34 |
| PPh tahun berjalan | max(0; 4.146.852.827,83) × 22% | 912.307.622,12 |
| Beban pajak kini | selisih PPh tahun berjalan | 325.639.501,07 |
| Laba bersih = laba komprehensif |  | 1.114.540.049,26 |

**Pajak dan modal kerja (K-80..K-96).**

| Pos | Rincian | Nilai |
|---|---|---|
| PPN keluaran | (8.904.674.070,00 + 4.878.709,68) × 11% | 980.050.805,76 |
| Dasar non-bahan | beban umum 39.587.929,88 + pool tunai 173.999.431,44 + energi 203.941.404,70 + kirim 87.550.000,00 + promosi 121.809.015,00 + listing 15.000.000,00 + olah 487.870,97 | 642.375.651,98 |
| PPN masukan | (bahan 906.511.294,09 + non-bahan 642.375.651,98 + capex 0,00 + kemasan 150.000.000,00) × 11% × 95% | 177.533.685,86 |
| Saldo PPN | 510.803.439,19 + 980.050.805,76 − 177.533.685,86 − setor 510.803.439,19 | 802.517.119,90 |
| Utang PPh | 286.668.121,05 + 325.639.501,07 − 150.000.000,00 | 462.307.622,12 |
| Piutang | 6.456.708.000,00 × 1,11 × 30 ÷ 31 + 2.447.966.070,00 × 1,11 × 21 ÷ 31 | 8.776.466.628,76 |
| Cadangan kerugian piutang |  | 106.171.791,80 |
| Persediaan | bahan 1.221.089.385,63 + WIP 1.935.452.575,32 + jadi 1.149.323.671,98 + ikutan 696.215,11 + pita 2.395.357.637,06 + cukai melekat 2.247.122.782,26 − cadangan 0,00 | 8.949.042.267,36 |
| Biaya dibayar di muka | 83.333.333,33 + 0,00 − 8.333.333,33 | 75.000.000,00 |
| Aset modal kerja |  | 17.694.337.104,33 |
| Utang usaha bahan | 906.511.294,09 × 1,1045 × 30 ÷ 31 | 968.943.604,18 |
| Utang lain-lain | 642.375.651,98 × 1,1045 × 20 ÷ 31 | 457.744.456,53 |
| Akrual | (39.587.929,88 + 173.999.431,44 + 203.941.404,70) × 5 ÷ 31 | 67.343.349,36 |
| Utang THR / gaji / BPJS / bonus | 0,00 / 58.981.748,05 / 10.743.292,90 / 81.480.000,00 | 151.205.040,96 |
| Liabilitas imbalan | 704.000.000,00 + 6.000.000,00 − 0,00 | 710.000.000,00 |
| Utang cukai + jaminan kemasan | 5.379.185.698,87 + 819.534.928,33 | 6.198.720.627,20 |
| Liabilitas modal kerja | termasuk saldo PPN dan utang PPh bertanda | 9.818.781.820,24 |

**Arus kas dan neraca (K-71, K-102, K-103).**

| Pos | Rincian | Nilai |
|---|---|---|
| Arus kas operasi | 1.114.540.049,26 + 209.023.560,11 − -127.083.333,33 − (17.694.337.104,33 − 17.090.131.630,15) + (9.818.781.820,24 − 10.972.699.601,83) | -307.476.313,05 |
| Arus kas investasi | hasil 600.000.000,00 − capex 0,00 − kemasan 150.000.000,00 | 450.000.000,00 |
| Pendanaan sebelum RK | − angsuran 150.000.000,00 − pokok sewa 31.817.671,55 − dividen 1.000.000.000,00 | -1.181.817.671,55 |
| Kas sebelum RK | 3.306.211.925,83 + -307.476.313,05 + 450.000.000,00 + -1.181.817.671,55 | 2.266.917.941,23 |
| Penarikan (pelunasan) RK | kas minimum 1,5 M; saldo RK awal 0,00 | 0,00 |
| Arus kas pendanaan |  | -1.181.817.671,55 |
| Arus kas bersih |  | -1.039.293.984,60 |
| Kas akhir | sama dengan kas metode langsung 2.266.917.941,23 | 2.266.917.941,23 |
| Aset tetap neto + AdP + hak guna + kemasan | 16.150.000.000,00 − 5.356.250.000,00 + 0,00 + 786.713.441,44 + 1.637.316.462,62 | 13.217.779.904,06 |
| Jumlah aset |  | 33.179.034.949,61 |
| Jumlah liabilitas | MK 9.818.781.820,24 + berjangka 7.550.000.000,00 + RK 0,00 + sewa 786.415.173,66 | 18.155.196.993,90 |
| Ekuitas | modal 11.000.000.000,00 + saldo laba 3.909.297.906,44 + 1.114.540.049,26 − 1.000.000.000,00 | 15.023.837.955,71 |
| Selisih aset − liabilitas − ekuitas |  | 0,00 |

Pelepasan truk: hasil 600.000.000,00 − (harga 1.200.000.000,00 − akumulasi 472.916.666,67) = -127.083.333,33.

## 4. Ringkasan kunci (rupiah dibulatkan)

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| L1.15.PENDAPATAN | 7.827.740.924 | 6.785.189.781 | 8.909.552.780 |
| L1.15.HPP | 5.895.912.179 | 5.019.715.491 | 6.747.552.462 |
| L1.15.LABA_KOTOR | 1.931.828.745 | 1.765.474.290 | 2.162.000.318 |
| L1.15.BEBAN_JUAL | 332.462.815 | 326.934.913 | 370.212.887 |
| L1.15.BEBAN_UMUM | 150.901.400 | 151.097.375 | 151.294.330 |
| L1.15.LAIN | 17.500.000 | 20.794.333 | -110.752.037 |
| L1.15.EBIT | 1.465.964.530 | 1.308.236.335 | 1.529.741.064 |
| L1.15.KEUANGAN | 103.619.312 | 83.908.276 | 89.561.514 |
| L1.15.LSP | 1.362.345.218 | 1.224.328.060 | 1.440.179.550 |
| L1.13.PPH | 308.515.948 | 278.152.173 | 325.639.501 |
| L1.15.LABA_BERSIH | 1.053.829.270 | 946.175.886 | 1.114.540.049 |
| L1.15.KAS | 2.924.155.373 | 3.306.211.926 | 2.266.917.941 |
| L1.15.MK_ASET | 16.031.677.174 | 17.090.131.630 | 17.694.337.104 |
| L1.15.MK_LIAB | 10.055.661.706 | 10.972.699.602 | 9.818.781.820 |
| L1.15.TOTAL_ASET | 31.868.783.726 | 34.400.230.353 | 33.179.034.950 |
| L1.15.TOTAL_LIAB | 17.905.661.706 | 19.490.932.447 | 18.155.196.994 |
| L1.15.EKUITAS | 13.963.122.020 | 14.909.297.906 | 15.023.837.956 |
| L1.15.AK_OPERASI | 2.301.655.373 | 1.017.056.553 | -307.476.313 |
| L1.15.AK_INVESTASI | -727.500.000 | -445.000.000 | 450.000.000 |
| L1.15.AK_PENDANAAN | -1.650.000.000 | -190.000.000 | -1.181.817.672 |
| L1.13.SALDO_PPN | 612.125.395 | 510.803.439 | 802.517.120 |
| L1.13.UTANG_PPH | 158.515.948 | 286.668.121 | 462.307.622 |

Daftar lengkap: `kunci.csv` (semua pos POS-LAPORAN dan akun TB) dan `kunci_rinci.csv` (semua pos POS-RINCI, 6 desimal).
## 5. Akun TB pengurang beban `BIAYA_DISERAP` (revisi 11, O.2)

Arus bulan = −(upah langsung K-33 + energi proses K-28 + overhead per produk K-32), semua produk paket ini. Saldo TB = jumlah sejak Januari, tanpa saldo pembuka.

| Bulan | Upah langsung | Energi proses | Overhead: alokasi pool terserap | Overhead: mengikuti kegiatan | Biaya konversi bulan ini | Saldo `BIAYA_DISERAP` |
|---|---|---|---|---|---|---|
| 2027-01 | 180.172.875,54 | 166.787.248,58 | 305.704.554,31 | 27.549.556,57 | 680.214.234,99 | -680.214.235 |
| 2027-02 | 184.795.900,45 | 201.451.753,51 | 380.467.158,22 | 33.579.317,13 | 800.294.129,31 | -1.480.508.364 |
| 2027-03 | 184.538.037,93 | 203.941.404,70 | 381.169.125,59 | 32.903.989,07 | 802.552.557,28 | -2.283.060.922 |

Pemeriksaan silang: biaya SDM kelompok LANGSUNG + energi proses + kesepuluh pool + bagian mengikuti kegiatan − beban kapasitas menganggur.

| Bulan | SDM LANGSUNG | Energi proses | Kesepuluh pool | Mengikuti kegiatan | Menganggur | Hasil |
|---|---|---|---|---|---|---|
| 2027-01 | 180.172.875,54 | 166.787.248,58 | 334.633.981,33 | 27.549.556,57 | 28.929.427,03 | 680.214.234,99 |
| 2027-02 | 184.795.900,45 | 201.451.753,51 | 380.467.158,22 | 33.579.317,13 | 0,00 | 800.294.129,31 |
| 2027-03 | 184.538.037,93 | 203.941.404,70 | 381.169.125,59 | 32.903.989,07 | 0,00 | 802.552.557,28 |

Kontrol TB (pecahan penuh, di `tulis.py`): jumlah akun neraca nol, dan jumlah akun laba rugi = −laba bersih kumulatif + saldo `IDLE`, tiap bulan. Akun hak bahan (`K3_HAK_BAHAN`, `K3_BEBAN_HAK_BAHAN`) nol dan tidak ditulis.

