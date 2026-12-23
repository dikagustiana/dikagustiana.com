# KUNCI PRD-71: pabrik farmasi rekaan (obat produksi sendiri, obat lisensi, jasa maklon)

Dihitung tangan oleh penyusun kunci dari `KEBIJAKAN.md` PRD-71 dan `masukan/*.csv` apa adanya (masukan tidak diubah). Tidak ada rumus registry, paket, skrip mesin, atau keluaran mesin yang dibaca. Hitungan: `/home/claude/skenario_prd71/kunci/hitung.py` (presisi pecahan penuh, K-01); `tulis.py` menulis `kunci.csv` dan `kunci_rinci.csv` (pembulatan hanya saat menulis); dokumen ini dibangkitkan `kunci_md.py`.

Angka di sini ditampilkan dengan 2 desimal (titik = ribuan, koma = desimal).

## 1. Cerita bisnis

Sebuah pabrik farmasi rekaan dengan tiga tahap produksi berurutan (granulasi dan pencampuran, kompresi dan pengisian, kemas), masing-masing dua lini dan dua shift 7,5 jam. Tiga produk: **obat produksi sendiri** (merek pabrik, bahan aktif impor), **obat lisensi prinsipal** (dibuat atas lisensi, royalti 6% dari pendapatan neto dengan minimum Rp450 jt per bulan), dan **jasa produksi maklon** (mengemas dan mencetak untuk pemberi maklon; bahan aktif dan eksipien milik pemberi maklon, pabrik hanya memasok kemasan, tarif Rp8.000/kotak). Obat dijual ke distributor, rumah sakit dan program jaminan, serta apotek dan klinik; sebagian rabat dan retur baru dikreditkan ke pembeli kemudian (liabilitas terutang). Barang retur dimusnahkan; sebagian kecil nilainya dicatat sebagai aset hak pengembalian. Ada cadangan usang bahan dan barang jadi, penghapusan barang kedaluwarsa di gudang, dan kapitalisasi 15% biaya SDM tidak langsung dan staf pabrik sebagai aset pengembangan (diamortisasi 60 bulan, saldo pembuka 40 bulan sisa).

Horizon Januari–Maret 2027, semua bulan BP. Kenaikan upah 6,5% di Januari; inflasi 0,3% per bulan. Kurs Rp16.200 / 16.350 / 16.300 per USD. Mesin kemas tambahan dibeli Januari (Rp2,5 M) dan Februari (Rp1,5 M), siap pakai Maret. Gudang karantina bahan disewa mulai Februari (PSAK 116). Kredit investasi cair Rp3 M di Januari; angsuran Rp500 jt per bulan. Prepaid Rp960 jt dibayar Januari (12 bulan). THR dibayar Maret. Dividen Rp5 M di Maret. Kas tidak pernah turun di bawah kas minimum Rp5 M, sehingga rekening koran tidak ditarik.

## 2. Angka masukan dalam bahasa biasa

| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah | Kurs |
|---|---|---|---|---|---|---|
| 2027-01 | 31 | 10 | 21 | 1.003000000 | 1.0650 | 16.200 |
| 2027-02 | 28 | 8 | 20 | 1.006009000 | 1.0650 | 16.350 |
| 2027-03 | 31 | 13 | 18 | 1.009027027 | 1.0650 | 16.300 |

### Penjualan per produk × kanal
| Produk | Kanal | Volume Jan / Feb / Mar (kotak) | Harga Jan / Feb / Mar | Rabat Jan / Feb / Mar | Retur |
|---|---|---|---|---|---|
| obat produksi sendiri | distributor | 210.000 / 250.000 / 260.000 | 32.000 / 32.000 / 32.000 | 10% / 8% / 8% | 1,5% |
| obat produksi sendiri | rumah sakit dan program jaminan | 80.000 / 95.000 / 105.000 | 28.000 / 28.000 / 28.000 | 5% / 5% / 5% | 0,5% |
| obat produksi sendiri | apotek dan klinik | 55.000 / 65.000 / 70.000 | 36.000 / 36.000 / 37.000 | 3% / 3% / 3% | 1% |
| obat lisensi prinsipal | distributor | 48.000 / 60.000 / 64.000 | 85.000 / 85.000 / 85.000 | 8% / 8% / 8% | 1,5% |
| obat lisensi prinsipal | rumah sakit dan program jaminan | 28.000 / 34.000 / 38.000 | 78.000 / 78.000 / 78.000 | 5% / 5% / 5% | 0,5% |
| obat lisensi prinsipal | apotek dan klinik | 14.000 / 18.000 / 20.000 | 92.000 / 92.000 / 92.000 | 3% / 3% / 3% | 1% |
| jasa produksi maklon | pemberi maklon | 150.000 / 180.000 / 190.000 | 8.000 / 8.000 / 8.000 | 0% / 0% / 0% | 0% |

Hari rabat terutang 60, hari retur terutang 45 (kedua obat). Porsi dipulihkan hak pengembalian 20% (sendiri), 25% (lisensi). Ongkos kirim per kotak: distributor 300, rumah sakit 450, apotek 600, pemberi maklon 0. Komisi 1% rumah sakit. Promosi dasar Rp2,2 M × indeks inflasi. Listing apotek Rp60 jt / 60 jt / 90 jt. DSO 45 / 90 / 30 / 30 hari; cadangan piutang 0,5% / 2% / 1% / 0,5%. Semua kanal kena PPN 11% penuh.

### Produksi
Jam mesin per unit masuk 0,0004 / 0,0005 / 0,0006 dan jam orang 0,0016 / 0,0015 / 0,0048 di tiga tahap, sama untuk ketiga produk. Henti 15% / 12% / 10%. Reject obat 1% / 1,5% / 0,5%, maklon 0,5% / 0,75% / 0,25%. Kapasitas normal 80%. Hari stok barang jadi 35 / 45 / 6; kedaluwarsa 0,2% / 0,3% / 0 dari stok awal; hari WIP 4 / 4 / 3. Luas 2.400 / 1.400 / 1.200. Energi 0,08 / 0,06 / 0,03 satuan per unit keluar tahap, Rp1.600 × indeks inflasi.

Resep per kotak: bahan aktif 0,0031 kg (sendiri), 0,009 kg (lisensi); eksipien 0,006 / 0,008 kg; kemasan 1 / 1 / 0,25 set. Rework 0,5% / 0,4% / 0. Selisih pakai 0,5% / 1% / 1,5%. Harga bahan aktif 80 USD × 1,05 bea masuk = 84 USD/kg × kurs; eksipien Rp90.000/kg; kemasan Rp2.200 (Jan–Feb), Rp2.300 (Mar). Hari stok bahan 75 / 30 / 30. Usang bahan 1% / 0,5% / 2%; usang barang jadi 1% / 1,5% / 0.

Pool dasar per bulan (harga Des 2026): listrik 450 jt, air 70 jt, pemeliharaan mesin 220 jt, pemeliharaan bangunan 60 jt, rumah tangga 90 jt, mutu dan laboratorium 650 jt, asuransi 90 jt. Tarif kegiatan per jam mesin: listrik 120.000, air 25.000, pemeliharaan mesin 60.000. Porsi variabel 40% / 30% / 30% (pool 4–6).

### SDM, beban umum, aset, pendanaan, pajak
| Kelompok | Orang | Gaji pokok + tunjangan | Lembur |
|---|---|---|---|
| LANGSUNG | 70 | 5.500.000 | 8% |
| TIDAK_LANGSUNG | 45 | 6.000.000 | 5% |
| STAF_PABRIK | 30 | 13.500.000 | 0% |
| JUAL | 80 | 10.500.000 | 0% |
| UMUM | 35 | 14.500.000 | 0% |

THR dan bonus faktor 1 (THR dibayar Maret, bonus Desember). BPJS: Kes 4% (batas 12 jt), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10 jt). Hari bayar gaji 5, BPJS 10, akrual 5. Imbalan kerja Rp45 jt/bulan. Beban umum: sewa kantor 70 jt, jasa profesional 110 jt, ATK 15 jt, perizinan 60 jt (× indeks inflasi). DPO bahan 60, DPO lain 30; porsi PPN masukan dapat dikreditkan 95%. PPh 22%, koreksi fiskal Rp30 jt/bulan, PPh 25 Rp450 jt/bulan. Pendapatan bunga Rp12 jt/bulan. Bunga kredit investasi 9,5%, rekening koran 11,5% (plafon Rp20 M). Sewa gudang Rp85 jt/bulan di muka, 36 bulan, diskonto 11%.

