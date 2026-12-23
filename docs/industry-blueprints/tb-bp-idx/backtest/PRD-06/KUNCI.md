# KUNCI PRD-06: peternakan ayam terpadu (REKAAN)

Semua angka di dokumen ini **REKAAN** untuk back test. Tidak ada data perusahaan, orang, merek, atau kota nyata. Masukan (`masukan/*.csv`) sudah ditetapkan penyusun workbook dan dipakai apa adanya; kunci dihitung tangan (skrip aritmetika penyusun kunci, pecahan penuh) dari `KEBIJAKAN.md` PRD-06 saja. Angka di bawah ditampilkan dibulatkan; `kunci.csv` dan `kunci_rinci.csv` ditulis dari pecahan yang sama.

## 1. Cerita bisnis

Sebuah peternakan ayam terpadu rekaan menjalankan empat flok di tiga jenis kandang:
- **flok layer berjalan** (kandang layer): sekitar 30.000 ayam petelur dewasa berumur 450 hari; biaya pemeliharaan langsung menjadi biaya telur, aset biologisnya diamortisasi menuju umur afkir 640 hari, dan sebagian diafkir tiap bulan (2%, 2%, lalu 15% di Maret) menjadi produk `ayam afkir layer`.
- **flok layer pengganti**: 6.500 pullet berumur 84 hari di kandang pullet; Februari dibeli 1.500 pullet siap bertelur (umur 129 hari, 1.450 g); mulai bertelur di Februari (10% flok) dan Maret (40%); Maret pindah ke kandang layer sehingga kandang pullet kosong. Biaya dikapitalisasi 100% / 90% / 60%.
- **flok broiler mandiri** (kandang broiler sendiri): DOC masuk tiap bulan, dipanen sebagai `ayam hidup broiler`; 50% flok diukur pada nilai wajar.
- **flok broiler kemitraan**: dipelihara di kandang plasma (tanpa penempatan kandang); perusahaan menanggung DOC, pakan, dan OVK, dan membayar biaya kemitraan 1.800 per kg hidup dipanen.

Produk (kg): telur grade besar, sedang, kecil, telur retak dan reject, ayam hidup broiler, ayam afkir layer. Kanal: agen dan pedagang telur, ritel modern, industri dan horeka, pengepul dan rumah potong ayam. Semua kanal dibebaskan PPN (porsi kena PPN nol) dan PPN masukan tidak dapat dikreditkan (porsi nol); PPN keluaran hanya timbul dari penjualan ekor culling. Kejadian lapis umum: kenaikan upah 5% di Januari, mesin grading telur baru (belanja Januari 150 juta dan Februari 250 juta, siap pakai Februari), sewa lahan kandang mulai Februari, setoran modal Februari, THR dibayar Maret, kendaraan lama dijual Maret, dividen Maret.

## 2. Masukan dalam bahasa biasa

### 2.1 Kalender dan indeks
| Bulan | Hari kalender | Hari libur | Hari kerja | Inflasi | Indeks inflasi | Naik upah | Indeks upah |
|---|---|---|---|---|---|---|---|
| Januari 2027 | 31 | 5 | 26 | 0,4% | 1,004 | 5% | 1,05 |
| Februari 2027 | 28 | 4 | 24 | 0,6% | 1,010024 | 0% | 1,05 |
| Maret 2027 | 31 | 5 | 26 | 0,5% | 1,01507412 | 0% | 1,05 |

Indeks bulan t = hasil kali (1 + tarif) sampai dan termasuk bulan t (K-07). Input skenario L1.17 kosong (faktor 1).

### 2.2 Flok
| Isian | flok layer berjalan | flok layer pengganti | flok broiler mandiri | flok broiler kemitraan |
|---|---|---|---|---|
| Populasi awal (ekor) | 30.000 | 6.500 | 18.000 | 12.000 |
| Umur awal (hari) | 450 | 84 | 30 | 30 |
| Bobot awal (kg/ekor) | 1,85 | 1 | 1,75 | 1,72 |
| Biaya akumulasi awal (Rp) | 600.000.000 | 234.000.000 | 549.000.000 | 369.600.000 |
| Penyesuaian nilai wajar awal (Rp) | 0 | 0 | 24.000.000 | 0 |
| Ekor diterima | kosong | 0 / 1.500 / 0 | 20.000 / 13.000 / 24.000 | 14.000 / 13.000 / 15.000 |
| Mati saat tiba | kosong | 0,2% | 0,5% | 0,6% |
| Mortalitas bulanan | 0,6% | 0,4% | 3% | 3,5% |
| Culling bulanan | 1% | 0,6% | 0,5% | 0,5% |
| Porsi panen/afkir | 2% / 2% / 15% | kosong | 47% / 55% / 46% | 46% / 52% / 47% |
| Porsi bulan | 0,5 | 0,5 | 0,95 / 1 / 0,95 | 0,95 / 1 / 0,95 |
| Fase produksi | 97% | 0% / 10% / 40% | kosong | kosong |
| HDP (butir/ekor produktif/hari) | 0,82 / 0,815 / 0,805 | 0 / 0,3 / 0,5 | kosong | kosong |
| Berat telur (g/butir) | 63 | 50 | kosong | kosong |
| Umur masuk (hari) | kosong | 129 | kosong | kosong |
| Bobot DOC/pullet (g) | kosong | 1.450 | 42 | 42 |
| Harga DOC/pullet (Rp/ekor) | kosong | 78.000 | 6.600 / 6.300 / 7.000 | 6.600 / 6.300 / 7.000 |
| Pertambahan bobot (g/hari) | 1 | 10 | 60 | 58 |
| Jam orang per ekor-hari | 0,0012 | 0,001 | 0,0015 | 0,0002 |
| Luas kandang (m2) | 4.800 | 900 | 2.000 | kosong |
| Porsi dikapitalisasi | kosong | 100% / 90% / 60% | 100% | 100% |
| Umur afkir (hari) | 640 | 640 | kosong | kosong |
| Porsi nilai wajar | kosong | kosong | 50% | kosong |
| Harga wajar (Rp/kg hidup) | kosong | kosong | 21.000 | kosong |
| Biaya menjual | kosong | kosong | 2% | kosong |
| Tarif kemitraan (Rp/kg) | kosong | kosong | kosong | 1.800 |
| Porsi culling dijual | 90% | 90% | 50% | 50% |
| Harga afkir (Rp/kg hidup) | 20.000 | 20.000 | 12.000 | 12.000 |
| Kandang Jan / Feb / Mar | kandang layer / kandang layer / kandang layer | kandang pullet / kandang pullet / kandang layer | kandang broiler / kandang broiler / kandang broiler | (tanpa) / (tanpa) / (tanpa) |

Bauran grade telur: flok layer berjalan: telur grade besar 38%, telur grade sedang 40%, telur grade kecil 14%, telur retak dan reject 8%; flok layer pengganti: telur grade besar 5%, telur grade sedang 30%, telur grade kecil 55%, telur retak dan reject 10%. Bauran panen: layer berjalan 100% ayam afkir layer; kedua flok broiler 100% ayam hidup broiler. Hari bayar plasma 14; utang plasma awal 16.000.000.

### 2.3 Kandang
| Kandang | Jumlah | Kapasitas ekor/kandang | Hari kosong | Anak kandang/kandang | Jam/orang/hari | Upah borongan Rp/ekor-hari |
|---|---|---|---|---|---|---|
| kandang pullet | 2 | 4.000 | 0 | 1 | 7 | 15 |
| kandang layer | 10 | 4.000 | 0 | 1,5 | 7 | 0 |
| kandang broiler | 2 | 12.000 | 3 | 2 | 7 | 25 |

Utilisasi normal 75%; tarif jam harian 15.000 (harga Des 2026); pekerja harian (memo) 4.

### 2.4 Bahan
| Bahan | Selisih pakai | Harga Jan / Feb / Mar | Hari stok | Stok awal | Saldo awal Rp |
|---|---|---|---|---|---|
| pakan pullet | 2% | 7.400 / 7.400 / 7.400 | 7 | 3.500 | 25.725.000 |
| pakan layer | 2% | 7.000 / 7.150 / 7.250 | 7 | 25.000 | 173.750.000 |
| pakan broiler | 1,5% | 8.200 / 8.200 / 8.350 | 7 | 14.000 | 114.100.000 |
| vaksin | 0% | 350 / 350 / 350 | 30 | 9.000 | 3.060.000 |
| obat dan vitamin | 3% | 150 / 150 / 150 | 30 | 120.000 | 17.760.000 |
| desinfektan dan sanitasi | 0% | 25.000 / 25.000 / 25.000 | 30 | 90 | 2.205.000 |
| sekam dan litter | 0% | 1.000 / 1.000 / 1.000 | 10 | 6.000 | 5.700.000 |

Pemakaian per ekor-hari (K-24) = pakan g ÷ 1.000 + OVK per ekor-hari; dosis per ekor masuk terpisah:
| Flok / bulan | pakan pullet | pakan layer | pakan broiler | vaksin | obat dan vitamin | desinfektan dan sanitasi | sekam dan litter |
|---|---|---|---|---|---|---|---|
| flok layer berjalan 01 | 0 | 0,11 | 0 | 0,01 | 0,05 | 0,0002 | 0 |
| flok layer berjalan 02 | 0 | 0,11 | 0 | 0,01 | 0,05 | 0,0002 | 0 |
| flok layer berjalan 03 | 0 | 0,111 | 0 | 0,01 | 0,05 | 0,0002 | 0 |
| flok layer pengganti 01 | 0,072 | 0 | 0 | 0,012 (+1/ekor masuk) | 0,06 | 0,0002 | 0,004 |
| flok layer pengganti 02 | 0,074 | 0 | 0 | 0,012 (+1/ekor masuk) | 0,06 | 0,0002 | 0,004 |
| flok layer pengganti 03 | 0,03 | 0,075 | 0 | 0,012 (+1/ekor masuk) | 0,06 | 0,0002 | 0,004 |
| flok broiler mandiri 01 | 0 | 0 | 0,085 | 0,005 (+2/ekor masuk) | 0,08 (+1/ekor masuk) | 0,0004 | 0,03 |
| flok broiler mandiri 02 | 0 | 0 | 0,085 | 0,005 (+2/ekor masuk) | 0,08 (+1/ekor masuk) | 0,0004 | 0,03 |
| flok broiler mandiri 03 | 0 | 0 | 0,085 | 0,005 (+2/ekor masuk) | 0,08 (+1/ekor masuk) | 0,0004 | 0,03 |
| flok broiler kemitraan 01 | 0 | 0 | 0,085 | 0,005 (+2/ekor masuk) | 0,08 (+1/ekor masuk) | 0,0003 | 0,03 |
| flok broiler kemitraan 02 | 0 | 0 | 0,085 | 0,005 (+2/ekor masuk) | 0,08 (+1/ekor masuk) | 0,0003 | 0,03 |
| flok broiler kemitraan 03 | 0 | 0 | 0,085 | 0,005 (+2/ekor masuk) | 0,08 (+1/ekor masuk) | 0,0003 | 0,03 |

### 2.5 Pool overhead peternakan (harga Des 2026)
| Pool | Dasar per bulan | Porsi variabel | Basis |
|---|---|---|---|
| SDM tidak langsung | dari lapis umum | 20% | jam orang |
| staf farm | dari lapis umum | 0% | jam orang |
| penyusutan kandang | dari lapis umum | 0% | luas |
| listrik dan air kandang | 10.000.000 | 50% | ekor-hari |
| pemeliharaan kandang | 7.000.000 | 0% | luas |
| sanitasi dan biosekuriti | 5.000.000 | 40% | ekor-hari |
| rumah tangga farm | 4.000.000 | 0% | jam orang |
| laboratorium kesehatan | 3.500.000 | 0% | keluaran kg |
| asuransi ternak | 4.500.000 | 0% | ekor-hari |

Tarif listrik per ekor-hari Jan / Feb / Mar: 20 / 20 / 20; tarif sanitasi: 8 / 0 / 8 (Februari kosong). Porsi biaya bersama engine = 1.

### 2.6 Produk, kanal, harga
| Produk | Hari stok | Susut persediaan | Stok awal kg | Saldo awal Rp |
|---|---|---|---|---|
| telur grade besar | 4 | 1% | 4.000 | 86.000.000 |
| telur grade sedang | 4 | 1% | 4.400 | 92.400.000 |
| telur grade kecil | 4 | 1% | 1.500 | 30.000.000 |
| telur retak dan reject | 2 | 2% | 300 | 3.600.000 |
| ayam hidup broiler | 0 | 0% | 0 | 0 |
| ayam afkir layer | 0 | 0% | 0 | 0 |

| Produk | Kanal | Porsi kanal | Harga Rp/kg Jan / Feb / Mar | Potongan | Klaim | Retur |
|---|---|---|---|---|---|---|
| telur grade besar | agen dan pedagang telur | 60% | 27.500 / 27.500 / 28.500 | 0% | 0% | 0% |
| telur grade besar | ritel modern | 40% | 30.000 / 30.000 / 31.000 | 5% | 1% | 1% |
| telur grade sedang | agen dan pedagang telur | 70% | 26.500 / 26.500 / 27.500 | 0% | 0% | 0% |
| telur grade sedang | ritel modern | 30% | 29.000 / 29.000 / 30.000 | 5% | 1% | 1% |
| telur grade kecil | agen dan pedagang telur | 60% | 24.500 / 24.500 / 25.500 | 0% | 0% | 0% |
| telur grade kecil | industri dan horeka | 40% | 24.000 / 24.000 / 25.000 | 0% | 0% | 0% |
| telur retak dan reject | industri dan horeka | 100% | 16.000 / 16.000 / 16.500 | 0% | 0% | 0% |
| ayam hidup broiler | industri dan horeka | 15% | 23.000 / 23.500 / 24.500 | 2% | 0% | 0% |
| ayam hidup broiler | pengepul dan rumah potong ayam | 85% | 21.500 / 22.000 / 23.000 | 0% | 0% | 0% |
| ayam afkir layer | pengepul dan rumah potong ayam | 100% | 21.000 / 20.500 / 22.500 | 0% | 0% | 0% |

| Kanal | Kirim Rp/kg | Komisi | Listing/bulan | Beban jual khusus/bulan | Hari piutang | Cadangan | Porsi kena PPN | Piutang awal | Cadangan awal | UM pelanggan Jan/Feb/Mar (awal) |
|---|---|---|---|---|---|---|---|---|---|---|
| agen dan pedagang telur | 150 | 1% | 0 | 0 | 7 | 0,5% | 0% | 230.000.000 | 1.150.000 | 0 / 0 / 0 (0) |
| ritel modern | 450 | 0% | 2.000.000 | 2.500.000 | 30 | 1% | 0% | 420.000.000 | 4.200.000 | 6.000.000 / 8.000.000 / 4.000.000 (5.000.000) |
| industri dan horeka | 250 | 0% | 0 | 0 | 21 | 1% | 0% | 120.000.000 | 1.200.000 | 0 / 0 / 0 (0) |
| pengepul dan rumah potong ayam | 0 | 0,5% | 0 | 0 | 3 | 0,5% | 0% | 70.000.000 | 350.000 | 0 / 0 / 0 (0) |

