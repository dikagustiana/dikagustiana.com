# KUNCI OPS-54: skenario rekaan jasa inspeksi, survei, pengujian, dan sertifikasi (REKAAN)

Semua angka di berkas ini REKAAN. Dihitung tangan (skrip aritmetika penyusun, pecahan penuh) dari `KEBIJAKAN.md` OPS-54, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Tanda koma adalah desimal, titik pemisah ribuan. Orang, hari-inspektur, dan jam boleh pecahan (K-01). Singkatan lini jasa di tabel: SK = survei kargo, IT = inspeksi teknis dan riksa uji keselamatan kerja, PT = pengujian tanpa rusak, SS = sertifikasi sistem.

## 1. Cerita bisnis

Sebuah perusahaan jasa inspeksi rekaan menjual hari-inspektur di empat lini jasa: **survei kargo** (tugas di pelabuhan atau gudang, sering menunggu; jam tunggu ditagih), **inspeksi teknis dan riksa uji keselamatan kerja** (penugasan satu hari, laporan tebal), **pengujian tanpa rusak** (memakai alat ultrasonik, kalibrator, bahan habis pakai, dan subkontraktor radiografi), dan **sertifikasi sistem** (audit beberapa hari, tanpa alat). Pelanggan masuk lewat dua jenis penugasan: **kontrak kerangka** (pelanggan besar, membayar uang muka kontrak, hari piutang 45) dan **penugasan sekali jalan** (sebagian pelanggan tidak kena PPN, ada komisi perantara, biaya tender, dan pengiriman laporan).

Tenaga langsung 60 orang (60% inspektur lapangan, 40% penyusun laporan dan reviewer) ditambah 2 pekerja harian pengganti inspektur. Sebagian biaya staf tidak langsung dan penyelia dikapitalisasi sebagai aset pengembangan (metode inspeksi baru). Januari: kenaikan upah 6% berlaku, pelanggan kontrak kerangka membayar uang muka besar sehingga seluruh pendapatan kontrak kerangka Januari diakui dari uang muka dan dasar tagihan tinggal penurunan aset kontrak; kas berlebih melunasi rekening koran; peralatan laboratorium baru mulai dibangun. Februari: bulan pendek, utilisasi inspektur di bawah kapasitas normal sehingga timbul beban kapasitas menganggur; sisa uang muka habis diakui; peralatan laboratorium siap pakai, sewa gedung laboratorium dimulai, bonus dibayar, pemegang saham menyetor modal. Maret: uang muka kecil diterima dan habis diakui bulan itu, THR dan dividen dibayar, kendaraan pemasaran lama dilepas, tarif utilitas operasi tidak diisi, dan saldo pajak tangguhan menjadi liabilitas (negatif).

## 2. Angka masukan dalam bahasa biasa

### Kalender (K-05) dan indeks (K-07)
| Bulan | Hari kalender | Libur dan hari tidak bekerja | Hari kerja | Inflasi bulan itu | Indeks inflasi | Kenaikan upah | Indeks upah |
|---|---|---|---|---|---|---|---|
| Januari | 31 | 5 | 26 | 0,4% | 1,004 | 6% | 1,06 |
| Februari | 28 | 4 | 24 | 0,6% | 1,010024 | 0% | 1,06 |
| Maret | 31 | 5 | 26 | 0,5% | 1,01507412 | 0% | 1,06 |

Semua input skenario (L1.17) kosong. Tidak ada valuta asing. Blok K-17 (porsi internal, harga USD) kosong.

### Peran (K-10)
| Peran | Porsi orang LANGSUNG | Pekerja harian | Jam kerja per hari | Hari tidak hadir per orang | Jam lembur terencana |
|---|---|---|---|---|---|
| inspektur lapangan | 60% | 2 | 8 | 2 | 120 |
| penyusun laporan dan reviewer | 40% | 0 | 8 | 1 | 40 |

### Peralatan uji (K-11)
| Peralatan | Unit | Jam operasi per unit per hari | Porsi waktu henti |
|---|---|---|---|
| alat ultrasonik | 5 | 8 | 10% |
| kalibrator | 2 | 6 | 5% |
| alat ukur lapangan | 10 | 8 | 15% |

### Lini jasa (K-12, K-15, K-20, K-22, K-26, K-27, K-29)
| Lini | Hari-inspektur per penugasan | Jam tunggu tertagih per hari | Jam revisi per laporan | Porsi hari perjalanan | Porsi tunggu tidak tertagih | Porsi mutu | Satuan dinas per hari | Biaya dinas per satuan | Porsi dinas ditagihkan | Subkon per hari | Biaya langsung lain | Luas m² |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| survei kargo | 2 | 1,5 | 0 | 5% | 3% | 0% | 1 | 350.000 | 60% | 0 | 0 | 50 |
| inspeksi teknis dan riksa uji keselamatan kerja | 1 | 0 | 1 | 8% | 0% | 2% | 0,5 | 300.000 | 0% | 0 | 0 | 150 |
| pengujian tanpa rusak | 3 | 0 | 2 | 5% | 0% | 3% | 1 | 400.000 | 50% | 250.000 | 0 | 400 |
| sertifikasi sistem | 4 | 0 | 2 | 2% | 0% | 5% | 0,5 | 500.000 | 0% | 0 | Februari 15.000.000 | 100 |

### Jam per lini × peran (K-20) dan jam alat per hari-inspektur (K-22)
| Lini | Peran | Jam lapangan per hari-inspektur | Jam penyusunan per penugasan | Jam review per penugasan |
|---|---|---|---|---|
| SK | inspektur lapangan | 8 | 2 | 0 |
| SK | penyusun laporan dan reviewer | 0 | 4 | 1 |
| IT | inspektur lapangan | 8 | 3 | 0 |
| IT | penyusun laporan dan reviewer | 0 | 6 | 2 |
| PT | inspektur lapangan | 8 | 4 | 1 |
| PT | penyusun laporan dan reviewer | 0 | 8 | 3 |
| SS | inspektur lapangan | 7 | 4 | 0 |
| SS | penyusun laporan dan reviewer | 0 | 12 | 4 |

| Lini | alat ultrasonik | kalibrator | alat ukur lapangan | Bahan per hari-inspektur |
|---|---|---|---|---|
| SK | 0 | 0 | 2 | 0 |
| IT | 0 | 1 | 4 | 0,5 |
| PT | 5 | 0,5 | 0 | 2 |
| SS | 0 | 0 | 0 | 0 |

### Penugasan, tarif, potongan (K-12..K-14)
| Lini | Jenis penugasan | Penugasan diterima Jan / Feb / Mar | Ditolak | Tanpa tagihan (hari-inspektur) | Tarif per hari-inspektur | Tarif tunggu per jam | Diskon kontrak | Potongan keterlambatan |
|---|---|---|---|---|---|---|---|---|
| SK | kontrak kerangka | 70 / 60 / 72 | 0 / 0 / 0 | 0 / 0 / 0 | 3.500.000 | 150.000 | 0% | 0% |
| SK | penugasan sekali jalan | 45 / 38 / 48 | 5 / 3 / 4 | 0 / 0 / 0 | 4.000.000 | 200.000 | 0% | 0% |
| IT | kontrak kerangka | 110 / 95 / 115 | 0 / 0 / 0 | 0 / 0 / 0 | 3.000.000 | 0 | 5% | 2% |
| IT | penugasan sekali jalan | 60 / 50 / 62 | 0 / 0 / 0 | 0 / 0 / 0 | 3.500.000 | 0 | 0% | 0% |
| PT | kontrak kerangka | 30 / 26 / 32 | 0 / 0 / 0 | 6 / 4 / 6 | 4.500.000 | 0 | 0% | 0% |
| PT | penugasan sekali jalan | 15 / 12 / 16 | 1 / 0 / 2 | 0 / 0 / 0 | 5.000.000 | 0 | 0% | 1,5% |
| SS | kontrak kerangka | 8 / 7 / 9 | 0 / 0 / 0 | 0 / 0 / 0 | 6.000.000 | 0 | 3% | 0% |
| SS | penugasan sekali jalan | 5 / 4 / 5 | 0 / 0 / 0 | 0 / 0 / 0 | 7.000.000 | 0 | 0% | 0% |

### Jenis penugasan (K-18, K-19, lapis umum)
| Jenis | Hari belum ditagih | Uang muka kontrak diterima Jan / Feb / Mar | Aset kontrak awal | Liabilitas kontrak awal | Hari piutang | Cadangan | Porsi kena PPN | Komisi | Kirim per hari-inspektur | Listing per bulan | Beban penjualan khusus |
|---|---|---|---|---|---|---|---|---|---|---|---|
| kontrak kerangka | 10 | 1.200.000.000 / 0 / 300.000.000 | 500.000.000 | 400.000.000 | 45 | 1% | 100% | 0% | 0 | 0 | 0 / 0 / 0 |
| penugasan sekali jalan | 5 | 0 / 0 / 0 | 140.000.000 | 0 | 30 | 2% | 90% | 2,5% | 25.000 | 3.000.000 | 8.000.000 / 6.000.000 / 9.000.000 |

Bahan `bahan habis pakai pengujian`: selisih pemakaian 5%, hari stok 15, harga beli 150.000 / 150.000 / 155.000 (tidak diindeks), stok awal 100 satuan × 140.000 = 14.000.000. Hari uang muka dinas 7 (saldo awal 35.000.000). Sisa masa amortisasi saldo pembuka aset pengembangan kosong. Porsi dikapitalisasi 20% / 25% / 20%, masa amortisasi 36 bulan, saldo awal aset pengembangan 180.000.000 (tidak diamortisasi).

### Pool biaya layanan (K-29..K-31)
| No | Pool | Dasar per bulan (harga Des 2026) | Tarif Jan / Feb / Mar | Basis tarif | Porsi variabel | Basis alokasi |
|---|---|---|---|---|---|---|
| 1 | upah tidak langsung | dihitung | - | - | 30% | jam orang |
| 2 | gaji staf penyelia | dihitung | - | - | kosong | jam orang |
| 3 | penyusutan peralatan layanan | dihitung | - | - | kosong | jam alat |
| 4 | pemeliharaan dan kalibrasi peralatan | 30.000.000 | 8.000 / 8.000 / 8.000 | jam alat | 40% | jam alat |
| 5 | kendaraan operasional | 45.000.000 | 5.000 / 5.000 / 5.000 | jam orang | 50% | jam orang |
| 6 | akreditasi dan lisensi layanan | 25.000.000 | - | - | kosong | unit dikerjakan |
| 7 | utilitas operasi | 18.000.000 | 3.000 / 3.000 / 0 | jam alat | 60% | jam alat |
| 8 | asuransi operasi dan tanggung gugat | 20.000.000 | - | - | kosong | jam orang |
| 9 | pelatihan dan sertifikasi personel | 15.000.000 | - | - | kosong | jam orang |
| 10 | pemeliharaan fasilitas operasi | 12.000.000 | - | - | kosong | luas area |

Tarif utilitas operasi dikosongkan di Maret. Utilisasi kapasitas normal 85%. Porsi biaya bersama engine 100%. Tarif jam pekerja harian Rp 45.000 (harga Des 2026).

### SDM (K-50..K-58)
| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Faktor THR | Faktor bonus | Utang THR awal | Utang bonus awal | Utang gaji awal | Utang BPJS awal |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 60 | 7.000.000 | 1.000.000 | 10% | 1 | 0,5 | 360.000.000 | 200.000.000 | 85.000.000 | 20.000.000 |
| TIDAK_LANGSUNG | 8 | 5.500.000 | 500.000 | 5% | 1 | 0,5 | 36.000.000 | 20.000.000 | 7.000.000 | 2.000.000 |
| STAF_PABRIK | 6 | 9.000.000 | 1.000.000 | 0% | 1 | 1 | 45.000.000 | 50.000.000 | 10.000.000 | 2.000.000 |
| JUAL | 6 | 6.000.000 | 1.000.000 | 0% | 1 | 1 | 31.500.000 | 35.000.000 | 7.000.000 | 1.500.000 |
| UMUM | 10 | 10.000.000 | 2.000.000 | 0% | 1 | 1 | 90.000.000 | 100.000.000 | 19.000.000 | 3.000.000 |

THR dibayar bulan 3, bonus bulan 2. BPJS: Kesehatan 4% (batas 12.000.000), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10.000.000). Hari gaji belum dibayar 5, hari BPJS belum disetor 10. Imbalan kerja Rp 9.000.000 per bulan; pesangon Februari Rp 25.000.000; kerugian pengukuran kembali Maret Rp 12.000.000. Saldo awal utang THR = orang × (gaji pokok + tunjangan) × faktor × 9/12; utang bonus = × faktor × 10/12.

### Beban, aset register, sewa, pendanaan, pajak
| Beban umum (dasar, harga Des 2026) | Departemen | Rp per bulan |
|---|---|---|
| L1.10.SEWA_KANTOR_DASAR | keuangan | 18.000.000 |
| L1.10.UTIL_KANTOR_DASAR | SDM dan umum | 5.000.000 |
| L1.10.KOMUNIKASI_DASAR | SDM dan umum | 6.000.000 |
| L1.10.ATK_DASAR | SDM dan umum | 3.000.000 |
| L1.10.PROFESIONAL_DASAR | keuangan | 12.000.000 |
| L1.10.TI_DASAR | keuangan | 8.000.000 |
| L1.10.TI_DASAR | SDM dan umum | 4.000.000 |
| L1.10.BANK_DASAR | keuangan | 1.500.000 |

Biaya bersama grup Rp 20.000.000 × porsi entitas 25%. Promosi dasar Rp 20.000.000. Hari akrual 5; hari utang bahan 30; hari utang lain 20. Uang muka pemasok akhir bulan 15.000.000 / 15.000.000 / 10.000.000. Uang muka pelanggan lapis umum kosong (K-93).

| Aset register | Tujuan | Umur (bulan) | Nilai sisa | Tanggal perolehan | Harga awal | Akumulasi awal | Catatan |
|---|---|---|---|---|---|---|---|
| peralatan uji lama | PABRIK | 96 | 0 | 2023-01 | 4.800.000.000 | 2.400.000.000 | - |
| kendaraan operasi | PABRIK | 60 | 60.000.000 | 2025-01 | 660.000.000 | 240.000.000 | - |
| peralatan laboratorium baru | PABRIK | 60 | 0 | - | 0 | 0 | capex Januari 300.000.000; capex Februari 150.000.000; siap Februari |
| kendaraan pemasaran | JUAL | 96 | 48.000.000 | 2023-01 | 240.000.000 | 96.000.000 | dilepas Maret seharga 150.000.000 |
| peralatan kantor | UMUM | 36 | 0 | 2025-07 | 36.000.000 | 18.000.000 | - |

Sewa `gedung laboratorium` (tujuan PABRIK): mulai Februari, 36 bulan, Rp 30.000.000 per bulan di muka, diskonto 12% per tahun. Biaya dibayar di muka: saldo awal Rp 9.000.000 dengan sisa masa 3 bulan; pembayaran Januari Rp 36.000.000, masa manfaat 12 bulan. Provisi: beban 2.000.000 / 2.000.000 / 10.000.000; pemakaian Februari Rp 4.000.000.

