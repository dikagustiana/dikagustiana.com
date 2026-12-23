# KUNCI PRD-02: skenario rekaan pabrik makanan beku berbasis rendemen (REKAAN)

Disusun buta dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-02, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, masukan yang sudah ditetapkan di `masukan/` (dibaca apa adanya, tidak diubah), serta pola hitung lapis umum PRD-01. Tidak ada rumus registry, skrip mesin, isi paket, atau keluaran mesin yang dibaca. Semua angka rekaan; bisnisnya tidak nyata.

Angka rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), dan hanya `kunci.csv` yang dibulatkan ke rupiah. Hitungan pendamping: `/home/claude/skenario_prd02/kunci/hitung.py`. Tafsiran atas kalimat kebijakan yang ambigu ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Pabrik makanan beku rekaan mengolah protein beku (daging dan ikan) menjadi tiga produk: **daging olahan beku** (pak 500 g), **ikan olahan beku** (pak 400 g), dan **siap saji beku** (pak 1.000 g). Bahan beku dicairkan (**thawing**, ada drip loss), digiling (**penggilingan**, menghasilkan trimming dan potongan yang laku dijual), dibentuk (**pembentukan**, sebagian reject bentuk kembali ke adonan sebagai rework), dimasak (**pemasakan**, gas; siap saji juga uap), dibekukan (**pembekuan**, freezer listrik), lalu dikemas di ruang berpendingin (**pengemasan**; sebagian keluaran dijual sebagai produk turun kelas). Pekerja harian per jam di thawing, penggilingan, pembekuan; pekerja bulanan di pembentukan dan pemasakan; borongan per kg di pengemasan.

Empat kanal: **ritel modern** (potongan 8%, klaim 1%, retur 1,5%, bayar 45 hari, listing Rp18 jt per bulan), **horeka dan institusi** (potongan 3%, 30 hari), **distributor beku** (potongan 10%, komisi 2%, 21 hari; siap saji beku tidak dijual di kanal ini), dan **daring** (potongan 5%, retur 1%, komisi 6%, 7 hari). Volume Februari turun (bulan pendek), Maret naik tajam. Akibatnya Januari berjalan sedikit di bawah kapasitas normal (ada beban kapasitas menganggur), sedangkan Maret tahap pemasakan kekurangan jam dan membuka satu shift tambahan. Harga protein naik di Maret; harga trimming naik di Maret. Upah naik 5% di Januari; inflasi 0,5% per bulan. Freezer spiral baru dibeli Januari dan Februari, siap pakai Februari. Gudang beku disewa mulai Februari (PSAK 116). Kendaraan berpendingin dijual Maret dengan rugi. THR dibayar Maret, dividen Rp200 jt di Maret. Rekening koran lunas di Januari dan ditarik lagi di Maret. PPN Februari lebih bayar dan utang PPh Februari negatif (keduanya bertanda di liabilitas modal kerja).

## 2. Angka masukan dalam bahasa biasa

### Kalender (K-05) dan indeks (K-07)
| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 25 | 1,005 | 1,05 |
| 2027-02 | 28 | 5 | 23 | 1,010025 | 1,05 |
| 2027-03 | 31 | 5 | 26 | 1,015075125 | 1,05 |

Semua input skenario (L1.17) kosong; tanpa valas.

### Penjualan (K-10..K-16)
| Produk | Kanal | Volume Jan / Feb / Mar (kg) | Harga per kg | Potongan | Klaim | Retur |
|---|---|---|---|---|---|---|
| daging olahan beku | ritel modern | 9.000 / 6.000 / 11.500 | 68.000 | 8% | 1% | 1,5% |
| daging olahan beku | horeka dan institusi | 4.000 / 2.800 / 5.200 | 64.000 | 3% | 0% | 0% |
| daging olahan beku | distributor beku | 6.000 / 4.000 / 7.800 | 70.000 | 10% | 0% | 0% |
| daging olahan beku | daring | 1.500 / 1.100 / 2.000 | 72.000 | 5% | 0% | 1% |
| ikan olahan beku | ritel modern | 5.000 / 3.400 / 6.400 | 70.000 | 8% | 1% | 1,5% |
| ikan olahan beku | horeka dan institusi | 2.500 / 1.800 / 3.200 | 66.000 | 3% | 0% | 0% |
| ikan olahan beku | distributor beku | 4.000 / 2.700 / 5.100 | 71.000 | 10% | 0% | 0% |
| ikan olahan beku | daring | 800 / 600 / 1.000 | 74.000 | 5% | 0% | 1% |
| siap saji beku | ritel modern | 2.500 / 1.800 / 3.200 | 85.000 | 8% | 1% | 1,5% |
| siap saji beku | horeka dan institusi | 3.000 / 2.100 / 3.800 | 79.000 | 3% | 0% | 0% |
| siap saji beku | daring | 1.200 / 900 / 1.500 | 89.000 | 5% | 0% | 1% |

Ongkos kirim per kg: ritel modern 1.400, horeka dan institusi 1.100, distributor beku 700, daring 2.800. Komisi: distributor beku 2%, daring 6%. Promosi dasar Rp25.000.000 × indeks inflasi. Listing ritel modern Rp18 jt per bulan. Porsi kena PPN 100% semua kanal. Hari piutang: ritel modern 45, horeka dan institusi 30, distributor beku 21, daring 7. Cadangan kerugian: ritel modern 1%, horeka dan institusi 1,5%, distributor beku 2%, daring 0,5%.

### Produk ikutan (K-15, K-23a, K-23b)
| Produk ikutan | Tahap | Koefisien (porsi kg masuk tahap) daging olahan beku / ikan olahan beku / siap saji beku | Harga Jan / Feb / Mar | Biaya olah dan jual | Hari stok | Stok awal (kg) | Saldo awal |
|---|---|---|---|---|---|---|---|
| trimming dan potongan | penggilingan | 3% / 4% / 2% | 9.000 / 9.000 / 9.500 | 10% | 4 | 1.200 | 9.720.000 |
| produk turun kelas | pengemasan | 2% / 2,5% / 1,5% | 30.000 / 30.000 / 30.000 | 15% | 10 | 900 | 22.950.000 |

### Kapasitas dan shift (K-20, K-22, K-22a)
| Tahap | Lini | Shift dasar | Jam per shift | Henti | Shift cadangan | Biaya per shift tambahan (dasar) | Basis upah | Tarif borongan |
|---|---|---|---|---|---|---|---|---|
| thawing | 2 | 2 | 8 | 3% | kosong | kosong | JAM | - |
| penggilingan | 1 | 2 | 8 | 5% | kosong | kosong | JAM | - |
| pembentukan | 2 | 2 | 8 | 5% | kosong | kosong | BULANAN | - |
| pemasakan | 1 | 2 | 8 | 8% | 1 | 22.000.000 | BULANAN | - |
| pembekuan | 1 | 2 | 8 | 5% | 1 | 26.000.000 | JAM | - |
| pengemasan | 2 | 2 | 8 | 4% | kosong | kosong | BORONG | 350 |

Kapasitas normal 82%. Tarif jam harian Rp23.000 per jam orang (dasar Des 2026, × indeks upah).

| Produk | Tahap | Rendemen tahap | Jam mesin per kg masuk | Jam orang per kg masuk |
|---|---|---|---|---|
| daging olahan beku | thawing | 1 − drip 0,04 = 0,96 | 0,0012 | 0,004 |
| daging olahan beku | penggilingan | rendemen giling = 0,96 | 0,0035 | 0,006 |
| daging olahan beku | pembentukan | rendemen bentuk = 0,98 | 0,006 | 0,012 |
| daging olahan beku | pemasakan | 1 − susut masak 0,08 = 0,92 | 0,007 | 0,006 |
| daging olahan beku | pembekuan | rendemen beku = 0,99 | 0,0072 | 0,004 |
| daging olahan beku | pengemasan | 1 − reject 0,03 = 0,97 | 0,005 | 0,015 |
| ikan olahan beku | thawing | 1 − drip 0,05 = 0,95 | 0,001 | 0,004 |
| ikan olahan beku | penggilingan | rendemen giling = 0,95 | 0,003 | 0,006 |
| ikan olahan beku | pembentukan | rendemen bentuk = 0,97 | 0,0065 | 0,014 |
| ikan olahan beku | pemasakan | 1 − susut masak 0,07 = 0,93 | 0,0068 | 0,006 |
| ikan olahan beku | pembekuan | rendemen beku = 0,99 | 0,007 | 0,004 |
| ikan olahan beku | pengemasan | 1 − reject 0,035 = 0,965 | 0,0055 | 0,016 |
| siap saji beku | thawing | 1 − drip 0,03 = 0,97 | 0,0015 | 0,005 |
| siap saji beku | penggilingan | rendemen giling = 0,97 | 0,002 | 0,004 |
| siap saji beku | pembentukan | rendemen bentuk = 0,98 | 0,008 | 0,02 |
| siap saji beku | pemasakan | 1 − susut masak 0,1 = 0,9 | 0,0095 | 0,01 |
| siap saji beku | pembekuan | rendemen beku = 0,985 | 0,009 | 0,005 |
| siap saji beku | pengemasan | 1 − reject 0,025 = 0,975 | 0,0045 | 0,014 |

| Produk | Hari stok jadi | Kedaluwarsa | Hari WIP | Luas (m²) | Berat per pak (g) | Stok jadi awal (kg) | Saldo jadi awal | WIP awal |
|---|---|---|---|---|---|---|---|---|
| daging olahan beku | 14 | 0,5% | 1 | 500 | 500 | 9.500 | 494.000.000 | 42.000.000 |
| ikan olahan beku | 12 | 0,8% | 1 | 350 | 400 | 5.000 | 252.500.000 | 25.000.000 |
| siap saji beku | 10 | 1,2% | 1 | 300 | 1.000 | 2.300 | 151.800.000 | 21.000.000 |

### Bahan dan energi (K-24..K-28)
| Produk | Protein per kg masuk thawing | Rework bentuk | Pengisi dan bumbu per kg jadi | Minyak per kg jadi | Kemasan primer per kg jadi | Karton per kg jadi |
|---|---|---|---|---|---|---|
| daging olahan beku | 0,8 | 3% | 0,22 | 0,03 | 1 ÷ (500 ÷ 1.000) = 2 | 0,05 ÷ (500 ÷ 1.000) = 0,1 |
| ikan olahan beku | 0,85 | 4% | 0,18 | 0,04 | 1 ÷ (400 ÷ 1.000) = 2,5 | 0,041666666667 ÷ (400 ÷ 1.000) = 0,104166666668 |
| siap saji beku | 0,6 | 2% | 0,38 | 0,02 | 1 ÷ (1.000 ÷ 1.000) = 1 | 0,083333333333 ÷ (1.000 ÷ 1.000) = 0,083333333333 |

| Bahan | Harga Jan / Feb / Mar (setelah glazing) | Penyimpangan takaran | Hari stok | Stok awal | Saldo awal |
|---|---|---|---|---|---|
| protein bahan baku | 35.789,4737 / 35.789,4737 / 37.368,4211 | 0,5% | 10 | 17.000 | 608.600.000 |
| bahan pengisi dan bumbu | 15.000,0000 / 15.000,0000 / 15.000,0000 | 1% | 20 | 4.500 | 67.500.000 |
| minyak goreng | 19.000,0000 / 19.000,0000 / 19.000,0000 | 2% | 15 | 900 | 17.100.000 |
| kemasan primer | 950,0000 / 950,0000 / 950,0000 | 1% | 30 | 85.000 | 80.750.000 |
| karton kemasan | 7.500,0000 / 7.500,0000 / 7.500,0000 | 0,5% | 30 | 3.000 | 22.500.000 |

Harga protein per kg netto: 34.000 / 34.000 / 35.500; glazing 5%; harga per kg protein bersih = harga netto ÷ (1 − 0,05).

| Produk | Tahap | Energi | Pemakaian per kg masuk |
|---|---|---|---|
| daging olahan beku | pemasakan | gas | 0,045 |
| daging olahan beku | pembekuan | listrik pembekuan | 0,28 |
| daging olahan beku | pengemasan | listrik pembekuan | 0,02 |
| ikan olahan beku | pemasakan | gas | 0,04 |
| ikan olahan beku | pembekuan | listrik pembekuan | 0,27 |
| ikan olahan beku | pengemasan | listrik pembekuan | 0,02 |
| siap saji beku | pemasakan | gas | 0,06 |
| siap saji beku | pembekuan | listrik pembekuan | 0,32 |
| siap saji beku | pemasakan | uap | 0,35 |
| siap saji beku | pengemasan | listrik pembekuan | 0,02 |

Harga energi dasar Des 2026 (× indeks inflasi): gas Rp7.500, listrik pembekuan Rp1.450, uap Rp320.

### Overhead pabrik (K-29..K-32)
| Pool | Dasar per bulan | Tarif per jam mesin | Porsi variabel | Basis |
|---|---|---|---|---|
| SDM tidak langsung | dihitung | - | 20% | jam orang |
| staf pabrik | dihitung | - | kosong | jam orang |
| penyusutan pabrik | dihitung | - | kosong | jam mesin |
| listrik pabrik | 18.000.000 | 18.000 | 60% | jam mesin |
| air dan utilitas | 6.000.000 | 4.000 | 50% | jam mesin |
| pemeliharaan mesin | 9.000.000 | 7.000 | 40% | jam mesin |
| pemeliharaan bangunan | 4.000.000 | - | kosong | luas |
| rumah tangga pabrik | 3.000.000 | - | kosong | jam orang |
| mutu dan sanitasi | 8.000.000 | - | 30% | kg barang jadi |
| asuransi pabrik | 2.500.000 | - | kosong | jam mesin |

### SDM (K-50..K-58)
| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Utang THR awal | Utang gaji awal | Utang BPJS awal |
|---|---|---|---|---|---|---|---|
| LANGSUNG | 24 | 4.300.000 | 500.000 | 10% | 68.000.000 | 34.000.000 | 3.000.000 |
| TIDAK_LANGSUNG | 8 | 4.000.000 | 300.000 | 5% | 21.000.000 | 5.400.000 | 1.200.000 |
| STAF_PABRIK | 5 | 7.000.000 | 1.000.000 | 0% | 30.000.000 | 6.300.000 | 1.300.000 |
| JUAL | 7 | 5.000.000 | 1.000.000 | 0% | 31.000.000 | 6.800.000 | 1.600.000 |
| UMUM | 6 | 8.000.000 | 2.000.000 | 0% | 45.000.000 | 9.600.000 | 2.000.000 |

Faktor THR dan bonus 1 untuk semua kelompok; THR dibayar bulan 3, bonus bulan 12. BPJS: Kesehatan 4% (batas Rp12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas Rp10 jt). Hari gaji belum dibayar 5, hari BPJS belum disetor 10, hari akrual 5. Imbalan kerja Rp6 jt per bulan; pesangon Rp8 jt dibayar Februari.

### Beban umum, aset, sewa, pendanaan, pajak
- Beban umum dasar (departemen keuangan dan umum): sewa_kantor Rp9.000.000, atk Rp2.000.000, profesional Rp15.000.000 (× indeks inflasi).
- Aset **lini produksi beku**: tujuan PABRIK, umur 120 bulan, nilai sisa 0, perolehan 2022-04, harga 2.400.000.000, akumulasi 900.000.000.
- Aset **freezer spiral baru**: tujuan PABRIK, umur 96 bulan, nilai sisa 60.000.000, capex 2027-01 250.000.000, 2027-02 150.000.000, siap pakai 2027-02.
- Aset **kendaraan berpendingin**: tujuan JUAL, umur 96 bulan, nilai sisa 90.000.000, perolehan 2023-01, harga 540.000.000, akumulasi 210.000.000. Dilepas 2027-03 dengan hasil 300.000.000.
- Aset **peralatan kantor**: tujuan UMUM, umur 36 bulan, nilai sisa 0, perolehan 2025-07, harga 60.000.000, akumulasi 30.000.000.
- Sewa gudang beku sewaan: tujuan PABRIK, mulai 2027-02, 24 bulan, Rp25.000.000 per bulan di muka, diskonto 12% per tahun.
- Biaya dibayar di muka: saldo awal 12.000.000 (sisa masa kosong, jadi 12 bulan), pembayaran Rp24 jt di Januari, masa manfaat 12 bulan.
- kredit investasi (berjangka): saldo awal 1.500.000.000, bunga 12%, angsuran Rp25 jt per bulan. rekening koran (revolver): saldo awal 200.000.000, bunga 15%, plafon 800.000.000. Kas minimum 400.000.000.
- PPN 11%; porsi PPN masukan 90%. PPh 22%; koreksi fiskal Rp4 jt per bulan; PPh 25 Rp30 jt per bulan. Pendapatan bunga Rp500 rb per bulan; pendapatan lain-lain Rp2 jt di Februari. Dividen Rp200 jt di Maret.

### Saldo pembuka 31 Des 2026 (dari `saldo_awal.csv`, selaras `tb_awal.csv`)
| Pos | Nilai |
|---|---|
| Kas | 650.000.000 |
| Piutang usaha | 2.650.000.000 |
| Cadangan kerugian piutang | (33.000.000) |
| Persediaan bahan | 796.450.000 |
| Barang dalam proses | 88.000.000 |
| Barang jadi | 898.300.000 |
| Persediaan produk ikutan | 32.670.000 |
| Biaya dibayar di muka | 12.000.000 |
| Aset tetap neto | 1.860.000.000 |
| **Jumlah aset** | **6.954.420.000** |
| Utang usaha bahan | 820.000.000 |
| Utang lain-lain | 160.000.000 |
| Akrual | 30.000.000 |
| Utang THR | 195.000.000 |
| Utang gaji | 62.100.000 |
| Utang BPJS | 9.100.000 |
| Liabilitas imbalan kerja | 260.000.000 |
| Saldo PPN kurang bayar | 45.000.000 |
| Pinjaman bank | 1.700.000.000 |
| **Jumlah liabilitas** | **3.281.200.000** |
| Modal disetor | 1.500.000.000 |
| Saldo laba | 2.173.220.000 |

Aset modal kerja pembuka 4.444.420.000; liabilitas modal kerja pembuka 1.581.200.000. Aset − liabilitas − ekuitas = 0.

## 3. Hitungan tangan Januari 2027 (2027-01, 31 hari)