Saldo pembuka 31 Des 2026 diambil dari `saldo_awal.csv` dan `tb_awal.csv` (jumlah tb_awal = 0; neraca pembuka seimbang: aset 135.729.350.000 = liabilitas 44.954.800.000 + ekuitas 90.774.550.000).

## 3. Hitungan per bulan

### Januari 2027 (2027-01, 31 hari, 21 hari kerja)

**Rencana barang jadi dan alur unit (K-23, K-21a).** Target = jual bulan berikut × hari stok ÷ hari kalender; hapus = stok awal × % kedaluwarsa; produksi = jual + target + hapus − stok awal; input = produksi ÷ Π(1 − reject).
| Produk | Stok awal | Jual | Jual bln berikut | Target | Hapus | Produksi | Stok akhir | Input produksi |
|---|---|---|---|---|---|---|---|---|
| obat produksi sendiri | 400.000,00 | 345.000 | 410.000 | 410.000×35÷31 = 462.903,23 | 800,00 | 408.703,23 | 462.903,23 | 421.224,44 |
| obat lisensi prinsipal | 160.000,00 | 90.000 | 112.000 | 112.000×45÷31 = 162.580,65 | 480,00 | 93.060,65 | 162.580,65 | 95.911,69 |
| jasa produksi maklon | 30.000,00 | 150.000 | 180.000 | 180.000×6÷31 = 34.838,71 | 0,00 | 154.838,71 | 34.838,71 | 157.185,70 |

**Jam dan utilisasi (K-20, K-22, K-31).** granulasi dan pencampuran: tersedia 21×2×7,5×2×(1−henti) = 535,50 jam, jam mesin 269,73, utilisasi 50,37%; kompresi dan pengisian: tersedia 21×2×7,5×2×(1−henti) = 554,40 jam, jam mesin 334,18, utilisasi 60,28%; kemas: tersedia 21×2×7,5×2×(1−henti) = 567,00 jam, jam mesin 395,71, utilisasi 69,79%. Utilisasi penentu 69,79%; faktor serap = min(1; 0,697896 ÷ 0,8) = 0,872370. Jam mesin total 999,62, jam orang total 5.247,12.

**Bahan (K-25..K-27a).**
| Bahan | Stok awal | Pakai | Target (pakai bln berikut × hari ÷ hari kalender) | Beli | Harga | Beli Rp | Harga rata | Pakai Rp | Saldo akhir Rp | Cadangan usang |
|---|---|---|---|---|---|---|---|---|---|---|
| bahan aktif impor | 6.000,00 | 2.169,81 | 2.926,54×75÷31 = 7.080,35 | 3.250,16 | 1.360.800,00 | 4.422.824.286,18 | (8.100.000.000,00+4.422.824.286,18)÷(6.000,00+3.250,16) = 1.353.794,72 | 2.937.483.119,51 | 9.585.341.166,67 | 95.853.411,67 |
| eksipien dan bahan pembantu | 3.000,00 | 3.311,72 | 4.266,87×30÷31 = 4.129,22 | 4.440,95 | 90.000,00 | 399.685.333,02 | (270.000.000,00+399.685.333,02)÷(3.000,00+4.440,95) = 90.000,00 | 298.055.124,12 | 371.630.208,89 | 1.858.151,04 |
| kemasan primer dan sekunder | 650.000,00 | 562.251,93 | 711.846,69×30÷31 = 688.883,89 | 601.135,82 | 2.200,00 | 1.322.498.808,07 | (1.397.500.000,00+1.322.498.808,07)÷(650.000,00+601.135,82) = 2.174,02 | 1.222.348.964,85 | 1.497.649.843,22 | 29.952.996,86 |

**SDM (K-51..K-58).**
| Kelompok | Dasar upah | Gaji (+lembur) | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Bayar THR | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.857.500,00 | 442.827.000,00 | 34.168.750,00 | 34.168.750,00 | 43.216.635,00 | 554.381.135,00 | 71.423.709,68 | 13.940.850,00 | 0,00 | 322.968.750,00 |
| TIDAK_LANGSUNG | 6.390.000,00 | 301.927.500,00 | 23.962.500,00 | 23.962.500,00 | 30.307.770,00 | 380.160.270,00 | 48.697.983,87 | 9.776.700,00 | 0,00 | 226.462.500,00 |
| STAF_PABRIK | 14.377.500,00 | 431.325.000,00 | 35.943.750,00 | 35.943.750,00 | 39.982.155,00 | 543.194.655,00 | 69.568.548,39 | 12.897.469,35 | 0,00 | 339.743.750,00 |
| JUAL | 11.182.500,00 | 894.600.000,00 | 74.550.000,00 | 74.550.000,00 | 92.398.840,00 | 1.136.098.840,00 | 144.290.322,58 | 29.806.077,42 | 0,00 | 704.550.000,00 |
| UMUM | 15.442.500,00 | 540.487.500,00 | 45.040.625,00 | 45.040.625,00 | 48.338.132,50 | 678.906.882,50 | 87.175.403,23 | 15.592.945,97 | 0,00 | 425.640.625,00 |

**Pengembangan (K-29b).** Kapitalisasi = (380.160.270,00 + 543.194.655,00) × 1 × 15% = 138.503.238,75. Amortisasi = kapitalisasi baru 2.308.387,31 + cicilan saldo pembuka 6.000.000.000 ÷ 40 = 150.000.000,00 → 152.308.387,31. Saldo 6.000.000.000,00 + 138.503.238,75 − 152.308.387,31 = 5.986.194.851,44.

**Aset tetap, sewa, prepaid (K-61..K-65).** Penyusutan aset tetap: bangunan pabrik dan ruang bersih 250.000.000,00; mesin granulasi, cetak, dan kemas 300.000.000,00; peralatan laboratorium mutu 83.333.333,33; mesin kemas tambahan 0,00; kendaraan operasional 22.500.000,00; peralatan kantor 25.000.000,00. Belanja modal 2.500.000.000,00. Sewa: nilai kini 85.000.000 × (1 − (1+0,11/12)^−36) ÷ (0,11/12) × (1+0,11/12) = 2.620.113.865,80; bunga 0,00, bayar 0,00, liabilitas akhir 0,00, penyusutan hak guna 0,00, aset hak guna 0,00. Prepaid: amortisasi 105.000.000,00 (saldo pembuka 300.000.000 ÷ 12 = 25.000.000,00 + bayar Januari 960.000.000 ÷ 12), saldo 1.155.000.000,00.

**Pool overhead (K-29..K-32).**
| Pool | Nilai (K-32 butir 1) | Bagian kegiatan | Variabel | Tetap | Tetap terserap |
|---|---|---|---|---|---|
| SDM tidak langsung | 323.136.229,50 | 0,00 | 0,00 | 323.136.229,50 | 281.894.503,87 |
| staf pabrik | 461.715.456,75 | 0,00 | 0,00 | 461.715.456,75 | 402.786.929,25 |
| penyusutan pabrik | 633.333.333,33 | 0,00 | 0,00 | 633.333.333,33 | 552.501.296,62 |
| listrik pabrik | 451.350.000,00 | 120.314.052,56 | 180.540.000,00 | 270.810.000,00 | 236.246.646,53 |
| air dan utilitas | 70.210.000,00 | 25.065.427,62 | 21.063.000,00 | 49.147.000,00 | 42.874.391,41 |
| pemeliharaan mesin | 220.660.000,00 | 60.157.026,28 | 66.198.000,00 | 154.462.000,00 | 134.748.087,28 |
| pemeliharaan bangunan | 60.180.000,00 | 0,00 | 0,00 | 60.180.000,00 | 52.499.254,79 |
| rumah tangga pabrik | 90.270.000,00 | 0,00 | 0,00 | 90.270.000,00 | 78.748.882,18 |
| mutu dan laboratorium | 651.950.000,00 | 0,00 | 0,00 | 651.950.000,00 | 568.741.926,84 |
| asuransi pabrik | 90.270.000,00 | 0,00 | 0,00 | 90.270.000,00 | 78.748.882,18 |

