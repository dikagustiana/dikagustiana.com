# KUNCI OPS-63: skenario rekaan perusahaan jasa TI, engine konsultasi (E8) dan proyek (E7)

Semua angka REKAAN. Dihitung dengan skrip aritmetika penyusun (pecahan penuh) dari `KEBIJAKAN.md` OPS-63 (revisi 10) dan `masukan/` apa adanya, tanpa melihat registry, mesin, atau hasilnya. Koma adalah desimal, titik pemisah ribuan. Pembulatan hanya pada angka yang ditulis: `kunci.csv` rupiah penuh, `kunci_rinci.csv` enam desimal.

## 1. Cerita bisnis

Perusahaan rekaan menjual jam konsultan (T&M), menjual kembali perangkat keras dan lisensi (sebagian sebagai prinsipal, sebagian sebagai agen), mengerjakan satu proyek harga tetap per milestone yang sudah berjalan sejak Oktober 2026, dan memulai satu kontrak layanan terkelola 20 bulan pada Januari 2027. Sepuluh persen jam konsultan dijual ke proyek dan dieliminasi. Januari ramai dan kas masih tebal. Februari sepi: kapasitas kedua engine di bawah normal, bonus dibayar, termin proyek 15% ditagih, sewa ruang proyek dimulai, perangkat lab siap pakai, dan bulan itu rugi. Maret ramai lagi, ada pekerjaan tambah 60 hari orang (80% sah), THR dan dividen dibayar, kendaraan pemasaran dijual dengan laba, dan rekening koran ditarik supaya kas tepat Rp 2 miliar.

## 2. Angka masukan dalam bahasa biasa

Seluruh isian dibaca langsung dari `masukan/isian.csv`; yang utama diringkas di sini.

| Kalender dan indeks (K-05, K-07) | Januari | Februari | Maret |
|---|---|---|---|
| Hari kalender | 31 | 28 | 31 |
| Hari kerja | 20 | 19 | 22 |
| Indeks inflasi | 1,003 | 1,007012 | 1,010033036 |
| Indeks upah | 1,07 | 1,07 | 1,07 |

| Kelompok SDM | Orang | Gaji + tunjangan | Lembur | Faktor THR | Faktor bonus |
|---|---|---|---|---|---|
| LANGSUNG | 130 | 16.000.000 | 5% | 1 | 0,5 |
| TIDAK_LANGSUNG | 14 | 8.000.000 | 5% | 1 | 0,5 |
| STAF_PABRIK | 12 | 25.000.000 | 0% | 1 | 0,5 |
| JUAL | 8 | 14.000.000 | 0% | 1 | 0,5 |
| UMUM | 16 | 16.500.000 | 0% | 1 | 0,5 |

| Peran konsultan | Porsi orang | Tenaga lepas | Hari tidak hadir | Jam lembur | Jam per jam konsultasi | Jam per perangkat | Jam per lisensi |
|---|---|---|---|---|---|---|---|
| konsultan senior | 13% | 0 | 1,5 | 40 | 0,2 | 0 | 0 |
| konsultan menengah | 22% | 0 | 1 | 80 | 0,35 | 1 | 0 |
| konsultan junior | 30% | 3 | 1 | 120 | 0,45 | 3 | 0,5 |

| Volume konsultasi | Januari | Februari | Maret |
|---|---|---|---|
| Ditagih jam konsultasi dan implementasi | 9.800 | 7.000 | 10.400 |
| Ditagih perangkat keras pihak ketiga | 20 | 12 | 26 |
| Ditagih lisensi pihak ketiga | 300 | 220 | 380 |
| Tanpa tagihan jam konsultasi dan implementasi | 150 | 120 | 180 |

| Kontrak proyek | Nilai kontrak | Overhead anggaran | Uang muka | Retensi | Garansi | Kelebihan biaya sisa | Termin Jan / Feb / Mar |
|---|---|---|---|---|---|---|---|
| proyek harga tetap per milestone | 14.000.000.000 | 1.000.000.000 | 10% | 5% | 1% | 3% | 0% / 15% / 10% |
| layanan terkelola berlangganan | 7.000.000.000 | 800.000.000 | 15% | 0% | 0% | 0% | 5% / 5% / 5% |

| Kontrak × item (K-110) | Volume anggaran | Biaya langsung anggaran per hari orang | Anggaran biaya langsung | Porsi selesai Jan / Feb / Mar |
|---|---|---|---|---|
| proyek harga tetap per milestone: analisis dan desain | 1.000 | 1.600.000 | 1.600.000.000 | 20% / 20% / 15% |
| proyek harga tetap per milestone: pembangunan dan integrasi | 3.600 | 2.320.000 | 8.352.000.000 | 11% / 7% / 13% |
| proyek harga tetap per milestone: operasi dan dukungan | 300 | 2.350.000 | 705.000.000 | 0% / 0% / 5% |
| layanan terkelola berlangganan: analisis dan desain | 80 | 1.600.000 | 128.000.000 | 60% / 40% / 0% |
| layanan terkelola berlangganan: operasi dan dukungan | 1.200 | 2.350.000 | 2.820.000.000 | 5% / 5% / 5% |

RAP: proyek harga tetap per milestone 10.657.000.000 + 1.000.000.000 = 11.657.000.000; layanan terkelola berlangganan 2.948.000.000 + 800.000.000 = 3.748.000.000.

| Aset (register) | Harga | Akumulasi | Umur | Nilai sisa | Penyusutan Jan / Feb / Mar |
|---|---|---|---|---|---|
| server dan perangkat jaringan | 3.600.000.000 | 2.160.000.000 | 60 | 0 | 60.000.000 / 60.000.000 / 60.000.000 |
| laptop konsultan | 2.400.000.000 | 1.200.000.000 | 36 | 0 | 66.666.667 / 66.666.667 / 66.666.667 |
| perangkat lab pengujian baru | 0 | 0 | 48 | 0 | 0 / 12.500.000 / 12.500.000 |
| kendaraan pemasaran | 400.000.000 | 160.000.000 | 96 | 80.000.000 | 3.333.333 / 3.333.333 / 0 |
| peralatan kantor | 300.000.000 | 112.500.000 | 48 | 0 | 6.250.000 / 6.250.000 / 6.250.000 |

Neraca pembuka: aset 18.808.550.000 = liabilitas 14.914.908.354 + ekuitas 3.893.641.646.

## 3. Biaya SDM dan penyusutan (K-50 sampai K-65)

**Januari**

| Kelompok | Dasar upah | Gaji = orang × dasar × (1 + lembur) | Upah harian | THR | Bonus | BPJS | Jumlah | Utang gaji (5 hari) | Utang BPJS (10 hari) | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 17.120.000 | 2.336.880.000 | 58.550.400 | 185.466.667 | 92.733.333 | 182.765.440 | 2.856.395.840 | 386.359.742 | 58.956.594 | 1.745.466.667 | 959.400.000 |
| TIDAK_LANGSUNG | 8.560.000 | 125.832.000 | 0 | 9.986.667 | 4.993.333 | 12.271.616 | 153.083.616 | 20.295.484 | 3.958.586 | 93.986.667 | 51.660.000 |
| STAF_PABRIK | 26.750.000 | 321.000.000 | 0 | 26.750.000 | 13.375.000 | 21.770.400 | 382.895.400 | 51.774.194 | 7.022.710 | 251.750.000 | 138.375.000 |
| JUAL | 14.980.000 | 119.840.000 | 0 | 9.986.667 | 4.993.333 | 10.521.216 | 145.341.216 | 19.329.032 | 3.393.941 | 93.986.667 | 51.660.000 |
| UMUM | 17.655.000 | 282.480.000 | 0 | 23.540.000 | 11.770.000 | 22.857.152 | 340.647.152 | 45.561.290 | 7.373.275 | 221.540.000 | 121.770.000 |

