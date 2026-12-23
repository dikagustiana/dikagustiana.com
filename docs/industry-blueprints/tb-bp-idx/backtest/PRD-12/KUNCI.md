# KUNCI PRD-12: pengolahan hasil tani, empat produk dari satu bahan segar (REKAAN)

Dihitung tangan oleh penyusun kunci dari `KEBIJAKAN.md` PRD-12 dan `masukan/` yang sudah ditetapkan (tidak diubah), dengan `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, serta pola PRD-01. Tidak ada rumus registry, skrip mesin, isi paket, atau keluaran mesin yang dibaca. Semua angka rekaan.

Angka rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), dan hanya `kunci.csv` yang dibulatkan ke rupiah. Skrip: `/home/claude/skenario_prd12/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Pabrik pengolahan hasil tani rekaan menerima satu bahan segar (dibayar per kg dengan potongan rafaksi 4%) dan mengolahnya menjadi empat produk: **produk pati**, **produk minyak kasar**, **produk jagung olahan**, dan **produk kacang olahan**. Empat tahap berurutan: persiapan bahan (pekerja harian per jam; menghasilkan kulit dan kotoran), ekstraksi atau pengepresan (pekerja bulanan; menghasilkan ampas dan onggok, dan bungkil untuk minyak kasar), pengeringan (pengering berbahan bakar; pekerja harian per jam; minyak kasar tidak melewatinya), serta sortasi dan kemas (borongan per kg; menghasilkan grade bawah). Tiga kanal: pabrik pengguna (DSO 45 hari), distributor (DSO 30, komisi 1,5%, listing), dan ekspor (DSO 60, komisi 2%, tanpa PPN). Volume jual turun di Februari dan naik di Maret, sehingga Januari di bawah kapasitas normal (beban menganggur) dan Maret tahap ekstraksi kekurangan jam dan membuka satu shift tambahan. Pengering baru dibeli Januari dan Februari, siap pakai Februari; gudang barang jadi disewa mulai Februari; kendaraan distribusi dijual Maret; THR dibayar Maret; dividen Maret.

## 2. Angka masukan dalam bahasa biasa

| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 25 | 1,005 | 1,05 |
| 2027-02 | 28 | 5 | 23 | 1,010025 | 1,05 |
| 2027-03 | 31 | 5 | 26 | 1,015075125 | 1,05 |

Inflasi 0,5% per bulan; kenaikan upah 5% di Januari. Semua input skenario (L1.17) kosong; tanpa valas.

### Penjualan (K-10..K-16)
| Produk | Kanal | Volume Jan / Feb / Mar (kg) | Harga daftar | Potongan | Klaim | Retur |
|---|---|---|---|---|---|---|
| produk pati | pabrik pengguna | 38.000 / 27.000 / 42.000 | 18.500 | 2% | 0,5% | 0% |
| produk pati | distributor | 14.000 / 10.000 / 16.000 | 19.000 | 5% | 0% | 1% |
| produk minyak kasar | pabrik pengguna | 24.000 / 17.000 / 27.000 | 12.500 | 2% | 0,5% | 0% |
| produk minyak kasar | ekspor | 20.000 / 9.000 / 24.000 | 13.200 | 1% | 1% | 0% |
| produk jagung olahan | pabrik pengguna | 45.000 / 33.000 / 50.000 | 9.200 | 2% | 0,5% | 0% |
| produk jagung olahan | distributor | 30.000 / 22.000 / 34.000 | 9.500 | 5% | 0% | 1% |
| produk kacang olahan | distributor | 16.000 / 12.000 / 18.000 | 13.000 | 5% | 0% | 1% |
| produk kacang olahan | ekspor | 12.000 / 8.000 / 15.000 | 14.000 | 1% | 1% | 0% |

| Kanal | Ongkos kirim per kg | Komisi | Listing per bulan | Porsi kena PPN | DSO | Cadangan kerugian |
|---|---|---|---|---|---|---|
| pabrik pengguna | 350 | 0% | 0 | 100% | 45 | 1% |
| distributor | 450 | 1,5% | 6.000.000 | 100% | 30 | 2% |
| ekspor | 600 | 2% | 0 | 0% | 60 | 0,5% |

### Rute, rendemen, produk ikutan (K-21, K-23a)
| Produk | Persiapan | Ekstraksi = kadar − sisa zat × porsi ampas | Pengeringan = 1 − susut air | Sortasi (grade utama) | Kulit | Ampas | Bungkil | Grade bawah |
|---|---|---|---|---|---|---|---|---|
| produk pati | 0,85 | 0,42 − 0,1 × 0,3 = 0,39 | 0,68 | 0,97 | 0,13 | 0,3 | 0 | 0,025 |
| produk minyak kasar | 0,92 | 0,52 − 0,3 × 0,03 = 0,511 | tidak lewat (1) | 0,99 | 0,07 | 0,03 | 0,42 | 0,005 |
| produk jagung olahan | 0,8 | 0,8 − 0,05 × 0,15 = 0,7925 | 0,88 | 0,95 | 0,18 | 0,15 | 0 | 0,04 |
| produk kacang olahan | 0,7 | 0,95 − 0,02 × 0,04 = 0,9492 | 0,94 | 0,92 | 0,28 | 0,04 | 0 | 0,07 |

| Produk ikutan | Tahap | Harga jual Jan / Feb / Mar | Biaya olah dan jual | Hari stok | Stok awal (kg) | Saldo awal |
|---|---|---|---|---|---|---|
| ampas dan onggok | ekstraksi atau pengepresan | 700 / 700 / 750 | 15% | 3 | 25.000 | 14.875.000 |
| bungkil | ekstraksi atau pengepresan | 3.600 / 3.600 / 3.400 | 8% | 10 | 7.000 | 23.100.000 |
| kulit dan kotoran | persiapan bahan | 150 / 150 / 150 | 30% | 2 | 4.000 | 420.000 |
| grade bawah | sortasi dan kemas | 6.500 / 6.500 / 6.500 | 5% | 15 | 5.000 | 30.875.000 |

### Kapasitas dan jam (K-20, K-22, K-22a)
| Tahap | Lini | Shift dasar | Jam per shift | Henti | Shift cadangan | Biaya per shift (dasar) | Basis upah | Tarif borongan |
|---|---|---|---|---|---|---|---|---|
| persiapan bahan | 1 | 2 | 8 | 4% | 0 | 0 | JAM | 0 |
| ekstraksi atau pengepresan | 2 | 2 | 8 | 8% | 1 | 24.000.000 | BULANAN | 0 |
| pengeringan | 1 | 2 | 8 | 6% | 1 | 15.000.000 | JAM | 0 |
| sortasi dan kemas | 1 | 2 | 8 | 3% | 0 | 0 | BORONG | 90 |

| Produk | Jam mesin/kg masuk persiapan bahan | Jam mesin/kg masuk ekstraksi atau pengepresan | Jam mesin/kg masuk pengeringan | Jam mesin/kg masuk sortasi dan kemas | Jam orang/kg masuk persiapan bahan | Jam orang/kg masuk ekstraksi atau pengepresan | Jam orang/kg masuk pengeringan | Jam orang/kg masuk sortasi dan kemas |
|---|---|---|---|---|---|---|---|---|
| produk pati | 0,0004 | 0,00155 | 0,0015 | 0,0008 | 0,0012 | 0,001 | 0,0008 | 0,003 |
| produk minyak kasar | 0,0006 | 0,0028 | 0 | 0,0007 | 0,0015 | 0,0016 | 0 | 0,0025 |
| produk jagung olahan | 0,00045 | 0,00112 | 0,0012 | 0,00075 | 0,001 | 0,0008 | 0,0007 | 0,0028 |
| produk kacang olahan | 0,0008 | 0,00084 | 0,0014 | 0,0012 | 0,003 | 0,0008 | 0,0009 | 0,0045 |

Kapasitas normal 85%. Tarif jam harian Rp21.000 (× indeks upah).

### Barang jadi, bahan, energi (K-23..K-28)
| Produk | Hari stok jadi | Susut opname | Hari WIP | Luas | Stok jadi awal (kg) | Saldo jadi awal | WIP awal | Bahan segar/kg masuk | Kemasan/kg = (1 + rusak) ÷ isi |
|---|---|---|---|---|---|---|---|---|---|
| produk pati | 10 | 0,4% | 1 | 700 | 26.000 | 377.000.000 | 18.000.000 | 1 | (1 + 0,01) ÷ 25 = 0,0404 |
| produk minyak kasar | 12 | 0,2% | 2 | 450 | 24.000 | 163.200.000 | 30.000.000 | 1 | (1 + 0,005) ÷ 20 = 0,05025 |
| produk jagung olahan | 8 | 0,6% | 1 | 600 | 29.000 | 188.500.000 | 15.000.000 | 1,02 | (1 + 0,015) ÷ 25 = 0,0406 |
| produk kacang olahan | 14 | 0,8% | 1 | 350 | 18.000 | 136.800.000 | 12.000.000 | 1,01 | (1 + 0,01) ÷ 25 = 0,0404 |

| Bahan | Harga Jan / Feb / Mar | Harga efektif | Hari stok | Selisih pakai | Stok awal | Saldo awal |
|---|---|---|---|---|---|---|
| bahan segar | 2.600 / 2.600 / 2.450 | 2.708,3333 / 2.708,3333 / 2.552,0833 | 3 | 1% | 75.000 | 202.500.000 |
| kemasan | 6.500 / 6.500 / 6.500 | 6.500,0000 / 6.500,0000 / 6.500,0000 | 20 | 1% | 9.000 | 58.500.000 |

Harga efektif bahan segar = harga per kg bayar ÷ (1 − 0,04). Harga energi dasar: bahan bakar pengering Rp1.100; listrik Rp1.450; air proses Rp7.000 (× indeks inflasi).

| Produk | Tahap | Energi | Pemakaian per kg masuk |
|---|---|---|---|
| produk pati | persiapan bahan | air proses | 0,006 |
| produk pati | ekstraksi atau pengepresan | listrik | 0,06 |
| produk pati | pengeringan | bahan bakar pengering | 0,22 |
| produk pati | pengeringan | listrik | 0,015 |
| produk pati | sortasi dan kemas | listrik | 0,01 |
| produk minyak kasar | persiapan bahan | air proses | 0,001 |
| produk minyak kasar | ekstraksi atau pengepresan | listrik | 0,09 |
| produk minyak kasar | sortasi dan kemas | listrik | 0,008 |
| produk jagung olahan | persiapan bahan | air proses | 0,002 |
| produk jagung olahan | ekstraksi atau pengepresan | listrik | 0,04 |
| produk jagung olahan | pengeringan | bahan bakar pengering | 0,12 |
| produk jagung olahan | pengeringan | listrik | 0,012 |
| produk jagung olahan | sortasi dan kemas | listrik | 0,01 |
| produk kacang olahan | persiapan bahan | air proses | 0,003 |
| produk kacang olahan | ekstraksi atau pengepresan | listrik | 0,03 |
| produk kacang olahan | pengeringan | bahan bakar pengering | 0,1 |
| produk kacang olahan | pengeringan | listrik | 0,015 |
| produk kacang olahan | sortasi dan kemas | listrik | 0,012 |

### Overhead pabrik (K-29..K-32)
| Pool | Dasar per bulan | Tarif per jam mesin | Porsi variabel | Basis |
|---|---|---|---|---|
| SDM tidak langsung | dihitung | - | 20% | jam orang |
| staf pabrik | dihitung | - | 0% | jam orang |
| penyusutan pabrik | dihitung | - | 0% | jam mesin |
| listrik pabrik | 16.000.000 | 16.000 | 60% | jam mesin |
| air dan utilitas | 7.000.000 | 3.500 | 50% | jam mesin |
| pemeliharaan mesin | 10.000.000 | 9.000 | 40% | jam mesin |
| pemeliharaan bangunan | 4.000.000 | - | 0% | luas |
| rumah tangga pabrik | 3.000.000 | - | 0% | jam orang |
| mutu dan sanitasi | 7.000.000 | - | 30% | kg barang jadi |
| asuransi pabrik | 2.500.000 | - | 0% | jam mesin |

### SDM (K-50..K-58)
| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Utang THR awal | Utang gaji awal | Utang BPJS awal |
|---|---|---|---|---|---|---|---|
| LANGSUNG | 22 | 3.900.000 | 500.000 | 10% | 66.000.000 | 32.000.000 | 2.900.000 |
| TIDAK_LANGSUNG | 8 | 3.800.000 | 300.000 | 5% | 20.000.000 | 5.000.000 | 1.100.000 |
| STAF_PABRIK | 5 | 7.000.000 | 1.000.000 | 0% | 28.000.000 | 6.000.000 | 1.200.000 |
| JUAL | 6 | 5.000.000 | 1.000.000 | 0% | 27.000.000 | 5.800.000 | 1.400.000 |
| UMUM | 6 | 8.000.000 | 2.000.000 | 0% | 42.000.000 | 9.200.000 | 1.900.000 |

Faktor THR dan bonus 1; THR dibayar bulan 3, bonus bulan 12. BPJS: KES 4% (batas 12.000.000); JHT 3,7%; JKK 0,24%; JKM 0,3%; JP 2% (batas 10.000.000). Hari gaji belum dibayar 5, BPJS 10, akrual 5. Imbalan kerja Rp6 jt per bulan; pesangon Rp8 jt Februari.

### Beban umum, aset, sewa, pendanaan, pajak
- Beban umum dasar (keuangan dan umum): SEWA_KANTOR_DASAR 8.000.000; ATK_DASAR 2.000.000; PROFESIONAL_DASAR 15.000.000 (× indeks inflasi). Promosi dasar Rp12 jt × indeks inflasi.
- Aset **lini ekstraksi dan pengepresan**: tujuan PABRIK, umur 120 bulan, nilai sisa 0, harga awal 3.000.000.000, akumulasi awal 1.100.000.000, perolehan 2021-07.
- Aset **pengering bahan bakar baru**: tujuan PABRIK, umur 96 bulan, nilai sisa 50.000.000, harga awal 0, akumulasi awal 0, siap pakai 2027-02.
- Aset **kendaraan distribusi**: tujuan JUAL, umur 96 bulan, nilai sisa 80.000.000, harga awal 480.000.000, akumulasi awal 200.000.000, perolehan 2023-01, dilepas 2027-03.
- Aset **peralatan kantor**: tujuan UMUM, umur 36 bulan, nilai sisa 0, harga awal 60.000.000, akumulasi awal 30.000.000, perolehan 2025-07.
- Capex pengering: Rp300 jt Januari, Rp200 jt Februari. Hasil jual kendaraan Rp260 jt Maret.
- Sewa gudang barang jadi: tujuan PABRIK, mulai 2027-02, 24 bulan, Rp20.000.000 per bulan di muka, diskonto 12% per tahun.
- Biaya dibayar di muka: saldo awal 12.000.000 (sisa masa = masa manfaat 12 bulan karena kosong), pembayaran Rp24 jt Januari, masa manfaat 12 bulan.
- kredit investasi (berjangka): saldo awal 1.800.000.000, bunga 12%, angsuran Rp30 jt per bulan. rekening koran (revolver): saldo awal 150.000.000, bunga 15%, plafon 1.000.000.000. Kas minimum 350.000.000.
- PPN 11%; porsi PPN masukan 90%. PPh 22%; koreksi fiskal Rp4 jt per bulan; PPh 25 Rp25 jt per bulan. Pendapatan bunga Rp500 rb per bulan; lain-lain Rp2 jt Februari; dividen Rp150 jt Maret.

