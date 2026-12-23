# KUNCI OPS-40: skenario rekaan gudang berpendingin (REKAAN)

Disusun buta dari `KONTRAK.md`, `KEBIJAKAN.md` OPS-40, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, serta pola format dan pola hitung lapis umum dari contoh PRD-01 dan PRD-03. Tidak ada rumus registry, skrip mesin, atau keluaran mesin yang dibaca. Semua angka adalah data rekaan; bisnisnya tidak nyata.

Angka rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), dan hanya `kunci.csv` yang dibulatkan ke rupiah. Hitungan pendamping: `/home/claude/skenario_ops40/hitung.py`. Tafsiran atas kalimat kebijakan yang ambigu ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Sebuah gudang berpendingin rekaan menjual kapasitas simpan per **palet-hari**. Ada tiga tipe posisi: **posisi palet dingin** (1.200 posisi; pekerja harian dibayar per jam), **posisi palet beku** (800 posisi; pekerja borongan per palet-hari) dan **area dedicated** (400 posisi; pekerja bulanan). Tiga pelanggan: **pelanggan kontrak** (tarif kontrak dengan diskon, minimum charge di posisi beku, bayar 30 hari), **pelanggan spot** (tarif lebih tinggi, bayar 14 hari, komisi 2%, 90% penjualan kena PPN) dan **pelanggan dedicated** (menyewa tetap 300 posisi area dedicated dengan sewa area per posisi per bulan, bayar di muka). Selain simpan, gudang menjual empat layanan: handling masuk, handling keluar, blasting (pembekuan cepat per kg) dan jasa tambahan.

Horizon Januari sampai Maret 2027, semua bulan BP. Februari ramai: 40 posisi dingin tidak dapat dipakai karena mesin pendingin diperbaiki, permintaan posisi dingin melebihi kapasitas, sehingga dipenuhi pro rata dan sebagian ditolak. Januari dan Maret okupansi total di bawah okupansi normal 80%, sehingga timbul beban kapasitas menganggur. Maret: posisi beku tutup 2 hari dan area dedicated 1 hari; palet-hari pelanggan kontrak di posisi beku jatuh di bawah minimum charge. Upah naik 4% mulai Februari; inflasi 0,4%, 0,3%, 0,5%. Rak dan pendingin baru dibeli Januari dan Februari, siap pakai Februari. Forklift disewa mulai Februari (PSAK 116). Kendaraan operasional dijual Maret. THR dibayar Maret. Pelanggan dedicated membayar di muka Rp90 jt di Januari untuk 3 bulan; pelanggan kontrak Rp60 jt di Maret untuk 2 bulan. Uang jaminan: diterima dari pelanggan spot (Januari), dikembalikan ke pelanggan kontrak (Februari), dipotong dari pelanggan spot (Maret). Kas lebih di Januari melunasi rekening koran; dividen di Maret membuat rekening koran ditarik lagi. Semua input skenario (L1.17) kosong, tanpa valas, semua blok K-17 kosong.

## 2. Angka masukan dalam bahasa biasa

### Kalender (K-05) dan indeks (K-07)
| Bulan | Hari kalender | Hari libur | Hari kerja | Inflasi | Indeks inflasi | Kenaikan upah | Indeks upah |
|---|---|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 25 | 0,4% | 1,004 | 0% | 1 |
| 2027-02 | 28 | 5 | 23 | 0,3% | 1,007012 | 4% | 1,04 |
| 2027-03 | 31 | 5 | 26 | 0,5% | 1,01204706 | 0% | 1,04 |

### Tipe posisi (K-20, K-23, K-23a, K-24, K-28)
| Tipe | Posisi terpasang | Tidak dapat dipakai Jan/Feb/Mar | Hari tidak buka Jan/Feb/Mar | Luas per posisi (m²) | Lama simpan (hari) | Berat per palet (kg) | Porsi blast | Jasa tambahan per palet-hari | Jam orang per palet handling | Jam kompresor per palet-hari | Refrigeran per palet-hari (kg) | kWh per palet-hari | Basis upah |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| posisi palet dingin | 1200 | 0 / 40 / 0 | 0 / 0 / 0 | 1,5 | 10 | 600 | 0% | 0,02 | 0,5 | 0,05 | 0,002 | 1,5 | JAM |
| posisi palet beku | 800 | 0 / 0 / 0 | 0 / 0 / 2 | 1,5 | 20 | 800 | 25% | 0,01 | 0,6 | 0,08 | 0,004 | 3 | BORONG |
| area dedicated | 400 | 0 / 0 / 0 | 0 / 0 / 1 | 2 | 25 | 700 | 10% | 0,05 | 0,4 | 0,06 | 0,003 | 2 | BULANAN |

Putaran jual = 1. Batch blast 4.000 kg dalam 8 jam, jadi 500 kg per jam. Jam kerja per orang per hari 8; pekerja harian dan borongan 30 orang (pembanding saja). Okupansi normal 80%. Porsi biaya bersama 100%.

### Permintaan, tarif, minimum, potongan, klaim (K-10..K-12, K-21, K-22)
| Tipe | Pelanggan | Palet-hari diminta Jan / Feb / Mar | Tarif per palet-hari | Sewa area per posisi per bulan | Minimum charge (palet-hari) | Posisi disewa tetap | Diskon kontrak | Klaim suhu | Klaim kehilangan |
|---|---|---|---|---|---|---|---|---|---|
| posisi palet dingin | pelanggan kontrak | 18.000 / 19.000 / 16.000 | 9.000 | 0 | 0 | 0 | 5% | 0,2% | 0,1% |
| posisi palet dingin | pelanggan spot | 10.000 / 16.000 / 8.000 | 11.000 | 0 | 0 | 0 | 0% | 0% | 0,2% |
| posisi palet beku | pelanggan kontrak | 14.000 / 13.000 / 12.000 | 12.000 | 0 | 12.400 | 0 | 4% | 0,4% | 0% |
| posisi palet beku | pelanggan spot | 6.000 / 5.600 / 5.000 | 14.500 | 0 | 0 | 0 | 0% | 0,6% | 0% |
| area dedicated | pelanggan dedicated | 8.000 / 7.600 / 8.400 | 5.000 | 186.000 | 0 | 300 | 3% | 0% | 0,1% |

Kombinasi tipe × pelanggan yang tidak tercantum tidak punya permintaan, tarif, atau minimum (kosong).

### Layanan dan pelanggan (K-15, K-18, K-19, K-19a, K-40, K-41, K-80, K-90)
| Pelanggan | Tarif handling masuk | Tarif handling keluar | Tarif blasting per kg | Tarif jasa tambahan | Ongkos kirim per palet-hari | Komisi | Porsi kena PPN | Hari piutang | Cadangan kerugian | Hari belum bernota | Beban penjualan khusus Jan / Feb / Mar |
|---|---|---|---|---|---|---|---|---|---|---|---|
| pelanggan kontrak | 20.000 | 18.000 | 450 | 15.000 | 150 | 0% | 100% | 30 | 1% | 3 | 4.000.000 / 4.000.000 / 5.000.000 |
| pelanggan spot | 24.000 | 22.000 | 520 | 18.000 | 250 | 2% | 90% | 14 | 3% | 0 | 1.500.000 / 1.500.000 / 1.500.000 |
| pelanggan dedicated | 18.000 | 16.000 | 400 | 14.000 | 0 | 0% | 100% | 20 | 0,5% | 5 | 0 / 0 / 0 |

Pembayaran di muka: pelanggan dedicated Rp90.000.000 diterima Januari, masa 3 bulan; pelanggan kontrak Rp60.000.000 diterima Maret, masa 2 bulan. Uang jaminan: pelanggan spot menyetor Rp10.000.000 (Januari); Rp5.000.000 dikembalikan ke pelanggan kontrak (Februari); Rp3.000.000 dipotong dari pelanggan spot (Maret). Promosi dasar Rp6.000.000 × indeks inflasi. Listing pelanggan kontrak Rp3.000.000 di Januari dan Maret.

### Bahan dan energi (K-24..K-28)
| Bahan | Pemakaian | Harga Jan / Feb / Mar | Hari stok | Stok awal | Harga rata-rata awal | Saldo awal |
|---|---|---|---|---|---|---|
| bahan pembungkus | 0,25 rol per palet handling masuk | 40.000 / 40.000 / 42.000 | 10 | 400 | 39.000 | 15.600.000 |
| refrigeran | kg per palet-hari menurut tipe (tabel tipe) | 150.000 / 155.000 / 155.000 | 30 | 150 | 148.000 | 22.200.000 |

Listrik: tarif Rp1.500 per kWh (harga Des 2026, × indeks inflasi); ruang blast 0,15 kWh per kg.

### Upah dan pool (K-29..K-33, K-52)
Tarif jam harian Rp22.000; tarif borongan posisi beku Rp900 per palet-hari terjual; tarif borongan layanan: handling masuk Rp2.000 per palet, blasting Rp40 per kg (semua dasar Des 2026, × indeks upah).

| No | Pool | Dasar per bulan (harga awal) | Tarif per satuan basis | Porsi variabel | Basis alokasi |
|---|---|---|---|---|---|
| 1 | SDM tidak langsung | dari SDM / penyusutan | kosong | 20% | jam orang |
| 2 | staf operasi | dari SDM / penyusutan | kosong | 0% | jam orang |
| 3 | penyusutan aset operasi | dari SDM / penyusutan | kosong | 0% | jam alat |
| 4 | listrik fasilitas | 20.000.000 | 5.000 | 50% | jam alat |
| 5 | air dan utilitas | 6.000.000 | 100 | 40% | palet-hari terjual |
| 6 | pemeliharaan peralatan | 9.000.000 | kosong | 30% | jam alat |
| 7 | pemeliharaan bangunan | 5.000.000 | kosong | 0% | luas tersedia |
| 8 | kebersihan dan keamanan | 7.000.000 | kosong | 0% | luas tersedia |
| 9 | keselamatan dan mutu | 4.000.000 | kosong | 0% | palet-hari terjual |
| 10 | asuransi operasi | 3.000.000 | kosong | 0% | jam alat |

### SDM (K-50..K-58)
| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Faktor THR | Faktor bonus | Utang THR awal | Utang gaji awal | Utang BPJS awal |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 8 | 4.000.000 | 500.000 | 10% | 1 | 1 | 27.000.000 | 21.000.000 | 1.200.000 |
| TIDAK_LANGSUNG | 4 | 3.800.000 | 300.000 | 5% | 1 | 1 | 12.300.000 | 2.600.000 | 600.000 |
| STAF_PABRIK | 3 | 7.000.000 | 1.000.000 | 0% | 1 | 1 | 18.000.000 | 3.900.000 | 800.000 |
| JUAL | 3 | 5.000.000 | 1.000.000 | 0% | 1 | 1 | 13.500.000 | 2.900.000 | 700.000 |
| UMUM | 4 | 8.000.000 | 2.000.000 | 0% | 1 | 2 | 30.000.000 | 6.400.000 | 1.300.000 |

THR dibayar bulan 3, bonus bulan 12. Utang THR awal = orang × (gaji pokok + tunjangan) × 9 ÷ 12 (akrual April sampai Desember 2026). BPJS: Kesehatan 4% (batas 12.000.000), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10.000.000). Hari gaji belum dibayar 4; hari BPJS belum disetor 12; hari akrual 6. Imbalan kerja Rp4.000.000 per bulan; pesangon Rp6.000.000 di Februari; pengukuran kembali (rugi aktuaria) Rp5.000.000 di Maret.

### Beban umum, aset, sewa, pendanaan, pajak
Beban umum dasar per bulan (departemen keuangan dan umum): SEWA_KANTOR_DASAR 6.000.000; UTIL_KANTOR_DASAR 1.500.000; PROFESIONAL_DASAR 10.000.000; ATK_DASAR 1.000.000; TI_DASAR 3.000.000. Biaya bersama grup Rp16.000.000 per bulan, porsi entitas 25%. Provisi: beban Rp6.000.000 di Januari, pemakaian Rp2.500.000 di Maret.

| Aset | Tujuan | Umur (bulan) | Nilai sisa | Tanggal perolehan | Harga perolehan awal | Akumulasi awal | Catatan |
|---|---|---|---|---|---|---|---|
| bangunan gudang berpendingin | PABRIK | 240 | 0 | 2022-01 | 3.600.000.000 | 900.000.000 |  |
| mesin pendingin | PABRIK | 120 | 120.000.000 | 2023-01 | 1.200.000.000 | 432.000.000 |  |
| rak dan pendingin baru | PABRIK | 60 | 30.000.000 | - | 0 | 0 | capex Jan 200.000.000, Feb 100.000.000; siap pakai Feb |
| kendaraan operasional | JUAL | 96 | 48.000.000 | 2023-01 | 240.000.000 | 96.000.000 | dilepas Maret, hasil 150.000.000 |
| peralatan kantor | UMUM | 36 | 0 | 2025-07 | 36.000.000 | 18.000.000 |  |

