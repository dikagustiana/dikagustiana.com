# KUNCI OPS-64: skenario rekaan induk usaha (holding) dengan investasi pada investee (REKAAN)

Semua angka di berkas ini REKAAN. Dihitung tangan (skrip aritmetika penyusun, pecahan penuh) dari `KEBIJAKAN.md` OPS-64, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Tanda koma adalah desimal, titik pemisah ribuan. Lembar boleh pecahan (K-01).

## 1. Cerita bisnis

Sebuah induk usaha rekaan tidak berproduksi. Ia memungut **jasa manajemen** dari entitas anak (2,5% dari pendapatan entitas anak, kena PPN penuh) dan **jasa pendukung** dari pihak berelasi lain (5% dari biaya mereka, 60% kena PPN). Portofolionya tujuh investee: dua entitas anak (metode biaya), satu asosiasi dan satu ventura bersama (metode ekuitas), satu saham tercatat nilai wajar melalui laba rugi, satu saham tercatat nilai wajar melalui OCI, dan satu obligasi tercatat nilai wajar melalui OCI. Ia juga meminjamkan dana ke entitas anak (dua perjanjian) dan menampung titipan kas entitas anak.

Januari: membeli tambahan saham asosiasi (yang bulan itu juga mengumumkan dividen) dan saham NW-LR, sekaligus menjual sebagian saham NW-LR di bursa; entitas anak jasa mengumumkan dividen yang baru dibayar 45 hari kemudian; pinjaman investasi anak dicicil; titipan kas masuk. Februari: menyetor tambahan modal ke entitas anak operasi (dividen entitas anak itu diumumkan di bulan yang sama), membeli saham NW-OCI, menjual seperempat ventura bersama di luar bursa dengan laba, mencairkan pinjaman modal kerja ke anak dan kredit investasi bank; kas turun ke bawah kas minimum sehingga rekening koran ditarik; bonus dibayar. Maret: asosiasi rugi dan diuji penurunan nilai, sepertiga lebih saham NW-OCI dijual di bursa, kendaraan pemasaran dilepas, THR dan dividen dibayar, rekening koran dilunasi.

## 2. Angka masukan dalam bahasa biasa

### Kalender (K-05) dan indeks (K-07)
| Bulan | Hari kalender | Libur dan hari tidak bekerja | Inflasi bulan itu | Indeks inflasi | Kenaikan upah | Indeks upah |
|---|---|---|---|---|---|---|
| Januari | 31 | 6 | 0,4% | 1,004 | 5% | 1,05 |
| Februari | 28 | 5 | 0,6% | 1,010024 | 0% | 1,05 |
| Maret | 31 | 7 | 0,5% | 1,01507412 | 0% | 1,05 |

Semua input skenario (L1.17) kosong. Tidak ada valuta asing. Porsi penjualan internal, upah harian, ongkos kirim per unit, dan jumlah orang khusus kosong (K-17, K-40, K-52).

### Kanal jasa (K-12, K-16, K-41, K-80, K-90)
| Kanal | Dasar jasa Jan / Feb / Mar | Persen jasa | Porsi kena PPN | Hari piutang | Cadangan kerugian | Komisi | Listing per bulan | Uang muka pelanggan Jan / Feb / Mar (awal) |
|---|---|---|---|---|---|---|---|---|
| jasa manajemen ke entitas anak | 20.000.000.000 / 18.500.000.000 / 21.000.000.000 | 2,5% | 100% | 30 | 1% | 0% | 0 | 0 / 0 / 0 (0) |
| jasa pendukung ke pihak berelasi lain | 3.000.000.000 / 3.400.000.000 / 3.200.000.000 | 5% | 60% | 20 | 2% | 2% | 1.500.000 | 10.000.000 / 12.000.000 / 8.000.000 (9.000.000) |

Biaya jasa pendukung investasi (penilai, konsultan, kustodian) dasar Rp 25.000.000 per bulan pada harga Des 2026, diindeks inflasi (K-18).

### Investee (K-10, K-20..K-31)
| Investee | Metode | Lembar beredar | Lembar 31 Des | Penyertaan 31 Des | Nilai wajar 31 Des | Per lembar | Piutang dividen 31 Des |
|---|---|---|---|---|---|---|---|
| entitas anak operasi | BIAYA | 10.000.000 | 9.000.000 | 13.500.000.000 | 0 | 1.500 | 300.000.000 |
| entitas anak jasa | BIAYA | 5.000.000 | 4.000.000 | 4.800.000.000 | 0 | 1.200 | 0 |
| asosiasi | EKUITAS | 8.000.000 | 3.000.000 | 7.500.000.000 | 0 | 2.500 | 0 |
| ventura bersama | EKUITAS | 4.000.000 | 2.000.000 | 3.000.000.000 | 0 | 1.500 | 0 |
| saham tercatat nilai wajar laba rugi | NW_LR | 500.000.000 | 1.000.000 | 0 | 5.000.000.000 | 5.000 | 0 |
| saham tercatat nilai wajar OCI | NW_OCI | 800.000.000 | 2.000.000 | 0 | 6.000.000.000 | 3.000 | 0 |
| obligasi tercatat nilai wajar | NW_OCI | 50.000.000 | 1.000.000 | 0 | 1.010.000.000 | 1.010 | 0 |

| Investee | Anggaran (bulan) | Harga beli | Biaya transaksi | Lembar dilepas | Harga jual | Porsi bursa | Laba investee Jan / Feb / Mar | Rasio pembayaran | Hari tanggal hak ke kas | Harga pasar Jan / Feb / Mar | Kupon | Jumlah terpulihkan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| entitas anak operasi | Februari 2.000.000.000 | Februari 2.000 | 0,5% | - | - | kosong | 1.100.000.000 / 1.000.000.000 / 1.200.000.000 | Februari 40% | 10 | kosong | kosong | Februari 20.000.000.000 |
| entitas anak jasa | - | - | kosong | - | - | kosong | 400.000.000 / 380.000.000 / 450.000.000 | Januari 60%, Maret 60% | 45 | kosong | kosong | - |
| asosiasi | Januari 600.000.000 | Januari 3.000 | 0,4% | - | - | kosong | 800.000.000 / 900.000.000 / -300.000.000 | Januari 50% | 15 | kosong | kosong | Maret 8.300.000.000 |
| ventura bersama | - | - | kosong | Februari 500.000 | Februari 1.800 | kosong | 200.000.000 / 240.000.000 / 260.000.000 | Maret 50% | 20 | kosong | kosong | - |
| saham tercatat nilai wajar laba rugi | Januari 520.000.000 | Januari 5.200 | 0,3% | Januari 300.000 | Januari 5.300 | 100% | 45.000.000.000 / 48.000.000.000 / 50.000.000.000 | Maret 40% | 12 | 5.400 / 5.100 / 5.250 | kosong | - |
| saham tercatat nilai wajar OCI | Februari 310.000.000 | Februari 3.100 | 0,35% | Maret 600.000 | Maret 3.250 | 100% | 55.000.000.000 / 60.000.000.000 / 58.000.000.000 | Februari 30% | 7 | 2.950 / 3.150 / 3.050 | kosong | - |
| obligasi tercatat nilai wajar | - | - | kosong | - | - | kosong | kosong | - | kosong | 1.015 / 1.005 / 1.012 | 8% | - |

Bulan dan sel yang tidak disebut kosong (bukan nol). Harga beli hanya diisi di bulan akuisisi.

### Pinjaman ke entitas anak (K-32) dan titipan (K-33)
| Pinjaman | Pokok 31 Des | Cadangan 31 Des | Pokok × tingkat | Pencairan | Pelunasan | Acuan | Margin | Suku efektif | Tingkat kerugian kredit |
|---|---|---|---|---|---|---|---|---|---|
| pinjaman modal kerja ke entitas anak | 3.000.000.000 | 50.000.000 | 60.000.000 | Februari 1.000.000.000 | - | 6% | 3% | 9% | 2% |
| pinjaman investasi ke entitas anak | 6.000.000.000 | 90.000.000 | 90.000.000 | - | Januari 500.000.000, Maret 500.000.000 | 6% | 4% | 10% | 1,5% |

Titipan kas entitas anak: saldo 31 Des Rp 400.000.000; diterima Januari Rp 250.000.000; dikembalikan Februari Rp 300.000.000 dan Maret Rp 100.000.000.

PPh final: tarif bunga obligasi 10%, tarif penjualan saham di bursa 0,1%. **Saldo PPh final pembuka Rp -3.000.000 (dibayar di muka) dan saldonya tetap sepanjang horizon** karena PPh final disetor sebesar bebannya setiap bulan (K-34, K-86); saldo negatif itu masuk aset modal kerja (K-95). Porsi pendapatan investasi sebagai usaha pokok: 100% / 60% / 75%. Porsi biaya bersama engine 100%.

### SDM (K-50..K-58)
| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Faktor THR | Faktor bonus | Utang THR awal | Utang bonus awal | Utang gaji awal | Utang BPJS awal |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 6 | 20.000.000 | 4.000.000 | 5% | 1 | 2 | 108.000.000 | 240.000.000 | 21.000.000 | 5.500.000 |
| TIDAK_LANGSUNG | 2 | 10.000.000 | 1.500.000 | 3% | 1 | 1 | 17.250.000 | 19.166.667 | 3.800.000 | 900.000 |
| STAF_PABRIK | 3 | 12.000.000 | 2.000.000 | 0% | 1 | 1 | 31.500.000 | 35.000.000 | 6.900.000 | 1.700.000 |
| JUAL | 2 | 10.000.000 | 2.000.000 | 0% | 1 | 1 | 18.000.000 | 20.000.000 | 3.900.000 | 1.000.000 |
| UMUM | 5 | 15.000.000 | 3.000.000 | 0% | 1 | 1 | 67.500.000 | 75.000.000 | 14.500.000 | 3.600.000 |

THR dibayar bulan 3, bonus bulan 2. BPJS: Kesehatan 4% (batas 12.000.000), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10.000.000). Hari gaji belum dibayar 5, hari BPJS belum disetor 10. Imbalan kerja Rp 6.000.000 per bulan; pesangon Februari Rp 20.000.000; kerugian pengukuran kembali Maret Rp 8.000.000. Saldo awal utang THR = orang × (pokok + tunjangan) × faktor × 9/12 dan utang bonus × 10/12, dibulatkan ke rupiah.

### Beban, aset register, sewa, pendanaan, pajak
| Beban umum (dasar, harga Des 2026) | Departemen | Rp per bulan |
|---|---|---|
| L1.10.SEWA_KANTOR_DASAR | keuangan | 10.000.000 |
| L1.10.UTIL_KANTOR_DASAR | keuangan | 4.000.000 |
| L1.10.KOMUNIKASI_DASAR | keuangan | 3.000.000 |
| L1.10.ATK_DASAR | keuangan | 1.500.000 |
| L1.10.PERJALANAN_DASAR | direksi | 8.000.000 |
| L1.10.PROFESIONAL_DASAR | keuangan | 20.000.000 |
| L1.10.TI_DASAR | keuangan | 6.000.000 |
| L1.10.REPRESENTASI_DASAR | direksi | 5.000.000 |
| L1.10.BANK_DASAR | keuangan | 1.000.000 |

Biaya bersama grup Rp 12.000.000 × porsi entitas 50%. Promosi dasar Rp 5.000.000. Hari akrual 5; hari utang bahan 14 (tidak berpengaruh, K-91; utang usaha pembuka Rp 12.000.000 lunas Januari); hari utang lain 20. Uang muka pemasok akhir bulan 5.000.000 / 5.000.000 / 3.000.000 (awal 4.000.000).

| Aset register | Tujuan | Umur (bulan) | Nilai sisa | Tanggal perolehan | Harga awal | Akumulasi awal | Catatan |
|---|---|---|---|---|---|---|---|
| peralatan unit investasi | PABRIK | 60 | 0 | 2025-01 | 600.000.000 | 240.000.000 | - |
| kendaraan pemasaran | JUAL | 60 | 30.000.000 | 2023-07 | 330.000.000 | 210.000.000 | dilepas Maret seharga 100.000.000 |
| kendaraan direksi | UMUM | 96 | 80.000.000 | 2024-01 | 880.000.000 | 300.000.000 | - |
| perangkat TI kantor | UMUM | 48 | 0 | - | 0 | 0 | capex Januari 120.000.000; siap Februari |

Sewa `ruang kerja unit investasi` (tujuan PABRIK): mulai Februari, 24 bulan, Rp 15.000.000 per bulan di muka, diskonto 10% per tahun. Biaya dibayar di muka: saldo awal Rp 9.000.000 dengan sisa masa 3 bulan; pembayaran Januari Rp 18.000.000 masa manfaat 12 bulan. Provisi awal Rp 10.000.000: beban 2.000.000 / 2.000.000 / 2.000.000; pemakaian Februari Rp 4.000.000.