### 2.7 Lapis umum
| Kelompok SDM | Orang | Gaji pokok | Tunjangan | Lembur | Utang gaji awal | Utang BPJS awal | Utang THR awal |
|---|---|---|---|---|---|---|---|
| LANGSUNG | 20 | 3.400.000 | 300.000 | 10% | 9.000.000 | 1.500.000 | 36.000.000 |
| TIDAK_LANGSUNG | 3 | 4.200.000 | 300.000 | 5% | 1.500.000 | 300.000 | 6.750.000 |
| STAF_PABRIK | 3 | 7.000.000 | 1.000.000 | 0% | 4.000.000 | 800.000 | 18.000.000 |
| JUAL | 3 | 4.500.000 | 500.000 | 0% | 2.500.000 | 500.000 | 11.250.000 |
| UMUM | 5 | 8.000.000 | 2.000.000 | 0% | 8.000.000 | 1.500.000 | 37.500.000 |

THR dan bonus masing-masing 1× gaji; THR dibayar bulan 3, bonus bulan 12. BPJS: Kesehatan 4% (batas 12.000.000), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10.000.000). Hari gaji belum dibayar 5, BPJS belum disetor 10, hari akrual 5. Imbalan kerja 4.000.000 per bulan; pesangon Februari 6.000.000; pengukuran kembali Maret 6.000.000 (liabilitas naik).

Beban umum dasar per bulan (departemen keuangan dan umum): SEWA_KANTOR_DASAR 6.000.000; UTIL_KANTOR_DASAR 1.500.000; KOMUNIKASI_DASAR 2.000.000; ATK_DASAR 1.000.000; PROFESIONAL_DASAR 8.000.000; TI_DASAR 3.000.000. Biaya bersama grup 10.000.000 × porsi entitas 30%. Promosi dasar 3.000.000.

| Aset | Tujuan | Umur (bulan) | Nilai sisa | Perolehan | Harga awal | Akumulasi awal | Kejadian |
|---|---|---|---|---|---|---|---|
| kandang dan instalasi farm | PABRIK | 240 | 0 | 2022-01 | 4.200.000.000 | 1.050.000.000 | - |
| mesin grading telur baru | PABRIK | 96 | 16.000.000 | - | 0 | 0 | belanja 150.000.000 / 250.000.000 / 0, siap 2027-02 |
| kendaraan angkut lama | JUAL | 96 | 48.000.000 | 2023-01 | 240.000.000 | 96.000.000 | dijual 2027-03 seharga 150.000.000 |
| peralatan kantor | UMUM | 36 | 0 | 2025-07 | 36.000.000 | 18.000.000 | - |

Sewa lahan kandang sewaan (tujuan PABRIK): mulai 2027-02, 24 bulan, 12.000.000 per bulan dibayar di muka, diskonto 12% setahun.
Biaya dibayar di muka: saldo awal 6.000.000, bayar Januari 12.000.000, masa manfaat 12 bulan. Provisi: beban 2.000.000 per bulan, pemakaian Maret 3.000.000, saldo awal 5.000.000.
Pinjaman: kredit investasi awal 1.200.000.000, bunga 12%, angsuran 20.000.000 per bulan; rekening koran awal 200.000.000, bunga 15%, plafon 3.000.000.000; kas minimum 350.000.000. Setoran modal Februari 500.000.000; dividen Maret 100.000.000.
Pajak: PPN 11%, porsi PPN masukan dapat dikreditkan 0%; PPh badan 22%, koreksi fiskal 2.000.000 per bulan, PPh 25 5.000.000 per bulan; saldo pajak tangguhan akhir 10.000.000 / 12.000.000 / 9.000.000 (awal 10.000.000). Hari utang bahan 20, hari utang lain 20. Uang muka pemasok 12.000.000 / 12.000.000 / 8.000.000 (awal 10.000.000). Lain-lain Februari 1.000.000; pendapatan bunga 300.000 per bulan.

### 2.8 Neraca pembuka 31 Des 2026 (dari `saldo_awal.csv`, selaras `tb_awal.csv`)
| Pos | Rp |
|---|---|
| Kas | 450.000.000 |
| Piutang neto | 833.100.000 |
| Persediaan bahan + hasil | 554.300.000 |
| Aset biologis | 1.776.600.000 |
| Uang muka pemasok | 10.000.000 |
| Dibayar di muka | 6.000.000 |
| Aset tetap neto | 3.312.000.000 |
| Pajak tangguhan | 10.000.000 |
| **Jumlah aset** | 6.952.000.000 |
| Liabilitas modal kerja | 985.100.000 |
| Pinjaman | 1.400.000.000 |
| **Jumlah liabilitas** | 2.385.100.000 |
| Modal disetor | 3.500.000.000 |
| Saldo laba | 1.066.900.000 |

Aset modal kerja pembuka 3.180.000.000; liabilitas modal kerja pembuka 985.100.000 (saldo PPN 2.000.000 kurang bayar masuk bertanda).

## 3.1 Hitungan Januari 2027 (31 hari)

### A. Populasi (K-19), ekor-hari (K-20), umur dan bobot (K-21), telur (K-22)
**flok layer berjalan** (kandang: kandang layer)
- ekor masuk hidup = 0 × (1 − 0%) = 0; tersedia = 30.000 + 0 = 30.000
- mati = 0 × 0% + 30.000 × 0,6% = 180; culling = × 1% = 300
- hidup sebelum panen = 30.000 × (1 − 0,6% − 1%) = 29.520; dipanen/diafkir = × 2% = **590,4**
- populasi akhir = 30.000 + 0 − 180 − 300 − 590,4 = **28929,6**
- ekor-hari = [30.000 + (-1070,4) × 0,5] × 31 = **913408,8**; produktif = × 97% = 886006,536
- tanpa ekor masuk: umur = 450 + 31 = **481**; bobot = 1,85 + 0,001 × 31 = **1,881** kg
- bobot hidup populasi = 54416,5776 kg; bobot hidup dipanen = 590,4 × 1,881 = **1110,5424** kg
- telur = 886006,536 × 0,82 = 726525,3595 butir × 63 g ÷ 1.000 = **45771,0976** kg; keluaran = 46881,64 kg; jam orang = 913408,8 × 0,0012 = 1096,0906
**flok layer pengganti** (kandang: kandang pullet)
- ekor masuk hidup = 0 × (1 − 0,2%) = 0; tersedia = 6.500 + 0 = 6.500
- mati = 0 × 0,2% + 6.500 × 0,4% = 26; culling = × 0,6% = 39
- hidup sebelum panen = 6.500 × (1 − 0,4% − 0,6%) = 6.435; dipanen/diafkir = × 0% = **0**
- populasi akhir = 6.500 + 0 − 26 − 39 − 0 = **6.435**
- ekor-hari = [6.500 + (-65) × 0,5] × 31 = **200492,5**; produktif = × 0% = 0
- tanpa ekor masuk: umur = 84 + 31 = **115**; bobot = 1 + 0,01 × 31 = **1,31** kg
- bobot hidup populasi = 8429,85 kg; bobot hidup dipanen = 0 × 1,31 = **0** kg
- telur = 0 × 0 = 0 butir × 50 g ÷ 1.000 = **0** kg; keluaran = 0 kg; jam orang = 200492,5 × 0,001 = 200,4925
**flok broiler mandiri** (kandang: kandang broiler)
- ekor masuk hidup = 20.000 × (1 − 0,5%) = 19.900; tersedia = 18.000 + 19.900 = 37.900
- mati = 20.000 × 0,5% + 37.900 × 3% = 1.237; culling = × 0,5% = 189,5
- hidup sebelum panen = 37.900 × (1 − 3% − 0,5%) = 36573,5; dipanen/diafkir = × 47% = **17189,545**
- populasi akhir = 18.000 + 20.000 − 1.237 − 189,5 − 17189,545 = **19383,955**
- ekor-hari = [18.000 + (1383,955) × 0,95] × 31 = **598757,47475**; produktif = × 0% = 0
- ada ekor masuk: umur = 0 + 31 × 0,95 = **29,45**; bobot = 0,042 + 0,06 × 31 × 0,95 = **1,809** kg (seluruh flok)
- bobot hidup populasi = 35065,5746 kg; bobot hidup dipanen = 17189,545 × 1,809 = **31095,8869** kg
- telur = 0 × 0 = 0 butir × 0 g ÷ 1.000 = **0** kg; keluaran = 31095,8869 kg; jam orang = 598757,47475 × 0,0015 = 898,1362
**flok broiler kemitraan** (kandang: tanpa penempatan)
- ekor masuk hidup = 14.000 × (1 − 0,6%) = 13.916; tersedia = 12.000 + 13.916 = 25.916
- mati = 14.000 × 0,6% + 25.916 × 3,5% = 991,06; culling = × 0,5% = 129,58
- hidup sebelum panen = 25.916 × (1 − 3,5% − 0,5%) = 24879,36; dipanen/diafkir = × 46% = **11444,5056**
- populasi akhir = 12.000 + 14.000 − 991,06 − 129,58 − 11444,5056 = **13434,8544**
- ekor-hari = [12.000 + (1434,8544) × 0,95] × 31 = **414256,46208**; produktif = × 0% = 0
- ada ekor masuk: umur = 0 + 31 × 0,95 = **29,45**; bobot = 0,042 + 0,058 × 31 × 0,95 = **1,7501** kg (seluruh flok)
- bobot hidup populasi = 23512,3387 kg; bobot hidup dipanen = 11444,5056 × 1,7501 = **20029,0293** kg
- telur = 0 × 0 = 0 butir × 0 g ÷ 1.000 = **0** kg; keluaran = 20029,0293 kg; jam orang = 414256,46208 × 0,0002 = 82,8513

### B. Kandang: kapasitas, utilisasi, jam kurang (K-23, K-23a)
| Kandang | Kapasitas ekor-hari | Ekor-hari terisi | Jam orang dibutuhkan | Jam orang tersedia | Jam kurang |
|---|---|---|---|---|---|
| kandang pullet | 2 × 4.000 × (31 − 0) = 248.000 | 200492,5 | 200,4925 | 2 × 7 × 26 = 364 | 0 |
| kandang layer | 10 × 4.000 × (31 − 0) = 1.240.000 | 913408,8 | 1096,0906 | 15 × 7 × 26 = 2.730 | 0 |
| kandang broiler | 2 × 12.000 × (31 − 3) = 672.000 | 598757,4748 | 898,1362 | 4 × 7 × 26 = 728 | 170,1362 |

Utilisasi rata-rata = 1712658,7748 ÷ 2.160.000 = **0,792898** (flok kemitraan tidak masuk pembilang). Faktor serap = min(1; 0,792898 ÷ 0,75) = **1** (K-31). Ekor-hari semua flok 2126915,2368; jam orang semua flok 2277,5706.

### C. Bahan (K-25..K-27) dan DOC/pullet (K-28)
| Flok | pakan pullet | pakan layer | pakan broiler | vaksin | obat dan vitamin | desinfektan dan sanitasi | sekam dan litter |
|---|---|---|---|---|---|---|---|
| flok layer berjalan | 0 | 102484,467 | 0 | 9134,088 | 47040,553 | 182,682 | 0 |
| flok layer pengganti | 14724,169 | 0 | 0 | 2405,91 | 12390,436 | 40,099 | 801,97 |
| flok broiler mandiri | 0 | 0 | 51657,801 | 42993,787 | 69937,616 | 239,503 | 17962,724 |
| flok broiler kemitraan | 0 | 0 | 35739,976 | 30071,282 | 48554,732 | 124,277 | 12427,694 |

Angka di atas = pemakaian rencana = (ekor-hari × pemakaian per ekor-hari + ekor masuk bruto × dosis) × (1 + selisih pakai).

| Bahan | Pemakaian | Stok target | Unit dibeli | Nilai beli | Harga rata-rata | Dipakai Rp | Stok akhir | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|
| pakan pullet | 14724,169 | 15098,077 × 7 ÷ 31 = 3409,243 | max(0; 14724,169 + 3409,243 − 3.500) = 14633,412 | × 7.400 = 108.287.252 | (25.725.000 + 108.287.252) ÷ (3.500 + 14633,412) = 7390,3493 | 108.816.754 | 3409,243 | 25.195.498 |
| pakan layer | 102484,467 | 89263,839 × 7 ÷ 31 = 20156,351 | max(0; 102484,467 + 20156,351 − 25.000) = 97640,818 | × 7.000 = 683.485.726 | (173.750.000 + 683.485.726) ÷ (25.000 + 97640,818) = 6989,8076 | 716.346.712 | 20156,351 | 140.889.014 |
| pakan broiler | 87397,777 | 63242,409 × 7 ÷ 31 = 14280,544 | max(0; 87397,777 + 14280,544 − 14.000) = 87678,321 | × 8.200 = 718.962.236 | (114.100.000 + 718.962.236) ÷ (14.000 + 87678,321) = 8193,1155 | 716.060.088 | 14280,544 | 117.002.147 |
| vaksin | 84605,068 | 67521,273 × 30 ÷ 31 = 65343,168 | max(0; 84605,068 + 65343,168 − 9.000) = 140948,235 | × 350 = 49.331.882 | (3.060.000 + 49.331.882) ÷ (9.000 + 140948,235) = 349,3998 | 29.560.993 | 65343,168 | 22.830.889 |
| obat dan vitamin | 177923,338 | 140515,869 × 30 ÷ 31 = 135983,099 | max(0; 177923,338 + 135983,099 − 120.000) = 193906,437 | × 150 = 29.085.966 | (17.760.000 + 29.085.966) ÷ (120.000 + 193906,437) = 149,2354 | 26.552.468 | 135983,099 | 20.293.498 |
| desinfektan dan sanitasi | 586,56 | 458,328 × 30 ÷ 31 = 443,543 | max(0; 586,56 + 443,543 − 90) = 940,103 | × 25.000 = 23.502.575 | (2.205.000 + 23.502.575) ÷ (90 + 940,103) = 24956,315 | 14.638.381 | 443,543 | 11.069.194 |
| sekam dan litter | 31192,388 | 22791,096 × 10 ÷ 31 = 7351,966 | max(0; 31192,388 + 7351,966 − 6.000) = 32544,354 | × 1.000 = 32.544.354 | (5.700.000 + 32.544.354) ÷ (6.000 + 32544,354) = 992,2168 | 30.949.610 | 7351,966 | 7.294.744 |

Pembelian bahan 1.645.199.991; pembelian DOC/pullet = 20.000 × 6.600 + 14.000 × 6.600 = 224.400.000. Pembelian bahan dan ternak = **1.869.599.991**.

### D. SDM (K-51..K-58)
Upah harian = jam kurang 170,1362 × 15.000 × 1,05 = 2.679.645. Upah borongan = (200492,5 × 15 + 598757,4748 × 25) × 1,05 = 18.875.141. Upah harian dan borongan = **21.554.786**.

