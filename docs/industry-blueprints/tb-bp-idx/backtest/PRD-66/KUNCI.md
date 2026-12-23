# KUNCI PRD-66: pabrik rokok rekaan (kretek mesin, kretek lintingan tangan, rokok putih mesin)

Disusun dengan hitung tangan dari `KEBIJAKAN.md` PRD-66, `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan `masukan/*.csv` apa adanya (masukan dibuat penyusun workbook, tidak diubah). Tidak ada registry, rumus, mesin, paket, atau `tertutup/` yang dibaca. Skrip: `/home/claude/skenario_prd66/kunci/hitung.py` (hitung), `tulis.py` (kunci.csv, kunci_rinci.csv), `kunci_md.py` (dokumen ini).

Angka ditampilkan dua desimal (titik ribuan, koma desimal). Hitungan memakai pecahan presisi penuh (K-01); hanya `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal.

## 1. Cerita bisnis

Sebuah pabrik rokok rekaan menengah dengan tiga produk: **kretek mesin** (12 batang/pak), **kretek lintingan tangan** (12 batang/pak, dilinting pekerja borongan), dan **rokok putih mesin** (16 batang/pak, tanpa cengkeh). Rokok dijual ke **distributor wilayah** (potongan 2%, bayar 21 hari) dan **grosir dan pengecer besar** (potongan 1%, bayar 14 hari, komisi 0,5%, listing Rp15 jt/bulan). Pabrik punya tiga stasiun berurutan: racik dan saus → linting → kemas dan pita. Daun tembakau disimpan 150 hari lalu dimatangkan 90 hari di gudang sewaan (PSAK 116, mulai Januari), sehingga persediaan daun sangat besar. Pita cukai ditebus di muka; sebagian cukai ditunda 60 hari dengan jaminan bank. PPN dihitung dari harga jual eceran dengan tarif efektif 9,9%.

Horizon Januari–Maret 2027, semua bulan BP. Februari permintaan memuncak sehingga stasiun kemas dan pita melampaui jam shift dasar dan membuka satu shift cadangan. Upah naik 6% di Januari; inflasi 0,3% per bulan. Harga daun naik dari Rp70.000 ke Rp72.000/kg mulai Februari; harga kretek mesin ke grosir naik ke Rp14.000 di Maret. Mesin kemas tambahan dibeli Februari (Rp500 jt) dan siap pakai Maret. Kredit investasi cair Rp400 jt di Februari. THR dibayar Maret, dividen Rp600 jt di Maret. Kas tetap di atas kas minimum Rp1 miliar sehingga rekening koran tidak ditarik.

## 2. Angka masukan dalam bahasa biasa

| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 9 | 22 | 1.003000000 | 1.06 |
| 2027-02 | 28 | 8 | 20 | 1.006009000 | 1.06 |
| 2027-03 | 31 | 11 | 20 | 1.009027027 | 1.06 |

### Penjualan (K-10..K-16a)
| Produk | Kanal | Volume Jan / Feb / Mar (pak) | Harga/pak Jan / Feb / Mar | Retur |
|---|---|---|---|---|
| kretek mesin | distributor wilayah | 231.000 / 336.000 / 301.000 | 13.400 / 13.400 / 13.400 | 0,2% |
| kretek mesin | grosir dan pengecer besar | 99.000 / 144.000 / 129.000 | 13.800 / 13.800 / 14.000 | 0,3% |
| kretek lintingan tangan | distributor wilayah | 117.000 / 159.000 / 141.000 | 8.600 / 8.600 / 8.600 | 0,3% |
| kretek lintingan tangan | grosir dan pengecer besar | 78.000 / 106.000 / 94.000 | 8.900 / 8.900 / 8.900 | 0,4% |
| rokok putih mesin | distributor wilayah | 48.000 / 65.600 / 60.800 | 16.800 / 16.800 / 16.800 | 0,4% |
| rokok putih mesin | grosir dan pengecer besar | 12.000 / 16.400 / 15.200 | 17.100 / 17.100 / 17.100 | 0% |

| Produk | Batang/pak | HJE/batang → HJE/pak | Tarif cukai/batang → per pak | Nilai pita/pak (× 1,1 pajak rokok) | Pita rusak | Porsi lunas keluar | Tunda | NRV/pak |
|---|---|---|---|---|---|---|---|---|
| kretek mesin | 12 | 1.250 → 15.000 | 720 → 8.640 | 9.504 | 0,3% | 0% | 80% | 13.300 |
| kretek lintingan tangan | 12 | 900 → 10.800 | 250 → 3.000 | 3.300 | 0,5% | 0% | 50% | 8.300 |
| rokok putih mesin | 16 | 1.000 → 16.000 | 760 → 12.160 | 13.376 | 0,3% | 20% | 80% | 12.800 |

Tarif efektif PPN hasil tembakau 9,9% untuk ketiga produk; tarif PPN umum 11%; porsi kena PPN kedua kanal 100%. Hari tunda cukai 60, jaminan 1,5%/tahun, pengembalian pungutan barang musnah 50%. Hari pita 20/20/25. Ongkos kirim/pak: distributor 120, grosir 200. Promosi dasar Rp90 jt × indeks inflasi.

### Produksi (K-20..K-23)
| Produk | Hari stok jadi | Afkir gudang | Susut racik | Reject linting | Reject kemas | Hari BDP | Luas |
|---|---|---|---|---|---|---|---|
| kretek mesin | 10 | 0,1% | 3% | 1% | 0,5% | 2 | 900 |
| kretek lintingan tangan | 12 | 0,2% | 4% | 2% | 1% | 2 | 700 |
| rokok putih mesin | 20 | 0,4% | 3% | 1% | 0,5% | 2 | 200 |

| Stasiun | Lini | Shift | Jam/shift | Henti | Basis upah | Shift cadangan |
|---|---|---|---|---|---|---|
| racik dan saus | 1 | 2 | 7 | 8% | BULANAN | 0 |
| linting | 3 | 2 | 7 | 10% | BORONG | 0 |
| kemas dan pita | 1 | 2 | 7 | 10% | BULANAN | 1 |

Biaya shift cadangan kemas dasar Rp60 jt per shift per bulan. Kapasitas normal 85%. Tarif borongan linting tangan Rp55.000 per 1.000 batang. Jam mesin, jam orang, dan listrik per pak per stasiun mengikuti `isian.csv` (kretek lintingan tangan tanpa jam mesin dan listrik di linting).

### Resep dan bahan (K-24..K-27)
| Produk | Daun kg/pak | Cengkeh kg/pak | Saus kg/pak | Kertas/pak | Kemasan/pak |
|---|---|---|---|---|---|
| kretek mesin | 0.00765 | 0.00255 | 0.0003 | 12 | 1.02 |
| kretek lintingan tangan | 0.00924 | 0.00396 | 0.0002 | 12 | 1.02 |
| rokok putih mesin | 0.0112 | 0 | 0.0004 | 16 | 1.02 |

Daun = gram/batang × batang/pak × (1 − porsi cengkeh) ÷ 1.000; cengkeh = gram × batang × porsi ÷ 1.000. Basis pakai: daun, cengkeh, saus MASUK; kertas PROSES (unit keluar linting); kemasan BAGUS. Selisih pakai: daun 2,5%, cengkeh 1,5%.

| Bahan | Harga Jan / Feb / Mar | Hari stok | Stok awal | Nilai awal |
|---|---|---|---|---|
| tembakau daun | 70.000 / 72.000 / 72.000 | 240 | 52.000,00 | 3.536.000.000 |
| cengkeh | 120.000 / 120.000 / 120.000 | 60 | 3.400,00 | 401.200.000 |
| saus dan perisa | 250.000 / 250.000 / 250.000 | 30 | 60,00 | 15.000.000 |
| kertas rokok dan filter | 22 / 22 / 22 | 30 | 3.100.000,00 | 68.200.000 |
| kemasan pak dan karton | 450 / 450 / 450 | 20 | 450.000,00 | 202.500.000 |

### Lapis umum
SDM (orang / gaji pokok + tunjangan dasar Des 2026): LANGSUNG 40 orang × 4.250.000 (lembur 6%); TIDAK_LANGSUNG 18 orang × 4.300.000 (lembur 4%); STAF_PABRIK 10 orang × 9.200.000 (lembur 0%); JUAL 14 orang × 7.500.000 (lembur 0%); UMUM 12 orang × 11.000.000 (lembur 0%). THR bulan 3, bonus bulan 12 (faktor 1). BPJS: Kes 4% (batas 12 jt), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10 jt). Hari bayar gaji 5, BPJS 10, akrual 5.

Aset tetap: mesin linting dan kemas (PABRIK, umur 120 bln, harga 6.000.000.000, akum 3.600.000.000); gudang daun dan ruang racik (PABRIK, umur 240 bln, harga 3.000.000.000, akum 1.200.000.000); mesin kemas tambahan (PABRIK, umur 96 bln, harga 0, akum 0); kendaraan distribusi (JUAL, umur 96 bln, harga 600.000.000, akum 240.000.000); peralatan kantor (UMUM, umur 36 bln, harga 90.000.000, akum 45.000.000). Sewa gudang pematangan daun Rp20 jt/bulan di muka, 36 bulan, diskonto 12%. Prepaid baru Rp48 jt Januari (12 bulan). Kredit investasi 11%, angsuran Rp60 jt/bulan, cair Rp400 jt Februari; rekening koran 13,5%, plafon Rp5 miliar, kas minimum Rp1 miliar. Beban umum dasar: sewa kantor 10 jt, jasa profesional 25 jt, ATK 3 jt. PPh 22%, koreksi fiskal Rp5 jt/bulan, PPh 25 Rp60 jt/bulan. Pendapatan bunga Rp0,8 jt/bulan; pendapatan lain Rp3 jt Februari. Pesangon Rp12 jt Februari. Uang muka pemasok 300/300/450 jt.

## 3. Langkah hitung per bulan

### 3.1 Januari 2027 (31 hari, 22 hari kerja)

**Rencana barang jadi (K-23) dan alur stasiun (K-21a)**

| Produk | Stok awal | Jual | Target akhir = jual bln berikut × hari ÷ hari kal. | Dihapus = awal × afkir | Produksi | Stok akhir |
|---|---|---|---|---|---|---|
| kretek mesin | 130.000,00 | 330.000,00 | 480.000 × 10 ÷ 31 = 154.838,71 | 130,00 | 330.000,00 + 154.838,71 + 130,00 − 130.000,00 = **354.968,71** | 154.838,71 |
| kretek lintingan tangan | 85.000,00 | 195.000,00 | 265.000 × 12 ÷ 31 = 102.580,65 | 170,00 | 195.000,00 + 102.580,65 + 170,00 − 85.000,00 = **212.750,65** | 102.580,65 |
| rokok putih mesin | 40.000,00 | 60.000,00 | 82.000 × 20 ÷ 31 = 52.903,23 | 160,00 | 60.000,00 + 52.903,23 + 160,00 − 40.000,00 = **73.063,23** | 52.903,23 |

| Produk | Masuk racik (= produksi ÷ faktor hilir) | Keluar racik | Masuk linting | Keluar linting | Masuk kemas | Keluar kemas |
|---|---|---|---|---|---|---|
| kretek mesin | 354.968,71 ÷ 0.95549850 = 371.501,06 | 360.356,03 | 360.356,03 | 356.752,47 | 356.752,47 | 354.968,71 |
| kretek lintingan tangan | 212.750,65 ÷ 0.93139200 = 228.422,24 | 219.285,35 | 219.285,35 | 214.899,64 | 214.899,64 | 212.750,65 |
| rokok putih mesin | 73.063,23 ÷ 0.95549850 = 76.466,08 | 74.172,10 | 74.172,10 | 73.430,38 | 73.430,38 | 73.063,23 |

**Jam, utilisasi, shift (K-20, K-22, K-22a, K-31)**

| Stasiun | Jam tersedia shift dasar | Jam satu shift | Jam mesin dibutuhkan | Utilisasi | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|
| racik dan saus | 283,36 | 141,68 | 114,60 | 0.404441 | 0 | 0,00 |
| linting | 831,60 | 415,80 | 91,85 | 0.110450 | 0 | 0,00 |
| kemas dan pita | 277,20 | 138,60 | 217,75 | 0.785524 | 0 | 0,00 |

Utilisasi penentu = 0.785524 (kemas dan pita); faktor serap = min(1; 0.785524 ÷ 0,85) = **0.924145**. Jam kemas cukup; tidak ada shift dibuka.

| Produk | Jam mesin | Jam orang |
|---|---|---|
| kretek mesin | 248,1427 | 1.113,2401 |
| kretek lintingan tangan | 117,3177 | 9.507,4818 |
| rokok putih mesin | 58,7397 | 243,9727 |

**Bahan (K-25..K-27)**

| Bahan | Pakai | Pakai bln berikut | Target = × hari ÷ hari kal. | Stok awal | Beli (sat.) | Harga | Beli Rp | Rata-rata | Pakai Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|---|
| tembakau daun | 5.954,25 | 7.612,12 | 58.932,56 | 52.000,00 | 12.886,81 | 70.000 | 902.076.757,96 | 68.397,2089 | 407.254.105,18 | 4.030.822.652,78 |
| cengkeh | 1.879,66 | 2.433,64 | 4.710,27 | 3.400,00 | 3.189,93 | 120.000 | 382.791.652,20 | 118.968,1226 | 223.619.380,30 | 560.372.271,90 |
| saus dan perisa | 187,72 | 241,90 | 234,10 | 60,00 | 361,82 | 250.000 | 90.454.427,56 | 250.000,0000 | 46.930.299,84 | 58.524.127,72 |
| kertas rokok dan filter | 8.034.711,41 | 10.311.740,57 | 9.979.103,77 | 3.100.000,00 | 14.913.815,18 | 22 | 328.103.933,95 | 22,0000 | 176.763.650,94 | 219.540.283,01 |
| kemasan pak dan karton | 653.598,23 | 842.336,87 | 543.443,14 | 450.000,00 | 747.041,37 | 450 | 336.168.618,40 | 450,0000 | 294.119.204,52 | 244.549.413,88 |

**SDM (K-51..K-58)**

| Kelompok | Dasar upah/orang | Gaji (+lembur) | Upah borongan + shift | THR | Bonus | BPJS | Total biaya SDM | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.505.000,00 | 191.012.000,00 | 150.343.789,25 + 0,00 | 15.016.666,67 | 15.016.666,67 | 18.993.080,00 | 390.382.202,58 | 55.057.385,36 | 6.126.800,00 |
| TIDAK_LANGSUNG | 4.558.000,00 | 85.325.760,00 | 0,00 + 0,00 | 6.837.000,00 | 6.837.000,00 | 8.647.437,60 | 107.647.197,60 | 13.762.219,35 | 2.789.496,00 |
| STAF_PABRIK | 9.752.000,00 | 97.520.000,00 | 0,00 + 0,00 | 8.126.666,67 | 8.126.666,67 | 10.278.608,00 | 124.051.941,33 | 15.729.032,26 | 3.315.680,00 |
| JUAL | 7.950.000,00 | 111.300.000,00 | 0,00 + 0,00 | 9.275.000,00 | 9.275.000,00 | 11.731.020,00 | 141.581.020,00 | 17.951.612,90 | 3.784.200,00 |
| UMUM | 11.660.000,00 | 139.920.000,00 | 0,00 + 0,00 | 11.660.000,00 | 11.660.000,00 | 14.349.168,00 | 177.589.168,00 | 22.567.741,94 | 4.628.763,87 |

Upah borongan = keluar linting kretek lintingan tangan 214.899,64 × 660 × 1,06 = **150.343.789,25**, seluruhnya ke kretek lintingan tangan (tarif kedua produk mesin nol). Tampilan saja: tarif rata-rata stasiun linting = Σ(keluar linting × tarif/pak) ÷ Σ keluar linting = 214.899,64 × 660 ÷ 645.082,49 = **219,869188**/pak.

