# KUNCI OPS-58: jasa pengeboran per hari rig (REKAAN)

Dihitung buta dari `KEBIJAKAN.md` OPS-58 dan `masukan/` apa adanya. Hitungan memakai pecahan penuh (K-01); angka di sini ditampilkan 0 sampai 6 desimal, pembulatan ke rupiah hanya di `kunci.csv`. Skrip: `/home/claude/skenario_ops58/kunci/hitung.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Kontraktor pengeboran rekaan menyewakan empat rig darat dan satu rig lepas pantai per hari rig. Operator ditagih dengan tarif operasi, siaga, atau pindah. Di atas tarif harian ada layanan crew dan katering, sub-kontrak yang diteruskan, dan mobilisasi per hari rig. Enam puluh persen tagihan hari pindah diterima di muka dan diperhitungkan selama tiga bulan. Januari rig hampir penuh. Februari sepi: satu rig darat masuk perawatan besar dan utilisasi 83 ÷ 112, jadi sebagian biaya tetap tidak terserap dan bulan itu rugi. Maret permintaan rig darat (129) melebihi kapasitas (124), dipenuhi pro rata. THR, dividen, dan PPh 29 dibayar Maret, sehingga rekening koran ditarik lagi.

## 2. Angka masukan

| Bulan | Hari kalender | Inflasi | Indeks inflasi | Kenaikan upah | Indeks upah | Kurs USD |
|---|---|---|---|---|---|---|
| 2027-01 | 31 | 0,4% | 1,004 | 0% | 1 | 16.000 |
| 2027-02 | 28 | 0,3% | 1,007012 | 4% | 1,04 | 16.150 |
| 2027-03 | 31 | 0,5% | 1,01204706 | 0% | 1,04 | 16.300 |

| Kelas × kode | Diminta Jan / Feb / Mar | Tarif harian | Sengketa |
|---|---|---|---|
| rig darat × tarif operasi | 88 / 50 / 105 | 100.000.000 | 1% |
| rig darat × tarif siaga | 12 / 8 / 14 | 85.000.000 | 0% |
| rig darat × tarif pindah dan mobilisasi | 8 / 4 / 10 | 75.000.000 | 0% |
| rig lepas pantai × tarif operasi | 26 / 12 / 24 | 320.000.000 | 0% |
| rig lepas pantai × tarif siaga | 3 / 6 / 2 | 270.000.000 | 5% |
| rig lepas pantai × tarif pindah dan mobilisasi | 2 / 3 / 1 | 220.000.000 | 0% |

| Kelas | Rig dimiliki | Perawatan besar | Hari henti inspeksi | Jam henti kontraktor | Jam orang per hari rig | Jam alat per hari rig |
|---|---|---|---|---|---|---|
| rig darat | 4 | 0 / 1 / 0 | 2 / 0 / 0 | 3% / 2% / 4% | 144 | 20 |
| rig lepas pantai | 1 | 0 / 0 / 0 | 0 / 0 / 3 | 2% / 2% / 2% | 400 | 22 |

| Lini | Satuan per hari rig darat / lepas pantai | Tarif kontrak operasi / siaga / pindah | Ditolak |
|---|---|---|---|
| layanan tambahan crew dan katering | 1 / 1 | 6.000.000 / 6.000.000 / 6.000.000 | 1% |
| sub-kontrak dan sewa alat diteruskan | 0,3 / 0,5 | 25.000.000 / 0 / 0 | 4% |
| mobilisasi diamortisasi | 1 / 1 | 4.000.000 / 4.000.000 / 0 | 0% |

| Bahan | Pemakaian per hari rig darat / lepas pantai | Harga Jan / Feb / Mar (Rp) | Hari stok | Stok awal | Saldo awal |
|---|---|---|---|---|---|
| BBM | 1000 / 3000 | 13.500 / 13.800 / 13.800 | 7 | 150000 | 2.025.000.000 |
| lumpur dan bahan kimia pengeboran | 1 / 2 | 2.500.000 / 2.500.000 / 2.500.000 | 20 | 60 | 150.000.000 |
| mata bor | 0,04 / 0,06 | 160.000.000 / 161.500.000 / 163.000.000 | 45 | 6 | 950.000.000 |
| suku cadang dan bahan perawatan | 0,5 / 1 | 4.000.000 / 4.000.000 / 4.000.000 | 60 | 90 | 360.000.000 |
| jasa sub-kontrak dan sewa alat | 1 per satuan sub-kontrak | 20.000.000 / 20.000.000 / 20.000.000 | 0 | 0 | 0 |

| Kelompok | Orang | Dasar upah Jan | Lembur | Faktor THR / bonus | Utang THR awal | Utang gaji awal | Utang BPJS awal |
|---|---|---|---|---|---|---|---|
| LANGSUNG | 190 | 12.000.000 | 10% | 1 / 1 | 1.710.000.000 | 294.193.548 | 97.083.871 |
| TIDAK_LANGSUNG | 40 | 8.500.000 | 5% | 1 / 1 | 255.000.000 | 43.870.968 | 14.477.419 |
| STAF_PABRIK | 25 | 20.000.000 | 0% | 1 / 1 | 375.000.000 | 64.516.129 | 21.290.323 |
| JUAL | 6 | 18.000.000 | 0% | 1 / 1 | 81.000.000 | 13.935.484 | 4.598.710 |
| UMUM | 22 | 17.500.000 | 0% | 1 / 2 | 288.750.000 | 49.677.419 | 16.393.548 |

| Aset | Tujuan | Umur | Nilai sisa | Harga awal | Akumulasi awal |
|---|---|---|---|---|---|
| rig darat dan peralatan | PABRIK | 240 | 24.000.000.000 | 240.000.000.000 | 86.400.000.000 |
| rig lepas pantai dan peralatan | PABRIK | 300 | 42.000.000.000 | 420.000.000.000 | 90.720.000.000 |
| perawatan besar rig darat | PABRIK | 48 | 0 | 0 | 0 |
| kendaraan operasional | JUAL | 96 | 60.000.000 | 480.000.000 | 180.000.000 |
| peralatan kantor | UMUM | 36 | 0 | 120.000.000 | 60.000.000 |

Neraca pembuka: aset 539.680.000.000 (kas 12.000.000.000; aset modal kerja 43.990.000.000; aset tetap neto 483.240.000.000; pajak tangguhan 450.000.000); liabilitas 116.929.787.419 (modal kerja 14.929.787.419; pinjaman 102.000.000.000); ekuitas 422.750.212.581.

Sewa kamp (K-64): nilai kini 24 pembayaran 90.000.000 di muka, diskonto 1% per bulan = **1.931.023.901,72**; penyusutan ÷ 24 = 80.459.329,24 per bulan.

## 3. Januari 2027 (31 hari)

### a. Kapasitas dan volume (K-20..K-23a)
| Kelas | Kapasitas | Diminta | Terjual operasi / siaga / pindah | Terjual | Ditolak | Jam orang | Jam alat |
|---|---|---|---|---|---|---|---|
| rig darat | (4 − 0) × (31 − 2) = 116 | 108 | 88 / 12 / 8 | 108 | 0 | 15552 | 2160 |
| rig lepas pantai | (1 − 0) × (31 − 0) = 31 | 31 | 26 / 3 / 2 | 31 | 0 | 12400 | 682 |

Utilisasi total = 139 ÷ 147 = 94,5578%; faktor serap = min(1; 0,945578 ÷ 0,85) = **1**.

### b. Pendapatan (K-10..K-16)
| Kelas × kode | Kotor | Potongan henti | Disengketakan | Neto |
|---|---|---|---|---|
| rig darat × tarif operasi | 88 × 100.000.000 = 8.800.000.000,00 | 264.000.000,00 | 85.360.000,00 | 8.450.640.000,00 |
| rig darat × tarif siaga | 12 × 85.000.000 = 1.020.000.000,00 | 0,00 | 0,00 | 1.020.000.000,00 |
| rig darat × tarif pindah dan mobilisasi | 8 × 75.000.000 = 600.000.000,00 | 0,00 | 0,00 | 600.000.000,00 |
| rig lepas pantai × tarif operasi | 26 × 320.000.000 = 8.320.000.000,00 | 166.400.000,00 | 0,00 | 8.153.600.000,00 |
| rig lepas pantai × tarif siaga | 3 × 270.000.000 = 810.000.000,00 | 0,00 | 40.500.000,00 | 769.500.000,00 |
| rig lepas pantai × tarif pindah dan mobilisasi | 2 × 220.000.000 = 440.000.000,00 | 0,00 | 0,00 | 440.000.000,00 |

| Lini × kode | Volume | Tarif neto | Pendapatan |
|---|---|---|---|
| layanan tambahan crew dan katering × tarif operasi | 114 | 5.940.000 | 677.160.000,00 |
| layanan tambahan crew dan katering × tarif siaga | 15 | 5.940.000 | 89.100.000,00 |
| layanan tambahan crew dan katering × tarif pindah dan mobilisasi | 10 | 5.940.000 | 59.400.000,00 |
| sub-kontrak dan sewa alat diteruskan × tarif operasi | 39,4 | 24.000.000 | 945.600.000,00 |
| sub-kontrak dan sewa alat diteruskan × tarif siaga | 5,1 | 0 | 0,00 |
| sub-kontrak dan sewa alat diteruskan × tarif pindah dan mobilisasi | 3,4 | 0 | 0,00 |
| mobilisasi diamortisasi × tarif operasi | 114 | 4.000.000 | 456.000.000,00 |
| mobilisasi diamortisasi × tarif siaga | 15 | 4.000.000 | 60.000.000,00 |
| mobilisasi diamortisasi × tarif pindah dan mobilisasi | 10 | 0 | 0,00 |

| Kode tagih | Neto kapasitas | Layanan | Pendapatan neto | Aset kontrak (K-19a) |
|---|---|---|---|---|
| tarif operasi | 16.604.240.000,00 | 2.078.760.000,00 | 18.683.000.000,00 | 16.604.240.000,00 × 12 ÷ 31 = 6.427.447.741,94 |
| tarif siaga | 1.789.500.000,00 | 149.100.000,00 | 1.938.600.000,00 | 1.789.500.000,00 × 12 ÷ 31 = 692.709.677,42 |
| tarif pindah dan mobilisasi | 1.040.000.000,00 | 59.400.000,00 | 1.099.400.000,00 | 1.040.000.000,00 × 8 ÷ 31 = 268.387.096,77 |

**Pendapatan bersih = 21.721.000.000,00**

Mobilisasi di muka (K-18): diterima 60% × 1.040.000.000,00 = 624.000.000,00; diperhitungkan (624.000.000,00) ÷ 3 = 208.000.000,00; saldo 400.000.000,00 + 624.000.000,00 − 208.000.000,00 = **816.000.000,00**.

### c. Bahan (K-24..K-27)
| Bahan | Pakai | Target stok | Beli (satuan) | Beli (Rp) | Harga rata-rata | Pakai (Rp) | Saldo akhir (Rp) |
|---|---|---|---|---|---|---|---|
| BBM | 201000 | 125000 × 7 ÷ 31 = 28225,806452 | 201000 + 28225,806452 − 150000 = 79225,806452 | × 13.500 = 1.069.548.387,10 | 13.500,00 | 2.713.500.000,00 | 381.048.387,10 |
| lumpur dan bahan kimia pengeboran | 170 | 104 × 20 ÷ 31 = 67,096774 | 170 + 67,096774 − 60 = 177,096774 | × 2.500.000 = 442.741.935,48 | 2.500.000,00 | 425.000.000,00 | 167.741.935,48 |
| mata bor | 6,18 | 3,74 × 45 ÷ 31 = 5,429032 | 6,18 + 5,429032 − 6 = 5,609032 | × 160.000.000 = 897.445.161,29 | 159.138.601,76 | 983.476.558,85 | 863.968.602,44 |
| suku cadang dan bahan perawatan | 85 | 52 × 60 ÷ 31 = 100,645161 | 85 + 100,645161 − 90 = 95,645161 | × 4.000.000 = 382.580.645,16 | 4.000.000,00 | 340.000.000,00 | 402.580.645,16 |
| jasa sub-kontrak dan sewa alat | 47,9 | 29,1 × 0 ÷ 31 = 0 | 47,9 + 0 − 0 = 47,9 | × 20.000.000 = 958.000.000,00 | 20.000.000,00 | 958.000.000,00 | 0,00 |

### d. SDM (K-50..K-58)
| Kelompok | Dasar upah | Gaji + lembur | THR | Bonus | BPJS Kes / JHT / JKK / JKM / JP | Jumlah BPJS | Biaya SDM | Utang THR akhir | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 12.000.000 | 2.508.000.000,00 | 190.000.000,00 | 190.000.000,00 | 91.200.000 / 84.360.000 / 12.312.000 / 6.840.000 / 38.000.000 | 232.712.000,00 | 3.120.712.000,00 | 1.900.000.000,00 | 323.612.903,23 | 90.082.064,52 |
| TIDAK_LANGSUNG | 8.500.000 | 357.000.000,00 | 28.333.333,33 | 28.333.333,33 | 13.600.000 / 12.580.000 / 1.836.000 / 1.020.000 / 6.800.000 | 35.836.000,00 | 449.502.666,67 | 283.333.333,33 | 46.064.516,13 | 13.872.000,00 |
| STAF_PABRIK | 20.000.000 | 500.000.000,00 | 41.666.666,67 | 41.666.666,67 | 12.000.000 / 18.500.000 / 2.700.000 / 1.500.000 / 5.000.000 | 39.700.000,00 | 623.033.333,33 | 416.666.666,67 | 64.516.129,03 | 15.367.741,94 |
| JUAL | 18.000.000 | 108.000.000,00 | 9.000.000,00 | 9.000.000,00 | 2.880.000 / 3.996.000 / 583.200 / 324.000 / 1.200.000 | 8.983.200,00 | 134.983.200,00 | 90.000.000,00 | 13.935.483,87 | 3.477.367,74 |
| UMUM | 17.500.000 | 385.000.000,00 | 32.083.333,33 | 64.166.666,67 | 10.560.000 / 14.245.000 / 2.079.000 / 1.155.000 / 4.400.000 | 32.439.000,00 | 513.689.000,00 | 320.833.333,33 | 49.677.419,35 | 12.557.032,26 |

### e. Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba lepas |
|---|---|---|---|---|---|
| rig darat dan peralatan | 900.000.000,00 | 240.000.000.000 | 87.300.000.000,00 | 0 | 0,00 |
| rig lepas pantai dan peralatan | 1.260.000.000,00 | 420.000.000.000 | 91.980.000.000,00 | 0 | 0,00 |
| perawatan besar rig darat | 0,00 | 0 | 0,00 | 3.000.000.000 | 0,00 |
| kendaraan operasional | 4.375.000,00 | 480.000.000 | 184.375.000,00 | 0 | 0,00 |
| peralatan kantor | 3.333.333,33 | 120.000.000 | 63.333.333,33 | 0 | 0,00 |

Sewa: liabilitas 0,00 + tambahan 0,00 + bunga 0,00 − bayar 0,00 = 0,00; hak guna akhir 0,00. Biaya dibayar di muka: 300.000.000,00 + 600.000.000,00 − 75.000.000,00 = 825.000.000,00.

### f. Pool dan beban pokok (K-29..K-37)
| Pool | Bagian dasar | Variabel | Tetap | Tetap terserap | Ke rig darat | Ke rig lepas pantai | Mengikuti kegiatan |
|---|---|---|---|---|---|---|---|
| 1 SDM tidak langsung | 449.502.666,67 | 44.950.266,67 | 404.552.400,00 | 404.552.400,00 | 250.095.358,90 | 199.407.307,77 | 0,00 |
| 2 staf operasi | 623.033.333,33 | 0,00 | 623.033.333,33 | 623.033.333,33 | 346.644.762,45 | 276.388.570,88 | 0,00 |
| 3 penyusutan aset operasi | 2.160.000.000,00 | 0,00 | 2.160.000.000,00 | 2.160.000.000,00 | 1.641.660.802,25 | 518.339.197,75 | 0,00 |
| 4 listrik fasilitas | 90.360.000,00 | 45.180.000,00 | 45.180.000,00 | 45.180.000,00 | 68.676.143,56 | 21.683.856,44 | 85.601.040,00 |
| 5 air dan utilitas | 40.160.000,00 | 24.096.000,00 | 16.064.000,00 | 16.064.000,00 | 31.203.453,24 | 8.956.546,76 | 55.822.400,00 |
| 6 pemeliharaan peralatan | 451.800.000,00 | 180.720.000,00 | 271.080.000,00 | 271.080.000,00 | 343.380.717,80 | 108.419.282,20 | 428.005.200,00 |
| 7 pemeliharaan bangunan | 351.400.000,00 | 0,00 | 351.400.000,00 | 351.400.000,00 | 0,00 | 0,00 | 0,00 |
| 8 kebersihan dan keamanan | 381.520.000,00 | 0,00 | 381.520.000,00 | 381.520.000,00 | 0,00 | 0,00 | 0,00 |
| 9 keselamatan dan mutu | 120.480.000,00 | 0,00 | 120.480.000,00 | 120.480.000,00 | 93.610.359,71 | 26.869.640,29 | 0,00 |
| 10 asuransi operasi | 261.040.000,00 | 0,00 | 261.040.000,00 | 261.040.000,00 | 198.397.748,06 | 62.642.251,94 | 0,00 |

Beban kapasitas menganggur = pool 7 351.400.000,00 + pool 8 381.520.000,00 + (1 − faktor serap) × tetap delapan pool lain 3.901.429.733,33 = **732.920.000,00**.

| Kelas | Empat bahan | Upah langsung | Overhead (alokasi + kegiatan) | Beban pokok |
|---|---|---|---|---|
| rig darat | 2.631.478.759,59 | 3.120.712.000,00 × 15552 ÷ 27952 = 1.736.309.137,95 | 2.973.669.345,98 + 433.728.000,00 = 3.407.397.345,98 | 7.775.185.243,52 |
| rig lepas pantai | 1.830.497.799,27 | 3.120.712.000,00 × 12400 ÷ 27952 = 1.384.402.862,05 | 1.222.706.654,02 + 135.700.640,00 = 1.358.407.294,02 | 4.573.307.955,33 |

**Beban pokok penjualan** = 7.775.185.243,52 + 4.573.307.955,33 + sub-kontrak 958.000.000,00 + menganggur 732.920.000,00 = **14.039.413.198,85**. Biaya operasi tunai (K-38) = 2.266.188.640,00.

### g. Piutang dan beban usaha (K-40..K-45, K-90)
| Kode tagih | Piutang | Cadangan |
|---|---|---|
| tarif operasi | (18.683.000.000,00 − 0,00) × 1,11 × 60 ÷ 31 = 40.138.316.129,03 | × 1% = 401.383.161,29 |
| tarif siaga | (1.938.600.000,00 − 0,00) × 1,11 × 75 ÷ 31 = 5.206.079.032,26 | × 2% = 104.121.580,65 |
| tarif pindah dan mobilisasi | (1.099.400.000,00 − 208.000.000,00) × 1,11 × 45 ÷ 31 = 1.436.304.193,55 | × 1% = 14.363.041,94 |

Beban kerugian piutang = 519.867.783,87 − 395.000.000,00 = 124.867.783,87.

**Beban penjualan** = promosi 40.160.000,00 + listing 0,00 + SDM JUAL 134.983.200,00 + penyusutan 4.375.000,00 + kerugian piutang 124.867.783,87 + beban khusus 60.000.000,00 = **364.385.983,87**.

**Beban umum** = tunai 285.000.000 × 1,004 = 286.140.000,00 + SDM UMUM 513.689.000,00 + penyusutan 3.333.333,33 + imbalan kerja 4.000.000,00 + amortisasi 75.000.000,00 + biaya bersama 50.000.000,00 = **932.162.333,33**.

### h. Laba rugi dan pajak (K-83..K-87, K-100)
| Pos | Hitungan | Nilai |
|---|---|---|
| Laba kotor | 21.721.000.000,00 − 14.039.413.198,85 | 7.681.586.801,15 |
| Lain-lain | laba lepas 0,00 + input 0,00 − provisi 120.000.000,00 | −120.000.000,00 |
| Laba usaha | laba kotor − beban penjualan − beban umum + lain-lain | 6.265.038.483,94 |
| Penyusutan total | 2.160.000.000,00 + 4.375.000,00 + 3.333.333,33 + hak guna 0,00 | 2.167.708.333,33 |
| EBITDA | laba usaha + penyusutan | 8.432.746.817,28 |
| Beban keuangan | 100.000.000.000,00 × 9,5% ÷ 12 + 2.000.000.000,00 × 12% ÷ 12 + bunga sewa 0,00 − pendapatan bunga 25.000.000,00 | 786.666.666,67 |
| Laba sebelum pajak |  | 5.478.371.817,28 |
| PPh tahun berjalan | max(0; 5.518.371.817,28) × 22% | 1.214.041.799,80 |
| Pajak kini | 1.214.041.799,80 − 0,00 | 1.214.041.799,80 |
| Pajak tangguhan | 450.000.000,00 − 450.000.000,00 | 0,00 |
| **Laba bersih** |  | **4.264.330.017,48** |
| OCI / laba komprehensif |  | 0,00 / 4.264.330.017,48 |

### i. PPN, PPh, dan modal kerja (K-80..K-96)
| Pos | Hitungan | Nilai |
|---|---|---|
| PPN keluaran | (18.683.000.000,00 + 1.938.600.000,00 + 1.515.400.000,00) × 11% | 2.435.070.000,00 |
| Dasar beli non-bahan | umum 286.140.000,00 + operasi 2.266.188.640,00 + promosi 40.160.000,00 + listing 0,00 + khusus 60.000.000,00 | 2.652.488.640,00 |
| PPN masukan | (bahan 3.750.316.129,03 + non-bahan 2.652.488.640,00 + belanja modal 3.000.000.000,00) × 11% × 0,9 | 930.877.672,13 |
| Saldo PPN | 1.800.000.000,00 + 2.435.070.000,00 − 930.877.672,13 − setoran 1.800.000.000,00 | 1.504.192.327,87 |
| Utang PPh | 900.000.000,00 + 1.214.041.799,80 − 450.000.000,00 − 0,00 | 1.664.041.799,80 |
| Utang usaha | 3.750.316.129,03 × 1,099 × 45 ÷ 31 | 5.982.964.005,20 |
| Utang lain-lain | 2.652.488.640,00 × 1,099 × 30 ÷ 31 | 2.821.050.014,86 |
| Akrual | (286.140.000,00 + 2.266.188.640,00) × 6 ÷ 31 | 493.999.091,61 |
| Imbalan kerja | 2.500.000.000,00 + 4.000.000,00 − 0,00 + 0,00 | 2.504.000.000,00 |
| Provisi | 400.000.000,00 + 120.000.000,00 − 0,00 | 520.000.000,00 |
| Aset modal kerja | 46.780.699.354,84 − 519.867.783,87 + 1.815.339.570,18 + 7.388.544.516,13 + 825.000.000,00 | 56.289.715.657,28 |
| Liabilitas modal kerja | 5.982.964.005,20 + 2.821.050.014,86 + 493.999.091,61 + 3.010.833.333,33 + 497.806.451,61 + 135.356.206,45 + 333.166.666,67 + 2.504.000.000,00 + 1.664.041.799,80 + 1.504.192.327,87 + 520.000.000,00 + 816.000.000,00 | 20.283.409.897,41 |

Urutan liabilitas modal kerja: utang usaha, utang lain-lain, akrual, THR, gaji, BPJS, bonus, imbalan kerja, PPh, PPN, provisi, mobilisasi di muka.

### j. Arus kas dan neraca (K-71, K-102, K-103)
| Pos | Hitungan | Nilai |
|---|---|---|
| Operasi | 4.264.330.017,48 + 2.167.708.333,33 + (0,00) − 0,00 − (56.289.715.657,28 − 43.990.000.000,00) + (20.283.409.897,41 − 14.929.787.419,00) − 0,00 | −514.054.828,06 |
| Investasi | 0,00 − 3.000.000.000,00 | −3.000.000.000,00 |
| Pendanaan sebelum revolver | − angsuran 2.500.000.000,00 − pokok sewa 0,00 − dividen 0,00 | −2.500.000.000,00 |
| Kas sebelum revolver | 12.000.000.000,00 + ketiganya | 5.985.945.171,94 |
| Tarik (lunas) revolver | terhadap kas minimum 8.000.000.000 | 2.014.054.828,06 |
| **Kas akhir** | metode langsung: 12.000.000.000,00 + 11.027.826.129,03 − 17.041.880.957,09 + (2.014.054.828,06) | **8.000.000.000,00** |
| Aset | 8.000.000.000,00 + 56.289.715.657,28 + 481.072.291.666,67 + AdP 3.000.000.000,00 + hak guna 0,00 + 450.000.000,00 | 548.812.007.323,94 |
| Liabilitas | 20.283.409.897,41 + 97.500.000.000,00 + 4.014.054.828,06 + 0,00 | 121.797.464.725,47 |
| Ekuitas | 250.000.000.000,00 + 177.014.542.598,48 + (0,00) | 427.014.542.598,48 |
| Aset − liabilitas − ekuitas |  | 0,00 |

## 4. Februari 2027 (28 hari)

### a. Kapasitas dan volume (K-20..K-23a)
| Kelas | Kapasitas | Diminta | Terjual operasi / siaga / pindah | Terjual | Ditolak | Jam orang | Jam alat |
|---|---|---|---|---|---|---|---|
| rig darat | (4 − 1) × (28 − 0) = 84 | 62 | 50 / 8 / 4 | 62 | 0 | 8928 | 1240 |
| rig lepas pantai | (1 − 0) × (28 − 0) = 28 | 21 | 12 / 6 / 3 | 21 | 0 | 8400 | 462 |

Utilisasi total = 83 ÷ 112 = 74,1071%; faktor serap = min(1; 0,741071 ÷ 0,85) = **0,871848739**.

### b. Pendapatan (K-10..K-16)
| Kelas × kode | Kotor | Potongan henti | Disengketakan | Neto |
|---|---|---|---|---|
| rig darat × tarif operasi | 50 × 100.000.000 = 5.000.000.000,00 | 100.000.000,00 | 49.000.000,00 | 4.851.000.000,00 |
| rig darat × tarif siaga | 8 × 85.000.000 = 680.000.000,00 | 0,00 | 0,00 | 680.000.000,00 |
| rig darat × tarif pindah dan mobilisasi | 4 × 75.000.000 = 300.000.000,00 | 0,00 | 0,00 | 300.000.000,00 |
| rig lepas pantai × tarif operasi | 12 × 320.000.000 = 3.840.000.000,00 | 76.800.000,00 | 0,00 | 3.763.200.000,00 |
| rig lepas pantai × tarif siaga | 6 × 270.000.000 = 1.620.000.000,00 | 0,00 | 81.000.000,00 | 1.539.000.000,00 |
| rig lepas pantai × tarif pindah dan mobilisasi | 3 × 220.000.000 = 660.000.000,00 | 0,00 | 0,00 | 660.000.000,00 |

| Lini × kode | Volume | Tarif neto | Pendapatan |
|---|---|---|---|
| layanan tambahan crew dan katering × tarif operasi | 62 | 5.940.000 | 368.280.000,00 |
| layanan tambahan crew dan katering × tarif siaga | 14 | 5.940.000 | 83.160.000,00 |
| layanan tambahan crew dan katering × tarif pindah dan mobilisasi | 7 | 5.940.000 | 41.580.000,00 |
| sub-kontrak dan sewa alat diteruskan × tarif operasi | 21 | 24.000.000 | 504.000.000,00 |
| sub-kontrak dan sewa alat diteruskan × tarif siaga | 5,4 | 0 | 0,00 |
| sub-kontrak dan sewa alat diteruskan × tarif pindah dan mobilisasi | 2,7 | 0 | 0,00 |
| mobilisasi diamortisasi × tarif operasi | 62 | 4.000.000 | 248.000.000,00 |
| mobilisasi diamortisasi × tarif siaga | 14 | 4.000.000 | 56.000.000,00 |
| mobilisasi diamortisasi × tarif pindah dan mobilisasi | 7 | 0 | 0,00 |

| Kode tagih | Neto kapasitas | Layanan | Pendapatan neto | Aset kontrak (K-19a) |
|---|---|---|---|---|
| tarif operasi | 8.614.200.000,00 | 1.120.280.000,00 | 9.734.480.000,00 | 8.614.200.000,00 × 12 ÷ 28 = 3.691.800.000,00 |
| tarif siaga | 2.219.000.000,00 | 139.160.000,00 | 2.358.160.000,00 | 2.219.000.000,00 × 12 ÷ 28 = 951.000.000,00 |
| tarif pindah dan mobilisasi | 960.000.000,00 | 41.580.000,00 | 1.001.580.000,00 | 960.000.000,00 × 8 ÷ 28 = 274.285.714,29 |

**Pendapatan bersih = 13.094.220.000,00**

Mobilisasi di muka (K-18): diterima 60% × 960.000.000,00 = 576.000.000,00; diperhitungkan (624.000.000,00 + 576.000.000,00) ÷ 3 = 400.000.000,00; saldo 816.000.000,00 + 576.000.000,00 − 400.000.000,00 = **992.000.000,00**.

### c. Bahan (K-24..K-27)
| Bahan | Pakai | Target stok | Beli (satuan) | Beli (Rp) | Harga rata-rata | Pakai (Rp) | Saldo akhir (Rp) |
|---|---|---|---|---|---|---|---|
| BBM | 125000 | 205000 × 7 ÷ 28 = 51250 | 125000 + 51250 − 28225,806452 = 148024,193548 | × 13.800 = 2.042.733.870,97 | 13.751,96 | 1.718.994.509,27 | 704.787.748,80 |
| lumpur dan bahan kimia pengeboran | 104 | 178 × 20 ÷ 28 = 127,142857 | 104 + 127,142857 − 67,096774 = 164,046083 | × 2.500.000 = 410.115.207,37 | 2.500.000,00 | 260.000.000,00 | 317.857.142,86 |
| mata bor | 3,74 | 6,58 × 45 ÷ 28 = 10,575 | 3,74 + 10,575 − 5,429032 = 8,885968 | × 161.500.000 = 1.435.083.790,32 | 160.604.428,41 | 600.660.562,27 | 1.698.391.830,49 |
| suku cadang dan bahan perawatan | 52 | 89 × 60 ÷ 28 = 190,714286 | 52 + 190,714286 − 100,645161 = 142,069124 | × 4.000.000 = 568.276.497,70 | 4.000.000,00 | 208.000.000,00 | 762.857.142,86 |
| jasa sub-kontrak dan sewa alat | 29,1 | 50,7 × 0 ÷ 28 = 0 | 29,1 + 0 − 0 = 29,1 | × 20.000.000 = 582.000.000,00 | 20.000.000,00 | 582.000.000,00 | 0,00 |

### d. SDM (K-50..K-58)
| Kelompok | Dasar upah | Gaji + lembur | THR | Bonus | BPJS Kes / JHT / JKK / JKM / JP | Jumlah BPJS | Biaya SDM | Utang THR akhir | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 12.480.000 | 2.608.320.000,00 | 197.600.000,00 | 197.600.000,00 | 91.200.000 / 87.734.400 / 12.804.480 / 7.113.600 / 38.000.000 | 236.852.480,00 | 3.240.372.480,00 | 2.097.600.000,00 | 372.617.142,86 | 101.508.205,71 |
| TIDAK_LANGSUNG | 8.840.000 | 371.280.000,00 | 29.466.666,67 | 29.466.666,67 | 14.144.000 / 13.083.200 / 1.909.440 / 1.060.800 / 7.072.000 | 37.269.440,00 | 467.482.773,33 | 312.800.000,00 | 53.040.000,00 | 15.972.617,14 |
| STAF_PABRIK | 20.800.000 | 520.000.000,00 | 43.333.333,33 | 43.333.333,33 | 12.000.000 / 19.240.000 / 2.808.000 / 1.560.000 / 5.000.000 | 40.608.000,00 | 647.274.666,67 | 460.000.000,00 | 74.285.714,29 | 17.403.428,57 |
| JUAL | 18.720.000 | 112.320.000,00 | 9.360.000,00 | 9.360.000,00 | 2.880.000 / 4.155.840 / 606.528 / 336.960 / 1.200.000 | 9.179.328,00 | 140.219.328,00 | 99.360.000,00 | 16.045.714,29 | 3.933.997,71 |
| UMUM | 18.200.000 | 400.400.000,00 | 33.366.666,67 | 66.733.333,33 | 10.560.000 / 14.814.800 / 2.162.160 / 1.201.200 / 4.400.000 | 33.138.160,00 | 533.638.160,00 | 354.200.000,00 | 57.200.000,00 | 14.202.068,57 |

### e. Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba lepas |
|---|---|---|---|---|---|
| rig darat dan peralatan | 900.000.000,00 | 240.000.000.000 | 88.200.000.000,00 | 0 | 0,00 |
| rig lepas pantai dan peralatan | 1.260.000.000,00 | 420.000.000.000 | 93.240.000.000,00 | 0 | 0,00 |
| perawatan besar rig darat | 0,00 | 0 | 0,00 | 8.000.000.000 | 0,00 |
| kendaraan operasional | 4.375.000,00 | 480.000.000 | 188.750.000,00 | 0 | 0,00 |
| peralatan kantor | 3.333.333,33 | 120.000.000 | 66.666.666,67 | 0 | 0,00 |

Sewa: liabilitas 0,00 + tambahan 1.931.023.901,72 + bunga 0,00 − bayar 90.000.000,00 = 1.841.023.901,72; hak guna akhir 1.850.564.572,48. Biaya dibayar di muka: 825.000.000,00 + 0,00 − 75.000.000,00 = 750.000.000,00.

### f. Pool dan beban pokok (K-29..K-37)
| Pool | Bagian dasar | Variabel | Tetap | Tetap terserap | Ke rig darat | Ke rig lepas pantai | Mengikuti kegiatan |
|---|---|---|---|---|---|---|---|
| 1 SDM tidak langsung | 467.482.773,33 | 46.748.277,33 | 420.734.496,00 | 366.816.840,00 | 213.083.412,25 | 200.481.705,08 | 0,00 |
| 2 staf operasi | 647.274.666,67 | 0,00 | 647.274.666,67 | 564.325.602,24 | 290.760.559,60 | 273.565.042,64 | 0,00 |
| 3 penyusutan aset operasi | 2.240.459.329,24 | 0,00 | 2.240.459.329,24 | 1.953.341.642,09 | 1.423.116.119,97 | 530.225.522,12 | 0,00 |
| 4 listrik fasilitas | 90.631.080,00 | 45.315.540,00 | 45.315.540,00 | 39.508.296,43 | 61.798.799,75 | 23.025.036,68 | 51.418.032,72 |
| 5 air dan utilitas | 40.280.480,00 | 24.168.288,00 | 16.112.192,00 | 14.047.394,29 | 28.546.654,24 | 9.669.028,05 | 33.432.798,40 |
| 6 pemeliharaan peralatan | 453.155.400,00 | 181.262.160,00 | 271.893.240,00 | 237.049.778,57 | 304.763.104,48 | 113.548.834,09 | 257.090.163,60 |
| 7 pemeliharaan bangunan | 251.753.000,00 | 0,00 | 251.753.000,00 | 219.490.535,71 | 0,00 | 0,00 | 0,00 |
| 8 kebersihan dan keamanan | 382.664.560,00 | 0,00 | 382.664.560,00 | 333.625.614,29 | 0,00 | 0,00 | 0,00 |
| 9 keselamatan dan mutu | 120.841.440,00 | 0,00 | 120.841.440,00 | 105.355.457,14 | 78.699.257,14 | 26.656.200,00 | 0,00 |
| 10 asuransi operasi | 261.823.120,00 | 0,00 | 261.823.120,00 | 228.270.157,14 | 166.307.282,52 | 61.962.874,62 | 0,00 |

Beban kapasitas menganggur = pool 7 251.753.000,00 + pool 8 382.664.560,00 + (1 − faktor serap) × tetap delapan pool lain 4.024.454.023,90 = **1.150.156.416,00**.

| Kelas | Empat bahan | Upah langsung | Overhead (alokasi + kegiatan) | Beban pokok |
|---|---|---|---|---|
| rig darat | 1.529.920.259,06 | 3.240.372.480,00 × 8928 ÷ 17328 = 1.669.554.795,79 | 2.567.075.189,96 + 249.738.976,00 = 2.816.814.165,96 | 6.016.289.220,82 |
| rig lepas pantai | 1.257.734.812,47 | 3.240.372.480,00 × 8400 ÷ 17328 = 1.570.817.684,21 | 1.239.134.243,27 + 92.202.018,72 = 1.331.336.261,99 | 4.159.888.758,67 |

**Beban pokok penjualan** = 6.016.289.220,82 + 4.159.888.758,67 + sub-kontrak 582.000.000,00 + menganggur 1.150.156.416,00 = **11.908.334.395,50**. Biaya operasi tunai (K-38) = 1.943.090.074,72.

### g. Piutang dan beban usaha (K-40..K-45, K-90)
| Kode tagih | Piutang | Cadangan |
|---|---|---|
| tarif operasi | (9.734.480.000,00 − 0,00) × 1,11 × 60 ÷ 28 = 23.154.156.000,00 | × 1% = 231.541.560,00 |
| tarif siaga | (2.358.160.000,00 − 0,00) × 1,11 × 75 ÷ 28 = 7.011.315.000,00 | × 2% = 140.226.300,00 |
| tarif pindah dan mobilisasi | (1.001.580.000,00 − 400.000.000,00) × 1,11 × 45 ÷ 28 = 1.073.175.750,00 | × 1% = 10.731.757,50 |

Beban kerugian piutang = 382.499.617,50 − 519.867.783,87 = −137.368.166,37.

**Beban penjualan** = promosi 40.280.480,00 + listing 180.000.000,00 + SDM JUAL 140.219.328,00 + penyusutan 4.375.000,00 + kerugian piutang −137.368.166,37 + beban khusus 60.000.000,00 = **287.506.641,63**.

**Beban umum** = tunai 285.000.000 × 1,007012 = 286.998.420,00 + SDM UMUM 533.638.160,00 + penyusutan 3.333.333,33 + imbalan kerja 4.000.000,00 + amortisasi 75.000.000,00 + biaya bersama 50.000.000,00 = **952.969.913,33**.

### h. Laba rugi dan pajak (K-83..K-87, K-100)
| Pos | Hitungan | Nilai |
|---|---|---|
| Laba kotor | 13.094.220.000,00 − 11.908.334.395,50 | 1.185.885.604,50 |
| Lain-lain | laba lepas 0,00 + input 15.000.000,00 − provisi 0,00 | 15.000.000,00 |
| Laba usaha | laba kotor − beban penjualan − beban umum + lain-lain | −39.590.950,46 |
| Penyusutan total | 2.160.000.000,00 + 4.375.000,00 + 3.333.333,33 + hak guna 80.459.329,24 | 2.248.167.662,57 |
| EBITDA | laba usaha + penyusutan | 2.208.576.712,11 |
| Beban keuangan | 97.500.000.000,00 × 9,5% ÷ 12 + 4.014.054.828,06 × 12% ÷ 12 + bunga sewa 0,00 − pendapatan bunga 22.000.000,00 | 790.015.548,28 |
| Laba sebelum pajak |  | −829.606.498,74 |
| PPh tahun berjalan | max(0; 4.728.765.318,54) × 22% | 1.040.328.370,08 |
| Pajak kini | 1.040.328.370,08 − 1.214.041.799,80 | −173.713.429,72 |
| Pajak tangguhan | 450.000.000,00 − 470.000.000,00 | −20.000.000,00 |
| **Laba bersih** |  | **−635.893.069,02** |
| OCI / laba komprehensif |  | 0,00 / −635.893.069,02 |

### i. PPN, PPh, dan modal kerja (K-80..K-96)
| Pos | Hitungan | Nilai |
|---|---|---|
| PPN keluaran | (9.734.480.000,00 + 2.358.160.000,00 + 1.177.580.000,00) × 11% | 1.459.724.200,00 |
| Dasar beli non-bahan | umum 286.998.420,00 + operasi 1.943.090.074,72 + promosi 40.280.480,00 + listing 180.000.000,00 + khusus 60.000.000,00 | 2.510.368.974,72 |
| PPN masukan | (bahan 5.038.209.366,36 + non-bahan 2.510.368.974,72 + belanja modal 5.000.000.000,00) × 11% × 0,9 | 1.242.309.255,77 |
| Saldo PPN | 1.504.192.327,87 + 1.459.724.200,00 − 1.242.309.255,77 − setoran 1.504.192.327,87 | 217.414.944,23 |
| Utang PPh | 1.664.041.799,80 + −173.713.429,72 − 450.000.000,00 − 0,00 | 1.040.328.370,08 |
| Utang usaha | 5.038.209.366,36 × 1,099 × 45 ÷ 28 | 8.898.737.293,33 |
| Utang lain-lain | 2.510.368.974,72 × 1,099 × 30 ÷ 28 | 2.955.959.467,73 |
| Akrual | (286.998.420,00 + 1.943.090.074,72) × 6 ÷ 28 | 477.876.106,01 |
| Imbalan kerja | 2.504.000.000,00 + 4.000.000,00 − 6.000.000,00 + 0,00 | 2.502.000.000,00 |
| Provisi | 520.000.000,00 + 0,00 − 0,00 | 520.000.000,00 |
| Aset modal kerja | 31.238.646.750,00 − 382.499.617,50 + 3.483.893.865,00 + 4.917.085.714,29 + 750.000.000,00 | 40.007.126.711,79 |
| Liabilitas modal kerja | 8.898.737.293,33 + 2.955.959.467,73 + 477.876.106,01 + 3.323.960.000,00 + 573.188.571,43 + 153.020.317,71 + 679.660.000,00 + 2.502.000.000,00 + 1.040.328.370,08 + 217.414.944,23 + 520.000.000,00 + 992.000.000,00 | 22.334.145.070,53 |

Urutan liabilitas modal kerja: utang usaha, utang lain-lain, akrual, THR, gaji, BPJS, bonus, imbalan kerja, PPh, PPN, provisi, mobilisasi di muka.

### j. Arus kas dan neraca (K-71, K-102, K-103)
| Pos | Hitungan | Nilai |
|---|---|---|
| Operasi | −635.893.069,02 + 2.248.167.662,57 + (−20.000.000,00) − 0,00 − (40.007.126.711,79 − 56.289.715.657,28) + (22.334.145.070,53 − 20.283.409.897,41) − 0,00 | 19.925.598.712,16 |
| Investasi | 0,00 − 5.000.000.000,00 | −5.000.000.000,00 |
| Pendanaan sebelum revolver | − angsuran 2.500.000.000,00 − pokok sewa 90.000.000,00 − dividen 0,00 | −2.590.000.000,00 |
| Kas sebelum revolver | 8.000.000.000,00 + ketiganya | 20.335.598.712,16 |
| Tarik (lunas) revolver | terhadap kas minimum 8.000.000.000 | −4.014.054.828,06 |
| **Kas akhir** | metode langsung: 8.000.000.000,00 + 32.780.455.606,68 − 20.444.856.894,52 + (−4.014.054.828,06) | **16.321.543.884,11** |
| Aset | 16.321.543.884,11 + 40.007.126.711,79 + 478.904.583.333,33 + AdP 8.000.000.000,00 + hak guna 1.850.564.572,48 + 470.000.000,00 | 545.553.818.501,71 |
| Liabilitas | 22.334.145.070,53 + 95.000.000.000,00 + 0,00 + 1.841.023.901,72 | 119.175.168.972,25 |
| Ekuitas | 250.000.000.000,00 + 176.378.649.529,46 + (0,00) | 426.378.649.529,46 |
| Aset − liabilitas − ekuitas |  | 0,00 |

## 5. Maret 2027 (31 hari)

### a. Kapasitas dan volume (K-20..K-23a)
| Kelas | Kapasitas | Diminta | Terjual operasi / siaga / pindah | Terjual | Ditolak | Jam orang | Jam alat |
|---|---|---|---|---|---|---|---|
| rig darat | (4 − 0) × (31 − 0) = 124 | 129 | 100,930233 / 13,457364 / 9,612403 | 124 | 5 | 17856 | 2480 |
| rig lepas pantai | (1 − 0) × (31 − 3) = 28 | 27 | 24 / 2 / 1 | 27 | 0 | 10800 | 594 |

Permintaan melebihi kapasitas: tiap kode tagih × kapasitas ÷ jumlah permintaan (124 ÷ 129).

Utilisasi total = 151 ÷ 152 = 99,3421%; faktor serap = min(1; 0,993421 ÷ 0,85) = **1**.

### b. Pendapatan (K-10..K-16)
| Kelas × kode | Kotor | Potongan henti | Disengketakan | Neto |
|---|---|---|---|---|
| rig darat × tarif operasi | 100,930233 × 100.000.000 = 10.093.023.255,81 | 403.720.930,23 | 96.893.023,26 | 9.592.409.302,33 |
| rig darat × tarif siaga | 13,457364 × 85.000.000 = 1.143.875.968,99 | 0,00 | 0,00 | 1.143.875.968,99 |
| rig darat × tarif pindah dan mobilisasi | 9,612403 × 75.000.000 = 720.930.232,56 | 0,00 | 0,00 | 720.930.232,56 |
| rig lepas pantai × tarif operasi | 24 × 320.000.000 = 7.680.000.000,00 | 153.600.000,00 | 0,00 | 7.526.400.000,00 |
| rig lepas pantai × tarif siaga | 2 × 270.000.000 = 540.000.000,00 | 0,00 | 27.000.000,00 | 513.000.000,00 |
| rig lepas pantai × tarif pindah dan mobilisasi | 1 × 220.000.000 = 220.000.000,00 | 0,00 | 0,00 | 220.000.000,00 |

| Lini × kode | Volume | Tarif neto | Pendapatan |
|---|---|---|---|
| layanan tambahan crew dan katering × tarif operasi | 124,930233 | 5.940.000 | 742.085.581,40 |
| layanan tambahan crew dan katering × tarif siaga | 15,457364 | 5.940.000 | 91.816.744,19 |
| layanan tambahan crew dan katering × tarif pindah dan mobilisasi | 10,612403 | 5.940.000 | 63.037.674,42 |
| sub-kontrak dan sewa alat diteruskan × tarif operasi | 42,27907 | 24.000.000 | 1.014.697.674,42 |
| sub-kontrak dan sewa alat diteruskan × tarif siaga | 5,037209 | 0 | 0,00 |
| sub-kontrak dan sewa alat diteruskan × tarif pindah dan mobilisasi | 3,383721 | 0 | 0,00 |
| mobilisasi diamortisasi × tarif operasi | 124,930233 | 4.000.000 | 499.720.930,23 |
| mobilisasi diamortisasi × tarif siaga | 15,457364 | 4.000.000 | 61.829.457,36 |
| mobilisasi diamortisasi × tarif pindah dan mobilisasi | 10,612403 | 0 | 0,00 |

| Kode tagih | Neto kapasitas | Layanan | Pendapatan neto | Aset kontrak (K-19a) |
|---|---|---|---|---|
| tarif operasi | 17.118.809.302,33 | 2.256.504.186,05 | 19.375.313.488,37 | 17.118.809.302,33 × 12 ÷ 31 = 6.626.635.858,96 |
| tarif siaga | 1.656.875.968,99 | 153.646.201,55 | 1.810.522.170,54 | 1.656.875.968,99 × 12 ÷ 31 = 641.371.342,84 |
| tarif pindah dan mobilisasi | 940.930.232,56 | 63.037.674,42 | 1.003.967.906,98 | 940.930.232,56 × 8 ÷ 31 = 242.820.705,18 |

**Pendapatan bersih = 22.189.803.565,89**

Mobilisasi di muka (K-18): diterima 60% × 940.930.232,56 = 564.558.139,53; diperhitungkan (624.000.000,00 + 576.000.000,00 + 564.558.139,53) ÷ 3 = 588.186.046,51; saldo 992.000.000,00 + 564.558.139,53 − 588.186.046,51 = **968.372.093,02**.

### c. Bahan (K-24..K-27)
| Bahan | Pakai | Target stok | Beli (satuan) | Beli (Rp) | Harga rata-rata | Pakai (Rp) | Saldo akhir (Rp) |
|---|---|---|---|---|---|---|---|
| BBM | 205000 | 205000 × 7 ÷ 31 = 46290,322581 | 205000 + 46290,322581 − 51250 = 200040,322581 | × 13.800 = 2.760.556.451,61 | 13.790,20 | 2.826.991.321,39 | 638.352.879,02 |
| lumpur dan bahan kimia pengeboran | 178 | 178 × 20 ÷ 31 = 114,83871 | 178 + 114,83871 − 127,142857 = 165,695853 | × 2.500.000 = 414.239.631,34 | 2.500.000,00 | 445.000.000,00 | 287.096.774,19 |
| mata bor | 6,58 | 6,58 × 45 ÷ 31 = 9,551613 | 6,58 + 9,551613 − 10,575 = 5,556613 | × 163.000.000 = 905.727.903,23 | 161.429.594,76 | 1.062.206.733,49 | 1.541.913.000,23 |
| suku cadang dan bahan perawatan | 89 | 89 × 60 ÷ 31 = 172,258065 | 89 + 172,258065 − 190,714286 = 70,543779 | × 4.000.000 = 282.175.115,21 | 4.000.000,00 | 356.000.000,00 | 689.032.258,06 |
| jasa sub-kontrak dan sewa alat | 50,7 | 50,7 × 0 ÷ 31 = 0 | 50,7 + 0 − 0 = 50,7 | × 20.000.000 = 1.014.000.000,00 | 20.000.000,00 | 1.014.000.000,00 | 0,00 |

### d. SDM (K-50..K-58)
| Kelompok | Dasar upah | Gaji + lembur | THR | Bonus | BPJS Kes / JHT / JKK / JKM / JP | Jumlah BPJS | Biaya SDM | Utang THR akhir | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 12.480.000 | 2.608.320.000,00 | 197.600.000,00 | 197.600.000,00 | 91.200.000 / 87.734.400 / 12.804.480 / 7.113.600 / 38.000.000 | 236.852.480,00 | 3.240.372.480,00 | 0,00 | 336.557.419,35 | 91.684.830,97 |
| TIDAK_LANGSUNG | 8.840.000 | 371.280.000,00 | 29.466.666,67 | 29.466.666,67 | 14.144.000 / 13.083.200 / 1.909.440 / 1.060.800 / 7.072.000 | 37.269.440,00 | 467.482.773,33 | 0,00 | 47.907.096,77 | 14.426.880,00 |
| STAF_PABRIK | 20.800.000 | 520.000.000,00 | 43.333.333,33 | 43.333.333,33 | 12.000.000 / 19.240.000 / 2.808.000 / 1.560.000 / 5.000.000 | 40.608.000,00 | 647.274.666,67 | 0,00 | 67.096.774,19 | 15.719.225,81 |
| JUAL | 18.720.000 | 112.320.000,00 | 9.360.000,00 | 9.360.000,00 | 2.880.000 / 4.155.840 / 606.528 / 336.960 / 1.200.000 | 9.179.328,00 | 140.219.328,00 | 0,00 | 14.492.903,23 | 3.553.288,26 |
| UMUM | 18.200.000 | 400.400.000,00 | 33.366.666,67 | 66.733.333,33 | 10.560.000 / 14.814.800 / 2.162.160 / 1.201.200 / 4.400.000 | 33.138.160,00 | 533.638.160,00 | 0,00 | 51.664.516,13 | 12.827.674,84 |

### e. Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba lepas |
|---|---|---|---|---|---|
| rig darat dan peralatan | 900.000.000,00 | 240.000.000.000 | 89.100.000.000,00 | 0 | 0,00 |
| rig lepas pantai dan peralatan | 1.260.000.000,00 | 420.000.000.000 | 94.500.000.000,00 | 0 | 0,00 |
| perawatan besar rig darat | 166.666.666,67 | 8.000.000.000 | 166.666.666,67 | 0 | 0,00 |
| kendaraan operasional | 0,00 | 0 | 0,00 | 0 | 28.750.000,00 |
| peralatan kantor | 3.333.333,33 | 120.000.000 | 70.000.000,00 | 0 | 0,00 |

Sewa: liabilitas 1.841.023.901,72 + tambahan 0,00 + bunga 18.410.239,02 − bayar 90.000.000,00 = 1.769.434.140,74; hak guna akhir 1.770.105.243,24. Biaya dibayar di muka: 750.000.000,00 + 0,00 − 75.000.000,00 = 675.000.000,00.

### f. Pool dan beban pokok (K-29..K-37)
| Pool | Bagian dasar | Variabel | Tetap | Tetap terserap | Ke rig darat | Ke rig lepas pantai | Mengikuti kegiatan |
|---|---|---|---|---|---|---|---|
| 1 SDM tidak langsung | 467.482.773,33 | 46.748.277,33 | 420.734.496,00 | 420.734.496,00 | 291.295.798,46 | 176.186.974,87 | 0,00 |
| 2 staf operasi | 647.274.666,67 | 0,00 | 647.274.666,67 | 647.274.666,67 | 403.326.927,97 | 243.947.738,69 | 0,00 |
| 3 penyusutan aset operasi | 2.407.125.995,90 | 0,00 | 2.407.125.995,90 | 2.407.125.995,90 | 1.941.988.441,72 | 465.137.554,19 | 0,00 |
| 4 listrik fasilitas | 91.084.235,40 | 45.542.117,70 | 45.542.117,70 | 45.542.117,70 | 73.483.703,25 | 17.600.532,15 | 93.330.979,87 |
| 5 air dan utilitas | 40.481.882,40 | 24.289.129,44 | 16.192.752,96 | 16.192.752,96 | 33.243.400,12 | 7.238.482,28 | 61.127.642,42 |
| 6 pemeliharaan peralatan | 455.421.177,00 | 182.168.470,80 | 273.252.706,20 | 273.252.706,20 | 367.418.516,25 | 88.002.660,75 | 466.654.899,37 |
| 7 pemeliharaan bangunan | 404.818.824,00 | 0,00 | 404.818.824,00 | 404.818.824,00 | 0,00 | 0,00 | 0,00 |
| 8 kebersihan dan keamanan | 384.577.882,80 | 0,00 | 384.577.882,80 | 384.577.882,80 | 0,00 | 0,00 | 0,00 |
| 9 keselamatan dan mutu | 121.445.647,20 | 0,00 | 121.445.647,20 | 121.445.647,20 | 99.730.200,35 | 21.715.446,85 | 0,00 |
| 10 asuransi operasi | 263.132.235,60 | 0,00 | 263.132.235,60 | 263.132.235,60 | 212.286.253,83 | 50.845.981,77 | 0,00 |

Beban kapasitas menganggur = pool 7 404.818.824,00 + pool 8 384.577.882,80 + (1 − faktor serap) × tetap delapan pool lain 4.194.700.618,23 = **789.396.706,80**.

| Kelas | Empat bahan | Upah langsung | Overhead (alokasi + kegiatan) | Beban pokok |
|---|---|---|---|---|
| rig darat | 3.068.675.784,39 | 3.240.372.480,00 × 17856 ÷ 28656 = 2.019.126.570,45 | 3.422.773.241,96 + 501.975.341,76 = 3.924.748.583,72 | 9.012.550.938,55 |
| rig lepas pantai | 1.621.522.270,49 | 3.240.372.480,00 × 10800 ÷ 28656 = 1.221.245.909,55 | 1.070.675.371,55 + 119.138.179,90 = 1.189.813.551,45 | 4.032.581.731,49 |

**Beban pokok penjualan** = 9.012.550.938,55 + 4.032.581.731,49 + sub-kontrak 1.014.000.000,00 + menganggur 789.396.706,80 = **14.848.529.376,85**. Biaya operasi tunai (K-38) = 2.382.075.406,06.

### g. Piutang dan beban usaha (K-40..K-45, K-90)
| Kode tagih | Piutang | Cadangan |
|---|---|---|
| tarif operasi | (19.375.313.488,37 − 0,00) × 1,11 × 60 ÷ 31 = 41.625.673.494,37 | × 1% = 416.256.734,94 |
| tarif siaga | (1.810.522.170,54 − 0,00) × 1,11 × 75 ÷ 31 = 4.862.128.087,02 | × 2% = 97.242.561,74 |
| tarif pindah dan mobilisasi | (1.003.967.906,98 − 588.186.046,51) × 1,11 × 45 ÷ 31 = 669.945.288,07 | × 1% = 6.699.452,88 |

Beban kerugian piutang = 520.198.749,56 − 382.499.617,50 = 137.699.132,06.

**Beban penjualan** = promosi 40.481.882,40 + listing 0,00 + SDM JUAL 140.219.328,00 + penyusutan 0,00 + kerugian piutang 137.699.132,06 + beban khusus 75.000.000,00 = **393.400.342,46**.

**Beban umum** = tunai 285.000.000 × 1,01204706 = 288.433.412,10 + SDM UMUM 533.638.160,00 + penyusutan 3.333.333,33 + imbalan kerja 4.000.000,00 + amortisasi 75.000.000,00 + biaya bersama 50.000.000,00 = **954.404.905,43**.

### h. Laba rugi dan pajak (K-83..K-87, K-100)
| Pos | Hitungan | Nilai |
|---|---|---|
| Laba kotor | 22.189.803.565,89 − 14.848.529.376,85 | 7.341.274.189,05 |
| Lain-lain | laba lepas 28.750.000,00 + input 0,00 − provisi 0,00 | 28.750.000,00 |
| Laba usaha | laba kotor − beban penjualan − beban umum + lain-lain | 6.022.218.941,15 |
| Penyusutan total | 2.326.666.666,67 + 0,00 + 3.333.333,33 + hak guna 80.459.329,24 | 2.410.459.329,24 |
| EBITDA | laba usaha + penyusutan | 8.432.678.270,39 |
| Beban keuangan | 95.000.000.000,00 × 9,5% ÷ 12 + 0,00 × 12% ÷ 12 + bunga sewa 18.410.239,02 − pendapatan bunga 18.000.000,00 | 752.493.572,35 |
| Laba sebelum pajak |  | 5.269.725.368,80 |
| PPh tahun berjalan | max(0; 10.038.490.687,33) × 22% | 2.208.467.951,21 |
| Pajak kini | 2.208.467.951,21 − 1.040.328.370,08 | 1.168.139.581,14 |
| Pajak tangguhan | 470.000.000,00 − 460.000.000,00 | 10.000.000,00 |
| **Laba bersih** |  | **4.091.585.787,66** |
| OCI / laba komprehensif |  | −5.000.000,00 / 4.086.585.787,66 |

### i. PPN, PPh, dan modal kerja (K-80..K-96)
| Pos | Hitungan | Nilai |
|---|---|---|
| PPN keluaran | (19.375.313.488,37 + 1.810.522.170,54 + 980.340.000,00) × 11% | 2.438.279.322,48 |
| Dasar beli non-bahan | umum 288.433.412,10 + operasi 2.382.075.406,06 + promosi 40.481.882,40 + listing 0,00 + khusus 75.000.000,00 | 2.785.990.700,56 |
| PPN masukan | (bahan 5.376.699.101,38 + non-bahan 2.785.990.700,56 + belanja modal 0,00) × 11% × 0,9 | 808.106.290,39 |
| Saldo PPN | 217.414.944,23 + 2.438.279.322,48 − 808.106.290,39 − setoran 217.414.944,23 | 1.630.173.032,09 |
| Utang PPh | 1.040.328.370,08 + 1.168.139.581,14 − 450.000.000,00 − 900.000.000,00 | 858.467.951,21 |
| Utang usaha | 5.376.699.101,38 × 1,099 × 45 ÷ 31 | 8.577.569.485,77 |
| Utang lain-lain | 2.785.990.700,56 × 1,099 × 30 ÷ 31 | 2.963.035.916,05 |
| Akrual | (288.433.412,10 + 2.382.075.406,06) × 6 ÷ 31 | 516.872.674,48 |
| Imbalan kerja | 2.502.000.000,00 + 4.000.000,00 − 0,00 + 5.000.000,00 | 2.511.000.000,00 |
| Provisi | 520.000.000,00 + 0,00 − 50.000.000,00 | 470.000.000,00 |
| Aset modal kerja | 47.157.746.869,47 − 520.198.749,56 + 3.156.394.911,51 + 7.510.827.906,98 + 675.000.000,00 | 57.979.770.938,39 |
| Liabilitas modal kerja | 8.577.569.485,77 + 2.963.035.916,05 + 516.872.674,48 + 0,00 + 517.718.709,68 + 138.211.899,87 + 1.026.153.333,33 + 2.511.000.000,00 + 858.467.951,21 + 1.630.173.032,09 + 470.000.000,00 + 968.372.093,02 | 20.177.575.095,51 |

Urutan liabilitas modal kerja: utang usaha, utang lain-lain, akrual, THR, gaji, BPJS, bonus, imbalan kerja, PPh, PPN, provisi, mobilisasi di muka.

### j. Arus kas dan neraca (K-71, K-102, K-103)
| Pos | Hitungan | Nilai |
|---|---|---|
| Operasi | 4.091.585.787,66 + 2.410.459.329,24 + (10.000.000,00) − 28.750.000,00 − (57.979.770.938,39 − 40.007.126.711,79) + (20.177.575.095,51 − 22.334.145.070,53) − 5.000.000,00 | −13.650.919.084,72 |
| Investasi | 320.000.000,00 − 0,00 | 320.000.000,00 |
| Pendanaan sebelum revolver | − angsuran 2.500.000.000,00 − pokok sewa 71.589.760,98 − dividen 4.000.000.000,00 | −6.571.589.760,98 |
| Kas sebelum revolver | 16.321.543.884,11 + ketiganya | −3.580.964.961,59 |
| Tarik (lunas) revolver | terhadap kas minimum 8.000.000.000 | 11.580.964.961,59 |
| **Kas akhir** | metode langsung: 16.321.543.884,11 + 6.429.612.669,24 − 26.332.121.514,94 + (11.580.964.961,59) | **8.000.000.000,00** |
| Aset | 8.000.000.000,00 + 57.979.770.938,39 + 484.283.333.333,33 + AdP 0,00 + hak guna 1.770.105.243,24 + 460.000.000,00 | 552.493.209.514,96 |
| Liabilitas | 20.177.575.095,51 + 92.500.000.000,00 + 11.580.964.961,59 + 1.769.434.140,74 | 126.027.974.197,84 |
| Ekuitas | 250.000.000.000,00 + 176.470.235.317,12 + (−5.000.000,00) | 426.465.235.317,12 |
| Aset − liabilitas − ekuitas |  | 0,00 |

## 6. Pemeriksaan sendiri

54 identitas diperiksa dengan pecahan penuh; yang selisihnya bukan nol: 0.

| Identitas | Selisih Jan / Feb / Mar |
|---|---|
| aset = liabilitas + ekuitas | 0 / 0 / 0 |
| kas akhir = kas awal + arus bersih | 0 / 0 / 0 |
| kas tidak langsung = kas langsung | 0 / 0 / 0 |
| pool dasar = alokasi + menganggur | 0 / 0 / 0 |
| gerak habis ke kelas | 0 / 0 / 0 |
| menganggur = p7 + p8 + (1-fs) x tetap 8 pool lain | 0 / 0 / 0 |
| SDM langsung = upah kelas | 0 / 0 / 0 |
| bahan dipakai = bahan kelas + lini | 0 / 0 / 0 |
| terjual + ditolak = diminta | 0 / 0 / 0 |
| beban pokok = semua biaya operasi | 0 / 0 / 0 |
| mutasi BBM | 0 / 0 / 0 |
| mutasi lumpur dan bahan kimia pengeboran | 0 / 0 / 0 |
| mutasi mata bor | 0 / 0 / 0 |
| mutasi suku cadang dan bahan perawatan | 0 / 0 / 0 |
| mutasi jasa sub-kontrak dan sewa alat | 0 / 0 / 0 |
| mutasi muka tarif operasi | 0 / 0 / 0 |
| mutasi muka tarif siaga | 0 / 0 / 0 |
| mutasi muka tarif pindah dan mobilisasi | 0 / 0 / 0 |

## 7. Akun TB

Baris `AKUN:` di `kunci.csv` memakai debit positif dan kredit negatif, dengan isi menurut KEBIJAKAN O.2. Tiap bulan jumlah semua akun neraca tepat nol, dan jumlah semua akun laba rugi sama dengan negatif laba bersih kumulatif ditambah saldo IDLE. Akun `HPP` hanya berisi nilai kelima bahan yang dipakai, termasuk jasa sub-kontrak (K-24, K-27), kumulatif; ini bukan beban pokok penjualan laporan. Akun `KAPITALISASI_BUNGA` nol dan tidak diberi baris.

| Bahan dipakai (Rp) | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| BBM | 2.713.500.000,00 | 1.718.994.509,27 | 2.826.991.321,39 |
| lumpur dan bahan kimia pengeboran | 425.000.000,00 | 260.000.000,00 | 445.000.000,00 |
| mata bor | 983.476.558,85 | 600.660.562,27 | 1.062.206.733,49 |
| suku cadang dan bahan perawatan | 340.000.000,00 | 208.000.000,00 | 356.000.000,00 |
| jasa sub-kontrak dan sewa alat | 958.000.000,00 | 582.000.000,00 | 1.014.000.000,00 |
| Jumlah bulan itu | 5.419.976.558,85 | 3.369.655.071,54 | 5.704.198.054,88 |
| **Saldo akun HPP** | **5.419.976.558,85** | **8.789.631.630,39** | **14.493.829.685,27** |
| Pembanding: saldo awal + pembelian kumulatif − saldo akhir | 3.485.000.000,00 + 3.750.316.129,03 − 1.815.339.570,18 | 3.485.000.000,00 + 8.788.525.495,39 − 3.483.893.865,00 | 3.485.000.000,00 + 14.165.224.596,77 − 3.156.394.911,51 |
