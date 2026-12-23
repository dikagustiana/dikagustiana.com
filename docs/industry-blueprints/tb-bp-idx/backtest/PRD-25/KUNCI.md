# KUNCI PRD-25: pabrik produk perawatan diri dan rumah tangga (rekaan)

Disusun dengan tangan oleh penyusun kunci, hanya dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-25, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan `masukan/*.csv` (sudah ditetapkan, tidak diubah). Pola lapis umum diambil dari hitung tangan PRD-03 yang sudah cocok, lalu disesuaikan dengan butir bertanda † di PRD-25. Tidak ada rumus registry, paket, folder tertutup, skrip mesin, atau keluaran mesin yang dibaca.

Hitungan pendamping: `/home/claude/skenario_prd25/kunci/hitung.py` (pecahan penuh), `tulis.py` (kunci.csv, kunci_rinci.csv, pemeriksaan), `kunci_md.py` (berkas ini). Angka di sini ditampilkan dua desimal (titik ribuan, koma desimal); `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal.

## 1. Cerita bisnis

Sebuah pabrik rekaan membuat empat produk: **produk cair** (sampo dan sabun cair, botol 0,4 kg), **deterjen bubuk** (pouch 0,5 kg), **sabun batangan**, dan **maklon private label** (refill 0,8 kg untuk pemilik merek). Lima stasiun berurutan: penimbangan dan mixing bulk, filling dan capping, plodding dan stamping, labeling dan packing, uji dan rilis. Sabun batangan tidak lewat mixing dan filling; tiga produk lain tidak lewat plodding. Filling adalah titik sempit: di Februari jam mesin yang dibutuhkan melampaui jam tersedia shift dasar sehingga satu shift cadangan dibuka (Rp60 jt × indeks upah); di Maret utilisasi filling 99,7% sehingga tidak ada shift tambahan.

Kanal: ritel modern (potongan 10%, bayar 45 hari, listing Rp15 jt/bulan, klaim produk cair 0,3%), distributor dan grosir (potongan 5%, 30 hari), daring (potongan 8%, 7 hari, komisi 5%, ongkos kirim Rp900/pcs), pemilik merek maklon (tanpa potongan, 45 hari). Harga maklon naik dari Rp20.000 ke Rp20.500 di Maret; harga pesanan bahan bulk naik ke Rp11.600/kg di Maret dan noodle sabun ke Rp21.500/kg mulai Februari. Upah naik 6,5% di Januari; inflasi 0,3% per bulan. Mesin filling tambahan dibeli Februari (Rp350 jt) dan siap pakai Maret; kendaraan distribusi dijual Maret Rp250 jt; gudang bahan kemasan disewa mulai Februari (PSAK 116, tujuan PABRIK). Kredit investasi cair Rp250 jt di Februari; THR dibayar Maret; dividen Rp400 jt di Maret. Kas tidak pernah turun di bawah minimum Rp600 jt sehingga rekening koran tidak ditarik. Skenario dasar: semua input skenario kosong.

## 2. Angka masukan dalam bahasa biasa

### Kalender dan indeks (K-05, K-07)
| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 5 | 26 | 1.003000000 | 1.065 |
| 2027-02 | 28 | 4 | 24 | 1.006009000 | 1.065 |
| 2027-03 | 31 | 7 | 24 | 1.009027027 | 1.065 |

### Penjualan (K-10..K-14)
| Produk | Kanal | Volume Jan / Feb / Mar (pcs) | Harga daftar Jan / Feb / Mar | Potongan | Klaim | Retur |
|---|---|---|---|---|---|---|
| produk cair (sampo dan sabun cair) | ritel modern | 27.900 / 34.200 / 36.000 | 23.000 / 23.000 / 23.000 | 10% | 0,3% | 1% |
| produk cair (sampo dan sabun cair) | distributor dan grosir | 24.800 / 30.400 / 32.000 | 21.000 / 21.000 / 21.000 | 5% | 0% | 0,5% |
| produk cair (sampo dan sabun cair) | daring | 9.300 / 11.400 / 12.000 | 24.000 / 24.000 / 24.000 | 8% | 0% | 2% |
| deterjen bubuk | ritel modern | 19.200 / 23.200 / 24.000 | 16.000 / 16.000 / 16.000 | 10% | 0% | 1% |
| deterjen bubuk | distributor dan grosir | 26.400 / 31.900 / 33.000 | 14.500 / 14.500 / 14.500 | 5% | 0% | 0,4% |
| deterjen bubuk | daring | 2.400 / 2.900 / 3.000 | 16.500 / 16.500 / 16.500 | 8% | 0% | 0% |
| sabun batangan | ritel modern | 70.000 / 84.000 / 87.500 | 4.900 / 4.900 / 4.900 | 10% | 0% | 0,8% |
| sabun batangan | distributor dan grosir | 120.000 / 144.000 / 150.000 | 4.500 / 4.500 / 4.500 | 5% | 0% | 0,3% |
| sabun batangan | daring | 10.000 / 12.000 / 12.500 | 5.100 / 5.100 / 5.100 | 8% | 0% | 1% |
| maklon private label | pemilik merek maklon | 20.000 / 22.000 / 26.000 | 20.000 / 20.000 / 20.500 | 0% | 0% | 0,3% |

Afal: deterjen 30% reject terjual @ Rp3.000, sabun 50% @ Rp800 (tunai, kena PPN). Ongkos kirim/pcs: ritel 250, distributor 150, maklon 200, daring 900. Semua kanal kena PPN penuh (11%). Cadangan kerugian: ritel 1%, distributor 1%, maklon 0,5%, daring 0%.

### Stasiun (K-20, K-22, K-22a)
| Stasiun | Lini | Shift | Jam/shift | Henti lain | Setup jam × kali | Basis upah |
|---|---|---|---|---|---|---|
| penimbangan dan mixing bulk | 2 | 2 | 7 | 5% | 1.0 × 30 | BULANAN |
| filling dan capping | 1 | 2 | 7 | 6% | 1.5 × 24 | JAM |
| plodding dan stamping | 1 | 2 | 7 | 7% | 2.0 × 8 | BULANAN |
| labeling dan packing | 2 | 1 | 8 | 3% | 0.5 × 20 | BORONG |
| uji dan rilis | 1 | 1 | 8 | 2% | 0.0 × 0 | BULANAN |

Utilisasi normal 85%. Shift cadangan hanya filling (1 shift, Rp60.000.000 per shift per bulan, harga Des 2026). Tarif jam harian Rp24.000, tarif borongan labeling Rp45/pcs keluar (keduanya × indeks upah 1,065).

| Produk | Stasiun | Jam mesin/unit masuk | Jam orang/unit masuk | Reject |
|---|---|---|---|---|
| cair | mixing | 0.0006 | 0.004 | 0,5% |
| cair | filling | 0.0016 | 0.008 | 1% |
| cair | labeling | 0.0004 | 0.006 | 0,3% |
| cair | uji | 2e-05 | 0.0008 | 0,1% |
| deterjen | mixing | 0.0012 | 0.006 | 0,3% |
| deterjen | filling | 0.0018 | 0.009 | 1,2% |
| deterjen | labeling | 0.0004 | 0.006 | 0,4% |
| deterjen | uji | 2e-05 | 0.0008 | 0,1% |
| sabun | plodding | 0.001 | 0.004 | 2% |
| sabun | labeling | 0.0001 | 0.003 | 0,5% |
| sabun | uji | 1e-05 | 0.0003 | 0,1% |
| maklon | mixing | 0.0015 | 0.007 | 0,5% |
| maklon | filling | 0.002 | 0.01 | 1% |
| maklon | labeling | 0.0005 | 0.008 | 0,3% |
| maklon | uji | 2e-05 | 0.0008 | 0,2% |

### Barang jadi, resep, bahan (K-23..K-27)
| Produk | Stok awal (pcs) | Saldo awal Rp | Hari stok | Hapus | Hari BDP | WIP awal | Rework | Luas m² |
|---|---|---|---|---|---|---|---|---|
| cair | 30.000 | 315.000.000 | 15 | 0,2% | 2 | 40.000.000 | 0,5% | 400 |
| deterjen | 24.000 | 235.200.000 | 15 | 0,3% | 1 | 20.000.000 | 0% | 350 |
| sabun | 130.000 | 416.000.000 | 20 | 0,2% | 2 | 25.000.000 | 4% | 300 |
| maklon | 5.000 | 80.000.000 | 7 | 0,1% | 2 | 15.000.000 | 0% | 150 |

Resep per pcs (K-24):
| Produk | bahan baku bulk | noodle sabun | pewangi dan aktif | kemasan primer | label | karton |
|---|---|---|---|---|---|---|
| cair | 0,418557 | 0,000000 | 0,004000 | 1,620000 | 1,010000 | 0,041667 |
| deterjen | 0,515306 | 0,000000 | 0,002000 | 0,610000 | 0,000000 | 0,083333 |
| sabun | 0,000000 | 0,090000 | 0,001200 | 0,000000 | 1,020000 | 0,006944 |
| maklon | 0,834639 | 0,000000 | 0,003000 | 1,110000 | 1,010000 | 0,083333 |
- bulk cair = 0.4 × (1 + 0.015) ÷ 0.97 = 0,418557 kg/pcs
- bulk deterjen = 0.5 × (1 + 0.01) ÷ 0.98 = 0,515306 kg/pcs
- bulk maklon = 0.8 × (1 + 0.012) ÷ 0.97 = 0,834639 kg/pcs

| Bahan | Basis | Selisih pakai | Harga PO Jan/Feb/Mar | Potongan lot | Angkut | Susut terima | Landed Jan/Feb/Mar | Hari stok | Stok awal | Saldo awal |
|---|---|---|---|---|---|---|---|---|---|---|
| bahan baku bulk | MASUK | 1% | 11.000 / 11.000 / 11.600 | 0,5% | 250 | 0,3% | 11.228,69 / 11.228,69 / 11.827,48 | 20 | 60.000 | 678.000.000 |
| noodle sabun | MASUK | 1,5% | 21.000 / 21.500 / 21.500 | 0% | 300 | 0,2% | 21.342,69 / 21.843,69 / 21.843,69 | 25 | 16.000 | 340.800.000 |
| pewangi dan aktif | MASUK | 2% | 240.000 / 240.000 / 240.000 | 0% | 2.000 | 0,1% | 242.242,24 / 242.242,24 / 242.242,24 | 45 | 1.000 | 242.000.000 |
| kemasan primer | BAGUS | 0,5% | 1.000 / 1.000 / 1.000 | 1% | 15 | 0% | 1.005,00 / 1.005,00 / 1.005,00 | 30 | 100.000 | 100.500.000 |
| label | BAGUS | 1% | 150 / 150 / 150 | 0% | 2 | 0% | 152,00 / 152,00 / 152,00 | 30 | 300.000 | 45.300.000 |
| karton | BAGUS | 0,5% | 6.000 / 6.000 / 6.000 | 0% | 60 | 0,2% | 6.072,14 / 6.072,14 / 6.072,14 | 20 | 2.500 | 15.125.000 |

Landed = (harga PO × (1 − potongan lot) + angkut) ÷ (1 − susut terima). Energi: listrik Rp1.450, uap Rp450 per satuan (× indeks inflasi), pemakaian per unit keluar stasiun sesuai `isian.csv` (L3.PRD25.ENERGI_STD).

### Overhead pabrik (K-29..K-31)
Dasar bulanan (harga Des 2026): listrik Rp40 jt, air Rp15 jt, pemeliharaan mesin Rp25 jt, pemeliharaan bangunan Rp8 jt, rumah tangga Rp8 jt, mutu Rp20 jt, asuransi Rp6 jt. Tarif per jam mesin: listrik Rp20.000, air Rp6.000, pemeliharaan mesin Rp10.000. Porsi variabel: listrik 50%, air 40%, pemeliharaan mesin 30%. Porsi biaya bersama 100%.

### Lapis umum
| Kelompok | Orang | Gaji pokok + tunjangan | Lembur | Utang gaji awal | Utang BPJS awal | Utang THR awal |
|---|---|---|---|---|---|---|
| LANGSUNG | 50 | 4.700.000 | 8% | 37.900.000 | 23.500.000 | 176.200.000 |
| TIDAK_LANGSUNG | 16 | 4.400.000 | 5% | 11.400.000 | 7.000.000 | 52.800.000 |
| STAF_PABRIK | 8 | 9.700.000 | 0% | 12.500.000 | 7.800.000 | 58.200.000 |
| JUAL | 12 | 7.500.000 | 0% | 14.500.000 | 9.000.000 | 67.500.000 |
| UMUM | 10 | 11.000.000 | 0% | 17.700.000 | 11.000.000 | 82.500.000 |

THR dan bonus 1× upah, THR dibayar Maret, bonus Desember. BPJS: Kesehatan 4% (batas Rp12 jt), JHT 3,7%, JKK 0,54%, JKM 0,3% (tanpa batas), JP 2% (batas Rp10 jt). Hari gaji belum dibayar 5, BPJS 10, akrual 5, DPO bahan 30, DPO lain 20. Beban umum dasar: sewa kantor Rp12 jt, jasa profesional Rp20 jt, ATK Rp3 jt (× indeks inflasi). Promosi Rp90 jt × indeks. Imbalan kerja Rp8 jt/bulan, pesangon Rp10 jt di Februari. Prepaid: saldo awal Rp12 jt dan bayar Rp36 jt di Januari, masa 12 bulan. PPN 11%, porsi PPN masukan 90%, PPh 22%, koreksi fiskal Rp4 jt/bulan, PPh 25 Rp40 jt/bulan. Pendapatan bunga Rp0,5 jt/bulan, lain-lain Rp2 jt di Februari. Kredit investasi saldo Rp2 M, bunga 11%, angsuran Rp40 jt/bulan; rekening koran plafon Rp2 M, 14%, kas minimum Rp600 jt.

| Aset | Tujuan | Umur | Nilai sisa | Harga awal | Akumulasi awal | Penyusutan/bulan |
|---|---|---|---|---|---|---|
| tangki mixing dan lini filling | PABRIK | 120 | 0 | 4.800.000.000 | 2.880.000.000 | 40.000.000,00 / 40.000.000,00 / 40.000.000,00 |
| lini plodding dan stamping | PABRIK | 96 | 0 | 1.920.000.000 | 960.000.000 | 20.000.000,00 / 20.000.000,00 / 20.000.000,00 |
| mesin filling tambahan | PABRIK | 96 | 40.000.000 | 0 | 0 | 0,00 / 0,00 / 3.229.166,67 |
| kendaraan distribusi | JUAL | 96 | 80.000.000 | 400.000.000 | 160.000.000 | 3.333.333,33 / 3.333.333,33 / 0,00 |
| peralatan kantor | UMUM | 36 | 0 | 60.000.000 | 30.000.000 | 1.666.666,67 / 1.666.666,67 / 1.666.666,67 |

## 3. Langkah hitung per bulan

### Januari 2027 (2027-01; hari kalender 31, hari kerja 26)

**Rencana barang jadi dan alur unit (K-23, K-21a).**
| Produk | Jual | Target akhir = jual bln berikut × hari ÷ hari kal | Dihapus = awal × % | Produksi | Stok akhir | Input produksi | Reject total |
|---|---|---|---|---|---|---|---|
| cair | 62.000 | 76.000 × 15 ÷ 31 = 36.774,19 | 30.000 × 0,2% = 60,00 | 68.834,19 | 36.774,19 | 70.159,31 | 1.325,12 |
| deterjen | 48.000 | 58.000 × 15 ÷ 31 = 28.064,52 | 24.000 × 0,3% = 72,00 | 52.136,52 | 28.064,52 | 53.194,30 | 1.057,78 |
| sabun | 200.000 | 240.000 × 20 ÷ 31 = 154.838,71 | 130.000 × 0,2% = 260,00 | 225.098,71 | 154.838,71 | 231.077,87 | 5.979,16 |
| maklon | 20.000 | 22.000 × 7 ÷ 31 = 4.967,74 | 5.000 × 0,1% = 5,00 | 19.972,74 | 4.967,74 | 20.377,63 | 404,89 |

Unit masuk stasiun = produksi ÷ hasil kali (1 − reject) stasiun yang dilewati dari stasiun itu ke hilir:
| Produk | mixing | filling | plodding | labeling | uji |
|---|---|---|---|---|---|
| cair | 70.159,31 | 69.808,51 | 0,00 | 69.110,43 | 68.903,10 |
| deterjen | 53.194,30 | 53.034,71 | 0,00 | 52.398,30 | 52.188,70 |
| sabun | 0,00 | 0,00 | 231.077,87 | 226.456,32 | 225.324,03 |
| maklon | 20.377,63 | 20.275,74 | 0,00 | 20.072,99 | 20.012,77 |

**Kapasitas (K-20, K-22, K-22a).**
| Stasiun | Jam kotor = HK × shift × jam × lini | Henti = lain + setup ÷ kotor | Tersedia | Jam mesin | Utilisasi | Jam 1 shift | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|---|
| mixing | 728,00 | 0,091209 | 661,60 | 136,50 | 0,206311 | 330,80 | 0 | 0,00 |
| filling | 364,00 | 0,158901 | 306,16 | 247,71 | 0,809079 | 153,08 | 0 | 0,00 |
| plodding | 364,00 | 0,113956 | 322,52 | 231,08 | 0,716476 | 161,26 | 0 | 0,00 |
| labeling | 416,00 | 0,054038 | 393,52 | 81,29 | 0,206560 | 393,52 | 0 | 0,00 |
| uji | 208,00 | 0,020000 | 203,84 | 5,08 | 0,024899 | 203,84 | 0 | 0,00 |

Utilisasi penentu = 0,809079; faktor serap = min(1; 0,809079 ÷ 0,85) = 0,951858. Jam mesin semua produk = 701,64; jam orang semua produk = 4.654,78.

**Bahan (K-25..K-27).**
| Bahan | Pakai | Pakai bln berikut | Target = berikut × hari ÷ hari kal | Stok awal | Beli | Harga | Beli Rp | Rata-rata | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| bahan baku bulk | 74.374,52 | 88.475,86 | 57.081,20 | 60.000,00 | 71.455,72 | 11.228,69 | 802.353.859,55 | 11.261,24 | 837.548.993,85 | 642.804.865,69 |
| noodle sabun | 20.264,61 | 23.770,53 | 19.169,78 | 16.000,00 | 23.434,38 | 21.342,69 | 500.152.700,79 | 21.325,37 | 432.150.127,78 | 408.802.573,01 |
| pewangi dan aktif | 727,22 | 861,31 | 1.250,29 | 1.000,00 | 977,51 | 242.242,24 | 236.794.135,20 | 242.119,74 | 176.073.447,77 | 302.720.687,43 |
| kemasan primer | 166.311,83 | 198.124,69 | 191.733,57 | 100.000,00 | 258.045,40 | 1.005,00 | 259.335.630,00 | 1.005,00 | 167.143.393,17 | 192.692.236,84 |
| label | 322.488,65 | 379.834,64 | 367.581,91 | 300.000,00 | 390.070,56 | 152,00 | 59.290.724,99 | 151,57 | 48.878.076,01 | 55.712.648,98 |
| karton | 10.492,58 | 12.460,45 | 8.039,00 | 2.500,00 | 16.031,59 | 6.072,14 | 97.346.105,28 | 6.069,16 | 63.681.136,52 | 48.789.968,76 |

Pakai MASUK = input produksi × resep × (1 − rework) × (1 + selisih); pakai BAGUS = produksi × resep × (1 + selisih).

**SDM (K-51..K-58).**
| Kelompok | Dasar upah | Gaji | Upah harian+borongan (termasuk shift) | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.005.500,00 | 270.297.000,00 | 49.218.121,41 | 20.856.250,00 | 20.856.250,00 | 26.378.985,00 | 387.606.606,41 | 51.534.697,00 | 8.509.350,00 | 197.056.250,00 |
| TIDAK_LANGSUNG | 4.686.000,00 | 78.724.800,00 | 0,00 | 6.248.000,00 | 6.248.000,00 | 7.902.470,40 | 99.123.270,40 | 12.697.548,39 | 2.549.184,00 | 59.048.000,00 |
| STAF_PABRIK | 10.330.500,00 | 82.644.000,00 | 0,00 | 6.887.000,00 | 6.887.000,00 | 8.657.797,60 | 105.075.797,60 | 13.329.677,42 | 2.792.837,94 | 65.087.000,00 |
| JUAL | 7.987.500,00 | 95.850.000,00 | 0,00 | 7.987.500,00 | 7.987.500,00 | 10.102.590,00 | 121.927.590,00 | 15.459.677,42 | 3.258.900,00 | 75.487.500,00 |
| UMUM | 11.715.000,00 | 117.150.000,00 | 0,00 | 9.762.500,00 | 9.762.500,00 | 12.004.610,00 | 148.679.610,00 | 18.895.161,29 | 3.872.454,84 | 92.262.500,00 |

Upah harian dan borongan engine (tanpa shift) = 49.218.121,41: jam orang filling × 24.000 × 1.065 + unit keluar labeling × 45 × 1.065. Biaya shift = 0,00. Sisa upah langsung (gaji bulanan, THR, bonus, BPJS LANGSUNG) = 387.606.606,41 − 49.218.121,41 − 0,00 = 338.388.485,00, dibagi menurut jam orang.

**Pool overhead (K-29..K-32).**
| Pool | Nilai (dasar) | Bagian gerak | Variabel | Tetap | Tetap terserap | Menganggur |
|---|---|---|---|---|---|---|
| SDM tidak langsung | 99.123.270,40 | 0,00 | 0,00 | 99.123.270,40 | 94.351.230,85 | 4.772.039,55 |
| staf pabrik | 105.075.797,60 | 0,00 | 0,00 | 105.075.797,60 | 100.017.188,66 | 5.058.608,94 |
| penyusutan pabrik | 60.000.000,00 | 0,00 | 0,00 | 60.000.000,00 | 57.111.451,51 | 2.888.548,49 |
| listrik pabrik | 40.120.000,00 | 14.074.930,60 | 20.060.000,00 | 20.060.000,00 | 19.094.261,95 | 965.738,05 |
| air dan utilitas | 15.045.000,00 | 4.222.479,18 | 6.018.000,00 | 9.027.000,00 | 8.592.417,88 | 434.582,12 |
| pemeliharaan mesin | 25.075.000,00 | 7.037.465,30 | 7.522.500,00 | 17.552.500,00 | 16.707.479,21 | 845.020,79 |
| pemeliharaan bangunan | 8.024.000,00 | 0,00 | 0,00 | 8.024.000,00 | 7.637.704,78 | 386.295,22 |
| rumah tangga pabrik | 8.024.000,00 | 0,00 | 0,00 | 8.024.000,00 | 7.637.704,78 | 386.295,22 |
| mutu dan sanitasi | 20.060.000,00 | 0,00 | 0,00 | 20.060.000,00 | 19.094.261,95 | 965.738,05 |
| asuransi pabrik | 6.018.000,00 | 0,00 | 0,00 | 6.018.000,00 | 5.728.278,59 | 289.721,41 |
| **jumlah** | 386.565.068,00 | 25.334.875,08 | | | | **16.992.587,84** |

Bagian gerak = tarif × 701,64 jam mesin × 1.003000000; dibagi ke produk menurut jam mesin. Penyusutan pabrik = aset PABRIK + aset hak guna PABRIK.

**Biaya produk (K-28, K-33..K-35).**
| Produk | Bahan | Upah var | Shift | Sisa upah | Upah langsung | Energi | Overhead | Biaya produksi | WIP akhir | Selesai | Biaya/unit | HPP | Afkir | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cair | 542.056.468,12 | 17.576.625,66 | 0,00 | 95.152.348,29 | 112.728.973,95 | 17.140.092,38 | 106.234.307,77 | 778.159.842,21 | 50.203.860,79 | 767.955.981,43 | 10.957,30 | 679.352.645,45 | 657.438,04 | 402.945.897,93 |
| deterjen | 396.669.123,83 | 14.701.249,43 | 0,00 | 83.791.891,63 | 98.493.141,05 | 8.911.974,87 | 97.905.001,85 | 601.979.241,60 | 19.418.685,21 | 602.560.556,39 | 11.003,40 | 528.163.209,34 | 792.244,81 | 308.805.102,24 |
| sabun | 542.574.007,93 | 10.798.654,32 | 0,00 | 121.496.799,30 | 132.295.453,61 | 9.450.242,17 | 146.803.634,80 | 831.123.338,52 | 53.620.860,55 | 802.502.477,97 | 3.431,45 | 686.289.442,77 | 892.176,28 | 531.320.858,92 |
| maklon | 244.175.575,22 | 6.141.592,01 | 0,00 | 37.947.445,78 | 44.089.037,80 | 7.985.140,38 | 43.964.410,82 | 340.214.164,22 | 21.949.300,92 | 333.264.863,30 | 16.548,64 | 330.972.757,71 | 82.743,19 | 82.209.362,40 |

WIP akhir = biaya produksi × hari BDP ÷ hari kalender; selesai = biaya + WIP awal − WIP akhir; biaya/unit = (saldo jadi awal + selesai) ÷ (stok awal + produksi); HPP = jual × biaya/unit; afkir = dihapus × biaya/unit.

**Pendapatan (K-10..K-16).**
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| cair | ritel modern | 641.700.000,00 | 64.170.000,00 | 1.925.100,00 | 5.775.300,00 | 569.829.600,00 |
| cair | distributor dan grosir | 520.800.000,00 | 26.040.000,00 | 0,00 | 2.473.800,00 | 492.286.200,00 |
| cair | daring | 223.200.000,00 | 17.856.000,00 | 0,00 | 4.106.880,00 | 201.237.120,00 |
| deterjen | ritel modern | 307.200.000,00 | 30.720.000,00 | 0,00 | 2.764.800,00 | 273.715.200,00 |
| deterjen | distributor dan grosir | 382.800.000,00 | 19.140.000,00 | 0,00 | 1.454.640,00 | 362.205.360,00 |
| deterjen | daring | 39.600.000,00 | 3.168.000,00 | 0,00 | 0,00 | 36.432.000,00 |
| sabun | ritel modern | 343.000.000,00 | 34.300.000,00 | 0,00 | 2.469.600,00 | 306.230.400,00 |
| sabun | distributor dan grosir | 540.000.000,00 | 27.000.000,00 | 0,00 | 1.539.000,00 | 511.461.000,00 |
| sabun | daring | 51.000.000,00 | 4.080.000,00 | 0,00 | 469.200,00 | 46.450.800,00 |
| maklon | pemilik merek maklon | 400.000.000,00 | 0,00 | 0,00 | 1.200.000,00 | 398.800.000,00 |

Afal: deterjen 1.057,78 × 30% × 3.000 = 952.003,23; sabun 5.979,16 × 50% × 800 = 2.391.665,23.

**Laba rugi (K-37, K-44, K-45, K-100).**
- Pendapatan bersih = Σ neto 3.198.647.680,00 + afal 3.343.668,45 = **3.201.991.348,45**
- Beban pokok = HPP 2.224.778.055,28 + afkir 2.424.602,32 + menganggur 16.992.587,84 = **2.244.195.245,44**
- Laba kotor = **957.796.103,01**
- Beban penjualan = kirim 78.485.000,00 + komisi 14.205.996,00 + promosi 90.000.000 × 1.003000000 = 90.270.000,00 + listing 15.000.000,00 + SDM JUAL 121.927.590,00 + penyusutan JUAL 3.333.333,33 + beban kerugian piutang 412.103,71 = **323.634.023,04**
- Beban umum = beban tunai 35.105.000,00 + SDM UMUM 148.679.610,00 + penyusutan UMUM 1.666.666,67 + imbalan 8.000.000,00 + amortisasi prepaid 4.000.000,00 = **197.451.276,67**
- Lain-lain = laba pelepasan 0,00 + input 0,00 = **0,00**
- Laba usaha = **436.710.803,31**; penyusutan total = aset tetap 65.000.000,00 + hak guna 0,00 = **65.000.000,00**; EBITDA = **501.710.803,31**
- Beban keuangan = bunga KI 2.000.000.000,00 × 11% ÷ 12 = 18.333.333,33 + bunga RK 0,00 + bunga sewa 0,00 − pendapatan bunga 500.000,00 = **17.833.333,33**
- Laba sebelum pajak = **418.877.469,97**; PKP kumulatif = 418.877.469,97 + koreksi 4.000.000,00 = 422.877.469,97; PPh tahun berjalan = 22% × PKP = **93.033.043,39**; beban pajak kini bulan ini = **93.033.043,39**
- Laba bersih = laba komprehensif = **325.844.426,58**

**Pajak dan modal kerja (K-80..K-96).**
- PPN keluaran = (Σ neto 3.198.647.680,00 + afal 3.343.668,45) × 11% = 352.219.048,33
- Dasar non-bahan = beban umum tunai 35.105.000,00 + overhead tunai pool 4–10 147.700.875,08 + energi 43.487.449,80 + kirim 78.485.000,00 + promosi 90.270.000,00 + listing 15.000.000,00 = **410.048.324,89**
- PPN masukan = (beli bahan 1.955.273.155,81 + dasar non-bahan + capex 0,00) × 11% × 90% = 234.166.826,59
- Saldo PPN = 120.000.000,00 + 352.219.048,33 − 234.166.826,59 − setor 120.000.000,00 = **118.052.221,74**
- Utang PPh = 0,00 + 93.033.043,39 − PPh 25 40.000.000,00 = **53.033.043,39**
- Piutang = neto kanal × 1,11 × DSO ÷ hari kalender: ritel modern 1.852.621.652,90 (cadangan 18.526.216,53); distributor dan grosir 1.467.297.427,35 (cadangan 14.672.974,27); pemilik merek maklon 642.582.580,65 (cadangan 3.212.912,90); daring 71.213.283,17 (cadangan 0,00)
- Utang bahan = 1.955.273.155,81 × 1,099 × 30 ÷ 31 = 2.079.527.611,20; utang lain = 410.048.324,89 × 1,099 × 20 ÷ 31 = 290.737.489,71; akrual = (35.105.000,00 + 147.700.875,08 + 43.487.449,80) × 5 ÷ 31 = 36.498.923,37
- Persediaan = bahan 1.651.522.980,71 + BDP 145.192.707,47 + jadi 1.325.281.221,48; prepaid 44.000.000,00; liabilitas imbalan 308.000.000,00
- Aset modal kerja = **7.163.299.750,04**; liabilitas modal kerja (termasuk saldo PPN dan utang PPh bertanda) = **3.559.431.277,70**

**Arus kas dan neraca (K-102, K-103).**
- Operasi = laba 325.844.426,58 + penyusutan 65.000.000,00 − laba pelepasan 0,00 − kenaikan aset MK (7.163.299.750,04 − 6.523.925.000,00) + kenaikan liabilitas MK (3.559.431.277,70 − 3.329.500.000,00) = **-18.599.045,76**
- Investasi = hasil pelepasan 0,00 − capex 0,00 = **0,00**
- Pendanaan sebelum rekening koran = cair 0,00 − angsuran 40.000.000,00 − pokok sewa 0,00 − dividen 0,00 = **-40.000.000,00**
- Kas sebelum rekening koran = 1.500.000.000,00 + -18.599.045,76 + 0,00 + -40.000.000,00 = 1.441.400.954,24 (minimum 600.000.000) → tarik (lunasi) 0,00
- Pendanaan = **-40.000.000,00**; arus kas bersih = **-58.599.045,76**; kas akhir = **1.441.400.954,24** (cek metode langsung: 1.441.400.954,24)
- Aset tetap: harga 7.180.000.000,00 − akumulasi 4.095.000.000,00 + AdP 0,00; aset hak guna 0,00; liabilitas sewa 0,00; pinjaman KI 1.960.000.000,00, RK 0,00
- Jumlah aset **11.689.700.704,28** = liabilitas **5.519.431.277,70** + ekuitas (modal 4.000.000.000 + saldo laba 2.170.269.426,58) **6.170.269.426,58**

### Februari 2027 (2027-02; hari kalender 28, hari kerja 24)

**Rencana barang jadi dan alur unit (K-23, K-21a).**
| Produk | Jual | Target akhir = jual bln berikut × hari ÷ hari kal | Dihapus = awal × % | Produksi | Stok akhir | Input produksi | Reject total |
|---|---|---|---|---|---|---|---|
| cair | 76.000 | 80.000 × 15 ÷ 28 = 42.857,14 | 36.774,19 × 0,2% = 73,55 | 82.156,50 | 42.857,14 | 83.738,08 | 1.581,58 |
| deterjen | 58.000 | 60.000 × 15 ÷ 28 = 32.142,86 | 28.064,52 × 0,3% = 84,19 | 62.162,53 | 32.142,86 | 63.423,73 | 1.261,20 |
| sabun | 240.000 | 250.000 × 20 ÷ 28 = 178.571,43 | 154.838,71 × 0,2% = 309,68 | 264.042,40 | 178.571,43 | 271.056,00 | 7.013,60 |
| maklon | 22.000 | 26.000 × 7 ÷ 28 = 6.500,00 | 4.967,74 × 0,1% = 4,97 | 23.537,23 | 6.500,00 | 24.014,38 | 477,15 |

Unit masuk stasiun = produksi ÷ hasil kali (1 − reject) stasiun yang dilewati dari stasiun itu ke hilir:
| Produk | mixing | filling | plodding | labeling | uji |
|---|---|---|---|---|---|
| cair | 83.738,08 | 83.319,39 | 0,00 | 82.486,20 | 82.238,74 |
| deterjen | 63.423,73 | 63.233,46 | 0,00 | 62.474,66 | 62.224,76 |
| sabun | 0,00 | 0,00 | 271.056,00 | 265.634,88 | 264.306,70 |
| maklon | 24.014,38 | 23.894,30 | 0,00 | 23.655,36 | 23.584,39 |

**Kapasitas (K-20, K-22, K-22a).**
| Stasiun | Jam kotor = HK × shift × jam × lini | Henti = lain + setup ÷ kotor | Tersedia | Jam mesin | Utilisasi | Jam 1 shift | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|---|
| mixing | 672,00 | 0,094643 | 608,40 | 162,37 | 0,266885 | 304,20 | 0 | 0,00 |
| filling | 336,00 | 0,167143 | 279,84 | 294,92 | 1,053887 | 139,92 | 1 | 63.900.000,00 |
| plodding | 336,00 | 0,117619 | 296,48 | 271,06 | 0,914247 | 148,24 | 0 | 0,00 |
| labeling | 384,00 | 0,056042 | 362,48 | 96,38 | 0,265878 | 362,48 | 0 | 0,00 |
| uji | 192,00 | 0,020000 | 188,16 | 6,00 | 0,031909 | 188,16 | 0 | 0,00 |

Filling kurang 15,08 jam; 15,08 ÷ 139,92 = 0,107775, dibulatkan ke atas = 1, dibatasi cadangan 1 → 1 shift × 60.000.000 × 1.065 = 63.900.000,00.
Utilisasi penentu = 1,053887; faktor serap = min(1; 1,053887 ÷ 0,85) = 1,000000. Jam mesin semua produk = 830,73; jam orang semua produk = 5.512,06.

**Bahan (K-25..K-27).**
| Bahan | Pakai | Pakai bln berikut | Target = berikut × hari ÷ hari kal | Stok awal | Beli | Harga | Beli Rp | Rata-rata | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| bahan baku bulk | 88.475,86 | 84.643,76 | 60.459,83 | 57.081,20 | 91.854,49 | 11.228,69 | 1.031.405.195,42 | 11.241,16 | 994.571.420,60 | 679.638.640,52 |
| noodle sabun | 23.770,53 | 20.982,77 | 18.734,61 | 19.169,78 | 23.335,36 | 21.843,69 | 509.730.326,11 | 21.609,93 | 513.679.301,40 | 404.853.597,72 |
| pewangi dan aktif | 861,31 | 793,20 | 1.274,79 | 1.250,29 | 885,81 | 242.242,24 | 214.579.885,74 | 242.170,54 | 208.584.671,21 | 308.715.901,96 |
| kemasan primer | 198.124,69 | 186.880,06 | 200.228,64 | 191.733,57 | 206.619,75 | 1.005,00 | 207.652.853,30 | 1.005,00 | 199.115.311,40 | 201.229.778,74 |
| label | 379.834,64 | 343.467,10 | 368.000,46 | 367.581,91 | 380.253,19 | 152,00 | 57.798.484,90 | 151,79 | 57.653.700,55 | 55.857.433,33 |
| karton | 12.460,45 | 11.704,52 | 8.360,37 | 8.039,00 | 12.781,82 | 6.072,14 | 77.613.059,17 | 6.070,99 | 75.647.303,24 | 50.755.724,68 |

Pakai MASUK = input produksi × resep × (1 − rework) × (1 + selisih); pakai BAGUS = produksi × resep × (1 + selisih).

**SDM (K-51..K-58).**
| Kelompok | Dasar upah | Gaji | Upah harian+borongan (termasuk shift) | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.005.500,00 | 270.297.000,00 | 122.311.351,58 | 20.856.250,00 | 20.856.250,00 | 26.378.985,00 | 460.699.836,58 | 70.108.634,21 | 9.421.066,07 | 217.912.500,00 |
| TIDAK_LANGSUNG | 4.686.000,00 | 78.724.800,00 | 0,00 | 6.248.000,00 | 6.248.000,00 | 7.902.470,40 | 99.123.270,40 | 14.058.000,00 | 2.822.310,86 | 65.296.000,00 |
| STAF_PABRIK | 10.330.500,00 | 82.644.000,00 | 0,00 | 6.887.000,00 | 6.887.000,00 | 8.657.797,60 | 105.075.797,60 | 14.757.857,14 | 3.092.070,57 | 71.974.000,00 |
| JUAL | 7.987.500,00 | 95.850.000,00 | 0,00 | 7.987.500,00 | 7.987.500,00 | 10.102.590,00 | 121.927.590,00 | 17.116.071,43 | 3.608.067,86 | 83.475.000,00 |
| UMUM | 11.715.000,00 | 117.150.000,00 | 0,00 | 9.762.500,00 | 9.762.500,00 | 12.004.610,00 | 148.679.610,00 | 20.919.642,86 | 4.287.360,71 | 102.025.000,00 |

Upah harian dan borongan engine (tanpa shift) = 58.411.351,58: jam orang filling × 24.000 × 1.065 + unit keluar labeling × 45 × 1.065. Biaya shift = 63.900.000,00. Sisa upah langsung (gaji bulanan, THR, bonus, BPJS LANGSUNG) = 460.699.836,58 − 58.411.351,58 − 63.900.000,00 = 338.388.485,00, dibagi menurut jam orang.

**Pool overhead (K-29..K-32).**
| Pool | Nilai (dasar) | Bagian gerak | Variabel | Tetap | Tetap terserap | Menganggur |
|---|---|---|---|---|---|---|
| SDM tidak langsung | 99.123.270,40 | 0,00 | 0,00 | 99.123.270,40 | 99.123.270,40 | 0,00 |
| staf pabrik | 105.075.797,60 | 0,00 | 0,00 | 105.075.797,60 | 105.075.797,60 | 0,00 |
| penyusutan pabrik | 70.727.910,57 | 0,00 | 0,00 | 70.727.910,57 | 70.727.910,57 | 0,00 |
| listrik pabrik | 40.240.360,00 | 16.714.402,44 | 20.120.180,00 | 20.120.180,00 | 20.120.180,00 | 0,00 |
| air dan utilitas | 15.090.135,00 | 5.014.320,73 | 6.036.054,00 | 9.054.081,00 | 9.054.081,00 | 0,00 |
| pemeliharaan mesin | 25.150.225,00 | 8.357.201,22 | 7.545.067,50 | 17.605.157,50 | 17.605.157,50 | 0,00 |
| pemeliharaan bangunan | 8.048.072,00 | 0,00 | 0,00 | 8.048.072,00 | 8.048.072,00 | 0,00 |
| rumah tangga pabrik | 8.048.072,00 | 0,00 | 0,00 | 8.048.072,00 | 8.048.072,00 | 0,00 |
| mutu dan sanitasi | 20.120.180,00 | 0,00 | 0,00 | 20.120.180,00 | 20.120.180,00 | 0,00 |
| asuransi pabrik | 6.036.054,00 | 0,00 | 0,00 | 6.036.054,00 | 6.036.054,00 | 0,00 |
| **jumlah** | 397.660.076,57 | 30.085.924,40 | | | | **0,00** |

Bagian gerak = tarif × 830,73 jam mesin × 1.006009000; dibagi ke produk menurut jam mesin. Penyusutan pabrik = aset PABRIK + aset hak guna PABRIK.

**Biaya produk (K-28, K-33..K-35).**
| Produk | Bahan | Upah var | Shift | Sisa upah | Upah langsung | Energi | Overhead | Biaya produksi | WIP akhir | Selesai | Biaya/unit | HPP | Afkir | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cair | 646.302.156,86 | 20.978.440,09 | 28.884.370,20 | 95.905.272,47 | 145.768.082,76 | 20.518.791,56 | 115.867.485,58 | 928.456.516,77 | 66.318.322,63 | 912.342.054,93 | 11.059,28 | 840.505.368,05 | 813.392,29 | 473.969.192,51 |
| deterjen | 472.303.329,25 | 17.528.346,61 | 24.661.318,46 | 84.367.267,90 | 126.556.932,97 | 10.657.653,41 | 106.905.966,68 | 716.423.882,31 | 25.586.567,23 | 710.256.000,30 | 11.294,41 | 655.075.650,75 | 950.916,27 | 363.034.535,52 |
| sabun | 643.286.991,27 | 12.666.898,74 | 0,00 | 120.351.298,76 | 133.018.197,50 | 11.118.457,26 | 157.510.098,37 | 944.933.744,41 | 67.495.267,46 | 931.059.337,50 | 3.491,16 | 837.877.961,36 | 1.081.132,85 | 623.421.102,20 |
| maklon | 287.359.231,02 | 7.237.666,14 | 10.354.311,33 | 37.764.645,87 | 55.356.623,34 | 9.438.458,52 | 47.462.450,33 | 399.616.763,21 | 28.544.054,52 | 393.022.009,62 | 16.671,88 | 366.781.337,17 | 82.821,59 | 108.367.213,25 |

WIP akhir = biaya produksi × hari BDP ÷ hari kalender; selesai = biaya + WIP awal − WIP akhir; biaya/unit = (saldo jadi awal + selesai) ÷ (stok awal + produksi); HPP = jual × biaya/unit; afkir = dihapus × biaya/unit.

**Pendapatan (K-10..K-16).**
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| cair | ritel modern | 786.600.000,00 | 78.660.000,00 | 2.359.800,00 | 7.079.400,00 | 698.500.800,00 |
| cair | distributor dan grosir | 638.400.000,00 | 31.920.000,00 | 0,00 | 3.032.400,00 | 603.447.600,00 |
| cair | daring | 273.600.000,00 | 21.888.000,00 | 0,00 | 5.034.240,00 | 246.677.760,00 |
| deterjen | ritel modern | 371.200.000,00 | 37.120.000,00 | 0,00 | 3.340.800,00 | 330.739.200,00 |
| deterjen | distributor dan grosir | 462.550.000,00 | 23.127.500,00 | 0,00 | 1.757.690,00 | 437.664.810,00 |
| deterjen | daring | 47.850.000,00 | 3.828.000,00 | 0,00 | 0,00 | 44.022.000,00 |
| sabun | ritel modern | 411.600.000,00 | 41.160.000,00 | 0,00 | 2.963.520,00 | 367.476.480,00 |
| sabun | distributor dan grosir | 648.000.000,00 | 32.400.000,00 | 0,00 | 1.846.800,00 | 613.753.200,00 |
| sabun | daring | 61.200.000,00 | 4.896.000,00 | 0,00 | 563.040,00 | 55.740.960,00 |
| maklon | pemilik merek maklon | 440.000.000,00 | 0,00 | 0,00 | 1.320.000,00 | 438.680.000,00 |

Afal: deterjen 1.261,20 × 30% × 3.000 = 1.135.076,49; sabun 7.013,60 × 50% × 800 = 2.805.440,41.

**Laba rugi (K-37, K-44, K-45, K-100).**
- Pendapatan bersih = Σ neto 3.836.702.810,00 + afal 3.940.516,90 = **3.840.643.326,90**
- Beban pokok = HPP 2.700.240.317,34 + afkir 2.928.263,00 + menganggur 0,00 = **2.703.168.580,34**
- Laba kotor = **1.137.474.746,56**
- Beban penjualan = kirim 94.365.000,00 + komisi 17.322.036,00 + promosi 90.000.000 × 1.006009000 = 90.540.810,00 + listing 15.000.000,00 + SDM JUAL 121.927.590,00 + penyusutan JUAL 3.333.333,33 + beban kerugian piutang 12.098.269,86 = **354.587.039,20**
- Beban umum = beban tunai 35.210.315,00 + SDM UMUM 148.679.610,00 + penyusutan UMUM 1.666.666,67 + imbalan 8.000.000,00 + amortisasi prepaid 4.000.000,00 = **197.556.591,67**
- Lain-lain = laba pelepasan 0,00 + input 2.000.000,00 = **2.000.000,00**
- Laba usaha = **587.331.115,70**; penyusutan total = aset tetap 65.000.000,00 + hak guna 10.727.910,57 = **75.727.910,57**; EBITDA = **663.059.026,26**
- Beban keuangan = bunga KI 1.960.000.000,00 × 11% ÷ 12 = 17.966.666,67 + bunga RK 0,00 + bunga sewa 0,00 − pendapatan bunga 500.000,00 = **17.466.666,67**
- Laba sebelum pajak = **569.864.449,03**; PKP kumulatif = 988.741.919,01 + koreksi 8.000.000,00 = 996.741.919,01; PPh tahun berjalan = 22% × PKP = **219.283.222,18**; beban pajak kini bulan ini = **126.250.178,79**
- Laba bersih = laba komprehensif = **443.614.270,25**

**Pajak dan modal kerja (K-80..K-96).**
- PPN keluaran = (Σ neto 3.836.702.810,00 + afal 3.940.516,90) × 11% = 422.470.765,96
- Dasar non-bahan = beban umum tunai 35.210.315,00 + overhead tunai pool 4–10 152.819.022,40 + energi 51.733.360,76 + kirim 94.365.000,00 + promosi 90.540.810,00 + listing 15.000.000,00 = **439.668.508,15**
- PPN masukan = (beli bahan 2.098.779.804,64 + dasar non-bahan + capex 350.000.000,00) × 11% × 90% = 285.956.382,97
- Saldo PPN = 118.052.221,74 + 422.470.765,96 − 285.956.382,97 − setor 118.052.221,74 = **136.514.382,99**
- Utang PPh = 53.033.043,39 + 126.250.178,79 − PPh 25 40.000.000,00 = **139.283.222,18**
- Piutang = neto kanal × 1,11 × DSO ÷ hari kalender: ritel modern 2.491.642.434,86 (cadangan 24.916.424,35); distributor dan grosir 1.968.108.029,04 (cadangan 19.681.080,29); pemilik merek maklon 782.573.785,71 (cadangan 3.912.868,93); daring 96.137.299,80 (cadangan 0,00)
- Utang bahan = 2.098.779.804,64 × 1,099 × 30 ÷ 28 = 2.471.313.219,97; utang lain = 439.668.508,15 × 1,099 × 20 ÷ 28 = 345.139.778,90; akrual = (35.210.315,00 + 152.819.022,40 + 51.733.360,76) × 5 ÷ 28 = 42.814.767,53
- Persediaan = bahan 1.701.051.076,95 + BDP 187.944.211,82 + jadi 1.568.792.043,48; prepaid 40.000.000,00; liabilitas imbalan 306.000.000,00
- Aset modal kerja = **8.787.738.508,10**; liabilitas modal kerja (termasuk saldo PPN dan utang PPh bertanda) = **4.245.421.453,28**

**Arus kas dan neraca (K-102, K-103).**
- Operasi = laba 443.614.270,25 + penyusutan 75.727.910,57 − laba pelepasan 0,00 − kenaikan aset MK (8.787.738.508,10 − 7.163.299.750,04) + kenaikan liabilitas MK (4.245.421.453,28 − 3.559.431.277,70) = **-419.106.401,68**
- Investasi = hasil pelepasan 0,00 − capex 350.000.000,00 = **-350.000.000,00**
- Pendanaan sebelum rekening koran = cair 250.000.000,00 − angsuran 40.000.000,00 − pokok sewa 12.000.000,00 − dividen 0,00 = **198.000.000,00**
- Kas sebelum rekening koran = 1.441.400.954,24 + -419.106.401,68 + -350.000.000,00 + 198.000.000,00 = 870.294.552,56 (minimum 600.000.000) → tarik (lunasi) 0,00
- Pendanaan = **198.000.000,00**; arus kas bersih = **-571.106.401,68**; kas akhir = **870.294.552,56** (cek metode langsung: 870.294.552,56)
- Aset tetap: harga 7.180.000.000,00 − akumulasi 4.160.000.000,00 + AdP 350.000.000,00; aset hak guna 246.741.943,00; liabilitas sewa 245.469.853,56; pinjaman KI 2.170.000.000,00, RK 0,00
- Jumlah aset **13.274.775.003,66** = liabilitas **6.660.891.306,84** + ekuitas (modal 4.000.000.000 + saldo laba 2.613.883.696,82) **6.613.883.696,82**

### Maret 2027 (2027-03; hari kalender 31, hari kerja 24)

**Rencana barang jadi dan alur unit (K-23, K-21a).**
| Produk | Jual | Target akhir = jual bln berikut × hari ÷ hari kal | Dihapus = awal × % | Produksi | Stok akhir | Input produksi | Reject total |
|---|---|---|---|---|---|---|---|
| cair | 80.000 | 80.000 × 15 ÷ 31 = 38.709,68 | 42.857,14 × 0,2% = 85,71 | 75.938,25 | 38.709,68 | 77.400,12 | 1.461,88 |
| deterjen | 60.000 | 60.000 × 15 ÷ 31 = 29.032,26 | 32.142,86 × 0,3% = 96,43 | 56.985,83 | 29.032,26 | 58.142,00 | 1.156,17 |
| sabun | 250.000 | 250.000 × 20 ÷ 31 = 161.290,32 | 178.571,43 × 0,2% = 357,14 | 233.076,04 | 161.290,32 | 239.267,10 | 6.191,06 |
| maklon | 26.000 | 26.000 × 7 ÷ 31 = 5.870,97 | 6.500 × 0,1% = 6,50 | 25.377,47 | 5.870,97 | 25.891,92 | 514,46 |

Unit masuk stasiun = produksi ÷ hasil kali (1 − reject) stasiun yang dilewati dari stasiun itu ke hilir:
| Produk | mixing | filling | plodding | labeling | uji |
|---|---|---|---|---|---|
| cair | 77.400,12 | 77.013,12 | 0,00 | 76.242,99 | 76.014,26 |
| deterjen | 58.142,00 | 57.967,57 | 0,00 | 57.271,96 | 57.042,87 |
| sabun | 0,00 | 0,00 | 239.267,10 | 234.481,75 | 233.309,35 |
| maklon | 25.891,92 | 25.762,46 | 0,00 | 25.504,84 | 25.428,32 |

**Kapasitas (K-20, K-22, K-22a).**
| Stasiun | Jam kotor = HK × shift × jam × lini | Henti = lain + setup ÷ kotor | Tersedia | Jam mesin | Utilisasi | Jam 1 shift | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|---|
| mixing | 672,00 | 0,094643 | 608,40 | 155,05 | 0,254846 | 304,20 | 0 | 0,00 |
| filling | 336,00 | 0,167143 | 279,84 | 279,09 | 0,997311 | 139,92 | 0 | 0,00 |
| plodding | 336,00 | 0,117619 | 296,48 | 239,27 | 0,807026 | 148,24 | 0 | 0,00 |
| labeling | 384,00 | 0,056042 | 362,48 | 89,61 | 0,247204 | 362,48 | 0 | 0,00 |
| uji | 192,00 | 0,020000 | 188,16 | 5,50 | 0,029245 | 188,16 | 0 | 0,00 |

Utilisasi penentu = 0,997311; faktor serap = min(1; 0,997311 ÷ 0,85) = 1,000000. Jam mesin semua produk = 768,51; jam orang semua produk = 5.097,56.

**Bahan (K-25..K-27).**
| Bahan | Pakai | Pakai bln berikut | Target = berikut × hari ÷ hari kal | Stok awal | Beli | Harga | Beli Rp | Rata-rata | Pakai Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| bahan baku bulk | 84.643,76 | 84.643,76 | 54.608,88 | 60.459,83 | 78.792,81 | 11.827,48 | 931.920.522,54 | 11.572,92 | 979.575.177,54 | 631.983.985,51 |
| noodle sabun | 20.982,77 | 20.982,77 | 16.921,59 | 18.734,61 | 19.169,74 | 21.843,69 | 418.737.812,00 | 21.728,15 | 455.916.673,24 | 367.674.736,48 |
| pewangi dan aktif | 793,20 | 793,20 | 1.151,42 | 1.274,79 | 669,83 | 242.242,24 | 162.262.189,49 | 242.195,24 | 192.109.484,67 | 278.868.606,78 |
| kemasan primer | 186.880,06 | 186.880,06 | 180.851,67 | 200.228,64 | 167.503,10 | 1.005,00 | 168.340.610,60 | 1.005,00 | 187.814.460,16 | 181.755.929,19 |
| label | 343.467,10 | 343.467,10 | 332.387,51 | 368.000,46 | 307.854,15 | 152,00 | 46.793.830,49 | 151,88 | 52.167.035,71 | 50.484.228,11 |
| karton | 11.704,52 | 11.704,52 | 7.551,30 | 8.360,37 | 10.895,45 | 6.072,14 | 66.158.737,43 | 6.071,64 | 71.065.653,44 | 45.848.808,67 |

Pakai MASUK = input produksi × resep × (1 − rework) × (1 + selisih); pakai BAGUS = produksi × resep × (1 + selisih).

**SDM (K-51..K-58).**
| Kelompok | Dasar upah | Gaji | Upah harian+borongan (termasuk shift) | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.005.500,00 | 270.297.000,00 | 54.444.155,27 | 20.856.250,00 | 20.856.250,00 | 26.378.985,00 | 392.832.640,27 | 52.377.605,69 | 8.509.350,00 | 0,00 |
| TIDAK_LANGSUNG | 4.686.000,00 | 78.724.800,00 | 0,00 | 6.248.000,00 | 6.248.000,00 | 7.902.470,40 | 99.123.270,40 | 12.697.548,39 | 2.549.184,00 | 0,00 |
| STAF_PABRIK | 10.330.500,00 | 82.644.000,00 | 0,00 | 6.887.000,00 | 6.887.000,00 | 8.657.797,60 | 105.075.797,60 | 13.329.677,42 | 2.792.837,94 | 0,00 |
| JUAL | 7.987.500,00 | 95.850.000,00 | 0,00 | 7.987.500,00 | 7.987.500,00 | 10.102.590,00 | 121.927.590,00 | 15.459.677,42 | 3.258.900,00 | 0,00 |
| UMUM | 11.715.000,00 | 117.150.000,00 | 0,00 | 9.762.500,00 | 9.762.500,00 | 12.004.610,00 | 148.679.610,00 | 18.895.161,29 | 3.872.454,84 | 0,00 |

Upah harian dan borongan engine (tanpa shift) = 54.444.155,27: jam orang filling × 24.000 × 1.065 + unit keluar labeling × 45 × 1.065. Biaya shift = 0,00. Sisa upah langsung (gaji bulanan, THR, bonus, BPJS LANGSUNG) = 392.832.640,27 − 54.444.155,27 − 0,00 = 338.388.485,00, dibagi menurut jam orang.

**Pool overhead (K-29..K-32).**
| Pool | Nilai (dasar) | Bagian gerak | Variabel | Tetap | Tetap terserap | Menganggur |
|---|---|---|---|---|---|---|
| SDM tidak langsung | 99.123.270,40 | 0,00 | 0,00 | 99.123.270,40 | 99.123.270,40 | 0,00 |
| staf pabrik | 105.075.797,60 | 0,00 | 0,00 | 105.075.797,60 | 105.075.797,60 | 0,00 |
| penyusutan pabrik | 73.957.077,23 | 0,00 | 0,00 | 73.957.077,23 | 73.957.077,23 | 0,00 |
| listrik pabrik | 40.361.081,08 | 15.508.995,31 | 20.180.540,54 | 20.180.540,54 | 20.180.540,54 | 0,00 |
| air dan utilitas | 15.135.405,40 | 4.652.698,59 | 6.054.162,16 | 9.081.243,24 | 9.081.243,24 | 0,00 |
| pemeliharaan mesin | 25.225.675,68 | 7.754.497,65 | 7.567.702,70 | 17.657.972,97 | 17.657.972,97 | 0,00 |
| pemeliharaan bangunan | 8.072.216,22 | 0,00 | 0,00 | 8.072.216,22 | 8.072.216,22 | 0,00 |
| rumah tangga pabrik | 8.072.216,22 | 0,00 | 0,00 | 8.072.216,22 | 8.072.216,22 | 0,00 |
| mutu dan sanitasi | 20.180.540,54 | 0,00 | 0,00 | 20.180.540,54 | 20.180.540,54 | 0,00 |
| asuransi pabrik | 6.054.162,16 | 0,00 | 0,00 | 6.054.162,16 | 6.054.162,16 | 0,00 |
| **jumlah** | 401.257.442,53 | 27.916.191,55 | | | | **0,00** |

Bagian gerak = tarif × 768,51 jam mesin × 1.009027027; dibagi ke produk menurut jam mesin. Penyusutan pabrik = aset PABRIK + aset hak guna PABRIK.

**Biaya produk (K-28, K-33..K-35).**
| Produk | Bahan | Upah var | Shift | Sisa upah | Upah langsung | Energi | Overhead | Biaya produksi | WIP akhir | Selesai | Biaya/unit | HPP | Afkir | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| cair | 608.203.194,43 | 19.390.627,02 | 0,00 | 95.854.634,87 | 115.245.261,89 | 19.022.665,61 | 116.242.780,98 | 858.713.902,91 | 55.400.896,96 | 869.631.328,57 | 11.310,21 | 904.816.593,84 | 969.446,35 | 437.814.480,89 |
| deterjen | 443.016.518,81 | 16.068.639,70 | 0,00 | 83.630.389,39 | 99.699.029,09 | 9.799.427,10 | 106.397.618,51 | 658.912.593,51 | 21.255.244,95 | 663.243.915,79 | 11.514,57 | 690.874.166,36 | 1.110.333,48 | 334.293.951,46 |
| sabun | 570.355.611,61 | 11.181.350,42 | 0,00 | 114.875.314,53 | 126.056.664,95 | 9.843.950,55 | 151.159.873,63 | 857.416.100,73 | 55.317.167,79 | 869.594.200,40 | 3.626,93 | 906.731.747,40 | 1.295.331,07 | 584.988.224,13 |
| maklon | 317.073.159,91 | 7.803.538,13 | 0,00 | 44.028.146,21 | 51.831.684,34 | 10.206.927,15 | 55.373.360,97 | 434.485.132,37 | 28.031.298,86 | 434.997.888,02 | 17.045,43 | 443.181.144,36 | 110.795,29 | 100.073.161,63 |

WIP akhir = biaya produksi × hari BDP ÷ hari kalender; selesai = biaya + WIP awal − WIP akhir; biaya/unit = (saldo jadi awal + selesai) ÷ (stok awal + produksi); HPP = jual × biaya/unit; afkir = dihapus × biaya/unit.

**Pendapatan (K-10..K-16).**
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| cair | ritel modern | 828.000.000,00 | 82.800.000,00 | 2.484.000,00 | 7.452.000,00 | 735.264.000,00 |
| cair | distributor dan grosir | 672.000.000,00 | 33.600.000,00 | 0,00 | 3.192.000,00 | 635.208.000,00 |
| cair | daring | 288.000.000,00 | 23.040.000,00 | 0,00 | 5.299.200,00 | 259.660.800,00 |
| deterjen | ritel modern | 384.000.000,00 | 38.400.000,00 | 0,00 | 3.456.000,00 | 342.144.000,00 |
| deterjen | distributor dan grosir | 478.500.000,00 | 23.925.000,00 | 0,00 | 1.818.300,00 | 452.756.700,00 |
| deterjen | daring | 49.500.000,00 | 3.960.000,00 | 0,00 | 0,00 | 45.540.000,00 |
| sabun | ritel modern | 428.750.000,00 | 42.875.000,00 | 0,00 | 3.087.000,00 | 382.788.000,00 |
| sabun | distributor dan grosir | 675.000.000,00 | 33.750.000,00 | 0,00 | 1.923.750,00 | 639.326.250,00 |
| sabun | daring | 63.750.000,00 | 5.100.000,00 | 0,00 | 586.500,00 | 58.063.500,00 |
| maklon | pemilik merek maklon | 533.000.000,00 | 0,00 | 0,00 | 1.599.000,00 | 531.401.000,00 |

Afal: deterjen 1.156,17 × 30% × 3.000 = 1.040.550,80; sabun 6.191,06 × 50% × 800 = 2.476.424,02.

**Laba rugi (K-37, K-44, K-45, K-100).**
- Pendapatan bersih = Σ neto 4.082.152.250,00 + afal 3.516.974,83 = **4.085.669.224,83**
- Beban pokok = HPP 2.945.603.651,96 + afkir 3.485.906,19 + menganggur 0,00 = **2.949.089.558,15**
- Laba kotor = **1.136.579.666,68**
- Beban penjualan = kirim 99.075.000,00 + komisi 18.163.215,00 + promosi 90.000.000 × 1.009027027 = 90.812.432,43 + listing 15.000.000,00 + SDM JUAL 121.927.590,00 + penyusutan JUAL 0,00 + beban kerugian piutang -2.146.722,34 = **342.831.515,09**
- Beban umum = beban tunai 35.315.945,95 + SDM UMUM 148.679.610,00 + penyusutan UMUM 1.666.666,67 + imbalan 8.000.000,00 + amortisasi prepaid 4.000.000,00 = **197.662.222,61**
- Lain-lain = laba pelepasan 16.666.666,67 + input 0,00 = **16.666.666,67**
- Laba usaha = **612.752.595,64**; penyusutan total = aset tetap 64.895.833,33 + hak guna 10.727.910,57 = **75.623.743,90**; EBITDA = **688.376.339,54**
- Beban keuangan = bunga KI 2.170.000.000,00 × 11% ÷ 12 = 19.891.666,67 + bunga RK 0,00 + bunga sewa 2.454.698,54 − pendapatan bunga 500.000,00 = **21.846.365,20**
- Laba sebelum pajak = **590.906.230,44**; PKP kumulatif = 1.579.648.149,44 + koreksi 12.000.000,00 = 1.591.648.149,44; PPh tahun berjalan = 22% × PKP = **350.162.592,88**; beban pajak kini bulan ini = **130.879.370,70**
- Laba bersih = laba komprehensif = **460.026.859,74**

**Pajak dan modal kerja (K-80..K-96).**
- PPN keluaran = (Σ neto 4.082.152.250,00 + afal 3.516.974,83) × 11% = 449.423.614,73
- Dasar non-bahan = beban umum tunai 35.315.945,95 + overhead tunai pool 4–10 151.017.488,85 + energi 48.872.970,41 + kirim 99.075.000,00 + promosi 90.812.432,43 + listing 15.000.000,00 = **440.093.837,63**
- PPN masukan = (beli bahan 1.794.213.702,56 + dasar non-bahan + capex 0,00) × 11% × 90% = 221.196.446,48
- Saldo PPN = 136.514.382,99 + 449.423.614,73 − 221.196.446,48 − setor 136.514.382,99 = **228.227.168,25**
- Utang PPh = 139.283.222,18 + 130.879.370,70 − PPh 25 40.000.000,00 = **230.162.592,88**
- Piutang = neto kanal × 1,11 × DSO ÷ hari kalender: ritel modern 2.352.799.683,87 (cadangan 23.527.996,84); distributor dan grosir 1.855.444.794,68 (cadangan 18.554.447,95); pemilik merek maklon 856.241.288,71 (cadangan 4.281.206,44); daring 91.050.439,06 (cadangan 0,00)
- Utang bahan = 1.794.213.702,56 × 1,099 × 30 ÷ 31 = 1.908.233.089,47; utang lain = 440.093.837,63 × 1,099 × 20 ÷ 31 = 312.040.727,45; akrual = (35.315.945,95 + 151.017.488,85 + 48.872.970,41) × 5 ÷ 31 = 37.936.516,97
- Persediaan = bahan 1.556.616.294,74 + BDP 160.004.608,57 + jadi 1.457.169.818,12; prepaid 36.000.000,00; liabilitas imbalan 314.000.000,00
- Aset modal kerja = **8.318.963.276,52**; liabilitas modal kerja (termasuk saldo PPN dan utang PPh bertanda) = **3.319.566.242,00**

**Arus kas dan neraca (K-102, K-103).**
- Operasi = laba 460.026.859,74 + penyusutan 75.623.743,90 − laba pelepasan 16.666.666,67 − kenaikan aset MK (8.318.963.276,52 − 8.787.738.508,10) + kenaikan liabilitas MK (3.319.566.242,00 − 4.245.421.453,28) = **61.903.957,27**
- Investasi = hasil pelepasan 250.000.000,00 − capex 0,00 = **250.000.000,00**
- Pendanaan sebelum rekening koran = cair 0,00 − angsuran 40.000.000,00 − pokok sewa 9.545.301,46 − dividen 400.000.000,00 = **-449.545.301,46**
- Kas sebelum rekening koran = 870.294.552,56 + 61.903.957,27 + 250.000.000,00 + -449.545.301,46 = 732.653.208,37 (minimum 600.000.000) → tarik (lunasi) 0,00
- Pendanaan = **-449.545.301,46**; arus kas bersih = **-137.641.344,19**; kas akhir = **732.653.208,37** (cek metode langsung: 732.653.208,37)
- Aset tetap: harga 7.130.000.000,00 − akumulasi 4.058.229.166,67 + AdP 0,00; aset hak guna 236.014.032,43; liabilitas sewa 235.924.552,10; pinjaman KI 2.130.000.000,00, RK 0,00
- Jumlah aset **12.359.401.350,66** = liabilitas **5.685.490.794,09** + ekuitas (modal 4.000.000.000 + saldo laba 2.673.910.556,56) **6.673.910.556,56**

## 4. Catatan sewa dan aset

- Sewa gudang: nilai kini = 12.000.000 × (1 − 1,01^−24) ÷ 0,01 × 1,01 = 257.469.853,56; penyusutan hak guna 10.727.910,57/bulan mulai Februari (pool penyusutan pabrik). Februari: liabilitas 257.469.853,56 − 12.000.000 = 245.469.853,56; Maret: bunga 2.454.698,54, liabilitas 235.924.552,10.
- Pelepasan kendaraan distribusi (2027-03): harga 400.000.000,00 − akumulasi akhir Februari 166.666.666,67 = nilai buku 233.333.333,33; laba = 250.000.000,00 − nilai buku = 16.666.666,67; tidak disusutkan di bulan pelepasan.
- mesin filling tambahan: capex Februari ke AdP, pindah ke harga perolehan Maret; penyusutan Maret = (350.000.000 − 40.000.000) ÷ 96 = 3.229.166,67.
- Prepaid: amortisasi = saldo awal 12.000.000 ÷ 12 + 36.000.000 ÷ 12 = 4.000.000,00 per bulan.

## 5. Pemeriksaan

107 identitas diperiksa dengan pecahan penuh dan semuanya nol: neraca pembuka dan tiap bulan seimbang, tb_awal berjumlah nol, kas tidak langsung = kas metode langsung, kas akhir = kas awal + arus bersih, pool dasar habis = alokasi + beban menganggur, bagian gerak habis ke produk, upah langsung habis terbagi, mutasi bahan dan barang jadi menutup (saldo = unit × harga rata-rata), unit keluar uji dan rilis = produksi, mutasi PPN, PPh, saldo laba, sewa, prepaid menutup.

## Akun TB pengurang beban (revisi 11)

BIAYA_DISERAP = biaya konversi yang dibebankan ke produk menurut produksi (bagian O): upah langsung + energi proses + overhead per produk, tanpa bahan dan tanpa kapasitas menganggur. Kredit, kumulatif sejak Januari. KAPITALISASI_BIAYA nol (K-17), tidak ditulis sebagai baris.

| Komponen | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| Upah langsung per produk (K-33) | 387.606.606,41 | 460.699.836,58 | 392.832.640,27 |
| Energi proses (K-28) | 43.487.449,80 | 51.733.360,76 | 48.872.970,41 |
| Overhead per produk (K-32, K-29a) | 394.907.355,24 | 427.746.000,96 | 429.173.634,08 |
| Biaya diserap bulan ini | 826.001.411,46 | 940.179.198,29 | 870.879.244,75 |
| **Saldo AKUN:BIAYA_DISERAP** | -826.001.411,46 | -1.766.180.609,75 | -2.637.059.854,51 |

Kontrol TB (kumulatif; semua selisih tepat nol pada pecahan penuh):

- 2027-01: jumlah akun neraca 0,00; jumlah akun laba rugi -308.851.838,74 = − laba bersih 325.844.426,58 + IDLE 16.992.587,84; biaya diserap = SDM pabrik + penyusutan pabrik + OVH + energi − IDLE = 826.001.411,46; HPP + AFKIR 2.227.202.657,60 = bahan dipakai 1.725.475.175,10 + diserap 826.001.411,46 − kenaikan BDP dan barang jadi 324.273.928,95.
- 2027-02: jumlah akun neraca 0,00; jumlah akun laba rugi -752.466.108,98 = − laba bersih 769.458.696,82 + IDLE 16.992.587,84; biaya diserap = SDM pabrik + penyusutan pabrik + OVH + energi − IDLE = 1.766.180.609,75; HPP + AFKIR 4.930.371.237,94 = bahan dipakai 3.774.726.883,50 + diserap 1.766.180.609,75 − kenaikan BDP dan barang jadi 610.536.255,31.
- 2027-03: jumlah akun neraca 0,00; jumlah akun laba rugi -1.212.492.968,73 = − laba bersih 1.229.485.556,56 + IDLE 16.992.587,84; biaya diserap = SDM pabrik + penyusutan pabrik + OVH + energi − IDLE = 2.637.059.854,51; HPP + AFKIR 7.879.460.796,09 = bahan dipakai 5.713.375.368,27 + diserap 2.637.059.854,51 − kenaikan BDP dan barang jadi 470.974.426,68.
