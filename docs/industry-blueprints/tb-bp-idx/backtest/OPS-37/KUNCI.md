# KUNCI OPS-37: skenario rekaan angkutan barang truk (REKAAN)

Semua angka di berkas ini REKAAN. Dihitung dengan skrip aritmetika penyusun kunci (pecahan penuh) dari `KEBIJAKAN.md` OPS-37 dan `masukan/` apa adanya, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma adalah desimal, titik pemisah ribuan. Trip, ban, dan unit boleh pecahan (K-01).

## 1. Cerita bisnis

Sebuah perusahaan angkutan barang rekaan menjalankan empat kelas truk: **truk engkel** (30 unit), **truk tronton** (40), **trailer kontainer** (20), dan **truk tangki** (10). Tiga jenis order dilayani: **kontrak dedicated** (tarif per trip), **order spot** (tarif per ton, sebagian dengan truk vendor), dan **muatan balik** (tarif per ton). Klaim susut dan surcharge BBM berlaku di sel tertentu saja.

Januari: 4 truk tronton dibeli (beroperasi mulai Februari), dibiayai pencairan kredit investasi, dan rekening koran hampir tidak berkurang karena kas sebelum rekening koran hanya sedikit di atas kas minimum. Februari: volume turun, utilisasi 71,38% di bawah kapasitas normal 82% sehingga timbul beban kapasitas menganggur; 2 truk engkel kelolaan dilepas, rekening koran dilunasi penuh, sewa lahan pool dan peralatan bengkel baru mulai, bonus dibayar. Maret: volume pulih, 2 truk tangki dibeli, THR dan dividen dibayar, kendaraan pemasaran dilepas, dan rekening koran ditarik lagi untuk menjaga kas minimum.

## 2. Angka masukan dalam bahasa biasa

### Kalender (K-05) dan indeks (K-07)
| Bulan | Hari kalender | Hari libur | Hari kerja | Inflasi bulan itu | Indeks inflasi | Kenaikan upah | Indeks upah |
|---|---|---|---|---|---|---|---|
| Januari | 31 | 5 | 26 | 0,4% | 1,004 | 5% | 1,05 |
| Februari | 28 | 4 | 24 | 0,6% | 1,010024 | 0% | 1,05 |
| Maret | 31 | 5 | 26 | 0,5% | 1,01507412 | 0% | 1,05 |

Semua input skenario kosong, tidak ada valuta asing.

### Kelas armada (K-10, K-11, K-20, K-21, K-26, K-27, K-29)
| Kelas | Unit 31 Des 2026 | Hari servis Jan / Feb / Mar | Libur tetap jalan | Sopir per truk | Trip per hari jalan | Kapasitas (ton) | Porsi jarak balik | Perjalanan balik bermuatan | Solar per km | Ban ÷ umur (km) | Pelumas per km | Biaya servis ÷ interval km | Servis per unit per bulan | Premi per unit per tahun | Porsi klaim asuransi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| truk engkel | 30 | 2 / 2 / 2 | 3 | 1 | 1,5 | 5 | 50% | 15% | 0,12 | 6 ÷ 60.000 | 0,002 | 2.500.000 ÷ 10.000 | 0 | 4.000.000 | 30% |
| truk tronton | 40 | 2 / 3 / 2 | 3 | 2 | 0,5 | 20 | 50% | 20% | 0,3 | 10 ÷ 70.000 | 0,004 | 6.000.000 ÷ 15.000 | 0 | 12.000.000 | 60% |
| trailer kontainer | 20 | 2 / 2 / 3 | 4 | 1,2 | 1 | 25 | 50% | 10% | 0,38 | 22 ÷ 80.000 | 0,005 | 7.000.000 ÷ 15.000 | 0 | 15.000.000 | 50% |
| truk tangki | 10 | 2 / 2 / 2 | 4 | 2 | 0,8 | 16 | 50% | 0% | 0,28 | 10 ÷ 70.000 | 0,004 | 6.000.000 ÷ 12.000 | 750.000 | 14.000.000 | 70% |

### Kelas armada × jenis order (K-12..K-15, K-24, K-25, K-52)
| Kelas | Jenis order | Trip Jan / Feb / Mar | Porsi vendor | Tarif vendor | Tarif per trip kontrak | Tarif per ton | Ton per trip | Surcharge Jan / Feb / Mar | Jam lewat × tarif | Potongan | Susut × rasio klaim | Jarak (km) | Jam jalan + henti | Uang jalan | Biaya rute | Penanganan per ton | Premi sopir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| truk engkel | kontrak dedicated | 700 / 640 / 720 | 0% | 0 | 1.600.000 | kosong | 4,5 | 0 / 0 / 0 | 0 × 0 | 0% | 0% × 0 | 60 | 2 + 2,5 | 150.000 | 0 | 0 | 50.000 |
| truk engkel | order spot | 300 / 170 / 320 | 10% | 1.300.000 | kosong | 380.000 | 4 | 40.000 / 40.000 / 40.000 | 0 × 0 | 0% | 0% × 0 | 80 | 2,5 + 3 | 180.000 | 0 | 15.000 | 60.000 |
| truk engkel | muatan balik | 100 / 50 / 110 | 0% | 0 | kosong | 250.000 | 3,5 | 0 / 0 / 0 | 0 × 0 | 0% | 0% × 0 | 50 | 1,5 + 2 | 100.000 | 0 | 0 | 40.000 |
| truk tronton | kontrak dedicated | 300 / 270 / 320 | 0% | 0 | 9.500.000 | kosong | 18 | 0 / 0 / 0 | 1 × 100.000 | 3% | 0% × 0 | 350 | 8 + 6 | 1.200.000 | 0 | 0 | 300.000 |
| truk tronton | order spot | 150 / 80 / 170 | 20% | 7.600.000 | kosong | 520.000 | 17 | 350.000 / 350.000 / 450.000 | 0 × 0 | 0% | 0,2% × 1,5 | 400 | 9 + 6 | 1.350.000 | 0 | 12.000 | 320.000 |
| truk tronton | muatan balik | 60 / 25 / 70 | 0% | 0 | kosong | 350.000 | 14 | 0 / 0 / 0 | 0 × 0 | 0% | 0,2% × 1,5 | 300 | 7 + 5 | 900.000 | 0 | 0 | 250.000 |
| trailer kontainer | kontrak dedicated | 350 / 300 / 360 | 0% | 0 | 2.200.000 | kosong | 22 | 0 / 0 / 0 | 0 × 0 | 2% | 0% × 0 | 40 | 1,5 + 3 | 220.000 | 85.000 | 0 | 70.000 |
| trailer kontainer | order spot | 120 / 60 / 130 | 15% | 2.000.000 | kosong | 110.000 | 21 | 0 / 0 / 0 | 2 × 75.000 | 0% | 0% × 0 | 60 | 2 + 3,5 | 260.000 | 85.000 | 0 | 80.000 |
| trailer kontainer | muatan balik | 40 / 15 / 45 | 0% | 0 | kosong | 70.000 | 18 | 0 / 0 / 0 | 0 × 0 | 0% | 0% × 0 | 40 | 1,5 + 2,5 | 180.000 | 85.000 | 0 | 60.000 |
| truk tangki | kontrak dedicated | 170 / 150 / 185 | 0% | 0 | 5.500.000 | kosong | 15,5 | 150.000 / 150.000 / 250.000 | 0 × 0 | 0% | 0,3% × 2 | 150 | 4 + 3 | 500.000 | 0 | 0 | 150.000 |
| truk tangki | order spot | 20 / 10 / 25 | 0% | 0 | kosong | 400.000 | 15 | 0 / 0 / 0 | 0 × 0 | 0% | 0,4% × 2 | 200 | 5 + 3 | 650.000 | 0 | 0 | 180.000 |

Truk tangki × muatan balik kosong seluruhnya.

### Input operasi (K-21..K-23)
| Input | Kelompok | Selisih pemakaian | Harga beli Jan / Feb / Mar | Hari stok | Stok awal | Saldo awal Rp |
|---|---|---|---|---|---|---|
| solar | BBM | 3% | 12.500 / 12.500 / 13.000 | 3 | 18.000 | 225.000.000 |
| ban | PERAWATAN | 0% | 3.200.000 / 3.200.000 / 3.200.000 | 30 | 60 | 192.000.000 |
| pelumas | PERAWATAN | 2% | 55.000 / 55.000 / 57.000 | 20 | 600 | 33.000.000 |

Hari kasbon 4; hari klaim asuransi cair 45.

### Pool biaya armada (K-29..K-31)
| No | Pool | Dasar per bulan (harga Des 2026) | Tarif per unit-hari siap Jan / Feb / Mar | Porsi variabel | Basis alokasi |
|---|---|---|---|---|---|
| 1 | sdm tidak langsung | dihitung | - | 20% | orang-hari siap |
| 2 | staf armada | dihitung | - | kosong | orang-hari siap |
| 3 | penyusutan armada | dihitung | - | kosong | unit-hari siap |
| 4 | asuransi armada | dihitung | - | kosong | unit-hari siap |
| 5 | izin dan uji berkala | 35.000.000 | - | kosong | unit-hari siap |
| 6 | pemeliharaan pool | 45.000.000 | 6.000 / 6.000 / 6.000 | 40% | unit-hari siap |
| 7 | telematika | 15.000.000 | - | kosong | unit-hari siap |
| 8 | utilitas pool | 12.000.000 | 2.500 / 2.500 / 3.000 | 50% | unit-hari siap |
| 9 | rumah tangga pool | 8.000.000 | - | kosong | orang-hari siap |

Utilisasi kapasitas normal 82%; porsi biaya bersama engine 100%.

### SDM (K-50..K-58)
| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Faktor THR | Faktor bonus | Utang THR awal | Utang bonus awal | Utang gaji awal | Utang BPJS awal |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 165 | 4.300.000 | 600.000 | 10% | 1 | 0,5 | 606.375.000 | 202.125.000 | 104.322.581 | 34.426.452 |
| TIDAK_LANGSUNG | 10 | 4.500.000 | 500.000 | 5% | 1 | 0,5 | 37.500.000 | 12.500.000 | 6.451.613 | 2.129.032 |
| STAF_PABRIK | 12 | 7.000.000 | 1.000.000 | 0% | 1 | 1 | 72.000.000 | 24.000.000 | 12.387.097 | 4.087.742 |
| JUAL | 8 | 6.000.000 | 1.000.000 | 0% | 1 | 1 | 42.000.000 | 14.000.000 | 7.225.806 | 2.384.516 |
| UMUM | 14 | 8.500.000 | 2.000.000 | 0% | 1 | 1 | 110.250.000 | 36.750.000 | 18.967.742 | 6.259.355 |

Tarif jam harian Rp 12.000. THR dibayar bulan 3, bonus bulan 2. BPJS: Kesehatan 4% (batas 12.000.000), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10.000.000). Hari gaji belum dibayar 5, BPJS belum disetor 10. Imbalan kerja 12.000.000 / 12.000.000 / 12.000.000; pesangon 0 / 30.000.000 / 0; pengukuran kembali 0 / 0 / 15.000.000.

### Beban, aset register, sewa, pendanaan, pajak
| Beban umum (dasar, harga Des 2026) | Departemen | Rp per bulan |
|---|---|---|
| L1.10.SEWA_KANTOR_DASAR | keuangan | 20.000.000 |
| L1.10.UTIL_KANTOR_DASAR | SDM dan umum | 6.000.000 |
| L1.10.KOMUNIKASI_DASAR | SDM dan umum | 4.000.000 |
| L1.10.ATK_DASAR | SDM dan umum | 2.500.000 |
| L1.10.PROFESIONAL_DASAR | keuangan | 15.000.000 |
| L1.10.TI_DASAR | keuangan | 9.000.000 |
| L1.10.TI_DASAR | SDM dan umum | 3.000.000 |
| L1.10.BANK_DASAR | keuangan | 1.500.000 |

Biaya bersama grup 20.000.000 / 20.000.000 / 20.000.000 × porsi 25%. Promosi dasar Rp 15.000.000. Listing kontrak dedicated 0 / 10.000.000 / 0. Beban penjualan khusus order spot 12.000.000 / 9.000.000 / 13.000.000. Komisi order spot 2%. Hari piutang 45 / 30 / 21 dan cadangan 1% / 2% / 2% (urut jenis order). Hari akrual 5; hari utang input 14; hari utang lain 21. Uang muka pelanggan order spot 40.000.000 / 30.000.000 / 45.000.000; uang muka pemasok 30.000.000 / 30.000.000 / 20.000.000.

| Aset register | Tujuan | Umur (bulan) | Nilai sisa | Tanggal perolehan | Harga awal | Akumulasi awal | Catatan |
|---|---|---|---|---|---|---|---|
| armada lama truk engkel | PABRIK | 96 | 2.100.000.000 | 2023-01 | 10.500.000.000 | 3.150.000.000 | - |
| armada lama truk tronton | PABRIK | 120 | 7.200.000.000 | 2022-07 | 36.000.000.000 | 9.720.000.000 | - |
| armada lama trailer kontainer | PABRIK | 120 | 4.400.000.000 | 2021-01 | 22.000.000.000 | 8.800.000.000 | - |
| armada lama truk tangki | PABRIK | 120 | 1.600.000.000 | 2024-01 | 8.000.000.000 | 1.536.000.000 | - |
| peralatan bengkel baru | PABRIK | 60 | 20.000.000 | - | 0 | 0 | capex Januari 120.000.000; capex Februari 150.000.000; siap Februari |
| kendaraan pemasaran | JUAL | 96 | 48.000.000 | 2023-01 | 240.000.000 | 96.000.000 | dilepas Maret seharga 150.000.000 |
| peralatan kantor | UMUM | 36 | 0 | 2025-07 | 36.000.000 | 18.000.000 | - |

Aset kelolaan engine: 6 truk engkel bernilai buku Rp 1.500.000.000, sisa umur 40 bulan; harga beli tronton Rp 950.000.000 dan tangki Rp 880.000.000, umur ekonomis 120 bulan; harga jual engkel dilepas Rp 260.000.000.

Sewa `lahan pool` (tujuan PABRIK): mulai Februari, 36 bulan, Rp 25.000.000 per bulan di muka, diskonto 12% per tahun. Biaya dibayar di muka: saldo awal Rp 6.000.000 dengan sisa masa 2 bulan; pembayaran Januari Rp 24.000.000 bermasa 12 bulan. Provisi: beban 3.000.000 / 40.000.000 / 3.000.000; pemakaian 0 / 0 / 5.000.000.

Kredit investasi: saldo awal Rp 14.000.000.000, bunga 10%, pencairan 3.000.000.000 / 0 / 0, angsuran 150.000.000 / 150.000.000 / 175.000.000. Rekening koran: saldo awal Rp 800.000.000, bunga 12%, plafon Rp 3.000.000.000; kas minimum Rp 1.500.000.000. Dividen 0 / 0 / 1.500.000.000.

PPN 11%, porsi PPN masukan dapat dikreditkan 90%. PPh badan 22%; koreksi fiskal 5.000.000 / 5.000.000 / 5.000.000; rugi fiskal awal Rp 60.000.000; PPh 25 120.000.000 / 120.000.000 / 120.000.000; PPh 29 0 / 0 / 60.000.000. Pajak tangguhan neto akhir bulan 12.000.000 / 9.000.000 / 5.000.000 (pembuka 15.000.000). Pendapatan bunga 1.500.000 / 1.500.000 / 1.500.000; lain-lain 0 / 2.000.000 / 0.

### Saldo pembuka 31 Des 2026
Jumlah aset 66.842.000.000; jumlah liabilitas 18.161.141.936; modal 30.000.000.000; saldo laba 18.680.858.064. Seimbang. Aset modal kerja pembuka 9.371.000.000; liabilitas modal kerja pembuka 3.361.141.936.

## 3. Hitungan tangan Januari 2027 (2027-01, 31 hari, hari kerja 26, indeks inflasi 1,004, indeks upah 1,05)

### 3.1 Armada, hari siap, awak (K-10, K-11)
| Kelas | Unit tersedia (akhir bulan lalu) | Unit akhir = tersedia + baru − dilepas | Hari siap = hari kerja + libur jalan − servis | Unit-hari siap | Kebutuhan awak | Orang-hari siap |
|---|---|---|---|---|---|---|
| truk engkel | 30 | 30 + 0 − 0 = 30 | 26 + 3 − 2 = 27 | 30 × 27 = 810 | 30 × 1 = 30 | 30 × 27 = 810 |
| truk tronton | 40 | 40 + 4 − 0 = 44 | 26 + 3 − 2 = 27 | 40 × 27 = 1.080 | 40 × 2 = 80 | 80 × 27 = 2.160 |
| trailer kontainer | 20 | 20 + 0 − 0 = 20 | 26 + 4 − 2 = 28 | 20 × 28 = 560 | 20 × 1,2 = 24 | 24 × 28 = 672 |
| truk tangki | 10 | 10 + 0 − 0 = 10 | 26 + 4 − 2 = 28 | 10 × 28 = 280 | 10 × 2 = 20 | 20 × 28 = 560 |

