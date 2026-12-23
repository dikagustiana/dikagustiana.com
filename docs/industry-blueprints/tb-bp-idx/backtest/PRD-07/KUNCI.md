# KUNCI PRD-07: peternakan ruminansia (REKAAN)

Semua angka di dokumen ini **REKAAN**, dibuat untuk back test. Tidak ada data perusahaan, orang, merek, atau kota nyata. Dihitung tangan (skrip aritmetika penyusun, pecahan penuh) dari `KEBIJAKAN.md` PRD-07 saja; pembulatan hanya saat menulis. Angka di bawah ditampilkan dibulatkan; `kunci.csv` dan `kunci_rinci.csv` ditulis dari pecahan yang sama.

## 1. Cerita bisnis

Sebuah peternakan ruminansia rekaan menjalankan tiga kelompok ternak di tiga pen:
- **kelompok penggemukan sapi**: sapi bakalan digemukkan lalu dijual hidup atau dipotong. Pada Februari masuk 100 ekor bakalan berat. Sebagian (40%) diukur dengan nilai wajar.
- **kelompok induk perah**: induk laktasi penghasil susu; tidak ada ekor masuk; afkir kecil di Februari. Biaya pemeliharaan langsung menjadi biaya susu.
- **kelompok kambing dan domba**: dikelola bersama peternak plasma (tarif kemitraan per kg hidup dipanen); sebagian induk diperah. Pada Maret kelompok ini dipindah ke pen penggemukan karena kandangnya diperbaiki.

Produk: ternak hidup, karkas dan daging (persentase karkas 50%), susu segar mutu baik dan mutu standar. Empat kanal: pedagang ternak dan jagal, rumah potong dan pengolah daging, pengolah susu dan koperasi, ritel dan horeka. Kejadian lapis umum: kenaikan upah 5% di Januari, mesin perah baru (belanja Januari dan Februari, siap pakai Februari), sewa lahan hijauan mulai Februari, setoran modal Februari, THR dibayar Maret, kendaraan lama dijual Maret, dividen Maret.

## 2. Masukan

### 2.1 Kalender dan indeks
| Bulan | Hari kalender | Hari libur | Hari kerja | Inflasi | Indeks inflasi | Naik upah | Indeks upah |
|---|---|---|---|---|---|---|---|
| Januari 2027 | 31 | 5 | 26 | 0,4% | 1,004 | 5% | 1,05 |
| Februari 2027 | 28 | 4 | 24 | 0,6% | 1,010024 | 0% | 1,05 |
| Maret 2027 | 31 | 5 | 26 | 0,5% | 1,01507412 | 0% | 1,05 |

Indeks bulan t = hasil kali (1 + tarif) sampai dan termasuk bulan t (K-07).

### 2.2 Kelompok ternak
| Isian | kelompok penggemukan sapi | kelompok induk perah | kelompok kambing dan domba |
|---|---|---|---|
| Populasi awal (ekor) | 200 | 120 | 400 |
| Umur awal (hari) | 400 | 1500 | 300 |
| Bobot awal (kg/ekor) | 350 | 450 | 30 |
| Saldo biaya akumulasi awal (Rp) | 3.200.000.000 | 2.400.000.000 | 600.000.000 |
| Saldo penyesuaian nilai wajar awal (Rp) | 240.000.000 | 0 | 0 |
| Ekor masuk Jan / Feb / Mar | 0 / 100 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| Mati saat tiba | 1% | 0% | 0% |
| Mortalitas bulanan | 0,5% | 0,3% | 1% |
| Culling bulanan | 1% | 0,5% | 1,5% |
| Porsi dijual/dipotong Jan / Feb / Mar | 20% / 10% / 25% | 0% / 2% / 0% | 10% / 15% / 12% |
| Porsi bulan Jan / Feb / Mar | 0,5 / 0,4 / 0,5 | 0,5 / 0,5 / 0,5 | 0,5 / 0,5 / 0,5 |
| Porsi ekor laktasi | kosong | 75% | 30% |
| Liter per ekor laktasi per hari | kosong | 18 | 1,2 |
| Berat per liter (kg) | kosong | 1,03 | 1,04 |
| Umur saat masuk (hari) | 430 | kosong | kosong |
| Bobot kirim (kg/ekor) | 400 | kosong | kosong |
| Susut perjalanan | 4% | kosong | kosong |
| Harga bakalan (Rp/kg kirim) | 50.000 | kosong | kosong |
| Pertambahan bobot harian (kg) | 1,2 | 0,05 | 0,08 |
| Jam orang per ekor-hari | 0,05 | 0,25 | 0,03 |
| Luas pen (m2) | 2000 | 1500 | 1200 |
| Pen Jan / Feb / Mar | pen penggemukan / pen penggemukan / pen penggemukan | kandang induk perah / kandang induk perah / kandang induk perah | kandang kambing dan domba / kandang kambing dan domba / pen penggemukan |
| Bahan kering per ekor per hari (kg) | 9 | 16 | 1,2 |
| Porsi biaya dikapitalisasi | 100% | kosong | 60% |
| Umur afkir (hari) | kosong | 2800 | 1500 |
| Porsi nilai wajar | 40% | kosong | kosong |
| Harga wajar (Rp/kg hidup) | 56.000 | kosong | kosong |
| Biaya untuk menjual | 3% | kosong | kosong |
| Tarif kemitraan (Rp/kg hidup dipanen) | kosong | kosong | 3.000 |
| Porsi ekor culling dijual | 80% | kosong | 50% |
| Harga afkir (Rp/kg hidup) | 30.000 | kosong | 25.000 |
| Bauran mutu susu (baik / standar) | 0% / 0% | 80% / 20% | 50% / 50% |
| Bauran jual (hidup / karkas) | 60% / 40% | 0% / 100% | 70% / 30% |

Bobot tiba penggemukan = 400 × (1 − 4%) = 384 kg. Harga per ekor masuk = 50.000 × 400 = 20.000.000 (K-28, memakai bobot kirim). Hari pembayaran plasma 10; saldo awal utang plasma 2.000.000. Saldo awal ekor masuk kumulatif (memo): kelompok penggemukan sapi 220, kelompok induk perah 130, kelompok kambing dan domba 450.

### 2.3 Pen
| Pen | Jumlah pen | Kapasitas ekor per pen | Hari kosong | Anak kandang per pen | Jam kerja per orang per hari | Upah borongan (Rp/ekor-hari) |
|---|---|---|---|---|---|---|
| pen penggemukan | 4 | 80 | 2 | 0,5 | 7 | 400 |
| kandang induk perah | 2 | 75 | 1 | 2 | 7 | kosong |
| kandang kambing dan domba | 5 | 100 | 3 | 0,4 | 7 | 150 |

Utilisasi kandang normal Jan / Feb / Mar: 85% / 65% / 80%. Tarif jam harian 15.000 (harga Des 2026). Pekerja harian (memo) 3 orang.

### 2.4 Bahan
| Bahan | Kg segar per kg BK | Selisih pakai | Harga Jan / Feb / Mar | Hari stok | Stok awal | Harga awal | Saldo awal Rp |
|---|---|---|---|---|---|---|---|
| hijauan | 5 | 5% | 600 / 600 / 600 | 3 | 25.000 | 580 | 14.500.000 |
| konsentrat | 1,15 | 2% | 5.000 / 5.100 / 5.100 | 14 | 24.000 | 4.900 | 117.600.000 |
| silase | 3 | 4% | 1.200 / 1.200 / 1.200 | 30 | 160.000 | 1.150 | 184.000.000 |
| mineral dan premiks | 1 | kosong | 12.000 / 12.000 / 12.000 | 30 | 2.000 | 11.500 | 23.000.000 |
| obat dan vitamin | kosong | kosong | 8.000 / 8.000 / 8.000 | 30 | 300 | 7.800 | 2.340.000 |
| vaksin | kosong | kosong | 25.000 / 25.000 / 25.000 | 30 | 20 | 24.000 | 480.000 |
| alas kandang | kosong | kosong | 1.500 / 1.500 / 1.500 | 10 | 2.000 | 1.450 | 2.900.000 |

Porsi ransum bahan kering dan pemakaian lain per ekor-hari:
| Kelompok | hijauan | konsentrat | silase | mineral dan premiks | obat dan vitamin | vaksin | alas kandang |
|---|---|---|---|---|---|---|---|
| kelompok penggemukan sapi | 30% ransum | 50% ransum | 18% ransum | 2% ransum | 0,02 per ekor-hari | - | 0,5 per ekor-hari |
| kelompok induk perah | 40% ransum | 35% ransum | 23% ransum | 2% ransum | 0,03 per ekor-hari | 0,002 per ekor-hari | 1 per ekor-hari |
| kelompok kambing dan domba | 60% ransum | 30% ransum | 8% ransum | 2% ransum | 0,01 per ekor-hari | 0,001 per ekor-hari | 0,1 per ekor-hari |

Dosis karantina per ekor masuk (penggemukan): obat dan vitamin 2, vaksin 1.
Pemakaian per ekor-hari (K-24) = bahan kering × porsi ransum × kg segar per kg BK + obat per ekor-hari:
| Kelompok | hijauan | konsentrat | silase | mineral dan premiks | obat dan vitamin | vaksin | alas kandang |
|---|---|---|---|---|---|---|---|
| kelompok penggemukan sapi | 13,5 | 5,175 | 4,86 | 0,18 | 0,02 | 0 | 0,5 |
| kelompok induk perah | 32 | 6,44 | 11,04 | 0,32 | 0,03 | 0,002 | 1 |
| kelompok kambing dan domba | 3,6 | 0,414 | 0,288 | 0,024 | 0,01 | 0,001 | 0,1 |

### 2.5 Pool overhead peternakan (harga Des 2026)
| Pool | Dasar per bulan | Porsi variabel | Basis |
|---|---|---|---|
| SDM tidak langsung | dari lapis umum | 20% | jam orang |
| staf farm | dari lapis umum | kosong | jam orang |
| penyusutan kandang | dari lapis umum | kosong | luas |
| listrik dan air kandang | 15.000.000 | 50% | ekor-hari |
| pemeliharaan kandang | 8.000.000 | kosong | luas |
| sanitasi dan biosekuriti | 6.000.000 | 40% | ekor-hari |
| rumah tangga farm | 5.000.000 | kosong | jam orang |
| laboratorium kesehatan | 4.000.000 | kosong | keluaran kg |
| asuransi ternak | 7.000.000 | kosong | ekor-hari |

Tarif listrik dan air kandang per ekor-hari Jan / Feb / Mar: 300 / 300 / 300. Tarif sanitasi: 100 / kosong / 100. Porsi biaya bersama engine = 1.

### 2.6 Produk, kanal, harga
| Produk | Hari stok | Susut persediaan | Stok awal (kg) | Biaya per kg awal | Saldo awal Rp |
|---|---|---|---|---|---|
| ternak hidup jual | 2 | kosong | 0 | 0 | 0 |
| karkas dan daging | 5 | 1% | 800 | 95.000 | 76.000.000 |
| susu segar mutu baik | 1 | 0,5% | 1.500 | 7.000 | 10.500.000 |
| susu segar mutu standar | 1 | kosong | 400 | 7.000 | 2.800.000 |

Persentase karkas 50%, jadi susut pengolahan karkas = 1 − 50% = 50%.
| Produk | Kanal | Porsi kanal | Harga ternak Rp/kg | Harga susu Rp/liter | Harga daftar Rp/kg (K-11) | Potongan | Klaim | Retur |
|---|---|---|---|---|---|---|---|---|
| ternak hidup jual | pedagang ternak dan jagal | 80% | 60.000 | - | 60.000,0000 | 1% | 0% | 0% |
| ternak hidup jual | rumah potong dan pengolah daging | 20% | 61.000 | - | 61.000,0000 | 0% | 0% | 0% |
| karkas dan daging | rumah potong dan pengolah daging | 60% | 124.000 | - | 124.000,0000 | 0% | 0% | 0% |
| karkas dan daging | ritel dan horeka | 40% | 132.000 | - | 132.000,0000 | 2% | 0% | 1% |
| susu segar mutu baik | pengolah susu dan koperasi | 70% | - | 9.600 | 9.320,3883 | 0% | 0,5% | 0% |
| susu segar mutu baik | ritel dan horeka | 30% | - | 11.000 | 10.679,6117 | 3% | 1% | 2% |
| susu segar mutu standar | pengolah susu dan koperasi | 100% | - | 8.600 | 8.349,5146 | 0% | 0% | 0% |

Harga daftar susu per kg = harga per liter ÷ 1,03 (berat per liter kelompok induk perah).
| Kanal | Ongkos kirim Rp/kg | Komisi | Beban jual khusus Jan / Feb / Mar | Listing per bulan | Hari piutang | Cadangan kerugian | Porsi kena PPN | Piutang awal | Cadangan awal |
|---|---|---|---|---|---|---|---|---|---|
| pedagang ternak dan jagal | 0 | 1% | 0 / 0 / 0 | 0 | 7 | 0,5% | 100% | 60.000.000 | 300.000 |
| rumah potong dan pengolah daging | 300 | 0% | 0 / 0 / 0 | 0 | 14 | 0% | 100% | 90.000.000 | 0 |
| pengolah susu dan koperasi | 150 | 0% | 1.500.000 / 0 / 0 | 0 | 15 | 0% | 60% | 180.000.000 | 0 |
| ritel dan horeka | 800 | 2% | 3.000.000 / 3.000.000 / 3.000.000 | 2.000.000 | 30 | 1% | 100% | 150.000.000 | 1.500.000 |

