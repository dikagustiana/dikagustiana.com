# KUNCI OPS-46: skenario rekaan kontraktor bangunan dan sipil (REKAAN)

Semua angka di berkas ini REKAAN. Dihitung tangan (skrip aritmetika penyusun, pecahan penuh) dari `KEBIJAKAN.md` OPS-46, tanpa melihat rumus registry atau hasil mesin. Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Tanda koma adalah desimal, titik pemisah ribuan. Singkatan proyek di tabel: GD = gedung dan perumahan, SJ = sipil jalan dan jembatan, MEP = MEP dan interior, DB = design and build.

## 1. Cerita bisnis

Sebuah kontraktor rekaan mengerjakan empat proyek. **Gedung dan perumahan** (pemilik: pengembang properti) ditandatangani Maret 2026, kira-kira setengah jalan, dan **merugi**: estimasi biaya sisa naik 25% di atas anggaran sehingga EAC melampaui nilai kontrak dan provisi kerugian kontrak sudah dibentuk; uang muka tinggal sedikit sehingga pelunasan uang muka dari termin Januari terbatas oleh saldo. Ada pekerjaan tambah (VO) di Januari dan Februari, sebagian belum sah tertulis, dan pekerjaan kurang di Februari; proyek ini terlambat dua minggu di Februari dan seminggu di Maret. **Sipil jalan dan jembatan** (pemilik: pemerintah, kontrak harga langsung) hampir selesai: pekerjaan sisa habis Februari, Maret tanpa volume tetapi lokasi masih dijaga, alat didemobilisasi, cacat daftar serah terima diperbaiki dari provisi pemeliharaan, dan serah terima akhir Maret mencairkan seluruh retensi bersama termin terakhir sehingga posisinya berbalik menjadi liabilitas kontrak. **MEP dan interior** (pemilik: kontraktor utama pemberi subkon) ditandatangani Januari dengan uang muka 20%, memakai RAB, sebagian pekerjaan disubkonkan, dan ada VO berharga baru di Maret. **Design and build** (pemilik swasta, lump sum) ditandatangani Februari, dimobilisasi Februari, dan mulai bekerja di lokasi Februari.

Januari adalah bulan sepi: utilisasi perancah (sumber daya penentu) di bawah kapasitas normal sehingga ada beban kapasitas menganggur; kas berlebih melunasi rekening koran. Februari bonus dibayar dan sewa gudang dan base camp dimulai, alat angkat baru siap pakai. Maret THR dan dividen dibayar, kendaraan operasional lapangan yang sudah habis disusutkan dijual, piutang pemerintah (hari piutang 60) melonjak karena termin terakhir dan retensi, sehingga rekening koran ditarik lagi. PPh badan lebih bayar sejak Februari dan saldo pajak tangguhan Maret menjadi liabilitas (negatif).

## 2. Angka masukan dalam bahasa biasa

### Kalender (K-05) dan indeks (K-07)
| Bulan | Hari kalender | Libur dan hari tidak bekerja | Hari kerja | Inflasi bulan itu | Indeks inflasi | Kenaikan upah | Indeks upah |
|---|---|---|---|---|---|---|---|
| Januari | 31 | 6 | 25 | 0,4% | 1,004 | 6% | 1,06 |
| Februari | 28 | 5 | 23 | 0,3% | 1,007012 | 0% | 1,06 |
| Maret | 31 | 6 | 25 | 0,5% | 1,01204706 | 0% | 1,06 |

Semua input skenario (L1.17) kosong. Tidak ada valuta asing. Blok K-17 kosong. Ongkos kirim (K-40) dan uang muka pelanggan lapis umum (K-93) kosong.

### Material: koefisien analisa harga satuan, harga, stok (K-10, K-20..K-23)
| Material | Harga acuan | Harga beli Jan / Feb / Mar | Waste | Hari stok | Stok awal | Biaya per satuan awal | Saldo awal Rp | Porsi usang | Cadangan usang awal |
|---|---|---|---|---|---|---|---|---|---|
| semen dan beton siap pakai | 1.100.000 | 1.150.000 / 1.150.000 / 1.180.000 | 3% | 5 | 120 | 1.080.000 | 129.600.000 | 0% | 0 |
| baja tulangan | 14.000 | 14.500 / 14.600 / 14.600 | 5% | 15 | 20.000 | 13.800 | 276.000.000 | 0% | 0 |
| kayu dan bekisting | 180.000 | 175.000 / 175.000 / 175.000 | 0% | 10 | 800 | 170.000 | 136.000.000 | 5% | 4.000.000 |
| bata dan blok | 95.000 | 98.000 / 98.000 / 98.000 | 4% | 10 | 1.500 | 92.000 | 138.000.000 | 0% | 0 |
| keramik dan lapisan akhir | 160.000 | 155.000 / 155.000 / 158.000 | 5% | 15 | 600 | 150.000 | 90.000.000 | 0% | 0 |
| kabel dan pipa | 45.000 | 47.000 / 47.000 / 47.000 | 2% | 20 | 3.000 | 44.000 | 132.000.000 | 0% | 0 |
| aspal dan agregat | 900.000 | 950.000 / 950.000 / 960.000 | 2% | 7 | 400 | 880.000 | 352.000.000 | 0% | 0 |
| cat dan pelapis | 60.000 | 62.000 / 62.000 / 62.000 | 0% | 30 | 500 | 58.000 | 29.000.000 | 2% | 300.000 |

| Item | Basis upah | Koefisien bahan per satuan item | Biaya bahan anggaran per satuan | Hari orang per satuan | Jam orang per satuan (× 8) | Tarif borongan |
|---|---|---|---|---|---|---|
| persiapan dan tanah | BORONG | semen dan beton siap pakai 0,02; kayu dan bekisting 0,1 | 0,02 × 1.100.000 + 0,1 × 180.000 = 40.000 | 0,05 | 0,4 | 30.000 |
| pondasi dan struktur | JAM | semen dan beton siap pakai 1,05; baja tulangan 120; kayu dan bekisting 6 | 1,05 × 1.100.000 + 120 × 14.000 + 6 × 180.000 = 3.915.000 | 1,2 | 9,6 | 0 |
| arsitektur dan finishing | BORONG | semen dan beton siap pakai 0,03; bata dan blok 1; keramik dan lapisan akhir 1,05; cat dan pelapis 0,3 | 0,03 × 1.100.000 + 1 × 95.000 + 1,05 × 160.000 + 0,3 × 60.000 = 314.000 | 0,25 | 2 | 95.000 |
| mekanikal dan elektrikal | BULANAN | kabel dan pipa 1,1; cat dan pelapis 0,02 | 1,1 × 45.000 + 0,02 × 60.000 = 50.700 | 0,08 | 0,64 | 0 |
| pekerjaan luar dan sipil | JAM | semen dan beton siap pakai 0,05; baja tulangan 2; aspal dan agregat 0,12 | 0,05 × 1.100.000 + 2 × 14.000 + 0,12 × 900.000 = 191.000 | 0,05 | 0,4 | 0 |

### Proyek: anggaran dan kontrak (K-10..K-12), sama untuk ketiga bulan
| Proyek | Kelas pemilik | Tanda kontrak | Serah terima akhir | Markup | Potongan negosiasi | Nilai kontrak langsung | Anggaran overhead lapangan | Uang muka | Retensi | Pemeliharaan | Kenaikan biaya sisa | Termin Jan / Feb / Mar |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gedung dan perumahan | pengembang properti | 2026-03 | 2028-09 | 12% | 3% | kosong | 3.200.000.000 | 10% | 5% | 1% | 25% | 6% / 7% / 6% |
| sipil jalan dan jembatan | pemilik pemerintah | 2025-06 | 2027-03 | 10% | kosong | 34.500.000.000 | 2.000.000.000 | 15% | 5% | 1,5% | 0% | 4% / 0% / 6% |
| MEP dan interior | kontraktor utama pemberi subkon | 2027-01 | kosong | 18% | 2% | kosong | 1.300.000.000 | 20% | 5% | 1% | 3% | 0% / 8% / 10% |
| design and build | pemilik swasta | 2027-02 | kosong | 15% | kosong | 21.500.000.000 | 1.900.000.000 | 15% | 5% | 0% | 0% | 0% / 0% / 5% |

| Proyek | Item | Volume take-off | Harga upah | Harga alat | Biaya langsung anggaran per satuan | Anggaran biaya langsung | Kurva S Jan / Feb / Mar | Porsi subkon | Harga opname |
|---|---|---|---|---|---|---|---|---|---|
| GD | persiapan dan tanah | 8.000 | 35.000 | 60.000 | 40.000 + 35.000 + 60.000 = 135.000 | 1.080.000.000 | 2% / 2% / 1,5% | 0% | 0 |
| GD | pondasi dan struktur | 2.500 | 650.000 | 250.000 | 3.915.000 + 650.000 + 250.000 = 4.815.000 | 12.037.500.000 | 7% / 8% / 6% | 0% | 0 |
| GD | arsitektur dan finishing | 30.000 | 120.000 | 15.000 | 314.000 + 120.000 + 15.000 = 449.000 | 13.470.000.000 | 9% / 10% / 8% | 40% | 115.000 |
| GD | mekanikal dan elektrikal | 25.000 | 40.000 | 10.000 | 50.700 + 40.000 + 10.000 = 100.700 | 2.517.500.000 | 8% / 9% / 7% | 0% | 0 |
| GD | pekerjaan luar dan sipil | 6.000 | 30.000 | 60.000 | 191.000 + 30.000 + 60.000 = 281.000 | 1.686.000.000 | 5% / 6% / 4% | 0% | 0 |
| SJ | persiapan dan tanah | 40.000 | 35.000 | 70.000 | 40.000 + 35.000 + 70.000 = 145.000 | 5.800.000.000 | 1,5% / 1% / 0% | 0% | 0 |
| SJ | pondasi dan struktur | 1.500 | 650.000 | 250.000 | 3.915.000 + 650.000 + 250.000 = 4.815.000 | 7.222.500.000 | 2% / 1,5% / 0% | 25% | 850.000 |
| SJ | arsitektur dan finishing | 0 | 120.000 | 15.000 | 314.000 + 120.000 + 15.000 = 449.000 | 0 | 0% / 0% / 0% | 0% | 0 |
| SJ | mekanikal dan elektrikal | 2.000 | 40.000 | 10.000 | 50.700 + 40.000 + 10.000 = 100.700 | 201.400.000 | 5% / 3% / 0% | 0% | 0 |
| SJ | pekerjaan luar dan sipil | 60.000 | 28.000 | 70.000 | 191.000 + 28.000 + 70.000 = 289.000 | 17.340.000.000 | 2% / 2% / 0% | 0% | 0 |
| MEP | persiapan dan tanah | 0 | 35.000 | 60.000 | 40.000 + 35.000 + 60.000 = 135.000 | 0 | 0% / 0% / 0% | 0% | 0 |
| MEP | pondasi dan struktur | 200 | 700.000 | 250.000 | 3.915.000 + 700.000 + 250.000 = 4.865.000 | 973.000.000 | 20% / 30% / 30% | 0% | 0 |
| MEP | arsitektur dan finishing | 12.000 | 120.000 | 15.000 | 314.000 + 120.000 + 15.000 = 449.000 | 5.388.000.000 | 3% / 8% / 12% | 30% | 125.000 |
| MEP | mekanikal dan elektrikal | 60.000 | 45.000 | 12.000 | 50.700 + 45.000 + 12.000 = 107.700 | 6.462.000.000 | 5% / 10% / 15% | 50% | 55.000 |
| MEP | pekerjaan luar dan sipil | 0 | 30.000 | 60.000 | 191.000 + 30.000 + 60.000 = 281.000 | 0 | 0% / 0% / 0% | 0% | 0 |
| DB | persiapan dan tanah | 5.000 | 35.000 | 60.000 | 40.000 + 35.000 + 60.000 = 135.000 | 675.000.000 | 0% / 20% / 30% | 0% | 0 |
| DB | pondasi dan struktur | 1.200 | 650.000 | 250.000 | 3.915.000 + 650.000 + 250.000 = 4.815.000 | 5.778.000.000 | 0% / 4% / 8% | 0% | 0 |
| DB | arsitektur dan finishing | 15.000 | 120.000 | 15.000 | 314.000 + 120.000 + 15.000 = 449.000 | 6.735.000.000 | 0% / 0% / 3% | 0% | 0 |
| DB | mekanikal dan elektrikal | 18.000 | 40.000 | 10.000 | 50.700 + 40.000 + 10.000 = 100.700 | 1.812.600.000 | 0% / 0% / 2% | 0% | 0 |
| DB | pekerjaan luar dan sipil | 4.000 | 30.000 | 60.000 | 191.000 + 30.000 + 60.000 = 281.000 | 1.124.000.000 | 0% / 0% / 0% | 0% | 0 |

VO (K-12): GD pondasi dan struktur Januari 40 satuan; GD pondasi dan struktur Februari 30 satuan; GD arsitektur dan finishing Februari -500 satuan; MEP mekanikal dan elektrikal Maret 3.000 satuan. Harga VO baru hanya MEP × mekanikal dan elektrikal Rp 150.000 (sel lain kosong, memakai harga kontrak). Porsi VO sah: GD Januari 50%; GD Februari 100%; MEP Maret 80%.

Keterlambatan (K-26): gedung Februari 2 minggu dan Maret 1 minggu × Rp 45.000.000 per minggu. Mobilisasi dan demobilisasi: design and build Februari Rp 350.000.000; sipil jalan Maret Rp 150.000.000. Cacat serah terima sipil jalan: Februari 12, Maret 8, × Rp 2.500.000.

Luas area kerja (m²) Jan / Feb / Mar: GD 4.000 / 4.000 / 4.000; SJ 6.000 / 6.000 / 3.000; MEP 1.500 / 1.500 / 1.500; DB 0 / 2.500 / 2.500.

### Tender (K-18)
| Kelas | Penawaran dikirim Jan / Feb / Mar | Tender dilewati | Tingkat menang | Tarif telaah | Tarif jaminan dan mobilisasi awal |
|---|---|---|---|---|---|
| pemilik swasta | 20.000.000.000 / 15.000.000.000 / 25.000.000.000 | 10.000.000.000 / 8.000.000.000 / 6.000.000.000 | 25% | 0,05% | 0,5% |
| pemilik pemerintah | 30.000.000.000 / 0 / 18.000.000.000 | 5.000.000.000 / 12.000.000.000 / 0 | 20% | 0,04% | 0,6% |

### Sumber daya (K-25)
| Sumber daya | Unit milik sendiri | Shift | Jam per shift | Waktu henti | Porsi disewa | Tarif sewa per jam | Jam per satuan item |
|---|---|---|---|---|---|---|---|
| alat gali dan angkut | 2 | 2 | 7 | 10% | 40% | 450.000 | persiapan dan tanah 0,15; pondasi dan struktur 0,2; pekerjaan luar dan sipil 0,25 |
| alat angkat | 1 | 1 | 8 | 5% | 30% | 600.000 | pondasi dan struktur 0,4; mekanikal dan elektrikal 0,01 |
| perancah dan bekisting | 7 | 1 | 8 | 0% | 20% | 25.000 | pondasi dan struktur 1,5; arsitektur dan finishing 0,3 |
| regu tukang | 24 | 1 | 8 | 0% | 0% | 0 | persiapan dan tanah 0,02; pondasi dan struktur 2; arsitektur dan finishing 0,5; mekanikal dan elektrikal 0,2; pekerjaan luar dan sipil 0,1 |

### Pool biaya lapangan (K-29..K-31)
| No | Pool | Dasar per bulan (harga Des 2026) | Tarif Jan / Feb / Mar | Porsi variabel | Basis alokasi |
|---|---|---|---|---|---|
| 1 | sdm tidak langsung | dihitung | - | 30% | jam orang |
| 2 | staf proyek | dihitung | - | kosong | jam orang |
| 3 | penyusutan alat | dihitung | - | kosong | jam sumber daya |
| 4 | kantor lapangan | 60.000.000 | - | kosong | luas area kerja |
| 5 | utilitas lapangan | 30.000.000 | 15.000 / 15.000 / 16.000 | 50% | jam sumber daya |
| 6 | pemeliharaan alat | 25.000.000 | 8.000 / 8.000 / 0 | 40% | jam sumber daya |
| 7 | keselamatan kerja | 35.000.000 | - | kosong | jam orang |
| 8 | asuransi konstruksi | 25.000.000 | - | kosong | nilai terpasang |
| 9 | pengamanan lokasi | 40.000.000 | - | kosong | luas area kerja |
| 10 | uji mutu | 15.000.000 | 0 / 0,002 / 0,0025 | 60% | nilai terpasang |

Tarif pemeliharaan alat dikosongkan di Maret; tarif uji mutu kosong di Januari (Rp per rupiah nilai terpasang). Utilisasi kapasitas normal 85%. Porsi biaya bersama engine 100%. Tarif jam harian Rp 25.000; jam efektif per orang per hari 8.

### SDM (K-50..K-58)
| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Faktor THR | Faktor bonus | Utang THR awal | Utang bonus awal | Utang gaji awal | Utang BPJS awal |
|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 60 | 3.800.000 | 400.000 | 15% | 1 | 0,5 | 189.000.000 | 105.000.000 | 40.000.000 | 11.000.000 |
| TIDAK_LANGSUNG | 24 | 5.000.000 | 800.000 | 10% | 1 | 0,5 | 104.400.000 | 58.000.000 | 21.000.000 | 5.000.000 |
| STAF_PABRIK | 18 | 8.000.000 | 1.000.000 | 0% | 1 | 1 | 121.500.000 | 135.000.000 | 48.000.000 | 11.000.000 |
| JUAL | 6 | 7.000.000 | 1.000.000 | 0% | 1 | 1 | 36.000.000 | 40.000.000 | 8.000.000 | 2.000.000 |
| UMUM | 10 | 10.000.000 | 2.000.000 | 0% | 1 | 1 | 90.000.000 | 100.000.000 | 33.000.000 | 8.000.000 |

THR dibayar bulan 3, bonus bulan 2. BPJS: Kesehatan 4% (batas 12.000.000), JHT 3,7%, JKK 1,74%, JKM 0,3%, JP 2% (batas 10.000.000). Hari gaji belum dibayar 5, hari BPJS belum disetor 10. Imbalan kerja Rp 15.000.000 per bulan; pesangon Februari Rp 40.000.000; kerugian pengukuran kembali Maret Rp 20.000.000.

### Beban, aset register, sewa, pendanaan, pajak
| Beban umum (dasar, harga Des 2026) | Departemen | Rp per bulan |
|---|---|---|
| L1.10.SEWA_KANTOR_DASAR | keuangan | 25.000.000 |
| L1.10.UTIL_KANTOR_DASAR | SDM dan umum | 7.000.000 |
| L1.10.KOMUNIKASI_DASAR | SDM dan umum | 5.000.000 |
| L1.10.ATK_DASAR | SDM dan umum | 3.000.000 |
| L1.10.PERJALANAN_DASAR | keuangan | 8.000.000 |
| L1.10.PROFESIONAL_DASAR | keuangan | 20.000.000 |
| L1.10.IZIN_DASAR | SDM dan umum | 4.000.000 |
| L1.10.TI_DASAR | keuangan | 9.000.000 |
| L1.10.TI_DASAR | SDM dan umum | 3.000.000 |
| L1.10.BANK_DASAR | keuangan | 2.000.000 |

