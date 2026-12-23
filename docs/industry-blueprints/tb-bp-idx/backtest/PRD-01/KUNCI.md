# KUNCI PRD-01: skenario rekaan pabrik pati dan tepung (REKAAN)

Disusun buta dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-01, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, serta pola format dan pola hitung lapis umum dari contoh PRD-03. Tidak ada rumus registry, skrip mesin, atau keluaran mesin yang dibaca. Semua angka adalah data rekaan; bisnisnya tidak nyata.

Angka rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), dan hanya `kunci.csv` yang dibulatkan ke rupiah. Hitungan pendamping: `/home/claude/skenario_prd01/hitung.py`. Tafsiran atas kalimat kebijakan yang ambigu ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Sebuah pabrik pengolahan umbi rekaan berskala kecil. Umbi segar diterima per kiriman, dipotong refaksi mutu, lalu melewati empat tahap: **persiapan bahan** (kupas dan cuci; pekerja harian dibayar per jam; menghasilkan limbah persiapan yang laku dijual), **proses utama** (parut dan ekstraksi; pekerja bulanan; menghasilkan ampas dan bungkil), **pengeringan** (pengering berbahan bakar biomassa; pekerja harian per jam), dan **kemas** (pekerja borongan per kg keluar). Dua produk: **pati** dan **tepung**, masing-masing dijual dalam dua kelas mutu. Dua kanal: **industri pengguna** (bayar 30 hari, ada klaim mutu) dan **distributor** (potongan lebih besar, bayar 15 hari, komisi 2%, listing, hanya 80% penjualan kena PPN).

Horizon Januari sampai Maret 2027, semua bulan BP. Volume jual Februari naik, Maret turun. Akibatnya tahap proses utama kekurangan jam di Februari dan membuka satu shift tambahan, sedangkan Maret berjalan di bawah kapasitas normal dan menimbulkan beban kapasitas menganggur. Harga bahan baku utama naik mulai Februari; harga ampas naik di Maret. Upah naik 5% mulai Januari; inflasi 0,5% per bulan. Pengering baru dibeli Januari dan Februari, siap pakai Februari. Gudang barang jadi disewa mulai Februari (PSAK 116). Kendaraan distribusi dijual Maret. THR dibayar Maret. Kas lebih di Januari dan Februari melunasi rekening koran; dividen di Maret membuat rekening koran ditarik lagi. Semua input skenario (L1.17) kosong, tanpa valas.

## 2. Angka masukan dalam bahasa biasa

### Kalender (K-05) dan indeks (K-07)
| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 25 | 1,005 | 1,05 |
| 2027-02 | 28 | 5 | 23 | 1,010025 | 1,05 |
| 2027-03 | 31 | 5 | 26 | 1,015075125 | 1,05 |

Inflasi 0,5% per bulan; kenaikan upah 5% diisi di Januari.

### Penjualan (K-10..K-16)
| Produk | Kanal | Volume Jan / Feb / Mar (kg) | Harga kelas atas | Harga kelas bawah | Porsi kelas atas | Harga daftar (hasil) | Potongan | Klaim | Retur |
|---|---|---|---|---|---|---|---|---|---|
| pati | industri pengguna | 30.000 / 33.000 / 25.000 | 13.000 | 11.500 | 80% | 13.000 × 0,8 + 11.500 × 0,2 = **12.700** | 3% | 1% | 1% |
| pati | distributor | 20.000 / 23.000 / 17.000 | 13.500 | 12.000 | 80% | 13.500 × 0,8 + 12.000 × 0,2 = **13.200** | 6% | 0% | 2% |
| tepung | industri pengguna | 24.000 / 27.000 / 20.000 | 11.000 | 9.800 | 70% | 11.000 × 0,7 + 9.800 × 0,3 = **10.640** | 2% | 0,5% | 1% |
| tepung | distributor | 16.000 / 18.000 / 13.000 | 11.500 | 10.000 | 70% | 11.500 × 0,7 + 10.000 × 0,3 = **11.050** | 5% | 0% | 3% |

Ongkos kirim per kg: industri pengguna 150, distributor 250. Komisi: distributor 2% dari pendapatan neto. Promosi dasar Rp8 jt × indeks inflasi. Listing distributor Rp4 jt per bulan. Porsi kena PPN: industri pengguna 100%, distributor 80%. Hari piutang: 30 dan 15. Cadangan kerugian: 1% dan 3%.

### Produk ikutan (K-15, K-23a, K-23b)
| Produk ikutan | Terbentuk di tahap | Koefisien pati | Koefisien tepung | Harga jual Jan / Feb / Mar | Biaya olah dan jual | Hari stok | Stok awal (kg) | Nilai per kg awal | Saldo awal |
|---|---|---|---|---|---|---|---|---|---|
| ampas dan bungkil | proses utama | 25% | 15% | 600 / 600 / 650 | 10% | 5 | 9.000 | 520 | 4.680.000 |
| limbah persiapan | persiapan bahan | 6% | 8% | 200 / 200 / 200 | 20% | 3 | 2.400 | 150 | 360.000 |

### Kapasitas dan shift (K-20, K-22, K-22a)
| Tahap | Lini | Shift dasar | Jam per shift | Henti | Shift cadangan | Biaya per shift tambahan (dasar) | Basis upah |
|---|---|---|---|---|---|---|---|
| persiapan bahan | 1 | 2 | 8 | 5% | kosong | kosong | JAM |
| proses utama | 1 | 2 | 8 | 10% | 1 | 18.000.000 | BULANAN |
| pengeringan | 2 | 1 | 8 | 5% | 1 | 9.000.000 | JAM |
| kemas | 1 | 1 | 8 | 0% | kosong | kosong | BORONG |

Kapasitas normal 85%. Tarif jam harian Rp20.000 dan tarif borongan kemas Rp120 per kg keluar (dasar Des 2026, × indeks upah).

| Produk | Tahap | Rendemen tahap | Jam mesin per kg masuk | Jam orang per kg masuk |
|---|---|---|---|---|
| pati | persiapan bahan | 0,9 (diisi) | 0,001 | 0,002 |
| pati | proses utama | 0,4 × (1 − 0,05) = 0,38 | 0,0012 | 0,0015 |
| pati | pengeringan | 1 − 0,2 = 0,8 | 0,002 | 0,001 |
| pati | kemas | 0,99 (diisi) | 0,0015 | 0,004 |
| tepung | persiapan bahan | 0,85 (diisi) | 0,0008 | 0,0025 |
| tepung | proses utama | 0,6 × (1 − 0,04) = 0,576 | 0,0014 | 0,002 |
| tepung | pengeringan | 1 − 0,25 = 0,75 | 0,0025 | 0,0012 |
| tepung | kemas | 0,98 (diisi) | 0,002 | 0,005 |

| Produk | Hari stok jadi | Penghapusan | Hari WIP | Luas (m²) | Stok jadi awal (kg) | Biaya per kg awal | Saldo jadi awal | WIP awal |
|---|---|---|---|---|---|---|---|---|
| pati | 7 | 1% | 2 | 600 | 10.000 | 7.800 | 78.000.000 | 22.000.000 |
| tepung | 5 | 2% | 1 | 400 | 6.000 | 6.800 | 40.800.000 | 9.000.000 |

### Bahan dan energi (K-24..K-28)
| Produk | Bahan baku utama per kg masuk | Bahan penolong per kg masuk | Kemasan per kg barang jadi | Proses ulang |
|---|---|---|---|---|
| pati | 1 | 0,002 | 0,04 | 2% |
| tepung | 1,05 | 0,001 | 0,05 | 3% |

| Bahan | Harga Jan / Feb / Mar | Refaksi | Harga efektif Jan / Feb / Mar | Hari stok | Selisih pakai | Stok awal | Harga awal | Saldo awal |
|---|---|---|---|---|---|---|---|---|
| bahan baku utama | 1.500 / 1.560 / 1.560 | 4% | 1.562,5000 / 1.625,0000 / 1.625,0000 | 4 | 1% | 40.000 | 1.550 | 62.000.000 |
| bahan penolong | 12.000 / 12.000 / 12.000 | kosong | 12.000,0000 / 12.000,0000 / 12.000,0000 | 20 | 0% | 400 | 11.800 | 4.720.000 |
| kemasan | 3.000 / 3.000 / 3.000 | kosong | 3.000,0000 / 3.000,0000 / 3.000,0000 | 15 | 2% | 1.800 | 2.950 | 5.310.000 |

Harga efektif bahan baku utama = harga per kg bayar ÷ (1 − 0,04).

| Produk | Listrik proses utama (kWh/kg masuk) | Gas proses utama (m³/kg masuk) | Biomassa pengeringan (kg/kg masuk) | Listrik kemas (kWh/kg masuk, sel lain) |
|---|---|---|---|---|
| pati | 0,05 | 0,002 | 0,08 | 0,01 |
| tepung | 0,04 | 0,003 | 0,1 | 0,012 |

Harga energi dasar Des 2026: listrik Rp1.500/kWh, gas Rp6.000/m³, biomassa Rp800/kg (× indeks inflasi).

### Overhead pabrik (K-29..K-32)
| Pool | Dasar per bulan | Tarif per jam mesin | Porsi variabel | Basis |
|---|---|---|---|---|
| SDM tidak langsung | dihitung | - | 20% | jam orang |
| staf pabrik | dihitung | - | kosong | jam orang |
| penyusutan pabrik | dihitung | - | kosong | jam mesin |
| listrik pabrik | 12.000.000 | 20.000 | 60% | jam mesin |
| air dan utilitas | 5.000.000 | kosong | 50% | jam mesin |
| pemeliharaan mesin | 6.000.000 | 8.000 | 40% | jam mesin |
| pemeliharaan bangunan | 3.000.000 | - | kosong | luas |
| rumah tangga pabrik | 2.000.000 | - | kosong | jam orang |
| mutu dan sanitasi | 4.000.000 | - | kosong | kg barang jadi |
| asuransi pabrik | 1.500.000 | - | kosong | jam mesin |

### SDM (K-50..K-58)
| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Faktor THR | Faktor bonus | Utang THR awal | Utang gaji awal | Utang BPJS awal |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 8 | 4.000.000 | 500.000 | 10% | 1 | 1 | 27.000.000 | 14.000.000 | 1.200.000 |
| TIDAK_LANGSUNG | 4 | 3.800.000 | 300.000 | 5% | 1 | 1 | 12.300.000 | 2.500.000 | 600.000 |
| STAF_PABRIK | 3 | 7.000.000 | 1.000.000 | 0% | 1 | 1 | 18.000.000 | 3.800.000 | 800.000 |
| JUAL | 4 | 5.000.000 | 1.000.000 | 0% | 1 | 1 | 18.000.000 | 3.900.000 | 900.000 |
| UMUM | 4 | 8.000.000 | 2.000.000 | 0% | 1 | 1 | 30.000.000 | 6.400.000 | 1.300.000 |

THR dibayar bulan 3, bonus bulan 12. BPJS: Kesehatan 4% (batas upah Rp12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas Rp10 jt). Hari gaji belum dibayar 5, hari BPJS belum disetor 10, hari akrual 5. Imbalan kerja Rp3 jt per bulan; pesangon Rp5 jt dibayar Februari. Utang THR awal = orang × (gaji pokok + tunjangan) × 9 ÷ 12 (akrual April sampai Desember 2026 pada upah lama).

### Beban umum, aset, sewa, pendanaan, pajak
- Beban umum dasar (departemen keuangan dan umum): sewa kantor Rp6 jt, jasa profesional Rp10 jt, ATK Rp1 jt (× indeks inflasi).
- Aset **mesin proses utama**: tujuan PABRIK, umur 120 bulan, nilai sisa 0, perolehan 2022-01, harga 720.000.000, akumulasi 360.000.000.
- Aset **pengering baru**: tujuan PABRIK, umur 60 bulan, nilai sisa 30.000.000, capex Rp100 jt (Jan) dan Rp50 jt (Feb), siap pakai 2027-02.
- Aset **kendaraan distribusi**: tujuan JUAL, umur 96 bulan, nilai sisa 48.000.000, perolehan 2023-01, harga 240.000.000, akumulasi 96.000.000. Dilepas 2027-03 dengan hasil Rp150 jt.
- Aset **peralatan kantor**: tujuan UMUM, umur 36 bulan, nilai sisa 0, perolehan 2025-07, harga 36.000.000, akumulasi 18.000.000.
- Sewa gudang barang jadi: tujuan PABRIK, mulai 2027-02, 24 bulan, Rp10.000.000 per bulan di muka, diskonto 12% per tahun.
- Biaya dibayar di muka: saldo awal Rp6 jt, pembayaran Rp12 jt di Januari, masa manfaat 12 bulan.
- Kredit investasi (berjangka): saldo awal 500.000.000, bunga 12%, angsuran Rp10 jt per bulan. Rekening koran (revolver): saldo awal 80.000.000, bunga 15%, plafon 300.000.000. Kas minimum 150.000.000.
- PPN 11%; porsi PPN masukan dapat dikreditkan 90%. PPh 22%; koreksi fiskal Rp2 jt per bulan; PPh 25 Rp5 jt per bulan. Pendapatan bunga Rp200 rb per bulan; pendapatan lain-lain Rp1 jt di Februari. Dividen Rp400 jt di Maret.

### Saldo pembuka 31 Des 2026
| Pos | Nilai |
|---|---|
| Kas | 260.000.000 |
| Piutang usaha (industri pengguna + distributor) | 690.000.000 |
| Cadangan kerugian piutang | (9.900.000) |
| Persediaan bahan | 72.030.000 |
| Barang dalam proses | 31.000.000 |
| Barang jadi | 118.800.000 |
| Persediaan produk ikutan | 5.040.000 |
| Biaya dibayar di muka | 6.000.000 |
| Aset tetap neto | 522.000.000 |
| **Jumlah aset** | **1.694.970.000** |
| Utang usaha bahan | 330.000.000 |
| Utang lain-lain | 90.000.000 |
| Akrual | 14.000.000 |
| Utang THR | 105.300.000 |
| Utang gaji | 30.600.000 |
| Utang BPJS | 4.800.000 |
| Liabilitas imbalan kerja | 120.000.000 |
| Utang PPN | 18.000.000 |
| Pinjaman bank | 580.000.000 |
| **Jumlah liabilitas** | **1.292.700.000** |
| Modal disetor | 300.000.000 |
| Saldo laba (penyeimbang) | 102.270.000 |