### 2.7 Lapis umum
| Kelompok SDM | Orang | Gaji pokok | Tunjangan | Lembur | Utang gaji awal | Utang BPJS awal | Utang THR awal |
|---|---|---|---|---|---|---|---|
| LANGSUNG | 8 | 3.600.000 | 400.000 | 10% | 6.000.000 | 1.000.000 | 24.000.000 |
| TIDAK_LANGSUNG | 2 | 4.200.000 | 300.000 | 5% | 1.500.000 | 300.000 | 6.750.000 |
| STAF_PABRIK | 3 | 7.000.000 | 1.000.000 | 0% | 4.000.000 | 800.000 | 18.000.000 |
| JUAL | 3 | 4.500.000 | 500.000 | 0% | 2.500.000 | 500.000 | 11.250.000 |
| UMUM | 5 | 8.000.000 | 2.000.000 | 0% | 8.000.000 | 1.500.000 | 37.500.000 |

THR 1× dibayar bulan 3; bonus 1× dibayar bulan 12; utang THR awal = orang × (gaji + tunjangan lama) × 9 ÷ 12. BPJS: Kesehatan 4% (batas 12.000.000), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10.000.000). Hari gaji belum dibayar 5, hari BPJS belum disetor 10, hari akrual 5. Imbalan kerja 4.000.000 per bulan; pesangon Februari 6.000.000; pengukuran kembali Maret 6.000.000 (rugi).

Beban umum dasar per bulan (departemen keuangan dan umum): SEWA_KANTOR_DASAR 6.000.000; UTIL_KANTOR_DASAR 1.500.000; KOMUNIKASI_DASAR 2.000.000; ATK_DASAR 1.000.000; PROFESIONAL_DASAR 8.000.000; TI_DASAR 3.000.000. Biaya bersama grup 10.000.000 × porsi entitas 30%. Promosi dasar 4.000.000.

| Aset | Tujuan | Umur (bulan) | Nilai sisa | Perolehan | Harga awal | Akumulasi awal | Kejadian |
|---|---|---|---|---|---|---|---|
| kandang dan instalasi farm | PABRIK | 240 | 0 | 2022-01 | 3.600.000.000 | 900.000.000 | - |
| mesin perah baru | PABRIK | 96 | 16.000.000 | - | 0 | 0 | belanja Jan 150 juta dan Feb 250 juta, siap Feb |
| kendaraan angkut lama | JUAL | 96 | 48.000.000 | 2023-01 | 240.000.000 | 96.000.000 | dijual Maret 150 juta |
| peralatan kantor | UMUM | 36 | 0 | 2025-07 | 36.000.000 | 18.000.000 | - |

Sewa lahan hijauan (tujuan PABRIK): mulai 2027-02, 24 bulan, 12.000.000 per bulan di muka, diskonto 12% setahun. Biaya dibayar di muka: saldo awal 6.000.000, bayar Januari 12.000.000, masa manfaat 12 bulan. Provisi: beban 2.000.000 per bulan, pakai Maret 3.000.000, saldo awal 5.000.000.

Pinjaman: kredit investasi saldo awal 1.200.000.000, bunga 12%, angsuran 20.000.000 per bulan; rekening koran saldo awal 200.000.000, bunga 15%, plafon 3.000.000.000; kas minimum 300.000.000. Setoran modal Februari 500.000.000; dividen Maret 100.000.000.

Pajak: PPN 11%, porsi PPN masukan dapat dikreditkan 80%; PPh badan 22%, koreksi fiskal 2.000.000 per bulan, PPh 25 5.000.000 per bulan; saldo pajak tangguhan akhir Jan / Feb / Mar 10.000.000 / 12.000.000 / 9.000.000 (awal 10.000.000). Hari utang bahan 20, hari utang lain 20. Uang muka pelanggan (ritel dan horeka) 6.000.000 / 8.000.000 / 4.000.000 (awal 5.000.000); uang muka pemasok 12.000.000 / 12.000.000 / 8.000.000 (awal 10.000.000). Lain-lain Februari 1.000.000; pendapatan bunga 300.000 per bulan.

### 2.8 Neraca pembuka 31 Des 2026
| Pos | Rp |
|---|---|
| Kas | 400.000.000 |
| Piutang usaha | 480.000.000 |
| Cadangan kerugian piutang | -1.800.000 |
| Persediaan bahan | 344.820.000 |
| Persediaan hasil | 89.300.000 |
| Aset biologis, biaya akumulasi | 6.200.000.000 |
| Aset biologis, penyesuaian nilai wajar | 240.000.000 |
| Uang muka pemasok | 10.000.000 |
| Biaya dibayar di muka | 6.000.000 |
| Aset tetap neto | 2.862.000.000 |
| Aset pajak tangguhan | 10.000.000 |
| **Jumlah aset** | 10.640.320.000 |
| Utang usaha | 350.000.000 |
| Utang lain-lain | 60.000.000 |
| Uang muka pelanggan | 5.000.000 |
| Akrual | 8.000.000 |
| Utang THR | 97.500.000 |
| Utang gaji | 22.000.000 |
| Utang BPJS | 4.100.000 |
| Liabilitas imbalan kerja | 100.000.000 |
| Utang PPN | 30.000.000 |
| Provisi | 5.000.000 |
| Utang plasma | 2.000.000 |
| Pinjaman bank | 1.400.000.000 |
| **Jumlah liabilitas** | 2.083.600.000 |
| Modal disetor | 5.000.000.000 |
| Saldo laba (penyeimbang) | 3.556.720.000 |

Aset modal kerja pembuka 7.368.320.000; liabilitas modal kerja pembuka 683.600.000.

## 3.1 Hitungan Januari 2027 (31 hari)

### A. Populasi (K-19), ekor-hari (K-20), umur dan bobot (K-21), hasil (K-22)
**kelompok penggemukan sapi** (di pen penggemukan)
- ekor masuk hidup = 0 × (1 − 1%) = 0; tersedia = 200 + 0 = 200
- mati = 0 × 1% + 200 × 0,5% = 1; culling = 200 × 1% = 2
- hidup sebelum panen = 200 × (1 − 0,5% − 1%) = 197; dipanen = × 20% = 39,4
- populasi akhir = 200 + 0 − 1 − 2 − 39,4 = **157,6**
- ekor-hari = [200 + (-42,4) × 0,5] × 31 = **5542,8**; produktif = × 0% = 0
- tanpa ekor masuk: umur = 400 + 31 = **431**; bobot = 350 + 1,2 × 31 = **387,2** kg
- bobot hidup populasi = 157,6 × 387,2 = 61022,72 kg; bobot hidup dipanen = 39,4 × 387,2 = **15255,68** kg
- susu = 0 × 0 = 0 liter × 0 = **0** kg; keluaran = 15255,68 kg; jam orang = 5542,8 × 0,05 = 277,14
**kelompok induk perah** (di kandang induk perah)
- ekor masuk hidup = 0 × (1 − 0%) = 0; tersedia = 120 + 0 = 120
- mati = 0 × 0% + 120 × 0,3% = 0,36; culling = 120 × 0,5% = 0,6
- hidup sebelum panen = 120 × (1 − 0,3% − 0,5%) = 119,04; dipanen = × 0% = 0
- populasi akhir = 120 + 0 − 0,36 − 0,6 − 0 = **119,04**
- ekor-hari = [120 + (-0,96) × 0,5] × 31 = **3705,12**; produktif = × 75% = 2778,84
- tanpa ekor masuk: umur = 1.500 + 31 = **1.531**; bobot = 450 + 0,05 × 31 = **451,55** kg
- bobot hidup populasi = 119,04 × 451,55 = 53752,512 kg; bobot hidup dipanen = 0 × 451,55 = **0** kg
- susu = 2778,84 × 18 = 50019,12 liter × 1,03 = **51519,6936** kg; keluaran = 51519,6936 kg; jam orang = 3705,12 × 0,25 = 926,28
**kelompok kambing dan domba** (di kandang kambing dan domba)
- ekor masuk hidup = 0 × (1 − 0%) = 0; tersedia = 400 + 0 = 400
- mati = 0 × 0% + 400 × 1% = 4; culling = 400 × 1,5% = 6
- hidup sebelum panen = 400 × (1 − 1% − 1,5%) = 390; dipanen = × 10% = 39
- populasi akhir = 400 + 0 − 4 − 6 − 39 = **351**
- ekor-hari = [400 + (-49) × 0,5] × 31 = **11640,5**; produktif = × 30% = 3492,15
- tanpa ekor masuk: umur = 300 + 31 = **331**; bobot = 30 + 0,08 × 31 = **32,48** kg
- bobot hidup populasi = 351 × 32,48 = 11400,48 kg; bobot hidup dipanen = 39 × 32,48 = **1266,72** kg
- susu = 3492,15 × 1,2 = 4190,58 liter × 1,04 = **4358,2032** kg; keluaran = 5624,9232 kg; jam orang = 11640,5 × 0,03 = 349,215

### B. Pen: kapasitas, utilisasi, jam kurang (K-23, K-23a)
| Pen | Kapasitas ekor-hari | Ekor-hari terisi | Jam orang dibutuhkan | Jam orang tersedia | Jam kurang |
|---|---|---|---|---|---|
| pen penggemukan | 4 × 80 × (31 − 2) = 9.280 | 5542,8 | 277,14 | 2 × 7 × 26 = 364 | 0 |
| kandang induk perah | 2 × 75 × (31 − 1) = 4.500 | 3705,12 | 926,28 | 4 × 7 × 26 = 728 | 198,28 |
| kandang kambing dan domba | 5 × 100 × (31 − 3) = 14.000 | 11640,5 | 349,215 | 2 × 7 × 26 = 364 | 0 |

Utilisasi rata-rata = 20888,42 ÷ 27.780 = **0,751923**. Faktor serap = min(1; 0,751923 ÷ 0,85) = **0,884615** (K-31).

### C. Bahan (K-25..K-27)
| Kelompok | hijauan | konsentrat | silase | mineral dan premiks | obat dan vitamin | vaksin | alas kandang |
|---|---|---|---|---|---|---|---|
| kelompok penggemukan sapi | 78569,19 | 29257,67 | 28015,528 | 997,704 | 110,856 | 0 | 2771,4 |
| kelompok induk perah | 124492,032 | 24338,192 | 42540,706 | 1185,638 | 111,154 | 7,41 | 3705,12 |
| kelompok kambing dan domba | 44001,09 | 4915,55 | 3486,563 | 279,372 | 116,405 | 11,64 | 1164,05 |

Angka di atas = pemakaian rencana = (ekor-hari × pemakaian per ekor-hari + ekor masuk × dosis) × (1 + selisih pakai).

| Bahan | Pemakaian | Stok target = pakai bulan berikut × hari stok ÷ hari | Unit dibeli | Nilai beli | Harga rata-rata | Bahan dipakai Rp | Stok akhir | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|
| hijauan | 247062,312 | 218047,715 × 3 ÷ 31 = 21101,392 | max(0; 247062,312 + 21101,392 − 25.000) = 243163,704 | × 600 = 145.898.222 | (14.500.000 + 145.898.222) ÷ (25.000 + 243163,704) = 598,1355 | 147.776.731 | 21101,392 | 12.621.491 |
| konsentrat | 58511,412 | 52808,608 × 14 ÷ 31 = 23849,049 | max(0; 58511,412 + 23849,049 − 24.000) = 58360,461 | × 5.000 = 291.802.305 | (117.600.000 + 291.802.305) ÷ (24.000 + 58360,461) = 4970,8598 | 290.852.028 | 23849,049 | 118.550.277 |
| silase | 74042,797 | 66688,149 × 30 ÷ 31 = 64536,918 | max(0; 74042,797 + 64536,918 − 160.000) = 0 | × 1.200 = 0 | (184.000.000 + 0) ÷ (160.000 + 0) = 1.150 | 85.149.216 | 85957,203 | 98.850.784 |
| mineral dan premiks | 2462,714 | 2202,601 × 30 ÷ 31 = 2131,549 | max(0; 2462,714 + 2131,549 − 2.000) = 2594,263 | × 12.000 = 31.131.161 | (23.000.000 + 31.131.161) ÷ (2.000 + 2594,263) = 11782,3373 | 29.016.532 | 2131,549 | 25.114.629 |
| obat dan vitamin | 338,415 | 492,375 × 30 ÷ 31 = 476,492 | max(0; 338,415 + 476,492 − 300) = 514,906 | × 8.000 = 4.119.250 | (2.340.000 + 4.119.250) ÷ (300 + 514,906) = 7926,3719 | 2.682.400 | 476,492 | 3.776.850 |
| vaksin | 19,051 | 115,56 × 30 ÷ 31 = 111,832 | max(0; 19,051 + 111,832 − 20) = 110,883 | × 25.000 = 2.772.073 | (480.000 + 2.772.073) ÷ (20 + 110,883) = 24847,1917 | 473.357 | 111,832 | 2.778.716 |
| alas kandang | 7640,57 | 6783,076 × 10 ÷ 31 = 2188,089 | max(0; 7640,57 + 2188,089 − 2.000) = 7828,659 | × 1.500 = 11.742.988 | (2.900.000 + 11.742.988) ÷ (2.000 + 7828,659) = 1489,8257 | 11.383.117 | 2188,089 | 3.259.871 |

Pembelian bahan 487.465.999; pembelian ternak (K-28) = nol; jumlah 0. Pembelian bahan dan ternak = **487.465.999**.

### D. SDM (K-51..K-58)
Upah harian = jam kurang 198,28 × 15.000 × 1,05 = 3.122.910. Upah borongan = (5542,8 × 400 + 11640,5 × 150) × 1,05 = 4.161.355. Upah harian dan borongan = **7.284.265**.

| Kelompok | Dasar upah | Gaji (dengan lembur) | Harian+borongan | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.200.000 | 36.960.000 | 7.284.265 | 2.800.000 | 2.800.000 | 3.541.440 | 53.385.705 | 7.136.172 | 1.142.400 | 26.800.000 | 2.800.000 |
| TIDAK_LANGSUNG | 4.725.000 | 9.922.500 | 0 | 787.500 | 787.500 | 996.030 | 12.493.530 | 1.600.403 | 321.300 | 7.537.500 | 787.500 |
| STAF_PABRIK | 8.400.000 | 25.200.000 | 0 | 2.100.000 | 2.100.000 | 2.656.080 | 32.056.080 | 4.064.516 | 856.800 | 20.100.000 | 2.100.000 |
| JUAL | 5.250.000 | 15.750.000 | 0 | 1.312.500 | 1.312.500 | 1.660.050 | 20.035.050 | 2.540.323 | 535.500 | 12.562.500 | 1.312.500 |
| UMUM | 10.500.000 | 52.500.000 | 0 | 4.375.000 | 4.375.000 | 5.483.500 | 66.733.500 | 8.467.742 | 1.768.871 | 41.875.000 | 4.375.000 |