### 3.1 Rencana barang jadi dan alur massa (K-23, K-21)
- **daging olahan beku**: jual 20.500; target stok = jual bulan berikut 13.900 × 14 ÷ 31 = 6.277,4194; dihapus = 9.500,0000 × 0,005 = 47,5000; produksi = 20.500 + 6.277,4194 + 47,5000 − 9.500,0000 = **17.324,9194**; stok akhir = **6.277,4194**.
- **ikan olahan beku**: jual 12.300; target stok = jual bulan berikut 8.500 × 12 ÷ 31 = 3.290,3226; dihapus = 5.000,0000 × 0,008 = 40,0000; produksi = 12.300 + 3.290,3226 + 40,0000 − 5.000,0000 = **10.630,3226**; stok akhir = **3.290,3226**.
- **siap saji beku**: jual 6.700; target stok = jual bulan berikut 4.800 × 10 ÷ 31 = 1.548,3871; dihapus = 2.300,0000 × 0,012 = 27,6000; produksi = 6.700 + 1.548,3871 + 27,6000 − 2.300,0000 = **5.975,9871**; stok akhir = **1.548,3871**.

| Produk | Tahap | Kg masuk = keluar ÷ rendemen | Keluar bagus | Produk ikutan | Susut tak terpakai |
|---|---|---|---|---|---|
| daging olahan beku | thawing | 20.843,9084 ÷ 0,96 = **21.712,4046** | 20.843,9084 | 0,0000 | 868,4962 |
| daging olahan beku | penggilingan | 20.010,1521 ÷ 0,96 = **20.843,9084** | 20.010,1521 | 625,3173 | 208,4391 |
| daging olahan beku | pembentukan | 19.609,9491 ÷ 0,98 = **20.010,1521** | 19.609,9491 | 0,0000 | 400,2030 |
| daging olahan beku | pemasakan | 18.041,1531 ÷ 0,92 = **19.609,9491** | 18.041,1531 | 0,0000 | 1.568,7959 |
| daging olahan beku | pembekuan | 17.860,7416 ÷ 0,99 = **18.041,1531** | 17.860,7416 | 0,0000 | 180,4115 |
| daging olahan beku | pengemasan | 17.324,9194 ÷ 0,97 = **17.860,7416** | 17.324,9194 | 357,2148 | 178,6074 |
| ikan olahan beku | thawing | 12.983,9145 ÷ 0,95 = **13.667,2784** | 12.983,9145 | 0,0000 | 683,3639 |
| ikan olahan beku | penggilingan | 12.334,7188 ÷ 0,95 = **12.983,9145** | 12.334,7188 | 519,3566 | 129,8391 |
| ikan olahan beku | pembentukan | 11.964,6772 ÷ 0,97 = **12.334,7188** | 11.964,6772 | 0,0000 | 370,0416 |
| ikan olahan beku | pemasakan | 11.127,1498 ÷ 0,93 = **11.964,6772** | 11.127,1498 | 0,0000 | 837,5274 |
| ikan olahan beku | pembekuan | 11.015,8783 ÷ 0,99 = **11.127,1498** | 11.015,8783 | 0,0000 | 111,2715 |
| ikan olahan beku | pengemasan | 10.630,3226 ÷ 0,965 = **11.015,8783** | 10.630,3226 | 275,3970 | 110,1588 |
| siap saji beku | thawing | 7.273,2495 ÷ 0,97 = **7.498,1954** | 7.273,2495 | 0,0000 | 224,9459 |
| siap saji beku | penggilingan | 7.055,0520 ÷ 0,97 = **7.273,2495** | 7.055,0520 | 145,4650 | 72,7325 |
| siap saji beku | pembentukan | 6.913,9510 ÷ 0,98 = **7.055,0520** | 6.913,9510 | 0,0000 | 141,1010 |
| siap saji beku | pemasakan | 6.222,5559 ÷ 0,9 = **6.913,9510** | 6.222,5559 | 0,0000 | 691,3951 |
| siap saji beku | pembekuan | 6.129,2175 ÷ 0,985 = **6.222,5559** | 6.129,2175 | 0,0000 | 93,3383 |
| siap saji beku | pengemasan | 5.975,9871 ÷ 0,975 = **6.129,2175** | 5.975,9871 | 91,9383 | 61,2922 |

### 3.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
| Tahap | Jam per shift | Jam tersedia shift dasar | Jam mesin dibutuhkan | Utilisasi | Kekurangan jam | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| thawing | 25 × 8 × 2 × 0,97 = 388,00 | 2 × 388,00 = 776,00 | 21.712,40 × 0,0012 + 13.667,28 × 0,001 + 7.498,20 × 0,0015 = **50,9695** | 0,065682 | 0,0000 | 0 (cadangan kosong) | 0 |
| penggilingan | 25 × 8 × 1 × 0,95 = 190,00 | 2 × 190,00 = 380,00 | 20.843,91 × 0,0035 + 12.983,91 × 0,003 + 7.273,25 × 0,002 = **126,4519** | 0,332768 | 0,0000 | 0 (cadangan kosong) | 0 |
| pembentukan | 25 × 8 × 2 × 0,95 = 380,00 | 2 × 380,00 = 760,00 | 20.010,15 × 0,006 + 12.334,72 × 0,0065 + 7.055,05 × 0,008 = **256,6770** | 0,337733 | 0,0000 | 0 (cadangan kosong) | 0 |
| pemasakan | 25 × 8 × 1 × 0,92 = 184,00 | 2 × 184,00 = 368,00 | 19.609,95 × 0,007 + 11.964,68 × 0,0068 + 6.913,95 × 0,0095 = **284,3120** | 0,772587 | 0,0000 | min(1; bulat ke atas 0) = **0** | 0 × 22.000.000 × 1,05 = 0,00 |
| pembekuan | 25 × 8 × 1 × 0,95 = 190,00 | 2 × 190,00 = 380,00 | 18.041,15 × 0,0072 + 11.127,15 × 0,007 + 6.222,56 × 0,009 = **263,7894** | 0,694183 | 0,0000 | min(1; bulat ke atas 0) = **0** | 0 × 26.000.000 × 1,05 = 0,00 |
| pengemasan | 25 × 8 × 2 × 0,96 = 384,00 | 2 × 384,00 = 768,00 | 17.860,74 × 0,005 + 11.015,88 × 0,0055 + 6.129,22 × 0,0045 = **177,4725** | 0,231084 | 0,0000 | 0 (cadangan kosong) | 0 |

Utilisasi penentu = **0,772587**; faktor serap = min(1; 0,772587 ÷ 0,82) = **0,942179**.

| Produk | Jam mesin (enam tahap) | Jam orang (enam tahap) |
|---|---|---|
| daging olahan beku | 26,0549 + 72,9537 + 120,0609 + 137,2696 + 129,8963 + 89,3037 = **575,5391** | 86,8496 + 125,0635 + 240,1218 + 117,6597 + 72,1646 + 267,9111 = **909,7703** |
| ikan olahan beku | 13,6673 + 38,9517 + 80,1757 + 81,3598 + 77,8900 + 60,5873 = **352,6319** | 54,6691 + 77,9035 + 172,6861 + 71,7881 + 44,5086 + 176,2541 = **597,8094** |
| siap saji beku | 11,2473 + 14,5465 + 56,4404 + 65,6825 + 56,0030 + 27,5815 = **231,5012** | 37,4910 + 29,0930 + 141,1010 + 69,1395 + 31,1128 + 85,8090 = **393,7463** |
| Jumlah | 1.159,6722 | 1.901,3261 |

Jam orang per tahap: thawing 179,0097; penggilingan 232,0599; pembentukan 553,9089; pemasakan 258,5873; pembekuan 147,7860; pengemasan 529,9742.

### 3.3 Produk ikutan (K-23a, K-23b, K-15)
- **trimming dan potongan** (kg masuk penggilingan): terbentuk = 20.843,91 × 0,03 + 12.983,91 × 0,04 + 7.273,25 × 0,02 = **1.290,1388** kg; NRV = 9.000 × (1 − 0,1) = 8.100,00; nilai masuk = 1.290,1388 × 8.100,00 = 10.450.124,47. Target stok = terbentuk bulan berikut 1.492,5363 × 4 ÷ 31 = 192,5853; terjual = max(0; 1.200,0000 + 1.290,1388 − 192,5853) = **2.297,5535** kg; rata-rata = (9.720.000,00 + 10.450.124,47) ÷ (1.200,0000 + 1.290,1388) = 8.100,000000; beban pokok ikutan = **18.610.183,29**; saldo akhir = 192,5853 kg, **1.559.941,18**. Penjualan = 2.297,5535 × 9.000 = **20.677.981,44**; beban olah dan jual = × 0,1 = **2.067.798,14**.
- **produk turun kelas** (kg masuk pengemasan): terbentuk = 17.860,74 × 0,02 + 11.015,88 × 0,025 + 6.129,22 × 0,015 = **724,5501** kg; NRV = 30.000 × (1 − 0,15) = 25.500,00; nilai masuk = 724,5501 × 25.500,00 = 18.476.026,35. Target stok = terbentuk bulan berikut 837,9866 × 10 ÷ 31 = 270,3183; terjual = max(0; 900,0000 + 724,5501 − 270,3183) = **1.354,2318** kg; rata-rata = (22.950.000,00 + 18.476.026,35) ÷ (900,0000 + 724,5501) = 25.500,000000; beban pokok ikutan = **34.532.910,76**; saldo akhir = 270,3183 kg, **6.893.115,59**. Penjualan = 1.354,2318 × 30.000 = **40.626.953,84**; beban olah dan jual = × 0,15 = **6.094.043,08**.
- Kredit produk ikutan **daging olahan beku** = 625,3173 × 8.100,00 + 357,2148 × 25.500,00 = **14.174.047,97**.
- Kredit produk ikutan **ikan olahan beku** = 519,3566 × 8.100,00 + 275,3970 × 25.500,00 = **11.229.410,73**.
- Kredit produk ikutan **siap saji beku** = 145,4650 × 8.100,00 + 91,9383 × 25.500,00 = **3.522.692,13**.
- Jumlah kredit 28.926.150,83 = jumlah nilai masuk persediaan ikutan 28.926.150,83.

### 3.4 Bahan: pemakaian, pembelian, rata-rata tertimbang (K-24..K-27)
- Pemakaian **daging olahan beku**: protein = 21.712,40 × 0,8 × (1 − 0,03) × 1,005 = 16.933,0701; bahan pengisi dan bumbu = 17.324,92 × 0,22 × 1,01 = 3.849,5971; minyak goreng = 17.324,92 × 0,03 × 1,02 = 530,1425; kemasan primer = 17.324,92 × 2 × 1,01 = 34.996,3371; karton kemasan = 17.324,92 × 0,1 × 1,005 = 1.741,1544.
- Pemakaian **ikan olahan beku**: protein = 13.667,28 × 0,85 × (1 − 0,04) × 1,005 = 11.208,2617; bahan pengisi dan bumbu = 10.630,32 × 0,18 × 1,01 = 1.932,5926; minyak goreng = 10.630,32 × 0,04 × 1,02 = 433,7172; kemasan primer = 10.630,32 × 2,5 × 1,01 = 26.841,5645; karton kemasan = 10.630,32 × 0,104166667 × 1,005 = 1.112,8619.
- Pemakaian **siap saji beku**: protein = 7.498,20 × 0,6 × (1 − 0,02) × 1,005 = 4.430,9836; bahan pengisi dan bumbu = 5.975,99 × 0,38 × 1,01 = 2.293,5838; minyak goreng = 5.975,99 × 0,02 × 1,02 = 121,9101; kemasan primer = 5.975,99 × 1 × 1,01 = 6.035,7470; karton kemasan = 5.975,99 × 0,083333333 × 1,005 = 500,4889.

| Bahan | Pemakaian | Target stok akhir | Stok awal | Pembelian (satuan) | Harga | Pembelian (Rp) | Rata-rata | Pemakaian (Rp) | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| protein bahan baku | 32.572,3154 | 37.721,8266 × 10 ÷ 31 = 12.168,3312 | 17.000,0000 | 32.572,3154 + 12.168,3312 − 17.000,0000 = 27.740,6466 | 35.789,4737 | **992.823.139,87** | (608.600.000,00 + 992.823.139,87) ÷ (17.000,0000 + 27.740,6466) = 35.793,473344 | 1.165.876.302,39 | **435.546.837,48** |
| bahan pengisi dan bumbu | 8.075,7736 | 9.240,2281 × 20 ÷ 31 = 5.961,4375 | 4.500,0000 | 8.075,7736 + 5.961,4375 − 4.500,0000 = 9.537,2111 | 15.000,0000 | **143.058.166,29** | (67.500.000,00 + 143.058.166,29) ÷ (4.500,0000 + 9.537,2111) = 15.000,000000 | 121.136.603,60 | **89.421.562,69** |
| minyak goreng | 1.085,7698 | 1.256,4564 × 15 ÷ 31 = 607,9628 | 900,0000 | 1.085,7698 + 607,9628 − 900,0000 = 793,7326 | 19.000,0000 | **15.080.919,92** | (17.100.000,00 + 15.080.919,92) ÷ (900,0000 + 793,7326) = 19.000,000000 | 20.629.626,78 | **11.551.293,14** |
| kemasan primer | 67.873,6486 | 78.805,5246 × 30 ÷ 31 = 76.263,4109 | 85.000,0000 | 67.873,6486 + 76.263,4109 − 85.000,0000 = 59.137,0595 | 950,0000 | **56.180.206,52** | (80.750.000,00 + 56.180.206,52) ÷ (85.000,0000 + 59.137,0595) = 950,000000 | 64.479.966,15 | **72.450.240,37** |
| karton kemasan | 3.354,5052 | 3.881,5096 × 30 ÷ 31 = 3.756,2996 | 3.000,0000 | 3.354,5052 + 3.756,2996 − 3.000,0000 = 4.110,8048 | 7.500,0000 | **30.831.036,25** | (22.500.000,00 + 30.831.036,25) ÷ (3.000,0000 + 4.110,8048) = 7.500,000000 | 25.158.789,07 | **28.172.247,17** |

Jumlah pembelian bahan = **1.237.973.468,84**.

### 3.5 Energi proses (K-28), indeks inflasi 1,005
- **daging olahan beku**: 19.609,95 × 0,045 × 7.500 × 1,005 [gas, pemasakan] = 6.651.449,60 + 18.041,15 × 0,28 × 1.450 × 1,005 [listrik pembekuan, pembekuan] = 7.361.331,71 + 17.860,74 × 0,02 × 1.450 × 1,005 [listrik pembekuan, pengemasan] = 520.551,31; jumlah **14.533.332,62**.
- **ikan olahan beku**: 11.964,68 × 0,04 × 7.500 × 1,005 [gas, pemasakan] = 3.607.350,18 + 11.127,15 × 0,27 × 1.450 × 1,005 [listrik pembekuan, pembekuan] = 4.378.060,55 + 11.015,88 × 0,02 × 1.450 × 1,005 [listrik pembekuan, pengemasan] = 321.057,77; jumlah **8.306.468,51**.
- **siap saji beku**: 6.913,95 × 0,06 × 7.500 × 1,005 [gas, pemasakan] = 3.126.834,33 + 6.222,56 × 0,32 × 1.450 × 1,005 [listrik pembekuan, pembekuan] = 2.901.702,25 + 6.913,95 × 0,35 × 320 × 1,005 [uap, pemasakan] = 778.234,32 + 6.129,22 × 0,02 × 1.450 × 1,005 [listrik pembekuan, pengemasan] = 178.636,05; jumlah **6.985.406,95**.
- Jumlah energi proses = 29.825.208,08.

### 3.6 SDM per kelompok (K-51..K-58), indeks upah 1,05
Upah harian dan borongan (hanya LANGSUNG, K-52): jam orang tahap JAM (179,0097 + 232,0599 + 147,7860) × 23.000 × 1,05 = 13.496.363,61; borongan = kg keluar pengemasan 33.931,2290 × 350 × 1,05 = 12.469.726,67; biaya shift tambahan = 0,00; jumlah **25.966.090,28**.

| Kelompok | Dasar upah per orang | Gaji bulanan | Upah harian, borongan, shift | THR | Bonus | BPJS (5 program) | Biaya SDM | Utang gaji akhir | Utang BPJS akhir | Utang THR akhir | THR dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.040.000 | 24 × 5.040.000 × 1,1 = 133.056.000 | 25.966.090,28 | 10.080.000,00 | 10.080.000,00 | 12.386.304,00 | **191.568.394,28** | 25.648.724,24 | 3.995.581,94 | 78.080.000,00 | 0,00 | 10.080.000,00 |
| TIDAK_LANGSUNG | 4.515.000 | 8 × 4.515.000 × 1,05 = 37.926.000 | 0,00 | 3.010.000,00 | 3.010.000,00 | 3.698.688,00 | **47.644.688,00** | 6.117.096,77 | 1.193.125,16 | 24.010.000,00 | 0,00 | 3.010.000,00 |
| STAF_PABRIK | 8.400.000 | 5 × 8.400.000 × 1 = 42.000.000 | 0,00 | 3.500.000,00 | 3.500.000,00 | 4.300.800,00 | **53.300.800,00** | 6.774.193,55 | 1.387.354,84 | 33.500.000,00 | 0,00 | 3.500.000,00 |
| JUAL | 6.300.000 | 7 × 6.300.000 × 1 = 44.100.000 | 0,00 | 3.675.000,00 | 3.675.000,00 | 4.515.840,00 | **55.965.840,00** | 7.112.903,23 | 1.456.722,58 | 34.675.000,00 | 0,00 | 3.675.000,00 |
| UMUM | 10.500.000 | 6 × 10.500.000 × 1 = 63.000.000 | 0,00 | 5.250.000,00 | 5.250.000,00 | 6.391.200,00 | **79.891.200,00** | 10.161.290,32 | 2.061.677,42 | 50.250.000,00 | 0,00 | 5.250.000,00 |

THR dan bonus bulanan = orang × dasar upah ÷ 12. BPJS = orang × (min(dasar; 12 jt) × 4% + dasar × (3,7% + 0,24% + 0,3%) + min(dasar; 10 jt) × 2%). Utang gaji = (gaji bulanan + upah harian, borongan, shift) × 5 ÷ 31; utang BPJS = BPJS × 10 ÷ 31.

