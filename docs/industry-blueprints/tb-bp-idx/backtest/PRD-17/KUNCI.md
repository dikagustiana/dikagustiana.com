# KUNCI PRD-17: skenario rekaan pabrik kemasan plastik

Disusun tanpa melihat rumus: bahan hanya `KONTRAK.md`, `PRD-17/KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan `masukan/*.csv` (apa adanya, tidak diubah), ditambah pola hitung lapis umum PRD-03. Hitungan pendamping: `/home/claude/skenario_prd17/kunci/hitung.py` (presisi pecahan penuh; pembulatan hanya di `kunci.csv` ke rupiah dan di `kunci_rinci.csv` ke 6 desimal).

Angka di dokumen ini ditampilkan 2 desimal (pemisah ribuan titik, desimal koma) kecuali disebut lain.

## 1. Cerita bisnis

Pabrik kemasan plastik rekaan dengan tiga produk: **ember dan tutup** (cetak injeksi, 350 g/pcs), **botol dan jeriken** (cetak tiup, 120 g/pcs), dan **kantong film cetak** (ekstrusi film, cetak dan laminasi, potong; 11,5 g/pcs). Enam stasiun berurutan: pencampuran → molding → ekstrusi film → cetak dan laminasi → potong dan kantong → uji dan kemas. Ember dan botol lewat pencampuran, molding, uji dan kemas; kantong lewat semua kecuali molding. Tiga kanal: distributor dan grosir, pabrik pengguna kemasan, ritel modern. Harga jual tidak diisi langsung: premi konversi ditambah harga resin bulan itu × resep resin × porsi diteruskan, sehingga harga ikut naik di Februari (harga pesanan resin 19.300) dan turun sedikit di Maret (19.000).

Horizon Januari–Maret 2027, semua bulan BP, tanpa skenario dan tanpa valas. Molding adalah titik sempit: di Januari utilisasinya di bawah kapasitas normal (ada beban kapasitas menganggur), di Februari dan Maret di atas 100% sehingga satu shift cadangan dibuka (biaya shift melompat). Mesin ekstrusi baru dibangun Januari–Februari dan siap pakai Februari; gudang barang jadi disewa mulai Februari (PSAK 116); kendaraan distribusi dijual Maret dengan laba. THR dibayar Maret dan dividen Rp300 jt dibagi Maret, sehingga kas turun di bawah kas minimum dan rekening koran ditarik.

## 2. Angka masukan dalam bahasa biasa

| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 25 | 1.004000000 | 1.06 |
| 2027-02 | 28 | 5 | 23 | 1.008016000 | 1.06 |
| 2027-03 | 31 | 5 | 26 | 1.012048064 | 1.06 |

Inflasi 0,4% per bulan; kenaikan upah 6% diisi Januari (berlaku penuh sejak Januari).

### Penjualan
| Produk | Kanal | Volume Jan / Feb / Mar (pcs) | Potongan kanal | Klaim | Retur |
|---|---|---|---|---|---|
| ember dan tutup | distributor dan grosir | 44.000 / 35.000 / 58.000 | 6% | 0% | 1% |
| ember dan tutup | pabrik pengguna kemasan | 17.600 / 14.000 / 23.200 | 2% | 0% | 0.5% |
| ember dan tutup | ritel modern | 26.400 / 21.000 / 34.800 | 10% | 0% | 2% |
| botol dan jeriken | distributor dan grosir | 60.000 / 51.000 / 75.000 | 6% | 0% | 1% |
| botol dan jeriken | pabrik pengguna kemasan | 120.000 / 102.000 / 150.000 | 2% | 0.5% | 0.5% |
| botol dan jeriken | ritel modern | 20.000 / 17.000 / 25.000 | 10% | 0% | 2% |
| kantong film cetak | distributor dan grosir | 360.000 / 300.000 / 390.000 | 6% | 0% | 1% |
| kantong film cetak | pabrik pengguna kemasan | 600.000 / 500.000 / 650.000 | 2% | 0.5% | 0.5% |
| kantong film cetak | ritel modern | 240.000 / 200.000 / 260.000 | 10% | 0% | 2% |

| Produk | Premi konversi | Porsi diteruskan | Gram/pcs | Porsi resin | Porsi masterbatch | Afal dijual | Harga afal | Hari stok FG | Hari BDP | Regrind | Luas m² |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ember dan tutup | 5.400 | 1 | 350 | 97% | 3% | 40% | 1.800 | 15 | 1 | 8% | 400 |
| botol dan jeriken | 2.300 | 0.8 | 120 | 98% | 2% | 30% | 600 | 10 | 1 | 5% | 250 |
| kantong film cetak | 600 | 1 | 11.5 | 99% | 1% | 50% | 60 | 12 | 2 | 3% | 350 |

Kantong juga memakai tinta 0,0004 kg, perekat 0,00015 kg, dan film laminasi 0,12 m² per pcs (basis PROSES: unit keluar cetak dan laminasi).

### Stasiun
| Stasiun | Golongan | Basis upah | Lini | Shift | Jam/shift | Henti lain | Setup jam × kali | Tarif borongan |
|---|---|---|---|---|---|---|---|---|
| pencampuran | LAIN | BULANAN | 1 | 2 | 7.5 | 5% | 0 × 0 | 0 |
| molding | SIKLUS | BULANAN | 3 | 2 | 7.5 | 6% | 3 × 20 | 0 |
| ekstrusi film | LAIN | BULANAN | 1 | 2 | 7.5 | 5% | 2 × 6 | 0 |
| cetak dan laminasi | LAIN | BULANAN | 1 | 2 | 7.5 | 6% | 4 × 12 | 0 |
| potong dan kantong | LAIN | BORONG | 2 | 2 | 7.5 | 5% | 1 × 8 | 20 |
| uji dan kemas | LAIN | BORONG | 1 | 2 | 7.5 | 4% | 0 × 0 | 14 |

| Produk | Stasiun | Lewat | Reject | Jam mesin/unit masuk | Jam orang/unit masuk |
|---|---|---|---|---|---|
| ember dan tutup | pencampuran | ya | 0% | 0.0002 | 0.0008 |
| ember dan tutup | molding | ya | 3% | 0.00625 | 0.006 |
| ember dan tutup | ekstrusi film | tidak | 0% | 0 | 0 |
| ember dan tutup | cetak dan laminasi | tidak | 0% | 0 | 0 |
| ember dan tutup | potong dan kantong | tidak | 0% | 0 | 0 |
| ember dan tutup | uji dan kemas | ya | 1% | 1.2e-05 | 0.003 |
| botol dan jeriken | pencampuran | ya | 0% | 8e-05 | 0.0003 |
| botol dan jeriken | molding | ya | 4% | 0.001375 | 0.003 |
| botol dan jeriken | ekstrusi film | tidak | 0% | 0 | 0 |
| botol dan jeriken | cetak dan laminasi | tidak | 0% | 0 | 0 |
| botol dan jeriken | potong dan kantong | tidak | 0% | 0 | 0 |
| botol dan jeriken | uji dan kemas | ya | 1% | 8e-06 | 0.0015 |
| kantong film cetak | pencampuran | ya | 0% | 6e-06 | 2e-05 |
| kantong film cetak | molding | tidak | 0% | 0 | 0 |
| kantong film cetak | ekstrusi film | ya | 3% | 8e-05 | 0.0003 |
| kantong film cetak | cetak dan laminasi | ya | 4% | 9e-05 | 0.0005 |
| kantong film cetak | potong dan kantong | ya | 3% | 0.00011 | 0.0009 |
| kantong film cetak | uji dan kemas | ya | 1% | 5e-06 | 0.0006 |

Jam mesin molding = waktu siklus ÷ cavity aktif: ember 0,0125 ÷ 2 = 0,00625; botol 0,0055 ÷ 4 = 0,001375; kantong cavity kosong → 0. Shift cadangan molding 1, biaya Rp42 jt per shift per bulan (harga Des 2026, × indeks upah). Utilisasi normal 85%.

### Bahan
| Bahan | Kelompok | Basis | Harga PO Jan/Feb/Mar | Potongan lot | Angkut | Susut terima | Hari stok | Selisih pakai | Stok awal | Nilai awal |
|---|---|---|---|---|---|---|---|---|---|---|
| resin | CAMPURAN | MASUK | 18.500 / 19.300 / 19.000 | 0.5% | 250 | 0.3% | 15 | 1% | 36.000 | 673.200.000 |
| masterbatch | CAMPURAN | MASUK | 45.000 / 45.000 / 45.000 | 1% | 400 | 0% | 30 | 2% | 1.000 | 45.400.000 |
| tinta cetak | PENOLONG | PROSES | 85.000 / 85.000 / 85.000 | 0% | 600 | 0.5% | 25 | 3% | 420 | 35.910.000 |
| film laminasi | LAMINASI | PROSES | 900 / 900 / 900 | 1% | 10 | 2% | 30 | 2% | 155.000 | 143.375.000 |
| perekat | PENOLONG | PROSES | 42.000 / 42.000 / 42.000 | 0% | 500 | 0.5% | 30 | 3% | 165 | 7.045.500 |

Energi: listrik Rp1.450/kWh, gas Rp6.500/satuan (harga Des 2026, × indeks inflasi); pemakaian per unit keluar per stasiun menurut `isian.csv`.

### Overhead, SDM, lapis umum
- Pool dasar per bulan (× indeks inflasi): listrik 35 jt, air 12 jt, pemeliharaan mesin 30 jt, pemeliharaan bangunan 8 jt, rumah tangga 6 jt, mutu 10 jt, asuransi 5 jt. Tarif per jam mesin: listrik 25.000, air 3.000, pemeliharaan mesin 15.000. Porsi variabel: listrik 50%, air 40%, pemeliharaan mesin 30%.
- SDM: LANGSUNG 30 orang (4,3 jt + 0,4 jt, lembur 10%), TIDAK_LANGSUNG 10 (4,0 + 0,3, lembur 5%), STAF_PABRIK 6 (7,5 + 1,0), JUAL 8 (5,5 + 1,2), UMUM 7 (8,5 + 2,0). THR dan bonus faktor 1; THR dibayar bulan 3, bonus bulan 12. BPJS: Kes 4% (batas 12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10 jt). Gaji belum dibayar 5 hari, BPJS 10 hari. Imbalan kerja 6 jt/bulan; pesangon 9 jt di Februari.
- Beban umum dasar: sewa kantor 9 jt, jasa profesional 15 jt, ATK 2 jt (× indeks inflasi). Kirim per pcs: distributor 30, pabrik 45, ritel 40. Komisi distributor 1%. Promosi 20 jt × indeks inflasi. Listing ritel 8 jt/bulan. DSO: 30/45/60; cadangan 1%/1%/2%. DPO bahan 30, lain 20, akrual 5 hari.
- Aset: mesin injeksi dan tiup (2,4 M, 120 bln, sejak 2021-01), cetakan dan silinder cetak (900 jt, 60 bln, sejak 2024-01), mesin ekstrusi baru (capex 400 jt Jan + 200 jt Feb, siap Feb, umur 96, sisa 40 jt), kendaraan distribusi (360 jt, 96 bln, sisa 72 jt, sejak 2023-01; dijual Maret 230 jt), peralatan kantor (48 jt, 36 bln, sejak 2025-07).
- Sewa gudang barang jadi (PABRIK): mulai Feb, 24 bulan, 15 jt di muka tiap bulan, diskonto 12%/tahun. Prepaid: saldo awal 12 jt, bayar 24 jt Januari, masa 12 bulan.
- Kredit investasi: saldo 1,5 M, cair 300 jt Jan, angsuran 25 jt/bulan, bunga 11%. Rekening koran: plafon 1 M, bunga 14%, saldo 0. Kas minimum 400 jt.
- PPN 11%, porsi kena PPN semua kanal 1, porsi PPN masukan 90%. PPh 22%, koreksi +3 jt/bulan, PPh 25 12 jt/bulan. Pendapatan bunga 0,4 jt/bulan. Lain-lain Februari +1,5 jt. Dividen Maret 300 jt.

### Saldo pembuka 31 Des 2026 (`tb_awal.csv`)
| Akun | Nilai |
|---|---|
| KAS | 1.200.000.000 |
| PIUTANG | 4.300.000.000 |
| CKPN | -55.500.000 |
| PREPAID | 12.000.000 |
| PERS_BAHAN | 904.930.500 |
| PERS_WIP | 91.000.000 |
| PERS_JADI | 847.700.000 |
| ASET_TETAP | 3.708.000.000 |
| AKUM | -2.148.000.000 |
| UTANG_USAHA | -1.600.000.000 |
| UTANG_LAIN | -270.000.000 |
| AKRUAL | -16.000.000 |
| UTANG_THR | -271.500.000 |
| UTANG_GAJI | -58.300.000 |
| UTANG_BPJS | -36.300.000 |
| LIAB_IMBALAN | -260.000.000 |
| UTANG_PPN | -90.000.000 |
| UTANG_BANK | -1.500.000.000 |
| MODAL | -3.000.000.000 |
| SALDO_LABA | -1.758.030.500 |
| Jumlah | 0 |

Neraca pembuka: aset 8.860.130.500,00 = liabilitas 4.102.100.000,00 + ekuitas 4.758.030.500,00. Aset modal kerja pembuka 6.100.130.500,00; liabilitas modal kerja pembuka 2.602.100.000,00.

## 3. Januari 2027 (2027-01)

### 3.1 Harga jual terikat resin (K-10a, K-26)
Harga landed resin = (18.500 × (1 − 0,005) + 250) ÷ (1 − 0,003) = **18.713,640923**. Harga landed bahan lain: masterbatch 44.950,000000; tinta cetak 86.030,150754; film laminasi 919,387755; perekat 42.713,567839.
- ember dan tutup: resep resin = 350 × 0.97 ÷ 1.000 = 0.3395 kg; harga = 5.400 + 1 × 18.713,640923 × 0.3395 = **11.753,281093**/pcs.
- botol dan jeriken: resep resin = 120 × 0.98 ÷ 1.000 = 0.1176 kg; harga = 2.300 + 0.8 × 18.713,640923 × 0.1176 = **4.060,579338**/pcs.
- kantong film cetak: resep resin = 11.5 × 0.99 ÷ 1.000 = 0.011385 kg; harga = 600 + 1 × 18.713,640923 × 0.011385 = **813,054802**/pcs.

