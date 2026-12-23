# KUNCI OPS-41: skenario rekaan sewa kendaraan penumpang (REKAAN)

Semua angka di berkas ini REKAAN. Dihitung tangan (skrip aritmetika penyusun, pecahan penuh) dari `KEBIJAKAN.md` OPS-41, tanpa melihat rumus registry atau hasil mesin. Angka di sini sudah mengikuti **revisi 10** kebijakan: unit kelolaan yang dilepas tidak disusutkan lagi sejak bulan lepas (K-28a, K-28b), dan uang jalan serta tol dibayar tunai lewat kasbon sehingga tidak masuk akrual, utang lain-lain, dan dasar PPN masukan (K-24, K-66, K-81, K-92). Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Tanda koma adalah desimal, titik pemisah ribuan. Unit armada, hari sewa, dan km boleh pecahan (K-01).

## 1. Cerita bisnis

Sebuah perusahaan sewa kendaraan penumpang rekaan mengoperasikan tiga kelas unit: **mobil penumpang** (120 unit), **minibus dan van** (60 unit), dan **bus pariwisata** (24 unit). Unit dijual ke empat jenis sewa: **kontrak korporat** (tarif bulanan, penyewa menanggung sebagian besar BBM), **sewa harian** lepas kunci (tarif harian, BBM ditanggung penyewa), **sewa dengan sopir** (tarif harian, BBM, tol, dan sopir ditanggung perusahaan), dan **shuttle karyawan** (tarif bulanan, sebagian dilayani armada pihak ketiga).

Januari: perusahaan membeli 12 mobil penumpang baru (beroperasi mulai Februari) dan melakukan perawatan besar; PPN masukan atas pembelian itu membuat saldo PPN lebih bayar, dan kas ditopang pencairan kredit investasi serta rekening koran yang mentok di plafon. Februari: bulan pendek dengan utilisasi di bawah kapasitas normal sehingga timbul beban kapasitas menganggur; dua mobil kelolaan dijual rugi, sebuah bus rusak berat, bonus dibayar, pemegang saham menyetor modal, sewa lahan pool dimulai, peralatan bengkel baru siap pakai, dan bulan itu rugi sehingga beban pajak kini negatif. Maret: operasi kembali normal, THR dan dividen dibayar, kendaraan pemasaran lama dilepas, dan saldo pajak tangguhan berubah menjadi liabilitas (negatif).

## 2. Angka masukan dalam bahasa biasa

### Kalender (K-05) dan indeks (K-07)
| Bulan | Hari kalender | Libur dan hari tidak bekerja | Hari kerja | Inflasi bulan itu | Indeks inflasi | Kenaikan upah | Indeks upah |
|---|---|---|---|---|---|---|---|
| Januari | 31 | 5 | 26 | 0,4% | 1,004 | 5% | 1,05 |
| Februari | 28 | 4 | 24 | 0,6% | 1,010024 | 0% | 1,05 |
| Maret | 31 | 5 | 26 | 0,5% | 1,01507412 | 0% | 1,05 |

Semua input skenario (L1.17) kosong. Tidak ada valuta asing. Blok K-17 kosong.

### Armada (K-10, K-11)
| Kelas unit | Unit 31 Des 2026 | Dibeli | Umur saat dilepas (bulan) | Km saat dilepas | Km odometer per bulan | Umur menurut km | Umur sampai dilepas | Hari servis | Hari libur tetap disewakan | Sopir per unit | Layanan per unit-hari siap | Kursi | Porsi cadangan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobil penumpang | 120 | Januari 12 | 60 | 150.000 | 3.000 | 50 | 50 (km) | 1 | 4 | 0,3 | 1 | 5 | 5% |
| minibus dan van | 60 | Februari 2 | 72 | 300.000 | 3.000 | 100 | 72 (umur) | 2 | 2 | 0,8 | 1 | 14 | 10% |
| bus pariwisata | 24 | - | 120 | 600.000 | 4.000 | 150 | 120 (umur) | 2 | 3 | 2 | 1 | 40 | 0% |

### Jenis sewa (K-12, K-20, lapis umum)
| Jenis sewa | Durasi kontrak (bulan) | Hari menganggur antarsewa | Porsi km ditanggung | Hari piutang | Cadangan kerugian | Porsi kena PPN | Komisi | Ongkos kirim per hari sewa | Listing per bulan | Beban penjualan khusus Jan / Feb / Mar | Uang muka pelanggan Jan / Feb / Mar |
|---|---|---|---|---|---|---|---|---|---|---|---|
| kontrak korporat | 12 | 6 | 30% | 30 | 1% | 100% | 0% | 0 | 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| sewa harian | 0,25 | 2 | 0% | 2 | 0% | 100% | 3% | 10.000 | 5.000.000 | 6.000.000 / 6.000.000 / 7.500.000 | 18.000.000 / 22.000.000 / 16.000.000 |
| sewa dengan sopir | 0,5 | 3 | 100% | 7 | 0,5% | 100% | 2% | 0 | 0 | 4.000.000 / 0 / 4.000.000 | 0 / 0 / 0 |
| shuttle karyawan | 24 | 0 | 100% | 30 | 0% | 90% | 0% | 0 | 0 | 0 / 0 / 0 | 0 / 0 / 0 |

### Sel kelas unit × jenis sewa (K-12..K-15, K-20, K-24, K-25, K-52)
| Kelas | Jenis sewa | Porsi unit | Pihak ketiga | Tarif bulanan | Tarif harian | Tambahan per hari | Jam lewat × tarif | Potongan | Klaim | Km per hari | Tol dan uang jalan | Biaya rute | Penumpang | Biaya penanganan | Tarif pihak ketiga | Jam awak harian | Premi awak |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobil penumpang | kontrak korporat | 50% | 0% | 9.800.000 | kosong | 0 | 0 × 0 | 5% | 1% | 80 | 0 | 0 | 2 | 0 | 0 | 0 | 0 |
| mobil penumpang | sewa harian | 25% | 0% | kosong | 480.000 | 0 | 0,5 × 40.000 | 0% | 0% | 100 | 0 | 0 | 3 | 0 | 0 | 0 | 0 |
| mobil penumpang | sewa dengan sopir | 15% | 0% | kosong | 690.000 | 40.000 | 0 × 0 | 0% | 0% | 150 | 60.000 | 0 | 3 | 0 | 0 | 0 | 50.000 |
| minibus dan van | kontrak korporat | 30% | 0% | 14.800.000 | kosong | 0 | 0 × 0 | 4% | 0% | 90 | 0 | 0 | 8 | 0 | 0 | 0 | 0 |
| minibus dan van | sewa harian | 10% | 0% | kosong | 740.000 | 0 | 0 × 0 | 0% | 0% | 110 | 0 | 0 | 9 | 0 | 0 | 0 | 0 |
| minibus dan van | sewa dengan sopir | 20% | 0% | kosong | 1.000.000 | 50.000 | 0 × 0 | 0% | 0% | 160 | 75.000 | 0 | 10 | 0 | 0 | 0 | 60.000 |
| minibus dan van | shuttle karyawan | 40% | 20% | 17.000.000 | kosong | 0 | 0 × 0 | 0% | 0,5% | 120 | 50.000 | 10.000 | 16 | 1.500 | 550.000 | 0 | 40.000 |
| bus pariwisata | sewa dengan sopir | 60% | 10% | kosong | 3.500.000 | 150.000 | 1 × 150.000 | 0% | 0% | 220 | 250.000 | 50.000 | 30 | 2.000 | 2.800.000 | 2 | 100.000 |
| bus pariwisata | shuttle karyawan | 30% | 0% | 51.000.000 | kosong | 0 | 0 × 0 | 0% | 0% | 100 | 100.000 | 0 | 32 | 1.500 | 0 | 1 | 0 |

Sel yang tidak tercantum (mobil penumpang × shuttle karyawan, bus pariwisata × kontrak korporat, bus pariwisata × sewa harian) kosong seluruhnya: porsi unit nol, tarif nol. Porsi unit berjumlah 90% (mobil penumpang), 100% (minibus dan van), 90% (bus pariwisata).

### Input operasi (K-21..K-23)
| Input | Kelompok | Standar per km: mobil / minibus / bus | Selisih pemakaian | Harga beli Jan / Feb / Mar | Hari stok | Stok awal | Biaya per satuan awal | Saldo awal Rp |
|---|---|---|---|---|---|---|---|---|
| bahan bakar | BBM | 0,08 / 0,11 / 0,28 | 3% | 10.000 / 10.000 / 10.400 | 5 | 9.000 | 9.800 | 88.200.000 |
| ban | PERAWATAN | 0,0001 / 0,0001 / 0,00015 | 0% | 1.200.000 / 1.200.000 / 1.200.000 | 30 | 40 | 1.150.000 | 46.000.000 |
| pelumas | PERAWATAN | 0,0005 / 0,0007 / 0,002 | 2% | 60.000 / 62.000 / 62.000 | 20 | 250 | 58.000 | 14.500.000 |

Porsi km kosong: mobil penumpang 5%, minibus dan van 8%, bus pariwisata 12%. Hari kasbon 3; hari klaim sampai diterima 20.

### Servis, kerusakan, asuransi (K-26, K-27, K-29)
| Kelas | Servis per km | Servis per unit per bulan | Kerusakan Jan / Feb / Mar | Porsi klaim pulih | Premi asuransi per unit per tahun |
|---|---|---|---|---|---|
| mobil penumpang | 150 | 300.000 | 30.000.000 / 0 / 18.000.000 | 60% | 6.000.000 |
| minibus dan van | 200 | 400.000 | 0 / 0 / 12.000.000 | 50% | 9.000.000 |
| bus pariwisata | 400 | 1.000.000 | 0 / 45.000.000 / 0 | 80% | 24.000.000 |

### Aset kelolaan engine (K-28, K-28a, K-28b)
| Kelas | Saldo awal perawatan besar | Sisa umur saldo awal | Pengeluaran perawatan besar | Interval manfaat | Unit kelolaan awal | Nilai buku awal | Sisa umur saldo awal unit | Harga beli per unit | Umur ekonomis | Unit kelolaan dilepas (isian) | Harga jual lepas |
|---|---|---|---|---|---|---|---|---|---|---|---|
| mobil penumpang | 0 | kosong | Januari 36.000.000 | 12 | 10 | 2.400.000.000 | 48 | 280.000.000 | 60 | Februari 2 | 200.000.000 |
| minibus dan van | 36.000.000 | 2,5 | - | kosong | 0 | 0 | kosong | 450.000.000 | 72 | - | kosong |
| bus pariwisata | 240.000.000 | 16 | Februari 120.000.000 | 24 | 0 | 0 | kosong | kosong | kosong | Maret 1 | 900.000.000 |

### Pool biaya armada (K-29..K-31)
| No | Pool | Dasar per bulan (harga Des 2026) | Tarif per unit-hari siap Jan / Feb / Mar | Porsi variabel | Basis alokasi |
|---|---|---|---|---|---|
| 1 | sdm tidak langsung | dihitung | - | 20% | orang-hari siap |
| 2 | staf armada | dihitung | - | kosong | orang-hari siap |
| 3 | penyusutan armada | dihitung | - | kosong | unit-hari siap |
| 4 | asuransi armada | dihitung | - | kosong | unit-hari siap |
| 5 | izin dan uji berkala | 30.000.000 | - | kosong | unit-hari siap |
| 6 | pemeliharaan pool | 40.000.000 | 5.000 / 5.000 / 5.000 | 40% | unit-hari siap |
| 7 | telematika | 12.000.000 | - | kosong | unit-hari siap |
| 8 | utilitas pool | 15.000.000 | 2.000 / 2.000 / 0 | 50% | unit-hari siap |
| 9 | rumah tangga pool | 8.000.000 | - | kosong | orang-hari siap |

Tarif utilitas pool dikosongkan di Maret. Utilisasi kapasitas normal 84%. Porsi biaya bersama engine 100%. Tarif jam pekerja harian Rp 20.000 (harga Des 2026).

### SDM (K-50..K-58)
| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Faktor THR | Faktor bonus | Utang THR awal | Utang bonus awal | Utang gaji awal | Utang BPJS awal |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 120 | 4.000.000 | 500.000 | 10% | 1 | 0,5 | 405.000.000 | 225.000.000 | 118.000.000 | 18.000.000 |
| TIDAK_LANGSUNG | 6 | 4.500.000 | 500.000 | 5% | 1 | 0,5 | 22.500.000 | 12.500.000 | 5.000.000 | 1.000.000 |
| STAF_PABRIK | 9 | 7.000.000 | 1.000.000 | 0% | 1 | 1 | 54.000.000 | 60.000.000 | 13.000.000 | 2.600.000 |
| JUAL | 9 | 5.000.000 | 500.000 | 0% | 1 | 1 | 37.125.000 | 41.250.000 | 7.000.000 | 1.400.000 |
| UMUM | 12 | 8.000.000 | 2.000.000 | 0% | 1 | 1 | 90.000.000 | 100.000.000 | 16.000.000 | 3.000.000 |

THR dibayar bulan 3, bonus bulan 2. BPJS: Kesehatan 4% (batas 12.000.000), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10.000.000). Hari gaji belum dibayar 5, hari BPJS belum disetor 10. Imbalan kerja Rp 12.000.000 per bulan; pesangon dibayar Februari Rp 30.000.000; kerugian pengukuran kembali Maret Rp 15.000.000. Saldo awal utang THR = orang × (gaji pokok + tunjangan) × faktor × 9/12; utang bonus = orang × (gaji pokok + tunjangan) × faktor × 10/12.

### Beban, aset register, sewa, pendanaan, pajak
| Beban umum (dasar, harga Des 2026) | Departemen | Rp per bulan |
|---|---|---|
| L1.10.SEWA_KANTOR_DASAR | keuangan | 20.000.000 |
| L1.10.UTIL_KANTOR_DASAR | SDM dan umum | 6.000.000 |
| L1.10.KOMUNIKASI_DASAR | SDM dan umum | 4.000.000 |
| L1.10.ATK_DASAR | SDM dan umum | 2.500.000 |
| L1.10.PROFESIONAL_DASAR | keuangan | 15.000.000 |
| L1.10.TI_DASAR | keuangan | 9.000.000 |
| L1.10.TI_DASAR | SDM dan umum | 3.000.000 |
| L1.10.BANK_DASAR | keuangan | 1.500.000 |

Biaya bersama grup Rp 20.000.000 × porsi entitas 25%. Promosi dasar Rp 30.000.000. Hari akrual 5; hari utang input 14; hari utang lain 20. Uang muka pemasok akhir bulan 25.000.000 / 25.000.000 / 15.000.000.

| Aset register | Tujuan | Umur (bulan) | Nilai sisa | Tanggal perolehan | Harga awal | Akumulasi awal | Catatan |
|---|---|---|---|---|---|---|---|
| armada lama mobil penumpang | PABRIK | 96 | 7.920.000.000 | 2024-01 | 26.400.000.000 | 6.930.000.000 | - |
| armada lama minibus dan van | PABRIK | 120 | 6.840.000.000 | 2023-07 | 22.800.000.000 | 5.586.000.000 | - |
| armada lama bus pariwisata | PABRIK | 144 | 6.720.000.000 | 2022-01 | 33.600.000.000 | 11.200.000.000 | - |
| peralatan bengkel baru | PABRIK | 60 | 24.000.000 | - | 0 | 0 | capex Januari 84.000.000; capex Februari 180.000.000; siap Februari |
| kendaraan pemasaran | JUAL | 96 | 48.000.000 | 2023-01 | 240.000.000 | 96.000.000 | dilepas Maret seharga 150.000.000 |
| peralatan kantor | UMUM | 36 | 0 | 2025-07 | 36.000.000 | 18.000.000 | - |

Sewa `lahan pool` (tujuan PABRIK): mulai Februari, 36 bulan, Rp 25.000.000 per bulan di muka, diskonto 12% per tahun. Biaya dibayar di muka: saldo awal Rp 6.000.000 dengan sisa masa 2 bulan; pembayaran Januari Rp 24.000.000 masa manfaat 12 bulan. Provisi: beban 3.000.000 / 40.000.000 / 3.000.000; pemakaian Maret Rp 5.000.000.

Kredit investasi: saldo awal Rp 9.000.000.000, bunga 10%, pencairan Januari Rp 1.500.000.000, angsuran 100.000.000 / 100.000.000 / 125.000.000. Rekening koran: saldo awal Rp 500.000.000, bunga 12%, plafon Rp 1.200.000.000; kas minimum Rp 1.000.000.000. Setoran modal Februari Rp 1.500.000.000; dividen Maret Rp 600.000.000.

PPN 11%, porsi PPN masukan dapat dikreditkan 90%. PPh badan 22%; koreksi fiskal Rp 5.000.000 per bulan; rugi fiskal awal Rp 60.000.000; PPh 25 Rp 30.000.000 per bulan; pelunasan PPh 29 Maret Rp 25.000.000. Saldo pajak tangguhan neto akhir bulan 6.000.000 / 2.000.000 / -3.000.000 (pembuka 10.000.000). Pendapatan bunga Rp 1.500.000 per bulan; lain-lain Februari Rp 2.000.000.

