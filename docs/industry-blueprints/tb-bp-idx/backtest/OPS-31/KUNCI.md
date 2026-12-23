# KUNCI OPS-31: skenario rekaan pedagang busana multikanal (REKAAN)

Semua angka di berkas ini REKAAN. Dihitung tangan (skrip aritmetika penyusun, pecahan penuh) dari `KEBIJAKAN.md` OPS-31, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Tanda koma adalah desimal, titik pemisah ribuan.

## 1. Cerita bisnis

Sebuah pedagang busana rekaan menjual dua kategori barang, **atasan** dan **bawahan**, lewat tiga kanal: **toko** sendiri, **konsinyasi** di department store (lima counter yang dijaga SPG, department store memotong margin dari harga jual), dan **online** lewat marketplace (kena komisi, subsidi ongkos kirim, dan retur). Barang dibeli dari dua prinsipal: **vendor utama** (rabat 3%) dan **maklon** (rabat 1%). Satu gudang melayani semua kanal dengan lima aktivitas: terima, simpan, ambil dan kemas, muat dan kirim, retur.

Januari adalah bulan normal dan stok dinaikkan untuk Februari yang ramai. Februari adalah puncak penjualan: aktivitas ambil dan kemas menjadi penentu utilisasi. Maret sepi: utilisasi turun di bawah kapasitas normal sehingga timbul beban kapasitas menganggur, dan ruang simpan menjadi utilisasi acuan. Perusahaan menyelesaikan perlengkapan toko baru (siap Februari), mulai menyewa ruang pamer di Februari, melepas kendaraan lama di Maret, membayar THR dan dividen di Maret, dan memakai rekening koran untuk menjaga kas minimum.

## 2. Angka masukan dalam bahasa biasa

### Kalender (K-05) dan indeks (K-07)
| Bulan | Hari kalender | Libur dan hari tidak bekerja | Hari kerja | Inflasi bulan itu | Indeks inflasi | Kenaikan upah | Indeks upah |
|---|---|---|---|---|---|---|---|
| Januari | 31 | 5 | 26 | 0,4% | 1,004 | 5% | 1,05 |
| Februari | 28 | 4 | 24 | 0,6% | 1,010024 | 0% | 1,05 |
| Maret | 31 | 5 | 26 | 0,5% | 1,015074 | 0% | 1,05 |

Semua input skenario (L1.17) kosong. Tidak ada valuta asing.

### Penjualan (K-10..K-18)
| Produk | Kanal | Permintaan Jan / Feb / Mar (pcs) | Alokasi ukuran tepat | Harga daftar | Markdown | Margin DS | Potongan gabungan | Promo dan rafaksi | Retur |
|---|---|---|---|---|---|---|---|---|---|
| atasan | toko | 3.000 / 3.400 / 2.800 | 95% | 200.000 | 10% | 0% | 10% | 2% | 1% |
| atasan | konsinyasi | 2.000 / 2.300 / 1.900 | 100% | 220.000 | 5% | 25% | 30% | 0% | 0% |
| atasan | online | 1.500 / 1.800 / 1.400 | 100% | 190.000 | 12% | 0% | 12% | 3% | 8% |
| bawahan | toko | 2.000 / 2.200 / 1.800 | 100% | 300.000 | 8% | 0% | 8% | 0% | 0% |
| bawahan | konsinyasi | 1.500 / 1.600 / 1.300 | 90% | 330.000 | 5% | 25% | 30% | 2% | 0% |
| bawahan | online | 1.000 / 1.200 / 900 | 100% | 280.000 | 10% | 0% | 10% | 3% | 6% |

Porsi retur layak jual kembali: atasan 70%, bawahan 60%. Komisi marketplace dan biaya platform kanal online 8%; subsidi ongkos kirim dan kemasan online Rp 5.000 per pcs terkirim. Konsinyasi: 5 counter × 1,5 SPG per counter = 7,5 orang (K-18).

### Pengiriman (K-15a)
| Kanal | Unit per titik antar | Porsi armada sendiri | Titik antar per trip | Kapasitas muat per trip | Km per trip | Liter per km | Perawatan per km | Biaya per trip | Tarif jasa angkut per unit |
|---|---|---|---|---|---|---|---|---|---|
| toko | 200 | 100% | 4 | 600 | 60 | 0,15 | 800 | 50.000 | 0 |
| konsinyasi | 100 | 60% | 5 | 800 | 80 | 0,15 | 1.000 | 75.000 | 1.500 |
| online | 2 | 0% | 50 | 500 | 0 | 0 | 0 | 0 | 9.000 |

Harga BBM Rp 10.000 per liter (harga Desember 2026, diindeks inflasi). Perawatan per km diindeks inflasi; biaya per trip dan tarif jasa angkut tidak.

### Kapasitas aktivitas dan ruang (K-20..K-23)
| Aktivitas | Basis upah | Shift | Jam per shift | Lini | Henti | Kapasitas unit per jam per lini | Orang per lini | Bobot masuk | Bobot keluar | Bobot retur | Tarif borongan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| terima | BORONG | 1 | 8 | 2 | 5% | 60 | 1 | 1 | 0 | 0 | 300 |
| simpan | BULANAN | 1 | 8 | 1 | 0% | 200 | 2 | 1 | 0 | 0,5 | 0 |
| ambil dan kemas | JAM | 1 | 8 | 3 | 10% | 25 | 2 | 0 | 1 | 0 | 0 |
| muat dan kirim | BULANAN | 1 | 8 | 2 | 5% | 40 | 2 | 0 | 0,9 | 0 | 0 |
| retur | JAM | 1 | 8 | 1 | 0% | 5 | 1 | 0 | 0 | 1 | 0 |

| Produk | Aktivitas | Jam alat per unit | Jam orang per unit |
|---|---|---|---|
| atasan | terima | 0,01 | 0,02 |
| atasan | simpan | 0,005 | 0,01 |
| atasan | ambil dan kemas | 0,02 | 0,05 |
| atasan | muat dan kirim | 0,008 | 0,015 |
| atasan | retur | 0 | 0,2 |
| bawahan | terima | 0,012 | 0,025 |
| bawahan | simpan | 0,008 | 0,012 |
| bawahan | ambil dan kemas | 0,025 | 0,06 |
| bawahan | muat dan kirim | 0,01 | 0,02 |
| bawahan | retur | 0 | 0,25 |

Ruang per unit: atasan 0,02, bawahan 0,03; kapasitas ruang simpan 260. Utilisasi kapasitas normal 85%. Tarif jam pekerja harian Rp 18.000 (harga Desember 2026). Pekerja harian (memo) 6 orang.

### Pembelian, prinsipal, persediaan (K-24..K-28d)
| Produk | Waktu tunggu | Siklus pesan | Pengaman dasar | Stok tambahan Jan / Feb / Mar | Rusak saat terima | Kurang saat terima | Selisih opname | Penghapusan | Harga beli vendor Jan / Feb / Mar | Ongkos kirim masuk | Porsi transfer × ongkos transfer |
|---|---|---|---|---|---|---|---|---|---|---|---|
| atasan | 10 | 7 | 5 | 3 / 3 / 2 | 1% | 0,5% | 0,4% | 1% | 100.000 / 100.000 / 103.000 | 1.500 | 10% × 4.000 = 400 |
| bawahan | 14 | 7 | 4 | 2 / 2 / 2 | 0,5% | 0,5% | 0,3% | 0,6% | 155.000 / 155.000 / 155.000 | 2.000 | 8% × 5.000 = 400 |

| Produk | Porsi vendor utama | Porsi maklon | Kompensasi penurunan harga per unit stok Jan / Feb / Mar | Insentif per unit terjual | Porsi barang rusak dapat diklaim | Porsi stok usang | Selisih ke NRV | Porsi dibiayai | Luas (m²) |
|---|---|---|---|---|---|---|---|---|---|
| atasan | 70% | 30% | 0 / 1.000 / 0 | 500 | 50% | 8% | 30% | 50% | 700 |
| bawahan | 40% | 60% | 0 / 0 / 1.500 | 800 | 40% | 10% | 25% | 40% | 500 |

| Prinsipal | Rabat | Klaim ditolak | Hari tagih klaim | Uang muka vendor (saldo akhir) Jan / Feb / Mar |
|---|---|---|---|---|
| vendor utama | 3% | 5% | 30 | 60.000.000 / 80.000.000 / 70.000.000 |
| maklon | 1% | 10% | 20 | 20.000.000 / 20.000.000 / 25.000.000 |

Bunga pembiayaan persediaan 11% per tahun.

### Pool biaya gudang dan toko (K-29..K-32)
| Pool | Dasar per bulan (harga Des 2026) | Tarif per jam alat | Porsi variabel | Basis alokasi |
|---|---|---|---|---|
| SDM tidak langsung | dihitung (SDM atau penyusutan) | kosong | 20% | jam orang |
| staf gudang dan toko | dihitung (SDM atau penyusutan) | kosong | 0% | jam orang |
| penyusutan | dihitung (SDM atau penyusutan) | kosong | 0% | jam alat |
| listrik | 12.000.000 | 15.000 | 60% | jam alat |
| air dan utilitas | 3.000.000 | kosong | 50% | jam alat |
| pemeliharaan alat | 5.000.000 | 6.000 | 40% | jam alat |
| pemeliharaan bangunan | 4.000.000 | kosong | 0% | luas |
| keamanan dan kebersihan | 6.000.000 | kosong | 0% | luas |
| mutu dan opname | 3.000.000 | kosong | 0% | unit terjual |
| asuransi persediaan | 2.500.000 | kosong | 0% | luas |

Porsi biaya bersama engine = 1.

### SDM (K-50..K-58)
| Kelompok | Orang dasar | Orang khusus | Gaji pokok | Tunjangan | Lembur | Faktor THR | Faktor bonus |
|---|---|---|---|---|---|---|---|
| LANGSUNG | 10 | 0 | 4.000.000 | 500.000 | 10% | 1 | 1 |
| TIDAK_LANGSUNG | 3 | 0 | 4.200.000 | 300.000 | 5% | 1 | 1 |
| STAF_PABRIK | 4 | 0 | 7.000.000 | 1.000.000 | 0% | 1 | 1 |
| JUAL | 6 | 7,5 | 4.500.000 | 500.000 | 0% | 1 | 1 |
| UMUM | 6 | 0 | 8.000.000 | 2.000.000 | 0% | 1 | 1 |

THR dibayar bulan 3, bonus bulan 12. BPJS: Kesehatan 4% (batas 12.000.000), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10.000.000). Hari gaji belum dibayar 5, hari BPJS belum disetor 10. Beban imbalan kerja Rp 4.000.000 per bulan; pesangon dibayar Februari Rp 6.000.000; kerugian pengukuran kembali Maret Rp 6.000.000.

### Beban, aset, sewa, pendanaan, pajak
- Beban umum dasar per bulan (departemen keuangan dan umum): SEWA_KANTOR_DASAR 12.000.000; KOMUNIKASI_DASAR 2.000.000; ATK_DASAR 1.500.000; PROFESIONAL_DASAR 10.000.000; TI_DASAR 4.000.000. Promosi dasar 25.000.000. Listing konsinyasi 5.000.000 per bulan. Ongkos kirim per unit dan komisi lapis umum kosong.
- Aset **rak dan alat angkut gudang**: tujuan PABRIK, umur 120 bulan, nilai sisa 0, perolehan 2022-01, harga 720.000.000, akumulasi 360.000.000.
- Aset **perlengkapan toko baru**: tujuan PABRIK, umur 60 bulan, nilai sisa 30.000.000, aset baru: belanja modal Januari 100.000.000, Februari 250.000.000, siap pakai Februari.
- Aset **kendaraan operasional lama**: tujuan JUAL, umur 96 bulan, nilai sisa 48.000.000, perolehan 2023-01, harga 240.000.000, akumulasi 96.000.000; dilepas Maret dengan hasil 150.000.000.
- Aset **peralatan kantor**: tujuan UMUM, umur 36 bulan, nilai sisa 0, perolehan 2025-07, harga 36.000.000, akumulasi 18.000.000.
- Sewa **ruang pamer**: tujuan JUAL, mulai Februari, 24 bulan, bayar di muka 12.000.000 per bulan, diskonto 12% per tahun.
- Biaya dibayar di muka: bayar Januari 12.000.000, masa manfaat 12 bulan. Provisi: beban 2.000.000 per bulan, pemakaian Maret 3.000.000.
- Kredit investasi bunga 12%, angsuran 10.000.000 per bulan. Rekening koran bunga 15%, plafon 500.000.000. Kas minimum 300.000.000. Dividen Maret 150.000.000.
- PPN 11%; porsi penjualan kena PPN: toko 100%, konsinyasi 100%, online 90%; porsi PPN masukan dapat dikreditkan 90%. PPh badan 22%, koreksi fiskal 2.000.000 per bulan, PPh 25 20.000.000 per bulan. Saldo aset pajak tangguhan akhir bulan: 10.000.000 / 12.000.000 / 9.000.000.
- Hari piutang: toko 2, konsinyasi 30, online 7; cadangan kerugian: toko 0%, konsinyasi 1%, online 0,5%. Hari utang barang dagang 20, hari utang lain-lain 20, hari akrual 5. Uang muka pelanggan toko (saldo akhir): 6.000.000 / 8.000.000 / 4.000.000. Uang muka pemasok (saldo akhir): 12.000.000 / 12.000.000 / 8.000.000. Pendapatan bunga 300.000 per bulan; pendapatan lain-lain Februari 1.000.000.

### Saldo pembuka 31 Des 2026
| Pos | Nilai |
|---|---|
| Kas | 300.000.000 |
| Piutang usaha (toko / konsinyasi / online) | 40.000.000 / 480.000.000 / 60.000.000 |
| Cadangan kerugian piutang | 0 / 4.800.000 / 300.000 |
| Persediaan atasan | 5.200 pcs × 101.000 = 525.200.000; penyisihan 12.000.000 |
| Persediaan bawahan | 3.500 pcs × 156.500 = 547.750.000; penyisihan 13.000.000 |
| Piutang klaim dan rabat prinsipal (vendor utama / maklon) | 30.000.000 / 8.000.000 |
| Uang muka vendor (vendor utama / maklon) | 50.000.000 / 20.000.000 |
| Uang muka pemasok; biaya dibayar di muka; aset pajak tangguhan | 10.000.000; 6.000.000; 10.000.000 |
| Aset tetap (harga − akumulasi) | 996.000.000 − 474.000.000 = 522.000.000 |
| Utang usaha; utang lain-lain; akrual | 900.000.000; 150.000.000; 9.000.000 |
| Uang muka pelanggan toko; provisi; utang PPN | 5.000.000; 5.000.000; 60.000.000 |
| Utang THR per kelompok (orang × dasar upah lama × 9 ÷ 12) | LANGSUNG 33.750.000; TIDAK_LANGSUNG 10.125.000; STAF_PABRIK 24.000.000; JUAL 50.625.000; UMUM 45.000.000 |
| Utang gaji per kelompok | LANGSUNG 12.000.000; TIDAK_LANGSUNG 2.200.000; STAF_PABRIK 5.000.000; JUAL 10.500.000; UMUM 8.000.000 |
| Utang BPJS per kelompok | LANGSUNG 1.500.000; TIDAK_LANGSUNG 450.000; STAF_PABRIK 1.000.000; JUAL 2.100.000; UMUM 1.500.000 |
| Liabilitas imbalan kerja; utang pembiayaan persediaan | 100.000.000; 480.000.000 |
| Pinjaman (kredit investasi / rekening koran) | 300.000.000 / 100.000.000 |
| Modal disetor; saldo laba (penyeimbang) | 200.000.000; 62.100.000 |
| Jumlah aset = liabilitas + ekuitas | 2.578.850.000 = 2.316.750.000 + 262.100.000 |
| Aset modal kerja pembuka; liabilitas modal kerja pembuka | 1.746.850.000; 1.916.750.000 |