Sewa forklift (tujuan PABRIK): mulai 2027-02, 24 bulan, Rp12.000.000 per bulan dibayar di muka, diskonto 12% per tahun. Biaya dibayar di muka: saldo awal Rp9.000.000; pembayaran Rp24.000.000 di Januari; masa manfaat 12 bulan. Kredit investasi Rp1.500.000.000 bunga 11%, angsuran Rp25.000.000 per bulan. Rekening koran saldo awal Rp100.000.000, bunga 14%, plafon Rp500.000.000; kas minimum Rp200.000.000. PPN 11%, porsi PPN masukan 90%. PPh badan 22%, koreksi fiskal Rp2.000.000 per bulan, PPh 25 Rp8.000.000 per bulan, pelunasan PPh 29 Rp15.000.000 di Maret. Saldo aset pajak tangguhan akhir bulan: 8.000.000 / 9.500.000 / 9.000.000 (awal 8.000.000). Pendapatan bunga Rp300.000 per bulan; lain-lain Rp1.000.000 di Februari; dividen Rp300.000.000 di Maret. Hari utang bahan 25; hari utang lain-lain 20.

### Neraca pembuka 31 Des 2026 (K-02)
| Pos | Nilai |
|---|---|
| Kas | 350.000.000,00 |
| Piutang usaha (kontrak / spot / dedicated) | 430.000.000 / 120.000.000 / 85.000.000 |
| Cadangan kerugian piutang | 4.300.000 / 3.600.000 / 425.000 |
| Persediaan bahan (pembungkus + refrigeran) | 15.600.000 + 22.200.000 = 37.800.000 |
| Aset kontrak (kontrak / spot / dedicated) | 28.000.000 / 0 / 14.000.000 |
| Biaya dibayar di muka | 9.000.000,00 |
| Aset pajak tangguhan | 8.000.000,00 |
| Aset tetap neto | 5.076.000.000 − 1.446.000.000 = 3.630.000.000 |
| **Jumlah aset** | **4.703.475.000,00** |
| Utang usaha bahan / utang lain-lain / akrual | 45.000.000 / 240.000.000 / 50.000.000 |
| Utang THR / gaji / BPJS / bonus | 100.800.000 / 36.800.000 / 4.600.000 / 0 |
| Liabilitas imbalan kerja / provisi | 150.000.000 / 10.000.000 |
| Utang PPN / utang PPh | 25.000.000 / 15.000.000 |
| Pendapatan diterima di muka (dedicated) | 12.000.000 |
| Uang jaminan (kontrak / spot / dedicated) | 50.000.000 / 20.000.000 / 30.000.000 |
| Liabilitas modal kerja | 789.200.000,00 |
| Pinjaman (kredit investasi + rekening koran) | 1.600.000.000 |
| **Jumlah liabilitas** | **2.389.200.000,00** |
| Modal disetor | 2.000.000.000,00 |
| Saldo laba (penyeimbang) | 4.703.475.000,00 − 2.389.200.000,00 − 2.000.000.000,00 = **314.275.000,00** |

## 3. Besaran tetap per palet-hari (K-23, K-23a)

| Tipe | Handling masuk = keluar (palet per palet-hari) | Blasting (kg per palet-hari) | Jasa tambahan | Jam orang per palet-hari | Jam ruang blast per palet-hari | Jam alat per palet-hari |
|---|---|---|---|---|---|---|
| posisi palet dingin | 1 ÷ 10 = 0,1 | 1 ÷ 10 × 0 × 600 = 0 | 0,02 | 0,5 × 2 ÷ 10 = 0,1 | 0 ÷ 500 = 0 | 0,05 + 0 = 0,05 |
| posisi palet beku | 1 ÷ 20 = 0,05 | 1 ÷ 20 × 0,25 × 800 = 10 | 0,01 | 0,6 × 2 ÷ 20 = 0,06 | 10 ÷ 500 = 0,02 | 0,08 + 0,02 = 0,1 |
| area dedicated | 1 ÷ 25 = 0,04 | 1 ÷ 25 × 0,1 × 700 = 2,8 | 0,05 | 0,4 × 2 ÷ 25 = 0,032 | 2,8 ÷ 500 = 0,0056 | 0,06 + 0,0056 = 0,0656 |

Liabilitas sewa awal (K-64) = 12.000.000 × (1 − (1 + 0,01)^−24) ÷ 0,01 × (1 + 0,01) = **257.469.853,56**; penyusutan hak guna = 257.469.853,56 ÷ 24 = 10.727.910,57 per bulan.

## 4. Januari 2027 (31 hari, indeks inflasi 1,004, indeks upah 1)

### a. Kapasitas, terjual, ditagih (K-20..K-22)
| Tipe | Posisi tersedia | Hari jual | Kapasitas | Permintaan | Terjual | Ditolak | Okupansi | Luas tersedia |
|---|---|---|---|---|---|---|---|---|
| posisi palet dingin | 1200 − 0 = 1200 | 31 − 0 = 31 | 1200 × 31 = 37.200 | 28.000 | 28.000,00 | 0,00 | 75,2688% | 1200 × 1,5 = 1800 |
| posisi palet beku | 800 − 0 = 800 | 31 − 0 = 31 | 800 × 31 = 24.800 | 20.000 | 20.000,00 | 0,00 | 80,6452% | 800 × 1,5 = 1200 |
| area dedicated | 400 − 0 = 400 | 31 − 0 = 31 | 400 × 31 = 12.400 | 8.000 | 8.000,00 | 0,00 | 64,5161% | 400 × 2 = 800 |

Okupansi total = 56.000,00 ÷ 74.400 = **0,752688172**. Faktor serap (K-31) = min(1; 0,752688172 ÷ 0,8) = **0,940860215**.

| Tipe | Pelanggan | Diminta | Terjual | Minimum ditagih | Ditagih |
|---|---|---|---|---|---|
| posisi palet dingin | pelanggan kontrak | 18.000 | 18.000,00 | 0 + 0 × 31 = 0 | max = **18.000,00** |
| posisi palet dingin | pelanggan spot | 10.000 | 10.000,00 | 0 + 0 × 31 = 0 | max = **10.000,00** |
| posisi palet beku | pelanggan kontrak | 14.000 | 14.000,00 | 12.400 + 0 × 31 = 12.400 | max = **14.000,00** |
| posisi palet beku | pelanggan spot | 6.000 | 6.000,00 | 0 + 0 × 31 = 0 | max = **6.000,00** |
| area dedicated | pelanggan dedicated | 8.000 | 8.000,00 | 0 + 300 × 31 = 9.300 | max = **9.300,00** |

### b. Pendapatan penyimpanan (K-10..K-14)
| Tipe | Pelanggan | Tarif efektif | Pendapatan kotor | Potongan | Klaim | Neto |
|---|---|---|---|---|---|---|
| posisi palet dingin | pelanggan kontrak | 9.000 | 18.000,00 × tarif = 162.000.000,00 | × 5% = 8.100.000,00 | (162.000.000,00 − 8.100.000,00) × 0,3% = 461.700,00 | **153.438.300,00** |
| posisi palet dingin | pelanggan spot | 11.000 | 10.000,00 × tarif = 110.000.000,00 | × 0% = 0,00 | (110.000.000,00 − 0,00) × 0,2% = 220.000,00 | **109.780.000,00** |
| posisi palet beku | pelanggan kontrak | 12.000 | 14.000,00 × tarif = 168.000.000,00 | × 4% = 6.720.000,00 | (168.000.000,00 − 6.720.000,00) × 0,4% = 645.120,00 | **160.634.880,00** |
| posisi palet beku | pelanggan spot | 14.500 | 6.000,00 × tarif = 87.000.000,00 | × 0% = 0,00 | (87.000.000,00 − 0,00) × 0,6% = 522.000,00 | **86.478.000,00** |
| area dedicated | pelanggan dedicated | 5.000 + 186.000 ÷ 31 = 11.000,00 | 9.300,00 × tarif = 102.300.000,00 | × 3% = 3.069.000,00 | (102.300.000,00 − 3.069.000,00) × 0,1% = 99.231,00 | **99.131.769,00** |

### c. Layanan tambahan (K-15, K-23)
| Lini | Pelanggan | Volume (terjual × intensitas) | Tarif | Pendapatan |
|---|---|---|---|---|
| handling masuk | pelanggan kontrak | 18.000,00 × 0,1 + 14.000,00 × 0,05 = 2.500,00 | 20.000 | 50.000.000,00 |
| handling masuk | pelanggan spot | 10.000,00 × 0,1 + 6.000,00 × 0,05 = 1.300,00 | 24.000 | 31.200.000,00 |
| handling masuk | pelanggan dedicated | 8.000,00 × 0,04 = 320,00 | 18.000 | 5.760.000,00 |
| handling keluar | pelanggan kontrak | 18.000,00 × 0,1 + 14.000,00 × 0,05 = 2.500,00 | 18.000 | 45.000.000,00 |
| handling keluar | pelanggan spot | 10.000,00 × 0,1 + 6.000,00 × 0,05 = 1.300,00 | 22.000 | 28.600.000,00 |
| handling keluar | pelanggan dedicated | 8.000,00 × 0,04 = 320,00 | 16.000 | 5.120.000,00 |
| blasting | pelanggan kontrak | 14.000,00 × 10 = 140.000,00 | 450 | 63.000.000,00 |
| blasting | pelanggan spot | 6.000,00 × 10 = 60.000,00 | 520 | 31.200.000,00 |
| blasting | pelanggan dedicated | 8.000,00 × 2,8 = 22.400,00 | 400 | 8.960.000,00 |
| jasa tambahan | pelanggan kontrak | 18.000,00 × 0,02 + 14.000,00 × 0,01 = 500,00 | 15.000 | 7.500.000,00 |
| jasa tambahan | pelanggan spot | 10.000,00 × 0,02 + 6.000,00 × 0,01 = 260,00 | 18.000 | 4.680.000,00 |
| jasa tambahan | pelanggan dedicated | 8.000,00 × 0,05 = 400,00 | 14.000 | 5.600.000,00 |

Volume per lini: handling masuk 4.120,00; handling keluar 4.120,00; blasting 222.400,00; jasa tambahan 1.160,00.

| Pelanggan | Neto penyimpanan | Layanan | Pendapatan neto pelanggan (K-16) |
|---|---|---|---|
| pelanggan kontrak | 314.073.180,00 | 165.500.000,00 | **479.573.180,00** |
| pelanggan spot | 196.258.000,00 | 95.680.000,00 | **291.938.000,00** |
| pelanggan dedicated | 99.131.769,00 | 25.440.000,00 | **124.571.769,00** |

**Pendapatan bersih** = 479.573.180,00 + 291.938.000,00 + 124.571.769,00 = **896.082.949,00**.

### d. Pembayaran di muka, uang jaminan, aset kontrak (K-18, K-19, K-19a)
| Pelanggan | Diterima di muka: awal + terima − diperhitungkan = akhir | Uang jaminan: awal + terima − kembali − potong = akhir | Aset kontrak: neto penyimpanan × hari ÷ hari kalender |
|---|---|---|---|
| pelanggan kontrak | 0 + 0 − 0 = **0** | 50.000.000 + 0 − 0 − 0 = **50.000.000** | 314.073.180,00 × 3 ÷ 31 = **30.394.178,71** |
| pelanggan spot | 0 + 0 − 0 = **0** | 20.000.000 + 10.000.000 − 0 − 0 = **30.000.000** | 196.258.000,00 × 0 ÷ 31 = **0,00** |
| pelanggan dedicated | 12.000.000 + 90.000.000 − 30.000.000 = **72.000.000** | 30.000.000 + 0 − 0 − 0 = **30.000.000** | 99.131.769,00 × 5 ÷ 31 = **15.988.995,00** |

Yang diperhitungkan = jumlah (penerimaan ÷ masa) untuk penerimaan yang masanya masih berjalan: pelanggan kontrak: 0 = 0; pelanggan spot: 0 = 0; pelanggan dedicated: 90.000.000 ÷ 3 = 30.000.000. Saldo pembuka tidak ikut diperhitungkan.

### e. Jam orang, jam alat, bahan, energi (K-23a..K-28)
| Tipe | Jam orang | Jam alat | Refrigeran (kg) | Biaya refrigeran | Energi langsung |
|---|---|---|---|---|---|
| posisi palet dingin | 28.000,00 × 0,1 = 2.800,00 | 28.000,00 × 0,05 = 1.400,00 | × 0,002 = 56 | 8.346.991,29 | 28.000,00 × 1,5 × 1.500 × 1,004 = 63.252.000,00 |
| posisi palet beku | 20.000,00 × 0,06 = 1.200,00 | 20.000,00 × 0,1 = 2.000,00 | × 0,004 = 80 | 11.924.273,27 | 20.000,00 × 3 × 1.500 × 1,004 = 90.360.000,00 |
| area dedicated | 8.000,00 × 0,032 = 256,00 | 8.000,00 × 0,0656 = 524,80 | × 0,003 = 24 | 3.577.281,98 | 8.000,00 × 2 × 1.500 × 1,004 = 24.096.000,00 |

