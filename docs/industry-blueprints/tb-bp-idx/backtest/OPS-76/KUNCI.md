# KUNCI OPS-76: operator telekomunikasi terpadu rekaan (REKAAN)

Disusun buta dari `KONTRAK.md`, `KEBIJAKAN.md` OPS-76 (bagian A sampai P), `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, masukan yang sudah ditetapkan di `masukan/` (tidak diubah), serta pola hitung lapis umum OPS-40 yang sudah teruji. Tidak ada registry, rumus, skrip mesin, isi `paket/` atau `tertutup/`, atau keluaran mesin yang dibaca. Semua angka rekaan.

Angka rupiah ditampilkan 2 desimal (ribuan titik, desimal koma). Hitungan memakai pecahan penuh (K-01); hanya `kunci.csv` dibulatkan ke rupiah dan `kunci_rinci.csv` ke 6 desimal. Skrip: `/home/claude/skenario_ops76/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Tafsiran atas kalimat yang ambigu ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Sebuah operator telekomunikasi rekaan menjalankan dua usaha dalam satu entitas. **Engine grosir dan menara (E5)** menyewakan 400 jalur sewa kapasitas ke pelanggan grosir dan korporasi (tarif Rp9 jt per unit-bulan, minimum kontrak 280 unit-bulan) dan slot di 600 situs menara (3 slot per situs, Rp11 jt per slot-bulan dengan potongan penyewa jangkar 4%, klaim gangguan 0,3%, selisih sewa garis lurus Rp350 rb per slot, pungutan pihak ketiga 1%). E5 juga memegang hak penggunaan frekuensi (saldo Rp24 M, sisa masa 120 bulan, kewajiban baru Rp2,4 M di Januari dibayar Maret) dan menyetor pungutan regulator 1,75% atas pendapatan grosir. Tiga puluh persen jalur sewa grosir dipakai sendiri oleh jaringan ritel sebagai backhaul (penjualan internal).

**Engine pelanggan (E10)** melayani paket seluler prabayar lewat distributor (180.000 pelanggan, pulsa kedaluwarsa 2% per bulan), paket seluler pascabayar (25.000 pelanggan, handset bundel untuk 30% pelanggan baru), paket fixed broadband (30.000 pelanggan, seperempat dibayar di muka, modem: 20% dijual lewat bundel, 80% dipasang dan tetap milik operator), dan 14 mitra interkoneksi dengan tarif menit masuk berjenjang. Biaya per pemakaian: interkoneksi menit keluar, hak frekuensi per lebar pita, sewa situs pihak lain, dan listrik situs.

Horizon Januari sampai Maret 2027, semua bulan BP. Februari: pesanan jalur sewa turun ke 250 di bawah minimum 280 (ditagih minimum), okupansi total E5 jatuh di bawah normal 61% sehingga ada beban kapasitas menganggur E5, kredit SLA fixed broadband, insentif penyewa menara Rp240 jt (24 bulan), uang jaminan dipotong, pesangon, provisi umum dan provisi kontrak merugi. Maret: situs menara bertambah 10 tetapi 30 slot tidak dapat dijual, kapasitas akses tetap dinaikkan sehingga segmen penentu E10 berganti ke akses seluler dan utilisasinya di bawah normal 72% (beban menganggur E10), THR dibayar, perangkat radio baru siap pakai, kendaraan dijual, dividen Rp8 M. Upah naik 4% mulai Februari; inflasi 0,4%, 0,3%, 0,5%. Lahan situs disewa mulai Februari (PSAK 116). Semua input skenario (L1.17) kosong.

## 2. Angka masukan dalam bahasa biasa

### Kalender dan indeks (K-05, K-07)
| Bulan | Hari kalender | Hari libur | Inflasi | Indeks inflasi | Kenaikan upah | Indeks upah | Kurs |
|---|---|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 0,4% | 1,004 | 0% | 1 | 16.200 |
| 2027-02 | 28 | 5 | 0,3% | 1,007012 | 4% | 1,04 | 16.200 |
| 2027-03 | 31 | 5 | 0,5% | 1,01204706 | 0% | 1,04 | 16.200 |

### E5: kapasitas, permintaan, tarif
| Butir | Jan / Feb / Mar |
|---|---|
| Kapasitas jalur sewa terpasang | 400 / 400 / 400 |
| Situs menara × slot per situs | 600 × 3 / 600 × 3 / 610 × 3 |
| Slot tidak dapat dijual | 0 / 0 / 30 |
| Hari tidak buka jalur sewa (hanya mengubah hari jual) | 0 / 1 / 0 |
| Kapasitas jalur dipesan | 330 / 250 / 345 |
| Penyewa per situs | 1,75 / 1,75 / 1,76 |
| Minimum ditagih jalur × grosir | 280 unit-bulan |
| Tarif jalur / slot per unit-bulan | Rp9.000.000 / Rp11.000.000 |
| Potongan / klaim / selisih sewa GL / pungutan (slot × menara) | 4% / 0,3% / Rp350.000 per slot ditagih / 1% dari (kotor − potongan) |
| Penerimaan di muka grosir (masa 36 bulan) | 1.800.000.000 / 0 / 900.000.000 |
| Uang jaminan menara diterima / dikembalikan / dipotong | Rp300 jt Jan / Rp100 jt Mar / Rp20 jt Feb |
| Hari layanan belum bernota grosir / menara | 5 / 10 |
| Insentif penyewa menara (masa 24 bulan) | Rp240 jt Feb |
| Perolehan properti investasi | 0 / 1.500.000.000 / 2.000.000.000 |
| Beban penjualan khusus grosir / menara | 40.000.000 / 30.000.000 / 35.000.000 / 30.000.000 / 45.000.000 / 30.000.000 |
| Jam orang / jam alat per unit-bulan (jalur; slot) | 1,5 / 0,5 ; 0,8 / 0,3 |
| Suku cadang per unit-bulan (jalur; slot); harga Rp + USD | 0,05 ; 0,1 ; Rp1.200.000 + USD 40/40/42; hari stok 60 |
| Energi per unit-bulan: listrik (jalur 120, slot 450) × Rp1.450; genset slot 15 × Rp6.800 | diindeks inflasi |
| Upah borongan slot menara | Rp150.000 per slot terjual × indeks upah |
| Okupansi normal; porsi biaya bersama E5 / E10 | 61%; 35% / 65% |
| Porsi penjualan internal kanal grosir | 30% |
| Hak frekuensi: saldo awal, sisa masa, kewajiban baru, bayar, akresi | Rp24 M; 120/119/118; Rp2,4 M Jan; Rp2,4 M Mar; 8% setahun |
| Pungutan regulator grosir | 1,75% × pendapatan neto E5 semua kanal |

### E10: paket
| Paket | Pelanggan awal | Baru Jan/Feb/Mar | Berhenti | Harga paket | Pemakaian / jenjang | Diskon | Porsi prabayar | Umur pelanggan |
|---|---|---|---|---|---|---|---|---|
| paket seluler prabayar | 180.000 | 14.000 / 12.000 / 15.000 | 6% | 38.000 / 38.000 / 39.000 | 12 GB; kuota 10; Rp4.000/GB di atas kuota | 8% (marjin distributor) | 1 | 16 |
| paket seluler pascabayar | 25.000 | 900 / 800 / 1.000 | 1,5% | 145.000 | 25 GB; kuota 20; Rp3.000/GB | 3% | kosong | 40 |
| paket fixed broadband | 30.000 | 1.200 / 1.000 / 1.400 | 1,8% / 2% / 1,8% | 330.000 | - | 5% / 5% / 7% | 0,25 | 48 |
| mitra interkoneksi dan roaming | 14 | - | - | 15.000.000 (port) | 400rb/370rb/410rb menit; Rp110 s.d. 300rb, Rp90 di atasnya | - | kosong | 60 |

Pelanggan baru ditagih setengah bulan. Handset bundel: 0,3 per pelanggan baru pascabayar, ditagih Rp1,5 jt, SSP Rp4 jt, SSP layanan dan imbalan komitmen Rp3,48 jt. Modem: 1 per pelanggan baru broadband, 20% dijual (ditagih Rp200 rb, SSP Rp600 rb, SSP layanan dan imbalan komitmen Rp3,96 jt), 80% dipasang (Rp520 rb per unit, sisa umur 48 bulan). Aktivasi Rp50 rb (pascabayar) dan Rp250 rb (broadband). Komisi per pelanggan baru Rp5 rb / Rp250 rb / Rp300 rb; komisi perpanjangan pascabayar 3% × Rp50 rb. Hari prabayar 25 (prabayar) dan 30 (broadband); hari belum ditagih 12 / 10 / 30 (pascabayar, broadband, mitra). Pungutan regulator 1,75% dari pendapatan kotor, disetor 30 hari. Biaya pemakaian: menit keluar 20 / 45 per pelanggan seluler dan 350.000 per mitra × Rp150; lebar pita 60 × porsi 60%/15% × Rp25 jt; 400 situs disewa × porsi 60%/20%/20% × Rp8 jt; kWh 1,5 jt / 1,38 jt / 1,52 jt × porsi situs × Rp1.450. Tiket dukungan 0,01 × Rp15 rb, 0,05 × Rp30 rb, 0,12 × Rp60 rb (diindeks). Biaya pasokan = volume distribusi 99 / 84 / 103,5 × Rp9 jt.