| Kelompok | Dasar upah | Gaji (lembur) | Harian+borongan | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 3.885.000 | 85.470.000 | 21.554.786 | 6.475.000 | 6.475.000 | 8.189.580 | 128.164.366 | 17.262.062 | 2.641.800 | 42.475.000 | 6.475.000 |
| TIDAK_LANGSUNG | 4.725.000 | 14.883.750 | 0 | 1.181.250 | 1.181.250 | 1.494.045 | 18.740.295 | 2.400.605 | 481.950 | 7.931.250 | 1.181.250 |
| STAF_PABRIK | 8.400.000 | 25.200.000 | 0 | 2.100.000 | 2.100.000 | 2.656.080 | 32.056.080 | 4.064.516 | 856.800 | 20.100.000 | 2.100.000 |
| JUAL | 5.250.000 | 15.750.000 | 0 | 1.312.500 | 1.312.500 | 1.660.050 | 20.035.050 | 2.540.323 | 535.500 | 12.562.500 | 1.312.500 |
| UMUM | 10.500.000 | 52.500.000 | 0 | 4.375.000 | 4.375.000 | 5.483.500 | 66.733.500 | 8.467.742 | 1.768.871 | 41.875.000 | 4.375.000 |

Dasar upah = (gaji pokok + tunjangan) × 1,05; gaji = orang × dasar × (1 + lembur); THR = bonus = orang × dasar ÷ 12; BPJS = orang × min(dasar; batas) × tarif, lima program; utang gaji = (gaji + harian/borongan) × 5 ÷ 31; utang BPJS = BPJS × 10 ÷ 31.

### E. Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Belanja modal | Penyusutan | Harga perolehan akhir | Akumulasi akhir | AdP akhir | Hasil jual | Laba pelepasan |
|---|---|---|---|---|---|---|---|
| kandang dan instalasi farm | 0 | 17.500.000,00 | 4.200.000.000 | 1.067.500.000,00 | 0 | 0 | 0 |
| mesin grading telur baru | 150.000.000 | 0,00 | 0 | 0,00 | 150.000.000 | 0 | 0 |
| kendaraan angkut lama | 0 | 2.000.000,00 | 240.000.000 | 98.000.000,00 | 0 | 0 | 0 |
| peralatan kantor | 0 | 1.000.000,00 | 36.000.000 | 19.000.000,00 | 0 | 0 | 0 |

Sewa lahan kandang sewaan: nilai kini anuitas di muka = 257.469.853,56; bulan ini tambah 0,00, bunga 0,00, bayar 0, liabilitas akhir 0,00; penyusutan hak guna 0,00, aset hak guna akhir 0,00.
Biaya dibayar di muka: 6.000.000 + 12.000.000 − amortisasi 1.500.000 = 16.500.000. Penyusutan PABRIK 17.500.000,00; JUAL 2.000.000,00; UMUM 1.000.000,00; jumlah **20.500.000,00**.

### F. Pool dan alokasi overhead (K-29..K-33)
| Pool | Bagian dasar | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 18.740.295 | 3.748.059 | 14.992.236 | 14.992.236 | 0 |
| staf farm | 32.056.080 | 0 | 32.056.080 | 32.056.080 | 0 |
| penyusutan kandang | 17.500.000 | 0 | 17.500.000 | 17.500.000 | 0 |
| listrik dan air kandang | 10.040.000 | 5.020.000 | 5.020.000 | 5.020.000 | 42.708.458 |
| pemeliharaan kandang | 7.028.000 | 0 | 7.028.000 | 7.028.000 | 0 |
| sanitasi dan biosekuriti | 5.020.000 | 2.008.000 | 3.012.000 | 3.012.000 | 17.083.383 |
| rumah tangga farm | 4.016.000 | 0 | 4.016.000 | 4.016.000 | 0 |
| laboratorium kesehatan | 3.514.000 | 0 | 3.514.000 | 3.514.000 | 0 |
| asuransi ternak | 4.518.000 | 0 | 4.518.000 | 4.518.000 | 0 |

Pool tunai dasar = dasar × 1,004. Listrik bertarif = 20 × 2126915,2368 × 1,004 = 42.708.458; sanitasi bertarif = 8 × 2126915,2368 × 1,004 = 17.083.383. Beban kapasitas menganggur = jumlah tetap 91.656.316 × (1 − 1) = **0**. Overhead farm tunai (pool 4–9 + bertarif) = 93.927.841.

| Flok | Jam orang | Ekor-hari | Luas | Keluaran kg | Overhead teralokasi | Overhead mengikuti kegiatan | Overhead | Upah langsung |
|---|---|---|---|---|---|---|---|---|
| flok layer berjalan | 1096,091 | 913408,8 | 4.800 | 46881,64 | 51.757.619 | 25.677.748 | 77.435.367 | 61.679.648 |
| flok layer pengganti | 200,493 | 200492,5 | 900 | 0 | 9.537.503 | 5.636.245 | 15.173.748 | 11.282.195 |
| flok broiler mandiri | 898,136 | 598757,475 | 2.000 | 31095,887 | 34.612.024 | 16.832.270 | 51.444.294 | 50.540.282 |
| flok broiler kemitraan | 82,851 | 414256,462 | 0 | 20029,029 | 6.525.229 | 11.645.578 | 18.170.807 | 4.662.241 |

Tiap pool: (variabel + tetap terserap) × basis flok ÷ jumlah basis. Upah langsung = biaya SDM LANGSUNG 128.164.366 × jam orang flok ÷ 2277,571.

### G. Biaya flok dan aset biologis (K-34, K-35, K-35a, K-35b)
**flok layer berjalan**
- biaya flok = pakan dan OVK 731.117.342 + upah 61.679.648 + overhead 77.435.367 = 870.232.358; dikapitalisasi × 0% = **0**; langsung jadi biaya telur 870.232.358
- biaya tersedia = 600.000.000 + DOC/pullet 0 + 0 = 600.000.000; per ekor = ÷ (30.000 + 0) = **20.000,0000**
- beban kematian dan culling = (180 + 300) × per ekor = **9.600.000**; biaya ayam dipanen = 590,4 × per ekor = **11.808.000**
- sisa hari produksi = max(31; 640 − 481 + 31) = 190; porsi amortisasi = 97% × 31 ÷ 190 = 0,15826316; amortisasi = **91.569.797**
- saldo biaya akumulasi akhir = 600.000.000 − 9.600.000 − 11.808.000 − 91.569.797 = **487.022.203**
- biaya telur = 870.232.358 + 91.569.797 = 961.802.155; biaya ayam dipanen pindah ke persediaan = 11.808.000 + 0 + 0 = 11.808.000
**flok layer pengganti**
- biaya flok = pakan dan OVK 113.302.909 + upah 11.282.195 + overhead 15.173.748 = 139.758.852; dikapitalisasi × 100% = **139.758.852**; langsung jadi biaya telur 0
- biaya tersedia = 234.000.000 + DOC/pullet 0 + 139.758.852 = 373.758.852; per ekor = ÷ (6.500 + 0) = **57.501,3618**
- beban kematian dan culling = (26 + 39) × per ekor = **3.737.589**; biaya ayam dipanen = 0 × per ekor = **0**
- sisa hari produksi = max(31; 640 − 115 + 31) = 556; porsi amortisasi = 0% × 31 ÷ 556 = 0; amortisasi = **0**
- saldo biaya akumulasi akhir = 373.758.852 − 3.737.589 − 0 − 0 = **370.021.263**
- biaya telur = 0 + 0 = 0; biaya ayam dipanen pindah ke persediaan = 0 + 0 + 0 = 0
**flok broiler mandiri**
- biaya flok = pakan dan OVK 472.497.553 + upah 50.540.282 + overhead 51.444.294 = 574.482.129; dikapitalisasi × 100% = **574.482.129**; langsung jadi biaya telur 0
- biaya tersedia = 549.000.000 + DOC/pullet 132.000.000 + 574.482.129 = 1.255.482.129; per ekor = ÷ (18.000 + 20.000) = **33.039,0034**
- beban kematian dan culling = (1.237 + 189,5) × per ekor = **47.130.138**; biaya ayam dipanen = 17189,545 × per ekor = **567.925.435**
- sisa hari produksi = max(31; 0 − 29,45 + 31) = 31; porsi amortisasi = 0% × 31 ÷ 31 = 0; amortisasi = **0**
- saldo biaya akumulasi akhir = 1.255.482.129 − 47.130.138 − 567.925.435 − 0 = **640.426.555**
- nilai wajar − biaya menjual = 35065,5746 × 21.000 × (1 − 2%) = 721.649.525; saldo penyesuaian = 50% × (721.649.525 − 640.426.555) = **40.611.485**
- dilepas saat panen = 50% × (31095,8869 × 21.000 × (1 − 2%) − 567.925.435) = 36.013.959; keuntungan (kerugian) nilai wajar = 40.611.485 − 24.000.000 + 36.013.959 = **52.625.444**
- biaya telur = 0 + 0 = 0; biaya ayam dipanen pindah ke persediaan = 567.925.435 + 36.013.959 + 0 = 603.939.394
**flok broiler kemitraan**
- biaya flok = pakan dan OVK 326.007.202 + upah 4.662.241 + overhead 18.170.807 = 348.840.250; dikapitalisasi × 100% = **348.840.250**; langsung jadi biaya telur 0
- biaya tersedia = 369.600.000 + DOC/pullet 92.400.000 + 348.840.250 = 810.840.250; per ekor = ÷ (12.000 + 14.000) = **31.186,1635**
- beban kematian dan culling = (991,06 + 129,58) × per ekor = **34.948.462**; biaya ayam dipanen = 11444,5056 × per ekor = **356.910.223**
- sisa hari produksi = max(31; 0 − 29,45 + 31) = 31; porsi amortisasi = 0% × 31 ÷ 31 = 0; amortisasi = **0**
- saldo biaya akumulasi akhir = 810.840.250 − 34.948.462 − 356.910.223 − 0 = **418.981.566**
- biaya kemitraan = 20029,0293 × 1.800 = **36.052.253**
- biaya telur = 0 + 0 = 0; biaya ayam dipanen pindah ke persediaan = 356.910.223 + 0 + 36.052.253 = 392.962.475
Utang plasma = 36.052.253 × 14 ÷ 31 = **16.281.662** (awal 16.000.000; dibayar tunai 35.770.590).

### H. Produk jadi dan persediaan hasil (K-36a, K-36b)
| Flok → produk | Kg | Biaya masuk |
|---|---|---|
| flok layer berjalan → telur grade besar | 17393,017 | 365.484.819 |
| flok layer berjalan → telur grade sedang | 18308,439 | 384.720.862 |
| flok layer berjalan → telur grade kecil | 6407,954 | 134.652.302 |
| flok layer berjalan → telur retak dan reject | 3661,688 | 76.944.172 |
| flok layer berjalan → ayam afkir layer | 1110,542 | 11.808.000 |
| flok broiler mandiri → ayam hidup broiler | 31095,887 | 603.939.394 |
| flok broiler kemitraan → ayam hidup broiler | 20029,029 | 392.962.475 |

Kg = telur kg × bauran grade + bobot hidup dipanen × bauran panen (susut pengolahan nol); biaya = biaya telur × bauran grade + biaya ayam dipanen pindah × bauran panen.

| Produk | Produk jadi kg | Stok target | Susut kg | Volume jual | Stok akhir | Biaya per kg | Beban pokok terjual | Beban susut | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| telur grade besar | 17393,017 | 17393,017 × 4 ÷ 31 = 2244,26 | 4.000 × 1% = 40 | 4.000 + 17393,017 − 2244,26 − 40 = 19108,757 | 2244,26 | (86.000.000 + 365.484.819) ÷ (4.000 + 17393,017) = 21104,3079 | 403.277.087 | 844.172 | 47.363.560 |
| telur grade sedang | 18308,439 | 18308,439 × 4 ÷ 31 = 2362,379 | 4.400 × 1% = 44 | 4.400 + 18308,439 − 2362,379 − 44 = 20302,06 | 2362,379 | (92.400.000 + 384.720.862) ÷ (4.400 + 18308,439) = 21010,7291 | 426.561.080 | 924.472 | 49.635.310 |
| telur grade kecil | 6407,954 | 6407,954 × 4 ÷ 31 = 826,833 | 1.500 × 1% = 15 | 1.500 + 6407,954 − 826,833 − 15 = 7066,121 | 826,833 | (30.000.000 + 134.652.302) ÷ (1.500 + 6407,954) = 20821,1009 | 147.124.417 | 312.317 | 17.215.568 |
| telur retak dan reject | 3661,688 | 3661,688 × 2 ÷ 31 = 236,238 | 300 × 2% = 6 | 300 + 3661,688 − 236,238 − 6 = 3719,45 | 236,238 | (3.600.000 + 76.944.172) ÷ (300 + 3661,688) = 20330,7722 | 75.619.288 | 121.985 | 4.802.899 |
| ayam hidup broiler | 51124,916 | 51124,916 × 0 ÷ 31 = 0 | 0 × 0% = 0 | 0 + 51124,916 − 0 − 0 = 51124,916 | 0 | (0 + 996.901.869) ÷ (0 + 51124,916) = 19499,335 | 996.901.869 | 0 | 0 |
| ayam afkir layer | 1110,542 | 1110,542 × 0 ÷ 31 = 0 | 0 × 0% = 0 | 0 + 1110,542 − 0 − 0 = 1110,542 | 0 | (0 + 11.808.000) ÷ (0 + 1110,542) = 10632,6422 | 11.808.000 | 0 | 0 |

### I. Penjualan (K-10..K-16)
| Produk | Kanal | Volume kg | Harga | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|---|---|
| telur grade besar | agen dan pedagang telur | 11465,254 | 27.500 | 315.294.488 | 0 | 0 | 0 | 315.294.488 |
| telur grade besar | ritel modern | 7643,503 | 30.000 | 229.305.082 | 11.465.254 | 2.293.051 | 2.178.398 | 213.368.379 |
| telur grade sedang | agen dan pedagang telur | 14211,442 | 26.500 | 376.603.210 | 0 | 0 | 0 | 376.603.210 |
| telur grade sedang | ritel modern | 6090,618 | 29.000 | 176.627.920 | 8.831.396 | 1.766.279 | 1.677.965 | 164.352.280 |
| telur grade kecil | agen dan pedagang telur | 4239,673 | 24.500 | 103.871.978 | 0 | 0 | 0 | 103.871.978 |
| telur grade kecil | industri dan horeka | 2826,448 | 24.000 | 67.834.761 | 0 | 0 | 0 | 67.834.761 |
| telur retak dan reject | industri dan horeka | 3719,45 | 16.000 | 59.511.198 | 0 | 0 | 0 | 59.511.198 |
| ayam hidup broiler | industri dan horeka | 7668,737 | 23.000 | 176.380.961 | 3.527.619 | 0 | 0 | 172.853.342 |
| ayam hidup broiler | pengepul dan rumah potong ayam | 43456,179 | 21.500 | 934.307.843 | 0 | 0 | 0 | 934.307.843 |
| ayam afkir layer | pengepul dan rumah potong ayam | 1110,542 | 21.000 | 23.321.390 | 0 | 0 | 0 | 23.321.390 |

Penjualan ekor culling (K-14): flok layer berjalan: 300 × 1,881 × 90% × 20.000 = 10.157.400; flok layer pengganti: 39 × 1,31 × 90% × 20.000 = 919.620; flok broiler mandiri: 189,5 × 1,809 × 50% × 12.000 = 2.056.833; flok broiler kemitraan: 129,58 × 1,7501 × 50% × 12.000 = 1.360.668. Jumlah 14.494.521.
Pendapatan neto per kanal: agen dan pedagang telur 795.769.675; ritel modern 377.720.659; industri dan horeka 300.199.301; pengepul dan rumah potong ayam 957.629.233.