## 3. Hitungan tangan Januari 2027 (2027-01, 31 hari, hari kerja 26, indeks inflasi 1,004, indeks upah 1,05)

### 3.1 Penjualan (K-10..K-14)
| Produk | Kanal | Volume jual = permintaan × alokasi tepat | Pendapatan kotor | Potongan (markdown + margin DS) | Promo dan rafaksi | Retur = (kotor − potongan − promo) × % | Pendapatan neto | Unit retur = volume × % |
|---|---|---|---|---|---|---|---|---|
| atasan | toko | 3.000 × 0,95 = **2.850,00** | × 200.000 = **570.000.000** | × 0,1 = **57.000.000,00** | (570.000.000 − 57.000.000,00) × 0,02 = 10.260.000,00 | × 0,01 = **5.027.400,00** | **497.712.600,00** | 28,5000 |
| atasan | konsinyasi | 2.000 × 1 = **2.000,00** | × 220.000 = **440.000.000** | × 0,3 = **132.000.000,00** | (440.000.000 − 132.000.000,00) × 0 = 0,00 | × 0 = **0,00** | **308.000.000,00** | 0,0000 |
| atasan | online | 1.500 × 1 = **1.500,00** | × 190.000 = **285.000.000** | × 0,12 = **34.200.000,00** | (285.000.000 − 34.200.000,00) × 0,03 = 7.524.000,00 | × 0,08 = **19.462.080,00** | **223.813.920,00** | 120,0000 |
| bawahan | toko | 2.000 × 1 = **2.000,00** | × 300.000 = **600.000.000** | × 0,08 = **48.000.000,00** | (600.000.000 − 48.000.000,00) × 0 = 0,00 | × 0 = **0,00** | **552.000.000,00** | 0,0000 |
| bawahan | konsinyasi | 1.500 × 0,9 = **1.350,00** | × 330.000 = **445.500.000** | × 0,3 = **133.650.000,00** | (445.500.000 − 133.650.000,00) × 0,02 = 6.237.000,00 | × 0 = **0,00** | **305.613.000,00** | 0,0000 |
| bawahan | online | 1.000 × 1 = **1.000,00** | × 280.000 = **280.000.000** | × 0,1 = **28.000.000,00** | (280.000.000 − 28.000.000,00) × 0,03 = 7.560.000,00 | × 0,06 = **14.666.400,00** | **229.773.600,00** | 60,0000 |

- Unit terjual per produk: atasan 2.850,00 + 2.000,00 + 1.500,00 = **6.350,00**; bawahan 2.000,00 + 1.350,00 + 1.000,00 = **4.350,00**.
- Unit terkirim per kanal: toko **4.850,00**; konsinyasi **3.350,00**; online **2.500,00**. Unit retur per produk: atasan **148,5000**; bawahan **60,0000**.
- Pendapatan neto per kanal: toko **1.049.712.600,00**; konsinyasi **613.613.000,00**; online **453.587.520,00**. **Pendapatan bersih (K-16) = 2.116.913.120,00**.

### 3.2 Biaya saluran, subsidi ongkos kirim, pengiriman (K-15, K-15a)
| Kanal | Titik antar | Trip menurut titik antar | Trip menurut muatan | Trip (terbesar) | Km | BBM | Perawatan | Biaya trip lain | Jasa angkut | Biaya pengiriman |
|---|---|---|---|---|---|---|---|---|---|---|
| toko | 4.850,00 ÷ 200 = 24,2500 | 24,2500 × 1 ÷ 4 = 6,0625 | 4.850,00 × 1 ÷ 600 = 8,0833 | **8,0833** | × 60 = 485,0000 | 485,0000 × 0,15 × 10.000 × 1,004 = 730.410,00 | 485,0000 × 800 × 1,004 = 389.552,00 | 8,0833 × 50.000 = 404.166,67 | 4.850,00 × 0 × 0 = 0,00 | **1.524.128,67** |
| konsinyasi | 3.350,00 ÷ 100 = 33,5000 | 33,5000 × 0,6 ÷ 5 = 4,0200 | 3.350,00 × 0,6 ÷ 800 = 2,5125 | **4,0200** | × 80 = 321,6000 | 321,6000 × 0,15 × 10.000 × 1,004 = 484.329,60 | 321,6000 × 1.000 × 1,004 = 322.886,40 | 4,0200 × 75.000 = 301.500,00 | 3.350,00 × 0,4 × 1.500 = 2.010.000,00 | **3.118.716,00** |
| online | 2.500,00 ÷ 2 = 1.250,0000 | 1.250,0000 × 0 ÷ 50 = 0,0000 | 2.500,00 × 0 ÷ 500 = 0,0000 | **0,0000** | × 0 = 0,0000 | 0,0000 × 0 × 10.000 × 1,004 = 0,00 | 0,0000 × 0 × 1,004 = 0,00 | 0,0000 × 0 = 0,00 | 2.500,00 × 1 × 9.000 = 22.500.000,00 | **22.500.000,00** |

- Biaya saluran: toko 1.049.712.600,00 × 0 = **0,00**; konsinyasi 613.613.000,00 × 0 = **0,00**; online 453.587.520,00 × 0,08 = **36.287.001,60**.
- Beban penjualan khusus (subsidi): toko 4.850,00 × 0 = **0,00**; konsinyasi 3.350,00 × 0 = **0,00**; online 2.500,00 × 5.000 = **12.500.000,00**.
- Beban penjualan engine = pengiriman 27.142.844,67 + saluran 36.287.001,60 + khusus 12.500.000,00 = **75.929.846,27**.

### 3.3 Rencana pembelian dan stok unit (K-24, K-25)
- **atasan**: stok awal 5.200,0000. Susut = × 0,004 = 20,8000; dihapus = × 0,01 = 52,0000. Retur 148,5000: layak × 0,7 = 103,9500, rusak 44,5500. Hari stok = 10 + 7 + (5 + 3) = 25; target = terjual bulan berikut 7.330,00 × 25 ÷ 31 = **5.911,2903**. Kebutuhan layak = 6.350,00 − 103,9500 + 52,0000 + 20,8000 + 5.911,2903 − 5.200,0000 = 7.030,1403. Selisih terima = 0,01 + 0,005 = 0,015; faktor terima 0,985. Unit dibeli = 7.030,1403 ÷ 0,985 = **7.137,1983**; layak masuk 7.030,1403; diklaim saat terima 107,0580. Stok akhir = 5.200,0000 + 7.030,1403 − 6.350,00 + 103,9500 − 20,8000 − 52,0000 = **5.911,2903**.
- **bawahan**: stok awal 3.500,0000. Susut = × 0,003 = 10,5000; dihapus = × 0,006 = 21,0000. Retur 60,0000: layak × 0,6 = 36,0000, rusak 24,0000. Hari stok = 14 + 7 + (4 + 2) = 27; target = terjual bulan berikut 4.840,00 × 27 ÷ 31 = **4.215,4839**. Kebutuhan layak = 4.350,00 − 36,0000 + 21,0000 + 10,5000 + 4.215,4839 − 3.500,0000 = 5.060,9839. Selisih terima = 0,005 + 0,005 = 0,01; faktor terima 0,99. Unit dibeli = 5.060,9839 ÷ 0,99 = **5.112,1049**; layak masuk 5.060,9839; diklaim saat terima 51,1210. Stok akhir = 3.500,0000 + 5.060,9839 − 4.350,00 + 36,0000 − 10,5000 − 21,0000 = **4.215,4839**.

### 3.4 Harga perolehan, pengurang prinsipal, rata-rata tertimbang (K-26..K-28b)
- **atasan**: harga perolehan = 100.000 + 1.500 + 400 = **101.900**; nilai pembelian = 7.137,1983 × 101.900 = **727.280.506,47**. Rabat = × (0,7 × 0,03 + 0,3 × 0,01 = 0,024) = **17.454.732,16**; klaim saat terima = 107,0580 × 101.900 = 10.909.207,60; kompensasi = 5.200,0000 × 0 = 0,00. Biaya rata-rata = (525.200.000,00 + 727.280.506,47 − 10.909.207,60 − 17.454.732,16 − 0,00) ÷ (5.200,0000 + 7.030,1403) = **100.090,148962**. Beban pokok barang = (6.350,00 − 148,5000) × rata-rata = **620.709.058,79**; rusak dari retur = 44,5500 × rata-rata = 4.459.016,14; susut = 2.081.875,10; penghapusan = 5.204.687,75. Saldo akhir = **591.661.928,95** (= stok akhir × rata-rata). Penyisihan = × 0,08 × 0,3 = **14.199.886,29** (bulan lalu 12.000.000,00). Insentif = 6.350,00 × 500 = 3.175.000,00; klaim barang rusak = 4.459.016,14 × 0,5 = 2.229.508,07.
- **bawahan**: harga perolehan = 155.000 + 2.000 + 400 = **157.400**; nilai pembelian = 5.112,1049 × 157.400 = **804.645.314,43**. Rabat = × (0,4 × 0,03 + 0,6 × 0,01 = 0,018) = **14.483.615,66**; klaim saat terima = 51,1210 × 157.400 = 8.046.453,14; kompensasi = 3.500,0000 × 0 = 0,00. Biaya rata-rata = (547.750.000,00 + 804.645.314,43 − 8.046.453,14 − 14.483.615,66 − 0,00) ÷ (3.500,0000 + 5.060,9839) = **155.340,234916**. Beban pokok barang = (4.350,00 − 60,0000) × rata-rata = **666.409.607,79**; rusak dari retur = 24,0000 × rata-rata = 3.728.165,64; susut = 1.631.072,47; penghapusan = 3.262.144,93. Saldo akhir = **654.834.254,80** (= stok akhir × rata-rata). Penyisihan = × 0,1 × 0,25 = **16.370.856,37** (bulan lalu 13.000.000,00). Insentif = 4.350,00 × 800 = 3.480.000,00; klaim barang rusak = 3.728.165,64 × 0,4 = 1.491.266,26.
- Beban penurunan nilai = 30.570.742,66 − 25.000.000,00 = **5.570.742,66**.

### 3.5 Klaim per prinsipal, piutang prinsipal, pembiayaan persediaan (K-28c, K-28d)
- **vendor utama**: pos dibagi menurut porsi = (10.909.207,60 + 2.229.508,07 + 3.175.000,00 + 0,00) × 0,7 + (8.046.453,14 + 1.491.266,26 + 3.480.000,00 + 0,00) × 0,4 = 16.626.688,73; rabat = (727.280.506,47 × 0,7 + 804.645.314,43 × 0,4) × 0,03 = 24.928.634,41; klaim terhitung = **41.555.323,13**; ditolak × 0,05 = 2.077.766,16; piutang = (41.555.323,13 − 2.077.766,16) × 30 ÷ 31 = **38.204.087,40** (bulan lalu 30.000.000,00); uang muka vendor 60.000.000 (bulan lalu 50.000.000).
- **maklon**: pos dibagi menurut porsi = (10.909.207,60 + 2.229.508,07 + 3.175.000,00 + 0,00) × 0,3 + (8.046.453,14 + 1.491.266,26 + 3.480.000,00 + 0,00) × 0,6 = 12.704.746,34; rabat = (727.280.506,47 × 0,3 + 804.645.314,43 × 0,6) × 0,01 = 7.009.713,41; klaim terhitung = **19.714.459,75**; ditolak × 0,1 = 1.971.445,97; piutang = (19.714.459,75 − 1.971.445,97) × 20 ÷ 31 = **11.447.105,66** (bulan lalu 8.000.000,00); uang muka vendor 20.000.000 (bulan lalu 20.000.000).
- Saldo pembiayaan = 591.661.928,95 × 0,5 + 654.834.254,80 × 0,4 = **557.764.666,39**; bunga = saldo bulan lalu 480.000.000,00 × 0,11 ÷ 12 = **4.400.000,00**.

### 3.6 Unit ditangani, jam, utilisasi, ruang (K-20..K-23, K-31)
| Produk | terima | simpan | ambil dan kemas | muat dan kirim | retur |
|---|---|---|---|---|---|
| atasan | 7.137,1983 | 7.211,4483 | 6.350,0000 | 5.715,0000 | 148,5000 |
| bawahan | 5.112,1049 | 5.142,1049 | 4.350,0000 | 3.915,0000 | 60,0000 |
| Jumlah | 12.249,3032 | 12.353,5532 | 10.700,0000 | 9.630,0000 | 208,5000 |

Unit ditangani = unit dibeli × bobot masuk + unit terjual × bobot keluar + unit retur × bobot retur.

| Aktivitas | Jam tersedia | Kapasitas unit | Jam orang tersedia | Jam alat | Jam orang | Rasio jam alat | Rasio unit | Rasio jam orang | Utilisasi (terbesar) |
|---|---|---|---|---|---|---|---|---|---|
| terima | 26 × 1 × 8 × 2 × 0,95 = **395,20** | × 60 = 23.712,00 | 1 × 2 × 1 × 8 × 26 = 416,00 | **132,7172** | 270,5466 | 0,335823 | 0,516587 | 0,650352 | **0,650352** |
| simpan | 26 × 1 × 8 × 1 × 1 = **208,00** | × 200 = 41.600,00 | 2 × 1 × 1 × 8 × 26 = 416,00 | **77,1941** | 133,8197 | 0,371125 | 0,296960 | 0,321682 | **0,371125** |
| ambil dan kemas | 26 × 1 × 8 × 3 × 0,9 = **561,60** | × 25 = 14.040,00 | 2 × 3 × 1 × 8 × 26 = 1.248,00 | **235,7500** | 578,5000 | 0,419783 | 0,762108 | 0,463542 | **0,762108** |
| muat dan kirim | 26 × 1 × 8 × 2 × 0,95 = **395,20** | × 40 = 15.808,00 | 2 × 2 × 1 × 8 × 26 = 832,00 | **84,8700** | 164,0250 | 0,214752 | 0,609185 | 0,197145 | **0,609185** |
| retur | 26 × 1 × 8 × 1 × 1 = **208,00** | × 5 = 1.040,00 | 1 × 1 × 1 × 8 × 26 = 208,00 | **0,0000** | 44,7000 | 0,000000 | 0,200481 | 0,214904 | **0,214904** |