Aset modal kerja pembuka 912.970.000; liabilitas modal kerja pembuka 712.700.000.

## 3. Hitungan tangan Januari 2027 (2027-01, 31 hari)

### 3.1 Rencana barang jadi dan alur massa (K-23, K-21)
- **pati**: jual 50.000; target stok = jual bulan berikut 56.000 × 7 ÷ 31 = 12.645,1613; dihapus = 10.000,0000 × 0,01 = 100,0000; produksi = 50.000 + 12.645,1613 + 100,0000 − 10.000,0000 = **52.745,1613**; stok akhir = 12.645,1613.
- **tepung**: jual 40.000; target stok = jual bulan berikut 45.000 × 5 ÷ 31 = 7.258,0645; dihapus = 6.000,0000 × 0,02 = 120,0000; produksi = 40.000 + 7.258,0645 + 120,0000 − 6.000,0000 = **41.378,0645**; stok akhir = 7.258,0645.

| Produk | Tahap | Unit masuk = keluar ÷ rendemen | Keluar bagus | Produk ikutan | Susut (sisa) |
|---|---|---|---|---|---|
| pati | persiapan bahan | 175.256,3839 ÷ 0,9 = **194.729,3154** | 175.256,3839 | 11.683,7589 | 7.789,1726 |
| pati | proses utama | 66.597,4259 ÷ 0,38 = **175.256,3839** | 66.597,4259 | 43.814,0960 | 64.844,8620 |
| pati | pengeringan | 53.277,9407 ÷ 0,8 = **66.597,4259** | 53.277,9407 | 0,0000 | 13.319,4852 |
| pati | kemas | 52.745,1613 ÷ 0,99 = **53.277,9407** | 52.745,1613 | 0,0000 | 532,7794 |
| tepung | persiapan bahan | 97.737,3028 ÷ 0,85 = **114.985,0621** | 97.737,3028 | 9.198,8050 | 8.048,9543 |
| tepung | proses utama | 56.296,6864 ÷ 0,576 = **97.737,3028** | 56.296,6864 | 14.660,5954 | 26.780,0210 |
| tepung | pengeringan | 42.222,5148 ÷ 0,75 = **56.296,6864** | 42.222,5148 | 0,0000 | 14.074,1716 |
| tepung | kemas | 41.378,0645 ÷ 0,98 = **42.222,5148** | 41.378,0645 | 0,0000 | 844,4503 |

### 3.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
| Tahap | Jam per shift | Jam tersedia shift dasar | Jam mesin dibutuhkan | Utilisasi | Kekurangan jam | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| persiapan bahan | 25 × 8 × 1 × 0,95 = 190,00 | 2 × 190,00 = 380,00 | 194.729,32 × 0,001 + 114.985,06 × 0,0008 = **286,7174** | 0,754519 | 0,0000 | 0 (cadangan kosong) | 0 |
| proses utama | 25 × 8 × 1 × 0,9 = 180,00 | 2 × 180,00 = 360,00 | 175.256,38 × 0,0012 + 97.737,30 × 0,0014 = **347,1399** | 0,964277 | 0,0000 | min(1; bulat ke atas 0) = **0** | 0 × 18.000.000 × 1,05 = 0,00 |
| pengeringan | 25 × 8 × 2 × 0,95 = 380,00 | 1 × 380,00 = 380,00 | 66.597,43 × 0,002 + 56.296,69 × 0,0025 = **273,9366** | 0,720886 | 0,0000 | min(1; bulat ke atas 0) = **0** | 0 × 9.000.000 × 1,05 = 0,00 |
| kemas | 25 × 8 × 1 × 1 = 200,00 | 1 × 200,00 = 200,00 | 53.277,94 × 0,0015 + 42.222,51 × 0,002 = **164,3619** | 0,82181 | 0,0000 | 0 (cadangan kosong) | 0 |

Utilisasi penentu = **0,964277**; faktor serap = min(1; 0,964277 ÷ 0,85) = **1**.

| Produk | Jam mesin (semua tahap) | Jam orang (semua tahap) |
|---|---|---|
| pati | 194,7293 + 210,3077 + 133,1949 + 79,9169 = **618,1487** | 389,4586 + 262,8846 + 66,5974 + 213,1118 = **932,0524** |
| tepung | 91,9880 + 136,8322 + 140,7417 + 84,4450 = **454,0070** | 287,4627 + 195,4746 + 67,5560 + 211,1126 = **761,6059** |
| Jumlah | 1.072,1558 | 1.693,6583 |

Jam orang per tahap: persiapan bahan 676,9213; proses utama 458,3592; pengeringan 134,1534; kemas 424,2243.

### 3.3 Produk ikutan (K-23a, K-23b, K-15)
- **ampas dan bungkil** (tahap proses utama): terbentuk = 175.256,38 × 0,25 + 97.737,30 × 0,15 = **58.474,6914** kg; NRV = 600 × (1 − 0,1) = 540,00; nilai masuk = 58.474,6914 × 540,00 = 31.576.333,35. Target stok = terbentuk bulan berikut 60.352,5227 × 5 ÷ 31 = 9.734,2778; terjual = 9.000,0000 + 58.474,6914 − 9.734,2778 = **57.740,4135** kg; rata-rata = (4.680.000,00 + 31.576.333,35) ÷ (9.000,0000 + 58.474,6914) = 537,332333; beban pokok ikutan = 57.740,4135 × 537,332333 = **31.025.791,12**; saldo akhir = 9.734,2778 kg, **5.230.542,23**. Penjualan = 57.740,4135 × 600 = **34.644.248,13**; beban olah dan jual = × 0,1 = 3.464.424,81.
- **limbah persiapan** (tahap persiapan bahan): terbentuk = 194.729,32 × 0,06 + 114.985,06 × 0,08 = **20.882,5639** kg; NRV = 200 × (1 − 0,2) = 160,00; nilai masuk = 20.882,5639 × 160,00 = 3.341.210,22. Target stok = terbentuk bulan berikut 21.690,3498 × 3 ÷ 31 = 2.099,0661; terjual = 2.400,0000 + 20.882,5639 − 2.099,0661 = **21.183,4978** kg; rata-rata = (360.000,00 + 3.341.210,22) ÷ (2.400,0000 + 20.882,5639) = 158,969186; beban pokok ikutan = 21.183,4978 × 158,969186 = **3.367.523,39**; saldo akhir = 2.099,0661 kg, **333.686,83**. Penjualan = 21.183,4978 × 200 = **4.236.699,56**; beban olah dan jual = × 0,2 = 847.339,91.
- Kredit produk ikutan **pati** = 43.814,0960 × 540,00 + 11.683,7589 × 160,00 = **25.529.013,25**.
- Kredit produk ikutan **tepung** = 14.660,5954 × 540,00 + 9.198,8050 × 160,00 = **9.388.530,32**.
- Jumlah kredit 34.917.543,57 = jumlah nilai masuk persediaan ikutan 34.917.543,57.

### 3.4 Bahan: pemakaian, pembelian, rata-rata tertimbang (K-24..K-27)
- Pemakaian **pati**: bahan baku utama = 194.729,32 × 1 × (1 − 0,02) × 1,01 = 192.743,0764; bahan penolong = 194.729,32 × 0,002 × (1 − 0,02) × 1 = 381,6695; kemasan = 52.745,16 × 0,04 × 1,02 = 2.152,0026.
- Pemakaian **tepung**: bahan baku utama = 114.985,06 × 1,05 × (1 − 0,03) × 1,01 = 118.283,4086; bahan penolong = 114.985,06 × 0,001 × (1 − 0,03) × 1 = 111,5355; kemasan = 41.378,06 × 0,05 × 1,02 = 2.110,2813.

| Bahan | Pemakaian | Target stok akhir (pakai bulan berikut × hari ÷ hari kalender) | Stok awal | Pembelian (satuan) | Harga | Pembelian (Rp) | Rata-rata | Pemakaian (Rp) | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| bahan baku utama | 311.026,4850 | 322.409,6331 × 4 ÷ 31 = 41.601,2430 | 40.000,0000 | 311.026,4850 + 41.601,2430 − 40.000,0000 = 312.627,7280 | 1.562,5000 | **488.480.825,01** | (62.000.000,00 + 488.480.825,01) ÷ (40.000,0000 + 312.627,7280) = 1.561,082074 | 485.537.870,34 | **64.942.954,67** |
| bahan penolong | 493,2050 | 508,6241 × 20 ÷ 31 = 328,1446 | 400,0000 | 493,2050 + 328,1446 − 400,0000 = 421,3495 | 12.000,0000 | **5.056.194,39** | (4.720.000,00 + 5.056.194,39) ÷ (400,0000 + 421,3495) = 11.902,599324 | 5.870.421,12 | **3.905.773,26** |
| kemasan | 4.262,2839 | 4.435,2143 × 15 ÷ 31 = 2.146,0714 | 1.800,0000 | 4.262,2839 + 2.146,0714 − 1.800,0000 = 4.608,3553 | 3.000,0000 | **13.825.065,91** | (5.310.000,00 + 13.825.065,91) ÷ (1.800,0000 + 4.608,3553) = 2.985,955835 | 12.726.991,39 | **6.408.074,52** |

Jumlah pembelian bahan = **507.362.085,31**.

### 3.5 Energi proses (K-28), indeks inflasi 1,005
- **pati**: 175.256,38 × 0,05 × 1500 × 1,005 [listrik, proses utama] = 13.209.949,93 + 175.256,38 × 0,002 × 6000 × 1,005 [gas, proses utama] = 2.113.591,99 + 66.597,43 × 0,08 × 800 × 1,005 [biomassa, pengeringan] = 4.283.546,43 + 53.277,94 × 0,01 × 1500 × 1,005 [listrik, kemas] = 803.164,96; jumlah **20.410.253,31**.
- **tepung**: 97.737,30 × 0,04 × 1500 × 1,005 [listrik, proses utama] = 5.893.559,36 + 97.737,30 × 0,003 × 6000 × 1,005 [gas, proses utama] = 1.768.067,81 + 56.296,69 × 0,1 × 800 × 1,005 [biomassa, pengeringan] = 4.526.253,59 + 42.222,51 × 0,012 × 1500 × 1,005 [listrik, kemas] = 763.805,29; jumlah **12.951.686,05**.
- Jumlah energi proses = 33.361.939,36.

### 3.6 SDM per kelompok (K-51..K-58), indeks upah 1,05
Upah harian dan borongan (hanya LANGSUNG, K-52): jam orang tahap JAM (676,9213 + 134,1534) × 20.000 × 1,05 = 17.032.569,45; borongan = kg keluar kemas 94.123,2258 × 120 × 1,05 = 11.859.526,45; biaya shift tambahan = 0,00; jumlah **28.892.095,90**.

| Kelompok | Dasar upah per orang | Gaji bulanan | Upah harian, borongan, shift | THR | Bonus | BPJS (5 program) | Biaya SDM | Utang gaji akhir | Utang BPJS akhir | Utang THR akhir | THR dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.725.000 | 8 × 4.725.000 × 1,1 = 41.580.000 | 28.892.095,90 | 3.150.000,00 | 3.150.000,00 | 3.870.720,00 | **80.642.815,90** | 11.366.467,08 | 1.248.619,35 | 30.150.000,00 | 0,00 | 3.150.000,00 |
| TIDAK_LANGSUNG | 4.305.000 | 4 × 4.305.000 × 1,05 = 18.081.000 | 0,00 | 1.435.000,00 | 1.435.000,00 | 1.763.328,00 | **22.714.328,00** | 2.916.290,32 | 568.815,48 | 13.735.000,00 | 0,00 | 1.435.000,00 |
| STAF_PABRIK | 8.400.000 | 3 × 8.400.000 × 1 = 25.200.000 | 0,00 | 2.100.000,00 | 2.100.000,00 | 2.580.480,00 | **31.980.480,00** | 4.064.516,13 | 832.412,90 | 20.100.000,00 | 0,00 | 2.100.000,00 |
| JUAL | 6.300.000 | 4 × 6.300.000 × 1 = 25.200.000 | 0,00 | 2.100.000,00 | 2.100.000,00 | 2.580.480,00 | **31.980.480,00** | 4.064.516,13 | 832.412,90 | 20.100.000,00 | 0,00 | 2.100.000,00 |
| UMUM | 10.500.000 | 4 × 10.500.000 × 1 = 42.000.000 | 0,00 | 3.500.000,00 | 3.500.000,00 | 4.260.800,00 | **53.260.800,00** | 6.774.193,55 | 1.374.451,61 | 33.500.000,00 | 0,00 | 3.500.000,00 |

THR dan bonus bulanan = orang × dasar upah × faktor ÷ 12. BPJS = orang × (min(dasar; 12 jt) × 4% + dasar × (3,7% + 0,24% + 0,3%) + min(dasar; 10 jt) × 2%). Utang gaji = (gaji bulanan + upah harian, borongan, shift) × 5 ÷ 31; utang BPJS = BPJS × 10 ÷ 31.

### 3.7 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Capex | Pindah dari AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|---|---|
| mesin proses utama | 720.000.000 | 0 | 0 | 6.000.000,00 | 720.000.000 | 366.000.000,00 | 0 | 0,00 |
| pengering baru | 0 | 100.000.000 | 0 | 0,00 | 0 | 0,00 | 100.000.000 | 0,00 |
| kendaraan distribusi | 240.000.000 | 0 | 0 | 2.000.000,00 | 240.000.000 | 98.000.000,00 | 0 | 0,00 |
| peralatan kantor | 36.000.000 | 0 | 0 | 1.000.000,00 | 36.000.000 | 19.000.000,00 | 0 | 0,00 |