### 3.2 Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| ember dan tutup | distributor dan grosir | 44.000 × 11.753,2811 = 517.144.368,10 | 31.028.662,09 | 0,00 | 4.861.157,06 | 481.254.548,96 |
| ember dan tutup | pabrik pengguna kemasan | 17.600 × 11.753,2811 = 206.857.747,24 | 4.137.154,94 | 0,00 | 1.013.602,96 | 201.706.989,34 |
| ember dan tutup | ritel modern | 26.400 × 11.753,2811 = 310.286.620,86 | 31.028.662,09 | 0,00 | 5.585.159,18 | 273.672.799,60 |
| botol dan jeriken | distributor dan grosir | 60.000 × 4.060,5793 = 243.634.760,28 | 14.618.085,62 | 0,00 | 2.290.166,75 | 226.726.507,92 |
| botol dan jeriken | pabrik pengguna kemasan | 120.000 × 4.060,5793 = 487.269.520,56 | 9.745.390,41 | 2.436.347,60 | 2.387.620,65 | 472.700.161,90 |
| botol dan jeriken | ritel modern | 20.000 × 4.060,5793 = 81.211.586,76 | 8.121.158,68 | 0,00 | 1.461.808,56 | 71.628.619,52 |
| kantong film cetak | distributor dan grosir | 360.000 × 813,0548 = 292.699.728,69 | 17.561.983,72 | 0,00 | 2.751.377,45 | 272.386.367,52 |
| kantong film cetak | pabrik pengguna kemasan | 600.000 × 813,0548 = 487.832.881,14 | 9.756.657,62 | 2.439.164,41 | 2.390.381,12 | 473.246.678,00 |
| kantong film cetak | ritel modern | 240.000 × 813,0548 = 195.133.152,46 | 19.513.315,25 | 0,00 | 3.512.396,74 | 172.107.440,47 |
Retur = persen retur × (kotor − potongan). Afal: ember dan tutup = reject 3.384,6479 × 40% × 1.800 = 2.436.946,52; botol dan jeriken = reject 10.063,9731 × 30% × 600 = 1.811.515,15; kantong film cetak = reject 135.677,2656 × 50% × 60 = 4.070.317,97.
Pendapatan bersih = neto 2.645.430.113,21 + afal 8.318.779,64 = **2.653.748.892,85**.

### 3.3 Rencana produksi dan alur unit (K-23, K-21a)
- **ember dan tutup**: jual 88.000; target stok = 70.000 × 15 ÷ 31 = 33.870,9677; produksi = 88.000 + 33.870,9677 − stok awal 40.000,0000 = **81.870,9677**; stok akhir 33.870,9677. Unit masuk/keluar: pencampuran 85.255,6157/85.255,6157; molding 85.255,6157/82.697,9472; uji dan kemas 82.697,9472/81.870,9677. Input produksi 85.255,6157; reject total 3.384,6479.
- **botol dan jeriken**: jual 200.000; target stok = 170.000 × 10 ÷ 31 = 54.838,7097; produksi = 200.000 + 54.838,7097 − stok awal 62.000,0000 = **192.838,7097**; stok akhir 54.838,7097. Unit masuk/keluar: pencampuran 202.902,6827/202.902,6827; molding 202.902,6827/194.786,5754; uji dan kemas 194.786,5754/192.838,7097. Input produksi 202.902,6827; reject total 10.063,9731.
- **kantong film cetak**: jual 1.200.000; target stok = 1.000.000 × 12 ÷ 31 = 387.096,7742; produksi = 1.200.000 + 387.096,7742 − stok awal 440.000,0000 = **1.147.096,7742**; stok akhir 387.096,7742. Unit masuk/keluar: pencampuran 1.282.774,0398/1.282.774,0398; ekstrusi film 1.282.774,0398/1.244.290,8186; cetak dan laminasi 1.244.290,8186/1.194.519,1859; potong dan kantong 1.194.519,1859/1.158.683,6103; uji dan kemas 1.158.683,6103/1.147.096,7742. Input produksi 1.282.774,0398; reject total 135.677,2656.

### 3.4 Kapasitas, jam, utilisasi, shift (K-20, K-22, K-22a, K-31)
| Stasiun | Jam kotor | Henti total | Jam tersedia | Jam mesin | Utilisasi | Jam 1 shift | Kurang | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|---|---|
| pencampuran | 375,00 | 5% | 356,2500 | 40,9800 | 11.5032% | 178,1250 | 0,0000 | 0 | 0,00 |
| molding | 1.125,00 | 11.3333% | 997,5000 | 811,8388 | 81.3873% | 498,7500 | 0,0000 | 0 | 0,00 |
| ekstrusi film | 375,00 | 8.2% | 344,2500 | 102,6219 | 29.8103% | 172,1250 | 0,0000 | 0 | 0,00 |
| cetak dan laminasi | 375,00 | 18.8% | 304,5000 | 111,9862 | 36.7771% | 152,2500 | 0,0000 | 0 | 0,00 |
| potong dan kantong | 750,00 | 6.06667% | 704,5000 | 131,3971 | 18.6511% | 352,2500 | 0,0000 | 0 | 0,00 |
| uji dan kemas | 375,00 | 4% | 360,0000 | 8,3441 | 2.3178% | 180,0000 | 0,0000 | 0 | 0,00 |
Jam kotor = 25 hari × shift × jam/shift × lini; henti = henti lain + setup jam × kali ÷ jam kotor; tersedia = kotor × (1 − henti). Utilisasi penentu = 81.3873%; faktor serap = min(1; 81.3873% ÷ 85%) = **0.9574982006**. Shift dibuka = min(1; ⌈kurang ÷ jam 1 shift⌉); biaya = shift × 42.000.000 × 1.06.
Jam mesin per produk: ember dan tutup 550,8911; botol dan jeriken 296,7817; kantong film cetak 359,4953 (jumlah 1.207,1681). Jam orang per produk: ember dan tutup 827,8320; botol dan jeriken 961,7587; kantong film cetak 2.802,9105 (jumlah 4.592,5013).

### 3.5 Bahan (K-24..K-27)
- ember dan tutup: resin = input 85.255,6157 × 0.3395 × (1 − 0.08) × 1.01 = 26.895,0264; masterbatch = input 85.255,6157 × 0.0105 × (1 − 0.08) × 1.02 = 840,0406.
- botol dan jeriken: resin = input 202.902,6827 × 0.1176 × (1 − 0.05) × 1.01 = 22.894,9706; masterbatch = input 202.902,6827 × 0.0024 × (1 − 0.05) × 1.02 = 471,8705.
- kantong film cetak: resin = input 1.282.774,0398 × 0.011385 × (1 − 0.03) × 1.01 = 14.307,9135; masterbatch = input 1.282.774,0398 × 0.000115 × (1 − 0.03) × 1.02 = 145,9553; tinta cetak = keluar cetak 1.194.519,1859 × 0.0004 × 1.03 = 492,1419; film laminasi = keluar cetak 1.194.519,1859 × 0.12 × 1.02 = 146.209,1484; perekat = keluar cetak 1.194.519,1859 × 0.00015 × 1.03 = 184,5532.
| Bahan | Stok awal | Nilai awal | Pakai | Pakai bln berikut | Target | Beli | Harga | Beli Rp | Harga rata | Pakai Rp | Stok akhir | Nilai akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| resin | 36.000,0000 | 673.200.000,00 | 64.097,9105 | 71.150,1528 | 34.427,4933 | 62.525,4038 | 18.713,6409 | 1.170.077.954,82 | 18.708,6567 | 1.199.185.801,66 | 34.427,4933 | 644.092.153,16 |
| masterbatch | 1.000,0000 | 45.400.000,00 | 1.457,8664 | 1.657,4740 | 1.604,0071 | 2.061,8735 | 44.950,0000 | 92.681.214,18 | 45.096,9688 | 65.745.356,72 | 1.604,0071 | 72.335.857,46 |
| tinta cetak | 420,0000 | 35.910.000,00 | 492,1419 | 501,9879 | 404,8290 | 476,9709 | 86.030,1508 | 41.033.875,08 | 85.781,9116 | 42.216.873,34 | 404,8290 | 34.727.001,75 |
| film laminasi | 155.000,0000 | 143.375.000,00 | 146.209,1484 | 149.134,2711 | 144.323,4882 | 135.532,6365 | 919,3878 | 124.607.046,44 | 922,3819 | 134.860.672,63 | 144.323,4882 | 133.121.373,81 |
| perekat | 165,0000 | 7.045.500,00 | 184,5532 | 188,2455 | 182,1730 | 201,7262 | 42.713,5678 | 8.616.447,64 | 42.707,4633 | 7.881.799,62 | 182,1730 | 7.780.148,01 |
Target = pakai bulan berikut × hari stok ÷ 31; beli = pakai + target − stok awal; harga rata = (nilai awal + beli Rp) ÷ (stok awal + beli). Pembelian bahan total **1.437.016.538,16**; persediaan bahan akhir **892.056.534,19**.

