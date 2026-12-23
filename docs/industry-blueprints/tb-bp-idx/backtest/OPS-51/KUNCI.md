# KUNCI OPS-51: sekolah berasrama (REKAAN)

Dihitung tangan dari `KEBIJAKAN.md` dan `masukan/` OPS-51 apa adanya, tanpa membaca rumus registry atau keluaran mesin. Hitungan memakai pecahan penuh; angka di sini ditampilkan sampai 2 desimal (ribuan titik, desimal koma) dan `kunci.csv` dibulatkan ke rupiah. Skrip: `/home/claude/skenario_ops51/kunci/`. Tafsiran ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Sebuah sekolah berasrama rekaan menjual kursi kelas dan tempat tidur asrama per bulan kepada siswa reguler dan siswa beasiswa, ditambah ekstrakurikuler, katering, serta buku dan seragam. Januari peminat kursi melebihi 720 kursi, sehingga dipenuhi pro rata. Februari dibuka satu rombongan belajar lagi (750 kursi), upah naik 4%, dan bus antar jemput mulai disewa. Maret penghuni asrama turun sehingga okupansi di bawah normal dan timbul beban kapasitas menganggur; THR dibayar, kendaraan operasional dilepas, dan dividen Rp1 miliar dibagikan.

## 2. Angka masukan

| Bulan | Hari | Inflasi | Indeks inflasi | Kenaikan upah | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 0,4% | 1,004 | 0% | 1 |
| 2027-02 | 28 | 0,3% | 1,007012 | 4% | 1,04 |
| 2027-03 | 31 | 0,5% | 1,01204706 | 0% | 1,04 |

Per golongan (Jan / Feb / Mar bila berbeda):

| Butir | siswa reguler | siswa beasiswa |
|---|---|---|
| Siswa awal | 640 / 657 / 660 | 60 / 63 / 64 |
| Porsi keluar | 0,004 / 0,004 / 0,004 | 0,002 / 0,002 / 0,002 |
| Pendaftar | 60 / 14 / 10 | 8 / 2 / 0 |
| Porsi layak | 0,6 / 0,6 / 0,6 | 0,5 / 0,5 / 0,5 |
| Konversi | 0,7 / 0,7 / 0,7 | 1 / 1 / 1 |
| SPP | 1.500.000 / 1.500.000 / 1.500.000 | 1.500.000 / 1.500.000 / 1.500.000 |
| Uang pangkal | 12.000.000 / 12.000.000 / 12.000.000 | 6.000.000 / 6.000.000 / 6.000.000 |
| Potongan | 0,02 / 0,02 / 0,02 | 0,5 / 0,5 / 0,5 |
| Tarif asrama | 2.400.000 / 2.400.000 / 2.400.000 | 1.200.000 / 1.200.000 / 1.200.000 |
| Penghuni asrama | 190 / 186 / 118 | 36 / 36 / 30 |
| Tarif ekstrakurikuler | 250.000 / 250.000 / 250.000 | 125.000 / 125.000 / 125.000 |
| Tarif katering | 480.000 / 480.000 / 480.000 | 300.000 / 300.000 / 300.000 |
| Tarif buku dan seragam | 1.150.000 / 1.150.000 / 1.150.000 | 900.000 / 900.000 / 900.000 |
| Biaya tes calon siswa | 6.000.000 / 6.000.000 / 12.000.000 | 0 / 0 / 0 |
| Hari piutang | 20 / 20 / 20 | 45 / 45 / 45 |
| Cadangan kerugian | 0,01 / 0,01 / 0,01 | 0,005 / 0,005 / 0,005 |

| Kelompok SDM | Orang | Gaji pokok | Tunjangan | Lembur | Faktor THR | Faktor bonus |
|---|---|---|---|---|---|---|
| LANGSUNG | 44 | 6.000.000 | 1.000.000 | 0,1 | 1 | 1 |
| TIDAK_LANGSUNG | 14 | 4.300.000 | 500.000 | 0,05 | 1 | 1 |
| STAF_PABRIK | 5 | 11.000.000 | 2.500.000 | 0 | 1 | 1 |
| JUAL | 3 | 6.000.000 | 1.000.000 | 0 | 1 | 1 |
| UMUM | 7 | 9.000.000 | 2.000.000 | 0 | 1 | 2 |

| Aset | Tujuan | Umur (bulan) | Nilai sisa | Harga awal | Akumulasi awal | Catatan |
|---|---|---|---|---|---|---|
| gedung sekolah dan asrama | PABRIK | 360 | 0 | 36.000.000.000 | 12.600.000.000 |  |
| perlengkapan kelas dan laboratorium | PABRIK | 96 | 200.000.000 | 4.800.000.000 | 3.000.000.000 |  |
| ruang kelas tambahan | PABRIK | 240 | 0 | 0 | 0 | siap pakai 2027-02, belanja 450.000.000 di Januari |
| kendaraan operasional | JUAL | 96 | 50.000.000 | 380.000.000 | 190.000.000 | dilepas 2027-03, hasil 200.000.000 |
| peralatan kantor | UMUM | 48 | 0 | 240.000.000 | 150.000.000 |  |

Kapasitas: 24 / 24 / 24 rombongan berjalan, tambahan 0 / 1 / 1, 30 kursi per rombongan; 60 kamar × 4 tempat tidur; okupansi normal 90%; luas 2 m² per kursi dan 7 m² per tempat tidur; jam alat 6 dan 30 per unit; jam pelajaran 168 per rombongan; jam orang asrama 3 per tempat tidur. Tahun studi 3.

Kegiatan per siswa: ekstrakurikuler 0,45 / 0,45 / 0,45; katering 0,65 / 0,65 / 0,65; buku dan seragam 0,08 / 0,02 / 0,02. Jam lebih per rombongan 10 / 12 / 14 × Rp60.000; honor pelatih Rp110.000 per peserta.

Bahan: katering 22 satuan per peserta, harga 13.000 / 13.500 / 13.500, stok 6 hari, saldo awal 2.500 satuan = 32.500.000; buku dan seragam 1 per paket, harga 820.000, stok 60 hari, saldo awal 40 = 32.800.000. Gas 0,9 per peserta × 20.000.

| Pool | Dasar per bulan | Tarif per satuan basis | Porsi variabel |
|---|---|---|---|
| SDM tidak langsung | dari SDM / penyusutan | 0 | 10% |
| staf operasi | dari SDM / penyusutan | 0 | 0% |
| penyusutan aset operasi | dari SDM / penyusutan | 0 | 0% |
| listrik fasilitas | 30.000.000 | 1.400 | 40% |
| air dan utilitas | 9.000.000 | 7.000 | 40% |
| pemeliharaan peralatan | 12.000.000 | 300 | 30% |
| pemeliharaan bangunan | 25.000.000 | 0 | 0% |
| kebersihan dan keamanan | 30.000.000 | 0 | 0% |
| keselamatan dan mutu | 6.000.000 | 0 | 0% |
| asuransi operasi | 0 | 0 | 0% |