Penyusutan = (harga − nilai sisa) ÷ umur. 
Sewa: liabilitas awal 0,00; penambahan 0,00; bunga 0,00; pembayaran 0; liabilitas akhir **0,00**; penyusutan hak guna 0,00; aset hak guna akhir **0,00**; porsi pokok 0,00.
Biaya dibayar di muka: awal 6.000.000,00 + bayar 12.000.000 − amortisasi 1.500.000,00 = **16.500.000,00**.

### 3.8 Pool overhead, tarif pool, faktor serap, alokasi (K-29..K-32)
| Pool (bagian dasar) | Nilai | Porsi variabel | Variabel | Tetap | Tetap terserap (× faktor serap) | Menganggur | Alokasi pati | Alokasi tepung |
|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 22.714.328,00 | 20% | 4.542.865,60 | 18.171.462,40 | 18.171.462,40 | 0,00 | 12.500.127,33 | 10.214.200,67 |
| staf pabrik | 31.980.480,00 | 0% | 0,00 | 31.980.480,00 | 31.980.480,00 | 0,00 | 17.599.467,26 | 14.381.012,74 |
| penyusutan pabrik | 6.000.000,00 | 0% | 0,00 | 6.000.000,00 | 6.000.000,00 | 0,00 | 3.459.285,09 | 2.540.714,91 |
| listrik pabrik | 12.060.000,00 | 60% | 7.236.000,00 | 4.824.000,00 | 4.824.000,00 | 0,00 | 6.953.163,04 | 5.106.836,96 |
| air dan utilitas | 5.025.000,00 | 50% | 2.512.500,00 | 2.512.500,00 | 2.512.500,00 | 0,00 | 2.897.151,27 | 2.127.848,73 |
| pemeliharaan mesin | 6.030.000,00 | 40% | 2.412.000,00 | 3.618.000,00 | 3.618.000,00 | 0,00 | 3.476.581,52 | 2.553.418,48 |
| pemeliharaan bangunan | 3.015.000,00 | 0% | 0,00 | 3.015.000,00 | 3.015.000,00 | 0,00 | 1.809.000,00 | 1.206.000,00 |
| rumah tangga pabrik | 2.010.000,00 | 0% | 0,00 | 2.010.000,00 | 2.010.000,00 | 0,00 | 1.106.141,28 | 903.858,72 |
| mutu dan sanitasi | 4.020.000,00 | 0% | 0,00 | 4.020.000,00 | 4.020.000,00 | 0,00 | 2.252.744,17 | 1.767.255,83 |
| asuransi pabrik | 1.507.500,00 | 0% | 0,00 | 1.507.500,00 | 1.507.500,00 | 0,00 | 869.145,38 | 638.354,62 |
| **Jumlah** | 94.362.308,00 |  | 16.703.365,60 | 77.658.942,40 | 77.658.942,40 | **0,00** | **52.922.806,34** | **41.439.501,66** |

Penyusutan pabrik = aset tetap PABRIK 6.000.000,00 + hak guna 0,00. Pool 4 sampai 10 = dasar × 1,005. Alokasi per produk = (variabel + tetap terserap) × basis produk ÷ jumlah basis.
Basis: jam orang 932,0524 / 761,6059; jam mesin 618,1487 / 454,0070; luas 600,0000 / 400,0000; kg barang jadi 52.745,1613 / 41.378,0645 (pati / tepung).

Bagian mengikuti kegiatan (K-29a): listrik = 20.000 × 1.072,1558 × 1,005 = **21.550.330,74**; air = 0 (tarif kosong); pemeliharaan mesin = 8.000 × 1.072,1558 × 1,005 = **8.620.132,30**; jumlah 30.170.463,03. Per produk menurut jam mesin: pati = 30.170.463,03 × 618,1487 ÷ 1.072,1558 = **17.394.705,51**; tepung = 30.170.463,03 × 454,0070 ÷ 1.072,1558 = **12.775.757,52**.
Overhead pabrik tunai (pool 4 sampai 10, dasar + mengikuti kegiatan) = **63.837.963,03**.

### 3.9 Upah langsung, biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)
- **pati**: bahan = 192.743,0764 × 1.561,082074 + 381,6695 × 11.902,599324 + 2.152,0026 × 2.985,955835 = 311.856.404,76; upah langsung = 80.642.815,90 × 932,0524 ÷ 1.693,6583 = 44.379.277,55; energi 20.410.253,31; overhead = alokasi 52.922.806,34 + mengikuti kegiatan 17.394.705,51 = 70.317.511,85; kredit produk ikutan (25.529.013,25). Biaya produksi = **421.434.434,22**. WIP akhir = 421.434.434,22 × 2 ÷ 31 = **27.189.318,34**; biaya selesai = 421.434.434,22 + 22.000.000,00 − 27.189.318,34 = 416.245.115,88; biaya per kg = (78.000.000,00 + 416.245.115,88) ÷ (10.000,0000 + 52.745,1613) = 7.877,023594; beban pokok = 50.000 × 7.877,023594 = **393.851.179,69**; penghapusan = 100,0000 × 7.877,023594 = **787.702,36**; saldo barang jadi akhir = **99.606.233,83**.
- **tepung**: bahan = 118.283,4086 × 1.561,082074 + 111,5355 × 11.902,599324 + 2.110,2813 × 2.985,955835 = 192.278.878,10; upah langsung = 80.642.815,90 × 761,6059 ÷ 1.693,6583 = 36.263.538,35; energi 12.951.686,05; overhead = alokasi 41.439.501,66 + mengikuti kegiatan 12.775.757,52 = 54.215.259,18; kredit produk ikutan (9.388.530,32). Biaya produksi = **286.320.831,36**. WIP akhir = 286.320.831,36 × 1 ÷ 31 = **9.236.155,85**; biaya selesai = 286.320.831,36 + 9.000.000,00 − 9.236.155,85 = 286.084.675,51; biaya per kg = (40.800.000,00 + 286.084.675,51) ÷ (6.000,0000 + 41.378,0645) = 6.899,494077; beban pokok = 40.000 × 6.899,494077 = **275.979.763,08**; penghapusan = 120,0000 × 6.899,494077 = **827.939,29**; saldo barang jadi akhir = **50.076.973,14**.
- Beban pokok penjualan (K-37) = produk 669.830.942,77 + menganggur 0,00 + penghapusan 1.615.641,65 + produk ikutan 34.393.314,52 = **705.839.898,94**.

### 3.10 Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor = volume × harga daftar | Potongan | Klaim | Retur = % × (kotor − potongan) | Neto |
|---|---|---|---|---|---|---|
| pati | industri pengguna | 30.000 × 12.700 = 381.000.000 | 11.430.000,00 | 3.810.000,00 | 3.695.700,00 | **362.064.300,00** |
| pati | distributor | 20.000 × 13.200 = 264.000.000 | 15.840.000,00 | 0,00 | 4.963.200,00 | **243.196.800,00** |
| tepung | industri pengguna | 24.000 × 10.640 = 255.360.000 | 5.107.200,00 | 1.276.800,00 | 2.502.528,00 | **246.473.472,00** |
| tepung | distributor | 16.000 × 11.050 = 176.800.000 | 8.840.000,00 | 0,00 | 5.038.800,00 | **162.921.200,00** |

Neto per kanal: industri pengguna 608.537.772,00; distributor 406.118.000,00. Penjualan produk ikutan 38.880.947,68. **Pendapatan bersih = 1.053.536.719,68**.

### 3.11 Beban penjualan (K-40..K-44, K-90, K-15)
- Pengiriman = 54.000 × 150 + 36.000 × 250 = 17.100.000,00.
- Komisi = 406.118.000,00 × 0,02 = 8.122.360,00. Promosi = 8.000.000 × 1,005 = 8.040.000,00. Listing = 4.000.000.
- Piutang akhir: industri pengguna = 608.537.772,00 × (1 + 1 × 0,11) × 30 ÷ 31 = 653.687.348,63; distributor = 406.118.000,00 × (1 + 0,8 × 0,11) × 15 ÷ 31 = 213.801.476,13. Cadangan: industri pengguna × 0,01 = 6.536.873,49; distributor × 0,03 = 6.414.044,28. Beban kerugian piutang = 12.950.917,77 − 9.900.000,00 = 3.050.917,77.
- Biaya SDM JUAL 31.980.480,00; penyusutan JUAL 2.000.000,00; beban olah dan jual produk ikutan 4.311.764,72.
- **Beban penjualan = 78.605.522,49**.

### 3.12 Beban umum, lain-lain, keuangan, pajak (K-45, K-57, K-65, K-70, K-83..K-87)
- Beban umum tunai = 17.000.000 × 1,005 = 17.085.000,00; SDM UMUM 53.260.800,00; penyusutan UMUM 1.000.000,00; imbalan kerja 3.000.000; amortisasi dibayar di muka 1.500.000,00. **Beban umum = 75.845.800,00**.
- Lain-lain = laba pelepasan 0,00 + input lain-lain 0 = **0,00**.
- Laba usaha = 1.053.536.719,68 − 705.839.898,94 − 78.605.522,49 − 75.845.800,00 + 0,00 = **193.245.498,25**. Penyusutan total 9.000.000,00; EBITDA **202.245.498,25**.
- Bunga kredit investasi = 500.000.000 × 12% ÷ 12 = 5.000.000,00; bunga rekening koran = 80.000.000,00 × 15% ÷ 12 = 1.000.000,00; bunga sewa 0,00; pendapatan bunga 200.000. Beban keuangan bersih = **5.800.000,00**.
- Laba sebelum pajak = **187.445.498,25**. Penghasilan kena pajak kumulatif (laba sebelum pajak kumulatif + koreksi kumulatif) = 189.445.498,25; PPh tahun berjalan = × 22% = **41.678.009,62**; beban pajak kini bulan ini = **41.678.009,62**.
- Laba bersih = 187.445.498,25 − 41.678.009,62 = **145.767.488,64**. Utang PPh = 0,00 + 41.678.009,62 − 5.000.000 = **36.678.009,62**.

### 3.13 PPN (K-80..K-82)
- PPN keluaran = (608.537.772,00 × 1 + 406.118.000,00 × 0,8 + 38.880.947,68) × 0,11 = **106.954.443,17**.
- Dasar pembelian non-bahan = beban umum tunai 17.085.000,00 + overhead tunai 63.837.963,03 + energi 33.361.939,36 + pengiriman 17.100.000,00 + promosi 8.040.000,00 + listing 4.000.000 + olah ikutan 4.311.764,72 = **147.736.667,12**.
- PPN masukan = (507.362.085,31 + 147.736.667,12 + capex 100.000.000) × 0,11 × 0,9 = **74.754.776,49**.
- Setoran = saldo kurang bayar bulan lalu = 18.000.000,00. Saldo PPN = 18.000.000,00 + 106.954.443,17 − 74.754.776,49 − 18.000.000,00 = **32.199.666,67**.

### 3.14 Modal kerja (K-90..K-96)
- Utang usaha bahan = 507.362.085,31 × 1,099 × 20 ÷ 31 = 359.736.085,00. Utang lain-lain = 147.736.667,12 × 1,099 × 20 ÷ 31 = 104.750.062,69.
- Akrual = (17.085.000,00 + 63.837.963,03 + 33.361.939,36) × 5 ÷ 31 = 18.433.048,77. Liabilitas imbalan kerja = 120.000.000 + 3.000.000 − 0 = 123.000.000.
- Persediaan = bahan 75.256.802,45 + WIP 36.425.474,19 + barang jadi 149.683.206,97 + produk ikutan 5.564.229,06 = 266.929.712,66.
- Aset modal kerja = piutang 867.488.824,76 − cadangan 12.950.917,77 + persediaan + dibayar di muka 16.500.000,00 + pajak dibayar di muka 0,00 = **1.137.967.619,66**.
- Liabilitas modal kerja = 359.736.085,00 + 104.750.062,69 + akrual 18.433.048,77 + THR 117.585.000,00 + gaji 29.185.983,21 + BPJS 4.856.712,26 + bonus 12.285.000,00 + imbalan 123.000.000 + PPh 36.678.009,62 + PPN 32.199.666,67 = **838.709.568,22**.

### 3.15 Arus kas dan rekening koran (K-103, K-71)
- Operasi = laba bersih 145.767.488,64 + penyusutan 9.000.000,00 − laba pelepasan 0,00 − kenaikan aset modal kerja (1.137.967.619,66 − 912.970.000,00) + kenaikan liabilitas modal kerja (838.709.568,22 − 712.700.000,00) = **55.779.437,20**.
- Investasi = hasil pelepasan 0 − capex 100.000.000 = **-100.000.000,00**.
- Pendanaan sebelum rekening koran = − angsuran 10.000.000 − pokok sewa 0,00 − dividen 0 = **-10.000.000,00**.
- Kas sebelum rekening koran = 260.000.000,00 + 55.779.437,20 + -100.000.000,00 + -10.000.000,00 = 205.779.437,20; kas minimum 150.000.000; kelebihan melunasi rekening koran 55.779.437,20 (saldo bulan lalu 80.000.000,00). Pendanaan = **-65.779.437,20**. Arus kas bersih = **-110.000.000,00**. Kas akhir = **150.000.000,00**.
- Pemeriksaan metode langsung: kas masuk 983.202.338,09 − kas keluar 1.093.202.338,09 + kas awal = 150.000.000,00 (selisih 0,00).

### 3.16 Neraca (K-102)
- Jumlah aset = kas 150.000.000,00 + aset modal kerja 1.137.967.619,66 + aset tetap neto (996.000.000 − 483.000.000,00) + AdP 100.000.000 + hak guna 0,00 = **1.900.967.619,66**.
- Jumlah liabilitas = liabilitas modal kerja 838.709.568,22 + kredit investasi 490.000.000 + rekening koran 24.220.562,80 + liabilitas sewa 0,00 = **1.352.930.131,02**.
- Ekuitas = modal 300.000.000 + saldo laba (102.270.000,00 + 145.767.488,64 − dividen 0 = 248.037.488,64) = **548.037.488,64**. Selisih aset − liabilitas − ekuitas = 0,00.