### Saldo pembuka 31 Des 2026
| Pos | Nilai |
|---|---|
| Kas | 700.000.000 |
| Piutang usaha | 3.210.000.000 |
| Cadangan kerugian piutang | (32.450.000) |
| Persediaan (bahan, WIP, jadi, ikutan) | 1.270.770.000 |
| Biaya dibayar di muka | 12.000.000 |
| Aset tetap neto | 2.210.000.000 |
| **Jumlah aset** | **7.370.320.000** |
| Liabilitas modal kerja | 1.399.500.000 |
| Pinjaman bank | 1.950.000.000 |
| **Jumlah liabilitas** | **3.349.500.000** |
| Modal disetor | 2.000.000.000 |
| Saldo laba | 2.020.820.000 |

Aset modal kerja pembuka 4.460.320.000; liabilitas modal kerja pembuka 1.399.500.000 (termasuk saldo PPN kurang bayar 40.000.000). Jumlah `tb_awal.csv` = 0.

## 3. Hitungan tangan Januari 2027 (2027-01, 31 hari, 25 hari kerja)

### 3.1 Rencana barang jadi (K-23) dan alur massa (K-21)
- **produk pati**: jual 52.000; target stok = jual bulan berikut 37.000 × 10 ÷ 31 = 11.935,4839; dihapus = 26.000,0000 × 0,004 = 104,0000; produksi = 52.000 + 11.935,4839 + 104,0000 − 26.000,0000 = **38.039,4839**; stok akhir 11.935,4839; input produksi = **173.968,4267**.
- **produk minyak kasar**: jual 44.000; target stok = jual bulan berikut 26.000 × 12 ÷ 31 = 10.064,5161; dihapus = 24.000,0000 × 0,002 = 48,0000; produksi = 44.000 + 10.064,5161 + 48,0000 − 24.000,0000 = **30.112,5161**; stok akhir 10.064,5161; input produksi = **64.699,8276**.
- **produk jagung olahan**: jual 75.000; target stok = jual bulan berikut 55.000 × 8 ÷ 31 = 14.193,5484; dihapus = 29.000,0000 × 0,006 = 174,0000; produksi = 75.000 + 14.193,5484 + 174,0000 − 29.000,0000 = **60.367,5484**; stok akhir 14.193,5484; input produksi = **113.895,8771**.
- **produk kacang olahan**: jual 28.000; target stok = jual bulan berikut 20.000 × 14 ÷ 31 = 9.032,2581; dihapus = 18.000,0000 × 0,008 = 144,0000; produksi = 28.000 + 9.032,2581 + 144,0000 − 18.000,0000 = **19.176,2581**; stok akhir 9.032,2581; input produksi = **33.372,7823**.

| Produk | Tahap | Kg masuk = keluar rantai ÷ rendemen | Keluar bagus | Produk ikutan | Susut |
|---|---|---|---|---|---|
| produk pati | persiapan bahan | 147.873,1627 ÷ 0,85 = **173.968,4267** | 147.873,1627 | 22.615,8955 | 3.479,3685 |
| produk pati | ekstraksi atau pengepresan | 57.670,5335 ÷ 0,39 = **147.873,1627** | 57.670,5335 | 44.361,9488 | 45.840,6804 |
| produk pati | pengeringan | 39.215,9628 ÷ 0,68 = **57.670,5335** | 39.215,9628 | 0,0000 | 18.454,5707 |
| produk pati | sortasi dan kemas | 38.039,4839 ÷ 0,97 = **39.215,9628** | 38.039,4839 | 980,3991 | 196,0798 |
| produk minyak kasar | persiapan bahan | 59.523,8414 ÷ 0,92 = **64.699,8276** | 59.523,8414 | 4.528,9879 | 646,9983 |
| produk minyak kasar | ekstraksi atau pengepresan | 30.416,6830 ÷ 0,511 = **59.523,8414** | 30.416,6830 | 26.785,7286 | 2.321,4298 |
| produk minyak kasar | pengeringan | 0 (tidak lewat) | 0,0000 | 0,0000 | 0,0000 |
| produk minyak kasar | sortasi dan kemas | 30.112,5161 ÷ 0,99 = **30.416,6830** | 30.112,5161 | 152,0834 | 152,0834 |
| produk jagung olahan | persiapan bahan | 91.116,7017 ÷ 0,8 = **113.895,8771** | 91.116,7017 | 20.501,2579 | 2.277,9175 |
| produk jagung olahan | ekstraksi atau pengepresan | 72.209,9861 ÷ 0,7925 = **91.116,7017** | 72.209,9861 | 13.667,5053 | 5.239,2103 |
| produk jagung olahan | pengeringan | 63.544,7878 ÷ 0,88 = **72.209,9861** | 63.544,7878 | 0,0000 | 8.665,1983 |
| produk jagung olahan | sortasi dan kemas | 60.367,5484 ÷ 0,95 = **63.544,7878** | 60.367,5484 | 2.541,7915 | 635,4479 |
| produk kacang olahan | persiapan bahan | 23.360,9476 ÷ 0,7 = **33.372,7823** | 23.360,9476 | 9.344,3790 | 667,4556 |
| produk kacang olahan | ekstraksi atau pengepresan | 22.174,2115 ÷ 0,9492 = **23.360,9476** | 22.174,2115 | 934,4379 | 252,2982 |
| produk kacang olahan | pengeringan | 20.843,7588 ÷ 0,94 = **22.174,2115** | 20.843,7588 | 0,0000 | 1.330,4527 |
| produk kacang olahan | sortasi dan kemas | 19.176,2581 ÷ 0,92 = **20.843,7588** | 19.176,2581 | 1.459,0631 | 208,4376 |

### 3.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
| Tahap | Jam per shift | Jam tersedia shift dasar | Jam mesin dibutuhkan | Utilisasi | Kekurangan | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| persiapan bahan | 25 × 8 × 1 × 0,96 = 192,00 | 2 × 192,00 = 384,00 | 173.968,43 × 0,0004 + 64.699,83 × 0,0006 + 113.895,88 × 0,00045 + 33.372,78 × 0,0008 = **186,3586** | 0,485309 | 0,0000 | 0 | 0 |
| ekstraksi atau pengepresan | 25 × 8 × 2 × 0,92 = 368,00 | 2 × 368,00 = 736,00 | 147.873,16 × 0,00155 + 59.523,84 × 0,0028 + 91.116,70 × 0,00112 + 23.360,95 × 0,00084 = **517,5441** | 0,703185 | 0,0000 | min(1; ⌈0⌉) = **0** | 0 × 24.000.000 × 1,05 = 0,00 |
| pengeringan | 25 × 8 × 1 × 0,94 = 188,00 | 2 × 188,00 = 376,00 | 57.670,53 × 0,0015 + 72.209,99 × 0,0012 + 22.174,21 × 0,0014 = **204,2017** | 0,54309 | 0,0000 | min(1; ⌈0⌉) = **0** | 0 × 15.000.000 × 1,05 = 0,00 |
| sortasi dan kemas | 25 × 8 × 1 × 0,97 = 194,00 | 2 × 194,00 = 388,00 | 39.215,96 × 0,0008 + 30.416,68 × 0,0007 + 63.544,79 × 0,00075 + 20.843,76 × 0,0012 = **125,3355** | 0,32303 | 0,0000 | 0 | 0 |

Utilisasi penentu = **0,703185**; faktor serap = min(1; 0,703185 ÷ 0,85) = **0,827276**.

| Produk | Jam mesin | Jam orang |
|---|---|---|
| produk pati | 416,6693 | 520,4196 |
| produk minyak kasar | 226,7783 | 268,3296 |
| produk jagung olahan | 287,6144 | 415,2616 |
| produk kacang olahan | 102,3778 | 232,5608 |
| Jumlah | 1.033,4399 | 1.436,5716 |

Jam orang per tahap: persiapan bahan 519,8261; ekstraksi atau pengepresan 334,6934; pengeringan 116,6402; sortasi dan kemas 465,4119.

### 3.3 Produk ikutan (K-23a, K-23b, K-15)
- **ampas dan onggok** (ekstraksi atau pengepresan): terbentuk = 147.873,16 × 0,3 + 59.523,84 × 0,03 + 91.116,70 × 0,15 + 23.360,95 × 0,04 = **60.749,6072** kg; NRV = 700 × (1 − 0,15) = 595,00; nilai masuk 36.146.016,30. Target stok = 71.719,3997 × 3 ÷ 31 = 6.940,5871; terjual = 25.000,0000 + 60.749,6072 − 6.940,5871 = **78.809,0202**; rata-rata = (14.875.000,00 + 36.146.016,30) ÷ (25.000,0000 + 60.749,6072) = 595,000000; beban pokok **46.891.366,99**; saldo akhir 6.940,5871 kg, **4.129.649,31**; penjualan = 78.809,0202 × 700 = **55.166.314,11**; olah dan jual = × 0,15 = 8.274.947,12.
- **bungkil** (ekstraksi atau pengepresan): terbentuk = 59.523,84 × 0,42 = **25.000,0134** kg; NRV = 3.600 × (1 − 0,08) = 3.312,00; nilai masuk 82.800.044,35. Target stok = 31.392,9064 × 10 ÷ 31 = 10.126,7440; terjual = 7.000,0000 + 25.000,0134 − 10.126,7440 = **21.873,2694**; rata-rata = (23.100.000,00 + 82.800.044,35) ÷ (7.000,0000 + 25.000,0134) = 3.309,375001; beban pokok **72.386.850,91**; saldo akhir 10.126,7440 kg, **33.513.193,44**; penjualan = 21.873,2694 × 3.600 = **78.743.769,80**; olah dan jual = × 0,08 = 6.299.501,58.
- **kulit dan kotoran** (persiapan bahan): terbentuk = 173.968,43 × 0,13 + 64.699,83 × 0,07 + 113.895,88 × 0,18 + 33.372,78 × 0,28 = **56.990,5203** kg; NRV = 150 × (1 − 0,3) = 105,00; nilai masuk 5.984.004,63. Target stok = 68.390,3158 × 2 ÷ 31 = 4.412,2784; terjual = 4.000,0000 + 56.990,5203 − 4.412,2784 = **56.578,2419**; rata-rata = (420.000,00 + 5.984.004,63) ÷ (4.000,0000 + 56.990,5203) = 105,000000; beban pokok **5.940.715,40**; saldo akhir 4.412,2784 kg, **463.289,24**; penjualan = 56.578,2419 × 150 = **8.486.736,28**; olah dan jual = × 0,3 = 2.546.020,89.
- **grade bawah** (sortasi dan kemas): terbentuk = 39.215,96 × 0,025 + 30.416,68 × 0,005 + 63.544,79 × 0,04 + 20.843,76 × 0,07 = **5.133,3371** kg; NRV = 6.500 × (1 − 0,05) = 6.175,00; nilai masuk 31.698.356,64. Target stok = 6.199,7832 × 15 ÷ 31 = 2.999,8951; terjual = 5.000,0000 + 5.133,3371 − 2.999,8951 = **7.133,4420**; rata-rata = (30.875.000,00 + 31.698.356,64) ÷ (5.000,0000 + 5.133,3371) = 6.175,000000; beban pokok **44.049.004,35**; saldo akhir 2.999,8951 kg, **18.524.352,29**; penjualan = 7.133,4420 × 6.500 = **46.367.373,00**; olah dan jual = × 0,05 = 2.318.368,65.
- Kredit ikutan **produk pati** = 44.361,9488 × 595,00 + 22.615,8955 × 105,00 + 980,3991 × 6.175,00 = **34.823.992,82**.
- Kredit ikutan **produk minyak kasar** = 1.785,7152 × 595,00 + 25.000,0134 × 3.312,00 + 4.528,9879 × 105,00 + 152,0834 × 6.175,00 = **85.277.203,74**.
- Kredit ikutan **produk jagung olahan** = 13.667,5053 × 595,00 + 20.501,2579 × 105,00 + 2.541,7915 × 6.175,00 = **25.980.360,29**.
- Kredit ikutan **produk kacang olahan** = 934,4379 × 595,00 + 9.344,3790 × 105,00 + 1.459,0631 × 6.175,00 = **10.546.865,08**.

### 3.4 Bahan (K-24..K-27)
- **produk pati**: bahan segar = 173.968,4267 × 1 × 1,01 = 175.708,1110; kemasan = 38.039,4839 × 0,0404 × 1,01 = 1.552,1631.
- **produk minyak kasar**: bahan segar = 64.699,8276 × 1 × 1,01 = 65.346,8259; kemasan = 30.112,5161 × 0,05025 × 1,01 = 1.528,2855.
- **produk jagung olahan**: bahan segar = 113.895,8771 × 1,02 × 1,01 = 117.335,5326; kemasan = 60.367,5484 × 0,0406 × 1,01 = 2.475,4317.
- **produk kacang olahan**: bahan segar = 33.372,7823 × 1,01 × 1,01 = 34.043,5752; kemasan = 19.176,2581 × 0,0404 × 1,01 = 782,4680.

| Bahan | Pemakaian | Target stok | Stok awal | Pembelian | Harga | Pembelian Rp | Rata-rata | Pemakaian Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| bahan segar | 392.434,0447 | 468.754,9351 × 3 ÷ 31 = 45.363,3808 | 75.000,0000 | 362.797,4255 | 2.708,3333 | **982.576.360,83** | (202.500.000,00 + 982.576.360,83) ÷ (75.000,0000 + 362.797,4255) = 2.706,905732 | 1.062.281.965,25 | **122.794.395,58** |
| kemasan | 6.338,3483 | 7.573,6858 × 20 ÷ 31 = 4.886,2489 | 9.000,0000 | 2.224,5972 | 6.500,0000 | **14.459.881,88** | (58.500.000,00 + 14.459.881,88) ÷ (9.000,0000 + 2.224,5972) = 6.500,000000 | 41.199.263,94 | **31.760.617,95** |

### 3.5 Energi proses (K-28), indeks inflasi 1,005
- **produk pati**: 173.968,43 × 0,006 × 7.000 × I [air proses, persiapan bahan] = 7.343.207,29 + 147.873,16 × 0,06 × 1.450 × I [listrik, ekstraksi atau pengepresan] = 12.929.289,98 + 57.670,53 × 0,22 × 1.100 × I [bahan bakar pengering, pengeringan] = 14.026.050,44 + 57.670,53 × 0,015 × 1.450 × I [listrik, pengeringan] = 1.260.605,77 + 39.215,96 × 0,01 × 1.450 × I [listrik, sortasi dan kemas] = 571.474,62 = **36.130.628,11**.
- **produk minyak kasar**: 64.699,83 × 0,001 × 7.000 × I [air proses, persiapan bahan] = 455.163,29 + 59.523,84 × 0,09 × 1.450 × I [listrik, ekstraksi atau pengepresan] = 7.806.700,61 + 30.416,68 × 0,008 × 1.450 × I [listrik, sortasi dan kemas] = 354.597,69 = **8.616.461,59**.
- **produk jagung olahan**: 113.895,88 × 0,002 × 7.000 × I [air proses, persiapan bahan] = 1.602.514,99 + 91.116,70 × 0,04 × 1.450 × I [listrik, ekstraksi atau pengepresan] = 5.311.192,54 + 72.209,99 × 0,12 × 1.100 × I [bahan bakar pengering, pengeringan] = 9.579.376,76 + 72.209,99 × 0,012 × 1.450 × I [listrik, pengeringan] = 1.262.736,03 + 63.544,79 × 0,01 × 1.450 × I [listrik, sortasi dan kemas] = 926.006,42 = **18.681.826,74**.
- **produk kacang olahan**: 33.372,78 × 0,003 × 7.000 × I [air proses, persiapan bahan] = 704.332,57 + 23.360,95 × 0,03 × 1.450 × I [listrik, ekstraksi atau pengepresan] = 1.021.282,23 + 22.174,21 × 0,1 × 1.100 × I [bahan bakar pengering, pengeringan] = 2.451.359,08 + 22.174,21 × 0,015 × 1.450 × I [listrik, pengeringan] = 484.700,54 + 20.843,76 × 0,012 × 1.450 × I [listrik, sortasi dan kemas] = 364.494,81 = **5.026.169,23**.