Pool 1 = biaya SDM TIDAK_LANGSUNG × 85%; pool 2 = STAF_PABRIK × 85%; pool 3 = penyusutan aset PABRIK 633.333.333,33 + hak guna 0,00. Bagian kegiatan = tarif × jam mesin 999,62 × indeks inflasi. Beban kapasitas menganggur = Σ(tetap − terserap) = 355.483.218,63.

**Biaya produk dan barang jadi (K-28, K-33..K-35a, K-13b).**
| Produk | Bahan | Upah langsung (porsi jam orang) | Energi | Overhead (alokasi + kegiatan) | Biaya produksi | WIP akhir | Biaya selesai | Biaya/kotak | Beban pokok | Afkir | Saldo jadi | Cad. usang jadi | Aset hak | Beban hak |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| obat produksi sendiri | 2.921.163.045,50 | 345.607.181,65 | 112.765.272,65 | 1.673.997.437,49 + 128.190.687,92 | 5.181.723.625,21 | 5.181.723.625,21×4÷31 = 668.609.500,03 | 5.513.114.125,18 | (4.800.000.000,00+5.513.114.125,18)÷(400.000,00+408.703,23) = 12.752,66 | 4.399.666.354,29 | 10.202.124,88 | 5.903.245.646,01 | 59.032.456,46 | 4.100,00×12.752,66×porsi×45÷31 = 15.179.774,52 | -6.179.774,52 |
| obat lisensi prinsipal | 1.450.011.335,26 | 78.693.842,54 | 25.676.354,78 | 390.126.694,95 + 29.188.681,10 | 1.973.696.908,62 | 1.973.696.908,62×4÷31 = 254.670.568,85 | 2.219.026.339,77 | (3.440.000.000,00+2.219.026.339,77)÷(160.000,00+93.060,65) = 22.362,33 | 2.012.609.942,79 | 10.733.919,69 | 3.635.682.477,29 | 54.535.237,16 | 1.000,00×22.362,33×porsi×45÷31 = 8.115.362,67 | 3.884.637,33 |
| jasa produksi maklon | 86.712.827,72 | 130.080.110,81 | 42.480.259,41 | 633.467.668,52 + 48.157.137,43 | 940.898.003,89 | 940.898.003,89×3÷31 = 91.054.645,54 | 939.843.358,35 | (165.000.000,00+939.843.358,35)÷(30.000,00+154.838,71) = 5.977,34 | 896.600.631,12 | 0,00 | 208.242.727,23 | 0,00 | 0,00×5.977,34×porsi×45÷31 = 0,00 | 0,00 |

**Pendapatan, rabat dan retur terutang, royalti (K-10..K-16a).**
| Produk | Kotor | Rabat | Retur | Neto | Liab. rabat (×60÷hari) | Liab. retur (×45÷hari) | Royalti | Utang royalti (×45÷hari) |
|---|---|---|---|---|---|---|---|---|
| obat produksi sendiri | 10.940.000.000,00 | 843.400.000,00 | 120.566.000,00 | 9.976.034.000,00 | 1.632.387.096,77 | 175.015.161,29 | 0,00 | 0,00 |
| obat lisensi prinsipal | 7.552.000.000,00 | 474.240.000,00 | 79.171.600,00 | 6.998.588.400,00 | 917.883.870,97 | 114.926.516,13 | 450.000.000,00 | 653.225.806,45 |
| jasa produksi maklon | 1.200.000.000,00 | 0,00 | 0,00 | 1.200.000.000,00 | 0,00 | 0,00 | 0,00 | 0,00 |

Royalti lisensi = max(450.000.000; 6.998.588.400,00 × 6% = 419.915.304,00) = 450.000.000,00. Pendapatan bersih = Σ neto = 18.174.622.400,00.

**Beban pokok (K-37)** = beban pokok produk 7.308.876.928,20 + menganggur 355.483.218,63 + afkir 20.936.044,57 + amortisasi pengembangan 152.308.387,31 + royalti 450.000.000,00 + hak pengembalian -2.295.137,19 + usang 31.332.253,20 = **8.316.641.694,72**. Laba kotor = 9.857.980.705,28.

**Beban penjualan (K-44)** = kirim 167.400.000,00 + komisi 41.817.860,00 + promosi 2.206.600.000,00 + listing 60.000.000,00 + SDM JUAL 1.136.098.840,00 + penyusutan JUAL 22.500.000,00 + kerugian piutang 13.210.628,94 = **3.647.627.328,94**.

**Beban umum (K-45)** = beban umum tunai 255.765.000,00 + SDM UMUM 678.906.882,50 + penyusutan UMUM 25.000.000,00 + imbalan 45.000.000,00 + amortisasi prepaid 105.000.000,00 = **1.109.671.882,50**.

**Laba usaha** = 5.100.681.493,84; penyusutan total = aset tetap 680.833.333,33 + hak guna 0,00 + pengembangan 152.308.387,31 = 833.141.720,65; EBITDA 5.933.823.214,48. Beban keuangan = bunga kredit investasi 174.166.666,67 + rekening koran 0,00 + bunga sewa 0,00 − pendapatan bunga 12.000.000,00 = 162.166.666,67. Laba sebelum pajak 4.938.514.827,17. PPh tahun berjalan = (LSP kumulatif + koreksi kumulatif) 4.968.514.827,17 × 22% = 1.093.073.261,98; beban bulan ini 1.093.073.261,98. **Laba bersih 3.845.441.565,19**.

**PPN (K-80..K-82).** Keluaran = 18.174.622.400,00 × 11% = 1.999.208.464,00. Dasar non-bahan = beban umum tunai 255.765.000,00 + overhead tunai pool 4–10 1.840.426.506,45 + energi 180.921.886,84 + kirim + promosi + listing = 4.711.113.393,29. Masukan = (beli bahan 6.145.008.427,26 + 4.711.113.393,29 + capex 2.500.000.000,00) × 11% × 95% = 1.395.714.730,25. Setoran 900.000.000,00. Saldo 900.000.000,00 + 1.999.208.464,00 − 1.395.714.730,25 − 900.000.000,00 = 603.493.733,75. Utang PPh 0,00 + 1.093.073.261,98 − 450.000.000,00 = 643.073.261,98.

**Modal kerja (K-90..K-96).** Piutang distributor 15.556.324.877,42, rumah sakit dan program jaminan 13.476.142.625,81, apotek dan klinik 3.371.099.074,84, pemberi maklon 1.289.032.258,06; cadangan 387.460.628,94. Persediaan = bahan 11.454.621.218,79 + WIP 1.014.334.714,42 + jadi 9.747.170.850,53 − cadangan bahan 127.664.559,58 − cadangan jadi 113.567.693,62 = 21.974.894.530,54. Tagihan bruto 2.840.212.645,16, aset hak 23.295.137,19, prepaid 1.155.000.000,00 → **aset modal kerja 59.298.540.520,08**. Utang bahan 13.136.442.208,87, utang lain 5.035.572.331,83, akrual 367.276.353,76, THR 2.019.365.625,00, gaji 421.155.967,74, BPJS 82.014.042,74, bonus 213.665.625,00, imbalan 3.245.000.000,00, PPh 643.073.261,98, PPN 603.493.733,75, utang royalti 653.225.806,45, liab. rabat 2.550.270.967,74, liab. retur 289.941.677,42 → **liabilitas modal kerja 29.260.497.602,28**.

**Arus kas (K-103, K-71).** Operasi = laba bersih 3.845.441.565,19 + penyusutan 833.141.720,65 − kenaikan aset MK (59.298.540.520,08 − 54.489.350.000,00) + kenaikan liabilitas MK (29.260.497.602,28 − 22.954.800.000,00) = 6.175.090.368,04. Investasi = −capex 2.500.000.000,00 − kapitalisasi 138.503.238,75 = -2.638.503.238,75. Pendanaan sebelum rekening koran = cair 3.000.000.000,00 − angsuran 500.000.000,00 − pokok sewa 0,00 − dividen 0,00 = 2.500.000.000,00. Kas sebelum rekening koran 20.036.587.129,29 vs minimum 5.000.000.000,00 → rekening koran 0,00. Kas akhir 14.000.000.000,00 + 6.036.587.129,29 = **20.036.587.129,29** (cek metode langsung: 20.036.587.129,29).

