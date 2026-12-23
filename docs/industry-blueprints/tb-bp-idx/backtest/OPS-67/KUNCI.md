# KUNCI OPS-67: skenario rekaan agen dan biro perjalanan (REKAAN)

Semua angka di berkas ini REKAAN. Dihitung tangan (skrip aritmetika penyusun, pecahan penuh) dari `KEBIJAKAN.md` OPS-67, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Tanda koma adalah desimal, titik pemisah ribuan. Unit, stok blok, dan jam boleh pecahan (K-01). NTB = nilai transaksi bruto.

## 1. Cerita bisnis

Sebuah agen dan biro perjalanan rekaan menjual lewat enam kanal. Empat kanal berperan **agen**: tiket pesawat dan hotel dijual atas nama maskapai dan hotel (pendapatan hanya komisi, insentif volume, dan biaya layanan), visa dan dokumen dijual sebagai perantara, dan pelanggan korporat berkredit memesan tiket dan hotel dengan 70% nilainya ditagihkan bulanan. Dua kanal berperan **prinsipal**: paket tur grup dan perjalanan ibadah dijual sebagai paket milik sendiri; biro membeli blok kursi dan kamar dari pemasok, menanggung biaya tur (akomodasi darat, transportasi, makan, pemandu, transfer), dan mengakui penjualan paket secara bruto saat berangkat.

Uang pelanggan kanal agen yang dibayar tunai menjadi dana titipan; untuk tiket pesawat dan korporat berkredit dana itu disimpan di rekening penampung (kas dibatasi), sedangkan hotel dan visa memakai rekening biasa. Jamaah perjalanan ibadah menabung bertahap; tabungannya (juga di rekening penampung) dipakai untuk separuh harga paket saat berangkat. Biro memberi promo dan poin kepada pengguna akhir, insentif kepada hotel mitra dan korporat, memungut pajak tiket atas nama pihak lain, dan menyimpan saldo dompet pelanggan.

Januari: pembelian perangkat layanan baru (siap Februari), rekening koran dilunasi, dan utilisasi layanan di bawah normal sehingga ada beban kapasitas menganggur. Februari: bulan pendek; promo visa dinaikkan menjadi 6% sehingga melebihi pendapatan kanal visa (batas pengurang mengikat dan pendapatan neto visa nol); deposit pemasok paket tur habis terpakai; bonus dibayar; sewa kantor layanan dimulai; saldo PPN menjadi lebih bayar. Maret: keberangkatan ibadah dan tur memuncak, utilisasi penuh, THR dan dividen dibayar, kredit investasi dicairkan, kendaraan pemasaran dilepas, dan saldo pajak tangguhan menjadi liabilitas.

## 2. Angka masukan dalam bahasa biasa

### Kalender (K-05) dan indeks (K-07)
| Bulan | Hari kalender | Libur dan hari tidak bekerja | Hari kerja | Inflasi bulan itu | Indeks inflasi | Kenaikan upah | Indeks upah |
|---|---|---|---|---|---|---|---|
| Januari | 31 | 5 | 26 | 0,4% | 1,004 | 5% | 1,05 |
| Februari | 28 | 4 | 24 | 0,6% | 1,010024 | 0% | 1,05 |
| Maret | 31 | 5 | 26 | 0,5% | 1,01507412 | 0% | 1,05 |

Semua input skenario (L1.17) kosong. Tidak ada valuta asing. Porsi penjualan internal kosong. Uang muka pelanggan dan pemasok lapis umum kosong.

### Kanal, peran, volume, harga (K-10, K-11)
| Kanal | Peran | Pelanggan menurut kontrak | Unit terjual Jan / Feb / Mar | Nilai transaksi per unit Jan / Feb / Mar | Porsi kredit | Porsi penampung | Porsi kena PPN |
|---|---|---|---|---|---|---|---|
| tiket pesawat | AGEN | PENGGUNA | 4.000 / 3.500 / 4.200 | 1.500.000 / 1.400.000 / 1.600.000 | kosong | 1 | 100% |
| hotel dan akomodasi darat | AGEN | MERCHANT | 2.500 / 2.200 / 2.800 | 900.000 / 900.000 / 900.000 | kosong | kosong | 100% |
| paket tur grup | PRINSIPAL | PENGGUNA | 300 / 360 / 420 | 9.000.000 / 9.000.000 / 9.000.000 | kosong | kosong | 100% |
| visa dan dokumen perjalanan | AGEN | PENGGUNA | 600 / 500 / 700 | 800.000 / 800.000 / 800.000 | kosong | kosong | 100% |
| perjalanan ibadah | PRINSIPAL | PENGGUNA | 100 / 80 / 150 | 30.000.000 / 30.000.000 / 30.000.000 | kosong | 1 | 50% |
| korporat berkredit | AGEN | MERCHANT | 1.200 / 1.100 / 1.300 | 2.000.000 / 2.000.000 / 2.000.000 | 70% | 1 | 100% |

### Pendapatan, pembatalan, poin, promo (K-12..K-15a)
| Kanal | Tingkat komisi | Insentif volume | Biaya layanan per unit | Tingkat pembatalan | Porsi komisi dibalik | Poin terbit / ditebus / kedaluwarsa | Liabilitas poin awal | Promo Jan / Feb / Mar | Insentif mitra | Beban penjualan khusus Jan / Feb / Mar |
|---|---|---|---|---|---|---|---|---|---|---|
| tiket pesawat | 2% | 0,5% | 25.000 | 4% | 50% | 0,5% / 20% / 5% | 40.000.000 | 1% / 1% / 1% | kosong | 5.000.000 / 0 / 5.000.000 |
| hotel dan akomodasi darat | 12% | 1% | kosong | 5% | 80% | kosong | 0 | 2% / 2% / 2% | 1,5% | 8.000.000 / 8.000.000 / 8.000.000 |
| paket tur grup | 5% | kosong | kosong | 3% | kosong | 0,4% / 15% / 5% | 20.000.000 | 2% / 2% / 2% | 1% | 0 / 0 / 0 |
| visa dan dokumen perjalanan | 4% | kosong | kosong | kosong | kosong | kosong | 0 | 3% / 6% / 3% | kosong | 0 / 0 / 0 |
| perjalanan ibadah | kosong | kosong | kosong | 2% | kosong | kosong | 0 | kosong | kosong | 0 / 0 / 0 |
| korporat berkredit | 3% | 0,4% | 40.000 | 3% | 60% | kosong | 0 | kosong | 0,5% | 0 / 0 / 0 |

Tingkat komisi paket tur grup (5%) sengaja diisi walau kanal itu prinsipal: menurut bagian B nilainya harus diabaikan (komisi nol).

### Dana pelanggan dan tagihan (K-20..K-27a)
| Kanal | Hari kredit refund | Hari dana titipan | Hari utang pemasok | Setoran jamaah Jan / Feb / Mar | Porsi dana jamaah | Hari bayar sebelum berangkat | Dompet: porsi / hari | Pungutan: persen / hari ditahan | Hari piutang | Cadangan kerugian |
|---|---|---|---|---|---|---|---|---|---|---|
| tiket pesawat | 20 | 3 | 15 | 0 / 0 / 0 | kosong | kosong | 10% / 10 | 10% / 15 | kosong | kosong |
| hotel dan akomodasi darat | 14 | 7 | 10 | 0 / 0 / 0 | kosong | kosong | 5% / 7 | kosong | kosong | kosong |
| paket tur grup | kosong | kosong | kosong | 0 / 0 / 0 | kosong | 20 | kosong | kosong | kosong | kosong |
| visa dan dokumen perjalanan | 10 | 5 | 10 | 0 / 0 / 0 | kosong | kosong | kosong | kosong | kosong | kosong |
| perjalanan ibadah | kosong | kosong | kosong | 800.000.000 / 900.000.000 / 1.000.000.000 | 50% | 45 | kosong | kosong | kosong | kosong |
| korporat berkredit | 20 | 3 | 14 | 0 / 0 / 0 | kosong | kosong | kosong | kosong | 30 | 1% |

### Blok kuota, deposit, biaya langsung (K-28..K-29c)
| Kanal | Stok blok awal (unit) | Saldo Rp blok awal | Biaya per unit awal | Tarif net blok | Hari stok blok | Porsi hangus | Kuota (memo) | Deposit awal / dibayar | Porsi dilunasi deposit | Hari kasbon | Hari utang biaya |
|---|---|---|---|---|---|---|---|---|---|---|---|
| tiket pesawat | 50 | 70.000.000 | 1.400.000 | kosong | kosong | 10% | kosong | 0 / 0 | kosong | kosong | kosong |
| hotel dan akomodasi darat | 30 | 24.000.000 | 800.000 | kosong | kosong | kosong | kosong | 0 / 0 | kosong | kosong | kosong |
| paket tur grup | 150 | 435.000.000 | 2.900.000 | 3.000.000 | 15 | 2% | 500 | 300.000.000 / Februari 200.000.000 | 30% | 5 | 20 |
| visa dan dokumen perjalanan | 10 | 3.000.000 | 300.000 | kosong | kosong | kosong | kosong | 0 / 0 | kosong | kosong | kosong |
| perjalanan ibadah | 40 | 460.000.000 | 11.500.000 | 12.000.000 | 30 | 1% | 200 | 0 / 0 | kosong | 5 | 25 |
| korporat berkredit | 20 | 36.000.000 | 1.800.000 | kosong | kosong | 5% | kosong | 0 / 0 | kosong | kosong | kosong |

| Kanal | akomodasi dan hotel | transportasi darat | makan dan tiket masuk | pemandu dan tip | transfer dan perlengkapan | Jumlah biaya tur per unit | Pihak ketiga per unit | Biaya kartu | Kompensasi | Selisih tarif | Penipuan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| tiket pesawat | - | - | - | - | - | 0 | kosong | 1% | kosong | 0,2% | 0,1% |
| hotel dan akomodasi darat | 50.000 | - | - | - | - | 50.000 | kosong | 1% | 0,2% | kosong | kosong |
| paket tur grup | 1.200.000 | 600.000 | 700.000 | 200.000 | 100.000 | 2.800.000 | 100.000 | kosong | 0,3% | kosong | kosong |
| visa dan dokumen perjalanan | - | - | - | - | - | 0 | 40.000 | kosong | kosong | kosong | kosong |
| perjalanan ibadah | 5.000.000 | 1.500.000 | 2.000.000 | 500.000 | - | 9.000.000 | 2.500.000 | kosong | kosong | kosong | kosong |
| korporat berkredit | - | - | - | - | - | 0 | kosong | 1,2% | kosong | kosong | 0,05% |

Biaya tur dan pihak ketiga per unit pada harga Desember 2026 (diindeks inflasi). Biaya akomodasi 50.000 per unit di kanal hotel (agen) sengaja diisi: biaya tur kanal agen harus nol karena unit blok dipakai nol (K-29).

### Layanan staf dan pool (K-30..K-35)
| Kanal | Jam staf per unit | Jam sistem per unit | Luas ruang (m²) | Ongkos kirim per unit | Komisi dibayar (lapis umum) | Listing per bulan |
|---|---|---|---|---|---|---|
| tiket pesawat | 0,25 | 0,02 | 40 | kosong | kosong | kosong |
| hotel dan akomodasi darat | 0,3 | 0,03 | 30 | kosong | kosong | 10.000.000 |
| paket tur grup | 3 | 0,1 | 60 | kosong | 3% | kosong |
| visa dan dokumen perjalanan | 1 | 0,05 | 20 | 15.000 | kosong | kosong |
| perjalanan ibadah | 4 | 0,2 | 80 | kosong | 2% | kosong |
| korporat berkredit | 0,5 | 0,04 | 50 | kosong | kosong | kosong |

| No | Pool | Dasar per bulan (harga Des 2026) | Tarif kegiatan Jan / Feb / Mar | Porsi variabel | Basis alokasi |
|---|---|---|---|---|---|
| 1 | upah tidak langsung | dihitung | - | 30% | jam layanan |
| 2 | gaji staf layanan | dihitung | - | kosong | jam layanan |
| 3 | penyusutan ruang dan peralatan layanan | dihitung | - | kosong | luas ruang |
| 4 | sistem reservasi dan distribusi | 60.000.000 | 3.000 / 3.000 / 3.000 per unit | 50% | unit terjual |
| 5 | pusat layanan pelanggan | 40.000.000 | 8.000 / 8.000 / 0 per jam | 40% | jam layanan |
| 6 | biaya tetap gerbang pembayaran dan bank | 15.000.000 | - | kosong | unit terjual |
| 7 | pemeliharaan platform dan konten | 25.000.000 | - | kosong | jam sistem |
| 8 | asuransi dan jaminan usaha perjalanan | 10.000.000 | - | kosong | unit terjual |
| 9 | utilitas dan perawatan ruang layanan | 20.000.000 | - | kosong | luas ruang |

Tarif pusat layanan dikosongkan di Maret. Utilisasi kapasitas normal 85%. Porsi biaya bersama 1. Jam kerja per orang per hari 8; pemandu dan tenaga lepas harian 6 orang; tarif jam harian Rp 25.000 (harga Des 2026, diindeks upah).

### SDM (K-50..K-58)
| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Faktor THR | Faktor bonus | Utang THR awal | Utang bonus awal | Utang gaji awal | Utang BPJS awal |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 20 | 5.500.000 | 500.000 | 10% | 1 | 0,5 | 90.000.000 | 50.000.000 | 26.000.000 | 4.000.000 |
| TIDAK_LANGSUNG | 3 | 7.000.000 | 1.000.000 | 5% | 1 | 0,5 | 18.000.000 | 10.000.000 | 6.000.000 | 1.000.000 |
| STAF_PABRIK | 6 | 6.000.000 | 500.000 | 0% | 1 | 1 | 29.250.000 | 32.500.000 | 5.000.000 | 1.200.000 |
| JUAL | 6 | 6.000.000 | 500.000 | 0% | 1 | 1 | 29.250.000 | 32.500.000 | 6.000.000 | 1.500.000 |
| UMUM | 12 | 9.000.000 | 2.000.000 | 0% | 1 | 1 | 99.000.000 | 110.000.000 | 9.000.000 | 3.000.000 |

THR dibayar bulan 3, bonus bulan 2. BPJS: Kesehatan 4% (batas 12.000.000), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10.000.000). Hari gaji belum dibayar 5, hari BPJS belum disetor 10. Imbalan kerja Rp 12.000.000 per bulan; pesangon Februari Rp 30.000.000; kerugian pengukuran kembali Maret Rp 15.000.000. Saldo awal utang THR = orang × (pokok + tunjangan) × faktor × 9/12; utang bonus = orang × (pokok + tunjangan) × faktor × 10/12.

### Beban umum, aset register, sewa, pendanaan, pajak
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

Biaya bersama grup Rp 20.000.000 × porsi entitas 25%. Promosi dasar Rp 50.000.000. Hari akrual 5; hari utang bahan 14 (tidak berpengaruh, pembelian bahan nol); hari utang lain 20.

| Aset register | Tujuan | Umur (bulan) | Nilai sisa | Tanggal perolehan | Harga awal | Akumulasi awal | Catatan |
|---|---|---|---|---|---|---|---|
| renovasi ruang layanan | PABRIK | 96 | 0 | 2024-01 | 960.000.000 | 360.000.000 | - |
| perangkat layanan baru | PABRIK | 48 | 0 | - | 0 | 0 | capex Januari 120.000.000; capex Februari 72.000.000; siap Februari |
| kendaraan pemasaran | JUAL | 96 | 48.000.000 | 2023-01 | 240.000.000 | 96.000.000 | dilepas Maret seharga 150.000.000 |
| peralatan kantor | UMUM | 36 | 0 | 2025-07 | 36.000.000 | 18.000.000 | - |

Sewa `kantor layanan` (tujuan PABRIK, penyusutannya ke pool 3): mulai Februari, 36 bulan, Rp 30.000.000 per bulan di muka, diskonto 12% per tahun. Biaya dibayar di muka: saldo awal Rp 6.000.000 dengan sisa masa 2 bulan; pembayaran Januari Rp 24.000.000 masa manfaat 12 bulan. Provisi: beban 3.000.000 / 10.000.000 / 3.000.000; pemakaian Maret Rp 5.000.000.

Kredit investasi: saldo awal Rp 3.000.000.000, bunga 10%, pencairan Maret Rp 500.000.000, angsuran 50.000.000 / 50.000.000 / 50.000.000. Rekening koran: saldo awal Rp 500.000.000, bunga 12%, plafon Rp 1.500.000.000; kas minimum Rp 1.500.000.000. Dividen Maret Rp 1.500.000.000.

PPN 11%, porsi PPN masukan dapat dikreditkan 90%. PPh badan 22%; koreksi fiskal Rp 5.000.000 per bulan; rugi fiskal awal Rp 100.000.000; PPh 25 Rp 60.000.000 per bulan; pelunasan PPh 29 Maret Rp 25.000.000. Saldo pajak tangguhan neto akhir bulan 6.000.000 / 2.000.000 / -3.000.000 (pembuka 10.000.000). Pendapatan bunga Rp 2.000.000 per bulan; lain-lain Februari Rp 2.000.000.

### Saldo pembuka 31 Des 2026
| Saldo engine per kanal | tiket pesawat | hotel dan akomodasi darat | paket tur grup | visa dan dokumen perjalanan | perjalanan ibadah | korporat berkredit |
|---|---|---|---|---|---|---|
| Persediaan blok kuota | 70.000.000 | 24.000.000 | 435.000.000 | 3.000.000 | 460.000.000 | 36.000.000 |
| Deposit kepada pemasok | 0 | 0 | 300.000.000 | 0 | 0 | 0 |
| Piutang refund dari pemasok | 150.000.000 | 48.000.000 | 0 | 0 | 0 | 12.000.000 |
| Kasbon pemandu | 0 | 0 | 130.000.000 | 0 | 140.000.000 | 0 |
| Dana titipan pelanggan | 550.000.000 | 430.000.000 | 0 | 70.000.000 | 0 | 70.000.000 |
| Utang pemasok atas penjualan kredit | 0 | 0 | 0 | 0 | 0 | 700.000.000 |
| Utang biaya langsung (termasuk PPN) | 0 | 0 | 1.200.000.000 | 0 | 2.000.000.000 | 0 |
| Uang muka pelanggan engine | 0 | 0 | 1.700.000.000 | 0 | 4.300.000.000 | 0 |
| Dana jamaah | 0 | 0 | 0 | 0 | 4.000.000.000 | 0 |
| Utang pungutan | 280.000.000 | 0 | 0 | 0 | 0 | 0 |
| Liabilitas poin | 40.000.000 | 0 | 20.000.000 | 0 | 0 | 0 |
| Saldo dompet | 190.000.000 | 25.000.000 | 0 | 0 | 0 | 0 |
| Kas dibatasi = porsi penampung × (titipan − piutang refund + jamaah) | 400.000.000 | 0 | 0 | 0 | 4.000.000.000 | 58.000.000 |

| Pos | Rp |
|---|---|
| Kas | 16.000.000.000 |
| Piutang usaha (korporat berkredit) | 1.750.000.000 |
| Cadangan kerugian | -17.500.000 |
| Persediaan blok kuota | 1.028.000.000 |
| Deposit kepada pemasok | 300.000.000 |
| Piutang refund dari pemasok | 210.000.000 |
| Kasbon pemandu | 270.000.000 |
| Biaya dibayar di muka | 6.000.000 |
| Aset tetap register (harga − akumulasi) | 762.000.000 |
| Kas dibatasi di rekening penampung | 4.458.000.000 |
| Pajak tangguhan neto | 10.000.000 |
| **Jumlah aset** | 24.776.500.000 |
| Utang lain-lain | 300.000.000 |
| Akrual | 120.000.000 |
| Utang THR | 265.500.000 |
| Utang gaji | 52.000.000 |
| Utang BPJS | 10.700.000 |
| Utang bonus | 235.000.000 |
| Liabilitas imbalan kerja | 400.000.000 |
| Utang PPh badan | 25.000.000 |
| Saldo PPN (kurang bayar) | 120.000.000 |
| Provisi | 20.000.000 |
| Dana titipan pelanggan | 1.120.000.000 |
| Utang pemasok atas penjualan kredit | 700.000.000 |
| Utang biaya langsung (termasuk PPN) | 3.200.000.000 |
| Uang muka pelanggan engine | 6.000.000.000 |
| Dana jamaah | 4.000.000.000 |
| Utang pungutan | 280.000.000 |
| Liabilitas poin | 60.000.000 |
| Saldo dompet | 215.000.000 |
| Kredit investasi | 3.000.000.000 |
| Rekening koran | 500.000.000 |
| **Jumlah liabilitas** | 20.623.200.000 |
| Modal disetor | 3.000.000.000 |
| Saldo laba (penyeimbang) | 1.153.300.000 |

