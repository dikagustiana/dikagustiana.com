# KUNCI OPS-69: penyiaran dan TV berbayar terpadu, dua engine E5 + E10 (REKAAN)

Dihitung buta dari `KONTRAK.md`, `KEBIJAKAN.md` OPS-69, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan `masukan/*.csv` yang sudah ditetapkan penyusun workbook (tidak diubah). Pola lapis umum dari contoh OPS-40 yang sudah cocok penuh. Tidak ada rumus registry, skrip mesin, isi paket, atau keluaran mesin yang dibaca. Semua angka adalah data rekaan.

Angka rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), hanya `kunci.csv` yang dibulatkan ke rupiah. Hitungan pendamping: `/home/claude/skenario_ops69/kunci/hitung.py`. Tafsiran atas kalimat kebijakan yang ambigu ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Satu entitas rekaan menjalankan dua usaha. **Stasiun (E5)** menjual detik slot iklan ke kanal agensi iklan dan sponsor (9.000 detik per hari, tarif neto Rp46.000 per detik, naik ke Rp48.000 di Maret, potongan agensi 15%, klaim spot tidak tayang 0,5%) dan paket lisensi hak siar ke kanal mitra lisensi (24 paket per bulan, Rp90 jt per paket, minimum kontrak 17 paket). Seperempat paket lisensi dipasok ke platform streaming sendiri dan dieliminasi. Stasiun memegang hak frekuensi (kewajiban konsesi baru Rp1,2 M di Januari, dibayar Maret), membayar royalti musik 1,75% dan bagi hasil pemilik hak 4% atas pendapatan neto, dan memegang pustaka konten (judul produksi sendiri dan judul lisensi pihak ketiga) yang diamortisasi menurut penayangan; judul lisensi diturunkan nilainya di Maret.

**Platform (E10)** menjual paket TV berbayar (62.000 pelanggan awal, ARPU Rp145.000 lalu Rp149.000 di Maret, film pay-per-view, dekoder bundel, biaya aktivasi, 35% prabayar) dan paket streaming (118.000 pelanggan awal, ARPU Rp49.000, 90% prabayar, kredit SLA di Februari). Platform menyewa 10 transponder (Rp420 jt per transponder per bulan), membeli dekoder impor dalam USD, memasang 60% dekoder di rumah pelanggan sebagai aset tetap, dan memikul 40% biaya bersama SDM dan penyusutan (stasiun 60%).

Februari: satu hari slot iklan tutup, pesanan iklan turun sehingga okupansi di bawah okupansi normal 70% dan timbul beban menganggur stasiun; paket lisensi ditagih minimum 17. Maret: dua paket lisensi tidak dapat dijual, kapasitas segmen platform naik sehingga utilisasi platform di bawah normal 80% dan timbul beban menganggur platform; THR dibayar; kendaraan dijual; peralatan siaran baru siap pakai; dividen Rp4 M. Gedung studio disewa mulai Februari (PSAK 116). Upah naik 4% di Februari. Tanpa skenario (L1.17 kosong). Kas tidak pernah di bawah kas minimum, jadi rekening koran tidak ditarik.

## 2. Angka masukan dalam bahasa biasa

### Kalender dan indeks (K-05, K-07)

| Bulan | Hari kalender | Hari libur | Inflasi | Indeks inflasi | Kenaikan upah | Indeks upah |
|---|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 0,4% | 1,004 | 0% | 1 |
| 2027-02 | 28 | 5 | 0,3% | 1,007012 | 4% | 1,04 |
| 2027-03 | 31 | 5 | 0,5% | 1,01204706 | 0% | 1,04 |

### Stasiun E5

| Butir | Januari | Februari | Maret |
|---|---|---|---|
| Detik iklan tersedia per hari × hari jual | 9.000 × 31 | 9.000 × 27 | 9.000 × 31 |
| Paket lisensi tersedia | 24 | 24 | 22 |
| Detik dipesan agensi | 205.000 | 150.000 | 228.000 |
| Paket dipesan mitra (minimum 17) | 18 | 16 | 20 |
| Tarif per detik / per paket | 46.000 / 90.000.000 | 46.000 / 90.000.000 | 48.000 / 90.000.000 |
| Pembayaran di muka agensi (masa 3 bulan) | 600.000.000 | 0 | 450.000.000 |
| Uang jaminan diterima / dikembalikan / dipotong | 150.000.000 / 0 / 0 | 0 / 0 / 10.000.000 | 0 / 50.000.000 / 0 |
| Kapitalisasi konten produksi sendiri / lisensi | 1.500.000.000 / 4.000.000.000 | 1.300.000.000 / 1.200.000.000 | 1.600.000.000 / 3.000.000.000 |
| Penayangan ÷ sisa penayangan (produksi / lisensi) | 40÷160 / 120÷600 | 38÷150 / 110÷560 | 42÷170 / 125÷640 |
| Sisa masa izin frekuensi (bulan) | 96 | 95 | 94 |
| Beban penjualan khusus agensi | 60.000.000 | 45.000.000 | 65.000.000 |

Lain-lain E5: jam orang 0,02 per detik dan 6 per paket; jam alat 0,004 per detik dan 2 per paket; listrik pemancar 0,3 kWh per detik × Rp1.450 × indeks; luas 0,2 per detik-harian dan 25 per paket; hari belum bernota agensi 6; porsi internal mitra lisensi 25%; akresi konsesi 8% setahun; nilai terpulihkan judul lisensi Maret Rp14,25 M. Pool tunai dasar (Rp jt): listrik 380, air 25, pemeliharaan alat 300, bangunan 110, kebersihan 85, mutu 70, asuransi 90; tarif pool: listrik Rp120.000 per jam alat, air Rp50 per unit terjual, pemeliharaan alat Rp60.000 per jam alat. Porsi variabel: upah tidak langsung 10%, listrik 30%, air 40%, pemeliharaan alat 30%.

### Platform E10

| Butir | Januari | Februari | Maret |
|---|---|---|---|
| Pelanggan baru TV / streaming | 2.400 / 9.000 | 1.900 / 7.500 | 2.600 / 11.000 |
| Churn TV / streaming | 1,8% / 4,5% | 1,8% / 5% | 1,8% / 4,2% |
| ARPU TV / streaming | 145.000 / 49.000 | 145.000 / 49.000 | 149.000 / 49.000 |
| Diskon TV / streaming | 3% / 8% | 3% / 6% | 3% / 10% |
| Harga dekoder USD × kurs 16.200 + Rp40.000 | 623.200 | 623.200 | 607.000 |
| Kapasitas segmen | 420.000 | 420.000 | 520.000 |
| Jam server TV / streaming | 3.000 / 21.000 | 2.800 / 19.500 | 3.100 / 23.000 |
| Volume paket lisensi dipasok | 4,5 | 4,25 | 5 |

Porsi pelanggan baru ditagih 50%; prabayar TV 35% (cakupan 30 hari, kedaluwarsa 1% saldo), streaming 90% (cakupan 20 hari); hari belum ditagih TV 10; pemakaian film 0,25 per pelanggan TV × Rp30.000; kredit SLA streaming Rp5 per menit di atas 45 menit (Februari 180 menit); dekoder 1 per pelanggan baru TV, 40% dijual bundel (bayar Rp300.000, komitmen Rp1.690.000, SSP dekoder Rp850.000, SSP layanan TV Rp1.740.000), 60% dipasang (Rp620.000, umur 60 bulan); hari stok dekoder 45; aktivasi Rp150.000; komisi Rp120.000 (TV) dan Rp15.000 (streaming); umur pelanggan 48 dan 20 bulan; komisi perpanjangan 2% × Rp40.000 (TV); pungutan 0,5% pendapatan kotor kanal TV, disetor 30 hari; garansi 2% pendapatan dekoder, 15% saldo diselesaikan per bulan; provisi kontrak merugi Rp120 jt (Februari), dipakai Rp40 jt (Maret); transponder 85% TV, 15% streaming; tiket 0,06 × Rp35.000 (TV) dan 0,02 × Rp20.000 (streaming); beban kapasitas 1 dan 2,5 per pelanggan; jam tenaga layanan 2.200 dan 1.800; jam operasi 4.000; pool dasar (Rp jt): pusat data 420, keamanan 150, pemeliharaan 200, asuransi 60; tarif pusat data Rp9.000 per jam server, pemeliharaan Rp800 per pelanggan; porsi variabel pusat data 40%, pemeliharaan 30%, upah tidak langsung 10%; perangkat lunak siap pakai Rp3,6 M diamortisasi 36 bulan dari saldo.