Jumlah unit-hari siap 2.730; jumlah orang-hari siap 4.202; jumlah kebutuhan awak 154.

### 3.2 Trip dan pendapatan (K-12..K-16)
| Kelas | Jenis order | Trip | Vendor | Armada sendiri | Tarif per trip | Tarif dasar = trip × tarif | Surcharge | Waktu tunggu | Potongan | Klaim susut | Pendapatan neto |
|---|---|---|---|---|---|---|---|---|---|---|---|
| truk engkel | kontrak dedicated | 700 | 0 | 700 | kontrak 1.600.000 | 700 × 1.600.000 = 1.120.000.000 | 0 | 0 | 0 | 0 | 1.120.000.000 |
| truk engkel | order spot | 300 | 30 | 270 | 380.000 × min(4; 5) = 1.520.000 | 300 × 1.520.000 = 456.000.000 | 300 × 40.000 = 12.000.000 | 0 | 0 | 0 | 468.000.000 |
| truk engkel | muatan balik | 100 | 0 | 100 | 250.000 × min(3,5; 5) = 875.000 | 100 × 875.000 = 87.500.000 | 0 | 0 | 0 | 0 | 87.500.000 |
| truk tronton | kontrak dedicated | 300 | 0 | 300 | kontrak 9.500.000 | 300 × 9.500.000 = 2.850.000.000 | 0 | 300 × 1 × 100.000 = 30.000.000 | 3% × tarif dasar = 85.500.000 | 0 | 2.794.500.000 |
| truk tronton | order spot | 150 | 30 | 120 | 520.000 × min(17; 20) = 8.840.000 | 150 × 8.840.000 = 1.326.000.000 | 150 × 350.000 = 52.500.000 | 0 | 0 | 0,2% × 1,5 × tarif dasar = 3.978.000 | 1.374.522.000 |
| truk tronton | muatan balik | 60 | 0 | 60 | 350.000 × min(14; 20) = 4.900.000 | 60 × 4.900.000 = 294.000.000 | 0 | 0 | 0 | 0,2% × 1,5 × tarif dasar = 882.000 | 293.118.000 |
| trailer kontainer | kontrak dedicated | 350 | 0 | 350 | kontrak 2.200.000 | 350 × 2.200.000 = 770.000.000 | 0 | 0 | 2% × tarif dasar = 15.400.000 | 0 | 754.600.000 |
| trailer kontainer | order spot | 120 | 18 | 102 | 110.000 × min(21; 25) = 2.310.000 | 120 × 2.310.000 = 277.200.000 | 0 | 120 × 2 × 75.000 = 18.000.000 | 0 | 0 | 295.200.000 |
| trailer kontainer | muatan balik | 40 | 0 | 40 | 70.000 × min(18; 25) = 1.260.000 | 40 × 1.260.000 = 50.400.000 | 0 | 0 | 0 | 0 | 50.400.000 |
| truk tangki | kontrak dedicated | 170 | 0 | 170 | kontrak 5.500.000 | 170 × 5.500.000 = 935.000.000 | 170 × 150.000 = 25.500.000 | 0 | 0 | 0,3% × 2 × tarif dasar = 5.610.000 | 954.890.000 |
| truk tangki | order spot | 20 | 0 | 20 | 400.000 × min(15; 16) = 6.000.000 | 20 × 6.000.000 = 120.000.000 | 0 | 0 | 0 | 0,4% × 2 × tarif dasar = 960.000 | 119.040.000 |

Pendapatan neto per jenis order: kontrak dedicated 5.623.990.000,00; order spot 2.256.762.000,00; muatan balik 431.018.000,00. **Pendapatan bersih = 8.311.770.000,00**.

### 3.3 Km dan pemakaian input (K-20, K-21)
| Kelas | Km bermuatan = Σ trip sendiri × jarak | Porsi km kosong | Km total | Solar (liter) | Ban | Pelumas (liter) |
|---|---|---|---|---|---|---|
| truk engkel | 700 × 60 + 270 × 80 + 100 × 50 = 68.600 | 0,5 × (1 − 0,15) = 0,425 | 68.600 ÷ 0,575 = 119.304,347826 | 119.304,347826 × 0,12 × 1,03 = 14.746,017391 | 119.304,347826 × 6 ÷ 60.000 = 11,930435 | 119.304,347826 × 0,002 × 1,02 = 243,38087 |
| truk tronton | 300 × 350 + 120 × 400 + 60 × 300 = 171.000 | 0,5 × (1 − 0,2) = 0,4 | 171.000 ÷ 0,6 = 285.000 | 285.000 × 0,3 × 1,03 = 88.065 | 285.000 × 10 ÷ 70.000 = 40,714286 | 285.000 × 0,004 × 1,02 = 1.162,8 |
| trailer kontainer | 350 × 40 + 102 × 60 + 40 × 40 = 21.720 | 0,5 × (1 − 0,1) = 0,45 | 21.720 ÷ 0,55 = 39.490,909091 | 39.490,909091 × 0,38 × 1,03 = 15.456,741818 | 39.490,909091 × 22 ÷ 80.000 = 10,86 | 39.490,909091 × 0,005 × 1,02 = 201,403636 |
| truk tangki | 170 × 150 + 20 × 200 = 29.500 | 0,5 × (1 − 0) = 0,5 | 29.500 ÷ 0,5 = 59.000 | 59.000 × 0,28 × 1,03 = 17.015,6 | 59.000 × 10 ÷ 70.000 = 8,428571 | 59.000 × 0,004 × 1,02 = 240,72 |

### 3.4 Pembelian dan persediaan input (K-22, K-23)
| Input | Pemakaian | Target stok = pemakaian bulan berikut × hari stok ÷ hari kalender | Dibeli = maks(0; pemakaian + target − stok awal) | Stok akhir | Nilai pembelian = dibeli × harga | Harga rata-rata = (saldo awal + pembelian) ÷ (stok awal + dibeli) | Nilai dipakai | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| solar | 135.283,359209 | 102.412,61502 × 3 ÷ 31 = 9.910,898228 | 135.283,359209 + 9.910,898228 − 18.000 = 127.194,257437 | 9.910,898228 | 127.194,257437 × 12.500 = 1.589.928.217,97 | (225.000.000,00 + 1.589.928.217,97) ÷ (18.000 + 127.194,257437) = 12.500 | 135.283,359209 × 12.500 = 1.691.041.990,12 | 123.886.227,85 |
| ban | 71,933292 | 54,452692 × 30 ÷ 31 = 52,696153 | 71,933292 + 52,696153 − 60 = 64,629445 | 52,696153 | 64,629445 × 3.200.000 = 206.814.224,00 | (192.000.000,00 + 206.814.224,00) ÷ (60 + 64,629445) = 3.200.000 | 71,933292 × 3.200.000 = 230.186.534,16 | 168.627.689,84 |
| pelumas | 1.848,304506 | 1.401,342387 × 20 ÷ 31 = 904,091863 | 1.848,304506 + 904,091863 − 600 = 2.152,396369 | 904,091863 | 2.152,396369 × 55.000 = 118.381.800,28 | (33.000.000,00 + 118.381.800,28) ÷ (600 + 2.152,396369) = 55.000 | 1.848,304506 × 55.000 = 101.656.747,83 | 49.725.052,45 |

Pembelian input operasi (dasar utang usaha dan PPN masukan) = 1.589.928.217,97 + 206.814.224,00 + 118.381.800,28 = 1.915.124.242,25. Persediaan akhir = 342.238.970,14.

### 3.5 Biaya operasi per kelas (K-23..K-27)
| Kelas | Beban BBM | Beban ban + pelumas | Uang jalan dan tol | Biaya rute | Penanganan (trip × ton × tarif) | Truk vendor | Servis = (km × per km + unit × per unit) × indeks | Darurat di jalan | Klaim asuransi pulih |
|---|---|---|---|---|---|---|---|---|---|
| truk engkel | 14.746,017391 × 12.500 = 184.325.217,39 | 38.177.391,30 + 13.385.947,83 = 51.563.339,13 | (700 × 150.000 + 270 × 180.000 + 100 × 100.000) × 1,004 = 164.254.400,00 | 0 | (270 × 4 × 15.000) × 1,004 = 16.264.800,00 | 30 × 1.300.000 = 39.000.000,00 | (119.304,347826 × 250 + 30 × 0) × 1,004 = 29.945.391,30 | 0 | 0 |
| truk tronton | 88.065 × 12.500 = 1.100.812.500,00 | 130.285.714,29 + 63.954.000,00 = 194.239.714,29 | (300 × 1.200.000 + 120 × 1.350.000 + 60 × 900.000) × 1,004 = 578.304.000,00 | 0 | (120 × 17 × 12.000) × 1,004 = 24.577.920,00 | 30 × 7.600.000 = 228.000.000,00 | (285.000 × 400 + 40 × 0) × 1,004 = 114.456.000,00 | 35.000.000 | 35.000.000 × 60% = 21.000.000 |
| trailer kontainer | 15.456,741818 × 12.500 = 193.209.272,73 | 34.752.000,00 + 11.077.200,00 = 45.829.200,00 | (350 × 220.000 + 102 × 260.000 + 40 × 180.000) × 1,004 = 111.162.880,00 | (350 × 85.000 + 102 × 85.000 + 40 × 85.000) × 1,004 = 41.987.280,00 | 0 | 18 × 2.000.000 = 36.000.000,00 | (39.490,909091 × 466,666667 + 20 × 0) × 1,004 = 18.502.807,27 | 0 | 0 |
| truk tangki | 17.015,6 × 12.500 = 212.695.000,00 | 26.971.428,57 + 13.239.600,00 = 40.211.028,57 | (170 × 500.000 + 20 × 650.000) × 1,004 = 98.392.000,00 | 0 | 0 | 0 | (59.000 × 500 + 10 × 750.000) × 1,004 = 37.148.000,00 | 0 | 0 |

Kasbon sopir = 952.113.280,00 × 4 ÷ 31 = 122.853.326,45.
Piutang klaim asuransi (K-27) = klaim bulan ini 21.000.000,00 × min(1; 45 ÷ 31) = 21.000.000,00, tanpa bagian bulan lalu (saldo pembuka dianggap cair seluruhnya); saldo **21.000.000,00**. Cek hari klaim (memo) 0.

### 3.6 Aset kelolaan engine (K-28, K-28a, K-28b)
Perawatan besar (K-28): saldo awal nol dan tidak ada pengeluaran, jadi amortisasi dan saldo nol.

| Kelas | Unit kelolaan awal | Dibeli × harga | Dilepas = min(isian; unit awal) | Nilai buku per unit | Nilai buku dilepas | Hasil kas | Laba (rugi) pelepasan |
|---|---|---|---|---|---|---|---|
| truk engkel | 6 | 0 | min(0; 6) = 0 | 1.500.000.000,00 ÷ 6 = 250.000.000,00 | 0,00 | 0 | 0,00 |
| truk tronton | 0 | 4 × 950.000.000 = 3.800.000.000 | min(0; 0) = 0 | 0 (unit awal nol) | 0,00 | 0 | 0,00 |
| trailer kontainer | 0 | 0 | min(0; 0) = 0 | 0 (unit awal nol) | 0,00 | 0 | 0,00 |
| truk tangki | 0 | 0 | min(0; 0) = 0 | 0 (unit awal nol) | 0,00 | 0 | 0,00 |

| Kelas | Penyusutan saldo pembuka = min(dasar ÷ sisa umur; sisa pembuka; nilai buku awal − dilepas) | Penyusutan pembelian baru = min(Σ cicilan − cicilan yang dilepas; batas) | Penyusutan unit baru | Nilai buku akhir = awal + beli − penyusutan − dilepas | Unit kelolaan akhir |
|---|---|---|---|---|---|
| truk engkel | min(1.500.000.000,00 ÷ 40 = 37.500.000,00; 1.500.000.000,00; 1.500.000.000,00) = 37.500.000,00 | 0 | 37.500.000,00 | 1.500.000.000,00 + 0 − 37.500.000,00 − 0,00 = 1.462.500.000,00 | 6 |
| truk tronton | 0 | min(3.800.000.000 ÷ 120 = 31.666.666,67; 3.800.000.000,00) = 31.666.666,67 | 31.666.666,67 | 0,00 + 3.800.000.000 − 31.666.666,67 − 0,00 = 3.768.333.333,33 | 4 |
| trailer kontainer | 0 | 0 | 0,00 | 0,00 + 0 − 0,00 − 0,00 = 0,00 | 0 |
| truk tangki | 0 | 0 | 0,00 | 0,00 + 0 − 0,00 − 0,00 = 0,00 | 0 |

Aset tetap kelolaan engine = perawatan besar 0,00 + unit baru 5.230.833.333,33 = 5.230.833.333,33.

### 3.7 SDM per kelompok (K-50..K-58)
| Kelas | Jam awak = Σ trip sendiri × (jam jalan + jam henti) | Premi dasar = Σ trip sendiri × premi |
|---|---|---|
| truk engkel | 700 × 4,5 + 270 × 5,5 + 100 × 3,5 = 4.985 | 700 × 50.000 + 270 × 60.000 + 100 × 40.000 = 55.200.000 |
| truk tronton | 300 × 14 + 120 × 15 + 60 × 12 = 6.720 | 300 × 300.000 + 120 × 320.000 + 60 × 250.000 = 143.400.000 |
| trailer kontainer | 350 × 4,5 + 102 × 5,5 + 40 × 4 = 2.296 | 350 × 70.000 + 102 × 80.000 + 40 × 60.000 = 35.060.000 |
| truk tangki | 170 × 7 + 20 × 8 = 1.350 | 170 × 150.000 + 20 × 180.000 = 29.100.000 |

Upah harian = 15.351 jam × 12.000 × 1,05 = 193.422.600,00; premi × indeks upah = 275.898.000,00; jumlah upah harian dan premi 469.320.600,00.

| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | Upah harian dan premi | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = (gaji + harian) × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.145.000 | 165 × 5.145.000 × 1,1 = 933.817.500 | 469.320.600,00 | 70.743.750,00 | 35.371.875,00 | 33.957.000 + 31.410.225 + 4.584.195 + 2.546.775 + 16.978.500 = 89.476.695 | 1.598.730.420,00 | 1.403.138.100,00 × 5 ÷ 31 = 226.312.596,77 | 89.476.695 × 10 ÷ 31 = 28.863.450,00 |
| TIDAK_LANGSUNG | 5.250.000 | 10 × 5.250.000 × 1,05 = 55.125.000 | 0,00 | 4.375.000,00 | 2.187.500,00 | 2.100.000 + 1.942.500 + 283.500 + 157.500 + 1.050.000 = 5.533.500 | 67.221.000,00 | 55.125.000,00 × 5 ÷ 31 = 8.891.129,03 | 5.533.500 × 10 ÷ 31 = 1.785.000,00 |
| STAF_PABRIK | 8.400.000 | 12 × 8.400.000 × 1 = 100.800.000 | 0,00 | 8.400.000,00 | 8.400.000,00 | 4.032.000 + 3.729.600 + 544.320 + 302.400 + 2.016.000 = 10.624.320 | 128.224.320,00 | 100.800.000,00 × 5 ÷ 31 = 16.258.064,52 | 10.624.320 × 10 ÷ 31 = 3.427.200,00 |
| JUAL | 7.350.000 | 8 × 7.350.000 × 1 = 58.800.000 | 0,00 | 4.900.000,00 | 4.900.000,00 | 2.352.000 + 2.175.600 + 317.520 + 176.400 + 1.176.000 = 6.197.520 | 74.797.520,00 | 58.800.000,00 × 5 ÷ 31 = 9.483.870,97 | 6.197.520 × 10 ÷ 31 = 1.999.200,00 |
| UMUM | 11.025.000 | 14 × 11.025.000 × 1 = 154.350.000 | 0,00 | 12.862.500,00 | 12.862.500,00 | 6.174.000 + 5.710.950 + 833.490 + 463.050 + 2.800.000 = 15.981.490 | 196.056.490,00 | 154.350.000,00 × 5 ÷ 31 = 24.895.161,29 | 15.981.490 × 10 ÷ 31 = 5.155.319,35 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 606.375.000,00 | 70.743.750,00 | 0,00 | 677.118.750,00 | 202.125.000,00 | 35.371.875,00 | 0,00 | 237.496.875,00 |
| TIDAK_LANGSUNG | 37.500.000,00 | 4.375.000,00 | 0,00 | 41.875.000,00 | 12.500.000,00 | 2.187.500,00 | 0,00 | 14.687.500,00 |
| STAF_PABRIK | 72.000.000,00 | 8.400.000,00 | 0,00 | 80.400.000,00 | 24.000.000,00 | 8.400.000,00 | 0,00 | 32.400.000,00 |
| JUAL | 42.000.000,00 | 4.900.000,00 | 0,00 | 46.900.000,00 | 14.000.000,00 | 4.900.000,00 | 0,00 | 18.900.000,00 |
| UMUM | 110.250.000,00 | 12.862.500,00 | 0,00 | 123.112.500,00 | 36.750.000,00 | 12.862.500,00 | 0,00 | 49.612.500,00 |