Kredit investasi: saldo awal Rp 4.000.000.000, bunga 9,5%, pencairan Februari Rp 800.000.000, angsuran 100.000.000 / 100.000.000 / 100.000.000. Rekening koran: saldo awal Rp 300.000.000, bunga 11%, plafon Rp 1.000.000.000; kas minimum Rp 500.000.000. Dividen dibayar Maret Rp 300.000.000; tidak ada setoran modal.

PPN 11%, porsi PPN masukan dapat dikreditkan 90%. PPh badan 22%; koreksi fiskal input Rp 8.000.000 per bulan; rugi fiskal awal Rp 30.000.000; PPh 25 Rp 20.000.000 per bulan; pelunasan PPh 29 Maret Rp 10.000.000. Saldo pajak tangguhan neto akhir bulan 4.000.000 / 2.000.000 / -1.000.000 (pembuka 5.000.000). Pendapatan bunga bank Rp 2.000.000 per bulan; lain-lain Februari Rp 1.500.000.

### Saldo pembuka 31 Des 2026
| Pos | Rp |
|---|---|
| Kas | 900.000.000 |
| Piutang usaha jasa manajemen ke entitas anak | 420.000.000 |
| Piutang usaha jasa pendukung ke pihak berelasi lain | 95.000.000 |
| Cadangan kerugian jasa manajemen ke entitas anak | -4.200.000 |
| Cadangan kerugian jasa pendukung ke pihak berelasi lain | -1.900.000 |
| Uang muka pemasok | 4.000.000 |
| Biaya dibayar di muka | 9.000.000 |
| PPh final dibayar di muka | 3.000.000 |
| Aset tetap register (harga − akumulasi) | 1.060.000.000 |
| Pajak tangguhan neto | 5.000.000 |
| Penyertaan (BIAYA dan EKUITAS) | 28.800.000.000 |
| Investasi nilai wajar | 12.010.000.000 |
| Pinjaman ke entitas anak − cadangan | 9.000.000.000 − 140.000.000 |
| Piutang dividen | 300.000.000 |
| **Jumlah aset** | 52.459.900.000 |
| Utang usaha | 12.000.000 |
| Utang lain-lain | 45.000.000 |
| Uang muka pelanggan | 9.000.000 |
| Akrual | 9.000.000 |
| Utang THR | 242.250.000 |
| Utang gaji | 50.100.000 |
| Utang BPJS | 12.700.000 |
| Utang bonus | 389.166.667 |
| Liabilitas imbalan kerja | 150.000.000 |
| Utang PPh badan | 15.000.000 |
| Saldo PPN (kurang bayar) | 25.000.000 |
| Provisi | 10.000.000 |
| Titipan kas entitas anak | 400.000.000 |
| Kredit investasi | 4.000.000.000 |
| Rekening koran | 300.000.000 |
| **Jumlah liabilitas** | 5.669.216.667 |
| Modal disetor | 30.000.000.000 |
| Saldo laba (penyeimbang) | 16.790.683.333 |

Aset modal kerja pembuka 524.900.000; liabilitas modal kerja pembuka 1.369.216.667; saldo investasi pembuka 49.970.000.000. Neraca pembuka seimbang: 52.459.900.000 = 5.669.216.667 + 30.000.000.000 + 16.790.683.333.

## 3. Hitungan tangan Januari 2027 (2027-01, 31 hari, indeks inflasi 1,004, indeks upah 1,05)

### 3.1 Jasa manajemen dan pendukung (K-12, K-16, K-18)
- jasa manajemen ke entitas anak: 20.000.000.000 × 2,5% = 500.000.000,00; jasa pendukung ke pihak berelasi lain: 3.000.000.000 × 5% = 150.000.000,00. **Pendapatan bersih = 650.000.000,00**.
- Biaya jasa pendukung = 25.000.000 × 1,004 = 25.100.000,00.

### 3.2 Lembar, akuisisi, pelepasan (K-20..K-22)
| Investee | Lembar awal | Lembar dibeli = anggaran ÷ harga | Harga akuisisi | Biaya transaksi = anggaran × % | Dikapitalisasi (kas akuisisi) | Beban transaksi NW_LR | Lembar dilepas | Porsi dilepas = dilepas ÷ awal | Lembar akhir | Persentase = akhir ÷ beredar |
|---|---|---|---|---|---|---|---|---|---|---|
| entitas anak operasi | 9.000.000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 9.000.000 | 9.000.000 ÷ 10.000.000 = 0,9 |
| entitas anak jasa | 4.000.000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4.000.000 | 4.000.000 ÷ 5.000.000 = 0,8 |
| asosiasi | 3.000.000 | 600.000.000 ÷ 3.000 = 200.000 | 600.000.000 | 600.000.000 × 0,4% = 2.400.000 | 602.400.000 | 0 | 0 | 0 | 3.200.000 | 3.200.000 ÷ 8.000.000 = 0,4 |
| ventura bersama | 2.000.000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.000.000 | 2.000.000 ÷ 4.000.000 = 0,5 |
| saham tercatat nilai wajar laba rugi | 1.000.000 | 520.000.000 ÷ 5.200 = 100.000 | 520.000.000 | 520.000.000 × 0,3% = 1.560.000 | 520.000.000 | 1.560.000 | 300.000 | 300.000 ÷ 1.000.000 = 0,3 | 800.000 | 800.000 ÷ 500.000.000 = 0,0016 |
| saham tercatat nilai wajar OCI | 2.000.000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.000.000 | 2.000.000 ÷ 800.000.000 = 0,0025 |
| obligasi tercatat nilai wajar | 1.000.000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.000.000 | 1.000.000 ÷ 50.000.000 = 0,02 |

### 3.3 Dividen, piutang dividen, bagian laba (K-24..K-27)
| Investee | Dividen per lembar = laba × rasio ÷ beredar | Dividen = per lembar × lembar awal | Pendapatan / pengurang nilai | Piutang akhir = min(awal + dividen; dividen × hari ÷ hari kalender) | Kas dividen = awal + dividen − akhir | Bagian laba = laba × persentase |
|---|---|---|---|---|---|---|
| entitas anak operasi | 0 | 0 | - | min(300.000.000,00 + 0,00; 0,00 × 10 ÷ 31 = 0,00) = 0,00 | 300.000.000,00 + 0,00 − 0,00 = 300.000.000,00 | - |
| entitas anak jasa | 400.000.000 × 60% ÷ 5.000.000 = 48 | 48 × 4.000.000 = 192.000.000,00 | pendapatan | min(0,00 + 192.000.000,00; 192.000.000,00 × 45 ÷ 31 = 278.709.677,42) = 192.000.000,00 | 0,00 + 192.000.000,00 − 192.000.000,00 = 0,00 | - |
| asosiasi | 800.000.000 × 50% ÷ 8.000.000 = 50 | 50 × 3.000.000 = 150.000.000,00 | pengurang nilai | min(0,00 + 150.000.000,00; 150.000.000,00 × 15 ÷ 31 = 72.580.645,16) = 72.580.645,16 | 0,00 + 150.000.000,00 − 72.580.645,16 = 77.419.354,84 | 800.000.000 × 0,4 = 320.000.000,00 |
| ventura bersama | 0 | 0 | - | min(0,00 + 0,00; 0,00 × 20 ÷ 31 = 0,00) = 0,00 | 0,00 + 0,00 − 0,00 = 0,00 | 200.000.000 × 0,5 = 100.000.000,00 |
| saham tercatat nilai wajar laba rugi | 0 | 0 | - | min(0,00 + 0,00; 0,00 × 12 ÷ 31 = 0,00) = 0,00 | 0,00 + 0,00 − 0,00 = 0,00 | - |
| saham tercatat nilai wajar OCI | 0 | 0 | - | min(0,00 + 0,00; 0,00 × 7 ÷ 31 = 0,00) = 0,00 | 0,00 + 0,00 − 0,00 = 0,00 | - |
| obligasi tercatat nilai wajar | 0 | 0 | - | min(0,00 + 0,00; 0,00 × 0 ÷ 31 = 0,00) = 0,00 | 0,00 + 0,00 − 0,00 = 0,00 | - |

### 3.4 Nilai tercatat penyertaan dan penurunan nilai (K-22, K-30, K-31)
| Investee | Nilai awal | + kapitalisasi | − nilai dilepas = awal × porsi | + bagian laba | − dividen EKUITAS | = sebelum penurunan | Terpulihkan | Penurunan = max(0; sebelum − terpulihkan) | Nilai akhir | Hasil pelepasan | Laba (rugi) pelepasan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| entitas anak operasi | 13.500.000.000,00 | 0 | 0,00 | 0,00 | 0,00 | 13.500.000.000,00 | kosong | 0,00 | 13.500.000.000,00 | 0 | 0 |
| entitas anak jasa | 4.800.000.000,00 | 0 | 0,00 | 0,00 | 0,00 | 4.800.000.000,00 | kosong | 0,00 | 4.800.000.000,00 | 0 | 0 |
| asosiasi | 7.500.000.000,00 | 602.400.000 | 0,00 | 320.000.000,00 | 150.000.000,00 | 8.272.400.000,00 | kosong | 0,00 | 8.272.400.000,00 | 0 | 0 |
| ventura bersama | 3.000.000.000,00 | 0 | 0,00 | 100.000.000,00 | 0,00 | 3.100.000.000,00 | kosong | 0,00 | 3.100.000.000,00 | 0 | 0 |

### 3.5 Nilai wajar, bunga obligasi (K-22, K-28, K-29)
| Investee | Nilai awal | + kapitalisasi | − nilai dilepas | Nilai akhir = lembar × harga pasar | Perubahan nilai wajar | Hasil pelepasan | Laba pelepasan ke LR | OCI = perubahan + hasil − dilepas | Bunga = nilai awal × kupon ÷ 12 |
|---|---|---|---|---|---|---|---|---|---|
| saham tercatat nilai wajar laba rugi | 5.000.000.000,00 | 520.000.000 | 1.500.000.000,00 | 800.000 × 5.400 = 4.320.000.000 | 4.320.000.000 − (5.000.000.000,00 + 520.000.000 − 1.500.000.000,00) = 300.000.000,00 | 300.000 × 5.300 = 1.590.000.000 | 90.000.000,00 | - | 0 |
| saham tercatat nilai wajar OCI | 6.000.000.000,00 | 0 | 0,00 | 2.000.000 × 2.950 = 5.900.000.000 | 5.900.000.000 − (6.000.000.000,00 + 0 − 0,00) = -100.000.000,00 | 0 | 0,00 | -100.000.000,00 | 0 |
| obligasi tercatat nilai wajar | 1.010.000.000,00 | 0 | 0,00 | 1.000.000 × 1.015 = 1.015.000.000 | 1.015.000.000 − (1.010.000.000,00 + 0 − 0,00) = 5.000.000,00 | 0 | 0,00 | 5.000.000,00 | 1.010.000.000,00 × 8% ÷ 12 = 6.733.333,33 |

### 3.6 Pinjaman ke entitas anak dan titipan (K-32, K-33)
| Pinjaman | Pokok awal | Pencairan | Pelunasan | Pokok akhir | Bunga = pokok awal × suku ÷ 12 | Cadangan akhir = pokok akhir × tingkat | Beban kerugian kredit = akhir − awal |
|---|---|---|---|---|---|---|---|
| pinjaman modal kerja ke entitas anak | 3.000.000.000 | 0 | 0 | 3.000.000.000 | 3.000.000.000 × 9% ÷ 12 = 22.500.000,00 | 3.000.000.000 × 2% = 60.000.000,00 | 60.000.000,00 − 50.000.000,00 = 10.000.000,00 |
| pinjaman investasi ke entitas anak | 6.000.000.000 | 0 | 500.000.000 | 5.500.000.000 | 6.000.000.000 × 10% ÷ 12 = 50.000.000,00 | 5.500.000.000 × 1,5% = 82.500.000,00 | 82.500.000,00 − 90.000.000,00 = -7.500.000,00 |

Titipan kas = 400.000.000 + 250.000.000 − 0 = 650.000.000.