### Lapis umum

| Kelompok | Orang | Gaji pokok + tunjangan | Lembur | Faktor THR / bonus | Utang THR awal |
|---|---|---|---|---|---|
| LANGSUNG | 110 | 10.500.000 | 10% | 1 / 1 | 866.250.000 |
| TIDAK_LANGSUNG | 35 | 8.500.000 | 5% | 1 / 1 | 223.125.000 |
| STAF_PABRIK | 24 | 18.000.000 | 0% | 1 / 1 | 324.000.000 |
| JUAL | 30 | 15.000.000 | 0% | 1 / 1 | 337.500.000 |
| UMUM | 40 | 19.000.000 | 0% | 1 / 2 | 570.000.000 |

THR dibayar Maret; bonus Desember. BPJS: Kesehatan 4% (batas Rp12 jt), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas Rp10 jt). Hari gaji belum dibayar 4, BPJS 12, akrual 6. Imbalan kerja Rp40 jt per bulan, pesangon Rp60 jt (Februari), pengukuran kembali Rp20 jt (Maret). Beban umum dasar per bulan (Rp jt): sewa kantor 45, listrik dan air 18, profesional 120, ATK 8, TI 60, komunikasi 25, perjalanan 30, izin 35, asuransi 12, bank 6; biaya bersama grup Rp300 jt × 25%. Promosi dasar Rp1,1 M / 0,9 M / 1,3 M. Provisi umum dibentuk Rp150 jt (Februari), dipakai Rp50 jt (Maret). Lain-lain Rp25 jt (Maret). Pendapatan bunga Rp15 jt per bulan.

| Aset | Tujuan | Umur | Nilai sisa | Perolehan | Harga awal | Akum awal | Peristiwa |
|---|---|---|---|---|---|---|---|
| menara dan pemancar | PABRIK | 180 | 1.500.000.000 | 2021-01 | 36.000.000.000 | 13.000.000.000 | - |
| peralatan studio dan master control | PABRIK | 84 | 600.000.000 | 2023-07 | 18.000.000.000 | 7.000.000.000 | - |
| peralatan siaran baru | PABRIK | 84 | 200.000.000 | - | 0 | 0 | capex 1.800 jt Jan + 900 jt Feb, siap Maret |
| kendaraan operasional | JUAL | 96 | 150.000.000 | 2023-01 | 1.200.000.000 | 600.000.000 | dijual Maret Rp700 jt |
| peralatan kantor | UMUM | 48 | 0 | 2025-01 | 900.000.000 | 450.000.000 | - |

Sewa gedung studio mulai Februari 36 bulan, Rp90 jt di muka per bulan, diskonto 12%: nilai kini = 2.736.772.207,89. Biaya dibayar di muka: saldo awal Rp150 jt ÷ 12 dan pembayaran Rp600 jt (Januari) ÷ 12. Kredit investasi Rp30 M, 9,5%, angsuran Rp500 jt; rekening koran plafon Rp15 M, 11%; kas minimum Rp4 M. PPN 11%, kena PPN 100% semua kanal, PPN masukan dapat dikreditkan 90%; PPh 22%, koreksi Rp40 jt per bulan, PPh 25 Rp900 jt per bulan, PPh 29 Rp900 jt (Maret); saldo pajak tangguhan 420 / 440 / 455 jt. DSO: agensi 60, mitra 45, TV 20, streaming 7; cadangan 2%, 1%, 3%, 0,5%; DPO bahan dan lain 30.

## 3. Langkah hitung per bulan

### Januari 2027 (hari 31, indeks inflasi 1,004, indeks upah 1)

**E5 kapasitas dan pendapatan (K-20..K-22, K-10..K-16)**
- Kapasitas detik = 9.000 × 31 × 1 = 279.000; paket = 24 × 31 × 1/31 = 24.
- Terjual detik 205.000, paket 18 (permintaan ≤ kapasitas). Ditagih paket = max(18; 17) = 18.
- Okupansi total = (205.000 + 18) ÷ (279.000 + 24) = 0,73476834; faktor serap = min(1; ÷ 0,7) = 1.
- Detik: kotor 205.000 × 46.000 = 9.430.000.000,00; potongan 15% = 1.414.500.000,00; klaim 0,5% × (8.015.500.000,00) = 40.077.500,00; neto = **7.975.422.500,00**.
- Paket: 18 × 90.000.000 = neto **1.620.000.000,00**; penjualan internal = 25% × 1.620.000.000,00 = **405.000.000,00** = biaya pasokan E10 4,5 × 90.000.000.
- Di muka agensi: terima 600.000.000,00, diperhitungkan 200.000.000,00, saldo 900.000.000,00 + 600.000.000,00 − 200.000.000,00 = **1.300.000.000,00**. Uang jaminan saldo **550.000.000,00**. Aset kontrak = 7.975.422.500,00 × 6 ÷ 31 = **1.543.630.161,29**.

**E5 hak, konsesi, bagi hasil, konten (K-25..K-28b)**
- Hak frekuensi: amortisasi = (9.600.000.000,00 + 1.200.000.000,00) ÷ 96 = **112.500.000,00**; saldo **10.687.500.000,00**.
- Liabilitas konsesi: 0,00 + 1.200.000.000,00 + akresi 0,00 − bayar 0,00 = **1.200.000.000,00**.
- Bagi hasil: dasar 9.595.422.500,00; royalti 1,75% = **167.919.893,75**, pemilik hak 4% = **383.816.900,00** (setoran = saldo bulan lalu 405.000.000,00).
- Konten judul produksi sendiri: amortisasi = (6.000.000.000,00 + 1.500.000.000,00) × min(1; 40 ÷ 160) = **1.875.000.000,00**; saldo **5.625.000.000,00**.
- Konten judul lisensi pihak ketiga: amortisasi = (18.000.000.000,00 + 4.000.000.000,00) × min(1; 120 ÷ 600) = **4.400.000.000,00**; saldo **17.600.000.000,00**.

**E5 pool dan beban pokok (K-28..K-37)**
- Jam orang: detik 4100, paket 108; jam alat: detik 820, paket 36. Energi langsung detik = 205.000 × 0,3 × 1.450 × indeks = **89.531.700,00**.

| Pool E5 | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Ke detik | Ke paket |
|---|---|---|---|---|---|---|
| upah tidak langsung siaran | 235.988.900,00 | 23.598.890,00 | 212.390.010,00 | 212.390.010,00 | 229.932.150,67 | 6.056.749,33 |
| gaji staf siaran | 323.959.680,00 | 0,00 | 323.959.680,00 | 323.959.680,00 | 315.645.125,48 | 8.314.554,52 |
| penyusutan peralatan siaran | 239.285.714,29 | 0,00 | 239.285.714,29 | 239.285.714,29 | 229.222.296,40 | 10.063.417,89 |
| listrik pemancar | 381.520.000,00 | 114.456.000,00 | 267.064.000,00 | 267.064.000,00 | 365.474.766,36 | 16.045.233,64 |
| air fasilitas siaran | 25.100.000,00 | 10.040.000,00 | 15.060.000,00 | 15.060.000,00 | 25.097.796,29 | 2.203,71 |
| pemeliharaan peralatan siaran | 301.200.000,00 | 90.360.000,00 | 210.840.000,00 | 210.840.000,00 | 288.532.710,28 | 12.667.289,72 |
| pemeliharaan bangunan studio | 110.440.000,00 | 0,00 | 110.440.000,00 | 110.440.000,00 | 82.830.000,00 | 27.610.000,00 |
| kebersihan dan keamanan studio | 85.340.000,00 | 0,00 | 85.340.000,00 | 85.340.000,00 | 64.005.000,00 | 21.335.000,00 |
| kepatuhan dan mutu siaran | 70.280.000,00 | 0,00 | 70.280.000,00 | 70.280.000,00 | 70.273.829,61 | 6.170,39 |
| asuransi siaran | 90.360.000,00 | 0,00 | 90.360.000,00 | 90.360.000,00 | 86.559.813,08 | 3.800.186,92 |