### 3.7 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Capex | Pindah dari AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|---|---|
| lini produksi beku | 2.400.000.000 | 0 | 0 | 20.000.000,00 | 2.400.000.000 | 920.000.000,00 | 0 | 0,00 |
| freezer spiral baru | 0 | 250.000.000 | 0 | 0,00 | 0 | 0,00 | 250.000.000 | 0,00 |
| kendaraan berpendingin | 540.000.000 | 0 | 0 | 4.687.500,00 | 540.000.000 | 214.687.500,00 | 0 | 0,00 |
| peralatan kantor | 60.000.000 | 0 | 0 | 1.666.666,67 | 60.000.000 | 31.666.666,67 | 0 | 0,00 |

Penyusutan = (harga − nilai sisa) ÷ umur. 
Sewa: liabilitas awal 0,00; penambahan 0,00; bunga 0,00; pembayaran 0; liabilitas akhir **0,00**; penyusutan hak guna 0,00; aset hak guna akhir **0,00**; porsi pokok 0,00.
Biaya dibayar di muka: awal 12.000.000,00 + bayar 24.000.000 − amortisasi (1.000.000,00 saldo pembuka + 2.000.000,00 pembayaran 2027) = **33.000.000,00**.

### 3.8 Pool overhead, tarif pool, faktor serap, alokasi (K-29..K-32)
| Pool (bagian dasar) | Nilai | Porsi variabel | Variabel | Tetap | Tetap terserap | Menganggur | Alokasi daging olahan beku | Alokasi ikan olahan beku | Alokasi siap saji beku |
|---|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 47.644.688,00 | 20% | 9.528.937,60 | 38.115.750,40 | 35.911.865,62 | 2.203.884,78 | 21.743.085,17 | 14.287.364,51 | 9.410.353,55 |
| staf pabrik | 53.300.800,00 | 0% | 0,00 | 53.300.800,00 | 50.218.902,87 | 3.081.897,13 | 24.029.370,18 | 15.789.680,63 | 10.399.852,06 |
| penyusutan pabrik | 20.000.000,00 | 0% | 0,00 | 20.000.000,00 | 18.843.583,16 | 1.156.416,84 | 9.351.969,61 | 5.729.936,39 | 3.761.677,17 |
| listrik pabrik | 18.090.000,00 | 60% | 10.854.000,00 | 7.236.000,00 | 6.817.608,39 | 418.391,61 | 8.770.324,79 | 5.373.563,56 | 3.527.720,03 |
| air dan utilitas | 6.030.000,00 | 50% | 3.015.000,00 | 3.015.000,00 | 2.840.670,16 | 174.329,84 | 2.906.137,80 | 1.780.585,85 | 1.168.946,51 |
| pemeliharaan mesin | 9.045.000,00 | 40% | 3.618.000,00 | 5.427.000,00 | 5.113.206,29 | 313.793,71 | 4.333.251,02 | 2.654.975,77 | 1.742.979,51 |
| pemeliharaan bangunan | 4.020.000,00 | 0% | 0,00 | 4.020.000,00 | 3.787.560,22 | 232.439,78 | 1.646.765,31 | 1.152.735,72 | 988.059,19 |
| rumah tangga pabrik | 3.015.000,00 | 0% | 0,00 | 3.015.000,00 | 2.840.670,16 | 174.329,84 | 1.359.239,47 | 893.155,21 | 588.275,48 |
| mutu dan sanitasi | 8.040.000,00 | 30% | 2.412.000,00 | 5.628.000,00 | 5.302.584,30 | 325.415,70 | 3.938.983,49 | 2.416.903,90 | 1.358.696,92 |
| asuransi pabrik | 2.512.500,00 | 0% | 0,00 | 2.512.500,00 | 2.367.225,13 | 145.274,87 | 1.174.841,18 | 719.823,26 | 472.560,69 |
| **Jumlah** | 171.697.988,00 |  | 29.427.937,60 | 142.270.050,40 | 134.043.876,32 | **8.226.174,08** | **79.253.968,02** | **50.798.724,79** | **33.419.121,12** |

Penyusutan pabrik = aset tetap PABRIK 20.000.000,00 + hak guna 0,00. Pool 4 sampai 10 = dasar × 1,005. Alokasi per produk = (variabel + tetap terserap) × basis produk ÷ jumlah basis.
Basis: jam orang 909,7703 / 597,8094 / 393,7463; jam mesin 575,5391 / 352,6319 / 231,5012; luas 500,0000 / 350,0000 / 300,0000; kg barang jadi 17.324,9194 / 10.630,3226 / 5.975,9871 (daging olahan beku / ikan olahan beku / siap saji beku).

Bagian mengikuti kegiatan (K-29a): listrik pabrik = 18.000 × 1.159,6722 × 1,005 = **20.978.470,72**; air dan utilitas = 4.000 × 1.159,6722 × 1,005 = **4.661.882,38**; pemeliharaan mesin = 7.000 × 1.159,6722 × 1,005 = **8.158.294,17**; jumlah 33.798.647,28. Per produk menurut jam mesin: daging olahan beku = **16.774.087,99**; ikan olahan beku = **10.277.456,11**; siap saji beku = **6.747.103,18**.
Overhead pabrik tunai (pool 4 sampai 10, dasar + mengikuti kegiatan) = **84.551.147,28**.

### 3.9 Upah langsung, biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)
- **daging olahan beku**: bahan = 16.933,0701 × 35.793,473344 + 3.849,5971 × 15.000,000000 + 530,1425 × 19.000,000000 + 34.996,3371 × 950,000000 + 1.741,1544 × 7.500,000000 = 720.215.236,42; upah langsung = 191.568.394,28 × 909,7703 ÷ 1.901,3261 = 91.664.046,76; energi 14.533.332,62; overhead = alokasi 79.253.968,02 + mengikuti kegiatan 16.774.087,99 = 96.028.056,01; kredit produk ikutan (14.174.047,97). Biaya produksi = **908.266.623,85**. WIP akhir = 908.266.623,85 × 1 ÷ 31 = **29.298.923,35**; biaya selesai = 908.266.623,85 + 42.000.000,00 − 29.298.923,35 = 920.967.700,50; biaya per kg = (494.000.000,00 + 920.967.700,50) ÷ (9.500,0000 + 17.324,9194) = 52.748,255523; beban pokok = 20.500 × 52.748,255523 = **1.081.339.238,21**; penghapusan = 47,5000 × 52.748,255523 = **2.505.542,14**; saldo barang jadi akhir = **331.122.920,15**. Biaya per pak = 52.748,255523 × 500 ÷ 1.000 = 26.374,1278.
- **ikan olahan beku**: bahan = 11.208,2617 × 35.793,473344 + 1.932,5926 × 15.000,000000 + 433,7172 × 19.000,000000 + 26.841,5645 × 950,000000 + 1.112,8619 × 7.500,000000 = 472.258.082,67; upah langsung = 191.568.394,28 × 597,8094 ÷ 1.901,3261 = 60.232.374,49; energi 8.306.468,51; overhead = alokasi 50.798.724,79 + mengikuti kegiatan 10.277.456,11 = 61.076.180,89; kredit produk ikutan (11.229.410,73). Biaya produksi = **590.643.695,83**. WIP akhir = 590.643.695,83 × 1 ÷ 31 = **19.053.022,45**; biaya selesai = 590.643.695,83 + 25.000.000,00 − 19.053.022,45 = 596.590.673,38; biaya per kg = (252.500.000,00 + 596.590.673,38) ÷ (5.000,0000 + 10.630,3226) = 54.323,298128; beban pokok = 12.300 × 54.323,298128 = **668.176.566,97**; penghapusan = 40,0000 × 54.323,298128 = **2.172.931,93**; saldo barang jadi akhir = **178.741.174,49**. Biaya per pak = 54.323,298128 × 400 ÷ 1.000 = 21.729,3193.
- **siap saji beku**: bahan = 4.430,9836 × 35.793,473344 + 2.293,5838 × 15.000,000000 + 121,9101 × 19.000,000000 + 6.035,7470 × 950,000000 + 500,4889 × 7.500,000000 = 204.807.968,90; upah langsung = 191.568.394,28 × 393,7463 ÷ 1.901,3261 = 39.671.973,02; energi 6.985.406,95; overhead = alokasi 33.419.121,12 + mengikuti kegiatan 6.747.103,18 = 40.166.224,29; kredit produk ikutan (3.522.692,13). Biaya produksi = **288.108.881,04**. WIP akhir = 288.108.881,04 × 1 ÷ 31 = **9.293.834,87**; biaya selesai = 288.108.881,04 + 21.000.000,00 − 9.293.834,87 = 299.815.046,16; biaya per kg = (151.800.000,00 + 299.815.046,16) ÷ (2.300,0000 + 5.975,9871) = 54.569,327004; beban pokok = 6.700 × 54.569,327004 = **365.614.490,93**; penghapusan = 27,6000 × 54.569,327004 = **1.506.113,43**; saldo barang jadi akhir = **84.494.441,81**. Biaya per pak = 54.569,327004 × 1.000 ÷ 1.000 = 54.569,3270.
- Beban pokok penjualan (K-37) = produk 2.115.130.296,11 + menganggur 8.226.174,08 + penghapusan 6.184.587,49 + produk ikutan 53.143.094,06 = **2.182.684.151,74**.

### 3.10 Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor = volume × harga | Potongan | Klaim | Retur = % × (kotor − potongan) | Neto |
|---|---|---|---|---|---|---|
| daging olahan beku | ritel modern | 9.000 × 68.000 = 612.000.000 | 48.960.000,00 | 6.120.000,00 | 8.445.600,00 | **548.474.400,00** |
| daging olahan beku | horeka dan institusi | 4.000 × 64.000 = 256.000.000 | 7.680.000,00 | 0,00 | 0,00 | **248.320.000,00** |
| daging olahan beku | distributor beku | 6.000 × 70.000 = 420.000.000 | 42.000.000,00 | 0,00 | 0,00 | **378.000.000,00** |
| daging olahan beku | daring | 1.500 × 72.000 = 108.000.000 | 5.400.000,00 | 0,00 | 1.026.000,00 | **101.574.000,00** |
| ikan olahan beku | ritel modern | 5.000 × 70.000 = 350.000.000 | 28.000.000,00 | 3.500.000,00 | 4.830.000,00 | **313.670.000,00** |
| ikan olahan beku | horeka dan institusi | 2.500 × 66.000 = 165.000.000 | 4.950.000,00 | 0,00 | 0,00 | **160.050.000,00** |
| ikan olahan beku | distributor beku | 4.000 × 71.000 = 284.000.000 | 28.400.000,00 | 0,00 | 0,00 | **255.600.000,00** |
| ikan olahan beku | daring | 800 × 74.000 = 59.200.000 | 2.960.000,00 | 0,00 | 562.400,00 | **55.677.600,00** |
| siap saji beku | ritel modern | 2.500 × 85.000 = 212.500.000 | 17.000.000,00 | 2.125.000,00 | 2.932.500,00 | **190.442.500,00** |
| siap saji beku | horeka dan institusi | 3.000 × 79.000 = 237.000.000 | 7.110.000,00 | 0,00 | 0,00 | **229.890.000,00** |
| siap saji beku | daring | 1.200 × 89.000 = 106.800.000 | 5.340.000,00 | 0,00 | 1.014.600,00 | **100.445.400,00** |

Neto per kanal: ritel modern 1.052.586.900,00; horeka dan institusi 638.260.000,00; distributor beku 633.600.000,00; daring 257.697.000,00. Penjualan produk ikutan 61.304.935,28. **Pendapatan bersih = 2.643.448.835,28**.
Harga bersih per pak (memo K-111) = neto produk ÷ volume jual × berat ÷ 1.000: daging olahan beku 62.261,8732 × 500 ÷ 1.000 = 31.130,9366; ikan olahan beku 63.820,9431 × 400 ÷ 1.000 = 25.528,3772; siap saji beku 77.728,0448 × 1.000 ÷ 1.000 = 77.728,0448.

### 3.11 Beban penjualan (K-40..K-44, K-90, K-15)
- Pengiriman = 16.500 × 1.400 + 9.500 × 1.100 + 10.000 × 700 + 3.500 × 2.800 = 50.350.000,00.
- Komisi = 633.600.000,00 × 0,02 + 257.697.000,00 × 0,06 = 28.133.820,00. Promosi = 25.000.000 × 1,005 = 25.125.000,00. Listing = 18.000.000.
- Piutang akhir: ritel modern = 1.052.586.900,00 × 1,11 × 45 ÷ 31 = 1.696.023.085,65; horeka dan institusi = 638.260.000,00 × 1,11 × 30 ÷ 31 = 685.614.774,19; distributor beku = 633.600.000,00 × 1,11 × 21 ÷ 31 = 476.426.322,58; daring = 257.697.000,00 × 1,11 × 7 ÷ 31 = 64.590.506,13. Cadangan: ritel modern × 0,01 = 16.960.230,86; horeka dan institusi × 0,015 = 10.284.221,61; distributor beku × 0,02 = 9.528.526,45; daring × 0,005 = 322.952,53. Beban kerugian piutang = 37.095.931,45 − 33.000.000,00 = 4.095.931,45.
- Biaya SDM JUAL 55.965.840,00; penyusutan JUAL 4.687.500,00; beban olah dan jual produk ikutan 8.161.841,22.
- **Beban penjualan = 194.519.932,67**.

### 3.12 Beban umum, lain-lain, keuangan, pajak (K-45, K-57, K-65, K-70, K-83..K-87)
- Beban umum tunai = 26.000.000 × 1,005 = 26.130.000,00; SDM UMUM 79.891.200,00; penyusutan UMUM 1.666.666,67; imbalan kerja 6.000.000; amortisasi dibayar di muka 3.000.000,00. **Beban umum = 116.687.866,67**.
- Lain-lain = laba pelepasan 0,00 + input lain-lain 0 = **0,00**.
- Laba usaha = 2.643.448.835,28 − 2.182.684.151,74 − 194.519.932,67 − 116.687.866,67 + 0,00 = **149.556.884,20**. Penyusutan total 26.354.166,67; EBITDA **175.911.050,87**.
- Bunga kredit investasi = 1.500.000.000 × 12% ÷ 12 = 15.000.000,00; bunga rekening koran = 200.000.000,00 × 15% ÷ 12 = 2.500.000,00; bunga sewa 0,00; pendapatan bunga 500.000. Beban keuangan bersih = **17.000.000,00**.
- Laba sebelum pajak = **132.556.884,20**. Penghasilan kena pajak kumulatif = 136.556.884,20; PPh tahun berjalan = max(0; ·) × 22% = **30.042.514,52**; beban pajak kini bulan ini = **30.042.514,52**. Pajak tangguhan 0.
- Laba bersih = 132.556.884,20 − 30.042.514,52 = **102.514.369,68**. Utang PPh (bertanda) = 0,00 + 30.042.514,52 − 30.000.000 = **42.514,52**.

### 3.13 PPN (K-80..K-82)
- PPN keluaran = (2.582.143.900,00 + 61.304.935,28) × 0,11 = **290.779.371,88**.
- Dasar pembelian non-bahan = beban umum tunai 26.130.000,00 + overhead tunai 84.551.147,28 + energi 29.825.208,08 + pengiriman 50.350.000,00 + promosi 25.125.000,00 + listing 18.000.000 + olah ikutan 8.161.841,22 = **242.143.196,57**.
- PPN masukan = (1.237.973.468,84 + 242.143.196,57 + capex 250.000.000) × 0,11 × 0,9 = **171.281.549,88**.
- Setoran = saldo kurang bayar bulan lalu (bila positif) = 45.000.000,00. Saldo PPN (bertanda) = 45.000.000,00 + 290.779.371,88 − 171.281.549,88 − 45.000.000,00 = **119.497.822,00**.

### 3.14 Modal kerja (K-90..K-96)
- Utang usaha bahan = 1.237.973.468,84 × 1,099 × 20 ÷ 31 = 877.763.124,04. Utang lain-lain = 242.143.196,57 × 1,099 × 20 ÷ 31 = 171.687.337,44.
- Akrual = (26.130.000,00 + 84.551.147,28 + 29.825.208,08) × 5 ÷ 31 = 22.662.315,38. Liabilitas imbalan kerja = 260.000.000 + 6.000.000 − 0 = 266.000.000.
- Persediaan = bahan 637.142.180,85 + WIP 57.645.780,67 + barang jadi 594.358.536,45 + produk ikutan 8.453.056,77 = 1.297.599.554,73.
- Aset modal kerja = piutang 2.922.654.688,55 − cadangan 37.095.931,45 + persediaan + dibayar di muka 33.000.000,00 = **4.216.158.311,83** (PPN dan PPh lebih bayar tidak di sini).
- Liabilitas modal kerja = 877.763.124,04 + 171.687.337,44 + akrual 22.662.315,38 + THR 220.515.000,00 + gaji 55.814.208,11 + BPJS 10.094.461,94 + bonus 25.515.000,00 + imbalan 266.000.000 + PPh bertanda 42.514,52 + PPN bertanda 119.497.822,00 = **1.769.591.783,43**.

### 3.15 Arus kas dan rekening koran (K-103, K-71)
- Operasi = laba bersih 102.514.369,68 + penyusutan 26.354.166,67 − laba pelepasan 0,00 − kenaikan aset modal kerja (4.216.158.311,83 − 4.444.420.000,00) + kenaikan liabilitas modal kerja (1.769.591.783,43 − 1.581.200.000,00) = **545.522.007,94**.
- Investasi = hasil pelepasan 0 − capex 250.000.000 = **-250.000.000,00**.
- Pendanaan sebelum rekening koran = − angsuran 25.000.000 − pokok sewa 0,00 − dividen 0 = **-25.000.000,00**.
- Kas sebelum rekening koran = 650.000.000,00 + 545.522.007,94 + -250.000.000,00 + -25.000.000,00 = 920.522.007,94; kas minimum 400.000.000; kelebihan melunasi rekening koran 200.000.000,00 (saldo bulan lalu 200.000.000,00). Pendanaan = **-225.000.000,00**. Arus kas bersih = **70.522.007,94**. Kas akhir = **720.522.007,94**.
- Pemeriksaan metode langsung: kas awal + kas masuk 2.662.073.518,61 − kas keluar 2.591.551.510,67 = 720.522.007,94 (selisih 0,00).