### Saldo pembuka 31 Des 2026
| Pos | Rp |
|---|---|
| Kas | 1.500.000.000 |
| Piutang usaha kontrak korporat | 790.000.000 |
| Piutang usaha sewa harian | 28.000.000 |
| Piutang usaha sewa dengan sopir | 470.000.000 |
| Piutang usaha shuttle karyawan | 760.000.000 |
| Cadangan kerugian kontrak korporat | -7.900.000 |
| Cadangan kerugian sewa dengan sopir | -2.350.000 |
| Persediaan bahan bakar | 88.200.000 |
| Persediaan ban | 46.000.000 |
| Persediaan pelumas | 14.500.000 |
| Kasbon sopir | 16.000.000 |
| Piutang klaim | 12.000.000 |
| Uang muka pemasok | 20.000.000 |
| Biaya dibayar di muka | 6.000.000 |
| Aset tetap register (harga − akumulasi) | 59.246.000.000 |
| Perawatan besar dikapitalisasi | 276.000.000 |
| Nilai buku unit baru kelolaan engine | 2.400.000.000 |
| Pajak tangguhan neto | 10.000.000 |
| **Jumlah aset** | 65.672.450.000 |
| Utang usaha | 300.000.000 |
| Utang lain-lain | 700.000.000 |
| Uang muka pelanggan | 15.000.000 |
| Akrual | 150.000.000 |
| Utang THR | 608.625.000 |
| Utang gaji | 159.000.000 |
| Utang BPJS | 26.000.000 |
| Utang bonus | 438.750.000 |
| Liabilitas imbalan kerja | 400.000.000 |
| Utang PPh badan | 25.000.000 |
| Saldo PPN (kurang bayar) | 120.000.000 |
| Provisi | 20.000.000 |
| Kredit investasi | 9.000.000.000 |
| Rekening koran | 500.000.000 |
| **Jumlah liabilitas** | 12.462.375.000 |
| Modal disetor | 40.000.000.000 |
| Saldo laba (penyeimbang) | 13.210.075.000 |

Aset modal kerja pembuka 2.240.450.000; liabilitas modal kerja pembuka 2.962.375.000. Neraca pembuka seimbang: 65.672.450.000 = 12.462.375.000 + 40.000.000.000 + 13.210.075.000.

## 3. Hitungan tangan Januari 2027 (2027-01, 31 hari, hari kerja 26, indeks inflasi 1,004, indeks upah 1,05)

### 3.1 Armada, hari siap, awak (K-10, K-11)
| Kelas | Unit tersedia (akhir bulan lalu) | Dibeli | Unit keluar = tersedia ÷ umur | Unit akhir | Hari siap = hari kerja + libur disewakan − servis | Unit-hari siap | Kebutuhan awak | Orang-hari siap |
|---|---|---|---|---|---|---|---|---|
| mobil penumpang | 120 | 12 | 120 ÷ 50 = 2,4 | 120 + 12 − 2,4 = 129,6 | 26 + 4 − 1 = 29 | 120 × 29 = 3.480 | 120 × 0,3 = 36 | 1.044 |
| minibus dan van | 60 | 0 | 60 ÷ 72 = 0,833333 | 60 + 0 − 0,833333 = 59,166667 | 26 + 2 − 2 = 26 | 60 × 26 = 1.560 | 60 × 0,8 = 48 | 1.248 |
| bus pariwisata | 24 | 0 | 24 ÷ 120 = 0,2 | 24 + 0 − 0,2 = 23,8 | 26 + 3 − 2 = 27 | 24 × 27 = 648 | 24 × 2 = 48 | 1.296 |

Jumlah unit-hari siap 5.688; jumlah orang-hari siap 3.588; jumlah kebutuhan awak 132.

### 3.2 Volume hari sewa dan pendapatan (K-12..K-16)
Porsi hari tersewa per jenis sewa = 1 − hari menganggur ÷ (durasi × hari kalender): kontrak korporat 1 − 6 ÷ (12 × 31) = 0,983871; sewa harian 1 − 2 ÷ (0,25 × 31) = 0,741935; sewa dengan sopir 1 − 3 ÷ (0,5 × 31) = 0,806452; shuttle karyawan 1 − 0 ÷ (24 × 31) = 1.

| Kelas | Jenis sewa | Unit tersewa = tersedia × (1 − cadangan) × porsi | Hari sewa = unit × hari kalender × porsi hari | Pihak ketiga | Armada sendiri | Tarif per hari |
|---|---|---|---|---|---|---|
| mobil penumpang | kontrak korporat | 120 × 0,95 × 0,5 = 57 | 57 × 31 × 0,983871 = 1.738,5 | 0 | 1.738,5 | 9.800.000 ÷ 31 = 316.129,032258 |
| mobil penumpang | sewa harian | 120 × 0,95 × 0,25 = 28,5 | 28,5 × 31 × 0,741935 = 655,5 | 0 | 655,5 | 480.000 |
| mobil penumpang | sewa dengan sopir | 120 × 0,95 × 0,15 = 17,1 | 17,1 × 31 × 0,806452 = 427,5 | 0 | 427,5 | 690.000 |
| minibus dan van | kontrak korporat | 60 × 0,9 × 0,3 = 16,2 | 16,2 × 31 × 0,983871 = 494,1 | 0 | 494,1 | 14.800.000 ÷ 31 = 477.419,354839 |
| minibus dan van | sewa harian | 60 × 0,9 × 0,1 = 5,4 | 5,4 × 31 × 0,741935 = 124,2 | 0 | 124,2 | 740.000 |
| minibus dan van | sewa dengan sopir | 60 × 0,9 × 0,2 = 10,8 | 10,8 × 31 × 0,806452 = 270 | 0 | 270 | 1.000.000 |
| minibus dan van | shuttle karyawan | 60 × 0,9 × 0,4 = 21,6 | 21,6 × 31 × 1 = 669,6 | 133,92 | 535,68 | 17.000.000 ÷ 31 = 548.387,096774 |
| bus pariwisata | sewa dengan sopir | 24 × 1 × 0,6 = 14,4 | 14,4 × 31 × 0,806452 = 360 | 36 | 324 | 3.500.000 |
| bus pariwisata | shuttle karyawan | 24 × 1 × 0,3 = 7,2 | 7,2 × 31 × 1 = 223,2 | 0 | 223,2 | 51.000.000 ÷ 31 = 1.645.161,290323 |

| Kelas | Jenis sewa | Tarif dasar = hari sewa × tarif | Tambahan | Waktu lewat | Potongan | Klaim | Pendapatan neto |
|---|---|---|---|---|---|---|---|
| mobil penumpang | kontrak korporat | 549.590.322,58 | 0 | 0 | 5% × tarif dasar = 27.479.516,13 | 1% × tarif dasar = 5.495.903,23 | 516.614.903,23 |
| mobil penumpang | sewa harian | 314.640.000,00 | 0 | 655,5 × 0,5 × 40.000 = 13.110.000,00 | 0 | 0 | 327.750.000,00 |
| mobil penumpang | sewa dengan sopir | 294.975.000,00 | 427,5 × 40.000 = 17.100.000,00 | 0 | 0 | 0 | 312.075.000,00 |
| minibus dan van | kontrak korporat | 235.892.903,23 | 0 | 0 | 4% × tarif dasar = 9.435.716,13 | 0 | 226.457.187,10 |
| minibus dan van | sewa harian | 91.908.000,00 | 0 | 0 | 0 | 0 | 91.908.000,00 |
| minibus dan van | sewa dengan sopir | 270.000.000,00 | 270 × 50.000 = 13.500.000,00 | 0 | 0 | 0 | 283.500.000,00 |
| minibus dan van | shuttle karyawan | 367.200.000,00 | 0 | 0 | 0 | 0,5% × tarif dasar = 1.836.000,00 | 365.364.000,00 |
| bus pariwisata | sewa dengan sopir | 1.260.000.000,00 | 360 × 150.000 = 54.000.000,00 | 360 × 1 × 150.000 = 54.000.000,00 | 0 | 0 | 1.368.000.000,00 |
| bus pariwisata | shuttle karyawan | 367.200.000,00 | 0 | 0 | 0 | 0 | 367.200.000,00 |

Pendapatan neto per jenis sewa: kontrak korporat 743.072.090,32; sewa harian 419.658.000,00; sewa dengan sopir 1.963.575.000,00; shuttle karyawan 732.564.000,00. **Pendapatan bersih = 3.858.869.090,32**.

### 3.3 Km dan pemakaian input (K-20, K-21)
| Kelas | Km bermuatan = Σ hari sewa sendiri × km × porsi ditanggung | Km total = bermuatan ÷ (1 − kosong) | Bahan bakar (liter) | Ban | Pelumas (liter) |
|---|---|---|---|---|---|
| mobil penumpang | 1.738,5 × 80 × 0,3 + 427,5 × 150 × 1 = 105.849 | 105.849 ÷ 0,95 = 111.420 | 111.420 × 0,08 × 1,03 = 9.181,008 | 111.420 × 0,0001 = 11,142 | 111.420 × 0,0005 × 1,02 = 56,8242 |
| minibus dan van | 494,1 × 90 × 0,3 + 270 × 160 × 1 + 535,68 × 120 × 1 = 120.822,3 | 120.822,3 ÷ 0,92 = 131.328,586957 | 131.328,586957 × 0,11 × 1,03 = 14.879,528902 | 131.328,586957 × 0,0001 = 13,132859 | 131.328,586957 × 0,0007 × 1,02 = 93,768611 |
| bus pariwisata | 324 × 220 × 1 + 223,2 × 100 × 1 = 93.600 | 93.600 ÷ 0,88 = 106.363,636364 | 106.363,636364 × 0,28 × 1,03 = 30.675,272727 | 106.363,636364 × 0,00015 = 15,954545 | 106.363,636364 × 0,002 × 1,02 = 216,981818 |

### 3.4 Pembelian dan persediaan input (K-22, K-23)
| Input | Pemakaian | Target stok = pemakaian bulan berikut × hari stok ÷ hari kalender | Dibeli = pemakaian + target − stok awal | Stok akhir | Nilai pembelian = dibeli × harga | Harga rata-rata = (saldo awal + pembelian) ÷ (stok awal + dibeli) | Nilai dipakai | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| bahan bakar | 54.735,809629 | 48.876,468372 × 5 ÷ 31 = 7.883,30135 | 54.735,809629 + 7.883,30135 − 9.000 = 53.619,11098 | 7.883,30135 | 53.619,11098 × 10.000 = 536.191.109,80 | (88.200.000,00 + 536.191.109,80) ÷ (9.000 + 53.619,11098) = 9.971,254782 | 54.735,809629 × 9.971,254782 = 545.784.703,51 | 78.606.406,29 |
| ban | 40,229404 | 36,290001 × 30 ÷ 31 = 35,119356 | 40,229404 + 35,119356 − 40 = 35,34876 | 35,119356 | 35,34876 × 1.200.000 = 42.418.511,85 | (46.000.000,00 + 42.418.511,85) ÷ (40 + 35,34876) = 1.173.456,76288 | 40,229404 × 1.173.456,76288 = 47.207.466,37 | 41.211.045,48 |
| pelumas | 367,574629 | 327,807579 × 20 ÷ 31 = 211,48876 | 367,574629 + 211,48876 − 250 = 329,06339 | 211,48876 | 329,06339 × 60.000 = 19.743.803,38 | (14.500.000,00 + 19.743.803,38) ÷ (250 + 329,06339) = 59.136,536675 | 367,574629 × 59.136,536675 = 21.737.090,54 | 12.506.712,84 |

Pembelian input operasi (dasar utang usaha dan PPN masukan) = 536.191.109,80 + 42.418.511,85 + 19.743.803,38 = 598.353.425,03. Persediaan akhir = 132.324.164,61.

### 3.5 Biaya operasi per kelas (K-23..K-27)
| Kelas | Beban BBM = liter × harga rata-rata | Beban ban dan pelumas | Uang jalan dan tol (× indeks inflasi) | Biaya rute (× indeks) | Penanganan (× indeks) | Sewa pihak ketiga | Servis = (km × per km + unit × per unit) × indeks | Kerusakan | Klaim pulih |
|---|---|---|---|---|---|---|---|---|---|
| mobil penumpang | 9.181,008 × 9.971,254782 = 91.546.169,92 | 13.074.655,25 + 3.360.386,39 = 16.435.041,64 | (427,5 × 60.000) × 1,004 = 25.752.600,00 | 0 | 0 | 0 | (111.420 × 150 + 120 × 300.000) × 1,004 = 52.923.852,00 | 30.000.000 | 30.000.000 × 60% = 18.000.000 |
| minibus dan van | 14.879,528902 × 9.971,254782 = 148.367.573,72 | 15.410.841,85 + 5.545.150,91 = 20.955.992,76 | (270 × 75.000 + 535,68 × 50.000) × 1,004 = 47.222.136,00 | (535,68 × 10.000) × 1,004 = 5.378.227,20 | (535,68 × min(16; 14) × 1.500) × 1,004 = 11.294.277,12 | 133,92 × 550.000 = 73.656.000,00 | (131.328,586957 × 200 + 60 × 400.000) × 1,004 = 50.466.780,26 | 0 | 0 |
| bus pariwisata | 30.675,272727 × 9.971,254782 = 305.870.959,87 | 18.721.969,26 + 12.831.553,25 = 31.553.522,51 | (324 × 250.000 + 223,2 × 100.000) × 1,004 = 103.733.280,00 | (324 × 50.000) × 1,004 = 16.264.800,00 | (324 × min(30; 40) × 2.000 + 223,2 × min(32; 40) × 1.500) × 1,004 = 30.274.214,40 | 36 × 2.800.000 = 100.800.000,00 | (106.363,636364 × 400 + 24 × 1.000.000) × 1,004 = 66.811.636,36 | 0 | 0 |

Kasbon sopir = 176.708.016,00 × 3 ÷ 31 = 17.100.775,74. Piutang klaim = 18.000.000,00 × 20 ÷ 31 = 11.612.903,23.

### 3.6 Aset kelolaan engine (K-28, K-28a, K-28b)
| Kelas | Perawatan besar: saldo awal | Pengeluaran | Amortisasi pengeluaran baru | Amortisasi saldo pembuka = min(saldo pembuka ÷ sisa umur; sisa belum diamortisasi) | Saldo akhir |
|---|---|---|---|---|---|
| mobil penumpang | 0,00 | 36.000.000 | 36.000.000 ÷ 12 = 3.000.000,00 | 0 | 0,00 + 36.000.000 − 3.000.000,00 = 33.000.000,00 |
| minibus dan van | 36.000.000,00 | 0 | 0 | min(36.000.000 ÷ 2,5; 36.000.000,00) = 14.400.000,00 | 36.000.000,00 + 0 − 14.400.000,00 = 21.600.000,00 |
| bus pariwisata | 240.000.000,00 | 0 | 0 | min(240.000.000 ÷ 16; 240.000.000,00) = 15.000.000,00 | 240.000.000,00 + 0 − 15.000.000,00 = 225.000.000,00 |

| Kelas | Unit kelolaan awal | Dibeli × harga | Dilepas = min(isian; unit awal) | Nilai buku per unit | Nilai buku dilepas | Hasil kas | Laba (rugi) pelepasan |
|---|---|---|---|---|---|---|---|
| mobil penumpang | 10 | 12 × 280.000.000 = 3.360.000.000 | min(0; 10) = 0 | 2.400.000.000,00 ÷ 10 = 240.000.000,00 | 0,00 | 0 | 0,00 |
| minibus dan van | 0 | 0 | min(0; 0) = 0 | 0 (unit awal nol) | 0,00 | 0 | 0,00 |
| bus pariwisata | 0 | 0 | min(0; 0) = 0 | 0 (unit awal nol) | 0,00 | 0 | 0,00 |

| Kelas | Porsi unit dilepas = dilepas ÷ unit awal | Dasar saldo pembuka = dasar lalu × (1 − porsi) | Sisa saldo pembuka = sisa lalu × (1 − porsi) | Harga perolehan pembelian: awal | Ikut dilepas = porsi × awal | Harga perolehan pembelian: akhir |
|---|---|---|---|---|---|---|
| mobil penumpang | 0 ÷ 10 = 0 | 2.400.000.000,00 × (1 − 0) = 2.400.000.000,00 | 2.400.000.000,00 × (1 − 0) = 2.400.000.000,00 | 0,00 | 0,00 | 0,00 + 3.360.000.000 − 0,00 = 3.360.000.000,00 |
| minibus dan van | 0 (unit awal nol) | 0,00 × (1 − 0) = 0,00 | 0,00 × (1 − 0) = 0,00 | 0,00 | 0,00 | 0,00 + 0 − 0,00 = 0,00 |
| bus pariwisata | 0 (unit awal nol) | 0,00 × (1 − 0) = 0,00 | 0,00 × (1 − 0) = 0,00 | 0,00 | 0,00 | 0,00 + 0 − 0,00 = 0,00 |

| Kelas | Penyusutan saldo pembuka = min(dasar ÷ sisa umur; sisa pembuka; nilai buku awal − dilepas) | Penyusutan pembelian baru = min(Σ cicilan − cicilan yang ikut dilepas; batas), paling sedikit nol | Penyusutan unit baru | Nilai buku akhir = awal + beli − penyusutan − dilepas | Unit kelolaan akhir |
|---|---|---|---|---|---|
| mobil penumpang | min(50.000.000,00; 2.400.000.000,00; 2.400.000.000,00) = 50.000.000,00 | min(3.360.000.000 ÷ 60 = 56.000.000,00; 5.710.000.000,00) = 56.000.000,00 | 106.000.000,00 | 2.400.000.000,00 + 3.360.000.000 − 106.000.000,00 − 0,00 = 5.654.000.000,00 | 22 |
| minibus dan van | 0 | 0 | 0,00 | 0,00 + 0 − 0,00 − 0,00 = 0,00 | 0 |
| bus pariwisata | 0 | 0 | 0,00 | 0,00 + 0 − 0,00 − 0,00 = 0,00 | 0 |

Aset tetap kelolaan engine = perawatan besar 279.600.000,00 + unit baru 5.654.000.000,00 = 5.933.600.000,00.

### 3.7 SDM per kelompok (K-50..K-58)
Upah harian dan premi awak (K-52): jam awak harian = 324 × 2 + 223,2 × 1 = 871,2 jam; upah harian = 871,2 × 20.000 × 1,05 = 18.295.200,00; premi = (427,5 × 50.000 + 270 × 60.000 + 535,68 × 40.000 + 324 × 100.000) × 1,05 = 95.972.310,00; jumlah 114.267.510,00.

| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | Upah harian dan premi | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = (gaji + harian) × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.725.000 | 120 × 4.725.000 × 1,1 = 623.700.000 | 114.267.510,00 | 47.250.000,00 | 23.625.000,00 | 22.680.000 + 20.979.000 + 3.061.800 + 1.701.000 + 11.340.000 = 59.761.800 | 868.604.310,00 | 737.967.510,00 × 5 ÷ 31 = 119.027.017,74 | 59.761.800 × 10 ÷ 31 = 19.278.000,00 |
| TIDAK_LANGSUNG | 5.250.000 | 6 × 5.250.000 × 1,05 = 33.075.000 | 0,00 | 2.625.000,00 | 1.312.500,00 | 1.260.000 + 1.165.500 + 170.100 + 94.500 + 630.000 = 3.320.100 | 40.332.600,00 | 33.075.000,00 × 5 ÷ 31 = 5.334.677,42 | 3.320.100 × 10 ÷ 31 = 1.071.000,00 |
| STAF_PABRIK | 8.400.000 | 9 × 8.400.000 × 1 = 75.600.000 | 0,00 | 6.300.000,00 | 6.300.000,00 | 3.024.000 + 2.797.200 + 408.240 + 226.800 + 1.512.000 = 7.968.240 | 96.168.240,00 | 75.600.000,00 × 5 ÷ 31 = 12.193.548,39 | 7.968.240 × 10 ÷ 31 = 2.570.400,00 |
| JUAL | 5.775.000 | 9 × 5.775.000 × 1 = 51.975.000 | 0,00 | 4.331.250,00 | 4.331.250,00 | 2.079.000 + 1.923.075 + 280.665 + 155.925 + 1.039.500 = 5.478.165 | 66.115.665,00 | 51.975.000,00 × 5 ÷ 31 = 8.383.064,52 | 5.478.165 × 10 ÷ 31 = 1.767.150,00 |
| UMUM | 10.500.000 | 12 × 10.500.000 × 1 = 126.000.000 | 0,00 | 10.500.000,00 | 10.500.000,00 | 5.040.000 + 4.662.000 + 680.400 + 378.000 + 2.400.000 = 13.160.400 | 160.160.400,00 | 126.000.000,00 × 5 ÷ 31 = 20.322.580,65 | 13.160.400 × 10 ÷ 31 = 4.245.290,32 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 405.000.000,00 | 47.250.000,00 | 0,00 | 452.250.000,00 | 225.000.000,00 | 23.625.000,00 | 0,00 | 248.625.000,00 |
| TIDAK_LANGSUNG | 22.500.000,00 | 2.625.000,00 | 0,00 | 25.125.000,00 | 12.500.000,00 | 1.312.500,00 | 0,00 | 13.812.500,00 |
| STAF_PABRIK | 54.000.000,00 | 6.300.000,00 | 0,00 | 60.300.000,00 | 60.000.000,00 | 6.300.000,00 | 0,00 | 66.300.000,00 |
| JUAL | 37.125.000,00 | 4.331.250,00 | 0,00 | 41.456.250,00 | 41.250.000,00 | 4.331.250,00 | 0,00 | 45.581.250,00 |
| UMUM | 90.000.000,00 | 10.500.000,00 | 0,00 | 100.500.000,00 | 100.000.000,00 | 10.500.000,00 | 0,00 | 110.500.000,00 |

### 3.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan = (harga − nilai sisa) ÷ umur | Dilepas (harga / akumulasi) | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| armada lama mobil penumpang | 26.400.000.000 | 6.930.000.000,00 | 0 | 0 | (26.400.000.000 − 7.920.000.000) ÷ 96 = 192.500.000,00 | - | 0 | 26.400.000.000 | 7.122.500.000,00 | 0 |
| armada lama minibus dan van | 22.800.000.000 | 5.586.000.000,00 | 0 | 0 | (22.800.000.000 − 6.840.000.000) ÷ 120 = 133.000.000,00 | - | 0 | 22.800.000.000 | 5.719.000.000,00 | 0 |
| armada lama bus pariwisata | 33.600.000.000 | 11.200.000.000,00 | 0 | 0 | (33.600.000.000 − 6.720.000.000) ÷ 144 = 186.666.666,67 | - | 0 | 33.600.000.000 | 11.386.666.666,67 | 0 |
| peralatan bengkel baru | 0 | 0,00 | 84.000.000 | 0 | 0 | - | 0 | 0 | 0,00 | 84.000.000 |
| kendaraan pemasaran | 240.000.000 | 96.000.000,00 | 0 | 0 | (240.000.000 − 48.000.000) ÷ 96 = 2.000.000,00 | - | 0 | 240.000.000 | 98.000.000,00 | 0 |
| peralatan kantor | 36.000.000 | 18.000.000,00 | 0 | 0 | (36.000.000 − 0) ÷ 36 = 1.000.000,00 | - | 0 | 36.000.000 | 19.000.000,00 | 0 |

Sewa belum mulai: aset hak guna dan liabilitas sewa nol.

Biaya dibayar di muka: amortisasi saldo pembuka = min(6.000.000 ÷ 2; sisa 6.000.000) = 3.000.000; amortisasi pembayaran baru = 2.000.000; saldo akhir = 6.000.000 + 24.000.000 − 5.000.000 = 25.000.000.

Penyusutan per tujuan: PABRIK 512.166.666,67 (ke pool 3), JUAL 2.000.000,00, UMUM 1.000.000,00.

### 3.9 Pool, utilisasi, faktor serap, alokasi, upah awak, beban pokok (K-29..K-37)
Asuransi armada = (120 × 6.000.000 + 60 × 9.000.000 + 24 × 24.000.000) ÷ 12 × 1,004 = 153.612.000,00.

Bagian mengikuti kegiatan (K-29a): pemeliharaan pool 5.000 × 5.688 × 1,004 = 28.553.760,00; utilitas pool 2.000 × 5.688 × 1,004 = 11.421.504,00; jumlah 39.975.264,00.

Utilisasi armada (K-31) = unit-hari terpakai (2.821,5 + 1.423,98 + 547,2 = 4.792,68) ÷ unit-hari siap 5.688 = 0,842594937. Faktor serap = min(1; 0,842594937 ÷ 0,84) = 1.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | mobil penumpang | minibus dan van | bus pariwisata |
|---|---|---|---|---|---|---|---|---|
| sdm tidak langsung | 40.332.600,00 | 8.066.520,00 | 32.266.080,00 | 32.266.080,00 | 0,00 | 11.735.572,58 | 14.028.730,43 | 14.568.296,99 |
| staf armada | 96.168.240,00 | 0,00 | 96.168.240,00 | 96.168.240,00 | 0,00 | 27.982.063,14 | 33.449.822,61 | 34.736.354,25 |
| penyusutan armada | 512.166.666,67 | 0,00 | 512.166.666,67 | 512.166.666,67 | 0,00 | 313.350.914,21 | 140.467.651,20 | 58.348.101,27 |
| asuransi armada | 153.612.000,00 | 0,00 | 153.612.000,00 | 153.612.000,00 | 0,00 | 93.982.025,32 | 42.129.873,42 | 17.500.101,27 |
| izin dan uji berkala | 30.120.000,00 | 0,00 | 30.120.000,00 | 30.120.000,00 | 0,00 | 18.427.848,10 | 8.260.759,49 | 3.431.392,41 |
| pemeliharaan pool | 40.160.000,00 | 16.064.000,00 | 24.096.000,00 | 24.096.000,00 | 0,00 | 24.570.464,14 | 11.014.345,99 | 4.575.189,87 |
| telematika | 12.048.000,00 | 0,00 | 12.048.000,00 | 12.048.000,00 | 0,00 | 7.371.139,24 | 3.304.303,80 | 1.372.556,96 |
| utilitas pool | 15.060.000,00 | 7.530.000,00 | 7.530.000,00 | 7.530.000,00 | 0,00 | 9.213.924,05 | 4.130.379,75 | 1.715.696,20 |
| rumah tangga pool | 8.032.000,00 | 0,00 | 8.032.000,00 | 8.032.000,00 | 0,00 | 2.337.070,23 | 2.793.739,13 | 2.901.190,64 |
| **Jumlah** | 907.699.506,67 | 31.660.520,00 | 876.038.986,67 | 876.038.986,67 | 0,00 | 508.971.021,00 | 259.579.605,82 | 139.148.879,85 |

Alokasi memakai porsi orang-hari siap (29,09699% / 34,782609% / 36,120401%) untuk pool 1, 2, 9 dan porsi unit-hari siap (61,181435% / 27,42616% / 11,392405%) untuk pool 3–8. **Beban kapasitas menganggur = 0,00**.

| Kelas | Upah awak = SDM LANGSUNG × porsi kebutuhan awak | Overhead alokasi | Overhead mengikuti kegiatan | Overhead per kelas | BBM | Ban dan pelumas | Servis | Kerusakan | Uang jalan + rute + penanganan | Pihak ketiga | Amortisasi perawatan besar | Penyusutan unit baru | Beban pokok per kelas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobil penumpang | 868.604.310,00 × 36 ÷ 132 = 236.892.084,55 | 508.971.021,00 | 39.975.264,00 × 3.480 ÷ 5.688 = 24.457.440,00 | 533.428.461,00 | 91.546.169,92 | 16.435.041,64 | 52.923.852,00 | 30.000.000 | 25.752.600,00 | 0,00 | 3.000.000,00 | 106.000.000,00 | 1.095.978.209,11 |
| minibus dan van | 868.604.310,00 × 48 ÷ 132 = 315.856.112,73 | 259.579.605,82 | 39.975.264,00 × 1.560 ÷ 5.688 = 10.963.680,00 | 270.543.285,82 | 148.367.573,72 | 20.955.992,76 | 50.466.780,26 | 0 | 63.894.640,32 | 73.656.000,00 | 14.400.000,00 | 0,00 | 958.140.385,60 |
| bus pariwisata | 868.604.310,00 × 48 ÷ 132 = 315.856.112,73 | 139.148.879,85 | 39.975.264,00 × 648 ÷ 5.688 = 4.554.144,00 | 143.703.023,85 | 305.870.959,87 | 31.553.522,51 | 66.811.636,36 | 0 | 150.272.294,40 | 100.800.000,00 | 15.000.000,00 | 0,00 | 1.129.867.549,72 |

**Beban pokok penjualan = 1.095.978.209,11 + 958.140.385,60 + 1.129.867.549,72 + menganggur 0,00 = 3.183.986.144,43**.

### 3.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)
- Pengiriman (K-40) = 779,7 × 10.000 = 7.797.000,00; komisi (K-41) = 419.658.000,00 × 3% + 1.963.575.000,00 × 2% = 51.861.240,00; promosi = 30.000.000 × 1,004 = 30.120.000,00; listing 5.000.000; beban penjualan khusus engine 10.000.000.
- Cadangan kerugian piutang akhir 10.442.835,32 − awal 10.250.000,00 = beban 192.835,32.
- **Beban penjualan** = 7.797.000,00 + 51.861.240,00 + 30.120.000,00 + 5.000.000 + SDM JUAL 66.115.665,00 + penyusutan JUAL 2.000.000,00 + kerugian piutang 192.835,32 + khusus engine 10.000.000 = **173.086.740,32**.
- Beban umum tunai = jumlah dasar 61.000.000 × 1,004 = 61.244.000,00. **Beban umum** = 61.244.000,00 + SDM UMUM 160.160.400,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 12.000.000 + amortisasi dibayar di muka 5.000.000 + biaya bersama 5.000.000 = **244.404.400,00**.
- **Lain-lain** = laba pelepasan register 0,00 + lain-lain 0 − provisi 3.000.000 + klaim pulih 18.000.000,00 + laba (rugi) pelepasan unit kelolaan 0,00 = **15.000.000,00**.
- **Laba usaha** = 3.858.869.090,32 − 3.183.986.144,43 − 173.086.740,32 − 244.404.400,00 + 15.000.000,00 = **272.391.805,57**.
- Penyusutan total (K-101) = register 515.166.666,67 + hak guna 0,00 + perawatan besar 32.400.000,00 + unit baru 106.000.000,00 = 653.566.666,67; EBITDA = 925.958.472,24.
- Beban keuangan = bunga kredit investasi 9.000.000.000 × 10% ÷ 12 = 75.000.000,00 + bunga rekening koran 500.000.000,00 × 12% ÷ 12 = 5.000.000,00 + bunga sewa 0,00 − pendapatan bunga 1.500.000 = **78.500.000,00**.
- **Laba sebelum pajak** = 272.391.805,57 − 78.500.000,00 = **193.891.805,57**.
- PPh (K-83): penghasilan kena pajak kumulatif = laba sebelum pajak kumulatif 193.891.805,57 + koreksi kumulatif 5.000.000 − rugi fiskal awal 60.000.000 = 138.891.805,57; PPh tahun berjalan = max(0; itu) × 22% = 30.556.197,23; beban pajak kini bulan ini = 30.556.197,23 − 0,00 = **30.556.197,23**.
- Pajak tangguhan (K-85): beban = saldo bulan lalu 10.000.000 − saldo bulan ini 6.000.000 = 4.000.000.
- **Laba bersih** = 193.891.805,57 − 30.556.197,23 − 4.000.000 = **159.335.608,35**. Penghasilan komprehensif lain 0; laba komprehensif 159.335.608,35.

### 3.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran = (743.072.090,32 × 100% + 419.658.000,00 × 100% + 1.963.575.000,00 × 100% + 732.564.000,00 × 90%) × 11% = 416.417.395,94.
- Overhead tunai engine (K-66) = pool 4–9 termasuk bagian bertarif 299.007.264,00 + servis 170.202.268,62 + rute 21.643.027,20 + penanganan 41.568.491,52 + pihak ketiga 174.456.000,00 + kerusakan 30.000.000 = 736.877.051,34. Uang jalan dan tol 176.708.016,00 tidak termasuk (tunai lewat kasbon, K-24).
- Dasar pembelian non-bahan = beban umum tunai 61.244.000,00 + overhead tunai engine 736.877.051,34 + pengiriman 7.797.000,00 + promosi 30.120.000,00 + listing 5.000.000 + khusus engine 10.000.000 = 851.038.051,34.
- PPN masukan = (input 598.353.425,03 + non-bahan 851.038.051,34 + capex register 84.000.000 + perawatan besar 36.000.000 + pembelian unit 3.360.000.000) × 11% × 90% = 488.009.756,16.
- Setoran = saldo kurang bayar bulan lalu = 120.000.000,00. **Saldo PPN** = 120.000.000,00 + 416.417.395,94 − 488.009.756,16 − 120.000.000,00 = **-71.592.360,23** (**lebih bayar**, tetap di liabilitas modal kerja sebagai angka negatif, K-82 dan K-96).
- **Utang PPh** = 25.000.000,00 + 30.556.197,23 − PPh 25 30.000.000 − PPh 29 0 = **25.556.197,23**.

### 3.12 Modal kerja (K-90..K-96)
- Piutang: kontrak korporat 743.072.090,32 × (1 + 100% × 11%) × 30 ÷ 31 = 798.203.245,41; sewa harian 419.658.000,00 × (1 + 100% × 11%) × 2 ÷ 31 = 30.052.927,74; sewa dengan sopir 1.963.575.000,00 × (1 + 100% × 11%) × 7 ÷ 31 = 492.160.572,58; shuttle karyawan 732.564.000,00 × (1 + 90% × 11%) × 30 ÷ 31 = 779.117.260,65; jumlah 2.099.534.006,38; cadangan 10.442.835,32.
- Utang usaha = 598.353.425,03 × (1 + 11% × 90%) × 14 ÷ 31 = 296.976.316,05. Utang lain-lain = 851.038.051,34 × 1,099 × 20 ÷ 31 = 603.413.431,24. Akrual = (61.244.000,00 + 736.877.051,34) × 5 ÷ 31 = 128.729.201,83.
- Liabilitas imbalan kerja = 400.000.000 + 12.000.000 − 0 + 0 = 412.000.000. Provisi = 20.000.000 + 3.000.000 − 0 = 23.000.000.
- **Aset modal kerja** = piutang 2.099.534.006,38 − cadangan 10.442.835,32 + persediaan 132.324.164,61 + kasbon 17.100.775,74 + piutang klaim 11.612.903,23 + uang muka pemasok 25.000.000 + dibayar di muka 25.000.000 = **2.300.129.014,64**.
- **Liabilitas modal kerja** = utang usaha 296.976.316,05 + utang lain 603.413.431,24 + uang muka pelanggan 18.000.000 + akrual 128.729.201,83 + THR 679.631.250,00 + gaji 165.260.888,71 + BPJS 28.931.840,32 + bonus 484.818.750,00 + imbalan kerja 412.000.000 + utang PPh 25.556.197,23 + saldo PPN -71.592.360,23 + provisi 23.000.000 = **2.794.725.515,15**.

### 3.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 159.335.608,35 + penyusutan 653.566.666,67 + beban pajak tangguhan 4.000.000 − laba pelepasan register 0,00 − laba (rugi) pelepasan unit 0,00 − kenaikan aset modal kerja (2.300.129.014,64 − 2.240.450.000,00) + kenaikan liabilitas modal kerja (2.794.725.515,15 − 2.962.375.000,00) − pengukuran kembali nonkas 0 = **589.573.775,53**.
- **Investasi** = hasil pelepasan register 0 + hasil pelepasan unit 0 − capex 84.000.000 − perawatan besar 36.000.000 − pembelian unit 3.360.000.000 = **-3.480.000.000**.
- **Pendanaan sebelum rekening koran** = pencairan 1.500.000.000 − angsuran 100.000.000 − pokok sewa 0,00 + setoran modal 0 − dividen 0 = **1.400.000.000,00**.
- Kas sebelum rekening koran = 1.500.000.000,00 + 589.573.775,53 + -3.480.000.000 + 1.400.000.000,00 = 9.573.775,53; di bawah kas minimum 1.000.000.000: kekurangan 990.426.224,47, sisa plafon 1.200.000.000 − 500.000.000,00 = 700.000.000,00; ditarik 700.000.000,00 (**mentok plafon**, kas akhir di bawah kas minimum). Saldo rekening koran akhir 1.200.000.000,00.
- **Pendanaan** = 2.100.000.000,00; arus kas bersih = -790.426.224,47; **kas akhir = 709.573.775,53**. Uji kas metode langsung: penerimaan 6.446.639.576,65 − pengeluaran 7.237.065.801,12 memberi kas akhir 709.573.775,53 (selisih 0,00).