### 3.6 SDM (K-51..K-58), indeks upah 1,05
Upah harian = jam orang tahap JAM (519,8261 + 116,6402) × 21.000 × 1,05 = 14.034.081,58; borongan = kg keluar sortasi 147.695,8065 × 90 × 1,05 = 13.957.253,71; shift tambahan 0,00; **upah harian dan borongan = 27.991.335,29**.

| Kelompok | Dasar upah | Gaji bulanan | Upah harian/borongan/shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | THR dibayar | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.620.000 | 22 × 4.620.000 × 1,1 = 111.804.000,00 | 27.991.335,29 | 8.470.000,00 | 8.470.000,00 | 10.407.936,00 | **167.143.271,29** | 22.547.634,72 | 3.357.398,71 | 74.470.000,00 | 0,00 | 8.470.000,00 |
| TIDAK_LANGSUNG | 4.305.000 | 8 × 4.305.000 × 1,05 = 36.162.000,00 | 0,00 | 2.870.000,00 | 2.870.000,00 | 3.526.656,00 | **45.428.656,00** | 5.832.580,65 | 1.137.630,97 | 22.870.000,00 | 0,00 | 2.870.000,00 |
| STAF_PABRIK | 8.400.000 | 5 × 8.400.000 × 1 = 42.000.000,00 | 0,00 | 3.500.000,00 | 3.500.000,00 | 4.300.800,00 | **53.300.800,00** | 6.774.193,55 | 1.387.354,84 | 31.500.000,00 | 0,00 | 3.500.000,00 |
| JUAL | 6.300.000 | 6 × 6.300.000 × 1 = 37.800.000,00 | 0,00 | 3.150.000,00 | 3.150.000,00 | 3.870.720,00 | **47.970.720,00** | 6.096.774,19 | 1.248.619,35 | 30.150.000,00 | 0,00 | 3.150.000,00 |
| UMUM | 10.500.000 | 6 × 10.500.000 × 1 = 63.000.000,00 | 0,00 | 5.250.000,00 | 5.250.000,00 | 6.391.200,00 | **79.891.200,00** | 10.161.290,32 | 2.061.677,42 | 47.250.000,00 | 0,00 | 5.250.000,00 |

### 3.7 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Capex | Pindah AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|---|---|
| lini ekstraksi dan pengepresan | 3.000.000.000 | 0 | 0 | 25.000.000,00 | 3.000.000.000 | 1.125.000.000,00 | 0 | 0,00 |
| pengering bahan bakar baru | 0 | 300.000.000 | 0 | 0,00 | 0 | 0,00 | 300.000.000 | 0,00 |
| kendaraan distribusi | 480.000.000 | 0 | 0 | 4.166.666,67 | 480.000.000 | 204.166.666,67 | 0 | 0,00 |
| peralatan kantor | 60.000.000 | 0 | 0 | 1.666.666,67 | 60.000.000 | 31.666.666,67 | 0 | 0,00 |

Sewa: liabilitas awal 0,00; tambah 0,00; bunga 0,00; bayar 0; liabilitas akhir **0,00**; penyusutan hak guna 0,00; hak guna akhir **0,00**; pokok 0,00.
Biaya dibayar di muka: 12.000.000,00 + 24.000.000 − amortisasi (1.000.000,00 saldo pembuka + 2.000.000,00 pembayaran) = **33.000.000,00**.

### 3.8 Pool overhead (K-29..K-32)
| Pool (bagian dasar) | Nilai | Porsi variabel | Variabel | Tetap | Terserap | Menganggur | Alokasi produk pati | Alokasi produk minyak kasar | Alokasi produk jagung olahan | Alokasi produk kacang olahan |
|---|---|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 45.428.656,00 | 20% | 9.085.731,20 | 36.342.924,80 | 30.065.640,75 | 6.277.284,05 | 14.183.170,91 | 7.312.877,11 | 11.317.265,62 | 6.338.058,32 |
| staf pabrik | 53.300.800,00 | 0% | 0,00 | 53.300.800,00 | 44.094.489,19 | 9.206.310,81 | 15.973.889,16 | 8.236.175,76 | 12.746.144,56 | 7.138.279,71 |
| penyusutan pabrik | 25.000.000,00 | 0% | 0,00 | 25.000.000,00 | 20.681.907,77 | 4.318.092,23 | 8.338.672,33 | 4.538.443,30 | 5.755.936,90 | 2.048.855,23 |
| listrik pabrik | 16.080.000,00 | 60% | 9.648.000,00 | 6.432.000,00 | 5.321.041,23 | 1.110.958,77 | 6.035.319,92 | 3.284.810,36 | 4.166.001,40 | 1.482.909,55 |
| air dan utilitas | 7.035.000,00 | 50% | 3.517.500,00 | 3.517.500,00 | 2.909.944,42 | 607.555,58 | 2.591.460,79 | 1.410.440,10 | 1.788.808,12 | 636.735,42 |
| pemeliharaan mesin | 10.050.000,00 | 40% | 4.020.000,00 | 6.030.000,00 | 4.988.476,15 | 1.041.523,85 | 3.632.098,73 | 1.976.822,39 | 2.507.129,46 | 892.425,58 |
| pemeliharaan bangunan | 4.020.000,00 | 0% | 0,00 | 4.020.000,00 | 3.325.650,77 | 694.349,23 | 1.108.550,26 | 712.639,45 | 950.185,93 | 554.275,13 |
| rumah tangga pabrik | 3.015.000,00 | 0% | 0,00 | 3.015.000,00 | 2.494.238,08 | 520.761,92 | 903.575,10 | 465.885,50 | 720.995,29 | 403.782,18 |
| mutu dan sanitasi | 7.035.000,00 | 30% | 2.110.500,00 | 4.924.500,00 | 4.073.922,19 | 850.577,81 | 1.592.815,90 | 1.260.892,35 | 2.527.752,24 | 802.961,70 |
| asuransi pabrik | 2.512.500,00 | 0% | 0,00 | 2.512.500,00 | 2.078.531,73 | 433.968,27 | 838.036,57 | 456.113,55 | 578.471,66 | 205.909,95 |
| **Jumlah** | 173.476.956,00 |  | 28.381.731,20 | 145.095.224,80 | 120.033.842,29 | **25.061.382,51** | **55.197.589,66** | **29.655.099,88** | **43.058.691,19** | **20.504.192,76** |

Penyusutan pabrik = aset PABRIK 25.000.000,00 + hak guna 0,00.
Bagian mengikuti kegiatan (K-29a): listrik pabrik = 16.000 × 1.033,4399 × 1,005 = 16.617.714,03; air dan utilitas = 3.500 × 1.033,4399 × 1,005 = 3.635.124,94; pemeliharaan mesin = 9.000 × 1.033,4399 × 1,005 = 9.347.464,14; jumlah 29.600.303,11, dibagi menurut jam mesin: produk pati 11.934.451,67; produk minyak kasar 6.495.498,33; produk jagung olahan 8.237.996,16; produk kacang olahan 2.932.356,95.
Overhead pabrik tunai pool 4–10 (dasar + kegiatan) = **79.347.803,11**.

### 3.9 Biaya produksi, WIP, barang jadi (K-33..K-37)
- **produk pati**: bahan 485.714.353,04 (segar 475.625.292,89, kemasan 10.089.060,15); upah langsung = 167.143.271,29 × 520,4196 ÷ 1.436,5716 = 60.550.153,52; energi 36.130.628,11; overhead 55.197.589,66 + 11.934.451,67 = 67.132.041,33; kredit ikutan (34.823.992,82); **biaya produksi 614.703.183,18**. WIP akhir = × 1 ÷ 31 = **19.829.134,94**; selesai = 614.703.183,18 + 18.000.000,00 − 19.829.134,94 = 612.874.048,24; biaya per kg = (377.000.000,00 + 612.874.048,24) ÷ (26.000,0000 + 38.039,4839) = 15.457,245880; beban pokok = 52.000 × = **803.776.785,77**; susut opname = 104,0000 × = **1.607.553,57**; barang jadi akhir **184.489.708,89**.
- **produk minyak kasar**: bahan 186.821.553,19 (segar 176.887.697,60, kemasan 9.933.855,59); upah langsung = 167.143.271,29 × 268,3296 ÷ 1.436,5716 = 31.219.805,12; energi 8.616.461,59; overhead 29.655.099,88 + 6.495.498,33 = 36.150.598,22; kredit ikutan (85.277.203,74); **biaya produksi 177.531.214,38**. WIP akhir = × 2 ÷ 31 = **11.453.626,73**; selesai = 177.531.214,38 + 30.000.000,00 − 11.453.626,73 = 196.077.587,64; biaya per kg = (163.200.000,00 + 196.077.587,64) ÷ (24.000,0000 + 30.112,5161) = 6.639,454480; beban pokok = 44.000 × = **292.135.997,12**; susut opname = 48,0000 × = **318.693,82**; barang jadi akhir **66.822.896,70**.
- **produk jagung olahan**: bahan 333.706.531,88 (segar 317.616.225,90, kemasan 16.090.305,98); upah langsung = 167.143.271,29 × 415,2616 ÷ 1.436,5716 = 48.315.159,95; energi 18.681.826,74; overhead 43.058.691,19 + 8.237.996,16 = 51.296.687,35; kredit ikutan (25.980.360,29); **biaya produksi 426.019.845,63**. WIP akhir = × 1 ÷ 31 = **13.742.575,67**; selesai = 426.019.845,63 + 15.000.000,00 − 13.742.575,67 = 427.277.269,97; biaya per kg = (188.500.000,00 + 427.277.269,97) ÷ (29.000,0000 + 60.367,5484) = 6.890,390092; beban pokok = 75.000 × = **516.779.256,91**; susut opname = 174,0000 × = **1.198.927,88**; barang jadi akhir **97.799.085,18**.
- **produk kacang olahan**: bahan 97.238.791,07 (segar 92.152.748,85, kemasan 5.086.042,22); upah langsung = 167.143.271,29 × 232,5608 ÷ 1.436,5716 = 27.058.152,69; energi 5.026.169,23; overhead 20.504.192,76 + 2.932.356,95 = 23.436.549,71; kredit ikutan (10.546.865,08); **biaya produksi 142.212.797,62**. WIP akhir = × 1 ÷ 31 = **4.587.509,60**; selesai = 142.212.797,62 + 12.000.000,00 − 4.587.509,60 = 149.625.288,02; biaya per kg = (136.800.000,00 + 149.625.288,02) ÷ (18.000,0000 + 19.176,2581) = 7.704,521728; beban pokok = 28.000 × = **215.726.608,38**; susut opname = 144,0000 × = **1.109.451,13**; barang jadi akhir **69.589.228,51**.
- Beban pokok penjualan = produk 1.828.418.648,19 + menganggur 25.061.382,51 + susut opname 4.234.626,39 + produk ikutan 169.267.937,65 = **2.026.982.594,75**.

### 3.10 Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| produk pati | pabrik pengguna | 38.000 × 18.500 = 703.000.000 | 14.060.000,00 | 3.515.000,00 | 0,00 | **685.425.000,00** |
| produk pati | distributor | 14.000 × 19.000 = 266.000.000 | 13.300.000,00 | 0,00 | 2.527.000,00 | **250.173.000,00** |
| produk minyak kasar | pabrik pengguna | 24.000 × 12.500 = 300.000.000 | 6.000.000,00 | 1.500.000,00 | 0,00 | **292.500.000,00** |
| produk minyak kasar | ekspor | 20.000 × 13.200 = 264.000.000 | 2.640.000,00 | 2.640.000,00 | 0,00 | **258.720.000,00** |
| produk jagung olahan | pabrik pengguna | 45.000 × 9.200 = 414.000.000 | 8.280.000,00 | 2.070.000,00 | 0,00 | **403.650.000,00** |
| produk jagung olahan | distributor | 30.000 × 9.500 = 285.000.000 | 14.250.000,00 | 0,00 | 2.707.500,00 | **268.042.500,00** |
| produk kacang olahan | distributor | 16.000 × 13.000 = 208.000.000 | 10.400.000,00 | 0,00 | 1.976.000,00 | **195.624.000,00** |
| produk kacang olahan | ekspor | 12.000 × 14.000 = 168.000.000 | 1.680.000,00 | 1.680.000,00 | 0,00 | **164.640.000,00** |

Neto per kanal: pabrik pengguna 1.381.575.000,00; distributor 713.839.500,00; ekspor 423.360.000,00. Produk ikutan 188.764.193,20. **Pendapatan bersih = 2.707.538.693,20**.

### 3.11 Beban penjualan dan umum (K-40..K-45, K-90)
- Pengiriman = 107.000 × 350 + 60.000 × 450 + 32.000 × 600 = 83.650.000,00. Komisi = 713.839.500,00 × 0,015 + 423.360.000,00 × 0,02 = 19.174.792,50. Promosi 12.060.000,00. Listing 6.000.000.
- Piutang: pabrik pengguna = 1.381.575.000,00 × (1 + 1 × 0,11) × 45 ÷ 31 = 2.226.118.427,42, cadangan 22.261.184,27; distributor = 713.839.500,00 × (1 + 1 × 0,11) × 30 ÷ 31 = 766.801.785,48, cadangan 15.336.035,71; ekspor = 423.360.000,00 × (1 + 0 × 0,11) × 60 ÷ 31 = 819.406.451,61, cadangan 4.097.032,26. Beban kerugian piutang = 41.694.252,24 − 32.450.000,00 = 9.244.252,24.
- SDM JUAL 47.970.720,00; penyusutan JUAL 4.166.666,67; olah dan jual ikutan 19.438.838,24. **Beban penjualan = 201.705.269,64**.
- Beban umum = tunai 25.125.000,00 + SDM UMUM 79.891.200,00 + penyusutan UMUM 1.666.666,67 + imbalan 6.000.000 + amortisasi 3.000.000,00 = **115.682.866,67**.

### 3.12 Lain-lain, keuangan, pajak (K-63, K-70, K-83..K-87)
- Lain-lain = laba pelepasan 0,00 + input 0 = **0,00**. Laba usaha **363.167.962,14**; penyusutan total 30.833.333,33; EBITDA **394.001.295,47**.
- Bunga kredit investasi = 1.800.000.000 × 0,12 ÷ 12 = 18.000.000,00; bunga rekening koran = 150.000.000,00 × 0,15 ÷ 12 = 1.875.000,00; bunga sewa 0,00; pendapatan bunga 500.000; **beban keuangan bersih 19.375.000,00**.
- Laba sebelum pajak **343.792.962,14**; PKP kumulatif 347.792.962,14; PPh tahun berjalan = × 0,22 = **76.514.451,67**; beban pajak kini **76.514.451,67**; laba bersih **267.278.510,47**.
- Utang PPh = 0,00 + 76.514.451,67 − 25.000.000 = **51.514.451,67** (bertanda, di liabilitas modal kerja).