Biaya bersama grup Rp 40.000.000 × porsi entitas 25%. Promosi dasar Rp 15.000.000; listing pemilik swasta Rp 4.000.000 per bulan; komisi pengembang properti 1%. Hari akrual 6; hari utang usaha 30; hari utang lain 20. Uang muka pemasok akhir bulan 100.000.000 / 80.000.000 / 120.000.000.

| Kelas pemilik | Hari piutang | Cadangan kerugian | Porsi kena PPN |
|---|---|---|---|
| pemilik swasta | 30 | 1% | 100% |
| pemilik pemerintah | 60 | 0% | 100% |
| pengembang properti | 45 | 2% | 100% |
| kontraktor utama pemberi subkon | 30 | 1% | 95% |

| Aset register | Tujuan | Umur (bulan) | Nilai sisa | Tanggal perolehan | Harga awal | Akumulasi awal | Catatan |
|---|---|---|---|---|---|---|---|
| alat berat lama | PABRIK | 96 | 1.200.000.000 | 2023-01 | 9.600.000.000 | 4.200.000.000 | - |
| perancah baja | PABRIK | 60 | 0 | 2024-07 | 1.800.000.000 | 900.000.000 | - |
| alat angkat baru | PABRIK | 96 | 150.000.000 | - | 0 | 0 | capex Januari 900.000.000; capex Februari 600.000.000; siap Februari |
| kendaraan operasional lapangan | PABRIK | 60 | 30.000.000 | 2022-01 | 330.000.000 | 300.000.000 | dilepas Maret seharga 45.000.000 |
| kendaraan pemasaran | JUAL | 96 | 48.000.000 | 2023-01 | 240.000.000 | 96.000.000 | - |
| peralatan kantor | UMUM | 36 | 0 | 2025-07 | 36.000.000 | 18.000.000 | - |

Sewa `gudang dan base camp` (tujuan PABRIK): mulai Februari, 24 bulan, Rp 30.000.000 per bulan di muka, diskonto 12% per tahun. Biaya dibayar di muka: saldo awal Rp 9.000.000 dengan sisa masa 3 bulan; pembayaran Januari Rp 36.000.000 masa manfaat 12 bulan. Provisi umum: beban Januari Rp 5.000.000; pemakaian Maret Rp 3.000.000.

Kredit investasi: saldo awal Rp 6.000.000.000, bunga 10%, pencairan Januari Rp 1.000.000.000, angsuran 150.000.000 / 150.000.000 / 150.000.000. Rekening koran: saldo awal Rp 1.000.000.000, bunga 12%, plafon Rp 5.000.000.000; kas minimum Rp 2.000.000.000. Dividen Maret Rp 500.000.000.

PPN 11%, porsi PPN masukan dapat dikreditkan 90%. PPh badan 22%; koreksi fiskal Rp 10.000.000 per bulan; rugi fiskal awal kosong; PPh 25 Rp 40.000.000 per bulan; pelunasan PPh 29 Maret Rp 30.000.000. Saldo pajak tangguhan neto akhir bulan 15.000.000 / 12.000.000 / -4.000.000 (pembuka 15.000.000). Pendapatan bunga Rp 2.000.000 per bulan; lain-lain Februari Rp 3.000.000.

### Saldo pembuka engine 31 Des 2026 (K-12..K-19c)
Pendapatan kumulatif dan provisi kerugian pembuka diturunkan penyusun dari estimasi 31 Des 2026 dengan rumus K-14, K-15, K-19c, lalu dibulatkan ke juta (angka masukan, bukan hasil mesin):

| Proyek | VO sah kum | Nilai terpasang kum | Biaya kontrak kum | Pendapatan kum | Termin kum | Posisi neto | Uang muka | Retensi | Provisi pemeliharaan | Provisi kerugian | Estimasi pembuka |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GD | 300.000.000 | 16.500.000.000 | 19.000.000.000 | 18.530.000.000 | 17.760.000.000 | 770.000.000 | 150.000.000 | 888.000.000 | 180.000.000 | 488.000.000 | anggaran termasuk VO 31.079.900.000; progres 0,53089; EAC = 19.000.000.000 + (31.079.900.000 − 16.500.000.000) × 1,25 + 3.200.000.000 × (1 − 0,53089) = 38.726.027.835; POC 0,490626 |
| SJ | 0 | 29.300.000.000 | 28.100.000.000 | 32.922.000.000 | 31.050.000.000 | 1.872.000.000 | 0 | 1.552.500.000 | 450.000.000 | 0 | anggaran termasuk VO 30.563.900.000; progres 0,958647; EAC = 28.100.000.000 + (30.563.900.000 − 29.300.000.000) × 1 + 2.000.000.000 × (1 − 0,958647) = 29.446.605.414; POC 0,95427 |
| MEP | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | proyek baru, semua nol |
| DB | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | proyek baru, semua nol |

Volume VO kumulatif pembuka: gedung × pondasi dan struktur 60. Aset kontrak pembuka = posisi neto positif (gedung, sipil jalan); liabilitas kontrak pembuka nol.

### Saldo pembuka neraca 31 Des 2026
| Pos | Rp |
|---|---|
| Kas | 4.000.000.000 |
| Piutang usaha pemilik pemerintah | 2.000.000.000 |
| Piutang usaha pengembang properti | 2.400.000.000 |
| Cadangan kerugian pengembang properti | -48.000.000 |
| Persediaan material | 1.282.600.000 |
| Cadangan material usang | -4.300.000 |
| Aset kontrak | 2.642.000.000 |
| Piutang retensi | 2.440.500.000 |
| Uang muka pemasok | 90.000.000 |
| Biaya dibayar di muka | 9.000.000 |
| Aset tetap register (harga − akumulasi) | 6.492.000.000 |
| Pajak tangguhan neto | 15.000.000 |
| **Jumlah aset** | 21.318.800.000 |
| Utang usaha | 1.200.000.000 |
| Utang lain-lain | 300.000.000 |
| Akrual | 120.000.000 |
| Utang THR | 540.900.000 |
| Utang gaji | 150.000.000 |
| Utang BPJS | 37.000.000 |
| Utang bonus | 438.000.000 |
| Liabilitas imbalan kerja | 600.000.000 |
| Utang PPh badan | 60.000.000 |
| Saldo PPN (kurang bayar) | 150.000.000 |
| Provisi umum | 30.000.000 |
| Uang muka kontrak | 150.000.000 |
| Provisi pemeliharaan | 630.000.000 |
| Provisi kerugian kontrak | 488.000.000 |
| Kredit investasi | 6.000.000.000 |
| Rekening koran | 1.000.000.000 |
| **Jumlah liabilitas** | 11.893.900.000 |
| Modal disetor | 6.000.000.000 |
| Saldo laba (penyeimbang) | 3.424.900.000 |

Aset modal kerja pembuka 10.811.800.000; liabilitas modal kerja pembuka 4.893.900.000. Neraca pembuka seimbang: 21.318.800.000 = 11.893.900.000 + 6.000.000.000 + 3.424.900.000.

### Hitungan tetap (K-10..K-12, tidak berubah antarbulan)
| Proyek | Anggaran biaya langsung | RAP = + overhead | RAB = RAP ÷ (1 − markup) | Nilai kontrak awal |
|---|---|---|---|---|
| GD | 30.791.000.000 | 30.791.000.000 + 3.200.000.000 = 33.991.000.000 | 33.991.000.000 ÷ 0,88 = 38.626.136.363,64 | 38.626.136.363,64 × 0,97 = 37.467.352.272,73 |
| SJ | 30.563.900.000 | 30.563.900.000 + 2.000.000.000 = 32.563.900.000 | 32.563.900.000 ÷ 0,9 = 36.182.111.111,11 | langsung 34.500.000.000 |
| MEP | 12.823.000.000 | 12.823.000.000 + 1.300.000.000 = 14.123.000.000 | 14.123.000.000 ÷ 0,82 = 17.223.170.731,71 | 17.223.170.731,71 × 0,98 = 16.878.707.317,07 |
| DB | 16.124.600.000 | 16.124.600.000 + 1.900.000.000 = 18.024.600.000 | 18.024.600.000 ÷ 0,85 = 21.205.411.764,71 | langsung 21.500.000.000 |

| Proyek | persiapan dan tanah | pondasi dan struktur | arsitektur dan finishing | mekanikal dan elektrikal | pekerjaan luar dan sipil |
|---|---|---|---|---|---|
| GD | 37.467.352.272,73 × 135.000 ÷ 30.791.000.000 = 164.271,7858 | 37.467.352.272,73 × 4.815.000 ÷ 30.791.000.000 = 5.859.027,0272 | 37.467.352.272,73 × 449.000 ÷ 30.791.000.000 = 546.355,7913 | 37.467.352.272,73 × 100.700 ÷ 30.791.000.000 = 122.534,5839 | 37.467.352.272,73 × 281.000 ÷ 30.791.000.000 = 341.928,6801 |
| SJ | 34.500.000.000,00 × 145.000 ÷ 30.563.900.000 = 163.673,4841 | 34.500.000.000,00 × 4.815.000 ÷ 30.563.900.000 = 5.435.088,454 | 34.500.000.000,00 × 449.000 ÷ 30.563.900.000 = 506.823,4093 | 34.500.000.000,00 × 100.700 ÷ 30.563.900.000 = 113.668,4127 | 34.500.000.000,00 × 289.000 ÷ 30.563.900.000 = 326.218,1855 |
| MEP | 16.878.707.317,07 × 135.000 ÷ 12.823.000.000 = 177.698,3146 | 16.878.707.317,07 × 4.865.000 ÷ 12.823.000.000 = 6.403.720,7438 | 16.878.707.317,07 × 449.000 ÷ 12.823.000.000 = 591.011,4314 | 16.878.707.317,07 × 107.700 ÷ 12.823.000.000 = 141.763,7665 | 16.878.707.317,07 × 281.000 ÷ 12.823.000.000 = 369.875,7511 |
| DB | 21.500.000.000,00 × 135.000 ÷ 16.124.600.000 = 180.004,4652 | 21.500.000.000,00 × 4.815.000 ÷ 16.124.600.000 = 6.420.159,2598 | 21.500.000.000,00 × 449.000 ÷ 16.124.600.000 = 598.681,5177 | 21.500.000.000,00 × 100.700 ÷ 16.124.600.000 = 134.269,9974 | 21.500.000.000,00 × 281.000 ÷ 16.124.600.000 = 374.675,961 |

Tabel di atas: harga kontrak per satuan item (K-12). Σ volume take-off × harga kontrak = nilai kontrak awal untuk setiap proyek (diuji).

## 3. Hitungan tangan Januari 2027 (2027-01, 31 hari, hari kerja 25, indeks inflasi 1,004, indeks upah 1,06)

### 3.1 Volume terpasang, VO, nilai terpasang, progres (K-12, K-13)
| Proyek | Item | Volume = take-off × kurva S + VO | VO kumulatif |
|---|---|---|---|
| GD | persiapan dan tanah | 8.000 × 0,02 + 0 = 160 | 0 |
| GD | pondasi dan struktur | 2.500 × 0,07 + 40 = 215 | 100 |
| GD | arsitektur dan finishing | 30.000 × 0,09 + 0 = 2.700 | 0 |
| GD | mekanikal dan elektrikal | 25.000 × 0,08 + 0 = 2.000 | 0 |
| GD | pekerjaan luar dan sipil | 6.000 × 0,05 + 0 = 300 | 0 |
| SJ | persiapan dan tanah | 40.000 × 0,015 + 0 = 600 | 0 |
| SJ | pondasi dan struktur | 1.500 × 0,02 + 0 = 30 | 0 |
| SJ | mekanikal dan elektrikal | 2.000 × 0,05 + 0 = 100 | 0 |
| SJ | pekerjaan luar dan sipil | 60.000 × 0,02 + 0 = 1.200 | 0 |
| MEP | pondasi dan struktur | 200 × 0,2 + 0 = 40 | 0 |
| MEP | arsitektur dan finishing | 12.000 × 0,03 + 0 = 360 | 0 |
| MEP | mekanikal dan elektrikal | 60.000 × 0,05 + 0 = 3.000 | 0 |

| Proyek | VO dikerjakan (Rp) | VO sah = × porsi sah | VO sah kumulatif | Nilai kontrak efektif | Nilai terpasang bulan ini | Nilai terpasang kum | Anggaran BL termasuk VO | Progres fisik |
|---|---|---|---|---|---|---|---|---|
| GD | 234.361.081,09 | 234.361.081,09 × 50% = 117.180.540,54 | 417.180.540,54 | 37.467.352.272,73 + 417.180.540,54 = 37.884.532.813,27 | 2.554.825.000,00 | 16.500.000.000 + 2.554.825.000 = 19.054.825.000 | 31.272.500.000 | 0,609316 |
| SJ | 0,00 | 0,00 × 0% = 0,00 | 0,00 | 34.500.000.000,00 + 0,00 = 34.500.000.000,00 | 588.320.000,00 | 29.300.000.000 + 588.320.000 = 29.888.320.000 | 30.563.900.000 | 0,977896 |
| MEP | 0,00 | 0,00 × 0% = 0,00 | 0,00 | 16.878.707.317,07 + 0,00 = 16.878.707.317,07 | 679.340.000,00 | 0 + 679.340.000 = 679.340.000 | 12.823.000.000 | 0,052978 |
| DB | 0,00 | 0,00 × 0% = 0,00 | 0,00 | 21.500.000.000,00 + 0,00 = 21.500.000.000,00 | 0,00 | 0 + 0 = 0 | 16.124.600.000 | 0 |

### 3.2 Material (K-20..K-23)
| Material | Pemakaian rencana (Σ volume × koefisien × (1 + waste)) | Target = pemakaian bulan berikut × hari stok ÷ hari kalender | Diterima = max(0; pakai + target − stok awal) | Stok akhir | Nilai diterima | Harga rata-rata = (saldo awal + diterima Rp) ÷ (stok awal + diterima) | Nilai terpasang | Saldo akhir Rp | Cadangan usang = saldo × porsi | Beban usang |
|---|---|---|---|---|---|---|---|---|---|---|
| semen dan beton siap pakai | 495,6875 | 609,2708 × 5 ÷ 31 = 98,2695 | max(0; 495,6875 + 98,2695 − 120) = 473,957 | 98,2695 | 473,957 × 1.150.000 = 545.050.522,18 | (129.600.000,00 + 545.050.522,18) ÷ (120 + 473,957) = 1.135.857,5615 | 563.030.395,02 | 111.620.127,16 | 111.620.127,16 × 0% = 0,00 | 0,00 − 0,00 = 0,00 |
| baja tulangan | 39.060 | 48.699 × 15 ÷ 31 = 23.564,0323 | max(0; 39.060 + 23.564,0323 − 20.000) = 42.624,0323 | 23.564,0323 | 42.624,0323 × 14.500 = 618.048.467,74 | (276.000.000,00 + 618.048.467,74) ÷ (20.000 + 42.624,0323) = 14.276,4437 | 557.637.889,02 | 336.410.578,73 | 336.410.578,73 × 0% = 0,00 | 0,00 − 0,00 = 0,00 |
| kayu dan bekisting | 1.786 | 2.319 × 10 ÷ 31 = 748,0645 | max(0; 1.786 + 748,0645 − 800) = 1.734,0645 | 748,0645 | 1.734,0645 × 175.000 = 303.461.290,32 | (136.000.000,00 + 303.461.290,32) ÷ (800 + 1.734,0645) = 173.421,5082 | 309.730.813,69 | 129.730.476,64 | 129.730.476,64 × 5% = 6.486.523,83 | 6.486.523,83 − 4.000.000,00 = 2.486.523,83 |
| bata dan blok | 3.182,4 | 3.598,4 × 10 ÷ 31 = 1.160,7742 | max(0; 3.182,4 + 1.160,7742 − 1.500) = 2.843,1742 | 1.160,7742 | 2.843,1742 × 98.000 = 278.631.070,97 | (138.000.000,00 + 278.631.070,97) ÷ (1.500 + 2.843,1742) = 95.927,7829 | 305.280.576,18 | 111.350.494,79 | 111.350.494,79 × 0% = 0,00 | 0,00 − 0,00 = 0,00 |
| keramik dan lapisan akhir | 3.373,65 | 3.814,65 × 15 ÷ 31 = 1.845,7984 | max(0; 3.373,65 + 1.845,7984 − 600) = 4.619,4484 | 1.845,7984 | 4.619,4484 × 155.000 = 716.014.500,00 | (90.000.000,00 + 716.014.500,00) ÷ (600 + 4.619,4484) = 154.425,2266 | 520.976.665,78 | 285.037.834,22 | 285.037.834,22 × 0% = 0,00 | 0,00 − 0,00 = 0,00 |
| kabel dan pipa | 5.722,2 | 9.323,82 × 20 ÷ 31 = 6.015,3677 | max(0; 5.722,2 + 6.015,3677 − 3.000) = 8.737,5677 | 6.015,3677 | 8.737,5677 × 47.000 = 410.665.683,87 | (132.000.000,00 + 410.665.683,87) ÷ (3.000 + 8.737,5677) = 46.233,2313 | 264.555.795,93 | 278.109.887,94 | 278.109.887,94 × 0% = 0,00 | 0,00 − 0,00 = 0,00 |
| aspal dan agregat | 183,6 | 190,944 × 7 ÷ 31 = 43,1164 | max(0; 183,6 + 43,1164 − 400) = 0 | 216,4 | 0 × 950.000 = 0,00 | (352.000.000,00 + 0,00) ÷ (400 + 0) = 880.000 | 161.568.000,00 | 190.432.000,00 | 190.432.000,00 × 0% = 0,00 | 0,00 − 0,00 = 0,00 |
| cat dan pelapis | 1.020 | 1.204,2 × 30 ÷ 31 = 1.165,3548 | max(0; 1.020 + 1.165,3548 − 500) = 1.685,3548 | 1.165,3548 | 1.685,3548 × 62.000 = 104.492.000,00 | (29.000.000,00 + 104.492.000,00) ÷ (500 + 1.685,3548) = 61.084,8168 | 62.306.513,15 | 71.185.486,85 | 71.185.486,85 × 2% = 1.423.709,74 | 1.423.709,74 − 300.000,00 = 1.123.709,74 |

Nilai material diterima = 2.976.363.535,08. Beban penurunan nilai persediaan = 3.610.233,57. Persediaan neraca = 1.513.876.886,32 − 7.910.233,57 = 1.505.966.652,75.

### 3.3 Subkon, sumber daya, sewa alat, jam orang (K-24, K-25, K-27)
| Proyek | Biaya material terpasang (Σ pemakaian rencana × harga rata-rata) | Subkon (volume × porsi × opname) | Sewa alat (Σ volume × jam × porsi sewa × tarif) | Jam sumber daya proyek | Jam orang proyek | Overhead tunda | Mobilisasi |
|---|---|---|---|---|---|---|---|
| GD | 1.919.434.902,66 | 2.700 × 0,4 × 115.000 = 124.200.000,00 | 50.302.500,00 | 3.593,7 | 6.768 | 0 | 0 |
| SJ | 387.214.790,50 | 30 × 0,25 × 850.000 = 6.375.000,00 | 73.845.000,00 | 666 | 1.000 | 0 | 0 |
| MEP | 438.436.955,60 | 360 × 0,3 × 125.000 + 3.000 × 0,5 × 55.000 = 96.000.000,00 | 10.560.000,00 | 1.082 | 1.848 | 0 | 0 |
| DB | 0,00 |  = 0,00 | 0,00 | 0 | 0 | 0 | 0 |