### Lapis umum
Jumlah orang: LANGSUNG 180, TIDAK_LANGSUNG 60, STAF_PABRIK 40, JUAL 70, UMUM 60; gaji pokok + tunjangan Rp11 jt / 8,5 jt / 19 jt / 15 jt / 20 jt; lembur 10% dan 5%; THR Maret, bonus Desember (UMUM 2×). BPJS: Kes 4% (batas Rp12 jt), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas Rp10 jt). Sepuluh pos beban umum dasar (sewa kantor 70 jt, listrik dan air 25 jt, profesional 180 jt, ATK 10 jt, TI 90 jt, telepon 20 jt, perjalanan 45 jt, izin 50 jt, asuransi 20 jt, bank 12 jt). Promosi dasar 1,5 M / 1,2 M / 1,7 M. Alokasi biaya bersama 400 jt × 25%. Imbalan kerja 70 jt per bulan; pesangon 90 jt Feb; pengukuran kembali 30 jt Mar. Kredit investasi Rp80 M (9,5%, angsuran 1,2 M); rekening koran plafon 25 M (11%), kas minimum 8 M. PPN 11%, porsi PPN masukan 90%, PPh 22%, PPh 25 Rp1,8 M per bulan, PPh 29 Rp1,5 M Maret. Lima aset register, sewa lahan situs Rp120 jt per bulan 60 bulan (diskonto 12%), biaya dibayar di muka Rp960 jt Januari (12 bulan).

## 3. Langkah hitung per bulan
### Januari 2027 (31 hari)

**E5 kapasitas dan volume (K-20..K-23a).**
- Kapasitas jalur = 400 × 31 × (1 ÷ 31) = 400; slot = (1.800 − 0) = 1.800.
- Terjual jalur = 330; slot = 600 × 1,75 = 1050. Ditagih jalur = max(330; 280) = 330.
- Okupansi total = 1380 ÷ 2200 = 0,62727273; faktor serap = min(1; okupansi ÷ 0,61) = 1.
- Jam orang = 495 + 840 = 1335; jam alat = 165 + 315 = 480.

**E5 pendapatan dan saldo (K-10..K-19a, K-25..K-25b, K-242).**
| Pos | Hitung | Nilai |
|---|---|---|
| Kotor jalur × grosir | 330 × 9.000.000 | 2.970.000.000,00 |
| Kotor slot × menara | 1050 × 11.000.000 | 11.550.000.000,00 |
| Potongan slot | 11.550.000.000,00 × 4% | 462.000.000,00 |
| Klaim slot | (11.550.000.000,00 − 462.000.000,00) × 0,3% | 33.264.000,00 |
| Neto slot (PDPT_NETO) | kotor − potongan − klaim | 11.054.736.000,00 |
| Amortisasi insentif menara | Rp240 jt ÷ 24 sejak Februari | 0,00 |
| Neto kanal grosir / menara (K-16) | 2.970.000.000,00 ; 11.054.736.000,00 − 0,00 | 2.970.000.000,00 / 11.054.736.000,00 |
| Selisih sewa garis lurus menara | 1050 × 350.000 | 367.500.000,00 |
| Aset sewa GL menara | 1.200.000.000,00 + 367.500.000,00 | 1.567.500.000,00 |
| Insentif ditangguhkan | 600.000.000,00 + 0,00 − 0,00 | 600.000.000,00 |
| Pungutan pihak ketiga (saldo) | (11.550.000.000,00 − 462.000.000,00) × 1%; setoran = saldo lalu | 110.880.000,00 |
| Di muka diperhitungkan grosir | jumlah penerimaan sejak Jan ÷ 36 (termasuk bulan terima) | 50.000.000,00 |
| Saldo di muka grosir | 5.400.000.000,00 + 1.800.000.000,00 − 50.000.000,00 | 7.150.000.000,00 |
| Uang jaminan menara | 2.000.000.000,00 + 300.000.000,00 − 0,00 − 0,00 | 2.300.000.000,00 |
| Aset kontrak grosir / menara | 2.970.000.000,00 × 5 ÷ 31 ; 11.054.736.000,00 × 10 ÷ 31 | 479.032.258,06 / 3.566.043.870,97 |
| Properti investasi | 42.000.000.000,00 + 0,00 | 42.000.000.000,00 |
| Amortisasi hak frekuensi | (24.000.000.000,00 + 2.400.000.000,00) ÷ 120 | 220.000.000,00 |
| Saldo hak | awal + tambah − amortisasi | 26.180.000.000,00 |
| Akresi; liabilitas konsesi | 0,00 × 8% ÷ 12; awal + 2.400.000.000,00 + akresi − 0,00 | 0,00; 2.400.000.000,00 |
| Pungutan regulator grosir (bagi hasil) | 14.024.736.000,00 × 1 × 1,75% | 245.432.880,00 |
| Penjualan internal | 2.970.000.000,00 × 30% | 891.000.000,00 |
| Dasar tagihan grosir (K-90) | (2.970.000.000,00 − 50.000.000,00) × 70% | 2.044.000.000,00 |
| Dasar tagihan menara | 11.054.736.000,00 − 367.500.000,00 | 10.687.236.000,00 |
| Dasar PPN grosir (K-80) | (2.970.000.000,00 − 50.000.000,00 + 1.800.000.000,00) × 70% | 3.304.000.000,00 |

**E5 suku cadang (K-24..K-27).**
Pemakaian = 330 × 0,05 + 1050 × 0,1 = 121,5; target = 117,5 × 60 ÷ 31 = 227,419355; beli = max(0; 121,5 + 227,419355 − 250) = 98,919355 × 1.848.000,00 = 182.802.967,74; harga rata-rata = (462.500.000,00 + 182.802.967,74) ÷ (250 + 98,919355) = 1.849.432,9959; saldo akhir 227,419355 satuan, 420.596.858,74.

**SDM (K-51..K-58).**
| Kelompok | Dasar upah | Gaji | Borongan | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 11.000.000,00 | 2.178.000.000,00 | 157.500.000,00 | 165.000.000,00 | 165.000.000,00 | 205.092.000,00 | 2.870.592.000,00 | 301.354.838,71 | 79.390.451,61 | 1.650.000.000,00 |
| TIDAK_LANGSUNG | 8.500.000,00 | 535.500.000,00 | 0,00 | 42.500.000,00 | 42.500.000,00 | 53.754.000,00 | 674.254.000,00 | 69.096.774,19 | 20.808.000,00 | 425.000.000,00 |
| STAF_PABRIK | 19.000.000,00 | 760.000.000,00 | 0,00 | 63.333.333,33 | 63.333.333,33 | 61.704.000,00 | 948.370.666,67 | 98.064.516,13 | 23.885.419,35 | 633.333.333,33 |
| JUAL | 15.000.000,00 | 1.050.000.000,00 | 0,00 | 87.500.000,00 | 87.500.000,00 | 95.270.000,00 | 1.320.270.000,00 | 135.483.870,97 | 36.878.709,68 | 875.000.000,00 |
| UMUM | 20.000.000,00 | 1.200.000.000,00 | 0,00 | 100.000.000,00 | 200.000.000,00 | 95.280.000,00 | 1.595.280.000,00 | 154.838.709,68 | 36.882.580,65 | 1.000.000.000,00 |

Borongan = 1050 × 150.000 × 1. THR diakru.

**E5 pool, upah langsung, beban pokok (K-28..K-37).**
| Pool | Nilai pool (dasar) | Bagian ikut kegiatan | Variabel | Tetap | Tetap diserap |
|---|---|---|---|---|---|
| upah tidak langsung situs | 235.988.900,00 | 0,00 | 23.598.890,00 | 212.390.010,00 | 212.390.010,00 |
| gaji staf situs | 331.929.733,33 | 0,00 | 0,00 | 331.929.733,33 | 331.929.733,33 |
| penyusutan menara dan serat | 533.750.000,00 | 0,00 | 0,00 | 533.750.000,00 | 533.750.000,00 |
| listrik situs | 150.600.000,00 | 28.915.200,00 | 45.180.000,00 | 105.420.000,00 | 105.420.000,00 |
| air situs | 10.040.000,00 | 2.771.040,00 | 4.016.000,00 | 6.024.000,00 | 6.024.000,00 |
| pemeliharaan alat situs | 251.000.000,00 | 43.372.800,00 | 75.300.000,00 | 175.700.000,00 | 175.700.000,00 |
| pemeliharaan bangunan situs | 180.720.000,00 | 0,00 | 0,00 | 180.720.000,00 | 180.720.000,00 |
| kebersihan dan keamanan situs | 120.480.000,00 | 0,00 | 0,00 | 120.480.000,00 | 120.480.000,00 |
| mutu dan keselamatan situs | 60.240.000,00 | 0,00 | 0,00 | 60.240.000,00 | 60.240.000,00 |
| asuransi situs | 80.320.000,00 | 0,00 | 0,00 | 80.320.000,00 | 80.320.000,00 |

| Tipe | Bahan | Upah langsung | Energi langsung | Overhead | Beban pokok tipe |
|---|---|---|---|---|---|
| jalur sewa dan hak guna | 30.515.644,43 | 372.531.883,15 | 57.649.680,00 | 610.698.487,27 | 1.071.395.694,84 |
| slot menara dan serat | 194.190.464,57 | 632.175.316,85 | 795.393.900,00 | 1.419.429.186,07 | 3.041.188.867,49 |

Upah langsung = SDM LANGSUNG 2.870.592.000,00 × 35% × porsi jam orang. Beban menganggur E5 = 0,00. Beban pokok E5 = 4.112.584.562,33 + 0,00 + 220.000.000,00 + 245.432.880,00 = **4.578.017.442,33**.

**E10 pelanggan, pendapatan, saldo kontrak (K-211..K-224).**
| Paket | Awal | Berhenti | Baru | Akhir | Ditagih | Paket tetap | Pemakaian | Diskon | Kredit SLA | Realisasi bundel | Perangkat | Aktivasi | Kedaluwarsa | Neto |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| paket seluler prabayar | 180000 | 10800 | 14000 | 183200 | 176200 | 6.695.600.000,00 | 1.409.600.000,00 | 648.416.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 128.000.000,00 | 7.584.784.000,00 |
| paket seluler pascabayar | 25000 | 375 | 900 | 25525 | 25075 | 3.635.875.000,00 | 376.125.000,00 | 120.360.000,00 | 0,00 | 40.000.000,00 | 719.037.433,16 | 2.000.000,00 | 0,00 | 4.572.677.433,16 |
| paket fixed broadband | 30000 | 540 | 1200 | 30660 | 30060 | 9.919.800.000,00 | 0,00 | 495.990.000,00 | 0,00 | 4.166.666,67 | 131.368.421,05 | 10.416.666,67 | 0,00 | 9.561.428.421,05 |
| mitra interkoneksi dan roaming | 14 | 0 | 0 | 14 | 14 | 210.000.000,00 | 588.000.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 798.000.000,00 |