**Neraca (K-102).** Aset = kas 20.036.587.129,29 + MK 59.298.540.520,08 + nilai buku aset tetap 60.559.166.666,67 + AdP 2.500.000.000,00 + hak guna 0,00 + pengembangan 5.986.194.851,44 = **148.380.489.167,47**. Liabilitas = MK 29.260.497.602,28 + pinjaman 24.500.000.000,00 + sewa 0,00 = **53.760.497.602,28**. Ekuitas = modal 60.000.000.000,00 + saldo laba (30.774.550.000,00 + 3.845.441.565,19 − 0,00) = **94.619.991.565,19**. Selisih = 0,00.

### Februari 2027 (2027-02, 28 hari, 20 hari kerja)

**Rencana barang jadi dan alur unit (K-23, K-21a).** Target = jual bulan berikut × hari stok ÷ hari kalender; hapus = stok awal × % kedaluwarsa; produksi = jual + target + hapus − stok awal; input = produksi ÷ Π(1 − reject).
| Produk | Stok awal | Jual | Jual bln berikut | Target | Hapus | Produksi | Stok akhir | Input produksi |
|---|---|---|---|---|---|---|---|---|
| obat produksi sendiri | 462.903,23 | 410.000 | 435.000 | 435.000×35÷28 = 543.750,00 | 925,81 | 491.772,58 | 543.750,00 | 506.838,74 |
| obat lisensi prinsipal | 162.580,65 | 112.000 | 122.000 | 122.000×45÷28 = 196.071,43 | 487,74 | 145.978,53 | 196.071,43 | 150.450,79 |
| jasa produksi maklon | 34.838,71 | 180.000 | 190.000 | 190.000×6÷28 = 40.714,29 | 0,00 | 185.875,58 | 40.714,29 | 188.693,02 |

**Jam dan utilisasi (K-20, K-22, K-31).** granulasi dan pencampuran: tersedia 20×2×7,5×2×(1−henti) = 510,00 jam, jam mesin 338,39, utilisasi 66,35%; kompresi dan pengisian: tersedia 20×2×7,5×2×(1−henti) = 528,00 jam, jam mesin 419,23, utilisasi 79,4%; kemas: tersedia 20×2×7,5×2×(1−henti) = 540,00 jam, jam mesin 496,38, utilisasi 91,92%. Utilisasi penentu 91,92%; faktor serap = min(1; 0,919219 ÷ 0,8) = 1,000000. Jam mesin total 1.254,00, jam orang total 6.582,30.

**Bahan (K-25..K-27a).**
| Bahan | Stok awal | Pakai | Target (pakai bln berikut × hari ÷ hari kalender) | Beli | Harga | Beli Rp | Harga rata | Pakai Rp | Saldo akhir Rp | Cadangan usang |
|---|---|---|---|---|---|---|---|---|---|---|
| bahan aktif impor | 7.080,35 | 2.926,54 | 2.187,17×75÷28 = 5.858,48 | 1.704,68 | 1.373.400,00 | 2.341.206.281,56 | (9.585.341.166,67+2.341.206.281,56)÷(7.080,35+1.704,68) = 1.357.599,00 | 3.973.074.411,61 | 7.953.473.036,62 | 79.534.730,37 |
| eksipien dan bahan pembantu | 4.129,22 | 4.266,87 | 3.242,42×30÷28 = 3.474,02 | 3.611,66 | 90.000,00 | 325.049.630,99 | (371.630.208,89+325.049.630,99)÷(4.129,22+3.611,66) = 90.000,00 | 384.017.882,52 | 312.661.957,36 | 1.563.309,79 |
| kemasan primer dan sekunder | 688.883,89 | 711.846,69 | 555.021,59×30÷28 = 594.665,99 | 617.628,79 | 2.200,00 | 1.358.783.336,37 | (1.497.649.843,22+1.358.783.336,37)÷(688.883,89+617.628,79) = 2.186,30 | 1.556.312.870,04 | 1.300.120.309,56 | 26.002.406,19 |

**SDM (K-51..K-58).**
| Kelompok | Dasar upah | Gaji (+lembur) | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Bayar THR | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.857.500,00 | 442.827.000,00 | 34.168.750,00 | 34.168.750,00 | 43.216.635,00 | 554.381.135,00 | 79.076.250,00 | 15.434.512,50 | 0,00 | 357.137.500,00 |
| TIDAK_LANGSUNG | 6.390.000,00 | 301.927.500,00 | 23.962.500,00 | 23.962.500,00 | 30.307.770,00 | 380.160.270,00 | 53.915.625,00 | 10.824.203,57 | 0,00 | 250.425.000,00 |
| STAF_PABRIK | 14.377.500,00 | 431.325.000,00 | 35.943.750,00 | 35.943.750,00 | 39.982.155,00 | 543.194.655,00 | 77.022.321,43 | 14.279.341,07 | 0,00 | 375.687.500,00 |
| JUAL | 11.182.500,00 | 894.600.000,00 | 74.550.000,00 | 74.550.000,00 | 92.398.840,00 | 1.136.098.840,00 | 159.750.000,00 | 32.999.585,71 | 0,00 | 779.100.000,00 |
| UMUM | 15.442.500,00 | 540.487.500,00 | 45.040.625,00 | 45.040.625,00 | 48.338.132,50 | 678.906.882,50 | 96.515.625,00 | 17.263.618,75 | 0,00 | 470.681.250,00 |

**Pengembangan (K-29b).** Kapitalisasi = (380.160.270,00 + 543.194.655,00) × 1 × 15% = 138.503.238,75. Amortisasi = kapitalisasi baru 4.616.774,62 + cicilan saldo pembuka 6.000.000.000 ÷ 40 = 150.000.000,00 → 154.616.774,62. Saldo 5.986.194.851,44 + 138.503.238,75 − 154.616.774,62 = 5.970.081.315,56.

**Aset tetap, sewa, prepaid (K-61..K-65).** Penyusutan aset tetap: bangunan pabrik dan ruang bersih 250.000.000,00; mesin granulasi, cetak, dan kemas 300.000.000,00; peralatan laboratorium mutu 83.333.333,33; mesin kemas tambahan 0,00; kendaraan operasional 22.500.000,00; peralatan kantor 25.000.000,00. Belanja modal 1.500.000.000,00. Sewa: nilai kini 85.000.000 × (1 − (1+0,11/12)^−36) ÷ (0,11/12) × (1+0,11/12) = 2.620.113.865,80; bunga 0,00, bayar 85.000.000,00, liabilitas akhir 2.535.113.865,80, penyusutan hak guna 72.780.940,72, aset hak guna 2.547.332.925,08. Prepaid: amortisasi 105.000.000,00 (saldo pembuka 300.000.000 ÷ 12 = 25.000.000,00 + bayar Januari 960.000.000 ÷ 12), saldo 1.050.000.000,00.

**Pool overhead (K-29..K-32).**
| Pool | Nilai (K-32 butir 1) | Bagian kegiatan | Variabel | Tetap | Tetap terserap |
|---|---|---|---|---|---|
| SDM tidak langsung | 323.136.229,50 | 0,00 | 0,00 | 323.136.229,50 | 323.136.229,50 |
| staf pabrik | 461.715.456,75 | 0,00 | 0,00 | 461.715.456,75 | 461.715.456,75 |
| penyusutan pabrik | 706.114.274,05 | 0,00 | 0,00 | 706.114.274,05 | 706.114.274,05 |
| listrik pabrik | 452.704.050,00 | 151.384.777,65 | 181.081.620,00 | 271.622.430,00 | 271.622.430,00 |
| air dan utilitas | 70.420.630,00 | 31.538.495,34 | 21.126.189,00 | 49.294.441,00 | 49.294.441,00 |
| pemeliharaan mesin | 221.321.980,00 | 75.692.388,83 | 66.396.594,00 | 154.925.386,00 | 154.925.386,00 |
| pemeliharaan bangunan | 60.360.540,00 | 0,00 | 0,00 | 60.360.540,00 | 60.360.540,00 |
| rumah tangga pabrik | 90.540.810,00 | 0,00 | 0,00 | 90.540.810,00 | 90.540.810,00 |
| mutu dan laboratorium | 653.905.850,00 | 0,00 | 0,00 | 653.905.850,00 | 653.905.850,00 |
| asuransi pabrik | 90.540.810,00 | 0,00 | 0,00 | 90.540.810,00 | 90.540.810,00 |