## 4. Hitungan tangan Februari 2027 (2027-02, 28 hari)

### 4.1 Rencana barang jadi dan alur massa (K-23, K-21)
- **pati**: jual 56.000; target stok = jual bulan berikut 42.000 × 7 ÷ 28 = 10.500,0000; dihapus = 12.645,1613 × 0,01 = 126,4516; produksi = 56.000 + 10.500,0000 + 126,4516 − 12.645,1613 = **53.981,2903**; stok akhir = 10.500,0000.
- **tepung**: jual 45.000; target stok = jual bulan berikut 33.000 × 5 ÷ 28 = 5.892,8571; dihapus = 7.258,0645 × 0,02 = 145,1613; produksi = 45.000 + 5.892,8571 + 145,1613 − 7.258,0645 = **43.779,9539**; stok akhir = 5.892,8571.

| Produk | Tahap | Unit masuk = keluar ÷ rendemen | Keluar bagus | Produk ikutan | Susut (sisa) |
|---|---|---|---|---|---|
| pati | persiapan bahan | 179.363,6707 ÷ 0,9 = **199.292,9674** | 179.363,6707 | 11.957,5780 | 7.971,7187 |
| pati | proses utama | 68.158,1949 ÷ 0,38 = **179.363,6707** | 68.158,1949 | 44.840,9177 | 66.364,5581 |
| pati | pengeringan | 54.526,5559 ÷ 0,8 = **68.158,1949** | 54.526,5559 | 0,0000 | 13.631,6390 |
| pati | kemas | 53.981,2903 ÷ 0,99 = **54.526,5559** | 53.981,2903 | 0,0000 | 545,2656 |
| tepung | persiapan bahan | 103.410,6999 ÷ 0,85 = **121.659,6470** | 103.410,6999 | 9.732,7718 | 8.516,1753 |
| tepung | proses utama | 59.564,5632 ÷ 0,576 = **103.410,6999** | 59.564,5632 | 15.511,6050 | 28.334,5318 |
| tepung | pengeringan | 44.673,4224 ÷ 0,75 = **59.564,5632** | 44.673,4224 | 0,0000 | 14.891,1408 |
| tepung | kemas | 43.779,9539 ÷ 0,98 = **44.673,4224** | 43.779,9539 | 0,0000 | 893,4684 |

### 4.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
| Tahap | Jam per shift | Jam tersedia shift dasar | Jam mesin dibutuhkan | Utilisasi | Kekurangan jam | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| persiapan bahan | 23 × 8 × 1 × 0,95 = 174,80 | 2 × 174,80 = 349,60 | 199.292,97 × 0,001 + 121.659,65 × 0,0008 = **296,6207** | 0,848457 | 0,0000 | 0 (cadangan kosong) | 0 |
| proses utama | 23 × 8 × 1 × 0,9 = 165,60 | 2 × 165,60 = 331,20 | 179.363,67 × 0,0012 + 103.410,70 × 0,0014 = **360,0114** | 1,086991 | 28,8114 | min(1; bulat ke atas 0,173982) = **1** | 1 × 18.000.000 × 1,05 = 18.900.000,00 |
| pengeringan | 23 × 8 × 2 × 0,95 = 349,60 | 1 × 349,60 = 349,60 | 68.158,19 × 0,002 + 59.564,56 × 0,0025 = **285,2278** | 0,815869 | 0,0000 | min(1; bulat ke atas 0) = **0** | 0 × 9.000.000 × 1,05 = 0,00 |
| kemas | 23 × 8 × 1 × 1 = 184,00 | 1 × 184,00 = 184,00 | 54.526,56 × 0,0015 + 44.673,42 × 0,002 = **171,1367** | 0,930091 | 0,0000 | 0 (cadangan kosong) | 0 |

Utilisasi penentu = **1,086991**; faktor serap = min(1; 1,086991 ÷ 0,85) = **1**.

| Produk | Jam mesin (semua tahap) | Jam orang (semua tahap) |
|---|---|---|
| pati | 199,2930 + 215,2364 + 136,3164 + 81,7898 = **632,6356** | 398,5859 + 269,0455 + 68,1582 + 218,1062 = **953,8959** |
| tepung | 97,3277 + 144,7750 + 148,9114 + 89,3468 = **480,3610** | 304,1491 + 206,8214 + 71,4775 + 223,3671 = **805,8151** |
| Jumlah | 1.112,9965 | 1.759,7110 |

Jam orang per tahap: persiapan bahan 702,7351; proses utama 475,8669; pengeringan 139,6357; kemas 441,4733.

### 4.3 Produk ikutan (K-23a, K-23b, K-15)
- **ampas dan bungkil** (tahap proses utama): terbentuk = 179.363,67 × 0,25 + 103.410,70 × 0,15 = **60.352,5227** kg; NRV = 600 × (1 − 0,1) = 540,00; nilai masuk = 60.352,5227 × 540,00 = 32.590.362,23. Target stok = terbentuk bulan berikut 45.663,3859 × 5 ÷ 28 = 8.154,1761; terjual = 9.734,2778 + 60.352,5227 − 8.154,1761 = **61.932,6244** kg; rata-rata = (5.230.542,23 + 32.590.362,23) ÷ (9.734,2778 + 60.352,5227) = 539,629491; beban pokok ikutan = 61.932,6244 × 539,629491 = **33.420.670,59**; saldo akhir = 8.154,1761 kg, **4.400.233,87**. Penjualan = 61.932,6244 × 600 = **37.159.574,67**; beban olah dan jual = × 0,1 = 3.715.957,47.
- **limbah persiapan** (tahap persiapan bahan): terbentuk = 199.292,97 × 0,06 + 121.659,65 × 0,08 = **21.690,3498** kg; NRV = 200 × (1 − 0,2) = 160,00; nilai masuk = 21.690,3498 × 160,00 = 3.470.455,97. Target stok = terbentuk bulan berikut 16.337,4246 × 3 ÷ 28 = 1.750,4384; terjual = 2.099,0661 + 21.690,3498 − 1.750,4384 = **22.038,9776** kg; rata-rata = (333.686,83 + 3.470.455,97) ÷ (2.099,0661 + 21.690,3498) = 159,909046; beban pokok ikutan = 22.038,9776 × 159,909046 = **3.524.231,87**; saldo akhir = 1.750,4384 kg, **279.910,93**. Penjualan = 22.038,9776 × 200 = **4.407.795,51**; beban olah dan jual = × 0,2 = 881.559,10.
- Kredit produk ikutan **pati** = 44.840,9177 × 540,00 + 11.957,5780 × 160,00 = **26.127.308,03**.
- Kredit produk ikutan **tepung** = 15.511,6050 × 540,00 + 9.732,7718 × 160,00 = **9.933.510,17**.
- Jumlah kredit 36.060.818,20 = jumlah nilai masuk persediaan ikutan 36.060.818,20.

### 4.4 Bahan: pemakaian, pembelian, rata-rata tertimbang (K-24..K-27)
- Pemakaian **pati**: bahan baku utama = 199.292,97 × 1 × (1 − 0,02) × 1,01 = 197.260,1791; bahan penolong = 199.292,97 × 0,002 × (1 − 0,02) × 1 = 390,6142; kemasan = 53.981,29 × 0,04 × 1,02 = 2.202,4366.
- Pemakaian **tepung**: bahan baku utama = 121.659,65 × 1,05 × (1 − 0,03) × 1,01 = 125.149,4539; bahan penolong = 121.659,65 × 0,001 × (1 − 0,03) × 1 = 118,0099; kemasan = 43.779,95 × 0,05 × 1,02 = 2.232,7776.

| Bahan | Pemakaian | Target stok akhir (pakai bulan berikut × hari ÷ hari kalender) | Stok awal | Pembelian (satuan) | Harga | Pembelian (Rp) | Rata-rata | Pemakaian (Rp) | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| bahan baku utama | 322.409,6331 | 243.188,8546 × 4 ÷ 28 = 34.741,2649 | 41.601,2430 | 322.409,6331 + 34.741,2649 − 41.601,2430 = 315.549,6550 | 1.625,0000 | **512.768.189,44** | (64.942.954,67 + 512.768.189,44) ÷ (41.601,2430 + 315.549,6550) = 1.617,554785 | 521.515.244,75 | **56.195.899,35** |
| bahan penolong | 508,6241 | 385,0561 × 20 ÷ 28 = 275,0401 | 328,1446 | 508,6241 + 275,0401 − 328,1446 = 455,5196 | 12.000,0000 | **5.466.234,75** | (3.905.773,26 + 5.466.234,75) ÷ (328,1446 + 455,5196) = 11.959,215305 | 6.082.744,81 | **3.289.263,20** |
| kemasan | 4.435,2143 | 3.336,3525 × 15 ÷ 28 = 1.787,3317 | 2.146,0714 | 4.435,2143 + 1.787,3317 − 2.146,0714 = 4.076,4746 | 3.000,0000 | **12.229.423,75** | (6.408.074,52 + 12.229.423,75) ÷ (2.146,0714 + 4.076,4746) = 2.995,156359 | 13.284.160,30 | **5.353.337,97** |

Jumlah pembelian bahan = **530.463.847,94**.

### 4.5 Energi proses (K-28), indeks inflasi 1,010025
- **pati**: 179.363,67 × 0,05 × 1500 × 1,010025 [listrik, proses utama] = 13.587.134,36 + 179.363,67 × 0,002 × 6000 × 1,010025 [gas, proses utama] = 2.173.941,50 + 68.158,19 × 0,08 × 800 × 1,010025 [biomassa, pengeringan] = 4.405.854,77 + 54.526,56 × 0,01 × 1500 × 1,010025 [listrik, kemas] = 826.097,77; jumlah **20.993.028,39**.
- **tepung**: 103.410,70 × 0,04 × 1500 × 1,010025 [listrik, proses utama] = 6.266.843,53 + 103.410,70 × 0,003 × 6000 × 1,010025 [gas, proses utama] = 1.880.053,06 + 59.564,56 × 0,1 × 800 × 1,010025 [biomassa, pengeringan] = 4.812.935,83 + 44.673,42 × 0,012 × 1500 × 1,010025 [listrik, kemas] = 812.182,92; jumlah **13.772.015,34**.
- Jumlah energi proses = 34.765.043,74.

### 4.6 SDM per kelompok (K-51..K-58), indeks upah 1,05
Upah harian dan borongan (hanya LANGSUNG, K-52): jam orang tahap JAM (702,7351 + 139,6357) × 20.000 × 1,05 = 17.689.785,18; borongan = kg keluar kemas 97.761,2442 × 120 × 1,05 = 12.317.916,77; biaya shift tambahan = 18.900.000,00; jumlah **48.907.701,95**.

| Kelompok | Dasar upah per orang | Gaji bulanan | Upah harian, borongan, shift | THR | Bonus | BPJS (5 program) | Biaya SDM | Utang gaji akhir | Utang BPJS akhir | Utang THR akhir | THR dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.725.000 | 8 × 4.725.000 × 1,1 = 41.580.000 | 48.907.701,95 | 3.150.000,00 | 3.150.000,00 | 3.870.720,00 | **100.658.421,95** | 16.158.518,21 | 1.382.400,00 | 33.300.000,00 | 0,00 | 6.300.000,00 |
| TIDAK_LANGSUNG | 4.305.000 | 4 × 4.305.000 × 1,05 = 18.081.000 | 0,00 | 1.435.000,00 | 1.435.000,00 | 1.763.328,00 | **22.714.328,00** | 3.228.750,00 | 629.760,00 | 15.170.000,00 | 0,00 | 2.870.000,00 |
| STAF_PABRIK | 8.400.000 | 3 × 8.400.000 × 1 = 25.200.000 | 0,00 | 2.100.000,00 | 2.100.000,00 | 2.580.480,00 | **31.980.480,00** | 4.500.000,00 | 921.600,00 | 22.200.000,00 | 0,00 | 4.200.000,00 |
| JUAL | 6.300.000 | 4 × 6.300.000 × 1 = 25.200.000 | 0,00 | 2.100.000,00 | 2.100.000,00 | 2.580.480,00 | **31.980.480,00** | 4.500.000,00 | 921.600,00 | 22.200.000,00 | 0,00 | 4.200.000,00 |
| UMUM | 10.500.000 | 4 × 10.500.000 × 1 = 42.000.000 | 0,00 | 3.500.000,00 | 3.500.000,00 | 4.260.800,00 | **53.260.800,00** | 7.500.000,00 | 1.521.714,29 | 37.000.000,00 | 0,00 | 7.000.000,00 |

THR dan bonus bulanan = orang × dasar upah × faktor ÷ 12. BPJS = orang × (min(dasar; 12 jt) × 4% + dasar × (3,7% + 0,24% + 0,3%) + min(dasar; 10 jt) × 2%). Utang gaji = (gaji bulanan + upah harian, borongan, shift) × 5 ÷ 28; utang BPJS = BPJS × 10 ÷ 28.

### 4.7 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Capex | Pindah dari AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|---|---|
| mesin proses utama | 720.000.000 | 0 | 0 | 6.000.000,00 | 720.000.000 | 372.000.000,00 | 0 | 0,00 |
| pengering baru | 0 | 50.000.000 | 150.000.000 | 2.000.000,00 | 150.000.000 | 2.000.000,00 | 0 | 0,00 |
| kendaraan distribusi | 240.000.000 | 0 | 0 | 2.000.000,00 | 240.000.000 | 100.000.000,00 | 0 | 0,00 |
| peralatan kantor | 36.000.000 | 0 | 0 | 1.000.000,00 | 36.000.000 | 20.000.000,00 | 0 | 0,00 |

Penyusutan = (harga − nilai sisa) ÷ umur. 
Sewa: liabilitas awal 0,00; penambahan 214.558.211,30 (nilai kini anuitas di muka 24 × 10.000.000, 1% per bulan); bunga 0,00; pembayaran 10.000.000; liabilitas akhir **204.558.211,30**; penyusutan hak guna 8.939.925,47; aset hak guna akhir **205.618.285,83**; porsi pokok 10.000.000,00.
Biaya dibayar di muka: awal 16.500.000,00 + bayar 0 − amortisasi 1.500.000,00 = **15.000.000,00**.