### 3.7 Rekap engine (K-34..K-38)
- Pendapatan dividen 192.000.000,00 + bagian laba 420.000.000,00 + nilai wajar NW_LR 300.000.000,00 + laba pelepasan 90.000.000,00 + bunga pinjaman anak 72.500.000,00 + bunga obligasi 6.733.333,33 − penurunan nilai 0,00 − kerugian kredit 2.500.000,00 − biaya transaksi NW_LR 1.560.000,00 − jasa pendukung 25.100.000,00 = **pendapatan investasi neto 1.052.073.333,33**.
- Porsi usaha pokok 100%: di atas laba usaha 1.052.073.333,33; di bawah beban keuangan 0,00.
- Kas diterima dari investasi = kas dividen 377.419.354,84 + bunga anak 72.500.000,00 + bunga obligasi 6.733.333,33 − biaya transaksi NW_LR 1.560.000,00 − pendukung 25.100.000,00 = 429.992.688,17; bagian nonkas = 622.080.645,16.
- Arus kas investasi engine = hasil pelepasan 1.590.000.000 − kas akuisisi dikapitalisasi 1.122.400.000 − pencairan pinjaman anak 0 + pelunasan 500.000.000 = 967.600.000.
- PPh final = bunga obligasi 6.733.333,33 × 10% + hasil melalui bursa 1.590.000.000 × 0,1% = 2.263.333,33; disetor tunai bulan ini; saldo PPh final tetap -3.000.000.
- Koreksi fiskal investasi = penurunan nilai 0,00 + kerugian kredit 2.500.000,00 − dividen 192.000.000,00 − bagian laba 420.000.000,00 − nilai wajar NW_LR 300.000.000,00 − bunga obligasi 6.733.333,33 − laba pelepasan × porsi bursa 90.000.000,00 = -1.006.233.333,33.
- OCI investasi = -95.000.000,00. Saldo investasi = penyertaan 29.672.400.000,00 + nilai wajar 11.235.000.000,00 + pokok 8.500.000.000 − cadangan 142.500.000,00 + piutang dividen 264.580.645,16 = **49.529.480.645,16**.

### 3.8 SDM per kelompok (K-50..K-58)
| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = gaji × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 25.200.000 | 6 × 25.200.000 × 1,05 = 158.760.000 | 12.600.000,00 | 25.200.000,00 | 2.880.000 + 5.594.400 + 362.880 + 453.600 + 1.200.000 = 10.490.880 | 207.050.880,00 | 158.760.000,00 × 5 ÷ 31 = 25.606.451,61 | 10.490.880 × 10 ÷ 31 = 3.384.154,84 |
| TIDAK_LANGSUNG | 12.075.000 | 2 × 12.075.000 × 1,03 = 24.874.500 | 2.012.500,00 | 2.012.500,00 | 960.000 + 893.550 + 57.960 + 72.450 + 400.000 = 2.383.960 | 31.283.460,00 | 24.874.500,00 × 5 ÷ 31 = 4.012.016,13 | 2.383.960 × 10 ÷ 31 = 769.019,35 |
| STAF_PABRIK | 14.700.000 | 3 × 14.700.000 × 1 = 44.100.000 | 3.675.000,00 | 3.675.000,00 | 1.440.000 + 1.631.700 + 105.840 + 132.300 + 600.000 = 3.909.840 | 55.359.840,00 | 44.100.000,00 × 5 ÷ 31 = 7.112.903,23 | 3.909.840 × 10 ÷ 31 = 1.261.238,71 |
| JUAL | 12.600.000 | 2 × 12.600.000 × 1 = 25.200.000 | 2.100.000,00 | 2.100.000,00 | 960.000 + 932.400 + 60.480 + 75.600 + 400.000 = 2.428.480 | 31.828.480,00 | 25.200.000,00 × 5 ÷ 31 = 4.064.516,13 | 2.428.480 × 10 ÷ 31 = 783.380,65 |
| UMUM | 18.900.000 | 5 × 18.900.000 × 1 = 94.500.000 | 7.875.000,00 | 7.875.000,00 | 2.400.000 + 3.496.500 + 226.800 + 283.500 + 1.000.000 = 7.406.800 | 117.656.800,00 | 94.500.000,00 × 5 ÷ 31 = 15.241.935,48 | 7.406.800 × 10 ÷ 31 = 2.389.290,32 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 108.000.000,00 | 12.600.000,00 | 0,00 | 120.600.000,00 | 240.000.000,00 | 25.200.000,00 | 0,00 | 265.200.000,00 |
| TIDAK_LANGSUNG | 17.250.000,00 | 2.012.500,00 | 0,00 | 19.262.500,00 | 19.166.667,00 | 2.012.500,00 | 0,00 | 21.179.167,00 |
| STAF_PABRIK | 31.500.000,00 | 3.675.000,00 | 0,00 | 35.175.000,00 | 35.000.000,00 | 3.675.000,00 | 0,00 | 38.675.000,00 |
| JUAL | 18.000.000,00 | 2.100.000,00 | 0,00 | 20.100.000,00 | 20.000.000,00 | 2.100.000,00 | 0,00 | 22.100.000,00 |
| UMUM | 67.500.000,00 | 7.875.000,00 | 0,00 | 75.375.000,00 | 75.000.000,00 | 7.875.000,00 | 0,00 | 82.875.000,00 |

### 3.9 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan = (harga − nilai sisa) ÷ umur | Dilepas (harga / akumulasi) | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| peralatan unit investasi | 600.000.000 | 240.000.000,00 | 0 | 0 | (600.000.000 − 0) ÷ 60 = 10.000.000,00 | - | 0 | 600.000.000 | 250.000.000,00 | 0 |
| kendaraan pemasaran | 330.000.000 | 210.000.000,00 | 0 | 0 | (330.000.000 − 30.000.000) ÷ 60 = 5.000.000,00 | - | 0 | 330.000.000 | 215.000.000,00 | 0 |
| kendaraan direksi | 880.000.000 | 300.000.000,00 | 0 | 0 | (880.000.000 − 80.000.000) ÷ 96 = 8.333.333,33 | - | 0 | 880.000.000 | 308.333.333,33 | 0 |
| perangkat TI kantor | 0 | 0,00 | 120.000.000 | 0 | 0 | - | 0 | 0 | 0,00 | 120.000.000 |

Sewa belum mulai: aset hak guna dan liabilitas sewa nol.

Biaya dibayar di muka: amortisasi saldo pembuka = min(9.000.000 ÷ 3; sisa 9.000.000) = 3.000.000; amortisasi pembayaran baru = 1.500.000; saldo akhir = 9.000.000 + 18.000.000 − 4.500.000 = 22.500.000.

### 3.10 Laba rugi (K-37, K-40..K-45, K-100, K-83..K-87)
- **Beban pokok penjualan** (K-37) = 1 × (SDM LANGSUNG + TIDAK_LANGSUNG + STAF_PABRIK 293.694.180,00 + penyusutan register PABRIK 10.000.000,00 + penyusutan hak guna PABRIK 0,00) = **303.694.180,00**.
- Pengiriman 0 (K-40); komisi = 150.000.000,00 × 2% = 3.000.000,00; promosi = 5.000.000 × 1,004 = 5.020.000,00; listing 1.500.000. Cadangan kerugian piutang akhir 7.434.193,55 − awal 6.100.000,00 = beban 1.334.193,55.
- **Beban penjualan** = 3.000.000,00 + 5.020.000,00 + 1.500.000 + SDM JUAL 31.828.480,00 + penyusutan JUAL 5.000.000,00 + kerugian piutang 1.334.193,55 = **47.682.673,55**.
- Beban umum tunai = jumlah dasar 58.500.000 × 1,004 = 58.734.000,00. **Beban umum** = 58.734.000,00 + SDM UMUM 117.656.800,00 + penyusutan UMUM 8.333.333,33 + imbalan kerja 6.000.000 + amortisasi dibayar di muka 4.500.000 + biaya bersama 6.000.000 = **201.224.133,33**.
- **Lain-lain** = laba pelepasan register 0,00 + lain-lain 0 − provisi 2.000.000 = **-2.000.000,00** (pendapatan investasi neto tidak di pos ini).
- **Laba usaha** = 650.000.000,00 − 303.694.180,00 − 47.682.673,55 − 201.224.133,33 + -2.000.000,00 + investasi bagian usaha 1.052.073.333,33 = **1.147.472.346,45**.
- Penyusutan total (K-101) = register 23.333.333,33 + hak guna 0,00 = 23.333.333,33; EBITDA = 1.170.805.679,78.
- Beban keuangan = bunga kredit investasi 4.000.000.000 × 9,5% ÷ 12 = 31.666.666,67 + bunga rekening koran 300.000.000,00 × 11% ÷ 12 = 2.750.000,00 + bunga sewa 0,00 − pendapatan bunga 2.000.000 = **32.416.666,67**.
- **Laba sebelum pajak** = 1.147.472.346,45 − 32.416.666,67 + investasi di bawah beban keuangan 0,00 = **1.115.055.679,78**.
- PPh (K-83): penghasilan kena pajak kumulatif = laba sebelum pajak kumulatif 1.115.055.679,78 + koreksi input kumulatif 8.000.000 + koreksi investasi kumulatif -1.006.233.333,33 − rugi fiskal awal 30.000.000 = 86.822.346,45; PPh tahun berjalan = max(0; itu) × 22% = 19.100.916,22; beban pajak kini = 19.100.916,22 − 0,00 = **19.100.916,22**.
- Pajak tangguhan (K-85): beban = 5.000.000 − 4.000.000 = 1.000.000. PPh final 2.263.333,33.
- **Laba bersih** = 1.115.055.679,78 − 19.100.916,22 − 1.000.000 − 2.263.333,33 = **1.092.691.430,23**. Penghasilan komprehensif lain = pengukuran kembali 0 + nilai wajar investasi -95.000.000,00 = -95.000.000,00; laba komprehensif 997.691.430,23.

### 3.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran = (500.000.000,00 × 100% + 150.000.000,00 × 60%) × 11% = 64.900.000,00.
- Dasar pembelian non-bahan = beban umum tunai 58.734.000,00 + pengiriman 0 + promosi 5.020.000,00 + listing 1.500.000 = 65.254.000,00. PPN masukan = (65.254.000,00 + capex 120.000.000) × 11% × 90% = 18.340.146,00.
- Setoran = kurang bayar bulan lalu 25.000.000,00. **Saldo PPN** = 25.000.000,00 + 64.900.000,00 − 18.340.146,00 − 25.000.000,00 = **46.559.854,00**.
- **Utang PPh** = 15.000.000,00 + 19.100.916,22 − PPh 25 20.000.000 − PPh 29 0 = **14.100.916,22**.

### 3.12 Modal kerja (K-90..K-96)
- Piutang: jasa manajemen ke entitas anak 500.000.000,00 × (1 + 100% × 11%) × 30 ÷ 31 = 537.096.774,19; jasa pendukung ke pihak berelasi lain 150.000.000,00 × (1 + 60% × 11%) × 20 ÷ 31 = 103.161.290,32; jumlah 640.258.064,52; cadangan 7.434.193,55.
- Utang usaha bahan = 0 (awal 12.000.000). Utang lain-lain = 65.254.000,00 × 1,099 × 20 ÷ 31 = 46.267.190,97. Akrual = 58.734.000,00 × 5 ÷ 31 = 9.473.225,81.
- Liabilitas imbalan kerja = 150.000.000 + 6.000.000 − 0 + 0 = 156.000.000. Provisi = 10.000.000 + 2.000.000 − 0 = 12.000.000.
- **Aset modal kerja** = piutang 640.258.064,52 − cadangan 7.434.193,55 + uang muka pemasok 5.000.000 + dibayar di muka 22.500.000 + PPh final dibayar di muka 3.000.000 = **663.323.870,97**.
- **Liabilitas modal kerja** = utang usaha 0 + utang lain 46.267.190,97 + uang muka pelanggan 10.000.000 + akrual 9.473.225,81 + THR 270.512.500,00 + gaji 56.037.822,58 + BPJS 8.587.083,87 + bonus 430.029.167,00 + imbalan kerja 156.000.000 + utang PPh 14.100.916,22 + saldo PPN 46.559.854,00 + provisi 12.000.000 + titipan 650.000.000 = **1.709.567.760,45**.

### 3.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 1.092.691.430,23 + penyusutan 23.333.333,33 + pajak tangguhan 1.000.000 − laba pelepasan register 0,00 − nonkas investasi 622.080.645,16 − kenaikan aset modal kerja (663.323.870,97 − 524.900.000,00) + kenaikan liabilitas modal kerja (1.709.567.760,45 − 1.369.216.667,00) − pengukuran kembali 0 = **696.871.340,88**.
- **Investasi** = hasil pelepasan register 0 − capex 120.000.000 + arus investasi engine 967.600.000 = **847.600.000**.
- **Pendanaan sebelum rekening koran** = pencairan 0 − angsuran 100.000.000 − pokok sewa 0,00 + setoran modal 0 − dividen 0 = **-100.000.000,00**.
- Kas sebelum rekening koran = 900.000.000,00 + 696.871.340,88 + 847.600.000 + -100.000.000,00 = 2.344.471.340,88; di atas kas minimum 500.000.000: kelebihan 1.844.471.340,88, saldo rekening koran 300.000.000,00; dilunasi 300.000.000,00. Saldo rekening koran akhir 0,00.
- **Pendanaan** = -400.000.000,00; arus kas bersih = 1.144.471.340,88; **kas akhir = 2.044.471.340,88**. Uji kas metode langsung: penerimaan 3.389.294.623,66 − pengeluaran 2.244.823.282,77 memberi kas akhir 2.044.471.340,88 (selisih 0,00).