| Sumber daya | Jam tersedia = hari kerja × shift × jam × unit × (1 − henti) | Jam dibutuhkan | Jam milik sendiri = × (1 − porsi sewa) | Utilisasi |
|---|---|---|---|---|
| alat gali dan angkut | 25 × 2 × 7 × 2 × 0,9 = 630 | 546 | 327,6 | 0,52 |
| alat angkat | 25 × 1 × 8 × 1 × 0,95 = 190 | 165 | 115,5 | 0,607894737 |
| perancah dan bekisting | 25 × 1 × 8 × 7 × 1 = 1.400 | 1.345,5 | 1.076,4 | 0,768857143 |
| regu tukang | 25 × 1 × 8 × 24 × 1 = 4.800 | 3.285,2 | 3.285,2 | 0,684416667 |

Utilisasi penentu = 0,768857143 (perancah dan bekisting). **Faktor serap = min(1; 0,768857143 ÷ 0,85) = 0,904537815**.

### 3.4 SDM dan upah harian/borongan (K-50..K-58)
Upah harian = jam orang item berbasis JAM 3.264 × 25.000 × 1,06 = 86.496.000,00; borongan = (760 × 30.000 + 1.872 × 95.000) × 1,06 = 212.678.400,00; jumlah 299.174.400,00.

| Kelompok | Dasar upah | Gaji = orang × dasar × (1 + lembur) | Upah harian dan borongan | THR | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji | Utang BPJS | THR akhir | Bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.452.000 | 60 × 4.452.000 × 1,15 = 307.188.000 | 299.174.400,00 | 22.260.000,00 | 11.130.000,00 | 10.684.800 + 9.883.440 + 4.647.888 + 801.360 + 5.342.400 = 31.359.888 | 671.112.288,00 | 606.362.400,00 × 5 ÷ 31 = 97.800.387,10 | 31.359.888 × 10 ÷ 31 = 10.116.092,90 | 189.000.000,00 + 22.260.000,00 − 0,00 = 211.260.000,00 | 105.000.000,00 + 11.130.000,00 − 0,00 = 116.130.000,00 |
| TIDAK_LANGSUNG | 6.148.000 | 24 × 6.148.000 × 1,1 = 162.307.200 | 0,00 | 12.296.000,00 | 6.148.000,00 | 5.902.080 + 5.459.424 + 2.567.405 + 442.656 + 2.951.040 = 17.322.605 | 198.073.804,80 | 162.307.200,00 × 5 ÷ 31 = 26.178.580,65 | 17.322.605 × 10 ÷ 31 = 5.587.937,03 | 104.400.000,00 + 12.296.000,00 − 0,00 = 116.696.000,00 | 58.000.000,00 + 6.148.000,00 − 0,00 = 64.148.000,00 |
| STAF_PABRIK | 9.540.000 | 18 × 9.540.000 × 1 = 171.720.000 | 0,00 | 14.310.000,00 | 14.310.000,00 | 6.868.800 + 6.353.640 + 2.987.928 + 515.160 + 3.434.400 = 20.159.928 | 220.499.928,00 | 171.720.000,00 × 5 ÷ 31 = 27.696.774,19 | 20.159.928 × 10 ÷ 31 = 6.503.202,58 | 121.500.000,00 + 14.310.000,00 − 0,00 = 135.810.000,00 | 135.000.000,00 + 14.310.000,00 − 0,00 = 149.310.000,00 |
| JUAL | 8.480.000 | 6 × 8.480.000 × 1 = 50.880.000 | 0,00 | 4.240.000,00 | 4.240.000,00 | 2.035.200 + 1.882.560 + 885.312 + 152.640 + 1.017.600 = 5.973.312 | 65.333.312,00 | 50.880.000,00 × 5 ÷ 31 = 8.206.451,61 | 5.973.312 × 10 ÷ 31 = 1.926.874,84 | 36.000.000,00 + 4.240.000,00 − 0,00 = 40.240.000,00 | 40.000.000,00 + 4.240.000,00 − 0,00 = 44.240.000,00 |
| UMUM | 12.720.000 | 10 × 12.720.000 × 1 = 127.200.000 | 0,00 | 10.600.000,00 | 10.600.000,00 | 4.800.000 + 4.706.400 + 2.213.280 + 381.600 + 2.000.000 = 14.101.280 | 162.501.280,00 | 127.200.000,00 × 5 ÷ 31 = 20.516.129,03 | 14.101.280 × 10 ÷ 31 = 4.548.800,00 | 90.000.000,00 + 10.600.000,00 − 0,00 = 100.600.000,00 | 100.000.000,00 + 10.600.000,00 − 0,00 = 110.600.000,00 |

### 3.5 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|
| alat berat lama | 9.600.000.000 | 4.200.000.000,00 | 0 | 0 | (9.600.000.000 − 1.200.000.000) ÷ 96 = 87.500.000,00 | 0 | 9.600.000.000 | 4.287.500.000,00 | 0 |
| perancah baja | 1.800.000.000 | 900.000.000,00 | 0 | 0 | (1.800.000.000 − 0) ÷ 60 = 30.000.000,00 | 0 | 1.800.000.000 | 930.000.000,00 | 0 |
| alat angkat baru | 0 | 0,00 | 900.000.000 | 0 | 0 | 0 | 0 | 0,00 | 900.000.000 |
| kendaraan operasional lapangan | 330.000.000 | 300.000.000,00 | 0 | 0 | 0 | 0 | 330.000.000 | 300.000.000,00 | 0 |
| kendaraan pemasaran | 240.000.000 | 96.000.000,00 | 0 | 0 | (240.000.000 − 48.000.000) ÷ 96 = 2.000.000,00 | 0 | 240.000.000 | 98.000.000,00 | 0 |
| peralatan kantor | 36.000.000 | 18.000.000,00 | 0 | 0 | (36.000.000 − 0) ÷ 36 = 1.000.000,00 | 0 | 36.000.000 | 19.000.000,00 | 0 |

Sewa belum mulai: aset hak guna dan liabilitas sewa nol.

Biaya dibayar di muka: amortisasi saldo pembuka = min(9.000.000 ÷ 3; sisa 9.000.000) = 3.000.000; pembayaran baru 3.000.000; saldo akhir = 9.000.000 + 36.000.000 − 6.000.000 = 39.000.000. Penyusutan per tujuan: PABRIK 117.500.000,00 (ke pool 3), JUAL 2.000.000,00, UMUM 1.000.000,00.

### 3.6 Pool, alokasi, upah langsung, biaya kontrak (K-29..K-34)
Basis per proyek (GD / SJ / MEP / DB): jam orang 6.768 / 1.000 / 1.848 / 0 (jumlah 9.616); jam sumber daya 3.593,7 / 666 / 1.082 / 0 (jumlah 5.341,7); nilai terpasang 2.554.825.000 / 588.320.000 / 679.340.000 / 0 (jumlah 3.822.485.000); luas 4.000 / 6.000 / 1.500 / 0 (jumlah 11.500).

Bagian mengikuti kegiatan (K-29a): utilitas lapangan 15.000 × 5.341,7 × 1,004 = 80.446.002,00; pemeliharaan alat 8.000 × 5.341,7 × 1,004 = 42.904.534,40; uji mutu 0 × 3.822.485.000 × 1,004 = 0,00; jumlah 123.350.536,40.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | GD | SJ | MEP | DB |
|---|---|---|---|---|---|---|---|---|---|
| sdm tidak langsung | 198.073.804,80 | 59.422.141,44 | 138.651.663,36 | 125.415.672,64 | 13.235.990,72 | 130.093.835,87 | 19.221.902,46 | 35.522.075,75 | 0,00 |
| staf proyek | 220.499.928,00 | 0,00 | 220.499.928,00 | 199.450.523,11 | 21.049.404,89 | 140.378.654,37 | 20.741.526,95 | 38.330.341,80 | 0,00 |
| penyusutan alat | 117.500.000,00 | 0,00 | 117.500.000,00 | 106.283.193,28 | 11.216.806,72 | 71.503.437,42 | 13.251.325,74 | 21.528.430,11 | 0,00 |
| kantor lapangan | 60.240.000,00 | 0,00 | 60.240.000,00 | 54.489.357,98 | 5.750.642,02 | 18.952.820,17 | 28.429.230,25 | 7.107.307,56 | 0,00 |
| utilitas lapangan | 30.120.000,00 | 15.060.000,00 | 15.060.000,00 | 13.622.339,50 | 1.437.660,50 | 19.296.426,88 | 3.576.097,14 | 5.809.815,48 | 0,00 |
| pemeliharaan alat | 25.100.000,00 | 10.040.000,00 | 15.060.000,00 | 13.622.339,50 | 1.437.660,50 | 15.919.154,85 | 2.950.206,51 | 4.792.978,14 | 0,00 |
| keselamatan kerja | 35.140.000,00 | 0,00 | 35.140.000,00 | 31.785.458,82 | 3.354.541,18 | 22.371.462,70 | 3.305.476,17 | 6.108.519,96 | 0,00 |
| asuransi konstruksi | 25.100.000,00 | 0,00 | 25.100.000,00 | 22.703.899,16 | 2.396.100,84 | 15.174.549,85 | 3.494.365,04 | 4.034.984,27 | 0,00 |
| pengamanan lokasi | 40.160.000,00 | 0,00 | 40.160.000,00 | 36.326.238,66 | 3.833.761,34 | 12.635.213,45 | 18.952.820,17 | 4.738.205,04 | 0,00 |
| uji mutu | 15.060.000,00 | 9.036.000,00 | 6.024.000,00 | 5.448.935,80 | 575.064,20 | 9.681.261,30 | 2.229.381,52 | 2.574.292,98 | 0,00 |
| **Jumlah** | 766.993.732,80 | 93.558.141,44 | 673.435.591,36 | 609.147.958,44 | 64.287.632,92 | 456.006.816,84 | 116.152.331,95 | 130.546.951,09 | 0,00 |

**Beban kapasitas menganggur = 64.287.632,92**. Pool 1 = biaya SDM TIDAK_LANGSUNG, pool 2 = STAF_PABRIK, pool 3 = penyusutan PABRIK (register + hak guna); pool 4–10 = dasar × indeks inflasi.

| Proyek | Material | Upah langsung = SDM LANGSUNG × jam orang ÷ jumlah jam orang | Subkon + sewa alat | Overhead alokasi | Overhead mengikuti kegiatan | Tunda + mobilisasi | Biaya kontrak |
|---|---|---|---|---|---|---|---|
| GD | 1.919.434.902,66 | 671.112.288,00 × 6.768 ÷ 9.616 = 472.346.918,18 | 174.502.500,00 | 456.006.816,84 | 82.985.720,40 | 0 | 3.105.276.858,07 |
| SJ | 387.214.790,50 | 671.112.288,00 × 1.000 ÷ 9.616 = 69.791.211,31 | 80.220.000,00 | 116.152.331,95 | 15.379.272,00 | 0 | 668.757.605,77 |
| MEP | 438.436.955,60 | 671.112.288,00 × 1.848 ÷ 9.616 = 128.974.158,51 | 106.560.000,00 | 130.546.951,09 | 24.985.544,00 | 0 | 829.503.609,20 |
| DB | 0,00 | 671.112.288,00 × 0 ÷ 9.616 = 0,00 | 0,00 | 0,00 | 0,00 | 0 | 0,00 |

### 3.7 EAC, persentase penyelesaian, pendapatan, kerugian, pemeliharaan (K-14, K-15, K-19b, K-19c)
| Proyek | Biaya kontrak kum | Sisa BL = (anggaran VO − terpasang kum) × (1 + kenaikan) | Sisa overhead = anggaran overhead × (1 − progres) | EAC | POC = min(1; biaya kum ÷ EAC) | Pendapatan kum = efektif × POC | Pendapatan bulan ini |
|---|---|---|---|---|---|---|---|
| GD | 19.000.000.000 + 3.105.276.858,07 = 22.105.276.858,07 | (31.272.500.000 − 19.054.825.000) × 1,25 = 15.272.093.750,00 | 3.200.000.000 × (1 − 0,609316) = 1.250.189.783,36 | 38.627.560.391,43 | 0,572266968 | 37.884.532.813,27 × 0,572266968 = 21.680.066.718,94 | 21.680.066.718,94 − 18.530.000.000,00 = 3.150.066.718,94 |
| SJ | 28.100.000.000 + 668.757.605,77 = 28.768.757.605,77 | (30.563.900.000 − 29.888.320.000) × 1 = 675.580.000,00 | 2.000.000.000 × (1 − 0,977896) = 44.207.709,09 | 29.488.545.314,86 | 0,975590939 | 34.500.000.000,00 × 0,975590939 = 33.657.887.386,49 | 33.657.887.386,49 − 32.922.000.000,00 = 735.887.386,49 |
| MEP | 0 + 829.503.609,20 = 829.503.609,20 | (12.823.000.000 − 679.340.000) × 1,03 = 12.507.969.800,00 | 1.300.000.000 × (1 − 0,052978) = 1.231.128.285,11 | 14.568.601.694,31 | 0,056937764 | 16.878.707.317,07 × 0,056937764 = 961.035.858,61 | 961.035.858,61 − 0,00 = 961.035.858,61 |
| DB | 0 + 0,00 = 0,00 | (16.124.600.000 − 0) × 1 = 16.124.600.000,00 | 1.900.000.000 × (1 − 0) = 1.900.000.000,00 | 18.024.600.000,00 | 0 | 21.500.000.000,00 × 0 = 0,00 | 0,00 − 0,00 = 0,00 |

| Proyek | Kerugian belum terealisasi = max(0; EAC − efektif) × (1 − POC) | Beban kerugian = − saldo lalu | Beban pemeliharaan = pendapatan × porsi | Perbaikan cacat | Provisi pemeliharaan akhir |
|---|---|---|---|---|---|
| GD | max(0; 38.627.560.391,43 − 37.884.532.813,27) × (1 − 0,572266968) = 317.817.439,03 | 317.817.439,03 − 488.000.000,00 = -170.182.560,97 | 3.150.066.718,94 × 1% = 31.500.667,19 | 0 | 180.000.000,00 + 31.500.667,19 − 0 = 211.500.667,19 |
| SJ | max(0; 29.488.545.314,86 − 34.500.000.000,00) × (1 − 0,975590939) = 0,00 | 0,00 − 0,00 = 0,00 | 735.887.386,49 × 1,5% = 11.038.310,80 | 0 | 450.000.000,00 + 11.038.310,80 − 0 = 461.038.310,80 |
| MEP | max(0; 14.568.601.694,31 − 16.878.707.317,07) × (1 − 0,056937764) = 0,00 | 0,00 − 0,00 = 0,00 | 961.035.858,61 × 1% = 9.610.358,59 | 0 | 0,00 + 9.610.358,59 − 0 = 9.610.358,59 |
| DB | max(0; 18.024.600.000,00 − 21.500.000.000,00) × (1 − 0) = 0,00 | 0,00 − 0,00 = 0,00 | 0,00 × 0% = 0,00 | 0 | 0,00 + 0,00 − 0 = 0,00 |

### 3.8 Termin, uang muka, retensi, aset dan liabilitas kontrak (K-19, K-19a)
| Proyek | Termin bruto = efektif × porsi | Uang muka diterima | Pelunasan UM = min(saldo + diterima; bruto × porsi UM) | Saldo UM | Retensi ditahan | Retensi ditagih | Saldo retensi | Dasar piutang = bruto − pelunasan − ditahan + ditagih | Dasar PPN = UM + bruto − pelunasan | Posisi neto = lalu + pendapatan − bruto | Aset / liabilitas kontrak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GD | 37.884.532.813,27 × 6% = 2.273.071.968,80 | 0,00 | min(150.000.000,00; 227.307.196,88) = 150.000.000,00 (mengikat) | 0,00 | 113.653.598,44 | 0,00 | 1.001.653.598,44 | 2.009.418.370,36 | 2.123.071.968,80 | 770.000.000,00 + 3.150.066.718,94 − 2.273.071.968,80 = 1.646.994.750,14 | 1.646.994.750,14 / 0,00 |
| SJ | 34.500.000.000,00 × 4% = 1.380.000.000,00 | 0,00 | min(0,00; 207.000.000,00) = 0,00 (mengikat) | 0,00 | 69.000.000,00 | 0,00 | 1.621.500.000,00 | 1.311.000.000,00 | 1.380.000.000,00 | 1.872.000.000,00 + 735.887.386,49 − 1.380.000.000,00 = 1.227.887.386,49 | 1.227.887.386,49 / 0,00 |
| MEP | 16.878.707.317,07 × 0% = 0,00 | 3.375.741.463,41 | min(3.375.741.463,41; 0,00) = 0,00 | 3.375.741.463,41 | 0,00 | 0,00 | 0,00 | 0,00 | 3.375.741.463,41 | 0,00 + 961.035.858,61 − 0,00 = 961.035.858,61 | 961.035.858,61 / 0,00 |
| DB | 21.500.000.000,00 × 0% = 0,00 | 0,00 | min(0,00; 0,00) = 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 + 0,00 − 0,00 = 0,00 | 0,00 / 0,00 |

### 3.9 Laba rugi (K-16, K-18, K-37, K-40..K-45, K-100, K-83..K-87)
- Pendapatan per kelas pemilik: pemilik swasta 0,00; pemilik pemerintah 735.887.386,49; pengembang properti 3.150.066.718,94; kontraktor utama pemberi subkon 961.035.858,61. **Pendapatan bersih = 4.846.989.964,04**.
- **Beban pokok penjualan** = biaya kontrak 4.603.538.073,04 + pemeliharaan 52.149.336,57 + kerugian kontrak -170.182.560,97 + menganggur 64.287.632,92 + varians 0 + penurunan nilai persediaan 3.610.233,57 = **4.553.402.715,13**.
- Beban tender dan jaminan (K-18) = pemilik swasta (20.000.000.000 + 10.000.000.000) × 0,05% + 20.000.000.000 × 25% × 0,5% = 40.000.000,00; pemilik pemerintah (30.000.000.000 + 5.000.000.000) × 0,04% + 30.000.000.000 × 20% × 0,6% = 50.000.000,00; jumlah 90.000.000,00.
- Komisi = 3.150.066.718,94 × 1% = 31.500.667,19; promosi = 15.000.000 × 1,004 = 15.060.000,00; listing 4.000.000; pengiriman 0 (K-40); cadangan kerugian piutang akhir 64.755.127,48 − awal 48.000.000,00 = 16.755.127,48.
- **Beban penjualan** = 31.500.667,19 + 15.060.000,00 + 4.000.000 + SDM JUAL 65.333.312,00 + penyusutan JUAL 2.000.000,00 + 16.755.127,48 + tender 90.000.000,00 = **224.649.106,67**.
- Beban umum tunai = 86.000.000 × 1,004 = 86.344.000,00. **Beban umum** = 86.344.000,00 + SDM UMUM 162.501.280,00 + penyusutan UMUM 1.000.000,00 + imbalan 15.000.000 + amortisasi dibayar di muka 6.000.000 + biaya bersama 10.000.000 = **280.845.280,00**.
- **Lain-lain** = laba pelepasan 0,00 + lain-lain 0 − provisi 5.000.000 = **-5.000.000,00**.
- **Laba usaha** = 4.846.989.964,04 − 4.553.402.715,13 − 224.649.106,67 − 280.845.280,00 + -5.000.000,00 = **-216.907.137,76**. Penyusutan total = register 120.500.000,00 + hak guna 0,00 = 120.500.000,00; EBITDA -96.407.137,76.
- Beban keuangan = 6.000.000.000 × 10% ÷ 12 = 50.000.000,00 + 1.000.000.000,00 × 12% ÷ 12 = 10.000.000,00 + bunga sewa 0,00 − pendapatan bunga 2.000.000 = **58.000.000,00**. **Laba sebelum pajak = -274.907.137,76**.
- PPh: dasar kumulatif -274.907.137,76 + koreksi 10.000.000 − rugi fiskal 0 = -264.907.137,76; PPh tahun berjalan = max(0; itu) × 22% = 0,00; beban pajak kini = 0,00 − 0,00 = **0,00**. Pajak tangguhan = 15.000.000 − (15.000.000) = 0.
- **Laba bersih** = -274.907.137,76 − 0,00 − 0 = **-274.907.137,76**. OCI 0; laba komprehensif -274.907.137,76.

