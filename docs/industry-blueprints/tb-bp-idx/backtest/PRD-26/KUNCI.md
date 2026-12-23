# KUNCI PRD-26: percetakan offset rekaan (kemasan karton lipat, label dan stiker, cetak komersial dan buku)

Disusun buta oleh penyusun kunci: hanya dari `KONTRAK.md`, `PRD-26/KEBIJAKAN.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan `masukan/*.csv` (masukan sudah ditetapkan, tidak diubah). Pola lapis umum dari hitung tangan PRD-03. Tidak ada registry, paket, `tertutup/`, mesin, atau keluaran mesin yang dibaca.

Angka di dokumen ini ditampilkan dengan pemisah ribuan titik dan desimal koma; hitungan memakai pecahan presisi penuh (K-01) dan hanya angka akhir di `kunci.csv` yang dibulatkan ke rupiah (`kunci_rinci.csv`: 6 desimal). Skrip: `/home/claude/skenario_prd26/kunci/hitung.py`, `tulis.py`, `kunci_md.py`.

## 1. Cerita bisnis

Sebuah percetakan offset rekaan berskala menengah. Satu lini proses dengan lima stasiun berurutan: **pra-cetak dan plate** (CTP), **potong plano**, **cetak** (mesin offset; satu shift cadangan bisa dibuka), **finishing** (laminasi, pons, lem; pekerja borongan), dan **uji dan kemas** (pemeriksaan; job yang gagal dicetak ulang). Tiga produk: **kemasan karton lipat** (6 up per lembar plano), **label dan stiker** (40 up), dan **cetak komersial dan buku** (dua lembar plano per pcs, jilid lewat jasa subkon). Empat kanal: pelanggan merek dan korporasi, penerbit dan agen, instansi dan lembaga, daring.

Horizon Januari sampai Maret 2027, semua bulan BP. Februari volume turun sekitar 15%, Maret naik sekitar 25% dari Januari. Harga kertas naik dari Rp2.800 ke Rp2.950 per lembar di Februari lalu turun ke Rp2.900 di Maret. Upah naik 6% mulai Januari; inflasi 0,4% per bulan. Mesin pons otomatis baru dibeli Januari (Rp350 jt) dan Februari (Rp150 jt), siap pakai Februari. Gudang kertas disewa mulai Februari (PSAK 116). Kendaraan distribusi dijual Maret. THR dibayar Maret; dividen Rp150 jt di Maret. Di Maret jam mesin cetak melebihi jam shift dasar sehingga satu shift tambahan dibuka; kas Maret turun di bawah minimum sehingga rekening koran ditarik. PPN Februari lebih bayar.

## 2. Angka masukan dalam bahasa biasa

### Kalender dan indeks (K-05, K-07)
| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 25 | 1,004000000 | 1,0600 |
| 2027-02 | 28 | 5 | 23 | 1,008016000 | 1,0600 |
| 2027-03 | 31 | 5 | 26 | 1,012048064 | 1,0600 |

Inflasi 0,4% per bulan (tarif bulanan, indeks termasuk bulan itu). Kenaikan upah 6% diisi di Januari. Skenario (SKEN_*) kosong.

### Penjualan (K-10 s.d. K-16)
| Produk | Harga job/pcs | Revisi ditagih per job × tarif | Pcs per job | Harga daftar (K-10a) | Afal dijual | Harga afal/pcs |
|---|---|---|---|---|---|---|
| kemasan karton lipat | 1.300 | 1,0 × 300.000 | 10.000 | 1.330,00 | 90% | 40 |
| label dan stiker | 185 | 0,5 × 200.000 | 40.000 | 187,50 | 80% | 2 |
| cetak komersial dan buku | 14.000 | 2,0 × 400.000 | 2.500 | 14.320,00 | 90% | 400 |

Revisi yang terjadi (3, 2, 4 per job) hanya memo; tidak masuk harga maupun biaya.

| Produk | Kanal | Volume Jan / Feb / Mar (pcs) | Potongan kanal | Klaim | Retur |
|---|---|---|---|---|---|
| kemasan karton lipat | pelanggan merek dan korporasi | 810.000 / 684.000 / 1.008.000 | 3% | 0,5% | 0,5% |
| kemasan karton lipat | daring | 90.000 / 76.000 / 112.000 | 5% | 0% | 1% |
| label dan stiker | pelanggan merek dan korporasi | 1.540.000 / 1.330.000 / 1.890.000 | 3% | 0,3% | 0,4% |
| label dan stiker | daring | 660.000 / 570.000 / 810.000 | 5% | 0% | 1% |
| cetak komersial dan buku | penerbit dan agen | 27.000 / 22.800 / 33.600 | 15% | 0% | 3% |
| cetak komersial dan buku | instansi dan lembaga | 13.500 / 11.400 / 16.800 | 2% | 0% | 0,5% |
| cetak komersial dan buku | daring | 4.500 / 3.800 / 5.600 | 5% | 0% | 2% |

| Kanal | Ongkos kirim/pcs | Komisi | Listing/bulan | Hari piutang | Cadangan | Porsi kena PPN |
|---|---|---|---|---|---|---|
| pelanggan merek dan korporasi | 5 | 0% | 0 | 45 | 1% | 100% |
| penerbit dan agen | 150 | 2% | 0 | 60 | 2% | 100% |
| instansi dan lembaga | 150 | 0% | 0 | 60 | 1% | 100% |
| daring | 10 | 0% | 5.000.000 | 7 | 0,5% | 100% |

Promosi dasar Rp12.000.000 × indeks inflasi. Tarif PPN 11%, porsi PPN masukan 90%, tarif PPh 22%.

### Stasiun dan kapasitas (K-20 s.d. K-22a, K-33)
| Stasiun | Golongan | Basis upah | Lini | Shift | Jam/shift | Henti lain | Jam setup × kali |
|---|---|---|---|---|---|---|---|
| pra-cetak dan plate | LAIN | BULANAN | 1 | 2 | 7,5 | 4% | 0,0 × 0 |
| potong plano | LAIN | JAM | 1 | 2 | 7,5 | 5% | 0,5 × 20 |
| cetak | CETAK | BULANAN | 1 | 2 | 7,5 | 5% | 2,0 × 6 |
| finishing | LAIN | BORONG | 2 | 2 | 7,5 | 5% | 1,5 × 30 |
| uji dan kemas | QC | JAM | 1 | 2 | 7,5 | 3% | 0,0 × 0 |

Utilisasi kapasitas normal 85%. Shift cadangan cetak 1, biaya per shift Rp35.000.000 (dasar Des 2026, × indeks upah). Tarif jam harian Rp22.000, tarif borongan finishing Rp4/pcs keluar (keduanya × indeks upah).

| Produk | Up | Lembar/jam cetak | Jam make-ready/job | Waste make-ready | Waste jalan | Reject potong | Reject finishing | Cetak ulang | Hari stok jadi | Hari BDP | Luas m² |
|---|---|---|---|---|---|---|---|---|---|---|---|
| kemasan karton lipat | 6,0 | 6.000 | 1,5 | 4% | 2% | 0,5% | 2% | 1% | 7 | 2 | 450 |
| label dan stiker | 40,0 | 7.000 | 1,0 | 5% | 2% | 0,5% | 2% | 0,5% | 10 | 2 | 200 |
| cetak komersial dan buku | 0,5 | 8.000 | 2,5 | 3% | 1,5% | 0,5% | 1,5% | 1% | 15 | 4 | 350 |

Jam mesin per unit masuk stasiun LAIN dan jam orang per unit masuk (semua stasiun):

| Produk | Stasiun | Jam mesin/unit masuk | Jam orang/unit masuk |
|---|---|---|---|
| kemasan karton lipat | pra-cetak dan plate | 0.000106 | 0.0002 |
| kemasan karton lipat | potong plano | 0.00011 | 0.00022 |
| kemasan karton lipat | cetak | 0.0001777778 | 0.0005 |
| kemasan karton lipat | finishing | 0.0002 | 0.0008 |
| kemasan karton lipat | uji dan kemas | 0 | 0.00033 |
| label dan stiker | pra-cetak dan plate | 2.1e-05 | 4e-05 |
| label dan stiker | potong plano | 1.67e-05 | 3.4e-05 |
| label dan stiker | cetak | 2.857143e-05 | 9e-05 |
| label dan stiker | finishing | 3.3e-05 | 0.00013 |
| label dan stiker | uji dan kemas | 0 | 5e-05 |
| cetak komersial dan buku | pra-cetak dan plate | 0.00068 | 0.0013 |
| cetak komersial dan buku | potong plano | 0.00133 | 0.0027 |
| cetak komersial dan buku | cetak | 0.00125 | 0.0035 |
| cetak komersial dan buku | finishing | 0.00167 | 0.0067 |
| cetak komersial dan buku | uji dan kemas | 0 | 0.0033 |

### Resep, bahan, energi (K-24 s.d. K-28)
| Produk | Kertas lembar/pcs | Plate/pcs | Tinta kg/pcs | Film m²/pcs | Lem/pcs | Subkon/pcs | Karton kemas/pcs | Pakai ulang kertas |
|---|---|---|---|---|---|---|---|---|
| kemasan karton lipat | 0.16666667 | 0.00053 | 0.00025 | 0.05 | 0.0004 | 0 | 0.0025 | 2% |
| label dan stiker | 0.025 | 0.000105 | 3e-05 | 0.005 | 0 | 0 | 0.00025 | 0% |
| cetak komersial dan buku | 2 | 0.0034 | 0.003 | 0.08 | 0.012 | 0.25 | 0.025 | 3% |

| Bahan | Basis pakai | Selisih pakai | Harga Jan / Feb / Mar | Hari stok | Stok awal | Nilai awal |
|---|---|---|---|---|---|---|
| kertas dan karton | MASUK | 1% | 2.800 / 2.950 / 2.900 | 20 | 230.000 | 644.000.000 |
| plate | BAGUS | 2% | 140.000 / 140.000 / 140.000 | 30 | 900 | 126.000.000 |
| tinta | PROSES | 3% | 115.000 / 115.000 / 115.000 | 30 | 500 | 57.500.000 |
| film dan varnish | PROSES | 2% | 1.400 / 1.400 / 1.400 | 30 | 70.000 | 98.000.000 |
| lem dan bahan finishing | BAGUS | 3% | 45.000 / 45.000 / 45.000 | 30 | 1.000 | 45.000.000 |
| jasa subkon | BAGUS | 0% | 4.500 / 4.500 / 4.500 | 0 | 0 | 0 |
| karton kemas | BAGUS | 1% | 7.500 / 7.500 / 7.500 | 20 | 3.000 | 22.500.000 |

Titik pakai basis PROSES: stasiun cetak (unit keluar cetak). Harga energi: listrik Rp1.450, gas Rp6.500 per satuan (× indeks inflasi). Pemakaian energi per unit keluar diisi per produk × stasiun × jenis (lihat `isian.csv`, L3.PRD26.ENERGI_STD).

### Overhead pabrik (K-29 s.d. K-32)
| Pool | Dasar/bulan | Tarif per jam mesin | Porsi variabel | Basis alokasi |
|---|---|---|---|---|
| SDM tidak langsung | dihitung | 0 | 0% | jo |
| staf pabrik | dihitung | 0 | 0% | jo |
| penyusutan pabrik | dihitung | 0 | 0% | jm |
| listrik pabrik | 30.000.000 | 20.000 | 50% | jm |
| air dan utilitas | 8.000.000 | 2.500 | 30% | jm |
| pemeliharaan mesin | 25.000.000 | 18.000 | 40% | jm |
| pemeliharaan bangunan | 6.000.000 | 0 | 0% | luas |
| rumah tangga pabrik | 5.000.000 | 0 | 0% | jo |
| mutu dan sanitasi | 7.000.000 | 0 | 0% | vol |
| asuransi pabrik | 5.000.000 | 0 | 0% | jm |

(jo = jam orang per produk, jm = jam mesin per produk, luas = luas per produk, vol = volume produksi.)

### SDM (K-50 s.d. K-58)
| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | THR | Bonus |
|---|---|---|---|---|---|---|
| LANGSUNG | 24 | 4.300.000 | 400.000 | 10% | 1 | 1 |
| TIDAK_LANGSUNG | 8 | 4.000.000 | 300.000 | 5% | 1 | 1 |
| STAF_PABRIK | 5 | 7.500.000 | 1.000.000 | 0% | 1 | 1 |
| JUAL | 6 | 5.500.000 | 1.200.000 | 0% | 1 | 1 |
| UMUM | 6 | 8.500.000 | 2.000.000 | 0% | 1 | 1 |

THR dibayar bulan 3, bonus bulan 12. BPJS: Kes 4% (batas Rp12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas Rp10 jt). Hari gaji belum dibayar 5, BPJS belum disetor 10, hari akrual 5. Imbalan kerja Rp5 jt/bulan; pesangon Rp8 jt di Februari.

### Lapis umum lain
- Beban umum dasar (keuangan dan umum): sewa kantor Rp8 jt, jasa profesional Rp12 jt, ATK Rp2 jt, × indeks inflasi.
- Aset tetap: mesin cetak offset dan CTP (Rp3.000 jt, akum Rp1.800 jt, 120 bln, mulai 2021-01); mesin potong dan finishing (Rp1.200 jt, akum Rp600 jt, 96 bln, 2023-01); mesin pons otomatis baru (capex Jan Rp350 jt + Feb Rp150 jt, siap Feb, 96 bln, sisa Rp30 jt); kendaraan distribusi (JUAL, Rp360 jt, akum Rp144 jt, 96 bln, sisa Rp72 jt, dijual Maret Rp220 jt); peralatan kantor (UMUM, Rp48 jt, akum Rp24 jt, 36 bln, 2025-07).
- Sewa gudang kertas: mulai Februari, 24 bulan, Rp12 jt/bulan di muka, diskonto 12%/tahun → nilai kini anuitas di muka = 12.000.000 × (1 − 1,01^−24) ÷ 0,01 × 1,01 = **257.469.853,56**.
- Biaya dibayar di muka: saldo awal Rp10 jt, bayar Rp24 jt di Januari, masa manfaat 12 bulan.
- Kredit investasi Rp1.500 jt (11%), cair Rp250 jt Januari, angsuran Rp25 jt/bulan. Rekening koran plafon Rp1.000 jt (14%), saldo awal nol. Kas minimum Rp350 jt.
- PPh: koreksi fiskal Rp2,5 jt/bulan, PPh 25 Rp10 jt/bulan. Pendapatan bunga Rp0,3 jt/bulan. Lain-lain Rp1,2 jt (pendapatan) di Februari. Dividen Rp150 jt Maret.

### Saldo pembuka 31 Des 2026
| Akun | Saldo (debit +, kredit −) |
|---|---|
| KAS | 1.000.000.000 |
| PIUTANG | 3.180.000.000 |
| CKPN | -39.650.000 |
| PREPAID | 10.000.000 |
| PERS_BAHAN | 993.000.000 |
| PERS_WIP | 145.000.000 |
| PERS_JADI | 596.500.000 |
| ASET_TETAP | 4.608.000.000 |
| AKUM | -2.568.000.000 |
| UTANG_USAHA | -1.300.000.000 |
| UTANG_LAIN | -220.000.000 |
| AKRUAL | -14.000.000 |
| UTANG_THR | -219.700.000 |
| UTANG_GAJI | -47.300.000 |
| UTANG_BPJS | -29.200.000 |
| LIAB_IMBALAN | -220.000.000 |
| UTANG_PPN | -80.000.000 |
| UTANG_BANK | -1.500.000.000 |
| MODAL | -3.000.000.000 |
| SALDO_LABA | -1.294.650.000 |

Saldo laba pembuka sesuai `saldo_awal.csv`; neraca pembuka seimbang (aset 7.924.850.000 = liabilitas 3.630.200.000 + ekuitas 4.294.650.000).

## 3. Langkah hitung per bulan

### Januari 2027 (2027-01; 31 hari kalender, 25 hari kerja)

#### a. Rencana barang jadi dan alur unit (K-23, K-21a)
- **kemasan karton lipat**: jual 900.000; target stok akhir = jual bulan berikut 760.000 × 7 ÷ 31 = 171.612,90; produksi = 900.000 + 171.612,90 − stok awal 230.000,00 = **841.612,90**; stok akhir 171.612,90.
  Input produksi = 841.612,90 ÷ [(1 − 0) × (1 − 0.005) × (1 − 0.06) × (1 − 0.02) × (1 − 0.01)] = **927.470,66**; unit rusak = 85.857,76. Unit masuk / keluar per stasiun: pra-cetak dan plate 927.470,66 / 927.470,66; potong plano 927.470,66 / 922.833,31; cetak 922.833,31 / 867.463,31; finishing 867.463,31 / 850.114,04; uji dan kemas 850.114,04 / 841.612,90.
- **label dan stiker**: jual 2.200.000; target stok akhir = jual bulan berikut 1.900.000 × 10 ÷ 31 = 612.903,23; produksi = 2.200.000 + 612.903,23 − stok awal 800.000,00 = **2.012.903,23**; stok akhir 612.903,23.
  Input produksi = 2.012.903,23 ÷ [(1 − 0) × (1 − 0.005) × (1 − 0.07) × (1 − 0.02) × (1 − 0.005)] = **2.230.836,34**; unit rusak = 217.933,11. Unit masuk / keluar per stasiun: pra-cetak dan plate 2.230.836,34 / 2.230.836,34; potong plano 2.230.836,34 / 2.219.682,16; cetak 2.219.682,16 / 2.064.304,41; finishing 2.064.304,41 / 2.023.018,32; uji dan kemas 2.023.018,32 / 2.012.903,23.
- **cetak komersial dan buku**: jual 45.000; target stok akhir = jual bulan berikut 38.000 × 15 ÷ 31 = 18.387,10; produksi = 45.000 + 18.387,10 − stok awal 25.000,00 = **38.387,10**; stok akhir 18.387,10.
  Input produksi = 38.387,10 ÷ [(1 − 0) × (1 − 0.005) × (1 − 0.045) × (1 − 0.015) × (1 − 0.01)] = **41.427,37**; unit rusak = 3.040,28. Unit masuk / keluar per stasiun: pra-cetak dan plate 41.427,37 / 41.427,37; potong plano 41.427,37 / 41.220,24; cetak 41.220,24 / 39.365,33; finishing 39.365,33 / 38.774,85; uji dan kemas 38.774,85 / 38.387,10.

#### b. Jam, utilisasi, shift tambahan (K-20, K-22, K-22a)
| Stasiun | Jam kotor | Henti total | Jam tersedia | Jam mesin | Utilisasi | Jam orang |
|---|---|---|---|---|---|---|
| pra-cetak dan plate | 375,00 | 4,0000% | 360,00 | 173,3301 | 48,1472% | 328,5832 |
| potong plano | 375,00 | 7,6667% | 346,25 | 194,3751 | 56,1372% | 391,7459 |
| cetak | 375,00 | 8,2000% | 344,25 | 279,0040 | 81,0469% | 805,4589 |
| finishing | 750,00 | 11,0000% | 667,50 | 307,3548 | 46,0457% | 1.226,0779 |
| uji dan kemas | 375,00 | 3,0000% | 363,75 | 0,0000 | 0,0000% | 509,6455 |

Jam mesin cetak per unit masuk: kemasan karton lipat = (1 ÷ 6) ÷ 6.000 + 1.5 ÷ 10.000 = 0.00017777778; label dan stiker = (1 ÷ 40) ÷ 7.000 + 1 ÷ 40.000 = 2.8571429e-05; cetak komersial dan buku = (1 ÷ 0.5) ÷ 8.000 + 2.5 ÷ 2.500 = 0.00125.
Utilisasi penentu = 81,0469%; faktor serap = min(1; 0,810469 ÷ 0,85) = **0,953493**.
Shift tambahan cetak: kekurangan = max(0; 279,0040 − 344,2500) = 0,0000 jam; jam satu shift = 25 × 7,5 × 1 × (1 − 0,082000) = 172,1250; shift dibuka = **0**; biaya = 0 × 35.000.000 × 1,06 = **0,00**.
Jam mesin / jam orang per produk: kemasan karton lipat 537,8856 / 1.825,4626; label dan stiker 215,6441 / 734,3638; cetak komersial dan buku 200,5344 / 701,6850.

#### c. Bahan (K-25 s.d. K-27)
| Bahan | Pakai | Target stok akhir | Beli (satuan) | Harga | Beli Rp | Harga rata-rata | Pakai Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|
| kertas dan karton | 290.503,1548 | 210.181,9788 | 270.685,1336 | 2.800 | 757.918.374,21 | 2.800,0000 | 813.408.833,56 | 588.509.540,65 |
| plate | 803,6843 | 854,1587 | 757,8430 | 140.000 | 106.098.025,97 | 140.000,0000 | 112.515.805,16 | 119.582.220,81 |
| tinta | 408,7977 | 444,2252 | 353,0228 | 115.000 | 40.597.624,25 | 115.000,0000 | 47.011.731,24 | 51.085.893,01 |
| film dan varnish | 57.980,7918 | 59.588,6014 | 47.569,3932 | 1.400 | 66.597.150,50 | 1.400,0000 | 81.173.108,52 | 83.424.041,98 |
| lem dan bahan finishing | 821,2090 | 939,6687 | 760,8777 | 45.000 | 34.239.496,98 | 45.000,0000 | 36.954.406,45 | 42.285.090,53 |
| jasa subkon | 9.596,7742 | 0,0000 | 9.596,7742 | 4.500 | 43.185.483,87 | 4.500,0000 | 43.185.483,87 | 0,00 |
| karton kemas | 3.602,6048 | 2.589,5983 | 3.192,2031 | 7.500 | 23.941.523,25 | 7.500,0000 | 27.019.536,29 | 19.421.986,96 |

Pakai = basis × resep × (1 + selisih); basis MASUK = input produksi × (1 − pakai ulang); PROSES = unit keluar cetak; BAGUS = volume produksi. Target stok = pakai bulan berikut × hari stok ÷ hari kalender; beli = pakai + target − stok awal; rata-rata = (nilai awal + beli Rp) ÷ (stok awal + beli).

#### d. SDM (K-51 s.d. K-58)
| Kelompok | Dasar upah/orang | Gaji (+lembur) | Upah harian/borongan/shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.982.000,00 | 131.524.800,00 | 33.366.934,62 | 9.964.000,00 | 9.964.000,00 | 12.243.763,20 | 197.063.497,82 | 26.595.441,07 | 3.949.601,03 |
| TIDAK_LANGSUNG | 4.558.000,00 | 38.287.200,00 | 0,00 | 3.038.666,67 | 3.038.666,67 | 3.733.913,60 | 48.098.446,93 | 6.175.354,84 | 1.204.488,26 |
| STAF_PABRIK | 9.010.000,00 | 45.050.000,00 | 0,00 | 3.754.166,67 | 3.754.166,67 | 4.613.120,00 | 57.171.453,33 | 7.266.129,03 | 1.488.103,23 |
| JUAL | 7.102.000,00 | 42.612.000,00 | 0,00 | 3.551.000,00 | 3.551.000,00 | 4.363.468,80 | 54.077.468,80 | 6.872.903,23 | 1.407.570,58 |
| UMUM | 11.130.000,00 | 66.780.000,00 | 0,00 | 5.565.000,00 | 5.565.000,00 | 6.702.672,00 | 84.612.672,00 | 10.770.967,74 | 2.162.152,26 |

Upah harian dan borongan LANGSUNG = upah variabel 33.366.934,62 (jam orang potong plano dan uji dan kemas × 22.000 + unit keluar finishing × 4, × 1,06) + biaya shift 0,00. 

#### e. Energi, pool, upah langsung, biaya produk (K-28 s.d. K-35)
Pool penyusutan pabrik = penyusutan aset PABRIK 37.500.000,00 + penyusutan hak guna gudang 0,00 = 37.500.000,00.

| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 48.098.446,93 | 0,00 | 48.098.446,93 | 45.861.543,83 | 0,00 |
| staf pabrik | 57.171.453,33 | 0,00 | 57.171.453,33 | 54.512.594,07 | 0,00 |
| penyusutan pabrik | 37.500.000,00 | 0,00 | 37.500.000,00 | 35.755.996,37 | 0,00 |
| listrik pabrik | 30.120.000,00 | 15.060.000,00 | 15.060.000,00 | 14.359.608,14 | 19.157.606,16 |
| air dan utilitas | 8.032.000,00 | 2.409.600,00 | 5.622.400,00 | 5.360.920,37 | 2.394.700,77 |
| pemeliharaan mesin | 25.100.000,00 | 10.040.000,00 | 15.060.000,00 | 14.359.608,14 | 17.241.845,54 |
| pemeliharaan bangunan | 6.024.000,00 | 0,00 | 6.024.000,00 | 5.743.843,26 | 0,00 |
| rumah tangga pabrik | 5.020.000,00 | 0,00 | 5.020.000,00 | 4.786.536,05 | 0,00 |
| mutu dan sanitasi | 7.028.000,00 | 0,00 | 7.028.000,00 | 6.701.150,47 | 0,00 |
| asuransi pabrik | 5.020.000,00 | 0,00 | 5.020.000,00 | 4.786.536,05 | 0,00 |

Bagian mengikuti kegiatan = tarif × jam mesin semua produk 954,0641 × indeks 1,004000; jumlah 38.794.152,47. Beban kapasitas menganggur = Σ(tetap − terserap) = **9.375.963,53**.
Upah langsung: biaya SDM LANGSUNG 197.063.497,82 − upah variabel 33.366.934,62 − shift 0,00 = sisa 163.696.563,20, dibagi menurut jam orang.

| Produk | Bahan | Upah: variabel + shift + sisa | Energi | Overhead pool + kegiatan | Biaya produksi | BDP akhir | Biaya selesai | Biaya/pcs | Beban pokok | Barang jadi akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| kemasan karton lipat | 611.267.697,90 | 14.904.916,66 + 0,00 + 91.620.700,48 = 106.525.617,14 | 29.475.850,52 | 120.972.997,65 + 21.871.503,44 | 890.113.666,65 | 57.426.688,17 | 897.686.978,48 | 1.052,3268 | 947.094.121,00 | 180.592.857,48 |
| label dan stiker | 213.788.174,72 | 12.705.222,54 + 0,00 + 36.858.012,12 = 49.563.234,66 | 12.118.204,72 | 52.574.148,06 + 8.768.518,99 | 336.812.281,15 | 21.729.824,59 | 335.082.456,56 | 156,0958 | 343.410.820,38 | 95.671.636,18 |
| cetak komersial dan buku | 336.213.032,48 | 5.756.795,42 + 0,00 + 35.217.850,60 = 40.974.646,02 | 9.488.205,93 | 46.190.791,03 + 8.154.130,03 | 441.020.805,49 | 56.905.910,39 | 444.114.895,11 | 11.147,6141 | 501.642.635,46 | 204.972.259,65 |

BDP akhir = biaya produksi × hari BDP ÷ hari kalender; biaya selesai = biaya + BDP awal − BDP akhir; biaya/pcs = (barang jadi awal Rp + selesai) ÷ (stok awal + produksi).

#### f. Pendapatan dan laba rugi (K-10 s.d. K-16, K-37, K-40 s.d. K-45, K-100)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| kemasan karton lipat | pelanggan merek dan korporasi | 1.077.300.000,00 | 32.319.000,00 | 5.386.500,00 | 5.224.905,00 | 1.034.369.595,00 |
| kemasan karton lipat | daring | 119.700.000,00 | 5.985.000,00 | 0,00 | 1.137.150,00 | 112.577.850,00 |
| label dan stiker | pelanggan merek dan korporasi | 288.750.000,00 | 8.662.500,00 | 866.250,00 | 1.120.350,00 | 278.100.900,00 |
| label dan stiker | daring | 123.750.000,00 | 6.187.500,00 | 0,00 | 1.175.625,00 | 116.386.875,00 |
| cetak komersial dan buku | penerbit dan agen | 386.640.000,00 | 57.996.000,00 | 0,00 | 9.859.320,00 | 318.784.680,00 |
| cetak komersial dan buku | instansi dan lembaga | 193.320.000,00 | 3.866.400,00 | 0,00 | 947.268,00 | 188.506.332,00 |
| cetak komersial dan buku | daring | 64.440.000,00 | 3.222.000,00 | 0,00 | 1.224.360,00 | 59.993.640,00 |

Penjualan afal = unit rusak × porsi dijual × harga afal: kemasan karton lipat 85.857,76 × 0.9 × 40 = 3.090.879,30; label dan stiker 217.933,11 × 0.8 × 2 = 348.692,98; cetak komersial dan buku 3.040,28 × 0.9 × 400 = 1.094.499,29.

- Pendapatan bersih = neto 2.108.719.872,00 + afal 4.534.071,57 = **2.113.253.943,57**
- Beban pokok = Σ beban pokok produk 1.792.147.576,84 + kapasitas menganggur 9.375.963,53 = **1.801.523.540,37**; laba kotor **311.730.403,20**
- Beban penjualan = kirim 25.370.000,00 + komisi 6.375.693,60 + promosi 12.048.000,00 + listing 5.000.000,00 + SDM JUAL 54.077.468,80 + penyusutan JUAL 3.000.000,00 + beban kerugian piutang -392.856,27 = **105.478.306,13**
- Beban umum = beban umum tunai 22.088.000,00 + SDM UMUM 84.612.672,00 + penyusutan UMUM 1.333.333,33 + imbalan kerja 5.000.000,00 + amortisasi dibayar di muka 2.833.333,33 = **115.867.338,67**
- Lain-lain = laba pelepasan 0,00 + input lain-lain 0,00 = **0,00**; laba usaha **90.384.758,40**; penyusutan total 41.833.333,33; EBITDA **132.218.091,74**
- Beban keuangan = bunga kredit investasi 13.750.000,00 + bunga rekening koran 0,00 + bunga sewa 0,00 − pendapatan bunga 300.000,00 = **13.450.000,00**
- Laba sebelum pajak **76.934.758,40**; PKP kumulatif 79.434.758,40 (termasuk koreksi kumulatif); PPh tahun berjalan 17.475.646,85; beban pajak kini **17.475.646,85**; laba bersih **59.459.111,56**

#### g. Pajak dan modal kerja (K-80 s.d. K-96)
- PPN keluaran = (neto 2.108.719.872,00 + afal 4.534.071,57) × 11% = 232.457.933,79
- Dasar non-bahan = beban umum tunai 22.088.000,00 + pool 4–10 dibayar 125.138.152,47 + energi 51.082.261,17 + kirim 25.370.000,00 + promosi 12.048.000,00 + listing 5.000.000,00 = 240.726.413,64
- PPN masukan = (beli bahan 1.072.577.679,04 + non-bahan 240.726.413,64 + capex 350.000.000,00) × 11% × 90% = 164.667.105,18
- Saldo PPN = 80.000.000,00 + 232.457.933,79 − 164.667.105,18 − setor 80.000.000,00 = **67.790.828,62**
- Utang PPh = 0,00 + 17.475.646,85 − PPh 25 10.000.000,00 = **7.475.646,85**
- Piutang per kanal = neto × 1,11 × DSO ÷ hari: pelanggan merek dan korporasi 2.114.771.007,27 (cadangan 21.147.710,07); penerbit dan agen 684.872.893,16 (cadangan 13.697.457,86); instansi dan lembaga 404.984.571,33 (cadangan 4.049.845,71); daring 72.426.016,00 (cadangan 362.130,08)
- Utang bahan = 1.072.577.679,04 × 1,099 × 30 ÷ 31 = 1.140.738.260,58; utang lain = 240.726.413,64 × 1,099 × 20 ÷ 31 = 170.682.792,64; akrual = (22.088.000,00 + 176.220.413,64) × 5 ÷ 31 = 31.985.228,01
- Persediaan = bahan 904.308.773,94 + BDP 136.062.423,15 + barang jadi 481.236.753,31; dibayar di muka 31.166.666,67
- Aset modal kerja **4.790.571.961,09**; liabilitas modal kerja **1.983.011.134,62** (utang THR 245.572.833,33, gaji 57.680.795,91, BPJS 10.211.915,35, bonus 25.872.833,33, imbalan 225.000.000,00, PPh 7.475.646,85, PPN 67.790.828,62)

#### h. Arus kas dan neraca (K-102, K-103)
- Operasi = laba bersih 59.459.111,56 + penyusutan 41.833.333,33 − laba pelepasan 0,00 − kenaikan aset MK (4.790.571.961,09 − 4.884.850.000,00) + kenaikan liabilitas MK (1.983.011.134,62 − 2.130.200.000,00) = **48.381.618,42**
- Investasi = hasil jual 0,00 − capex 350.000.000,00 = **-350.000.000,00**
- Pendanaan sebelum revolver = cair 250.000.000,00 − angsuran 25.000.000,00 − pokok sewa 0,00 − dividen 0,00 = **225.000.000,00**
- Kas sebelum revolver = 1.000.000.000,00 + 48.381.618,42 + -350.000.000,00 + 225.000.000,00 = 923.381.618,42; kas minimum 350.000.000 → revolver 0,00; pendanaan **225.000.000,00**; kas akhir **923.381.618,42** (kas metode langsung 923.381.618,42)
- Aset tetap: harga 4.608.000.000,00 − akumulasi 2.609.833.333,33 + AdP 350.000.000,00; hak guna 0,00; liabilitas sewa 0,00; pinjaman kredit investasi 1.725.000.000,00, rekening koran 0,00
- Jumlah aset **8.062.120.246,17** = liabilitas **3.708.011.134,62** + ekuitas **4.354.109.111,56** (modal 3.000.000.000,00, saldo laba 1.294.650.000,00 + 59.459.111,56 − 0,00 = 1.354.109.111,56)

### Februari 2027 (2027-02; 28 hari kalender, 23 hari kerja)

#### a. Rencana barang jadi dan alur unit (K-23, K-21a)
- **kemasan karton lipat**: jual 760.000; target stok akhir = jual bulan berikut 1.120.000 × 7 ÷ 28 = 280.000,00; produksi = 760.000 + 280.000,00 − stok awal 171.612,90 = **868.387,10**; stok akhir 280.000,00.
  Input produksi = 868.387,10 ÷ [(1 − 0) × (1 − 0.005) × (1 − 0.06) × (1 − 0.02) × (1 − 0.01)] = **956.976,24**; unit rusak = 88.589,15. Unit masuk / keluar per stasiun: pra-cetak dan plate 956.976,24 / 956.976,24; potong plano 956.976,24 / 952.191,36; cetak 952.191,36 / 895.059,88; finishing 895.059,88 / 877.158,68; uji dan kemas 877.158,68 / 868.387,10.
- **label dan stiker**: jual 1.900.000; target stok akhir = jual bulan berikut 2.700.000 × 10 ÷ 28 = 964.285,71; produksi = 1.900.000 + 964.285,71 − stok awal 612.903,23 = **2.251.382,49**; stok akhir 964.285,71.
  Input produksi = 2.251.382,49 ÷ [(1 − 0) × (1 − 0.005) × (1 − 0.07) × (1 − 0.02) × (1 − 0.005)] = **2.495.135,29**; unit rusak = 243.752,80. Unit masuk / keluar per stasiun: pra-cetak dan plate 2.495.135,29 / 2.495.135,29; potong plano 2.495.135,29 / 2.482.659,61; cetak 2.482.659,61 / 2.308.873,44; finishing 2.308.873,44 / 2.262.695,97; uji dan kemas 2.262.695,97 / 2.251.382,49.
- **cetak komersial dan buku**: jual 38.000; target stok akhir = jual bulan berikut 56.000 × 15 ÷ 28 = 30.000,00; produksi = 38.000 + 30.000,00 − stok awal 18.387,10 = **49.612,90**; stok akhir 30.000,00.
  Input produksi = 49.612,90 ÷ [(1 − 0) × (1 − 0.005) × (1 − 0.045) × (1 − 0.015) × (1 − 0.01)] = **53.542,27**; unit rusak = 3.929,36. Unit masuk / keluar per stasiun: pra-cetak dan plate 53.542,27 / 53.542,27; potong plano 53.542,27 / 53.274,56; cetak 53.274,56 / 50.877,20; finishing 50.877,20 / 50.114,04; uji dan kemas 50.114,04 / 49.612,90.

#### b. Jam, utilisasi, shift tambahan (K-20, K-22, K-22a)
| Stasiun | Jam kotor | Henti total | Jam tersedia | Jam mesin | Utilisasi | Jam orang |
|---|---|---|---|---|---|---|
| pra-cetak dan plate | 345,00 | 4,0000% | 331,20 | 190,2461 | 57,4414% | 360,8056 |
| potong plano | 345,00 | 7,8986% | 317,75 | 218,1474 | 68,6538% | 439,9335 |
| cetak | 345,00 | 8,4783% | 315,75 | 306,8048 | 97,1670% | 885,9960 |
| finishing | 690,00 | 11,5217% | 610,50 | 340,1697 | 55,7199% | 1.357,0787 |
| uji dan kemas | 345,00 | 3,0000% | 334,65 | 0,0000 | 0,0000% | 567,9735 |

Jam mesin cetak per unit masuk: kemasan karton lipat = (1 ÷ 6) ÷ 6.000 + 1.5 ÷ 10.000 = 0.00017777778; label dan stiker = (1 ÷ 40) ÷ 7.000 + 1 ÷ 40.000 = 2.8571429e-05; cetak komersial dan buku = (1 ÷ 0.5) ÷ 8.000 + 2.5 ÷ 2.500 = 0.00125.
Utilisasi penentu = 97,1670%; faktor serap = min(1; 0,971670 ÷ 0,85) = **1,000000**.
Shift tambahan cetak: kekurangan = max(0; 306,8048 − 315,7500) = 0,0000 jam; jam satu shift = 23 × 7,5 × 1 × (1 − 0,084783) = 157,8750; shift dibuka = **0**; biaya = 0 × 35.000.000 × 1,06 = **0,00**.
Jam mesin / jam orang per produk: kemasan karton lipat 554,9973 / 1.883,5360; label dan stiker 241,1926 / 821,3677; cetak komersial dan buku 259,1781 / 906,8836.

#### c. Bahan (K-25 s.d. K-27)
| Bahan | Pakai | Target stok akhir | Beli (satuan) | Harga | Beli Rp | Harga rata-rata | Pakai Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|
| kertas dan karton | 325.782,0671 | 274.219,8093 | 389.819,8977 | 2.950 | 1.149.968.698,11 | 2.897,4547 | 943.938.771,73 | 794.539.467,03 |
| plate | 882,6307 | 1.129,4344 | 1.157,9063 | 140.000 | 162.106.885,32 | 140.000,0000 | 123.568.294,84 | 158.120.811,29 |
| tinta | 459,0327 | 579,5570 | 594,3645 | 115.000 | 68.351.923,06 | 115.000,0000 | 52.788.756,11 | 66.649.059,96 |
| film dan varnish | 61.574,8881 | 80.921,5057 | 82.907,7924 | 1.400 | 116.070.909,37 | 1.400,0000 | 86.204.843,38 | 113.290.107,97 |
| lem dan bahan finishing | 970,9910 | 1.185,5917 | 1.216,9140 | 45.000 | 54.761.129,75 | 45.000,0000 | 43.694.593,55 | 53.351.626,73 |
| jasa subkon | 12.403,2258 | 0,0000 | 12.403,2258 | 4.500 | 55.814.516,13 | 4.500,0000 | 55.814.516,13 | 0,00 |
| karton kemas | 4.013,8773 | 3.398,9010 | 4.823,1800 | 7.500 | 36.173.850,36 | 7.500,0000 | 30.104.079,78 | 25.491.757,53 |

Pakai = basis × resep × (1 + selisih); basis MASUK = input produksi × (1 − pakai ulang); PROSES = unit keluar cetak; BAGUS = volume produksi. Target stok = pakai bulan berikut × hari stok ÷ hari kalender; beli = pakai + target − stok awal; rata-rata = (nilai awal + beli Rp) ÷ (stok awal + beli).

#### d. SDM (K-51 s.d. K-58)
| Kelompok | Dasar upah/orang | Gaji (+lembur) | Upah harian/borongan/shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.982.000,00 | 131.524.800,00 | 37.029.858,63 | 9.964.000,00 | 9.964.000,00 | 12.243.763,20 | 200.726.421,83 | 30.099.046,18 | 4.372.772,57 |
| TIDAK_LANGSUNG | 4.558.000,00 | 38.287.200,00 | 0,00 | 3.038.666,67 | 3.038.666,67 | 3.733.913,60 | 48.098.446,93 | 6.837.000,00 | 1.333.540,57 |
| STAF_PABRIK | 9.010.000,00 | 45.050.000,00 | 0,00 | 3.754.166,67 | 3.754.166,67 | 4.613.120,00 | 57.171.453,33 | 8.044.642,86 | 1.647.542,86 |
| JUAL | 7.102.000,00 | 42.612.000,00 | 0,00 | 3.551.000,00 | 3.551.000,00 | 4.363.468,80 | 54.077.468,80 | 7.609.285,71 | 1.558.381,71 |
| UMUM | 11.130.000,00 | 66.780.000,00 | 0,00 | 5.565.000,00 | 5.565.000,00 | 6.702.672,00 | 84.612.672,00 | 11.925.000,00 | 2.393.811,43 |

Upah harian dan borongan LANGSUNG = upah variabel 37.029.858,63 (jam orang potong plano dan uji dan kemas × 22.000 + unit keluar finishing × 4, × 1,06) + biaya shift 0,00. 

#### e. Energi, pool, upah langsung, biaya produk (K-28 s.d. K-35)
Pool penyusutan pabrik = penyusutan aset PABRIK 42.395.833,33 + penyusutan hak guna gudang 10.727.910,57 = 53.123.743,90.

| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 48.098.446,93 | 0,00 | 48.098.446,93 | 48.098.446,93 | 0,00 |
| staf pabrik | 57.171.453,33 | 0,00 | 57.171.453,33 | 57.171.453,33 | 0,00 |
| penyusutan pabrik | 53.123.743,90 | 0,00 | 53.123.743,90 | 53.123.743,90 | 0,00 |
| listrik pabrik | 30.240.480,00 | 15.120.240,00 | 15.120.240,00 | 15.120.240,00 | 21.276.555,52 |
| air dan utilitas | 8.064.128,00 | 2.419.238,40 | 5.644.889,60 | 5.644.889,60 | 2.659.569,44 |
| pemeliharaan mesin | 25.200.400,00 | 10.080.160,00 | 15.120.240,00 | 15.120.240,00 | 19.148.899,97 |
| pemeliharaan bangunan | 6.048.096,00 | 0,00 | 6.048.096,00 | 6.048.096,00 | 0,00 |
| rumah tangga pabrik | 5.040.080,00 | 0,00 | 5.040.080,00 | 5.040.080,00 | 0,00 |
| mutu dan sanitasi | 7.056.112,00 | 0,00 | 7.056.112,00 | 7.056.112,00 | 0,00 |
| asuransi pabrik | 5.040.080,00 | 0,00 | 5.040.080,00 | 5.040.080,00 | 0,00 |

Bagian mengikuti kegiatan = tarif × jam mesin semua produk 1.055,3679 × indeks 1,008016; jumlah 43.085.024,93. Beban kapasitas menganggur = Σ(tetap − terserap) = **0,00**.
Upah langsung: biaya SDM LANGSUNG 200.726.421,83 − upah variabel 37.029.858,63 − shift 0,00 = sisa 163.696.563,20, dibagi menurut jam orang.

| Produk | Bahan | Upah: variabel + shift + sisa | Energi | Overhead pool + kegiatan | Biaya produksi | BDP akhir | Biaya selesai | Biaya/pcs | Beban pokok | Barang jadi akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| kemasan karton lipat | 646.099.018,65 | 15.379.086,11 + 0,00 + 85.367.254,23 = 100.746.340,34 | 30.535.218,69 | 126.164.533,57 + 22.657.569,80 | 926.202.681,05 | 66.157.334,36 | 917.472.034,86 | 1.055,8316 | 802.432.036,71 | 295.632.855,63 |
| label dan stiker | 245.256.642,72 | 14.210.477,27 + 0,00 + 37.226.741,63 = 51.437.218,90 | 13.608.128,00 | 59.113.940,44 + 9.846.601,18 | 379.262.531,25 | 27.090.180,80 | 373.902.175,03 | 163,9410 | 311.487.864,79 | 158.085.946,42 |
| cetak komersial dan buku | 444.758.194,15 | 7.440.295,26 + 0,00 + 41.102.567,34 = 48.542.862,59 | 12.311.959,79 | 59.804.546,15 + 10.580.853,95 | 575.998.416,65 | 82.285.488,09 | 550.618.838,94 | 11.111,6338 | 422.242.084,51 | 333.349.014,08 |

BDP akhir = biaya produksi × hari BDP ÷ hari kalender; biaya selesai = biaya + BDP awal − BDP akhir; biaya/pcs = (barang jadi awal Rp + selesai) ÷ (stok awal + produksi).

#### f. Pendapatan dan laba rugi (K-10 s.d. K-16, K-37, K-40 s.d. K-45, K-100)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| kemasan karton lipat | pelanggan merek dan korporasi | 909.720.000,00 | 27.291.600,00 | 4.548.600,00 | 4.412.142,00 | 873.467.658,00 |
| kemasan karton lipat | daring | 101.080.000,00 | 5.054.000,00 | 0,00 | 960.260,00 | 95.065.740,00 |
| label dan stiker | pelanggan merek dan korporasi | 249.375.000,00 | 7.481.250,00 | 748.125,00 | 967.575,00 | 240.178.050,00 |
| label dan stiker | daring | 106.875.000,00 | 5.343.750,00 | 0,00 | 1.015.312,50 | 100.515.937,50 |
| cetak komersial dan buku | penerbit dan agen | 326.496.000,00 | 48.974.400,00 | 0,00 | 8.325.648,00 | 269.195.952,00 |
| cetak komersial dan buku | instansi dan lembaga | 163.248.000,00 | 3.264.960,00 | 0,00 | 799.915,20 | 159.183.124,80 |
| cetak komersial dan buku | daring | 54.416.000,00 | 2.720.800,00 | 0,00 | 1.033.904,00 | 50.661.296,00 |

Penjualan afal = unit rusak × porsi dijual × harga afal: kemasan karton lipat 88.589,15 × 0.9 × 40 = 3.189.209,31; label dan stiker 243.752,80 × 0.8 × 2 = 390.004,48; cetak komersial dan buku 3.929,36 × 0.9 × 400 = 1.414.571,35.

- Pendapatan bersih = neto 1.788.267.758,30 + afal 4.993.785,13 = **1.793.261.543,43**
- Beban pokok = Σ beban pokok produk 1.536.161.986,01 + kapasitas menganggur 0,00 = **1.536.161.986,01**; laba kotor **257.099.557,42**
- Beban penjualan = kirim 21.698.000,00 + komisi 5.383.919,04 + promosi 12.096.192,00 + listing 5.000.000,00 + SDM JUAL 54.077.468,80 + penyusutan JUAL 3.000.000,00 + beban kerugian piutang -2.456.517,31 = **98.799.062,53**
- Beban umum = beban umum tunai 22.176.352,00 + SDM UMUM 84.612.672,00 + penyusutan UMUM 1.333.333,33 + imbalan kerja 5.000.000,00 + amortisasi dibayar di muka 2.833.333,33 = **115.955.690,67**
- Lain-lain = laba pelepasan 0,00 + input lain-lain 1.200.000,00 = **1.200.000,00**; laba usaha **43.544.804,22**; penyusutan total 57.457.077,23; EBITDA **101.001.881,45**
- Beban keuangan = bunga kredit investasi 15.812.500,00 + bunga rekening koran 0,00 + bunga sewa 0,00 − pendapatan bunga 300.000,00 = **15.512.500,00**
- Laba sebelum pajak **28.032.304,22**; PKP kumulatif 109.967.062,63 (termasuk koreksi kumulatif); PPh tahun berjalan 24.192.753,78; beban pajak kini **6.717.106,93**; laba bersih **21.315.197,29**

#### g. Pajak dan modal kerja (K-80 s.d. K-96)
- PPN keluaran = (neto 1.788.267.758,30 + afal 4.993.785,13) × 11% = 197.258.769,78
- Dasar non-bahan = beban umum tunai 22.176.352,00 + pool 4–10 dibayar 129.774.400,93 + energi 56.455.306,49 + kirim 21.698.000,00 + promosi 12.096.192,00 + listing 5.000.000,00 = 247.200.251,42
- PPN masukan = (beli bahan 1.643.247.912,09 + non-bahan 247.200.251,42 + capex 150.000.000,00) × 11% × 90% = 202.004.368,19
- Saldo PPN = 67.790.828,62 + 197.258.769,78 − 202.004.368,19 − setor 67.790.828,62 = **-4.745.598,41**
- Utang PPh = 7.475.646,85 + 6.717.106,93 − PPh 25 10.000.000,00 = **4.192.753,78**
- Piutang per kanal = neto × 1,11 × DSO ÷ hari: pelanggan merek dan korporasi 1.986.664.396,95 (cadangan 19.866.643,97); penerbit dan agen 640.301.800,11 (cadangan 12.806.036,00); instansi dan lembaga 378.628.432,56 (cadangan 3.786.284,33); daring 68.332.425,15 (cadangan 341.662,13)
- Utang bahan = 1.643.247.912,09 × 1,099 × 30 ÷ 28 = 1.934.924.416,48; utang lain = 247.200.251,42 × 1,099 × 20 ÷ 28 = 194.052.197,36; akrual = (22.176.352,00 + 186.229.707,42) × 5 ÷ 28 = 37.215.367,75
- Persediaan = bahan 1.211.442.830,50 + BDP 175.533.003,26 + barang jadi 787.067.816,13; dibayar di muka 28.333.333,33
- Aset modal kerja **5.239.503.411,57**; liabilitas modal kerja **2.786.651.494,20** (utang THR 271.445.666,67, gaji 64.514.974,76, BPJS 11.306.049,14, bonus 51.745.666,67, imbalan 222.000.000,00, PPh 4.192.753,78, PPN -4.745.598,41)

#### h. Arus kas dan neraca (K-102, K-103)
- Operasi = laba bersih 21.315.197,29 + penyusutan 57.457.077,23 − laba pelepasan 0,00 − kenaikan aset MK (5.239.503.411,57 − 4.790.571.961,09) + kenaikan liabilitas MK (2.786.651.494,20 − 1.983.011.134,62) = **433.481.183,62**
- Investasi = hasil jual 0,00 − capex 150.000.000,00 = **-150.000.000,00**
- Pendanaan sebelum revolver = cair 0,00 − angsuran 25.000.000,00 − pokok sewa 12.000.000,00 − dividen 0,00 = **-37.000.000,00**
- Kas sebelum revolver = 923.381.618,42 + 433.481.183,62 + -150.000.000,00 + -37.000.000,00 = 1.169.862.802,04; kas minimum 350.000.000 → revolver 0,00; pendanaan **-37.000.000,00**; kas akhir **1.169.862.802,04** (kas metode langsung 1.169.862.802,04)
- Aset tetap: harga 5.108.000.000,00 − akumulasi 2.656.562.500,00 + AdP 0,00; hak guna 246.741.943,00; liabilitas sewa 245.469.853,56; pinjaman kredit investasi 1.700.000.000,00, rekening koran 0,00
- Jumlah aset **9.107.545.656,61** = liabilitas **4.732.121.347,76** + ekuitas **4.375.424.308,85** (modal 3.000.000.000,00, saldo laba 1.354.109.111,56 + 21.315.197,29 − 0,00 = 1.375.424.308,85)

### Maret 2027 (2027-03; 31 hari kalender, 26 hari kerja)

#### a. Rencana barang jadi dan alur unit (K-23, K-21a)
- **kemasan karton lipat**: jual 1.120.000; target stok akhir = jual bulan berikut 1.120.000 × 7 ÷ 31 = 252.903,23; produksi = 1.120.000 + 252.903,23 − stok awal 280.000,00 = **1.092.903,23**; stok akhir 252.903,23.
  Input produksi = 1.092.903,23 ÷ [(1 − 0) × (1 − 0.005) × (1 − 0.06) × (1 − 0.02) × (1 − 0.01)] = **1.204.396,55**; unit rusak = 111.493,33. Unit masuk / keluar per stasiun: pra-cetak dan plate 1.204.396,55 / 1.204.396,55; potong plano 1.204.396,55 / 1.198.374,57; cetak 1.198.374,57 / 1.126.472,09; finishing 1.126.472,09 / 1.103.942,65; uji dan kemas 1.103.942,65 / 1.092.903,23.
- **label dan stiker**: jual 2.700.000; target stok akhir = jual bulan berikut 2.700.000 × 10 ÷ 31 = 870.967,74; produksi = 2.700.000 + 870.967,74 − stok awal 964.285,71 = **2.606.682,03**; stok akhir 870.967,74.
  Input produksi = 2.606.682,03 ÷ [(1 − 0) × (1 − 0.005) × (1 − 0.07) × (1 − 0.02) × (1 − 0.005)] = **2.888.902,41**; unit rusak = 282.220,39. Unit masuk / keluar per stasiun: pra-cetak dan plate 2.888.902,41 / 2.888.902,41; potong plano 2.888.902,41 / 2.874.457,90; cetak 2.874.457,90 / 2.673.245,85; finishing 2.673.245,85 / 2.619.780,93; uji dan kemas 2.619.780,93 / 2.606.682,03.
- **cetak komersial dan buku**: jual 56.000; target stok akhir = jual bulan berikut 56.000 × 15 ÷ 31 = 27.096,77; produksi = 56.000 + 27.096,77 − stok awal 30.000,00 = **53.096,77**; stok akhir 27.096,77.
  Input produksi = 53.096,77 ÷ [(1 − 0) × (1 − 0.005) × (1 − 0.045) × (1 − 0.015) × (1 − 0.01)] = **57.302,06**; unit rusak = 4.205,29. Unit masuk / keluar per stasiun: pra-cetak dan plate 57.302,06 / 57.302,06; potong plano 57.302,06 / 57.015,55; cetak 57.015,55 / 54.449,85; finishing 54.449,85 / 53.633,11; uji dan kemas 53.633,11 / 53.096,77.

#### b. Jam, utilisasi, shift tambahan (K-20, K-22, K-22a)
| Stasiun | Jam kotor | Henti total | Jam tersedia | Jam mesin | Utilisasi | Jam orang |
|---|---|---|---|---|---|---|
| pra-cetak dan plate | 390,00 | 4,0000% | 374,40 | 227,2984 | 60,7100% | 430,9281 |
| potong plano | 390,00 | 7,5641% | 360,50 | 256,9400 | 71,2732% | 517,9055 |
| cetak | 390,00 | 8,0769% | 358,50 | 366,4412 | 102,2151% | 1.057,4429 |
| finishing | 780,00 | 10,7692% | 696,00 | 404,4428 | 58,1096% | 1.613,5137 |
| uji dan kemas | 390,00 | 3,0000% | 378,30 | 0,0000 | 0,0000% | 672,2794 |

Jam mesin cetak per unit masuk: kemasan karton lipat = (1 ÷ 6) ÷ 6.000 + 1.5 ÷ 10.000 = 0.00017777778; label dan stiker = (1 ÷ 40) ÷ 7.000 + 1 ÷ 40.000 = 2.8571429e-05; cetak komersial dan buku = (1 ÷ 0.5) ÷ 8.000 + 2.5 ÷ 2.500 = 0.00125.
Utilisasi penentu = 102,2151%; faktor serap = min(1; 1,022151 ÷ 0,85) = **1,000000**.
Shift tambahan cetak: kekurangan = max(0; 366,4412 − 358,5000) = 7,9412 jam; jam satu shift = 26 × 7,5 × 1 × (1 − 0,080769) = 179,2500; shift dibuka = **1**; biaya = 1 × 35.000.000 × 1,06 = **37.100.000,00**.
Dibagi ke produk menurut jam mesin di cetak: kemasan karton lipat 21.569.481,07; label dan stiker 8.314.909,91; cetak komersial dan buku 7.215.609,02.
Jam mesin / jam orang per produk: kemasan karton lipat 698,4884 / 2.370,5126; label dan stiker 279,2561 / 950,9910; cetak komersial dan buku 277,3778 / 970,5660.

#### c. Bahan (K-25 s.d. K-27)
| Bahan | Pakai | Target stok akhir | Beli (satuan) | Harga | Beli Rp | Harga rata-rata | Pakai Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|
| kertas dan karton | 383.907,7331 | 247.682,4084 | 357.370,3322 | 2.900 | 1.036.373.963,24 | 2.898,8949 | 1.112.908.163,50 | 718.005.266,77 |
| plate | 1.054,1387 | 1.020,1343 | 944,8386 | 140.000 | 132.277.409,88 | 140.000,0000 | 147.579.423,87 | 142.818.797,29 |
| tinta | 540,9199 | 523,4709 | 484,8337 | 115.000 | 55.755.880,27 | 115.000,0000 | 62.205.789,29 | 60.199.150,93 |
| film dan varnish | 75.526,7386 | 73.090,3922 | 67.695,6252 | 1.400 | 94.773.875,27 | 1.400,0000 | 105.737.434,10 | 102.326.549,13 |
| lem dan bahan finishing | 1.106,5523 | 1.070,8570 | 991,8176 | 45.000 | 44.631.790,96 | 45.000,0000 | 49.794.851,61 | 48.188.566,08 |
| jasa subkon | 13.274,1935 | 0,0000 | 13.274,1935 | 4.500 | 59.733.870,97 | 4.500,0000 | 59.733.870,97 | 0,00 |
| karton kemas | 4.758,4614 | 3.069,9751 | 4.429,5355 | 7.500 | 33.221.516,26 | 7.500,0000 | 35.688.460,54 | 23.024.813,25 |

Pakai = basis × resep × (1 + selisih); basis MASUK = input produksi × (1 − pakai ulang); PROSES = unit keluar cetak; BAGUS = volume produksi. Target stok = pakai bulan berikut × hari stok ÷ hari kalender; beli = pakai + target − stok awal; rata-rata = (nilai awal + beli Rp) ÷ (stok awal + beli).

#### d. SDM (K-51 s.d. K-58)
| Kelompok | Dasar upah/orang | Gaji (+lembur) | Upah harian/borongan/shift | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.982.000,00 | 131.524.800,00 | 80.871.103,38 | 9.964.000,00 | 9.964.000,00 | 12.243.763,20 | 244.567.666,58 | 34.257.403,77 | 3.949.601,03 |
| TIDAK_LANGSUNG | 4.558.000,00 | 38.287.200,00 | 0,00 | 3.038.666,67 | 3.038.666,67 | 3.733.913,60 | 48.098.446,93 | 6.175.354,84 | 1.204.488,26 |
| STAF_PABRIK | 9.010.000,00 | 45.050.000,00 | 0,00 | 3.754.166,67 | 3.754.166,67 | 4.613.120,00 | 57.171.453,33 | 7.266.129,03 | 1.488.103,23 |
| JUAL | 7.102.000,00 | 42.612.000,00 | 0,00 | 3.551.000,00 | 3.551.000,00 | 4.363.468,80 | 54.077.468,80 | 6.872.903,23 | 1.407.570,58 |
| UMUM | 11.130.000,00 | 66.780.000,00 | 0,00 | 5.565.000,00 | 5.565.000,00 | 6.702.672,00 | 84.612.672,00 | 10.770.967,74 | 2.162.152,26 |

Upah harian dan borongan LANGSUNG = upah variabel 43.771.103,38 (jam orang potong plano dan uji dan kemas × 22.000 + unit keluar finishing × 4, × 1,06) + biaya shift 37.100.000,00. THR dibayar bulan ini: 297.318.500,00.

#### e. Energi, pool, upah langsung, biaya produk (K-28 s.d. K-35)
Pool penyusutan pabrik = penyusutan aset PABRIK 42.395.833,33 + penyusutan hak guna gudang 10.727.910,57 = 53.123.743,90.

| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 48.098.446,93 | 0,00 | 48.098.446,93 | 48.098.446,93 | 0,00 |
| staf pabrik | 57.171.453,33 | 0,00 | 57.171.453,33 | 57.171.453,33 | 0,00 |
| penyusutan pabrik | 53.123.743,90 | 0,00 | 53.123.743,90 | 53.123.743,90 | 0,00 |
| listrik pabrik | 30.361.441,92 | 15.180.720,96 | 15.180.720,96 | 15.180.720,96 | 25.404.883,64 |
| air dan utilitas | 8.096.384,51 | 2.428.915,35 | 5.667.469,16 | 5.667.469,16 | 3.175.610,45 |
| pemeliharaan mesin | 25.301.201,60 | 10.120.480,64 | 15.180.720,96 | 15.180.720,96 | 22.864.395,28 |
| pemeliharaan bangunan | 6.072.288,38 | 0,00 | 6.072.288,38 | 6.072.288,38 | 0,00 |
| rumah tangga pabrik | 5.060.240,32 | 0,00 | 5.060.240,32 | 5.060.240,32 | 0,00 |
| mutu dan sanitasi | 7.084.336,45 | 0,00 | 7.084.336,45 | 7.084.336,45 | 0,00 |
| asuransi pabrik | 5.060.240,32 | 0,00 | 5.060.240,32 | 5.060.240,32 | 0,00 |

Bagian mengikuti kegiatan = tarif × jam mesin semua produk 1.255,1224 × indeks 1,012048; jumlah 51.444.889,37. Beban kapasitas menganggur = Σ(tetap − terserap) = **0,00**.
Upah langsung: biaya SDM LANGSUNG 244.567.666,58 − upah variabel 43.771.103,38 − shift 37.100.000,00 = sisa 163.696.563,20, dibagi menurut jam orang.

| Produk | Bahan | Upah: variabel + shift + sisa | Energi | Overhead pool + kegiatan | Biaya produksi | BDP akhir | Biaya selesai | Biaya/pcs | Beban pokok | Barang jadi akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| kemasan karton lipat | 813.430.085,32 | 19.355.253,99 + 21.569.481,07 + 90.409.710,35 = 131.334.445,41 | 38.583.630,84 | 133.593.655,44 + 28.629.606,94 | 1.145.571.423,95 | 73.907.833,80 | 1.137.820.924,51 | 1.044,1040 | 1.169.396.504,85 | 264.057.275,29 |
| label dan stiker | 284.066.615,80 | 16.453.088,67 + 8.314.909,91 + 36.270.138,82 = 61.038.137,39 | 15.818.703,01 | 57.712.626,12 + 11.446.134,22 | 430.082.216,54 | 27.747.239,78 | 429.425.157,57 | 164,5243 | 444.215.712,77 | 143.295.391,22 |
| cetak komersial dan buku | 476.151.292,77 | 7.962.760,72 + 7.215.609,02 + 37.016.714,03 = 52.195.083,77 | 13.229.224,81 | 54.123.496,11 + 11.369.148,21 | 607.068.245,67 | 78.331.386,54 | 611.022.347,22 | 11.364,7175 | 636.424.178,27 | 307.947.183,04 |

BDP akhir = biaya produksi × hari BDP ÷ hari kalender; biaya selesai = biaya + BDP awal − BDP akhir; biaya/pcs = (barang jadi awal Rp + selesai) ÷ (stok awal + produksi).

#### f. Pendapatan dan laba rugi (K-10 s.d. K-16, K-37, K-40 s.d. K-45, K-100)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| kemasan karton lipat | pelanggan merek dan korporasi | 1.340.640.000,00 | 40.219.200,00 | 6.703.200,00 | 6.502.104,00 | 1.287.215.496,00 |
| kemasan karton lipat | daring | 148.960.000,00 | 7.448.000,00 | 0,00 | 1.415.120,00 | 140.096.880,00 |
| label dan stiker | pelanggan merek dan korporasi | 354.375.000,00 | 10.631.250,00 | 1.063.125,00 | 1.374.975,00 | 341.305.650,00 |
| label dan stiker | daring | 151.875.000,00 | 7.593.750,00 | 0,00 | 1.442.812,50 | 142.838.437,50 |
| cetak komersial dan buku | penerbit dan agen | 481.152.000,00 | 72.172.800,00 | 0,00 | 12.269.376,00 | 396.709.824,00 |
| cetak komersial dan buku | instansi dan lembaga | 240.576.000,00 | 4.811.520,00 | 0,00 | 1.178.822,40 | 234.585.657,60 |
| cetak komersial dan buku | daring | 80.192.000,00 | 4.009.600,00 | 0,00 | 1.523.648,00 | 74.658.752,00 |

Penjualan afal = unit rusak × porsi dijual × harga afal: kemasan karton lipat 111.493,33 × 0.9 × 40 = 4.013.759,71; label dan stiker 282.220,39 × 0.8 × 2 = 451.552,62; cetak komersial dan buku 4.205,29 × 0.9 × 400 = 1.513.904,06.

- Pendapatan bersih = neto 2.617.410.697,10 + afal 5.979.216,38 = **2.623.389.913,48**
- Beban pokok = Σ beban pokok produk 2.250.036.395,89 + kapasitas menganggur 0,00 = **2.250.036.395,89**; laba kotor **373.353.517,59**
- Beban penjualan = kirim 31.326.000,00 + komisi 7.934.196,48 + promosi 12.144.576,77 + listing 5.000.000,00 + SDM JUAL 54.077.468,80 + penyusutan JUAL 0,00 + beban kerugian piutang 11.973.256,66 = **122.455.498,71**
- Beban umum = beban umum tunai 22.265.057,41 + SDM UMUM 84.612.672,00 + penyusutan UMUM 1.333.333,33 + imbalan kerja 5.000.000,00 + amortisasi dibayar di muka 2.833.333,33 = **116.044.396,07**
- Lain-lain = laba pelepasan 10.000.000,00 + input lain-lain 0,00 = **10.000.000,00**; laba usaha **144.853.622,81**; penyusutan total 54.457.077,23; EBITDA **199.310.700,04**
- Beban keuangan = bunga kredit investasi 15.583.333,33 + bunga rekening koran 0,00 + bunga sewa 2.454.698,54 − pendapatan bunga 300.000,00 = **17.738.031,87**
- Laba sebelum pajak **127.115.590,94**; PKP kumulatif 239.582.653,57 (termasuk koreksi kumulatif); PPh tahun berjalan 52.708.183,78; beban pajak kini **28.515.430,01**; laba bersih **98.600.160,93**

#### g. Pajak dan modal kerja (K-80 s.d. K-96)
- PPN keluaran = (neto 2.617.410.697,10 + afal 5.979.216,38) × 11% = 288.572.890,48
- Dasar non-bahan = beban umum tunai 22.265.057,41 + pool 4–10 dibayar 138.481.022,87 + energi 67.631.558,66 + kirim 31.326.000,00 + promosi 12.144.576,77 + listing 5.000.000,00 = 276.848.215,71
- PPN masukan = (beli bahan 1.456.768.306,84 + non-bahan 276.848.215,71 + capex 0,00) × 11% × 90% = 171.628.035,73
- Saldo PPN = -4.745.598,41 + 288.572.890,48 − 171.628.035,73 − setor 0,00 = **112.199.256,34**
- Utang PPh = 4.192.753,78 + 28.515.430,01 − PPh 25 10.000.000,00 = **22.708.183,78**
- Piutang per kanal = neto × 1,11 × DSO ÷ hari: pelanggan merek dan korporasi 2.624.020.362,67 (cadangan 26.240.203,63); penerbit dan agen 852.286.267,05 (cadangan 17.045.725,34); instansi dan lembaga 503.980.799,88 (cadangan 5.039.808,00); daring 89.629.223,23 (cadangan 448.146,12)
- Utang bahan = 1.456.768.306,84 × 1,099 × 30 ÷ 31 = 1.549.343.583,11; utang lain = 276.848.215,71 × 1,099 × 20 ÷ 31 = 196.294.315,53; akrual = (22.265.057,41 + 206.112.581,54) × 5 ÷ 31 = 36.835.103,06
- Persediaan = bahan 1.094.563.143,46 + BDP 179.986.460,12 + barang jadi 715.299.849,54; dibayar di muka 25.500.000,00
- Aset modal kerja **6.036.492.222,85**; liabilitas modal kerja **2.297.553.615,79** (utang THR 0,00, gaji 65.342.758,61, BPJS 10.211.915,35, bonus 77.618.500,00, imbalan 227.000.000,00, PPh 22.708.183,78, PPN 112.199.256,34)

#### h. Arus kas dan neraca (K-102, K-103)
- Operasi = laba bersih 98.600.160,93 + penyusutan 54.457.077,23 − laba pelepasan 10.000.000,00 − kenaikan aset MK (6.036.492.222,85 − 5.239.503.411,57) + kenaikan liabilitas MK (2.297.553.615,79 − 2.786.651.494,20) = **-1.143.029.451,52**
- Investasi = hasil jual 220.000.000,00 − capex 0,00 = **220.000.000,00**
- Pendanaan sebelum revolver = cair 0,00 − angsuran 25.000.000,00 − pokok sewa 9.545.301,46 − dividen 150.000.000,00 = **-184.545.301,46**
- Kas sebelum revolver = 1.169.862.802,04 + -1.143.029.451,52 + 220.000.000,00 + -184.545.301,46 = 62.288.049,05; kas minimum 350.000.000 → revolver 287.711.950,95; pendanaan **103.166.649,48**; kas akhir **350.000.000,00** (kas metode langsung 350.000.000,00)
- Aset tetap: harga 4.748.000.000,00 − akumulasi 2.550.291.666,67 + AdP 0,00; hak guna 236.014.032,43; liabilitas sewa 235.924.552,10; pinjaman kredit investasi 1.675.000.000,00, rekening koran 287.711.950,95
- Jumlah aset **8.820.214.588,61** = liabilitas **4.496.190.118,83** + ekuitas **4.324.024.469,78** (modal 3.000.000.000,00, saldo laba 1.375.424.308,85 + 98.600.160,93 − 150.000.000,00 = 1.324.024.469,78)

## 4. Ringkasan kunci (dibulatkan ke rupiah, sama dengan `kunci.csv`)

| Pos | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| L1.13.PPH_YTD | 17.475.647 | 24.192.754 | 52.708.184 |
| L1.13.PPH | 17.475.647 | 6.717.107 | 28.515.430 |
| L1.13.PAJAK_TANGGUHAN | 0 | 0 | 0 |
| L1.13.UTANG_PPH | 7.475.647 | 4.192.754 | 22.708.184 |
| L1.13.PPH_FINAL | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | 232.457.934 | 197.258.770 | 288.572.890 |
| L1.13.DASAR_BELI_LAIN | 240.726.414 | 247.200.251 | 276.848.216 |
| L1.13.PPN_MASUKAN | 164.667.105 | 202.004.368 | 171.628.036 |
| L1.13.SETOR_PPN | 80.000.000 | 67.790.829 | 0 |
| L1.13.SALDO_PPN | 67.790.829 | -4.745.598 | 112.199.256 |
| L1.13.OCI_UKUR_ULANG | 0 | 0 | 0 |
| L1.13.OCI_LINDUNG | 0 | 0 | 0 |
| L1.13.OCI | 0 | 0 | 0 |
| L1.13.AKUM_OCI | 0 | 0 | 0 |
| L1.13.MODAL | 3.000.000.000 | 3.000.000.000 | 3.000.000.000 |
| L1.13.SALDO_LABA | 1.354.109.112 | 1.375.424.309 | 1.324.024.470 |
| L1.15.PENDAPATAN | 2.113.253.944 | 1.793.261.543 | 2.623.389.913 |
| L1.15.HPP | 1.801.523.540 | 1.536.161.986 | 2.250.036.396 |
| L1.15.LABA_KOTOR | 311.730.403 | 257.099.557 | 373.353.518 |
| L1.15.BEBAN_JUAL | 105.478.306 | 98.799.063 | 122.455.499 |
| L1.15.BEBAN_UMUM | 115.867.339 | 115.955.691 | 116.044.396 |
| L1.15.LAIN | 0 | 1.200.000 | 10.000.000 |
| L1.15.EBIT | 90.384.758 | 43.544.804 | 144.853.623 |
| L1.15.PENY_TOTAL | 41.833.333 | 57.457.077 | 54.457.077 |
| L1.15.EBITDA | 132.218.092 | 101.001.881 | 199.310.700 |
| L1.15.KEUANGAN | 13.450.000 | 15.512.500 | 17.738.032 |
| L1.15.LSP | 76.934.758 | 28.032.304 | 127.115.591 |
| L1.15.LABA_BERSIH | 59.459.112 | 21.315.197 | 98.600.161 |
| L1.15.LABA_KOMPREHENSIF | 59.459.112 | 21.315.197 | 98.600.161 |
| L1.15.KAS | 923.381.618 | 1.169.862.802 | 350.000.000 |
| L1.15.MK_ASET | 4.790.571.961 | 5.239.503.412 | 6.036.492.223 |
| L1.15.MK_LIAB | 1.983.011.135 | 2.786.651.494 | 2.297.553.616 |
| L1.15.TOTAL_ASET | 8.062.120.246 | 9.107.545.657 | 8.820.214.589 |
| L1.15.TOTAL_LIAB | 3.708.011.135 | 4.732.121.348 | 4.496.190.119 |
| L1.15.EKUITAS | 4.354.109.112 | 4.375.424.309 | 4.324.024.470 |
| L1.15.AK_OPERASI | 48.381.618 | 433.481.184 | -1.143.029.452 |
| L1.15.AK_INVESTASI | -350.000.000 | -150.000.000 | 220.000.000 |
| L1.15.AK_PENDANAAN_DASAR | 225.000.000 | -37.000.000 | -184.545.301 |
| L1.15.AK_PENDANAAN | 225.000.000 | -37.000.000 | 103.166.649 |
| L1.15.ARUS_KAS_BERSIH | -76.618.382 | 246.481.184 | -819.862.802 |

Baris `AKUN:` di `kunci.csv`: akun neraca = saldo akhir (PPN dan PPh disajikan bruto: `UTANG_PPN` = saldo awal + keluaran − setoran, `PPN_MASUK` = masukan kumulatif; `UTANG_PPH` = saldo awal + beban pajak kini kumulatif, `PPH25` = angsuran kumulatif); akun laba rugi = kumulatif sejak Januari menurut KEBIJAKAN O.3. Debit positif, kredit negatif.

## 5. Akun TB revisi 11

BIAYA_DISERAP = minus (upah langsung + energi proses + overhead per produk, semua produk), dijumlah sejak Januari (KEBIJAKAN O.3). Tanpa bahan dan tanpa beban kapasitas menganggur.

| Bulan | Upah langsung | Energi proses | Overhead | Biaya konversi bulan itu | AKUN:BIAYA_DISERAP (kumulatif) |
|---|---|---|---|---|---|
| 2027-01 | 197.063.497,82 | 51.082.261,17 | 258.532.089,21 | 506.677.848,20 | -506.677.848,20 |
| 2027-02 | 200.726.421,83 | 56.455.306,49 | 288.168.045,09 | 545.349.773,42 | -1.052.027.621,62 |
| 2027-03 | 244.567.666,58 | 67.631.558,66 | 296.874.667,04 | 609.073.892,28 | -1.661.101.513,89 |

KAPITALISASI_BIAYA nol di paket ini dan tidak ditulis di `kunci.csv`.

Kontrol tiap akhir bulan (selisih nol): jumlah akun neraca (dengan saldo laba) = 0; jumlah akun laba rugi = minus laba bersih kumulatif + IDLE; biaya konversi = biaya pabrik menurut sifat − menganggur; bahan dipakai + biaya konversi = beban pokok produk + afkir + kenaikan WIP + kenaikan barang jadi.