Dasar upah = (gaji pokok + tunjangan) × 1,05; gaji = orang × dasar × (1 + lembur); THR = bonus = orang × dasar ÷ 12; BPJS = orang × [min(dasar; batas) × tarif] lima program; utang gaji = (gaji + harian/borongan) × 5 ÷ 31; utang BPJS = BPJS × 10 ÷ 31.

### E. Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Belanja modal | Penyusutan | Harga perolehan akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|
| kandang dan instalasi farm | 0 | 15.000.000 | 3.600.000.000 | 915.000.000 | 0 | 0 |
| mesin perah baru | 150.000.000 | 0 | 0 | 0 | 150.000.000 | 0 |
| kendaraan angkut lama | 0 | 2.000.000 | 240.000.000 | 98.000.000 | 0 | 0 |
| peralatan kantor | 0 | 1.000.000 | 36.000.000 | 19.000.000 | 0 | 0 |

Sewa: nilai kini anuitas di muka = 257.469.853,56; bulan ini tambah 0,00, bunga 0,00, bayar 0, liabilitas akhir 0,00; penyusutan hak guna 0,00, aset hak guna akhir 0,00. Biaya dibayar di muka: 6.000.000 + 12.000.000 − amortisasi 1.500.000 = 16.500.000.
Penyusutan PABRIK 15.000.000,00; JUAL 2.000.000,00; UMUM 1.000.000,00; jumlah **18.000.000,00**.

### F. Pool dan alokasi overhead (K-29..K-33)
| Pool | Bagian dasar | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 12.493.530 | 2.498.706 | 9.994.824 | 8.841.574 | 0 |
| staf farm | 32.056.080 | 0 | 32.056.080 | 28.357.297 | 0 |
| penyusutan kandang | 15.000.000 | 0 | 15.000.000 | 13.269.229 | 0 |
| listrik dan air kandang | 15.060.000 | 7.530.000 | 7.530.000 | 6.661.153 | 6.291.592 |
| pemeliharaan kandang | 8.032.000 | 0 | 8.032.000 | 7.105.230 | 0 |
| sanitasi dan biosekuriti | 6.024.000 | 2.409.600 | 3.614.400 | 3.197.353 | 2.097.197 |
| rumah tangga farm | 5.020.000 | 0 | 5.020.000 | 4.440.769 | 0 |
| laboratorium kesehatan | 4.016.000 | 0 | 4.016.000 | 3.552.615 | 0 |
| asuransi ternak | 7.028.000 | 0 | 7.028.000 | 6.217.076 | 0 |

Pool tunai dasar = dasar × 1,004. Listrik bertarif = 300 × 20888,42 × 1,004 = 6.291.592; sanitasi bertarif = 100 × 20888,42 × 1,004 = 2.097.197. Beban kapasitas menganggur = jumlah tetap 92.291.304 × (1 − 0,884615) = **10.649.009**. Overhead farm tunai (pool 4–9 + bertarif) = 53.568.789.

| Kelompok | Jam orang | Ekor-hari | Luas | Keluaran kg | Overhead teralokasi | Overhead mengikuti kegiatan | Overhead | Upah langsung |
|---|---|---|---|---|---|---|---|---|
| kelompok penggemukan sapi | 277,14 | 5542,8 | 2000 | 15255,68 | 24.200.308 | 2.225.988 | 26.426.296 | 9.529.164 |
| kelompok induk perah | 926,28 | 3705,12 | 1500 | 51519,694 | 39.977.309 | 1.487.976 | 41.465.285 | 31.849.154 |
| kelompok kambing dan domba | 349,215 | 11640,5 | 1200 | 5624,923 | 29.902.985 | 4.674.825 | 34.577.810 | 12.007.387 |

Tiap pool: (variabel + tetap terserap) × basis kelompok ÷ jumlah basis. Upah langsung = biaya SDM LANGSUNG 53.385.705 × jam orang kelompok ÷ 1552,635.

### G. Biaya kelompok dan aset biologis (K-34, K-35, K-35a, K-35b)
**kelompok penggemukan sapi**
- biaya kelompok = pakan dan obat 241.411.525 + upah 9.529.164 + overhead 26.426.296 = 277.366.986; dikapitalisasi × 100% = **277.366.986**; langsung jadi biaya hasil 0
- biaya tersedia = 3.200.000.000 + beli ternak 0 + 277.366.986 = 3.477.366.986; per ekor = ÷ (200 + 0) = **17.386.834,93**
- beban kematian dan culling = (1 + 2) × per ekor = **52.160.505**; biaya ternak dipanen = 39,4 × per ekor = **685.041.296**
- sisa hari produksi = max(31; 0 − 431 + 31) = 31; porsi amortisasi = 0% × 31 ÷ 31 = 0; amortisasi = **0**
- saldo biaya akumulasi akhir = 3.477.366.986 − 52.160.505 − 685.041.296 − 0 = **2.740.165.185**
- nilai wajar dikurangi biaya menjual = 61022,72 × 56.000 × (1 − 3%) = 3.314.754.150; saldo penyesuaian = 40% × (3.314.754.150 − 2.740.165.185) = **229.835.586**
- dilepas saat panen = 40% × (15255,68 × 56.000 × (1 − 3%) − 685.041.296) = 57.458.897; keuntungan (kerugian) nilai wajar = 229.835.586 − 240.000.000 + 57.458.897 = **47.294.483**
- biaya hasil berulang = 0 + 0 = 0; biaya ternak dipanen pindah ke persediaan = 685.041.296 + 57.458.897 + 0 = 742.500.193
**kelompok induk perah**
- biaya kelompok = pakan dan obat 264.921.396 + upah 31.849.154 + overhead 41.465.285 = 338.235.834; dikapitalisasi × 0% = **0**; langsung jadi biaya hasil 338.235.834
- biaya tersedia = 2.400.000.000 + beli ternak 0 + 0 = 2.400.000.000; per ekor = ÷ (120 + 0) = **20.000.000,00**
- beban kematian dan culling = (0,36 + 0,6) × per ekor = **19.200.000**; biaya ternak dipanen = 0 × per ekor = **0**
- sisa hari produksi = max(31; 2800 − 1.531 + 31) = 1.300; porsi amortisasi = 75% × 31 ÷ 1.300 = 0,01788462; amortisasi = **42.579.692**
- saldo biaya akumulasi akhir = 2.400.000.000 − 19.200.000 − 0 − 42.579.692 = **2.338.220.308**
- biaya hasil berulang = 338.235.834 + 42.579.692 = 380.815.527; biaya ternak dipanen pindah ke persediaan = 0 + 0 + 0 = 0
**kelompok kambing dan domba**
- biaya kelompok = pakan dan obat 61.000.461 + upah 12.007.387 + overhead 34.577.810 = 107.585.657; dikapitalisasi × 60% = **64.551.394**; langsung jadi biaya hasil 43.034.263
- biaya tersedia = 600.000.000 + beli ternak 0 + 64.551.394 = 664.551.394; per ekor = ÷ (400 + 0) = **1.661.378,49**
- beban kematian dan culling = (4 + 6) × per ekor = **16.613.785**; biaya ternak dipanen = 39 × per ekor = **64.793.761**
- sisa hari produksi = max(31; 1500 − 331 + 31) = 1.200; porsi amortisasi = 30% × 31 ÷ 1.200 = 0,00775; amortisasi = **4.519.365**
- saldo biaya akumulasi akhir = 664.551.394 − 16.613.785 − 64.793.761 − 4.519.365 = **578.624.484**
- biaya kemitraan = 1266,72 × 3.000 = **3.800.160**
- biaya hasil berulang = 43.034.263 + 4.519.365 = 47.553.628; biaya ternak dipanen pindah ke persediaan = 64.793.761 + 0 + 3.800.160 = 68.593.921
Utang plasma = 3.800.160 × 10 ÷ 31 = **1.225.858** (awal 2.000.000; dibayar tunai 4.574.302).

### H. Produk jadi dan persediaan hasil (K-36a, K-36b)
| Kelompok → produk | Kg | Biaya masuk |
|---|---|---|
| kelompok penggemukan sapi → ternak hidup jual | 9153,408 | 445.500.116 |
| kelompok penggemukan sapi → karkas dan daging | 3051,136 | 297.000.077 |
| kelompok induk perah → susu segar mutu baik | 41215,755 | 304.652.421 |
| kelompok induk perah → susu segar mutu standar | 10303,939 | 76.163.105 |
| kelompok kambing dan domba → ternak hidup jual | 886,704 | 48.015.745 |
| kelompok kambing dan domba → karkas dan daging | 190,008 | 20.578.176 |
| kelompok kambing dan domba → susu segar mutu baik | 2179,102 | 23.776.814 |
| kelompok kambing dan domba → susu segar mutu standar | 2179,102 | 23.776.814 |

Kg = (susu kg × bauran mutu + bobot hidup dipanen × bauran jual) × (1 − susut pengolahan); biaya = biaya hasil berulang × bauran mutu + biaya ternak dipanen pindah × bauran jual.

| Produk | Produk jadi kg | Stok target | Susut kg | Volume jual | Stok akhir | Biaya rata-rata per kg | Beban pokok terjual | Beban susut | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| ternak hidup jual | 10040,112 | 10040,112 × 2 ÷ 31 = 647,749 | 0 | 0 + 10040,112 − 647,749 − 0 = 9392,363 | 647,749 | (0 + 493.515.860) ÷ (0 + 10040,112) = 49154,4178 | 461.676.127 | 0 | 31.839.733 |
| karkas dan daging | 3241,144 | 3241,144 × 5 ÷ 31 = 522,765 | 8 | 800 + 3241,144 − 522,765 − 8 = 3510,379 | 522,765 | (76.000.000 + 317.578.253) ÷ (800 + 3241,144) = 97392,7812 | 341.885.558 | 779.142 | 50.913.553 |
| susu segar mutu baik | 43394,856 | 43394,856 × 1 ÷ 31 = 1399,834 | 7,5 | 1.500 + 43394,856 − 1399,834 − 7,5 = 43487,522 | 1399,834 | (10.500.000 + 328.429.235) ÷ (1.500 + 43394,856) = 7549,4001 | 328.304.707 | 56.621 | 10.567.908 |
| susu segar mutu standar | 12483,04 | 12483,04 × 1 ÷ 31 = 402,679 | 0 | 400 + 12483,04 − 402,679 − 0 = 12480,362 | 402,679 | (2.800.000 + 99.939.919) ÷ (400 + 12483,04) = 7974,8193 | 99.528.629 | 0 | 3.211.290 |

### I. Penjualan (K-10..K-16)
| Produk | Kanal | Volume kg | Harga | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|---|---|
| ternak hidup jual | pedagang ternak dan jagal | 7513,89 | 60.000,0000 | 450.833.416 | 4.508.334 | 0 | 0 | 446.325.082 |
| ternak hidup jual | rumah potong dan pengolah daging | 1878,473 | 61.000,0000 | 114.586.827 | 0 | 0 | 0 | 114.586.827 |
| karkas dan daging | rumah potong dan pengolah daging | 2106,227 | 124.000,0000 | 261.172.186 | 0 | 0 | 0 | 261.172.186 |
| karkas dan daging | ritel dan horeka | 1404,152 | 132.000,0000 | 185.348.003 | 3.706.960 | 0 | 1.816.410 | 179.824.632 |
| susu segar mutu baik | pengolah susu dan koperasi | 30441,266 | 9.320,3883 | 283.724.418 | 0 | 1.418.622 | 0 | 282.305.796 |
| susu segar mutu baik | ritel dan horeka | 13046,257 | 10.679,6117 | 139.328.955 | 4.179.869 | 1.393.290 | 2.702.982 | 131.052.815 |
| susu segar mutu standar | pengolah susu dan koperasi | 12480,362 | 8.349,5146 | 104.204.961 | 0 | 0 | 0 | 104.204.961 |

Penjualan ekor culling: kelompok penggemukan sapi: 2 × 387,2 × 80% × 30.000 = 18.585.600; kelompok kambing dan domba: 6 × 32,48 × 50% × 25.000 = 2.436.000. Jumlah 21.021.600.
Pendapatan neto per kanal: pedagang ternak dan jagal 446.325.082; rumah potong dan pengolah daging 375.759.012; pengolah susu dan koperasi 386.510.757; ritel dan horeka 310.877.448.