Kredit investasi: saldo awal Rp 3.000.000.000, bunga 10%, angsuran 50.000.000 / 50.000.000 / 50.000.000, tanpa pencairan. Rekening koran: saldo awal Rp 300.000.000, bunga 12%, plafon Rp 1.000.000.000; kas minimum Rp 1.000.000.000. Setoran modal Februari Rp 300.000.000; dividen Maret Rp 400.000.000.

PPN 11%, porsi PPN masukan dapat dikreditkan 90%. PPh badan 22%; koreksi fiskal Rp 4.000.000 per bulan; rugi fiskal awal Rp 50.000.000; PPh 25 Rp 40.000.000 per bulan; PPh 29 Maret Rp 20.000.000. Saldo pajak tangguhan neto akhir bulan 8.000.000 / 5.000.000 / -2.000.000 (pembuka 10.000.000). Pendapatan bunga Rp 1.000.000 per bulan; lain-lain Februari Rp 3.000.000.

### Saldo pembuka 31 Des 2026
| Pos | Rp |
|---|---|
| Kas | 1.800.000.000 |
| Piutang usaha kontrak kerangka | 1.600.000.000 |
| Piutang usaha penugasan sekali jalan | 900.000.000 |
| Cadangan kerugian kontrak kerangka | -16.000.000 |
| Cadangan kerugian penugasan sekali jalan | -18.000.000 |
| Persediaan bahan habis pakai | 14.000.000 |
| Aset kontrak kontrak kerangka | 500.000.000 |
| Aset kontrak penugasan sekali jalan | 140.000.000 |
| Uang muka dinas | 35.000.000 |
| Uang muka pemasok | 12.000.000 |
| Biaya dibayar di muka | 9.000.000 |
| Aset tetap register (harga − akumulasi) | 2.982.000.000 |
| Aset pengembangan | 180.000.000 |
| Pajak tangguhan neto | 10.000.000 |
| **Jumlah aset** | 8.148.000.000 |
| Utang usaha bahan | 60.000.000 |
| Utang lain-lain | 280.000.000 |
| Akrual | 45.000.000 |
| Utang THR | 562.500.000 |
| Utang gaji | 128.000.000 |
| Utang BPJS | 28.500.000 |
| Utang bonus | 405.000.000 |
| Liabilitas imbalan kerja | 300.000.000 |
| Utang PPh badan | 25.000.000 |
| Saldo PPN (kurang bayar) | 120.000.000 |
| Provisi | 15.000.000 |
| Liabilitas kontrak kontrak kerangka | 400.000.000 |
| Kredit investasi | 3.000.000.000 |
| Rekening koran | 300.000.000 |
| **Jumlah liabilitas** | 5.669.000.000 |
| Modal disetor | 2.000.000.000 |
| Saldo laba (penyeimbang) | 479.000.000 |

Aset modal kerja pembuka 3.176.000.000; liabilitas modal kerja pembuka 2.369.000.000. Neraca pembuka seimbang: 8.148.000.000 = 5.669.000.000 + 2.000.000.000 + 479.000.000.

### Parameter jam tetap (K-20)
| Lini | Jam orang per hari-inspektur: inspektur lapangan | penyusun laporan dan reviewer | Porsi revisi = jam revisi ÷ Σ(penyusunan + review) | Porsi tunggu dan perjalanan | Porsi mutu | Jam alat per hari-inspektur |
|---|---|---|---|---|---|---|
| SK | 8 + (2 + 0) ÷ 2 = 9 | 0 + (4 + 1) ÷ 2 = 2,5 | 0 ÷ 7 = 0 | 5% + 3% = 8% | 0% | 2 |
| IT | 8 + (3 + 0) ÷ 1 = 11 | 0 + (6 + 2) ÷ 1 = 8 | 1 ÷ 11 = 0,090909 | 8% + 0% = 8% | 2% | 5 |
| PT | 8 + (4 + 1) ÷ 3 = 9,666667 | 0 + (8 + 3) ÷ 3 = 3,666667 | 2 ÷ 16 = 0,125 | 5% + 0% = 5% | 3% | 5,5 |
| SS | 7 + (4 + 0) ÷ 4 = 8 | 0 + (12 + 4) ÷ 4 = 4 | 2 ÷ 20 = 0,1 | 2% + 0% = 2% | 5% | 0 |

## 3. Hitungan tangan Januari 2027 (2027-01, 31 hari, hari kerja 26, indeks inflasi 1,004, indeks upah 1,06)

### 3.1 Tenaga dan alat (K-10, K-11)
| Peran | Orang bulanan = 60 × porsi | Harian | Hari hadir | Jam tersedia reguler = (orang + harian) × jam × hadir | Jam kapasitas = reguler + lembur | Jam pekerja harian |
|---|---|---|---|---|---|---|
| inspektur lapangan | 36 | 2 | 26 − 2 = 24 | (36 + 2) × 8 × 24 = 7.296 | 7.296 + 120 = 7.416 | 384 |
| penyusun laporan dan reviewer | 24 | 0 | 26 − 1 = 25 | (24 + 0) × 8 × 25 = 4.800 | 4.800 + 40 = 4.840 | 0 |

Jam alat tersedia (memo, K-11): alat ultrasonik 5 × 8 × 26 × 0,9 = 936; kalibrator 2 × 6 × 26 × 0,95 = 296,4; alat ukur lapangan 10 × 8 × 26 × 0,85 = 1.768.

### 3.2 Volume, tarif, pendapatan (K-12..K-16)
| Lini | Jenis | Permintaan = penugasan × hari per penugasan | Ditolak | Volume ditagih | Tanpa tagihan | Harga = tarif + jam tunggu × tarif tunggu | Pendapatan kotor | Diskon | Potongan keterlambatan = (kotor − diskon) × % | Neto |
|---|---|---|---|---|---|---|---|---|---|---|
| SK | kontrak kerangka | 70 × 2 = 140 | 0 × 2 = 0 | 140 | 0 | 3.500.000 + 1,5 × 150.000 = 3.725.000 | 140 × 3.725.000 = 521.500.000,00 | 0,00 | 0 | 521.500.000,00 |
| SK | penugasan sekali jalan | 45 × 2 = 90 | 5 × 2 = 10 | 80 | 0 | 4.000.000 + 1,5 × 200.000 = 4.300.000 | 80 × 4.300.000 = 344.000.000,00 | 0,00 | 0 | 344.000.000,00 |
| IT | kontrak kerangka | 110 × 1 = 110 | 0 × 1 = 0 | 110 | 0 | 3.000.000 + 0 × 0 = 3.000.000 | 110 × 3.000.000 = 330.000.000,00 | 16.500.000,00 | (330.000.000,00 − 16.500.000,00) × 2% = 6.270.000,00 | 307.230.000,00 |
| IT | penugasan sekali jalan | 60 × 1 = 60 | 0 × 1 = 0 | 60 | 0 | 3.500.000 + 0 × 0 = 3.500.000 | 60 × 3.500.000 = 210.000.000,00 | 0,00 | 0 | 210.000.000,00 |
| PT | kontrak kerangka | 30 × 3 = 90 | 0 × 3 = 0 | 90 | 6 | 4.500.000 + 0 × 0 = 4.500.000 | 90 × 4.500.000 = 405.000.000,00 | 0,00 | 0 | 405.000.000,00 |
| PT | penugasan sekali jalan | 15 × 3 = 45 | 1 × 3 = 3 | 42 | 0 | 5.000.000 + 0 × 0 = 5.000.000 | 42 × 5.000.000 = 210.000.000,00 | 0,00 | (210.000.000,00 − 0,00) × 1,5% = 3.150.000,00 | 206.850.000,00 |
| SS | kontrak kerangka | 8 × 4 = 32 | 0 × 4 = 0 | 32 | 0 | 6.000.000 + 0 × 0 = 6.000.000 | 32 × 6.000.000 = 192.000.000,00 | 5.760.000,00 | 0 | 186.240.000,00 |
| SS | penugasan sekali jalan | 5 × 4 = 20 | 0 × 4 = 0 | 20 | 0 | 7.000.000 + 0 × 0 = 7.000.000 | 20 × 7.000.000 = 140.000.000,00 | 0,00 | 0 | 140.000.000,00 |

| Lini | Unit ditagih | Unit tanpa tagihan | Unit dikerjakan | Biaya dinas = unit dikerjakan × satuan × biaya × indeks | Penagihan ulang dinas = biaya dinas × porsi ditagihkan × (unit ditagih ÷ unit dikerjakan) | Subkontraktor = unit × tarif × indeks | Biaya lain |
|---|---|---|---|---|---|---|---|
| SK | 220 | 0 | 220 | 220 × 1 × 350.000 × 1,004 = 77.308.000,00 | 77.308.000,00 × 60% × (220 ÷ 220) = 46.384.800,00 | 220 × 0 × 1,004 = 0,00 | 0 |
| IT | 170 | 0 | 170 | 170 × 0,5 × 300.000 × 1,004 = 25.602.000,00 | 25.602.000,00 × 0% × (170 ÷ 170) = 0,00 | 170 × 0 × 1,004 = 0,00 | 0 |
| PT | 132 | 6 | 138 | 138 × 1 × 400.000 × 1,004 = 55.420.800,00 | 55.420.800,00 × 50% × (132 ÷ 138) = 26.505.600,00 | 138 × 250.000 × 1,004 = 34.638.000,00 | 0 |
| SS | 52 | 0 | 52 | 52 × 0,5 × 500.000 × 1,004 = 13.052.000,00 | 13.052.000,00 × 0% × (52 ÷ 52) = 0,00 | 52 × 0 × 1,004 = 0,00 | 0 |

Pendapatan neto per jenis penugasan: kontrak kerangka 1.419.970.000,00; penugasan sekali jalan 900.850.000,00. Penagihan ulang dinas 72.890.400,00. **Pendapatan bersih = 2.393.710.400,00**.

### 3.3 Aset kontrak, uang muka kontrak, dasar tagihan (K-19)
| Jenis | Aset kontrak = neto × hari belum ditagih ÷ hari kalender | Liabilitas awal + uang muka diterima | Diakui dari uang muka = min(itu; neto) | Liabilitas akhir | Dasar tagihan = neto − kenaikan aset kontrak − diakui | Dasar PPN keluaran = dasar tagihan + uang muka diterima |
|---|---|---|---|---|---|---|
| kontrak kerangka | 1.419.970.000,00 × 10 ÷ 31 = 458.054.838,71 | 400.000.000,00 + 1.200.000.000 = 1.600.000.000,00 | min(1.600.000.000,00; 1.419.970.000,00) = 1.419.970.000,00 | 180.030.000,00 | 1.419.970.000,00 − (458.054.838,71 − 500.000.000,00) − 1.419.970.000,00 = 41.945.161,29 | 41.945.161,29 + 1.200.000.000 = 1.241.945.161,29 |
| penugasan sekali jalan | 900.850.000,00 × 5 ÷ 31 = 145.298.387,10 | 0,00 + 0 = 0,00 | min(0,00; 900.850.000,00) = 0,00 | 0,00 | 900.850.000,00 − (145.298.387,10 − 140.000.000,00) − 0,00 = 895.551.612,90 | 895.551.612,90 + 0 = 895.551.612,90 |

### 3.4 Jam dibutuhkan, utilisasi, jam orang dan jam alat per lini (K-21, K-22)
| Peran | Jam tertagih | Tanpa tagihan | Revisi | Mutu | Tunggu dan perjalanan | Jam dibutuhkan | Utilisasi total = dibutuhkan ÷ reguler |
|---|---|---|---|---|---|---|---|
| inspektur lapangan | 5.542,00 | 58,00 | 378,35 | 98,22 | 383,02 | 6.459,59 | 6.459,59 ÷ 7.296 = 0,88536 |
| penyusun laporan dan reviewer | 2.602,00 | 22,00 | 207,69 | 52,78 | 182,26 | 3.066,73 | 3.066,73 ÷ 4.800 = 0,638901 |

Peran penentu: **inspektur lapangan**, utilisasi 0,885360471. Porsi kapasitas orang terserap = min(1; 9.526,32 ÷ 12.256) = 0,777277771.

| Lini | Jam orang = unit dikerjakan × Σ jam per hari × (1 + revisi + mutu + tunggu) | Jam alat = unit dikerjakan × Σ jam alat × (1 + revisi) |
|---|---|---|
| SK | 220 × 11,5 × 1,08 = 2.732,40 | 220 × 2 × 1 = 440,00 |
| IT | 170 × 19 × 1,190909 = 3.846,64 | 170 × 5 × 1,090909 = 927,27 |
| PT | 138 × 13,333333 × 1,205 = 2.217,20 | 138 × 5,5 × 1,125 = 853,88 |
| SS | 52 × 12 × 1,17 = 730,08 | 52 × 0 × 1,1 = 0,00 |

Jumlah jam orang 9.526,32 (sama dengan jumlah jam dibutuhkan); jumlah jam alat 2.221,15; jumlah unit dikerjakan 580; jumlah luas 700.

### 3.5 Bahan (K-23..K-25)
Pemakaian rencana per lini = unit dikerjakan × bahan per hari × (1 + revisi) × (1 + selisih): IT 170 × 0,5 × 1,090909 × 1,05 = 97,363636; PT 138 × 2 × 1,125 × 1,05 = 326,025.

Target stok = 361,820455 × 15 ÷ 31 = 175,074413. Dibeli = 423,388636 + 175,074413 − 100 = 498,46305. Stok akhir 175,074413. Nilai pembelian = 498,46305 × 150.000 = 74.769.457,48. Harga rata-rata = (14.000.000,00 + 74.769.457,48) ÷ (100 + 498,46305) = 148.329,053063. Nilai dipakai = 423,388636 × 148.329,053063 = 62.800.835,51; saldo akhir 25.968.621,97. Biaya bahan per lini: SK 0,00; IT 14.441.855,98; PT 48.358.979,52; SS 0,00.

### 3.6 SDM per kelompok (K-50..K-58)
Upah harian (K-52) = jam pekerja harian 384 × 45.000 × 1,06 = 18.316.800,00.

| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | Upah harian | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = (gaji + harian) × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 8.480.000 | 60 × 8.480.000 × 1,1 = 559.680.000 | 18.316.800,00 | 42.400.000,00 | 21.200.000,00 | 20.352.000 + 18.825.600 + 2.747.520 + 1.526.400 + 10.176.000 = 53.627.520 | 695.224.320,00 | 577.996.800,00 × 5 ÷ 31 = 93.225.290,32 | 53.627.520 × 10 ÷ 31 = 17.299.200,00 |
| TIDAK_LANGSUNG | 6.360.000 | 8 × 6.360.000 × 1,05 = 53.424.000 | 0,00 | 4.240.000,00 | 2.120.000,00 | 2.035.200 + 1.882.560 + 274.752 + 152.640 + 1.017.600 = 5.362.752 | 65.146.752,00 | 53.424.000,00 × 5 ÷ 31 = 8.616.774,19 | 5.362.752 × 10 ÷ 31 = 1.729.920,00 |
| STAF_PABRIK | 10.600.000 | 6 × 10.600.000 × 1 = 63.600.000 | 0,00 | 5.300.000,00 | 5.300.000,00 | 2.544.000 + 2.353.200 + 343.440 + 190.800 + 1.200.000 = 6.631.440 | 80.831.440,00 | 63.600.000,00 × 5 ÷ 31 = 10.258.064,52 | 6.631.440 × 10 ÷ 31 = 2.139.174,19 |
| JUAL | 7.420.000 | 6 × 7.420.000 × 1 = 44.520.000 | 0,00 | 3.710.000,00 | 3.710.000,00 | 1.780.800 + 1.647.240 + 240.408 + 133.560 + 890.400 = 4.692.408 | 56.632.408,00 | 44.520.000,00 × 5 ÷ 31 = 7.180.645,16 | 4.692.408 × 10 ÷ 31 = 1.513.680,00 |
| UMUM | 12.720.000 | 10 × 12.720.000 × 1 = 127.200.000 | 0,00 | 10.600.000,00 | 10.600.000,00 | 4.800.000 + 4.706.400 + 686.880 + 381.600 + 2.000.000 = 12.574.880 | 160.974.880,00 | 127.200.000,00 × 5 ÷ 31 = 20.516.129,03 | 12.574.880 × 10 ÷ 31 = 4.056.412,90 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 360.000.000,00 | 42.400.000,00 | 0,00 | 402.400.000,00 | 200.000.000,00 | 21.200.000,00 | 0,00 | 221.200.000,00 |
| TIDAK_LANGSUNG | 36.000.000,00 | 4.240.000,00 | 0,00 | 40.240.000,00 | 20.000.000,00 | 2.120.000,00 | 0,00 | 22.120.000,00 |
| STAF_PABRIK | 45.000.000,00 | 5.300.000,00 | 0,00 | 50.300.000,00 | 50.000.000,00 | 5.300.000,00 | 0,00 | 55.300.000,00 |
| JUAL | 31.500.000,00 | 3.710.000,00 | 0,00 | 35.210.000,00 | 35.000.000,00 | 3.710.000,00 | 0,00 | 38.710.000,00 |
| UMUM | 90.000.000,00 | 10.600.000,00 | 0,00 | 100.600.000,00 | 100.000.000,00 | 10.600.000,00 | 0,00 | 110.600.000,00 |


### 3.7 Aset pengembangan (K-28)
Dikapitalisasi = (SDM TIDAK_LANGSUNG 65.146.752,00 + STAF_PABRIK 80.831.440,00) × 1 × 20% = 29.195.638,40. Amortisasi = 29.195.638,40 ÷ 36 = 810.989,96 (bagian saldo pembuka 0, sisa masanya kosong). Saldo akhir = 180.000.000,00 + 29.195.638,40 − 810.989,96 = 208.384.648,44.

### 3.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan = (harga − nilai sisa) ÷ umur | Dilepas (harga / akumulasi) | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| peralatan uji lama | 4.800.000.000 | 2.400.000.000,00 | 0 | 0 | (4.800.000.000 − 0) ÷ 96 = 50.000.000,00 | - | 0 | 4.800.000.000 | 2.450.000.000,00 | 0 |
| kendaraan operasi | 660.000.000 | 240.000.000,00 | 0 | 0 | (660.000.000 − 60.000.000) ÷ 60 = 10.000.000,00 | - | 0 | 660.000.000 | 250.000.000,00 | 0 |
| peralatan laboratorium baru | 0 | 0,00 | 300.000.000 | 0 | 0 | - | 0 | 0 | 0,00 | 300.000.000 |
| kendaraan pemasaran | 240.000.000 | 96.000.000,00 | 0 | 0 | (240.000.000 − 48.000.000) ÷ 96 = 2.000.000,00 | - | 0 | 240.000.000 | 98.000.000,00 | 0 |
| peralatan kantor | 36.000.000 | 18.000.000,00 | 0 | 0 | (36.000.000 − 0) ÷ 36 = 1.000.000,00 | - | 0 | 36.000.000 | 19.000.000,00 | 0 |

Sewa belum mulai: aset hak guna dan liabilitas sewa nol.

Biaya dibayar di muka: amortisasi saldo pembuka = min(9.000.000 ÷ 3; sisa 9.000.000) = 3.000.000; amortisasi pembayaran baru = 3.000.000; saldo akhir = 9.000.000 + 36.000.000 − 6.000.000 = 39.000.000.

Penyusutan per tujuan: PABRIK 60.000.000,00 (ke pool 3), JUAL 2.000.000,00, UMUM 1.000.000,00.

### 3.9 Pool, faktor serap, alokasi, upah langsung, beban pokok (K-29..K-37)
Pool 1 = SDM TIDAK_LANGSUNG 65.146.752,00 × (1 − 20%) = 52.117.401,60; pool 2 = SDM STAF_PABRIK 80.831.440,00 × (1 − 20%) = 64.665.152,00; pool 3 = penyusutan PABRIK 60.000.000,00; pool 4–10 = dasar × 1,004.

Bagian mengikuti kegiatan (K-29a): pemeliharaan dan kalibrasi peralatan 8.000 × 2.221,15 × 1,004 = 17.840.258,55; kendaraan operasional 5.000 × 9.526,32 × 1,004 = 47.822.108,15; utilitas operasi 3.000 × 2.221,15 × 1,004 = 6.690.096,95; jumlah 72.352.463,65.

Faktor serap (K-31) = min(1; 0,885360471 ÷ 0,85) = 1.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | SK | IT | PT | SS |
|---|---|---|---|---|---|---|---|---|---|
| upah tidak langsung | 52.117.401,60 | 15.635.220,48 | 36.482.181,12 | 36.482.181,12 | 0,00 | 14.948.652,00 | 21.044.513,38 | 12.130.050,95 | 3.994.185,28 |
| gaji staf penyelia | 64.665.152,00 | 0,00 | 64.665.152,00 | 64.665.152,00 | 0,00 | 18.547.679,35 | 26.111.176,20 | 15.050.473,82 | 4.955.822,63 |
| penyusutan peralatan layanan | 60.000.000,00 | 0,00 | 60.000.000,00 | 60.000.000,00 | 0,00 | 11.885.747,03 | 25.048.475,14 | 23.065.777,83 | 0,00 |
| pemeliharaan dan kalibrasi peralatan | 30.120.000,00 | 12.048.000,00 | 18.072.000,00 | 18.072.000,00 | 0,00 | 5.966.645,01 | 12.574.334,52 | 11.579.020,47 | 0,00 |
| kendaraan operasional | 45.180.000,00 | 22.590.000,00 | 22.590.000,00 | 22.590.000,00 | 0,00 | 12.958.821,36 | 18.243.256,29 | 10.515.407,23 | 3.462.515,12 |
| akreditasi dan lisensi layanan | 25.100.000,00 | 0,00 | 25.100.000,00 | 25.100.000,00 | 0,00 | 9.520.689,66 | 7.356.896,55 | 5.972.068,97 | 2.250.344,83 |
| utilitas operasi | 18.072.000,00 | 10.843.200,00 | 7.228.800,00 | 7.228.800,00 | 0,00 | 3.579.987,01 | 7.544.600,71 | 6.947.412,28 | 0,00 |
| asuransi operasi dan tanggung gugat | 20.080.000,00 | 0,00 | 20.080.000,00 | 20.080.000,00 | 0,00 | 5.759.476,16 | 8.108.113,91 | 4.673.514,33 | 1.538.895,61 |
| pelatihan dan sertifikasi personel | 15.060.000,00 | 0,00 | 15.060.000,00 | 15.060.000,00 | 0,00 | 4.319.607,12 | 6.081.085,43 | 3.505.135,74 | 1.154.171,71 |
| pemeliharaan fasilitas operasi | 12.048.000,00 | 0,00 | 12.048.000,00 | 12.048.000,00 | 0,00 | 860.571,43 | 2.581.714,29 | 6.884.571,43 | 1.721.142,86 |
| **Jumlah** | 342.442.553,60 | 61.116.420,48 | 281.326.133,12 | 281.326.133,12 | 0,00 | 88.347.876,12 | 134.694.166,42 | 100.323.433,04 | 19.077.078,01 |

Porsi basis per lini (SK / IT / PT / SS): jam orang 28,68265% / 40,379053% / 23,274474% / 7,663823%; jam alat 19,809578% / 41,747459% / 38,442963% / 0%; unit dikerjakan 37,931034% / 29,310345% / 23,793103% / 8,965517%; luas 7,142857% / 21,428571% / 57,142857% / 14,285714%. **Beban kapasitas menganggur = 0,00**.

Upah langsung (K-33): SDM LANGSUNG 695.224.320,00 × terserap 0,777277771 = 540.382.409,92 dibagi menurut jam orang; **beban tenaga menganggur** = 695.224.320,00 × (1 − 0,777277771) = **154.841.910,08**.

| Lini | Bahan | Upah langsung | Dinas | Subkon + lain | Overhead alokasi | Overhead mengikuti kegiatan | Beban pokok per lini |
|---|---|---|---|---|---|---|---|
| SK | 0,00 | 154.995.996,41 | 77.308.000,00 | 0,00 | 88.347.876,12 | 18.576.008,00 | 339.227.880,53 |
| IT | 14.441.855,98 | 218.201.301,42 | 25.602.000,00 | 0,00 | 134.694.166,42 | 29.550.914,55 | 422.490.238,37 |
| PT | 48.358.979,52 | 125.771.162,07 | 55.420.800,00 | 34.638.000,00 | 100.323.433,04 | 20.560.539,50 | 385.072.914,14 |
| SS | 0,00 | 41.413.950,03 | 13.052.000,00 | 0,00 | 19.077.078,01 | 3.665.001,60 | 77.208.029,64 |

**Beban pokok penjualan = 339.227.880,53 + 422.490.238,37 + 385.072.914,14 + 77.208.029,64 + kapasitas menganggur 0,00 + tenaga menganggur 154.841.910,08 + amortisasi pengembangan 810.989,96 = 1.379.651.962,71**.

### 3.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)
- Pengiriman (K-40) = 202 × 25.000 = 5.050.000,00; komisi (K-41) = 900.850.000,00 × 2,5% = 22.521.250,00; promosi = 20.000.000 × 1,004 = 20.080.000,00; listing 3.000.000; beban penjualan khusus engine 8.000.000.
- Piutang (K-90) per jenis = dasar tagihan × (1 + porsi kena PPN × PPN) × hari piutang ÷ hari kalender: kontrak kerangka 41.945.161,29 × (1 + 100% × 11%) × 45 ÷ 31 = 67.585.832,47; penugasan sekali jalan 895.551.612,90 × (1 + 90% × 11%) × 30 ÷ 31 = 952.462.473,47. Cadangan akhir 19.725.107,79 − awal 34.000.000,00 = beban kerugian piutang -14.274.892,21.
- **Beban penjualan** = 5.050.000,00 + 22.521.250,00 + 20.080.000,00 + 3.000.000 + SDM JUAL 56.632.408,00 + penyusutan JUAL 2.000.000,00 + kerugian piutang -14.274.892,21 + khusus engine 8.000.000 = **103.008.765,79**.
- Beban umum tunai = jumlah dasar 57.500.000 × 1,004 = 57.730.000,00. **Beban umum** = 57.730.000,00 + SDM UMUM 160.974.880,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 9.000.000 + amortisasi dibayar di muka 6.000.000 + biaya bersama 5.000.000 = **239.704.880,00**.
- **Lain-lain** = laba pelepasan register 0,00 + lain-lain 0 − provisi 2.000.000 = **-2.000.000,00**.
- **Laba usaha** = 2.393.710.400,00 − 1.379.651.962,71 − 103.008.765,79 − 239.704.880,00 + -2.000.000,00 = **669.344.791,50**.
- Penyusutan total (K-101) = register 63.000.000,00 + hak guna 0,00 + amortisasi pengembangan 810.989,96 = 63.810.989,96; EBITDA = 733.155.781,45.
- Beban keuangan = bunga kredit investasi 3.000.000.000 × 10% ÷ 12 = 25.000.000,00 + bunga rekening koran 300.000.000,00 × 12% ÷ 12 = 3.000.000,00 + bunga sewa 0,00 − pendapatan bunga 1.000.000 = **27.000.000,00**.
- **Laba sebelum pajak** = 669.344.791,50 − 27.000.000,00 = **642.344.791,50**.
- PPh (K-83): penghasilan kena pajak kumulatif = 642.344.791,50 + koreksi 4.000.000 − rugi fiskal awal 50.000.000 = 596.344.791,50; PPh tahun berjalan = max(0; itu) × 22% = 131.195.854,13; beban pajak kini = 131.195.854,13 − 0,00 = **131.195.854,13**.
- Pajak tangguhan (K-85): beban = 10.000.000 − 8.000.000 = 2.000.000.
- **Laba bersih** = 642.344.791,50 − 131.195.854,13 − 2.000.000 = **509.148.937,37**. Penghasilan komprehensif lain 0; laba komprehensif 509.148.937,37.

### 3.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran = (dasar PPN kontrak kerangka 1.241.945.161,29 × 100% + dasar PPN penugasan sekali jalan 895.551.612,90 × 90% + penagihan ulang dinas 72.890.400,00) × 11% = 233.291.521,42.
- Overhead tunai engine (K-66) = pool 4–10 termasuk bagian bertarif 238.012.463,65 + dinas 171.382.800,00 + subkontraktor 34.638.000,00 + biaya lain 0 = 444.033.263,65.
- Dasar pembelian non-bahan = beban umum tunai 57.730.000,00 + overhead tunai engine 444.033.263,65 + pengiriman 5.050.000,00 + promosi 20.080.000,00 + listing 3.000.000 + khusus engine 8.000.000 = 537.893.263,65.
- PPN masukan = (bahan 74.769.457,48 + non-bahan 537.893.263,65 + capex register 300.000.000) × 11% × 90% = 90.353.609,39. Kapitalisasi pengembangan tidak masuk dasar.
- Setoran = saldo kurang bayar bulan lalu = 120.000.000,00. **Saldo PPN** = 120.000.000,00 + 233.291.521,42 − 90.353.609,39 − 120.000.000,00 = **142.937.912,03**.
- **Utang PPh** = 25.000.000,00 + 131.195.854,13 − PPh 25 40.000.000 − PPh 29 0 = **116.195.854,13**.