**Pool overhead (K-29..K-32)**

| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 107.647.197,60 | 0,00 | 107.647.197,60 | 99.481.663,10 | 0,00 |
| staf pabrik | 124.051.941,33 | 0,00 | 124.051.941,33 | 114.642.031,66 | 0,00 |
| penyusutan pabrik | 79.393.655,60 | 0,00 | 79.393.655,60 | 73.371.282,07 | 0,00 |
| listrik pabrik | 45.135.000,00 | 22.567.500,00 | 22.567.500,00 | 20.855.651,44 | 8.509.452,87 |
| air dan utilitas | 10.030.000,00 | 4.012.000,00 | 6.018.000,00 | 5.561.507,05 | 1.276.417,93 |
| pemeliharaan mesin | 40.120.000,00 | 12.036.000,00 | 28.084.000,00 | 25.953.699,58 | 6.382.089,65 |
| pemeliharaan bangunan | 12.036.000,00 | 0,00 | 12.036.000,00 | 11.123.014,10 | 0,00 |
| rumah tangga pabrik | 12.036.000,00 | 0,00 | 12.036.000,00 | 11.123.014,10 | 0,00 |
| mutu dan sanitasi | 35.105.000,00 | 0,00 | 35.105.000,00 | 32.442.124,47 | 0,00 |
| asuransi pabrik | 10.030.000,00 | 0,00 | 10.030.000,00 | 9.269.178,42 | 0,00 |