### 3.10 PPN, PPh, modal kerja (K-80..K-96)
- PPN keluaran = (0,00 × 100% + 1.380.000.000,00 × 100% + 2.123.071.968,80 × 100% + 3.375.741.463,41 × 95%) × 11% = 738.102.899,49.
- Pembelian engine = material diterima 2.976.363.535,08 + subkon dan sewa alat 361.282.500,00 = 3.337.646.035,08. Overhead tunai engine (pool 4–10 + bertarif) = 354.270.536,40. Dasar non-bahan = 86.344.000,00 + 354.270.536,40 + 0 + 15.060.000,00 + 4.000.000 + 90.000.000,00 = 549.674.536,40.
- PPN masukan = (3.337.646.035,08 + 549.674.536,40 + capex 900.000.000) × 11% × 90% = 473.944.736,58. Setoran = 150.000.000,00. **Saldo PPN** = 150.000.000,00 + 738.102.899,49 − 473.944.736,58 − 150.000.000,00 = **264.158.162,92**.
- **Utang PPh** = 60.000.000,00 + 0,00 − 40.000.000 − 0 = **20.000.000,00**.
- Piutang = dasar piutang × (1 + porsi kena PPN × PPN) × hari ÷ hari kalender: pemilik swasta 0,00 × 1,11 × 30 ÷ 31 = 0,00; pemilik pemerintah 1.311.000.000,00 × 1,11 × 60 ÷ 31 = 2.816.535.483,87; pengembang properti 2.009.418.370,36 × 1,11 × 45 ÷ 31 = 3.237.756.374,17; kontraktor utama pemberi subkon 0,00 × 1,1045 × 30 ÷ 31 = 0,00; cadangan 64.755.127,48.
- Utang usaha = 3.337.646.035,08 × 1,099 × 30 ÷ 31 = 3.549.748.057,31. Utang lain = 549.674.536,40 × 1,099 × 20 ÷ 31 = 389.736.977,74. Akrual = (86.344.000,00 + 354.270.536,40) × 6 ÷ 31 = 85.280.232,85. Imbalan kerja = 600.000.000 + 15.000.000 − 0 + 0 = 615.000.000. Provisi umum = 30.000.000 + 5.000.000 − 0 = 35.000.000.
- **Aset modal kerja** = piutang 6.054.291.858,04 − cadangan 64.755.127,48 + persediaan 1.505.966.652,75 + aset kontrak 3.835.917.995,25 + retensi 2.623.153.598,44 + uang muka pemasok 100.000.000 + dibayar di muka 39.000.000 = **14.093.574.977,00**.
- **Liabilitas modal kerja** = utang usaha 3.549.748.057,31 + utang lain 389.736.977,74 + akrual 85.280.232,85 + THR 604.606.000,00 + gaji 180.398.322,58 + BPJS 28.682.907,35 + bonus 484.428.000,00 + imbalan 615.000.000 + PPh 20.000.000,00 + PPN 264.158.162,92 + provisi 35.000.000 + liabilitas kontrak 0,00 + uang muka kontrak 3.375.741.463,41 + provisi pemeliharaan 682.149.336,57 + provisi kerugian 317.817.439,03 = **10.632.746.899,77**.

### 3.11 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = -274.907.137,76 + penyusutan 120.500.000,00 + pajak tangguhan 0 − laba pelepasan 0,00 − (aset MK 14.093.574.977,00 − 10.811.800.000,00) + (liabilitas MK 10.632.746.899,77 − 4.893.900.000,00) − pengukuran kembali 0 = **2.302.664.785,02**.
- **Investasi** = hasil pelepasan 0 − capex 900.000.000 = **-900.000.000**. **Pendanaan sebelum rekening koran** = 1.000.000.000 − 150.000.000 − pokok sewa 0,00 − dividen 0 = **850.000.000,00**.
- Kas sebelum rekening koran = 4.000.000.000,00 + 2.302.664.785,02 + -900.000.000 + 850.000.000,00 = 6.252.664.785,02; di atas kas minimum: dilunasi min(4.252.664.785,02; saldo 1.000.000.000,00) = 1.000.000.000,00. **Pendanaan** = -150.000.000,00; arus kas bersih 1.252.664.785,02; **kas akhir 5.252.664.785,02**. Uji kas metode langsung: kas akhir 5.252.664.785,02 (selisih 0,00).

### 3.12 Neraca (K-102)
- **Jumlah aset** = kas 5.252.664.785,02 + aset MK 14.093.574.977,00 + aset tetap (12.006.000.000 − 5.634.500.000,00) + AdP 900.000.000 + hak guna 0,00 + pajak tangguhan 15.000.000 = **26.632.739.762,01**.
- **Jumlah liabilitas** = liabilitas MK 10.632.746.899,77 + kredit investasi 6.850.000.000 + rekening koran 0,00 + liabilitas sewa 0,00 = **17.482.746.899,77**.
- **Ekuitas** = modal 6.000.000.000 + saldo laba (3.424.900.000,00 + -274.907.137,76 − 0 = 3.149.992.862,24) + OCI 0 = **9.149.992.862,24**. Aset − liabilitas − ekuitas = 0,00.

## 4. Hitungan tangan Februari 2027 (2027-02, 28 hari, hari kerja 23, indeks inflasi 1,007012, indeks upah 1,06)

### 4.1 Volume terpasang, VO, nilai terpasang, progres (K-12, K-13)
| Proyek | Item | Volume = take-off × kurva S + VO | VO kumulatif |
|---|---|---|---|
| GD | persiapan dan tanah | 8.000 × 0,02 + 0 = 160 | 0 |
| GD | pondasi dan struktur | 2.500 × 0,08 + 30 = 230 | 130 |
| GD | arsitektur dan finishing | 30.000 × 0,1 + -500 = 2.500 | -500 |
| GD | mekanikal dan elektrikal | 25.000 × 0,09 + 0 = 2.250 | 0 |
| GD | pekerjaan luar dan sipil | 6.000 × 0,06 + 0 = 360 | 0 |
| SJ | persiapan dan tanah | 40.000 × 0,01 + 0 = 400 | 0 |
| SJ | pondasi dan struktur | 1.500 × 0,015 + 0 = 22,5 | 0 |
| SJ | mekanikal dan elektrikal | 2.000 × 0,03 + 0 = 60 | 0 |
| SJ | pekerjaan luar dan sipil | 60.000 × 0,02 + 0 = 1.200 | 0 |
| MEP | pondasi dan struktur | 200 × 0,3 + 0 = 60 | 0 |
| MEP | arsitektur dan finishing | 12.000 × 0,08 + 0 = 960 | 0 |
| MEP | mekanikal dan elektrikal | 60.000 × 0,1 + 0 = 6.000 | 0 |
| DB | persiapan dan tanah | 5.000 × 0,2 + 0 = 1.000 | 0 |
| DB | pondasi dan struktur | 1.200 × 0,04 + 0 = 48 | 0 |

| Proyek | VO dikerjakan (Rp) | VO sah = × porsi sah | VO sah kumulatif | Nilai kontrak efektif | Nilai terpasang bulan ini | Nilai terpasang kum | Anggaran BL termasuk VO | Progres fisik |
|---|---|---|---|---|---|---|---|---|
| GD | -97.407.084,84 | -97.407.084,84 × 100% = -97.407.084,84 | 319.773.455,70 | 37.467.352.272,73 + 319.773.455,70 = 37.787.125.728,43 | 2.579.285.000,00 | 19.054.825.000 + 2.579.285.000 = 21.634.110.000 | 31.192.450.000 | 0,693569 |
| SJ | 0,00 | 0,00 × 0% = 0,00 | 0,00 | 34.500.000.000,00 + 0,00 = 34.500.000.000,00 | 519.179.500,00 | 29.888.320.000 + 519.179.500 = 30.407.499.500 | 30.563.900.000 | 0,994883 |
| MEP | 0,00 | 0,00 × 0% = 0,00 | 0,00 | 16.878.707.317,07 + 0,00 = 16.878.707.317,07 | 1.369.140.000,00 | 679.340.000 + 1.369.140.000 = 2.048.480.000 | 12.823.000.000 | 0,15975 |
| DB | 0,00 | 0,00 × 0% = 0,00 | 0,00 | 21.500.000.000,00 + 0,00 = 21.500.000.000,00 | 366.120.000,00 | 0 + 366.120.000 = 366.120.000 | 16.124.600.000 | 0,022706 |

### 4.2 Material (K-20..K-23)
| Material | Pemakaian rencana (Σ volume × koefisien × (1 + waste)) | Target = pemakaian bulan berikut × hari stok ÷ hari kalender | Diterima = max(0; pakai + target − stok awal) | Stok akhir | Nilai diterima | Harga rata-rata = (saldo awal + diterima Rp) ÷ (stok awal + diterima) | Nilai terpasang | Saldo akhir Rp | Cadangan usang = saldo × porsi | Beban usang |
|---|---|---|---|---|---|---|---|---|---|---|
| semen dan beton siap pakai | 609,2708 | 509,232 × 5 ÷ 28 = 90,9343 | max(0; 609,2708 + 90,9343 − 98,2695) = 601,9356 | 90,9343 | 601,9356 × 1.150.000 = 692.225.893,89 | (111.620.127,16 + 692.225.893,89) ÷ (98,2695 + 601,9356) = 1.148.015,1956 | 699.452.079,25 | 104.393.941,80 | 104.393.941,80 × 0% = 0,00 | 0,00 − 0,00 = 0,00 |
| baja tulangan | 48.699 | 39.060 × 15 ÷ 28 = 20.925 | max(0; 48.699 + 20.925 − 23.564,0323) = 46.059,9677 | 20.925 | 46.059,9677 × 14.600 = 672.475.529,03 | (336.410.578,73 + 672.475.529,03) ÷ (23.564,0323 + 46.059,9677) = 14.490,4933 | 705.672.534,78 | 303.213.572,98 | 303.213.572,98 × 0% = 0,00 | 0,00 − 0,00 = 0,00 |
| kayu dan bekisting | 2.319 | 1.998 × 10 ÷ 28 = 713,5714 | max(0; 2.319 + 713,5714 − 748,0645) = 2.284,5069 | 713,5714 | 2.284,5069 × 175.000 = 399.788.709,68 | (129.730.476,64 + 399.788.709,68) ÷ (748,0645 + 2.284,5069) = 174.610,623 | 404.922.034,64 | 124.597.151,67 | 124.597.151,67 × 5% = 6.229.857,58 | 6.229.857,58 − 6.486.523,83 = -256.666,25 |
| bata dan blok | 3.598,4 | 4.461,6 × 10 ÷ 28 = 1.593,4286 | max(0; 3.598,4 + 1.593,4286 − 1.160,7742) = 4.031,0544 | 1.593,4286 | 4.031,0544 × 98.000 = 395.043.329,03 | (111.350.494,79 + 395.043.329,03) ÷ (1.160,7742 + 4.031,0544) = 97.536,6996 | 350.976.059,89 | 155.417.763,93 | 155.417.763,93 × 0% = 0,00 | 0,00 − 0,00 = 0,00 |
| keramik dan lapisan akhir | 3.814,65 | 4.729,725 × 15 ÷ 28 = 2.533,7812 | max(0; 3.814,65 + 2.533,7812 − 1.845,7984) = 4.502,6329 | 2.533,7812 | 4.502,6329 × 155.000 = 697.908.093,75 | (285.037.834,22 + 697.908.093,75) ÷ (1.845,7984 + 4.502,6329) = 154.832,8854 | 590.633.266,15 | 392.312.661,82 | 392.312.661,82 × 0% = 0,00 | 0,00 − 0,00 = 0,00 |
| kabel dan pipa | 9.323,82 | 15.831,42 × 20 ÷ 28 = 11.308,1571 | max(0; 9.323,82 + 11.308,1571 − 6.015,3677) = 14.616,6094 | 11.308,1571 | 14.616,6094 × 47.000 = 686.980.641,84 | (278.109.887,94 + 686.980.641,84) ÷ (6.015,3677 + 14.616,6094) = 46.776,4443 | 436.135.146,97 | 528.955.382,82 | 528.955.382,82 × 0% = 0,00 | 0,00 − 0,00 = 0,00 |
| aspal dan agregat | 190,944 | 29,376 × 7 ÷ 28 = 7,344 | max(0; 190,944 + 7,344 − 216,4) = 0 | 25,456 | 0 × 950.000 = 0,00 | (190.432.000,00 + 0,00) ÷ (216,4 + 0) = 880.000 | 168.030.720,00 | 22.401.280,00 | 22.401.280,00 × 0% = 0,00 | 0,00 − 0,00 = 0,00 |
| cat dan pelapis | 1.204,2 | 1.569,2 × 30 ÷ 28 = 1.681,2857 | max(0; 1.204,2 + 1.681,2857 − 1.165,3548) = 1.720,1309 | 1.681,2857 | 1.720,1309 × 62.000 = 106.648.114,29 | (71.185.486,85 + 106.648.114,29) ÷ (1.165,3548 + 1.720,1309) = 61.630,387 | 74.215.311,98 | 103.618.289,16 | 103.618.289,16 × 2% = 2.072.365,78 | 2.072.365,78 − 1.423.709,74 = 648.656,05 |

Nilai material diterima = 3.651.070.311,51. Beban penurunan nilai persediaan = 391.989,80. Persediaan neraca = 1.734.910.044,17 − 8.302.223,37 = 1.726.607.820,80.

### 4.3 Subkon, sumber daya, sewa alat, jam orang (K-24, K-25, K-27)
| Proyek | Biaya material terpasang (Σ pemakaian rencana × harga rata-rata) | Subkon (volume × porsi × opname) | Sewa alat (Σ volume × jam × porsi sewa × tarif) | Jam sumber daya proyek | Jam orang proyek | Overhead tunda | Mobilisasi |
|---|---|---|---|---|---|---|---|
| GD | 1.960.174.183,46 | 2.500 × 0,4 × 115.000 = 115.000.000,00 | 54.885.000,00 | 3.568,7 | 6.856 | 2 × 45.000.000 = 90.000.000 | 0 |
| SJ | 348.973.296,58 | 22,5 × 0,25 × 850.000 = 4.781.250,00 | 67.506.750,00 | 592,85 | 840,4 | 0 | 0 |
| MEP | 882.257.370,39 | 960 × 0,3 × 125.000 + 6.000 × 0,5 × 55.000 = 201.000.000,00 | 19.170.000,00 | 2.274 | 3.840 | 0 | 0 |
| DB | 238.632.303,25 |  = 0,00 | 32.544.000,00 | 366,8 | 860,8 | 0 | 350.000.000 |

| Sumber daya | Jam tersedia = hari kerja × shift × jam × unit × (1 − henti) | Jam dibutuhkan | Jam milik sendiri = × (1 − porsi sewa) | Utilisasi |
|---|---|---|---|---|
| alat gali dan angkut | 23 × 2 × 7 × 2 × 0,9 = 579,6 | 696,1 | 417,66 | 0,720600414 |
| alat angkat | 23 × 1 × 8 × 1 × 0,95 = 174,8 | 227,3 | 159,11 | 0,910240275 |
| perancah dan bekisting | 23 × 1 × 8 × 7 × 1 = 1.288 | 1.578,75 | 1.263 | 0,980590062 |
| regu tukang | 23 × 1 × 8 × 24 × 1 = 4.416 | 4.300,2 | 4.300,2 | 0,973777174 |

Utilisasi penentu = 0,980590062 (perancah dan bekisting). **Faktor serap = min(1; 0,980590062 ÷ 0,85) = 1**.

### 4.4 SDM dan upah harian/borongan (K-50..K-58)
Upah harian = jam orang item berbasis JAM 4.030,8 × 25.000 × 1,06 = 106.816.200,00; borongan = (1.560 × 30.000 + 2.172 × 95.000) × 1,06 = 268.328.400,00; jumlah 375.144.600,00.

| Kelompok | Dasar upah | Gaji = orang × dasar × (1 + lembur) | Upah harian dan borongan | THR | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji | Utang BPJS | THR akhir | Bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.452.000 | 60 × 4.452.000 × 1,15 = 307.188.000 | 375.144.600,00 | 22.260.000,00 | 11.130.000,00 | 10.684.800 + 9.883.440 + 4.647.888 + 801.360 + 5.342.400 = 31.359.888 | 747.082.488,00 | 682.332.600,00 × 5 ÷ 28 = 121.845.107,14 | 31.359.888 × 10 ÷ 28 = 11.199.960,00 | 211.260.000,00 + 22.260.000,00 − 0,00 = 233.520.000,00 | 116.130.000,00 + 11.130.000,00 − 127.260.000,00 = 0,00 |
| TIDAK_LANGSUNG | 6.148.000 | 24 × 6.148.000 × 1,1 = 162.307.200 | 0,00 | 12.296.000,00 | 6.148.000,00 | 5.902.080 + 5.459.424 + 2.567.405 + 442.656 + 2.951.040 = 17.322.605 | 198.073.804,80 | 162.307.200,00 × 5 ÷ 28 = 28.983.428,57 | 17.322.605 × 10 ÷ 28 = 6.186.644,57 | 116.696.000,00 + 12.296.000,00 − 0,00 = 128.992.000,00 | 64.148.000,00 + 6.148.000,00 − 70.296.000,00 = 0,00 |
| STAF_PABRIK | 9.540.000 | 18 × 9.540.000 × 1 = 171.720.000 | 0,00 | 14.310.000,00 | 14.310.000,00 | 6.868.800 + 6.353.640 + 2.987.928 + 515.160 + 3.434.400 = 20.159.928 | 220.499.928,00 | 171.720.000,00 × 5 ÷ 28 = 30.664.285,71 | 20.159.928 × 10 ÷ 28 = 7.199.974,29 | 135.810.000,00 + 14.310.000,00 − 0,00 = 150.120.000,00 | 149.310.000,00 + 14.310.000,00 − 163.620.000,00 = 0,00 |
| JUAL | 8.480.000 | 6 × 8.480.000 × 1 = 50.880.000 | 0,00 | 4.240.000,00 | 4.240.000,00 | 2.035.200 + 1.882.560 + 885.312 + 152.640 + 1.017.600 = 5.973.312 | 65.333.312,00 | 50.880.000,00 × 5 ÷ 28 = 9.085.714,29 | 5.973.312 × 10 ÷ 28 = 2.133.325,71 | 40.240.000,00 + 4.240.000,00 − 0,00 = 44.480.000,00 | 44.240.000,00 + 4.240.000,00 − 48.480.000,00 = 0,00 |
| UMUM | 12.720.000 | 10 × 12.720.000 × 1 = 127.200.000 | 0,00 | 10.600.000,00 | 10.600.000,00 | 4.800.000 + 4.706.400 + 2.213.280 + 381.600 + 2.000.000 = 14.101.280 | 162.501.280,00 | 127.200.000,00 × 5 ÷ 28 = 22.714.285,71 | 14.101.280 × 10 ÷ 28 = 5.036.171,43 | 100.600.000,00 + 10.600.000,00 − 0,00 = 111.200.000,00 | 110.600.000,00 + 10.600.000,00 − 121.200.000,00 = 0,00 |