### 4.8 Pool overhead, tarif pool, faktor serap, alokasi (K-29..K-32)
| Pool (bagian dasar) | Nilai | Porsi variabel | Variabel | Tetap | Tetap terserap (× faktor serap) | Menganggur | Alokasi pati | Alokasi tepung |
|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 22.714.328,00 | 20% | 4.542.865,60 | 18.171.462,40 | 18.171.462,40 | 0,00 | 12.312.876,30 | 10.401.451,70 |
| staf pabrik | 31.980.480,00 | 0% | 0,00 | 31.980.480,00 | 31.980.480,00 | 0,00 | 17.335.828,48 | 14.644.651,52 |
| penyusutan pabrik | 16.939.925,47 | 0% | 0,00 | 16.939.925,47 | 16.939.925,47 | 0,00 | 9.628.780,86 | 7.311.144,61 |
| listrik pabrik | 12.120.300,00 | 60% | 7.272.180,00 | 4.848.120,00 | 4.848.120,00 | 0,00 | 6.889.269,55 | 5.231.030,45 |
| air dan utilitas | 5.050.125,00 | 50% | 2.525.062,50 | 2.525.062,50 | 2.525.062,50 | 0,00 | 2.870.528,98 | 2.179.596,02 |
| pemeliharaan mesin | 6.060.150,00 | 40% | 2.424.060,00 | 3.636.090,00 | 3.636.090,00 | 0,00 | 3.444.634,77 | 2.615.515,23 |
| pemeliharaan bangunan | 3.030.075,00 | 0% | 0,00 | 3.030.075,00 | 3.030.075,00 | 0,00 | 1.818.045,00 | 1.212.030,00 |
| rumah tangga pabrik | 2.020.050,00 | 0% | 0,00 | 2.020.050,00 | 2.020.050,00 | 0,00 | 1.095.019,22 | 925.030,78 |
| mutu dan sanitasi | 4.040.100,00 | 0% | 0,00 | 4.040.100,00 | 4.040.100,00 | 0,00 | 2.230.841,20 | 1.809.258,80 |
| asuransi pabrik | 1.515.037,50 | 0% | 0,00 | 1.515.037,50 | 1.515.037,50 | 0,00 | 861.158,69 | 653.878,81 |
| **Jumlah** | 105.470.570,97 |  | 16.764.168,10 | 88.706.402,87 | 88.706.402,87 | **0,00** | **58.486.983,06** | **46.983.587,91** |

Penyusutan pabrik = aset tetap PABRIK 8.000.000,00 + hak guna 8.939.925,47. Pool 4 sampai 10 = dasar × 1,010025. Alokasi per produk = (variabel + tetap terserap) × basis produk ÷ jumlah basis.
Basis: jam orang 953,8959 / 805,8151; jam mesin 632,6356 / 480,3610; luas 600,0000 / 400,0000; kg barang jadi 53.981,2903 / 43.779,9539 (pati / tepung).

Bagian mengikuti kegiatan (K-29a): listrik = 20.000 × 1.112,9965 × 1,010025 = **22.483.086,72**; air = 0 (tarif kosong); pemeliharaan mesin = 8.000 × 1.112,9965 × 1,010025 = **8.993.234,69**; jumlah 31.476.321,41. Per produk menurut jam mesin: pati = 31.476.321,41 × 632,6356 ÷ 1.112,9965 = **17.891.377,49**; tepung = 31.476.321,41 × 480,3610 ÷ 1.112,9965 = **13.584.943,92**.
Overhead pabrik tunai (pool 4 sampai 10, dasar + mengikuti kegiatan) = **65.312.158,91**.

### 4.9 Upah langsung, biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)
- **pati**: bahan = 197.260,1791 × 1.617,554785 + 390,6142 × 11.959,215305 + 2.202,4366 × 2.995,156359 = 330.347.228,31; upah langsung = 100.658.421,95 × 953,8959 ÷ 1.759,7110 = 54.564.444,88; energi 20.993.028,39; overhead = alokasi 58.486.983,06 + mengikuti kegiatan 17.891.377,49 = 76.378.360,55; kredit produk ikutan (26.127.308,03). Biaya produksi = **456.155.754,11**. WIP akhir = 456.155.754,11 × 2 ÷ 28 = **32.582.553,86**; biaya selesai = 456.155.754,11 + 27.189.318,34 − 32.582.553,86 = 450.762.518,58; biaya per kg = (99.606.233,83 + 450.762.518,58) ÷ (12.645,1613 + 53.981,2903) = 8.260,514242; beban pokok = 56.000 × 8.260,514242 = **462.588.797,53**; penghapusan = 126,4516 × 8.260,514242 = **1.044.555,35**; saldo barang jadi akhir = **86.735.399,54**.
- **tepung**: bahan = 125.149,4539 × 1.617,554785 + 118,0099 × 11.959,215305 + 2.232,7776 × 2.995,156359 = 210.534.921,54; upah langsung = 100.658.421,95 × 805,8151 ÷ 1.759,7110 = 46.093.977,08; energi 13.772.015,34; overhead = alokasi 46.983.587,91 + mengikuti kegiatan 13.584.943,92 = 60.568.531,83; kredit produk ikutan (9.933.510,17). Biaya produksi = **321.035.935,62**. WIP akhir = 321.035.935,62 × 1 ÷ 28 = **11.465.569,13**; biaya selesai = 321.035.935,62 + 9.236.155,85 − 11.465.569,13 = 318.806.522,34; biaya per kg = (50.076.973,14 + 318.806.522,34) ÷ (7.258,0645 + 43.779,9539) = 7.227,621816; beban pokok = 45.000 × 7.227,621816 = **325.242.981,73**; penghapusan = 145,1613 × 7.227,621816 = **1.049.170,91**; saldo barang jadi akhir = **42.591.342,85**.
- Beban pokok penjualan (K-37) = produk 787.831.779,26 + menganggur 0,00 + penghapusan 2.093.726,26 + produk ikutan 36.944.902,46 = **826.870.407,97**.

### 4.10 Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor = volume × harga daftar | Potongan | Klaim | Retur = % × (kotor − potongan) | Neto |
|---|---|---|---|---|---|---|
| pati | industri pengguna | 33.000 × 12.700 = 419.100.000 | 12.573.000,00 | 4.191.000,00 | 4.065.270,00 | **398.270.730,00** |
| pati | distributor | 23.000 × 13.200 = 303.600.000 | 18.216.000,00 | 0,00 | 5.707.680,00 | **279.676.320,00** |
| tepung | industri pengguna | 27.000 × 10.640 = 287.280.000 | 5.745.600,00 | 1.436.400,00 | 2.815.344,00 | **277.282.656,00** |
| tepung | distributor | 18.000 × 11.050 = 198.900.000 | 9.945.000,00 | 0,00 | 5.668.650,00 | **183.286.350,00** |

Neto per kanal: industri pengguna 675.553.386,00; distributor 462.962.670,00. Penjualan produk ikutan 41.567.370,18. **Pendapatan bersih = 1.180.083.426,18**.

### 4.11 Beban penjualan (K-40..K-44, K-90, K-15)
- Pengiriman = 60.000 × 150 + 41.000 × 250 = 19.250.000,00.
- Komisi = 462.962.670,00 × 0,02 = 9.259.253,40. Promosi = 8.000.000 × 1,010025 = 8.080.200,00. Listing = 4.000.000.
- Piutang akhir: industri pengguna = 675.553.386,00 × (1 + 1 × 0,11) × 30 ÷ 28 = 803.425.991,21; distributor = 462.962.670,00 × (1 + 0,8 × 0,11) × 15 ÷ 28 = 269.841.099,09. Cadangan: industri pengguna × 0,01 = 8.034.259,91; distributor × 0,03 = 8.095.232,97. Beban kerugian piutang = 16.129.492,88 − 12.950.917,77 = 3.178.575,11.
- Biaya SDM JUAL 31.980.480,00; penyusutan JUAL 2.000.000,00; beban olah dan jual produk ikutan 4.597.516,57.
- **Beban penjualan = 82.346.025,08**.

### 4.12 Beban umum, lain-lain, keuangan, pajak (K-45, K-57, K-65, K-70, K-83..K-87)
- Beban umum tunai = 17.000.000 × 1,010025 = 17.170.425,00; SDM UMUM 53.260.800,00; penyusutan UMUM 1.000.000,00; imbalan kerja 3.000.000; amortisasi dibayar di muka 1.500.000,00. **Beban umum = 75.931.225,00**.
- Lain-lain = laba pelepasan 0,00 + input lain-lain 1.000.000 = **1.000.000,00**.
- Laba usaha = 1.180.083.426,18 − 826.870.407,97 − 82.346.025,08 − 75.931.225,00 + 1.000.000,00 = **195.935.768,12**. Penyusutan total 19.939.925,47; EBITDA **215.875.693,59**.
- Bunga kredit investasi = 490.000.000 × 12% ÷ 12 = 4.900.000,00; bunga rekening koran = 24.220.562,80 × 15% ÷ 12 = 302.757,04; bunga sewa 0,00; pendapatan bunga 200.000. Beban keuangan bersih = **5.002.757,04**.
- Laba sebelum pajak = **190.933.011,09**. Penghasilan kena pajak kumulatif (laba sebelum pajak kumulatif + koreksi kumulatif) = 382.378.509,34; PPh tahun berjalan = × 22% = **84.123.272,05**; beban pajak kini bulan ini = **42.445.262,44**.
- Laba bersih = 190.933.011,09 − 42.445.262,44 = **148.487.748,65**. Utang PPh = 36.678.009,62 + 42.445.262,44 − 5.000.000 = **74.123.272,05**.

### 4.13 PPN (K-80..K-82)
- PPN keluaran = (675.553.386,00 × 1 + 462.962.670,00 × 0,8 + 41.567.370,18) × 0,11 = **119.623.998,14**.
- Dasar pembelian non-bahan = beban umum tunai 17.170.425,00 + overhead tunai 65.312.158,91 + energi 34.765.043,74 + pengiriman 19.250.000,00 + promosi 8.080.200,00 + listing 4.000.000 + olah ikutan 4.597.516,57 = **153.175.344,22**.
- PPN masukan = (530.463.847,94 + 153.175.344,22 + capex 50.000.000) × 0,11 × 0,9 = **72.630.280,02**.
- Setoran = saldo kurang bayar bulan lalu = 32.199.666,67. Saldo PPN = 32.199.666,67 + 119.623.998,14 − 72.630.280,02 − 32.199.666,67 = **46.993.718,12**.

### 4.14 Modal kerja (K-90..K-96)
- Utang usaha bahan = 530.463.847,94 × 1,099 × 20 ÷ 28 = 416.414.120,63. Utang lain-lain = 153.175.344,22 × 1,099 × 20 ÷ 28 = 120.242.645,21.
- Akrual = (17.170.425,00 + 65.312.158,91 + 34.765.043,74) × 5 ÷ 28 = 20.937.076,37. Liabilitas imbalan kerja = 123.000.000 + 3.000.000 − 5.000.000 = 121.000.000.
- Persediaan = bahan 64.838.500,53 + WIP 44.048.122,99 + barang jadi 129.326.742,38 + produk ikutan 4.680.144,80 = 242.893.510,70.
- Aset modal kerja = piutang 1.073.267.090,29 − cadangan 16.129.492,88 + persediaan + dibayar di muka 15.000.000,00 + pajak dibayar di muka 0,00 = **1.315.031.108,11**.
- Liabilitas modal kerja = 416.414.120,63 + 120.242.645,21 + akrual 20.937.076,37 + THR 129.870.000,00 + gaji 35.887.268,21 + BPJS 5.377.074,29 + bonus 24.570.000,00 + imbalan 121.000.000 + PPh 74.123.272,05 + PPN 46.993.718,12 = **995.415.174,87**.

### 4.15 Arus kas dan rekening koran (K-103, K-71)
- Operasi = laba bersih 148.487.748,65 + penyusutan 19.939.925,47 − laba pelepasan 0,00 − kenaikan aset modal kerja (1.315.031.108,11 − 1.137.967.619,66) + kenaikan liabilitas modal kerja (995.415.174,87 − 838.709.568,22) = **148.069.792,32**.
- Investasi = hasil pelepasan 0 − capex 50.000.000 = **-50.000.000,00**.
- Pendanaan sebelum rekening koran = − angsuran 10.000.000 − pokok sewa 10.000.000,00 − dividen 0 = **-20.000.000,00**.
- Kas sebelum rekening koran = 150.000.000,00 + 148.069.792,32 + -50.000.000,00 + -20.000.000,00 = 228.069.792,32; kas minimum 150.000.000; kelebihan melunasi rekening koran 24.220.562,80 (saldo bulan lalu 24.220.562,80). Pendanaan = **-44.220.562,80**. Arus kas bersih = **53.849.229,51**. Kas akhir = **203.849.229,51**.
- Pemeriksaan metode langsung: kas masuk 1.095.129.158,79 − kas keluar 1.041.279.929,27 + kas awal = 203.849.229,51 (selisih 0,00).

### 4.16 Neraca (K-102)
- Jumlah aset = kas 203.849.229,51 + aset modal kerja 1.315.031.108,11 + aset tetap neto (1.146.000.000 − 494.000.000,00) + AdP 0 + hak guna 205.618.285,83 = **2.376.498.623,46**.
- Jumlah liabilitas = liabilitas modal kerja 995.415.174,87 + kredit investasi 480.000.000 + rekening koran 0,00 + liabilitas sewa 204.558.211,30 = **1.679.973.386,17**.
- Ekuitas = modal 300.000.000 + saldo laba (248.037.488,64 + 148.487.748,65 − dividen 0 = 396.525.237,28) = **696.525.237,28**. Selisih aset − liabilitas − ekuitas = 0,00.

## 5. Hitungan tangan Maret 2027 (2027-03, 31 hari)