Aset modal kerja pembuka 3.546.500.000; liabilitas modal kerja pembuka 17.123.200.000. Neraca pembuka seimbang: 24.776.500.000 = 20.623.200.000 + 3.000.000.000 + 1.153.300.000.

## 3. Hitungan tangan Januari 2027 (2027-01, 31 hari, hari kerja 26, indeks inflasi 1,004, indeks upah 1,05)

### 3.1 Unit, NTB, pendapatan peran agen dan prinsipal, pembatalan (K-11..K-14)
| Kanal | NTB = unit × nilai per unit | Komisi = NTB agen × tingkat | Insentif volume | Biaya layanan = unit agen × tarif | Nilai refund = NTB × pembatalan | Komisi batal = refund agen × tingkat × porsi dibalik | Komisi neto | Penjualan paket | Refund paket prinsipal |
|---|---|---|---|---|---|---|---|---|---|
| tiket pesawat | 4.000 × 1.500.000 = 6.000.000.000 | 6.000.000.000 × 2% = 120.000.000,00 | 6.000.000.000 × 0,5% = 30.000.000,00 | 4.000 × 25.000 = 100.000.000 | 6.000.000.000 × 4% = 240.000.000,00 | 240.000.000,00 × 2% × 50% = 2.400.000,00 | 147.600.000,00 | 0 | 0,00 |
| hotel dan akomodasi darat | 2.500 × 900.000 = 2.250.000.000 | 2.250.000.000 × 12% = 270.000.000,00 | 2.250.000.000 × 1% = 22.500.000,00 | 0 | 2.250.000.000 × 5% = 112.500.000,00 | 112.500.000,00 × 12% × 80% = 10.800.000,00 | 281.700.000,00 | 0 | 0,00 |
| paket tur grup | 300 × 9.000.000 = 2.700.000.000 | 0 | 0 | 0 | 2.700.000.000 × 3% = 81.000.000,00 | 0 | 0,00 | 2.700.000.000 | 81.000.000,00 |
| visa dan dokumen perjalanan | 600 × 800.000 = 480.000.000 | 480.000.000 × 4% = 19.200.000,00 | 0 | 0 | 0 | 0 | 19.200.000,00 | 0 | 0,00 |
| perjalanan ibadah | 100 × 30.000.000 = 3.000.000.000 | 0 | 0 | 0 | 3.000.000.000 × 2% = 60.000.000,00 | 0 | 0,00 | 3.000.000.000 | 60.000.000,00 |
| korporat berkredit | 1.200 × 2.000.000 = 2.400.000.000 | 2.400.000.000 × 3% = 72.000.000,00 | 2.400.000.000 × 0,4% = 9.600.000,00 | 1.200 × 40.000 = 48.000.000 | 2.400.000.000 × 3% = 72.000.000,00 | 72.000.000,00 × 3% × 60% = 1.296.000,00 | 80.304.000,00 | 0 | 0,00 |

### 3.2 Poin, promo, insentif mitra, pengurang pendapatan, pendapatan neto (K-15, K-15a, K-16)
| Kanal | Poin: awal + terbit − ditebus − kedaluwarsa = akhir | Promo | Insentif mitra | Imbalan ke pengguna akhir = promo + poin terbit | Imbalan ke pelanggan kontrak | Pendapatan sebelum imbalan | Pengurang = min(imbalan kontrak; max(0; sebelum)) | Beban promo = imbalan pengguna + mitra − pengurang | Pendapatan neto |
|---|---|---|---|---|---|---|---|---|---|
| tiket pesawat | 40.000.000,00 + 30.000.000,00 − 8.000.000,00 − 2.000.000,00 = 60.000.000,00 | 6.000.000.000 × 1% = 60.000.000,00 | 0 | 90.000.000,00 | PENGGUNA: 90.000.000,00 | 120.000.000,00 + 30.000.000,00 + 100.000.000 + 0 + 2.000.000,00 − 2.400.000,00 − 0,00 = 249.600.000,00 | min(90.000.000,00; 249.600.000,00) = 90.000.000,00 | 90.000.000,00 + 0,00 − 90.000.000,00 = 0,00 | 159.600.000,00 |
| hotel dan akomodasi darat | 0 | 2.250.000.000 × 2% = 45.000.000,00 | 2.250.000.000 × 1,5% = 33.750.000,00 | 45.000.000,00 | MERCHANT: 33.750.000,00 | 270.000.000,00 + 22.500.000,00 + 0 + 0 + 0,00 − 10.800.000,00 − 0,00 = 281.700.000,00 | min(33.750.000,00; 281.700.000,00) = 33.750.000,00 | 45.000.000,00 + 33.750.000,00 − 33.750.000,00 = 45.000.000,00 | 247.950.000,00 |
| paket tur grup | 20.000.000,00 + 10.800.000,00 − 3.000.000,00 − 1.000.000,00 = 26.800.000,00 | 2.700.000.000 × 2% = 54.000.000,00 | 2.700.000.000 × 1% = 27.000.000,00 | 64.800.000,00 | PENGGUNA: 64.800.000,00 | 0,00 + 0,00 + 0 + 2.700.000.000 + 1.000.000,00 − 0,00 − 81.000.000,00 = 2.620.000.000,00 | min(64.800.000,00; 2.620.000.000,00) = 64.800.000,00 | 64.800.000,00 + 27.000.000,00 − 64.800.000,00 = 27.000.000,00 | 2.555.200.000,00 |
| visa dan dokumen perjalanan | 0 | 480.000.000 × 3% = 14.400.000,00 | 0 | 14.400.000,00 | PENGGUNA: 14.400.000,00 | 19.200.000,00 + 0,00 + 0 + 0 + 0,00 − 0,00 − 0,00 = 19.200.000,00 | min(14.400.000,00; 19.200.000,00) = 14.400.000,00 | 14.400.000,00 + 0,00 − 14.400.000,00 = 0,00 | 4.800.000,00 |
| perjalanan ibadah | 0 | 0 | 0 | 0,00 | PENGGUNA: 0,00 | 0,00 + 0,00 + 0 + 3.000.000.000 + 0,00 − 0,00 − 60.000.000,00 = 2.940.000.000,00 | min(0,00; 2.940.000.000,00) = 0,00 | 0,00 + 0,00 − 0,00 = 0,00 | 2.940.000.000,00 |
| korporat berkredit | 0 | 0 | 2.400.000.000 × 0,5% = 12.000.000,00 | 0,00 | MERCHANT: 12.000.000,00 | 72.000.000,00 + 9.600.000,00 + 48.000.000 + 0 + 0,00 − 1.296.000,00 − 0,00 = 128.304.000,00 | min(12.000.000,00; 128.304.000,00) = 12.000.000,00 | 0,00 + 12.000.000,00 − 12.000.000,00 = 0,00 | 116.304.000,00 |

**Pendapatan bersih** = Σ pendapatan neto = 159.600.000,00 + 247.950.000,00 + 2.555.200.000,00 + 4.800.000,00 + 2.940.000.000,00 + 116.304.000,00 = **6.023.854.000,00**. Beban promo engine = 72.000.000,00.

### 3.3 Tagihan, refund, dana titipan, utang pemasok, kas dibatasi (K-20..K-24)
| Kanal | Nilai ditagih = NTB − refund + layanan | Tagihan kredit = ditagih × porsi kredit | Penerimaan tunai = (NTB + layanan) × (1 − porsi kredit) | Refund dibayar = refund agen × (1 − porsi kredit) | Piutang refund = dibayar × hari ÷ hari kalender | Refund dikonfirmasi = awal + dibayar − akhir |
|---|---|---|---|---|---|---|
| tiket pesawat | 5.860.000.000,00 | 0,00 | 6.100.000.000,00 | 240.000.000,00 | 240.000.000,00 × 20 ÷ 31 = 154.838.709,68 | 150.000.000,00 + 240.000.000,00 − 154.838.709,68 = 235.161.290,32 |
| hotel dan akomodasi darat | 2.137.500.000,00 | 0,00 | 2.250.000.000,00 | 112.500.000,00 | 112.500.000,00 × 14 ÷ 31 = 50.806.451,61 | 48.000.000,00 + 112.500.000,00 − 50.806.451,61 = 109.693.548,39 |
| paket tur grup | 2.619.000.000,00 | 0,00 | 2.700.000.000,00 | 0,00 | 0 | 0,00 + 0,00 − 0,00 = 0,00 |
| visa dan dokumen perjalanan | 480.000.000,00 | 0,00 | 480.000.000,00 | 0,00 | 0,00 × 10 ÷ 31 = 0,00 | 0,00 + 0,00 − 0,00 = 0,00 |
| perjalanan ibadah | 2.940.000.000,00 | 0,00 | 3.000.000.000,00 | 0,00 | 0 | 0,00 + 0,00 − 0,00 = 0,00 |
| korporat berkredit | 2.376.000.000,00 | 1.663.200.000,00 | 734.400.000,00 | 21.600.000,00 | 21.600.000,00 × 20 ÷ 31 = 13.935.483,87 | 12.000.000,00 + 21.600.000,00 − 13.935.483,87 = 19.664.516,13 |

| Kanal agen | Dana diterima = NTB agen × (1 − porsi kredit) | Komisi dipotong = komisi neto × (1 − porsi kredit) | Target = (diterima − dipotong) × hari ÷ hari kalender | Setoran = awal + diterima − dikonfirmasi − dipotong − target | Dana titipan akhir | Utang pemasok: awal + baru − setoran = akhir |
|---|---|---|---|---|---|---|
| tiket pesawat | 6.000.000.000,00 | 147.600.000,00 | 5.852.400.000,00 × 3 ÷ 31 = 566.361.290,32 | 550.000.000,00 + 6.000.000.000,00 − 235.161.290,32 − 147.600.000,00 − 566.361.290,32 = 5.600.877.419,35 | 566.361.290,32 | 0,00 + 0 − 0,00 = 0,00 |
| hotel dan akomodasi darat | 2.250.000.000,00 | 281.700.000,00 | 1.968.300.000,00 × 7 ÷ 31 = 444.454.838,71 | 430.000.000,00 + 2.250.000.000,00 − 109.693.548,39 − 281.700.000,00 − 444.454.838,71 = 1.844.151.612,90 | 444.454.838,71 | 0,00 + 0 − 0,00 = 0,00 |
| visa dan dokumen perjalanan | 480.000.000,00 | 19.200.000,00 | 460.800.000,00 × 5 ÷ 31 = 74.322.580,65 | 70.000.000,00 + 480.000.000,00 − 0,00 − 19.200.000,00 − 74.322.580,65 = 456.477.419,35 | 74.322.580,65 | 0,00 + 0 − 0,00 = 0,00 |
| korporat berkredit | 720.000.000,00 | 24.091.200,00 | 695.908.800,00 × 3 ÷ 31 = 67.346.012,90 | 70.000.000,00 + 720.000.000,00 − 19.664.516,13 − 24.091.200,00 − 67.346.012,90 = 678.898.270,97 | 67.346.012,90 | baru (2.400.000.000 − 72.000.000,00 − 80.304.000,00) × 70% = 1.573.387.200,00; setoran 700.000.000,00 + 1.573.387.200,00 − 1.573.387.200,00 × 14 ÷ 31 = 1.562.825.238,71; akhir 710.561.961,29 |

| Kanal | Kas dibatasi: awal + porsi × (diterima − setoran − dipotong − refund dibayar + setoran jamaah − jamaah dipakai) = akhir |
|---|---|
| tiket pesawat | 400.000.000,00 + 1 × (6.000.000.000,00 − 5.600.877.419,35 − 147.600.000,00 − 240.000.000,00 + 0 − 0,00) = 411.522.580,65 |
| perjalanan ibadah | 4.000.000.000,00 + 1 × (0,00 − 0,00 − 0,00 − 0,00 + 800.000.000 − 1.500.000.000,00) = 3.300.000.000,00 |
| korporat berkredit | 58.000.000,00 + 1 × (720.000.000,00 − 678.898.270,97 − 24.091.200,00 − 21.600.000,00 + 0 − 0,00) = 53.410.529,03 |

Kas dibatasi semua kanal = 3.764.933.109,68 (kanal tanpa porsi penampung nol).

### 3.4 Dana jamaah, uang muka pelanggan engine, dompet, pungutan (K-25..K-27a)
- Dana jamaah (perjalanan ibadah): dipakai = min(4.000.000.000,00 + 800.000.000; 3.000.000.000 × 50% = 1.500.000.000,00) = 1.500.000.000,00; saldo akhir = 4.000.000.000,00 + 800.000.000 − 1.500.000.000,00 = 3.300.000.000,00.
- Uang muka pelanggan engine = NTB prinsipal bulan berikut × hari ÷ hari kalender bulan ini: paket tur grup 3.240.000.000 × 20 ÷ 31 = 2.090.322.580,65; perjalanan ibadah 2.400.000.000 × 45 ÷ 31 = 3.483.870.967,74.
- Saldo dompet = NTB × porsi × hari ÷ hari kalender: tiket pesawat 6.000.000.000 × 10% × 10 ÷ 31 = 193.548.387,10; hotel dan akomodasi darat 2.250.000.000 × 5% × 7 ÷ 31 = 25.403.225,81.
- Pungutan (tiket pesawat): dipungut = 6.000.000.000 × 10% = 600.000.000,00; setoran = 280.000.000,00 + 600.000.000,00 − 600.000.000,00 × 15 ÷ 31 = 589.677.419,35; utang akhir 290.322.580,65.

### 3.5 Blok kuota, harga rata-rata, deposit (K-28, K-28a, K-28b)
| Kanal | Dipakai = unit prinsipal × (1 − pembatalan) | Hangus = stok awal × porsi | Target = dipakai bulan berikut × hari ÷ hari kalender | Beli = max(0; dipakai + hangus + target − stok awal) | Stok akhir | Harga rata-rata = (saldo awal + beli × tarif net) ÷ (stok awal + beli) | Beban pokok blok | Rugi hangus | Saldo Rp akhir |
|---|---|---|---|---|---|---|---|---|---|
| tiket pesawat | 0 | 50 × 10% = 5 | 0 | max(0; 0 + 5 + 0 − 50) = 0 | 45 | (70.000.000,00 + 0 × 0) ÷ (50 + 0) = 1.400.000 | 0,00 | 7.000.000,00 | 70.000.000,00 + 0,00 − 0,00 − 7.000.000,00 = 63.000.000,00 |
| hotel dan akomodasi darat | 0 | 30 × kosong = 0 | 0 | max(0; 0 + 0 + 0 − 30) = 0 | 30 | (24.000.000,00 + 0 × 0) ÷ (30 + 0) = 800.000 | 0,00 | 0,00 | 24.000.000,00 + 0,00 − 0,00 − 0,00 = 24.000.000,00 |
| paket tur grup | 300 × 0,97 = 291 | 150 × 2% = 3 | 349,2 × 15 ÷ 31 = 168,967742 | max(0; 291 + 3 + 168,967742 − 150) = 312,967742 | 168,967742 | (435.000.000,00 + 312,967742 × 3.000.000) ÷ (150 + 312,967742) = 2.967.600,3344 | 863.571.697,32 | 8.902.801,00 | 435.000.000,00 + 938.903.225,81 − 863.571.697,32 − 8.902.801,00 = 501.428.727,48 |
| visa dan dokumen perjalanan | 0 | 10 × kosong = 0 | 0 | max(0; 0 + 0 + 0 − 10) = 0 | 10 | (3.000.000,00 + 0 × 0) ÷ (10 + 0) = 300.000 | 0,00 | 0,00 | 3.000.000,00 + 0,00 − 0,00 − 0,00 = 3.000.000,00 |
| perjalanan ibadah | 100 × 0,98 = 98 | 40 × 1% = 0,4 | 78,4 × 30 ÷ 31 = 75,870968 | max(0; 98 + 0,4 + 75,870968 − 40) = 134,270968 | 75,870968 | (460.000.000,00 + 134,270968 × 12.000.000) ÷ (40 + 134,270968) = 11.885.236,1913 | 1.164.753.146,75 | 4.754.094,48 | 460.000.000,00 + 1.611.251.612,90 − 1.164.753.146,75 − 4.754.094,48 = 901.744.371,68 |
| korporat berkredit | 0 | 20 × 5% = 1 | 0 | max(0; 0 + 1 + 0 − 20) = 0 | 19 | (36.000.000,00 + 0 × 0) ÷ (20 + 0) = 1.800.000 | 0,00 | 1.800.000,00 | 36.000.000,00 + 0,00 − 0,00 − 1.800.000,00 = 34.200.000,00 |

Deposit (paket tur grup): dipakai = min(300.000.000,00 + 0; 938.903.225,81 × 30%) = 281.670.967,74; saldo akhir 18.329.032,26. Persediaan blok (K-94) = 1.527.373.099,16.

### 3.6 Biaya tur, pihak ketiga, biaya pembayaran, kasbon, utang biaya langsung (K-29..K-29c)
| Kanal | Biaya tur = biaya per unit × dipakai × indeks | Pihak ketiga = unit × per unit × indeks | Biaya kartu = penerimaan tunai × persen | Kompensasi | Selisih tarif | Penipuan | Kasbon = tur × hari ÷ hari kalender | Utang biaya = (beli Rp − deposit dipakai + tur + pihak ketiga) × (1 + PPN × porsi) × hari ÷ hari kalender |
|---|---|---|---|---|---|---|---|---|
| tiket pesawat | 0 | 0 | 6.100.000.000,00 × 1% = 61.000.000,00 | 0,00 | 12.000.000,00 | 6.000.000,00 | 0 | 0 (hari kosong) |
| hotel dan akomodasi darat | 50.000 × 0 × 1,004 = 0,00 (agen: dipakai nol) | 0 | 2.250.000.000,00 × 1% = 22.500.000,00 | 4.500.000,00 | 0,00 | 0,00 | 0 | 0 (hari kosong) |
| paket tur grup | 2.800.000 × 291 × 1,004 = 818.059.200,00 | 300 × 100.000 × 1,004 = 30.120.000,00 | 0 | 8.100.000,00 | 0,00 | 0,00 | 818.059.200,00 × 5 ÷ 31 = 131.945.032,26 | (938.903.225,81 − 281.670.967,74 + 818.059.200,00 + 30.120.000,00) × 1,099 × 20 ÷ 31 = 1.067.385.285,43 |
| visa dan dokumen perjalanan | 0 | 600 × 40.000 × 1,004 = 24.096.000,00 | 0 | 0,00 | 0,00 | 0,00 | 0 | 0 (hari kosong) |
| perjalanan ibadah | 9.000.000 × 98 × 1,004 = 885.528.000,00 | 100 × 2.500.000 × 1,004 = 251.000.000,00 | 0 | 0,00 | 0,00 | 0,00 | 885.528.000,00 × 5 ÷ 31 = 142.827.096,77 | (1.611.251.612,90 − 0,00 + 885.528.000,00 + 251.000.000,00) × 1,099 × 25 ÷ 31 = 2.435.330.479,50 |
| korporat berkredit | 0 | 0 | 734.400.000,00 × 1,2% = 8.812.800,00 | 0,00 | 0,00 | 1.200.000,00 | 0 | 0 (hari kosong) |

Dasar PPN masukan engine = Σ (beli Rp + tur + pihak ketiga) = 4.558.958.038,71.

### 3.7 SDM per kelompok (K-50..K-58)
Upah pemandu harian (K-52) = 6 × 8 × 26 × 25.000 × 1,05 = 32.760.000,00.

| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | Upah harian | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = (gaji + harian) × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 6.300.000 | 20 × 6.300.000 × 1,1 = 138.600.000 | 32.760.000,00 | 10.500.000,00 | 5.250.000,00 | 5.040.000 + 4.662.000 + 680.400 + 378.000 + 2.520.000 = 13.280.400 | 200.390.400,00 | 171.360.000,00 × 5 ÷ 31 = 27.638.709,68 | 13.280.400 × 10 ÷ 31 = 4.284.000,00 |
| TIDAK_LANGSUNG | 8.400.000 | 3 × 8.400.000 × 1,05 = 26.460.000 | 0,00 | 2.100.000,00 | 1.050.000,00 | 1.008.000 + 932.400 + 136.080 + 75.600 + 504.000 = 2.656.080 | 32.266.080,00 | 26.460.000,00 × 5 ÷ 31 = 4.267.741,94 | 2.656.080 × 10 ÷ 31 = 856.800,00 |
| STAF_PABRIK | 6.825.000 | 6 × 6.825.000 × 1 = 40.950.000 | 0,00 | 3.412.500,00 | 3.412.500,00 | 1.638.000 + 1.515.150 + 221.130 + 122.850 + 819.000 = 4.316.130 | 52.091.130,00 | 40.950.000,00 × 5 ÷ 31 = 6.604.838,71 | 4.316.130 × 10 ÷ 31 = 1.392.300,00 |
| JUAL | 6.825.000 | 6 × 6.825.000 × 1 = 40.950.000 | 0,00 | 3.412.500,00 | 3.412.500,00 | 1.638.000 + 1.515.150 + 221.130 + 122.850 + 819.000 = 4.316.130 | 52.091.130,00 | 40.950.000,00 × 5 ÷ 31 = 6.604.838,71 | 4.316.130 × 10 ÷ 31 = 1.392.300,00 |
| UMUM | 11.550.000 | 12 × 11.550.000 × 1 = 138.600.000 | 0,00 | 11.550.000,00 | 11.550.000,00 | 5.544.000 + 5.128.200 + 748.440 + 415.800 + 2.400.000 = 14.236.440 | 175.936.440,00 | 138.600.000,00 × 5 ÷ 31 = 22.354.838,71 | 14.236.440 × 10 ÷ 31 = 4.592.400,00 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 90.000.000,00 | 10.500.000,00 | 0,00 | 100.500.000,00 | 50.000.000,00 | 5.250.000,00 | 0,00 | 55.250.000,00 |
| TIDAK_LANGSUNG | 18.000.000,00 | 2.100.000,00 | 0,00 | 20.100.000,00 | 10.000.000,00 | 1.050.000,00 | 0,00 | 11.050.000,00 |
| STAF_PABRIK | 29.250.000,00 | 3.412.500,00 | 0,00 | 32.662.500,00 | 32.500.000,00 | 3.412.500,00 | 0,00 | 35.912.500,00 |
| JUAL | 29.250.000,00 | 3.412.500,00 | 0,00 | 32.662.500,00 | 32.500.000,00 | 3.412.500,00 | 0,00 | 35.912.500,00 |
| UMUM | 99.000.000,00 | 11.550.000,00 | 0,00 | 110.550.000,00 | 110.000.000,00 | 11.550.000,00 | 0,00 | 121.550.000,00 |

### 3.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan = (harga − nilai sisa) ÷ umur | Dilepas (harga / akumulasi) | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| renovasi ruang layanan | 960.000.000 | 360.000.000,00 | 0 | 0 | (960.000.000 − 0) ÷ 96 = 10.000.000,00 | - | 0 | 960.000.000 | 370.000.000,00 | 0 |
| perangkat layanan baru | 0 | 0,00 | 120.000.000 | 0 | 0 | - | 0 | 0 | 0,00 | 120.000.000 |
| kendaraan pemasaran | 240.000.000 | 96.000.000,00 | 0 | 0 | (240.000.000 − 48.000.000) ÷ 96 = 2.000.000,00 | - | 0 | 240.000.000 | 98.000.000,00 | 0 |
| peralatan kantor | 36.000.000 | 18.000.000,00 | 0 | 0 | (36.000.000 − 0) ÷ 36 = 1.000.000,00 | - | 0 | 36.000.000 | 19.000.000,00 | 0 |

Sewa belum mulai: aset hak guna dan liabilitas sewa nol.

Biaya dibayar di muka: amortisasi saldo pembuka = min(6.000.000 ÷ 2; sisa 6.000.000) = 3.000.000; amortisasi pembayaran baru = 2.000.000; saldo akhir = 6.000.000 + 24.000.000 − 5.000.000 = 25.000.000.

Penyusutan per tujuan: PABRIK 10.000.000,00 (ke pool 3), JUAL 2.000.000,00, UMUM 1.000.000,00.

### 3.9 Jam layanan, pool, faktor serap, alokasi, biaya langsung (K-30..K-37)
Jam layanan = unit × jam per unit: tiket pesawat 4.000 × 0,25 = 1.000; hotel dan akomodasi darat 2.500 × 0,3 = 750; paket tur grup 300 × 3 = 900; visa dan dokumen perjalanan 600 × 1 = 600; perjalanan ibadah 100 × 4 = 400; korporat berkredit 1.200 × 0,5 = 600; jumlah 4.250. Jam sistem: tiket pesawat 80; hotel dan akomodasi darat 75; paket tur grup 30; visa dan dokumen perjalanan 30; perjalanan ibadah 20; korporat berkredit 48; jumlah 283. Unit terjual jumlah 8.700; luas jumlah 280.

Jam tersedia = (20 × 1 + 6) × 8 × 26 = 5.408. Utilisasi = 4.250 ÷ 5.408 = 0,785872781. Faktor serap = min(1; 0,785872781 ÷ 0,85) = 0,924556213. Kebutuhan staf (memo) = 4.250 ÷ (8 × 26) = 20,4327 orang.

Bagian mengikuti kegiatan (K-32a): sistem reservasi 3.000 × 8.700 × 1,004 = 26.204.400,00; pusat layanan 8.000 × 4.250 × 1,004 = 34.136.000,00.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | tiket pesawat | hotel dan akomodasi darat | paket tur grup | visa dan dokumen perjalanan | perjalanan ibadah | korporat berkredit |
|---|---|---|---|---|---|---|---|---|---|---|---|
| upah tidak langsung | 32.266.080,00 | 9.679.824,00 | 22.586.256,00 | 20.882.263,31 | 1.703.992,69 | 7.191.079,37 | 5.393.309,53 | 6.471.971,43 | 4.314.647,62 | 2.876.431,75 | 4.314.647,62 |
| gaji staf layanan | 52.091.130,00 | 0,00 | 52.091.130,00 | 48.161.177,88 | 3.929.952,12 | 11.332.041,86 | 8.499.031,39 | 10.198.837,67 | 6.799.225,11 | 4.532.816,74 | 6.799.225,11 |
| penyusutan ruang dan peralatan layanan | 10.000.000,00 | 0,00 | 10.000.000,00 | 9.245.562,13 | 754.437,87 | 1.320.794,59 | 990.595,94 | 1.981.191,89 | 660.397,30 | 2.641.589,18 | 1.650.993,24 |
| sistem reservasi dan distribusi | 60.240.000,00 | 30.120.000,00 | 30.120.000,00 | 27.847.633,14 | 2.272.366,86 | 26.651.785,35 | 16.657.365,84 | 1.998.883,90 | 3.997.767,80 | 666.294,63 | 7.995.535,60 |
| pusat layanan pelanggan | 40.160.000,00 | 16.064.000,00 | 24.096.000,00 | 22.278.106,51 | 1.817.893,49 | 9.021.672,12 | 6.766.254,09 | 8.119.504,91 | 5.413.003,27 | 3.608.668,85 | 5.413.003,27 |
| biaya tetap gerbang pembayaran dan bank | 15.060.000,00 | 0,00 | 15.060.000,00 | 13.923.816,57 | 1.136.183,43 | 6.401.754,74 | 4.001.096,71 | 480.131,61 | 960.263,21 | 160.043,87 | 1.920.526,42 |
| pemeliharaan platform dan konten | 25.100.000,00 | 0,00 | 25.100.000,00 | 23.206.360,95 | 1.893.639,05 | 6.560.102,03 | 6.150.095,66 | 2.460.038,26 | 2.460.038,26 | 1.640.025,51 | 3.936.061,22 |
| asuransi dan jaminan usaha perjalanan | 10.040.000,00 | 0,00 | 10.040.000,00 | 9.282.544,38 | 757.455,62 | 4.267.836,50 | 2.667.397,81 | 320.087,74 | 640.175,47 | 106.695,91 | 1.280.350,95 |
| utilitas dan perawatan ruang layanan | 20.080.000,00 | 0,00 | 20.080.000,00 | 18.565.088,76 | 1.514.911,24 | 2.652.155,54 | 1.989.116,65 | 3.978.233,31 | 1.326.077,77 | 5.304.311,07 | 3.315.194,42 |
| **Jumlah** | 265.037.210,00 | 55.863.824,00 | 209.173.386,00 | 193.392.553,62 | 15.780.832,38 | 75.399.222,09 | 53.114.263,63 | 36.008.880,71 | 26.571.595,82 | 21.536.877,51 | 36.625.537,86 |

Pool 1 = biaya SDM TIDAK_LANGSUNG 32.266.080,00; pool 2 = SDM STAF_PABRIK 52.091.130,00; pool 3 = penyusutan PABRIK 10.000.000,00; pool 4–9 = dasar × 1,004. Alokasi = (variabel + tetap diserap) × basis kanal ÷ jumlah basis. **Beban kapasitas menganggur = 15.780.832,38**.

| Kanal | Upah layanan = SDM LANGSUNG × jam kanal ÷ jumlah jam | Overhead alokasi | Bagian kegiatan | Overhead kanal | Blok + hangus | Tur + pihak ketiga | Kartu + kompensasi + selisih + penipuan | Biaya langsung | Laba kotor kanal (memo) |
|---|---|---|---|---|---|---|---|---|---|
| tiket pesawat | 200.390.400,00 × 1.000 ÷ 4.250 = 47.150.682,35 | 75.399.222,09 | 20.080.000,00 | 95.479.222,09 | 7.000.000,00 | 0,00 | 79.000.000,00 | 228.629.904,45 | -69.029.904,45 |
| hotel dan akomodasi darat | 200.390.400,00 × 750 ÷ 4.250 = 35.363.011,76 | 53.114.263,63 | 13.554.000,00 | 66.668.263,63 | 0,00 | 0,00 | 27.000.000,00 | 129.031.275,39 | 118.918.724,61 |
| paket tur grup | 200.390.400,00 × 900 ÷ 4.250 = 42.435.614,12 | 36.008.880,71 | 8.132.400,00 | 44.141.280,71 | 872.474.498,33 | 848.179.200,00 | 8.100.000,00 | 1.815.330.593,15 | 739.869.406,85 |
| visa dan dokumen perjalanan | 200.390.400,00 × 600 ÷ 4.250 = 28.290.409,41 | 26.571.595,82 | 6.626.400,00 | 33.197.995,82 | 0,00 | 24.096.000,00 | 0,00 | 85.584.405,23 | -80.784.405,23 |
| perjalanan ibadah | 200.390.400,00 × 400 ÷ 4.250 = 18.860.272,94 | 21.536.877,51 | 3.514.000,00 | 25.050.877,51 | 1.169.507.241,23 | 1.136.528.000,00 | 0,00 | 2.349.946.391,68 | 590.053.608,32 |
| korporat berkredit | 200.390.400,00 × 600 ÷ 4.250 = 28.290.409,41 | 36.625.537,86 | 8.433.600,00 | 45.059.137,86 | 1.800.000,00 | 0,00 | 10.012.800,00 | 85.162.347,27 | 31.141.652,73 |

**Beban pokok penjualan** = Σ biaya langsung 4.693.684.917,18 + menganggur 15.780.832,38 = **4.709.465.749,55**.

### 3.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)
- Pengiriman (K-40) = 600 × 15.000 = 9.000.000,00; komisi dibayar (K-41) = 2.555.200.000,00 × 3% + 2.940.000.000,00 × 2% = 135.456.000,00; promosi = 50.000.000 × 1,004 = 50.200.000,00; listing 10.000.000; beban penjualan khusus engine 13.000.000; beban promo engine 72.000.000,00.
- Piutang korporat berkredit = (tagihan kredit 1.663.200.000,00 + PPN di dalamnya 9.879.408,00) × 30 ÷ 31 = 1.619.109.104,52; PPN di dalam tagihan kredit (K-20) = (komisi neto 80.304.000,00 + biaya layanan 48.000.000,00) × porsi kredit 70% × porsi kena PPN 100% × 11%; cadangan 1% = 16.191.091,05; beban kerugian piutang = 16.191.091,05 − 17.500.000,00 = -1.308.908,95.
- **Beban penjualan** = 9.000.000,00 + 135.456.000,00 + 50.200.000,00 + 10.000.000 + SDM JUAL 52.091.130,00 + penyusutan JUAL 2.000.000,00 + kerugian piutang -1.308.908,95 + beban promo 72.000.000,00 + khusus engine 13.000.000 = **342.438.221,05**.
- Beban umum tunai = jumlah dasar 61.000.000 × 1,004 = 61.244.000,00. **Beban umum** = 61.244.000,00 + SDM UMUM 175.936.440,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 12.000.000 + amortisasi dibayar di muka 5.000.000 + biaya bersama 5.000.000 = **260.180.440,00**.
- **Lain-lain** = laba pelepasan register 0,00 + lain-lain 0 − provisi 3.000.000 = **-3.000.000,00**.
- **Laba kotor** = 6.023.854.000,00 − 4.709.465.749,55 = 1.314.388.250,45. **Laba usaha** = 6.023.854.000,00 − 4.709.465.749,55 − 342.438.221,05 − 260.180.440,00 + -3.000.000,00 = **708.769.589,40**.
- Penyusutan total (K-101) = register 13.000.000,00 + hak guna 0,00 = 13.000.000,00; EBITDA = 721.769.589,40.
- Beban keuangan = bunga kredit investasi 3.000.000.000 × 10% ÷ 12 = 25.000.000,00 + bunga rekening koran 500.000.000,00 × 12% ÷ 12 = 5.000.000,00 + bunga sewa 0,00 − pendapatan bunga 2.000.000 = **28.000.000,00**.
- **Laba sebelum pajak** = 708.769.589,40 − 28.000.000,00 = **680.769.589,40**.
- PPh (K-83): penghasilan kena pajak kumulatif = 680.769.589,40 + koreksi 5.000.000 − rugi fiskal awal 100.000.000 = 585.769.589,40; PPh tahun berjalan = 22% × itu = 128.869.309,67; beban pajak kini = 128.869.309,67 − 0,00 = **128.869.309,67**.
- Pajak tangguhan (K-85): beban = saldo bulan lalu 10.000.000 − saldo bulan ini 6.000.000 = 4.000.000.
- **Laba bersih** = 680.769.589,40 − 128.869.309,67 − 4.000.000 = **547.900.279,73**. Penghasilan komprehensif lain 0; laba komprehensif 547.900.279,73.

### 3.11 PPN (K-80..K-82) dan utang PPh (K-84)
- Dasar PPN keluaran per kanal (agen: komisi neto + layanan; prinsipal: NTB − refund) × porsi kena PPN: tiket pesawat 247.600.000,00 × 100%; hotel dan akomodasi darat 281.700.000,00 × 100%; paket tur grup 2.619.000.000,00 × 100%; visa dan dokumen perjalanan 19.200.000,00 × 100%; perjalanan ibadah 2.940.000.000,00 × 50%; korporat berkredit 128.304.000,00 × 100%. PPN keluaran = jumlah × 11% = 524.238.440,00.
- Pool tunai engine (K-66) = pool 4–9 bagian dasar 170.680.000,00 + bagian kegiatan 60.340.400,00 = 231.020.400,00.
- Dasar pembelian non-bahan = beban umum tunai 61.244.000,00 + pool tunai 231.020.400,00 + pengiriman 9.000.000,00 + promosi 50.200.000,00 + listing 10.000.000 + khusus engine 13.000.000 = 374.464.400,00.
- PPN masukan = (engine 4.558.958.038,71 + non-bahan 374.464.400,00 + capex 120.000.000) × 11% × 90% = 500.288.821,43.
- Setoran = saldo kurang bayar bulan lalu bila positif = 120.000.000,00. **Saldo PPN** = 120.000.000,00 + 524.238.440,00 − 500.288.821,43 − 120.000.000,00 = **23.949.618,57** (kurang bayar).
- **Utang PPh** = 25.000.000,00 + 128.869.309,67 − PPh 25 60.000.000 − PPh 29 0 = **93.869.309,67**.

### 3.12 Modal kerja (K-90..K-96)
- Utang usaha bahan = 0 (pembelian bahan lapis umum nol). Utang lain-lain = 374.464.400,00 × 1,099 × 20 ÷ 31 = 265.507.339,10. Akrual = (61.244.000,00 + 231.020.400,00) × 5 ÷ 31 = 47.139.419,35.
- Liabilitas imbalan kerja = 400.000.000 + 12.000.000 − 0 + 0 = 412.000.000. Provisi = 20.000.000 + 3.000.000 − 0 = 23.000.000.
- **Aset modal kerja** = piutang 1.619.109.104,52 − cadangan 16.191.091,05 + persediaan blok 1.527.373.099,16 + deposit 18.329.032,26 + piutang refund 219.580.645,16 + kasbon 274.772.129,03 + dibayar di muka 25.000.000 = **3.667.972.919,08**.
- Liabilitas operasi lain engine = titipan 1.152.484.722,58 + utang pemasok 710.561.961,29 + utang biaya 3.502.715.764,93 + uang muka engine 5.574.193.548,39 + jamaah 3.300.000.000,00 + pungutan 290.322.580,65 + poin 86.800.000,00 + dompet 218.951.612,90 = 14.836.030.190,73.
- **Liabilitas modal kerja** = utang lain 265.507.339,10 + akrual 47.139.419,35 + THR 296.475.000,00 + gaji 67.470.967,74 + BPJS 12.517.800,00 + bonus 259.675.000,00 + imbalan kerja 412.000.000 + utang PPh 93.869.309,67 + saldo PPN 23.949.618,57 + provisi 23.000.000 + engine 14.836.030.190,73 = **16.337.634.645,16**.

### 3.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 547.900.279,73 + penyusutan 13.000.000,00 + beban pajak tangguhan 4.000.000 − laba pelepasan 0,00 − kenaikan aset modal kerja (3.667.972.919,08 − 3.546.500.000,00) − kenaikan kas dibatasi (3.764.933.109,68 − 4.458.000.000,00) + kenaikan liabilitas modal kerja (16.337.634.645,16 − 17.123.200.000,00) − pengukuran kembali nonkas 0 = **350.928.896,14**.
- **Investasi** = hasil pelepasan 0 − capex 120.000.000 = **-120.000.000**.
- **Pendanaan sebelum rekening koran** = pencairan 0 − angsuran 50.000.000 − pokok sewa 0,00 + setoran modal 0 − dividen 0 = **-50.000.000,00**.
- Kas sebelum rekening koran = 16.000.000.000,00 + 350.928.896,14 + -120.000.000 + -50.000.000,00 = 16.180.928.896,14; di atas kas minimum 1.500.000.000: kelebihan 14.680.928.896,14, saldo rekening koran 500.000.000,00; dilunasi 500.000.000,00. Saldo rekening koran akhir 0,00.
- **Pendanaan** = -550.000.000,00; arus kas bersih = -319.071.103,86; **kas akhir = 15.680.928.896,14**.

### 3.14 Neraca (K-102)
- **Jumlah aset** = kas 15.680.928.896,14 + aset modal kerja 3.667.972.919,08 + aset tetap register (1.236.000.000 − 487.000.000,00) + AdP 120.000.000 + hak guna 0,00 + kas dibatasi 3.764.933.109,68 + pajak tangguhan 6.000.000 = **23.988.834.924,90**.
- **Jumlah liabilitas** = liabilitas modal kerja 16.337.634.645,16 + kredit investasi 2.950.000.000 + rekening koran 0,00 + liabilitas sewa 0,00 = **19.287.634.645,16**.
- **Ekuitas** = modal 3.000.000.000 + saldo laba (1.153.300.000,00 + 547.900.279,73 − 0 = 1.701.200.279,73) + akumulasi OCI 0 = **4.701.200.279,73**. Aset − liabilitas − ekuitas = 0,00.

## 4. Hitungan tangan Februari 2027 (2027-02, 28 hari, hari kerja 24, indeks inflasi 1,010024, indeks upah 1,05)