### J. Laba rugi (K-37, K-40..K-45, K-100, K-83..K-87)
- **Pendapatan bersih** = 2.431.318.868 + culling 14.494.521 = **2.445.813.389**
- **Beban pokok** = produk terjual 2.061.291.742 + kapasitas menganggur 0 + kematian dan culling 95.416.189 + susut persediaan 2.202.946 = **2.158.910.876**; laba kotor **286.902.513**
- pengiriman = 29916,369 × 150 + 13734,121 × 450 + 14214,636 × 250 = 14.221.469; komisi = 795.769.675 × 1% + 957.629.233 × 0,5% = 12.745.843; promosi = 3.000.000 × 1,004 = 3.012.000; listing 2.000.000; khusus engine 2.500.000
- piutang = neto × (1 + 0 × 11%) × hari piutang ÷ 31: agen dan pedagang telur 179.689.927; ritel modern 365.536.121; industri dan horeka 203.360.817; pengepul dan rumah potong ayam 92.673.797; cadangan 7.050.788 − 6.900.000 = beban kerugian piutang 150.788
- **Beban penjualan** = 14.221.469 + 12.745.843 + 3.012.000 + 2.000.000 + SDM JUAL 20.035.050 + penyusutan JUAL 2.000.000 + 150.788 + 2.500.000 = **56.665.149**
- **Beban umum** = beban umum tunai 21.586.000 + SDM UMUM 66.733.500 + penyusutan UMUM 1.000.000 + imbalan kerja 4.000.000 + amortisasi dibayar di muka 1.500.000 + biaya bersama 3.000.000 = **97.819.500**
- **Lain-lain** = laba pelepasan 0 + lain-lain 0 − provisi 2.000.000 + nilai wajar 52.625.444 = **50.625.444**
- **Laba usaha** = 2.445.813.389 − 2.158.910.876 − 56.665.149 − 97.819.500 + 50.625.444 = **183.043.307**; EBITDA = + 20.500.000,00 = **203.543.307**
- **Beban keuangan** = bunga kredit investasi 1.200.000.000 × 12% ÷ 12 = 12.000.000 + bunga rekening koran 200.000.000 × 15% ÷ 12 = 2.500.000 + bunga sewa 0,00 − pendapatan bunga 300.000 = **14.200.000**
- **Laba sebelum pajak** = **168.843.307**; penghasilan kena pajak kumulatif = 170.843.307; PPh tahun berjalan = 22% × 170.843.307 = 37.585.528; beban pajak kini = 37.585.528 − 0 = **37.585.528**
- beban pajak tangguhan = 10.000.000 − 10.000.000 = 0; **laba bersih** = 168.843.307 − 37.585.528 − (0) = **131.257.779**; OCI = 0; laba komprehensif **131.257.779**

### K. PPN, modal kerja, arus kas, neraca (K-80..K-103)
- PPN keluaran = (neto kanal × porsi kena PPN 0 + culling 14.494.521) × 11% = **1.594.397**
- dasar pembelian non-bahan = beban umum tunai 21.586.000 + overhead farm tunai 93.927.841 + pengiriman 14.221.469 + promosi 3.012.000 + listing 2.000.000 + khusus 2.500.000 = **137.247.310**
- PPN masukan = (1.869.599.991 + 137.247.310 + belanja modal 150.000.000) × 11% × 0% = **0**; setoran = saldo kurang bayar bulan lalu = 2.000.000; saldo PPN = 2.000.000 + 1.594.397 − 0 − 2.000.000 = **1.594.397**
- utang PPh = 0 + 37.585.528 − PPh 25 5.000.000 = **32.585.528**
- utang usaha = 1.869.599.991 × (1 + 11% × 0) × 20 ÷ 31 = 1.206.193.543; utang lain-lain = 137.247.310 × 20 ÷ 31 = 88.546.651; akrual = (21.586.000 + 93.927.841) × 5 ÷ 31 = 18.631.265
- liabilitas imbalan kerja = 100.000.000 + 4.000.000 − 0 + 0 = 104.000.000; provisi = 5.000.000 + 2.000.000 − 0 = 7.000.000
- **Aset modal kerja** = piutang 841.260.662 − cadangan 7.050.788 + persediaan bahan 344.574.985 + persediaan hasil 119.017.337 + aset biologis (1.916.451.587 + 40.611.485) + uang muka pemasok 12.000.000 + dibayar di muka 16.500.000 = **3.283.365.267**
- **Liabilitas modal kerja** = 1.206.193.543 + 88.546.651 + uang muka pelanggan 6.000.000 + akrual 18.631.265 + THR 124.943.750 + gaji 34.735.248 + BPJS 6.284.921 + bonus 15.443.750 + imbalan 104.000.000 + PPh (bertanda) 32.585.528 + PPN (bertanda) 1.594.397 + provisi 7.000.000 + plasma 16.281.662 = **1.662.240.715**
- **Arus kas operasi** = laba bersih 131.257.779 + penyusutan 20.500.000,00 + pajak tangguhan 0 − laba pelepasan 0 − kenaikan aset modal kerja (3.283.365.267 − 3.180.000.000) + kenaikan liabilitas modal kerja (1.662.240.715 − 985.100.000) − pengukuran kembali 0 = **725.533.227**
- **Investasi** = 0 − 150.000.000 = **-150.000.000**; **pendanaan sebelum rekening koran** = pencairan 0 − angsuran 20.000.000 − pokok sewa 0,00 + setoran 0 − dividen 0 = **-20.000.000**
- kas sebelum rekening koran = 450.000.000 + 725.533.227 + -150.000.000 + -20.000.000 = 1.005.533.227; kas minimum 350.000.000; saldo rekening koran awal 200.000.000 → tarik (lunasi) = **-200.000.000**; pendanaan **-220.000.000**; arus kas bersih **355.533.227**; **kas akhir 805.533.227**
- uji kas metode langsung: 450.000.000 + masuk 2.447.447.125 − keluar 2.091.913.897 = 805.533.227 (selisih 0)
- **Jumlah aset** = kas 805.533.227 + 3.283.365.267 + aset tetap neto (4.476.000.000 − 1.184.500.000) + AdP 150.000.000 + hak guna 0,00 + pajak tangguhan (bertanda) 10.000.000 = **7.540.398.494**
- **Jumlah liabilitas** = 1.662.240.715 + kredit investasi 1.180.000.000 + rekening koran 0 + liabilitas sewa 0,00 = **2.842.240.715**
- **Ekuitas** = modal 3.500.000.000 + saldo laba (1.066.900.000 + 131.257.779 − 0 = 1.198.157.779) + akumulasi OCI 0 = **4.698.157.779**; aset − liabilitas − ekuitas = 0

## 3.2 Hitungan Februari 2027 (28 hari)

### A. Populasi (K-19), ekor-hari (K-20), umur dan bobot (K-21), telur (K-22)
**flok layer berjalan** (kandang: kandang layer)
- ekor masuk hidup = 0 × (1 − 0%) = 0; tersedia = 28929,6 + 0 = 28929,6
- mati = 0 × 0% + 28929,6 × 0,6% = 173,5776; culling = × 1% = 289,296
- hidup sebelum panen = 28929,6 × (1 − 0,6% − 1%) = 28466,7264; dipanen/diafkir = × 2% = **569,334528**
- populasi akhir = 28929,6 + 0 − 173,5776 − 289,296 − 569,334528 = **27897,391872**
- ekor-hari = [28929,6 + (-1032,208128) × 0,5] × 28 = **795577,886208**; produktif = × 97% = 771710,549622
- tanpa ekor masuk: umur = 481 + 28 = **509**; bobot = 1,881 + 0,001 × 28 = **1,909** kg
- bobot hidup populasi = 53256,1211 kg; bobot hidup dipanen = 569,334528 × 1,909 = **1086,8596** kg
- telur = 771710,549622 × 0,815 = 628944,0979 butir × 63 g ÷ 1.000 = **39623,4782** kg; keluaran = 40710,3378 kg; jam orang = 795577,886208 × 0,0012 = 954,6935
**flok layer pengganti** (kandang: kandang pullet)
- ekor masuk hidup = 1.500 × (1 − 0,2%) = 1.497; tersedia = 6.435 + 1.497 = 7.932
- mati = 1.500 × 0,2% + 7.932 × 0,4% = 34,728; culling = × 0,6% = 47,592
- hidup sebelum panen = 7.932 × (1 − 0,4% − 0,6%) = 7852,68; dipanen/diafkir = × 0% = **0**
- populasi akhir = 6.435 + 1.500 − 34,728 − 47,592 − 0 = **7852,68**
- ekor-hari = [6.435 + (1417,68) × 0,5] × 28 = **200027,52**; produktif = × 10% = 20002,752
- ada ekor masuk: umur = 129 + 28 × 0,5 = **143**; bobot = 1,45 + 0,01 × 28 × 0,5 = **1,59** kg (seluruh flok)
- bobot hidup populasi = 12485,7612 kg; bobot hidup dipanen = 0 × 1,59 = **0** kg
- telur = 20002,752 × 0,3 = 6000,8256 butir × 50 g ÷ 1.000 = **300,0413** kg; keluaran = 300,0413 kg; jam orang = 200027,52 × 0,001 = 200,0275
**flok broiler mandiri** (kandang: kandang broiler)
- ekor masuk hidup = 13.000 × (1 − 0,5%) = 12.935; tersedia = 19383,955 + 12.935 = 32318,955
- mati = 13.000 × 0,5% + 32318,955 × 3% = 1034,56865; culling = × 0,5% = 161,594775
- hidup sebelum panen = 32318,955 × (1 − 3% − 0,5%) = 31187,791575; dipanen/diafkir = × 55% = **17153,285366**
- populasi akhir = 19383,955 + 13.000 − 1034,56865 − 161,594775 − 17153,285366 = **14034,506209**
- ekor-hari = [19383,955 + (-5349,448791) × 1] × 28 = **392966,173845**; produktif = × 0% = 0
- ada ekor masuk: umur = 0 + 28 × 1 = **28**; bobot = 0,042 + 0,06 × 28 × 1 = **1,722** kg (seluruh flok)
- bobot hidup populasi = 24167,4197 kg; bobot hidup dipanen = 17153,285366 × 1,722 = **29537,9574** kg
- telur = 0 × 0 = 0 butir × 0 g ÷ 1.000 = **0** kg; keluaran = 29537,9574 kg; jam orang = 392966,173845 × 0,0015 = 589,4493
**flok broiler kemitraan** (kandang: tanpa penempatan)
- ekor masuk hidup = 13.000 × (1 − 0,6%) = 12.922; tersedia = 13434,8544 + 12.922 = 26356,8544
- mati = 13.000 × 0,6% + 26356,8544 × 3,5% = 1000,489904; culling = × 0,5% = 131,784272
- hidup sebelum panen = 26356,8544 × (1 − 3,5% − 0,5%) = 25302,580224; dipanen/diafkir = × 52% = **13157,341716**
- populasi akhir = 13434,8544 + 13.000 − 1000,489904 − 131,784272 − 13157,341716 = **12145,238508**
- ekor-hari = [13434,8544 + (-1289,615892) × 1] × 28 = **340066,678211**; produktif = × 0% = 0
- ada ekor masuk: umur = 0 + 28 × 1 = **28**; bobot = 0,042 + 0,058 × 28 × 1 = **1,666** kg (seluruh flok)
- bobot hidup populasi = 20233,9674 kg; bobot hidup dipanen = 13157,341716 × 1,666 = **21920,1313** kg
- telur = 0 × 0 = 0 butir × 0 g ÷ 1.000 = **0** kg; keluaran = 21920,1313 kg; jam orang = 340066,678211 × 0,0002 = 68,0133

### B. Kandang: kapasitas, utilisasi, jam kurang (K-23, K-23a)
| Kandang | Kapasitas ekor-hari | Ekor-hari terisi | Jam orang dibutuhkan | Jam orang tersedia | Jam kurang |
|---|---|---|---|---|---|
| kandang pullet | 2 × 4.000 × (28 − 0) = 224.000 | 200027,52 | 200,0275 | 2 × 7 × 24 = 336 | 0 |
| kandang layer | 10 × 4.000 × (28 − 0) = 1.120.000 | 795577,8862 | 954,6935 | 15 × 7 × 24 = 2.520 | 0 |
| kandang broiler | 2 × 12.000 × (28 − 3) = 600.000 | 392966,1738 | 589,4493 | 4 × 7 × 24 = 672 | 0 |

Utilisasi rata-rata = 1388571,5801 ÷ 1.944.000 = **0,714286** (flok kemitraan tidak masuk pembilang). Faktor serap = min(1; 0,714286 ÷ 0,75) = **0,952381** (K-31). Ekor-hari semua flok 1728638,2583; jam orang semua flok 1812,1836.

### C. Bahan (K-25..K-27) dan DOC/pullet (K-28)
| Flok | pakan pullet | pakan layer | pakan broiler | vaksin | obat dan vitamin | desinfektan dan sanitasi | sekam dan litter |
|---|---|---|---|---|---|---|---|
| flok layer berjalan | 0 | 89263,839 | 0 | 7955,779 | 40972,261 | 159,116 | 0 |
| flok layer pengganti | 15098,077 | 0 | 0 | 3900,33 | 12361,701 | 40,006 | 800,11 |
| flok broiler mandiri | 0 | 0 | 33903,157 | 27964,831 | 45770,413 | 157,186 | 11788,985 |
| flok broiler kemitraan | 0 | 0 | 29339,253 | 27700,333 | 41411,494 | 102,02 | 10202 |

Angka di atas = pemakaian rencana = (ekor-hari × pemakaian per ekor-hari + ekor masuk bruto × dosis) × (1 + selisih pakai).