### 5.1 Rencana barang jadi dan alur massa (K-23, K-21)
- **pati**: jual 42.000; target stok = jual bulan itu sendiri (K-03) 42.000 × 7 ÷ 31 = 9.483,8710; dihapus = 10.500,0000 × 0,01 = 105,0000; produksi = 42.000 + 9.483,8710 + 105,0000 − 10.500,0000 = **41.088,8710**; stok akhir = 9.483,8710.
- **tepung**: jual 33.000; target stok = jual bulan itu sendiri (K-03) 33.000 × 5 ÷ 31 = 5.322,5806; dihapus = 5.892,8571 × 0,02 = 117,8571; produksi = 33.000 + 5.322,5806 + 117,8571 − 5.892,8571 = **32.547,5806**; stok akhir = 5.322,5806.

| Produk | Tahap | Unit masuk = keluar ÷ rendemen | Keluar bagus | Produk ikutan | Susut (sisa) |
|---|---|---|---|---|---|
| pati | persiapan bahan | 136.526,0200 ÷ 0,9 = **151.695,5777** | 136.526,0200 | 9.101,7347 | 6.067,8231 |
| pati | proses utama | 51.879,8876 ÷ 0,38 = **136.526,0200** | 51.879,8876 | 34.131,5050 | 50.514,6274 |
| pati | pengeringan | 41.503,9101 ÷ 0,8 = **51.879,8876** | 41.503,9101 | 0,0000 | 10.375,9775 |
| pati | kemas | 41.088,8710 ÷ 0,99 = **41.503,9101** | 41.088,8710 | 0,0000 | 415,0391 |
| tepung | persiapan bahan | 76.879,2060 ÷ 0,85 = **90.446,1247** | 76.879,2060 | 7.235,6900 | 6.331,2287 |
| tepung | proses utama | 44.282,4226 ÷ 0,576 = **76.879,2060** | 44.282,4226 | 11.531,8809 | 21.064,9024 |
| tepung | pengeringan | 33.211,8170 ÷ 0,75 = **44.282,4226** | 33.211,8170 | 0,0000 | 11.070,6057 |
| tepung | kemas | 32.547,5806 ÷ 0,98 = **33.211,8170** | 32.547,5806 | 0,0000 | 664,2363 |

### 5.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
| Tahap | Jam per shift | Jam tersedia shift dasar | Jam mesin dibutuhkan | Utilisasi | Kekurangan jam | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| persiapan bahan | 26 × 8 × 1 × 0,95 = 197,60 | 2 × 197,60 = 395,20 | 151.695,58 × 0,001 + 90.446,12 × 0,0008 = **224,0525** | 0,566934 | 0,0000 | 0 (cadangan kosong) | 0 |
| proses utama | 26 × 8 × 1 × 0,9 = 187,20 | 2 × 187,20 = 374,40 | 136.526,02 × 0,0012 + 76.879,21 × 0,0014 = **271,4621** | 0,725059 | 0,0000 | min(1; bulat ke atas 0) = **0** | 0 × 18.000.000 × 1,05 = 0,00 |
| pengeringan | 26 × 8 × 2 × 0,95 = 395,20 | 1 × 395,20 = 395,20 | 51.879,89 × 0,002 + 44.282,42 × 0,0025 = **214,4658** | 0,542677 | 0,0000 | min(1; bulat ke atas 0) = **0** | 0 × 9.000.000 × 1,05 = 0,00 |
| kemas | 26 × 8 × 1 × 1 = 208,00 | 1 × 208,00 = 208,00 | 41.503,91 × 0,0015 + 33.211,82 × 0,002 = **128,6795** | 0,618651 | 0,0000 | 0 (cadangan kosong) | 0 |

Utilisasi penentu = **0,725059**; faktor serap = min(1; 0,725059 ÷ 0,85) = **0,853011**.

| Produk | Jam mesin (semua tahap) | Jam orang (semua tahap) |
|---|---|---|
| pati | 151,6956 + 163,8312 + 103,7598 + 62,2559 = **481,5424** | 303,3912 + 204,7890 + 51,8799 + 166,0156 = **726,0757** |
| tepung | 72,3569 + 107,6309 + 110,7061 + 66,4236 = **357,1175** | 226,1153 + 153,7584 + 53,1389 + 166,0591 = **599,0717** |
| Jumlah | 838,6599 | 1.325,1474 |

Jam orang per tahap: persiapan bahan 529,5065; proses utama 358,5474; pengeringan 105,0188; kemas 332,0747.

### 5.3 Produk ikutan (K-23a, K-23b, K-15)
- **ampas dan bungkil** (tahap proses utama): terbentuk = 136.526,02 × 0,25 + 76.879,21 × 0,15 = **45.663,3859** kg; NRV = 650 × (1 − 0,1) = 585,00; nilai masuk = 45.663,3859 × 585,00 = 26.713.080,74. Target stok = terbentuk bulan itu sendiri (K-03) 45.663,3859 × 5 ÷ 31 = 7.365,0622; terjual = 8.154,1761 + 45.663,3859 − 7.365,0622 = **46.452,4997** kg; rata-rata = (4.400.233,87 + 26.713.080,74) ÷ (8.154,1761 + 45.663,3859) = 578,125680; beban pokok ikutan = 46.452,4997 × 578,125680 = **26.855.383,00**; saldo akhir = 7.365,0622 kg, **4.257.931,62**. Penjualan = 46.452,4997 × 650 = **30.194.124,80**; beban olah dan jual = × 0,1 = 3.019.412,48.
- **limbah persiapan** (tahap persiapan bahan): terbentuk = 151.695,58 × 0,06 + 90.446,12 × 0,08 = **16.337,4246** kg; NRV = 200 × (1 − 0,2) = 160,00; nilai masuk = 16.337,4246 × 160,00 = 2.613.987,94. Target stok = terbentuk bulan itu sendiri (K-03) 16.337,4246 × 3 ÷ 31 = 1.581,0411; terjual = 1.750,4384 + 16.337,4246 − 1.581,0411 = **16.506,8219** kg; rata-rata = (279.910,93 + 2.613.987,94) ÷ (1.750,4384 + 16.337,4246) = 159,991198; beban pokok ikutan = 16.506,8219 × 159,991198 = **2.640.946,21**; saldo akhir = 1.581,0411 kg, **252.952,66**. Penjualan = 16.506,8219 × 200 = **3.301.364,38**; beban olah dan jual = × 0,2 = 660.272,88.
- Kredit produk ikutan **pati** = 34.131,5050 × 585,00 + 9.101,7347 × 160,00 = **21.423.207,97**.
- Kredit produk ikutan **tepung** = 11.531,8809 × 585,00 + 7.235,6900 × 160,00 = **7.903.860,72**.
- Jumlah kredit 29.327.068,69 = jumlah nilai masuk persediaan ikutan 29.327.068,69.

### 5.4 Bahan: pemakaian, pembelian, rata-rata tertimbang (K-24..K-27)
- Pemakaian **pati**: bahan baku utama = 151.695,58 × 1 × (1 − 0,02) × 1,01 = 150.148,2828; bahan penolong = 151.695,58 × 0,002 × (1 − 0,02) × 1 = 297,3233; kemasan = 41.088,87 × 0,04 × 1,02 = 1.676,4259.
- Pemakaian **tepung**: bahan baku utama = 90.446,12 × 1,05 × (1 − 0,03) × 1,01 = 93.040,5718; bahan penolong = 90.446,12 × 0,001 × (1 − 0,03) × 1 = 87,7327; kemasan = 32.547,58 × 0,05 × 1,02 = 1.659,9266.

| Bahan | Pemakaian | Target stok akhir (pakai bulan berikut × hari ÷ hari kalender) | Stok awal | Pembelian (satuan) | Harga | Pembelian (Rp) | Rata-rata | Pemakaian (Rp) | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| bahan baku utama | 243.188,8546 | 243.188,8546 × 4 ÷ 31 = 31.379,2070 | 34.741,2649 | 243.188,8546 + 31.379,2070 − 34.741,2649 = 239.826,7967 | 1.625,0000 | **389.718.544,67** | (56.195.899,35 + 389.718.544,67) ÷ (34.741,2649 + 239.826,7967) = 1.624,057952 | 394.952.793,28 | **50.961.650,75** |
| bahan penolong | 385,0561 | 385,0561 × 20 ÷ 31 = 248,4233 | 275,0401 | 385,0561 + 248,4233 − 275,0401 = 358,4393 | 12.000,0000 | **4.301.271,53** | (3.289.263,20 + 4.301.271,53) ÷ (275,0401 + 358,4393) = 11.982,292359 | 4.613.854,45 | **2.976.680,29** |
| kemasan | 3.336,3525 | 3.336,3525 × 15 ÷ 31 = 1.614,3641 | 1.787,3317 | 3.336,3525 + 1.614,3641 − 1.787,3317 = 3.163,3850 | 3.000,0000 | **9.490.154,89** | (5.353.337,97 + 9.490.154,89) ÷ (1.787,3317 + 3.163,3850) = 2.998,251325 | 10.003.223,45 | **4.840.269,41** |

Jumlah pembelian bahan = **403.509.971,08**.

### 5.5 Energi proses (K-28), indeks inflasi 1,015075125
- **pati**: 136.526,02 × 0,05 × 1500 × 1,015075125 [listrik, proses utama] = 10.393.812,51 + 136.526,02 × 0,002 × 6000 × 1,015075125 [gas, proses utama] = 1.663.010,00 + 51.879,89 × 0,08 × 800 × 1,015075125 [biomassa, pengeringan] = 3.370.366,94 + 41.503,91 × 0,01 × 1500 × 1,015075125 [listrik, kemas] = 631.943,80; jumlah **16.059.133,25**.
- **tepung**: 76.879,21 × 0,04 × 1500 × 1,015075125 [listrik, proses utama] = 4.682.290,18 + 76.879,21 × 0,003 × 6000 × 1,015075125 [gas, proses utama] = 1.404.687,05 + 44.282,42 × 0,1 × 800 × 1,015075125 [biomassa, pengeringan] = 3.595.998,86 + 33.211,82 × 0,012 × 1500 × 1,015075125 [listrik, kemas] = 606.824,81; jumlah **10.289.800,89**.
- Jumlah energi proses = 26.348.934,14.

### 5.6 SDM per kelompok (K-51..K-58), indeks upah 1,05
Upah harian dan borongan (hanya LANGSUNG, K-52): jam orang tahap JAM (529,5065 + 105,0188) × 20.000 × 1,05 = 13.325.030,50; borongan = kg keluar kemas 73.636,4516 × 120 × 1,05 = 9.278.192,90; biaya shift tambahan = 0,00; jumlah **22.603.223,40**.

| Kelompok | Dasar upah per orang | Gaji bulanan | Upah harian, borongan, shift | THR | Bonus | BPJS (5 program) | Biaya SDM | Utang gaji akhir | Utang BPJS akhir | Utang THR akhir | THR dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.725.000 | 8 × 4.725.000 × 1,1 = 41.580.000 | 22.603.223,40 | 3.150.000,00 | 3.150.000,00 | 3.870.720,00 | **74.353.943,40** | 10.352.132,81 | 1.248.619,35 | 0,00 | 36.450.000,00 | 9.450.000,00 |
| TIDAK_LANGSUNG | 4.305.000 | 4 × 4.305.000 × 1,05 = 18.081.000 | 0,00 | 1.435.000,00 | 1.435.000,00 | 1.763.328,00 | **22.714.328,00** | 2.916.290,32 | 568.815,48 | 0,00 | 16.605.000,00 | 4.305.000,00 |
| STAF_PABRIK | 8.400.000 | 3 × 8.400.000 × 1 = 25.200.000 | 0,00 | 2.100.000,00 | 2.100.000,00 | 2.580.480,00 | **31.980.480,00** | 4.064.516,13 | 832.412,90 | 0,00 | 24.300.000,00 | 6.300.000,00 |
| JUAL | 6.300.000 | 4 × 6.300.000 × 1 = 25.200.000 | 0,00 | 2.100.000,00 | 2.100.000,00 | 2.580.480,00 | **31.980.480,00** | 4.064.516,13 | 832.412,90 | 0,00 | 24.300.000,00 | 6.300.000,00 |
| UMUM | 10.500.000 | 4 × 10.500.000 × 1 = 42.000.000 | 0,00 | 3.500.000,00 | 3.500.000,00 | 4.260.800,00 | **53.260.800,00** | 6.774.193,55 | 1.374.451,61 | 0,00 | 40.500.000,00 | 10.500.000,00 |

THR dan bonus bulanan = orang × dasar upah × faktor ÷ 12. BPJS = orang × (min(dasar; 12 jt) × 4% + dasar × (3,7% + 0,24% + 0,3%) + min(dasar; 10 jt) × 2%). Utang gaji = (gaji bulanan + upah harian, borongan, shift) × 5 ÷ 31; utang BPJS = BPJS × 10 ÷ 31.

### 5.7 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Capex | Pindah dari AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|---|---|
| mesin proses utama | 720.000.000 | 0 | 0 | 6.000.000,00 | 720.000.000 | 378.000.000,00 | 0 | 0,00 |
| pengering baru | 150.000.000 | 0 | 0 | 2.000.000,00 | 150.000.000 | 4.000.000,00 | 0 | 0,00 |
| kendaraan distribusi | 240.000.000 | 0 | 0 | 0,00 | 0 | 0,00 | 0 | 10.000.000,00 |
| peralatan kantor | 36.000.000 | 0 | 0 | 1.000.000,00 | 36.000.000 | 21.000.000,00 | 0 | 0,00 |

Penyusutan = (harga − nilai sisa) ÷ umur. Kendaraan distribusi dilepas: laba = 150.000.000 − (240.000.000 − 100.000.000) = 10.000.000,00. 
Sewa: liabilitas awal 204.558.211,30; penambahan 0,00; bunga 2.045.582,11; pembayaran 10.000.000; liabilitas akhir **196.603.793,42**; penyusutan hak guna 8.939.925,47; aset hak guna akhir **196.678.360,36**; porsi pokok 7.954.417,89.
Biaya dibayar di muka: awal 15.000.000,00 + bayar 0 − amortisasi 1.500.000,00 = **13.500.000,00**.