### 3.6 Energi proses (K-28)
- ember dan tutup: pencampuran/listrik 85.255,6157 × 0.01 × 1.450 × 1.004000000 = 1.241.151,25 + molding/listrik 82.697,9472 × 0.35 × 1.450 × 1.004000000 = 42.137.085,04 + uji dan kemas/listrik 81.870,9677 × 0.004 × 1.450 × 1.004000000 = 476.751,02 → **43.854.987,32**.
- botol dan jeriken: pencampuran/listrik 202.902,6827 × 0.004 × 1.450 × 1.004000000 = 1.181.542,90 + molding/listrik 194.786,5754 × 0.12 × 1.450 × 1.004000000 = 34.028.435,58 + uji dan kemas/listrik 192.838,7097 × 0.002 × 1.450 × 1.004000000 = 561.469,19 → **35.771.447,67**.
- kantong film cetak: pencampuran/listrik 1.282.774,0398 × 0.0004 × 1.450 × 1.004000000 = 746.984,98 + ekstrusi film/listrik 1.244.290,8186 × 0.012 × 1.450 × 1.004000000 = 21.737.262,88 + cetak dan laminasi/listrik 1.194.519,1859 × 0.003 × 1.450 × 1.004000000 = 5.216.943,09 + cetak dan laminasi/gas 1.194.519,1859 × 0.0008 × 6.500 × 1.004000000 = 6.236.345,77 + potong dan kantong/listrik 1.158.683,6103 × 0.002 × 1.450 × 1.004000000 = 3.373.623,20 + uji dan kemas/listrik 1.147.096,7742 × 0.0002 × 1.450 × 1.004000000 = 333.988,70 → **37.645.148,62**.

### 3.7 SDM (K-50..K-58)
| Kelompok | Dasar upah | Gaji+lembur | Upah harian/borongan | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | THR dibayar | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.982.000,00 | 164.406.000,00 | 45.663.700,28 | 12.455.000,00 | 12.455.000,00 | 15.304.704,00 | 250.284.404,28 | 33.882.209,72 | 4.937.001,29 | 0,00 | 118.255.000,00 | 12.455.000,00 |
| TIDAK_LANGSUNG | 4.558.000,00 | 47.859.000,00 | 0,00 | 3.798.333,33 | 3.798.333,33 | 4.667.392,00 | 60.123.058,67 | 7.719.193,55 | 1.505.610,32 | 0,00 | 35.998.333,33 | 3.798.333,33 |
| STAF_PABRIK | 9.010.000,00 | 54.060.000,00 | 0,00 | 4.505.000,00 | 4.505.000,00 | 5.535.744,00 | 68.605.744,00 | 8.719.354,84 | 1.785.723,87 | 0,00 | 42.705.000,00 | 4.505.000,00 |
| JUAL | 7.102.000,00 | 56.816.000,00 | 0,00 | 4.734.666,67 | 4.734.666,67 | 5.817.958,40 | 72.103.291,73 | 9.163.870,97 | 1.876.760,77 | 0,00 | 44.934.666,67 | 4.734.666,67 |
| UMUM | 11.130.000,00 | 77.910.000,00 | 0,00 | 6.492.500,00 | 6.492.500,00 | 7.819.784,00 | 98.714.784,00 | 12.566.129,03 | 2.522.510,97 | 0,00 | 61.592.500,00 | 6.492.500,00 |
Upah harian dan borongan LANGSUNG = borongan engine 45.663.700,28 (unit keluar potong × 20 + unit keluar uji dan kemas × 14, × 1.06) + biaya shift 0,00 = 45.663.700,28. Utang gaji = (gaji + upah harian) × 5 ÷ 31; utang BPJS = BPJS × 10 ÷ 31.

### 3.8 Overhead dan kapasitas menganggur (K-29..K-32)
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Menganggur |
|---|---|---|---|---|---|
| SDM tidak langsung | 60.123.058,67 | 0,00 | 60.123.058,67 | 57.567.720,49 | 2.555.338,18 |
| staf pabrik | 68.605.744,00 | 0,00 | 68.605.744,00 | 65.689.876,43 | 2.915.867,57 |
| penyusutan pabrik | 35.000.000,00 | 0,00 | 35.000.000,00 | 33.512.437,02 | 1.487.562,98 |
| listrik pabrik | 35.140.000,00 | 17.570.000,00 | 17.570.000,00 | 16.823.243,38 | 746.756,62 |
| air dan utilitas | 12.048.000,00 | 4.819.200,00 | 7.228.800,00 | 6.921.562,99 | 307.237,01 |
| pemeliharaan mesin | 30.120.000,00 | 9.036.000,00 | 21.084.000,00 | 20.187.892,06 | 896.107,94 |
| pemeliharaan bangunan | 8.032.000,00 | 0,00 | 8.032.000,00 | 7.690.625,55 | 341.374,45 |
| rumah tangga pabrik | 6.024.000,00 | 0,00 | 6.024.000,00 | 5.767.969,16 | 256.030,84 |
| mutu dan sanitasi | 10.040.000,00 | 0,00 | 10.040.000,00 | 9.613.281,93 | 426.718,07 |
| asuransi pabrik | 5.020.000,00 | 0,00 | 5.020.000,00 | 4.806.640,97 | 213.359,03 |
Pool 1 = biaya SDM TIDAK_LANGSUNG; pool 2 = STAF_PABRIK; pool 3 = penyusutan aset PABRIK 35.000.000,00 + aset hak guna 0,00. Beban kapasitas menganggur = **10.146.352,69**.
Bagian mengikuti kegiatan = tarif × jam mesin total 1.207,1681 × 1.004000000: listrik pabrik 30.299.918,36; air dan utilitas 3.635.990,20; pemeliharaan mesin 18.179.951,02; dibagi menurut porsi jam mesin: ember dan tutup 23.783.070,42; botol dan jeriken 12.812.659,38; kantong film cetak 15.520.129,78.

### 3.9 Upah langsung, biaya produksi, WIP, barang jadi (K-33..K-35)
Biaya SDM LANGSUNG 250.284.404,28; sisa (butir 3) = 250.284.404,28 − borongan 45.663.700,28 − shift 0,00 = 204.620.704,00, dibagi menurut jam orang.
| Produk | Borongan | Shift | Sisa | Upah langsung | Bahan | Energi | Overhead | Biaya produksi | WIP awal | WIP akhir | Selesai | FG awal | Biaya/unit | HPP | FG akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ember dan tutup | 1.214.965,16 | 0,00 | 36.884.382,19 | 38.099.347,35 | 541.053.101,77 | 43.854.987,32 | 102.547.164,00 | 725.554.600,44 | 24.000.000,00 | 23.404.987,11 | 726.149.613,33 | 362.000.000,00 | 8.928,7025 | 785.725.819,26 | 302.423.794,07 |
| botol dan jeriken | 2.861.726,45 | 0,00 | 42.851.538,54 | 45.713.264,99 | 449.614.073,12 | 35.771.447,67 | 71.007.042,42 | 602.105.828,19 | 19.000.000,00 | 19.422.768,65 | 601.683.059,54 | 195.300.000,00 | 3.127,4019 | 625.480.375,84 | 171.502.683,70 |
| kantong film cetak | 41.587.008,67 | 0,00 | 124.884.783,27 | 166.471.791,94 | 459.223.329,08 | 37.645.148,62 | 138.568.103,14 | 801.908.372,78 | 48.000.000,00 | 51.736.024,05 | 798.172.348,73 | 290.400.000,00 | 685,8891 | 823.066.897,82 | 265.505.450,91 |
WIP akhir = biaya produksi × hari BDP ÷ 31; biaya/unit = (FG awal + selesai) ÷ (stok awal + produksi); HPP = volume jual × biaya/unit.
Beban pokok penjualan = Σ HPP 2.234.273.092,92 + menganggur 10.146.352,69 = **2.244.419.445,61**.

### 3.10 Beban penjualan, umum, lain-lain, keuangan, pajak
- Pengiriman = 464.000 × 30 + 737.600 × 45 + 286.400 × 40 = 58.568.000,00; komisi = neto distributor 980.367.424,39 × 1% = 9.803.674,24; promosi = 20.000.000 × 1.004000000 = 20.080.000,00; listing 8.000.000,00; SDM JUAL 72.103.291,73; penyusutan JUAL 3.000.000,00; beban kerugian piutang = 51.254.969,06 − 55.500.000,00 = -4.245.030,94. **Beban penjualan = 167.309.935,04**.
- Beban umum tunai 26.104.000,00 (14 pos × indeks) + SDM UMUM 98.714.784,00 + penyusutan UMUM 1.333.333,33 + imbalan 6.000.000,00 + amortisasi prepaid 3.000.000,00 = **135.152.117,33**.
- Lain-lain = laba pelepasan 0,00 + input 0,00 = 0,00. Laba usaha = 2.653.748.892,85 − 2.244.419.445,61 − 167.309.935,04 − 135.152.117,33 + 0,00 = **106.867.394,86**.
- Penyusutan total = aset tetap 39.333.333,33 + hak guna 0,00 = 39.333.333,33; EBITDA = 146.200.728,20.
- Beban keuangan = bunga kredit investasi 1.500.000.000,00 × 0.11 ÷ 12 = 13.750.000,00 + rekening koran 0,00 × 0.14 ÷ 12 = 0,00 + bunga sewa 0,00 − pendapatan bunga 400.000,00 = 13.350.000,00. Laba sebelum pajak = **93.517.394,86**.
- PPh: PKP kumulatif = 96.517.394,86; PPh tahun berjalan = 22% × 96.517.394,86 = 21.233.826,87; beban bulan ini = 21.233.826,87. Laba bersih = **72.283.567,99**. Utang PPh = 0,00 + 21.233.826,87 − PPh 25 12.000.000,00 = 9.233.826,87.
- PPN keluaran = (neto 2.645.430.113,21 + afal 8.318.779,64) × 11% = 291.912.378,21. Dasar non-bahan = beban umum tunai 26.104.000,00 + overhead pabrik tunai 158.539.859,58 + energi 117.271.583,61 + kirim 58.568.000,00 + promosi 20.080.000,00 + listing 8.000.000,00 = 388.563.443,18. PPN masukan = (bahan 1.437.016.538,16 + non-bahan 388.563.443,18 + capex 400.000.000,00) × 11% × 90% = 220.332.418,15. Setoran = 90.000.000,00. Saldo PPN = 90.000.000,00 + 291.912.378,21 − 220.332.418,15 − 90.000.000,00 = **71.579.960,06**.

