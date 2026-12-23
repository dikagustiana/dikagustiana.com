# KUNCI OPS-50: skenario rekaan laboratorium pengujian dan kalibrasi (REKAAN)

Semua angka di berkas ini REKAAN. Dihitung tangan (skrip aritmetika penyusun kunci, pecahan penuh) dari `KEBIJAKAN.md` OPS-50 (revisi 10) dan `masukan/` apa adanya, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma = desimal, titik = pemisah ribuan. Singkatan lini jasa: AL = uji air dan lingkungan, PP = uji pangan dan pakan, MB = uji mikrobiologi, KA = kalibrasi alat, KR = pemeriksaan klinik rujukan.

## 1. Cerita bisnis

Sebuah laboratorium pengujian rekaan menjual **parameter uji** (satu jenis pengukuran atas satu sampel) di lima lini jasa kepada empat jenis pelanggan. Sampel masuk, sebagian ditolak karena tidak layak, sisanya dikali jumlah parameter per sampel. Tenaga langsung 47 orang bulanan dibagi ke analis laboratorium, petugas sampling, dan penyelia mutu, ditambah 4 pekerja harian. Kontrol mutu, pekerjaan ulang, dan jam tunggu menambah jam tanpa menambah tagihan.

Januari: upah naik 6%, uang muka instansi pemerintah melebihi pendapatannya sehingga seluruh pendapatan bulan itu diakui dari uang muka, rekening koran lunas, dan pembangunan peralatan baru dimulai. Februari: bulan pendek, utilisasi analis di bawah kapasitas normal sehingga timbul beban kapasitas menganggur; peralatan baru siap pakai, sewa gedung dimulai, bonus dibayar, modal disetor. Maret: volume puncak, utilisasi analis di atas 100% jam reguler, THR dan dividen dibayar, kendaraan pemasaran dilepas dengan laba, rekening koran ditarik sampai kas minimum, dan saldo pajak tangguhan menjadi negatif.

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
| analis laboratorium | 70% | 2 | 8 | 1,5 | 300 |
| petugas sampling | 18% | 2 | 8 | 1 | 40 |
| penyelia mutu | 12% | 0 | 8 | 1 | 20 |

### Instrumen (K-11) dan jam run per parameter (K-22)
| Instrumen | Unit | Jam operasi per unit per hari | Jam kalibrasi per bulan | Jam henti Jan / Feb / Mar | AL | PP | MB | KA | KR |
|---|---|---|---|---|---|---|---|---|---|
| kromatograf gas | 3 | 12 | 20 | 30 / 30 / 30 | 0,1 | 0,1 | 0 | 0 | 0 |
| kromatograf cair | 3 | 12 | 20 | 24 / 40 / 24 | 0 | 0,15 | 0 | 0 | 0,04 |
| spektrometer serapan atom | 2 | 16 | 16 | 20 / 20 / 20 | 0,08 | 0,05 | 0 | 0 | 0,02 |
| spektrometer plasma | 1 | 16 | 12 | 16 / 16 / 16 | 0,06 | 0 | 0 | 0 | 0 |
| inkubator mikrobiologi | 4 | 24 | 8 | 10 / 10 / 10 | 0 | 0 | 0,8 | 0 | 0 |

### Lini jasa: jam, mutu, perjalanan (K-12, K-15, K-20, K-26, K-27, K-29)
| Lini | Parameter per sampel | Tolak sampel | Preparasi per sampel (jam) | Run analis per parameter (jam) | Verifikasi per parameter (jam) | Sampel per order | Sampling per order (jam) | Km per order | Biaya per km | QC / sampel per batch | Ulang batch + ulang hasil | Porsi tunggu | Perjalanan ditagih ulang | Subkontraktor per parameter | Biaya langsung lain | Luas m² |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AL | 8 | 3% | 1,2 | 0,15 | 0,05 | 4 | 5 | 60 | 5.000 | 2 / 20 | 2% + 2% | 0% | 50% | 0 | Maret 15.000.000 | 220 |
| PP | 6 | 2% | 2 | 0,2 | 0,06 | 3 | 3 | 40 | 4.000 | 2 / 15 | 3% + 2% | 0% | 0% | 6.000 | 0 | 200 |
| MB | 3 | 4% | 0,9 | 0,3 | 0,05 | 5 | 1,5 | 20 | 4.000 | 2 / 25 | 3% + 2% | 0% | 0% | 0 | 0 | 160 |
| KA | 5 | 1% | 0,5 | 0,8 | 0,1 | 2 | 2 | 50 | 4.500 | 1 / 10 | 1% + 1% | 5% | 30% | 0 | Februari 12.000.000 | 80 |
| KR | 4 | 2% | 0,3 | 0,06 | 0,03 | 20 | 1,5 | 15 | 4.000 | 2 / 40 | 1% + 1% | 0% | 0% | 4.000 | 0 | 140 |

### Sampel, harga, potongan (K-12..K-14)
| Lini | Pelanggan | Sampel dikirim Jan / Feb / Mar | Ditolak kapasitas (parameter) | Tanpa tagihan (parameter) | Harga per parameter | Diskon kontrak | Potongan SLA |
|---|---|---|---|---|---|---|---|
| AL | kontrak korporasi | 250 / 210 / 280 | 0 / 0 / 0 | 40 / 30 / 40 | 119.000 | 10% | 0% |
| AL | pelanggan per order | 125 / 100 / 150 | 0 / 0 / 0 | 0 / 0 / 0 | 140.000 | 0% | 0% |
| AL | instansi pemerintah | 170 / 125 / 210 | 0 / 0 / 240 | 0 / 0 / 0 | 124.000 | 5% | 2% |
| PP | kontrak korporasi | 210 / 170 / 240 | 0 / 0 / 0 | 0 / 0 / 0 | 151.000 | 10% | 0% |
| PP | pelanggan per order | 110 / 85 / 135 | 0 / 0 / 90 | 0 / 0 / 0 | 178.000 | 0% | 0% |
| PP | instansi pemerintah | 55 / 40 / 70 | 0 / 0 / 0 | 0 / 0 / 0 | 157.000 | 5% | 0% |
| MB | kontrak korporasi | 280 / 240 / 320 | 0 / 0 / 0 | 0 / 0 / 0 | 173.000 | 8% | 0% |
| MB | pelanggan per order | 170 / 140 / 195 | 0 / 0 / 0 | 0 / 0 / 0 | 200.000 | 0% | 0% |
| MB | klinik mitra | 210 / 180 / 240 | 0 / 0 / 0 | 0 / 0 / 0 | 162.000 | 10% | 0% |
| KA | kontrak korporasi | 85 / 70 / 100 | 0 / 0 / 0 | 0 / 0 / 0 | 324.000 | 10% | 0% |
| KA | pelanggan per order | 40 / 35 / 50 | 0 / 0 / 0 | 0 / 0 / 0 | 378.000 | 0% | 0% |
| KA | instansi pemerintah | 35 / 28 / 42 | 0 / 0 / 0 | 0 / 0 / 0 | 346.000 | 0% | 0% |
| KR | pelanggan per order | 350 / 280 / 390 | 40 / 0 / 120 | 0 / 0 / 0 | 119.000 | 0% | 0% |
| KR | klinik mitra | 1.800 / 1.500 / 2.000 | 0 / 0 / 0 | 0 / 0 / 0 | 92.000 | 15% | 1% |

Kombinasi lini × pelanggan yang tidak tampil tidak punya isian dan bernilai nol.

### Jenis pelanggan (K-18, K-19, lapis umum)
| Jenis | Hari belum ditagih | Uang muka kontrak diterima Jan / Feb / Mar | Aset kontrak awal | Liabilitas kontrak awal | Hari piutang | Cadangan | Porsi kena PPN | Komisi | Listing per bulan | Beban penjualan khusus |
|---|---|---|---|---|---|---|---|---|---|---|
| kontrak korporasi | 8 | 0 / 150.000.000 / 0 | 280.000.000 | 120.000.000 | 45 | 1% | 100% | 0% | 0 | 0 / 0 / 0 |
| pelanggan per order | 3 | 0 / 0 / 0 | 25.000.000 | 0 | 14 | 2% | 100% | 2% | 2.500.000 | 0 / 0 / 0 |
| instansi pemerintah | 12 | 250.000.000 / 0 / 0 | 230.000.000 | 80.000.000 | 60 | 1,5% | 100% | 0% | 0 | 5.000.000 / 0 / 7.000.000 |
| klinik mitra | 5 | 0 / 0 / 0 | 90.000.000 | 0 | 30 | 1% | 20% | 0% | 0 | 0 / 0 / 0 |

### Bahan (K-23..K-25)
| Bahan | Kedaluwarsa | Hari stok | Harga beli Jan / Feb / Mar | Stok awal | Saldo awal Rp |
|---|---|---|---|---|---|
| reagen kimia | 4% | 30 | 45.000 / 45.000 / 47.000 | 1.800 | 79.200.000 |
| standar acuan | 6% | 45 | 80.000 / 80.000 / 80.000 | 600 | 46.800.000 |
| gas instrumen | 1% | 20 | 120.000 / 120.000 / 120.000 | 180 | 21.240.000 |
| kolom dan filter | 2% | 60 | 3.500.000 / 3.500.000 / 3.500.000 | 30 | 102.000.000 |

| Lini | Reagen per sampel | Standar per parameter | Injeksi per parameter | Gas per injeksi | Kolom per injeksi |
|---|---|---|---|---|---|
| AL | 1 | 0,05 | 1,2 | 0,02 | 0,001 |
| PP | 1,5 | 0,06 | 1,5 | 0,02 | 0,0012 |
| MB | 1,2 | 0,02 | 0 | 0 | 0 |
| KA | 0,1 | 0,3 | 0 | 0 | 0 |
| KR | 0,25 | 0,02 | 1 | 0,01 | 0,0008 |

Hari uang muka dinas 5 (saldo awal 12.000.000). Porsi dikapitalisasi 15% / 20% / 10%, masa amortisasi 36 bulan, saldo awal aset pengembangan 150.000.000 (sisa masa kosong, jadi tidak diamortisasi).

### Pool biaya layanan (K-29..K-31)
| No | Pool | Dasar per bulan (harga Des 2026) | Tarif Jan / Feb / Mar | Basis tarif | Porsi variabel | Basis alokasi |
|---|---|---|---|---|---|---|
| 1 | upah tidak langsung | dihitung | - | - | 20% | jam orang |
| 2 | gaji staf penyelia | dihitung | - | - | kosong | jam orang |
| 3 | penyusutan peralatan layanan | dihitung | - | - | kosong | jam instrumen |
| 4 | pemeliharaan dan kalibrasi peralatan | 40.000.000 | 6.000 / 6.000 / 6.000 | jam instrumen | 40% | jam instrumen |
| 5 | kendaraan operasional | 25.000.000 | 3.000 / 3.000 / 3.000 | jam orang | 50% | jam orang |
| 6 | akreditasi dan lisensi layanan | 20.000.000 | - | - | kosong | unit dikerjakan |
| 7 | utilitas operasi | 35.000.000 | 4.000 / 4.000 / 4.200 | jam instrumen | 50% | jam instrumen |
| 8 | asuransi operasi dan tanggung gugat | 12.000.000 | - | - | kosong | jam orang |
| 9 | pelatihan dan sertifikasi personel | 10.000.000 | - | - | kosong | jam orang |
| 10 | pemeliharaan fasilitas operasi | 15.000.000 | - | - | kosong | luas area |

Utilisasi kapasitas normal 85%. Porsi biaya bersama engine 100%. Tarif jam pekerja harian Rp 35.000 (harga Des 2026).

### SDM (K-50..K-58)
| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Faktor THR | Faktor bonus | Utang THR awal | Utang bonus awal | Utang gaji awal | Utang BPJS awal |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 47 | 6.500.000 | 800.000 | 10% | 1 | 0,5 | 360.000.000 | 200.000.000 | 85.000.000 | 20.000.000 |
| TIDAK_LANGSUNG | 8 | 5.500.000 | 500.000 | 5% | 1 | 0,5 | 36.000.000 | 20.000.000 | 7.000.000 | 2.000.000 |
| STAF_PABRIK | 6 | 9.000.000 | 1.000.000 | 0% | 1 | 1 | 45.000.000 | 50.000.000 | 10.000.000 | 2.000.000 |
| JUAL | 6 | 6.000.000 | 1.000.000 | 0% | 1 | 1 | 31.500.000 | 35.000.000 | 7.000.000 | 1.500.000 |
| UMUM | 10 | 10.000.000 | 2.000.000 | 0% | 1 | 1 | 90.000.000 | 100.000.000 | 19.000.000 | 3.000.000 |

THR dibayar bulan 3, bonus bulan 2. BPJS: Kesehatan 4% (batas 12.000.000), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10.000.000). Hari gaji belum dibayar 5, hari BPJS belum disetor 10. Imbalan kerja Rp 9.000.000 per bulan; pesangon Februari Rp 25.000.000; kerugian pengukuran kembali Maret Rp 12.000.000.

### Beban, aset register, sewa, pendanaan, pajak
| Beban umum (dasar, harga Des 2026) | Departemen | Rp per bulan |
|---|---|---|
| SEWA_KANTOR | keuangan | 18.000.000 |
| UTIL_KANTOR | SDM dan umum | 5.000.000 |
| KOMUNIKASI | SDM dan umum | 6.000.000 |
| ATK | SDM dan umum | 3.000.000 |
| PROFESIONAL | keuangan | 12.000.000 |
| TI | keuangan | 8.000.000 |
| TI | SDM dan umum | 4.000.000 |
| BANK | keuangan | 1.500.000 |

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
| Kas | 1.500.000.000 |
| Piutang usaha kontrak korporasi | 1.300.000.000 |
| Piutang usaha pelanggan per order | 150.000.000 |
| Piutang usaha instansi pemerintah | 900.000.000 |
| Piutang usaha klinik mitra | 380.000.000 |
| Cadangan kerugian kontrak korporasi | -13.000.000 |
| Cadangan kerugian pelanggan per order | -3.000.000 |
| Cadangan kerugian instansi pemerintah | -13.500.000 |
| Cadangan kerugian klinik mitra | -3.800.000 |
| Persediaan reagen kimia | 79.200.000 |
| Persediaan standar acuan | 46.800.000 |
| Persediaan gas instrumen | 21.240.000 |
| Persediaan kolom dan filter | 102.000.000 |
| Aset kontrak kontrak korporasi | 280.000.000 |
| Aset kontrak pelanggan per order | 25.000.000 |
| Aset kontrak instansi pemerintah | 230.000.000 |
| Aset kontrak klinik mitra | 90.000.000 |
| Uang muka dinas | 12.000.000 |
| Uang muka pemasok | 12.000.000 |
| Biaya dibayar di muka | 9.000.000 |
| Aset tetap register (harga − akumulasi) | 2.982.000.000 |
| Aset pengembangan | 150.000.000 |
| Pajak tangguhan neto | 10.000.000 |
| **Jumlah aset** | 8.245.940.000 |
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
| Liabilitas kontrak kontrak korporasi | 120.000.000 |
| Liabilitas kontrak pelanggan per order | 0 |
| Liabilitas kontrak instansi pemerintah | 80.000.000 |
| Liabilitas kontrak klinik mitra | 0 |
| Kredit investasi | 3.000.000.000 |
| Rekening koran | 300.000.000 |
| **Jumlah liabilitas** | 5.469.000.000 |
| Modal disetor | 2.000.000.000 |
| Saldo laba (penyeimbang) | 776.940.000 |

Aset modal kerja pembuka 3.603.940.000; liabilitas modal kerja pembuka 2.169.000.000. Neraca pembuka seimbang: 8.245.940.000 = 5.469.000.000 + 2.000.000.000 + 776.940.000.