Penyusutan pabrik = aset tetap PABRIK + aset hak guna = 79.393.655,60. Jumlah jam mesin semua produk 424,2000. Beban kapasitas menganggur = Σ(tetap − terserap) = **33.146.128,54**. Harga listrik proses = 1.450 × indeks = 1.454,3500/kWh.

**Biaya produk, barang jadi, pita, cukai, NRV (K-33..K-35e)**

| Produk | Bahan | Upah b1 + b2 + b3 | Energi | Overhead (alokasi + kegiatan) | Biaya produksi | WIP awal → akhir | Selesai | Biaya/pak | HPP | Afkir | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| kretek mesin | 598.611.504,47 | 0,00 + 0,00 + 24.595.296,62 = 24.595.296,62 | 23.361.428,25 | 148.178.694,05 + 9.457.711,13 | 804.204.634,53 | 70.000.000,00 → 51.884.169,97 | 822.320.464,56 | (188.500.000,00 + 822.320.464,56) ÷ 484.968,71 = 2.084,3004 | 687.819.124,51 | 270.959,05 | 322.730.381,00 |
| kretek lintingan tangan | 423.003.850,87 | 150.343.789,25 + 0,00 + 210.052.922,40 = 360.396.711,65 | 7.830.384,98 | 260.224.541,42 + 4.471.445,35 | 1.055.926.934,27 | 45.000.000,00 → 68.124.318,34 | 1.032.802.615,93 | (216.750.000,00 + 1.032.802.615,93) ÷ 297.750,65 = 4.196,6412 | 818.345.028,18 | 713.429,00 | 430.494.158,75 |
| rokok putih mesin | 127.071.285,44 | 0,00 + 0,00 + 5.390.194,31 = 5.390.194,31 | 5.661.229,71 | 34.035.430,53 + 2.238.803,97 | 174.396.943,96 | 12.000.000,00 → 11.251.415,74 | 175.145.528,22 | (62.000.000,00 + 175.145.528,22) ÷ 113.063,23 = 2.097,4594 | 125.847.565,30 | 335.593,51 | 110.962.369,41 |

| Produk | Pita terpakai | Target pita | Stok pita awal | Ditebus | Nilai ditebus | Rata pita | Nilai terpakai | Saldo pita | Rata pungutan melekat | Beban cukai jual / keluar / hapus | Cukai melekat akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| kretek mesin | 356.033,62 | 309.886,59 | 280.000,00 | 385.920,21 | 3.667.785.671,40 | 9.504,0000 | 3.383.743.484,62 | 2.945.162.186,78 | (1.239.160.000,00 + 3.383.743.484,62) ÷ 484.968,71 = 9.532,3748 | 3.145.683.668,83 / 0,00 / 619.604,36 | 1.475.980.607,08 |
| kretek lintingan tangan | 213.814,40 | 170.745,48 | 150.000,00 | 234.559,88 | 774.047.602,62 | 3.300,0000 | 705.587.514,68 | 563.460.087,94 | (281.945.000,00 + 705.587.514,68) ÷ 297.750,65 = 3.316,6427 | 646.745.333,69 / 0,00 / 281.914,63 | 340.223.351,72 |
| rokok putih mesin | 58.625,93 | 54.093,47 | 50.000,00 | 62.719,41 | 838.934.771,09 | 13.376,0000 | 784.180.471,61 | 723.554.299,48 | (429.320.000,00 + 784.180.471,61) ÷ 113.063,23 = 10.732,9369 | 643.976.215,76 / 160.512.000,00 / 858.634,95 | 567.806.985,94 |

| Produk | Cukai timbul = (ditebus + jual × porsi keluar) × tarif/pak | Utang cukai = × tunda × 60 ÷ hari | Utang pajak rokok | Kebutuhan NRV = stok akhir × max(0; biaya + rata − NRV) | Beban NRV |
|---|---|---|---|---|---|
| kretek mesin | 3.334.350.610,37 | 5.162.865.461,21 | 516.286.546,12 | 154.838,71 × max(0; -1.683,3249) = 0,00 | 0,00 |
| kretek lintingan tangan | 703.679.638,75 | 680.980.295,56 | 68.098.029,56 | 102.580,65 × max(0; -786,7161) = 0,00 | 0,00 |
| rokok putih mesin | 908.587.973,72 | 1.406.845.894,79 | 140.684.589,48 | 52.903,23 × max(0; 30,3964) = 1.608.065,02 | -391.934,98 |

Beban jaminan = Σ(utang cukai + pajak rokok akhir) 7.975.760.816,72 × 1,5% ÷ 12 = **9.969.701,02**.

**Pendapatan dan PPN hasil tembakau (K-10..K-16a, K-80)**

| Produk | Kanal | Kotor | Potongan | Retur | Neto | Dasar setara = vol × HJE × 9,9% ÷ 11% | Selisih |
|---|---|---|---|---|---|---|---|
| kretek mesin | distributor wilayah | 3.095.400.000,00 | 61.908.000,00 | 6.066.984,00 | 3.027.425.016,00 | 3.118.500.000,00 | 91.074.984,00 |
| kretek mesin | grosir dan pengecer besar | 1.366.200.000,00 | 13.662.000,00 | 4.057.614,00 | 1.348.480.386,00 | 1.336.500.000,00 | -11.980.386,00 |
| kretek lintingan tangan | distributor wilayah | 1.006.200.000,00 | 20.124.000,00 | 2.958.228,00 | 983.117.772,00 | 1.137.240.000,00 | 154.122.228,00 |
| kretek lintingan tangan | grosir dan pengecer besar | 694.200.000,00 | 6.942.000,00 | 2.749.032,00 | 684.508.968,00 | 758.160.000,00 | 73.651.032,00 |
| rokok putih mesin | distributor wilayah | 806.400.000,00 | 16.128.000,00 | 3.161.088,00 | 787.110.912,00 | 691.200.000,00 | -95.910.912,00 |
| rokok putih mesin | grosir dan pengecer besar | 205.200.000,00 | 2.052.000,00 | 0,00 | 203.148.000,00 | 172.800.000,00 | -30.348.000,00 |

Pendapatan bersih = **7.033.791.054,00**. PPN keluaran = Σ(neto + selisih) × 11% = 7.214.400.000,00 × 11% = **793.584.000,00**.

**Laba rugi (K-37, K-44, K-45, K-100)**

- Beban pokok = HPP produk 1.632.011.718,00 + menganggur 33.146.128,54 + afkir 1.319.981,56 + cukai 4.598.677.372,23 + NRV -391.934,98 = **6.264.763.265,34**
- Laba kotor = 7.033.791.054,00 − 6.264.763.265,34 = **769.027.788,66**
- Beban penjualan = kirim 85.320.000,00 + komisi 11.180.686,77 + promosi 90.270.000,00 + listing 15.000.000,00 + SDM JUAL 141.581.020,00 + penyusutan JUAL 5.000.000,00 + kerugian piutang -11.752.829,56 = **336.598.877,21**
- Beban umum = beban tunai 38.114.000,00 + SDM UMUM 177.589.168,00 + penyusutan UMUM 2.500.000,00 + imbalan 10.000.000,00 + amortisasi prepaid 5.666.666,67 = **233.869.834,67**
- Lain-lain = **0,00**; laba usaha = **198.559.076,78**; penyusutan total 86.893.655,60; EBITDA **285.452.732,39**
- Beban keuangan = bunga kredit investasi 27.500.000,00 + bunga rekening koran 0,00 + bunga sewa 0,00 + jaminan 9.969.701,02 − pendapatan bunga 800.000,00 = **36.669.701,02**
- Laba sebelum pajak = **161.889.375,76**; PKP kumulatif 166.889.375,76 → PPh tahun berjalan × 22% = 36.715.662,67; beban pajak kini = **36.715.662,67**; laba bersih = **125.173.713,10**

**Pajak dan modal kerja (K-81..K-96)**