| Bahan | Pemakaian | Stok target | Unit dibeli | Nilai beli | Harga rata-rata | Dipakai Rp | Stok akhir | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|
| pakan pullet | 15098,077 | 7411,807 × 7 ÷ 28 = 1852,952 | max(0; 15098,077 + 1852,952 − 3409,243) = 13541,786 | × 7.400 = 100.209.214 | (25.195.498 + 100.209.214) ÷ (3409,243 + 13541,786) = 7398,059 | 111.696.466 | 1852,952 | 13.708.246 |
| pakan layer | 89263,839 | 108434,909 × 7 ÷ 28 = 27108,727 | max(0; 89263,839 + 27108,727 − 20156,351) = 96216,215 | × 7.150 = 687.945.940 | (140.889.014 + 687.945.940) ÷ (20156,351 + 96216,215) = 7122,2538 | 635.759.718 | 27108,727 | 193.075.236 |
| pakan broiler | 63242,409 | 88676 × 7 ÷ 28 = 22169 | max(0; 63242,409 + 22169 − 14280,544) = 71130,865 | × 8.200 = 583.273.095 | (117.002.147 + 583.273.095) ÷ (14280,544 + 71130,865) = 8198,8489 | 518.514.960 | 22169 | 181.760.282 |
| vaksin | 67521,273 | 93986,508 × 30 ÷ 28 = 100699,831 | max(0; 67521,273 + 100699,831 − 65343,168) = 102877,936 | × 350 = 36.007.278 | (22.830.889 + 36.007.278) ÷ (65343,168 + 102877,936) = 349,7669 | 23.616.704 | 100699,831 | 35.221.463 |
| obat dan vitamin | 140515,869 | 180727,066 × 30 ÷ 28 = 193636,143 | max(0; 140515,869 + 193636,143 − 135983,099) = 198168,912 | × 150 = 29.725.337 | (20.293.498 + 29.725.337) ÷ (135983,099 + 198168,912) = 149,6889 | 21.033.661 | 193636,143 | 28.985.174 |
| desinfektan dan sanitasi | 458,328 | 575,968 × 30 ÷ 28 = 617,108 | max(0; 458,328 + 617,108 − 443,543) = 631,893 | × 25.000 = 15.797.331 | (11.069.194 + 15.797.331) ÷ (443,543 + 631,893) = 24981,983 | 11.449.931 | 617,108 | 15.416.593 |
| sekam dan litter | 22791,096 | 31803,752 × 10 ÷ 28 = 11358,483 | max(0; 22791,096 + 11358,483 − 7351,966) = 26797,612 | × 1.000 = 26.797.612 | (7.294.744 + 26.797.612) ÷ (7351,966 + 26797,612) = 998,3244 | 22.752.906 | 11358,483 | 11.339.450 |

Pembelian bahan 1.479.755.807; pembelian DOC/pullet = 1.500 × 78.000 + 13.000 × 6.300 + 13.000 × 6.300 = 280.800.000. Pembelian bahan dan ternak = **1.760.555.807**.

### D. SDM (K-51..K-58)
Upah harian = jam kurang 0 × 15.000 × 1,05 = 0. Upah borongan = (200027,52 × 15 + 392966,1738 × 25) × 1,05 = 13.465.796. Upah harian dan borongan = **13.465.796**.

| Kelompok | Dasar upah | Gaji (lembur) | Harian+borongan | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 3.885.000 | 85.470.000 | 13.465.796 | 6.475.000 | 6.475.000 | 8.189.580 | 120.075.376 | 17.667.106 | 2.924.850 | 48.950.000 | 12.950.000 |
| TIDAK_LANGSUNG | 4.725.000 | 14.883.750 | 0 | 1.181.250 | 1.181.250 | 1.494.045 | 18.740.295 | 2.657.812 | 533.588 | 9.112.500 | 2.362.500 |
| STAF_PABRIK | 8.400.000 | 25.200.000 | 0 | 2.100.000 | 2.100.000 | 2.656.080 | 32.056.080 | 4.500.000 | 948.600 | 22.200.000 | 4.200.000 |
| JUAL | 5.250.000 | 15.750.000 | 0 | 1.312.500 | 1.312.500 | 1.660.050 | 20.035.050 | 2.812.500 | 592.875 | 13.875.000 | 2.625.000 |
| UMUM | 10.500.000 | 52.500.000 | 0 | 4.375.000 | 4.375.000 | 5.483.500 | 66.733.500 | 9.375.000 | 1.958.393 | 46.250.000 | 8.750.000 |

Dasar upah = (gaji pokok + tunjangan) × 1,05; gaji = orang × dasar × (1 + lembur); THR = bonus = orang × dasar ÷ 12; BPJS = orang × min(dasar; batas) × tarif, lima program; utang gaji = (gaji + harian/borongan) × 5 ÷ 28; utang BPJS = BPJS × 10 ÷ 28.

### E. Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Belanja modal | Penyusutan | Harga perolehan akhir | Akumulasi akhir | AdP akhir | Hasil jual | Laba pelepasan |
|---|---|---|---|---|---|---|---|
| kandang dan instalasi farm | 0 | 17.500.000,00 | 4.200.000.000 | 1.085.000.000,00 | 0 | 0 | 0 |
| mesin grading telur baru | 250.000.000 | 4.000.000,00 | 400.000.000 | 4.000.000,00 | 0 | 0 | 0 |
| kendaraan angkut lama | 0 | 2.000.000,00 | 240.000.000 | 100.000.000,00 | 0 | 0 | 0 |
| peralatan kantor | 0 | 1.000.000,00 | 36.000.000 | 20.000.000,00 | 0 | 0 | 0 |

Sewa lahan kandang sewaan: nilai kini anuitas di muka = 257.469.853,56; bulan ini tambah 257.469.853,56, bunga 0,00, bayar 12.000.000, liabilitas akhir 245.469.853,56; penyusutan hak guna 10.727.910,57, aset hak guna akhir 246.741.943,00.
Biaya dibayar di muka: 16.500.000 + 0 − amortisasi 1.500.000 = 15.000.000. Penyusutan PABRIK 32.227.910,57; JUAL 2.000.000,00; UMUM 1.000.000,00; jumlah **35.227.910,57**.

### F. Pool dan alokasi overhead (K-29..K-33)
| Pool | Bagian dasar | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 18.740.295 | 3.748.059 | 14.992.236 | 14.278.322 | 0 |
| staf farm | 32.056.080 | 0 | 32.056.080 | 30.529.603 | 0 |
| penyusutan kandang | 32.227.911 | 0 | 32.227.911 | 30.693.252 | 0 |
| listrik dan air kandang | 10.100.240 | 5.050.120 | 5.050.120 | 4.809.639 | 34.919.323 |
| pemeliharaan kandang | 7.070.168 | 0 | 7.070.168 | 6.733.494 | 0 |
| sanitasi dan biosekuriti | 5.050.120 | 2.020.048 | 3.030.072 | 2.885.783 | 0 |
| rumah tangga farm | 4.040.096 | 0 | 4.040.096 | 3.847.711 | 0 |
| laboratorium kesehatan | 3.535.084 | 0 | 3.535.084 | 3.366.747 | 0 |
| asuransi ternak | 4.545.108 | 0 | 4.545.108 | 4.328.675 | 0 |

Pool tunai dasar = dasar × 1,010024. Listrik bertarif = 20 × 1728638,2583 × 1,010024 = 34.919.323; sanitasi bertarif = 0 × 1728638,2583 × 1,010024 = 0. Beban kapasitas menganggur = jumlah tetap 106.546.875 × (1 − 0,952381) = **5.073.650**. Overhead farm tunai (pool 4–9 + bertarif) = 69.260.139.

| Flok | Jam orang | Ekor-hari | Luas | Keluaran kg | Overhead teralokasi | Overhead mengikuti kegiatan | Overhead | Upah langsung |
|---|---|---|---|---|---|---|---|---|
| flok layer berjalan | 954,693 | 795577,886 | 4.800 | 40710,338 | 61.208.319 | 16.071.055 | 77.279.374 | 63.258.037 |
| flok layer pengganti | 200,028 | 200027,52 | 900 | 300,041 | 12.379.234 | 4.040.652 | 16.419.885 | 13.253.834 |
| flok broiler mandiri | 589,449 | 392966,174 | 2.000 | 29537,957 | 32.182.701 | 7.938.105 | 40.120.806 | 39.056.938 |
| flok broiler kemitraan | 68,013 | 340066,678 | 0 | 21920,131 | 6.521.199 | 6.869.510 | 13.390.709 | 4.506.567 |

Tiap pool: (variabel + tetap terserap) × basis flok ÷ jumlah basis. Upah langsung = biaya SDM LANGSUNG 120.075.376 × jam orang flok ÷ 1812,184.

### G. Biaya flok dan aset biologis (K-34, K-35, K-35a, K-35b)
**flok layer berjalan**
- biaya flok = pakan dan OVK 648.650.499 + upah 63.258.037 + overhead 77.279.374 = 789.187.910; dikapitalisasi × 0% = **0**; langsung jadi biaya telur 789.187.910
- biaya tersedia = 487.022.203 + DOC/pullet 0 + 0 = 487.022.203; per ekor = ÷ (28929,6 + 0) = **16.834,7368**
- beban kematian dan culling = (173,5776 + 289,296) × per ekor = **7.792.355**; biaya ayam dipanen = 569,334528 × per ekor = **9.584.597**
- sisa hari produksi = max(28; 640 − 509 + 28) = 159; porsi amortisasi = 97% × 28 ÷ 159 = 0,17081761; amortisasi = **80.223.679**
- saldo biaya akumulasi akhir = 487.022.203 − 7.792.355 − 9.584.597 − 80.223.679 = **389.421.571**
- biaya telur = 789.187.910 + 80.223.679 = 869.411.590; biaya ayam dipanen pindah ke persediaan = 9.584.597 + 0 + 0 = 9.584.597
**flok layer pengganti**
- biaya flok = pakan dan OVK 116.709.268 + upah 13.253.834 + overhead 16.419.885 = 146.382.987; dikapitalisasi × 90% = **131.744.688**; langsung jadi biaya telur 14.638.299
- biaya tersedia = 370.021.263 + DOC/pullet 117.000.000 + 131.744.688 = 618.765.951; per ekor = ÷ (6.435 + 1.500) = **77.979,3259**
- beban kematian dan culling = (34,728 + 47,592) × per ekor = **6.419.258**; biaya ayam dipanen = 0 × per ekor = **0**
- sisa hari produksi = max(28; 640 − 143 + 28) = 525; porsi amortisasi = 10% × 28 ÷ 525 = 0,00533333; amortisasi = **3.265.849**
- saldo biaya akumulasi akhir = 618.765.951 − 6.419.258 − 0 − 3.265.849 = **609.080.844**
- biaya telur = 14.638.299 + 3.265.849 = 17.904.148; biaya ayam dipanen pindah ke persediaan = 0 + 0 + 0 = 0
**flok broiler mandiri**
- biaya flok = pakan dan OVK 310.295.413 + upah 39.056.938 + overhead 40.120.806 = 389.473.157; dikapitalisasi × 100% = **389.473.157**; langsung jadi biaya telur 0
- biaya tersedia = 640.426.555 + DOC/pullet 81.900.000 + 389.473.157 = 1.111.799.712; per ekor = ÷ (19383,955 + 13.000) = **34.331,8076**
- beban kematian dan culling = (1034,56865 + 161,594775) × per ekor = **41.066.453**; biaya ayam dipanen = 17153,285366 × per ekor = **588.903.293**
- sisa hari produksi = max(28; 0 − 28 + 28) = 28; porsi amortisasi = 0% × 28 ÷ 28 = 0; amortisasi = **0**
- saldo biaya akumulasi akhir = 1.111.799.712 − 41.066.453 − 588.903.293 − 0 = **481.829.967**
- nilai wajar − biaya menjual = 24167,4197 × 21.000 × (1 − 2%) = 497.365.497; saldo penyesuaian = 50% × (497.365.497 − 481.829.967) = **7.767.765**
- dilepas saat panen = 50% × (29537,9574 × 21.000 × (1 − 2%) − 588.903.293) = 9.493.935; keuntungan (kerugian) nilai wajar = 7.767.765 − 40.611.485 + 9.493.935 = **-23.349.785**
- biaya telur = 0 + 0 = 0; biaya ayam dipanen pindah ke persediaan = 588.903.293 + 9.493.935 + 0 = 598.397.228
**flok broiler kemitraan**
- biaya flok = pakan dan OVK 269.169.166 + upah 4.506.567 + overhead 13.390.709 = 287.066.442; dikapitalisasi × 100% = **287.066.442**; langsung jadi biaya telur 0
- biaya tersedia = 418.981.566 + DOC/pullet 81.900.000 + 287.066.442 = 787.948.008; per ekor = ÷ (13434,8544 + 13.000) = **29.807,1628**
- beban kematian dan culling = (1000,489904 + 131,784272) × per ekor = **33.749.881**; biaya ayam dipanen = 13157,341716 × per ekor = **392.183.026**
- sisa hari produksi = max(28; 0 − 28 + 28) = 28; porsi amortisasi = 0% × 28 ÷ 28 = 0; amortisasi = **0**
- saldo biaya akumulasi akhir = 787.948.008 − 33.749.881 − 392.183.026 − 0 = **362.015.101**
- biaya kemitraan = 21920,1313 × 1.800 = **39.456.236**
- biaya telur = 0 + 0 = 0; biaya ayam dipanen pindah ke persediaan = 392.183.026 + 0 + 39.456.236 = 431.639.262
Utang plasma = 39.456.236 × 14 ÷ 28 = **19.728.118** (awal 16.281.662; dibayar tunai 36.009.781).

### H. Produk jadi dan persediaan hasil (K-36a, K-36b)
| Flok → produk | Kg | Biaya masuk |
|---|---|---|
| flok layer berjalan → telur grade besar | 15056,922 | 330.376.404 |
| flok layer berjalan → telur grade sedang | 15849,391 | 347.764.636 |
| flok layer berjalan → telur grade kecil | 5547,287 | 121.717.623 |
| flok layer berjalan → telur retak dan reject | 3169,878 | 69.552.927 |
| flok layer berjalan → ayam afkir layer | 1086,86 | 9.584.597 |
| flok layer pengganti → telur grade besar | 15,002 | 895.207 |
| flok layer pengganti → telur grade sedang | 90,012 | 5.371.244 |
| flok layer pengganti → telur grade kecil | 165,023 | 9.847.281 |
| flok layer pengganti → telur retak dan reject | 30,004 | 1.790.415 |
| flok broiler mandiri → ayam hidup broiler | 29537,957 | 598.397.228 |
| flok broiler kemitraan → ayam hidup broiler | 21920,131 | 431.639.262 |

Kg = telur kg × bauran grade + bobot hidup dipanen × bauran panen (susut pengolahan nol); biaya = biaya telur × bauran grade + biaya ayam dipanen pindah × bauran panen.

| Produk | Produk jadi kg | Stok target | Susut kg | Volume jual | Stok akhir | Biaya per kg | Beban pokok terjual | Beban susut | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| telur grade besar | 15071,924 | 15071,924 × 4 ÷ 28 = 2153,132 | 2244,26 × 1% = 22,443 | 2244,26 + 15071,924 − 2153,132 − 22,443 = 15140,609 | 2153,132 | (47.363.560 + 331.271.611) ÷ (2244,26 + 15071,924) = 21865,9706 | 331.064.122 | 490.729 | 47.080.320 |
| telur grade sedang | 15939,404 | 15939,404 × 4 ÷ 28 = 2277,058 | 2362,379 × 1% = 23,624 | 2362,379 + 15939,404 − 2277,058 − 23,624 = 16001,101 | 2277,058 | (49.635.310 + 353.135.880) ÷ (2362,379 + 15939,404) = 22007,2106 | 352.139.609 | 519.894 | 50.111.688 |
| telur grade kecil | 5712,31 | 5712,31 × 4 ÷ 28 = 816,044 | 826,833 × 1% = 8,268 | 826,833 + 5712,31 − 816,044 − 8,268 = 5714,83 | 816,044 | (17.215.568 + 131.564.904) ÷ (826,833 + 5712,31) = 22752,2912 | 130.025.472 | 188.123 | 18.566.876 |
| telur retak dan reject | 3199,882 | 3199,882 × 2 ÷ 28 = 228,563 | 236,238 × 2% = 4,725 | 236,238 + 3199,882 − 228,563 − 4,725 = 3202,833 | 228,563 | (4.802.899 + 71.343.342) ÷ (236,238 + 3199,882) = 22160,5283 | 70.976.461 | 104.703 | 5.065.077 |
| ayam hidup broiler | 51458,089 | 51458,089 × 0 ÷ 28 = 0 | 0 × 0% = 0 | 0 + 51458,089 − 0 − 0 = 51458,089 | 0 | (0 + 1.030.036.490) ÷ (0 + 51458,089) = 20016,9986 | 1.030.036.490 | 0 | 0 |
| ayam afkir layer | 1086,86 | 1086,86 × 0 ÷ 28 = 0 | 0 × 0% = 0 | 0 + 1086,86 − 0 − 0 = 1086,86 | 0 | (0 + 9.584.597) ÷ (0 + 1086,86) = 8818,6154 | 9.584.597 | 0 | 0 |