Beban umum dasar per bulan: util kantor 5.000.000; komunikasi 4.000.000; atk 6.000.000; perjalanan 3.000.000; profesional 20.000.000; izin 4.000.000; ti 12.000.000 (jumlah 54.000.000). Biaya bersama 25.000.000 × 25%. Promosi dasar 20.000.000. Imbalan kerja 9.000.000 per bulan; pesangon 6.000.000 (Februari); pengukuran kembali 5.000.000 (Maret). Provisi 15.000.000 (Januari), dipakai 6.000.000 (Maret).

BPJS: Kesehatan 4% (batas 12.000.000), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10.000.000). Hari gaji belum dibayar 4, BPJS 12, akrual 6, utang bahan 30, utang lain 25. THR dibayar bulan 3, bonus bulan 12.

Pendanaan dan pajak: kredit investasi 12 miliar, bunga 10,5%, angsuran 200.000.000 per bulan; rekening koran plafon 1,5 miliar, bunga 12,5%, saldo nol; kas minimum 800.000.000. Biaya dibayar di muka: awal 16.000.000, bayar 96.000.000 (Januari), masa 12 bulan. PPh 22%, koreksi 5.000.000 per bulan, PPh 25 60.000.000 per bulan, PPh 29 70.000.000 (Maret). Pajak tangguhan 9.000.000 / 9.500.000 / 9.200.000 (awal 8.500.000). Pendapatan bunga 1.200.000 per bulan; lain-lain 2.000.000 (Februari); dividen 1.000.000.000 (Maret). Porsi kena PPN dan PPN masukan nol.

Neraca pembuka: aset 28.771.475.000 = liabilitas 17.343.316.097 + ekuitas 11.428.158.903. Aset modal kerja 1.482.975.000; liabilitas modal kerja 5.343.316.097; kas 1.800.000.000.

Sewa bus (K-64): nilai kini 24 pembayaran 14.000.000 di muka pada 1% per bulan = **300.381.495,82**; penyusutan hak guna = 300.381.495,82 ÷ 24 = 12.515.895,66 per bulan.

## 3. Januari 2027 (31 hari, indeks inflasi 1,004, indeks upah 1)

### a. Siswa, kapasitas, terisi (K-20, K-21, K-21a)

| Golongan | Siswa lanjut | Siswa baru | Diminta | Kursi terisi | Kursi ditolak | Tempat tidur terisi |
|---|---|---|---|---|---|---|
| siswa reguler | 640 × (1 − 0,004) = 637,44 | 60 × 0,6 × 0,7 = 25,2 | 662,64 | 662,64 × 720 ÷ 726,52 = 656,693278 | 5,946722 | 190 |
| siswa beasiswa | 60 × (1 − 0,002) = 59,88 | 8 × 0,5 × 1 = 4 | 63,88 | 63,88 × 720 ÷ 726,52 = 63,306722 | 0,573278 | 36 |

Kapasitas: kursi 720, tempat tidur 240. Okupansi total = (720 + 226) ÷ 960 = **0,985416667**. Faktor serap = min(1; 0,985416667 ÷ 0,9) = **1**.

Jam orang: kursi 720 × 5,6 = 4.032; asrama 226 × 3 = 678. Jam alat: 4.320 dan 6.780.

### b. Pendapatan (K-10..K-16)

| Jenis | Golongan | Terisi × tarif = kotor | Potongan | Neto |
|---|---|---|---|---|
| kursi kelas | siswa reguler | 656,693278 × 1.833.333,33 = 1.203.937.675,49 | 2% = 24.078.753,51 | 1.179.858.921,98 |
| kursi kelas | siswa beasiswa | 63,306722 × 1.666.666,67 = 105.511.204,1 | 50% = 52.755.602,05 | 52.755.602,05 |
| tempat tidur asrama | siswa reguler | 190 × 2.400.000 = 456.000.000 | 0% = 0 | 456.000.000 |
| tempat tidur asrama | siswa beasiswa | 36 × 1.200.000 = 43.200.000 | 0% = 0 | 43.200.000 |

| Kegiatan | Golongan | Volume | Pendapatan |
|---|---|---|---|
| ekstrakurikuler | siswa reguler | 656,693278 × 0,45 = 295,511975 | × 250.000 = 73.877.993,72 |
| ekstrakurikuler | siswa beasiswa | 63,306722 × 0,45 = 28,488025 | × 125.000 = 3.561.003,14 |
| katering | siswa reguler | 656,693278 × 0,65 = 426,85063 | × 480.000 = 204.888.302,59 |
| katering | siswa beasiswa | 63,306722 × 0,65 = 41,14937 | × 300.000 = 12.344.810,88 |
| buku dan seragam | siswa reguler | 656,693278 × 0,08 = 52,535462 | × 1.150.000 = 60.415.781,53 |
| buku dan seragam | siswa beasiswa | 63,306722 × 0,08 = 5,064538 | × 900.000 = 4.558.084,02 |

Pendapatan bersih = 1.975.040.999,83 + 116.419.500,08 = **2.091.460.499,92**.

### c. Uang pangkal diterima di muka (K-18)

| Golongan | Diterima | Diperhitungkan | Saldo akhir |
|---|---|---|---|
| siswa reguler | 12.000.000 × 25,2 = 302.400.000 | (302.400.000) ÷ 36 = 8.400.000 | 3.600.000.000 + 302.400.000 − 8.400.000 = 3.894.000.000 |
| siswa beasiswa | 6.000.000 × 4 = 24.000.000 | (24.000.000) ÷ 36 = 666.666,67 | 150.000.000 + 24.000.000 − 666.666,67 = 173.333.333,33 |

### d. Bahan dan gas (K-24..K-28)

| Bahan | Pemakaian | Target stok | Pembelian | Pembelian Rp | Harga rata-rata | Pemakaian Rp | Saldo Rp |
|---|---|---|---|---|---|---|---|
| bahan katering | 10.296 | 10.355,0018 × 6 ÷ 31 = 2.004,193897 | 10.296 + 2.004,1939 − 2.500 = 9.800,193897 | × 13.000 = 127.402.520,66 | (32.500.000 + 127.402.520,66) ÷ 12.300,193897 = 13.000 | 133.848.000 | 26.054.520,66 |
| buku dan seragam | 57,6 | 14,48252 × 60 ÷ 31 = 28,030684 | 57,6 + 28,0307 − 40 = 45,630684 | × 820.000 = 37.417.160,77 | (32.800.000 + 37.417.160,77) ÷ 85,630684 = 820.000 | 47.232.000 | 22.985.160,77 |

Gas katering = 468 × 0,9 × 20.000 × 1,004 = 8.457.696.

### e. SDM (K-50..K-58)

Honor jam lebih per kursi = 10 × 60.000 ÷ 30 = 20.000. Honor borongan = (720 × 20.000 + 324 × 110.000) × 1 = 14.400.000 + 35.640.000 = **50.040.000**.