- Dasar pembelian non-bahan = beban umum tunai 38.114.000,00 + overhead pabrik tunai (pool 4–10 + kegiatan + energi) 217.513.003,39 + kirim + promosi + listing = **446.217.003,39**
- PPN masukan = (beli bahan 2.039.595.390,07 + 446.217.003,39 + capex 0,00) × 11% × 90% = **246.095.426,95**; setoran = 650.000.000,00; saldo PPN = 650.000.000,00 + 793.584.000,00 − 246.095.426,95 − 650.000.000,00 = **547.488.573,05**
- Utang PPh = 0,00 + 36.715.662,67 − PPh 25 60.000.000,00 = **-23.284.337,33** (bertanda)
- Piutang: distributor wilayah 4.797.653.700,00 × 1,11 × 21 ÷ 31 = 3.607.526.056,35; grosir dan pengecer besar 2.236.137.354,00 × 1,11 × 14 ÷ 31 = 1.120.954.015,52; cadangan 29.247.170,44
- Persediaan = bahan 5.113.808.749,29 + BDP 131.259.904,05 + jadi 864.186.909,16 + pita 4.232.176.574,20 + cukai melekat 2.384.010.944,74 − NRV 1.608.065,02 = **12.723.835.016,41**
- Aset modal kerja = **17.785.401.251,18** (piutang neto + persediaan + uang muka pemasok 300.000.000,00 + prepaid 62.333.333,33)
- Liabilitas modal kerja = utang bahan 2.169.208.387,44 + utang lain 316.382.249,50 + akrual 41.230.161,84 + THR 483.215.333,33 + gaji 125.067.991,81 + BPJS 20.644.939,87 + bonus 50.915.333,33 + imbalan 430.000.000,00 + PPh -23.284.337,33 + PPN 547.488.573,05 + utang cukai 7.250.691.651,56 + utang pajak rokok 725.069.165,16 = **12.136.629.449,57**

**Arus kas dan neraca (K-71, K-102, K-103)**

- Operasi = laba bersih 125.173.713,10 + penyusutan 86.893.655,60 − kenaikan aset MK (17.785.401.251,18 − 17.569.495.000,00) + kenaikan liab MK (12.136.629.449,57 − 11.587.800.000,00) = **544.990.567,08**
- Investasi = − capex 0,00 = **0,00**
- Pendanaan sebelum revolver = cair 0,00 − angsuran 60.000.000,00 − pokok sewa 20.000.000,00 − dividen 0,00 = **-80.000.000,00**
- Kas sebelum revolver = 2.500.000.000,00 + 544.990.567,08 + 0,00 + -80.000.000,00 = 2.964.990.567,08 (minimum 1.000.000.000) → revolver 0,00; kas akhir **2.964.990.567,08**
- Aset = kas + MK aset + aset tetap neto 4.535.000.000,00 + AdP 0,00 + hak guna 591.277.946,15 = **25.876.669.764,42**; liabilitas = MK liab + pinjaman 2.940.000.000,00 + liab. sewa 588.171.601,75 = **15.664.801.051,32**; ekuitas = modal 8.000.000.000,00 + saldo laba 2.211.868.713,10 = **10.211.868.713,10**; selisih 0,00
- Pemeriksaan kas metode langsung (termasuk suku PPN hasil tembakau yang tidak ditagih 19.866.984,06): selisih 0,00

### 3.2 Februari 2027 (28 hari, 20 hari kerja)

**Rencana barang jadi (K-23) dan alur stasiun (K-21a)**

| Produk | Stok awal | Jual | Target akhir = jual bln berikut × hari ÷ hari kal. | Dihapus = awal × afkir | Produksi | Stok akhir |
|---|---|---|---|---|---|---|
| kretek mesin | 154.838,71 | 480.000,00 | 430.000 × 10 ÷ 28 = 153.571,43 | 154,84 | 480.000,00 + 153.571,43 + 154,84 − 154.838,71 = **478.887,56** | 153.571,43 |
| kretek lintingan tangan | 102.580,65 | 265.000,00 | 235.000 × 12 ÷ 28 = 100.714,29 | 205,16 | 265.000,00 + 100.714,29 + 205,16 − 102.580,65 = **263.338,80** | 100.714,29 |
| rokok putih mesin | 52.903,23 | 82.000,00 | 76.000 × 20 ÷ 28 = 54.285,71 | 211,61 | 82.000,00 + 54.285,71 + 211,61 − 52.903,23 = **83.594,10** | 54.285,71 |

| Produk | Masuk racik (= produksi ÷ faktor hilir) | Keluar racik | Masuk linting | Keluar linting | Masuk kemas | Keluar kemas |
|---|---|---|---|---|---|---|
| kretek mesin | 478.887,56 ÷ 0.95549850 = 501.191,32 | 486.155,58 | 486.155,58 | 481.294,03 | 481.294,03 | 478.887,56 |
| kretek lintingan tangan | 263.338,80 ÷ 0.93139200 = 282.736,81 | 271.427,34 | 271.427,34 | 265.998,79 | 265.998,79 | 263.338,80 |
| rokok putih mesin | 83.594,10 ÷ 0.95549850 = 87.487,42 | 84.862,80 | 84.862,80 | 84.014,17 | 84.014,17 | 83.594,10 |

**Jam, utilisasi, shift (K-20, K-22, K-22a, K-31)**

| Stasiun | Jam tersedia shift dasar | Jam satu shift | Jam mesin dibutuhkan | Utilisasi | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|
| racik dan saus | 257,60 | 128,80 | 147,11 | 0.571092 | 0 | 0,00 |
| linting | 756,00 | 378,00 | 119,86 | 0.158547 | 0 | 0,00 |
| kemas dan pita | 252,00 | 126,00 | 280,21 | 1.111960 | 1 | 63.600.000,00 |

Utilisasi penentu = 1.111960 (kemas dan pita); faktor serap = min(1; 1.111960 ÷ 0,85) = **1.000000**. Kekurangan jam kemas = 28,21 jam → ⌈÷ 126,00⌉ = 1 shift; biaya = 1 × 60.000.000 × 1,06 = 63.600.000,00.

| Produk | Jam mesin | Jam orang |
|---|---|---|
| kretek mesin | 334,7688 | 1.501,8699 |
| kretek lintingan tangan | 145,2136 | 11.768,1846 |
| rokok putih mesin | 67,2060 | 279,1374 |

**Bahan (K-25..K-27)**

| Bahan | Pakai | Pakai bln berikut | Target = × hari ÷ hari kal. | Stok awal | Beli (sat.) | Harga | Beli Rp | Rata-rata | Pakai Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|---|
| tembakau daun | 7.612,12 | 6.553,25 | 56.170,70 | 58.932,56 | 4.850,26 | 72.000 | 349.219.023,48 | 68.671,1775 | 522.733.408,18 | 3.857.308.268,07 |
| cengkeh | 2.433,64 | 2.097,89 | 4.495,47 | 4.710,27 | 2.218,84 | 120.000 | 266.260.541,99 | 119.298,5501 | 290.329.815,63 | 536.302.998,26 |
| saus dan perisa | 241,90 | 208,51 | 223,40 | 234,10 | 231,21 | 250.000 | 57.801.714,05 | 250.000,0000 | 60.474.931,98 | 55.850.909,79 |
| kertas rokok dan filter | 10.311.740,57 | 8.882.455,66 | 9.516.916,78 | 9.979.103,77 | 9.849.553,57 | 22 | 216.690.178,51 | 22,0000 | 226.858.292,45 | 209.372.169,07 |
| kemasan pak dan karton | 842.336,87 | 725.944,60 | 518.531,86 | 543.443,14 | 817.425,58 | 450 | 367.841.513,20 | 450,0000 | 379.051.591,52 | 233.339.335,57 |

**SDM (K-51..K-58)**

| Kelompok | Dasar upah/orang | Gaji (+lembur) | Upah borongan + shift | THR | Bonus | BPJS | Total biaya SDM | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.505.000,00 | 191.012.000,00 | 186.092.753,30 + 63.600.000,00 | 15.016.666,67 | 15.016.666,67 | 18.993.080,00 | 489.731.166,64 | 78.697.277,38 | 6.783.242,86 |
| TIDAK_LANGSUNG | 4.558.000,00 | 85.325.760,00 | 0,00 + 0,00 | 6.837.000,00 | 6.837.000,00 | 8.647.437,60 | 107.647.197,60 | 15.236.742,86 | 3.088.370,57 |
| STAF_PABRIK | 9.752.000,00 | 97.520.000,00 | 0,00 + 0,00 | 8.126.666,67 | 8.126.666,67 | 10.278.608,00 | 124.051.941,33 | 17.414.285,71 | 3.670.931,43 |
| JUAL | 7.950.000,00 | 111.300.000,00 | 0,00 + 0,00 | 9.275.000,00 | 9.275.000,00 | 11.731.020,00 | 141.581.020,00 | 19.875.000,00 | 4.189.650,00 |
| UMUM | 11.660.000,00 | 139.920.000,00 | 0,00 + 0,00 | 11.660.000,00 | 11.660.000,00 | 14.349.168,00 | 177.589.168,00 | 24.985.714,29 | 5.124.702,86 |