### 3.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan = (harga − nilai sisa) ÷ umur | Dilepas (harga / akumulasi) | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| armada lama truk engkel | 10.500.000.000 | 3.150.000.000,00 | 0 | 0 | (10.500.000.000 − 2.100.000.000) ÷ 96 = 87.500.000,00 | - | 0 | 10.500.000.000 | 3.237.500.000,00 | 0 |
| armada lama truk tronton | 36.000.000.000 | 9.720.000.000,00 | 0 | 0 | (36.000.000.000 − 7.200.000.000) ÷ 120 = 240.000.000,00 | - | 0 | 36.000.000.000 | 9.960.000.000,00 | 0 |
| armada lama trailer kontainer | 22.000.000.000 | 8.800.000.000,00 | 0 | 0 | (22.000.000.000 − 4.400.000.000) ÷ 120 = 146.666.666,67 | - | 0 | 22.000.000.000 | 8.946.666.666,67 | 0 |
| armada lama truk tangki | 8.000.000.000 | 1.536.000.000,00 | 0 | 0 | (8.000.000.000 − 1.600.000.000) ÷ 120 = 53.333.333,33 | - | 0 | 8.000.000.000 | 1.589.333.333,33 | 0 |
| peralatan bengkel baru | 0 | 0,00 | 120.000.000 | 0 | 0 | - | 0 | 0 | 0,00 | 120.000.000 |
| kendaraan pemasaran | 240.000.000 | 96.000.000,00 | 0 | 0 | (240.000.000 − 48.000.000) ÷ 96 = 2.000.000,00 | - | 0 | 240.000.000 | 98.000.000,00 | 0 |
| peralatan kantor | 36.000.000 | 18.000.000,00 | 0 | 0 | (36.000.000 − 0) ÷ 36 = 1.000.000,00 | - | 0 | 36.000.000 | 19.000.000,00 | 0 |

Sewa belum mulai: aset hak guna dan liabilitas sewa nol.

Biaya dibayar di muka: amortisasi saldo pembuka = min(6.000.000 ÷ 2; sisa 6.000.000) = 3.000.000; amortisasi pembayaran baru = 2.000.000; saldo akhir = 6.000.000 + 24.000.000 − 5.000.000 = 25.000.000.

Penyusutan per tujuan: PABRIK 527.500.000,00 (ke pool 3), JUAL 2.000.000,00, UMUM 1.000.000,00.

### 3.9 Pool, utilisasi, faktor serap, alokasi, upah awak, beban pokok (K-29..K-37)
Asuransi armada = (30 × 4.000.000 + 40 × 12.000.000 + 20 × 15.000.000 + 10 × 14.000.000) ÷ 12 × 1,004 = 87.013.333,33.

Bagian mengikuti kegiatan (K-29a): pemeliharaan pool 6.000 × 2.730 × 1,004 = 16.445.520,00; utilitas pool 2.500 × 2.730 × 1,004 = 6.852.300,00; jumlah 23.297.820,00.

Utilisasi armada (K-31) = hari jalan per kelas (trip armada sendiri ÷ trip per hari jalan: 713,333333 + 960 + 492 + 237,5 = 2.402,833333) ÷ unit-hari siap 2.730 = 0,88015873. Faktor serap = min(1; 0,88015873 ÷ 0,82) = 1.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | truk engkel | truk tronton | trailer kontainer | truk tangki |
|---|---|---|---|---|---|---|---|---|---|
| sdm tidak langsung | 67.221.000,00 | 13.444.200,00 | 53.776.800,00 | 53.776.800,00 | 0,00 | 12.957.879,58 | 34.554.345,55 | 10.750.240,84 | 8.958.534,03 |
| staf armada | 128.224.320,00 | 0,00 | 128.224.320,00 | 128.224.320,00 | 0,00 | 24.717.205,90 | 65.912.549,07 | 20.506.126,38 | 17.088.438,65 |
| penyusutan armada | 527.500.000,00 | 0,00 | 527.500.000,00 | 527.500.000,00 | 0,00 | 156.510.989,01 | 208.681.318,68 | 108.205.128,21 | 54.102.564,10 |
| asuransi armada | 87.013.333,33 | 0,00 | 87.013.333,33 | 87.013.333,33 | 0,00 | 25.817.142,86 | 34.422.857,14 | 17.848.888,89 | 8.924.444,44 |
| izin dan uji berkala | 35.140.000,00 | 0,00 | 35.140.000,00 | 35.140.000,00 | 0,00 | 10.426.153,85 | 13.901.538,46 | 7.208.205,13 | 3.604.102,56 |
| pemeliharaan pool | 45.180.000,00 | 18.072.000,00 | 27.108.000,00 | 27.108.000,00 | 0,00 | 13.405.054,95 | 17.873.406,59 | 9.267.692,31 | 4.633.846,15 |
| telematika | 15.060.000,00 | 0,00 | 15.060.000,00 | 15.060.000,00 | 0,00 | 4.468.351,65 | 5.957.802,20 | 3.089.230,77 | 1.544.615,38 |
| utilitas pool | 12.048.000,00 | 6.024.000,00 | 6.024.000,00 | 6.024.000,00 | 0,00 | 3.574.681,32 | 4.766.241,76 | 2.471.384,62 | 1.235.692,31 |
| rumah tangga pool | 8.032.000,00 | 0,00 | 8.032.000,00 | 8.032.000,00 | 0,00 | 1.548.291,29 | 4.128.776,77 | 1.284.508,33 | 1.070.423,61 |
| **Jumlah** | 925.418.653,33 | 37.540.200,00 | 887.878.453,33 | 887.878.453,33 | 0,00 | 253.425.750,40 | 390.198.836,23 | 180.631.405,46 | 101.162.661,24 |

Alokasi memakai porsi orang-hari siap (19,276535% / 51,404093% / 15,992385% / 13,326987%) untuk pool 1, 2, 9 dan porsi unit-hari siap (29,67033% / 39,56044% / 20,512821% / 10,25641%) untuk pool 3–8. **Beban kapasitas menganggur = 0,00**.

| Kelas | Upah awak = SDM LANGSUNG × porsi kebutuhan awak | Overhead alokasi | Overhead mengikuti kegiatan | Overhead per kelas | BBM | Ban dan pelumas | Servis | Darurat di jalan | Uang jalan + rute + penanganan | Truk vendor | Amortisasi perawatan besar | Penyusutan unit baru | Beban pokok per kelas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| truk engkel | 1.598.730.420,00 × 30 ÷ 154 = 311.440.990,91 | 253.425.750,40 | 23.297.820,00 × 810 ÷ 2.730 = 6.912.540,00 | 260.338.290,40 | 184.325.217,39 | 51.563.339,13 | 29.945.391,30 | 0 | 180.519.200,00 | 39.000.000,00 | 0,00 | 37.500.000,00 | 1.094.632.429,13 |
| truk tronton | 1.598.730.420,00 × 80 ÷ 154 = 830.509.309,09 | 390.198.836,23 | 23.297.820,00 × 1.080 ÷ 2.730 = 9.216.720,00 | 399.415.556,23 | 1.100.812.500,00 | 194.239.714,29 | 114.456.000,00 | 35.000.000 | 602.881.920,00 | 228.000.000,00 | 0,00 | 31.666.666,67 | 3.536.981.666,27 |
| trailer kontainer | 1.598.730.420,00 × 24 ÷ 154 = 249.152.792,73 | 180.631.405,46 | 23.297.820,00 × 560 ÷ 2.730 = 4.779.040,00 | 185.410.445,46 | 193.209.272,73 | 45.829.200,00 | 18.502.807,27 | 0 | 153.150.160,00 | 36.000.000,00 | 0,00 | 0,00 | 881.254.678,19 |
| truk tangki | 1.598.730.420,00 × 20 ÷ 154 = 207.627.327,27 | 101.162.661,24 | 23.297.820,00 × 280 ÷ 2.730 = 2.389.520,00 | 103.552.181,24 | 212.695.000,00 | 40.211.028,57 | 37.148.000,00 | 0 | 98.392.000,00 | 0,00 | 0,00 | 0,00 | 699.625.537,09 |

**Beban pokok penjualan = 1.094.632.429,13 + 3.536.981.666,27 + 881.254.678,19 + 699.625.537,09 + menganggur 0,00 = 6.212.494.310,68**.

### 3.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)
- Pengiriman (K-40) nol; komisi (K-41) = 2.256.762.000,00 × 2% = 45.135.240,00; promosi = 15.000.000 × 1,004 = 15.060.000,00; listing 0; beban penjualan khusus engine 12.000.000.
- Cadangan kerugian piutang akhir 145.584.744,79 − awal 105.000.000,00 = beban 40.584.744,79.
- **Beban penjualan** = 0,00 + 45.135.240,00 + 15.060.000,00 + 0 + SDM JUAL 74.797.520,00 + penyusutan JUAL 2.000.000,00 + kerugian piutang 40.584.744,79 + khusus engine 12.000.000 = **189.577.504,79**.
- Beban umum tunai = jumlah dasar 61.000.000 × 1,004 = 61.244.000,00. **Beban umum** = 61.244.000,00 + SDM UMUM 196.056.490,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 12.000.000 + amortisasi dibayar di muka 5.000.000 + biaya bersama 5.000.000 = **280.300.490,00**.
- **Lain-lain** = laba pelepasan register 0,00 + lain-lain 0 − provisi 3.000.000 + klaim asuransi yang pulih 21.000.000,00 + laba (rugi) pelepasan unit kelolaan 0,00 = **18.000.000,00**.
- **Laba usaha** = 8.311.770.000,00 − 6.212.494.310,68 − 189.577.504,79 − 280.300.490,00 + 18.000.000,00 = **1.647.397.694,52**.
- Penyusutan total (K-101) = register 530.500.000,00 + hak guna 0,00 + perawatan besar 0,00 + unit baru 69.166.666,67 = 599.666.666,67; EBITDA = 2.247.064.361,19.
- Beban keuangan = bunga kredit investasi 14.000.000.000 × 10% ÷ 12 = 116.666.666,67 + bunga rekening koran 800.000.000,00 × 12% ÷ 12 = 8.000.000,00 + bunga sewa 0,00 − pendapatan bunga 1.500.000 = **123.166.666,67**.
- **Laba sebelum pajak** = 1.647.397.694,52 − 123.166.666,67 = **1.524.231.027,86**.
- PPh (K-83): penghasilan kena pajak kumulatif = laba sebelum pajak kumulatif 1.524.231.027,86 + koreksi kumulatif 5.000.000 − rugi fiskal awal 60.000.000 = 1.469.231.027,86; PPh tahun berjalan = max(0; itu) × 22% = 323.230.826,13; beban pajak kini bulan ini = 323.230.826,13 − 0,00 = **323.230.826,13**.
- Pajak tangguhan (K-85): beban = saldo bulan lalu 15.000.000 − saldo bulan ini 12.000.000 = 3.000.000.
- **Laba bersih** = 1.524.231.027,86 − 323.230.826,13 − 3.000.000 = **1.198.000.201,73**. Penghasilan komprehensif lain 0; laba komprehensif 1.198.000.201,73.

### 3.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran = (5.623.990.000,00 × 100% + 2.256.762.000,00 × 100% + 431.018.000,00 × 100%) × 11% = 914.294.700,00.
- Biaya operasi tunai engine (K-66) = pool 4–9 termasuk bagian bertarif 225.771.153,33 + servis 200.052.198,58 + rute 41.987.280,00 + penanganan 40.842.720,00 + truk vendor 303.000.000,00 + darurat di jalan 35.000.000 = 846.653.351,91. Uang jalan 952.113.280,00 tidak termasuk (dibayar tunai lewat kasbon, K-24).
- Dasar pembelian non-bahan = beban umum tunai 61.244.000,00 + biaya operasi tunai engine 846.653.351,91 + pengiriman 0,00 + promosi 15.060.000,00 + listing 0 + khusus engine 12.000.000 = 934.957.351,91.
- PPN masukan = (input 1.915.124.242,25 + non-bahan 934.957.351,91 + capex register 120.000.000 + perawatan besar 0 + pembelian unit 3.800.000.000) × 11% × 90% = 670.238.077,82.
- Setoran = saldo kurang bayar bulan lalu = 160.000.000,00. **Saldo PPN** = 160.000.000,00 + 914.294.700,00 − 670.238.077,82 − 160.000.000,00 = **244.056.622,18** (kurang bayar).
- **Utang PPh** = 60.000.000,00 + 323.230.826,13 − PPh 25 120.000.000 − PPh 29 0 = **263.230.826,13**.

### 3.12 Modal kerja (K-90..K-96)
- Piutang: kontrak dedicated 5.623.990.000,00 × (1 + 100% × 11%) × 45 ÷ 31 = 9.061.880.661,29; order spot 2.256.762.000,00 × (1 + 100% × 11%) × 30 ÷ 31 = 2.424.199.180,65; muatan balik 431.018.000,00 × (1 + 100% × 11%) × 21 ÷ 31 = 324.097.728,39; jumlah 11.810.177.570,32; cadangan 145.584.744,79.
- Utang usaha = 1.915.124.242,25 × (1 + 11% × 90%) × 14 ÷ 31 = 950.519.406,17. Utang lain-lain = 934.957.351,91 × 1,099 × 21 ÷ 31 = 696.060.668,54. Akrual = (61.244.000,00 + 846.653.351,91) × 5 ÷ 31 = 146.435.056,76.
- Liabilitas imbalan kerja = 450.000.000 + 12.000.000 − 0 + 0 = 462.000.000. Provisi = 20.000.000 + 3.000.000 − 0 = 23.000.000.
- **Aset modal kerja** = piutang 11.810.177.570,32 − cadangan 145.584.744,79 + persediaan 342.238.970,14 + kasbon 122.853.326,45 + piutang klaim 21.000.000,00 + uang muka pemasok 30.000.000 + dibayar di muka 25.000.000 = **12.205.685.122,12**.
- **Liabilitas modal kerja** = utang usaha 950.519.406,17 + utang lain 696.060.668,54 + uang muka pelanggan 40.000.000 + akrual 146.435.056,76 + THR 969.406.250,00 + gaji 285.840.822,58 + BPJS 41.230.169,35 + bonus 353.096.875,00 + imbalan kerja 462.000.000 + utang PPh 263.230.826,13 + saldo PPN 244.056.622,18 + provisi 23.000.000 = **4.474.876.696,71**.

### 3.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 1.198.000.201,73 + penyusutan 599.666.666,67 + beban pajak tangguhan 3.000.000 − laba pelepasan register 0,00 − laba (rugi) pelepasan unit 0,00 − kenaikan aset modal kerja (12.205.685.122,12 − 9.371.000.000,00) + kenaikan liabilitas modal kerja (4.474.876.696,71 − 3.361.141.936,00) − pengukuran kembali nonkas 0 = **79.716.506,98**.
- **Investasi** = hasil pelepasan register 0 + hasil pelepasan unit 0 − capex 120.000.000 − perawatan besar 0 − pembelian unit 3.800.000.000 = **-3.920.000.000**.
- **Pendanaan sebelum rekening koran** = pencairan 3.000.000.000 − angsuran 150.000.000 − pokok sewa 0,00 + setoran modal 0 − dividen 0 = **2.850.000.000,00**.
- Kas sebelum rekening koran = 2.500.000.000,00 + 79.716.506,98 + -3.920.000.000 + 2.850.000.000,00 = 1.509.716.506,98; di atas kas minimum 1.500.000.000: kelebihan 9.716.506,98, saldo rekening koran 800.000.000,00; dilunasi 9.716.506,98. Saldo rekening koran akhir 790.283.493,02.
- **Pendanaan** = 2.840.283.493,02; arus kas bersih = -1.000.000.000,00; **kas akhir = 1.500.000.000,00**. Uji kas metode langsung: penerimaan 9.297.387.129,68 − pengeluaran 10.297.387.129,68 memberi kas akhir 1.500.000.000,00 (selisih 0,00).