### 3.14 Neraca (K-102)
- **Jumlah aset** = kas 709.573.775,53 + aset modal kerja 2.300.129.014,64 + aset tetap register (83.076.000.000 − 24.345.166.666,67) + AdP 84.000.000 + hak guna 0,00 + aset kelolaan engine 5.933.600.000,00 + pajak tangguhan 6.000.000 = **67.764.136.123,50**.
- **Jumlah liabilitas** = liabilitas modal kerja 2.794.725.515,15 + kredit investasi 10.400.000.000 + rekening koran 1.200.000.000,00 + liabilitas sewa 0,00 = **14.394.725.515,15**.
- **Ekuitas** = modal 40.000.000.000 + saldo laba (13.210.075.000,00 + 159.335.608,35 − 0 = 13.369.410.608,35) + akumulasi OCI 0 = **53.369.410.608,35**. Aset − liabilitas − ekuitas = 0,00.

## 4. Hitungan tangan Februari 2027 (2027-02, 28 hari, hari kerja 24, indeks inflasi 1,010024, indeks upah 1,05)

### 4.1 Armada, hari siap, awak (K-10, K-11)
| Kelas | Unit tersedia (akhir bulan lalu) | Dibeli | Unit keluar = tersedia ÷ umur | Unit akhir | Hari siap = hari kerja + libur disewakan − servis | Unit-hari siap | Kebutuhan awak | Orang-hari siap |
|---|---|---|---|---|---|---|---|---|
| mobil penumpang | 129,6 | 0 | 129,6 ÷ 50 = 2,592 | 129,6 + 0 − 2,592 = 127,008 | 24 + 4 − 1 = 27 | 129,6 × 27 = 3.499,2 | 129,6 × 0,3 = 38,88 | 1.049,76 |
| minibus dan van | 59,166667 | 2 | 59,166667 ÷ 72 = 0,821759 | 59,166667 + 2 − 0,821759 = 60,344907 | 24 + 2 − 2 = 24 | 59,166667 × 24 = 1.420 | 59,166667 × 0,8 = 47,333333 | 1.136 |
| bus pariwisata | 23,8 | 0 | 23,8 ÷ 120 = 0,198333 | 23,8 + 0 − 0,198333 = 23,601667 | 24 + 3 − 2 = 25 | 23,8 × 25 = 595 | 23,8 × 2 = 47,6 | 1.190 |

Jumlah unit-hari siap 5.514,2; jumlah orang-hari siap 3.375,76; jumlah kebutuhan awak 133,813333.

### 4.2 Volume hari sewa dan pendapatan (K-12..K-16)
Porsi hari tersewa per jenis sewa = 1 − hari menganggur ÷ (durasi × hari kalender): kontrak korporat 1 − 6 ÷ (12 × 28) = 0,982143; sewa harian 1 − 2 ÷ (0,25 × 28) = 0,714286; sewa dengan sopir 1 − 3 ÷ (0,5 × 28) = 0,785714; shuttle karyawan 1 − 0 ÷ (24 × 28) = 1.

| Kelas | Jenis sewa | Unit tersewa = tersedia × (1 − cadangan) × porsi | Hari sewa = unit × hari kalender × porsi hari | Pihak ketiga | Armada sendiri | Tarif per hari |
|---|---|---|---|---|---|---|
| mobil penumpang | kontrak korporat | 129,6 × 0,95 × 0,5 = 61,56 | 61,56 × 28 × 0,982143 = 1.692,9 | 0 | 1.692,9 | 9.800.000 ÷ 28 = 350.000 |
| mobil penumpang | sewa harian | 129,6 × 0,95 × 0,25 = 30,78 | 30,78 × 28 × 0,714286 = 615,6 | 0 | 615,6 | 480.000 |
| mobil penumpang | sewa dengan sopir | 129,6 × 0,95 × 0,15 = 18,468 | 18,468 × 28 × 0,785714 = 406,296 | 0 | 406,296 | 690.000 |
| minibus dan van | kontrak korporat | 59,166667 × 0,9 × 0,3 = 15,975 | 15,975 × 28 × 0,982143 = 439,3125 | 0 | 439,3125 | 14.800.000 ÷ 28 = 528.571,428571 |
| minibus dan van | sewa harian | 59,166667 × 0,9 × 0,1 = 5,325 | 5,325 × 28 × 0,714286 = 106,5 | 0 | 106,5 | 740.000 |
| minibus dan van | sewa dengan sopir | 59,166667 × 0,9 × 0,2 = 10,65 | 10,65 × 28 × 0,785714 = 234,3 | 0 | 234,3 | 1.000.000 |
| minibus dan van | shuttle karyawan | 59,166667 × 0,9 × 0,4 = 21,3 | 21,3 × 28 × 1 = 596,4 | 119,28 | 477,12 | 17.000.000 ÷ 28 = 607.142,857143 |
| bus pariwisata | sewa dengan sopir | 23,8 × 1 × 0,6 = 14,28 | 14,28 × 28 × 0,785714 = 314,16 | 31,416 | 282,744 | 3.500.000 |
| bus pariwisata | shuttle karyawan | 23,8 × 1 × 0,3 = 7,14 | 7,14 × 28 × 1 = 199,92 | 0 | 199,92 | 51.000.000 ÷ 28 = 1.821.428,571429 |

| Kelas | Jenis sewa | Tarif dasar = hari sewa × tarif | Tambahan | Waktu lewat | Potongan | Klaim | Pendapatan neto |
|---|---|---|---|---|---|---|---|
| mobil penumpang | kontrak korporat | 592.515.000,00 | 0 | 0 | 5% × tarif dasar = 29.625.750,00 | 1% × tarif dasar = 5.925.150,00 | 556.964.100,00 |
| mobil penumpang | sewa harian | 295.488.000,00 | 0 | 615,6 × 0,5 × 40.000 = 12.312.000,00 | 0 | 0 | 307.800.000,00 |
| mobil penumpang | sewa dengan sopir | 280.344.240,00 | 406,296 × 40.000 = 16.251.840,00 | 0 | 0 | 0 | 296.596.080,00 |
| minibus dan van | kontrak korporat | 232.208.035,71 | 0 | 0 | 4% × tarif dasar = 9.288.321,43 | 0 | 222.919.714,29 |
| minibus dan van | sewa harian | 78.810.000,00 | 0 | 0 | 0 | 0 | 78.810.000,00 |
| minibus dan van | sewa dengan sopir | 234.300.000,00 | 234,3 × 50.000 = 11.715.000,00 | 0 | 0 | 0 | 246.015.000,00 |
| minibus dan van | shuttle karyawan | 362.100.000,00 | 0 | 0 | 0 | 0,5% × tarif dasar = 1.810.500,00 | 360.289.500,00 |
| bus pariwisata | sewa dengan sopir | 1.099.560.000,00 | 314,16 × 150.000 = 47.124.000,00 | 314,16 × 1 × 150.000 = 47.124.000,00 | 0 | 0 | 1.193.808.000,00 |
| bus pariwisata | shuttle karyawan | 364.140.000,00 | 0 | 0 | 0 | 0 | 364.140.000,00 |

Pendapatan neto per jenis sewa: kontrak korporat 779.883.814,29; sewa harian 386.610.000,00; sewa dengan sopir 1.736.419.080,00; shuttle karyawan 724.429.500,00. **Pendapatan bersih = 3.627.342.394,29**.

### 4.3 Km dan pemakaian input (K-20, K-21)
| Kelas | Km bermuatan = Σ hari sewa sendiri × km × porsi ditanggung | Km total = bermuatan ÷ (1 − kosong) | Bahan bakar (liter) | Ban | Pelumas (liter) |
|---|---|---|---|---|---|
| mobil penumpang | 1.692,9 × 80 × 0,3 + 406,296 × 150 × 1 = 101.574 | 101.574 ÷ 0,95 = 106.920 | 106.920 × 0,08 × 1,03 = 8.810,208 | 106.920 × 0,0001 = 10,692 | 106.920 × 0,0005 × 1,02 = 54,5292 |
| minibus dan van | 439,3125 × 90 × 0,3 + 234,3 × 160 × 1 + 477,12 × 120 × 1 = 106.603,8375 | 106.603,8375 ÷ 0,92 = 115.873,736413 | 115.873,736413 × 0,11 × 1,03 = 13.128,494336 | 115.873,736413 × 0,0001 = 11,587374 | 115.873,736413 × 0,0007 × 1,02 = 82,733848 |
| bus pariwisata | 282,744 × 220 × 1 + 199,92 × 100 × 1 = 82.195,68 | 82.195,68 ÷ 0,88 = 93.404,181818 | 93.404,181818 × 0,28 × 1,03 = 26.937,766036 | 93.404,181818 × 0,00015 = 14,010627 | 93.404,181818 × 0,002 × 1,02 = 190,544531 |

### 4.4 Pembelian dan persediaan input (K-22, K-23)
| Input | Pemakaian | Target stok = pemakaian bulan berikut × hari stok ÷ hari kalender | Dibeli = pemakaian + target − stok awal | Stok akhir | Nilai pembelian = dibeli × harga | Harga rata-rata = (saldo awal + pembelian) ÷ (stok awal + dibeli) | Nilai dipakai | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| bahan bakar | 48.876,468372 | 54.848,390507 × 5 ÷ 28 = 9.794,355448 | 48.876,468372 + 9.794,355448 − 7.883,30135 = 50.787,522469 | 9.794,355448 | 50.787,522469 × 10.000 = 507.875.224,69 | (78.606.406,29 + 507.875.224,69) ÷ (7.883,30135 + 50.787,522469) = 9.996,137651 | 48.876,468372 × 9.996,137651 = 488.575.905,73 | 97.905.725,26 |
| ban | 36,290001 | 40,690789 × 30 ÷ 28 = 43,597274 | 36,290001 + 43,597274 − 35,119356 = 44,76792 | 43,597274 | 44,76792 × 1.200.000 = 53.721.503,57 | (41.211.045,48 + 53.721.503,57) ÷ (35,119356 + 44,76792) = 1.188.331,290781 | 36,290001 × 1.188.331,290781 = 43.124.543,63 | 51.808.005,42 |
| pelumas | 327,807579 | 367,830892 × 20 ÷ 28 = 262,736351 | 327,807579 + 262,736351 − 211,48876 = 379,05517 | 262,736351 | 379,05517 × 62.000 = 23.501.420,52 | (12.506.712,84 + 23.501.420,52) ÷ (211,48876 + 379,05517) = 60.974,521152 | 327,807579 × 60.974,521152 = 19.987.910,14 | 16.020.223,21 |

Pembelian input operasi (dasar utang usaha dan PPN masukan) = 507.875.224,69 + 53.721.503,57 + 23.501.420,52 = 585.098.148,78. Persediaan akhir = 165.733.953,89.

### 4.5 Biaya operasi per kelas (K-23..K-27)
| Kelas | Beban BBM = liter × harga rata-rata | Beban ban dan pelumas | Uang jalan dan tol (× indeks inflasi) | Biaya rute (× indeks) | Penanganan (× indeks) | Sewa pihak ketiga | Servis = (km × per km + unit × per unit) × indeks | Kerusakan | Klaim pulih |
|---|---|---|---|---|---|---|---|---|---|
| mobil penumpang | 8.810,208 × 9.996,137651 = 88.068.051,90 | 12.705.638,16 + 3.324.891,86 = 16.030.530,02 | (406,296 × 60.000) × 1,010024 = 24.622.122,67 | 0 | 0 | 0 | (106.920 × 150 + 129,6 × 300.000) × 1,010024 = 55.468.498,03 | 0 | 0 |
| minibus dan van | 13.128,494336 × 9.996,137651 = 131.234.236,52 | 13.769.638,68 + 5.044.656,75 = 18.814.295,43 | (234,3 × 75.000 + 477,12 × 50.000) × 1,010024 = 41.843.779,28 | (477,12 × 10.000) × 1,010024 = 4.819.026,51 | (477,12 × min(16; 14) × 1.500) × 1,010024 = 10.119.955,67 | 119,28 × 550.000 = 65.604.000,00 | (115.873,736413 × 200 + 59,166667 × 400.000) × 1,010024 = 47.310.952,28 | 0 | 0 |
| bus pariwisata | 26.937,766036 × 9.996,137651 = 269.273.617,30 | 16.649.266,79 + 11.618.361,53 = 28.267.628,32 | (282,744 × 250.000 + 199,92 × 100.000) × 1,010024 = 91.586.956,27 | (282,744 × 50.000) × 1,010024 = 14.278.911,29 | (282,744 × min(30; 40) × 2.000 + 199,92 × min(32; 40) × 1.500) × 1,010024 = 26.827.045,46 | 31,416 × 2.800.000 = 87.964.800,00 | (93.404,181818 × 400 + 23,8 × 1.000.000) × 1,010024 = 61.774.757,33 | 45.000.000 | 45.000.000 × 80% = 36.000.000 |

Kasbon sopir = 158.052.858,22 × 3 ÷ 28 = 16.934.234,81. Piutang klaim = 36.000.000,00 × 20 ÷ 28 = 25.714.285,71.

### 4.6 Aset kelolaan engine (K-28, K-28a, K-28b)
| Kelas | Perawatan besar: saldo awal | Pengeluaran | Amortisasi pengeluaran baru | Amortisasi saldo pembuka = min(saldo pembuka ÷ sisa umur; sisa belum diamortisasi) | Saldo akhir |
|---|---|---|---|---|---|
| mobil penumpang | 33.000.000,00 | 0 | 36.000.000 ÷ 12 = 3.000.000,00 | 0 | 33.000.000,00 + 0 − 3.000.000,00 = 30.000.000,00 |
| minibus dan van | 21.600.000,00 | 0 | 0 | min(36.000.000 ÷ 2,5; 21.600.000,00) = 14.400.000,00 | 21.600.000,00 + 0 − 14.400.000,00 = 7.200.000,00 |
| bus pariwisata | 225.000.000,00 | 120.000.000 | 120.000.000 ÷ 24 = 5.000.000,00 | min(240.000.000 ÷ 16; 225.000.000,00) = 15.000.000,00 | 225.000.000,00 + 120.000.000 − 20.000.000,00 = 325.000.000,00 |

| Kelas | Unit kelolaan awal | Dibeli × harga | Dilepas = min(isian; unit awal) | Nilai buku per unit | Nilai buku dilepas | Hasil kas | Laba (rugi) pelepasan |
|---|---|---|---|---|---|---|---|
| mobil penumpang | 22 | 0 | min(2; 22) = 2 | 5.654.000.000,00 ÷ 22 = 257.000.000,00 | 514.000.000,00 | 2 × 200.000.000 = 400.000.000 | -114.000.000,00 |
| minibus dan van | 0 | 2 × 450.000.000 = 900.000.000 | min(0; 0) = 0 | 0 (unit awal nol) | 0,00 | 0 | 0,00 |
| bus pariwisata | 0 | 0 | min(0; 0) = 0 | 0 (unit awal nol) | 0,00 | 0 | 0,00 |

| Kelas | Porsi unit dilepas = dilepas ÷ unit awal | Dasar saldo pembuka = dasar lalu × (1 − porsi) | Sisa saldo pembuka = sisa lalu × (1 − porsi) | Harga perolehan pembelian: awal | Ikut dilepas = porsi × awal | Harga perolehan pembelian: akhir |
|---|---|---|---|---|---|---|
| mobil penumpang | 2 ÷ 22 = 0,090909091 | 2.400.000.000,00 × (1 − 0,090909091) = 2.181.818.181,82 | 2.350.000.000,00 × (1 − 0,090909091) = 2.136.363.636,36 | 3.360.000.000,00 | 305.454.545,45 | 3.360.000.000,00 + 0 − 305.454.545,45 = 3.054.545.454,55 |
| minibus dan van | 0 (unit awal nol) | 0,00 × (1 − 0) = 0,00 | 0,00 × (1 − 0) = 0,00 | 0,00 | 0,00 | 0,00 + 900.000.000 − 0,00 = 900.000.000,00 |
| bus pariwisata | 0 (unit awal nol) | 0,00 × (1 − 0) = 0,00 | 0,00 × (1 − 0) = 0,00 | 0,00 | 0,00 | 0,00 + 0 − 0,00 = 0,00 |

| Kelas | Penyusutan saldo pembuka = min(dasar ÷ sisa umur; sisa pembuka; nilai buku awal − dilepas) | Penyusutan pembelian baru = min(Σ cicilan − cicilan yang ikut dilepas; batas), paling sedikit nol | Penyusutan unit baru | Nilai buku akhir = awal + beli − penyusutan − dilepas | Unit kelolaan akhir |
|---|---|---|---|---|---|
| mobil penumpang | min(45.454.545,45; 2.136.363.636,36; 5.140.000.000,00) = 45.454.545,45 | min(3.360.000.000 ÷ 60 − 305.454.545,45 ÷ 60 = 50.909.090,91; 5.094.545.454,55) = 50.909.090,91 | 96.363.636,36 | 5.654.000.000,00 + 0 − 96.363.636,36 − 514.000.000,00 = 5.043.636.363,64 | 20 |
| minibus dan van | 0 | min(900.000.000 ÷ 72 = 12.500.000,00; 900.000.000,00) = 12.500.000,00 | 12.500.000,00 | 0,00 + 900.000.000 − 12.500.000,00 − 0,00 = 887.500.000,00 | 2 |
| bus pariwisata | 0 | 0 | 0,00 | 0,00 + 0 − 0,00 − 0,00 = 0,00 | 0 |

Aset tetap kelolaan engine = perawatan besar 362.200.000,00 + unit baru 5.931.136.363,64 = 6.293.336.363,64.