**Februari**

| Kelompok | Dasar upah | Gaji = orang × dasar × (1 + lembur) | Upah harian | THR | Bonus | BPJS | Jumlah | Utang gaji (5 hari) | Utang BPJS (10 hari) | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 17.120.000 | 2.336.880.000 | 55.468.800 | 185.466.667 | 92.733.333 | 182.765.440 | 2.853.314.240 | 427.205.143 | 65.273.371 | 1.930.933.333 | 0 |
| TIDAK_LANGSUNG | 8.560.000 | 125.832.000 | 0 | 9.986.667 | 4.993.333 | 12.271.616 | 153.083.616 | 22.470.000 | 4.382.720 | 103.973.333 | 0 |
| STAF_PABRIK | 26.750.000 | 321.000.000 | 0 | 26.750.000 | 13.375.000 | 21.770.400 | 382.895.400 | 57.321.429 | 7.775.143 | 278.500.000 | 0 |
| JUAL | 14.980.000 | 119.840.000 | 0 | 9.986.667 | 4.993.333 | 10.521.216 | 145.341.216 | 21.400.000 | 3.757.577 | 103.973.333 | 0 |
| UMUM | 17.655.000 | 282.480.000 | 0 | 23.540.000 | 11.770.000 | 22.857.152 | 340.647.152 | 50.442.857 | 8.163.269 | 245.080.000 | 0 |

**Maret**

| Kelompok | Dasar upah | Gaji = orang × dasar × (1 + lembur) | Upah harian | THR | Bonus | BPJS | Jumlah | Utang gaji (5 hari) | Utang BPJS (10 hari) | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 17.120.000 | 2.336.880.000 | 64.713.600 | 185.466.667 | 92.733.333 | 182.765.440 | 2.862.559.040 | 387.353.806 | 58.956.594 | 0 | 92.733.333 |
| TIDAK_LANGSUNG | 8.560.000 | 125.832.000 | 0 | 9.986.667 | 4.993.333 | 12.271.616 | 153.083.616 | 20.295.484 | 3.958.586 | 0 | 4.993.333 |
| STAF_PABRIK | 26.750.000 | 321.000.000 | 0 | 26.750.000 | 13.375.000 | 21.770.400 | 382.895.400 | 51.774.194 | 7.022.710 | 0 | 13.375.000 |
| JUAL | 14.980.000 | 119.840.000 | 0 | 9.986.667 | 4.993.333 | 10.521.216 | 145.341.216 | 19.329.032 | 3.393.941 | 0 | 4.993.333 |
| UMUM | 17.655.000 | 282.480.000 | 0 | 23.540.000 | 11.770.000 | 22.857.152 | 340.647.152 | 45.561.290 | 7.373.275 | 0 | 11.770.000 |

Upah harian = jam tenaga lepas × 120.000 × 1,07: Januari 456 × 128.400 = 58.550.400; Februari 432 × 128.400 = 55.468.800; Maret 504 × 128.400 = 64.713.600.

Sewa (K-64): nilai kini 24 × 45.000.000 di muka, tarif 11% ÷ 12 = 974.353.279,56; penyusutan 40.598.053,32 per bulan mulai Februari; bunga Maret 929.353.279,56 × 11% ÷ 12 = 8.519.071,73.

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Penyusutan PABRIK (aset + hak guna) | 126.666.667 | 179.764.720 | 179.764.720 |
| Penyusutan JUAL | 3.333.333 | 3.333.333 | 0 |
| Penyusutan UMUM | 6.250.000 | 6.250.000 | 6.250.000 |
| Aset hak guna akhir | 0 | 933.755.226 | 893.157.173 |
| Liabilitas sewa akhir | 0 | 929.353.280 | 892.872.351 |
| Amortisasi dibayar di muka | 18.000.000 | 18.000.000 | 18.000.000 |
| Saldo dibayar di muka | 126.000.000 | 108.000.000 | 90.000.000 |

## 4. Konsultasi (E8)

### Januari

Kapasitas dan jam (K-10, K-21):

| Peran | Jam tersedia = (bulanan + lepas) × 8 × hadir | Jam kapasitas | Jam dibutuhkan | Utilisasi |
|---|---|---|---|---|
| konsultan senior | (16,9 + 0) × 8 × 18,5 = 2.501,2 | 2.541,2 | 2.228,8 | 0,891092 |
| konsultan menengah | (28,6 + 0) × 8 × 19 = 4.347,2 | 4.427,2 | 3.920,8 | 0,901914 |
| konsultan junior | (39 + 3) × 8 × 19 = 6.384 | 6.504 | 5.226 | 0,818609 |

Terserap = min(1; 11.375,6 ÷ 13.472,4) = 0,844363. Faktor serap = min(1; 0,901914 ÷ 0,75) = 1.

Harga pengakuan (K-13): perangkat 66.400.000; lisensi 1.450.000; jam 420.000. Pendapatan neto (K-14, K-16):

| Lini | Ditagih | Kotor | Diskon | Potongan layanan | Neto |
|---|---|---|---|---|---|
| jam konsultasi dan implementasi | 9.800 | 4.116.000.000 | 205.800.000 | 39.102.000 | 3.871.098.000 |
| perangkat keras pihak ketiga | 20 | 1.328.000.000 | 26.560.000 | 0 | 1.301.440.000 |
| lisensi pihak ketiga | 300 | 435.000.000 | 0 | 0 | 435.000.000 |

Aset kontrak dan tagihan (K-19):

- jam orang (T&M): belum ditagih 3.871.098.000 × 12 ÷ 31 = 1.498.489.548; dari uang muka min(300.000.000 + 600.000.000; 3.871.098.000) = 900.000.000; tagihan 3.871.098.000 − (1.498.489.548 − 1.300.000.000) − 900.000.000 = 2.772.608.452; dasar piutang × (1 − 10%) = 2.495.347.606; dasar PPN (2.772.608.452 + 600.000.000) × (1 − 10%) = 3.035.347.606.
- perangkat dan lisensi pihak ketiga: belum ditagih 1.736.440.000 × 3 ÷ 31 = 168.042.581; dari uang muka min(0 + 0; 1.736.440.000) = 0; tagihan 1.736.440.000 − (168.042.581 − 50.000.000) − 0 = 1.618.397.419; dasar piutang × (1 − 0%) = 1.618.397.419; dasar PPN (1.618.397.419 + 0) × (1 − 0%) = 1.618.397.419.

Penjualan internal = 3.871.098.000 × 10% = 387.109.800.

Barang dijual kembali (K-23 sampai K-25):

| Barang | Stok awal | Dipakai | Target akhir | Dibeli | Harga beli | Nilai beli | Rata-rata | Nilai dipakai | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| perangkat keras untuk dijual kembali | 4 | 16,4832 | 4,7854 | 17,2686 | 68.000.000 | 1.174.267.871 | 68.000.000 | 1.120.857.600 | 325.410.271 |
| lisensi untuk dijual kembali | 20 | 75 | 8,871 | 63,871 | 3.400.000 | 217.161.290 | 3.400.000 | 255.000.000 | 30.161.290 |