| Produk | Jam alat (semua aktivitas) | Jam orang (semua aktivitas) | Ruang terpakai = stok akhir × ruang per unit |
|---|---|---|---|
| atasan | 280,1492 | 647,7834 | 5.911,2903 × 0,02 = 118,2258 |
| bawahan | 250,3821 | 543,8079 | 4.215,4839 × 0,03 = 126,4645 |
| Jumlah | 530,5313 | 1.191,5913 | 244,6903 |

Utilisasi penentu aktivitas = **0,762108**; utilisasi ruang = 244,6903 ÷ 260 = **0,941117**; utilisasi acuan = 0,941117; faktor serap = min(1; 0,941117 ÷ 0,85) = **1,000000**.

### 3.7 SDM per kelompok (K-50..K-58)
| Kelompok | Orang | Dasar upah | Gaji = orang × dasar × (1 + lembur) | Harian dan borongan | THR (÷ 12) | Bonus (÷ 12) | Kes | JHT | JKK | JKM | JP | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 10 | (4.000.000 + 500.000) × 1,05 = 4.725.000 | × 1,1 = 51.975.000,00 | 15.637.010,51 | 3.937.500,00 | 3.937.500,00 | 1.890.000,00 | 1.748.250,00 | 113.400,00 | 141.750,00 | 945.000,00 | **80.325.410,51** | 10.905.162,99 | 1.560.774,19 | 37.687.500,00 | 3.937.500,00 |
| TIDAK_LANGSUNG | 3 | (4.200.000 + 300.000) × 1,05 = 4.725.000 | × 1,05 = 14.883.750,00 | 0,00 | 1.181.250,00 | 1.181.250,00 | 567.000,00 | 524.475,00 | 34.020,00 | 42.525,00 | 283.500,00 | **18.697.770,00** | 2.400.604,84 | 468.232,26 | 11.306.250,00 | 1.181.250,00 |
| STAF_PABRIK | 4 | (7.000.000 + 1.000.000) × 1,05 = 8.400.000 | × 1 = 33.600.000,00 | 0,00 | 2.800.000,00 | 2.800.000,00 | 1.344.000,00 | 1.243.200,00 | 80.640,00 | 100.800,00 | 672.000,00 | **42.640.640,00** | 5.419.354,84 | 1.109.883,87 | 26.800.000,00 | 2.800.000,00 |
| JUAL | 13,5 | (4.500.000 + 500.000) × 1,05 = 5.250.000 | × 1 = 70.875.000,00 | 0,00 | 5.906.250,00 | 5.906.250,00 | 2.835.000,00 | 2.622.375,00 | 170.100,00 | 212.625,00 | 1.417.500,00 | **89.945.100,00** | 11.431.451,61 | 2.341.161,29 | 56.531.250,00 | 5.906.250,00 |
| UMUM | 6 | (8.000.000 + 2.000.000) × 1,05 = 10.500.000 | × 1 = 63.000.000,00 | 0,00 | 5.250.000,00 | 5.250.000,00 | 2.520.000,00 | 2.331.000,00 | 151.200,00 | 189.000,00 | 1.200.000,00 | **79.891.200,00** | 10.161.290,32 | 2.061.677,42 | 50.250.000,00 | 5.250.000,00 |

- Upah harian (aktivitas JAM) = (578,5000 + 44,7000) × 18.000 × 1,05 = 11.778.480,00; borongan (aktivitas BORONG) = 12.249,3032 × 300 × 1,05 = 3.858.530,51; jumlah (K-52) = **15.637.010,51**.
- Utang gaji = (gaji + harian dan borongan) × 5 ÷ 31; utang BPJS = iuran × 10 ÷ 31. THR dibayar bulan ini: 0,00; bonus dibayar: 0,00.

### 3.8 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Tujuan | Harga awal | Belanja modal | Dipindah dari AdP | Penyusutan | Harga dilepas | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| rak dan alat angkut gudang | PABRIK | 720.000.000 | 0 | 0 | 6.000.000,00 | 0 | 0,00 | 720.000.000 | 366.000.000,00 | 0 |
| perlengkapan toko baru | PABRIK | 0 | 100.000.000 | 0 | 0,00 | 0 | 0,00 | 0 | 0,00 | 100.000.000 |
| kendaraan operasional lama | JUAL | 240.000.000 | 0 | 0 | 2.000.000,00 | 0 | 0,00 | 240.000.000 | 98.000.000,00 | 0 |
| peralatan kantor | UMUM | 36.000.000 | 0 | 0 | 1.000.000,00 | 0 | 0,00 | 36.000.000 | 19.000.000,00 | 0 |

- Sewa: liabilitas awal 0,00; penambahan (nilai kini anuitas di muka) 0,00; bunga 0,00; bayar 0; liabilitas akhir **0,00**; porsi pokok 0,00; penyusutan hak guna 0,00; aset hak guna akhir **0,00**.
- Biaya dibayar di muka: 6.000.000,00 + 12.000.000 − amortisasi 1.500.000,00 = **16.500.000,00**.
- Penyusutan per tujuan: PABRIK 6.000.000,00; JUAL 2.000.000,00; UMUM 1.000.000,00; **total 9.000.000,00**.

### 3.9 Pool, tarif pool, faktor serap, alokasi, upah layan (K-29..K-34)
| Pool | Bagian dasar | Bagian mengikuti kegiatan | Variabel | Tetap | Tetap terserap (× faktor serap) | Menganggur | Basis | Alokasi atasan | Alokasi bawahan |
|---|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 18.697.770,00 | 0 | × 0,2 = 3.739.554,00 | 14.958.216,00 | 14.958.216,00 | 0,00 | jam orang | 10.164.647,58 | 8.533.122,42 |
| staf gudang dan toko | 42.640.640,00 | 0 | × 0 = 0,00 | 42.640.640,00 | 42.640.640,00 | 0,00 | jam orang | 23.180.682,95 | 19.459.957,05 |
| penyusutan | 6.000.000,00 | 0 | × 0 = 0,00 | 6.000.000,00 | 6.000.000,00 | 0,00 | jam alat | 3.168.324,42 | 2.831.675,58 |
| listrik | 12.000.000 × 1,004 = 12.048.000,00 | 15.000 × 530,5313 × 1,004 = **7.989.801,72** | × 0,6 = 7.228.800,00 | 4.819.200,00 | 4.819.200,00 | 0,00 | jam alat | 6.361.995,44 | 5.686.004,56 |
| air dan utilitas | 3.000.000 × 1,004 = 3.012.000,00 | 0 | × 0,5 = 1.506.000,00 | 1.506.000,00 | 1.506.000,00 | 0,00 | jam alat | 1.590.498,86 | 1.421.501,14 |
| pemeliharaan alat | 5.000.000 × 1,004 = 5.020.000,00 | 6.000 × 530,5313 × 1,004 = **3.195.920,69** | × 0,4 = 2.008.000,00 | 3.012.000,00 | 3.012.000,00 | 0,00 | jam alat | 2.650.831,43 | 2.369.168,57 |
| pemeliharaan bangunan | 4.000.000 × 1,004 = 4.016.000,00 | 0 | × 0 = 0,00 | 4.016.000,00 | 4.016.000,00 | 0,00 | luas | 2.342.666,67 | 1.673.333,33 |
| keamanan dan kebersihan | 6.000.000 × 1,004 = 6.024.000,00 | 0 | × 0 = 0,00 | 6.024.000,00 | 6.024.000,00 | 0,00 | luas | 3.514.000,00 | 2.510.000,00 |
| mutu dan opname | 3.000.000 × 1,004 = 3.012.000,00 | 0 | × 0 = 0,00 | 3.012.000,00 | 3.012.000,00 | 0,00 | unit terjual | 1.787.495,33 | 1.224.504,67 |
| asuransi persediaan | 2.500.000 × 1,004 = 2.510.000,00 | 0 | × 0 = 0,00 | 2.510.000,00 | 2.510.000,00 | 0,00 | luas | 1.464.166,67 | 1.045.833,33 |

- **Beban kapasitas menganggur = 0,00**. Bagian mengikuti kegiatan total 11.185.722,41, dibagi menurut jam alat: atasan 5.906.666,25; bawahan 5.279.056,16.
- **atasan**: biaya gudang = alokasi 56.225.309,34 + mengikuti kegiatan 5.906.666,25 = **62.131.975,59**; upah layan langsung = 80.325.410,51 × 647,7834 ÷ 1.191,5913 = **43.667.212,16**; biaya gudang dan layan = **105.799.187,75**.
- **bawahan**: biaya gudang = alokasi 46.755.100,66 + mengikuti kegiatan 5.279.056,16 = **52.034.156,82**; upah layan langsung = 80.325.410,51 × 543,8079 ÷ 1.191,5913 = **36.658.198,35**; biaya gudang dan layan = **88.692.355,18**.

### 3.10 Laba rugi (K-37, K-44, K-45, K-100, K-83..K-87)
- **Beban pokok penjualan** = barang 1.287.118.666,58 + gudang dan layan 194.491.542,92 + menganggur 0,00 + rusak dari retur 8.187.181,77 + susut 3.712.947,57 + penghapusan 8.466.832,68 + penurunan nilai 5.570.742,66 + klaim ditolak 4.049.212,13 − insentif 6.655.000,00 − klaim barang rusak 3.720.774,32 = **1.501.221.352,00**. Laba kotor = **615.691.768,00**.
- Piutang usaha per kanal = neto × (1 + porsi kena PPN × 0,11) × hari ÷ 31: toko 1.049.712.600,00 × 1,11 × 2 ÷ 31 = 75.172.966,84; konsinyasi 613.613.000,00 × 1,11 × 30 ÷ 31 = 659.139.125,81; online 453.587.520,00 × 1,099 × 7 ÷ 31 = 112.562.864,24. Cadangan: toko 0,00; konsinyasi 6.591.391,26; online 562.814,32. Beban kerugian piutang = 7.154.205,58 − 5.100.000,00 = 2.054.205,58.
- **Beban penjualan** = promosi 25.000.000 × 1,004 = 25.100.000,00 + listing 5.000.000,00 + SDM JUAL 89.945.100,00 + penyusutan JUAL 2.000.000,00 + kerugian piutang 2.054.205,58 + beban penjualan engine 75.929.846,27 = **200.029.151,85**.
- **Beban umum** = beban umum tunai 29.500.000 × 1,004 = 29.618.000,00 + SDM UMUM 79.891.200,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 4.000.000 + amortisasi dibayar di muka 1.500.000,00 = **116.009.200,00**.
- Lain-lain = laba pelepasan 0,00 + lain-lain 0 − beban provisi 2.000.000 = **-2.000.000,00**. **Laba usaha = 297.653.416,16**; EBITDA = + penyusutan 9.000.000,00 = **306.653.416,16**.
- Beban keuangan = bunga kredit investasi 300.000.000,00 × 0,12 ÷ 12 = 3.000.000,00 + bunga rekening koran 100.000.000,00 × 0,15 ÷ 12 = 1.250.000,00 + bunga sewa 0,00 + bunga pembiayaan persediaan 4.400.000,00 − pendapatan bunga 300.000 = **8.350.000,00**. **Laba sebelum pajak = 289.303.416,16**.
- PPh: penghasilan kena pajak kumulatif = 291.303.416,16 (laba sebelum pajak kumulatif + koreksi 2.000.000 per bulan); PPh tahun berjalan × 0,22 = **64.086.751,55**; beban pajak kini bulan ini = **64.086.751,55**. Beban pajak tangguhan = 10.000.000 − 10.000.000 = **0**. **Laba bersih = 225.216.664,60**. OCI pengukuran kembali = **0**; laba komprehensif = **225.216.664,60**.

### 3.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran = (1.049.712.600,00 × 1 + 613.613.000,00 × 1 + 453.587.520,00 × 0,9) × 0,11 = **227.870.980,48**.
- Pembelian barang dagang bruto = **1.531.925.820,90**. Pool gudang tunai (pool 4–10, dasar + bertarif) = 46.827.722,41. Dasar pembelian non-bahan = beban umum tunai 29.618.000,00 + pool gudang tunai 46.827.722,41 + promosi 25.100.000,00 + listing 5.000.000,00 + beban penjualan engine 75.929.846,27 = **182.475.568,68**. Belanja modal 100.000.000.
- PPN masukan = (1.531.925.820,90 + 182.475.568,68 + 100.000.000) × 0,11 × 0,9 = **179.625.737,57**. Setoran = saldo kurang bayar bulan lalu = **60.000.000,00**. Saldo PPN = 60.000.000,00 + 227.870.980,48 − 179.625.737,57 − 60.000.000,00 = **48.245.242,91**.
- Utang PPh = 0,00 + 64.086.751,55 − 20.000.000 = **44.086.751,55**.

### 3.12 Modal kerja (K-90..K-96)
- Utang usaha = 1.531.925.820,90 × 1,099 × 20 ÷ 31 = **1.086.184.823,98**. Utang lain-lain = 182.475.568,68 × 1,099 × 20 ÷ 31 = **129.381.064,50**. Akrual = (29.618.000,00 + 46.827.722,41) × 5 ÷ 31 = **12.329.955,23**.
- Liabilitas imbalan kerja = 100.000.000 + 4.000.000 − 0 + 0 = **104.000.000**. Provisi = 5.000.000 + 2.000.000 − 0 = **7.000.000**.
- Persediaan neraca = saldo 1.246.496.183,75 − penyisihan 30.570.742,66 = **1.215.925.441,08**.
- **Aset modal kerja** = piutang 846.874.956,88 − cadangan 7.154.205,58 + persediaan 1.215.925.441,08 + piutang prinsipal 49.651.193,06 + uang muka vendor 80.000.000 + uang muka pemasok 12.000.000 + biaya dibayar di muka 16.500.000,00 + PPN lebih bayar 0,00 + PPh lebih bayar 0,00 = **2.213.797.385,44**.
- **Liabilitas modal kerja** = utang usaha 1.086.184.823,98 + utang lain-lain 129.381.064,50 + uang muka pelanggan 6.000.000 + akrual 12.329.955,23 + utang THR 182.575.000,00 + utang gaji 40.317.864,60 + utang BPJS 7.541.729,03 + utang bonus 19.075.000,00 + imbalan kerja 104.000.000 + utang PPh 44.086.751,55 + utang PPN 48.245.242,91 + provisi 7.000.000 + pembiayaan persediaan 557.764.666,39 = **2.244.502.098,20**.