### I. Penjualan (K-10..K-16)
| Produk | Kanal | Volume kg | Harga | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|---|---|
| telur grade besar | agen dan pedagang telur | 9084,366 | 27.500 | 249.820.056 | 0 | 0 | 0 | 249.820.056 |
| telur grade besar | ritel modern | 6056,244 | 30.000 | 181.687.314 | 9.084.366 | 1.816.873 | 1.726.029 | 169.060.045 |
| telur grade sedang | agen dan pedagang telur | 11200,771 | 26.500 | 296.820.432 | 0 | 0 | 0 | 296.820.432 |
| telur grade sedang | ritel modern | 4800,33 | 29.000 | 139.209.582 | 6.960.479 | 1.392.096 | 1.322.491 | 129.534.516 |
| telur grade kecil | agen dan pedagang telur | 3428,898 | 24.500 | 84.007.998 | 0 | 0 | 0 | 84.007.998 |
| telur grade kecil | industri dan horeka | 2285,932 | 24.000 | 54.862.366 | 0 | 0 | 0 | 54.862.366 |
| telur retak dan reject | industri dan horeka | 3202,833 | 16.000 | 51.245.320 | 0 | 0 | 0 | 51.245.320 |
| ayam hidup broiler | industri dan horeka | 7718,713 | 23.500 | 181.389.763 | 3.627.795 | 0 | 0 | 177.761.967 |
| ayam hidup broiler | pengepul dan rumah potong ayam | 43739,375 | 22.000 | 962.266.259 | 0 | 0 | 0 | 962.266.259 |
| ayam afkir layer | pengepul dan rumah potong ayam | 1086,86 | 20.500 | 22.280.622 | 0 | 0 | 0 | 22.280.622 |

Penjualan ekor culling (K-14): flok layer berjalan: 289,296 × 1,909 × 90% × 20.000 = 9.940.789; flok layer pengganti: 47,592 × 1,59 × 90% × 20.000 = 1.362.083; flok broiler mandiri: 161,5948 × 1,722 × 50% × 12.000 = 1.669.597; flok broiler kemitraan: 131,7843 × 1,666 × 50% × 12.000 = 1.317.316. Jumlah 14.289.785.
Pendapatan neto per kanal: agen dan pedagang telur 630.648.486; ritel modern 298.594.562; industri dan horeka 283.869.654; pengepul dan rumah potong ayam 984.546.881.

### J. Laba rugi (K-37, K-40..K-45, K-100, K-83..K-87)
- **Pendapatan bersih** = 2.197.659.583 + culling 14.289.785 = **2.211.949.368**
- **Beban pokok** = produk terjual 1.923.826.751 + kapasitas menganggur 5.073.650 + kematian dan culling 89.027.947 + susut persediaan 1.303.450 = **2.019.231.796**; laba kotor **192.717.571**
- pengiriman = 23714,035 × 150 + 10856,574 × 450 + 13207,478 × 250 = 11.744.433; komisi = 630.648.486 × 1% + 984.546.881 × 0,5% = 11.229.219; promosi = 3.000.000 × 1,010024 = 3.030.072; listing 2.000.000; khusus engine 2.500.000
- piutang = neto × (1 + 0 × 11%) × hari piutang ÷ 28: agen dan pedagang telur 157.662.122; ritel modern 319.922.745; industri dan horeka 212.902.240; pengepul dan rumah potong ayam 105.487.166; cadangan 6.643.996 − 7.050.788 = beban kerugian piutang -406.792
- **Beban penjualan** = 11.744.433 + 11.229.219 + 3.030.072 + 2.000.000 + SDM JUAL 20.035.050 + penyusutan JUAL 2.000.000 + -406.792 + 2.500.000 = **52.131.983**
- **Beban umum** = beban umum tunai 21.715.516 + SDM UMUM 66.733.500 + penyusutan UMUM 1.000.000 + imbalan kerja 4.000.000 + amortisasi dibayar di muka 1.500.000 + biaya bersama 3.000.000 = **97.949.016**
- **Lain-lain** = laba pelepasan 0 + lain-lain 1.000.000 − provisi 2.000.000 + nilai wajar -23.349.785 = **-24.349.785**
- **Laba usaha** = 2.211.949.368 − 2.019.231.796 − 52.131.983 − 97.949.016 + -24.349.785 = **18.286.788**; EBITDA = + 35.227.910,57 = **53.514.699**
- **Beban keuangan** = bunga kredit investasi 1.180.000.000 × 12% ÷ 12 = 11.800.000 + bunga rekening koran 0 × 15% ÷ 12 = 0 + bunga sewa 0,00 − pendapatan bunga 300.000 = **11.500.000**
- **Laba sebelum pajak** = **6.786.788**; penghasilan kena pajak kumulatif = 179.630.095; PPh tahun berjalan = 22% × 179.630.095 = 39.518.621; beban pajak kini = 39.518.621 − 37.585.528 = **1.933.093**
- beban pajak tangguhan = 10.000.000 − 12.000.000 = -2.000.000; **laba bersih** = 6.786.788 − 1.933.093 − (-2.000.000) = **6.853.695**; OCI = 0; laba komprehensif **6.853.695**

### K. PPN, modal kerja, arus kas, neraca (K-80..K-103)
- PPN keluaran = (neto kanal × porsi kena PPN 0 + culling 14.289.785) × 11% = **1.571.876**
- dasar pembelian non-bahan = beban umum tunai 21.715.516 + overhead farm tunai 69.260.139 + pengiriman 11.744.433 + promosi 3.030.072 + listing 2.000.000 + khusus 2.500.000 = **110.250.160**
- PPN masukan = (1.760.555.807 + 110.250.160 + belanja modal 250.000.000) × 11% × 0% = **0**; setoran = saldo kurang bayar bulan lalu = 1.594.397; saldo PPN = 1.594.397 + 1.571.876 − 0 − 1.594.397 = **1.571.876**
- utang PPh = 32.585.528 + 1.933.093 − PPh 25 5.000.000 = **29.518.621**
- utang usaha = 1.760.555.807 × (1 + 11% × 0) × 20 ÷ 28 = 1.257.539.862; utang lain-lain = 110.250.160 × 20 ÷ 28 = 78.750.114; akrual = (21.715.516 + 69.260.139) × 5 ÷ 28 = 16.245.653
- liabilitas imbalan kerja = 104.000.000 + 4.000.000 − 6.000.000 + 0 = 102.000.000; provisi = 7.000.000 + 2.000.000 − 0 = 9.000.000
- **Aset modal kerja** = piutang 795.974.273 − cadangan 6.643.996 + persediaan bahan 479.506.445 + persediaan hasil 120.823.961 + aset biologis (1.842.347.483 + 7.767.765) + uang muka pemasok 12.000.000 + dibayar di muka 15.000.000 = **3.266.775.932**
- **Liabilitas modal kerja** = 1.257.539.862 + 78.750.114 + uang muka pelanggan 8.000.000 + akrual 16.245.653 + THR 140.387.500 + gaji 37.012.419 + BPJS 6.958.305 + bonus 30.887.500 + imbalan 102.000.000 + PPh (bertanda) 29.518.621 + PPN (bertanda) 1.571.876 + provisi 9.000.000 + plasma 19.728.118 = **1.737.599.968**
- **Arus kas operasi** = laba bersih 6.853.695 + penyusutan 35.227.910,57 + pajak tangguhan -2.000.000 − laba pelepasan 0 − kenaikan aset modal kerja (3.266.775.932 − 3.283.365.267) + kenaikan liabilitas modal kerja (1.737.599.968 − 1.662.240.715) − pengukuran kembali 0 = **132.030.194**
- **Investasi** = 0 − 250.000.000 = **-250.000.000**; **pendanaan sebelum rekening koran** = pencairan 0 − angsuran 20.000.000 − pokok sewa 12.000.000,00 + setoran 500.000.000 − dividen 0 = **468.000.000**
- kas sebelum rekening koran = 805.533.227 + 132.030.194 + -250.000.000 + 468.000.000 = 1.155.563.421; kas minimum 350.000.000; saldo rekening koran awal 0 → tarik (lunasi) = **0**; pendanaan **468.000.000**; arus kas bersih **350.030.194**; **kas akhir 1.155.563.421**
- uji kas metode langsung: 805.533.227 + masuk 2.762.107.633 − keluar 2.412.077.439 = 1.155.563.421 (selisih 0)
- **Jumlah aset** = kas 1.155.563.421 + 3.266.775.932 + aset tetap neto (4.876.000.000 − 1.209.000.000) + AdP 0 + hak guna 246.741.943,00 + pajak tangguhan (bertanda) 12.000.000 = **8.348.081.296**
- **Jumlah liabilitas** = 1.737.599.968 + kredit investasi 1.160.000.000 + rekening koran 0 + liabilitas sewa 245.469.853,56 = **3.143.069.822**
- **Ekuitas** = modal 4.000.000.000 + saldo laba (1.198.157.779 + 6.853.695 − 0 = 1.205.011.474) + akumulasi OCI 0 = **5.205.011.474**; aset − liabilitas − ekuitas = 0

## 3.3 Hitungan Maret 2027 (31 hari)

### A. Populasi (K-19), ekor-hari (K-20), umur dan bobot (K-21), telur (K-22)
**flok layer berjalan** (kandang: kandang layer)
- ekor masuk hidup = 0 × (1 − 0%) = 0; tersedia = 27897,391872 + 0 = 27897,391872
- mati = 0 × 0% + 27897,391872 × 0,6% = 167,384351; culling = × 1% = 278,973919
- hidup sebelum panen = 27897,391872 × (1 − 0,6% − 1%) = 27451,033602; dipanen/diafkir = × 15% = **4117,65504**
- populasi akhir = 27897,391872 + 0 − 167,384351 − 278,973919 − 4117,65504 = **23333,378562**
- ekor-hari = [27897,391872 + (-4564,01331) × 0,5] × 31 = **794076,941723**; produktif = × 97% = 770254,633471
- tanpa ekor masuk: umur = 509 + 31 = **540**; bobot = 1,909 + 0,001 × 31 = **1,94** kg
- bobot hidup populasi = 45266,7544 kg; bobot hidup dipanen = 4117,65504 × 1,94 = **7988,2508** kg
- telur = 770254,633471 × 0,805 = 620054,9799 butir × 63 g ÷ 1.000 = **39063,4637** kg; keluaran = 47051,7145 kg; jam orang = 794076,941723 × 0,0012 = 952,8923
**flok layer pengganti** (kandang: kandang layer)
- ekor masuk hidup = 0 × (1 − 0,2%) = 0; tersedia = 7852,68 + 0 = 7852,68
- mati = 0 × 0,2% + 7852,68 × 0,4% = 31,41072; culling = × 0,6% = 47,11608
- hidup sebelum panen = 7852,68 × (1 − 0,4% − 0,6%) = 7774,1532; dipanen/diafkir = × 0% = **0**
- populasi akhir = 7852,68 + 0 − 31,41072 − 47,11608 − 0 = **7774,1532**
- ekor-hari = [7852,68 + (-78,5268) × 0,5] × 31 = **242215,9146**; produktif = × 40% = 96886,36584
- tanpa ekor masuk: umur = 143 + 31 = **174**; bobot = 1,59 + 0,01 × 31 = **1,9** kg
- bobot hidup populasi = 14770,8911 kg; bobot hidup dipanen = 0 × 1,9 = **0** kg
- telur = 96886,36584 × 0,5 = 48443,1829 butir × 50 g ÷ 1.000 = **2422,1591** kg; keluaran = 2422,1591 kg; jam orang = 242215,9146 × 0,001 = 242,2159
**flok broiler mandiri** (kandang: kandang broiler)
- ekor masuk hidup = 24.000 × (1 − 0,5%) = 23.880; tersedia = 14034,506209 + 23.880 = 37914,506209
- mati = 24.000 × 0,5% + 37914,506209 × 3% = 1257,435186; culling = × 0,5% = 189,572531
- hidup sebelum panen = 37914,506209 × (1 − 3% − 0,5%) = 36587,498491; dipanen/diafkir = × 46% = **16830,249306**
- populasi akhir = 14034,506209 + 24.000 − 1257,435186 − 189,572531 − 16830,249306 = **19757,249185**
- ekor-hari = [14034,506209 + (5722,742977) × 0,95] × 31 = **603604,473133**; produktif = × 0% = 0
- ada ekor masuk: umur = 0 + 31 × 0,95 = **29,45**; bobot = 0,042 + 0,06 × 31 × 0,95 = **1,809** kg (seluruh flok)
- bobot hidup populasi = 35740,8638 kg; bobot hidup dipanen = 16830,249306 × 1,809 = **30445,921** kg
- telur = 0 × 0 = 0 butir × 0 g ÷ 1.000 = **0** kg; keluaran = 30445,921 kg; jam orang = 603604,473133 × 0,0015 = 905,4067
**flok broiler kemitraan** (kandang: tanpa penempatan)
- ekor masuk hidup = 15.000 × (1 − 0,6%) = 14.910; tersedia = 12145,238508 + 14.910 = 27055,238508
- mati = 15.000 × 0,6% + 27055,238508 × 3,5% = 1036,933348; culling = × 0,5% = 135,276193
- hidup sebelum panen = 27055,238508 × (1 − 3,5% − 0,5%) = 25973,028967; dipanen/diafkir = × 47% = **12207,323615**
- populasi akhir = 12145,238508 + 15.000 − 1036,933348 − 135,276193 − 12207,323615 = **13765,705353**
- ekor-hari = [12145,238508 + (1620,466845) × 0,95] × 31 = **424225,142321**; produktif = × 0% = 0
- ada ekor masuk: umur = 0 + 31 × 0,95 = **29,45**; bobot = 0,042 + 0,058 × 31 × 0,95 = **1,7501** kg (seluruh flok)
- bobot hidup populasi = 24091,3609 kg; bobot hidup dipanen = 12207,323615 × 1,7501 = **21364,0371** kg
- telur = 0 × 0 = 0 butir × 0 g ÷ 1.000 = **0** kg; keluaran = 21364,0371 kg; jam orang = 424225,142321 × 0,0002 = 84,845