### Parameter jam, bahan, dan jarak per parameter (K-20, K-22, K-23, K-26; sama di tiga bulan)
| Lini | Analis = preparasi ÷ parameter per sampel + run | Sampling = jam per order ÷ (sampel per order × parameter) | Verifikasi | Jumlah jam orang | Porsi ulang | Porsi QC | Porsi tunggu | Jam instrumen | Km per parameter |
|---|---|---|---|---|---|---|---|---|---|
| AL | 1,2 ÷ 8 + 0,15 = 0,3 | 5 ÷ (4 × 8) = 0,15625 | 0,05 | 0,50625 | 2% + 2% = 4% | 2 ÷ 20 = 10% | 0% | 0,24 | 60 ÷ (4 × 8) = 1,875 |
| PP | 2 ÷ 6 + 0,2 = 0,533333 | 3 ÷ (3 × 6) = 0,166667 | 0,06 | 0,76 | 3% + 2% = 5% | 2 ÷ 15 = 13,333333% | 0% | 0,3 | 40 ÷ (3 × 6) = 2,222222 |
| MB | 0,9 ÷ 3 + 0,3 = 0,6 | 1,5 ÷ (5 × 3) = 0,1 | 0,05 | 0,75 | 3% + 2% = 5% | 2 ÷ 25 = 8% | 0% | 0,8 | 20 ÷ (5 × 3) = 1,333333 |
| KA | 0,5 ÷ 5 + 0,8 = 0,9 | 2 ÷ (2 × 5) = 0,2 | 0,1 | 1,2 | 1% + 1% = 2% | 1 ÷ 10 = 10% | 5% | 0 | 50 ÷ (2 × 5) = 5 |
| KR | 0,3 ÷ 4 + 0,06 = 0,135 | 1,5 ÷ (20 × 4) = 0,01875 | 0,03 | 0,18375 | 1% + 1% = 2% | 2 ÷ 40 = 5% | 0% | 0,06 | 15 ÷ (20 × 4) = 0,1875 |

| Lini | reagen kimia per parameter | standar acuan per parameter | gas instrumen per parameter | kolom dan filter per parameter |
|---|---|---|---|---|
| AL | 0,125 | 0,05 | 0,024 | 0,0012 |
| PP | 0,25 | 0,06 | 0,03 | 0,0018 |
| MB | 0,4 | 0,02 | 0 | 0 |
| KA | 0,02 | 0,3 | 0 | 0 |
| KR | 0,0625 | 0,02 | 0,01 | 0,0008 |

## 3. Hitungan tangan Januari 2027 (2027-01, 31 hari, hari kerja 26, indeks inflasi 1,004, indeks upah 1,06)

### 3.1 Tenaga dan instrumen (K-10, K-11)
| Peran | Orang bulanan = 47 × porsi | Harian | Hari hadir | Jam tersedia reguler = (orang + harian) × jam × hadir | Jam kapasitas = reguler + lembur | Jam pekerja harian |
|---|---|---|---|---|---|---|
| analis laboratorium | 32,9 | 2 | 26 − 1,5 = 24,5 | (32,9 + 2) × 8 × 24,5 = 6.840,4 | 6.840,4 + 300 = 7.140,4 | 392 |
| petugas sampling | 8,46 | 2 | 26 − 1 = 25 | (8,46 + 2) × 8 × 25 = 2.092 | 2.092 + 40 = 2.132 | 400 |
| penyelia mutu | 5,64 | 0 | 26 − 1 = 25 | (5,64 + 0) × 8 × 25 = 1.128 | 1.128 + 20 = 1.148 | 0 |

| Instrumen | Jam operasi kotor | Porsi henti = (kalibrasi + henti) ÷ kotor | Jam tersedia (memo) |
|---|---|---|---|
| kromatograf gas | 3 × 12 × 26 = 936 | (20 + 30) ÷ 936 = 0,053419 | 886 |
| kromatograf cair | 3 × 12 × 26 = 936 | (20 + 24) ÷ 936 = 0,047009 | 892 |
| spektrometer serapan atom | 2 × 16 × 26 = 832 | (16 + 20) ÷ 832 = 0,043269 | 796 |
| spektrometer plasma | 1 × 16 × 26 = 416 | (12 + 16) ÷ 416 = 0,067308 | 388 |
| inkubator mikrobiologi | 4 × 24 × 26 = 2.496 | (8 + 10) ÷ 2.496 = 0,007212 | 2.478 |

### 3.2 Volume, harga, pendapatan (K-12..K-16)
| Lini | Pelanggan | Sampel masuk antrean = dikirim × (1 − tolak) | Volume uji = sampel × parameter | Ditolak kapasitas | Volume ditagih | Pendapatan kotor | Diskon | Potongan SLA = (kotor − diskon) × % | Neto |
|---|---|---|---|---|---|---|---|---|---|
| AL | kontrak korporasi | 250 × 0,97 = 242,5 | 242,5 × 8 = 1.940 | 0 | 1.940 | 1.940 × 119.000 = 230.860.000,00 | 23.086.000,00 | 0 | 207.774.000,00 |
| AL | pelanggan per order | 125 × 0,97 = 121,25 | 121,25 × 8 = 970 | 0 | 970 | 970 × 140.000 = 135.800.000,00 | 0,00 | 0 | 135.800.000,00 |
| AL | instansi pemerintah | 170 × 0,97 = 164,9 | 164,9 × 8 = 1.319,2 | 0 | 1.319,2 | 1.319,2 × 124.000 = 163.580.800,00 | 8.179.040,00 | (163.580.800,00 − 8.179.040,00) × 2% = 3.108.035,20 | 152.293.724,80 |
| PP | kontrak korporasi | 210 × 0,98 = 205,8 | 205,8 × 6 = 1.234,8 | 0 | 1.234,8 | 1.234,8 × 151.000 = 186.454.800,00 | 18.645.480,00 | 0 | 167.809.320,00 |
| PP | pelanggan per order | 110 × 0,98 = 107,8 | 107,8 × 6 = 646,8 | 0 | 646,8 | 646,8 × 178.000 = 115.130.400,00 | 0,00 | 0 | 115.130.400,00 |
| PP | instansi pemerintah | 55 × 0,98 = 53,9 | 53,9 × 6 = 323,4 | 0 | 323,4 | 323,4 × 157.000 = 50.773.800,00 | 2.538.690,00 | 0 | 48.235.110,00 |
| MB | kontrak korporasi | 280 × 0,96 = 268,8 | 268,8 × 3 = 806,4 | 0 | 806,4 | 806,4 × 173.000 = 139.507.200,00 | 11.160.576,00 | 0 | 128.346.624,00 |
| MB | pelanggan per order | 170 × 0,96 = 163,2 | 163,2 × 3 = 489,6 | 0 | 489,6 | 489,6 × 200.000 = 97.920.000,00 | 0,00 | 0 | 97.920.000,00 |
| MB | klinik mitra | 210 × 0,96 = 201,6 | 201,6 × 3 = 604,8 | 0 | 604,8 | 604,8 × 162.000 = 97.977.600,00 | 9.797.760,00 | 0 | 88.179.840,00 |
| KA | kontrak korporasi | 85 × 0,99 = 84,15 | 84,15 × 5 = 420,75 | 0 | 420,75 | 420,75 × 324.000 = 136.323.000,00 | 13.632.300,00 | 0 | 122.690.700,00 |
| KA | pelanggan per order | 40 × 0,99 = 39,6 | 39,6 × 5 = 198 | 0 | 198 | 198 × 378.000 = 74.844.000,00 | 0,00 | 0 | 74.844.000,00 |
| KA | instansi pemerintah | 35 × 0,99 = 34,65 | 34,65 × 5 = 173,25 | 0 | 173,25 | 173,25 × 346.000 = 59.944.500,00 | 0,00 | 0 | 59.944.500,00 |
| KR | pelanggan per order | 350 × 0,98 = 343 | 343 × 4 = 1.372 | 40 | 1.332 | 1.332 × 119.000 = 158.508.000,00 | 0,00 | 0 | 158.508.000,00 |
| KR | klinik mitra | 1.800 × 0,98 = 1.764 | 1.764 × 4 = 7.056 | 0 | 7.056 | 7.056 × 92.000 = 649.152.000,00 | 97.372.800,00 | (649.152.000,00 − 97.372.800,00) × 1% = 5.517.792,00 | 546.261.408,00 |

| Lini | Unit ditagih | Tanpa tagihan | Unit dikerjakan | Biaya perjalanan = unit × km × biaya per km × indeks | Penagihan ulang = biaya × porsi × ditagih ÷ dikerjakan | Subkontraktor = unit × tarif × indeks | Biaya langsung lain |
|---|---|---|---|---|---|---|---|
| AL | 4.229,2 | 40 | 4.269,2 | 4.269,2 × 1,875 × 5.000 × 1,004 = 40.183.845,00 | 40.183.845,00 × 50% × 4.229,2 ÷ 4.269,2 = 19.903.672,50 | 4.269,2 × 0 × 1,004 = 0,00 | 0 |
| PP | 2.205 | 0 | 2.205 | 2.205 × 2,222222 × 4.000 × 1,004 = 19.678.400,00 | 19.678.400,00 × 0% × 2.205 ÷ 2.205 = 0,00 | 2.205 × 6.000 × 1,004 = 13.282.920,00 | 0 |
| MB | 1.900,8 | 0 | 1.900,8 | 1.900,8 × 1,333333 × 4.000 × 1,004 = 10.178.150,40 | 10.178.150,40 × 0% × 1.900,8 ÷ 1.900,8 = 0,00 | 1.900,8 × 0 × 1,004 = 0,00 | 0 |
| KA | 792 | 0 | 792 | 792 × 5 × 4.500 × 1,004 = 17.891.280,00 | 17.891.280,00 × 30% × 792 ÷ 792 = 5.367.384,00 | 792 × 0 × 1,004 = 0,00 | 0 |
| KR | 8.388 | 0 | 8.388 | 8.388 × 0,1875 × 4.000 × 1,004 = 6.316.164,00 | 6.316.164,00 × 0% × 8.388 ÷ 8.388 = 0,00 | 8.388 × 4.000 × 1,004 = 33.686.208,00 | 0 |

Pendapatan neto per jenis pelanggan: kontrak korporasi 626.620.644,00; pelanggan per order 582.202.400,00; instansi pemerintah 260.473.334,80; klinik mitra 634.441.248,00. Penagihan ulang perjalanan 25.271.056,50. **Pendapatan bersih = 2.129.008.683,30**.

### 3.3 Aset kontrak, uang muka kontrak, dasar tagihan (K-19)
| Jenis | Aset kontrak = neto × hari belum ditagih ÷ hari kalender | Liabilitas awal + uang muka diterima | Diakui dari uang muka = min(itu; neto) | Liabilitas akhir | Dasar tagihan = neto − kenaikan aset kontrak − diakui | Dasar PPN = dasar tagihan + uang muka diterima |
|---|---|---|---|---|---|---|
| kontrak korporasi | 626.620.644,00 × 8 ÷ 31 = 161.708.553,29 | 120.000.000,00 + 0 = 120.000.000,00 | min(120.000.000,00; 626.620.644,00) = 120.000.000,00 | 0,00 | 626.620.644,00 − (161.708.553,29 − 280.000.000,00) − 120.000.000,00 = 624.912.090,71 | 624.912.090,71 + 0 = 624.912.090,71 |
| pelanggan per order | 582.202.400,00 × 3 ÷ 31 = 56.342.167,74 | 0,00 + 0 = 0,00 | min(0,00; 582.202.400,00) = 0,00 | 0,00 | 582.202.400,00 − (56.342.167,74 − 25.000.000,00) − 0,00 = 550.860.232,26 | 550.860.232,26 + 0 = 550.860.232,26 |
| instansi pemerintah | 260.473.334,80 × 12 ÷ 31 = 100.828.387,66 | 80.000.000,00 + 250.000.000 = 330.000.000,00 | min(330.000.000,00; 260.473.334,80) = 260.473.334,80 | 69.526.665,20 | 260.473.334,80 − (100.828.387,66 − 230.000.000,00) − 260.473.334,80 = 129.171.612,34 | 129.171.612,34 + 250.000.000 = 379.171.612,34 |
| klinik mitra | 634.441.248,00 × 5 ÷ 31 = 102.329.233,55 | 0,00 + 0 = 0,00 | min(0,00; 634.441.248,00) = 0,00 | 0,00 | 634.441.248,00 − (102.329.233,55 − 90.000.000,00) − 0,00 = 622.112.014,45 | 622.112.014,45 + 0 = 622.112.014,45 |

### 3.4 Jam dibutuhkan, utilisasi, jam orang dan jam instrumen per lini (K-21, K-22)
| Peran | Jam tertagih | Tanpa tagihan | Pekerjaan ulang | QC | Tunggu | Jam dibutuhkan | Utilisasi total = dibutuhkan ÷ reguler |
|---|---|---|---|---|---|---|---|
| analis laboratorium | 5.430,42 | 12,00 | 203,96 | 504,01 | 35,64 | 6.186,03 | 6.186,03 ÷ 6.840,4 = 0,904338 |
| petugas sampling | 1.534,07 | 6,25 | 60,88 | 154,62 | 7,92 | 1.763,73 | 1.763,73 ÷ 2.092 = 0,843083 |
| penyelia mutu | 769,64 | 2,00 | 26,52 | 67,09 | 3,96 | 869,21 | 869,21 ÷ 1.128 = 0,770579 |

Peran penentu: **analis laboratorium**, utilisasi 0,90433767. Porsi kapasitas orang terserap = min(1; 8.818,97 ÷ 10.420,4) = 0,846318155.

| Lini | Jam orang = unit dikerjakan × Σ jam per parameter × (1 + ulang + QC + tunggu) | Jam instrumen = unit dikerjakan × Σ jam instrumen × (1 + ulang) |
|---|---|---|
| AL | 4.269,2 × 0,50625 × 1,14 = 2.463,86 | 4.269,2 × 0,24 × 1,04 = 1.065,59 |
| PP | 2.205 × 0,76 × 1,183333 = 1.983,03 | 2.205 × 0,3 × 1,05 = 694,58 |
| MB | 1.900,8 × 0,75 × 1,13 = 1.610,93 | 1.900,8 × 0,8 × 1,05 = 1.596,67 |
| KA | 792 × 1,2 × 1,17 = 1.111,97 | 792 × 0 × 1,02 = 0,00 |
| KR | 8.388 × 0,18375 × 1,07 = 1.649,19 | 8.388 × 0,06 × 1,02 = 513,35 |

Jumlah jam orang 8.818,97 (sama dengan jumlah jam dibutuhkan); jumlah jam instrumen 3.870,18; jumlah unit dikerjakan 17.555; jumlah luas 800.

### 3.5 Bahan (K-23..K-25)
Pemakaian rencana = unit dikerjakan × kebutuhan per parameter × (1 + ulang) × (1 + kedaluwarsa):

| Lini | reagen kimia | standar acuan | gas instrumen | kolom dan filter |
|---|---|---|---|---|
| AL | 577,19584 | 235,318304 | 107,624824 | 5,434521 |
| PP | 601,965 | 147,2499 | 70,152075 | 4,250799 |
| MB | 830,26944 | 42,311808 | 0 | 0 |
| KA | 16,803072 | 256,89312 | 0 | 0 |
| KR | 556,1244 | 181,382112 | 86,413176 | 6,9815 |
| **Jumlah** | 2.582,357752 | 863,155244 | 264,190075 | 16,66682 |

| Bahan | Target stok = pemakaian bulan berikut × hari stok ÷ hari kalender | Dibeli = pemakaian + target − stok awal | Stok akhir | Nilai pembelian | Harga rata-rata = (saldo awal + pembelian) ÷ (stok awal + dibeli) | Nilai dipakai | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|
| reagen kimia | 2.115,036394 × 30 ÷ 31 = 2.046,809413 | 2.582,357752 + 2.046,809413 − 1.800 = 2.829,167165 | 2.046,809413 | 2.829,167165 × 45.000 = 127.312.522,43 | (79.200.000,00 + 127.312.522,43) ÷ (1.800 + 2.829,167165) = 44.611,161158 | 115.201.977,84 | 91.310.544,59 |
| standar acuan | 703,880216 × 45 ÷ 31 = 1.021,761604 | 863,155244 + 1.021,761604 − 600 = 1.284,916848 | 1.021,761604 | 1.284,916848 × 80.000 = 102.793.347,88 | (46.800.000,00 + 102.793.347,88) ÷ (600 + 1.284,916848) = 79.363,367142 | 68.502.906,53 | 81.090.441,35 |
| gas instrumen | 212,923348 × 20 ÷ 31 = 137,369902 | 264,190075 + 137,369902 − 180 = 221,559977 | 137,369902 | 221,559977 × 120.000 = 26.587.197,27 | (21.240.000,00 + 26.587.197,27) ÷ (180 + 221,559977) = 119.103,496313 | 31.465.961,66 | 16.361.235,61 |
| kolom dan filter | 13,48675 × 60 ÷ 31 = 26,103388 | 16,66682 + 26,103388 − 30 = 12,770208 | 26,103388 | 12,770208 × 3.500.000 = 44.695.728,12 | (102.000.000,00 + 44.695.728,12) ÷ (30 + 12,770208) = 3.429.857,717838 | 57.164.821,18 | 89.530.906,94 |