Bagian mengikuti kegiatan: listrik 103.130.880,00, air 10.291.903,60, pemeliharaan alat 51.565.440,00; ke detik 158.481.400,00, ke paket 6.506.823,60. Beban menganggur E5 = **0,00**. Upah langsung = SDM LANGSUNG 1.583.637.000,00 × 60% menurut jam orang: detik 925.795.394,49, paket 24.386.805,51.
- Overhead tipe: detik **1.916.054.888,16**, paket **112.407.629,72**. Beban pokok tipe: detik 925.795.394,49 + 89.531.700,00 + 1.916.054.888,16 = **2.931.381.982,65**; paket **136.794.435,24**.
- Beban pokok E5 = 3.068.176.417,89 + menganggur 0,00 + amortisasi hak 112.500.000,00 + bagi hasil 551.736.793,75 + konten 6.275.000.000,00 + penurunan 0,00 = **10.007.413.211,64**.

**E10 pelanggan dan pendapatan (K-211..K-224)**
- paket TV berbayar: berhenti 62000 × churn = 1116; akhir 63284; ditagih 62000 − 1116 + 2400 × 0,5 = **62084**. Tetap 9.002.180.000,00; pemakaian 465.630.000,00; diskon 284.034.300,00; SLA 0,00; realisasi bundel 50.000.000,00; berulang **9.133.775.700,00**.
  Perangkat 626.965.250,97 (960 dekoder × 653.088,80); aktivasi 5.416.666,67; kedaluwarsa 10.500.000,00; neto **9.776.657.617,63**. Prabayar: diakui 3.196.821.495,00, target 3.093.698.220,97, kas diterima **5.251.019.715,97**, saldo **3.093.698.220,97**. Pascabayar 5.936.954.205,00; belum ditagih **1.915.146.517,74**; tagihan terbit = 9.776.657.617,63 − 3.196.821.495,00 − 10.500.000,00 − (15.146.517,74) + (354.583.333,33) − (288.965.250,97) = **6.619.807.687,26**.
  Aset bundel **2.688.965.250,97**; aktivasi ditangguhkan **614.583.333,33**; komisi dikapitalisasi 288.000.000,00, amortisasi 87.500.000,00, aset **4.400.500.000,00**; perpanjangan 49.600.000,00; pungutan **50.553.459,59**.
- paket layanan streaming: berhenti 118000 × churn = 5310; akhir 121690; ditagih 118000 − 5310 + 9000 × 0,5 = **117190**. Tetap 5.742.310.000,00; pemakaian 0,00; diskon 459.384.800,00; SLA 0,00; realisasi bundel 0,00; berulang **5.282.925.200,00**.
  Perangkat 0,00 (0 dekoder × 0,00); aktivasi 0,00; kedaluwarsa 0,00; neto **5.282.925.200,00**. Prabayar: diakui 4.754.632.680,00, target 3.067.504.954,84, kas diterima **4.672.137.634,84**, saldo **3.067.504.954,84**. Pascabayar 528.292.520,00; belum ditagih **0,00**; tagihan terbit = 5.282.925.200,00 − 4.754.632.680,00 − 0,00 − (0,00) + (0,00) − (0,00) = **528.292.520,00**.
  Aset bundel **0,00**; aktivasi ditangguhkan **0,00**; komisi dikapitalisasi 135.000.000,00, amortisasi 45.000.000,00, aset **990.000.000,00**; perpanjangan 0,00; pungutan **0,00**.
- Utang pungutan = 50.553.459,59 × 30 ÷ 31 = **48.922.702,83**. Garansi: beban 12.539.305,02, klaim 12.000.000,00, saldo **80.539.305,02**; provisi kontrak merugi 0,00.
- Dekoder: kebutuhan 2400, dijual 960, dipasang 1440; target = 760 × 45 ÷ 31 = 1103,225806; beli = 960 + 1103,225806 − 1600 = 463,225806 × 623.200 = 288.682.322,58; rata-rata (992.000.000,00 + 288.682.322,58) ÷ (1600 + 463,225806) = 620.718,45; beban pokok **595.889.711,07**; persediaan **684.792.611,51**. Pengadaan dipasang 892.800.000,00; penyusutan 18.000.000.000,00 ÷ 60 = 300.000.000,00; nilai buku **18.592.800.000,00**.

**E10 biaya, pool, beban pokok (K-229..K-237)**
- Sewa transponder: TV 3.570.000.000,00, streaming 630.000.000,00; dukungan TV 130.897.905,60, streaming 47.063.504,00. Beban segmen 355059 ÷ 420.000 = 0,84537857; faktor serap = min(1; ÷ 0,8) = **1**.

| Pool E10 | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Ke TV | Ke streaming |
|---|---|---|---|---|---|---|
| biaya SDM operasi platform | 633.454.800,00 | 0,00 | 633.454.800,00 | 633.454.800,00 | 348.400.140,00 | 285.054.660,00 |
| upah tidak langsung platform | 157.325.933,33 | 15.732.593,33 | 141.593.340,00 | 141.593.340,00 | 86.529.263,33 | 70.796.670,00 |
| gaji staf platform | 215.973.120,00 | 0,00 | 215.973.120,00 | 215.973.120,00 | 118.785.216,00 | 97.187.904,00 |
| penyusutan fasilitas platform | 159.523.809,52 | 0,00 | 159.523.809,52 | 159.523.809,52 | 19.940.476,19 | 139.583.333,33 |
| pusat data dan distribusi digital | 421.680.000,00 | 168.672.000,00 | 253.008.000,00 | 253.008.000,00 | 52.710.000,00 | 368.970.000,00 |
| keamanan siber | 150.600.000,00 | 0,00 | 150.600.000,00 | 150.600.000,00 | 82.830.000,00 | 67.770.000,00 |
| pemeliharaan platform | 200.800.000,00 | 60.240.000,00 | 140.560.000,00 | 140.560.000,00 | 69.538.623,56 | 131.261.376,44 |
| asuransi platform | 60.240.000,00 | 0,00 | 60.240.000,00 | 60.240.000,00 | 7.530.000,00 | 52.710.000,00 |

Bagian mengikuti kegiatan: pusat data 216.864.000,00, pemeliharaan 143.992.876,80; ke TV 76.973.868,80, ke streaming 283.883.008,00. Overhead TV **863.237.587,88**, streaming **1.497.216.951,77**; menganggur E10 **0,00**.
- Beban pokok langsung: TV **4.627.228.258,09**, streaming **2.174.280.455,77**. Beban pokok E10 = 6.801.508.713,86 + dekoder 595.889.711,07 + pasokan 405.000.000,00 + amortisasi PL 100.000.000,00 + penyusutan dekoder 300.000.000,00 + menganggur 0,00 + kontrak merugi 0,00 = **8.202.398.424,93**.

**Laba rugi (K-100, K-242)**
- Pendapatan bersih = E5 9.595.422.500,00 + E10 15.059.582.817,63 − internal 405.000.000,00 = **24.250.005.317,63**.
- Beban pokok = 10.007.413.211,64 + 8.202.398.424,93 − 405.000.000,00 = **17.804.811.636,57**; laba kotor **6.445.193.681,06**.
- Beban penjualan = promosi 1.104.400.000,00 + SDM JUAL 565.830.000,00 + penyusutan JUAL 10.937.500,00 + kerugian piutang 12.800.688,84 + penjualan khusus 60.000.000,00 + amortisasi komisi 132.500.000,00 + komisi perpanjangan 49.600.000,00 = **1.936.068.188,84**.
- Beban umum = beban tunai 360.436.000,00 + SDM UMUM 1.011.704.000,00 + penyusutan UMUM 18.750.000,00 + imbalan 40.000.000,00 + amortisasi dibayar di muka 62.500.000,00 + biaya bersama 75.000.000,00 = **1.568.390.000,00**.
- Lain-lain = laba pelepasan 0,00 + input 0,00 + jaminan dipotong 0,00 − provisi 0,00 = **0,00**. Laba usaha **2.940.735.492,22**.
- Penyusutan total = register 428.497.023,81 + hak guna 0,00 + hak frekuensi 112.500.000,00 + PL 100.000.000,00 + dekoder 300.000.000,00 = **940.997.023,81**; EBITDA **3.881.732.516,03**.
- Keuangan = bunga KI 237.500.000,00 + RK 0,00 + sewa 0,00 + akresi 0,00 − bunga 15.000.000,00 = **222.500.000,00**; laba sebelum pajak **2.718.235.492,22**.
- PPh tahun berjalan = (2.718.235.492,22 + 40.000.000,00) × 22% = 606.811.808,29; beban bulan ini **606.811.808,29**; tangguhan 400.000.000,00 − 420.000.000,00 = -20.000.000,00; laba bersih **2.131.423.683,93**; OCI 0,00.