Jumlah jam orang 4.256,00; jumlah jam alat 3.924,80; kebutuhan operator (memo) = 4.256,00 ÷ (8 × 25) = 21,28 orang. Energi blasting = 222.400,00 kg × 0,15 × 1.500 × 1,004 = 50.240.160,00. Pembungkus = 4.120,00 palet × 0,25 = 1030 rol.

| Bahan | Stok awal | Pemakaian | Target stok akhir | Pembelian (satuan) | Pembelian (Rp) | Harga rata-rata | Pemakaian (Rp) | Stok akhir / saldo akhir |
|---|---|---|---|---|---|---|---|---|
| bahan pembungkus | 400 | 1030 | 1120,5 × 10 ÷ 31 = 361,4516 | max(0; 1030 + 361,4516 − 400) = 991,4516 | × 40.000 = 39.658.064,52 | (15.600.000,00 + 39.658.064,52) ÷ (400 + 991,4516) = 39.712,5304 | 40.903.906,34 | 361,4516 / **14.354.158,18** |
| refrigeran | 150 | 160 | 162,16 × 30 ÷ 31 = 156,929 | max(0; 160 + 156,929 − 150) = 166,929 | × 150.000 = 25.039.354,84 | (22.200.000,00 + 25.039.354,84) ÷ (150 + 166,929) = 149.053,4158 | 23.848.546,54 | 156,929 / **23.390.808,30** |

### f. SDM (K-50..K-58)
Upah harian = jam orang tipe JAM 2.800,00 × 22.000 × 1 = 61.600.000,00. Borongan tipe = 20.000,00 × 900 × 1 = 18.000.000,00. Borongan layanan = (4.120,00 × 2.000 + 222.400,00 × 40) × 1 = 17.136.000,00. **Upah harian dan borongan** = **96.736.000,00**.

| Kelompok | Dasar upah | Gaji bulanan | Harian/borongan | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.500.000 | 8 × dasar × 1,1 = 39.600.000,00 | 96.736.000,00 | 3.000.000,00 | 3.000.000,00 | 3.794.400,00 | **146.130.400,00** | × 4 ÷ 31 = 17.591.741,94 | × 12 ÷ 31 = 1.468.800,00 | 30.000.000,00 | 3.000.000,00 |
| TIDAK_LANGSUNG | 4.100.000 | 4 × dasar × 1,05 = 17.220.000,00 | 0,00 | 1.366.666,67 | 1.366.666,67 | 1.728.560,00 | **21.681.893,33** | × 4 ÷ 31 = 2.221.935,48 | × 12 ÷ 31 = 669.120,00 | 13.666.666,67 | 1.366.666,67 |
| STAF_PABRIK | 8.000.000 | 3 × dasar × 1 = 24.000.000,00 | 0,00 | 2.000.000,00 | 2.000.000,00 | 2.529.600,00 | **30.529.600,00** | × 4 ÷ 31 = 3.096.774,19 | × 12 ÷ 31 = 979.200,00 | 20.000.000,00 | 2.000.000,00 |
| JUAL | 6.000.000 | 3 × dasar × 1 = 18.000.000,00 | 0,00 | 1.500.000,00 | 1.500.000,00 | 1.897.200,00 | **22.897.200,00** | × 4 ÷ 31 = 2.322.580,65 | × 12 ÷ 31 = 734.400,00 | 15.000.000,00 | 1.500.000,00 |
| UMUM | 10.000.000 | 4 × dasar × 1 = 40.000.000,00 | 0,00 | 3.333.333,33 | 6.666.666,67 | 4.216.000,00 | **54.216.000,00** | × 4 ÷ 31 = 5.161.290,32 | × 12 ÷ 31 = 1.632.000,00 | 33.333.333,33 | 6.666.666,67 |

THR = orang × dasar × faktor ÷ 12; bonus sama dengan faktor bonus; BPJS = orang × (min(dasar; batas Kes) × 4% + dasar × (JHT + JKK + JKM) + min(dasar; batas JP) × 2%). 

### g. Pool, faktor serap, beban pokok (K-29..K-37)
| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap terserap (× faktor serap) | Menganggur | Alokasi posisi palet dingin | Alokasi posisi palet beku | Alokasi area dedicated |
|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | biaya SDM = 21.681.893,33 | × 20% = 4.336.378,67 | 17.345.514,67 | 16.319.704,66 | 1.025.810,01 | 13.589.528,50 | 5.824.083,64 | 1.242.471,18 |
| staf operasi | biaya SDM = 30.529.600,00 | × 0% = 0,00 | 30.529.600,00 | 28.724.086,02 | 1.805.513,98 | 18.897.425,01 | 8.098.896,43 | 1.727.764,57 |
| penyusutan aset operasi | penyusutan aset PABRIK 24.000.000,00 + hak guna 0,00 = 24.000.000,00 | × 0% = 0,00 | 24.000.000,00 | 22.580.645,16 | 1.419.354,84 | 8.054.653,29 | 11.506.647,55 | 3.019.344,32 |
| listrik fasilitas | 20.000.000 × 1,004 = 20.080.000,00 | × 50% = 10.040.000,00 | 10.040.000,00 | 9.446.236,56 | 593.763,44 | 6.950.858,94 | 9.929.798,49 | 2.605.579,12 |
| air dan utilitas | 6.000.000 × 1,004 = 6.024.000,00 | × 40% = 2.409.600,00 | 3.614.400,00 | 3.400.645,16 | 213.754,84 | 2.905.122,58 | 2.075.087,56 | 830.035,02 |
| pemeliharaan peralatan | 9.000.000 × 1,004 = 9.036.000,00 | × 30% = 2.710.800,00 | 6.325.200,00 | 5.951.129,03 | 374.070,97 | 3.089.762,70 | 4.413.946,71 | 1.158.219,62 |
| pemeliharaan bangunan | 5.000.000 × 1,004 = 5.020.000,00 | × 0% = 0,00 | 5.020.000,00 | 4.723.118,28 | 296.881,72 | 2.237.266,55 | 1.491.511,04 | 994.340,69 |
| kebersihan dan keamanan | 7.000.000 × 1,004 = 7.028.000,00 | × 0% = 0,00 | 7.028.000,00 | 6.612.365,59 | 415.634,41 | 3.132.173,17 | 2.088.115,45 | 1.392.076,97 |
| keselamatan dan mutu | 4.000.000 × 1,004 = 4.016.000,00 | × 0% = 0,00 | 4.016.000,00 | 3.778.494,62 | 237.505,38 | 1.889.247,31 | 1.349.462,37 | 539.784,95 |
| asuransi operasi | 3.000.000 × 1,004 = 3.012.000,00 | × 0% = 0,00 | 3.012.000,00 | 2.833.870,97 | 178.129,03 | 1.010.858,99 | 1.444.084,27 | 378.927,71 |

**Beban kapasitas menganggur** = **6.560.418,61**. Bagian mengikuti kegiatan (K-29a): listrik fasilitas 5.000 × 3.924,80 × 1,004 = 19.702.496,00; air dan utilitas 100 × 56.000,00 × 1,004 = 5.622.400,00; pemeliharaan peralatan 0.

| Tipe | Bahan | Upah langsung (SDM LANGSUNG × porsi jam orang) | Energi | Overhead alokasi | Overhead mengikuti kegiatan | Overhead tipe | Beban pokok tipe |
|---|---|---|---|---|---|---|---|
| posisi palet dingin | 8.346.991,29 | 146.130.400,00 × 2.800,00 ÷ 4.256,00 = 96.138.421,05 | 63.252.000,00 | 61.756.897,06 | 9.839.200,00 | 71.596.097,06 | **239.333.509,40** |
| posisi palet beku | 11.924.273,27 | 146.130.400,00 × 1.200,00 ÷ 4.256,00 = 41.202.180,45 | 90.360.000,00 | 48.221.633,52 | 12.048.000,00 | 60.269.633,52 | **203.756.087,24** |
| area dedicated | 3.577.281,98 | 146.130.400,00 × 256,00 ÷ 4.256,00 = 8.789.798,50 | 24.096.000,00 | 13.888.544,15 | 3.437.696,00 | 17.326.240,15 | **53.789.320,63** |

| Lini layanan | Bahan | Energi | Beban pokok layanan |
|---|---|---|---|
| handling masuk | 40.903.906,34 | 0,00 | **40.903.906,34** |
| handling keluar | 0,00 | 0,00 | **0,00** |
| blasting | 0,00 | 50.240.160,00 | **50.240.160,00** |
| jasa tambahan | 0,00 | 0,00 | **0,00** |

**Beban pokok penjualan** = 496.878.917,26 + 91.144.066,34 + 6.560.418,61 = **594.583.402,21**. **Laba kotor** = **301.499.546,79**.

### h. Beban penjualan, beban umum, lain-lain, keuangan (K-40..K-45, K-100)
Pengiriman = 32.000,00 × 150 + 16.000,00 × 250 = 8.800.000,00. Komisi = 291.938.000,00 × 2% = 5.838.760,00. Promosi = 6.000.000 × 1,004 = 6.024.000,00. Listing 3.000.000,00. Beban penjualan khusus 5.500.000,00. SDM JUAL 22.897.200,00. Penyusutan JUAL 2.000.000,00.

| Pelanggan | Dasar tagihan (neto − diperhitungkan) | Piutang (K-90) | Cadangan |
|---|---|---|---|
| pelanggan kontrak | 479.573.180,00 − 0 = 479.573.180,00 | × (1 + 1 × 0,11) × 30 ÷ 31 = 515.154.415,94 | × 1% = 5.151.544,16 |
| pelanggan spot | 291.938.000,00 − 0 = 291.938.000,00 | × (1 + 0,9 × 0,11) × 14 ÷ 31 = 144.895.421,55 | × 3% = 4.346.862,65 |
| pelanggan dedicated | 124.571.769,00 − 30.000.000 = 94.571.769,00 | × (1 + 1 × 0,11) × 20 ÷ 31 = 67.725.589,41 | × 0,5% = 338.627,95 |

Beban kerugian piutang = 9.837.034,75 − 8.325.000,00 = 1.512.034,75. **Beban penjualan** = **55.571.994,75**.

Beban umum tunai = (6.000.000 + 1.500.000 + 10.000.000 + 1.000.000 + 3.000.000) × 1,004 = 21.586.000,00. SDM UMUM 54.216.000,00. Penyusutan UMUM 1.000.000,00. Imbalan kerja 4.000.000. Amortisasi biaya dibayar di muka 2.750.000,00 (saldo 9.000.000,00 + 24.000.000,00 − 2.750.000,00 = 30.250.000,00). Alokasi biaya bersama = 16.000.000 × 0,25 = 4.000.000,00. **Beban umum** = **87.552.000,00**.

Lain-lain = laba pelepasan 0,00 + input lain-lain 0 + uang jaminan dipotong 0 − beban provisi 6.000.000 = **-6.000.000,00**. **Laba usaha** = 896.082.949,00 − 594.583.402,21 − 55.571.994,75 − 87.552.000,00 + -6.000.000,00 = **152.375.552,04**.

| Aset | Harga awal | Capex | Pindah dari AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Pelepasan |
|---|---|---|---|---|---|---|---|---|
| bangunan gudang berpendingin | 3.600.000.000 | 0 | 0 | 15.000.000,00 | 3.600.000.000 | 915.000.000,00 | 0 |  |
| mesin pendingin | 1.200.000.000 | 0 | 0 | 9.000.000,00 | 1.200.000.000 | 441.000.000,00 | 0 |  |
| rak dan pendingin baru | 0 | 200.000.000 | 0 | 0,00 | 0 | 0,00 | 200.000.000 |  |
| kendaraan operasional | 240.000.000 | 0 | 0 | 2.000.000,00 | 240.000.000 | 98.000.000,00 | 0 |  |
| peralatan kantor | 36.000.000 | 0 | 0 | 1.000.000,00 | 36.000.000 | 19.000.000,00 | 0 |  |

Sewa: liabilitas awal 0,00 + penambahan 0,00 + bunga 0,00 − bayar 0,00 = 0,00; hak guna akhir 0,00 (penyusutan 0,00). **Penyusutan total** = **27.000.000,00**; **EBITDA** = **179.375.552,04**.

Bunga kredit investasi = 1.500.000.000,00 × 0,11 ÷ 12 = 13.750.000,00; bunga rekening koran = 100.000.000,00 × 0,14 ÷ 12 = 1.166.666,67; bunga sewa 0,00; pendapatan bunga 300.000. **Beban keuangan bersih** = **14.616.666,67**. **Laba sebelum pajak** = **137.758.885,37**.