### 3.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 225.216.664,60 + penyusutan 9.000.000,00 + beban pajak tangguhan 0 − laba pelepasan 0,00 − kenaikan aset modal kerja (2.213.797.385,44 − 1.746.850.000,00) + kenaikan liabilitas modal kerja (2.244.502.098,20 − 1.916.750.000,00) − pengukuran kembali imbalan kerja 0 = **95.021.377,36**.
- **Investasi** = hasil pelepasan 0 − belanja modal 100.000.000 = **-100.000.000,00**. **Pendanaan sebelum rekening koran** = − angsuran 10.000.000 − pokok sewa 0,00 − dividen 0 = **-10.000.000,00**.
- Kas sebelum rekening koran = 300.000.000,00 + 95.021.377,36 + -100.000.000,00 + -10.000.000,00 = 285.021.377,36; kas minimum 300.000.000; saldo rekening koran bulan lalu 100.000.000,00, sisa plafon 400.000.000,00. Rekening koran ditarik **14.978.622,64**; saldo akhir 114.978.622,64. **Pendanaan = 4.978.622,64**; arus kas bersih = **0,00**; **kas akhir = 300.000.000,00**.
- Uji silang metode langsung: kas awal 300.000.000,00 + penerimaan 2.217.521.810,32 − pengeluaran 2.217.521.810,32 = 300.000.000,00 (selisih terhadap kas akhir: 0,00).

### 3.14 Neraca (K-102)
- **Jumlah aset** = kas 300.000.000,00 + aset modal kerja 2.213.797.385,44 + aset tetap (996.000.000 − 483.000.000,00) + AdP 100.000.000 + hak guna 0,00 + aset pajak tangguhan 10.000.000 = **3.136.797.385,44**.
- **Jumlah liabilitas** = liabilitas modal kerja 2.244.502.098,20 + kredit investasi 290.000.000 + rekening koran 114.978.622,64 + liabilitas sewa 0,00 = **2.649.480.720,84**.
- **Ekuitas** = modal 200.000.000 + saldo laba (62.100.000,00 + 225.216.664,60 − 0 = 287.316.664,60) + akumulasi OCI 0 = **487.316.664,60**. Aset − liabilitas − ekuitas = 0,00.

## 4. Hitungan tangan Februari 2027 (2027-02, 28 hari, hari kerja 24, indeks inflasi 1,010024, indeks upah 1,05)

### 4.1 Penjualan (K-10..K-14)
| Produk | Kanal | Volume jual = permintaan × alokasi tepat | Pendapatan kotor | Potongan (markdown + margin DS) | Promo dan rafaksi | Retur = (kotor − potongan − promo) × % | Pendapatan neto | Unit retur = volume × % |
|---|---|---|---|---|---|---|---|---|
| atasan | toko | 3.400 × 0,95 = **3.230,00** | × 200.000 = **646.000.000** | × 0,1 = **64.600.000,00** | (646.000.000 − 64.600.000,00) × 0,02 = 11.628.000,00 | × 0,01 = **5.697.720,00** | **564.074.280,00** | 32,3000 |
| atasan | konsinyasi | 2.300 × 1 = **2.300,00** | × 220.000 = **506.000.000** | × 0,3 = **151.800.000,00** | (506.000.000 − 151.800.000,00) × 0 = 0,00 | × 0 = **0,00** | **354.200.000,00** | 0,0000 |
| atasan | online | 1.800 × 1 = **1.800,00** | × 190.000 = **342.000.000** | × 0,12 = **41.040.000,00** | (342.000.000 − 41.040.000,00) × 0,03 = 9.028.800,00 | × 0,08 = **23.354.496,00** | **268.576.704,00** | 144,0000 |
| bawahan | toko | 2.200 × 1 = **2.200,00** | × 300.000 = **660.000.000** | × 0,08 = **52.800.000,00** | (660.000.000 − 52.800.000,00) × 0 = 0,00 | × 0 = **0,00** | **607.200.000,00** | 0,0000 |
| bawahan | konsinyasi | 1.600 × 0,9 = **1.440,00** | × 330.000 = **475.200.000** | × 0,3 = **142.560.000,00** | (475.200.000 − 142.560.000,00) × 0,02 = 6.652.800,00 | × 0 = **0,00** | **325.987.200,00** | 0,0000 |
| bawahan | online | 1.200 × 1 = **1.200,00** | × 280.000 = **336.000.000** | × 0,1 = **33.600.000,00** | (336.000.000 − 33.600.000,00) × 0,03 = 9.072.000,00 | × 0,06 = **17.599.680,00** | **275.728.320,00** | 72,0000 |

- Unit terjual per produk: atasan 3.230,00 + 2.300,00 + 1.800,00 = **7.330,00**; bawahan 2.200,00 + 1.440,00 + 1.200,00 = **4.840,00**.
- Unit terkirim per kanal: toko **5.430,00**; konsinyasi **3.740,00**; online **3.000,00**. Unit retur per produk: atasan **176,3000**; bawahan **72,0000**.
- Pendapatan neto per kanal: toko **1.171.274.280,00**; konsinyasi **680.187.200,00**; online **544.305.024,00**. **Pendapatan bersih (K-16) = 2.395.766.504,00**.

### 4.2 Biaya saluran, subsidi ongkos kirim, pengiriman (K-15, K-15a)
| Kanal | Titik antar | Trip menurut titik antar | Trip menurut muatan | Trip (terbesar) | Km | BBM | Perawatan | Biaya trip lain | Jasa angkut | Biaya pengiriman |
|---|---|---|---|---|---|---|---|---|---|---|
| toko | 5.430,00 ÷ 200 = 27,1500 | 27,1500 × 1 ÷ 4 = 6,7875 | 5.430,00 × 1 ÷ 600 = 9,0500 | **9,0500** | × 60 = 543,0000 | 543,0000 × 0,15 × 10.000 × 1,010024 = 822.664,55 | 543,0000 × 800 × 1,010024 = 438.754,43 | 9,0500 × 50.000 = 452.500,00 | 5.430,00 × 0 × 0 = 0,00 | **1.713.918,97** |
| konsinyasi | 3.740,00 ÷ 100 = 37,4000 | 37,4000 × 0,6 ÷ 5 = 4,4880 | 3.740,00 × 0,6 ÷ 800 = 2,8050 | **4,4880** | × 80 = 359,0400 | 359,0400 × 0,15 × 10.000 × 1,010024 = 543.958,53 | 359,0400 × 1.000 × 1,010024 = 362.639,02 | 4,4880 × 75.000 = 336.600,00 | 3.740,00 × 0,4 × 1.500 = 2.244.000,00 | **3.487.197,54** |
| online | 3.000,00 ÷ 2 = 1.500,0000 | 1.500,0000 × 0 ÷ 50 = 0,0000 | 3.000,00 × 0 ÷ 500 = 0,0000 | **0,0000** | × 0 = 0,0000 | 0,0000 × 0 × 10.000 × 1,010024 = 0,00 | 0,0000 × 0 × 1,010024 = 0,00 | 0,0000 × 0 = 0,00 | 3.000,00 × 1 × 9.000 = 27.000.000,00 | **27.000.000,00** |

- Biaya saluran: toko 1.171.274.280,00 × 0 = **0,00**; konsinyasi 680.187.200,00 × 0 = **0,00**; online 544.305.024,00 × 0,08 = **43.544.401,92**.
- Beban penjualan khusus (subsidi): toko 5.430,00 × 0 = **0,00**; konsinyasi 3.740,00 × 0 = **0,00**; online 3.000,00 × 5.000 = **15.000.000,00**.
- Beban penjualan engine = pengiriman 32.201.116,52 + saluran 43.544.401,92 + khusus 15.000.000,00 = **90.745.518,44**.

### 4.3 Rencana pembelian dan stok unit (K-24, K-25)
- **atasan**: stok awal 5.911,2903. Susut = × 0,004 = 23,6452; dihapus = × 0,01 = 59,1129. Retur 176,3000: layak × 0,7 = 123,4100, rusak 52,8900. Hari stok = 10 + 7 + (5 + 3) = 25; target = terjual bulan berikut 5.960,00 × 25 ÷ 28 = **5.321,4286**. Kebutuhan layak = 7.330,00 − 123,4100 + 59,1129 + 23,6452 + 5.321,4286 − 5.911,2903 = 6.699,4863. Selisih terima = 0,01 + 0,005 = 0,015; faktor terima 0,985. Unit dibeli = 6.699,4863 ÷ 0,985 = **6.801,5089**; layak masuk 6.699,4863; diklaim saat terima 102,0226. Stok akhir = 5.911,2903 + 6.699,4863 − 7.330,00 + 123,4100 − 23,6452 − 59,1129 = **5.321,4286**.
- **bawahan**: stok awal 4.215,4839. Susut = × 0,003 = 12,6465; dihapus = × 0,006 = 25,2929. Retur 72,0000: layak × 0,6 = 43,2000, rusak 28,8000. Hari stok = 14 + 7 + (4 + 2) = 27; target = terjual bulan berikut 3.870,00 × 27 ÷ 28 = **3.731,7857**. Kebutuhan layak = 4.840,00 − 43,2000 + 25,2929 + 12,6465 + 3.731,7857 − 4.215,4839 = 4.351,0412. Selisih terima = 0,005 + 0,005 = 0,01; faktor terima 0,99. Unit dibeli = 4.351,0412 ÷ 0,99 = **4.394,9911**; layak masuk 4.351,0412; diklaim saat terima 43,9499. Stok akhir = 4.215,4839 + 4.351,0412 − 4.840,00 + 43,2000 − 12,6465 − 25,2929 = **3.731,7857**.

### 4.4 Harga perolehan, pengurang prinsipal, rata-rata tertimbang (K-26..K-28b)
- **atasan**: harga perolehan = 100.000 + 1.500 + 400 = **101.900**; nilai pembelian = 6.801,5089 × 101.900 = **693.073.761,76**. Rabat = × (0,7 × 0,03 + 0,3 × 0,01 = 0,024) = **16.633.770,28**; klaim saat terima = 102,0226 × 101.900 = 10.396.106,43; kompensasi = 5.911,2903 × 1.000 = 5.911.290,32. Biaya rata-rata = (591.661.928,95 + 693.073.761,76 − 10.396.106,43 − 16.633.770,28 − 5.911.290,32) ÷ (5.911,2903 + 6.699,4863) = **99.263,872465**. Beban pokok barang = (7.330,00 − 176,3000) × rata-rata = **710.103.964,45**; rusak dari retur = 52,8900 × rata-rata = 5.250.066,21; susut = 2.347.110,27; penghapusan = 5.867.775,69. Saldo akhir = **528.225.607,05** (= stok akhir × rata-rata). Penyisihan = × 0,08 × 0,3 = **12.677.414,57** (bulan lalu 14.199.886,29). Insentif = 7.330,00 × 500 = 3.665.000,00; klaim barang rusak = 5.250.066,21 × 0,5 = 2.625.033,11.
- **bawahan**: harga perolehan = 155.000 + 2.000 + 400 = **157.400**; nilai pembelian = 4.394,9911 × 157.400 = **691.771.600,60**. Rabat = × (0,4 × 0,03 + 0,6 × 0,01 = 0,018) = **12.451.888,81**; klaim saat terima = 43,9499 × 157.400 = 6.917.716,01; kompensasi = 4.215,4839 × 0 = 0,00. Biaya rata-rata = (654.834.254,80 + 691.771.600,60 − 6.917.716,01 − 12.451.888,81 − 0,00) ÷ (4.215,4839 + 4.351,0412) = **154.932,862493**. Beban pokok barang = (4.840,00 − 72,0000) × rata-rata = **738.719.888,37**; rusak dari retur = 28,8000 × rata-rata = 4.462.066,44; susut = 1.959.350,95; penghapusan = 3.918.701,90. Saldo akhir = **578.176.242,93** (= stok akhir × rata-rata). Penyisihan = × 0,1 × 0,25 = **14.454.406,07** (bulan lalu 16.370.856,37). Insentif = 4.840,00 × 800 = 3.872.000,00; klaim barang rusak = 4.462.066,44 × 0,4 = 1.784.826,58.
- Beban penurunan nilai = 27.131.820,64 − 30.570.742,66 = **-3.438.922,02**.

### 4.5 Klaim per prinsipal, piutang prinsipal, pembiayaan persediaan (K-28c, K-28d)
- **vendor utama**: pos dibagi menurut porsi = (10.396.106,43 + 2.625.033,11 + 3.665.000,00 + 5.911.290,32) × 0,7 + (6.917.716,01 + 1.784.826,58 + 3.872.000,00 + 0,00) × 0,4 = 20.848.017,93; rabat = (693.073.761,76 × 0,7 + 691.771.600,60 × 0,4) × 0,03 = 22.855.808,20; klaim terhitung = **43.703.826,14**; ditolak × 0,05 = 2.185.191,31; piutang = (43.703.826,14 − 2.185.191,31) × 30 ÷ 28 = **44.484.251,60** (bulan lalu 38.204.087,40); uang muka vendor 80.000.000 (bulan lalu 60.000.000).
- **maklon**: pos dibagi menurut porsi = (10.396.106,43 + 2.625.033,11 + 3.665.000,00 + 5.911.290,32) × 0,3 + (6.917.716,01 + 1.784.826,58 + 3.872.000,00 + 0,00) × 0,6 = 14.323.954,51; rabat = (693.073.761,76 × 0,3 + 691.771.600,60 × 0,6) × 0,01 = 6.229.850,89; klaim terhitung = **20.553.805,39**; ditolak × 0,1 = 2.055.380,54; piutang = (20.553.805,39 − 2.055.380,54) × 20 ÷ 28 = **13.213.160,61** (bulan lalu 11.447.105,66); uang muka vendor 20.000.000 (bulan lalu 20.000.000).
- Saldo pembiayaan = 528.225.607,05 × 0,5 + 578.176.242,93 × 0,4 = **495.383.300,69**; bunga = saldo bulan lalu 557.764.666,39 × 0,11 ÷ 12 = **5.112.842,78**.

### 4.6 Unit ditangani, jam, utilisasi, ruang (K-20..K-23, K-31)
| Produk | terima | simpan | ambil dan kemas | muat dan kirim | retur |
|---|---|---|---|---|---|
| atasan | 6.801,5089 | 6.889,6589 | 7.330,0000 | 6.597,0000 | 176,3000 |
| bawahan | 4.394,9911 | 4.430,9911 | 4.840,0000 | 4.356,0000 | 72,0000 |
| Jumlah | 11.196,5001 | 11.320,6501 | 12.170,0000 | 10.953,0000 | 248,3000 |