### 3.12 Modal kerja (K-90..K-96)
- Utang usaha bahan = 74.769.457,48 × (1 + 11% × 90%) × 30 ÷ 31 = 79.520.935,90. Utang lain-lain = 537.893.263,65 × 1,099 × 20 ÷ 31 = 381.383.675,32. Akrual = (57.730.000,00 + 444.033.263,65) × 5 ÷ 31 = 80.929.558,65.
- Uang muka dinas = 171.382.800,00 × 7 ÷ 31 = 38.699.341,94. Liabilitas imbalan kerja = 300.000.000 + 9.000.000 − 0 + 0 = 309.000.000. Provisi = 15.000.000 + 2.000.000 − 0 = 17.000.000.
- **Aset modal kerja** = piutang 1.020.048.305,93 − cadangan 19.725.107,79 + persediaan 25.968.621,97 + aset kontrak 603.353.225,81 + uang muka dinas 38.699.341,94 + uang muka pemasok 15.000.000 + dibayar di muka 39.000.000 = **1.722.344.387,85**.
- **Liabilitas modal kerja** = utang bahan 79.520.935,90 + utang lain 381.383.675,32 + akrual 80.929.558,65 + THR 628.750.000,00 + gaji 139.796.903,23 + BPJS 26.738.387,10 + bonus 447.930.000,00 + imbalan kerja 309.000.000 + utang PPh 116.195.854,13 + saldo PPN 142.937.912,03 + provisi 17.000.000 + liabilitas kontrak 180.030.000,00 = **2.550.213.226,36**.

### 3.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 509.148.937,37 + penyusutan 63.810.989,96 + beban pajak tangguhan 2.000.000 − laba pelepasan 0,00 − kenaikan aset modal kerja (1.722.344.387,85 − 3.176.000.000,00) + kenaikan liabilitas modal kerja (2.550.213.226,36 − 2.369.000.000,00) − pengukuran kembali nonkas 0 = **2.209.828.765,83**.
- **Investasi** = hasil pelepasan 0 − capex 300.000.000 − kapitalisasi pengembangan 29.195.638,40 = **-329.195.638,40**.
- **Pendanaan sebelum rekening koran** = pencairan 0 − angsuran 50.000.000 − pokok sewa 0,00 + setoran modal 0 − dividen 0 = **-50.000.000,00**.
- Kas sebelum rekening koran = 1.800.000.000,00 + 2.209.828.765,83 + -329.195.638,40 + -50.000.000,00 = 3.630.633.127,43; di atas kas minimum 1.000.000.000: kelebihan 2.630.633.127,43, saldo rekening koran 300.000.000,00; dilunasi 300.000.000,00. Saldo rekening koran akhir 0,00.
- **Pendanaan** = -350.000.000,00; arus kas bersih = 1.530.633.127,43; **kas akhir = 3.330.633.127,43**. Uji kas metode langsung: penerimaan 3.924.630.389,68 − pengeluaran 2.393.997.262,25 memberi kas akhir 3.330.633.127,43 (selisih 0,00).

### 3.14 Neraca (K-102)
- **Jumlah aset** = kas 3.330.633.127,43 + aset modal kerja 1.722.344.387,85 + aset tetap register (5.736.000.000 − 2.817.000.000,00) + AdP 300.000.000 + hak guna 0,00 + aset pengembangan 208.384.648,44 + pajak tangguhan 8.000.000 = **8.488.362.163,72**.
- **Jumlah liabilitas** = liabilitas modal kerja 2.550.213.226,36 + kredit investasi 2.950.000.000 + rekening koran 0,00 + liabilitas sewa 0,00 = **5.500.213.226,36**.
- **Ekuitas** = modal 2.000.000.000 + saldo laba (479.000.000,00 + 509.148.937,37 − 0 = 988.148.937,37) + akumulasi OCI 0 = **2.988.148.937,37**. Aset − liabilitas − ekuitas = 0,00.

## 4. Hitungan tangan Februari 2027 (2027-02, 28 hari, hari kerja 24, indeks inflasi 1,010024, indeks upah 1,06)

### 4.1 Tenaga dan alat (K-10, K-11)
| Peran | Orang bulanan = 60 × porsi | Harian | Hari hadir | Jam tersedia reguler = (orang + harian) × jam × hadir | Jam kapasitas = reguler + lembur | Jam pekerja harian |
|---|---|---|---|---|---|---|
| inspektur lapangan | 36 | 2 | 24 − 2 = 22 | (36 + 2) × 8 × 22 = 6.688 | 6.688 + 120 = 6.808 | 352 |
| penyusun laporan dan reviewer | 24 | 0 | 24 − 1 = 23 | (24 + 0) × 8 × 23 = 4.416 | 4.416 + 40 = 4.456 | 0 |

Jam alat tersedia (memo, K-11): alat ultrasonik 5 × 8 × 24 × 0,9 = 864; kalibrator 2 × 6 × 24 × 0,95 = 273,6; alat ukur lapangan 10 × 8 × 24 × 0,85 = 1.632.

### 4.2 Volume, tarif, pendapatan (K-12..K-16)
| Lini | Jenis | Permintaan = penugasan × hari per penugasan | Ditolak | Volume ditagih | Tanpa tagihan | Harga = tarif + jam tunggu × tarif tunggu | Pendapatan kotor | Diskon | Potongan keterlambatan = (kotor − diskon) × % | Neto |
|---|---|---|---|---|---|---|---|---|---|---|
| SK | kontrak kerangka | 60 × 2 = 120 | 0 × 2 = 0 | 120 | 0 | 3.500.000 + 1,5 × 150.000 = 3.725.000 | 120 × 3.725.000 = 447.000.000,00 | 0,00 | 0 | 447.000.000,00 |
| SK | penugasan sekali jalan | 38 × 2 = 76 | 3 × 2 = 6 | 70 | 0 | 4.000.000 + 1,5 × 200.000 = 4.300.000 | 70 × 4.300.000 = 301.000.000,00 | 0,00 | 0 | 301.000.000,00 |
| IT | kontrak kerangka | 95 × 1 = 95 | 0 × 1 = 0 | 95 | 0 | 3.000.000 + 0 × 0 = 3.000.000 | 95 × 3.000.000 = 285.000.000,00 | 14.250.000,00 | (285.000.000,00 − 14.250.000,00) × 2% = 5.415.000,00 | 265.335.000,00 |
| IT | penugasan sekali jalan | 50 × 1 = 50 | 0 × 1 = 0 | 50 | 0 | 3.500.000 + 0 × 0 = 3.500.000 | 50 × 3.500.000 = 175.000.000,00 | 0,00 | 0 | 175.000.000,00 |
| PT | kontrak kerangka | 26 × 3 = 78 | 0 × 3 = 0 | 78 | 4 | 4.500.000 + 0 × 0 = 4.500.000 | 78 × 4.500.000 = 351.000.000,00 | 0,00 | 0 | 351.000.000,00 |
| PT | penugasan sekali jalan | 12 × 3 = 36 | 0 × 3 = 0 | 36 | 0 | 5.000.000 + 0 × 0 = 5.000.000 | 36 × 5.000.000 = 180.000.000,00 | 0,00 | (180.000.000,00 − 0,00) × 1,5% = 2.700.000,00 | 177.300.000,00 |
| SS | kontrak kerangka | 7 × 4 = 28 | 0 × 4 = 0 | 28 | 0 | 6.000.000 + 0 × 0 = 6.000.000 | 28 × 6.000.000 = 168.000.000,00 | 5.040.000,00 | 0 | 162.960.000,00 |
| SS | penugasan sekali jalan | 4 × 4 = 16 | 0 × 4 = 0 | 16 | 0 | 7.000.000 + 0 × 0 = 7.000.000 | 16 × 7.000.000 = 112.000.000,00 | 0,00 | 0 | 112.000.000,00 |

| Lini | Unit ditagih | Unit tanpa tagihan | Unit dikerjakan | Biaya dinas = unit dikerjakan × satuan × biaya × indeks | Penagihan ulang dinas = biaya dinas × porsi ditagihkan × (unit ditagih ÷ unit dikerjakan) | Subkontraktor = unit × tarif × indeks | Biaya lain |
|---|---|---|---|---|---|---|---|
| SK | 190 | 0 | 190 | 190 × 1 × 350.000 × 1,010024 = 67.166.596,00 | 67.166.596,00 × 60% × (190 ÷ 190) = 40.299.957,60 | 190 × 0 × 1,010024 = 0,00 | 0 |
| IT | 145 | 0 | 145 | 145 × 0,5 × 300.000 × 1,010024 = 21.968.022,00 | 21.968.022,00 × 0% × (145 ÷ 145) = 0,00 | 145 × 0 × 1,010024 = 0,00 | 0 |
| PT | 114 | 4 | 118 | 118 × 1 × 400.000 × 1,010024 = 47.673.132,80 | 47.673.132,80 × 50% × (114 ÷ 118) = 23.028.547,20 | 118 × 250.000 × 1,010024 = 29.795.708,00 | 0 |
| SS | 44 | 0 | 44 | 44 × 0,5 × 500.000 × 1,010024 = 11.110.264,00 | 11.110.264,00 × 0% × (44 ÷ 44) = 0,00 | 44 × 0 × 1,010024 = 0,00 | 15.000.000 |

Pendapatan neto per jenis penugasan: kontrak kerangka 1.226.295.000,00; penugasan sekali jalan 765.300.000,00. Penagihan ulang dinas 63.328.504,80. **Pendapatan bersih = 2.054.923.504,80**.

### 4.3 Aset kontrak, uang muka kontrak, dasar tagihan (K-19)
| Jenis | Aset kontrak = neto × hari belum ditagih ÷ hari kalender | Liabilitas awal + uang muka diterima | Diakui dari uang muka = min(itu; neto) | Liabilitas akhir | Dasar tagihan = neto − kenaikan aset kontrak − diakui | Dasar PPN keluaran = dasar tagihan + uang muka diterima |
|---|---|---|---|---|---|---|
| kontrak kerangka | 1.226.295.000,00 × 10 ÷ 28 = 437.962.500,00 | 180.030.000,00 + 0 = 180.030.000,00 | min(180.030.000,00; 1.226.295.000,00) = 180.030.000,00 | 0,00 | 1.226.295.000,00 − (437.962.500,00 − 458.054.838,71) − 180.030.000,00 = 1.066.357.338,71 | 1.066.357.338,71 + 0 = 1.066.357.338,71 |
| penugasan sekali jalan | 765.300.000,00 × 5 ÷ 28 = 136.660.714,29 | 0,00 + 0 = 0,00 | min(0,00; 765.300.000,00) = 0,00 | 0,00 | 765.300.000,00 − (136.660.714,29 − 145.298.387,10) − 0,00 = 773.937.672,81 | 773.937.672,81 + 0 = 773.937.672,81 |

### 4.4 Jam dibutuhkan, utilisasi, jam orang dan jam alat per lini (K-21, K-22)
| Peran | Jam tertagih | Tanpa tagihan | Revisi | Mutu | Tunggu dan perjalanan | Jam dibutuhkan | Utilisasi total = dibutuhkan ÷ reguler |
|---|---|---|---|---|---|---|---|
| inspektur lapangan | 4.759,00 | 38,67 | 322,78 | 83,72 | 328,47 | 5.532,64 | 5.532,64 ÷ 6.688 = 0,827249 |
| penyusun laporan dan reviewer | 2.229,00 | 14,67 | 177,14 | 44,98 | 155,95 | 2.621,74 | 2.621,74 ÷ 4.416 = 0,593691 |

Peran penentu: **inspektur lapangan**, utilisasi 0,827249302. Porsi kapasitas orang terserap = min(1; 8.154,38 ÷ 11.264) = 0,723932991.

| Lini | Jam orang = unit dikerjakan × Σ jam per hari × (1 + revisi + mutu + tunggu) | Jam alat = unit dikerjakan × Σ jam alat × (1 + revisi) |
|---|---|---|
| SK | 190 × 11,5 × 1,08 = 2.359,80 | 190 × 2 × 1 = 380,00 |
| IT | 145 × 19 × 1,190909 = 3.280,95 | 145 × 5 × 1,090909 = 790,91 |
| PT | 118 × 13,333333 × 1,205 = 1.895,87 | 118 × 5,5 × 1,125 = 730,12 |
| SS | 44 × 12 × 1,17 = 617,76 | 44 × 0 × 1,1 = 0,00 |

Jumlah jam orang 8.154,38 (sama dengan jumlah jam dibutuhkan); jumlah jam alat 1.901,03; jumlah unit dikerjakan 497; jumlah luas 700.

### 4.5 Bahan (K-23..K-25)
Pemakaian rencana per lini = unit dikerjakan × bahan per hari × (1 + revisi) × (1 + selisih): IT 145 × 0,5 × 1,090909 × 1,05 = 83,045455; PT 118 × 2 × 1,125 × 1,05 = 278,775.

Target stok = 441,572727 × 15 ÷ 28 = 236,556818. Dibeli = 361,820455 + 236,556818 − 175,074413 = 423,302859. Stok akhir 236,556818. Nilai pembelian = 423,302859 × 150.000 = 63.495.428,89. Harga rata-rata = (25.968.621,97 + 63.495.428,89) ÷ (175,074413 + 423,302859) = 149.511,111019. Nilai dipakai = 361,820455 × 149.511,111019 = 54.096.178,15; saldo akhir 35.367.872,71. Biaya bahan per lini: SK 0,00; IT 12.416.218,17; PT 41.679.959,97; SS 0,00.

### 4.6 SDM per kelompok (K-50..K-58)
Upah harian (K-52) = jam pekerja harian 352 × 45.000 × 1,06 = 16.790.400,00.

| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | Upah harian | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = (gaji + harian) × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 8.480.000 | 60 × 8.480.000 × 1,1 = 559.680.000 | 16.790.400,00 | 42.400.000,00 | 21.200.000,00 | 20.352.000 + 18.825.600 + 2.747.520 + 1.526.400 + 10.176.000 = 53.627.520 | 693.697.920,00 | 576.470.400,00 × 5 ÷ 28 = 102.941.142,86 | 53.627.520 × 10 ÷ 28 = 19.152.685,71 |
| TIDAK_LANGSUNG | 6.360.000 | 8 × 6.360.000 × 1,05 = 53.424.000 | 0,00 | 4.240.000,00 | 2.120.000,00 | 2.035.200 + 1.882.560 + 274.752 + 152.640 + 1.017.600 = 5.362.752 | 65.146.752,00 | 53.424.000,00 × 5 ÷ 28 = 9.540.000,00 | 5.362.752 × 10 ÷ 28 = 1.915.268,57 |
| STAF_PABRIK | 10.600.000 | 6 × 10.600.000 × 1 = 63.600.000 | 0,00 | 5.300.000,00 | 5.300.000,00 | 2.544.000 + 2.353.200 + 343.440 + 190.800 + 1.200.000 = 6.631.440 | 80.831.440,00 | 63.600.000,00 × 5 ÷ 28 = 11.357.142,86 | 6.631.440 × 10 ÷ 28 = 2.368.371,43 |
| JUAL | 7.420.000 | 6 × 7.420.000 × 1 = 44.520.000 | 0,00 | 3.710.000,00 | 3.710.000,00 | 1.780.800 + 1.647.240 + 240.408 + 133.560 + 890.400 = 4.692.408 | 56.632.408,00 | 44.520.000,00 × 5 ÷ 28 = 7.950.000,00 | 4.692.408 × 10 ÷ 28 = 1.675.860,00 |
| UMUM | 12.720.000 | 10 × 12.720.000 × 1 = 127.200.000 | 0,00 | 10.600.000,00 | 10.600.000,00 | 4.800.000 + 4.706.400 + 686.880 + 381.600 + 2.000.000 = 12.574.880 | 160.974.880,00 | 127.200.000,00 × 5 ÷ 28 = 22.714.285,71 | 12.574.880 × 10 ÷ 28 = 4.491.028,57 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 402.400.000,00 | 42.400.000,00 | 0,00 | 444.800.000,00 | 221.200.000,00 | 21.200.000,00 | 242.400.000,00 | 0,00 |
| TIDAK_LANGSUNG | 40.240.000,00 | 4.240.000,00 | 0,00 | 44.480.000,00 | 22.120.000,00 | 2.120.000,00 | 24.240.000,00 | 0,00 |
| STAF_PABRIK | 50.300.000,00 | 5.300.000,00 | 0,00 | 55.600.000,00 | 55.300.000,00 | 5.300.000,00 | 60.600.000,00 | 0,00 |
| JUAL | 35.210.000,00 | 3.710.000,00 | 0,00 | 38.920.000,00 | 38.710.000,00 | 3.710.000,00 | 42.420.000,00 | 0,00 |
| UMUM | 100.600.000,00 | 10.600.000,00 | 0,00 | 111.200.000,00 | 110.600.000,00 | 10.600.000,00 | 121.200.000,00 | 0,00 |