### i. Pajak (K-80..K-87)
Penghasilan kena pajak kumulatif = 139.758.885,37 (laba sebelum pajak kumulatif + koreksi 2.000.000 × 1). PPh tahun berjalan = × 0,22 = **30.746.954,78**; beban pajak kini bulan ini = **30.746.954,78**. Beban pajak tangguhan = 8.000.000 − 8.000.000 = **0,00**. **Laba bersih** = 137.758.885,37 − 30.746.954,78 − (0,00) = **107.011.930,59**. OCI = −0 = 0,00; **laba komprehensif** = **107.011.930,59**.

PPN keluaran: dasar = (479.573.180,00 − 0 + 0) × 1 + (291.938.000,00 − 0 + 0) × 0,9 + (124.571.769,00 − 30.000.000 + 90.000.000) × 1 = 926.889.149,00; × 0,11 = **101.957.806,39**.

Dasar pembelian non-bahan = beban umum tunai 21.586.000,00 + pool 4–10 tunai 79.540.896,00 + energi langsung 227.948.160,00 + pengiriman 8.800.000,00 + promosi 6.024.000,00 + listing 3.000.000,00 + beban penjualan khusus 5.500.000,00 = **352.399.056,00**. PPN masukan = (64.697.419,35 + 352.399.056,00 + 200.000.000,00) × 0,11 × 0,9 = **61.092.551,06**. Setoran = 25.000.000,00. Saldo PPN = 25.000.000,00 + 101.957.806,39 − 61.092.551,06 − 25.000.000,00 = **40.865.255,33**. Utang PPh = 15.000.000,00 + 30.746.954,78 − 8.000.000 − 0 = **37.746.954,78**.

### j. Modal kerja, arus kas, neraca (K-90..K-103)
Utang usaha bahan = 64.697.419,35 × (1 + 0,11 × 0,9) × 25 ÷ 31 = 57.340.696,67. Utang lain-lain = 352.399.056,00 × 1,099 × 20 ÷ 31 = 249.862.298,42. Akrual = (21.586.000,00 + 79.540.896,00 + 227.948.160,00) × 6 ÷ 31 = 63.691.946,32. Liabilitas imbalan kerja = 150.000.000,00 + 4.000.000 − 0 + 0 = 154.000.000,00. Provisi = 10.000.000,00 + 6.000.000 − 0 = 16.000.000,00.

**Aset modal kerja** = piutang 727.775.426,90 − cadangan 9.837.034,75 + persediaan 37.744.966,48 + aset kontrak 46.383.173,71 + biaya dibayar di muka 30.250.000,00 + PPN lebih bayar 0,00 + PPh lebih bayar 0,00 = **832.316.532,33**.

**Liabilitas modal kerja** = utang bahan 57.340.696,67 + utang lain 249.862.298,42 + akrual 63.691.946,32 + THR 112.000.000,00 + gaji 30.394.322,58 + BPJS 5.483.520,00 + bonus 14.533.333,33 + imbalan kerja 154.000.000,00 + utang PPh 37.746.954,78 + utang PPN 40.865.255,33 + provisi 16.000.000,00 + diterima di muka 72.000.000,00 + uang jaminan 110.000.000,00 = **963.918.327,43**.

**Arus kas operasi** = laba bersih 107.011.930,59 + penyusutan 27.000.000,00 + beban pajak tangguhan (0,00) − laba pelepasan 0,00 − kenaikan aset modal kerja (832.316.532,33 − 715.475.000,00) + kenaikan liabilitas modal kerja (963.918.327,43 − 789.200.000,00) − pengukuran kembali 0 = **191.888.725,69**.

**Investasi** = 0,00 − 200.000.000,00 = **-200.000.000,00**. **Pendanaan sebelum rekening koran** = −angsuran 25.000.000 − pokok sewa 0,00 − dividen 0 = **-25.000.000,00**. Kas sebelum rekening koran = 350.000.000,00 + 191.888.725,69 + -200.000.000,00 + -25.000.000,00 = 316.888.725,69; kas minimum 200.000.000; saldo rekening koran awal 100.000.000,00; penarikan (pelunasan) = **-100.000.000,00**. **Pendanaan** = **-125.000.000,00**; **arus kas bersih** = **-133.111.274,31**; **kas akhir** = **216.888.725,69**.

**Jumlah aset** = kas 216.888.725,69 + aset modal kerja 832.316.532,33 + aset tetap neto (5.076.000.000 − 1.473.000.000,00) + AdP 200.000.000 + hak guna 0,00 + aset pajak tangguhan 8.000.000 = **4.860.205.258,02**. **Jumlah liabilitas** = 963.918.327,43 + kredit investasi 1.475.000.000,00 + rekening koran 0,00 + liabilitas sewa 0,00 = **2.438.918.327,43**. **Ekuitas** = modal 2.000.000.000 + saldo laba (314.275.000,00 + 107.011.930,59 − 0 = 421.286.930,59) + akumulasi OCI 0,00 = **2.421.286.930,59**. Selisih aset − liabilitas − ekuitas = 0,00.

## 5. Februari 2027 (28 hari, indeks inflasi 1,007012, indeks upah 1,04)

### a. Kapasitas, terjual, ditagih (K-20..K-22)
| Tipe | Posisi tersedia | Hari jual | Kapasitas | Permintaan | Terjual | Ditolak | Okupansi | Luas tersedia |
|---|---|---|---|---|---|---|---|---|
| posisi palet dingin | 1200 − 40 = 1160 | 28 − 0 = 28 | 1160 × 28 = 32.480 | 35.000 | 32.480,00 | 2.520,00 | 100% | 1160 × 1,5 = 1740 |
| posisi palet beku | 800 − 0 = 800 | 28 − 0 = 28 | 800 × 28 = 22.400 | 18.600 | 18.600,00 | 0,00 | 83,0357% | 800 × 1,5 = 1200 |
| area dedicated | 400 − 0 = 400 | 28 − 0 = 28 | 400 × 28 = 11.200 | 7.600 | 7.600,00 | 0,00 | 67,8571% | 400 × 2 = 800 |

Okupansi total = 58.680,00 ÷ 66.080 = **0,888014528**. Faktor serap (K-31) = min(1; 0,888014528 ÷ 0,8) = **1**.

| Tipe | Pelanggan | Diminta | Terjual | Minimum ditagih | Ditagih |
|---|---|---|---|---|---|
| posisi palet dingin | pelanggan kontrak | 19.000 | 19.000 × 32.480 ÷ 35.000 = 17.632,00 | 0 + 0 × 28 = 0 | max = **17.632,00** |
| posisi palet dingin | pelanggan spot | 16.000 | 16.000 × 32.480 ÷ 35.000 = 14.848,00 | 0 + 0 × 28 = 0 | max = **14.848,00** |
| posisi palet beku | pelanggan kontrak | 13.000 | 13.000,00 | 12.400 + 0 × 28 = 12.400 | max = **13.000,00** |
| posisi palet beku | pelanggan spot | 5.600 | 5.600,00 | 0 + 0 × 28 = 0 | max = **5.600,00** |
| area dedicated | pelanggan dedicated | 7.600 | 7.600,00 | 0 + 300 × 28 = 8.400 | max = **8.400,00** |

### b. Pendapatan penyimpanan (K-10..K-14)
| Tipe | Pelanggan | Tarif efektif | Pendapatan kotor | Potongan | Klaim | Neto |
|---|---|---|---|---|---|---|
| posisi palet dingin | pelanggan kontrak | 9.000 | 17.632,00 × tarif = 158.688.000,00 | × 5% = 7.934.400,00 | (158.688.000,00 − 7.934.400,00) × 0,3% = 452.260,80 | **150.301.339,20** |
| posisi palet dingin | pelanggan spot | 11.000 | 14.848,00 × tarif = 163.328.000,00 | × 0% = 0,00 | (163.328.000,00 − 0,00) × 0,2% = 326.656,00 | **163.001.344,00** |
| posisi palet beku | pelanggan kontrak | 12.000 | 13.000,00 × tarif = 156.000.000,00 | × 4% = 6.240.000,00 | (156.000.000,00 − 6.240.000,00) × 0,4% = 599.040,00 | **149.160.960,00** |
| posisi palet beku | pelanggan spot | 14.500 | 5.600,00 × tarif = 81.200.000,00 | × 0% = 0,00 | (81.200.000,00 − 0,00) × 0,6% = 487.200,00 | **80.712.800,00** |
| area dedicated | pelanggan dedicated | 5.000 + 186.000 ÷ 28 = 11.642,86 | 8.400,00 × tarif = 97.800.000,00 | × 3% = 2.934.000,00 | (97.800.000,00 − 2.934.000,00) × 0,1% = 94.866,00 | **94.771.134,00** |

### c. Layanan tambahan (K-15, K-23)
| Lini | Pelanggan | Volume (terjual × intensitas) | Tarif | Pendapatan |
|---|---|---|---|---|
| handling masuk | pelanggan kontrak | 17.632,00 × 0,1 + 13.000,00 × 0,05 = 2.413,20 | 20.000 | 48.264.000,00 |
| handling masuk | pelanggan spot | 14.848,00 × 0,1 + 5.600,00 × 0,05 = 1.764,80 | 24.000 | 42.355.200,00 |
| handling masuk | pelanggan dedicated | 7.600,00 × 0,04 = 304,00 | 18.000 | 5.472.000,00 |
| handling keluar | pelanggan kontrak | 17.632,00 × 0,1 + 13.000,00 × 0,05 = 2.413,20 | 18.000 | 43.437.600,00 |
| handling keluar | pelanggan spot | 14.848,00 × 0,1 + 5.600,00 × 0,05 = 1.764,80 | 22.000 | 38.825.600,00 |
| handling keluar | pelanggan dedicated | 7.600,00 × 0,04 = 304,00 | 16.000 | 4.864.000,00 |
| blasting | pelanggan kontrak | 13.000,00 × 10 = 130.000,00 | 450 | 58.500.000,00 |
| blasting | pelanggan spot | 5.600,00 × 10 = 56.000,00 | 520 | 29.120.000,00 |
| blasting | pelanggan dedicated | 7.600,00 × 2,8 = 21.280,00 | 400 | 8.512.000,00 |
| jasa tambahan | pelanggan kontrak | 17.632,00 × 0,02 + 13.000,00 × 0,01 = 482,64 | 15.000 | 7.239.600,00 |
| jasa tambahan | pelanggan spot | 14.848,00 × 0,02 + 5.600,00 × 0,01 = 352,96 | 18.000 | 6.353.280,00 |
| jasa tambahan | pelanggan dedicated | 7.600,00 × 0,05 = 380,00 | 14.000 | 5.320.000,00 |

Volume per lini: handling masuk 4.482,00; handling keluar 4.482,00; blasting 207.280,00; jasa tambahan 1.215,60.

| Pelanggan | Neto penyimpanan | Layanan | Pendapatan neto pelanggan (K-16) |
|---|---|---|---|
| pelanggan kontrak | 299.462.299,20 | 157.441.200,00 | **456.903.499,20** |
| pelanggan spot | 243.714.144,00 | 116.654.080,00 | **360.368.224,00** |
| pelanggan dedicated | 94.771.134,00 | 24.168.000,00 | **118.939.134,00** |

**Pendapatan bersih** = 456.903.499,20 + 360.368.224,00 + 118.939.134,00 = **936.210.857,20**.

### d. Pembayaran di muka, uang jaminan, aset kontrak (K-18, K-19, K-19a)
| Pelanggan | Diterima di muka: awal + terima − diperhitungkan = akhir | Uang jaminan: awal + terima − kembali − potong = akhir | Aset kontrak: neto penyimpanan × hari ÷ hari kalender |
|---|---|---|---|
| pelanggan kontrak | 0 + 0 − 0 = **0** | 50.000.000 + 0 − 5.000.000 − 0 = **45.000.000** | 299.462.299,20 × 3 ÷ 28 = **32.085.246,34** |
| pelanggan spot | 0 + 0 − 0 = **0** | 30.000.000 + 0 − 0 − 0 = **30.000.000** | 243.714.144,00 × 0 ÷ 28 = **0,00** |
| pelanggan dedicated | 72.000.000 + 0 − 30.000.000 = **42.000.000** | 30.000.000 + 0 − 0 − 0 = **30.000.000** | 94.771.134,00 × 5 ÷ 28 = **16.923.416,79** |

Yang diperhitungkan = jumlah (penerimaan ÷ masa) untuk penerimaan yang masanya masih berjalan: pelanggan kontrak: 0 = 0; pelanggan spot: 0 = 0; pelanggan dedicated: 90.000.000 ÷ 3 = 30.000.000. Saldo pembuka tidak ikut diperhitungkan.