### 5.8 Pool overhead, tarif pool, faktor serap, alokasi (K-29..K-32)
| Pool (bagian dasar) | Nilai | Porsi variabel | Variabel | Tetap | Tetap terserap (× faktor serap) | Menganggur | Alokasi pati | Alokasi tepung |
|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 22.714.328,00 | 20% | 4.542.865,60 | 18.171.462,40 | 15.500.451,13 | 2.671.011,27 | 10.982.148,23 | 9.061.168,50 |
| staf pabrik | 31.980.480,00 | 0% | 0,00 | 31.980.480,00 | 27.279.690,34 | 4.700.789,66 | 14.947.107,16 | 12.332.583,18 |
| penyusutan pabrik | 16.939.925,47 | 0% | 0,00 | 16.939.925,47 | 14.449.937,00 | 2.489.988,47 | 8.296.876,69 | 6.153.060,31 |
| listrik pabrik | 12.180.901,50 | 60% | 7.308.540,90 | 4.872.360,60 | 4.156.175,53 | 716.185,07 | 6.582.820,29 | 4.881.896,14 |
| air dan utilitas | 5.075.375,62 | 50% | 2.537.687,81 | 2.537.687,81 | 2.164.674,75 | 373.013,06 | 2.700.006,40 | 2.002.356,17 |
| pemeliharaan mesin | 6.090.450,75 | 40% | 2.436.180,30 | 3.654.270,45 | 3.117.131,65 | 537.138,80 | 3.188.605,21 | 2.364.706,73 |
| pemeliharaan bangunan | 3.045.225,38 | 0% | 0,00 | 3.045.225,38 | 2.597.609,71 | 447.615,67 | 1.558.565,82 | 1.039.043,88 |
| rumah tangga pabrik | 2.030.150,25 | 0% | 0,00 | 2.030.150,25 | 1.731.739,80 | 298.410,45 | 948.856,09 | 782.883,71 |
| mutu dan sanitasi | 4.060.300,50 | 0% | 0,00 | 4.060.300,50 | 3.463.479,61 | 596.820,89 | 1.932.608,97 | 1.530.870,64 |
| asuransi pabrik | 1.522.612,69 | 0% | 0,00 | 1.522.612,69 | 1.298.804,85 | 223.807,83 | 745.748,84 | 553.056,02 |
| **Jumlah** | 105.639.750,16 |  | 16.825.274,61 | 88.814.475,55 | 75.759.694,37 | **13.054.781,17** | **51.883.343,71** | **40.701.625,27** |

Penyusutan pabrik = aset tetap PABRIK 8.000.000,00 + hak guna 8.939.925,47. Pool 4 sampai 10 = dasar × 1,015075125. Alokasi per produk = (variabel + tetap terserap) × basis produk ÷ jumlah basis.
Basis: jam orang 726,0757 / 599,0717; jam mesin 481,5424 / 357,1175; luas 600,0000 / 400,0000; kg barang jadi 41.088,8710 / 32.547,5806 (pati / tepung).

Bagian mengikuti kegiatan (K-29a): listrik = 20.000 × 838,6599 × 1,015075125 = **17.026.056,48**; air = 0 (tarif kosong); pemeliharaan mesin = 8.000 × 838,6599 × 1,015075125 = **6.810.422,59**; jumlah 23.836.479,07. Per produk menurut jam mesin: pati = 23.836.479,07 × 481,5424 ÷ 838,6599 = **13.686.449,13**; tepung = 23.836.479,07 × 357,1175 ÷ 838,6599 = **10.150.029,94**.
Overhead pabrik tunai (pool 4 sampai 10, dasar + mengikuti kegiatan) = **57.841.495,75**.

### 5.9 Upah langsung, biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)
- **pati**: bahan = 150.148,2828 × 1.624,057952 + 297,3233 × 11.982,292359 + 1.676,4259 × 2.998,251325 = 252.438.474,17; upah langsung = 74.353.943,40 × 726,0757 ÷ 1.325,1474 = 40.740.065,07; energi 16.059.133,25; overhead = alokasi 51.883.343,71 + mengikuti kegiatan 13.686.449,13 = 65.569.792,84; kredit produk ikutan (21.423.207,97). Biaya produksi = **353.384.257,36**. WIP akhir = 353.384.257,36 × 2 ÷ 31 = **22.798.984,35**; biaya selesai = 353.384.257,36 + 32.582.553,86 − 22.798.984,35 = 363.167.826,88; biaya per kg = (86.735.399,54 + 363.167.826,88) ÷ (10.500,0000 + 41.088,8710) = 8.720,935697; beban pokok = 42.000 × 8.720,935697 = **366.279.299,29**; penghapusan = 105,0000 × 8.720,935697 = **915.698,25**; saldo barang jadi akhir = **82.708.228,87**.
- **tepung**: bahan = 93.040,5718 × 1.624,057952 + 87,7327 × 11.982,292359 + 1.659,9266 × 2.998,251325 = 157.131.397,00; upah langsung = 74.353.943,40 × 599,0717 ÷ 1.325,1474 = 33.613.878,33; energi 10.289.800,89; overhead = alokasi 40.701.625,27 + mengikuti kegiatan 10.150.029,94 = 50.851.655,22; kredit produk ikutan (7.903.860,72). Biaya produksi = **243.982.870,72**. WIP akhir = 243.982.870,72 × 1 ÷ 31 = **7.870.415,18**; biaya selesai = 243.982.870,72 + 11.465.569,13 − 7.870.415,18 = 247.578.024,67; biaya per kg = (42.591.342,85 + 247.578.024,67) ÷ (5.892,8571 + 32.547,5806) = 7.548,544819; beban pokok = 33.000 × 7.548,544819 = **249.101.979,03**; penghapusan = 117,8571 × 7.548,544819 = **889.649,93**; saldo barang jadi akhir = **40.177.738,55**.
- Beban pokok penjualan (K-37) = produk 615.381.278,33 + menganggur 13.054.781,17 + penghapusan 1.805.348,17 + produk ikutan 29.496.329,21 = **659.737.736,88**.

### 5.10 Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor = volume × harga daftar | Potongan | Klaim | Retur = % × (kotor − potongan) | Neto |
|---|---|---|---|---|---|---|
| pati | industri pengguna | 25.000 × 12.700 = 317.500.000 | 9.525.000,00 | 3.175.000,00 | 3.079.750,00 | **301.720.250,00** |
| pati | distributor | 17.000 × 13.200 = 224.400.000 | 13.464.000,00 | 0,00 | 4.218.720,00 | **206.717.280,00** |
| tepung | industri pengguna | 20.000 × 10.640 = 212.800.000 | 4.256.000,00 | 1.064.000,00 | 2.085.440,00 | **205.394.560,00** |
| tepung | distributor | 13.000 × 11.050 = 143.650.000 | 7.182.500,00 | 0,00 | 4.094.025,00 | **132.373.475,00** |

Neto per kanal: industri pengguna 507.114.810,00; distributor 339.090.755,00. Penjualan produk ikutan 33.495.489,18. **Pendapatan bersih = 879.701.054,18**.

### 5.11 Beban penjualan (K-40..K-44, K-90, K-15)
- Pengiriman = 45.000 × 150 + 30.000 × 250 = 14.250.000,00.
- Komisi = 339.090.755,00 × 0,02 = 6.781.815,10. Promosi = 8.000.000 × 1,015075125 = 8.120.601,00. Listing = 4.000.000.
- Piutang akhir: industri pengguna = 507.114.810,00 × (1 + 1 × 0,11) × 30 ÷ 31 = 544.739.457,19; distributor = 339.090.755,00 × (1 + 0,8 × 0,11) × 15 ÷ 31 = 178.514.874,89. Cadangan: industri pengguna × 0,01 = 5.447.394,57; distributor × 0,03 = 5.355.446,25. Beban kerugian piutang = 10.802.840,82 − 16.129.492,88 = -5.326.652,07.
- Biaya SDM JUAL 31.980.480,00; penyusutan JUAL 0,00; beban olah dan jual produk ikutan 3.679.685,36.
- **Beban penjualan = 63.485.929,39**.

### 5.12 Beban umum, lain-lain, keuangan, pajak (K-45, K-57, K-65, K-70, K-83..K-87)
- Beban umum tunai = 17.000.000 × 1,015075125 = 17.256.277,12; SDM UMUM 53.260.800,00; penyusutan UMUM 1.000.000,00; imbalan kerja 3.000.000; amortisasi dibayar di muka 1.500.000,00. **Beban umum = 76.017.077,12**.
- Lain-lain = laba pelepasan 10.000.000,00 + input lain-lain 0 = **10.000.000,00**.
- Laba usaha = 879.701.054,18 − 659.737.736,88 − 63.485.929,39 − 76.017.077,12 + 10.000.000,00 = **90.460.310,79**. Penyusutan total 17.939.925,47; EBITDA **108.400.236,26**.
- Bunga kredit investasi = 480.000.000 × 12% ÷ 12 = 4.800.000,00; bunga rekening koran = 0,00 × 15% ÷ 12 = 0,00; bunga sewa 2.045.582,11; pendapatan bunga 200.000. Beban keuangan bersih = **6.645.582,11**.
- Laba sebelum pajak = **83.814.728,68**. Penghasilan kena pajak kumulatif (laba sebelum pajak kumulatif + koreksi kumulatif) = 468.193.238,02; PPh tahun berjalan = × 22% = **103.002.512,36**; beban pajak kini bulan ini = **18.879.240,31**.
- Laba bersih = 83.814.728,68 − 18.879.240,31 = **64.935.488,37**. Utang PPh = 74.123.272,05 + 18.879.240,31 − 5.000.000 = **88.002.512,36**.

### 5.13 PPN (K-80..K-82)
- PPN keluaran = (507.114.810,00 × 1 + 339.090.755,00 × 0,8 + 33.495.489,18) × 0,11 = **89.307.119,35**.
- Dasar pembelian non-bahan = beban umum tunai 17.256.277,12 + overhead tunai 57.841.495,75 + energi 26.348.934,14 + pengiriman 14.250.000,00 + promosi 8.120.601,00 + listing 4.000.000 + olah ikutan 3.679.685,36 = **131.496.993,38**.
- PPN masukan = (403.509.971,08 + 131.496.993,38 + capex 0) × 0,11 × 0,9 = **52.965.689,48**.
- Setoran = saldo kurang bayar bulan lalu = 46.993.718,12. Saldo PPN = 46.993.718,12 + 89.307.119,35 − 52.965.689,48 − 46.993.718,12 = **36.341.429,87**.

### 5.14 Modal kerja (K-90..K-96)
- Utang usaha bahan = 403.509.971,08 × 1,099 × 20 ÷ 31 = 286.101.585,95. Utang lain-lain = 131.496.993,38 × 1,099 × 20 ÷ 31 = 93.235.610,14.
- Akrual = (17.256.277,12 + 57.841.495,75 + 26.348.934,14) × 5 ÷ 31 = 16.362.372,10. Liabilitas imbalan kerja = 121.000.000 + 3.000.000 − 0 = 124.000.000.
- Persediaan = bahan 58.778.600,44 + WIP 30.669.399,53 + barang jadi 122.885.967,43 + produk ikutan 4.510.884,28 = 216.844.851,68.
- Aset modal kerja = piutang 723.254.332,08 − cadangan 10.802.840,82 + persediaan + dibayar di muka 13.500.000,00 + pajak dibayar di muka 0,00 = **942.796.342,94**.
- Liabilitas modal kerja = 286.101.585,95 + 93.235.610,14 + akrual 16.362.372,10 + THR 0,00 + gaji 28.171.648,94 + BPJS 4.856.712,26 + bonus 36.855.000,00 + imbalan 124.000.000 + PPh 88.002.512,36 + PPN 36.341.429,87 = **713.926.871,62**.

### 5.15 Arus kas dan rekening koran (K-103, K-71)
- Operasi = laba bersih 64.935.488,37 + penyusutan 17.939.925,47 − laba pelepasan 10.000.000,00 − kenaikan aset modal kerja (942.796.342,94 − 1.315.031.108,11) + kenaikan liabilitas modal kerja (713.926.871,62 − 995.415.174,87) = **163.621.875,75**.
- Investasi = hasil pelepasan 150.000.000 − capex 0 = **150.000.000,00**.
- Pendanaan sebelum rekening koran = − angsuran 10.000.000 − pokok sewa 7.954.417,89 − dividen 400.000.000 = **-417.954.417,89**.
- Kas sebelum rekening koran = 203.849.229,51 + 163.621.875,75 + 150.000.000,00 + -417.954.417,89 = 99.516.687,38; kas minimum 150.000.000; kekurangan ditarik 50.483.312,62 (sisa plafon 300.000.000,00). Pendanaan = **-367.471.105,27**. Arus kas bersih = **-53.849.229,51**. Kas akhir = **150.000.000,00**.
- Pemeriksaan metode langsung: kas masuk 1.519.704.244,36 − kas keluar 1.573.553.473,88 + kas awal = 150.000.000,00 (selisih 0,00).

### 5.16 Neraca (K-102)
- Jumlah aset = kas 150.000.000,00 + aset modal kerja 942.796.342,94 + aset tetap neto (906.000.000 − 403.000.000,00) + AdP 0 + hak guna 196.678.360,36 = **1.792.474.703,30**.
- Jumlah liabilitas = liabilitas modal kerja 713.926.871,62 + kredit investasi 470.000.000 + rekening koran 50.483.312,62 + liabilitas sewa 196.603.793,42 = **1.431.013.977,65**.
- Ekuitas = modal 300.000.000 + saldo laba (396.525.237,28 + 64.935.488,37 − dividen 400.000.000 = 61.460.725,65) = **361.460.725,65**. Selisih aset − liabilitas − ekuitas = 0,00.

## 6. Ringkasan kunci (dibulatkan, sama dengan `kunci.csv`)