### 3.14 Neraca (K-102)
- **Jumlah aset** = kas 2.044.471.340,88 + aset modal kerja 663.323.870,97 + aset tetap register (1.810.000.000 − 773.333.333,33) + AdP 120.000.000 + hak guna 0,00 + pajak tangguhan 4.000.000 + saldo investasi 49.529.480.645,16 = **53.397.942.523,68**.
- **Jumlah liabilitas** = liabilitas modal kerja 1.709.567.760,45 + kredit investasi 3.900.000.000 + rekening koran 0,00 + liabilitas sewa 0,00 = **5.609.567.760,45**.
- **Ekuitas** = modal 30.000.000.000 + saldo laba (16.790.683.333,00 + 1.092.691.430,23 − 0 = 17.883.374.763,23) + akumulasi OCI -95.000.000,00 = **47.788.374.763,23**. Aset − liabilitas − ekuitas = 0,00.

## 4. Hitungan tangan Februari 2027 (2027-02, 28 hari, indeks inflasi 1,010024, indeks upah 1,05)

### 4.1 Jasa manajemen dan pendukung (K-12, K-16, K-18)
- jasa manajemen ke entitas anak: 18.500.000.000 × 2,5% = 462.500.000,00; jasa pendukung ke pihak berelasi lain: 3.400.000.000 × 5% = 170.000.000,00. **Pendapatan bersih = 632.500.000,00**.
- Biaya jasa pendukung = 25.000.000 × 1,010024 = 25.250.600,00.

### 4.2 Lembar, akuisisi, pelepasan (K-20..K-22)
| Investee | Lembar awal | Lembar dibeli = anggaran ÷ harga | Harga akuisisi | Biaya transaksi = anggaran × % | Dikapitalisasi (kas akuisisi) | Beban transaksi NW_LR | Lembar dilepas | Porsi dilepas = dilepas ÷ awal | Lembar akhir | Persentase = akhir ÷ beredar |
|---|---|---|---|---|---|---|---|---|---|---|
| entitas anak operasi | 9.000.000 | 2.000.000.000 ÷ 2.000 = 1.000.000 | 2.000.000.000 | 2.000.000.000 × 0,5% = 10.000.000 | 2.010.000.000 | 0 | 0 | 0 | 10.000.000 | 10.000.000 ÷ 10.000.000 = 1 |
| entitas anak jasa | 4.000.000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4.000.000 | 4.000.000 ÷ 5.000.000 = 0,8 |
| asosiasi | 3.200.000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3.200.000 | 3.200.000 ÷ 8.000.000 = 0,4 |
| ventura bersama | 2.000.000 | 0 | 0 | 0 | 0 | 0 | 500.000 | 500.000 ÷ 2.000.000 = 0,25 | 1.500.000 | 1.500.000 ÷ 4.000.000 = 0,375 |
| saham tercatat nilai wajar laba rugi | 800.000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 800.000 | 800.000 ÷ 500.000.000 = 0,0016 |
| saham tercatat nilai wajar OCI | 2.000.000 | 310.000.000 ÷ 3.100 = 100.000 | 310.000.000 | 310.000.000 × 0,35% = 1.085.000 | 311.085.000 | 0 | 0 | 0 | 2.100.000 | 2.100.000 ÷ 800.000.000 = 0,002625 |
| obligasi tercatat nilai wajar | 1.000.000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.000.000 | 1.000.000 ÷ 50.000.000 = 0,02 |

### 4.3 Dividen, piutang dividen, bagian laba (K-24..K-27)
| Investee | Dividen per lembar = laba × rasio ÷ beredar | Dividen = per lembar × lembar awal | Pendapatan / pengurang nilai | Piutang akhir = min(awal + dividen; dividen × hari ÷ hari kalender) | Kas dividen = awal + dividen − akhir | Bagian laba = laba × persentase |
|---|---|---|---|---|---|---|
| entitas anak operasi | 1.000.000.000 × 40% ÷ 10.000.000 = 40 | 40 × 9.000.000 = 360.000.000,00 | pendapatan | min(0,00 + 360.000.000,00; 360.000.000,00 × 10 ÷ 28 = 128.571.428,57) = 128.571.428,57 | 0,00 + 360.000.000,00 − 128.571.428,57 = 231.428.571,43 | - |
| entitas anak jasa | 0 | 0 | - | min(192.000.000,00 + 0,00; 0,00 × 45 ÷ 28 = 0,00) = 0,00 | 192.000.000,00 + 0,00 − 0,00 = 192.000.000,00 | - |
| asosiasi | 0 | 0 | - | min(72.580.645,16 + 0,00; 0,00 × 15 ÷ 28 = 0,00) = 0,00 | 72.580.645,16 + 0,00 − 0,00 = 72.580.645,16 | 900.000.000 × 0,4 = 360.000.000,00 |
| ventura bersama | 0 | 0 | - | min(0,00 + 0,00; 0,00 × 20 ÷ 28 = 0,00) = 0,00 | 0,00 + 0,00 − 0,00 = 0,00 | 240.000.000 × 0,375 = 90.000.000,00 |
| saham tercatat nilai wajar laba rugi | 0 | 0 | - | min(0,00 + 0,00; 0,00 × 12 ÷ 28 = 0,00) = 0,00 | 0,00 + 0,00 − 0,00 = 0,00 | - |
| saham tercatat nilai wajar OCI | 60.000.000.000 × 30% ÷ 800.000.000 = 22,5 | 22,5 × 2.000.000 = 45.000.000,00 | pendapatan | min(0,00 + 45.000.000,00; 45.000.000,00 × 7 ÷ 28 = 11.250.000,00) = 11.250.000,00 | 0,00 + 45.000.000,00 − 11.250.000,00 = 33.750.000,00 | - |
| obligasi tercatat nilai wajar | 0 | 0 | - | min(0,00 + 0,00; 0,00 × 0 ÷ 28 = 0,00) = 0,00 | 0,00 + 0,00 − 0,00 = 0,00 | - |

### 4.4 Nilai tercatat penyertaan dan penurunan nilai (K-22, K-30, K-31)
| Investee | Nilai awal | + kapitalisasi | − nilai dilepas = awal × porsi | + bagian laba | − dividen EKUITAS | = sebelum penurunan | Terpulihkan | Penurunan = max(0; sebelum − terpulihkan) | Nilai akhir | Hasil pelepasan | Laba (rugi) pelepasan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| entitas anak operasi | 13.500.000.000,00 | 2.010.000.000 | 0,00 | 0,00 | 0,00 | 15.510.000.000,00 | 20.000.000.000 | 0,00 | 15.510.000.000,00 | 0 | 0 |
| entitas anak jasa | 4.800.000.000,00 | 0 | 0,00 | 0,00 | 0,00 | 4.800.000.000,00 | kosong | 0,00 | 4.800.000.000,00 | 0 | 0 |
| asosiasi | 8.272.400.000,00 | 0 | 0,00 | 360.000.000,00 | 0,00 | 8.632.400.000,00 | kosong | 0,00 | 8.632.400.000,00 | 0 | 0 |
| ventura bersama | 3.100.000.000,00 | 0 | 775.000.000,00 | 90.000.000,00 | 0,00 | 2.415.000.000,00 | kosong | 0,00 | 2.415.000.000,00 | 500.000 × 1.800 = 900.000.000 | 900.000.000 − 775.000.000,00 = 125.000.000,00 |

### 4.5 Nilai wajar, bunga obligasi (K-22, K-28, K-29)
| Investee | Nilai awal | + kapitalisasi | − nilai dilepas | Nilai akhir = lembar × harga pasar | Perubahan nilai wajar | Hasil pelepasan | Laba pelepasan ke LR | OCI = perubahan + hasil − dilepas | Bunga = nilai awal × kupon ÷ 12 |
|---|---|---|---|---|---|---|---|---|---|
| saham tercatat nilai wajar laba rugi | 4.320.000.000,00 | 0 | 0,00 | 800.000 × 5.100 = 4.080.000.000 | 4.080.000.000 − (4.320.000.000,00 + 0 − 0,00) = -240.000.000,00 | 0 | 0,00 | - | 0 |
| saham tercatat nilai wajar OCI | 5.900.000.000,00 | 311.085.000 | 0,00 | 2.100.000 × 3.150 = 6.615.000.000 | 6.615.000.000 − (5.900.000.000,00 + 311.085.000 − 0,00) = 403.915.000,00 | 0 | 0,00 | 403.915.000,00 | 0 |
| obligasi tercatat nilai wajar | 1.015.000.000,00 | 0 | 0,00 | 1.000.000 × 1.005 = 1.005.000.000 | 1.005.000.000 − (1.015.000.000,00 + 0 − 0,00) = -10.000.000,00 | 0 | 0,00 | -10.000.000,00 | 1.015.000.000,00 × 8% ÷ 12 = 6.766.666,67 |

### 4.6 Pinjaman ke entitas anak dan titipan (K-32, K-33)
| Pinjaman | Pokok awal | Pencairan | Pelunasan | Pokok akhir | Bunga = pokok awal × suku ÷ 12 | Cadangan akhir = pokok akhir × tingkat | Beban kerugian kredit = akhir − awal |
|---|---|---|---|---|---|---|---|
| pinjaman modal kerja ke entitas anak | 3.000.000.000 | 1.000.000.000 | 0 | 4.000.000.000 | 3.000.000.000 × 9% ÷ 12 = 22.500.000,00 | 4.000.000.000 × 2% = 80.000.000,00 | 80.000.000,00 − 60.000.000,00 = 20.000.000,00 |
| pinjaman investasi ke entitas anak | 5.500.000.000 | 0 | 0 | 5.500.000.000 | 5.500.000.000 × 10% ÷ 12 = 45.833.333,33 | 5.500.000.000 × 1,5% = 82.500.000,00 | 82.500.000,00 − 82.500.000,00 = 0,00 |

Titipan kas = 650.000.000 + 0 − 300.000.000 = 350.000.000.

### 4.7 Rekap engine (K-34..K-38)
- Pendapatan dividen 405.000.000,00 + bagian laba 450.000.000,00 + nilai wajar NW_LR -240.000.000,00 + laba pelepasan 125.000.000,00 + bunga pinjaman anak 68.333.333,33 + bunga obligasi 6.766.666,67 − penurunan nilai 0,00 − kerugian kredit 20.000.000,00 − biaya transaksi NW_LR 0,00 − jasa pendukung 25.250.600,00 = **pendapatan investasi neto 769.849.400,00**.
- Porsi usaha pokok 60%: di atas laba usaha 461.909.640,00; di bawah beban keuangan 307.939.760,00.
- Kas diterima dari investasi = kas dividen 529.759.216,59 + bunga anak 68.333.333,33 + bunga obligasi 6.766.666,67 − biaya transaksi NW_LR 0,00 − pendukung 25.250.600,00 = 579.608.616,59; bagian nonkas = 190.240.783,41.
- Arus kas investasi engine = hasil pelepasan 900.000.000 − kas akuisisi dikapitalisasi 2.321.085.000 − pencairan pinjaman anak 1.000.000.000 + pelunasan 0 = -2.421.085.000.
- PPh final = bunga obligasi 6.766.666,67 × 10% + hasil melalui bursa 0 × 0,1% = 676.666,67; disetor tunai bulan ini; saldo PPh final tetap -3.000.000.
- Koreksi fiskal investasi = penurunan nilai 0,00 + kerugian kredit 20.000.000,00 − dividen 405.000.000,00 − bagian laba 450.000.000,00 − nilai wajar NW_LR -240.000.000,00 − bunga obligasi 6.766.666,67 − laba pelepasan × porsi bursa 0,00 = -601.766.666,67.
- OCI investasi = 393.915.000,00. Saldo investasi = penyertaan 31.357.400.000,00 + nilai wajar 11.700.000.000,00 + pokok 9.500.000.000 − cadangan 162.500.000,00 + piutang dividen 139.821.428,57 = **52.534.721.428,57**.