### 3.11 Modal kerja, aset tetap, sewa, neraca, arus kas
- Piutang: distributor dan grosir 980.367.424,39 × 1,11 × 30 ÷ 31 = 1.053.104.362,33 (cadangan 10.531.043,62); pabrik pengguna kemasan 1.147.653.829,23 × 1,11 × 45 ÷ 31 = 1.849.203.508,71 (cadangan 18.492.035,09); ritel modern 517.408.859,59 × 1,11 × 60 ÷ 31 = 1.111.594.517,70 (cadangan 22.231.890,35).
- Utang bahan = 1.437.016.538,16 × 1,099 × 30 ÷ 31 = 1.528.336.621,40; utang lain = 388.563.443,18 × 1,099 × 20 ÷ 31 = 275.504.015,52; akrual = (26.104.000,00 + 158.539.859,58 + 117.271.583,61) × 5 ÷ 31 = 48.696.039,22; imbalan = 260.000.000,00 + 6.000.000,00 − 0,00 = 266.000.000,00.
- Persediaan = bahan 892.056.534,19 + WIP 94.563.779,81 + jadi 739.431.928,68; prepaid = 12.000.000,00 + 24.000.000,00 − 3.000.000,00 = 33.000.000,00.
- Aset modal kerja = **5.721.699.662,36** (awal 6.100.130.500,00); liabilitas modal kerja = utang bahan + utang lain + akrual + THR 303.485.500,00 + gaji 72.050.758,11 + BPJS 12.627.607,23 + bonus 31.985.500,00 + imbalan + PPh 9.233.826,87 + PPN 71.579.960,06 = **2.619.499.828,41** (awal 2.602.100.000,00).
- Aset tetap: mesin injeksi dan tiup: capex 0,00, pindah 0,00, penyusutan 20.000.000,00, harga 2.400.000.000,00, akum 1.460.000.000,00, AdP 0,00; cetakan dan silinder cetak: capex 0,00, pindah 0,00, penyusutan 15.000.000,00, harga 900.000.000,00, akum 555.000.000,00, AdP 0,00; mesin ekstrusi baru: capex 400.000.000,00, pindah 0,00, penyusutan 0,00, harga 0,00, akum 0,00, AdP 400.000.000,00; kendaraan distribusi: capex 0,00, pindah 0,00, penyusutan 3.000.000,00, harga 360.000.000,00, akum 147.000.000,00, AdP 0,00; peralatan kantor: capex 0,00, pindah 0,00, penyusutan 1.333.333,33, harga 48.000.000,00, akum 25.333.333,33, AdP 0,00.
- Sewa gudang barang jadi: nilai kini awal = 15.000.000 × (1 − 1,01^−24) ÷ 0,01 × 1,01 = 321.837.316,95; tambah 0,00, bunga 0,00, bayar 0,00, liabilitas akhir 0,00; penyusutan hak guna 0,00, aset hak guna akhir 0,00.
- Arus kas operasi = laba bersih 72.283.567,99 + penyusutan 39.333.333,33 − laba pelepasan 0,00 − kenaikan aset MK -378.430.837,64 + kenaikan liabilitas MK 17.399.828,41 = **507.447.567,37**. Investasi = hasil 0,00 − capex 400.000.000,00 = **-400.000.000,00**. Pendanaan sebelum revolver = cair 300.000.000,00 − angsuran 25.000.000,00 − pokok sewa 0,00 − dividen 0,00 = **275.000.000,00**.
- Kas sebelum revolver = 1.200.000.000,00 + 507.447.567,37 + -400.000.000,00 + 275.000.000,00 = 1.582.447.567,37; kas minimum 400.000.000,00 → revolver 0,00. Pendanaan = **275.000.000,00**; arus kas bersih 382.447.567,37; kas akhir **1.582.447.567,37** (cek metode langsung: 1.582.447.567,37).
- Neraca: aset = kas 1.582.447.567,37 + MK 5.721.699.662,36 + nilai buku 1.520.666.666,67 + AdP 400.000.000,00 + hak guna 0,00 = **9.224.813.896,40**; liabilitas = MK 2.619.499.828,41 + pinjaman 1.775.000.000,00 + sewa 0,00 = **4.394.499.828,41**; ekuitas = modal 3.000.000.000,00 + saldo laba (1.758.030.500,00 + 72.283.567,99 − 0,00 = 1.830.314.067,99) = **4.830.314.067,99**; selisih 0,00.

## 4. Februari 2027 (2027-02)

### 4.1 Harga jual terikat resin (K-10a, K-26)
Harga landed resin = (19.300 × (1 − 0,005) + 250) ÷ (1 − 0,003) = **19.512,036108**. Harga landed bahan lain: masterbatch 44.950,000000; tinta cetak 86.030,150754; film laminasi 919,387755; perekat 42.713,567839.
- ember dan tutup: resep resin = 350 × 0.97 ÷ 1.000 = 0.3395 kg; harga = 5.400 + 1 × 19.512,036108 × 0.3395 = **12.024,336259**/pcs.
- botol dan jeriken: resep resin = 120 × 0.98 ÷ 1.000 = 0.1176 kg; harga = 2.300 + 0.8 × 19.512,036108 × 0.1176 = **4.135,692357**/pcs.
- kantong film cetak: resep resin = 11.5 × 0.99 ÷ 1.000 = 0.011385 kg; harga = 600 + 1 × 19.512,036108 × 0.011385 = **822,144531**/pcs.

### 4.2 Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| ember dan tutup | distributor dan grosir | 35.000 × 12.024,3363 = 420.851.769,06 | 25.251.106,14 | 0,00 | 3.956.006,63 | 391.644.656,28 |
| ember dan tutup | pabrik pengguna kemasan | 14.000 × 12.024,3363 = 168.340.707,62 | 3.366.814,15 | 0,00 | 824.869,47 | 164.149.024,00 |
| ember dan tutup | ritel modern | 21.000 × 12.024,3363 = 252.511.061,43 | 25.251.106,14 | 0,00 | 4.545.199,11 | 222.714.756,19 |
| botol dan jeriken | distributor dan grosir | 51.000 × 4.135,6924 = 210.920.310,21 | 12.655.218,61 | 0,00 | 1.982.650,92 | 196.282.440,68 |
| botol dan jeriken | pabrik pengguna kemasan | 102.000 × 4.135,6924 = 421.840.620,42 | 8.436.812,41 | 2.109.203,10 | 2.067.019,04 | 409.227.585,87 |
| botol dan jeriken | ritel modern | 17.000 × 4.135,6924 = 70.306.770,07 | 7.030.677,01 | 0,00 | 1.265.521,86 | 62.010.571,20 |
| kantong film cetak | distributor dan grosir | 300.000 × 822,1445 = 246.643.359,33 | 14.798.601,56 | 0,00 | 2.318.447,58 | 229.526.310,19 |
| kantong film cetak | pabrik pengguna kemasan | 500.000 × 822,1445 = 411.072.265,55 | 8.221.445,31 | 2.055.361,33 | 2.014.254,10 | 398.781.204,81 |
| kantong film cetak | ritel modern | 200.000 × 822,1445 = 164.428.906,22 | 16.442.890,62 | 0,00 | 2.959.720,31 | 145.026.295,28 |
Retur = persen retur × (kotor − potongan). Afal: ember dan tutup = reject 4.062,6825 × 40% × 1.800 = 2.925.131,40; botol dan jeriken = reject 10.669,7932 × 30% × 600 = 1.920.562,77; kantong film cetak = reject 138.391,6830 × 50% × 60 = 4.151.750,49.
Pendapatan bersih = neto 2.219.362.844,51 + afal 8.997.444,66 = **2.228.360.289,17**.

### 4.3 Rencana produksi dan alur unit (K-23, K-21a)
- **ember dan tutup**: jual 70.000; target stok = 116.000 × 15 ÷ 28 = 62.142,8571; produksi = 70.000 + 62.142,8571 − stok awal 33.870,9677 = **98.271,8894**; stok akhir 62.142,8571. Unit masuk/keluar: pencampuran 102.334,5719/102.334,5719; molding 102.334,5719/99.264,5347; uji dan kemas 99.264,5347/98.271,8894. Input produksi 102.334,5719; reject total 4.062,6825.
- **botol dan jeriken**: jual 170.000; target stok = 250.000 × 10 ÷ 28 = 89.285,7143; produksi = 170.000 + 89.285,7143 − stok awal 54.838,7097 = **204.447,0046**; stok akhir 89.285,7143. Unit masuk/keluar: pencampuran 215.116,7978/215.116,7978; molding 215.116,7978/206.512,1259; uji dan kemas 206.512,1259/204.447,0046. Input produksi 215.116,7978; reject total 10.669,7932.
- **kantong film cetak**: jual 1.000.000; target stok = 1.300.000 × 12 ÷ 28 = 557.142,8571; produksi = 1.000.000 + 557.142,8571 − stok awal 387.096,7742 = **1.170.046,0829**; stok akhir 557.142,8571. Unit masuk/keluar: pencampuran 1.308.437,7660/1.308.437,7660; ekstrusi film 1.308.437,7660/1.269.184,6330; cetak dan laminasi 1.269.184,6330/1.218.417,2477; potong dan kantong 1.218.417,2477/1.181.864,7303; uji dan kemas 1.181.864,7303/1.170.046,0829. Input produksi 1.308.437,7660; reject total 138.391,6830.

### 4.4 Kapasitas, jam, utilisasi, shift (K-20, K-22, K-22a, K-31)
| Stasiun | Jam kotor | Henti total | Jam tersedia | Jam mesin | Utilisasi | Jam 1 shift | Kurang | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|---|---|
| pencampuran | 345,00 | 5% | 327,7500 | 45,5269 | 13.8907% | 163,8750 | 0,0000 | 0 | 0,00 |
| molding | 1.035,00 | 11.7971% | 912,9000 | 935,3767 | 102.462% | 456,4500 | 22,4767 | 1 | 44.520.000,00 |
| ekstrusi film | 345,00 | 8.47826% | 315,7500 | 104,6750 | 33.1512% | 157,8750 | 0,0000 | 0 | 0,00 |
| cetak dan laminasi | 345,00 | 19.913% | 276,3000 | 114,2266 | 41.3415% | 138,1500 | 0,0000 | 0 | 0,00 |
| potong dan kantong | 690,00 | 6.15942% | 647,5000 | 134,0259 | 20.699% | 323,7500 | 0,0000 | 0 | 0,00 |
| uji dan kemas | 345,00 | 4% | 331,2000 | 8,7526 | 2.64269% | 165,6000 | 0,0000 | 0 | 0,00 |
Jam kotor = 23 hari × shift × jam/shift × lini; henti = henti lain + setup jam × kali ÷ jam kotor; tersedia = kotor × (1 − henti). Utilisasi penentu = 102.462%; faktor serap = min(1; 102.462% ÷ 85%) = **1.0000000000**. Shift dibuka = min(1; ⌈kurang ÷ jam 1 shift⌉); biaya = shift × 42.000.000 × 1.06.
Jam mesin per produk: ember dan tutup 661,2492; botol dan jeriken 314,6470; kantong film cetak 366,6875 (jumlah 1.342,5837). Jam orang per produk: ember dan tutup 993,6687; botol dan jeriken 1.019,6536; kantong film cetak 2.858,9868 (jumlah 4.872,3091).

### 4.5 Bahan (K-24..K-27)
- ember dan tutup: resin = input 102.334,5719 × 0.3395 × (1 − 0.08) × 1.01 = 32.282,8120; masterbatch = input 102.334,5719 × 0.0105 × (1 − 0.08) × 1.02 = 1.008,3230.
- botol dan jeriken: resin = input 215.116,7978 × 0.1176 × (1 − 0.05) × 1.01 = 24.273,1771; masterbatch = input 215.116,7978 × 0.0024 × (1 − 0.05) × 1.02 = 500,2756.
- kantong film cetak: resin = input 1.308.437,7660 × 0.011385 × (1 − 0.03) × 1.01 = 14.594,1637; masterbatch = input 1.308.437,7660 × 0.000115 × (1 − 0.03) × 1.02 = 148,8754; tinta cetak = keluar cetak 1.218.417,2477 × 0.0004 × 1.03 = 501,9879; film laminasi = keluar cetak 1.218.417,2477 × 0.12 × 1.02 = 149.134,2711; perekat = keluar cetak 1.218.417,2477 × 0.00015 × 1.03 = 188,2455.
| Bahan | Stok awal | Nilai awal | Pakai | Pakai bln berikut | Target | Beli | Harga | Beli Rp | Harga rata | Pakai Rp | Stok akhir | Nilai akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| resin | 34.427,4933 | 644.092.153,16 | 71.150,1528 | 80.329,2413 | 43.033,5221 | 79.756,1817 | 19.512,0361 | 1.556.205.496,69 | 19.269,8094 | 1.371.049.881,75 | 43.033,5221 | 829.247.768,11 |
| masterbatch | 1.604,0071 | 72.335.857,46 | 1.657,4740 | 1.877,6674 | 2.011,7865 | 2.065,2534 | 44.950,0000 | 92.833.140,42 | 45.014,2470 | 74.609.943,45 | 2.011,7865 | 90.559.054,44 |
| tinta cetak | 404,8290 | 34.727.001,75 | 501,9879 | 534,6102 | 477,3305 | 574,4895 | 86.030,1508 | 49.423.417,03 | 85.927,5341 | 43.134.582,90 | 477,3305 | 41.015.835,87 |
| film laminasi | 144.323,4882 | 133.121.373,81 | 149.134,2711 | 158.825,9429 | 170.170,6531 | 174.981,4361 | 919,3878 | 160.875.789,70 | 920,7411 | 137.314.051,11 | 170.170,6531 | 156.683.112,40 |
| perekat | 182,1730 | 7.780.148,01 | 188,2455 | 200,4788 | 214,7987 | 220,8712 | 42.713,5678 | 9.434.195,94 | 42.710,8086 | 8.040.116,02 | 214,7987 | 9.174.227,93 |
Target = pakai bulan berikut × hari stok ÷ 28; beli = pakai + target − stok awal; harga rata = (nilai awal + beli Rp) ÷ (stok awal + beli). Pembelian bahan total **1.868.772.039,78**; persediaan bahan akhir **1.126.679.998,74**.