Pool 1 = biaya SDM TIDAK_LANGSUNG × 85%; pool 2 = STAF_PABRIK × 85%; pool 3 = penyusutan aset PABRIK 633.333.333,33 + hak guna 72.780.940,72. Bagian kegiatan = tarif × jam mesin 1.254,00 × indeks inflasi. Beban kapasitas menganggur = Σ(tetap − terserap) = 0,00.

**Biaya produk dan barang jadi (K-28, K-33..K-35a, K-13b).**
| Produk | Bahan | Upah langsung (porsi jam orang) | Energi | Overhead (alokasi + kegiatan) | Biaya produksi | WIP akhir | Biaya selesai | Biaya/kotak | Beban pokok | Afkir | Saldo jadi | Cad. usang jadi | Aset hak | Beban hak |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| obat produksi sendiri | 3.527.155.274,23 | 331.499.138,88 | 136.091.986,15 | 1.864.773.742,92 + 154.708.315,03 | 6.014.228.457,21 | 6.014.228.457,21×4÷28 = 859.175.493,89 | 5.823.662.463,35 | (5.903.245.646,01+5.823.662.463,35)÷(462.903,23+491.772,58) = 12.283,65 | 5.036.298.492,48 | 11.372.286,92 | 6.679.237.329,96 | 66.792.373,30 | 4.875,00×12.283,65×porsi×45÷28 = 19.248.048,46 | -4.068.273,94 |
| obat lisensi prinsipal | 2.281.567.816,24 | 98.402.711,64 | 40.397.753,42 | 561.842.835,29 + 45.923.852,97 | 3.028.134.969,55 | 3.028.134.969,55×4÷28 = 432.590.709,94 | 2.850.214.828,47 | (3.635.682.477,29+2.850.214.828,47)÷(162.580,65+145.978,53) = 21.019,95 | 2.354.234.026,01 | 10.252.309,47 | 4.121.410.970,28 | 61.821.164,55 | 1.250,00×21.019,95×porsi×45÷28 = 10.556.892,85 | -2.441.530,18 |
| jasa produksi maklon | 104.682.073,69 | 124.479.284,48 | 51.148.261,52 | 704.144.052,09 + 57.983.493,83 | 1.042.437.165,61 | 1.042.437.165,61×3÷28 = 111.689.696,32 | 1.021.802.114,83 | (208.242.727,23+1.021.802.114,83)÷(34.838,71+185.875,58) = 5.573,02 | 1.003.143.366,34 | 0,00 | 226.901.475,72 | 0,00 | 0,00×5.573,02×porsi×45÷28 = 0,00 | 0,00 |

**Pendapatan, rabat dan retur terutang, royalti (K-10..K-16a).**
| Produk | Kotor | Rabat | Retur | Neto | Liab. rabat (×60÷hari) | Liab. retur (×45÷hari) | Royalti | Utang royalti (×45÷hari) |
|---|---|---|---|---|---|---|---|---|
| obat produksi sendiri | 13.000.000.000,00 | 843.200.000,00 | 145.733.000,00 | 12.011.067.000,00 | 1.806.857.142,86 | 234.213.750,00 | 0,00 | 0,00 |
| obat lisensi prinsipal | 9.408.000.000,00 | 590.280.000,00 | 99.040.200,00 | 8.718.679.800,00 | 1.264.885.714,29 | 159.171.750,00 | 523.120.788,00 | 840.729.837,86 |
| jasa produksi maklon | 1.440.000.000,00 | 0,00 | 0,00 | 1.440.000.000,00 | 0,00 | 0,00 | 0,00 | 0,00 |

Royalti lisensi = max(450.000.000; 8.718.679.800,00 × 6% = 523.120.788,00) = 523.120.788,00. Pendapatan bersih = Σ neto = 22.169.746.800,00.

**Beban pokok (K-37)** = beban pokok produk 8.393.675.884,83 + menganggur 0,00 + afkir 21.624.596,39 + amortisasi pengembangan 154.616.774,62 + royalti 523.120.788,00 + hak pengembalian -6.509.804,13 + usang -5.518.269,00 = **9.081.009.970,72**. Laba kotor = 13.088.736.829,28.

**Beban penjualan (K-44)** = kirim 200.850.000,00 + komisi 50.211.680,00 + promosi 2.213.219.800,00 + listing 60.000.000,00 + SDM JUAL 1.136.098.840,00 + penyusutan JUAL 22.500.000,00 + kerugian piutang 130.922.633,18 = **3.813.802.953,18**.

**Beban umum (K-45)** = beban umum tunai 256.532.295,00 + SDM UMUM 678.906.882,50 + penyusutan UMUM 25.000.000,00 + imbalan 45.000.000,00 + amortisasi prepaid 105.000.000,00 = **1.110.439.177,50**.

**Laba usaha** = 8.164.494.698,60; penyusutan total = aset tetap 680.833.333,33 + hak guna 72.780.940,72 + pengembangan 154.616.774,62 = 908.231.048,67; EBITDA 9.072.725.747,27. Beban keuangan = bunga kredit investasi 193.958.333,33 + rekening koran 0,00 + bunga sewa 0,00 − pendapatan bunga 12.000.000,00 = 181.958.333,33. Laba sebelum pajak 7.982.536.365,27. PPh tahun berjalan = (LSP kumulatif + koreksi kumulatif) 12.981.051.192,44 × 22% = 2.855.831.262,34; beban bulan ini 1.762.758.000,36. **Laba bersih 6.219.778.364,91**.

**PPN (K-80..K-82).** Keluaran = 22.169.746.800,00 × 11% = 2.438.672.148,00. Dasar non-bahan = beban umum tunai 256.532.295,00 + overhead tunai pool 4–10 1.898.410.331,83 + energi 227.638.001,09 + kirim + promosi + listing = 4.856.650.427,91. Masukan = (beli bahan 4.025.039.248,92 + 4.856.650.427,91 + capex 1.500.000.000,00) × 11% × 95% = 1.084.886.571,23. Setoran 603.493.733,75. Saldo 603.493.733,75 + 2.438.672.148,00 − 1.084.886.571,23 − 603.493.733,75 = 1.353.785.576,77. Utang PPh 643.073.261,98 + 1.762.758.000,36 − 450.000.000,00 = 1.955.831.262,34.

**Modal kerja (K-90..K-96).** Piutang distributor 21.177.408.535,71, rumah sakit dan program jaminan 17.914.810.114,29, apotek dan klinik 4.563.716.001,43, pemberi maklon 1.712.571.428,57; cadangan 518.383.262,12. Persediaan = bahan 9.566.255.303,54 + WIP 1.403.455.900,14 + jadi 11.027.549.775,97 − cadangan bahan 107.100.446,34 − cadangan jadi 128.613.537,85 = 21.761.546.995,44. Tagihan bruto 3.465.128.357,14, aset hak 29.804.941,32, prepaid 1.050.000.000,00 → **aset modal kerja 71.156.603.111,78**. Utang bahan 9.526.405.393,77, utang lain 5.747.325.426,03, akrual 425.460.826,41, THR 2.233.031.250,00, gaji 466.279.821,43, BPJS 90.801.261,61, bonus 427.331.250,00, imbalan 3.290.000.000,00, PPh 1.955.831.262,34, PPN 1.353.785.576,77, utang royalti 840.729.837,86, liab. rabat 3.071.742.857,14, liab. retur 393.385.500,00 → **liabilitas modal kerja 29.822.110.263,36**.