### 4.8 SDM per kelompok (K-50..K-58)
| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = gaji × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 25.200.000 | 6 × 25.200.000 × 1,05 = 158.760.000 | 12.600.000,00 | 25.200.000,00 | 2.880.000 + 5.594.400 + 362.880 + 453.600 + 1.200.000 = 10.490.880 | 207.050.880,00 | 158.760.000,00 × 5 ÷ 28 = 28.350.000,00 | 10.490.880 × 10 ÷ 28 = 3.746.742,86 |
| TIDAK_LANGSUNG | 12.075.000 | 2 × 12.075.000 × 1,03 = 24.874.500 | 2.012.500,00 | 2.012.500,00 | 960.000 + 893.550 + 57.960 + 72.450 + 400.000 = 2.383.960 | 31.283.460,00 | 24.874.500,00 × 5 ÷ 28 = 4.441.875,00 | 2.383.960 × 10 ÷ 28 = 851.414,29 |
| STAF_PABRIK | 14.700.000 | 3 × 14.700.000 × 1 = 44.100.000 | 3.675.000,00 | 3.675.000,00 | 1.440.000 + 1.631.700 + 105.840 + 132.300 + 600.000 = 3.909.840 | 55.359.840,00 | 44.100.000,00 × 5 ÷ 28 = 7.875.000,00 | 3.909.840 × 10 ÷ 28 = 1.396.371,43 |
| JUAL | 12.600.000 | 2 × 12.600.000 × 1 = 25.200.000 | 2.100.000,00 | 2.100.000,00 | 960.000 + 932.400 + 60.480 + 75.600 + 400.000 = 2.428.480 | 31.828.480,00 | 25.200.000,00 × 5 ÷ 28 = 4.500.000,00 | 2.428.480 × 10 ÷ 28 = 867.314,29 |
| UMUM | 18.900.000 | 5 × 18.900.000 × 1 = 94.500.000 | 7.875.000,00 | 7.875.000,00 | 2.400.000 + 3.496.500 + 226.800 + 283.500 + 1.000.000 = 7.406.800 | 117.656.800,00 | 94.500.000,00 × 5 ÷ 28 = 16.875.000,00 | 7.406.800 × 10 ÷ 28 = 2.645.285,71 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 120.600.000,00 | 12.600.000,00 | 0,00 | 133.200.000,00 | 265.200.000,00 | 25.200.000,00 | 290.400.000,00 | 0,00 |
| TIDAK_LANGSUNG | 19.262.500,00 | 2.012.500,00 | 0,00 | 21.275.000,00 | 21.179.167,00 | 2.012.500,00 | 23.191.667,00 | 0,00 |
| STAF_PABRIK | 35.175.000,00 | 3.675.000,00 | 0,00 | 38.850.000,00 | 38.675.000,00 | 3.675.000,00 | 42.350.000,00 | 0,00 |
| JUAL | 20.100.000,00 | 2.100.000,00 | 0,00 | 22.200.000,00 | 22.100.000,00 | 2.100.000,00 | 24.200.000,00 | 0,00 |
| UMUM | 75.375.000,00 | 7.875.000,00 | 0,00 | 83.250.000,00 | 82.875.000,00 | 7.875.000,00 | 90.750.000,00 | 0,00 |

### 4.9 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan = (harga − nilai sisa) ÷ umur | Dilepas (harga / akumulasi) | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| peralatan unit investasi | 600.000.000 | 250.000.000,00 | 0 | 0 | (600.000.000 − 0) ÷ 60 = 10.000.000,00 | - | 0 | 600.000.000 | 260.000.000,00 | 0 |
| kendaraan pemasaran | 330.000.000 | 215.000.000,00 | 0 | 0 | (330.000.000 − 30.000.000) ÷ 60 = 5.000.000,00 | - | 0 | 330.000.000 | 220.000.000,00 | 0 |
| kendaraan direksi | 880.000.000 | 308.333.333,33 | 0 | 0 | (880.000.000 − 80.000.000) ÷ 96 = 8.333.333,33 | - | 0 | 880.000.000 | 316.666.666,67 | 0 |
| perangkat TI kantor | 0 | 0,00 | 0 | 120.000.000 | (120.000.000 − 0) ÷ 48 = 2.500.000,00 | - | 0 | 120.000.000 | 2.500.000,00 | 0 |

Sewa mulai bulan ini: nilai kini anuitas di muka = 15.000.000 × (1 − (1 + 0,008333333)^−24) ÷ 0,008333333 × (1 + 0,008333333) = 327.771.679,37. Liabilitas akhir = 327.771.679,37 − 15.000.000 = 312.771.679,37; bunga 0. Penyusutan hak guna = 327.771.679,37 ÷ 24 = 13.657.153,31; aset hak guna akhir 314.114.526,06. Porsi pokok 15.000.000,00.

Biaya dibayar di muka: amortisasi saldo pembuka = min(9.000.000 ÷ 3; sisa 6.000.000) = 3.000.000; amortisasi pembayaran baru = 1.500.000; saldo akhir = 22.500.000 + 0 − 4.500.000 = 18.000.000.

### 4.10 Laba rugi (K-37, K-40..K-45, K-100, K-83..K-87)
- **Beban pokok penjualan** (K-37) = 1 × (SDM LANGSUNG + TIDAK_LANGSUNG + STAF_PABRIK 293.694.180,00 + penyusutan register PABRIK 10.000.000,00 + penyusutan hak guna PABRIK 13.657.153,31) = **317.351.333,31**.
- Pengiriman 0 (K-40); komisi = 170.000.000,00 × 2% = 3.400.000,00; promosi = 5.000.000 × 1,010024 = 5.050.120,00; listing 1.500.000. Cadangan kerugian piutang akhir 8.089.303,57 − awal 7.434.193,55 = beban 655.110,02.
- **Beban penjualan** = 3.400.000,00 + 5.050.120,00 + 1.500.000 + SDM JUAL 31.828.480,00 + penyusutan JUAL 5.000.000,00 + kerugian piutang 655.110,02 = **47.433.710,02**.
- Beban umum tunai = jumlah dasar 58.500.000 × 1,010024 = 59.086.404,00. **Beban umum** = 59.086.404,00 + SDM UMUM 117.656.800,00 + penyusutan UMUM 10.833.333,33 + imbalan kerja 6.000.000 + amortisasi dibayar di muka 4.500.000 + biaya bersama 6.000.000 = **204.076.537,33**.
- **Lain-lain** = laba pelepasan register 0,00 + lain-lain 1.500.000 − provisi 2.000.000 = **-500.000,00** (pendapatan investasi neto tidak di pos ini).
- **Laba usaha** = 632.500.000,00 − 317.351.333,31 − 47.433.710,02 − 204.076.537,33 + -500.000,00 + investasi bagian usaha 461.909.640,00 = **525.048.059,34**.
- Penyusutan total (K-101) = register 25.833.333,33 + hak guna 13.657.153,31 = 39.490.486,64; EBITDA = 564.538.545,98.
- Beban keuangan = bunga kredit investasi 3.900.000.000 × 9,5% ÷ 12 = 30.875.000,00 + bunga rekening koran 0,00 × 11% ÷ 12 = 0,00 + bunga sewa 0,00 − pendapatan bunga 2.000.000 = **28.875.000,00**.
- **Laba sebelum pajak** = 525.048.059,34 − 28.875.000,00 + investasi di bawah beban keuangan 307.939.760,00 = **804.112.819,34**.
- PPh (K-83): penghasilan kena pajak kumulatif = laba sebelum pajak kumulatif 1.919.168.499,12 + koreksi input kumulatif 16.000.000 + koreksi investasi kumulatif -1.608.000.000,00 − rugi fiskal awal 30.000.000 = 297.168.499,12; PPh tahun berjalan = max(0; itu) × 22% = 65.377.069,81; beban pajak kini = 65.377.069,81 − 19.100.916,22 = **46.276.153,59**.
- Pajak tangguhan (K-85): beban = 4.000.000 − 2.000.000 = 2.000.000. PPh final 676.666,67.
- **Laba bersih** = 804.112.819,34 − 46.276.153,59 − 2.000.000 − 676.666,67 = **755.159.999,08**. Penghasilan komprehensif lain = pengukuran kembali 0 + nilai wajar investasi 393.915.000,00 = 393.915.000,00; laba komprehensif 1.149.074.999,08.

### 4.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran = (462.500.000,00 × 100% + 170.000.000,00 × 60%) × 11% = 62.095.000,00.
- Dasar pembelian non-bahan = beban umum tunai 59.086.404,00 + pengiriman 0 + promosi 5.050.120,00 + listing 1.500.000 = 65.636.524,00. PPN masukan = (65.636.524,00 + capex 0) × 11% × 90% = 6.498.015,88.
- Setoran = kurang bayar bulan lalu 46.559.854,00. **Saldo PPN** = 46.559.854,00 + 62.095.000,00 − 6.498.015,88 − 46.559.854,00 = **55.596.984,12**.
- **Utang PPh** = 14.100.916,22 + 46.276.153,59 − PPh 25 20.000.000 − PPh 29 0 = **40.377.069,81**.

### 4.12 Modal kerja (K-90..K-96)
- Piutang: jasa manajemen ke entitas anak 462.500.000,00 × (1 + 100% × 11%) × 30 ÷ 28 = 550.044.642,86; jasa pendukung ke pihak berelasi lain 170.000.000,00 × (1 + 60% × 11%) × 20 ÷ 28 = 129.442.857,14; jumlah 679.487.500,00; cadangan 8.089.303,57.
- Utang usaha bahan = 0 (awal 0). Utang lain-lain = 65.636.524,00 × 1,099 × 20 ÷ 28 = 51.524.671,34. Akrual = 59.086.404,00 × 5 ÷ 28 = 10.551.143,57.
- Liabilitas imbalan kerja = 156.000.000 + 6.000.000 − 20.000.000 + 0 = 142.000.000. Provisi = 12.000.000 + 2.000.000 − 4.000.000 = 10.000.000.
- **Aset modal kerja** = piutang 679.487.500,00 − cadangan 8.089.303,57 + uang muka pemasok 5.000.000 + dibayar di muka 18.000.000 + PPh final dibayar di muka 3.000.000 = **697.398.196,43**.
- **Liabilitas modal kerja** = utang usaha 0 + utang lain 51.524.671,34 + uang muka pelanggan 12.000.000 + akrual 10.551.143,57 + THR 298.775.000,00 + gaji 62.041.875,00 + BPJS 9.507.128,57 + bonus 0,00 + imbalan kerja 142.000.000 + utang PPh 40.377.069,81 + saldo PPN 55.596.984,12 + provisi 10.000.000 + titipan 350.000.000 = **1.042.373.872,41**.

### 4.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 755.159.999,08 + penyusutan 39.490.486,64 + pajak tangguhan 2.000.000 − laba pelepasan register 0,00 − nonkas investasi 190.240.783,41 − kenaikan aset modal kerja (697.398.196,43 − 663.323.870,97) + kenaikan liabilitas modal kerja (1.042.373.872,41 − 1.709.567.760,45) − pengukuran kembali 0 = **-94.858.511,18**.
- **Investasi** = hasil pelepasan register 0 − capex 0 + arus investasi engine -2.421.085.000 = **-2.421.085.000**.
- **Pendanaan sebelum rekening koran** = pencairan 800.000.000 − angsuran 100.000.000 − pokok sewa 15.000.000,00 + setoran modal 0 − dividen 0 = **685.000.000,00**.
- Kas sebelum rekening koran = 2.044.471.340,88 + -94.858.511,18 + -2.421.085.000 + 685.000.000,00 = 213.527.829,70; di bawah kas minimum 500.000.000: kekurangan 286.472.170,30, sisa plafon 1.000.000.000 − 0,00 = 1.000.000.000,00; ditarik 286.472.170,30. Saldo rekening koran akhir 286.472.170,30.
- **Pendanaan** = 971.472.170,30; arus kas bersih = -1.544.471.340,88; **kas akhir = 500.000.000,00**. Uji kas metode langsung: penerimaan 3.252.196.951,40 − pengeluaran 4.796.668.292,29 memberi kas akhir 500.000.000,00 (selisih 0,00).

### 4.14 Neraca (K-102)
- **Jumlah aset** = kas 500.000.000,00 + aset modal kerja 697.398.196,43 + aset tetap register (1.930.000.000 − 799.166.666,67) + AdP 0 + hak guna 314.114.526,06 + pajak tangguhan 2.000.000 + saldo investasi 52.534.721.428,57 = **55.179.067.484,40**.
- **Jumlah liabilitas** = liabilitas modal kerja 1.042.373.872,41 + kredit investasi 4.600.000.000 + rekening koran 286.472.170,30 + liabilitas sewa 312.771.679,37 = **6.241.617.722,08**.
- **Ekuitas** = modal 30.000.000.000 + saldo laba (17.883.374.763,23 + 755.159.999,08 − 0 = 18.638.534.762,31) + akumulasi OCI 298.915.000,00 = **48.937.449.762,31**. Aset − liabilitas − ekuitas = 0,00.

## 5. Hitungan tangan Maret 2027 (2027-03, 31 hari, indeks inflasi 1,01507412, indeks upah 1,05)

### 5.1 Jasa manajemen dan pendukung (K-12, K-16, K-18)
- jasa manajemen ke entitas anak: 21.000.000.000 × 2,5% = 525.000.000,00; jasa pendukung ke pihak berelasi lain: 3.200.000.000 × 5% = 160.000.000,00. **Pendapatan bersih = 685.000.000,00**.
- Biaya jasa pendukung = 25.000.000 × 1,01507412 = 25.376.853,00.