### 4.6 Energi proses (K-28)
- ember dan tutup: pencampuran/listrik 102.334,5719 × 0.01 × 1.450 × 1.008016000 = 1.495.745,84 + molding/listrik 99.264,5347 × 0.35 × 1.450 × 1.008016000 = 50.780.571,42 + uji dan kemas/listrik 98.271,8894 × 0.004 × 1.450 × 1.008016000 = 574.545,89 → **52.850.863,16**.
- botol dan jeriken: pencampuran/listrik 215.116,7978 × 0.004 × 1.450 × 1.008016000 = 1.257.678,81 + molding/listrik 206.512,1259 × 0.12 × 1.450 × 1.008016000 = 36.221.149,71 + uji dan kemas/listrik 204.447,0046 × 0.002 × 1.450 × 1.008016000 = 597.648,97 → **38.076.477,49**.
- kantong film cetak: pencampuran/listrik 1.308.437,7660 × 0.0004 × 1.450 × 1.008016000 = 764.977,20 + ekstrusi film/listrik 1.269.184,6330 × 0.012 × 1.450 × 1.008016000 = 22.260.836,46 + cetak dan laminasi/listrik 1.218.417,2477 × 0.003 × 1.450 × 1.008016000 = 5.342.600,75 + cetak dan laminasi/gas 1.218.417,2477 × 0.0008 × 6.500 × 1.008016000 = 6.386.557,22 + potong dan kantong/listrik 1.181.864,7303 × 0.002 × 1.450 × 1.008016000 = 3.454.881,82 + uji dan kemas/listrik 1.170.046,0829 × 0.0002 × 1.450 × 1.008016000 = 342.033,30 → **38.551.886,74**.

### 4.7 SDM (K-50..K-58)
| Kelompok | Dasar upah | Gaji+lembur | Upah harian/borongan | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | THR dibayar | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.982.000,00 | 164.406.000,00 | 91.431.364,54 | 12.455.000,00 | 12.455.000,00 | 15.304.704,00 | 296.052.068,54 | 45.685.243,67 | 5.465.965,71 | 0,00 | 130.710.000,00 | 24.910.000,00 |
| TIDAK_LANGSUNG | 4.558.000,00 | 47.859.000,00 | 0,00 | 3.798.333,33 | 3.798.333,33 | 4.667.392,00 | 60.123.058,67 | 8.546.250,00 | 1.666.925,71 | 0,00 | 39.796.666,67 | 7.596.666,67 |
| STAF_PABRIK | 9.010.000,00 | 54.060.000,00 | 0,00 | 4.505.000,00 | 4.505.000,00 | 5.535.744,00 | 68.605.744,00 | 9.653.571,43 | 1.977.051,43 | 0,00 | 47.210.000,00 | 9.010.000,00 |
| JUAL | 7.102.000,00 | 56.816.000,00 | 0,00 | 4.734.666,67 | 4.734.666,67 | 5.817.958,40 | 72.103.291,73 | 10.145.714,29 | 2.077.842,29 | 0,00 | 49.669.333,33 | 9.469.333,33 |
| UMUM | 11.130.000,00 | 77.910.000,00 | 0,00 | 6.492.500,00 | 6.492.500,00 | 7.819.784,00 | 98.714.784,00 | 13.912.500,00 | 2.792.780,00 | 0,00 | 68.085.000,00 | 12.985.000,00 |
Upah harian dan borongan LANGSUNG = borongan engine 46.911.364,54 (unit keluar potong × 20 + unit keluar uji dan kemas × 14, × 1.06) + biaya shift 44.520.000,00 = 91.431.364,54. Utang gaji = (gaji + upah harian) × 5 ÷ 28; utang BPJS = BPJS × 10 ÷ 28.

### 4.8 Overhead dan kapasitas menganggur (K-29..K-32)
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Menganggur |
|---|---|---|---|---|---|
| SDM tidak langsung | 60.123.058,67 | 0,00 | 60.123.058,67 | 60.123.058,67 | 0,00 |
| staf pabrik | 68.605.744,00 | 0,00 | 68.605.744,00 | 68.605.744,00 | 0,00 |
| penyusutan pabrik | 54.243.221,54 | 0,00 | 54.243.221,54 | 54.243.221,54 | 0,00 |
| listrik pabrik | 35.280.560,00 | 17.640.280,00 | 17.640.280,00 | 17.640.280,00 | 0,00 |
| air dan utilitas | 12.096.192,00 | 4.838.476,80 | 7.257.715,20 | 7.257.715,20 | 0,00 |
| pemeliharaan mesin | 30.240.480,00 | 9.072.144,00 | 21.168.336,00 | 21.168.336,00 | 0,00 |
| pemeliharaan bangunan | 8.064.128,00 | 0,00 | 8.064.128,00 | 8.064.128,00 | 0,00 |
| rumah tangga pabrik | 6.048.096,00 | 0,00 | 6.048.096,00 | 6.048.096,00 | 0,00 |
| mutu dan sanitasi | 10.080.160,00 | 0,00 | 10.080.160,00 | 10.080.160,00 | 0,00 |
| asuransi pabrik | 5.040.080,00 | 0,00 | 5.040.080,00 | 5.040.080,00 | 0,00 |
Pool 1 = biaya SDM TIDAK_LANGSUNG; pool 2 = STAF_PABRIK; pool 3 = penyusutan aset PABRIK 40.833.333,33 + aset hak guna 13.409.888,21. Beban kapasitas menganggur = **0,00**.
Bagian mengikuti kegiatan = tarif × jam mesin total 1.342,5837 × 1.008016000: listrik pabrik 33.833.645,94; air dan utilitas 4.060.037,51; pemeliharaan mesin 20.300.187,56; dibagi menurut porsi jam mesin: ember dan tutup 28.661.638,67; botol dan jeriken 13.638.277,68; kantong film cetak 15.893.954,66.

### 4.9 Upah langsung, biaya produksi, WIP, barang jadi (K-33..K-35)
Biaya SDM LANGSUNG 296.052.068,54; sisa (butir 3) = 296.052.068,54 − borongan 46.911.364,54 − shift 44.520.000,00 = 204.620.704,00, dibagi menurut jam orang.
| Produk | Borongan | Shift | Sisa | Upah langsung | Bahan | Energi | Overhead | Biaya produksi | WIP awal | WIP akhir | Selesai | FG awal | Biaya/unit | HPP | FG akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ember dan tutup | 1.458.354,84 | 30.441.848,19 | 41.730.765,50 | 73.630.968,53 | 667.472.533,69 | 52.850.863,16 | 127.472.811,65 | 921.427.177,03 | 23.404.987,11 | 32.908.113,47 | 911.924.050,68 | 302.423.794,07 | 9.189,6594 | 643.276.155,60 | 571.071.689,15 |
| botol dan jeriken | 3.033.993,55 | 14.078.151,81 | 42.822.045,68 | 59.934.191,03 | 490.259.026,68 | 38.076.477,49 | 77.343.009,03 | 665.612.704,23 | 19.422.768,65 | 23.771.882,29 | 661.263.590,59 | 171.502.683,70 | 3.211,7708 | 546.001.028,32 | 286.765.245,97 |
| kantong film cetak | 42.419.016,15 | 0,00 | 120.067.892,82 | 162.486.908,98 | 476.417.014,86 | 38.551.886,74 | 143.199.770,54 | 820.655.581,12 | 51.736.024,05 | 58.618.255,79 | 813.773.349,37 | 265.505.450,91 | 693,1148 | 693.114.825,87 | 386.163.974,41 |
WIP akhir = biaya produksi × hari BDP ÷ 28; biaya/unit = (FG awal + selesai) ÷ (stok awal + produksi); HPP = volume jual × biaya/unit.
Beban pokok penjualan = Σ HPP 1.882.392.009,79 + menganggur 0,00 = **1.882.392.009,79**.

### 4.10 Beban penjualan, umum, lain-lain, keuangan, pajak
- Pengiriman = 386.000 × 30 + 616.000 × 45 + 238.000 × 40 = 48.820.000,00; komisi = neto distributor 817.453.407,16 × 1% = 8.174.534,07; promosi = 20.000.000 × 1.008016000 = 20.160.320,00; listing 8.000.000,00; SDM JUAL 72.103.291,73; penyusutan JUAL 3.000.000,00; beban kerugian piutang = 47.508.356,23 − 51.254.969,06 = -3.746.612,84. **Beban penjualan = 156.511.532,97**.
- Beban umum tunai 26.208.416,00 (14 pos × indeks) + SDM UMUM 98.714.784,00 + penyusutan UMUM 1.333.333,33 + imbalan 6.000.000,00 + amortisasi prepaid 3.000.000,00 = **135.256.533,33**.
- Lain-lain = laba pelepasan 0,00 + input 1.500.000,00 = 1.500.000,00. Laba usaha = 2.228.360.289,17 − 1.882.392.009,79 − 156.511.532,97 − 135.256.533,33 + 1.500.000,00 = **55.700.213,08**.
- Penyusutan total = aset tetap 45.166.666,67 + hak guna 13.409.888,21 = 58.576.554,87; EBITDA = 114.276.767,96.
- Beban keuangan = bunga kredit investasi 1.775.000.000,00 × 0.11 ÷ 12 = 16.270.833,33 + rekening koran 0,00 × 0.14 ÷ 12 = 0,00 + bunga sewa 0,00 − pendapatan bunga 400.000,00 = 15.870.833,33. Laba sebelum pajak = **39.829.379,75**.
- PPh: PKP kumulatif = 139.346.774,61; PPh tahun berjalan = 22% × 139.346.774,61 = 30.656.290,41; beban bulan ini = 9.422.463,54. Laba bersih = **30.406.916,20**. Utang PPh = 9.233.826,87 + 9.422.463,54 − PPh 25 12.000.000,00 = 6.656.290,41.
- PPN keluaran = (neto 2.219.362.844,51 + afal 8.997.444,66) × 11% = 245.119.631,81. Dasar non-bahan = beban umum tunai 26.208.416,00 + overhead pabrik tunai 165.043.567,01 + energi 129.479.227,39 + kirim 48.820.000,00 + promosi 20.160.320,00 + listing 8.000.000,00 = 397.711.530,41. PPN masukan = (bahan 1.868.772.039,78 + non-bahan 397.711.530,41 + capex 200.000.000,00) × 11% × 90% = 244.181.873,45. Setoran = 71.579.960,06. Saldo PPN = 71.579.960,06 + 245.119.631,81 − 244.181.873,45 − 71.579.960,06 = **937.758,36**.