| Kelompok | Dasar upah | Gaji | Honor | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | THR dibayar | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 7.000.000 | 338.800.000 | 50.040.000 | 25.666.666,67 | 25.666.666,67 | 32.463.200 | 472.636.533,33 | 50.172.903,23 | 12.566.400 | 0 | 256.666.666,67 | 25.666.666,67 |
| TIDAK_LANGSUNG | 4.800.000 | 70.560.000 | 0 | 5.600.000 | 5.600.000 | 7.082.880 | 88.842.880 | 9.104.516,13 | 2.741.760 | 0 | 56.000.000 | 5.600.000 |
| STAF_PABRIK | 13.500.000 | 67.500.000 | 0 | 5.625.000 | 5.625.000 | 6.464.500 | 85.214.500 | 8.709.677,42 | 2.502.387,1 | 0 | 56.250.000 | 5.625.000 |
| JUAL | 7.000.000 | 21.000.000 | 0 | 1.750.000 | 1.750.000 | 2.213.400 | 26.713.400 | 2.709.677,42 | 856.800 | 0 | 17.500.000 | 1.750.000 |
| UMUM | 11.000.000 | 77.000.000 | 0 | 6.416.666,67 | 12.833.333,33 | 7.975.800 | 104.225.800 | 9.935.483,87 | 3.087.406,45 | 0 | 64.166.666,67 | 12.833.333,33 |

### f. Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)

| Aset | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|
| gedung sekolah dan asrama | 100.000.000 | 36.000.000.000 | 12.700.000.000 | 0 | 0 |
| perlengkapan kelas dan laboratorium | 47.916.666,67 | 4.800.000.000 | 3.047.916.666,67 | 0 | 0 |
| ruang kelas tambahan | 0 | 0 | 0 | 450.000.000 | 0 |
| kendaraan operasional | 3.437.500 | 380.000.000 | 193.437.500 | 0 | 0 |
| peralatan kantor | 5.000.000 | 240.000.000 | 155.000.000 | 0 | 0 |

Sewa: liabilitas 0 + 0 + bunga 0 − 0 = 0; aset hak guna 0 + 0 − 0 = 0. Biaya dibayar di muka: 16.000.000 + 96.000.000 − (1.333.333,33 + 8.000.000) = 102.666.666,67. Penyusutan total = 156.354.166,67 + 0 = **156.354.166,67**.

### g. Pool dan beban pokok (K-29..K-37)

| Pool | Bagian dasar | Variabel | Tetap | Tetap terserap | Ke kursi | Ke asrama | Mengikuti kegiatan |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 88.842.880 | 8.884.288 | 79.958.592 | 79.958.592 | 76.054.032,31 | 12.788.847,69 | 0 |
| staf operasi | 85.214.500 | 0 | 85.214.500 | 85.214.500 | 72.947.954,14 | 12.266.545,86 | 0 |
| penyusutan aset operasi | 147.916.666,67 | 0 | 147.916.666,67 | 147.916.666,67 | 57.567.567,57 | 90.349.099,1 | 0 |
| listrik fasilitas | 30.120.000 | 12.048.000 | 18.072.000 | 18.072.000 | 11.722.378,38 | 18.397.621,62 | 15.602.160 |
| air dan utilitas | 9.036.000 | 3.614.400 | 5.421.600 | 5.421.600 | 6.877.293,87 | 2.158.706,13 | 6.648.488 |
| pemeliharaan peralatan | 12.048.000 | 3.614.400 | 8.433.600 | 8.433.600 | 4.688.951,35 | 7.359.048,65 | 3.343.320 |
| pemeliharaan bangunan | 25.100.000 | 0 | 25.100.000 | 25.100.000 | 11.584.615,38 | 13.515.384,62 | 0 |
| kebersihan dan keamanan | 30.120.000 | 0 | 30.120.000 | 30.120.000 | 13.901.538,46 | 16.218.461,54 | 0 |
| keselamatan dan mutu | 6.024.000 | 0 | 6.024.000 | 6.024.000 | 4.584.862,58 | 1.439.137,42 | 0 |
| asuransi operasi | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Beban kapasitas menganggur = 406.260.958,67 × (1 − 1) = **0**.

| Jenis | Upah langsung | Alokasi pool | Mengikuti kegiatan | Beban pokok |
|---|---|---|---|---|
| kursi kelas | 472.636.533,33 × 4.032 ÷ 4.710 = 404.600.955,92 | 259.929.194,04 | 12.433.536 | 676.963.685,96 |
| tempat tidur asrama | 472.636.533,33 × 678 ÷ 4.710 = 68.035.577,41 | 174.492.852,63 | 13.160.432 | 255.688.862,04 |

Beban pokok kegiatan: ekstrakurikuler 0; katering 133.848.000 + 8.457.696 = 142.305.696; buku dan seragam 47.232.000. Beban pokok penjualan = 676.963.685,96 + 255.688.862,04 + 0 + 142.305.696 + 47.232.000 + 0 = **1.122.190.244**.

### h. Laba rugi (K-40..K-45, K-80..K-87, K-90, K-100)

| Golongan | Piutang | Cadangan |
|---|---|---|
| siswa reguler | (1.975.040.999,83 − 8.400.000) × 20 ÷ 31 = 1.268.800.645,05 | × 1% = 12.688.006,45 |
| siswa beasiswa | (116.419.500,08 − 666.666,67) × 45 ÷ 31 = 168.028.306,57 | × 0,5% = 840.141,53 |

Beban kerugian piutang = 13.528.147,98 − 13.325.000 = 203.147,98.

| Pos | Hitungan | Nilai |
|---|---|---|
| Pendapatan bersih |  | 2.091.460.499,92 |
| Beban pokok penjualan |  | 1.122.190.244 |
| Laba kotor |  | 969.270.255,92 |
| Beban penjualan | promosi 20.080.000 + SDM 26.713.400 + penyusutan 3.437.500 + piutang (203.147,98) + tes 6.000.000 | 56.434.047,98 |
| Beban umum | tunai 54.000.000 × indeks = 54.216.000 + SDM 104.225.800 + penyusutan 5.000.000 + imbalan 9.000.000 + amortisasi 9.333.333,33 + bersama 6.250.000 | 188.025.133,33 |
| Lain-lain | pelepasan 0 + lain 0 − provisi 15.000.000 | -15.000.000 |
| Laba usaha |  | 709.811.074,6 |
| EBITDA | 709.811.074,6 + 156.354.166,67 | 866.165.241,27 |
| Beban keuangan bersih | 12.000.000.000 × 10,5% ÷ 12 = 105.000.000 + rekening koran 0 + sewa 0 − 1.200.000 | 103.800.000 |
| Laba sebelum pajak |  | 606.011.074,6 |
| PPh tahun berjalan | (606.011.074,6 + 5.000.000) × 22% | 134.422.436,41 |
| Beban pajak kini | 134.422.436,41 − 0 | 134.422.436,41 |
| Pajak tangguhan | 8.500.000 − 9.000.000 | -500.000 |
| **Laba bersih** |  | **472.088.638,19** |
| Penghasilan komprehensif lain |  | 0 |
| Laba komprehensif |  | 472.088.638,19 |

### i. Modal kerja, arus kas, neraca (K-66, K-71, K-81..K-84, K-90..K-103)