### B. Kandang: kapasitas, utilisasi, jam kurang (K-23, K-23a)
| Kandang | Kapasitas ekor-hari | Ekor-hari terisi | Jam orang dibutuhkan | Jam orang tersedia | Jam kurang |
|---|---|---|---|---|---|
| kandang pullet | 2 × 4.000 × (31 − 0) = 248.000 | 0 | 0 | 2 × 7 × 26 = 364 | 0 |
| kandang layer | 10 × 4.000 × (31 − 0) = 1.240.000 | 1036292,8563 | 1195,1082 | 15 × 7 × 26 = 2.730 | 0 |
| kandang broiler | 2 × 12.000 × (31 − 3) = 672.000 | 603604,4731 | 905,4067 | 4 × 7 × 26 = 728 | 177,4067 |

Utilisasi rata-rata = 1639897,3295 ÷ 2.160.000 = **0,759212** (flok kemitraan tidak masuk pembilang). Faktor serap = min(1; 0,759212 ÷ 0,75) = **1** (K-31). Ekor-hari semua flok 2064122,4718; jam orang semua flok 2185,36.

### C. Bahan (K-25..K-27) dan DOC/pullet (K-28)
| Flok | pakan pullet | pakan layer | pakan broiler | vaksin | obat dan vitamin | desinfektan dan sanitasi | sekam dan litter |
|---|---|---|---|---|---|---|---|
| flok layer berjalan | 0 | 89905,391 | 0 | 7940,769 | 40894,962 | 158,815 | 0 |
| flok layer pengganti | 7411,807 | 18529,517 | 0 | 2906,591 | 14968,944 | 48,443 | 968,864 |
| flok broiler mandiri | 0 | 0 | 52075,976 | 51018,022 | 74457,009 | 241,442 | 18108,134 |
| flok broiler kemitraan | 0 | 0 | 36600,024 | 32121,126 | 50406,152 | 127,268 | 12726,754 |

Angka di atas = pemakaian rencana = (ekor-hari × pemakaian per ekor-hari + ekor masuk bruto × dosis) × (1 + selisih pakai).

| Bahan | Pemakaian | Stok target | Unit dibeli | Nilai beli | Harga rata-rata | Dipakai Rp | Stok akhir | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|
| pakan pullet | 7411,807 | 7411,807 × 7 ÷ 31 = 1673,634 | max(0; 7411,807 + 1673,634 − 1852,952) = 7232,489 | × 7.400 = 53.520.419 | (13.708.246 + 53.520.419) ÷ (1852,952 + 7232,489) = 7399,6041 | 54.844.438 | 1673,634 | 12.384.228 |
| pakan layer | 108434,909 | 108434,909 × 7 ÷ 31 = 24485,302 | max(0; 108434,909 + 24485,302 − 27108,727) = 105811,484 | × 7.250 = 767.133.256 | (193.075.236 + 767.133.256) ÷ (27108,727 + 105811,484) = 7223,9465 | 783.327.980 | 24485,302 | 176.880.512 |
| pakan broiler | 88676 | 88676 × 7 ÷ 31 = 20023,613 | max(0; 88676 + 20023,613 − 22169) = 86530,613 | × 8.350 = 722.530.618 | (181.760.282 + 722.530.618) ÷ (22169 + 86530,613) = 8319,1731 | 737.710.998 | 20023,613 | 166.579.903 |
| vaksin | 93986,508 | 93986,508 × 30 ÷ 31 = 90954,686 | max(0; 93986,508 + 90954,686 − 100699,831) = 84241,364 | × 350 = 29.484.477 | (35.221.463 + 29.484.477) ÷ (100699,831 + 84241,364) = 349,8731 | 32.883.347 | 90954,686 | 31.822.594 |
| obat dan vitamin | 180727,066 | 180727,066 × 30 ÷ 31 = 174897,161 | max(0; 180727,066 + 174897,161 − 193636,143) = 161988,085 | × 150 = 24.298.213 | (28.985.174 + 24.298.213) ÷ (193636,143 + 161988,085) = 149,8306 | 27.078.442 | 174897,161 | 26.204.944 |
| desinfektan dan sanitasi | 575,968 | 575,968 × 30 ÷ 31 = 557,388 | max(0; 575,968 + 557,388 − 617,108) = 516,248 | × 25.000 = 12.906.193 | (15.416.593 + 12.906.193) ÷ (617,108 + 516,248) = 24990,1898 | 14.393.547 | 557,388 | 13.929.239 |
| sekam dan litter | 31803,752 | 31803,752 × 10 ÷ 31 = 10259,275 | max(0; 31803,752 + 10259,275 − 11358,483) = 30704,544 | × 1.000 = 30.704.544 | (11.339.450 + 30.704.544) ÷ (11358,483 + 30704,544) = 999,5475 | 31.789.362 | 10259,275 | 10.254.633 |

Pembelian bahan 1.640.577.721; pembelian DOC/pullet = 24.000 × 7.000 + 15.000 × 7.000 = 273.000.000. Pembelian bahan dan ternak = **1.913.577.721**.

### D. SDM (K-51..K-58)
Upah harian = jam kurang 177,4067 × 15.000 × 1,05 = 2.794.156. Upah borongan = (0 × 15 + 603604,4731 × 25) × 1,05 = 15.844.617. Upah harian dan borongan = **18.638.773**.

| Kelompok | Dasar upah | Gaji (lembur) | Harian+borongan | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 3.885.000 | 85.470.000 | 18.638.773 | 6.475.000 | 6.475.000 | 8.189.580 | 125.248.353 | 16.791.738 | 2.641.800 | 0 | 19.425.000 |
| TIDAK_LANGSUNG | 4.725.000 | 14.883.750 | 0 | 1.181.250 | 1.181.250 | 1.494.045 | 18.740.295 | 2.400.605 | 481.950 | 0 | 3.543.750 |
| STAF_PABRIK | 8.400.000 | 25.200.000 | 0 | 2.100.000 | 2.100.000 | 2.656.080 | 32.056.080 | 4.064.516 | 856.800 | 0 | 6.300.000 |
| JUAL | 5.250.000 | 15.750.000 | 0 | 1.312.500 | 1.312.500 | 1.660.050 | 20.035.050 | 2.540.323 | 535.500 | 0 | 3.937.500 |
| UMUM | 10.500.000 | 52.500.000 | 0 | 4.375.000 | 4.375.000 | 5.483.500 | 66.733.500 | 8.467.742 | 1.768.871 | 0 | 13.125.000 |

Dasar upah = (gaji pokok + tunjangan) × 1,05; gaji = orang × dasar × (1 + lembur); THR = bonus = orang × dasar ÷ 12; BPJS = orang × min(dasar; batas) × tarif, lima program; utang gaji = (gaji + harian/borongan) × 5 ÷ 31; utang BPJS = BPJS × 10 ÷ 31. THR dibayar bulan ini: 155.831.250.

### E. Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Belanja modal | Penyusutan | Harga perolehan akhir | Akumulasi akhir | AdP akhir | Hasil jual | Laba pelepasan |
|---|---|---|---|---|---|---|---|
| kandang dan instalasi farm | 0 | 17.500.000,00 | 4.200.000.000 | 1.102.500.000,00 | 0 | 0 | 0 |
| mesin grading telur baru | 0 | 4.000.000,00 | 400.000.000 | 8.000.000,00 | 0 | 0 | 0 |
| kendaraan angkut lama | 0 | 0,00 | 0 | 0,00 | 0 | 150.000.000 | 10.000.000 |
| peralatan kantor | 0 | 1.000.000,00 | 36.000.000 | 21.000.000,00 | 0 | 0 | 0 |

Sewa lahan kandang sewaan: nilai kini anuitas di muka = 257.469.853,56; bulan ini tambah 0,00, bunga 2.454.698,54, bayar 12.000.000, liabilitas akhir 235.924.552,10; penyusutan hak guna 10.727.910,57, aset hak guna akhir 236.014.032,43.
Biaya dibayar di muka: 15.000.000 + 0 − amortisasi 1.500.000 = 13.500.000. Penyusutan PABRIK 32.227.910,57; JUAL 0,00; UMUM 1.000.000,00; jumlah **33.227.910,57**.

### F. Pool dan alokasi overhead (K-29..K-33)
| Pool | Bagian dasar | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 18.740.295 | 3.748.059 | 14.992.236 | 14.992.236 | 0 |
| staf farm | 32.056.080 | 0 | 32.056.080 | 32.056.080 | 0 |
| penyusutan kandang | 32.227.911 | 0 | 32.227.911 | 32.227.911 | 0 |
| listrik dan air kandang | 10.150.741 | 5.075.371 | 5.075.371 | 5.075.371 | 41.904.746 |
| pemeliharaan kandang | 7.105.519 | 0 | 7.105.519 | 7.105.519 | 0 |
| sanitasi dan biosekuriti | 5.075.371 | 2.030.148 | 3.045.222 | 3.045.222 | 16.761.898 |
| rumah tangga farm | 4.060.296 | 0 | 4.060.296 | 4.060.296 | 0 |
| laboratorium kesehatan | 3.552.759 | 0 | 3.552.759 | 3.552.759 | 0 |
| asuransi ternak | 4.567.834 | 0 | 4.567.834 | 4.567.834 | 0 |

Pool tunai dasar = dasar × 1,01507412. Listrik bertarif = 20 × 2064122,4718 × 1,01507412 = 41.904.746; sanitasi bertarif = 8 × 2064122,4718 × 1,01507412 = 16.761.898. Beban kapasitas menganggur = jumlah tetap 106.683.228 × (1 − 1) = **0**. Overhead farm tunai (pool 4–9 + bertarif) = 93.179.165.

| Flok | Jam orang | Ekor-hari | Luas | Keluaran kg | Overhead teralokasi | Overhead mengikuti kegiatan | Overhead | Upah langsung |
|---|---|---|---|---|---|---|---|---|
| flok layer berjalan | 952,892 | 794076,942 | 4.800 | 47051,715 | 57.704.204 | 22.569.315 | 80.273.519 | 54.612.602 |
| flok layer pengganti | 242,216 | 242215,915 | 900 | 2422,159 | 13.085.189 | 6.884.279 | 19.969.468 | 13.881.990 |
| flok broiler mandiri | 905,407 | 603604,473 | 2.000 | 30445,921 | 39.800.134 | 17.155.692 | 56.955.826 | 51.891.084 |
| flok broiler kemitraan | 84,845 | 424225,142 | 0 | 21364,037 | 6.947.279 | 12.057.359 | 19.004.637 | 4.862.677 |

Tiap pool: (variabel + tetap terserap) × basis flok ÷ jumlah basis. Upah langsung = biaya SDM LANGSUNG 125.248.353 × jam orang flok ÷ 2185,36.

### G. Biaya flok dan aset biologis (K-34, K-35, K-35a, K-35b)
**flok layer berjalan**
- biaya flok = pakan dan OVK 662.346.142 + upah 54.612.602 + overhead 80.273.519 = 797.232.262; dikapitalisasi × 0% = **0**; langsung jadi biaya telur 797.232.262
- biaya tersedia = 389.421.571 + DOC/pullet 0 + 0 = 389.421.571; per ekor = ÷ (27897,391872 + 0) = **13.959,0673**
- beban kematian dan culling = (167,384351 + 278,973919) × per ekor = **6.230.745**; biaya ayam dipanen = 4117,65504 × per ekor = **57.478.624**
- sisa hari produksi = max(31; 640 − 540 + 31) = 131; porsi amortisasi = 97% × 31 ÷ 131 = 0,22954198; amortisasi = **74.764.625**
- saldo biaya akumulasi akhir = 389.421.571 − 6.230.745 − 57.478.624 − 74.764.625 = **250.947.577**
- biaya telur = 797.232.262 + 74.764.625 = 871.996.888; biaya ayam dipanen pindah ke persediaan = 57.478.624 + 0 + 0 = 57.478.624
**flok layer pengganti**
- biaya flok = pakan dan OVK 194.139.454 + upah 13.881.990 + overhead 19.969.468 = 227.990.911; dikapitalisasi × 60% = **136.794.547**; langsung jadi biaya telur 91.196.364
- biaya tersedia = 609.080.844 + DOC/pullet 0 + 136.794.547 = 745.875.391; per ekor = ÷ (7852,68 + 0) = **94.983,5459**
- beban kematian dan culling = (31,41072 + 47,11608) × per ekor = **7.458.754**; biaya ayam dipanen = 0 × per ekor = **0**
- sisa hari produksi = max(31; 640 − 174 + 31) = 497; porsi amortisasi = 40% × 31 ÷ 497 = 0,0249497; amortisasi = **18.423.272**
- saldo biaya akumulasi akhir = 745.875.391 − 7.458.754 − 0 − 18.423.272 = **719.993.365**
- biaya telur = 91.196.364 + 18.423.272 = 109.619.637; biaya ayam dipanen pindah ke persediaan = 0 + 0 + 0 = 0
**flok broiler mandiri**
- biaya flok = pakan dan OVK 486.368.445 + upah 51.891.084 + overhead 56.955.826 = 595.215.356; dikapitalisasi × 100% = **595.215.356**; langsung jadi biaya telur 0
- biaya tersedia = 481.829.967 + DOC/pullet 168.000.000 + 595.215.356 = 1.245.045.323; per ekor = ÷ (14034,506209 + 24.000) = **32.734,6257**
- beban kematian dan culling = (1257,435186 + 189,572531) × per ekor = **47.367.256**; biaya ayam dipanen = 16830,249306 × per ekor = **550.931.911**
- sisa hari produksi = max(31; 0 − 29,45 + 31) = 31; porsi amortisasi = 0% × 31 ÷ 31 = 0; amortisasi = **0**
- saldo biaya akumulasi akhir = 1.245.045.323 − 47.367.256 − 550.931.911 − 0 = **646.746.156**
- nilai wajar − biaya menjual = 35740,8638 × 21.000 × (1 − 2%) = 735.546.977; saldo penyesuaian = 50% × (735.546.977 − 646.746.156) = **44.400.410**
- dilepas saat panen = 50% × (30445,921 × 21.000 × (1 − 2%) − 550.931.911) = 37.822.572; keuntungan (kerugian) nilai wajar = 44.400.410 − 7.767.765 + 37.822.572 = **74.455.217**
- biaya telur = 0 + 0 = 0; biaya ayam dipanen pindah ke persediaan = 550.931.911 + 37.822.572 + 0 = 588.754.482
**flok broiler kemitraan**
- biaya flok = pakan dan OVK 339.174.073 + upah 4.862.677 + overhead 19.004.637 = 363.041.388; dikapitalisasi × 100% = **363.041.388**; langsung jadi biaya telur 0
- biaya tersedia = 362.015.101 + DOC/pullet 105.000.000 + 363.041.388 = 830.056.489; per ekor = ÷ (12145,238508 + 15.000) = **30.578,3458**
- beban kematian dan culling = (1036,933348 + 135,276193) × per ekor = **35.844.229**; biaya ayam dipanen = 12207,323615 × per ekor = **373.279.762**
- sisa hari produksi = max(31; 0 − 29,45 + 31) = 31; porsi amortisasi = 0% × 31 ÷ 31 = 0; amortisasi = **0**
- saldo biaya akumulasi akhir = 830.056.489 − 35.844.229 − 373.279.762 − 0 = **420.932.498**
- biaya kemitraan = 21364,0371 × 1.800 = **38.455.267**
- biaya telur = 0 + 0 = 0; biaya ayam dipanen pindah ke persediaan = 373.279.762 + 0 + 38.455.267 = 411.735.029
Utang plasma = 38.455.267 × 14 ÷ 31 = **17.366.895** (awal 19.728.118; dibayar tunai 40.816.490).