### 4.11 Modal kerja, aset tetap, sewa, neraca, arus kas
- Piutang: distributor dan grosir 817.453.407,16 × 1,11 × 30 ÷ 28 = 972.185.659,23 (cadangan 9.721.856,59); pabrik pengguna kemasan 972.157.814,68 × 1,11 × 45 ÷ 28 = 1.734.260.101,55 (cadangan 17.342.601,02); ritel modern 429.751.622,67 × 1,11 × 60 ÷ 28 = 1.022.194.931,07 (cadangan 20.443.898,62).
- Utang bahan = 1.868.772.039,78 × 1,099 × 30 ÷ 28 = 2.200.479.076,84; utang lain = 397.711.530,41 × 1,099 × 20 ÷ 28 = 312.203.551,37; akrual = (26.208.416,00 + 165.043.567,01 + 129.479.227,39) × 5 ÷ 28 = 57.273.430,43; imbalan = 266.000.000,00 + 6.000.000,00 − 9.000.000,00 = 263.000.000,00.
- Persediaan = bahan 1.126.679.998,74 + WIP 115.298.251,55 + jadi 1.244.000.909,53; prepaid = 33.000.000,00 + 0,00 − 3.000.000,00 = 30.000.000,00.
- Aset modal kerja = **6.197.111.495,44** (awal 5.721.699.662,36); liabilitas modal kerja = utang bahan + utang lain + akrual + THR 335.471.000,00 + gaji 87.943.279,38 + BPJS 13.980.565,14 + bonus 63.971.000,00 + imbalan + PPh 6.656.290,41 + PPN 937.758,36 = **3.341.915.951,94** (awal 2.619.499.828,41).
- Aset tetap: mesin injeksi dan tiup: capex 0,00, pindah 0,00, penyusutan 20.000.000,00, harga 2.400.000.000,00, akum 1.480.000.000,00, AdP 0,00; cetakan dan silinder cetak: capex 0,00, pindah 0,00, penyusutan 15.000.000,00, harga 900.000.000,00, akum 570.000.000,00, AdP 0,00; mesin ekstrusi baru: capex 200.000.000,00, pindah 600.000.000,00, penyusutan 5.833.333,33, harga 600.000.000,00, akum 5.833.333,33, AdP 0,00; kendaraan distribusi: capex 0,00, pindah 0,00, penyusutan 3.000.000,00, harga 360.000.000,00, akum 150.000.000,00, AdP 0,00; peralatan kantor: capex 0,00, pindah 0,00, penyusutan 1.333.333,33, harga 48.000.000,00, akum 26.666.666,67, AdP 0,00.
- Sewa gudang barang jadi: nilai kini awal = 15.000.000 × (1 − 1,01^−24) ÷ 0,01 × 1,01 = 321.837.316,95; tambah 321.837.316,95, bunga 0,00, bayar 15.000.000,00, liabilitas akhir 306.837.316,95; penyusutan hak guna 13.409.888,21, aset hak guna akhir 308.427.428,75.
- Arus kas operasi = laba bersih 30.406.916,20 + penyusutan 58.576.554,87 − laba pelepasan 0,00 − kenaikan aset MK 475.411.833,08 + kenaikan liabilitas MK 722.416.123,53 = **335.987.761,53**. Investasi = hasil 0,00 − capex 200.000.000,00 = **-200.000.000,00**. Pendanaan sebelum revolver = cair 0,00 − angsuran 25.000.000,00 − pokok sewa 15.000.000,00 − dividen 0,00 = **-40.000.000,00**.
- Kas sebelum revolver = 1.582.447.567,37 + 335.987.761,53 + -200.000.000,00 + -40.000.000,00 = 1.678.435.328,90; kas minimum 400.000.000,00 → revolver 0,00. Pendanaan = **-40.000.000,00**; arus kas bersih 95.987.761,53; kas akhir **1.678.435.328,90** (cek metode langsung: 1.678.435.328,90).
- Neraca: aset = kas 1.678.435.328,90 + MK 6.197.111.495,44 + nilai buku 2.075.500.000,00 + AdP 0,00 + hak guna 308.427.428,75 = **10.259.474.253,09**; liabilitas = MK 3.341.915.951,94 + pinjaman 1.750.000.000,00 + sewa 306.837.316,95 = **5.398.753.268,89**; ekuitas = modal 3.000.000.000,00 + saldo laba (1.830.314.067,99 + 30.406.916,20 − 0,00 = 1.860.720.984,20) = **4.860.720.984,20**; selisih 0,00.

## 5. Maret 2027 (2027-03)

### 5.1 Harga jual terikat resin (K-10a, K-26)
Harga landed resin = (19.000 × (1 − 0,005) + 250) ÷ (1 − 0,003) = **19.212,637914**. Harga landed bahan lain: masterbatch 44.950,000000; tinta cetak 86.030,150754; film laminasi 919,387755; perekat 42.713,567839.
- ember dan tutup: resep resin = 350 × 0.97 ÷ 1.000 = 0.3395 kg; harga = 5.400 + 1 × 19.212,637914 × 0.3395 = **11.922,690572**/pcs.
- botol dan jeriken: resep resin = 120 × 0.98 ÷ 1.000 = 0.1176 kg; harga = 2.300 + 0.8 × 19.212,637914 × 0.1176 = **4.107,524975**/pcs.
- kantong film cetak: resep resin = 11.5 × 0.99 ÷ 1.000 = 0.011385 kg; harga = 600 + 1 × 19.212,637914 × 0.011385 = **818,735883**/pcs.

### 5.2 Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| ember dan tutup | distributor dan grosir | 58.000 × 11.922,6906 = 691.516.053,16 | 41.490.963,19 | 0,00 | 6.500.250,90 | 643.524.839,07 |
| ember dan tutup | pabrik pengguna kemasan | 23.200 × 11.922,6906 = 276.606.421,26 | 5.532.128,43 | 0,00 | 1.355.371,46 | 269.718.921,37 |
| ember dan tutup | ritel modern | 34.800 × 11.922,6906 = 414.909.631,90 | 41.490.963,19 | 0,00 | 7.468.373,37 | 365.950.295,33 |
| botol dan jeriken | distributor dan grosir | 75.000 × 4.107,5250 = 308.064.373,12 | 18.483.862,39 | 0,00 | 2.895.805,11 | 286.684.705,62 |
| botol dan jeriken | pabrik pengguna kemasan | 150.000 × 4.107,5250 = 616.128.746,24 | 12.322.574,92 | 3.080.643,73 | 3.019.030,86 | 597.706.496,73 |
| botol dan jeriken | ritel modern | 25.000 × 4.107,5250 = 102.688.124,37 | 10.268.812,44 | 0,00 | 1.848.386,24 | 90.570.925,70 |
| kantong film cetak | distributor dan grosir | 390.000 × 818,7359 = 319.306.994,23 | 19.158.419,65 | 0,00 | 3.001.485,75 | 297.147.088,83 |
| kantong film cetak | pabrik pengguna kemasan | 650.000 × 818,7359 = 532.178.323,72 | 10.643.566,47 | 2.660.891,62 | 2.607.673,79 | 516.266.191,84 |
| kantong film cetak | ritel modern | 260.000 × 818,7359 = 212.871.329,49 | 21.287.132,95 | 0,00 | 3.831.683,93 | 187.752.512,61 |
Retur = persen retur × (kotor − potongan). Afal: ember dan tutup = reject 4.546,9657 × 40% × 1.800 = 3.273.815,30; botol dan jeriken = reject 12.596,2001 × 30% × 600 = 2.267.316,02; kantong film cetak = reject 147.385,2347 × 50% × 60 = 4.421.557,04.
Pendapatan bersih = neto 3.255.321.977,11 + afal 9.962.688,36 = **3.265.284.665,46**.

### 5.3 Rencana produksi dan alur unit (K-23, K-21a)
- **ember dan tutup**: jual 116.000; target stok = 116.000 × 15 ÷ 31 = 56.129,0323; produksi = 116.000 + 56.129,0323 − stok awal 62.142,8571 = **109.986,1751**; stok akhir 56.129,0323. Unit masuk/keluar: pencampuran 114.533,1408/114.533,1408; molding 114.533,1408/111.097,1466; uji dan kemas 111.097,1466/109.986,1751. Input produksi 114.533,1408; reject total 4.546,9657.
- **botol dan jeriken**: jual 250.000; target stok = 250.000 × 10 ÷ 31 = 80.645,1613; produksi = 250.000 + 80.645,1613 − stok awal 89.285,7143 = **241.359,4470**; stok akhir 80.645,1613. Unit masuk/keluar: pencampuran 253.955,6471/253.955,6471; molding 253.955,6471/243.797,4212; uji dan kemas 243.797,4212/241.359,4470. Input produksi 253.955,6471; reject total 12.596,2001.
- **kantong film cetak**: jual 1.300.000; target stok = 1.300.000 × 12 ÷ 31 = 503.225,8065; produksi = 1.300.000 + 503.225,8065 − stok awal 557.142,8571 = **1.246.082,9493**; stok akhir 503.225,8065. Unit masuk/keluar: pencampuran 1.393.468,1840/1.393.468,1840; ekstrusi film 1.393.468,1840/1.351.664,1385; cetak dan laminasi 1.351.664,1385/1.297.597,5730; potong dan kantong 1.297.597,5730/1.258.669,6458; uji dan kemas 1.258.669,6458/1.246.082,9493. Input produksi 1.393.468,1840; reject total 147.385,2347.

### 5.4 Kapasitas, jam, utilisasi, shift (K-20, K-22, K-22a, K-31)
| Stasiun | Jam kotor | Henti total | Jam tersedia | Jam mesin | Utilisasi | Jam 1 shift | Kurang | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|---|---|
| pencampuran | 390,00 | 5% | 370,5000 | 51,5839 | 13.9228% | 185,2500 | 0,0000 | 0 | 0,00 |
| molding | 1.170,00 | 11.1282% | 1.039,8000 | 1.065,0211 | 102.426% | 519,9000 | 25,2211 | 1 | 44.520.000,00 |
| ekstrusi film | 390,00 | 8.07692% | 358,5000 | 111,4775 | 31.0955% | 179,2500 | 0,0000 | 0 | 0,00 |
| cetak dan laminasi | 390,00 | 18.3077% | 318,6000 | 121,6498 | 38.1826% | 159,3000 | 0,0000 | 0 | 0,00 |
| potong dan kantong | 780,00 | 6.02564% | 733,0000 | 142,7357 | 19.4728% | 366,5000 | 0,0000 | 0 | 0,00 |
| uji dan kemas | 390,00 | 4% | 374,4000 | 9,5769 | 2.55793% | 187,2000 | 0,0000 | 0 | 0,00 |
Jam kotor = 26 hari × shift × jam/shift × lini; henti = henti lain + setup jam × kali ÷ jam kotor; tersedia = kotor × (1 − henti). Utilisasi penentu = 102.426%; faktor serap = min(1; 102.426% ÷ 85%) = **1.0000000000**. Shift dibuka = min(1; ⌈kurang ÷ jam 1 shift⌉); biaya = shift × 42.000.000 × 1.06.
Jam mesin per produk: ember dan tutup 740,0719; botol dan jeriken 371,4558; kantong film cetak 390,5171 (jumlah 1.502,0449). Jam orang per produk: ember dan tutup 1.112,1168; botol dan jeriken 1.203,7498; kantong film cetak 3.044,7815 (jumlah 5.360,6481).