### 4.7 Aset pengembangan (K-28)
Dikapitalisasi = (SDM TIDAK_LANGSUNG 65.146.752,00 + STAF_PABRIK 80.831.440,00) × 1 × 25% = 36.494.548,00. Amortisasi = 29.195.638,40 ÷ 36 + 36.494.548,00 ÷ 36 = 1.824.727,40 (bagian saldo pembuka 0, sisa masanya kosong). Saldo akhir = 208.384.648,44 + 36.494.548,00 − 1.824.727,40 = 243.054.469,04.

### 4.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan = (harga − nilai sisa) ÷ umur | Dilepas (harga / akumulasi) | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| peralatan uji lama | 4.800.000.000 | 2.450.000.000,00 | 0 | 0 | (4.800.000.000 − 0) ÷ 96 = 50.000.000,00 | - | 0 | 4.800.000.000 | 2.500.000.000,00 | 0 |
| kendaraan operasi | 660.000.000 | 250.000.000,00 | 0 | 0 | (660.000.000 − 60.000.000) ÷ 60 = 10.000.000,00 | - | 0 | 660.000.000 | 260.000.000,00 | 0 |
| peralatan laboratorium baru | 0 | 0,00 | 150.000.000 | 450.000.000 | (450.000.000 − 0) ÷ 60 = 7.500.000,00 | - | 0 | 450.000.000 | 7.500.000,00 | 0 |
| kendaraan pemasaran | 240.000.000 | 98.000.000,00 | 0 | 0 | (240.000.000 − 48.000.000) ÷ 96 = 2.000.000,00 | - | 0 | 240.000.000 | 100.000.000,00 | 0 |
| peralatan kantor | 36.000.000 | 19.000.000,00 | 0 | 0 | (36.000.000 − 0) ÷ 36 = 1.000.000,00 | - | 0 | 36.000.000 | 20.000.000,00 | 0 |

Sewa mulai bulan ini: nilai kini anuitas di muka = 30.000.000 × (1 − (1 + 0,01)^−36) ÷ 0,01 × (1 + 0,01) = 912.257.402,63. Liabilitas akhir = 912.257.402,63 − 30.000.000 = 882.257.402,63; bunga 0. Penyusutan hak guna = 912.257.402,63 ÷ 36 = 25.340.483,41; aset hak guna akhir 886.916.919,22. Porsi pokok 30.000.000,00.

Biaya dibayar di muka: amortisasi saldo pembuka = min(9.000.000 ÷ 3; sisa 6.000.000) = 3.000.000; amortisasi pembayaran baru = 3.000.000; saldo akhir = 39.000.000 + 0 − 6.000.000 = 33.000.000.

Penyusutan per tujuan: PABRIK 92.840.483,41 (ke pool 3), JUAL 2.000.000,00, UMUM 1.000.000,00.

### 4.9 Pool, faktor serap, alokasi, upah langsung, beban pokok (K-29..K-37)
Pool 1 = SDM TIDAK_LANGSUNG 65.146.752,00 × (1 − 25%) = 48.860.064,00; pool 2 = SDM STAF_PABRIK 80.831.440,00 × (1 − 25%) = 60.623.580,00; pool 3 = penyusutan PABRIK 92.840.483,41; pool 4–10 = dasar × 1,010024.

Bagian mengikuti kegiatan (K-29a): pemeliharaan dan kalibrasi peralatan 8.000 × 1.901,03 × 1,010024 = 15.360.720,45; kendaraan operasional 5.000 × 8.154,38 × 1,010024 = 41.180.603,65; utilitas operasi 3.000 × 1.901,03 × 1,010024 = 5.760.270,17; jumlah 62.301.594,27.

Faktor serap (K-31) = min(1; 0,827249302 ÷ 0,85) = 0,973234473.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | SK | IT | PT | SS |
|---|---|---|---|---|---|---|---|---|---|
| upah tidak langsung | 48.860.064,00 | 14.658.019,20 | 34.202.044,80 | 33.286.609,05 | 915.435,75 | 13.874.717,26 | 19.290.752,04 | 11.146.967,52 | 3.632.191,43 |
| gaji staf penyelia | 60.623.580,00 | 0,00 | 60.623.580,00 | 59.000.957,95 | 1.622.622,05 | 17.074.313,42 | 23.739.319,53 | 13.717.527,62 | 4.469.797,38 |
| penyusutan peralatan layanan | 92.840.483,41 | 0,00 | 92.840.483,41 | 90.355.558,96 | 2.484.924,45 | 18.061.281,79 | 37.591.663,05 | 34.702.614,12 | 0,00 |
| pemeliharaan dan kalibrasi peralatan | 30.300.720,00 | 12.120.288,00 | 18.180.432,00 | 17.693.823,16 | 486.608,84 | 5.959.578,68 | 12.403.907,78 | 11.450.624,70 | 0,00 |
| kendaraan operasional | 45.451.080,00 | 22.725.540,00 | 22.725.540,00 | 22.117.278,95 | 608.261,05 | 12.977.083,29 | 18.042.724,13 | 10.425.807,12 | 3.397.204,41 |
| akreditasi dan lisensi layanan | 25.250.600,00 | 0,00 | 25.250.600,00 | 24.574.754,39 | 675.845,61 | 9.394.775,32 | 7.169.696,95 | 5.834.649,94 | 2.175.632,18 |
| utilitas operasi | 18.180.432,00 | 10.908.259,20 | 7.272.172,80 | 7.077.529,26 | 194.643,54 | 3.595.200,97 | 7.482.834,56 | 6.907.752,93 | 0,00 |
| asuransi operasi dan tanggung gugat | 20.200.480,00 | 0,00 | 20.200.480,00 | 19.659.803,51 | 540.676,49 | 5.689.359,27 | 7.910.216,61 | 4.570.839,30 | 1.489.388,33 |
| pelatihan dan sertifikasi personel | 15.150.360,00 | 0,00 | 15.150.360,00 | 14.744.852,63 | 405.507,37 | 4.267.019,45 | 5.932.662,46 | 3.428.129,48 | 1.117.041,25 |
| pemeliharaan fasilitas operasi | 12.120.288,00 | 0,00 | 12.120.288,00 | 11.795.882,11 | 324.405,89 | 842.563,01 | 2.527.689,02 | 6.740.504,06 | 1.685.126,02 |
| **Jumlah** | 368.978.087,41 | 60.412.106,40 | 308.565.981,01 | 300.307.049,98 | 8.258.931,03 | 91.735.892,46 | 142.091.466,14 | 108.925.416,78 | 17.966.380,99 |

Porsi basis per lini (SK / IT / PT / SS): jam orang 28,939044% / 40,235482% / 23,249669% / 7,575805%; jam alat 19,989121% / 41,604151% / 38,406728% / 0%; unit dikerjakan 38,229376% / 29,17505% / 23,742455% / 8,853119%; luas 7,142857% / 21,428571% / 57,142857% / 14,285714%. **Beban kapasitas menganggur = 8.258.931,03**.

Upah langsung (K-33): SDM LANGSUNG 693.697.920,00 × terserap 0,723932991 = 502.190.810,17 dibagi menurut jam orang; **beban tenaga menganggur** = 693.697.920,00 × (1 − 0,723932991) = **191.507.109,83**.

| Lini | Bahan | Upah langsung | Dinas | Subkon + lain | Overhead alokasi | Overhead mengikuti kegiatan | Beban pokok per lini |
|---|---|---|---|---|---|---|---|
| SK | 0,00 | 145.329.221,56 | 67.166.596,00 | 0,00 | 91.735.892,46 | 16.139.173,50 | 320.370.883,51 |
| IT | 12.416.218,17 | 202.058.890,61 | 21.968.022,00 | 0,00 | 142.091.466,14 | 25.356.422,97 | 403.891.019,89 |
| PT | 41.679.959,97 | 116.757.702,70 | 47.673.132,80 | 29.795.708,00 | 108.925.416,78 | 17.686.235,67 | 362.518.155,93 |
| SS | 0,00 | 38.044.995,30 | 11.110.264,00 | 15.000.000,00 | 17.966.380,99 | 3.119.762,13 | 85.241.402,43 |

**Beban pokok penjualan = 320.370.883,51 + 403.891.019,89 + 362.518.155,93 + 85.241.402,43 + kapasitas menganggur 8.258.931,03 + tenaga menganggur 191.507.109,83 + amortisasi pengembangan 1.824.727,40 = 1.373.612.230,02**.

### 4.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)
- Pengiriman (K-40) = 172 × 25.000 = 4.300.000,00; komisi (K-41) = 765.300.000,00 × 2,5% = 19.132.500,00; promosi = 20.000.000 × 1,010024 = 20.200.480,00; listing 3.000.000; beban penjualan khusus engine 6.000.000.
- Piutang (K-90) per jenis = dasar tagihan × (1 + porsi kena PPN × PPN) × hari piutang ÷ hari kalender: kontrak kerangka 1.066.357.338,71 × (1 + 100% × 11%) × 45 ÷ 28 = 1.902.305.323,88; penugasan sekali jalan 773.937.672,81 × (1 + 90% × 11%) × 30 ÷ 28 = 911.311.609,74. Cadangan akhir 37.249.285,43 − awal 19.725.107,79 = beban kerugian piutang 17.524.177,64.
- **Beban penjualan** = 4.300.000,00 + 19.132.500,00 + 20.200.480,00 + 3.000.000 + SDM JUAL 56.632.408,00 + penyusutan JUAL 2.000.000,00 + kerugian piutang 17.524.177,64 + khusus engine 6.000.000 = **128.789.565,64**.
- Beban umum tunai = jumlah dasar 57.500.000 × 1,010024 = 58.076.380,00. **Beban umum** = 58.076.380,00 + SDM UMUM 160.974.880,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 9.000.000 + amortisasi dibayar di muka 6.000.000 + biaya bersama 5.000.000 = **240.051.260,00**.
- **Lain-lain** = laba pelepasan register 0,00 + lain-lain 3.000.000 − provisi 2.000.000 = **1.000.000,00**.
- **Laba usaha** = 2.054.923.504,80 − 1.373.612.230,02 − 128.789.565,64 − 240.051.260,00 + 1.000.000,00 = **313.470.449,14**.
- Penyusutan total (K-101) = register 70.500.000,00 + hak guna 25.340.483,41 + amortisasi pengembangan 1.824.727,40 = 97.665.210,81; EBITDA = 411.135.659,94.
- Beban keuangan = bunga kredit investasi 2.950.000.000 × 10% ÷ 12 = 24.583.333,33 + bunga rekening koran 0,00 × 12% ÷ 12 = 0,00 + bunga sewa 0,00 − pendapatan bunga 1.000.000 = **23.583.333,33**.
- **Laba sebelum pajak** = 313.470.449,14 − 23.583.333,33 = **289.887.115,80**.
- PPh (K-83): penghasilan kena pajak kumulatif = 932.231.907,30 + koreksi 8.000.000 − rugi fiskal awal 50.000.000 = 890.231.907,30; PPh tahun berjalan = max(0; itu) × 22% = 195.851.019,61; beban pajak kini = 195.851.019,61 − 131.195.854,13 = **64.655.165,48**.
- Pajak tangguhan (K-85): beban = 8.000.000 − 5.000.000 = 3.000.000.
- **Laba bersih** = 289.887.115,80 − 64.655.165,48 − 3.000.000 = **222.231.950,33**. Penghasilan komprehensif lain 0; laba komprehensif 222.231.950,33.

### 4.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran = (dasar PPN kontrak kerangka 1.066.357.338,71 × 100% + dasar PPN penugasan sekali jalan 773.937.672,81 × 90% + penagihan ulang dinas 63.328.504,80) × 11% = 200.885.272,39.
- Overhead tunai engine (K-66) = pool 4–10 termasuk bagian bertarif 228.955.554,27 + dinas 147.918.014,80 + subkontraktor 29.795.708,00 + biaya lain 15.000.000 = 421.669.277,07.
- Dasar pembelian non-bahan = beban umum tunai 58.076.380,00 + overhead tunai engine 421.669.277,07 + pengiriman 4.300.000,00 + promosi 20.200.480,00 + listing 3.000.000 + khusus engine 6.000.000 = 513.246.137,07.
- PPN masukan = (bahan 63.495.428,89 + non-bahan 513.246.137,07 + capex register 150.000.000) × 11% × 90% = 71.947.415,03. Kapitalisasi pengembangan tidak masuk dasar.
- Setoran = saldo kurang bayar bulan lalu = 142.937.912,03. **Saldo PPN** = 142.937.912,03 + 200.885.272,39 − 71.947.415,03 − 142.937.912,03 = **128.937.857,36**.
- **Utang PPh** = 116.195.854,13 + 64.655.165,48 − PPh 25 40.000.000 − PPh 29 0 = **140.851.019,61**.

### 4.12 Modal kerja (K-90..K-96)
- Utang usaha bahan = 63.495.428,89 × (1 + 11% × 90%) × 30 ÷ 28 = 74.765.867,51. Utang lain-lain = 513.246.137,07 × 1,099 × 20 ÷ 28 = 402.898.217,60. Akrual = (58.076.380,00 + 421.669.277,07) × 5 ÷ 28 = 85.668.867,33.
- Uang muka dinas = 147.918.014,80 × 7 ÷ 28 = 36.979.503,70. Liabilitas imbalan kerja = 309.000.000 + 9.000.000 − 25.000.000 + 0 = 293.000.000. Provisi = 17.000.000 + 2.000.000 − 4.000.000 = 15.000.000.
- **Aset modal kerja** = piutang 2.813.616.933,61 − cadangan 37.249.285,43 + persediaan 35.367.872,71 + aset kontrak 574.623.214,29 + uang muka dinas 36.979.503,70 + uang muka pemasok 15.000.000 + dibayar di muka 33.000.000 = **3.471.338.238,87**.
- **Liabilitas modal kerja** = utang bahan 74.765.867,51 + utang lain 402.898.217,60 + akrual 85.668.867,33 + THR 695.000.000,00 + gaji 154.502.571,43 + BPJS 29.603.214,29 + bonus 0,00 + imbalan kerja 293.000.000 + utang PPh 140.851.019,61 + saldo PPN 128.937.857,36 + provisi 15.000.000 + liabilitas kontrak 0,00 = **2.020.227.615,13**.