| Biaya bahan per lini | reagen kimia | standar acuan | gas instrumen | kolom dan filter | Jumlah |
|---|---|---|---|---|---|
| AL | 25.749.376,64 | 18.675.652,96 | 12.818.492,87 | 18.639.633,22 | 75.883.155,68 |
| PP | 26.854.357,63 | 11.686.247,88 | 8.355.357,41 | 14.579.635,76 | 61.475.598,67 |
| MB | 37.039.283,79 | 3.358.007,55 | 0,00 | 0,00 | 40.397.291,35 |
| KA | 749.604,55 | 20.387.903,00 | 0,00 | 0,00 | 21.137.507,55 |
| KR | 24.809.355,23 | 14.395.095,15 | 10.292.111,39 | 23.945.552,21 | 73.442.113,97 |

### 3.6 SDM per kelompok (K-50..K-58)
Upah harian (K-52) = jam pekerja harian 792 × 35.000 × 1,06 = 29.383.200,00.

| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | Upah harian | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = (gaji + harian) × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 7.738.000 | 47 × 7.738.000 × 1,1 = 400.054.600 | 29.383.200,00 | 30.307.166,67 | 15.153.583,33 | 14.547.440 + 13.456.382 + 1.963.904 + 1.091.058 + 7.273.720 = 38.332.504 | 513.231.054,40 | 429.437.800,00 × 5 ÷ 31 = 69.264.161,29 | 38.332.504 × 10 ÷ 31 = 12.365.324,00 |
| TIDAK_LANGSUNG | 6.360.000 | 8 × 6.360.000 × 1,05 = 53.424.000 | 0,00 | 4.240.000,00 | 2.120.000,00 | 2.035.200 + 1.882.560 + 274.752 + 152.640 + 1.017.600 = 5.362.752 | 65.146.752,00 | 53.424.000,00 × 5 ÷ 31 = 8.616.774,19 | 5.362.752 × 10 ÷ 31 = 1.729.920,00 |
| STAF_PABRIK | 10.600.000 | 6 × 10.600.000 × 1 = 63.600.000 | 0,00 | 5.300.000,00 | 5.300.000,00 | 2.544.000 + 2.353.200 + 343.440 + 190.800 + 1.200.000 = 6.631.440 | 80.831.440,00 | 63.600.000,00 × 5 ÷ 31 = 10.258.064,52 | 6.631.440 × 10 ÷ 31 = 2.139.174,19 |
| JUAL | 7.420.000 | 6 × 7.420.000 × 1 = 44.520.000 | 0,00 | 3.710.000,00 | 3.710.000,00 | 1.780.800 + 1.647.240 + 240.408 + 133.560 + 890.400 = 4.692.408 | 56.632.408,00 | 44.520.000,00 × 5 ÷ 31 = 7.180.645,16 | 4.692.408 × 10 ÷ 31 = 1.513.680,00 |
| UMUM | 12.720.000 | 10 × 12.720.000 × 1 = 127.200.000 | 0,00 | 10.600.000,00 | 10.600.000,00 | 4.800.000 + 4.706.400 + 686.880 + 381.600 + 2.000.000 = 12.574.880 | 160.974.880,00 | 127.200.000,00 × 5 ÷ 31 = 20.516.129,03 | 12.574.880 × 10 ÷ 31 = 4.056.412,90 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 360.000.000,00 | 30.307.166,67 | 0,00 | 390.307.166,67 | 200.000.000,00 | 15.153.583,33 | 0,00 | 215.153.583,33 |
| TIDAK_LANGSUNG | 36.000.000,00 | 4.240.000,00 | 0,00 | 40.240.000,00 | 20.000.000,00 | 2.120.000,00 | 0,00 | 22.120.000,00 |
| STAF_PABRIK | 45.000.000,00 | 5.300.000,00 | 0,00 | 50.300.000,00 | 50.000.000,00 | 5.300.000,00 | 0,00 | 55.300.000,00 |
| JUAL | 31.500.000,00 | 3.710.000,00 | 0,00 | 35.210.000,00 | 35.000.000,00 | 3.710.000,00 | 0,00 | 38.710.000,00 |
| UMUM | 90.000.000,00 | 10.600.000,00 | 0,00 | 100.600.000,00 | 100.000.000,00 | 10.600.000,00 | 0,00 | 110.600.000,00 |

### 3.7 Aset pengembangan (K-28)
Dikapitalisasi = (SDM TIDAK_LANGSUNG 65.146.752,00 + STAF_PABRIK 80.831.440,00) × 1 × 15% = 21.896.728,80. Amortisasi = 21.896.728,80 ÷ 36 = 608.242,47 (saldo pembuka tidak diamortisasi). Saldo akhir = 150.000.000,00 + 21.896.728,80 − 608.242,47 = 171.288.486,33.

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
Pool 1 = SDM TIDAK_LANGSUNG 65.146.752,00 × (1 − 15%) = 55.374.739,20; pool 2 = SDM STAF_PABRIK 80.831.440,00 × (1 − 15%) = 68.706.724,00; pool 3 = penyusutan PABRIK 60.000.000,00; pool 4–10 = dasar × 1,004.

Bagian mengikuti kegiatan (K-29a): pemeliharaan dan kalibrasi peralatan 6.000 × 3.870,18 × 1,004 = 23.313.993,96; kendaraan operasional 3.000 × 8.818,97 × 1,004 = 26.562.748,78; utilitas operasi 4.000 × 3.870,18 × 1,004 = 15.542.662,64; jumlah 65.419.405,38.

Faktor serap (K-31) = min(1; 0,90433767 ÷ 0,85) = 1.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | AL | PP | MB | KA | KR |
|---|---|---|---|---|---|---|---|---|---|---|
| upah tidak langsung | 55.374.739,20 | 11.074.947,84 | 44.299.791,36 | 44.299.791,36 | 0,00 | 15.470.702,50 | 12.451.536,06 | 10.115.090,59 | 6.982.097,93 | 10.355.312,12 |
| gaji staf penyelia | 68.706.724,00 | 0,00 | 68.706.724,00 | 68.706.724,00 | 0,00 | 19.195.418,38 | 15.449.359,48 | 12.550.392,96 | 8.663.103,11 | 12.848.450,07 |
| penyusutan peralatan layanan | 60.000.000,00 | 0,00 | 60.000.000,00 | 60.000.000,00 | 0,00 | 16.520.021,79 | 10.768.090,12 | 24.753.421,86 | 0,00 | 7.958.466,23 |
| pemeliharaan dan kalibrasi peralatan | 40.160.000,00 | 16.064.000,00 | 24.096.000,00 | 24.096.000,00 | 0,00 | 11.057.401,25 | 7.207.441,65 | 16.568.290,36 | 0,00 | 5.326.866,73 |
| kendaraan operasional | 25.100.000,00 | 12.550.000,00 | 12.550.000,00 | 12.550.000,00 | 0,00 | 7.012.486,89 | 5.643.973,40 | 4.584.920,44 | 3.164.812,34 | 4.693.806,92 |
| akreditasi dan lisensi layanan | 20.080.000,00 | 0,00 | 20.080.000,00 | 20.080.000,00 | 0,00 | 4.883.254,69 | 2.522.153,23 | 2.174.199,03 | 905.916,26 | 9.594.476,79 |
| utilitas operasi | 35.140.000,00 | 17.570.000,00 | 17.570.000,00 | 17.570.000,00 | 0,00 | 9.675.226,09 | 6.306.511,45 | 14.497.254,07 | 0,00 | 4.661.008,39 |
| asuransi operasi dan tanggung gugat | 12.048.000,00 | 0,00 | 12.048.000,00 | 12.048.000,00 | 0,00 | 3.365.993,71 | 2.709.107,23 | 2.200.761,81 | 1.519.109,92 | 2.253.027,32 |
| pelatihan dan sertifikasi personel | 10.040.000,00 | 0,00 | 10.040.000,00 | 10.040.000,00 | 0,00 | 2.804.994,76 | 2.257.589,36 | 1.833.968,18 | 1.265.924,94 | 1.877.522,77 |
| pemeliharaan fasilitas operasi | 15.060.000,00 | 0,00 | 15.060.000,00 | 15.060.000,00 | 0,00 | 4.141.500,00 | 3.765.000,00 | 3.012.000,00 | 1.506.000,00 | 2.635.500,00 |
| **Jumlah** | 341.709.463,20 | 57.258.947,84 | 284.450.515,36 | 284.450.515,36 | 0,00 | 94.127.000,05 | 69.080.761,99 | 92.290.299,31 | 24.006.964,50 | 62.204.437,35 |

Porsi basis per lini (AL / PP / MB / KA / KR): jam orang 27,938195% / 22,48595% / 18,266615% / 12,608814% / 18,700426%; jam instrumen 27,53337% / 17,946817% / 41,255703% / 0% / 13,26411%; unit dikerjakan 24,318997% / 12,560524% / 10,827684% / 4,511535% / 47,781259%; luas 27,5% / 25% / 20% / 10% / 17,5%. **Beban kapasitas menganggur = 0,00**.

Upah langsung (K-33): SDM LANGSUNG 513.231.054,40 × terserap 0,846318155 = 434.356.758,93 dibagi menurut jam orang; **beban tenaga menganggur** = 513.231.054,40 × (1 − 0,846318155) = **78.874.295,47**.

| Lini | Bahan | Upah langsung | Dinas | Subkon + lain | Overhead alokasi | Overhead mengikuti kegiatan | Beban pokok per lini |
|---|---|---|---|---|---|---|---|
| AL | 75.883.155,68 | 121.351.437,36 | 40.183.845,00 | 0,00 | 94.127.000,05 | 18.119.699,39 | 349.665.137,47 |
| PP | 61.475.598,67 | 97.669.242,81 | 19.678.400,00 | 13.282.920,00 | 69.080.761,99 | 12.946.419,36 | 274.133.342,83 |
| MB | 40.397.291,35 | 79.342.278,22 | 10.178.150,40 | 0,00 | 92.290.299,31 | 20.882.702,02 | 243.090.721,30 |
| KA | 21.137.507,55 | 54.767.236,30 | 17.891.280,00 | 0,00 | 24.006.964,50 | 3.349.247,62 | 121.152.235,96 |
| KR | 73.442.113,97 | 81.226.564,24 | 6.316.164,00 | 33.686.208,00 | 62.204.437,35 | 10.121.337,00 | 266.996.824,58 |

**Beban pokok penjualan = 349.665.137,47 + 274.133.342,83 + 243.090.721,30 + 121.152.235,96 + 266.996.824,58 + kapasitas menganggur 0,00 + tenaga menganggur 78.874.295,47 + amortisasi pengembangan 608.242,47 = 1.334.520.800,06**.

### 3.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)
- Pengiriman (K-40): ongkos kosong = 0; komisi (K-41) = 582.202.400,00 × 2% = 11.644.048,00; promosi = 20.000.000 × 1,004 = 20.080.000,00; listing 2.500.000; beban penjualan khusus engine 5.000.000.
- Piutang (K-90) per jenis = dasar tagihan × (1 + porsi kena PPN × PPN) × hari piutang ÷ hari kalender: kontrak korporasi 624.912.090,71 × (1 + 100% × 11%) × 45 ÷ 31 = 1.006.914.804,22; pelanggan per order 550.860.232,26 × (1 + 100% × 11%) × 14 ÷ 31 = 276.140.903,53; instansi pemerintah 129.171.612,34 × (1 + 100% × 11%) × 60 ÷ 31 = 277.510.625,21; klinik mitra 622.112.014,45 × (1 + 20% × 11%) × 30 ÷ 31 = 615.288.850,42. Cadangan akhir 25.907.514,00 − awal 33.300.000,00 = beban kerugian piutang -7.392.486,00.
- **Beban penjualan** = 0,00 + 11.644.048,00 + 20.080.000,00 + 2.500.000 + SDM JUAL 56.632.408,00 + penyusutan JUAL 2.000.000,00 + kerugian piutang -7.392.486,00 + khusus engine 5.000.000 = **90.463.970,00**.
- Beban umum tunai = jumlah dasar 57.500.000 × 1,004 = 57.730.000,00. **Beban umum** = 57.730.000,00 + SDM UMUM 160.974.880,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 9.000.000 + amortisasi dibayar di muka 6.000.000 + biaya bersama 5.000.000 = **239.704.880,00**.
- **Lain-lain** = laba pelepasan register 0,00 + lain-lain 0 − provisi 2.000.000 = **-2.000.000,00**.
- **Laba usaha** = 2.129.008.683,30 − 1.334.520.800,06 − 90.463.970,00 − 239.704.880,00 + -2.000.000,00 = **462.319.033,24**.
- Penyusutan total (K-101) = register 63.000.000,00 + hak guna 0,00 + amortisasi pengembangan 608.242,47 = 63.608.242,47; EBITDA = 525.927.275,71.
- Beban keuangan = bunga kredit investasi 3.000.000.000 × 10% ÷ 12 = 25.000.000,00 + bunga rekening koran 300.000.000,00 × 12% ÷ 12 = 3.000.000,00 + bunga sewa 0,00 − pendapatan bunga 1.000.000 = **27.000.000,00**.
- **Laba sebelum pajak** = 462.319.033,24 − 27.000.000,00 = **435.319.033,24**.
- PPh (K-83): penghasilan kena pajak kumulatif = 435.319.033,24 + koreksi 4.000.000 − rugi fiskal awal 50.000.000 = 389.319.033,24; PPh tahun berjalan = max(0; itu) × 22% = 85.650.187,31; beban pajak kini = 85.650.187,31 − 0,00 = **85.650.187,31**.
- Pajak tangguhan (K-85): beban = 10.000.000 − 8.000.000 = 2.000.000.
- **Laba bersih** = 435.319.033,24 − 85.650.187,31 − 2.000.000 = **347.668.845,93**. Penghasilan komprehensif lain 0; laba komprehensif 347.668.845,93.

### 3.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran (dasar K-19 butir 6) = (624.912.090,71 × 100% + 550.860.232,26 × 100% + 379.171.612,34 × 100% + 622.112.014,45 × 20% + penagihan ulang dinas 25.271.056,50) × 11% = 187.510.113,42.
- Overhead tunai engine (K-66) = pool 4–10 termasuk bagian bertarif 223.047.405,38 + dinas 94.247.839,40 + subkontraktor 46.969.128,00 + biaya lain 0 = 364.264.372,78.
- Dasar pembelian non-bahan = beban umum tunai 57.730.000,00 + overhead tunai engine 364.264.372,78 + pengiriman 0,00 + promosi 20.080.000,00 + listing 2.500.000 + khusus engine 5.000.000 = 449.574.372,78.
- PPN masukan = (bahan 301.388.795,69 + non-bahan 449.574.372,78 + capex register 300.000.000) × 11% × 90% = 104.045.353,68. Kapitalisasi pengembangan tidak masuk dasar.
- Setoran = saldo kurang bayar bulan lalu = 120.000.000,00. **Saldo PPN** = 120.000.000,00 + 187.510.113,42 − 104.045.353,68 − 120.000.000,00 = **83.464.759,74**.
- **Utang PPh** = 25.000.000,00 + 85.650.187,31 − PPh 25 40.000.000 − PPh 29 0 = **70.650.187,31**.