| Pos | Hitungan | Nilai |
|---|---|---|
| Dasar pembelian non-bahan | umum 54.216.000 + overhead tunai 138.041.968 + gas 8.457.696 + promosi 20.080.000 + tes 6.000.000 | 226.795.664 |
| Utang usaha bahan | 164.819.681,43 × 30 ÷ 31 | 159.502.917,52 |
| Utang lain-lain | 226.795.664 × 25 ÷ 31 | 182.899.729,03 |
| Akrual | 200.715.664 × 6 ÷ 31 | 38.848.193,03 |
| Utang THR / gaji / BPJS / bonus |  | 450.583.333,33 / 80.632.258,06 / 21.754.753,55 / 51.475.000 |
| Imbalan kerja | 650.000.000 + 9.000.000 − 0 + 0 | 659.000.000 |
| Provisi | 25.000.000 + 15.000.000 − 0 | 40.000.000 |
| Utang PPh | 80.000.000 + 134.422.436,41 − 60.000.000 − 0 | 154.422.436,41 |
| PPN (keluaran, masukan, setoran, saldo) |  | 0 |
| Uang pangkal diterima di muka |  | 4.067.333.333,33 |
| **Liabilitas modal kerja** |  | 5.906.451.954,27 |
| **Aset modal kerja** | 1.436.828.951,63 − 13.528.147,98 + persediaan 49.039.681,43 + dibayar di muka 102.666.666,67 | 1.575.007.151,74 |

| Arus kas | Hitungan | Nilai |
|---|---|---|
| Operasi | 472.088.638,19 + 156.354.166,67 + (-500.000) − 0 − (92.032.151,74) + (563.135.857,27) − 0 | 1.099.046.510,38 |
| Investasi | 0 − 450.000.000 | -450.000.000 |
| Pendanaan | − 200.000.000 − pokok sewa 0 − dividen 0; revolver 0 | -200.000.000 |
| **Kas akhir** | 1.800.000.000 + (449.046.510,38) | **2.249.046.510,38** |
| Kas metode langsung (uji silang) |  | 2.249.046.510,38 |

| Neraca | Hitungan | Nilai |
|---|---|---|
| Jumlah aset | kas 2.249.046.510,38 + modal kerja 1.575.007.151,74 + aset tetap (41.420.000.000 − 16.096.354.166,67) + AdP 450.000.000 + hak guna 0 + pajak tangguhan 9.000.000 | 29.606.699.495,46 |
| Jumlah liabilitas | 5.906.451.954,27 + pinjaman 11.800.000.000 + sewa 0 | 17.706.451.954,27 |
| Ekuitas | 9.000.000.000 + saldo laba (2.428.158.903 + 472.088.638,19 − 0) + OCI (0) | 11.900.247.541,19 |
| Selisih |  | 0 |

### j. Pos memo (O.1)

Bagian SPP = 1.179.858.921,98 × 1.500.000 ÷ 1.833.333,33 + 52.755.602,05 × 1.500.000 ÷ 1.666.666,67 = **1.012.819.159,83**. Beban guru = upah langsung kursi kelas (tabel g) = **404.600.955,92**. Biaya per kursi tersedia = 1.122.190.244 ÷ 960 = **1.168.948,17**.

## 4. Februari 2027 (28 hari, indeks inflasi 1,007012, indeks upah 1,04)

### a. Siswa, kapasitas, terisi (K-20, K-21, K-21a)

| Golongan | Siswa lanjut | Siswa baru | Diminta | Kursi terisi | Kursi ditolak | Tempat tidur terisi |
|---|---|---|---|---|---|---|
| siswa reguler | 657 × (1 − 0,004) = 654,372 | 14 × 0,6 × 0,7 = 5,88 | 660,252 | 660,252 | 0 | 186 |
| siswa beasiswa | 63 × (1 − 0,002) = 62,874 | 2 × 0,5 × 1 = 1 | 63,874 | 63,874 | 0 | 36 |

Kapasitas: kursi 750, tempat tidur 240. Okupansi total = (724,126 + 222) ÷ 990 = **0,955682828**. Faktor serap = min(1; 0,955682828 ÷ 0,9) = **1**.

Jam orang: kursi 724,126 × 5,6 = 4.055,1056; asrama 222 × 3 = 666. Jam alat: 4.344,756 dan 6.660.

### b. Pendapatan (K-10..K-16)

| Jenis | Golongan | Terisi × tarif = kotor | Potongan | Neto |
|---|---|---|---|---|
| kursi kelas | siswa reguler | 660,252 × 1.833.333,33 = 1.210.462.000 | 2% = 24.209.240 | 1.186.252.760 |
| kursi kelas | siswa beasiswa | 63,874 × 1.666.666,67 = 106.456.666,67 | 50% = 53.228.333,33 | 53.228.333,33 |
| tempat tidur asrama | siswa reguler | 186 × 2.400.000 = 446.400.000 | 0% = 0 | 446.400.000 |
| tempat tidur asrama | siswa beasiswa | 36 × 1.200.000 = 43.200.000 | 0% = 0 | 43.200.000 |

| Kegiatan | Golongan | Volume | Pendapatan |
|---|---|---|---|
| ekstrakurikuler | siswa reguler | 660,252 × 0,45 = 297,1134 | × 250.000 = 74.278.350 |
| ekstrakurikuler | siswa beasiswa | 63,874 × 0,45 = 28,7433 | × 125.000 = 3.592.912,5 |
| katering | siswa reguler | 660,252 × 0,65 = 429,1638 | × 480.000 = 205.998.624 |
| katering | siswa beasiswa | 63,874 × 0,65 = 41,5181 | × 300.000 = 12.455.430 |
| buku dan seragam | siswa reguler | 660,252 × 0,02 = 13,20504 | × 1.150.000 = 15.185.796 |
| buku dan seragam | siswa beasiswa | 63,874 × 0,02 = 1,27748 | × 900.000 = 1.149.732 |

Pendapatan bersih = 1.928.115.530 + 113.626.407,83 = **2.041.741.937,83**.

### c. Uang pangkal diterima di muka (K-18)

| Golongan | Diterima | Diperhitungkan | Saldo akhir |
|---|---|---|---|
| siswa reguler | 12.000.000 × 5,88 = 70.560.000 | (302.400.000 + 70.560.000) ÷ 36 = 10.360.000 | 3.894.000.000 + 70.560.000 − 10.360.000 = 3.954.200.000 |
| siswa beasiswa | 6.000.000 × 1 = 6.000.000 | (24.000.000 + 6.000.000) ÷ 36 = 833.333,33 | 173.333.333,33 + 6.000.000 − 833.333,33 = 178.500.000 |

### d. Bahan dan gas (K-24..K-28)

| Bahan | Pemakaian | Target stok | Pembelian | Pembelian Rp | Harga rata-rata | Pemakaian Rp | Saldo Rp |
|---|---|---|---|---|---|---|---|
| bahan katering | 10.355,0018 | 10.373,6776 × 6 ÷ 28 = 2.222,930914 | 10.355,0018 + 2.222,9309 − 2.004,1939 = 10.573,738818 | × 13.500 = 142.745.474,04 | (26.054.520,66 + 142.745.474,04) ÷ 12.577,932714 = 13.420,328963 | 138.967.530,56 | 29.832.464,13 |
| buku dan seragam | 14,48252 | 14,50864 × 60 ÷ 28 = 31,089943 | 14,4825 + 31,0899 − 28,0307 = 17,541779 | × 820.000 = 14.384.258,77 | (22.985.160,77 + 14.384.258,77) ÷ 45,572463 = 820.000 | 11.875.666,4 | 25.493.753,14 |