**Pajak dan modal kerja (K-80..K-96)**
- Dasar PPN keluaran per kanal: agensi iklan dan sponsor 8.375.422.500,00; mitra lisensi dan distributor hak 1.215.000.000,00; langganan TV berbayar 11.870.827.403,23; langganan layanan streaming 5.200.430.154,84; PPN keluaran **2.932.784.806,39**.
- PPN masukan = (pembelian dekoder 288.682.322,58 + non-bahan 8.465.334.210,00 + capex 1.800.000.000,00 + konten dan dekoder dipasang 6.392.800.000,00) × 11% × 90% = **1.677.734.836,73**; setoran 1.400.000.000,00; saldo PPN 1.400.000.000,00 + 2.932.784.806,39 − 1.677.734.836,73 − 1.400.000.000,00 = **1.255.049.969,66**. Utang PPh 900.000.000,00 + 606.811.808,29 − 900.000.000,00 − 0,00 = **606.811.808,29**.
- Piutang (dasar × 1,11 × DSO ÷ 31): agensi iklan dan sponsor 7.775.422.500,00 → 16.704.617.370,97; mitra lisensi dan distributor hak 1.215.000.000,00 → 1.957.717.741,94; langganan TV berbayar 6.619.807.687,26 → 4.740.636.472,81; langganan layanan streaming 528.292.520,00 → 132.413.963,88.
- Utang bahan 307.027.618,56; utang lain 9.003.292.545,28; akrual = (360.436.000,00 + 6.890.898.210,00) × 6 ÷ 31 = 1.403.484.040,65; utang gaji 416.112.903,23; BPJS 112.436.245,16; THR 2.578.750.000,00; imbalan 4.040.000.000,00; provisi 200.000.000,00.
- Aset modal kerja = piutang − cadangan 23.038.834.860,76 + persediaan 684.792.611,51 + aset operasi E5 24.768.630.161,29 + E10 9.994.611.768,71 + dibayar di muka 687.500.000,00 = **59.174.369.402,26**.
- Liabilitas modal kerja = lapis umum 20.244.173.464,16 + liabilitas operasi E5 3.601.736.793,75 + E10 6.905.248.516,99 = **30.751.158.774,90**.

**Arus kas dan neraca (K-102, K-103)**
- Operasi = 2.131.423.683,93 + 940.997.023,81 + -20.000.000,00 − 0,00 − (59.174.369.402,26 − 58.808.250.000,00) + (30.751.158.774,90 − 21.141.931.128,00) − 0,00 = **12.295.528.952,37**.
- Investasi = 0,00 − capex 1.800.000.000,00 − hak 1.200.000.000,00 − dekoder dipasang 892.800.000,00 = **-3.892.800.000,00**. Pendanaan = −500.000.000,00 − pokok sewa 0,00 − dividen 0,00 = **-500.000.000,00** (rekening koran 0,00).
- Kas = 9.000.000.000,00 + 7.902.728.952,37 = **16.902.728.952,37** (silang metode langsung: 16.902.728.952,37).
- Aset **145.698.901.330,83** = liabilitas **60.251.158.774,90** + ekuitas **85.447.742.555,93** (saldo laba 35.447.742.555,93).

### Februari 2027 (hari 28, indeks inflasi 1,007012, indeks upah 1,04)

**E5 kapasitas dan pendapatan (K-20..K-22, K-10..K-16)**
- Kapasitas detik = 9.000 × 27 × 1 = 243.000; paket = 24 × 28 × 1/28 = 24.
- Terjual detik 150.000, paket 16 (permintaan ≤ kapasitas). Ditagih paket = max(16; 17) = 17.
- Okupansi total = (150.000 + 16) ÷ (243.000 + 24) = 0,61728883; faktor serap = min(1; ÷ 0,7) = 0,88184118.
- Detik: kotor 150.000 × 46.000 = 6.900.000.000,00; potongan 15% = 1.035.000.000,00; klaim 0,5% × (5.865.000.000,00) = 29.325.000,00; neto = **5.835.675.000,00**.
- Paket: 17 × 90.000.000 = neto **1.530.000.000,00**; penjualan internal = 25% × 1.530.000.000,00 = **382.500.000,00** = biaya pasokan E10 4,25 × 90.000.000.
- Di muka agensi: terima 0,00, diperhitungkan 200.000.000,00, saldo 1.300.000.000,00 + 0,00 − 200.000.000,00 = **1.100.000.000,00**. Uang jaminan saldo **540.000.000,00**. Aset kontrak = 5.835.675.000,00 × 6 ÷ 28 = **1.250.501.785,71**.

**E5 hak, konsesi, bagi hasil, konten (K-25..K-28b)**
- Hak frekuensi: amortisasi = (10.687.500.000,00 + 0,00) ÷ 95 = **112.500.000,00**; saldo **10.575.000.000,00**.
- Liabilitas konsesi: 1.200.000.000,00 + 0,00 + akresi 8.000.000,00 − bayar 0,00 = **1.208.000.000,00**.
- Bagi hasil: dasar 7.365.675.000,00; royalti 1,75% = **128.899.312,50**, pemilik hak 4% = **294.627.000,00** (setoran = saldo bulan lalu 551.736.793,75).
- Konten judul produksi sendiri: amortisasi = (5.625.000.000,00 + 1.300.000.000,00) × min(1; 38 ÷ 150) = **1.754.333.333,33**; saldo **5.170.666.666,67**.
- Konten judul lisensi pihak ketiga: amortisasi = (17.600.000.000,00 + 1.200.000.000,00) × min(1; 110 ÷ 560) = **3.692.857.142,86**; saldo **15.107.142.857,14**.

**E5 pool dan beban pokok (K-28..K-37)**
- Jam orang: detik 3000, paket 96; jam alat: detik 600, paket 32. Energi langsung detik = 150.000 × 0,3 × 1.450 × indeks = **65.707.533,00**.

| Pool E5 | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Ke detik | Ke paket |
|---|---|---|---|---|---|---|
| upah tidak langsung siaran | 245.428.456,00 | 24.542.845,60 | 220.885.610,40 | 194.786.027,77 | 212.527.978,08 | 6.800.895,30 |
| gaji staf siaran | 336.526.387,20 | 0,00 | 336.526.387,20 | 296.762.827,08 | 287.560.878,96 | 9.201.948,13 |
| penyusutan peralatan siaran | 284.898.584,42 | 0,00 | 284.898.584,42 | 251.235.304,45 | 238.514.529,54 | 12.720.774,91 |
| listrik pemancar | 382.664.560,00 | 114.799.368,00 | 267.865.192,00 | 236.214.557,55 | 333.241.068,56 | 17.772.856,99 |
| air fasilitas siaran | 25.175.300,00 | 10.070.120,00 | 15.105.180,00 | 13.320.369,79 | 23.387.995,07 | 2.494,72 |
| pemeliharaan peralatan siaran | 302.103.600,00 | 90.631.080,00 | 211.472.520,00 | 186.485.177,01 | 263.085.054,12 | 14.031.202,89 |
| pemeliharaan bangunan studio | 110.771.320,00 | 0,00 | 110.771.320,00 | 97.682.711,77 | 73.262.033,83 | 24.420.677,94 |
| kebersihan dan keamanan studio | 85.596.020,00 | 0,00 | 85.596.020,00 | 75.482.095,46 | 56.611.571,59 | 18.870.523,86 |
| kepatuhan dan mutu siaran | 70.490.840,00 | 0,00 | 70.490.840,00 | 62.161.725,67 | 62.155.095,79 | 6.629,88 |
| asuransi siaran | 90.631.080,00 | 0,00 | 90.631.080,00 | 79.922.218,72 | 75.875.524,10 | 4.046.694,62 |