**Arus kas (K-103, K-71).** Operasi = laba bersih 6.219.778.364,91 + penyusutan 908.231.048,67 − kenaikan aset MK (71.156.603.111,78 − 59.298.540.520,08) + kenaikan liabilitas MK (29.822.110.263,36 − 29.260.497.602,28) = -4.168.440.517,04. Investasi = −capex 1.500.000.000,00 − kapitalisasi 138.503.238,75 = -1.638.503.238,75. Pendanaan sebelum rekening koran = cair 0,00 − angsuran 500.000.000,00 − pokok sewa 85.000.000,00 − dividen 0,00 = -585.000.000,00. Kas sebelum rekening koran 13.644.643.373,50 vs minimum 5.000.000.000,00 → rekening koran 0,00. Kas akhir 20.036.587.129,29 + -6.391.943.755,79 = **13.644.643.373,50** (cek metode langsung: 13.644.643.373,50).

**Neraca (K-102).** Aset = kas 13.644.643.373,50 + MK 71.156.603.111,78 + nilai buku aset tetap 59.878.333.333,33 + AdP 4.000.000.000,00 + hak guna 2.547.332.925,08 + pengembangan 5.970.081.315,56 = **157.196.994.059,26**. Liabilitas = MK 29.822.110.263,36 + pinjaman 24.000.000.000,00 + sewa 2.535.113.865,80 = **56.357.224.129,16**. Ekuitas = modal 60.000.000.000,00 + saldo laba (34.619.991.565,19 + 6.219.778.364,91 − 0,00) = **100.839.769.930,10**. Selisih = 0,00.

### Maret 2027 (2027-03, 31 hari, 18 hari kerja)

**Rencana barang jadi dan alur unit (K-23, K-21a).** Target = jual bulan berikut × hari stok ÷ hari kalender; hapus = stok awal × % kedaluwarsa; produksi = jual + target + hapus − stok awal; input = produksi ÷ Π(1 − reject).
| Produk | Stok awal | Jual | Jual bln berikut | Target | Hapus | Produksi | Stok akhir | Input produksi |
|---|---|---|---|---|---|---|---|---|
| obat produksi sendiri | 543.750,00 | 435.000 | 435.000 | 435.000×35÷31 = 491.129,03 | 1.087,50 | 383.466,53 | 491.129,03 | 395.214,58 |
| obat lisensi prinsipal | 196.071,43 | 122.000 | 122.000 | 122.000×45÷31 = 177.096,77 | 588,21 | 103.613,56 | 177.096,77 | 106.787,91 |
| jasa produksi maklon | 40.714,29 | 190.000 | 190.000 | 190.000×6÷31 = 36.774,19 | 0,00 | 186.059,91 | 36.774,19 | 188.880,14 |

**Jam dan utilisasi (K-20, K-22, K-31).** granulasi dan pencampuran: tersedia 18×2×7,5×2×(1−henti) = 459,00 jam, jam mesin 276,35, utilisasi 60,21%; kompresi dan pengisian: tersedia 18×2×7,5×2×(1−henti) = 475,20 jam, jam mesin 342,46, utilisasi 72,07%; kemas: tersedia 18×2×7,5×2×(1−henti) = 486,00 jam, jam mesin 405,63, utilisasi 83,46%. Utilisasi penentu 83,46%; faktor serap = min(1; 0,834635 ÷ 0,8) = 1,000000. Jam mesin total 1.024,44, jam orang total 5.377,85.

**Bahan (K-25..K-27a).**
| Bahan | Stok awal | Pakai | Target (pakai bln berikut × hari ÷ hari kalender) | Beli | Harga | Beli Rp | Harga rata | Pakai Rp | Saldo akhir Rp | Cadangan usang |
|---|---|---|---|---|---|---|---|---|---|---|
| bahan aktif impor | 5.858,48 | 2.187,17 | 2.187,17×75÷31 = 5.291,53 | 1.620,22 | 1.369.200,00 | 2.218.401.805,59 | (7.953.473.036,62+2.218.401.805,59)÷(5.858,48+1.620,22) = 1.360.112,29 | 2.974.793.585,93 | 7.197.081.256,28 | 71.970.812,56 |
| eksipien dan bahan pembantu | 3.474,02 | 3.242,42 | 3.242,42×30÷31 = 3.137,83 | 2.906,22 | 90.000,00 | 261.560.218,09 | (312.661.957,36+261.560.218,09)÷(3.474,02+2.906,22) = 90.000,00 | 291.817.826,87 | 282.404.348,58 | 1.412.021,74 |
| kemasan primer dan sekunder | 594.665,99 | 555.021,59 | 555.021,59×30÷31 = 537.117,67 | 497.473,27 | 2.300,00 | 1.144.188.524,27 | (1.300.120.309,56+1.144.188.524,27)÷(594.665,99+497.473,27) = 2.238,09 | 1.242.189.735,22 | 1.202.119.098,60 | 24.042.381,97 |

**SDM (K-51..K-58).**
| Kelompok | Dasar upah | Gaji (+lembur) | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Bayar THR | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.857.500,00 | 442.827.000,00 | 34.168.750,00 | 34.168.750,00 | 43.216.635,00 | 554.381.135,00 | 71.423.709,68 | 13.940.850,00 | 391.306.250,00 | 0,00 |
| TIDAK_LANGSUNG | 6.390.000,00 | 301.927.500,00 | 23.962.500,00 | 23.962.500,00 | 30.307.770,00 | 380.160.270,00 | 48.697.983,87 | 9.776.700,00 | 274.387.500,00 | 0,00 |
| STAF_PABRIK | 14.377.500,00 | 431.325.000,00 | 35.943.750,00 | 35.943.750,00 | 39.982.155,00 | 543.194.655,00 | 69.568.548,39 | 12.897.469,35 | 411.631.250,00 | 0,00 |
| JUAL | 11.182.500,00 | 894.600.000,00 | 74.550.000,00 | 74.550.000,00 | 92.398.840,00 | 1.136.098.840,00 | 144.290.322,58 | 29.806.077,42 | 853.650.000,00 | 0,00 |
| UMUM | 15.442.500,00 | 540.487.500,00 | 45.040.625,00 | 45.040.625,00 | 48.338.132,50 | 678.906.882,50 | 87.175.403,23 | 15.592.945,97 | 515.721.875,00 | 0,00 |

**Pengembangan (K-29b).** Kapitalisasi = (380.160.270,00 + 543.194.655,00) × 1 × 15% = 138.503.238,75. Amortisasi = kapitalisasi baru 6.925.161,94 + cicilan saldo pembuka 6.000.000.000 ÷ 40 = 150.000.000,00 → 156.925.161,94. Saldo 5.970.081.315,56 + 138.503.238,75 − 156.925.161,94 = 5.951.659.392,38.

**Aset tetap, sewa, prepaid (K-61..K-65).** Penyusutan aset tetap: bangunan pabrik dan ruang bersih 250.000.000,00; mesin granulasi, cetak, dan kemas 300.000.000,00; peralatan laboratorium mutu 83.333.333,33; mesin kemas tambahan 33.333.333,33; kendaraan operasional 22.500.000,00; peralatan kantor 25.000.000,00. Belanja modal 0,00. Sewa: nilai kini 85.000.000 × (1 − (1+0,11/12)^−36) ÷ (0,11/12) × (1+0,11/12) = 2.620.113.865,80; bunga 23.238.543,77, bayar 85.000.000,00, liabilitas akhir 2.473.352.409,57, penyusutan hak guna 72.780.940,72, aset hak guna 2.474.551.984,36. Prepaid: amortisasi 105.000.000,00 (saldo pembuka 300.000.000 ÷ 12 = 25.000.000,00 + bayar Januari 960.000.000 ÷ 12), saldo 945.000.000,00.