### 3.12 Modal kerja (K-90..K-96)
- Utang usaha bahan = 301.388.795,69 × (1 + 11% × 90%) × 30 ÷ 31 = 320.541.567,55. Utang lain-lain = 449.574.372,78 × 1,099 × 20 ÷ 31 = 318.762.732,70. Akrual = (57.730.000,00 + 364.264.372,78) × 5 ÷ 31 = 68.063.608,51.
- Uang muka dinas = 94.247.839,40 × 5 ÷ 31 = 15.201.264,42. Liabilitas imbalan kerja = 300.000.000 + 9.000.000 − 0 + 0 = 309.000.000. Provisi = 15.000.000 + 2.000.000 − 0 = 17.000.000.
- **Aset modal kerja** = piutang 2.175.855.183,38 − cadangan 25.907.514,00 + persediaan 278.293.128,48 + aset kontrak 421.208.342,25 + uang muka dinas 15.201.264,42 + uang muka pemasok 15.000.000 + dibayar di muka 39.000.000 = **2.918.650.404,53**.
- **Liabilitas modal kerja** = utang bahan 320.541.567,55 + utang lain 318.762.732,70 + akrual 68.063.608,51 + THR 616.657.166,67 + gaji 115.835.774,19 + BPJS 21.804.511,10 + bonus 441.883.583,33 + imbalan kerja 309.000.000 + utang PPh 70.650.187,31 + saldo PPN 83.464.759,74 + provisi 17.000.000 + liabilitas kontrak 69.526.665,20 = **2.453.190.556,30**.

### 3.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 347.668.845,93 + penyusutan 63.608.242,47 + beban pajak tangguhan 2.000.000 − laba pelepasan 0,00 − kenaikan aset modal kerja (2.918.650.404,53 − 3.603.940.000,00) + kenaikan liabilitas modal kerja (2.453.190.556,30 − 2.169.000.000,00) − pengukuran kembali nonkas 0 = **1.382.757.240,17**.
- **Investasi** = hasil pelepasan 0 − capex 300.000.000 − kapitalisasi pengembangan 21.896.728,80 = **-321.896.728,80**.
- **Pendanaan sebelum rekening koran** = pencairan 0 − angsuran 50.000.000 − pokok sewa 0,00 + setoran modal 0 − dividen 0 = **-50.000.000,00**.
- Kas sebelum rekening koran = 1.500.000.000,00 + 1.382.757.240,17 + -321.896.728,80 + -50.000.000,00 = 2.510.860.511,37; di atas kas minimum 1.000.000.000: kelebihan 1.510.860.511,37, saldo rekening koran 300.000.000,00; dilunasi 300.000.000,00. Saldo rekening koran akhir 0,00.
- **Pendanaan** = -350.000.000,00; arus kas bersih = 710.860.511,37; **kas akhir = 2.210.860.511,37**. Uji kas metode langsung: penerimaan 2.944.981.936,29 − pengeluaran 2.234.121.424,92 memberi kas akhir 2.210.860.511,37 (selisih 0,00).

### 3.14 Neraca (K-102)
- **Jumlah aset** = kas 2.210.860.511,37 + aset modal kerja 2.918.650.404,53 + aset tetap register (5.736.000.000 − 2.817.000.000,00) + AdP 300.000.000 + hak guna 0,00 + aset pengembangan 171.288.486,33 + pajak tangguhan 8.000.000 = **8.527.799.402,23**.
- **Jumlah liabilitas** = liabilitas modal kerja 2.453.190.556,30 + kredit investasi 2.950.000.000 + rekening koran 0,00 + liabilitas sewa 0,00 = **5.403.190.556,30**.
- **Ekuitas** = modal 2.000.000.000 + saldo laba (776.940.000,00 + 347.668.845,93 − 0 = 1.124.608.845,93) + akumulasi OCI 0 = **3.124.608.845,93**. Aset − liabilitas − ekuitas = 0,00.

## 4. Hitungan tangan Februari 2027 (2027-02, 28 hari, hari kerja 24, indeks inflasi 1,010024, indeks upah 1,06)

### 4.1 Tenaga dan instrumen (K-10, K-11)
| Peran | Orang bulanan = 47 × porsi | Harian | Hari hadir | Jam tersedia reguler = (orang + harian) × jam × hadir | Jam kapasitas = reguler + lembur | Jam pekerja harian |
|---|---|---|---|---|---|---|
| analis laboratorium | 32,9 | 2 | 24 − 1,5 = 22,5 | (32,9 + 2) × 8 × 22,5 = 6.282 | 6.282 + 300 = 6.582 | 360 |
| petugas sampling | 8,46 | 2 | 24 − 1 = 23 | (8,46 + 2) × 8 × 23 = 1.924,64 | 1.924,64 + 40 = 1.964,64 | 368 |
| penyelia mutu | 5,64 | 0 | 24 − 1 = 23 | (5,64 + 0) × 8 × 23 = 1.037,76 | 1.037,76 + 20 = 1.057,76 | 0 |

| Instrumen | Jam operasi kotor | Porsi henti = (kalibrasi + henti) ÷ kotor | Jam tersedia (memo) |
|---|---|---|---|
| kromatograf gas | 3 × 12 × 24 = 864 | (20 + 30) ÷ 864 = 0,05787 | 814 |
| kromatograf cair | 3 × 12 × 24 = 864 | (20 + 40) ÷ 864 = 0,069444 | 804 |
| spektrometer serapan atom | 2 × 16 × 24 = 768 | (16 + 20) ÷ 768 = 0,046875 | 732 |
| spektrometer plasma | 1 × 16 × 24 = 384 | (12 + 16) ÷ 384 = 0,072917 | 356 |
| inkubator mikrobiologi | 4 × 24 × 24 = 2.304 | (8 + 10) ÷ 2.304 = 0,007812 | 2.286 |

### 4.2 Volume, harga, pendapatan (K-12..K-16)
| Lini | Pelanggan | Sampel masuk antrean = dikirim × (1 − tolak) | Volume uji = sampel × parameter | Ditolak kapasitas | Volume ditagih | Pendapatan kotor | Diskon | Potongan SLA = (kotor − diskon) × % | Neto |
|---|---|---|---|---|---|---|---|---|---|
| AL | kontrak korporasi | 210 × 0,97 = 203,7 | 203,7 × 8 = 1.629,6 | 0 | 1.629,6 | 1.629,6 × 119.000 = 193.922.400,00 | 19.392.240,00 | 0 | 174.530.160,00 |
| AL | pelanggan per order | 100 × 0,97 = 97 | 97 × 8 = 776 | 0 | 776 | 776 × 140.000 = 108.640.000,00 | 0,00 | 0 | 108.640.000,00 |
| AL | instansi pemerintah | 125 × 0,97 = 121,25 | 121,25 × 8 = 970 | 0 | 970 | 970 × 124.000 = 120.280.000,00 | 6.014.000,00 | (120.280.000,00 − 6.014.000,00) × 2% = 2.285.320,00 | 111.980.680,00 |
| PP | kontrak korporasi | 170 × 0,98 = 166,6 | 166,6 × 6 = 999,6 | 0 | 999,6 | 999,6 × 151.000 = 150.939.600,00 | 15.093.960,00 | 0 | 135.845.640,00 |
| PP | pelanggan per order | 85 × 0,98 = 83,3 | 83,3 × 6 = 499,8 | 0 | 499,8 | 499,8 × 178.000 = 88.964.400,00 | 0,00 | 0 | 88.964.400,00 |
| PP | instansi pemerintah | 40 × 0,98 = 39,2 | 39,2 × 6 = 235,2 | 0 | 235,2 | 235,2 × 157.000 = 36.926.400,00 | 1.846.320,00 | 0 | 35.080.080,00 |
| MB | kontrak korporasi | 240 × 0,96 = 230,4 | 230,4 × 3 = 691,2 | 0 | 691,2 | 691,2 × 173.000 = 119.577.600,00 | 9.566.208,00 | 0 | 110.011.392,00 |
| MB | pelanggan per order | 140 × 0,96 = 134,4 | 134,4 × 3 = 403,2 | 0 | 403,2 | 403,2 × 200.000 = 80.640.000,00 | 0,00 | 0 | 80.640.000,00 |
| MB | klinik mitra | 180 × 0,96 = 172,8 | 172,8 × 3 = 518,4 | 0 | 518,4 | 518,4 × 162.000 = 83.980.800,00 | 8.398.080,00 | 0 | 75.582.720,00 |
| KA | kontrak korporasi | 70 × 0,99 = 69,3 | 69,3 × 5 = 346,5 | 0 | 346,5 | 346,5 × 324.000 = 112.266.000,00 | 11.226.600,00 | 0 | 101.039.400,00 |
| KA | pelanggan per order | 35 × 0,99 = 34,65 | 34,65 × 5 = 173,25 | 0 | 173,25 | 173,25 × 378.000 = 65.488.500,00 | 0,00 | 0 | 65.488.500,00 |
| KA | instansi pemerintah | 28 × 0,99 = 27,72 | 27,72 × 5 = 138,6 | 0 | 138,6 | 138,6 × 346.000 = 47.955.600,00 | 0,00 | 0 | 47.955.600,00 |
| KR | pelanggan per order | 280 × 0,98 = 274,4 | 274,4 × 4 = 1.097,6 | 0 | 1.097,6 | 1.097,6 × 119.000 = 130.614.400,00 | 0,00 | 0 | 130.614.400,00 |
| KR | klinik mitra | 1.500 × 0,98 = 1.470 | 1.470 × 4 = 5.880 | 0 | 5.880 | 5.880 × 92.000 = 540.960.000,00 | 81.144.000,00 | (540.960.000,00 − 81.144.000,00) × 1% = 4.598.160,00 | 455.217.840,00 |

| Lini | Unit ditagih | Tanpa tagihan | Unit dikerjakan | Biaya perjalanan = unit × km × biaya per km × indeks | Penagihan ulang = biaya × porsi × ditagih ÷ dikerjakan | Subkontraktor = unit × tarif × indeks | Biaya langsung lain |
|---|---|---|---|---|---|---|---|
| AL | 3.375,6 | 30 | 3.405,6 | 3.405,6 × 1,875 × 5.000 × 1,010024 = 32.247.541,26 | 32.247.541,26 × 50% × 3.375,6 ÷ 3.405,6 = 15.981.736,01 | 3.405,6 × 0 × 1,010024 = 0,00 | 0 |
| PP | 1.734,6 | 0 | 1.734,6 | 1.734,6 × 2,222222 × 4.000 × 1,010024 = 15.573.223,38 | 15.573.223,38 × 0% × 1.734,6 ÷ 1.734,6 = 0,00 | 1.734,6 × 6.000 × 1,010024 = 10.511.925,78 | 0 |
| MB | 1.612,8 | 0 | 1.612,8 | 1.612,8 × 1,333333 × 4.000 × 1,010024 = 8.687.822,44 | 8.687.822,44 × 0% × 1.612,8 ÷ 1.612,8 = 0,00 | 1.612,8 × 0 × 1,010024 = 0,00 | 0 |
| KA | 658,35 | 0 | 658,35 | 658,35 × 5 × 4.500 × 1,010024 = 14.961.359,26 | 14.961.359,26 × 30% × 658,35 ÷ 658,35 = 4.488.407,78 | 658,35 × 0 × 1,010024 = 0,00 | 12.000.000 |
| KR | 6.977,6 | 0 | 6.977,6 | 6.977,6 × 0,1875 × 4.000 × 1,010024 = 5.285.657,60 | 5.285.657,60 × 0% × 6.977,6 ÷ 6.977,6 = 0,00 | 6.977,6 × 4.000 × 1,010024 = 28.190.173,85 | 0 |

Pendapatan neto per jenis pelanggan: kontrak korporasi 521.426.592,00; pelanggan per order 474.347.300,00; instansi pemerintah 195.016.360,00; klinik mitra 530.800.560,00. Penagihan ulang perjalanan 20.470.143,78. **Pendapatan bersih = 1.742.060.955,78**.

### 4.3 Aset kontrak, uang muka kontrak, dasar tagihan (K-19)
| Jenis | Aset kontrak = neto × hari belum ditagih ÷ hari kalender | Liabilitas awal + uang muka diterima | Diakui dari uang muka = min(itu; neto) | Liabilitas akhir | Dasar tagihan = neto − kenaikan aset kontrak − diakui | Dasar PPN = dasar tagihan + uang muka diterima |
|---|---|---|---|---|---|---|
| kontrak korporasi | 521.426.592,00 × 8 ÷ 28 = 148.979.026,29 | 0,00 + 150.000.000 = 150.000.000,00 | min(150.000.000,00; 521.426.592,00) = 150.000.000,00 | 0,00 | 521.426.592,00 − (148.979.026,29 − 161.708.553,29) − 150.000.000,00 = 384.156.119,00 | 384.156.119,00 + 150.000.000 = 534.156.119,00 |
| pelanggan per order | 474.347.300,00 × 3 ÷ 28 = 50.822.925,00 | 0,00 + 0 = 0,00 | min(0,00; 474.347.300,00) = 0,00 | 0,00 | 474.347.300,00 − (50.822.925,00 − 56.342.167,74) − 0,00 = 479.866.542,74 | 479.866.542,74 + 0 = 479.866.542,74 |
| instansi pemerintah | 195.016.360,00 × 12 ÷ 28 = 83.578.440,00 | 69.526.665,20 + 0 = 69.526.665,20 | min(69.526.665,20; 195.016.360,00) = 69.526.665,20 | 0,00 | 195.016.360,00 − (83.578.440,00 − 100.828.387,66) − 69.526.665,20 = 142.739.642,46 | 142.739.642,46 + 0 = 142.739.642,46 |
| klinik mitra | 530.800.560,00 × 5 ÷ 28 = 94.785.814,29 | 0,00 + 0 = 0,00 | min(0,00; 530.800.560,00) = 0,00 | 0,00 | 530.800.560,00 − (94.785.814,29 − 102.329.233,55) − 0,00 = 538.343.979,26 | 538.343.979,26 + 0 = 538.343.979,26 |

### 4.4 Jam dibutuhkan, utilisasi, jam orang dan jam instrumen per lini (K-21, K-22)
| Peran | Jam tertagih | Tanpa tagihan | Pekerjaan ulang | QC | Tunggu | Jam dibutuhkan | Utilisasi total = dibutuhkan ÷ reguler |
|---|---|---|---|---|---|---|---|
| analis laboratorium | 4.439,97 | 9,00 | 166,20 | 409,28 | 29,63 | 5.054,08 | 5.054,08 ÷ 6.282 = 0,804533 |
| petugas sampling | 1.240,32 | 4,69 | 49,05 | 124,37 | 6,58 | 1.425,01 | 1.425,01 ÷ 1.924,64 = 0,740405 |
| penyelia mutu | 628,66 | 1,50 | 21,55 | 54,41 | 3,29 | 709,41 | 709,41 ÷ 1.037,76 = 0,683594 |

Peran penentu: **analis laboratorium**, utilisasi 0,80453292. Porsi kapasitas orang terserap = min(1; 7.188,50 ÷ 9.604,4) = 0,748458548.

| Lini | Jam orang = unit dikerjakan × Σ jam per parameter × (1 + ulang + QC + tunggu) | Jam instrumen = unit dikerjakan × Σ jam instrumen × (1 + ulang) |
|---|---|---|
| AL | 3.405,6 × 0,50625 × 1,14 = 1.965,46 | 3.405,6 × 0,24 × 1,04 = 850,04 |
| PP | 1.734,6 × 0,76 × 1,183333 = 1.559,98 | 1.734,6 × 0,3 × 1,05 = 546,40 |
| MB | 1.612,8 × 0,75 × 1,13 = 1.366,85 | 1.612,8 × 0,8 × 1,05 = 1.354,75 |
| KA | 658,35 × 1,2 × 1,17 = 924,32 | 658,35 × 0 × 1,02 = 0,00 |
| KR | 6.977,6 × 0,18375 × 1,07 = 1.371,88 | 6.977,6 × 0,06 × 1,02 = 427,03 |

Jumlah jam orang 7.188,50 (sama dengan jumlah jam dibutuhkan); jumlah jam instrumen 3.178,22; jumlah unit dikerjakan 14.388,95; jumlah luas 800.

### 4.5 Bahan (K-23..K-25)
Pemakaian rencana = unit dikerjakan × kebutuhan per parameter × (1 + ulang) × (1 + kedaluwarsa):