### H. Produk jadi dan persediaan hasil (K-36a, K-36b)
| Flok → produk | Kg | Biaya masuk |
|---|---|---|
| flok layer berjalan → telur grade besar | 14844,116 | 331.358.817 |
| flok layer berjalan → telur grade sedang | 15625,385 | 348.798.755 |
| flok layer berjalan → telur grade kecil | 5468,885 | 122.079.564 |
| flok layer berjalan → telur retak dan reject | 3125,077 | 69.759.751 |
| flok layer berjalan → ayam afkir layer | 7988,251 | 57.478.624 |
| flok layer pengganti → telur grade besar | 121,108 | 5.480.982 |
| flok layer pengganti → telur grade sedang | 726,648 | 32.885.891 |
| flok layer pengganti → telur grade kecil | 1332,188 | 60.290.800 |
| flok layer pengganti → telur retak dan reject | 242,216 | 10.961.964 |
| flok broiler mandiri → ayam hidup broiler | 30445,921 | 588.754.482 |
| flok broiler kemitraan → ayam hidup broiler | 21364,037 | 411.735.029 |

Kg = telur kg × bauran grade + bobot hidup dipanen × bauran panen (susut pengolahan nol); biaya = biaya telur × bauran grade + biaya ayam dipanen pindah × bauran panen.

| Produk | Produk jadi kg | Stok target | Susut kg | Volume jual | Stok akhir | Biaya per kg | Beban pokok terjual | Beban susut | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| telur grade besar | 14965,224 | 14965,224 × 4 ÷ 31 = 1930,997 | 2153,132 × 1% = 21,531 | 2153,132 + 14965,224 − 1930,997 − 21,531 = 15165,828 | 1930,997 | (47.080.320 + 336.839.799) ÷ (2153,132 + 14965,224) = 22427,3941 | 340.130.005 | 482.891 | 43.307.223 |
| telur grade sedang | 16352,033 | 16352,033 × 4 ÷ 31 = 2109,94 | 2277,058 × 1% = 22,771 | 2277,058 + 16352,033 − 2109,94 − 22,771 = 16496,381 | 2109,94 | (50.111.688 + 381.684.646) ÷ (2277,058 + 16352,033) = 23178,6047 | 382.363.084 | 527.790 | 48.905.460 |
| telur grade kecil | 6801,072 | 6801,072 × 4 ÷ 31 = 877,558 | 816,044 × 1% = 8,16 | 816,044 + 6801,072 − 877,558 − 8,16 = 6731,399 | 877,558 | (18.566.876 + 182.370.364) ÷ (816,044 + 6801,072) = 26379,6983 | 177.572.262 | 215.270 | 23.149.708 |
| telur retak dan reject | 3367,293 | 3367,293 × 2 ÷ 31 = 217,245 | 228,563 × 2% = 4,571 | 228,563 + 3367,293 − 217,245 − 4,571 = 3374,04 | 217,245 | (5.065.077 + 80.721.715) ÷ (228,563 + 3367,293) = 23857,1264 | 80.494.900 | 109.057 | 5.182.835 |
| ayam hidup broiler | 51809,958 | 51809,958 × 0 ÷ 31 = 0 | 0 × 0% = 0 | 0 + 51809,958 − 0 − 0 = 51809,958 | 0 | (0 + 1.000.489.511) ÷ (0 + 51809,958) = 19310,757 | 1.000.489.511 | 0 | 0 |
| ayam afkir layer | 7988,251 | 7988,251 × 0 ÷ 31 = 0 | 0 × 0% = 0 | 0 + 7988,251 − 0 − 0 = 7988,251 | 0 | (0 + 57.478.624) ÷ (0 + 7988,251) = 7195,3955 | 57.478.624 | 0 | 0 |

### I. Penjualan (K-10..K-16)
| Produk | Kanal | Volume kg | Harga | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|---|---|
| telur grade besar | agen dan pedagang telur | 9099,497 | 28.500 | 259.335.661 | 0 | 0 | 0 | 259.335.661 |
| telur grade besar | ritel modern | 6066,331 | 31.000 | 188.056.269 | 9.402.813 | 1.880.563 | 1.786.535 | 174.986.358 |
| telur grade sedang | agen dan pedagang telur | 11547,466 | 27.500 | 317.555.326 | 0 | 0 | 0 | 317.555.326 |
| telur grade sedang | ritel modern | 4948,914 | 30.000 | 148.467.425 | 7.423.371 | 1.484.674 | 1.410.441 | 138.148.939 |
| telur grade kecil | agen dan pedagang telur | 4038,839 | 25.500 | 102.990.397 | 0 | 0 | 0 | 102.990.397 |
| telur grade kecil | industri dan horeka | 2692,559 | 25.000 | 67.313.985 | 0 | 0 | 0 | 67.313.985 |
| telur retak dan reject | industri dan horeka | 3374,04 | 16.500 | 55.671.661 | 0 | 0 | 0 | 55.671.661 |
| ayam hidup broiler | industri dan horeka | 7771,494 | 24.500 | 190.401.596 | 3.808.032 | 0 | 0 | 186.593.564 |
| ayam hidup broiler | pengepul dan rumah potong ayam | 44038,464 | 23.000 | 1.012.884.680 | 0 | 0 | 0 | 1.012.884.680 |
| ayam afkir layer | pengepul dan rumah potong ayam | 7988,251 | 22.500 | 179.735.643 | 0 | 0 | 0 | 179.735.643 |

Penjualan ekor culling (K-14): flok layer berjalan: 278,9739 × 1,94 × 90% × 20.000 = 9.741.769; flok layer pengganti: 47,1161 × 1,9 × 90% × 20.000 = 1.611.370; flok broiler mandiri: 189,5725 × 1,809 × 50% × 12.000 = 2.057.620; flok broiler kemitraan: 135,2762 × 1,7501 × 50% × 12.000 = 1.420.481. Jumlah 14.831.241.
Pendapatan neto per kanal: agen dan pedagang telur 679.881.384; ritel modern 313.135.297; industri dan horeka 309.579.210; pengepul dan rumah potong ayam 1.192.620.322.

### J. Laba rugi (K-37, K-40..K-45, K-100, K-83..K-87)
- **Pendapatan bersih** = 2.495.216.214 + culling 14.831.241 = **2.510.047.455**
- **Beban pokok** = produk terjual 2.038.528.386 + kapasitas menganggur 0 + kematian dan culling 96.900.984 + susut persediaan 1.335.009 = **2.136.764.379**; laba kotor **373.283.076**
- pengiriman = 24685,802 × 150 + 11015,245 × 450 + 13838,093 × 250 = 12.119.254; komisi = 679.881.384 × 1% + 1.192.620.322 × 0,5% = 12.761.915; promosi = 3.000.000 × 1,01507412 = 3.045.222; listing 2.000.000; khusus engine 2.500.000
- piutang = neto × (1 + 0 × 11%) × hari piutang ÷ 31: agen dan pedagang telur 153.521.603; ritel modern 303.034.159; industri dan horeka 209.714.949; pengepul dan rumah potong ayam 115.414.870; cadangan 6.472.173 − 6.643.996 = beban kerugian piutang -171.823
- **Beban penjualan** = 12.119.254 + 12.761.915 + 3.045.222 + 2.000.000 + SDM JUAL 20.035.050 + penyusutan JUAL 0 + -171.823 + 2.500.000 = **52.289.619**
- **Beban umum** = beban umum tunai 21.824.094 + SDM UMUM 66.733.500 + penyusutan UMUM 1.000.000 + imbalan kerja 4.000.000 + amortisasi dibayar di muka 1.500.000 + biaya bersama 3.000.000 = **98.057.594**
- **Lain-lain** = laba pelepasan 10.000.000 + lain-lain 0 − provisi 2.000.000 + nilai wajar 74.455.217 = **82.455.217**
- **Laba usaha** = 2.510.047.455 − 2.136.764.379 − 52.289.619 − 98.057.594 + 82.455.217 = **305.391.080**; EBITDA = + 33.227.910,57 = **338.618.991**
- **Beban keuangan** = bunga kredit investasi 1.160.000.000 × 12% ÷ 12 = 11.600.000 + bunga rekening koran 0 × 15% ÷ 12 = 0 + bunga sewa 2.454.698,54 − pendapatan bunga 300.000 = **13.754.699**
- **Laba sebelum pajak** = **291.636.382**; penghasilan kena pajak kumulatif = 473.266.477; PPh tahun berjalan = 22% × 473.266.477 = 104.118.625; beban pajak kini = 104.118.625 − 39.518.621 = **64.600.004**
- beban pajak tangguhan = 12.000.000 − 9.000.000 = 3.000.000; **laba bersih** = 291.636.382 − 64.600.004 − (3.000.000) = **224.036.378**; OCI = -6.000.000; laba komprehensif **218.036.378**

### K. PPN, modal kerja, arus kas, neraca (K-80..K-103)
- PPN keluaran = (neto kanal × porsi kena PPN 0 + culling 14.831.241) × 11% = **1.631.436**
- dasar pembelian non-bahan = beban umum tunai 21.824.094 + overhead farm tunai 93.179.165 + pengiriman 12.119.254 + promosi 3.045.222 + listing 2.000.000 + khusus 2.500.000 = **134.667.735**
- PPN masukan = (1.913.577.721 + 134.667.735 + belanja modal 0) × 11% × 0% = **0**; setoran = saldo kurang bayar bulan lalu = 1.571.876; saldo PPN = 1.571.876 + 1.631.436 − 0 − 1.571.876 = **1.631.436**
- utang PPh = 29.518.621 + 64.600.004 − PPh 25 5.000.000 = **89.118.625**
- utang usaha = 1.913.577.721 × (1 + 11% × 0) × 20 ÷ 31 = 1.234.566.272; utang lain-lain = 134.667.735 × 20 ÷ 31 = 86.882.409; akrual = (21.824.094 + 93.179.165) × 5 ÷ 31 = 18.548.913
- liabilitas imbalan kerja = 102.000.000 + 4.000.000 − 0 + 6.000.000 = 112.000.000; provisi = 9.000.000 + 2.000.000 − 3.000.000 = 8.000.000
- **Aset modal kerja** = piutang 781.685.580 − cadangan 6.472.173 + persediaan bahan 438.056.052 + persediaan hasil 120.545.226 + aset biologis (2.038.619.596 + 44.400.410) + uang muka pemasok 8.000.000 + dibayar di muka 13.500.000 = **3.438.334.691**
- **Liabilitas modal kerja** = 1.234.566.272 + 86.882.409 + uang muka pelanggan 4.000.000 + akrual 18.548.913 + THR 0 + gaji 34.264.923 + BPJS 6.284.921 + bonus 46.331.250 + imbalan 112.000.000 + PPh (bertanda) 89.118.625 + PPN (bertanda) 1.631.436 + provisi 8.000.000 + plasma 17.366.895 = **1.658.995.644**
- **Arus kas operasi** = laba bersih 224.036.378 + penyusutan 33.227.910,57 + pajak tangguhan 3.000.000 − laba pelepasan 10.000.000 − kenaikan aset modal kerja (3.438.334.691 − 3.266.775.932) + kenaikan liabilitas modal kerja (1.658.995.644 − 1.737.599.968) − pengukuran kembali 6.000.000 = **-5.898.796**
- **Investasi** = 150.000.000 − 0 = **150.000.000**; **pendanaan sebelum rekening koran** = pencairan 0 − angsuran 20.000.000 − pokok sewa 9.545.301,46 + setoran 0 − dividen 100.000.000 = **-129.545.301**
- kas sebelum rekening koran = 1.155.563.421 + -5.898.796 + 150.000.000 + -129.545.301 = 1.170.119.324; kas minimum 350.000.000; saldo rekening koran awal 0 → tarik (lunasi) = **0**; pendanaan **-129.545.301**; arus kas bersih **14.555.903**; **kas akhir 1.170.119.324**
- uji kas metode langsung: 1.155.563.421 + masuk 2.672.267.584 − keluar 2.657.711.681 = 1.170.119.324 (selisih 0)
- **Jumlah aset** = kas 1.170.119.324 + 3.438.334.691 + aset tetap neto (4.636.000.000 − 1.131.500.000) + AdP 0 + hak guna 236.014.032,43 + pajak tangguhan (bertanda) 9.000.000 = **8.357.968.048**
- **Jumlah liabilitas** = 1.658.995.644 + kredit investasi 1.140.000.000 + rekening koran 0 + liabilitas sewa 235.924.552,10 = **3.034.920.196**
- **Ekuitas** = modal 4.000.000.000 + saldo laba (1.205.011.474 + 224.036.378 − 100.000.000 = 1.329.047.852) + akumulasi OCI -6.000.000 = **5.323.047.852**; aset − liabilitas − ekuitas = 0

## 4. Pemeriksaan identitas (semua harus nol, pecahan penuh)
292 butir diperiksa; yang tidak nol: 0. Jenis butir: neraca pembuka seimbang dan tb_awal nol; per bulan aset = liabilitas + ekuitas; kas tidak langsung = kas metode langsung; kas awal + arus kas bersih = kas akhir; mutasi ekor dan mutasi Rp aset biologis per flok; biaya per ekor × ekor keluar dan sisa = biaya tersedia; bauran grade dan bauran panen berjumlah 1; mutasi unit dan Rp tiap bahan; bahan dipakai = jumlah biaya bahan flok; mutasi kg dan Rp tiap produk; volume jual = jumlah kanal; pool dasar = alokasi + menganggur; bagian bertarif habis teralokasi; SDM langsung = upah flok; biaya masuk persediaan = biaya telur + biaya panen pindah; mutasi utang plasma; aset biologis + persediaan hasil menutup; biaya farm menurut sifat = biaya flok + menganggur; semua pembagi bagian P(b) tidak nol. Selain itu `tulis.py` menguji neraca saldo menurut fungsi (akun neraca + laba rugi kumulatif − saldo laba awal + dividen = 0) tiap bulan.

## 5. Akun TB `BIAYA_DISERAP` (revisi 11, bagian O)
Isi per bulan = jumlah atas semua flok dari upah langsung (K-33) + overhead (K-32, termasuk bagian mengikuti kegiatan); seluruhnya, tanpa porsi dikapitalisasi. Kredit, ditulis negatif, kumulatif.

| Bulan | Upah langsung | Overhead | Isi bulan itu | Uji: SDM LANGSUNG + pool − menganggur | Saldo `AKUN:BIAYA_DISERAP` |
|---|---|---|---|---|---|
| 2027-01 | 128.164.365,93 | 162.224.216,14 | 290.388.582,07 | 290.388.582,07 | **-290.388.582** |
| 2027-02 | 120.075.375,50 | 147.210.774,50 | 267.286.150,01 | 267.286.150,01 | **-557.674.732** |
| 2027-03 | 125.248.353,10 | 176.203.450,09 | 301.451.803,19 | 301.451.803,19 | **-859.126.535** |

Kontrol TB tiap bulan (diuji di `tulis.py`, pecahan penuh): jumlah akun neraca (saldo laba dari pos `L1.13.SALDO_LABA`) = 0; jumlah akun laba rugi = minus laba bersih kumulatif + saldo `IDLE`.