### 4.5 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|
| alat berat lama | 9.600.000.000 | 4.287.500.000,00 | 0 | 0 | (9.600.000.000 − 1.200.000.000) ÷ 96 = 87.500.000,00 | 0 | 9.600.000.000 | 4.375.000.000,00 | 0 |
| perancah baja | 1.800.000.000 | 930.000.000,00 | 0 | 0 | (1.800.000.000 − 0) ÷ 60 = 30.000.000,00 | 0 | 1.800.000.000 | 960.000.000,00 | 0 |
| alat angkat baru | 0 | 0,00 | 600.000.000 | 1.500.000.000 | (1.500.000.000 − 150.000.000) ÷ 96 = 14.062.500,00 | 0 | 1.500.000.000 | 14.062.500,00 | 0 |
| kendaraan operasional lapangan | 330.000.000 | 300.000.000,00 | 0 | 0 | 0 | 0 | 330.000.000 | 300.000.000,00 | 0 |
| kendaraan pemasaran | 240.000.000 | 98.000.000,00 | 0 | 0 | (240.000.000 − 48.000.000) ÷ 96 = 2.000.000,00 | 0 | 240.000.000 | 100.000.000,00 | 0 |
| peralatan kantor | 36.000.000 | 19.000.000,00 | 0 | 0 | (36.000.000 − 0) ÷ 36 = 1.000.000,00 | 0 | 36.000.000 | 20.000.000,00 | 0 |

Sewa mulai bulan ini: nilai kini anuitas di muka = 30.000.000 × (1 − (1 + 0,01)^−24) ÷ 0,01 × (1 + 0,01) = 643.674.633,91. Liabilitas akhir = 643.674.633,91 − 30.000.000 = 613.674.633,91; bunga 0. Penyusutan hak guna = 643.674.633,91 ÷ 24 = 26.819.776,41; aset hak guna akhir 616.854.857,49.

Biaya dibayar di muka: amortisasi saldo pembuka = min(9.000.000 ÷ 3; sisa 6.000.000) = 3.000.000; pembayaran baru 3.000.000; saldo akhir = 39.000.000 + 0 − 6.000.000 = 33.000.000. Penyusutan per tujuan: PABRIK 158.382.276,41 (ke pool 3), JUAL 2.000.000,00, UMUM 1.000.000,00.

### 4.6 Pool, alokasi, upah langsung, biaya kontrak (K-29..K-34)
Basis per proyek (GD / SJ / MEP / DB): jam orang 6.856 / 840,4 / 3.840 / 860,8 (jumlah 12.397,2); jam sumber daya 3.568,7 / 592,85 / 2.274 / 366,8 (jumlah 6.802,35); nilai terpasang 2.579.285.000 / 519.179.500 / 1.369.140.000 / 366.120.000 (jumlah 4.833.724.500); luas 4.000 / 6.000 / 1.500 / 2.500 (jumlah 14.000).

Bagian mengikuti kegiatan (K-29a): utilitas lapangan 15.000 × 6.802,35 × 1,007012 = 102.750.721,17; pemeliharaan alat 8.000 × 6.802,35 × 1,007012 = 54.800.384,63; uji mutu 0,002 × 4.833.724.500 × 1,007012 = 9.735.237,15; jumlah 167.286.342,95.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | GD | SJ | MEP | DB |
|---|---|---|---|---|---|---|---|---|---|
| sdm tidak langsung | 198.073.804,80 | 59.422.141,44 | 138.651.663,36 | 138.651.663,36 | 0,00 | 109.540.380,55 | 13.427.324,36 | 61.352.838,58 | 13.753.261,31 |
| staf proyek | 220.499.928,00 | 0,00 | 220.499.928,00 | 220.499.928,00 | 0,00 | 121.942.656,92 | 14.947.580,06 | 68.299.271,09 | 15.310.419,94 |
| penyusutan alat | 158.382.276,41 | 0,00 | 158.382.276,41 | 158.382.276,41 | 0,00 | 83.091.700,64 | 13.803.602,07 | 52.946.598,83 | 8.540.374,87 |
| kantor lapangan | 60.420.720,00 | 0,00 | 60.420.720,00 | 60.420.720,00 | 0,00 | 17.263.062,86 | 25.894.594,29 | 6.473.648,57 | 10.789.414,29 |
| utilitas lapangan | 30.210.360,00 | 15.105.180,00 | 15.105.180,00 | 15.105.180,00 | 0,00 | 15.849.186,20 | 2.632.944,78 | 10.099.209,63 | 1.629.019,39 |
| pemeliharaan alat | 25.175.300,00 | 10.070.120,00 | 15.105.180,00 | 15.105.180,00 | 0,00 | 13.207.655,16 | 2.194.120,65 | 8.416.008,03 | 1.357.516,16 |
| keselamatan kerja | 35.245.420,00 | 0,00 | 35.245.420,00 | 35.245.420,00 | 0,00 | 19.491.707,77 | 2.389.269,43 | 10.917.175,88 | 2.447.266,93 |
| asuransi konstruksi | 25.175.300,00 | 0,00 | 25.175.300,00 | 25.175.300,00 | 0,00 | 13.433.590,11 | 2.704.022,47 | 7.130.838,81 | 1.906.848,61 |
| pengamanan lokasi | 40.280.480,00 | 0,00 | 40.280.480,00 | 40.280.480,00 | 0,00 | 11.508.708,57 | 17.263.062,86 | 4.315.765,71 | 7.192.942,86 |
| uji mutu | 15.105.180,00 | 9.063.108,00 | 6.042.072,00 | 6.042.072,00 | 0,00 | 8.060.154,07 | 1.622.413,48 | 4.278.503,28 | 1.144.109,17 |
| **Jumlah** | 808.568.769,21 | 93.660.549,44 | 714.908.219,77 | 714.908.219,77 | 0,00 | 413.388.802,85 | 96.878.934,45 | 234.229.858,41 | 64.071.173,51 |

**Beban kapasitas menganggur = 0,00**. Pool 1 = biaya SDM TIDAK_LANGSUNG, pool 2 = STAF_PABRIK, pool 3 = penyusutan PABRIK (register + hak guna); pool 4–10 = dasar × indeks inflasi.

| Proyek | Material | Upah langsung = SDM LANGSUNG × jam orang ÷ jumlah jam orang | Subkon + sewa alat | Overhead alokasi | Overhead mengikuti kegiatan | Tunda + mobilisasi | Biaya kontrak |
|---|---|---|---|---|---|---|---|
| GD | 1.960.174.183,46 | 747.082.488,00 × 6.856 ÷ 12.397,2 = 413.157.611,21 | 169.885.000,00 | 413.388.802,85 | 87.850.387,55 | 90.000.000 | 3.134.455.985,07 |
| SJ | 348.973.296,58 | 747.082.488,00 × 840,4 ÷ 12.397,2 = 50.644.348,96 | 72.288.000,00 | 96.878.934,45 | 14.776.802,45 | 0 | 583.561.382,43 |
| MEP | 882.257.370,39 | 747.082.488,00 × 3.840 ÷ 12.397,2 = 231.406.830,08 | 220.170.000,00 | 234.229.858,41 | 55.426.222,44 | 0 | 1.623.490.281,33 |
| DB | 238.632.303,25 | 747.082.488,00 × 860,8 ÷ 12.397,2 = 51.873.697,74 | 32.544.000,00 | 64.071.173,51 | 9.232.930,50 | 350.000.000 | 746.354.105,00 |

### 4.7 EAC, persentase penyelesaian, pendapatan, kerugian, pemeliharaan (K-14, K-15, K-19b, K-19c)
| Proyek | Biaya kontrak kum | Sisa BL = (anggaran VO − terpasang kum) × (1 + kenaikan) | Sisa overhead = anggaran overhead × (1 − progres) | EAC | POC = min(1; biaya kum ÷ EAC) | Pendapatan kum = efektif × POC | Pendapatan bulan ini |
|---|---|---|---|---|---|---|---|
| GD | 22.105.276.858 + 3.134.455.985,07 = 25.239.732.843,14 | (31.192.450.000 − 21.634.110.000) × 1,25 = 11.947.925.000,00 | 3.200.000.000 × (1 − 0,693569) = 980.579.851,86 | 38.168.237.694,99 | 0,661275824 | 37.787.125.728,43 × 0,661275824 = 24.987.712.713,30 | 24.987.712.713,30 − 21.680.066.718,94 = 3.307.645.994,36 |
| SJ | 28.768.757.606 + 583.561.382,43 = 29.352.318.988,20 | (30.563.900.000 − 30.407.499.500) × 1 = 156.400.500,00 | 2.000.000.000 × (1 − 0,994883) = 10.234.328,73 | 29.518.953.816,93 | 0,994354989 | 34.500.000.000,00 × 0,994354989 = 34.305.247.109,13 | 34.305.247.109,13 − 33.657.887.386,49 = 647.359.722,64 |
| MEP | 829.503.609 + 1.623.490.281,33 = 2.452.993.890,52 | (12.823.000.000 − 2.048.480.000) × 1,03 = 11.097.755.600,00 | 1.300.000.000 × (1 − 0,15975) = 1.092.324.417,06 | 14.643.073.907,59 | 0,167519054 | 16.878.707.317,07 × 0,167519054 = 2.827.505.084,66 | 2.827.505.084,66 − 961.035.858,61 = 1.866.469.226,04 |
| DB | 0 + 746.354.105,00 = 746.354.105,00 | (16.124.600.000 − 366.120.000) × 1 = 15.758.480.000,00 | 1.900.000.000 × (1 − 0,022706) = 1.856.859.208,91 | 18.361.693.313,91 | 0,040647346 | 21.500.000.000,00 × 0,040647346 = 873.917.943,36 | 873.917.943,36 − 0,00 = 873.917.943,36 |

| Proyek | Kerugian belum terealisasi = max(0; EAC − efektif) × (1 − POC) | Beban kerugian = − saldo lalu | Beban pemeliharaan = pendapatan × porsi | Perbaikan cacat | Provisi pemeliharaan akhir |
|---|---|---|---|---|---|
| GD | max(0; 38.168.237.694,99 − 37.787.125.728,43) × (1 − 0,661275824) = 129.091.836,73 | 129.091.836,73 − 317.817.439,03 = -188.725.602,29 | 3.307.645.994,36 × 1% = 33.076.459,94 | 0 | 211.500.667,19 + 33.076.459,94 − 0 = 244.577.127,13 |
| SJ | max(0; 29.518.953.816,93 − 34.500.000.000,00) × (1 − 0,994354989) = 0,00 | 0,00 − 0,00 = 0,00 | 647.359.722,64 × 1,5% = 9.710.395,84 | 30.000.000 | 461.038.310,80 + 9.710.395,84 − 30.000.000 = 440.748.706,64 |
| MEP | max(0; 14.643.073.907,59 − 16.878.707.317,07) × (1 − 0,167519054) = 0,00 | 0,00 − 0,00 = 0,00 | 1.866.469.226,04 × 1% = 18.664.692,26 | 0 | 9.610.358,59 + 18.664.692,26 − 0 = 28.275.050,85 |
| DB | max(0; 18.361.693.313,91 − 21.500.000.000,00) × (1 − 0,040647346) = 0,00 | 0,00 − 0,00 = 0,00 | 873.917.943,36 × 0% = 0,00 | 0 | 0,00 + 0,00 − 0 = 0,00 |

### 4.8 Termin, uang muka, retensi, aset dan liabilitas kontrak (K-19, K-19a)
| Proyek | Termin bruto = efektif × porsi | Uang muka diterima | Pelunasan UM = min(saldo + diterima; bruto × porsi UM) | Saldo UM | Retensi ditahan | Retensi ditagih | Saldo retensi | Dasar piutang = bruto − pelunasan − ditahan + ditagih | Dasar PPN = UM + bruto − pelunasan | Posisi neto = lalu + pendapatan − bruto | Aset / liabilitas kontrak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GD | 37.787.125.728,43 × 7% = 2.645.098.800,99 | 0,00 | min(0,00; 264.509.880,10) = 0,00 (mengikat) | 0,00 | 132.254.940,05 | 0,00 | 1.133.908.538,49 | 2.512.843.860,94 | 2.645.098.800,99 | 1.646.994.750,14 + 3.307.645.994,36 − 2.645.098.800,99 = 2.309.541.943,52 | 2.309.541.943,52 / 0,00 |
| SJ | 34.500.000.000,00 × 0% = 0,00 | 0,00 | min(0,00; 0,00) = 0,00 | 0,00 | 0,00 | 0,00 | 1.621.500.000,00 | 0,00 | 0,00 | 1.227.887.386,49 + 647.359.722,64 − 0,00 = 1.875.247.109,13 | 1.875.247.109,13 / 0,00 |
| MEP | 16.878.707.317,07 × 8% = 1.350.296.585,37 | 0,00 | min(3.375.741.463,41; 270.059.317,07) = 270.059.317,07 | 3.105.682.146,34 | 67.514.829,27 | 0,00 | 67.514.829,27 | 1.012.722.439,02 | 1.080.237.268,29 | 961.035.858,61 + 1.866.469.226,04 − 1.350.296.585,37 = 1.477.208.499,29 | 1.477.208.499,29 / 0,00 |
| DB | 21.500.000.000,00 × 0% = 0,00 | 3.225.000.000,00 | min(3.225.000.000,00; 0,00) = 0,00 | 3.225.000.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 3.225.000.000,00 | 0,00 + 873.917.943,36 − 0,00 = 873.917.943,36 | 873.917.943,36 / 0,00 |

### 4.9 Laba rugi (K-16, K-18, K-37, K-40..K-45, K-100, K-83..K-87)
- Pendapatan per kelas pemilik: pemilik swasta 873.917.943,36; pemilik pemerintah 647.359.722,64; pengembang properti 3.307.645.994,36; kontraktor utama pemberi subkon 1.866.469.226,04. **Pendapatan bersih = 6.695.392.886,41**.
- **Beban pokok penjualan** = biaya kontrak 6.087.861.753,83 + pemeliharaan 61.451.548,04 + kerugian kontrak -188.725.602,29 + menganggur 0,00 + varians 0 + penurunan nilai persediaan 391.989,80 = **5.960.979.689,38**.
- Beban tender dan jaminan (K-18) = pemilik swasta (15.000.000.000 + 8.000.000.000) × 0,05% + 15.000.000.000 × 25% × 0,5% = 30.250.000,00; pemilik pemerintah (0 + 12.000.000.000) × 0,04% + 0 × 20% × 0,6% = 4.800.000,00; jumlah 35.050.000,00.
- Komisi = 3.307.645.994,36 × 1% = 33.076.459,94; promosi = 15.000.000 × 1,007012 = 15.105.180,00; listing 4.000.000; pengiriman 0 (K-40); cadangan kerugian piutang akhir 101.639.164,19 − awal 64.755.127,48 = 36.884.036,70.
- **Beban penjualan** = 33.076.459,94 + 15.105.180,00 + 4.000.000 + SDM JUAL 65.333.312,00 + penyusutan JUAL 2.000.000,00 + 36.884.036,70 + tender 35.050.000,00 = **191.448.988,65**.
- Beban umum tunai = 86.000.000 × 1,007012 = 86.603.032,00. **Beban umum** = 86.603.032,00 + SDM UMUM 162.501.280,00 + penyusutan UMUM 1.000.000,00 + imbalan 15.000.000 + amortisasi dibayar di muka 6.000.000 + biaya bersama 10.000.000 = **281.104.312,00**.
- **Lain-lain** = laba pelepasan 0,00 + lain-lain 3.000.000 − provisi 0 = **3.000.000,00**.
- **Laba usaha** = 6.695.392.886,41 − 5.960.979.689,38 − 191.448.988,65 − 281.104.312,00 + 3.000.000,00 = **264.859.896,39**. Penyusutan total = register 134.562.500,00 + hak guna 26.819.776,41 = 161.382.276,41; EBITDA 426.242.172,80.
- Beban keuangan = 6.850.000.000 × 10% ÷ 12 = 57.083.333,33 + 0,00 × 12% ÷ 12 = 0,00 + bunga sewa 0,00 − pendapatan bunga 2.000.000 = **55.083.333,33**. **Laba sebelum pajak = 209.776.563,05**.
- PPh: dasar kumulatif -65.130.574,70 + koreksi 20.000.000 − rugi fiskal 0 = -45.130.574,70; PPh tahun berjalan = max(0; itu) × 22% = 0,00; beban pajak kini = 0,00 − 0,00 = **0,00**. Pajak tangguhan = 15.000.000 − (12.000.000) = 3.000.000.
- **Laba bersih** = 209.776.563,05 − 0,00 − 3.000.000 = **206.776.563,05**. OCI 0; laba komprehensif 206.776.563,05.

### 4.10 PPN, PPh, modal kerja (K-80..K-96)
- PPN keluaran = (3.225.000.000,00 × 100% + 0,00 × 100% + 2.645.098.800,99 × 100% + 1.080.237.268,29 × 95%) × 11% = 758.595.662,65.
- Pembelian engine = material diterima 3.651.070.311,51 + subkon dan sewa alat 494.887.000,00 = 4.145.957.311,51. Overhead tunai engine (pool 4–10 + bertarif) = 398.899.102,95. Dasar non-bahan = 86.603.032,00 + 398.899.102,95 + 0 + 15.105.180,00 + 4.000.000 + 35.050.000,00 = 539.657.314,95.
- PPN masukan = (4.145.957.311,51 + 539.657.314,95 + capex 600.000.000) × 11% × 90% = 523.275.848,02. Setoran = 264.158.162,92. **Saldo PPN** = 264.158.162,92 + 758.595.662,65 − 523.275.848,02 − 264.158.162,92 = **235.319.814,63**.
- **Utang PPh** = 20.000.000,00 + 0,00 − 40.000.000 − 0 = **-20.000.000,00** (**lebih bayar**, tetap di liabilitas modal kerja sebagai angka negatif, K-84, K-96).
- Piutang = dasar piutang × (1 + porsi kena PPN × PPN) × hari ÷ hari kalender: pemilik swasta 0,00 × 1,11 × 30 ÷ 28 = 0,00; pemilik pemerintah 0,00 × 1,11 × 60 ÷ 28 = 0,00; pengembang properti 2.512.843.860,94 × 1,11 × 45 ÷ 28 = 4.482.733.959,07; kontraktor utama pemberi subkon 1.012.722.439,02 × 1,1045 × 30 ÷ 28 = 1.198.448.500,61; cadangan 101.639.164,19.
- Utang usaha = 4.145.957.311,51 × 1,099 × 30 ÷ 28 = 4.881.864.734,31. Utang lain = 539.657.314,95 × 1,099 × 20 ÷ 28 = 423.630.992,24. Akrual = (86.603.032,00 + 398.899.102,95) × 6 ÷ 28 = 104.036.171,78. Imbalan kerja = 615.000.000 + 15.000.000 − 40.000.000 + 0 = 590.000.000. Provisi umum = 35.000.000 + 0 − 0 = 35.000.000.
- **Aset modal kerja** = piutang 5.681.182.459,68 − cadangan 101.639.164,19 + persediaan 1.726.607.820,80 + aset kontrak 6.535.915.495,30 + retensi 2.822.923.367,76 + uang muka pemasok 80.000.000 + dibayar di muka 33.000.000 = **16.777.989.979,36**.
- **Liabilitas modal kerja** = utang usaha 4.881.864.734,31 + utang lain 423.630.992,24 + akrual 104.036.171,78 + THR 668.312.000,00 + gaji 213.292.821,43 + BPJS 31.756.076,00 + bonus 0,00 + imbalan 590.000.000 + PPh -20.000.000,00 + PPN 235.319.814,63 + provisi 35.000.000 + liabilitas kontrak 0,00 + uang muka kontrak 6.330.682.146,34 + provisi pemeliharaan 713.600.884,62 + provisi kerugian 129.091.836,73 = **14.336.587.478,06**.