### 4.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 222.231.950,33 + penyusutan 97.665.210,81 + beban pajak tangguhan 3.000.000 − laba pelepasan 0,00 − kenaikan aset modal kerja (3.471.338.238,87 − 1.722.344.387,85) + kenaikan liabilitas modal kerja (2.020.227.615,13 − 2.550.213.226,36) − pengukuran kembali nonkas 0 = **-1.956.082.301,12**.
- **Investasi** = hasil pelepasan 0 − capex 150.000.000 − kapitalisasi pengembangan 36.494.548,00 = **-186.494.548,00**.
- **Pendanaan sebelum rekening koran** = pencairan 0 − angsuran 50.000.000 − pokok sewa 30.000.000,00 + setoran modal 300.000.000 − dividen 0 = **220.000.000,00**.
- Kas sebelum rekening koran = 3.330.633.127,43 + -1.956.082.301,12 + -186.494.548,00 + 220.000.000,00 = 1.408.056.278,32; di atas kas minimum, saldo rekening koran 0,00: tidak ada penarikan atau pelunasan. Saldo rekening koran akhir 0,00.
- **Pendanaan** = 220.000.000,00; arus kas bersih = -1.922.576.849,12; **kas akhir = 1.408.056.278,32**. Uji kas metode langsung: penerimaan 614.940.161,03 − pengeluaran 2.537.517.010,15 memberi kas akhir 1.408.056.278,32 (selisih 0,00).

### 4.14 Neraca (K-102)
- **Jumlah aset** = kas 1.408.056.278,32 + aset modal kerja 3.471.338.238,87 + aset tetap register (6.186.000.000 − 2.887.500.000,00) + AdP 0 + hak guna 886.916.919,22 + aset pengembangan 243.054.469,04 + pajak tangguhan 5.000.000 = **9.312.865.905,45**.
- **Jumlah liabilitas** = liabilitas modal kerja 2.020.227.615,13 + kredit investasi 2.900.000.000 + rekening koran 0,00 + liabilitas sewa 882.257.402,63 = **5.802.485.017,76**.
- **Ekuitas** = modal 2.300.000.000 + saldo laba (988.148.937,37 + 222.231.950,33 − 0 = 1.210.380.887,69) + akumulasi OCI 0 = **3.510.380.887,69**. Aset − liabilitas − ekuitas = 0,00.

## 5. Hitungan tangan Maret 2027 (2027-03, 31 hari, hari kerja 26, indeks inflasi 1,01507412, indeks upah 1,06)

### 5.1 Tenaga dan alat (K-10, K-11)
| Peran | Orang bulanan = 60 × porsi | Harian | Hari hadir | Jam tersedia reguler = (orang + harian) × jam × hadir | Jam kapasitas = reguler + lembur | Jam pekerja harian |
|---|---|---|---|---|---|---|
| inspektur lapangan | 36 | 2 | 26 − 2 = 24 | (36 + 2) × 8 × 24 = 7.296 | 7.296 + 120 = 7.416 | 384 |
| penyusun laporan dan reviewer | 24 | 0 | 26 − 1 = 25 | (24 + 0) × 8 × 25 = 4.800 | 4.800 + 40 = 4.840 | 0 |

Jam alat tersedia (memo, K-11): alat ultrasonik 5 × 8 × 26 × 0,9 = 936; kalibrator 2 × 6 × 26 × 0,95 = 296,4; alat ukur lapangan 10 × 8 × 26 × 0,85 = 1.768.

### 5.2 Volume, tarif, pendapatan (K-12..K-16)
| Lini | Jenis | Permintaan = penugasan × hari per penugasan | Ditolak | Volume ditagih | Tanpa tagihan | Harga = tarif + jam tunggu × tarif tunggu | Pendapatan kotor | Diskon | Potongan keterlambatan = (kotor − diskon) × % | Neto |
|---|---|---|---|---|---|---|---|---|---|---|
| SK | kontrak kerangka | 72 × 2 = 144 | 0 × 2 = 0 | 144 | 0 | 3.500.000 + 1,5 × 150.000 = 3.725.000 | 144 × 3.725.000 = 536.400.000,00 | 0,00 | 0 | 536.400.000,00 |
| SK | penugasan sekali jalan | 48 × 2 = 96 | 4 × 2 = 8 | 88 | 0 | 4.000.000 + 1,5 × 200.000 = 4.300.000 | 88 × 4.300.000 = 378.400.000,00 | 0,00 | 0 | 378.400.000,00 |
| IT | kontrak kerangka | 115 × 1 = 115 | 0 × 1 = 0 | 115 | 0 | 3.000.000 + 0 × 0 = 3.000.000 | 115 × 3.000.000 = 345.000.000,00 | 17.250.000,00 | (345.000.000,00 − 17.250.000,00) × 2% = 6.555.000,00 | 321.195.000,00 |
| IT | penugasan sekali jalan | 62 × 1 = 62 | 0 × 1 = 0 | 62 | 0 | 3.500.000 + 0 × 0 = 3.500.000 | 62 × 3.500.000 = 217.000.000,00 | 0,00 | 0 | 217.000.000,00 |
| PT | kontrak kerangka | 32 × 3 = 96 | 0 × 3 = 0 | 96 | 6 | 4.500.000 + 0 × 0 = 4.500.000 | 96 × 4.500.000 = 432.000.000,00 | 0,00 | 0 | 432.000.000,00 |
| PT | penugasan sekali jalan | 16 × 3 = 48 | 2 × 3 = 6 | 42 | 0 | 5.000.000 + 0 × 0 = 5.000.000 | 42 × 5.000.000 = 210.000.000,00 | 0,00 | (210.000.000,00 − 0,00) × 1,5% = 3.150.000,00 | 206.850.000,00 |
| SS | kontrak kerangka | 9 × 4 = 36 | 0 × 4 = 0 | 36 | 0 | 6.000.000 + 0 × 0 = 6.000.000 | 36 × 6.000.000 = 216.000.000,00 | 6.480.000,00 | 0 | 209.520.000,00 |
| SS | penugasan sekali jalan | 5 × 4 = 20 | 0 × 4 = 0 | 20 | 0 | 7.000.000 + 0 × 0 = 7.000.000 | 20 × 7.000.000 = 140.000.000,00 | 0,00 | 0 | 140.000.000,00 |

| Lini | Unit ditagih | Unit tanpa tagihan | Unit dikerjakan | Biaya dinas = unit dikerjakan × satuan × biaya × indeks | Penagihan ulang dinas = biaya dinas × porsi ditagihkan × (unit ditagih ÷ unit dikerjakan) | Subkontraktor = unit × tarif × indeks | Biaya lain |
|---|---|---|---|---|---|---|---|
| SK | 232 | 0 | 232 | 232 × 1 × 350.000 × 1,01507412 = 82.424.018,54 | 82.424.018,54 × 60% × (232 ÷ 232) = 49.454.411,13 | 232 × 0 × 1,01507412 = 0,00 | 0 |
| IT | 177 | 0 | 177 | 177 × 0,5 × 300.000 × 1,01507412 = 26.950.217,89 | 26.950.217,89 × 0% × (177 ÷ 177) = 0,00 | 177 × 0 × 1,01507412 = 0,00 | 0 |
| PT | 138 | 6 | 144 | 144 × 1 × 400.000 × 1,01507412 = 58.468.269,31 | 58.468.269,31 × 50% × (138 ÷ 144) = 28.016.045,71 | 144 × 250.000 × 1,01507412 = 36.542.668,32 | 0 |
| SS | 56 | 0 | 56 | 56 × 0,5 × 500.000 × 1,01507412 = 14.211.037,68 | 14.211.037,68 × 0% × (56 ÷ 56) = 0,00 | 56 × 0 × 1,01507412 = 0,00 | 0 |

Pendapatan neto per jenis penugasan: kontrak kerangka 1.499.115.000,00; penugasan sekali jalan 942.250.000,00. Penagihan ulang dinas 77.470.456,84. **Pendapatan bersih = 2.518.835.456,84**.

### 5.3 Aset kontrak, uang muka kontrak, dasar tagihan (K-19)
| Jenis | Aset kontrak = neto × hari belum ditagih ÷ hari kalender | Liabilitas awal + uang muka diterima | Diakui dari uang muka = min(itu; neto) | Liabilitas akhir | Dasar tagihan = neto − kenaikan aset kontrak − diakui | Dasar PPN keluaran = dasar tagihan + uang muka diterima |
|---|---|---|---|---|---|---|
| kontrak kerangka | 1.499.115.000,00 × 10 ÷ 31 = 483.585.483,87 | 0,00 + 300.000.000 = 300.000.000,00 | min(300.000.000,00; 1.499.115.000,00) = 300.000.000,00 | 0,00 | 1.499.115.000,00 − (483.585.483,87 − 437.962.500,00) − 300.000.000,00 = 1.153.492.016,13 | 1.153.492.016,13 + 300.000.000 = 1.453.492.016,13 |
| penugasan sekali jalan | 942.250.000,00 × 5 ÷ 31 = 151.975.806,45 | 0,00 + 0 = 0,00 | min(0,00; 942.250.000,00) = 0,00 | 0,00 | 942.250.000,00 − (151.975.806,45 − 136.660.714,29) − 0,00 = 926.934.907,83 | 926.934.907,83 + 0 = 926.934.907,83 |

### 5.4 Jam dibutuhkan, utilisasi, jam orang dan jam alat per lini (K-21, K-22)
| Peran | Jam tertagih | Tanpa tagihan | Revisi | Mutu | Tunggu dan perjalanan | Jam dibutuhkan | Utilisasi total = dibutuhkan ÷ reguler |
|---|---|---|---|---|---|---|---|
| inspektur lapangan | 5.817,00 | 58,00 | 395,80 | 103,10 | 401,36 | 6.775,26 | 6.775,26 ÷ 7.296 = 0,928627 |
| penyusun laporan dan reviewer | 2.726,00 | 22,00 | 217,13 | 55,36 | 190,56 | 3.211,05 | 3.211,05 ÷ 4.800 = 0,668968 |

Peran penentu: **inspektur lapangan**, utilisasi 0,928626645. Porsi kapasitas orang terserap = min(1; 9.986,31 ÷ 12.256) = 0,814809667.

| Lini | Jam orang = unit dikerjakan × Σ jam per hari × (1 + revisi + mutu + tunggu) | Jam alat = unit dikerjakan × Σ jam alat × (1 + revisi) |
|---|---|---|
| SK | 232 × 11,5 × 1,08 = 2.881,44 | 232 × 2 × 1 = 464,00 |
| IT | 177 × 19 × 1,190909 = 4.005,03 | 177 × 5 × 1,090909 = 965,45 |
| PT | 144 × 13,333333 × 1,205 = 2.313,60 | 144 × 5,5 × 1,125 = 891,00 |
| SS | 56 × 12 × 1,17 = 786,24 | 56 × 0 × 1,1 = 0,00 |

Jumlah jam orang 9.986,31 (sama dengan jumlah jam dibutuhkan); jumlah jam alat 2.320,45; jumlah unit dikerjakan 609; jumlah luas 700.

### 5.5 Bahan (K-23..K-25)
Pemakaian rencana per lini = unit dikerjakan × bahan per hari × (1 + revisi) × (1 + selisih): IT 177 × 0,5 × 1,090909 × 1,05 = 101,372727; PT 144 × 2 × 1,125 × 1,05 = 340,2.

Target stok = 441,572727 × 15 ÷ 31 = 213,664223. Dibeli = 441,572727 + 213,664223 − 236,556818 = 418,680132. Stok akhir 213,664223. Nilai pembelian = 418,680132 × 155.000 = 64.895.420,45. Harga rata-rata = (35.367.872,71 + 64.895.420,45) ÷ (236,556818 + 418,680132) = 153.018,374708. Nilai dipakai = 441,572727 × 153.018,374708 = 67.568.741,04; saldo akhir 32.694.552,12. Biaya bahan per lini: SK 0,00; IT 15.511.889,97; PT 52.056.851,08; SS 0,00.

### 5.6 SDM per kelompok (K-50..K-58)
Upah harian (K-52) = jam pekerja harian 384 × 45.000 × 1,06 = 18.316.800,00.

| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | Upah harian | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = (gaji + harian) × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 8.480.000 | 60 × 8.480.000 × 1,1 = 559.680.000 | 18.316.800,00 | 42.400.000,00 | 21.200.000,00 | 20.352.000 + 18.825.600 + 2.747.520 + 1.526.400 + 10.176.000 = 53.627.520 | 695.224.320,00 | 577.996.800,00 × 5 ÷ 31 = 93.225.290,32 | 53.627.520 × 10 ÷ 31 = 17.299.200,00 |
| TIDAK_LANGSUNG | 6.360.000 | 8 × 6.360.000 × 1,05 = 53.424.000 | 0,00 | 4.240.000,00 | 2.120.000,00 | 2.035.200 + 1.882.560 + 274.752 + 152.640 + 1.017.600 = 5.362.752 | 65.146.752,00 | 53.424.000,00 × 5 ÷ 31 = 8.616.774,19 | 5.362.752 × 10 ÷ 31 = 1.729.920,00 |
| STAF_PABRIK | 10.600.000 | 6 × 10.600.000 × 1 = 63.600.000 | 0,00 | 5.300.000,00 | 5.300.000,00 | 2.544.000 + 2.353.200 + 343.440 + 190.800 + 1.200.000 = 6.631.440 | 80.831.440,00 | 63.600.000,00 × 5 ÷ 31 = 10.258.064,52 | 6.631.440 × 10 ÷ 31 = 2.139.174,19 |
| JUAL | 7.420.000 | 6 × 7.420.000 × 1 = 44.520.000 | 0,00 | 3.710.000,00 | 3.710.000,00 | 1.780.800 + 1.647.240 + 240.408 + 133.560 + 890.400 = 4.692.408 | 56.632.408,00 | 44.520.000,00 × 5 ÷ 31 = 7.180.645,16 | 4.692.408 × 10 ÷ 31 = 1.513.680,00 |
| UMUM | 12.720.000 | 10 × 12.720.000 × 1 = 127.200.000 | 0,00 | 10.600.000,00 | 10.600.000,00 | 4.800.000 + 4.706.400 + 686.880 + 381.600 + 2.000.000 = 12.574.880 | 160.974.880,00 | 127.200.000,00 × 5 ÷ 31 = 20.516.129,03 | 12.574.880 × 10 ÷ 31 = 4.056.412,90 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 444.800.000,00 | 42.400.000,00 | 487.200.000,00 | 0,00 | 0,00 | 21.200.000,00 | 0,00 | 21.200.000,00 |
| TIDAK_LANGSUNG | 44.480.000,00 | 4.240.000,00 | 48.720.000,00 | 0,00 | 0,00 | 2.120.000,00 | 0,00 | 2.120.000,00 |
| STAF_PABRIK | 55.600.000,00 | 5.300.000,00 | 60.900.000,00 | 0,00 | 0,00 | 5.300.000,00 | 0,00 | 5.300.000,00 |
| JUAL | 38.920.000,00 | 3.710.000,00 | 42.630.000,00 | 0,00 | 0,00 | 3.710.000,00 | 0,00 | 3.710.000,00 |
| UMUM | 111.200.000,00 | 10.600.000,00 | 121.800.000,00 | 0,00 | 0,00 | 10.600.000,00 | 0,00 | 10.600.000,00 |