### 5.2 Lembar, akuisisi, pelepasan (K-20..K-22)
| Investee | Lembar awal | Lembar dibeli = anggaran ÷ harga | Harga akuisisi | Biaya transaksi = anggaran × % | Dikapitalisasi (kas akuisisi) | Beban transaksi NW_LR | Lembar dilepas | Porsi dilepas = dilepas ÷ awal | Lembar akhir | Persentase = akhir ÷ beredar |
|---|---|---|---|---|---|---|---|---|---|---|
| entitas anak operasi | 10.000.000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10.000.000 | 10.000.000 ÷ 10.000.000 = 1 |
| entitas anak jasa | 4.000.000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 4.000.000 | 4.000.000 ÷ 5.000.000 = 0,8 |
| asosiasi | 3.200.000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3.200.000 | 3.200.000 ÷ 8.000.000 = 0,4 |
| ventura bersama | 1.500.000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.500.000 | 1.500.000 ÷ 4.000.000 = 0,375 |
| saham tercatat nilai wajar laba rugi | 800.000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 800.000 | 800.000 ÷ 500.000.000 = 0,0016 |
| saham tercatat nilai wajar OCI | 2.100.000 | 0 | 0 | 0 | 0 | 0 | 600.000 | 600.000 ÷ 2.100.000 = 0,285714 | 1.500.000 | 1.500.000 ÷ 800.000.000 = 0,001875 |
| obligasi tercatat nilai wajar | 1.000.000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1.000.000 | 1.000.000 ÷ 50.000.000 = 0,02 |

### 5.3 Dividen, piutang dividen, bagian laba (K-24..K-27)
| Investee | Dividen per lembar = laba × rasio ÷ beredar | Dividen = per lembar × lembar awal | Pendapatan / pengurang nilai | Piutang akhir = min(awal + dividen; dividen × hari ÷ hari kalender) | Kas dividen = awal + dividen − akhir | Bagian laba = laba × persentase |
|---|---|---|---|---|---|---|
| entitas anak operasi | 0 | 0 | - | min(128.571.428,57 + 0,00; 0,00 × 10 ÷ 31 = 0,00) = 0,00 | 128.571.428,57 + 0,00 − 0,00 = 128.571.428,57 | - |
| entitas anak jasa | 450.000.000 × 60% ÷ 5.000.000 = 54 | 54 × 4.000.000 = 216.000.000,00 | pendapatan | min(0,00 + 216.000.000,00; 216.000.000,00 × 45 ÷ 31 = 313.548.387,10) = 216.000.000,00 | 0,00 + 216.000.000,00 − 216.000.000,00 = 0,00 | - |
| asosiasi | 0 | 0 | - | min(0,00 + 0,00; 0,00 × 15 ÷ 31 = 0,00) = 0,00 | 0,00 + 0,00 − 0,00 = 0,00 | -300.000.000 × 0,4 = -120.000.000,00 |
| ventura bersama | 260.000.000 × 50% ÷ 4.000.000 = 32,5 | 32,5 × 1.500.000 = 48.750.000,00 | pengurang nilai | min(0,00 + 48.750.000,00; 48.750.000,00 × 20 ÷ 31 = 31.451.612,90) = 31.451.612,90 | 0,00 + 48.750.000,00 − 31.451.612,90 = 17.298.387,10 | 260.000.000 × 0,375 = 97.500.000,00 |
| saham tercatat nilai wajar laba rugi | 50.000.000.000 × 40% ÷ 500.000.000 = 40 | 40 × 800.000 = 32.000.000,00 | pendapatan | min(0,00 + 32.000.000,00; 32.000.000,00 × 12 ÷ 31 = 12.387.096,77) = 12.387.096,77 | 0,00 + 32.000.000,00 − 12.387.096,77 = 19.612.903,23 | - |
| saham tercatat nilai wajar OCI | 0 | 0 | - | min(11.250.000,00 + 0,00; 0,00 × 7 ÷ 31 = 0,00) = 0,00 | 11.250.000,00 + 0,00 − 0,00 = 11.250.000,00 | - |
| obligasi tercatat nilai wajar | 0 | 0 | - | min(0,00 + 0,00; 0,00 × 0 ÷ 31 = 0,00) = 0,00 | 0,00 + 0,00 − 0,00 = 0,00 | - |

### 5.4 Nilai tercatat penyertaan dan penurunan nilai (K-22, K-30, K-31)
| Investee | Nilai awal | + kapitalisasi | − nilai dilepas = awal × porsi | + bagian laba | − dividen EKUITAS | = sebelum penurunan | Terpulihkan | Penurunan = max(0; sebelum − terpulihkan) | Nilai akhir | Hasil pelepasan | Laba (rugi) pelepasan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| entitas anak operasi | 15.510.000.000,00 | 0 | 0,00 | 0,00 | 0,00 | 15.510.000.000,00 | kosong | 0,00 | 15.510.000.000,00 | 0 | 0 |
| entitas anak jasa | 4.800.000.000,00 | 0 | 0,00 | 0,00 | 0,00 | 4.800.000.000,00 | kosong | 0,00 | 4.800.000.000,00 | 0 | 0 |
| asosiasi | 8.632.400.000,00 | 0 | 0,00 | -120.000.000,00 | 0,00 | 8.512.400.000,00 | 8.300.000.000 | 212.400.000,00 | 8.300.000.000,00 | 0 | 0 |
| ventura bersama | 2.415.000.000,00 | 0 | 0,00 | 97.500.000,00 | 48.750.000,00 | 2.463.750.000,00 | kosong | 0,00 | 2.463.750.000,00 | 0 | 0 |

### 5.5 Nilai wajar, bunga obligasi (K-22, K-28, K-29)
| Investee | Nilai awal | + kapitalisasi | − nilai dilepas | Nilai akhir = lembar × harga pasar | Perubahan nilai wajar | Hasil pelepasan | Laba pelepasan ke LR | OCI = perubahan + hasil − dilepas | Bunga = nilai awal × kupon ÷ 12 |
|---|---|---|---|---|---|---|---|---|---|
| saham tercatat nilai wajar laba rugi | 4.080.000.000,00 | 0 | 0,00 | 800.000 × 5.250 = 4.200.000.000 | 4.200.000.000 − (4.080.000.000,00 + 0 − 0,00) = 120.000.000,00 | 0 | 0,00 | - | 0 |
| saham tercatat nilai wajar OCI | 6.615.000.000,00 | 0 | 1.890.000.000,00 | 1.500.000 × 3.050 = 4.575.000.000 | 4.575.000.000 − (6.615.000.000,00 + 0 − 1.890.000.000,00) = -150.000.000,00 | 600.000 × 3.250 = 1.950.000.000 | 0,00 | -90.000.000,00 | 0 |
| obligasi tercatat nilai wajar | 1.005.000.000,00 | 0 | 0,00 | 1.000.000 × 1.012 = 1.012.000.000 | 1.012.000.000 − (1.005.000.000,00 + 0 − 0,00) = 7.000.000,00 | 0 | 0,00 | 7.000.000,00 | 1.005.000.000,00 × 8% ÷ 12 = 6.700.000,00 |

### 5.6 Pinjaman ke entitas anak dan titipan (K-32, K-33)
| Pinjaman | Pokok awal | Pencairan | Pelunasan | Pokok akhir | Bunga = pokok awal × suku ÷ 12 | Cadangan akhir = pokok akhir × tingkat | Beban kerugian kredit = akhir − awal |
|---|---|---|---|---|---|---|---|
| pinjaman modal kerja ke entitas anak | 4.000.000.000 | 0 | 0 | 4.000.000.000 | 4.000.000.000 × 9% ÷ 12 = 30.000.000,00 | 4.000.000.000 × 2% = 80.000.000,00 | 80.000.000,00 − 80.000.000,00 = 0,00 |
| pinjaman investasi ke entitas anak | 5.500.000.000 | 0 | 500.000.000 | 5.000.000.000 | 5.500.000.000 × 10% ÷ 12 = 45.833.333,33 | 5.000.000.000 × 1,5% = 75.000.000,00 | 75.000.000,00 − 82.500.000,00 = -7.500.000,00 |

Titipan kas = 350.000.000 + 0 − 100.000.000 = 250.000.000.

### 5.7 Rekap engine (K-34..K-38)
- Pendapatan dividen 248.000.000,00 + bagian laba -22.500.000,00 + nilai wajar NW_LR 120.000.000,00 + laba pelepasan 0,00 + bunga pinjaman anak 75.833.333,33 + bunga obligasi 6.700.000,00 − penurunan nilai 212.400.000,00 − kerugian kredit -7.500.000,00 − biaya transaksi NW_LR 0,00 − jasa pendukung 25.376.853,00 = **pendapatan investasi neto 197.756.480,33**.
- Porsi usaha pokok 75%: di atas laba usaha 148.317.360,25; di bawah beban keuangan 49.439.120,08.
- Kas diterima dari investasi = kas dividen 176.732.718,89 + bunga anak 75.833.333,33 + bunga obligasi 6.700.000,00 − biaya transaksi NW_LR 0,00 − pendukung 25.376.853,00 = 233.889.199,23; bagian nonkas = -36.132.718,89.
- Arus kas investasi engine = hasil pelepasan 1.950.000.000 − kas akuisisi dikapitalisasi 0 − pencairan pinjaman anak 0 + pelunasan 500.000.000 = 2.450.000.000.
- PPh final = bunga obligasi 6.700.000,00 × 10% + hasil melalui bursa 1.950.000.000 × 0,1% = 2.620.000,00; disetor tunai bulan ini; saldo PPh final tetap -3.000.000.
- Koreksi fiskal investasi = penurunan nilai 212.400.000,00 + kerugian kredit -7.500.000,00 − dividen 248.000.000,00 − bagian laba -22.500.000,00 − nilai wajar NW_LR 120.000.000,00 − bunga obligasi 6.700.000,00 − laba pelepasan × porsi bursa 0,00 = -147.300.000,00.
- OCI investasi = -83.000.000,00. Saldo investasi = penyertaan 31.073.750.000,00 + nilai wajar 9.787.000.000,00 + pokok 9.000.000.000 − cadangan 155.000.000,00 + piutang dividen 259.838.709,68 = **49.965.588.709,68**.

### 5.8 SDM per kelompok (K-50..K-58)
| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = gaji × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 25.200.000 | 6 × 25.200.000 × 1,05 = 158.760.000 | 12.600.000,00 | 25.200.000,00 | 2.880.000 + 5.594.400 + 362.880 + 453.600 + 1.200.000 = 10.490.880 | 207.050.880,00 | 158.760.000,00 × 5 ÷ 31 = 25.606.451,61 | 10.490.880 × 10 ÷ 31 = 3.384.154,84 |
| TIDAK_LANGSUNG | 12.075.000 | 2 × 12.075.000 × 1,03 = 24.874.500 | 2.012.500,00 | 2.012.500,00 | 960.000 + 893.550 + 57.960 + 72.450 + 400.000 = 2.383.960 | 31.283.460,00 | 24.874.500,00 × 5 ÷ 31 = 4.012.016,13 | 2.383.960 × 10 ÷ 31 = 769.019,35 |
| STAF_PABRIK | 14.700.000 | 3 × 14.700.000 × 1 = 44.100.000 | 3.675.000,00 | 3.675.000,00 | 1.440.000 + 1.631.700 + 105.840 + 132.300 + 600.000 = 3.909.840 | 55.359.840,00 | 44.100.000,00 × 5 ÷ 31 = 7.112.903,23 | 3.909.840 × 10 ÷ 31 = 1.261.238,71 |
| JUAL | 12.600.000 | 2 × 12.600.000 × 1 = 25.200.000 | 2.100.000,00 | 2.100.000,00 | 960.000 + 932.400 + 60.480 + 75.600 + 400.000 = 2.428.480 | 31.828.480,00 | 25.200.000,00 × 5 ÷ 31 = 4.064.516,13 | 2.428.480 × 10 ÷ 31 = 783.380,65 |
| UMUM | 18.900.000 | 5 × 18.900.000 × 1 = 94.500.000 | 7.875.000,00 | 7.875.000,00 | 2.400.000 + 3.496.500 + 226.800 + 283.500 + 1.000.000 = 7.406.800 | 117.656.800,00 | 94.500.000,00 × 5 ÷ 31 = 15.241.935,48 | 7.406.800 × 10 ÷ 31 = 2.389.290,32 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 133.200.000,00 | 12.600.000,00 | 145.800.000,00 | 0,00 | 0,00 | 25.200.000,00 | 0,00 | 25.200.000,00 |
| TIDAK_LANGSUNG | 21.275.000,00 | 2.012.500,00 | 23.287.500,00 | 0,00 | 0,00 | 2.012.500,00 | 0,00 | 2.012.500,00 |
| STAF_PABRIK | 38.850.000,00 | 3.675.000,00 | 42.525.000,00 | 0,00 | 0,00 | 3.675.000,00 | 0,00 | 3.675.000,00 |
| JUAL | 22.200.000,00 | 2.100.000,00 | 24.300.000,00 | 0,00 | 0,00 | 2.100.000,00 | 0,00 | 2.100.000,00 |
| UMUM | 83.250.000,00 | 7.875.000,00 | 91.125.000,00 | 0,00 | 0,00 | 7.875.000,00 | 0,00 | 7.875.000,00 |