| Paket | Berulang | Diakui dari prabayar | Target prabayar | Kas prabayar | Saldo prabayar | Belum ditagih | Aset bundel | Aktivasi ditangguhkan | Tagihan terbit | Aset komisi | Pungutan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| paket seluler prabayar | 7.456.784.000,00 | 7.456.784.000,00 | 6.013.535.483,87 | 7.198.319.483,87 | 6.013.535.483,87 | 0,00 | 0,00 | 0,00 | 0,00 | 538.750.000,00 | 144.081.000,00 |
| paket seluler pascabayar | 3.851.640.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 1.490.957.419,35 | 1.874.037.433,16 | 123.000.000,00 | 4.250.682.580,65 | 4.612.500.000,00 | 82.828.155,08 |
| paket fixed broadband | 9.419.643.333,33 | 2.354.910.833,33 | 2.278.945.967,74 | 2.233.856.801,08 | 2.278.945.967,74 | 2.278.945.967,74 | 279.201.754,39 | 789.583.333,33 | 7.537.953.198,92 | 5.255.833.333,33 | 176.077.739,04 |
| mitra interkoneksi dan roaming | 798.000.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 772.258.064,52 | 0,00 | 0,00 | 875.741.935,48 | 0,00 | 13.965.000,00 |

Tagihan terbit = neto − diakui prabayar − kedaluwarsa − kenaikan belum ditagih + kenaikan aktivasi − kenaikan aset bundel (K-222, butir daftar). Harga perangkat hasil alokasi: handset (1.500.000 + 3.480.000) × 4.000.000 ÷ 7.480.000 = 2.663.101,60; modem (200.000 + 3.960.000) × 600.000 ÷ 4.560.000 = 547.368,42. Utang pungutan = 416.951.894,12 × 30 ÷ 31 = 403.501.833,01.

**E10 perangkat (K-228).**
| Jenis | Dijual | Dipasang | Target stok | Beli unit | Harga beli | Harga rata-rata | Beban pokok | Stok akhir | Pengadaan dipasang | Penyusutan | Nilai buku |
|---|---|---|---|---|---|---|---|---|---|---|---|
| perangkat genggam bundel | 270 | 0 | 232,258065 | 0 | 3.452.000,00 | 3.450.000,0000 | 931.500.000,00 | 330 | 0,00 | 0,00 | 0,00 |
| modem dan router pelanggan | 240 | 960 | 290,322581 | 0 | 425.000,00 | 425.000,0000 | 102.000.000,00 | 1760 | 499.200.000,00 | 291.666.666,67 | 14.207.533.333,33 |

**E10 biaya, pool, beban pokok (K-229..K-237).**
| Paket | Menit keluar | Frekuensi | Sewa situs | Listrik | Dukungan | Overhead | Pungutan | Garansi | Beban pokok langsung |
|---|---|---|---|---|---|---|---|---|---|
| paket seluler prabayar | 528.600.000,00 | 900.000.000,00 | 1.920.000.000,00 | 1.305.000.000,00 | 26.535.720,00 | 3.275.677.851,37 | 144.081.000,00 | 0,00 | 8.099.894.571,37 |
| paket seluler pascabayar | 169.256.250,00 | 225.000.000,00 | 640.000.000,00 | 435.000.000,00 | 37.762.950,00 | 1.108.219.808,71 | 82.828.155,08 | 7.190.374,33 | 2.705.257.538,12 |
| paket fixed broadband | 0,00 | 0,00 | 640.000.000,00 | 435.000.000,00 | 217.297.728,00 | 1.972.916.166,30 | 176.077.739,04 | 0,00 | 3.441.291.633,34 |
| mitra interkoneksi dan roaming | 735.000.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 120.597.402,95 | 13.965.000,00 | 0,00 | 869.562.402,95 |

| Pool | Nilai pool (dasar) | Bagian ikut kegiatan | Variabel | Tetap | Tetap diserap |
|---|---|---|---|---|---|
| biaya SDM operasi jaringan | 1.865.884.800,00 | 0,00 | 0,00 | 1.865.884.800,00 | 1.865.884.800,00 |
| upah tidak langsung jaringan | 438.265.100,00 | 0,00 | 43.826.510,00 | 394.438.590,00 | 394.438.590,00 |
| gaji staf jaringan | 616.440.933,33 | 0,00 | 0,00 | 616.440.933,33 | 616.440.933,33 |
| penyusutan fasilitas jaringan | 991.250.000,00 | 0,00 | 0,00 | 991.250.000,00 | 991.250.000,00 |
| pusat data dan kolokasi | 652.600.000,00 | 485.936.000,00 | 261.040.000,00 | 391.560.000,00 | 391.560.000,00 |
| keamanan jaringan | 200.800.000,00 | 0,00 | 0,00 | 200.800.000,00 | 200.800.000,00 |
| pemeliharaan jaringan dan platform | 903.600.000,00 | 232.274.396,00 | 271.080.000,00 | 632.520.000,00 | 632.520.000,00 |
| asuransi jaringan | 90.360.000,00 | 0,00 | 0,00 | 90.360.000,00 | 90.360.000,00 |

Utilisasi: seluler 108160 ÷ 160.000 = 0,676; tetap 75150 ÷ 100.000 = 0,7515; faktor serap = min(1; 0,7515 ÷ 0,72) = 1. Pool 1 = SDM LANGSUNG × 65% = 1.865.884.800,00 (tanpa fase). Amortisasi PL = 4.800.000.000,00 ÷ 36 = 133.333.333,33. Garansi: saldo 60.000.000,00 + 7.190.374,33 − 12.000.000,00 = 55.190.374,33. Provisi rugi kontrak 0,00.
Beban pokok E10 = 15.116.006.145,78 + perangkat 1.033.500.000,00 + pasokan 891.000.000,00 + amortisasi PL 133.333.333,33 + penyusutan perangkat 291.666.666,67 + menganggur 0,00 + provisi rugi 0,00 = **17.465.506.145,78**.

**Laba rugi (K-100..K-101, K-242).**
| Pos | Hitung | Nilai |
|---|---|---|
| Pendapatan bersih | E5 14.024.736.000,00 + E10 22.516.889.854,21 − internal 891.000.000,00 | 35.650.625.854,21 |
| Beban pokok | 4.578.017.442,33 + 17.465.506.145,78 − 891.000.000,00 | 21.152.523.588,11 |
| Beban penjualan | promosi 1.506.000.000,00 + SDM JUAL 1.320.270.000,00 + peny JUAL 16.666.666,67 + CKPN 5.285.653,02 + khusus E5 70.000.000,00 + komisi E10 247.916.666,67 + perpanjangan 37.500.000,00 | 3.203.638.986,35 |
| Beban umum | GA 524.088.000,00 + SDM UMUM 1.595.280.000,00 + peny 25.000.000,00 + imbalan 70.000.000,00 + prepaid 100.000.000,00 + bersama 100.000.000,00 | 2.414.368.000,00 |
| Lain-lain | laba lepas 0,00 + input 0,00 + jaminan dipotong 0,00 − provisi 0,00 | 0,00 |
| Laba usaha | pendapatan − pokok − jual − umum + lain | 8.880.095.279,74 |
| Penyusutan total | register 1.566.666.666,67 + ROU 0,00 + hak 220.000.000,00 + PL 133.333.333,33 + perangkat 291.666.666,67 | 2.211.666.666,67 |
| Beban keuangan | bunga KI 633.333.333,33 + RK 0,00 + sewa 0,00 + akresi 0,00 − 25.000.000,00 | 608.333.333,33 |
| Laba sebelum pajak |  | 8.271.761.946,41 |
| PPh tahun berjalan | max(0; 8.331.761.946,41) × 22% | 1.832.987.628,21 |
| Beban pajak kini | YTD − YTD bulan lalu | 1.832.987.628,21 |
| Pajak tangguhan | 630.000.000,00 − 650.000.000,00 | -20.000.000,00 |
| Laba bersih |  | 6.458.774.318,20 |
| OCI | −0,00 | 0,00 |

**Pajak dan modal kerja (K-80..K-96).**
| Pos | Hitung | Nilai |
|---|---|---|
| PPN keluaran | jumlah dasar PPN kanal 36.087.790.000,00 × 11% | 3.969.656.900,00 |
| Dasar non-bahan | GA 524.088.000,00 + overhead tunai 12.561.525.664,00 + promosi + khusus E5 + perpanjangan | 14.699.113.664,00 |
| PPN masukan | (beli bersih 182.802.967,74 + 14.699.113.664,00 + capex 3.000.000.000,00 + engine 499.200.000,00) × 11% × 90% | 1.819.730.546,54 |
| Saldo PPN | 2.200.000.000,00 + 3.969.656.900,00 − 1.819.730.546,54 − setor 2.200.000.000,00 | 2.149.926.353,46 |
| Utang PPh | 1.500.000.000,00 + 1.832.987.628,21 − 1.800.000.000,00 − 0,00 | 1.532.987.628,21 |
| Piutang (6 kanal) | dasar tagihan × 1,11 × DSO ÷ hari | 0,00 / 4.566.055.804,37 / 6.747.683.911,94 / 1.881.432.674,30 / 3.293.477.419,35 / 17.220.239.941,94 |
| Cadangan kerugian | piutang × persen | 409.785.653,02 |
| Utang usaha bahan | 182.802.967,74 × 1,099 × 30 ÷ 31 | 194.419.801,50 |
| Utang lain-lain | 14.699.113.664,00 × 1,099 × 30 ÷ 31 | 15.633.218.629,10 |
| Akrual | (524.088.000,00 + 12.561.525.664,00) × 6 ÷ 31 | 2.532.699.418,84 |
| Aset modal kerja | piutang neto + persediaan 2.307.096.858,74 + aset operasi E5 6.212.576.129,03 + E10 17.102.483.972,49 + prepaid 1.100.000.000,00 | 60.021.261.059,14 |
| Liabilitas modal kerja | ... + liabilitas operasi E5 12.206.312.880,00 + E10 9.663.756.992,29 | 56.981.672.241,03 |