Unit ditangani = unit dibeli × bobot masuk + unit terjual × bobot keluar + unit retur × bobot retur.

| Aktivitas | Jam tersedia | Kapasitas unit | Jam orang tersedia | Jam alat | Jam orang | Rasio jam alat | Rasio unit | Rasio jam orang | Utilisasi (terbesar) |
|---|---|---|---|---|---|---|---|---|---|
| terima | 24 × 1 × 8 × 2 × 0,95 = **364,80** | × 60 = 21.888,00 | 1 × 2 × 1 × 8 × 24 = 384,00 | **120,7550** | 245,9050 | 0,331017 | 0,511536 | 0,640377 | **0,640377** |
| simpan | 24 × 1 × 8 × 1 × 1 = **192,00** | × 200 = 38.400,00 | 2 × 1 × 1 × 8 × 24 = 384,00 | **69,8962** | 122,0685 | 0,364043 | 0,294809 | 0,317887 | **0,364043** |
| ambil dan kemas | 24 × 1 × 8 × 3 × 0,9 = **518,40** | × 25 = 12.960,00 | 2 × 3 × 1 × 8 × 24 = 1.152,00 | **267,6000** | 656,9000 | 0,516204 | 0,939043 | 0,570226 | **0,939043** |
| muat dan kirim | 24 × 1 × 8 × 2 × 0,95 = **364,80** | × 40 = 14.592,00 | 2 × 2 × 1 × 8 × 24 = 768,00 | **96,3360** | 186,0750 | 0,264079 | 0,750617 | 0,242285 | **0,750617** |
| retur | 24 × 1 × 8 × 1 × 1 = **192,00** | × 5 = 960,00 | 1 × 1 × 1 × 8 × 24 = 192,00 | **0,0000** | 53,2600 | 0,000000 | 0,258646 | 0,277396 | **0,277396** |

| Produk | Jam alat (semua aktivitas) | Jam orang (semua aktivitas) | Ruang terpakai = stok akhir × ruang per unit |
|---|---|---|---|
| atasan | 301,8394 | 705,6418 | 5.321,4286 × 0,02 = 106,4286 |
| bawahan | 252,7478 | 558,5667 | 3.731,7857 × 0,03 = 111,9536 |
| Jumlah | 554,5872 | 1.264,2084 | 218,3821 |

Utilisasi penentu aktivitas = **0,939043**; utilisasi ruang = 218,3821 ÷ 260 = **0,839931**; utilisasi acuan = 0,939043; faktor serap = min(1; 0,939043 ÷ 0,85) = **1,000000**.

### 4.7 SDM per kelompok (K-50..K-58)
| Kelompok | Orang | Dasar upah | Gaji = orang × dasar × (1 + lembur) | Harian dan borongan | THR (÷ 12) | Bonus (÷ 12) | Kes | JHT | JKK | JKM | JP | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 10 | (4.000.000 + 500.000) × 1,05 = 4.725.000 | × 1,1 = 51.975.000,00 | 16.948.921,52 | 3.937.500,00 | 3.937.500,00 | 1.890.000,00 | 1.748.250,00 | 113.400,00 | 141.750,00 | 945.000,00 | **81.637.321,52** | 12.307.843,13 | 1.728.000,00 | 41.625.000,00 | 7.875.000,00 |
| TIDAK_LANGSUNG | 3 | (4.200.000 + 300.000) × 1,05 = 4.725.000 | × 1,05 = 14.883.750,00 | 0,00 | 1.181.250,00 | 1.181.250,00 | 567.000,00 | 524.475,00 | 34.020,00 | 42.525,00 | 283.500,00 | **18.697.770,00** | 2.657.812,50 | 518.400,00 | 12.487.500,00 | 2.362.500,00 |
| STAF_PABRIK | 4 | (7.000.000 + 1.000.000) × 1,05 = 8.400.000 | × 1 = 33.600.000,00 | 0,00 | 2.800.000,00 | 2.800.000,00 | 1.344.000,00 | 1.243.200,00 | 80.640,00 | 100.800,00 | 672.000,00 | **42.640.640,00** | 6.000.000,00 | 1.228.800,00 | 29.600.000,00 | 5.600.000,00 |
| JUAL | 13,5 | (4.500.000 + 500.000) × 1,05 = 5.250.000 | × 1 = 70.875.000,00 | 0,00 | 5.906.250,00 | 5.906.250,00 | 2.835.000,00 | 2.622.375,00 | 170.100,00 | 212.625,00 | 1.417.500,00 | **89.945.100,00** | 12.656.250,00 | 2.592.000,00 | 62.437.500,00 | 11.812.500,00 |
| UMUM | 6 | (8.000.000 + 2.000.000) × 1,05 = 10.500.000 | × 1 = 63.000.000,00 | 0,00 | 5.250.000,00 | 5.250.000,00 | 2.520.000,00 | 2.331.000,00 | 151.200,00 | 189.000,00 | 1.200.000,00 | **79.891.200,00** | 11.250.000,00 | 2.282.571,43 | 55.500.000,00 | 10.500.000,00 |

- Upah harian (aktivitas JAM) = (656,9000 + 53,2600) × 18.000 × 1,05 = 13.422.024,00; borongan (aktivitas BORONG) = 11.196,5001 × 300 × 1,05 = 3.526.897,52; jumlah (K-52) = **16.948.921,52**.
- Utang gaji = (gaji + harian dan borongan) × 5 ÷ 28; utang BPJS = iuran × 10 ÷ 28. THR dibayar bulan ini: 0,00; bonus dibayar: 0,00.

### 4.8 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Tujuan | Harga awal | Belanja modal | Dipindah dari AdP | Penyusutan | Harga dilepas | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| rak dan alat angkut gudang | PABRIK | 720.000.000 | 0 | 0 | 6.000.000,00 | 0 | 0,00 | 720.000.000 | 372.000.000,00 | 0 |
| perlengkapan toko baru | PABRIK | 0 | 250.000.000 | 350.000.000 | 5.333.333,33 | 0 | 0,00 | 350.000.000 | 5.333.333,33 | 0 |
| kendaraan operasional lama | JUAL | 240.000.000 | 0 | 0 | 2.000.000,00 | 0 | 0,00 | 240.000.000 | 100.000.000,00 | 0 |
| peralatan kantor | UMUM | 36.000.000 | 0 | 0 | 1.000.000,00 | 0 | 0,00 | 36.000.000 | 20.000.000,00 | 0 |

- Sewa: liabilitas awal 0,00; penambahan (nilai kini anuitas di muka) 257.469.853,56; bunga 0,00; bayar 12.000.000; liabilitas akhir **245.469.853,56**; porsi pokok 12.000.000,00; penyusutan hak guna 10.727.910,57; aset hak guna akhir **246.741.943,00**.
- Biaya dibayar di muka: 16.500.000,00 + 0 − amortisasi 1.500.000,00 = **15.000.000,00**.
- Penyusutan per tujuan: PABRIK 11.333.333,33; JUAL 12.727.910,57; UMUM 1.000.000,00; **total 25.061.243,90**.

### 4.9 Pool, tarif pool, faktor serap, alokasi, upah layan (K-29..K-34)
| Pool | Bagian dasar | Bagian mengikuti kegiatan | Variabel | Tetap | Tetap terserap (× faktor serap) | Menganggur | Basis | Alokasi atasan | Alokasi bawahan |
|---|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 18.697.770,00 | 0 | × 0,2 = 3.739.554,00 | 14.958.216,00 | 14.958.216,00 | 0,00 | jam orang | 10.436.512,74 | 8.261.257,26 |
| staf gudang dan toko | 42.640.640,00 | 0 | × 0 = 0,00 | 42.640.640,00 | 42.640.640,00 | 0,00 | jam orang | 23.800.676,91 | 18.839.963,09 |
| penyusutan | 11.333.333,33 | 0 | × 0 = 0,00 | 11.333.333,33 | 11.333.333,33 | 0,00 | jam alat | 6.168.274,92 | 5.165.058,42 |
| listrik | 12.000.000 × 1,010024 = 12.120.288,00 | 15.000 × 554,5872 × 1,010024 = **8.402.195,83** | × 0,6 = 7.272.172,80 | 4.848.115,20 | 4.848.115,20 | 0,00 | jam alat | 6.596.582,51 | 5.523.705,49 |
| air dan utilitas | 3.000.000 × 1,010024 = 3.030.072,00 | 0 | × 0,5 = 1.515.036,00 | 1.515.036,00 | 1.515.036,00 | 0,00 | jam alat | 1.649.145,63 | 1.380.926,37 |
| pemeliharaan alat | 5.000.000 × 1,010024 = 5.050.120,00 | 6.000 × 554,5872 × 1,010024 = **3.360.878,33** | × 0,4 = 2.020.048,00 | 3.030.072,00 | 3.030.072,00 | 0,00 | jam alat | 2.748.576,05 | 2.301.543,95 |
| pemeliharaan bangunan | 4.000.000 × 1,010024 = 4.040.096,00 | 0 | × 0 = 0,00 | 4.040.096,00 | 4.040.096,00 | 0,00 | luas | 2.356.722,67 | 1.683.373,33 |
| keamanan dan kebersihan | 6.000.000 × 1,010024 = 6.060.144,00 | 0 | × 0 = 0,00 | 6.060.144,00 | 6.060.144,00 | 0,00 | luas | 3.535.084,00 | 2.525.060,00 |
| mutu dan opname | 3.000.000 × 1,010024 = 3.030.072,00 | 0 | × 0 = 0,00 | 3.030.072,00 | 3.030.072,00 | 0,00 | unit terjual | 1.825.014,61 | 1.205.057,39 |
| asuransi persediaan | 2.500.000 × 1,010024 = 2.525.060,00 | 0 | × 0 = 0,00 | 2.525.060,00 | 2.525.060,00 | 0,00 | luas | 1.472.951,67 | 1.052.108,33 |

- **Beban kapasitas menganggur = 0,00**. Bagian mengikuti kegiatan total 11.763.074,16, dibagi menurut jam alat: atasan 6.402.165,47; bawahan 5.360.908,69.
- **atasan**: biaya gudang = alokasi 60.589.541,70 + mengikuti kegiatan 6.402.165,47 = **66.991.707,16**; upah layan langsung = 81.637.321,52 × 705,6418 ÷ 1.264,2084 = **45.567.409,71**; biaya gudang dan layan = **112.559.116,88**.
- **bawahan**: biaya gudang = alokasi 47.938.053,64 + mengikuti kegiatan 5.360.908,69 = **53.298.962,33**; upah layan langsung = 81.637.321,52 × 558,5667 ÷ 1.264,2084 = **36.069.911,80**; biaya gudang dan layan = **89.368.874,13**.

### 4.10 Laba rugi (K-37, K-44, K-45, K-100, K-83..K-87)
- **Beban pokok penjualan** = barang 1.448.823.852,82 + gudang dan layan 201.927.991,01 + menganggur 0,00 + rusak dari retur 9.712.132,65 + susut 4.306.461,22 + penghapusan 9.786.477,58 + penurunan nilai -3.438.922,02 + klaim ditolak 4.240.571,85 − insentif 7.537.000,00 − klaim barang rusak 4.409.859,68 = **1.663.411.705,43**. Laba kotor = **732.354.798,57**.
- Piutang usaha per kanal = neto × (1 + porsi kena PPN × 0,11) × hari ÷ 28: toko 1.171.274.280,00 × 1,11 × 2 ÷ 28 = 92.865.317,91; konsinyasi 680.187.200,00 × 1,11 × 30 ÷ 28 = 808.936.920,00; online 544.305.024,00 × 1,099 × 7 ÷ 28 = 149.547.805,34. Cadangan: toko 0,00; konsinyasi 8.089.369,20; online 747.739,03. Beban kerugian piutang = 8.837.108,23 − 7.154.205,58 = 1.682.902,65.
- **Beban penjualan** = promosi 25.000.000 × 1,010024 = 25.250.600,00 + listing 5.000.000,00 + SDM JUAL 89.945.100,00 + penyusutan JUAL 12.727.910,57 + kerugian piutang 1.682.902,65 + beban penjualan engine 90.745.518,44 = **225.352.031,65**.
- **Beban umum** = beban umum tunai 29.500.000 × 1,010024 = 29.795.708,00 + SDM UMUM 79.891.200,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 4.000.000 + amortisasi dibayar di muka 1.500.000,00 = **116.186.908,00**.
- Lain-lain = laba pelepasan 0,00 + lain-lain 1.000.000 − beban provisi 2.000.000 = **-1.000.000,00**. **Laba usaha = 389.815.858,92**; EBITDA = + penyusutan 25.061.243,90 = **414.877.102,82**.
- Beban keuangan = bunga kredit investasi 290.000.000,00 × 0,12 ÷ 12 = 2.900.000,00 + bunga rekening koran 114.978.622,64 × 0,15 ÷ 12 = 1.437.232,78 + bunga sewa 0,00 + bunga pembiayaan persediaan 5.112.842,78 − pendapatan bunga 300.000 = **9.150.075,56**. **Laba sebelum pajak = 380.665.783,36**.
- PPh: penghasilan kena pajak kumulatif = 673.969.199,52 (laba sebelum pajak kumulatif + koreksi 2.000.000 per bulan); PPh tahun berjalan × 0,22 = **148.273.223,89**; beban pajak kini bulan ini = **84.186.472,34**. Beban pajak tangguhan = 10.000.000 − 12.000.000 = **-2.000.000**. **Laba bersih = 298.479.311,02**. OCI pengukuran kembali = **0**; laba komprehensif = **298.479.311,02**.

### 4.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran = (1.171.274.280,00 × 1 + 680.187.200,00 × 1 + 544.305.024,00 × 0,9) × 0,11 = **257.546.960,18**.
- Pembelian barang dagang bruto = **1.384.845.362,35**. Pool gudang tunai (pool 4–10, dasar + bertarif) = 47.618.926,16. Dasar pembelian non-bahan = beban umum tunai 29.795.708,00 + pool gudang tunai 47.618.926,16 + promosi 25.250.600,00 + listing 5.000.000,00 + beban penjualan engine 90.745.518,44 = **198.410.752,60**. Belanja modal 250.000.000.
- PPN masukan = (1.384.845.362,35 + 198.410.752,60 + 250.000.000) × 0,11 × 0,9 = **181.492.355,38**. Setoran = saldo kurang bayar bulan lalu = **48.245.242,91**. Saldo PPN = 48.245.242,91 + 257.546.960,18 − 181.492.355,38 − 48.245.242,91 = **76.054.604,80**.
- Utang PPh = 44.086.751,55 + 84.186.472,34 − 20.000.000 = **108.273.223,89**.

