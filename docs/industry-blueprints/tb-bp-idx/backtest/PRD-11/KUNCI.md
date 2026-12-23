# KUNCI PRD-11: penggilingan padi dan gandum rekaan (beras sosoh kemasan dan tepung terigu kemasan)

Disusun buta dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-11, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan `masukan/` yang sudah ditetapkan (tidak diubah), dengan pola format dan pola hitung lapis umum dari PRD-01. Tidak ada rumus registry, skrip mesin, isi `paket/` atau `tertutup/`, atau keluaran mesin yang dibaca. Semua angka rekaan.

Angka rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), hanya `kunci.csv` yang dibulatkan ke rupiah dan `kunci_rinci.csv` ke 6 desimal. Hitungan pendamping: `/home/claude/skenario_prd11/kunci/hitung.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Sebuah penggilingan rekaan mengolah dua bahan: **gabah** menjadi **beras sosoh kemasan** (sak 5 kg) dan **gandum** menjadi **tepung terigu kemasan** (sak 25 kg). Keduanya melewati lima tahap berurutan: pembersihan dan pengeringan (pekerja harian per jam; pengering berbahan bakar untuk gabah), pecah kulit atau tempering (pekerja bulanan; sekam keluar dari gabah), penyosohan atau penggilingan roller (pekerja bulanan; menir dan dedak dari beras, bran dan pollard dari tepung), sortasi dan grading (pekerja harian per jam; beras patah keluar), dan pengemasan (borongan per kg keluar). Lima produk ikutan dijual tunai.

Tiga kanal: distributor dan grosir (komisi 1%, piutang 21 hari), industri pengguna (30 hari), dan ritel modern (potongan 8%, klaim 0,5%, retur 1%, listing, 45 hari). Hanya sebagian penjualan kena PPN (40%, 65%, 30%). Penjualan Februari turun, Maret naik tajam (panen). Pengering menjadi tahap penentu; di Maret jam mesinnya melampaui shift dasar sehingga satu shift tambahan dibuka. Januari berjalan di bawah kapasitas normal 80% sehingga timbul beban kapasitas menganggur. Maret: susut pengeringan gabah naik, refraksi gabah naik, harga gabah turun, harga menir, dedak, dan beras patah turun. Pengering gabah baru dibeli Januari dan Februari, siap pakai Februari; gudang gabah disewa mulai Februari; truk distribusi dijual Maret dengan rugi. THR dibayar Maret, dividen Rp300 jt Maret.

## 2. Angka masukan dalam bahasa biasa

### Kalender (K-05) dan indeks (K-07)
| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 25 | 1,005 | 1,05 |
| 2027-02 | 28 | 5 | 23 | 1,010025 | 1,05 |
| 2027-03 | 31 | 5 | 26 | 1,015075125 | 1,05 |

Inflasi 0,5% per bulan; kenaikan upah 5% diisi di Januari. Semua input skenario L1.17 kosong (faktor 1).

### Penjualan (K-10..K-16)
| Produk | Kanal | Volume Jan / Feb / Mar (kg) | Harga daftar | Potongan | Klaim | Retur |
|---|---|---|---|---|---|---|
| beras sosoh kemasan | distributor dan grosir | 120.000 / 84.000 / 132.000 | 13.900 | 3% | 0% | 0,5% |
| beras sosoh kemasan | industri pengguna | 40.000 / 29.000 / 44.000 | 14.200 | 1% | 0% | 0% |
| beras sosoh kemasan | ritel modern | 30.000 / 21.000 / 34.000 | 15.800 | 8% | 0,5% | 1% |
| tepung terigu kemasan | distributor dan grosir | 110.000 / 78.000 / 121.000 | 9.300 | 3% | 0% | 0,5% |
| tepung terigu kemasan | industri pengguna | 130.000 / 95.000 / 140.000 | 9.000 | 1% | 0% | 0% |
| tepung terigu kemasan | ritel modern | 15.000 / 10.500 / 17.000 | 11.200 | 8% | 0,5% | 1% |

| Kanal | Ongkos kirim per kg | Komisi | Listing per bulan | Porsi kena PPN | Hari piutang | Cadangan kerugian | Piutang awal | Cadangan awal |
|---|---|---|---|---|---|---|---|---|
| distributor dan grosir | 180 | 1% | 0 | 40% | 21 | 1,5% | 1.750.000.000 | 26.250.000 |
| industri pengguna | 120 | 0% | 0 | 65% | 30 | 1% | 1.700.000.000 | 17.000.000 |
| ritel modern | 350 | 0% | 12.000.000 | 30% | 45 | 0,5% | 850.000.000 | 4.250.000 |

Promosi dasar Rp12 jt × indeks inflasi.

### Produk ikutan (K-15, K-23a, K-23b)
| Produk ikutan | Tahap asal | Porsi per kg masuk beras | Porsi per kg masuk tepung | Harga jual Jan / Feb / Mar | Biaya olah dan jual | Hari stok | Stok awal (kg) | Saldo awal |
|---|---|---|---|---|---|---|---|---|
| menir | penyosohan atau penggilingan roller | 2% | 0% | 7.000 / 7.000 / 6.800 | 5% | 5 | 1.200 | 7.980.000 |
| dedak | penyosohan atau penggilingan roller | 9% | 0% | 3.600 / 3.600 / 3.200 | 8% | 7 | 6.000 | 19.800.000 |
| sekam | pecah kulit atau tempering | 20% | 0% | 300 / 300 / 300 | 20% | 3 | 4.000 | 960.000 |
| beras patah | sortasi dan grading | 13% | 0% | 9.800 / 9.800 / 9.500 | 5% | 5 | 4.300 | 39.990.000 |
| bran dan pollard | penyosohan atau penggilingan roller | 0% | 23,5% | 3.300 / 3.300 / 3.300 | 6% | 7 | 19.000 | 58.900.000 |

### Kapasitas dan shift (K-20, K-22, K-22a)
| Tahap | Lini | Shift dasar | Jam per shift | Henti | Shift cadangan | Biaya per shift tambahan (dasar) | Basis upah |
|---|---|---|---|---|---|---|---|
| pembersihan dan pengeringan | 1 | 2 | 8 | 8% | 1 | 18.000.000 | JAM |
| pecah kulit atau tempering | 1 | 2 | 8 | 5% | 0 | 0 | BULANAN |
| penyosohan atau penggilingan roller | 2 | 2 | 8 | 6% | 0 | 0 | BULANAN |
| sortasi dan grading | 1 | 2 | 8 | 4% | 0 | 0 | JAM |
| pengemasan | 2 | 2 | 8 | 3% | 0 | 0 | BORONG |

Kapasitas normal 80%. Tarif jam harian Rp21.000, tarif borongan pengemasan Rp45 per kg keluar (dasar Des 2026, × indeks upah).

| Produk | Tahap | Rendemen Jan / Feb / Mar | Jam mesin per kg masuk Jan / Feb / Mar | Jam orang per kg masuk | Energi per kg masuk |
|---|---|---|---|---|---|
| beras sosoh kemasan | pembersihan dan pengeringan | 0,97 / 0,97 / 0,955 | 0,0007 / 0,0007 / 0,00095 | 0,0015 | listrik 0,008 ; bahan bakar pengering 0,04 |
| beras sosoh kemasan | pecah kulit atau tempering | 0,78 / 0,78 / 0,78 | 0,00045 / 0,00045 / 0,00045 | 0,001 | listrik 0,015 |
| beras sosoh kemasan | penyosohan atau penggilingan roller | 0,88 / 0,88 / 0,88 | 0,0008 / 0,0008 / 0,0008 | 0,0012 | listrik 0,03 |
| beras sosoh kemasan | sortasi dan grading | 0,86 / 0,86 / 0,86 | 0,0004 / 0,0004 / 0,0004 | 0,0012 | listrik 0,006 |
| beras sosoh kemasan | pengemasan | 0,991036 / 0,991036 / 0,991036 | 0,0005 / 0,0005 / 0,0005 | 0,002 | listrik 0,004 |
| tepung terigu kemasan | pembersihan dan pengeringan | 0,988 / 0,988 / 0,988 | 0,0003 / 0,0003 / 0,0003 | 0,0006 | listrik 0,006 |
| tepung terigu kemasan | pecah kulit atau tempering | 1 / 1 / 1 | 0,0004 / 0,0004 / 0,0004 | 0,0008 | listrik 0,01 |
| tepung terigu kemasan | penyosohan atau penggilingan roller | 0,76 / 0,76 / 0,76 | 0,0009 / 0,0009 / 0,0009 | 0,0012 | listrik 0,05 |
| tepung terigu kemasan | sortasi dan grading | 0,995 / 0,995 / 0,995 | 0,0002 / 0,0002 / 0,0002 | 0,0004 | listrik 0,004 |
| tepung terigu kemasan | pengemasan | 0,993021 / 0,993021 / 0,993021 | 0,0003 / 0,0003 / 0,0003 | 0,0015 | listrik 0,003 |

- beras sosoh kemasan: rendemen pengeringan = 1 − susut (3% / 3% / 4,5%); rendemen kemas = (1 − reject 0,5%) ÷ (1 + kelebihan isi 0,4%) = 0,991035857.
- tepung terigu kemasan: rendemen pengeringan = 1 − susut (1,2% / 1,2% / 1,2%); rendemen kemas = (1 − reject 0,4%) ÷ (1 + kelebihan isi 0,3%) = 0,993020937.

| Produk | Hari stok jadi | Susut opname | Hari WIP | Luas (m²) | Isi per sak (kg) | Sak rusak | Sak per kg | Stok jadi awal (kg) | Saldo jadi awal | WIP awal |
|---|---|---|---|---|---|---|---|---|---|---|
| beras sosoh kemasan | 10 | 0,3% | 1 | 600 | 5 | 1% | 0,202 | 115.000 | 1.345.500.000 | 70.000.000 |
| tepung terigu kemasan | 8 | 0,2% | 1 | 500 | 25 | 0,5% | 0,0402 | 115.000 | 793.500.000 | 55.000.000 |

### Bahan dan energi (K-24..K-28)
| Bahan | Harga bayar Jan / Feb / Mar | Refraksi Jan / Feb / Mar | Harga bersih Jan / Feb / Mar | Hari stok Jan / Feb / Mar | Stok awal | Saldo awal |
|---|---|---|---|---|---|---|
| gabah | 7.300 / 7.500 / 6.600 | 3% / 3% / 6% | 7.525,7732 / 7.731,9588 / 7.021,2766 | 20 / 20 / 35 | 230.000 | 1.713.500.000 |
| gandum | 5.350 / 5.350 / 5.350 | 0,5% / 0,5% / 0,5% | 5.376,8844 / 5.376,8844 / 5.376,8844 | 25 / 25 / 25 | 290.000 | 1.563.100.000 |
| kemasan | 1.800 / 1.800 / 1.800 | tanpa | 1.800,0000 / 1.800,0000 / 1.800,0000 | 30 / 30 / 30 | 50.000 | 90.000.000 |

Resep: gabah 1 kg per kg masuk pengeringan (beras), gandum 1 kg per kg masuk pembersihan (tepung). Harga energi dasar: listrik Rp1.450/kWh, bahan bakar pengering Rp2.500/satuan (× indeks inflasi).

### Overhead pabrik (K-29..K-32)
| Pool | Dasar per bulan | Tarif per jam mesin | Porsi variabel | Basis |
|---|---|---|---|---|
| SDM tidak langsung | dihitung | - | 20% | jam orang |
| staf pabrik | dihitung | - | 0% | jam orang |
| penyusutan pabrik | dihitung | - | 0% | jam mesin |
| listrik pabrik | 15.000.000 | 25.000 | 60% | jam mesin |
| air dan utilitas | 3.000.000 | 2.000 | 50% | jam mesin |
| pemeliharaan mesin | 12.000.000 | 15.000 | 40% | jam mesin |
| pemeliharaan bangunan | 4.000.000 | - | 0% | luas |
| rumah tangga pabrik | 3.000.000 | - | 0% | jam orang |
| mutu dan sanitasi | 6.000.000 | - | 30% | kg barang jadi |
| asuransi pabrik | 2.500.000 | - | 0% | jam mesin |

### SDM (K-50..K-58)
| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Faktor THR / bonus | Utang THR awal | Utang gaji awal | Utang BPJS awal |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 20 | 3.600.000 | 500.000 | 10% | 1 / 1 | 55.000.000 | 13.000.000 | 2.500.000 |
| TIDAK_LANGSUNG | 6 | 3.500.000 | 300.000 | 5% | 1 / 1 | 15.000.000 | 3.500.000 | 800.000 |
| STAF_PABRIK | 4 | 7.000.000 | 1.000.000 | 0% | 1 / 1 | 24.000.000 | 5.300.000 | 1.100.000 |
| JUAL | 5 | 5.000.000 | 1.000.000 | 0% | 1 / 1 | 22.000.000 | 5.000.000 | 1.300.000 |
| UMUM | 5 | 8.000.000 | 2.000.000 | 0% | 1 / 1 | 37.000.000 | 8.300.000 | 1.700.000 |

THR dibayar bulan 3, bonus bulan 12. BPJS: Kesehatan 4% (batas Rp12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas Rp10 jt). Hari gaji belum dibayar 5, BPJS 10, akrual 5. Imbalan kerja Rp5 jt per bulan; pesangon Rp6 jt Februari.

### Beban umum, aset, sewa, pendanaan, pajak
- Beban umum dasar (keuangan dan umum): sewa kantor Rp7 jt, jasa profesional Rp12 jt, ATK Rp1,5 jt (× indeks inflasi).
- Aset **lini penggilingan**: tujuan PABRIK, umur 120 bulan, nilai sisa 0, perolehan 2021-06, harga 4.500.000.000, akumulasi 1.500.000.000.
- Aset **pengering gabah baru**: tujuan PABRIK, umur 96 bulan, nilai sisa 50.000.000, capex 300.000.000 / 200.000.000 / 0, siap pakai 2027-02.
- Aset **truk distribusi**: tujuan JUAL, umur 96 bulan, nilai sisa 80.000.000, perolehan 2023-01, harga 600.000.000, akumulasi 250.000.000; dilepas 2027-03 dengan hasil 300.000.000.
- Aset **peralatan kantor**: tujuan UMUM, umur 36 bulan, nilai sisa 0, perolehan 2025-07, harga 80.000.000, akumulasi 40.000.000.
- Sewa gudang gabah sewaan: tujuan PABRIK, mulai 2027-02, 24 bulan, Rp30.000.000 per bulan di muka, diskonto 12% per tahun.
- Biaya dibayar di muka: saldo awal 12.000.000 (cicilan ÷ 12), pembayaran Rp24 jt Januari, masa manfaat 12 bulan.
- Kredit investasi: saldo awal 2.500.000.000, bunga 12%, angsuran Rp40 jt per bulan. Rekening koran: saldo awal 500.000.000, bunga 15%, plafon Rp2 M. Kas minimum Rp600 jt.
- PPN 11%; porsi PPN masukan dapat dikreditkan 45%. PPh 22%; koreksi fiskal Rp4 jt per bulan; PPh 25 Rp40 jt per bulan. Pendapatan bunga Rp500 rb per bulan; pendapatan lain-lain Rp2 jt Februari. Hari utang bahan dan utang lain 20.

### Saldo pembuka 31 Des 2026
| Akun | Nilai (debit +, kredit −) |
|---|---|
| KAS | 1.200.000.000 |
| PIUTANG | 4.300.000.000 |
| CKPN | -47.500.000 |
| PREPAID | 12.000.000 |
| PERS_BAHAN | 3.366.600.000 |
| PERS_WIP | 125.000.000 |
| PERS_JADI | 2.139.000.000 |
| PERS_IKUTAN | 127.630.000 |
| ASET_TETAP | 5.180.000.000 |
| AKUM | -1.790.000.000 |
| UTANG_USAHA | -2.600.000.000 |
| UTANG_LAIN | -250.000.000 |
| AKRUAL | -45.000.000 |
| UTANG_THR | -153.000.000 |
| UTANG_GAJI | -35.100.000 |
| UTANG_BPJS | -7.400.000 |
| LIAB_IMBALAN | -300.000.000 |
| UTANG_PPN | -60.000.000 |
| UTANG_BANK | -3.000.000.000 |
| MODAL | -3.000.000.000 |
| SALDO_LABA | -5.162.230.000 |
| **Jumlah** | 0 |

Aset modal kerja pembuka 10.022.730.000; liabilitas modal kerja pembuka 3.450.500.000; jumlah aset 14.612.730.000 = liabilitas 6.450.500.000 + ekuitas 8.162.230.000.

## 3. Hitungan tangan Januari 2027 (2027-01, 31 hari)

### 3.1 Rencana barang jadi dan alur massa (K-23, K-21)
- **beras sosoh kemasan**: jual 190.000; target stok = jual bulan berikut 134.000 × 10 ÷ 31 = 43.225,8065; dihapus = 115.000,0000 × 0,003 = 345,0000; produksi = 190.000 + 43.225,8065 + 345,0000 − 115.000,0000 = **118.570,8065**; stok akhir = 43.225,8065.
- **tepung terigu kemasan**: jual 255.000; target stok = jual bulan berikut 183.500 × 8 ÷ 31 = 47.354,8387; dihapus = 115.000,0000 × 0,002 = 230,0000; produksi = 255.000 + 47.354,8387 + 230,0000 − 115.000,0000 = **187.584,8387**; stok akhir = 47.354,8387.

| Produk | Tahap | Kg masuk = keluar ÷ rendemen | Keluar bagus | Produk ikutan | Susut tak terpakai |
|---|---|---|---|---|---|
| beras sosoh kemasan | pembersihan dan pengeringan | 202.680,8326 ÷ 0,97 = **208.949,3120** | 202.680,8326 | 0,0000 | 6.268,4794 |
| beras sosoh kemasan | pecah kulit atau tempering | 158.091,0494 ÷ 0,78 = **202.680,8326** | 158.091,0494 | 40.536,1665 | 4.053,6167 |
| beras sosoh kemasan | penyosohan atau penggilingan roller | 139.120,1235 ÷ 0,88 = **158.091,0494** | 139.120,1235 | 17.390,0154 | 1.580,9105 |
| beras sosoh kemasan | sortasi dan grading | 119.643,3062 ÷ 0,86 = **139.120,1235** | 119.643,3062 | 18.085,6161 | 1.391,2012 |
| beras sosoh kemasan | pengemasan | 118.570,8065 ÷ 0,991035857 = **119.643,3062** | 118.570,8065 | 0,0000 | 1.072,4998 |
| tepung terigu kemasan | pembersihan dan pengeringan | 249.805,8795 ÷ 0,988 = **252.839,9590** | 249.805,8795 | 0,0000 | 3.034,0795 |
| tepung terigu kemasan | pecah kulit atau tempering | 249.805,8795 ÷ 1 = **249.805,8795** | 249.805,8795 | 0,0000 | 0,0000 |
| tepung terigu kemasan | penyosohan atau penggilingan roller | 189.852,4684 ÷ 0,76 = **249.805,8795** | 189.852,4684 | 58.704,3817 | 1.249,0294 |
| tepung terigu kemasan | sortasi dan grading | 188.903,2061 ÷ 0,995 = **189.852,4684** | 188.903,2061 | 0,0000 | 949,2623 |
| tepung terigu kemasan | pengemasan | 187.584,8387 ÷ 0,993020937 = **188.903,2061** | 187.584,8387 | 0,0000 | 1.318,3673 |

### 3.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
| Tahap | Jam per shift | Jam tersedia shift dasar | Jam mesin dibutuhkan | Utilisasi | Kekurangan jam | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| pembersihan dan pengeringan | 25 × 8 × 1 × 0,92 = 184,00 | 2 × 184,00 = 368,00 | 208.949,31 × 0,0007 + 252.839,96 × 0,0003 = **222,1165** | 0,603577 | 0,0000 | min(1; bulat ke atas 0) = **0** | 0 × 18.000.000 × 1,05 = 0,00 |
| pecah kulit atau tempering | 25 × 8 × 1 × 0,95 = 190,00 | 2 × 190,00 = 380,00 | 202.680,83 × 0,00045 + 249.805,88 × 0,0004 = **191,1287** | 0,50297 | 0,0000 | 0 (cadangan kosong) | 0 |
| penyosohan atau penggilingan roller | 25 × 8 × 2 × 0,94 = 376,00 | 2 × 376,00 = 752,00 | 158.091,05 × 0,0008 + 249.805,88 × 0,0009 = **351,2981** | 0,467152 | 0,0000 | 0 (cadangan kosong) | 0 |
| sortasi dan grading | 25 × 8 × 1 × 0,96 = 192,00 | 2 × 192,00 = 384,00 | 139.120,12 × 0,0004 + 189.852,47 × 0,0002 = **93,6185** | 0,243798 | 0,0000 | 0 (cadangan kosong) | 0 |
| pengemasan | 25 × 8 × 2 × 0,97 = 388,00 | 2 × 388,00 = 776,00 | 119.643,31 × 0,0005 + 188.903,21 × 0,0003 = **116,4926** | 0,150119 | 0,0000 | 0 (cadangan kosong) | 0 |

Utilisasi penentu = **0,603577**; faktor serap = min(1; 0,603577 ÷ 0,8) = **0,754472**.

| Produk | Jam mesin (5 tahap) | Jam orang (5 tahap) |
|---|---|---|
| beras sosoh kemasan | 146,2645 + 91,2064 + 126,4728 + 55,6480 + 59,8217 = **479,4134** | 313,4240 + 202,6808 + 189,7093 + 166,9441 + 239,2866 = **1.112,0448** |
| tepung terigu kemasan | 75,8520 + 99,9224 + 224,8253 + 37,9705 + 56,6710 = **495,2411** | 151,7040 + 199,8447 + 299,7671 + 75,9410 + 283,3548 = **1.010,6115** |
| Jumlah | 974,6545 | 2.122,6564 |

Jam orang per tahap: pembersihan dan pengeringan 465,1279; pecah kulit atau tempering 402,5255; penyosohan atau penggilingan roller 489,4763; sortasi dan grading 242,8851; pengemasan 522,6414.

### 3.3 Produk ikutan (K-23a, K-23b, K-15)
- **menir** (tahap penyosohan atau penggilingan roller): terbentuk = 158.091,05 × 0,02 = **3.161,8210** kg; NRV = 7.000 × (1 − 0,05) = 6.650,00; nilai masuk = 21.026.109,57. Target stok = terbentuk bulan berikut 4.424,0092 × 5 ÷ 31 = 713,5499; terjual = 1.200,0000 + 3.161,8210 − 713,5499 = **3.648,2711** kg; rata-rata = (7.980.000,00 + 21.026.109,57) ÷ (1.200,0000 + 3.161,8210) = 6.650,000000; beban pokok = **24.261.002,91**; saldo akhir 713,5499 kg, **4.745.106,67**. Penjualan = 3.648,2711 × 7.000 = **25.537.897,80**; beban olah dan jual = × 0,05 = 1.276.894,89.
- **dedak** (tahap penyosohan atau penggilingan roller): terbentuk = 158.091,05 × 0,09 = **14.228,1944** kg; NRV = 3.600 × (1 − 0,08) = 3.312,00; nilai masuk = 47.123.780,01. Target stok = terbentuk bulan berikut 19.908,0415 × 7 ÷ 31 = 4.495,3642; terjual = 6.000,0000 + 14.228,1944 − 4.495,3642 = **15.732,8302** kg; rata-rata = (19.800.000,00 + 47.123.780,01) ÷ (6.000,0000 + 14.228,1944) = 3.308,440612; beban pokok = **52.051.134,50**; saldo akhir 4.495,3642 kg, **14.872.645,52**. Penjualan = 15.732,8302 × 3.600 = **56.638.188,86**; beban olah dan jual = × 0,08 = 4.531.055,11.
- **sekam** (tahap pecah kulit atau tempering): terbentuk = 202.680,83 × 0,2 = **40.536,1665** kg; NRV = 300 × (1 − 0,2) = 240,00; nilai masuk = 9.728.679,96. Target stok = terbentuk bulan berikut 56.718,0670 × 3 ÷ 31 = 5.488,8452; terjual = 4.000,0000 + 40.536,1665 − 5.488,8452 = **39.047,3213** kg; rata-rata = (960.000,00 + 9.728.679,96) ÷ (4.000,0000 + 40.536,1665) = 240,000000; beban pokok = **9.371.357,12**; saldo akhir 5.488,8452 kg, **1.317.322,85**. Penjualan = 39.047,3213 × 300 = **11.714.196,40**; beban olah dan jual = × 0,2 = 2.342.839,28.
- **beras patah** (tahap sortasi dan grading): terbentuk = 139.120,12 × 0,13 = **18.085,6161** kg; NRV = 9.800 × (1 − 0,05) = 9.310,00; nilai masuk = 168.377.085,47. Target stok = terbentuk bulan berikut 25.305,3328 × 5 ÷ 31 = 4.081,5053; terjual = 4.300,0000 + 18.085,6161 − 4.081,5053 = **18.304,1108** kg; rata-rata = (39.990.000,00 + 168.377.085,47) ÷ (4.300,0000 + 18.085,6161) = 9.308,079124; beban pokok = **170.376.111,35**; saldo akhir 4.081,5053 kg, **37.990.974,12**. Penjualan = 18.304,1108 × 9.800 = **179.380.285,56**; beban olah dan jual = × 0,05 = 8.969.014,28.
- **bran dan pollard** (tahap penyosohan atau penggilingan roller): terbentuk = 249.805,88 × 0,235 = **58.704,3817** kg; NRV = 3.300 × (1 − 0,06) = 3.102,00; nilai masuk = 182.100.991,95. Target stok = terbentuk bulan berikut 67.493,1015 × 7 ÷ 31 = 15.240,3778; terjual = 19.000,0000 + 58.704,3817 − 15.240,3778 = **62.464,0039** kg; rata-rata = (58.900.000,00 + 182.100.991,95) ÷ (19.000,0000 + 58.704,3817) = 3.101,510967; beban pokok = **193.732.793,20**; saldo akhir 15.240,3778 kg, **47.268.198,75**. Penjualan = 62.464,0039 × 3.300 = **206.131.212,93**; beban olah dan jual = × 0,06 = 12.367.872,78.
- Kredit produk ikutan **beras sosoh kemasan** = 3.161,8210 × 6.650,00 + 14.228,1944 × 3.312,00 + 40.536,1665 × 240,00 + 18.085,6161 × 9.310,00 = **246.255.655,02**.
- Kredit produk ikutan **tepung terigu kemasan** = 58.704,3817 × 3.102,00 = **182.100.991,95**.

### 3.4 Bahan (K-24..K-27)
- **beras sosoh kemasan**: gabah = 208.949,3120; kemasan = 23.951,3029 (kemasan = 118.570,8065 × 0,202 sak per kg).
- **tepung terigu kemasan**: gandum = 252.839,9590; kemasan = 7.540,9105 (kemasan = 187.584,8387 × 0,0402 sak per kg).
| Bahan | Pemakaian | Target stok akhir | Stok awal | Pembelian (satuan) | Harga bersih | Pembelian (Rp) | Rata-rata | Pemakaian (Rp) | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| gabah | 208.949,3120 | 292.361,1699 × 20 ÷ 31 = 188.620,1096 | 230.000,0000 | 208.949,3120 + 188.620,1096 − 230.000,0000 = 167.569,4216 | 7.525,7732 | **1.261.089.461,34** | (1.713.500.000,00 + 1.261.089.461,34) ÷ (230.000,0000 + 167.569,4216) = 7.481,937241 | 1.563.345.638,73 | **1.411.243.822,61** |
| gandum | 252.839,9590 | 290.693,0032 × 25 ÷ 31 = 234.429,8413 | 290.000,0000 | 252.839,9590 + 234.429,8413 − 290.000,0000 = 197.269,8003 | 5.376,8844 | **1.060.696.916,15** | (1.563.100.000,00 + 1.060.696.916,15) ÷ (290.000,0000 + 197.269,8003) = 5.384,690195 | 1.361.464.848,07 | **1.262.332.068,08** |
| kemasan | 31.492,2134 | 42.182,4533 × 30 ÷ 31 = 40.821,7290 | 50.000,0000 | 31.492,2134 + 40.821,7290 − 50.000,0000 = 22.313,9424 | 1.800,0000 | **40.165.096,39** | (90.000.000,00 + 40.165.096,39) ÷ (50.000,0000 + 22.313,9424) = 1.800,000000 | 56.685.984,15 | **73.479.112,23** |

### 3.5 Energi proses (K-28), indeks inflasi 1,005
- **beras sosoh kemasan**: 208.949,31 × 0,008 × 1.450 × 1,005 [listrik, pembersihan dan pengeringan] = 2.435.931,08 + 208.949,31 × 0,04 × 2.500 × 1,005 [bahan bakar pengering, pembersihan dan pengeringan] = 20.999.405,85 + 202.680,83 × 0,015 × 1.450 × 1,005 [listrik, pecah kulit atau tempering] = 4.430.349,65 + 158.091,05 × 0,03 × 1.450 × 1,005 [listrik, penyosohan atau penggilingan roller] = 6.911.345,45 + 139.120,12 × 0,006 × 1.450 × 1,005 [listrik, sortasi dan grading] = 1.216.396,80 + 119.643,31 × 0,004 × 1.450 × 1,005 [listrik, pengemasan] = 697.400,83; jumlah **36.690.829,67**.
- **tepung terigu kemasan**: 252.839,96 × 0,006 × 1.450 × 1,005 [listrik, pembersihan dan pengeringan] = 2.210.706,18 + 249.805,88 × 0,01 × 1.450 × 1,005 [listrik, pecah kulit atau tempering] = 3.640.296,18 + 249.805,88 × 0,05 × 1.450 × 1,005 [listrik, penyosohan atau penggilingan roller] = 18.201.480,89 + 189.852,47 × 0,004 × 1.450 × 1,005 [listrik, sortasi dan grading] = 1.106.650,04 + 188.903,21 × 0,003 × 1.450 × 1,005 [listrik, pengemasan] = 825.837,59; jumlah **25.984.970,88**.

### 3.6 SDM (K-51..K-58), indeks upah 1,05
Upah harian = jam orang tahap JAM (465,1279 + 242,8851) × 21.000 × 1,05 = 15.611.688,39; borongan = kg keluar pengemasan 306.155,6452 × 45 × 1,05 = 14.465.854,23; upah variabel engine (tanpa shift) = **30.077.542,62**; ditambah biaya shift tambahan 0,00 = upah harian dan borongan lapis umum **30.077.542,62**.

| Kelompok | Dasar upah per orang | Gaji bulanan | Upah harian, borongan, shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir | THR dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.305.000 | 20 × 4.305.000 × 1,1 = 94.710.000 | 30.077.542,62 | 7.175.000,00 | 7.175.000,00 | 8.816.640,00 | **147.954.182,62** | 20.127.023,00 | 2.844.077,42 | 62.175.000,00 | 0,00 | 7.175.000,00 |
| TIDAK_LANGSUNG | 3.990.000 | 6 × 3.990.000 × 1,05 = 25.137.000 | 0,00 | 1.995.000,00 | 1.995.000,00 | 2.451.456,00 | **31.578.456,00** | 4.054.354,84 | 790.792,26 | 16.995.000,00 | 0,00 | 1.995.000,00 |
| STAF_PABRIK | 8.400.000 | 4 × 8.400.000 × 1 = 33.600.000 | 0,00 | 2.800.000,00 | 2.800.000,00 | 3.440.640,00 | **42.640.640,00** | 5.419.354,84 | 1.109.883,87 | 26.800.000,00 | 0,00 | 2.800.000,00 |
| JUAL | 6.300.000 | 5 × 6.300.000 × 1 = 31.500.000 | 0,00 | 2.625.000,00 | 2.625.000,00 | 3.225.600,00 | **39.975.600,00** | 5.080.645,16 | 1.040.516,13 | 24.625.000,00 | 0,00 | 2.625.000,00 |
| UMUM | 10.500.000 | 5 × 10.500.000 × 1 = 52.500.000 | 0,00 | 4.375.000,00 | 4.375.000,00 | 5.326.000,00 | **66.576.000,00** | 8.467.741,94 | 1.718.064,52 | 41.375.000,00 | 0,00 | 4.375.000,00 |

BPJS = orang × (min(dasar; 12 jt) × 4% + dasar × (3,7% + 0,24% + 0,3%) + min(dasar; 10 jt) × 2%). Utang gaji = (gaji + upah harian, borongan, shift) × 5 ÷ 31; utang BPJS = BPJS × 10 ÷ 31.

### 3.7 Aset tetap, sewa, dibayar di muka (K-60..K-65)
| Aset | Harga awal | Capex | Pindah dari AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|---|---|
| lini penggilingan | 4.500.000.000 | 0 | 0 | 37.500.000,00 | 4.500.000.000 | 1.537.500.000,00 | 0 | 0,00 |
| pengering gabah baru | 0 | 300.000.000 | 0 | 0,00 | 0 | 0,00 | 300.000.000 | 0,00 |
| truk distribusi | 600.000.000 | 0 | 0 | 5.416.666,67 | 600.000.000 | 255.416.666,67 | 0 | 0,00 |
| peralatan kantor | 80.000.000 | 0 | 0 | 2.222.222,22 | 80.000.000 | 42.222.222,22 | 0 | 0,00 |

Sewa gudang gabah sewaan: liabilitas awal 0,00; penambahan 0,00; bunga 0,00; bayar 0; liabilitas akhir **0,00**; penyusutan hak guna 0,00; aset hak guna **0,00**; porsi pokok 0,00.
Dibayar di muka: 12.000.000,00 + 24.000.000 − amortisasi 3.000.000,00 (saldo pembuka 1.000.000,00) = **33.000.000,00**.

### 3.8 Pool overhead, tarif pool, faktor serap, alokasi (K-29..K-32)
| Pool (bagian dasar) | Nilai | Porsi variabel | Variabel | Tetap | Tetap terserap | Menganggur | Alokasi beras sosoh kemasan | Alokasi tepung terigu kemasan |
|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 31.578.456,00 | 20% | 6.315.691,20 | 25.262.764,80 | 19.060.044,33 | 6.202.720,47 | 13.294.170,41 | 12.081.565,12 |
| staf pabrik | 42.640.640,00 | 0% | 0,00 | 42.640.640,00 | 32.171.161,59 | 10.469.478,41 | 16.854.246,61 | 15.316.914,98 |
| penyusutan pabrik | 37.500.000,00 | 0% | 0,00 | 37.500.000,00 | 28.292.693,54 | 9.207.306,46 | 13.916.620,81 | 14.376.072,73 |
| listrik pabrik | 15.075.000,00 | 60% | 9.045.000,00 | 6.030.000,00 | 4.549.465,12 | 1.480.534,88 | 6.686.850,65 | 6.907.614,47 |
| air dan utilitas | 3.015.000,00 | 50% | 1.507.500,00 | 1.507.500,00 | 1.137.366,28 | 370.133,72 | 1.300.957,83 | 1.343.908,45 |
| pemeliharaan mesin | 12.060.000,00 | 40% | 4.824.000,00 | 7.236.000,00 | 5.459.358,14 | 1.776.641,86 | 5.058.182,10 | 5.225.176,05 |
| pemeliharaan bangunan | 4.020.000,00 | 0% | 0,00 | 4.020.000,00 | 3.032.976,75 | 987.023,25 | 1.654.350,95 | 1.378.625,79 |
| rumah tangga pabrik | 3.015.000,00 | 0% | 0,00 | 3.015.000,00 | 2.274.732,56 | 740.267,44 | 1.191.716,48 | 1.083.016,08 |
| mutu dan sanitasi | 6.030.000,00 | 30% | 1.809.000,00 | 4.221.000,00 | 3.184.625,58 | 1.036.374,42 | 1.933.977,77 | 3.059.647,81 |
| asuransi pabrik | 2.512.500,00 | 0% | 0,00 | 2.512.500,00 | 1.895.610,47 | 616.889,53 | 932.413,59 | 963.196,87 |
| **Jumlah** | 157.446.596,00 |  | 23.501.191,20 | 133.945.404,80 | 101.058.034,37 | **32.887.370,43** | **62.823.487,21** | **61.735.738,35** |

Penyusutan pabrik = aset PABRIK 37.500.000,00 + hak guna 0,00. Basis: jam orang 1.112,0448 / 1.010,6115; jam mesin 479,4134 / 495,2411; luas 600,0000 / 500,0000; kg jadi 118.570,8065 / 187.584,8387 (beras / tepung).

Bagian mengikuti kegiatan (K-29a): listrik pabrik = 25.000 × 974,6545 × 1,005 = **24.488.194,85**; air dan utilitas = 2.000 × 974,6545 × 1,005 = **1.959.055,59**; pemeliharaan mesin = 15.000 × 974,6545 × 1,005 = **14.692.916,91**; jumlah 41.140.167,36. Per produk: beras sosoh kemasan = × 479,4134 ÷ 974,6545 = **20.236.041,10**; tepung terigu kemasan = × 495,2411 ÷ 974,6545 = **20.904.126,26**.
Overhead pabrik tunai (pool 4–10, dasar + mengikuti kegiatan) = **86.867.667,36**.

### 3.9 Biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)
- **beras sosoh kemasan**: bahan = 208.949,3120 × 7.481,937241 + 23.951,3029 × 1.800,000000 = 1.606.457.983,96; upah langsung = 147.954.182,62 × 1.112,0448 ÷ 2.122,6564 = 77.512.161,76; energi 36.690.829,67; overhead = 62.823.487,21 + 20.236.041,10 = 83.059.528,31; kredit ikutan (246.255.655,02). Biaya produksi = **1.557.464.848,67**. WIP akhir = × 1 ÷ 31 = **50.240.801,57**; selesai = 1.557.464.848,67 + 70.000.000,00 − 50.240.801,57 = 1.577.224.047,10; biaya per kg = (1.345.500.000,00 + 1.577.224.047,10) ÷ (115.000,0000 + 118.570,8065) = **12.513,224968**; beban pokok = 190.000 × biaya per kg = **2.377.512.743,93**; susut opname = 345,0000 × biaya per kg = **4.317.062,61**; saldo jadi **540.894.240,56**.
- **tepung terigu kemasan**: bahan = 252.839,9590 × 5.384,690195 + 7.540,9105 × 1.800,000000 = 1.375.038.487,00; upah langsung = 147.954.182,62 × 1.010,6115 ÷ 2.122,6564 = 70.442.020,86; energi 25.984.970,88; overhead = 61.735.738,35 + 20.904.126,26 = 82.639.864,61; kredit ikutan (182.100.991,95). Biaya produksi = **1.372.004.351,41**. WIP akhir = × 1 ÷ 31 = **44.258.204,88**; selesai = 1.372.004.351,41 + 55.000.000,00 − 44.258.204,88 = 1.382.746.146,52; biaya per kg = (793.500.000,00 + 1.382.746.146,52) ÷ (115.000,0000 + 187.584,8387) = **7.192,185028**; beban pokok = 255.000 × biaya per kg = **1.834.007.182,02**; susut opname = 230,0000 × biaya per kg = **1.654.202,56**; saldo jadi **340.584.761,95**.
- Beban pokok penjualan = produk 4.211.519.925,95 + menganggur 32.887.370,43 + susut opname 5.971.265,17 + produk ikutan 449.792.399,07 = **4.700.170.960,63**.

### 3.10 Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur = % × (kotor − potongan) | Neto |
|---|---|---|---|---|---|---|
| beras sosoh kemasan | distributor dan grosir | 120.000 × 13.900 = 1.668.000.000 | 50.040.000,00 | 0,00 | 8.089.800,00 | **1.609.870.200,00** |
| beras sosoh kemasan | industri pengguna | 40.000 × 14.200 = 568.000.000 | 5.680.000,00 | 0,00 | 0,00 | **562.320.000,00** |
| beras sosoh kemasan | ritel modern | 30.000 × 15.800 = 474.000.000 | 37.920.000,00 | 2.370.000,00 | 4.360.800,00 | **429.349.200,00** |
| tepung terigu kemasan | distributor dan grosir | 110.000 × 9.300 = 1.023.000.000 | 30.690.000,00 | 0,00 | 4.961.550,00 | **987.348.450,00** |
| tepung terigu kemasan | industri pengguna | 130.000 × 9.000 = 1.170.000.000 | 11.700.000,00 | 0,00 | 0,00 | **1.158.300.000,00** |
| tepung terigu kemasan | ritel modern | 15.000 × 11.200 = 168.000.000 | 13.440.000,00 | 840.000,00 | 1.545.600,00 | **152.174.400,00** |

Neto per kanal: distributor dan grosir 2.597.218.650,00; industri pengguna 1.720.620.000,00; ritel modern 581.523.600,00. Penjualan produk ikutan 479.401.781,54. **Pendapatan bersih = 5.378.764.031,54**.

### 3.11 Beban penjualan (K-40..K-44, K-90)
- Pengiriman = 230.000 × 180 + 170.000 × 120 + 45.000 × 350 = 77.550.000,00. Komisi = 25.972.186,50. Promosi = 12.000.000 × 1,005 = 12.060.000,00. Listing 12.000.000.
- Piutang: distributor dan grosir = 2.597.218.650,00 × (1 + 0,4 × 0,11) × 21 ÷ 31 = 1.836.820.054,28; industri pengguna = 1.720.620.000,00 × (1 + 0,65 × 0,11) × 30 ÷ 31 = 1.784.171.932,26; ritel modern = 581.523.600,00 × (1 + 0,3 × 0,11) × 45 ÷ 31 = 872.004.017,61. Beban kerugian piutang = 49.754.040,22 − 47.500.000,00 = 2.254.040,22.
- SDM JUAL 39.975.600,00; penyusutan JUAL 5.416.666,67; olah dan jual produk ikutan 29.487.676,33. **Beban penjualan = 204.716.169,72**.

### 3.12 Beban umum, lain-lain, keuangan, pajak
- Beban umum tunai = 20.500.000 × 1,005 = 20.602.500,00; SDM UMUM 66.576.000,00; penyusutan UMUM 2.222.222,22; imbalan 5.000.000; amortisasi dibayar di muka 3.000.000,00. **Beban umum = 97.400.722,22**.
- Lain-lain = laba pelepasan 0,00 + input 0 = **0,00**. Laba usaha = **376.476.178,97**; penyusutan total 45.138.888,89; EBITDA **421.615.067,86**.
- Bunga: kredit investasi 2.500.000.000,00 × 12% ÷ 12 = 25.000.000,00; rekening koran 500.000.000,00 × 15% ÷ 12 = 6.250.000,00; bunga sewa 0,00; pendapatan bunga 500.000. Beban keuangan bersih = **30.750.000,00**.
- Laba sebelum pajak = **345.726.178,97**. PKP kumulatif = 349.726.178,97; PPh tahun berjalan = × 22% = **76.939.759,37**; beban pajak kini = **76.939.759,37**. Laba bersih = **268.786.419,60**. Utang PPh = 0,00 + 76.939.759,37 − 40.000.000 = **36.939.759,37**.

### 3.13 PPN (K-80..K-82)
- PPN keluaran = (2.597.218.650,00 × 0,4 + 1.720.620.000,00 × 0,65 + 581.523.600,00 × 0,3 + 479.401.781,54) × 0,11 = **309.226.425,37**.
- Dasar non-bahan = umum 20.602.500,00 + overhead 86.867.667,36 + energi 62.675.800,55 + kirim 77.550.000,00 + promosi 12.060.000,00 + listing 12.000.000 + olah ikutan 29.487.676,33 = **301.243.644,24**.
- PPN masukan = (bahan 2.361.951.473,88 + 301.243.644,24 + capex 300.000.000) × 0,11 × 0,45 = **146.678.158,35**. Setoran = 60.000.000,00. Saldo PPN = 60.000.000,00 + 309.226.425,37 − 146.678.158,35 − 60.000.000,00 = **162.548.267,02**.

### 3.14 Modal kerja (K-90..K-96)
- Utang bahan = 2.361.951.473,88 × 1,0495 × 20 ÷ 31 = 1.599.269.723,76. Utang lain = 301.243.644,24 × 1,0495 × 20 ÷ 31 = 203.971.099,76. Akrual = (20.602.500,00 + 86.867.667,36 + 62.675.800,55) × 5 ÷ 31 = 27.442.898,05. Imbalan = 300.000.000 + 5.000.000 − 0 = 305.000.000.
- Persediaan = bahan 2.747.055.002,92 + WIP 94.499.006,45 + jadi 881.479.002,50 + ikutan 106.194.247,90 = 3.829.227.259,78.
- Aset modal kerja = piutang 4.492.996.004,15 − cadangan 49.754.040,22 + persediaan + dibayar di muka 33.000.000,00 = **8.305.469.223,70**.
- Liabilitas modal kerja = 1.599.269.723,76 + 203.971.099,76 + 27.442.898,05 + THR 171.970.000,00 + gaji 43.149.119,78 + BPJS 7.503.334,19 + bonus 18.970.000,00 + imbalan 305.000.000 + PPh (bertanda) 36.939.759,37 + PPN (bertanda) 162.548.267,02 = **2.576.764.201,94**.

### 3.15 Arus kas dan rekening koran (K-103, K-71)
- Operasi = 268.786.419,60 + penyusutan 45.138.888,89 − laba pelepasan 0,00 − (8.305.469.223,70 − 10.022.730.000,00) + (2.576.764.201,94 − 3.450.500.000,00) = **1.157.450.286,73**.
- Investasi = 0 − 300.000.000 = **-300.000.000,00**. Pendanaan sebelum rekening koran = − angsuran 40.000.000 − pokok sewa 0,00 − dividen 0 = **-40.000.000,00**.
- Kas sebelum rekening koran = 1.200.000.000,00 + 1.157.450.286,73 + -300.000.000,00 + -40.000.000,00 = 2.017.450.286,73; kas minimum 600.000.000; lunasi 500.000.000,00 (saldo bulan lalu 500.000.000,00). Pendanaan = **-540.000.000,00**; arus kas bersih **317.450.286,73**; kas akhir **1.517.450.286,73**. Metode langsung: 1.517.450.286,73 (selisih 0,00).

### 3.16 Neraca (K-102)
- Aset = kas 1.517.450.286,73 + modal kerja 8.305.469.223,70 + aset tetap neto (5.180.000.000 − 1.835.138.888,89) + AdP 300.000.000 + hak guna 0,00 = **13.467.780.621,54**.
- Liabilitas = modal kerja 2.576.764.201,94 + pinjaman 2.460.000.000,00 + sewa 0,00 = **5.036.764.201,94**.
- Ekuitas = modal 3.000.000.000 + saldo laba (5.162.230.000,00 + 268.786.419,60 − 0 = 5.431.016.419,60) = **8.431.016.419,60**. Selisih = 0,00.

## 4. Hitungan tangan Februari 2027 (2027-02, 28 hari)

### 4.1 Rencana barang jadi dan alur massa (K-23, K-21)
- **beras sosoh kemasan**: jual 134.000; target stok = jual bulan berikut 210.000 × 10 ÷ 28 = 75.000,0000; dihapus = 43.225,8065 × 0,003 = 129,6774; produksi = 134.000 + 75.000,0000 + 129,6774 − 43.225,8065 = **165.903,8710**; stok akhir = 75.000,0000.
- **tepung terigu kemasan**: jual 183.500; target stok = jual bulan berikut 278.000 × 8 ÷ 28 = 79.428,5714; dihapus = 47.354,8387 × 0,002 = 94,7097; produksi = 183.500 + 79.428,5714 + 94,7097 − 47.354,8387 = **215.668,4424**; stok akhir = 79.428,5714.

| Produk | Tahap | Kg masuk = keluar ÷ rendemen | Keluar bagus | Produk ikutan | Susut tak terpakai |
|---|---|---|---|---|---|
| beras sosoh kemasan | pembersihan dan pengeringan | 283.590,3348 ÷ 0,97 = **292.361,1699** | 283.590,3348 | 0,0000 | 8.770,8351 |
| beras sosoh kemasan | pecah kulit atau tempering | 221.200,4611 ÷ 0,78 = **283.590,3348** | 221.200,4611 | 56.718,0670 | 5.671,8067 |
| beras sosoh kemasan | penyosohan atau penggilingan roller | 194.656,4058 ÷ 0,88 = **221.200,4611** | 194.656,4058 | 24.332,0507 | 2.212,0046 |
| beras sosoh kemasan | sortasi dan grading | 167.404,5090 ÷ 0,86 = **194.656,4058** | 167.404,5090 | 25.305,3328 | 1.946,5641 |
| beras sosoh kemasan | pengemasan | 165.903,8710 ÷ 0,991035857 = **167.404,5090** | 165.903,8710 | 0,0000 | 1.500,6380 |
| tepung terigu kemasan | pembersihan dan pengeringan | 287.204,6872 ÷ 0,988 = **290.693,0032** | 287.204,6872 | 0,0000 | 3.488,3160 |
| tepung terigu kemasan | pecah kulit atau tempering | 287.204,6872 ÷ 1 = **287.204,6872** | 287.204,6872 | 0,0000 | 0,0000 |
| tepung terigu kemasan | penyosohan atau penggilingan roller | 218.275,5623 ÷ 0,76 = **287.204,6872** | 218.275,5623 | 67.493,1015 | 1.436,0234 |
| tepung terigu kemasan | sortasi dan grading | 217.184,1845 ÷ 0,995 = **218.275,5623** | 217.184,1845 | 0,0000 | 1.091,3778 |
| tepung terigu kemasan | pengemasan | 215.668,4424 ÷ 0,993020937 = **217.184,1845** | 215.668,4424 | 0,0000 | 1.515,7421 |

### 4.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
| Tahap | Jam per shift | Jam tersedia shift dasar | Jam mesin dibutuhkan | Utilisasi | Kekurangan jam | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| pembersihan dan pengeringan | 23 × 8 × 1 × 0,92 = 169,28 | 2 × 169,28 = 338,56 | 292.361,17 × 0,0007 + 290.693,00 × 0,0003 = **291,8607** | 0,862065 | 0,0000 | min(1; bulat ke atas 0) = **0** | 0 × 18.000.000 × 1,05 = 0,00 |
| pecah kulit atau tempering | 23 × 8 × 1 × 0,95 = 174,80 | 2 × 174,80 = 349,60 | 283.590,33 × 0,00045 + 287.204,69 × 0,0004 = **242,4975** | 0,693643 | 0,0000 | 0 (cadangan kosong) | 0 |
| penyosohan atau penggilingan roller | 23 × 8 × 2 × 0,94 = 345,92 | 2 × 345,92 = 691,84 | 221.200,46 × 0,0008 + 287.204,69 × 0,0009 = **435,4446** | 0,629401 | 0,0000 | 0 (cadangan kosong) | 0 |
| sortasi dan grading | 23 × 8 × 1 × 0,96 = 176,64 | 2 × 176,64 = 353,28 | 194.656,41 × 0,0004 + 218.275,56 × 0,0002 = **121,5177** | 0,34397 | 0,0000 | 0 (cadangan kosong) | 0 |
| pengemasan | 23 × 8 × 2 × 0,97 = 356,96 | 2 × 356,96 = 713,92 | 167.404,51 × 0,0005 + 217.184,18 × 0,0003 = **148,8575** | 0,208507 | 0,0000 | 0 (cadangan kosong) | 0 |

Utilisasi penentu = **0,862065**; faktor serap = min(1; 0,862065 ÷ 0,8) = **1**.

| Produk | Jam mesin (5 tahap) | Jam orang (5 tahap) |
|---|---|---|
| beras sosoh kemasan | 204,6528 + 127,6157 + 176,9604 + 77,8626 + 83,7023 = **670,7937** | 438,5418 + 283,5903 + 265,4406 + 233,5877 + 334,8090 = **1.555,9693** |
| tepung terigu kemasan | 87,2079 + 114,8819 + 258,4842 + 43,6551 + 65,1553 = **569,3844** | 174,4158 + 229,7637 + 344,6456 + 87,3102 + 325,7763 = **1.161,9117** |
| Jumlah | 1.240,1780 | 2.717,8810 |

Jam orang per tahap: pembersihan dan pengeringan 612,9576; pecah kulit atau tempering 513,3541; penyosohan atau penggilingan roller 610,0862; sortasi dan grading 320,8979; pengemasan 660,5853.

### 4.3 Produk ikutan (K-23a, K-23b, K-15)
- **menir** (tahap penyosohan atau penggilingan roller): terbentuk = 221.200,46 × 0,02 = **4.424,0092** kg; NRV = 7.000 × (1 − 0,05) = 6.650,00; nilai masuk = 29.419.661,33. Target stok = terbentuk bulan berikut 5.412,3366 × 5 ÷ 28 = 966,4887; terjual = 713,5499 + 4.424,0092 − 966,4887 = **4.171,0704** kg; rata-rata = (4.745.106,67 + 29.419.661,33) ÷ (713,5499 + 4.424,0092) = 6.650,000000; beban pokok = **27.737.618,28**; saldo akhir 966,4887 kg, **6.427.149,72**. Penjualan = 4.171,0704 × 7.000 = **29.197.492,92**; beban olah dan jual = × 0,05 = 1.459.874,65.
- **dedak** (tahap penyosohan atau penggilingan roller): terbentuk = 221.200,46 × 0,09 = **19.908,0415** kg; NRV = 3.600 × (1 − 0,08) = 3.312,00; nilai masuk = 65.935.433,46. Target stok = terbentuk bulan berikut 24.355,5147 × 7 ÷ 28 = 6.088,8787; terjual = 4.495,3642 + 19.908,0415 − 6.088,8787 = **18.314,5270** kg; rata-rata = (14.872.645,52 + 65.935.433,46) ÷ (4.495,3642 + 19.908,0415) = 3.311,344323; beban pokok = **60.645.705,11**; saldo akhir 6.088,8787 kg, **20.162.373,87**. Penjualan = 18.314,5270 × 3.600 = **65.932.297,30**; beban olah dan jual = × 0,08 = 5.274.583,78.
- **sekam** (tahap pecah kulit atau tempering): terbentuk = 283.590,33 × 0,2 = **56.718,0670** kg; NRV = 300 × (1 − 0,2) = 240,00; nilai masuk = 13.612.336,07. Target stok = terbentuk bulan berikut 69.388,9309 × 3 ÷ 28 = 7.434,5283; terjual = 5.488,8452 + 56.718,0670 − 7.434,5283 = **54.772,3838** kg; rata-rata = (1.317.322,85 + 13.612.336,07) ÷ (5.488,8452 + 56.718,0670) = 240,000000; beban pokok = **13.145.372,12**; saldo akhir 7.434,5283 kg, **1.784.286,79**. Penjualan = 54.772,3838 × 300 = **16.431.715,15**; beban olah dan jual = × 0,2 = 3.286.343,03.
- **beras patah** (tahap sortasi dan grading): terbentuk = 194.656,41 × 0,13 = **25.305,3328** kg; NRV = 9.800 × (1 − 0,05) = 9.310,00; nilai masuk = 235.592.647,95. Target stok = terbentuk bulan berikut 30.958,5654 × 5 ÷ 28 = 5.528,3153; terjual = 4.081,5053 + 25.305,3328 − 5.528,3153 = **23.858,5228** kg; rata-rata = (37.990.974,12 + 235.592.647,95) ÷ (4.081,5053 + 25.305,3328) = 9.309,733212; beban pokok = **222.116.481,97**; saldo akhir 5.528,3153 kg, **51.467.140,10**. Penjualan = 23.858,5228 × 9.800 = **233.813.523,31**; beban olah dan jual = × 0,05 = 11.690.676,17.
- **bran dan pollard** (tahap penyosohan atau penggilingan roller): terbentuk = 287.204,69 × 0,235 = **67.493,1015** kg; NRV = 3.300 × (1 − 0,06) = 3.102,00; nilai masuk = 209.363.600,83. Target stok = terbentuk bulan berikut 84.643,8583 × 7 ÷ 28 = 21.160,9646; terjual = 15.240,3778 + 67.493,1015 − 21.160,9646 = **61.572,5147** kg; rata-rata = (47.268.198,75 + 209.363.600,83) ÷ (15.240,3778 + 67.493,1015) = 3.101,909915; beban pokok = **190.992.393,76**; saldo akhir 21.160,9646 kg, **65.639.405,82**. Penjualan = 61.572,5147 × 3.300 = **203.189.298,43**; beban olah dan jual = × 0,06 = 12.191.357,91.
- Kredit produk ikutan **beras sosoh kemasan** = 4.424,0092 × 6.650,00 + 19.908,0415 × 3.312,00 + 56.718,0670 × 240,00 + 25.305,3328 × 9.310,00 = **344.560.078,81**.
- Kredit produk ikutan **tepung terigu kemasan** = 67.493,1015 × 3.102,00 = **209.363.600,83**.

### 4.4 Bahan (K-24..K-27)
- **beras sosoh kemasan**: gabah = 292.361,1699; kemasan = 33.512,5819 (kemasan = 165.903,8710 × 0,202 sak per kg).
- **tepung terigu kemasan**: gandum = 290.693,0032; kemasan = 8.669,8714 (kemasan = 215.668,4424 × 0,0402 sak per kg).
| Bahan | Pemakaian | Target stok akhir | Stok awal | Pembelian (satuan) | Harga bersih | Pembelian (Rp) | Rata-rata | Pemakaian (Rp) | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| gabah | 292.361,1699 | 363.292,8319 × 20 ÷ 28 = 259.494,8799 | 188.620,1096 | 292.361,1699 + 259.494,8799 − 188.620,1096 = 363.235,9402 | 7.731,9588 | **2.808.525.310,98** | (1.411.243.822,61 + 2.808.525.310,98) ÷ (188.620,1096 + 363.235,9402) = 7.646,503350 | 2.235.540.664,96 | **1.984.228.468,63** |
| gandum | 290.693,0032 | 364.561,3674 × 25 ÷ 28 = 325.501,2209 | 234.429,8413 | 290.693,0032 + 325.501,2209 − 234.429,8413 = 381.764,3828 | 5.376,8844 | **2.052.702.963,03** | (1.262.332.068,08 + 2.052.702.963,03) ÷ (234.429,8413 + 381.764,3828) = 5.379,854113 | 1.563.885.949,01 | **1.751.149.082,09** |
| kemasan | 42.182,4533 | 51.872,3043 × 30 ÷ 28 = 55.577,4688 | 40.821,7290 | 42.182,4533 + 55.577,4688 − 40.821,7290 = 56.938,1932 | 1.800,0000 | **102.488.747,67** | (73.479.112,23 + 102.488.747,67) ÷ (40.821,7290 + 56.938,1932) = 1.800,000000 | 75.928.415,98 | **100.039.443,93** |

### 4.5 Energi proses (K-28), indeks inflasi 1,010025
- **beras sosoh kemasan**: 292.361,17 × 0,008 × 1.450 × 1,010025 [listrik, pembersihan dan pengeringan] = 3.425.388,25 + 292.361,17 × 0,04 × 2.500 × 1,010025 [bahan bakar pengering, pembersihan dan pengeringan] = 29.529.209,06 + 283.590,33 × 0,015 × 1.450 × 1,010025 [listrik, pecah kulit atau tempering] = 6.229.924,88 + 221.200,46 × 0,03 × 1.450 × 1,010025 [listrik, penyosohan atau penggilingan roller] = 9.718.682,82 + 194.656,41 × 0,006 × 1.450 × 1,010025 [listrik, sortasi dan grading] = 1.710.488,18 + 167.404,51 × 0,004 × 1.450 × 1,010025 [listrik, pengemasan] = 980.679,89; jumlah **51.594.373,08**.
- **tepung terigu kemasan**: 290.693,00 × 0,006 × 1.450 × 1,010025 [listrik, pembersihan dan pengeringan] = 2.554.382,65 + 287.204,69 × 0,01 × 1.450 × 1,010025 [listrik, pecah kulit atau tempering] = 4.206.216,76 + 287.204,69 × 0,05 × 1.450 × 1,010025 [listrik, penyosohan atau penggilingan roller] = 21.031.083,78 + 218.275,56 × 0,004 × 1.450 × 1,010025 [listrik, sortasi dan grading] = 1.278.689,89 + 217.184,18 × 0,003 × 1.450 × 1,010025 [listrik, pengemasan] = 954.222,33; jumlah **30.024.595,41**.

### 4.6 SDM (K-51..K-58), indeks upah 1,05
Upah harian = jam orang tahap JAM (612,9576 + 320,8979) × 21.000 × 1,05 = 20.591.513,08; borongan = kg keluar pengemasan 381.572,3134 × 45 × 1,05 = 18.029.291,81; upah variabel engine (tanpa shift) = **38.620.804,89**; ditambah biaya shift tambahan 0,00 = upah harian dan borongan lapis umum **38.620.804,89**.

| Kelompok | Dasar upah per orang | Gaji bulanan | Upah harian, borongan, shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir | THR dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.305.000 | 20 × 4.305.000 × 1,1 = 94.710.000 | 38.620.804,89 | 7.175.000,00 | 7.175.000,00 | 8.816.640,00 | **156.497.444,89** | 23.809.072,30 | 3.148.800,00 | 69.350.000,00 | 0,00 | 14.350.000,00 |
| TIDAK_LANGSUNG | 3.990.000 | 6 × 3.990.000 × 1,05 = 25.137.000 | 0,00 | 1.995.000,00 | 1.995.000,00 | 2.451.456,00 | **31.578.456,00** | 4.488.750,00 | 875.520,00 | 18.990.000,00 | 0,00 | 3.990.000,00 |
| STAF_PABRIK | 8.400.000 | 4 × 8.400.000 × 1 = 33.600.000 | 0,00 | 2.800.000,00 | 2.800.000,00 | 3.440.640,00 | **42.640.640,00** | 6.000.000,00 | 1.228.800,00 | 29.600.000,00 | 0,00 | 5.600.000,00 |
| JUAL | 6.300.000 | 5 × 6.300.000 × 1 = 31.500.000 | 0,00 | 2.625.000,00 | 2.625.000,00 | 3.225.600,00 | **39.975.600,00** | 5.625.000,00 | 1.152.000,00 | 27.250.000,00 | 0,00 | 5.250.000,00 |
| UMUM | 10.500.000 | 5 × 10.500.000 × 1 = 52.500.000 | 0,00 | 4.375.000,00 | 4.375.000,00 | 5.326.000,00 | **66.576.000,00** | 9.375.000,00 | 1.902.142,86 | 45.750.000,00 | 0,00 | 8.750.000,00 |

BPJS = orang × (min(dasar; 12 jt) × 4% + dasar × (3,7% + 0,24% + 0,3%) + min(dasar; 10 jt) × 2%). Utang gaji = (gaji + upah harian, borongan, shift) × 5 ÷ 28; utang BPJS = BPJS × 10 ÷ 28.

### 4.7 Aset tetap, sewa, dibayar di muka (K-60..K-65)
| Aset | Harga awal | Capex | Pindah dari AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|---|---|
| lini penggilingan | 4.500.000.000 | 0 | 0 | 37.500.000,00 | 4.500.000.000 | 1.575.000.000,00 | 0 | 0,00 |
| pengering gabah baru | 0 | 200.000.000 | 500.000.000 | 4.687.500,00 | 500.000.000 | 4.687.500,00 | 0 | 0,00 |
| truk distribusi | 600.000.000 | 0 | 0 | 5.416.666,67 | 600.000.000 | 260.833.333,33 | 0 | 0,00 |
| peralatan kantor | 80.000.000 | 0 | 0 | 2.222.222,22 | 80.000.000 | 44.444.444,44 | 0 | 0,00 |

Sewa gudang gabah sewaan: liabilitas awal 0,00; penambahan 643.674.633,91 (nilai kini anuitas di muka 24 × 30.000.000, 1% per bulan); bunga 0,00; bayar 30.000.000; liabilitas akhir **613.674.633,91**; penyusutan hak guna 26.819.776,41; aset hak guna **616.854.857,49**; porsi pokok 30.000.000,00.
Dibayar di muka: 33.000.000,00 + 0 − amortisasi 3.000.000,00 (saldo pembuka 1.000.000,00) = **30.000.000,00**.

### 4.8 Pool overhead, tarif pool, faktor serap, alokasi (K-29..K-32)
| Pool (bagian dasar) | Nilai | Porsi variabel | Variabel | Tetap | Tetap terserap | Menganggur | Alokasi beras sosoh kemasan | Alokasi tepung terigu kemasan |
|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 31.578.456,00 | 20% | 6.315.691,20 | 25.262.764,80 | 25.262.764,80 | 0,00 | 18.078.462,27 | 13.499.993,73 |
| staf pabrik | 42.640.640,00 | 0% | 0,00 | 42.640.640,00 | 42.640.640,00 | 0,00 | 24.411.491,23 | 18.229.148,77 |
| penyusutan pabrik | 69.007.276,41 | 0% | 0,00 | 69.007.276,41 | 69.007.276,41 | 0,00 | 37.324.998,94 | 31.682.277,47 |
| listrik pabrik | 15.150.375,00 | 60% | 9.090.225,00 | 6.060.150,00 | 6.060.150,00 | 0,00 | 8.194.610,20 | 6.955.764,80 |
| air dan utilitas | 3.030.075,00 | 50% | 1.515.037,50 | 1.515.037,50 | 1.515.037,50 | 0,00 | 1.638.922,04 | 1.391.152,96 |
| pemeliharaan mesin | 12.120.300,00 | 40% | 4.848.120,00 | 7.272.180,00 | 7.272.180,00 | 0,00 | 6.555.688,16 | 5.564.611,84 |
| pemeliharaan bangunan | 4.040.100,00 | 0% | 0,00 | 4.040.100,00 | 4.040.100,00 | 0,00 | 2.203.690,91 | 1.836.409,09 |
| rumah tangga pabrik | 3.030.075,00 | 0% | 0,00 | 3.030.075,00 | 3.030.075,00 | 0,00 | 1.734.698,38 | 1.295.376,62 |
| mutu dan sanitasi | 6.060.150,00 | 30% | 1.818.045,00 | 4.242.105,00 | 4.242.105,00 | 0,00 | 2.634.893,33 | 3.425.256,67 |
| asuransi pabrik | 2.525.062,50 | 0% | 0,00 | 2.525.062,50 | 2.525.062,50 | 0,00 | 1.365.768,37 | 1.159.294,13 |
| **Jumlah** | 189.182.509,91 |  | 23.587.118,70 | 165.595.391,21 | 165.595.391,21 | **0,00** | **104.143.223,82** | **85.039.286,09** |

Penyusutan pabrik = aset PABRIK 42.187.500,00 + hak guna 26.819.776,41. Basis: jam orang 1.555,9693 / 1.161,9117; jam mesin 670,7937 / 569,3844; luas 600,0000 / 500,0000; kg jadi 165.903,8710 / 215.668,4424 (beras / tepung).

Bagian mengikuti kegiatan (K-29a): listrik pabrik = 25.000 × 1.240,1780 × 1,010025 = **31.315.270,05**; air dan utilitas = 2.000 × 1.240,1780 × 1,010025 = **2.505.221,60**; pemeliharaan mesin = 15.000 × 1.240,1780 × 1,010025 = **18.789.162,03**; jumlah 52.609.653,69. Per produk: beras sosoh kemasan = × 670,7937 ÷ 1.240,1780 = **28.455.771,19**; tepung terigu kemasan = × 569,3844 ÷ 1.240,1780 = **24.153.882,49**.
Overhead pabrik tunai (pool 4–10, dasar + mengikuti kegiatan) = **98.565.791,19**.

### 4.9 Biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)
- **beras sosoh kemasan**: bahan = 292.361,1699 × 7.646,503350 + 33.512,5819 × 1.800,000000 = 2.295.863.312,45; upah langsung = 156.497.444,89 × 1.555,9693 ÷ 2.717,8810 = 89.593.777,27; energi 51.594.373,08; overhead = 104.143.223,82 + 28.455.771,19 = 132.598.995,01; kredit ikutan (344.560.078,81). Biaya produksi = **2.225.090.379,00**. WIP akhir = × 1 ÷ 28 = **79.467.513,54**; selesai = 2.225.090.379,00 + 50.240.801,57 − 79.467.513,54 = 2.195.863.667,03; biaya per kg = (540.894.240,56 + 2.195.863.667,03) ÷ (43.225,8065 + 165.903,8710) = **13.086,415765**; beban pokok = 134.000 × biaya per kg = **1.753.579.712,56**; susut opname = 129,6774 × biaya per kg = **1.697.012,63**; saldo jadi **981.481.182,40**.
- **tepung terigu kemasan**: bahan = 290.693,0032 × 5.379,854113 + 8.669,8714 × 1.800,000000 = 1.579.491.717,51; upah langsung = 156.497.444,89 × 1.161,9117 ÷ 2.717,8810 = 66.903.667,62; energi 30.024.595,41; overhead = 85.039.286,09 + 24.153.882,49 = 109.193.168,59; kredit ikutan (209.363.600,83). Biaya produksi = **1.576.249.548,29**. WIP akhir = × 1 ÷ 28 = **56.294.626,72**; selesai = 1.576.249.548,29 + 44.258.204,88 − 56.294.626,72 = 1.564.213.126,45; biaya per kg = (340.584.761,95 + 1.564.213.126,45) ÷ (47.354,8387 + 215.668,4424) = **7.241,936457**; beban pokok = 183.500 × biaya per kg = **1.328.895.339,80**; susut opname = 94,7097 × biaya per kg = **685.881,47**; saldo jadi **575.216.667,13**.
- Beban pokok penjualan = produk 3.082.475.052,36 + menganggur 0,00 + susut opname 2.382.894,09 + produk ikutan 514.637.571,24 = **3.599.495.517,69**.

### 4.10 Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur = % × (kotor − potongan) | Neto |
|---|---|---|---|---|---|---|
| beras sosoh kemasan | distributor dan grosir | 84.000 × 13.900 = 1.167.600.000 | 35.028.000,00 | 0,00 | 5.662.860,00 | **1.126.909.140,00** |
| beras sosoh kemasan | industri pengguna | 29.000 × 14.200 = 411.800.000 | 4.118.000,00 | 0,00 | 0,00 | **407.682.000,00** |
| beras sosoh kemasan | ritel modern | 21.000 × 15.800 = 331.800.000 | 26.544.000,00 | 1.659.000,00 | 3.052.560,00 | **300.544.440,00** |
| tepung terigu kemasan | distributor dan grosir | 78.000 × 9.300 = 725.400.000 | 21.762.000,00 | 0,00 | 3.518.190,00 | **700.119.810,00** |
| tepung terigu kemasan | industri pengguna | 95.000 × 9.000 = 855.000.000 | 8.550.000,00 | 0,00 | 0,00 | **846.450.000,00** |
| tepung terigu kemasan | ritel modern | 10.500 × 11.200 = 117.600.000 | 9.408.000,00 | 588.000,00 | 1.081.920,00 | **106.522.080,00** |

Neto per kanal: distributor dan grosir 1.827.028.950,00; industri pengguna 1.254.132.000,00; ritel modern 407.066.520,00. Penjualan produk ikutan 548.564.327,12. **Pendapatan bersih = 4.036.791.797,12**.

### 4.11 Beban penjualan (K-40..K-44, K-90)
- Pengiriman = 162.000 × 180 + 124.000 × 120 + 31.500 × 350 = 55.065.000,00. Komisi = 18.270.289,50. Promosi = 12.000.000 × 1,010025 = 12.120.300,00. Listing 12.000.000.
- Piutang: distributor dan grosir = 1.827.028.950,00 × (1 + 0,4 × 0,11) × 21 ÷ 28 = 1.430.563.667,85; industri pengguna = 1.254.132.000,00 × (1 + 0,65 × 0,11) × 30 ÷ 28 = 1.439.788.326,43; ritel modern = 407.066.520,00 × (1 + 0,3 × 0,11) × 45 ÷ 28 = 675.803.113,65. Beban kerugian piutang = 39.235.353,85 − 49.754.040,22 = -10.518.686,37.
- SDM JUAL 39.975.600,00; penyusutan JUAL 5.416.666,67; olah dan jual produk ikutan 33.902.835,53. **Beban penjualan = 166.232.005,32**.

### 4.12 Beban umum, lain-lain, keuangan, pajak
- Beban umum tunai = 20.500.000 × 1,010025 = 20.705.512,50; SDM UMUM 66.576.000,00; penyusutan UMUM 2.222.222,22; imbalan 5.000.000; amortisasi dibayar di muka 3.000.000,00. **Beban umum = 97.503.734,72**.
- Lain-lain = laba pelepasan 0,00 + input 2.000.000 = **2.000.000,00**. Laba usaha = **175.560.539,38**; penyusutan total 76.646.165,30; EBITDA **252.206.704,69**.
- Bunga: kredit investasi 2.460.000.000,00 × 12% ÷ 12 = 24.600.000,00; rekening koran 0,00 × 15% ÷ 12 = 0,00; bunga sewa 0,00; pendapatan bunga 500.000. Beban keuangan bersih = **24.100.000,00**.
- Laba sebelum pajak = **151.460.539,38**. PKP kumulatif = 505.186.718,36; PPh tahun berjalan = × 22% = **111.141.078,04**; beban pajak kini = **34.201.318,66**. Laba bersih = **117.259.220,72**. Utang PPh = 36.939.759,37 + 34.201.318,66 − 40.000.000 = **31.141.078,04**.

### 4.13 PPN (K-80..K-82)
- PPN keluaran = (1.827.028.950,00 × 0,4 + 1.254.132.000,00 × 0,65 + 407.066.520,00 × 0,3 + 548.564.327,12) × 0,11 = **243.834.982,94**.
- Dasar non-bahan = umum 20.705.512,50 + overhead 98.565.791,19 + energi 81.618.968,48 + kirim 55.065.000,00 + promosi 12.120.300,00 + listing 12.000.000 + olah ikutan 33.902.835,53 = **313.978.407,70**.
- PPN masukan = (bahan 4.963.717.021,68 + 313.978.407,70 + capex 200.000.000) × 0,11 × 0,45 = **271.145.923,75**. Setoran = 162.548.267,02. Saldo PPN = 162.548.267,02 + 243.834.982,94 − 271.145.923,75 − 162.548.267,02 = **-27.310.940,81**.

### 4.14 Modal kerja (K-90..K-96)
- Utang bahan = 4.963.717.021,68 × 1,0495 × 20 ÷ 28 = 3.721.015.010,18. Utang lain = 313.978.407,70 × 1,0495 × 20 ÷ 28 = 235.371.670,63. Akrual = (20.705.512,50 + 98.565.791,19 + 81.618.968,48) × 5 ÷ 28 = 35.873.262,89. Imbalan = 305.000.000 + 5.000.000 − 6.000.000 = 304.000.000.
- Persediaan = bahan 3.835.416.994,64 + WIP 135.762.140,26 + jadi 1.556.697.849,53 + ikutan 145.480.356,31 = 5.673.357.340,75.
- Aset modal kerja = piutang 3.546.155.107,93 − cadangan 39.235.353,85 + persediaan + dibayar di muka 30.000.000,00 = **9.210.277.094,82**.
- Liabilitas modal kerja = 3.721.015.010,18 + 235.371.670,63 + 35.873.262,89 + THR 190.940.000,00 + gaji 49.297.822,30 + BPJS 8.307.262,86 + bonus 37.940.000,00 + imbalan 304.000.000 + PPh (bertanda) 31.141.078,04 + PPN (bertanda) -27.310.940,81 = **4.586.575.166,09**.

### 4.15 Arus kas dan rekening koran (K-103, K-71)
- Operasi = 117.259.220,72 + penyusutan 76.646.165,30 − laba pelepasan 0,00 − (9.210.277.094,82 − 8.305.469.223,70) + (4.586.575.166,09 − 2.576.764.201,94) = **1.298.908.479,04**.
- Investasi = 0 − 200.000.000 = **-200.000.000,00**. Pendanaan sebelum rekening koran = − angsuran 40.000.000 − pokok sewa 30.000.000,00 − dividen 0 = **-70.000.000,00**.
- Kas sebelum rekening koran = 1.517.450.286,73 + 1.298.908.479,04 + -200.000.000,00 + -70.000.000,00 = 2.546.358.765,77; kas minimum 600.000.000; lunasi 0,00 (saldo bulan lalu 0,00). Pendanaan = **-70.000.000,00**; arus kas bersih **1.028.908.479,04**; kas akhir **2.546.358.765,77**. Metode langsung: 2.546.358.765,77 (selisih 0,00).

### 4.16 Neraca (K-102)
- Aset = kas 2.546.358.765,77 + modal kerja 9.210.277.094,82 + aset tetap neto (5.680.000.000 − 1.884.965.277,78) + AdP 0 + hak guna 616.854.857,49 = **16.168.525.440,31**.
- Liabilitas = modal kerja 4.586.575.166,09 + pinjaman 2.420.000.000,00 + sewa 613.674.633,91 = **7.620.249.799,99**.
- Ekuitas = modal 3.000.000.000 + saldo laba (5.431.016.419,60 + 117.259.220,72 − 0 = 5.548.275.640,32) = **8.548.275.640,32**. Selisih = 0,00.

## 5. Hitungan tangan Maret 2027 (2027-03, 31 hari)

### 5.1 Rencana barang jadi dan alur massa (K-23, K-21)
- **beras sosoh kemasan**: jual 210.000; target stok = jual bulan itu sendiri (K-03) 210.000 × 10 ÷ 31 = 67.741,9355; dihapus = 75.000,0000 × 0,003 = 225,0000; produksi = 210.000 + 67.741,9355 + 225,0000 − 75.000,0000 = **202.966,9355**; stok akhir = 67.741,9355.
- **tepung terigu kemasan**: jual 278.000; target stok = jual bulan itu sendiri (K-03) 278.000 × 8 ÷ 31 = 71.741,9355; dihapus = 79.428,5714 × 0,002 = 158,8571; produksi = 278.000 + 71.741,9355 + 158,8571 − 79.428,5714 = **270.472,2212**; stok akhir = 71.741,9355.

| Produk | Tahap | Kg masuk = keluar ÷ rendemen | Keluar bagus | Produk ikutan | Susut tak terpakai |
|---|---|---|---|---|---|
| beras sosoh kemasan | pembersihan dan pengeringan | 346.944,6545 ÷ 0,955 = **363.292,8319** | 346.944,6545 | 0,0000 | 16.348,1774 |
| beras sosoh kemasan | pecah kulit atau tempering | 270.616,8305 ÷ 0,78 = **346.944,6545** | 270.616,8305 | 69.388,9309 | 6.938,8931 |
| beras sosoh kemasan | penyosohan atau penggilingan roller | 238.142,8108 ÷ 0,88 = **270.616,8305** | 238.142,8108 | 29.767,8514 | 2.706,1683 |
| beras sosoh kemasan | sortasi dan grading | 204.802,8173 ÷ 0,86 = **238.142,8108** | 204.802,8173 | 30.958,5654 | 2.381,4281 |
| beras sosoh kemasan | pengemasan | 202.966,9355 ÷ 0,991035857 = **204.802,8173** | 202.966,9355 | 0,0000 | 1.835,8818 |
| tepung terigu kemasan | pembersihan dan pengeringan | 360.186,6310 ÷ 0,988 = **364.561,3674** | 360.186,6310 | 0,0000 | 4.374,7364 |
| tepung terigu kemasan | pecah kulit atau tempering | 360.186,6310 ÷ 1 = **360.186,6310** | 360.186,6310 | 0,0000 | 0,0000 |
| tepung terigu kemasan | penyosohan atau penggilingan roller | 273.741,8396 ÷ 0,76 = **360.186,6310** | 273.741,8396 | 84.643,8583 | 1.800,9332 |
| tepung terigu kemasan | sortasi dan grading | 272.373,1304 ÷ 0,995 = **273.741,8396** | 272.373,1304 | 0,0000 | 1.368,7092 |
| tepung terigu kemasan | pengemasan | 270.472,2212 ÷ 0,993020937 = **272.373,1304** | 270.472,2212 | 0,0000 | 1.900,9092 |

### 5.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
| Tahap | Jam per shift | Jam tersedia shift dasar | Jam mesin dibutuhkan | Utilisasi | Kekurangan jam | Shift dibuka | Biaya shift |
|---|---|---|---|---|---|---|---|
| pembersihan dan pengeringan | 26 × 8 × 1 × 0,92 = 191,36 | 2 × 191,36 = 382,72 | 363.292,83 × 0,00095 + 364.561,37 × 0,0003 = **454,4966** | 1,187543 | 71,7766 | min(1; bulat ke atas 0,375087) = **1** | 1 × 18.000.000 × 1,05 = 18.900.000,00 |
| pecah kulit atau tempering | 26 × 8 × 1 × 0,95 = 197,60 | 2 × 197,60 = 395,20 | 346.944,65 × 0,00045 + 360.186,63 × 0,0004 = **300,1997** | 0,759615 | 0,0000 | 0 (cadangan kosong) | 0 |
| penyosohan atau penggilingan roller | 26 × 8 × 2 × 0,94 = 391,04 | 2 × 391,04 = 782,08 | 270.616,83 × 0,0008 + 360.186,63 × 0,0009 = **540,6614** | 0,691312 | 0,0000 | 0 (cadangan kosong) | 0 |
| sortasi dan grading | 26 × 8 × 1 × 0,96 = 199,68 | 2 × 199,68 = 399,36 | 238.142,81 × 0,0004 + 273.741,84 × 0,0002 = **150,0055** | 0,375615 | 0,0000 | 0 (cadangan kosong) | 0 |
| pengemasan | 26 × 8 × 2 × 0,97 = 403,52 | 2 × 403,52 = 807,04 | 204.802,82 × 0,0005 + 272.373,13 × 0,0003 = **184,1133** | 0,228134 | 0,0000 | 0 (cadangan kosong) | 0 |

Utilisasi penentu = **1,187543**; faktor serap = min(1; 1,187543 ÷ 0,8) = **1**.

| Produk | Jam mesin (5 tahap) | Jam orang (5 tahap) |
|---|---|---|
| beras sosoh kemasan | 345,1282 + 156,1251 + 216,4935 + 95,2571 + 102,4014 = **915,4053** | 544,9392 + 346,9447 + 324,7402 + 285,7714 + 409,6056 = **1.912,0011** |
| tepung terigu kemasan | 109,3684 + 144,0747 + 324,1680 + 54,7484 + 81,7119 = **714,0713** | 218,7368 + 288,1493 + 432,2240 + 109,4967 + 408,5597 = **1.457,1665** |
| Jumlah | 1.629,4766 | 3.369,1676 |

Jam orang per tahap: pembersihan dan pengeringan 763,6761; pecah kulit atau tempering 635,0940; penyosohan atau penggilingan roller 756,9642; sortasi dan grading 395,2681; pengemasan 818,1653.

### 5.3 Produk ikutan (K-23a, K-23b, K-15)
- **menir** (tahap penyosohan atau penggilingan roller): terbentuk = 270.616,83 × 0,02 = **5.412,3366** kg; NRV = 6.800 × (1 − 0,05) = 6.460,00; nilai masuk = 34.963.694,50. Target stok = terbentuk bulan itu sendiri (K-03) 5.412,3366 × 5 ÷ 31 = 872,9575; terjual = 966,4887 + 5.412,3366 − 872,9575 = **5.505,8678** kg; rata-rata = (6.427.149,72 + 34.963.694,50) ÷ (966,4887 + 5.412,3366) = 6.488,787879; beban pokok = **35.726.408,06**; saldo akhir 872,9575 kg, **5.664.436,16**. Penjualan = 5.505,8678 × 6.800 = **37.439.900,85**; beban olah dan jual = × 0,05 = 1.871.995,04.
- **dedak** (tahap penyosohan atau penggilingan roller): terbentuk = 270.616,83 × 0,09 = **24.355,5147** kg; NRV = 3.200 × (1 − 0,08) = 2.944,00; nilai masuk = 71.702.635,41. Target stok = terbentuk bulan itu sendiri (K-03) 24.355,5147 × 7 ÷ 31 = 5.499,6324; terjual = 6.088,8787 + 24.355,5147 − 5.499,6324 = **24.944,7611** kg; rata-rata = (20.162.373,87 + 71.702.635,41) ÷ (6.088,8787 + 24.355,5147) = 3.017,468865; beban pokok = **75.270.039,86**; saldo akhir 5.499,6324 kg, **16.594.969,42**. Penjualan = 24.944,7611 × 3.200 = **79.823.235,42**; beban olah dan jual = × 0,08 = 6.385.858,83.
- **sekam** (tahap pecah kulit atau tempering): terbentuk = 346.944,65 × 0,2 = **69.388,9309** kg; NRV = 300 × (1 − 0,2) = 240,00; nilai masuk = 16.653.343,41. Target stok = terbentuk bulan itu sendiri (K-03) 69.388,9309 × 3 ÷ 31 = 6.715,0578; terjual = 7.434,5283 + 69.388,9309 − 6.715,0578 = **70.108,4014** kg; rata-rata = (1.784.286,79 + 16.653.343,41) ÷ (7.434,5283 + 69.388,9309) = 240,000000; beban pokok = **16.826.016,33**; saldo akhir 6.715,0578 kg, **1.611.613,88**. Penjualan = 70.108,4014 × 300 = **21.032.520,41**; beban olah dan jual = × 0,2 = 4.206.504,08.
- **beras patah** (tahap sortasi dan grading): terbentuk = 238.142,81 × 0,13 = **30.958,5654** kg; NRV = 9.500 × (1 − 0,05) = 9.025,00; nilai masuk = 279.401.052,80. Target stok = terbentuk bulan itu sendiri (K-03) 30.958,5654 × 5 ÷ 31 = 4.993,3170; terjual = 5.528,3153 + 30.958,5654 − 4.993,3170 = **31.493,5637** kg; rata-rata = (51.467.140,10 + 279.401.052,80) ÷ (5.528,3153 + 30.958,5654) = 9.068,141396; beban pokok = **285.588.088,30**; saldo akhir 4.993,3170 kg, **45.280.104,60**. Penjualan = 31.493,5637 × 9.500 = **299.188.854,75**; beban olah dan jual = × 0,05 = 14.959.442,74.
- **bran dan pollard** (tahap penyosohan atau penggilingan roller): terbentuk = 360.186,63 × 0,235 = **84.643,8583** kg; NRV = 3.300 × (1 − 0,06) = 3.102,00; nilai masuk = 262.565.248,42. Target stok = terbentuk bulan itu sendiri (K-03) 84.643,8583 × 7 ÷ 31 = 19.113,1293; terjual = 21.160,9646 + 84.643,8583 − 19.113,1293 = **86.691,6936** kg; rata-rata = (65.639.405,82 + 262.565.248,42) ÷ (21.160,9646 + 84.643,8583) = 3.101,981983; beban pokok = **268.916.071,54**; saldo akhir 19.113,1293 kg, **59.288.582,70**. Penjualan = 86.691,6936 × 3.300 = **286.082.588,79**; beban olah dan jual = × 0,06 = 17.164.955,33.
- Kredit produk ikutan **beras sosoh kemasan** = 5.412,3366 × 6.460,00 + 24.355,5147 × 2.944,00 + 69.388,9309 × 240,00 + 30.958,5654 × 9.025,00 = **402.720.726,12**.
- Kredit produk ikutan **tepung terigu kemasan** = 84.643,8583 × 3.102,00 = **262.565.248,42**.

### 5.4 Bahan (K-24..K-27)
- **beras sosoh kemasan**: gabah = 363.292,8319; kemasan = 40.999,3210 (kemasan = 202.966,9355 × 0,202 sak per kg).
- **tepung terigu kemasan**: gandum = 364.561,3674; kemasan = 10.872,9833 (kemasan = 270.472,2212 × 0,0402 sak per kg).
| Bahan | Pemakaian | Target stok akhir | Stok awal | Pembelian (satuan) | Harga bersih | Pembelian (Rp) | Rata-rata | Pemakaian (Rp) | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| gabah | 363.292,8319 | 363.292,8319 × 35 ÷ 31 = 410.169,3263 | 259.494,8799 | 363.292,8319 + 410.169,3263 − 259.494,8799 = 513.967,2783 | 7.021,2766 | **3.608.706.422,24** | (1.984.228.468,63 + 3.608.706.422,24) ÷ (259.494,8799 + 513.967,2783) = 7.231,038818 | 2.626.984.569,95 | **2.965.950.320,91** |
| gandum | 364.561,3674 | 364.561,3674 × 25 ÷ 31 = 294.001,1028 | 325.501,2209 | 364.561,3674 + 294.001,1028 − 325.501,2209 = 333.061,2493 | 5.376,8844 | **1.790.831.842,88** | (1.751.149.082,09 + 1.790.831.842,88) ÷ (325.501,2209 + 333.061,2493) = 5.378,352222 | 1.960.739.440,61 | **1.581.241.484,36** |
| kemasan | 51.872,3043 | 51.872,3043 × 30 ÷ 31 = 50.199,0041 | 55.577,4688 | 51.872,3043 + 50.199,0041 − 55.577,4688 = 46.493,8395 | 1.800,0000 | **83.688.911,16** | (100.039.443,93 + 83.688.911,16) ÷ (55.577,4688 + 46.493,8395) = 1.800,000000 | 93.370.147,67 | **90.358.207,42** |

### 5.5 Energi proses (K-28), indeks inflasi 1,015075125
- **beras sosoh kemasan**: 363.292,83 × 0,008 × 1.450 × 1,015075125 [listrik, pembersihan dan pengeringan] = 4.277.726,39 + 363.292,83 × 0,04 × 2.500 × 1,015075125 [bahan bakar pengering, pembersihan dan pengeringan] = 36.876.951,68 + 346.944,65 × 0,015 × 1.450 × 1,015075125 [listrik, pecah kulit atau tempering] = 7.659.803,82 + 270.616,83 × 0,03 × 1.450 × 1,015075125 [listrik, penyosohan atau penggilingan roller] = 11.949.293,97 + 238.142,81 × 0,006 × 1.450 × 1,015075125 [listrik, sortasi dan grading] = 2.103.075,74 + 204.802,82 × 0,004 × 1.450 × 1,015075125 [listrik, pengemasan] = 1.205.763,42; jumlah **64.072.615,02**.
- **tepung terigu kemasan**: 364.561,37 × 0,006 × 1.450 × 1,015075125 [listrik, pembersihan dan pengeringan] = 3.219.497,43 + 360.186,63 × 0,01 × 1.450 × 1,015075125 [listrik, pecah kulit atau tempering] = 5.301.439,10 + 360.186,63 × 0,05 × 1.450 × 1,015075125 [listrik, penyosohan atau penggilingan roller] = 26.507.195,49 + 273.741,84 × 0,004 × 1.450 × 1,015075125 [listrik, sortasi dan grading] = 1.611.637,49 + 272.373,13 × 0,003 × 1.450 × 1,015075125 [listrik, pengemasan] = 1.202.684,47; jumlah **37.842.453,98**.

### 5.6 SDM (K-51..K-58), indeks upah 1,05
Upah harian = jam orang tahap JAM (763,6761 + 395,2681) × 21.000 × 1,05 = 25.554.719,11; borongan = kg keluar pengemasan 473.439,1567 × 45 × 1,05 = 22.370.000,15; upah variabel engine (tanpa shift) = **47.924.719,26**; ditambah biaya shift tambahan 18.900.000,00 = upah harian dan borongan lapis umum **66.824.719,26**.

| Kelompok | Dasar upah per orang | Gaji bulanan | Upah harian, borongan, shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir | THR dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.305.000 | 20 × 4.305.000 × 1,1 = 94.710.000 | 66.824.719,26 | 7.175.000,00 | 7.175.000,00 | 8.816.640,00 | **184.701.359,26** | 26.053.986,98 | 2.844.077,42 | 0,00 | 76.525.000,00 | 21.525.000,00 |
| TIDAK_LANGSUNG | 3.990.000 | 6 × 3.990.000 × 1,05 = 25.137.000 | 0,00 | 1.995.000,00 | 1.995.000,00 | 2.451.456,00 | **31.578.456,00** | 4.054.354,84 | 790.792,26 | 0,00 | 20.985.000,00 | 5.985.000,00 |
| STAF_PABRIK | 8.400.000 | 4 × 8.400.000 × 1 = 33.600.000 | 0,00 | 2.800.000,00 | 2.800.000,00 | 3.440.640,00 | **42.640.640,00** | 5.419.354,84 | 1.109.883,87 | 0,00 | 32.400.000,00 | 8.400.000,00 |
| JUAL | 6.300.000 | 5 × 6.300.000 × 1 = 31.500.000 | 0,00 | 2.625.000,00 | 2.625.000,00 | 3.225.600,00 | **39.975.600,00** | 5.080.645,16 | 1.040.516,13 | 0,00 | 29.875.000,00 | 7.875.000,00 |
| UMUM | 10.500.000 | 5 × 10.500.000 × 1 = 52.500.000 | 0,00 | 4.375.000,00 | 4.375.000,00 | 5.326.000,00 | **66.576.000,00** | 8.467.741,94 | 1.718.064,52 | 0,00 | 50.125.000,00 | 13.125.000,00 |

BPJS = orang × (min(dasar; 12 jt) × 4% + dasar × (3,7% + 0,24% + 0,3%) + min(dasar; 10 jt) × 2%). Utang gaji = (gaji + upah harian, borongan, shift) × 5 ÷ 31; utang BPJS = BPJS × 10 ÷ 31.

### 5.7 Aset tetap, sewa, dibayar di muka (K-60..K-65)
| Aset | Harga awal | Capex | Pindah dari AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|---|---|
| lini penggilingan | 4.500.000.000 | 0 | 0 | 37.500.000,00 | 4.500.000.000 | 1.612.500.000,00 | 0 | 0,00 |
| pengering gabah baru | 500.000.000 | 0 | 0 | 4.687.500,00 | 500.000.000 | 9.375.000,00 | 0 | 0,00 |
| truk distribusi | 600.000.000 | 0 | 0 | 0,00 | 0 | 0,00 | 0 | -39.166.666,67 |
| peralatan kantor | 80.000.000 | 0 | 0 | 2.222.222,22 | 80.000.000 | 46.666.666,67 | 0 | 0,00 |

Pelepasan truk distribusi: laba = 300.000.000 − (600.000.000 − 260.833.333,33) = -39.166.666,67.
Sewa gudang gabah sewaan: liabilitas awal 613.674.633,91; penambahan 0,00; bunga 6.136.746,34; bayar 30.000.000; liabilitas akhir **589.811.380,25**; penyusutan hak guna 26.819.776,41; aset hak guna **590.035.081,08**; porsi pokok 23.863.253,66.
Dibayar di muka: 30.000.000,00 + 0 − amortisasi 3.000.000,00 (saldo pembuka 1.000.000,00) = **27.000.000,00**.

### 5.8 Pool overhead, tarif pool, faktor serap, alokasi (K-29..K-32)
| Pool (bagian dasar) | Nilai | Porsi variabel | Variabel | Tetap | Tetap terserap | Menganggur | Alokasi beras sosoh kemasan | Alokasi tepung terigu kemasan |
|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 31.578.456,00 | 20% | 6.315.691,20 | 25.262.764,80 | 25.262.764,80 | 0,00 | 17.920.759,55 | 13.657.696,45 |
| staf pabrik | 42.640.640,00 | 0% | 0,00 | 42.640.640,00 | 42.640.640,00 | 0,00 | 24.198.543,99 | 18.442.096,01 |
| penyusutan pabrik | 69.007.276,41 | 0% | 0,00 | 69.007.276,41 | 69.007.276,41 | 0,00 | 38.766.819,09 | 30.240.457,32 |
| listrik pabrik | 15.226.126,88 | 60% | 9.135.676,12 | 6.090.450,75 | 6.090.450,75 | 0,00 | 8.553.714,00 | 6.672.412,88 |
| air dan utilitas | 3.045.225,38 | 50% | 1.522.612,69 | 1.522.612,69 | 1.522.612,69 | 0,00 | 1.710.742,80 | 1.334.482,58 |
| pemeliharaan mesin | 12.180.901,50 | 40% | 4.872.360,60 | 7.308.540,90 | 7.308.540,90 | 0,00 | 6.842.971,20 | 5.337.930,30 |
| pemeliharaan bangunan | 4.060.300,50 | 0% | 0,00 | 4.060.300,50 | 4.060.300,50 | 0,00 | 2.214.709,36 | 1.845.591,14 |
| rumah tangga pabrik | 3.045.225,38 | 0% | 0,00 | 3.045.225,38 | 3.045.225,38 | 0,00 | 1.728.164,03 | 1.317.061,35 |
| mutu dan sanitasi | 6.090.450,75 | 30% | 1.827.135,23 | 4.263.315,53 | 4.263.315,53 | 0,00 | 2.611.022,15 | 3.479.428,60 |
| asuransi pabrik | 2.537.687,81 | 0% | 0,00 | 2.537.687,81 | 2.537.687,81 | 0,00 | 1.425.619,00 | 1.112.068,81 |
| **Jumlah** | 189.412.290,60 |  | 23.673.475,84 | 165.738.814,76 | 165.738.814,76 | **0,00** | **105.973.065,17** | **83.439.225,44** |

Penyusutan pabrik = aset PABRIK 42.187.500,00 + hak guna 26.819.776,41. Basis: jam orang 1.912,0011 / 1.457,1665; jam mesin 915,4053 / 714,0713; luas 600,0000 / 500,0000; kg jadi 202.966,9355 / 270.472,2212 (beras / tepung).

Bagian mengikuti kegiatan (K-29a): listrik pabrik = 25.000 × 1.629,4766 × 1,015075125 = **41.351.029,59**; air dan utilitas = 2.000 × 1.629,4766 × 1,015075125 = **3.308.082,37**; pemeliharaan mesin = 15.000 × 1.629,4766 × 1,015075125 = **24.810.617,75**; jumlah 69.469.729,71. Per produk: beras sosoh kemasan = × 915,4053 ÷ 1.629,4766 = **39.026.615,51**; tepung terigu kemasan = × 714,0713 ÷ 1.629,4766 = **30.443.114,20**.
Overhead pabrik tunai (pool 4–10, dasar + mengikuti kegiatan) = **115.655.647,90**.

### 5.9 Biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)
- **beras sosoh kemasan**: bahan = 363.292,8319 × 7.231,038818 + 40.999,3210 × 1.800,000000 = 2.700.783.347,69; upah langsung = 184.701.359,26 × 1.912,0011 ÷ 3.369,1676 = 104.817.938,16; energi 64.072.615,02; overhead = 105.973.065,17 + 39.026.615,51 = 144.999.680,68; kredit ikutan (402.720.726,12). Biaya produksi = **2.611.952.855,43**. WIP akhir = × 1 ÷ 31 = **84.256.543,72**; selesai = 2.611.952.855,43 + 79.467.513,54 − 84.256.543,72 = 2.607.163.825,24; biaya per kg = (981.481.182,40 + 2.607.163.825,24) ÷ (75.000,0000 + 202.966,9355) = **12.910,330509**; beban pokok = 210.000 × biaya per kg = **2.711.169.406,87**; susut opname = 225,0000 × biaya per kg = **2.904.824,36**; saldo jadi **874.570.776,41**.
- **tepung terigu kemasan**: bahan = 364.561,3674 × 5.378,352222 + 10.872,9833 × 1.800,000000 = 1.980.310.810,53; upah langsung = 184.701.359,26 × 1.457,1665 ÷ 3.369,1676 = 79.883.421,10; energi 37.842.453,98; overhead = 83.439.225,44 + 30.443.114,20 = 113.882.339,63; kredit ikutan (262.565.248,42). Biaya produksi = **1.949.353.776,82**. WIP akhir = × 1 ÷ 31 = **62.882.379,90**; selesai = 1.949.353.776,82 + 56.294.626,72 − 62.882.379,90 = 1.942.766.023,65; biaya per kg = (575.216.667,13 + 1.942.766.023,65) ÷ (79.428,5714 + 270.472,2212) = **7.196,276041**; beban pokok = 278.000 × biaya per kg = **2.000.564.739,45**; susut opname = 158,8571 × biaya per kg = **1.143.179,85**; saldo jadi **516.274.771,47**.
- Beban pokok penjualan = produk 4.711.734.146,32 + menganggur 0,00 + susut opname 4.048.004,22 + produk ikutan 682.326.624,09 = **5.398.108.774,63**.

### 5.10 Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur = % × (kotor − potongan) | Neto |
|---|---|---|---|---|---|---|
| beras sosoh kemasan | distributor dan grosir | 132.000 × 13.900 = 1.834.800.000 | 55.044.000,00 | 0,00 | 8.898.780,00 | **1.770.857.220,00** |
| beras sosoh kemasan | industri pengguna | 44.000 × 14.200 = 624.800.000 | 6.248.000,00 | 0,00 | 0,00 | **618.552.000,00** |
| beras sosoh kemasan | ritel modern | 34.000 × 15.800 = 537.200.000 | 42.976.000,00 | 2.686.000,00 | 4.942.240,00 | **486.595.760,00** |
| tepung terigu kemasan | distributor dan grosir | 121.000 × 9.300 = 1.125.300.000 | 33.759.000,00 | 0,00 | 5.457.705,00 | **1.086.083.295,00** |
| tepung terigu kemasan | industri pengguna | 140.000 × 9.000 = 1.260.000.000 | 12.600.000,00 | 0,00 | 0,00 | **1.247.400.000,00** |
| tepung terigu kemasan | ritel modern | 17.000 × 11.200 = 190.400.000 | 15.232.000,00 | 952.000,00 | 1.751.680,00 | **172.464.320,00** |

Neto per kanal: distributor dan grosir 2.856.940.515,00; industri pengguna 1.865.952.000,00; ritel modern 659.060.080,00. Penjualan produk ikutan 723.567.100,22. **Pendapatan bersih = 6.105.519.695,22**.

### 5.11 Beban penjualan (K-40..K-44, K-90)
- Pengiriman = 253.000 × 180 + 184.000 × 120 + 51.000 × 350 = 85.470.000,00. Komisi = 28.569.405,15. Promosi = 12.000.000 × 1,015075125 = 12.180.901,50. Listing 12.000.000.
- Piutang: distributor dan grosir = 2.856.940.515,00 × (1 + 0,4 × 0,11) × 21 ÷ 31 = 2.020.502.059,71; industri pengguna = 1.865.952.000,00 × (1 + 0,65 × 0,11) × 30 ÷ 31 = 1.934.871.840,00; ritel modern = 659.060.080,00 × (1 + 0,3 × 0,11) × 45 ÷ 31 = 988.271.219,96. Beban kerugian piutang = 54.597.605,40 − 39.235.353,85 = 15.362.251,55.
- SDM JUAL 39.975.600,00; penyusutan JUAL 0,00; olah dan jual produk ikutan 44.588.756,02. **Beban penjualan = 238.146.914,22**.

### 5.12 Beban umum, lain-lain, keuangan, pajak
- Beban umum tunai = 20.500.000 × 1,015075125 = 20.809.040,06; SDM UMUM 66.576.000,00; penyusutan UMUM 2.222.222,22; imbalan 5.000.000; amortisasi dibayar di muka 3.000.000,00. **Beban umum = 97.607.262,28**.
- Lain-lain = laba pelepasan -39.166.666,67 + input 0 = **-39.166.666,67**. Laba usaha = **332.490.077,42**; penyusutan total 71.229.498,63; EBITDA **403.719.576,05**.
- Bunga: kredit investasi 2.420.000.000,00 × 12% ÷ 12 = 24.200.000,00; rekening koran 0,00 × 15% ÷ 12 = 0,00; bunga sewa 6.136.746,34; pendapatan bunga 500.000. Beban keuangan bersih = **29.836.746,34**.
- Laba sebelum pajak = **302.653.331,08**. PKP kumulatif = 811.840.049,44; PPh tahun berjalan = × 22% = **178.604.810,88**; beban pajak kini = **67.463.732,84**. Laba bersih = **235.189.598,24**. Utang PPh = 31.141.078,04 + 67.463.732,84 − 40.000.000 = **58.604.810,88**.

### 5.13 PPN (K-80..K-82)
- PPN keluaran = (2.856.940.515,00 × 0,4 + 1.865.952.000,00 × 0,65 + 659.060.080,00 × 0,3 + 723.567.100,22) × 0,11 = **360.462.314,32**.
- Dasar non-bahan = umum 20.809.040,06 + overhead 115.655.647,90 + energi 101.915.069,00 + kirim 85.470.000,00 + promosi 12.180.901,50 + listing 12.000.000 + olah ikutan 44.588.756,02 = **392.619.414,48**.
- PPN masukan = (bahan 5.483.227.176,27 + 392.619.414,48 + capex 0) × 0,11 × 0,45 = **290.854.406,24**. Setoran = 0,00. Saldo PPN = -27.310.940,81 + 360.462.314,32 − 290.854.406,24 − 0,00 = **42.296.967,27**.

### 5.14 Modal kerja (K-90..K-96)
- Utang bahan = 5.483.227.176,27 × 1,0495 × 20 ÷ 31 = 3.712.675.433,23. Utang lain = 392.619.414,48 × 1,0495 × 20 ÷ 31 = 265.841.339,03. Akrual = (20.809.040,06 + 115.655.647,90 + 101.915.069,00) × 5 ÷ 31 = 38.448.347,90. Imbalan = 304.000.000 + 5.000.000 − 0 = 309.000.000.
- Persediaan = bahan 4.637.550.012,69 + WIP 147.138.923,62 + jadi 1.390.845.547,88 + ikutan 128.439.706,76 = 6.303.974.190,95.
- Aset modal kerja = piutang 4.943.645.119,67 − cadangan 54.597.605,40 + persediaan + dibayar di muka 27.000.000,00 = **11.220.021.705,22**.
- Liabilitas modal kerja = 3.712.675.433,23 + 265.841.339,03 + 38.448.347,90 + THR 0,00 + gaji 49.076.083,75 + BPJS 7.503.334,19 + bonus 56.910.000,00 + imbalan 309.000.000 + PPh (bertanda) 58.604.810,88 + PPN (bertanda) 42.296.967,27 = **4.540.356.316,24**.

### 5.15 Arus kas dan rekening koran (K-103, K-71)
- Operasi = 235.189.598,24 + penyusutan 71.229.498,63 − laba pelepasan -39.166.666,67 − (11.220.021.705,22 − 9.210.277.094,82) + (4.540.356.316,24 − 4.586.575.166,09) = **-1.710.377.696,70**.
- Investasi = 300.000.000 − 0 = **300.000.000,00**. Pendanaan sebelum rekening koran = − angsuran 40.000.000 − pokok sewa 23.863.253,66 − dividen 300.000.000 = **-363.863.253,66**.
- Kas sebelum rekening koran = 2.546.358.765,77 + -1.710.377.696,70 + 300.000.000,00 + -363.863.253,66 = 772.117.815,41; kas minimum 600.000.000; lunasi 0,00 (saldo bulan lalu 0,00). Pendanaan = **-363.863.253,66**; arus kas bersih **-1.774.240.950,36**; kas akhir **772.117.815,41**. Metode langsung: 772.117.815,41 (selisih 0,00).

### 5.16 Neraca (K-102)
- Aset = kas 772.117.815,41 + modal kerja 11.220.021.705,22 + aset tetap neto (5.080.000.000 − 1.668.541.666,67) + AdP 0 + hak guna 590.035.081,08 = **15.993.632.935,05**.
- Liabilitas = modal kerja 4.540.356.316,24 + pinjaman 2.380.000.000,00 + sewa 589.811.380,25 = **7.510.167.696,49**.
- Ekuitas = modal 3.000.000.000 + saldo laba (5.548.275.640,32 + 235.189.598,24 − 300.000.000 = 5.483.465.238,56) = **8.483.465.238,56**. Selisih = 0,00.

## 6. Ringkasan kunci (dibulatkan, sama dengan `kunci.csv`)

| Pos | Label | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|---|
| L1.13.PPH_YTD | PPh badan tahun berjalan | 76.939.759 | 111.141.078 | 178.604.811 |
| L1.13.PPH | Beban PPh badan bulan ini | 76.939.759 | 34.201.319 | 67.463.733 |
| L1.13.PAJAK_TANGGUHAN | Beban (manfaat) pajak tangguhan | 0 | 0 | 0 |
| L1.13.UTANG_PPH | Utang (lebih bayar) PPh badan | 36.939.759 | 31.141.078 | 58.604.811 |
| L1.13.PPH_FINAL | Beban PPh final | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | Utang (dibayar di muka) PPh final | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | PPN keluaran | 309.226.425 | 243.834.983 | 360.462.314 |
| L1.13.DASAR_BELI_LAIN | Pembelian non-bahan kena PPN | 301.243.644 | 313.978.408 | 392.619.414 |
| L1.13.PPN_MASUKAN | PPN masukan | 146.678.158 | 271.145.924 | 290.854.406 |
| L1.13.SETOR_PPN | Setoran PPN | 60.000.000 | 162.548.267 | 0 |
| L1.13.SALDO_PPN | Saldo PPN kurang (lebih) bayar | 162.548.267 | -27.310.941 | 42.296.967 |
| L1.13.OCI_UKUR_ULANG | OCI pengukuran kembali imbalan kerja | 0 | 0 | 0 |
| L1.13.OCI_LINDUNG | OCI lindung nilai arus kas | 0 | 0 | 0 |
| L1.13.OCI | Penghasilan komprehensif lain | 0 | 0 | 0 |
| L1.13.AKUM_OCI | Akumulasi penghasilan komprehensif lain | 0 | 0 | 0 |
| L1.13.MODAL | Modal disetor | 3.000.000.000 | 3.000.000.000 | 3.000.000.000 |
| L1.13.SALDO_LABA | Saldo laba | 5.431.016.420 | 5.548.275.640 | 5.483.465.239 |
| L1.15.PENDAPATAN | Pendapatan bersih | 5.378.764.032 | 4.036.791.797 | 6.105.519.695 |
| L1.15.HPP | Beban pokok penjualan | 4.700.170.961 | 3.599.495.518 | 5.398.108.775 |
| L1.15.LABA_KOTOR | Laba kotor | 678.593.071 | 437.296.279 | 707.410.921 |
| L1.15.BEBAN_JUAL | Beban penjualan | 204.716.170 | 166.232.005 | 238.146.914 |
| L1.15.BEBAN_UMUM | Beban umum dan administrasi | 97.400.722 | 97.503.735 | 97.607.262 |
| L1.15.LAIN | Pendapatan (beban) lain-lain | 0 | 2.000.000 | -39.166.667 |
| L1.15.EBIT | Laba usaha | 376.476.179 | 175.560.539 | 332.490.077 |
| L1.15.PENY_TOTAL | Penyusutan | 45.138.889 | 76.646.165 | 71.229.499 |
| L1.15.EBITDA | Laba usaha sebelum penyusutan (EBITDA) | 421.615.068 | 252.206.705 | 403.719.576 |
| L1.15.KEUANGAN | Beban keuangan bersih | 30.750.000 | 24.100.000 | 29.836.746 |
| L1.15.LSP | Laba sebelum pajak | 345.726.179 | 151.460.539 | 302.653.331 |
| L1.15.LABA_BERSIH | Laba bersih | 268.786.420 | 117.259.221 | 235.189.598 |
| L1.15.LABA_KOMPREHENSIF | Laba komprehensif | 268.786.420 | 117.259.221 | 235.189.598 |
| L1.15.KAS | Kas dan setara kas | 1.517.450.287 | 2.546.358.766 | 772.117.815 |
| L1.15.MK_ASET | Aset modal kerja | 8.305.469.224 | 9.210.277.095 | 11.220.021.705 |
| L1.15.MK_LIAB | Liabilitas modal kerja | 2.576.764.202 | 4.586.575.166 | 4.540.356.316 |
| L1.15.TOTAL_ASET | Jumlah aset | 13.467.780.622 | 16.168.525.440 | 15.993.632.935 |
| L1.15.TOTAL_LIAB | Jumlah liabilitas | 5.036.764.202 | 7.620.249.800 | 7.510.167.696 |
| L1.15.EKUITAS | Ekuitas | 8.431.016.420 | 8.548.275.640 | 8.483.465.239 |
| L1.15.AK_OPERASI | Arus kas operasi | 1.157.450.287 | 1.298.908.479 | -1.710.377.697 |
| L1.15.AK_INVESTASI | Arus kas investasi | -300.000.000 | -200.000.000 | 300.000.000 |
| L1.15.AK_PENDANAAN_DASAR | Arus kas pendanaan sebelum rekening koran | -40.000.000 | -70.000.000 | -363.863.254 |
| L1.15.AK_PENDANAAN | Arus kas pendanaan | -540.000.000 | -70.000.000 | -363.863.254 |
| L1.15.ARUS_KAS_BERSIH | Arus kas bersih | 317.450.287 | 1.028.908.479 | -1.774.240.950 |
| AKUN:KAS | saldo akun TB | 1.517.450.287 | 2.546.358.766 | 772.117.815 |
| AKUN:PIUTANG | saldo akun TB | 4.492.996.004 | 3.546.155.108 | 4.943.645.120 |
| AKUN:CKPN | saldo akun TB | -49.754.040 | -39.235.354 | -54.597.605 |
| AKUN:PREPAID | saldo akun TB | 33.000.000 | 30.000.000 | 27.000.000 |
| AKUN:PERS_BAHAN | saldo akun TB | 2.747.055.003 | 3.835.416.995 | 4.637.550.013 |
| AKUN:PERS_WIP | saldo akun TB | 94.499.006 | 135.762.140 | 147.138.924 |
| AKUN:PERS_JADI | saldo akun TB | 881.479.003 | 1.556.697.850 | 1.390.845.548 |
| AKUN:PERS_IKUTAN | saldo akun TB | 106.194.248 | 145.480.356 | 128.439.707 |
| AKUN:ASET_TETAP | saldo akun TB | 5.180.000.000 | 5.680.000.000 | 5.080.000.000 |
| AKUN:AKUM | saldo akun TB | -1.835.138.889 | -1.884.965.278 | -1.668.541.667 |
| AKUN:ADP | saldo akun TB | 300.000.000 | 0 | 0 |
| AKUN:ROU | saldo akun TB | 0 | 616.854.857 | 590.035.081 |
| AKUN:UTANG_USAHA | saldo akun TB | -1.599.269.724 | -3.721.015.010 | -3.712.675.433 |
| AKUN:UTANG_LAIN | saldo akun TB | -203.971.100 | -235.371.671 | -265.841.339 |
| AKUN:AKRUAL | saldo akun TB | -27.442.898 | -35.873.263 | -38.448.348 |
| AKUN:UTANG_THR | saldo akun TB | -171.970.000 | -190.940.000 | 0 |
| AKUN:UTANG_GAJI | saldo akun TB | -43.149.120 | -49.297.822 | -49.076.084 |
| AKUN:UTANG_BPJS | saldo akun TB | -7.503.334 | -8.307.263 | -7.503.334 |
| AKUN:UTANG_BONUS | saldo akun TB | -18.970.000 | -37.940.000 | -56.910.000 |
| AKUN:LIAB_IMBALAN | saldo akun TB | -305.000.000 | -304.000.000 | -309.000.000 |
| AKUN:LIAB_SEWA | saldo akun TB | 0 | -613.674.634 | -589.811.380 |
| AKUN:UTANG_BANK | saldo akun TB | -2.460.000.000 | -2.420.000.000 | -2.380.000.000 |
| AKUN:PROVISI | saldo akun TB | 0 | 0 | 0 |
| AKUN:UTANG_PPN | saldo akun TB | -309.226.425 | -390.513.141 | -750.975.456 |
| AKUN:PPN_MASUK | saldo akun TB | 146.678.158 | 417.824.082 | 708.678.488 |
| AKUN:UTANG_PPH | saldo akun TB | -76.939.759 | -111.141.078 | -178.604.811 |
| AKUN:PPH25 | saldo akun TB | 40.000.000 | 80.000.000 | 120.000.000 |
| AKUN:MODAL | saldo akun TB | -3.000.000.000 | -3.000.000.000 | -3.000.000.000 |
| AKUN:AKUM_OCI | saldo akun TB | 0 | 0 | 0 |
| AKUN:PENJUALAN | saldo akun TB | -5.071.000.000 | -8.680.200.000 | -14.252.700.000 |
| AKUN:POTONGAN | saldo akun TB | 149.470.000 | 254.880.000 | 420.739.000 |
| AKUN:KLAIM | saldo akun TB | 3.210.000 | 5.457.000 | 9.095.000 |
| AKUN:RETUR | saldo akun TB | 18.957.750 | 32.273.280 | 53.323.685 |
| AKUN:PDPT_SAMPINGAN | saldo akun TB | -479.401.782 | -1.027.966.109 | -1.751.533.209 |
| AKUN:HPP | saldo akun TB | 4.211.519.926 | 7.293.994.978 | 12.005.729.125 |
| AKUN:AFKIR | saldo akun TB | 5.971.265 | 8.354.159 | 12.402.163 |
| AKUN:IDLE | saldo akun TB | 32.887.370 | 32.887.370 | 32.887.370 |
| AKUN:VARIANS | saldo akun TB | 0 | 0 | 0 |
| AKUN:HPP_IKUTAN | saldo akun TB | 449.792.399 | 964.429.970 | 1.646.756.594 |
| AKUN:ENERGI | saldo akun TB | 62.675.801 | 144.294.769 | 246.209.838 |
| AKUN:OVH_LISTRIK | saldo akun TB | 39.563.195 | 86.028.840 | 142.605.996 |
| AKUN:OVH_AIR | saldo akun TB | 4.974.056 | 10.509.352 | 16.862.660 |
| AKUN:OVH_PEML_MESIN | saldo akun TB | 26.752.917 | 57.662.379 | 94.653.898 |
| AKUN:OVH_PEML_BANG | saldo akun TB | 4.020.000 | 8.060.100 | 12.120.401 |
| AKUN:OVH_RT_PABRIK | saldo akun TB | 3.015.000 | 6.045.075 | 9.090.300 |
| AKUN:OVH_MUTU | saldo akun TB | 6.030.000 | 12.090.150 | 18.180.601 |
| AKUN:OVH_ASURANSI_PABRIK | saldo akun TB | 2.512.500 | 5.037.563 | 7.575.250 |
| AKUN:GAJI_POKOK | saldo akun TB | 237.447.000 | 474.894.000 | 712.341.000 |
| AKUN:UPAH_HARIAN | saldo akun TB | 30.077.543 | 68.698.348 | 135.523.067 |
| AKUN:THR | saldo akun TB | 18.970.000 | 37.940.000 | 56.910.000 |
| AKUN:BONUS | saldo akun TB | 18.970.000 | 37.940.000 | 56.910.000 |
| AKUN:BPJS_KES | saldo akun TB | 9.105.600 | 18.211.200 | 27.316.800 |
| AKUN:BPJS_JHT | saldo akun TB | 8.422.680 | 16.845.360 | 25.268.040 |
| AKUN:BPJS_JKK | saldo akun TB | 546.336 | 1.092.672 | 1.639.008 |
| AKUN:BPJS_JKM | saldo akun TB | 682.920 | 1.365.840 | 2.048.760 |
| AKUN:BPJS_JP | saldo akun TB | 4.502.800 | 9.005.600 | 13.508.400 |
| AKUN:IMBALAN | saldo akun TB | 5.000.000 | 10.000.000 | 15.000.000 |
| AKUN:PENY | saldo akun TB | 45.138.889 | 94.965.278 | 139.375.000 |
| AKUN:PENY_ROU | saldo akun TB | 0 | 26.819.776 | 53.639.553 |
| AKUN:KIRIM | saldo akun TB | 77.550.000 | 132.615.000 | 218.085.000 |
| AKUN:KOMISI | saldo akun TB | 25.972.187 | 44.242.476 | 72.811.881 |
| AKUN:PROMOSI | saldo akun TB | 12.060.000 | 24.180.300 | 36.361.202 |
| AKUN:LISTING | saldo akun TB | 12.000.000 | 24.000.000 | 36.000.000 |
| AKUN:CKPN_BEBAN | saldo akun TB | 2.254.040 | -8.264.646 | 7.097.605 |
| AKUN:JUAL_KHUSUS | saldo akun TB | 29.487.676 | 63.390.512 | 107.979.268 |
| AKUN:GA_SEWA_KANTOR | saldo akun TB | 7.035.000 | 14.105.175 | 21.210.701 |
| AKUN:GA_UTIL_KANTOR | saldo akun TB | 0 | 0 | 0 |
| AKUN:GA_KOMUNIKASI | saldo akun TB | 0 | 0 | 0 |
| AKUN:GA_ATK | saldo akun TB | 1.507.500 | 3.022.538 | 4.545.150 |
| AKUN:GA_PERJALANAN | saldo akun TB | 0 | 0 | 0 |
| AKUN:GA_PROFESIONAL | saldo akun TB | 12.060.000 | 24.180.300 | 36.361.202 |
| AKUN:GA_IZIN | saldo akun TB | 0 | 0 | 0 |
| AKUN:GA_ASURANSI | saldo akun TB | 0 | 0 | 0 |
| AKUN:GA_TI | saldo akun TB | 0 | 0 | 0 |
| AKUN:GA_PEML_KANTOR | saldo akun TB | 0 | 0 | 0 |
| AKUN:GA_REPRESENTASI | saldo akun TB | 0 | 0 | 0 |
| AKUN:GA_SUMBANGAN | saldo akun TB | 0 | 0 | 0 |
| AKUN:GA_BANK | saldo akun TB | 0 | 0 | 0 |
| AKUN:GA_LAIN_UMUM | saldo akun TB | 0 | 0 | 0 |
| AKUN:AMORT_PREPAID | saldo akun TB | 3.000.000 | 6.000.000 | 9.000.000 |
| AKUN:JASA_MANAJEMEN | saldo akun TB | 0 | 0 | 0 |
| AKUN:LABA_JUAL_ASET | saldo akun TB | 0 | 0 | 39.166.667 |
| AKUN:LAIN_LAIN | saldo akun TB | 0 | -2.000.000 | -2.000.000 |
| AKUN:PROVISI_BEBAN | saldo akun TB | 0 | 0 | 0 |
| AKUN:PDPT_BUNGA | saldo akun TB | -500.000 | -1.000.000 | -1.500.000 |
| AKUN:BUNGA_BANK | saldo akun TB | 31.250.000 | 55.850.000 | 80.050.000 |
| AKUN:BUNGA_SEWA | saldo akun TB | 0 | 0 | 6.136.746 |
| AKUN:SELISIH_KURS | saldo akun TB | 0 | 0 | 0 |
| AKUN:DERIVATIF_LR | saldo akun TB | 0 | 0 | 0 |
| AKUN:PPH_FINAL | saldo akun TB | 0 | 0 | 0 |
| AKUN:PAJAK_TANGGUHAN | saldo akun TB | 0 | 0 | 0 |
| AKUN:PAJAK_KINI | saldo akun TB | 76.939.759 | 111.141.078 | 178.604.811 |
| AKUN:BIAYA_DISERAP | saldo akun TB | -376.329.376 | -856.237.953 | -1.401.736.402 |

## 7. Pemeriksaan sendiri

- 167 identitas diperiksa dengan pecahan penuh; yang tidak nol: 0.
- Pembuka: `tb_awal.csv` berjumlah nol, tiap akunnya sama dengan jumlah baris `saldo_awal.csv` yang bersesuaian, neraca pembuka seimbang.
- Tiap bulan: aset = liabilitas + ekuitas; kas akhir = kas awal + arus kas bersih; kas metode tidak langsung = metode langsung; mutasi bahan, barang jadi (kg dan Rp), produk ikutan, dan liabilitas sewa menutup.
- Neraca massa tiap produk dan tahap (masuk = keluar bagus + produk ikutan + susut, susut tidak negatif); keluar tahap = masuk tahap berikut.
- Kredit produk ikutan = nilai masuk persediaan ikutan; pool dasar = alokasi + menganggur; bagian mengikuti kegiatan dan biaya SDM langsung habis teralokasi.
- Shift tambahan: 2027-01 0; 2027-02 0; 2027-03 1 (tahap pembersihan dan pengeringan). Faktor serap: 2027-01 0,754472; 2027-02 1; 2027-03 1.

## 8. Akun TB biaya konversi yang diserap (Revisi 11, bagian O)

BIAYA_DISERAP = − (upah langsung K-33 + energi proses K-28 + overhead per produk K-32 dan K-29a), semua produk, dasar produksi bulan itu, kumulatif sejak Januari tanpa saldo pembuka. Tidak termasuk bahan, kredit produk ikutan, kapasitas menganggur, dan saldo barang dalam proses.

**2027-01**

| Produk | Upah langsung | Energi proses | Alokasi pool | Mengikuti kegiatan | Biaya konversi |
|---|---|---|---|---|---|
| beras sosoh kemasan | 77.512.161,76 | 36.690.829,67 | 62.823.487,21 | 20.236.041,10 | 197.262.519,73 |
| tepung terigu kemasan | 70.442.020,86 | 25.984.970,88 | 61.735.738,35 | 20.904.126,26 | 179.066.856,36 |
| Jumlah | 147.954.182,62 | 62.675.800,55 | 124.559.225,57 | 41.140.167,36 | 376.329.376,09 |

Pemeriksaan silang: SDM LANGSUNG 147.954.182,62 + sepuluh pool bagian dasar 157.446.596,00 + bagian mengikuti kegiatan 41.140.167,36 + energi 62.675.800,55 − kapasitas menganggur 32.887.370,43 = 376.329.376,09. Saldo kumulatif BIAYA_DISERAP = **-376.329.376,09**.

**2027-02**

| Produk | Upah langsung | Energi proses | Alokasi pool | Mengikuti kegiatan | Biaya konversi |
|---|---|---|---|---|---|
| beras sosoh kemasan | 89.593.777,27 | 51.594.373,08 | 104.143.223,82 | 28.455.771,19 | 273.787.145,36 |
| tepung terigu kemasan | 66.903.667,62 | 30.024.595,41 | 85.039.286,09 | 24.153.882,49 | 206.121.431,61 |
| Jumlah | 156.497.444,89 | 81.618.968,48 | 189.182.509,91 | 52.609.653,69 | 479.908.576,97 |

Pemeriksaan silang: SDM LANGSUNG 156.497.444,89 + sepuluh pool bagian dasar 189.182.509,91 + bagian mengikuti kegiatan 52.609.653,69 + energi 81.618.968,48 − kapasitas menganggur 0,00 = 479.908.576,97. Saldo kumulatif BIAYA_DISERAP = **-856.237.953,07**.

**2027-03**

| Produk | Upah langsung | Energi proses | Alokasi pool | Mengikuti kegiatan | Biaya konversi |
|---|---|---|---|---|---|
| beras sosoh kemasan | 104.817.938,16 | 64.072.615,02 | 105.973.065,17 | 39.026.615,51 | 313.890.233,86 |
| tepung terigu kemasan | 79.883.421,10 | 37.842.453,98 | 83.439.225,44 | 30.443.114,20 | 231.608.214,71 |
| Jumlah | 184.701.359,26 | 101.915.069,00 | 189.412.290,60 | 69.469.729,71 | 545.498.448,57 |

Pemeriksaan silang: SDM LANGSUNG 184.701.359,26 + sepuluh pool bagian dasar 189.412.290,60 + bagian mengikuti kegiatan 69.469.729,71 + energi 101.915.069,00 − kapasitas menganggur 0,00 = 545.498.448,57. Saldo kumulatif BIAYA_DISERAP = **-1.401.736.401,63**.

Hubungan kontrol TB (pecahan penuh, tepat nol): (1) jumlah semua akun neraca termasuk SALDO_LABA = 0; (2) jumlah semua akun laba rugi = − laba bersih kumulatif + saldo IDLE.

| Bulan | Jumlah akun laba rugi | − laba bersih kumulatif | Saldo IDLE | Selisih |
|---|---|---|---|---|
| 2027-01 | -235.899.049,16 | -268.786.419,60 | 32.887.370,43 | 0,00 |
| 2027-02 | -353.158.269,88 | -386.045.640,32 | 32.887.370,43 | 0,00 |
| 2027-03 | -588.347.868,13 | -621.235.238,56 | 32.887.370,43 | 0,00 |

Akun K3_HAK_BAHAN dan K3_BEBAN_HAK_BAHAN nol (blok kosong, K-17) dan tidak ditulis di `kunci.csv`.