Bagian mengikuti kegiatan: listrik 76.371.790,08, air 7.553.395,61, pemeliharaan alat 38.185.895,04; ke detik 116.309.886,00, ke paket 5.801.194,73. Beban menganggur E5 = **200.189.718,76**. Upah langsung = SDM LANGSUNG 1.646.102.480,00 × 60% menurut jam orang: detik 957.036.325,58, paket 30.625.162,42.
- Overhead tipe: detik **1.742.531.615,63**, paket **113.675.893,96**. Beban pokok tipe: detik 957.036.325,58 + 65.707.533,00 + 1.742.531.615,63 = **2.765.275.474,21**; paket **144.301.056,38**.
- Beban pokok E5 = 2.909.576.530,59 + menganggur 200.189.718,76 + amortisasi hak 112.500.000,00 + bagi hasil 423.526.312,50 + konten 5.447.190.476,19 + penurunan 0,00 = **9.092.983.038,04**.

**E10 pelanggan dan pendapatan (K-211..K-224)**
- paket TV berbayar: berhenti 63284 × churn = 1139,112; akhir 64044,888; ditagih 63284 − 1139,112 + 1900 × 0,5 = **63094,888**. Tetap 9.148.758.760,00; pemakaian 473.211.660,00; diskon 288.659.112,60; SLA 0,00; realisasi bundel 56.020.109,40; berulang **9.277.291.198,00**.
  Perangkat 496.347.490,35 (760 dekoder × 653.088,80); aktivasi 12.803.819,44; kedaluwarsa 30.936.982,21; neto **9.817.379.490,01**. Prabayar: diakui 3.247.051.919,30, target 3.478.984.199,25, kas diterima **3.663.274.879,80**, saldo **3.478.984.199,25**. Pascabayar 6.030.239.278,70; belum ditagih **2.153.656.885,25**; tagihan terbit = 9.817.379.490,01 − 3.247.051.919,30 − 30.936.982,21 − (238.510.367,51) + (272.196.180,56) − (212.327.380,95) = **6.360.749.020,59**.
  Aset bundel **2.901.292.631,92**; aktivasi ditangguhkan **886.779.513,89**; komisi dikapitalisasi 228.000.000,00, amortisasi 91.677.083,33, aset **4.536.822.916,67**; perpanjangan 50.627.200,00; pungutan **50.810.293,56**.
- paket layanan streaming: berhenti 121690 × churn = 6084,5; akhir 123105,5; ditagih 121690 − 6084,5 + 7500 × 0,5 = **119355,5**. Tetap 5.848.419.500,00; pemakaian 0,00; diskon 350.905.170,00; SLA 80.564.962,50; realisasi bundel 0,00; berulang **5.416.949.367,50**.
  Perangkat 0,00 (0 dekoder × 0,00); aktivasi 0,00; kedaluwarsa 0,00; neto **5.416.949.367,50**. Prabayar: diakui 4.875.254.430,75, target 3.482.324.593,39, kas diterima **5.290.074.069,30**, saldo **3.482.324.593,39**. Pascabayar 541.694.936,75; belum ditagih **0,00**; tagihan terbit = 5.416.949.367,50 − 4.875.254.430,75 − 0,00 − (0,00) + (0,00) − (0,00) = **541.694.936,75**.
  Aset bundel **0,00**; aktivasi ditangguhkan **0,00**; komisi dikapitalisasi 112.500.000,00, amortisasi 49.500.000,00, aset **1.053.000.000,00**; perpanjangan 0,00; pungutan **0,00**.
- Utang pungutan = 50.810.293,56 × 30 ÷ 28 = **54.439.600,24**. Garansi: beban 9.926.949,81, klaim 12.080.895,75, saldo **78.385.359,07**; provisi kontrak merugi 120.000.000,00.
- Dekoder: kebutuhan 1900, dijual 760, dipasang 1140; target = 1040 × 45 ÷ 28 = 1671,428571; beli = 760 + 1671,428571 − 1103,225806 = 1328,202765 × 623.200 = 827.735.963,13; rata-rata (684.792.611,51 + 827.735.963,13) ÷ (1103,225806 + 1328,202765) = 622.074,03; beban pokok **472.776.264,23**; persediaan **1.039.752.310,42**. Pengadaan dipasang 706.800.000,00; penyusutan 18.592.800.000,00 ÷ 60 = 309.880.000,00; nilai buku **18.989.720.000,00**.

**E10 biaya, pool, beban pokok (K-229..K-237)**
- Sewa transponder: TV 3.570.000.000,00, streaming 630.000.000,00; dukungan TV 133.428.349,64, streaming 48.076.968,31. Beban segmen 361483,638 ÷ 420.000 = 0,86067533; faktor serap = min(1; ÷ 0,8) = **1**.

| Pool E10 | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Ke TV | Ke streaming |
|---|---|---|---|---|---|---|
| biaya SDM operasi platform | 658.440.992,00 | 0,00 | 658.440.992,00 | 658.440.992,00 | 362.142.545,60 | 296.298.446,40 |
| upah tidak langsung platform | 163.618.970,67 | 16.361.897,07 | 147.257.073,60 | 147.257.073,60 | 89.990.433,87 | 73.628.536,80 |
| gaji staf platform | 224.350.924,80 | 0,00 | 224.350.924,80 | 224.350.924,80 | 123.393.008,64 | 100.957.916,16 |
| penyusutan fasilitas platform | 189.932.389,61 | 0,00 | 189.932.389,61 | 189.932.389,61 | 23.848.013,05 | 166.084.376,57 |
| pusat data dan distribusi digital | 422.945.040,00 | 169.178.016,00 | 253.767.024,00 | 253.767.024,00 | 53.105.206,82 | 369.839.833,18 |
| keamanan siber | 151.051.800,00 | 0,00 | 151.051.800,00 | 151.051.800,00 | 83.078.490,00 | 67.973.310,00 |
| pemeliharaan platform | 201.402.400,00 | 60.420.720,00 | 140.981.680,00 | 140.981.680,00 | 69.648.861,86 | 131.753.538,14 |
| asuransi platform | 60.420.720,00 | 0,00 | 60.420.720,00 | 60.420.720,00 | 7.586.458,12 | 52.834.261,88 |

Bagian mengikuti kegiatan: pusat data 202.107.308,40, pemeliharaan 146.983.784,10; ke TV 76.206.549,88, ke streaming 272.884.542,61. Overhead TV **888.999.567,83**, streaming **1.532.254.761,74**; menganggur E10 **0,00**.
- Beban pokok langsung: TV **4.653.165.160,84**, streaming **2.210.331.730,05**. Beban pokok E10 = 6.863.496.890,89 + dekoder 472.776.264,23 + pasokan 382.500.000,00 + amortisasi PL 97.222.222,22 + penyusutan dekoder 309.880.000,00 + menganggur 0,00 + kontrak merugi 120.000.000,00 = **8.245.875.377,34**.

**Laba rugi (K-100, K-242)**
- Pendapatan bersih = E5 7.365.675.000,00 + E10 15.234.328.857,51 − internal 382.500.000,00 = **22.217.503.857,51**.
- Beban pokok = 9.092.983.038,04 + 8.245.875.377,34 − 382.500.000,00 = **16.956.358.415,38**; laba kotor **5.261.145.442,13**.
- Beban penjualan = promosi 906.310.800,00 + SDM JUAL 587.647.200,00 + penyusutan JUAL 10.937.500,00 + kerugian piutang -55.936.437,20 + penjualan khusus 45.000.000,00 + amortisasi komisi 141.177.083,33 + komisi perpanjangan 50.627.200,00 = **1.685.763.346,13**.
- Beban umum = beban tunai 361.517.308,00 + SDM UMUM 1.051.084.160,00 + penyusutan UMUM 18.750.000,00 + imbalan 40.000.000,00 + amortisasi dibayar di muka 62.500.000,00 + biaya bersama 75.000.000,00 = **1.608.851.468,00**.
- Lain-lain = laba pelepasan 0,00 + input 0,00 + jaminan dipotong 10.000.000,00 − provisi 150.000.000,00 = **-140.000.000,00**. Laba usaha **1.826.530.628,00**.
- Penyusutan total = register 428.497.023,81 + hak guna 76.021.450,22 + hak frekuensi 112.500.000,00 + PL 97.222.222,22 + dekoder 309.880.000,00 = **1.024.120.696,25**; EBITDA **2.850.651.324,25**.
- Keuangan = bunga KI 233.541.666,67 + RK 0,00 + sewa 0,00 + akresi 8.000.000,00 − bunga 15.000.000,00 = **226.541.666,67**; laba sebelum pajak **1.599.988.961,33**.
- PPh tahun berjalan = (4.318.224.453,55 + 80.000.000,00) × 22% = 967.609.379,78; beban bulan ini **360.797.571,49**; tangguhan 420.000.000,00 − 440.000.000,00 = -20.000.000,00; laba bersih **1.259.191.389,84**; OCI 0,00.