### J. Laba rugi (K-37, K-40..K-45, K-100, K-83..K-87)
- **Pendapatan bersih** = 1.519.472.299 + 21.021.600 = **1.540.493.899**
- **Beban pokok** = produk terjual 1.231.395.022 + kapasitas menganggur 10.649.009 + kematian dan culling 87.974.290 + susut persediaan 835.763 = **1.330.854.083**; laba kotor **209.639.816**
- pengiriman = 3984,7 × 300 + 42921,627 × 150 + 14450,408 × 800 = 19.193.981; komisi = 446.325.082 × 1% + 310.877.448 × 2% = 10.680.800; promosi = 4.000.000 × 1,004 = 4.016.000; listing 2.000.000; khusus engine 4.500.000
- piutang per kanal = neto × (1 + porsi kena PPN × 11%) × hari piutang ÷ 31: pedagang ternak dan jagal 111.869.222; rumah potong dan pengolah daging 188.364.356; pengolah susu dan koperasi 199.364.742; ritel dan horeka 333.942.548; cadangan 3.898.772 − 1.800.000 = beban kerugian piutang 2.098.772
- **Beban penjualan** = 19.193.981 + 10.680.800 + 4.016.000 + 2.000.000 + SDM JUAL 20.035.050 + penyusutan JUAL 2.000.000 + 2.098.772 + 4.500.000 = **64.524.602**
- **Beban umum** = beban umum tunai 21.500.000 × 1,004 = 21.586.000 + SDM UMUM 66.733.500 + penyusutan UMUM 1.000.000 + imbalan kerja 4.000.000 + amortisasi dibayar di muka 1.500.000 + biaya bersama 3.000.000 = **97.819.500**
- **Lain-lain** = laba pelepasan 0 + lain-lain 0 − provisi 2.000.000 + nilai wajar 47.294.483 = **45.294.483**
- **Laba usaha** = 1.540.493.899 − 1.330.854.083 − 64.524.602 − 97.819.500 + 45.294.483 = **92.590.197**; EBITDA = + 18.000.000 = **110.590.197**
- **Beban keuangan** = bunga kredit investasi 1.200.000.000 × 12% ÷ 12 = 12.000.000 + bunga rekening koran 200.000.000 × 15% ÷ 12 = 2.500.000 + bunga sewa 0 − pendapatan bunga 300.000 = **14.200.000**
- **Laba sebelum pajak** = **78.390.197**; penghasilan kena pajak kumulatif (dengan koreksi) = 80.390.197; PPh tahun berjalan = max(0; itu) × 22% = 17.685.843; beban pajak kini = 17.685.843 − 0 = **17.685.843**
- beban pajak tangguhan = 10.000.000 − 10.000.000 = 0; **laba bersih** = 78.390.197 − 17.685.843 − (0) = **60.704.353**; OCI = 0; laba komprehensif 60.704.353

### K. PPN, modal kerja, arus kas, neraca (K-80..K-103)
- PPN keluaran = (446.325.082 × 100% + 375.759.012 × 100% + 386.510.757 × 60% + 310.877.448 × 100% + culling 21.021.600) × 11% = **152.447.856**
- dasar pembelian non-bahan = beban umum tunai 21.586.000 + overhead farm tunai 53.568.789 + pengiriman 19.193.981 + promosi 4.016.000 + listing 2.000.000 + khusus 4.500.000 = **104.864.770**
- PPN masukan = (487.465.999 + 104.864.770 + belanja modal 150.000.000) × 11% × 80% = **65.325.108**; setoran = 30.000.000; saldo PPN = 30.000.000 + 152.447.856 − 65.325.108 − 30.000.000 = **87.122.748**
- utang PPh = 0 + 17.685.843 − 5.000.000 = **12.685.843**
- utang usaha = 487.465.999 × (1 + 11% × 80%) × 20 ÷ 31 = 342.169.682; utang lain-lain = 104.864.770 × 1,088 × 20 ÷ 31 = 73.608.303; akrual = (21.586.000 + 53.568.789) × 5 ÷ 31 = 12.121.740
- liabilitas imbalan kerja = 100.000.000 + 4.000.000 − 0 + 0 = 104.000.000; provisi = 5.000.000 + 2.000.000 − 0 = 7.000.000
- **Aset modal kerja** = piutang 833.540.869 − cadangan 3.898.772 + persediaan bahan 264.952.617 + persediaan hasil 96.532.484 + aset biologis (5.657.009.976 + 229.835.586) + uang muka pemasok 12.000.000 + dibayar di muka 16.500.000 + PPN lebih bayar 0 + PPh lebih bayar 0 = **7.106.472.761**
- **Liabilitas modal kerja** = 342.169.682 + 73.608.303 + uang muka pelanggan 6.000.000 + akrual 12.121.740 + THR 108.875.000 + gaji 23.809.156 + BPJS 4.624.871 + bonus 11.375.000 + imbalan 104.000.000 + PPh 12.685.843 + PPN 87.122.748 + provisi 7.000.000 + plasma 1.225.858 = **794.618.201**
- **Arus kas operasi** = laba bersih 60.704.353 + penyusutan 18.000.000 + pajak tangguhan 0 − laba pelepasan 0 − kenaikan aset modal kerja (7.106.472.761 − 7.368.320.000) + kenaikan liabilitas modal kerja (794.618.201 − 683.600.000) − pengukuran kembali 0 = **451.569.794**
- **Investasi** = 0 − 150.000.000 = **-150.000.000**; **pendanaan sebelum rekening koran** = −20.000.000 − pokok sewa 0 + setoran 0 − dividen 0 = **-20.000.000**
- kas sebelum rekening koran = 400.000.000 + 451.569.794 + -150.000.000 + -20.000.000 = 681.569.794; kas minimum 300.000.000; saldo rekening koran awal 200.000.000 → tarik (lunasi) = **-200.000.000**; pendanaan **-220.000.000**; arus kas bersih 81.569.794; **kas akhir 481.569.794**
- uji kas metode langsung: 400.000.000 + masuk 1.340.700.885 − keluar 1.259.131.092 = 481.569.794 (selisih 0)
- **Jumlah aset** = kas 481.569.794 + 7.106.472.761 + aset tetap neto (3.876.000.000 − 1.032.000.000) + AdP 150.000.000 + hak guna 0 + pajak tangguhan 10.000.000 = **10.592.042.555**
- **Jumlah liabilitas** = 794.618.201 + kredit investasi 1.180.000.000 + rekening koran 0 + liabilitas sewa 0 = **1.974.618.201**
- **Ekuitas** = modal 5.000.000.000 + saldo laba (3.556.720.000 + 60.704.353 − 0 = 3.617.424.353) + akumulasi OCI 0 = **8.617.424.353**; aset − liabilitas − ekuitas = 0

## 3.2 Hitungan Februari 2027 (28 hari)

### A. Populasi (K-19), ekor-hari (K-20), umur dan bobot (K-21), hasil (K-22)
**kelompok penggemukan sapi** (di pen penggemukan)
- ekor masuk hidup = 100 × (1 − 1%) = 99; tersedia = 157,6 + 99 = 256,6
- mati = 100 × 1% + 256,6 × 0,5% = 2,283; culling = 256,6 × 1% = 2,566
- hidup sebelum panen = 256,6 × (1 − 0,5% − 1%) = 252,751; dipanen = × 10% = 25,2751
- populasi akhir = 157,6 + 100 − 2,283 − 2,566 − 25,2751 = **227,4759**
- ekor-hari = [157,6 + (69,8759) × 0,4] × 28 = **5195,41008**; produktif = × 0% = 0
- ada ekor masuk: umur = 430 + 28 × 0,4 = **441,2**; bobot = 384 + 1,2 × 28 × 0,4 = **397,44** kg (seluruh kelompok)
- bobot hidup populasi = 227,4759 × 397,44 = 90408,0217 kg; bobot hidup dipanen = 25,2751 × 397,44 = **10045,3357** kg
- susu = 0 × 0 = 0 liter × 0 = **0** kg; keluaran = 10045,3357 kg; jam orang = 5195,41008 × 0,05 = 259,7705
**kelompok induk perah** (di kandang induk perah)
- ekor masuk hidup = 0 × (1 − 0%) = 0; tersedia = 119,04 + 0 = 119,04
- mati = 0 × 0% + 119,04 × 0,3% = 0,3571; culling = 119,04 × 0,5% = 0,5952
- hidup sebelum panen = 119,04 × (1 − 0,3% − 0,5%) = 118,0877; dipanen = × 2% = 2,361754
- populasi akhir = 119,04 + 0 − 0,3571 − 0,5952 − 2,361754 = **115,725926**
- ekor-hari = [119,04 + (-3,314074) × 0,5] × 28 = **3286,72297**; produktif = × 75% = 2465,042227
- tanpa ekor masuk: umur = 1.531 + 28 = **1.559**; bobot = 451,55 + 0,05 × 28 = **452,95** kg
- bobot hidup populasi = 115,725926 × 452,95 = 52418,0584 kg; bobot hidup dipanen = 2,361754 × 452,95 = **1069,7563** kg
- susu = 2465,042227 × 18 = 44370,7601 liter × 1,03 = **45701,8829** kg; keluaran = 46771,6392 kg; jam orang = 3286,72297 × 0,25 = 821,6807
**kelompok kambing dan domba** (di kandang kambing dan domba)
- ekor masuk hidup = 0 × (1 − 0%) = 0; tersedia = 351 + 0 = 351
- mati = 0 × 0% + 351 × 1% = 3,51; culling = 351 × 1,5% = 5,265
- hidup sebelum panen = 351 × (1 − 1% − 1,5%) = 342,225; dipanen = × 15% = 51,33375
- populasi akhir = 351 + 0 − 3,51 − 5,265 − 51,33375 = **290,89125**
- ekor-hari = [351 + (-60,10875) × 0,5] × 28 = **8986,4775**; produktif = × 30% = 2695,94325
- tanpa ekor masuk: umur = 331 + 28 = **359**; bobot = 32,48 + 0,08 × 28 = **34,72** kg
- bobot hidup populasi = 290,89125 × 34,72 = 10099,7442 kg; bobot hidup dipanen = 51,33375 × 34,72 = **1782,3078** kg
- susu = 2695,94325 × 1,2 = 3235,1319 liter × 1,04 = **3364,5372** kg; keluaran = 5146,845 kg; jam orang = 8986,4775 × 0,03 = 269,5943

### B. Pen: kapasitas, utilisasi, jam kurang (K-23, K-23a)
| Pen | Kapasitas ekor-hari | Ekor-hari terisi | Jam orang dibutuhkan | Jam orang tersedia | Jam kurang |
|---|---|---|---|---|---|
| pen penggemukan | 4 × 80 × (28 − 2) = 8.320 | 5195,4101 | 259,7705 | 2 × 7 × 24 = 336 | 0 |
| kandang induk perah | 2 × 75 × (28 − 1) = 4.050 | 3286,723 | 821,6807 | 4 × 7 × 24 = 672 | 149,6807 |
| kandang kambing dan domba | 5 × 100 × (28 − 3) = 12.500 | 8986,4775 | 269,5943 | 2 × 7 × 24 = 336 | 0 |

Utilisasi rata-rata = 17468,6105 ÷ 24.870 = **0,702397**. Faktor serap = min(1; 0,702397 ÷ 0,65) = **1** (K-31).

### C. Bahan (K-25..K-27)
| Kelompok | hijauan | konsentrat | silase | mineral dan premiks | obat dan vitamin | vaksin | alas kandang |
|---|---|---|---|---|---|---|---|
| kelompok penggemukan sapi | 73644,938 | 27423,972 | 26259,681 | 935,174 | 303,908 | 100 | 2597,705 |
| kelompok induk perah | 110433,892 | 21589,826 | 37736,838 | 1051,751 | 98,602 | 6,573 | 3286,723 |
| kelompok kambing dan domba | 33968,885 | 3794,81 | 2691,63 | 215,675 | 89,865 | 8,986 | 898,648 |

Angka di atas = pemakaian rencana = (ekor-hari × pemakaian per ekor-hari + ekor masuk × dosis) × (1 + selisih pakai).

| Bahan | Pemakaian | Stok target = pakai bulan berikut × hari stok ÷ hari | Unit dibeli | Nilai beli | Harga rata-rata | Bahan dipakai Rp | Stok akhir | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|
| hijauan | 218047,715 | 238625,955 × 3 ÷ 28 = 25567,067 | max(0; 218047,715 + 25567,067 − 21101,392) = 222513,39 | × 600 = 133.508.034 | (12.621.491 + 133.508.034) ÷ (21101,392 + 222513,39) = 599,8385 | 130.793.414 | 25567,067 | 15.336.111 |
| konsentrat | 52808,608 | 59369,396 × 14 ÷ 28 = 29684,698 | max(0; 52808,608 + 29684,698 − 23849,049) = 58644,257 | × 5.100 = 299.085.712 | (118.550.277 + 299.085.712) ÷ (23849,049 + 58644,257) = 5062,6652 | 267.352.300 | 29684,698 | 150.283.688 |
| silase | 66688,149 | 74521,308 × 30 ÷ 28 = 79844,258 | max(0; 66688,149 + 79844,258 − 85957,203) = 60575,204 | × 1.200 = 72.690.244 | (98.850.784 + 72.690.244) ÷ (85957,203 + 60575,204) = 1170,6696 | 78.069.786 | 79844,258 | 93.471.242 |
| mineral dan premiks | 2202,601 | 2447,977 × 30 ÷ 28 = 2622,833 | max(0; 2202,601 + 2622,833 − 2131,549) = 2693,885 | × 12.000 = 32.326.615 | (25.114.629 + 32.326.615) ÷ (2131,549 + 2693,885) = 11903,8514 | 26.219.430 | 2622,833 | 31.221.814 |
| obat dan vitamin | 492,375 | 313,581 × 30 ÷ 28 = 335,979 | max(0; 492,375 + 335,979 − 476,492) = 351,862 | × 8.000 = 2.814.899 | (3.776.850 + 2.814.899) ÷ (476,492 + 351,862) = 7957,6471 | 3.918.144 | 335,979 | 2.673.605 |
| vaksin | 115,56 | 15,524 × 30 ÷ 28 = 16,633 | max(0; 115,56 + 16,633 − 111,832) = 20,36 | × 25.000 = 509.006 | (2.778.716 + 509.006) ÷ (111,832 + 20,36) = 24870,7272 | 2.874.059 | 16,633 | 413.663 |
| alas kandang | 6783,076 | 7476,2 × 10 ÷ 28 = 2670,072 | max(0; 6783,076 + 2670,072 − 2188,089) = 7265,058 | × 1.500 = 10.897.587 | (3.259.871 + 10.897.587) ÷ (2188,089 + 7265,058) = 1497,645 | 10.158.639 | 2670,072 | 3.998.819 |

Pembelian bahan 551.832.098; pembelian ternak (K-28) = 100 × 20.000.000 = 2.000.000.000. Pembelian bahan dan ternak = **2.551.832.098**.