### 3.16 Neraca (K-102)
- Jumlah aset = kas 720.522.007,94 + aset modal kerja 4.216.158.311,83 + aset tetap neto (3.000.000.000 − 1.166.354.166,67) + AdP 250.000.000 + hak guna 0,00 = **7.020.326.153,11**.
- Jumlah liabilitas = liabilitas modal kerja 1.769.591.783,43 + kredit investasi 1.475.000.000 + rekening koran 0,00 + liabilitas sewa 0,00 = **3.244.591.783,43**.
- Ekuitas = modal 1.500.000.000 + saldo laba (2.173.220.000,00 + 102.514.369,68 − dividen 0 = 2.275.734.369,68) = **3.775.734.369,68**. Selisih aset − liabilitas − ekuitas = 0,00.

## 4. Hitungan tangan Februari 2027 (2027-02, 28 hari)

### 4.1 Rencana barang jadi dan alur massa (K-23, K-21)
- **daging olahan beku**: jual 13.900; target stok = jual bulan berikut 26.500 × 14 ÷ 28 = 13.250,0000; dihapus = 6.277,4194 × 0,005 = 31,3871; produksi = 13.900 + 13.250,0000 + 31,3871 − 6.277,4194 = **20.903,9677**; stok akhir = **13.250,0000**.
- **ikan olahan beku**: jual 8.500; target stok = jual bulan berikut 15.700 × 12 ÷ 28 = 6.728,5714; dihapus = 3.290,3226 × 0,008 = 26,3226; produksi = 8.500 + 6.728,5714 + 26,3226 − 3.290,3226 = **11.964,5714**; stok akhir = **6.728,5714**.
- **siap saji beku**: jual 4.800; target stok = jual bulan berikut 8.500 × 10 ÷ 28 = 3.035,7143; dihapus = 1.548,3871 × 0,012 = 18,5806; produksi = 4.800 + 3.035,7143 + 18,5806 − 1.548,3871 = **6.305,9078**; stok akhir = **3.035,7143**.

| Produk | Tahap | Kg masuk = keluar ÷ rendemen | Keluar bagus | Produk ikutan | Susut tak terpakai |
|---|---|---|---|---|---|
| daging olahan beku | thawing | 25.149,9231 ÷ 0,96 = **26.197,8366** | 25.149,9231 | 0,0000 | 1.047,9135 |
| daging olahan beku | penggilingan | 24.143,9262 ÷ 0,96 = **25.149,9231** | 24.143,9262 | 754,4977 | 251,4992 |
| daging olahan beku | pembentukan | 23.661,0477 ÷ 0,98 = **24.143,9262** | 23.661,0477 | 0,0000 | 482,8785 |
| daging olahan beku | pemasakan | 21.768,1638 ÷ 0,92 = **23.661,0477** | 21.768,1638 | 0,0000 | 1.892,8838 |
| daging olahan beku | pembekuan | 21.550,4822 ÷ 0,99 = **21.768,1638** | 21.550,4822 | 0,0000 | 217,6816 |
| daging olahan beku | pengemasan | 20.903,9677 ÷ 0,97 = **21.550,4822** | 20.903,9677 | 431,0096 | 215,5048 |
| ikan olahan beku | thawing | 14.613,5709 ÷ 0,95 = **15.382,7062** | 14.613,5709 | 0,0000 | 769,1353 |
| ikan olahan beku | penggilingan | 13.882,8923 ÷ 0,95 = **14.613,5709** | 13.882,8923 | 584,5428 | 146,1357 |
| ikan olahan beku | pembentukan | 13.466,4056 ÷ 0,97 = **13.882,8923** | 13.466,4056 | 0,0000 | 416,4868 |
| ikan olahan beku | pemasakan | 12.523,7572 ÷ 0,93 = **13.466,4056** | 12.523,7572 | 0,0000 | 942,6484 |
| ikan olahan beku | pembekuan | 12.398,5196 ÷ 0,99 = **12.523,7572** | 12.398,5196 | 0,0000 | 125,2376 |
| ikan olahan beku | pengemasan | 11.964,5714 ÷ 0,965 = **12.398,5196** | 11.964,5714 | 309,9630 | 123,9852 |
| siap saji beku | thawing | 7.674,7892 ÷ 0,97 = **7.912,1538** | 7.674,7892 | 0,0000 | 237,3646 |
| siap saji beku | penggilingan | 7.444,5455 ÷ 0,97 = **7.674,7892** | 7.444,5455 | 153,4958 | 76,7479 |
| siap saji beku | pembentukan | 7.295,6546 ÷ 0,98 = **7.444,5455** | 7.295,6546 | 0,0000 | 148,8909 |
| siap saji beku | pemasakan | 6.566,0891 ÷ 0,9 = **7.295,6546** | 6.566,0891 | 0,0000 | 729,5655 |
| siap saji beku | pembekuan | 6.467,5978 ÷ 0,985 = **6.566,0891** | 6.467,5978 | 0,0000 | 98,4913 |
| siap saji beku | pengemasan | 6.305,9078 ÷ 0,975 = **6.467,5978** | 6.305,9078 | 97,0140 | 64,6760 |

### 4.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
| Tahap | Jam per shift | Jam tersedia shift dasar | Jam mesin dibutuhkan | Utilisasi | Kekurangan jam | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| thawing | 23 × 8 × 2 × 0,97 = 356,96 | 2 × 356,96 = 713,92 | 26.197,84 × 0,0012 + 15.382,71 × 0,001 + 7.912,15 × 0,0015 = **58,6883** | 0,082206 | 0,0000 | 0 (cadangan kosong) | 0 |
| penggilingan | 23 × 8 × 1 × 0,95 = 174,80 | 2 × 174,80 = 349,60 | 25.149,92 × 0,0035 + 14.613,57 × 0,003 + 7.674,79 × 0,002 = **147,2150** | 0,421096 | 0,0000 | 0 (cadangan kosong) | 0 |
| pembentukan | 23 × 8 × 2 × 0,95 = 349,60 | 2 × 349,60 = 699,20 | 24.143,93 × 0,006 + 13.882,89 × 0,0065 + 7.444,55 × 0,008 = **294,6587** | 0,421423 | 0,0000 | 0 (cadangan kosong) | 0 |
| pemasakan | 23 × 8 × 1 × 0,92 = 169,28 | 2 × 169,28 = 338,56 | 23.661,05 × 0,007 + 13.466,41 × 0,0068 + 7.295,65 × 0,0095 = **326,5076** | 0,964401 | 0,0000 | min(1; bulat ke atas 0) = **0** | 0 × 22.000.000 × 1,05 = 0,00 |
| pembekuan | 23 × 8 × 1 × 0,95 = 174,80 | 2 × 174,80 = 349,60 | 21.768,16 × 0,0072 + 12.523,76 × 0,007 + 6.566,09 × 0,009 = **303,4919** | 0,868112 | 0,0000 | min(1; bulat ke atas 0) = **0** | 0 × 26.000.000 × 1,05 = 0,00 |
| pengemasan | 23 × 8 × 2 × 0,96 = 353,28 | 2 × 353,28 = 706,56 | 21.550,48 × 0,005 + 12.398,52 × 0,0055 + 6.467,60 × 0,0045 = **205,0485** | 0,290207 | 0,0000 | 0 (cadangan kosong) | 0 |

Utilisasi penentu = **0,964401**; faktor serap = min(1; 0,964401 ÷ 0,82) = **1**.

| Produk | Jam mesin (enam tahap) | Jam orang (enam tahap) |
|---|---|---|
| daging olahan beku | 31,4374 + 88,0247 + 144,8636 + 165,6273 + 156,7308 + 107,7524 = **694,4362** | 104,7913 + 150,8995 + 289,7271 + 141,9663 + 87,0727 + 323,2572 = **1.097,7142** |
| ikan olahan beku | 15,3827 + 43,8407 + 90,2388 + 91,5716 + 87,6663 + 68,1919 = **396,8919** | 61,5308 + 87,6814 + 194,3605 + 80,7984 + 50,0950 + 198,3763 = **672,8425** |
| siap saji beku | 11,8682 + 15,3496 + 59,5564 + 69,3087 + 59,0948 + 29,1042 = **244,2819** | 39,5608 + 30,6992 + 148,8909 + 72,9565 + 32,8304 + 90,5464 = **415,4842** |
| Jumlah | 1.335,6100 | 2.186,0409 |

Jam orang per tahap: thawing 205,8829; penggilingan 269,2801; pembentukan 632,9785; pemasakan 295,7213; pembekuan 169,9981; pengemasan 612,1799.

### 4.3 Produk ikutan (K-23a, K-23b, K-15)
- **trimming dan potongan** (kg masuk penggilingan): terbentuk = 25.149,92 × 0,03 + 14.613,57 × 0,04 + 7.674,79 × 0,02 = **1.492,5363** kg; NRV = 9.000 × (1 − 0,1) = 8.100,00; nilai masuk = 1.492,5363 × 8.100,00 = 12.089.544,13. Target stok = terbentuk bulan berikut 1.851,0859 × 4 ÷ 28 = 264,4408; terjual = max(0; 192,5853 + 1.492,5363 − 264,4408) = **1.420,6808** kg; rata-rata = (1.559.941,18 + 12.089.544,13) ÷ (192,5853 + 1.492,5363) = 8.100,000000; beban pokok ikutan = **11.507.514,52**; saldo akhir = 264,4408 kg, **2.141.970,79**. Penjualan = 1.420,6808 × 9.000 = **12.786.127,24**; beban olah dan jual = × 0,1 = **1.278.612,72**.
- **produk turun kelas** (kg masuk pengemasan): terbentuk = 21.550,48 × 0,02 + 12.398,52 × 0,025 + 6.467,60 × 0,015 = **837,9866** kg; NRV = 30.000 × (1 − 0,15) = 25.500,00; nilai masuk = 837,9866 × 25.500,00 = 21.368.658,33. Target stok = terbentuk bulan berikut 1.039,3905 × 10 ÷ 28 = 371,2109; terjual = max(0; 270,3183 + 837,9866 − 371,2109) = **737,0940** kg; rata-rata = (6.893.115,59 + 21.368.658,33) ÷ (270,3183 + 837,9866) = 25.500,000000; beban pokok ikutan = **18.795.896,45**; saldo akhir = 371,2109 kg, **9.465.877,47**. Penjualan = 737,0940 × 30.000 = **22.112.819,36**; beban olah dan jual = × 0,15 = **3.316.922,90**.
- Kredit produk ikutan **daging olahan beku** = 754,4977 × 8.100,00 + 431,0096 × 25.500,00 = **17.102.177,24**.
- Kredit produk ikutan **ikan olahan beku** = 584,5428 × 8.100,00 + 309,9630 × 25.500,00 = **12.638.853,22**.
- Kredit produk ikutan **siap saji beku** = 153,4958 × 8.100,00 + 97,0140 × 25.500,00 = **3.717.171,99**.
- Jumlah kredit 33.458.202,46 = jumlah nilai masuk persediaan ikutan 33.458.202,46.

### 4.4 Bahan: pemakaian, pembelian, rata-rata tertimbang (K-24..K-27)
- Pemakaian **daging olahan beku**: protein = 26.197,84 × 0,8 × (1 − 0,03) × 1,005 = 20.431,1688; bahan pengisi dan bumbu = 20.903,97 × 0,22 × 1,01 = 4.644,8616; minyak goreng = 20.903,97 × 0,03 × 1,02 = 639,6614; kemasan primer = 20.903,97 × 2 × 1,01 = 42.226,0148; karton kemasan = 20.903,97 × 0,1 × 1,005 = 2.100,8488.
- Pemakaian **ikan olahan beku**: protein = 15.382,71 × 0,85 × (1 − 0,04) × 1,005 = 12.615,0497; bahan pengisi dan bumbu = 11.964,57 × 0,18 × 1,01 = 2.175,1591; minyak goreng = 11.964,57 × 0,04 × 1,02 = 488,1545; kemasan primer = 11.964,57 × 2,5 × 1,01 = 30.210,5429; karton kemasan = 11.964,57 × 0,104166667 × 1,005 = 1.252,5411.
- Pemakaian **siap saji beku**: protein = 7.912,15 × 0,6 × (1 − 0,02) × 1,005 = 4.675,6081; bahan pengisi dan bumbu = 6.305,91 × 0,38 × 1,01 = 2.420,2074; minyak goreng = 6.305,91 × 0,02 × 1,02 = 128,6405; kemasan primer = 6.305,91 × 1 × 1,01 = 6.368,9669; karton kemasan = 6.305,91 × 0,083333333 × 1,005 = 528,1198.

| Bahan | Pemakaian | Target stok akhir | Stok awal | Pembelian (satuan) | Harga | Pembelian (Rp) | Rata-rata | Pemakaian (Rp) | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| protein bahan baku | 37.721,8266 | 46.747,5252 × 10 ÷ 28 = 16.695,5447 | 12.168,3312 | 37.721,8266 + 16.695,5447 − 12.168,3312 = 42.249,0402 | 35.789,4737 | **1.512.070.912,22** | (435.546.837,48 + 1.512.070.912,22) ÷ (12.168,3312 + 42.249,0402) = 35.790,368053 | 1.350.078.058,92 | **597.539.690,78** |
| bahan pengisi dan bumbu | 9.240,2281 | 11.527,2986 × 20 ÷ 28 = 8.233,7847 | 5.961,4375 | 9.240,2281 + 8.233,7847 − 5.961,4375 = 11.512,5753 | 15.000,0000 | **172.688.629,95** | (89.421.562,69 + 172.688.629,95) ÷ (5.961,4375 + 11.512,5753) = 15.000,000000 | 138.603.422,17 | **123.506.770,47** |
| minyak goreng | 1.256,4564 | 1.558,0294 × 15 ÷ 28 = 834,6586 | 607,9628 | 1.256,4564 + 834,6586 − 607,9628 = 1.483,1523 | 19.000,0000 | **28.179.892,99** | (11.551.293,14 + 28.179.892,99) ÷ (607,9628 + 1.483,1523) = 19.000,000000 | 23.872.672,49 | **15.858.513,63** |
| kemasan primer | 78.805,5246 | 97.532,9981 × 30 ÷ 28 = 104.499,6409 | 76.263,4109 | 78.805,5246 + 104.499,6409 − 76.263,4109 = 107.041,7546 | 950,0000 | **101.689.666,83** | (72.450.240,37 + 101.689.666,83) ÷ (76.263,4109 + 107.041,7546) = 950,000000 | 74.865.248,38 | **99.274.658,81** |
| karton kemasan | 3.881,5096 | 4.812,4246 × 30 ÷ 28 = 5.156,1692 | 3.756,2996 | 3.881,5096 + 5.156,1692 − 3.756,2996 = 5.281,3792 | 7.500,0000 | **39.610.343,64** | (28.172.247,17 + 39.610.343,64) ÷ (3.756,2996 + 5.281,3792) = 7.500,000000 | 29.111.322,08 | **38.671.268,73** |

Jumlah pembelian bahan = **1.854.239.445,62**.

### 4.5 Energi proses (K-28), indeks inflasi 1,010025
- **daging olahan beku**: 23.661,05 × 0,045 × 7.500 × 1,010025 [gas, pemasakan] = 8.065.659,26 + 21.768,16 × 0,28 × 1.450 × 1,010025 [listrik pembekuan, pembekuan] = 8.926.474,21 + 21.550,48 × 0,02 × 1.450 × 1,010025 [listrik pembekuan, pengemasan] = 631.229,25; jumlah **17.623.362,72**.
- **ikan olahan beku**: 13.466,41 × 0,04 × 7.500 × 1,010025 [gas, pemasakan] = 4.080.421,89 + 12.523,76 × 0,27 × 1.450 × 1,010025 [listrik pembekuan, pembekuan] = 4.952.204,02 + 12.398,52 × 0,02 × 1.450 × 1,010025 [listrik pembekuan, pengemasan] = 363.161,63; jumlah **9.395.787,54**.
- **siap saji beku**: 7.295,65 × 0,06 × 7.500 × 1,010025 [gas, pemasakan] = 3.315.957,08 + 6.566,09 × 0,32 × 1.450 × 1,010025 [listrik pembekuan, pembekuan] = 3.077.208,17 + 7.295,65 × 0,35 × 320 × 1,010025 [uap, pemasakan] = 825.304,87 + 6.467,60 × 0,02 × 1.450 × 1,010025 [listrik pembekuan, pengemasan] = 189.440,63; jumlah **7.407.910,75**.
- Jumlah energi proses = 34.427.061,01.

### 4.6 SDM per kelompok (K-51..K-58), indeks upah 1,05
Upah harian dan borongan (hanya LANGSUNG, K-52): jam orang tahap JAM (205,8829 + 269,2801 + 169,9981) × 23.000 × 1,05 = 15.580.642,75; borongan = kg keluar pengemasan 39.174,4470 × 350 × 1,05 = 14.396.609,27; biaya shift tambahan = 0,00; jumlah **29.977.252,02**.

| Kelompok | Dasar upah per orang | Gaji bulanan | Upah harian, borongan, shift | THR | Bonus | BPJS (5 program) | Biaya SDM | Utang gaji akhir | Utang BPJS akhir | Utang THR akhir | THR dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.040.000 | 24 × 5.040.000 × 1,1 = 133.056.000 | 29.977.252,02 | 10.080.000,00 | 10.080.000,00 | 12.386.304,00 | **195.579.556,02** | 29.113.080,72 | 4.423.680,00 | 88.160.000,00 | 0,00 | 20.160.000,00 |
| TIDAK_LANGSUNG | 4.515.000 | 8 × 4.515.000 × 1,05 = 37.926.000 | 0,00 | 3.010.000,00 | 3.010.000,00 | 3.698.688,00 | **47.644.688,00** | 6.772.500,00 | 1.320.960,00 | 27.020.000,00 | 0,00 | 6.020.000,00 |
| STAF_PABRIK | 8.400.000 | 5 × 8.400.000 × 1 = 42.000.000 | 0,00 | 3.500.000,00 | 3.500.000,00 | 4.300.800,00 | **53.300.800,00** | 7.500.000,00 | 1.536.000,00 | 37.000.000,00 | 0,00 | 7.000.000,00 |
| JUAL | 6.300.000 | 7 × 6.300.000 × 1 = 44.100.000 | 0,00 | 3.675.000,00 | 3.675.000,00 | 4.515.840,00 | **55.965.840,00** | 7.875.000,00 | 1.612.800,00 | 38.350.000,00 | 0,00 | 7.350.000,00 |
| UMUM | 10.500.000 | 6 × 10.500.000 × 1 = 63.000.000 | 0,00 | 5.250.000,00 | 5.250.000,00 | 6.391.200,00 | **79.891.200,00** | 11.250.000,00 | 2.282.571,43 | 55.500.000,00 | 0,00 | 10.500.000,00 |