Gas katering = 470,6819 × 0,9 × 20.000 × 1,007012 = 8.531.681,79.

### e. SDM (K-50..K-58)

Honor jam lebih per kursi = 12 × 60.000 ÷ 30 = 24.000. Honor borongan = (724,126 × 24.000 + 325,8567 × 110.000) × 1,04 = 18.074.184,96 + 37.278.006,48 = **55.352.191,44**.

| Kelompok | Dasar upah | Gaji | Honor | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | THR dibayar | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 7.280.000 | 352.352.000 | 55.352.191,44 | 26.693.333,33 | 26.693.333,33 | 33.761.728 | 494.852.586,11 | 58.243.455,92 | 14.469.312 | 0 | 283.360.000 | 52.360.000 |
| TIDAK_LANGSUNG | 4.992.000 | 73.382.400 | 0 | 5.824.000 | 5.824.000 | 7.366.195,2 | 92.396.595,2 | 10.483.200 | 3.156.940,8 | 0 | 61.824.000 | 11.424.000 |
| STAF_PABRIK | 14.040.000 | 70.200.000 | 0 | 5.850.000 | 5.850.000 | 6.587.080 | 88.487.080 | 10.028.571,43 | 2.823.034,29 | 0 | 62.100.000 | 11.475.000 |
| JUAL | 7.280.000 | 21.840.000 | 0 | 1.820.000 | 1.820.000 | 2.301.936 | 27.781.936 | 3.120.000 | 986.544 | 0 | 19.320.000 | 3.570.000 |
| UMUM | 11.440.000 | 80.080.000 | 0 | 6.673.333,33 | 13.346.666,67 | 8.238.832 | 108.338.832 | 11.440.000 | 3.530.928 | 0 | 70.840.000 | 26.180.000 |

### f. Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)

| Aset | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|
| gedung sekolah dan asrama | 100.000.000 | 36.000.000.000 | 12.800.000.000 | 0 | 0 |
| perlengkapan kelas dan laboratorium | 47.916.666,67 | 4.800.000.000 | 3.095.833.333,33 | 0 | 0 |
| ruang kelas tambahan | 1.875.000 | 450.000.000 | 1.875.000 | 0 | 0 |
| kendaraan operasional | 3.437.500 | 380.000.000 | 196.875.000 | 0 | 0 |
| peralatan kantor | 5.000.000 | 240.000.000 | 160.000.000 | 0 | 0 |

Sewa: liabilitas 0 + 300.381.495,82 + bunga 0 − 14.000.000 = 286.381.495,82; aset hak guna 0 + 300.381.495,82 − 12.515.895,66 = 287.865.600,16. Biaya dibayar di muka: 102.666.666,67 + 0 − (1.333.333,33 + 8.000.000) = 93.333.333,33. Penyusutan total = 158.229.166,67 + 12.515.895,66 = **170.745.062,33**.

### g. Pool dan beban pokok (K-29..K-37)

| Pool | Bagian dasar | Variabel | Tetap | Tetap terserap | Ke kursi | Ke asrama | Mengikuti kegiatan |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 92.396.595,2 | 9.239.659,52 | 83.156.935,68 | 83.156.935,68 | 79.362.332,12 | 13.034.263,08 | 0 |
| staf operasi | 88.487.080 | 0 | 88.487.080 | 88.487.080 | 76.004.326,96 | 12.482.753,04 | 0 |
| penyusutan aset operasi | 162.307.562,33 | 0 | 162.307.562,33 | 162.307.562,33 | 64.080.180,9 | 98.227.381,42 | 0 |
| listrik fasilitas | 30.210.360 | 12.084.144 | 18.126.216 | 18.126.216 | 11.927.265,16 | 18.283.094,84 | 15.514.689,89 |
| air dan utilitas | 9.063.108 | 3.625.243,2 | 5.437.864,8 | 5.437.864,8 | 6.936.530,8 | 2.126.577,2 | 6.669.321,65 |
| pemeliharaan peralatan | 12.084.144 | 3.625.243,2 | 8.458.900,8 | 8.458.900,8 | 4.770.906,07 | 7.313.237,93 | 3.324.576,4 |
| pemeliharaan bangunan | 25.175.300 | 0 | 25.175.300 | 25.175.300 | 11.875.141,51 | 13.300.158,49 | 0 |
| kebersihan dan keamanan | 30.210.360 | 0 | 30.210.360 | 30.210.360 | 14.250.169,81 | 15.960.190,19 | 0 |
| keselamatan dan mutu | 6.042.072 | 0 | 6.042.072 | 6.042.072 | 4.624.353,87 | 1.417.718,13 | 0 |
| asuransi operasi | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Beban kapasitas menganggur = 427.402.291,61 × (1 − 1) = **0**.

| Jenis | Upah langsung | Alokasi pool | Mengikuti kegiatan | Beban pokok |
|---|---|---|---|---|
| kursi kelas | 494.852.586,11 × 4.055,1056 ÷ 4.721,1056 = 425.044.399,15 | 273.831.207,21 | 12.542.301,43 | 711.417.907,79 |
| tempat tidur asrama | 494.852.586,11 × 666 ÷ 4.721,1056 = 69.808.186,95 | 182.145.374,32 | 12.966.286,51 | 264.919.847,78 |

Beban pokok kegiatan: ekstrakurikuler 0; katering 138.967.530,56 + 8.531.681,79 = 147.499.212,35; buku dan seragam 11.875.666,4. Beban pokok penjualan = 711.417.907,79 + 264.919.847,78 + 0 + 147.499.212,35 + 11.875.666,4 + 0 = **1.135.712.634,33**.

### h. Laba rugi (K-40..K-45, K-80..K-87, K-90, K-100)

| Golongan | Piutang | Cadangan |
|---|---|---|
| siswa reguler | (1.928.115.530 − 10.360.000) × 20 ÷ 28 = 1.369.825.378,57 | × 1% = 13.698.253,79 |
| siswa beasiswa | (113.626.407,83 − 833.333,33) × 45 ÷ 28 = 181.274.584,02 | × 0,5% = 906.372,92 |

Beban kerugian piutang = 14.604.626,71 − 13.528.147,98 = 1.076.478,72.

| Pos | Hitungan | Nilai |
|---|---|---|
| Pendapatan bersih |  | 2.041.741.937,83 |
| Beban pokok penjualan |  | 1.135.712.634,33 |
| Laba kotor |  | 906.029.303,51 |
| Beban penjualan | promosi 20.140.240 + SDM 27.781.936 + penyusutan 3.437.500 + piutang (1.076.478,72) + tes 6.000.000 | 58.436.154,72 |
| Beban umum | tunai 54.000.000 × indeks = 54.378.648 + SDM 108.338.832 + penyusutan 5.000.000 + imbalan 9.000.000 + amortisasi 9.333.333,33 + bersama 6.250.000 | 192.300.813,33 |
| Lain-lain | pelepasan 0 + lain 2.000.000 − provisi 0 | 2.000.000 |
| Laba usaha |  | 657.292.335,45 |
| EBITDA | 657.292.335,45 + 170.745.062,33 | 828.037.397,78 |
| Beban keuangan bersih | 11.800.000.000 × 10,5% ÷ 12 = 103.250.000 + rekening koran 0 + sewa 0 − 1.200.000 | 102.050.000 |
| Laba sebelum pajak |  | 555.242.335,45 |
| PPh tahun berjalan | (1.161.253.410,05 + 10.000.000) × 22% | 257.675.750,21 |
| Beban pajak kini | 257.675.750,21 − 134.422.436,41 | 123.253.313,8 |
| Pajak tangguhan | 9.000.000 − 9.500.000 | -500.000 |
| **Laba bersih** |  | **432.489.021,65** |
| Penghasilan komprehensif lain |  | 0 |
| Laba komprehensif |  | 432.489.021,65 |