Kapitalisasi (K-28) = (153.083.616 + 382.895.400) × 65% × 15% = 52.257.954; amortisasi 1.451.610; saldo 400.000.000 + 52.257.954 − 1.451.610 = 450.806.344.

| Pool (K-29 sampai K-32) | Bagian dasar | Variabel | Tetap | Mengikuti kegiatan | Basis |
|---|---|---|---|---|---|
| upah tidak langsung | 84.578.698 | 16.915.740 | 67.662.958 | 0 | jam orang |
| gaji staf penyelia | 211.549.708 | 0 | 211.549.708 | 0 | jam orang |
| penyusutan peralatan layanan | 82.333.333 | 0 | 82.333.333 | 0 | jam lingkungan |
| pemeliharaan perangkat | 25.075.000 | 10.030.000 | 15.045.000 | 7.914.046 | jam lingkungan |
| kendaraan operasional | 12.036.000 | 6.018.000 | 6.018.000 | 11.409.727 | jam orang |
| lisensi perangkat lunak alat kerja | 60.180.000 | 0 | 60.180.000 | 0 | unit dikerjakan |
| utilitas operasi | 30.090.000 | 15.045.000 | 15.045.000 | 4.748.428 | jam lingkungan |
| asuransi tanggung gugat profesi | 15.045.000 | 0 | 15.045.000 | 0 | jam orang |
| pelatihan dan sertifikasi | 45.135.000 | 0 | 45.135.000 | 0 | jam orang |
| pemeliharaan fasilitas operasi | 20.060.000 | 0 | 20.060.000 | 0 | luas |

Beban kapasitas menganggur = tetap 538.074.000 × (1 − 1) = 0. SDM LANGSUNG 2.856.395.840 × 65% = 1.856.657.296; menganggur × (1 − 0,844363) = 288.964.032.

| Beban pokok per lini (K-37) | Jam orang | Barang | Upah langsung | Perjalanan | Subkon | Lain | Overhead | Jumlah |
|---|---|---|---|---|---|---|---|---|
| jam konsultasi dan implementasi | 11.144 | 0 | 1.535.776.024 | 149.697.750 | 0 | 0 | 593.800.241 | 2.279.274.015 |
| perangkat keras pihak ketiga | 81,6 | 1.120.857.600 | 11.245.453 | 4.814.400 | 30.090.000 | 0 | 9.016.138 | 1.176.023.591 |
| lisensi pihak ketiga | 150 | 255.000.000 | 20.671.788 | 0 | 0 | 0 | 7.338.561 | 283.010.349 |

Beban pokok konsultasi = 3.738.307.955 + 0 + 288.964.032 + 1.451.610 = 4.028.723.596. Overhead tunai (K-38) = 416.295.351. Penagihan ulang perjalanan (K-15) = 149.697.750 × 70% × 9.800 ÷ 9.950 = 103.208.700.

### Februari

Kapasitas dan jam (K-10, K-21):

| Peran | Jam tersedia = (bulanan + lepas) × 8 × hadir | Jam kapasitas | Jam dibutuhkan | Utilisasi |
|---|---|---|---|---|
| konsultan senior | (16,9 + 0) × 8 × 17,5 = 2.366 | 2.406 | 1.594,88 | 0,674083 |
| konsultan menengah | (28,6 + 0) × 8 × 18 = 4.118,4 | 4.198,4 | 2.803,28 | 0,680672 |
| konsultan junior | (39 + 3) × 8 × 18 = 6.048 | 6.168 | 3.735,2 | 0,617593 |

Terserap = min(1; 8.133,36 ÷ 12.772,4) = 0,636792. Faktor serap = min(1; 0,680672 ÷ 0,75) = 0,907563.

Harga pengakuan (K-13): perangkat 66.400.000; lisensi 1.450.000; jam 420.000. Pendapatan neto (K-14, K-16):

| Lini | Ditagih | Kotor | Diskon | Potongan layanan | Neto |
|---|---|---|---|---|---|
| jam konsultasi dan implementasi | 7.000 | 2.940.000.000 | 147.000.000 | 27.930.000 | 2.765.070.000 |
| perangkat keras pihak ketiga | 12 | 796.800.000 | 15.936.000 | 0 | 780.864.000 |
| lisensi pihak ketiga | 220 | 319.000.000 | 0 | 0 | 319.000.000 |

Aset kontrak dan tagihan (K-19):

- jam orang (T&M): belum ditagih 2.765.070.000 × 12 ÷ 28 = 1.185.030.000; dari uang muka min(0 + 0; 2.765.070.000) = 0; tagihan 2.765.070.000 − (1.185.030.000 − 1.498.489.548) − 0 = 3.078.529.548; dasar piutang × (1 − 10%) = 2.770.676.594; dasar PPN (3.078.529.548 + 0) × (1 − 10%) = 2.770.676.594.
- perangkat dan lisensi pihak ketiga: belum ditagih 1.099.864.000 × 3 ÷ 28 = 117.842.571; dari uang muka min(0 + 0; 1.099.864.000) = 0; tagihan 1.099.864.000 − (117.842.571 − 168.042.581) − 0 = 1.150.064.009; dasar piutang × (1 − 0%) = 1.150.064.009; dasar PPN (1.150.064.009 + 0) × (1 − 0%) = 1.150.064.009.

Penjualan internal = 2.765.070.000 × 10% = 276.507.000.

Barang dijual kembali (K-23 sampai K-25):

| Barang | Stok awal | Dipakai | Target akhir | Dibeli | Harga beli | Nilai beli | Rata-rata | Nilai dipakai | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| perangkat keras untuk dijual kembali | 4,7854 | 9,8899 | 11,4794 | 16,5838 | 68.000.000 | 1.127.701.546 | 68.000.000 | 672.514.560 | 780.597.257 |
| lisensi untuk dijual kembali | 8,871 | 55 | 16,9643 | 63,0933 | 3.400.000 | 214.517.281 | 3.400.000 | 187.000.000 | 57.678.571 |

Kapitalisasi (K-28) = (153.083.616 + 382.895.400) × 65% × 15% = 52.257.954; amortisasi 2.903.220; saldo 450.806.344 + 52.257.954 − 2.903.220 = 500.161.079.

| Pool (K-29 sampai K-32) | Bagian dasar | Variabel | Tetap | Mengikuti kegiatan | Basis |
|---|---|---|---|---|---|
| upah tidak langsung | 84.578.698 | 16.915.740 | 67.662.958 | 0 | jam orang |
| gaji staf penyelia | 211.549.708 | 0 | 211.549.708 | 0 | jam orang |
| penyusutan peralatan layanan | 116.847.068 | 0 | 116.847.068 | 0 | jam lingkungan |
| pemeliharaan perangkat | 25.175.300 | 10.070.120 | 15.105.180 | 5.662.026 | jam lingkungan |
| kendaraan operasional | 12.084.144 | 6.042.072 | 6.042.072 | 8.190.391 | jam orang |
| lisensi perangkat lunak alat kerja | 60.420.720 | 0 | 60.420.720 | 0 | unit dikerjakan |
| utilitas operasi | 30.210.360 | 15.105.180 | 15.105.180 | 3.397.215 | jam lingkungan |
| asuransi tanggung gugat profesi | 15.105.180 | 0 | 15.105.180 | 0 | jam orang |
| pelatihan dan sertifikasi | 45.315.540 | 0 | 45.315.540 | 0 | jam orang |
| pemeliharaan fasilitas operasi | 20.140.240 | 0 | 20.140.240 | 0 | luas |