### 3.14 Neraca (K-102)
- **Jumlah aset** = kas 1.500.000.000,00 + aset modal kerja 12.205.685.122,12 + aset tetap register (76.776.000.000 − 23.850.500.000,00) + AdP 120.000.000 + hak guna 0,00 + aset kelolaan engine 5.230.833.333,33 + pajak tangguhan 12.000.000 = **71.994.018.455,46**.
- **Jumlah liabilitas** = liabilitas modal kerja 4.474.876.696,71 + kredit investasi 16.850.000.000 + rekening koran 790.283.493,02 + liabilitas sewa 0,00 = **22.115.160.189,73**.
- **Ekuitas** = modal 30.000.000.000 + saldo laba (18.680.858.064,00 + 1.198.000.201,73 − 0 = 19.878.858.265,73) + akumulasi OCI 0 = **49.878.858.265,73**. Aset − liabilitas − ekuitas = 0,00.

## 4. Hitungan tangan Februari 2027 (2027-02, 28 hari, hari kerja 24, indeks inflasi 1,010024, indeks upah 1,05)

### 4.1 Armada, hari siap, awak (K-10, K-11)
| Kelas | Unit tersedia (akhir bulan lalu) | Unit akhir = tersedia + baru − dilepas | Hari siap = hari kerja + libur jalan − servis | Unit-hari siap | Kebutuhan awak | Orang-hari siap |
|---|---|---|---|---|---|---|
| truk engkel | 30 | 30 + 0 − 2 = 28 | 24 + 3 − 2 = 25 | 30 × 25 = 750 | 30 × 1 = 30 | 30 × 25 = 750 |
| truk tronton | 44 | 44 + 0 − 0 = 44 | 24 + 3 − 3 = 24 | 44 × 24 = 1.056 | 44 × 2 = 88 | 88 × 24 = 2.112 |
| trailer kontainer | 20 | 20 + 0 − 0 = 20 | 24 + 4 − 2 = 26 | 20 × 26 = 520 | 20 × 1,2 = 24 | 24 × 26 = 624 |
| truk tangki | 10 | 10 + 0 − 0 = 10 | 24 + 4 − 2 = 26 | 10 × 26 = 260 | 10 × 2 = 20 | 20 × 26 = 520 |

Jumlah unit-hari siap 2.586; jumlah orang-hari siap 4.006; jumlah kebutuhan awak 162.

### 4.2 Trip dan pendapatan (K-12..K-16)
| Kelas | Jenis order | Trip | Vendor | Armada sendiri | Tarif per trip | Tarif dasar = trip × tarif | Surcharge | Waktu tunggu | Potongan | Klaim susut | Pendapatan neto |
|---|---|---|---|---|---|---|---|---|---|---|---|
| truk engkel | kontrak dedicated | 640 | 0 | 640 | kontrak 1.600.000 | 640 × 1.600.000 = 1.024.000.000 | 0 | 0 | 0 | 0 | 1.024.000.000 |
| truk engkel | order spot | 170 | 17 | 153 | 380.000 × min(4; 5) = 1.520.000 | 170 × 1.520.000 = 258.400.000 | 170 × 40.000 = 6.800.000 | 0 | 0 | 0 | 265.200.000 |
| truk engkel | muatan balik | 50 | 0 | 50 | 250.000 × min(3,5; 5) = 875.000 | 50 × 875.000 = 43.750.000 | 0 | 0 | 0 | 0 | 43.750.000 |
| truk tronton | kontrak dedicated | 270 | 0 | 270 | kontrak 9.500.000 | 270 × 9.500.000 = 2.565.000.000 | 0 | 270 × 1 × 100.000 = 27.000.000 | 3% × tarif dasar = 76.950.000 | 0 | 2.515.050.000 |
| truk tronton | order spot | 80 | 16 | 64 | 520.000 × min(17; 20) = 8.840.000 | 80 × 8.840.000 = 707.200.000 | 80 × 350.000 = 28.000.000 | 0 | 0 | 0,2% × 1,5 × tarif dasar = 2.121.600 | 733.078.400 |
| truk tronton | muatan balik | 25 | 0 | 25 | 350.000 × min(14; 20) = 4.900.000 | 25 × 4.900.000 = 122.500.000 | 0 | 0 | 0 | 0,2% × 1,5 × tarif dasar = 367.500 | 122.132.500 |
| trailer kontainer | kontrak dedicated | 300 | 0 | 300 | kontrak 2.200.000 | 300 × 2.200.000 = 660.000.000 | 0 | 0 | 2% × tarif dasar = 13.200.000 | 0 | 646.800.000 |
| trailer kontainer | order spot | 60 | 9 | 51 | 110.000 × min(21; 25) = 2.310.000 | 60 × 2.310.000 = 138.600.000 | 0 | 60 × 2 × 75.000 = 9.000.000 | 0 | 0 | 147.600.000 |
| trailer kontainer | muatan balik | 15 | 0 | 15 | 70.000 × min(18; 25) = 1.260.000 | 15 × 1.260.000 = 18.900.000 | 0 | 0 | 0 | 0 | 18.900.000 |
| truk tangki | kontrak dedicated | 150 | 0 | 150 | kontrak 5.500.000 | 150 × 5.500.000 = 825.000.000 | 150 × 150.000 = 22.500.000 | 0 | 0 | 0,3% × 2 × tarif dasar = 4.950.000 | 842.550.000 |
| truk tangki | order spot | 10 | 0 | 10 | 400.000 × min(15; 16) = 6.000.000 | 10 × 6.000.000 = 60.000.000 | 0 | 0 | 0 | 0,4% × 2 × tarif dasar = 480.000 | 59.520.000 |

Pendapatan neto per jenis order: kontrak dedicated 5.028.400.000,00; order spot 1.205.398.400,00; muatan balik 184.782.500,00. **Pendapatan bersih = 6.418.580.900,00**.

### 4.3 Km dan pemakaian input (K-20, K-21)
| Kelas | Km bermuatan = Σ trip sendiri × jarak | Porsi km kosong | Km total | Solar (liter) | Ban | Pelumas (liter) |
|---|---|---|---|---|---|---|
| truk engkel | 640 × 60 + 153 × 80 + 50 × 50 = 53.140 | 0,5 × (1 − 0,15) = 0,425 | 53.140 ÷ 0,575 = 92.417,391304 | 92.417,391304 × 0,12 × 1,03 = 11.422,789565 | 92.417,391304 × 6 ÷ 60.000 = 9,241739 | 92.417,391304 × 0,002 × 1,02 = 188,531478 |
| truk tronton | 270 × 350 + 64 × 400 + 25 × 300 = 127.600 | 0,5 × (1 − 0,2) = 0,4 | 127.600 ÷ 0,6 = 212.666,666667 | 212.666,666667 × 0,3 × 1,03 = 65.714 | 212.666,666667 × 10 ÷ 70.000 = 30,380952 | 212.666,666667 × 0,004 × 1,02 = 867,68 |
| trailer kontainer | 300 × 40 + 51 × 60 + 15 × 40 = 15.660 | 0,5 × (1 − 0,1) = 0,45 | 15.660 ÷ 0,55 = 28.472,727273 | 28.472,727273 × 0,38 × 1,03 = 11.144,225455 | 28.472,727273 × 22 ÷ 80.000 = 7,83 | 28.472,727273 × 0,005 × 1,02 = 145,210909 |
| truk tangki | 150 × 150 + 10 × 200 = 24.500 | 0,5 × (1 − 0) = 0,5 | 24.500 ÷ 0,5 = 49.000 | 49.000 × 0,28 × 1,03 = 14.131,6 | 49.000 × 10 ÷ 70.000 = 7 | 49.000 × 0,004 × 1,02 = 199,92 |

### 4.4 Pembelian dan persediaan input (K-22, K-23)
| Input | Pemakaian | Target stok = pemakaian bulan berikut × hari stok ÷ hari kalender | Dibeli = maks(0; pemakaian + target − stok awal) | Stok akhir | Nilai pembelian = dibeli × harga | Harga rata-rata = (saldo awal + pembelian) ÷ (stok awal + dibeli) | Nilai dipakai | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| solar | 102.412,61502 | 147.068,839051 × 3 ÷ 28 = 15.757,375613 | 102.412,61502 + 15.757,375613 − 9.910,898228 = 108.259,092405 | 15.757,375613 | 108.259,092405 × 12.500 = 1.353.238.655,06 | (123.886.227,85 + 1.353.238.655,06) ÷ (9.910,898228 + 108.259,092405) = 12.500 | 102.412,61502 × 12.500 = 1.280.157.687,75 | 196.967.195,16 |
| ban | 54,452692 | 77,867712 × 30 ÷ 28 = 83,429692 | 54,452692 + 83,429692 − 52,696153 = 85,18623 | 83,429692 | 85,18623 × 3.200.000 = 272.595.936,30 | (168.627.689,84 + 272.595.936,30) ÷ (52,696153 + 85,18623) = 3.200.000 | 54,452692 × 3.200.000 = 174.248.612,84 | 266.975.013,31 |
| pelumas | 1.401,342387 | 2.007,777407 × 20 ÷ 28 = 1.434,126719 | 1.401,342387 + 1.434,126719 − 904,091863 = 1.931,377244 | 1.434,126719 | 1.931,377244 × 55.000 = 106.225.748,42 | (49.725.052,45 + 106.225.748,42) ÷ (904,091863 + 1.931,377244) = 55.000 | 1.401,342387 × 55.000 = 77.073.831,30 | 78.876.969,57 |

Pembelian input operasi (dasar utang usaha dan PPN masukan) = 1.353.238.655,06 + 272.595.936,30 + 106.225.748,42 = 1.732.060.339,78. Persediaan akhir = 542.819.178,03.

### 4.5 Biaya operasi per kelas (K-23..K-27)
| Kelas | Beban BBM | Beban ban + pelumas | Uang jalan dan tol | Biaya rute | Penanganan (trip × ton × tarif) | Truk vendor | Servis = (km × per km + unit × per unit) × indeks | Darurat di jalan | Klaim asuransi pulih |
|---|---|---|---|---|---|---|---|---|---|
| truk engkel | 11.422,789565 × 12.500 = 142.784.869,57 | 29.573.565,22 + 10.369.231,30 = 39.942.796,52 | (640 × 150.000 + 153 × 180.000 + 50 × 100.000) × 1,010024 = 129.828.484,96 | 0 | (153 × 4 × 15.000) × 1,010024 = 9.272.020,32 | 17 × 1.300.000 = 22.100.000,00 | (92.417,391304 × 250 + 30 × 0) × 1,010024 = 23.335.945,81 | 8.000.000 | 8.000.000 × 30% = 2.400.000 |
| truk tronton | 65.714 × 12.500 = 821.425.000,00 | 97.219.047,62 + 47.722.400,00 = 144.941.447,62 | (270 × 1.200.000 + 64 × 1.350.000 + 25 × 900.000) × 1,010024 = 437.239.389,60 | 0 | (64 × 17 × 12.000) × 1,010024 = 13.186.873,34 | 16 × 7.600.000 = 121.600.000,00 | (212.666,666667 × 400 + 44 × 0) × 1,010024 = 85.919.374,93 | 0 | 0 |
| trailer kontainer | 11.144,225455 × 12.500 = 139.302.818,18 | 25.056.000,00 + 7.986.600,00 = 33.042.600,00 | (300 × 220.000 + 51 × 260.000 + 15 × 180.000) × 1,010024 = 82.781.567,04 | (300 × 85.000 + 51 × 85.000 + 15 × 85.000) × 1,010024 = 31.421.846,64 | 0 | 9 × 2.000.000 = 18.000.000,00 | (28.472,727273 × 466,666667 + 20 × 0) × 1,010024 = 13.420.464,35 | 0 | 0 |
| truk tangki | 14.131,6 × 12.500 = 176.645.000,00 | 22.400.000,00 + 10.995.600,00 = 33.395.600,00 | (150 × 500.000 + 10 × 650.000) × 1,010024 = 82.316.956,00 | 0 | 0 | 0 | (49.000 × 500 + 10 × 750.000) × 1,010024 = 32.320.768,00 | 0 | 0 |

Kasbon sopir = 732.166.397,60 × 4 ÷ 28 = 104.595.199,66.
Piutang klaim asuransi (K-27) = klaim bulan ini 2.400.000,00 × min(1; 45 ÷ 28) = 2.400.000,00, ditambah klaim bulan lalu 21.000.000,00 × min(1; 17 ÷ 31) = 11.516.129,03; saldo **13.916.129,03**. Cek hari klaim (memo) 0.

### 4.6 Aset kelolaan engine (K-28, K-28a, K-28b)
Perawatan besar (K-28): saldo awal nol dan tidak ada pengeluaran, jadi amortisasi dan saldo nol.

| Kelas | Unit kelolaan awal | Dibeli × harga | Dilepas = min(isian; unit awal) | Nilai buku per unit | Nilai buku dilepas | Hasil kas | Laba (rugi) pelepasan |
|---|---|---|---|---|---|---|---|
| truk engkel | 6 | 0 | min(2; 6) = 2 | 1.462.500.000,00 ÷ 6 = 243.750.000,00 | 487.500.000,00 | 2 × 260.000.000 = 520.000.000 | 32.500.000,00 |
| truk tronton | 4 | 0 | min(0; 4) = 0 | 3.768.333.333,33 ÷ 4 = 942.083.333,33 | 0,00 | 0 | 0,00 |
| trailer kontainer | 0 | 0 | min(0; 0) = 0 | 0 (unit awal nol) | 0,00 | 0 | 0,00 |
| truk tangki | 0 | 0 | min(0; 0) = 0 | 0 (unit awal nol) | 0,00 | 0 | 0,00 |

| Kelas | Penyusutan saldo pembuka = min(dasar ÷ sisa umur; sisa pembuka; nilai buku awal − dilepas) | Penyusutan pembelian baru = min(Σ cicilan − cicilan yang dilepas; batas) | Penyusutan unit baru | Nilai buku akhir = awal + beli − penyusutan − dilepas | Unit kelolaan akhir |
|---|---|---|---|---|---|
| truk engkel | min(1.000.000.000,00 ÷ 40 = 25.000.000,00; 975.000.000,00; 975.000.000,00) = 25.000.000,00 | 0 | 25.000.000,00 | 1.462.500.000,00 + 0 − 25.000.000,00 − 487.500.000,00 = 950.000.000,00 | 4 |
| truk tronton | 0 | min(3.800.000.000 ÷ 120 = 31.666.666,67; 3.768.333.333,33) = 31.666.666,67 | 31.666.666,67 | 3.768.333.333,33 + 0 − 31.666.666,67 − 0,00 = 3.736.666.666,67 | 4 |
| trailer kontainer | 0 | 0 | 0,00 | 0,00 + 0 − 0,00 − 0,00 = 0,00 | 0 |
| truk tangki | 0 | 0 | 0,00 | 0,00 + 0 − 0,00 − 0,00 = 0,00 | 0 |

Pelepasan truk engkel: porsi unit dilepas = 2 ÷ 6 = 0,333333; dasar saldo pembuka 1.500.000.000,00 × (1 − porsi) = 1.000.000.000,00; sisa saldo pembuka 1.462.500.000,00 × (1 − porsi) = 975.000.000,00; harga perolehan pembelian yang ikut dilepas = porsi × 0,00 = 0,00. Porsi yang dilepas tidak disusutkan sejak bulan ini (K-28a).

Aset tetap kelolaan engine = perawatan besar 0,00 + unit baru 4.686.666.666,67 = 4.686.666.666,67.

### 4.7 SDM per kelompok (K-50..K-58)
| Kelas | Jam awak = Σ trip sendiri × (jam jalan + jam henti) | Premi dasar = Σ trip sendiri × premi |
|---|---|---|
| truk engkel | 640 × 4,5 + 153 × 5,5 + 50 × 3,5 = 3.896,5 | 640 × 50.000 + 153 × 60.000 + 50 × 40.000 = 43.180.000 |
| truk tronton | 270 × 14 + 64 × 15 + 25 × 12 = 5.040 | 270 × 300.000 + 64 × 320.000 + 25 × 250.000 = 107.730.000 |
| trailer kontainer | 300 × 4,5 + 51 × 5,5 + 15 × 4 = 1.690,5 | 300 × 70.000 + 51 × 80.000 + 15 × 60.000 = 25.980.000 |
| truk tangki | 150 × 7 + 10 × 8 = 1.130 | 150 × 150.000 + 10 × 180.000 = 24.300.000 |

Upah harian = 11.757 jam × 12.000 × 1,05 = 148.138.200,00; premi × indeks upah = 211.249.500,00; jumlah upah harian dan premi 359.387.700,00.

| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | Upah harian dan premi | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = (gaji + harian) × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.145.000 | 165 × 5.145.000 × 1,1 = 933.817.500 | 359.387.700,00 | 70.743.750,00 | 35.371.875,00 | 33.957.000 + 31.410.225 + 4.584.195 + 2.546.775 + 16.978.500 = 89.476.695 | 1.488.797.520,00 | 1.293.205.200,00 × 5 ÷ 28 = 230.929.500,00 | 89.476.695 × 10 ÷ 28 = 31.955.962,50 |
| TIDAK_LANGSUNG | 5.250.000 | 10 × 5.250.000 × 1,05 = 55.125.000 | 0,00 | 4.375.000,00 | 2.187.500,00 | 2.100.000 + 1.942.500 + 283.500 + 157.500 + 1.050.000 = 5.533.500 | 67.221.000,00 | 55.125.000,00 × 5 ÷ 28 = 9.843.750,00 | 5.533.500 × 10 ÷ 28 = 1.976.250,00 |
| STAF_PABRIK | 8.400.000 | 12 × 8.400.000 × 1 = 100.800.000 | 0,00 | 8.400.000,00 | 8.400.000,00 | 4.032.000 + 3.729.600 + 544.320 + 302.400 + 2.016.000 = 10.624.320 | 128.224.320,00 | 100.800.000,00 × 5 ÷ 28 = 18.000.000,00 | 10.624.320 × 10 ÷ 28 = 3.794.400,00 |
| JUAL | 7.350.000 | 8 × 7.350.000 × 1 = 58.800.000 | 0,00 | 4.900.000,00 | 4.900.000,00 | 2.352.000 + 2.175.600 + 317.520 + 176.400 + 1.176.000 = 6.197.520 | 74.797.520,00 | 58.800.000,00 × 5 ÷ 28 = 10.500.000,00 | 6.197.520 × 10 ÷ 28 = 2.213.400,00 |
| UMUM | 11.025.000 | 14 × 11.025.000 × 1 = 154.350.000 | 0,00 | 12.862.500,00 | 12.862.500,00 | 6.174.000 + 5.710.950 + 833.490 + 463.050 + 2.800.000 = 15.981.490 | 196.056.490,00 | 154.350.000,00 × 5 ÷ 28 = 27.562.500,00 | 15.981.490 × 10 ÷ 28 = 5.707.675,00 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 677.118.750,00 | 70.743.750,00 | 0,00 | 747.862.500,00 | 237.496.875,00 | 35.371.875,00 | 272.868.750,00 | 0,00 |
| TIDAK_LANGSUNG | 41.875.000,00 | 4.375.000,00 | 0,00 | 46.250.000,00 | 14.687.500,00 | 2.187.500,00 | 16.875.000,00 | 0,00 |
| STAF_PABRIK | 80.400.000,00 | 8.400.000,00 | 0,00 | 88.800.000,00 | 32.400.000,00 | 8.400.000,00 | 40.800.000,00 | 0,00 |
| JUAL | 46.900.000,00 | 4.900.000,00 | 0,00 | 51.800.000,00 | 18.900.000,00 | 4.900.000,00 | 23.800.000,00 | 0,00 |
| UMUM | 123.112.500,00 | 12.862.500,00 | 0,00 | 135.975.000,00 | 49.612.500,00 | 12.862.500,00 | 62.475.000,00 | 0,00 |

### 4.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan = (harga − nilai sisa) ÷ umur | Dilepas (harga / akumulasi) | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| armada lama truk engkel | 10.500.000.000 | 3.237.500.000,00 | 0 | 0 | (10.500.000.000 − 2.100.000.000) ÷ 96 = 87.500.000,00 | - | 0 | 10.500.000.000 | 3.325.000.000,00 | 0 |
| armada lama truk tronton | 36.000.000.000 | 9.960.000.000,00 | 0 | 0 | (36.000.000.000 − 7.200.000.000) ÷ 120 = 240.000.000,00 | - | 0 | 36.000.000.000 | 10.200.000.000,00 | 0 |
| armada lama trailer kontainer | 22.000.000.000 | 8.946.666.666,67 | 0 | 0 | (22.000.000.000 − 4.400.000.000) ÷ 120 = 146.666.666,67 | - | 0 | 22.000.000.000 | 9.093.333.333,33 | 0 |
| armada lama truk tangki | 8.000.000.000 | 1.589.333.333,33 | 0 | 0 | (8.000.000.000 − 1.600.000.000) ÷ 120 = 53.333.333,33 | - | 0 | 8.000.000.000 | 1.642.666.666,67 | 0 |
| peralatan bengkel baru | 0 | 0,00 | 150.000.000 | 270.000.000 | (270.000.000 − 20.000.000) ÷ 60 = 4.166.666,67 | - | 0 | 270.000.000 | 4.166.666,67 | 0 |
| kendaraan pemasaran | 240.000.000 | 98.000.000,00 | 0 | 0 | (240.000.000 − 48.000.000) ÷ 96 = 2.000.000,00 | - | 0 | 240.000.000 | 100.000.000,00 | 0 |
| peralatan kantor | 36.000.000 | 19.000.000,00 | 0 | 0 | (36.000.000 − 0) ÷ 36 = 1.000.000,00 | - | 0 | 36.000.000 | 20.000.000,00 | 0 |

Sewa mulai bulan ini: nilai kini anuitas di muka = 25.000.000 × (1 − (1 + 0,01)^−36) ÷ 0,01 × (1 + 0,01) = 760.214.502,19. Liabilitas akhir = 760.214.502,19 − 25.000.000 = 735.214.502,19; bunga 0. Penyusutan hak guna = 760.214.502,19 ÷ 36 = 21.117.069,51; aset hak guna akhir 739.097.432,69. Porsi pokok 25.000.000,00.

Biaya dibayar di muka: amortisasi saldo pembuka = min(6.000.000 ÷ 2; sisa 3.000.000) = 3.000.000; amortisasi pembayaran baru = 2.000.000; saldo akhir = 25.000.000 + 0 − 5.000.000 = 20.000.000.

Penyusutan per tujuan: PABRIK 552.783.736,17 (ke pool 3), JUAL 2.000.000,00, UMUM 1.000.000,00.

### 4.9 Pool, utilisasi, faktor serap, alokasi, upah awak, beban pokok (K-29..K-37)
Asuransi armada = (30 × 4.000.000 + 44 × 12.000.000 + 20 × 15.000.000 + 10 × 14.000.000) ÷ 12 × 1,010024 = 91.575.509,33.

Bagian mengikuti kegiatan (K-29a): pemeliharaan pool 6.000 × 2.586 × 1,010024 = 15.671.532,38; utilitas pool 2.500 × 2.586 × 1,010024 = 6.529.805,16; jumlah 22.201.337,54.

Utilisasi armada (K-31) = hari jalan per kelas (trip armada sendiri ÷ trip per hari jalan: 562 + 718 + 366 + 200 = 1.846) ÷ unit-hari siap 2.586 = 0,713843774. Faktor serap = min(1; 0,713843774 ÷ 0,82) = 0,870541188.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | truk engkel | truk tronton | trailer kontainer | truk tangki |
|---|---|---|---|---|---|---|---|---|---|
| sdm tidak langsung | 67.221.000,00 | 13.444.200,00 | 53.776.800,00 | 46.814.919,36 | 6.961.880,64 | 11.281.662,39 | 31.769.161,28 | 9.386.343,11 | 7.821.952,59 |
| staf armada | 128.224.320,00 | 0,00 | 128.224.320,00 | 111.624.551,86 | 16.599.768,14 | 20.898.256,09 | 58.849.489,15 | 17.387.349,07 | 14.489.457,56 |
| penyusutan armada | 552.783.736,17 | 0,00 | 552.783.736,17 | 481.221.010,40 | 71.562.725,77 | 139.565.258,24 | 196.507.883,60 | 96.765.245,71 | 48.382.622,86 |
| asuransi armada | 91.575.509,33 | 0,00 | 91.575.509,33 | 79.720.252,69 | 11.855.256,65 | 23.120.722,94 | 32.553.977,90 | 16.030.367,90 | 8.015.183,95 |
| izin dan uji berkala | 35.350.840,00 | 0,00 | 35.350.840,00 | 30.774.362,25 | 4.576.477,75 | 8.925.279,08 | 12.566.792,94 | 6.188.193,49 | 3.094.096,75 |
| pemeliharaan pool | 45.451.080,00 | 18.180.432,00 | 27.270.648,00 | 23.740.222,31 | 3.530.425,69 | 12.157.962,39 | 17.118.411,04 | 8.429.520,59 | 4.214.760,29 |
| telematika | 15.150.360,00 | 0,00 | 15.150.360,00 | 13.189.012,39 | 1.961.347,61 | 3.825.119,60 | 5.385.768,40 | 2.652.082,93 | 1.326.041,46 |
| utilitas pool | 12.120.288,00 | 6.060.144,00 | 6.060.144,00 | 5.275.604,96 | 784.539,04 | 3.287.630,21 | 4.628.983,33 | 2.279.423,61 | 1.139.711,81 |
| rumah tangga pool | 8.080.192,00 | 0,00 | 8.080.192,00 | 7.034.139,94 | 1.046.052,06 | 1.316.925,85 | 3.708.463,20 | 1.095.682,31 | 913.068,59 |
| **Jumlah** | 955.957.325,51 | 37.684.776,00 | 918.272.549,51 | 799.394.076,16 | 118.878.473,34 | 224.378.816,77 | 363.088.930,83 | 160.214.208,71 | 89.396.895,85 |

Alokasi memakai porsi orang-hari siap (18,721917% / 52,720919% / 15,576635% / 12,980529%) untuk pool 1, 2, 9 dan porsi unit-hari siap (29,00232% / 40,835267% / 20,108275% / 10,054138%) untuk pool 3–8. **Beban kapasitas menganggur = 118.878.473,34**.

| Kelas | Upah awak = SDM LANGSUNG × porsi kebutuhan awak | Overhead alokasi | Overhead mengikuti kegiatan | Overhead per kelas | BBM | Ban dan pelumas | Servis | Darurat di jalan | Uang jalan + rute + penanganan | Truk vendor | Amortisasi perawatan besar | Penyusutan unit baru | Beban pokok per kelas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| truk engkel | 1.488.797.520,00 × 30 ÷ 162 = 275.703.244,44 | 224.378.816,77 | 22.201.337,54 × 750 ÷ 2.586 = 6.438.903,00 | 230.817.719,77 | 142.784.869,57 | 39.942.796,52 | 23.335.945,81 | 8.000.000 | 139.100.505,28 | 22.100.000,00 | 0,00 | 25.000.000,00 | 906.785.081,39 |
| truk tronton | 1.488.797.520,00 × 88 ÷ 162 = 808.729.517,04 | 363.088.930,83 | 22.201.337,54 × 1.056 ÷ 2.586 = 9.065.975,42 | 372.154.906,25 | 821.425.000,00 | 144.941.447,62 | 85.919.374,93 | 0 | 450.426.262,94 | 121.600.000,00 | 0,00 | 31.666.666,67 | 2.836.863.175,46 |
| trailer kontainer | 1.488.797.520,00 × 24 ÷ 162 = 220.562.595,56 | 160.214.208,71 | 22.201.337,54 × 520 ÷ 2.586 = 4.464.306,08 | 164.678.514,79 | 139.302.818,18 | 33.042.600,00 | 13.420.464,35 | 0 | 114.203.413,68 | 18.000.000,00 | 0,00 | 0,00 | 703.210.406,56 |
| truk tangki | 1.488.797.520,00 × 20 ÷ 162 = 183.802.162,96 | 89.396.895,85 | 22.201.337,54 × 260 ÷ 2.586 = 2.232.153,04 | 91.629.048,89 | 176.645.000,00 | 33.395.600,00 | 32.320.768,00 | 0 | 82.316.956,00 | 0,00 | 0,00 | 0,00 | 600.109.535,85 |

**Beban pokok penjualan = 906.785.081,39 + 2.836.863.175,46 + 703.210.406,56 + 600.109.535,85 + menganggur 118.878.473,34 = 5.165.846.672,60**.

### 4.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)
- Pengiriman (K-40) nol; komisi (K-41) = 1.205.398.400,00 × 2% = 24.107.968,00; promosi = 15.000.000 × 1,010024 = 15.150.360,00; listing 10.000.000; beban penjualan khusus engine 9.000.000.
- Cadangan kerugian piutang akhir 121.450.954,85 − awal 145.584.744,79 = beban -24.133.789,94.
- **Beban penjualan** = 0,00 + 24.107.968,00 + 15.150.360,00 + 10.000.000 + SDM JUAL 74.797.520,00 + penyusutan JUAL 2.000.000,00 + kerugian piutang -24.133.789,94 + khusus engine 9.000.000 = **110.922.058,06**.
- Beban umum tunai = jumlah dasar 61.000.000 × 1,010024 = 61.611.464,00. **Beban umum** = 61.611.464,00 + SDM UMUM 196.056.490,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 12.000.000 + amortisasi dibayar di muka 5.000.000 + biaya bersama 5.000.000 = **280.667.954,00**.
- **Lain-lain** = laba pelepasan register 0,00 + lain-lain 2.000.000 − provisi 40.000.000 + klaim asuransi yang pulih 2.400.000,00 + laba (rugi) pelepasan unit kelolaan 32.500.000,00 = **-3.100.000,00**.
- **Laba usaha** = 6.418.580.900,00 − 5.165.846.672,60 − 110.922.058,06 − 280.667.954,00 + -3.100.000,00 = **858.044.215,34**.
- Penyusutan total (K-101) = register 534.666.666,67 + hak guna 21.117.069,51 + perawatan besar 0,00 + unit baru 56.666.666,67 = 612.450.402,84; EBITDA = 1.470.494.618,18.
- Beban keuangan = bunga kredit investasi 16.850.000.000 × 10% ÷ 12 = 140.416.666,67 + bunga rekening koran 790.283.493,02 × 12% ÷ 12 = 7.902.834,93 + bunga sewa 0,00 − pendapatan bunga 1.500.000 = **146.819.501,60**.
- **Laba sebelum pajak** = 858.044.215,34 − 146.819.501,60 = **711.224.713,74**.
- PPh (K-83): penghasilan kena pajak kumulatif = laba sebelum pajak kumulatif 2.235.455.741,60 + koreksi kumulatif 10.000.000 − rugi fiskal awal 60.000.000 = 2.185.455.741,60; PPh tahun berjalan = max(0; itu) × 22% = 480.800.263,15; beban pajak kini bulan ini = 480.800.263,15 − 323.230.826,13 = **157.569.437,02**.
- Pajak tangguhan (K-85): beban = saldo bulan lalu 12.000.000 − saldo bulan ini 9.000.000 = 3.000.000.
- **Laba bersih** = 711.224.713,74 − 157.569.437,02 − 3.000.000 = **550.655.276,72**. Penghasilan komprehensif lain 0; laba komprehensif 550.655.276,72.

### 4.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran = (5.028.400.000,00 × 100% + 1.205.398.400,00 × 100% + 184.782.500,00 × 100%) × 11% = 706.043.899,00.
- Biaya operasi tunai engine (K-66) = pool 4–9 termasuk bagian bertarif 229.929.606,88 + servis 154.996.553,09 + rute 31.421.846,64 + penanganan 22.458.893,66 + truk vendor 161.700.000,00 + darurat di jalan 8.000.000 = 608.506.900,27. Uang jalan 732.166.397,60 tidak termasuk (dibayar tunai lewat kasbon, K-24).
- Dasar pembelian non-bahan = beban umum tunai 61.611.464,00 + biaya operasi tunai engine 608.506.900,27 + pengiriman 0,00 + promosi 15.150.360,00 + listing 10.000.000 + khusus engine 9.000.000 = 704.268.724,27.
- PPN masukan = (input 1.732.060.339,78 + non-bahan 704.268.724,27 + capex register 150.000.000 + perawatan besar 0 + pembelian unit 0) × 11% × 90% = 256.046.577,34.
- Setoran = saldo kurang bayar bulan lalu = 244.056.622,18. **Saldo PPN** = 244.056.622,18 + 706.043.899,00 − 256.046.577,34 − 244.056.622,18 = **449.997.321,66** (kurang bayar).
- **Utang PPh** = 263.230.826,13 + 157.569.437,02 − PPh 25 120.000.000 − PPh 29 0 = **300.800.263,15**.