### D. SDM (K-51..K-58)
Upah harian = jam kurang 149,6807 × 15.000 × 1,05 = 2.357.472. Upah borongan = (5195,4101 × 400 + 8986,4775 × 150) × 1,05 = 3.597.442. Upah harian dan borongan = **5.954.914**.

| Kelompok | Dasar upah | Gaji (dengan lembur) | Harian+borongan | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.200.000 | 36.960.000 | 5.954.914 | 2.800.000 | 2.800.000 | 3.541.440 | 52.056.354 | 7.663.378 | 1.264.800 | 29.600.000 | 5.600.000 |
| TIDAK_LANGSUNG | 4.725.000 | 9.922.500 | 0 | 787.500 | 787.500 | 996.030 | 12.493.530 | 1.771.875 | 355.725 | 8.325.000 | 1.575.000 |
| STAF_PABRIK | 8.400.000 | 25.200.000 | 0 | 2.100.000 | 2.100.000 | 2.656.080 | 32.056.080 | 4.500.000 | 948.600 | 22.200.000 | 4.200.000 |
| JUAL | 5.250.000 | 15.750.000 | 0 | 1.312.500 | 1.312.500 | 1.660.050 | 20.035.050 | 2.812.500 | 592.875 | 13.875.000 | 2.625.000 |
| UMUM | 10.500.000 | 52.500.000 | 0 | 4.375.000 | 4.375.000 | 5.483.500 | 66.733.500 | 9.375.000 | 1.958.393 | 46.250.000 | 8.750.000 |

Dasar upah = (gaji pokok + tunjangan) × 1,05; gaji = orang × dasar × (1 + lembur); THR = bonus = orang × dasar ÷ 12; BPJS = orang × [min(dasar; batas) × tarif] lima program; utang gaji = (gaji + harian/borongan) × 5 ÷ 28; utang BPJS = BPJS × 10 ÷ 28.

### E. Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Belanja modal | Penyusutan | Harga perolehan akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|
| kandang dan instalasi farm | 0 | 15.000.000 | 3.600.000.000 | 930.000.000 | 0 | 0 |
| mesin perah baru | 250.000.000 | 4.000.000 | 400.000.000 | 4.000.000 | 0 | 0 |
| kendaraan angkut lama | 0 | 2.000.000 | 240.000.000 | 100.000.000 | 0 | 0 |
| peralatan kantor | 0 | 1.000.000 | 36.000.000 | 20.000.000 | 0 | 0 |

Sewa: nilai kini anuitas di muka = 257.469.853,56; bulan ini tambah 257.469.853,56, bunga 0,00, bayar 12.000.000, liabilitas akhir 245.469.853,56; penyusutan hak guna 10.727.910,57, aset hak guna akhir 246.741.943,00. Biaya dibayar di muka: 16.500.000 + 0 − amortisasi 1.500.000 = 15.000.000.
Penyusutan PABRIK 29.727.910,57; JUAL 2.000.000,00; UMUM 1.000.000,00; jumlah **32.727.910,57**.

### F. Pool dan alokasi overhead (K-29..K-33)
| Pool | Bagian dasar | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 12.493.530 | 2.498.706 | 9.994.824 | 9.994.824 | 0 |
| staf farm | 32.056.080 | 0 | 32.056.080 | 32.056.080 | 0 |
| penyusutan kandang | 29.727.911 | 0 | 29.727.911 | 29.727.911 | 0 |
| listrik dan air kandang | 15.150.360 | 7.575.180 | 7.575.180 | 7.575.180 | 5.293.115 |
| pemeliharaan kandang | 8.080.192 | 0 | 8.080.192 | 8.080.192 | 0 |
| sanitasi dan biosekuriti | 6.060.144 | 2.424.058 | 3.636.086 | 3.636.086 | 0 |
| rumah tangga farm | 5.050.120 | 0 | 5.050.120 | 5.050.120 | 0 |
| laboratorium kesehatan | 4.040.096 | 0 | 4.040.096 | 4.040.096 | 0 |
| asuransi ternak | 7.070.168 | 0 | 7.070.168 | 7.070.168 | 0 |

Pool tunai dasar = dasar × 1,010024. Listrik bertarif = 300 × 17468,6105 × 1,010024 = 5.293.115; sanitasi bertarif = 0 × 17468,6105 × 1,010024 = 0. Beban kapasitas menganggur = jumlah tetap 107.230.657 × (1 − 1) = **0**. Overhead farm tunai (pool 4–9 + bertarif) = 50.744.195.

| Kelompok | Jam orang | Ekor-hari | Luas | Keluaran kg | Overhead teralokasi | Overhead mengikuti kegiatan | Overhead | Upah langsung |
|---|---|---|---|---|---|---|---|---|
| kelompok penggemukan sapi | 259,771 | 5195,41 | 2000 | 10045,336 | 34.691.311 | 1.574.247 | 36.265.557 | 10.009.067 |
| kelompok induk perah | 821,681 | 3286,723 | 1500 | 46771,639 | 50.602.614 | 995.901 | 51.598.515 | 31.659.705 |
| kelompok kambing dan domba | 269,594 | 8986,478 | 1200 | 5146,845 | 34.434.675 | 2.722.967 | 37.157.643 | 10.387.583 |

Tiap pool: (variabel + tetap terserap) × basis kelompok ÷ jumlah basis. Upah langsung = biaya SDM LANGSUNG 52.056.354 × jam orang kelompok ÷ 1351,046.

### G. Biaya kelompok dan aset biologis (K-34, K-35, K-35a, K-35b)
**kelompok penggemukan sapi**
- biaya kelompok = pakan dan obat 233.682.944 + upah 10.009.067 + overhead 36.265.557 = 279.957.568; dikapitalisasi × 100% = **279.957.568**; langsung jadi biaya hasil 0
- biaya tersedia = 2.740.165.185 + beli ternak 2.000.000.000 + 279.957.568 = 5.020.122.753; per ekor = ÷ (157,6 + 100) = **19.488.054,16**
- beban kematian dan culling = (2,283 + 2,566) × per ekor = **94.497.575**; biaya ternak dipanen = 25,2751 × per ekor = **492.562.518**
- sisa hari produksi = max(28; 0 − 441,2 + 28) = 28; porsi amortisasi = 0% × 28 ÷ 28 = 0; amortisasi = **0**
- saldo biaya akumulasi akhir = 5.020.122.753 − 94.497.575 − 492.562.518 − 0 = **4.433.062.660**
- nilai wajar dikurangi biaya menjual = 90408,0217 × 56.000 × (1 − 3%) = 4.910.963.739; saldo penyesuaian = 40% × (4.910.963.739 − 4.433.062.660) = **191.160.431**
- dilepas saat panen = 40% × (10045,3357 × 56.000 × (1 − 3%) − 492.562.518) = 21.240.048; keuntungan (kerugian) nilai wajar = 191.160.431 − 229.835.586 + 21.240.048 = **-17.435.107**
- biaya hasil berulang = 0 + 0 = 0; biaya ternak dipanen pindah ke persediaan = 492.562.518 + 21.240.048 + 0 = 513.802.566
**kelompok induk perah**
- biaya kelompok = pakan dan obat 238.112.288 + upah 31.659.705 + overhead 51.598.515 = 321.370.507; dikapitalisasi × 0% = **0**; langsung jadi biaya hasil 321.370.507
- biaya tersedia = 2.338.220.308 + beli ternak 0 + 0 = 2.338.220.308; per ekor = ÷ (119,04 + 0) = **19.642.307,69**
- beban kematian dan culling = (0,3571 + 0,5952) × per ekor = **18.705.762**; biaya ternak dipanen = 2,361754 × per ekor = **46.390.291**
- sisa hari produksi = max(28; 2800 − 1.559 + 28) = 1.269; porsi amortisasi = 75% × 28 ÷ 1.269 = 0,01654846; amortisasi = **37.616.713**
- saldo biaya akumulasi akhir = 2.338.220.308 − 18.705.762 − 46.390.291 − 37.616.713 = **2.235.507.541**
- biaya hasil berulang = 321.370.507 + 37.616.713 = 358.987.221; biaya ternak dipanen pindah ke persediaan = 46.390.291 + 0 + 0 = 46.390.291
**kelompok kambing dan domba**
- biaya kelompok = pakan dan obat 47.590.541 + upah 10.387.583 + overhead 37.157.643 = 95.135.767; dikapitalisasi × 60% = **57.081.460**; langsung jadi biaya hasil 38.054.307
- biaya tersedia = 578.624.484 + beli ternak 0 + 57.081.460 = 635.705.944; per ekor = ÷ (351 + 0) = **1.811.128,05**
- beban kematian dan culling = (3,51 + 5,265) × per ekor = **15.892.649**; biaya ternak dipanen = 51,33375 × per ekor = **92.971.994**
- sisa hari produksi = max(28; 1500 − 359 + 28) = 1.169; porsi amortisasi = 30% × 28 ÷ 1.169 = 0,00718563; amortisasi = **3.785.686**
- saldo biaya akumulasi akhir = 635.705.944 − 15.892.649 − 92.971.994 − 3.785.686 = **523.055.615**
- biaya kemitraan = 1782,3078 × 3.000 = **5.346.923**
- biaya hasil berulang = 38.054.307 + 3.785.686 = 41.839.993; biaya ternak dipanen pindah ke persediaan = 92.971.994 + 0 + 5.346.923 = 98.318.918
Utang plasma = 5.346.923 × 10 ÷ 28 = **1.909.616** (awal 1.225.858; dibayar tunai 4.663.166).

### H. Produk jadi dan persediaan hasil (K-36a, K-36b)
| Kelompok → produk | Kg | Biaya masuk |
|---|---|---|
| kelompok penggemukan sapi → ternak hidup jual | 6027,201 | 308.281.539 |
| kelompok penggemukan sapi → karkas dan daging | 2009,067 | 205.521.026 |
| kelompok induk perah → karkas dan daging | 534,878 | 46.390.291 |
| kelompok induk perah → susu segar mutu baik | 36561,506 | 287.189.777 |
| kelompok induk perah → susu segar mutu standar | 9140,377 | 71.797.444 |
| kelompok kambing dan domba → ternak hidup jual | 1247,615 | 68.823.242 |
| kelompok kambing dan domba → karkas dan daging | 267,346 | 29.495.675 |
| kelompok kambing dan domba → susu segar mutu baik | 1682,269 | 20.919.996 |
| kelompok kambing dan domba → susu segar mutu standar | 1682,269 | 20.919.996 |

Kg = (susu kg × bauran mutu + bobot hidup dipanen × bauran jual) × (1 − susut pengolahan); biaya = biaya hasil berulang × bauran mutu + biaya ternak dipanen pindah × bauran jual.

| Produk | Produk jadi kg | Stok target | Susut kg | Volume jual | Stok akhir | Biaya rata-rata per kg | Beban pokok terjual | Beban susut | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| ternak hidup jual | 7274,817 | 7274,817 × 2 ÷ 28 = 519,63 | 0 | 647,749 + 7274,817 − 519,63 − 0 = 7402,936 | 519,63 | (31.839.733 + 377.104.782) ÷ (647,749 + 7274,817) = 51617,6844 | 382.122.429 | 0 | 26.822.086 |
| karkas dan daging | 2811,291 | 2811,291 × 5 ÷ 28 = 502,016 | 5,228 | 522,765 + 2811,291 − 502,016 − 5,228 = 2826,813 | 502,016 | (50.913.553 + 281.406.993) ÷ (522,765 + 2811,291) = 99674,5355 | 281.761.237 | 521.064 | 50.038.245 |
| susu segar mutu baik | 38243,775 | 38243,775 × 1 ÷ 28 = 1365,849 | 6,999 | 1399,834 + 38243,775 − 1365,849 − 6,999 = 38270,761 | 1365,849 | (10.567.908 + 308.109.773) ÷ (1399,834 + 38243,775) = 8038,5638 | 307.641.952 | 56.263 | 10.979.465 |
| susu segar mutu standar | 10822,645 | 10822,645 × 1 ÷ 28 = 386,523 | 0 | 402,679 + 10822,645 − 386,523 − 0 = 10838,801 | 386,523 | (3.211.290 + 92.717.441) ÷ (402,679 + 10822,645) = 8545,7428 | 92.625.604 | 0 | 3.303.126 |

### I. Penjualan (K-10..K-16)
| Produk | Kanal | Volume kg | Harga | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|---|---|
| ternak hidup jual | pedagang ternak dan jagal | 5922,349 | 60.000,0000 | 355.340.942 | 3.553.409 | 0 | 0 | 351.787.532 |
| ternak hidup jual | rumah potong dan pengolah daging | 1480,587 | 61.000,0000 | 90.315.823 | 0 | 0 | 0 | 90.315.823 |
| karkas dan daging | rumah potong dan pengolah daging | 1696,088 | 124.000,0000 | 210.314.861 | 0 | 0 | 0 | 210.314.861 |
| karkas dan daging | ritel dan horeka | 1130,725 | 132.000,0000 | 149.255.707 | 2.985.114 | 0 | 1.462.706 | 144.807.887 |
| susu segar mutu baik | pengolah susu dan koperasi | 26789,532 | 9.320,3883 | 249.688.847 | 0 | 1.248.444 | 0 | 248.440.402 |
| susu segar mutu baik | ritel dan horeka | 11481,228 | 10.679,6117 | 122.615.059 | 3.678.452 | 1.226.151 | 2.378.732 | 115.331.724 |
| susu segar mutu standar | pengolah susu dan koperasi | 10838,801 | 8.349,5146 | 90.498.726 | 0 | 0 | 0 | 90.498.726 |

Penjualan ekor culling: kelompok penggemukan sapi: 2,566 × 397,44 × 80% × 30.000 = 24.475.945; kelompok kambing dan domba: 5,265 × 34,72 × 50% × 25.000 = 2.285.010. Jumlah 26.760.955.
Pendapatan neto per kanal: pedagang ternak dan jagal 351.787.532; rumah potong dan pengolah daging 300.630.683; pengolah susu dan koperasi 338.939.128; ritel dan horeka 260.139.612.