### 3.13 PPN (K-80..K-82)
- Keluaran = (1.381.575.000,00 × 1 + 713.839.500,00 × 1 + 423.360.000,00 × 0 + ikutan 188.764.193,20) × 0,11 = **251.259.656,25**.
- Dasar non-bahan = umum 25.125.000,00 + overhead tunai 79.347.803,11 + energi 68.455.085,66 + kirim 83.650.000,00 + promosi 12.060.000,00 + listing 6.000.000 + olah ikutan 19.438.838,24 = **294.076.727,01**.
- Masukan = (bahan 997.036.242,71 + 294.076.727,01 + capex 300.000.000) × 0,11 × 0,9 = **157.520.184,00**. Setoran = 40.000.000,00. Saldo = 40.000.000,00 + 251.259.656,25 − 157.520.184,00 − 40.000.000,00 = **93.739.472,25**.

### 3.14 Modal kerja (K-90..K-96)
- Utang bahan = 997.036.242,71 × 1,099 × 20 ÷ 31 = 706.930.858,54; utang lain = 294.076.727,01 × 1,099 × 20 ÷ 31 = 208.509.885,79; akrual = (25.125.000,00 + 79.347.803,11 + 68.455.085,66) × 5 ÷ 31 = 27.891.594,96; imbalan = 240.000.000 + 6.000.000 − 0 = 246.000.000.
- Persediaan = bahan 154.555.013,52 + WIP 49.612.846,94 + jadi 418.700.919,29 + ikutan 56.630.484,27.
- **Aset modal kerja = 4.483.131.676,30** (piutang 3.812.326.664,52 − cadangan 41.694.252,24 + persediaan + dibayar di muka 33.000.000,00).
- **Liabilitas modal kerja = 1.624.671.417,94** (utang bahan, utang lain, akrual, THR 206.240.000,00, gaji 51.412.473,43, BPJS 9.192.681,29, bonus 23.240.000,00, imbalan, PPh 51.514.451,67, PPN 93.739.472,25).

### 3.15 Arus kas (K-103, K-71)
- Operasi = 267.278.510,47 + 30.833.333,33 − 0,00 − (4.483.131.676,30 − 4.460.320.000,00) + (1.624.671.417,94 − 1.399.500.000,00) = **500.471.585,44**.
- Investasi = 0 − 300.000.000 = **-300.000.000,00**. Pendanaan sebelum revolver = − angsuran 30.000.000 − pokok sewa 0,00 − dividen 0 = **-30.000.000,00**.
- Kas sebelum revolver = 700.000.000,00 + 500.471.585,44 + -300.000.000,00 + -30.000.000,00 = 870.471.585,44; kas minimum 350.000.000; lunasi 150.000.000,00 (saldo revolver bulan lalu 150.000.000,00). Pendanaan **-180.000.000,00**; arus kas bersih **20.471.585,44**; kas akhir **720.471.585,44**.
- Pemeriksaan metode langsung: 700.000.000,00 + masuk 2.356.971.684,93 − keluar 2.336.500.099,49 = 720.471.585,44 (selisih 0,00).

### 3.16 Neraca (K-102)
- Aset = kas 720.471.585,44 + MK 4.483.131.676,30 + aset tetap neto (3.540.000.000 − 1.360.833.333,33) + AdP 300.000.000 + hak guna 0,00 = **7.682.769.928,41**.
- Liabilitas = MK 1.624.671.417,94 + kredit investasi 1.770.000.000 + rekening koran 0,00 + sewa 0,00 = **3.394.671.417,94**.
- Ekuitas = modal 2.000.000.000 + saldo laba (2.020.820.000,00 + 267.278.510,47 − 0 = 2.288.098.510,47) = **4.288.098.510,47**. Selisih = 0,00.

## 4. Hitungan tangan Februari 2027 (2027-02, 28 hari, 23 hari kerja)

### 4.1 Rencana barang jadi (K-23) dan alur massa (K-21)
- **produk pati**: jual 37.000; target stok = jual bulan berikut 58.000 × 10 ÷ 28 = 20.714,2857; dihapus = 11.935,4839 × 0,004 = 47,7419; produksi = 37.000 + 20.714,2857 + 47,7419 − 11.935,4839 = **45.826,5438**; stok akhir 20.714,2857; input produksi = **209.581,4904**.
- **produk minyak kasar**: jual 26.000; target stok = jual bulan berikut 51.000 × 12 ÷ 28 = 21.857,1429; dihapus = 10.064,5161 × 0,002 = 20,1290; produksi = 26.000 + 21.857,1429 + 20,1290 − 10.064,5161 = **37.812,7558**; stok akhir 21.857,1429; input produksi = **81.244,5818**.
- **produk jagung olahan**: jual 55.000; target stok = jual bulan berikut 84.000 × 8 ÷ 28 = 24.000,0000; dihapus = 14.193,5484 × 0,006 = 85,1613; produksi = 55.000 + 24.000,0000 + 85,1613 − 14.193,5484 = **64.891,6129**; stok akhir 24.000,0000; input produksi = **122.431,4614**.
- **produk kacang olahan**: jual 20.000; target stok = jual bulan berikut 33.000 × 14 ÷ 28 = 16.500,0000; dihapus = 9.032,2581 × 0,008 = 72,2581; produksi = 20.000 + 16.500,0000 + 72,2581 − 9.032,2581 = **27.540,0000**; stok akhir 16.500,0000; input produksi = **47.928,3508**.

| Produk | Tahap | Kg masuk = keluar rantai ÷ rendemen | Keluar bagus | Produk ikutan | Susut |
|---|---|---|---|---|---|
| produk pati | persiapan bahan | 178.144,2668 ÷ 0,85 = **209.581,4904** | 178.144,2668 | 27.245,5938 | 4.191,6298 |
| produk pati | ekstraksi atau pengepresan | 69.476,2641 ÷ 0,39 = **178.144,2668** | 69.476,2641 | 53.443,2801 | 55.224,7227 |
| produk pati | pengeringan | 47.243,8596 ÷ 0,68 = **69.476,2641** | 47.243,8596 | 0,0000 | 22.232,4045 |
| produk pati | sortasi dan kemas | 45.826,5438 ÷ 0,97 = **47.243,8596** | 45.826,5438 | 1.181,0965 | 236,2193 |
| produk minyak kasar | persiapan bahan | 74.745,0152 ÷ 0,92 = **81.244,5818** | 74.745,0152 | 5.687,1207 | 812,4458 |
| produk minyak kasar | ekstraksi atau pengepresan | 38.194,7028 ÷ 0,511 = **74.745,0152** | 38.194,7028 | 33.635,2569 | 2.915,0556 |
| produk minyak kasar | pengeringan | 0 (tidak lewat) | 0,0000 | 0,0000 | 0,0000 |
| produk minyak kasar | sortasi dan kemas | 37.812,7558 ÷ 0,99 = **38.194,7028** | 37.812,7558 | 190,9735 | 190,9735 |
| produk jagung olahan | persiapan bahan | 97.945,1691 ÷ 0,8 = **122.431,4614** | 97.945,1691 | 22.037,6631 | 2.448,6292 |
| produk jagung olahan | ekstraksi atau pengepresan | 77.621,5465 ÷ 0,7925 = **97.945,1691** | 77.621,5465 | 14.691,7754 | 5.631,8472 |
| produk jagung olahan | pengeringan | 68.306,9610 ÷ 0,88 = **77.621,5465** | 68.306,9610 | 0,0000 | 9.314,5856 |
| produk jagung olahan | sortasi dan kemas | 64.891,6129 ÷ 0,95 = **68.306,9610** | 64.891,6129 | 2.732,2784 | 683,0696 |
| produk kacang olahan | persiapan bahan | 33.549,8456 ÷ 0,7 = **47.928,3508** | 33.549,8456 | 13.419,9382 | 958,5670 |
| produk kacang olahan | ekstraksi atau pengepresan | 31.845,5134 ÷ 0,9492 = **33.549,8456** | 31.845,5134 | 1.341,9938 | 362,3383 |
| produk kacang olahan | pengeringan | 29.934,7826 ÷ 0,94 = **31.845,5134** | 29.934,7826 | 0,0000 | 1.910,7308 |
| produk kacang olahan | sortasi dan kemas | 27.540,0000 ÷ 0,92 = **29.934,7826** | 27.540,0000 | 2.095,4348 | 299,3478 |

### 4.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
| Tahap | Jam per shift | Jam tersedia shift dasar | Jam mesin dibutuhkan | Utilisasi | Kekurangan | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| persiapan bahan | 23 × 8 × 1 × 0,96 = 176,64 | 2 × 176,64 = 353,28 | 209.581,49 × 0,0004 + 81.244,58 × 0,0006 + 122.431,46 × 0,00045 + 47.928,35 × 0,0008 = **226,0162** | 0,639765 | 0,0000 | 0 | 0 |
| ekstraksi atau pengepresan | 23 × 8 × 2 × 0,92 = 338,56 | 2 × 338,56 = 677,12 | 178.144,27 × 0,00155 + 74.745,02 × 0,0028 + 97.945,17 × 0,00112 + 33.549,85 × 0,00084 = **623,2901** | 0,920502 | 0,0000 | min(1; ⌈0⌉) = **0** | 0 × 24.000.000 × 1,05 = 0,00 |
| pengeringan | 23 × 8 × 1 × 0,94 = 172,96 | 2 × 172,96 = 345,92 | 69.476,26 × 0,0015 + 77.621,55 × 0,0012 + 31.845,51 × 0,0014 = **241,9440** | 0,699422 | 0,0000 | min(1; ⌈0⌉) = **0** | 0 × 15.000.000 × 1,05 = 0,00 |
| sortasi dan kemas | 23 × 8 × 1 × 0,97 = 178,48 | 2 × 178,48 = 356,96 | 47.243,86 × 0,0008 + 38.194,70 × 0,0007 + 68.306,96 × 0,00075 + 29.934,78 × 0,0012 = **151,6833** | 0,424931 | 0,0000 | 0 | 0 |

Utilisasi penentu = **0,920502**; faktor serap = min(1; 0,920502 ÷ 0,85) = **1**.

| Produk | Jam mesin | Jam orang |
|---|---|---|
| produk pati | 501,9657 | 626,9546 |
| produk minyak kasar | 284,7691 | 336,9457 |
| produk jagung olahan | 309,1688 | 446,3822 |
| produk kacang olahan | 147,0300 | 333,9924 |
| Jumlah | 1.242,9336 | 1.744,2749 |

Jam orang per tahap: persiapan bahan 639,5812; ekstraksi atau pengepresan 402,9323; pengeringan 138,5771; sortasi dan kemas 563,1843.

### 4.3 Produk ikutan (K-23a, K-23b, K-15)
- **ampas dan onggok** (ekstraksi atau pengepresan): terbentuk = 178.144,27 × 0,3 + 74.745,02 × 0,03 + 97.945,17 × 0,15 + 33.549,85 × 0,04 = **71.719,3997** kg; NRV = 700 × (1 − 0,15) = 595,00; nilai masuk 42.673.042,82. Target stok = 88.361,8728 × 3 ÷ 28 = 9.467,3435; terjual = 6.940,5871 + 71.719,3997 − 9.467,3435 = **69.192,6433**; rata-rata = (4.129.649,31 + 42.673.042,82) ÷ (6.940,5871 + 71.719,3997) = 595,000000; beban pokok **41.169.622,74**; saldo akhir 9.467,3435 kg, **5.633.069,39**; penjualan = 69.192,6433 × 700 = **48.434.850,28**; olah dan jual = × 0,15 = 7.265.227,54.
- **bungkil** (ekstraksi atau pengepresan): terbentuk = 74.745,02 × 0,42 = **31.392,9064** kg; NRV = 3.600 × (1 − 0,08) = 3.312,00; nilai masuk 103.973.306,00. Target stok = 40.621,4254 × 10 ÷ 28 = 14.507,6519; terjual = 10.126,7440 + 31.392,9064 − 14.507,6519 = **27.011,9985**; rata-rata = (33.513.193,44 + 103.973.306,00) ÷ (10.126,7440 + 31.392,9064) = 3.311,359756; beban pokok **89.446.444,67**; saldo akhir 14.507,6519 kg, **48.040.054,77**; penjualan = 27.011,9985 × 3.600 = **97.243.194,48**; olah dan jual = × 0,08 = 7.779.455,56.
- **kulit dan kotoran** (persiapan bahan): terbentuk = 209.581,49 × 0,13 + 81.244,58 × 0,07 + 122.431,46 × 0,18 + 47.928,35 × 0,28 = **68.390,3158** kg; NRV = 150 × (1 − 0,3) = 105,00; nilai masuk 7.180.983,15. Target stok = 83.853,4856 × 2 ÷ 28 = 5.989,5347; terjual = 4.412,2784 + 68.390,3158 − 5.989,5347 = **66.813,0595**; rata-rata = (463.289,24 + 7.180.983,15) ÷ (4.412,2784 + 68.390,3158) = 105,000000; beban pokok **7.015.371,25**; saldo akhir 5.989,5347 kg, **628.901,14**; penjualan = 66.813,0595 × 150 = **10.021.958,93**; olah dan jual = × 0,3 = 3.006.587,68.
- **grade bawah** (sortasi dan kemas): terbentuk = 47.243,86 × 0,025 + 38.194,70 × 0,005 + 68.306,96 × 0,04 + 29.934,78 × 0,07 = **6.199,7832** kg; NRV = 6.500 × (1 − 0,05) = 6.175,00; nilai masuk 38.283.661,41. Target stok = 7.536,9611 × 15 ÷ 28 = 4.037,6577; terjual = 2.999,8951 + 6.199,7832 − 4.037,6577 = **5.162,0206**; rata-rata = (18.524.352,29 + 38.283.661,41) ÷ (2.999,8951 + 6.199,7832) = 6.175,000000; beban pokok **31.875.477,16**; saldo akhir 4.037,6577 kg, **24.932.536,54**; penjualan = 5.162,0206 × 6.500 = **33.553.133,86**; olah dan jual = × 0,05 = 1.677.656,69.
- Kredit ikutan **produk pati** = 53.443,2801 × 595,00 + 27.245,5938 × 105,00 + 1.181,0965 × 6.175,00 = **41.952.809,80**.
- Kredit ikutan **produk minyak kasar** = 2.242,3505 × 595,00 + 31.392,9064 × 3.312,00 + 5.687,1207 × 105,00 + 190,9735 × 6.175,00 = **107.083.913,65**.
- Kredit ikutan **produk jagung olahan** = 14.691,7754 × 595,00 + 22.037,6631 × 105,00 + 2.732,2784 × 6.175,00 = **27.927.380,32**.
- Kredit ikutan **produk kacang olahan** = 1.341,9938 × 595,00 + 13.419,9382 × 105,00 + 2.095,4348 × 6.175,00 = **15.146.889,62**.

### 4.4 Bahan (K-24..K-27)
- **produk pati**: bahan segar = 209.581,4904 × 1 × 1,01 = 211.677,3053; kemasan = 45.826,5438 × 0,0404 × 1,01 = 1.869,9063.
- **produk minyak kasar**: bahan segar = 81.244,5818 × 1 × 1,01 = 82.057,0276; kemasan = 37.812,7558 × 0,05025 × 1,01 = 1.919,0919.
- **produk jagung olahan**: bahan segar = 122.431,4614 × 1,02 × 1,01 = 126.128,8915; kemasan = 64.891,6129 × 0,0406 × 1,01 = 2.660,9455.
- **produk kacang olahan**: bahan segar = 47.928,3508 × 1,01 × 1,01 = 48.891,7107; kemasan = 27.540,0000 × 0,0404 × 1,01 = 1.123,7422.

