# KUNCI OPS-34: diler mobil rekaan (unit baru, unit bekas, suku cadang, bengkel, refund leasing)

Semua angka REKAAN. Dihitung tangan (skrip pecahan penuh `skenario_ops34/kunci/hitung.py`) dari `KEBIJAKAN.md` OPS-34 dan `masukan/` yang sudah ada, tanpa melihat rumus registry, paket, atau hasil mesin. `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma = desimal, titik = pemisah ribuan.

## 1. Cerita bisnis

Sebuah diler mobil rekaan menjual **unit baru** dari prinsipal (ATPM utama, dibiayai wholesale financing 80%), **unit bekas** hasil tukar tambah (dinilai appraisal, direkondisi), dan **suku cadang** per butir (dari ATPM utama dan ATPM pendukung), lewat tiga kanal: **tunai**, **leasing**, dan **korporasi**. Volume jual berasal dari SPK yang dikonversi menjadi faktur lalu dipenuhi dari stok. Bengkel menjual jam **servis** ke pelanggan dan jam **garansi** ke prinsipal; diler juga menerima **refund** dari perusahaan leasing. Sepuluh mekanik adalah karyawan bulanan kelompok JUAL.

Januari normal. Februari harga faktur unit baru naik (prinsipal memberi kompensasi atas stok lama) dan diler menambah lima hari stok unit baru untuk mengejar target. Maret penjualan turun: utilisasi gudang turun di bawah kapasitas normal sehingga timbul beban kapasitas menganggur. Peralatan bengkel baru siap Februari, sewa ruang pamer mulai Februari, kendaraan lama dilepas Maret, THR dan dividen dibayar Maret, rekening koran pembuka dilunasi Januari.

## 2. Angka masukan dalam bahasa biasa

| Bulan | Hari kalender | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|
| Januari | 31 | 26 | 1,004 | 1,05 |
| Februari | 28 | 24 | 1,010024 | 1,05 |
| Maret | 31 | 26 | 1,015074 | 1,05 |

Semua input skenario (L1.17) kosong; tidak ada valuta asing.

### Penjualan (K-10..K-14)
| Produk | Kanal | SPK Jan/Feb/Mar | Konversi | Pemenuhan | Harga daftar Jan/Feb/Mar | Diskon | Promo | Retur |
|---|---|---|---|---|---|---|---|---|
| baru | tunai | 20 / 18 / 14 | 85% | 95% | 232.000.000 / 232.000.000 / 236.000.000 | 3% | 1% | 0% |
| baru | leasing | 50 / 46 / 36 | 80% | 95% | 232.000.000 / 232.000.000 / 236.000.000 | 2% | 1% | 0% |
| baru | korporasi | 8 / 10 / 6 | 95% | 95% | 228.000.000 / 228.000.000 / 228.000.000 | 5% | 0% | 0% |
| bekas | tunai | 10 / 10 / 8 | 90% | 90% | 150.000.000 / 150.000.000 / 150.000.000 | 1% | 0% | 0% |
| bekas | leasing | 8 / 8 / 6 | 85% | 90% | 152.000.000 / 152.000.000 / 152.000.000 | 1% | 0% | 0% |
| bekas | korporasi | 0 / 0 / 0 | 0% | 0% | 0 / 0 / 0 | 0% | 0% | 0% |
| part | tunai | 6.000 / 5.800 / 5.000 | 95% | 97% | 120.000 / 120.000 / 120.000 | 0% | 0% | 1% |
| part | leasing | 0 / 0 / 0 | 0% | 0% | 0 / 0 / 0 | 0% | 0% | 0% |
| part | korporasi | 2.500 / 2.600 / 2.000 | 98% | 97% | 110.000 / 110.000 / 110.000 | 8% | 0% | 1,5% |

Retur layak jual kembali suku cadang 60%. Komisi saluran: tunai 0,5%, leasing 1%, korporasi 0,5%. Garansi diler unit bekas 1% dari pendapatan neto.

### Jasa bengkel dan refund (K-17, K-18)
| Lini | Unit masuk per hari Jan/Feb/Mar | Jam per unit | Tarif | Bahan habis pakai per jam | Kapasitas jam |
|---|---|---|---|---|---|
| servis | 24 / 25 / 20 | 1,6 | 180.000 | 25.000 | 1.400 |
| garansi | 4 / 4 / 3 | 2,5 | 150.000 | 20.000 | 350 |
| refund | 1,3 / 1,4 / 1 | 1 | 4.250.000 | 0 | 0 |

Tarif refund = 170.000.000 × 2,5% = 4.250.000 per unit. Mekanik = (1.400 + 350) ÷ 175 = 10 orang (kelompok JUAL).

### Pembelian dan persediaan (K-24..K-28d)
| Produk | Harga perolehan dasar Jan/Feb/Mar | Ongkos masuk | Biaya masuk (PDI+rekondisi+selisih BBN) | Harga beli Jan/Feb/Mar | Tunggu+siklus+pengaman Jan/Feb/Mar | Selisih terima | Stok awal unit | Saldo awal Rp |
|---|---|---|---|---|---|---|---|---|
| baru | 212.000.000 / 215.000.000 / 215.000.000 | 1.200.000 | 540.000 | 213.740.000 / 216.740.000 / 216.740.000 | 28 / 33 / 28 | 0,2% | 55 | 11.440.000.000 |
| bekas | 128.000.000 / 128.000.000 / 128.000.000 | 300.000 | 4.660.000 | 132.960.000 / 132.960.000 / 132.960.000 | 24 / 24 / 24 | 0% | 13 | 1.716.000.000 |
| part | 72.000 / 72.000 / 72.000 | 1.500 | 0 | 73.500 / 73.500 / 73.500 | 27 / 27 / 27 | 0,5% | 7.000 | 511.000.000 |

Rabat: ATPM utama 1,05 × 1,5% = 1,575%; ATPM pendukung 0,9 × 1% = 0,9%. Porsi: unit baru 100% ATPM utama; suku cadang 70/30. Insentif unit baru Rp 2.500.000 per unit terjual. Kompensasi penurunan harga unit baru Februari Rp 1.500.000 per unit stok awal. Klaim ditolak 2% / 5%; hari tagih 30 / 45. Selisih opname suku cadang 0,3%, penghapusan 0,2%. Penyisihan: umur lama 5% / 15% / 8% × NRV 5% / 10% / 30%. Wholesale financing 80% saldo unit baru, bunga 9% setahun.

## Januari 2027

### Penjualan per produk × kanal (K-10..K-14)
| Produk | Kanal | Volume = SPK × konversi × pemenuhan | Kotor | Potongan | Promo | Retur | Neto |
|---|---|---|---|---|---|---|---|
| baru | tunai | 20 × 0,85 × 0,95 = 16,15 | 3.746.800.000 | 112.404.000 | 36.343.960 | 0 | 3.598.052.040 |
| baru | leasing | 50 × 0,8 × 0,95 = 38 | 8.816.000.000 | 176.320.000 | 86.396.800 | 0 | 8.553.283.200 |
| baru | korporasi | 8 × 0,95 × 0,95 = 7,22 | 1.646.160.000 | 82.308.000 | 0 | 0 | 1.563.852.000 |
| bekas | tunai | 10 × 0,9 × 0,9 = 8,1 | 1.215.000.000 | 12.150.000 | 0 | 0 | 1.202.850.000 |
| bekas | leasing | 8 × 0,85 × 0,9 = 6,12 | 930.240.000 | 9.302.400 | 0 | 0 | 920.937.600 |
| part | tunai | 6.000 × 0,95 × 0,97 = 5.529 | 663.480.000 | 0 | 0 | 6.634.800 | 656.845.200 |
| part | korporasi | 2.500 × 0,98 × 0,97 = 2376,5 | 261.415.000 | 20.913.200 | 0 | 3.607.527 | 236.894.273 |

Unit terjual: baru 61,37, bekas 14,22, part 7905,5. Unit retur suku cadang 90,9375.

### Biaya saluran, pengiriman, garansi (K-15, K-15a, K-15c)
| Kanal | Unit terkirim | Trip = max(titik, muatan) | BBM | Perawatan | Tol | Jasa angkut | Biaya kirim | Saluran = neto × komisi |
|---|---|---|---|---|---|---|---|---|
| tunai | 5553,25 | max(27,76625; 13,883125) = 27,76625 | 1.672.639 | 501.792 | 555.325 | 0 | 2.729.756 | 5.457.747.240 × komisi = 27.288.736 |
| leasing | 44,12 | max(44,12; 44,12) = 44,12 | 1.860.452 | 1.395.339 | 2.206.000 | 0 | 5.461.791 | 9.474.220.800 × komisi = 94.742.208 |
| korporasi | 2383,72 | max(9,53488; 6,356587) = 9,53488 | 574.381 | 268.045 | 286.046 | 953.488 | 2.081.960 | 1.800.746.273 × komisi = 9.003.731 |

Garansi unit bekas = 2.123.787.600 × 1% = 21.237.876. Beban penjualan engine = kirim 10.273.507 + saluran 131.034.676 + garansi 21.237.876 = 162.546.059.

### Jasa bengkel dan refund (K-17)
| Lini | Volume = unit/hari × hari × jam | Pendapatan = volume × tarif | Beban pokok = volume × bahan × indeks |
|---|---|---|---|
| servis | 24 × 31 × 1,6 = 1190,4 | 1190,4 × 180.000 = 214.272.000 | 1190,4 × 25.000 × 1,004 = 29.879.040 |
| garansi | 4 × 31 × 2,5 = 310 | 310 × 150.000 = 46.500.000 | 310 × 20.000 × 1,004 = 6.224.800 |
| refund | 1,3 × 31 × 1 = 40,3 | 40,3 × 4.250.000 = 171.275.000 | 40,3 × 0 × 1,004 = 0 |

### Pembelian dan persediaan (K-24..K-28d)
| Produk | Target = jual bln berikut × hari ÷ hari kal. | Kebutuhan layak | Unit dibeli | Stok akhir | Nilai beli | Rabat | Klaim terima | Kompensasi | Biaya rata-rata | HPP barang | Saldo Rp | Penyisihan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baru | 58,52 × 28 ÷ 31 = 52,856774 | 59,226774 | 59,345465 | 52,856774 | 12.684.499.716 | 199.780.871 | 25.368.999 | 0 | 209.227.215,02 | 12.840.274.186 | 11.059.075.660 | 27.647.689 |
| bekas | 14,22 × 24 ÷ 31 = 11,009032 | 12,229032 | 12,229032 | 11,009032 | 1.625.972.129 | 0 | 0 | 0 | 132.465.331,80 | 1.883.657.018 | 1.458.315.111 | 21.874.727 |
| part | 7816,26 × 27 ÷ 31 = 6807,710323 | 7693,647823 | 7732,309369 | 6807,710323 | 568.324.739 | 7.800.257 | 2.841.624 | 0 | 72.730,94 | 568.360.497 | 495.131.189 | 11.883.149 |

Biaya rata-rata = (saldo lalu + nilai beli − klaim − rabat − kompensasi) ÷ (stok lalu + unit layak). Beban rusak retur 2.645.588, susut 1.527.350, penghapusan 1.018.233. Beban NRV = 61.405.564 − 66.604.000 = -5.198.436. Insentif 153.425.000, klaim barang rusak 1.322.794.

| Prinsipal | Bagian porsi (klaim+rusak+insentif+kompensasi) | Rabat = beli berporsi × % | Terhitung | Ditolak | Piutang = (terhitung − tolak) × hari ÷ hari kal. | Uang muka |
|---|---|---|---|---|---|---|
| ATPM utama | 181.709.092 | 13.082.327.033 × 1,575% = 206.046.651 | 387.755.743 | 7.755.115 | 380.000.628 × 30 ÷ 31 = 367.742.543 | 500.000.000 |
| ATPM pendukung | 1.249.325 | 170.497.422 × 0,9% = 1.534.477 | 2.783.802 | 139.190 | 2.644.612 × 45 ÷ 31 = 3.838.953 | 0 |

Wholesale financing: saldo = 11.059.075.660 × 80% = 8.847.260.528; bunga = 9.152.000.000 × 9% ÷ 12 = 68.640.000.

### Kapasitas, pool, biaya layan (K-20..K-34)
| Aktivitas | Unit ditangani | Jam alat | Jam orang | Jam tersedia | Jam orang tersedia | Utilisasi |
|---|---|---|---|---|---|---|
| terima | 7803,883867 | 51,251867 | 102,503735 | 197,6 | 416 | 0,394933 |
| simpan | 7849,352617 | 22,092678 | 44,185355 | 208 | 416 | 0,314477 |
| ambil dan kemas | 7981,09 | 92,094 | 371,4945 | 197,6 | 416 | 0,893016 |
| muat dan kirim | 7981,09 | 53,606 | 107,212 | 197,6 | 416 | 0,504877 |
| retur | 90,9375 | 0 | 4,546875 | 208 | 208 | 0,04372 |

Utilisasi penentu 0,893016; utilisasi ruang 800,428229 ÷ 1.600 = 0,500268; faktor serap = min(1; 0,893016 ÷ 0,85) = 1.

| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Basis |
|---|---|---|---|---|---|
| SDM tidak langsung | 12.465.180 | 2.493.036 | 9.972.144 | 9.972.144 | jam orang |
| staf gudang dan toko | 31.980.480 | 0 | 31.980.480 | 31.980.480 | jam orang |
| penyusutan | 6.000.000 | 0 | 6.000.000 | 6.000.000 | jam alat |
| listrik | 25.100.000 | 7.530.000 | 17.570.000 | 17.570.000 | jam alat |
| air dan utilitas | 5.020.000 | 2.510.000 | 2.510.000 | 2.510.000 | jam alat |
| pemeliharaan alat | 8.032.000 | 3.212.800 | 4.819.200 | 4.819.200 | jam alat |
| pemeliharaan bangunan | 10.040.000 | 0 | 10.040.000 | 10.040.000 | luas |
| keamanan dan kebersihan | 15.060.000 | 0 | 15.060.000 | 15.060.000 | luas |
| mutu dan opname | 3.012.000 | 0 | 3.012.000 | 3.012.000 | unit terjual |
| asuransi persediaan | 12.048.000 | 0 | 12.048.000 | 12.048.000 | luas |

Bagian mengikuti kegiatan = (1.500 + 300 + 1.000) × 219,044545 jam alat × 1,004 = 615.778. Beban kapasitas menganggur = 0.
| Produk | Upah layan (SDM LANGSUNG × porsi jam orang) | Biaya gudang | Biaya layan |
|---|---|---|---|
| baru | 21.933.922 | 67.829.992 | 89.763.915 |
| bekas | 4.918.667 | 18.624.460 | 23.543.127 |
| part | 21.525.856 | 42.918.986 | 64.444.842 |

### SDM (K-50..K-58)
| Kelompok | Orang | Dasar upah | Gaji | Upah harian+borongan | THR | Bonus | BPJS | Total |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 6 | 4.725.000 | 31.185.000 | 9.565.405 | 2.362.500 | 2.362.500 | 2.903.040 | 48.378.445 |
| TIDAK_LANGSUNG | 2 | 4.725.000 | 9.922.500 | 0 | 787.500 | 787.500 | 967.680 | 12.465.180 |
| STAF_PABRIK | 3 | 8.400.000 | 25.200.000 | 0 | 2.100.000 | 2.100.000 | 2.580.480 | 31.980.480 |
| JUAL | 24 | 5.250.000 | 126.000.000 | 0 | 10.500.000 | 10.500.000 | 12.902.400 | 159.902.400 |
| UMUM | 8 | 10.500.000 | 84.000.000 | 0 | 7.000.000 | 7.000.000 | 8.521.600 | 106.521.600 |

### Laba rugi (K-100)
| Pos | Hitungan | Nilai |
|---|---|---|
| Pendapatan | neto barang 16.732.714.313 + jasa 432.047.000 | 17.164.761.313 |
| Beban pokok | barang 15.292.291.702 + layan 177.751.883 + menganggur 0 + rusak 2.645.588 + susut 1.527.350 + hapus 1.018.233 + NRV -5.198.436 + ditolak 7.894.305 − insentif 153.425.000 − klaim rusak 1.322.794 + jasa 36.103.840 | 15.359.286.671 |
| Laba kotor |  | 1.805.474.642 |
| Beban penjualan | promosi 120.480.000 + listing 10.000.000 + SDM JUAL 159.902.400 + penyusutan JUAL 2.000.000 + CKPN 171.750 + engine 162.546.059 | 455.100.209 |
| Beban umum | GA 29.618.000 + SDM UMUM 106.521.600 + penyusutan UMUM 1.000.000 + imbalan 4.000.000 + amortisasi 1.500.000 | 142.639.600 |
| Lain-lain | laba lepas 0 + lain 0 − provisi 2.000.000 | -2.000.000 |
| Laba usaha |  | 1.205.734.833 |
| Penyusutan / EBITDA | penyusutan 9.000.000 | 1.214.734.833 |
| Beban keuangan | bunga bank 4.250.000 + sewa 0 + wholesale 68.640.000 − pdpt bunga 300.000 | 72.590.000 |
| Laba sebelum pajak |  | 1.133.144.833 |
| PPh kini | PPh YTD max(0; 1.138.144.833) × 22% = 250.391.863 − YTD lalu | 250.391.863 |
| Pajak tangguhan | 10.000.000 − 15.000.000 | -5.000.000 |
| Laba bersih |  | 887.752.970 |
| OCI | − pengukuran kembali | 0 |

### Pajak tidak langsung (K-80..K-84)
PPN keluaran = (neto 16.732.714.313 + jasa 432.047.000) × 11% = 1.888.123.744. PPN masukan = (beli 14.878.796.583 + non-bahan 401.571.837 + capex 100.000.000) × 11% × 90% = 1.522.656.474. Setoran 450.000.000. Saldo PPN = 450.000.000 + 1.888.123.744 − 1.522.656.474 − 450.000.000 = 365.467.271. Utang PPh = 0 + 250.391.863 − 60.000.000 = 190.391.863.

### Neraca (K-94..K-96, K-102)
| Pos | Nilai |
|---|---|
| Kas | 4.091.353.817 |
| Piutang usaha | 6.200.631.335 |
| Cadangan kerugian | 9.671.750 |
| Persediaan bruto − penyisihan | 13.012.521.960 − 61.405.564 = 12.951.116.396 |
| Piutang prinsipal + uang muka prinsipal | 371.581.496 + 500.000.000 |
| Uang muka pemasok, biaya dibayar di muka | 20.000.000, 16.500.000 |
| Aset modal kerja | 20.050.157.476 |
| Aset tetap neto + AdP + hak guna + pajak tangguhan | 513.000.000 + 100.000.000 + 0 + 15.000.000 |
| Jumlah aset | 24.769.511.293 |
| Utang usaha (beli × 1,099 × 7 ÷ hari) | 3.692.341.359 |
| Utang lain (non-bahan × 1,099 × 20 ÷ hari) | 284.727.386 |
| Akrual ((GA + pool tunai) × 5 ÷ hari) | 17.507.384 |
| Uang muka pelanggan | 600.000.000 |
| Utang THR / gaji / BPJS / bonus | 330.250.000 / 46.108.533 / 8.992.000 / 22.750.000 |
| Liabilitas imbalan, provisi | 104.000.000, 7.000.000 |
| Saldo PPN, utang PPh (bertanda) | 365.467.271, 190.391.863 |
| Utang wholesale financing | 8.847.260.528 |
| Liabilitas modal kerja | 14.516.796.323 |
| Pinjaman (berjangka + revolver), liabilitas sewa | 290.000.000, 0 |
| Jumlah liabilitas | 14.806.796.323 |
| Ekuitas = modal + saldo laba + OCI | 5.000.000.000 + 4.962.714.970 + 0 = 9.962.714.970 |
| Aset − liabilitas − ekuitas | 0 |

### Arus kas (K-103)
Operasi = laba 887.752.970 + penyusutan 9.000.000 + pajak tangguhan -5.000.000 − laba lepas 0 − Δaset MK (20.050.157.476 − 20.854.896.000) + Δliab MK (14.516.796.323 − 14.411.934.000) − ukur ulang 0 = 1.801.353.817. Investasi = hasil 0 − capex 100.000.000 = -100.000.000. Pendanaan sebelum revolver = − angsuran 10.000.000 − pokok sewa 0 − dividen 0 = -10.000.000; revolver -100.000.000; pendanaan -110.000.000. Kas akhir = 2.500.000.000 + 1.591.353.817 = 4.091.353.817 (cek kas metode langsung: 4.091.353.817).

## Februari 2027

### Penjualan per produk × kanal (K-10..K-14)
| Produk | Kanal | Volume = SPK × konversi × pemenuhan | Kotor | Potongan | Promo | Retur | Neto |
|---|---|---|---|---|---|---|---|
| baru | tunai | 18 × 0,85 × 0,95 = 14,535 | 3.372.120.000 | 101.163.600 | 32.709.564 | 0 | 3.238.246.836 |
| baru | leasing | 46 × 0,8 × 0,95 = 34,96 | 8.110.720.000 | 162.214.400 | 79.485.056 | 0 | 7.869.020.544 |
| baru | korporasi | 10 × 0,95 × 0,95 = 9,025 | 2.057.700.000 | 102.885.000 | 0 | 0 | 1.954.815.000 |
| bekas | tunai | 10 × 0,9 × 0,9 = 8,1 | 1.215.000.000 | 12.150.000 | 0 | 0 | 1.202.850.000 |
| bekas | leasing | 8 × 0,85 × 0,9 = 6,12 | 930.240.000 | 9.302.400 | 0 | 0 | 920.937.600 |
| part | tunai | 5.800 × 0,95 × 0,97 = 5344,7 | 641.364.000 | 0 | 0 | 6.413.640 | 634.950.360 |
| part | korporasi | 2.600 × 0,98 × 0,97 = 2471,56 | 271.871.600 | 21.749.728 | 0 | 3.751.828 | 246.370.044 |

Unit terjual: baru 58,52, bekas 14,22, part 7816,26. Unit retur suku cadang 90,5204.

### Biaya saluran, pengiriman, garansi (K-15, K-15a, K-15c)
| Kanal | Unit terkirim | Trip = max(titik, muatan) | BBM | Perawatan | Tol | Jasa angkut | Biaya kirim | Saluran = neto × komisi |
|---|---|---|---|---|---|---|---|---|
| tunai | 5367,335 | max(26,836675; 13,418337) = 26,836675 | 1.626.341 | 487.902 | 536.734 | 0 | 2.650.977 | 5.076.047.196 × komisi = 25.380.236 |
| leasing | 41,08 | max(41,08; 41,08) = 41,08 | 1.742.655 | 1.306.991 | 2.054.000 | 0 | 5.103.646 | 8.789.958.144 × komisi = 87.899.581 |
| korporasi | 2480,585 | max(9,92234; 6,614893) = 9,92234 | 601.308 | 280.610 | 297.670 | 992.234 | 2.171.823 | 2.201.185.044 × komisi = 11.005.925 |

Garansi unit bekas = 2.123.787.600 × 1% = 21.237.876. Beban penjualan engine = kirim 9.926.446 + saluran 124.285.743 + garansi 21.237.876 = 155.450.065.

### Jasa bengkel dan refund (K-17)
| Lini | Volume = unit/hari × hari × jam | Pendapatan = volume × tarif | Beban pokok = volume × bahan × indeks |
|---|---|---|---|
| servis | 25 × 28 × 1,6 = 1.120 | 1.120 × 180.000 = 201.600.000 | 1.120 × 25.000 × 1,010024 = 28.280.672 |
| garansi | 4 × 28 × 2,5 = 280 | 280 × 150.000 = 42.000.000 | 280 × 20.000 × 1,010024 = 5.656.134 |
| refund | 1,4 × 28 × 1 = 39,2 | 39,2 × 4.250.000 = 166.600.000 | 39,2 × 0 × 1,010024 = 0 |

### Pembelian dan persediaan (K-24..K-28d)
| Produk | Target = jual bln berikut × hari ÷ hari kal. | Kebutuhan layak | Unit dibeli | Stok akhir | Nilai beli | Rabat | Klaim terima | Kompensasi | Biaya rata-rata | HPP barang | Saldo Rp | Penyisihan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baru | 44,08 × 33 ÷ 28 = 51,951429 | 57,614654 | 57,730115 | 51,951429 | 12.512.425.040 | 197.070.694 | 25.024.850 | 79.285.161 | 210.643.786,31 | 12.326.874.375 | 10.943.245.619 | 27.358.114 |
| bekas | 11,07 × 24 ÷ 28 = 9,488571 | 12,699539 | 12,699539 | 9,488571 | 1.688.530.728 | 0 | 0 | 0 | 132.730.301,72 | 1.887.424.890 | 1.259.420.949 | 18.891.314 |
| part | 6508,7 × 27 ÷ 28 = 6276,246429 | 7264,522418 | 7301,027555 | 6276,246429 | 536.625.525 | 7.365.185 | 2.683.128 | 0 | 72.604,57 | 560.923.999 | 455.684.171 | 10.936.420 |

Biaya rata-rata = (saldo lalu + nilai beli − klaim − rabat − kompensasi) ÷ (stok lalu + unit layak). Beban rusak retur 2.628.878, susut 1.482.813, penghapusan 988.542. Beban NRV = 57.185.848 − 61.405.564 = -4.219.716. Insentif 146.300.000, klaim barang rusak 1.314.439.

| Prinsipal | Bagian porsi (klaim+rusak+insentif+kompensasi) | Rabat = beli berporsi × % | Terhitung | Ditolak | Piutang = (terhitung − tolak) × hari ÷ hari kal. | Uang muka |
|---|---|---|---|---|---|---|
| ATPM utama | 253.408.308 | 12.888.062.908 × 1,575% = 202.986.991 | 456.395.299 | 9.127.906 | 447.267.393 × 30 ÷ 28 = 479.215.064 | 600.000.000 |
| ATPM pendukung | 1.199.270 | 160.987.658 × 0,9% = 1.448.889 | 2.648.159 | 132.408 | 2.515.751 × 45 ÷ 28 = 4.043.171 | 0 |

Wholesale financing: saldo = 10.943.245.619 × 80% = 8.754.596.495; bunga = 8.847.260.528 × 9% ÷ 12 = 66.354.454.

### Kapasitas, pool, biaya layan (K-20..K-34)
| Aktivitas | Unit ditangani | Jam alat | Jam orang | Jam tersedia | Jam orang tersedia | Utilisasi |
|---|---|---|---|---|---|---|
| terima | 7371,457209 | 49,816882 | 99,633764 | 182,4 | 384 | 0,404137 |
| simpan | 7416,717409 | 21,432219 | 42,864437 | 192 | 384 | 0,321906 |
| ambil dan kemas | 7.889 | 89,45704 | 362,7085 | 182,4 | 384 | 0,944553 |
| muat dan kirim | 7.889 | 52,00252 | 104,00504 | 182,4 | 384 | 0,540639 |
| retur | 90,5204 | 0 | 4,52602 | 192 | 192 | 0,047146 |

Utilisasi penentu 0,944553; utilisasi ruang 768,661232 ÷ 1.600 = 0,480413; faktor serap = min(1; 0,944553 ÷ 0,85) = 1.

| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Basis |
|---|---|---|---|---|---|
| SDM tidak langsung | 12.465.180 | 2.493.036 | 9.972.144 | 9.972.144 | jam orang |
| staf gudang dan toko | 31.980.480 | 0 | 31.980.480 | 31.980.480 | jam orang |
| penyusutan | 6.000.000 | 0 | 6.000.000 | 6.000.000 | jam alat |
| listrik | 25.250.600 | 7.575.180 | 17.675.420 | 17.675.420 | jam alat |
| air dan utilitas | 5.050.120 | 2.525.060 | 2.525.060 | 2.525.060 | jam alat |
| pemeliharaan alat | 8.080.192 | 3.232.077 | 4.848.115 | 4.848.115 | jam alat |
| pemeliharaan bangunan | 10.100.240 | 0 | 10.100.240 | 10.100.240 | luas |
| keamanan dan kebersihan | 15.150.360 | 0 | 15.150.360 | 15.150.360 | luas |
| mutu dan opname | 3.030.072 | 0 | 3.030.072 | 3.030.072 | unit terjual |
| asuransi persediaan | 12.120.288 | 0 | 12.120.288 | 12.120.288 | luas |

Bagian mengikuti kegiatan = (1.500 + 300 + 1.000) × 212,708661 jam alat × 1,010024 = 601.554. Beban kapasitas menganggur = 0.
| Produk | Upah layan (SDM LANGSUNG × porsi jam orang) | Biaya gudang | Biaya layan |
|---|---|---|---|
| baru | 21.458.336 | 67.492.051 | 88.950.387 |
| bekas | 5.068.550 | 19.104.604 | 24.173.154 |
| part | 21.548.895 | 43.232.431 | 64.781.327 |

### SDM (K-50..K-58)
| Kelompok | Orang | Dasar upah | Gaji | Upah harian+borongan | THR | Bonus | BPJS | Total |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 6 | 4.725.000 | 31.185.000 | 9.262.741 | 2.362.500 | 2.362.500 | 2.903.040 | 48.075.781 |
| TIDAK_LANGSUNG | 2 | 4.725.000 | 9.922.500 | 0 | 787.500 | 787.500 | 967.680 | 12.465.180 |
| STAF_PABRIK | 3 | 8.400.000 | 25.200.000 | 0 | 2.100.000 | 2.100.000 | 2.580.480 | 31.980.480 |
| JUAL | 24 | 5.250.000 | 126.000.000 | 0 | 10.500.000 | 10.500.000 | 12.902.400 | 159.902.400 |
| UMUM | 8 | 10.500.000 | 84.000.000 | 0 | 7.000.000 | 7.000.000 | 8.521.600 | 106.521.600 |

### Laba rugi (K-100)
| Pos | Hitungan | Nilai |
|---|---|---|
| Pendapatan | neto barang 16.067.190.384 + jasa 410.200.000 | 16.477.390.384 |
| Beban pokok | barang 14.775.223.264 + layan 177.904.868 + menganggur 0 + rusak 2.628.878 + susut 1.482.813 + hapus 988.542 + NRV -4.219.716 + ditolak 9.260.314 − insentif 146.300.000 − klaim rusak 1.314.439 + jasa 33.936.806 | 14.849.591.330 |
| Laba kotor |  | 1.627.799.054 |
| Beban penjualan | promosi 121.202.880 + listing 10.000.000 + SDM JUAL 159.902.400 + penyusutan JUAL 34.153.110 + CKPN 3.417.439 + engine 155.450.065 | 484.125.894 |
| Beban umum | GA 29.795.708 + SDM UMUM 106.521.600 + penyusutan UMUM 1.000.000 + imbalan 4.000.000 + amortisasi 1.500.000 | 142.817.308 |
| Lain-lain | laba lepas 0 + lain 1.000.000 − provisi 2.000.000 | -1.000.000 |
| Laba usaha |  | 999.855.852 |
| Penyusutan / EBITDA | penyusutan 41.153.110 | 1.041.008.962 |
| Beban keuangan | bunga bank 2.900.000 + sewa 0 + wholesale 66.354.454 − pdpt bunga 300.000 | 68.954.454 |
| Laba sebelum pajak |  | 930.901.398 |
| PPh kini | PPh YTD max(0; 2.074.046.231) × 22% = 456.290.171 − YTD lalu | 205.898.308 |
| Pajak tangguhan | 15.000.000 − 18.000.000 | -3.000.000 |
| Laba bersih |  | 728.003.091 |
| OCI | − pengukuran kembali | 0 |

### Pajak tidak langsung (K-80..K-84)
PPN keluaran = (neto 16.067.190.384 + jasa 410.200.000) × 11% = 1.812.512.942. PPN masukan = (beli 14.737.581.293 + non-bahan 395.832.079 + capex 250.000.000) × 11% × 90% = 1.522.957.924. Setoran 365.467.271. Saldo PPN = 365.467.271 + 1.812.512.942 − 1.522.957.924 − 365.467.271 = 289.555.018. Utang PPh = 190.391.863 + 205.898.308 − 60.000.000 = 336.290.171.

### Neraca (K-94..K-96, K-102)
| Pos | Nilai |
|---|---|
| Kas | 4.394.228.349 |
| Piutang usaha | 7.000.575.601 |
| Cadangan kerugian | 13.089.190 |
| Persediaan bruto − penyisihan | 12.658.350.738 − 57.185.848 = 12.601.164.890 |
| Piutang prinsipal + uang muka prinsipal | 483.258.235 + 600.000.000 |
| Uang muka pemasok, biaya dibayar di muka | 20.000.000, 15.000.000 |
| Aset modal kerja | 20.706.909.536 |
| Aset tetap neto + AdP + hak guna + pajak tangguhan | 848.666.667 + 0 + 616.854.857 + 18.000.000 |
| Jumlah aset | 26.584.659.409 |
| Utang usaha (beli × 1,099 × 7 ÷ hari) | 4.049.150.460 |
| Utang lain (non-bahan × 1,099 × 20 ÷ hari) | 310.728.182 |
| Akrual ((GA + pool tunai) × 5 ÷ hari) | 19.496.274 |
| Uang muka pelanggan | 670.000.000 |
| Utang THR / gaji / BPJS / bonus | 353.000.000 / 50.994.686 / 9.955.429 / 45.500.000 |
| Liabilitas imbalan, provisi | 102.000.000, 9.000.000 |
| Saldo PPN, utang PPh (bertanda) | 289.555.018, 336.290.171 |
| Utang wholesale financing | 8.754.596.495 |
| Liabilitas modal kerja | 15.000.266.715 |
| Pinjaman (berjangka + revolver), liabilitas sewa | 280.000.000, 613.674.634 |
| Jumlah liabilitas | 15.893.941.349 |
| Ekuitas = modal + saldo laba + OCI | 5.000.000.000 + 5.690.718.060 + 0 = 10.690.718.060 |
| Aset − liabilitas − ekuitas | 0 |

### Arus kas (K-103)
Operasi = laba 728.003.091 + penyusutan 41.153.110 + pajak tangguhan -3.000.000 − laba lepas 0 − Δaset MK (20.706.909.536 − 20.050.157.476) + Δliab MK (15.000.266.715 − 14.516.796.323) − ukur ulang 0 = 592.874.533. Investasi = hasil 0 − capex 250.000.000 = -250.000.000. Pendanaan sebelum revolver = − angsuran 10.000.000 − pokok sewa 30.000.000 − dividen 0 = -40.000.000; revolver 0; pendanaan -40.000.000. Kas akhir = 4.091.353.817 + 302.874.533 = 4.394.228.349 (cek kas metode langsung: 4.394.228.349).

## Maret 2027

### Penjualan per produk × kanal (K-10..K-14)
| Produk | Kanal | Volume = SPK × konversi × pemenuhan | Kotor | Potongan | Promo | Retur | Neto |
|---|---|---|---|---|---|---|---|
| baru | tunai | 14 × 0,85 × 0,95 = 11,305 | 2.667.980.000 | 80.039.400 | 25.879.406 | 0 | 2.562.061.194 |
| baru | leasing | 36 × 0,8 × 0,95 = 27,36 | 6.456.960.000 | 129.139.200 | 63.278.208 | 0 | 6.264.542.592 |
| baru | korporasi | 6 × 0,95 × 0,95 = 5,415 | 1.234.620.000 | 61.731.000 | 0 | 0 | 1.172.889.000 |
| bekas | tunai | 8 × 0,9 × 0,9 = 6,48 | 972.000.000 | 9.720.000 | 0 | 0 | 962.280.000 |
| bekas | leasing | 6 × 0,85 × 0,9 = 4,59 | 697.680.000 | 6.976.800 | 0 | 0 | 690.703.200 |
| part | tunai | 5.000 × 0,95 × 0,97 = 4607,5 | 552.900.000 | 0 | 0 | 5.529.000 | 547.371.000 |
| part | korporasi | 2.000 × 0,98 × 0,97 = 1901,2 | 209.132.000 | 16.730.560 | 0 | 2.886.022 | 189.515.418 |

Unit terjual: baru 44,08, bekas 11,07, part 6508,7. Unit retur suku cadang 74,593.

### Biaya saluran, pengiriman, garansi (K-15, K-15a, K-15c)
| Kanal | Unit terkirim | Trip = max(titik, muatan) | BBM | Perawatan | Tol | Jasa angkut | Biaya kirim | Saluran = neto × komisi |
|---|---|---|---|---|---|---|---|---|
| tunai | 4625,285 | max(23,126425; 11,563213) = 23,126425 | 1.408.502 | 422.551 | 462.528 | 0 | 2.293.581 | 4.071.712.194 × komisi = 20.358.561 |
| leasing | 31,95 | max(31,95; 31,95) = 31,95 | 1.362.128 | 1.021.596 | 1.597.500 | 0 | 3.981.224 | 6.955.245.792 × komisi = 69.552.458 |
| korporasi | 1906,615 | max(7,62646; 5,084307) = 7,62646 | 464.485 | 216.760 | 228.794 | 762.646 | 1.672.685 | 1.362.404.418 × komisi = 6.812.022 |

Garansi unit bekas = 1.652.983.200 × 1% = 16.529.832. Beban penjualan engine = kirim 7.947.490 + saluran 96.723.041 + garansi 16.529.832 = 121.200.363.

### Jasa bengkel dan refund (K-17)
| Lini | Volume = unit/hari × hari × jam | Pendapatan = volume × tarif | Beban pokok = volume × bahan × indeks |
|---|---|---|---|
| servis | 20 × 31 × 1,6 = 992 | 992 × 180.000 = 178.560.000 | 992 × 25.000 × 1,015074 = 25.173.838 |
| garansi | 3 × 31 × 2,5 = 232,5 | 232,5 × 150.000 = 34.875.000 | 232,5 × 20.000 × 1,015074 = 4.720.095 |
| refund | 1 × 31 × 1 = 31 | 31 × 4.250.000 = 131.750.000 | 31 × 0 × 1,015074 = 0 |

### Pembelian dan persediaan (K-24..K-28d)
| Produk | Target = jual bln berikut × hari ÷ hari kal. | Kebutuhan layak | Unit dibeli | Stok akhir | Nilai beli | Rabat | Klaim terima | Kompensasi | Biaya rata-rata | HPP barang | Saldo Rp | Penyisihan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| baru | 44,08 × 28 ÷ 31 = 39,814194 | 31,942765 | 32,006779 | 39,814194 | 6.937.149.179 | 109.260.100 | 13.874.298 | 0 | 211.662.567,45 | 9.330.085.973 | 8.427.174.427 | 21.067.936 |
| bekas | 11,07 × 24 ÷ 31 = 8,570323 | 10,151751 | 10,151751 | 8,570323 | 1.349.776.833 | 0 | 0 | 0 | 132.849.028,88 | 1.470.638.750 | 1.138.559.032 | 17.078.385 |
| part | 6508,7 × 27 ÷ 31 = 5668,867742 | 5887,946746 | 5917,534418 | 5668,867742 | 434.938.780 | 5.969.535 | 2.174.694 | 0 | 72.547,25 | 466.776.747 | 411.260.746 | 9.870.258 |

Biaya rata-rata = (saldo lalu + nilai beli − klaim − rabat − kompensasi) ÷ (stok lalu + unit layak). Beban rusak retur 2.164.607, susut 1.365.973, penghapusan 910.649. Beban NRV = 48.016.579 − 57.185.848 = -9.169.269. Insentif 110.200.000, klaim barang rusak 1.082.303.

| Prinsipal | Bagian porsi (klaim+rusak+insentif+kompensasi) | Rabat = beli berporsi × % | Terhitung | Ditolak | Piutang = (terhitung − tolak) × hari ÷ hari kal. | Uang muka |
|---|---|---|---|---|---|---|
| ATPM utama | 126.354.196 | 7.241.606.325 × 1,575% = 114.055.300 | 240.409.496 | 4.808.190 | 235.601.306 × 30 ÷ 31 = 228.001.264 | 400.000.000 |
| ATPM pendukung | 977.099 | 130.481.634 × 0,9% = 1.174.335 | 2.151.434 | 107.572 | 2.043.862 × 45 ÷ 31 = 2.966.897 | 0 |

Wholesale financing: saldo = 8.427.174.427 × 80% = 6.741.739.542; bunga = 8.754.596.495 × 9% ÷ 12 = 65.659.474.

### Kapasitas, pool, biaya layan (K-20..K-34)
| Aktivitas | Unit ditangani | Jam alat | Jam orang | Jam tersedia | Jam orang tersedia | Utilisasi |
|---|---|---|---|---|---|---|
| terima | 5959,692947 | 32,914334 | 65,828667 | 197,6 | 416 | 0,301604 |
| simpan | 5996,989447 | 14,386537 | 28,773074 | 208 | 416 | 0,240264 |
| ambil dan kemas | 6563,85 | 70,1548 | 289,5625 | 197,6 | 416 | 0,696064 |
| muat dan kirim | 6563,85 | 40,5924 | 81,1848 | 197,6 | 416 | 0,415223 |
| retur | 74,593 | 0 | 3,72965 | 208 | 208 | 0,035862 |

Utilisasi penentu 0,696064; utilisasi ruang 608,958532 ÷ 1.600 = 0,380599; faktor serap = min(1; 0,696064 ÷ 0,85) = 0,818898.

| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Basis |
|---|---|---|---|---|---|
| SDM tidak langsung | 12.465.180 | 2.493.036 | 9.972.144 | 8.166.173 | jam orang |
| staf gudang dan toko | 31.980.480 | 0 | 31.980.480 | 26.188.766 | jam orang |
| penyusutan | 6.000.000 | 0 | 6.000.000 | 4.913.391 | jam alat |
| listrik | 25.376.853 | 7.613.056 | 17.763.797 | 14.546.746 | jam alat |
| air dan utilitas | 5.075.371 | 2.537.685 | 2.537.685 | 2.078.107 | jam alat |
| pemeliharaan alat | 8.120.593 | 3.248.237 | 4.872.356 | 3.989.965 | jam alat |
| pemeliharaan bangunan | 10.150.741 | 0 | 10.150.741 | 8.312.426 | luas |
| keamanan dan kebersihan | 15.226.112 | 0 | 15.226.112 | 12.468.640 | luas |
| mutu dan opname | 3.045.222 | 0 | 3.045.222 | 2.493.728 | unit terjual |
| asuransi persediaan | 12.180.889 | 0 | 12.180.889 | 9.974.912 | luas |

Bagian mengikuti kegiatan = (1.500 + 300 + 1.000) × 158,048071 jam alat × 1,015074 = 449.205. Beban kapasitas menganggur = 20.596.573.
| Produk | Upah layan (SDM LANGSUNG × porsi jam orang) | Biaya gudang | Biaya layan |
|---|---|---|---|
| baru | 18.753.829 | 53.749.019 | 72.502.849 |
| bekas | 5.001.401 | 16.443.696 | 21.445.097 |
| part | 22.478.334 | 39.281.359 | 61.759.693 |

### SDM (K-50..K-58)
| Kelompok | Orang | Dasar upah | Gaji | Upah harian+borongan | THR | Bonus | BPJS | Total |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 6 | 4.725.000 | 31.185.000 | 7.420.525 | 2.362.500 | 2.362.500 | 2.903.040 | 46.233.565 |
| TIDAK_LANGSUNG | 2 | 4.725.000 | 9.922.500 | 0 | 787.500 | 787.500 | 967.680 | 12.465.180 |
| STAF_PABRIK | 3 | 8.400.000 | 25.200.000 | 0 | 2.100.000 | 2.100.000 | 2.580.480 | 31.980.480 |
| JUAL | 24 | 5.250.000 | 126.000.000 | 0 | 10.500.000 | 10.500.000 | 12.902.400 | 159.902.400 |
| UMUM | 8 | 10.500.000 | 84.000.000 | 0 | 7.000.000 | 7.000.000 | 8.521.600 | 106.521.600 |

### Laba rugi (K-100)
| Pos | Hitungan | Nilai |
|---|---|---|
| Pendapatan | neto barang 12.389.362.404 + jasa 345.185.000 | 12.734.547.404 |
| Beban pokok | barang 11.267.501.470 + layan 155.707.639 + menganggur 20.596.573 + rusak 2.164.607 + susut 1.365.973 + hapus 910.649 + NRV -9.169.269 + ditolak 4.915.762 − insentif 110.200.000 − klaim rusak 1.082.303 + jasa 29.893.933 | 11.362.605.032 |
| Laba kotor |  | 1.371.942.372 |
| Beban penjualan | promosi 121.808.894 + listing 10.000.000 + SDM JUAL 159.902.400 + penyusutan JUAL 32.153.110 + CKPN -5.771.759 + engine 121.200.363 | 439.293.008 |
| Beban umum | GA 29.944.687 + SDM UMUM 106.521.600 + penyusutan UMUM 1.000.000 + imbalan 4.000.000 + amortisasi 1.500.000 | 142.966.287 |
| Lain-lain | laba lepas 10.000.000 + lain 0 − provisi 2.000.000 | 8.000.000 |
| Laba usaha |  | 797.683.078 |
| Penyusutan / EBITDA | penyusutan 39.153.110 | 836.836.187 |
| Beban keuangan | bunga bank 2.800.000 + sewa 6.136.746 + wholesale 65.659.474 − pdpt bunga 300.000 | 74.296.220 |
| Laba sebelum pajak |  | 723.386.858 |
| PPh kini | PPh YTD max(0; 2.802.433.089) × 22% = 616.535.280 − YTD lalu | 160.245.109 |
| Pajak tangguhan | 18.000.000 − 16.000.000 | 2.000.000 |
| Laba bersih |  | 561.141.749 |
| OCI | − pengukuran kembali | -6.000.000 |

### Pajak tidak langsung (K-80..K-84)
PPN keluaran = (neto 12.389.362.404 + jasa 345.185.000) × 11% = 1.400.800.214. PPN masukan = (beli 8.721.864.792 + non-bahan 362.578.931 + capex 0) × 11% × 90% = 899.359.929. Setoran 289.555.018. Saldo PPN = 289.555.018 + 1.400.800.214 − 899.359.929 − 289.555.018 = 501.440.286. Utang PPh = 336.290.171 + 160.245.109 − 60.000.000 = 436.535.280.

### Neraca (K-94..K-96, K-102)
| Pos | Nilai |
|---|---|
| Kas | 6.036.284.353 |
| Piutang usaha | 4.597.791.665 |
| Cadangan kerugian | 7.317.430 |
| Persediaan bruto − penyisihan | 9.976.994.205 − 48.016.579 = 9.928.977.626 |
| Piutang prinsipal + uang muka prinsipal | 230.968.161 + 400.000.000 |
| Uang muka pemasok, biaya dibayar di muka | 15.000.000, 13.500.000 |
| Aset modal kerja | 15.178.920.021 |
| Aset tetap neto + AdP + hak guna + pajak tangguhan | 696.333.333 + 0 + 590.035.081 + 16.000.000 |
| Jumlah aset | 22.517.572.788 |
| Utang usaha (beli × 1,099 × 7 ÷ hari) | 2.164.429.221 |
| Utang lain (non-bahan × 1,099 × 20 ÷ hari) | 257.080.158 |
| Akrual ((GA + pool tunai) × 5 ÷ hari) | 17.672.528 |
| Uang muka pelanggan | 450.000.000 |
| Utang THR / gaji / BPJS / bonus | 0 / 45.762.585 / 8.992.000 / 68.250.000 |
| Liabilitas imbalan, provisi | 112.000.000, 8.000.000 |
| Saldo PPN, utang PPh (bertanda) | 501.440.286, 436.535.280 |
| Utang wholesale financing | 6.741.739.542 |
| Liabilitas modal kerja | 10.811.901.599 |
| Pinjaman (berjangka + revolver), liabilitas sewa | 270.000.000, 589.811.380 |
| Jumlah liabilitas | 11.671.712.979 |
| Ekuitas = modal + saldo laba + OCI | 5.000.000.000 + 5.851.859.809 + -6.000.000 = 10.845.859.809 |
| Aset − liabilitas − ekuitas | 0 |

### Arus kas (K-103)
Operasi = laba 561.141.749 + penyusutan 39.153.110 + pajak tangguhan 2.000.000 − laba lepas 10.000.000 − Δaset MK (15.178.920.021 − 20.706.909.536) + Δliab MK (10.811.901.599 − 15.000.266.715) − ukur ulang 6.000.000 = 1.925.919.257. Investasi = hasil 150.000.000 − capex 0 = 150.000.000. Pendanaan sebelum revolver = − angsuran 10.000.000 − pokok sewa 23.863.254 − dividen 400.000.000 = -433.863.254; revolver 0; pendanaan -433.863.254. Kas akhir = 4.394.228.349 + 1.642.056.003 = 6.036.284.353 (cek kas metode langsung: 6.036.284.353).

## Pemeriksaan sendiri

77 identitas diperiksa (neraca seimbang, kas langsung = tidak langsung, kas akhir = kas awal + arus bersih, mutasi unit dan Rp persediaan, rabat dan klaim, pool habis teralokasi + menganggur, upah langsung habis teralokasi, mutasi THR, mutasi sewa). Selisih tidak nol: 0. Neraca saldo dari baris `AKUN:` berjumlah nol tiap bulan (tanpa IDLE yang merupakan reklasifikasi).