### 4.12 Modal kerja (K-90..K-96)
- Utang usaha = 1.384.845.362,35 × 1,099 × 20 ÷ 28 = **1.087.103.609,45**. Utang lain-lain = 198.410.752,60 × 1,099 × 20 ÷ 28 = **155.752.440,79**. Akrual = (29.795.708,00 + 47.618.926,16) × 5 ÷ 28 = **13.824.041,81**.
- Liabilitas imbalan kerja = 104.000.000 + 4.000.000 − 6.000.000 + 0 = **102.000.000**. Provisi = 7.000.000 + 2.000.000 − 0 = **9.000.000**.
- Persediaan neraca = saldo 1.106.401.849,97 − penyisihan 27.131.820,64 = **1.079.270.029,33**.
- **Aset modal kerja** = piutang 1.051.350.043,26 − cadangan 8.837.108,23 + persediaan 1.079.270.029,33 + piutang prinsipal 57.697.412,21 + uang muka vendor 100.000.000 + uang muka pemasok 12.000.000 + biaya dibayar di muka 15.000.000,00 + PPN lebih bayar 0,00 + PPh lebih bayar 0,00 = **2.306.480.376,57**.
- **Liabilitas modal kerja** = utang usaha 1.087.103.609,45 + utang lain-lain 155.752.440,79 + uang muka pelanggan 8.000.000 + akrual 13.824.041,81 + utang THR 201.650.000,00 + utang gaji 44.871.905,63 + utang BPJS 8.349.771,43 + utang bonus 38.150.000,00 + imbalan kerja 102.000.000 + utang PPh 108.273.223,89 + utang PPN 76.054.604,80 + provisi 9.000.000 + pembiayaan persediaan 495.383.300,69 = **2.348.412.898,49**.

### 4.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 298.479.311,02 + penyusutan 25.061.243,90 + beban pajak tangguhan -2.000.000 − laba pelepasan 0,00 − kenaikan aset modal kerja (2.306.480.376,57 − 2.213.797.385,44) + kenaikan liabilitas modal kerja (2.348.412.898,49 − 2.244.502.098,20) − pengukuran kembali imbalan kerja 0 = **332.768.364,07**.
- **Investasi** = hasil pelepasan 0 − belanja modal 250.000.000 = **-250.000.000,00**. **Pendanaan sebelum rekening koran** = − angsuran 10.000.000 − pokok sewa 12.000.000,00 − dividen 0 = **-22.000.000,00**.
- Kas sebelum rekening koran = 300.000.000,00 + 332.768.364,07 + -250.000.000,00 + -22.000.000,00 = 360.768.364,07; kas minimum 300.000.000; saldo rekening koran bulan lalu 114.978.622,64, sisa plafon 385.021.377,36. Rekening koran dilunasi **60.768.364,07**; saldo akhir 54.210.258,56. **Pendanaan = -82.768.364,07**; arus kas bersih = **0,00**; **kas akhir = 300.000.000,00**.
- Uji silang metode langsung: kas awal 300.000.000,00 + penerimaan 2.441.727.852,63 − pengeluaran 2.441.727.852,63 = 300.000.000,00 (selisih terhadap kas akhir: 0,00).

### 4.14 Neraca (K-102)
- **Jumlah aset** = kas 300.000.000,00 + aset modal kerja 2.306.480.376,57 + aset tetap (1.346.000.000 − 497.333.333,33) + AdP 0 + hak guna 246.741.943,00 + aset pajak tangguhan 12.000.000 = **3.713.888.986,24**.
- **Jumlah liabilitas** = liabilitas modal kerja 2.348.412.898,49 + kredit investasi 280.000.000 + rekening koran 54.210.258,56 + liabilitas sewa 245.469.853,56 = **2.928.093.010,61**.
- **Ekuitas** = modal 200.000.000 + saldo laba (287.316.664,60 + 298.479.311,02 − 0 = 585.795.975,62) + akumulasi OCI 0 = **785.795.975,62**. Aset − liabilitas − ekuitas = 0,00.

## 5. Hitungan tangan Maret 2027 (2027-03, 31 hari, hari kerja 26, indeks inflasi 1,015074, indeks upah 1,05)

### 5.1 Penjualan (K-10..K-14)
| Produk | Kanal | Volume jual = permintaan × alokasi tepat | Pendapatan kotor | Potongan (markdown + margin DS) | Promo dan rafaksi | Retur = (kotor − potongan − promo) × % | Pendapatan neto | Unit retur = volume × % |
|---|---|---|---|---|---|---|---|---|
| atasan | toko | 2.800 × 0,95 = **2.660,00** | × 200.000 = **532.000.000** | × 0,1 = **53.200.000,00** | (532.000.000 − 53.200.000,00) × 0,02 = 9.576.000,00 | × 0,01 = **4.692.240,00** | **464.531.760,00** | 26,6000 |
| atasan | konsinyasi | 1.900 × 1 = **1.900,00** | × 220.000 = **418.000.000** | × 0,3 = **125.400.000,00** | (418.000.000 − 125.400.000,00) × 0 = 0,00 | × 0 = **0,00** | **292.600.000,00** | 0,0000 |
| atasan | online | 1.400 × 1 = **1.400,00** | × 190.000 = **266.000.000** | × 0,12 = **31.920.000,00** | (266.000.000 − 31.920.000,00) × 0,03 = 7.022.400,00 | × 0,08 = **18.164.608,00** | **208.892.992,00** | 112,0000 |
| bawahan | toko | 1.800 × 1 = **1.800,00** | × 300.000 = **540.000.000** | × 0,08 = **43.200.000,00** | (540.000.000 − 43.200.000,00) × 0 = 0,00 | × 0 = **0,00** | **496.800.000,00** | 0,0000 |
| bawahan | konsinyasi | 1.300 × 0,9 = **1.170,00** | × 330.000 = **386.100.000** | × 0,3 = **115.830.000,00** | (386.100.000 − 115.830.000,00) × 0,02 = 5.405.400,00 | × 0 = **0,00** | **264.864.600,00** | 0,0000 |
| bawahan | online | 900 × 1 = **900,00** | × 280.000 = **252.000.000** | × 0,1 = **25.200.000,00** | (252.000.000 − 25.200.000,00) × 0,03 = 6.804.000,00 | × 0,06 = **13.199.760,00** | **206.796.240,00** | 54,0000 |

- Unit terjual per produk: atasan 2.660,00 + 1.900,00 + 1.400,00 = **5.960,00**; bawahan 1.800,00 + 1.170,00 + 900,00 = **3.870,00**.
- Unit terkirim per kanal: toko **4.460,00**; konsinyasi **3.070,00**; online **2.300,00**. Unit retur per produk: atasan **138,6000**; bawahan **54,0000**.
- Pendapatan neto per kanal: toko **961.331.760,00**; konsinyasi **557.464.600,00**; online **415.689.232,00**. **Pendapatan bersih (K-16) = 1.934.485.592,00**.

### 5.2 Biaya saluran, subsidi ongkos kirim, pengiriman (K-15, K-15a)
| Kanal | Titik antar | Trip menurut titik antar | Trip menurut muatan | Trip (terbesar) | Km | BBM | Perawatan | Biaya trip lain | Jasa angkut | Biaya pengiriman |
|---|---|---|---|---|---|---|---|---|---|---|
| toko | 4.460,00 ÷ 200 = 22,3000 | 22,3000 × 1 ÷ 4 = 5,5750 | 4.460,00 × 1 ÷ 600 = 7,4333 | **7,4333** | × 60 = 446,0000 | 446,0000 × 0,15 × 10.000 × 1,015074 = 679.084,59 | 446,0000 × 800 × 1,015074 = 362.178,45 | 7,4333 × 50.000 = 371.666,67 | 4.460,00 × 0 × 0 = 0,00 | **1.412.929,70** |
| konsinyasi | 3.070,00 ÷ 100 = 30,7000 | 30,7000 × 0,6 ÷ 5 = 3,6840 | 3.070,00 × 0,6 ÷ 800 = 2,3025 | **3,6840** | × 80 = 294,7200 | 294,7200 × 0,15 × 10.000 × 1,015074 = 448.743,97 | 294,7200 × 1.000 × 1,015074 = 299.162,64 | 3,6840 × 75.000 = 276.300,00 | 3.070,00 × 0,4 × 1.500 = 1.842.000,00 | **2.866.206,61** |
| online | 2.300,00 ÷ 2 = 1.150,0000 | 1.150,0000 × 0 ÷ 50 = 0,0000 | 2.300,00 × 0 ÷ 500 = 0,0000 | **0,0000** | × 0 = 0,0000 | 0,0000 × 0 × 10.000 × 1,015074 = 0,00 | 0,0000 × 0 × 1,015074 = 0,00 | 0,0000 × 0 = 0,00 | 2.300,00 × 1 × 9.000 = 20.700.000,00 | **20.700.000,00** |

- Biaya saluran: toko 961.331.760,00 × 0 = **0,00**; konsinyasi 557.464.600,00 × 0 = **0,00**; online 415.689.232,00 × 0,08 = **33.255.138,56**.
- Beban penjualan khusus (subsidi): toko 4.460,00 × 0 = **0,00**; konsinyasi 3.070,00 × 0 = **0,00**; online 2.300,00 × 5.000 = **11.500.000,00**.
- Beban penjualan engine = pengiriman 24.979.136,31 + saluran 33.255.138,56 + khusus 11.500.000,00 = **69.734.274,87**.

### 5.3 Rencana pembelian dan stok unit (K-24, K-25)
- **atasan**: stok awal 5.321,4286. Susut = × 0,004 = 21,2857; dihapus = × 0,01 = 53,2143. Retur 138,6000: layak × 0,7 = 97,0200, rusak 41,5800. Hari stok = 10 + 7 + (5 + 2) = 24; target = terjual bulan berikut 5.960,00 × 24 ÷ 31 = **4.614,1935**. Kebutuhan layak = 5.960,00 − 97,0200 + 53,2143 + 21,2857 + 4.614,1935 − 5.321,4286 = 5.230,2450. Selisih terima = 0,01 + 0,005 = 0,015; faktor terima 0,985. Unit dibeli = 5.230,2450 ÷ 0,985 = **5.309,8934**; layak masuk 5.230,2450; diklaim saat terima 79,6484. Stok akhir = 5.321,4286 + 5.230,2450 − 5.960,00 + 97,0200 − 21,2857 − 53,2143 = **4.614,1935**.
- **bawahan**: stok awal 3.731,7857. Susut = × 0,003 = 11,1954; dihapus = × 0,006 = 22,3907. Retur 54,0000: layak × 0,6 = 32,4000, rusak 21,6000. Hari stok = 14 + 7 + (4 + 2) = 27; target = terjual bulan berikut 3.870,00 × 27 ÷ 31 = **3.370,6452**. Kebutuhan layak = 3.870,00 − 32,4000 + 22,3907 + 11,1954 + 3.370,6452 − 3.731,7857 = 3.510,0455. Selisih terima = 0,005 + 0,005 = 0,01; faktor terima 0,99. Unit dibeli = 3.510,0455 ÷ 0,99 = **3.545,5005**; layak masuk 3.510,0455; diklaim saat terima 35,4550. Stok akhir = 3.731,7857 + 3.510,0455 − 3.870,00 + 32,4000 − 11,1954 − 22,3907 = **3.370,6452**.

### 5.4 Harga perolehan, pengurang prinsipal, rata-rata tertimbang (K-26..K-28b)
- **atasan**: harga perolehan = 103.000 + 1.500 + 400 = **104.900**; nilai pembelian = 5.309,8934 × 104.900 = **557.007.815,31**. Rabat = × (0,7 × 0,03 + 0,3 × 0,01 = 0,024) = **13.368.187,57**; klaim saat terima = 79,6484 × 104.900 = 8.355.117,23; kompensasi = 5.321,4286 × 0 = 0,00. Biaya rata-rata = (528.225.607,05 + 557.007.815,31 − 8.355.117,23 − 13.368.187,57 − 0,00) ÷ (5.321,4286 + 5.230,2450) = **100.790,657774**. Beban pokok barang = (5.960,00 − 138,6000) × rata-rata = **586.742.735,17**; rusak dari retur = 41,5800 × rata-rata = 4.190.875,55; susut = 2.145.401,14; penghapusan = 5.363.502,86. Saldo akhir = **465.067.602,84** (= stok akhir × rata-rata). Penyisihan = × 0,08 × 0,3 = **11.161.622,47** (bulan lalu 12.677.414,57). Insentif = 5.960,00 × 500 = 2.980.000,00; klaim barang rusak = 4.190.875,55 × 0,5 = 2.095.437,78.
- **bawahan**: harga perolehan = 155.000 + 2.000 + 400 = **157.400**; nilai pembelian = 3.545,5005 × 157.400 = **558.061.782,43**. Rabat = × (0,4 × 0,03 + 0,6 × 0,01 = 0,018) = **10.045.112,08**; klaim saat terima = 35,4550 × 157.400 = 5.580.617,82; kompensasi = 3.731,7857 × 1.500 = 5.597.678,57. Biaya rata-rata = (578.176.242,93 + 558.061.782,43 − 5.580.617,82 − 10.045.112,08 − 5.597.678,57) ÷ (3.731,7857 + 3.510,0455) = **153.968,600074**. Beban pokok barang = (3.870,00 − 54,0000) × rata-rata = **587.544.177,88**; rusak dari retur = 21,6000 × rata-rata = 3.325.721,76; susut = 1.723.733,47; penghapusan = 3.447.466,93. Saldo akhir = **518.973.516,83** (= stok akhir × rata-rata). Penyisihan = × 0,1 × 0,25 = **12.974.337,92** (bulan lalu 14.454.406,07). Insentif = 3.870,00 × 800 = 3.096.000,00; klaim barang rusak = 3.325.721,76 × 0,4 = 1.330.288,70.
- Beban penurunan nilai = 24.135.960,39 − 27.131.820,64 = **-2.995.860,25**.

### 5.5 Klaim per prinsipal, piutang prinsipal, pembiayaan persediaan (K-28c, K-28d)
- **vendor utama**: pos dibagi menurut porsi = (8.355.117,23 + 2.095.437,78 + 2.980.000,00 + 0,00) × 0,7 + (5.580.617,82 + 1.330.288,70 + 3.096.000,00 + 5.597.678,57) × 0,4 = 15.643.222,54; rabat = (557.007.815,31 × 0,7 + 558.061.782,43 × 0,4) × 0,03 = 18.393.905,51; klaim terhitung = **34.037.128,05**; ditolak × 0,05 = 1.701.856,40; piutang = (34.037.128,05 − 1.701.856,40) × 30 ÷ 31 = **31.292.198,37** (bulan lalu 44.484.251,60); uang muka vendor 70.000.000 (bulan lalu 80.000.000).
- **maklon**: pos dibagi menurut porsi = (8.355.117,23 + 2.095.437,78 + 2.980.000,00 + 0,00) × 0,3 + (5.580.617,82 + 1.330.288,70 + 3.096.000,00 + 5.597.678,57) × 0,6 = 13.391.917,56; rabat = (557.007.815,31 × 0,3 + 558.061.782,43 × 0,6) × 0,01 = 5.019.394,14; klaim terhitung = **18.411.311,70**; ditolak × 0,1 = 1.841.131,17; piutang = (18.411.311,70 − 1.841.131,17) × 20 ÷ 31 = **10.690.439,05** (bulan lalu 13.213.160,61); uang muka vendor 25.000.000 (bulan lalu 20.000.000).
- Saldo pembiayaan = 465.067.602,84 × 0,5 + 518.973.516,83 × 0,4 = **440.123.208,15**; bunga = saldo bulan lalu 495.383.300,69 × 0,11 ÷ 12 = **4.541.013,59**.

