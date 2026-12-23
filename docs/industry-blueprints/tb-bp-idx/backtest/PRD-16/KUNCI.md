# KUNCI PRD-16: pabrik baja kecil rekaan (REKAAN)

Kunci dihitung tangan dari `KEBIJAKAN.md` PRD-16 dan masukan yang sudah ditetapkan di `masukan/` (tidak diubah), dengan `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan pola PRD-01. Tidak ada rumus registry, paket, folder tertutup, skrip mesin, atau keluaran mesin yang dibaca. Semua angka rekaan.

Angka rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), hanya `kunci.csv` yang dibulatkan ke rupiah. Skrip: `/home/claude/skenario_prd16/kunci/hitung.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Pabrik baja kecil rekaan dengan tiga lini produk. **Baja batang dan profil** dibuat dari billet yang dipanaskan ulang di furnace gas (scale loss 2%) lalu digiling di **rolling mill** (rendemen 93%, miss roll dan crop 4,5% menjadi scrap). **Lembaran slitting** dipotong dari hot rolled coil (rendemen 96%, sisa lebar 3,5%). **Baja struktur fabrikasi** dirakit dari plat dan profil dengan kawat las dan cat (rendemen 92%, sisa potong 6%, 3% bahan digantikan sisa daur ulang). Scrap dari ketiga tahap dikumpulkan sebagai satu produk ikutan, dinilai pada NRV, dan dijual tunai.

Dua kanal: **distributor dan toko besi** (bayar 30 hari, retur 0,3%, komisi 1%) dan **proyek dan kontraktor** (bayar 60 hari, klaim 0,5%, dan satu kontrak proyek Rp30 miliar yang diakui menurut progres: 6,5% Januari, 7% Februari, 11% Maret). Harga jual = (harga acuan + premi kanal) dikurangi bauran potongan pendek dan grade kedua. Rolling mill adalah tahap penentu; di Januari ia di bawah kapasitas normal (beban menganggur), di Februari dan Maret melampaui jam shift dasar sehingga satu shift tambahan dibuka. Mesin las otomatis dibeli Januari dan Februari, siap pakai Februari; gudang coil disewa mulai Februari; truk angkut dijual Maret dengan rugi. THR dibayar Maret. Kas lebih Januari melunasi rekening koran; Maret piutang naik tajam, THR dan dividen dibayar, sehingga rekening koran ditarik lagi.

## 2. Angka masukan dalam bahasa biasa

### Kalender dan indeks (K-05, K-07, K-08)
| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 25 | 1,005 | 1,05 |
| 2027-02 | 28 | 5 | 23 | 1,010025 | 1,05 |
| 2027-03 | 31 | 5 | 26 | 1,015075125 | 1,05 |

Inflasi 0,5% per bulan; kenaikan upah 5% diisi Januari. Semua input skenario (L1.17) kosong.

### Harga daftar (K-10a)
| Produk | Kanal | Harga acuan (Jan / Feb / Mar) | Premi kanal | Faktor bauran | Harga daftar Jan / Feb / Mar |
|---|---|---|---|---|---|
| baja batang dan profil | distributor dan toko besi | 12900000 / 12800000 / 13300000 | 150.000 | 1 − 0,04 × 0,15 − (1 − 0,95) × 0,12 = 0,988 | 12.893.400,00 / 12.794.600,00 / 13.288.600,00 |
| baja batang dan profil | proyek dan kontraktor | 12900000 / 12800000 / 13300000 | 350.000 | 1 − 0,04 × 0,15 − (1 − 0,95) × 0,12 = 0,988 | 13.091.000,00 / 12.992.200,00 / 13.486.200,00 |
| lembaran slitting | distributor dan toko besi | 12000000 / 12000000 / 12300000 | 100.000 | 1 − 0,02 × 0,2 − (1 − 0,97) × 0,1 = 0,993 | 12.015.300,00 / 12.015.300,00 / 12.313.200,00 |
| lembaran slitting | proyek dan kontraktor | 12000000 / 12000000 / 12300000 | 250.000 | 1 − 0,02 × 0,2 − (1 − 0,97) × 0,1 = 0,993 | 12.164.250,00 / 12.164.250,00 / 12.462.150,00 |
| baja struktur fabrikasi | distributor dan toko besi | 23000000 | 0 | 1 − 0 × 0 − (1 − 0,99) × 0,2 = 0,998 | 22.954.000,00 / 22.954.000,00 / 22.954.000,00 |
| baja struktur fabrikasi | proyek dan kontraktor | 23000000 | 500.000 | 1 − 0 × 0 − (1 − 0,99) × 0,2 = 0,998 | 23.453.000,00 / 23.453.000,00 / 23.453.000,00 |

### Volume jual dan potongan (K-10..K-14)
| Produk | Kanal | Volume Jan / Feb / Mar (ton) | Potongan | Klaim | Retur |
|---|---|---|---|---|---|
| baja batang dan profil | distributor dan toko besi | 190 / 140 / 230 | 2% | 0% | 0,3% |
| baja batang dan profil | proyek dan kontraktor | 60 / 45 / 75 | 1% | 0,5% | 0% |
| lembaran slitting | distributor dan toko besi | 150 / 110 / 175 | 2% | 0% | 0,3% |
| lembaran slitting | proyek dan kontraktor | 30 / 22 / 40 | 1% | 0,5% | 0% |
| baja struktur fabrikasi | distributor dan toko besi | 0 / 0 / 0 | 0% | 0% | 0% |
| baja struktur fabrikasi | proyek dan kontraktor | 48 / 40 / 62 | 1% | 0,5% | 0% |

Kontrak proyek (K-15a): nilai 30.000.000.000; kemajuan bulan itu 6,5% / 7% / 11%; liabilitas kontrak pembuka 150.000.000. Ongkos kirim per ton: distributor dan toko besi 250.000; proyek dan kontraktor 400.000. Komisi: distributor dan toko besi 1%; proyek dan kontraktor 0%. Hari piutang: distributor dan toko besi 30; proyek dan kontraktor 60. Cadangan kerugian: distributor dan toko besi 1%; proyek dan kontraktor 2%. Porsi kena PPN 100% kedua kanal.

### Rute, rendemen, jam, scrap (K-20..K-23a)
| Produk | Tahap | Dilalui | Rendemen | Jam mesin per ton masuk | Jam orang per ton masuk | Porsi scrap |
|---|---|---|---|---|---|---|
| baja batang dan profil | pemanasan ulang billet | ya | 0,98 | 0,9 | 0,6 | 0% |
| baja batang dan profil | rolling mill | ya | 0,93 | 1,25 | 1,6 | 4,5% |
| lembaran slitting | slitting dan shearing | ya | 0,96 | 0,8 | 1 | 3,5% |
| baja struktur fabrikasi | fabrikasi struktur | ya | 0,92 | 9 | 14 | 6% |

| Tahap | Lini | Shift dasar | Jam per shift | Henti | Shift cadangan | Biaya per shift (dasar) | Basis upah |
|---|---|---|---|---|---|---|---|
| pemanasan ulang billet | 1 | 2 | 8 | 5% | kosong | kosong | BULANAN |
| rolling mill | 1 | 2 | 8 | 12% | 1 | 45.000.000 | BULANAN |
| slitting dan shearing | 1 | 2 | 8 | 6% | kosong | kosong | JAM |
| fabrikasi struktur | 3 | 2 | 8 | 10% | kosong | kosong | BORONG |

Kapasitas normal 85%. Tarif jam harian 22.000; tarif borongan fabrikasi 650.000 per ton keluar (dasar Des 2026, × indeks upah).

| Produk | Hari stok jadi | Susut opname | Hari WIP | Luas | Stok jadi awal (ton) | Saldo jadi awal | WIP awal |
|---|---|---|---|---|---|---|---|
| baja batang dan profil | 12 | 0,2% | 1 | 1500 | 140 | 1.512.000.000 | 95.000.000 |
| lembaran slitting | 10 | 0,1% | 1 | 800 | 50 | 525.000.000 | 60.000.000 |
| baja struktur fabrikasi | 3 | 0% | 6 | 1200 | 5 | 87.500.000 | 150.000.000 |

Scrap mill dan afal: harga jual 5400000 / 5300000 / 5600000; biaya olah dan jual 8%; hari stok 7; stok awal 18 ton senilai 88.200.000.

### Bahan dan energi (K-24..K-28)
| Bahan | Harga lapis khusus | Potongan lot | Harga per ton Jan / Feb / Mar | Hari stok | Stok awal (ton) | Saldo awal |
|---|---|---|---|---|---|---|
| billet | 9000000 / 8900000 / 9300000 | 1% | 9.090.909,0909 / 8.989.898,9899 / 9.393.939,3939 | 25 / 25 / 30 | 230 | 2.058.500.000 |
| hot rolled coil | 9600000 | 0,5% | 9.648.241,2060 / 9.648.241,2060 / 9.648.241,2060 | 30 | 180 | 1.728.000.000 |
| plat dan profil baja | 10900000 | 0% | 10.900.000,0000 / 10.900.000,0000 / 10.900.000,0000 | 20 | 40 | 436.000.000 |
| kawat las dan cat | 34000000 | 0% | 34.000.000,0000 / 34.000.000,0000 / 34.000.000,0000 | 30 | 1,2 | 40.800.000 |
| kemasan dan pengikat | 14000000 | 0% | 14.000.000,0000 / 14.000.000,0000 / 14.000.000,0000 | 30 | 2,5 | 35.000.000 |

Resep: billet 1 ton per ton masuk furnace (baja batang); coil 1 ton per ton masuk slitting (lembaran); plat dan profil 1 ton per ton masuk fabrikasi × (1 − 3% pekerjaan ulang) (baja struktur); kawat las dan cat 0,025 ton per ton baja struktur jadi; kemasan dan pengikat 0,004 / 0,006 / 0,002 ton per ton jadi.
Energi: gas furnace 1,2 satuan per ton billet masuk × (1 + tambahan tertahan 0.05 / 0.08 / 0.04), harga 150.000; listrik 110 / 25 / 180 kWh per ton masuk mill / slitting / fabrikasi, harga 1.450; × indeks inflasi.

### Overhead pabrik (K-29..K-32)
| Pool | Dasar per bulan | Tarif per jam mesin | Porsi variabel | Basis |
|---|---|---|---|---|
| SDM tidak langsung | dihitung | - | 20% | jam orang |
| staf pabrik | dihitung | - | kosong | jam orang |
| penyusutan pabrik | dihitung | - | kosong | jam mesin |
| listrik pabrik | 40.000.000 | 30.000 | 60% | jam mesin |
| air dan utilitas | 5.000.000 | 2.000 | 50% | jam mesin |
| pemeliharaan mesin | 60.000.000 | 40.000 | 40% | jam mesin |
| pemeliharaan bangunan | 8.000.000 | - | kosong | luas |
| rumah tangga pabrik | 6.000.000 | - | kosong | jam orang |
| mutu dan sanitasi | 10.000.000 | - | 30% | ton jadi |
| asuransi pabrik | 12.000.000 | - | kosong | jam mesin |

### SDM (K-50..K-58)
| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Utang THR awal | Utang gaji awal | Utang BPJS awal |
|---|---|---|---|---|---|---|---|
| LANGSUNG | 24 | 4.500.000 | 500.000 | 10% | 80.000.000 | 19.000.000 | 3.600.000 |
| TIDAK_LANGSUNG | 8 | 4.000.000 | 300.000 | 5% | 24.000.000 | 5.500.000 | 1.100.000 |
| STAF_PABRIK | 5 | 7.000.000 | 1.000.000 | 0% | 30.000.000 | 6.600.000 | 1.400.000 |
| JUAL | 5 | 5.000.000 | 1.000.000 | 0% | 22.000.000 | 5.000.000 | 1.300.000 |
| UMUM | 6 | 8.000.000 | 2.000.000 | 0% | 44.000.000 | 9.900.000 | 2.000.000 |