**Arus kas dan neraca (K-102, K-103).**
| Pos | Hitung | Nilai |
|---|---|---|
| Arus kas operasi | 6.458.774.318,20 + 2.211.666.666,67 + -20.000.000,00 − 0,00 − (60.021.261.059,14 − 58.368.000.000,00) + (56.981.672.241,03 − 51.808.870.967,00) − 0,00 | 12.169.981.199,75 |
| Arus kas investasi | 0,00 − capex 3.000.000.000,00 − properti 0,00 − hak 2.400.000.000,00 − perangkat dipasang 499.200.000,00 | -5.899.200.000,00 |
| Pendanaan sebelum RK | − angsuran 1.200.000.000,00 − pokok sewa 0,00 − dividen 0,00 | -1.200.000.000,00 |
| Rekening koran | kas sebelum RK 25.070.781.199,75 lawan minimum 8 M; saldo RK lalu 0,00 | 0,00 |
| Kas akhir | 20.000.000.000,00 + 12.169.981.199,75 + -5.899.200.000,00 + -1.200.000.000,00 | 25.070.781.199,75 |
| Jumlah aset | kas + MK aset + register 122.933.333.333,33 + AdP 3.000.000.000,00 + ROU 0,00 + engine 87.054.200.000,00 + pajak tangguhan 650.000.000,00 | 298.729.575.592,23 |
| Jumlah liabilitas | MK liab + pinjaman 78.800.000.000,00 + sewa 0,00 | 135.781.672.241,03 |
| Ekuitas | modal 150.000.000.000,00 + saldo laba 12.947.903.351,20 + OCI 0,00 | 162.947.903.351,20 |
| Cek | aset − liabilitas − ekuitas | 0,00 |

### Februari 2027 (28 hari)

**E5 kapasitas dan volume (K-20..K-23a).**
- Kapasitas jalur = 400 × 27 × (1 ÷ 27) = 400; slot = (1.800 − 0) = 1.800.
- Terjual jalur = 250; slot = 600 × 1,75 = 1050. Ditagih jalur = max(250; 280) = 280.
- Okupansi total = 1300 ÷ 2200 = 0,59090909; faktor serap = min(1; okupansi ÷ 0,61) = 0,96870343.
- Jam orang = 375 + 840 = 1215; jam alat = 125 + 315 = 440.

**E5 pendapatan dan saldo (K-10..K-19a, K-25..K-25b, K-242).**
| Pos | Hitung | Nilai |
|---|---|---|
| Kotor jalur × grosir | 280 × 9.000.000 | 2.520.000.000,00 |
| Kotor slot × menara | 1050 × 11.000.000 | 11.550.000.000,00 |
| Potongan slot | 11.550.000.000,00 × 4% | 462.000.000,00 |
| Klaim slot | (11.550.000.000,00 − 462.000.000,00) × 0,3% | 33.264.000,00 |
| Neto slot (PDPT_NETO) | kotor − potongan − klaim | 11.054.736.000,00 |
| Amortisasi insentif menara | Rp240 jt ÷ 24 sejak Februari | 10.000.000,00 |
| Neto kanal grosir / menara (K-16) | 2.520.000.000,00 ; 11.054.736.000,00 − 10.000.000,00 | 2.520.000.000,00 / 11.044.736.000,00 |
| Selisih sewa garis lurus menara | 1050 × 350.000 | 367.500.000,00 |
| Aset sewa GL menara | 1.567.500.000,00 + 367.500.000,00 | 1.935.000.000,00 |
| Insentif ditangguhkan | 600.000.000,00 + 240.000.000,00 − 10.000.000,00 | 830.000.000,00 |
| Pungutan pihak ketiga (saldo) | (11.550.000.000,00 − 462.000.000,00) × 1%; setoran = saldo lalu | 110.880.000,00 |
| Di muka diperhitungkan grosir | jumlah penerimaan sejak Jan ÷ 36 (termasuk bulan terima) | 50.000.000,00 |
| Saldo di muka grosir | 7.150.000.000,00 + 0,00 − 50.000.000,00 | 7.100.000.000,00 |
| Uang jaminan menara | 2.300.000.000,00 + 0,00 − 0,00 − 20.000.000,00 | 2.280.000.000,00 |
| Aset kontrak grosir / menara | 2.520.000.000,00 × 5 ÷ 28 ; 11.054.736.000,00 × 10 ÷ 28 | 450.000.000,00 / 3.948.120.000,00 |
| Properti investasi | 42.000.000.000,00 + 1.500.000.000,00 | 43.500.000.000,00 |
| Amortisasi hak frekuensi | (26.180.000.000,00 + 0,00) ÷ 119 | 220.000.000,00 |
| Saldo hak | awal + tambah − amortisasi | 25.960.000.000,00 |
| Akresi; liabilitas konsesi | 2.400.000.000,00 × 8% ÷ 12; awal + 0,00 + akresi − 0,00 | 16.000.000,00; 2.416.000.000,00 |
| Pungutan regulator grosir (bagi hasil) | 13.564.736.000,00 × 1 × 1,75% | 237.382.880,00 |
| Penjualan internal | 2.520.000.000,00 × 30% | 756.000.000,00 |
| Dasar tagihan grosir (K-90) | (2.520.000.000,00 − 50.000.000,00) × 70% | 1.729.000.000,00 |
| Dasar tagihan menara | 11.044.736.000,00 − 367.500.000,00 | 10.677.236.000,00 |
| Dasar PPN grosir (K-80) | (2.520.000.000,00 − 50.000.000,00 + 0,00) × 70% | 1.729.000.000,00 |

**E5 suku cadang (K-24..K-27).**
Pemakaian = 250 × 0,05 + 1050 × 0,1 = 117,5; target = 124,61 × 60 ÷ 28 = 267,021429; beli = max(0; 117,5 + 267,021429 − 227,419355) = 157,102074 × 1.848.000,00 = 290.324.632,26; harga rata-rata = (420.596.858,74 + 290.324.632,26) ÷ (227,419355 + 157,102074) = 1.848.847,5236; saldo akhir 267,021429 satuan, 493.681.906,97.

**SDM (K-51..K-58).**
| Kelompok | Dasar upah | Gaji | Borongan | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 11.440.000,00 | 2.265.120.000,00 | 163.800.000,00 | 171.600.000,00 | 171.600.000,00 | 211.855.680,00 | 2.983.975.680,00 | 346.988.571,43 | 90.795.291,43 | 1.821.600.000,00 |
| TIDAK_LANGSUNG | 8.840.000,00 | 556.920.000,00 | 0,00 | 44.200.000,00 | 44.200.000,00 | 55.904.160,00 | 701.224.160,00 | 79.560.000,00 | 23.958.925,71 | 469.200.000,00 |
| STAF_PABRIK | 19.760.000,00 | 790.400.000,00 | 0,00 | 65.866.666,67 | 65.866.666,67 | 63.084.160,00 | 985.217.493,33 | 112.914.285,71 | 27.036.068,57 | 699.200.000,00 |
| JUAL | 15.600.000,00 | 1.092.000.000,00 | 0,00 | 91.000.000,00 | 91.000.000,00 | 97.176.800,00 | 1.371.176.800,00 | 156.000.000,00 | 41.647.200,00 | 966.000.000,00 |
| UMUM | 20.800.000,00 | 1.248.000.000,00 | 0,00 | 104.000.000,00 | 208.000.000,00 | 97.459.200,00 | 1.657.459.200,00 | 178.285.714,29 | 41.768.228,57 | 1.104.000.000,00 |

Borongan = 1050 × 150.000 × 1,04. THR diakru.

**E5 pool, upah langsung, beban pokok (K-28..K-37).**
| Pool | Nilai pool (dasar) | Bagian ikut kegiatan | Variabel | Tetap | Tetap diserap |
|---|---|---|---|---|---|
| upah tidak langsung situs | 245.428.456,00 | 0,00 | 24.542.845,60 | 220.885.610,40 | 213.972.647,93 |
| gaji staf situs | 344.826.122,67 | 0,00 | 0,00 | 344.826.122,67 | 334.034.246,99 |
| penyusutan menara dan serat | 565.533.212,15 | 0,00 | 0,00 | 565.533.212,15 | 547.833.961,10 |
| listrik situs | 151.051.800,00 | 26.585.116,80 | 45.315.540,00 | 105.736.260,00 | 102.427.077,50 |
| air situs | 10.070.120,00 | 2.618.231,20 | 4.028.048,00 | 6.042.072,00 | 5.852.975,86 |
| pemeliharaan alat situs | 251.753.000,00 | 39.877.675,20 | 75.525.900,00 | 176.227.100,00 | 170.711.795,83 |
| pemeliharaan bangunan situs | 181.262.160,00 | 0,00 | 0,00 | 181.262.160,00 | 175.589.275,71 |
| kebersihan dan keamanan situs | 120.841.440,00 | 0,00 | 0,00 | 120.841.440,00 | 117.059.517,14 |
| mutu dan keselamatan situs | 60.420.720,00 | 0,00 | 0,00 | 60.420.720,00 | 58.529.758,57 |
| asuransi situs | 80.560.960,00 | 0,00 | 0,00 | 80.560.960,00 | 78.039.678,09 |