Upah borongan = keluar linting kretek lintingan tangan 265.998,79 × 660 × 1,06 = **186.092.753,30**, seluruhnya ke kretek lintingan tangan (tarif kedua produk mesin nol). Tampilan saja: tarif rata-rata stasiun linting = Σ(keluar linting × tarif/pak) ÷ Σ keluar linting = 265.998,79 × 660 ÷ 831.306,99 = **211,184560**/pak.

**Pool overhead (K-29..K-32)**

| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 107.647.197,60 | 0,00 | 107.647.197,60 | 107.647.197,60 | 0,00 |
| staf pabrik | 124.051.941,33 | 0,00 | 124.051.941,33 | 124.051.941,33 | 0,00 |
| penyusutan pabrik | 79.393.655,60 | 0,00 | 79.393.655,60 | 79.393.655,60 | 0,00 |
| listrik pabrik | 45.270.405,00 | 22.635.202,50 | 22.635.202,50 | 22.635.202,50 | 11.009.530,82 |
| air dan utilitas | 10.060.090,00 | 4.024.036,00 | 6.036.054,00 | 6.036.054,00 | 1.651.429,62 |
| pemeliharaan mesin | 40.240.360,00 | 12.072.108,00 | 28.168.252,00 | 28.168.252,00 | 8.257.148,11 |
| pemeliharaan bangunan | 12.072.108,00 | 0,00 | 12.072.108,00 | 12.072.108,00 | 0,00 |
| rumah tangga pabrik | 12.072.108,00 | 0,00 | 12.072.108,00 | 12.072.108,00 | 0,00 |
| mutu dan sanitasi | 35.210.315,00 | 0,00 | 35.210.315,00 | 35.210.315,00 | 0,00 |
| asuransi pabrik | 10.060.090,00 | 0,00 | 10.060.090,00 | 10.060.090,00 | 0,00 |

Penyusutan pabrik = aset tetap PABRIK + aset hak guna = 79.393.655,60. Jumlah jam mesin semua produk 547,1885. Beban kapasitas menganggur = Σ(tetap − terserap) = **0,00**. Harga listrik proses = 1.450 × indeks = 1.458,7131/kWh.

**Biaya produk, barang jadi, pita, cukai, NRV (K-33..K-35e)**

| Produk | Bahan | Upah b1 + b2 + b3 | Energi | Overhead (alokasi + kegiatan) | Biaya produksi | WIP awal → akhir | Selesai | Biaya/pak | HPP | Afkir | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| kretek mesin | 809.090.872,52 | 0,00 + 36.413.008,02 + 26.607.230,65 = 63.020.238,67 | 31.611.405,47 | 166.672.949,90 + 12.797.656,81 | 1.083.193.123,37 | 51.884.169,97 → 77.370.937,38 | 1.057.706.355,96 | (322.730.381,00 + 1.057.706.355,96) ÷ 633.726,27 = 2.178,2855 | 1.045.577.038,46 | 337.282,92 | 334.522.415,58 |
| kretek lintingan tangan | 524.695.461,04 | 186.092.753,30 + 20.124.529,92 + 208.485.965,84 = 414.703.249,06 | 9.721.382,18 | 276.752.832,08 + 5.551.276,12 | 1.231.424.200,48 | 68.124.318,34 → 87.958.871,46 | 1.211.589.647,36 | (430.494.158,75 + 1.211.589.647,36) ÷ 365.919,45 = 4.487,5554 | 1.189.202.192,40 | 920.672,67 | 451.960.941,05 |
| rokok putih mesin | 145.661.706,19 | 0,00 + 7.062.462,06 + 4.945.216,85 = 12.007.678,90 | 6.496.635,50 | 32.652.488,56 + 2.569.175,62 | 199.387.684,78 | 11.251.415,74 → 14.241.977,48 | 196.397.123,03 | (110.962.369,41 + 196.397.123,03) ÷ 136.497,33 = 2.251,7620 | 184.644.482,78 | 476.501,89 | 122.238.507,77 |

| Produk | Pita terpakai | Target pita | Stok pita awal | Ditebus | Nilai ditebus | Rata pita | Nilai terpakai | Saldo pita | Rata pungutan melekat | Beban cukai jual / keluar / hapus | Cukai melekat akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| kretek mesin | 480.324,22 | 297.526,93 | 309.886,59 | 467.964,55 | 4.447.535.102,93 | 9.504,0000 | 4.565.001.389,51 | 2.827.695.900,21 | (1.475.980.607,08 + 4.565.001.389,51) ÷ 633.726,27 = 9.532,4785 | 4.575.589.663,97 / 0,00 / 737.998,33 | 1.463.916.335,94 |
| kretek lintingan tangan | 264.655,50 | 161.844,40 | 170.745,48 | 255.754,41 | 843.989.566,52 | 3.300,0000 | 873.363.136,31 | 534.086.518,15 | (340.223.351,72 + 873.363.136,31) ÷ 365.919,45 = 3.316,5400 | 878.883.103,81 / 0,00 / 340.212,81 | 334.022.958,59 |
| rokok putih mesin | 67.075,91 | 50.840,41 | 54.093,47 | 63.822,85 | 853.694.391,35 | 13.376,0000 | 897.207.331,35 | 680.041.359,47 | (567.806.985,94 + 897.207.331,35) ÷ 136.497,33 = 10.732,9158 | 880.099.094,19 / 219.366.400,00 / 1.135.611,73 | 582.643.999,64 |

| Produk | Cukai timbul = (ditebus + jual × porsi keluar) × tarif/pak | Utang cukai = × tunda × 60 ÷ hari | Utang pajak rokok | Kebutuhan NRV = stok akhir × max(0; biaya + rata − NRV) | Beban NRV |
|---|---|---|---|---|---|
| kretek mesin | 4.043.213.729,94 | 6.931.223.537,04 | 693.122.353,70 | 153.571,43 × max(0; -1.589,2360) = 0,00 | 0,00 |
| kretek lintingan tangan | 767.263.242,29 | 822.067.759,60 | 82.206.775,96 | 100.714,29 × max(0; -495,9045) = 0,00 | 0,00 |
| rokok putih mesin | 975.509.810,31 | 1.672.302.531,97 | 167.230.253,20 | 54.285,71 × max(0; 184,6778) = 10.025.364,55 | 8.417.299,52 |

Beban jaminan = Σ(utang cukai + pajak rokok akhir) 10.368.153.211,47 × 1,5% ÷ 12 = **12.960.191,51**.

**Pendapatan dan PPN hasil tembakau (K-10..K-16a, K-80)**

| Produk | Kanal | Kotor | Potongan | Retur | Neto | Dasar setara = vol × HJE × 9,9% ÷ 11% | Selisih |
|---|---|---|---|---|---|---|---|
| kretek mesin | distributor wilayah | 4.502.400.000,00 | 90.048.000,00 | 8.824.704,00 | 4.403.527.296,00 | 4.536.000.000,00 | 132.472.704,00 |
| kretek mesin | grosir dan pengecer besar | 1.987.200.000,00 | 19.872.000,00 | 5.901.984,00 | 1.961.426.016,00 | 1.944.000.000,00 | -17.426.016,00 |
| kretek lintingan tangan | distributor wilayah | 1.367.400.000,00 | 27.348.000,00 | 4.020.156,00 | 1.336.031.844,00 | 1.545.480.000,00 | 209.448.156,00 |
| kretek lintingan tangan | grosir dan pengecer besar | 943.400.000,00 | 9.434.000,00 | 3.735.864,00 | 930.230.136,00 | 1.030.320.000,00 | 100.089.864,00 |
| rokok putih mesin | distributor wilayah | 1.102.080.000,00 | 22.041.600,00 | 4.320.153,60 | 1.075.718.246,40 | 944.640.000,00 | -131.078.246,40 |
| rokok putih mesin | grosir dan pengecer besar | 280.440.000,00 | 2.804.400,00 | 0,00 | 277.635.600,00 | 236.160.000,00 | -41.475.600,00 |

Pendapatan bersih = **9.984.569.138,40**. PPN keluaran = Σ(neto + selisih) × 11% = 10.236.600.000,00 × 11% = **1.126.026.000,00**.