### i. Modal kerja, arus kas, neraca (K-66, K-71, K-81..K-84, K-90..K-103)

| Pos | Hitungan | Nilai |
|---|---|---|
| Dasar pembelian non-bahan | umum 54.378.648 + overhead tunai 138.293.931,94 + gas 8.531.681,79 + promosi 20.140.240 + tes 6.000.000 | 227.344.501,73 |
| Utang usaha bahan | 157.129.732,81 × 30 ÷ 28 | 168.353.285,15 |
| Utang lain-lain | 227.344.501,73 × 25 ÷ 28 | 202.986.162,26 |
| Akrual | 201.204.261,73 × 6 ÷ 28 | 43.115.198,94 |
| Utang THR / gaji / BPJS / bonus |  | 497.444.000 / 93.315.227,35 / 24.966.759,09 / 105.009.000 |
| Imbalan kerja | 659.000.000 + 9.000.000 − 6.000.000 + 0 | 662.000.000 |
| Provisi | 40.000.000 + 0 − 0 | 40.000.000 |
| Utang PPh | 154.422.436,41 + 123.253.313,8 − 60.000.000 − 0 | 217.675.750,21 |
| PPN (keluaran, masukan, setoran, saldo) |  | 0 |
| Uang pangkal diterima di muka |  | 4.132.700.000 |
| **Liabilitas modal kerja** |  | 6.187.565.382,99 |
| **Aset modal kerja** | 1.551.099.962,59 − 14.604.626,71 + persediaan 55.326.217,27 + dibayar di muka 93.333.333,33 | 1.685.154.886,49 |

| Arus kas | Hitungan | Nilai |
|---|---|---|
| Operasi | 432.489.021,65 + 170.745.062,33 + (-500.000) − 0 − (110.147.734,75) + (281.113.428,72) − 0 | 773.699.777,95 |
| Investasi | 0 − 0 | 0 |
| Pendanaan | − 200.000.000 − pokok sewa 14.000.000 − dividen 0; revolver 0 | -214.000.000 |
| **Kas akhir** | 2.249.046.510,38 + (559.699.777,95) | **2.808.746.288,34** |
| Kas metode langsung (uji silang) |  | 2.808.746.288,34 |

| Neraca | Hitungan | Nilai |
|---|---|---|
| Jumlah aset | kas 2.808.746.288,34 + modal kerja 1.685.154.886,49 + aset tetap (41.870.000.000 − 16.254.583.333,33) + AdP 0 + hak guna 287.865.600,16 + pajak tangguhan 9.500.000 | 30.406.683.441,66 |
| Jumlah liabilitas | 6.187.565.382,99 + pinjaman 11.600.000.000 + sewa 286.381.495,82 | 18.073.946.878,82 |
| Ekuitas | 9.000.000.000 + saldo laba (2.900.247.541,19 + 432.489.021,65 − 0) + OCI (0) | 12.332.736.562,84 |
| Selisih |  | 0 |

### j. Pos memo (O.1)

Bagian SPP = 1.186.252.760 × 1.500.000 ÷ 1.833.333,33 + 53.228.333,33 × 1.500.000 ÷ 1.666.666,67 = **1.018.475.940**. Beban guru = upah langsung kursi kelas (tabel g) = **425.044.399,15**. Biaya per kursi tersedia = 1.135.712.634,33 ÷ 990 = **1.147.184,48**.

## 5. Maret 2027 (31 hari, indeks inflasi 1,01204706, indeks upah 1,04)

### a. Siswa, kapasitas, terisi (K-20, K-21, K-21a)

| Golongan | Siswa lanjut | Siswa baru | Diminta | Kursi terisi | Kursi ditolak | Tempat tidur terisi |
|---|---|---|---|---|---|---|
| siswa reguler | 660 × (1 − 0,004) = 657,36 | 10 × 0,6 × 0,7 = 4,2 | 661,56 | 661,56 | 0 | 118 |
| siswa beasiswa | 64 × (1 − 0,002) = 63,872 | 0 × 0,5 × 1 = 0 | 63,872 | 63,872 | 0 | 30 |

Kapasitas: kursi 750, tempat tidur 240. Okupansi total = (725,432 + 148) ÷ 990 = **0,882254545**. Faktor serap = min(1; 0,882254545 ÷ 0,9) = **0,980282828**.

Jam orang: kursi 725,432 × 5,6 = 4.062,4192; asrama 148 × 3 = 444. Jam alat: 4.352,592 dan 4.440.

### b. Pendapatan (K-10..K-16)

| Jenis | Golongan | Terisi × tarif = kotor | Potongan | Neto |
|---|---|---|---|---|
| kursi kelas | siswa reguler | 661,56 × 1.833.333,33 = 1.212.860.000 | 2% = 24.257.200 | 1.188.602.800 |
| kursi kelas | siswa beasiswa | 63,872 × 1.666.666,67 = 106.453.333,33 | 50% = 53.226.666,67 | 53.226.666,67 |
| tempat tidur asrama | siswa reguler | 118 × 2.400.000 = 283.200.000 | 0% = 0 | 283.200.000 |
| tempat tidur asrama | siswa beasiswa | 30 × 1.200.000 = 36.000.000 | 0% = 0 | 36.000.000 |

| Kegiatan | Golongan | Volume | Pendapatan |
|---|---|---|---|
| ekstrakurikuler | siswa reguler | 661,56 × 0,45 = 297,702 | × 250.000 = 74.425.500 |
| ekstrakurikuler | siswa beasiswa | 63,872 × 0,45 = 28,7424 | × 125.000 = 3.592.800 |
| katering | siswa reguler | 661,56 × 0,65 = 430,014 | × 480.000 = 206.406.720 |
| katering | siswa beasiswa | 63,872 × 0,65 = 41,5168 | × 300.000 = 12.455.040 |
| buku dan seragam | siswa reguler | 661,56 × 0,02 = 13,2312 | × 1.150.000 = 15.215.880 |
| buku dan seragam | siswa beasiswa | 63,872 × 0,02 = 1,27744 | × 900.000 = 1.149.696 |

Pendapatan bersih = 1.767.850.900 + 106.424.202,67 = **1.874.275.102,67**.

### c. Uang pangkal diterima di muka (K-18)

| Golongan | Diterima | Diperhitungkan | Saldo akhir |
|---|---|---|---|
| siswa reguler | 12.000.000 × 4,2 = 50.400.000 | (302.400.000 + 70.560.000 + 50.400.000) ÷ 36 = 11.760.000 | 3.954.200.000 + 50.400.000 − 11.760.000 = 3.992.840.000 |
| siswa beasiswa | 6.000.000 × 0 = 0 | (24.000.000 + 6.000.000 + 0) ÷ 36 = 833.333,33 | 178.500.000 + 0 − 833.333,33 = 177.666.666,67 |