**Pool overhead (K-29..K-32).**
| Pool | Nilai (K-32 butir 1) | Bagian kegiatan | Variabel | Tetap | Tetap terserap |
|---|---|---|---|---|---|
| SDM tidak langsung | 323.136.229,50 | 0,00 | 0,00 | 323.136.229,50 | 323.136.229,50 |
| staf pabrik | 461.715.456,75 | 0,00 | 0,00 | 461.715.456,75 | 461.715.456,75 |
| penyusutan pabrik | 739.447.607,38 | 0,00 | 0,00 | 739.447.607,38 | 739.447.607,38 |
| listrik pabrik | 454.062.162,15 | 124.043.066,35 | 181.624.864,86 | 272.437.297,29 | 272.437.297,29 |
| air dan utilitas | 70.631.891,89 | 25.842.305,49 | 21.189.567,57 | 49.442.324,32 | 49.442.324,32 |
| pemeliharaan mesin | 221.985.945,94 | 62.021.533,18 | 66.595.783,78 | 155.390.162,16 | 155.390.162,16 |
| pemeliharaan bangunan | 60.541.621,62 | 0,00 | 0,00 | 60.541.621,62 | 60.541.621,62 |
| rumah tangga pabrik | 90.812.432,43 | 0,00 | 0,00 | 90.812.432,43 | 90.812.432,43 |
| mutu dan laboratorium | 655.867.567,55 | 0,00 | 0,00 | 655.867.567,55 | 655.867.567,55 |
| asuransi pabrik | 90.812.432,43 | 0,00 | 0,00 | 90.812.432,43 | 90.812.432,43 |

Pool 1 = biaya SDM TIDAK_LANGSUNG × 85%; pool 2 = STAF_PABRIK × 85%; pool 3 = penyusutan aset PABRIK 666.666.666,67 + hak guna 72.780.940,72. Bagian kegiatan = tarif × jam mesin 1.024,44 × indeks inflasi. Beban kapasitas menganggur = Σ(tetap − terserap) = 0,00.

**Biaya produk dan barang jadi (K-28, K-33..K-35a, K-13b).**
| Produk | Bahan | Upah langsung (porsi jam orang) | Energi | Overhead (alokasi + kegiatan) | Biaya produksi | WIP akhir | Biaya selesai | Biaya/kotak | Beban pokok | Afkir | Saldo jadi | Cad. usang jadi | Aset hak | Beban hak |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| obat produksi sendiri | 2.774.098.645,40 | 316.384.039,60 | 106.437.984,19 | 1.802.852.017,29 + 120.997.875,44 | 5.120.770.561,92 | 5.120.770.561,92×4÷31 = 660.744.588,63 | 5.319.201.467,17 | (6.679.237.329,96+5.319.201.467,17)÷(543.750,00+383.466,53) = 12.940,28 | 5.629.020.509,42 | 14.072.551,27 | 6.355.345.736,44 | 63.553.457,36 | 5.125,00×12.940,28×porsi×45÷31 = 19.253.879,94 | -5.831,48 |
| obat lisensi prinsipal | 1.627.434.447,08 | 85.487.712,44 | 28.759.793,94 | 496.234.439,45 + 32.693.910,84 | 2.270.610.303,76 | 2.270.610.303,76×4÷31 = 292.981.974,68 | 2.410.219.039,01 | (4.121.410.970,28+2.410.219.039,01)÷(196.071,43+103.613,56) = 21.794,99 | 2.658.988.243,55 | 12.820.121,89 | 3.859.821.643,86 | 57.897.324,66 | 1.350,00×21.794,99×porsi×45÷31 = 10.677.785,29 | -120.892,43 |
| jasa produksi maklon | 107.268.055,54 | 152.509.382,96 | 51.352.581,93 | 869.926.890,90 + 58.215.118,73 | 1.239.272.030,06 | 1.239.272.030,06×3÷31 = 119.929.551,30 | 1.231.032.175,08 | (226.901.475,72+1.231.032.175,08)÷(40.714,29+186.059,91) = 6.429,01 | 1.221.511.977,70 | 0,00 | 236.421.673,10 | 0,00 | 0,00×6.429,01×porsi×45÷31 = 0,00 | 0,00 |

**Pendapatan, rabat dan retur terutang, royalti (K-10..K-16a).**
| Produk | Kotor | Rabat | Retur | Neto | Liab. rabat (×60÷hari) | Liab. retur (×45÷hari) | Royalti | Utang royalti (×45÷hari) |
|---|---|---|---|---|---|---|---|---|
| obat produksi sendiri | 13.850.000.000,00 | 890.300.000,00 | 153.904.000,00 | 12.805.796.000,00 | 1.723.161.290,32 | 223.409.032,26 | 0,00 | 0,00 |
| obat lisensi prinsipal | 10.244.000.000,00 | 638.600.000,00 | 106.999.000,00 | 9.498.401.000,00 | 1.236.000.000,00 | 155.321.129,03 | 569.904.060,00 | 827.280.087,10 |
| jasa produksi maklon | 1.520.000.000,00 | 0,00 | 0,00 | 1.520.000.000,00 | 0,00 | 0,00 | 0,00 | 0,00 |

Royalti lisensi = max(450.000.000; 9.498.401.000,00 × 6% = 569.904.060,00) = 569.904.060,00. Pendapatan bersih = Σ neto = 23.824.197.000,00.

**Beban pokok (K-37)** = beban pokok produk 9.509.520.730,67 + menganggur 0,00 + afkir 26.892.673,16 + amortisasi pengembangan 156.925.161,94 + royalti 569.904.060,00 + hak pengembalian -126.723,91 + usang -16.837.985,90 = **10.246.277.915,96**. Laba kotor = 13.577.919.084,04.

**Beban penjualan (K-44)** = kirim 215.550.000,00 + komisi 55.807.560,00 + promosi 2.219.859.459,40 + listing 90.000.000,00 + SDM JUAL 1.136.098.840,00 + penyusutan JUAL 22.500.000,00 + kerugian piutang -4.374.677,70 = **3.735.441.181,70**.

**Beban umum (K-45)** = beban umum tunai 257.301.891,88 + SDM UMUM 678.906.882,50 + penyusutan UMUM 25.000.000,00 + imbalan 45.000.000,00 + amortisasi prepaid 105.000.000,00 = **1.111.208.774,38**.

**Laba usaha** = 8.731.269.127,96; penyusutan total = aset tetap 714.166.666,67 + hak guna 72.780.940,72 + pengembangan 156.925.161,94 = 943.872.769,32; EBITDA 9.675.141.897,28. Beban keuangan = bunga kredit investasi 190.000.000,00 + rekening koran 0,00 + bunga sewa 23.238.543,77 − pendapatan bunga 12.000.000,00 = 201.238.543,77. Laba sebelum pajak 8.530.030.584,19. PPh tahun berjalan = (LSP kumulatif + koreksi kumulatif) 21.541.081.776,62 × 22% = 4.739.037.990,86; beban bulan ini 1.883.206.728,52. **Laba bersih 6.646.823.855,67**.

**PPN (K-80..K-82).** Keluaran = 23.824.197.000,00 × 11% = 2.620.661.670,00. Dasar non-bahan = beban umum tunai 257.301.891,88 + overhead tunai pool 4–10 1.856.620.959,03 + energi 186.550.360,06 + kirim + promosi + listing = 4.825.882.670,37. Masukan = (beli bahan 3.624.150.547,95 + 4.825.882.670,37 + capex 0,00) × 11% × 95% = 883.028.471,31. Setoran 1.353.785.576,77. Saldo 1.353.785.576,77 + 2.620.661.670,00 − 883.028.471,31 − 1.353.785.576,77 = 1.737.633.198,69. Utang PPh 1.955.831.262,34 + 1.883.206.728,52 − 450.000.000,00 = 3.389.037.990,86.

**Modal kerja (K-90..K-96).** Piutang distributor 20.091.681.754,84, rumah sakit dan program jaminan 17.984.436.270,97, apotek dan klinik 4.569.757.925,81, pemberi maklon 1.632.774.193,55; cadangan 514.008.584,42. Persediaan = bahan 8.681.604.703,47 + WIP 1.073.656.114,61 + jadi 10.451.589.053,41 − cadangan bahan 97.425.216,28 − cadangan jadi 121.450.782,02 = 19.987.973.873,18. Tagihan bruto 3.337.891.451,61, aset hak 29.931.665,23, prepaid 945.000.000,00 → **aset modal kerja 68.065.438.550,76**. Utang bahan 7.747.498.606,87, utang lain 5.158.245.880,09, akrual 371.044.066,29, THR 0,00, gaji 421.155.967,74, BPJS 82.014.042,74, bonus 640.996.875,00, imbalan 3.335.000.000,00, PPh 3.389.037.990,86, PPN 1.737.633.198,69, utang royalti 827.280.087,10, liab. rabat 2.959.161.290,32, liab. retur 378.730.161,29 → **liabilitas modal kerja 27.047.798.166,97**.