| Tipe | Bahan | Upah langsung | Energi langsung | Overhead | Beban pokok tipe |
|---|---|---|---|---|---|
| jalur sewa dan hak guna | 23.110.594,05 | 322.343.051,85 | 43.805.022,00 | 507.406.568,08 | 896.665.235,98 |
| slot menara dan serat | 194.128.989,98 | 722.048.436,15 | 797.780.081,70 | 1.515.137.723,43 | 3.229.095.231,26 |

Upah langsung = SDM LANGSUNG 2.983.975.680,00 × 35% × porsi jam orang. Beban menganggur E5 = 58.284.722,51. Beban pokok E5 = 4.125.760.467,24 + 58.284.722,51 + 220.000.000,00 + 237.382.880,00 = **4.641.428.069,75**.

**E10 pelanggan, pendapatan, saldo kontrak (K-211..K-224).**
| Paket | Awal | Berhenti | Baru | Akhir | Ditagih | Paket tetap | Pemakaian | Diskon | Kredit SLA | Realisasi bundel | Perangkat | Aktivasi | Kedaluwarsa | Neto |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| paket seluler prabayar | 183200 | 10992 | 12000 | 184208 | 178208 | 6.771.904.000,00 | 1.425.664.000,00 | 655.805.440,00 | 0,00 | 0,00 | 0,00 | 0,00 | 120.270.709,68 | 7.662.033.269,68 |
| paket seluler pascabayar | 25525 | 382,875 | 800 | 25942,125 | 25542,125 | 3.703.608.125,00 | 383.131.875,00 | 122.602.200,00 | 0,00 | 46.850.935,83 | 639.144.385,03 | 3.075.000,00 | 0,00 | 4.559.506.249,20 |
| paket fixed broadband | 30660 | 613,2 | 1000 | 31046,8 | 30546,8 | 10.080.444.000,00 | 0,00 | 504.022.200,00 | 146.624.640,00 | 5.816.703,22 | 109.473.684,21 | 16.449.652,78 | 0,00 | 9.549.903.793,77 |
| mitra interkoneksi dan roaming | 14 | 0 | 0 | 14 | 14 | 210.000.000,00 | 550.200.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 760.200.000,00 |

| Paket | Berulang | Diakui dari prabayar | Target prabayar | Kas prabayar | Saldo prabayar | Belum ditagih | Aset bundel | Aktivasi ditangguhkan | Tagihan terbit | Aset komisi | Pungutan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| paket seluler prabayar | 7.541.762.560,00 | 7.541.762.560,00 | 6.733.716.571,43 | 8.382.214.357,24 | 6.733.716.571,43 | 0,00 | 0,00 | 0,00 | 0,00 | 565.078.125,00 | 145.562.177,42 |
| paket seluler pascabayar | 3.917.286.864,17 | 0,00 | 0,00 | 0,00 | 0,00 | 1.678.837.227,50 | 2.106.330.882,35 | 159.925.000,00 | 4.176.257.991,85 | 4.697.187.500,00 | 82.756.789,24 |
| paket fixed broadband | 9.423.980.456,78 | 2.355.995.114,20 | 2.524.280.479,50 | 2.601.329.625,95 | 2.524.280.479,50 | 2.524.280.479,50 | 342.858.735,38 | 1.023.133.680,56 | 7.118.467.534,05 | 5.446.336.805,56 | 178.611.428,40 |
| mitra interkoneksi dan roaming | 760.200.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 814.500.000,00 | 0,00 | 0,00 | 717.958.064,52 | 0,00 | 13.303.500,00 |

Tagihan terbit = neto − diakui prabayar − kedaluwarsa − kenaikan belum ditagih + kenaikan aktivasi − kenaikan aset bundel (K-222, butir daftar). Harga perangkat hasil alokasi: handset (1.500.000 + 3.480.000) × 4.000.000 ÷ 7.480.000 = 2.663.101,60; modem (200.000 + 3.960.000) × 600.000 ÷ 4.560.000 = 547.368,42. Utang pungutan = 420.233.895,05 × 30 ÷ 28 = 450.250.601,84.

**E10 perangkat (K-228).**
| Jenis | Dijual | Dipasang | Target stok | Beli unit | Harga beli | Harga rata-rata | Beban pokok | Stok akhir | Pengadaan dipasang | Penyusutan | Nilai buku |
|---|---|---|---|---|---|---|---|---|---|---|---|
| perangkat genggam bundel | 240 | 0 | 321,428571 | 231,428571 | 3.452.000,00 | 3.450.824,4275 | 828.197.862,60 | 321,428571 | 0,00 | 0,00 | 0,00 |
| modem dan router pelanggan | 200 | 800 | 450 | 0 | 425.000,00 | 425.000,0000 | 85.000.000,00 | 1560 | 416.000.000,00 | 295.990.277,78 | 14.327.543.055,56 |

**E10 biaya, pool, beban pokok (K-229..K-237).**
| Paket | Menit keluar | Frekuensi | Sewa situs | Listrik | Dukungan | Overhead | Pungutan | Garansi | Beban pokok langsung |
|---|---|---|---|---|---|---|---|---|---|
| paket seluler prabayar | 534.624.000,00 | 900.000.000,00 | 1.920.000.000,00 | 1.200.600.000,00 | 26.918.639,17 | 3.336.121.366,25 | 145.562.177,42 | 0,00 | 8.063.826.182,84 |
| paket seluler pascabayar | 172.409.343,75 | 225.000.000,00 | 640.000.000,00 | 400.200.000,00 | 38.581.839,57 | 1.140.337.214,82 | 82.756.789,24 | 6.391.443,85 | 2.705.676.631,23 |
| paket fixed broadband | 0,00 | 0,00 | 640.000.000,00 | 400.200.000,00 | 221.479.157,96 | 2.033.400.348,60 | 178.611.428,40 | 0,00 | 3.473.690.934,96 |
| mitra interkoneksi dan roaming | 735.000.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 123.436.158,03 | 13.303.500,00 | 0,00 | 871.739.658,03 |

| Pool | Nilai pool (dasar) | Bagian ikut kegiatan | Variabel | Tetap | Tetap diserap |
|---|---|---|---|---|---|
| biaya SDM operasi jaringan | 1.939.584.192,00 | 0,00 | 0,00 | 1.939.584.192,00 | 1.939.584.192,00 |
| upah tidak langsung jaringan | 455.795.704,00 | 0,00 | 45.579.570,40 | 410.216.133,60 | 410.216.133,60 |
| gaji staf jaringan | 640.391.370,67 | 0,00 | 0,00 | 640.391.370,67 | 640.391.370,67 |
| penyusutan fasilitas jaringan | 1.050.275.965,43 | 0,00 | 0,00 | 1.050.275.965,43 | 1.050.275.965,43 |
| pusat data dan kolokasi | 654.557.800,00 | 458.391.862,40 | 261.823.120,00 | 392.734.680,00 | 392.734.680,00 |
| keamanan jaringan | 201.402.400,00 | 0,00 | 0,00 | 201.402.400,00 | 201.402.400,00 |
| pemeliharaan jaringan dan platform | 906.310.800,00 | 235.953.913,21 | 271.893.240,00 | 634.417.560,00 | 634.417.560,00 |
| asuransi jaringan | 90.631.080,00 | 0,00 | 0,00 | 90.631.080,00 | 90.631.080,00 |

Utilisasi: seluler 109537,7 ÷ 160.000 = 0,68461063; tetap 76367 ÷ 100.000 = 0,76367; faktor serap = min(1; 0,76367 ÷ 0,72) = 1. Pool 1 = SDM LANGSUNG × 65% = 1.939.584.192,00 (tanpa fase). Amortisasi PL = 4.666.666.666,67 ÷ 36 = 129.629.629,63. Garansi: saldo 55.190.374,33 + 6.391.443,85 − 11.038.074,87 = 50.543.743,32. Provisi rugi kontrak 90.000.000,00.
Beban pokok E10 = 15.114.933.407,06 + perangkat 913.197.862,60 + pasokan 756.000.000,00 + amortisasi PL 129.629.629,63 + penyusutan perangkat 295.990.277,78 + menganggur 0,00 + provisi rugi 90.000.000,00 = **17.299.751.177,07**.

**Laba rugi (K-100..K-101, K-242).**
| Pos | Hitung | Nilai |
|---|---|---|
| Pendapatan bersih | E5 13.564.736.000,00 + E10 22.531.643.312,65 − internal 756.000.000,00 | 35.340.379.312,65 |
| Beban pokok | 4.641.428.069,75 + 17.299.751.177,07 − 756.000.000,00 | 21.185.179.246,81 |
| Beban penjualan | promosi 1.208.414.400,00 + SDM JUAL 1.371.176.800,00 + peny JUAL 16.666.666,67 + CKPN 23.473.864,03 + khusus E5 65.000.000,00 + komisi E10 258.480.902,78 + perpanjangan 38.287.500,00 | 2.981.500.133,47 |
| Beban umum | GA 525.660.264,00 + SDM UMUM 1.657.459.200,00 + peny 25.000.000,00 + imbalan 70.000.000,00 + prepaid 100.000.000,00 + bersama 100.000.000,00 | 2.478.119.464,00 |
| Lain-lain | laba lepas 0,00 + input 0,00 + jaminan dipotong 20.000.000,00 − provisi 60.000.000,00 | -40.000.000,00 |
| Laba usaha | pendapatan − pokok − jual − umum + lain | 8.655.580.468,36 |
| Penyusutan total | register 1.566.666.666,67 + ROU 90.809.177,58 + hak 220.000.000,00 + PL 129.629.629,63 + perangkat 295.990.277,78 | 2.303.095.751,65 |
| Beban keuangan | bunga KI 623.833.333,33 + RK 0,00 + sewa 0,00 + akresi 16.000.000,00 − 25.000.000,00 | 614.833.333,33 |
| Laba sebelum pajak |  | 8.040.747.135,03 |
| PPh tahun berjalan | max(0; 16.432.509.081,44) × 22% | 3.615.151.997,92 |
| Beban pajak kini | YTD − YTD bulan lalu | 1.782.164.369,71 |
| Pajak tangguhan | 650.000.000,00 − 670.000.000,00 | -20.000.000,00 |
| Laba bersih |  | 6.278.582.765,32 |
| OCI | −0,00 | 0,00 |