| Lini | reagen kimia | standar acuan | gas instrumen | kolom dan filter |
|---|---|---|---|---|
| AL | 460,43712 | 187,716672 | 85,853814 | 4,335193 |
| PP | 473,5458 | 115,836588 | 55,186299 | 3,343962 |
| MB | 704,47104 | 35,900928 | 0 | 0 |
| KA | 13,967554 | 213,542406 | 0 | 0 |
| KR | 462,61488 | 150,883622 | 71,883235 | 5,807596 |
| **Jumlah** | 2.115,036394 | 703,880216 | 212,923348 | 13,48675 |

| Bahan | Target stok = pemakaian bulan berikut × hari stok ÷ hari kalender | Dibeli = pemakaian + target − stok awal | Stok akhir | Nilai pembelian | Harga rata-rata = (saldo awal + pembelian) ÷ (stok awal + dibeli) | Nilai dipakai | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|
| reagen kimia | 2.917,316126 × 30 ÷ 28 = 3.125,69585 | 2.115,036394 + 3.125,69585 − 2.046,809413 = 3.193,92283 | 3.125,69585 | 3.193,92283 × 45.000 = 143.726.527,36 | (91.310.544,59 + 143.726.527,36) ÷ (2.046,809413 + 3.193,92283) = 44.848,135916 | 94.855.439,65 | 140.181.632,30 |
| standar acuan | 988,120255 × 45 ÷ 28 = 1.588,05041 | 703,880216 + 1.588,05041 − 1.021,761604 = 1.270,169022 | 1.588,05041 | 1.270,169022 × 80.000 = 101.613.521,77 | (81.090.441,35 + 101.613.521,77) ÷ (1.021,761604 + 1.270,169022) = 79.716,183813 | 56.110.644,71 | 126.593.318,40 |
| gas instrumen | 295,823954 × 20 ÷ 28 = 211,302824 | 212,923348 + 211,302824 − 137,369902 = 286,85627 | 211,302824 | 286,85627 × 120.000 = 34.422.752,44 | (16.361.235,61 + 34.422.752,44) ÷ (137,369902 + 286,85627) = 119.709,700552 | 25.488.990,22 | 25.294.997,82 |
| kolom dan filter | 18,636177 × 60 ÷ 28 = 39,934666 | 13,48675 + 39,934666 − 26,103388 = 27,318028 | 39,934666 | 27,318028 × 3.500.000 = 95.613.097,86 | (89.530.906,94 + 95.613.097,86) ÷ (26,103388 + 27,318028) = 3.465.726,269605 | 46.741.385,46 | 138.402.619,34 |

| Biaya bahan per lini | reagen kimia | standar acuan | gas instrumen | kolom dan filter | Jumlah |
|---|---|---|---|---|---|
| AL | 20.649.746,54 | 14.964.056,73 | 10.277.534,34 | 15.024.590,79 | 60.915.928,40 |
| PP | 21.237.646,40 | 9.234.050,74 | 6.606.335,33 | 11.589.256,53 | 48.667.289,00 |
| MB | 31.594.212,95 | 2.861.884,98 | 0,00 | 0,00 | 34.456.097,93 |
| KA | 626.418,74 | 17.022.785,69 | 0,00 | 0,00 | 17.649.204,43 |
| KR | 20.747.415,01 | 12.027.866,58 | 8.605.120,56 | 20.127.538,13 | 61.507.940,28 |

### 4.6 SDM per kelompok (K-50..K-58)
Upah harian (K-52) = jam pekerja harian 728 × 35.000 × 1,06 = 27.008.800,00.

| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | Upah harian | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = (gaji + harian) × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 7.738.000 | 47 × 7.738.000 × 1,1 = 400.054.600 | 27.008.800,00 | 30.307.166,67 | 15.153.583,33 | 14.547.440 + 13.456.382 + 1.963.904 + 1.091.058 + 7.273.720 = 38.332.504 | 510.856.654,40 | 427.063.400,00 × 5 ÷ 28 = 76.261.321,43 | 38.332.504 × 10 ÷ 28 = 13.690.180,14 |
| TIDAK_LANGSUNG | 6.360.000 | 8 × 6.360.000 × 1,05 = 53.424.000 | 0,00 | 4.240.000,00 | 2.120.000,00 | 2.035.200 + 1.882.560 + 274.752 + 152.640 + 1.017.600 = 5.362.752 | 65.146.752,00 | 53.424.000,00 × 5 ÷ 28 = 9.540.000,00 | 5.362.752 × 10 ÷ 28 = 1.915.268,57 |
| STAF_PABRIK | 10.600.000 | 6 × 10.600.000 × 1 = 63.600.000 | 0,00 | 5.300.000,00 | 5.300.000,00 | 2.544.000 + 2.353.200 + 343.440 + 190.800 + 1.200.000 = 6.631.440 | 80.831.440,00 | 63.600.000,00 × 5 ÷ 28 = 11.357.142,86 | 6.631.440 × 10 ÷ 28 = 2.368.371,43 |
| JUAL | 7.420.000 | 6 × 7.420.000 × 1 = 44.520.000 | 0,00 | 3.710.000,00 | 3.710.000,00 | 1.780.800 + 1.647.240 + 240.408 + 133.560 + 890.400 = 4.692.408 | 56.632.408,00 | 44.520.000,00 × 5 ÷ 28 = 7.950.000,00 | 4.692.408 × 10 ÷ 28 = 1.675.860,00 |
| UMUM | 12.720.000 | 10 × 12.720.000 × 1 = 127.200.000 | 0,00 | 10.600.000,00 | 10.600.000,00 | 4.800.000 + 4.706.400 + 686.880 + 381.600 + 2.000.000 = 12.574.880 | 160.974.880,00 | 127.200.000,00 × 5 ÷ 28 = 22.714.285,71 | 12.574.880 × 10 ÷ 28 = 4.491.028,57 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 390.307.166,67 | 30.307.166,67 | 0,00 | 420.614.333,33 | 215.153.583,33 | 15.153.583,33 | 230.307.166,67 | 0,00 |
| TIDAK_LANGSUNG | 40.240.000,00 | 4.240.000,00 | 0,00 | 44.480.000,00 | 22.120.000,00 | 2.120.000,00 | 24.240.000,00 | 0,00 |
| STAF_PABRIK | 50.300.000,00 | 5.300.000,00 | 0,00 | 55.600.000,00 | 55.300.000,00 | 5.300.000,00 | 60.600.000,00 | 0,00 |
| JUAL | 35.210.000,00 | 3.710.000,00 | 0,00 | 38.920.000,00 | 38.710.000,00 | 3.710.000,00 | 42.420.000,00 | 0,00 |
| UMUM | 100.600.000,00 | 10.600.000,00 | 0,00 | 111.200.000,00 | 110.600.000,00 | 10.600.000,00 | 121.200.000,00 | 0,00 |

### 4.7 Aset pengembangan (K-28)
Dikapitalisasi = (SDM TIDAK_LANGSUNG 65.146.752,00 + STAF_PABRIK 80.831.440,00) × 1 × 20% = 29.195.638,40. Amortisasi = 21.896.728,80 ÷ 36 + 29.195.638,40 ÷ 36 = 1.419.232,42 (saldo pembuka tidak diamortisasi). Saldo akhir = 171.288.486,33 + 29.195.638,40 − 1.419.232,42 = 199.064.892,31.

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
Pool 1 = SDM TIDAK_LANGSUNG 65.146.752,00 × (1 − 20%) = 52.117.401,60; pool 2 = SDM STAF_PABRIK 80.831.440,00 × (1 − 20%) = 64.665.152,00; pool 3 = penyusutan PABRIK 92.840.483,41; pool 4–10 = dasar × 1,010024.

Bagian mengikuti kegiatan (K-29a): pemeliharaan dan kalibrasi peralatan 6.000 × 3.178,22 × 1,010024 = 19.260.458,02; kendaraan operasional 3.000 × 7.188,50 × 1,010024 = 21.781.658,27; utilitas operasi 4.000 × 3.178,22 × 1,010024 = 12.840.305,34; jumlah 53.882.421,63.

Faktor serap (K-31) = min(1; 0,80453292 ÷ 0,85) = 0,946509318.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | AL | PP | MB | KA | KR |
|---|---|---|---|---|---|---|---|---|---|---|
| upah tidak langsung | 52.117.401,60 | 10.423.480,32 | 41.693.921,28 | 39.463.684,98 | 2.230.236,30 | 13.639.999,67 | 10.826.070,92 | 9.485.736,51 | 6.414.676,85 | 9.520.681,35 |
| gaji staf penyelia | 64.665.152,00 | 0,00 | 64.665.152,00 | 61.206.168,89 | 3.458.983,11 | 16.734.807,81 | 13.282.420,86 | 11.637.975,16 | 7.870.116,34 | 11.680.848,72 |
| penyusutan peralatan layanan | 92.840.483,41 | 0,00 | 92.840.483,41 | 87.874.382,60 | 4.966.100,81 | 23.502.650,28 | 15.107.357,83 | 37.457.468,33 | 0,00 | 11.806.906,16 |
| pemeliharaan dan kalibrasi peralatan | 40.400.960,00 | 16.160.384,00 | 24.240.576,00 | 22.943.931,05 | 1.296.644,95 | 10.458.736,82 | 6.722.811,16 | 16.668.664,96 | 0,00 | 5.254.102,10 |
| kendaraan operasional | 25.250.600,00 | 12.625.300,00 | 12.625.300,00 | 11.949.964,09 | 675.335,91 | 6.719.295,28 | 5.333.106,23 | 4.672.834,75 | 3.159.978,66 | 4.690.049,18 |
| akreditasi dan lisensi layanan | 20.200.480,00 | 0,00 | 20.200.480,00 | 19.119.942,54 | 1.080.537,46 | 4.525.338,98 | 2.304.925,12 | 2.143.078,08 | 874.811,17 | 9.271.789,19 |
| utilitas operasi | 35.350.840,00 | 17.675.420,00 | 17.675.420,00 | 16.729.949,72 | 945.470,28 | 9.201.969,32 | 5.914.968,80 | 14.665.685,36 | 0,00 | 4.622.746,24 |
| asuransi operasi dan tanggung gugat | 12.120.288,00 | 0,00 | 12.120.288,00 | 11.471.965,52 | 648.322,48 | 3.136.630,54 | 2.489.544,39 | 2.181.323,42 | 1.475.107,90 | 2.189.359,28 |
| pelatihan dan sertifikasi personel | 10.100.240,00 | 0,00 | 10.100.240,00 | 9.559.971,27 | 540.268,73 | 2.613.858,78 | 2.074.620,32 | 1.817.769,52 | 1.229.256,58 | 1.824.466,07 |
| pemeliharaan fasilitas operasi | 15.150.360,00 | 0,00 | 15.150.360,00 | 14.339.956,91 | 810.403,09 | 3.943.488,15 | 3.584.989,23 | 2.867.991,38 | 1.433.995,69 | 2.509.492,46 |
| **Jumlah** | 368.196.805,01 | 56.884.584,32 | 311.312.220,69 | 294.659.917,57 | 16.652.303,12 | 94.476.775,62 | 67.640.814,87 | 103.598.527,48 | 22.457.943,18 | 63.370.440,74 |

Porsi basis per lini (AL / PP / MB / KA / KR): jam orang 27,341701% / 21,701115% / 19,014383% / 12,858371% / 19,08443%; jam instrumen 26,745736% / 17,191993% / 42,626152% / 0% / 13,436118%; unit dikerjakan 23,668162% / 12,055084% / 11,208601% / 4,575386% / 48,492767%; luas 27,5% / 25% / 20% / 10% / 17,5%. **Beban kapasitas menganggur = 16.652.303,12**.

Upah langsung (K-33): SDM LANGSUNG 510.856.654,40 × terserap 0,748458548 = 382.355.029,87 dibagi menurut jam orang; **beban tenaga menganggur** = 510.856.654,40 × (1 − 0,748458548) = **128.501.624,53**.

| Lini | Bahan | Upah langsung | Dinas | Subkon + lain | Overhead alokasi | Overhead mengikuti kegiatan | Beban pokok per lini |
|---|---|---|---|---|---|---|---|
| AL | 60.915.928,40 | 104.542.369,78 | 32.247.541,26 | 0,00 | 94.476.775,62 | 14.541.061,30 | 306.723.676,36 |
| PP | 48.667.289,00 | 82.975.303,28 | 15.573.223,38 | 10.511.925,78 | 67.640.814,87 | 10.245.623,66 | 235.614.179,98 |
| MB | 34.456.097,93 | 72.702.448,50 | 8.687.822,44 | 0,00 | 103.598.527,48 | 17.824.968,19 | 237.269.864,54 |
| KA | 17.649.204,43 | 49.164.628,68 | 14.961.359,26 | 12.000.000,00 | 22.457.943,18 | 2.800.766,45 | 119.033.902,01 |
| KR | 61.507.940,28 | 72.970.279,64 | 5.285.657,60 | 28.190.173,85 | 63.370.440,74 | 8.470.002,02 | 239.794.494,12 |

**Beban pokok penjualan = 306.723.676,36 + 235.614.179,98 + 237.269.864,54 + 119.033.902,01 + 239.794.494,12 + kapasitas menganggur 16.652.303,12 + tenaga menganggur 128.501.624,53 + amortisasi pengembangan 1.419.232,42 = 1.285.009.277,07**.

### 4.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)
- Pengiriman (K-40): ongkos kosong = 0; komisi (K-41) = 474.347.300,00 × 2% = 9.486.946,00; promosi = 20.000.000 × 1,010024 = 20.200.480,00; listing 2.500.000; beban penjualan khusus engine 0.
- Piutang (K-90) per jenis = dasar tagihan × (1 + porsi kena PPN × PPN) × hari piutang ÷ hari kalender: kontrak korporasi 384.156.119,00 × (1 + 100% × 11%) × 45 ÷ 28 = 685.307.076,58; pelanggan per order 479.866.542,74 × (1 + 100% × 11%) × 14 ÷ 28 = 266.325.931,22; instansi pemerintah 142.739.642,46 × (1 + 100% × 11%) × 60 ÷ 28 = 339.516.435,29; klinik mitra 538.343.979,26 × (1 + 20% × 11%) × 30 ÷ 28 = 589.486.657,29. Cadangan akhir 23.167.202,49 − awal 25.907.514,00 = beban kerugian piutang -2.740.311,50.
- **Beban penjualan** = 0,00 + 9.486.946,00 + 20.200.480,00 + 2.500.000 + SDM JUAL 56.632.408,00 + penyusutan JUAL 2.000.000,00 + kerugian piutang -2.740.311,50 + khusus engine 0 = **88.079.522,50**.
- Beban umum tunai = jumlah dasar 57.500.000 × 1,010024 = 58.076.380,00. **Beban umum** = 58.076.380,00 + SDM UMUM 160.974.880,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 9.000.000 + amortisasi dibayar di muka 6.000.000 + biaya bersama 5.000.000 = **240.051.260,00**.
- **Lain-lain** = laba pelepasan register 0,00 + lain-lain 3.000.000 − provisi 2.000.000 = **1.000.000,00**.
- **Laba usaha** = 1.742.060.955,78 − 1.285.009.277,07 − 88.079.522,50 − 240.051.260,00 + 1.000.000,00 = **129.920.896,22**.
- Penyusutan total (K-101) = register 70.500.000,00 + hak guna 25.340.483,41 + amortisasi pengembangan 1.419.232,42 = 97.259.715,83; EBITDA = 227.180.612,04.
- Beban keuangan = bunga kredit investasi 2.950.000.000 × 10% ÷ 12 = 24.583.333,33 + bunga rekening koran 0,00 × 12% ÷ 12 = 0,00 + bunga sewa 0,00 − pendapatan bunga 1.000.000 = **23.583.333,33**.
- **Laba sebelum pajak** = 129.920.896,22 − 23.583.333,33 = **106.337.562,88**.
- PPh (K-83): penghasilan kena pajak kumulatif = 541.656.596,12 + koreksi 8.000.000 − rugi fiskal awal 50.000.000 = 499.656.596,12; PPh tahun berjalan = max(0; itu) × 22% = 109.924.451,15; beban pajak kini = 109.924.451,15 − 85.650.187,31 = **24.274.263,83**.
- Pajak tangguhan (K-85): beban = 8.000.000 − 5.000.000 = 3.000.000.
- **Laba bersih** = 106.337.562,88 − 24.274.263,83 − 3.000.000 = **79.063.299,05**. Penghasilan komprehensif lain 0; laba komprehensif 79.063.299,05.