### e. Jam orang, jam alat, bahan, energi (K-23a..K-28)
| Tipe | Jam orang | Jam alat | Refrigeran (kg) | Biaya refrigeran | Energi langsung |
|---|---|---|---|---|---|
| posisi palet dingin | 32.480,00 × 0,1 = 3.248,00 | 32.480,00 × 0,05 = 1.624,00 | × 0,002 = 64,96 | 9.875.400,86 | 32.480,00 × 1,5 × 1.500 × 1,007012 = 73.592.436,96 |
| posisi palet beku | 18.600,00 × 0,06 = 1.116,00 | 18.600,00 × 0,1 = 1.860,00 | × 0,004 = 74,4 | 11.310.496,06 | 18.600,00 × 3 × 1.500 × 1,007012 = 84.286.904,40 |
| area dedicated | 7.600,00 × 0,032 = 243,20 | 7.600,00 × 0,0656 = 498,56 | × 0,003 = 22,8 | 3.466.119,76 | 7.600,00 × 2 × 1.500 × 1,007012 = 22.959.873,60 |

Jumlah jam orang 4.607,20; jumlah jam alat 3.982,56; kebutuhan operator (memo) = 4.607,20 ÷ (8 × 23) = 25,04 orang. Energi blasting = 207.280,00 kg × 0,15 × 1.500 × 1,007012 = 46.965.025,66. Pembungkus = 4.482,00 palet × 0,25 = 1120,5 rol.

| Bahan | Stok awal | Pemakaian | Target stok akhir | Pembelian (satuan) | Pembelian (Rp) | Harga rata-rata | Pemakaian (Rp) | Stok akhir / saldo akhir |
|---|---|---|---|---|---|---|---|---|
| bahan pembungkus | 361,4516 | 1120,5 | 896,5 × 10 ÷ 28 = 320,1786 | max(0; 1120,5 + 320,1786 − 361,4516) = 1079,227 | × 40.000 = 43.169.078,34 | (14.354.158,18 + 43.169.078,34) ÷ (361,4516 + 1079,227) = 39.927,8768 | 44.739.185,96 | 320,1786 / **12.784.050,56** |
| refrigeran | 156,929 | 162,16 | 141,2 × 30 ÷ 28 = 151,2857 | max(0; 162,16 + 151,2857 − 156,929) = 156,5167 | × 155.000 = 24.260.085,71 | (23.390.808,30 + 24.260.085,71) ÷ (156,929 + 156,5167) = 152.022,7964 | 24.652.016,67 | 151,2857 / **22.998.877,35** |

### f. SDM (K-50..K-58)
Upah harian = jam orang tipe JAM 3.248,00 × 22.000 × 1,04 = 74.314.240,00. Borongan tipe = 18.600,00 × 900 × 1,04 = 17.409.600,00. Borongan layanan = (4.482,00 × 2.000 + 207.280,00 × 40) × 1,04 = 17.945.408,00. **Upah harian dan borongan** = **109.669.248,00**.

| Kelompok | Dasar upah | Gaji bulanan | Harian/borongan | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.680.000 | 8 × dasar × 1,1 = 41.184.000,00 | 109.669.248,00 | 3.120.000,00 | 3.120.000,00 | 3.946.176,00 | **161.039.424,00** | × 4 ÷ 28 = 21.550.464,00 | × 12 ÷ 28 = 1.691.218,29 | 33.120.000,00 | 6.120.000,00 |
| TIDAK_LANGSUNG | 4.264.000 | 4 × dasar × 1,05 = 17.908.800,00 | 0,00 | 1.421.333,33 | 1.421.333,33 | 1.797.702,40 | **22.549.169,07** | × 4 ÷ 28 = 2.558.400,00 | × 12 ÷ 28 = 770.443,89 | 15.088.000,00 | 2.788.000,00 |
| STAF_PABRIK | 8.320.000 | 3 × dasar × 1 = 24.960.000,00 | 0,00 | 2.080.000,00 | 2.080.000,00 | 2.630.784,00 | **31.750.784,00** | × 4 ÷ 28 = 3.565.714,29 | × 12 ÷ 28 = 1.127.478,86 | 22.080.000,00 | 4.080.000,00 |
| JUAL | 6.240.000 | 3 × dasar × 1 = 18.720.000,00 | 0,00 | 1.560.000,00 | 1.560.000,00 | 1.973.088,00 | **23.813.088,00** | × 4 ÷ 28 = 2.674.285,71 | × 12 ÷ 28 = 845.609,14 | 16.560.000,00 | 3.060.000,00 |
| UMUM | 10.400.000 | 4 × dasar × 1 = 41.600.000,00 | 0,00 | 3.466.666,67 | 6.933.333,33 | 4.352.640,00 | **56.352.640,00** | × 4 ÷ 28 = 5.942.857,14 | × 12 ÷ 28 = 1.865.417,14 | 36.800.000,00 | 13.600.000,00 |

THR = orang × dasar × faktor ÷ 12; bonus sama dengan faktor bonus; BPJS = orang × (min(dasar; batas Kes) × 4% + dasar × (JHT + JKK + JKM) + min(dasar; batas JP) × 2%). 

### g. Pool, faktor serap, beban pokok (K-29..K-37)
| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap terserap (× faktor serap) | Menganggur | Alokasi posisi palet dingin | Alokasi posisi palet beku | Alokasi area dedicated |
|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | biaya SDM = 22.549.169,07 | × 20% = 4.509.833,81 | 18.039.335,25 | 18.039.335,25 | 0,00 | 15.896.792,22 | 5.462.075,16 | 1.190.301,68 |
| staf operasi | biaya SDM = 31.750.784,00 | × 0% = 0,00 | 31.750.784,00 | 31.750.784,00 | 0,00 | 22.383.778,96 | 7.690.978,24 | 1.676.026,80 |
| penyusutan aset operasi | penyusutan aset PABRIK 28.500.000,00 + hak guna 10.727.910,57 = 39.227.910,57 | × 0% = 0,00 | 39.227.910,57 | 39.227.910,57 | 0,00 | 15.996.275,45 | 18.320.857,35 | 4.910.777,76 |
| listrik fasilitas | 20.000.000 × 1,007012 = 20.140.240,00 | × 50% = 10.070.120,00 | 10.070.120,00 | 10.070.120,00 | 0,00 | 8.212.745,01 | 9.406.222,73 | 2.521.272,26 |
| air dan utilitas | 6.000.000 × 1,007012 = 6.042.072,00 | × 40% = 2.416.828,80 | 3.625.243,20 | 3.625.243,20 | 0,00 | 3.344.350,69 | 1.915.176,20 | 782.545,11 |
| pemeliharaan peralatan | 9.000.000 × 1,007012 = 9.063.108,00 | × 30% = 2.718.932,40 | 6.344.175,60 | 6.344.175,60 | 0,00 | 3.695.735,25 | 4.232.800,23 | 1.134.572,52 |
| pemeliharaan bangunan | 5.000.000 × 1,007012 = 5.035.060,00 | × 0% = 0,00 | 5.035.060,00 | 5.035.060,00 | 0,00 | 2.342.514,55 | 1.615.527,27 | 1.077.018,18 |
| kebersihan dan keamanan | 7.000.000 × 1,007012 = 7.049.084,00 | × 0% = 0,00 | 7.049.084,00 | 7.049.084,00 | 0,00 | 3.279.520,36 | 2.261.738,18 | 1.507.825,45 |
| keselamatan dan mutu | 4.000.000 × 1,007012 = 4.028.048,00 | × 0% = 0,00 | 4.028.048,00 | 4.028.048,00 | 0,00 | 2.229.567,13 | 1.276.784,13 | 521.696,74 |
| asuransi operasi | 3.000.000 × 1,007012 = 3.021.036,00 | × 0% = 0,00 | 3.021.036,00 | 3.021.036,00 | 0,00 | 1.231.911,75 | 1.410.933,41 | 378.190,84 |

**Beban kapasitas menganggur** = **0,00**. Bagian mengikuti kegiatan (K-29a): listrik fasilitas 5.000 × 3.982,56 × 1,007012 = 20.052.428,55; air dan utilitas 100 × 58.680,00 × 1,007012 = 5.909.146,42; pemeliharaan peralatan 0.

| Tipe | Bahan | Upah langsung (SDM LANGSUNG × porsi jam orang) | Energi | Overhead alokasi | Overhead mengikuti kegiatan | Overhead tipe | Beban pokok tipe |
|---|---|---|---|---|---|---|---|
| posisi palet dingin | 9.875.400,86 | 161.039.424,00 × 3.248,00 ÷ 4.607,20 = 113.530.137,43 | 73.592.436,96 | 78.613.191,38 | 11.447.712,42 | 90.060.903,79 | **287.058.879,04** |
| posisi palet beku | 11.310.496,06 | 161.039.424,00 × 1.116,00 ÷ 4.607,20 = 39.008.507,81 | 84.286.904,40 | 53.593.092,90 | 11.238.253,92 | 64.831.346,82 | **199.437.255,09** |
| area dedicated | 3.466.119,76 | 161.039.424,00 × 243,20 ÷ 4.607,20 = 8.500.778,76 | 22.959.873,60 | 15.700.227,35 | 3.275.608,63 | 18.975.835,99 | **53.902.608,11** |

| Lini layanan | Bahan | Energi | Beban pokok layanan |
|---|---|---|---|
| handling masuk | 44.739.185,96 | 0,00 | **44.739.185,96** |
| handling keluar | 0,00 | 0,00 | **0,00** |
| blasting | 0,00 | 46.965.025,66 | **46.965.025,66** |
| jasa tambahan | 0,00 | 0,00 | **0,00** |

**Beban pokok penjualan** = 540.398.742,23 + 91.704.211,62 + 0,00 = **632.102.953,85**. **Laba kotor** = **304.107.903,35**.

### h. Beban penjualan, beban umum, lain-lain, keuangan (K-40..K-45, K-100)
Pengiriman = 30.632,00 × 150 + 20.448,00 × 250 = 9.706.800,00. Komisi = 360.368.224,00 × 2% = 7.207.364,48. Promosi = 6.000.000 × 1,007012 = 6.042.072,00. Listing 0,00. Beban penjualan khusus 5.500.000,00. SDM JUAL 23.813.088,00. Penyusutan JUAL 2.000.000,00.

| Pelanggan | Dasar tagihan (neto − diperhitungkan) | Piutang (K-90) | Cadangan |
|---|---|---|---|
| pelanggan kontrak | 456.903.499,20 − 0 = 456.903.499,20 | × (1 + 1 × 0,11) × 30 ÷ 28 = 543.388.804,41 | × 1% = 5.433.888,04 |
| pelanggan spot | 360.368.224,00 − 0 = 360.368.224,00 | × (1 + 0,9 × 0,11) × 14 ÷ 28 = 198.022.339,09 | × 3% = 5.940.670,17 |
| pelanggan dedicated | 118.939.134,00 − 30.000.000 = 88.939.134,00 | × (1 + 1 × 0,11) × 20 ÷ 28 = 70.516.027,67 | × 0,5% = 352.580,14 |

Beban kerugian piutang = 11.727.138,36 − 9.837.034,75 = 1.890.103,60. **Beban penjualan** = **56.159.428,08**.

Beban umum tunai = (6.000.000 + 1.500.000 + 10.000.000 + 1.000.000 + 3.000.000) × 1,007012 = 21.650.758,00. SDM UMUM 56.352.640,00. Penyusutan UMUM 1.000.000,00. Imbalan kerja 4.000.000. Amortisasi biaya dibayar di muka 2.750.000,00 (saldo 30.250.000,00 + 0,00 − 2.750.000,00 = 27.500.000,00). Alokasi biaya bersama = 16.000.000 × 0,25 = 4.000.000,00. **Beban umum** = **89.753.398,00**.

Lain-lain = laba pelepasan 0,00 + input lain-lain 1.000.000 + uang jaminan dipotong 0 − beban provisi 0 = **1.000.000,00**. **Laba usaha** = 936.210.857,20 − 632.102.953,85 − 56.159.428,08 − 89.753.398,00 + 1.000.000,00 = **159.195.077,27**.

| Aset | Harga awal | Capex | Pindah dari AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Pelepasan |
|---|---|---|---|---|---|---|---|---|
| bangunan gudang berpendingin | 3.600.000.000 | 0 | 0 | 15.000.000,00 | 3.600.000.000 | 930.000.000,00 | 0 |  |
| mesin pendingin | 1.200.000.000 | 0 | 0 | 9.000.000,00 | 1.200.000.000 | 450.000.000,00 | 0 |  |
| rak dan pendingin baru | 0 | 100.000.000 | 300.000.000 | 4.500.000,00 | 300.000.000 | 4.500.000,00 | 0 |  |
| kendaraan operasional | 240.000.000 | 0 | 0 | 2.000.000,00 | 240.000.000 | 100.000.000,00 | 0 |  |
| peralatan kantor | 36.000.000 | 0 | 0 | 1.000.000,00 | 36.000.000 | 20.000.000,00 | 0 |  |