### 4.7 SDM per kelompok (K-50..K-58)
Upah harian dan premi awak (K-52): jam awak harian = 282,744 × 2 + 199,92 × 1 = 765,408 jam; upah harian = 765,408 × 20.000 × 1,05 = 16.073.568,00; premi = (406,296 × 50.000 + 234,3 × 60.000 + 477,12 × 40.000 + 282,744 × 100.000) × 1,05 = 85.818.600,00; jumlah 101.892.168,00.

| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | Upah harian dan premi | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = (gaji + harian) × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.725.000 | 120 × 4.725.000 × 1,1 = 623.700.000 | 101.892.168,00 | 47.250.000,00 | 23.625.000,00 | 22.680.000 + 20.979.000 + 3.061.800 + 1.701.000 + 11.340.000 = 59.761.800 | 856.228.968,00 | 725.592.168,00 × 5 ÷ 28 = 129.570.030,00 | 59.761.800 × 10 ÷ 28 = 21.343.500,00 |
| TIDAK_LANGSUNG | 5.250.000 | 6 × 5.250.000 × 1,05 = 33.075.000 | 0,00 | 2.625.000,00 | 1.312.500,00 | 1.260.000 + 1.165.500 + 170.100 + 94.500 + 630.000 = 3.320.100 | 40.332.600,00 | 33.075.000,00 × 5 ÷ 28 = 5.906.250,00 | 3.320.100 × 10 ÷ 28 = 1.185.750,00 |
| STAF_PABRIK | 8.400.000 | 9 × 8.400.000 × 1 = 75.600.000 | 0,00 | 6.300.000,00 | 6.300.000,00 | 3.024.000 + 2.797.200 + 408.240 + 226.800 + 1.512.000 = 7.968.240 | 96.168.240,00 | 75.600.000,00 × 5 ÷ 28 = 13.500.000,00 | 7.968.240 × 10 ÷ 28 = 2.845.800,00 |
| JUAL | 5.775.000 | 9 × 5.775.000 × 1 = 51.975.000 | 0,00 | 4.331.250,00 | 4.331.250,00 | 2.079.000 + 1.923.075 + 280.665 + 155.925 + 1.039.500 = 5.478.165 | 66.115.665,00 | 51.975.000,00 × 5 ÷ 28 = 9.281.250,00 | 5.478.165 × 10 ÷ 28 = 1.956.487,50 |
| UMUM | 10.500.000 | 12 × 10.500.000 × 1 = 126.000.000 | 0,00 | 10.500.000,00 | 10.500.000,00 | 5.040.000 + 4.662.000 + 680.400 + 378.000 + 2.400.000 = 13.160.400 | 160.160.400,00 | 126.000.000,00 × 5 ÷ 28 = 22.500.000,00 | 13.160.400 × 10 ÷ 28 = 4.700.142,86 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 452.250.000,00 | 47.250.000,00 | 0,00 | 499.500.000,00 | 248.625.000,00 | 23.625.000,00 | 272.250.000,00 | 0,00 |
| TIDAK_LANGSUNG | 25.125.000,00 | 2.625.000,00 | 0,00 | 27.750.000,00 | 13.812.500,00 | 1.312.500,00 | 15.125.000,00 | 0,00 |
| STAF_PABRIK | 60.300.000,00 | 6.300.000,00 | 0,00 | 66.600.000,00 | 66.300.000,00 | 6.300.000,00 | 72.600.000,00 | 0,00 |
| JUAL | 41.456.250,00 | 4.331.250,00 | 0,00 | 45.787.500,00 | 45.581.250,00 | 4.331.250,00 | 49.912.500,00 | 0,00 |
| UMUM | 100.500.000,00 | 10.500.000,00 | 0,00 | 111.000.000,00 | 110.500.000,00 | 10.500.000,00 | 121.000.000,00 | 0,00 |

### 4.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan = (harga − nilai sisa) ÷ umur | Dilepas (harga / akumulasi) | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| armada lama mobil penumpang | 26.400.000.000 | 7.122.500.000,00 | 0 | 0 | (26.400.000.000 − 7.920.000.000) ÷ 96 = 192.500.000,00 | - | 0 | 26.400.000.000 | 7.315.000.000,00 | 0 |
| armada lama minibus dan van | 22.800.000.000 | 5.719.000.000,00 | 0 | 0 | (22.800.000.000 − 6.840.000.000) ÷ 120 = 133.000.000,00 | - | 0 | 22.800.000.000 | 5.852.000.000,00 | 0 |
| armada lama bus pariwisata | 33.600.000.000 | 11.386.666.666,67 | 0 | 0 | (33.600.000.000 − 6.720.000.000) ÷ 144 = 186.666.666,67 | - | 0 | 33.600.000.000 | 11.573.333.333,33 | 0 |
| peralatan bengkel baru | 0 | 0,00 | 180.000.000 | 264.000.000 | (264.000.000 − 24.000.000) ÷ 60 = 4.000.000,00 | - | 0 | 264.000.000 | 4.000.000,00 | 0 |
| kendaraan pemasaran | 240.000.000 | 98.000.000,00 | 0 | 0 | (240.000.000 − 48.000.000) ÷ 96 = 2.000.000,00 | - | 0 | 240.000.000 | 100.000.000,00 | 0 |
| peralatan kantor | 36.000.000 | 19.000.000,00 | 0 | 0 | (36.000.000 − 0) ÷ 36 = 1.000.000,00 | - | 0 | 36.000.000 | 20.000.000,00 | 0 |

Sewa mulai bulan ini: nilai kini anuitas di muka = 25.000.000 × (1 − (1 + 0,01)^−36) ÷ 0,01 × (1 + 0,01) = 760.214.502,19. Liabilitas akhir = 760.214.502,19 − 25.000.000 = 735.214.502,19; bunga 0. Penyusutan hak guna = 760.214.502,19 ÷ 36 = 21.117.069,51; aset hak guna akhir 739.097.432,69. Porsi pokok 25.000.000,00.

Biaya dibayar di muka: amortisasi saldo pembuka = min(6.000.000 ÷ 2; sisa 3.000.000) = 3.000.000; amortisasi pembayaran baru = 2.000.000; saldo akhir = 25.000.000 + 0 − 5.000.000 = 20.000.000.

Penyusutan per tujuan: PABRIK 537.283.736,17 (ke pool 3), JUAL 2.000.000,00, UMUM 1.000.000,00.

### 4.9 Pool, utilisasi, faktor serap, alokasi, upah awak, beban pokok (K-29..K-37)
Asuransi armada = (129,6 × 6.000.000 + 59,166667 × 9.000.000 + 23,8 × 24.000.000) ÷ 12 × 1,010024 = 158.346.512,60.

Bagian mengikuti kegiatan (K-29a): pemeliharaan pool 5.000 × 5.514,2 × 1,010024 = 27.847.371,70; utilitas pool 2.000 × 5.514,2 × 1,010024 = 11.138.948,68; jumlah 38.986.320,39.

Utilisasi armada (K-31) = unit-hari terpakai (2.714,796 + 1.257,2325 + 482,664 = 4.454,6925) ÷ unit-hari siap 5.514,2 = 0,807858348. Faktor serap = min(1; 0,807858348 ÷ 0,84) = 0,961736128.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | mobil penumpang | minibus dan van | bus pariwisata |
|---|---|---|---|---|---|---|---|---|
| sdm tidak langsung | 40.332.600,00 | 8.066.520,00 | 32.266.080,00 | 31.031.454,85 | 1.234.625,15 | 12.158.296,23 | 13.157.125,93 | 13.782.552,69 |
| staf armada | 96.168.240,00 | 0,00 | 96.168.240,00 | 92.488.470,78 | 3.679.769,22 | 28.761.137,37 | 31.123.925,52 | 32.603.407,89 |
| penyusutan armada | 537.283.736,17 | 0,00 | 537.283.736,17 | 516.725.180,08 | 20.558.556,10 | 327.903.367,69 | 133.065.495,58 | 55.756.316,81 |
| asuransi armada | 158.346.512,60 | 0,00 | 158.346.512,60 | 152.287.561,91 | 6.058.950,69 | 96.638.612,43 | 39.216.629,41 | 16.432.320,07 |
| izin dan uji berkala | 30.300.720,00 | 0,00 | 30.300.720,00 | 29.141.297,13 | 1.159.422,87 | 18.492.478,86 | 7.504.378,14 | 3.144.440,13 |
| pemeliharaan pool | 40.400.960,00 | 16.160.384,00 | 24.240.576,00 | 23.313.037,70 | 927.538,30 | 25.049.036,53 | 10.165.075,41 | 4.259.309,77 |
| telematika | 12.120.288,00 | 0,00 | 12.120.288,00 | 11.656.518,85 | 463.769,15 | 7.396.991,54 | 3.001.751,25 | 1.257.776,05 |
| utilitas pool | 15.150.360,00 | 7.575.180,00 | 7.575.180,00 | 7.285.324,28 | 289.855,72 | 9.430.176,02 | 3.826.831,83 | 1.603.496,44 |
| rumah tangga pool | 8.080.192,00 | 0,00 | 8.080.192,00 | 7.771.012,57 | 309.179,43 | 2.416.551,58 | 2.615.076,39 | 2.739.384,60 |
| **Jumlah** | 938.183.608,77 | 31.802.084,00 | 906.381.524,77 | 871.699.858,15 | 34.681.666,63 | 528.246.648,24 | 243.676.289,46 | 131.579.004,45 |

Alokasi memakai porsi orang-hari siap (31,096997% / 33,651681% / 35,251321%) untuk pool 1, 2, 9 dan porsi unit-hari siap (63,457981% / 25,751696% / 10,790323%) untuk pool 3–8. **Beban kapasitas menganggur = 34.681.666,63**.

| Kelas | Upah awak = SDM LANGSUNG × porsi kebutuhan awak | Overhead alokasi | Overhead mengikuti kegiatan | Overhead per kelas | BBM | Ban dan pelumas | Servis | Kerusakan | Uang jalan + rute + penanganan | Pihak ketiga | Amortisasi perawatan besar | Penyusutan unit baru | Beban pokok per kelas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobil penumpang | 856.228.968,00 × 38,88 ÷ 133,813333 = 248.780.756,35 | 528.246.648,24 | 38.986.320,39 × 3.499,2 ÷ 5.514,2 = 24.739.931,87 | 552.986.580,10 | 88.068.051,90 | 16.030.530,02 | 55.468.498,03 | 0 | 24.622.122,67 | 0,00 | 3.000.000,00 | 96.363.636,36 | 1.085.320.175,43 |
| minibus dan van | 856.228.968,00 × 47,333333 ÷ 133,813333 = 302.870.948,23 | 243.676.289,46 | 38.986.320,39 × 1.420 ÷ 5.514,2 = 10.039.638,56 | 253.715.928,02 | 131.234.236,52 | 18.814.295,43 | 47.310.952,28 | 0 | 56.782.761,46 | 65.604.000,00 | 14.400.000,00 | 12.500.000,00 | 903.233.121,94 |
| bus pariwisata | 856.228.968,00 × 47,6 ÷ 133,813333 = 304.577.263,43 | 131.579.004,45 | 38.986.320,39 × 595 ÷ 5.514,2 = 4.206.749,96 | 135.785.754,41 | 269.273.617,30 | 28.267.628,32 | 61.774.757,33 | 45.000.000 | 132.692.913,02 | 87.964.800,00 | 20.000.000,00 | 0,00 | 1.085.336.733,82 |

**Beban pokok penjualan = 1.085.320.175,43 + 903.233.121,94 + 1.085.336.733,82 + menganggur 34.681.666,63 = 3.108.571.697,82**.

### 4.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)
- Pengiriman (K-40) = 722,1 × 10.000 = 7.221.000,00; komisi (K-41) = 386.610.000,00 × 3% + 1.736.419.080,00 × 2% = 46.326.681,60; promosi = 30.000.000 × 1,010024 = 30.300.720,00; listing 5.000.000; beban penjualan khusus engine 6.000.000.
- Cadangan kerugian piutang akhir 11.684.328,26 − awal 10.442.835,32 = beban 1.241.492,95.
- **Beban penjualan** = 7.221.000,00 + 46.326.681,60 + 30.300.720,00 + 5.000.000 + SDM JUAL 66.115.665,00 + penyusutan JUAL 2.000.000,00 + kerugian piutang 1.241.492,95 + khusus engine 6.000.000 = **164.205.559,55**.
- Beban umum tunai = jumlah dasar 61.000.000 × 1,010024 = 61.611.464,00. **Beban umum** = 61.611.464,00 + SDM UMUM 160.160.400,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 12.000.000 + amortisasi dibayar di muka 5.000.000 + biaya bersama 5.000.000 = **244.771.864,00**.
- **Lain-lain** = laba pelepasan register 0,00 + lain-lain 2.000.000 − provisi 40.000.000 + klaim pulih 36.000.000,00 + laba (rugi) pelepasan unit kelolaan -114.000.000,00 = **-116.000.000,00**.
- **Laba usaha** = 3.627.342.394,29 − 3.108.571.697,82 − 164.205.559,55 − 244.771.864,00 + -116.000.000,00 = **-6.206.727,08**.
- Penyusutan total (K-101) = register 519.166.666,67 + hak guna 21.117.069,51 + perawatan besar 37.400.000,00 + unit baru 108.863.636,36 = 686.547.372,54; EBITDA = 680.340.645,46.
- Beban keuangan = bunga kredit investasi 10.400.000.000 × 10% ÷ 12 = 86.666.666,67 + bunga rekening koran 1.200.000.000,00 × 12% ÷ 12 = 12.000.000,00 + bunga sewa 0,00 − pendapatan bunga 1.500.000 = **97.166.666,67**.
- **Laba sebelum pajak** = -6.206.727,08 − 97.166.666,67 = **-103.373.393,75**.
- PPh (K-83): penghasilan kena pajak kumulatif = laba sebelum pajak kumulatif 90.518.411,83 + koreksi kumulatif 10.000.000 − rugi fiskal awal 60.000.000 = 40.518.411,83; PPh tahun berjalan = max(0; itu) × 22% = 8.914.050,60; beban pajak kini bulan ini = 8.914.050,60 − 30.556.197,23 = **-21.642.146,62**.
- Pajak tangguhan (K-85): beban = saldo bulan lalu 6.000.000 − saldo bulan ini 2.000.000 = 4.000.000.
- **Laba bersih** = -103.373.393,75 − -21.642.146,62 − 4.000.000 = **-85.731.247,12**. Penghasilan komprehensif lain 0; laba komprehensif -85.731.247,12.

### 4.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran = (779.883.814,29 × 100% + 386.610.000,00 × 100% + 1.736.419.080,00 × 100% + 724.429.500,00 × 90%) × 11% = 391.038.938,87.
- Overhead tunai engine (K-66) = pool 4–9 termasuk bagian bertarif 303.385.352,99 + servis 164.554.207,65 + rute 19.097.937,80 + penanganan 36.947.001,13 + pihak ketiga 153.568.800,00 + kerusakan 45.000.000 = 722.553.299,56. Uang jalan dan tol 158.052.858,22 tidak termasuk (tunai lewat kasbon, K-24).
- Dasar pembelian non-bahan = beban umum tunai 61.611.464,00 + overhead tunai engine 722.553.299,56 + pengiriman 7.221.000,00 + promosi 30.300.720,00 + listing 5.000.000 + khusus engine 6.000.000 = 832.686.483,56.
- PPN masukan = (input 585.098.148,78 + non-bahan 832.686.483,56 + capex register 180.000.000 + perawatan besar 120.000.000 + pembelian unit 900.000.000) × 11% × 90% = 259.160.678,60.
- Setoran = saldo kurang bayar bulan lalu = 0,00. **Saldo PPN** = -71.592.360,23 + 391.038.938,87 − 259.160.678,60 − 0,00 = **60.285.900,04** (kurang bayar).
- **Utang PPh** = 25.556.197,23 + -21.642.146,62 − PPh 25 30.000.000 − PPh 29 0 = **-26.085.949,40** (**lebih bayar**, tetap di liabilitas modal kerja sebagai angka negatif, K-84 dan K-96).

### 4.12 Modal kerja (K-90..K-96)
- Piutang: kontrak korporat 779.883.814,29 × (1 + 100% × 11%) × 30 ÷ 28 = 927.504.679,13; sewa harian 386.610.000,00 × (1 + 100% × 11%) × 2 ÷ 28 = 30.652.650,00; sewa dengan sopir 1.736.419.080,00 × (1 + 100% × 11%) × 7 ÷ 28 = 481.856.294,70; shuttle karyawan 724.429.500,00 × (1 + 90% × 11%) × 30 ÷ 28 = 853.015.736,25; jumlah 2.293.029.360,08; cadangan 11.684.328,26.
- Utang usaha = 585.098.148,78 × (1 + 11% × 90%) × 14 ÷ 28 = 321.511.432,75. Utang lain-lain = 832.686.483,56 × 1,099 × 20 ÷ 28 = 653.658.889,60. Akrual = (61.611.464,00 + 722.553.299,56) × 5 ÷ 28 = 140.029.422,07.
- Liabilitas imbalan kerja = 412.000.000 + 12.000.000 − 30.000.000 + 0 = 394.000.000. Provisi = 23.000.000 + 40.000.000 − 0 = 63.000.000.
- **Aset modal kerja** = piutang 2.293.029.360,08 − cadangan 11.684.328,26 + persediaan 165.733.953,89 + kasbon 16.934.234,81 + piutang klaim 25.714.285,71 + uang muka pemasok 25.000.000 + dibayar di muka 20.000.000 = **2.534.727.506,23**.
- **Liabilitas modal kerja** = utang usaha 321.511.432,75 + utang lain 653.658.889,60 + uang muka pelanggan 22.000.000 + akrual 140.029.422,07 + THR 750.637.500,00 + gaji 180.757.530,00 + BPJS 32.031.680,36 + bonus 0,00 + imbalan kerja 394.000.000 + utang PPh -26.085.949,40 + saldo PPN 60.285.900,04 + provisi 63.000.000 = **2.591.826.405,42**.