**Pajak dan modal kerja (K-80..K-96).**
| Pos | Hitung | Nilai |
|---|---|---|
| PPN keluaran | jumlah dasar PPN kanal 35.402.463.573,60 × 11% | 3.894.270.993,10 |
| Dasar non-bahan | GA 525.660.264,00 + overhead tunai 12.368.887.162,96 + promosi + khusus E5 + perpanjangan | 14.206.249.326,96 |
| PPN masukan | (beli bersih 1.089.216.060,83 + 14.206.249.326,96 + capex 2.000.000.000,00 + engine 1.916.000.000,00) × 11% × 90% | 1.901.935.073,39 |
| Saldo PPN | 2.149.926.353,46 + 3.894.270.993,10 − 1.901.935.073,39 − setor 2.149.926.353,46 | 1.992.335.919,70 |
| Utang PPh | 1.532.987.628,21 + 1.782.164.369,71 − 1.800.000.000,00 − 0,00 | 1.515.151.997,92 |
| Piutang (6 kanal) | dasar tagihan × 1,11 × DSO ÷ hari | 0,00 / 4.966.763.968,88 / 7.054.909.788,21 / 1.707.714.539,17 / 3.084.412.500,00 / 19.047.426.364,29 |
| Cadangan kerugian | piutang × persen | 433.259.517,04 |
| Utang usaha bahan | 1.089.216.060,83 × 1,099 × 30 ÷ 28 | 1.282.551.911,63 |
| Utang lain-lain | 14.206.249.326,96 × 1,099 × 30 ÷ 28 | 16.727.858.582,50 |
| Akrual | (525.660.264,00 + 12.368.887.162,96) × 6 ÷ 28 | 2.763.117.305,78 |
| Aset modal kerja | piutang neto + persediaan 2.265.875.472,95 + aset operasi E5 7.163.120.000,00 + E10 18.175.409.755,29 + prepaid 1.000.000.000,00 | 64.032.372.871,74 |
| Liabilitas modal kerja | ... + liabilitas operasi E5 12.144.262.880,00 + E10 11.031.850.076,64 | 61.765.082.959,88 |

**Arus kas dan neraca (K-102, K-103).**
| Pos | Hitung | Nilai |
|---|---|---|
| Arus kas operasi | 6.278.582.765,32 + 2.303.095.751,65 + -20.000.000,00 − 0,00 − (64.032.372.871,74 − 60.021.261.059,14) + (61.765.082.959,88 − 56.981.672.241,03) − 0,00 | 9.333.977.423,23 |
| Arus kas investasi | 0,00 − capex 2.000.000.000,00 − properti 1.500.000.000,00 − hak 0,00 − perangkat dipasang 416.000.000,00 | -3.916.000.000,00 |
| Pendanaan sebelum RK | − angsuran 1.200.000.000,00 − pokok sewa 120.000.000,00 − dividen 0,00 | -1.320.000.000,00 |
| Rekening koran | kas sebelum RK 29.168.758.622,99 lawan minimum 8 M; saldo RK lalu 0,00 | 0,00 |
| Kas akhir | 25.070.781.199,75 + 9.333.977.423,23 + -3.916.000.000,00 + -1.320.000.000,00 | 29.168.758.622,99 |
| Jumlah aset | kas + MK aset + register 121.366.666.666,67 + AdP 5.000.000.000,00 + ROU 5.357.741.477,25 + engine 88.324.580.092,59 + pajak tangguhan 670.000.000,00 | 313.920.119.731,24 |
| Jumlah liabilitas | MK liab + pinjaman 77.600.000.000,00 + sewa 5.328.550.654,83 | 144.693.633.614,72 |
| Ekuitas | modal 150.000.000.000,00 + saldo laba 19.226.486.116,52 + OCI 0,00 | 169.226.486.116,52 |
| Cek | aset − liabilitas − ekuitas | 0,00 |

### Maret 2027 (31 hari)

**E5 kapasitas dan volume (K-20..K-23a).**
- Kapasitas jalur = 400 × 31 × (1 ÷ 31) = 400; slot = (1.830 − 30) = 1.800.
- Terjual jalur = 345; slot = 610 × 1,76 = 1073,6. Ditagih jalur = max(345; 280) = 345.
- Okupansi total = 1418,6 ÷ 2200 = 0,64481818; faktor serap = min(1; okupansi ÷ 0,61) = 1.
- Jam orang = 517,5 + 858,88 = 1376,38; jam alat = 172,5 + 322,08 = 494,58.

**E5 pendapatan dan saldo (K-10..K-19a, K-25..K-25b, K-242).**
| Pos | Hitung | Nilai |
|---|---|---|
| Kotor jalur × grosir | 345 × 9.000.000 | 3.105.000.000,00 |
| Kotor slot × menara | 1073,6 × 11.000.000 | 11.809.600.000,00 |
| Potongan slot | 11.809.600.000,00 × 4% | 472.384.000,00 |
| Klaim slot | (11.809.600.000,00 − 472.384.000,00) × 0,3% | 34.011.648,00 |
| Neto slot (PDPT_NETO) | kotor − potongan − klaim | 11.303.204.352,00 |
| Amortisasi insentif menara | Rp240 jt ÷ 24 sejak Februari | 10.000.000,00 |
| Neto kanal grosir / menara (K-16) | 3.105.000.000,00 ; 11.303.204.352,00 − 10.000.000,00 | 3.105.000.000,00 / 11.293.204.352,00 |
| Selisih sewa garis lurus menara | 1073,6 × 350.000 | 375.760.000,00 |
| Aset sewa GL menara | 1.935.000.000,00 + 375.760.000,00 | 2.310.760.000,00 |
| Insentif ditangguhkan | 830.000.000,00 + 0,00 − 10.000.000,00 | 820.000.000,00 |
| Pungutan pihak ketiga (saldo) | (11.809.600.000,00 − 472.384.000,00) × 1%; setoran = saldo lalu | 113.372.160,00 |
| Di muka diperhitungkan grosir | jumlah penerimaan sejak Jan ÷ 36 (termasuk bulan terima) | 75.000.000,00 |
| Saldo di muka grosir | 7.100.000.000,00 + 900.000.000,00 − 75.000.000,00 | 7.925.000.000,00 |
| Uang jaminan menara | 2.280.000.000,00 + 0,00 − 100.000.000,00 − 0,00 | 2.180.000.000,00 |
| Aset kontrak grosir / menara | 3.105.000.000,00 × 5 ÷ 31 ; 11.303.204.352,00 × 10 ÷ 31 | 500.806.451,61 / 3.646.194.952,26 |
| Properti investasi | 43.500.000.000,00 + 2.000.000.000,00 | 45.500.000.000,00 |
| Amortisasi hak frekuensi | (25.960.000.000,00 + 0,00) ÷ 118 | 220.000.000,00 |
| Saldo hak | awal + tambah − amortisasi | 25.740.000.000,00 |
| Akresi; liabilitas konsesi | 2.416.000.000,00 × 8% ÷ 12; awal + 0,00 + akresi − 2.400.000.000,00 | 16.106.666,67; 32.106.666,67 |
| Pungutan regulator grosir (bagi hasil) | 14.398.204.352,00 × 1 × 1,75% | 251.968.576,16 |
| Penjualan internal | 3.105.000.000,00 × 30% | 931.500.000,00 |
| Dasar tagihan grosir (K-90) | (3.105.000.000,00 − 75.000.000,00) × 70% | 2.121.000.000,00 |
| Dasar tagihan menara | 11.293.204.352,00 − 375.760.000,00 | 10.917.444.352,00 |
| Dasar PPN grosir (K-80) | (3.105.000.000,00 − 75.000.000,00 + 900.000.000,00) × 70% | 2.751.000.000,00 |

**E5 suku cadang (K-24..K-27).**
Pemakaian = 345 × 0,05 + 1073,6 × 0,1 = 124,61; target = 124,61 × 60 ÷ 31 = 241,180645; beli = max(0; 124,61 + 241,180645 − 267,021429) = 98,769217 × 1.880.400,00 = 185.725.634,88; harga rata-rata = (493.681.906,97 + 185.725.634,88) ÷ (267,021429 + 98,769217) = 1.857.367,1876; saldo akhir 241,180645 satuan, 447.961.016,60.

**SDM (K-51..K-58).**
| Kelompok | Dasar upah | Gaji | Borongan | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 11.440.000,00 | 2.265.120.000,00 | 167.481.600,00 | 171.600.000,00 | 171.600.000,00 | 211.855.680,00 | 2.987.657.280,00 | 313.884.077,42 | 82.008.650,32 | 0,00 |
| TIDAK_LANGSUNG | 8.840.000,00 | 556.920.000,00 | 0,00 | 44.200.000,00 | 44.200.000,00 | 55.904.160,00 | 701.224.160,00 | 71.860.645,16 | 21.640.320,00 | 0,00 |
| STAF_PABRIK | 19.760.000,00 | 790.400.000,00 | 0,00 | 65.866.666,67 | 65.866.666,67 | 63.084.160,00 | 985.217.493,33 | 101.987.096,77 | 24.419.674,84 | 0,00 |
| JUAL | 15.600.000,00 | 1.092.000.000,00 | 0,00 | 91.000.000,00 | 91.000.000,00 | 97.176.800,00 | 1.371.176.800,00 | 140.903.225,81 | 37.616.825,81 | 0,00 |
| UMUM | 20.800.000,00 | 1.248.000.000,00 | 0,00 | 104.000.000,00 | 208.000.000,00 | 97.459.200,00 | 1.657.459.200,00 | 161.032.258,06 | 37.726.141,94 | 0,00 |