### 5.7 Aset pengembangan (K-28)
Dikapitalisasi = (SDM TIDAK_LANGSUNG 65.146.752,00 + STAF_PABRIK 80.831.440,00) × 1 × 20% = 29.195.638,40. Amortisasi = 29.195.638,40 ÷ 36 + 36.494.548,00 ÷ 36 + 29.195.638,40 ÷ 36 = 2.635.717,36 (bagian saldo pembuka 0, sisa masanya kosong). Saldo akhir = 243.054.469,04 + 29.195.638,40 − 2.635.717,36 = 269.614.390,09.

### 5.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan = (harga − nilai sisa) ÷ umur | Dilepas (harga / akumulasi) | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| peralatan uji lama | 4.800.000.000 | 2.500.000.000,00 | 0 | 0 | (4.800.000.000 − 0) ÷ 96 = 50.000.000,00 | - | 0 | 4.800.000.000 | 2.550.000.000,00 | 0 |
| kendaraan operasi | 660.000.000 | 260.000.000,00 | 0 | 0 | (660.000.000 − 60.000.000) ÷ 60 = 10.000.000,00 | - | 0 | 660.000.000 | 270.000.000,00 | 0 |
| peralatan laboratorium baru | 450.000.000 | 7.500.000,00 | 0 | 0 | (450.000.000 − 0) ÷ 60 = 7.500.000,00 | - | 0 | 450.000.000 | 15.000.000,00 | 0 |
| kendaraan pemasaran | 240.000.000 | 100.000.000,00 | 0 | 0 | 0 | 240.000.000 / 100.000.000,00 | 150.000.000 − (240.000.000 − 100.000.000,00) = 10.000.000,00 | 0 | 0,00 | 0 |
| peralatan kantor | 36.000.000 | 20.000.000,00 | 0 | 0 | (36.000.000 − 0) ÷ 36 = 1.000.000,00 | - | 0 | 36.000.000 | 21.000.000,00 | 0 |

Sewa: bunga = 882.257.402,63 × 0,01 = 8.822.574,03; liabilitas akhir = 882.257.402,63 + 8.822.574,03 − 30.000.000 = 861.079.976,66; penyusutan hak guna 25.340.483,41; aset hak guna akhir 861.576.435,82; porsi pokok = 30.000.000 − 8.822.574,03 = 21.177.425,97.

Biaya dibayar di muka: amortisasi saldo pembuka = min(9.000.000 ÷ 3; sisa 3.000.000) = 3.000.000; amortisasi pembayaran baru = 3.000.000; saldo akhir = 33.000.000 + 0 − 6.000.000 = 27.000.000.

Penyusutan per tujuan: PABRIK 92.840.483,41 (ke pool 3), JUAL 0,00, UMUM 1.000.000,00.

### 5.9 Pool, faktor serap, alokasi, upah langsung, beban pokok (K-29..K-37)
Pool 1 = SDM TIDAK_LANGSUNG 65.146.752,00 × (1 − 20%) = 52.117.401,60; pool 2 = SDM STAF_PABRIK 80.831.440,00 × (1 − 20%) = 64.665.152,00; pool 3 = penyusutan PABRIK 92.840.483,41; pool 4–10 = dasar × 1,01507412.

Bagian mengikuti kegiatan (K-29a): pemeliharaan dan kalibrasi peralatan 8.000 × 2.320,45 × 1,01507412 = 18.843.466,85; kendaraan operasional 5.000 × 9.986,31 × 1,01507412 = 50.684.210,33; utilitas operasi 0 × 2.320,45 × 1,01507412 = 0,00; jumlah 69.527.677,18.

Faktor serap (K-31) = min(1; 0,928626645 ÷ 0,85) = 1.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | SK | IT | PT | SS |
|---|---|---|---|---|---|---|---|---|---|
| upah tidak langsung | 52.117.401,60 | 15.635.220,48 | 36.482.181,12 | 36.482.181,12 | 0,00 | 15.037.907,56 | 20.901.781,72 | 12.074.415,20 | 4.103.297,12 |
| gaji staf penyelia | 64.665.152,00 | 0,00 | 64.665.152,00 | 64.665.152,00 | 0,00 | 18.658.424,03 | 25.934.080,56 | 14.981.443,25 | 5.091.204,16 |
| penyusutan peralatan layanan | 92.840.483,41 | 0,00 | 92.840.483,41 | 92.840.483,41 | 0,00 | 18.564.459,44 | 38.627.460,68 | 35.648.563,29 | 0,00 |
| pemeliharaan dan kalibrasi peralatan | 30.452.223,60 | 12.180.889,44 | 18.271.334,16 | 18.271.334,16 | 0,00 | 6.089.251,68 | 12.670.033,87 | 11.692.938,04 | 0,00 |
| kendaraan operasional | 45.678.335,40 | 22.839.167,70 | 22.839.167,70 | 22.839.167,70 | 0,00 | 13.179.985,27 | 18.319.382,14 | 10.582.630,19 | 3.596.337,81 |
| akreditasi dan lisensi layanan | 25.376.853,00 | 0,00 | 25.376.853,00 | 25.376.853,00 | 0,00 | 9.667.372,57 | 7.375.538,56 | 6.000.438,15 | 2.333.503,72 |
| utilitas operasi | 18.271.334,16 | 10.962.800,50 | 7.308.533,66 | 7.308.533,66 | 0,00 | 3.653.551,01 | 7.602.020,32 | 7.015.762,82 | 0,00 |
| asuransi operasi dan tanggung gugat | 20.301.482,40 | 0,00 | 20.301.482,40 | 20.301.482,40 | 0,00 | 5.857.771,23 | 8.141.947,62 | 4.703.391,19 | 1.598.372,36 |
| pelatihan dan sertifikasi personel | 15.226.111,80 | 0,00 | 15.226.111,80 | 15.226.111,80 | 0,00 | 4.393.328,42 | 6.106.460,71 | 3.527.543,40 | 1.198.779,27 |
| pemeliharaan fasilitas operasi | 12.180.889,44 | 0,00 | 12.180.889,44 | 12.180.889,44 | 0,00 | 870.063,53 | 2.610.190,59 | 6.960.508,25 | 1.740.127,06 |
| **Jumlah** | 377.110.266,81 | 61.618.078,12 | 315.492.188,69 | 315.492.188,69 | 0,00 | 95.972.114,76 | 148.288.896,77 | 113.187.633,77 | 19.661.621,50 |

Porsi basis per lini (SK / IT / PT / SS): jam orang 28,853909% / 40,105188% / 23,167723% / 7,873181%; jam alat 19,996082% / 41,606268% / 38,397649% / 0%; unit dikerjakan 38,095238% / 29,064039% / 23,64532% / 9,195402%; luas 7,142857% / 21,428571% / 57,142857% / 14,285714%. **Beban kapasitas menganggur = 0,00**.

Upah langsung (K-33): SDM LANGSUNG 695.224.320,00 × terserap 0,814809667 = 566.475.496,33 dibagi menurut jam orang; **beban tenaga menganggur** = 695.224.320,00 × (1 − 0,814809667) = **128.748.823,67**.

| Lini | Bahan | Upah langsung | Dinas | Subkon + lain | Overhead alokasi | Overhead mengikuti kegiatan | Beban pokok per lini |
|---|---|---|---|---|---|---|---|
| SK | 0,00 | 163.450.323,48 | 82.424.018,54 | 0,00 | 95.972.114,76 | 18.392.331,00 | 360.238.787,78 |
| IT | 15.511.889,97 | 227.186.060,89 | 26.950.217,89 | 0,00 | 148.288.896,77 | 28.167.061,06 | 446.104.126,57 |
| PT | 52.056.851,08 | 131.239.473,46 | 58.468.269,31 | 36.542.668,32 | 113.187.633,77 | 18.977.825,75 | 410.472.721,69 |
| SS | 0,00 | 44.599.638,49 | 14.211.037,68 | 0,00 | 19.661.621,50 | 3.990.459,38 | 82.462.757,05 |

**Beban pokok penjualan = 360.238.787,78 + 446.104.126,57 + 410.472.721,69 + 82.462.757,05 + kapasitas menganggur 0,00 + tenaga menganggur 128.748.823,67 + amortisasi pengembangan 2.635.717,36 = 1.430.662.934,13**.

### 5.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)
- Pengiriman (K-40) = 212 × 25.000 = 5.300.000,00; komisi (K-41) = 942.250.000,00 × 2,5% = 23.556.250,00; promosi = 20.000.000 × 1,01507412 = 20.301.482,40; listing 3.000.000; beban penjualan khusus engine 9.000.000.
- Piutang (K-90) per jenis = dasar tagihan × (1 + porsi kena PPN × PPN) × hari piutang ÷ hari kalender: kontrak kerangka 1.153.492.016,13 × (1 + 100% × 11%) × 45 ÷ 31 = 1.858.610.522,76; penugasan sekali jalan 926.934.907,83 × (1 + 90% × 11%) × 30 ÷ 31 = 985.840.126,17. Cadangan akhir 38.302.907,75 − awal 37.249.285,43 = beban kerugian piutang 1.053.622,32.
- **Beban penjualan** = 5.300.000,00 + 23.556.250,00 + 20.301.482,40 + 3.000.000 + SDM JUAL 56.632.408,00 + penyusutan JUAL 0,00 + kerugian piutang 1.053.622,32 + khusus engine 9.000.000 = **118.843.762,72**.
- Beban umum tunai = jumlah dasar 57.500.000 × 1,01507412 = 58.366.761,90. **Beban umum** = 58.366.761,90 + SDM UMUM 160.974.880,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 9.000.000 + amortisasi dibayar di muka 6.000.000 + biaya bersama 5.000.000 = **240.341.641,90**.
- **Lain-lain** = laba pelepasan register 10.000.000,00 + lain-lain 0 − provisi 10.000.000 = **0,00**.
- **Laba usaha** = 2.518.835.456,84 − 1.430.662.934,13 − 118.843.762,72 − 240.341.641,90 + 0,00 = **728.987.118,09**.
- Penyusutan total (K-101) = register 68.500.000,00 + hak guna 25.340.483,41 + amortisasi pengembangan 2.635.717,36 = 96.476.200,76; EBITDA = 825.463.318,86.
- Beban keuangan = bunga kredit investasi 2.900.000.000 × 10% ÷ 12 = 24.166.666,67 + bunga rekening koran 0,00 × 12% ÷ 12 = 0,00 + bunga sewa 8.822.574,03 − pendapatan bunga 1.000.000 = **31.989.240,69**.
- **Laba sebelum pajak** = 728.987.118,09 − 31.989.240,69 = **696.997.877,40**.
- PPh (K-83): penghasilan kena pajak kumulatif = 1.629.229.784,70 + koreksi 12.000.000 − rugi fiskal awal 50.000.000 = 1.591.229.784,70; PPh tahun berjalan = max(0; itu) × 22% = 350.070.552,63; beban pajak kini = 350.070.552,63 − 195.851.019,61 = **154.219.533,03**.
- Pajak tangguhan (K-85): beban = 5.000.000 − -2.000.000 = 7.000.000.
- **Laba bersih** = 696.997.877,40 − 154.219.533,03 − 7.000.000 = **535.778.344,37**. Penghasilan komprehensif lain -12.000.000; laba komprehensif 523.778.344,37.

### 5.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran = (dasar PPN kontrak kerangka 1.453.492.016,13 × 100% + dasar PPN penugasan sekali jalan 926.934.907,83 × 90% + penagihan ulang dinas 77.470.456,84) × 11% = 260.172.427,90.
- Overhead tunai engine (K-66) = pool 4–10 termasuk bagian bertarif 237.014.906,98 + dinas 182.053.543,42 + subkontraktor 36.542.668,32 + biaya lain 0 = 455.611.118,72.
- Dasar pembelian non-bahan = beban umum tunai 58.366.761,90 + overhead tunai engine 455.611.118,72 + pengiriman 5.300.000,00 + promosi 20.301.482,40 + listing 3.000.000 + khusus engine 9.000.000 = 551.579.363,02.
- PPN masukan = (bahan 64.895.420,45 + non-bahan 551.579.363,02 + capex register 0) × 11% × 90% = 61.031.003,56. Kapitalisasi pengembangan tidak masuk dasar.
- Setoran = saldo kurang bayar bulan lalu = 128.937.857,36. **Saldo PPN** = 128.937.857,36 + 260.172.427,90 − 61.031.003,56 − 128.937.857,36 = **199.141.424,34**.
- **Utang PPh** = 140.851.019,61 + 154.219.533,03 − PPh 25 40.000.000 − PPh 29 20.000.000 = **235.070.552,63**.

### 5.12 Modal kerja (K-90..K-96)
- Utang usaha bahan = 64.895.420,45 × (1 + 11% × 90%) × 30 ÷ 31 = 69.019.419,75. Utang lain-lain = 551.579.363,02 × 1,099 × 20 ÷ 31 = 391.087.561,27. Akrual = (58.366.761,90 + 455.611.118,72) × 5 ÷ 31 = 82.899.658,16.
- Uang muka dinas = 182.053.543,42 × 7 ÷ 31 = 41.108.864,64. Liabilitas imbalan kerja = 293.000.000 + 9.000.000 − 0 + 12.000.000 = 314.000.000. Provisi = 15.000.000 + 10.000.000 − 0 = 25.000.000.
- **Aset modal kerja** = piutang 2.844.450.648,93 − cadangan 38.302.907,75 + persediaan 32.694.552,12 + aset kontrak 635.561.290,32 + uang muka dinas 41.108.864,64 + uang muka pemasok 10.000.000 + dibayar di muka 27.000.000 = **3.552.512.448,27**.
- **Liabilitas modal kerja** = utang bahan 69.019.419,75 + utang lain 391.087.561,27 + akrual 82.899.658,16 + THR 0,00 + gaji 139.796.903,23 + BPJS 26.738.387,10 + bonus 42.930.000,00 + imbalan kerja 314.000.000 + utang PPh 235.070.552,63 + saldo PPN 199.141.424,34 + provisi 25.000.000 + liabilitas kontrak 0,00 = **1.525.683.906,48**.