**Laba rugi (K-37, K-44, K-45, K-100)**

- Beban pokok = HPP produk 2.419.423.713,64 + menganggur 0,00 + afkir 1.734.457,47 + cukai 6.556.152.084,86 + NRV 8.417.299,52 = **8.985.727.555,49**
- Laba kotor = 9.984.569.138,40 − 8.985.727.555,49 = **998.841.582,91**
- Beban penjualan = kirim 120.552.000,00 + komisi 15.846.458,76 + promosi 90.540.810,00 + listing 15.000.000,00 + SDM JUAL 141.581.020,00 + penyusutan JUAL 5.000.000,00 + kerugian piutang 16.710.990,91 = **405.231.279,67**
- Beban umum = beban tunai 38.228.342,00 + SDM UMUM 177.589.168,00 + penyusutan UMUM 2.500.000,00 + imbalan 10.000.000,00 + amortisasi prepaid 5.666.666,67 = **233.984.176,67**
- Lain-lain = **3.000.000,00**; laba usaha = **362.626.126,57**; penyusutan total 86.893.655,60; EBITDA **449.519.782,18**
- Beban keuangan = bunga kredit investasi 26.950.000,00 + bunga rekening koran 0,00 + bunga sewa 5.881.716,02 + jaminan 12.960.191,51 − pendapatan bunga 800.000,00 = **44.991.907,53**
- Laba sebelum pajak = **317.634.219,04**; PKP kumulatif 489.523.594,81 → PPh tahun berjalan × 22% = 107.695.190,86; beban pajak kini = **70.979.528,19**; laba bersih = **246.654.690,85**

**Pajak dan modal kerja (K-81..K-96)**

- Dasar pembelian non-bahan = beban umum tunai 38.228.342,00 + overhead pabrik tunai (pool 4–10 + kegiatan + energi) 233.733.007,70 + kirim + promosi + listing = **498.054.159,70**
- PPN masukan = (beli bahan 1.257.812.971,23 + 498.054.159,70 + capex 500.000.000,00) × 11% × 90% = **223.330.845,96**; setoran = 547.488.573,05; saldo PPN = 547.488.573,05 + 1.126.026.000,00 − 223.330.845,96 − 547.488.573,05 = **902.695.154,04**
- Utang PPh = -23.284.337,33 + 70.979.528,19 − PPh 25 60.000.000,00 = **-12.304.809,14** (bertanda)
- Piutang: distributor wilayah 6.815.277.386,40 × 1,11 × 21 ÷ 28 = 5.673.718.424,18; grosir dan pengecer besar 3.169.291.752,00 × 1,11 × 14 ÷ 28 = 1.758.956.922,36; cadangan 45.958.161,34
- Persediaan = bahan 4.892.173.680,76 + BDP 179.571.786,33 + jadi 908.721.864,39 + pita 4.041.823.777,83 + cukai melekat 2.380.583.294,17 − NRV 10.025.364,55 = **12.392.849.038,94**
- Aset modal kerja = **20.136.232.890,80** (piutang neto + persediaan + uang muka pemasok 300.000.000,00 + prepaid 56.666.666,67)
- Liabilitas modal kerja = utang bahan 1.481.074.773,62 + utang lain 390.972.515,36 + akrual 48.564.526,73 + THR 534.130.666,67 + gaji 156.209.020,23 + BPJS 22.856.897,71 + bonus 101.830.666,67 + imbalan 428.000.000,00 + PPh -12.304.809,14 + PPN 902.695.154,04 + utang cukai 9.425.593.828,61 + utang pajak rokok 942.559.382,86 = **14.422.182.623,36**

**Arus kas dan neraca (K-71, K-102, K-103)**

- Operasi = laba bersih 246.654.690,85 + penyusutan 86.893.655,60 − kenaikan aset MK (20.136.232.890,80 − 17.785.401.251,18) + kenaikan liab MK (14.422.182.623,36 − 12.136.629.449,57) = **268.269.880,63**
- Investasi = − capex 500.000.000,00 = **-500.000.000,00**
- Pendanaan sebelum revolver = cair 400.000.000,00 − angsuran 60.000.000,00 − pokok sewa 14.118.283,98 − dividen 0,00 = **325.881.716,02**
- Kas sebelum revolver = 2.964.990.567,08 + 268.269.880,63 + -500.000.000,00 + 325.881.716,02 = 3.059.142.163,73 (minimum 1.000.000.000) → revolver 0,00; kas akhir **3.059.142.163,73**
- Aset = kas + MK aset + aset tetap neto 4.465.000.000,00 + AdP 500.000.000,00 + hak guna 574.384.290,54 = **28.734.759.345,08**; liabilitas = MK liab + pinjaman 3.280.000.000,00 + liab. sewa 574.053.317,77 = **18.276.235.941,13**; ekuitas = modal 8.000.000.000,00 + saldo laba 2.458.523.403,95 = **10.458.523.403,95**; selisih 0,00
- Pemeriksaan kas metode langsung (termasuk suku PPN hasil tembakau yang tidak ditagih 27.723.394,78): selisih 0,00

### 3.3 Maret 2027 (31 hari, 20 hari kerja)

**Rencana barang jadi (K-23) dan alur stasiun (K-21a)**

| Produk | Stok awal | Jual | Target akhir = jual bln berikut × hari ÷ hari kal. | Dihapus = awal × afkir | Produksi | Stok akhir |
|---|---|---|---|---|---|---|
| kretek mesin | 153.571,43 | 430.000,00 | 430.000 × 10 ÷ 31 = 138.709,68 | 153,57 | 430.000,00 + 138.709,68 + 153,57 − 153.571,43 = **415.291,82** | 138.709,68 |
| kretek lintingan tangan | 100.714,29 | 235.000,00 | 235.000 × 12 ÷ 31 = 90.967,74 | 201,43 | 235.000,00 + 90.967,74 + 201,43 − 100.714,29 = **225.454,88** | 90.967,74 |
| rokok putih mesin | 54.285,71 | 76.000,00 | 76.000 × 20 ÷ 31 = 49.032,26 | 217,14 | 76.000,00 + 49.032,26 + 217,14 − 54.285,71 = **70.963,69** | 49.032,26 |

| Produk | Masuk racik (= produksi ÷ faktor hilir) | Keluar racik | Masuk linting | Keluar linting | Masuk kemas | Keluar kemas |
|---|---|---|---|---|---|---|
| kretek mesin | 415.291,82 ÷ 0.95549850 = 434.633,67 | 421.594,66 | 421.594,66 | 417.378,71 | 417.378,71 | 415.291,82 |
| kretek lintingan tangan | 225.454,88 ÷ 0.93139200 = 242.062,29 | 232.379,80 | 232.379,80 | 227.732,21 | 227.732,21 | 225.454,88 |
| rokok putih mesin | 70.963,69 ÷ 0.95549850 = 74.268,76 | 72.040,70 | 72.040,70 | 71.320,29 | 71.320,29 | 70.963,69 |

**Jam, utilisasi, shift (K-20, K-22, K-22a, K-31)**

| Stasiun | Jam tersedia shift dasar | Jam satu shift | Jam mesin dibutuhkan | Utilisasi | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|
| racik dan saus | 257,60 | 128,80 | 126,71 | 0.491868 | 0 | 0,00 |
| linting | 756,00 | 378,00 | 103,53 | 0.136944 | 0 | 0,00 |
| kemas dan pita | 252,00 | 126,00 | 241,45 | 0.958142 | 0 | 0,00 |

Utilisasi penentu = 0.958142 (kemas dan pita); faktor serap = min(1; 0.958142 ÷ 0,85) = **1.000000**. Jam kemas cukup; tidak ada shift dibuka.

| Produk | Jam mesin | Jam orang |
|---|---|---|
| kretek mesin | 290,3119 | 1.302,4233 |
| kretek lintingan tangan | 124,3232 | 10.075,2137 |
| rokok putih mesin | 57,0517 | 236,9619 |

**Bahan (K-25..K-27)**