Borongan = 1073,6 × 150.000 × 1,04. THR dibayar bulan ini (saldo awal + akrual).

**E5 pool, upah langsung, beban pokok (K-28..K-37).**
| Pool | Nilai pool (dasar) | Bagian ikut kegiatan | Variabel | Tetap | Tetap diserap |
|---|---|---|---|---|---|
| upah tidak langsung situs | 245.428.456,00 | 0,00 | 24.542.845,60 | 220.885.610,40 | 220.885.610,40 |
| gaji staf situs | 344.826.122,67 | 0,00 | 0,00 | 344.826.122,67 | 344.826.122,67 |
| penyusutan menara dan serat | 582.668.628,82 | 0,00 | 0,00 | 582.668.628,82 | 582.668.628,82 |
| listrik situs | 151.807.059,00 | 30.032.294,10 | 45.542.117,70 | 106.264.941,30 | 106.264.941,30 |
| air situs | 10.120.470,60 | 2.871.379,92 | 4.048.188,24 | 6.072.282,36 | 6.072.282,36 |
| pemeliharaan alat situs | 253.011.765,00 | 45.048.441,14 | 75.903.529,50 | 177.108.235,50 | 177.108.235,50 |
| pemeliharaan bangunan situs | 182.168.470,80 | 0,00 | 0,00 | 182.168.470,80 | 182.168.470,80 |
| kebersihan dan keamanan situs | 121.445.647,20 | 0,00 | 0,00 | 121.445.647,20 | 121.445.647,20 |
| mutu dan keselamatan situs | 60.722.823,60 | 0,00 | 0,00 | 60.722.823,60 | 60.722.823,60 |
| asuransi situs | 80.963.764,80 | 0,00 | 0,00 | 80.963.764,80 | 80.963.764,80 |

| Tipe | Bahan | Upah langsung | Energi langsung | Overhead | Beban pokok tipe |
|---|---|---|---|---|---|
| jalur sewa dan hak guna | 32.039.583,99 | 393.161.354,31 | 60.753.185,01 | 647.433.918,43 | 1.133.388.041,73 |
| slot menara dan serat | 199.406.941,26 | 652.518.693,69 | 819.789.694,47 | 1.463.681.405,22 | 3.135.396.734,64 |

Upah langsung = SDM LANGSUNG 2.987.657.280,00 × 35% × porsi jam orang. Beban menganggur E5 = 0,00. Beban pokok E5 = 4.268.784.776,37 + 0,00 + 220.000.000,00 + 251.968.576,16 = **4.740.753.352,53**.

**E10 pelanggan, pendapatan, saldo kontrak (K-211..K-224).**
| Paket | Awal | Berhenti | Baru | Akhir | Ditagih | Paket tetap | Pemakaian | Diskon | Kredit SLA | Realisasi bundel | Perangkat | Aktivasi | Kedaluwarsa | Neto |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| paket seluler prabayar | 184208 | 11052,48 | 15000 | 188155,52 | 180655,52 | 7.045.565.280,00 | 1.445.244.160,00 | 679.264.755,20 | 0,00 | 0,00 | 0,00 | 0,00 | 134.674.331,43 | 7.946.219.016,23 |
| paket seluler pascabayar | 25942,125 | 389,131875 | 1000 | 26552,993125 | 26052,993125 | 3.777.684.003,12 | 390.794.896,88 | 125.054.367,00 | 0,00 | 52.658.272,06 | 798.930.481,28 | 3.998.125,00 | 0,00 | 4.793.694.867,22 |
| paket fixed broadband | 31046,8 | 558,8424 | 1400 | 31887,9576 | 31187,9576 | 10.292.026.008,00 | 0,00 | 720.441.820,56 | 0,00 | 7.142.890,32 | 153.263.157,89 | 21.315.285,01 | 0,00 | 9.739.019.740,03 |
| mitra interkoneksi dan roaming | 14 | 0 | 0 | 14 | 14 | 210.000.000,00 | 600.600.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 810.600.000,00 |

| Paket | Berulang | Diakui dari prabayar | Target prabayar | Kas prabayar | Saldo prabayar | Belum ditagih | Aset bundel | Aktivasi ditangguhkan | Tagihan terbit | Aset komisi | Pungutan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| paket seluler prabayar | 7.811.544.684,80 | 7.811.544.684,80 | 6.299.632.810,32 | 7.512.135.255,12 | 6.299.632.810,32 | 0,00 | 0,00 | 0,00 | 0,00 | 604.760.742,19 | 150.945.966,00 |
| paket seluler pascabayar | 3.990.766.260,94 | 0,00 | 0,00 | 0,00 | 0,00 | 1.544.812.746,17 | 2.402.603.091,58 | 205.926.875,00 | 4.677.449.014,33 | 4.829.757.812,50 | 86.999.631,36 |
| paket fixed broadband | 9.564.441.297,12 | 2.391.110.324,28 | 2.313.977.733,17 | 2.180.807.577,96 | 2.313.977.733,17 | 2.313.977.733,17 | 432.979.002,95 | 1.351.818.395,54 | 7.796.776.609,48 | 5.752.871.455,44 | 183.165.577,89 |
| mitra interkoneksi dan roaming | 810.600.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 784.451.612,90 | 0,00 | 0,00 | 840.648.387,10 | 0,00 | 14.185.500,00 |

Tagihan terbit = neto − diakui prabayar − kedaluwarsa − kenaikan belum ditagih + kenaikan aktivasi − kenaikan aset bundel (K-222, butir daftar). Harga perangkat hasil alokasi: handset (1.500.000 + 3.480.000) × 4.000.000 ÷ 7.480.000 = 2.663.101,60; modem (200.000 + 3.960.000) × 600.000 ÷ 4.560.000 = 547.368,42. Utang pungutan = 435.296.675,25 × 30 ÷ 31 = 421.254.847,02.

**E10 perangkat (K-228).**
| Jenis | Dijual | Dipasang | Target stok | Beli unit | Harga beli | Harga rata-rata | Beban pokok | Stok akhir | Pengadaan dipasang | Penyusutan | Nilai buku |
|---|---|---|---|---|---|---|---|---|---|---|---|
| perangkat genggam bundel | 300 | 0 | 290,322581 | 268,894009 | 3.371.000,00 | 3.414.464,1203 | 1.024.339.236,10 | 290,322581 | 0,00 | 0,00 | 0,00 |
| modem dan router pelanggan | 280 | 1120 | 406,451613 | 0 | 425.000,00 | 425.000,0000 | 119.000.000,00 | 1280 | 582.400.000,00 | 298.490.480,32 | 14.611.452.575,23 |

**E10 biaya, pool, beban pokok (K-229..K-237).**
| Paket | Menit keluar | Frekuensi | Sewa situs | Listrik | Dukungan | Overhead | Pungutan | Garansi | Beban pokok langsung |
|---|---|---|---|---|---|---|---|---|---|
| paket seluler prabayar | 541.966.560,00 | 900.000.000,00 | 1.920.000.000,00 | 1.322.400.000,00 | 27.424.783,18 | 3.295.298.549,73 | 150.945.966,00 | 0,00 | 8.158.035.858,92 |
| paket seluler pascabayar | 175.857.703,59 | 225.000.000,00 | 640.000.000,00 | 440.800.000,00 | 39.550.282,64 | 1.124.812.284,55 | 86.999.631,36 | 7.989.304,81 | 2.741.009.206,96 |
| paket fixed broadband | 0,00 | 0,00 | 640.000.000,00 | 440.800.000,00 | 227.258.501,73 | 2.004.111.914,49 | 183.165.577,89 | 0,00 | 3.495.335.994,12 |
| mitra interkoneksi dan roaming | 735.000.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 120.140.057,62 | 14.185.500,00 | 0,00 | 869.325.557,62 |

| Pool | Nilai pool (dasar) | Bagian ikut kegiatan | Variabel | Tetap | Tetap diserap |
|---|---|---|---|---|---|
| biaya SDM operasi jaringan | 1.941.977.232,00 | 0,00 | 0,00 | 1.941.977.232,00 | 1.874.044.348,24 |
| upah tidak langsung jaringan | 455.795.704,00 | 0,00 | 45.579.570,40 | 410.216.133,60 | 395.866.240,89 |
| gaji staf jaringan | 640.391.370,67 | 0,00 | 0,00 | 640.391.370,67 | 617.989.649,46 |
| penyusutan fasilitas jaringan | 1.082.098.882,09 | 0,00 | 0,00 | 1.082.098.882,09 | 1.044.245.658,91 |
| pusat data dan kolokasi | 657.830.589,00 | 510.071.718,24 | 263.132.235,60 | 394.698.353,40 | 380.891.292,78 |
| keamanan jaringan | 202.409.412,00 | 0,00 | 0,00 | 202.409.412,00 | 195.328.868,09 |
| pemeliharaan jaringan dan platform | 910.842.354,00 | 240.776.592,44 | 273.252.706,20 | 637.589.647,80 | 615.285.934,49 |
| asuransi jaringan | 91.084.235,40 | 0,00 | 0,00 | 91.084.235,40 | 87.897.990,64 |

Utilisasi: seluler 111170,1545 ÷ 160.000 = 0,69481347; tetap 77969,894 ÷ 125.000 = 0,62375915; faktor serap = min(1; 0,69481347 ÷ 0,72) = 0,9650187. Pool 1 = SDM LANGSUNG × 65% = 1.941.977.232,00 (tanpa fase). Amortisasi PL = 4.537.037.037,04 ÷ 36 = 126.028.806,58. Garansi: saldo 50.543.743,32 + 7.989.304,81 − 10.108.748,66 = 48.424.299,47. Provisi rugi kontrak 60.000.000,00.
Beban pokok E10 = 15.263.706.617,61 + perangkat 1.143.339.236,10 + pasokan 931.500.000,00 + amortisasi PL 126.028.806,58 + penyusutan perangkat 298.490.480,32 + menganggur 188.915.283,45 + provisi rugi 0,00 = **17.951.980.424,07**.