THR dan bonus bulanan = orang × dasar upah ÷ 12. BPJS = orang × (min(dasar; 12 jt) × 4% + dasar × (3,7% + 0,24% + 0,3%) + min(dasar; 10 jt) × 2%). Utang gaji = (gaji bulanan + upah harian, borongan, shift) × 5 ÷ 28; utang BPJS = BPJS × 10 ÷ 28.

### 4.7 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Capex | Pindah dari AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|---|---|
| lini produksi beku | 2.400.000.000 | 0 | 0 | 20.000.000,00 | 2.400.000.000 | 940.000.000,00 | 0 | 0,00 |
| freezer spiral baru | 0 | 150.000.000 | 400.000.000 | 3.541.666,67 | 400.000.000 | 3.541.666,67 | 0 | 0,00 |
| kendaraan berpendingin | 540.000.000 | 0 | 0 | 4.687.500,00 | 540.000.000 | 219.375.000,00 | 0 | 0,00 |
| peralatan kantor | 60.000.000 | 0 | 0 | 1.666.666,67 | 60.000.000 | 33.333.333,33 | 0 | 0,00 |

Penyusutan = (harga − nilai sisa) ÷ umur. 
Sewa: liabilitas awal 0,00; penambahan 536.395.528,26 (nilai kini anuitas di muka 24 × 25.000.000, 1% per bulan); bunga 0,00; pembayaran 25.000.000; liabilitas akhir **511.395.528,26**; penyusutan hak guna 22.349.813,68; aset hak guna akhir **514.045.714,58**; porsi pokok 25.000.000,00.
Biaya dibayar di muka: awal 33.000.000,00 + bayar 0 − amortisasi (1.000.000,00 saldo pembuka + 2.000.000,00 pembayaran 2027) = **30.000.000,00**.

### 4.8 Pool overhead, tarif pool, faktor serap, alokasi (K-29..K-32)
| Pool (bagian dasar) | Nilai | Porsi variabel | Variabel | Tetap | Tetap terserap | Menganggur | Alokasi daging olahan beku | Alokasi ikan olahan beku | Alokasi siap saji beku |
|---|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 47.644.688,00 | 20% | 9.528.937,60 | 38.115.750,40 | 38.115.750,40 | 0,00 | 23.924.643,68 | 14.664.580,19 | 9.055.464,13 |
| staf pabrik | 53.300.800,00 | 0% | 0,00 | 53.300.800,00 | 53.300.800,00 | 0,00 | 26.764.844,13 | 16.405.477,47 | 10.130.478,40 |
| penyusutan pabrik | 45.891.480,34 | 0% | 0,00 | 45.891.480,34 | 45.891.480,34 | 0,00 | 23.860.786,56 | 13.637.182,99 | 8.393.510,80 |
| listrik pabrik | 18.180.450,00 | 60% | 10.908.270,00 | 7.272.180,00 | 7.272.180,00 | 0,00 | 9.452.731,39 | 5.402.530,53 | 3.325.188,08 |
| air dan utilitas | 6.060.150,00 | 50% | 3.030.075,00 | 3.030.075,00 | 3.030.075,00 | 0,00 | 3.150.910,46 | 1.800.843,51 | 1.108.396,03 |
| pemeliharaan mesin | 9.090.225,00 | 40% | 3.636.090,00 | 5.454.135,00 | 5.454.135,00 | 0,00 | 4.726.365,70 | 2.701.265,26 | 1.662.594,04 |
| pemeliharaan bangunan | 4.040.100,00 | 0% | 0,00 | 4.040.100,00 | 4.040.100,00 | 0,00 | 1.756.565,22 | 1.229.595,65 | 1.053.939,13 |
| rumah tangga pabrik | 3.030.075,00 | 0% | 0,00 | 3.030.075,00 | 3.030.075,00 | 0,00 | 1.521.543,49 | 932.628,16 | 575.903,35 |
| mutu dan sanitasi | 8.080.200,00 | 30% | 2.424.060,00 | 5.656.140,00 | 5.656.140,00 | 0,00 | 4.311.694,31 | 2.467.836,50 | 1.300.669,20 |
| asuransi pabrik | 2.525.062,50 | 0% | 0,00 | 2.525.062,50 | 2.525.062,50 | 0,00 | 1.312.879,36 | 750.351,46 | 461.831,68 |
| **Jumlah** | 197.843.230,84 |  | 29.527.432,60 | 168.315.798,24 | 168.315.798,24 | **0,00** | **100.782.964,30** | **59.992.291,72** | **37.067.974,83** |

Penyusutan pabrik = aset tetap PABRIK 23.541.666,67 + hak guna 22.349.813,68. Pool 4 sampai 10 = dasar × 1,010025. Alokasi per produk = (variabel + tetap terserap) × basis produk ÷ jumlah basis.
Basis: jam orang 1.097,7142 / 672,8425 / 415,4842; jam mesin 694,4362 / 396,8919 / 244,2819; luas 500,0000 / 350,0000 / 300,0000; kg barang jadi 20.903,9677 / 11.964,5714 / 6.305,9078 (daging olahan beku / ikan olahan beku / siap saji beku).

Bagian mengikuti kegiatan (K-29a): listrik pabrik = 18.000 × 1.335,6100 × 1,010025 = **24.281.991,46**; air dan utilitas = 4.000 × 1.335,6100 × 1,010025 = **5.395.998,10**; pemeliharaan mesin = 7.000 × 1.335,6100 × 1,010025 = **9.442.996,68**; jumlah 39.120.986,24. Per produk menurut jam mesin: daging olahan beku = **20.340.540,24**; ikan olahan beku = **11.625.252,53**; siap saji beku = **7.155.193,47**.
Overhead pabrik tunai (pool 4 sampai 10, dasar + mengikuti kegiatan) = **90.127.248,74**.

### 4.9 Upah langsung, biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)
- **daging olahan beku**: bahan = 20.431,1688 × 35.790,368053 + 4.644,8616 × 15.000,000000 + 639,6614 × 19.000,000000 + 42.226,0148 × 950,000000 + 2.100,8488 × 7.500,000000 = 868.936.621,65; upah langsung = 195.579.556,02 × 1.097,7142 ÷ 2.186,0409 = 98.209.714,14; energi 17.623.362,72; overhead = alokasi 100.782.964,30 + mengikuti kegiatan 20.340.540,24 = 121.123.504,53; kredit produk ikutan (17.102.177,24). Biaya produksi = **1.088.791.025,81**. WIP akhir = 1.088.791.025,81 × 1 ÷ 28 = **38.885.393,78**; biaya selesai = 1.088.791.025,81 + 29.298.923,35 − 38.885.393,78 = 1.079.204.555,38; biaya per kg = (331.122.920,15 + 1.079.204.555,38) ÷ (6.277,4194 + 20.903,9677) = 51.885,780167; beban pokok = 13.900 × 51.885,780167 = **721.212.344,32**; penghapusan = 31,3871 × 51.885,780167 = **1.628.544,00**; saldo barang jadi akhir = **687.486.587,21**. Biaya per pak = 51.885,780167 × 500 ÷ 1.000 = 25.942,8901.
- **ikan olahan beku**: bahan = 12.615,0497 × 35.790,368053 + 2.175,1591 × 15.000,000000 + 488,1545 × 19.000,000000 + 30.210,5429 × 950,000000 + 1.252,5411 × 7.500,000000 = 531.493.667,67; upah langsung = 195.579.556,02 × 672,8425 ÷ 2.186,0409 = 60.197.520,49; energi 9.395.787,54; overhead = alokasi 59.992.291,72 + mengikuti kegiatan 11.625.252,53 = 71.617.544,25; kredit produk ikutan (12.638.853,22). Biaya produksi = **660.065.666,73**. WIP akhir = 660.065.666,73 × 1 ÷ 28 = **23.573.773,81**; biaya selesai = 660.065.666,73 + 19.053.022,45 − 23.573.773,81 = 655.544.915,36; biaya per kg = (178.741.174,49 + 655.544.915,36) ÷ (3.290,3226 + 11.964,5714) = 54.689,733625; beban pokok = 8.500 × 54.689,733625 = **464.862.735,82**; penghapusan = 26,3226 × 54.689,733625 = **1.439.574,92**; saldo barang jadi akhir = **367.983.779,11**. Biaya per pak = 54.689,733625 × 400 ÷ 1.000 = 21.875,8935.
- **siap saji beku**: bahan = 4.675,6081 × 35.790,368053 + 2.420,2074 × 15.000,000000 + 128,6405 × 19.000,000000 + 6.368,9669 × 950,000000 + 528,1198 × 7.500,000000 = 216.100.434,72; upah langsung = 195.579.556,02 × 415,4842 ÷ 2.186,0409 = 37.172.321,39; energi 7.407.910,75; overhead = alokasi 37.067.974,83 + mengikuti kegiatan 7.155.193,47 = 44.223.168,30; kredit produk ikutan (3.717.171,99). Biaya produksi = **301.186.663,16**. WIP akhir = 301.186.663,16 × 1 ÷ 28 = **10.756.666,54**; biaya selesai = 301.186.663,16 + 9.293.834,87 − 10.756.666,54 = 299.723.831,49; biaya per kg = (84.494.441,81 + 299.723.831,49) ÷ (1.548,3871 + 6.305,9078) = 48.918,238579; beban pokok = 4.800 × 48.918,238579 = **234.807.545,18**; penghapusan = 18,5806 × 48.918,238579 = **908.932,43**; saldo barang jadi akhir = **148.501.795,69**. Biaya per pak = 48.918,238579 × 1.000 ÷ 1.000 = 48.918,2386.
- Beban pokok penjualan (K-37) = produk 1.420.882.625,31 + menganggur 0,00 + penghapusan 3.977.051,36 + produk ikutan 30.303.410,97 = **1.455.163.087,65**.

### 4.10 Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor = volume × harga | Potongan | Klaim | Retur = % × (kotor − potongan) | Neto |
|---|---|---|---|---|---|---|
| daging olahan beku | ritel modern | 6.000 × 68.000 = 408.000.000 | 32.640.000,00 | 4.080.000,00 | 5.630.400,00 | **365.649.600,00** |
| daging olahan beku | horeka dan institusi | 2.800 × 64.000 = 179.200.000 | 5.376.000,00 | 0,00 | 0,00 | **173.824.000,00** |
| daging olahan beku | distributor beku | 4.000 × 70.000 = 280.000.000 | 28.000.000,00 | 0,00 | 0,00 | **252.000.000,00** |
| daging olahan beku | daring | 1.100 × 72.000 = 79.200.000 | 3.960.000,00 | 0,00 | 752.400,00 | **74.487.600,00** |
| ikan olahan beku | ritel modern | 3.400 × 70.000 = 238.000.000 | 19.040.000,00 | 2.380.000,00 | 3.284.400,00 | **213.295.600,00** |
| ikan olahan beku | horeka dan institusi | 1.800 × 66.000 = 118.800.000 | 3.564.000,00 | 0,00 | 0,00 | **115.236.000,00** |
| ikan olahan beku | distributor beku | 2.700 × 71.000 = 191.700.000 | 19.170.000,00 | 0,00 | 0,00 | **172.530.000,00** |
| ikan olahan beku | daring | 600 × 74.000 = 44.400.000 | 2.220.000,00 | 0,00 | 421.800,00 | **41.758.200,00** |
| siap saji beku | ritel modern | 1.800 × 85.000 = 153.000.000 | 12.240.000,00 | 1.530.000,00 | 2.111.400,00 | **137.118.600,00** |
| siap saji beku | horeka dan institusi | 2.100 × 79.000 = 165.900.000 | 4.977.000,00 | 0,00 | 0,00 | **160.923.000,00** |
| siap saji beku | daring | 900 × 89.000 = 80.100.000 | 4.005.000,00 | 0,00 | 760.950,00 | **75.334.050,00** |

Neto per kanal: ritel modern 716.063.800,00; horeka dan institusi 449.983.000,00; distributor beku 424.530.000,00; daring 191.579.850,00. Penjualan produk ikutan 34.898.946,60. **Pendapatan bersih = 1.817.055.596,60**.
Harga bersih per pak (memo K-111) = neto produk ÷ volume jual × berat ÷ 1.000: daging olahan beku 62.299,3669 × 500 ÷ 1.000 = 31.149,6835; ikan olahan beku 63.861,1529 × 400 ÷ 1.000 = 25.544,4612; siap saji beku 77.786,5938 × 1.000 ÷ 1.000 = 77.786,5938.

### 4.11 Beban penjualan (K-40..K-44, K-90, K-15)
- Pengiriman = 11.200 × 1.400 + 6.700 × 1.100 + 6.700 × 700 + 2.600 × 2.800 = 35.020.000,00.
- Komisi = 424.530.000,00 × 0,02 + 191.579.850,00 × 0,06 = 19.985.391,00. Promosi = 25.000.000 × 1,010025 = 25.250.625,00. Listing = 18.000.000.
- Piutang akhir: ritel modern = 716.063.800,00 × 1,11 × 45 ÷ 28 = 1.277.406.671,79; horeka dan institusi = 449.983.000,00 × 1,11 × 30 ÷ 28 = 535.158.353,57; distributor beku = 424.530.000,00 × 1,11 × 21 ÷ 28 = 353.421.225,00; daring = 191.579.850,00 × 1,11 × 7 ÷ 28 = 53.163.408,38. Cadangan: ritel modern × 0,01 = 12.774.066,72; horeka dan institusi × 0,015 = 8.027.375,30; distributor beku × 0,02 = 7.068.424,50; daring × 0,005 = 265.817,04. Beban kerugian piutang = 28.135.683,56 − 37.095.931,45 = -8.960.247,89.
- Biaya SDM JUAL 55.965.840,00; penyusutan JUAL 4.687.500,00; beban olah dan jual produk ikutan 4.595.535,63.
- **Beban penjualan = 154.544.643,74**.

### 4.12 Beban umum, lain-lain, keuangan, pajak (K-45, K-57, K-65, K-70, K-83..K-87)
- Beban umum tunai = 26.000.000 × 1,010025 = 26.260.650,00; SDM UMUM 79.891.200,00; penyusutan UMUM 1.666.666,67; imbalan kerja 6.000.000; amortisasi dibayar di muka 3.000.000,00. **Beban umum = 116.818.516,67**.
- Lain-lain = laba pelepasan 0,00 + input lain-lain 2.000.000 = **2.000.000,00**.
- Laba usaha = 1.817.055.596,60 − 1.455.163.087,65 − 154.544.643,74 − 116.818.516,67 + 2.000.000,00 = **92.529.348,55**. Penyusutan total 52.245.647,01; EBITDA **144.774.995,56**.
- Bunga kredit investasi = 1.475.000.000 × 12% ÷ 12 = 14.750.000,00; bunga rekening koran = 0,00 × 15% ÷ 12 = 0,00; bunga sewa 0,00; pendapatan bunga 500.000. Beban keuangan bersih = **14.250.000,00**.
- Laba sebelum pajak = **78.279.348,55**. Penghasilan kena pajak kumulatif = 218.836.232,75; PPh tahun berjalan = max(0; ·) × 22% = **48.143.971,20**; beban pajak kini bulan ini = **18.101.456,68**. Pajak tangguhan 0.
- Laba bersih = 78.279.348,55 − 18.101.456,68 = **60.177.891,87**. Utang PPh (bertanda) = 42.514,52 + 18.101.456,68 − 30.000.000 = **-11.856.028,80**.

### 4.13 PPN (K-80..K-82)
- PPN keluaran = (1.782.156.650,00 + 34.898.946,60) × 0,11 = **199.876.115,63**.
- Dasar pembelian non-bahan = beban umum tunai 26.260.650,00 + overhead tunai 90.127.248,74 + energi 34.427.061,01 + pengiriman 35.020.000,00 + promosi 25.250.625,00 + listing 18.000.000 + olah ikutan 4.595.535,63 = **233.681.120,38**.
- PPN masukan = (1.854.239.445,62 + 233.681.120,38 + capex 150.000.000) × 0,11 × 0,9 = **221.554.136,03**.
- Setoran = saldo kurang bayar bulan lalu (bila positif) = 119.497.822,00. Saldo PPN (bertanda) = 119.497.822,00 + 199.876.115,63 − 221.554.136,03 − 119.497.822,00 = **-21.678.020,41**.

### 4.14 Modal kerja (K-90..K-96)
- Utang usaha bahan = 1.854.239.445,62 × 1,099 × 20 ÷ 28 = 1.455.577.964,81. Utang lain-lain = 233.681.120,38 × 1,099 × 20 ÷ 28 = 183.439.679,50.
- Akrual = (26.260.650,00 + 90.127.248,74 + 34.427.061,01) × 5 ÷ 28 = 26.931.242,81. Liabilitas imbalan kerja = 266.000.000 + 6.000.000 − 8.000.000 = 264.000.000.
- Persediaan = bahan 874.850.902,43 + WIP 73.215.834,13 + barang jadi 1.203.972.162,00 + produk ikutan 11.607.848,26 = 2.163.646.746,82.
- Aset modal kerja = piutang 2.219.149.658,73 − cadangan 28.135.683,56 + persediaan + dibayar di muka 30.000.000,00 = **4.384.660.721,99** (PPN dan PPh lebih bayar tidak di sini).
- Liabilitas modal kerja = 1.455.577.964,81 + 183.439.679,50 + akrual 26.931.242,81 + THR 246.030.000,00 + gaji 62.510.580,72 + BPJS 11.176.011,43 + bonus 51.030.000,00 + imbalan 264.000.000 + PPh bertanda -11.856.028,80 + PPN bertanda -21.678.020,41 = **2.267.161.430,07**.