Beban kapasitas menganggur = tetap 573.293.847 × (1 − 0,907563) = 52.993.674. SDM LANGSUNG 2.853.314.240 × 65% = 1.854.654.256; menganggur × (1 − 0,636792) = 673.625.574.

| Beban pokok per lini (K-37) | Jam orang | Barang | Upah langsung | Perjalanan | Subkon | Lain | Overhead | Jumlah |
|---|---|---|---|---|---|---|---|---|
| jam konsultasi dan implementasi | 7.974,4 | 0 | 1.157.946.423 | 107.548.882 | 0 | 20.000.000 | 570.950.414 | 1.856.445.719 |
| perangkat keras pihak ketiga | 48,96 | 672.514.560 | 7.109.382 | 2.900.195 | 18.126.216 | 0 | 7.905.153 | 708.555.506 |
| lisensi pihak ketiga | 110 | 187.000.000 | 15.972.877 | 0 | 0 | 0 | 6.827.350 | 209.800.227 |

Beban pokok konsultasi = 2.774.801.451 + 52.993.674 + 673.625.574 + 2.903.220 = 3.504.323.918. Overhead tunai (K-38) = 374.276.408. Penagihan ulang perjalanan (K-15) = 107.548.882 × 70% × 7.000 ÷ 7.120 = 74.015.382.

### Maret

Kapasitas dan jam (K-10, K-21):

| Peran | Jam tersedia = (bulanan + lepas) × 8 × hadir | Jam kapasitas | Jam dibutuhkan | Utilisasi |
|---|---|---|---|---|
| konsultan senior | (16,9 + 0) × 8 × 20,5 = 2.771,6 | 2.811,6 | 2.369,92 | 0,855073 |
| konsultan menengah | (28,6 + 0) × 8 × 21 = 4.804,8 | 4.884,8 | 4.173,88 | 0,86869 |
| konsultan junior | (39 + 3) × 8 × 21 = 7.056 | 7.176 | 5.601,88 | 0,793917 |

Terserap = min(1; 12.145,68 ÷ 14.872,4) = 0,816659. Faktor serap = min(1; 0,86869 ÷ 0,75) = 1.

Harga pengakuan (K-13): perangkat 66.100.000; lisensi 1.450.000; jam 420.000. Pendapatan neto (K-14, K-16):

| Lini | Ditagih | Kotor | Diskon | Potongan layanan | Neto |
|---|---|---|---|---|---|
| jam konsultasi dan implementasi | 10.400 | 4.368.000.000 | 218.400.000 | 41.496.000 | 4.108.104.000 |
| perangkat keras pihak ketiga | 26 | 1.718.600.000 | 34.372.000 | 0 | 1.684.228.000 |
| lisensi pihak ketiga | 380 | 551.000.000 | 0 | 0 | 551.000.000 |

Aset kontrak dan tagihan (K-19):

- jam orang (T&M): belum ditagih 4.108.104.000 × 12 ÷ 31 = 1.590.233.806; dari uang muka min(0 + 400.000.000; 4.108.104.000) = 400.000.000; tagihan 4.108.104.000 − (1.590.233.806 − 1.185.030.000) − 400.000.000 = 3.302.900.194; dasar piutang × (1 − 10%) = 2.972.610.174; dasar PPN (3.302.900.194 + 400.000.000) × (1 − 10%) = 3.332.610.174.
- perangkat dan lisensi pihak ketiga: belum ditagih 2.235.228.000 × 3 ÷ 31 = 216.312.387; dari uang muka min(0 + 0; 2.235.228.000) = 0; tagihan 2.235.228.000 − (216.312.387 − 117.842.571) − 0 = 2.136.758.184; dasar piutang × (1 − 0%) = 2.136.758.184; dasar PPN (2.136.758.184 + 0) × (1 − 0%) = 2.136.758.184.

Penjualan internal = 4.108.104.000 × 10% = 410.810.400.

Barang dijual kembali (K-23 sampai K-25):

| Barang | Stok awal | Dipakai | Target akhir | Dibeli | Harga beli | Nilai beli | Rata-rata | Nilai dipakai | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| perangkat keras untuk dijual kembali | 11,4794 | 21,4282 | 10,3685 | 20,3173 | 69.500.000 | 1.412.049.090 | 68.958.463 | 1.477.652.973 | 714.993.374 |
| lisensi untuk dijual kembali | 16,9643 | 95 | 15,3226 | 93,3583 | 3.400.000 | 317.418.203 | 3.400.000 | 323.000.000 | 52.096.774 |

Kapitalisasi (K-28) = (153.083.616 + 382.895.400) × 65% × 15% = 52.257.954; amortisasi 4.354.830; saldo 500.161.079 + 52.257.954 − 4.354.830 = 548.064.203.

| Pool (K-29 sampai K-32) | Bagian dasar | Variabel | Tetap | Mengikuti kegiatan | Basis |
|---|---|---|---|---|---|
| upah tidak langsung | 84.578.698 | 16.915.740 | 67.662.958 | 0 | jam orang |
| gaji staf penyelia | 211.549.708 | 0 | 211.549.708 | 0 | jam orang |
| penyusutan peralatan layanan | 116.847.068 | 0 | 116.847.068 | 0 | jam lingkungan |
| pemeliharaan perangkat | 25.250.826 | 10.100.330 | 15.150.496 | 8.522.911 | jam lingkungan |
| kendaraan operasional | 12.120.396 | 6.060.198 | 6.060.198 | 12.267.538 | jam orang |
| lisensi perangkat lunak alat kerja | 60.601.982 | 0 | 60.601.982 | 0 | unit dikerjakan |
| utilitas operasi | 30.300.991 | 15.150.496 | 15.150.496 | 5.454.663 | jam lingkungan |
| asuransi tanggung gugat profesi | 15.150.496 | 0 | 15.150.496 | 0 | jam orang |
| pelatihan dan sertifikasi | 45.451.487 | 0 | 45.451.487 | 0 | jam orang |
| pemeliharaan fasilitas operasi | 20.200.661 | 0 | 20.200.661 | 0 | luas |

Beban kapasitas menganggur = tetap 573.825.549 × (1 − 1) = 0. SDM LANGSUNG 2.862.559.040 × 65% = 1.860.663.376; menganggur × (1 − 0,816659) = 341.135.798.

| Beban pokok per lini (K-37) | Jam orang | Barang | Upah langsung | Perjalanan | Subkon | Lain | Overhead | Jumlah |
|---|---|---|---|---|---|---|---|---|
| jam konsultasi dan implementasi | 11.849,6 | 0 | 1.482.485.459 | 160.292.243 | 0 | 0 | 628.023.833 | 2.270.801.535 |
| perangkat keras pihak ketiga | 106,08 | 1.477.652.973 | 13.271.508 | 6.302.606 | 39.391.288 | 0 | 11.638.245 | 1.548.256.620 |
| lisensi pihak ketiga | 190 | 323.000.000 | 23.770.611 | 0 | 0 | 0 | 8.635.347 | 355.405.959 |

Beban pokok konsultasi = 4.174.464.114 + 0 + 341.135.798 + 4.354.830 = 4.519.954.741. Overhead tunai (K-38) = 441.308.088. Penagihan ulang perjalanan (K-15) = 160.292.243 × 70% × 10.400 ÷ 10.580 = 110.295.608.

## 5. Proyek (E7)

### Januari