### 4.11 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = 206.776.563,05 + penyusutan 161.382.276,41 + pajak tangguhan 3.000.000 − laba pelepasan 0,00 − (aset MK 16.777.989.979,36 − 14.093.574.977,00) + (liabilitas MK 14.336.587.478,06 − 10.632.746.899,77) − pengukuran kembali 0 = **1.390.584.415,40**.
- **Investasi** = hasil pelepasan 0 − capex 600.000.000 = **-600.000.000**. **Pendanaan sebelum rekening koran** = 0 − 150.000.000 − pokok sewa 30.000.000,00 − dividen 0 = **-180.000.000,00**.
- Kas sebelum rekening koran = 5.252.664.785,02 + 1.390.584.415,40 + -600.000.000 + -180.000.000,00 = 5.863.249.200,42; tidak ada penarikan atau pelunasan (saldo rekening koran nol dan kas di atas minimum). **Pendanaan** = -180.000.000,00; arus kas bersih 610.584.415,40; **kas akhir 5.863.249.200,42**. Uji kas metode langsung: kas akhir 5.863.249.200,42 (selisih 0,00).

### 4.12 Neraca (K-102)
- **Jumlah aset** = kas 5.863.249.200,42 + aset MK 16.777.989.979,36 + aset tetap (13.506.000.000 − 5.769.062.500,00) + AdP 0 + hak guna 616.854.857,49 + pajak tangguhan 12.000.000 = **31.007.031.537,27**.
- **Jumlah liabilitas** = liabilitas MK 14.336.587.478,06 + kredit investasi 6.700.000.000 + rekening koran 0,00 + liabilitas sewa 613.674.633,91 = **21.650.262.111,97**.
- **Ekuitas** = modal 6.000.000.000 + saldo laba (3.149.992.862,24 + 206.776.563,05 − 0 = 3.356.769.425,30) + OCI 0 = **9.356.769.425,30**. Aset − liabilitas − ekuitas = 0,00.

## 5. Hitungan tangan Maret 2027 (2027-03, 31 hari, hari kerja 25, indeks inflasi 1,01204706, indeks upah 1,06)

### 5.1 Volume terpasang, VO, nilai terpasang, progres (K-12, K-13)
| Proyek | Item | Volume = take-off × kurva S + VO | VO kumulatif |
|---|---|---|---|
| GD | persiapan dan tanah | 8.000 × 0,015 + 0 = 120 | 0 |
| GD | pondasi dan struktur | 2.500 × 0,06 + 0 = 150 | 130 |
| GD | arsitektur dan finishing | 30.000 × 0,08 + 0 = 2.400 | -500 |
| GD | mekanikal dan elektrikal | 25.000 × 0,07 + 0 = 1.750 | 0 |
| GD | pekerjaan luar dan sipil | 6.000 × 0,04 + 0 = 240 | 0 |
| MEP | pondasi dan struktur | 200 × 0,3 + 0 = 60 | 0 |
| MEP | arsitektur dan finishing | 12.000 × 0,12 + 0 = 1.440 | 0 |
| MEP | mekanikal dan elektrikal | 60.000 × 0,15 + 3.000 = 12.000 | 3.000 |
| DB | persiapan dan tanah | 5.000 × 0,3 + 0 = 1.500 | 0 |
| DB | pondasi dan struktur | 1.200 × 0,08 + 0 = 96 | 0 |
| DB | arsitektur dan finishing | 15.000 × 0,03 + 0 = 450 | 0 |
| DB | mekanikal dan elektrikal | 18.000 × 0,02 + 0 = 360 | 0 |

| Proyek | VO dikerjakan (Rp) | VO sah = × porsi sah | VO sah kumulatif | Nilai kontrak efektif | Nilai terpasang bulan ini | Nilai terpasang kum | Anggaran BL termasuk VO | Progres fisik |
|---|---|---|---|---|---|---|---|---|
| GD | 0,00 | 0,00 × 0% = 0,00 | 319.773.455,70 | 37.467.352.272,73 + 319.773.455,70 = 37.787.125.728,43 | 2.059.715.000,00 | 21.634.110.000 + 2.059.715.000 = 23.693.825.000 | 31.192.450.000 | 0,759601 |
| SJ | 0,00 | 0,00 × 0% = 0,00 | 0,00 | 34.500.000.000,00 + 0,00 = 34.500.000.000,00 | 0,00 | 30.407.499.500 + 0 = 30.407.499.500 | 30.563.900.000 | 0,994883 |
| MEP | 450.000.000,00 | 450.000.000,00 × 80% = 360.000.000,00 | 360.000.000,00 | 16.878.707.317,07 + 360.000.000,00 = 17.238.707.317,07 | 2.230.860.000,00 | 2.048.480.000 + 2.230.860.000 = 4.279.340.000 | 13.146.100.000 | 0,325522 |
| DB | 0,00 | 0,00 × 0% = 0,00 | 0,00 | 21.500.000.000,00 + 0,00 = 21.500.000.000,00 | 903.042.000,00 | 366.120.000 + 903.042.000 = 1.269.162.000 | 16.124.600.000 | 0,07871 |

### 5.2 Material (K-20..K-23)
| Material | Pemakaian rencana (Σ volume × koefisien × (1 + waste)) | Target = pemakaian bulan berikut × hari stok ÷ hari kalender | Diterima = max(0; pakai + target − stok awal) | Stok akhir | Nilai diterima | Harga rata-rata = (saldo awal + diterima Rp) ÷ (stok awal + diterima) | Nilai terpasang | Saldo akhir Rp | Cadangan usang = saldo × porsi | Beban usang |
|---|---|---|---|---|---|---|---|---|---|---|
| semen dan beton siap pakai | 509,232 | 509,232 × 5 ÷ 31 = 82,1342 | max(0; 509,232 + 82,1342 − 90,9343) = 500,4319 | 82,1342 | 500,4319 × 1.180.000 = 590.509.651,24 | (104.393.941,80 + 590.509.651,24) ÷ (90,9343 + 500,4319) = 1.175.081,7017 | 598.389.205,12 | 96.514.387,92 | 96.514.387,92 × 0% = 0,00 | 0,00 − 0,00 = 0,00 |
| baja tulangan | 39.060 | 39.060 × 15 ÷ 31 = 18.900 | max(0; 39.060 + 18.900 − 20.925) = 37.035 | 18.900 | 37.035 × 14.600 = 540.711.000,00 | (303.213.572,98 + 540.711.000,00) ÷ (20.925 + 37.035) = 14.560,4654 | 568.731.777,44 | 275.192.795,54 | 275.192.795,54 × 0% = 0,00 | 0,00 − 0,00 = 0,00 |
| kayu dan bekisting | 1.998 | 1.998 × 10 ÷ 31 = 644,5161 | max(0; 1.998 + 644,5161 − 713,5714) = 1.928,9447 | 644,5161 | 1.928,9447 × 175.000 = 337.565.322,58 | (124.597.151,67 + 337.565.322,58) ÷ (713,5714 + 1.928,9447) = 174.894,8546 | 349.439.919,55 | 112.722.554,70 | 112.722.554,70 × 5% = 5.636.127,73 | 5.636.127,73 − 6.229.857,58 = -593.729,85 |
| bata dan blok | 4.461,6 | 4.461,6 × 10 ÷ 31 = 1.439,2258 | max(0; 4.461,6 + 1.439,2258 − 1.593,4286) = 4.307,3972 | 1.439,2258 | 4.307,3972 × 98.000 = 422.124.929,03 | (155.417.763,93 + 422.124.929,03) ÷ (1.593,4286 + 4.307,3972) = 97.874,8928 | 436.678.621,51 | 140.864.071,45 | 140.864.071,45 × 0% = 0,00 | 0,00 − 0,00 = 0,00 |
| keramik dan lapisan akhir | 4.729,725 | 4.729,725 × 15 ÷ 31 = 2.288,5766 | max(0; 4.729,725 + 2.288,5766 − 2.533,7812) = 4.484,5204 | 2.288,5766 | 4.484,5204 × 158.000 = 708.554.217,34 | (392.312.661,82 + 708.554.217,34) ÷ (2.533,7812 + 4.484,5204) = 156.856,5929 | 741.888.549,00 | 358.978.330,16 | 358.978.330,16 × 0% = 0,00 | 0,00 − 0,00 = 0,00 |
| kabel dan pipa | 15.831,42 | 15.831,42 × 20 ÷ 31 = 10.213,8194 | max(0; 15.831,42 + 10.213,8194 − 11.308,1571) = 14.737,0822 | 10.213,8194 | 14.737,0822 × 47.000 = 692.642.863,96 | (528.955.382,82 + 692.642.863,96) ÷ (11.308,1571 + 14.737,0822) = 46.902,938 | 742.540.110,79 | 479.058.135,99 | 479.058.135,99 × 0% = 0,00 | 0,00 − 0,00 = 0,00 |
| aspal dan agregat | 29,376 | 29,376 × 7 ÷ 31 = 6,6333 | max(0; 29,376 + 6,6333 − 25,456) = 10,5533 | 6,6333 | 10,5533 × 960.000 = 10.131.158,71 | (22.401.280,00 + 10.131.158,71) ÷ (25,456 + 10,5533) = 903.445,7058 | 26.539.621,05 | 5.992.817,66 | 5.992.817,66 × 0% = 0,00 | 0,00 − 0,00 = 0,00 |
| cat dan pelapis | 1.569,2 | 1.569,2 × 30 ÷ 31 = 1.518,5806 | max(0; 1.569,2 + 1.518,5806 − 1.681,2857) = 1.406,4949 | 1.518,5806 | 1.406,4949 × 62.000 = 87.202.685,71 | (103.618.289,16 + 87.202.685,71) ÷ (1.681,2857 + 1.406,4949) = 61.798,747 | 96.974.593,79 | 93.846.381,09 | 93.846.381,09 × 2% = 1.876.927,62 | 1.876.927,62 − 2.072.365,78 = -195.438,16 |

Nilai material diterima = 3.389.441.828,58. Beban penurunan nilai persediaan = -789.168,01. Persediaan neraca = 1.563.169.474,50 − 7.513.055,36 = 1.555.656.419,15.

### 5.3 Subkon, sumber daya, sewa alat, jam orang (K-24, K-25, K-27)
| Proyek | Biaya material terpasang (Σ pemakaian rencana × harga rata-rata) | Subkon (volume × porsi × opname) | Sewa alat (Σ volume × jam × porsi sewa × tarif) | Jam sumber daya proyek | Jam orang proyek | Overhead tunda | Mobilisasi |
|---|---|---|---|---|---|---|---|
| GD | 1.561.865.748,38 | 2.400 × 0,4 × 115.000 = 110.400.000,00 | 38.115.000,00 | 3.006,9 | 5.584 | 1 × 45.000.000 = 45.000.000 | 0 |
| SJ | 0,00 |  = 0,00 | 0,00 | 0 | 0 | 0 | 150.000.000 |
| MEP | 1.370.209.634,51 | 1.440 × 0,3 × 125.000 + 12.000 × 0,5 × 55.000 = 384.000.000,00 | 30.690.000,00 | 3.918 | 6.432 | 0 | 0 |
| DB | 629.107.015,37 |  = 0,00 | 52.911.000,00 | 1.084,2 | 2.652 | 0 | 0 |

| Sumber daya | Jam tersedia = hari kerja × shift × jam × unit × (1 − henti) | Jam dibutuhkan | Jam milik sendiri = × (1 − porsi sewa) | Utilisasi |
|---|---|---|---|---|
| alat gali dan angkut | 25 × 2 × 7 × 2 × 0,9 = 630 | 364,2 | 218,52 | 0,346857143 |
| alat angkat | 25 × 1 × 8 × 1 × 0,95 = 190 | 263,5 | 184,45 | 0,970789474 |
| perancah dan bekisting | 25 × 1 × 8 × 7 × 1 = 1.400 | 1.746 | 1.396,8 | 0,997714286 |
| regu tukang | 25 × 1 × 8 × 24 × 1 = 4.800 | 5.635,4 | 5.635,4 | 1,174041667 |

Utilisasi penentu = 1,174041667 (regu tukang). **Faktor serap = min(1; 1,174041667 ÷ 0,85) = 1**.

### 5.4 SDM dan upah harian/borongan (K-50..K-58)
Upah harian = jam orang item berbasis JAM 3.033,6 × 25.000 × 1,06 = 80.390.400,00; borongan = (1.620 × 30.000 + 2.898 × 95.000) × 1,06 = 343.344.600,00; jumlah 423.735.000,00.

| Kelompok | Dasar upah | Gaji = orang × dasar × (1 + lembur) | Upah harian dan borongan | THR | Bonus | BPJS (Kes + JHT + JKK + JKM + JP) | Biaya SDM | Utang gaji | Utang BPJS | THR akhir | Bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.452.000 | 60 × 4.452.000 × 1,15 = 307.188.000 | 423.735.000,00 | 22.260.000,00 | 11.130.000,00 | 10.684.800 + 9.883.440 + 4.647.888 + 801.360 + 5.342.400 = 31.359.888 | 795.672.888,00 | 730.923.000,00 × 5 ÷ 31 = 117.890.806,45 | 31.359.888 × 10 ÷ 31 = 10.116.092,90 | 233.520.000,00 + 22.260.000,00 − 255.780.000,00 = 0,00 | 0,00 + 11.130.000,00 − 0,00 = 11.130.000,00 |
| TIDAK_LANGSUNG | 6.148.000 | 24 × 6.148.000 × 1,1 = 162.307.200 | 0,00 | 12.296.000,00 | 6.148.000,00 | 5.902.080 + 5.459.424 + 2.567.405 + 442.656 + 2.951.040 = 17.322.605 | 198.073.804,80 | 162.307.200,00 × 5 ÷ 31 = 26.178.580,65 | 17.322.605 × 10 ÷ 31 = 5.587.937,03 | 128.992.000,00 + 12.296.000,00 − 141.288.000,00 = 0,00 | 0,00 + 6.148.000,00 − 0,00 = 6.148.000,00 |
| STAF_PABRIK | 9.540.000 | 18 × 9.540.000 × 1 = 171.720.000 | 0,00 | 14.310.000,00 | 14.310.000,00 | 6.868.800 + 6.353.640 + 2.987.928 + 515.160 + 3.434.400 = 20.159.928 | 220.499.928,00 | 171.720.000,00 × 5 ÷ 31 = 27.696.774,19 | 20.159.928 × 10 ÷ 31 = 6.503.202,58 | 150.120.000,00 + 14.310.000,00 − 164.430.000,00 = 0,00 | 0,00 + 14.310.000,00 − 0,00 = 14.310.000,00 |
| JUAL | 8.480.000 | 6 × 8.480.000 × 1 = 50.880.000 | 0,00 | 4.240.000,00 | 4.240.000,00 | 2.035.200 + 1.882.560 + 885.312 + 152.640 + 1.017.600 = 5.973.312 | 65.333.312,00 | 50.880.000,00 × 5 ÷ 31 = 8.206.451,61 | 5.973.312 × 10 ÷ 31 = 1.926.874,84 | 44.480.000,00 + 4.240.000,00 − 48.720.000,00 = 0,00 | 0,00 + 4.240.000,00 − 0,00 = 4.240.000,00 |
| UMUM | 12.720.000 | 10 × 12.720.000 × 1 = 127.200.000 | 0,00 | 10.600.000,00 | 10.600.000,00 | 4.800.000 + 4.706.400 + 2.213.280 + 381.600 + 2.000.000 = 14.101.280 | 162.501.280,00 | 127.200.000,00 × 5 ÷ 31 = 20.516.129,03 | 14.101.280 × 10 ÷ 31 = 4.548.800,00 | 111.200.000,00 + 10.600.000,00 − 121.800.000,00 = 0,00 | 0,00 + 10.600.000,00 − 0,00 = 10.600.000,00 |

### 5.5 Aset tetap register, sewa, biaya dibayar di muka (K-60..K-65)
| Aset | Harga awal | Akumulasi awal | Capex ke AdP | Pindah dari AdP | Penyusutan | Laba pelepasan | Harga akhir | Akumulasi akhir | AdP akhir |
|---|---|---|---|---|---|---|---|---|---|
| alat berat lama | 9.600.000.000 | 4.375.000.000,00 | 0 | 0 | (9.600.000.000 − 1.200.000.000) ÷ 96 = 87.500.000,00 | 0 | 9.600.000.000 | 4.462.500.000,00 | 0 |
| perancah baja | 1.800.000.000 | 960.000.000,00 | 0 | 0 | (1.800.000.000 − 0) ÷ 60 = 30.000.000,00 | 0 | 1.800.000.000 | 990.000.000,00 | 0 |
| alat angkat baru | 1.500.000.000 | 14.062.500,00 | 0 | 0 | (1.500.000.000 − 150.000.000) ÷ 96 = 14.062.500,00 | 0 | 1.500.000.000 | 28.125.000,00 | 0 |
| kendaraan operasional lapangan | 330.000.000 | 300.000.000,00 | 0 | 0 | 0 | 45.000.000 − (330.000.000 − 300.000.000,00) = 15.000.000,00 | 0 | 0,00 | 0 |
| kendaraan pemasaran | 240.000.000 | 100.000.000,00 | 0 | 0 | (240.000.000 − 48.000.000) ÷ 96 = 2.000.000,00 | 0 | 240.000.000 | 102.000.000,00 | 0 |
| peralatan kantor | 36.000.000 | 20.000.000,00 | 0 | 0 | (36.000.000 − 0) ÷ 36 = 1.000.000,00 | 0 | 36.000.000 | 21.000.000,00 | 0 |

Sewa: bunga = 613.674.633,91 × 0,01 = 6.136.746,34; liabilitas akhir = 613.674.633,91 + 6.136.746,34 − 30.000.000 = 589.811.380,25; penyusutan hak guna 26.819.776,41; aset hak guna akhir 590.035.081,08; porsi pokok 23.863.253,66.