### 4.1 Unit, NTB, pendapatan peran agen dan prinsipal, pembatalan (K-11..K-14)
| Kanal | NTB = unit × nilai per unit | Komisi = NTB agen × tingkat | Insentif volume | Biaya layanan = unit agen × tarif | Nilai refund = NTB × pembatalan | Komisi batal = refund agen × tingkat × porsi dibalik | Komisi neto | Penjualan paket | Refund paket prinsipal |
|---|---|---|---|---|---|---|---|---|---|
| tiket pesawat | 3.500 × 1.400.000 = 4.900.000.000 | 4.900.000.000 × 2% = 98.000.000,00 | 4.900.000.000 × 0,5% = 24.500.000,00 | 3.500 × 25.000 = 87.500.000 | 4.900.000.000 × 4% = 196.000.000,00 | 196.000.000,00 × 2% × 50% = 1.960.000,00 | 120.540.000,00 | 0 | 0,00 |
| hotel dan akomodasi darat | 2.200 × 900.000 = 1.980.000.000 | 1.980.000.000 × 12% = 237.600.000,00 | 1.980.000.000 × 1% = 19.800.000,00 | 0 | 1.980.000.000 × 5% = 99.000.000,00 | 99.000.000,00 × 12% × 80% = 9.504.000,00 | 247.896.000,00 | 0 | 0,00 |
| paket tur grup | 360 × 9.000.000 = 3.240.000.000 | 0 | 0 | 0 | 3.240.000.000 × 3% = 97.200.000,00 | 0 | 0,00 | 3.240.000.000 | 97.200.000,00 |
| visa dan dokumen perjalanan | 500 × 800.000 = 400.000.000 | 400.000.000 × 4% = 16.000.000,00 | 0 | 0 | 0 | 0 | 16.000.000,00 | 0 | 0,00 |
| perjalanan ibadah | 80 × 30.000.000 = 2.400.000.000 | 0 | 0 | 0 | 2.400.000.000 × 2% = 48.000.000,00 | 0 | 0,00 | 2.400.000.000 | 48.000.000,00 |
| korporat berkredit | 1.100 × 2.000.000 = 2.200.000.000 | 2.200.000.000 × 3% = 66.000.000,00 | 2.200.000.000 × 0,4% = 8.800.000,00 | 1.100 × 40.000 = 44.000.000 | 2.200.000.000 × 3% = 66.000.000,00 | 66.000.000,00 × 3% × 60% = 1.188.000,00 | 73.612.000,00 | 0 | 0,00 |

### 4.2 Poin, promo, insentif mitra, pengurang pendapatan, pendapatan neto (K-15, K-15a, K-16)
| Kanal | Poin: awal + terbit − ditebus − kedaluwarsa = akhir | Promo | Insentif mitra | Imbalan ke pengguna akhir = promo + poin terbit | Imbalan ke pelanggan kontrak | Pendapatan sebelum imbalan | Pengurang = min(imbalan kontrak; max(0; sebelum)) | Beban promo = imbalan pengguna + mitra − pengurang | Pendapatan neto |
|---|---|---|---|---|---|---|---|---|---|
| tiket pesawat | 60.000.000,00 + 24.500.000,00 − 12.000.000,00 − 3.000.000,00 = 69.500.000,00 | 4.900.000.000 × 1% = 49.000.000,00 | 0 | 73.500.000,00 | PENGGUNA: 73.500.000,00 | 98.000.000,00 + 24.500.000,00 + 87.500.000 + 0 + 3.000.000,00 − 1.960.000,00 − 0,00 = 211.040.000,00 | min(73.500.000,00; 211.040.000,00) = 73.500.000,00 | 73.500.000,00 + 0,00 − 73.500.000,00 = 0,00 | 137.540.000,00 |
| hotel dan akomodasi darat | 0 | 1.980.000.000 × 2% = 39.600.000,00 | 1.980.000.000 × 1,5% = 29.700.000,00 | 39.600.000,00 | MERCHANT: 29.700.000,00 | 237.600.000,00 + 19.800.000,00 + 0 + 0 + 0,00 − 9.504.000,00 − 0,00 = 247.896.000,00 | min(29.700.000,00; 247.896.000,00) = 29.700.000,00 | 39.600.000,00 + 29.700.000,00 − 29.700.000,00 = 39.600.000,00 | 218.196.000,00 |
| paket tur grup | 26.800.000,00 + 12.960.000,00 − 4.020.000,00 − 1.340.000,00 = 34.400.000,00 | 3.240.000.000 × 2% = 64.800.000,00 | 3.240.000.000 × 1% = 32.400.000,00 | 77.760.000,00 | PENGGUNA: 77.760.000,00 | 0,00 + 0,00 + 0 + 3.240.000.000 + 1.340.000,00 − 0,00 − 97.200.000,00 = 3.144.140.000,00 | min(77.760.000,00; 3.144.140.000,00) = 77.760.000,00 | 77.760.000,00 + 32.400.000,00 − 77.760.000,00 = 32.400.000,00 | 3.066.380.000,00 |
| visa dan dokumen perjalanan | 0 | 400.000.000 × 6% = 24.000.000,00 | 0 | 24.000.000,00 | PENGGUNA: 24.000.000,00 | 16.000.000,00 + 0,00 + 0 + 0 + 0,00 − 0,00 − 0,00 = 16.000.000,00 | min(24.000.000,00; 16.000.000,00) = 16.000.000,00 **(mengikat)** | 24.000.000,00 + 0,00 − 16.000.000,00 = 8.000.000,00 | 0,00 |
| perjalanan ibadah | 0 | 0 | 0 | 0,00 | PENGGUNA: 0,00 | 0,00 + 0,00 + 0 + 2.400.000.000 + 0,00 − 0,00 − 48.000.000,00 = 2.352.000.000,00 | min(0,00; 2.352.000.000,00) = 0,00 | 0,00 + 0,00 − 0,00 = 0,00 | 2.352.000.000,00 |
| korporat berkredit | 0 | 0 | 2.200.000.000 × 0,5% = 11.000.000,00 | 0,00 | MERCHANT: 11.000.000,00 | 66.000.000,00 + 8.800.000,00 + 44.000.000 + 0 + 0,00 − 1.188.000,00 − 0,00 = 117.612.000,00 | min(11.000.000,00; 117.612.000,00) = 11.000.000,00 | 0,00 + 11.000.000,00 − 11.000.000,00 = 0,00 | 106.612.000,00 |

**Pendapatan bersih** = Σ pendapatan neto = 137.540.000,00 + 218.196.000,00 + 3.066.380.000,00 + 0,00 + 2.352.000.000,00 + 106.612.000,00 = **5.880.728.000,00**. Beban promo engine = 80.000.000,00.

### 4.3 Tagihan, refund, dana titipan, utang pemasok, kas dibatasi (K-20..K-24)
| Kanal | Nilai ditagih = NTB − refund + layanan | Tagihan kredit = ditagih × porsi kredit | Penerimaan tunai = (NTB + layanan) × (1 − porsi kredit) | Refund dibayar = refund agen × (1 − porsi kredit) | Piutang refund = dibayar × hari ÷ hari kalender | Refund dikonfirmasi = awal + dibayar − akhir |
|---|---|---|---|---|---|---|
| tiket pesawat | 4.791.500.000,00 | 0,00 | 4.987.500.000,00 | 196.000.000,00 | 196.000.000,00 × 20 ÷ 28 = 140.000.000,00 | 154.838.709,68 + 196.000.000,00 − 140.000.000,00 = 210.838.709,68 |
| hotel dan akomodasi darat | 1.881.000.000,00 | 0,00 | 1.980.000.000,00 | 99.000.000,00 | 99.000.000,00 × 14 ÷ 28 = 49.500.000,00 | 50.806.451,61 + 99.000.000,00 − 49.500.000,00 = 100.306.451,61 |
| paket tur grup | 3.142.800.000,00 | 0,00 | 3.240.000.000,00 | 0,00 | 0 | 0,00 + 0,00 − 0,00 = 0,00 |
| visa dan dokumen perjalanan | 400.000.000,00 | 0,00 | 400.000.000,00 | 0,00 | 0,00 × 10 ÷ 28 = 0,00 | 0,00 + 0,00 − 0,00 = 0,00 |
| perjalanan ibadah | 2.352.000.000,00 | 0,00 | 2.400.000.000,00 | 0,00 | 0 | 0,00 + 0,00 − 0,00 = 0,00 |
| korporat berkredit | 2.178.000.000,00 | 1.524.600.000,00 | 673.200.000,00 | 19.800.000,00 | 19.800.000,00 × 20 ÷ 28 = 14.142.857,14 | 13.935.483,87 + 19.800.000,00 − 14.142.857,14 = 19.592.626,73 |

| Kanal agen | Dana diterima = NTB agen × (1 − porsi kredit) | Komisi dipotong = komisi neto × (1 − porsi kredit) | Target = (diterima − dipotong) × hari ÷ hari kalender | Setoran = awal + diterima − dikonfirmasi − dipotong − target | Dana titipan akhir | Utang pemasok: awal + baru − setoran = akhir |
|---|---|---|---|---|---|---|
| tiket pesawat | 4.900.000.000,00 | 120.540.000,00 | 4.779.460.000,00 × 3 ÷ 28 = 512.085.000,00 | 566.361.290,32 + 4.900.000.000,00 − 210.838.709,68 − 120.540.000,00 − 512.085.000,00 = 4.622.897.580,65 | 512.085.000,00 | 0,00 + 0 − 0,00 = 0,00 |
| hotel dan akomodasi darat | 1.980.000.000,00 | 247.896.000,00 | 1.732.104.000,00 × 7 ÷ 28 = 433.026.000,00 | 444.454.838,71 + 1.980.000.000,00 − 100.306.451,61 − 247.896.000,00 − 433.026.000,00 = 1.643.226.387,10 | 433.026.000,00 | 0,00 + 0 − 0,00 = 0,00 |
| visa dan dokumen perjalanan | 400.000.000,00 | 16.000.000,00 | 384.000.000,00 × 5 ÷ 28 = 68.571.428,57 | 74.322.580,65 + 400.000.000,00 − 0,00 − 16.000.000,00 − 68.571.428,57 = 389.751.152,07 | 68.571.428,57 | 0,00 + 0 − 0,00 = 0,00 |
| korporat berkredit | 660.000.000,00 | 22.083.600,00 | 637.916.400,00 × 3 ÷ 28 = 68.348.185,71 | 67.346.012,90 + 660.000.000,00 − 19.592.626,73 − 22.083.600,00 − 68.348.185,71 = 617.321.600,46 | 68.348.185,71 | baru (2.200.000.000 − 66.000.000,00 − 73.612.000,00) × 70% = 1.442.271.600,00; setoran 710.561.961,29 + 1.442.271.600,00 − 1.442.271.600,00 × 14 ÷ 28 = 1.431.697.761,29; akhir 721.135.800,00 |

| Kanal | Kas dibatasi: awal + porsi × (diterima − setoran − dipotong − refund dibayar + setoran jamaah − jamaah dipakai) = akhir |
|---|---|
| tiket pesawat | 411.522.580,65 + 1 × (4.900.000.000,00 − 4.622.897.580,65 − 120.540.000,00 − 196.000.000,00 + 0 − 0,00) = 372.085.000,00 |
| perjalanan ibadah | 3.300.000.000,00 + 1 × (0,00 − 0,00 − 0,00 − 0,00 + 900.000.000 − 1.200.000.000,00) = 3.000.000.000,00 |
| korporat berkredit | 53.410.529,03 + 1 × (660.000.000,00 − 617.321.600,46 − 22.083.600,00 − 19.800.000,00 + 0 − 0,00) = 54.205.328,57 |

Kas dibatasi semua kanal = 3.426.290.328,57 (kanal tanpa porsi penampung nol).

### 4.4 Dana jamaah, uang muka pelanggan engine, dompet, pungutan (K-25..K-27a)
- Dana jamaah (perjalanan ibadah): dipakai = min(3.300.000.000,00 + 900.000.000; 2.400.000.000 × 50% = 1.200.000.000,00) = 1.200.000.000,00; saldo akhir = 3.300.000.000,00 + 900.000.000 − 1.200.000.000,00 = 3.000.000.000,00.
- Uang muka pelanggan engine = NTB prinsipal bulan berikut × hari ÷ hari kalender bulan ini: paket tur grup 3.780.000.000 × 20 ÷ 28 = 2.700.000.000,00; perjalanan ibadah 4.500.000.000 × 45 ÷ 28 = 7.232.142.857,14.
- Saldo dompet = NTB × porsi × hari ÷ hari kalender: tiket pesawat 4.900.000.000 × 10% × 10 ÷ 28 = 175.000.000,00; hotel dan akomodasi darat 1.980.000.000 × 5% × 7 ÷ 28 = 24.750.000,00.
- Pungutan (tiket pesawat): dipungut = 4.900.000.000 × 10% = 490.000.000,00; setoran = 290.322.580,65 + 490.000.000,00 − 490.000.000,00 × 15 ÷ 28 = 517.822.580,65; utang akhir 262.500.000,00.

### 4.5 Blok kuota, harga rata-rata, deposit (K-28, K-28a, K-28b)
| Kanal | Dipakai = unit prinsipal × (1 − pembatalan) | Hangus = stok awal × porsi | Target = dipakai bulan berikut × hari ÷ hari kalender | Beli = max(0; dipakai + hangus + target − stok awal) | Stok akhir | Harga rata-rata = (saldo awal + beli × tarif net) ÷ (stok awal + beli) | Beban pokok blok | Rugi hangus | Saldo Rp akhir |
|---|---|---|---|---|---|---|---|---|---|
| tiket pesawat | 0 | 45 × 10% = 4,5 | 0 | max(0; 0 + 4,5 + 0 − 45) = 0 | 40,5 | (63.000.000,00 + 0 × 0) ÷ (45 + 0) = 1.400.000 | 0,00 | 6.300.000,00 | 63.000.000,00 + 0,00 − 0,00 − 6.300.000,00 = 56.700.000,00 |
| hotel dan akomodasi darat | 0 | 30 × kosong = 0 | 0 | max(0; 0 + 0 + 0 − 30) = 0 | 30 | (24.000.000,00 + 0 × 0) ÷ (30 + 0) = 800.000 | 0,00 | 0,00 | 24.000.000,00 + 0,00 − 0,00 − 0,00 = 24.000.000,00 |
| paket tur grup | 360 × 0,97 = 349,2 | 168,967742 × 2% = 3,379355 | 407,4 × 15 ÷ 28 = 218,25 | max(0; 349,2 + 3,379355 + 218,25 − 168,967742) = 401,861613 | 218,25 | (501.428.727,48 + 401,861613 × 3.000.000) ÷ (168,967742 + 401,861613) = 2.990.409,5711 | 1.044.251.022,24 | 10.105.655,05 | 501.428.727,48 + 1.205.584.838,71 − 1.044.251.022,24 − 10.105.655,05 = 652.656.888,90 |
| visa dan dokumen perjalanan | 0 | 10 × kosong = 0 | 0 | max(0; 0 + 0 + 0 − 10) = 0 | 10 | (3.000.000,00 + 0 × 0) ÷ (10 + 0) = 300.000 | 0,00 | 0,00 | 3.000.000,00 + 0,00 − 0,00 − 0,00 = 3.000.000,00 |
| perjalanan ibadah | 80 × 0,98 = 78,4 | 75,870968 × 1% = 0,75871 | 147 × 30 ÷ 28 = 157,5 | max(0; 78,4 + 0,75871 + 157,5 − 75,870968) = 160,787742 | 157,5 | (901.744.371,68 + 160,787742 × 12.000.000) ÷ (75,870968 + 160,787742) = 11.963.207,6029 | 937.915.476,07 | 9.076.601,38 | 901.744.371,68 + 1.929.452.903,23 − 937.915.476,07 − 9.076.601,38 = 1.884.205.197,46 |
| korporat berkredit | 0 | 19 × 5% = 0,95 | 0 | max(0; 0 + 0,95 + 0 − 19) = 0 | 18,05 | (34.200.000,00 + 0 × 0) ÷ (19 + 0) = 1.800.000 | 0,00 | 1.710.000,00 | 34.200.000,00 + 0,00 − 0,00 − 1.710.000,00 = 32.490.000,00 |

Deposit (paket tur grup): dipakai = min(18.329.032,26 + 200.000.000; 1.205.584.838,71 × 30%) = 218.329.032,26; saldo akhir 0,00. Persediaan blok (K-94) = 2.653.052.086,35.

### 4.6 Biaya tur, pihak ketiga, biaya pembayaran, kasbon, utang biaya langsung (K-29..K-29c)
| Kanal | Biaya tur = biaya per unit × dipakai × indeks | Pihak ketiga = unit × per unit × indeks | Biaya kartu = penerimaan tunai × persen | Kompensasi | Selisih tarif | Penipuan | Kasbon = tur × hari ÷ hari kalender | Utang biaya = (beli Rp − deposit dipakai + tur + pihak ketiga) × (1 + PPN × porsi) × hari ÷ hari kalender |
|---|---|---|---|---|---|---|---|---|
| tiket pesawat | 0 | 0 | 4.987.500.000,00 × 1% = 49.875.000,00 | 0,00 | 9.800.000,00 | 4.900.000,00 | 0 | 0 (hari kosong) |
| hotel dan akomodasi darat | 50.000 × 0 × 1,010024 = 0,00 (agen: dipakai nol) | 0 | 1.980.000.000,00 × 1% = 19.800.000,00 | 3.960.000,00 | 0,00 | 0,00 | 0 | 0 (hari kosong) |
| paket tur grup | 2.800.000 × 349,2 × 1,010024 = 987.561.066,24 | 360 × 100.000 × 1,010024 = 36.360.864,00 | 0 | 9.720.000,00 | 0,00 | 0,00 | 987.561.066,24 × 5 ÷ 28 = 176.350.190,40 | (1.205.584.838,71 − 218.329.032,26 + 987.561.066,24 + 36.360.864,00) × 1,099 × 20 ÷ 28 = 1.578.774.523,30 |
| visa dan dokumen perjalanan | 0 | 500 × 40.000 × 1,010024 = 20.200.480,00 | 0 | 0,00 | 0,00 | 0,00 | 0 | 0 (hari kosong) |
| perjalanan ibadah | 9.000.000 × 78,4 × 1,010024 = 712.672.934,40 | 80 × 2.500.000 × 1,010024 = 202.004.800,00 | 0 | 0,00 | 0,00 | 0,00 | 712.672.934,40 × 5 ÷ 28 = 127.263.024,00 | (1.929.452.903,23 − 0,00 + 712.672.934,40 + 202.004.800,00) × 1,099 × 25 ÷ 28 = 2.790.803.188,17 |
| korporat berkredit | 0 | 0 | 673.200.000,00 × 1,2% = 8.078.400,00 | 0,00 | 0,00 | 1.100.000,00 | 0 | 0 (hari kosong) |

Dasar PPN masukan engine = Σ (beli Rp + tur + pihak ketiga) = 5.093.837.886,58.

### 4.7 SDM per kelompok (K-50..K-58)
Upah pemandu harian (K-52) = 6 × 8 × 24 × 25.000 × 1,05 = 30.240.000,00.

| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | Upah harian | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = (gaji + harian) × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 6.300.000 | 20 × 6.300.000 × 1,1 = 138.600.000 | 30.240.000,00 | 10.500.000,00 | 5.250.000,00 | 5.040.000 + 4.662.000 + 680.400 + 378.000 + 2.520.000 = 13.280.400 | 197.870.400,00 | 168.840.000,00 × 5 ÷ 28 = 30.150.000,00 | 13.280.400 × 10 ÷ 28 = 4.743.000,00 |
| TIDAK_LANGSUNG | 8.400.000 | 3 × 8.400.000 × 1,05 = 26.460.000 | 0,00 | 2.100.000,00 | 1.050.000,00 | 1.008.000 + 932.400 + 136.080 + 75.600 + 504.000 = 2.656.080 | 32.266.080,00 | 26.460.000,00 × 5 ÷ 28 = 4.725.000,00 | 2.656.080 × 10 ÷ 28 = 948.600,00 |
| STAF_PABRIK | 6.825.000 | 6 × 6.825.000 × 1 = 40.950.000 | 0,00 | 3.412.500,00 | 3.412.500,00 | 1.638.000 + 1.515.150 + 221.130 + 122.850 + 819.000 = 4.316.130 | 52.091.130,00 | 40.950.000,00 × 5 ÷ 28 = 7.312.500,00 | 4.316.130 × 10 ÷ 28 = 1.541.475,00 |
| JUAL | 6.825.000 | 6 × 6.825.000 × 1 = 40.950.000 | 0,00 | 3.412.500,00 | 3.412.500,00 | 1.638.000 + 1.515.150 + 221.130 + 122.850 + 819.000 = 4.316.130 | 52.091.130,00 | 40.950.000,00 × 5 ÷ 28 = 7.312.500,00 | 4.316.130 × 10 ÷ 28 = 1.541.475,00 |
| UMUM | 11.550.000 | 12 × 11.550.000 × 1 = 138.600.000 | 0,00 | 11.550.000,00 | 11.550.000,00 | 5.544.000 + 5.128.200 + 748.440 + 415.800 + 2.400.000 = 14.236.440 | 175.936.440,00 | 138.600.000,00 × 5 ÷ 28 = 24.750.000,00 | 14.236.440 × 10 ÷ 28 = 5.084.442,86 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 100.500.000,00 | 10.500.000,00 | 0,00 | 111.000.000,00 | 55.250.000,00 | 5.250.000,00 | 60.500.000,00 | 0,00 |
| TIDAK_LANGSUNG | 20.100.000,00 | 2.100.000,00 | 0,00 | 22.200.000,00 | 11.050.000,00 | 1.050.000,00 | 12.100.000,00 | 0,00 |
| STAF_PABRIK | 32.662.500,00 | 3.412.500,00 | 0,00 | 36.075.000,00 | 35.912.500,00 | 3.412.500,00 | 39.325.000,00 | 0,00 |
| JUAL | 32.662.500,00 | 3.412.500,00 | 0,00 | 36.075.000,00 | 35.912.500,00 | 3.412.500,00 | 39.325.000,00 | 0,00 |
| UMUM | 110.550.000,00 | 11.550.000,00 | 0,00 | 122.100.000,00 | 121.550.000,00 | 11.550.000,00 | 133.100.000,00 | 0,00 |

### 4.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan = (harga − nilai sisa) ÷ umur | Dilepas (harga / akumulasi) | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| renovasi ruang layanan | 960.000.000 | 370.000.000,00 | 0 | 0 | (960.000.000 − 0) ÷ 96 = 10.000.000,00 | - | 0 | 960.000.000 | 380.000.000,00 | 0 |
| perangkat layanan baru | 0 | 0,00 | 72.000.000 | 192.000.000 | (192.000.000 − 0) ÷ 48 = 4.000.000,00 | - | 0 | 192.000.000 | 4.000.000,00 | 0 |
| kendaraan pemasaran | 240.000.000 | 98.000.000,00 | 0 | 0 | (240.000.000 − 48.000.000) ÷ 96 = 2.000.000,00 | - | 0 | 240.000.000 | 100.000.000,00 | 0 |
| peralatan kantor | 36.000.000 | 19.000.000,00 | 0 | 0 | (36.000.000 − 0) ÷ 36 = 1.000.000,00 | - | 0 | 36.000.000 | 20.000.000,00 | 0 |

Sewa mulai bulan ini: nilai kini anuitas di muka = 30.000.000 × (1 − (1 + 0,01)^−36) ÷ 0,01 × (1 + 0,01) = 912.257.402,63. Liabilitas akhir = 912.257.402,63 − 30.000.000 = 882.257.402,63; bunga 0. Penyusutan hak guna = 912.257.402,63 ÷ 36 = 25.340.483,41; aset hak guna akhir 886.916.919,22. Porsi pokok 30.000.000,00.

Biaya dibayar di muka: amortisasi saldo pembuka = min(6.000.000 ÷ 2; sisa 3.000.000) = 3.000.000; amortisasi pembayaran baru = 2.000.000; saldo akhir = 25.000.000 + 0 − 5.000.000 = 20.000.000.

Penyusutan per tujuan: PABRIK 39.340.483,41 (ke pool 3), JUAL 2.000.000,00, UMUM 1.000.000,00.

### 4.9 Jam layanan, pool, faktor serap, alokasi, biaya langsung (K-30..K-37)
Jam layanan = unit × jam per unit: tiket pesawat 3.500 × 0,25 = 875; hotel dan akomodasi darat 2.200 × 0,3 = 660; paket tur grup 360 × 3 = 1.080; visa dan dokumen perjalanan 500 × 1 = 500; perjalanan ibadah 80 × 4 = 320; korporat berkredit 1.100 × 0,5 = 550; jumlah 3.985. Jam sistem: tiket pesawat 70; hotel dan akomodasi darat 66; paket tur grup 36; visa dan dokumen perjalanan 25; perjalanan ibadah 16; korporat berkredit 44; jumlah 257. Unit terjual jumlah 7.740; luas jumlah 280.

Jam tersedia = (20 × 1 + 6) × 8 × 24 = 4.992. Utilisasi = 3.985 ÷ 4.992 = 0,798277244. Faktor serap = min(1; 0,798277244 ÷ 0,85) = 0,939149698. Kebutuhan staf (memo) = 3.985 ÷ (8 × 24) = 20,7552 orang.

Bagian mengikuti kegiatan (K-32a): sistem reservasi 3.000 × 7.740 × 1,010024 = 23.452.757,28; pusat layanan 8.000 × 3.985 × 1,010024 = 32.199.565,12.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | tiket pesawat | hotel dan akomodasi darat | paket tur grup | visa dan dokumen perjalanan | perjalanan ibadah | korporat berkredit |
|---|---|---|---|---|---|---|---|---|---|---|---|
| upah tidak langsung | 32.266.080,00 | 9.679.824,00 | 22.586.256,00 | 21.211.875,51 | 1.374.380,49 | 6.782.995,50 | 5.116.316,61 | 8.372.154,45 | 3.875.997,43 | 2.480.638,35 | 4.263.597,17 |
| gaji staf layanan | 52.091.130,00 | 0,00 | 52.091.130,00 | 48.921.369,03 | 3.169.760,97 | 10.741.831,34 | 8.102.409,93 | 13.258.488,97 | 6.138.189,34 | 3.928.441,18 | 6.752.008,27 |
| penyusutan ruang dan peralatan layanan | 39.340.483,41 | 0,00 | 39.340.483,41 | 36.946.603,12 | 2.393.880,28 | 5.278.086,16 | 3.958.564,62 | 7.917.129,24 | 2.639.043,08 | 10.556.172,32 | 6.597.607,70 |
| sistem reservasi dan distribusi | 60.601.440,00 | 30.300.720,00 | 30.300.720,00 | 28.456.912,05 | 1.843.807,95 | 26.569.988,65 | 16.701.135,72 | 2.732.913,12 | 3.795.712,66 | 607.314,03 | 8.350.567,86 |
| pusat layanan pelanggan | 40.400.960,00 | 16.160.384,00 | 24.240.576,00 | 22.765.529,64 | 1.475.046,36 | 8.547.095,22 | 6.446.951,82 | 10.549.557,52 | 4.884.054,41 | 3.125.794,82 | 5.372.459,85 |
| biaya tetap gerbang pembayaran dan bank | 15.150.360,00 | 0,00 | 15.150.360,00 | 14.228.456,02 | 921.903,98 | 6.434.056,34 | 4.044.263,99 | 661.788,65 | 919.150,91 | 147.064,14 | 2.022.131,99 |
| pemeliharaan platform dan konten | 25.250.600,00 | 0,00 | 25.250.600,00 | 23.714.093,37 | 1.536.506,63 | 6.459.091,58 | 6.090.000,63 | 3.321.818,53 | 2.306.818,42 | 1.476.363,79 | 4.060.000,42 |
| asuransi dan jaminan usaha perjalanan | 10.100.240,00 | 0,00 | 10.100.240,00 | 9.485.637,35 | 614.602,65 | 4.289.370,89 | 2.696.175,99 | 441.192,43 | 612.767,27 | 98.042,76 | 1.348.088,00 |
| utilitas dan perawatan ruang layanan | 20.200.480,00 | 0,00 | 20.200.480,00 | 18.971.274,70 | 1.229.205,30 | 2.710.182,10 | 2.032.636,57 | 4.065.273,15 | 1.355.091,05 | 5.420.364,20 | 3.387.727,62 |
| **Jumlah** | 295.401.773,41 | 56.140.928,00 | 239.260.845,41 | 224.701.750,79 | 14.559.094,62 | 77.812.697,79 | 55.188.455,88 | 51.320.316,06 | 26.526.824,57 | 27.840.195,60 | 42.154.188,89 |

Pool 1 = biaya SDM TIDAK_LANGSUNG 32.266.080,00; pool 2 = SDM STAF_PABRIK 52.091.130,00; pool 3 = penyusutan PABRIK 39.340.483,41; pool 4–9 = dasar × 1,010024. Alokasi = (variabel + tetap diserap) × basis kanal ÷ jumlah basis. **Beban kapasitas menganggur = 14.559.094,62**.

| Kanal | Upah layanan = SDM LANGSUNG × jam kanal ÷ jumlah jam | Overhead alokasi | Bagian kegiatan | Overhead kanal | Blok + hangus | Tur + pihak ketiga | Kartu + kompensasi + selisih + penipuan | Biaya langsung | Laba kotor kanal (memo) |
|---|---|---|---|---|---|---|---|---|---|
| tiket pesawat | 197.870.400,00 × 875 ÷ 3.985 = 43.447.076,54 | 77.812.697,79 | 17.675.420,00 | 95.488.117,79 | 6.300.000,00 | 0,00 | 64.575.000,00 | 209.810.194,32 | -72.270.194,32 |
| hotel dan akomodasi darat | 197.870.400,00 × 660 ÷ 3.985 = 32.771.509,16 | 55.188.455,88 | 11.999.085,12 | 67.187.541,00 | 0,00 | 0,00 | 23.760.000,00 | 123.719.050,16 | 94.476.949,84 |
| paket tur grup | 197.870.400,00 × 1.080 ÷ 3.985 = 53.626.105,90 | 51.320.316,06 | 9.817.433,28 | 61.137.749,34 | 1.054.356.677,29 | 1.023.921.930,24 | 9.720.000,00 | 2.202.762.462,77 | 863.617.537,23 |
| visa dan dokumen perjalanan | 197.870.400,00 × 500 ÷ 3.985 = 24.826.900,88 | 26.526.824,57 | 5.555.132,00 | 32.081.956,57 | 0,00 | 20.200.480,00 | 0,00 | 77.109.337,45 | -77.109.337,45 |
| perjalanan ibadah | 197.870.400,00 × 320 ÷ 3.985 = 15.889.216,56 | 27.840.195,60 | 2.828.067,20 | 30.668.262,80 | 946.992.077,45 | 914.677.734,40 | 0,00 | 1.908.227.291,21 | 443.772.708,79 |
| korporat berkredit | 197.870.400,00 × 550 ÷ 3.985 = 27.309.590,97 | 42.154.188,89 | 7.777.184,80 | 49.931.373,69 | 1.710.000,00 | 0,00 | 9.178.400,00 | 88.129.364,66 | 18.482.635,34 |

**Beban pokok penjualan** = Σ biaya langsung 4.609.757.700,57 + menganggur 14.559.094,62 = **4.624.316.795,18**.

### 4.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)
- Pengiriman (K-40) = 500 × 15.000 = 7.500.000,00; komisi dibayar (K-41) = 3.066.380.000,00 × 3% + 2.352.000.000,00 × 2% = 139.031.400,00; promosi = 50.000.000 × 1,010024 = 50.501.200,00; listing 10.000.000; beban penjualan khusus engine 8.000.000; beban promo engine 80.000.000,00.
- Piutang korporat berkredit = (tagihan kredit 1.524.600.000,00 + PPN di dalamnya 9.056.124,00) × 30 ÷ 28 = 1.643.202.990,00; PPN di dalam tagihan kredit (K-20) = (komisi neto 73.612.000,00 + biaya layanan 44.000.000,00) × porsi kredit 70% × porsi kena PPN 100% × 11%; cadangan 1% = 16.432.029,90; beban kerugian piutang = 16.432.029,90 − 16.191.091,05 = 240.938,85.
- **Beban penjualan** = 7.500.000,00 + 139.031.400,00 + 50.501.200,00 + 10.000.000 + SDM JUAL 52.091.130,00 + penyusutan JUAL 2.000.000,00 + kerugian piutang 240.938,85 + beban promo 80.000.000,00 + khusus engine 8.000.000 = **349.364.668,85**.
- Beban umum tunai = jumlah dasar 61.000.000 × 1,010024 = 61.611.464,00. **Beban umum** = 61.611.464,00 + SDM UMUM 175.936.440,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 12.000.000 + amortisasi dibayar di muka 5.000.000 + biaya bersama 5.000.000 = **260.547.904,00**.
- **Lain-lain** = laba pelepasan register 0,00 + lain-lain 2.000.000 − provisi 10.000.000 = **-8.000.000,00**.
- **Laba kotor** = 5.880.728.000,00 − 4.624.316.795,18 = 1.256.411.204,82. **Laba usaha** = 5.880.728.000,00 − 4.624.316.795,18 − 349.364.668,85 − 260.547.904,00 + -8.000.000,00 = **638.498.631,96**.
- Penyusutan total (K-101) = register 17.000.000,00 + hak guna 25.340.483,41 = 42.340.483,41; EBITDA = 680.839.115,37.
- Beban keuangan = bunga kredit investasi 2.950.000.000 × 10% ÷ 12 = 24.583.333,33 + bunga rekening koran 0,00 × 12% ÷ 12 = 0,00 + bunga sewa 0,00 − pendapatan bunga 2.000.000 = **22.583.333,33**.
- **Laba sebelum pajak** = 638.498.631,96 − 22.583.333,33 = **615.915.298,63**.
- PPh (K-83): penghasilan kena pajak kumulatif = 1.296.684.888,03 + koreksi 10.000.000 − rugi fiskal awal 100.000.000 = 1.206.684.888,03; PPh tahun berjalan = 22% × itu = 265.470.675,37; beban pajak kini = 265.470.675,37 − 128.869.309,67 = **136.601.365,70**.
- Pajak tangguhan (K-85): beban = saldo bulan lalu 6.000.000 − saldo bulan ini 2.000.000 = 4.000.000.
- **Laba bersih** = 615.915.298,63 − 136.601.365,70 − 4.000.000 = **475.313.932,93**. Penghasilan komprehensif lain 0; laba komprehensif 475.313.932,93.

### 4.11 PPN (K-80..K-82) dan utang PPh (K-84)
- Dasar PPN keluaran per kanal (agen: komisi neto + layanan; prinsipal: NTB − refund) × porsi kena PPN: tiket pesawat 208.040.000,00 × 100%; hotel dan akomodasi darat 247.896.000,00 × 100%; paket tur grup 3.142.800.000,00 × 100%; visa dan dokumen perjalanan 16.000.000,00 × 100%; perjalanan ibadah 2.352.000.000,00 × 50%; korporat berkredit 117.612.000,00 × 100%. PPN keluaran = jumlah × 11% = 539.918.280,00.
- Pool tunai engine (K-66) = pool 4–9 bagian dasar 171.704.080,00 + bagian kegiatan 55.652.322,40 = 227.356.402,40.
- Dasar pembelian non-bahan = beban umum tunai 61.611.464,00 + pool tunai 227.356.402,40 + pengiriman 7.500.000,00 + promosi 50.501.200,00 + listing 10.000.000 + khusus engine 8.000.000 = 364.969.066,40.
- PPN masukan = (engine 5.093.837.886,58 + non-bahan 364.969.066,40 + capex 72.000.000) × 11% × 90% = 547.549.888,34.
- Setoran = saldo kurang bayar bulan lalu bila positif = 23.949.618,57. **Saldo PPN** = 23.949.618,57 + 539.918.280,00 − 547.549.888,34 − 23.949.618,57 = **-7.631.608,34** (**lebih bayar**, tetap di liabilitas modal kerja sebagai angka negatif, K-82 dan K-96; tidak disetor bulan berikut).
- **Utang PPh** = 93.869.309,67 + 136.601.365,70 − PPh 25 60.000.000 − PPh 29 0 = **170.470.675,37**.

### 4.12 Modal kerja (K-90..K-96)
- Utang usaha bahan = 0 (pembelian bahan lapis umum nol). Utang lain-lain = 364.969.066,40 × 1,099 × 20 ÷ 28 = 286.500.717,12. Akrual = (61.611.464,00 + 227.356.402,40) × 5 ÷ 28 = 51.601.404,71.
- Liabilitas imbalan kerja = 412.000.000 + 12.000.000 − 30.000.000 + 0 = 394.000.000. Provisi = 23.000.000 + 10.000.000 − 0 = 33.000.000.
- **Aset modal kerja** = piutang 1.643.202.990,00 − cadangan 16.432.029,90 + persediaan blok 2.653.052.086,35 + deposit 0,00 + piutang refund 203.642.857,14 + kasbon 303.613.214,40 + dibayar di muka 20.000.000 = **4.807.079.118,00**.
- Liabilitas operasi lain engine = titipan 1.082.030.614,29 + utang pemasok 721.135.800,00 + utang biaya 4.369.577.711,47 + uang muka engine 9.932.142.857,14 + jamaah 3.000.000.000,00 + pungutan 262.500.000,00 + poin 103.900.000,00 + dompet 199.750.000,00 = 19.671.036.982,90.
- **Liabilitas modal kerja** = utang lain 286.500.717,12 + akrual 51.601.404,71 + THR 327.450.000,00 + gaji 74.250.000,00 + BPJS 13.858.992,86 + bonus 0,00 + imbalan kerja 394.000.000 + utang PPh 170.470.675,37 + saldo PPN -7.631.608,34 + provisi 33.000.000 + engine 19.671.036.982,90 = **21.014.537.164,62**.

### 4.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 475.313.932,93 + penyusutan 42.340.483,41 + beban pajak tangguhan 4.000.000 − laba pelepasan 0,00 − kenaikan aset modal kerja (4.807.079.118,00 − 3.667.972.919,08) − kenaikan kas dibatasi (3.426.290.328,57 − 3.764.933.109,68) + kenaikan liabilitas modal kerja (21.014.537.164,62 − 16.337.634.645,16) − pengukuran kembali nonkas 0 = **4.398.093.517,98**.
- **Investasi** = hasil pelepasan 0 − capex 72.000.000 = **-72.000.000**.
- **Pendanaan sebelum rekening koran** = pencairan 0 − angsuran 50.000.000 − pokok sewa 30.000.000,00 + setoran modal 0 − dividen 0 = **-80.000.000,00**.
- Kas sebelum rekening koran = 15.680.928.896,14 + 4.398.093.517,98 + -72.000.000 + -80.000.000,00 = 19.927.022.414,12; di atas kas minimum dan saldo rekening koran nol: tidak ada penarikan atau pelunasan. Saldo rekening koran akhir 0,00.
- **Pendanaan** = -80.000.000,00; arus kas bersih = 4.246.093.517,98; **kas akhir = 19.927.022.414,12**.

### 4.14 Neraca (K-102)
- **Jumlah aset** = kas 19.927.022.414,12 + aset modal kerja 4.807.079.118,00 + aset tetap register (1.428.000.000 − 504.000.000,00) + AdP 0 + hak guna 886.916.919,22 + kas dibatasi 3.426.290.328,57 + pajak tangguhan 2.000.000 = **29.973.308.779,91**.
- **Jumlah liabilitas** = liabilitas modal kerja 21.014.537.164,62 + kredit investasi 2.900.000.000 + rekening koran 0,00 + liabilitas sewa 882.257.402,63 = **24.796.794.567,25**.
- **Ekuitas** = modal 3.000.000.000 + saldo laba (1.701.200.279,73 + 475.313.932,93 − 0 = 2.176.514.212,66) + akumulasi OCI 0 = **5.176.514.212,66**. Aset − liabilitas − ekuitas = 0,00.

## 5. Hitungan tangan Maret 2027 (2027-03, 31 hari, hari kerja 26, indeks inflasi 1,01507412, indeks upah 1,05)