### 4.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran (dasar K-19 butir 6) = (534.156.119,00 × 100% + 479.866.542,74 × 100% + 142.739.642,46 × 100% + 538.343.979,26 × 20% + penagihan ulang dinas 20.470.143,78) × 11% = 141.339.136,82.
- Overhead tunai engine (K-66) = pool 4–10 termasuk bagian bertarif 212.456.189,63 + dinas 76.755.603,94 + subkontraktor 38.702.099,63 + biaya lain 12.000.000 = 339.913.893,20.
- Dasar pembelian non-bahan = beban umum tunai 58.076.380,00 + overhead tunai engine 339.913.893,20 + pengiriman 0,00 + promosi 20.200.480,00 + listing 2.500.000 + khusus engine 0 = 420.690.753,20.
- PPN masukan = (bahan 375.375.899,43 + non-bahan 420.690.753,20 + capex register 150.000.000) × 11% × 90% = 93.660.598,61. Kapitalisasi pengembangan tidak masuk dasar.
- Setoran = saldo kurang bayar bulan lalu = 83.464.759,74. **Saldo PPN** = 83.464.759,74 + 141.339.136,82 − 93.660.598,61 − 83.464.759,74 = **47.678.538,21**.
- **Utang PPh** = 70.650.187,31 + 24.274.263,83 − PPh 25 40.000.000 − PPh 29 0 = **54.924.451,15**.

### 4.12 Modal kerja (K-90..K-96)
- Utang usaha bahan = 375.375.899,43 × (1 + 11% × 90%) × 30 ÷ 28 = 442.005.121,58. Utang lain-lain = 420.690.753,20 × 1,099 × 20 ÷ 28 = 330.242.241,26. Akrual = (58.076.380,00 + 339.913.893,20) × 5 ÷ 28 = 71.069.691,64.
- Uang muka dinas = 76.755.603,94 × 5 ÷ 28 = 13.706.357,85. Liabilitas imbalan kerja = 309.000.000 + 9.000.000 − 25.000.000 + 0 = 293.000.000. Provisi = 17.000.000 + 2.000.000 − 4.000.000 = 15.000.000.
- **Aset modal kerja** = piutang 1.880.636.100,39 − cadangan 23.167.202,49 + persediaan 430.472.567,87 + aset kontrak 378.166.205,57 + uang muka dinas 13.706.357,85 + uang muka pemasok 15.000.000 + dibayar di muka 33.000.000 = **2.727.814.029,18**.
- **Liabilitas modal kerja** = utang bahan 442.005.121,58 + utang lain 330.242.241,26 + akrual 71.069.691,64 + THR 670.814.333,33 + gaji 127.822.750,00 + BPJS 24.140.708,71 + bonus 0,00 + imbalan kerja 293.000.000 + utang PPh 54.924.451,15 + saldo PPN 47.678.538,21 + provisi 15.000.000 + liabilitas kontrak 0,00 = **2.076.697.835,89**.

### 4.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 79.063.299,05 + penyusutan 97.259.715,83 + beban pajak tangguhan 3.000.000 − laba pelepasan 0,00 − kenaikan aset modal kerja (2.727.814.029,18 − 2.918.650.404,53) + kenaikan liabilitas modal kerja (2.076.697.835,89 − 2.453.190.556,30) − pengukuran kembali nonkas 0 = **-6.333.330,18**.
- **Investasi** = hasil pelepasan 0 − capex 150.000.000 − kapitalisasi pengembangan 29.195.638,40 = **-179.195.638,40**.
- **Pendanaan sebelum rekening koran** = pencairan 0 − angsuran 50.000.000 − pokok sewa 30.000.000,00 + setoran modal 300.000.000 − dividen 0 = **220.000.000,00**.
- Kas sebelum rekening koran = 2.210.860.511,37 + -6.333.330,18 + -179.195.638,40 + 220.000.000,00 = 2.245.331.542,79; di atas kas minimum, saldo rekening koran 0,00: tidak ada penarikan atau pelunasan. Saldo rekening koran akhir 0,00.
- **Pendanaan** = 220.000.000,00; arus kas bersih = 34.471.031,42; **kas akhir = 2.245.331.542,79**. Uji kas metode langsung: penerimaan 2.456.134.647,08 − pengeluaran 2.421.663.615,66 memberi kas akhir 2.245.331.542,79 (selisih 0,00).

### 4.14 Neraca (K-102)
- **Jumlah aset** = kas 2.245.331.542,79 + aset modal kerja 2.727.814.029,18 + aset tetap register (6.186.000.000 − 2.887.500.000,00) + AdP 0 + hak guna 886.916.919,22 + aset pengembangan 199.064.892,31 + pajak tangguhan 5.000.000 = **9.362.627.383,50**.
- **Jumlah liabilitas** = liabilitas modal kerja 2.076.697.835,89 + kredit investasi 2.900.000.000 + rekening koran 0,00 + liabilitas sewa 882.257.402,63 = **5.858.955.238,52**.
- **Ekuitas** = modal 2.300.000.000 + saldo laba (1.124.608.845,93 + 79.063.299,05 − 0 = 1.203.672.144,98) + akumulasi OCI 0 = **3.503.672.144,98**. Aset − liabilitas − ekuitas = 0,00.

## 5. Hitungan tangan Maret 2027 (2027-03, 31 hari, hari kerja 26, indeks inflasi 1,01507412, indeks upah 1,06)

### 5.1 Tenaga dan instrumen (K-10, K-11)
| Peran | Orang bulanan = 47 × porsi | Harian | Hari hadir | Jam tersedia reguler = (orang + harian) × jam × hadir | Jam kapasitas = reguler + lembur | Jam pekerja harian |
|---|---|---|---|---|---|---|
| analis laboratorium | 32,9 | 2 | 26 − 1,5 = 24,5 | (32,9 + 2) × 8 × 24,5 = 6.840,4 | 6.840,4 + 300 = 7.140,4 | 392 |
| petugas sampling | 8,46 | 2 | 26 − 1 = 25 | (8,46 + 2) × 8 × 25 = 2.092 | 2.092 + 40 = 2.132 | 400 |
| penyelia mutu | 5,64 | 0 | 26 − 1 = 25 | (5,64 + 0) × 8 × 25 = 1.128 | 1.128 + 20 = 1.148 | 0 |

| Instrumen | Jam operasi kotor | Porsi henti = (kalibrasi + henti) ÷ kotor | Jam tersedia (memo) |
|---|---|---|---|
| kromatograf gas | 3 × 12 × 26 = 936 | (20 + 30) ÷ 936 = 0,053419 | 886 |
| kromatograf cair | 3 × 12 × 26 = 936 | (20 + 24) ÷ 936 = 0,047009 | 892 |
| spektrometer serapan atom | 2 × 16 × 26 = 832 | (16 + 20) ÷ 832 = 0,043269 | 796 |
| spektrometer plasma | 1 × 16 × 26 = 416 | (12 + 16) ÷ 416 = 0,067308 | 388 |
| inkubator mikrobiologi | 4 × 24 × 26 = 2.496 | (8 + 10) ÷ 2.496 = 0,007212 | 2.478 |

### 5.2 Volume, harga, pendapatan (K-12..K-16)
| Lini | Pelanggan | Sampel masuk antrean = dikirim × (1 − tolak) | Volume uji = sampel × parameter | Ditolak kapasitas | Volume ditagih | Pendapatan kotor | Diskon | Potongan SLA = (kotor − diskon) × % | Neto |
|---|---|---|---|---|---|---|---|---|---|
| AL | kontrak korporasi | 280 × 0,97 = 271,6 | 271,6 × 8 = 2.172,8 | 0 | 2.172,8 | 2.172,8 × 119.000 = 258.563.200,00 | 25.856.320,00 | 0 | 232.706.880,00 |
| AL | pelanggan per order | 150 × 0,97 = 145,5 | 145,5 × 8 = 1.164 | 0 | 1.164 | 1.164 × 140.000 = 162.960.000,00 | 0,00 | 0 | 162.960.000,00 |
| AL | instansi pemerintah | 210 × 0,97 = 203,7 | 203,7 × 8 = 1.629,6 | 240 | 1.389,6 | 1.389,6 × 124.000 = 172.310.400,00 | 8.615.520,00 | (172.310.400,00 − 8.615.520,00) × 2% = 3.273.897,60 | 160.420.982,40 |
| PP | kontrak korporasi | 240 × 0,98 = 235,2 | 235,2 × 6 = 1.411,2 | 0 | 1.411,2 | 1.411,2 × 151.000 = 213.091.200,00 | 21.309.120,00 | 0 | 191.782.080,00 |
| PP | pelanggan per order | 135 × 0,98 = 132,3 | 132,3 × 6 = 793,8 | 90 | 703,8 | 703,8 × 178.000 = 125.276.400,00 | 0,00 | 0 | 125.276.400,00 |
| PP | instansi pemerintah | 70 × 0,98 = 68,6 | 68,6 × 6 = 411,6 | 0 | 411,6 | 411,6 × 157.000 = 64.621.200,00 | 3.231.060,00 | 0 | 61.390.140,00 |
| MB | kontrak korporasi | 320 × 0,96 = 307,2 | 307,2 × 3 = 921,6 | 0 | 921,6 | 921,6 × 173.000 = 159.436.800,00 | 12.754.944,00 | 0 | 146.681.856,00 |
| MB | pelanggan per order | 195 × 0,96 = 187,2 | 187,2 × 3 = 561,6 | 0 | 561,6 | 561,6 × 200.000 = 112.320.000,00 | 0,00 | 0 | 112.320.000,00 |
| MB | klinik mitra | 240 × 0,96 = 230,4 | 230,4 × 3 = 691,2 | 0 | 691,2 | 691,2 × 162.000 = 111.974.400,00 | 11.197.440,00 | 0 | 100.776.960,00 |
| KA | kontrak korporasi | 100 × 0,99 = 99 | 99 × 5 = 495 | 0 | 495 | 495 × 324.000 = 160.380.000,00 | 16.038.000,00 | 0 | 144.342.000,00 |
| KA | pelanggan per order | 50 × 0,99 = 49,5 | 49,5 × 5 = 247,5 | 0 | 247,5 | 247,5 × 378.000 = 93.555.000,00 | 0,00 | 0 | 93.555.000,00 |
| KA | instansi pemerintah | 42 × 0,99 = 41,58 | 41,58 × 5 = 207,9 | 0 | 207,9 | 207,9 × 346.000 = 71.933.400,00 | 0,00 | 0 | 71.933.400,00 |
| KR | pelanggan per order | 390 × 0,98 = 382,2 | 382,2 × 4 = 1.528,8 | 120 | 1.408,8 | 1.408,8 × 119.000 = 167.647.200,00 | 0,00 | 0 | 167.647.200,00 |
| KR | klinik mitra | 2.000 × 0,98 = 1.960 | 1.960 × 4 = 7.840 | 0 | 7.840 | 7.840 × 92.000 = 721.280.000,00 | 108.192.000,00 | (721.280.000,00 − 108.192.000,00) × 1% = 6.130.880,00 | 606.957.120,00 |

| Lini | Unit ditagih | Tanpa tagihan | Unit dikerjakan | Biaya perjalanan = unit × km × biaya per km × indeks | Penagihan ulang = biaya × porsi × ditagih ÷ dikerjakan | Subkontraktor = unit × tarif × indeks | Biaya langsung lain |
|---|---|---|---|---|---|---|---|
| AL | 4.726,4 | 40 | 4.766,4 | 4.766,4 × 1,875 × 5.000 × 1,01507412 = 45.358.587,05 | 45.358.587,05 × 50% × 4.726,4 ÷ 4.766,4 = 22.488.967,13 | 4.766,4 × 0 × 1,01507412 = 0,00 | 15.000.000 |
| PP | 2.526,6 | 0 | 2.526,6 | 2.526,6 × 2,222222 × 4.000 × 1,01507412 = 22.797.211,30 | 22.797.211,30 × 0% × 2.526,6 ÷ 2.526,6 = 0,00 | 2.526,6 × 6.000 × 1,01507412 = 15.388.117,63 | 0 |
| MB | 2.174,4 | 0 | 2.174,4 | 2.174,4 × 1,333333 × 4.000 × 1,01507412 = 11.771.611,55 | 11.771.611,55 × 0% × 2.174,4 ÷ 2.174,4 = 0,00 | 2.174,4 × 0 × 1,01507412 = 0,00 | 0 |
| KA | 950,4 | 0 | 950,4 | 950,4 × 5 × 4.500 × 1,01507412 = 21.706.344,98 | 21.706.344,98 × 30% × 950,4 ÷ 950,4 = 6.511.903,49 | 950,4 × 0 × 1,01507412 = 0,00 | 0 |
| KR | 9.248,8 | 0 | 9.248,8 | 9.248,8 × 0,1875 × 4.000 × 1,01507412 = 7.041.163,14 | 7.041.163,14 × 0% × 9.248,8 ÷ 9.248,8 = 0,00 | 9.248,8 × 4.000 × 1,01507412 = 37.552.870,08 | 0 |

Pendapatan neto per jenis pelanggan: kontrak korporasi 715.512.816,00; pelanggan per order 661.758.600,00; instansi pemerintah 293.744.522,40; klinik mitra 707.734.080,00. Penagihan ulang perjalanan 29.000.870,62. **Pendapatan bersih = 2.407.750.889,02**.

### 5.3 Aset kontrak, uang muka kontrak, dasar tagihan (K-19)
| Jenis | Aset kontrak = neto × hari belum ditagih ÷ hari kalender | Liabilitas awal + uang muka diterima | Diakui dari uang muka = min(itu; neto) | Liabilitas akhir | Dasar tagihan = neto − kenaikan aset kontrak − diakui | Dasar PPN = dasar tagihan + uang muka diterima |
|---|---|---|---|---|---|---|
| kontrak korporasi | 715.512.816,00 × 8 ÷ 31 = 184.648.468,65 | 0,00 + 0 = 0,00 | min(0,00; 715.512.816,00) = 0,00 | 0,00 | 715.512.816,00 − (184.648.468,65 − 148.979.026,29) − 0,00 = 679.843.373,64 | 679.843.373,64 + 0 = 679.843.373,64 |
| pelanggan per order | 661.758.600,00 × 3 ÷ 31 = 64.041.154,84 | 0,00 + 0 = 0,00 | min(0,00; 661.758.600,00) = 0,00 | 0,00 | 661.758.600,00 − (64.041.154,84 − 50.822.925,00) − 0,00 = 648.540.370,16 | 648.540.370,16 + 0 = 648.540.370,16 |
| instansi pemerintah | 293.744.522,40 × 12 ÷ 31 = 113.707.557,06 | 0,00 + 0 = 0,00 | min(0,00; 293.744.522,40) = 0,00 | 0,00 | 293.744.522,40 − (113.707.557,06 − 83.578.440,00) − 0,00 = 263.615.405,34 | 263.615.405,34 + 0 = 263.615.405,34 |
| klinik mitra | 707.734.080,00 × 5 ÷ 31 = 114.150.658,06 | 0,00 + 0 = 0,00 | min(0,00; 707.734.080,00) = 0,00 | 0,00 | 707.734.080,00 − (114.150.658,06 − 94.785.814,29) − 0,00 = 688.369.236,22 | 688.369.236,22 + 0 = 688.369.236,22 |

### 5.4 Jam dibutuhkan, utilisasi, jam orang dan jam instrumen per lini (K-21, K-22)
| Peran | Jam tertagih | Tanpa tagihan | Pekerjaan ulang | QC | Tunggu | Jam dibutuhkan | Utilisasi total = dibutuhkan ÷ reguler |
|---|---|---|---|---|---|---|---|
| analis laboratorium | 6.174,03 | 12,00 | 231,88 | 575,00 | 42,77 | 7.035,68 | 7.035,68 ÷ 6.840,4 = 1,028548 |
| petugas sampling | 1.740,54 | 6,25 | 68,99 | 175,70 | 9,50 | 2.000,97 | 2.000,97 ÷ 2.092 = 0,956487 |
| penyelia mutu | 869,14 | 2,00 | 30,00 | 76,12 | 4,75 | 982,01 | 982,01 ÷ 1.128 = 0,870576 |