### 5.6 Unit ditangani, jam, utilisasi, ruang (K-20..K-23, K-31)
| Produk | terima | simpan | ambil dan kemas | muat dan kirim | retur |
|---|---|---|---|---|---|
| atasan | 5.309,8934 | 5.379,1934 | 5.960,0000 | 5.364,0000 | 138,6000 |
| bawahan | 3.545,5005 | 3.572,5005 | 3.870,0000 | 3.483,0000 | 54,0000 |
| Jumlah | 8.855,3939 | 8.951,6939 | 9.830,0000 | 8.847,0000 | 192,6000 |

Unit ditangani = unit dibeli × bobot masuk + unit terjual × bobot keluar + unit retur × bobot retur.

| Aktivitas | Jam tersedia | Kapasitas unit | Jam orang tersedia | Jam alat | Jam orang | Rasio jam alat | Rasio unit | Rasio jam orang | Utilisasi (terbesar) |
|---|---|---|---|---|---|---|---|---|---|
| terima | 26 × 1 × 8 × 2 × 0,95 = **395,20** | × 60 = 23.712,00 | 1 × 2 × 1 × 8 × 26 = 416,00 | **95,6449** | 194,8354 | 0,242017 | 0,373456 | 0,468354 | **0,468354** |
| simpan | 26 × 1 × 8 × 1 × 1 = **208,00** | × 200 = 41.600,00 | 2 × 1 × 1 × 8 × 26 = 416,00 | **55,4760** | 96,6619 | 0,266711 | 0,215185 | 0,232360 | **0,266711** |
| ambil dan kemas | 26 × 1 × 8 × 3 × 0,9 = **561,60** | × 25 = 14.040,00 | 2 × 3 × 1 × 8 × 26 = 1.248,00 | **215,9500** | 530,2000 | 0,384526 | 0,700142 | 0,424840 | **0,700142** |
| muat dan kirim | 26 × 1 × 8 × 2 × 0,95 = **395,20** | × 40 = 15.808,00 | 2 × 2 × 1 × 8 × 26 = 832,00 | **77,7420** | 150,1200 | 0,196716 | 0,559653 | 0,180433 | **0,559653** |
| retur | 26 × 1 × 8 × 1 × 1 = **208,00** | × 5 = 1.040,00 | 1 × 1 × 1 × 8 × 26 = 208,00 | **0,0000** | 41,2200 | 0,000000 | 0,185192 | 0,198173 | **0,198173** |

| Produk | Jam alat (semua aktivitas) | Jam orang (semua aktivitas) | Ruang terpakai = stok akhir × ruang per unit |
|---|---|---|---|
| atasan | 242,1069 | 566,1698 | 4.614,1935 × 0,02 = 92,2839 |
| bawahan | 202,7060 | 446,8675 | 3.370,6452 × 0,03 = 101,1194 |
| Jumlah | 444,8129 | 1.013,0373 | 193,4032 |

Utilisasi penentu aktivitas = **0,700142**; utilisasi ruang = 193,4032 ÷ 260 = **0,743859**; utilisasi acuan = 0,743859; faktor serap = min(1; 0,743859 ÷ 0,85) = **0,875128**.

### 5.7 SDM per kelompok (K-50..K-58)
| Kelompok | Orang | Dasar upah | Gaji = orang × dasar × (1 + lembur) | Harian dan borongan | THR (÷ 12) | Bonus (÷ 12) | Kes | JHT | JKK | JKM | JP | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 10 | (4.000.000 + 500.000) × 1,05 = 4.725.000 | × 1,1 = 51.975.000,00 | 13.589.287,08 | 3.937.500,00 | 3.937.500,00 | 1.890.000,00 | 1.748.250,00 | 113.400,00 | 141.750,00 | 945.000,00 | **78.277.687,08** | 10.574.885,01 | 1.560.774,19 | 0,00 | 11.812.500,00 |
| TIDAK_LANGSUNG | 3 | (4.200.000 + 300.000) × 1,05 = 4.725.000 | × 1,05 = 14.883.750,00 | 0,00 | 1.181.250,00 | 1.181.250,00 | 567.000,00 | 524.475,00 | 34.020,00 | 42.525,00 | 283.500,00 | **18.697.770,00** | 2.400.604,84 | 468.232,26 | 0,00 | 3.543.750,00 |
| STAF_PABRIK | 4 | (7.000.000 + 1.000.000) × 1,05 = 8.400.000 | × 1 = 33.600.000,00 | 0,00 | 2.800.000,00 | 2.800.000,00 | 1.344.000,00 | 1.243.200,00 | 80.640,00 | 100.800,00 | 672.000,00 | **42.640.640,00** | 5.419.354,84 | 1.109.883,87 | 0,00 | 8.400.000,00 |
| JUAL | 13,5 | (4.500.000 + 500.000) × 1,05 = 5.250.000 | × 1 = 70.875.000,00 | 0,00 | 5.906.250,00 | 5.906.250,00 | 2.835.000,00 | 2.622.375,00 | 170.100,00 | 212.625,00 | 1.417.500,00 | **89.945.100,00** | 11.431.451,61 | 2.341.161,29 | 0,00 | 17.718.750,00 |
| UMUM | 6 | (8.000.000 + 2.000.000) × 1,05 = 10.500.000 | × 1 = 63.000.000,00 | 0,00 | 5.250.000,00 | 5.250.000,00 | 2.520.000,00 | 2.331.000,00 | 151.200,00 | 189.000,00 | 1.200.000,00 | **79.891.200,00** | 10.161.290,32 | 2.061.677,42 | 0,00 | 15.750.000,00 |

- Upah harian (aktivitas JAM) = (530,2000 + 41,2200) × 18.000 × 1,05 = 10.799.838,00; borongan (aktivitas BORONG) = 8.855,3939 × 300 × 1,05 = 2.789.449,08; jumlah (K-52) = **13.589.287,08**.
- Utang gaji = (gaji + harian dan borongan) × 5 ÷ 31; utang BPJS = iuran × 10 ÷ 31. THR dibayar bulan ini: 220.725.000,00; bonus dibayar: 0,00.

### 5.8 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Tujuan | Harga awal | Belanja modal | Dipindah dari AdP | Penyusutan | Harga dilepas | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| rak dan alat angkut gudang | PABRIK | 720.000.000 | 0 | 0 | 6.000.000,00 | 0 | 0,00 | 720.000.000 | 378.000.000,00 | 0 |
| perlengkapan toko baru | PABRIK | 350.000.000 | 0 | 0 | 5.333.333,33 | 0 | 0,00 | 350.000.000 | 10.666.666,67 | 0 |
| kendaraan operasional lama | JUAL | 240.000.000 | 0 | 0 | 0,00 | 240.000.000 | 10.000.000,00 | 0 | 0,00 | 0 |
| peralatan kantor | UMUM | 36.000.000 | 0 | 0 | 1.000.000,00 | 0 | 0,00 | 36.000.000 | 21.000.000,00 | 0 |

- Sewa: liabilitas awal 245.469.853,56; penambahan (nilai kini anuitas di muka) 0,00; bunga 2.454.698,54; bayar 12.000.000; liabilitas akhir **235.924.552,10**; porsi pokok 9.545.301,46; penyusutan hak guna 10.727.910,57; aset hak guna akhir **236.014.032,43**.
- Biaya dibayar di muka: 15.000.000,00 + 0 − amortisasi 1.500.000,00 = **13.500.000,00**.
- Penyusutan per tujuan: PABRIK 11.333.333,33; JUAL 10.727.910,57; UMUM 1.000.000,00; **total 23.061.243,90**.

### 5.9 Pool, tarif pool, faktor serap, alokasi, upah layan (K-29..K-34)
| Pool | Bagian dasar | Bagian mengikuti kegiatan | Variabel | Tetap | Tetap terserap (× faktor serap) | Menganggur | Basis | Alokasi atasan | Alokasi bawahan |
|---|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 18.697.770,00 | 0 | × 0,2 = 3.739.554,00 | 14.958.216,00 | 13.090.349,44 | 1.867.866,56 | jam orang | 9.405.954,64 | 7.423.948,80 |
| staf gudang dan toko | 42.640.640,00 | 0 | × 0 = 0,00 | 42.640.640,00 | 37.316.006,00 | 5.324.634,00 | jam orang | 20.855.298,49 | 16.460.707,51 |
| penyusutan | 11.333.333,33 | 0 | × 0 = 0,00 | 11.333.333,33 | 9.918.114,14 | 1.415.219,19 | jam alat | 5.398.323,24 | 4.519.790,90 |
| listrik | 12.000.000 × 1,015074 = 12.180.889,44 | 15.000 × 444,8129 × 1,015074 = **6.772.771,12** | × 0,6 = 7.308.533,66 | 4.872.355,78 | 4.263.933,59 | 608.422,18 | jam alat | 6.298.769,91 | 5.273.697,35 |
| air dan utilitas | 3.000.000 × 1,015074 = 3.045.222,36 | 0 | × 0,5 = 1.522.611,18 | 1.522.611,18 | 1.332.479,25 | 190.131,93 | jam alat | 1.553.995,12 | 1.301.095,30 |
| pemeliharaan alat | 5.000.000 × 1,015074 = 5.075.370,60 | 6.000 × 444,8129 × 1,015074 = **2.709.108,45** | × 0,4 = 2.030.148,24 | 3.045.222,36 | 2.664.958,50 | 380.263,86 | jam alat | 2.555.496,28 | 2.139.610,46 |
| pemeliharaan bangunan | 4.000.000 × 1,015074 = 4.060.296,48 | 0 | × 0 = 0,00 | 4.060.296,48 | 3.553.278,00 | 507.018,48 | luas | 2.072.745,50 | 1.480.532,50 |
| keamanan dan kebersihan | 6.000.000 × 1,015074 = 6.090.444,72 | 0 | × 0 = 0,00 | 6.090.444,72 | 5.329.916,99 | 760.527,73 | luas | 3.109.118,25 | 2.220.798,75 |
| mutu dan opname | 3.000.000 × 1,015074 = 3.045.222,36 | 0 | × 0 = 0,00 | 3.045.222,36 | 2.664.958,50 | 380.263,86 | unit terjual | 1.615.783,58 | 1.049.174,91 |
| asuransi persediaan | 2.500.000 × 1,015074 = 2.537.685,30 | 0 | × 0 = 0,00 | 2.537.685,30 | 2.220.798,75 | 316.886,55 | luas | 1.295.465,94 | 925.332,81 |

- **Beban kapasitas menganggur = 11.751.234,35**. Bagian mengikuti kegiatan total 9.481.879,56, dibagi menurut jam alat: atasan 5.160.885,43; bawahan 4.320.994,13.
- **atasan**: biaya gudang = alokasi 54.160.950,95 + mengikuti kegiatan 5.160.885,43 = **59.321.836,38**; upah layan langsung = 78.277.687,08 × 566,1698 ÷ 1.013,0373 = **43.748.104,47**; biaya gudang dan layan = **103.069.940,86**.
- **bawahan**: biaya gudang = alokasi 42.794.689,29 + mengikuti kegiatan 4.320.994,13 = **47.115.683,42**; upah layan langsung = 78.277.687,08 × 446,8675 ÷ 1.013,0373 = **34.529.582,61**; biaya gudang dan layan = **81.645.266,03**.

### 5.10 Laba rugi (K-37, K-44, K-45, K-100, K-83..K-87)
- **Beban pokok penjualan** = barang 1.174.286.913,05 + gudang dan layan 184.715.206,88 + menganggur 11.751.234,35 + rusak dari retur 7.516.597,31 + susut 3.869.134,61 + penghapusan 8.810.969,79 + penurunan nilai -2.995.860,25 + klaim ditolak 3.542.987,57 − insentif 6.076.000,00 − klaim barang rusak 3.425.726,48 = **1.381.995.456,84**. Laba kotor = **552.490.135,16**.
- Piutang usaha per kanal = neto × (1 + porsi kena PPN × 0,11) × hari ÷ 31: toko 961.331.760,00 × 1,11 × 2 ÷ 31 = 68.843.758,30; konsinyasi 557.464.600,00 × 1,11 × 30 ÷ 31 = 598.824.876,77; online 415.689.232,00 × 1,099 × 7 ÷ 31 = 103.157.976,19. Cadangan: toko 0,00; konsinyasi 5.988.248,77; online 515.789,88. Beban kerugian piutang = 6.504.038,65 − 8.837.108,23 = -2.333.069,58.
- **Beban penjualan** = promosi 25.000.000 × 1,015074 = 25.376.853,00 + listing 5.000.000,00 + SDM JUAL 89.945.100,00 + penyusutan JUAL 10.727.910,57 + kerugian piutang -2.333.069,58 + beban penjualan engine 69.734.274,87 = **198.451.068,86**.
- **Beban umum** = beban umum tunai 29.500.000 × 1,015074 = 29.944.686,54 + SDM UMUM 79.891.200,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 4.000.000 + amortisasi dibayar di muka 1.500.000,00 = **116.335.886,54**.
- Lain-lain = laba pelepasan 10.000.000,00 + lain-lain 0 − beban provisi 2.000.000 = **8.000.000,00**. **Laba usaha = 245.703.179,77**; EBITDA = + penyusutan 23.061.243,90 = **268.764.423,66**.
- Beban keuangan = bunga kredit investasi 280.000.000,00 × 0,12 ÷ 12 = 2.800.000,00 + bunga rekening koran 54.210.258,56 × 0,15 ÷ 12 = 677.628,23 + bunga sewa 2.454.698,54 + bunga pembiayaan persediaan 4.541.013,59 − pendapatan bunga 300.000 = **10.173.340,36**. **Laba sebelum pajak = 235.529.839,41**.
- PPh: penghasilan kena pajak kumulatif = 911.499.038,93 (laba sebelum pajak kumulatif + koreksi 2.000.000 per bulan); PPh tahun berjalan × 0,22 = **200.529.788,56**; beban pajak kini bulan ini = **52.256.564,67**. Beban pajak tangguhan = 12.000.000 − 9.000.000 = **3.000.000**. **Laba bersih = 180.273.274,74**. OCI pengukuran kembali = **-6.000.000**; laba komprehensif = **174.273.274,74**.

