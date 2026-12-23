# KUNCI PRD-05: pabrik pakan ternak rekaan (unggas, ruminansia, akuakultur)

Disusun dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-05, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan masukan yang sudah ditetapkan di `masukan/` (dibaca apa adanya, tidak diubah). Pola hitung lapis umum disalin dari hitung tangan PRD-01; butir bertanda † dibaca ulang. Tidak ada rumus registry, skrip mesin, berkas paket, atau keluaran mesin yang dibaca.

Rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), hanya `kunci.csv` dibulatkan ke rupiah. Skrip: `/home/claude/skenario_prd05/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Pabrik pakan ternak rekaan berskala menengah. Jagung basah dibeli dari petani dengan potongan refaksi, dikeringkan di pengering (bahan bakar pengering masuk harga), lalu bersama bungkil dan premix melewati empat tahap: **penggilingan** (hammer mill; pekerja harian per jam; menghasilkan debu dan sisa giling yang laku dijual), **pencampuran** dan **pelet dan pendinginan** (pekerja bulanan; pellet mill adalah tahap penentu kapasitas), serta **pengemasan** (pekerja borongan per ton keluar). Tiga produk: pakan unggas, pakan ruminansia, pakan akuakultur. Tiga kanal: peternak mitra (30 hari), distributor dan toko pakan (21 hari, komisi 1%, retur), peternak mandiri (3 hari).

Horizon Januari sampai Maret 2027, semua bulan BP. Volume turun di Februari dan naik di Maret. Utilisasi pellet mill naik dari ±83% ke ±91%; Januari sedikit di bawah kapasitas normal 85% sehingga ada beban kapasitas menganggur kecil. Harga jagung basah naik di Februari lalu turun di Maret, sementara kadar air dan biaya pengering naik di Maret. Pengering jagung baru dibeli Januari dan Februari dan siap pakai Februari; gudang bahan disewa mulai Februari (PSAK 116); truk pengiriman dijual Maret; THR dibayar Maret; dividen Maret. Kas Januari melunasi seluruh rekening koran. Semua input skenario (L1.17) dan valas kosong.

## 2. Angka masukan dalam bahasa biasa

### Kalender dan indeks (K-05, K-07)
| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 25 | 1,005 | 1,05 |
| 2027-02 | 28 | 5 | 23 | 1,010025 | 1,05 |
| 2027-03 | 31 | 5 | 26 | 1,015075125 | 1,05 |

### Penjualan (K-10..K-16, K-40..K-43)
| Produk | Kanal | Volume Jan / Feb / Mar (ton) | Harga daftar per ton | Potongan | Klaim | Retur |
|---|---|---|---|---|---|---|
| pakan unggas | peternak mitra | 300 / 250 / 330 | 8.300.000 | 2% | 0,5% | 0% |
| pakan unggas | distributor dan toko pakan | 220 / 185 / 240 | 8.700.000 | 5% | 0% | 0,3% |
| pakan unggas | peternak mandiri | 80 / 65 / 90 | 8.900.000 | 0% | 0% | 0% |
| pakan ruminansia | distributor dan toko pakan | 120 / 105 / 130 | 7.500.000 | 5% | 0% | 0,3% |
| pakan ruminansia | peternak mandiri | 70 / 60 / 80 | 7.700.000 | 0% | 0% | 0% |
| pakan akuakultur | peternak mitra | 60 / 50 / 70 | 11.500.000 | 2% | 0,5% | 0% |
| pakan akuakultur | distributor dan toko pakan | 70 / 60 / 80 | 12.000.000 | 5% | 0% | 0,3% |
| pakan akuakultur | peternak mandiri | 20 / 15 / 25 | 12.400.000 | 0% | 0% | 0% |

Pakan ruminansia tidak dijual ke peternak mitra (volume dan harga kosong).
| Kanal | Ongkos kirim per ton | Komisi | Hari piutang | Cadangan kerugian | Porsi kena PPN | Piutang awal | Cadangan awal |
|---|---|---|---|---|---|---|---|
| peternak mitra | 180.000 | 0% | 30 | 1% | 100% | 3.400.000.000 | 34.000.000 |
| distributor dan toko pakan | 140.000 | 1% | 21 | 1,5% | 100% | 2.500.000.000 | 37.500.000 |
| peternak mandiri | 50.000 | 0% | 3 | 0,5% | 100% | 150.000.000 | 750.000 |

Promosi dasar Rp30.000.000 × indeks inflasi; listing kosong.

### Rendemen, kapasitas, jam (K-20..K-22a)
| Produk | Loss giling | Debu | Rendemen giling | Rendemen campur | Shrink | Rendemen pelet | Reject karung | Kelebihan berat | Rendemen kemas |
|---|---|---|---|---|---|---|---|---|---|
| pakan unggas | 0,4% | 0,8% | 0,988 | 0,998 | 1,2% | 0,988 | 0,3% | 0,4% | (1 − 0,003) ÷ (1 + 0,004) = 0,993027888 |
| pakan ruminansia | 0,5% | 1% | 0,985 | 0,997 | 1% | 0,99 | 0,3% | 0,5% | (1 − 0,003) ÷ (1 + 0,005) = 0,992039801 |
| pakan akuakultur | 0,4% | 0,6% | 0,99 | 0,998 | 1,8% | 0,982 | 0,4% | 0,3% | (1 − 0,004) ÷ (1 + 0,003) = 0,993020937 |

| Tahap | Lini | Shift | Jam/shift | Henti | Basis upah | Shift cadangan |
|---|---|---|---|---|---|---|
| penggilingan | 1 | 2 | 8 | 5% | JAM | 0 |
| pencampuran | 1 | 2 | 8 | 5% | BULANAN | 0 |
| pelet dan pendinginan | 1 | 2 | 8 | 8% | BULANAN | 1 |
| pengemasan | 1 | 2 | 8 | 4% | BORONG | 0 |

| Produk | Tahap | Jam mesin per ton masuk | Jam orang per ton masuk |
|---|---|---|---|
| pakan unggas | penggilingan | 0,1 | 0,2 |
| pakan unggas | pencampuran | 0,166666666667 | 0,25 |
| pakan unggas | pelet dan pendinginan | 0,333333333333 | 0,4 |
| pakan unggas | pengemasan | 0,18 | 0,9 |
| pakan ruminansia | penggilingan | 0,09 | 0,2 |
| pakan ruminansia | pencampuran | 0,166666666667 | 0,25 |
| pakan ruminansia | pelet dan pendinginan | 0,333333333333 | 0,4 |
| pakan ruminansia | pengemasan | 0,18 | 0,9 |
| pakan akuakultur | penggilingan | 0,14 | 0,3 |
| pakan akuakultur | pencampuran | 0,166666666667 | 0,3 |
| pakan akuakultur | pelet dan pendinginan | 0,333333333333 | 0,5 |
| pakan akuakultur | pengemasan | 0,2 | 1,2 |

Kapasitas normal 85%. Biaya shift tambahan pelet dan pendinginan Rp30.000.000 per shift (dasar). Tarif jam harian Rp22.000, tarif borongan pengemasan Rp25.000 per ton keluar (× indeks upah).

### Barang jadi dan produk ikutan (K-23, K-23a, K-23b)
| Produk | Hari stok jadi | Penghapusan | Hari WIP | Luas | Stok jadi awal (ton) | Saldo jadi awal | WIP awal |
|---|---|---|---|---|---|---|---|
| pakan unggas | 5 | 0,2% | 0,5 | 600 | 100 | 740.000.000 | 70.000.000 |
| pakan ruminansia | 6 | 0,2% | 0,5 | 300 | 40 | 272.000.000 | 20.000.000 |
| pakan akuakultur | 10 | 0,5% | 0,5 | 300 | 50 | 430.000.000 | 26.000.000 |

Debu dan sisa giling: harga jual Jan / Feb / Mar 1.800.000 / 1.800.000 / 1.700.000 per ton; biaya olah dan jual 10%; hari stok 5; stok awal 4 ton senilai 6.400.000.

### Bahan dan energi (K-24..K-28)
| Produk | Jagung | Bungkil | Premix | Fines kembali | Karung per ton jadi |
|---|---|---|---|---|---|
| pakan unggas | 0,58 | 0,39 | 0,03 | 3% | 20 |
| pakan ruminansia | 0,66 | 0,32 | 0,02 | 2% | 20 |
| pakan akuakultur | 0,3 | 0,64 | 0,06 | 4% | 33,333333333333 |

| Bulan | Jagung basah | Refaksi Rp | BBM pengering (satuan/ton × harga) | Harga dasar (all-in) | Kadar air | Harga per ton bersih |
|---|---|---|---|---|---|---|
| 2027-01 | 5.200.000 | 60.000 | 12 × 1.500 | 5.158.000 | 3% | 5.158.000 ÷ (1 − 0,03) = 5.317.525,7732 |
| 2027-02 | 5.300.000 | 60.000 | 12 × 1.500 | 5.258.000 | 3% | 5.258.000 ÷ (1 − 0,03) = 5.420.618,5567 |
| 2027-03 | 4.700.000 | 120.000 | 20 × 1.500 | 4.610.000 | 5% | 4.610.000 ÷ (1 − 0,05) = 4.852.631,5789 |

| Bahan | Harga | Selisih dosing | Hari stok | Stok awal | Saldo awal |
|---|---|---|---|---|---|
| jagung dan bahan kasar | lihat atas | 0,3% | 30 | 480 | 2.520.000.000 |
| bungkil dan sumber protein | 7.600.000 | 0,3% | 20 | 330 | 2.491.500.000 |
| premix dan aditif | 22.000.000 | 0,5% | 30 | 25 | 550.000.000 |
| karung | 4.500 | 1% | 30 | 22000 | 99.000.000 |

| Produk | Listrik giling kWh/ton | Listrik pelet kWh/ton | Uap per ton |
|---|---|---|---|
| pakan unggas | 9 | 16 | 60 |
| pakan ruminansia | 8 | 15 | 55 |
| pakan akuakultur | 14 | 28 | 90 |

Harga energi dasar: listrik Rp1.450/kWh, uap Rp380 per satuan (× indeks inflasi).

### Overhead pabrik (K-29..K-32)
| Pool | Dasar | Tarif per jam mesin | Porsi variabel | Basis |
|---|---|---|---|---|
| SDM tidak langsung | dihitung | - | 20% | jam orang |
| staf pabrik | dihitung | - | 0% | jam orang |
| penyusutan pabrik | dihitung | - | 0% | jam mesin |
| listrik pabrik | 20.000.000 | 25.000 | 60% | jam mesin |
| air dan utilitas | 5.000.000 | 3.000 | 50% | jam mesin |
| pemeliharaan mesin | 15.000.000 | 15.000 | 40% | jam mesin |
| pemeliharaan bangunan | 5.000.000 | - | 0% | luas |
| rumah tangga pabrik | 4.000.000 | - | 0% | jam orang |
| mutu dan sanitasi | 10.000.000 | - | 30% | ton jadi |
| asuransi pabrik | 4.000.000 | - | 0% | jam mesin |

### SDM (K-50..K-58)
| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Utang THR awal | Utang gaji awal | Utang BPJS awal |
|---|---|---|---|---|---|---|---|
| LANGSUNG | 18 | 4.300.000 | 500.000 | 10% | 50.000.000 | 25.000.000 | 2.300.000 |
| TIDAK_LANGSUNG | 8 | 4.000.000 | 300.000 | 5% | 21.000.000 | 5.400.000 | 1.200.000 |
| STAF_PABRIK | 6 | 7.000.000 | 1.000.000 | 0% | 36.000.000 | 7.500.000 | 1.500.000 |
| JUAL | 8 | 5.000.000 | 1.000.000 | 0% | 36.000.000 | 7.800.000 | 1.800.000 |
| UMUM | 7 | 8.000.000 | 2.000.000 | 0% | 52.000.000 | 11.000.000 | 2.300.000 |

Faktor THR dan bonus 1; THR bulan 3, bonus bulan 12. BPJS: Kes 4% (batas 12.000.000), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10.000.000). Hari gaji 5, BPJS 10, akrual 5. Imbalan kerja Rp7 jt per bulan, pesangon Rp10 jt di Februari.

### Beban umum, aset, sewa, pendanaan, pajak
- Beban umum dasar (keuangan dan umum): sewa kantor Rp10 jt, jasa profesional Rp20 jt, ATK Rp2,5 jt (× indeks inflasi).
- Aset **hammer mill dan pellet mill**: PABRIK, umur 180 bulan, nilai sisa 0, harga awal 6.000.000.000, akumulasi awal 2.000.000.000, perolehan 2021-07.
- Aset **pengering jagung baru**: PABRIK, umur 120 bulan, nilai sisa 60.000.000, harga awal 0, akumulasi awal 0, siap pakai 2027-02.
- Aset **truk pengiriman pakan**: JUAL, umur 96 bulan, nilai sisa 120.000.000, harga awal 900.000.000, akumulasi awal 350.000.000, perolehan 2023-01, dilepas 2027-03.
- Aset **peralatan kantor**: UMUM, umur 36 bulan, nilai sisa 0, harga awal 80.000.000, akumulasi awal 40.000.000, perolehan 2025-07.
- Capex pengering: Rp400 jt (Jan), Rp200 jt (Feb). Hasil jual truk Rp540 jt (Mar).
- Sewa gudang bahan sewaan: PABRIK, mulai 2027-02, 24 bulan, Rp40 jt per bulan di muka, diskonto 12% per tahun.
- Biaya dibayar di muka: saldo awal 18.000.000 (cicilan 1.500.000 per bulan), pembayaran Rp36 jt Januari, masa manfaat 12 bulan.
- Kredit investasi: saldo awal 3.000.000.000, bunga 12%, angsuran Rp50 jt per bulan. Rekening koran: saldo awal 500.000.000, bunga 15%, plafon 2.500.000.000. Kas minimum 800.000.000.
- PPN 11%, porsi PPN masukan 90%; PPh 22%, koreksi fiskal Rp5 jt per bulan, PPh 25 Rp60 jt per bulan. Pendapatan bunga Rp0,8 jt per bulan; lain-lain Rp3 jt Februari; dividen Rp500 jt Maret.

### Neraca pembuka 31 Des 2026 (dari `saldo_awal.csv`, selaras `tb_awal.csv`)
| Pos | Nilai |
|---|---|
| Kas | 1.500.000.000 |
| Aset modal kerja | 13.220.650.000 |
| Aset tetap neto | 4.590.000.000 |
| **Jumlah aset** | 19.310.650.000 |
| Liabilitas modal kerja | 5.210.800.000 |
| Pinjaman | 3.500.000.000 |
| **Jumlah liabilitas** | 8.710.800.000 |
| Ekuitas (modal + saldo laba) | 10.599.850.000 |
| Jumlah tb_awal | 0 |

## 3. Langkah hitung per bulan

### Januari 2027 (2027-01)

**Rencana produksi dan alur massa (K-23, K-21).**
| Produk | Stok awal | Jual | Target stok | Dihapus | Produksi | Stok akhir |
|---|---|---|---|---|---|---|
| pakan unggas | 100 | 600 | 500 × 5 ÷ 31 = 80,6452 | 100 × 0,002 = 0,2 | 600 + 80,6452 + 0,2 − 100 = **580,845161** | 80,6452 |
| pakan ruminansia | 40 | 190 | 165 × 6 ÷ 31 = 31,9355 | 40 × 0,002 = 0,08 | 190 + 31,9355 + 0,08 − 40 = **182,015484** | 31,9355 |
| pakan akuakultur | 50 | 150 | 125 × 10 ÷ 31 = 40,3226 | 50 × 0,005 = 0,25 | 150 + 40,3226 + 0,25 − 50 = **140,572581** | 40,3226 |

| Produk | Masuk penggilingan | Masuk pencampuran | Masuk pelet dan pendinginan | Masuk pengemasan | Debu terbentuk |
|---|---|---|---|---|---|
| pakan unggas | 600,419101 | 593,214072 | 592,027644 | 584,923312 | 600,4191 × 0,008 = 4,803353 |
| pakan ruminansia | 188,717709 | 185,886943 | 185,329282 | 183,475989 | 188,7177 × 0,01 = 1,887177 |
| pakan akuakultur | 145,903258 | 144,444225 | 144,155337 | 141,560541 | 145,9033 × 0,006 = 0,87542 |

Masuk tahap s = produksi ÷ hasil kali rendemen tahap s sampai pengemasan.

**Kapasitas (K-20, K-22, K-22a, K-31).**
| Tahap | Jam tersedia | Jam mesin | Utilisasi | Jam orang | Shift dibuka |
|---|---|---|---|---|---|
| penggilingan | 25 × 2 × 8 × 1 × (1 − 0,05) = 380 | 97,45296 | 0,25645516 | 201,598339 | 0 |
| pencampuran | 25 × 2 × 8 × 1 × (1 − 0,05) = 380 | 153,924207 | 0,4050637 | 238,108521 | 0 |
| pelet dan pendinginan | 25 × 2 × 8 × 1 × (1 − 0,08) = 368 | 307,170754 | 0,83470314 | 383,020439 | 0 |
| pengemasan | 25 × 2 × 8 × 1 × (1 − 0,04) = 384 | 166,623982 | 0,43391662 | 861,43202 | 0 |

Utilisasi penentu = 0,83470314 (pelet dan pendinginan); faktor serap = min(1; 0,83470314 ÷ 0,85) = **0,98200369**. Jam mesin per produk: pakan unggas 461,539666; pakan ruminansia 142,767856; pakan akuakultur 120,864381 (jumlah 725,171903). Jam orang per produk: pakan unggas 1031,629376; pakan ruminansia 323,475381; pakan akuakultur 329,054562 (jumlah 1684,159319).

**Produk ikutan (K-23a, K-23b, K-15).**
NRV = 1.800.000 × (1 − 0,1) = 1.620.000,00. Terbentuk 7,565949 ton; nilai masuk = 7,565949 × 1.620.000,00 = 12.256.838,09. Target stok = 7,20854 × 5 ÷ 31 = 1,162668; terjual = 4 + 7,565949 − 1,162668 = 10,403282 ton. Rata-rata = (6.400.000,00 + 12.256.838,09) ÷ (4 + 7,565949) = 1.613.083,14; beban pokok = 16.781.358,43; pendapatan = 10,403282 × 1.800.000 = 18.725.907,14; biaya olah dan jual = 1.872.590,71; saldo akhir 1.875.479,66. Kredit per produk: pakan unggas 7.781.431,55; pakan ruminansia 3.057.226,88; pakan akuakultur 1.418.179,66.

**Bahan (K-24..K-27).**
| Bahan | Pakai | Target stok | Beli (satuan) | Harga | Beli Rp | Rata-rata | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| jagung dan bahan kasar | 503,384174 | 477,453 × 30 ÷ 31 = 462,0513 | 485,435447 | 5.317.525,7732 | 2.581.315.498,93 | (2.520.000.000,00 + 2.581.315.498,93) ÷ (480 + 485,4354) = 5.283.952,9732 | 2.659.858.302,29 | 2.441.457.196,64 |
| bungkil dan sumber protein | 377,091271 | 363,1265 × 20 ÷ 31 = 234,2751 | 281,366417 | 7.600.000,0000 | 2.138.384.772,35 | (2.491.500.000,00 + 2.138.384.772,35) ÷ (330 + 281,3664) = 7.573.011,2752 | 2.855.716.446,44 | 1.774.168.325,90 |
| premix dan aditif | 29,722966 | 28,7383 × 30 ÷ 31 = 27,8113 | 32,534254 | 22.000.000,0000 | 715.753.592,97 | (550.000.000,00 + 715.753.592,97) ÷ (25 + 32,5343) = 22.000.000,0000 | 653.905.252,38 | 611.848.340,58 |
| karung | 20142,395247 | 19414,8943 × 30 ÷ 31 = 18788,6074 | 16931,0026 | 4.500,0000 | 76.189.511,70 | (99.000.000,00 + 76.189.511,70) ÷ (22000 + 16931,0026) = 4.500,0000 | 90.640.778,61 | 84.548.733,09 |

Pakai formula = masuk penggilingan × porsi × (1 − fines) × (1 + dosing); pakai karung = produksi × karung per ton × (1 + dosing).

**SDM (K-51..K-56).**
| Kelompok | Dasar upah | Gaji | Upah harian + borongan | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | THR dibayar |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.040.000,00 | 99.792.000,00 | 28.372.043,81 | 7.560.000,00 | 7.560.000,00 | 9.289.728,00 | 152.573.771,81 | 20.671.619,97 | 2.996.686,45 | 0,00 |
| TIDAK_LANGSUNG | 4.515.000,00 | 37.926.000,00 | 0,00 | 3.010.000,00 | 3.010.000,00 | 3.698.688,00 | 47.644.688,00 | 6.117.096,77 | 1.193.125,16 | 0,00 |
| STAF_PABRIK | 8.400.000,00 | 50.400.000,00 | 0,00 | 4.200.000,00 | 4.200.000,00 | 5.160.960,00 | 63.960.960,00 | 8.129.032,26 | 1.664.825,81 | 0,00 |
| JUAL | 6.300.000,00 | 50.400.000,00 | 0,00 | 4.200.000,00 | 4.200.000,00 | 5.160.960,00 | 63.960.960,00 | 8.129.032,26 | 1.664.825,81 | 0,00 |
| UMUM | 10.500.000,00 | 73.500.000,00 | 0,00 | 6.125.000,00 | 6.125.000,00 | 7.456.400,00 | 93.206.400,00 | 11.854.838,71 | 2.405.290,32 | 0,00 |

Upah harian = jam orang penggilingan 201,598339 × 22.000 × 1,05 = 4.656.921,64; borongan = ton keluar pengemasan 903,433226 × 25.000 × 1,05 = 23.715.122,18; shift tambahan 0,00.

**Overhead (K-29..K-32) dan energi (K-28).**
| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap terserap | Menganggur |
|---|---|---|---|---|---|
| SDM tidak langsung | 47.644.688,00 | 9.528.937,60 | 38.115.750,40 | 37.429.807,52 | 685.942,88 |
| staf pabrik | 63.960.960,00 | 0,00 | 63.960.960,00 | 62.809.898,71 | 1.151.061,29 |
| penyusutan pabrik | 33.333.333,33 | 0,00 | 33.333.333,33 | 32.733.456,32 | 599.877,01 |
| listrik pabrik | 20.100.000,00 | 12.060.000,00 | 8.040.000,00 | 7.895.309,66 | 144.690,34 |
| air dan utilitas | 5.025.000,00 | 2.512.500,00 | 2.512.500,00 | 2.467.284,27 | 45.215,73 |
| pemeliharaan mesin | 15.075.000,00 | 6.030.000,00 | 9.045.000,00 | 8.882.223,37 | 162.776,63 |
| pemeliharaan bangunan | 5.025.000,00 | 0,00 | 5.025.000,00 | 4.934.568,54 | 90.431,46 |
| rumah tangga pabrik | 4.020.000,00 | 0,00 | 4.020.000,00 | 3.947.654,83 | 72.345,17 |
| mutu dan sanitasi | 10.050.000,00 | 3.015.000,00 | 7.035.000,00 | 6.908.395,96 | 126.604,04 |
| asuransi pabrik | 4.020.000,00 | 0,00 | 4.020.000,00 | 3.947.654,83 | 72.345,17 |

Penyusutan pabrik = mesin + pengering + hak guna gudang = 33.333.333,33. Beban kapasitas menganggur = **3.151.289,72**. Bagian mengikuti kegiatan: listrik pabrik 25.000 × 725,171903 × 1,005 = 18.219.944,06; air dan utilitas 3.000 × 725,171903 × 1,005 = 2.186.393,29; pemeliharaan mesin 15.000 × 725,171903 × 1,005 = 10.931.966,44 (jumlah 31.338.303,79).

**Biaya produk, WIP, barang jadi (K-33..K-35).**
| Produk | Bahan | Upah langsung | Energi | Overhead (alokasi + gerak) | Kredit ikutan | Biaya produksi | WIP akhir | Biaya selesai | Biaya per ton | Beban pokok | Afkir | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pakan unggas | 3.954.643.952,43 | 93.458.845,20 | 35.244.084,58 | 127.211.039,46 + 19.945.436,67 = 147.156.476,13 | 7.781.431,55 | 4.222.721.926,79 | 4.222.721.926,79 × 0,5 ÷ 31 = 68.108.418,17 | 4.224.613.508,62 | (740.000.000,00 + 4.224.613.508,62) ÷ (100 + 580,8452) = 7.291.839,31 | 600 × 7.291.839,31 = 4.375.103.583,79 | 1.458.367,86 | 588.051.556,96 |
| pakan ruminansia | 1.194.764.739,16 | 29.304.744,72 | 10.143.886,40 | 40.140.828,79 + 6.169.712,91 = 46.310.541,70 | 3.057.226,88 | 1.277.466.685,10 | 1.277.466.685,10 × 0,5 ÷ 31 = 20.604.301,37 | 1.276.862.383,73 | (272.000.000,00 + 1.276.862.383,73) ÷ (40 + 182,0155) = 6.976.371,00 | 190 × 6.976.371,00 = 1.325.510.490,43 | 558.109,68 | 222.793.783,62 |
| pakan akuakultur | 1.110.712.088,14 | 29.810.181,89 | 13.813.378,58 | 37.750.823,36 + 5.223.154,21 = 42.973.977,57 | 1.418.179,66 | 1.195.891.446,52 | 1.195.891.446,52 × 0,5 ÷ 31 = 19.288.571,72 | 1.202.602.874,81 | (430.000.000,00 + 1.202.602.874,81) ÷ (50 + 140,5726) = 8.566.829,86 | 150 × 8.566.829,86 = 1.285.024.479,34 | 2.141.707,47 | 345.436.688,00 |

**Laba rugi (K-100).**
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| pakan unggas | peternak mitra | 300 × 8.300.000 = 2.490.000.000,00 | 49.800.000,00 | 12.450.000,00 | 0,00 | 2.427.750.000,00 |
| pakan unggas | distributor dan toko pakan | 220 × 8.700.000 = 1.914.000.000,00 | 95.700.000,00 | 0,00 | 5.454.900,00 | 1.812.845.100,00 |
| pakan unggas | peternak mandiri | 80 × 8.900.000 = 712.000.000,00 | 0,00 | 0,00 | 0,00 | 712.000.000,00 |
| pakan ruminansia | distributor dan toko pakan | 120 × 7.500.000 = 900.000.000,00 | 45.000.000,00 | 0,00 | 2.565.000,00 | 852.435.000,00 |
| pakan ruminansia | peternak mandiri | 70 × 7.700.000 = 539.000.000,00 | 0,00 | 0,00 | 0,00 | 539.000.000,00 |
| pakan akuakultur | peternak mitra | 60 × 11.500.000 = 690.000.000,00 | 13.800.000,00 | 3.450.000,00 | 0,00 | 672.750.000,00 |
| pakan akuakultur | distributor dan toko pakan | 70 × 12.000.000 = 840.000.000,00 | 42.000.000,00 | 0,00 | 2.394.000,00 | 795.606.000,00 |
| pakan akuakultur | peternak mandiri | 20 × 12.400.000 = 248.000.000,00 | 0,00 | 0,00 | 0,00 | 248.000.000,00 |

| Pos | Hitungan | Nilai |
|---|---|---|
| Pendapatan bersih | neto produk 8.060.386.100,00 + produk ikutan 18.725.907,14 | 8.079.112.007,14 |
| Beban pokok penjualan | produk 6.985.638.553,57 + menganggur 3.151.289,72 + afkir 4.158.185,01 + ikutan 16.781.358,43 | 7.009.729.386,72 |
| Laba kotor |  | 1.069.382.620,42 |
| Beban penjualan | kirim 130.700.000,00 + komisi 34.608.861,00 + promosi 30.150.000,00 + SDM JUAL 63.960.960,00 + penyusutan JUAL 8.125.000,00 + kerugian piutang (73.145.925,00 − 72.250.000,00) 895.925,00 + olah ikutan 1.872.590,71 | 270.313.336,71 |
| Beban umum | beban umum tunai 32.662.500,00 + SDM UMUM 93.206.400,00 + penyusutan UMUM 2.222.222,22 + imbalan 7.000.000,00 + amortisasi dibayar di muka 4.500.000,00 | 139.591.122,22 |
| Lain-lain | laba pelepasan 0,00 + lain-lain 0,00 | 0,00 |
| Laba usaha |  | 659.478.161,49 |
| Penyusutan total | aset tetap + hak guna | 43.680.555,56 |
| EBITDA |  | 703.158.717,04 |
| Beban keuangan bersih | bunga KI 3.000.000.000,00 × 0,12 ÷ 12 = 30.000.000,00 + bunga RK 500.000.000,00 × 0,15 ÷ 12 = 6.250.000,00 + bunga sewa 0,00 − pendapatan bunga 800.000,00 | 35.450.000,00 |
| Laba sebelum pajak |  | 624.028.161,49 |
| PPh tahun berjalan | max(0; LSP kumulatif + koreksi kumulatif = 629.028.161,49) × 0,22 | 138.386.195,53 |
| Beban pajak kini | PPh tahun berjalan − bulan lalu | 138.386.195,53 |
| Laba bersih = laba komprehensif |  | 485.641.965,96 |

**Pajak dan modal kerja (K-80..K-96).**
| Pos | Hitungan | Nilai |
|---|---|---|
| PPN keluaran | (neto kanal 8.060.386.100,00 + ikutan 18.725.907,14) × 0,11 | 888.702.320,79 |
| Dasar pembelian non-bahan | beban umum 32.662.500,00 + overhead tunai 94.653.303,79 + energi 59.201.349,56 + kirim 130.700.000,00 + promosi 30.150.000,00 + olah ikutan 1.872.590,71 | 349.239.744,06 |
| PPN masukan | (bahan 5.511.643.375,94 + non-bahan 349.239.744,06 + capex 400.000.000,00) × 0,11 × 0,9 | 619.827.428,88 |
| Setoran PPN | kurang bayar bulan lalu max(0; 120.000.000,00) | 120.000.000,00 |
| Saldo PPN (bertanda) | 120.000.000,00 + 888.702.320,79 − 619.827.428,88 − 120.000.000,00 | 268.874.891,91 |
| Utang PPh (bertanda) | 0,00 + 138.386.195,53 − PPh 25 60.000.000,00 | 78.386.195,53 |
| Piutang | 3.100.500.000,00 × (1 + 1 × 0,11) × 30 ÷ 31 + 3.460.886.100,00 × (1 + 1 × 0,11) × 21 ÷ 31 + 1.499.000.000,00 × (1 + 1 × 0,11) × 3 ÷ 31 | 6.093.921.773,90 |
| Cadangan kerugian |  | 73.145.925,00 |
| Persediaan | bahan 4.912.022.596,21 + WIP 108.001.291,26 + jadi 1.156.282.028,58 + ikutan 1.875.479,66 | 6.178.181.395,71 |
| Biaya dibayar di muka | 18.000.000,00 + 36.000.000,00 − 4.500.000,00 | 49.500.000,00 |
| Aset modal kerja | piutang − cadangan + persediaan + dibayar di muka | 12.248.457.244,62 |
| Utang usaha bahan | 5.511.643.375,94 × (1 + 0,11 × 0,9) × 20 ÷ 31 | 3.907.932.948,49 |
| Utang lain-lain | 349.239.744,06 × (1 + 0,11 × 0,9) × 20 ÷ 31 | 247.622.244,34 |
| Akrual | (32.662.500,00 + 94.653.303,79 + 59.201.349,56) × 5 ÷ 31 | 30.083.411,83 |
| Utang THR / gaji / BPJS / bonus | 220.095.000,00 / 54.901.619,97 / 9.924.753,55 / 25.095.000,00 | 310.016.373,52 |
| Liabilitas imbalan kerja | 320.000.000,00 + 7.000.000,00 − pesangon 0,00 | 327.000.000,00 |
| Liabilitas modal kerja | termasuk saldo PPN dan utang PPh bertanda | 5.169.916.065,61 |

**Aset tetap, sewa, arus kas, neraca (K-60..K-72, K-102, K-103).**
| Aset | Harga akhir | Akumulasi akhir | AdP akhir | Penyusutan | Capex | Laba lepas |
|---|---|---|---|---|---|---|
| hammer mill dan pellet mill | 6.000.000.000,00 | 2.033.333.333,33 | 0,00 | 33.333.333,33 | 0,00 | 0,00 |
| pengering jagung baru | 0,00 | 0,00 | 400.000.000,00 | 0,00 | 400.000.000,00 | 0,00 |
| truk pengiriman pakan | 900.000.000,00 | 358.125.000,00 | 0,00 | 8.125.000,00 | 0,00 | 0,00 |
| peralatan kantor | 80.000.000,00 | 42.222.222,22 | 0,00 | 2.222.222,22 | 0,00 | 0,00 |

Sewa: nilai kini = 0,00 (anuitas di muka); tambah 0,00, bunga 0,00, bayar 0,00, liabilitas akhir 0,00, penyusutan hak guna 0,00, aset hak guna akhir 0,00.

| Pos | Hitungan | Nilai |
|---|---|---|
| Arus kas operasi | laba bersih 485.641.965,96 + penyusutan 43.680.555,56 − laba lepas 0,00 − kenaikan aset MK (12.248.457.244,62 − 13.220.650.000,00) + kenaikan liabilitas MK (5.169.916.065,61 − 5.210.800.000,00) | 1.460.631.342,50 |
| Arus kas investasi | hasil lepas 0,00 − capex 400.000.000,00 | -400.000.000,00 |
| Pendanaan sebelum revolver | − angsuran 50.000.000,00 − pokok sewa 0,00 − dividen 0,00 | -50.000.000,00 |
| Kas sebelum revolver | 1.500.000.000,00 + 1.460.631.342,50 + -400.000.000,00 + -50.000.000,00 | 2.510.631.342,50 |
| Penarikan (pelunasan) revolver | kas minimum 800.000.000, saldo RK awal 500.000.000,00 | -500.000.000,00 |
| Arus kas pendanaan |  | -550.000.000,00 |
| Arus kas bersih |  | 510.631.342,50 |
| Kas akhir | (cek metode langsung: 2.010.631.342,50) | 2.010.631.342,50 |
| Jumlah aset | kas + MK 12.248.457.244,62 + aset tetap neto 4.546.319.444,44 + AdP 400.000.000,00 + hak guna 0,00 | 19.205.408.031,56 |
| Jumlah liabilitas | MK 5.169.916.065,61 + KI 2.950.000.000,00 + RK 0,00 + sewa 0,00 | 8.119.916.065,61 |
| Ekuitas | modal 5.000.000.000,00 + saldo laba (5.599.850.000,00 + 485.641.965,96 − 0,00) 6.085.491.965,96 | 11.085.491.965,96 |
| Aset − liabilitas − ekuitas |  | 0,00 |

### Februari 2027 (2027-02)

**Rencana produksi dan alur massa (K-23, K-21).**
| Produk | Stok awal | Jual | Target stok | Dihapus | Produksi | Stok akhir |
|---|---|---|---|---|---|---|
| pakan unggas | 80,6452 | 500 | 660 × 5 ÷ 28 = 117,8571 | 80,6452 × 0,002 = 0,1613 | 500 + 117,8571 + 0,1613 − 80,6452 = **537,373272** | 117,8571 |
| pakan ruminansia | 31,9355 | 165 | 210 × 6 ÷ 28 = 45 | 31,9355 × 0,002 = 0,0639 | 165 + 45 + 0,0639 − 31,9355 = **178,128387** | 45 |
| pakan akuakultur | 40,3226 | 125 | 175 × 10 ÷ 28 = 62,5 | 40,3226 × 0,005 = 0,2016 | 125 + 62,5 + 0,2016 − 40,3226 = **147,379032** | 62,5 |

| Produk | Masuk penggilingan | Masuk pencampuran | Masuk pelet dan pendinginan | Masuk pengemasan | Debu terbentuk |
|---|---|---|---|---|---|
| pakan unggas | 555,482249 | 548,816462 | 547,71883 | 541,146204 | 555,4822 × 0,008 = 4,443858 |
| pakan ruminansia | 184,68748 | 181,917168 | 181,371416 | 179,557702 | 184,6875 × 0,01 = 1,846875 |
| pakan akuakultur | 152,967818 | 151,43814 | 151,135263 | 148,414829 | 152,9678 × 0,006 = 0,917807 |

Masuk tahap s = produksi ÷ hasil kali rendemen tahap s sampai pengemasan.

**Kapasitas (K-20, K-22, K-22a, K-31).**
| Tahap | Jam tersedia | Jam mesin | Utilisasi | Jam orang | Shift dibuka |
|---|---|---|---|---|---|
| penggilingan | 23 × 2 × 8 × 1 × (1 − 0,05) = 349,6 | 93,585593 | 0,26769334 | 193,924291 | 0 |
| pencampuran | 23 × 2 × 8 × 1 × (1 − 0,05) = 349,6 | 147,028628 | 0,42056244 | 228,114849 | 0 |
| pelet dan pendinginan | 23 × 2 × 8 × 1 × (1 − 0,08) = 338,56 | 293,408503 | 0,86663665 | 367,20373 | 0 |
| pengemasan | 23 × 2 × 8 × 1 × (1 − 0,04) = 353,28 | 159,409669 | 0,45122755 | 826,73131 | 0 |

Utilisasi penentu = 0,86663665 (pelet dan pendinginan); faktor serap = min(1; 0,86663665 ÷ 0,85) = **1**. Jam mesin per produk: pakan unggas 426,996895; pakan ruminansia 139,718926; pakan akuakultur 126,716571 (jumlah 693,432393). Jam orang per produk: pakan unggas 954,419681; pakan ruminansia 316,567286; pakan akuakultur 344,987213 (jumlah 1615,97418).

**Produk ikutan (K-23a, K-23b, K-15).**
NRV = 1.800.000 × (1 − 0,1) = 1.620.000,00. Terbentuk 7,20854 ton; nilai masuk = 7,20854 × 1.620.000,00 = 11.677.834,32. Target stok = 8,552766 × 5 ÷ 28 = 1,52728; terjual = 1,162668 + 7,20854 − 1,52728 = 6,843928 ton. Rata-rata = (1.875.479,66 + 11.677.834,32) ÷ (1,162668 + 7,20854) = 1.619.039,33; beban pokok = 11.080.588,16; pendapatan = 6,843928 × 1.800.000 = 12.319.069,93; biaya olah dan jual = 1.231.906,99; saldo akhir 2.472.725,82. Kredit per produk: pakan unggas 7.199.049,95; pakan ruminansia 2.991.937,18; pakan akuakultur 1.486.847,19.

**Bahan (K-24..K-27).**
| Bahan | Pakai | Target stok | Beli (satuan) | Harga | Beli Rp | Rata-rata | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| jagung dan bahan kasar | 477,452982 | 567,5969 × 30 ÷ 28 = 608,1395 | 623,541207 | 5.420.618,5567 | 3.379.979.038,45 | (2.441.457.196,64 + 3.379.979.038,45) ÷ (462,0513 + 623,5412) = 5.362.450,7746 | 2.560.318.112,54 | 3.261.118.122,55 |
| bungkil dan sumber protein | 363,126477 | 429,8434 × 20 ÷ 28 = 307,031 | 435,882354 | 7.600.000,0000 | 3.312.705.893,62 | (1.774.168.325,90 + 3.312.705.893,62) ÷ (234,2751 + 435,8824) = 7.590.565,2217 | 2.756.335.207,90 | 2.330.539.011,62 |
| premix dan aditif | 28,738331 | 33,9865 × 30 ÷ 28 = 36,4141 | 37,34119 | 22.000.000,0000 | 821.506.187,78 | (611.848.340,58 + 821.506.187,78) ÷ (27,8113 + 37,3412) = 22.000.000,0000 | 632.243.285,27 | 801.111.243,09 |
| karung | 19414,894264 | 22960,7784 × 30 ÷ 28 = 24600,8341 | 25227,120965 | 4.500,0000 | 113.522.044,34 | (84.548.733,09 + 113.522.044,34) ÷ (18788,6074 + 25227,121) = 4.500,0000 | 87.367.024,19 | 110.703.753,24 |

Pakai formula = masuk penggilingan × porsi × (1 − fines) × (1 + dosing); pakai karung = produksi × karung per ton × (1 + dosing).

**SDM (K-51..K-56).**
| Kelompok | Dasar upah | Gaji | Upah harian + borongan | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | THR dibayar |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.040.000,00 | 99.792.000,00 | 27.130.269,27 | 7.560.000,00 | 7.560.000,00 | 9.289.728,00 | 151.331.997,27 | 22.664.690,94 | 3.317.760,00 | 0,00 |
| TIDAK_LANGSUNG | 4.515.000,00 | 37.926.000,00 | 0,00 | 3.010.000,00 | 3.010.000,00 | 3.698.688,00 | 47.644.688,00 | 6.772.500,00 | 1.320.960,00 | 0,00 |
| STAF_PABRIK | 8.400.000,00 | 50.400.000,00 | 0,00 | 4.200.000,00 | 4.200.000,00 | 5.160.960,00 | 63.960.960,00 | 9.000.000,00 | 1.843.200,00 | 0,00 |
| JUAL | 6.300.000,00 | 50.400.000,00 | 0,00 | 4.200.000,00 | 4.200.000,00 | 5.160.960,00 | 63.960.960,00 | 9.000.000,00 | 1.843.200,00 | 0,00 |
| UMUM | 10.500.000,00 | 73.500.000,00 | 0,00 | 6.125.000,00 | 6.125.000,00 | 7.456.400,00 | 93.206.400,00 | 13.125.000,00 | 2.663.000,00 | 0,00 |

Upah harian = jam orang penggilingan 193,924291 × 22.000 × 1,05 = 4.479.651,13; borongan = ton keluar pengemasan 862,880691 × 25.000 × 1,05 = 22.650.618,15; shift tambahan 0,00.

**Overhead (K-29..K-32) dan energi (K-28).**
| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap terserap | Menganggur |
|---|---|---|---|---|---|
| SDM tidak langsung | 47.644.688,00 | 9.528.937,60 | 38.115.750,40 | 38.115.750,40 | 0,00 |
| staf pabrik | 63.960.960,00 | 0,00 | 63.960.960,00 | 63.960.960,00 | 0,00 |
| penyusutan pabrik | 73.593.035,22 | 0,00 | 73.593.035,22 | 73.593.035,22 | 0,00 |
| listrik pabrik | 20.200.500,00 | 12.120.300,00 | 8.080.200,00 | 8.080.200,00 | 0,00 |
| air dan utilitas | 5.050.125,00 | 2.525.062,50 | 2.525.062,50 | 2.525.062,50 | 0,00 |
| pemeliharaan mesin | 15.150.375,00 | 6.060.150,00 | 9.090.225,00 | 9.090.225,00 | 0,00 |
| pemeliharaan bangunan | 5.050.125,00 | 0,00 | 5.050.125,00 | 5.050.125,00 | 0,00 |
| rumah tangga pabrik | 4.040.100,00 | 0,00 | 4.040.100,00 | 4.040.100,00 | 0,00 |
| mutu dan sanitasi | 10.100.250,00 | 3.030.075,00 | 7.070.175,00 | 7.070.175,00 | 0,00 |
| asuransi pabrik | 4.040.100,00 | 0,00 | 4.040.100,00 | 4.040.100,00 | 0,00 |

Penyusutan pabrik = mesin + pengering + hak guna gudang = 73.593.035,22. Beban kapasitas menganggur = **0,00**. Bagian mengikuti kegiatan: listrik pabrik 25.000 × 693,432393 × 1,010025 = 17.509.601,31; air dan utilitas 3.000 × 693,432393 × 1,010025 = 2.101.152,16; pemeliharaan mesin 15.000 × 693,432393 × 1,010025 = 10.505.760,79 (jumlah 30.116.514,26).

**Biaya produk, WIP, barang jadi (K-33..K-35).**
| Produk | Bahan | Upah langsung | Energi | Overhead (alokasi + gerak) | Kredit ikutan | Biaya produksi | WIP akhir | Biaya selesai | Biaya per ton | Beban pokok | Afkir | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pakan unggas | 3.686.973.727,22 | 89.379.049,65 | 32.769.361,71 | 149.799.577,38 + 18.544.934,18 = 168.344.511,56 | 7.199.049,95 | 3.970.267.600,18 | 3.970.267.600,18 × 0,5 ÷ 28 = 70.897.635,72 | 3.967.478.382,64 | (588.051.556,96 + 3.967.478.382,64) ÷ (80,6452 + 537,3733) = 7.371.187,81 | 500 × 7.371.187,81 = 3.685.593.903,86 | 1.188.901,26 | 868.747.134,48 |
| pakan ruminansia | 1.179.674.406,43 | 29.645.745,77 | 9.976.891,28 | 49.784.994,18 + 6.068.143,17 = 55.853.137,34 | 2.991.937,18 | 1.272.158.243,64 | 1.272.158.243,64 × 0,5 ÷ 28 = 22.717.111,49 | 1.270.045.433,52 | (222.793.783,62 + 1.270.045.433,52) ÷ (31,9355 + 178,1284) = 7.106.596,72 | 165 × 7.106.596,72 = 1.172.588.459,38 | 453.905,21 | 319.796.852,56 |
| pakan akuakultur | 1.169.615.496,25 | 32.307.201,85 | 14.554.626,30 | 49.245.686,66 + 5.503.436,91 = 54.749.123,57 | 1.486.847,19 | 1.269.739.600,79 | 1.269.739.600,79 × 0,5 ÷ 28 = 22.673.921,44 | 1.266.354.251,07 | (345.436.688,00 + 1.266.354.251,07) ÷ (40,3226 + 147,379) = 8.586.985,02 | 125 × 8.586.985,02 = 1.073.373.128,06 | 1.731.246,98 | 536.686.564,03 |

**Laba rugi (K-100).**
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| pakan unggas | peternak mitra | 250 × 8.300.000 = 2.075.000.000,00 | 41.500.000,00 | 10.375.000,00 | 0,00 | 2.023.125.000,00 |
| pakan unggas | distributor dan toko pakan | 185 × 8.700.000 = 1.609.500.000,00 | 80.475.000,00 | 0,00 | 4.587.075,00 | 1.524.437.925,00 |
| pakan unggas | peternak mandiri | 65 × 8.900.000 = 578.500.000,00 | 0,00 | 0,00 | 0,00 | 578.500.000,00 |
| pakan ruminansia | distributor dan toko pakan | 105 × 7.500.000 = 787.500.000,00 | 39.375.000,00 | 0,00 | 2.244.375,00 | 745.880.625,00 |
| pakan ruminansia | peternak mandiri | 60 × 7.700.000 = 462.000.000,00 | 0,00 | 0,00 | 0,00 | 462.000.000,00 |
| pakan akuakultur | peternak mitra | 50 × 11.500.000 = 575.000.000,00 | 11.500.000,00 | 2.875.000,00 | 0,00 | 560.625.000,00 |
| pakan akuakultur | distributor dan toko pakan | 60 × 12.000.000 = 720.000.000,00 | 36.000.000,00 | 0,00 | 2.052.000,00 | 681.948.000,00 |
| pakan akuakultur | peternak mandiri | 15 × 12.400.000 = 186.000.000,00 | 0,00 | 0,00 | 0,00 | 186.000.000,00 |

| Pos | Hitungan | Nilai |
|---|---|---|
| Pendapatan bersih | neto produk 6.762.516.550,00 + produk ikutan 12.319.069,93 | 6.774.835.619,93 |
| Beban pokok penjualan | produk 5.931.555.491,29 + menganggur 0,00 + afkir 3.374.053,45 + ikutan 11.080.588,16 | 5.946.010.132,90 |
| Laba kotor |  | 828.825.487,04 |
| Beban penjualan | kirim 110.000.000,00 + komisi 29.522.665,50 + promosi 30.300.750,00 + SDM JUAL 63.960.960,00 + penyusutan JUAL 8.125.000,00 + kerugian piutang (68.323.927,65 − 73.145.925,00) -4.821.997,35 + olah ikutan 1.231.906,99 | 238.319.285,15 |
| Beban umum | beban umum tunai 32.825.812,50 + SDM UMUM 93.206.400,00 + penyusutan UMUM 2.222.222,22 + imbalan 7.000.000,00 + amortisasi dibayar di muka 4.500.000,00 | 139.754.434,72 |
| Lain-lain | laba pelepasan 0,00 + lain-lain 3.000.000,00 | 3.000.000,00 |
| Laba usaha |  | 453.751.767,17 |
| Penyusutan total | aset tetap + hak guna | 83.940.257,44 |
| EBITDA |  | 537.692.024,60 |
| Beban keuangan bersih | bunga KI 2.950.000.000,00 × 0,12 ÷ 12 = 29.500.000,00 + bunga RK 0,00 × 0,15 ÷ 12 = 0,00 + bunga sewa 0,00 − pendapatan bunga 800.000,00 | 28.700.000,00 |
| Laba sebelum pajak |  | 425.051.767,17 |
| PPh tahun berjalan | max(0; LSP kumulatif + koreksi kumulatif = 1.059.079.928,65) × 0,22 | 232.997.584,30 |
| Beban pajak kini | PPh tahun berjalan − bulan lalu | 94.611.388,78 |
| Laba bersih = laba komprehensif |  | 330.440.378,39 |

**Pajak dan modal kerja (K-80..K-96).**
| Pos | Hitungan | Nilai |
|---|---|---|
| PPN keluaran | (neto kanal 6.762.516.550,00 + ikutan 12.319.069,93) × 0,11 | 745.231.918,19 |
| Dasar pembelian non-bahan | beban umum 32.825.812,50 + overhead tunai 93.748.089,26 + energi 57.300.879,29 + kirim 110.000.000,00 + promosi 30.300.750,00 + olah ikutan 1.231.906,99 | 325.407.438,05 |
| PPN masukan | (bahan 7.627.713.164,18 + non-bahan 325.407.438,05 + capex 200.000.000,00) × 0,11 × 0,9 | 807.158.939,62 |
| Setoran PPN | kurang bayar bulan lalu max(0; 268.874.891,91) | 268.874.891,91 |
| Saldo PPN (bertanda) | 268.874.891,91 + 745.231.918,19 − 807.158.939,62 − 268.874.891,91 | -61.927.021,43 |
| Utang PPh (bertanda) | 78.386.195,53 + 94.611.388,78 − PPh 25 60.000.000,00 | 112.997.584,30 |
| Piutang | 2.583.750.000,00 × (1 + 1 × 0,11) × 30 ÷ 28 + 2.952.266.550,00 × (1 + 1 × 0,11) × 21 ÷ 28 + 1.226.500.000,00 × (1 + 1 × 0,11) × 3 ÷ 28 | 5.676.444.760,02 |
| Cadangan kerugian |  | 68.323.927,65 |
| Persediaan | bahan 6.503.472.130,49 + WIP 116.288.668,65 + jadi 1.725.230.551,07 + ikutan 2.472.725,82 | 8.347.464.076,04 |
| Biaya dibayar di muka | 49.500.000,00 + 0,00 − 4.500.000,00 | 45.000.000,00 |
| Aset modal kerja | piutang − cadangan + persediaan + dibayar di muka | 14.000.584.908,40 |
| Utang usaha bahan | 7.627.713.164,18 × (1 + 0,11 × 0,9) × 20 ÷ 28 | 5.987.754.833,88 |
| Utang lain-lain | 325.407.438,05 × (1 + 0,11 × 0,9) × 20 ÷ 28 | 255.444.838,87 |
| Akrual | (32.825.812,50 + 93.748.089,26 + 57.300.879,29) × 5 ÷ 28 | 32.834.782,33 |
| Utang THR / gaji / BPJS / bonus | 245.190.000,00 / 60.562.190,94 / 10.988.120,00 / 50.190.000,00 | 366.930.310,94 |
| Liabilitas imbalan kerja | 327.000.000,00 + 7.000.000,00 − pesangon 10.000.000,00 | 324.000.000,00 |
| Liabilitas modal kerja | termasuk saldo PPN dan utang PPh bertanda | 7.018.035.328,90 |

**Aset tetap, sewa, arus kas, neraca (K-60..K-72, K-102, K-103).**
| Aset | Harga akhir | Akumulasi akhir | AdP akhir | Penyusutan | Capex | Laba lepas |
|---|---|---|---|---|---|---|
| hammer mill dan pellet mill | 6.000.000.000,00 | 2.066.666.666,67 | 0,00 | 33.333.333,33 | 0,00 | 0,00 |
| pengering jagung baru | 600.000.000,00 | 4.500.000,00 | 0,00 | 4.500.000,00 | 200.000.000,00 | 0,00 |
| truk pengiriman pakan | 900.000.000,00 | 366.250.000,00 | 0,00 | 8.125.000,00 | 0,00 | 0,00 |
| peralatan kantor | 80.000.000,00 | 44.444.444,44 | 0,00 | 2.222.222,22 | 0,00 | 0,00 |

Sewa: nilai kini = 858.232.845,21 (anuitas di muka); tambah 858.232.845,21, bunga 0,00, bayar 40.000.000,00, liabilitas akhir 818.232.845,21, penyusutan hak guna 35.759.701,88, aset hak guna akhir 822.473.143,32.

| Pos | Hitungan | Nilai |
|---|---|---|
| Arus kas operasi | laba bersih 330.440.378,39 + penyusutan 83.940.257,44 − laba lepas 0,00 − kenaikan aset MK (14.000.584.908,40 − 12.248.457.244,62) + kenaikan liabilitas MK (7.018.035.328,90 − 5.169.916.065,61) | 510.372.235,33 |
| Arus kas investasi | hasil lepas 0,00 − capex 200.000.000,00 | -200.000.000,00 |
| Pendanaan sebelum revolver | − angsuran 50.000.000,00 − pokok sewa 40.000.000,00 − dividen 0,00 | -90.000.000,00 |
| Kas sebelum revolver | 2.010.631.342,50 + 510.372.235,33 + -200.000.000,00 + -90.000.000,00 | 2.231.003.577,84 |
| Penarikan (pelunasan) revolver | kas minimum 800.000.000, saldo RK awal 0,00 | 0,00 |
| Arus kas pendanaan |  | -90.000.000,00 |
| Arus kas bersih |  | 220.372.235,33 |
| Kas akhir | (cek metode langsung: 2.231.003.577,84) | 2.231.003.577,84 |
| Jumlah aset | kas + MK 14.000.584.908,40 + aset tetap neto 5.098.138.888,89 + AdP 0,00 + hak guna 822.473.143,32 | 22.152.200.518,46 |
| Jumlah liabilitas | MK 7.018.035.328,90 + KI 2.900.000.000,00 + RK 0,00 + sewa 818.232.845,21 | 10.736.268.174,11 |
| Ekuitas | modal 5.000.000.000,00 + saldo laba (6.085.491.965,96 + 330.440.378,39 − 0,00) 6.415.932.344,35 | 11.415.932.344,35 |
| Aset − liabilitas − ekuitas |  | 0,00 |

### Maret 2027 (2027-03)

**Rencana produksi dan alur massa (K-23, K-21).**
| Produk | Stok awal | Jual | Target stok | Dihapus | Produksi | Stok akhir |
|---|---|---|---|---|---|---|
| pakan unggas | 117,8571 | 660 | 660 × 5 ÷ 31 = 106,4516 | 117,8571 × 0,002 = 0,2357 | 660 + 106,4516 + 0,2357 − 117,8571 = **648,830184** | 106,4516 |
| pakan ruminansia | 45 | 210 | 210 × 6 ÷ 31 = 40,6452 | 45 × 0,002 = 0,09 | 210 + 40,6452 + 0,09 − 45 = **205,735161** | 40,6452 |
| pakan akuakultur | 62,5 | 175 | 175 × 10 ÷ 31 = 56,4516 | 62,5 × 0,005 = 0,3125 | 175 + 56,4516 + 0,3125 − 62,5 = **169,264113** | 56,4516 |

| Produk | Masuk penggilingan | Masuk pencampuran | Masuk pelet dan pendinginan | Masuk pengemasan | Debu terbentuk |
|---|---|---|---|---|---|
| pakan unggas | 670,695156 | 662,646814 | 661,32152 | 653,385662 | 670,6952 × 0,008 = 5,365561 |
| pakan ruminansia | 213,310799 | 210,111137 | 209,480803 | 207,385995 | 213,3108 × 0,01 = 2,133108 |
| pakan akuakultur | 175,682806 | 173,925978 | 173,578126 | 170,45372 | 175,6828 × 0,006 = 1,054097 |

Masuk tahap s = produksi ÷ hasil kali rendemen tahap s sampai pengemasan.

**Kapasitas (K-20, K-22, K-22a, K-31).**
| Tahap | Jam tersedia | Jam mesin | Utilisasi | Jam orang | Shift dibuka |
|---|---|---|---|---|---|
| penggilingan | 26 × 2 × 8 × 1 × (1 − 0,05) = 395,2 | 110,86308 | 0,28052399 | 229,506033 | 0 |
| pencampuran | 26 × 2 × 8 × 1 × (1 − 0,05) = 395,2 | 174,447321 | 0,44141529 | 270,367281 | 0 |
| pelet dan pendinginan | 26 × 2 × 8 × 1 × (1 − 0,08) = 382,72 | 348,126817 | 0,90961229 | 435,109993 | 0 |
| pengemasan | 26 × 2 × 8 × 1 × (1 − 0,04) = 399,36 | 189,029642 | 0,47333144 | 979,238956 | 0 |

Utilisasi penentu = 0,90961229 (pelet dan pendinginan); faktor serap = min(1; 0,90961229 ÷ 0,85) = **1**. Jam mesin per produk: pakan unggas 515,560577; pakan ruminansia 161,372908; pakan akuakultur 145,533375 (jumlah 822,466861). Jam orang per produk: pakan unggas 1152,376439; pakan ruminansia 365,629661; pakan akuakultur 396,216163 (jumlah 1914,222262).

**Produk ikutan (K-23a, K-23b, K-15).**
NRV = 1.700.000 × (1 − 0,1) = 1.530.000,00. Terbentuk 8,552766 ton; nilai masuk = 8,552766 × 1.530.000,00 = 13.085.732,09. Target stok = 8,552766 × 5 ÷ 31 = 1,379478; terjual = 1,52728 + 8,552766 − 1,379478 = 8,700567 ton. Rata-rata = (2.472.725,82 + 13.085.732,09) ÷ (1,52728 + 8,552766) = 1.543.490,81; beban pokok = 13.429.245,68; pendapatan = 8,700567 × 1.700.000 = 14.790.964,46; biaya olah dan jual = 1.479.096,45; saldo akhir 2.129.212,23. Kredit per produk: pakan unggas 8.209.308,71; pakan ruminansia 3.263.655,22; pakan akuakultur 1.612.768,16.

**Bahan (K-24..K-27).**
| Bahan | Pakai | Target stok | Beli (satuan) | Harga | Beli Rp | Rata-rata | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| jagung dan bahan kasar | 567,596865 | 567,5969 × 30 ÷ 31 = 549,2873 | 508,744655 | 4.852.631,5789 | 2.468.750.380,32 | (3.261.118.122,55 + 2.468.750.380,32) ÷ (608,1395 + 508,7447) = 5.130.226,3401 | 2.911.900.386,70 | 2.817.968.116,16 |
| bungkil dan sumber protein | 429,843433 | 429,8434 × 20 ÷ 31 = 277,3183 | 400,130754 | 7.600.000,0000 | 3.040.993.727,84 | (2.330.539.011,62 + 3.040.993.727,84) ÷ (307,031 + 400,1308) = 7.595.903,6677 | 3.265.049.312,22 | 2.106.483.427,24 |
| premix dan aditif | 33,986538 | 33,9865 × 30 ÷ 31 = 32,8902 | 30,462588 | 22.000.000,0000 | 670.176.932,39 | (801.111.243,09 + 670.176.932,39) ÷ (36,4141 + 30,4626) = 22.000.000,0000 | 747.703.826,88 | 723.584.348,60 |
| karung | 22960,778449 | 22960,7784 × 30 ÷ 31 = 22220,1082 | 20580,052573 | 4.500,0000 | 92.610.236,58 | (110.703.753,24 + 92.610.236,58) ÷ (24600,8341 + 20580,0526) = 4.500,0000 | 103.323.503,02 | 99.990.486,80 |

Pakai formula = masuk penggilingan × porsi × (1 − fines) × (1 + dosing); pakai karung = produksi × karung per ton × (1 + dosing).

**SDM (K-51..K-56).**
| Kelompok | Dasar upah | Gaji | Upah harian + borongan | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | THR dibayar |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.040.000,00 | 99.792.000,00 | 32.177.112,64 | 7.560.000,00 | 7.560.000,00 | 9.289.728,00 | 156.378.840,64 | 21.285.340,75 | 2.996.686,45 | 72.680.000,00 |
| TIDAK_LANGSUNG | 4.515.000,00 | 37.926.000,00 | 0,00 | 3.010.000,00 | 3.010.000,00 | 3.698.688,00 | 47.644.688,00 | 6.117.096,77 | 1.193.125,16 | 30.030.000,00 |
| STAF_PABRIK | 8.400.000,00 | 50.400.000,00 | 0,00 | 4.200.000,00 | 4.200.000,00 | 5.160.960,00 | 63.960.960,00 | 8.129.032,26 | 1.664.825,81 | 48.600.000,00 |
| JUAL | 6.300.000,00 | 50.400.000,00 | 0,00 | 4.200.000,00 | 4.200.000,00 | 5.160.960,00 | 63.960.960,00 | 8.129.032,26 | 1.664.825,81 | 48.600.000,00 |
| UMUM | 10.500.000,00 | 73.500.000,00 | 0,00 | 6.125.000,00 | 6.125.000,00 | 7.456.400,00 | 93.206.400,00 | 11.854.838,71 | 2.405.290,32 | 70.375.000,00 |

Upah harian = jam orang penggilingan 229,506033 × 22.000 × 1,05 = 5.301.589,36; borongan = ton keluar pengemasan 1023,829459 × 25.000 × 1,05 = 26.875.523,29; shift tambahan 0,00.

**Overhead (K-29..K-32) dan energi (K-28).**
| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap terserap | Menganggur |
|---|---|---|---|---|---|
| SDM tidak langsung | 47.644.688,00 | 9.528.937,60 | 38.115.750,40 | 38.115.750,40 | 0,00 |
| staf pabrik | 63.960.960,00 | 0,00 | 63.960.960,00 | 63.960.960,00 | 0,00 |
| penyusutan pabrik | 73.593.035,22 | 0,00 | 73.593.035,22 | 73.593.035,22 | 0,00 |
| listrik pabrik | 20.301.502,50 | 12.180.901,50 | 8.120.601,00 | 8.120.601,00 | 0,00 |
| air dan utilitas | 5.075.375,62 | 2.537.687,81 | 2.537.687,81 | 2.537.687,81 | 0,00 |
| pemeliharaan mesin | 15.226.126,88 | 6.090.450,75 | 9.135.676,12 | 9.135.676,12 | 0,00 |
| pemeliharaan bangunan | 5.075.375,62 | 0,00 | 5.075.375,62 | 5.075.375,62 | 0,00 |
| rumah tangga pabrik | 4.060.300,50 | 0,00 | 4.060.300,50 | 4.060.300,50 | 0,00 |
| mutu dan sanitasi | 10.150.751,25 | 3.045.225,38 | 7.105.525,88 | 7.105.525,88 | 0,00 |
| asuransi pabrik | 4.060.300,50 | 0,00 | 4.060.300,50 | 4.060.300,50 | 0,00 |

Penyusutan pabrik = mesin + pengering + hak guna gudang = 73.593.035,22. Beban kapasitas menganggur = **0,00**. Bagian mengikuti kegiatan: listrik pabrik 25.000 × 822,466861 × 1,015075125 = 20.871.641,29; air dan utilitas 3.000 × 822,466861 × 1,015075125 = 2.504.596,95; pemeliharaan mesin 15.000 × 822,466861 × 1,015075125 = 12.522.984,77 (jumlah 35.899.223,01).

**Biaya produk, WIP, barang jadi (K-33..K-35).**
| Produk | Bahan | Upah langsung | Energi | Overhead (alokasi + gerak) | Kredit ikutan | Biaya produksi | WIP akhir | Biaya selesai | Biaya per ton | Beban pokok | Afkir | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| pakan unggas | 4.365.160.870,86 | 94.141.257,80 | 39.763.905,04 | 152.730.884,61 + 22.503.306,84 = 175.234.191,45 | 8.209.308,71 | 4.666.090.916,44 | 4.666.090.916,44 × 0,5 ÷ 31 = 75.259.530,91 | 4.661.729.021,25 | (868.747.134,48 + 4.661.729.021,25) ÷ (117,8571 + 648,8302) = 7.213.470,16 | 660 × 7.213.470,16 = 4.760.890.304,74 | 1.700.317,97 | 767.885.533,02 |
| pakan ruminansia | 1.330.725.430,00 | 29.869.437,62 | 11.580.750,02 | 48.604.198,29 + 7.043.641,87 = 55.647.840,16 | 3.263.655,22 | 1.424.559.802,57 | 1.424.559.802,57 × 0,5 ÷ 31 = 22.976.771,01 | 1.424.300.143,06 | (319.796.852,56 + 1.424.300.143,06) ÷ (45 + 205,7352) = 6.955.933,05 | 210 × 6.955.933,05 = 1.460.745.940,84 | 626.033,97 | 282.725.020,81 |
| pakan akuakultur | 1.332.090.727,97 | 32.368.145,23 | 16.799.498,22 | 47.813.333,20 + 6.352.274,30 = 54.165.607,50 | 1.612.768,16 | 1.433.811.210,75 | 1.433.811.210,75 × 0,5 ÷ 31 = 23.125.987,27 | 1.433.359.144,93 | (536.686.564,03 + 1.433.359.144,93) ÷ (62,5 + 169,2641) = 8.500.218,97 | 175 × 8.500.218,97 = 1.487.538.319,67 | 2.656.318,43 | 479.851.070,86 |

**Laba rugi (K-100).**
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| pakan unggas | peternak mitra | 330 × 8.300.000 = 2.739.000.000,00 | 54.780.000,00 | 13.695.000,00 | 0,00 | 2.670.525.000,00 |
| pakan unggas | distributor dan toko pakan | 240 × 8.700.000 = 2.088.000.000,00 | 104.400.000,00 | 0,00 | 5.950.800,00 | 1.977.649.200,00 |
| pakan unggas | peternak mandiri | 90 × 8.900.000 = 801.000.000,00 | 0,00 | 0,00 | 0,00 | 801.000.000,00 |
| pakan ruminansia | distributor dan toko pakan | 130 × 7.500.000 = 975.000.000,00 | 48.750.000,00 | 0,00 | 2.778.750,00 | 923.471.250,00 |
| pakan ruminansia | peternak mandiri | 80 × 7.700.000 = 616.000.000,00 | 0,00 | 0,00 | 0,00 | 616.000.000,00 |
| pakan akuakultur | peternak mitra | 70 × 11.500.000 = 805.000.000,00 | 16.100.000,00 | 4.025.000,00 | 0,00 | 784.875.000,00 |
| pakan akuakultur | distributor dan toko pakan | 80 × 12.000.000 = 960.000.000,00 | 48.000.000,00 | 0,00 | 2.736.000,00 | 909.264.000,00 |
| pakan akuakultur | peternak mandiri | 25 × 12.400.000 = 310.000.000,00 | 0,00 | 0,00 | 0,00 | 310.000.000,00 |

| Pos | Hitungan | Nilai |
|---|---|---|
| Pendapatan bersih | neto produk 8.992.784.450,00 + produk ikutan 14.790.964,46 | 9.007.575.414,46 |
| Beban pokok penjualan | produk 7.709.174.565,24 + menganggur 0,00 + afkir 4.982.670,37 + ikutan 13.429.245,68 | 7.727.586.481,30 |
| Laba kotor |  | 1.279.988.933,16 |
| Beban penjualan | kirim 144.750.000,00 + komisi 38.103.844,50 + promosi 30.452.253,75 + SDM JUAL 63.960.960,00 + penyusutan JUAL 0,00 + kerugian piutang (81.022.699,13 − 68.323.927,65) 12.698.771,48 + olah ikutan 1.479.096,45 | 291.444.926,17 |
| Beban umum | beban umum tunai 32.989.941,56 + SDM UMUM 93.206.400,00 + penyusutan UMUM 2.222.222,22 + imbalan 7.000.000,00 + amortisasi dibayar di muka 4.500.000,00 | 139.918.563,78 |
| Lain-lain | laba pelepasan 6.250.000,00 + lain-lain 0,00 | 6.250.000,00 |
| Laba usaha |  | 854.875.443,20 |
| Penyusutan total | aset tetap + hak guna | 75.815.257,44 |
| EBITDA |  | 930.690.700,64 |
| Beban keuangan bersih | bunga KI 2.900.000.000,00 × 0,12 ÷ 12 = 29.000.000,00 + bunga RK 0,00 × 0,15 ÷ 12 = 0,00 + bunga sewa 8.182.328,45 − pendapatan bunga 800.000,00 | 36.382.328,45 |
| Laba sebelum pajak |  | 818.493.114,75 |
| PPh tahun berjalan | max(0; LSP kumulatif + koreksi kumulatif = 1.882.573.043,40) × 0,22 | 414.166.069,55 |
| Beban pajak kini | PPh tahun berjalan − bulan lalu | 181.168.485,24 |
| Laba bersih = laba komprehensif |  | 637.324.629,50 |

**Pajak dan modal kerja (K-80..K-96).**
| Pos | Hitungan | Nilai |
|---|---|---|
| PPN keluaran | (neto kanal 8.992.784.450,00 + ikutan 14.790.964,46) × 0,11 | 990.833.295,59 |
| Dasar pembelian non-bahan | beban umum 32.989.941,56 + overhead tunai 99.848.955,89 + energi 68.144.153,28 + kirim 144.750.000,00 + promosi 30.452.253,75 + olah ikutan 1.479.096,45 | 377.664.400,92 |
| PPN masukan | (bahan 6.272.531.277,13 + non-bahan 377.664.400,92 + capex 0,00) × 0,11 × 0,9 | 658.369.372,13 |
| Setoran PPN | kurang bayar bulan lalu max(0; -61.927.021,43) | 0,00 |
| Saldo PPN (bertanda) | -61.927.021,43 + 990.833.295,59 − 658.369.372,13 − 0,00 | 270.536.902,03 |
| Utang PPh (bertanda) | 112.997.584,30 + 181.168.485,24 − PPh 25 60.000.000,00 | 234.166.069,55 |
| Piutang | 3.455.400.000,00 × (1 + 1 × 0,11) × 30 ÷ 31 + 3.810.384.450,00 × (1 + 1 × 0,11) × 21 ÷ 31 + 1.727.000.000,00 × (1 + 1 × 0,11) × 3 ÷ 31 | 6.762.444.888,05 |
| Cadangan kerugian |  | 81.022.699,13 |
| Persediaan | bahan 5.748.026.378,80 + WIP 121.362.289,19 + jadi 1.530.461.624,69 + ikutan 2.129.212,23 | 7.401.979.504,90 |
| Biaya dibayar di muka | 45.000.000,00 + 0,00 − 4.500.000,00 | 40.500.000,00 |
| Aset modal kerja | piutang − cadangan + persediaan + dibayar di muka | 14.123.901.693,82 |
| Utang usaha bahan | 6.272.531.277,13 × (1 + 0,11 × 0,9) × 20 ÷ 31 | 4.447.427.015,21 |
| Utang lain-lain | 377.664.400,92 × (1 + 0,11 × 0,9) × 20 ÷ 31 | 267.776.242,98 |
| Akrual | (32.989.941,56 + 99.848.955,89 + 68.144.153,28) × 5 ÷ 31 | 32.416.621,09 |
| Utang THR / gaji / BPJS / bonus | 0,00 / 55.515.340,75 / 9.924.753,55 / 75.285.000,00 | 140.725.094,30 |
| Liabilitas imbalan kerja | 324.000.000,00 + 7.000.000,00 − pesangon 0,00 | 331.000.000,00 |
| Liabilitas modal kerja | termasuk saldo PPN dan utang PPh bertanda | 5.724.047.945,15 |

**Aset tetap, sewa, arus kas, neraca (K-60..K-72, K-102, K-103).**
| Aset | Harga akhir | Akumulasi akhir | AdP akhir | Penyusutan | Capex | Laba lepas |
|---|---|---|---|---|---|---|
| hammer mill dan pellet mill | 6.000.000.000,00 | 2.100.000.000,00 | 0,00 | 33.333.333,33 | 0,00 | 0,00 |
| pengering jagung baru | 600.000.000,00 | 9.000.000,00 | 0,00 | 4.500.000,00 | 0,00 | 0,00 |
| truk pengiriman pakan | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 6.250.000,00 |
| peralatan kantor | 80.000.000,00 | 46.666.666,67 | 0,00 | 2.222.222,22 | 0,00 | 0,00 |

Sewa: nilai kini = 858.232.845,21 (anuitas di muka); tambah 0,00, bunga 8.182.328,45, bayar 40.000.000,00, liabilitas akhir 786.415.173,66, penyusutan hak guna 35.759.701,88, aset hak guna akhir 786.713.441,44.

| Pos | Hitungan | Nilai |
|---|---|---|
| Arus kas operasi | laba bersih 637.324.629,50 + penyusutan 75.815.257,44 − laba lepas 6.250.000,00 − kenaikan aset MK (14.123.901.693,82 − 14.000.584.908,40) + kenaikan liabilitas MK (5.724.047.945,15 − 7.018.035.328,90) | -710.414.282,22 |
| Arus kas investasi | hasil lepas 540.000.000,00 − capex 0,00 | 540.000.000,00 |
| Pendanaan sebelum revolver | − angsuran 50.000.000,00 − pokok sewa 31.817.671,55 − dividen 500.000.000,00 | -581.817.671,55 |
| Kas sebelum revolver | 2.231.003.577,84 + -710.414.282,22 + 540.000.000,00 + -581.817.671,55 | 1.478.771.624,07 |
| Penarikan (pelunasan) revolver | kas minimum 800.000.000, saldo RK awal 0,00 | 0,00 |
| Arus kas pendanaan |  | -581.817.671,55 |
| Arus kas bersih |  | -752.231.953,77 |
| Kas akhir | (cek metode langsung: 1.478.771.624,07) | 1.478.771.624,07 |
| Jumlah aset | kas + MK 14.123.901.693,82 + aset tetap neto 4.524.333.333,33 + AdP 0,00 + hak guna 786.713.441,44 | 20.913.720.092,66 |
| Jumlah liabilitas | MK 5.724.047.945,15 + KI 2.850.000.000,00 + RK 0,00 + sewa 786.415.173,66 | 9.360.463.118,81 |
| Ekuitas | modal 5.000.000.000,00 + saldo laba (6.415.932.344,35 + 637.324.629,50 − 500.000.000,00) 6.553.256.973,85 | 11.553.256.973,85 |
| Aset − liabilitas − ekuitas |  | 0,00 |

## 4. Ringkasan kunci (dibulatkan, `kunci.csv`)

| Pos | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| L1.13.PPH_YTD | 138.386.196 | 232.997.584 | 414.166.070 |
| L1.13.PPH | 138.386.196 | 94.611.389 | 181.168.485 |
| L1.13.PAJAK_TANGGUHAN | 0 | 0 | 0 |
| L1.13.UTANG_PPH | 78.386.196 | 112.997.584 | 234.166.070 |
| L1.13.PPH_FINAL | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | 888.702.321 | 745.231.918 | 990.833.296 |
| L1.13.DASAR_BELI_LAIN | 349.239.744 | 325.407.438 | 377.664.401 |
| L1.13.PPN_MASUKAN | 619.827.429 | 807.158.940 | 658.369.372 |
| L1.13.SETOR_PPN | 120.000.000 | 268.874.892 | 0 |
| L1.13.SALDO_PPN | 268.874.892 | -61.927.021 | 270.536.902 |
| L1.13.OCI_UKUR_ULANG | 0 | 0 | 0 |
| L1.13.OCI_LINDUNG | 0 | 0 | 0 |
| L1.13.OCI | 0 | 0 | 0 |
| L1.13.AKUM_OCI | 0 | 0 | 0 |
| L1.13.MODAL | 5.000.000.000 | 5.000.000.000 | 5.000.000.000 |
| L1.13.SALDO_LABA | 6.085.491.966 | 6.415.932.344 | 6.553.256.974 |
| L1.15.PENDAPATAN | 8.079.112.007 | 6.774.835.620 | 9.007.575.414 |
| L1.15.HPP | 7.009.729.387 | 5.946.010.133 | 7.727.586.481 |
| L1.15.LABA_KOTOR | 1.069.382.620 | 828.825.487 | 1.279.988.933 |
| L1.15.BEBAN_JUAL | 270.313.337 | 238.319.285 | 291.444.926 |
| L1.15.BEBAN_UMUM | 139.591.122 | 139.754.435 | 139.918.564 |
| L1.15.LAIN | 0 | 3.000.000 | 6.250.000 |
| L1.15.EBIT | 659.478.161 | 453.751.767 | 854.875.443 |
| L1.15.PENY_TOTAL | 43.680.556 | 83.940.257 | 75.815.257 |
| L1.15.EBITDA | 703.158.717 | 537.692.025 | 930.690.701 |
| L1.15.KEUANGAN | 35.450.000 | 28.700.000 | 36.382.328 |
| L1.15.LSP | 624.028.161 | 425.051.767 | 818.493.115 |
| L1.15.LABA_BERSIH | 485.641.966 | 330.440.378 | 637.324.630 |
| L1.15.LABA_KOMPREHENSIF | 485.641.966 | 330.440.378 | 637.324.630 |
| L1.15.KAS | 2.010.631.343 | 2.231.003.578 | 1.478.771.624 |
| L1.15.MK_ASET | 12.248.457.245 | 14.000.584.908 | 14.123.901.694 |
| L1.15.MK_LIAB | 5.169.916.066 | 7.018.035.329 | 5.724.047.945 |
| L1.15.TOTAL_ASET | 19.205.408.032 | 22.152.200.518 | 20.913.720.093 |
| L1.15.TOTAL_LIAB | 8.119.916.066 | 10.736.268.174 | 9.360.463.119 |
| L1.15.EKUITAS | 11.085.491.966 | 11.415.932.344 | 11.553.256.974 |
| L1.15.AK_OPERASI | 1.460.631.343 | 510.372.235 | -710.414.282 |
| L1.15.AK_INVESTASI | -400.000.000 | -200.000.000 | 540.000.000 |
| L1.15.AK_PENDANAAN_DASAR | -50.000.000 | -90.000.000 | -581.817.672 |
| L1.15.AK_PENDANAAN | -550.000.000 | -90.000.000 | -581.817.672 |
| L1.15.ARUS_KAS_BERSIH | 510.631.343 | 220.372.235 | -752.231.954 |

## 5. Akun TB biaya konversi yang diserap (Revisi 11, bagian O)

BIAYA_DISERAP = − (upah langsung K-33 + energi proses K-28 + overhead per produk K-32 dan K-29a), semua produk, dasar produksi bulan itu, kumulatif sejak Januari tanpa saldo pembuka. Tidak termasuk bahan, kredit produk ikutan, kapasitas menganggur, dan saldo barang dalam proses.

**2027-01**

| Produk | Upah langsung | Energi proses | Alokasi pool | Mengikuti kegiatan | Biaya konversi |
|---|---|---|---|---|---|
| pakan unggas | 93.458.845,20 | 35.244.084,58 | 127.211.039,46 | 19.945.436,67 | 275.859.405,90 |
| pakan ruminansia | 29.304.744,72 | 10.143.886,40 | 40.140.828,79 | 6.169.712,91 | 85.759.172,82 |
| pakan akuakultur | 29.810.181,89 | 13.813.378,58 | 37.750.823,36 | 5.223.154,21 | 86.597.538,05 |
| Jumlah | 152.573.771,81 | 59.201.349,56 | 205.102.691,62 | 31.338.303,79 | 448.216.116,77 |

Pemeriksaan silang: SDM LANGSUNG 152.573.771,81 + sepuluh pool bagian dasar 208.253.981,33 + bagian mengikuti kegiatan 31.338.303,79 + energi 59.201.349,56 − kapasitas menganggur 3.151.289,72 = 448.216.116,77. Saldo kumulatif BIAYA_DISERAP = **-448.216.116,77**.

**2027-02**

| Produk | Upah langsung | Energi proses | Alokasi pool | Mengikuti kegiatan | Biaya konversi |
|---|---|---|---|---|---|
| pakan unggas | 89.379.049,65 | 32.769.361,71 | 149.799.577,38 | 18.544.934,18 | 290.492.922,92 |
| pakan ruminansia | 29.645.745,77 | 9.976.891,28 | 49.784.994,18 | 6.068.143,17 | 95.475.774,39 |
| pakan akuakultur | 32.307.201,85 | 14.554.626,30 | 49.245.686,66 | 5.503.436,91 | 101.610.951,73 |
| Jumlah | 151.331.997,27 | 57.300.879,29 | 248.830.258,22 | 30.116.514,26 | 487.579.649,04 |

Pemeriksaan silang: SDM LANGSUNG 151.331.997,27 + sepuluh pool bagian dasar 248.830.258,22 + bagian mengikuti kegiatan 30.116.514,26 + energi 57.300.879,29 − kapasitas menganggur 0,00 = 487.579.649,04. Saldo kumulatif BIAYA_DISERAP = **-935.795.765,82**.

**2027-03**

| Produk | Upah langsung | Energi proses | Alokasi pool | Mengikuti kegiatan | Biaya konversi |
|---|---|---|---|---|---|
| pakan unggas | 94.141.257,80 | 39.763.905,04 | 152.730.884,61 | 22.503.306,84 | 309.139.354,29 |
| pakan ruminansia | 29.869.437,62 | 11.580.750,02 | 48.604.198,29 | 7.043.641,87 | 97.098.027,79 |
| pakan akuakultur | 32.368.145,23 | 16.799.498,22 | 47.813.333,20 | 6.352.274,30 | 103.333.250,95 |
| Jumlah | 156.378.840,64 | 68.144.153,28 | 249.148.416,09 | 35.899.223,01 | 509.570.633,03 |

Pemeriksaan silang: SDM LANGSUNG 156.378.840,64 + sepuluh pool bagian dasar 249.148.416,09 + bagian mengikuti kegiatan 35.899.223,01 + energi 68.144.153,28 − kapasitas menganggur 0,00 = 509.570.633,03. Saldo kumulatif BIAYA_DISERAP = **-1.445.366.398,84**.

Hubungan kontrol TB (pecahan penuh, tepat nol): (1) jumlah semua akun neraca termasuk SALDO_LABA = 0; (2) jumlah semua akun laba rugi = − laba bersih kumulatif + saldo IDLE.

| Bulan | Jumlah akun laba rugi | − laba bersih kumulatif | Saldo IDLE | Selisih |
|---|---|---|---|---|
| 2027-01 | -482.490.676,24 | -485.641.965,96 | 3.151.289,72 | 0,00 |
| 2027-02 | -812.931.054,63 | -816.082.344,35 | 3.151.289,72 | 0,00 |
| 2027-03 | -1.450.255.684,14 | -1.453.406.973,85 | 3.151.289,72 | 0,00 |

Akun K3_HAK_BAHAN dan K3_BEBAN_HAK_BAHAN nol (blok kosong, K-17) dan tidak ditulis di `kunci.csv`.