### d. Bahan dan gas (K-24..K-28)

| Bahan | Pemakaian | Target stok | Pembelian | Pembelian Rp | Harga rata-rata | Pemakaian Rp | Saldo Rp |
|---|---|---|---|---|---|---|---|
| bahan katering | 10.373,6776 | 10.373,6776 × 6 ÷ 31 = 2.007,808568 | 10.373,6776 + 2.007,8086 − 2.222,9309 = 10.158,555253 | × 13.500 = 137.140.495,92 | (29.832.464,13 + 137.140.495,92) ÷ 12.381,486168 = 13.485,696126 | 139.896.263,83 | 27.076.696,22 |
| buku dan seragam | 14,50864 | 14,50864 × 60 ÷ 31 = 28,081239 | 14,5086 + 28,0812 − 31,0899 = 11,499936 | × 820.000 = 9.429.947,4 | (25.493.753,14 + 9.429.947,4) ÷ 42,589879 = 820.000 | 11.897.084,8 | 23.026.615,74 |

Gas katering = 471,5308 × 0,9 × 20.000 × 1,01204706 = 8.589.804,48.

### e. SDM (K-50..K-58)

Honor jam lebih per kursi = 14 × 60.000 ÷ 30 = 28.000. Honor borongan = (725,432 × 28.000 + 326,4444 × 110.000) × 1,04 = 21.124.579,84 + 37.345.239,36 = **58.469.819,2**.

| Kelompok | Dasar upah | Gaji | Honor | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | THR dibayar | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 7.280.000 | 352.352.000 | 58.469.819,2 | 26.693.333,33 | 26.693.333,33 | 33.761.728 | 497.970.213,87 | 53.009.266,99 | 13.069.056 | 310.053.333,33 | 0 | 79.053.333,33 |
| TIDAK_LANGSUNG | 4.992.000 | 73.382.400 | 0 | 5.824.000 | 5.824.000 | 7.366.195,2 | 92.396.595,2 | 9.468.696,77 | 2.851.430,4 | 67.648.000 | 0 | 17.248.000 |
| STAF_PABRIK | 14.040.000 | 70.200.000 | 0 | 5.850.000 | 5.850.000 | 6.587.080 | 88.487.080 | 9.058.064,52 | 2.549.837,42 | 67.950.000 | 0 | 17.325.000 |
| JUAL | 7.280.000 | 21.840.000 | 0 | 1.820.000 | 1.820.000 | 2.301.936 | 27.781.936 | 2.818.064,52 | 891.072 | 21.140.000 | 0 | 5.390.000 |
| UMUM | 11.440.000 | 80.080.000 | 0 | 6.673.333,33 | 13.346.666,67 | 8.238.832 | 108.338.832 | 10.332.903,23 | 3.189.225,29 | 77.513.333,33 | 0 | 39.526.666,67 |

### f. Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)

| Aset | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|
| gedung sekolah dan asrama | 100.000.000 | 36.000.000.000 | 12.900.000.000 | 0 | 0 |
| perlengkapan kelas dan laboratorium | 47.916.666,67 | 4.800.000.000 | 3.143.750.000 | 0 | 0 |
| ruang kelas tambahan | 1.875.000 | 450.000.000 | 3.750.000 | 0 | 0 |
| kendaraan operasional | 0 | 0 | 0 | 0 | 16.875.000 |
| peralatan kantor | 5.000.000 | 240.000.000 | 165.000.000 | 0 | 0 |

Sewa: liabilitas 286.381.495,82 + 0 + bunga 2.863.814,96 − 14.000.000 = 275.245.310,78; aset hak guna 287.865.600,16 + 0 − 12.515.895,66 = 275.349.704,5. Biaya dibayar di muka: 93.333.333,33 + 0 − (1.333.333,33 + 8.000.000) = 84.000.000. Penyusutan total = 154.791.666,67 + 12.515.895,66 = **167.307.562,33**.

### g. Pool dan beban pokok (K-29..K-37)

| Pool | Bagian dasar | Variabel | Tetap | Tetap terserap | Ke kursi | Ke asrama | Mengikuti kegiatan |
|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 92.396.595,2 | 9.239.659,52 | 83.156.935,68 | 81.517.316,1 | 81.815.042,93 | 8.941.932,69 | 0 |
| staf operasi | 88.487.080 | 0 | 88.487.080 | 86.742.365,05 | 78.195.976,36 | 8.546.388,69 | 0 |
| penyusutan aset operasi | 162.307.562,33 | 0 | 162.307.562,33 | 159.107.316,25 | 78.762.807,58 | 80.344.508,67 | 0 |
| listrik fasilitas | 30.361.411,8 | 12.144.564,72 | 18.216.847,08 | 17.857.662,38 | 14.851.986,04 | 15.150.241,06 | 12.457.923,64 |
| air dan utilitas | 9.108.423,54 | 3.643.369,42 | 5.465.054,12 | 5.357.298,71 | 7.475.536,37 | 1.525.131,76 | 6.187.680,01 |
| pemeliharaan peralatan | 12.144.564,72 | 3.643.369,42 | 8.501.195,3 | 8.333.575,78 | 5.928.940,62 | 6.048.004,58 | 2.669.555,07 |
| pemeliharaan bangunan | 25.301.176,5 | 0 | 25.301.176,5 | 24.802.308,86 | 11.699.202,29 | 13.103.106,57 | 0 |
| kebersihan dan keamanan | 30.361.411,8 | 0 | 30.361.411,8 | 29.762.770,63 | 14.039.042,75 | 15.723.727,88 | 0 |
| keselamatan dan mutu | 6.072.282,36 | 0 | 6.072.282,36 | 5.952.554,13 | 4.943.914,63 | 1.008.639,49 | 0 |
| asuransi operasi | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Beban kapasitas menganggur = 427.869.545,17 × (1 − 0,980282828) = **8.436.377,29**.

| Jenis | Upah langsung | Alokasi pool | Mengikuti kegiatan | Beban pokok |
|---|---|---|---|---|
| kursi kelas | 497.970.213,87 × 4.062,4192 ÷ 4.506,4192 = 448.907.140,69 | 297.712.449,57 | 12.627.746,75 | 759.247.337,01 |
| tempat tidur asrama | 497.970.213,87 × 444 ÷ 4.506,4192 = 49.063.073,17 | 150.391.681,38 | 8.687.411,96 | 208.142.166,52 |

Beban pokok kegiatan: ekstrakurikuler 0; katering 139.896.263,83 + 8.589.804,48 = 148.486.068,3; buku dan seragam 11.897.084,8. Beban pokok penjualan = 759.247.337,01 + 208.142.166,52 + 0 + 148.486.068,3 + 11.897.084,8 + 8.436.377,29 = **1.136.209.033,93**.

### h. Laba rugi (K-40..K-45, K-80..K-87, K-90, K-100)