| Bahan | Pemakaian | Target stok | Stok awal | Pembelian | Harga | Pembelian Rp | Rata-rata | Pemakaian Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| bahan segar | 468.754,9351 | 580.229,6689 × 3 ÷ 28 = 62.167,4645 | 45.363,3808 | 485.559,0188 | 2.708,3333 | **1.315.055.675,98** | (122.794.395,58 + 1.315.055.675,98) ÷ (45.363,3808 + 485.559,0188) = 2.708,211355 | 1.269.487.438,19 | **168.362.633,37** |
| kemasan | 7.573,6858 | 9.413,3934 × 20 ÷ 28 = 6.723,8524 | 4.886,2489 | 9.411,2893 | 6.500,0000 | **61.173.380,60** | (31.760.617,95 + 61.173.380,60) ÷ (4.886,2489 + 9.411,2893) = 6.500,000000 | 49.228.957,82 | **43.705.040,73** |

### 4.5 Energi proses (K-28), indeks inflasi 1,010025
- **produk pati**: 209.581,49 × 0,006 × 7.000 × I [air proses, persiapan bahan] = 8.890.666,88 + 178.144,27 × 0,06 × 1.450 × I [listrik, ekstraksi atau pengepresan] = 15.653.924,19 + 69.476,26 × 0,22 × 1.100 × I [bahan bakar pengering, pengeringan] = 16.981.808,79 + 69.476,26 × 0,015 × 1.450 × I [listrik, pengeringan] = 1.526.257,61 + 47.243,86 × 0,01 × 1.450 × I [listrik, sortasi dan kemas] = 691.903,45 = **43.744.560,93**.
- **produk minyak kasar**: 81.244,58 × 0,001 × 7.000 × I [air proses, persiapan bahan] = 574.413,41 + 74.745,02 × 0,09 × 1.450 × I [listrik, ekstraksi atau pengepresan] = 9.852.010,59 + 38.194,70 × 0,008 × 1.450 × I [listrik, sortasi dan kemas] = 447.500,21 = **10.873.924,21**.
- **produk jagung olahan**: 122.431,46 × 0,002 × 7.000 × I [air proses, persiapan bahan] = 1.731.223,72 + 97.945,17 × 0,04 × 1.450 × I [listrik, ekstraksi atau pengepresan] = 5.737.770,03 + 77.621,55 × 0,12 × 1.100 × I [bahan bakar pengering, pengeringan] = 10.348.760,74 + 77.621,55 × 0,012 × 1.450 × I [listrik, pengeringan] = 1.364.154,82 + 68.306,96 × 0,01 × 1.450 × I [listrik, sortasi dan kemas] = 1.000.380,20 = **20.182.289,51**.
- **produk kacang olahan**: 47.928,35 × 0,003 × 7.000 × I [air proses, persiapan bahan] = 1.016.585,48 + 33.549,85 × 0,03 × 1.450 × I [listrik, ekstraksi atau pengepresan] = 1.474.048,95 + 31.845,51 × 0,1 × 1.100 × I [bahan bakar pengering, pengeringan] = 3.538.124,12 + 31.845,51 × 0,015 × 1.450 × I [listrik, pengeringan] = 699.583,63 + 29.934,78 × 0,012 × 1.450 × I [listrik, sortasi dan kemas] = 526.086,89 = **7.254.429,07**.

### 4.6 SDM (K-51..K-58), indeks upah 1,05
Upah harian = jam orang tahap JAM (639,5812 + 138,5771) × 21.000 × 1,05 = 17.158.388,99; borongan = kg keluar sortasi 176.070,9124 × 90 × 1,05 = 16.638.701,23; shift tambahan 0,00; **upah harian dan borongan = 33.797.090,22**.

| Kelompok | Dasar upah | Gaji bulanan | Upah harian/borongan/shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | THR dibayar | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.620.000 | 22 × 4.620.000 × 1,1 = 111.804.000,00 | 33.797.090,22 | 8.470.000,00 | 8.470.000,00 | 10.407.936,00 | **172.949.026,22** | 26.000.194,68 | 3.717.120,00 | 82.940.000,00 | 0,00 | 16.940.000,00 |
| TIDAK_LANGSUNG | 4.305.000 | 8 × 4.305.000 × 1,05 = 36.162.000,00 | 0,00 | 2.870.000,00 | 2.870.000,00 | 3.526.656,00 | **45.428.656,00** | 6.457.500,00 | 1.259.520,00 | 25.740.000,00 | 0,00 | 5.740.000,00 |
| STAF_PABRIK | 8.400.000 | 5 × 8.400.000 × 1 = 42.000.000,00 | 0,00 | 3.500.000,00 | 3.500.000,00 | 4.300.800,00 | **53.300.800,00** | 7.500.000,00 | 1.536.000,00 | 35.000.000,00 | 0,00 | 7.000.000,00 |
| JUAL | 6.300.000 | 6 × 6.300.000 × 1 = 37.800.000,00 | 0,00 | 3.150.000,00 | 3.150.000,00 | 3.870.720,00 | **47.970.720,00** | 6.750.000,00 | 1.382.400,00 | 33.300.000,00 | 0,00 | 6.300.000,00 |
| UMUM | 10.500.000 | 6 × 10.500.000 × 1 = 63.000.000,00 | 0,00 | 5.250.000,00 | 5.250.000,00 | 6.391.200,00 | **79.891.200,00** | 11.250.000,00 | 2.282.571,43 | 52.500.000,00 | 0,00 | 10.500.000,00 |

### 4.7 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Capex | Pindah AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|---|---|
| lini ekstraksi dan pengepresan | 3.000.000.000 | 0 | 0 | 25.000.000,00 | 3.000.000.000 | 1.150.000.000,00 | 0 | 0,00 |
| pengering bahan bakar baru | 0 | 200.000.000 | 500.000.000 | 4.687.500,00 | 500.000.000 | 4.687.500,00 | 0 | 0,00 |
| kendaraan distribusi | 480.000.000 | 0 | 0 | 4.166.666,67 | 480.000.000 | 208.333.333,33 | 0 | 0,00 |
| peralatan kantor | 60.000.000 | 0 | 0 | 1.666.666,67 | 60.000.000 | 33.333.333,33 | 0 | 0,00 |

Sewa: liabilitas awal 0,00; tambah 429.116.422,60 (anuitas di muka 24 × 20.000.000, 1% per bulan); bunga 0,00; bayar 20.000.000; liabilitas akhir **409.116.422,60**; penyusutan hak guna 17.879.850,94; hak guna akhir **411.236.571,66**; pokok 20.000.000,00.
Biaya dibayar di muka: 33.000.000,00 + 0 − amortisasi (1.000.000,00 saldo pembuka + 2.000.000,00 pembayaran) = **30.000.000,00**.

### 4.8 Pool overhead (K-29..K-32)
| Pool (bagian dasar) | Nilai | Porsi variabel | Variabel | Tetap | Terserap | Menganggur | Alokasi produk pati | Alokasi produk minyak kasar | Alokasi produk jagung olahan | Alokasi produk kacang olahan |
|---|---|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 45.428.656,00 | 20% | 9.085.731,20 | 36.342.924,80 | 36.342.924,80 | 0,00 | 16.328.680,30 | 8.775.559,61 | 11.625.771,98 | 8.698.644,11 |
| staf pabrik | 53.300.800,00 | 0% | 0,00 | 53.300.800,00 | 53.300.800,00 | 0,00 | 19.158.209,81 | 10.296.240,06 | 13.640.353,94 | 10.205.996,19 |
| penyusutan pabrik | 47.567.350,94 | 0% | 0,00 | 47.567.350,94 | 47.567.350,94 | 0,00 | 19.210.340,86 | 10.898.177,37 | 11.831.960,95 | 5.626.871,76 |
| listrik pabrik | 16.160.400,00 | 60% | 9.696.240,00 | 6.464.160,00 | 6.464.160,00 | 0,00 | 6.526.467,97 | 3.702.516,58 | 4.019.757,63 | 1.911.657,82 |
| air dan utilitas | 7.070.175,00 | 50% | 3.535.087,50 | 3.535.087,50 | 3.535.087,50 | 0,00 | 2.855.329,74 | 1.619.851,00 | 1.758.643,96 | 836.350,30 |
| pemeliharaan mesin | 10.100.250,00 | 40% | 4.040.100,00 | 6.060.150,00 | 6.060.150,00 | 0,00 | 4.079.042,48 | 2.314.072,86 | 2.512.348,52 | 1.194.786,14 |
| pemeliharaan bangunan | 4.040.100,00 | 0% | 0,00 | 4.040.100,00 | 4.040.100,00 | 0,00 | 1.346.700,00 | 865.735,71 | 1.154.314,29 | 673.350,00 |
| rumah tangga pabrik | 3.030.075,00 | 0% | 0,00 | 3.030.075,00 | 3.030.075,00 | 0,00 | 1.089.117,10 | 585.326,67 | 775.434,81 | 580.196,43 |
| mutu dan sanitasi | 7.070.175,00 | 30% | 2.121.052,50 | 4.949.122,50 | 4.949.122,50 | 0,00 | 1.840.177,23 | 1.518.381,41 | 2.605.740,23 | 1.105.876,13 |
| asuransi pabrik | 2.525.062,50 | 0% | 0,00 | 2.525.062,50 | 2.525.062,50 | 0,00 | 1.019.760,62 | 578.518,22 | 628.087,13 | 298.696,53 |
| **Jumlah** | 196.293.044,44 |  | 28.478.211,20 | 167.814.833,24 | 167.814.833,24 | **0,00** | **73.453.826,11** | **41.154.379,51** | **50.552.413,42** | **31.132.425,40** |

Penyusutan pabrik = aset PABRIK 29.687.500,00 + hak guna 17.879.850,94.
Bagian mengikuti kegiatan (K-29a): listrik pabrik = 16.000 × 1.242,9336 × 1,010025 = 20.086.304,31; air dan utilitas = 3.500 × 1.242,9336 × 1,010025 = 4.393.879,07; pemeliharaan mesin = 9.000 × 1.242,9336 × 1,010025 = 11.298.546,17; jumlah 35.778.729,54, dibagi menurut jam mesin: produk pati 14.449.440,14; produk minyak kasar 8.197.280,97; produk jagung olahan 8.899.644,87; produk kacang olahan 4.232.363,56.
Overhead pabrik tunai pool 4–10 (dasar + kegiatan) = **85.774.967,04**.

### 4.9 Biaya produksi, WIP, barang jadi (K-33..K-37)
- **produk pati**: bahan 585.421.272,81 (segar 573.266.881,91, kemasan 12.154.390,90); upah langsung = 172.949.026,22 × 626,9546 ÷ 1.744,2749 = 62.164.052,53; energi 43.744.560,93; overhead 73.453.826,11 + 14.449.440,14 = 87.903.266,25; kredit ikutan (41.952.809,80); **biaya produksi 737.280.342,71**. WIP akhir = × 1 ÷ 28 = **26.331.440,81**; selesai = 737.280.342,71 + 19.829.134,94 − 26.331.440,81 = 730.778.036,84; biaya per kg = (184.489.708,89 + 730.778.036,84) ÷ (11.935,4839 + 45.826,5438) = 15.845,491978; beban pokok = 37.000 × = **586.283.203,17**; susut opname = 47,7419 × = **756.494,46**; barang jadi akhir **328.228.048,11**.
- **produk minyak kasar**: bahan 234.701.871,21 (segar 222.227.773,94, kemasan 12.474.097,26); upah langsung = 172.949.026,22 × 336,9457 ÷ 1.744,2749 = 33.408.967,45; energi 10.873.924,21; overhead 41.154.379,51 + 8.197.280,97 = 49.351.660,48; kredit ikutan (107.083.913,65); **biaya produksi 221.252.509,70**. WIP akhir = × 2 ÷ 28 = **15.803.750,69**; selesai = 221.252.509,70 + 11.453.626,73 − 15.803.750,69 = 216.902.385,74; biaya per kg = (66.822.896,70 + 216.902.385,74) ÷ (10.064,5161 + 37.812,7558) = 5.926,095436; beban pokok = 26.000 × = **154.078.481,34**; susut opname = 20,1290 × = **119.286,57**; barang jadi akhir **129.527.514,54**.
- **produk jagung olahan**: bahan 358.879.841,94 (segar 341.583.696,33, kemasan 17.296.145,61); upah langsung = 172.949.026,22 × 446,3822 ÷ 1.744,2749 = 44.259.859,73; energi 20.182.289,51; overhead 50.552.413,42 + 8.899.644,87 = 59.452.058,29; kredit ikutan (27.927.380,32); **biaya produksi 454.846.669,16**. WIP akhir = × 1 ÷ 28 = **16.244.523,90**; selesai = 454.846.669,16 + 13.742.575,67 − 16.244.523,90 = 452.344.720,93; biaya per kg = (97.799.085,18 + 452.344.720,93) ÷ (14.193,5484 + 64.891,6129) = 6.956,346768; beban pokok = 55.000 × = **382.599.072,22**; susut opname = 85,1613 × = **592.411,47**; barang jadi akhir **166.952.322,42**.
- **produk kacang olahan**: bahan 139.713.410,04 (segar 132.409.086,00, kemasan 7.304.324,04); upah langsung = 172.949.026,22 × 333,9924 ÷ 1.744,2749 = 33.116.146,51; energi 7.254.429,07; overhead 31.132.425,40 + 4.232.363,56 = 35.364.788,97; kredit ikutan (15.146.889,62); **biaya produksi 200.301.884,97**. WIP akhir = × 1 ÷ 28 = **7.153.638,75**; selesai = 200.301.884,97 + 4.587.509,60 − 7.153.638,75 = 197.735.755,82; biaya per kg = (69.589.228,51 + 197.735.755,82) ÷ (9.032,2581 + 27.540,0000) = 7.309,501750; beban pokok = 20.000 × = **146.190.035,00**; susut opname = 72,2581 × = **528.170,45**; barang jadi akhir **120.606.778,88**.
- Beban pokok penjualan = produk 1.269.150.791,74 + menganggur 0,00 + susut opname 1.996.362,94 + produk ikutan 169.506.915,82 = **1.440.654.070,49**.

### 4.10 Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| produk pati | pabrik pengguna | 27.000 × 18.500 = 499.500.000 | 9.990.000,00 | 2.497.500,00 | 0,00 | **487.012.500,00** |
| produk pati | distributor | 10.000 × 19.000 = 190.000.000 | 9.500.000,00 | 0,00 | 1.805.000,00 | **178.695.000,00** |
| produk minyak kasar | pabrik pengguna | 17.000 × 12.500 = 212.500.000 | 4.250.000,00 | 1.062.500,00 | 0,00 | **207.187.500,00** |
| produk minyak kasar | ekspor | 9.000 × 13.200 = 118.800.000 | 1.188.000,00 | 1.188.000,00 | 0,00 | **116.424.000,00** |
| produk jagung olahan | pabrik pengguna | 33.000 × 9.200 = 303.600.000 | 6.072.000,00 | 1.518.000,00 | 0,00 | **296.010.000,00** |
| produk jagung olahan | distributor | 22.000 × 9.500 = 209.000.000 | 10.450.000,00 | 0,00 | 1.985.500,00 | **196.564.500,00** |
| produk kacang olahan | distributor | 12.000 × 13.000 = 156.000.000 | 7.800.000,00 | 0,00 | 1.482.000,00 | **146.718.000,00** |
| produk kacang olahan | ekspor | 8.000 × 14.000 = 112.000.000 | 1.120.000,00 | 1.120.000,00 | 0,00 | **109.760.000,00** |