### 4.15 Arus kas dan rekening koran (K-103, K-71)
- Operasi = laba bersih 60.177.891,87 + penyusutan 52.245.647,01 − laba pelepasan 0,00 − kenaikan aset modal kerja (4.384.660.721,99 − 4.216.158.311,83) + kenaikan liabilitas modal kerja (2.267.161.430,07 − 1.769.591.783,43) = **441.490.775,35**.
- Investasi = hasil pelepasan 0 − capex 150.000.000 = **-150.000.000,00**.
- Pendanaan sebelum rekening koran = − angsuran 25.000.000 − pokok sewa 25.000.000,00 − dividen 0 = **-50.000.000,00**.
- Kas sebelum rekening koran = 720.522.007,94 + 441.490.775,35 + -150.000.000,00 + -50.000.000,00 = 962.012.783,29; kas minimum 400.000.000; kelebihan melunasi rekening koran 0,00 (saldo bulan lalu 0,00). Pendanaan = **-50.000.000,00**. Arus kas bersih = **241.490.775,35**. Kas akhir = **962.012.783,29**.
- Pemeriksaan metode langsung: kas awal + kas masuk 2.722.936.742,04 − kas keluar 2.481.445.966,69 = 962.012.783,29 (selisih 0,00).

### 4.16 Neraca (K-102)
- Jumlah aset = kas 962.012.783,29 + aset modal kerja 4.384.660.721,99 + aset tetap neto (3.400.000.000 − 1.196.250.000,00) + AdP 0 + hak guna 514.045.714,58 = **8.064.469.219,86**.
- Jumlah liabilitas = liabilitas modal kerja 2.267.161.430,07 + kredit investasi 1.450.000.000 + rekening koran 0,00 + liabilitas sewa 511.395.528,26 = **4.228.556.958,32**.
- Ekuitas = modal 1.500.000.000 + saldo laba (2.275.734.369,68 + 60.177.891,87 − dividen 0 = 2.335.912.261,54) = **3.835.912.261,54**. Selisih aset − liabilitas − ekuitas = 0,00.

## 5. Hitungan tangan Maret 2027 (2027-03, 31 hari)

### 5.1 Rencana barang jadi dan alur massa (K-23, K-21)
- **daging olahan beku**: jual 26.500; target stok = jual bulan itu sendiri (K-03) 26.500 × 14 ÷ 31 = 11.967,7419; dihapus = 13.250,0000 × 0,005 = 66,2500; produksi = 26.500 + 11.967,7419 + 66,2500 − 13.250,0000 = **25.283,9919**; stok akhir = **11.967,7419**.
- **ikan olahan beku**: jual 15.700; target stok = jual bulan itu sendiri (K-03) 15.700 × 12 ÷ 31 = 6.077,4194; dihapus = 6.728,5714 × 0,008 = 53,8286; produksi = 15.700 + 6.077,4194 + 53,8286 − 6.728,5714 = **15.102,6765**; stok akhir = **6.077,4194**.
- **siap saji beku**: jual 8.500; target stok = jual bulan itu sendiri (K-03) 8.500 × 10 ÷ 31 = 2.741,9355; dihapus = 3.035,7143 × 0,012 = 36,4286; produksi = 8.500 + 2.741,9355 + 36,4286 − 3.035,7143 = **8.242,6498**; stok akhir = **2.741,9355**.

| Produk | Tahap | Kg masuk = keluar ÷ rendemen | Keluar bagus | Produk ikutan | Susut tak terpakai |
|---|---|---|---|---|---|
| daging olahan beku | thawing | 30.419,6055 ÷ 0,96 = **31.687,0891** | 30.419,6055 | 0,0000 | 1.267,4836 |
| daging olahan beku | penggilingan | 29.202,8213 ÷ 0,96 = **30.419,6055** | 29.202,8213 | 912,5882 | 304,1961 |
| daging olahan beku | pembentukan | 28.618,7649 ÷ 0,98 = **29.202,8213** | 28.618,7649 | 0,0000 | 584,0564 |
| daging olahan beku | pemasakan | 26.329,2637 ÷ 0,92 = **28.618,7649** | 26.329,2637 | 0,0000 | 2.289,5012 |
| daging olahan beku | pembekuan | 26.065,9711 ÷ 0,99 = **26.329,2637** | 26.065,9711 | 0,0000 | 263,2926 |
| daging olahan beku | pengemasan | 25.283,9919 ÷ 0,97 = **26.065,9711** | 25.283,9919 | 521,3194 | 260,6597 |
| ikan olahan beku | thawing | 18.446,4638 ÷ 0,95 = **19.417,3303** | 18.446,4638 | 0,0000 | 970,8665 |
| ikan olahan beku | penggilingan | 17.524,1406 ÷ 0,95 = **18.446,4638** | 17.524,1406 | 737,8586 | 184,4646 |
| ikan olahan beku | pembentukan | 16.998,4164 ÷ 0,97 = **17.524,1406** | 16.998,4164 | 0,0000 | 525,7242 |
| ikan olahan beku | pemasakan | 15.808,5272 ÷ 0,93 = **16.998,4164** | 15.808,5272 | 0,0000 | 1.189,8891 |
| ikan olahan beku | pembekuan | 15.650,4420 ÷ 0,99 = **15.808,5272** | 15.650,4420 | 0,0000 | 158,0853 |
| ikan olahan beku | pengemasan | 15.102,6765 ÷ 0,965 = **15.650,4420** | 15.102,6765 | 391,2610 | 156,5044 |
| siap saji beku | thawing | 10.031,9575 ÷ 0,97 = **10.342,2242** | 10.031,9575 | 0,0000 | 310,2667 |
| siap saji beku | penggilingan | 9.730,9987 ÷ 0,97 = **10.031,9575** | 9.730,9987 | 200,6391 | 100,3196 |
| siap saji beku | pembentukan | 9.536,3788 ÷ 0,98 = **9.730,9987** | 9.536,3788 | 0,0000 | 194,6200 |
| siap saji beku | pemasakan | 8.582,7409 ÷ 0,9 = **9.536,3788** | 8.582,7409 | 0,0000 | 953,6379 |
| siap saji beku | pembekuan | 8.453,9998 ÷ 0,985 = **8.582,7409** | 8.453,9998 | 0,0000 | 128,7411 |
| siap saji beku | pengemasan | 8.242,6498 ÷ 0,975 = **8.453,9998** | 8.242,6498 | 126,8100 | 84,5400 |

### 5.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
| Tahap | Jam per shift | Jam tersedia shift dasar | Jam mesin dibutuhkan | Utilisasi | Kekurangan jam | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| thawing | 26 × 8 × 2 × 0,97 = 403,52 | 2 × 403,52 = 807,04 | 31.687,09 × 0,0012 + 19.417,33 × 0,001 + 10.342,22 × 0,0015 = **72,9552** | 0,090398 | 0,0000 | 0 (cadangan kosong) | 0 |
| penggilingan | 26 × 8 × 1 × 0,95 = 197,60 | 2 × 197,60 = 395,20 | 30.419,61 × 0,0035 + 18.446,46 × 0,003 + 10.031,96 × 0,002 = **181,8719** | 0,460202 | 0,0000 | 0 (cadangan kosong) | 0 |
| pembentukan | 26 × 8 × 2 × 0,95 = 395,20 | 2 × 395,20 = 790,40 | 29.202,82 × 0,006 + 17.524,14 × 0,0065 + 9.731,00 × 0,008 = **366,9718** | 0,464286 | 0,0000 | 0 (cadangan kosong) | 0 |
| pemasakan | 26 × 8 × 1 × 0,92 = 191,36 | 2 × 191,36 = 382,72 | 28.618,76 × 0,007 + 16.998,42 × 0,0068 + 9.536,38 × 0,0095 = **406,5162** | 1,062176 | 23,7962 | min(1; bulat ke atas 0,124353) = **1** | 1 × 22.000.000 × 1,05 = 23.100.000,00 |
| pembekuan | 26 × 8 × 1 × 0,95 = 197,60 | 2 × 197,60 = 395,20 | 26.329,26 × 0,0072 + 15.808,53 × 0,007 + 8.582,74 × 0,009 = **377,4751** | 0,955149 | 0,0000 | min(1; bulat ke atas 0) = **0** | 0 × 26.000.000 × 1,05 = 0,00 |
| pengemasan | 26 × 8 × 2 × 0,96 = 399,36 | 2 × 399,36 = 798,72 | 26.065,97 × 0,005 + 15.650,44 × 0,0055 + 8.454,00 × 0,0045 = **254,4503** | 0,318573 | 0,0000 | 0 (cadangan kosong) | 0 |

Utilisasi penentu = **1,062176**; faktor serap = min(1; 1,062176 ÷ 0,82) = **1**.

| Produk | Jam mesin (enam tahap) | Jam orang (enam tahap) |
|---|---|---|
| daging olahan beku | 38,0245 + 106,4686 + 175,2169 + 200,3314 + 189,5707 + 130,3299 = **839,9420** | 126,7484 + 182,5176 + 350,4339 + 171,7126 + 105,3171 + 390,9896 = **1.327,7191** |
| ikan olahan beku | 19,4173 + 55,3394 + 113,9069 + 115,5892 + 110,6597 + 86,0774 = **500,9900** | 77,6693 + 110,6788 + 245,3380 + 101,9905 + 63,2341 + 250,4071 = **849,3178** |
| siap saji beku | 15,5133 + 20,0639 + 77,8480 + 90,5956 + 77,2447 + 38,0430 = **319,3085** | 51,7111 + 40,1278 + 194,6200 + 95,3638 + 42,9137 + 118,3560 = **543,0924** |
| Jumlah | 1.660,2405 | 2.720,1292 |

Jam orang per tahap: thawing 256,1288; penggilingan 333,3242; pembentukan 790,3918; pemasakan 369,0669; pembekuan 211,4649; pengemasan 759,7526.

### 5.3 Produk ikutan (K-23a, K-23b, K-15)
- **trimming dan potongan** (kg masuk penggilingan): terbentuk = 30.419,61 × 0,03 + 18.446,46 × 0,04 + 10.031,96 × 0,02 = **1.851,0859** kg; NRV = 9.500 × (1 − 0,1) = 8.550,00; nilai masuk = 1.851,0859 × 8.550,00 = 15.826.784,16. Target stok = terbentuk bulan itu sendiri (K-03) 1.851,0859 × 4 ÷ 31 = 238,8498; terjual = max(0; 264,4408 + 1.851,0859 − 238,8498) = **1.876,6769** kg; rata-rata = (2.141.970,79 + 15.826.784,16) ÷ (264,4408 + 1.851,0859) = 8.493,750000; beban pokok ikutan = **15.940.024,55**; saldo akhir = 238,8498 kg, **2.028.730,40**. Penjualan = 1.876,6769 × 9.500 = **17.828.430,70**; beban olah dan jual = × 0,1 = **1.782.843,07**.
- **produk turun kelas** (kg masuk pengemasan): terbentuk = 26.065,97 × 0,02 + 15.650,44 × 0,025 + 8.454,00 × 0,015 = **1.039,3905** kg; NRV = 30.000 × (1 − 0,15) = 25.500,00; nilai masuk = 1.039,3905 × 25.500,00 = 26.504.456,91. Target stok = terbentuk bulan itu sendiri (K-03) 1.039,3905 × 10 ÷ 31 = 335,2872; terjual = max(0; 371,2109 + 1.039,3905 − 335,2872) = **1.075,3141** kg; rata-rata = (9.465.877,47 + 26.504.456,91) ÷ (371,2109 + 1.039,3905) = 25.500,000000; beban pokok ikutan = **27.420.509,57**; saldo akhir = 335,2872 kg, **8.549.824,81**. Penjualan = 1.075,3141 × 30.000 = **32.259.423,02**; beban olah dan jual = × 0,15 = **4.838.913,45**.
- Kredit produk ikutan **daging olahan beku** = 912,5882 × 8.550,00 + 521,3194 × 25.500,00 = **21.096.274,07**.
- Kredit produk ikutan **ikan olahan beku** = 737,8586 × 8.550,00 + 391,2610 × 25.500,00 = **16.285.847,37**.
- Kredit produk ikutan **siap saji beku** = 200,6391 × 8.550,00 + 126,8100 × 25.500,00 = **4.949.119,63**.
- Jumlah kredit 42.331.241,07 = jumlah nilai masuk persediaan ikutan 42.331.241,07.

### 5.4 Bahan: pemakaian, pembelian, rata-rata tertimbang (K-24..K-27)
- Pemakaian **daging olahan beku**: protein = 31.687,09 × 0,8 × (1 − 0,03) × 1,005 = 24.712,1271; bahan pengisi dan bumbu = 25.283,99 × 0,22 × 1,01 = 5.618,1030; minyak goreng = 25.283,99 × 0,03 × 1,02 = 773,6902; kemasan primer = 25.283,99 × 2 × 1,01 = 51.073,6637; karton kemasan = 25.283,99 × 0,1 × 1,005 = 2.541,0412.
- Pemakaian **ikan olahan beku**: protein = 19.417,33 × 0,85 × (1 − 0,04) × 1,005 = 15.923,7642; bahan pengisi dan bumbu = 15.102,68 × 0,18 × 1,01 = 2.745,6666; minyak goreng = 15.102,68 × 0,04 × 1,02 = 616,1892; kemasan primer = 15.102,68 × 2,5 × 1,01 = 38.134,2582; karton kemasan = 15.102,68 × 0,104166667 × 1,005 = 1.581,0614.
- Pemakaian **siap saji beku**: protein = 10.342,22 × 0,6 × (1 − 0,02) × 1,005 = 6.111,6340; bahan pengisi dan bumbu = 8.242,65 × 0,38 × 1,01 = 3.163,5290; minyak goreng = 8.242,65 × 0,02 × 1,02 = 168,1501; kemasan primer = 8.242,65 × 1 × 1,01 = 8.325,0763; karton kemasan = 8.242,65 × 0,083333333 × 1,005 = 690,3219.

| Bahan | Pemakaian | Target stok akhir | Stok awal | Pembelian (satuan) | Harga | Pembelian (Rp) | Rata-rata | Pemakaian (Rp) | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| protein bahan baku | 46.747,5252 | 46.747,5252 × 10 ÷ 31 = 15.079,8469 | 16.695,5447 | 46.747,5252 + 15.079,8469 − 16.695,5447 = 45.131,8274 | 37.368,4211 | **1.686.505.128,08** | (597.539.690,78 + 1.686.505.128,08) ÷ (16.695,5447 + 45.131,8274) = 36.942,291758 | 1.726.960.716,70 | **557.084.102,16** |
| bahan pengisi dan bumbu | 11.527,2986 | 11.527,2986 × 20 ÷ 31 = 7.436,9668 | 8.233,7847 | 11.527,2986 + 7.436,9668 − 8.233,7847 = 10.730,4807 | 15.000,0000 | **160.957.210,54** | (123.506.770,47 + 160.957.210,54) ÷ (8.233,7847 + 10.730,4807) = 15.000,000000 | 172.909.478,65 | **111.554.502,36** |
| minyak goreng | 1.558,0294 | 1.558,0294 × 15 ÷ 31 = 753,8852 | 834,6586 | 1.558,0294 + 753,8852 − 834,6586 = 1.477,2560 | 19.000,0000 | **28.067.863,92** | (15.858.513,63 + 28.067.863,92) ÷ (834,6586 + 1.477,2560) = 19.000,000000 | 29.602.558,78 | **14.323.818,77** |
| kemasan primer | 97.532,9981 | 97.532,9981 × 30 ÷ 31 = 94.386,7724 | 104.499,6409 | 97.532,9981 + 94.386,7724 − 104.499,6409 = 87.420,1297 | 950,0000 | **83.049.123,18** | (99.274.658,81 + 83.049.123,18) ÷ (104.499,6409 + 87.420,1297) = 950,000000 | 92.656.348,23 | **89.667.433,77** |
| karton kemasan | 4.812,4246 | 4.812,4246 × 30 ÷ 31 = 4.657,1851 | 5.156,1692 | 4.812,4246 + 4.657,1851 − 5.156,1692 = 4.313,4404 | 7.500,0000 | **32.350.803,31** | (38.671.268,73 + 32.350.803,31) ÷ (5.156,1692 + 4.313,4404) = 7.500,000000 | 36.093.184,15 | **34.928.887,89** |

Jumlah pembelian bahan = **1.990.930.129,02**.

### 5.5 Energi proses (K-28), indeks inflasi 1,015075125
- **daging olahan beku**: 28.618,76 × 0,045 × 7.500 × 1,015075125 [gas, pemasakan] = 9.804.441,27 + 26.329,26 × 0,28 × 1.450 × 1,015075125 [listrik pembekuan, pembekuan] = 10.850.829,34 + 26.065,97 × 0,02 × 1.450 × 1,015075125 [listrik pembekuan, pengemasan] = 767.308,65; jumlah **21.422.579,26**.
- **ikan olahan beku**: 16.998,42 × 0,04 × 7.500 × 1,015075125 [gas, pemasakan] = 5.176.400,89 + 15.808,53 × 0,27 × 1.450 × 1,015075125 [listrik pembekuan, pembekuan] = 6.282.338,94 + 15.650,44 × 0,02 × 1.450 × 1,015075125 [listrik pembekuan, pengemasan] = 460.704,86; jumlah **11.919.444,69**.
- **siap saji beku**: 9.536,38 × 0,06 × 7.500 × 1,015075125 [gas, pemasakan] = 4.356.063,38 + 8.582,74 × 0,32 × 1.450 × 1,015075125 [listrik pembekuan, pembekuan] = 4.042.426,82 + 9.536,38 × 0,35 × 320 × 1,015075125 [uap, pemasakan] = 1.084.175,78 + 8.454,00 × 0,02 × 1.450 × 1,015075125 [listrik pembekuan, pengemasan] = 248.861,90; jumlah **9.731.527,88**.
- Jumlah energi proses = 43.073.551,83.

### 5.6 SDM per kelompok (K-51..K-58), indeks upah 1,05
Upah harian dan borongan (hanya LANGSUNG, K-52): jam orang tahap JAM (256,1288 + 333,3242 + 211,4649) × 23.000 × 1,05 = 19.342.167,59; borongan = kg keluar pengemasan 48.629,3182 × 350 × 1,05 = 17.871.274,44; biaya shift tambahan = 23.100.000,00; jumlah **60.313.442,03**.