Peran penentu: **analis laboratorium**, utilisasi 1,028547701. Porsi kapasitas orang terserap = min(1; 10.018,66 ÷ 10.420,4) = 0,961446729.

| Lini | Jam orang = unit dikerjakan × Σ jam per parameter × (1 + ulang + QC + tunggu) | Jam instrumen = unit dikerjakan × Σ jam instrumen × (1 + ulang) |
|---|---|---|
| AL | 4.766,4 × 0,50625 × 1,14 = 2.750,81 | 4.766,4 × 0,24 × 1,04 = 1.189,69 |
| PP | 2.526,6 × 0,76 × 1,183333 = 2.272,26 | 2.526,6 × 0,3 × 1,05 = 795,88 |
| MB | 2.174,4 × 0,75 × 1,13 = 1.842,80 | 2.174,4 × 0,8 × 1,05 = 1.826,50 |
| KA | 950,4 × 1,2 × 1,17 = 1.334,36 | 950,4 × 0 × 1,02 = 0,00 |
| KR | 9.248,8 × 0,18375 × 1,07 = 1.818,43 | 9.248,8 × 0,06 × 1,02 = 566,03 |

Jumlah jam orang 10.018,66 (sama dengan jumlah jam dibutuhkan); jumlah jam instrumen 4.378,10; jumlah unit dikerjakan 19.666,6; jumlah luas 800.

### 5.5 Bahan (K-23..K-25)
Pemakaian rencana = unit dikerjakan × kebutuhan per parameter × (1 + ulang) × (1 + kedaluwarsa):

| Lini | reagen kimia | standar acuan | gas instrumen | kolom dan filter |
|---|---|---|---|---|
| AL | 644,41728 | 262,723968 | 120,159037 | 6,067437 |
| PP | 689,7618 | 168,726348 | 80,383779 | 4,870779 |
| MB | 949,77792 | 48,402144 | 0 | 0 |
| KA | 20,163686 | 308,271744 | 0 | 0 |
| KR | 613,19544 | 199,996051 | 95,281138 | 7,697961 |
| **Jumlah** | 2.917,316126 | 988,120255 | 295,823954 | 18,636177 |

| Bahan | Target stok = pemakaian bulan berikut × hari stok ÷ hari kalender | Dibeli = pemakaian + target − stok awal | Stok akhir | Nilai pembelian | Harga rata-rata = (saldo awal + pembelian) ÷ (stok awal + dibeli) | Nilai dipakai | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|
| reagen kimia | 2.917,316126 × 30 ÷ 31 = 2.823,209155 | 2.917,316126 + 2.823,209155 − 3.125,69585 = 2.614,829431 | 2.823,209155 | 2.614,829431 × 47.000 = 122.896.983,27 | (140.181.632,30 + 122.896.983,27) ÷ (3.125,69585 + 2.614,829431) = 45.828,317565 | 133.695.689,88 | 129.382.925,69 |
| standar acuan | 988,120255 × 45 ÷ 31 = 1.434,368112 | 988,120255 + 1.434,368112 − 1.588,05041 = 834,437957 | 1.434,368112 | 834,437957 × 80.000 = 66.755.036,60 | (126.593.318,40 + 66.755.036,60) ÷ (1.588,05041 + 834,437957) = 79.813,945686 | 78.865.776,38 | 114.482.578,62 |
| gas instrumen | 295,823954 × 20 ÷ 31 = 190,854164 | 295,823954 + 190,854164 − 211,302824 = 275,375294 | 190,854164 | 275,375294 × 120.000 = 33.045.035,23 | (25.294.997,82 + 33.045.035,23) ÷ (211,302824 + 275,375294) = 119.873,959624 | 35.461.588,72 | 22.878.444,34 |
| kolom dan filter | 18,636177 × 60 ÷ 31 = 36,07002 | 18,636177 + 36,07002 − 39,934666 = 14,771532 | 36,07002 | 14,771532 × 3.500.000 = 51.700.362,67 | (138.402.619,34 + 51.700.362,67) ÷ (39,934666 + 14,771532) = 3.474.980,714861 | 64.760.356,51 | 125.342.625,50 |

| Biaya bahan per lini | reagen kimia | standar acuan | gas instrumen | kolom dan filter | Jumlah |
|---|---|---|---|---|---|
| AL | 29.532.559,75 | 20.969.036,51 | 14.403.939,60 | 21.084.224,98 | 85.989.760,85 |
| PP | 31.610.622,81 | 13.466.715,58 | 9.635.921,88 | 16.925.864,76 | 71.639.125,03 |
| MB | 43.526.724,13 | 3.863.166,09 | 0,00 | 0,00 | 47.389.890,23 |
| KA | 924.067,82 | 24.604.384,23 | 0,00 | 0,00 | 25.528.452,06 |
| KR | 28.101.715,35 | 15.962.473,97 | 11.421.727,24 | 26.750.266,77 | 82.236.183,33 |

### 5.6 SDM per kelompok (K-50..K-58)
Upah harian (K-52) = jam pekerja harian 792 × 35.000 × 1,06 = 29.383.200,00.

| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | Upah harian | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = (gaji + harian) × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 7.738.000 | 47 × 7.738.000 × 1,1 = 400.054.600 | 29.383.200,00 | 30.307.166,67 | 15.153.583,33 | 14.547.440 + 13.456.382 + 1.963.904 + 1.091.058 + 7.273.720 = 38.332.504 | 513.231.054,40 | 429.437.800,00 × 5 ÷ 31 = 69.264.161,29 | 38.332.504 × 10 ÷ 31 = 12.365.324,00 |
| TIDAK_LANGSUNG | 6.360.000 | 8 × 6.360.000 × 1,05 = 53.424.000 | 0,00 | 4.240.000,00 | 2.120.000,00 | 2.035.200 + 1.882.560 + 274.752 + 152.640 + 1.017.600 = 5.362.752 | 65.146.752,00 | 53.424.000,00 × 5 ÷ 31 = 8.616.774,19 | 5.362.752 × 10 ÷ 31 = 1.729.920,00 |
| STAF_PABRIK | 10.600.000 | 6 × 10.600.000 × 1 = 63.600.000 | 0,00 | 5.300.000,00 | 5.300.000,00 | 2.544.000 + 2.353.200 + 343.440 + 190.800 + 1.200.000 = 6.631.440 | 80.831.440,00 | 63.600.000,00 × 5 ÷ 31 = 10.258.064,52 | 6.631.440 × 10 ÷ 31 = 2.139.174,19 |
| JUAL | 7.420.000 | 6 × 7.420.000 × 1 = 44.520.000 | 0,00 | 3.710.000,00 | 3.710.000,00 | 1.780.800 + 1.647.240 + 240.408 + 133.560 + 890.400 = 4.692.408 | 56.632.408,00 | 44.520.000,00 × 5 ÷ 31 = 7.180.645,16 | 4.692.408 × 10 ÷ 31 = 1.513.680,00 |
| UMUM | 12.720.000 | 10 × 12.720.000 × 1 = 127.200.000 | 0,00 | 10.600.000,00 | 10.600.000,00 | 4.800.000 + 4.706.400 + 686.880 + 381.600 + 2.000.000 = 12.574.880 | 160.974.880,00 | 127.200.000,00 × 5 ÷ 31 = 20.516.129,03 | 12.574.880 × 10 ÷ 31 = 4.056.412,90 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 420.614.333,33 | 30.307.166,67 | 450.921.500,00 | 0,00 | 0,00 | 15.153.583,33 | 0,00 | 15.153.583,33 |
| TIDAK_LANGSUNG | 44.480.000,00 | 4.240.000,00 | 48.720.000,00 | 0,00 | 0,00 | 2.120.000,00 | 0,00 | 2.120.000,00 |
| STAF_PABRIK | 55.600.000,00 | 5.300.000,00 | 60.900.000,00 | 0,00 | 0,00 | 5.300.000,00 | 0,00 | 5.300.000,00 |
| JUAL | 38.920.000,00 | 3.710.000,00 | 42.630.000,00 | 0,00 | 0,00 | 3.710.000,00 | 0,00 | 3.710.000,00 |
| UMUM | 111.200.000,00 | 10.600.000,00 | 121.800.000,00 | 0,00 | 0,00 | 10.600.000,00 | 0,00 | 10.600.000,00 |

### 5.7 Aset pengembangan (K-28)
Dikapitalisasi = (SDM TIDAK_LANGSUNG 65.146.752,00 + STAF_PABRIK 80.831.440,00) × 1 × 10% = 14.597.819,20. Amortisasi = 21.896.728,80 ÷ 36 + 29.195.638,40 ÷ 36 + 14.597.819,20 ÷ 36 = 1.824.727,40 (saldo pembuka tidak diamortisasi). Saldo akhir = 199.064.892,31 + 14.597.819,20 − 1.824.727,40 = 211.837.984,11.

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
Pool 1 = SDM TIDAK_LANGSUNG 65.146.752,00 × (1 − 10%) = 58.632.076,80; pool 2 = SDM STAF_PABRIK 80.831.440,00 × (1 − 10%) = 72.748.296,00; pool 3 = penyusutan PABRIK 92.840.483,41; pool 4–10 = dasar × 1,01507412.

Bagian mengikuti kegiatan (K-29a): pemeliharaan dan kalibrasi peralatan 6.000 × 4.378,10 × 1,01507412 = 26.664.545,58; kendaraan operasional 3.000 × 10.018,66 × 1,01507412 = 30.509.045,90; utilitas operasi 4.200 × 4.378,10 × 1,01507412 = 18.665.181,90; jumlah 75.838.773,38.

Faktor serap (K-31) = min(1; 1,028547701 ÷ 0,85) = 1.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | AL | PP | MB | KA | KR |
|---|---|---|---|---|---|---|---|---|---|---|
| upah tidak langsung | 58.632.076,80 | 11.726.415,36 | 46.905.661,44 | 46.905.661,44 | 0,00 | 16.098.523,09 | 13.297.893,29 | 10.784.619,02 | 7.809.067,86 | 10.641.973,54 |
| gaji staf penyelia | 72.748.296,00 | 0,00 | 72.748.296,00 | 72.748.296,00 | 0,00 | 19.974.392,63 | 16.499.485,10 | 13.381.116,61 | 9.689.173,76 | 13.204.127,91 |
| penyusutan peralatan layanan | 92.840.483,41 | 0,00 | 92.840.483,41 | 92.840.483,41 | 0,00 | 25.228.258,88 | 16.877.155,72 | 38.732.090,46 | 0,00 | 12.002.978,34 |
| pemeliharaan dan kalibrasi peralatan | 40.602.964,80 | 16.241.185,92 | 24.361.778,88 | 24.361.778,88 | 0,00 | 11.033.356,03 | 7.381.074,88 | 16.939.137,41 | 0,00 | 5.249.396,48 |
| kendaraan operasional | 25.376.853,00 | 12.688.426,50 | 12.688.426,50 | 12.688.426,50 | 0,00 | 6.967.685,20 | 5.755.530,11 | 4.667.746,84 | 3.379.883,13 | 4.606.007,72 |
| akreditasi dan lisensi layanan | 20.301.482,40 | 0,00 | 20.301.482,40 | 20.301.482,40 | 0,00 | 4.920.270,19 | 2.608.164,37 | 2.244.594,56 | 981.081,07 | 9.547.372,22 |
| utilitas operasi | 35.527.594,20 | 17.763.797,10 | 17.763.797,10 | 17.763.797,10 | 0,00 | 9.654.186,53 | 6.458.440,52 | 14.821.745,23 | 0,00 | 4.593.221,92 |
| asuransi operasi dan tanggung gugat | 12.180.889,44 | 0,00 | 12.180.889,44 | 12.180.889,44 | 0,00 | 3.344.488,90 | 2.762.654,45 | 2.240.518,49 | 1.622.343,90 | 2.210.883,70 |
| pelatihan dan sertifikasi personel | 10.150.741,20 | 0,00 | 10.150.741,20 | 10.150.741,20 | 0,00 | 2.787.074,08 | 2.302.212,04 | 1.867.098,74 | 1.351.953,25 | 1.842.403,09 |
| pemeliharaan fasilitas operasi | 15.226.111,80 | 0,00 | 15.226.111,80 | 15.226.111,80 | 0,00 | 4.187.180,75 | 3.806.527,95 | 3.045.222,36 | 1.522.611,18 | 2.664.569,56 |
| **Jumlah** | 383.587.493,05 | 58.419.824,88 | 325.167.668,17 | 325.167.668,17 | 0,00 | 104.195.416,27 | 77.749.138,44 | 108.723.889,71 | 26.356.114,14 | 66.562.934,48 |

Porsi basis per lini (AL / PP / MB / KA / KR): jam orang 27,456853% / 22,680236% / 18,393718% / 13,318764% / 18,150429%; jam instrumen 27,173769% / 18,17866% / 41,718967% / 0% / 12,928604%; unit dikerjakan 24,236014% / 12,847162% / 11,056309% / 4,832559% / 47,027956%; luas 27,5% / 25% / 20% / 10% / 17,5%. **Beban kapasitas menganggur = 0,00**.

Upah langsung (K-33): SDM LANGSUNG 513.231.054,40 × terserap 0,961446729 = 493.444.318,23 dibagi menurut jam orang; **beban tenaga menganggur** = 513.231.054,40 × (1 − 0,961446729) = **19.786.736,17**.

| Lini | Bahan | Upah langsung | Dinas | Subkon + lain | Overhead alokasi | Overhead mengikuti kegiatan | Beban pokok per lini |
|---|---|---|---|---|---|---|---|
| AL | 85.989.760,85 | 135.484.280,66 | 45.358.587,05 | 15.000.000,00 | 104.195.416,27 | 20.694.619,48 | 406.722.664,31 |
| PP | 71.639.125,03 | 111.914.335,10 | 22.797.211,30 | 15.388.117,63 | 77.749.138,44 | 15.159.860,55 | 314.647.788,05 |
| MB | 47.389.890,23 | 90.762.757,67 | 11.771.611,55 | 0,00 | 108.723.889,71 | 24.522.841,91 | 283.170.991,06 |
| KA | 25.528.452,06 | 65.720.683,56 | 21.706.344,98 | 0,00 | 26.356.114,14 | 4.063.427,78 | 143.375.022,52 |
| KR | 82.236.183,33 | 89.562.261,25 | 7.041.163,14 | 37.552.870,08 | 66.562.934,48 | 11.398.023,66 | 294.353.435,95 |

**Beban pokok penjualan = 406.722.664,31 + 314.647.788,05 + 283.170.991,06 + 143.375.022,52 + 294.353.435,95 + kapasitas menganggur 0,00 + tenaga menganggur 19.786.736,17 + amortisasi pengembangan 1.824.727,40 = 1.463.881.365,46**.