Neto per kanal: pabrik pengguna 990.210.000,00; distributor 521.977.500,00; ekspor 226.184.000,00. Produk ikutan 189.253.137,55. **Pendapatan bersih = 1.927.624.637,55**.

### 4.11 Beban penjualan dan umum (K-40..K-45, K-90)
- Pengiriman = 77.000 × 350 + 44.000 × 450 + 17.000 × 600 = 56.950.000,00. Komisi = 521.977.500,00 × 0,015 + 226.184.000,00 × 0,02 = 12.353.342,50. Promosi 12.120.300,00. Listing 6.000.000.
- Piutang: pabrik pengguna = 990.210.000,00 × (1 + 1 × 0,11) × 45 ÷ 28 = 1.766.463.910,71, cadangan 17.664.639,11; distributor = 521.977.500,00 × (1 + 1 × 0,11) × 30 ÷ 28 = 620.780.383,93, cadangan 12.415.607,68; ekspor = 226.184.000,00 × (1 + 0 × 0,11) × 60 ÷ 28 = 484.680.000,00, cadangan 2.423.400,00. Beban kerugian piutang = 32.503.646,79 − 41.694.252,24 = -9.190.605,46.
- SDM JUAL 47.970.720,00; penyusutan JUAL 4.166.666,67; olah dan jual ikutan 19.728.927,47. **Beban penjualan = 150.099.351,18**.
- Beban umum = tunai 25.250.625,00 + SDM UMUM 79.891.200,00 + penyusutan UMUM 1.666.666,67 + imbalan 6.000.000 + amortisasi 3.000.000,00 = **115.808.491,67**.

### 4.12 Lain-lain, keuangan, pajak (K-63, K-70, K-83..K-87)
- Lain-lain = laba pelepasan 0,00 + input 2.000.000 = **2.000.000,00**. Laba usaha **223.062.724,21**; penyusutan total 53.400.684,28; EBITDA **276.463.408,48**.
- Bunga kredit investasi = 1.770.000.000 × 0,12 ÷ 12 = 17.700.000,00; bunga rekening koran = 0,00 × 0,15 ÷ 12 = 0,00; bunga sewa 0,00; pendapatan bunga 500.000; **beban keuangan bersih 17.200.000,00**.
- Laba sebelum pajak **205.862.724,21**; PKP kumulatif 557.655.686,35; PPh tahun berjalan = × 0,22 = **122.684.251,00**; beban pajak kini **46.169.799,33**; laba bersih **159.692.924,88**.
- Utang PPh = 51.514.451,67 + 46.169.799,33 − 25.000.000 = **72.684.251,00** (bertanda, di liabilitas modal kerja).

### 4.13 PPN (K-80..K-82)
- Keluaran = (990.210.000,00 × 1 + 521.977.500,00 × 1 + 226.184.000,00 × 0 + ikutan 189.253.137,55) × 0,11 = **187.158.470,13**.
- Dasar non-bahan = umum 25.250.625,00 + overhead tunai 85.774.967,04 + energi 82.055.203,72 + kirim 56.950.000,00 + promosi 12.120.300,00 + listing 6.000.000 + olah ikutan 19.728.927,47 = **287.880.023,24**.
- Masukan = (bahan 1.376.229.056,59 + 287.880.023,24 + capex 200.000.000) × 0,11 × 0,9 = **184.546.798,90**. Setoran = 93.739.472,25. Saldo = 93.739.472,25 + 187.158.470,13 − 184.546.798,90 − 93.739.472,25 = **2.611.671,23**.

### 4.14 Modal kerja (K-90..K-96)
- Utang bahan = 1.376.229.056,59 × 1,099 × 20 ÷ 28 = 1.080.339.809,42; utang lain = 287.880.023,24 × 1,099 × 20 ÷ 28 = 225.985.818,24; akrual = (25.250.625,00 + 85.774.967,04 + 82.055.203,72) × 5 ÷ 28 = 34.478.713,53; imbalan = 246.000.000 + 6.000.000 − 8.000.000 = 244.000.000.
- Persediaan = bahan 212.067.674,10 + WIP 65.533.354,15 + jadi 745.314.663,94 + ikutan 79.234.561,84.
- **Aset modal kerja = 3.971.570.901,90** (piutang 2.871.924.294,64 − cadangan 32.503.646,79 + persediaan + dibayar di muka 30.000.000,00).
- **Liabilitas modal kerja = 2.004.195.569,52** (utang bahan, utang lain, akrual, THR 229.480.000,00, gaji 57.957.694,68, BPJS 10.177.611,43, bonus 46.480.000,00, imbalan, PPh 72.684.251,00, PPN 2.611.671,23).

### 4.15 Arus kas (K-103, K-71)
- Operasi = 159.692.924,88 + 53.400.684,28 − 0,00 − (3.971.570.901,90 − 4.483.131.676,30) + (2.004.195.569,52 − 1.624.671.417,94) = **1.104.178.535,14**.
- Investasi = 0 − 200.000.000 = **-200.000.000,00**. Pendanaan sebelum revolver = − angsuran 30.000.000 − pokok sewa 20.000.000,00 − dividen 0 = **-50.000.000,00**.
- Kas sebelum revolver = 720.471.585,44 + 1.104.178.535,14 + -200.000.000,00 + -50.000.000,00 = 1.574.650.120,58; kas minimum 350.000.000; lunasi 0,00 (saldo revolver bulan lalu 0,00). Pendanaan **-50.000.000,00**; arus kas bersih **854.178.535,14**; kas akhir **1.574.650.120,58**.
- Pemeriksaan metode langsung: 720.471.585,44 + masuk 3.057.685.477,55 − keluar 2.203.506.942,41 = 1.574.650.120,58 (selisih 0,00).

### 4.16 Neraca (K-102)
- Aset = kas 1.574.650.120,58 + MK 3.971.570.901,90 + aset tetap neto (4.040.000.000 − 1.396.354.166,67) + AdP 0 + hak guna 411.236.571,66 = **8.601.103.427,48**.
- Liabilitas = MK 2.004.195.569,52 + kredit investasi 1.740.000.000 + rekening koran 0,00 + sewa 409.116.422,60 = **4.153.311.992,13**.
- Ekuitas = modal 2.000.000.000 + saldo laba (2.288.098.510,47 + 159.692.924,88 − 0 = 2.447.791.435,35) = **4.447.791.435,35**. Selisih = 0,00.

## 5. Hitungan tangan Maret 2027 (2027-03, 31 hari, 26 hari kerja)

### 5.1 Rencana barang jadi (K-23) dan alur massa (K-21)
- **produk pati**: jual 58.000; target stok = jual bulan itu sendiri (K-03) 58.000 × 10 ÷ 31 = 18.709,6774; dihapus = 20.714,2857 × 0,004 = 82,8571; produksi = 58.000 + 18.709,6774 + 82,8571 − 20.714,2857 = **56.078,2488**; stok akhir 18.709,6774; input produksi = **256.466,2749**.
- **produk minyak kasar**: jual 51.000; target stok = jual bulan itu sendiri (K-03) 51.000 × 12 ÷ 31 = 19.741,9355; dihapus = 21.857,1429 × 0,002 = 43,7143; produksi = 51.000 + 19.741,9355 + 43,7143 − 21.857,1429 = **48.928,5069**; stok akhir 19.741,9355; input produksi = **105.127,9126**.
- **produk jagung olahan**: jual 84.000; target stok = jual bulan itu sendiri (K-03) 84.000 × 8 ÷ 31 = 21.677,4194; dihapus = 24.000,0000 × 0,006 = 144,0000; produksi = 84.000 + 21.677,4194 + 144,0000 − 24.000,0000 = **81.821,4194**; stok akhir 21.677,4194; input produksi = **154.373,0460**.
- **produk kacang olahan**: jual 33.000; target stok = jual bulan itu sendiri (K-03) 33.000 × 14 ÷ 31 = 14.903,2258; dihapus = 16.500,0000 × 0,008 = 132,0000; produksi = 33.000 + 14.903,2258 + 132,0000 − 16.500,0000 = **31.535,2258**; stok akhir 14.903,2258; input produksi = **54.881,3132**.

| Produk | Tahap | Kg masuk = keluar rantai ÷ rendemen | Keluar bagus | Produk ikutan | Susut |
|---|---|---|---|---|---|
| produk pati | persiapan bahan | 217.996,3336 ÷ 0,85 = **256.466,2749** | 217.996,3336 | 33.340,6157 | 5.129,3255 |
| produk pati | ekstraksi atau pengepresan | 85.018,5701 ÷ 0,39 = **217.996,3336** | 85.018,5701 | 65.398,9001 | 67.578,8634 |
| produk pati | pengeringan | 57.812,6277 ÷ 0,68 = **85.018,5701** | 57.812,6277 | 0,0000 | 27.205,9424 |
| produk pati | sortasi dan kemas | 56.078,2488 ÷ 0,97 = **57.812,6277** | 56.078,2488 | 1.445,3157 | 289,0631 |
| produk minyak kasar | persiapan bahan | 96.717,6796 ÷ 0,92 = **105.127,9126** | 96.717,6796 | 7.358,9539 | 1.051,2791 |
| produk minyak kasar | ekstraksi atau pengepresan | 49.422,7343 ÷ 0,511 = **96.717,6796** | 49.422,7343 | 43.522,9558 | 3.771,9895 |
| produk minyak kasar | pengeringan | 0 (tidak lewat) | 0,0000 | 0,0000 | 0,0000 |
| produk minyak kasar | sortasi dan kemas | 48.928,5069 ÷ 0,99 = **49.422,7343** | 48.928,5069 | 247,1137 | 247,1137 |
| produk jagung olahan | persiapan bahan | 123.498,4368 ÷ 0,8 = **154.373,0460** | 123.498,4368 | 27.787,1483 | 3.087,4609 |
| produk jagung olahan | ekstraksi atau pengepresan | 97.872,5112 ÷ 0,7925 = **123.498,4368** | 97.872,5112 | 18.524,7655 | 7.101,1601 |
| produk jagung olahan | pengeringan | 86.127,8098 ÷ 0,88 = **97.872,5112** | 86.127,8098 | 0,0000 | 11.744,7013 |
| produk jagung olahan | sortasi dan kemas | 81.821,4194 ÷ 0,95 = **86.127,8098** | 81.821,4194 | 3.445,1124 | 861,2781 |
| produk kacang olahan | persiapan bahan | 38.416,9192 ÷ 0,7 = **54.881,3132** | 38.416,9192 | 15.366,7677 | 1.097,6263 |
| produk kacang olahan | ekstraksi atau pengepresan | 36.465,3397 ÷ 0,9492 = **38.416,9192** | 36.465,3397 | 1.536,6768 | 414,9027 |
| produk kacang olahan | pengeringan | 34.277,4194 ÷ 0,94 = **36.465,3397** | 34.277,4194 | 0,0000 | 2.187,9204 |
| produk kacang olahan | sortasi dan kemas | 31.535,2258 ÷ 0,92 = **34.277,4194** | 31.535,2258 | 2.399,4194 | 342,7742 |

### 5.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
| Tahap | Jam per shift | Jam tersedia shift dasar | Jam mesin dibutuhkan | Utilisasi | Kekurangan | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| persiapan bahan | 26 × 8 × 1 × 0,96 = 199,68 | 2 × 199,68 = 399,36 | 256.466,27 × 0,0004 + 105.127,91 × 0,0006 + 154.373,05 × 0,00045 + 54.881,31 × 0,0008 = **279,0362** | 0,698708 | 0,0000 | 0 | 0 |
| ekstraksi atau pengepresan | 26 × 8 × 2 × 0,92 = 382,72 | 2 × 382,72 = 765,44 | 217.996,33 × 0,00155 + 96.717,68 × 0,0028 + 123.498,44 × 0,00112 + 38.416,92 × 0,00084 = **779,2923** | 1,018097 | 13,8523 | min(1; ⌈0,036194⌉) = **1** | 1 × 24.000.000 × 1,05 = 25.200.000,00 |
| pengeringan | 26 × 8 × 1 × 0,94 = 195,52 | 2 × 195,52 = 391,04 | 85.018,57 × 0,0015 + 97.872,51 × 0,0012 + 36.465,34 × 0,0014 = **296,0263** | 0,757023 | 0,0000 | min(1; ⌈0⌉) = **0** | 0 × 15.000.000 × 1,05 = 0,00 |
| sortasi dan kemas | 26 × 8 × 1 × 0,97 = 201,76 | 2 × 201,76 = 403,52 | 57.812,63 × 0,0008 + 49.422,73 × 0,0007 + 86.127,81 × 0,00075 + 34.277,42 × 0,0012 = **186,5748** | 0,462368 | 0,0000 | 0 | 0 |

Utilisasi penentu = **1,018097**; faktor serap = min(1; 1,018097 ÷ 0,85) = **1**.

| Produk | Jam mesin | Jam orang |
|---|---|---|
| produk pati | 614,2588 | 767,2086 |
| produk minyak kasar | 368,4822 | 435,9970 |
| produk jagung olahan | 389,8290 | 562,8404 |
| produk kacang olahan | 168,3596 | 382,4447 |
| Jumlah | 1.540,9296 | 2.148,4907 |

Jam orang per tahap: persiapan bahan 784,4684; ekstraksi atau pengepresan 502,2769; pengeringan 169,3444; sortasi dan kemas 692,4010.

### 5.3 Produk ikutan (K-23a, K-23b, K-15)
- **ampas dan onggok** (ekstraksi atau pengepresan): terbentuk = 217.996,33 × 0,3 + 96.717,68 × 0,03 + 123.498,44 × 0,15 + 38.416,92 × 0,04 = **88.361,8728** kg; NRV = 750 × (1 − 0,15) = 637,50; nilai masuk 56.330.693,89. Target stok = 88.361,8728 × 3 ÷ 31 = 8.551,1490; terjual = 9.467,3435 + 88.361,8728 − 8.551,1490 = **89.278,0673**; rata-rata = (5.633.069,39 + 56.330.693,89) ÷ (9.467,3435 + 88.361,8728) = 633,387097; beban pokok **56.547.575,85**; saldo akhir 8.551,1490 kg, **5.416.187,43**; penjualan = 89.278,0673 × 750 = **66.958.550,48**; olah dan jual = × 0,15 = 10.043.782,57.
- **bungkil** (ekstraksi atau pengepresan): terbentuk = 96.717,68 × 0,42 = **40.621,4254** kg; NRV = 3.400 × (1 − 0,08) = 3.128,00; nilai masuk 127.063.818,70. Target stok = 40.621,4254 × 10 ÷ 31 = 13.103,6856; terjual = 14.507,6519 + 40.621,4254 − 13.103,6856 = **42.025,3917**; rata-rata = (48.040.054,77 + 127.063.818,70) ÷ (14.507,6519 + 40.621,4254) = 3.176,252567; beban pokok **133.483.258,39**; saldo akhir 13.103,6856 kg, **41.620.615,09**; penjualan = 42.025,3917 × 3.400 = **142.886.331,89**; olah dan jual = × 0,08 = 11.430.906,55.
- **kulit dan kotoran** (persiapan bahan): terbentuk = 256.466,27 × 0,13 + 105.127,91 × 0,07 + 154.373,05 × 0,18 + 54.881,31 × 0,28 = **83.853,4856** kg; NRV = 150 × (1 − 0,3) = 105,00; nilai masuk 8.804.615,99. Target stok = 83.853,4856 × 2 ÷ 31 = 5.409,9023; terjual = 5.989,5347 + 83.853,4856 − 5.409,9023 = **84.433,1180**; rata-rata = (628.901,14 + 8.804.615,99) ÷ (5.989,5347 + 83.853,4856) = 105,000000; beban pokok **8.865.477,39**; saldo akhir 5.409,9023 kg, **568.039,74**; penjualan = 84.433,1180 × 150 = **12.664.967,70**; olah dan jual = × 0,3 = 3.799.490,31.
- **grade bawah** (sortasi dan kemas): terbentuk = 57.812,63 × 0,025 + 49.422,73 × 0,005 + 86.127,81 × 0,04 + 34.277,42 × 0,07 = **7.536,9611** kg; NRV = 6.500 × (1 − 0,05) = 6.175,00; nilai masuk 46.540.734,87. Target stok = 7.536,9611 × 15 ÷ 31 = 3.646,9167; terjual = 4.037,6577 + 7.536,9611 − 3.646,9167 = **7.927,7022**; rata-rata = (24.932.536,54 + 46.540.734,87) ÷ (4.037,6577 + 7.536,9611) = 6.175,000000; beban pokok **48.953.560,98**; saldo akhir 3.646,9167 kg, **22.519.710,42**; penjualan = 7.927,7022 × 6.500 = **51.530.064,19**; olah dan jual = × 0,05 = 2.576.503,21.
- Kredit ikutan **produk pati** = 65.398,9001 × 637,50 + 33.340,6157 × 105,00 + 1.445,3157 × 6.175,00 = **54.117.387,86**.
- Kredit ikutan **produk minyak kasar** = 2.901,5304 × 637,50 + 40.621,4254 × 3.128,00 + 7.358,9539 × 105,00 + 247,1137 × 6.175,00 = **131.212.161,40**.
- Kredit ikutan **produk jagung olahan** = 18.524,7655 × 637,50 + 27.787,1483 × 105,00 + 3.445,1124 × 6.175,00 = **36.000.757,62**.
- Kredit ikutan **produk kacang olahan** = 1.536,6768 × 637,50 + 15.366,7677 × 105,00 + 2.399,4194 × 6.175,00 = **17.409.556,56**.