### 5.9 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan = (harga − nilai sisa) ÷ umur | Dilepas (harga / akumulasi) | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| peralatan unit investasi | 600.000.000 | 260.000.000,00 | 0 | 0 | (600.000.000 − 0) ÷ 60 = 10.000.000,00 | - | 0 | 600.000.000 | 270.000.000,00 | 0 |
| kendaraan pemasaran | 330.000.000 | 220.000.000,00 | 0 | 0 | 0 | 330.000.000 / 220.000.000,00 | 100.000.000 − (330.000.000 − 220.000.000,00) = -10.000.000,00 | 0 | 0,00 | 0 |
| kendaraan direksi | 880.000.000 | 316.666.666,67 | 0 | 0 | (880.000.000 − 80.000.000) ÷ 96 = 8.333.333,33 | - | 0 | 880.000.000 | 325.000.000,00 | 0 |
| perangkat TI kantor | 120.000.000 | 2.500.000,00 | 0 | 0 | (120.000.000 − 0) ÷ 48 = 2.500.000,00 | - | 0 | 120.000.000 | 5.000.000,00 | 0 |

Sewa: bunga = 312.771.679,37 × 0,008333333 = 2.606.430,66; liabilitas akhir = 312.771.679,37 + 2.606.430,66 − 15.000.000 = 300.378.110,03; penyusutan hak guna 13.657.153,31; aset hak guna akhir 300.457.372,75; porsi pokok = 15.000.000 − 2.606.430,66 = 12.393.569,34.

Biaya dibayar di muka: amortisasi saldo pembuka = min(9.000.000 ÷ 3; sisa 3.000.000) = 3.000.000; amortisasi pembayaran baru = 1.500.000; saldo akhir = 18.000.000 + 0 − 4.500.000 = 13.500.000.

### 5.10 Laba rugi (K-37, K-40..K-45, K-100, K-83..K-87)
- **Beban pokok penjualan** (K-37) = 1 × (SDM LANGSUNG + TIDAK_LANGSUNG + STAF_PABRIK 293.694.180,00 + penyusutan register PABRIK 10.000.000,00 + penyusutan hak guna PABRIK 13.657.153,31) = **317.351.333,31**.
- Pengiriman 0 (K-40); komisi = 160.000.000,00 × 2% = 3.200.000,00; promosi = 5.000.000 × 1,01507412 = 5.075.370,60; listing 1.500.000. Cadangan kerugian piutang akhir 7.840.290,32 − awal 8.089.303,57 = beban -249.013,25.
- **Beban penjualan** = 3.200.000,00 + 5.075.370,60 + 1.500.000 + SDM JUAL 31.828.480,00 + penyusutan JUAL 0,00 + kerugian piutang -249.013,25 = **41.354.837,35**.
- Beban umum tunai = jumlah dasar 58.500.000 × 1,01507412 = 59.381.836,02. **Beban umum** = 59.381.836,02 + SDM UMUM 117.656.800,00 + penyusutan UMUM 10.833.333,33 + imbalan kerja 6.000.000 + amortisasi dibayar di muka 4.500.000 + biaya bersama 6.000.000 = **204.371.969,35**.
- **Lain-lain** = laba pelepasan register -10.000.000,00 + lain-lain 0 − provisi 2.000.000 = **-12.000.000,00** (pendapatan investasi neto tidak di pos ini).
- **Laba usaha** = 685.000.000,00 − 317.351.333,31 − 41.354.837,35 − 204.371.969,35 + -12.000.000,00 + investasi bagian usaha 148.317.360,25 = **258.239.220,24**.
- Penyusutan total (K-101) = register 20.833.333,33 + hak guna 13.657.153,31 = 34.490.486,64; EBITDA = 292.729.706,88.
- Beban keuangan = bunga kredit investasi 4.600.000.000 × 9,5% ÷ 12 = 36.416.666,67 + bunga rekening koran 286.472.170,30 × 11% ÷ 12 = 2.625.994,89 + bunga sewa 2.606.430,66 − pendapatan bunga 2.000.000 = **39.649.092,22**.
- **Laba sebelum pajak** = 258.239.220,24 − 39.649.092,22 + investasi di bawah beban keuangan 49.439.120,08 = **268.029.248,10**.
- PPh (K-83): penghasilan kena pajak kumulatif = laba sebelum pajak kumulatif 2.187.197.747,22 + koreksi input kumulatif 24.000.000 + koreksi investasi kumulatif -1.755.300.000,00 − rugi fiskal awal 30.000.000 = 425.897.747,22; PPh tahun berjalan = max(0; itu) × 22% = 93.697.504,39; beban pajak kini = 93.697.504,39 − 65.377.069,81 = **28.320.434,58**.
- Pajak tangguhan (K-85): beban = 2.000.000 − -1.000.000 = 3.000.000. PPh final 2.620.000,00.
- **Laba bersih** = 268.029.248,10 − 28.320.434,58 − 3.000.000 − 2.620.000,00 = **234.088.813,52**. Penghasilan komprehensif lain = pengukuran kembali -8.000.000 + nilai wajar investasi -83.000.000,00 = -91.000.000,00; laba komprehensif 143.088.813,52.

### 5.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran = (525.000.000,00 × 100% + 160.000.000,00 × 60%) × 11% = 68.310.000,00.
- Dasar pembelian non-bahan = beban umum tunai 59.381.836,02 + pengiriman 0 + promosi 5.075.370,60 + listing 1.500.000 = 65.957.206,62. PPN masukan = (65.957.206,62 + capex 0) × 11% × 90% = 6.529.763,46.
- Setoran = kurang bayar bulan lalu 55.596.984,12. **Saldo PPN** = 55.596.984,12 + 68.310.000,00 − 6.529.763,46 − 55.596.984,12 = **61.780.236,54**.
- **Utang PPh** = 40.377.069,81 + 28.320.434,58 − PPh 25 20.000.000 − PPh 29 10.000.000 = **38.697.504,39**.

### 5.12 Modal kerja (K-90..K-96)
- Piutang: jasa manajemen ke entitas anak 525.000.000,00 × (1 + 100% × 11%) × 30 ÷ 31 = 563.951.612,90; jasa pendukung ke pihak berelasi lain 160.000.000,00 × (1 + 60% × 11%) × 20 ÷ 31 = 110.038.709,68; jumlah 673.990.322,58; cadangan 7.840.290,32.
- Utang usaha bahan = 0 (awal 0). Utang lain-lain = 65.957.206,62 × 1,099 × 20 ÷ 31 = 46.765.787,15. Akrual = 59.381.836,02 × 5 ÷ 31 = 9.577.715,49.
- Liabilitas imbalan kerja = 142.000.000 + 6.000.000 − 0 + 8.000.000 = 156.000.000. Provisi = 10.000.000 + 2.000.000 − 0 = 12.000.000.
- **Aset modal kerja** = piutang 673.990.322,58 − cadangan 7.840.290,32 + uang muka pemasok 3.000.000 + dibayar di muka 13.500.000 + PPh final dibayar di muka 3.000.000 = **685.650.032,26**.
- **Liabilitas modal kerja** = utang usaha 0 + utang lain 46.765.787,15 + uang muka pelanggan 8.000.000 + akrual 9.577.715,49 + THR 0,00 + gaji 56.037.822,58 + BPJS 8.587.083,87 + bonus 40.862.500,00 + imbalan kerja 156.000.000 + utang PPh 38.697.504,39 + saldo PPN 61.780.236,54 + provisi 12.000.000 + titipan 250.000.000 = **688.308.650,02**.

### 5.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 234.088.813,52 + penyusutan 34.490.486,64 + pajak tangguhan 3.000.000 − laba pelepasan register -10.000.000,00 − nonkas investasi -36.132.718,89 − kenaikan aset modal kerja (685.650.032,26 − 697.398.196,43) + kenaikan liabilitas modal kerja (688.308.650,02 − 1.042.373.872,41) − pengukuran kembali 8.000.000 = **-32.605.039,17**.
- **Investasi** = hasil pelepasan register 100.000.000 − capex 0 + arus investasi engine 2.450.000.000 = **2.550.000.000**.
- **Pendanaan sebelum rekening koran** = pencairan 0 − angsuran 100.000.000 − pokok sewa 12.393.569,34 + setoran modal 0 − dividen 300.000.000 = **-412.393.569,34**.
- Kas sebelum rekening koran = 500.000.000,00 + -32.605.039,17 + 2.550.000.000 + -412.393.569,34 = 2.605.001.391,49; di atas kas minimum 500.000.000: kelebihan 2.105.001.391,49, saldo rekening koran 286.472.170,30; dilunasi 286.472.170,30. Saldo rekening koran akhir 0,00.
- **Pendanaan** = -698.865.739,64; arus kas bersih = 1.818.529.221,19; **kas akhir = 2.318.529.221,19**. Uji kas metode langsung: penerimaan 3.566.073.229,65 − pengeluaran 1.747.544.008,46 memberi kas akhir 2.318.529.221,19 (selisih 0,00).

### 5.14 Neraca (K-102)
- **Jumlah aset** = kas 2.318.529.221,19 + aset modal kerja 685.650.032,26 + aset tetap register (1.600.000.000 − 600.000.000,00) + AdP 0 + hak guna 300.457.372,75 + pajak tangguhan -1.000.000 + saldo investasi 49.965.588.709,68 = **54.269.225.335,88**.
- **Jumlah liabilitas** = liabilitas modal kerja 688.308.650,02 + kredit investasi 4.500.000.000 + rekening koran 0,00 + liabilitas sewa 300.378.110,03 = **5.488.686.760,05**.
- **Ekuitas** = modal 30.000.000.000 + saldo laba (18.638.534.762,31 + 234.088.813,52 − 300.000.000 = 18.572.623.575,83) + akumulasi OCI 207.915.000,00 = **48.780.538.575,83**. Aset − liabilitas − ekuitas = 0,00.

## 6. Ringkasan pos laporan (sama dengan `kunci.csv`, dibulatkan)