| Golongan | Piutang | Cadangan |
|---|---|---|
| siswa reguler | (1.767.850.900 − 11.760.000) × 20 ÷ 31 = 1.132.961.870,97 | × 1% = 11.329.618,71 |
| siswa beasiswa | (106.424.202,67 − 833.333,33) × 45 ÷ 31 = 153.277.068,39 | × 0,5% = 766.385,34 |

Beban kerugian piutang = 12.096.004,05 − 14.604.626,71 = -2.508.622,65.

| Pos | Hitungan | Nilai |
|---|---|---|
| Pendapatan bersih |  | 1.874.275.102,67 |
| Beban pokok penjualan |  | 1.136.209.033,93 |
| Laba kotor |  | 738.066.068,73 |
| Beban penjualan | promosi 20.240.941,2 + SDM 27.781.936 + penyusutan 0 + piutang (-2.508.622,65) + tes 12.000.000 | 57.514.254,55 |
| Beban umum | tunai 54.000.000 × indeks = 54.650.541,24 + SDM 108.338.832 + penyusutan 5.000.000 + imbalan 9.000.000 + amortisasi 9.333.333,33 + bersama 6.250.000 | 192.572.706,57 |
| Lain-lain | pelepasan 16.875.000 + lain 0 − provisi 0 | 16.875.000 |
| Laba usaha |  | 504.854.107,61 |
| EBITDA | 504.854.107,61 + 167.307.562,33 | 672.161.669,94 |
| Beban keuangan bersih | 11.600.000.000 × 10,5% ÷ 12 = 101.500.000 + rekening koran 0 + sewa 2.863.814,96 − 1.200.000 | 103.163.814,96 |
| Laba sebelum pajak |  | 401.690.292,66 |
| PPh tahun berjalan | (1.562.943.702,71 + 15.000.000) × 22% | 347.147.614,6 |
| Beban pajak kini | 347.147.614,6 − 257.675.750,21 | 89.471.864,38 |
| Pajak tangguhan | 9.500.000 − 9.200.000 | 300.000 |
| **Laba bersih** |  | **311.918.428,27** |
| Penghasilan komprehensif lain |  | -5.000.000 |
| Laba komprehensif |  | 306.918.428,27 |

### i. Modal kerja, arus kas, neraca (K-66, K-71, K-81..K-84, K-90..K-103)

| Pos | Hitungan | Nilai |
|---|---|---|
| Dasar pembelian non-bahan | umum 54.650.541,24 + overhead tunai 134.664.429,44 + gas 8.589.804,48 + promosi 20.240.941,2 + tes 12.000.000 | 230.145.716,35 |
| Utang usaha bahan | 146.570.443,32 × 30 ÷ 31 | 141.842.364,5 |
| Utang lain-lain | 230.145.716,35 × 25 ÷ 31 | 185.601.384,16 |
| Akrual | 197.904.775,15 × 6 ÷ 31 | 38.304.150,03 |
| Utang THR / gaji / BPJS / bonus |  | 0 / 84.686.996,03 / 22.550.621,11 / 158.543.000 |
| Imbalan kerja | 662.000.000 + 9.000.000 − 0 + 5.000.000 | 676.000.000 |
| Provisi | 40.000.000 + 0 − 6.000.000 | 34.000.000 |
| Utang PPh | 217.675.750,21 + 89.471.864,38 − 60.000.000 − 70.000.000 | 177.147.614,6 |
| PPN (keluaran, masukan, setoran, saldo) |  | 0 |
| Uang pangkal diterima di muka |  | 4.170.506.666,67 |
| **Liabilitas modal kerja** |  | 5.689.182.797,09 |
| **Aset modal kerja** | 1.286.238.939,35 − 12.096.004,05 + persediaan 50.103.311,97 + dibayar di muka 84.000.000 | 1.408.246.247,27 |

| Arus kas | Hitungan | Nilai |
|---|---|---|
| Operasi | 311.918.428,27 + 167.307.562,33 + (300.000) − 16.875.000 − (-276.908.639,22) + (-498.382.585,91) − 5.000.000 | 236.177.043,91 |
| Investasi | 200.000.000 − 0 | 200.000.000 |
| Pendanaan | − 200.000.000 − pokok sewa 11.136.185,04 − dividen 1.000.000.000; revolver 0 | -1.211.136.185,04 |
| **Kas akhir** | 2.808.746.288,34 + (-774.959.141,13) | **2.033.787.147,21** |
| Kas metode langsung (uji silang) |  | 2.033.787.147,21 |

| Neraca | Hitungan | Nilai |
|---|---|---|
| Jumlah aset | kas 2.033.787.147,21 + modal kerja 1.408.246.247,27 + aset tetap (41.490.000.000 − 16.212.500.000) + AdP 0 + hak guna 275.349.704,5 + pajak tangguhan 9.200.000 | 29.004.083.098,98 |
| Jumlah liabilitas | 5.689.182.797,09 + pinjaman 11.400.000.000 + sewa 275.245.310,78 | 17.364.428.107,87 |
| Ekuitas | 9.000.000.000 + saldo laba (3.332.736.562,84 + 311.918.428,27 − 1.000.000.000) + OCI (-5.000.000) | 11.639.654.991,11 |
| Selisih |  | 0 |

### j. Pos memo (O.1)

Bagian SPP = 1.188.602.800 × 1.500.000 ÷ 1.833.333,33 + 53.226.666,67 × 1.500.000 ÷ 1.666.666,67 = **1.020.397.200**. Beban guru = upah langsung kursi kelas (tabel g) = **448.907.140,69**. Biaya per kursi tersedia = 1.136.209.033,93 ÷ 990 = **1.147.685,89**.

## 6. Pemeriksaan sendiri

57 identitas bernilai tepat nol dalam pecahan penuh: neraca pembuka dan tiap bulan, tb_awal lawan saldo_awal, kas tidak langsung lawan kas langsung, mutasi bahan dan uang pangkal, pool = alokasi + menganggur, upah langsung habis terbagi, dan laba sebelum pajak dihitung ulang menurut sifat biaya.

Baris `AKUN:` memakai debit positif dan kredit negatif; akun laba rugi kumulatif sejak Januari menurut tabel O.2.

## 7. Akun `HPP` (O.2)

Hanya pemakaian bahan dalam rupiah (K-24, K-27), debit dan kumulatif. Pemeriksaan silang: saldo pembuka persediaan + pembelian sejak Januari − saldo akhir persediaan.

| Bulan | Pemakaian bulan itu | Pemeriksaan silang | `HPP` kumulatif |
|---|---|---|---|
| Januari | 133.848.000 + 47.232.000 | 65.300.000 + 164.819.681,43 − 49.039.681,43 | 181.080.000 |
| Februari | 138.967.530,56 + 11.875.666,4 | 65.300.000 + 321.949.414,24 − 55.326.217,27 | 331.923.196,96 |
| Maret | 139.896.263,83 + 11.897.084,8 | 65.300.000 + 468.519.857,56 − 50.103.311,97 | 483.716.545,59 |

Kontrol TB, tepat nol di ketiga bulan: jumlah akun neraca; dan jumlah akun laba rugi + laba bersih kumulatif − `IDLE`. `KAPITALISASI_BUNGA` (akun baru, nol di ketiga bulan) tidak ditulis di `kunci.csv`.

