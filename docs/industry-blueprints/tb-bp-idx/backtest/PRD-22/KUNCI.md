# KUNCI PRD-22: skenario rekaan pabrik komponen otomotif (komponen logam, ban baru, ban vulkanisir)

Disusun dari `KEBIJAKAN.md` PRD-22, `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan masukan yang sudah ditetapkan di `masukan/` (tidak diubah). Tidak ada rumus registry, skrip mesin, paket, atau keluaran mesin yang dibaca. Hitungan pendamping: `/home/claude/skenario_prd22/kunci/hitung.py` (pecahan penuh); `tulis.py` menulis `kunci.csv` dan `kunci_rinci.csv`.

Angka ditampilkan 2 desimal (titik ribuan, koma desimal). Presisi penuh dipakai di semua langkah (K-01); hanya angka akhir di `kunci.csv` yang dibulatkan ke rupiah dan `kunci_rinci.csv` ke 6 desimal.

## 1. Cerita bisnis

Pabrik komponen otomotif rekaan dengan enam stasiun berurutan: mixing compound, komponen dan building, curing, stamping dan machining, pelapisan, inspeksi dan kemas. Tiga produk: **komponen logam** (stamping → pelapisan → inspeksi; dijual ke OEM, aftermarket, ekspor), **ban baru** (mixing → building → curing → inspeksi; empat kanal), dan **ban vulkanisir** (rute ban, tanpa reject di mixing; aftermarket dan daring). Harga jual tidak diisi langsung: premi konversi ditambah porsi biaya bahan standar bulan itu (K-10a), sehingga harga ban naik di Februari saat harga karet naik dan komponen logam naik di Maret saat harga baja naik. Jasa subkon (perlakuan panas komponen logam) diperlakukan sebagai bahan. Curing adalah titik sempit: utilisasi naik dari Januari ke Maret, dan pada Maret satu shift cadangan curing dibuka (biaya shift melompat). Upah naik 6% di Januari, inflasi 0,4% per bulan. Press curing baru dibangun Januari–Februari dan siap pakai Februari; gudang barang jadi disewa mulai Februari (PSAK 116); kendaraan distribusi dijual Maret dengan laba; THR dibayar Maret; dividen Rp600 jt di Maret sehingga rekening koran ditarik. Skenario dasar: semua input SKEN_* kosong, tanpa valas.

## 2. Angka masukan dalam bahasa biasa

### Kalender dan indeks (K-05, K-07)
| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 25 | 1.004000000 | 1.0600 |
| 2027-02 | 28 | 5 | 23 | 1.008016000 | 1.0600 |
| 2027-03 | 31 | 5 | 26 | 1.012048064 | 1.0600 |

### Penjualan (K-10..K-16)
| Produk | Kanal | Volume Jan / Feb / Mar (pcs) | Potongan kanal | Klaim | Retur |
|---|---|---|---|---|---|
| komponen logam | OEM | 42.000 / 35.000 / 44.800 | 2% | 0,5% | 0,5% |
| komponen logam | aftermarket dan distributor | 12.000 / 10.000 / 12.800 | 7% | 0% | 1,5% |
| komponen logam | ekspor | 6.000 / 5.000 / 6.400 | 1% | 0% | 0,5% |
| ban baru | OEM | 1.800 / 1.560 / 2.240 | 2% | 0,5% | 0,5% |
| ban baru | aftermarket dan distributor | 1.575 / 1.365 / 1.960 | 7% | 0% | 1,5% |
| ban baru | ekspor | 675 / 585 / 840 | 1% | 0% | 0,5% |
| ban baru | daring | 450 / 390 / 560 | 10% | 0% | 3% |
| ban vulkanisir | aftermarket dan distributor | 1.040 / 920 / 1.520 | 7% | 0% | 1,5% |
| ban vulkanisir | daring | 260 / 230 / 380 | 10% | 0% | 3% |

| Produk | Premi konversi | Porsi diteruskan | Afal terjual | Harga bersih afal | Hari stok jadi | Hari BDP | Rework | Luas m² |
|---|---|---|---|---|---|---|---|---|
| komponen logam | 21.000 | 100% | 80% | 3.000 | 10 | 2 | 5% | 300 |
| ban baru | 260.000 | 90% | 30% | 25.000 | 10 | 1 | 10% | 900 |
| ban vulkanisir | 560.000 | 100% | 20% | 40.000 | 7 | 3 | 5% | 400 |

Kanal: OEM: kena PPN 100%, DSO 60 hari, cadangan 0,5%, kirim Rp150/pcs, komisi 0%, listing Rp0; aftermarket dan distributor: kena PPN 100%, DSO 45 hari, cadangan 2%, kirim Rp1.200/pcs, komisi 1,5%, listing Rp0; ekspor: kena PPN 0%, DSO 45 hari, cadangan 1%, kirim Rp2.500/pcs, komisi 0%, listing Rp0; daring: kena PPN 100%, DSO 7 hari, cadangan 0%, kirim Rp9.000/pcs, komisi 5%, listing Rp5.000.000.
Promosi dasar Rp35.000.000 × indeks inflasi. PPN 11%, porsi PPN masukan dapat dikreditkan 90%.

### Stasiun (K-20..K-22a, K-33)
| Stasiun | Lini | Shift | Jam/shift | Henti lain | Setup jam × kali | Basis upah | Tarif borongan | Shift cadangan | Biaya/shift dasar |
|---|---|---|---|---|---|---|---|---|---|
| mixing compound | 1 | 2 | 8 | 5% | 0.5 × 20 | BULANAN | 0 | 0 | 0 |
| komponen dan building | 4 | 2 | 8 | 5% | 1.0 × 16 | BULANAN | 0 | 0 | 0 |
| curing | 13 | 2 | 8 | 6% | 2.0 × 40 | BULANAN | 0 | 1 | 60.000.000 |
| stamping dan machining | 6 | 2 | 8 | 5% | 1.5 × 30 | JAM | 0 | 0 | 0 |
| pelapisan | 2 | 2 | 8 | 5% | 2.0 × 6 | BULANAN | 0 | 0 | 0 |
| inspeksi dan kemas | 3 | 2 | 8 | 3% | 0.0 × 0 | BORONG | 450 | 0 | 0 |

Tarif jam harian Rp25.000 (dasar Des 2026). Utilisasi normal 85%.

| Produk | Stasiun | Lewat? | Reject | Jam mesin/unit masuk | Jam orang/unit masuk |
|---|---|---|---|---|---|
| komponen logam | mixing compound | tidak | 0% | 0.0 | 0.0 |
| komponen logam | komponen dan building | tidak | 0% | 0.0 | 0.0 |
| komponen logam | curing | tidak | 0% | 0.0 | 0.0 |
| komponen logam | stamping dan machining | ya | 2% | 0.025 | 0.03 |
| komponen logam | pelapisan | ya | 1% | 0.005 | 0.01 |
| komponen logam | inspeksi dan kemas | ya | 0,5% | 0.002 | 0.004 |
| ban baru | mixing compound | ya | 0,5% | 0.03 | 0.06 |
| ban baru | komponen dan building | ya | 1% | 0.12 | 0.2 |
| ban baru | curing | ya | 1,5% | 0.4 | 0.1 |
| ban baru | stamping dan machining | tidak | 0% | 0.0 | 0.0 |
| ban baru | pelapisan | tidak | 0% | 0.0 | 0.0 |
| ban baru | inspeksi dan kemas | ya | 1% | 0.02 | 0.03 |
| ban vulkanisir | mixing compound | ya | 0% | 0.04 | 0.08 |
| ban vulkanisir | komponen dan building | ya | 2% | 0.25 | 0.5 |
| ban vulkanisir | curing | ya | 2% | 1.5 | 0.3 |
| ban vulkanisir | stamping dan machining | tidak | 0% | 0.0 | 0.0 |
| ban vulkanisir | pelapisan | tidak | 0% | 0.0 | 0.0 |
| ban vulkanisir | inspeksi dan kemas | ya | 1,5% | 0.03 | 0.05 |

### Bahan (K-24..K-27)
| Bahan | Kelompok | Basis pakai | Harga PO Jan/Feb/Mar | Potongan lot | Angkut | Susut terima | Hari stok | Selisih pakai | Stok awal | Nilai awal |
|---|---|---|---|---|---|---|---|---|---|---|
| baja coil | BOM | MASUK | 14.000 / 14.000 / 14.500 | 0,5% | 150 | 0,3% | 20 | 2% | 38.000 | 539.600.000 |
| karet dan polimer | BOM | MASUK | 32.000 / 34.000 / 33.000 | 1% | 400 | 0,2% | 25 | 1,5% | 34.000 | 1.111.800.000 |
| bahan kimia karet | BOM | MASUK | 40.000 / 40.000 / 40.000 | 0% | 500 | 0,5% | 30 | 2% | 8.300 | 337.810.000 |
| kain ban dan bead | BOM | MASUK | 55.000 / 55.000 / 55.000 | 0,5% | 600 | 0% | 30 | 1% | 8.000 | 444.800.000 |
| cat dan pelapis | LAIN | PROSES | 85.000 / 85.000 / 85.000 | 0% | 1.000 | 1% | 30 | 3% | 900 | 78.120.000 |
| jasa subkon | LAIN | BAGUS | 2.500 / 2.500 / 2.500 | 1% | 100 | 0% | 0 | 0% | 0 | 0 |
| kemasan | LAIN | BAGUS | 5.000 / 5.000 / 5.000 | 0% | 50 | 0,5% | 20 | 1% | 6.000 | 30.300.000 |

Resep per pcs: komponen logam: baja coil 0.9, cat dan pelapis 0.015, jasa subkon 1.0, kemasan 0.04; ban baru: karet dan polimer 5.5, bahan kimia karet 1.2, kain ban dan bead 1.6, kemasan 1.0; ban vulkanisir: karet dan polimer 9.0, bahan kimia karet 1.5, kemasan 1.0.

Energi per unit keluar: komponen logam @ stamping dan machining listrik 0.6; komponen logam @ pelapisan listrik 0.3; komponen logam @ pelapisan gas 0.05; komponen logam @ inspeksi dan kemas listrik 0.02; ban baru @ mixing compound listrik 6.0; ban baru @ komponen dan building listrik 1.5; ban baru @ curing listrik 2.0; ban baru @ curing uap 0.05; ban baru @ inspeksi dan kemas listrik 0.2; ban vulkanisir @ mixing compound listrik 8.0; ban vulkanisir @ komponen dan building listrik 3.0; ban vulkanisir @ curing listrik 6.0; ban vulkanisir @ curing uap 0.15; ban vulkanisir @ inspeksi dan kemas listrik 0.3. Harga energi dasar: listrik Rp1.450, uap Rp350.000, gas Rp7.000 (× indeks inflasi).

### Overhead pabrik (K-29..K-32)
Pool dasar per bulan (× indeks inflasi): listrik pabrik Rp60.000.000, air dan utilitas Rp15.000.000, pemeliharaan mesin Rp40.000.000, pemeliharaan bangunan Rp12.000.000, rumah tangga pabrik Rp10.000.000, mutu dan sanitasi Rp20.000.000, asuransi pabrik Rp10.000.000. Tarif mengikuti kegiatan per jam mesin: listrik pabrik Rp20.000, air dan utilitas Rp4.000, pemeliharaan mesin Rp12.000. Porsi variabel: listrik pabrik 50%, air dan utilitas 40%, pemeliharaan mesin 30%.

### SDM (K-50..K-58)
| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Utang gaji awal | Utang BPJS awal | Utang THR awal |
|---|---|---|---|---|---|---|---|
| LANGSUNG | 95 | 4.400.000 | 450.000 | 10% | 74.300.000 | 46.100.000 | 345.600.000 |
| TIDAK_LANGSUNG | 30 | 4.200.000 | 350.000 | 5% | 22.000.000 | 13.600.000 | 102.400.000 |
| STAF_PABRIK | 12 | 8.000.000 | 1.200.000 | 0% | 17.800.000 | 11.000.000 | 82.800.000 |
| JUAL | 14 | 6.000.000 | 1.500.000 | 0% | 16.900.000 | 10.500.000 | 78.800.000 |
| UMUM | 12 | 9.000.000 | 2.200.000 | 0% | 21.700.000 | 13.400.000 | 100.800.000 |

THR dan bonus 1× dasar upah, dibayar bulan 3 dan 12. BPJS: Kes 4% (batas Rp12 jt), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas Rp10 jt). Gaji belum dibayar 5 hari, BPJS 10 hari. Imbalan kerja Rp12 jt/bulan; pesangon Rp15 jt di Februari.

### Aset, sewa, pendanaan, pajak
- mesin mixing building dan press (PABRIK): harga awal Rp6.000.000.000, akumulasi Rp3.600.000.000, umur 120 bulan, nilai sisa Rp0, perolehan 2021-01.
- mesin stamping dan cetakan ban (PABRIK): harga awal Rp2.400.000.000, akumulasi Rp1.440.000.000, umur 60 bulan, nilai sisa Rp0, perolehan 2024-01.
- press curing baru (PABRIK): harga awal Rp0, akumulasi Rp0, umur 96 bulan, nilai sisa Rp80.000.000.
- kendaraan distribusi (JUAL): harga awal Rp480.000.000, akumulasi Rp192.000.000, umur 96 bulan, nilai sisa Rp96.000.000, perolehan 2023-01.
- peralatan kantor (UMUM): harga awal Rp72.000.000, akumulasi Rp36.000.000, umur 36 bulan, nilai sisa Rp0, perolehan 2025-07.
- Capex press curing baru Rp700 jt (Jan) + Rp300 jt (Feb), siap pakai Feb. Kendaraan distribusi dijual Maret Rp300 jt.
- Sewa gudang barang jadi: Rp20 jt/bulan di muka, 24 bulan, diskonto 12%/tahun, mulai Februari. PV = 429.116.422,60.
- Biaya dibayar di muka: saldo awal Rp20 jt (diamortisasi ÷ 12), pembayaran Rp36 jt Januari (12 bulan).
- Kredit investasi Rp3.000 jt, cair Rp600 jt Januari, angsuran Rp50 jt/bulan, bunga 11%. Rekening koran plafon Rp3.000 jt, 14%, kas minimum Rp800 jt.
- PPh badan 22%, koreksi fiskal Rp5 jt/bulan, PPh 25 Rp25 jt/bulan. Pendapatan bunga Rp0,8 jt/bulan; lain-lain Rp2,5 jt di Februari; dividen Rp600 jt Maret.
- Beban umum dasar (keuangan dan umum): sewa kantor Rp15 jt, jasa profesional Rp25 jt, ATK Rp3 jt (× indeks inflasi). Hari akrual 5, DPO bahan 30, DPO lain 20.

### Neraca pembuka 31 Des 2026
Kas 2.500.000.000; aset modal kerja 13.867.730.000; aset tetap neto 3.684.000.000; jumlah aset 20.051.730.000. Liabilitas modal kerja 5.317.700.000 (termasuk saldo PPN 160.000.000); pinjaman 3.000.000.000; jumlah liabilitas 8.317.700.000. Ekuitas 11.734.030.000 (modal 6.000.000.000, saldo laba 5.734.030.000). Selisih neraca 0; jumlah tb_awal 0.

## 3. Langkah hitung per bulan

### Januari 2027 (2027-01; 31 hari, hari kerja 25; indeks inflasi 1.004000000, indeks upah 1.0600)

**Harga bahan (K-26) dan harga jual (K-10a)**
- baja coil: (14.000 × (1 − 0.005) + 150) ÷ (1 − 0.003) = 14.122,37
- karet dan polimer: (32.000 × (1 − 0.01) + 400) ÷ (1 − 0.002) = 32.144,29
- bahan kimia karet: (40.000 × (1 − 0.0) + 500) ÷ (1 − 0.005) = 40.703,52
- kain ban dan bead: (55.000 × (1 − 0.005) + 600) ÷ (1 − 0.0) = 55.325,00
- cat dan pelapis: (85.000 × (1 − 0.0) + 1.000) ÷ (1 − 0.01) = 86.868,69
- jasa subkon: (2.500 × (1 − 0.01) + 100) ÷ (1 − 0.0) = 2.575,00
- kemasan: (5.000 × (1 − 0.0) + 50) ÷ (1 − 0.005) = 5.075,38
- harga komponen logam = 21.000 + 1.0 × biaya bahan standar 0.9×14.122,37 + 0.015×86.868,69 + 1.0×2.575,00 + 0.04×5.075,38 (= 16.791,18) = **37.791,18**
- harga ban baru = 260.000 + 0.9 × biaya bahan standar 5.5×32.144,29 + 1.2×40.703,52 + 1.6×55.325,00 + 1.0×5.075,38 (= 319.233,19) = **547.309,87**
- harga ban vulkanisir = 560.000 + 1.0 × biaya bahan standar 9.0×32.144,29 + 1.5×40.703,52 + 1.0×5.075,38 (= 355.429,25) = **915.429,25**

**Rencana barang jadi (K-23) dan alur unit (K-21a)**
- komponen logam: jual 60.000; target stok = jual bulan berikut 50.000 × 10 ÷ 31 = 16.129,03; produksi = 60.000 + 16.129,03 − stok awal 17.000,00 = **59.129,03**; stok akhir 16.129,03.
  - unit masuk/keluar: stamping dan machining 61.251,46/60.026,43; pelapisan 60.026,43/59.426,16; inspeksi dan kemas 59.426,16/59.129,03. Input produksi = 59.129,03 ÷ Π(1 − reject) = **61.251,46**; reject total 2.122,42.
- ban baru: jual 4.500; target stok = jual bulan berikut 3.900 × 10 ÷ 31 = 1.258,06; produksi = 4.500 + 1.258,06 − stok awal 1.400,00 = **4.358,06**; stok akhir 1.258,06.
  - unit masuk/keluar: mixing compound 4.536,95/4.514,26; komponen dan building 4.514,26/4.469,12; curing 4.469,12/4.402,09; inspeksi dan kemas 4.402,09/4.358,06. Input produksi = 4.358,06 ÷ Π(1 − reject) = **4.536,95**; reject total 178,89.
- ban vulkanisir: jual 1.300; target stok = jual bulan berikut 1.150 × 7 ÷ 31 = 259,68; produksi = 1.300 + 259,68 − stok awal 270,00 = **1.289,68**; stok akhir 259,68.
  - unit masuk/keluar: mixing compound 1.363,30/1.363,30; komponen dan building 1.363,30/1.336,04; curing 1.336,04/1.309,32; inspeksi dan kemas 1.309,32/1.289,68. Input produksi = 1.289,68 ÷ Π(1 − reject) = **1.363,30**; reject total 73,63.

**Kapasitas, utilisasi, shift (K-20, K-22, K-22a)**
| Stasiun | Jam kotor | Henti | Jam tersedia | Jam mesin | Utilisasi | Kurang | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|---|
| mixing compound | 400,00 | 0.075000 | 370,00 | 190,64 | 0.515245 | 0,00 | 0 | 0,00 |
| komponen dan building | 1.600,00 | 0.060000 | 1.504,00 | 882,54 | 0.586794 | 0,00 | 0 | 0,00 |
| curing | 5.200,00 | 0.075385 | 4.808,00 | 3.791,71 | 0.788624 | 0,00 | 0 | 0,00 |
| stamping dan machining | 2.400,00 | 0.068750 | 2.235,00 | 1.531,29 | 0.685139 | 0,00 | 0 | 0,00 |
| pelapisan | 800,00 | 0.065000 | 748,00 | 300,13 | 0.401246 | 0,00 | 0 | 0,00 |
| inspeksi dan kemas | 1.200,00 | 0.030000 | 1.164,00 | 246,17 | 0.211489 | 0,00 | 0 | 0,00 |
Utilisasi penentu 0.788624 (curing); faktor serap = min(1; 0.788624 ÷ 0.85) = **0.927793**. Jam mesin per produk: komponen logam 1.950,27, ban baru 2.553,51, ban vulkanisir 2.438,69; jam orang per produk: komponen logam 2.675,51, ban baru 1.754,04, ban vulkanisir 1.256,99.

**Bahan (K-25, K-27)**
| Bahan | Stok awal | Pemakaian | Target akhir | Pembelian | Pembelian Rp | Harga rata-rata | Pemakaian Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|
| baja coil | 38.000,00 | 53.417,40 | 33.063,48 | 48.480,87 | 684.664.710,77 | 14.156,48 | 756.202.247,68 | 468.062.463,09 |
| karet dan polimer | 34.000,00 | 34.625,86 | 29.681,12 | 30.306,98 | 974.196.365,83 | 32.438,10 | 1.123.197.211,15 | 962.799.154,69 |
| bahan kimia karet | 8.300,00 | 6.979,47 | 7.181,85 | 5.861,31 | 238.576.039,96 | 40.701,46 | 284.074.430,40 | 292.311.609,55 |
| kain ban dan bead | 8.000,00 | 6.598,54 | 6.801,63 | 5.400,17 | 298.764.224,30 | 55.489,18 | 366.147.526,52 | 377.416.697,78 |
| cat dan pelapis | 900,00 | 918,13 | 852,44 | 870,57 | 75.625.547,63 | 86.833,77 | 79.725.058,08 | 74.020.489,56 |
| jasa subkon | 0,00 | 59.129,03 | 0,00 | 59.129,03 | 152.257.258,06 | 2.575,00 | 152.257.258,06 | 0,00 |
| kemasan | 6.000,00 | 8.093,03 | 5.393,00 | 7.486,03 | 37.994.423,01 | 5.064,09 | 40.983.816,10 | 27.310.606,91 |
Pemakaian per produk: MASUK = input produksi × resep × (1 − rework) × (1 + selisih); PROSES = unit keluar pelapisan × resep × (1 + selisih); BAGUS = produksi × resep × (1 + selisih).

**SDM (K-51..K-58)**
| Kelompok | Dasar upah | Gaji | Upah harian/borongan + shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | THR dibayar |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.141.000,00 | 537.234.500,00 | 79.593.429,19 | 40.699.583,33 | 40.699.583,33 | 51.476.833,00 | 749.703.928,86 | 99.488.375,68 | 16.605.430,00 | 0,00 |
| TIDAK_LANGSUNG | 4.823.000,00 | 151.924.500,00 | 0,00 | 12.057.500,00 | 12.057.500,00 | 15.250.326,00 | 191.289.826,00 | 24.503.951,61 | 4.919.460,00 | 0,00 |
| STAF_PABRIK | 9.752.000,00 | 117.024.000,00 | 0,00 | 9.752.000,00 | 9.752.000,00 | 12.334.329,60 | 148.862.329,60 | 18.874.838,71 | 3.978.816,00 | 0,00 |
| JUAL | 7.950.000,00 | 111.300.000,00 | 0,00 | 9.275.000,00 | 9.275.000,00 | 11.731.020,00 | 141.581.020,00 | 17.951.612,90 | 3.784.200,00 | 0,00 |
| UMUM | 11.872.000,00 | 142.464.000,00 | 0,00 | 11.872.000,00 | 11.872.000,00 | 14.566.425,60 | 180.774.425,60 | 22.978.064,52 | 4.698.846,97 | 0,00 |

**Overhead (K-29..K-32)**
Pool 3 = penyusutan aset PABRIK 90.000.000,00 + penyusutan hak guna gudang 0,00. Bagian mengikuti kegiatan = tarif × jam mesin total 6.942,48 × indeks: listrik pabrik 139.404.924,45, air dan utilitas 27.880.984,89, pemeliharaan mesin 83.642.954,67.
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Menganggur |
|---|---|---|---|---|---|
| SDM tidak langsung | 191.289.826,00 | 0,00 | 191.289.826,00 | 177.477.424,83 | 13.812.401,17 |
| staf pabrik | 148.862.329,60 | 0,00 | 148.862.329,60 | 138.113.476,63 | 10.748.852,97 |
| penyusutan pabrik | 90.000.000,00 | 0,00 | 90.000.000,00 | 83.501.399,78 | 6.498.600,22 |
| listrik pabrik | 60.240.000,00 | 30.120.000,00 | 30.120.000,00 | 27.945.135,13 | 2.174.864,87 |
| air dan utilitas | 15.060.000,00 | 6.024.000,00 | 9.036.000,00 | 8.383.540,54 | 652.459,46 |
| pemeliharaan mesin | 40.160.000,00 | 12.048.000,00 | 28.112.000,00 | 26.082.126,12 | 2.029.873,88 |
| pemeliharaan bangunan | 12.048.000,00 | 0,00 | 12.048.000,00 | 11.178.054,05 | 869.945,95 |
| rumah tangga pabrik | 10.040.000,00 | 0,00 | 10.040.000,00 | 9.315.045,04 | 724.954,96 |
| mutu dan sanitasi | 20.080.000,00 | 0,00 | 20.080.000,00 | 18.630.090,08 | 1.449.909,92 |
| asuransi pabrik | 10.040.000,00 | 0,00 | 10.040.000,00 | 9.315.045,04 | 724.954,96 |
Beban kapasitas menganggur = **39.686.818,36**.

**Biaya produk (K-28, K-33..K-35)**
Upah langsung: total SDM LANGSUNG 749.703.928,86; sisa bulanan (gaji, THR, bonus, BPJS) 670.110.499,67 dibagi menurut jam orang (total 5.686,55).
| Produk | Bahan | Upah var. | Shift | Upah sisa | Energi | OH alokasi | OH kegiatan | Biaya produksi | WIP akhir | Biaya selesai | Biaya/unit | HPP | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| komponen logam | 1.000.281.719,20 | 76.899.456,29 | 0,00 | 315.285.860,45 | 100.989.620,83 | 229.113.613,77 | 70.490.590,50 | 1.793.060.861,03 | 115.681.345,87 | 1.777.379.515,15 | 29.711,13 | 1.782.667.753,47 | 479.211.761,69 |
| ban baru | 1.331.278.814,27 | 2.078.796,77 | 0,00 | 206.698.894,66 | 140.621.068,55 | 182.579.492,20 | 92.294.096,48 | 1.955.551.162,93 | 63.082.295,58 | 1.952.468.867,35 | 441.201,88 | 1.985.408.442,55 | 555.060.424,80 |
| ban vulkanisir | 471.027.014,52 | 615.176,13 | 0,00 | 148.125.744,56 | 102.726.581,77 | 146.440.231,27 | 88.144.177,03 | 957.078.925,28 | 92.620.541,16 | 964.458.384,12 | 736.087,07 | 956.913.192,97 | 191.145.191,15 |
WIP akhir = biaya produksi × hari BDP ÷ hari kalender; biaya selesai = biaya produksi + WIP awal − WIP akhir; biaya/unit = (saldo jadi awal + biaya selesai) ÷ (stok awal + produksi); HPP = volume jual × biaya/unit.

**Laba rugi**
- Pendapatan: kotor 5.920.422.971,69 − potongan 264.568.409,38 − klaim 12.861.935,71 − retur 60.264.294,52 + afal 7.024.469,02 (komponen logam 2.122,42×0.8×3.000, ban baru 178,89×0.3×25.000, ban vulkanisir 73,63×0.2×40.000) = **5.589.752.801,09**
- HPP = beban pokok produk 4.724.989.388,99 + menganggur 39.686.818,36 = **4.764.676.207,35**; laba kotor 825.076.593,75
- Beban penjualan = kirim 47.185.500,00 + komisi 52.297.627,33 + promosi 35.140.000,00 + listing 5.000.000,00 + SDM JUAL 141.581.020,00 + penyusutan JUAL 4.000.000,00 + beban kerugian piutang -3.529.728,26 = **281.674.419,07**
- Beban umum = beban umum tunai 43.172.000,00 + SDM UMUM 180.774.425,60 + penyusutan UMUM 2.000.000,00 + imbalan kerja 12.000.000,00 + amortisasi dibayar di muka 4.666.666,67 = **242.613.092,27**
- Lain-lain = laba pelepasan 0,00 + lain-lain 0,00 = **0,00**; laba usaha **300.789.082,41**; penyusutan total 96.000.000,00; EBITDA 396.789.082,41
- Beban keuangan = bunga kredit investasi 3.000.000.000,00×0.11/12 = 27.500.000,00 + rekening koran 0,00×0.14/12 = 0,00 + bunga sewa 0,00 − pendapatan bunga 800.000,00 = **26.700.000,00**
- Laba sebelum pajak **274.089.082,41**; kumulatif 274.089.082,41 + koreksi kumulatif 5.000.000,00 = PKP 279.089.082,41; PPh tahun berjalan × 22% = 61.399.598,13; beban bulan ini 61.399.598,13; laba bersih **212.689.484,28**

**Pajak tidak langsung dan modal kerja**
- PPN keluaran = (Σ neto kanal × porsi kena PPN + afal) × 11% = 550.273.294,52. Dasar non-bahan = umum tunai 43.172.000,00 + overhead tunai 418.596.864,00 + energi 344.337.271,15 + kirim + promosi + listing = 893.431.635,15. PPN masukan = (bahan 2.462.078.569,57 + non-bahan + capex 700.000.000,00) × 11% × 90% = 401.495.510,27. Setoran 160.000.000,00. Saldo PPN 160.000.000,00 → **148.777.784,25**.
- Utang PPh 0,00 + 61.399.598,13 − PPh 25 25.000.000,00 = **36.399.598,13**.
- Piutang: OEM 2.495.472.766,73 × (1 + 1.0×0,11) × 60 ÷ 31 = 5.361.241.492,40, cadangan 26.806.207,46; aftermarket dan distributor 2.077.192.447,51 × (1 + 1.0×0,11) × 45 ÷ 31 = 3.346.960.088,81, cadangan 66.939.201,78; ekspor 587.268.305,45 × (1 + 0.0×0,11) × 45 ÷ 31 = 852.486.249,84, cadangan 8.524.862,50; daring 422.794.812,38 × (1 + 1.0×0,11) × 7 ÷ 31 = 105.971.473,94, cadangan 0,00
- Utang bahan = 2.462.078.569,57 × 1,099 × 30 ÷ 31 = 2.618.539.691,57; utang lain = 893.431.635,15 × 1,099 × 20 ÷ 31 = 633.471.849,70; akrual = (43.172.000,00 + 418.596.864,00 + 344.337.271,15) × 5 ÷ 31 = 130.017.118,57
- Persediaan: bahan 2.201.921.021,58 + BDP 271.384.182,61 + jadi 1.225.417.377,64. Biaya dibayar di muka 51.333.333,33 (amortisasi 4.666.666,67). Utang THR 794.056.083,33, gaji 183.796.843,42, BPJS 33.986.752,97, bonus 83.656.083,33, imbalan 462.000.000,00.
- Aset modal kerja **13.314.444.948,42**; liabilitas modal kerja **5.124.701.805,27** (saldo PPN dan utang PPh bertanda).

**Arus kas dan neraca**
- Operasi = laba bersih 212.689.484,28 + penyusutan 96.000.000,00 − laba pelepasan 0,00 − kenaikan aset MK -553.285.051,58 + kenaikan liabilitas MK -192.998.194,73 = **668.976.341,14**
- Investasi = hasil pelepasan 0,00 − capex 700.000.000,00 = **-700.000.000,00**
- Pendanaan sebelum rekening koran = cair 600.000.000,00 − angsuran 50.000.000,00 − pokok sewa 0,00 − dividen 0,00 = **550.000.000,00**
- Kas sebelum rekening koran 3.018.976.341,14 lawan kas minimum 800.000.000,00 → penarikan (pelunasan) 0,00; pendanaan **550.000.000,00**; kas akhir 2.500.000.000,00 + 518.976.341,14 = **3.018.976.341,14** (kas metode langsung 3.018.976.341,14)
- Aset tetap: harga 8.952.000.000,00 − akumulasi 5.364.000.000,00 + AdP 700.000.000,00; hak guna 0,00; liabilitas sewa 0,00; pinjaman kredit investasi 3.550.000.000,00, rekening koran 0,00
- Jumlah aset **20.621.421.289,55** = liabilitas 8.674.701.805,27 + ekuitas 11.946.719.484,28 (modal 6.000.000.000,00, saldo laba 5.946.719.484,28); selisih 0,00

### Februari 2027 (2027-02; 28 hari, hari kerja 23; indeks inflasi 1.008016000, indeks upah 1.0600)

**Harga bahan (K-26) dan harga jual (K-10a)**
- baja coil: (14.000 × (1 − 0.005) + 150) ÷ (1 − 0.003) = 14.122,37
- karet dan polimer: (34.000 × (1 − 0.01) + 400) ÷ (1 − 0.002) = 34.128,26
- bahan kimia karet: (40.000 × (1 − 0.0) + 500) ÷ (1 − 0.005) = 40.703,52
- kain ban dan bead: (55.000 × (1 − 0.005) + 600) ÷ (1 − 0.0) = 55.325,00
- cat dan pelapis: (85.000 × (1 − 0.0) + 1.000) ÷ (1 − 0.01) = 86.868,69
- jasa subkon: (2.500 × (1 − 0.01) + 100) ÷ (1 − 0.0) = 2.575,00
- kemasan: (5.000 × (1 − 0.0) + 50) ÷ (1 − 0.005) = 5.075,38
- harga komponen logam = 21.000 + 1.0 × biaya bahan standar 0.9×14.122,37 + 0.015×86.868,69 + 1.0×2.575,00 + 0.04×5.075,38 (= 16.791,18) = **37.791,18**
- harga ban baru = 260.000 + 0.9 × biaya bahan standar 5.5×34.128,26 + 1.2×40.703,52 + 1.6×55.325,00 + 1.0×5.075,38 (= 330.145,01) = **557.130,51**
- harga ban vulkanisir = 560.000 + 1.0 × biaya bahan standar 9.0×34.128,26 + 1.5×40.703,52 + 1.0×5.075,38 (= 373.284,96) = **933.284,96**

**Rencana barang jadi (K-23) dan alur unit (K-21a)**
- komponen logam: jual 50.000; target stok = jual bulan berikut 64.000 × 10 ÷ 28 = 22.857,14; produksi = 50.000 + 22.857,14 − stok awal 16.129,03 = **56.728,11**; stok akhir 22.857,14.
  - unit masuk/keluar: stamping dan machining 58.764,35/57.589,07; pelapisan 57.589,07/57.013,18; inspeksi dan kemas 57.013,18/56.728,11. Input produksi = 56.728,11 ÷ Π(1 − reject) = **58.764,35**; reject total 2.036,24.
- ban baru: jual 3.900; target stok = jual bulan berikut 5.600 × 10 ÷ 28 = 2.000,00; produksi = 3.900 + 2.000,00 − stok awal 1.258,06 = **4.641,94**; stok akhir 2.000,00.
  - unit masuk/keluar: mixing compound 4.832,47/4.808,31; komponen dan building 4.808,31/4.760,23; curing 4.760,23/4.688,82; inspeksi dan kemas 4.688,82/4.641,94. Input produksi = 4.641,94 ÷ Π(1 − reject) = **4.832,47**; reject total 190,54.
- ban vulkanisir: jual 1.150; target stok = jual bulan berikut 1.900 × 7 ÷ 28 = 475,00; produksi = 1.150 + 475,00 − stok awal 259,68 = **1.365,32**; stok akhir 475,00.
  - unit masuk/keluar: mixing compound 1.443,27/1.443,27; komponen dan building 1.443,27/1.414,40; curing 1.414,40/1.386,11; inspeksi dan kemas 1.386,11/1.365,32. Input produksi = 1.365,32 ÷ Π(1 − reject) = **1.443,27**; reject total 77,95.

**Kapasitas, utilisasi, shift (K-20, K-22, K-22a)**
| Stasiun | Jam kotor | Henti | Jam tersedia | Jam mesin | Utilisasi | Kurang | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|---|
| mixing compound | 368,00 | 0.077174 | 339,60 | 202,70 | 0.596893 | 0,00 | 0 | 0,00 |
| komponen dan building | 1.472,00 | 0.060870 | 1.382,40 | 937,81 | 0.678396 | 0,00 | 0 | 0,00 |
| curing | 4.784,00 | 0.076722 | 4.416,96 | 4.025,69 | 0.911417 | 0,00 | 0 | 0,00 |
| stamping dan machining | 2.208,00 | 0.070380 | 2.052,60 | 1.469,11 | 0.715731 | 0,00 | 0 | 0,00 |
| pelapisan | 736,00 | 0.066304 | 687,20 | 287,95 | 0.419012 | 0,00 | 0 | 0,00 |
| inspeksi dan kemas | 1.104,00 | 0.030000 | 1.070,88 | 249,39 | 0.232880 | 0,00 | 0 | 0,00 |
Utilisasi penentu 0.911417 (curing); faktor serap = min(1; 0.911417 ÷ 0.85) = **1.000000**. Jam mesin per produk: komponen logam 1.871,08, ban baru 2.719,84, ban vulkanisir 2.581,73; jam orang per produk: komponen logam 2.566,87, ban baru 1.868,30, ban vulkanisir 1.330,72.

**Bahan (K-25, K-27)**
| Bahan | Stok awal | Pemakaian | Target akhir | Pembelian | Pembelian Rp | Harga rata-rata | Pemakaian Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|
| baja coil | 33.063,48 | 51.248,39 | 39.871,10 | 58.056,01 | 819.888.273,55 | 14.134,74 | 724.382.970,93 | 563.567.765,71 |
| karet dan polimer | 29.681,12 | 36.804,59 | 40.434,50 | 47.557,97 | 1.623.070.638,11 | 33.478,77 | 1.232.172.365,49 | 1.353.697.427,31 |
| bahan kimia karet | 7.181,85 | 7.421,24 | 9.695,24 | 9.934,64 | 404.374.727,17 | 40.702,65 | 302.064.210,29 | 394.622.126,43 |
| kain ban dan bead | 6.801,63 | 7.028,35 | 8.770,61 | 8.997,33 | 497.777.231,33 | 55.395,68 | 389.340.124,89 | 485.853.804,22 |
| cat dan pelapis | 852,44 | 880,85 | 1.027,95 | 1.056,37 | 91.765.194,05 | 86.853,09 | 76.504.859,19 | 89.280.824,42 |
| jasa subkon | 0,00 | 56.728,11 | 0,00 | 56.728,11 | 146.074.884,79 | 2.575,00 | 146.074.884,79 | 0,00 |
| kemasan | 5.393,00 | 8.359,15 | 7.020,95 | 9.987,09 | 50.688.270,46 | 5.071,42 | 42.392.724,78 | 35.606.152,59 |
Pemakaian per produk: MASUK = input produksi × resep × (1 − rework) × (1 + selisih); PROSES = unit keluar pelapisan × resep × (1 + selisih); BAGUS = produksi × resep × (1 + selisih).

**SDM (K-51..K-58)**
| Kelompok | Dasar upah | Gaji | Upah harian/borongan + shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | THR dibayar |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.141.000,00 | 537.234.500,00 | 76.642.432,47 | 40.699.583,33 | 40.699.583,33 | 51.476.833,00 | 746.752.932,14 | 109.620.880,80 | 18.384.583,21 | 0,00 |
| TIDAK_LANGSUNG | 4.823.000,00 | 151.924.500,00 | 0,00 | 12.057.500,00 | 12.057.500,00 | 15.250.326,00 | 191.289.826,00 | 27.129.375,00 | 5.446.545,00 | 0,00 |
| STAF_PABRIK | 9.752.000,00 | 117.024.000,00 | 0,00 | 9.752.000,00 | 9.752.000,00 | 12.334.329,60 | 148.862.329,60 | 20.897.142,86 | 4.405.117,71 | 0,00 |
| JUAL | 7.950.000,00 | 111.300.000,00 | 0,00 | 9.275.000,00 | 9.275.000,00 | 11.731.020,00 | 141.581.020,00 | 19.875.000,00 | 4.189.650,00 | 0,00 |
| UMUM | 11.872.000,00 | 142.464.000,00 | 0,00 | 11.872.000,00 | 11.872.000,00 | 14.566.425,60 | 180.774.425,60 | 25.440.000,00 | 5.202.294,86 | 0,00 |

**Overhead (K-29..K-32)**
Pool 3 = penyusutan aset PABRIK 99.583.333,33 + penyusutan hak guna gudang 17.879.850,94. Bagian mengikuti kegiatan = tarif × jam mesin total 7.172,65 × indeks: listrik pabrik 144.602.996,85, air dan utilitas 28.920.599,37, pemeliharaan mesin 86.761.798,11.
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Menganggur |
|---|---|---|---|---|---|
| SDM tidak langsung | 191.289.826,00 | 0,00 | 191.289.826,00 | 191.289.826,00 | 0,00 |
| staf pabrik | 148.862.329,60 | 0,00 | 148.862.329,60 | 148.862.329,60 | 0,00 |
| penyusutan pabrik | 117.463.184,28 | 0,00 | 117.463.184,28 | 117.463.184,28 | 0,00 |
| listrik pabrik | 60.480.960,00 | 30.240.480,00 | 30.240.480,00 | 30.240.480,00 | 0,00 |
| air dan utilitas | 15.120.240,00 | 6.048.096,00 | 9.072.144,00 | 9.072.144,00 | 0,00 |
| pemeliharaan mesin | 40.320.640,00 | 12.096.192,00 | 28.224.448,00 | 28.224.448,00 | 0,00 |
| pemeliharaan bangunan | 12.096.192,00 | 0,00 | 12.096.192,00 | 12.096.192,00 | 0,00 |
| rumah tangga pabrik | 10.080.160,00 | 0,00 | 10.080.160,00 | 10.080.160,00 | 0,00 |
| mutu dan sanitasi | 20.160.320,00 | 0,00 | 20.160.320,00 | 20.160.320,00 | 0,00 |
| asuransi pabrik | 10.080.160,00 | 0,00 | 10.080.160,00 | 10.080.160,00 | 0,00 |
Beban kapasitas menganggur = **0,00**.

**Biaya produk (K-28, K-33..K-35)**
Upah langsung: total SDM LANGSUNG 746.752.932,14; sisa bulanan (gaji, THR, bonus, BPJS) 670.110.499,67 dibagi menurut jam orang (total 5.765,89).
| Produk | Bahan | Upah var. | Shift | Upah sisa | Energi | OH alokasi | OH kegiatan | Biaya produksi | WIP akhir | Biaya selesai | Biaya/unit | HPP | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| komponen logam | 958.585.470,06 | 73.776.970,37 | 0,00 | 298.321.364,82 | 97.276.514,79 | 239.926.214,99 | 67.898.848,55 | 1.735.785.383,59 | 123.984.670,26 | 1.727.482.059,21 | 30.287,95 | 1.514.397.720,22 | 692.296.100,67 |
| ban baru | 1.442.644.837,82 | 2.214.203,23 | 0,00 | 217.133.040,57 | 150.379.816,82 | 214.101.021,85 | 98.699.074,50 | 2.125.171.994,77 | 75.898.999,81 | 2.112.355.290,54 | 452.104,36 | 1.763.206.998,27 | 904.208.717,06 |
| ban vulkanisir | 511.701.832,49 | 651.258,87 | 0,00 | 154.656.094,28 | 109.186.948,06 | 171.926.775,04 | 93.687.471,28 | 1.041.810.380,02 | 111.622.540,72 | 1.022.808.380,46 | 747.048,35 | 859.105.604,52 | 354.847.967,09 |
WIP akhir = biaya produksi × hari BDP ÷ hari kalender; biaya selesai = biaya produksi + WIP awal − WIP akhir; biaya/unit = (saldo jadi awal + biaya selesai) ÷ (stok awal + produksi); HPP = volume jual × biaya/unit.

**Laba rugi**
- Pendapatan: kotor 5.135.645.475,57 − potongan 231.969.905,70 − klaim 10.959.073,72 − retur 52.809.206,45 + afal 6.939.573,97 (komponen logam 2.036,24×0.8×3.000, ban baru 190,54×0.3×25.000, ban vulkanisir 77,95×0.2×40.000) = **4.846.846.863,68**
- HPP = beban pokok produk 4.136.710.323,02 + menganggur 0,00 = **4.136.710.323,02**; laba kotor 710.136.540,67
- Beban penjualan = kirim 39.768.500,00 + komisi 46.294.537,83 + promosi 35.280.560,00 + listing 5.000.000,00 + SDM JUAL 141.581.020,00 + penyusutan JUAL 4.000.000,00 + beban kerugian piutang -3.562.411,06 = **268.362.206,77**
- Beban umum = beban umum tunai 43.344.688,00 + SDM UMUM 180.774.425,60 + penyusutan UMUM 2.000.000,00 + imbalan kerja 12.000.000,00 + amortisasi dibayar di muka 4.666.666,67 = **242.785.780,27**
- Lain-lain = laba pelepasan 0,00 + lain-lain 2.500.000,00 = **2.500.000,00**; laba usaha **201.488.553,63**; penyusutan total 123.463.184,28; EBITDA 324.951.737,91
- Beban keuangan = bunga kredit investasi 3.550.000.000,00×0.11/12 = 32.541.666,67 + rekening koran 0,00×0.14/12 = 0,00 + bunga sewa 0,00 − pendapatan bunga 800.000,00 = **31.741.666,67**
- Laba sebelum pajak **169.746.886,97**; kumulatif 443.835.969,38 + koreksi kumulatif 10.000.000,00 = PKP 453.835.969,38; PPh tahun berjalan × 22% = 99.843.913,26; beban bulan ini 38.444.315,13; laba bersih **131.302.571,83**

**Pajak tidak langsung dan modal kerja**
- PPN keluaran = (Σ neto kanal × porsi kena PPN + afal) × 11% = 477.363.375,74. Dasar non-bahan = umum tunai 43.344.688,00 + overhead tunai 428.624.066,33 + energi 356.843.279,67 + kirim + promosi + listing = 908.861.094,00. PPN masukan = (bahan 3.633.639.219,47 + non-bahan + capex 300.000.000,00) × 11% × 90% = 479.407.531,03. Setoran 148.777.784,25. Saldo PPN 148.777.784,25 → **-2.044.155,29**.
- Utang PPh 36.399.598,13 + 38.444.315,13 − PPh 25 25.000.000,00 = **49.843.913,26**.
- Piutang: OEM 2.126.279.483,45 × (1 + 1.0×0,11) × 60 ÷ 28 = 5.057.507.628,50, cadangan 25.287.538,14; aftermarket dan distributor 1.829.367.483,27 × (1 + 1.0×0,11) × 45 ÷ 28 = 3.263.460.921,04, cadangan 65.269.218,42; ekspor 507.179.811,46 × (1 + 0.0×0,11) × 45 ÷ 28 = 815.110.411,27, cadangan 8.151.104,11; daring 377.080.511,53 × (1 + 1.0×0,11) × 7 ÷ 28 = 104.639.841,95, cadangan 0,00
- Utang bahan = 3.633.639.219,47 × 1,099 × 30 ÷ 28 = 4.278.610.180,92; utang lain = 908.861.094,00 × 1,099 × 20 ÷ 28 = 713.455.958,79; akrual = (43.344.688,00 + 428.624.066,33 + 356.843.279,67) × 5 ÷ 28 = 148.002.148,93
- Persediaan: bahan 2.922.628.100,68 + BDP 311.506.210,79 + jadi 1.951.352.784,82. Biaya dibayar di muka 46.666.666,67 (amortisasi 4.666.666,67). Utang THR 877.712.166,67, gaji 202.962.398,66, BPJS 37.628.190,79, bonus 167.312.166,67, imbalan 459.000.000,00.
- Aset modal kerja **14.374.164.705,04**; liabilitas modal kerja **6.932.482.969,39** (saldo PPN dan utang PPh bertanda).

**Arus kas dan neraca**
- Operasi = laba bersih 131.302.571,83 + penyusutan 123.463.184,28 − laba pelepasan 0,00 − kenaikan aset MK 1.059.719.756,62 + kenaikan liabilitas MK 1.807.781.164,12 = **1.002.827.163,61**
- Investasi = hasil pelepasan 0,00 − capex 300.000.000,00 = **-300.000.000,00**
- Pendanaan sebelum rekening koran = cair 0,00 − angsuran 50.000.000,00 − pokok sewa 20.000.000,00 − dividen 0,00 = **-70.000.000,00**
- Kas sebelum rekening koran 3.651.803.504,74 lawan kas minimum 800.000.000,00 → penarikan (pelunasan) 0,00; pendanaan **-70.000.000,00**; kas akhir 3.018.976.341,14 + 632.827.163,61 = **3.651.803.504,74** (kas metode langsung 3.651.803.504,74)
- Aset tetap: harga 9.952.000.000,00 − akumulasi 5.469.583.333,33 + AdP 0,00; hak guna 411.236.571,66; liabilitas sewa 409.116.422,60; pinjaman kredit investasi 3.500.000.000,00, rekening koran 0,00
- Jumlah aset **22.919.621.448,11** = liabilitas 10.841.599.391,99 + ekuitas 12.078.022.056,12 (modal 6.000.000.000,00, saldo laba 6.078.022.056,12); selisih 0,00

### Maret 2027 (2027-03; 31 hari, hari kerja 26; indeks inflasi 1.012048064, indeks upah 1.0600)

**Harga bahan (K-26) dan harga jual (K-10a)**
- baja coil: (14.500 × (1 − 0.005) + 150) ÷ (1 − 0.003) = 14.621,36
- karet dan polimer: (33.000 × (1 − 0.01) + 400) ÷ (1 − 0.002) = 33.136,27
- bahan kimia karet: (40.000 × (1 − 0.0) + 500) ÷ (1 − 0.005) = 40.703,52
- kain ban dan bead: (55.000 × (1 − 0.005) + 600) ÷ (1 − 0.0) = 55.325,00
- cat dan pelapis: (85.000 × (1 − 0.0) + 1.000) ÷ (1 − 0.01) = 86.868,69
- jasa subkon: (2.500 × (1 − 0.01) + 100) ÷ (1 − 0.0) = 2.575,00
- kemasan: (5.000 × (1 − 0.0) + 50) ÷ (1 − 0.005) = 5.075,38
- harga komponen logam = 21.000 + 1.0 × biaya bahan standar 0.9×14.621,36 + 0.015×86.868,69 + 1.0×2.575,00 + 0.04×5.075,38 (= 17.240,27) = **38.240,27**
- harga ban baru = 260.000 + 0.9 × biaya bahan standar 5.5×33.136,27 + 1.2×40.703,52 + 1.6×55.325,00 + 1.0×5.075,38 (= 324.689,10) = **552.220,19**
- harga ban vulkanisir = 560.000 + 1.0 × biaya bahan standar 9.0×33.136,27 + 1.5×40.703,52 + 1.0×5.075,38 (= 364.357,11) = **924.357,11**

**Rencana barang jadi (K-23) dan alur unit (K-21a)**
- komponen logam: jual 64.000; target stok = jual bulan berikut 64.000 × 10 ÷ 31 = 20.645,16; produksi = 64.000 + 20.645,16 − stok awal 22.857,14 = **61.788,02**; stok akhir 20.645,16.
  - unit masuk/keluar: stamping dan machining 64.005,89/62.725,77; pelapisan 62.725,77/62.098,51; inspeksi dan kemas 62.098,51/61.788,02. Input produksi = 61.788,02 ÷ Π(1 − reject) = **64.005,89**; reject total 2.217,87.
- ban baru: jual 5.600; target stok = jual bulan berikut 5.600 × 10 ÷ 31 = 1.806,45; produksi = 5.600 + 1.806,45 − stok awal 2.000,00 = **5.406,45**; stok akhir 1.806,45.
  - unit masuk/keluar: mixing compound 5.628,37/5.600,23; komponen dan building 5.600,23/5.544,23; curing 5.544,23/5.461,06; inspeksi dan kemas 5.461,06/5.406,45. Input produksi = 5.406,45 ÷ Π(1 − reject) = **5.628,37**; reject total 221,92.
- ban vulkanisir: jual 1.900; target stok = jual bulan berikut 1.900 × 7 ÷ 31 = 429,03; produksi = 1.900 + 429,03 − stok awal 475,00 = **1.854,03**; stok akhir 429,03.
  - unit masuk/keluar: mixing compound 1.959,88/1.959,88; komponen dan building 1.959,88/1.920,68; curing 1.920,68/1.882,27; inspeksi dan kemas 1.882,27/1.854,03. Input produksi = 1.854,03 ÷ Π(1 − reject) = **1.959,88**; reject total 105,85.

**Kapasitas, utilisasi, shift (K-20, K-22, K-22a)**
| Stasiun | Jam kotor | Henti | Jam tersedia | Jam mesin | Utilisasi | Kurang | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|---|
| mixing compound | 416,00 | 0.074038 | 385,20 | 247,25 | 0.641864 | 0,00 | 0 | 0,00 |
| komponen dan building | 1.664,00 | 0.059615 | 1.564,80 | 1.162,00 | 0.742585 | 0,00 | 0 | 0,00 |
| curing | 5.408,00 | 0.074793 | 5.003,52 | 5.098,71 | 1.019025 | 95,19 | 1 | 63.600.000,00 |
| stamping dan machining | 2.496,00 | 0.068029 | 2.326,20 | 1.600,15 | 0.687880 | 0,00 | 0 | 0,00 |
| pelapisan | 832,00 | 0.064423 | 778,40 | 313,63 | 0.402915 | 0,00 | 0 | 0,00 |
| inspeksi dan kemas | 1.248,00 | 0.030000 | 1.210,56 | 289,89 | 0.239465 | 0,00 | 0 | 0,00 |
Utilisasi penentu 1.019025 (curing); faktor serap = min(1; 1.019025 ÷ 0.85) = **1.000000**. Jam mesin per produk: komponen logam 2.037,97, ban baru 3.167,79, ban vulkanisir 3.505,85; jam orang per produk: komponen logam 2.795,83, ban baru 2.176,00, ban vulkanisir 1.807,05.

**Bahan (K-25, K-27)**
| Bahan | Stok awal | Pemakaian | Target akhir | Pembelian | Pembelian Rp | Harga rata-rata | Pemakaian Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|
| baja coil | 39.871,10 | 55.819,53 | 36.012,60 | 51.961,04 | 759.741.290,75 | 14.410,09 | 804.364.328,44 | 518.944.728,02 |
| karet dan polimer | 40.434,50 | 45.286,64 | 36.521,49 | 41.373,63 | 1.370.967.759,14 | 33.305,56 | 1.508.296.799,65 | 1.216.368.386,81 |
| bahan kimia karet | 9.695,24 | 9.048,89 | 8.756,99 | 8.110,64 | 330.131.762,73 | 40.703,05 | 368.317.550,23 | 356.436.338,93 |
| kain ban dan bead | 8.770,61 | 8.185,90 | 7.921,84 | 7.337,13 | 405.926.851,56 | 55.363,49 | 453.200.005,40 | 438.580.650,38 |
| cat dan pelapis | 1.027,95 | 959,42 | 928,47 | 859,94 | 74.702.097,97 | 86.860,20 | 83.335.583,51 | 80.647.338,88 |
| jasa subkon | 0,00 | 61.788,02 | 0,00 | 61.788,02 | 159.104.147,47 | 2.575,00 | 159.104.147,47 | 0,00 |
| kemasan | 7.020,95 | 9.829,32 | 6.341,50 | 9.149,88 | 46.439.080,56 | 5.073,66 | 49.870.631,92 | 32.174.601,24 |
Pemakaian per produk: MASUK = input produksi × resep × (1 − rework) × (1 + selisih); PROSES = unit keluar pelapisan × resep × (1 + selisih); BAGUS = produksi × resep × (1 + selisih).

**SDM (K-51..K-58)**
| Kelompok | Dasar upah | Gaji | Upah harian/borongan + shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | THR dibayar |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.141.000,00 | 537.234.500,00 | 147.420.815,29 | 40.699.583,33 | 40.699.583,33 | 51.476.833,00 | 817.531.314,96 | 110.428.276,66 | 16.605.430,00 | 467.698.750,00 |
| TIDAK_LANGSUNG | 4.823.000,00 | 151.924.500,00 | 0,00 | 12.057.500,00 | 12.057.500,00 | 15.250.326,00 | 191.289.826,00 | 24.503.951,61 | 4.919.460,00 | 138.572.500,00 |
| STAF_PABRIK | 9.752.000,00 | 117.024.000,00 | 0,00 | 9.752.000,00 | 9.752.000,00 | 12.334.329,60 | 148.862.329,60 | 18.874.838,71 | 3.978.816,00 | 112.056.000,00 |
| JUAL | 7.950.000,00 | 111.300.000,00 | 0,00 | 9.275.000,00 | 9.275.000,00 | 11.731.020,00 | 141.581.020,00 | 17.951.612,90 | 3.784.200,00 | 106.625.000,00 |
| UMUM | 11.872.000,00 | 142.464.000,00 | 0,00 | 11.872.000,00 | 11.872.000,00 | 14.566.425,60 | 180.774.425,60 | 22.978.064,52 | 4.698.846,97 | 136.416.000,00 |

**Overhead (K-29..K-32)**
Pool 3 = penyusutan aset PABRIK 99.583.333,33 + penyusutan hak guna gudang 17.879.850,94. Bagian mengikuti kegiatan = tarif × jam mesin total 8.711,62 × indeks: listrik pabrik 176.331.465,22, air dan utilitas 35.266.293,04, pemeliharaan mesin 105.798.879,13.
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Menganggur |
|---|---|---|---|---|---|
| SDM tidak langsung | 191.289.826,00 | 0,00 | 191.289.826,00 | 191.289.826,00 | 0,00 |
| staf pabrik | 148.862.329,60 | 0,00 | 148.862.329,60 | 148.862.329,60 | 0,00 |
| penyusutan pabrik | 117.463.184,28 | 0,00 | 117.463.184,28 | 117.463.184,28 | 0,00 |
| listrik pabrik | 60.722.883,84 | 30.361.441,92 | 30.361.441,92 | 30.361.441,92 | 0,00 |
| air dan utilitas | 15.180.720,96 | 6.072.288,38 | 9.108.432,58 | 9.108.432,58 | 0,00 |
| pemeliharaan mesin | 40.481.922,56 | 12.144.576,77 | 28.337.345,79 | 28.337.345,79 | 0,00 |
| pemeliharaan bangunan | 12.144.576,77 | 0,00 | 12.144.576,77 | 12.144.576,77 | 0,00 |
| rumah tangga pabrik | 10.120.480,64 | 0,00 | 10.120.480,64 | 10.120.480,64 | 0,00 |
| mutu dan sanitasi | 20.240.961,28 | 0,00 | 20.240.961,28 | 20.240.961,28 | 0,00 |
| asuransi pabrik | 10.120.480,64 | 0,00 | 10.120.480,64 | 10.120.480,64 | 0,00 |
Beban kapasitas menganggur = **0,00**.

**Biaya produk (K-28, K-33..K-35)**
Upah langsung: total SDM LANGSUNG 817.531.314,96; sisa bulanan (gaji, THR, bonus, BPJS) 670.110.499,67 dibagi menurut jam orang (total 6.778,88).
| Produk | Bahan | Upah var. | Shift | Upah sisa | Energi | OH alokasi | OH kegiatan | Biaya produksi | WIP akhir | Biaya selesai | Biaya/unit | HPP | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| komponen logam | 1.059.469.106,94 | 80.357.564,48 | 0,00 | 276.375.276,40 | 106.376.981,67 | 221.927.034,10 | 74.250.959,58 | 1.818.756.923,17 | 117.339.156,33 | 1.825.402.437,09 | 29.744,15 | 1.903.625.723,68 | 614.072.814,09 |
| ban baru | 1.675.098.036,22 | 2.578.877,42 | 27.662.898,89 | 215.103.768,28 | 175.847.615,90 | 209.566.910,72 | 115.414.404,07 | 2.421.272.511,48 | 78.105.564,89 | 2.419.065.946,41 | 448.699,98 | 2.512.719.867,50 | 810.554.795,97 |
| ban vulkanisir | 691.921.903,44 | 884.373,39 | 35.937.101,11 | 178.631.454,99 | 148.862.892,36 | 195.133.421,75 | 127.731.273,75 | 1.379.102.420,80 | 133.461.524,59 | 1.357.263.436,92 | 735.117,08 | 1.396.722.461,16 | 315.388.942,84 |
WIP akhir = biaya produksi × hari BDP ÷ hari kalender; biaya selesai = biaya produksi + WIP awal − WIP akhir; biaya/unit = (saldo jadi awal + biaya selesai) ÷ (stok awal + produksi); HPP = volume jual × biaya/unit.

**Laba rugi**
- Pendapatan: kotor 7.296.089.026,48 − potongan 340.518.167,08 − klaim 14.750.687,26 − retur 77.323.785,65 + afal 7.834.030,24 (komponen logam 2.217,87×0.8×3.000, ban baru 221,92×0.3×25.000, ban vulkanisir 105,85×0.2×40.000) = **6.871.330.416,73**
- HPP = beban pokok produk 5.813.068.052,34 + menganggur 0,00 = **5.813.068.052,34**; laba kotor 1.058.262.364,39
- Beban penjualan = kirim 53.152.000,00 + komisi 69.734.931,34 + promosi 35.421.682,24 + listing 5.000.000,00 + SDM JUAL 141.581.020,00 + penyusutan JUAL 0,00 + beban kerugian piutang 30.045.126,58 = **334.934.760,16**
- Beban umum = beban umum tunai 43.518.066,75 + SDM UMUM 180.774.425,60 + penyusutan UMUM 2.000.000,00 + imbalan kerja 12.000.000,00 + amortisasi dibayar di muka 4.666.666,67 = **242.959.159,02**
- Lain-lain = laba pelepasan 20.000.000,00 + lain-lain 0,00 = **20.000.000,00**; laba usaha **500.368.445,21**; penyusutan total 119.463.184,28; EBITDA 619.831.629,48
- Beban keuangan = bunga kredit investasi 3.500.000.000,00×0.11/12 = 32.083.333,33 + rekening koran 0,00×0.14/12 = 0,00 + bunga sewa 4.091.164,23 − pendapatan bunga 800.000,00 = **35.374.497,56**
- Laba sebelum pajak **464.993.947,65**; kumulatif 908.829.917,03 + koreksi kumulatif 15.000.000,00 = PKP 923.829.917,03; PPh tahun berjalan × 22% = 203.242.581,75; beban bulan ini 103.398.668,48; laba bersih **361.595.279,17**

**Pajak tidak langsung dan modal kerja**
- PPN keluaran = (Σ neto kanal × porsi kena PPN + afal) × 11% = 679.065.345,45. Dasar non-bahan = umum tunai 43.518.066,75 + overhead tunai 486.408.664,09 + energi 431.087.489,93 + kirim + promosi + listing = 1.054.587.903,01. PPN masukan = (bahan 3.147.012.990,19 + non-bahan + capex 0,00) × 11% × 90% = 415.958.488,43. Setoran 0,00. Saldo PPN -2.044.155,29 → **261.062.701,73**.
- Utang PPh 49.843.913,26 + 103.398.668,48 − PPh 25 25.000.000,00 = **128.242.581,75**.
- Piutang: OEM 2.861.928.342,85 × (1 + 1.0×0,11) × 60 ÷ 31 = 6.148.529.923,66, cadangan 30.742.649,62; aftermarket dan distributor 2.726.943.317,60 × (1 + 1.0×0,11) × 45 ÷ 31 = 4.393.897.377,88, cadangan 87.877.947,56; ekspor 698.009.094,48 × (1 + 0.0×0,11) × 45 ÷ 31 = 1.013.239.008,11, cadangan 10.132.390,08; daring 576.615.631,56 × (1 + 1.0×0,11) × 7 ÷ 31 = 144.525.917,98, cadangan 0,00
- Utang bahan = 3.147.012.990,19 × 1,099 × 30 ÷ 31 = 3.347.000.589,88; utang lain = 1.054.587.903,01 × 1,099 × 20 ÷ 31 = 747.736.842,20; akrual = (43.518.066,75 + 486.408.664,09 + 431.087.489,93) × 5 ÷ 31 = 155.002.293,67
- Persediaan: bahan 2.643.152.044,27 + BDP 328.906.245,81 + jadi 1.740.016.552,90. Biaya dibayar di muka 42.000.000,00 (amortisasi 4.666.666,67). Utang THR 0,00, gaji 194.736.744,40, BPJS 33.986.752,97, bonus 250.968.250,00, imbalan 471.000.000,00.
- Aset modal kerja **16.325.514.083,35**; liabilitas modal kerja **5.589.736.756,61** (saldo PPN dan utang PPh bertanda).

**Arus kas dan neraca**
- Operasi = laba bersih 361.595.279,17 + penyusutan 119.463.184,28 − laba pelepasan 20.000.000,00 − kenaikan aset MK 1.951.349.378,31 + kenaikan liabilitas MK -1.342.746.212,78 = **-2.833.037.127,66**
- Investasi = hasil pelepasan 300.000.000,00 − capex 0,00 = **300.000.000,00**
- Pendanaan sebelum rekening koran = cair 0,00 − angsuran 50.000.000,00 − pokok sewa 15.908.835,77 − dividen 600.000.000,00 = **-665.908.835,77**
- Kas sebelum rekening koran 452.857.541,31 lawan kas minimum 800.000.000,00 → penarikan (pelunasan) 347.142.458,69; pendanaan **-318.766.377,09**; kas akhir 3.651.803.504,74 + -2.851.803.504,74 = **800.000.000,00** (kas metode langsung 800.000.000,00)
- Aset tetap: harga 9.472.000.000,00 − akumulasi 5.371.166.666,67 + AdP 0,00; hak guna 393.356.720,72; liabilitas sewa 393.207.586,83; pinjaman kredit investasi 3.450.000.000,00, rekening koran 347.142.458,69
- Jumlah aset **21.619.704.137,40** = liabilitas 9.780.086.802,12 + ekuitas 11.839.617.335,28 (modal 6.000.000.000,00, saldo laba 5.839.617.335,28); selisih 0,00

## 4. Pemeriksaan sendiri
- tb_awal berjumlah 0; neraca pembuka selisih 0.
- 2027-01: neraca 0.000000; kas mutasi 0.000000; kas langsung 0.000000; pool habis (alokasi + menganggur) 0.000000; bagian kegiatan habis 0.000000; upah langsung habis 0.000000; saldo bahan = stok × rata-rata 0.000000
- 2027-02: neraca 0.000000; kas mutasi 0.000000; kas langsung 0.000000; pool habis (alokasi + menganggur) 0.000000; bagian kegiatan habis 0.000000; upah langsung habis 0.000000; saldo bahan = stok × rata-rata 0.000000
- 2027-03: neraca 0.000000; kas mutasi 0.000000; kas langsung 0.000000; pool habis (alokasi + menganggur) 0.000000; bagian kegiatan habis 0.000000; upah langsung habis 0.000000; saldo bahan = stok × rata-rata 0.000000

## 5. Ringkasan pos laporan (dibulatkan)
| Pos | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| L1.13.PPH_YTD | 61.399.598 | 99.843.913 | 203.242.582 |
| L1.13.PPH | 61.399.598 | 38.444.315 | 103.398.668 |
| L1.13.PAJAK_TANGGUHAN | 0 | 0 | 0 |
| L1.13.UTANG_PPH | 36.399.598 | 49.843.913 | 128.242.582 |
| L1.13.PPH_FINAL | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | 550.273.295 | 477.363.376 | 679.065.345 |
| L1.13.DASAR_BELI_LAIN | 893.431.635 | 908.861.094 | 1.054.587.903 |
| L1.13.PPN_MASUKAN | 401.495.510 | 479.407.531 | 415.958.488 |
| L1.13.SETOR_PPN | 160.000.000 | 148.777.784 | 0 |
| L1.13.SALDO_PPN | 148.777.784 | -2.044.155 | 261.062.702 |
| L1.13.OCI_UKUR_ULANG | 0 | 0 | 0 |
| L1.13.OCI_LINDUNG | 0 | 0 | 0 |
| L1.13.OCI | 0 | 0 | 0 |
| L1.13.AKUM_OCI | 0 | 0 | 0 |
| L1.13.MODAL | 6.000.000.000 | 6.000.000.000 | 6.000.000.000 |
| L1.13.SALDO_LABA | 5.946.719.484 | 6.078.022.056 | 5.839.617.335 |
| L1.15.PENDAPATAN | 5.589.752.801 | 4.846.846.864 | 6.871.330.417 |
| L1.15.HPP | 4.764.676.207 | 4.136.710.323 | 5.813.068.052 |
| L1.15.LABA_KOTOR | 825.076.594 | 710.136.541 | 1.058.262.364 |
| L1.15.BEBAN_JUAL | 281.674.419 | 268.362.207 | 334.934.760 |
| L1.15.BEBAN_UMUM | 242.613.092 | 242.785.780 | 242.959.159 |
| L1.15.LAIN | 0 | 2.500.000 | 20.000.000 |
| L1.15.EBIT | 300.789.082 | 201.488.554 | 500.368.445 |
| L1.15.PENY_TOTAL | 96.000.000 | 123.463.184 | 119.463.184 |
| L1.15.EBITDA | 396.789.082 | 324.951.738 | 619.831.629 |
| L1.15.KEUANGAN | 26.700.000 | 31.741.667 | 35.374.498 |
| L1.15.LSP | 274.089.082 | 169.746.887 | 464.993.948 |
| L1.15.LABA_BERSIH | 212.689.484 | 131.302.572 | 361.595.279 |
| L1.15.LABA_KOMPREHENSIF | 212.689.484 | 131.302.572 | 361.595.279 |
| L1.15.KAS | 3.018.976.341 | 3.651.803.505 | 800.000.000 |
| L1.15.MK_ASET | 13.314.444.948 | 14.374.164.705 | 16.325.514.083 |
| L1.15.MK_LIAB | 5.124.701.805 | 6.932.482.969 | 5.589.736.757 |
| L1.15.TOTAL_ASET | 20.621.421.290 | 22.919.621.448 | 21.619.704.137 |
| L1.15.TOTAL_LIAB | 8.674.701.805 | 10.841.599.392 | 9.780.086.802 |
| L1.15.EKUITAS | 11.946.719.484 | 12.078.022.056 | 11.839.617.335 |
| L1.15.AK_OPERASI | 668.976.341 | 1.002.827.164 | -2.833.037.128 |
| L1.15.AK_INVESTASI | -700.000.000 | -300.000.000 | 300.000.000 |
| L1.15.AK_PENDANAAN_DASAR | 550.000.000 | -70.000.000 | -665.908.836 |
| L1.15.AK_PENDANAAN | 550.000.000 | -70.000.000 | -318.766.377 |
| L1.15.ARUS_KAS_BERSIH | 518.976.341 | 632.827.164 | -2.851.803.505 |

## Akun TB pengurang beban (revisi 11)

BIAYA_DISERAP = biaya konversi yang dibebankan ke produk menurut produksi (bagian O): upah langsung + energi proses + overhead per produk, tanpa bahan dan tanpa kapasitas menganggur. Kredit, kumulatif sejak Januari. KAPITALISASI_BIAYA nol (K-17), tidak ditulis sebagai baris. Akun biaya pabrik menurut sifat, HPP, IDLE, akun SDM, PENY, dan PENY_ROU tetap tidak ditulis di `kunci.csv`; nilainya dihitung di skrip hanya untuk kontrol.

| Komponen | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| Upah langsung per produk (K-33) | 749.703.928,86 | 746.752.932,14 | 817.531.314,96 |
| Energi proses (K-28) | 344.337.271,15 | 356.843.279,67 | 431.087.489,93 |
| Overhead per produk (K-32, K-29a) | 809.062.201,25 | 886.239.406,20 | 944.024.003,96 |
| Biaya diserap bulan ini | 1.903.103.401,25 | 1.989.835.618,02 | 2.192.642.808,85 |
| **Saldo AKUN:BIAYA_DISERAP** | -1.903.103.401,25 | -3.892.939.019,26 | -6.085.581.828,12 |

Kontrol TB (kumulatif; semua selisih tepat nol pada pecahan penuh):

- 2027-01: jumlah akun neraca 0,00; jumlah akun laba rugi -173.002.665,92 = − laba bersih 212.689.484,28 + IDLE 39.686.818,36; biaya diserap = SDM pabrik + penyusutan pabrik + OVH + energi − IDLE = 1.903.103.401,25; HPP 4.724.989.388,99 = bahan dipakai 2.802.587.547,99 + diserap 1.903.103.401,25 − kenaikan BDP dan barang jadi -19.298.439,76.
- 2027-02: jumlah akun neraca 0,00; jumlah akun laba rugi -304.305.237,76 = − laba bersih 343.992.056,12 + IDLE 39.686.818,36; biaya diserap = SDM pabrik + penyusutan pabrik + OVH + energi − IDLE = 3.892.939.019,26; HPP 8.861.699.712,01 = bahan dipakai 5.715.519.688,35 + diserap 3.892.939.019,26 − kenaikan BDP dan barang jadi 746.758.995,61.
- 2027-03: jumlah akun neraca 0,00; jumlah akun laba rugi -665.900.516,92 = − laba bersih 705.587.335,28 + IDLE 39.686.818,36; biaya diserap = SDM pabrik + penyusutan pabrik + OVH + energi − IDLE = 6.085.581.828,12; HPP 14.674.767.764,35 = bahan dipakai 9.142.008.734,95 + diserap 6.085.581.828,12 − kenaikan BDP dan barang jadi 552.822.798,71.