Volume terpasang (K-113): proyek harga tetap per milestone, analisis dan desain: 200; proyek harga tetap per milestone, pembangunan dan integrasi: 396; layanan terkelola berlangganan, analisis dan desain: 48; layanan terkelola berlangganan, operasi dan dukungan: 60 hari orang.

Lisensi dan cloud: dipakai 70,992, target 18,1626, diterima 59,1546 × 1.550.000 = 91.689.600; rata-rata 1.533.175,29; saldo 27.846.420; cadangan 1% 278.464, beban -171.536.

Subkontraktor 396 × 30% × 3.258.500 = 387.109.800. Jam lingkungan 2.864 × (1 − 15%) ÷ 2.736 = utilisasi 0,889766; faktor serap 1; menganggur 327.026.636 × (1 − faktor) = 0.

| Pool (K-129) | Bagian dasar | Variabel | Tetap | Mengikuti kegiatan | Basis |
|---|---|---|---|---|---|
| sdm tidak langsung proyek | 53.579.266 | 10.715.853 | 42.863.412 | 0 | jam orang |
| staf manajemen proyek | 134.013.390 | 0 | 134.013.390 | 0 | jam orang |
| penyusutan perangkat proyek | 44.333.333 | 0 | 44.333.333 | 0 | jam lingkungan |
| ruang tim proyek | 40.120.000 | 0 | 40.120.000 | 0 | luas |
| utilitas dan cloud dasar | 25.075.000 | 12.537.500 | 12.537.500 | 22.980.736 | jam lingkungan |
| pemeliharaan perangkat proyek | 15.045.000 | 6.018.000 | 9.027.000 | 8.617.776 | jam lingkungan |
| keamanan informasi | 20.060.000 | 0 | 20.060.000 | 0 | jam orang |
| asuransi proyek | 8.024.000 | 0 | 8.024.000 | 0 | nilai terpasang |
| pengamanan akses data | 10.030.000 | 0 | 10.030.000 | 0 | luas |
| uji mutu dan pengujian | 12.036.000 | 6.018.000 | 6.018.000 | 2.921.779 | nilai terpasang |

| Per kontrak | proyek harga tetap per milestone | layanan terkelola berlangganan |
|---|---|---|
| Jam orang | 3.817,6 | 864 |
| Jam lingkungan | 2.576 | 288 |
| Bahan | 61.928.016 | 46.915.164 |
| Upah langsung (35% SDM LANGSUNG) | 815.234.506 | 184.504.038 |
| Subkontraktor | 387.109.800 | 0 |
| Sewa kapasitas | 23.184.000 | 2.592.000 |
| Overhead | 329.078.349 | 67.757.931 |
| Overhead keterlambatan | 0 | 0 |
| Biaya transisi | 0 | 45.000.000 |
| **Biaya kontrak bulan ini** | 1.616.534.671 | 346.769.133 |
| Biaya kumulatif | 2.776.886.671 | 346.769.133 |
| Nilai terpasang bulan ini | 1.238.720.000 | 217.800.000 |
| Nilai terpasang kumulatif | 2.376.320.000 | 217.800.000 |
| Anggaran biaya langsung termasuk VO | 10.657.000.000 | 2.948.000.000 |
| Progres fisik | 0,222982 | 0,073881 |
| Sisa biaya langsung | 8.529.100.400 | 2.730.200.000 |
| Sisa overhead | 777.017.922 | 740.895.522 |
| EAC | 12.083.004.994 | 3.817.864.655 |
| Persentase penyelesaian | 0,229818 | 0,090828 |
| Nilai kontrak efektif | 14.000.000.000 | 7.000.000.000 |
| Pendapatan kumulatif | 3.217.445.778 | 635.796.224 |
| **Pendapatan bulan ini** | 1.847.558.485 | 635.796.224 |
| Termin bruto | 0 | 350.000.000 |
| Uang muka diterima | 0 | 1.050.000.000 |
| Pelunasan uang muka | 0 | 52.500.000 |
| Saldo uang muka | 1.260.000.000 | 997.500.000 |
| Retensi ditahan | 0 | 0 |
| Saldo retensi | 70.000.000 | 0 |
| Dasar piutang | 0 | 297.500.000 |
| Dasar PPN keluaran | 0 | 1.347.500.000 |
| Posisi neto kontrak (aset) | 1.817.445.778 | 285.796.224 |
| Beban garansi | 18.475.585 | 0 |
| Biaya perbaikan | 0 | 0 |
| Provisi garansi akhir | 32.174.458 | 0 |

Beban pokok proyek = 1.963.303.804 + garansi 18.475.585 + menganggur 0 + lisensi tidak terpakai -171.536 = 1.981.607.853. Pembelian proyek = 91.689.600 + 412.885.800 = 504.575.400. Pool tunai 164.910.291. Beban tender 10.500.000.

### Februari

Volume terpasang (K-113): proyek harga tetap per milestone, analisis dan desain: 200; proyek harga tetap per milestone, pembangunan dan integrasi: 252; layanan terkelola berlangganan, analisis dan desain: 32; layanan terkelola berlangganan, operasi dan dukungan: 60 hari orang.

Lisensi dan cloud: dipakai 56,304, target 32,895, diterima 71,0364 × 1.550.000 = 110.106.450; rata-rata 1.546.574,18; saldo 50.874.557; cadangan 1% 508.746, beban 230.281.

Subkontraktor 252 × 35% × 3.135.000 = 276.507.000. Jam lingkungan 1.984 × (1 − 15%) ÷ 2.599,2 = utilisasi 0,648815; faktor serap 0,763312; menganggur 346.034.220 × (1 − faktor) = 81.902.221.

| Pool (K-129) | Bagian dasar | Variabel | Tetap | Mengikuti kegiatan | Basis |
|---|---|---|---|---|---|
| sdm tidak langsung proyek | 53.579.266 | 10.715.853 | 42.863.412 | 0 | jam orang |
| staf manajemen proyek | 134.013.390 | 0 | 134.013.390 | 0 | jam orang |
| penyusutan perangkat proyek | 62.917.652 | 0 | 62.917.652 | 0 | jam lingkungan |
| ruang tim proyek | 40.280.480 | 0 | 40.280.480 | 0 | luas |
| utilitas dan cloud dasar | 25.175.300 | 12.587.650 | 12.587.650 | 15.983.294 | jam lingkungan |
| pemeliharaan perangkat proyek | 15.105.180 | 6.042.072 | 9.063.108 | 5.993.735 | jam lingkungan |
| keamanan informasi | 20.140.240 | 0 | 20.140.240 | 0 | jam orang |
| asuransi proyek | 8.056.096 | 0 | 8.056.096 | 0 | nilai terpasang |
| pengamanan akses data | 10.070.120 | 0 | 10.070.120 | 0 | luas |
| uji mutu dan pengujian | 12.084.144 | 6.042.072 | 6.042.072 | 2.209.062 | nilai terpasang |