### 4.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih -85.731.247,12 + penyusutan 686.547.372,54 + beban pajak tangguhan 4.000.000 − laba pelepasan register 0,00 − laba (rugi) pelepasan unit -114.000.000,00 − kenaikan aset modal kerja (2.534.727.506,23 − 2.300.129.014,64) + kenaikan liabilitas modal kerja (2.591.826.405,42 − 2.794.725.515,15) − pengukuran kembali nonkas 0 = **281.318.524,08**.
- **Investasi** = hasil pelepasan register 0 + hasil pelepasan unit 400.000.000 − capex 180.000.000 − perawatan besar 120.000.000 − pembelian unit 900.000.000 = **-800.000.000**.
- **Pendanaan sebelum rekening koran** = pencairan 0 − angsuran 100.000.000 − pokok sewa 25.000.000,00 + setoran modal 1.500.000.000 − dividen 0 = **1.375.000.000,00**.
- Kas sebelum rekening koran = 709.573.775,53 + 281.318.524,08 + -800.000.000 + 1.375.000.000,00 = 1.565.892.299,62; di atas kas minimum 1.000.000.000: kelebihan 565.892.299,62, saldo rekening koran 1.200.000.000,00; dilunasi 565.892.299,62. Saldo rekening koran akhir 634.107.700,38.
- **Pendanaan** = 809.107.700,38; arus kas bersih = 290.426.224,47; **kas akhir = 1.000.000.000,00**. Uji kas metode langsung: penerimaan 5.754.284.596,96 − pengeluaran 5.463.858.372,50 memberi kas akhir 1.000.000.000,00 (selisih 0,00).

### 4.14 Neraca (K-102)
- **Jumlah aset** = kas 1.000.000.000,00 + aset modal kerja 2.534.727.506,23 + aset tetap register (83.340.000.000 − 24.864.333.333,33) + AdP 0 + hak guna 739.097.432,69 + aset kelolaan engine 6.293.336.363,64 + pajak tangguhan 2.000.000 = **69.044.827.969,22**.
- **Jumlah liabilitas** = liabilitas modal kerja 2.591.826.405,42 + kredit investasi 10.300.000.000 + rekening koran 634.107.700,38 + liabilitas sewa 735.214.502,19 = **14.261.148.607,99**.
- **Ekuitas** = modal 41.500.000.000 + saldo laba (13.369.410.608,35 + -85.731.247,12 − 0 = 13.283.679.361,22) + akumulasi OCI 0 = **54.783.679.361,22**. Aset − liabilitas − ekuitas = 0,00.

## 5. Hitungan tangan Maret 2027 (2027-03, 31 hari, hari kerja 26, indeks inflasi 1,01507412, indeks upah 1,05)

### 5.1 Armada, hari siap, awak (K-10, K-11)
| Kelas | Unit tersedia (akhir bulan lalu) | Dibeli | Unit keluar = tersedia ÷ umur | Unit akhir | Hari siap = hari kerja + libur disewakan − servis | Unit-hari siap | Kebutuhan awak | Orang-hari siap |
|---|---|---|---|---|---|---|---|---|
| mobil penumpang | 127,008 | 0 | 127,008 ÷ 50 = 2,54016 | 127,008 + 0 − 2,54016 = 124,46784 | 26 + 4 − 1 = 29 | 127,008 × 29 = 3.683,232 | 127,008 × 0,3 = 38,1024 | 1.104,9696 |
| minibus dan van | 60,344907 | 0 | 60,344907 ÷ 72 = 0,838124 | 60,344907 + 0 − 0,838124 = 59,506784 | 26 + 2 − 2 = 26 | 60,344907 × 26 = 1.568,967593 | 60,344907 × 0,8 = 48,275926 | 1.255,174074 |
| bus pariwisata | 23,601667 | 0 | 23,601667 ÷ 120 = 0,196681 | 23,601667 + 0 − 0,196681 = 23,404986 | 26 + 3 − 2 = 27 | 23,601667 × 27 = 637,245 | 23,601667 × 2 = 47,203333 | 1.274,49 |

Jumlah unit-hari siap 5.889,444593; jumlah orang-hari siap 3.634,633674; jumlah kebutuhan awak 133,581659.

### 5.2 Volume hari sewa dan pendapatan (K-12..K-16)
Porsi hari tersewa per jenis sewa = 1 − hari menganggur ÷ (durasi × hari kalender): kontrak korporat 1 − 6 ÷ (12 × 31) = 0,983871; sewa harian 1 − 2 ÷ (0,25 × 31) = 0,741935; sewa dengan sopir 1 − 3 ÷ (0,5 × 31) = 0,806452; shuttle karyawan 1 − 0 ÷ (24 × 31) = 1.

| Kelas | Jenis sewa | Unit tersewa = tersedia × (1 − cadangan) × porsi | Hari sewa = unit × hari kalender × porsi hari | Pihak ketiga | Armada sendiri | Tarif per hari |
|---|---|---|---|---|---|---|
| mobil penumpang | kontrak korporat | 127,008 × 0,95 × 0,5 = 60,3288 | 60,3288 × 31 × 0,983871 = 1.840,0284 | 0 | 1.840,0284 | 9.800.000 ÷ 31 = 316.129,032258 |
| mobil penumpang | sewa harian | 127,008 × 0,95 × 0,25 = 30,1644 | 30,1644 × 31 × 0,741935 = 693,7812 | 0 | 693,7812 | 480.000 |
| mobil penumpang | sewa dengan sopir | 127,008 × 0,95 × 0,15 = 18,09864 | 18,09864 × 31 × 0,806452 = 452,466 | 0 | 452,466 | 690.000 |
| minibus dan van | kontrak korporat | 60,344907 × 0,9 × 0,3 = 16,293125 | 16,293125 × 31 × 0,983871 = 496,940313 | 0 | 496,940313 | 14.800.000 ÷ 31 = 477.419,354839 |
| minibus dan van | sewa harian | 60,344907 × 0,9 × 0,1 = 5,431042 | 5,431042 × 31 × 0,741935 = 124,913958 | 0 | 124,913958 | 740.000 |
| minibus dan van | sewa dengan sopir | 60,344907 × 0,9 × 0,2 = 10,862083 | 10,862083 × 31 × 0,806452 = 271,552083 | 0 | 271,552083 | 1.000.000 |
| minibus dan van | shuttle karyawan | 60,344907 × 0,9 × 0,4 = 21,724167 | 21,724167 × 31 × 1 = 673,449167 | 134,689833 | 538,759333 | 17.000.000 ÷ 31 = 548.387,096774 |
| bus pariwisata | sewa dengan sopir | 23,601667 × 1 × 0,6 = 14,161 | 14,161 × 31 × 0,806452 = 354,025 | 35,4025 | 318,6225 | 3.500.000 |
| bus pariwisata | shuttle karyawan | 23,601667 × 1 × 0,3 = 7,0805 | 7,0805 × 31 × 1 = 219,4955 | 0 | 219,4955 | 51.000.000 ÷ 31 = 1.645.161,290323 |

| Kelas | Jenis sewa | Tarif dasar = hari sewa × tarif | Tambahan | Waktu lewat | Potongan | Klaim | Pendapatan neto |
|---|---|---|---|---|---|---|---|
| mobil penumpang | kontrak korporat | 581.686.397,42 | 0 | 0 | 5% × tarif dasar = 29.084.319,87 | 1% × tarif dasar = 5.816.863,97 | 546.785.213,57 |
| mobil penumpang | sewa harian | 333.014.976,00 | 0 | 693,7812 × 0,5 × 40.000 = 13.875.624,00 | 0 | 0 | 346.890.600,00 |
| mobil penumpang | sewa dengan sopir | 312.201.540,00 | 452,466 × 40.000 = 18.098.640,00 | 0 | 0 | 0 | 330.300.180,00 |
| minibus dan van | kontrak korporat | 237.248.923,39 | 0 | 0 | 4% × tarif dasar = 9.489.956,94 | 0 | 227.758.966,45 |
| minibus dan van | sewa harian | 92.436.329,17 | 0 | 0 | 0 | 0 | 92.436.329,17 |
| minibus dan van | sewa dengan sopir | 271.552.083,33 | 271,552083 × 50.000 = 13.577.604,17 | 0 | 0 | 0 | 285.129.687,50 |
| minibus dan van | shuttle karyawan | 369.310.833,33 | 0 | 0 | 0 | 0,5% × tarif dasar = 1.846.554,17 | 367.464.279,17 |
| bus pariwisata | sewa dengan sopir | 1.239.087.500,00 | 354,025 × 150.000 = 53.103.750,00 | 354,025 × 1 × 150.000 = 53.103.750,00 | 0 | 0 | 1.345.295.000,00 |
| bus pariwisata | shuttle karyawan | 361.105.500,00 | 0 | 0 | 0 | 0 | 361.105.500,00 |

Pendapatan neto per jenis sewa: kontrak korporat 774.544.180,03; sewa harian 439.326.929,17; sewa dengan sopir 1.960.724.867,50; shuttle karyawan 728.569.779,17. **Pendapatan bersih = 3.903.165.755,86**.

### 5.3 Km dan pemakaian input (K-20, K-21)
| Kelas | Km bermuatan = Σ hari sewa sendiri × km × porsi ditanggung | Km total = bermuatan ÷ (1 − kosong) | Bahan bakar (liter) | Ban | Pelumas (liter) |
|---|---|---|---|---|---|
| mobil penumpang | 1.840,0284 × 80 × 0,3 + 452,466 × 150 × 1 = 112.030,5816 | 112.030,5816 ÷ 0,95 = 117.926,928 | 117.926,928 × 0,08 × 1,03 = 9.717,178867 | 117.926,928 × 0,0001 = 11,792693 | 117.926,928 × 0,0005 × 1,02 = 60,142733 |
| minibus dan van | 496,940313 × 90 × 0,3 + 271,552083 × 160 × 1 + 538,759333 × 120 × 1 = 121.516,841771 | 121.516,841771 ÷ 0,92 = 132.083,523664 | 132.083,523664 × 0,11 × 1,03 = 14.965,063231 | 132.083,523664 × 0,0001 = 13,208352 | 132.083,523664 × 0,0007 × 1,02 = 94,307636 |
| bus pariwisata | 318,6225 × 220 × 1 + 219,4955 × 100 × 1 = 92.046,5 | 92.046,5 ÷ 0,88 = 104.598,295455 | 104.598,295455 × 0,28 × 1,03 = 30.166,148409 | 104.598,295455 × 0,00015 = 15,689744 | 104.598,295455 × 0,002 × 1,02 = 213,380523 |

### 5.4 Pembelian dan persediaan input (K-22, K-23)
| Input | Pemakaian | Target stok = pemakaian bulan berikut × hari stok ÷ hari kalender | Dibeli = pemakaian + target − stok awal | Stok akhir | Nilai pembelian = dibeli × harga | Harga rata-rata = (saldo awal + pembelian) ÷ (stok awal + dibeli) | Nilai dipakai | Saldo akhir |
|---|---|---|---|---|---|---|---|---|
| bahan bakar | 54.848,390507 | 54.848,390507 × 5 ÷ 31 = 8.846,514598 | 54.848,390507 + 8.846,514598 − 9.794,355448 = 53.900,549658 | 8.846,514598 | 53.900,549658 × 10.400 = 560.565.716,44 | (97.905.725,26 + 560.565.716,44) ÷ (9.794,355448 + 53.900,549658) = 10.337,898151 | 54.848,390507 × 10.337,898151 = 567.017.074,79 | 91.454.366,90 |
| ban | 40,690789 | 40,690789 × 30 ÷ 31 = 39,378183 | 40,690789 + 39,378183 − 43,597274 = 36,471698 | 39,378183 | 36,471698 × 1.200.000 = 43.766.038,09 | (51.808.005,42 + 43.766.038,09) ÷ (43,597274 + 36,471698) = 1.193.646,428821 | 40,690789 × 1.193.646,428821 = 48.570.415,55 | 47.003.627,96 |
| pelumas | 367,830892 | 367,830892 × 20 ÷ 31 = 237,310253 | 367,830892 + 237,310253 − 262,736351 = 342,404793 | 237,310253 | 342,404793 × 62.000 = 21.229.097,19 | (16.020.223,21 + 21.229.097,19) ÷ (262,736351 + 342,404793) = 61.554,764085 | 367,830892 × 61.554,764085 = 22.641.743,77 | 14.607.576,63 |

Pembelian input operasi (dasar utang usaha dan PPN masukan) = 560.565.716,44 + 43.766.038,09 + 21.229.097,19 = 625.560.851,72. Persediaan akhir = 153.065.571,49.

### 5.5 Biaya operasi per kelas (K-23..K-27)
| Kelas | Beban BBM = liter × harga rata-rata | Beban ban dan pelumas | Uang jalan dan tol (× indeks inflasi) | Biaya rute (× indeks) | Penanganan (× indeks) | Sewa pihak ketiga | Servis = (km × per km + unit × per unit) × indeks | Kerusakan | Klaim pulih |
|---|---|---|---|---|---|---|---|---|---|
| mobil penumpang | 9.717,178867 × 10.337,898151 = 100.455.205,44 | 14.076.305,65 + 3.702.071,76 = 17.778.377,41 | (452,466 × 60.000) × 1,01507412 = 27.557.191,61 | 0 | 0 | 0 | (117.926,928 × 150 + 127,008 × 300.000) × 1,01507412 = 56.632.446,05 | 18.000.000 | 18.000.000 × 60% = 10.800.000 |
| minibus dan van | 14.965,063231 × 10.337,898151 = 154.707.299,50 | 15.766.102,63 + 5.805.084,28 = 21.571.186,91 | (271,552083 × 75.000 + 538,759333 × 50.000) × 1,01507412 = 48.017.444,71 | (538,759333 × 10.000) × 1,01507412 = 5.468.806,56 | (538,759333 × min(16; 14) × 1.500) × 1,01507412 = 11.484.493,78 | 134,689833 × 550.000 = 74.079.408,33 | (132.083,523664 × 200 + 60,344907 × 400.000) × 1,01507412 = 51.316.734,82 | 12.000.000 | 12.000.000 × 50% = 6.000.000 |
| bus pariwisata | 30.166,148409 × 10.337,898151 = 311.854.569,85 | 18.728.007,27 + 13.134.587,74 = 31.862.595,01 | (318,6225 × 250.000 + 219,4955 × 100.000) × 1,01507412 = 103.136.783,60 | (318,6225 × 50.000) × 1,01507412 = 16.171.272,69 | (318,6225 × min(30; 40) × 2.000 + 219,4955 × min(32; 40) × 1.500) × 1,01507412 = 30.100.128,90 | 35,4025 × 2.800.000 = 99.127.000,00 | (104.598,295455 × 400 + 23,601667 × 1.000.000) × 1,01507412 = 66.427.450,11 | 0 | 0 |

Kasbon sopir = 178.711.419,92 × 3 ÷ 31 = 17.294.653,54. Piutang klaim = 16.800.000,00 × 20 ÷ 31 = 10.838.709,68.

### 5.6 Aset kelolaan engine (K-28, K-28a, K-28b)
| Kelas | Perawatan besar: saldo awal | Pengeluaran | Amortisasi pengeluaran baru | Amortisasi saldo pembuka = min(saldo pembuka ÷ sisa umur; sisa belum diamortisasi) | Saldo akhir |
|---|---|---|---|---|---|
| mobil penumpang | 30.000.000,00 | 0 | 36.000.000 ÷ 12 = 3.000.000,00 | 0 | 30.000.000,00 + 0 − 3.000.000,00 = 27.000.000,00 |
| minibus dan van | 7.200.000,00 | 0 | 0 | min(36.000.000 ÷ 2,5; 7.200.000,00) = 7.200.000,00 | 7.200.000,00 + 0 − 7.200.000,00 = 0,00 |
| bus pariwisata | 325.000.000,00 | 0 | 120.000.000 ÷ 24 = 5.000.000,00 | min(240.000.000 ÷ 16; 210.000.000,00) = 15.000.000,00 | 325.000.000,00 + 0 − 20.000.000,00 = 305.000.000,00 |

| Kelas | Unit kelolaan awal | Dibeli × harga | Dilepas = min(isian; unit awal) | Nilai buku per unit | Nilai buku dilepas | Hasil kas | Laba (rugi) pelepasan |
|---|---|---|---|---|---|---|---|
| mobil penumpang | 20 | 0 | min(0; 20) = 0 | 5.043.636.363,64 ÷ 20 = 252.181.818,18 | 0,00 | 0 | 0,00 |
| minibus dan van | 2 | 0 | min(0; 2) = 0 | 887.500.000,00 ÷ 2 = 443.750.000,00 | 0,00 | 0 | 0,00 |
| bus pariwisata | 0 | 0 | min(1; 0) = 0 | 0 (unit awal nol) | 0,00 | 0 × 900.000.000 = 0 | 0,00 |

| Kelas | Porsi unit dilepas = dilepas ÷ unit awal | Dasar saldo pembuka = dasar lalu × (1 − porsi) | Sisa saldo pembuka = sisa lalu × (1 − porsi) | Harga perolehan pembelian: awal | Ikut dilepas = porsi × awal | Harga perolehan pembelian: akhir |
|---|---|---|---|---|---|---|
| mobil penumpang | 0 ÷ 20 = 0 | 2.181.818.181,82 × (1 − 0) = 2.181.818.181,82 | 2.090.909.090,91 × (1 − 0) = 2.090.909.090,91 | 3.054.545.454,55 | 0,00 | 3.054.545.454,55 + 0 − 0,00 = 3.054.545.454,55 |
| minibus dan van | 0 ÷ 2 = 0 | 0,00 × (1 − 0) = 0,00 | 0,00 × (1 − 0) = 0,00 | 900.000.000,00 | 0,00 | 900.000.000,00 + 0 − 0,00 = 900.000.000,00 |
| bus pariwisata | 0 (unit awal nol) | 0,00 × (1 − 0) = 0,00 | 0,00 × (1 − 0) = 0,00 | 0,00 | 0,00 | 0,00 + 0 − 0,00 = 0,00 |