| Kelompok | Dasar upah per orang | Gaji bulanan | Upah harian, borongan, shift | THR | Bonus | BPJS (5 program) | Biaya SDM | Utang gaji akhir | Utang BPJS akhir | Utang THR akhir | THR dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.040.000 | 24 × 5.040.000 × 1,1 = 133.056.000 | 60.313.442,03 | 10.080.000,00 | 10.080.000,00 | 12.386.304,00 | **225.915.746,03** | 31.188.619,68 | 3.995.581,94 | 0,00 | 98.240.000,00 | 30.240.000,00 |
| TIDAK_LANGSUNG | 4.515.000 | 8 × 4.515.000 × 1,05 = 37.926.000 | 0,00 | 3.010.000,00 | 3.010.000,00 | 3.698.688,00 | **47.644.688,00** | 6.117.096,77 | 1.193.125,16 | 0,00 | 30.030.000,00 | 9.030.000,00 |
| STAF_PABRIK | 8.400.000 | 5 × 8.400.000 × 1 = 42.000.000 | 0,00 | 3.500.000,00 | 3.500.000,00 | 4.300.800,00 | **53.300.800,00** | 6.774.193,55 | 1.387.354,84 | 0,00 | 40.500.000,00 | 10.500.000,00 |
| JUAL | 6.300.000 | 7 × 6.300.000 × 1 = 44.100.000 | 0,00 | 3.675.000,00 | 3.675.000,00 | 4.515.840,00 | **55.965.840,00** | 7.112.903,23 | 1.456.722,58 | 0,00 | 42.025.000,00 | 11.025.000,00 |
| UMUM | 10.500.000 | 6 × 10.500.000 × 1 = 63.000.000 | 0,00 | 5.250.000,00 | 5.250.000,00 | 6.391.200,00 | **79.891.200,00** | 10.161.290,32 | 2.061.677,42 | 0,00 | 60.750.000,00 | 15.750.000,00 |

THR dan bonus bulanan = orang × dasar upah ÷ 12. BPJS = orang × (min(dasar; 12 jt) × 4% + dasar × (3,7% + 0,24% + 0,3%) + min(dasar; 10 jt) × 2%). Utang gaji = (gaji bulanan + upah harian, borongan, shift) × 5 ÷ 31; utang BPJS = BPJS × 10 ÷ 31.

### 5.7 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Capex | Pindah dari AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|---|---|
| lini produksi beku | 2.400.000.000 | 0 | 0 | 20.000.000,00 | 2.400.000.000 | 960.000.000,00 | 0 | 0,00 |
| freezer spiral baru | 400.000.000 | 0 | 0 | 3.541.666,67 | 400.000.000 | 7.083.333,33 | 0 | 0,00 |
| kendaraan berpendingin | 540.000.000 | 0 | 0 | 0,00 | 0 | 0,00 | 0 | -20.625.000,00 |
| peralatan kantor | 60.000.000 | 0 | 0 | 1.666.666,67 | 60.000.000 | 35.000.000,00 | 0 | 0,00 |

Penyusutan = (harga − nilai sisa) ÷ umur. kendaraan berpendingin dilepas: laba = 300.000.000 − (540.000.000 − 219.375.000,00) = -20.625.000,00. 
Sewa: liabilitas awal 511.395.528,26; penambahan 0,00; bunga 5.113.955,28; pembayaran 25.000.000; liabilitas akhir **491.509.483,54**; penyusutan hak guna 22.349.813,68; aset hak guna akhir **491.695.900,90**; porsi pokok 19.886.044,72.
Biaya dibayar di muka: awal 30.000.000,00 + bayar 0 − amortisasi (1.000.000,00 saldo pembuka + 2.000.000,00 pembayaran 2027) = **27.000.000,00**.

### 5.8 Pool overhead, tarif pool, faktor serap, alokasi (K-29..K-32)
| Pool (bagian dasar) | Nilai | Porsi variabel | Variabel | Tetap | Tetap terserap | Menganggur | Alokasi daging olahan beku | Alokasi ikan olahan beku | Alokasi siap saji beku |
|---|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 47.644.688,00 | 20% | 9.528.937,60 | 38.115.750,40 | 38.115.750,40 | 0,00 | 23.255.792,29 | 14.876.307,70 | 9.512.588,01 |
| staf pabrik | 53.300.800,00 | 0% | 0,00 | 53.300.800,00 | 53.300.800,00 | 0,00 | 26.016.590,43 | 16.642.340,09 | 10.641.869,48 |
| penyusutan pabrik | 45.891.480,34 | 0% | 0,00 | 45.891.480,34 | 45.891.480,34 | 0,00 | 23.217.227,30 | 13.848.097,79 | 8.826.155,25 |
| listrik pabrik | 18.271.352,25 | 60% | 10.962.811,35 | 7.308.540,90 | 7.308.540,90 | 0,00 | 9.243.766,71 | 5.513.517,34 | 3.514.068,20 |
| air dan utilitas | 6.090.450,75 | 50% | 3.045.225,38 | 3.045.225,38 | 3.045.225,38 | 0,00 | 3.081.255,57 | 1.837.839,11 | 1.171.356,07 |
| pemeliharaan mesin | 9.135.676,12 | 40% | 3.654.270,45 | 5.481.405,67 | 5.481.405,67 | 0,00 | 4.621.883,36 | 2.756.758,67 | 1.757.034,10 |
| pemeliharaan bangunan | 4.060.300,50 | 0% | 0,00 | 4.060.300,50 | 4.060.300,50 | 0,00 | 1.765.348,04 | 1.235.743,63 | 1.059.208,83 |
| rumah tangga pabrik | 3.045.225,38 | 0% | 0,00 | 3.045.225,38 | 3.045.225,38 | 0,00 | 1.486.401,36 | 950.823,93 | 608.000,09 |
| mutu dan sanitasi | 8.120.601,00 | 30% | 2.436.180,30 | 5.684.420,70 | 5.684.420,70 | 0,00 | 4.222.169,21 | 2.521.993,20 | 1.376.438,59 |
| asuransi pabrik | 2.537.687,81 | 0% | 0,00 | 2.537.687,81 | 2.537.687,81 | 0,00 | 1.283.856,49 | 765.766,30 | 488.065,03 |
| **Jumlah** | 198.098.262,16 |  | 29.627.425,07 | 168.470.837,08 | 168.470.837,08 | **0,00** | **98.194.290,75** | **60.949.187,78** | **38.954.783,62** |

Penyusutan pabrik = aset tetap PABRIK 23.541.666,67 + hak guna 22.349.813,68. Pool 4 sampai 10 = dasar × 1,015075125. Alokasi per produk = (variabel + tetap terserap) × basis produk ÷ jumlah basis.
Basis: jam orang 1.327,7191 / 849,3178 / 543,0924; jam mesin 839,9420 / 500,9900 / 319,3085; luas 500,0000 / 350,0000 / 300,0000; kg barang jadi 25.283,9919 / 15.102,6765 / 8.242,6498 (daging olahan beku / ikan olahan beku / siap saji beku).

Bagian mengikuti kegiatan (K-29a): listrik pabrik = 18.000 × 1.660,2405 × 1,015075125 = **30.334.838,21**; air dan utilitas = 4.000 × 1.660,2405 × 1,015075125 = **6.741.075,16**; pemeliharaan mesin = 7.000 × 1.660,2405 × 1,015075125 = **11.796.881,53**; jumlah 48.872.794,89. Per produk menurut jam mesin: daging olahan beku = **24.725.521,59**; ikan olahan beku = **14.747.731,78**; siap saji beku = **9.399.541,53**.
Overhead pabrik tunai (pool 4 sampai 10, dasar + mengikuti kegiatan) = **100.134.088,71**.

### 5.9 Upah langsung, biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)
- **daging olahan beku**: bahan = 24.712,1271 × 36.942,291758 + 5.618,1030 × 15.000,000000 + 773,6902 × 19.000,000000 + 51.073,6637 × 950,000000 + 2.541,0412 × 7.500,000000 = 1.079.472.055,08; upah langsung = 225.915.746,03 × 1.327,7191 ÷ 2.720,1292 = 110.271.467,51; energi 21.422.579,26; overhead = alokasi 98.194.290,75 + mengikuti kegiatan 24.725.521,59 = 122.919.812,34; kredit produk ikutan (21.096.274,07). Biaya produksi = **1.312.989.640,13**. WIP akhir = 1.312.989.640,13 × 1 ÷ 31 = **42.354.504,52**; biaya selesai = 1.312.989.640,13 + 38.885.393,78 − 42.354.504,52 = 1.309.520.529,39; biaya per kg = (687.486.587,21 + 1.309.520.529,39) ÷ (13.250,0000 + 25.283,9919) = 51.824,558430; beban pokok = 26.500 × 51.824,558430 = **1.373.350.798,39**; penghapusan = 66,2500 × 51.824,558430 = **3.433.377,00**; saldo barang jadi akhir = **620.222.941,21**. Biaya per pak = 51.824,558430 × 500 ÷ 1.000 = 25.912,2792.
- **ikan olahan beku**: bahan = 15.923,7642 × 36.942,291758 + 2.745,6666 × 15.000,000000 + 616,1892 × 19.000,000000 + 38.134,2582 × 950,000000 + 1.581,0614 × 7.500,000000 = 689.238.444,17; upah langsung = 225.915.746,03 × 849,3178 ÷ 2.720,1292 = 70.538.653,79; energi 11.919.444,69; overhead = alokasi 60.949.187,78 + mengikuti kegiatan 14.747.731,78 = 75.696.919,56; kredit produk ikutan (16.285.847,37). Biaya produksi = **831.107.614,84**. WIP akhir = 831.107.614,84 × 1 ÷ 31 = **26.809.923,06**; biaya selesai = 831.107.614,84 + 23.573.773,81 − 26.809.923,06 = 827.871.465,59; biaya per kg = (367.983.779,11 + 827.871.465,59) ÷ (6.728,5714 + 15.102,6765) = 54.777,227978; beban pokok = 15.700 × 54.777,227978 = **860.002.479,25**; penghapusan = 53,8286 × 54.777,227978 = **2.948.579,93**; saldo barang jadi akhir = **332.904.185,52**. Biaya per pak = 54.777,227978 × 400 ÷ 1.000 = 21.910,8912.
- **siap saji beku**: bahan = 6.111,6340 × 36.942,291758 + 3.163,5290 × 15.000,000000 + 168,1501 × 19.000,000000 + 8.325,0763 × 950,000000 + 690,3219 × 7.500,000000 = 289.511.787,27; upah langsung = 225.915.746,03 × 543,0924 ÷ 2.720,1292 = 45.105.624,72; energi 9.731.527,88; overhead = alokasi 38.954.783,62 + mengikuti kegiatan 9.399.541,53 = 48.354.325,15; kredit produk ikutan (4.949.119,63). Biaya produksi = **387.754.145,39**. WIP akhir = 387.754.145,39 × 1 ÷ 31 = **12.508.198,24**; biaya selesai = 387.754.145,39 + 10.756.666,54 − 12.508.198,24 = 386.002.613,69; biaya per kg = (148.501.795,69 + 386.002.613,69) ÷ (3.035,7143 + 8.242,6498) = 47.392,015966; beban pokok = 8.500 × 47.392,015966 = **402.832.135,71**; penghapusan = 36,4286 × 47.392,015966 = **1.726.423,44**; saldo barang jadi akhir = **129.945.850,23**. Biaya per pak = 47.392,015966 × 1.000 ÷ 1.000 = 47.392,0160.
- Beban pokok penjualan (K-37) = produk 2.636.185.413,35 + menganggur 0,00 + penghapusan 8.108.380,36 + produk ikutan 43.360.534,12 = **2.687.654.327,84**.

### 5.10 Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor = volume × harga | Potongan | Klaim | Retur = % × (kotor − potongan) | Neto |
|---|---|---|---|---|---|---|
| daging olahan beku | ritel modern | 11.500 × 68.000 = 782.000.000 | 62.560.000,00 | 7.820.000,00 | 10.791.600,00 | **700.828.400,00** |
| daging olahan beku | horeka dan institusi | 5.200 × 64.000 = 332.800.000 | 9.984.000,00 | 0,00 | 0,00 | **322.816.000,00** |
| daging olahan beku | distributor beku | 7.800 × 70.000 = 546.000.000 | 54.600.000,00 | 0,00 | 0,00 | **491.400.000,00** |
| daging olahan beku | daring | 2.000 × 72.000 = 144.000.000 | 7.200.000,00 | 0,00 | 1.368.000,00 | **135.432.000,00** |
| ikan olahan beku | ritel modern | 6.400 × 70.000 = 448.000.000 | 35.840.000,00 | 4.480.000,00 | 6.182.400,00 | **401.497.600,00** |
| ikan olahan beku | horeka dan institusi | 3.200 × 66.000 = 211.200.000 | 6.336.000,00 | 0,00 | 0,00 | **204.864.000,00** |
| ikan olahan beku | distributor beku | 5.100 × 71.000 = 362.100.000 | 36.210.000,00 | 0,00 | 0,00 | **325.890.000,00** |
| ikan olahan beku | daring | 1.000 × 74.000 = 74.000.000 | 3.700.000,00 | 0,00 | 703.000,00 | **69.597.000,00** |
| siap saji beku | ritel modern | 3.200 × 85.000 = 272.000.000 | 21.760.000,00 | 2.720.000,00 | 3.753.600,00 | **243.766.400,00** |
| siap saji beku | horeka dan institusi | 3.800 × 79.000 = 300.200.000 | 9.006.000,00 | 0,00 | 0,00 | **291.194.000,00** |
| siap saji beku | daring | 1.500 × 89.000 = 133.500.000 | 6.675.000,00 | 0,00 | 1.268.250,00 | **125.556.750,00** |

Neto per kanal: ritel modern 1.346.092.400,00; horeka dan institusi 818.874.000,00; distributor beku 817.290.000,00; daring 330.585.750,00. Penjualan produk ikutan 50.087.853,72. **Pendapatan bersih = 3.362.930.003,72**.
Harga bersih per pak (memo K-111) = neto produk ÷ volume jual × berat ÷ 1.000: daging olahan beku 62.282,1283 × 500 ÷ 1.000 = 31.141,0642; ikan olahan beku 63.812,0127 × 400 ÷ 1.000 = 25.524,8051; siap saji beku 77.707,9000 × 1.000 ÷ 1.000 = 77.707,9000.

### 5.11 Beban penjualan (K-40..K-44, K-90, K-15)
- Pengiriman = 21.100 × 1.400 + 12.200 × 1.100 + 12.900 × 700 + 4.500 × 2.800 = 64.590.000,00.
- Komisi = 817.290.000,00 × 0,02 + 330.585.750,00 × 0,06 = 36.180.945,00. Promosi = 25.000.000 × 1,015075125 = 25.376.878,12. Listing = 18.000.000.
- Piutang akhir: ritel modern = 1.346.092.400,00 × 1,11 × 45 ÷ 31 = 2.168.945.657,42; horeka dan institusi = 818.874.000,00 × 1,11 × 30 ÷ 31 = 879.629.167,74; distributor beku = 817.290.000,00 × 1,11 × 21 ÷ 31 = 614.549.351,61; daring = 330.585.750,00 × 1,11 × 7 ÷ 31 = 82.859.718,63. Cadangan: ritel modern × 0,01 = 21.689.456,57; horeka dan institusi × 0,015 = 13.194.437,52; distributor beku × 0,02 = 12.290.987,03; daring × 0,005 = 414.298,59. Beban kerugian piutang = 47.589.179,72 − 28.135.683,56 = 19.453.496,15.
- Biaya SDM JUAL 55.965.840,00; penyusutan JUAL 0,00; beban olah dan jual produk ikutan 6.621.756,52.
- **Beban penjualan = 226.188.915,80**.

### 5.12 Beban umum, lain-lain, keuangan, pajak (K-45, K-57, K-65, K-70, K-83..K-87)
- Beban umum tunai = 26.000.000 × 1,015075125 = 26.391.953,25; SDM UMUM 79.891.200,00; penyusutan UMUM 1.666.666,67; imbalan kerja 6.000.000; amortisasi dibayar di muka 3.000.000,00. **Beban umum = 116.949.819,92**.
- Lain-lain = laba pelepasan -20.625.000,00 + input lain-lain 0 = **-20.625.000,00**.
- Laba usaha = 3.362.930.003,72 − 2.687.654.327,84 − 226.188.915,80 − 116.949.819,92 + -20.625.000,00 = **311.511.940,17**. Penyusutan total 47.558.147,01; EBITDA **359.070.087,18**.
- Bunga kredit investasi = 1.450.000.000 × 12% ÷ 12 = 14.500.000,00; bunga rekening koran = 0,00 × 15% ÷ 12 = 0,00; bunga sewa 5.113.955,28; pendapatan bunga 500.000. Beban keuangan bersih = **19.113.955,28**.
- Laba sebelum pajak = **292.397.984,89**. Penghasilan kena pajak kumulatif = 515.234.217,63; PPh tahun berjalan = max(0; ·) × 22% = **113.351.527,88**; beban pajak kini bulan ini = **65.207.556,67**. Pajak tangguhan 0.
- Laba bersih = 292.397.984,89 − 65.207.556,67 = **227.190.428,21**. Utang PPh (bertanda) = -11.856.028,80 + 65.207.556,67 − 30.000.000 = **23.351.527,88**.

### 5.13 PPN (K-80..K-82)
- PPN keluaran = (3.312.842.150,00 + 50.087.853,72) × 0,11 = **369.922.300,41**.
- Dasar pembelian non-bahan = beban umum tunai 26.391.953,25 + overhead tunai 100.134.088,71 + energi 43.073.551,83 + pengiriman 64.590.000,00 + promosi 25.376.878,12 + listing 18.000.000 + olah ikutan 6.621.756,52 = **284.188.228,43**.
- PPN masukan = (1.990.930.129,02 + 284.188.228,43 + capex 0) × 0,11 × 0,9 = **225.236.717,39**.
- Setoran = saldo kurang bayar bulan lalu (bila positif) = 0,00. Saldo PPN (bertanda) = -21.678.020,41 + 369.922.300,41 − 225.236.717,39 − 0,00 = **123.007.562,61**.