Sewa: liabilitas awal 0,00 + penambahan 257.469.853,56 + bunga 0,00 − bayar 12.000.000,00 = 245.469.853,56; hak guna akhir 246.741.943,00 (penyusutan 10.727.910,57). **Penyusutan total** = **42.227.910,57**; **EBITDA** = **201.422.987,83**.

Bunga kredit investasi = 1.475.000.000,00 × 0,11 ÷ 12 = 13.520.833,33; bunga rekening koran = 0,00 × 0,14 ÷ 12 = 0,00; bunga sewa 0,00; pendapatan bunga 300.000. **Beban keuangan bersih** = **13.220.833,33**. **Laba sebelum pajak** = **145.974.243,94**.

### i. Pajak (K-80..K-87)
Penghasilan kena pajak kumulatif = 287.733.129,31 (laba sebelum pajak kumulatif + koreksi 2.000.000 × 2). PPh tahun berjalan = × 0,22 = **63.301.288,45**; beban pajak kini bulan ini = **32.554.333,67**. Beban pajak tangguhan = 8.000.000 − 9.500.000 = **-1.500.000,00**. **Laba bersih** = 145.974.243,94 − 32.554.333,67 − (-1.500.000,00) = **114.919.910,27**. OCI = −0 = 0,00; **laba komprehensif** = **114.919.910,27**.

PPN keluaran: dasar = (456.903.499,20 − 0 + 0) × 1 + (360.368.224,00 − 0 + 0) × 0,9 + (118.939.134,00 − 30.000.000 + 0) × 1 = 870.174.034,80; × 0,11 = **95.719.143,83**.

Dasar pembelian non-bahan = beban umum tunai 21.650.758,00 + pool 4–10 tunai 80.340.222,97 + energi langsung 227.804.240,62 + pengiriman 9.706.800,00 + promosi 6.042.072,00 + listing 0,00 + beban penjualan khusus 5.500.000,00 = **351.044.093,59**. PPN masukan = (67.429.164,06 + 351.044.093,59 + 100.000.000,00) × 0,11 × 0,9 = **51.328.852,51**. Setoran = 40.865.255,33. Saldo PPN = 40.865.255,33 + 95.719.143,83 − 51.328.852,51 − 40.865.255,33 = **44.390.291,32**. Utang PPh = 37.746.954,78 + 32.554.333,67 − 8.000.000 − 0 = **62.301.288,45**.

### j. Modal kerja, arus kas, neraca (K-90..K-103)
Utang usaha bahan = 67.429.164,06 × (1 + 0,11 × 0,9) × 25 ÷ 28 = 66.164.867,23. Utang lain-lain = 351.044.093,59 × 1,099 × 20 ÷ 28 = 275.569.613,46. Akrual = (21.650.758,00 + 80.340.222,97 + 227.804.240,62) × 6 ÷ 28 = 70.670.404,63. Liabilitas imbalan kerja = 154.000.000,00 + 4.000.000 − 6.000.000 + 0 = 152.000.000,00. Provisi = 16.000.000,00 + 0 − 0 = 16.000.000,00.

**Aset modal kerja** = piutang 811.927.171,17 − cadangan 11.727.138,36 + persediaan 35.782.927,90 + aset kontrak 49.008.663,13 + biaya dibayar di muka 27.500.000,00 + PPN lebih bayar 0,00 + PPh lebih bayar 0,00 = **912.491.623,84**.

**Liabilitas modal kerja** = utang bahan 66.164.867,23 + utang lain 275.569.613,46 + akrual 70.670.404,63 + THR 123.648.000,00 + gaji 36.291.721,14 + BPJS 6.300.167,31 + bonus 29.648.000,00 + imbalan kerja 152.000.000,00 + utang PPh 62.301.288,45 + utang PPN 44.390.291,32 + provisi 16.000.000,00 + diterima di muka 42.000.000,00 + uang jaminan 105.000.000,00 = **1.029.984.353,55**.

**Arus kas operasi** = laba bersih 114.919.910,27 + penyusutan 42.227.910,57 + beban pajak tangguhan (-1.500.000,00) − laba pelepasan 0,00 − kenaikan aset modal kerja (912.491.623,84 − 832.316.532,33) + kenaikan liabilitas modal kerja (1.029.984.353,55 − 963.918.327,43) − pengukuran kembali 0 = **141.538.755,44**.

**Investasi** = 0,00 − 100.000.000,00 = **-100.000.000,00**. **Pendanaan sebelum rekening koran** = −angsuran 25.000.000 − pokok sewa 12.000.000,00 − dividen 0 = **-37.000.000,00**. Kas sebelum rekening koran = 216.888.725,69 + 141.538.755,44 + -100.000.000,00 + -37.000.000,00 = 221.427.481,13; kas minimum 200.000.000; saldo rekening koran awal 0,00; penarikan (pelunasan) = **0,00**. **Pendanaan** = **-37.000.000,00**; **arus kas bersih** = **4.538.755,44**; **kas akhir** = **221.427.481,13**.

**Jumlah aset** = kas 221.427.481,13 + aset modal kerja 912.491.623,84 + aset tetap neto (5.376.000.000 − 1.504.500.000,00) + AdP 0 + hak guna 246.741.943,00 + aset pajak tangguhan 9.500.000 = **5.261.661.047,97**. **Jumlah liabilitas** = 1.029.984.353,55 + kredit investasi 1.450.000.000,00 + rekening koran 0,00 + liabilitas sewa 245.469.853,56 = **2.725.454.207,11**. **Ekuitas** = modal 2.000.000.000 + saldo laba (421.286.930,59 + 114.919.910,27 − 0 = 536.206.840,86) + akumulasi OCI 0,00 = **2.536.206.840,86**. Selisih aset − liabilitas − ekuitas = 0,00.

## 6. Maret 2027 (31 hari, indeks inflasi 1,01204706, indeks upah 1,04)

### a. Kapasitas, terjual, ditagih (K-20..K-22)
| Tipe | Posisi tersedia | Hari jual | Kapasitas | Permintaan | Terjual | Ditolak | Okupansi | Luas tersedia |
|---|---|---|---|---|---|---|---|---|
| posisi palet dingin | 1200 − 0 = 1200 | 31 − 0 = 31 | 1200 × 31 = 37.200 | 24.000 | 24.000,00 | 0,00 | 64,5161% | 1200 × 1,5 = 1800 |
| posisi palet beku | 800 − 0 = 800 | 31 − 2 = 29 | 800 × 29 = 23.200 | 17.000 | 17.000,00 | 0,00 | 73,2759% | 800 × 1,5 = 1200 |
| area dedicated | 400 − 0 = 400 | 31 − 1 = 30 | 400 × 30 = 12.000 | 8.400 | 8.400,00 | 0,00 | 70% | 400 × 2 = 800 |

Okupansi total = 49.400,00 ÷ 72.400 = **0,682320442**. Faktor serap (K-31) = min(1; 0,682320442 ÷ 0,8) = **0,852900552**.

| Tipe | Pelanggan | Diminta | Terjual | Minimum ditagih | Ditagih |
|---|---|---|---|---|---|
| posisi palet dingin | pelanggan kontrak | 16.000 | 16.000,00 | 0 + 0 × 31 = 0 | max = **16.000,00** |
| posisi palet dingin | pelanggan spot | 8.000 | 8.000,00 | 0 + 0 × 31 = 0 | max = **8.000,00** |
| posisi palet beku | pelanggan kontrak | 12.000 | 12.000,00 | 12.400 + 0 × 29 = 12.400 | max = **12.400,00** |
| posisi palet beku | pelanggan spot | 5.000 | 5.000,00 | 0 + 0 × 29 = 0 | max = **5.000,00** |
| area dedicated | pelanggan dedicated | 8.400 | 8.400,00 | 0 + 300 × 30 = 9.000 | max = **9.000,00** |

### b. Pendapatan penyimpanan (K-10..K-14)
| Tipe | Pelanggan | Tarif efektif | Pendapatan kotor | Potongan | Klaim | Neto |
|---|---|---|---|---|---|---|
| posisi palet dingin | pelanggan kontrak | 9.000 | 16.000,00 × tarif = 144.000.000,00 | × 5% = 7.200.000,00 | (144.000.000,00 − 7.200.000,00) × 0,3% = 410.400,00 | **136.389.600,00** |
| posisi palet dingin | pelanggan spot | 11.000 | 8.000,00 × tarif = 88.000.000,00 | × 0% = 0,00 | (88.000.000,00 − 0,00) × 0,2% = 176.000,00 | **87.824.000,00** |
| posisi palet beku | pelanggan kontrak | 12.000 | 12.400,00 × tarif = 148.800.000,00 | × 4% = 5.952.000,00 | (148.800.000,00 − 5.952.000,00) × 0,4% = 571.392,00 | **142.276.608,00** |
| posisi palet beku | pelanggan spot | 14.500 | 5.000,00 × tarif = 72.500.000,00 | × 0% = 0,00 | (72.500.000,00 − 0,00) × 0,6% = 435.000,00 | **72.065.000,00** |
| area dedicated | pelanggan dedicated | 5.000 + 186.000 ÷ 31 = 11.000,00 | 9.000,00 × tarif = 99.000.000,00 | × 3% = 2.970.000,00 | (99.000.000,00 − 2.970.000,00) × 0,1% = 96.030,00 | **95.933.970,00** |

### c. Layanan tambahan (K-15, K-23)
| Lini | Pelanggan | Volume (terjual × intensitas) | Tarif | Pendapatan |
|---|---|---|---|---|
| handling masuk | pelanggan kontrak | 16.000,00 × 0,1 + 12.000,00 × 0,05 = 2.200,00 | 20.000 | 44.000.000,00 |
| handling masuk | pelanggan spot | 8.000,00 × 0,1 + 5.000,00 × 0,05 = 1.050,00 | 24.000 | 25.200.000,00 |
| handling masuk | pelanggan dedicated | 8.400,00 × 0,04 = 336,00 | 18.000 | 6.048.000,00 |
| handling keluar | pelanggan kontrak | 16.000,00 × 0,1 + 12.000,00 × 0,05 = 2.200,00 | 18.000 | 39.600.000,00 |
| handling keluar | pelanggan spot | 8.000,00 × 0,1 + 5.000,00 × 0,05 = 1.050,00 | 22.000 | 23.100.000,00 |
| handling keluar | pelanggan dedicated | 8.400,00 × 0,04 = 336,00 | 16.000 | 5.376.000,00 |
| blasting | pelanggan kontrak | 12.000,00 × 10 = 120.000,00 | 450 | 54.000.000,00 |
| blasting | pelanggan spot | 5.000,00 × 10 = 50.000,00 | 520 | 26.000.000,00 |
| blasting | pelanggan dedicated | 8.400,00 × 2,8 = 23.520,00 | 400 | 9.408.000,00 |
| jasa tambahan | pelanggan kontrak | 16.000,00 × 0,02 + 12.000,00 × 0,01 = 440,00 | 15.000 | 6.600.000,00 |
| jasa tambahan | pelanggan spot | 8.000,00 × 0,02 + 5.000,00 × 0,01 = 210,00 | 18.000 | 3.780.000,00 |
| jasa tambahan | pelanggan dedicated | 8.400,00 × 0,05 = 420,00 | 14.000 | 5.880.000,00 |

Volume per lini: handling masuk 3.586,00; handling keluar 3.586,00; blasting 193.520,00; jasa tambahan 1.070,00.

| Pelanggan | Neto penyimpanan | Layanan | Pendapatan neto pelanggan (K-16) |
|---|---|---|---|
| pelanggan kontrak | 278.666.208,00 | 144.200.000,00 | **422.866.208,00** |
| pelanggan spot | 159.889.000,00 | 78.080.000,00 | **237.969.000,00** |
| pelanggan dedicated | 95.933.970,00 | 26.712.000,00 | **122.645.970,00** |

**Pendapatan bersih** = 422.866.208,00 + 237.969.000,00 + 122.645.970,00 = **783.481.178,00**.

### d. Pembayaran di muka, uang jaminan, aset kontrak (K-18, K-19, K-19a)
| Pelanggan | Diterima di muka: awal + terima − diperhitungkan = akhir | Uang jaminan: awal + terima − kembali − potong = akhir | Aset kontrak: neto penyimpanan × hari ÷ hari kalender |
|---|---|---|---|
| pelanggan kontrak | 0 + 60.000.000 − 30.000.000 = **30.000.000** | 45.000.000 + 0 − 0 − 0 = **45.000.000** | 278.666.208,00 × 3 ÷ 31 = **26.967.697,55** |
| pelanggan spot | 0 + 0 − 0 = **0** | 30.000.000 + 0 − 0 − 3.000.000 = **27.000.000** | 159.889.000,00 × 0 ÷ 31 = **0,00** |
| pelanggan dedicated | 42.000.000 + 0 − 30.000.000 = **12.000.000** | 30.000.000 + 0 − 0 − 0 = **30.000.000** | 95.933.970,00 × 5 ÷ 31 = **15.473.220,97** |