### 5.1 Unit, NTB, pendapatan peran agen dan prinsipal, pembatalan (K-11..K-14)
| Kanal | NTB = unit × nilai per unit | Komisi = NTB agen × tingkat | Insentif volume | Biaya layanan = unit agen × tarif | Nilai refund = NTB × pembatalan | Komisi batal = refund agen × tingkat × porsi dibalik | Komisi neto | Penjualan paket | Refund paket prinsipal |
|---|---|---|---|---|---|---|---|---|---|
| tiket pesawat | 4.200 × 1.600.000 = 6.720.000.000 | 6.720.000.000 × 2% = 134.400.000,00 | 6.720.000.000 × 0,5% = 33.600.000,00 | 4.200 × 25.000 = 105.000.000 | 6.720.000.000 × 4% = 268.800.000,00 | 268.800.000,00 × 2% × 50% = 2.688.000,00 | 165.312.000,00 | 0 | 0,00 |
| hotel dan akomodasi darat | 2.800 × 900.000 = 2.520.000.000 | 2.520.000.000 × 12% = 302.400.000,00 | 2.520.000.000 × 1% = 25.200.000,00 | 0 | 2.520.000.000 × 5% = 126.000.000,00 | 126.000.000,00 × 12% × 80% = 12.096.000,00 | 315.504.000,00 | 0 | 0,00 |
| paket tur grup | 420 × 9.000.000 = 3.780.000.000 | 0 | 0 | 0 | 3.780.000.000 × 3% = 113.400.000,00 | 0 | 0,00 | 3.780.000.000 | 113.400.000,00 |
| visa dan dokumen perjalanan | 700 × 800.000 = 560.000.000 | 560.000.000 × 4% = 22.400.000,00 | 0 | 0 | 0 | 0 | 22.400.000,00 | 0 | 0,00 |
| perjalanan ibadah | 150 × 30.000.000 = 4.500.000.000 | 0 | 0 | 0 | 4.500.000.000 × 2% = 90.000.000,00 | 0 | 0,00 | 4.500.000.000 | 90.000.000,00 |
| korporat berkredit | 1.300 × 2.000.000 = 2.600.000.000 | 2.600.000.000 × 3% = 78.000.000,00 | 2.600.000.000 × 0,4% = 10.400.000,00 | 1.300 × 40.000 = 52.000.000 | 2.600.000.000 × 3% = 78.000.000,00 | 78.000.000,00 × 3% × 60% = 1.404.000,00 | 86.996.000,00 | 0 | 0,00 |

### 5.2 Poin, promo, insentif mitra, pengurang pendapatan, pendapatan neto (K-15, K-15a, K-16)
| Kanal | Poin: awal + terbit − ditebus − kedaluwarsa = akhir | Promo | Insentif mitra | Imbalan ke pengguna akhir = promo + poin terbit | Imbalan ke pelanggan kontrak | Pendapatan sebelum imbalan | Pengurang = min(imbalan kontrak; max(0; sebelum)) | Beban promo = imbalan pengguna + mitra − pengurang | Pendapatan neto |
|---|---|---|---|---|---|---|---|---|---|
| tiket pesawat | 69.500.000,00 + 33.600.000,00 − 13.900.000,00 − 3.475.000,00 = 85.725.000,00 | 6.720.000.000 × 1% = 67.200.000,00 | 0 | 100.800.000,00 | PENGGUNA: 100.800.000,00 | 134.400.000,00 + 33.600.000,00 + 105.000.000 + 0 + 3.475.000,00 − 2.688.000,00 − 0,00 = 273.787.000,00 | min(100.800.000,00; 273.787.000,00) = 100.800.000,00 | 100.800.000,00 + 0,00 − 100.800.000,00 = 0,00 | 172.987.000,00 |
| hotel dan akomodasi darat | 0 | 2.520.000.000 × 2% = 50.400.000,00 | 2.520.000.000 × 1,5% = 37.800.000,00 | 50.400.000,00 | MERCHANT: 37.800.000,00 | 302.400.000,00 + 25.200.000,00 + 0 + 0 + 0,00 − 12.096.000,00 − 0,00 = 315.504.000,00 | min(37.800.000,00; 315.504.000,00) = 37.800.000,00 | 50.400.000,00 + 37.800.000,00 − 37.800.000,00 = 50.400.000,00 | 277.704.000,00 |
| paket tur grup | 34.400.000,00 + 15.120.000,00 − 5.160.000,00 − 1.720.000,00 = 42.640.000,00 | 3.780.000.000 × 2% = 75.600.000,00 | 3.780.000.000 × 1% = 37.800.000,00 | 90.720.000,00 | PENGGUNA: 90.720.000,00 | 0,00 + 0,00 + 0 + 3.780.000.000 + 1.720.000,00 − 0,00 − 113.400.000,00 = 3.668.320.000,00 | min(90.720.000,00; 3.668.320.000,00) = 90.720.000,00 | 90.720.000,00 + 37.800.000,00 − 90.720.000,00 = 37.800.000,00 | 3.577.600.000,00 |
| visa dan dokumen perjalanan | 0 | 560.000.000 × 3% = 16.800.000,00 | 0 | 16.800.000,00 | PENGGUNA: 16.800.000,00 | 22.400.000,00 + 0,00 + 0 + 0 + 0,00 − 0,00 − 0,00 = 22.400.000,00 | min(16.800.000,00; 22.400.000,00) = 16.800.000,00 | 16.800.000,00 + 0,00 − 16.800.000,00 = 0,00 | 5.600.000,00 |
| perjalanan ibadah | 0 | 0 | 0 | 0,00 | PENGGUNA: 0,00 | 0,00 + 0,00 + 0 + 4.500.000.000 + 0,00 − 0,00 − 90.000.000,00 = 4.410.000.000,00 | min(0,00; 4.410.000.000,00) = 0,00 | 0,00 + 0,00 − 0,00 = 0,00 | 4.410.000.000,00 |
| korporat berkredit | 0 | 0 | 2.600.000.000 × 0,5% = 13.000.000,00 | 0,00 | MERCHANT: 13.000.000,00 | 78.000.000,00 + 10.400.000,00 + 52.000.000 + 0 + 0,00 − 1.404.000,00 − 0,00 = 138.996.000,00 | min(13.000.000,00; 138.996.000,00) = 13.000.000,00 | 0,00 + 13.000.000,00 − 13.000.000,00 = 0,00 | 125.996.000,00 |

**Pendapatan bersih** = Σ pendapatan neto = 172.987.000,00 + 277.704.000,00 + 3.577.600.000,00 + 5.600.000,00 + 4.410.000.000,00 + 125.996.000,00 = **8.569.887.000,00**. Beban promo engine = 88.200.000,00.

### 5.3 Tagihan, refund, dana titipan, utang pemasok, kas dibatasi (K-20..K-24)
| Kanal | Nilai ditagih = NTB − refund + layanan | Tagihan kredit = ditagih × porsi kredit | Penerimaan tunai = (NTB + layanan) × (1 − porsi kredit) | Refund dibayar = refund agen × (1 − porsi kredit) | Piutang refund = dibayar × hari ÷ hari kalender | Refund dikonfirmasi = awal + dibayar − akhir |
|---|---|---|---|---|---|---|
| tiket pesawat | 6.556.200.000,00 | 0,00 | 6.825.000.000,00 | 268.800.000,00 | 268.800.000,00 × 20 ÷ 31 = 173.419.354,84 | 140.000.000,00 + 268.800.000,00 − 173.419.354,84 = 235.380.645,16 |
| hotel dan akomodasi darat | 2.394.000.000,00 | 0,00 | 2.520.000.000,00 | 126.000.000,00 | 126.000.000,00 × 14 ÷ 31 = 56.903.225,81 | 49.500.000,00 + 126.000.000,00 − 56.903.225,81 = 118.596.774,19 |
| paket tur grup | 3.666.600.000,00 | 0,00 | 3.780.000.000,00 | 0,00 | 0 | 0,00 + 0,00 − 0,00 = 0,00 |
| visa dan dokumen perjalanan | 560.000.000,00 | 0,00 | 560.000.000,00 | 0,00 | 0,00 × 10 ÷ 31 = 0,00 | 0,00 + 0,00 − 0,00 = 0,00 |
| perjalanan ibadah | 4.410.000.000,00 | 0,00 | 4.500.000.000,00 | 0,00 | 0 | 0,00 + 0,00 − 0,00 = 0,00 |
| korporat berkredit | 2.574.000.000,00 | 1.801.800.000,00 | 795.600.000,00 | 23.400.000,00 | 23.400.000,00 × 20 ÷ 31 = 15.096.774,19 | 14.142.857,14 + 23.400.000,00 − 15.096.774,19 = 22.446.082,95 |

| Kanal agen | Dana diterima = NTB agen × (1 − porsi kredit) | Komisi dipotong = komisi neto × (1 − porsi kredit) | Target = (diterima − dipotong) × hari ÷ hari kalender | Setoran = awal + diterima − dikonfirmasi − dipotong − target | Dana titipan akhir | Utang pemasok: awal + baru − setoran = akhir |
|---|---|---|---|---|---|---|
| tiket pesawat | 6.720.000.000,00 | 165.312.000,00 | 6.554.688.000,00 × 3 ÷ 31 = 634.324.645,16 | 512.085.000,00 + 6.720.000.000,00 − 235.380.645,16 − 165.312.000,00 − 634.324.645,16 = 6.197.067.709,68 | 634.324.645,16 | 0,00 + 0 − 0,00 = 0,00 |
| hotel dan akomodasi darat | 2.520.000.000,00 | 315.504.000,00 | 2.204.496.000,00 × 7 ÷ 31 = 497.789.419,35 | 433.026.000,00 + 2.520.000.000,00 − 118.596.774,19 − 315.504.000,00 − 497.789.419,35 = 2.021.135.806,45 | 497.789.419,35 | 0,00 + 0 − 0,00 = 0,00 |
| visa dan dokumen perjalanan | 560.000.000,00 | 22.400.000,00 | 537.600.000,00 × 5 ÷ 31 = 86.709.677,42 | 68.571.428,57 + 560.000.000,00 − 0,00 − 22.400.000,00 − 86.709.677,42 = 519.461.751,15 | 86.709.677,42 | 0,00 + 0 − 0,00 = 0,00 |
| korporat berkredit | 780.000.000,00 | 26.098.800,00 | 753.901.200,00 × 3 ÷ 31 = 72.958.180,65 | 68.348.185,71 + 780.000.000,00 − 22.446.082,95 − 26.098.800,00 − 72.958.180,65 = 726.845.122,12 | 72.958.180,65 | baru (2.600.000.000 − 78.000.000,00 − 86.996.000,00) × 70% = 1.704.502.800,00; setoran 721.135.800,00 + 1.704.502.800,00 − 1.704.502.800,00 × 14 ÷ 31 = 1.655.863.141,94; akhir 769.775.458,06 |

| Kanal | Kas dibatasi: awal + porsi × (diterima − setoran − dipotong − refund dibayar + setoran jamaah − jamaah dipakai) = akhir |
|---|---|
| tiket pesawat | 372.085.000,00 + 1 × (6.720.000.000,00 − 6.197.067.709,68 − 165.312.000,00 − 268.800.000,00 + 0 − 0,00) = 460.905.290,32 |
| perjalanan ibadah | 3.000.000.000,00 + 1 × (0,00 − 0,00 − 0,00 − 0,00 + 1.000.000.000 − 2.250.000.000,00) = 1.750.000.000,00 |
| korporat berkredit | 54.205.328,57 + 1 × (780.000.000,00 − 726.845.122,12 − 26.098.800,00 − 23.400.000,00 + 0 − 0,00) = 57.861.406,45 |

Kas dibatasi semua kanal = 2.268.766.696,77 (kanal tanpa porsi penampung nol).

### 5.4 Dana jamaah, uang muka pelanggan engine, dompet, pungutan (K-25..K-27a)
- Dana jamaah (perjalanan ibadah): dipakai = min(3.000.000.000,00 + 1.000.000.000; 4.500.000.000 × 50% = 2.250.000.000,00) = 2.250.000.000,00; saldo akhir = 3.000.000.000,00 + 1.000.000.000 − 2.250.000.000,00 = 1.750.000.000,00.
- Uang muka pelanggan engine = NTB prinsipal bulan berikut × hari ÷ hari kalender bulan ini: paket tur grup 3.780.000.000 × 20 ÷ 31 = 2.438.709.677,42; perjalanan ibadah 4.500.000.000 × 45 ÷ 31 = 6.532.258.064,52. (Maret memakai NTB Maret, K-03.)
- Saldo dompet = NTB × porsi × hari ÷ hari kalender: tiket pesawat 6.720.000.000 × 10% × 10 ÷ 31 = 216.774.193,55; hotel dan akomodasi darat 2.520.000.000 × 5% × 7 ÷ 31 = 28.451.612,90.
- Pungutan (tiket pesawat): dipungut = 6.720.000.000 × 10% = 672.000.000,00; setoran = 262.500.000,00 + 672.000.000,00 − 672.000.000,00 × 15 ÷ 31 = 609.338.709,68; utang akhir 325.161.290,32.

### 5.5 Blok kuota, harga rata-rata, deposit (K-28, K-28a, K-28b)
| Kanal | Dipakai = unit prinsipal × (1 − pembatalan) | Hangus = stok awal × porsi | Target = dipakai bulan berikut × hari ÷ hari kalender | Beli = max(0; dipakai + hangus + target − stok awal) | Stok akhir | Harga rata-rata = (saldo awal + beli × tarif net) ÷ (stok awal + beli) | Beban pokok blok | Rugi hangus | Saldo Rp akhir |
|---|---|---|---|---|---|---|---|---|---|
| tiket pesawat | 0 | 40,5 × 10% = 4,05 | 0 | max(0; 0 + 4,05 + 0 − 40,5) = 0 | 36,45 | (56.700.000,00 + 0 × 0) ÷ (40,5 + 0) = 1.400.000 | 0,00 | 5.670.000,00 | 56.700.000,00 + 0,00 − 0,00 − 5.670.000,00 = 51.030.000,00 |
| hotel dan akomodasi darat | 0 | 30 × kosong = 0 | 0 | max(0; 0 + 0 + 0 − 30) = 0 | 30 | (24.000.000,00 + 0 × 0) ÷ (30 + 0) = 800.000 | 0,00 | 0,00 | 24.000.000,00 + 0,00 − 0,00 − 0,00 = 24.000.000,00 |
| paket tur grup | 420 × 0,97 = 407,4 | 218,25 × 2% = 4,365 | 407,4 × 15 ÷ 31 = 197,129032 | max(0; 407,4 + 4,365 + 197,129032 − 218,25) = 390,644032 | 197,129032 | (652.656.888,90 + 390,644032 × 3.000.000) ÷ (218,25 + 390,644032) = 2.996.562,4378 | 1.220.799.537,16 | 13.079.995,04 | 652.656.888,90 + 1.171.932.096,77 − 1.220.799.537,16 − 13.079.995,04 = 590.709.453,47 |
| visa dan dokumen perjalanan | 0 | 10 × kosong = 0 | 0 | max(0; 0 + 0 + 0 − 10) = 0 | 10 | (3.000.000,00 + 0 × 0) ÷ (10 + 0) = 300.000 | 0,00 | 0,00 | 3.000.000,00 + 0,00 − 0,00 − 0,00 = 3.000.000,00 |
| perjalanan ibadah | 150 × 0,98 = 147 | 157,5 × 1% = 1,575 | 147 × 30 ÷ 31 = 142,258065 | max(0; 147 + 1,575 + 142,258065 − 157,5) = 133,333065 | 142,258065 | (1.884.205.197,46 + 133,333065 × 12.000.000) ÷ (157,5 + 133,333065) = 11.980.075,1591 | 1.761.071.048,38 | 18.868.618,38 | 1.884.205.197,46 + 1.599.996.774,19 − 1.761.071.048,38 − 18.868.618,38 = 1.704.262.304,89 |
| korporat berkredit | 0 | 18,05 × 5% = 0,9025 | 0 | max(0; 0 + 0,9025 + 0 − 18,05) = 0 | 17,1475 | (32.490.000,00 + 0 × 0) ÷ (18,05 + 0) = 1.800.000 | 0,00 | 1.624.500,00 | 32.490.000,00 + 0,00 − 0,00 − 1.624.500,00 = 30.865.500,00 |

Deposit (paket tur grup): dipakai = min(0,00 + 0; 1.171.932.096,77 × 30%) = 0,00; saldo akhir 0,00. Persediaan blok (K-94) = 2.403.867.258,36.

### 5.6 Biaya tur, pihak ketiga, biaya pembayaran, kasbon, utang biaya langsung (K-29..K-29c)
| Kanal | Biaya tur = biaya per unit × dipakai × indeks | Pihak ketiga = unit × per unit × indeks | Biaya kartu = penerimaan tunai × persen | Kompensasi | Selisih tarif | Penipuan | Kasbon = tur × hari ÷ hari kalender | Utang biaya = (beli Rp − deposit dipakai + tur + pihak ketiga) × (1 + PPN × porsi) × hari ÷ hari kalender |
|---|---|---|---|---|---|---|---|---|
| tiket pesawat | 0 | 0 | 6.825.000.000,00 × 1% = 68.250.000,00 | 0,00 | 13.440.000,00 | 6.720.000,00 | 0 | 0 (hari kosong) |
| hotel dan akomodasi darat | 50.000 × 0 × 1,01507412 = 0,00 (agen: dipakai nol) | 0 | 2.520.000.000,00 × 1% = 25.200.000,00 | 5.040.000,00 | 0,00 | 0,00 | 0 | 0 (hari kosong) |
| paket tur grup | 2.800.000 × 407,4 × 1,01507412 = 1.157.915.350,17 | 420 × 100.000 × 1,01507412 = 42.633.113,04 | 0 | 11.340.000,00 | 0,00 | 0,00 | 1.157.915.350,17 × 5 ÷ 31 = 186.760.540,35 | (1.171.932.096,77 − 0,00 + 1.157.915.350,17 + 42.633.113,04) × 1,099 × 20 ÷ 31 = 1.682.165.248,66 |
| visa dan dokumen perjalanan | 0 | 700 × 40.000 × 1,01507412 = 28.422.075,36 | 0 | 0,00 | 0,00 | 0,00 | 0 | 0 (hari kosong) |
| perjalanan ibadah | 9.000.000 × 147 × 1,01507412 = 1.342.943.060,76 | 150 × 2.500.000 × 1,01507412 = 380.652.795,00 | 0 | 0,00 | 0,00 | 0,00 | 1.342.943.060,76 × 5 ÷ 31 = 216.603.719,48 | (1.599.996.774,19 − 0,00 + 1.342.943.060,76 + 380.652.795,00) × 1,099 × 25 ÷ 31 = 2.945.667.984,13 |
| korporat berkredit | 0 | 0 | 795.600.000,00 × 1,2% = 9.547.200,00 | 0,00 | 0,00 | 1.300.000,00 | 0 | 0 (hari kosong) |

Dasar PPN masukan engine = Σ (beli Rp + tur + pihak ketiga) = 5.724.495.265,29.

### 5.7 SDM per kelompok (K-50..K-58)
Upah pemandu harian (K-52) = 6 × 8 × 26 × 25.000 × 1,05 = 32.760.000,00.