| Bahan | Pakai | Pakai bln berikut | Target = × hari ÷ hari kal. | Stok awal | Beli (sat.) | Harga | Beli Rp | Rata-rata | Pakai Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|---|
| tembakau daun | 6.553,25 | 6.553,25 | 50.734,83 | 56.170,70 | 1.117,37 | 72.000 | 80.450.941,36 | 68.736,1045 | 450.444.780,41 | 3.487.314.429,02 |
| cengkeh | 2.097,89 | 2.097,89 | 4.060,42 | 4.495,47 | 1.662,84 | 120.000 | 199.540.841,50 | 119.487,9526 | 250.672.077,28 | 485.171.762,48 |
| saus dan perisa | 208,51 | 208,51 | 201,78 | 223,40 | 186,89 | 250.000 | 46.722.589,05 | 250.000,0000 | 52.127.515,80 | 50.445.983,04 |
| kertas rokok dan filter | 8.882.455,66 | 8.882.455,66 | 8.595.924,83 | 9.516.916,78 | 7.961.463,71 | 22 | 175.152.201,66 | 22,0000 | 195.414.024,47 | 189.110.346,26 |
| kemasan pak dan karton | 725.944,60 | 725.944,60 | 468.351,35 | 518.531,86 | 675.764,10 | 450 | 304.093.843,77 | 450,0000 | 326.675.069,79 | 210.758.109,54 |

**SDM (K-51..K-58)**

| Kelompok | Dasar upah/orang | Gaji (+lembur) | Upah borongan + shift | THR | Bonus | BPJS | Total biaya SDM | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.505.000,00 | 191.012.000,00 | 159.321.451,92 + 0,00 | 15.016.666,67 | 15.016.666,67 | 18.993.080,00 | 399.359.865,25 | 56.505.395,47 | 6.126.800,00 |
| TIDAK_LANGSUNG | 4.558.000,00 | 85.325.760,00 | 0,00 + 0,00 | 6.837.000,00 | 6.837.000,00 | 8.647.437,60 | 107.647.197,60 | 13.762.219,35 | 2.789.496,00 |
| STAF_PABRIK | 9.752.000,00 | 97.520.000,00 | 0,00 + 0,00 | 8.126.666,67 | 8.126.666,67 | 10.278.608,00 | 124.051.941,33 | 15.729.032,26 | 3.315.680,00 |
| JUAL | 7.950.000,00 | 111.300.000,00 | 0,00 + 0,00 | 9.275.000,00 | 9.275.000,00 | 11.731.020,00 | 141.581.020,00 | 17.951.612,90 | 3.784.200,00 |
| UMUM | 11.660.000,00 | 139.920.000,00 | 0,00 + 0,00 | 11.660.000,00 | 11.660.000,00 | 14.349.168,00 | 177.589.168,00 | 22.567.741,94 | 4.628.763,87 |

Upah borongan = keluar linting kretek lintingan tangan 227.732,21 × 660 × 1,06 = **159.321.451,92**, seluruhnya ke kretek lintingan tangan (tarif kedua produk mesin nol). Tampilan saja: tarif rata-rata stasiun linting = Σ(keluar linting × tarif/pak) ÷ Σ keluar linting = 227.732,21 × 660 ÷ 716.431,21 = **209,794401**/pak.

**Pool overhead (K-29..K-32)**

| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 107.647.197,60 | 0,00 | 107.647.197,60 | 107.647.197,60 | 0,00 |
| staf pabrik | 124.051.941,33 | 0,00 | 124.051.941,33 | 124.051.941,33 | 0,00 |
| penyusutan pabrik | 84.601.988,94 | 0,00 | 84.601.988,94 | 84.601.988,94 | 0,00 |
| listrik pabrik | 45.406.216,22 | 22.703.108,11 | 22.703.108,11 | 22.703.108,11 | 9.518.894,98 |
| air dan utilitas | 10.090.270,27 | 4.036.108,11 | 6.054.162,16 | 6.054.162,16 | 1.427.834,25 |
| pemeliharaan mesin | 40.361.081,08 | 12.108.324,32 | 28.252.756,76 | 28.252.756,76 | 7.139.171,23 |
| pemeliharaan bangunan | 12.108.324,32 | 0,00 | 12.108.324,32 | 12.108.324,32 | 0,00 |
| rumah tangga pabrik | 12.108.324,32 | 0,00 | 12.108.324,32 | 12.108.324,32 | 0,00 |
| mutu dan sanitasi | 35.315.945,95 | 0,00 | 35.315.945,95 | 35.315.945,95 | 0,00 |
| asuransi pabrik | 10.090.270,27 | 0,00 | 10.090.270,27 | 10.090.270,27 | 0,00 |

Penyusutan pabrik = aset tetap PABRIK + aset hak guna = 84.601.988,94. Jumlah jam mesin semua produk 471,6868. Beban kapasitas menganggur = Σ(tetap − terserap) = **0,00**. Harga listrik proses = 1.450 × indeks = 1.463,0892/kWh.

**Biaya produk, barang jadi, pita, cukai, NRV (K-33..K-35e)**

| Produk | Bahan | Upah b1 + b2 + b3 | Energi | Overhead (alokasi + kegiatan) | Biaya produksi | WIP awal → akhir | Selesai | Biaya/pak | HPP | Afkir | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| kretek mesin | 702.078.842,87 | 0,00 + 0,00 + 26.917.125,36 = 26.917.125,36 | 27.495.686,17 | 171.280.061,72 + 11.131.436,59 | 938.903.152,70 | 77.370.937,38 → 60.574.396,95 | 955.699.693,13 | (334.522.415,58 + 955.699.693,13) ÷ 568.863,25 = 2.268,0708 | 975.270.432,52 | 348.310,87 | 314.603.365,33 |
| kretek lintingan tangan | 449.545.905,90 | 159.321.451,92 + 0,00 + 208.224.006,63 = 367.545.458,55 | 8.347.832,84 | 277.613.153,35 + 4.766.927,61 | 1.107.819.278,25 | 87.958.871,46 → 71.472.211,50 | 1.124.305.938,22 | (451.960.941,05 + 1.124.305.938,22) ÷ 326.169,17 = 4.832,6667 | 1.135.676.667,57 | 973.437,14 | 439.616.774,54 |
| rokok putih mesin | 123.708.718,99 | 0,00 + 0,00 + 4.897.281,35 = 4.897.281,35 | 5.531.589,83 | 32.888.345,23 + 2.187.536,27 | 169.213.471,66 | 14.241.977,48 → 10.916.998,17 | 172.538.450,98 | (122.238.507,77 + 172.538.450,98) ÷ 125.249,40 = 2.353,5199 | 178.867.513,13 | 511.050,04 | 115.398.395,57 |

| Produk | Pita terpakai | Target pita | Stok pita awal | Ditebus | Nilai ditebus | Rata pita | Nilai terpakai | Saldo pita | Rata pungutan melekat | Beban cukai jual / keluar / hapus | Cukai melekat akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| kretek mesin | 416.537,70 | 268.734,00 | 297.526,93 | 387.744,77 | 3.685.126.269,95 | 9.504,0000 | 3.958.774.260,29 | 2.554.047.909,86 | (1.463.916.335,94 + 3.958.774.260,29) ÷ 568.863,25 = 9.532,5029 | 4.098.976.267,32 / 0,00 / 731.960,05 | 1.322.250.408,81 |
| kretek lintingan tangan | 226.582,16 | 146.182,04 | 161.844,40 | 210.919,80 | 696.035.333,34 | 3.300,0000 | 747.721.125,41 | 482.400.726,07 | (334.022.958,59 + 747.721.125,41) ÷ 326.169,17 = 3.316,5124 | 779.380.403,57 / 0,00 / 334.020,17 | 301.695.640,09 |
| rokok putih mesin | 56.941,26 | 45.920,37 | 50.840,41 | 52.021,22 | 695.835.868,47 | 13.376,0000 | 761.646.322,61 | 614.230.905,33 | (582.643.999,64 + 761.646.322,61) ÷ 125.249,40 = 10.732,9082 | 815.701.023,23 / 203.315.200,00 / 1.165.287,18 | 526.258.724,66 |

| Produk | Cukai timbul = (ditebus + jual × porsi keluar) × tarif/pak | Utang cukai = × tunda × 60 ÷ hari | Utang pajak rokok | Kebutuhan NRV = stok akhir × max(0; biaya + rata − NRV) | Beban NRV |
|---|---|---|---|---|---|
| kretek mesin | 3.350.114.790,86 | 5.187.274.514,88 | 518.727.451,49 | 138.709,68 × max(0; -1.499,4263) = 0,00 | 0,00 |
| kretek lintingan tangan | 632.759.393,94 | 612.347.800,59 | 61.234.780,06 | 90.967,74 × max(0; -150,8210) = 0,00 | 0,00 |
| rokok putih mesin | 817.410.062,24 | 1.265.667.193,15 | 126.566.719,31 | 49.032,26 × max(0; 286,4281) = 14.044.217,01 | 4.018.852,46 |