Biaya dibayar di muka: amortisasi saldo pembuka = min(9.000.000 ÷ 3; sisa 3.000.000) = 3.000.000; pembayaran baru 3.000.000; saldo akhir = 33.000.000 + 0 − 6.000.000 = 27.000.000. Penyusutan per tujuan: PABRIK 158.382.276,41 (ke pool 3), JUAL 2.000.000,00, UMUM 1.000.000,00.

### 5.6 Pool, alokasi, upah langsung, biaya kontrak (K-29..K-34)
Basis per proyek (GD / SJ / MEP / DB): jam orang 5.584 / 0 / 6.432 / 2.652 (jumlah 14.668); jam sumber daya 3.006,9 / 0 / 3.918 / 1.084,2 (jumlah 8.009,1); nilai terpasang 2.059.715.000 / 0 / 2.230.860.000 / 903.042.000 (jumlah 5.193.617.000); luas 4.000 / 3.000 / 1.500 / 2.500 (jumlah 11.000).

Bagian mengikuti kegiatan (K-29a): utilitas lapangan 16.000 × 8.009,1 × 1,01204706 = 129.689.377,73; pemeliharaan alat 0 × 8.009,1 × 1,01204706 = 0,00; uji mutu 0,0025 × 5.193.617.000 × 1,01204706 = 13.140.462,04; jumlah 142.829.839,77.

| Pool | Nilai (bagian dasar) | Variabel | Tetap | Tetap diserap | Tidak terserap | GD | SJ | MEP | DB |
|---|---|---|---|---|---|---|---|---|---|
| sdm tidak langsung | 198.073.804,80 | 59.422.141,44 | 138.651.663,36 | 138.651.663,36 | 0,00 | 75.405.244,48 | 0,00 | 86.856.470,72 | 35.812.089,61 |
| staf proyek | 220.499.928,00 | 0,00 | 220.499.928,00 | 220.499.928,00 | 0,00 | 83.942.705,07 | 0,00 | 96.690.451,11 | 39.866.771,82 |
| penyusutan alat | 158.382.276,41 | 0,00 | 158.382.276,41 | 158.382.276,41 | 0,00 | 59.462.319,98 | 0,00 | 77.479.586,84 | 21.440.369,59 |
| kantor lapangan | 60.722.823,60 | 0,00 | 60.722.823,60 | 60.722.823,60 | 0,00 | 22.081.026,76 | 16.560.770,07 | 8.280.385,04 | 13.800.641,73 |
| utilitas lapangan | 30.361.411,80 | 15.180.705,90 | 15.180.705,90 | 15.180.705,90 | 0,00 | 11.398.750,06 | 0,00 | 14.852.606,59 | 4.110.055,15 |
| pemeliharaan alat | 25.301.176,50 | 10.120.470,60 | 15.180.705,90 | 15.180.705,90 | 0,00 | 9.498.958,39 | 0,00 | 12.377.172,16 | 3.425.045,96 |
| keselamatan kerja | 35.421.647,10 | 0,00 | 35.421.647,10 | 35.421.647,10 | 0,00 | 13.484.761,21 | 0,00 | 15.532.590,27 | 6.404.295,62 |
| asuransi konstruksi | 25.301.176,50 | 0,00 | 25.301.176,50 | 25.301.176,50 | 0,00 | 10.034.088,53 | 0,00 | 10.867.836,92 | 4.399.251,05 |
| pengamanan lokasi | 40.481.882,40 | 0,00 | 40.481.882,40 | 40.481.882,40 | 0,00 | 14.720.684,51 | 11.040.513,38 | 5.520.256,69 | 9.200.427,82 |
| uji mutu | 15.180.705,90 | 9.108.423,54 | 6.072.282,36 | 6.072.282,36 | 0,00 | 6.020.453,12 | 0,00 | 6.520.702,15 | 2.639.550,63 |
| **Jumlah** | 809.726.833,01 | 93.831.741,48 | 715.895.091,53 | 715.895.091,53 | 0,00 | 306.048.992,10 | 27.601.283,45 | 334.978.058,50 | 141.098.498,96 |

**Beban kapasitas menganggur = 0,00**. Pool 1 = biaya SDM TIDAK_LANGSUNG, pool 2 = STAF_PABRIK, pool 3 = penyusutan PABRIK (register + hak guna); pool 4–10 = dasar × indeks inflasi.

| Proyek | Material | Upah langsung = SDM LANGSUNG × jam orang ÷ jumlah jam orang | Subkon + sewa alat | Overhead alokasi | Overhead mengikuti kegiatan | Tunda + mobilisasi | Biaya kontrak |
|---|---|---|---|---|---|---|---|
| GD | 1.561.865.748,38 | 795.672.888,00 × 5.584 ÷ 14.668 = 302.906.831,65 | 148.515.000,00 | 306.048.992,10 | 53.901.310,15 | 45.000.000 | 2.418.237.882,28 |
| SJ | 0,00 | 795.672.888,00 × 0 ÷ 14.668 = 0,00 | 0,00 | 27.601.283,45 | 0,00 | 150.000.000 | 177.601.283,45 |
| MEP | 1.370.209.634,51 | 795.672.888,00 × 6.432 ÷ 14.668 = 348.907.009,52 | 414.690.000,00 | 334.978.058,50 | 69.087.544,36 | 0 | 2.537.872.246,88 |
| DB | 629.107.015,37 | 795.672.888,00 × 2.652 ÷ 14.668 = 143.859.046,84 | 52.911.000,00 | 141.098.498,96 | 19.840.985,26 | 0 | 986.816.546,42 |

### 5.7 EAC, persentase penyelesaian, pendapatan, kerugian, pemeliharaan (K-14, K-15, K-19b, K-19c)
| Proyek | Biaya kontrak kum | Sisa BL = (anggaran VO − terpasang kum) × (1 + kenaikan) | Sisa overhead = anggaran overhead × (1 − progres) | EAC | POC = min(1; biaya kum ÷ EAC) | Pendapatan kum = efektif × POC | Pendapatan bulan ini |
|---|---|---|---|---|---|---|---|
| GD | 25.239.732.843 + 2.418.237.882,28 = 27.657.970.725,42 | (31.192.450.000 − 23.693.825.000) × 1,25 = 9.373.281.250,00 | 3.200.000.000 × (1 − 0,759601) = 769.275.898,49 | 37.800.527.873,91 | 0,731682129 | 37.787.125.728,43 × 0,731682129 = 27.648.164.615,07 | 27.648.164.615,07 − 24.987.712.713,30 = 2.660.451.901,77 |
| SJ | 29.352.318.988 + 177.601.283,45 = 29.529.920.271,65 | (30.563.900.000 − 30.407.499.500) × 1 = 156.400.500,00 | 2.000.000.000 × (1 − 0,994883) = 10.234.328,73 | 29.696.555.100,39 | 0,994388749 | 34.500.000.000,00 × 0,994388749 = 34.306.411.835,59 | 34.306.411.835,59 − 34.305.247.109,13 = 1.164.726,46 |
| MEP | 2.452.993.891 + 2.537.872.246,88 = 4.990.866.137,40 | (13.146.100.000 − 4.279.340.000) × 1,03 = 9.132.762.800,00 | 1.300.000.000 × (1 − 0,325522) = 876.821.871,13 | 15.000.450.808,53 | 0,33271441 | 17.238.707.317,07 × 0,33271441 = 5.735.566.330,61 | 5.735.566.330,61 − 2.827.505.084,66 = 2.908.061.245,96 |
| DB | 746.354.105 + 986.816.546,42 = 1.733.170.651,42 | (16.124.600.000 − 1.269.162.000) × 1 = 14.855.438.000,00 | 1.900.000.000 × (1 − 0,07871) = 1.750.451.620,51 | 18.339.060.271,93 | 0,094507059 | 21.500.000.000,00 × 0,094507059 = 2.031.901.768,85 | 2.031.901.768,85 − 873.917.943,36 = 1.157.983.825,49 |

| Proyek | Kerugian belum terealisasi = max(0; EAC − efektif) × (1 − POC) | Beban kerugian = − saldo lalu | Beban pemeliharaan = pendapatan × porsi | Perbaikan cacat | Provisi pemeliharaan akhir |
|---|---|---|---|---|---|
| GD | max(0; 37.800.527.873,91 − 37.787.125.728,43) × (1 − 0,731682129) = 3.596.035,14 | 3.596.035,14 − 129.091.836,73 = -125.495.801,59 | 2.660.451.901,77 × 1% = 26.604.519,02 | 0 | 244.577.127,13 + 26.604.519,02 − 0 = 271.181.646,15 |
| SJ | max(0; 29.696.555.100,39 − 34.500.000.000,00) × (1 − 0,994388749) = 0,00 | 0,00 − 0,00 = 0,00 | 1.164.726,46 × 1,5% = 17.470,90 | 20.000.000 | 440.748.706,64 + 17.470,90 − 20.000.000 = 420.766.177,53 |
| MEP | max(0; 15.000.450.808,53 − 17.238.707.317,07) × (1 − 0,33271441) = 0,00 | 0,00 − 0,00 = 0,00 | 2.908.061.245,96 × 1% = 29.080.612,46 | 0 | 28.275.050,85 + 29.080.612,46 − 0 = 57.355.663,31 |
| DB | max(0; 18.339.060.271,93 − 21.500.000.000,00) × (1 − 0,094507059) = 0,00 | 0,00 − 0,00 = 0,00 | 1.157.983.825,49 × 0% = 0,00 | 0 | 0,00 + 0,00 − 0 = 0,00 |

### 5.8 Termin, uang muka, retensi, aset dan liabilitas kontrak (K-19, K-19a)
| Proyek | Termin bruto = efektif × porsi | Uang muka diterima | Pelunasan UM = min(saldo + diterima; bruto × porsi UM) | Saldo UM | Retensi ditahan | Retensi ditagih | Saldo retensi | Dasar piutang = bruto − pelunasan − ditahan + ditagih | Dasar PPN = UM + bruto − pelunasan | Posisi neto = lalu + pendapatan − bruto | Aset / liabilitas kontrak |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GD | 37.787.125.728,43 × 6% = 2.267.227.543,71 | 0,00 | min(0,00; 226.722.754,37) = 0,00 (mengikat) | 0,00 | 113.361.377,19 | 0,00 | 1.247.269.915,67 | 2.153.866.166,52 | 2.267.227.543,71 | 2.309.541.943,52 + 2.660.451.901,77 − 2.267.227.543,71 = 2.702.766.301,58 | 2.702.766.301,58 / 0,00 |
| SJ | 34.500.000.000,00 × 6% = 2.070.000.000,00 | 0,00 | min(0,00; 310.500.000,00) = 0,00 (mengikat) | 0,00 | 103.500.000,00 | 1.725.000.000,00 | 0,00 | 3.691.500.000,00 | 2.070.000.000,00 | 1.875.247.109,13 + 1.164.726,46 − 2.070.000.000,00 = -193.588.164,41 | 0,00 / 193.588.164,41 |
| MEP | 17.238.707.317,07 × 10% = 1.723.870.731,71 | 0,00 | min(3.105.682.146,34; 344.774.146,34) = 344.774.146,34 | 2.760.908.000,00 | 86.193.536,59 | 0,00 | 153.708.365,85 | 1.292.903.048,78 | 1.379.096.585,37 | 1.477.208.499,29 + 2.908.061.245,96 − 1.723.870.731,71 = 2.661.399.013,54 | 2.661.399.013,54 / 0,00 |
| DB | 21.500.000.000,00 × 5% = 1.075.000.000,00 | 0,00 | min(3.225.000.000,00; 161.250.000,00) = 161.250.000,00 | 3.063.750.000,00 | 53.750.000,00 | 0,00 | 53.750.000,00 | 860.000.000,00 | 913.750.000,00 | 873.917.943,36 + 1.157.983.825,49 − 1.075.000.000,00 = 956.901.768,85 | 956.901.768,85 / 0,00 |

### 5.9 Laba rugi (K-16, K-18, K-37, K-40..K-45, K-100, K-83..K-87)
- Pendapatan per kelas pemilik: pemilik swasta 1.157.983.825,49; pemilik pemerintah 1.164.726,46; pengembang properti 2.660.451.901,77; kontraktor utama pemberi subkon 2.908.061.245,96. **Pendapatan bersih = 6.727.661.699,67**.
- **Beban pokok penjualan** = biaya kontrak 6.120.527.959,04 + pemeliharaan 55.702.602,37 + kerugian kontrak -125.495.801,59 + menganggur 0,00 + varians 0 + penurunan nilai persediaan -789.168,01 = **6.049.945.591,81**.
- Beban tender dan jaminan (K-18) = pemilik swasta (25.000.000.000 + 6.000.000.000) × 0,05% + 25.000.000.000 × 25% × 0,5% = 46.750.000,00; pemilik pemerintah (18.000.000.000 + 0) × 0,04% + 18.000.000.000 × 20% × 0,6% = 28.800.000,00; jumlah 75.550.000,00.
- Komisi = 2.660.451.901,77 × 1% = 26.604.519,02; promosi = 15.000.000 × 1,01204706 = 15.180.705,90; listing 4.000.000; pengiriman 0 (K-40); cadangan kerugian piutang akhir 92.467.604,05 − awal 101.639.164,19 = -9.171.560,14.
- **Beban penjualan** = 26.604.519,02 + 15.180.705,90 + 4.000.000 + SDM JUAL 65.333.312,00 + penyusutan JUAL 2.000.000,00 + -9.171.560,14 + tender 75.550.000,00 = **179.496.976,78**.
- Beban umum tunai = 86.000.000 × 1,01204706 = 87.036.047,16. **Beban umum** = 87.036.047,16 + SDM UMUM 162.501.280,00 + penyusutan UMUM 1.000.000,00 + imbalan 15.000.000 + amortisasi dibayar di muka 6.000.000 + biaya bersama 10.000.000 = **281.537.327,16**.
- **Lain-lain** = laba pelepasan 15.000.000,00 + lain-lain 0 − provisi 0 = **15.000.000,00**.
- **Laba usaha** = 6.727.661.699,67 − 6.049.945.591,81 − 179.496.976,78 − 281.537.327,16 + 15.000.000,00 = **231.681.803,92**. Penyusutan total = register 134.562.500,00 + hak guna 26.819.776,41 = 161.382.276,41; EBITDA 393.064.080,33.
- Beban keuangan = 6.700.000.000 × 10% ÷ 12 = 55.833.333,33 + 0,00 × 12% ÷ 12 = 0,00 + bunga sewa 6.136.746,34 − pendapatan bunga 2.000.000 = **59.970.079,67**. **Laba sebelum pajak = 171.711.724,25**.
- PPh: dasar kumulatif 106.581.149,54 + koreksi 30.000.000 − rugi fiskal 0 = 136.581.149,54; PPh tahun berjalan = max(0; itu) × 22% = 30.047.852,90; beban pajak kini = 30.047.852,90 − 0,00 = **30.047.852,90**. Pajak tangguhan = 12.000.000 − (-4.000.000) = 16.000.000 (saldo negatif mengurangi jumlah aset, K-85).
- **Laba bersih** = 171.711.724,25 − 30.047.852,90 − 16.000.000 = **125.663.871,35**. OCI -20.000.000; laba komprehensif 105.663.871,35.

### 5.10 PPN, PPh, modal kerja (K-80..K-96)
- PPN keluaran = (913.750.000,00 × 100% + 2.070.000.000,00 × 100% + 2.267.227.543,71 × 100% + 1.379.096.585,37 × 95%) × 11% = 721.723.122,98.
- Pembelian engine = material diterima 3.389.441.828,58 + subkon dan sewa alat 616.116.000,00 = 4.005.557.828,58. Overhead tunai engine (pool 4–10 + bertarif) = 375.600.663,57. Dasar non-bahan = 87.036.047,16 + 375.600.663,57 + 0 + 15.180.705,90 + 4.000.000 + 75.550.000,00 = 557.367.416,63.
- PPN masukan = (4.005.557.828,58 + 557.367.416,63 + capex 0) × 11% × 90% = 451.729.599,28. Setoran = 235.319.814,63. **Saldo PPN** = 235.319.814,63 + 721.723.122,98 − 451.729.599,28 − 235.319.814,63 = **269.993.523,70**.
- **Utang PPh** = -20.000.000,00 + 30.047.852,90 − 40.000.000 − 30.000.000 = **-59.952.147,10** (**lebih bayar**, tetap di liabilitas modal kerja sebagai angka negatif, K-84, K-96).
- Piutang = dasar piutang × (1 + porsi kena PPN × PPN) × hari ÷ hari kalender: pemilik swasta 860.000.000,00 × 1,11 × 30 ÷ 31 = 923.806.451,61; pemilik pemerintah 3.691.500.000,00 × 1,11 × 60 ÷ 31 = 7.930.770.967,74; pengembang properti 2.153.866.166,52 × 1,11 × 45 ÷ 31 = 3.470.503.710,25; kontraktor utama pemberi subkon 1.292.903.048,78 × 1,1045 × 30 ÷ 31 = 1.381.946.532,95; cadangan 92.467.604,05.
- Utang usaha = 4.005.557.828,58 × 1,099 × 30 ÷ 31 = 4.260.104.568,01. Utang lain = 557.367.416,63 × 1,099 × 20 ÷ 31 = 395.191.477,99. Akrual = (87.036.047,16 + 375.600.663,57) × 6 ÷ 31 = 89.542.589,17. Imbalan kerja = 590.000.000 + 15.000.000 − 0 + 20.000.000 = 625.000.000. Provisi umum = 35.000.000 + 0 − 3.000.000 = 32.000.000.
- **Aset modal kerja** = piutang 13.707.027.662,55 − cadangan 92.467.604,05 + persediaan 1.555.656.419,15 + aset kontrak 6.321.067.083,97 + retensi 1.454.728.281,53 + uang muka pemasok 120.000.000 + dibayar di muka 27.000.000 = **23.093.011.843,14**.
- **Liabilitas modal kerja** = utang usaha 4.260.104.568,01 + utang lain 395.191.477,99 + akrual 89.542.589,17 + THR 0,00 + gaji 200.488.741,94 + BPJS 28.682.907,35 + bonus 46.428.000,00 + imbalan 625.000.000 + PPh -59.952.147,10 + PPN 269.993.523,70 + provisi 32.000.000 + liabilitas kontrak 193.588.164,41 + uang muka kontrak 5.824.658.000,00 + provisi pemeliharaan 749.303.486,99 + provisi kerugian 3.596.035,14 = **12.658.625.347,61**.

### 5.11 Arus kas dan rekening koran (K-103, K-71)
- **Operasi** = 125.663.871,35 + penyusutan 161.382.276,41 + pajak tangguhan 16.000.000 − laba pelepasan 15.000.000,00 − (aset MK 23.093.011.843,14 − 16.777.989.979,36) + (liabilitas MK 12.658.625.347,61 − 14.336.587.478,06) − pengukuran kembali 20.000.000 = **-7.724.937.846,48**.
- **Investasi** = hasil pelepasan 45.000.000 − capex 0 = **45.000.000**. **Pendanaan sebelum rekening koran** = 0 − 150.000.000 − pokok sewa 23.863.253,66 − dividen 500.000.000 = **-673.863.253,66**.
- Kas sebelum rekening koran = 5.863.249.200,42 + -7.724.937.846,48 + 45.000.000 + -673.863.253,66 = -2.490.551.899,73; di bawah kas minimum 2.000.000.000: ditarik min(4.490.551.899,73; sisa plafon 5.000.000.000,00) = 4.490.551.899,73. **Pendanaan** = 3.816.688.646,07; arus kas bersih -3.863.249.200,42; **kas akhir 2.000.000.000,00**. Uji kas metode langsung: kas akhir 2.000.000.000,00 (selisih 0,00).