### 4.12 Modal kerja (K-90..K-96)
- Piutang: kontrak dedicated 5.028.400.000,00 × (1 + 100% × 11%) × 45 ÷ 28 = 8.970.306.428,57; order spot 1.205.398.400,00 × (1 + 100% × 11%) × 30 ÷ 28 = 1.433.563.097,14; muatan balik 184.782.500,00 × (1 + 100% × 11%) × 21 ÷ 28 = 153.831.431,25; jumlah 10.557.700.956,96; cadangan 121.450.954,85.
- Utang usaha = 1.732.060.339,78 × (1 + 11% × 90%) × 14 ÷ 28 = 951.767.156,71. Utang lain-lain = 704.268.724,27 × 1,099 × 21 ÷ 28 = 580.493.495,98. Akrual = (61.611.464,00 + 608.506.900,27) × 5 ÷ 28 = 119.663.993,62.
- Liabilitas imbalan kerja = 462.000.000 + 12.000.000 − 30.000.000 + 0 = 444.000.000. Provisi = 23.000.000 + 40.000.000 − 0 = 63.000.000.
- **Aset modal kerja** = piutang 10.557.700.956,96 − cadangan 121.450.954,85 + persediaan 542.819.178,03 + kasbon 104.595.199,66 + piutang klaim 13.916.129,03 + uang muka pemasok 30.000.000 + dibayar di muka 20.000.000 = **11.147.580.508,83**.
- **Liabilitas modal kerja** = utang usaha 951.767.156,71 + utang lain 580.493.495,98 + uang muka pelanggan 30.000.000 + akrual 119.663.993,62 + THR 1.070.687.500,00 + gaji 296.835.750,00 + BPJS 45.647.687,50 + bonus 0,00 + imbalan kerja 444.000.000 + utang PPh 300.800.263,15 + saldo PPN 449.997.321,66 + provisi 63.000.000 = **4.352.893.168,62**.

### 4.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 550.655.276,72 + penyusutan 612.450.402,84 + beban pajak tangguhan 3.000.000 − laba pelepasan register 0,00 − laba (rugi) pelepasan unit 32.500.000,00 − kenaikan aset modal kerja (11.147.580.508,83 − 12.205.685.122,12) + kenaikan liabilitas modal kerja (4.352.893.168,62 − 4.474.876.696,71) − pengukuran kembali nonkas 0 = **2.069.726.764,76**.
- **Investasi** = hasil pelepasan register 0 + hasil pelepasan unit 520.000.000 − capex 150.000.000 − perawatan besar 0 − pembelian unit 0 = **370.000.000**.
- **Pendanaan sebelum rekening koran** = pencairan 0 − angsuran 150.000.000 − pokok sewa 25.000.000,00 + setoran modal 0 − dividen 0 = **-175.000.000,00**.
- Kas sebelum rekening koran = 1.500.000.000,00 + 2.069.726.764,76 + 370.000.000 + -175.000.000,00 = 3.764.726.764,76; di atas kas minimum 1.500.000.000: kelebihan 2.264.726.764,76, saldo rekening koran 790.283.493,02; dilunasi 790.283.493,02. Saldo rekening koran akhir 0,00.
- **Pendanaan** = -965.283.493,02; arus kas bersih = 1.474.443.271,74; **kas akhir = 2.974.443.271,74**. Uji kas metode langsung: penerimaan 8.900.085.283,33 − pengeluaran 7.425.642.011,58 memberi kas akhir 2.974.443.271,74 (selisih 0,00).

### 4.14 Neraca (K-102)
- **Jumlah aset** = kas 2.974.443.271,74 + aset modal kerja 11.147.580.508,83 + aset tetap register (77.046.000.000 − 24.385.166.666,67) + AdP 0 + hak guna 739.097.432,69 + aset kelolaan engine 4.686.666.666,67 + pajak tangguhan 9.000.000 = **72.217.621.213,26**.
- **Jumlah liabilitas** = liabilitas modal kerja 4.352.893.168,62 + kredit investasi 16.700.000.000 + rekening koran 0,00 + liabilitas sewa 735.214.502,19 = **21.788.107.670,81**.
- **Ekuitas** = modal 30.000.000.000 + saldo laba (19.878.858.265,73 + 550.655.276,72 − 0 = 20.429.513.542,45) + akumulasi OCI 0 = **50.429.513.542,45**. Aset − liabilitas − ekuitas = 0,00.

## 5. Hitungan tangan Maret 2027 (2027-03, 31 hari, hari kerja 26, indeks inflasi 1,01507412, indeks upah 1,05)

### 5.1 Armada, hari siap, awak (K-10, K-11)
| Kelas | Unit tersedia (akhir bulan lalu) | Unit akhir = tersedia + baru − dilepas | Hari siap = hari kerja + libur jalan − servis | Unit-hari siap | Kebutuhan awak | Orang-hari siap |
|---|---|---|---|---|---|---|
| truk engkel | 28 | 28 + 0 − 0 = 28 | 26 + 3 − 2 = 27 | 28 × 27 = 756 | 28 × 1 = 28 | 28 × 27 = 756 |
| truk tronton | 44 | 44 + 0 − 0 = 44 | 26 + 3 − 2 = 27 | 44 × 27 = 1.188 | 44 × 2 = 88 | 88 × 27 = 2.376 |
| trailer kontainer | 20 | 20 + 0 − 0 = 20 | 26 + 4 − 3 = 27 | 20 × 27 = 540 | 20 × 1,2 = 24 | 24 × 27 = 648 |
| truk tangki | 10 | 10 + 2 − 0 = 12 | 26 + 4 − 2 = 28 | 10 × 28 = 280 | 10 × 2 = 20 | 20 × 28 = 560 |

Jumlah unit-hari siap 2.764; jumlah orang-hari siap 4.340; jumlah kebutuhan awak 160.

### 5.2 Trip dan pendapatan (K-12..K-16)
| Kelas | Jenis order | Trip | Vendor | Armada sendiri | Tarif per trip | Tarif dasar = trip × tarif | Surcharge | Waktu tunggu | Potongan | Klaim susut | Pendapatan neto |
|---|---|---|---|---|---|---|---|---|---|---|---|
| truk engkel | kontrak dedicated | 720 | 0 | 720 | kontrak 1.600.000 | 720 × 1.600.000 = 1.152.000.000 | 0 | 0 | 0 | 0 | 1.152.000.000 |
| truk engkel | order spot | 320 | 32 | 288 | 380.000 × min(4; 5) = 1.520.000 | 320 × 1.520.000 = 486.400.000 | 320 × 40.000 = 12.800.000 | 0 | 0 | 0 | 499.200.000 |
| truk engkel | muatan balik | 110 | 0 | 110 | 250.000 × min(3,5; 5) = 875.000 | 110 × 875.000 = 96.250.000 | 0 | 0 | 0 | 0 | 96.250.000 |
| truk tronton | kontrak dedicated | 320 | 0 | 320 | kontrak 9.500.000 | 320 × 9.500.000 = 3.040.000.000 | 0 | 320 × 1 × 100.000 = 32.000.000 | 3% × tarif dasar = 91.200.000 | 0 | 2.980.800.000 |
| truk tronton | order spot | 170 | 34 | 136 | 520.000 × min(17; 20) = 8.840.000 | 170 × 8.840.000 = 1.502.800.000 | 170 × 450.000 = 76.500.000 | 0 | 0 | 0,2% × 1,5 × tarif dasar = 4.508.400 | 1.574.791.600 |
| truk tronton | muatan balik | 70 | 0 | 70 | 350.000 × min(14; 20) = 4.900.000 | 70 × 4.900.000 = 343.000.000 | 0 | 0 | 0 | 0,2% × 1,5 × tarif dasar = 1.029.000 | 341.971.000 |
| trailer kontainer | kontrak dedicated | 360 | 0 | 360 | kontrak 2.200.000 | 360 × 2.200.000 = 792.000.000 | 0 | 0 | 2% × tarif dasar = 15.840.000 | 0 | 776.160.000 |
| trailer kontainer | order spot | 130 | 19,5 | 110,5 | 110.000 × min(21; 25) = 2.310.000 | 130 × 2.310.000 = 300.300.000 | 0 | 130 × 2 × 75.000 = 19.500.000 | 0 | 0 | 319.800.000 |
| trailer kontainer | muatan balik | 45 | 0 | 45 | 70.000 × min(18; 25) = 1.260.000 | 45 × 1.260.000 = 56.700.000 | 0 | 0 | 0 | 0 | 56.700.000 |
| truk tangki | kontrak dedicated | 185 | 0 | 185 | kontrak 5.500.000 | 185 × 5.500.000 = 1.017.500.000 | 185 × 250.000 = 46.250.000 | 0 | 0 | 0,3% × 2 × tarif dasar = 6.105.000 | 1.057.645.000 |
| truk tangki | order spot | 25 | 0 | 25 | 400.000 × min(15; 16) = 6.000.000 | 25 × 6.000.000 = 150.000.000 | 0 | 0 | 0 | 0,4% × 2 × tarif dasar = 1.200.000 | 148.800.000 |

Pendapatan neto per jenis order: kontrak dedicated 5.966.605.000,00; order spot 2.542.591.600,00; muatan balik 494.921.000,00. **Pendapatan bersih = 9.004.117.600,00**.

### 5.3 Km dan pemakaian input (K-20, K-21)
| Kelas | Km bermuatan = Σ trip sendiri × jarak | Porsi km kosong | Km total | Solar (liter) | Ban | Pelumas (liter) |
|---|---|---|---|---|---|---|
| truk engkel | 720 × 60 + 288 × 80 + 110 × 50 = 71.740 | 0,5 × (1 − 0,15) = 0,425 | 71.740 ÷ 0,575 = 124.765,217391 | 124.765,217391 × 0,12 × 1,03 = 15.420,98087 | 124.765,217391 × 6 ÷ 60.000 = 12,476522 | 124.765,217391 × 0,002 × 1,02 = 254,521043 |
| truk tronton | 320 × 350 + 136 × 400 + 70 × 300 = 187.400 | 0,5 × (1 − 0,2) = 0,4 | 187.400 ÷ 0,6 = 312.333,333333 | 312.333,333333 × 0,3 × 1,03 = 96.511 | 312.333,333333 × 10 ÷ 70.000 = 44,619048 | 312.333,333333 × 0,004 × 1,02 = 1.274,32 |
| trailer kontainer | 360 × 40 + 110,5 × 60 + 45 × 40 = 22.830 | 0,5 × (1 − 0,1) = 0,45 | 22.830 ÷ 0,55 = 41.509,090909 | 41.509,090909 × 0,38 × 1,03 = 16.246,658182 | 41.509,090909 × 22 ÷ 80.000 = 11,415 | 41.509,090909 × 0,005 × 1,02 = 211,696364 |
| truk tangki | 185 × 150 + 25 × 200 = 32.750 | 0,5 × (1 − 0) = 0,5 | 32.750 ÷ 0,5 = 65.500 | 65.500 × 0,28 × 1,03 = 18.890,2 | 65.500 × 10 ÷ 70.000 = 9,357143 | 65.500 × 0,004 × 1,02 = 267,24 |

### 5.4 Pembelian dan persediaan input (K-22, K-23)
| Input | Pemakaian | Target stok = pemakaian bulan berikut × hari stok ÷ hari kalender | Dibeli = maks(0; pemakaian + target − stok awal) | Stok akhir | Nilai pembelian = dibeli × harga | Harga rata-rata = (saldo awal + pembelian) ÷ (stok awal + dibeli) | Nilai dipakai | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| solar | 147.068,839051 | 147.068,839051 × 3 ÷ 31 = 14.232,468295 | 147.068,839051 + 14.232,468295 − 15.757,375613 = 145.543,931734 | 14.232,468295 | 145.543,931734 × 13.000 = 1.892.071.112,54 | (196.967.195,16 + 1.892.071.112,54) ÷ (15.757,375613 + 145.543,931734) = 12.951,155462 | 147.068,839051 × 12.951,155462 = 1.904.711.398,20 | 184.326.909,50 |
| ban | 77,867712 | 77,867712 × 30 ÷ 31 = 75,355851 | 77,867712 + 75,355851 − 83,429692 = 69,793871 | 75,355851 | 69,793871 × 3.200.000 = 223.340.387,48 | (266.975.013,31 + 223.340.387,48) ÷ (83,429692 + 69,793871) = 3.200.000 | 77,867712 × 3.200.000 = 249.176.679,09 | 241.138.721,70 |
| pelumas | 2.007,777407 | 2.007,777407 × 20 ÷ 31 = 1.295,340263 | 2.007,777407 + 1.295,340263 − 1.434,126719 = 1.868,99095 | 1.295,340263 | 1.868,99095 × 57.000 = 106.532.484,17 | (78.876.969,57 + 106.532.484,17) ÷ (1.434,126719 + 1.868,99095) = 56.131,652661 | 2.007,777407 × 56.131,652661 = 112.699.864,04 | 72.709.589,70 |

Pembelian input operasi (dasar utang usaha dan PPN masukan) = 1.892.071.112,54 + 223.340.387,48 + 106.532.484,17 = 2.221.943.984,19. Persediaan akhir = 498.175.220,90.

### 5.5 Biaya operasi per kelas (K-23..K-27)
| Kelas | Beban BBM | Beban ban + pelumas | Uang jalan dan tol | Biaya rute | Penanganan (trip × ton × tarif) | Truk vendor | Servis = (km × per km + unit × per unit) × indeks | Darurat di jalan | Klaim asuransi pulih |
|---|---|---|---|---|---|---|---|---|---|
| truk engkel | 15.420,98087 × 12.951,155462 = 199.719.520,62 | 39.924.869,57 + 14.286.686,81 = 54.211.556,37 | (720 × 150.000 + 288 × 180.000 + 110 × 100.000) × 1,01507412 = 173.415.262,66 | 0 | (288 × 4 × 15.000) × 1,01507412 = 17.540.480,79 | 32 × 1.300.000 = 41.600.000,00 | (124.765,217391 × 250 + 28 × 0) × 1,01507412 = 31.661.485,81 | 0 | 0 |
| truk tronton | 96.511 × 12.951,155462 = 1.249.928.964,81 | 142.780.952,38 + 71.529.687,62 = 214.310.640,00 | (320 × 1.200.000 + 136 × 1.350.000 + 70 × 900.000) × 1,01507412 = 640.105.740,07 | 0 | (136 × 17 × 12.000) × 1,01507412 = 28.162.216,39 | 34 × 7.600.000 = 258.400.000,00 | (312.333,333333 × 400 + 44 × 0) × 1,01507412 = 126.816.593,39 | 0 | 0 |
| trailer kontainer | 16.246,658182 × 12.951,155462 = 210.412.995,85 | 36.528.000,00 + 11.882.866,75 = 48.410.866,75 | (360 × 220.000 + 110,5 × 260.000 + 45 × 180.000) × 1,01507412 = 117.779.050,14 | (360 × 85.000 + 110,5 × 85.000 + 45 × 85.000) × 1,01507412 = 44.478.010,25 | 0 | 19,5 × 2.000.000 = 39.000.000,00 | (41.509,090909 × 466,666667 + 20 × 0) × 1,01507412 = 19.662.908,50 | 20.000.000 | 20.000.000 × 50% = 10.000.000 |
| truk tangki | 18.890,2 × 12.951,155462 = 244.649.916,91 | 29.942.857,14 + 15.000.622,86 = 44.943.480,00 | (185 × 500.000 + 25 × 650.000) × 1,01507412 = 110.389.310,55 | 0 | 0 | 0 | (65.500 × 500 + 10 × 750.000) × 1,01507412 = 40.856.733,33 | 15.000.000 | 15.000.000 × 70% = 10.500.000 |

Kasbon sopir = 1.041.689.363,43 × 4 ÷ 31 = 134.411.530,76.
Piutang klaim asuransi (K-27) = klaim bulan ini 20.500.000,00 × min(1; 45 ÷ 31) = 20.500.000,00, ditambah klaim bulan lalu 2.400.000,00 × min(1; 14 ÷ 28) = 1.200.000,00; saldo **21.700.000,00**. Cek hari klaim (memo) 0.

### 5.6 Aset kelolaan engine (K-28, K-28a, K-28b)
Perawatan besar (K-28): saldo awal nol dan tidak ada pengeluaran, jadi amortisasi dan saldo nol.

| Kelas | Unit kelolaan awal | Dibeli × harga | Dilepas = min(isian; unit awal) | Nilai buku per unit | Nilai buku dilepas | Hasil kas | Laba (rugi) pelepasan |
|---|---|---|---|---|---|---|---|
| truk engkel | 4 | 0 | min(0; 4) = 0 | 950.000.000,00 ÷ 4 = 237.500.000,00 | 0,00 | 0 | 0,00 |
| truk tronton | 4 | 0 | min(0; 4) = 0 | 3.736.666.666,67 ÷ 4 = 934.166.666,67 | 0,00 | 0 | 0,00 |
| trailer kontainer | 0 | 0 | min(0; 0) = 0 | 0 (unit awal nol) | 0,00 | 0 | 0,00 |
| truk tangki | 0 | 2 × 880.000.000 = 1.760.000.000 | min(0; 0) = 0 | 0 (unit awal nol) | 0,00 | 0 | 0,00 |