**Pajak dan modal kerja (K-80..K-96)**
- Dasar PPN keluaran per kanal: agensi iklan dan sponsor 5.635.675.000,00; mitra lisensi dan distributor hak 1.147.500.000,00; langganan TV berbayar 10.024.023.900,38; langganan layanan streaming 5.831.769.006,05; PPN keluaran **2.490.286.469,71**.
- PPN masukan = (pembelian dekoder 827.735.963,13 + non-bahan 8.185.123.012,18 + capex 900.000.000,00 + konten dan dekoder dipasang 3.206.800.000,00) × 11% × 90% = **1.298.846.238,56**; setoran 1.255.049.969,66; saldo PPN 1.255.049.969,66 + 2.490.286.469,71 − 1.298.846.238,56 − 1.255.049.969,66 = **1.191.440.231,15**. Utang PPh 606.811.808,29 + 360.797.571,49 − 900.000.000,00 − 0,00 = **67.609.379,78**.
- Piutang (dasar × 1,11 × DSO ÷ 28): agensi iklan dan sponsor 5.635.675.000,00 → 13.404.855.535,71; mitra lisensi dan distributor hak 1.147.500.000,00 → 2.047.058.035,71; langganan TV berbayar 6.360.749.020,59 → 5.043.165.294,90; langganan layanan streaming 541.694.936,75 → 150.320.344,95.
- Utang bahan 974.659.096,59; utang lain 9.637.982.346,84; akrual = (361.517.308,00 + 6.821.667.704,18) × 6 ÷ 28 = 1.539.253.931,18; utang gaji 479.124.285,71; BPJS 127.989.390,86; THR 2.846.940.000,00; imbalan 4.020.000.000,00; provisi 350.000.000,00.
- Aset modal kerja = piutang − cadangan 20.204.784.959,63 + persediaan 1.039.752.310,42 + aset operasi E5 21.528.311.309,52 + E10 10.644.772.433,84 + dibayar di muka 625.000.000,00 = **54.042.621.013,41**.
- Liabilitas modal kerja = lapis umum 21.890.263.662,11 + liabilitas operasi E5 3.271.526.312,50 + E10 8.100.913.265,85 = **33.262.703.240,46**.

**Arus kas dan neraca (K-102, K-103)**
- Operasi = 1.259.191.389,84 + 1.024.120.696,25 + -20.000.000,00 − 0,00 − (54.042.621.013,41 − 59.174.369.402,26) + (33.262.703.240,46 − 30.751.158.774,90) − 0,00 = **9.906.604.940,51**.
- Investasi = 0,00 − capex 900.000.000,00 − hak 0,00 − dekoder dipasang 706.800.000,00 = **-1.606.800.000,00**. Pendanaan = −500.000.000,00 − pokok sewa 90.000.000,00 − dividen 0,00 = **-590.000.000,00** (rekening koran 0,00).
- Kas = 16.902.728.952,37 + 7.709.804.940,51 = **24.612.533.892,88** (silang metode langsung: 24.612.533.892,88).
- Aset **151.616.409.394,12** = liabilitas **64.909.475.448,35** + ekuitas **86.706.933.945,77** (saldo laba 36.706.933.945,77).

### Maret 2027 (hari 31, indeks inflasi 1,01204706, indeks upah 1,04)

**E5 kapasitas dan pendapatan (K-20..K-22, K-10..K-16)**
- Kapasitas detik = 9.000 × 31 × 1 = 279.000; paket = 22 × 31 × 1/31 = 22.
- Terjual detik 228.000, paket 20 (permintaan ≤ kapasitas). Ditagih paket = max(20; 17) = 20.
- Okupansi total = (228.000 + 20) ÷ (279.000 + 22) = 0,81721155; faktor serap = min(1; ÷ 0,7) = 1.
- Detik: kotor 228.000 × 48.000 = 10.944.000.000,00; potongan 15% = 1.641.600.000,00; klaim 0,5% × (9.302.400.000,00) = 46.512.000,00; neto = **9.255.888.000,00**.
- Paket: 20 × 90.000.000 = neto **1.800.000.000,00**; penjualan internal = 25% × 1.800.000.000,00 = **450.000.000,00** = biaya pasokan E10 5 × 90.000.000.
- Di muka agensi: terima 450.000.000,00, diperhitungkan 350.000.000,00, saldo 1.100.000.000,00 + 450.000.000,00 − 350.000.000,00 = **1.200.000.000,00**. Uang jaminan saldo **490.000.000,00**. Aset kontrak = 9.255.888.000,00 × 6 ÷ 31 = **1.791.462.193,55**.

**E5 hak, konsesi, bagi hasil, konten (K-25..K-28b)**
- Hak frekuensi: amortisasi = (10.575.000.000,00 + 0,00) ÷ 94 = **112.500.000,00**; saldo **10.462.500.000,00**.
- Liabilitas konsesi: 1.208.000.000,00 + 0,00 + akresi 8.053.333,33 − bayar 1.200.000.000,00 = **16.053.333,33**.
- Bagi hasil: dasar 11.055.888.000,00; royalti 1,75% = **193.478.040,00**, pemilik hak 4% = **442.235.520,00** (setoran = saldo bulan lalu 423.526.312,50).
- Konten judul produksi sendiri: amortisasi = (5.170.666.666,67 + 1.600.000.000,00) × min(1; 42 ÷ 170) = **1.672.752.941,18**; saldo **5.097.913.725,49**.
- Konten judul lisensi pihak ketiga: amortisasi = (15.107.142.857,14 + 3.000.000.000,00) × min(1; 125 ÷ 640) = **3.536.551.339,29**; penurunan = max(0; 14.570.591.517,86 − 14.250.000.000,00) = **320.591.517,86**; saldo **14.250.000.000,00**.

**E5 pool dan beban pokok (K-28..K-37)**
- Jam orang: detik 4560, paket 120; jam alat: detik 912, paket 40. Energi langsung detik = 228.000 × 0,3 × 1.450 × indeks = **100.374.827,41**.

| Pool E5 | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Ke detik | Ke paket |
|---|---|---|---|---|---|---|
| upah tidak langsung siaran | 245.428.456,00 | 24.542.845,60 | 220.885.610,40 | 220.885.610,40 | 239.135.418,67 | 6.293.037,33 |
| gaji staf siaran | 336.526.387,20 | 0,00 | 336.526.387,20 | 336.526.387,20 | 327.897.505,48 | 8.628.881,72 |
| penyusutan peralatan siaran | 302.755.727,27 | 0,00 | 302.755.727,27 | 302.755.727,27 | 290.034.898,40 | 12.720.828,88 |
| listrik pemancar | 384.577.882,80 | 115.373.364,84 | 269.204.517,96 | 269.204.517,96 | 368.419.148,23 | 16.158.734,57 |
| air fasilitas siaran | 25.301.176,50 | 10.120.470,60 | 15.180.705,90 | 15.180.705,90 | 25.298.957,29 | 2.219,21 |
| pemeliharaan peralatan siaran | 303.614.118,00 | 91.084.235,40 | 212.529.882,60 | 212.529.882,60 | 290.857.222,29 | 12.756.895,71 |
| pemeliharaan bangunan studio | 111.325.176,60 | 0,00 | 111.325.176,60 | 111.325.176,60 | 85.270.348,03 | 26.054.828,57 |
| kebersihan dan keamanan studio | 86.024.000,10 | 0,00 | 86.024.000,10 | 86.024.000,10 | 65.890.723,48 | 20.133.276,62 |
| kepatuhan dan mutu siaran | 70.843.294,20 | 0,00 | 70.843.294,20 | 70.843.294,20 | 70.837.080,42 | 6.213,78 |
| asuransi siaran | 91.084.235,40 | 0,00 | 91.084.235,40 | 91.084.235,40 | 87.257.166,69 | 3.827.068,71 |