| Pos | Label | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|---|
| L1.13.PPH_YTD | PPh badan tahun berjalan | 41.678.010 | 84.123.272 | 103.002.512 |
| L1.13.PPH | Beban PPh badan bulan ini | 41.678.010 | 42.445.262 | 18.879.240 |
| L1.13.PAJAK_TANGGUHAN | Beban (manfaat) pajak tangguhan | 0 | 0 | 0 |
| L1.13.UTANG_PPH | Utang (lebih bayar) PPh badan | 36.678.010 | 74.123.272 | 88.002.512 |
| L1.13.PPH_FINAL | Beban PPh final | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | Utang (dibayar di muka) PPh final | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | PPN keluaran | 106.954.443 | 119.623.998 | 89.307.119 |
| L1.13.DASAR_BELI_LAIN | Pembelian non-bahan kena PPN | 147.736.667 | 153.175.344 | 131.496.993 |
| L1.13.PPN_MASUKAN | PPN masukan | 74.754.776 | 72.630.280 | 52.965.689 |
| L1.13.SETOR_PPN | Setoran PPN | 18.000.000 | 32.199.667 | 46.993.718 |
| L1.13.SALDO_PPN | Saldo PPN kurang (lebih) bayar | 32.199.667 | 46.993.718 | 36.341.430 |
| L1.13.OCI_UKUR_ULANG | OCI pengukuran kembali imbalan kerja | 0 | 0 | 0 |
| L1.13.OCI_LINDUNG | OCI lindung nilai arus kas | 0 | 0 | 0 |
| L1.13.OCI | Penghasilan komprehensif lain | 0 | 0 | 0 |
| L1.13.AKUM_OCI | Akumulasi penghasilan komprehensif lain | 0 | 0 | 0 |
| L1.13.MODAL | Modal disetor | 300.000.000 | 300.000.000 | 300.000.000 |
| L1.13.SALDO_LABA | Saldo laba | 248.037.489 | 396.525.237 | 61.460.726 |
| L1.15.PENDAPATAN | Pendapatan bersih | 1.053.536.720 | 1.180.083.426 | 879.701.054 |
| L1.15.HPP | Beban pokok penjualan | 705.839.899 | 826.870.408 | 659.737.737 |
| L1.15.LABA_KOTOR | Laba kotor | 347.696.821 | 353.213.018 | 219.963.317 |
| L1.15.BEBAN_JUAL | Beban penjualan | 78.605.522 | 82.346.025 | 63.485.929 |
| L1.15.BEBAN_UMUM | Beban umum dan administrasi | 75.845.800 | 75.931.225 | 76.017.077 |
| L1.15.LAIN | Pendapatan (beban) lain-lain | 0 | 1.000.000 | 10.000.000 |
| L1.15.EBIT | Laba usaha | 193.245.498 | 195.935.768 | 90.460.311 |
| L1.15.PENY_TOTAL | Penyusutan | 9.000.000 | 19.939.925 | 17.939.925 |
| L1.15.EBITDA | Laba usaha sebelum penyusutan (EBITDA) | 202.245.498 | 215.875.694 | 108.400.236 |
| L1.15.KEUANGAN | Beban keuangan bersih | 5.800.000 | 5.002.757 | 6.645.582 |
| L1.15.LSP | Laba sebelum pajak | 187.445.498 | 190.933.011 | 83.814.729 |
| L1.15.LABA_BERSIH | Laba bersih | 145.767.489 | 148.487.749 | 64.935.488 |
| L1.15.LABA_KOMPREHENSIF | Laba komprehensif | 145.767.489 | 148.487.749 | 64.935.488 |
| L1.15.KAS | Kas dan setara kas | 150.000.000 | 203.849.230 | 150.000.000 |
| L1.15.MK_ASET | Aset modal kerja | 1.137.967.620 | 1.315.031.108 | 942.796.343 |
| L1.15.MK_LIAB | Liabilitas modal kerja | 838.709.568 | 995.415.175 | 713.926.872 |
| L1.15.TOTAL_ASET | Jumlah aset | 1.900.967.620 | 2.376.498.623 | 1.792.474.703 |
| L1.15.TOTAL_LIAB | Jumlah liabilitas | 1.352.930.131 | 1.679.973.386 | 1.431.013.978 |
| L1.15.EKUITAS | Ekuitas | 548.037.489 | 696.525.237 | 361.460.726 |
| L1.15.AK_OPERASI | Arus kas operasi | 55.779.437 | 148.069.792 | 163.621.876 |
| L1.15.AK_INVESTASI | Arus kas investasi | -100.000.000 | -50.000.000 | 150.000.000 |
| L1.15.AK_PENDANAAN_DASAR | Arus kas pendanaan sebelum rekening koran | -10.000.000 | -20.000.000 | -417.954.418 |
| L1.15.AK_PENDANAAN | Arus kas pendanaan | -65.779.437 | -44.220.563 | -367.471.105 |
| L1.15.ARUS_KAS_BERSIH | Arus kas bersih | -110.000.000 | 53.849.230 | -53.849.230 |
| AKUN:KAS | saldo akun TB | 150.000.000 | 203.849.230 | 150.000.000 |
| AKUN:PIUTANG | saldo akun TB | 867.488.825 | 1.073.267.090 | 723.254.332 |
| AKUN:CKPN | saldo akun TB | -12.950.918 | -16.129.493 | -10.802.841 |
| AKUN:PERS_BAHAN | saldo akun TB | 75.256.802 | 64.838.501 | 58.778.600 |
| AKUN:PERS_WIP | saldo akun TB | 36.425.474 | 44.048.123 | 30.669.400 |
| AKUN:PERS_JADI | saldo akun TB | 149.683.207 | 129.326.742 | 122.885.967 |
| AKUN:PERS_IKUTAN | saldo akun TB | 5.564.229 | 4.680.145 | 4.510.884 |
| AKUN:ASET_TETAP | saldo akun TB | 996.000.000 | 1.146.000.000 | 906.000.000 |
| AKUN:AKUM | saldo akun TB | -483.000.000 | -494.000.000 | -403.000.000 |
| AKUN:ADP | saldo akun TB | 100.000.000 | 0 | 0 |
| AKUN:ROU | saldo akun TB | 0 | 205.618.286 | 196.678.360 |
| AKUN:PREPAID | saldo akun TB | 16.500.000 | 15.000.000 | 13.500.000 |
| AKUN:UTANG_USAHA | saldo akun TB | -359.736.085 | -416.414.121 | -286.101.586 |
| AKUN:UTANG_LAIN | saldo akun TB | -104.750.063 | -120.242.645 | -93.235.610 |
| AKUN:AKRUAL | saldo akun TB | -18.433.049 | -20.937.076 | -16.362.372 |
| AKUN:UTANG_THR | saldo akun TB | -117.585.000 | -129.870.000 | 0 |
| AKUN:UTANG_GAJI | saldo akun TB | -29.185.983 | -35.887.268 | -28.171.649 |
| AKUN:UTANG_BPJS | saldo akun TB | -4.856.712 | -5.377.074 | -4.856.712 |
| AKUN:UTANG_BONUS | saldo akun TB | -12.285.000 | -24.570.000 | -36.855.000 |
| AKUN:LIAB_IMBALAN | saldo akun TB | -123.000.000 | -121.000.000 | -124.000.000 |
| AKUN:LIAB_SEWA | saldo akun TB | 0 | -204.558.211 | -196.603.793 |
| AKUN:UTANG_BANK | saldo akun TB | -514.220.563 | -480.000.000 | -520.483.313 |
| AKUN:UTANG_PPN | saldo akun TB | -106.954.443 | -194.378.775 | -236.692.176 |
| AKUN:PPN_MASUK | saldo akun TB | 74.754.776 | 147.385.057 | 200.350.746 |
| AKUN:UTANG_PPH | saldo akun TB | -41.678.010 | -84.123.272 | -103.002.512 |
| AKUN:PPH25 | saldo akun TB | 5.000.000 | 10.000.000 | 15.000.000 |
| AKUN:MODAL | saldo akun TB | -300.000.000 | -300.000.000 | -300.000.000 |
| AKUN:PENJUALAN | saldo akun TB | -1.077.160.000 | -2.286.040.000 | -3.184.390.000 |
| AKUN:POTONGAN | saldo akun TB | 41.217.200 | 87.696.800 | 122.124.300 |
| AKUN:KLAIM | saldo akun TB | 5.086.800 | 10.714.200 | 14.953.200 |
| AKUN:RETUR | saldo akun TB | 16.200.228 | 34.457.172 | 47.935.107 |
| AKUN:PDPT_SAMPINGAN | saldo akun TB | -38.880.948 | -80.448.318 | -113.943.807 |
| AKUN:HPP | saldo akun TB | 669.830.943 | 1.457.662.722 | 2.073.044.000 |
| AKUN:IDLE | saldo akun TB | 0 | 0 | 13.054.781 |
| AKUN:AFKIR | saldo akun TB | 1.615.642 | 3.709.368 | 5.514.716 |
| AKUN:HPP_IKUTAN | saldo akun TB | 34.393.315 | 71.338.217 | 100.834.546 |
| AKUN:BIAYA_DISERAP | saldo akun TB | -238.537.526 | -510.907.884 | -728.032.210 |

## 7. Pemeriksaan sendiri

- 45 identitas diperiksa dengan pecahan penuh; yang tidak nol: 0.
- Tiap bulan: aset = liabilitas + ekuitas; kas akhir = kas awal + arus kas bersih; kas metode tidak langsung = kas metode langsung.
- Neraca massa tiap produk dan tahap: masuk = keluar bagus + produk ikutan + susut, susut tidak negatif.
- Jumlah kredit produk ikutan = nilai masuk persediaan produk ikutan; pool dasar = alokasi + menganggur; bagian mengikuti kegiatan habis teralokasi; biaya SDM langsung habis teralokasi.
- Shift tambahan: 2027-01 proses utama 0, pengeringan 0; 2027-02 proses utama 1, pengeringan 0; 2027-03 proses utama 0, pengeringan 0.
- Faktor serap dan beban menganggur: 2027-01 1 / 0,00; 2027-02 1 / 0,00; 2027-03 0,853011 / 13.054.781,17.

## 8. Akun TB biaya konversi yang diserap (Revisi 11, bagian O)

BIAYA_DISERAP = − (upah langsung K-33 + energi proses K-28 + overhead per produk K-32 dan K-29a), semua produk, dasar produksi bulan itu, kumulatif sejak Januari tanpa saldo pembuka. Tidak termasuk bahan, kredit produk ikutan, kapasitas menganggur, dan saldo barang dalam proses.

**2027-01**

| Produk | Upah langsung | Energi proses | Alokasi pool | Mengikuti kegiatan | Biaya konversi |
|---|---|---|---|---|---|
| pati | 44.379.277,55 | 20.410.253,31 | 52.922.806,34 | 17.394.705,51 | 135.107.042,71 |
| tepung | 36.263.538,35 | 12.951.686,05 | 41.439.501,66 | 12.775.757,52 | 103.430.483,59 |
| Jumlah | 80.642.815,90 | 33.361.939,36 | 94.362.308,00 | 30.170.463,03 | 238.537.526,30 |

Pemeriksaan silang: SDM LANGSUNG 80.642.815,90 + sepuluh pool bagian dasar 94.362.308,00 + bagian mengikuti kegiatan 30.170.463,03 + energi 33.361.939,36 − kapasitas menganggur 0,00 = 238.537.526,30. Saldo kumulatif BIAYA_DISERAP = **-238.537.526,30**.

**2027-02**

| Produk | Upah langsung | Energi proses | Alokasi pool | Mengikuti kegiatan | Biaya konversi |
|---|---|---|---|---|---|
| pati | 54.564.444,88 | 20.993.028,39 | 58.486.983,06 | 17.891.377,49 | 151.935.833,82 |
| tepung | 46.093.977,08 | 13.772.015,34 | 46.983.587,91 | 13.584.943,92 | 120.434.524,26 |
| Jumlah | 100.658.421,95 | 34.765.043,74 | 105.470.570,97 | 31.476.321,41 | 272.370.358,08 |

Pemeriksaan silang: SDM LANGSUNG 100.658.421,95 + sepuluh pool bagian dasar 105.470.570,97 + bagian mengikuti kegiatan 31.476.321,41 + energi 34.765.043,74 − kapasitas menganggur 0,00 = 272.370.358,08. Saldo kumulatif BIAYA_DISERAP = **-510.907.884,37**.

**2027-03**

| Produk | Upah langsung | Energi proses | Alokasi pool | Mengikuti kegiatan | Biaya konversi |
|---|---|---|---|---|---|
| pati | 40.740.065,07 | 16.059.133,25 | 51.883.343,71 | 13.686.449,13 | 122.368.991,16 |
| tepung | 33.613.878,33 | 10.289.800,89 | 40.701.625,27 | 10.150.029,94 | 94.755.334,44 |
| Jumlah | 74.353.943,40 | 26.348.934,14 | 92.584.968,99 | 23.836.479,07 | 217.124.325,60 |

Pemeriksaan silang: SDM LANGSUNG 74.353.943,40 + sepuluh pool bagian dasar 105.639.750,16 + bagian mengikuti kegiatan 23.836.479,07 + energi 26.348.934,14 − kapasitas menganggur 13.054.781,17 = 217.124.325,60. Saldo kumulatif BIAYA_DISERAP = **-728.032.209,97**.

Hubungan kontrol TB (pecahan penuh, tepat nol): (1) jumlah semua akun neraca termasuk SALDO_LABA = 0; (2) jumlah semua akun laba rugi = − laba bersih kumulatif + saldo IDLE.

| Bulan | Jumlah akun laba rugi | − laba bersih kumulatif | Saldo IDLE | Selisih |
|---|---|---|---|---|
| 2027-01 | -145.767.488,64 | -145.767.488,64 | 0,00 | 0,00 |
| 2027-02 | -294.255.237,28 | -294.255.237,28 | 0,00 | 0,00 |
| 2027-03 | -346.135.944,48 | -359.190.725,65 | 13.054.781,17 | 0,00 |

Akun K3_HAK_BAHAN dan K3_BEBAN_HAK_BAHAN nol (blok kosong, K-17) dan tidak ditulis di `kunci.csv`.