| Per kontrak | proyek harga tetap per milestone | layanan terkelola berlangganan |
|---|---|---|
| Jam orang | 2.910,4 | 736 |
| Jam lingkungan | 1.712 | 272 |
| Bahan | 39.753.143 | 47.325.170 |
| Upah langsung (35% SDM LANGSUNG) | 797.087.543 | 201.572.441 |
| Subkontraktor | 276.507.000 | 0 |
| Sewa kapasitas | 15.408.000 | 2.448.000 |
| Overhead | 262.459.174 | 61.246.564 |
| Overhead keterlambatan | 0 | 0 |
| Biaya transisi | 0 | 0 |
| **Biaya kontrak bulan ini** | 1.391.214.860 | 312.592.175 |
| Biaya kumulatif | 4.168.101.532 | 659.361.308 |
| Nilai terpasang bulan ini | 904.640.000 | 192.200.000 |
| Nilai terpasang kumulatif | 3.280.960.000 | 410.000.000 |
| Anggaran biaya langsung termasuk VO | 10.657.000.000 | 2.948.000.000 |
| Progres fisik | 0,307869 | 0,139077 |
| Sisa biaya langsung | 7.597.321.200 | 2.538.000.000 |
| Sisa overhead | 692.130.994 | 688.738.128 |
| EAC | 12.457.553.725 | 3.886.099.435 |
| Persentase penyelesaian | 0,334584 | 0,169672 |
| Nilai kontrak efektif | 14.000.000.000 | 7.000.000.000 |
| Pendapatan kumulatif | 4.684.179.794 | 1.187.702.278 |
| **Pendapatan bulan ini** | 1.466.734.016 | 551.906.055 |
| Termin bruto | 2.100.000.000 | 350.000.000 |
| Uang muka diterima | 0 | 0 |
| Pelunasan uang muka | 210.000.000 | 52.500.000 |
| Saldo uang muka | 1.050.000.000 | 945.000.000 |
| Retensi ditahan | 105.000.000 | 0 |
| Saldo retensi | 175.000.000 | 0 |
| Dasar piutang | 1.785.000.000 | 297.500.000 |
| Dasar PPN keluaran | 1.890.000.000 | 297.500.000 |
| Posisi neto kontrak (aset) | 1.184.179.794 | 487.702.278 |
| Beban garansi | 14.667.340 | 0 |
| Biaya perbaikan | 0 | 0 |
| Provisi garansi akhir | 46.841.798 | 0 |

Beban pokok proyek = 1.703.807.035 + garansi 14.667.340 + menganggur 81.902.221 + lisensi tidak terpakai 230.281 = 1.800.606.877. Pembelian proyek = 110.106.450 + 294.363.000 = 404.469.450. Pool tunai 155.097.652. Beban tender 31.500.000.

### Maret

Volume terpasang (K-113): proyek harga tetap per milestone, analisis dan desain: 150; proyek harga tetap per milestone, pembangunan dan integrasi: 528; proyek harga tetap per milestone, operasi dan dukungan: 15; layanan terkelola berlangganan, operasi dan dukungan: 60 hari orang.

Lisensi dan cloud: dipakai 92,106, target 29,7116, diterima 88,9226 × 1.580.000 = 140.497.728; rata-rata 1.570.973,86; saldo 46.676.167; cadangan 1% 466.762, beban -41.984.

Subkontraktor 528 × 25% × 3.112.200 = 410.810.400. Jam lingkungan 3.618 × (1 − 25%) ÷ 3.009,6 = utilisasi 0,901615; faktor serap 1; menganggur 346.352.940 × (1 − faktor) = 0.

| Pool (K-129) | Bagian dasar | Variabel | Tetap | Mengikuti kegiatan | Basis |
|---|---|---|---|---|---|
| sdm tidak langsung proyek | 53.579.266 | 10.715.853 | 42.863.412 | 0 | jam orang |
| staf manajemen proyek | 134.013.390 | 0 | 134.013.390 | 0 | jam orang |
| penyusutan perangkat proyek | 62.917.652 | 0 | 62.917.652 | 0 | jam lingkungan |
| ruang tim proyek | 40.401.321 | 0 | 40.401.321 | 0 | luas |
| utilitas dan cloud dasar | 25.250.826 | 12.625.413 | 12.625.413 | 29.234.396 | jam lingkungan |
| pemeliharaan perangkat proyek | 15.150.496 | 6.060.198 | 9.090.297 | 10.962.899 | jam lingkungan |
| keamanan informasi | 20.200.661 | 0 | 20.200.661 | 0 | jam orang |
| asuransi proyek | 8.080.264 | 0 | 8.080.264 | 0 | nilai terpasang |
| pengamanan akses data | 10.100.330 | 0 | 10.100.330 | 0 | luas |
| uji mutu dan pengujian | 12.120.396 | 6.060.198 | 6.060.198 | 4.144.191 | nilai terpasang |

| Per kontrak | proyek harga tetap per milestone | layanan terkelola berlangganan |
|---|---|---|
| Jam orang | 4.488 | 480 |
| Jam lingkungan | 3.378 | 240 |
| Bahan | 96.624.318 | 48.071.800 |
| Upah langsung (35% SDM LANGSUNG) | 905.094.151 | 96.801.513 |
| Subkontraktor | 410.810.400 | 0 |
| Sewa kapasitas | 50.670.000 | 3.600.000 |
| Overhead | 380.038.725 | 46.117.363 |
| Overhead keterlambatan | 30.000.000 | 0 |
| Biaya transisi | 0 | 0 |
| **Biaya kontrak bulan ini** | 1.873.237.594 | 194.590.677 |
| Biaya kumulatif | 6.041.339.125 | 853.951.984 |
| Nilai terpasang bulan ini | 1.500.210.000 | 141.000.000 |
| Nilai terpasang kumulatif | 4.781.170.000 | 551.000.000 |
| Anggaran biaya langsung termasuk VO | 10.796.200.000 | 2.948.000.000 |
| Progres fisik | 0,442857 | 0,186906 |
| Sisa biaya langsung | 6.195.480.900 | 2.397.000.000 |
| Sisa overhead | 557.143.254 | 650.474.898 |
| EAC | 12.793.963.279 | 3.901.426.883 |
| Persentase penyelesaian | 0,472202 | 0,218882 |
| Nilai kontrak efektif | 14.192.000.000 | 7.000.000.000 |
| Pendapatan kumulatif | 6.701.495.306 | 1.532.173.759 |
| **Pendapatan bulan ini** | 2.017.315.512 | 344.471.480 |
| Termin bruto | 1.419.200.000 | 350.000.000 |
| Uang muka diterima | 0 | 0 |
| Pelunasan uang muka | 141.920.000 | 52.500.000 |
| Saldo uang muka | 908.080.000 | 892.500.000 |
| Retensi ditahan | 70.960.000 | 0 |
| Saldo retensi | 245.960.000 | 0 |
| Dasar piutang | 1.206.320.000 | 297.500.000 |
| Dasar PPN keluaran | 1.277.280.000 | 297.500.000 |
| Posisi neto kontrak (aset) | 1.782.295.306 | 482.173.759 |
| Beban garansi | 20.173.155 | 0 |
| Biaya perbaikan | 15.000.000 | 0 |
| Provisi garansi akhir | 52.014.953 | 0 |

Beban pokok proyek = 2.067.828.270 + garansi 20.173.155 + menganggur 0 + lisensi tidak terpakai -41.984 = 2.087.959.442. Pembelian proyek = 140.497.728 + 465.080.400 = 605.578.128. Pool tunai 175.645.780. Beban tender 12.000.000.