### 5.12 Neraca (K-102)
- **Jumlah aset** = kas 2.000.000.000,00 + aset MK 23.093.011.843,14 + aset tetap (13.176.000.000 − 5.603.625.000,00) + AdP 0 + hak guna 590.035.081,08 + pajak tangguhan -4.000.000 = **33.251.421.924,22**.
- **Jumlah liabilitas** = liabilitas MK 12.658.625.347,61 + kredit investasi 6.550.000.000 + rekening koran 4.490.551.899,73 + liabilitas sewa 589.811.380,25 = **24.288.988.627,58**.
- **Ekuitas** = modal 6.000.000.000 + saldo laba (3.356.769.425,30 + 125.663.871,35 − 500.000.000 = 2.982.433.296,64) + OCI -20.000.000 = **8.962.433.296,64**. Aset − liabilitas − ekuitas = 0,00.

## 6. Ringkasan pos laporan (sama dengan `kunci.csv`, dibulatkan)

| Pos | Label | Januari | Februari | Maret |
|---|---|---|---|---|
| L1.13.PPH_YTD | PPh badan tahun berjalan | 0 | 0 | 30.047.853 |
| L1.13.PPH | Beban PPh badan bulan ini | 0 | 0 | 30.047.853 |
| L1.13.PAJAK_TANGGUHAN | Beban (manfaat) pajak tangguhan | 0 | 3.000.000 | 16.000.000 |
| L1.13.UTANG_PPH | Utang (lebih bayar) PPh badan | 20.000.000 | -20.000.000 | -59.952.147 |
| L1.13.PPH_FINAL | Beban PPh final | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | Utang (dibayar di muka) PPh final | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | PPN keluaran | 738.102.899 | 758.595.663 | 721.723.123 |
| L1.13.DASAR_BELI_LAIN | Pembelian non-bahan kena PPN | 549.674.536 | 539.657.315 | 557.367.417 |
| L1.13.PPN_MASUKAN | PPN masukan | 473.944.737 | 523.275.848 | 451.729.599 |
| L1.13.SETOR_PPN | Setoran PPN | 150.000.000 | 264.158.163 | 235.319.815 |
| L1.13.SALDO_PPN | Saldo PPN kurang (lebih) bayar | 264.158.163 | 235.319.815 | 269.993.524 |
| L1.13.OCI_UKUR_ULANG | OCI pengukuran kembali imbalan kerja | 0 | 0 | -20.000.000 |
| L1.13.OCI_LINDUNG | OCI lindung nilai arus kas | 0 | 0 | 0 |
| L1.13.OCI | Penghasilan komprehensif lain | 0 | 0 | -20.000.000 |
| L1.13.AKUM_OCI | Akumulasi penghasilan komprehensif lain | 0 | 0 | -20.000.000 |
| L1.13.MODAL | Modal disetor | 6.000.000.000 | 6.000.000.000 | 6.000.000.000 |
| L1.13.SALDO_LABA | Saldo laba | 3.149.992.862 | 3.356.769.425 | 2.982.433.297 |
| L1.15.PENDAPATAN | Pendapatan bersih | 4.846.989.964 | 6.695.392.886 | 6.727.661.700 |
| L1.15.HPP | Beban pokok penjualan | 4.553.402.715 | 5.960.979.689 | 6.049.945.592 |
| L1.15.LABA_KOTOR | Laba kotor | 293.587.249 | 734.413.197 | 677.716.108 |
| L1.15.BEBAN_JUAL | Beban penjualan | 224.649.107 | 191.448.989 | 179.496.977 |
| L1.15.BEBAN_UMUM | Beban umum dan administrasi | 280.845.280 | 281.104.312 | 281.537.327 |
| L1.15.LAIN | Pendapatan (beban) lain-lain | -5.000.000 | 3.000.000 | 15.000.000 |
| L1.15.EBIT | Laba usaha | -216.907.138 | 264.859.896 | 231.681.804 |
| L1.15.PENY_TOTAL | Penyusutan | 120.500.000 | 161.382.276 | 161.382.276 |
| L1.15.EBITDA | Laba usaha sebelum penyusutan (EBITDA) | -96.407.138 | 426.242.173 | 393.064.080 |
| L1.15.KEUANGAN | Beban keuangan bersih | 58.000.000 | 55.083.333 | 59.970.080 |
| L1.15.LSP | Laba sebelum pajak | -274.907.138 | 209.776.563 | 171.711.724 |
| L1.15.LABA_BERSIH | Laba bersih | -274.907.138 | 206.776.563 | 125.663.871 |
| L1.15.LABA_KOMPREHENSIF | Laba komprehensif | -274.907.138 | 206.776.563 | 105.663.871 |
| L1.15.KAS | Kas dan setara kas | 5.252.664.785 | 5.863.249.200 | 2.000.000.000 |
| L1.15.MK_ASET | Aset modal kerja | 14.093.574.977 | 16.777.989.979 | 23.093.011.843 |
| L1.15.MK_LIAB | Liabilitas modal kerja | 10.632.746.900 | 14.336.587.478 | 12.658.625.348 |
| L1.15.TOTAL_ASET | Jumlah aset | 26.632.739.762 | 31.007.031.537 | 33.251.421.924 |
| L1.15.TOTAL_LIAB | Jumlah liabilitas | 17.482.746.900 | 21.650.262.112 | 24.288.988.628 |
| L1.15.EKUITAS | Ekuitas | 9.149.992.862 | 9.356.769.425 | 8.962.433.297 |
| L1.15.AK_OPERASI | Arus kas operasi | 2.302.664.785 | 1.390.584.415 | -7.724.937.846 |
| L1.15.AK_INVESTASI | Arus kas investasi | -900.000.000 | -600.000.000 | 45.000.000 |
| L1.15.AK_PENDANAAN_DASAR | Arus kas pendanaan sebelum rekening koran | 850.000.000 | -180.000.000 | -673.863.254 |
| L1.15.AK_PENDANAAN | Arus kas pendanaan | -150.000.000 | -180.000.000 | 3.816.688.646 |
| L1.15.ARUS_KAS_BERSIH | Arus kas bersih | 1.252.664.785 | 610.584.415 | -3.863.249.200 |

Baris `AKUN:` di `kunci.csv`: akun neraca = saldo akhir, akun laba rugi = kumulatif sejak Januari; debit positif, kredit negatif. Jumlah semua baris `AKUN:` (tanpa `IDLE`, yang merupakan reklasifikasi) − saldo laba pembuka + dividen kumulatif = 0 tiap bulan (diuji).

## 7. Pemeriksaan identitas (semua harus nol)

| Identitas | Januari | Februari | Maret |
|---|---|---|---|
| aset - liabilitas - ekuitas | 0 | 0 | 0 |
| kas tidak langsung - kas langsung | 0 | 0 | 0 |
| kas awal + arus kas bersih - kas akhir | 0 | 0 | 0 |
| mutasi biaya kontrak kumulatif gedung dan perumahan | 0 | 0 | 0 |
| mutasi pendapatan kumulatif gedung dan perumahan | 0 | 0 | 0 |
| mutasi uang muka kontrak gedung dan perumahan | 0 | 0 | 0 |
| mutasi piutang retensi gedung dan perumahan | 0 | 0 | 0 |
| posisi neto = aset - liabilitas kontrak gedung dan perumahan | 0 | 0 | 0 |
| mutasi posisi neto gedung dan perumahan | 0 | 0 | 0 |
| mutasi provisi pemeliharaan gedung dan perumahan | 0 | 0 | 0 |
| mutasi provisi kerugian gedung dan perumahan | 0 | 0 | 0 |
| mutasi nilai terpasang kumulatif gedung dan perumahan | 0 | 0 | 0 |
| mutasi VO sah kumulatif gedung dan perumahan | 0 | 0 | 0 |
| EAC = biaya kum + sisa BL + sisa overhead gedung dan perumahan | 0 | 0 | 0 |
| mutasi biaya kontrak kumulatif sipil jalan dan jembatan | 0 | 0 | 0 |
| mutasi pendapatan kumulatif sipil jalan dan jembatan | 0 | 0 | 0 |
| mutasi uang muka kontrak sipil jalan dan jembatan | 0 | 0 | 0 |
| mutasi piutang retensi sipil jalan dan jembatan | 0 | 0 | 0 |
| posisi neto = aset - liabilitas kontrak sipil jalan dan jembatan | 0 | 0 | 0 |
| mutasi posisi neto sipil jalan dan jembatan | 0 | 0 | 0 |
| mutasi provisi pemeliharaan sipil jalan dan jembatan | 0 | 0 | 0 |
| mutasi provisi kerugian sipil jalan dan jembatan | 0 | 0 | 0 |
| mutasi nilai terpasang kumulatif sipil jalan dan jembatan | 0 | 0 | 0 |
| mutasi VO sah kumulatif sipil jalan dan jembatan | 0 | 0 | 0 |
| EAC = biaya kum + sisa BL + sisa overhead sipil jalan dan jembatan | 0 | 0 | 0 |
| mutasi biaya kontrak kumulatif MEP dan interior | 0 | 0 | 0 |
| mutasi pendapatan kumulatif MEP dan interior | 0 | 0 | 0 |
| mutasi uang muka kontrak MEP dan interior | 0 | 0 | 0 |
| mutasi piutang retensi MEP dan interior | 0 | 0 | 0 |
| posisi neto = aset - liabilitas kontrak MEP dan interior | 0 | 0 | 0 |
| mutasi posisi neto MEP dan interior | 0 | 0 | 0 |
| mutasi provisi pemeliharaan MEP dan interior | 0 | 0 | 0 |
| mutasi provisi kerugian MEP dan interior | 0 | 0 | 0 |
| mutasi nilai terpasang kumulatif MEP dan interior | 0 | 0 | 0 |
| mutasi VO sah kumulatif MEP dan interior | 0 | 0 | 0 |
| EAC = biaya kum + sisa BL + sisa overhead MEP dan interior | 0 | 0 | 0 |
| mutasi biaya kontrak kumulatif design and build | 0 | 0 | 0 |
| mutasi pendapatan kumulatif design and build | 0 | 0 | 0 |
| mutasi uang muka kontrak design and build | 0 | 0 | 0 |
| mutasi piutang retensi design and build | 0 | 0 | 0 |
| posisi neto = aset - liabilitas kontrak design and build | 0 | 0 | 0 |
| mutasi posisi neto design and build | 0 | 0 | 0 |
| mutasi provisi pemeliharaan design and build | 0 | 0 | 0 |
| mutasi provisi kerugian design and build | 0 | 0 | 0 |
| mutasi nilai terpasang kumulatif design and build | 0 | 0 | 0 |
| mutasi VO sah kumulatif design and build | 0 | 0 | 0 |
| EAC = biaya kum + sisa BL + sisa overhead design and build | 0 | 0 | 0 |
| mutasi stok semen dan beton siap pakai | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata semen dan beton siap pakai | 0 | 0 | 0 |
| nilai terpasang = biaya bahan per proyek semen dan beton siap pakai | 0 | 0 | 0 |
| mutasi cadangan usang semen dan beton siap pakai | 0 | 0 | 0 |
| mutasi stok baja tulangan | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata baja tulangan | 0 | 0 | 0 |
| nilai terpasang = biaya bahan per proyek baja tulangan | 0 | 0 | 0 |
| mutasi cadangan usang baja tulangan | 0 | 0 | 0 |
| mutasi stok kayu dan bekisting | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata kayu dan bekisting | 0 | 0 | 0 |
| nilai terpasang = biaya bahan per proyek kayu dan bekisting | 0 | 0 | 0 |
| mutasi cadangan usang kayu dan bekisting | 0 | 0 | 0 |
| mutasi stok bata dan blok | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata bata dan blok | 0 | 0 | 0 |
| nilai terpasang = biaya bahan per proyek bata dan blok | 0 | 0 | 0 |
| mutasi cadangan usang bata dan blok | 0 | 0 | 0 |
| mutasi stok keramik dan lapisan akhir | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata keramik dan lapisan akhir | 0 | 0 | 0 |
| nilai terpasang = biaya bahan per proyek keramik dan lapisan akhir | 0 | 0 | 0 |
| mutasi cadangan usang keramik dan lapisan akhir | 0 | 0 | 0 |
| mutasi stok kabel dan pipa | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata kabel dan pipa | 0 | 0 | 0 |
| nilai terpasang = biaya bahan per proyek kabel dan pipa | 0 | 0 | 0 |
| mutasi cadangan usang kabel dan pipa | 0 | 0 | 0 |
| mutasi stok aspal dan agregat | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata aspal dan agregat | 0 | 0 | 0 |
| nilai terpasang = biaya bahan per proyek aspal dan agregat | 0 | 0 | 0 |
| mutasi cadangan usang aspal dan agregat | 0 | 0 | 0 |
| mutasi stok cat dan pelapis | 0 | 0 | 0 |
| saldo Rp = stok akhir x harga rata-rata cat dan pelapis | 0 | 0 | 0 |
| nilai terpasang = biaya bahan per proyek cat dan pelapis | 0 | 0 | 0 |
| mutasi cadangan usang cat dan pelapis | 0 | 0 | 0 |
| pool dasar - (alokasi + menganggur) | 0 | 0 | 0 |
| bagian bertarif - overhead mengikuti kegiatan | 0 | 0 | 0 |
| kontrol K-37: overhead proyek + menganggur - (pool + bertarif) | 0 | 0 | 0 |
| SDM langsung - upah langsung proyek | 0 | 0 | 0 |
| pendapatan per kelas = pendapatan per proyek | 0 | 0 | 0 |

## 8. Bukti syarat skenario bagian P

| Syarat | Bukti |
|---|---|
| 1 | 3 bulan BP; 4 proyek, 5 item, 4 kelas, 8 material, 4 sumber daya, 10 pool; libur 6 / 5 / 6; hari piutang pemilik swasta 30, pemilik pemerintah 60, pengembang properti 45, kontraktor utama pemberi subkon 30. |
| 2a | Gedung dan sipil jalan berjalan dengan saldo awal kumulatif tidak nol (tabel saldo pembuka engine). |
| 2b | MEP ditandatangani 2027-01 (uang muka 20%), design and build 2027-02 (uang muka 15%); saldo awal keduanya nol. |
| 2c | Nilai kontrak langsung: sipil jalan, design and build. RAB dengan markup dan potongan: gedung (12%, 3%), MEP (18%, 2%). |
| 2d | Sipil jalan: serah terima akhir 2027-03, retensi awal 1.552.500.000, termin Maret 6%; retensi ditagih Maret 1.725.000.000,00. |
| 3 | Anggaran overhead tidak nol di semua proyek; harga upah/alat berbeda (sipil jalan: persiapan alat 70.000, pekerjaan luar upah 28.000 alat 70.000; MEP: pondasi upah 700.000, mekanikal upah 45.000 alat 12.000). Semua isian K-10/K-11 periode `*`. |
| 4 | VO gedung Januari dan Februari; harga VO kosong di gedung (memakai harga kontrak); MEP × mekanikal 150.000 lawan harga kontrak 141.763,77; porsi sah 50% (gedung Januari) dan 80% (MEP Maret); saldo awal VO sah 300.000.000 dan volume VO kumulatif 60. |
| 5 | Kurva S berbeda antarbulan dan antaritem; sipil jalan Maret tanpa volume, luas 3.000; kenaikan biaya sisa gedung 25%. |
| 6 | Gedung: EAC − efektif = 743.027.578,16 / 381.111.966,57 / 13.402.145,49 dengan POC < 1; beban kerugian -170.182.560,97 / -188.725.602,29 / -125.495.801,59; saldo awal provisi 488.000.000. Proyek lain EAC di bawah efektif. |
| 7 | Termin tidak nol di 4 proyek; nol di sipil jalan Februari, MEP Januari, design and build Januari–Februari. Akhir Maret aset kontrak: gedung 2.702.766.301,58, MEP 2.661.399.013,54, design and build 956.901.768,85; liabilitas kontrak sipil jalan 193.588.164,41 (berpindah tanda dari aset di Februari). |
| 8 | Gedung Januari: saldo + diterima 150.000.000 < bruto × porsi 227.307.196,88 (mengikat); MEP Februari tidak mengikat (3.375.741.463,41 > 270.059.317,07). |
| 9 | Retensi 5% di semua proyek. |
| 10 | Porsi pemeliharaan tidak nol di gedung, sipil jalan, MEP; cacat sipil jalan Februari dan Maret; provisi awal sipil jalan 450.000.000. |
| 11 | Semua material berkoefisien; pemakaian berbeda antarbulan; waste nol di kayu dan cat; aspal diterima nol di Januari dan Februari (stok awal 400 > pemakaian + target). |
| 12 | Kayu dan bekisting: porsi usang 5%, cadangan awal 4.000.000 ≠ 136.000.000 × 5%; cat: 2%, cadangan awal 300.000. |
| 13 | Subkon gedung × arsitektur (BORONG) 40%, MEP × arsitektur (BORONG) 30%, sipil jalan × pondasi (JAM) 25%, dengan harga opname. |
| 14 | Setiap sumber daya punya jam per satuan pada item bervolume; waktu henti alat gali 10%, alat angkat 5%; sewa di alat gali, alat angkat, perancah; sumber daya penentu Januari dan Februari = perancah (disewa 20%); shift 2 di alat gali. |
| 15 | Faktor serap 0,904538 / 1 / 1; beban menganggur 64.287.632,92 / 0,00 / 0,00. |
| 16 | JAM: pondasi, pekerjaan luar; BORONG: persiapan, arsitektur; BULANAN: mekanikal — semua dengan jam orang tidak nol; tarif jam dan borongan tidak nol; orang LANGSUNG/TIDAK_LANGSUNG/STAF_PABRIK 60/24/18. |
| 17 | Tarif utilitas lapangan di tiga bulan; pemeliharaan alat Januari–Februari, kosong Maret; uji mutu Februari–Maret. Dasar tujuh pool tunai tidak nol; porsi variabel hanya pool 1, 5, 6, 10. |
| 18 | Luas tidak nol di 4 proyek (design and build mulai Februari); porsi basis berbeda (lihat baris basis per bulan). |
| 19 | Keterlambatan gedung Februari–Maret; mobilisasi design and build Februari, demobilisasi sipil jalan Maret. |
| 20 | Tender pemilik swasta dan pemerintah: semua isian tidak nol (pemerintah Februari penawaran 0, Maret dilewati 0). |
| 21 | Inflasi tiap bulan; kenaikan upah 6% Januari. |
| 22 | Porsi bersama 1; K-17 kosong; ongkos kirim dan uang muka pelanggan kosong; komisi pengembang properti 1%. |
| 23 | L1.17 kosong; neraca pembuka seimbang (§2); aset/liabilitas kontrak pembuka selaras; alat milik sendiri di register bertujuan PABRIK. |
| 24 | Utang PPh lebih bayar Februari -20.000.000,00 dan Maret -59.952.147,10, tetap di liabilitas modal kerja. Saldo PPN selalu kurang bayar. Pajak tangguhan Maret −4.000.000 mengurangi jumlah aset. |