### 5.14 Modal kerja (K-90..K-96)
- Utang usaha bahan = 1.990.930.129,02 × 1,099 × 20 ÷ 31 = 1.411.633.685,03. Utang lain-lain = 284.188.228,43 × 1,099 × 20 ÷ 31 = 201.498.621,32.
- Akrual = (26.391.953,25 + 100.134.088,71 + 43.073.551,83) × 5 ÷ 31 = 27.354.773,19. Liabilitas imbalan kerja = 264.000.000 + 6.000.000 − 0 = 270.000.000.
- Persediaan = bahan 807.558.744,94 + WIP 81.672.625,82 + barang jadi 1.083.072.976,95 + produk ikutan 10.578.555,21 = 1.982.882.902,92.
- Aset modal kerja = piutang 3.745.983.895,40 − cadangan 47.589.179,72 + persediaan + dibayar di muka 27.000.000,00 = **5.708.277.618,61** (PPN dan PPh lebih bayar tidak di sini).
- Liabilitas modal kerja = 1.411.633.685,03 + 201.498.621,32 + akrual 27.354.773,19 + THR 0,00 + gaji 61.354.103,55 + BPJS 10.094.461,94 + bonus 76.545.000,00 + imbalan 270.000.000 + PPh bertanda 23.351.527,88 + PPN bertanda 123.007.562,61 = **2.204.839.735,52**.

### 5.15 Arus kas dan rekening koran (K-103, K-71)
- Operasi = laba bersih 227.190.428,21 + penyusutan 47.558.147,01 − laba pelepasan -20.625.000,00 − kenaikan aset modal kerja (5.708.277.618,61 − 4.384.660.721,99) + kenaikan liabilitas modal kerja (2.204.839.735,52 − 2.267.161.430,07) = **-1.090.565.015,93**.
- Investasi = hasil pelepasan 300.000.000 − capex 0 = **300.000.000,00**.
- Pendanaan sebelum rekening koran = − angsuran 25.000.000 − pokok sewa 19.886.044,72 − dividen 200.000.000 = **-244.886.044,72**.
- Kas sebelum rekening koran = 962.012.783,29 + -1.090.565.015,93 + 300.000.000,00 + -244.886.044,72 = -73.438.277,36; kas minimum 400.000.000; kekurangan ditarik 473.438.277,36 (sisa plafon 800.000.000,00). Pendanaan = **228.552.232,64**. Arus kas bersih = **-562.012.783,29**. Kas akhir = **400.000.000,00**.
- Pemeriksaan metode langsung: kas awal + kas masuk 2.979.956.344,82 − kas keluar 3.541.969.128,11 = 400.000.000,00 (selisih 0,00).

### 5.16 Neraca (K-102)
- Jumlah aset = kas 400.000.000,00 + aset modal kerja 5.708.277.618,61 + aset tetap neto (2.860.000.000 − 1.002.083.333,33) + AdP 0 + hak guna 491.695.900,90 = **8.457.890.186,17**.
- Jumlah liabilitas = liabilitas modal kerja 2.204.839.735,52 + kredit investasi 1.425.000.000 + rekening koran 473.438.277,36 + liabilitas sewa 491.509.483,54 = **4.594.787.496,42**.
- Ekuitas = modal 1.500.000.000 + saldo laba (2.335.912.261,54 + 227.190.428,21 − dividen 200.000.000 = 2.363.102.689,75) = **3.863.102.689,75**. Selisih aset − liabilitas − ekuitas = 0,00.

## 6. Ringkasan kunci (dibulatkan, sama dengan `kunci.csv`)

| Pos | Label | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|---|
| L1.13.PPH_YTD | PPh badan tahun berjalan | 30.042.515 | 48.143.971 | 113.351.528 |
| L1.13.PPH | Beban PPh badan bulan ini | 30.042.515 | 18.101.457 | 65.207.557 |
| L1.13.PAJAK_TANGGUHAN | Beban (manfaat) pajak tangguhan | 0 | 0 | 0 |
| L1.13.UTANG_PPH | Utang (lebih bayar) PPh badan | 42.515 | -11.856.029 | 23.351.528 |
| L1.13.PPH_FINAL | Beban PPh final | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | Utang (dibayar di muka) PPh final | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | PPN keluaran | 290.779.372 | 199.876.116 | 369.922.300 |
| L1.13.DASAR_BELI_LAIN | Pembelian non-bahan kena PPN | 242.143.197 | 233.681.120 | 284.188.228 |
| L1.13.PPN_MASUKAN | PPN masukan | 171.281.550 | 221.554.136 | 225.236.717 |
| L1.13.SETOR_PPN | Setoran PPN | 45.000.000 | 119.497.822 | 0 |
| L1.13.SALDO_PPN | Saldo PPN kurang (lebih) bayar | 119.497.822 | -21.678.020 | 123.007.563 |
| L1.13.OCI_UKUR_ULANG | OCI pengukuran kembali imbalan kerja | 0 | 0 | 0 |
| L1.13.OCI_LINDUNG | OCI lindung nilai arus kas | 0 | 0 | 0 |
| L1.13.OCI | Penghasilan komprehensif lain | 0 | 0 | 0 |
| L1.13.AKUM_OCI | Akumulasi penghasilan komprehensif lain | 0 | 0 | 0 |
| L1.13.MODAL | Modal disetor | 1.500.000.000 | 1.500.000.000 | 1.500.000.000 |
| L1.13.SALDO_LABA | Saldo laba | 2.275.734.370 | 2.335.912.262 | 2.363.102.690 |
| L1.15.PENDAPATAN | Pendapatan bersih | 2.643.448.835 | 1.817.055.597 | 3.362.930.004 |
| L1.15.HPP | Beban pokok penjualan | 2.182.684.152 | 1.455.163.088 | 2.687.654.328 |
| L1.15.LABA_KOTOR | Laba kotor | 460.764.684 | 361.892.509 | 675.275.676 |
| L1.15.BEBAN_JUAL | Beban penjualan | 194.519.933 | 154.544.644 | 226.188.916 |
| L1.15.BEBAN_UMUM | Beban umum dan administrasi | 116.687.867 | 116.818.517 | 116.949.820 |
| L1.15.LAIN | Pendapatan (beban) lain-lain | 0 | 2.000.000 | -20.625.000 |
| L1.15.EBIT | Laba usaha | 149.556.884 | 92.529.349 | 311.511.940 |
| L1.15.PENY_TOTAL | Penyusutan | 26.354.167 | 52.245.647 | 47.558.147 |
| L1.15.EBITDA | Laba usaha sebelum penyusutan (EBITDA) | 175.911.051 | 144.774.996 | 359.070.087 |
| L1.15.KEUANGAN | Beban keuangan bersih | 17.000.000 | 14.250.000 | 19.113.955 |
| L1.15.LSP | Laba sebelum pajak | 132.556.884 | 78.279.349 | 292.397.985 |
| L1.15.LABA_BERSIH | Laba bersih | 102.514.370 | 60.177.892 | 227.190.428 |
| L1.15.LABA_KOMPREHENSIF | Laba komprehensif | 102.514.370 | 60.177.892 | 227.190.428 |
| L1.15.KAS | Kas dan setara kas | 720.522.008 | 962.012.783 | 400.000.000 |
| L1.15.MK_ASET | Aset modal kerja | 4.216.158.312 | 4.384.660.722 | 5.708.277.619 |
| L1.15.MK_LIAB | Liabilitas modal kerja | 1.769.591.783 | 2.267.161.430 | 2.204.839.736 |
| L1.15.TOTAL_ASET | Jumlah aset | 7.020.326.153 | 8.064.469.220 | 8.457.890.186 |
| L1.15.TOTAL_LIAB | Jumlah liabilitas | 3.244.591.783 | 4.228.556.958 | 4.594.787.496 |
| L1.15.EKUITAS | Ekuitas | 3.775.734.370 | 3.835.912.262 | 3.863.102.690 |
| L1.15.AK_OPERASI | Arus kas operasi | 545.522.008 | 441.490.775 | -1.090.565.016 |
| L1.15.AK_INVESTASI | Arus kas investasi | -250.000.000 | -150.000.000 | 300.000.000 |
| L1.15.AK_PENDANAAN_DASAR | Arus kas pendanaan sebelum rekening koran | -25.000.000 | -50.000.000 | -244.886.045 |
| L1.15.AK_PENDANAAN | Arus kas pendanaan | -225.000.000 | -50.000.000 | 228.552.233 |
| L1.15.ARUS_KAS_BERSIH | Arus kas bersih | 70.522.008 | 241.490.775 | -562.012.783 |
| AKUN:KAS | saldo akun TB | 720.522.008 | 962.012.783 | 400.000.000 |
| AKUN:PIUTANG | saldo akun TB | 2.922.654.689 | 2.219.149.659 | 3.745.983.895 |
| AKUN:CKPN | saldo akun TB | -37.095.931 | -28.135.684 | -47.589.180 |
| AKUN:PERS_BAHAN | saldo akun TB | 637.142.181 | 874.850.902 | 807.558.745 |
| AKUN:PERS_WIP | saldo akun TB | 57.645.781 | 73.215.834 | 81.672.626 |
| AKUN:PERS_JADI | saldo akun TB | 594.358.536 | 1.203.972.162 | 1.083.072.977 |
| AKUN:PERS_IKUTAN | saldo akun TB | 8.453.057 | 11.607.848 | 10.578.555 |
| AKUN:ASET_TETAP | saldo akun TB | 3.000.000.000 | 3.400.000.000 | 2.860.000.000 |
| AKUN:AKUM | saldo akun TB | -1.166.354.167 | -1.196.250.000 | -1.002.083.333 |
| AKUN:ADP | saldo akun TB | 250.000.000 | 0 | 0 |
| AKUN:ROU | saldo akun TB | 0 | 514.045.715 | 491.695.901 |
| AKUN:PREPAID | saldo akun TB | 33.000.000 | 30.000.000 | 27.000.000 |
| AKUN:UTANG_USAHA | saldo akun TB | -877.763.124 | -1.455.577.965 | -1.411.633.685 |
| AKUN:UTANG_LAIN | saldo akun TB | -171.687.337 | -183.439.679 | -201.498.621 |
| AKUN:AKRUAL | saldo akun TB | -22.662.315 | -26.931.243 | -27.354.773 |
| AKUN:UTANG_THR | saldo akun TB | -220.515.000 | -246.030.000 | 0 |
| AKUN:UTANG_GAJI | saldo akun TB | -55.814.208 | -62.510.581 | -61.354.104 |
| AKUN:UTANG_BPJS | saldo akun TB | -10.094.462 | -11.176.011 | -10.094.462 |
| AKUN:UTANG_BONUS | saldo akun TB | -25.515.000 | -51.030.000 | -76.545.000 |
| AKUN:LIAB_IMBALAN | saldo akun TB | -266.000.000 | -264.000.000 | -270.000.000 |
| AKUN:LIAB_SEWA | saldo akun TB | 0 | -511.395.528 | -491.509.484 |
| AKUN:UTANG_BANK | saldo akun TB | -1.475.000.000 | -1.450.000.000 | -1.898.438.277 |
| AKUN:UTANG_PPN | saldo akun TB | -290.779.372 | -371.157.666 | -741.079.966 |
| AKUN:PPN_MASUK | saldo akun TB | 171.281.550 | 392.835.686 | 618.072.403 |
| AKUN:UTANG_PPH | saldo akun TB | -30.042.515 | -48.143.971 | -113.351.528 |
| AKUN:PPH25 | saldo akun TB | 30.000.000 | 60.000.000 | 90.000.000 |
| AKUN:MODAL | saldo akun TB | -1.500.000.000 | -1.500.000.000 | -1.500.000.000 |
| AKUN:PENJUALAN | saldo akun TB | -2.810.500.000 | -4.748.800.000 | -8.354.600.000 |
| AKUN:POTONGAN | saldo akun TB | 197.800.000 | 332.992.000 | 586.863.000 |
| AKUN:KLAIM | saldo akun TB | 11.745.000 | 19.735.000 | 34.755.000 |
| AKUN:RETUR | saldo akun TB | 18.811.100 | 31.772.450 | 55.839.300 |
| AKUN:PDPT_SAMPINGAN | saldo akun TB | -61.304.935 | -96.203.882 | -146.291.736 |
| AKUN:HPP | saldo akun TB | 2.115.130.296 | 3.536.012.921 | 6.172.198.335 |
| AKUN:IDLE | saldo akun TB | 8.226.174 | 8.226.174 | 8.226.174 |
| AKUN:AFKIR | saldo akun TB | 6.184.587 | 10.161.639 | 18.270.019 |
| AKUN:HPP_IKUTAN | saldo akun TB | 53.143.094 | 83.446.505 | 126.807.039 |
| AKUN:BIAYA_DISERAP | saldo akun TB | -418.664.064 | -885.634.898 | -1.401.595.253 |

## 7. Pemeriksaan sendiri

- 131 identitas diperiksa dengan pecahan penuh; yang tidak nol: 0.
- `tb_awal.csv` berjumlah nol dan selaras pos per pos dengan `saldo_awal.csv`; neraca pembuka seimbang.
- Tiap bulan: aset = liabilitas + ekuitas; kas akhir = kas awal + arus kas bersih; kas metode tidak langsung = kas metode langsung.
- Neraca massa tiap produk dan tahap (masuk = keluar bagus + produk ikutan + susut, susut tidak negatif); mutasi kg dan Rp barang jadi, bahan, dan produk ikutan menutup.
- Jumlah kredit produk ikutan = nilai masuk persediaan produk ikutan; pool dasar = alokasi + menganggur; bagian mengikuti kegiatan habis teralokasi; biaya SDM langsung habis teralokasi.
- Shift tambahan: 2027-01 pemasakan 0, pembekuan 0; 2027-02 pemasakan 0, pembekuan 0; 2027-03 pemasakan 1, pembekuan 0.
- Faktor serap dan beban menganggur: 2027-01 0,942179 / 8.226.174,08; 2027-02 1 / 0,00; 2027-03 1 / 0,00.

## 8. Akun TB biaya konversi yang diserap (Revisi 11, bagian O)

BIAYA_DISERAP = − (upah langsung K-33 + energi proses K-28 + overhead per produk K-32 dan K-29a), semua produk, dasar produksi bulan itu, kumulatif sejak Januari tanpa saldo pembuka. Tidak termasuk bahan, kredit produk ikutan, kapasitas menganggur, dan saldo barang dalam proses.

**2027-01**

| Produk | Upah langsung | Energi proses | Alokasi pool | Mengikuti kegiatan | Biaya konversi |
|---|---|---|---|---|---|
| daging olahan beku | 91.664.046,76 | 14.533.332,62 | 79.253.968,02 | 16.774.087,99 | 202.225.435,40 |
| ikan olahan beku | 60.232.374,49 | 8.306.468,51 | 50.798.724,79 | 10.277.456,11 | 129.615.023,89 |
| siap saji beku | 39.671.973,02 | 6.985.406,95 | 33.419.121,12 | 6.747.103,18 | 86.823.604,26 |
| Jumlah | 191.568.394,28 | 29.825.208,08 | 163.471.813,92 | 33.798.647,28 | 418.664.063,55 |

Pemeriksaan silang: SDM LANGSUNG 191.568.394,28 + sepuluh pool bagian dasar 171.697.988,00 + bagian mengikuti kegiatan 33.798.647,28 + energi 29.825.208,08 − kapasitas menganggur 8.226.174,08 = 418.664.063,55. Saldo kumulatif BIAYA_DISERAP = **-418.664.063,55**.

**2027-02**

| Produk | Upah langsung | Energi proses | Alokasi pool | Mengikuti kegiatan | Biaya konversi |
|---|---|---|---|---|---|
| daging olahan beku | 98.209.714,14 | 17.623.362,72 | 100.782.964,30 | 20.340.540,24 | 236.956.581,40 |
| ikan olahan beku | 60.197.520,49 | 9.395.787,54 | 59.992.291,72 | 11.625.252,53 | 141.210.852,28 |
| siap saji beku | 37.172.321,39 | 7.407.910,75 | 37.067.974,83 | 7.155.193,47 | 88.803.400,43 |
| Jumlah | 195.579.556,02 | 34.427.061,01 | 197.843.230,84 | 39.120.986,24 | 466.970.834,11 |

Pemeriksaan silang: SDM LANGSUNG 195.579.556,02 + sepuluh pool bagian dasar 197.843.230,84 + bagian mengikuti kegiatan 39.120.986,24 + energi 34.427.061,01 − kapasitas menganggur 0,00 = 466.970.834,11. Saldo kumulatif BIAYA_DISERAP = **-885.634.897,66**.

**2027-03**

| Produk | Upah langsung | Energi proses | Alokasi pool | Mengikuti kegiatan | Biaya konversi |
|---|---|---|---|---|---|
| daging olahan beku | 110.271.467,51 | 21.422.579,26 | 98.194.290,75 | 24.725.521,59 | 254.613.859,11 |
| ikan olahan beku | 70.538.653,79 | 11.919.444,69 | 60.949.187,78 | 14.747.731,78 | 158.155.018,04 |
| siap saji beku | 45.105.624,72 | 9.731.527,88 | 38.954.783,62 | 9.399.541,53 | 103.191.477,75 |
| Jumlah | 225.915.746,03 | 43.073.551,83 | 198.098.262,16 | 48.872.794,89 | 515.960.354,91 |

Pemeriksaan silang: SDM LANGSUNG 225.915.746,03 + sepuluh pool bagian dasar 198.098.262,16 + bagian mengikuti kegiatan 48.872.794,89 + energi 43.073.551,83 − kapasitas menganggur 0,00 = 515.960.354,91. Saldo kumulatif BIAYA_DISERAP = **-1.401.595.252,57**.

Hubungan kontrol TB (pecahan penuh, tepat nol): (1) jumlah semua akun neraca termasuk SALDO_LABA = 0; (2) jumlah semua akun laba rugi = − laba bersih kumulatif + saldo IDLE.

| Bulan | Jumlah akun laba rugi | − laba bersih kumulatif | Saldo IDLE | Selisih |
|---|---|---|---|---|
| 2027-01 | -94.288.195,59 | -102.514.369,68 | 8.226.174,08 | 0,00 |
| 2027-02 | -154.466.087,46 | -162.692.261,54 | 8.226.174,08 | 0,00 |
| 2027-03 | -381.656.515,67 | -389.882.689,75 | 8.226.174,08 | 0,00 |

Akun K3_HAK_BAHAN dan K3_BEBAN_HAK_BAHAN nol (blok kosong, K-17) dan tidak ditulis di `kunci.csv`.