Bagian mengikuti kegiatan: listrik 115.616.256,13, air 11.538.348,53, pemeliharaan alat 57.808.128,07; ke detik 177.674.981,85, ke paket 7.287.750,88. Beban menganggur E5 = **0,00**. Upah langsung = SDM LANGSUNG 1.646.102.480,00 × 60% menurut jam orang: detik 962.336.834,46, paket 25.324.653,54.
- Overhead tipe: detik **2.028.573.450,82**, paket **113.869.735,98**. Beban pokok tipe: detik 962.336.834,46 + 100.374.827,41 + 2.028.573.450,82 = **3.091.285.112,70**; paket **139.194.389,52**.
- Beban pokok E5 = 3.230.479.502,22 + menganggur 0,00 + amortisasi hak 112.500.000,00 + bagi hasil 635.713.560,00 + konten 5.209.304.280,46 + penurunan 320.591.517,86 = **9.508.588.860,54**.

**E10 pelanggan dan pendapatan (K-211..K-224)**
- paket TV berbayar: berhenti 64044,888 × churn = 1152,807984; akhir 65492,080016; ditagih 64044,888 − 1152,807984 + 2600 × 0,5 = **64192,080016**. Tetap 9.564.619.922,38; pemakaian 481.440.600,12; diskon 301.381.815,68; SLA 0,00; realisasi bundel 60.443.596,50; berulang **9.684.235.110,33**.
  Perangkat 679.212.355,21 (1040 dekoder × 653.088,80); aktivasi 18.474.573,21; kedaluwarsa 34.789.841,99; neto **10.416.711.880,74**. Prabayar: diakui 3.389.482.288,62, target 3.280.144.150,27, kas diterima **3.225.432.081,63**, saldo **3.280.144.150,27**. Pascabayar 6.294.752.821,71; belum ditagih **2.030.565.426,36**; tagihan terbit = 10.416.711.880,74 − 3.389.482.288,62 − 34.789.841,99 − (-123.091.458,89) + (371.525.426,79) − (306.768.758,71) = **7.180.287.877,10**.
  Aset bundel **3.208.061.390,63**; aktivasi ditangguhkan **1.258.304.940,68**; komisi dikapitalisasi 312.000.000,00, amortisasi 94.517.144,10, aset **4.754.305.772,57**; perpanjangan 51.235.910,40; pungutan **53.892.686,46**.
- paket layanan streaming: berhenti 123105,5 × churn = 5170,431; akhir 128935,069; ditagih 123105,5 − 5170,431 + 11000 × 0,5 = **123435,069**. Tetap 6.048.318.381,00; pemakaian 0,00; diskon 604.831.838,10; SLA 0,00; realisasi bundel 0,00; berulang **5.443.486.542,90**.
  Perangkat 0,00 (0 dekoder × 0,00); aktivasi 0,00; kedaluwarsa 0,00; neto **5.443.486.542,90**. Prabayar: diakui 4.899.137.888,61, target 3.160.734.121,68, kas diterima **4.577.547.416,90**, saldo **3.160.734.121,68**. Pascabayar 544.348.654,29; belum ditagih **0,00**; tagihan terbit = 5.443.486.542,90 − 4.899.137.888,61 − 0,00 − (0,00) + (0,00) − (0,00) = **544.348.654,29**.
  Aset bundel **0,00**; aktivasi ditangguhkan **0,00**; komisi dikapitalisasi 165.000.000,00, amortisasi 52.650.000,00, aset **1.165.350.000,00**; perpanjangan 0,00; pungutan **0,00**.
- Utang pungutan = 53.892.686,46 × 30 ÷ 31 = **52.154.212,71**. Garansi: beban 13.584.247,10, klaim 11.757.803,86, saldo **80.211.802,32**; provisi kontrak merugi 80.000.000,00.
- Dekoder: kebutuhan 2600, dijual 1040, dipasang 1560; target = 1040 × 45 ÷ 31 = 1509,677419; beli = 1040 + 1509,677419 − 1671,428571 = 878,248848 × 607.000 = 533.097.050,69; rata-rata (1.039.752.310,42 + 533.097.050,69) ÷ (1671,428571 + 878,248848) = 616.881,71; beban pokok **641.556.976,24**; persediaan **931.292.384,87**. Pengadaan dipasang 967.200.000,00; penyusutan 18.989.720.000,00 ÷ 60 = 316.495.333,33; nilai buku **19.640.424.666,67**.

**E10 biaya, pool, beban pokok (K-229..K-237)**
- Sewa transponder: TV 3.570.000.000,00, streaming 630.000.000,00; dukungan TV 136.427.352,30, streaming 49.968.839,47. Beban segmen 372779,752516 ÷ 520.000 = 0,71688414; faktor serap = min(1; ÷ 0,8) = **0,89610517**.

| Pool E10 | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Ke TV | Ke streaming |
|---|---|---|---|---|---|---|
| biaya SDM operasi platform | 658.440.992,00 | 0,00 | 658.440.992,00 | 590.032.379,91 | 324.517.808,95 | 265.514.570,96 |
| upah tidak langsung platform | 163.618.970,67 | 16.361.897,07 | 147.257.073,60 | 131.957.825,61 | 81.575.847,47 | 66.743.875,20 |
| gaji staf platform | 224.350.924,80 | 0,00 | 224.350.924,80 | 201.042.024,58 | 110.573.113,52 | 90.468.911,06 |
| penyusutan fasilitas platform | 201.837.151,52 | 0,00 | 201.837.151,52 | 180.867.315,84 | 21.482.324,87 | 159.384.990,97 |
| pusat data dan distribusi digital | 425.059.765,20 | 170.023.906,08 | 255.035.859,12 | 228.538.952,99 | 47.338.883,64 | 351.223.975,43 |
| keamanan siber | 151.807.059,00 | 0,00 | 151.807.059,00 | 136.035.091,07 | 74.819.300,09 | 61.215.790,98 |
| pemeliharaan platform | 202.409.412,00 | 60.722.823,60 | 141.686.588,40 | 126.966.085,00 | 64.213.209,56 | 123.475.699,04 |
| asuransi platform | 60.722.823,60 | 0,00 | 60.722.823,60 | 54.414.036,43 | 6.462.969,84 | 47.951.066,58 |

Bagian mengikuti kegiatan: pusat data 237.729.854,39, pemeliharaan 151.910.003,63; ke TV 80.208.437,66, ke streaming 309.431.420,37. Overhead TV **811.191.895,60**, streaming **1.475.410.300,59**; menganggur E10 **191.284.760,61**.
- Beban pokok langsung: TV **4.585.096.181,47**, streaming **2.155.379.140,07**. Beban pokok E10 = 6.740.475.321,54 + dekoder 641.556.976,24 + pasokan 450.000.000,00 + amortisasi PL 94.521.604,94 + penyusutan dekoder 316.495.333,33 + menganggur 191.284.760,61 + kontrak merugi 0,00 = **8.434.333.996,66**.

**Laba rugi (K-100, K-242)**
- Pendapatan bersih = E5 11.055.888.000,00 + E10 15.860.198.423,64 − internal 450.000.000,00 = **26.466.086.423,64**.
- Beban pokok = 9.508.588.860,54 + 8.434.333.996,66 − 450.000.000,00 = **17.492.922.857,20**; laba kotor **8.973.163.566,44**.
- Beban penjualan = promosi 1.315.661.178,00 + SDM JUAL 587.647.200,00 + penyusutan JUAL 0,00 + kerugian piutang 118.746.635,05 + penjualan khusus 65.000.000,00 + amortisasi komisi 147.167.144,10 + komisi perpanjangan 51.235.910,40 = **2.285.458.067,54**.
- Beban umum = beban tunai 363.324.894,54 + SDM UMUM 1.051.084.160,00 + penyusutan UMUM 18.750.000,00 + imbalan 40.000.000,00 + amortisasi dibayar di muka 62.500.000,00 + biaya bersama 75.000.000,00 = **1.610.659.054,54**.
- Lain-lain = laba pelepasan 121.875.000,00 + input 25.000.000,00 + jaminan dipotong 0,00 − provisi 0,00 = **146.875.000,00**. Laba usaha **5.223.921.444,36**.
- Penyusutan total = register 447.321.428,57 + hak guna 76.021.450,22 + hak frekuensi 112.500.000,00 + PL 94.521.604,94 + dekoder 316.495.333,33 = **1.046.859.817,06**; EBITDA **6.270.781.261,42**.
- Keuangan = bunga KI 229.583.333,33 + RK 0,00 + sewa 26.467.722,08 + akresi 8.053.333,33 − bunga 15.000.000,00 = **249.104.388,75**; laba sebelum pajak **4.974.817.055,62**.
- PPh tahun berjalan = (9.293.041.509,16 + 120.000.000,00) × 22% = 2.070.869.132,02; beban bulan ini **1.103.259.752,24**; tangguhan 440.000.000,00 − 455.000.000,00 = -15.000.000,00; laba bersih **3.886.557.303,38**; OCI -20.000.000,00.