Faktor THR dan bonus 1; THR dibayar bulan 3, bonus bulan 12. BPJS: Kesehatan 4% (batas 12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3% (tanpa batas), JP 2% (batas 10 jt). Hari gaji belum dibayar 5, BPJS 10, akrual 5. Imbalan kerja Rp6 jt per bulan; pesangon Rp8 jt Februari.

### Beban umum, aset, sewa, pendanaan, pajak
- Beban umum dasar: GA_SEWA_KANTOR 9.000.000; GA_ATK 1.500.000; GA_PROFESIONAL 15.000.000 (× indeks inflasi). Promosi dasar Rp10 jt.
- Aset **lini furnace dan rolling mill**: PABRIK, umur 180 bulan, nilai sisa 0, harga awal 12.000.000.000, akumulasi awal 4.000.000.000, mulai 2020-01.
- Aset **mesin las otomatis baru**: PABRIK, umur 96 bulan, nilai sisa 50.000.000, harga awal 0, akumulasi awal 0, capex 400000000 / 250000000 / –, siap pakai 2027-02.
- Aset **truk angkut**: JUAL, umur 96 bulan, nilai sisa 100.000.000, harga awal 900.000.000, akumulasi awal 350.000.000, mulai 2023-01, dilepas 2027-03 dengan hasil 450.000.000.
- Aset **peralatan kantor**: UMUM, umur 36 bulan, nilai sisa 0, harga awal 100.000.000, akumulasi awal 50.000.000, mulai 2025-07.
- Sewa gudang coil sewaan: PABRIK, mulai 2027-02, 24 bulan, pembayaran di muka – / 35000000 / 35000000, diskonto 12% per tahun.
- Dibayar di muka: saldo awal 24.000.000, pembayaran Januari 36000000 / – / –, masa manfaat 12 bulan.
- kredit investasi: saldo awal 6.000.000.000, bunga 12%, angsuran 100000000 / 100000000 / 100000000. rekening koran: saldo awal 1.000.000.000, bunga 15%, plafon 4.000.000.000. Kas minimum 1.000.000.000.
- PPN 11%, porsi masukan dapat dikreditkan 95%; PPh 22%, koreksi fiskal 5 jt per bulan, PPh 25 80 jt per bulan. Pendapatan bunga 0,8 jt per bulan; lain-lain 3 jt Februari; dividen 500 jt Maret.

### Neraca pembuka 31 Des 2026
| Pos | Nilai |
|---|---|
| Kas | 2.000.000.000 |
| Piutang usaha | 8.400.000.000 |
| Cadangan kerugian | (127.000.000) |
| Persediaan (bahan + WIP + jadi + scrap) | 6.816.000.000 |
| Dibayar di muka | 24.000.000 |
| Aset tetap neto | 8.600.000.000 |
| **Jumlah aset** | **25.713.000.000** |
| Liabilitas modal kerja (termasuk liabilitas kontrak 150 jt dan PPN 150 jt) | 5.685.400.000 |
| Pinjaman bank | 7.000.000.000 |
| **Jumlah liabilitas** | **12.685.400.000** |
| Modal disetor | 8.000.000.000 |
| Saldo laba | 5.027.600.000 |

## 3. Hitungan tangan Januari 2027 (2027-01, 31 hari, 25 hari kerja)

### 3.1 Rencana barang jadi dan alur massa (K-23, K-21)
- **baja batang dan profil**: jual 250; target = jual bulan berikut 185 × 12 ÷ 31 = 71,612903; dihapus = 140 × 0,002 = 0,28; produksi = 250 + 71,612903 + 0,28 − 140 = **181,892903**; stok akhir 71,612903.
- **lembaran slitting**: jual 180; target = jual bulan berikut 132 × 10 ÷ 31 = 42,580645; dihapus = 50 × 0,001 = 0,05; produksi = 180 + 42,580645 + 0,05 − 50 = **172,630645**; stok akhir 42,580645.
- **baja struktur fabrikasi**: jual 48; target = jual bulan berikut 40 × 3 ÷ 31 = 3,870968; dihapus = 5 × 0 = 0; produksi = 48 + 3,870968 + 0 − 5 = **46,870968**; stok akhir 3,870968.

| Produk | Tahap | Ton masuk = keluar ÷ rendemen | Scrap | Susut |
|---|---|---|---|---|
| baja batang dan profil | pemanasan ulang billet | 195,583767 ÷ 0,98 = **199,575272** | 0 | 3,991505 |
| baja batang dan profil | rolling mill | 181,892903 ÷ 0,93 = **195,583767** | 8,80127 | 4,889594 |
| lembaran slitting | slitting dan shearing | 172,630645 ÷ 0,96 = **179,823589** | 6,293826 | 0,899118 |
| baja struktur fabrikasi | fabrikasi struktur | 46,870968 ÷ 0,92 = **50,946704** | 3,056802 | 1,018934 |

### 3.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
| Tahap | Jam per shift | Jam tersedia shift dasar | Jam mesin | Utilisasi | Kekurangan | Shift dibuka | Biaya shift | Jam orang |
|---|---|---|---|---|---|---|---|---|
| pemanasan ulang billet | 25 × 8 × 1 × 0,95 = 190 | 2 × = **380** | **179,617745** | 0,472678 | 0 | 0 | 0 | 119,745163 |
| rolling mill | 25 × 8 × 1 × 0,88 = 176 | 2 × = **352** | **244,479709** | 0,694545 | 0 | min(1; ⌈0⌉) = **0** | 0 × 45.000.000 × 1,05 = 0,00 | 312,934027 |
| slitting dan shearing | 25 × 8 × 1 × 0,94 = 188 | 2 × = **376** | **143,858871** | 0,382603 | 0 | 0 | 0 | 179,823589 |
| fabrikasi struktur | 25 × 8 × 3 × 0,9 = 540 | 2 × = **1080** | **458,520337** | 0,424556 | 0 | 0 | 0 | 713,253857 |

Utilisasi penentu **0,694545**; faktor serap = min(1; 0,694545 ÷ 0,85) = **0,817111**. Jam mesin / jam orang per produk: baja batang dan profil 424,097454 / 432,67919; lembaran slitting 143,858871 / 179,823589; baja struktur fabrikasi 458,520337 / 713,253857.

### 3.3 Scrap (K-23a, K-23b, K-15)
- Terbentuk = 195,583767 × 0,045 + 179,823589 × 0,035 + 50,946704 × 0,06 = **18,151897** ton; NRV = 5.400.000 × (1 − 0,08) = 4.968.000,00; nilai masuk = 90.178.626,08.
- Target stok = 20,668871 × 7 ÷ 31 = 4,667164; terjual = 18 + 18,151897 − 4,667164 = **31,484733**; rata-rata = (88.200.000,00 + 90.178.626,08) ÷ (18 + 18,151897) = 4.934.142,8559; beban pokok scrap **155.350.170,35**; saldo akhir 4,667164 ton, **23.028.455,73**.
- Penjualan scrap = 31,484733 × 5.400.000 = **170.017.558,15**; beban olah dan jual = × 0,08 = 13.601.404,65. Kredit per produk: baja batang dan profil 8,80127 × 4.968.000,00 = 43.724.706,93; lembaran slitting 6,293826 × 4.968.000,00 = 31.267.725,60; baja struktur fabrikasi 3,056802 × 4.968.000,00 = 15.186.193,55.

### 3.4 Bahan (K-24..K-27)
- Pemakaian per produk: baja batang dan profil/billet 199,575272; baja batang dan profil/kemasan dan pengikat 0,727572; lembaran slitting/hot rolled coil 179,823589; lembaran slitting/kemasan dan pengikat 1,035784; baja struktur fabrikasi/plat dan profil baja 49,418303; baja struktur fabrikasi/kawat las dan cat 1,171774; baja struktur fabrikasi/kemasan dan pengikat 0,093742 ton.
| Bahan | Pemakaian | Target stok | Stok awal | Beli (ton) | Harga | Beli (Rp) | Rata-rata | Pakai (Rp) | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| billet | 199,575272 | 267,988379 × 25 ÷ 31 = 216,11966 | 230 | 185,694933 | 9.090.909,0909 | **1.688.135.750,48** | (2.058.500.000,00 + 1.688.135.750,48) ÷ (230 + 185,694933) = 9.012.945,4489 | 1.798.761.042,70 | **1.947.874.707,78** |
| hot rolled coil | 179,823589 | 173,174635 × 30 ÷ 31 = 167,588357 | 180 | 167,411945 | 9.648.241,2060 | **1.615.230.829,34** | (1.728.000.000,00 + 1.615.230.829,34) ÷ (180 + 167,411945) = 9.623.246,6219 | 1.730.486.742,59 | **1.612.744.086,74** |
| plat dan profil baja | 49,418303 | 45,096449 × 20 ÷ 31 = 29,094483 | 40 | 38,512786 | 10.900.000,0000 | **419.789.366,50** | (436.000.000,00 + 419.789.366,50) ÷ (40 + 38,512786) = 10.900.000,0000 | 538.659.502,10 | **317.129.864,40** |
| kawat las dan cat | 1,171774 | 1,069297 × 30 ÷ 31 = 1,034804 | 1,2 | 1,006578 | 34.000.000,0000 | **34.223.650,96** | (40.800.000,00 + 34.223.650,96) ÷ (1,2 + 1,006578) = 34.000.000,0000 | 39.840.322,58 | **35.183.328,38** |
| kemasan dan pengikat | 1,857097 | 2,060008 × 30 ÷ 31 = 1,993556 | 2,5 | 1,350654 | 14.000.000,0000 | **18.909.151,18** | (35.000.000,00 + 18.909.151,18) ÷ (2,5 + 1,350654) = 14.000.000,0000 | 25.999.363,87 | **27.909.787,30** |

### 3.5 Energi proses (K-28), indeks inflasi 1,005
- **baja batang dan profil**: [gas furnace, pemanasan ulang billet] 199,575272 × 1,26 × 150.000 × 1,005 = 37.908.325,11 + [listrik, rolling mill] 195,583767 × 110 × 1.450 × 1,005 = 31.351.588,88 = **69.259.913,98**.
- **lembaran slitting**: [listrik, slitting dan shearing] 179,823589 × 25 × 1.450 × 1,005 = 6.551.198,12 = **6.551.198,12**.
- **baja struktur fabrikasi**: [listrik, fabrikasi struktur] 50,946704 × 180 × 1.450 × 1,005 = 13.363.575,21 = **13.363.575,21**.

### 3.6 SDM (K-51..K-58), indeks upah 1,05
Upah harian = jam orang slitting 179,823589 × 22.000 × 1,05 = 4.153.924,90; borongan = ton keluar fabrikasi 46,870968 × 650.000 × 1,05 = 31.989.435,48; upah variabel engine = **36.143.360,38**; + biaya shift 0,00 = upah harian dan borongan lapis umum **36.143.360,38**.

| Kelompok | Dasar upah | Gaji bulanan | Harian/borongan/shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | THR dibayar |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.250.000 | 138.600.000,00 | 36.143.360,38 | 10.500.000,00 | 10.500.000,00 | 12.902.400,00 | **208.645.760,38** | 28.184.412,97 | 4.162.064,52 | 90.500.000,00 | 0,00 |
| TIDAK_LANGSUNG | 4.515.000 | 37.926.000,00 | 0,00 | 3.010.000,00 | 3.010.000,00 | 3.698.688,00 | **47.644.688,00** | 6.117.096,77 | 1.193.125,16 | 27.010.000,00 | 0,00 |
| STAF_PABRIK | 8.400.000 | 42.000.000,00 | 0,00 | 3.500.000,00 | 3.500.000,00 | 4.300.800,00 | **53.300.800,00** | 6.774.193,55 | 1.387.354,84 | 33.500.000,00 | 0,00 |
| JUAL | 6.300.000 | 31.500.000,00 | 0,00 | 2.625.000,00 | 2.625.000,00 | 3.225.600,00 | **39.975.600,00** | 5.080.645,16 | 1.040.516,13 | 24.625.000,00 | 0,00 |
| UMUM | 10.500.000 | 63.000.000,00 | 0,00 | 5.250.000,00 | 5.250.000,00 | 6.391.200,00 | **79.891.200,00** | 10.161.290,32 | 2.061.677,42 | 49.250.000,00 | 0,00 |

### 3.7 Aset tetap, sewa, dibayar di muka (K-60..K-65)
| Aset | Harga awal | Capex | Pindah AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|---|---|
| lini furnace dan rolling mill | 12.000.000.000 | 0 | 0 | 66.666.666,67 | 12.000.000.000 | 4.066.666.666,67 | 0 | 0,00 |
| mesin las otomatis baru | 0 | 400.000.000 | 0 | 0,00 | 0 | 0,00 | 400.000.000 | 0,00 |
| truk angkut | 900.000.000 | 0 | 0 | 8.333.333,33 | 900.000.000 | 358.333.333,33 | 0 | 0,00 |
| peralatan kantor | 100.000.000 | 0 | 0 | 2.777.777,78 | 100.000.000 | 52.777.777,78 | 0 | 0,00 |

Sewa: nilai kini 0,00; penambahan 0,00; bunga 0,00; bayar 0; liabilitas akhir **0,00**; penyusutan hak guna 0,00; hak guna akhir **0,00**; pokok 0,00. Dibayar di muka: 24.000.000,00 + 36.000.000 − amortisasi 5.000.000,00 (saldo pembuka 2.000.000,00) = **55.000.000,00**.

### 3.8 Pool, tarif pool, faktor serap, alokasi (K-29..K-32)
| Pool (bagian dasar) | Nilai | Porsi var | Variabel | Tetap | Terserap | Menganggur | Alokasi baja batang dan profil | Alokasi lembaran slitting | Alokasi baja struktur fabrikasi |
|---|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 47.644.688,00 | 20% | 9.528.937,60 | 38.115.750,40 | 31.144.811,34 | 6.970.939,06 | 13.274.445,92 | 5.516.924,68 | 21.882.378,35 |
| staf pabrik | 53.300.800,00 | 0% | 0,00 | 53.300.800,00 | 43.552.687,35 | 9.748.112,65 | 14.214.027,67 | 5.907.419,45 | 23.431.240,23 |
| penyusutan pabrik | 66.666.666,67 | 0% | 0,00 | 66.666.666,67 | 54.474.088,38 | 12.192.578,29 | 22.506.427,13 | 7.634.446,20 | 24.333.215,05 |
| listrik pabrik | 40.200.000,00 | 60% | 24.120.000,00 | 16.080.000,00 | 13.139.150,12 | 2.940.849,88 | 15.393.930,80 | 5.221.803,35 | 16.643.415,97 |
| air dan utilitas | 5.025.000,00 | 50% | 2.512.500,00 | 2.512.500,00 | 2.052.992,21 | 459.507,79 | 1.886.271,45 | 639.845,58 | 2.039.375,18 |
| pemeliharaan mesin | 60.300.000,00 | 40% | 24.120.000,00 | 36.180.000,00 | 29.563.087,76 | 6.616.912,24 | 22.179.618,58 | 7.523.588,88 | 23.979.880,30 |
| pemeliharaan bangunan | 8.040.000,00 | 0% | 0,00 | 8.040.000,00 | 6.569.575,06 | 1.470.424,94 | 2.815.532,17 | 1.501.617,16 | 2.252.425,73 |
| rumah tangga pabrik | 6.030.000,00 | 0% | 0,00 | 6.030.000,00 | 4.927.181,29 | 1.102.818,71 | 1.608.054,42 | 668.315,28 | 2.650.811,59 |
| mutu dan sanitasi | 10.050.000,00 | 30% | 3.015.000,00 | 7.035.000,00 | 5.748.378,18 | 1.286.621,82 | 3.971.146,18 | 3.768.929,49 | 1.023.302,51 |
| asuransi pabrik | 12.060.000,00 | 0% | 0,00 | 12.060.000,00 | 9.854.362,59 | 2.205.637,41 | 4.071.412,67 | 1.381.071,32 | 4.401.878,60 |
| **Jumlah** | 309.317.154,67 |  | 63.296.437,60 | 246.020.717,07 | 201.026.314,26 | **44.994.402,81** | **101.920.866,97** | **39.763.961,39** | **122.637.923,51** |

Penyusutan pabrik = aset PABRIK 66.666.666,67 + hak guna 0,00. Bagian mengikuti kegiatan = tarif × jam mesin total 1026,476661 × 1,005: listrik pabrik 30.948.271,34; air dan utilitas 2.063.218,09; pemeliharaan mesin 41.264.361,79; jumlah **74.275.851,21**, dibagi menurut jam mesin: baja batang dan profil 30.687.691,75; lembaran slitting 10.409.627,90; baja struktur fabrikasi 33.178.531,56. Overhead tunai pool 4–10 = 215.980.851,21.

### 3.9 Biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)
- **baja batang dan profil**: bahan 1.808.947.045,28; upah langsung = 208.645.760,38 × 432,67919 ÷ 1325,756636 = 68.094.457,34; energi 69.259.913,98; overhead 101.920.866,97 + 30.687.691,75 = 132.608.558,72; kredit scrap (43.724.706,93); biaya produksi **2.035.185.268,39**; WIP = × 1 ÷ 31 = **65.651.137,69**; selesai = 2.035.185.268,39 + 95.000.000,00 − 65.651.137,69 = 2.064.534.130,70; biaya per ton = (1.512.000.000,00 + 2.064.534.130,70) ÷ (140 + 181,892903) = 11.110.944,3385; beban pokok = 250 × = **2.777.736.084,63**; susut opname 3.111.064,41; saldo jadi **795.686.981,66**.
- **lembaran slitting**: bahan 1.744.987.716,79; upah langsung = 208.645.760,38 × 179,823589 ÷ 1325,756636 = 28.300.389,66; energi 6.551.198,12; overhead 39.763.961,39 + 10.409.627,90 = 50.173.589,29; kredit scrap (31.267.725,60); biaya produksi **1.798.745.168,25**; WIP = × 1 ÷ 31 = **58.024.037,69**; selesai = 1.798.745.168,25 + 60.000.000,00 − 58.024.037,69 = 1.800.721.130,57; biaya per ton = (525.000.000,00 + 1.800.721.130,57) ÷ (50 + 172,630645) = 10.446.545,3482; beban pokok = 180 × = **1.880.378.162,67**; susut opname 522.327,27; saldo jadi **444.820.640,63**.
- **baja struktur fabrikasi**: bahan 579.812.211,78; upah langsung = 208.645.760,38 × 713,253857 ÷ 1325,756636 = 112.250.913,38; energi 13.363.575,21; overhead 122.637.923,51 + 33.178.531,56 = 155.816.455,06; kredit scrap (15.186.193,55); biaya produksi **846.056.961,89**; WIP = × 6 ÷ 31 = **163.752.960,37**; selesai = 846.056.961,89 + 150.000.000,00 − 163.752.960,37 = 832.304.001,52; biaya per ton = (87.500.000,00 + 832.304.001,52) ÷ (5 + 46,870968) = 17.732.539,8304; beban pokok = 48 × = **851.161.911,86**; susut opname 0,00; saldo jadi **68.642.089,67**.
- Beban pokok penjualan = 5.509.276.159,15 + menganggur 44.994.402,81 + susut opname 3.633.391,68 + scrap 155.350.170,35 = **5.713.254.123,99**.

### 3.10 Pendapatan dan kontrak (K-10..K-16, K-15a)
| Produk | Kanal | Kotor = ton × harga daftar | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| baja batang dan profil | distributor dan toko besi | 190 × 12.893.400,00 = 2.449.746.000,00 | 48.994.920,00 | 0,00 | 7.202.253,24 | **2.393.548.826,76** |
| baja batang dan profil | proyek dan kontraktor | 60 × 13.091.000,00 = 785.460.000,00 | 7.854.600,00 | 3.927.300,00 | 0,00 | **773.678.100,00** |
| lembaran slitting | distributor dan toko besi | 150 × 12.015.300,00 = 1.802.295.000,00 | 36.045.900,00 | 0,00 | 5.298.747,30 | **1.760.950.352,70** |
| lembaran slitting | proyek dan kontraktor | 30 × 12.164.250,00 = 364.927.500,00 | 3.649.275,00 | 1.824.637,50 | 0,00 | **359.453.587,50** |
| baja struktur fabrikasi | proyek dan kontraktor | 48 × 23.453.000,00 = 1.125.744.000,00 | 11.257.440,00 | 5.628.720,00 | 0,00 | **1.108.857.840,00** |

Kontrak: penagihan = neto kanal proyek 2.241.989.527,50; progres = 0,065 × 30.000.000.000 − 2.241.989.527,50 = **-291.989.527,50**; posisi = 0,00 − 150.000.000,00 + -291.989.527,50 = -441.989.527,50 → aset kontrak **0,00**, liabilitas kontrak **441.989.527,50**.
**Pendapatan bersih** = neto 6.396.488.706,96 + progres -291.989.527,50 + scrap 170.017.558,15 = **6.274.516.737,61**.

### 3.11 Beban penjualan dan umum (K-40..K-45, K-90)
- Pengiriman = 340 × 250.000 + 138 × 400.000 = 140.200.000,00; komisi = 4.154.499.179,46 × 0,01 = 41.544.991,79; promosi 10.050.000,00.
- Piutang: distributor dan toko besi 4.154.499.179,46 × 1,11 × 30 ÷ 31 = 4.462.736.215,36; proyek dan kontraktor 2.241.989.527,50 × 1,11 × 60 ÷ 31 = 4.816.661.371,98; cadangan 140.960.589,59; beban kerugian = 140.960.589,59 − 127.000.000,00 = 13.960.589,59.
- SDM JUAL 39.975.600,00; penyusutan JUAL 8.333.333,33; olah scrap 13.601.404,65. **Beban penjualan = 267.665.919,37**.
- Beban umum = tunai 25.627.500,00 + SDM UMUM 79.891.200,00 + penyusutan UMUM 2.777.777,78 + imbalan 6.000.000 + amortisasi 5.000.000,00 = **119.296.477,78**.

### 3.12 Laba, pajak, PPN (K-63, K-70, K-80..K-87)
- Lain-lain = pelepasan 0,00 + input 0 = 0,00. Laba usaha = 6.274.516.737,61 − 5.713.254.123,99 − 267.665.919,37 − 119.296.477,78 + 0,00 = **174.300.216,47**; penyusutan total 77.777.777,78; EBITDA 252.077.994,24.
- Bunga kredit investasi = 6.000.000.000 × 0,12 ÷ 12 = 60.000.000,00; bunga rekening koran = 1.000.000.000,00 × 0,15 ÷ 12 = 12.500.000,00; bunga sewa 0,00; pendapatan bunga 800.000; beban keuangan 71.700.000,00. Laba sebelum pajak **102.600.216,47**.
- PKP kumulatif 107.600.216,47 × 0,22 = PPh tahun berjalan 23.672.047,62; beban bulan ini **23.672.047,62**; laba bersih **78.928.168,84**; utang PPh = 0,00 + 23.672.047,62 − 80.000.000 = **-56.327.952,38** (bertanda).
- PPN keluaran = (neto 6.396.488.706,96 + scrap 170.017.558,15) × 0,11 = 722.315.689,16; dasar non-bahan = umum 25.627.500,00 + overhead 215.980.851,21 + energi 89.174.687,31 + kirim 140.200.000,00 + promosi 10.050.000,00 + olah scrap 13.601.404,65 = **494.634.443,18**; PPN masukan = (3.776.288.748,45 + 494.634.443,18 + capex 400.000.000) × 0,11 × 0,95 = 488.111.473,53; setoran 150.000.000,00; saldo PPN = 150.000.000,00 + 722.315.689,16 − 488.111.473,53 − 150.000.000,00 = **234.204.215,64** (bertanda).

### 3.13 Modal kerja, arus kas, neraca (K-90..K-103)
- Utang bahan = 3.776.288.748,45 × 1,1045 × 30 ÷ 31 = 4.036.365.409,03; utang lain = 494.634.443,18 × 1,1045 × 20 ÷ 31 = 352.466.930,64; akrual = (25.627.500,00 + 215.980.851,21 + 89.174.687,31) × 5 ÷ 31 = 53.352.102,99; imbalan 506.000.000.
- Aset modal kerja = piutang 9.279.397.587,34 − cadangan 140.960.589,59 + persediaan (3.940.841.774,60 + 287.428.135,74 + 1.309.149.711,96 + 23.028.455,73) + aset kontrak 0,00 + dibayar di muka 55.000.000,00 = **14.753.885.075,78**.
- Liabilitas modal kerja = 4.036.365.409,03 + 352.466.930,64 + 53.352.102,99 + THR 224.885.000,00 + gaji 56.317.638,77 + BPJS 9.844.738,06 + bonus 24.885.000,00 + imbalan 506.000.000 + PPh -56.327.952,38 + PPN 234.204.215,64 + liabilitas kontrak 441.989.527,50 = **5.883.982.610,25**.
- Operasi = 78.928.168,84 + 77.777.777,78 − 0,00 − (14.753.885.075,78 − 15.113.000.000,00) + (5.883.982.610,25 − 5.685.400.000,00) = **714.403.481,09**; investasi = 0 − 400.000.000 = **-400.000.000,00**; pendanaan dasar = − 100.000.000 − pokok sewa 0,00 − dividen 0 = **-100.000.000,00**.
- Kas sebelum rekening koran = 2.000.000.000,00 + 714.403.481,09 + -400.000.000,00 + -100.000.000,00 = 2.214.403.481,09; dilunasi 1.000.000.000,00 (saldo bulan lalu 1.000.000.000,00); pendanaan **-1.100.000.000,00**; arus kas bersih **-785.596.518,91**; kas akhir **1.214.403.481,09** (metode langsung 1.214.403.481,09).
- Aset = kas 1.214.403.481,09 + modal kerja 14.753.885.075,78 + aset tetap neto 8.522.222.222,22 + AdP 400.000.000 + hak guna 0,00 = **24.890.510.779,09**; liabilitas = 5.883.982.610,25 + kredit investasi 5.900.000.000 + rekening koran 0,00 + sewa 0,00 = **11.783.982.610,25**; ekuitas = 8.000.000.000 + saldo laba (5.027.600.000,00 + 78.928.168,84 − 0) = **13.106.528.168,84**.

## 4. Hitungan tangan Februari 2027 (2027-02, 28 hari, 23 hari kerja)

### 4.1 Rencana barang jadi dan alur massa (K-23, K-21)
- **baja batang dan profil**: jual 185; target = jual bulan berikut 305 × 12 ÷ 28 = 130,714286; dihapus = 71,612903 × 0,002 = 0,143226; produksi = 185 + 130,714286 + 0,143226 − 71,612903 = **244,244608**; stok akhir 130,714286.
- **lembaran slitting**: jual 132; target = jual bulan berikut 215 × 10 ÷ 28 = 76,785714; dihapus = 42,580645 × 0,001 = 0,042581; produksi = 132 + 76,785714 + 0,042581 − 42,580645 = **166,24765**; stok akhir 76,785714.
- **baja struktur fabrikasi**: jual 40; target = jual bulan berikut 62 × 3 ÷ 28 = 6,642857; dihapus = 3,870968 × 0 = 0; produksi = 40 + 6,642857 + 0 − 3,870968 = **42,771889**; stok akhir 6,642857.

| Produk | Tahap | Ton masuk = keluar ÷ rendemen | Scrap | Susut |
|---|---|---|---|---|
| baja batang dan profil | pemanasan ulang billet | 262,628611 ÷ 0,98 = **267,988379** | 0 | 5,359768 |
| baja batang dan profil | rolling mill | 244,244608 ÷ 0,93 = **262,628611** | 11,818287 | 6,565715 |
| lembaran slitting | slitting dan shearing | 166,24765 ÷ 0,96 = **173,174635** | 6,061112 | 0,865873 |
| baja struktur fabrikasi | fabrikasi struktur | 42,771889 ÷ 0,92 = **46,491184** | 2,789471 | 0,929824 |

### 4.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
| Tahap | Jam per shift | Jam tersedia shift dasar | Jam mesin | Utilisasi | Kekurangan | Shift dibuka | Biaya shift | Jam orang |
|---|---|---|---|---|---|---|---|---|
| pemanasan ulang billet | 23 × 8 × 1 × 0,95 = 174,8 | 2 × = **349,6** | **241,189541** | 0,689901 | 0 | 0 | 0 | 160,793027 |
| rolling mill | 23 × 8 × 1 × 0,88 = 161,92 | 2 × = **323,84** | **328,285764** | 1,013728 | 4,445764 | min(1; ⌈0,027457⌉) = **1** | 1 × 45.000.000 × 1,05 = 47.250.000,00 | 420,205778 |
| slitting dan shearing | 23 × 8 × 1 × 0,94 = 172,96 | 2 × = **345,92** | **138,539708** | 0,400496 | 0 | 0 | 0 | 173,174635 |
| fabrikasi struktur | 23 × 8 × 3 × 0,9 = 496,8 | 2 × = **993,6** | **418,420657** | 0,421116 | 0 | 0 | 0 | 650,876578 |

Utilisasi penentu **1,013728**; faktor serap = min(1; 1,013728 ÷ 0,85) = **1**. Jam mesin / jam orang per produk: baja batang dan profil 569,475305 / 580,998805; lembaran slitting 138,539708 / 173,174635; baja struktur fabrikasi 418,420657 / 650,876578.

### 4.3 Scrap (K-23a, K-23b, K-15)
- Terbentuk = 262,628611 × 0,045 + 173,174635 × 0,035 + 46,491184 × 0,06 = **20,668871** ton; NRV = 5.300.000 × (1 − 0,08) = 4.876.000,00; nilai masuk = 100.781.413,91.
- Target stok = 25,730605 × 7 ÷ 28 = 6,432651; terjual = 4,667164 + 20,668871 − 6,432651 = **18,903384**; rata-rata = (23.028.455,73 + 100.781.413,91) ÷ (4,667164 + 20,668871) = 4.886.710,5261; beban pokok scrap **92.375.364,74**; saldo akhir 6,432651 ton, **31.434.504,89**.
- Penjualan scrap = 18,903384 × 5.300.000 = **100.187.934,30**; beban olah dan jual = × 0,08 = 8.015.034,74. Kredit per produk: baja batang dan profil 11,818287 × 4.876.000,00 = 57.625.969,84; lembaran slitting 6,061112 × 4.876.000,00 = 29.553.983,24; baja struktur fabrikasi 2,789471 × 4.876.000,00 = 13.601.460,83.

### 4.4 Bahan (K-24..K-27)
- Pemakaian per produk: baja batang dan profil/billet 267,988379; baja batang dan profil/kemasan dan pengikat 0,976978; lembaran slitting/hot rolled coil 173,174635; lembaran slitting/kemasan dan pengikat 0,997486; baja struktur fabrikasi/plat dan profil baja 45,096449; baja struktur fabrikasi/kawat las dan cat 1,069297; baja struktur fabrikasi/kemasan dan pengikat 0,085544 ton.
| Bahan | Pemakaian | Target stok | Stok awal | Beli (ton) | Harga | Beli (Rp) | Rata-rata | Pakai (Rp) | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| billet | 267,988379 | 321,057339 × 25 ÷ 28 = 286,658339 | 216,11966 | 338,527057 | 8.989.898,9899 | **3.043.324.048,29** | (1.947.874.707,78 + 3.043.324.048,29) ÷ (216,11966 + 338,527057) = 8.998.879,1078 | 2.411.595.021,69 | **2.579.603.734,38** |
| hot rolled coil | 173,174635 | 216,297823 × 30 ÷ 28 = 231,747668 | 167,588357 | 237,333946 | 9.648.241,2060 | **2.289.855.158,54** | (1.612.744.086,74 + 2.289.855.158,54) ÷ (167,588357 + 237,333946) = 9.637.896,5023 | 1.669.039.210,65 | **2.233.560.034,63** |
| plat dan profil baja | 45,096449 | 64,69177 × 20 ÷ 28 = 46,208407 | 29,094483 | 62,210373 | 10.900.000,0000 | **678.093.064,73** | (317.129.864,40 + 678.093.064,73) ÷ (29,094483 + 62,210373) = 10.900.000,0000 | 491.551.289,82 | **503.671.639,31** |
| kawat las dan cat | 1,069297 | 1,533929 × 30 ÷ 28 = 1,643495 | 1,034804 | 1,677988 | 34.000.000,0000 | **57.051.604,14** | (35.183.328,38 + 57.051.604,14) ÷ (1,034804 + 1,677988) = 34.000.000,0000 | 36.356.105,99 | **55.878.826,53** |
| kemasan dan pengikat | 2,060008 | 2,539036 × 30 ÷ 28 = 2,720396 | 1,993556 | 2,786848 | 14.000.000,0000 | **39.015.871,98** | (27.909.787,30 + 39.015.871,98) ÷ (1,993556 + 2,786848) = 14.000.000,0000 | 28.840.113,55 | **38.085.545,74** |

### 4.5 Energi proses (K-28), indeks inflasi 1,010025
- **baja batang dan profil**: [gas furnace, pemanasan ulang billet] 267,988379 × 1,296 × 150.000 × 1,010025 = 52.619.212,64 + [listrik, rolling mill] 262,628611 × 110 × 1.450 × 1,010025 = 42.309.203,33 = **94.928.415,97**.
- **lembaran slitting**: [listrik, slitting dan shearing] 173,174635 × 25 × 1.450 × 1,010025 = 6.340.513,27 = **6.340.513,27**.
- **baja struktur fabrikasi**: [listrik, fabrikasi struktur] 46,491184 × 180 × 1.450 × 1,010025 = 12.255.844,40 = **12.255.844,40**.

### 4.6 SDM (K-51..K-58), indeks upah 1,05
Upah harian = jam orang slitting 173,174635 × 22.000 × 1,05 = 4.000.334,07; borongan = ton keluar fabrikasi 42,771889 × 650.000 × 1,05 = 29.191.814,52; upah variabel engine = **33.192.148,59**; + biaya shift 47.250.000,00 = upah harian dan borongan lapis umum **80.442.148,59**.

| Kelompok | Dasar upah | Gaji bulanan | Harian/borongan/shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | THR dibayar |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.250.000 | 138.600.000,00 | 80.442.148,59 | 10.500.000,00 | 10.500.000,00 | 12.902.400,00 | **252.944.548,59** | 39.114.669,39 | 4.608.000,00 | 101.000.000,00 | 0,00 |
| TIDAK_LANGSUNG | 4.515.000 | 37.926.000,00 | 0,00 | 3.010.000,00 | 3.010.000,00 | 3.698.688,00 | **47.644.688,00** | 6.772.500,00 | 1.320.960,00 | 30.020.000,00 | 0,00 |
| STAF_PABRIK | 8.400.000 | 42.000.000,00 | 0,00 | 3.500.000,00 | 3.500.000,00 | 4.300.800,00 | **53.300.800,00** | 7.500.000,00 | 1.536.000,00 | 37.000.000,00 | 0,00 |
| JUAL | 6.300.000 | 31.500.000,00 | 0,00 | 2.625.000,00 | 2.625.000,00 | 3.225.600,00 | **39.975.600,00** | 5.625.000,00 | 1.152.000,00 | 27.250.000,00 | 0,00 |
| UMUM | 10.500.000 | 63.000.000,00 | 0,00 | 5.250.000,00 | 5.250.000,00 | 6.391.200,00 | **79.891.200,00** | 11.250.000,00 | 2.282.571,43 | 54.500.000,00 | 0,00 |

### 4.7 Aset tetap, sewa, dibayar di muka (K-60..K-65)
| Aset | Harga awal | Capex | Pindah AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|---|---|
| lini furnace dan rolling mill | 12.000.000.000 | 0 | 0 | 66.666.666,67 | 12.000.000.000 | 4.133.333.333,33 | 0 | 0,00 |
| mesin las otomatis baru | 0 | 250.000.000 | 650.000.000 | 6.250.000,00 | 650.000.000 | 6.250.000,00 | 0 | 0,00 |
| truk angkut | 900.000.000 | 0 | 0 | 8.333.333,33 | 900.000.000 | 366.666.666,67 | 0 | 0,00 |
| peralatan kantor | 100.000.000 | 0 | 0 | 2.777.777,78 | 100.000.000 | 55.555.555,56 | 0 | 0,00 |

Sewa: nilai kini 750.953.739,56; penambahan 750.953.739,56; bunga 0,00; bayar 35.000.000; liabilitas akhir **715.953.739,56**; penyusutan hak guna 31.289.739,15; hak guna akhir **719.664.000,41**; pokok 35.000.000,00. Dibayar di muka: 55.000.000,00 + 0 − amortisasi 5.000.000,00 (saldo pembuka 2.000.000,00) = **50.000.000,00**.

### 4.8 Pool, tarif pool, faktor serap, alokasi (K-29..K-32)
| Pool (bagian dasar) | Nilai | Porsi var | Variabel | Tetap | Terserap | Menganggur | Alokasi baja batang dan profil | Alokasi lembaran slitting | Alokasi baja struktur fabrikasi |
|---|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 47.644.688,00 | 20% | 9.528.937,60 | 38.115.750,40 | 38.115.750,40 | 0,00 | 19.701.438,69 | 5.872.283,09 | 22.070.966,22 |
| staf pabrik | 53.300.800,00 | 0% | 0,00 | 53.300.800,00 | 53.300.800,00 | 0,00 | 22.040.283,77 | 6.569.407,83 | 24.691.108,40 |
| penyusutan pabrik | 104.206.405,81 | 0% | 0,00 | 104.206.405,81 | 104.206.405,81 | 0,00 | 52.682.080,55 | 12.816.288,97 | 38.708.036,30 |
| listrik pabrik | 40.401.000,00 | 60% | 24.240.600,00 | 16.160.400,00 | 16.160.400,00 | 0,00 | 20.424.931,84 | 4.968.896,94 | 15.007.171,22 |
| air dan utilitas | 5.050.125,00 | 50% | 2.525.062,50 | 2.525.062,50 | 2.525.062,50 | 0,00 | 2.553.116,48 | 621.112,12 | 1.875.896,40 |
| pemeliharaan mesin | 60.601.500,00 | 40% | 24.240.600,00 | 36.360.900,00 | 36.360.900,00 | 0,00 | 30.637.397,76 | 7.453.345,40 | 22.510.756,83 |
| pemeliharaan bangunan | 8.080.200,00 | 0% | 0,00 | 8.080.200,00 | 8.080.200,00 | 0,00 | 3.462.942,86 | 1.846.902,86 | 2.770.354,29 |
| rumah tangga pabrik | 6.060.150,00 | 0% | 0,00 | 6.060.150,00 | 6.060.150,00 | 0,00 | 2.505.917,84 | 746.923,06 | 2.807.309,09 |
| mutu dan sanitasi | 10.100.250,00 | 30% | 3.030.075,00 | 7.070.175,00 | 7.070.175,00 | 0,00 | 5.442.591,52 | 3.704.556,90 | 953.101,58 |
| asuransi pabrik | 12.120.300,00 | 0% | 0,00 | 12.120.300,00 | 12.120.300,00 | 0,00 | 6.127.479,55 | 1.490.669,08 | 4.502.151,37 |
| **Jumlah** | 347.565.418,81 |  | 63.565.275,10 | 284.000.143,71 | 284.000.143,71 | **0,00** | **165.578.180,86** | **46.090.386,25** | **135.896.851,71** |

Penyusutan pabrik = aset PABRIK 72.916.666,67 + hak guna 31.289.739,15. Bagian mengikuti kegiatan = tarif × jam mesin total 1126,43567 × 1,010025: listrik pabrik 34.131.845,63; air dan utilitas 2.275.456,38; pemeliharaan mesin 45.509.127,50; jumlah **81.916.429,50**, dibagi menurut jam mesin: baja batang dan profil 41.413.269,21; lembaran slitting 10.074.856,95; baja struktur fabrikasi 30.428.303,35. Overhead tunai pool 4–10 = 224.329.954,50.

### 4.9 Biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)
- **baja batang dan profil**: bahan 2.425.272.719,75; upah langsung = 252.944.548,59 × 580,998805 ÷ 1405,050018 = 104.594.483,16; energi 94.928.415,97; overhead 165.578.180,86 + 41.413.269,21 = 206.991.450,06; kredit scrap (57.625.969,84); biaya produksi **2.774.161.099,11**; WIP = × 1 ÷ 28 = **99.077.182,11**; selesai = 2.774.161.099,11 + 65.651.137,69 − 99.077.182,11 = 2.740.735.054,68; biaya per ton = (795.686.981,66 + 2.740.735.054,68) ÷ (71,612903 + 244,244608) = 11.196.257,5128; beban pokok = 185 × = **2.071.307.639,87**; susut opname 1.603.593,01; saldo jadi **1.463.510.803,46**.
- **lembaran slitting**: bahan 1.683.004.013,23; upah langsung = 252.944.548,59 × 173,174635 ÷ 1405,050018 = 31.175.815,35; energi 6.340.513,27; overhead 46.090.386,25 + 10.074.856,95 = 56.165.243,20; kredit scrap (29.553.983,24); biaya produksi **1.747.131.601,81**; WIP = × 1 ÷ 28 = **62.397.557,21**; selesai = 1.747.131.601,81 + 58.024.037,69 − 62.397.557,21 = 1.742.758.082,29; biaya per ton = (444.820.640,63 + 1.742.758.082,29) ÷ (42,580645 + 166,24765) = 10.475.490,0367; beban pokok = 132 × = **1.382.764.684,84**; susut opname 446.053,12; saldo jadi **804.367.984,96**.
- **baja struktur fabrikasi**: bahan 529.105.008,72; upah langsung = 252.944.548,59 × 650,876578 ÷ 1405,050018 = 117.174.250,08; energi 12.255.844,40; overhead 135.896.851,71 + 30.428.303,35 = 166.325.155,06; kredit scrap (13.601.460,83); biaya produksi **811.258.797,42**; WIP = × 6 ÷ 28 = **173.841.170,88**; selesai = 811.258.797,42 + 163.752.960,37 − 173.841.170,88 = 801.170.586,91; biaya per ton = (68.642.089,67 + 801.170.586,91) ÷ (3,870968 + 42,771889) = 18.648.357,5377; beban pokok = 40 × = **745.934.301,51**; susut opname 0,00; saldo jadi **123.878.375,07**.
- Beban pokok penjualan = 4.200.006.626,22 + menganggur 0,00 + susut opname 2.049.646,14 + scrap 92.375.364,74 = **4.294.431.637,10**.

### 4.10 Pendapatan dan kontrak (K-10..K-16, K-15a)
| Produk | Kanal | Kotor = ton × harga daftar | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| baja batang dan profil | distributor dan toko besi | 140 × 12.794.600,00 = 1.791.244.000,00 | 35.824.880,00 | 0,00 | 5.266.257,36 | **1.750.152.862,64** |
| baja batang dan profil | proyek dan kontraktor | 45 × 12.992.200,00 = 584.649.000,00 | 5.846.490,00 | 2.923.245,00 | 0,00 | **575.879.265,00** |
| lembaran slitting | distributor dan toko besi | 110 × 12.015.300,00 = 1.321.683.000,00 | 26.433.660,00 | 0,00 | 3.885.748,02 | **1.291.363.591,98** |
| lembaran slitting | proyek dan kontraktor | 22 × 12.164.250,00 = 267.613.500,00 | 2.676.135,00 | 1.338.067,50 | 0,00 | **263.599.297,50** |
| baja struktur fabrikasi | proyek dan kontraktor | 40 × 23.453.000,00 = 938.120.000,00 | 9.381.200,00 | 4.690.600,00 | 0,00 | **924.048.200,00** |

Kontrak: penagihan = neto kanal proyek 1.763.526.762,50; progres = 0,07 × 30.000.000.000 − 1.763.526.762,50 = **336.473.237,50**; posisi = 0,00 − 441.989.527,50 + 336.473.237,50 = -105.516.290,00 → aset kontrak **0,00**, liabilitas kontrak **105.516.290,00**.
**Pendapatan bersih** = neto 4.805.043.217,12 + progres 336.473.237,50 + scrap 100.187.934,30 = **5.241.704.388,92**.

### 4.11 Beban penjualan dan umum (K-40..K-45, K-90)
- Pengiriman = 250 × 250.000 + 107 × 400.000 = 105.300.000,00; komisi = 3.041.516.454,62 × 0,01 = 30.415.164,55; promosi 10.100.250,00.
- Piutang: distributor dan toko besi 3.041.516.454,62 × 1,11 × 30 ÷ 28 = 3.617.232.069,24; proyek dan kontraktor 1.763.526.762,50 × 1,11 × 60 ÷ 28 = 4.194.674.370,80; cadangan 120.065.808,11; beban kerugian = 120.065.808,11 − 140.960.589,59 = -20.894.781,48.
- SDM JUAL 39.975.600,00; penyusutan JUAL 8.333.333,33; olah scrap 8.015.034,74. **Beban penjualan = 181.244.601,14**.
- Beban umum = tunai 25.755.637,50 + SDM UMUM 79.891.200,00 + penyusutan UMUM 2.777.777,78 + imbalan 6.000.000 + amortisasi 5.000.000,00 = **119.424.615,28**.

### 4.12 Laba, pajak, PPN (K-63, K-70, K-80..K-87)
- Lain-lain = pelepasan 0,00 + input 3.000.000 = 3.000.000,00. Laba usaha = 5.241.704.388,92 − 4.294.431.637,10 − 181.244.601,14 − 119.424.615,28 + 3.000.000,00 = **649.603.535,41**; penyusutan total 115.317.516,93; EBITDA 764.921.052,34.
- Bunga kredit investasi = 5.900.000.000 × 0,12 ÷ 12 = 59.000.000,00; bunga rekening koran = 0,00 × 0,15 ÷ 12 = 0,00; bunga sewa 0,00; pendapatan bunga 800.000; beban keuangan 58.200.000,00. Laba sebelum pajak **591.403.535,41**.
- PKP kumulatif 704.003.751,88 × 0,22 = PPh tahun berjalan 154.880.825,41; beban bulan ini **131.208.777,79**; laba bersih **460.194.757,62**; utang PPh = -56.327.952,38 + 131.208.777,79 − 80.000.000 = **-5.119.174,59** (bertanda).
- PPN keluaran = (neto 4.805.043.217,12 + scrap 100.187.934,30) × 0,11 = 539.575.426,66; dasar non-bahan = umum 25.755.637,50 + overhead 224.329.954,50 + energi 113.524.773,65 + kirim 105.300.000,00 + promosi 10.100.250,00 + olah scrap 8.015.034,74 = **487.025.650,39**; PPN masukan = (6.107.339.747,68 + 487.025.650,39 + capex 250.000.000) × 0,11 × 0,95 = 715.236.184,10; setoran 234.204.215,64; saldo PPN = 234.204.215,64 + 539.575.426,66 − 715.236.184,10 − 234.204.215,64 = **-175.660.757,44** (bertanda).

### 4.13 Modal kerja, arus kas, neraca (K-90..K-103)
- Utang bahan = 6.107.339.747,68 × 1,1045 × 30 ÷ 28 = 7.227.382.233,55; utang lain = 487.025.650,39 × 1,1045 × 20 ÷ 28 = 384.228.450,61; akrual = (25.755.637,50 + 224.329.954,50 + 113.524.773,65) × 5 ÷ 28 = 64.930.422,44; imbalan 504.000.000.
- Aset modal kerja = piutang 7.811.906.440,05 − cadangan 120.065.808,11 + persediaan (5.410.799.780,59 + 335.315.910,19 + 2.391.757.163,49 + 31.434.504,89) + aset kontrak 0,00 + dibayar di muka 50.000.000,00 = **15.911.147.991,11**.
- Liabilitas modal kerja = 7.227.382.233,55 + 384.228.450,61 + 64.930.422,44 + THR 249.770.000,00 + gaji 70.262.169,39 + BPJS 10.899.531,43 + bonus 49.770.000,00 + imbalan 504.000.000 + PPh -5.119.174,59 + PPN -175.660.757,44 + liabilitas kontrak 105.516.290,00 = **8.485.979.165,39**.
- Operasi = 460.194.757,62 + 115.317.516,93 − 0,00 − (15.911.147.991,11 − 14.753.885.075,78) + (8.485.979.165,39 − 5.883.982.610,25) = **2.020.245.914,35**; investasi = 0 − 250.000.000 = **-250.000.000,00**; pendanaan dasar = − 100.000.000 − pokok sewa 35.000.000,00 − dividen 0 = **-135.000.000,00**.
- Kas sebelum rekening koran = 1.214.403.481,09 + 2.020.245.914,35 + -250.000.000,00 + -135.000.000,00 = 2.849.649.395,45; dilunasi 0,00 (saldo bulan lalu 0,00); pendanaan **-135.000.000,00**; arus kas bersih **1.635.245.914,35**; kas akhir **2.849.649.395,45** (metode langsung 2.849.649.395,45).
- Aset = kas 2.849.649.395,45 + modal kerja 15.911.147.991,11 + aset tetap neto 9.088.194.444,44 + AdP 0 + hak guna 719.664.000,41 = **28.568.655.831,41**; liabilitas = 8.485.979.165,39 + kredit investasi 5.800.000.000 + rekening koran 0,00 + sewa 715.953.739,56 = **15.001.932.904,94**; ekuitas = 8.000.000.000 + saldo laba (5.106.528.168,84 + 460.194.757,62 − 0) = **13.566.722.926,46**.

## 5. Hitungan tangan Maret 2027 (2027-03, 31 hari, 26 hari kerja)

### 5.1 Rencana barang jadi dan alur massa (K-23, K-21)
- **baja batang dan profil**: jual 305; target = jual bulan itu sendiri (K-03) 305 × 12 ÷ 31 = 118,064516; dihapus = 130,714286 × 0,002 = 0,261429; produksi = 305 + 118,064516 + 0,261429 − 130,714286 = **292,611659**; stok akhir 118,064516.
- **lembaran slitting**: jual 215; target = jual bulan itu sendiri (K-03) 215 × 10 ÷ 31 = 69,354839; dihapus = 76,785714 × 0,001 = 0,076786; produksi = 215 + 69,354839 + 0,076786 − 76,785714 = **207,64591**; stok akhir 69,354839.
- **baja struktur fabrikasi**: jual 62; target = jual bulan itu sendiri (K-03) 62 × 3 ÷ 31 = 6; dihapus = 6,642857 × 0 = 0; produksi = 62 + 6 + 0 − 6,642857 = **61,357143**; stok akhir 6.

| Produk | Tahap | Ton masuk = keluar ÷ rendemen | Scrap | Susut |
|---|---|---|---|---|
| baja batang dan profil | pemanasan ulang billet | 314,636192 ÷ 0,98 = **321,057339** | 0 | 6,421147 |
| baja batang dan profil | rolling mill | 292,611659 ÷ 0,93 = **314,636192** | 14,158629 | 7,865905 |
| lembaran slitting | slitting dan shearing | 207,64591 ÷ 0,96 = **216,297823** | 7,570424 | 1,081489 |
| baja struktur fabrikasi | fabrikasi struktur | 61,357143 ÷ 0,92 = **66,692547** | 4,001553 | 1,333851 |

### 5.2 Jam, utilisasi, shift tambahan (K-20, K-22, K-22a, K-31)
| Tahap | Jam per shift | Jam tersedia shift dasar | Jam mesin | Utilisasi | Kekurangan | Shift dibuka | Biaya shift | Jam orang |
|---|---|---|---|---|---|---|---|---|
| pemanasan ulang billet | 26 × 8 × 1 × 0,95 = 197,6 | 2 × = **395,2** | **288,951605** | 0,731153 | 0 | 0 | 0 | 192,634404 |
| rolling mill | 26 × 8 × 1 × 0,88 = 183,04 | 2 × = **366,08** | **393,295241** | 1,074342 | 27,215241 | min(1; ⌈0,148685⌉) = **1** | 1 × 45.000.000 × 1,05 = 47.250.000,00 | 503,417908 |
| slitting dan shearing | 26 × 8 × 1 × 0,94 = 195,52 | 2 × = **391,04** | **173,038258** | 0,442508 | 0 | 0 | 0 | 216,297823 |
| fabrikasi struktur | 26 × 8 × 3 × 0,9 = 561,6 | 2 × = **1123,2** | **600,232919** | 0,534395 | 0 | 0 | 0 | 933,695652 |

Utilisasi penentu **1,074342**; faktor serap = min(1; 1,074342 ÷ 0,85) = **1**. Jam mesin / jam orang per produk: baja batang dan profil 682,246846 / 696,052311; lembaran slitting 173,038258 / 216,297823; baja struktur fabrikasi 600,232919 / 933,695652.

### 5.3 Scrap (K-23a, K-23b, K-15)
- Terbentuk = 314,636192 × 0,045 + 216,297823 × 0,035 + 66,692547 × 0,06 = **25,730605** ton; NRV = 5.600.000 × (1 − 0,08) = 5.152.000,00; nilai masuk = 132.564.078,31.
- Target stok = 25,730605 × 7 ÷ 31 = 5,810137; terjual = 6,432651 + 25,730605 − 5,810137 = **26,35312**; rata-rata = (31.434.504,89 + 132.564.078,31) ÷ (6,432651 + 25,730605) = 5.098.942,1052; beban pokok scrap **134.373.032,69**; saldo akhir 5,810137 ton, **29.625.550,52**.
- Penjualan scrap = 26,35312 × 5.600.000 = **147.577.471,47**; beban olah dan jual = × 0,08 = 11.806.197,72. Kredit per produk: baja batang dan profil 14,158629 × 5.152.000,00 = 72.945.254,86; lembaran slitting 7,570424 × 5.152.000,00 = 39.002.823,45; baja struktur fabrikasi 4,001553 × 5.152.000,00 = 20.616.000,00.

### 5.4 Bahan (K-24..K-27)
- Pemakaian per produk: baja batang dan profil/billet 321,057339; baja batang dan profil/kemasan dan pengikat 1,170447; lembaran slitting/hot rolled coil 216,297823; lembaran slitting/kemasan dan pengikat 1,245875; baja struktur fabrikasi/plat dan profil baja 64,69177; baja struktur fabrikasi/kawat las dan cat 1,533929; baja struktur fabrikasi/kemasan dan pengikat 0,122714 ton.
| Bahan | Pemakaian | Target stok | Stok awal | Beli (ton) | Harga | Beli (Rp) | Rata-rata | Pakai (Rp) | Saldo akhir |
|---|---|---|---|---|---|---|---|---|---|
| billet | 321,057339 | 321,057339 × 30 ÷ 31 = 310,700651 | 286,658339 | 345,099652 | 9.393.939,3939 | **3.241.845.211,19** | (2.579.603.734,38 + 3.241.845.211,19) ÷ (286,658339 + 345,099652) = 9.214.681,9456 | 2.958.441.267,42 | **2.863.007.678,15** |
| hot rolled coil | 216,297823 | 216,297823 × 30 ÷ 31 = 209,320474 | 231,747668 | 193,870629 | 9.648.241,2060 | **1.870.510.595,46** | (2.233.560.034,63 + 1.870.510.595,46) ÷ (231,747668 + 193,870629) = 9.642.608,5512 | 2.085.675.238,24 | **2.018.395.391,85** |
| plat dan profil baja | 64,69177 | 64,69177 × 20 ÷ 31 = 41,736626 | 46,208407 | 60,219989 | 10.900.000,0000 | **656.397.878,32** | (503.671.639,31 + 656.397.878,32) ÷ (46,208407 + 60,219989) = 10.900.000,0000 | 705.140.295,03 | **454.929.222,60** |
| kawat las dan cat | 1,533929 | 1,533929 × 30 ÷ 31 = 1,484447 | 1,643495 | 1,374881 | 34.000.000,0000 | **46.745.943,05** | (55.878.826,53 + 46.745.943,05) ÷ (1,643495 + 1,374881) = 34.000.000,0000 | 52.153.571,43 | **50.471.198,16** |
| kemasan dan pengikat | 2,539036 | 2,539036 × 30 ÷ 31 = 2,457132 | 2,720396 | 2,275772 | 14.000.000,0000 | **31.860.811,38** | (38.085.545,74 + 31.860.811,38) ÷ (2,720396 + 2,275772) = 14.000.000,0000 | 35.546.509,35 | **34.399.847,76** |

### 5.5 Energi proses (K-28), indeks inflasi 1,015075125
- **baja batang dan profil**: [gas furnace, pemanasan ulang billet] 321,057339 × 1,248 × 150.000 × 1,015075125 = 61.007.978,07 + [listrik, rolling mill] 314,636192 × 110 × 1.450 × 1,015075125 = 50.941.009,90 = **111.948.987,97**.
- **lembaran slitting**: [listrik, slitting dan shearing] 216,297823 × 25 × 1.450 × 1,015075125 = 7.958.997,07 = **7.958.997,07**.
- **baja struktur fabrikasi**: [listrik, fabrikasi struktur] 66,692547 × 180 × 1.450 × 1,015075125 = 17.669.163,66 = **17.669.163,66**.

### 5.6 SDM (K-51..K-58), indeks upah 1,05
Upah harian = jam orang slitting 216,297823 × 22.000 × 1,05 = 4.996.479,71; borongan = ton keluar fabrikasi 61,357143 × 650.000 × 1,05 = 41.876.250,00; upah variabel engine = **46.872.729,71**; + biaya shift 47.250.000,00 = upah harian dan borongan lapis umum **94.122.729,71**.

| Kelompok | Dasar upah | Gaji bulanan | Harian/borongan/shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR | THR dibayar |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.250.000 | 138.600.000,00 | 94.122.729,71 | 10.500.000,00 | 10.500.000,00 | 12.902.400,00 | **266.625.129,71** | 37.535.924,15 | 4.162.064,52 | 0,00 | 111.500.000,00 |
| TIDAK_LANGSUNG | 4.515.000 | 37.926.000,00 | 0,00 | 3.010.000,00 | 3.010.000,00 | 3.698.688,00 | **47.644.688,00** | 6.117.096,77 | 1.193.125,16 | 0,00 | 33.030.000,00 |
| STAF_PABRIK | 8.400.000 | 42.000.000,00 | 0,00 | 3.500.000,00 | 3.500.000,00 | 4.300.800,00 | **53.300.800,00** | 6.774.193,55 | 1.387.354,84 | 0,00 | 40.500.000,00 |
| JUAL | 6.300.000 | 31.500.000,00 | 0,00 | 2.625.000,00 | 2.625.000,00 | 3.225.600,00 | **39.975.600,00** | 5.080.645,16 | 1.040.516,13 | 0,00 | 29.875.000,00 |
| UMUM | 10.500.000 | 63.000.000,00 | 0,00 | 5.250.000,00 | 5.250.000,00 | 6.391.200,00 | **79.891.200,00** | 10.161.290,32 | 2.061.677,42 | 0,00 | 59.750.000,00 |

### 5.7 Aset tetap, sewa, dibayar di muka (K-60..K-65)
| Aset | Harga awal | Capex | Pindah AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|---|---|
| lini furnace dan rolling mill | 12.000.000.000 | 0 | 0 | 66.666.666,67 | 12.000.000.000 | 4.200.000.000,00 | 0 | 0,00 |
| mesin las otomatis baru | 650.000.000 | 0 | 0 | 6.250.000,00 | 650.000.000 | 12.500.000,00 | 0 | 0,00 |
| truk angkut | 900.000.000 | 0 | 0 | 0,00 | 0 | 0,00 | 0 | -83.333.333,33 |
| peralatan kantor | 100.000.000 | 0 | 0 | 2.777.777,78 | 100.000.000 | 58.333.333,33 | 0 | 0,00 |

Sewa: nilai kini 750.953.739,56; penambahan 0,00; bunga 7.159.537,40; bayar 35.000.000; liabilitas akhir **688.113.276,95**; penyusutan hak guna 31.289.739,15; hak guna akhir **688.374.261,26**; pokok 27.840.462,60. Dibayar di muka: 50.000.000,00 + 0 − amortisasi 5.000.000,00 (saldo pembuka 2.000.000,00) = **45.000.000,00**.

### 5.8 Pool, tarif pool, faktor serap, alokasi (K-29..K-32)
| Pool (bagian dasar) | Nilai | Porsi var | Variabel | Tetap | Terserap | Menganggur | Alokasi baja batang dan profil | Alokasi lembaran slitting | Alokasi baja struktur fabrikasi |
|---|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 47.644.688,00 | 20% | 9.528.937,60 | 38.115.750,40 | 38.115.750,40 | 0,00 | 17.964.448,91 | 5.582.441,33 | 24.097.797,77 |
| staf pabrik | 53.300.800,00 | 0% | 0,00 | 53.300.800,00 | 53.300.800,00 | 0,00 | 20.097.088,23 | 6.245.157,67 | 26.958.554,10 |
| penyusutan pabrik | 104.206.405,81 | 0% | 0,00 | 104.206.405,81 | 104.206.405,81 | 0,00 | 48.844.803,39 | 12.388.506,83 | 42.973.095,59 |
| listrik pabrik | 40.603.005,00 | 60% | 24.361.803,00 | 16.241.202,00 | 16.241.202,00 | 0,00 | 19.031.899,05 | 4.827.060,30 | 16.744.045,64 |
| air dan utilitas | 5.075.375,62 | 50% | 2.537.687,81 | 2.537.687,81 | 2.537.687,81 | 0,00 | 2.378.987,38 | 603.382,54 | 2.093.005,71 |
| pemeliharaan mesin | 60.904.507,50 | 40% | 24.361.803,00 | 36.542.704,50 | 36.542.704,50 | 0,00 | 28.547.848,58 | 7.240.590,46 | 25.116.068,46 |
| pemeliharaan bangunan | 8.120.601,00 | 0% | 0,00 | 8.120.601,00 | 8.120.601,00 | 0,00 | 3.480.257,57 | 1.856.137,37 | 2.784.206,06 |
| rumah tangga pabrik | 6.090.450,75 | 0% | 0,00 | 6.090.450,75 | 6.090.450,75 | 0,00 | 2.296.406,92 | 713.607,02 | 3.080.436,80 |
| mutu dan sanitasi | 10.150.751,25 | 30% | 3.045.225,38 | 7.105.525,88 | 7.105.525,88 | 0,00 | 5.288.729,27 | 3.753.039,12 | 1.108.982,87 |
| asuransi pabrik | 12.180.901,50 | 0% | 0,00 | 12.180.901,50 | 12.180.901,50 | 0,00 | 5.709.569,72 | 1.448.118,09 | 5.023.213,69 |
| **Jumlah** | 348.277.486,44 |  | 63.835.456,79 | 284.442.029,65 | 284.442.029,65 | **0,00** | **153.640.039,01** | **44.658.040,73** | **149.979.406,70** |

Penyusutan pabrik = aset PABRIK 72.916.666,67 + hak guna 31.289.739,15. Bagian mengikuti kegiatan = tarif × jam mesin total 1455,518024 × 1,015075125: listrik pabrik 44.323.804,19; air dan utilitas 2.954.920,28; pemeliharaan mesin 59.098.405,59; jumlah **106.377.130,06**, dibagi menurut jam mesin: baja batang dan profil 49.862.289,77; lembaran slitting 12.646.571,89; baja struktur fabrikasi 43.868.268,40. Overhead tunai pool 4–10 = 249.502.722,69.

### 5.9 Biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)
- **baja batang dan profil**: bahan 2.974.827.520,32; upah langsung = 266.625.129,71 × 696,052311 ÷ 1846,045787 = 100.531.113,13; energi 111.948.987,97; overhead 153.640.039,01 + 49.862.289,77 = 203.502.328,78; kredit scrap (72.945.254,86); biaya produksi **3.317.864.695,34**; WIP = × 1 ÷ 31 = **107.027.893,40**; selesai = 3.317.864.695,34 + 99.077.182,11 − 107.027.893,40 = 3.309.913.984,06; biaya per ton = (1.463.510.803,46 + 3.309.913.984,06) ÷ (130,714286 + 292,611659) = 11.276.003,3900; beban pokok = 305 × = **3.439.181.033,95**; susut opname 2.947.869,46; saldo jadi **1.331.295.884,11**.
- **lembaran slitting**: bahan 2.103.117.494,69; upah langsung = 266.625.129,71 × 216,297823 ÷ 1846,045787 = 31.239.980,91; energi 7.958.997,07; overhead 44.658.040,73 + 12.646.571,89 = 57.304.612,62; kredit scrap (39.002.823,45); biaya produksi **2.160.618.261,84**; WIP = × 1 ÷ 31 = **69.697.363,29**; selesai = 2.160.618.261,84 + 62.397.557,21 − 69.697.363,29 = 2.153.318.455,76; biaya per ton = (804.367.984,96 + 2.153.318.455,76) ÷ (76,785714 + 207,64591) = 10.398.585,0614; beban pokok = 215 × = **2.235.695.788,20**; susut opname 798.462,78; saldo jadi **721.192.189,74**.
- **baja struktur fabrikasi**: bahan 759.011.866,46; upah langsung = 266.625.129,71 × 933,695652 ÷ 1846,045787 = 134.854.035,67; energi 17.669.163,66; overhead 149.979.406,70 + 43.868.268,40 = 193.847.675,10; kredit scrap (20.616.000,00); biaya produksi **1.084.766.740,89**; WIP = × 6 ÷ 31 = **209.954.853,08**; selesai = 1.084.766.740,89 + 173.841.170,88 − 209.954.853,08 = 1.048.653.058,69; biaya per ton = (123.878.375,07 + 1.048.653.058,69) ÷ (6,642857 + 61,357143) = 17.243.109,3201; beban pokok = 62 × = **1.069.072.777,84**; susut opname 0,00; saldo jadi **103.458.655,92**.
- Beban pokok penjualan = 6.743.949.599,99 + menganggur 0,00 + susut opname 3.746.332,24 + scrap 134.373.032,69 = **6.882.068.964,92**.

### 5.10 Pendapatan dan kontrak (K-10..K-16, K-15a)
| Produk | Kanal | Kotor = ton × harga daftar | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| baja batang dan profil | distributor dan toko besi | 230 × 13.288.600,00 = 3.056.378.000,00 | 61.127.560,00 | 0,00 | 8.985.751,32 | **2.986.264.688,68** |
| baja batang dan profil | proyek dan kontraktor | 75 × 13.486.200,00 = 1.011.465.000,00 | 10.114.650,00 | 5.057.325,00 | 0,00 | **996.293.025,00** |
| lembaran slitting | distributor dan toko besi | 175 × 12.313.200,00 = 2.154.810.000,00 | 43.096.200,00 | 0,00 | 6.335.141,40 | **2.105.378.658,60** |
| lembaran slitting | proyek dan kontraktor | 40 × 12.462.150,00 = 498.486.000,00 | 4.984.860,00 | 2.492.430,00 | 0,00 | **491.008.710,00** |
| baja struktur fabrikasi | proyek dan kontraktor | 62 × 23.453.000,00 = 1.454.086.000,00 | 14.540.860,00 | 7.270.430,00 | 0,00 | **1.432.274.710,00** |

Kontrak: penagihan = neto kanal proyek 2.919.576.445,00; progres = 0,11 × 30.000.000.000 − 2.919.576.445,00 = **380.423.555,00**; posisi = 0,00 − 105.516.290,00 + 380.423.555,00 = 274.907.265,00 → aset kontrak **274.907.265,00**, liabilitas kontrak **0,00**.
**Pendapatan bersih** = neto 8.011.219.792,28 + progres 380.423.555,00 + scrap 147.577.471,47 = **8.539.220.818,75**.

### 5.11 Beban penjualan dan umum (K-40..K-45, K-90)
- Pengiriman = 405 × 250.000 + 177 × 400.000 = 172.050.000,00; komisi = 5.091.643.347,28 × 0,01 = 50.916.433,47; promosi 10.150.751,25.
- Piutang: distributor dan toko besi 5.091.643.347,28 × 1,11 × 30 ÷ 31 = 5.469.410.434,34; proyek dan kontraktor 2.919.576.445,00 × 1,11 × 60 ÷ 31 = 6.272.380.362,48; cadangan 180.141.711,59; beban kerugian = 180.141.711,59 − 120.065.808,11 = 60.075.903,48.
- SDM JUAL 39.975.600,00; penyusutan JUAL 0,00; olah scrap 11.806.197,72. **Beban penjualan = 344.974.885,93**.
- Beban umum = tunai 25.884.415,69 + SDM UMUM 79.891.200,00 + penyusutan UMUM 2.777.777,78 + imbalan 6.000.000 + amortisasi 5.000.000,00 = **119.553.393,47**.

### 5.12 Laba, pajak, PPN (K-63, K-70, K-80..K-87)
- Lain-lain = pelepasan -83.333.333,33 + input 0 = -83.333.333,33. Laba usaha = 8.539.220.818,75 − 6.882.068.964,92 − 344.974.885,93 − 119.553.393,47 + -83.333.333,33 = **1.109.290.241,11**; penyusutan total 106.984.183,59; EBITDA 1.216.274.424,70.
- Bunga kredit investasi = 5.800.000.000 × 0,12 ÷ 12 = 58.000.000,00; bunga rekening koran = 0,00 × 0,15 ÷ 12 = 0,00; bunga sewa 7.159.537,40; pendapatan bunga 800.000; beban keuangan 64.359.537,40. Laba sebelum pajak **1.044.930.703,71**.
- PKP kumulatif 1.753.934.455,59 × 0,22 = PPh tahun berjalan 385.865.580,23; beban bulan ini **230.984.754,82**; laba bersih **813.945.948,90**; utang PPh = -5.119.174,59 + 230.984.754,82 − 80.000.000 = **145.865.580,23** (bertanda).
- PPN keluaran = (neto 8.011.219.792,28 + scrap 147.577.471,47) × 0,11 = 897.467.699,01; dasar non-bahan = umum 25.884.415,69 + overhead 249.502.722,69 + energi 137.577.148,70 + kirim 172.050.000,00 + promosi 10.150.751,25 + olah scrap 11.806.197,72 = **606.971.236,04**; PPN masukan = (5.847.360.439,41 + 606.971.236,04 + capex 0) × 0,11 × 0,95 = 674.477.660,08; setoran 0,00; saldo PPN = -175.660.757,44 + 897.467.699,01 − 674.477.660,08 − 0,00 = **47.329.281,49** (bertanda).

### 5.13 Modal kerja, arus kas, neraca (K-90..K-103)
- Utang bahan = 5.847.360.439,41 × 1,1045 × 30 ÷ 31 = 6.250.073.811,61; utang lain = 606.971.236,04 × 1,1045 × 20 ÷ 31 = 432.515.954,97; akrual = (25.884.415,69 + 249.502.722,69 + 137.577.148,70) × 5 ÷ 31 = 66.607.143,08; imbalan 510.000.000.
- Aset modal kerja = piutang 11.741.790.796,82 − cadangan 180.141.711,59 + persediaan (5.421.203.338,52 + 386.680.109,76 + 2.155.946.729,77 + 29.625.550,52) + aset kontrak 274.907.265,00 + dibayar di muka 45.000.000,00 = **19.875.012.078,79**.
- Liabilitas modal kerja = 6.250.073.811,61 + 432.515.954,97 + 66.607.143,08 + THR 0,00 + gaji 65.669.149,95 + BPJS 9.844.738,06 + bonus 74.655.000,00 + imbalan 510.000.000 + PPh 145.865.580,23 + PPN 47.329.281,49 + liabilitas kontrak 0,00 = **7.602.560.659,39**.
- Operasi = 813.945.948,90 + 106.984.183,59 − -83.333.333,33 − (19.875.012.078,79 − 15.911.147.991,11) + (7.602.560.659,39 − 8.485.979.165,39) = **-3.843.019.127,86**; investasi = 450.000.000 − 0 = **450.000.000,00**; pendanaan dasar = − 100.000.000 − pokok sewa 27.840.462,60 − dividen 500.000.000 = **-627.840.462,60**.
- Kas sebelum rekening koran = 2.849.649.395,45 + -3.843.019.127,86 + 450.000.000,00 + -627.840.462,60 = -1.171.210.195,02; ditarik 2.171.210.195,02; pendanaan **1.543.369.732,41**; arus kas bersih **-1.849.649.395,45**; kas akhir **1.000.000.000,00** (metode langsung 1.000.000.000,00).
- Aset = kas 1.000.000.000,00 + modal kerja 19.875.012.078,79 + aset tetap neto 8.479.166.666,67 + AdP 0 + hak guna 688.374.261,26 = **30.042.553.006,72**; liabilitas = 7.602.560.659,39 + kredit investasi 5.700.000.000 + rekening koran 2.171.210.195,02 + sewa 688.113.276,95 = **16.161.884.131,36**; ekuitas = 8.000.000.000 + saldo laba (5.566.722.926,46 + 813.945.948,90 − 500.000.000) = **13.880.668.875,36**.

## 6. Ringkasan kunci (dibulatkan, sama dengan `kunci.csv`)

| Pos | Label | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|---|
| L1.13.PPH_YTD | PPh badan tahun berjalan | 23.672.048 | 154.880.825 | 385.865.580 |
| L1.13.PPH | Beban PPh badan bulan ini | 23.672.048 | 131.208.778 | 230.984.755 |
| L1.13.PAJAK_TANGGUHAN | Beban (manfaat) pajak tangguhan | 0 | 0 | 0 |
| L1.13.UTANG_PPH | Utang (lebih bayar) PPh badan | -56.327.952 | -5.119.175 | 145.865.580 |
| L1.13.PPH_FINAL | Beban PPh final | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | Utang (dibayar di muka) PPh final | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | PPN keluaran | 722.315.689 | 539.575.427 | 897.467.699 |
| L1.13.DASAR_BELI_LAIN | Pembelian non-bahan kena PPN | 494.634.443 | 487.025.650 | 606.971.236 |
| L1.13.PPN_MASUKAN | PPN masukan | 488.111.474 | 715.236.184 | 674.477.660 |
| L1.13.SETOR_PPN | Setoran PPN | 150.000.000 | 234.204.216 | 0 |
| L1.13.SALDO_PPN | Saldo PPN kurang (lebih) bayar | 234.204.216 | -175.660.757 | 47.329.281 |
| L1.13.OCI_UKUR_ULANG | OCI pengukuran kembali imbalan kerja | 0 | 0 | 0 |
| L1.13.OCI_LINDUNG | OCI lindung nilai arus kas | 0 | 0 | 0 |
| L1.13.OCI | Penghasilan komprehensif lain | 0 | 0 | 0 |
| L1.13.AKUM_OCI | Akumulasi penghasilan komprehensif lain | 0 | 0 | 0 |
| L1.13.MODAL | Modal disetor | 8.000.000.000 | 8.000.000.000 | 8.000.000.000 |
| L1.13.SALDO_LABA | Saldo laba | 5.106.528.169 | 5.566.722.926 | 5.880.668.875 |
| L1.15.PENDAPATAN | Pendapatan bersih | 6.274.516.738 | 5.241.704.389 | 8.539.220.819 |
| L1.15.HPP | Beban pokok penjualan | 5.713.254.124 | 4.294.431.637 | 6.882.068.965 |
| L1.15.LABA_KOTOR | Laba kotor | 561.262.614 | 947.272.752 | 1.657.151.854 |
| L1.15.BEBAN_JUAL | Beban penjualan | 267.665.919 | 181.244.601 | 344.974.886 |
| L1.15.BEBAN_UMUM | Beban umum dan administrasi | 119.296.478 | 119.424.615 | 119.553.393 |
| L1.15.LAIN | Pendapatan (beban) lain-lain | 0 | 3.000.000 | -83.333.333 |
| L1.15.EBIT | Laba usaha | 174.300.216 | 649.603.535 | 1.109.290.241 |
| L1.15.PENY_TOTAL | Penyusutan | 77.777.778 | 115.317.517 | 106.984.184 |
| L1.15.EBITDA | Laba usaha sebelum penyusutan (EBITDA) | 252.077.994 | 764.921.052 | 1.216.274.425 |
| L1.15.KEUANGAN | Beban keuangan bersih | 71.700.000 | 58.200.000 | 64.359.537 |
| L1.15.LSP | Laba sebelum pajak | 102.600.216 | 591.403.535 | 1.044.930.704 |
| L1.15.LABA_BERSIH | Laba bersih | 78.928.169 | 460.194.758 | 813.945.949 |
| L1.15.LABA_KOMPREHENSIF | Laba komprehensif | 78.928.169 | 460.194.758 | 813.945.949 |
| L1.15.KAS | Kas dan setara kas | 1.214.403.481 | 2.849.649.395 | 1.000.000.000 |
| L1.15.MK_ASET | Aset modal kerja | 14.753.885.076 | 15.911.147.991 | 19.875.012.079 |
| L1.15.MK_LIAB | Liabilitas modal kerja | 5.883.982.610 | 8.485.979.165 | 7.602.560.659 |
| L1.15.TOTAL_ASET | Jumlah aset | 24.890.510.779 | 28.568.655.831 | 30.042.553.007 |
| L1.15.TOTAL_LIAB | Jumlah liabilitas | 11.783.982.610 | 15.001.932.905 | 16.161.884.131 |
| L1.15.EKUITAS | Ekuitas | 13.106.528.169 | 13.566.722.926 | 13.880.668.875 |
| L1.15.AK_OPERASI | Arus kas operasi | 714.403.481 | 2.020.245.914 | -3.843.019.128 |
| L1.15.AK_INVESTASI | Arus kas investasi | -400.000.000 | -250.000.000 | 450.000.000 |
| L1.15.AK_PENDANAAN_DASAR | Arus kas pendanaan sebelum rekening koran | -100.000.000 | -135.000.000 | -627.840.463 |
| L1.15.AK_PENDANAAN | Arus kas pendanaan | -1.100.000.000 | -135.000.000 | 1.543.369.732 |
| L1.15.ARUS_KAS_BERSIH | Arus kas bersih | -785.596.519 | 1.635.245.914 | -1.849.649.395 |
| AKUN:KAS | saldo akun TB | 1.214.403.481 | 2.849.649.395 | 1.000.000.000 |
| AKUN:PIUTANG | saldo akun TB | 9.279.397.587 | 7.811.906.440 | 11.741.790.797 |
| AKUN:CKPN | saldo akun TB | -140.960.590 | -120.065.808 | -180.141.712 |
| AKUN:PERS_BAHAN | saldo akun TB | 3.940.841.775 | 5.410.799.781 | 5.421.203.339 |
| AKUN:PERS_WIP | saldo akun TB | 287.428.136 | 335.315.910 | 386.680.110 |
| AKUN:PERS_JADI | saldo akun TB | 1.309.149.712 | 2.391.757.163 | 2.155.946.730 |
| AKUN:PERS_IKUTAN | saldo akun TB | 23.028.456 | 31.434.505 | 29.625.551 |
| AKUN:ASET_TETAP | saldo akun TB | 13.000.000.000 | 13.650.000.000 | 12.750.000.000 |
| AKUN:AKUM | saldo akun TB | -4.477.777.778 | -4.561.805.556 | -4.270.833.333 |
| AKUN:ADP | saldo akun TB | 400.000.000 | 0 | 0 |
| AKUN:ROU | saldo akun TB | 0 | 719.664.000 | 688.374.261 |
| AKUN:PREPAID | saldo akun TB | 55.000.000 | 50.000.000 | 45.000.000 |
| AKUN:K3_ASET_KONTRAK | saldo akun TB | 0 | 0 | 274.907.265 |
| AKUN:K3_LIAB_KONTRAK | saldo akun TB | -441.989.528 | -105.516.290 | 0 |
| AKUN:UTANG_USAHA | saldo akun TB | -4.036.365.409 | -7.227.382.234 | -6.250.073.812 |
| AKUN:UTANG_LAIN | saldo akun TB | -352.466.931 | -384.228.451 | -432.515.955 |
| AKUN:AKRUAL | saldo akun TB | -53.352.103 | -64.930.422 | -66.607.143 |
| AKUN:UTANG_THR | saldo akun TB | -224.885.000 | -249.770.000 | 0 |
| AKUN:UTANG_GAJI | saldo akun TB | -56.317.639 | -70.262.169 | -65.669.150 |
| AKUN:UTANG_BPJS | saldo akun TB | -9.844.738 | -10.899.531 | -9.844.738 |
| AKUN:UTANG_BONUS | saldo akun TB | -24.885.000 | -49.770.000 | -74.655.000 |
| AKUN:LIAB_IMBALAN | saldo akun TB | -506.000.000 | -504.000.000 | -510.000.000 |
| AKUN:LIAB_SEWA | saldo akun TB | 0 | -715.953.740 | -688.113.277 |
| AKUN:UTANG_BANK | saldo akun TB | -5.900.000.000 | -5.800.000.000 | -7.871.210.195 |
| AKUN:UTANG_PPN | saldo akun TB | -722.315.689 | -1.027.686.900 | -1.925.154.599 |
| AKUN:PPN_MASUK | saldo akun TB | 488.111.474 | 1.203.347.658 | 1.877.825.318 |
| AKUN:UTANG_PPH | saldo akun TB | -23.672.048 | -154.880.825 | -385.865.580 |
| AKUN:PPH25 | saldo akun TB | 80.000.000 | 160.000.000 | 240.000.000 |
| AKUN:MODAL | saldo akun TB | -8.000.000.000 | -8.000.000.000 | -8.000.000.000 |
| AKUN:PENJUALAN | saldo akun TB | -6.528.172.500 | -11.431.482.000 | -19.606.707.000 |
| AKUN:POTONGAN | saldo akun TB | 107.802.135 | 187.964.500 | 321.828.630 |
| AKUN:KLAIM | saldo akun TB | 11.380.658 | 20.332.570 | 35.152.755 |
| AKUN:RETUR | saldo akun TB | 12.501.001 | 21.653.006 | 36.973.899 |
| AKUN:K3_PDPT_PROGRES | saldo akun TB | 291.989.528 | -44.483.710 | -424.907.265 |
| AKUN:PDPT_SAMPINGAN | saldo akun TB | -170.017.558 | -270.205.492 | -417.782.964 |
| AKUN:HPP | saldo akun TB | 5.509.276.159 | 9.709.282.785 | 16.453.232.385 |
| AKUN:IDLE | saldo akun TB | 44.994.403 | 44.994.403 | 44.994.403 |
| AKUN:BIAYA_DISERAP | saldo akun TB | -636.419.051 | -1.432.370.221 | -2.291.227.116 |
| AKUN:AFKIR | saldo akun TB | 3.633.392 | 5.683.038 | 9.429.370 |
| AKUN:HPP_IKUTAN | saldo akun TB | 155.350.170 | 247.725.535 | 382.098.568 |
| AKUN:ENERGI | saldo akun TB | 89.174.687 | 202.699.461 | 340.276.610 |
| AKUN:OVH_LISTRIK | saldo akun TB | 71.148.271 | 145.681.117 | 230.607.926 |
| AKUN:OVH_AIR | saldo akun TB | 7.088.218 | 14.413.799 | 22.444.095 |
| AKUN:OVH_PEML_MESIN | saldo akun TB | 101.564.362 | 207.674.989 | 327.677.902 |
| AKUN:OVH_PEML_BANG | saldo akun TB | 8.040.000 | 16.120.200 | 24.240.801 |
| AKUN:OVH_RT_PABRIK | saldo akun TB | 6.030.000 | 12.090.150 | 18.180.601 |
| AKUN:OVH_MUTU | saldo akun TB | 10.050.000 | 20.150.250 | 30.301.001 |
| AKUN:OVH_ASURANSI_PABRIK | saldo akun TB | 12.060.000 | 24.180.300 | 36.361.202 |
| AKUN:GAJI_POKOK | saldo akun TB | 313.026.000 | 626.052.000 | 939.078.000 |
| AKUN:UPAH_HARIAN | saldo akun TB | 36.143.360 | 116.585.509 | 210.708.239 |
| AKUN:THR | saldo akun TB | 24.885.000 | 49.770.000 | 74.655.000 |
| AKUN:BONUS | saldo akun TB | 24.885.000 | 49.770.000 | 74.655.000 |
| AKUN:BPJS_KES | saldo akun TB | 11.944.800 | 23.889.600 | 35.834.400 |
| AKUN:BPJS_JHT | saldo akun TB | 11.048.940 | 22.097.880 | 33.146.820 |
| AKUN:BPJS_JKK | saldo akun TB | 716.688 | 1.433.376 | 2.150.064 |
| AKUN:BPJS_JKM | saldo akun TB | 895.860 | 1.791.720 | 2.687.580 |
| AKUN:BPJS_JP | saldo akun TB | 5.912.400 | 11.824.800 | 17.737.200 |
| AKUN:IMBALAN | saldo akun TB | 6.000.000 | 12.000.000 | 18.000.000 |
| AKUN:PENY | saldo akun TB | 77.777.778 | 161.805.556 | 237.500.000 |
| AKUN:PENY_ROU | saldo akun TB | 0 | 31.289.739 | 62.579.478 |
| AKUN:KIRIM | saldo akun TB | 140.200.000 | 245.500.000 | 417.550.000 |
| AKUN:KOMISI | saldo akun TB | 41.544.992 | 71.960.156 | 122.876.590 |
| AKUN:PROMOSI | saldo akun TB | 10.050.000 | 20.150.250 | 30.301.001 |
| AKUN:CKPN_BEBAN | saldo akun TB | 13.960.590 | -6.934.192 | 53.141.712 |
| AKUN:JUAL_KHUSUS | saldo akun TB | 13.601.405 | 21.616.439 | 33.422.637 |
| AKUN:AMORT_PREPAID | saldo akun TB | 5.000.000 | 10.000.000 | 15.000.000 |
| AKUN:LABA_JUAL_ASET | saldo akun TB | 0 | 0 | 83.333.333 |
| AKUN:LAIN_LAIN | saldo akun TB | 0 | -3.000.000 | -3.000.000 |
| AKUN:BUNGA_BANK | saldo akun TB | 72.500.000 | 131.500.000 | 189.500.000 |
| AKUN:BUNGA_SEWA | saldo akun TB | 0 | 0 | 7.159.537 |
| AKUN:PDPT_BUNGA | saldo akun TB | -800.000 | -1.600.000 | -2.400.000 |
| AKUN:PAJAK_KINI | saldo akun TB | 23.672.048 | 154.880.825 | 385.865.580 |
| AKUN:GA_SEWA_KANTOR | saldo akun TB | 9.045.000 | 18.135.225 | 27.270.901 |
| AKUN:GA_ATK | saldo akun TB | 1.507.500 | 3.022.538 | 4.545.150 |
| AKUN:GA_PROFESIONAL | saldo akun TB | 15.075.000 | 30.225.375 | 45.451.502 |

## 7. Pemeriksaan sendiri

- 124 identitas diperiksa dengan pecahan penuh; yang tidak nol: 0.
- tb_awal berjumlah nol dan selaras dengan saldo_awal; aset = liabilitas + ekuitas tiap bulan; kas akhir = kas awal + arus kas bersih = kas metode langsung.
- Neraca massa tiap produk dan tahap; mutasi ton dan rupiah barang jadi, bahan, scrap; kredit scrap = nilai masuk persediaan scrap; pool dasar = alokasi + menganggur; bagian mengikuti kegiatan dan SDM langsung habis teralokasi.
- Kontrak: neto kanal proyek + progres = kemajuan × nilai kontrak; aset dan liabilitas kontrak tidak bersamaan; mutasi posisi = progres.
- Shift tambahan rolling mill: 2027-01 0; 2027-02 1; 2027-03 1. Faktor serap / menganggur: 2027-01 0,817111 / 44.994.402,81; 2027-02 1 / 0,00; 2027-03 1 / 0,00.

## 8. Akun TB BIAYA_DISERAP (revisi 11; bagian O.2, K-34)

Pengurang beban, bersaldo kredit, tanpa saldo pembuka. Arus sebulan = minus jumlah semua produk dari upah langsung (K-33), energi proses (K-28), dan overhead per produk (K-32, K-29a). Bahan, beban menganggur, saldo WIP, dan kredit produk ikutan tidak ikut.

| Rp | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| Upah langsung ke produk | 208.645.760 | 252.944.549 | 266.625.130 |
| Energi proses | 89.174.687 | 113.524.774 | 137.577.149 |
| Overhead: alokasi sepuluh pool | 264.322.752 | 347.565.419 | 348.277.486 |
| Overhead: bagian mengikuti kegiatan | 74.275.851 | 81.916.430 | 106.377.130 |
| Biaya konversi bulan itu | 636.419.051 | 795.951.171 | 858.856.895 |
| **AKUN:BIAYA_DISERAP (kumulatif)** | -636.419.051 | -1.432.370.221 | -2.291.227.116 |
| Pemeriksaan arah kedua: SDM LANGSUNG + energi + sepuluh pool − menganggur | 636.419.051 | 795.951.171 | 858.856.895 |
| HPP + AFKIR + HPP_IKUTAN kumulatif | 5.668.259.721 | 9.962.691.358 | 16.844.760.323 |
| Pemakaian bahan kumulatif | 4.133.746.974 | 8.771.128.716 | 14.608.085.597 |
| Kenaikan WIP, barang jadi, dan ikutan sejak saldo pembuka | -898.093.697 | 240.807.579 | 54.552.390 |
| Akun laba rugi selain IDLE = − laba bersih kumulatif | -78.928.169 | -539.122.926 | -1.353.068.875 |

Kontrol TB (pecahan penuh, dijalankan `tulis.py` dan `hitung.py`): jumlah akun neraca termasuk saldo laba nol tiap bulan; jumlah akun laba rugi selain IDLE = minus laba bersih kumulatif; HPP + AFKIR + HPP_IKUTAN = bahan + biaya konversi − kenaikan persediaan; arus BIAYA_DISERAP cocok dari dua arah. Semua selisih nol.