## 6. Laba rugi (K-100, K-142)

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Pendapatan neto jam orang (T&M) | 3.871.098.000 | 2.765.070.000 | 4.108.104.000 |
| Pendapatan neto perangkat dan lisensi pihak ketiga | 1.736.440.000 | 1.099.864.000 | 2.235.228.000 |
| Pendapatan neto proyek harga tetap dan milestone | 1.847.558.485 | 1.466.734.016 | 2.017.315.512 |
| Pendapatan neto layanan terkelola berlangganan | 635.796.224 | 551.906.055 | 344.471.480 |
| + Penagihan ulang perjalanan | 103.208.700 | 74.015.382 | 110.295.608 |
| − Penjualan internal | 387.109.800 | 276.507.000 | 410.810.400 |
| **Pendapatan bersih** | 7.806.991.608 | 5.681.082.453 | 8.404.604.200 |
| Beban pokok konsultasi | 4.028.723.596 | 3.504.323.918 | 4.519.954.741 |
| Beban pokok proyek | 1.981.607.853 | 1.800.606.877 | 2.087.959.442 |
| **Beban pokok penjualan** (sesudah eliminasi) | 5.623.221.649 | 5.028.423.796 | 6.197.103.783 |
| **Laba kotor** | 2.183.769.959 | 652.658.657 | 2.207.500.417 |
| Pengiriman | 24.000.000 | 17.400.000 | 30.450.000 |
| Komisi | 73.439.780 | 49.647.980 | 85.785.600 |
| Promosi | 40.120.000 | 40.280.480 | 40.401.321 |
| Listing | 4.000.000 | 4.000.000 | 4.000.000 |
| SDM JUAL | 145.341.216 | 145.341.216 | 145.341.216 |
| Penyusutan JUAL | 3.333.333 | 3.333.333 | 0 |
| Kerugian piutang | (2.085.239) | 18.727.199 | 6.179.388 |
| Beban penjualan engine | 15.500.000 | 36.500.000 | 17.000.000 |
| **Beban penjualan** | 303.649.091 | 315.230.208 | 329.157.526 |
| Beban umum tunai (173 juta × indeks) | 173.519.000 | 174.213.076 | 174.735.715 |
| SDM UMUM | 340.647.152 | 340.647.152 | 340.647.152 |
| Penyusutan UMUM | 6.250.000 | 6.250.000 | 6.250.000 |
| Imbalan kerja | 25.000.000 | 25.000.000 | 25.000.000 |
| Amortisasi dibayar di muka | 18.000.000 | 18.000.000 | 18.000.000 |
| Biaya bersama entitas | 5.000.000 | 5.000.000 | 5.000.000 |
| **Beban umum** | 568.416.152 | 569.110.228 | 569.632.867 |
| Lain-lain | (5.000.000) | 0 | 18.666.667 |
| **Laba usaha** | 1.306.704.716 | (231.681.779) | 1.327.376.691 |
| Penyusutan total | 137.701.610 | 192.251.273 | 190.369.549 |
| EBITDA | 1.444.406.326 | (39.430.506) | 1.517.746.240 |
| Beban keuangan bersih | 47.000.000 | 46.166.667 | 53.852.405 |
| **Laba sebelum pajak** | 1.259.704.716 | (277.848.445) | 1.273.524.286 |

Pajak (K-83, K-84):

- Januari: (1.259.704.716 + 10.000.000) × 22% = 279.335.038; dikurangi 0 = beban kini 279.335.038. Utang PPh 300.000.000 + 279.335.038 − 230.000.000 − 0 = 349.335.038. Tangguhan 38.000.000 − 40.000.000 = (2.000.000). Laba bersih 982.369.679.
- Februari: (981.856.271 + 20.000.000) × 22% = 220.408.380; dikurangi 279.335.038 = beban kini (58.926.658). Utang PPh 349.335.038 + (58.926.658) − 230.000.000 − 0 = 60.408.380. Tangguhan 40.000.000 − 42.000.000 = (2.000.000). Laba bersih (216.921.787).
- Maret: (2.255.380.557 + 30.000.000) × 22% = 502.783.723; dikurangi 220.408.380 = beban kini 282.375.343. Utang PPh 60.408.380 + 282.375.343 − 230.000.000 − 150.000.000 = (37.216.277). Tangguhan 42.000.000 − 45.000.000 = (3.000.000). Laba bersih 994.148.943.

## 7. PPN dan modal kerja (K-80 sampai K-96)

**Januari.** PPN keluaran = (6.001.245.026 + 103.208.700) × 11% = 671.489.910. Pembelian bersih = 1.391.429.161 + 504.575.400 − 387.109.800 = 1.508.894.761. Dasar non-bahan = 173.519.000 + 581.205.642 + 24.000.000 + 40.120.000 + 4.000.000 + 15.500.000 = 838.344.642. PPN masukan = (1.508.894.761 + 838.344.642 + 400.000.000) × 9,9% = 271.976.701. Saldo PPN = 350.000.000 + 671.489.910 − 271.976.701 − 350.000.000 = 399.513.209.

Piutang: jam orang (T&M) 2.495.347.606 × 1,11 × 40 ÷ 31 = 3.573.981.733 (cadangan 35.739.817); perangkat dan lisensi pihak ketiga 1.618.397.419 × 1,11 × 30 ÷ 31 = 1.738.472.067 (cadangan 26.077.081); proyek harga tetap dan milestone 0 × 1,11 × 45 ÷ 31 = 0 (cadangan 0); layanan terkelola berlangganan 297.500.000 × 1,11 × 30 ÷ 31 = 319.572.581 (cadangan 1.597.863). Utang usaha 1.508.894.761 × 1,099 × 30 ÷ 31 = 1.604.782.590. Utang lain 838.344.642 × 1,099 × 20 ÷ 31 = 594.413.394. Akrual (173.519.000 + 581.205.642) × 5 ÷ 31 = 121.729.781.

**Februari.** PPN keluaran = (6.108.240.603 + 74.015.382) × 11% = 680.048.158. Pembelian bersih = 1.342.218.827 + 404.469.450 − 276.507.000 = 1.470.181.277. Dasar non-bahan = 174.213.076 + 529.374.060 + 17.400.000 + 40.280.480 + 4.000.000 + 36.500.000 = 801.767.616. PPN masukan = (1.470.181.277 + 801.767.616 + 200.000.000) × 9,9% = 244.722.940. Saldo PPN = 399.513.209 + 680.048.158 − 244.722.940 − 399.513.209 = 435.325.218.

Piutang: jam orang (T&M) 2.770.676.594 × 1,11 × 40 ÷ 28 = 4.393.501.455 (cadangan 43.935.015); perangkat dan lisensi pihak ketiga 1.150.064.009 × 1,11 × 30 ÷ 28 = 1.367.754.697 (cadangan 20.516.320); proyek harga tetap dan milestone 1.785.000.000 × 1,11 × 45 ÷ 28 = 3.184.312.500 (cadangan 15.921.562); layanan terkelola berlangganan 297.500.000 × 1,11 × 30 ÷ 28 = 353.812.500 (cadangan 1.769.062). Utang usaha 1.470.181.277 × 1,099 × 30 ÷ 28 = 1.731.138.454. Utang lain 801.767.616 × 1,099 × 20 ÷ 28 = 629.387.579. Akrual (174.213.076 + 529.374.060) × 5 ÷ 28 = 125.640.560.

**Maret.** PPN keluaran = (7.044.148.359 + 110.295.608) × 11% = 786.988.836. Pembelian bersih = 1.729.467.292 + 605.578.128 − 410.810.400 = 1.924.235.021. Dasar non-bahan = 174.735.715 + 616.953.869 + 30.450.000 + 40.401.321 + 4.000.000 + 17.000.000 = 883.540.905. PPN masukan = (1.924.235.021 + 883.540.905 + 0) × 9,9% = 277.969.817. Saldo PPN = 435.325.218 + 786.988.836 − 277.969.817 − 435.325.218 = 509.019.020.