### 5.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran = (961.331.760,00 × 1 + 557.464.600,00 × 1 + 415.689.232,00 × 0,9) × 0,11 = **208.220.833,57**.
- Pembelian barang dagang bruto = **1.115.069.597,74**. Pool gudang tunai (pool 4–10, dasar + bertarif) = 45.517.010,82. Dasar pembelian non-bahan = beban umum tunai 29.944.686,54 + pool gudang tunai 45.517.010,82 + promosi 25.376.853,00 + listing 5.000.000,00 + beban penjualan engine 69.734.274,87 = **175.572.825,23**. Belanja modal 0.
- PPN masukan = (1.115.069.597,74 + 175.572.825,23 + 0) × 0,11 × 0,9 = **127.773.599,87**. Setoran = saldo kurang bayar bulan lalu = **76.054.604,80**. Saldo PPN = 76.054.604,80 + 208.220.833,57 − 127.773.599,87 − 76.054.604,80 = **80.447.233,69**.
- Utang PPh = 108.273.223,89 + 52.256.564,67 − 20.000.000 = **140.529.788,56**.

### 5.12 Modal kerja (K-90..K-96)
- Utang usaha = 1.115.069.597,74 × 1,099 × 20 ÷ 31 = **790.620.314,78**. Utang lain-lain = 175.572.825,23 × 1,099 × 20 ÷ 31 = **124.486.796,73**. Akrual = (29.944.686,54 + 45.517.010,82) × 5 ÷ 31 = **12.171.241,51**.
- Liabilitas imbalan kerja = 102.000.000 + 4.000.000 − 0 + 6.000.000 = **112.000.000**. Provisi = 9.000.000 + 2.000.000 − 3.000.000 = **8.000.000**.
- Persediaan neraca = saldo 984.041.119,67 − penyisihan 24.135.960,39 = **959.905.159,28**.
- **Aset modal kerja** = piutang 770.826.611,26 − cadangan 6.504.038,65 + persediaan 959.905.159,28 + piutang prinsipal 41.982.637,43 + uang muka vendor 95.000.000 + uang muka pemasok 8.000.000 + biaya dibayar di muka 13.500.000,00 + PPN lebih bayar 0,00 + PPh lebih bayar 0,00 = **1.882.710.369,31**.
- **Liabilitas modal kerja** = utang usaha 790.620.314,78 + utang lain-lain 124.486.796,73 + uang muka pelanggan 4.000.000 + akrual 12.171.241,51 + utang THR 0,00 + utang gaji 39.987.586,63 + utang BPJS 7.541.729,03 + utang bonus 57.225.000,00 + imbalan kerja 112.000.000 + utang PPh 140.529.788,56 + utang PPN 80.447.233,69 + provisi 8.000.000 + pembiayaan persediaan 440.123.208,15 = **1.817.132.899,09**.

### 5.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 180.273.274,74 + penyusutan 23.061.243,90 + beban pajak tangguhan 3.000.000 − laba pelepasan 10.000.000,00 − kenaikan aset modal kerja (1.882.710.369,31 − 2.306.480.376,57) + kenaikan liabilitas modal kerja (1.817.132.899,09 − 2.348.412.898,49) − pengukuran kembali imbalan kerja 6.000.000 = **82.824.526,50**.
- **Investasi** = hasil pelepasan 150.000.000 − belanja modal 0 = **150.000.000,00**. **Pendanaan sebelum rekening koran** = − angsuran 10.000.000 − pokok sewa 9.545.301,46 − dividen 150.000.000 = **-169.545.301,46**.
- Kas sebelum rekening koran = 300.000.000,00 + 82.824.526,50 + 150.000.000,00 + -169.545.301,46 = 363.279.225,03; kas minimum 300.000.000; saldo rekening koran bulan lalu 54.210.258,56, sisa plafon 445.789.741,44. Rekening koran dilunasi **54.210.258,56**; saldo akhir 0,00. **Pendanaan = -223.755.560,03**; arus kas bersih = **9.068.966,47**; **kas akhir = 309.068.966,47**.
- Uji silang metode langsung: kas awal 300.000.000,00 + penerimaan 2.578.889.992,00 − pengeluaran 2.569.821.025,53 = 309.068.966,47 (selisih terhadap kas akhir: 0,00).

### 5.14 Neraca (K-102)
- **Jumlah aset** = kas 309.068.966,47 + aset modal kerja 1.882.710.369,31 + aset tetap (1.106.000.000 − 409.666.666,67) + AdP 0 + hak guna 236.014.032,43 + aset pajak tangguhan 9.000.000 = **3.133.126.701,55**.
- **Jumlah liabilitas** = liabilitas modal kerja 1.817.132.899,09 + kredit investasi 270.000.000 + rekening koran 0,00 + liabilitas sewa 235.924.552,10 = **2.323.057.451,19**.
- **Ekuitas** = modal 200.000.000 + saldo laba (585.795.975,62 + 180.273.274,74 − 150.000.000 = 616.069.250,36) + akumulasi OCI -6.000.000 = **810.069.250,36**. Aset − liabilitas − ekuitas = 0,00.

## 6. Ringkasan pos laporan (sama dengan `kunci.csv`, dibulatkan)

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Pendapatan bersih | 2.116.913.120 | 2.395.766.504 | 1.934.485.592 |
| Beban pokok penjualan | 1.501.221.352 | 1.663.411.705 | 1.381.995.457 |
| Beban penjualan | 200.029.152 | 225.352.032 | 198.451.069 |
| Beban umum | 116.009.200 | 116.186.908 | 116.335.887 |
| Lain-lain | -2.000.000 | -1.000.000 | 8.000.000 |
| Laba usaha | 297.653.416 | 389.815.859 | 245.703.180 |
| Beban keuangan bersih | 8.350.000 | 9.150.076 | 10.173.340 |
| Laba sebelum pajak | 289.303.416 | 380.665.783 | 235.529.839 |
| Laba bersih | 225.216.665 | 298.479.311 | 180.273.275 |
| Kas | 300.000.000 | 300.000.000 | 309.068.966 |
| Aset modal kerja | 2.213.797.385 | 2.306.480.377 | 1.882.710.369 |
| Liabilitas modal kerja | 2.244.502.098 | 2.348.412.898 | 1.817.132.899 |
| Jumlah aset | 3.136.797.385 | 3.713.888.986 | 3.133.126.702 |
| Jumlah liabilitas | 2.649.480.721 | 2.928.093.011 | 2.323.057.451 |
| Ekuitas | 487.316.665 | 785.795.976 | 810.069.250 |
| Arus kas operasi | 95.021.377 | 332.768.364 | 82.824.526 |
| Arus kas investasi | -100.000.000 | -250.000.000 | 150.000.000 |
| Arus kas pendanaan | 4.978.623 | -82.768.364 | -223.755.560 |
| Saldo PPN | 48.245.243 | 76.054.605 | 80.447.234 |
| Utang PPh | 44.086.752 | 108.273.224 | 140.529.789 |

## 7. Pemeriksaan identitas (semua harus nol)

| Bulan | Identitas | Selisih |
|---|---|---|
| Januari | aset - liab - ekuitas | 0,000000 |
| Januari | kas tidak langsung - kas langsung | 0,000000 |
| Januari | kas awal + arus kas bersih - kas akhir | 0,000000 |
| Januari | mutasi unit atasan | 0,000000 |
| Januari | unit dibeli = layak + diklaim atasan | 0,000000 |
| Januari | saldo Rp = stok akhir x biaya rata-rata atasan | 0,000000 |
| Januari | target stok tercapai atasan | 0,000000 |
| Januari | mutasi unit bawahan | 0,000000 |
| Januari | unit dibeli = layak + diklaim bawahan | 0,000000 |
| Januari | saldo Rp = stok akhir x biaya rata-rata bawahan | 0,000000 |
| Januari | target stok tercapai bawahan | 0,000000 |
| Januari | rabat per produk - rabat per prinsipal | 0,000000 |
| Januari | klaim terhitung - komponen | 0,000000 |
| Januari | pool dasar - (alokasi + menganggur) | 0,000000 |
| Januari | gerak - alokasi gerak | 0,000000 |
| Januari | SDM langsung - upah produk | 0,000000 |
| Februari | aset - liab - ekuitas | 0,000000 |
| Februari | kas tidak langsung - kas langsung | 0,000000 |
| Februari | kas awal + arus kas bersih - kas akhir | 0,000000 |
| Februari | mutasi unit atasan | 0,000000 |
| Februari | unit dibeli = layak + diklaim atasan | 0,000000 |
| Februari | saldo Rp = stok akhir x biaya rata-rata atasan | 0,000000 |
| Februari | target stok tercapai atasan | 0,000000 |
| Februari | mutasi unit bawahan | 0,000000 |
| Februari | unit dibeli = layak + diklaim bawahan | 0,000000 |
| Februari | saldo Rp = stok akhir x biaya rata-rata bawahan | 0,000000 |
| Februari | target stok tercapai bawahan | 0,000000 |
| Februari | rabat per produk - rabat per prinsipal | 0,000000 |
| Februari | klaim terhitung - komponen | 0,000000 |
| Februari | pool dasar - (alokasi + menganggur) | 0,000000 |
| Februari | gerak - alokasi gerak | 0,000000 |
| Februari | SDM langsung - upah produk | 0,000000 |
| Maret | aset - liab - ekuitas | 0,000000 |
| Maret | kas tidak langsung - kas langsung | 0,000000 |
| Maret | kas awal + arus kas bersih - kas akhir | 0,000000 |
| Maret | mutasi unit atasan | 0,000000 |
| Maret | unit dibeli = layak + diklaim atasan | 0,000000 |
| Maret | saldo Rp = stok akhir x biaya rata-rata atasan | 0,000000 |
| Maret | target stok tercapai atasan | 0,000000 |
| Maret | mutasi unit bawahan | 0,000000 |
| Maret | unit dibeli = layak + diklaim bawahan | 0,000000 |
| Maret | saldo Rp = stok akhir x biaya rata-rata bawahan | 0,000000 |
| Maret | target stok tercapai bawahan | 0,000000 |
| Maret | rabat per produk - rabat per prinsipal | 0,000000 |
| Maret | klaim terhitung - komponen | 0,000000 |
| Maret | pool dasar - (alokasi + menganggur) | 0,000000 |
| Maret | gerak - alokasi gerak | 0,000000 |
| Maret | SDM langsung - upah produk | 0,000000 |

Baris `AKUN:` laba rugi di `kunci.csv` adalah mutasi kumulatif sejak Januari; baris `AKUN:` neraca adalah saldo akhir; debit positif, kredit negatif. Jumlah semua baris `AKUN:` (tanpa `AKUN:IDLE`) ditambah saldo laba pembuka dan dikurangi dividen kumulatif = nol di setiap bulan (diuji di `tulis.py`).

## 8. Bukti syarat skenario (bagian P)

| No | Syarat | Bukti |
|---|---|---|
| 1 | Tiga bulan BP; 2 produk, 3 kanal, 2 prinsipal, 5 aktivitas, 10 pool | 3 bulan; 2 produk; 3 kanal; 2 prinsipal; 5 aktivitas; 10 pool |
| 2 | Permintaan berbeda antarbulan; pemenuhan < 1 | unit terjual atasan 6.350 / 7.330 / 5.960; alokasi tepat atasan toko 0,95, bawahan konsinyasi 0,9 |
| 3 | Markdown, margin DS, promo, retur, porsi layak tidak nol | markdown 5–12%; margin DS 25%; promo 2–3%; retur online 8% dan 6%, toko atasan 1%; layak 70% dan 60% |
| 4 | Parameter stok dan terima tidak nol; kebutuhan beli positif | unit dibeli: Januari 7.137,20 / 5.112,10; Februari 6.801,51 / 4.394,99; Maret 5.309,89 / 3.545,50 |
| 5 | Rabat berbeda; porsi berjumlah 1 dan berbeda antarproduk; tolak, hari tagih, insentif, klaim rusak, uang muka tidak nol; kompensasi di ≥ 1 bulan | rabat 3% dan 1%; porsi atasan 70/30, bawahan 40/60; kompensasi: atasan Februari 5.911.290,32, bawahan Maret 5.597.678,57 |
| 6 | Usang dan NRV tidak nol; saldo awal penyisihan tidak nol | penyisihan awal 25.000.000; beban penurunan nilai 5.570.742,66 / -3.438.922,02 / -2.995.860,25 |
| 7 | Porsi dibiayai dan bunga tidak nol; saldo awal pembiayaan tidak nol | saldo awal 480.000.000; bunga 4.400.000,00 / 5.112.842,78 / 4.541.013,59 |
| 8 | Tidak ada syarat shift | tidak ada input shift tambahan |
| 9 | Tarif pool listrik dan pemeliharaan alat diisi, air kosong; jam alat tidak nol di ≥ 2 aktivitas dan berbeda antarproduk | bagian bertarif listrik 7.989.801,72 / 8.402.195,83 / 6.772.771,12; jam alat diisi di 4 aktivitas |
| 10 | Faktor serap < 1 di ≥ 1 bulan; utilisasi ruang > utilisasi aktivitas di ≥ 1 bulan | Januari: aktivitas 0,7621, ruang 0,9411, serap 1,0000, menganggur 0; Februari: aktivitas 0,9390, ruang 0,8399, serap 1,0000, menganggur 0; Maret: aktivitas 0,7001, ruang 0,7439, serap 0,8751, menganggur 11.751.234 |
| 11 | Basis upah JAM, BORONG, BULANAN; tarif tidak nol | terima BORONG; simpan BULANAN; ambil dan kemas JAM; muat dan kirim BULANAN; retur JAM; upah harian dan borongan 15.637.011 / 16.948.922 / 13.589.287 |
| 12 | Porsi armada sendiri di antara 0 dan 1; dua hitungan trip berbeda | konsinyasi porsi 60%: Januari trip menurut titik 4,0200, menurut muatan 2,5125; toko: 6,0625 lawan 8,0833 |
| 13 | Inflasi dan kenaikan upah tidak nol | inflasi 0,4% / 0,6% / 0,5%; upah naik 5% di Januari |
| 14 | Porsi bersama 1; ongkos kirim dan komisi lapis umum kosong; blok K-17 kosong | diisi 1; tidak ada isian L1.8.KIRIM_UNIT, L1.8.KOMISI_PCT, maupun blok K-17 |
| 15 | L1.17 kosong; neraca pembuka seimbang; biaya per unit awal wajar | aset 2.578.850.000 = liabilitas 2.316.750.000 + ekuitas 262.100.000; biaya per unit awal 101.000 dan 156.500 lawan harga perolehan Januari 101.900 dan 157.400 |