Beban jaminan = Σ(utang cukai + pajak rokok akhir) 7.771.818.459,48 × 1,5% ÷ 12 = **9.714.773,07**.

**Pendapatan dan PPN hasil tembakau (K-10..K-16a, K-80)**

| Produk | Kanal | Kotor | Potongan | Retur | Neto | Dasar setara = vol × HJE × 9,9% ÷ 11% | Selisih |
|---|---|---|---|---|---|---|---|
| kretek mesin | distributor wilayah | 4.033.400.000,00 | 80.668.000,00 | 7.905.464,00 | 3.944.826.536,00 | 4.063.500.000,00 | 118.673.464,00 |
| kretek mesin | grosir dan pengecer besar | 1.806.000.000,00 | 18.060.000,00 | 5.363.820,00 | 1.782.576.180,00 | 1.741.500.000,00 | -41.076.180,00 |
| kretek lintingan tangan | distributor wilayah | 1.212.600.000,00 | 24.252.000,00 | 3.565.044,00 | 1.184.782.956,00 | 1.370.520.000,00 | 185.737.044,00 |
| kretek lintingan tangan | grosir dan pengecer besar | 836.600.000,00 | 8.366.000,00 | 3.312.936,00 | 824.921.064,00 | 913.680.000,00 | 88.758.936,00 |
| rokok putih mesin | distributor wilayah | 1.021.440.000,00 | 20.428.800,00 | 4.004.044,80 | 997.007.155,20 | 875.520.000,00 | -121.487.155,20 |
| rokok putih mesin | grosir dan pengecer besar | 259.920.000,00 | 2.599.200,00 | 0,00 | 257.320.800,00 | 218.880.000,00 | -38.440.800,00 |

Pendapatan bersih = **8.991.434.691,20**. PPN keluaran = Σ(neto + selisih) × 11% = 9.183.600.000,00 × 11% = **1.010.196.000,00**.

**Laba rugi (K-37, K-44, K-45, K-100)**

- Beban pokok = HPP produk 2.289.814.613,22 + menganggur 0,00 + afkir 1.832.798,05 + cukai 5.899.604.161,52 + NRV 4.018.852,46 = **8.195.270.425,25**
- Laba kotor = 8.991.434.691,20 − 8.195.270.425,25 = **796.164.265,95**
- Beban penjualan = kirim 107.976.000,00 + komisi 14.324.090,22 + promosi 90.812.432,43 + listing 15.000.000,00 + SDM JUAL 141.581.020,00 + penyusutan JUAL 5.000.000,00 + kerugian piutang -8.563.003,46 = **366.130.539,19**
- Beban umum = beban tunai 38.343.027,03 + SDM UMUM 177.589.168,00 + penyusutan UMUM 2.500.000,00 + imbalan 10.000.000,00 + amortisasi prepaid 5.666.666,67 = **234.098.861,69**
- Lain-lain = **0,00**; laba usaha = **195.934.865,07**; penyusutan total 92.101.988,94; EBITDA **288.036.854,01**
- Beban keuangan = bunga kredit investasi 30.066.666,67 + bunga rekening koran 0,00 + bunga sewa 5.740.533,18 + jaminan 9.714.773,07 − pendapatan bunga 800.000,00 = **44.721.972,92**
- Laba sebelum pajak = **151.212.892,15**; PKP kumulatif 645.736.486,96 → PPh tahun berjalan × 22% = 142.062.027,13; beban pajak kini = **34.366.836,27**; laba bersih = **116.846.055,88**

**Pajak dan modal kerja (K-81..K-96)**

- Dasar pembelian non-bahan = beban umum tunai 38.343.027,03 + overhead pabrik tunai (pool 4–10 + kegiatan + energi) 224.941.441,73 + kirim + promosi + listing = **477.072.901,19**
- PPN masukan = (beli bahan 805.960.417,34 + 477.072.901,19 + capex 0,00) × 11% × 90% = **127.020.298,53**; setoran = 902.695.154,04; saldo PPN = 902.695.154,04 + 1.010.196.000,00 − 127.020.298,53 − 902.695.154,04 = **883.175.701,47**
- Utang PPh = -12.304.809,14 + 34.366.836,27 − PPh 25 60.000.000,00 = **-37.937.972,87** (bertanda)
- Piutang: distributor wilayah 6.126.616.647,20 × 1,11 × 21 ÷ 31 = 4.606.820.453,10; grosir dan pengecer besar 2.864.818.044,00 × 1,11 × 14 ÷ 31 = 1.436.105.561,41; cadangan 37.395.157,88
- Persediaan = bahan 4.422.800.630,34 + BDP 142.963.606,62 + jadi 869.618.535,44 + pita 3.650.679.541,27 + cukai melekat 2.150.204.773,57 − NRV 14.044.217,01 = **11.222.222.870,23**
- Aset modal kerja = **17.728.753.726,86** (piutang neto + persediaan + uang muka pemasok 450.000.000,00 + prepaid 51.000.000,00)
- Liabilitas modal kerja = utang bahan 857.177.901,92 + utang lain 338.260.076,39 + akrual 42.465.236,90 + THR 0,00 + gaji 126.516.001,92 + BPJS 20.644.939,87 + bonus 152.746.000,00 + imbalan 438.000.000,00 + PPh -37.937.972,87 + PPN 883.175.701,47 + utang cukai 7.065.289.508,61 + utang pajak rokok 706.528.950,86 = **10.592.866.345,07**

**Arus kas dan neraca (K-71, K-102, K-103)**

- Operasi = laba bersih 116.846.055,88 + penyusutan 92.101.988,94 − kenaikan aset MK (17.728.753.726,86 − 20.136.232.890,80) + kenaikan liab MK (10.592.866.345,07 − 14.422.182.623,36) = **-1.212.889.069,53**
- Investasi = − capex 0,00 = **0,00**
- Pendanaan sebelum revolver = cair 0,00 − angsuran 60.000.000,00 − pokok sewa 14.259.466,82 − dividen 600.000.000,00 = **-674.259.466,82**
- Kas sebelum revolver = 3.059.142.163,73 + -1.212.889.069,53 + 0,00 + -674.259.466,82 = 1.171.993.627,38 (minimum 1.000.000.000) → revolver 0,00; kas akhir **1.171.993.627,38**
- Aset = kas + MK aset + aset tetap neto 4.889.791.666,67 + AdP 0,00 + hak guna 557.490.634,94 = **24.348.029.655,85**; liabilitas = MK liab + pinjaman 3.220.000.000,00 + liab. sewa 559.793.850,95 = **14.372.660.196,02**; ekuitas = modal 8.000.000.000,00 + saldo laba 1.975.369.459,82 = **9.975.369.459,82**; selisih 0,00
- Pemeriksaan kas metode langsung (termasuk suku PPN hasil tembakau yang tidak ditagih 21.138.183,97): selisih 0,00

## 4. Baris AKUN di kunci.csv

Akun neraca: saldo akhir; akun laba rugi: kumulatif sejak Januari; debit positif, kredit negatif. `PERS_JADI` = barang jadi tanpa cukai + cukai melekat (selaras `tb_awal.csv`); `K18_PERS_PITA` = saldo pita; `PENYISIHAN_PERS` = − cadangan NRV. `UTANG_PPN` dan `UTANG_PPH` bruto (lawan `PPN_MASUK` dan `PPH25` kumulatif), sesuai KONTRAK butir 9. Akun laba rugi mengikuti tabel O.2 (biaya pabrik dicatat menurut sifat, lalu bagian yang dibebankan ke produksi dikeluarkan lewat `BIAYA_DISERAP`). `KAPITALISASI_BIAYA` nol dan tidak diberi baris. `SALDO_LABA` tidak diberi baris AKUN (lihat CATATAN-PENYUSUN).

| Bulan | Upah langsung | Energi proses | Overhead per produk | Biaya konversi bulan itu | AKUN:BIAYA_DISERAP (kumulatif) |
|---|---|---|---|---|---|
| 2027-01 | 390.382.202,58 | 36.853.042,94 | 458.606.626,46 | 885.841.871,98 | -885.841.871,98 |
| 2027-02 | 489.731.166,64 | 47.829.423,15 | 496.996.379,09 | 1.034.556.968,87 | -1.920.398.840,85 |
| 2027-03 | 399.359.865,25 | 41.375.108,84 | 499.867.460,76 | 940.602.434,85 | -2.861.001.275,70 |

Hubungan kontrol (O.2), lulus tiap bulan dengan presisi penuh: jumlah akun neraca (dengan saldo laba) = 0; jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE`.