| Kelompok | Dasar upah = (pokok + tunjangan) × indeks upah | Gaji = orang × dasar × (1 + lembur) | Upah harian | THR = orang × dasar × faktor ÷ 12 | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji = (gaji + harian) × hari ÷ hari kalender | Utang BPJS |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 6.300.000 | 20 × 6.300.000 × 1,1 = 138.600.000 | 32.760.000,00 | 10.500.000,00 | 5.250.000,00 | 5.040.000 + 4.662.000 + 680.400 + 378.000 + 2.520.000 = 13.280.400 | 200.390.400,00 | 171.360.000,00 × 5 ÷ 31 = 27.638.709,68 | 13.280.400 × 10 ÷ 31 = 4.284.000,00 |
| TIDAK_LANGSUNG | 8.400.000 | 3 × 8.400.000 × 1,05 = 26.460.000 | 0,00 | 2.100.000,00 | 1.050.000,00 | 1.008.000 + 932.400 + 136.080 + 75.600 + 504.000 = 2.656.080 | 32.266.080,00 | 26.460.000,00 × 5 ÷ 31 = 4.267.741,94 | 2.656.080 × 10 ÷ 31 = 856.800,00 |
| STAF_PABRIK | 6.825.000 | 6 × 6.825.000 × 1 = 40.950.000 | 0,00 | 3.412.500,00 | 3.412.500,00 | 1.638.000 + 1.515.150 + 221.130 + 122.850 + 819.000 = 4.316.130 | 52.091.130,00 | 40.950.000,00 × 5 ÷ 31 = 6.604.838,71 | 4.316.130 × 10 ÷ 31 = 1.392.300,00 |
| JUAL | 6.825.000 | 6 × 6.825.000 × 1 = 40.950.000 | 0,00 | 3.412.500,00 | 3.412.500,00 | 1.638.000 + 1.515.150 + 221.130 + 122.850 + 819.000 = 4.316.130 | 52.091.130,00 | 40.950.000,00 × 5 ÷ 31 = 6.604.838,71 | 4.316.130 × 10 ÷ 31 = 1.392.300,00 |
| UMUM | 11.550.000 | 12 × 11.550.000 × 1 = 138.600.000 | 0,00 | 11.550.000,00 | 11.550.000,00 | 5.544.000 + 5.128.200 + 748.440 + 415.800 + 2.400.000 = 14.236.440 | 175.936.440,00 | 138.600.000,00 × 5 ÷ 31 = 22.354.838,71 | 14.236.440 × 10 ÷ 31 = 4.592.400,00 |

| Kelompok | Utang THR awal | Akrual | Dibayar | Utang THR akhir | Utang bonus awal | Akrual | Dibayar | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 111.000.000,00 | 10.500.000,00 | 121.500.000,00 | 0,00 | 0,00 | 5.250.000,00 | 0,00 | 5.250.000,00 |
| TIDAK_LANGSUNG | 22.200.000,00 | 2.100.000,00 | 24.300.000,00 | 0,00 | 0,00 | 1.050.000,00 | 0,00 | 1.050.000,00 |
| STAF_PABRIK | 36.075.000,00 | 3.412.500,00 | 39.487.500,00 | 0,00 | 0,00 | 3.412.500,00 | 0,00 | 3.412.500,00 |
| JUAL | 36.075.000,00 | 3.412.500,00 | 39.487.500,00 | 0,00 | 0,00 | 3.412.500,00 | 0,00 | 3.412.500,00 |
| UMUM | 122.100.000,00 | 11.550.000,00 | 133.650.000,00 | 0,00 | 0,00 | 11.550.000,00 | 0,00 | 11.550.000,00 |

### 5.8 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan = (harga − nilai sisa) ÷ umur | Dilepas (harga / akumulasi) | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|---|
| renovasi ruang layanan | 960.000.000 | 380.000.000,00 | 0 | 0 | (960.000.000 − 0) ÷ 96 = 10.000.000,00 | - | 0 | 960.000.000 | 390.000.000,00 | 0 |
| perangkat layanan baru | 192.000.000 | 4.000.000,00 | 0 | 0 | (192.000.000 − 0) ÷ 48 = 4.000.000,00 | - | 0 | 192.000.000 | 8.000.000,00 | 0 |
| kendaraan pemasaran | 240.000.000 | 100.000.000,00 | 0 | 0 | 0 | 240.000.000 / 100.000.000,00 | 150.000.000 − (240.000.000 − 100.000.000,00) = 10.000.000,00 | 0 | 0,00 | 0 |
| peralatan kantor | 36.000.000 | 20.000.000,00 | 0 | 0 | (36.000.000 − 0) ÷ 36 = 1.000.000,00 | - | 0 | 36.000.000 | 21.000.000,00 | 0 |

Sewa: bunga = 882.257.402,63 × 0,01 = 8.822.574,03; liabilitas akhir = 882.257.402,63 + 8.822.574,03 − 30.000.000 = 861.079.976,66; penyusutan hak guna 25.340.483,41; aset hak guna akhir 861.576.435,82; porsi pokok = 30.000.000 − 8.822.574,03 = 21.177.425,97.

Biaya dibayar di muka: amortisasi saldo pembuka = min(6.000.000 ÷ 2; sisa 0) = 0; amortisasi pembayaran baru = 2.000.000; saldo akhir = 20.000.000 + 0 − 2.000.000 = 18.000.000.

Penyusutan per tujuan: PABRIK 39.340.483,41 (ke pool 3), JUAL 0,00, UMUM 1.000.000,00.

### 5.9 Jam layanan, pool, faktor serap, alokasi, biaya langsung (K-30..K-37)
Jam layanan = unit × jam per unit: tiket pesawat 4.200 × 0,25 = 1.050; hotel dan akomodasi darat 2.800 × 0,3 = 840; paket tur grup 420 × 3 = 1.260; visa dan dokumen perjalanan 700 × 1 = 700; perjalanan ibadah 150 × 4 = 600; korporat berkredit 1.300 × 0,5 = 650; jumlah 5.100. Jam sistem: tiket pesawat 84; hotel dan akomodasi darat 84; paket tur grup 42; visa dan dokumen perjalanan 35; perjalanan ibadah 30; korporat berkredit 52; jumlah 327. Unit terjual jumlah 9.570; luas jumlah 280.

Jam tersedia = (20 × 1 + 6) × 8 × 26 = 5.408. Utilisasi = 5.100 ÷ 5.408 = 0,943047337. Faktor serap = min(1; 0,943047337 ÷ 0,85) = 1. Kebutuhan staf (memo) = 5.100 ÷ (8 × 26) = 24,5192 orang.

Bagian mengikuti kegiatan (K-32a): sistem reservasi 3.000 × 9.570 × 1,01507412 = 29.142.777,99; pusat layanan 0 × 5.100 × 1,01507412 = 0,00.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | tiket pesawat | hotel dan akomodasi darat | paket tur grup | visa dan dokumen perjalanan | perjalanan ibadah | korporat berkredit |
|---|---|---|---|---|---|---|---|---|---|---|---|
| upah tidak langsung | 32.266.080,00 | 9.679.824,00 | 22.586.256,00 | 22.586.256,00 | 0,00 | 6.643.016,47 | 5.314.413,18 | 7.971.619,76 | 4.428.677,65 | 3.796.009,41 | 4.112.343,53 |
| gaji staf layanan | 52.091.130,00 | 0,00 | 52.091.130,00 | 52.091.130,00 | 0,00 | 10.724.644,41 | 8.579.715,53 | 12.869.573,29 | 7.149.762,94 | 6.128.368,24 | 6.639.065,59 |
| penyusutan ruang dan peralatan layanan | 39.340.483,41 | 0,00 | 39.340.483,41 | 39.340.483,41 | 0,00 | 5.620.069,06 | 4.215.051,79 | 8.430.103,59 | 2.810.034,53 | 11.240.138,12 | 7.025.086,32 |
| sistem reservasi dan distribusi | 60.904.447,20 | 30.452.223,60 | 30.452.223,60 | 30.452.223,60 | 0,00 | 26.729.224,48 | 17.819.482,98 | 2.672.922,45 | 4.454.870,75 | 954.615,16 | 8.273.331,39 |
| pusat layanan pelanggan | 40.602.964,80 | 16.241.185,92 | 24.361.778,88 | 24.361.778,88 | 0,00 | 8.359.433,93 | 6.687.547,14 | 10.031.320,72 | 5.572.955,95 | 4.776.819,39 | 5.174.887,67 |
| biaya tetap gerbang pembayaran dan bank | 15.226.111,80 | 0,00 | 15.226.111,80 | 15.226.111,80 | 0,00 | 6.682.306,12 | 4.454.870,75 | 668.230,61 | 1.113.717,69 | 238.653,79 | 2.068.332,85 |
| pemeliharaan platform dan konten | 25.376.853,00 | 0,00 | 25.376.853,00 | 25.376.853,00 | 0,00 | 6.518.824,62 | 6.518.824,62 | 3.259.412,31 | 2.716.176,93 | 2.328.151,65 | 4.035.462,86 |
| asuransi dan jaminan usaha perjalanan | 10.150.741,20 | 0,00 | 10.150.741,20 | 10.150.741,20 | 0,00 | 4.454.870,75 | 2.969.913,83 | 445.487,07 | 742.478,46 | 159.102,53 | 1.378.888,56 |
| utilitas dan perawatan ruang layanan | 20.301.482,40 | 0,00 | 20.301.482,40 | 20.301.482,40 | 0,00 | 2.900.211,77 | 2.175.158,83 | 4.350.317,66 | 1.450.105,89 | 5.800.423,54 | 3.625.264,71 |
| **Jumlah** | 296.260.293,81 | 56.373.233,52 | 239.887.060,29 | 239.887.060,29 | 0,00 | 78.632.601,61 | 58.734.978,66 | 50.698.987,46 | 30.438.780,77 | 35.422.281,82 | 42.332.663,48 |

Pool 1 = biaya SDM TIDAK_LANGSUNG 32.266.080,00; pool 2 = SDM STAF_PABRIK 52.091.130,00; pool 3 = penyusutan PABRIK 39.340.483,41; pool 4–9 = dasar × 1,01507412. Alokasi = (variabel + tetap diserap) × basis kanal ÷ jumlah basis. **Beban kapasitas menganggur = 0,00**.

| Kanal | Upah layanan = SDM LANGSUNG × jam kanal ÷ jumlah jam | Overhead alokasi | Bagian kegiatan | Overhead kanal | Blok + hangus | Tur + pihak ketiga | Kartu + kompensasi + selisih + penipuan | Biaya langsung | Laba kotor kanal (memo) |
|---|---|---|---|---|---|---|---|---|---|
| tiket pesawat | 200.390.400,00 × 1.050 ÷ 5.100 = 41.256.847,06 | 78.632.601,61 | 12.789.933,91 | 91.422.535,52 | 5.670.000,00 | 0,00 | 88.410.000,00 | 226.759.382,58 | -53.772.382,58 |
| hotel dan akomodasi darat | 200.390.400,00 × 840 ÷ 5.100 = 33.005.477,65 | 58.734.978,66 | 8.526.622,61 | 67.261.601,26 | 0,00 | 0,00 | 30.240.000,00 | 130.507.078,91 | 147.196.921,09 |
| paket tur grup | 200.390.400,00 × 1.260 ÷ 5.100 = 49.508.216,47 | 50.698.987,46 | 1.278.993,39 | 51.977.980,86 | 1.233.879.532,21 | 1.200.548.463,21 | 11.340.000,00 | 2.547.254.192,74 | 1.030.345.807,26 |
| visa dan dokumen perjalanan | 200.390.400,00 × 700 ÷ 5.100 = 27.504.564,71 | 30.438.780,77 | 2.131.655,65 | 32.570.436,42 | 0,00 | 28.422.075,36 | 0,00 | 88.497.076,49 | -82.897.076,49 |
| perjalanan ibadah | 200.390.400,00 × 600 ÷ 5.100 = 23.575.341,18 | 35.422.281,82 | 456.783,35 | 35.879.065,18 | 1.779.939.666,76 | 1.723.595.855,76 | 0,00 | 3.562.989.928,87 | 847.010.071,13 |
| korporat berkredit | 200.390.400,00 × 650 ÷ 5.100 = 25.539.952,94 | 42.332.663,48 | 3.958.789,07 | 46.291.452,55 | 1.624.500,00 | 0,00 | 10.847.200,00 | 84.303.105,49 | 41.692.894,51 |

**Beban pokok penjualan** = Σ biaya langsung 6.640.310.765,08 + menganggur 0,00 = **6.640.310.765,08**.

### 5.10 Laba rugi (K-40..K-45, K-100, K-83..K-87)
- Pengiriman (K-40) = 700 × 15.000 = 10.500.000,00; komisi dibayar (K-41) = 3.577.600.000,00 × 3% + 4.410.000.000,00 × 2% = 195.528.000,00; promosi = 50.000.000 × 1,01507412 = 50.753.706,00; listing 10.000.000; beban penjualan khusus engine 13.000.000; beban promo engine 88.200.000,00.
- Piutang korporat berkredit = (tagihan kredit 1.801.800.000,00 + PPN di dalamnya 10.702.692,00) × 30 ÷ 31 = 1.754.034.863,23; PPN di dalam tagihan kredit (K-20) = (komisi neto 86.996.000,00 + biaya layanan 52.000.000,00) × porsi kredit 70% × porsi kena PPN 100% × 11%; cadangan 1% = 17.540.348,63; beban kerugian piutang = 17.540.348,63 − 16.432.029,90 = 1.108.318,73.
- **Beban penjualan** = 10.500.000,00 + 195.528.000,00 + 50.753.706,00 + 10.000.000 + SDM JUAL 52.091.130,00 + penyusutan JUAL 0,00 + kerugian piutang 1.108.318,73 + beban promo 88.200.000,00 + khusus engine 13.000.000 = **421.181.154,73**.
- Beban umum tunai = jumlah dasar 61.000.000 × 1,01507412 = 61.919.521,32. **Beban umum** = 61.919.521,32 + SDM UMUM 175.936.440,00 + penyusutan UMUM 1.000.000,00 + imbalan kerja 12.000.000 + amortisasi dibayar di muka 2.000.000 + biaya bersama 5.000.000 = **257.855.961,32**.
- **Lain-lain** = laba pelepasan register 10.000.000,00 + lain-lain 0 − provisi 3.000.000 = **7.000.000,00**.
- **Laba kotor** = 8.569.887.000,00 − 6.640.310.765,08 = 1.929.576.234,92. **Laba usaha** = 8.569.887.000,00 − 6.640.310.765,08 − 421.181.154,73 − 257.855.961,32 + 7.000.000,00 = **1.257.539.118,86**.
- Penyusutan total (K-101) = register 15.000.000,00 + hak guna 25.340.483,41 = 40.340.483,41; EBITDA = 1.297.879.602,27.
- Beban keuangan = bunga kredit investasi 2.900.000.000 × 10% ÷ 12 = 24.166.666,67 + bunga rekening koran 0,00 × 12% ÷ 12 = 0,00 + bunga sewa 8.822.574,03 − pendapatan bunga 2.000.000 = **30.989.240,69**.
- **Laba sebelum pajak** = 1.257.539.118,86 − 30.989.240,69 = **1.226.549.878,17**.
- PPh (K-83): penghasilan kena pajak kumulatif = 2.523.234.766,20 + koreksi 15.000.000 − rugi fiskal awal 100.000.000 = 2.438.234.766,20; PPh tahun berjalan = 22% × itu = 536.411.648,56; beban pajak kini = 536.411.648,56 − 265.470.675,37 = **270.940.973,20**.
- Pajak tangguhan (K-85): beban = saldo bulan lalu 2.000.000 − saldo bulan ini -3.000.000 = 5.000.000.
- **Laba bersih** = 1.226.549.878,17 − 270.940.973,20 − 5.000.000 = **950.608.904,97**. Penghasilan komprehensif lain -15.000.000; laba komprehensif 935.608.904,97.

### 5.11 PPN (K-80..K-82) dan utang PPh (K-84)
- Dasar PPN keluaran per kanal (agen: komisi neto + layanan; prinsipal: NTB − refund) × porsi kena PPN: tiket pesawat 270.312.000,00 × 100%; hotel dan akomodasi darat 315.504.000,00 × 100%; paket tur grup 3.666.600.000,00 × 100%; visa dan dokumen perjalanan 22.400.000,00 × 100%; perjalanan ibadah 4.410.000.000,00 × 50%; korporat berkredit 138.996.000,00 × 100%. PPN keluaran = jumlah × 11% = 728.069.320,00.
- Pool tunai engine (K-66) = pool 4–9 bagian dasar 172.562.600,40 + bagian kegiatan 29.142.777,99 = 201.705.378,39.
- Dasar pembelian non-bahan = beban umum tunai 61.919.521,32 + pool tunai 201.705.378,39 + pengiriman 10.500.000,00 + promosi 50.753.706,00 + listing 10.000.000 + khusus engine 13.000.000 = 347.878.605,71.
- PPN masukan = (engine 5.724.495.265,29 + non-bahan 347.878.605,71 + capex 0) × 11% × 90% = 601.165.013,23.
- Setoran = saldo kurang bayar bulan lalu bila positif = 0,00. **Saldo PPN** = -7.631.608,34 + 728.069.320,00 − 601.165.013,23 − 0,00 = **119.272.698,43** (kurang bayar).
- **Utang PPh** = 170.470.675,37 + 270.940.973,20 − PPh 25 60.000.000 − PPh 29 25.000.000 = **356.411.648,56**.

### 5.12 Modal kerja (K-90..K-96)
- Utang usaha bahan = 0 (pembelian bahan lapis umum nol). Utang lain-lain = 347.878.605,71 × 1,099 × 20 ÷ 31 = 246.657.153,34. Akrual = (61.919.521,32 + 201.705.378,39) × 5 ÷ 31 = 42.520.145,11.
- Liabilitas imbalan kerja = 394.000.000 + 12.000.000 − 0 + 15.000.000 = 421.000.000. Provisi = 33.000.000 + 3.000.000 − 5.000.000 = 31.000.000.
- **Aset modal kerja** = piutang 1.754.034.863,23 − cadangan 17.540.348,63 + persediaan blok 2.403.867.258,36 + deposit 0,00 + piutang refund 245.419.354,84 + kasbon 403.364.259,83 + dibayar di muka 18.000.000 = **4.807.145.387,61**.
- Liabilitas operasi lain engine = titipan 1.291.781.922,58 + utang pemasok 769.775.458,06 + utang biaya 4.627.833.232,79 + uang muka engine 8.970.967.741,94 + jamaah 1.750.000.000,00 + pungutan 325.161.290,32 + poin 128.365.000,00 + dompet 245.225.806,45 = 18.109.110.452,14.
- **Liabilitas modal kerja** = utang lain 246.657.153,34 + akrual 42.520.145,11 + THR 0,00 + gaji 67.470.967,74 + BPJS 12.517.800,00 + bonus 24.675.000,00 + imbalan kerja 421.000.000 + utang PPh 356.411.648,56 + saldo PPN 119.272.698,43 + provisi 31.000.000 + engine 18.109.110.452,14 = **19.430.635.865,32**.

### 5.13 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = laba bersih 950.608.904,97 + penyusutan 40.340.483,41 + beban pajak tangguhan 5.000.000 − laba pelepasan 10.000.000,00 − kenaikan aset modal kerja (4.807.145.387,61 − 4.807.079.118,00) − kenaikan kas dibatasi (2.268.766.696,77 − 3.426.290.328,57) + kenaikan liabilitas modal kerja (19.430.635.865,32 − 21.014.537.164,62) − pengukuran kembali nonkas 15.000.000 = **544.505.451,26**.
- **Investasi** = hasil pelepasan 150.000.000 − capex 0 = **150.000.000**.
- **Pendanaan sebelum rekening koran** = pencairan 500.000.000 − angsuran 50.000.000 − pokok sewa 21.177.425,97 + setoran modal 0 − dividen 1.500.000.000 = **-1.071.177.425,97**.
- Kas sebelum rekening koran = 19.927.022.414,12 + 544.505.451,26 + 150.000.000 + -1.071.177.425,97 = 19.550.350.439,41; di atas kas minimum dan saldo rekening koran nol: tidak ada penarikan atau pelunasan. Saldo rekening koran akhir 0,00.
- **Pendanaan** = -1.071.177.425,97; arus kas bersih = -376.671.974,71; **kas akhir = 19.550.350.439,41**.

### 5.14 Neraca (K-102)
- **Jumlah aset** = kas 19.550.350.439,41 + aset modal kerja 4.807.145.387,61 + aset tetap register (1.188.000.000 − 419.000.000,00) + AdP 0 + hak guna 861.576.435,82 + kas dibatasi 2.268.766.696,77 + pajak tangguhan -3.000.000 = **28.253.838.959,61**.
- **Jumlah liabilitas** = liabilitas modal kerja 19.430.635.865,32 + kredit investasi 3.350.000.000 + rekening koran 0,00 + liabilitas sewa 861.079.976,66 = **23.641.715.841,98**.
- **Ekuitas** = modal 3.000.000.000 + saldo laba (2.176.514.212,66 + 950.608.904,97 − 1.500.000.000 = 1.627.123.117,64) + akumulasi OCI -15.000.000 = **4.612.123.117,64**. Aset − liabilitas − ekuitas = 0,00.

## 6. Ringkasan pos laporan (sama dengan `kunci.csv`, dibulatkan)