### 5.5 Bahan (K-24..K-27)
- ember dan tutup: resin = input 114.533,1408 × 0.3395 × (1 − 0.08) × 1.01 = 36.131,0140; masterbatch = input 114.533,1408 × 0.0105 × (1 − 0.08) × 1.02 = 1.128,5179.
- botol dan jeriken: resin = input 253.955,6471 × 0.1176 × (1 − 0.05) × 1.01 = 28.655,6441; masterbatch = input 253.955,6471 × 0.0024 × (1 − 0.05) × 1.02 = 590,5993.
- kantong film cetak: resin = input 1.393.468,1840 × 0.011385 × (1 − 0.03) × 1.01 = 15.542,5832; masterbatch = input 1.393.468,1840 × 0.000115 × (1 − 0.03) × 1.02 = 158,5502; tinta cetak = keluar cetak 1.297.597,5730 × 0.0004 × 1.03 = 534,6102; film laminasi = keluar cetak 1.297.597,5730 × 0.12 × 1.02 = 158.825,9429; perekat = keluar cetak 1.297.597,5730 × 0.00015 × 1.03 = 200,4788.
| Bahan | Stok awal | Nilai awal | Pakai | Pakai bln berikut | Target | Beli | Harga | Beli Rp | Harga rata | Pakai Rp | Stok akhir | Nilai akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| resin | 43.033,5221 | 829.247.768,11 | 80.329,2413 | 80.329,2413 | 38.868,9877 | 76.164,7069 | 19.212,6379 | 1.463.324.936,09 | 19.233,2782 | 1.544.994.648,48 | 38.868,9877 | 747.578.055,72 |
| masterbatch | 2.011,7865 | 90.559.054,44 | 1.877,6674 | 1.877,6674 | 1.817,0975 | 1.682,9784 | 44.950,0000 | 75.649.878,33 | 44.984,9823 | 84.466.834,68 | 1.817,0975 | 81.742.098,08 |
| tinta cetak | 477,3305 | 41.015.835,87 | 534,6102 | 534,6102 | 431,1373 | 488,4169 | 86.030,1508 | 42.018.581,47 | 85.979,4314 | 45.965.481,03 | 431,1373 | 37.068.936,31 |
| film laminasi | 170.170,6531 | 156.683.112,40 | 158.825,9429 | 158.825,9429 | 153.702,5254 | 142.357,8152 | 919,3878 | 130.882.032,14 | 920,1246 | 146.139.663,62 | 153.702,5254 | 141.425.480,92 |
| perekat | 214,7987 | 9.174.227,93 | 200,4788 | 200,4788 | 194,0118 | 179,6919 | 42.713,5678 | 7.675.280,03 | 42.712,0655 | 8.562.864,70 | 194,0118 | 8.286.643,26 |
Target = pakai bulan berikut × hari stok ÷ 31; beli = pakai + target − stok awal; harga rata = (nilai awal + beli Rp) ÷ (stok awal + beli). Pembelian bahan total **1.719.550.708,06**; persediaan bahan akhir **1.016.101.214,29**.

### 5.6 Energi proses (K-28)
- ember dan tutup: pencampuran/listrik 114.533,1408 × 0.01 × 1.450 × 1.012048064 = 1.680.739,13 + molding/listrik 111.097,1466 × 0.35 × 1.450 × 1.012048064 = 57.061.093,45 + uji dan kemas/listrik 109.986,1751 × 0.004 × 1.450 × 1.012048064 = 645.605,51 → **59.387.438,09**.
- botol dan jeriken: pencampuran/listrik 253.955,6471 × 0.004 × 1.450 × 1.012048064 = 1.490.688,86 + molding/listrik 243.797,4212 × 0.12 × 1.450 × 1.012048064 = 42.931.839,22 + uji dan kemas/listrik 241.359,4470 × 0.002 × 1.450 × 1.012048064 = 708.375,35 → **45.130.903,43**.
- kantong film cetak: pencampuran/listrik 1.393.468,1840 × 0.0004 × 1.450 × 1.012048064 = 817.948,93 + ekstrusi film/listrik 1.351.664,1385 × 0.012 × 1.450 × 1.012048064 = 23.802.313,90 + cetak dan laminasi/listrik 1.297.597,5730 × 0.003 × 1.450 × 1.012048064 = 5.712.555,34 + cetak dan laminasi/gas 1.297.597,5730 × 0.0008 × 6.500 × 1.012048064 = 6.828.801,78 + potong dan kantong/listrik 1.258.669,6458 × 0.002 × 1.450 × 1.012048064 = 3.694.119,12 + uji dan kemas/listrik 1.246.082,9493 × 0.0002 × 1.450 × 1.012048064 = 365.717,79 → **41.221.456,85**.

### 5.7 SDM (K-50..K-58)
| Kelompok | Dasar upah | Gaji+lembur | Upah harian/borongan | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | THR dibayar | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.982.000,00 | 164.406.000,00 | 94.909.636,49 | 12.455.000,00 | 12.455.000,00 | 15.304.704,00 | 299.530.340,49 | 41.825.102,66 | 4.937.001,29 | 143.165.000,00 | 0,00 | 37.365.000,00 |
| TIDAK_LANGSUNG | 4.558.000,00 | 47.859.000,00 | 0,00 | 3.798.333,33 | 3.798.333,33 | 4.667.392,00 | 60.123.058,67 | 7.719.193,55 | 1.505.610,32 | 43.595.000,00 | 0,00 | 11.395.000,00 |
| STAF_PABRIK | 9.010.000,00 | 54.060.000,00 | 0,00 | 4.505.000,00 | 4.505.000,00 | 5.535.744,00 | 68.605.744,00 | 8.719.354,84 | 1.785.723,87 | 51.715.000,00 | 0,00 | 13.515.000,00 |
| JUAL | 7.102.000,00 | 56.816.000,00 | 0,00 | 4.734.666,67 | 4.734.666,67 | 5.817.958,40 | 72.103.291,73 | 9.163.870,97 | 1.876.760,77 | 54.404.000,00 | 0,00 | 14.204.000,00 |
| UMUM | 11.130.000,00 | 77.910.000,00 | 0,00 | 6.492.500,00 | 6.492.500,00 | 7.819.784,00 | 98.714.784,00 | 12.566.129,03 | 2.522.510,97 | 74.577.500,00 | 0,00 | 19.477.500,00 |
Upah harian dan borongan LANGSUNG = borongan engine 50.389.636,49 (unit keluar potong × 20 + unit keluar uji dan kemas × 14, × 1.06) + biaya shift 44.520.000,00 = 94.909.636,49. Utang gaji = (gaji + upah harian) × 5 ÷ 31; utang BPJS = BPJS × 10 ÷ 31.

### 5.8 Overhead dan kapasitas menganggur (K-29..K-32)
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Menganggur |
|---|---|---|---|---|---|
| SDM tidak langsung | 60.123.058,67 | 0,00 | 60.123.058,67 | 60.123.058,67 | 0,00 |
| staf pabrik | 68.605.744,00 | 0,00 | 68.605.744,00 | 68.605.744,00 | 0,00 |
| penyusutan pabrik | 54.243.221,54 | 0,00 | 54.243.221,54 | 54.243.221,54 | 0,00 |
| listrik pabrik | 35.421.682,24 | 17.710.841,12 | 17.710.841,12 | 17.710.841,12 | 0,00 |
| air dan utilitas | 12.144.576,77 | 4.857.830,71 | 7.286.746,06 | 7.286.746,06 | 0,00 |
| pemeliharaan mesin | 30.361.441,92 | 9.108.432,58 | 21.253.009,34 | 21.253.009,34 | 0,00 |
| pemeliharaan bangunan | 8.096.384,51 | 0,00 | 8.096.384,51 | 8.096.384,51 | 0,00 |
| rumah tangga pabrik | 6.072.288,38 | 0,00 | 6.072.288,38 | 6.072.288,38 | 0,00 |
| mutu dan sanitasi | 10.120.480,64 | 0,00 | 10.120.480,64 | 10.120.480,64 | 0,00 |
| asuransi pabrik | 5.060.240,32 | 0,00 | 5.060.240,32 | 5.060.240,32 | 0,00 |
Pool 1 = biaya SDM TIDAK_LANGSUNG; pool 2 = STAF_PABRIK; pool 3 = penyusutan aset PABRIK 40.833.333,33 + aset hak guna 13.409.888,21. Beban kapasitas menganggur = **0,00**.
Bagian mengikuti kegiatan = tarif × jam mesin total 1.502,0449 × 1.012048064: listrik pabrik 38.003.540,51; air dan utilitas 4.560.424,86; pemeliharaan mesin 22.802.124,30; dibagi menurut porsi jam mesin: ember dan tutup 32.206.499,39; botol dan jeriken 16.165.040,30; kantong film cetak 16.994.549,99.

### 5.9 Upah langsung, biaya produksi, WIP, barang jadi (K-33..K-35)
Biaya SDM LANGSUNG 299.530.340,49; sisa (butir 3) = 299.530.340,49 − borongan 50.389.636,49 − shift 44.520.000,00 = 204.620.704,00, dibagi menurut jam orang.
| Produk | Borongan | Shift | Sisa | Upah langsung | Bahan | Energi | Overhead | Biaya produksi | WIP awal | WIP akhir | Selesai | FG awal | Biaya/unit | HPP | FG akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ember dan tutup | 1.632.194,84 | 29.923.205,36 | 42.450.487,26 | 74.005.887,46 | 745.684.204,84 | 59.387.438,09 | 131.722.731,59 | 1.010.800.261,97 | 32.908.113,47 | 32.606.460,06 | 1.011.101.915,38 | 571.071.689,15 | 9.191,7882 | 1.066.247.429,14 | 515.926.175,39 |
| botol dan jeriken | 3.581.774,19 | 14.596.794,64 | 45.948.199,22 | 64.126.768,05 | 577.710.073,56 | 45.130.903,43 | 83.925.538,32 | 770.893.283,36 | 23.771.882,29 | 24.867.525,27 | 769.797.640,38 | 286.765.245,97 | 3.195,4585 | 798.864.621,39 | 257.698.264,96 |
| kantong film cetak | 45.175.667,46 | 0,00 | 116.222.017,52 | 161.397.684,98 | 506.735.214,11 | 41.221.456,85 | 139.966.938,75 | 849.321.294,70 | 58.618.255,79 | 54.794.922,24 | 853.144.628,26 | 386.163.974,41 | 687,2731 | 893.455.039,13 | 345.853.563,54 |
WIP akhir = biaya produksi × hari BDP ÷ 31; biaya/unit = (FG awal + selesai) ÷ (stok awal + produksi); HPP = volume jual × biaya/unit.
Beban pokok penjualan = Σ HPP 2.758.567.089,66 + menganggur 0,00 = **2.758.567.089,66**.