**Laba rugi (K-100..K-101, K-242).**
| Pos | Hitung | Nilai |
|---|---|---|
| Pendapatan bersih | E5 14.398.204.352,00 + E10 23.289.533.623,48 − internal 931.500.000,00 | 36.756.237.975,48 |
| Beban pokok | 4.740.753.352,53 + 17.951.980.424,07 − 931.500.000,00 | 21.761.233.776,60 |
| Beban penjualan | promosi 1.720.480.002,00 + SDM JUAL 1.371.176.800,00 + peny JUAL 0,00 + CKPN -2.745.786,84 + khusus E5 75.000.000,00 + komisi E10 266.212.420,43 + perpanjangan 38.913.187,50 | 3.469.036.623,09 |
| Beban umum | GA 528.288.565,32 + SDM UMUM 1.657.459.200,00 + peny 25.000.000,00 + imbalan 70.000.000,00 + prepaid 100.000.000,00 + bersama 100.000.000,00 | 2.480.747.765,32 |
| Lain-lain | laba lepas 83.333.333,33 + input 35.000.000,00 + jaminan dipotong 0,00 − provisi 0,00 | 118.333.333,33 |
| Laba usaha | pendapatan − pokok − jual − umum + lain | 9.163.553.143,80 |
| Penyusutan total | register 1.598.958.333,33 + ROU 90.809.177,58 + hak 220.000.000,00 + PL 126.028.806,58 + perangkat 298.490.480,32 | 2.334.286.797,82 |
| Beban keuangan | bunga KI 614.333.333,33 + RK 0,00 + sewa 53.285.506,55 + akresi 16.106.666,67 − 25.000.000,00 | 658.725.506,55 |
| Laba sebelum pajak |  | 8.504.827.637,25 |
| PPh tahun berjalan | max(0; 24.997.336.718,69) × 22% | 5.499.414.078,11 |
| Beban pajak kini | YTD − YTD bulan lalu | 1.884.262.080,20 |
| Pajak tangguhan | 670.000.000,00 − 690.000.000,00 | -20.000.000,00 |
| Laba bersih |  | 6.640.565.557,06 |
| OCI | −30.000.000,00 | -30.000.000,00 |

**Pajak dan modal kerja (K-80..K-96).**
| Pos | Hitung | Nilai |
|---|---|---|
| PPN keluaran | jumlah dasar PPN kanal 36.676.261.195,99 × 11% | 4.034.388.731,56 |
| Dasar non-bahan | GA 528.288.565,32 + overhead tunai 12.707.807.727,88 + promosi + khusus E5 + perpanjangan | 15.070.489.482,70 |
| PPN masukan | (beli bersih 1.092.167.339,94 + 15.070.489.482,70 + capex 0,00 + engine 2.582.400.000,00) × 11% × 90% | 1.855.760.625,44 |
| Saldo PPN | 1.992.335.919,70 + 4.034.388.731,56 − 1.855.760.625,44 − setor 1.992.335.919,70 | 2.178.628.106,12 |
| Utang PPh | 1.515.151.997,92 + 1.884.262.080,20 − 1.800.000.000,00 − 1.500.000.000,00 | 99.414.078,11 |
| Piutang (6 kanal) | dasar tagihan × 1,11 × DSO ÷ hari | 0,00 / 5.024.485.554,10 / 6.979.372.610,10 / 1.806.038.147,76 / 3.417.546.774,19 / 17.591.172.431,69 |
| Cadangan kerugian | piutang × persen | 430.513.730,20 |
| Utang usaha bahan | 1.092.167.339,94 × 1,099 × 30 ÷ 31 | 1.161.572.812,84 |
| Utang lain-lain | 15.070.489.482,70 × 1,099 × 30 ÷ 31 | 16.028.194.782,08 |
| Akrual | (528.288.565,32 + 12.707.807.727,88) × 6 ÷ 31 | 2.561.825.089,01 |
| Aset modal kerja | piutang neto + persediaan 1.983.257.051,54 + aset operasi E5 7.277.761.403,87 + E10 18.666.214.196,91 + prepaid 900.000.000,00 | 63.215.334.439,97 |
| Liabilitas modal kerja | ... + liabilitas operasi E5 10.502.447.402,83 + E10 10.701.034.960,52 | 53.035.862.814,30 |

**Arus kas dan neraca (K-102, K-103).**
| Pos | Hitung | Nilai |
|---|---|---|
| Arus kas operasi | 6.640.565.557,06 + 2.334.286.797,82 + -20.000.000,00 − 83.333.333,33 − (63.215.334.439,97 − 64.032.372.871,74) + (53.035.862.814,30 − 61.765.082.959,88) − 30.000.000,00 | 929.337.307,73 |
| Arus kas investasi | 950.000.000,00 − capex 0,00 − properti 2.000.000.000,00 − hak 0,00 − perangkat dipasang 582.400.000,00 | -1.632.400.000,00 |
| Pendanaan sebelum RK | − angsuran 1.200.000.000,00 − pokok sewa 66.714.493,45 − dividen 8.000.000.000,00 | -9.266.714.493,45 |
| Rekening koran | kas sebelum RK 19.198.981.437,27 lawan minimum 8 M; saldo RK lalu 0,00 | 0,00 |
| Kas akhir | 29.168.758.622,99 + 929.337.307,73 + -1.632.400.000,00 + -9.266.714.493,45 | 19.198.981.437,27 |
| Jumlah aset | kas + MK aset + register 123.901.041.666,67 + AdP 0,00 + ROU 5.266.932.299,67 + engine 90.262.460.805,68 + pajak tangguhan 690.000.000,00 | 302.534.750.649,26 |
| Jumlah liabilitas | MK liab + pinjaman 76.400.000.000,00 + sewa 5.261.836.161,38 | 134.697.698.975,68 |
| Ekuitas | modal 150.000.000.000,00 + saldo laba 17.867.051.673,58 + OCI -30.000.000,00 | 167.837.051.673,58 |
| Cek | aset − liabilitas − ekuitas | 0,00 |

## 4. Ringkasan kunci (dibulatkan)

| Pos | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| L1.15.PENDAPATAN | 35.650.625.854 | 35.340.379.313 | 36.756.237.975 |
| L1.15.HPP | 21.152.523.588 | 21.185.179.247 | 21.761.233.777 |
| L1.15.BEBAN_JUAL | 3.203.638.986 | 2.981.500.133 | 3.469.036.623 |
| L1.15.BEBAN_UMUM | 2.414.368.000 | 2.478.119.464 | 2.480.747.765 |
| L1.15.LAIN | 0 | -40.000.000 | 118.333.333 |
| L1.15.EBIT | 8.880.095.280 | 8.655.580.468 | 9.163.553.144 |
| L1.15.PENY_TOTAL | 2.211.666.667 | 2.303.095.752 | 2.334.286.798 |
| L1.15.KEUANGAN | 608.333.333 | 614.833.333 | 658.725.507 |
| L1.15.LSP | 8.271.761.946 | 8.040.747.135 | 8.504.827.637 |
| L1.13.PPH | 1.832.987.628 | 1.782.164.370 | 1.884.262.080 |
| L1.15.LABA_BERSIH | 6.458.774.318 | 6.278.582.765 | 6.640.565.557 |
| L1.15.KAS | 25.070.781.200 | 29.168.758.623 | 19.198.981.437 |
| L1.15.MK_ASET | 60.021.261.059 | 64.032.372.872 | 63.215.334.440 |
| L1.15.MK_LIAB | 56.981.672.241 | 61.765.082.960 | 53.035.862.814 |
| L1.15.TOTAL_ASET | 298.729.575.592 | 313.920.119.731 | 302.534.750.649 |
| L1.15.TOTAL_LIAB | 135.781.672.241 | 144.693.633.615 | 134.697.698.976 |
| L1.15.EKUITAS | 162.947.903.351 | 169.226.486.117 | 167.837.051.674 |
| L1.15.AK_OPERASI | 12.169.981.200 | 9.333.977.423 | 929.337.308 |
| L1.15.AK_INVESTASI | -5.899.200.000 | -3.916.000.000 | -1.632.400.000 |
| L1.15.AK_PENDANAAN | -1.200.000.000 | -1.320.000.000 | -9.266.714.493 |
| L1.13.SALDO_PPN | 2.149.926.353 | 1.992.335.920 | 2.178.628.106 |
| L1.13.UTANG_PPH | 1.532.987.628 | 1.515.151.998 | 99.414.078 |

## 5. Akun TB HPP

Akun `HPP` hanya berisi nilai suku cadang situs E5 yang dipakai kedua tipe (K-24, K-27), kumulatif, debit; ini bukan beban pokok laporan dan tidak memuat perangkat E10. Akun `KAPITALISASI_BUNGA` nol dan tidak diberi baris. Tiap bulan jumlah semua akun neraca (termasuk saldo laba) tepat nol, dan jumlah semua akun laba rugi sama dengan negatif laba bersih kumulatif ditambah saldo IDLE (O.3).

| Bulan | Pemakaian Rp bulan itu | Saldo akun HPP | Pembanding: saldo awal + pembelian kumulatif − saldo akhir |
|---|---|---|---|
| 2027-01 | 30.515.644,43 + 194.190.464,57 = 224.706.109,00 | 224.706.109,00 | 462.500.000,00 + 182.802.967,74 − 420.596.858,74 |
| 2027-02 | 23.110.594,05 + 194.128.989,98 = 217.239.584,03 | 441.945.693,03 | 462.500.000,00 + 473.127.600,00 − 493.681.906,97 |
| 2027-03 | 32.039.583,99 + 199.406.941,26 = 231.446.525,24 | 673.392.218,27 | 462.500.000,00 + 658.853.234,88 − 447.961.016,60 |

Daftar lengkap ada di `kunci.csv` (semua pos POS-LAPORAN dan akun TB) dan `kunci_rinci.csv` (semua pos POS-RINCI per anggota).