| Kelas | Penyusutan saldo pembuka = min(dasar ÷ sisa umur; sisa pembuka; nilai buku awal − dilepas) | Penyusutan pembelian baru = min(Σ cicilan − cicilan yang dilepas; batas) | Penyusutan unit baru | Nilai buku akhir = awal + beli − penyusutan − dilepas | Unit kelolaan akhir |
|---|---|---|---|---|---|
| truk engkel | min(1.000.000.000,00 ÷ 40 = 25.000.000,00; 950.000.000,00; 950.000.000,00) = 25.000.000,00 | 0 | 25.000.000,00 | 950.000.000,00 + 0 − 25.000.000,00 − 0,00 = 925.000.000,00 | 4 |
| truk tronton | 0 | min(3.800.000.000 ÷ 120 = 31.666.666,67; 3.736.666.666,67) = 31.666.666,67 | 31.666.666,67 | 3.736.666.666,67 + 0 − 31.666.666,67 − 0,00 = 3.705.000.000,00 | 4 |
| trailer kontainer | 0 | 0 | 0,00 | 0,00 + 0 − 0,00 − 0,00 = 0,00 | 0 |
| truk tangki | 0 | min(1.760.000.000 ÷ 120 = 14.666.666,67; 1.760.000.000,00) = 14.666.666,67 | 14.666.666,67 | 0,00 + 1.760.000.000 − 14.666.666,67 − 0,00 = 1.745.333.333,33 | 2 |

Aset tetap kelolaan engine = perawatan besar 0,00 + unit baru 6.375.333.333,33 = 6.375.333.333,33.

### 5.7 SDM per kelompok (K-50..K-58)
| Kelas | Jam awak = Σ trip sendiri × (jam jalan + jam henti) | Premi dasar = Σ trip sendiri × premi |
|---|---|---|
| truk engkel | 720 × 4,5 + 288 × 5,5 + 110 × 3,5 = 5.209 | 720 × 50.000 + 288 × 60.000 + 110 × 40.000 = 57.680.000 |
| truk tronton | 320 × 14 + 136 × 15 + 70 × 12 = 7.360 | 320 × 300.000 + 136 × 320.000 + 70 × 250.000 = 157.020.000 |
| trailer kontainer | 360 × 4,5 + 110,5 × 5,5 + 45 × 4 = 2.407,75 | 360 × 70.000 + 110,5 × 80.000 + 45 × 60.000 = 36.740.000 |
| truk tangki | 185 × 7 + 25 × 8 = 1.495 | 185 × 150.000 + 25 × 180.000 = 32.250.000 |

Upah harian = 16.471,75 jam × 12.000 × 1,05 = 207.544.050,00; premi × indeks upah = 297.874.500,00; jumlah upah harian dan premi 505.418.550,00.

| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | Upah harian dan premi | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = (gaji + harian) × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.145.000 | 165 × 5.145.000 × 1,1 = 933.817.500 | 505.418.550,00 | 70.743.750,00 | 35.371.875,00 | 33.957.000 + 31.410.225 + 4.584.195 + 2.546.775 + 16.978.500 = 89.476.695 | 1.634.828.370,00 | 1.439.236.050,00 × 5 ÷ 31 = 232.134.846,77 | 89.476.695 × 10 ÷ 31 = 28.863.450,00 |
| TIDAK_LANGSUNG | 5.250.000 | 10 × 5.250.000 × 1,05 = 55.125.000 | 0,00 | 4.375.000,00 | 2.187.500,00 | 2.100.000 + 1.942.500 + 283.500 + 157.500 + 1.050.000 = 5.533.500 | 67.221.000,00 | 55.125.000,00 × 5 ÷ 31 = 8.891.129,03 | 5.533.500 × 10 ÷ 31 = 1.785.000,00 |
| STAF_PABRIK | 8.400.000 | 12 × 8.400.000 × 1 = 100.800.000 | 0,00 | 8.400.000,00 | 8.400.000,00 | 4.032.000 + 3.729.600 + 544.320 + 302.400 + 2.016.000 = 10.624.320 | 128.224.320,00 | 100.800.000,00 × 5 ÷ 31 = 16.258.064,52 | 10.624.320 × 10 ÷ 31 = 3.427.200,00 |
| JUAL | 7.350.000 | 8 × 7.350.000 × 1 = 58.800.000 | 0,00 | 4.900.000,00 | 4.900.000,00 | 2.352.000 + 2.175.600 + 317.520 + 176.400 + 1.176.000 = 6.197.520 | 74.797.520,00 | 58.800.000,00 × 5 ÷ 31 = 9.483.870,97 | 6.197.520 × 10 ÷ 31 = 1.999.200,00 |
| UMUM | 11.025.000 | 14 × 11.025.000 × 1 = 154.350.000 | 0,00 | 12.862.500,00 | 12.862.500,00 | 6.174.000 + 5.710.950 + 833.490 + 463.050 + 2.800.000 = 15.981.490 | 196.056.490,00 | 154.350.000,00 × 5 ÷ 31 = 24.895.161,29 | 15.981.490 × 10 ÷ 31 = 5.155.319,35 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 747.862.500,00 | 70.743.750,00 | 818.606.250,00 | 0,00 | 0,00 | 35.371.875,00 | 0,00 | 35.371.875,00 |
| TIDAK_LANGSUNG | 46.250.000,00 | 4.375.000,00 | 50.625.000,00 | 0,00 | 0,00 | 2.187.500,00 | 0,00 | 2.187.500,00 |
| STAF_PABRIK | 88.800.000,00 | 8.400.000,00 | 97.200.000,00 | 0,00 | 0,00 | 8.400.000,00 | 0,00 | 8.400.000,00 |
| JUAL | 51.800.000,00 | 4.900.000,00 | 56.700.000,00 | 0,00 | 0,00 | 4.900.000,00 | 0,00 | 4.900.000,00 |
| UMUM | 135.975.000,00 | 12.862.500,00 | 148.837.500,00 | 0,00 | 0,00 | 12.862.500,00 | 0,00 | 12.862.500,00 |

### 5.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan = (harga − nilai sisa) ÷ umur | Dilepas (harga / akumulasi) | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| armada lama truk engkel | 10.500.000.000 | 3.325.000.000,00 | 0 | 0 | (10.500.000.000 − 2.100.000.000) ÷ 96 = 87.500.000,00 | - | 0 | 10.500.000.000 | 3.412.500.000,00 | 0 |
| armada lama truk tronton | 36.000.000.000 | 10.200.000.000,00 | 0 | 0 | (36.000.000.000 − 7.200.000.000) ÷ 120 = 240.000.000,00 | - | 0 | 36.000.000.000 | 10.440.000.000,00 | 0 |
| armada lama trailer kontainer | 22.000.000.000 | 9.093.333.333,33 | 0 | 0 | (22.000.000.000 − 4.400.000.000) ÷ 120 = 146.666.666,67 | - | 0 | 22.000.000.000 | 9.240.000.000,00 | 0 |
| armada lama truk tangki | 8.000.000.000 | 1.642.666.666,67 | 0 | 0 | (8.000.000.000 − 1.600.000.000) ÷ 120 = 53.333.333,33 | - | 0 | 8.000.000.000 | 1.696.000.000,00 | 0 |
| peralatan bengkel baru | 270.000.000 | 4.166.666,67 | 0 | 0 | (270.000.000 − 20.000.000) ÷ 60 = 4.166.666,67 | - | 0 | 270.000.000 | 8.333.333,33 | 0 |
| kendaraan pemasaran | 240.000.000 | 100.000.000,00 | 0 | 0 | 0 | 240.000.000 / 100.000.000,00 | 150.000.000 − (240.000.000 − 100.000.000,00) = 10.000.000,00 | 0 | 0,00 | 0 |
| peralatan kantor | 36.000.000 | 20.000.000,00 | 0 | 0 | (36.000.000 − 0) ÷ 36 = 1.000.000,00 | - | 0 | 36.000.000 | 21.000.000,00 | 0 |

Sewa: bunga = 735.214.502,19 × 0,01 = 7.352.145,02; liabilitas akhir = 735.214.502,19 + 7.352.145,02 − 25.000.000 = 717.566.647,21; penyusutan hak guna 21.117.069,51; aset hak guna akhir 717.980.363,18; porsi pokok = 25.000.000 − 7.352.145,02 = 17.647.854,98.

Biaya dibayar di muka: amortisasi saldo pembuka = min(6.000.000 ÷ 2; sisa 0) = 0; amortisasi pembayaran baru = 2.000.000; saldo akhir = 20.000.000 + 0 − 2.000.000 = 18.000.000.

Penyusutan per tujuan: PABRIK 552.783.736,17 (ke pool 3), JUAL 0,00, UMUM 1.000.000,00.

### 5.9 Pool, utilisasi, faktor serap, alokasi, upah awak, beban pokok (K-29..K-37)
Asuransi armada = (28 × 4.000.000 + 44 × 12.000.000 + 20 × 15.000.000 + 10 × 14.000.000) ÷ 12 × 1,01507412 = 91.356.670,80.

Bagian mengikuti kegiatan (K-29a): pemeliharaan pool 6.000 × 2.764 × 1,01507412 = 16.833.989,21; utilitas pool 3.000 × 2.764 × 1,01507412 = 8.416.994,60; jumlah 25.250.983,81.

Utilisasi armada (K-31) = hari jalan per kelas (trip armada sendiri ÷ trip per hari jalan: 745,333333 + 1.052 + 515,5 + 262,5 = 2.575,333333) ÷ unit-hari siap 2.764 = 0,931741438. Faktor serap = min(1; 0,931741438 ÷ 0,82) = 1.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | truk engkel | truk tronton | trailer kontainer | truk tangki |
|---|---|---|---|---|---|---|---|---|---|
| sdm tidak langsung | 67.221.000,00 | 13.444.200,00 | 53.776.800,00 | 53.776.800,00 | 0,00 | 11.709.464,52 | 36.801.174,19 | 10.036.683,87 | 8.673.677,42 |
| staf armada | 128.224.320,00 | 0,00 | 128.224.320,00 | 128.224.320,00 | 0,00 | 22.335.849,29 | 70.198.383,48 | 19.145.013,68 | 16.545.073,55 |
| penyusutan armada | 552.783.736,17 | 0,00 | 552.783.736,17 | 552.783.736,17 | 0,00 | 151.195.551,57 | 237.593.009,61 | 107.996.822,55 | 55.998.352,43 |
| asuransi armada | 91.356.670,80 | 0,00 | 91.356.670,80 | 91.356.670,80 | 0,00 | 24.987.569,87 | 39.266.181,23 | 17.848.264,19 | 9.254.655,51 |
| izin dan uji berkala | 35.527.594,20 | 0,00 | 35.527.594,20 | 35.527.594,20 | 0,00 | 9.717.388,28 | 15.270.181,59 | 6.940.991,63 | 3.599.032,70 |
| pemeliharaan pool | 45.678.335,40 | 18.271.334,16 | 27.407.001,24 | 27.407.001,24 | 0,00 | 12.493.784,94 | 19.633.090,61 | 8.924.132,10 | 4.627.327,75 |
| telematika | 15.226.111,80 | 0,00 | 15.226.111,80 | 15.226.111,80 | 0,00 | 4.164.594,98 | 6.544.363,54 | 2.974.710,70 | 1.542.442,58 |
| utilitas pool | 12.180.889,44 | 6.090.444,72 | 6.090.444,72 | 6.090.444,72 | 0,00 | 3.331.675,98 | 5.235.490,83 | 2.379.768,56 | 1.233.954,07 |
| rumah tangga pool | 8.120.592,96 | 0,00 | 8.120.592,96 | 8.120.592,96 | 0,00 | 1.414.554,90 | 4.445.743,98 | 1.212.475,63 | 1.047.818,45 |
| **Jumlah** | 956.319.250,77 | 37.805.978,88 | 918.513.271,89 | 918.513.271,89 | 0,00 | 241.350.434,33 | 434.987.619,07 | 177.458.862,91 | 102.522.334,46 |

Alokasi memakai porsi orang-hari siap (17,419355% / 54,746544% / 14,930876% / 12,903226%) untuk pool 1, 2, 9 dan porsi unit-hari siap (27,351664% / 42,981187% / 19,536903% / 10,130246%) untuk pool 3–8. **Beban kapasitas menganggur = 0,00**.

| Kelas | Upah awak = SDM LANGSUNG × porsi kebutuhan awak | Overhead alokasi | Overhead mengikuti kegiatan | Overhead per kelas | BBM | Ban dan pelumas | Servis | Darurat di jalan | Uang jalan + rute + penanganan | Truk vendor | Amortisasi perawatan besar | Penyusutan unit baru | Beban pokok per kelas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| truk engkel | 1.634.828.370,00 × 28 ÷ 160 = 286.094.964,75 | 241.350.434,33 | 25.250.983,81 × 756 ÷ 2.764 = 6.906.564,31 | 248.256.998,65 | 199.719.520,62 | 54.211.556,37 | 31.661.485,81 | 0 | 190.955.743,45 | 41.600.000,00 | 0,00 | 25.000.000,00 | 1.077.500.269,66 |
| truk tronton | 1.634.828.370,00 × 88 ÷ 160 = 899.155.603,50 | 434.987.619,07 | 25.250.983,81 × 1.188 ÷ 2.764 = 10.853.172,49 | 445.840.791,56 | 1.249.928.964,81 | 214.310.640,00 | 126.816.593,39 | 0 | 668.267.956,46 | 258.400.000,00 | 0,00 | 31.666.666,67 | 3.894.387.216,39 |
| trailer kontainer | 1.634.828.370,00 × 24 ÷ 160 = 245.224.255,50 | 177.458.862,91 | 25.250.983,81 × 540 ÷ 2.764 = 4.933.260,22 | 182.392.123,13 | 210.412.995,85 | 48.410.866,75 | 19.662.908,50 | 20.000.000 | 162.257.060,40 | 39.000.000,00 | 0,00 | 0,00 | 927.360.210,14 |
| truk tangki | 1.634.828.370,00 × 20 ÷ 160 = 204.353.546,25 | 102.522.334,46 | 25.250.983,81 × 280 ÷ 2.764 = 2.557.986,78 | 105.080.321,24 | 244.649.916,91 | 44.943.480,00 | 40.856.733,33 | 15.000.000 | 110.389.310,55 | 0,00 | 0,00 | 14.666.666,67 | 779.939.974,95 |

**Beban pokok penjualan = 1.077.500.269,66 + 3.894.387.216,39 + 927.360.210,14 + 779.939.974,95 + menganggur 0,00 = 6.679.187.671,13**.

### 5.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)
- Pengiriman (K-40) nol; komisi (K-41) = 2.542.591.600,00 × 2% = 50.851.832,00; promosi = 15.000.000 × 1,01507412 = 15.226.111,80; listing 0; beban penjualan khusus engine 13.000.000.
- Cadangan kerugian piutang akhir 158.207.012,04 − awal 121.450.954,85 = beban 36.756.057,19.
- **Beban penjualan** = 0,00 + 50.851.832,00 + 15.226.111,80 + 0 + SDM JUAL 74.797.520,00 + penyusutan JUAL 0,00 + kerugian piutang 36.756.057,19 + khusus engine 13.000.000 = **190.631.520,99**.
- Beban umum tunai = jumlah dasar 61.000.000 × 1,01507412 = 61.919.521,32. **Beban umum** = 61.919.521,32 + SDM UMUM 196.056.490,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 12.000.000 + amortisasi dibayar di muka 2.000.000 + biaya bersama 5.000.000 = **277.976.011,32**.
- **Lain-lain** = laba pelepasan register 10.000.000,00 + lain-lain 0 − provisi 3.000.000 + klaim asuransi yang pulih 20.500.000,00 + laba (rugi) pelepasan unit kelolaan 0,00 = **27.500.000,00**.
- **Laba usaha** = 9.004.117.600,00 − 6.679.187.671,13 − 190.631.520,99 − 277.976.011,32 + 27.500.000,00 = **1.883.822.396,56**.
- Penyusutan total (K-101) = register 532.666.666,67 + hak guna 21.117.069,51 + perawatan besar 0,00 + unit baru 71.333.333,33 = 625.117.069,51; EBITDA = 2.508.939.466,07.
- Beban keuangan = bunga kredit investasi 16.700.000.000 × 10% ÷ 12 = 139.166.666,67 + bunga rekening koran 0,00 × 12% ÷ 12 = 0,00 + bunga sewa 7.352.145,02 − pendapatan bunga 1.500.000 = **145.018.811,69**.
- **Laba sebelum pajak** = 1.883.822.396,56 − 145.018.811,69 = **1.738.803.584,87**.
- PPh (K-83): penghasilan kena pajak kumulatif = laba sebelum pajak kumulatif 3.974.259.326,47 + koreksi kumulatif 15.000.000 − rugi fiskal awal 60.000.000 = 3.929.259.326,47; PPh tahun berjalan = max(0; itu) × 22% = 864.437.051,82; beban pajak kini bulan ini = 864.437.051,82 − 480.800.263,15 = **383.636.788,67**.
- Pajak tangguhan (K-85): beban = saldo bulan lalu 9.000.000 − saldo bulan ini 5.000.000 = 4.000.000.
- **Laba bersih** = 1.738.803.584,87 − 383.636.788,67 − 4.000.000 = **1.351.166.796,20**. Penghasilan komprehensif lain -15.000.000; laba komprehensif 1.336.166.796,20.