Yang diperhitungkan = jumlah (penerimaan ÷ masa) untuk penerimaan yang masanya masih berjalan: pelanggan kontrak: 60.000.000 ÷ 2 = 30.000.000; pelanggan spot: 0 = 0; pelanggan dedicated: 90.000.000 ÷ 3 = 30.000.000. Saldo pembuka tidak ikut diperhitungkan.

### e. Jam orang, jam alat, bahan, energi (K-23a..K-28)
| Tipe | Jam orang | Jam alat | Refrigeran (kg) | Biaya refrigeran | Energi langsung |
|---|---|---|---|---|---|
| posisi palet dingin | 24.000,00 × 0,1 = 2.400,00 | 24.000,00 × 0,05 = 1.200,00 | × 0,002 = 48 | 7.362.188,31 | 24.000,00 × 1,5 × 1.500 × 1,01204706 = 54.650.541,24 |
| posisi palet beku | 17.000,00 × 0,06 = 1.020,00 | 17.000,00 × 0,1 = 1.700,00 | × 0,004 = 68 | 10.429.766,77 | 17.000,00 × 3 × 1.500 × 1,01204706 = 77.421.600,09 |
| area dedicated | 8.400,00 × 0,032 = 268,80 | 8.400,00 × 0,0656 = 551,04 | × 0,003 = 25,2 | 3.865.148,86 | 8.400,00 × 2 × 1.500 × 1,01204706 = 25.503.585,91 |

Jumlah jam orang 3.688,80; jumlah jam alat 3.451,04; kebutuhan operator (memo) = 3.688,80 ÷ (8 × 26) = 17,73 orang. Energi blasting = 193.520,00 kg × 0,15 × 1.500 × 1,01204706 = 44.066.553,09. Pembungkus = 3.586,00 palet × 0,25 = 896,5 rol.

| Bahan | Stok awal | Pemakaian | Target stok akhir | Pembelian (satuan) | Pembelian (Rp) | Harga rata-rata | Pemakaian (Rp) | Stok akhir / saldo akhir |
|---|---|---|---|---|---|---|---|---|
| bahan pembungkus | 320,1786 | 896,5 | 896,5 × 10 ÷ 31 = 289,1935 | max(0; 896,5 + 289,1935 − 320,1786) = 865,515 | × 42.000 = 36.351.629,03 | (12.784.050,56 + 36.351.629,03) ÷ (320,1786 + 865,515) = 41.440,4545 | 37.151.367,49 | 289,1935 / **11.984.312,09** |
| refrigeran | 151,2857 | 141,2 | 141,2 × 30 ÷ 31 = 136,6452 | max(0; 141,2 + 136,6452 − 151,2857) = 126,5594 | × 155.000 = 19.616.714,29 | (22.998.877,35 + 19.616.714,29) ÷ (151,2857 + 126,5594) = 153.378,9231 | 21.657.103,94 | 136,6452 / **20.958.487,69** |

### f. SDM (K-50..K-58)
Upah harian = jam orang tipe JAM 2.400,00 × 22.000 × 1,04 = 54.912.000,00. Borongan tipe = 17.000,00 × 900 × 1,04 = 15.912.000,00. Borongan layanan = (3.586,00 × 2.000 + 193.520,00 × 40) × 1,04 = 15.509.312,00. **Upah harian dan borongan** = **86.333.312,00**.

| Kelompok | Dasar upah | Gaji bulanan | Harian/borongan | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.680.000 | 8 × dasar × 1,1 = 41.184.000,00 | 86.333.312,00 | 3.120.000,00 | 3.120.000,00 | 3.946.176,00 | **137.703.488,00** | × 4 ÷ 31 = 16.453.846,71 | × 12 ÷ 31 = 1.527.552,00 | 0,00 | 9.240.000,00 |
| TIDAK_LANGSUNG | 4.264.000 | 4 × dasar × 1,05 = 17.908.800,00 | 0,00 | 1.421.333,33 | 1.421.333,33 | 1.797.702,40 | **22.549.169,07** | × 4 ÷ 31 = 2.310.812,90 | × 12 ÷ 31 = 695.884,80 | 0,00 | 4.209.333,33 |
| STAF_PABRIK | 8.320.000 | 3 × dasar × 1 = 24.960.000,00 | 0,00 | 2.080.000,00 | 2.080.000,00 | 2.630.784,00 | **31.750.784,00** | × 4 ÷ 31 = 3.220.645,16 | × 12 ÷ 31 = 1.018.368,00 | 0,00 | 6.160.000,00 |
| JUAL | 6.240.000 | 3 × dasar × 1 = 18.720.000,00 | 0,00 | 1.560.000,00 | 1.560.000,00 | 1.973.088,00 | **23.813.088,00** | × 4 ÷ 31 = 2.415.483,87 | × 12 ÷ 31 = 763.776,00 | 0,00 | 4.620.000,00 |
| UMUM | 10.400.000 | 4 × dasar × 1 = 41.600.000,00 | 0,00 | 3.466.666,67 | 6.933.333,33 | 4.352.640,00 | **56.352.640,00** | × 4 ÷ 31 = 5.367.741,94 | × 12 ÷ 31 = 1.684.892,90 | 0,00 | 20.533.333,33 |

THR = orang × dasar × faktor ÷ 12; bonus sama dengan faktor bonus; BPJS = orang × (min(dasar; batas Kes) × 4% + dasar × (JHT + JKK + JKM) + min(dasar; batas JP) × 2%). THR dibayar bulan ini: 135.296.000,00 (saldo awal + akrual).

### g. Pool, faktor serap, beban pokok (K-29..K-37)
| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap terserap (× faktor serap) | Menganggur | Alokasi posisi palet dingin | Alokasi posisi palet beku | Alokasi area dedicated |
|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | biaya SDM = 22.549.169,07 | × 20% = 4.509.833,81 | 18.039.335,25 | 15.385.759,00 | 2.653.576,25 | 12.944.432,54 | 5.501.383,83 | 1.449.776,44 |
| staf operasi | biaya SDM = 31.750.784,00 | × 0% = 0,00 | 31.750.784,00 | 27.080.261,22 | 4.670.522,78 | 17.618.907,75 | 7.488.035,79 | 1.973.317,67 |
| penyusutan aset operasi | penyusutan aset PABRIK 28.500.000,00 + hak guna 10.727.910,57 = 39.227.910,57 | × 0% = 0,00 | 39.227.910,57 | 33.457.506,59 | 5.770.403,97 | 11.633.886,57 | 16.481.339,31 | 5.342.280,71 |
| listrik fasilitas | 20.000.000 × 1,01204706 = 20.240.941,20 | × 50% = 10.120.470,60 | 10.120.470,60 | 8.631.754,97 | 1.488.715,63 | 6.520.547,63 | 9.237.442,47 | 2.994.235,47 |
| air dan utilitas | 6.000.000 × 1,01204706 = 6.072.282,36 | × 40% = 2.428.912,94 | 3.643.369,42 | 3.107.431,79 | 535.937,63 | 2.689.722,14 | 1.905.219,85 | 941.402,75 |
| pemeliharaan peralatan | 9.000.000 × 1,01204706 = 9.108.423,54 | × 30% = 2.732.527,06 | 6.375.896,48 | 5.438.005,63 | 937.890,85 | 2.841.067,98 | 4.024.846,30 | 1.304.618,41 |
| pemeliharaan bangunan | 5.000.000 × 1,01204706 = 5.060.235,30 | × 0% = 0,00 | 5.060.235,30 | 4.315.877,48 | 744.357,82 | 2.044.363,02 | 1.362.908,68 | 908.605,79 |
| kebersihan dan keamanan | 7.000.000 × 1,01204706 = 7.084.329,42 | × 0% = 0,00 | 7.084.329,42 | 6.042.228,48 | 1.042.100,94 | 2.862.108,23 | 1.908.072,15 | 1.272.048,10 |
| keselamatan dan mutu | 4.000.000 × 1,01204706 = 4.048.188,24 | × 0% = 0,00 | 4.048.188,24 | 3.452.701,99 | 595.486,25 | 1.677.426,07 | 1.188.176,80 | 587.099,12 |
| asuransi operasi | 3.000.000 × 1,01204706 = 3.036.141,18 | × 0% = 0,00 | 3.036.141,18 | 2.589.526,49 | 446.614,69 | 900.433,43 | 1.275.614,03 | 413.479,03 |

**Beban kapasitas menganggur** = **18.885.606,82**. Bagian mengikuti kegiatan (K-29a): listrik fasilitas 5.000 × 3.451,04 × 1,01204706 = 17.463.074,43; air dan utilitas 100 × 49.400,00 × 1,01204706 = 4.999.512,48; pemeliharaan peralatan 0.

| Tipe | Bahan | Upah langsung (SDM LANGSUNG × porsi jam orang) | Energi | Overhead alokasi | Overhead mengikuti kegiatan | Overhead tipe | Beban pokok tipe |
|---|---|---|---|---|---|---|---|
| posisi palet dingin | 7.362.188,31 | 137.703.488,00 × 2.400,00 ÷ 3.688,80 = 89.592.379,96 | 54.650.541,24 | 61.732.895,35 | 8.501.195,30 | 70.234.090,65 | **221.839.200,16** |
| posisi palet beku | 10.429.766,77 | 137.703.488,00 × 1.020,00 ÷ 3.688,80 = 38.076.761,48 | 77.421.600,09 | 50.373.039,20 | 10.322.880,01 | 60.695.919,22 | **186.624.047,56** |
| area dedicated | 3.865.148,86 | 137.703.488,00 × 268,80 ÷ 3.688,80 = 10.034.346,56 | 25.503.585,91 | 17.186.863,50 | 3.638.511,59 | 20.825.375,09 | **60.228.456,42** |

| Lini layanan | Bahan | Energi | Beban pokok layanan |
|---|---|---|---|
| handling masuk | 37.151.367,49 | 0,00 | **37.151.367,49** |
| handling keluar | 0,00 | 0,00 | **0,00** |
| blasting | 0,00 | 44.066.553,09 | **44.066.553,09** |
| jasa tambahan | 0,00 | 0,00 | **0,00** |

**Beban pokok penjualan** = 468.691.704,14 + 81.217.920,58 + 18.885.606,82 = **568.795.231,54**. **Laba kotor** = **214.685.946,46**.

### h. Beban penjualan, beban umum, lain-lain, keuangan (K-40..K-45, K-100)
Pengiriman = 28.000,00 × 150 + 13.000,00 × 250 = 7.450.000,00. Komisi = 237.969.000,00 × 2% = 4.759.380,00. Promosi = 6.000.000 × 1,01204706 = 6.072.282,36. Listing 3.000.000,00. Beban penjualan khusus 6.500.000,00. SDM JUAL 23.813.088,00. Penyusutan JUAL 0,00.

| Pelanggan | Dasar tagihan (neto − diperhitungkan) | Piutang (K-90) | Cadangan |
|---|---|---|---|
| pelanggan kontrak | 422.866.208,00 − 30.000.000 = 392.866.208,00 | × (1 + 1 × 0,11) × 30 ÷ 31 = 422.014.346,01 | × 1% = 4.220.143,46 |
| pelanggan spot | 237.969.000,00 − 0 = 237.969.000,00 | × (1 + 0,9 × 0,11) × 14 ÷ 31 = 118.109.388,19 | × 3% = 3.543.281,65 |
| pelanggan dedicated | 122.645.970,00 − 30.000.000 = 92.645.970,00 | × (1 + 1 × 0,11) × 20 ÷ 31 = 66.346.468,84 | × 0,5% = 331.732,34 |

Beban kerugian piutang = 8.095.157,45 − 11.727.138,36 = -3.631.980,90. **Beban penjualan** = **47.962.769,46**.

Beban umum tunai = (6.000.000 + 1.500.000 + 10.000.000 + 1.000.000 + 3.000.000) × 1,01204706 = 21.759.011,79. SDM UMUM 56.352.640,00. Penyusutan UMUM 1.000.000,00. Imbalan kerja 4.000.000. Amortisasi biaya dibayar di muka 2.750.000,00 (saldo 27.500.000,00 + 0,00 − 2.750.000,00 = 24.750.000,00). Alokasi biaya bersama = 16.000.000 × 0,25 = 4.000.000,00. **Beban umum** = **89.861.651,79**.

Lain-lain = laba pelepasan 10.000.000,00 + input lain-lain 0 + uang jaminan dipotong 3.000.000 − beban provisi 0 = **13.000.000,00**. **Laba usaha** = 783.481.178,00 − 568.795.231,54 − 47.962.769,46 − 89.861.651,79 + 13.000.000,00 = **89.861.525,21**.