**Arus kas (K-103, K-71).** Operasi = laba bersih 6.646.823.855,67 + penyusutan 943.872.769,32 − kenaikan aset MK (68.065.438.550,76 − 71.156.603.111,78) + kenaikan liabilitas MK (27.047.798.166,97 − 29.822.110.263,36) = 7.907.549.089,62. Investasi = −capex 0,00 − kapitalisasi 138.503.238,75 = -138.503.238,75. Pendanaan sebelum rekening koran = cair 0,00 − angsuran 500.000.000,00 − pokok sewa 61.761.456,23 − dividen 5.000.000.000,00 = -5.561.761.456,23. Kas sebelum rekening koran 15.851.927.768,14 vs minimum 5.000.000.000,00 → rekening koran 0,00. Kas akhir 13.644.643.373,50 + 2.207.284.394,64 = **15.851.927.768,14** (cek metode langsung: 15.851.927.768,14).

**Neraca (K-102).** Aset = kas 15.851.927.768,14 + MK 68.065.438.550,76 + nilai buku aset tetap 63.164.166.666,67 + AdP 0,00 + hak guna 2.474.551.984,36 + pengembangan 5.951.659.392,38 = **155.507.744.362,31**. Liabilitas = MK 27.047.798.166,97 + pinjaman 23.500.000.000,00 + sewa 2.473.352.409,57 = **53.021.150.576,54**. Ekuitas = modal 60.000.000.000,00 + saldo laba (40.839.769.930,10 + 6.646.823.855,67 − 5.000.000.000,00) = **102.486.593.785,77**. Selisih = 0,00.

## 4. Ringkasan pos laporan (dibulatkan)

| Pos | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| L1.13.PPH_YTD | 1.093.073.262 | 2.855.831.262 | 4.739.037.991 |
| L1.13.PPH | 1.093.073.262 | 1.762.758.000 | 1.883.206.729 |
| L1.13.PAJAK_TANGGUHAN | 0 | 0 | 0 |
| L1.13.UTANG_PPH | 643.073.262 | 1.955.831.262 | 3.389.037.991 |
| L1.13.PPH_FINAL | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | 1.999.208.464 | 2.438.672.148 | 2.620.661.670 |
| L1.13.DASAR_BELI_LAIN | 4.711.113.393 | 4.856.650.428 | 4.825.882.670 |
| L1.13.PPN_MASUKAN | 1.395.714.730 | 1.084.886.571 | 883.028.471 |
| L1.13.SETOR_PPN | 900.000.000 | 603.493.734 | 1.353.785.577 |
| L1.13.SALDO_PPN | 603.493.734 | 1.353.785.577 | 1.737.633.199 |
| L1.13.OCI_UKUR_ULANG | 0 | 0 | 0 |
| L1.13.OCI_LINDUNG | 0 | 0 | 0 |
| L1.13.OCI | 0 | 0 | 0 |
| L1.13.AKUM_OCI | 0 | 0 | 0 |
| L1.13.MODAL | 60.000.000.000 | 60.000.000.000 | 60.000.000.000 |
| L1.13.SALDO_LABA | 34.619.991.565 | 40.839.769.930 | 42.486.593.786 |
| L1.15.PENDAPATAN | 18.174.622.400 | 22.169.746.800 | 23.824.197.000 |
| L1.15.HPP | 8.316.641.695 | 9.081.009.971 | 10.246.277.916 |
| L1.15.LABA_KOTOR | 9.857.980.705 | 13.088.736.829 | 13.577.919.084 |
| L1.15.BEBAN_JUAL | 3.647.627.329 | 3.813.802.953 | 3.735.441.182 |
| L1.15.BEBAN_UMUM | 1.109.671.883 | 1.110.439.178 | 1.111.208.774 |
| L1.15.LAIN | 0 | 0 | 0 |
| L1.15.EBIT | 5.100.681.494 | 8.164.494.699 | 8.731.269.128 |
| L1.15.PENY_TOTAL | 833.141.721 | 908.231.049 | 943.872.769 |
| L1.15.EBITDA | 5.933.823.214 | 9.072.725.747 | 9.675.141.897 |
| L1.15.KEUANGAN | 162.166.667 | 181.958.333 | 201.238.544 |
| L1.15.LSP | 4.938.514.827 | 7.982.536.365 | 8.530.030.584 |
| L1.15.LABA_BERSIH | 3.845.441.565 | 6.219.778.365 | 6.646.823.856 |
| L1.15.LABA_KOMPREHENSIF | 3.845.441.565 | 6.219.778.365 | 6.646.823.856 |
| L1.15.KAS | 20.036.587.129 | 13.644.643.373 | 15.851.927.768 |
| L1.15.MK_ASET | 59.298.540.520 | 71.156.603.112 | 68.065.438.551 |
| L1.15.MK_LIAB | 29.260.497.602 | 29.822.110.263 | 27.047.798.167 |
| L1.15.TOTAL_ASET | 148.380.489.167 | 157.196.994.059 | 155.507.744.362 |
| L1.15.TOTAL_LIAB | 53.760.497.602 | 56.357.224.129 | 53.021.150.577 |
| L1.15.EKUITAS | 94.619.991.565 | 100.839.769.930 | 102.486.593.786 |
| L1.15.AK_OPERASI | 6.175.090.368 | -4.168.440.517 | 7.907.549.090 |
| L1.15.AK_INVESTASI | -2.638.503.239 | -1.638.503.239 | -138.503.239 |
| L1.15.AK_PENDANAAN_DASAR | 2.500.000.000 | -585.000.000 | -5.561.761.456 |
| L1.15.AK_PENDANAAN | 2.500.000.000 | -585.000.000 | -5.561.761.456 |
| L1.15.ARUS_KAS_BERSIH | 6.036.587.129 | -6.391.943.756 | 2.207.284.395 |

Tafsiran yang dipakai dan bagian yang tidak teruji dicatat di `CATATAN-PENYUSUN.md`.
## 5. Akun TB revisi 11

BIAYA_DISERAP = minus (upah langsung + energi proses + overhead per produk, semua produk), dijumlah sejak Januari (KEBIJAKAN O.2). Tanpa bahan dan tanpa beban kapasitas menganggur.

| Bulan | Upah langsung | Energi proses | Overhead | Biaya konversi bulan itu | AKUN:BIAYA_DISERAP (kumulatif) |
|---|---|---|---|---|---|
| 2027-01 | 554.381.135,00 | 180.921.886,84 | 2.903.128.307,41 | 3.638.431.329,24 | -3.638.431.329,24 |
| 2027-02 | 554.381.135,00 | 227.638.001,09 | 3.389.376.292,13 | 4.171.395.428,21 | -7.809.826.757,45 |
| 2027-03 | 554.381.135,00 | 186.550.360,06 | 3.380.920.252,66 | 4.121.851.747,72 | -11.931.678.505,17 |

KAPITALISASI_BIAYA = minus kapitalisasi pengembangan (K-29b) = (SDM TIDAK_LANGSUNG + SDM STAF_PABRIK) × porsi biaya bersama × porsi dikapitalisasi, dijumlah sejak Januari.

| Bulan | SDM TIDAK_LANGSUNG | SDM STAF_PABRIK | Kapitalisasi bulan itu | AKUN:KAPITALISASI_BIAYA (kumulatif) |
|---|---|---|---|---|
| 2027-01 | 380.160.270,00 | 543.194.655,00 | 138.503.238,75 | -138.503.238,75 |
| 2027-02 | 380.160.270,00 | 543.194.655,00 | 138.503.238,75 | -277.006.477,50 |
| 2027-03 | 380.160.270,00 | 543.194.655,00 | 138.503.238,75 | -415.509.716,25 |

Kontrol tiap akhir bulan (selisih nol): jumlah akun neraca (dengan saldo laba) = 0; jumlah akun laba rugi = minus laba bersih kumulatif + IDLE; biaya konversi = biaya pabrik menurut sifat − menganggur; bahan dipakai + biaya konversi = beban pokok produk + afkir + kenaikan WIP + kenaikan barang jadi.