| Kelas | Penyusutan saldo pembuka = min(dasar ÷ sisa umur; sisa pembuka; nilai buku awal − dilepas) | Penyusutan pembelian baru = min(Σ cicilan − cicilan yang ikut dilepas; batas), paling sedikit nol | Penyusutan unit baru | Nilai buku akhir = awal + beli − penyusutan − dilepas | Unit kelolaan akhir |
|---|---|---|---|---|---|
| mobil penumpang | min(45.454.545,45; 2.090.909.090,91; 5.043.636.363,64) = 45.454.545,45 | min(3.360.000.000 ÷ 60 − 305.454.545,45 ÷ 60 = 50.909.090,91; 4.998.181.818,18) = 50.909.090,91 | 96.363.636,36 | 5.043.636.363,64 + 0 − 96.363.636,36 − 0,00 = 4.947.272.727,27 | 20 |
| minibus dan van | 0 | min(900.000.000 ÷ 72 = 12.500.000,00; 887.500.000,00) = 12.500.000,00 | 12.500.000,00 | 887.500.000,00 + 0 − 12.500.000,00 − 0,00 = 875.000.000,00 | 2 |
| bus pariwisata | 0 | 0 | 0,00 | 0,00 + 0 − 0,00 − 0,00 = 0,00 | 0 |

Aset tetap kelolaan engine = perawatan besar 332.000.000,00 + unit baru 5.822.272.727,27 = 6.154.272.727,27.

### 5.7 SDM per kelompok (K-50..K-58)
Upah harian dan premi awak (K-52): jam awak harian = 318,6225 × 2 + 219,4955 × 1 = 856,7405 jam; upah harian = 856,7405 × 20.000 × 1,05 = 17.991.550,50; premi = (452,466 × 50.000 + 271,552083 × 60.000 + 538,759333 × 40.000 + 318,6225 × 100.000) × 1,05 = 96.945.500,75; jumlah 114.937.051,25.

| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | Upah harian dan premi | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = (gaji + harian) × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.725.000 | 120 × 4.725.000 × 1,1 = 623.700.000 | 114.937.051,25 | 47.250.000,00 | 23.625.000,00 | 22.680.000 + 20.979.000 + 3.061.800 + 1.701.000 + 11.340.000 = 59.761.800 | 869.273.851,25 | 738.637.051,25 × 5 ÷ 31 = 119.135.008,27 | 59.761.800 × 10 ÷ 31 = 19.278.000,00 |
| TIDAK_LANGSUNG | 5.250.000 | 6 × 5.250.000 × 1,05 = 33.075.000 | 0,00 | 2.625.000,00 | 1.312.500,00 | 1.260.000 + 1.165.500 + 170.100 + 94.500 + 630.000 = 3.320.100 | 40.332.600,00 | 33.075.000,00 × 5 ÷ 31 = 5.334.677,42 | 3.320.100 × 10 ÷ 31 = 1.071.000,00 |
| STAF_PABRIK | 8.400.000 | 9 × 8.400.000 × 1 = 75.600.000 | 0,00 | 6.300.000,00 | 6.300.000,00 | 3.024.000 + 2.797.200 + 408.240 + 226.800 + 1.512.000 = 7.968.240 | 96.168.240,00 | 75.600.000,00 × 5 ÷ 31 = 12.193.548,39 | 7.968.240 × 10 ÷ 31 = 2.570.400,00 |
| JUAL | 5.775.000 | 9 × 5.775.000 × 1 = 51.975.000 | 0,00 | 4.331.250,00 | 4.331.250,00 | 2.079.000 + 1.923.075 + 280.665 + 155.925 + 1.039.500 = 5.478.165 | 66.115.665,00 | 51.975.000,00 × 5 ÷ 31 = 8.383.064,52 | 5.478.165 × 10 ÷ 31 = 1.767.150,00 |
| UMUM | 10.500.000 | 12 × 10.500.000 × 1 = 126.000.000 | 0,00 | 10.500.000,00 | 10.500.000,00 | 5.040.000 + 4.662.000 + 680.400 + 378.000 + 2.400.000 = 13.160.400 | 160.160.400,00 | 126.000.000,00 × 5 ÷ 31 = 20.322.580,65 | 13.160.400 × 10 ÷ 31 = 4.245.290,32 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 499.500.000,00 | 47.250.000,00 | 546.750.000,00 | 0,00 | 0,00 | 23.625.000,00 | 0,00 | 23.625.000,00 |
| TIDAK_LANGSUNG | 27.750.000,00 | 2.625.000,00 | 30.375.000,00 | 0,00 | 0,00 | 1.312.500,00 | 0,00 | 1.312.500,00 |
| STAF_PABRIK | 66.600.000,00 | 6.300.000,00 | 72.900.000,00 | 0,00 | 0,00 | 6.300.000,00 | 0,00 | 6.300.000,00 |
| JUAL | 45.787.500,00 | 4.331.250,00 | 50.118.750,00 | 0,00 | 0,00 | 4.331.250,00 | 0,00 | 4.331.250,00 |
| UMUM | 111.000.000,00 | 10.500.000,00 | 121.500.000,00 | 0,00 | 0,00 | 10.500.000,00 | 0,00 | 10.500.000,00 |

### 5.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan = (harga − nilai sisa) ÷ umur | Dilepas (harga / akumulasi) | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| armada lama mobil penumpang | 26.400.000.000 | 7.315.000.000,00 | 0 | 0 | (26.400.000.000 − 7.920.000.000) ÷ 96 = 192.500.000,00 | - | 0 | 26.400.000.000 | 7.507.500.000,00 | 0 |
| armada lama minibus dan van | 22.800.000.000 | 5.852.000.000,00 | 0 | 0 | (22.800.000.000 − 6.840.000.000) ÷ 120 = 133.000.000,00 | - | 0 | 22.800.000.000 | 5.985.000.000,00 | 0 |
| armada lama bus pariwisata | 33.600.000.000 | 11.573.333.333,33 | 0 | 0 | (33.600.000.000 − 6.720.000.000) ÷ 144 = 186.666.666,67 | - | 0 | 33.600.000.000 | 11.760.000.000,00 | 0 |
| peralatan bengkel baru | 264.000.000 | 4.000.000,00 | 0 | 0 | (264.000.000 − 24.000.000) ÷ 60 = 4.000.000,00 | - | 0 | 264.000.000 | 8.000.000,00 | 0 |
| kendaraan pemasaran | 240.000.000 | 100.000.000,00 | 0 | 0 | 0 | 240.000.000 / 100.000.000,00 | 150.000.000 − (240.000.000 − 100.000.000,00) = 10.000.000,00 | 0 | 0,00 | 0 |
| peralatan kantor | 36.000.000 | 20.000.000,00 | 0 | 0 | (36.000.000 − 0) ÷ 36 = 1.000.000,00 | - | 0 | 36.000.000 | 21.000.000,00 | 0 |

Sewa: bunga = 735.214.502,19 × 0,01 = 7.352.145,02; liabilitas akhir = 735.214.502,19 + 7.352.145,02 − 25.000.000 = 717.566.647,21; penyusutan hak guna 21.117.069,51; aset hak guna akhir 717.980.363,18; porsi pokok = 25.000.000 − 7.352.145,02 = 17.647.854,98.

Biaya dibayar di muka: amortisasi saldo pembuka = min(6.000.000 ÷ 2; sisa 0) = 0; amortisasi pembayaran baru = 2.000.000; saldo akhir = 20.000.000 + 0 − 2.000.000 = 18.000.000.

Penyusutan per tujuan: PABRIK 537.283.736,17 (ke pool 3), JUAL 0,00, UMUM 1.000.000,00.

### 5.9 Pool, utilisasi, faktor serap, alokasi, upah awak, beban pokok (K-29..K-37)
Asuransi armada = (127,008 × 6.000.000 + 60,344907 × 9.000.000 + 23,601667 × 24.000.000) ÷ 12 × 1,01507412 = 158.317.064,30.

Bagian mengikuti kegiatan (K-29a): pemeliharaan pool 5.000 × 5.889,444593 × 1,01507412 = 29.891.113,94; utilitas pool 0 × 5.889,444593 × 1,01507412 = 0,00; jumlah 29.891.113,94.

Utilisasi armada (K-31) = unit-hari terpakai (2.986,2756 + 1.432,165688 + 538,118 = 4.956,559288) ÷ unit-hari siap 5.889,444593 = 0,841600462. Faktor serap = min(1; 0,841600462 ÷ 0,84) = 1.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | mobil penumpang | minibus dan van | bus pariwisata |
|---|---|---|---|---|---|---|---|---|
| sdm tidak langsung | 40.332.600,00 | 8.066.520,00 | 32.266.080,00 | 32.266.080,00 | 0,00 | 12.261.564,96 | 13.928.345,58 | 14.142.689,47 |
| staf armada | 96.168.240,00 | 0,00 | 96.168.240,00 | 96.168.240,00 | 0,00 | 29.236.228,80 | 33.210.466,97 | 33.721.544,23 |
| penyusutan armada | 537.283.736,17 | 0,00 | 537.283.736,17 | 537.283.736,17 | 0,00 | 336.014.817,53 | 143.134.171,11 | 58.134.747,53 |
| asuransi armada | 158.317.064,30 | 0,00 | 158.317.064,30 | 158.317.064,30 | 0,00 | 99.010.775,67 | 42.176.191,55 | 17.130.097,08 |
| izin dan uji berkala | 30.452.223,60 | 0,00 | 30.452.223,60 | 30.452.223,60 | 0,00 | 19.044.682,85 | 8.112.573,47 | 3.294.967,28 |
| pemeliharaan pool | 40.602.964,80 | 16.241.185,92 | 24.361.778,88 | 24.361.778,88 | 0,00 | 25.392.910,47 | 10.816.764,63 | 4.393.289,71 |
| telematika | 12.180.889,44 | 0,00 | 12.180.889,44 | 12.180.889,44 | 0,00 | 7.617.873,14 | 3.245.029,39 | 1.317.986,91 |
| utilitas pool | 15.226.111,80 | 7.613.055,90 | 7.613.055,90 | 7.613.055,90 | 0,00 | 9.522.341,43 | 4.056.286,73 | 1.647.483,64 |
| rumah tangga pool | 8.120.592,96 | 0,00 | 8.120.592,96 | 8.120.592,96 | 0,00 | 2.468.751,78 | 2.804.342,52 | 2.847.498,66 |
| **Jumlah** | 938.684.423,07 | 31.920.761,82 | 906.763.661,25 | 906.763.661,25 | 0,00 | 540.569.946,62 | 261.484.171,95 | 136.630.304,50 |

Alokasi memakai porsi orang-hari siap (30,401127% / 34,533716% / 35,065157%) untuk pool 1, 2, 9 dan porsi unit-hari siap (62,539548% / 26,640332% / 10,82012%) untuk pool 3–8. **Beban kapasitas menganggur = 0,00**.

| Kelas | Upah awak = SDM LANGSUNG × porsi kebutuhan awak | Overhead alokasi | Overhead mengikuti kegiatan | Overhead per kelas | BBM | Ban dan pelumas | Servis | Kerusakan | Uang jalan + rute + penanganan | Pihak ketiga | Amortisasi perawatan besar | Penyusutan unit baru | Beban pokok per kelas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| mobil penumpang | 869.273.851,25 × 38,1024 ÷ 133,581659 = 247.948.858,95 | 540.569.946,62 | 29.891.113,94 × 3.683,232 ÷ 5.889,444593 = 18.693.767,41 | 559.263.714,03 | 100.455.205,44 | 17.778.377,41 | 56.632.446,05 | 18.000.000 | 27.557.191,61 | 0,00 | 3.000.000,00 | 96.363.636,36 | 1.126.999.429,84 |
| minibus dan van | 869.273.851,25 × 48,275926 ÷ 133,581659 = 314.152.408,98 | 261.484.171,95 | 29.891.113,94 × 1.568,967593 ÷ 5.889,444593 = 7.963.091,99 | 269.447.263,94 | 154.707.299,50 | 21.571.186,91 | 51.316.734,82 | 12.000.000 | 64.970.745,05 | 74.079.408,33 | 7.200.000,00 | 12.500.000,00 | 981.945.047,54 |
| bus pariwisata | 869.273.851,25 × 47,203333 ÷ 133,581659 = 307.172.583,32 | 136.630.304,50 | 29.891.113,94 × 637,245 ÷ 5.889,444593 = 3.234.254,54 | 139.864.559,04 | 311.854.569,85 | 31.862.595,01 | 66.427.450,11 | 0 | 149.408.185,19 | 99.127.000,00 | 20.000.000,00 | 0,00 | 1.125.716.942,52 |

**Beban pokok penjualan = 1.126.999.429,84 + 981.945.047,54 + 1.125.716.942,52 + menganggur 0,00 = 3.234.661.419,90**.

### 5.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)
- Pengiriman (K-40) = 818,695158 × 10.000 = 8.186.951,58; komisi (K-41) = 439.326.929,17 × 3% + 1.960.724.867,50 × 2% = 52.394.305,23; promosi = 30.000.000 × 1,01507412 = 30.452.223,60; listing 5.000.000; beban penjualan khusus engine 11.500.000.
- Cadangan kerugian piutang akhir 10.777.334,61 − awal 11.684.328,26 = beban -906.993,65.
- **Beban penjualan** = 8.186.951,58 + 52.394.305,23 + 30.452.223,60 + 5.000.000 + SDM JUAL 66.115.665,00 + penyusutan JUAL 0,00 + kerugian piutang -906.993,65 + khusus engine 11.500.000 = **172.742.151,76**.
- Beban umum tunai = jumlah dasar 61.000.000 × 1,01507412 = 61.919.521,32. **Beban umum** = 61.919.521,32 + SDM UMUM 160.160.400,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 12.000.000 + amortisasi dibayar di muka 2.000.000 + biaya bersama 5.000.000 = **242.079.921,32**.
- **Lain-lain** = laba pelepasan register 10.000.000,00 + lain-lain 0 − provisi 3.000.000 + klaim pulih 16.800.000,00 + laba (rugi) pelepasan unit kelolaan 0,00 = **23.800.000,00**.
- **Laba usaha** = 3.903.165.755,86 − 3.234.661.419,90 − 172.742.151,76 − 242.079.921,32 + 23.800.000,00 = **277.482.262,88**.
- Penyusutan total (K-101) = register 517.166.666,67 + hak guna 21.117.069,51 + perawatan besar 30.200.000,00 + unit baru 108.863.636,36 = 677.347.372,54; EBITDA = 954.829.635,41.
- Beban keuangan = bunga kredit investasi 10.300.000.000 × 10% ÷ 12 = 85.833.333,33 + bunga rekening koran 634.107.700,38 × 12% ÷ 12 = 6.341.077,00 + bunga sewa 7.352.145,02 − pendapatan bunga 1.500.000 = **98.026.555,36**.
- **Laba sebelum pajak** = 277.482.262,88 − 98.026.555,36 = **179.455.707,52**.
- PPh (K-83): penghasilan kena pajak kumulatif = laba sebelum pajak kumulatif 269.974.119,34 + koreksi kumulatif 15.000.000 − rugi fiskal awal 60.000.000 = 224.974.119,34; PPh tahun berjalan = max(0; itu) × 22% = 49.494.306,26; beban pajak kini bulan ini = 49.494.306,26 − 8.914.050,60 = **40.580.255,65**.
- Pajak tangguhan (K-85): beban = saldo bulan lalu 2.000.000 − saldo bulan ini -3.000.000 = 5.000.000.
- **Laba bersih** = 179.455.707,52 − 40.580.255,65 − 5.000.000 = **133.875.451,86**. Penghasilan komprehensif lain -15.000.000; laba komprehensif 118.875.451,86.

### 5.11 PPN (K-80..K-82) dan utang PPh (K-84)
- PPN keluaran = (774.544.180,03 × 100% + 439.326.929,17 × 100% + 1.960.724.867,50 × 100% + 728.569.779,17 × 90%) × 11% = 421.333.965,57.
- Overhead tunai engine (K-66) = pool 4–9 termasuk bagian bertarif 294.790.960,83 + servis 174.376.630,98 + rute 21.640.079,25 + penanganan 41.584.622,68 + pihak ketiga 173.206.408,33 + kerusakan 30.000.000 = 735.598.702,08. Uang jalan dan tol 178.711.419,92 tidak termasuk (tunai lewat kasbon, K-24).
- Dasar pembelian non-bahan = beban umum tunai 61.919.521,32 + overhead tunai engine 735.598.702,08 + pengiriman 8.186.951,58 + promosi 30.452.223,60 + listing 5.000.000 + khusus engine 11.500.000 = 852.657.398,58.
- PPN masukan = (input 625.560.851,72 + non-bahan 852.657.398,58 + capex register 0 + perawatan besar 0 + pembelian unit 0) × 11% × 90% = 146.343.606,78.
- Setoran = saldo kurang bayar bulan lalu = 60.285.900,04. **Saldo PPN** = 60.285.900,04 + 421.333.965,57 − 146.343.606,78 − 60.285.900,04 = **274.990.358,79** (kurang bayar).
- **Utang PPh** = -26.085.949,40 + 40.580.255,65 − PPh 25 30.000.000 − PPh 29 25.000.000 = **-40.505.693,74** (**lebih bayar**, tetap di liabilitas modal kerja sebagai angka negatif, K-84 dan K-96).