| Aset | Harga awal | Capex | Pindah dari AdP | Penyusutan | Harga akhir | Akumulasi akhir | AdP akhir | Pelepasan |
|---|---|---|---|---|---|---|---|---|
| bangunan gudang berpendingin | 3.600.000.000 | 0 | 0 | 15.000.000,00 | 3.600.000.000 | 945.000.000,00 | 0 |  |
| mesin pendingin | 1.200.000.000 | 0 | 0 | 9.000.000,00 | 1.200.000.000 | 459.000.000,00 | 0 |  |
| rak dan pendingin baru | 300.000.000 | 0 | 0 | 4.500.000,00 | 300.000.000 | 9.000.000,00 | 0 |  |
| kendaraan operasional | 240.000.000 | 0 | 0 | 0,00 | 0 | 0,00 | 0 | hasil 150.000.000 − (240.000.000 − 100.000.000,00) = 10.000.000,00 |
| peralatan kantor | 36.000.000 | 0 | 0 | 1.000.000,00 | 36.000.000 | 21.000.000,00 | 0 |  |

Sewa: liabilitas awal 245.469.853,56 + penambahan 0,00 + bunga 2.454.698,54 − bayar 12.000.000,00 = 235.924.552,10; hak guna akhir 236.014.032,43 (penyusutan 10.727.910,57). **Penyusutan total** = **40.227.910,57**; **EBITDA** = **130.089.435,78**.

Bunga kredit investasi = 1.450.000.000,00 × 0,11 ÷ 12 = 13.291.666,67; bunga rekening koran = 0,00 × 0,14 ÷ 12 = 0,00; bunga sewa 2.454.698,54; pendapatan bunga 300.000. **Beban keuangan bersih** = **15.446.365,20**. **Laba sebelum pajak** = **74.415.160,01**.

### i. Pajak (K-80..K-87)
Penghasilan kena pajak kumulatif = 364.148.289,32 (laba sebelum pajak kumulatif + koreksi 2.000.000 × 3). PPh tahun berjalan = × 0,22 = **80.112.623,65**; beban pajak kini bulan ini = **16.811.335,20**. Beban pajak tangguhan = 9.500.000 − 9.000.000 = **500.000,00**. **Laba bersih** = 74.415.160,01 − 16.811.335,20 − (500.000,00) = **57.103.824,81**. OCI = −5.000.000 = -5.000.000,00; **laba komprehensif** = **52.103.824,81**.

PPN keluaran: dasar = (422.866.208,00 − 30.000.000 + 60.000.000) × 1 + (237.969.000,00 − 0 + 0) × 0,9 + (122.645.970,00 − 30.000.000 + 0) × 1 = 759.684.278,00; × 0,11 = **83.565.270,58**.

Dasar pembelian non-bahan = beban umum tunai 21.759.011,79 + pool 4–10 tunai 77.113.128,15 + energi langsung 201.642.280,33 + pengiriman 7.450.000,00 + promosi 6.072.282,36 + listing 3.000.000,00 + beban penjualan khusus 6.500.000,00 = **323.536.702,62**. PPN masukan = (55.968.343,32 + 323.536.702,62 + 0,00) × 0,11 × 0,9 = **37.570.999,55**. Setoran = 44.390.291,32. Saldo PPN = 44.390.291,32 + 83.565.270,58 − 37.570.999,55 − 44.390.291,32 = **45.994.271,03**. Utang PPh = 62.301.288,45 + 16.811.335,20 − 8.000.000 − 15.000.000 = **56.112.623,65**.

### j. Modal kerja, arus kas, neraca (K-90..K-103)
Utang usaha bahan = 55.968.343,32 × (1 + 0,11 × 0,9) × 25 ÷ 31 = 49.604.201,05. Utang lain-lain = 323.536.702,62 × 1,099 × 20 ÷ 31 = 229.397.958,83. Akrual = (21.759.011,79 + 77.113.128,15 + 201.642.280,33) × 6 ÷ 31 = 58.164.081,34. Liabilitas imbalan kerja = 152.000.000,00 + 4.000.000 − 0 + 5.000.000 = 161.000.000,00. Provisi = 16.000.000,00 + 0 − 2.500.000 = 13.500.000,00.

**Aset modal kerja** = piutang 606.470.203,05 − cadangan 8.095.157,45 + persediaan 32.942.799,78 + aset kontrak 42.440.918,52 + biaya dibayar di muka 24.750.000,00 + PPN lebih bayar 0,00 + PPh lebih bayar 0,00 = **698.508.763,89**.

**Liabilitas modal kerja** = utang bahan 49.604.201,05 + utang lain 229.397.958,83 + akrual 58.164.081,34 + THR 0,00 + gaji 29.768.530,58 + BPJS 5.690.473,70 + bonus 44.762.666,67 + imbalan kerja 161.000.000,00 + utang PPh 56.112.623,65 + utang PPN 45.994.271,03 + provisi 13.500.000,00 + diterima di muka 42.000.000,00 + uang jaminan 102.000.000,00 = **837.994.806,86**.

**Arus kas operasi** = laba bersih 57.103.824,81 + penyusutan 40.227.910,57 + beban pajak tangguhan (500.000,00) − laba pelepasan 10.000.000,00 − kenaikan aset modal kerja (698.508.763,89 − 912.491.623,84) + kenaikan liabilitas modal kerja (837.994.806,86 − 1.029.984.353,55) − pengukuran kembali 5.000.000 = **104.825.048,63**.

**Investasi** = 150.000.000,00 − 0,00 = **150.000.000,00**. **Pendanaan sebelum rekening koran** = −angsuran 25.000.000 − pokok sewa 9.545.301,46 − dividen 300.000.000 = **-334.545.301,46**. Kas sebelum rekening koran = 221.427.481,13 + 104.825.048,63 + 150.000.000,00 + -334.545.301,46 = 141.707.228,29; kas minimum 200.000.000; saldo rekening koran awal 0,00; penarikan (pelunasan) = **58.292.771,71**. **Pendanaan** = **-276.252.529,76**; **arus kas bersih** = **-21.427.481,13**; **kas akhir** = **200.000.000,00**.

**Jumlah aset** = kas 200.000.000,00 + aset modal kerja 698.508.763,89 + aset tetap neto (5.136.000.000 − 1.434.000.000,00) + AdP 0 + hak guna 236.014.032,43 + aset pajak tangguhan 9.000.000 = **4.845.522.796,33**. **Jumlah liabilitas** = 837.994.806,86 + kredit investasi 1.425.000.000,00 + rekening koran 58.292.771,71 + liabilitas sewa 235.924.552,10 = **2.557.212.130,66**. **Ekuitas** = modal 2.000.000.000 + saldo laba (536.206.840,86 + 57.103.824,81 − 300.000.000 = 293.310.665,67) + akumulasi OCI -5.000.000,00 = **2.288.310.665,67**. Selisih aset − liabilitas − ekuitas = 0,00.

## 7. Pemeriksaan silang

Semua identitas di bawah bernilai tepat nol pada pecahan penuh (dijalankan oleh `periksa()` di `hitung.py`): 

- aset - liab - ekuitas: 3 butir, selisih terbesar 0,00
- kas tidak langsung - kas langsung: 3 butir, selisih terbesar 0,00
- kas awal + arus kas bersih - kas akhir: 3 butir, selisih terbesar 0,00
- mutasi bahan bahan pembungkus: 3 butir, selisih terbesar 0,00
- mutasi bahan refrigeran: 3 butir, selisih terbesar 0,00
- biaya bahan tipe+layanan - pemakaian Rp: 3 butir, selisih terbesar 0,00
- mutasi diterima di muka pelanggan kontrak: 3 butir, selisih terbesar 0,00
- mutasi uang jaminan pelanggan kontrak: 3 butir, selisih terbesar 0,00
- aset kontrak pelanggan kontrak: 3 butir, selisih terbesar 0,00
- mutasi diterima di muka pelanggan spot: 3 butir, selisih terbesar 0,00
- mutasi uang jaminan pelanggan spot: 3 butir, selisih terbesar 0,00
- aset kontrak pelanggan spot: 3 butir, selisih terbesar 0,00
- mutasi diterima di muka pelanggan dedicated: 3 butir, selisih terbesar 0,00
- mutasi uang jaminan pelanggan dedicated: 3 butir, selisih terbesar 0,00
- aset kontrak pelanggan dedicated: 3 butir, selisih terbesar 0,00
- pool dasar - (alokasi + menganggur): 3 butir, selisih terbesar 0,00
- gerak - beban langsung gerak: 3 butir, selisih terbesar 0,00
- SDM langsung - upah tipe: 3 butir, selisih terbesar 0,00
- terjual + ditolak - permintaan: 3 butir, selisih terbesar 0,00
- diterima di muka kumulatif pelanggan kontrak: 1 butir, selisih terbesar 0,00
- diterima di muka kumulatif pelanggan spot: 1 butir, selisih terbesar 0,00
- diterima di muka kumulatif pelanggan dedicated: 1 butir, selisih terbesar 0,00

Kas metode langsung (pemeriksaan kedua atas kas akhir):
| Bulan | Kas awal | Penerimaan | Pengeluaran | Kas akhir langsung | Kas akhir tidak langsung |
|---|---|---|---|---|---|
| 2027-01 | 350.000.000,00 | 971.182.154,78 | 1.104.293.429,09 | 216.888.725,69 | 216.888.725,69 |
| 2027-02 | 216.888.725,69 | 911.452.767,34 | 906.914.011,90 | 221.427.481,13 | 221.427.481,13 |
| 2027-03 | 221.427.481,13 | 1.287.663.933,02 | 1.309.091.414,15 | 200.000.000,00 | 200.000.000,00 |

## 8. Ringkasan kunci

| Pos | Januari | Februari | Maret |
|---|---|---|---|
| Pendapatan bersih | 896.082.949 | 936.210.857 | 783.481.178 |
| Beban pokok penjualan | 594.583.402 | 632.102.954 | 568.795.232 |
| Beban penjualan | 55.571.995 | 56.159.428 | 47.962.769 |
| Beban umum | 87.552.000 | 89.753.398 | 89.861.652 |
| Lain-lain | -6.000.000 | 1.000.000 | 13.000.000 |
| Laba usaha | 152.375.552 | 159.195.077 | 89.861.525 |
| Beban keuangan bersih | 14.616.667 | 13.220.833 | 15.446.365 |
| Laba sebelum pajak | 137.758.885 | 145.974.244 | 74.415.160 |
| Laba bersih | 107.011.931 | 114.919.910 | 57.103.825 |
| Kas | 216.888.726 | 221.427.481 | 200.000.000 |
| Aset modal kerja | 832.316.532 | 912.491.624 | 698.508.764 |
| Liabilitas modal kerja | 963.918.327 | 1.029.984.354 | 837.994.807 |
| Jumlah aset | 4.860.205.258 | 5.261.661.048 | 4.845.522.796 |
| Jumlah liabilitas | 2.438.918.327 | 2.725.454.207 | 2.557.212.131 |
| Ekuitas | 2.421.286.931 | 2.536.206.841 | 2.288.310.666 |
| Arus kas operasi | 191.888.726 | 141.538.755 | 104.825.049 |
| Arus kas investasi | -200.000.000 | -100.000.000 | 150.000.000 |
| Arus kas pendanaan | -125.000.000 | -37.000.000 | -276.252.530 |
| Saldo PPN | 40.865.255 | 44.390.291 | 45.994.271 |
| Utang PPh | 37.746.955 | 62.301.288 | 56.112.624 |

## 9. Akun `HPP` di TB (O.2, revisi 11)

Hanya nilai bahan yang dipakai (K-24, K-27), kumulatif sejak Januari; bukan beban pokok penjualan di laporan (K-37).

| Bulan | Refrigeran, semua tipe | Bahan pembungkus, handling masuk | Dipakai bulan ini | Saldo `HPP` | Kontrol: stok pembuka + pembelian kumulatif − `PERS_BAHAN` |
|---|---|---|---|---|---|
| Januari | 23.848.546,54 | 40.903.906,34 | 64.752.452,88 | 64.752.452,88 | 37.800.000,00 + 64.697.419,35 − 37.744.966,48 = 64.752.452,88 |
| Februari | 24.652.016,67 | 44.739.185,96 | 69.391.202,63 | 134.143.655,51 | 37.800.000,00 + 132.126.583,41 − 35.782.927,90 = 134.143.655,51 |
| Maret | 21.657.103,94 | 37.151.367,49 | 58.808.471,44 | 192.952.126,95 | 37.800.000,00 + 188.094.926,73 − 32.942.799,78 = 192.952.126,95 |

Kontrol TB di `tulis.py`: jumlah akun neraca nol; jumlah akun laba rugi = −laba bersih kumulatif + saldo `IDLE`. Keduanya tepat pada pecahan penuh tiap bulan.

Tanda di `kunci.csv`: pos laba rugi positif menurut labelnya (beban positif = beban; `L1.15.LAIN` positif = pendapatan); arus kas bertanda; saldo PPN dan utang PPh positif = kurang bayar. Baris `AKUN:` memakai debit positif dan kredit negatif seperti `tb_awal.csv`; akun laba rugi kumulatif sejak Januari.