### J. Laba rugi (K-37, K-40..K-45, K-100, K-83..K-87)
- **Pendapatan bersih** = 1.251.496.955 + 26.760.955 = **1.278.257.910**
- **Beban pokok** = produk terjual 1.064.151.222 + kapasitas menganggur 0 + kematian dan culling 129.095.986 + susut persediaan 577.327 = **1.193.824.535**; laba kotor **84.433.375**
- pengiriman = 3176,675 × 300 + 37628,333 × 150 + 12611,953 × 800 = 16.686.815; komisi = 351.787.532 × 1% + 260.139.612 × 2% = 8.720.668; promosi = 4.000.000 × 1,010024 = 4.040.096; listing 2.000.000; khusus engine 3.000.000
- piutang per kanal = neto × (1 + porsi kena PPN × 11%) × hari piutang ÷ 28: pedagang ternak dan jagal 97.621.040; rumah potong dan pengolah daging 166.850.029; pengolah susu dan koperasi 193.558.452; ritel dan horeka 309.380.324; cadangan 3.581.908 − 3.898.772 = beban kerugian piutang -316.863
- **Beban penjualan** = 16.686.815 + 8.720.668 + 4.040.096 + 2.000.000 + SDM JUAL 20.035.050 + penyusutan JUAL 2.000.000 + -316.863 + 3.000.000 = **56.165.765**
- **Beban umum** = beban umum tunai 21.500.000 × 1,010024 = 21.715.516 + SDM UMUM 66.733.500 + penyusutan UMUM 1.000.000 + imbalan kerja 4.000.000 + amortisasi dibayar di muka 1.500.000 + biaya bersama 3.000.000 = **97.949.016**
- **Lain-lain** = laba pelepasan 0 + lain-lain 1.000.000 − provisi 2.000.000 + nilai wajar -17.435.107 = **-18.435.107**
- **Laba usaha** = 1.278.257.910 − 1.193.824.535 − 56.165.765 − 97.949.016 + -18.435.107 = **-88.116.513**; EBITDA = + 32.727.911 = **-55.388.603**
- **Beban keuangan** = bunga kredit investasi 1.180.000.000 × 12% ÷ 12 = 11.800.000 + bunga rekening koran 0 × 15% ÷ 12 = 0 + bunga sewa 0 − pendapatan bunga 300.000 = **11.500.000**
- **Laba sebelum pajak** = **-99.616.513**; penghasilan kena pajak kumulatif (dengan koreksi) = -17.226.317; PPh tahun berjalan = max(0; itu) × 22% = 0; beban pajak kini = 0 − 17.685.843 = **-17.685.843**
- beban pajak tangguhan = 10.000.000 − 12.000.000 = -2.000.000; **laba bersih** = -99.616.513 − -17.685.843 − (-2.000.000) = **-79.930.670**; OCI = 0; laba komprehensif -79.930.670

### K. PPN, modal kerja, arus kas, neraca (K-80..K-103)
- PPN keluaran = (351.787.532 × 100% + 300.630.683 × 100% + 338.939.128 × 60% + 260.139.612 × 100% + culling 26.760.955) × 11% = **125.695.048**
- dasar pembelian non-bahan = beban umum tunai 21.715.516 + overhead farm tunai 50.744.195 + pengiriman 16.686.815 + promosi 4.040.096 + listing 2.000.000 + khusus 3.000.000 = **98.186.622**
- PPN masukan = (2.551.832.098 + 98.186.622 + belanja modal 250.000.000) × 11% × 80% = **255.201.647**; setoran = 87.122.748; saldo PPN = 87.122.748 + 125.695.048 − 255.201.647 − 87.122.748 = **-129.506.599**
- utang PPh = 12.685.843 + -17.685.843 − 5.000.000 = **-10.000.000**
- utang usaha = 2.551.832.098 × (1 + 11% × 80%) × 20 ÷ 28 = 1.983.138.088; utang lain-lain = 98.186.622 × 1,088 × 20 ÷ 28 = 76.305.032; akrual = (21.715.516 + 50.744.195) × 5 ÷ 28 = 12.939.234
- liabilitas imbalan kerja = 104.000.000 + 4.000.000 − 6.000.000 + 0 = 102.000.000; provisi = 7.000.000 + 2.000.000 − 0 = 9.000.000
- **Aset modal kerja** = piutang 767.409.845 − cadangan 3.581.908 + persediaan bahan 297.398.942 + persediaan hasil 91.142.922 + aset biologis (7.191.625.816 + 191.160.431) + uang muka pemasok 12.000.000 + dibayar di muka 15.000.000 + PPN lebih bayar 129.506.599 + PPh lebih bayar 10.000.000 = **8.701.662.648**
- **Liabilitas modal kerja** = 1.983.138.088 + 76.305.032 + uang muka pelanggan 8.000.000 + akrual 12.939.234 + THR 120.250.000 + gaji 26.122.753 + BPJS 5.120.393 + bonus 22.750.000 + imbalan 102.000.000 + PPh 0 + PPN 0 + provisi 9.000.000 + plasma 1.909.616 = **2.367.535.114**
- **Arus kas operasi** = laba bersih -79.930.670 + penyusutan 32.727.911 + pajak tangguhan -2.000.000 − laba pelepasan 0 − kenaikan aset modal kerja (8.701.662.648 − 7.106.472.761) + kenaikan liabilitas modal kerja (2.367.535.114 − 794.618.201) − pengukuran kembali 0 = **-71.475.733**
- **Investasi** = 0 − 250.000.000 = **-250.000.000**; **pendanaan sebelum rekening koran** = −20.000.000 − pokok sewa 12.000.000 + setoran 500.000.000 − dividen 0 = **468.000.000**
- kas sebelum rekening koran = 481.569.794 + -71.475.733 + -250.000.000 + 468.000.000 = 628.094.060; kas minimum 300.000.000; saldo rekening koran awal 0 → tarik (lunasi) = **0**; pendanaan **468.000.000**; arus kas bersih 146.524.267; **kas akhir 628.094.060**
- uji kas metode langsung: 481.569.794 + masuk 1.973.383.983 − keluar 1.826.859.716 = 628.094.060 (selisih 0)
- **Jumlah aset** = kas 628.094.060 + 8.701.662.648 + aset tetap neto (4.276.000.000 − 1.054.000.000) + AdP 0 + hak guna 246.741.943 + pajak tangguhan 12.000.000 = **12.810.498.651**
- **Jumlah liabilitas** = 2.367.535.114 + kredit investasi 1.160.000.000 + rekening koran 0 + liabilitas sewa 245.469.854 = **3.773.004.968**
- **Ekuitas** = modal 5.500.000.000 + saldo laba (3.617.424.353 + -79.930.670 − 0 = 3.537.493.683) + akumulasi OCI 0 = **9.037.493.683**; aset − liabilitas − ekuitas = 0

## 3.3 Hitungan Maret 2027 (31 hari)

### A. Populasi (K-19), ekor-hari (K-20), umur dan bobot (K-21), hasil (K-22)
**kelompok penggemukan sapi** (di pen penggemukan)
- ekor masuk hidup = 0 × (1 − 1%) = 0; tersedia = 227,4759 + 0 = 227,4759
- mati = 0 × 1% + 227,4759 × 0,5% = 1,1374; culling = 227,4759 × 1% = 2,2748
- hidup sebelum panen = 227,4759 × (1 − 0,5% − 1%) = 224,0638; dipanen = × 25% = 56,01594
- populasi akhir = 227,4759 + 0 − 1,1374 − 2,2748 − 56,01594 = **168,047821**
- ekor-hari = [227,4759 + (-59,428079) × 0,5] × 31 = **6130,617677**; produktif = × 0% = 0
- tanpa ekor masuk: umur = 441,2 + 31 = **472,2**; bobot = 397,44 + 1,2 × 31 = **434,64** kg
- bobot hidup populasi = 168,047821 × 434,64 = 73040,305 kg; bobot hidup dipanen = 56,01594 × 434,64 = **24346,7683** kg
- susu = 0 × 0 = 0 liter × 0 = **0** kg; keluaran = 24346,7683 kg; jam orang = 6130,617677 × 0,05 = 306,5309
**kelompok induk perah** (di kandang induk perah)
- ekor masuk hidup = 0 × (1 − 0%) = 0; tersedia = 115,7259 + 0 = 115,7259
- mati = 0 × 0% + 115,7259 × 0,3% = 0,3472; culling = 115,7259 × 0,5% = 0,5786
- hidup sebelum panen = 115,7259 × (1 − 0,3% − 0,5%) = 114,8001; dipanen = × 0% = 0
- populasi akhir = 115,7259 + 0 − 0,3472 − 0,5786 − 0 = **114,800119**
- ekor-hari = [115,7259 + (-0,925807) × 0,5] × 31 = **3573,153704**; produktif = × 75% = 2679,865278
- tanpa ekor masuk: umur = 1.559 + 31 = **1.590**; bobot = 452,95 + 0,05 × 31 = **454,5** kg
- bobot hidup populasi = 114,800119 × 454,5 = 52176,6541 kg; bobot hidup dipanen = 0 × 454,5 = **0** kg
- susu = 2679,865278 × 18 = 48237,575 liter × 1,03 = **49684,7022** kg; keluaran = 49684,7022 kg; jam orang = 3573,153704 × 0,25 = 893,2884
**kelompok kambing dan domba** (di pen penggemukan)
- ekor masuk hidup = 0 × (1 − 0%) = 0; tersedia = 290,8913 + 0 = 290,8913
- mati = 0 × 0% + 290,8913 × 1% = 2,9089; culling = 290,8913 × 1,5% = 4,3634
- hidup sebelum panen = 290,8913 × (1 − 1% − 1,5%) = 283,619; dipanen = × 12% = 34,034276
- populasi akhir = 290,8913 + 0 − 2,9089 − 4,3634 − 34,034276 = **249,584692**
- ekor-hari = [290,8913 + (-41,306557) × 0,5] × 31 = **8377,377109**; produktif = × 30% = 2513,213133
- tanpa ekor masuk: umur = 359 + 31 = **390**; bobot = 34,72 + 0,08 × 31 = **37,2** kg
- bobot hidup populasi = 249,584692 × 37,2 = 9284,5506 kg; bobot hidup dipanen = 34,034276 × 37,2 = **1266,0751** kg
- susu = 2513,213133 × 1,2 = 3015,8558 liter × 1,04 = **3136,49** kg; keluaran = 4402,5651 kg; jam orang = 8377,377109 × 0,03 = 251,3213

### B. Pen: kapasitas, utilisasi, jam kurang (K-23, K-23a)
| Pen | Kapasitas ekor-hari | Ekor-hari terisi | Jam orang dibutuhkan | Jam orang tersedia | Jam kurang |
|---|---|---|---|---|---|
| pen penggemukan | 4 × 80 × (31 − 2) = 9.280 | 14507,9948 | 557,8522 | 2 × 7 × 26 = 364 | 193,8522 |
| kandang induk perah | 2 × 75 × (31 − 1) = 4.500 | 3573,1537 | 893,2884 | 4 × 7 × 26 = 728 | 165,2884 |
| kandang kambing dan domba | 5 × 100 × (31 − 3) = 14.000 | 0 | 0 | 2 × 7 × 26 = 364 | 0 |

Utilisasi rata-rata = 18081,1485 ÷ 27.780 = **0,650869**. Faktor serap = min(1; 0,650869 ÷ 0,8) = **0,813587** (K-31).

### C. Bahan (K-25..K-27)
| Kelompok | hijauan | konsentrat | silase | mineral dan premiks | obat dan vitamin | vaksin | alas kandang |
|---|---|---|---|---|---|---|---|
| kelompok penggemukan sapi | 86901,506 | 32360,465 | 30986,594 | 1103,511 | 122,612 | 0 | 3065,309 |
| kelompok induk perah | 120057,964 | 23471,332 | 41025,522 | 1143,409 | 107,195 | 7,146 | 3573,154 |
| kelompok kambing dan domba | 31666,485 | 3537,599 | 2509,192 | 201,057 | 83,774 | 8,377 | 837,738 |

Angka di atas = pemakaian rencana = (ekor-hari × pemakaian per ekor-hari + ekor masuk × dosis) × (1 + selisih pakai).

| Bahan | Pemakaian | Stok target = pakai bulan berikut × hari stok ÷ hari | Unit dibeli | Nilai beli | Harga rata-rata | Bahan dipakai Rp | Stok akhir | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|
| hijauan | 238625,955 | 238625,955 × 3 ÷ 31 = 23092,834 | max(0; 238625,955 + 23092,834 − 25567,067) = 236151,723 | × 600 = 141.691.034 | (15.336.111 + 141.691.034) ÷ (25567,067 + 236151,723) = 599,9842 | 143.171.808 | 23092,834 | 13.855.336 |
| konsentrat | 59369,396 | 59369,396 × 14 ÷ 31 = 26811,985 | max(0; 59369,396 + 26811,985 − 29684,698) = 56496,684 | × 5.100 = 288.133.086 | (150.283.688 + 288.133.086) ÷ (29684,698 + 56496,684) = 5087,1402 | 302.020.445 | 26811,985 | 136.396.330 |
| silase | 74521,308 | 74521,308 × 30 ÷ 31 = 72117,394 | max(0; 74521,308 + 72117,394 − 79844,258) = 66794,444 | × 1.200 = 80.153.333 | (93.471.242 + 80.153.333) ÷ (79844,258 + 66794,444) = 1184,0297 | 88.235.440 | 72117,394 | 85.389.135 |
| mineral dan premiks | 2447,977 | 2447,977 × 30 ÷ 31 = 2369,01 | max(0; 2447,977 + 2369,01 − 2622,833) = 2194,155 | × 12.000 = 26.329.858 | (31.221.814 + 26.329.858) ÷ (2622,833 + 2194,155) = 11947,6474 | 29.247.571 | 2369,01 | 28.304.101 |
| obat dan vitamin | 313,581 | 313,581 × 30 ÷ 31 = 303,465 | max(0; 313,581 + 303,465 − 335,979) = 281,067 | × 8.000 = 2.248.533 | (2.673.605 + 2.248.533) ÷ (335,979 + 281,067) = 7976,939 | 2.501.414 | 303,465 | 2.420.724 |
| vaksin | 15,524 | 15,524 × 30 ÷ 31 = 15,023 | max(0; 15,524 + 15,023 − 16,633) = 13,914 | × 25.000 = 347.852 | (413.663 + 347.852) ÷ (16,633 + 13,914) = 24929,6114 | 386.999 | 15,023 | 374.516 |
| alas kandang | 7476,2 | 7476,2 × 10 ÷ 31 = 2411,678 | max(0; 7476,2 + 2411,678 − 2670,072) = 7217,806 | × 1.500 = 10.826.709 | (3.998.819 + 10.826.709) ÷ (2670,072 + 7217,806) = 1499,3641 | 11.209.546 | 2411,678 | 3.615.983 |