### 5.10 Beban penjualan, umum, lain-lain, keuangan, pajak
- Pengiriman = 523.000 × 30 + 823.200 × 45 + 319.800 × 40 = 65.526.000,00; komisi = neto distributor 1.227.356.633,53 × 1% = 12.273.566,34; promosi = 20.000.000 × 1.012048064 = 20.240.961,28; listing 8.000.000,00; SDM JUAL 72.103.291,73; penyusutan JUAL 0,00; beban kerugian piutang = 63.162.462,30 − 47.508.356,23 = 15.654.106,07. **Beban penjualan = 193.797.925,42**.
- Beban umum tunai 26.313.249,66 (14 pos × indeks) + SDM UMUM 98.714.784,00 + penyusutan UMUM 1.333.333,33 + imbalan 6.000.000,00 + amortisasi prepaid 3.000.000,00 = **135.361.367,00**.
- Lain-lain = laba pelepasan 20.000.000,00 + input 0,00 = 20.000.000,00. Laba usaha = 3.265.284.665,46 − 2.758.567.089,66 − 193.797.925,42 − 135.361.367,00 + 20.000.000,00 = **197.558.283,38**.
- Penyusutan total = aset tetap 42.166.666,67 + hak guna 13.409.888,21 = 55.576.554,87; EBITDA = 253.134.838,26.
- Beban keuangan = bunga kredit investasi 1.750.000.000,00 × 0.11 ÷ 12 = 16.041.666,67 + rekening koran 0,00 × 0.14 ÷ 12 = 0,00 + bunga sewa 3.068.373,17 − pendapatan bunga 400.000,00 = 18.710.039,84. Laba sebelum pajak = **178.848.243,55**.
- PPh: PKP kumulatif = 321.195.018,16; PPh tahun berjalan = 22% × 321.195.018,16 = 70.662.904,00; beban bulan ini = 40.006.613,58. Laba bersih = **138.841.629,97**. Utang PPh = 6.656.290,41 + 40.006.613,58 − PPh 25 12.000.000,00 = 34.662.904,00.
- PPN keluaran = (neto 3.255.321.977,11 + afal 9.962.688,36) × 11% = 359.181.313,20. Dasar non-bahan = beban umum tunai 26.313.249,66 + overhead pabrik tunai 172.643.184,46 + energi 145.739.798,37 + kirim 65.526.000,00 + promosi 20.240.961,28 + listing 8.000.000,00 = 438.463.193,77. PPN masukan = (bahan 1.719.550.708,06 + non-bahan 438.463.193,77 + capex 0,00) × 11% × 90% = 213.643.376,28. Setoran = 937.758,36. Saldo PPN = 937.758,36 + 359.181.313,20 − 213.643.376,28 − 937.758,36 = **145.537.936,92**.

### 5.11 Modal kerja, aset tetap, sewa, neraca, arus kas
- Piutang: distributor dan grosir 1.227.356.633,53 × 1,11 × 30 ÷ 31 = 1.318.418.577,31 (cadangan 13.184.185,77); pabrik pengguna kemasan 1.383.691.609,94 × 1,11 × 45 ÷ 31 = 2.229.528.900,54 (cadangan 22.295.289,01); ritel modern 644.273.733,64 × 1,11 × 60 ÷ 31 = 1.384.149.376,14 (cadangan 27.682.987,52).
- Utang bahan = 1.719.550.708,06 × 1,099 × 30 ÷ 31 = 1.828.825.382,09; utang lain = 438.463.193,77 × 1,099 × 20 ÷ 31 = 310.884.548,36; akrual = (26.313.249,66 + 172.643.184,46 + 145.739.798,37) × 5 ÷ 31 = 55.596.166,53; imbalan = 263.000.000,00 + 6.000.000,00 − 0,00 = 269.000.000,00.
- Persediaan = bahan 1.016.101.214,29 + WIP 112.268.907,57 + jadi 1.119.478.003,89; prepaid = 30.000.000,00 + 0,00 − 3.000.000,00 = 27.000.000,00.
- Aset modal kerja = **7.143.782.517,43** (awal 6.197.111.495,44); liabilitas modal kerja = utang bahan + utang lain + akrual + THR 0,00 + gaji 79.993.651,05 + BPJS 12.627.607,23 + bonus 95.956.500,00 + imbalan + PPh 34.662.904,00 + PPN 145.537.936,92 = **2.833.084.696,17** (awal 3.341.915.951,94).
- Aset tetap: mesin injeksi dan tiup: capex 0,00, pindah 0,00, penyusutan 20.000.000,00, harga 2.400.000.000,00, akum 1.500.000.000,00, AdP 0,00; cetakan dan silinder cetak: capex 0,00, pindah 0,00, penyusutan 15.000.000,00, harga 900.000.000,00, akum 585.000.000,00, AdP 0,00; mesin ekstrusi baru: capex 0,00, pindah 0,00, penyusutan 5.833.333,33, harga 600.000.000,00, akum 11.666.666,67, AdP 0,00; kendaraan distribusi: capex 0,00, pindah 0,00, penyusutan 0,00, harga 0,00, akum 0,00, AdP 0,00, dilepas: hasil 230.000.000,00 − (harga 360.000.000,00 − akum 150.000.000,00) = laba 20.000.000,00; peralatan kantor: capex 0,00, pindah 0,00, penyusutan 1.333.333,33, harga 48.000.000,00, akum 28.000.000,00, AdP 0,00.
- Sewa gudang barang jadi: nilai kini awal = 15.000.000 × (1 − 1,01^−24) ÷ 0,01 × 1,01 = 321.837.316,95; tambah 0,00, bunga 3.068.373,17, bayar 15.000.000,00, liabilitas akhir 294.905.690,12; penyusutan hak guna 13.409.888,21, aset hak guna akhir 295.017.540,54.
- Arus kas operasi = laba bersih 138.841.629,97 + penyusutan 55.576.554,87 − laba pelepasan 20.000.000,00 − kenaikan aset MK 946.671.021,99 + kenaikan liabilitas MK -508.831.255,77 = **-1.281.084.092,92**. Investasi = hasil 230.000.000,00 − capex 0,00 = **230.000.000,00**. Pendanaan sebelum revolver = cair 0,00 − angsuran 25.000.000,00 − pokok sewa 11.931.626,83 − dividen 300.000.000,00 = **-336.931.626,83**.
- Kas sebelum revolver = 1.678.435.328,90 + -1.281.084.092,92 + 230.000.000,00 + -336.931.626,83 = 290.419.609,15; kas minimum 400.000.000,00 → revolver 109.580.390,85. Pendanaan = **-227.351.235,98**; arus kas bersih -1.278.435.328,90; kas akhir **400.000.000,00** (cek metode langsung: 400.000.000,00).
- Neraca: aset = kas 400.000.000,00 + MK 7.143.782.517,43 + nilai buku 1.823.333.333,33 + AdP 0,00 + hak guna 295.017.540,54 = **9.662.133.391,30**; liabilitas = MK 2.833.084.696,17 + pinjaman 1.834.580.390,85 + sewa 294.905.690,12 = **4.962.570.777,14**; ekuitas = modal 3.000.000.000,00 + saldo laba (1.860.720.984,20 + 138.841.629,97 − 300.000.000,00 = 1.699.562.614,17) = **4.699.562.614,17**; selisih 0,00.

## 6. Pemeriksaan sendiri

| Butir | Selisih |
|---|---|
| neraca pembuka A-L-E | 0 |
| tb_awal jumlah | 0 |
| 2027-01 A-L-E | 0 |
| 2027-01 kas tidak langsung - langsung | 0 |
| 2027-01 kas awal+arus-kas akhir | 0 |
| 2027-01 pool habis (var+tetap = alokasi+idle) | 0 |
| 2027-01 gerak habis | 0 |
| 2027-01 upah langsung habis | 0 |
| 2027-01 mutasi bahan resin | 0 |
| 2027-01 mutasi bahan masterbatch | 0 |
| 2027-01 mutasi bahan tinta cetak | 0 |
| 2027-01 mutasi bahan film laminasi | 0 |
| 2027-01 mutasi bahan perekat | 0 |
| 2027-01 mutasi FG ember dan tutup | 0 |
| 2027-01 unit keluar terakhir = produksi ember dan tutup | 0 |
| 2027-01 mutasi FG botol dan jeriken | 0 |
| 2027-01 unit keluar terakhir = produksi botol dan jeriken | 0 |
| 2027-01 mutasi FG kantong film cetak | 0 |
| 2027-01 unit keluar terakhir = produksi kantong film cetak | 0 |
| 2027-02 A-L-E | 0 |
| 2027-02 kas tidak langsung - langsung | 0 |
| 2027-02 kas awal+arus-kas akhir | 0 |
| 2027-02 pool habis (var+tetap = alokasi+idle) | 0 |
| 2027-02 gerak habis | 0 |
| 2027-02 upah langsung habis | 0 |
| 2027-02 mutasi bahan resin | 0 |
| 2027-02 mutasi bahan masterbatch | 0 |
| 2027-02 mutasi bahan tinta cetak | 0 |
| 2027-02 mutasi bahan film laminasi | 0 |
| 2027-02 mutasi bahan perekat | 0 |
| 2027-02 mutasi FG ember dan tutup | 0 |
| 2027-02 unit keluar terakhir = produksi ember dan tutup | 0 |
| 2027-02 mutasi FG botol dan jeriken | 0 |
| 2027-02 unit keluar terakhir = produksi botol dan jeriken | 0 |
| 2027-02 mutasi FG kantong film cetak | 0 |
| 2027-02 unit keluar terakhir = produksi kantong film cetak | 0 |
| 2027-03 A-L-E | 0 |
| 2027-03 kas tidak langsung - langsung | 0 |
| 2027-03 kas awal+arus-kas akhir | 0 |
| 2027-03 pool habis (var+tetap = alokasi+idle) | 0 |
| 2027-03 gerak habis | 0 |
| 2027-03 upah langsung habis | 0 |
| 2027-03 mutasi bahan resin | 0 |
| 2027-03 mutasi bahan masterbatch | 0 |
| 2027-03 mutasi bahan tinta cetak | 0 |
| 2027-03 mutasi bahan film laminasi | 0 |
| 2027-03 mutasi bahan perekat | 0 |
| 2027-03 mutasi FG ember dan tutup | 0 |
| 2027-03 unit keluar terakhir = produksi ember dan tutup | 0 |
| 2027-03 mutasi FG botol dan jeriken | 0 |
| 2027-03 unit keluar terakhir = produksi botol dan jeriken | 0 |
| 2027-03 mutasi FG kantong film cetak | 0 |
| 2027-03 unit keluar terakhir = produksi kantong film cetak | 0 |

Tafsiran dan catatan ada di `CATATAN-PENYUSUN.md`.

## 7. Akun BIAYA_DISERAP dan kontrol TB (revisi 11)

Biaya konversi yang bulan itu dibebankan ke produk (K-33, K-28, K-32; bagian O.3): pengurang beban, saldo kredit, kumulatif sejak Januari. Tidak termasuk bahan, beban kapasitas menganggur, dan perubahan barang dalam proses. Rp, dibulatkan ke rupiah untuk tampilan.

| Butir | 2027-01 | 2027-02 | 2027-03 |
|---|---:|---:|---:|
| Upah langsung per produk | 250.284.404 | 296.052.069 | 299.530.340 |
| Energi proses | 117.271.584 | 129.479.227 | 145.739.798 |
| Overhead per produk | 312.122.310 | 348.015.591 | 355.615.209 |
| Diserap bulan itu | 679.678.297 | 773.546.887 | 800.885.348 |
| **AKUN:BIAYA_DISERAP (kumulatif)** | **-679.678.297** | **-1.453.225.185** | **-2.254.110.532** |
| Jumlah akun neraca | 0 | 0 | 0 |
| Jumlah akun laba rugi | -62.137.215 | -92.544.132 | -231.385.761 |
| Laba bersih kumulatif | 72.283.568 | 102.690.484 | 241.532.114 |
| Saldo akun IDLE | 10.146.353 | 10.146.353 | 10.146.353 |
| Selisih: jumlah laba rugi + laba bersih kumulatif − IDLE | 0 | 0 | 0 |
| Selisih: BIAYA_DISERAP lawan SDM pabrik + penyusutan PABRIK + OVH_ + ENERGI − IDLE | 0 | 0 | 0 |
| Selisih: HPP lawan bahan dipakai + BIAYA_DISERAP − kenaikan barang dalam proses dan barang jadi | 0 | 0 | 0 |

Semua selisih diuji nol dalam pecahan tepat. Semua akun yang masuk kontrol ada di `kunci.csv`.