### 5.4 Bahan (K-24..K-27)
- **produk pati**: bahan segar = 256.466,2749 × 1 × 1,01 = 259.030,9376; kemasan = 56.078,2488 × 0,0404 × 1,01 = 2.288,2169.
- **produk minyak kasar**: bahan segar = 105.127,9126 × 1 × 1,01 = 106.179,1917; kemasan = 48.928,5069 × 0,05025 × 1,01 = 2.483,2440.
- **produk jagung olahan**: bahan segar = 154.373,0460 × 1,02 × 1,01 = 159.035,1120; kemasan = 81.821,4194 × 0,0406 × 1,01 = 3.355,1691.
- **produk kacang olahan**: bahan segar = 54.881,3132 × 1,01 × 1,01 = 55.984,4276; kemasan = 31.535,2258 × 0,0404 × 1,01 = 1.286,7634.

| Bahan | Pemakaian | Target stok | Stok awal | Pembelian | Harga | Pembelian Rp | Rata-rata | Pemakaian Rp | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| bahan segar | 580.229,6689 | 580.229,6689 × 3 ÷ 31 = 56.151,2583 | 62.167,4645 | 574.213,4627 | 2.552,0833 | **1.465.440.607,86** | (168.362.633,37 + 1.465.440.607,86) ÷ (62.167,4645 + 574.213,4627) = 2.567,335335 | 1.489.644.131,71 | **144.159.109,52** |
| kemasan | 9.413,3934 | 9.413,3934 × 20 ÷ 31 = 6.073,1570 | 6.723,8524 | 8.762,6980 | 6.500,0000 | **56.957.536,96** | (43.705.040,73 + 56.957.536,96) ÷ (6.723,8524 + 8.762,6980) = 6.500,000000 | 61.187.057,03 | **39.475.520,66** |

### 5.5 Energi proses (K-28), indeks inflasi 1,015075125
- **produk pati**: 256.466,27 × 0,006 × 7.000 × I [air proses, persiapan bahan] = 10.933.966,51 + 217.996,33 × 0,06 × 1.450 × I [listrik, ekstraksi atau pengepresan] = 19.251.591,04 + 85.018,57 × 0,22 × 1.100 × I [bahan bakar pengering, pengeringan] = 20.884.657,04 + 85.018,57 × 0,015 × 1.450 × I [listrik, pengeringan] = 1.877.030,13 + 57.812,63 × 0,01 × 1.450 × I [listrik, sortasi dan kemas] = 850.920,32 = **53.798.165,04**.
- **produk minyak kasar**: 105.127,91 × 0,001 × 7.000 × I [air proses, persiapan bahan] = 746.989,10 + 96.717,68 × 0,09 × 1.450 × I [listrik, ekstraksi atau pengepresan] = 12.811.930,24 + 49.422,73 × 0,008 × 1.450 × I [listrik, sortasi dan kemas] = 581.946,34 = **14.140.865,69**.
- **produk jagung olahan**: 154.373,05 × 0,002 × 7.000 × I [air proses, persiapan bahan] = 2.193.803,35 + 123.498,44 × 0,04 × 1.450 × I [listrik, ekstraksi atau pengepresan] = 7.270.891,09 + 97.872,51 × 0,12 × 1.100 × I [bahan bakar pengering, pengeringan] = 13.113.929,60 + 97.872,51 × 0,012 × 1.450 × I [listrik, pengeringan] = 1.728.654,36 + 86.127,81 × 0,01 × 1.450 × I [listrik, sortasi dan kemas] = 1.267.679,86 = **25.574.958,26**.
- **produk kacang olahan**: 54.881,31 × 0,003 × 7.000 × I [air proses, persiapan bahan] = 1.169.881,77 + 38.416,92 × 0,03 × 1.450 × I [listrik, ekstraksi atau pengepresan] = 1.696.328,57 + 36.465,34 × 0,1 × 1.100 × I [bahan bakar pengering, pengeringan] = 4.071.656,52 + 36.465,34 × 0,015 × 1.450 × I [listrik, pengeringan] = 805.077,54 + 34.277,42 × 0,012 × 1.450 × I [listrik, sortasi dan kemas] = 605.418,31 = **8.348.362,72**.

### 5.6 SDM (K-51..K-58), indeks upah 1,05
Upah harian = jam orang tahap JAM (784,4684 + 169,3444) × 21.000 × 1,05 = 21.031.572,33; borongan = kg keluar sortasi 218.363,4009 × 90 × 1,05 = 20.635.341,39; shift tambahan 25.200.000,00; **upah harian dan borongan = 66.866.913,72**.

| Kelompok | Dasar upah | Gaji bulanan | Upah harian/borongan/shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | THR dibayar | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.620.000 | 22 × 4.620.000 × 1,1 = 111.804.000,00 | 66.866.913,72 | 8.470.000,00 | 8.470.000,00 | 10.407.936,00 | **206.018.849,72** | 28.817.889,31 | 3.357.398,71 | 0,00 | 91.410.000,00 | 25.410.000,00 |
| TIDAK_LANGSUNG | 4.305.000 | 8 × 4.305.000 × 1,05 = 36.162.000,00 | 0,00 | 2.870.000,00 | 2.870.000,00 | 3.526.656,00 | **45.428.656,00** | 5.832.580,65 | 1.137.630,97 | 0,00 | 28.610.000,00 | 8.610.000,00 |
| STAF_PABRIK | 8.400.000 | 5 × 8.400.000 × 1 = 42.000.000,00 | 0,00 | 3.500.000,00 | 3.500.000,00 | 4.300.800,00 | **53.300.800,00** | 6.774.193,55 | 1.387.354,84 | 0,00 | 38.500.000,00 | 10.500.000,00 |
| JUAL | 6.300.000 | 6 × 6.300.000 × 1 = 37.800.000,00 | 0,00 | 3.150.000,00 | 3.150.000,00 | 3.870.720,00 | **47.970.720,00** | 6.096.774,19 | 1.248.619,35 | 0,00 | 36.450.000,00 | 9.450.000,00 |
| UMUM | 10.500.000 | 6 × 10.500.000 × 1 = 63.000.000,00 | 0,00 | 5.250.000,00 | 5.250.000,00 | 6.391.200,00 | **79.891.200,00** | 10.161.290,32 | 2.061.677,42 | 0,00 | 57.750.000,00 | 15.750.000,00 |

### 5.7 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Capex | Pindah AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|---|---|
| lini ekstraksi dan pengepresan | 3.000.000.000 | 0 | 0 | 25.000.000,00 | 3.000.000.000 | 1.175.000.000,00 | 0 | 0,00 |
| pengering bahan bakar baru | 500.000.000 | 0 | 0 | 4.687.500,00 | 500.000.000 | 9.375.000,00 | 0 | 0,00 |
| kendaraan distribusi | 480.000.000 | 0 | 0 | 0,00 | 0 | 0,00 | 0 | -11.666.666,67 |
| peralatan kantor | 60.000.000 | 0 | 0 | 1.666.666,67 | 60.000.000 | 35.000.000,00 | 0 | 0,00 |

Sewa: liabilitas awal 409.116.422,60; tambah 0,00; bunga 4.091.164,23; bayar 20.000.000; liabilitas akhir **393.207.586,83**; penyusutan hak guna 17.879.850,94; hak guna akhir **393.356.720,72**; pokok 15.908.835,77.
Biaya dibayar di muka: 30.000.000,00 + 0 − amortisasi (1.000.000,00 saldo pembuka + 2.000.000,00 pembayaran) = **27.000.000,00**.

### 5.8 Pool overhead (K-29..K-32)
| Pool (bagian dasar) | Nilai | Porsi variabel | Variabel | Tetap | Terserap | Menganggur | Alokasi produk pati | Alokasi produk minyak kasar | Alokasi produk jagung olahan | Alokasi produk kacang olahan |
|---|---|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 45.428.656,00 | 20% | 9.085.731,20 | 36.342.924,80 | 36.342.924,80 | 0,00 | 16.222.204,71 | 9.218.917,03 | 11.900.951,71 | 8.086.582,54 |
| staf pabrik | 53.300.800,00 | 0% | 0,00 | 53.300.800,00 | 53.300.800,00 | 0,00 | 19.033.283,51 | 10.816.425,06 | 13.963.218,43 | 9.487.873,00 |
| penyusutan pabrik | 47.567.350,94 | 0% | 0,00 | 47.567.350,94 | 47.567.350,94 | 0,00 | 18.961.712,15 | 11.374.770,55 | 12.033.731,22 | 5.197.137,01 |
| listrik pabrik | 16.241.202,00 | 60% | 9.744.721,20 | 6.496.480,80 | 6.496.480,80 | 0,00 | 6.474.209,54 | 3.883.755,19 | 4.108.748,03 | 1.774.489,23 |
| air dan utilitas | 7.105.525,88 | 50% | 3.552.762,94 | 3.552.762,94 | 3.552.762,94 | 0,00 | 2.832.466,67 | 1.699.142,90 | 1.797.577,26 | 776.339,04 |
| pemeliharaan mesin | 10.150.751,25 | 40% | 4.060.300,50 | 6.090.450,75 | 6.090.450,75 | 0,00 | 4.046.380,96 | 2.427.347,00 | 2.567.967,52 | 1.109.055,77 |
| pemeliharaan bangunan | 4.060.300,50 | 0% | 0,00 | 4.060.300,50 | 4.060.300,50 | 0,00 | 1.353.433,50 | 870.064,39 | 1.160.085,86 | 676.716,75 |
| rumah tangga pabrik | 3.045.225,38 | 0% | 0,00 | 3.045.225,38 | 3.045.225,38 | 0,00 | 1.087.425,29 | 617.972,94 | 797.758,14 | 542.069,01 |
| mutu dan sanitasi | 7.105.525,88 | 30% | 2.131.657,76 | 4.973.868,11 | 4.973.868,11 | 0,00 | 1.824.781,29 | 1.592.129,31 | 2.662.461,79 | 1.026.153,48 |
| asuransi pabrik | 2.537.687,81 | 0% | 0,00 | 2.537.687,81 | 2.537.687,81 | 0,00 | 1.011.595,24 | 606.836,75 | 641.991,88 | 277.263,94 |
| **Jumlah** | 196.543.025,63 |  | 28.575.173,60 | 167.967.852,03 | 167.967.852,03 | **0,00** | **72.847.492,88** | **43.107.361,13** | **51.634.491,85** | **28.953.679,77** |

Penyusutan pabrik = aset PABRIK 29.687.500,00 + hak guna 17.879.850,94.
Bagian mengikuti kegiatan (K-29a): listrik pabrik = 16.000 × 1.540,9296 × 1,015075125 = 25.026.548,59; air dan utilitas = 3.500 × 1.540,9296 × 1,015075125 = 5.474.557,50; pemeliharaan mesin = 9.000 × 1.540,9296 × 1,015075125 = 14.077.433,58; jumlah 44.578.539,68, dibagi menurut jam mesin: produk pati 17.770.286,15; produk minyak kasar 10.660.056,75; produk jagung olahan 11.277.612,78; produk kacang olahan 4.870.584,00.
Overhead pabrik tunai pool 4–10 (dasar + kegiatan) = **94.824.758,37**.

### 5.9 Biaya produksi, WIP, barang jadi (K-33..K-37)
- **produk pati**: bahan 679.892.688,73 (segar 665.019.279,10, kemasan 14.873.409,63); upah langsung = 206.018.849,72 × 767,2086 ÷ 2.148,4907 = 73.567.660,79; energi 53.798.165,04; overhead 72.847.492,88 + 17.770.286,15 = 90.617.779,03; kredit ikutan (54.117.387,86); **biaya produksi 843.758.905,73**. WIP akhir = × 1 ÷ 31 = **27.218.029,22**; selesai = 843.758.905,73 + 26.331.440,81 − 27.218.029,22 = 842.872.317,33; biaya per kg = (328.228.048,11 + 842.872.317,33) ÷ (20.714,2857 + 56.078,2488) = 15.250,185088; beban pokok = 58.000 × = **884.510.735,09**; susut opname = 82,8571 × = **1.263.586,76**; barang jadi akhir **285.326.043,58**.
- **produk minyak kasar**: bahan 288.738.677,03 (segar 272.597.590,72, kemasan 16.141.086,31); upah langsung = 206.018.849,72 × 435,9970 ÷ 2.148,4907 = 41.807.767,39; energi 14.140.865,69; overhead 43.107.361,13 + 10.660.056,75 = 53.767.417,88; kredit ikutan (131.212.161,40); **biaya produksi 267.242.566,59**. WIP akhir = × 2 ÷ 31 = **17.241.455,91**; selesai = 267.242.566,59 + 15.803.750,69 − 17.241.455,91 = 265.804.861,37; biaya per kg = (129.527.514,54 + 265.804.861,37) ÷ (21.857,1429 + 48.928,5069) = 5.584,922611; beban pokok = 51.000 × = **284.831.053,14**; susut opname = 43,7143 × = **244.140,90**; barang jadi akhir **110.257.181,86**.
- **produk jagung olahan**: bahan 430.105.062,00 (segar 408.296.462,70, kemasan 21.808.599,29); upah langsung = 206.018.849,72 × 562,8404 ÷ 2.148,4907 = 53.970.788,42; energi 25.574.958,26; overhead 51.634.491,85 + 11.277.612,78 = 62.912.104,63; kredit ikutan (36.000.757,62); **biaya produksi 536.562.155,68**. WIP akhir = × 1 ÷ 31 = **17.308.456,63**; selesai = 536.562.155,68 + 16.244.523,90 − 17.308.456,63 = 535.498.222,95; biaya per kg = (166.952.322,42 + 535.498.222,95) ÷ (24.000,0000 + 81.821,4194) = 6.638,075256; beban pokok = 84.000 × = **557.598.321,50**; susut opname = 144,0000 × = **955.882,84**; barang jadi akhir **143.896.341,03**.
- **produk kacang olahan**: bahan 152.094.760,99 (segar 143.730.799,19, kemasan 8.363.961,80); upah langsung = 206.018.849,72 × 382,4447 ÷ 2.148,4907 = 36.672.633,10; energi 8.348.362,72; overhead 28.953.679,77 + 4.870.584,00 = 33.824.263,77; kredit ikutan (17.409.556,56); **biaya produksi 213.530.464,01**. WIP akhir = × 1 ÷ 31 = **6.888.079,48**; selesai = 213.530.464,01 + 7.153.638,75 − 6.888.079,48 = 213.796.023,28; biaya per kg = (120.606.778,88 + 213.796.023,28) ÷ (16.500,0000 + 31.535,2258) = 6.961,616117; beban pokok = 33.000 × = **229.733.331,86**; susut opname = 132,0000 × = **918.933,33**; barang jadi akhir **103.750.536,97**.
- Beban pokok penjualan = produk 1.956.673.441,60 + menganggur 0,00 + susut opname 3.382.543,83 + produk ikutan 247.849.872,61 = **2.207.905.858,04**.