| Pos | Label | Januari | Februari | Maret |
|---|---|---|---|---|
| L1.13.PPH_YTD | PPh badan tahun berjalan | 128.869.310 | 265.470.675 | 536.411.649 |
| L1.13.PPH | Beban PPh badan bulan ini | 128.869.310 | 136.601.366 | 270.940.973 |
| L1.13.PAJAK_TANGGUHAN | Beban (manfaat) pajak tangguhan | 4.000.000 | 4.000.000 | 5.000.000 |
| L1.13.UTANG_PPH | Utang (lebih bayar) PPh badan | 93.869.310 | 170.470.675 | 356.411.649 |
| L1.13.PPH_FINAL | Beban PPh final | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | Utang (dibayar di muka) PPh final | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | PPN keluaran | 524.238.440 | 539.918.280 | 728.069.320 |
| L1.13.DASAR_BELI_LAIN | Pembelian non-bahan kena PPN | 374.464.400 | 364.969.066 | 347.878.606 |
| L1.13.PPN_MASUKAN | PPN masukan | 500.288.821 | 547.549.888 | 601.165.013 |
| L1.13.SETOR_PPN | Setoran PPN | 120.000.000 | 23.949.619 | 0 |
| L1.13.SALDO_PPN | Saldo PPN kurang (lebih) bayar | 23.949.619 | -7.631.608 | 119.272.698 |
| L1.13.OCI_UKUR_ULANG | OCI pengukuran kembali imbalan kerja | 0 | 0 | -15.000.000 |
| L1.13.OCI_LINDUNG | OCI lindung nilai arus kas | 0 | 0 | 0 |
| L1.13.OCI | Penghasilan komprehensif lain | 0 | 0 | -15.000.000 |
| L1.13.AKUM_OCI | Akumulasi penghasilan komprehensif lain | 0 | 0 | -15.000.000 |
| L1.13.MODAL | Modal disetor | 3.000.000.000 | 3.000.000.000 | 3.000.000.000 |
| L1.13.SALDO_LABA | Saldo laba | 1.701.200.280 | 2.176.514.213 | 1.627.123.118 |
| L1.15.PENDAPATAN | Pendapatan bersih | 6.023.854.000 | 5.880.728.000 | 8.569.887.000 |
| L1.15.HPP | Beban pokok penjualan | 4.709.465.750 | 4.624.316.795 | 6.640.310.765 |
| L1.15.LABA_KOTOR | Laba kotor | 1.314.388.250 | 1.256.411.205 | 1.929.576.235 |
| L1.15.BEBAN_JUAL | Beban penjualan | 342.438.221 | 349.364.669 | 421.181.155 |
| L1.15.BEBAN_UMUM | Beban umum dan administrasi | 260.180.440 | 260.547.904 | 257.855.961 |
| L1.15.LAIN | Pendapatan (beban) lain-lain | -3.000.000 | -8.000.000 | 7.000.000 |
| L1.15.EBIT | Laba usaha | 708.769.589 | 638.498.632 | 1.257.539.119 |
| L1.15.PENY_TOTAL | Penyusutan | 13.000.000 | 42.340.483 | 40.340.483 |
| L1.15.EBITDA | Laba usaha sebelum penyusutan (EBITDA) | 721.769.589 | 680.839.115 | 1.297.879.602 |
| L1.15.KEUANGAN | Beban keuangan bersih | 28.000.000 | 22.583.333 | 30.989.241 |
| L1.15.LSP | Laba sebelum pajak | 680.769.589 | 615.915.299 | 1.226.549.878 |
| L1.15.LABA_BERSIH | Laba bersih | 547.900.280 | 475.313.933 | 950.608.905 |
| L1.15.LABA_KOMPREHENSIF | Laba komprehensif | 547.900.280 | 475.313.933 | 935.608.905 |
| L1.15.KAS | Kas dan setara kas | 15.680.928.896 | 19.927.022.414 | 19.550.350.439 |
| L1.15.MK_ASET | Aset modal kerja | 3.667.972.919 | 4.807.079.118 | 4.807.145.388 |
| L1.15.MK_LIAB | Liabilitas modal kerja | 16.337.634.645 | 21.014.537.165 | 19.430.635.865 |
| L1.15.TOTAL_ASET | Jumlah aset | 23.988.834.925 | 29.973.308.780 | 28.253.838.960 |
| L1.15.TOTAL_LIAB | Jumlah liabilitas | 19.287.634.645 | 24.796.794.567 | 23.641.715.842 |
| L1.15.EKUITAS | Ekuitas | 4.701.200.280 | 5.176.514.213 | 4.612.123.118 |
| L1.15.AK_OPERASI | Arus kas operasi | 350.928.896 | 4.398.093.518 | 544.505.451 |
| L1.15.AK_INVESTASI | Arus kas investasi | -120.000.000 | -72.000.000 | 150.000.000 |
| L1.15.AK_PENDANAAN_DASAR | Arus kas pendanaan sebelum rekening koran | -50.000.000 | -80.000.000 | -1.071.177.426 |
| L1.15.AK_PENDANAAN | Arus kas pendanaan | -550.000.000 | -80.000.000 | -1.071.177.426 |
| L1.15.ARUS_KAS_BERSIH | Arus kas bersih | -319.071.104 | 4.246.093.518 | -376.671.975 |

## 7. Pemeriksaan identitas (semua harus nol)

| Identitas | Januari | Februari | Maret |
|---|---|---|---|
| aset - liabilitas - ekuitas | 0 | 0 | 0 |
| kas awal + arus kas bersih - kas akhir | 0 | 0 | 0 |
| mutasi liabilitas poin tiket pesawat | 0 | 0 | 0 |
| pendapatan neto = sebelum imbalan - pengurang tiket pesawat | 0 | 0 | 0 |
| mutasi piutang refund tiket pesawat | 0 | 0 | 0 |
| mutasi dana titipan tiket pesawat | 0 | 0 | 0 |
| dana titipan = target (setoran tidak terpotong) tiket pesawat | 0 | 0 | 0 |
| utang pemasok = kewajiban baru x hari / hari kalender tiket pesawat | 0 | 0 | 0 |
| mutasi dana jamaah tiket pesawat | 0 | 0 | 0 |
| cek struktur kas dibatasi tiket pesawat | 0 | 0 | 0 |
| utang pungutan = pungutan x hari / hari kalender tiket pesawat | 0 | 0 | 0 |
| mutasi stok blok tiket pesawat | 0 | 0 | 0 |
| saldo Rp blok = stok x harga rata-rata tiket pesawat | 0 | 0 | 0 |
| target stok blok tercapai tiket pesawat | 0 | 0 | 0 |
| mutasi deposit tiket pesawat | 0 | 0 | 0 |
| mutasi liabilitas poin hotel dan akomodasi darat | 0 | 0 | 0 |
| pendapatan neto = sebelum imbalan - pengurang hotel dan akomodasi darat | 0 | 0 | 0 |
| mutasi piutang refund hotel dan akomodasi darat | 0 | 0 | 0 |
| mutasi dana titipan hotel dan akomodasi darat | 0 | 0 | 0 |
| dana titipan = target (setoran tidak terpotong) hotel dan akomodasi darat | 0 | 0 | 0 |
| utang pemasok = kewajiban baru x hari / hari kalender hotel dan akomodasi darat | 0 | 0 | 0 |
| mutasi dana jamaah hotel dan akomodasi darat | 0 | 0 | 0 |
| cek struktur kas dibatasi hotel dan akomodasi darat | 0 | 0 | 0 |
| utang pungutan = pungutan x hari / hari kalender hotel dan akomodasi darat | 0 | 0 | 0 |
| mutasi stok blok hotel dan akomodasi darat | 0 | 0 | 0 |
| saldo Rp blok = stok x harga rata-rata hotel dan akomodasi darat | 0 | 0 | 0 |
| target stok blok tercapai hotel dan akomodasi darat | 0 | 0 | 0 |
| mutasi deposit hotel dan akomodasi darat | 0 | 0 | 0 |
| mutasi liabilitas poin paket tur grup | 0 | 0 | 0 |
| pendapatan neto = sebelum imbalan - pengurang paket tur grup | 0 | 0 | 0 |
| mutasi piutang refund paket tur grup | 0 | 0 | 0 |
| mutasi dana titipan paket tur grup | 0 | 0 | 0 |
| dana titipan = target (setoran tidak terpotong) paket tur grup | 0 | 0 | 0 |
| utang pemasok = kewajiban baru x hari / hari kalender paket tur grup | 0 | 0 | 0 |
| mutasi dana jamaah paket tur grup | 0 | 0 | 0 |
| cek struktur kas dibatasi paket tur grup | 0 | 0 | 0 |
| utang pungutan = pungutan x hari / hari kalender paket tur grup | 0 | 0 | 0 |
| mutasi stok blok paket tur grup | 0 | 0 | 0 |
| saldo Rp blok = stok x harga rata-rata paket tur grup | 0 | 0 | 0 |
| target stok blok tercapai paket tur grup | 0 | 0 | 0 |
| mutasi deposit paket tur grup | 0 | 0 | 0 |
| mutasi liabilitas poin visa dan dokumen perjalanan | 0 | 0 | 0 |
| pendapatan neto = sebelum imbalan - pengurang visa dan dokumen perjalanan | 0 | 0 | 0 |
| mutasi piutang refund visa dan dokumen perjalanan | 0 | 0 | 0 |
| mutasi dana titipan visa dan dokumen perjalanan | 0 | 0 | 0 |
| dana titipan = target (setoran tidak terpotong) visa dan dokumen perjalanan | 0 | 0 | 0 |
| utang pemasok = kewajiban baru x hari / hari kalender visa dan dokumen perjalanan | 0 | 0 | 0 |
| mutasi dana jamaah visa dan dokumen perjalanan | 0 | 0 | 0 |
| cek struktur kas dibatasi visa dan dokumen perjalanan | 0 | 0 | 0 |
| utang pungutan = pungutan x hari / hari kalender visa dan dokumen perjalanan | 0 | 0 | 0 |
| mutasi stok blok visa dan dokumen perjalanan | 0 | 0 | 0 |
| saldo Rp blok = stok x harga rata-rata visa dan dokumen perjalanan | 0 | 0 | 0 |
| target stok blok tercapai visa dan dokumen perjalanan | 0 | 0 | 0 |
| mutasi deposit visa dan dokumen perjalanan | 0 | 0 | 0 |
| mutasi liabilitas poin perjalanan ibadah | 0 | 0 | 0 |
| pendapatan neto = sebelum imbalan - pengurang perjalanan ibadah | 0 | 0 | 0 |
| mutasi piutang refund perjalanan ibadah | 0 | 0 | 0 |
| mutasi dana titipan perjalanan ibadah | 0 | 0 | 0 |
| dana titipan = target (setoran tidak terpotong) perjalanan ibadah | 0 | 0 | 0 |
| utang pemasok = kewajiban baru x hari / hari kalender perjalanan ibadah | 0 | 0 | 0 |
| mutasi dana jamaah perjalanan ibadah | 0 | 0 | 0 |
| cek struktur kas dibatasi perjalanan ibadah | 0 | 0 | 0 |
| utang pungutan = pungutan x hari / hari kalender perjalanan ibadah | 0 | 0 | 0 |
| mutasi stok blok perjalanan ibadah | 0 | 0 | 0 |
| saldo Rp blok = stok x harga rata-rata perjalanan ibadah | 0 | 0 | 0 |
| target stok blok tercapai perjalanan ibadah | 0 | 0 | 0 |
| mutasi deposit perjalanan ibadah | 0 | 0 | 0 |
| mutasi liabilitas poin korporat berkredit | 0 | 0 | 0 |
| pendapatan neto = sebelum imbalan - pengurang korporat berkredit | 0 | 0 | 0 |
| mutasi piutang refund korporat berkredit | 0 | 0 | 0 |
| mutasi dana titipan korporat berkredit | 0 | 0 | 0 |
| dana titipan = target (setoran tidak terpotong) korporat berkredit | 0 | 0 | 0 |
| utang pemasok = kewajiban baru x hari / hari kalender korporat berkredit | 0 | 0 | 0 |
| mutasi dana jamaah korporat berkredit | 0 | 0 | 0 |
| cek struktur kas dibatasi korporat berkredit | 0 | 0 | 0 |
| utang pungutan = pungutan x hari / hari kalender korporat berkredit | 0 | 0 | 0 |
| mutasi stok blok korporat berkredit | 0 | 0 | 0 |
| saldo Rp blok = stok x harga rata-rata korporat berkredit | 0 | 0 | 0 |
| target stok blok tercapai korporat berkredit | 0 | 0 | 0 |
| mutasi deposit korporat berkredit | 0 | 0 | 0 |
| pool (bagian dasar) - (alokasi + menganggur) | 0 | 0 | 0 |
| bagian mengikuti kegiatan - dibebankan ke kanal | 0 | 0 | 0 |
| kontrol K-37: overhead kanal + menganggur - (pool + mengikuti kegiatan) | 0 | 0 | 0 |
| SDM LANGSUNG - upah layanan kanal | 0 | 0 | 0 |
| pendapatan bersih - (komponen pendapatan) | 0 | 0 | 0 |

255 butir, semua nol dalam pecahan penuh. Selain itu, di `tulis.py`: `tb_awal.csv` berjumlah nol dan selaras dengan `saldo_awal.csv`; jumlah semua baris `AKUN:` (tanpa `IDLE`) + saldo laba pembuka − dividen kumulatif = nol tiap bulan; jumlah akun laba rugi = −laba bersih kumulatif; `AKUN:UTANG_PPN` + `AKUN:PPN_MASUK` = −saldo PPN; `AKUN:UTANG_PPH` + `AKUN:PPH25` = −utang PPh.

## 8. Bukti syarat skenario (bagian P)

| Syarat | Bukti |
|---|---|
| 1 | Tiga bulan BP; 6 kanal, 2 peran, 5 komponen, 9 pool berurutan seperti tabel K-32; hari libur 5 / 4 / 5. |
| 2 | Peran dan pelanggan menurut kontrak persis tabel bagian P (isian `L3.OPS67.PERAN_KANAL` dan `PELANGGAN_KONTRAK_KANAL`, periode `*`). Unit dan nilai per unit tidak nol di semua sel. NTB prinsipal: paket tur 2.700.000.000 / 3.240.000.000 / 3.780.000.000; ibadah 3.000.000.000 / 2.400.000.000 / 4.500.000.000. |
| 3 | Komisi tidak nol di keempat kanal agen; insentif volume di tiket pesawat, hotel, korporat; biaya layanan di tiket pesawat dan korporat. Pembatalan di tiga kanal agen (tiket 4%, hotel 5%, korporat 3%) dengan porsi komisi dibalik 50% / 80% / 60%. |
| 4 | Pembatalan paket tur 3%, ibadah 2%. |
| 5 | Poin terbit, ditebus, kedaluwarsa tidak nol di tiket pesawat (agen; saldo awal 40.000.000) dan paket tur (prinsipal; saldo awal 20.000.000). |
| 6 | Promo di tiket pesawat, visa, paket tur (PENGGUNA) dan hotel (MERCHANT). Insentif mitra di hotel dan korporat (MERCHANT) dan paket tur (PENGGUNA). Batas mengikat: visa Februari, imbalan 24.000.000,00 > pendapatan sebelum imbalan 16.000.000,00. Hotel: pendapatan sebelum imbalan 281.700.000 / 247.896.000 / 315.504.000 > insentif mitra 33.750.000 / 29.700.000 / 37.800.000. Pengurang prinsipal tidak nol: paket tur 64.800.000 / 77.760.000 / 90.720.000. |
| 7 | Porsi kredit 70% hanya di korporat berkredit (kanal lain kosong). Hari piutang 30 di korporat. Porsi kena PPN tidak nol di semua kanal (ibadah 50%). Biaya kartu di korporat, tiket pesawat, hotel. |
| 8 | Hari titipan, hari kredit refund, hari utang pemasok tidak nol di keempat kanal agen. Porsi penampung 1 di tiket pesawat dan korporat (keduanya berpembatalan) dan ibadah; kosong di hotel dan visa. Setoran dana titipan terkecil 389.751.152; setoran utang pemasok korporat 1.562.825.239 / 1.431.697.761 / 1.655.863.142; setoran pungutan 589.677.419 / 517.822.581 / 609.338.710: semuanya positif, batas nol tidak terpicu. |
| 9 | Dana jamaah: saldo awal 4.000.000.000, porsi 50%. Januari setoran 800.000.000 < kebutuhan 1.500.000.000 < saldo awal + setoran 4.800.000.000 (juga Februari dan Maret). |
| 10 | Hari bayar sebelum berangkat 20 (paket tur) dan 45 (ibadah). Dompet di tiket pesawat dan hotel. Pungutan 10% dan 15 hari di tiket pesawat. |
| 11 | Blok prinsipal: tarif net 3.000.000 dan 12.000.000 (biaya per unit awal 2.900.000 dan 11.500.000); hari stok 15 dan 30; porsi hangus 2% dan 1%. Pembelian blok terkecil 133,3331 unit. Unit dipakai paket tur 291 / 349,2 / 407,4; ibadah 98 / 78,4 / 147. Stok blok pembuka agen 50 / 30 / 10 / 20; porsi hangus 10% (tiket) dan 5% (korporat). Kuota diisi untuk kanal prinsipal (memo). |
| 12 | Deposit paket tur: saldo awal 300.000.000, porsi 30%, dibayar Februari 200.000.000. Februari deposit dipakai dibatasi saldo (218.329.032,26 < 361.675.451,61). |
| 13 | Biaya per unit 5 komponen di paket tur dan 4 di ibadah. Pihak ketiga di visa (agen), ibadah, dan paket tur. Kompensasi di paket tur dan hotel; selisih tarif di tiket pesawat (agen); penipuan di tiket pesawat dan korporat. Hari kasbon 5 dan hari utang biaya 20 / 25 di kedua kanal prinsipal. |
| 14 | Orang LANGSUNG 20, gaji 5.500.000 + 500.000, jam kerja 8, pemandu harian 6, tarif jam 25.000. Jam staf per unit 0,25 / 0,3 / 3 / 1 / 4 / 0,5. Porsi biaya bersama 1. |
| 15 | Enam dasar pool tunai tidak nol. SDM TIDAK_LANGSUNG dan STAF_PABRIK tidak nol; renovasi ruang layanan dan perangkat layanan baru bertujuan PABRIK, sewa kantor layanan PABRIK. Jam sistem per unit 0,02 / 0,03 / 0,10 / 0,05 / 0,20 / 0,04 (rasio terhadap jam staf berbeda-beda). Luas diisi enam kanal. Porsi variabel hanya pool 1, 4, 5. |
| 16 | Tarif sistem reservasi 3.000 di semua bulan; tarif pusat layanan 8.000 Januari dan Februari, kosong Maret. |
| 17 | Faktor serap 0,924556 / 0,93915 / 1; beban kapasitas menganggur 15.780.832,38 / 14.559.094,62 / 0,00. |
| 18 | Tidak ada shift. |
| 19 | Inflasi 0,4% / 0,6% / 0,5%; kenaikan upah 5% di Januari. |
| 20 | Beban penjualan khusus engine di hotel dan tiket pesawat. Porsi internal kosong. Uang muka lapis umum kosong. Pengiriman (visa) dan komisi dibayar (paket tur, ibadah) diisi. |
| 21 | Input L1.17 kosong. Neraca pembuka seimbang termasuk semua saldo engine; kas dibatasi pembuka = porsi × (titipan − piutang refund + jamaah): tiket 400.000.000, ibadah 4.000.000.000, korporat 58.000.000. |
| 22 | Saldo PPN 23.949.619 / -7.631.608 / 119.272.698: Februari **lebih bayar**, tetap di liabilitas modal kerja sebagai angka negatif; Maret tidak ada setoran. Utang PPh 93.869.310 / 170.470.675 / 356.411.649. Saldo pajak tangguhan Maret -3.000.000 mengurangi jumlah aset. |

Pembagi wajib tidak nol (diuji `assert` di `hitung.py`): stok blok awal + pembelian di setiap kanal dan bulan; jam tersedia; jumlah jam layanan, unit terjual, jam sistem, luas; utilisasi normal; NTB dan unit setiap kanal; NTB setiap peran; jumlah unit blok dipakai; laba kotor setiap kanal.