### 5.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 535.778.344,37 + penyusutan 96.476.200,76 + beban pajak tangguhan 7.000.000 − laba pelepasan 10.000.000,00 − kenaikan aset modal kerja (3.552.512.448,27 − 3.471.338.238,87) + kenaikan liabilitas modal kerja (1.525.683.906,48 − 2.020.227.615,13) − pengukuran kembali nonkas 12.000.000 = **41.536.627,09**.
- **Investasi** = hasil pelepasan 150.000.000 − capex 0 − kapitalisasi pengembangan 29.195.638,40 = **120.804.361,60**.
- **Pendanaan sebelum rekening koran** = pencairan 0 − angsuran 50.000.000 − pokok sewa 21.177.425,97 + setoran modal 0 − dividen 400.000.000 = **-471.177.425,97**.
- Kas sebelum rekening koran = 1.408.056.278,32 + 41.536.627,09 + 120.804.361,60 + -471.177.425,97 = 1.099.219.841,03; di atas kas minimum, saldo rekening koran 0,00: tidak ada penarikan atau pelunasan. Saldo rekening koran akhir 0,00.
- **Pendanaan** = -471.177.425,97; arus kas bersih = -308.836.437,29; **kas akhir = 1.099.219.841,03**. Uji kas metode langsung: penerimaan 2.838.236.093,38 − pengeluaran 3.147.072.530,67 memberi kas akhir 1.099.219.841,03 (selisih 0,00).

### 5.14 Neraca (K-102)
- **Jumlah aset** = kas 1.099.219.841,03 + aset modal kerja 3.552.512.448,27 + aset tetap register (5.946.000.000 − 2.856.000.000,00) + AdP 0 + hak guna 861.576.435,82 + aset pengembangan 269.614.390,09 + pajak tangguhan -2.000.000 = **8.870.923.115,20**.
- **Jumlah liabilitas** = liabilitas modal kerja 1.525.683.906,48 + kredit investasi 2.850.000.000 + rekening koran 0,00 + liabilitas sewa 861.079.976,66 = **5.236.763.883,13**.
- **Ekuitas** = modal 2.300.000.000 + saldo laba (1.210.380.887,69 + 535.778.344,37 − 400.000.000 = 1.346.159.232,06) + akumulasi OCI -12.000.000 = **3.634.159.232,06**. Aset − liabilitas − ekuitas = 0,00.

## 6. Ringkasan pos laporan (sama dengan `kunci.csv`, dibulatkan)

| Pos | Label | Januari | Februari | Maret |
|---|---|---|---|---|
| L1.13.PPH_YTD | PPh badan tahun berjalan | 131.195.854 | 195.851.020 | 350.070.553 |
| L1.13.PPH | Beban PPh badan bulan ini | 131.195.854 | 64.655.165 | 154.219.533 |
| L1.13.PAJAK_TANGGUHAN | Beban (manfaat) pajak tangguhan | 2.000.000 | 3.000.000 | 7.000.000 |
| L1.13.UTANG_PPH | Utang (lebih bayar) PPh badan | 116.195.854 | 140.851.020 | 235.070.553 |
| L1.13.PPH_FINAL | Beban PPh final | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | Utang (dibayar di muka) PPh final | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | PPN keluaran | 233.291.521 | 200.885.272 | 260.172.428 |
| L1.13.DASAR_BELI_LAIN | Pembelian non-bahan kena PPN | 537.893.264 | 513.246.137 | 551.579.363 |
| L1.13.PPN_MASUKAN | PPN masukan | 90.353.609 | 71.947.415 | 61.031.004 |
| L1.13.SETOR_PPN | Setoran PPN | 120.000.000 | 142.937.912 | 128.937.857 |
| L1.13.SALDO_PPN | Saldo PPN kurang (lebih) bayar | 142.937.912 | 128.937.857 | 199.141.424 |
| L1.13.OCI_UKUR_ULANG | OCI pengukuran kembali imbalan kerja | 0 | 0 | -12.000.000 |
| L1.13.OCI_LINDUNG | OCI lindung nilai arus kas | 0 | 0 | 0 |
| L1.13.OCI | Penghasilan komprehensif lain | 0 | 0 | -12.000.000 |
| L1.13.AKUM_OCI | Akumulasi penghasilan komprehensif lain | 0 | 0 | -12.000.000 |
| L1.13.MODAL | Modal disetor | 2.000.000.000 | 2.300.000.000 | 2.300.000.000 |
| L1.13.SALDO_LABA | Saldo laba | 988.148.937 | 1.210.380.888 | 1.346.159.232 |
| L1.15.PENDAPATAN | Pendapatan bersih | 2.393.710.400 | 2.054.923.505 | 2.518.835.457 |
| L1.15.HPP | Beban pokok penjualan | 1.379.651.963 | 1.373.612.230 | 1.430.662.934 |
| L1.15.LABA_KOTOR | Laba kotor | 1.014.058.437 | 681.311.275 | 1.088.172.523 |
| L1.15.BEBAN_JUAL | Beban penjualan | 103.008.766 | 128.789.566 | 118.843.763 |
| L1.15.BEBAN_UMUM | Beban umum dan administrasi | 239.704.880 | 240.051.260 | 240.341.642 |
| L1.15.LAIN | Pendapatan (beban) lain-lain | -2.000.000 | 1.000.000 | 0 |
| L1.15.EBIT | Laba usaha | 669.344.791 | 313.470.449 | 728.987.118 |
| L1.15.PENY_TOTAL | Penyusutan | 63.810.990 | 97.665.211 | 96.476.201 |
| L1.15.EBITDA | Laba usaha sebelum penyusutan (EBITDA) | 733.155.781 | 411.135.660 | 825.463.319 |
| L1.15.KEUANGAN | Beban keuangan bersih | 27.000.000 | 23.583.333 | 31.989.241 |
| L1.15.LSP | Laba sebelum pajak | 642.344.791 | 289.887.116 | 696.997.877 |
| L1.15.LABA_BERSIH | Laba bersih | 509.148.937 | 222.231.950 | 535.778.344 |
| L1.15.LABA_KOMPREHENSIF | Laba komprehensif | 509.148.937 | 222.231.950 | 523.778.344 |
| L1.15.KAS | Kas dan setara kas | 3.330.633.127 | 1.408.056.278 | 1.099.219.841 |
| L1.15.MK_ASET | Aset modal kerja | 1.722.344.388 | 3.471.338.239 | 3.552.512.448 |
| L1.15.MK_LIAB | Liabilitas modal kerja | 2.550.213.226 | 2.020.227.615 | 1.525.683.906 |
| L1.15.TOTAL_ASET | Jumlah aset | 8.488.362.164 | 9.312.865.905 | 8.870.923.115 |
| L1.15.TOTAL_LIAB | Jumlah liabilitas | 5.500.213.226 | 5.802.485.018 | 5.236.763.883 |
| L1.15.EKUITAS | Ekuitas | 2.988.148.937 | 3.510.380.888 | 3.634.159.232 |
| L1.15.AK_OPERASI | Arus kas operasi | 2.209.828.766 | -1.956.082.301 | 41.536.627 |
| L1.15.AK_INVESTASI | Arus kas investasi | -329.195.638 | -186.494.548 | 120.804.362 |
| L1.15.AK_PENDANAAN_DASAR | Arus kas pendanaan sebelum rekening koran | -50.000.000 | 220.000.000 | -471.177.426 |
| L1.15.AK_PENDANAAN | Arus kas pendanaan | -350.000.000 | 220.000.000 | -471.177.426 |
| L1.15.ARUS_KAS_BERSIH | Arus kas bersih | 1.530.633.127 | -1.922.576.849 | -308.836.437 |

## 7. Pemeriksaan identitas (semua harus nol)

| Identitas | Januari | Februari | Maret |
|---|---|---|---|
| aset - liabilitas - ekuitas | 0 | 0 | 0 |
| kas tidak langsung - kas langsung | 0 | 0 | 0 |
| kas awal + arus kas bersih - kas akhir | 0 | 0 | 0 |
| mutasi stok bahan habis pakai pengujian | 0 | 0 | 0 |
| mutasi saldo Rp bahan habis pakai pengujian | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata bahan habis pakai pengujian | 0 | 0 | 0 |
| nilai dipakai = biaya bahan semua lini bahan habis pakai pengujian | 0 | 0 | 0 |
| mutasi liabilitas kontrak kontrak kerangka | 0 | 0 | 0 |
| neto = tagihan + kenaikan aset kontrak + diakui dari uang muka kontrak kerangka | 0 | 0 | 0 |
| mutasi liabilitas kontrak penugasan sekali jalan | 0 | 0 | 0 |
| neto = tagihan + kenaikan aset kontrak + diakui dari uang muka penugasan sekali jalan | 0 | 0 | 0 |
| mutasi saldo PPN | 0 | 0 | 0 |
| mutasi utang PPh | 0 | 0 | 0 |
| kontrol K-19: jumlah dasar PPN - (neto - kenaikan aset kontrak + kenaikan liabilitas kontrak) | 0 | 0 | 0 |
| mutasi aset pengembangan | 0 | 0 | 0 |
| pool dasar - (alokasi + menganggur) | 0 | 0 | 0 |
| bagian bertarif - overhead mengikuti kegiatan | 0 | 0 | 0 |
| kontrol K-37: overhead lini + menganggur - (pool + bertarif) | 0 | 0 | 0 |
| kontrol K-37: upah lini + tenaga menganggur - SDM LANGSUNG | 0 | 0 | 0 |
| kontrol K-22: jam orang semua lini - jam dibutuhkan semua peran | 0 | 0 | 0 |
| kontrol K-28: SDM TL + SP - (pool 1 + pool 2 + kapitalisasi) | 0 | 0 | 0 |

63 butir, semua nol dalam pecahan penuh. Selain itu, di `tulis.py`: `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`; jumlah akun neraca (termasuk `SALDO_LABA` akhir) = nol tiap bulan; jumlah akun laba rugi = −(laba bersih kumulatif) + `IDLE` + `K8_BENCH`; `AKUN:UTANG_PPN` + `AKUN:PPN_MASUK` = −saldo PPN; `AKUN:UTANG_PPH` + `AKUN:PPH25` = −utang PPh.

## 8. Bukti syarat skenario (bagian P)

| Syarat | Bukti |
|---|---|
| 1 | Tiga bulan BP; 4 lini jasa, 2 jenis penugasan, 2 peran, 3 peralatan, 1 bahan, 10 pool berurutan; hari libur 5 / 4 / 5. |
| 2 | Porsi peran 60% / 40% (jumlah 1). Pekerja harian 2 orang di inspektur lapangan. Hari tidak hadir 2 / 1. Peran penentu tiap bulan inspektur lapangan (utilisasi 0,8854 / 0,8272 / 0,9286) dengan lembur 120 jam; penyusun laporan 40 jam. |
| 3 | Penugasan diterima tidak nol di 8 sel tiap bulan. Hari per penugasan 2 / 1 / 3 / 4 (bukan 1 di tiga lini). Ditolak di SK × sekali jalan dan PT × sekali jalan (PT Februari nol). Tanpa tagihan 6 / 4 / 6 hari-inspektur di PT × kontrak kerangka (PT memakai bahan dan dinas). |
| 4 | Jam tunggu tertagih 1,5 jam di SK dengan tarif tunggu 150.000 / 200.000. Diskon 5% dan potongan keterlambatan 2% di sel yang sama (IT × kontrak kerangka); diskon 3% di SS × kontrak kerangka, potongan 1,5% di PT × sekali jalan. |
| 5 | Hari belum ditagih 10 / 5; saldo awal aset kontrak 500.000.000 / 140.000.000; neto kontrak kerangka 1.419.970.000 / 1.226.295.000 / 1.499.115.000; kenaikan aset kontrak kontrak kerangka -41.945.161 / -20.092.339 / 45.622.984. |
| 6 | Uang muka hanya kontrak kerangka: saldo awal 400.000.000; diterima Januari dan Maret. Januari saldo + diterima 1.600.000.000 > neto 1.419.970.000 (diakui = neto, sisa 180.030.000); Februari 180.030.000 dan Maret 300.000.000 < neto (habis diakui). Sekali jalan tanpa uang muka; uang muka pelanggan lapis umum kosong. |
| 7 | Jam lapangan hanya inspektur lapangan. Penyusunan dan review tidak nol di tiap lini (jumlah 7 / 11 / 16 / 20). Jam revisi di IT, PT (memakai alat dan bahan), SS. Porsi perjalanan di 4 lini, tunggu tidak tertagih di SK, mutu di IT, PT, SS. |
| 8 | Tidak ada shift (K-11a). |
| 9 | Tarif pemeliharaan alat 8.000 dan kendaraan 5.000 di semua bulan; tarif utilitas 3.000 di Januari dan Februari, kosong di Maret. Porsi variabel hanya pool 1, 4, 5, 7. |
| 10 | Jam alat per hari-inspektur tidak nol di SK, IT, PT; nol di SS. Luas 50 / 150 / 400 / 100: porsi luas 7,142857% / 21,428571% / 57,142857% / 14,285714% berbeda dari porsi jam orang Januari 28,68265% / 40,379053% / 23,274474% / 7,663823%. Unit, jam operasi, henti diisi untuk ketiga alat. |
| 11 | Faktor serap 1 / 0,973234 / 1: Februari di bawah 1, beban kapasitas menganggur 8.258.931. Jam dibutuhkan di bawah jam kapasitas tiap bulan; beban tenaga menganggur 154.841.910 / 191.507.110 / 128.748.824. Utilisasi kedua peran berbeda (mis. Januari 0,8854 lawan 0,6389). |
| 12 | Bahan per hari di IT dan PT; selisih 5%, hari stok 15. Harga beli 150.000 / 150.000 / 155.000 lawan biaya per satuan awal 140.000. Dibeli 498,46 / 423,3 / 418,68 (positif). |
| 13 | Dinas di 4 lini; porsi ditagihkan 60% (SK) dan 50% (PT), nol di IT dan SS; hari uang muka dinas 7, saldo awal 35 juta. Subkontraktor di PT; biaya langsung lain SS Februari 15 juta. |
| 14 | Porsi dikapitalisasi 20% / 25% / 20%; masa 36 bulan; saldo awal 180 juta tidak diamortisasi karena sisa masanya kosong. Orang TIDAK_LANGSUNG 8, STAF_PABRIK 6. |
| 15 | Hari gaji belum dibayar lapis umum 5; saldo awal utang gaji kelima kelompok tidak nol (jumlah 128 juta). Engine tidak punya utang gaji sendiri. |
| 16 | Inflasi 0,4% / 0,6% / 0,5%; kenaikan upah 6% di Januari. |
| 17 | Porsi kena PPN penugasan sekali jalan 90%. Komisi 2,5% di penugasan sekali jalan. |
| 18 | Porsi biaya bersama engine 1. Blok K-17 kosong. Pengiriman 25.000 per hari-inspektur ditagih (sekali jalan). Beban penjualan khusus engine di sekali jalan 8 / 6 / 9 juta. |
| 19 | Input L1.17 kosong. |