### 5.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)
- Pengiriman (K-40): ongkos kosong = 0; komisi (K-41) = 661.758.600,00 × 2% = 13.235.172,00; promosi = 20.000.000 × 1,01507412 = 20.301.482,40; listing 2.500.000; beban penjualan khusus engine 7.000.000.
- Piutang (K-90) per jenis = dasar tagihan × (1 + porsi kena PPN × PPN) × hari piutang ÷ hari kalender: kontrak korporasi 679.843.373,64 × (1 + 100% × 11%) × 45 ÷ 31 = 1.095.425.048,82; pelanggan per order 648.540.370,16 × (1 + 100% × 11%) × 14 ÷ 31 = 325.107.011,36; instansi pemerintah 263.615.405,34 × (1 + 100% × 11%) × 60 ÷ 31 = 566.347.935,35; klinik mitra 688.369.236,22 × (1 + 20% × 11%) × 30 ÷ 31 = 680.819.380,08. Cadangan akhir 32.759.803,55 − awal 23.167.202,49 = beban kerugian piutang 9.592.601,05.
- **Beban penjualan** = 0,00 + 13.235.172,00 + 20.301.482,40 + 2.500.000 + SDM JUAL 56.632.408,00 + penyusutan JUAL 0,00 + kerugian piutang 9.592.601,05 + khusus engine 7.000.000 = **109.261.663,45**.
- Beban umum tunai = jumlah dasar 57.500.000 × 1,01507412 = 58.366.761,90. **Beban umum** = 58.366.761,90 + SDM UMUM 160.974.880,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 9.000.000 + amortisasi dibayar di muka 6.000.000 + biaya bersama 5.000.000 = **240.341.641,90**.
- **Lain-lain** = laba pelepasan register 10.000.000,00 + lain-lain 0 − provisi 10.000.000 = **0,00**.
- **Laba usaha** = 2.407.750.889,02 − 1.463.881.365,46 − 109.261.663,45 − 240.341.641,90 + 0,00 = **594.266.218,21**.
- Penyusutan total (K-101) = register 68.500.000,00 + hak guna 25.340.483,41 + amortisasi pengembangan 1.824.727,40 = 95.665.210,81; EBITDA = 689.931.429,02.
- Beban keuangan = bunga kredit investasi 2.900.000.000 × 10% ÷ 12 = 24.166.666,67 + bunga rekening koran 0,00 × 12% ÷ 12 = 0,00 + bunga sewa 8.822.574,03 − pendapatan bunga 1.000.000 = **31.989.240,69**.
- **Laba sebelum pajak** = 594.266.218,21 − 31.989.240,69 = **562.276.977,52**.
- PPh (K-83): penghasilan kena pajak kumulatif = 1.103.933.573,64 + koreksi 12.000.000 − rugi fiskal awal 50.000.000 = 1.065.933.573,64; PPh tahun berjalan = max(0; itu) × 22% = 234.505.386,20; beban pajak kini = 234.505.386,20 − 109.924.451,15 = **124.580.935,05**.
- Pajak tangguhan (K-85): beban = 5.000.000 − -2.000.000 = 7.000.000.
- **Laba bersih** = 562.276.977,52 − 124.580.935,05 − 7.000.000 = **430.696.042,46**. Penghasilan komprehensif lain -12.000.000; laba komprehensif 418.696.042,46.

### 5.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran (dasar K-19 butir 6) = (679.843.373,64 × 100% + 648.540.370,16 × 100% + 263.615.405,34 × 100% + 688.369.236,22 × 20% + penagihan ulang dinas 29.000.870,62) × 11% = 193.454.125,37.
- Overhead tunai engine (K-66) = pool 4–10 termasuk bagian bertarif 235.205.410,22 + dinas 108.674.918,03 + subkontraktor 52.940.987,71 + biaya lain 15.000.000 = 411.821.315,96.
- Dasar pembelian non-bahan = beban umum tunai 58.366.761,90 + overhead tunai engine 411.821.315,96 + pengiriman 0,00 + promosi 20.301.482,40 + listing 2.500.000 + khusus engine 7.000.000 = 499.989.560,26.
- PPN masukan = (bahan 274.397.417,77 + non-bahan 499.989.560,26 + capex register 0) × 11% × 90% = 76.664.310,82. Kapitalisasi pengembangan tidak masuk dasar.
- Setoran = saldo kurang bayar bulan lalu = 47.678.538,21. **Saldo PPN** = 47.678.538,21 + 193.454.125,37 − 76.664.310,82 − 47.678.538,21 = **116.789.814,55**.
- **Utang PPh** = 54.924.451,15 + 124.580.935,05 − PPh 25 40.000.000 − PPh 29 20.000.000 = **119.505.386,20**.

### 5.12 Modal kerja (K-90..K-96)
- Utang usaha bahan = 274.397.417,77 × (1 + 11% × 90%) × 30 ÷ 31 = 291.834.931,09. Utang lain-lain = 499.989.560,26 × 1,099 × 20 ÷ 31 = 354.508.726,92. Akrual = (58.366.761,90 + 411.821.315,96) × 5 ÷ 31 = 75.836.786,75.
- Uang muka dinas = 108.674.918,03 × 5 ÷ 31 = 17.528.212,59. Liabilitas imbalan kerja = 293.000.000 + 9.000.000 − 0 + 12.000.000 = 314.000.000. Provisi = 15.000.000 + 10.000.000 − 0 = 25.000.000.
- **Aset modal kerja** = piutang 2.667.699.375,61 − cadangan 32.759.803,55 + persediaan 392.086.574,14 + aset kontrak 476.547.838,61 + uang muka dinas 17.528.212,59 + uang muka pemasok 10.000.000 + dibayar di muka 27.000.000 = **3.558.102.197,40**.
- **Liabilitas modal kerja** = utang bahan 291.834.931,09 + utang lain 354.508.726,92 + akrual 75.836.786,75 + THR 0,00 + gaji 115.835.774,19 + BPJS 21.804.511,10 + bonus 36.883.583,33 + imbalan kerja 314.000.000 + utang PPh 119.505.386,20 + saldo PPN 116.789.814,55 + provisi 25.000.000 + liabilitas kontrak 0,00 = **1.471.999.514,13**.

### 5.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 430.696.042,46 + penyusutan 95.665.210,81 + beban pajak tangguhan 7.000.000 − laba pelepasan 10.000.000,00 − kenaikan aset modal kerja (3.558.102.197,40 − 2.727.814.029,18) + kenaikan liabilitas modal kerja (1.471.999.514,13 − 2.076.697.835,89) − pengukuran kembali nonkas 12.000.000 = **-923.625.236,71**.
- **Investasi** = hasil pelepasan 150.000.000 − capex 0 − kapitalisasi pengembangan 14.597.819,20 = **135.402.180,80**.
- **Pendanaan sebelum rekening koran** = pencairan 0 − angsuran 50.000.000 − pokok sewa 21.177.425,97 + setoran modal 0 − dividen 400.000.000 = **-471.177.425,97**.
- Kas sebelum rekening koran = 2.245.331.542,79 + -923.625.236,71 + 135.402.180,80 + -471.177.425,97 = 985.931.060,90; di bawah kas minimum 1.000.000.000: ditarik 14.068.939,10 (sisa plafon 1.000.000.000,00). Saldo rekening koran akhir 14.068.939,10.
- **Pendanaan** = -457.108.486,88; arus kas bersih = -1.245.331.542,79; **kas akhir = 1.000.000.000,00**. Uji kas metode langsung: penerimaan 1.880.829.045,23 − pengeluaran 3.126.160.588,02 memberi kas akhir 1.000.000.000,00 (selisih 0,00).

### 5.14 Neraca (K-102)
- **Jumlah aset** = kas 1.000.000.000,00 + aset modal kerja 3.558.102.197,40 + aset tetap register (5.946.000.000 − 2.856.000.000,00) + AdP 0 + hak guna 861.576.435,82 + aset pengembangan 211.837.984,11 + pajak tangguhan -2.000.000 = **8.719.516.617,33**.
- **Jumlah liabilitas** = liabilitas modal kerja 1.471.999.514,13 + kredit investasi 2.850.000.000 + rekening koran 14.068.939,10 + liabilitas sewa 861.079.976,66 = **5.197.148.429,89**.
- **Ekuitas** = modal 2.300.000.000 + saldo laba (1.203.672.144,98 + 430.696.042,46 − 400.000.000 = 1.234.368.187,44) + akumulasi OCI -12.000.000 = **3.522.368.187,44**. Aset − liabilitas − ekuitas = 0,00.

## 6. Ringkasan pos laporan (sama dengan `kunci.csv`, dibulatkan)

| Pos | Label | Januari | Februari | Maret |
|---|---|---|---|---|
| L1.13.PPH_YTD | PPh badan tahun berjalan | 85.650.187 | 109.924.451 | 234.505.386 |
| L1.13.PPH | Beban PPh badan bulan ini | 85.650.187 | 24.274.264 | 124.580.935 |
| L1.13.PAJAK_TANGGUHAN | Beban (manfaat) pajak tangguhan | 2.000.000 | 3.000.000 | 7.000.000 |
| L1.13.UTANG_PPH | Utang (lebih bayar) PPh badan | 70.650.187 | 54.924.451 | 119.505.386 |
| L1.13.PPH_FINAL | Beban PPh final | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | Utang (dibayar di muka) PPh final | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | PPN keluaran | 187.510.113 | 141.339.137 | 193.454.125 |
| L1.13.DASAR_BELI_LAIN | Pembelian non-bahan kena PPN | 449.574.373 | 420.690.753 | 499.989.560 |
| L1.13.PPN_MASUKAN | PPN masukan | 104.045.354 | 93.660.599 | 76.664.311 |
| L1.13.SETOR_PPN | Setoran PPN | 120.000.000 | 83.464.760 | 47.678.538 |
| L1.13.SALDO_PPN | Saldo PPN kurang (lebih) bayar | 83.464.760 | 47.678.538 | 116.789.815 |
| L1.13.OCI_UKUR_ULANG | OCI pengukuran kembali imbalan kerja | 0 | 0 | -12.000.000 |
| L1.13.OCI_LINDUNG | OCI lindung nilai arus kas | 0 | 0 | 0 |
| L1.13.OCI | Penghasilan komprehensif lain | 0 | 0 | -12.000.000 |
| L1.13.AKUM_OCI | Akumulasi penghasilan komprehensif lain | 0 | 0 | -12.000.000 |
| L1.13.MODAL | Modal disetor | 2.000.000.000 | 2.300.000.000 | 2.300.000.000 |
| L1.13.SALDO_LABA | Saldo laba | 1.124.608.846 | 1.203.672.145 | 1.234.368.187 |
| L1.15.PENDAPATAN | Pendapatan bersih | 2.129.008.683 | 1.742.060.956 | 2.407.750.889 |
| L1.15.HPP | Beban pokok penjualan | 1.334.520.800 | 1.285.009.277 | 1.463.881.365 |
| L1.15.LABA_KOTOR | Laba kotor | 794.487.883 | 457.051.679 | 943.869.524 |
| L1.15.BEBAN_JUAL | Beban penjualan | 90.463.970 | 88.079.522 | 109.261.663 |
| L1.15.BEBAN_UMUM | Beban umum dan administrasi | 239.704.880 | 240.051.260 | 240.341.642 |
| L1.15.LAIN | Pendapatan (beban) lain-lain | -2.000.000 | 1.000.000 | 0 |
| L1.15.EBIT | Laba usaha | 462.319.033 | 129.920.896 | 594.266.218 |
| L1.15.PENY_TOTAL | Penyusutan | 63.608.242 | 97.259.716 | 95.665.211 |
| L1.15.EBITDA | Laba usaha sebelum penyusutan (EBITDA) | 525.927.276 | 227.180.612 | 689.931.429 |
| L1.15.KEUANGAN | Beban keuangan bersih | 27.000.000 | 23.583.333 | 31.989.241 |
| L1.15.LSP | Laba sebelum pajak | 435.319.033 | 106.337.563 | 562.276.978 |
| L1.15.LABA_BERSIH | Laba bersih | 347.668.846 | 79.063.299 | 430.696.042 |
| L1.15.LABA_KOMPREHENSIF | Laba komprehensif | 347.668.846 | 79.063.299 | 418.696.042 |
| L1.15.KAS | Kas dan setara kas | 2.210.860.511 | 2.245.331.543 | 1.000.000.000 |
| L1.15.MK_ASET | Aset modal kerja | 2.918.650.405 | 2.727.814.029 | 3.558.102.197 |
| L1.15.MK_LIAB | Liabilitas modal kerja | 2.453.190.556 | 2.076.697.836 | 1.471.999.514 |
| L1.15.TOTAL_ASET | Jumlah aset | 8.527.799.402 | 9.362.627.383 | 8.719.516.617 |
| L1.15.TOTAL_LIAB | Jumlah liabilitas | 5.403.190.556 | 5.858.955.239 | 5.197.148.430 |
| L1.15.EKUITAS | Ekuitas | 3.124.608.846 | 3.503.672.145 | 3.522.368.187 |
| L1.15.AK_OPERASI | Arus kas operasi | 1.382.757.240 | -6.333.330 | -923.625.237 |
| L1.15.AK_INVESTASI | Arus kas investasi | -321.896.729 | -179.195.638 | 135.402.181 |
| L1.15.AK_PENDANAAN_DASAR | Arus kas pendanaan sebelum rekening koran | -50.000.000 | 220.000.000 | -471.177.426 |
| L1.15.AK_PENDANAAN | Arus kas pendanaan | -350.000.000 | 220.000.000 | -457.108.487 |
| L1.15.ARUS_KAS_BERSIH | Arus kas bersih | 710.860.511 | 34.471.031 | -1.245.331.543 |

## 7. Pemeriksaan identitas (semua harus nol)

| Identitas | Januari | Februari | Maret |
|---|---|---|---|
| aset - liabilitas - ekuitas | 0 | 0 | 0 |
| kas tidak langsung - kas langsung | 0 | 0 | 0 |
| kas awal + arus kas bersih - kas akhir | 0 | 0 | 0 |
| mutasi stok reagen kimia | 0 | 0 | 0 |
| mutasi saldo Rp reagen kimia | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata reagen kimia | 0 | 0 | 0 |
| nilai dipakai = biaya bahan semua lini reagen kimia | 0 | 0 | 0 |
| mutasi stok standar acuan | 0 | 0 | 0 |
| mutasi saldo Rp standar acuan | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata standar acuan | 0 | 0 | 0 |
| nilai dipakai = biaya bahan semua lini standar acuan | 0 | 0 | 0 |
| mutasi stok gas instrumen | 0 | 0 | 0 |
| mutasi saldo Rp gas instrumen | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata gas instrumen | 0 | 0 | 0 |
| nilai dipakai = biaya bahan semua lini gas instrumen | 0 | 0 | 0 |
| mutasi stok kolom dan filter | 0 | 0 | 0 |
| mutasi saldo Rp kolom dan filter | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata kolom dan filter | 0 | 0 | 0 |
| nilai dipakai = biaya bahan semua lini kolom dan filter | 0 | 0 | 0 |
| mutasi liabilitas kontrak kontrak korporasi | 0 | 0 | 0 |
| neto = tagihan + kenaikan aset kontrak + diakui dari uang muka kontrak korporasi | 0 | 0 | 0 |
| mutasi liabilitas kontrak pelanggan per order | 0 | 0 | 0 |
| neto = tagihan + kenaikan aset kontrak + diakui dari uang muka pelanggan per order | 0 | 0 | 0 |
| mutasi liabilitas kontrak instansi pemerintah | 0 | 0 | 0 |
| neto = tagihan + kenaikan aset kontrak + diakui dari uang muka instansi pemerintah | 0 | 0 | 0 |
| mutasi liabilitas kontrak klinik mitra | 0 | 0 | 0 |
| neto = tagihan + kenaikan aset kontrak + diakui dari uang muka klinik mitra | 0 | 0 | 0 |
| mutasi aset pengembangan | 0 | 0 | 0 |
| pool dasar - (alokasi + menganggur) | 0 | 0 | 0 |
| bagian bertarif - overhead mengikuti kegiatan | 0 | 0 | 0 |
| kontrol K-37: overhead lini + menganggur - (pool + bertarif) | 0 | 0 | 0 |
| kontrol K-37: upah lini + tenaga menganggur - SDM LANGSUNG | 0 | 0 | 0 |
| kontrol K-22: jam orang semua lini - jam dibutuhkan semua peran | 0 | 0 | 0 |
| kontrol K-28: SDM TL + SP - (pool 1 + pool 2 + kapitalisasi) | 0 | 0 | 0 |

102 butir, semua nol dalam pecahan penuh. Selain itu, di `tulis.py`: `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`; akun neraca berjumlah nol tiap bulan; jumlah akun laba rugi = −(laba bersih kumulatif) + `IDLE` + `K8_BENCH` (O.2); `AKUN:UTANG_PPN` + `AKUN:PPN_MASUK` = −saldo PPN; `AKUN:UTANG_PPH` + `AKUN:PPH25` = −utang PPh.

Angka contoh yang tertulis di KEBIJAKAN (volume dan pendapatan Januari K-12 dan K-19, upah harian K-52, nilai kini sewa K-64, utilisasi Maret K-21, faktor serap Februari K-31, laba pelepasan K-63) semuanya cocok dengan hitungan ini; diuji dengan `assert` di `tulis.py`.