### 5.12 Modal kerja (K-90..K-96)
- Piutang: kontrak korporat 774.544.180,03 × (1 + 100% × 11%) × 30 ÷ 31 = 832.010.361,12; sewa harian 439.326.929,17 × (1 + 100% × 11%) × 2 ÷ 31 = 31.461.476,86; sewa dengan sopir 1.960.724.867,50 × (1 + 100% × 11%) × 7 ÷ 31 = 491.446.200,66; shuttle karyawan 728.569.779,17 × (1 + 90% × 11%) × 30 ÷ 31 = 774.869.213,52; jumlah 2.129.787.252,17; cadangan 10.777.334,61.
- Utang usaha = 625.560.851,72 × (1 + 11% × 90%) × 14 ÷ 31 = 310.479.976,28. Utang lain-lain = 852.657.398,58 × 1,099 × 20 ÷ 31 = 604.561.600,67. Akrual = (61.919.521,32 + 735.598.702,08) × 5 ÷ 31 = 128.631.971,52.
- Liabilitas imbalan kerja = 394.000.000 + 12.000.000 − 0 + 15.000.000 = 421.000.000. Provisi = 63.000.000 + 3.000.000 − 5.000.000 = 61.000.000.
- **Aset modal kerja** = piutang 2.129.787.252,17 − cadangan 10.777.334,61 + persediaan 153.065.571,49 + kasbon 17.294.653,54 + piutang klaim 10.838.709,68 + uang muka pemasok 15.000.000 + dibayar di muka 18.000.000 = **2.333.208.852,26**.
- **Liabilitas modal kerja** = utang usaha 310.479.976,28 + utang lain 604.561.600,67 + uang muka pelanggan 16.000.000 + akrual 128.631.971,52 + THR 0,00 + gaji 165.368.879,23 + BPJS 28.931.840,32 + bonus 46.068.750,00 + imbalan kerja 421.000.000 + utang PPh -40.505.693,74 + saldo PPN 274.990.358,79 + provisi 61.000.000 = **2.016.527.683,07**.

### 5.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 133.875.451,86 + penyusutan 677.347.372,54 + beban pajak tangguhan 5.000.000 − laba pelepasan register 10.000.000,00 − laba (rugi) pelepasan unit 0,00 − kenaikan aset modal kerja (2.333.208.852,26 − 2.534.727.506,23) + kenaikan liabilitas modal kerja (2.016.527.683,07 − 2.591.826.405,42) − pengukuran kembali nonkas 15.000.000 = **417.442.756,02**.
- **Investasi** = hasil pelepasan register 150.000.000 + hasil pelepasan unit 0 − capex 0 − perawatan besar 0 − pembelian unit 0 = **150.000.000**.
- **Pendanaan sebelum rekening koran** = pencairan 0 − angsuran 125.000.000 − pokok sewa 17.647.854,98 + setoran modal 0 − dividen 600.000.000 = **-742.647.854,98**.
- Kas sebelum rekening koran = 1.000.000.000,00 + 417.442.756,02 + 150.000.000 + -742.647.854,98 = 824.794.901,05; di bawah kas minimum 1.000.000.000: kekurangan 175.205.098,95, sisa plafon 1.200.000.000 − 634.107.700,38 = 565.892.299,62; ditarik 175.205.098,95. Saldo rekening koran akhir 809.312.799,34.
- **Pendanaan** = -567.442.756,02; arus kas bersih = 0,00; **kas akhir = 1.000.000.000,00**. Uji kas metode langsung: penerimaan 4.840.122.504,34 − pengeluaran 4.840.122.504,34 memberi kas akhir 1.000.000.000,00 (selisih 0,00).

### 5.14 Neraca (K-102)
- **Jumlah aset** = kas 1.000.000.000,00 + aset modal kerja 2.333.208.852,26 + aset tetap register (83.100.000.000 − 25.281.500.000,00) + AdP 0 + hak guna 717.980.363,18 + aset kelolaan engine 6.154.272.727,27 + pajak tangguhan -3.000.000 = **68.020.961.942,71**.
- **Jumlah liabilitas** = liabilitas modal kerja 2.016.527.683,07 + kredit investasi 10.175.000.000 + rekening koran 809.312.799,34 + liabilitas sewa 717.566.647,21 = **13.718.407.129,62**.
- **Ekuitas** = modal 41.500.000.000 + saldo laba (13.283.679.361,22 + 133.875.451,86 − 600.000.000 = 12.817.554.813,09) + akumulasi OCI -15.000.000 = **54.302.554.813,09**. Aset − liabilitas − ekuitas = 0,00.

## 6. Ringkasan pos laporan (sama dengan `kunci.csv`, dibulatkan)

| Pos | Label | Januari | Februari | Maret |
|---|---|---|---|---|
| L1.13.PPH_YTD | PPh badan tahun berjalan | 30.556.197 | 8.914.051 | 49.494.306 |
| L1.13.PPH | Beban PPh badan bulan ini | 30.556.197 | -21.642.147 | 40.580.256 |
| L1.13.PAJAK_TANGGUHAN | Beban (manfaat) pajak tangguhan | 4.000.000 | 4.000.000 | 5.000.000 |
| L1.13.UTANG_PPH | Utang (lebih bayar) PPh badan | 25.556.197 | -26.085.949 | -40.505.694 |
| L1.13.PPH_FINAL | Beban PPh final | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | Utang (dibayar di muka) PPh final | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | PPN keluaran | 416.417.396 | 391.038.939 | 421.333.966 |
| L1.13.DASAR_BELI_LAIN | Pembelian non-bahan kena PPN | 851.038.051 | 832.686.484 | 852.657.399 |
| L1.13.PPN_MASUKAN | PPN masukan | 488.009.756 | 259.160.679 | 146.343.607 |
| L1.13.SETOR_PPN | Setoran PPN | 120.000.000 | 0 | 60.285.900 |
| L1.13.SALDO_PPN | Saldo PPN kurang (lebih) bayar | -71.592.360 | 60.285.900 | 274.990.359 |
| L1.13.OCI_UKUR_ULANG | OCI pengukuran kembali imbalan kerja | 0 | 0 | -15.000.000 |
| L1.13.OCI_LINDUNG | OCI lindung nilai arus kas | 0 | 0 | 0 |
| L1.13.OCI | Penghasilan komprehensif lain | 0 | 0 | -15.000.000 |
| L1.13.AKUM_OCI | Akumulasi penghasilan komprehensif lain | 0 | 0 | -15.000.000 |
| L1.13.MODAL | Modal disetor | 40.000.000.000 | 41.500.000.000 | 41.500.000.000 |
| L1.13.SALDO_LABA | Saldo laba | 13.369.410.608 | 13.283.679.361 | 12.817.554.813 |
| L1.15.PENDAPATAN | Pendapatan bersih | 3.858.869.090 | 3.627.342.394 | 3.903.165.756 |
| L1.15.HPP | Beban pokok penjualan | 3.183.986.144 | 3.108.571.698 | 3.234.661.420 |
| L1.15.LABA_KOTOR | Laba kotor | 674.882.946 | 518.770.696 | 668.504.336 |
| L1.15.BEBAN_JUAL | Beban penjualan | 173.086.740 | 164.205.560 | 172.742.152 |
| L1.15.BEBAN_UMUM | Beban umum dan administrasi | 244.404.400 | 244.771.864 | 242.079.921 |
| L1.15.LAIN | Pendapatan (beban) lain-lain | 15.000.000 | -116.000.000 | 23.800.000 |
| L1.15.EBIT | Laba usaha | 272.391.806 | -6.206.727 | 277.482.263 |
| L1.15.PENY_TOTAL | Penyusutan | 653.566.667 | 686.547.373 | 677.347.373 |
| L1.15.EBITDA | Laba usaha sebelum penyusutan (EBITDA) | 925.958.472 | 680.340.645 | 954.829.635 |
| L1.15.KEUANGAN | Beban keuangan bersih | 78.500.000 | 97.166.667 | 98.026.555 |
| L1.15.LSP | Laba sebelum pajak | 193.891.806 | -103.373.394 | 179.455.708 |
| L1.15.LABA_BERSIH | Laba bersih | 159.335.608 | -85.731.247 | 133.875.452 |
| L1.15.LABA_KOMPREHENSIF | Laba komprehensif | 159.335.608 | -85.731.247 | 118.875.452 |
| L1.15.KAS | Kas dan setara kas | 709.573.776 | 1.000.000.000 | 1.000.000.000 |
| L1.15.MK_ASET | Aset modal kerja | 2.300.129.015 | 2.534.727.506 | 2.333.208.852 |
| L1.15.MK_LIAB | Liabilitas modal kerja | 2.794.725.515 | 2.591.826.405 | 2.016.527.683 |
| L1.15.TOTAL_ASET | Jumlah aset | 67.764.136.124 | 69.044.827.969 | 68.020.961.943 |
| L1.15.TOTAL_LIAB | Jumlah liabilitas | 14.394.725.515 | 14.261.148.608 | 13.718.407.130 |
| L1.15.EKUITAS | Ekuitas | 53.369.410.608 | 54.783.679.361 | 54.302.554.813 |
| L1.15.AK_OPERASI | Arus kas operasi | 589.573.776 | 281.318.524 | 417.442.756 |
| L1.15.AK_INVESTASI | Arus kas investasi | -3.480.000.000 | -800.000.000 | 150.000.000 |
| L1.15.AK_PENDANAAN_DASAR | Arus kas pendanaan sebelum rekening koran | 1.400.000.000 | 1.375.000.000 | -742.647.855 |
| L1.15.AK_PENDANAAN | Arus kas pendanaan | 2.100.000.000 | 809.107.700 | -567.442.756 |
| L1.15.ARUS_KAS_BERSIH | Arus kas bersih | -790.426.224 | 290.426.224 | 0 |

## 7. Pemeriksaan identitas (semua harus nol)

| Identitas | Januari | Februari | Maret |
|---|---|---|---|
| aset - liabilitas - ekuitas | 0 | 0 | 0 |
| kas tidak langsung - kas langsung | 0 | 0 | 0 |
| mutasi saldo PPN | 0 | 0 | 0 |
| mutasi utang PPh | 0 | 0 | 0 |
| kas awal + arus kas bersih - kas akhir | 0 | 0 | 0 |
| mutasi unit armada mobil penumpang | 0 | 0 | 0 |
| mutasi nilai buku unit baru mobil penumpang | 0 | 0 | 0 |
| mutasi harga perolehan pembelian yang dimiliki mobil penumpang | 0 | 0 | 0 |
| penyusutan unit baru = hitungan per rombongan mobil penumpang | 0 | 0 | 0 |
| mutasi unit kelolaan mobil penumpang | 0 | 0 | 0 |
| mutasi perawatan besar mobil penumpang | 0 | 0 | 0 |
| laba lepas = hasil - nilai buku mobil penumpang | 0 | 0 | 0 |
| mutasi unit armada minibus dan van | 0 | 0 | 0 |
| mutasi nilai buku unit baru minibus dan van | 0 | 0 | 0 |
| mutasi harga perolehan pembelian yang dimiliki minibus dan van | 0 | 0 | 0 |
| penyusutan unit baru = hitungan per rombongan minibus dan van | 0 | 0 | 0 |
| mutasi unit kelolaan minibus dan van | 0 | 0 | 0 |
| mutasi perawatan besar minibus dan van | 0 | 0 | 0 |
| laba lepas = hasil - nilai buku minibus dan van | 0 | 0 | 0 |
| mutasi unit armada bus pariwisata | 0 | 0 | 0 |
| mutasi nilai buku unit baru bus pariwisata | 0 | 0 | 0 |
| mutasi harga perolehan pembelian yang dimiliki bus pariwisata | 0 | 0 | 0 |
| penyusutan unit baru = hitungan per rombongan bus pariwisata | 0 | 0 | 0 |
| mutasi unit kelolaan bus pariwisata | 0 | 0 | 0 |
| mutasi perawatan besar bus pariwisata | 0 | 0 | 0 |
| laba lepas = hasil - nilai buku bus pariwisata | 0 | 0 | 0 |
| mutasi stok bahan bakar | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata bahan bakar | 0 | 0 | 0 |
| target stok tercapai bahan bakar | 0 | 0 | 0 |
| nilai dipakai = beban per kelas bahan bakar | 0 | 0 | 0 |
| mutasi stok ban | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata ban | 0 | 0 | 0 |
| target stok tercapai ban | 0 | 0 | 0 |
| nilai dipakai = beban per kelas ban | 0 | 0 | 0 |
| mutasi stok pelumas | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata pelumas | 0 | 0 | 0 |
| target stok tercapai pelumas | 0 | 0 | 0 |
| nilai dipakai = beban per kelas pelumas | 0 | 0 | 0 |
| pool dasar - (alokasi + menganggur) | 0 | 0 | 0 |
| bagian bertarif - overhead mengikuti kegiatan | 0 | 0 | 0 |
| kontrol K-37: overhead kelas + menganggur - (pool + bertarif) | 0 | 0 | 0 |
| SDM langsung - upah awak kelas | 0 | 0 | 0 |
| volume = sendiri + pihak ketiga | 0 | 0 | 0 |

129 butir, semua nol dalam pecahan penuh. Selain itu, di `tulis.py`: `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`; jumlah semua baris `AKUN:` (tanpa `IDLE`) + saldo laba pembuka − dividen kumulatif = nol tiap bulan; `AKUN:UTANG_PPN` + `AKUN:PPN_MASUK` = −saldo PPN; `AKUN:UTANG_PPH` + `AKUN:PPH25` = −utang PPh.

## 8. Bukti syarat skenario (bagian P)

| Syarat | Bukti |
|---|---|
| 1 | Tiga bulan BP; 3 kelas, 4 jenis sewa, 3 input, 9 pool; hari libur 5 / 4 / 5. |
| 2 | Saldo awal unit 120 / 60 / 24. Pembelian: mobil penumpang 12 unit Januari, minibus dan van 2 unit Februari. Umur sampai dilepas: mobil penumpang ditentukan km (50 < 60); minibus dan van ditentukan umur (72 < 100); bus ditentukan umur (120 < 150). |
| 3 | Hari servis 1 / 2 / 2; hari libur tetap disewakan 4 / 2 / 3; cadangan 5% / 10% / 0%. Sopir per unit 0,3 / 0,8 / 2. |
| 4 | Porsi unit berbeda antarkelas, berjumlah 90% / 100% / 90%. Durasi dan hari menganggur tidak nol di kontrak korporat, sewa harian, sewa dengan sopir. Pihak ketiga 20% (minibus × shuttle, tarif 550.000) dan 10% (bus × sewa dengan sopir, tarif 2.800.000). |
| 5 | Tarif bulanan di 4 sel (tarif harian kosong), tarif harian di 5 sel. Tambahan tarif di 3 sel; jam lewat di mobil × sewa harian dan bus × sewa dengan sopir (sel yang 10% dilayani pihak ketiga). Potongan 5% dan klaim 1% di sel yang sama (mobil × kontrak korporat); klaim 0,5% di minibus × shuttle. |
| 6 | Porsi km ditanggung: kontrak korporat 30%, sewa harian 0 (satu-satunya nol), dua lainnya 100%. Porsi km kosong 5% / 8% / 12%. |
| 7 | Standar tidak nol untuk tiga input; selisih pemakaian bahan bakar 3% dan pelumas 2%; hari stok 5 / 30 / 20. Harga beli berbeda dari biaya per satuan awal dan harga bahan bakar serta pelumas berubah antarbulan. Jumlah dibeli positif di semua input dan bulan (terkecil 35,34876). |
| 8 | Tidak ada shift (K-11a). |
| 9 | Tarif pemeliharaan pool 5.000 di semua bulan; tarif utilitas pool 2.000 di Januari dan Februari, kosong di Maret. Porsi variabel diisi untuk pool 1, 6, 8 saja. |
| 10 | Faktor serap 1 / 0,961736 / 1; beban kapasitas menganggur Februari 34.681.667. |
| 11 | Jam awak harian di bus × sewa dengan sopir (2 jam) dan bus × shuttle (1 jam); premi awak di 4 sel; tarif jam harian 20.000. |
| 12 | Uang jalan, biaya rute, biaya penanganan, servis per km dan per unit, premi asuransi, hari kasbon tidak nol. Penumpang 16 di atas 14 kursi (minibus × shuttle) dan 32 serta 30 di bawah 40 kursi (bus), semuanya dengan biaya penanganan. |
| 13 | Kerusakan di tiga bulan (mobil Januari dan Maret, bus Februari, minibus Maret), porsi klaim pulih 60% / 50% / 80%, hari klaim 20. |
| 14 | Perawatan besar: saldo awal minibus 36 juta (sisa umur 2,5 bulan, sehingga Maret terpotong ke sisa saldo) dan bus 240 juta (sisa umur 16); pengeluaran baru mobil Januari 36 juta (interval 12) dan bus Februari 120 juta (interval 24). |
| 15 | Unit kelolaan awal mobil penumpang 10 unit, nilai buku 2,4 miliar, sisa umur 48. Dilepas 2 unit di Februari (unit kelolaan bulan lalu 22), harga jual 200 juta lawan nilai buku per unit 257.000.000: rugi 114.000.000. Kelas itu membeli 12 unit di Januari, sehingga di Februari cicilan saldo pembuka turun dari 50.000.000 ke 45.454.545 dan cicilan pembelian dari 56.000.000 ke 50.909.091. Bus pariwisata: isian dilepas 1 unit di Maret dengan harga jual 900 juta, unit kelolaan bulan lalu nol, hasilnya nol unit dan nol laba. |
| 16 | Inflasi 0,4% / 0,6% / 0,5%; kenaikan upah 5% di Januari. |
| 17 | Porsi biaya bersama engine 1. Blok K-17 kosong. Pengiriman dan komisi lapis umum diisi (sewa harian; komisi juga sewa dengan sopir). Beban penjualan khusus engine di sewa harian dan sewa dengan sopir. |
| 18 | Input L1.17 kosong. Neraca pembuka seimbang; biaya per satuan awal input 9.800 / 1.150.000 / 58.000. Unit lama di register bertujuan PABRIK; unit kelolaan engine tidak ada di register. |
| 19 | Saldo PPN: -71.592.360 / 60.285.900 / 274.990.359 (Januari **lebih bayar** karena PPN masukan atas pembelian 12 unit). Utang PPh: 25.556.197 / -26.085.949 / -40.505.694 (Februari dan Maret **lebih bayar**). Saldo pajak tangguhan Maret negatif (-3.000.000) dan mengurangi jumlah aset. Semuanya mengikuti K-82, K-84, K-85, K-95, K-96, K-102: saldo bertanda, tidak dipindah sisi. |