### 5.10 Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| produk pati | pabrik pengguna | 42.000 × 18.500 = 777.000.000 | 15.540.000,00 | 3.885.000,00 | 0,00 | **757.575.000,00** |
| produk pati | distributor | 16.000 × 19.000 = 304.000.000 | 15.200.000,00 | 0,00 | 2.888.000,00 | **285.912.000,00** |
| produk minyak kasar | pabrik pengguna | 27.000 × 12.500 = 337.500.000 | 6.750.000,00 | 1.687.500,00 | 0,00 | **329.062.500,00** |
| produk minyak kasar | ekspor | 24.000 × 13.200 = 316.800.000 | 3.168.000,00 | 3.168.000,00 | 0,00 | **310.464.000,00** |
| produk jagung olahan | pabrik pengguna | 50.000 × 9.200 = 460.000.000 | 9.200.000,00 | 2.300.000,00 | 0,00 | **448.500.000,00** |
| produk jagung olahan | distributor | 34.000 × 9.500 = 323.000.000 | 16.150.000,00 | 0,00 | 3.068.500,00 | **303.781.500,00** |
| produk kacang olahan | distributor | 18.000 × 13.000 = 234.000.000 | 11.700.000,00 | 0,00 | 2.223.000,00 | **220.077.000,00** |
| produk kacang olahan | ekspor | 15.000 × 14.000 = 210.000.000 | 2.100.000,00 | 2.100.000,00 | 0,00 | **205.800.000,00** |

Neto per kanal: pabrik pengguna 1.535.137.500,00; distributor 809.770.500,00; ekspor 516.264.000,00. Produk ikutan 274.039.914,25. **Pendapatan bersih = 3.135.211.914,25**.

### 5.11 Beban penjualan dan umum (K-40..K-45, K-90)
- Pengiriman = 119.000 × 350 + 68.000 × 450 + 39.000 × 600 = 95.650.000,00. Komisi = 809.770.500,00 × 0,015 + 516.264.000,00 × 0,02 = 22.471.837,50. Promosi 12.180.901,50. Listing 6.000.000.
- Piutang: pabrik pengguna = 1.535.137.500,00 × (1 + 1 × 0,11) × 45 ÷ 31 = 2.473.552.197,58, cadangan 24.735.521,98; distributor = 809.770.500,00 × (1 + 1 × 0,11) × 30 ÷ 31 = 869.850.246,77, cadangan 17.397.004,94; ekspor = 516.264.000,00 × (1 + 0 × 0,11) × 60 ÷ 31 = 999.220.645,16, cadangan 4.996.103,23. Beban kerugian piutang = 47.128.630,14 − 32.503.646,79 = 14.624.983,35.
- SDM JUAL 47.970.720,00; penyusutan JUAL 0,00; olah dan jual ikutan 27.850.682,64. **Beban penjualan = 226.749.124,99**.
- Beban umum = tunai 25.376.878,12 + SDM UMUM 79.891.200,00 + penyusutan UMUM 1.666.666,67 + imbalan 6.000.000 + amortisasi 3.000.000,00 = **115.934.744,79**.

### 5.12 Lain-lain, keuangan, pajak (K-63, K-70, K-83..K-87)
- Lain-lain = laba pelepasan -11.666.666,67 + input 0 = **-11.666.666,67**. Laba usaha **572.955.519,76**; penyusutan total 49.234.017,61; EBITDA **622.189.537,37**.
- Bunga kredit investasi = 1.740.000.000 × 0,12 ÷ 12 = 17.400.000,00; bunga rekening koran = 0,00 × 0,15 ÷ 12 = 0,00; bunga sewa 4.091.164,23; pendapatan bunga 500.000; **beban keuangan bersih 20.991.164,23**.
- Laba sebelum pajak **551.964.355,54**; PKP kumulatif 1.113.620.041,88; PPh tahun berjalan = × 0,22 = **244.996.409,21**; beban pajak kini **122.312.158,22**; laba bersih **429.652.197,32**.
- Utang PPh = 72.684.251,00 + 122.312.158,22 − 25.000.000 = **169.996.409,21** (bertanda, di liabilitas modal kerja).

### 5.13 PPN (K-80..K-82)
- Keluaran = (1.535.137.500,00 × 1 + 809.770.500,00 × 1 + 516.264.000,00 × 0 + ikutan 274.039.914,25) × 0,11 = **288.084.270,57**.
- Dasar non-bahan = umum 25.376.878,12 + overhead tunai 94.824.758,37 + energi 101.862.351,70 + kirim 95.650.000,00 + promosi 12.180.901,50 + listing 6.000.000 + olah ikutan 27.850.682,64 = **363.745.572,33**.
- Masukan = (bahan 1.522.398.144,82 + 363.745.572,33 + capex 0) × 0,11 × 0,9 = **186.728.228,00**. Setoran = 2.611.671,23. Saldo = 2.611.671,23 + 288.084.270,57 − 186.728.228,00 − 2.611.671,23 = **101.356.042,57**.

### 5.14 Modal kerja (K-90..K-96)
- Utang bahan = 1.522.398.144,82 × 1,099 × 20 ÷ 31 = 1.079.429.394,30; utang lain = 363.745.572,33 × 1,099 × 20 ÷ 31 = 257.907.344,51; akrual = (25.376.878,12 + 94.824.758,37 + 101.862.351,70) × 5 ÷ 31 = 35.816.772,29; imbalan = 244.000.000 + 6.000.000 − 0 = 250.000.000.
- Persediaan = bahan 183.634.630,18 + WIP 68.656.021,25 + jadi 643.230.103,44 + ikutan 70.124.552,67.
- **Aset modal kerja = 5.288.139.766,92** (piutang 4.342.623.089,52 − cadangan 47.128.630,14 + persediaan + dibayar di muka 27.000.000,00).
- **Liabilitas modal kerja = 2.031.101.372,19** (utang bahan, utang lain, akrual, THR 0,00, gaji 57.682.728,02, BPJS 9.192.681,29, bonus 69.720.000,00, imbalan, PPh 169.996.409,21, PPN 101.356.042,57).

### 5.15 Arus kas (K-103, K-71)
- Operasi = 429.652.197,32 + 49.234.017,61 − -11.666.666,67 − (5.288.139.766,92 − 3.971.570.901,90) + (2.031.101.372,19 − 2.004.195.569,52) = **-799.110.180,77**.
- Investasi = 260.000.000 − 0 = **260.000.000,00**. Pendanaan sebelum revolver = − angsuran 30.000.000 − pokok sewa 15.908.835,77 − dividen 150.000.000 = **-195.908.835,77**.
- Kas sebelum revolver = 1.574.650.120,58 + -799.110.180,77 + 260.000.000,00 + -195.908.835,77 = 839.631.104,04; kas minimum 350.000.000; lunasi 0,00 (saldo revolver bulan lalu 0,00). Pendanaan **-195.908.835,77**; arus kas bersih **-735.019.016,54**; kas akhir **839.631.104,04**.
- Pemeriksaan metode langsung: 1.574.650.120,58 + masuk 2.213.097.389,95 − keluar 2.948.116.406,49 = 839.631.104,04 (selisih 0,00).

### 5.16 Neraca (K-102)
- Aset = kas 839.631.104,04 + MK 5.288.139.766,92 + aset tetap neto (3.560.000.000 − 1.219.375.000,00) + AdP 0 + hak guna 393.356.720,72 = **8.861.752.591,69**.
- Liabilitas = MK 2.031.101.372,19 + kredit investasi 1.710.000.000 + rekening koran 0,00 + sewa 393.207.586,83 = **4.134.308.959,02**.
- Ekuitas = modal 2.000.000.000 + saldo laba (2.447.791.435,35 + 429.652.197,32 − 150.000.000 = 2.727.443.632,67) = **4.727.443.632,67**. Selisih = 0,00.

## 6. Ringkasan pos laporan (dibulatkan, sama dengan `kunci.csv`)
| Pos | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| L1.13.PPH_YTD | 76.514.452 | 122.684.251 | 244.996.409 |
| L1.13.PPH | 76.514.452 | 46.169.799 | 122.312.158 |
| L1.13.PAJAK_TANGGUHAN | 0 | 0 | 0 |
| L1.13.UTANG_PPH | 51.514.452 | 72.684.251 | 169.996.409 |
| L1.13.PPH_FINAL | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | 251.259.656 | 187.158.470 | 288.084.271 |
| L1.13.DASAR_BELI_LAIN | 294.076.727 | 287.880.023 | 363.745.572 |
| L1.13.PPN_MASUKAN | 157.520.184 | 184.546.799 | 186.728.228 |
| L1.13.SETOR_PPN | 40.000.000 | 93.739.472 | 2.611.671 |
| L1.13.SALDO_PPN | 93.739.472 | 2.611.671 | 101.356.043 |
| L1.13.OCI_UKUR_ULANG | 0 | 0 | 0 |
| L1.13.OCI_LINDUNG | 0 | 0 | 0 |
| L1.13.OCI | 0 | 0 | 0 |
| L1.13.AKUM_OCI | 0 | 0 | 0 |
| L1.13.MODAL | 2.000.000.000 | 2.000.000.000 | 2.000.000.000 |
| L1.13.SALDO_LABA | 2.288.098.510 | 2.447.791.435 | 2.727.443.633 |
| L1.15.PENDAPATAN | 2.707.538.693 | 1.927.624.638 | 3.135.211.914 |
| L1.15.HPP | 2.026.982.595 | 1.440.654.070 | 2.207.905.858 |
| L1.15.LABA_KOTOR | 680.556.098 | 486.970.567 | 927.306.056 |
| L1.15.BEBAN_JUAL | 201.705.270 | 150.099.351 | 226.749.125 |
| L1.15.BEBAN_UMUM | 115.682.867 | 115.808.492 | 115.934.745 |
| L1.15.LAIN | 0 | 2.000.000 | -11.666.667 |
| L1.15.EBIT | 363.167.962 | 223.062.724 | 572.955.520 |
| L1.15.PENY_TOTAL | 30.833.333 | 53.400.684 | 49.234.018 |
| L1.15.EBITDA | 394.001.295 | 276.463.408 | 622.189.537 |
| L1.15.KEUANGAN | 19.375.000 | 17.200.000 | 20.991.164 |
| L1.15.LSP | 343.792.962 | 205.862.724 | 551.964.356 |
| L1.15.LABA_BERSIH | 267.278.510 | 159.692.925 | 429.652.197 |
| L1.15.LABA_KOMPREHENSIF | 267.278.510 | 159.692.925 | 429.652.197 |
| L1.15.KAS | 720.471.585 | 1.574.650.121 | 839.631.104 |
| L1.15.MK_ASET | 4.483.131.676 | 3.971.570.902 | 5.288.139.767 |
| L1.15.MK_LIAB | 1.624.671.418 | 2.004.195.570 | 2.031.101.372 |
| L1.15.TOTAL_ASET | 7.682.769.928 | 8.601.103.427 | 8.861.752.592 |
| L1.15.TOTAL_LIAB | 3.394.671.418 | 4.153.311.992 | 4.134.308.959 |
| L1.15.EKUITAS | 4.288.098.510 | 4.447.791.435 | 4.727.443.633 |
| L1.15.AK_OPERASI | 500.471.585 | 1.104.178.535 | -799.110.181 |
| L1.15.AK_INVESTASI | -300.000.000 | -200.000.000 | 260.000.000 |
| L1.15.AK_PENDANAAN_DASAR | -30.000.000 | -50.000.000 | -195.908.836 |
| L1.15.AK_PENDANAAN | -180.000.000 | -50.000.000 | -195.908.836 |
| L1.15.ARUS_KAS_BERSIH | 20.471.585 | 854.178.535 | -735.019.017 |

## 7. Pemeriksaan identitas
194 butir diperiksa (neraca pembuka dan bulanan, kas tidak langsung lawan langsung, kas awal + arus = kas akhir, neraca massa per produk dan tahap, susut tidak negatif, kredit ikutan lawan nilai masuk persediaan ikutan, saldo Rp = kg × rata-rata untuk bahan, barang jadi, dan ikutan, alokasi pool habis, upah langsung habis, saldo laba). Butir tidak nol: 0.

## 8. Akun TB BIAYA_DISERAP (revisi 11; bagian O, "Isi akun TB laba rugi", K-34)

Pengurang beban, bersaldo kredit, tanpa saldo pembuka. Arus sebulan = minus jumlah semua produk dari upah langsung (K-33), energi proses (K-28), dan overhead per produk (K-32, K-29a). Bahan, beban menganggur, saldo WIP, dan kredit produk ikutan tidak ikut.

| Rp | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| Upah langsung ke produk | 167.143.271 | 172.949.026 | 206.018.850 |
| Energi proses | 68.455.086 | 82.055.204 | 101.862.352 |
| Overhead: alokasi sepuluh pool | 148.415.573 | 196.293.044 | 196.543.026 |
| Overhead: bagian mengikuti kegiatan | 29.600.303 | 35.778.730 | 44.578.540 |
| Biaya konversi bulan itu | 413.614.234 | 487.076.004 | 549.002.767 |
| **AKUN:BIAYA_DISERAP (kumulatif)** | -413.614.234 | -900.690.237 | -1.449.693.004 |
| Pemeriksaan arah kedua: SDM LANGSUNG + energi + sepuluh pool − menganggur | 413.614.234 | 487.076.004 | 549.002.767 |
| HPP + AFKIR + HPP_IKUTAN kumulatif | 2.001.921.212 | 3.442.575.283 | 5.650.481.141 |
| Pemakaian bahan kumulatif | 1.103.481.229 | 2.422.197.625 | 3.973.028.814 |
| Kenaikan WIP, barang jadi, dan ikutan sejak saldo pembuka | -484.825.750 | -119.687.420 | -227.759.323 |
| Akun laba rugi selain IDLE = − laba bersih kumulatif | -267.278.510 | -426.971.435 | -856.623.633 |

Kontrol TB (pecahan penuh, dijalankan `tulis.py` dan `hitung.py`): jumlah akun neraca termasuk saldo laba nol tiap bulan; jumlah akun laba rugi selain IDLE = minus laba bersih kumulatif; HPP + AFKIR + HPP_IKUTAN = bahan + biaya konversi − kenaikan persediaan; arus BIAYA_DISERAP cocok dari dua arah. Semua selisih nol.