Pembelian bahan 549.730.405; pembelian ternak (K-28) = nol; jumlah 0. Pembelian bahan dan ternak = **549.730.405**.

### D. SDM (K-51..K-58)
Upah harian = jam kurang 359,1406 × 15.000 × 1,05 = 5.656.465. Upah borongan = (14507,9948 × 400 + 0 × 150) × 1,05 = 6.093.358. Upah harian dan borongan = **11.749.823**.

| Kelompok | Dasar upah | Gaji (dengan lembur) | Harian+borongan | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.200.000 | 36.960.000 | 11.749.823 | 2.800.000 | 2.800.000 | 3.541.440 | 57.851.263 | 7.856.423 | 1.142.400 | 0 | 8.400.000 |
| TIDAK_LANGSUNG | 4.725.000 | 9.922.500 | 0 | 787.500 | 787.500 | 996.030 | 12.493.530 | 1.600.403 | 321.300 | 0 | 2.362.500 |
| STAF_PABRIK | 8.400.000 | 25.200.000 | 0 | 2.100.000 | 2.100.000 | 2.656.080 | 32.056.080 | 4.064.516 | 856.800 | 0 | 6.300.000 |
| JUAL | 5.250.000 | 15.750.000 | 0 | 1.312.500 | 1.312.500 | 1.660.050 | 20.035.050 | 2.540.323 | 535.500 | 0 | 3.937.500 |
| UMUM | 10.500.000 | 52.500.000 | 0 | 4.375.000 | 4.375.000 | 5.483.500 | 66.733.500 | 8.467.742 | 1.768.871 | 0 | 13.125.000 |

Dasar upah = (gaji pokok + tunjangan) × 1,05; gaji = orang × dasar × (1 + lembur); THR = bonus = orang × dasar ÷ 12; BPJS = orang × [min(dasar; batas) × tarif] lima program; utang gaji = (gaji + harian/borongan) × 5 ÷ 31; utang BPJS = BPJS × 10 ÷ 31. THR dibayar bulan ini: 131.625.000.

### E. Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Belanja modal | Penyusutan | Harga perolehan akhir | Akumulasi akhir | AdP akhir | Laba pelepasan |
|---|---|---|---|---|---|---|
| kandang dan instalasi farm | 0 | 15.000.000 | 3.600.000.000 | 945.000.000 | 0 | 0 |
| mesin perah baru | 0 | 4.000.000 | 400.000.000 | 8.000.000 | 0 | 0 |
| kendaraan angkut lama | 0 | 0 | 0 | 0 | 0 | 10.000.000 |
| peralatan kantor | 0 | 1.000.000 | 36.000.000 | 21.000.000 | 0 | 0 |

Sewa: nilai kini anuitas di muka = 257.469.853,56; bulan ini tambah 0,00, bunga 2.454.698,54, bayar 12.000.000, liabilitas akhir 235.924.552,10; penyusutan hak guna 10.727.910,57, aset hak guna akhir 236.014.032,43. Biaya dibayar di muka: 15.000.000 + 0 − amortisasi 1.500.000 = 13.500.000.
Penyusutan PABRIK 29.727.910,57; JUAL 0,00; UMUM 1.000.000,00; jumlah **30.727.910,57**.

### F. Pool dan alokasi overhead (K-29..K-33)
| Pool | Bagian dasar | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 12.493.530 | 2.498.706 | 9.994.824 | 8.131.655 | 0 |
| staf farm | 32.056.080 | 0 | 32.056.080 | 26.080.397 | 0 |
| penyusutan kandang | 29.727.911 | 0 | 29.727.911 | 24.186.230 | 0 |
| listrik dan air kandang | 15.226.112 | 7.613.056 | 7.613.056 | 6.193.880 | 5.506.112 |
| pemeliharaan kandang | 8.120.593 | 0 | 8.120.593 | 6.606.806 | 0 |
| sanitasi dan biosekuriti | 6.090.445 | 2.436.178 | 3.654.267 | 2.973.063 | 1.835.371 |
| rumah tangga farm | 5.075.371 | 0 | 5.075.371 | 4.129.253 | 0 |
| laboratorium kesehatan | 4.060.296 | 0 | 4.060.296 | 3.303.403 | 0 |
| asuransi ternak | 7.105.519 | 0 | 7.105.519 | 5.780.955 | 0 |

Pool tunai dasar = dasar × 1,01507412. Listrik bertarif = 300 × 18081,1485 × 1,01507412 = 5.506.112; sanitasi bertarif = 100 × 18081,1485 × 1,01507412 = 1.835.371. Beban kapasitas menganggur = jumlah tetap 107.407.916 × (1 − 0,813587) = **20.022.275**. Overhead farm tunai (pool 4–9 + bertarif) = 53.019.818.

| Kelompok | Jam orang | Ekor-hari | Luas | Keluaran kg | Overhead teralokasi | Overhead mengikuti kegiatan | Overhead | Upah langsung |
|---|---|---|---|---|---|---|---|---|
| kelompok penggemukan sapi | 306,531 | 6130,618 | 2000 | 24346,768 | 31.231.208 | 2.489.213 | 33.720.420 | 12.220.179 |
| kelompok induk perah | 893,288 | 3573,154 | 1500 | 49684,702 | 42.000.168 | 1.450.806 | 43.450.974 | 35.611.892 |
| kelompok kambing dan domba | 251,321 | 8377,377 | 1200 | 4402,565 | 26.702.205 | 3.401.463 | 30.103.668 | 10.019.191 |

Tiap pool: (variabel + tetap terserap) × basis kelompok ÷ jumlah basis. Upah langsung = biaya SDM LANGSUNG 57.851.263 × jam orang kelompok ÷ 1451,141.

### G. Biaya kelompok dan aset biologis (K-34, K-35, K-35a, K-35b)
**kelompok penggemukan sapi**
- biaya kelompok = pakan dan obat 272.209.253 + upah 12.220.179 + overhead 33.720.420 = 318.149.852; dikapitalisasi × 100% = **318.149.852**; langsung jadi biaya hasil 0
- biaya tersedia = 4.433.062.660 + beli ternak 0 + 318.149.852 = 4.751.212.513; per ekor = ÷ (227,4759 + 0) = **20.886.663,21**
- beban kematian dan culling = (1,1374 + 2,2748) × per ekor = **71.268.188**; biaya ternak dipanen = 56,01594 × per ekor = **1.169.986.081**
- sisa hari produksi = max(31; 0 − 472,2 + 31) = 31; porsi amortisasi = 0% × 31 ÷ 31 = 0; amortisasi = **0**
- saldo biaya akumulasi akhir = 4.751.212.513 − 71.268.188 − 1.169.986.081 − 0 = **3.509.958.244**
- nilai wajar dikurangi biaya menjual = 73040,305 × 56.000 × (1 − 3%) = 3.967.549.366; saldo penyesuaian = 40% × (3.967.549.366 − 3.509.958.244) = **183.036.449**
- dilepas saat panen = 40% × (24346,7683 × 56.000 × (1 − 3%) − 1.169.986.081) = 61.012.150; keuntungan (kerugian) nilai wajar = 183.036.449 − 191.160.431 + 61.012.150 = **52.888.167**
- biaya hasil berulang = 0 + 0 = 0; biaya ternak dipanen pindah ke persediaan = 1.169.986.081 + 61.012.150 + 0 = 1.230.998.231
**kelompok induk perah**
- biaya kelompok = pakan dan obat 260.062.025 + upah 35.611.892 + overhead 43.450.974 = 339.124.891; dikapitalisasi × 0% = **0**; langsung jadi biaya hasil 339.124.891
- biaya tersedia = 2.235.507.541 + beli ternak 0 + 0 = 2.235.507.541; per ekor = ÷ (115,725926 + 0) = **19.317.257,68**
- beban kematian dan culling = (0,3472 + 0,5786) × per ekor = **17.884.060**; biaya ternak dipanen = 0 × per ekor = **0**
- sisa hari produksi = max(31; 2800 − 1.590 + 31) = 1.241; porsi amortisasi = 75% × 31 ÷ 1.241 = 0,01873489; amortisasi = **41.546.935**
- saldo biaya akumulasi akhir = 2.235.507.541 − 17.884.060 − 0 − 41.546.935 = **2.176.076.546**
- biaya hasil berulang = 339.124.891 + 41.546.935 = 380.671.826; biaya ternak dipanen pindah ke persediaan = 0 + 0 + 0 = 0
**kelompok kambing dan domba**
- biaya kelompok = pakan dan obat 44.501.946 + upah 10.019.191 + overhead 30.103.668 = 84.624.806; dikapitalisasi × 60% = **50.774.883**; langsung jadi biaya hasil 33.849.922
- biaya tersedia = 523.055.615 + beli ternak 0 + 50.774.883 = 573.830.498; per ekor = ÷ (290,89125 + 0) = **1.972.663,32**
- beban kematian dan culling = (2,9089 + 4,3634) × per ekor = **14.345.762**; biaya ternak dipanen = 34,034276 × per ekor = **67.138.168**
- sisa hari produksi = max(31; 1500 − 390 + 31) = 1.141; porsi amortisasi = 30% × 31 ÷ 1.141 = 0,00815074; amortisasi = **4.012.991**
- saldo biaya akumulasi akhir = 573.830.498 − 14.345.762 − 67.138.168 − 4.012.991 = **488.333.576**
- biaya kemitraan = 1266,0751 × 3.000 = **3.798.225**
- biaya hasil berulang = 33.849.922 + 4.012.991 = 37.862.914; biaya ternak dipanen pindah ke persediaan = 67.138.168 + 0 + 3.798.225 = 70.936.394
Utang plasma = 3.798.225 × 10 ÷ 31 = **1.225.234** (awal 1.909.616; dibayar tunai 4.482.607).

### H. Produk jadi dan persediaan hasil (K-36a, K-36b)
| Kelompok → produk | Kg | Biaya masuk |
|---|---|---|
| kelompok penggemukan sapi → ternak hidup jual | 14608,061 | 738.598.939 |
| kelompok penggemukan sapi → karkas dan daging | 4869,354 | 492.399.292 |
| kelompok induk perah → susu segar mutu baik | 39747,762 | 304.537.461 |
| kelompok induk perah → susu segar mutu standar | 9936,94 | 76.134.365 |
| kelompok kambing dan domba → ternak hidup jual | 886,253 | 49.655.475 |
| kelompok kambing dan domba → karkas dan daging | 189,911 | 21.280.918 |
| kelompok kambing dan domba → susu segar mutu baik | 1568,245 | 18.931.457 |
| kelompok kambing dan domba → susu segar mutu standar | 1568,245 | 18.931.457 |

Kg = (susu kg × bauran mutu + bobot hidup dipanen × bauran jual) × (1 − susut pengolahan); biaya = biaya hasil berulang × bauran mutu + biaya ternak dipanen pindah × bauran jual.

| Produk | Produk jadi kg | Stok target | Susut kg | Volume jual | Stok akhir | Biaya rata-rata per kg | Beban pokok terjual | Beban susut | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| ternak hidup jual | 15494,314 | 15494,314 × 2 ÷ 31 = 999,633 | 0 | 519,63 + 15494,314 − 999,633 − 0 = 15014,31 | 999,633 | (26.822.086 + 788.254.414) ÷ (519,63 + 15494,314) = 50897,9258 | 764.197.247 | 0 | 50.879.253 |
| karkas dan daging | 5059,265 | 5059,265 × 5 ÷ 31 = 816,01 | 5,02 | 502,016 + 5059,265 − 816,01 − 5,02 = 4740,251 | 816,01 | (50.038.245 + 513.680.210) ÷ (502,016 + 5059,265) = 101364,8526 | 480.494.806 | 508.868 | 82.714.781 |
| susu segar mutu baik | 41316,007 | 41316,007 × 1 ÷ 31 = 1332,774 | 6,829 | 1365,849 + 41316,007 − 1332,774 − 6,829 = 41342,252 | 1332,774 | (10.979.465 + 323.468.918) ÷ (1365,849 + 41316,007) = 7835,8444 | 323.951.457 | 53.513 | 10.443.413 |
| susu segar mutu standar | 11505,185 | 11505,185 × 1 ÷ 31 = 371,135 | 0 | 386,523 + 11505,185 − 371,135 − 0 = 11520,573 | 371,135 | (3.303.126 + 95.065.822) ÷ (386,523 + 11505,185) = 8272,0619 | 95.298.897 | 0 | 3.070.052 |