| Pos | Label | Januari | Februari | Maret |
|---|---|---|---|---|
| L1.13.PPH_YTD | PPh badan tahun berjalan | 19.100.916 | 65.377.070 | 93.697.504 |
| L1.13.PPH | Beban PPh badan bulan ini | 19.100.916 | 46.276.154 | 28.320.435 |
| L1.13.PAJAK_TANGGUHAN | Beban (manfaat) pajak tangguhan | 1.000.000 | 2.000.000 | 3.000.000 |
| L1.13.UTANG_PPH | Utang (lebih bayar) PPh badan | 14.100.916 | 40.377.070 | 38.697.504 |
| L1.13.PPH_FINAL | Beban PPh final | 2.263.333 | 676.667 | 2.620.000 |
| L1.13.SALDO_PPH_FINAL | Utang (dibayar di muka) PPh final | -3.000.000 | -3.000.000 | -3.000.000 |
| L1.13.PPN_KELUARAN | PPN keluaran | 64.900.000 | 62.095.000 | 68.310.000 |
| L1.13.DASAR_BELI_LAIN | Pembelian non-bahan kena PPN | 65.254.000 | 65.636.524 | 65.957.207 |
| L1.13.PPN_MASUKAN | PPN masukan | 18.340.146 | 6.498.016 | 6.529.763 |
| L1.13.SETOR_PPN | Setoran PPN | 25.000.000 | 46.559.854 | 55.596.984 |
| L1.13.SALDO_PPN | Saldo PPN kurang (lebih) bayar | 46.559.854 | 55.596.984 | 61.780.237 |
| L1.13.OCI_UKUR_ULANG | OCI pengukuran kembali imbalan kerja | 0 | 0 | -8.000.000 |
| L1.13.OCI_LINDUNG | OCI lindung nilai arus kas | 0 | 0 | 0 |
| L1.13.OCI | Penghasilan komprehensif lain | -95.000.000 | 393.915.000 | -91.000.000 |
| L1.13.AKUM_OCI | Akumulasi penghasilan komprehensif lain | -95.000.000 | 298.915.000 | 207.915.000 |
| L1.13.MODAL | Modal disetor | 30.000.000.000 | 30.000.000.000 | 30.000.000.000 |
| L1.13.SALDO_LABA | Saldo laba | 17.883.374.763 | 18.638.534.762 | 18.572.623.576 |
| L1.15.PENDAPATAN | Pendapatan bersih | 650.000.000 | 632.500.000 | 685.000.000 |
| L1.15.HPP | Beban pokok penjualan | 303.694.180 | 317.351.333 | 317.351.333 |
| L1.15.LABA_KOTOR | Laba kotor | 346.305.820 | 315.148.667 | 367.648.667 |
| L1.15.BEBAN_JUAL | Beban penjualan | 47.682.674 | 47.433.710 | 41.354.837 |
| L1.15.BEBAN_UMUM | Beban umum dan administrasi | 201.224.133 | 204.076.537 | 204.371.969 |
| L1.15.LAIN | Pendapatan (beban) lain-lain | -2.000.000 | -500.000 | -12.000.000 |
| L1.15.EBIT | Laba usaha | 1.147.472.346 | 525.048.059 | 258.239.220 |
| L1.15.PENY_TOTAL | Penyusutan | 23.333.333 | 39.490.487 | 34.490.487 |
| L1.15.EBITDA | Laba usaha sebelum penyusutan (EBITDA) | 1.170.805.680 | 564.538.546 | 292.729.707 |
| L1.15.KEUANGAN | Beban keuangan bersih | 32.416.667 | 28.875.000 | 39.649.092 |
| L1.15.LSP | Laba sebelum pajak | 1.115.055.680 | 804.112.819 | 268.029.248 |
| L1.15.LABA_BERSIH | Laba bersih | 1.092.691.430 | 755.159.999 | 234.088.814 |
| L1.15.LABA_KOMPREHENSIF | Laba komprehensif | 997.691.430 | 1.149.074.999 | 143.088.814 |
| L1.15.KAS | Kas dan setara kas | 2.044.471.341 | 500.000.000 | 2.318.529.221 |
| L1.15.MK_ASET | Aset modal kerja | 663.323.871 | 697.398.196 | 685.650.032 |
| L1.15.MK_LIAB | Liabilitas modal kerja | 1.709.567.760 | 1.042.373.872 | 688.308.650 |
| L1.15.TOTAL_ASET | Jumlah aset | 53.397.942.524 | 55.179.067.484 | 54.269.225.336 |
| L1.15.TOTAL_LIAB | Jumlah liabilitas | 5.609.567.760 | 6.241.617.722 | 5.488.686.760 |
| L1.15.EKUITAS | Ekuitas | 47.788.374.763 | 48.937.449.762 | 48.780.538.576 |
| L1.15.AK_OPERASI | Arus kas operasi | 696.871.341 | -94.858.511 | -32.605.039 |
| L1.15.AK_INVESTASI | Arus kas investasi | 847.600.000 | -2.421.085.000 | 2.550.000.000 |
| L1.15.AK_PENDANAAN_DASAR | Arus kas pendanaan sebelum rekening koran | -100.000.000 | 685.000.000 | -412.393.569 |
| L1.15.AK_PENDANAAN | Arus kas pendanaan | -400.000.000 | 971.472.170 | -698.865.740 |
| L1.15.ARUS_KAS_BERSIH | Arus kas bersih | 1.144.471.341 | -1.544.471.341 | 1.818.529.221 |

## 7. Pemeriksaan identitas (semua harus nol)

| Identitas | Januari | Februari | Maret |
|---|---|---|---|
| aset - liabilitas - ekuitas | 0 | 0 | 0 |
| kas tidak langsung - kas langsung | 0 | 0 | 0 |
| kas awal + arus kas bersih - kas akhir | 0 | 0 | 0 |
| kontrol K-38: perubahan saldo investasi - (nonkas - arus investasi engine + OCI investasi) | 0 | 0 | 0 |
| mutasi lembar entitas anak operasi | 0 | 0 | 0 |
| mutasi penyertaan entitas anak operasi | 0 | 0 | 0 |
| mutasi nilai wajar entitas anak operasi | 0 | 0 | 0 |
| mutasi piutang dividen entitas anak operasi | 0 | 0 | 0 |
| partisi dividen entitas anak operasi | 0 | 0 | 0 |
| mutasi lembar entitas anak jasa | 0 | 0 | 0 |
| mutasi penyertaan entitas anak jasa | 0 | 0 | 0 |
| mutasi nilai wajar entitas anak jasa | 0 | 0 | 0 |
| mutasi piutang dividen entitas anak jasa | 0 | 0 | 0 |
| partisi dividen entitas anak jasa | 0 | 0 | 0 |
| mutasi lembar asosiasi | 0 | 0 | 0 |
| mutasi penyertaan asosiasi | 0 | 0 | 0 |
| mutasi nilai wajar asosiasi | 0 | 0 | 0 |
| mutasi piutang dividen asosiasi | 0 | 0 | 0 |
| partisi dividen asosiasi | 0 | 0 | 0 |
| mutasi lembar ventura bersama | 0 | 0 | 0 |
| mutasi penyertaan ventura bersama | 0 | 0 | 0 |
| mutasi nilai wajar ventura bersama | 0 | 0 | 0 |
| mutasi piutang dividen ventura bersama | 0 | 0 | 0 |
| partisi dividen ventura bersama | 0 | 0 | 0 |
| mutasi lembar saham tercatat nilai wajar laba rugi | 0 | 0 | 0 |
| mutasi penyertaan saham tercatat nilai wajar laba rugi | 0 | 0 | 0 |
| mutasi nilai wajar saham tercatat nilai wajar laba rugi | 0 | 0 | 0 |
| mutasi piutang dividen saham tercatat nilai wajar laba rugi | 0 | 0 | 0 |
| partisi dividen saham tercatat nilai wajar laba rugi | 0 | 0 | 0 |
| mutasi lembar saham tercatat nilai wajar OCI | 0 | 0 | 0 |
| mutasi penyertaan saham tercatat nilai wajar OCI | 0 | 0 | 0 |
| mutasi nilai wajar saham tercatat nilai wajar OCI | 0 | 0 | 0 |
| mutasi piutang dividen saham tercatat nilai wajar OCI | 0 | 0 | 0 |
| partisi dividen saham tercatat nilai wajar OCI | 0 | 0 | 0 |
| mutasi lembar obligasi tercatat nilai wajar | 0 | 0 | 0 |
| mutasi penyertaan obligasi tercatat nilai wajar | 0 | 0 | 0 |
| mutasi nilai wajar obligasi tercatat nilai wajar | 0 | 0 | 0 |
| mutasi piutang dividen obligasi tercatat nilai wajar | 0 | 0 | 0 |
| partisi dividen obligasi tercatat nilai wajar | 0 | 0 | 0 |
| mutasi pokok pinjaman modal kerja ke entitas anak | 0 | 0 | 0 |
| mutasi cadangan pinjaman modal kerja ke entitas anak | 0 | 0 | 0 |
| mutasi pokok pinjaman investasi ke entitas anak | 0 | 0 | 0 |
| mutasi cadangan pinjaman investasi ke entitas anak | 0 | 0 | 0 |
| mutasi titipan | 0 | 0 | 0 |
| saldo PPh final tetap | 0 | 0 | 0 |

135 butir, semua nol dalam pecahan penuh. Selain itu, di `tulis.py`: `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`; jumlah semua baris `AKUN:` + saldo laba pembuka − dividen kumulatif = nol tiap bulan; `AKUN:UTANG_PPN` + `AKUN:PPN_MASUK` = −saldo PPN; `AKUN:UTANG_PPH` + `AKUN:PPH25` = −utang PPh. Engine ini tidak punya pool, jadi uji "pool habis teralokasi" tidak berlaku.

## 8. Bukti syarat skenario (bagian P)

| Syarat | Bukti |
|---|---|
| 1 | Tiga bulan BP; 7 investee, 2 pinjaman, 2 kanal; hari libur 6 / 5 / 7. |
| 2 | Semua investee berlembar dan bernilai pembuka > 0. Per lembar pembuka lawan harga beli/jual: entitas anak operasi 1.500 lawan beli 2.000; asosiasi 2.500 lawan beli 3.000; ventura bersama 1.500 (awal Februari 1.550) lawan jual 1.800; NW-LR 5.000 lawan beli 5.200 dan jual 5.300; NW-OCI 3.000 lawan beli 3.100 (awal Maret 3.150 lawan jual 3.250). Piutang dividen pembuka 300 juta di entitas anak operasi, nol di yang lain. |
| 3 | Dasar jasa berubah tiap bulan di kedua kanal; persen 2,5% dan 5%; porsi kena PPN 100% dan 60%; hari piutang 30 dan 20. |
| 4 | Jasa pendukung 25.100.000,00 / 25.250.600,00 / 25.376.853,00; inflasi tiga bulan tidak nol; kenaikan upah 5% Januari. |
| 5 | Akuisisi: asosiasi (EKUITAS) dan NW-LR Januari; entitas anak operasi (BIAYA) dan NW-OCI Februari; semuanya dengan anggaran, harga beli, dan persen biaya transaksi. Biaya transaksi NW-LR 1.560.000 (Januari) dan NW-OCI 1.085.000 (Februari) berbeda. Harga beli kosong di bulan lain. |
| 6 | Pelepasan sebagian: NW-LR Januari porsi 0,3 melalui bursa (bulan yang sama dengan akuisisinya); ventura bersama (EKUITAS) Februari porsi 0,25 di luar bursa, laba 125.000.000; NW-OCI Maret porsi 0,285714 melalui bursa. |
| 7 | Dividen: entitas anak operasi Februari (bulan akuisisi), entitas anak jasa Januari dan Maret, asosiasi Januari (bulan akuisisi), ventura bersama Maret, NW-LR Maret, NW-OCI saham Februari (bulan akuisisi). Rasio di antara 0 dan 1. Obligasi tanpa laba dan rasio. Laba negatif hanya asosiasi Maret, saat rasionya kosong. |
| 8 | Hari ke kas 10, 15, 20, 12, 7 (< hari kalender) dan 45 (> hari kalender) di entitas anak jasa: Januari piutang bulan lalu nol, butir (a) mengikat, kas dividen nol, piutang 192.000.000; Maret juga. Entitas anak operasi Januari berpiutang 300 juta tanpa dividen: seluruhnya diterima. |
| 9 | Laba investee kedua EKUITAS tidak nol tiap bulan; asosiasi Maret rugi (bagian rugi -120.000.000). Lembar beredar berbeda di ketujuh investee. |
| 10 | Harga pasar NW-LR 5.400 / 5.100 / 5.250, NW-OCI 2.950 / 3.150 / 3.050, obligasi 1.015 / 1.005 / 1.012 (naik dan turun). Kupon obligasi 8%; saham kosong. Harga pasar kosong untuk BIAYA dan EKUITAS. |
| 11 | Asosiasi Maret: sebelum penurunan 8.512.400.000 (berbeda dari akhir Februari 8.632.400.000 karena bagian rugi), terpulihkan 8.300.000.000, penurunan 212.400.000. Entitas anak operasi Februari: terpulihkan 20.000.000.000 di atas sebelum penurunan 15.510.000.000, penurunan nol. Lain kosong. |
| 12 | Pokok awal 3 miliar dan 6 miliar; pencairan pinjaman modal kerja Februari 1 miliar; pelunasan pinjaman investasi Januari dan Maret 500 juta; acuan 6%, margin 3% dan 4%; tingkat kerugian 2% dan 1,5%; cadangan awal pinjaman modal kerja 50 juta ≠ 3 miliar × 2% = 60 juta. |
| 13 | Titipan: saldo awal 400 juta, diterima Januari 250 juta, dikembalikan Februari 300 juta dan Maret 100 juta. |
| 14 | Tarif final bunga 10%, saham 0,1%. Saldo PPh final pembuka -3.000.000 (dibayar di muka) **tetap** -3.000.000 / -3.000.000 / -3.000.000. |
| 15 | Tarif PPh 22%; penghasilan kena pajak tahun berjalan 86.822.346,45 / 297.168.499,12 / 425.897.747,22 (positif tiap bulan). |
| 16 | Porsi usaha pokok 100% (Januari), 60% (Februari), 75% (Maret). |
| 17 | Orang di lima kelompok 6 / 2 / 3 / 2 / 5. Aset register dan sewa bertujuan PABRIK, dua aset UMUM, satu JUAL. Porsi biaya bersama 1. Upah harian, ongkos kirim per unit, porsi internal kosong. |
| 18 | Input L1.17 kosong. Neraca pembuka seimbang (bagian 2). |
| 19 | Lembar dilepas, pelunasan, dan pengembalian titipan tidak melebihi saldo (diuji `assert`). |
| 20 | Saldo PPN 46.559.854 / 55.596.984 / 61.780.237 dan utang PPh 14.100.916 / 40.377.070 / 38.697.504: tidak ada yang lebih bayar di skenario ini. |