Piutang: jam orang (T&M) 2.972.610.174 × 1,11 × 40 ÷ 31 = 4.257.544.895 (cadangan 42.575.449); perangkat dan lisensi pihak ketiga 2.136.758.184 × 1,11 × 30 ÷ 31 = 2.295.291.856 (cadangan 34.429.378); proyek harga tetap dan milestone 1.206.320.000 × 1,11 × 45 ÷ 31 = 1.943.731.742 (cadangan 9.718.659); layanan terkelola berlangganan 297.500.000 × 1,11 × 30 ÷ 31 = 319.572.581 (cadangan 1.597.863). Utang usaha 1.924.235.021 × 1,099 × 30 ÷ 31 = 2.046.517.053. Utang lain 883.540.905 × 1,099 × 20 ÷ 31 = 626.459.003. Akrual (174.735.715 + 616.953.869) × 5 ÷ 31 = 127.691.868.

| Aset modal kerja | Januari | Februari | Maret |
|---|---|---|---|
| Piutang bruto | 5.632.026.380 | 9.299.381.152 | 8.816.141.073 |
| − Cadangan | 63.414.761 | 82.141.960 | 88.321.348 |
| Persediaan (K-94) | 383.139.517 | 888.641.640 | 813.299.554 |
| Pekerjaan belum ditagih | 1.666.532.129 | 1.302.872.571 | 1.806.546.194 |
| Uang muka perjalanan | 24.921.315 | 19.723.049 | 26.870.137 |
| Aset kontrak proyek | 2.103.242.001 | 1.671.882.072 | 2.264.469.065 |
| Piutang retensi | 70.000.000 | 175.000.000 | 245.960.000 |
| Uang muka pemasok | 20.000.000 | 20.000.000 | 15.000.000 |
| Dibayar di muka | 126.000.000 | 108.000.000 | 90.000.000 |
| **Jumlah** | 9.962.446.581 | 13.403.358.526 | 13.989.964.674 |

| Liabilitas modal kerja | Januari | Februari | Maret |
|---|---|---|---|
| Utang usaha | 1.604.782.590 | 1.731.138.454 | 2.046.517.053 |
| Utang lain-lain | 594.413.394 | 629.387.579 | 626.459.003 |
| Akrual | 121.729.781 | 125.640.560 | 127.691.868 |
| Utang THR | 2.406.730.000 | 2.662.460.000 | 0 |
| Utang gaji | 523.319.742 | 578.839.429 | 524.313.806 |
| Utang BPJS | 80.705.105 | 89.352.080 | 80.705.105 |
| Utang bonus | 1.322.865.001 | 0 | 127.865.000 |
| Imbalan kerja | 1.225.000.000 | 1.210.000.000 | 1.250.000.000 |
| Utang PPh (bertanda) | 349.335.038 | 60.408.380 | (37.216.277) |
| Saldo PPN (bertanda) | 399.513.209 | 435.325.218 | 509.019.020 |
| Provisi umum | 35.000.000 | 34.000.000 | 42.000.000 |
| Liabilitas kontrak konsultasi | 0 | 0 | 0 |
| Liabilitas kontrak proyek | 0 | 0 | 0 |
| Uang muka proyek | 2.257.500.000 | 1.995.000.000 | 1.800.580.000 |
| Provisi garansi | 32.174.458 | 46.841.798 | 52.014.953 |
| **Jumlah** | 10.953.068.317 | 9.598.393.497 | 7.149.949.530 |

## 8. Arus kas dan neraca (K-71, K-102, K-103)

| Arus kas | Januari | Februari | Maret |
|---|---|---|---|
| Laba bersih | 982.369.679 | (216.921.787) | 994.148.943 |
| + Penyusutan total | 137.701.610 | 192.251.273 | 190.369.549 |
| + Beban pajak tangguhan | (2.000.000) | (2.000.000) | (3.000.000) |
| − Laba pelepasan | 0 | 0 | 26.666.667 |
| − Kenaikan aset modal kerja | 1.659.396.581 | 3.440.911.945 | 586.606.148 |
| + Kenaikan liabilitas modal kerja | 2.038.159.963 | (1.354.674.820) | (2.448.443.967) |
| − Pengukuran kembali | 0 | 0 | 15.000.000 |
| **Operasi** | 1.496.834.670 | (4.822.257.279) | (1.895.198.289) |
| Hasil pelepasan | 0 | 0 | 260.000.000 |
| − Belanja modal | 400.000.000 | 200.000.000 | 0 |
| − Pengembangan dikapitalisasi | 52.257.954 | 52.257.954 | 52.257.954 |
| **Investasi** | (452.257.954) | (252.257.954) | 207.742.046 |
| − Angsuran | 100.000.000 | 100.000.000 | 100.000.000 |
| − Pokok sewa | 0 | 45.000.000 | 36.480.928 |
| − Dividen | 0 | 0 | 1.000.000.000 |
| **Pendanaan sebelum revolver** | (100.000.000) | (145.000.000) | (1.136.480.928) |
| Kas awal | 7.000.000.000 | 7.944.576.716 | 2.725.061.483 |
| Kas sebelum revolver | 7.944.576.716 | 2.725.061.483 | -98.875.688 |
| Penarikan revolver | 0 | 0 | 2.098.875.688 |
| **Kas akhir** | 7.944.576.716 | 2.725.061.483 | 2.000.000.000 |

| Neraca | Januari | Februari | Maret |
|---|---|---|---|
| Kas | 7.944.576.716 | 2.725.061.483 | 2.000.000.000 |
| Aset modal kerja | 9.962.446.581 | 13.403.358.526 | 13.989.964.674 |
| Aset tetap neto | 2.931.250.000 | 3.382.500.000 | 3.003.750.000 |
| Aset dalam penyelesaian | 400.000.000 | 0 | 0 |
| Aset hak guna | 0 | 933.755.226 | 893.157.173 |
| Aset pengembangan | 450.806.344 | 500.161.079 | 548.064.203 |
| Pajak tangguhan | 40.000.000 | 42.000.000 | 45.000.000 |
| **Jumlah aset** | 21.729.079.642 | 20.986.836.314 | 20.479.936.050 |
| Liabilitas modal kerja | 10.953.068.317 | 9.598.393.497 | 7.149.949.530 |
| Pinjaman | 5.900.000.000 | 5.800.000.000 | 7.798.875.688 |
| Liabilitas sewa | 0 | 929.353.280 | 892.872.351 |
| **Jumlah liabilitas** | 16.853.068.317 | 16.327.746.776 | 15.841.697.570 |
| Modal | 2.000.000.000 | 2.000.000.000 | 2.000.000.000 |
| Saldo laba | 2.876.011.325 | 2.659.089.537 | 2.653.238.480 |
| Akumulasi OCI | 0 | 0 | (15.000.000) |
| **Ekuitas** | 4.876.011.325 | 4.659.089.537 | 4.638.238.480 |
| Aset − liabilitas − ekuitas | 0 | 0 | 0 |

## 9. Pemeriksaan sendiri

113 butir identitas dihitung dalam pecahan penuh; 113 bernilai tepat nol. Termasuk: neraca, kas awal + arus bersih, mutasi stok, uang muka, provisi, aset pengembangan, pool habis teralokasi ditambah menganggur, dan subkontraktor internal sama dengan penjualan internal. Kas metode langsung cocok hanya setelah memperhitungkan celah eliminasi yang dijelaskan di `CATATAN-PENYUSUN.md` (Januari 109.848.955; Februari (31.345.955); Maret 80.520.381).