### I. Penjualan (K-10..K-16)
| Produk | Kanal | Volume kg | Harga | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|---|---|
| ternak hidup jual | pedagang ternak dan jagal | 12011,448 | 60.000,0000 | 720.686.889 | 7.206.869 | 0 | 0 | 713.480.020 |
| ternak hidup jual | rumah potong dan pengolah daging | 3002,862 | 61.000,0000 | 183.174.584 | 0 | 0 | 0 | 183.174.584 |
| karkas dan daging | rumah potong dan pengolah daging | 2844,15 | 124.000,0000 | 352.674.646 | 0 | 0 | 0 | 352.674.646 |
| karkas dan daging | ritel dan horeka | 1896,1 | 132.000,0000 | 250.285.233 | 5.005.705 | 0 | 2.452.795 | 242.826.733 |
| susu segar mutu baik | pengolah susu dan koperasi | 28939,577 | 9.320,3883 | 269.728.092 | 0 | 1.348.640 | 0 | 268.379.452 |
| susu segar mutu baik | ritel dan horeka | 12402,676 | 10.679,6117 | 132.455.760 | 3.973.673 | 1.324.558 | 2.569.642 | 124.587.887 |
| susu segar mutu standar | pengolah susu dan koperasi | 11520,573 | 8.349,5146 | 96.191.196 | 0 | 0 | 0 | 96.191.196 |

Penjualan ekor culling: kelompok penggemukan sapi: 2,2748 × 434,64 × 80% × 30.000 = 23.728.830; kelompok kambing dan domba: 4,3634 × 37,2 × 50% × 25.000 = 2.028.966. Jumlah 25.757.797.
Pendapatan neto per kanal: pedagang ternak dan jagal 713.480.020; rumah potong dan pengolah daging 535.849.231; pengolah susu dan koperasi 364.570.648; ritel dan horeka 367.414.620.

### J. Laba rugi (K-37, K-40..K-45, K-100, K-83..K-87)
- **Pendapatan bersih** = 1.981.314.520 + 25.757.797 = **2.007.072.316**
- **Beban pokok** = produk terjual 1.663.942.406 + kapasitas menganggur 20.022.275 + kematian dan culling 103.498.010 + susut persediaan 562.381 = **1.788.025.073**; laba kotor **219.047.243**
- pengiriman = 5847,012 × 300 + 40460,15 × 150 + 14298,776 × 800 = 19.262.147; komisi = 713.480.020 × 1% + 367.414.620 × 2% = 14.483.093; promosi = 4.000.000 × 1,01507412 = 4.060.296; listing 2.000.000; khusus engine 3.000.000
- piutang per kanal = neto × (1 + porsi kena PPN × 11%) × hari piutang ÷ 31: pedagang ternak dan jagal 178.830.315; rumah potong dan pengolah daging 268.616.034; pengolah susu dan koperasi 188.047.892; ritel dan horeka 394.674.415; cadangan 4.840.896 − 3.581.908 = beban kerugian piutang 1.258.987
- **Beban penjualan** = 19.262.147 + 14.483.093 + 4.060.296 + 2.000.000 + SDM JUAL 20.035.050 + penyusutan JUAL 0 + 1.258.987 + 3.000.000 = **64.099.573**
- **Beban umum** = beban umum tunai 21.500.000 × 1,01507412 = 21.824.094 + SDM UMUM 66.733.500 + penyusutan UMUM 1.000.000 + imbalan kerja 4.000.000 + amortisasi dibayar di muka 1.500.000 + biaya bersama 3.000.000 = **98.057.594**
- **Lain-lain** = laba pelepasan 10.000.000 + lain-lain 0 − provisi 2.000.000 + nilai wajar 52.888.167 = **60.888.167**
- **Laba usaha** = 2.007.072.316 − 1.788.025.073 − 64.099.573 − 98.057.594 + 60.888.167 = **117.778.243**; EBITDA = + 30.727.911 = **148.506.154**
- **Beban keuangan** = bunga kredit investasi 1.160.000.000 × 12% ÷ 12 = 11.600.000 + bunga rekening koran 0 × 15% ÷ 12 = 0 + bunga sewa 2.454.699 − pendapatan bunga 300.000 = **13.754.699**
- **Laba sebelum pajak** = **104.023.545**; penghasilan kena pajak kumulatif (dengan koreksi) = 88.797.228; PPh tahun berjalan = max(0; itu) × 22% = 19.535.390; beban pajak kini = 19.535.390 − 0 = **19.535.390**
- beban pajak tangguhan = 12.000.000 − 9.000.000 = 3.000.000; **laba bersih** = 104.023.545 − 19.535.390 − (3.000.000) = **81.488.155**; OCI = -6.000.000; laba komprehensif 75.488.155

### K. PPN, modal kerja, arus kas, neraca (K-80..K-103)
- PPN keluaran = (713.480.020 × 100% + 535.849.231 × 100% + 364.570.648 × 60% + 367.414.620 × 100% + culling 25.757.797) × 11% = **204.736.846**
- dasar pembelian non-bahan = beban umum tunai 21.824.094 + overhead farm tunai 53.019.818 + pengiriman 19.262.147 + promosi 4.060.296 + listing 2.000.000 + khusus 3.000.000 = **103.166.355**
- PPN masukan = (549.730.405 + 103.166.355 + belanja modal 0) × 11% × 80% = **57.454.915**; setoran = 0; saldo PPN = -129.506.599 + 204.736.846 − 57.454.915 − 0 = **17.775.333**
- utang PPh = -10.000.000 + 19.535.390 − 5.000.000 = **4.535.390**
- utang usaha = 549.730.405 × (1 + 11% × 80%) × 20 ÷ 31 = 385.875.278; utang lain-lain = 103.166.355 × 1,088 × 20 ÷ 31 = 72.416.125; akrual = (21.824.094 + 53.019.818) × 5 ÷ 31 = 12.071.599
- liabilitas imbalan kerja = 102.000.000 + 4.000.000 − 0 + 6.000.000 = 112.000.000; provisi = 9.000.000 + 2.000.000 − 3.000.000 = 8.000.000
- **Aset modal kerja** = piutang 1.030.168.656 − cadangan 4.840.896 + persediaan bahan 270.356.124 + persediaan hasil 147.107.499 + aset biologis (6.174.368.366 + 183.036.449) + uang muka pemasok 8.000.000 + dibayar di muka 13.500.000 + PPN lebih bayar 0 + PPh lebih bayar 0 = **7.821.696.198**
- **Liabilitas modal kerja** = 385.875.278 + 72.416.125 + uang muka pelanggan 4.000.000 + akrual 12.071.599 + THR 0 + gaji 24.529.407 + BPJS 4.624.871 + bonus 34.125.000 + imbalan 112.000.000 + PPh 4.535.390 + PPN 17.775.333 + provisi 8.000.000 + plasma 1.225.234 = **681.178.236**
- **Arus kas operasi** = laba bersih 81.488.155 + penyusutan 30.727.911 + pajak tangguhan 3.000.000 − laba pelepasan 10.000.000 − kenaikan aset modal kerja (7.821.696.198 − 8.701.662.648) + kenaikan liabilitas modal kerja (681.178.236 − 2.367.535.114) − pengukuran kembali 6.000.000 = **-707.174.363**
- **Investasi** = 150.000.000 − 0 = **150.000.000**; **pendanaan sebelum rekening koran** = −20.000.000 − pokok sewa 9.545.301 + setoran 0 − dividen 100.000.000 = **-129.545.301**
- kas sebelum rekening koran = 628.094.060 + -707.174.363 + 150.000.000 + -129.545.301 = -58.625.604; kas minimum 300.000.000; saldo rekening koran awal 0 → tarik (lunasi) = **358.625.604**; pendanaan **229.080.303**; arus kas bersih -328.094.060; **kas akhir 300.000.000**
- uji kas metode langsung: 628.094.060 + masuk 2.453.975.956 − keluar 2.782.070.016 = 300.000.000 (selisih 0)
- **Jumlah aset** = kas 300.000.000 + 7.821.696.198 + aset tetap neto (4.036.000.000 − 974.000.000) + AdP 0 + hak guna 236.014.032 + pajak tangguhan 9.000.000 = **11.428.710.231**
- **Jumlah liabilitas** = 681.178.236 + kredit investasi 1.140.000.000 + rekening koran 358.625.604 + liabilitas sewa 235.924.552 = **2.415.728.393**
- **Ekuitas** = modal 5.500.000.000 + saldo laba (3.537.493.683 + 81.488.155 − 100.000.000 = 3.518.981.838) + akumulasi OCI -6.000.000 = **9.012.981.838**; aset − liabilitas − ekuitas = 0

## 4. Pemeriksaan identitas (semua harus nol, dihitung dengan pecahan penuh)
168 butir diperiksa; yang tidak nol: 0. Jenis butir per bulan: aset = liabilitas + ekuitas; kas tidak langsung = kas langsung; kas awal + arus kas bersih = kas akhir; mutasi ekor dan mutasi Rp aset biologis per kelompok; biaya per ekor × ekor keluar dan sisa = biaya tersedia; mutasi unit dan Rp tiap bahan; bahan dipakai = jumlah biaya bahan kelompok; mutasi kg dan Rp tiap produk; volume jual = jumlah kanal; pool dasar = alokasi + menganggur; bagian bertarif habis teralokasi; SDM langsung = upah kelompok; biaya masuk persediaan = biaya hasil berulang + biaya panen pindah; aset biologis + persediaan hasil menutup (awal + biaya kelompok + beli ternak + plasma + untung nilai wajar − kematian − beban pokok produk − susut = akhir).

## 5. Bukti syarat skenario bagian P
- 1. Tiga bulan BP; 3 kelompok, 3 pen, 4 produk, 4 kanal, 7 bahan, 9 pool.
- 2. Semua kelompok punya populasi, umur, bobot, dan biaya akumulasi awal; mortalitas dan culling tidak nol di semua kelompok.
- 3. Penggemukan menerima 100 ekor hanya di Februari (mati tiba 1%, susut 4%, karantina, harga bakalan, ADG tidak nol; porsi bulan 0,4). Induk perah tanpa ekor masuk. Kedua keadaan K-21 terpakai.
- 4. Porsi dijual < 1 dan berbeda antarbulan; induk perah tidak panen di Januari dan Maret, afkir 2% di Februari; ternak hidup dan karkas diproduksi tiap bulan; persentase karkas 50%.
- 5. Induk perah: laktasi 75%, 18 liter, 1,03 kg/liter, bauran 80/20, kapitalisasi kosong, sisa hari produksi Januari 1.300 > 31. Kambing dan domba: kapitalisasi 60%, laktasi 30%, 1,2 liter, bauran 50/50, afkir 1.500 hari. Penggemukan: kapitalisasi 100%, tanpa susu.
- 6. Penempatan diisi tiap bulan; kambing dan domba pindah ke pen penggemukan di Maret. Faktor serap 0,8846 / 1 / 0,8136 (Februari terpotong menjadi 1).
- 7. Hari libur 5/4/5; jam orang per ekor-hari berbeda; Januari jam kurang kandang induk perah 198,28 dan nol di dua pen lain; tarif jam 15.000; borongan 400 dan 150, kandang induk perah kosong.
- 8. Tiap kelompok punya ransum (porsi berjumlah 1; faktor segar 5, 1,15, 3) dan obat per ekor-hari; selisih pakai di tiga bahan; hari stok tidak nol; pemakaian berbeda antarbulan; silase tidak dibeli di Januari, bahan lain dibeli tiap bulan.
- 9. Semua dasar pool tidak nol; tarif listrik diisi tiga bulan; tarif sanitasi kosong di Februari; porsi variabel pool 1, 4, 6.
- 10. Penggemukan: porsi nilai wajar 40%, harga wajar 56.000, biaya menjual 3%, saldo awal penyesuaian 240 juta; induk perah kosong.
- 11. Tarif kemitraan 3.000 pada kambing dan domba (panen tiap bulan); hari bayar 10; utang plasma awal 2 juta.
- 12. Hari stok semua produk tidak nol; susut persediaan karkas 1% dan susu mutu baik 0,5% (keduanya punya stok awal); stok dan saldo awal tidak nol di tiga produk; volume jual positif tiap produk tiap bulan.
- 13. Porsi kanal berjumlah 1; potongan, klaim, retur ketiganya tidak nol di sel susu mutu baik × ritel dan horeka; culling dijual di penggemukan (80%) dan kambing dan domba (50%).
- 14. Ongkos kirim di tiga kanal, komisi di dua kanal, beban penjualan khusus di dua kanal.
- 15. Inflasi 0,4% / 0,6% / 0,5%; kenaikan upah 5% di Januari.
- 16. Tidak ada shift.
- 17. Porsi biaya bersama engine 1; blok K-17 kosong; L1.17 kosong; HC_KHUSUS kosong.
- 18. Neraca pembuka seimbang (aset 10.640.320.000); saldo Rp dan unit persediaan konsisten.
- Tambahan cabang yang ikut teruji: saldo PPN 87.122.748 / -129.506.599 / 17.775.333 (kurang, lebih, kurang bayar); utang PPh 12.685.843 / -10.000.000 / 4.535.390; beban pajak kini Februari negatif (-17.685.843) dan penghasilan kena pajak kumulatif Februari negatif (terpotong nol); rekening koran -200.000.000 / 0 / 358.625.604.

## 6. Akun TB `BIAYA_DISERAP` (revisi 11, bagian O)
Isi per bulan = jumlah atas semua kelompok dari upah langsung (K-33) + overhead (K-32, termasuk bagian mengikuti kegiatan); seluruhnya, tanpa porsi dikapitalisasi. Kredit, ditulis negatif, kumulatif.

| Bulan | Upah langsung | Overhead | Isi bulan itu | Uji: SDM LANGSUNG + pool − menganggur | Saldo `AKUN:BIAYA_DISERAP` |
|---|---|---|---|---|---|
| 2027-01 | 53.385.704,75 | 102.469.390,83 | 155.855.095,58 | 155.855.095,58 | **-155.855.096** |
| 2027-02 | 52.056.354,13 | 125.021.715,34 | 177.078.069,47 | 177.078.069,47 | **-332.933.165** |
| 2027-03 | 57.851.262,62 | 107.275.062,96 | 165.126.325,58 | 165.126.325,58 | **-498.059.491** |

Kontrol TB tiap bulan (diuji di `tulis.py`, pecahan penuh): jumlah akun neraca (saldo laba dari pos `L1.13.SALDO_LABA`) = 0; jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE`.