### 5.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran = (5.966.605.000,00 × 100% + 2.542.591.600,00 × 100% + 494.921.000,00 × 100%) × 11% = 990.452.936,00.
- Biaya operasi tunai engine (K-66) = pool 4–9 termasuk bagian bertarif 233.341.178,41 + servis 218.997.721,03 + rute 44.478.010,25 + penanganan 45.702.697,18 + truk vendor 339.000.000,00 + darurat di jalan 35.000.000 = 916.519.606,87. Uang jalan 1.041.689.363,43 tidak termasuk (dibayar tunai lewat kasbon, K-24).
- Dasar pembelian non-bahan = beban umum tunai 61.919.521,32 + biaya operasi tunai engine 916.519.606,87 + pengiriman 0,00 + promosi 15.226.111,80 + listing 0 + khusus engine 13.000.000 = 1.006.665.239,99.
- PPN masukan = (input 2.221.943.984,19 + non-bahan 1.006.665.239,99 + capex register 0 + perawatan besar 0 + pembelian unit 1.760.000.000) × 11% × 90% = 493.872.313,19.
- Setoran = saldo kurang bayar bulan lalu = 449.997.321,66. **Saldo PPN** = 449.997.321,66 + 990.452.936,00 − 493.872.313,19 − 449.997.321,66 = **496.580.622,81** (kurang bayar).
- **Utang PPh** = 300.800.263,15 + 383.636.788,67 − PPh 25 120.000.000 − PPh 29 60.000.000 = **504.437.051,82**.

### 5.12 Modal kerja (K-90..K-96)
- Piutang: kontrak dedicated 5.966.605.000,00 × (1 + 100% × 11%) × 45 ÷ 31 = 9.613.932.895,16; order spot 2.542.591.600,00 × (1 + 100% × 11%) × 30 ÷ 31 = 2.731.235.492,90; muatan balik 494.921.000,00 × (1 + 100% × 11%) × 21 ÷ 31 = 372.148.661,61; jumlah 12.717.317.049,68; cadangan 158.207.012,04.
- Utang usaha = 2.221.943.984,19 × (1 + 11% × 90%) × 14 ÷ 31 = 1.102.800.972,28. Utang lain-lain = 1.006.665.239,99 × 1,099 × 21 ÷ 31 = 749.446.034,64. Akrual = (61.919.521,32 + 916.519.606,87) × 5 ÷ 31 = 157.812.762,61.
- Liabilitas imbalan kerja = 444.000.000 + 12.000.000 − 0 + 15.000.000 = 471.000.000. Provisi = 63.000.000 + 3.000.000 − 5.000.000 = 61.000.000.
- **Aset modal kerja** = piutang 12.717.317.049,68 − cadangan 158.207.012,04 + persediaan 498.175.220,90 + kasbon 134.411.530,76 + piutang klaim 21.700.000,00 + uang muka pemasok 20.000.000 + dibayar di muka 18.000.000 = **13.251.396.789,30**.
- **Liabilitas modal kerja** = utang usaha 1.102.800.972,28 + utang lain 749.446.034,64 + uang muka pelanggan 45.000.000 + akrual 157.812.762,61 + THR 0,00 + gaji 291.663.072,58 + BPJS 41.230.169,35 + bonus 63.721.875,00 + imbalan kerja 471.000.000 + utang PPh 504.437.051,82 + saldo PPN 496.580.622,81 + provisi 61.000.000 = **3.984.692.561,10**.

### 5.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 1.351.166.796,20 + penyusutan 625.117.069,51 + beban pajak tangguhan 4.000.000 − laba pelepasan register 10.000.000,00 − laba (rugi) pelepasan unit 0,00 − kenaikan aset modal kerja (13.251.396.789,30 − 11.147.580.508,83) + kenaikan liabilitas modal kerja (3.984.692.561,10 − 4.352.893.168,62) − pengukuran kembali nonkas 15.000.000 = **-516.733.022,28**.
- **Investasi** = hasil pelepasan register 150.000.000 + hasil pelepasan unit 0 − capex 0 − perawatan besar 0 − pembelian unit 1.760.000.000 = **-1.610.000.000**.
- **Pendanaan sebelum rekening koran** = pencairan 0 − angsuran 175.000.000 − pokok sewa 17.647.854,98 + setoran modal 0 − dividen 1.500.000.000 = **-1.692.647.854,98**.
- Kas sebelum rekening koran = 2.974.443.271,74 + -516.733.022,28 + -1.610.000.000 + -1.692.647.854,98 = -844.937.605,52; di bawah kas minimum 1.500.000.000: kekurangan 2.344.937.605,52, sisa plafon 3.000.000.000 − 0,00 = 3.000.000.000,00; ditarik 2.344.937.605,52. Saldo rekening koran akhir 2.344.937.605,52.
- **Pendanaan** = 652.289.750,54; arus kas bersih = -1.474.443.271,74; **kas akhir = 1.500.000.000,00**. Uji kas metode langsung: penerimaan 10.359.108.177,84 − pengeluaran 11.833.551.449,58 memberi kas akhir 1.500.000.000,00 (selisih 0,00).

### 5.14 Neraca (K-102)
- **Jumlah aset** = kas 1.500.000.000,00 + aset modal kerja 13.251.396.789,30 + aset tetap register (76.806.000.000 − 24.817.833.333,33) + AdP 0 + hak guna 717.980.363,18 + aset kelolaan engine 6.375.333.333,33 + pajak tangguhan 5.000.000 = **73.837.877.152,48**.
- **Jumlah liabilitas** = liabilitas modal kerja 3.984.692.561,10 + kredit investasi 16.525.000.000 + rekening koran 2.344.937.605,52 + liabilitas sewa 717.566.647,21 = **23.572.196.813,83**.
- **Ekuitas** = modal 30.000.000.000 + saldo laba (20.429.513.542,45 + 1.351.166.796,20 − 1.500.000.000 = 20.280.680.338,65) + akumulasi OCI -15.000.000 = **50.265.680.338,65**. Aset − liabilitas − ekuitas = 0,00.

## 6. Ringkasan pos laporan (sama dengan `kunci.csv`, dibulatkan)

| Pos | Label | Januari | Februari | Maret |
|---|---|---|---|---|
| L1.13.PPH_YTD | PPh badan tahun berjalan | 323.230.826 | 480.800.263 | 864.437.052 |
| L1.13.PPH | Beban PPh badan bulan ini | 323.230.826 | 157.569.437 | 383.636.789 |
| L1.13.PAJAK_TANGGUHAN | Beban (manfaat) pajak tangguhan | 3.000.000 | 3.000.000 | 4.000.000 |
| L1.13.UTANG_PPH | Utang (lebih bayar) PPh badan | 263.230.826 | 300.800.263 | 504.437.052 |
| L1.13.PPH_FINAL | Beban PPh final | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | Utang (dibayar di muka) PPh final | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | PPN keluaran | 914.294.700 | 706.043.899 | 990.452.936 |
| L1.13.DASAR_BELI_LAIN | Pembelian non-bahan kena PPN | 934.957.352 | 704.268.724 | 1.006.665.240 |
| L1.13.PPN_MASUKAN | PPN masukan | 670.238.078 | 256.046.577 | 493.872.313 |
| L1.13.SETOR_PPN | Setoran PPN | 160.000.000 | 244.056.622 | 449.997.322 |
| L1.13.SALDO_PPN | Saldo PPN kurang (lebih) bayar | 244.056.622 | 449.997.322 | 496.580.623 |
| L1.13.OCI_UKUR_ULANG | OCI pengukuran kembali imbalan kerja | 0 | 0 | -15.000.000 |
| L1.13.OCI_LINDUNG | OCI lindung nilai arus kas | 0 | 0 | 0 |
| L1.13.OCI | Penghasilan komprehensif lain | 0 | 0 | -15.000.000 |
| L1.13.AKUM_OCI | Akumulasi penghasilan komprehensif lain | 0 | 0 | -15.000.000 |
| L1.13.MODAL | Modal disetor | 30.000.000.000 | 30.000.000.000 | 30.000.000.000 |
| L1.13.SALDO_LABA | Saldo laba | 19.878.858.266 | 20.429.513.542 | 20.280.680.339 |
| L1.15.PENDAPATAN | Pendapatan bersih | 8.311.770.000 | 6.418.580.900 | 9.004.117.600 |
| L1.15.HPP | Beban pokok penjualan | 6.212.494.311 | 5.165.846.673 | 6.679.187.671 |
| L1.15.LABA_KOTOR | Laba kotor | 2.099.275.689 | 1.252.734.227 | 2.324.929.929 |
| L1.15.BEBAN_JUAL | Beban penjualan | 189.577.505 | 110.922.058 | 190.631.521 |
| L1.15.BEBAN_UMUM | Beban umum dan administrasi | 280.300.490 | 280.667.954 | 277.976.011 |
| L1.15.LAIN | Pendapatan (beban) lain-lain | 18.000.000 | -3.100.000 | 27.500.000 |
| L1.15.EBIT | Laba usaha | 1.647.397.695 | 858.044.215 | 1.883.822.397 |
| L1.15.PENY_TOTAL | Penyusutan | 599.666.667 | 612.450.403 | 625.117.070 |
| L1.15.EBITDA | Laba usaha sebelum penyusutan (EBITDA) | 2.247.064.361 | 1.470.494.618 | 2.508.939.466 |
| L1.15.KEUANGAN | Beban keuangan bersih | 123.166.667 | 146.819.502 | 145.018.812 |
| L1.15.LSP | Laba sebelum pajak | 1.524.231.028 | 711.224.714 | 1.738.803.585 |
| L1.15.LABA_BERSIH | Laba bersih | 1.198.000.202 | 550.655.277 | 1.351.166.796 |
| L1.15.LABA_KOMPREHENSIF | Laba komprehensif | 1.198.000.202 | 550.655.277 | 1.336.166.796 |
| L1.15.KAS | Kas dan setara kas | 1.500.000.000 | 2.974.443.272 | 1.500.000.000 |
| L1.15.MK_ASET | Aset modal kerja | 12.205.685.122 | 11.147.580.509 | 13.251.396.789 |
| L1.15.MK_LIAB | Liabilitas modal kerja | 4.474.876.697 | 4.352.893.169 | 3.984.692.561 |
| L1.15.TOTAL_ASET | Jumlah aset | 71.994.018.455 | 72.217.621.213 | 73.837.877.152 |
| L1.15.TOTAL_LIAB | Jumlah liabilitas | 22.115.160.190 | 21.788.107.671 | 23.572.196.814 |
| L1.15.EKUITAS | Ekuitas | 49.878.858.266 | 50.429.513.542 | 50.265.680.339 |
| L1.15.AK_OPERASI | Arus kas operasi | 79.716.507 | 2.069.726.765 | -516.733.022 |
| L1.15.AK_INVESTASI | Arus kas investasi | -3.920.000.000 | 370.000.000 | -1.610.000.000 |
| L1.15.AK_PENDANAAN_DASAR | Arus kas pendanaan sebelum rekening koran | 2.850.000.000 | -175.000.000 | -1.692.647.855 |
| L1.15.AK_PENDANAAN | Arus kas pendanaan | 2.840.283.493 | -965.283.493 | 652.289.751 |
| L1.15.ARUS_KAS_BERSIH | Arus kas bersih | -1.000.000.000 | 1.474.443.272 | -1.474.443.272 |

## 7. Pemeriksaan identitas (semua harus nol)

| Identitas | Januari | Februari | Maret |
|---|---|---|---|
| aset - liabilitas - ekuitas | 0 | 0 | 0 |
| kas tidak langsung - kas langsung | 0 | 0 | 0 |
| kas awal + arus kas bersih - kas akhir | 0 | 0 | 0 |
| mutasi saldo PPN | 0 | 0 | 0 |
| mutasi utang PPh | 0 | 0 | 0 |
| mutasi unit armada truk engkel | 0 | 0 | 0 |
| mutasi nilai buku unit baru truk engkel | 0 | 0 | 0 |
| mutasi unit kelolaan truk engkel | 0 | 0 | 0 |
| mutasi perawatan besar truk engkel | 0 | 0 | 0 |
| laba lepas = hasil - nilai buku truk engkel | 0 | 0 | 0 |
| mutasi harga perolehan pembelian truk engkel | 0 | 0 | 0 |
| mutasi unit armada truk tronton | 0 | 0 | 0 |
| mutasi nilai buku unit baru truk tronton | 0 | 0 | 0 |
| mutasi unit kelolaan truk tronton | 0 | 0 | 0 |
| mutasi perawatan besar truk tronton | 0 | 0 | 0 |
| laba lepas = hasil - nilai buku truk tronton | 0 | 0 | 0 |
| mutasi harga perolehan pembelian truk tronton | 0 | 0 | 0 |
| mutasi unit armada trailer kontainer | 0 | 0 | 0 |
| mutasi nilai buku unit baru trailer kontainer | 0 | 0 | 0 |
| mutasi unit kelolaan trailer kontainer | 0 | 0 | 0 |
| mutasi perawatan besar trailer kontainer | 0 | 0 | 0 |
| laba lepas = hasil - nilai buku trailer kontainer | 0 | 0 | 0 |
| mutasi harga perolehan pembelian trailer kontainer | 0 | 0 | 0 |
| mutasi unit armada truk tangki | 0 | 0 | 0 |
| mutasi nilai buku unit baru truk tangki | 0 | 0 | 0 |
| mutasi unit kelolaan truk tangki | 0 | 0 | 0 |
| mutasi perawatan besar truk tangki | 0 | 0 | 0 |
| laba lepas = hasil - nilai buku truk tangki | 0 | 0 | 0 |
| mutasi harga perolehan pembelian truk tangki | 0 | 0 | 0 |
| mutasi stok solar | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata solar | 0 | 0 | 0 |
| target stok tercapai solar | 0 | 0 | 0 |
| nilai dipakai = beban per kelas solar | 0 | 0 | 0 |
| mutasi stok ban | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata ban | 0 | 0 | 0 |
| target stok tercapai ban | 0 | 0 | 0 |
| nilai dipakai = beban per kelas ban | 0 | 0 | 0 |
| mutasi stok pelumas | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata pelumas | 0 | 0 | 0 |
| target stok tercapai pelumas | 0 | 0 | 0 |
| nilai dipakai = beban per kelas pelumas | 0 | 0 | 0 |
| pool dasar - (alokasi + menganggur) | 0 | 0 | 0 |
| bagian bertarif - overhead mengikuti kegiatan | 0 | 0 | 0 |
| kontrol K-37: overhead kelas + menganggur - (pool + bertarif) | 0 | 0 | 0 |
| SDM langsung - upah awak kelas | 0 | 0 | 0 |
| volume = sendiri + pihak ketiga | 0 | 0 | 0 |

138 butir, semua nol dalam pecahan penuh. Selain itu, di `tulis.py`: `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`; jumlah semua baris `AKUN:` (tanpa `IDLE`) + saldo laba pembuka − dividen kumulatif = nol tiap bulan; `AKUN:UTANG_PPN` + `AKUN:PPN_MASUK` = −saldo PPN; `AKUN:UTANG_PPH` + `AKUN:PPH25` = −utang PPh.

## 8. Yang tidak dibuktikan berkas ini

Berkas ini dibangkitkan dari hitungan yang sama dengan `kunci.csv`, jadi ia memperlihatkan aritmetikanya, bukan hitungan kedua. Pemeriksaan yang berdiri sendiri adalah kas metode langsung dan neraca saldo dari baris `AKUN:`. Tafsiran kebijakan ada di `CATATAN-PENYUSUN.md`.