**Pajak dan modal kerja (K-80..K-96)**
- Dasar PPN keluaran per kanal: agensi iklan dan sponsor 9.355.888.000,00; mitra lisensi dan distributor hak 1.350.000.000,00; langganan TV berbayar 10.405.719.958,73; langganan layanan streaming 5.121.896.071,19; PPN keluaran **2.885.685.443,29**.
- PPN masukan = (pembelian dekoder 533.097.050,69 + non-bahan 8.769.364.536,28 + capex 0,00 + konten dan dekoder dipasang 5.567.200.000,00) × 11% × 90% = **1.472.096.497,11**; setoran 1.191.440.231,15; saldo PPN 1.191.440.231,15 + 2.885.685.443,29 − 1.472.096.497,11 − 1.191.440.231,15 = **1.413.588.946,18**. Utang PPh 67.609.379,78 + 1.103.259.752,24 − 900.000.000,00 − 900.000.000,00 = **-629.130.867,98**.
- Piutang (dasar × 1,11 × DSO ÷ 31): agensi iklan dan sponsor 8.905.888.000,00 → 19.133.294.864,52; mitra lisensi dan distributor hak 1.350.000.000,00 → 2.175.241.935,48; langganan TV berbayar 7.180.287.877,10 → 5.142.012.608,77; langganan layanan streaming 544.348.654,29 → 136.438.356,25.
- Utang bahan 566.974.508,43; utang lain 9.326.643.508,42; akrual = (363.324.894,54 + 6.974.142.553,34) × 6 ÷ 31 = 1.420.154.989,91; utang gaji 432.757.419,35; BPJS 115.603.320,77; THR 0,00; imbalan 4.080.000.000,00; provisi 300.000.000,00.
- Aset modal kerja = piutang − cadangan 26.027.626.878,33 + persediaan 931.292.384,87 + aset operasi E5 21.139.375.919,04 + E10 11.158.282.589,56 + dibayar di muka 562.500.000,00 = **59.819.077.771,80**.
- Liabilitas modal kerja = lapis umum 18.015.913.491,76 + liabilitas operasi E5 2.341.766.893,33 + E10 7.911.549.227,66 = **28.269.229.612,75**.

**Arus kas dan neraca (K-102, K-103)**
- Operasi = 3.886.557.303,38 + 1.046.859.817,06 + -15.000.000,00 − 121.875.000,00 − (59.819.077.771,80 − 54.042.621.013,41) + (28.269.229.612,75 − 33.262.703.240,46) − 20.000.000,00 = **-5.993.388.265,66**.
- Investasi = 700.000.000,00 − capex 0,00 − hak 0,00 − dekoder dipasang 967.200.000,00 = **-267.200.000,00**. Pendanaan = −500.000.000,00 − pokok sewa 63.532.277,92 − dividen 4.000.000.000,00 = **-4.563.532.277,92** (rekening koran 0,00).
- Kas = 24.612.533.892,88 + -10.824.120.543,58 = **13.788.413.349,31** (silang metode langsung: 13.788.413.349,31).
- Aset **145.925.960.791,87** = liabilitas **59.352.469.542,72** + ekuitas **86.573.491.249,15** (saldo laba 36.593.491.249,15).

## 4. Ringkasan kunci (dibulatkan)

| Pos | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| L1.13.PPH_YTD | 606.811.808 | 967.609.380 | 2.070.869.132 |
| L1.13.PPH | 606.811.808 | 360.797.571 | 1.103.259.752 |
| L1.13.PAJAK_TANGGUHAN | -20.000.000 | -20.000.000 | -15.000.000 |
| L1.13.UTANG_PPH | 606.811.808 | 67.609.380 | -629.130.868 |
| L1.13.PPH_FINAL | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | 2.932.784.806 | 2.490.286.470 | 2.885.685.443 |
| L1.13.DASAR_BELI_LAIN | 8.465.334.210 | 8.185.123.012 | 8.769.364.536 |
| L1.13.PPN_MASUKAN | 1.677.734.837 | 1.298.846.239 | 1.472.096.497 |
| L1.13.SETOR_PPN | 1.400.000.000 | 1.255.049.970 | 1.191.440.231 |
| L1.13.SALDO_PPN | 1.255.049.970 | 1.191.440.231 | 1.413.588.946 |
| L1.13.OCI_UKUR_ULANG | 0 | 0 | -20.000.000 |
| L1.13.OCI_LINDUNG | 0 | 0 | 0 |
| L1.13.OCI | 0 | 0 | -20.000.000 |
| L1.13.AKUM_OCI | 0 | 0 | -20.000.000 |
| L1.13.MODAL | 50.000.000.000 | 50.000.000.000 | 50.000.000.000 |
| L1.13.SALDO_LABA | 35.447.742.556 | 36.706.933.946 | 36.593.491.249 |
| L1.15.PENDAPATAN | 24.250.005.318 | 22.217.503.858 | 26.466.086.424 |
| L1.15.HPP | 17.804.811.637 | 16.956.358.415 | 17.492.922.857 |
| L1.15.LABA_KOTOR | 6.445.193.681 | 5.261.145.442 | 8.973.163.566 |
| L1.15.BEBAN_JUAL | 1.936.068.189 | 1.685.763.346 | 2.285.458.068 |
| L1.15.BEBAN_UMUM | 1.568.390.000 | 1.608.851.468 | 1.610.659.055 |
| L1.15.LAIN | 0 | -140.000.000 | 146.875.000 |
| L1.15.EBIT | 2.940.735.492 | 1.826.530.628 | 5.223.921.444 |
| L1.15.PENY_TOTAL | 940.997.024 | 1.024.120.696 | 1.046.859.817 |
| L1.15.EBITDA | 3.881.732.516 | 2.850.651.324 | 6.270.781.261 |
| L1.15.KEUANGAN | 222.500.000 | 226.541.667 | 249.104.389 |
| L1.15.LSP | 2.718.235.492 | 1.599.988.961 | 4.974.817.056 |
| L1.15.LABA_BERSIH | 2.131.423.684 | 1.259.191.390 | 3.886.557.303 |
| L1.15.LABA_KOMPREHENSIF | 2.131.423.684 | 1.259.191.390 | 3.866.557.303 |
| L1.15.KAS | 16.902.728.952 | 24.612.533.893 | 13.788.413.349 |
| L1.15.MK_ASET | 59.174.369.402 | 54.042.621.013 | 59.819.077.772 |
| L1.15.MK_LIAB | 30.751.158.775 | 33.262.703.240 | 28.269.229.613 |
| L1.15.TOTAL_ASET | 145.698.901.331 | 151.616.409.394 | 145.925.960.792 |
| L1.15.TOTAL_LIAB | 60.251.158.775 | 64.909.475.448 | 59.352.469.543 |
| L1.15.EKUITAS | 85.447.742.556 | 86.706.933.946 | 86.573.491.249 |
| L1.15.AK_OPERASI | 12.295.528.952 | 9.906.604.941 | -5.993.388.266 |
| L1.15.AK_INVESTASI | -3.892.800.000 | -1.606.800.000 | -267.200.000 |
| L1.15.AK_PENDANAAN_DASAR | -500.000.000 | -590.000.000 | -4.563.532.278 |
| L1.15.AK_PENDANAAN | -500.000.000 | -590.000.000 | -4.563.532.278 |
| L1.15.ARUS_KAS_BERSIH | 7.902.728.952 | 7.709.804.941 | -10.824.120.544 |

Baris `AKUN:` dan `kunci_rinci.csv` dibangkitkan dari skrip yang sama (`tulis.py`).
