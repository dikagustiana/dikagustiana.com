# KUNCI PRD-60: dirgantara dan pertahanan, kontrak produksi serial, sistem pertahanan, purna jual (REKAAN)

Semua angka REKAAN. Dihitung tangan (skrip aritmetika penyusun kunci, pecahan penuh) dari `KEBIJAKAN.md` PRD-60 dan `masukan/` apa adanya, tanpa melihat rumus registry, paket, atau hasil mesin. Pembulatan hanya pada angka yang ditulis; `kunci.csv` dibulatkan ke rupiah, `kunci_rinci.csv` enam desimal. Koma = desimal, titik = pemisah ribuan. Singkatan kontrak: SER = kontrak produksi serial, HAN = kontrak sistem pertahanan, PJ = kontrak purna jual dan perawatan. Skrip: `/home/claude/skenario_prd60/kunci/hitung.py`, `tulis.py`, `kunci_md.py`.

## 1. Cerita bisnis

Sebuah produsen dirgantara dan pertahanan rekaan menjalankan tiga kontrak. **Produksi serial** (pelanggan komersial dan ekspor, ditandatangani Oktober 2025, harga Rp 52 miliar) sudah sekitar 43% selesai; sebagian produksi dan integrasi disubkontrakkan. **Sistem pertahanan** (pelanggan pemerintah, April 2025, harga nominal Rp 30 miliar) terlambat: perkiraan keterlambatan 30 hari di Januari dan 40 hari mulai Februari, sehingga denda (0,1% per hari, batas 5%) mengurangi harga kontrak menjadi Rp 29,1 miliar lalu Rp 28,8 miliar; penurunan harga atas pekerjaan masa lalu diakui sekaligus di bulan perubahan; ada overhead keterlambatan Februari dan Maret. **Purna jual dan perawatan** (pelanggan pemerintah, Rp 11 miliar) ditandatangani Januari 2027 dengan uang muka 20%, dimobilisasi Januari, dan diserahterimakan akhir Maret 2027 sehingga retensinya ditagih Maret.

Bahan elektronik dan avionik dibeli dalam dolar dengan kurs bulan itu; suku cadang punya cadangan usang 3%. Sebagian biaya SDM tidak langsung dan staf program (15%) dikapitalisasi sebagai aset pengembangan dan diamortisasi 60 bulan mulai bulan kapitalisasi. Januari utilisasi mesin di bawah kapasitas normal sehingga ada beban kapasitas menganggur; Februari dan Maret faktor serap 1. Bonus dibayar Februari, THR Maret; sel uji getaran baru siap pakai Februari, sewa hanggar dimulai Februari, kendaraan operasional pabrik dijual Maret; dividen Maret membuat kas turun ke kas minimum dan rekening koran ditarik.

## 2. Angka masukan dalam bahasa biasa

| Bulan | Hari kalender | Hari kerja | Indeks inflasi | Indeks upah | Kurs |
|---|---|---|---|---|---|
| Januari | 31 | 25 | 1,004 | 1,06 | 16.200 |
| Februari | 28 | 23 | 1,007012 | 1,06 | 16.350 |
| Maret | 31 | 25 | 1,01204706 | 1,06 | 16.300 |

| Kontrak | Kelompok | TTD | Serah akhir | Harga nominal | Hari terlambat J/F/M | Denda per hari | Batas | Uang muka | Retensi | Garansi | Kelebihan biaya sisa | Termin J/F/M | Overhead anggaran | Luas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SER | pelanggan komersial dan ekspor | 2025-10 | 2027-12 | 52.000.000.000 | 0 / 0 / 0 | 0,05% | 5% | 10% | 0% | 1,5% | 2% | 7% / 7% / 8% | 6.000.000.000 | 3.000 |
| HAN | pelanggan pemerintah | 2025-04 | 2028-06 | 30.000.000.000 | 30 / 40 / 40 | 0,1% | 5% | 15% | 5% | 2% | 6% | 4% / 5% / 5% | 4.000.000.000 | 2.500 |
| PJ | pelanggan pemerintah | 2027-01 | 2027-03 | 11.000.000.000 | 0 / 0 / 0 | 0,1% | 5% | 20% | 5% | 1% | 0% | 15% / 35% / 50% | 600.000.000 | 800 |

| Kontrak | Item | Volume | Bahan anggaran/sat | Jam orang anggaran/sat | Alat anggaran/sat | Biaya langsung anggaran/sat | Anggaran BL | Kurva J/F/M | Subkon | Harga subkon |
|---|---|---|---|---|---|---|---|---|---|---|
| SER | rekayasa kontrak | 150 | 0 | 9.000.000 | 500.000 | 9.500.000 | 1.425.000.000 | 3% / 3% / 2% | 0% | 0 |
| SER | produksi dan integrasi | 48 | 546.000.000 | 30.000.000 | 30.000.000 | 606.000.000 | 29.088.000.000 | 6% / 8% / 8% | 10% | 62.000.000 |
| SER | uji penerimaan | 48 | 0 | 3.000.000 | 9.000.000 | 12.000.000 | 576.000.000 | 4% / 7% / 8% | 0% | 0 |
| HAN | rekayasa kontrak | 400 | 0 | 9.500.000 | 500.000 | 10.000.000 | 4.000.000.000 | 5% / 5% / 4% | 0% | 0 |
| HAN | produksi dan integrasi | 20 | 546.000.000 | 32.000.000 | 32.000.000 | 610.000.000 | 12.200.000.000 | 5% / 7% / 7% | 0% | 0 |
| HAN | uji penerimaan | 40 | 0 | 3.200.000 | 10.000.000 | 13.200.000 | 528.000.000 | 3% / 6% / 6% | 25% | 14.000.000 |
| PJ | rekayasa kontrak | 10 | 0 | 9.000.000 | 500.000 | 9.500.000 | 95.000.000 | 50% / 50% / 0% | 0% | 0 |
| PJ | produksi dan integrasi | 12 | 546.000.000 | 28.000.000 | 25.000.000 | 599.000.000 | 7.188.000.000 | 20% / 45% / 35% | 0% | 0 |
| PJ | uji penerimaan | 12 | 0 | 3.000.000 | 9.000.000 | 12.000.000 | 144.000.000 | 0% / 40% / 60% | 0% | 0 |

Biaya bahan anggaran per satuan produksi dan integrasi = 1 × 320.000.000 + 1 × 190.000.000 + 4 × 9.000.000 = 546.000.000. Item lain tanpa bahan. Basis upah: rekayasa kontrak BULANAN; produksi dan integrasi JAM; uji penerimaan BULANAN. Jam orang per satuan (jam): rekayasa kontrak 120; produksi dan integrasi 400; uji penerimaan 40. Tarif jam harian Rp 45.000.

| Bahan | Harga lokal J/F/M | Harga USD J/F/M | Selisih pakai | Hari persediaan | Stok awal | Saldo awal Rp | Porsi usang | Cadangan awal |
|---|---|---|---|---|---|---|---|---|
| bahan baku dan komponen long-lead | 325.000.000 / 328.000.000 / 328.000.000 | 0 / 0 / 0 | 3% | 30 | 8 | 2.544.000.000 | 0% | 0 |
| elektronik dan avionik | 0 / 0 / 0 | 12.000 / 12.000 / 12.200 | 1% | 45 | 12 | 2.256.000.000 | 0% | 0 |
| suku cadang dan komponen purna jual | 9.200.000 / 9.200.000 / 9.300.000 | 0 / 0 / 0 | 5% | 60 | 100 | 900.000.000 | 3% | 27.000.000 |

Kurs pencatatan (memo) 16.000.

| Sumber daya | Unit | Shift | Jam/shift | Henti | Porsi sewa | Tarif sewa/jam | Jam per satuan item |
|---|---|---|---|---|---|---|---|
| mesin perkakas dan oven komposit | 4 | 2 | 7 | 10% | 20% | 350.000 | rekayasa kontrak 1; produksi dan integrasi 120 |
| fasilitas uji | 2 | 2 | 6,5 | 15% | 0% | 0 | produksi dan integrasi 10; uji penerimaan 30 |

| No | Pool | Dasar (Des 2026) | Tarif J/F/M | Porsi variabel | Basis |
|---|---|---|---|---|---|
| 1 | sdm tidak langsung | dihitung | - | 30% | jam orang |
| 2 | staf program | dihitung | - | 0% | jam orang |
| 3 | penyusutan fasilitas | dihitung | - | 0% | jam sumber daya |
| 4 | kantor program | 60.000.000 | - | 0% | luas |
| 5 | utilitas lini rakit | 50.000.000 | 60.000 / 60.000 / 62.000 | 50% | jam sumber daya |
| 6 | pemeliharaan mesin | 30.000.000 | 25.000 / 25.000 / 25.000 | 40% | jam sumber daya |
| 7 | keselamatan kerja | 20.000.000 | - | 0% | jam orang |
| 8 | asuransi program | 40.000.000 | - | 0% | nilai terpasang |
| 9 | pengamanan fasilitas | 35.000.000 | - | 0% | luas |
| 10 | inspeksi mutu | 20.000.000 | 0,002 / 0,002 / 0,0025 | 50% | nilai terpasang |

Utilisasi normal 85%; porsi biaya bersama 1; porsi kapitalisasi pengembangan 15%; masa amortisasi 60 bulan.

| Kelompok | Orang | Gaji pokok + tunjangan | Lembur | Faktor THR | Faktor bonus | Utang THR awal | Utang bonus awal | Utang gaji awal | Utang BPJS awal |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 45 | 8.500.000 | 15% | 1 | 0,5 | 286.900.000 | 159.400.000 | 61.700.000 | 38.200.000 |
| TIDAK_LANGSUNG | 24 | 9.200.000 | 10% | 1 | 0,5 | 165.600.000 | 92.000.000 | 35.600.000 | 22.100.000 |
| STAF_PABRIK | 14 | 16.000.000 | 0% | 1 | 1 | 168.000.000 | 93.300.000 | 36.100.000 | 22.400.000 |
| JUAL | 6 | 14.000.000 | 0% | 1 | 1 | 63.000.000 | 35.000.000 | 13.500.000 | 8.400.000 |
| UMUM | 12 | 16.500.000 | 0% | 1 | 1 | 148.500.000 | 82.500.000 | 31.900.000 | 19.800.000 |

Lapis umum lain (aset tetap, sewa, biaya dibayar di muka, pinjaman, pajak, modal kerja) persis seperti `masukan/isian.csv` dan `saldo_awal.csv`; nilainya muncul di langkah hitung di bawah.

## 3. Langkah hitung per bulan

### Januari 2027-01

**Denda dan nilai kontrak (K-11).** SER: min(5%; 0 × 0,05%) = 0% × 52.000.000.000 = denda 0; nilai kontrak 52.000.000.000; HAN: min(5%; 30 × 0,1%) = 3% × 30.000.000.000 = denda 900.000.000; nilai kontrak 29.100.000.000; PJ: min(5%; 0 × 0,1%) = 0% × 11.000.000.000 = denda 0; nilai kontrak 11.000.000.000.

**Volume, progres (K-13).**
| Kontrak | Volume terpasang per item | Nilai terpasang | Kumulatif | Anggaran BL | Progres |
|---|---|---|---|---|---|
| SER | rekayasa kontrak 4,5; produksi dan integrasi 2,88; uji penerimaan 1,92 | 1.811.070.000 | 11.564.850.000 + 1.811.070.000 = 13.375.920.000 | 31.089.000.000 | 0,43024607 |
| HAN | rekayasa kontrak 20; produksi dan integrasi 1; uji penerimaan 1,2 | 825.840.000 | 8.422.000.000 + 825.840.000 = 9.247.840.000 | 16.728.000.000 | 0,55283596 |
| PJ | rekayasa kontrak 5; produksi dan integrasi 2,4; uji penerimaan 0 | 1.485.100.000 | 0 + 1.485.100.000 = 1.485.100.000 | 7.427.000.000 | 0,19995961 |

**Bahan (K-20..K-23).**
| Bahan | Pemakaian rencana | Target stok | Diterima | Harga beli | Harga rata-rata | Saldo Rp | Cadangan | Efek kurs memo |
|---|---|---|---|---|---|---|---|---|
| bahan baku dan komponen long-lead | 6,4684 | 10,9592 × 30 ÷ 31 = 10,605677 | max(0; 6,4684 + 10,605677 − 8) = 9,074077 | 325.000.000 + 0 × 16.200 = 325.000.000 | (2.544.000.000 + 2.949.075.161) ÷ (8 + 9,074077) = 321.720.174,18 | 3.412.060.387 | 0 | 0 |
| elektronik dan avionik | 6,3428 | 10,7464 × 45 ÷ 31 = 15,599613 | max(0; 6,3428 + 15,599613 − 12) = 9,942413 | 0 + 12.000 × 16.200 = 194.400.000 | (2.256.000.000 + 1.932.805.068) ÷ (12 + 9,942413) = 190.899.929,14 | 2.977.964.998 | 0 | 23.861.791 |
| suku cadang dan komponen purna jual | 26,376 | 44,688 × 60 ÷ 31 = 86,492903 | max(0; 26,376 + 86,492903 − 100) = 12,868903 | 9.200.000 + 0 × 16.200 = 9.200.000 | (900.000.000 + 118.393.910) ÷ (100 + 12,868903) = 9.022.803,28 | 780.408.450 | 23.412.254 | 0 |

**Sumber daya (K-25).** mesin perkakas dan oven komposit: tersedia 1.260 jam, dibutuhkan 783,1, milik sendiri 626,48, utilisasi 0,49720635; fasilitas uji: tersedia 552,5 jam, dibutuhkan 156,4, milik sendiri 156,4, utilisasi 0,28307692. Faktor serap = min(1; 0,49720635 ÷ 0,85) = 0,58494865.

**SDM (K-51..K-58).**
| Kelompok | Dasar upah | Gaji | Upah harian | THR | Bonus | BPJS | Jumlah |
|---|---|---|---|---|---|---|---|
| LANGSUNG | 9.010.000 | 466.267.500 | 114.327.360 | 33.787.500 | 16.893.750 | 44.153.505 | 675.429.615 |
| TIDAK_LANGSUNG | 9.752.000 | 257.452.800 | 0 | 19.504.000 | 9.752.000 | 25.487.827 | 312.196.627 |
| STAF_PABRIK | 16.960.000 | 237.440.000 | 0 | 19.786.667 | 19.786.667 | 21.130.816 | 298.144.149 |
| JUAL | 14.840.000 | 89.040.000 | 0 | 7.420.000 | 7.420.000 | 8.434.056 | 112.314.056 |
| UMUM | 17.490.000 | 209.880.000 | 0 | 17.490.000 | 17.490.000 | 18.423.132 | 263.283.132 |

Upah harian = jam orang item JAM 2.396,8 × 45.000 × 1,06 = 114.327.360. Kapitalisasi pengembangan (K-29b) = tenaga tidak langsung 312.196.627 × 15% = 46.829.494 + staf 298.144.149 × 15% = 44.721.622, jumlah 91.551.116; amortisasi = kapitalisasi s.d. bulan ini ÷ 60 = 1.525.852; saldo 0 + 91.551.116 − 1.525.852 = 90.025.265.

**Pool (K-29..K-32).**
| Pool | Nilai (dasar) | Bertarif | Variabel | Tetap | Tetap terserap | Basis total |
|---|---|---|---|---|---|---|
| sdm tidak langsung | 265.367.133 | 0 | 79.610.140 | 185.756.993 | 108.658.302 | 6.049,6 |
| staf program | 253.422.527 | 0 | 0 | 253.422.527 | 148.239.164 | 6.049,6 |
| penyusutan fasilitas | 170.000.000 | 0 | 0 | 170.000.000 | 99.441.270 | 939,5 |
| kantor program | 60.240.000 | 0 | 0 | 60.240.000 | 35.237.306 | 6.300 |
| utilitas lini rakit | 50.200.000 | 56.595.480 | 25.100.000 | 25.100.000 | 14.682.211 | 939,5 |
| pemeliharaan mesin | 30.120.000 | 23.581.450 | 12.048.000 | 18.072.000 | 10.571.192 | 939,5 |
| keselamatan kerja | 20.080.000 | 0 | 0 | 20.080.000 | 11.745.769 | 6.049,6 |
| asuransi program | 40.160.000 | 0 | 0 | 40.160.000 | 23.491.538 | 4.122.010.000 |
| pengamanan fasilitas | 35.140.000 | 0 | 0 | 35.140.000 | 20.555.095 | 6.300 |
| inspeksi mutu | 20.080.000 | 8.276.996 | 10.040.000 | 10.040.000 | 5.872.884 | 4.122.010.000 |

Beban kapasitas menganggur = 818.011.520 − 478.494.731 = 339.516.789.

**Biaya kontrak, EAC, pendapatan (K-14, K-15, K-34).**
| Kontrak | Bahan | Upah langsung | Subkon + sewa | Overhead kontrak | Tunda + mobilisasi | Biaya kontrak | Biaya kum | Sisa BL | Sisa overhead | EAC | POC | Pendapatan kum | Pendapatan bulan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SER | 1.618.780.267 | 184.622.192 | 42.363.000 | 255.153.550 | 0 | 2.100.919.008 | 16.129.016.215 | 18.067.341.600 | 3.418.523.594 | 37.614.881.409 | 0,42879349 | 52.000.000.000 × POC = 22.297.261.397 | 22.297.261.397 − 19.343.568.464 = 2.953.692.933 |
| HAN | 562.076.482 | 316.635.544 | 14.000.000 | 242.865.392 | 0 | 1.135.577.418 | 11.992.546.380 | 7.928.969.600 | 1.788.656.145 | 21.710.172.125 | 0,55239297 | 29.100.000.000 × POC = 16.074.635.320 | 16.074.635.320 − 14.594.682.092 = 1.479.953.228 |
| PJ | 1.348.983.556 | 174.171.879 | 20.510.000 | 195.727.855 | 80.000.000 | 1.819.393.290 | 1.819.393.290 | 5.941.900.000 | 480.024.236 | 8.241.317.526 | 0,22076486 | 11.000.000.000 × POC = 2.428.413.434 | 2.428.413.434 − 0 = 2.428.413.434 |

**Termin, uang muka, retensi, posisi kontrak (K-19, K-19a..c).**
| Kontrak | Termin bruto | UM diterima | Pelunasan UM | Saldo UM | Retensi ditahan | Retensi ditagih | Saldo retensi | Dasar piutang | Dasar PPN | Posisi neto | Beban garansi | Perbaikan | Provisi garansi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SER | 3.640.000.000 | 0 | min(3.328.000.000; 364.000.000) = 364.000.000 | 2.964.000.000 | 0 | 0 | 0 | 3.276.000.000 | 3.276.000.000 | 623.568.464 + 2.953.692.933 − 3.640.000.000 = -62.738.603 | 44.305.394 | 0 | 344.305.394 |
| HAN | 1.164.000.000 | 0 | min(2.182.500.000; 174.600.000) = 174.600.000 | 2.007.900.000 | 58.200.000 | 0 | 785.700.000 | 931.200.000 | 989.400.000 | 44.682.092 + 1.479.953.228 − 1.164.000.000 = 360.635.320 | 29.599.065 | 0 | 279.599.065 |
| PJ | 1.650.000.000 | 2.200.000.000 | min(2.200.000.000; 330.000.000) = 330.000.000 | 1.870.000.000 | 82.500.000 | 0 | 82.500.000 | 1.237.500.000 | 3.520.000.000 | 0 + 2.428.413.434 − 1.650.000.000 = 778.413.434 | 24.284.134 | 0 | 24.284.134 |

**Laba rugi (K-100).**
| Pos | Hitung | Nilai |
|---|---|---|
| Pendapatan bersih | 2.953.692.933 + 1.479.953.228 + 2.428.413.434 | 6.862.059.595 |
| Beban pokok | biaya kontrak 5.055.889.717 + garansi 98.188.593 + rugi kontrak 0 + menganggur 339.516.789 + usang -3.587.746 | 5.490.007.352 |
| Beban penjualan | komisi 29.536.929 + promosi 25.100.000 + listing 6.000.000 + SDM JUAL 112.314.056 + penyusutan JUAL 2.000.000 + kerugian piutang -12.897.083 + tender 0 | 162.053.902 |
| Beban umum | 14 pos 128.512.000 + SDM UMUM 263.283.132 + penyusutan UMUM 1.666.667 + imbalan 20.000.000 + amortisasi prepaid 10.000.000 + biaya bersama 15.000.000 | 438.461.799 |
| Lain-lain | laba pelepasan 0 + input 0 − provisi 8.000.000 − amortisasi pengembangan 1.525.852 | -9.525.852 |
| Laba usaha |  | 762.010.691 |
| Penyusutan total | register 173.666.667 + hak guna 0 + amortisasi pengembangan 1.525.852 | 175.192.519 |
| EBITDA |  | 937.203.209 |
| Beban keuangan | bunga KI 66.666.667 + rekening koran 0 + bunga sewa 0 − pendapatan bunga 3.000.000 | 63.666.667 |
| Laba sebelum pajak |  | 698.344.024 |
| PPh tahun berjalan | max(0; 698.344.024 + koreksi 12.000.000) × 22% | 156.275.685 |
| Beban pajak kini | 156.275.685 − 0 | 156.275.685 |
| Beban pajak tangguhan | 20.000.000 − 20.000.000 | 0 |
| Laba bersih |  | 542.068.339 |
| OCI | negatif pengukuran kembali | 0 |

**Pajak tidak langsung dan modal kerja (K-80..K-96).**
| Pos | Hitung | Nilai |
|---|---|---|
| PPN keluaran | 4.509.400.000 × 1 + 3.276.000.000 × 0,4 × 11% | 640.178.000 |
| Dasar non-bahan | 14 pos 128.512.000 + pool 4–10 344.473.926 + promosi 25.100.000 + listing 6.000.000 + tender 0 | 504.085.926 |
| PPN masukan | (bahan 5.000.274.139 + subkon/sewa 76.873.000 + non-bahan 504.085.926 + capex 1.200.000.000) × 11% × 85% | 634.045.292 |
| Saldo PPN | 250.000.000 + 640.178.000 − 634.045.292 − setoran 250.000.000 | 6.132.708 |
| Utang PPh | 80.000.000 + 156.275.685 − PPh 25 60.000.000 − PPh 29 0 | 176.275.685 |
| Piutang usaha | 2.168.700.000 × (1 + 1 × 11%) × 45 ÷ 31 + 3.276.000.000 × (1 + 0,4 × 11%) × 40 ÷ 31 | 7.907.494.355 |
| Cadangan piutang | 17.472.027 + 44.130.890 | 61.602.917 |
| Persediaan | 7.170.433.835 − cadangan 23.412.254 | 7.147.021.581 |
| Utang usaha | 5.077.147.139 × 1,0935 × 30 ÷ 31 | 5.372.768.126 |
| Utang lain-lain | 504.085.926 × 1,0935 × 25 ÷ 31 | 444.530.613 |
| Akrual | (128.512.000 + 344.473.926) × 6 ÷ 31 | 91.545.663 |
| Aset modal kerja | piutang 7.907.494.355 − cadangan 61.602.917 + persediaan 7.147.021.581 + aset kontrak 1.139.048.754 + retensi 868.200.000 + UM pemasok 150.000.000 + prepaid 65.000.000 | 17.215.161.773 |
| Liabilitas modal kerja | utang usaha 5.372.768.126 + lain 444.530.613 + akrual 91.545.663 + THR 929.988.167 + gaji 221.678.655 + BPJS 37.944.947 + bonus 533.542.417 + imbalan 720.000.000 + PPh 176.275.685 + PPN 6.132.708 + provisi 48.000.000 + liab kontrak 62.738.603 + UM kontrak 6.841.900.000 + provisi garansi 648.188.593 + provisi rugi 0 | 16.135.234.177 |

**Arus kas dan neraca (K-102, K-103).**
| Pos | Hitung | Nilai |
|---|---|---|
| Operasi | laba 542.068.339 + penyusutan 175.192.519 + pajak tangguhan 0 − laba pelepasan 0 − Δ aset MK (17.215.161.773 − 17.809.250.556) + Δ liab MK (16.135.234.177 − 13.814.400.000) − pengukuran kembali 0 | 3.632.183.817 |
| Investasi | hasil pelepasan 0 − capex 1.200.000.000 − kapitalisasi 91.551.116 | -1.291.551.116 |
| Pendanaan sebelum revolver | cair 1.000.000.000 − angsuran 200.000.000 − pokok sewa 0 + setoran modal 0 − dividen 0 | 800.000.000 |
| Revolver | kas sebelum revolver 10.140.632.700 lawan kas minimum 1.500.000.000, saldo lalu 0 | 0 |
| Kas akhir | 7.000.000.000 + 3.632.183.817 + -1.291.551.116 + 800.000.000 | 10.140.632.700 |
| Jumlah aset | kas 10.140.632.700 + MK 17.215.161.773 + aset tetap neto 9.390.333.333 + AdP 1.200.000.000 + hak guna 0 + pengembangan 90.025.265 + pajak tangguhan 20.000.000 | 38.056.153.071 |
| Jumlah liabilitas | MK 16.135.234.177 + KI 8.800.000.000 + rekening koran 0 + sewa 0 | 24.935.234.177 |
| Ekuitas | modal 6.000.000.000 + saldo laba (6.578.850.556 + 542.068.339 − 0) + OCI 0 | 13.120.918.895 |
| Cek | aset − liabilitas − ekuitas | 0 |


### Februari 2027-02

**Denda dan nilai kontrak (K-11).** SER: min(5%; 0 × 0,05%) = 0% × 52.000.000.000 = denda 0; nilai kontrak 52.000.000.000; HAN: min(5%; 40 × 0,1%) = 4% × 30.000.000.000 = denda 1.200.000.000; nilai kontrak 28.800.000.000; PJ: min(5%; 0 × 0,1%) = 0% × 11.000.000.000 = denda 0; nilai kontrak 11.000.000.000.

**Volume, progres (K-13).**
| Kontrak | Volume terpasang per item | Nilai terpasang | Kumulatif | Anggaran BL | Progres |
|---|---|---|---|---|---|
| SER | rekayasa kontrak 4,5; produksi dan integrasi 3,84; uji penerimaan 3,36 | 2.410.110.000 | 13.375.920.000 + 2.410.110.000 = 15.786.030.000 | 31.089.000.000 | 0,50776899 |
| HAN | rekayasa kontrak 20; produksi dan integrasi 1,4; uji penerimaan 2,4 | 1.085.680.000 | 9.247.840.000 + 1.085.680.000 = 10.333.520.000 | 16.728.000.000 | 0,61773792 |
| PJ | rekayasa kontrak 5; produksi dan integrasi 5,4; uji penerimaan 4,8 | 3.339.700.000 | 1.485.100.000 + 3.339.700.000 = 4.824.800.000 | 7.427.000.000 | 0,64962973 |

**Bahan (K-20..K-23).**
| Bahan | Pemakaian rencana | Target stok | Diterima | Harga beli | Harga rata-rata | Saldo Rp | Cadangan | Efek kurs memo |
|---|---|---|---|---|---|---|---|---|
| bahan baku dan komponen long-lead | 10,9592 | 9,7232 × 30 ÷ 28 = 10,417714 | max(0; 10,9592 + 10,417714 − 10,605677) = 10,771237 | 328.000.000 + 0 × 16.350 = 328.000.000 | (3.412.060.387 + 3.532.965.692) ÷ (10,605677 + 10,771237) = 324.884.405,02 | 3.384.552.907 | 0 | 0 |
| elektronik dan avionik | 10,7464 | 9,5344 × 45 ÷ 28 = 15,323143 | max(0; 10,7464 + 15,323143 − 15,599613) = 10,46993 | 0 + 12.000 × 16.350 = 196.200.000 | (2.977.964.998 + 2.054.200.257) ÷ (15,599613 + 10,46993) = 193.028.519,23 | 2.957.803.576 | 0 | 43.973.706 |
| suku cadang dan komponen purna jual | 44,688 | 39,648 × 60 ÷ 28 = 84,96 | max(0; 44,688 + 84,96 − 86,492903) = 43,155097 | 9.200.000 + 0 × 16.350 = 9.200.000 | (780.408.450 + 397.026.890) ÷ (86,492903 + 43,155097) = 9.081.785,61 | 771.588.505 | 23.147.655 | 0 |

**Sumber daya (K-25).** mesin perkakas dan oven komposit: tersedia 1.159,2 jam, dibutuhkan 1.306,3, milik sendiri 1.045,04, utilisasi 0,90151829; fasilitas uji: tersedia 508,3 jam, dibutuhkan 423,2, milik sendiri 423,2, utilisasi 0,83257919. Faktor serap = min(1; 0,90151829 ÷ 0,85) = 1.

**SDM (K-51..K-58).**
| Kelompok | Dasar upah | Gaji | Upah harian | THR | Bonus | BPJS | Jumlah |
|---|---|---|---|---|---|---|---|
| LANGSUNG | 9.010.000 | 466.267.500 | 195.684.480 | 33.787.500 | 16.893.750 | 44.153.505 | 756.786.735 |
| TIDAK_LANGSUNG | 9.752.000 | 257.452.800 | 0 | 19.504.000 | 9.752.000 | 25.487.827 | 312.196.627 |
| STAF_PABRIK | 16.960.000 | 237.440.000 | 0 | 19.786.667 | 19.786.667 | 21.130.816 | 298.144.149 |
| JUAL | 14.840.000 | 89.040.000 | 0 | 7.420.000 | 7.420.000 | 8.434.056 | 112.314.056 |
| UMUM | 17.490.000 | 209.880.000 | 0 | 17.490.000 | 17.490.000 | 18.423.132 | 263.283.132 |

Upah harian = jam orang item JAM 4.102,4 × 45.000 × 1,06 = 195.684.480. Kapitalisasi pengembangan (K-29b) = tenaga tidak langsung 312.196.627 × 15% = 46.829.494 + staf 298.144.149 × 15% = 44.721.622, jumlah 91.551.116; amortisasi = kapitalisasi s.d. bulan ini ÷ 60 = 3.051.704; saldo 90.025.265 + 91.551.116 − 3.051.704 = 178.524.677.

**Pool (K-29..K-32).**
| Pool | Nilai (dasar) | Bertarif | Variabel | Tetap | Tetap terserap | Basis total |
|---|---|---|---|---|---|---|
| sdm tidak langsung | 265.367.133 | 0 | 79.610.140 | 185.756.993 | 185.756.993 | 8.040,8 |
| staf program | 253.422.527 | 0 | 0 | 253.422.527 | 253.422.527 | 8.040,8 |
| penyusutan fasilitas | 226.031.086 | 0 | 0 | 226.031.086 | 226.031.086 | 1.729,5 |
| kantor program | 60.420.720 | 0 | 0 | 60.420.720 | 60.420.720 | 6.300 |
| utilitas lini rakit | 50.350.600 | 104.497.635 | 25.175.300 | 25.175.300 | 25.175.300 | 1.729,5 |
| pemeliharaan mesin | 30.210.360 | 43.540.681 | 12.084.144 | 18.126.216 | 18.126.216 | 1.729,5 |
| keselamatan kerja | 20.140.240 | 0 | 0 | 20.140.240 | 20.140.240 | 8.040,8 |
| asuransi program | 40.280.480 | 0 | 0 | 40.280.480 | 40.280.480 | 6.835.490.000 |
| pengamanan fasilitas | 35.245.420 | 0 | 0 | 35.245.420 | 35.245.420 | 6.300 |
| inspeksi mutu | 20.140.240 | 13.766.841 | 10.070.120 | 10.070.120 | 10.070.120 | 6.835.490.000 |

Beban kapasitas menganggur = 874.669.102 − 874.669.102 = 0.

**Biaya kontrak, EAC, pendapatan (K-14, K-15, K-34).**
| Kontrak | Bahan | Upah langsung | Subkon + sewa | Overhead kontrak | Tunda + mobilisasi | Biaya kontrak | Biaya kum | Sisa BL | Sisa overhead | EAC | POC | Pendapatan kum | Pendapatan bulan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SER | 2.180.095.646 | 193.582.598 | 56.379.000 | 368.472.503 | 0 | 2.798.529.747 | 18.927.545.963 | 15.609.029.400 | 2.953.386.085 | 37.489.961.448 | 0,50486971 | 52.000.000.000 × POC = 26.253.224.918 | 26.253.224.918 − 22.297.261.397 = 3.955.963.521 |
| HAN | 794.826.538 | 285.366.802 | 21.560.000 | 324.989.832 | 120.000.000 | 1.546.743.171 | 13.539.289.551 | 6.778.148.800 | 1.529.048.302 | 21.846.486.654 | 0,61974677 | 28.800.000.000 × POC = 17.848.706.992 | 17.848.706.992 − 16.074.635.320 = 1.774.071.671 |
| PJ | 3.065.759.502 | 277.837.335 | 45.710.000 | 469.951.629 | 0 | 3.859.258.466 | 5.678.651.756 | 2.602.200.000 | 210.222.162 | 8.491.073.919 | 0,66877898 | 11.000.000.000 × POC = 7.356.568.782 | 7.356.568.782 − 2.428.413.434 = 4.928.155.349 |

**Termin, uang muka, retensi, posisi kontrak (K-19, K-19a..c).**
| Kontrak | Termin bruto | UM diterima | Pelunasan UM | Saldo UM | Retensi ditahan | Retensi ditagih | Saldo retensi | Dasar piutang | Dasar PPN | Posisi neto | Beban garansi | Perbaikan | Provisi garansi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SER | 3.640.000.000 | 0 | min(2.964.000.000; 364.000.000) = 364.000.000 | 2.600.000.000 | 0 | 0 | 0 | 3.276.000.000 | 3.276.000.000 | -62.738.603 + 3.955.963.521 − 3.640.000.000 = 253.224.918 | 59.339.453 | 40.000.000 | 363.644.847 |
| HAN | 1.440.000.000 | 0 | min(2.007.900.000; 216.000.000) = 216.000.000 | 1.791.900.000 | 72.000.000 | 0 | 857.700.000 | 1.152.000.000 | 1.224.000.000 | 360.635.320 + 1.774.071.671 − 1.440.000.000 = 694.706.992 | 35.481.433 | 0 | 315.080.498 |
| PJ | 3.850.000.000 | 0 | min(1.870.000.000; 770.000.000) = 770.000.000 | 1.100.000.000 | 192.500.000 | 0 | 275.000.000 | 2.887.500.000 | 3.080.000.000 | 778.413.434 + 4.928.155.349 − 3.850.000.000 = 1.856.568.782 | 49.281.553 | 0 | 73.565.688 |

**Laba rugi (K-100).**
| Pos | Hitung | Nilai |
|---|---|---|
| Pendapatan bersih | 3.955.963.521 + 1.774.071.671 + 4.928.155.349 | 10.658.190.541 |
| Beban pokok | biaya kontrak 8.204.531.385 + garansi 144.102.440 + rugi kontrak 0 + menganggur 0 + usang -264.598 | 8.348.369.226 |
| Beban penjualan | komisi 39.559.635 + promosi 25.175.300 + listing 6.000.000 + SDM JUAL 112.314.056 + penyusutan JUAL 2.000.000 + kerugian piutang 23.287.180 + tender 60.000.000 | 268.336.172 |
| Beban umum | 14 pos 128.897.536 + SDM UMUM 263.283.132 + penyusutan UMUM 1.666.667 + imbalan 20.000.000 + amortisasi prepaid 10.000.000 + biaya bersama 15.000.000 | 438.847.335 |
| Lain-lain | laba pelepasan 0 + input 5.000.000 − provisi 0 − amortisasi pengembangan 3.051.704 | 1.948.296 |
| Laba usaha |  | 1.604.586.105 |
| Penyusutan total | register 191.166.667 + hak guna 38.531.086 + amortisasi pengembangan 3.051.704 | 232.749.457 |
| EBITDA |  | 1.837.335.562 |
| Beban keuangan | bunga KI 73.333.333 + rekening koran 0 + bunga sewa 0 − pendapatan bunga 3.000.000 | 70.333.333 |
| Laba sebelum pajak |  | 1.534.252.771 |
| PPh tahun berjalan | max(0; 2.232.596.795 + koreksi 24.000.000) × 22% | 496.451.295 |
| Beban pajak kini | 496.451.295 − 156.275.685 | 340.175.610 |
| Beban pajak tangguhan | 20.000.000 − 18.000.000 | 2.000.000 |
| Laba bersih |  | 1.192.077.162 |
| OCI | negatif pengukuran kembali | 0 |

**Pajak tidak langsung dan modal kerja (K-80..K-96).**
| Pos | Hitung | Nilai |
|---|---|---|
| PPN keluaran | 4.304.000.000 × 1 + 3.276.000.000 × 0,4 × 11% | 617.584.000 |
| Dasar non-bahan | 14 pos 128.897.536 + pool 4–10 418.593.218 + promosi 25.175.300 + listing 6.000.000 + tender 60.000.000 | 638.666.054 |
| PPN masukan | (bahan 5.984.192.839 + subkon/sewa 123.649.000 + non-bahan 638.666.054 + capex 600.000.000) × 11% × 85% | 686.898.488 |
| Saldo PPN | 6.132.708 + 617.584.000 − 686.898.488 − setoran 6.132.708 | -69.314.488 |
| Utang PPh | 176.275.685 + 340.175.610 − PPh 25 60.000.000 − PPh 29 0 | 456.451.295 |
| Piutang usaha | 4.039.500.000 × (1 + 1 × 11%) × 45 ÷ 28 + 3.276.000.000 × (1 + 0,4 × 11%) × 40 ÷ 28 | 12.092.099.464 |
| Cadangan piutang | 36.030.897 + 48.859.200 | 84.890.097 |
| Persediaan | 7.113.944.989 − cadangan 23.147.655 | 7.090.797.333 |
| Utang usaha | 6.107.841.839 × 1,0935 × 30 ÷ 28 | 7.155.991.127 |
| Utang lain-lain | 638.666.054 × 1,0935 × 25 ÷ 28 | 623.554.758 |
| Akrual | (128.897.536 + 418.593.218) × 6 ÷ 28 | 117.319.447 |
| Aset modal kerja | piutang 12.092.099.464 − cadangan 84.890.097 + persediaan 7.090.797.333 + aset kontrak 2.804.500.692 + retensi 1.132.700.000 + UM pemasok 120.000.000 + prepaid 55.000.000 | 23.210.207.393 |
| Liabilitas modal kerja | utang usaha 7.155.991.127 + lain 623.554.758 + akrual 117.319.447 + THR 1.027.976.333 + gaji 259.957.996 + BPJS 42.010.477 + bonus 0 + imbalan 705.000.000 + PPh 456.451.295 + PPN -69.314.488 + provisi 48.000.000 + liab kontrak 0 + UM kontrak 5.491.900.000 + provisi garansi 752.291.033 + provisi rugi 0 | 16.611.137.979 |

**Arus kas dan neraca (K-102, K-103).**
| Pos | Hitung | Nilai |
|---|---|---|
| Operasi | laba 1.192.077.162 + penyusutan 232.749.457 + pajak tangguhan 2.000.000 − laba pelepasan 0 − Δ aset MK (23.210.207.393 − 17.215.161.773) + Δ liab MK (16.611.137.979 − 16.135.234.177) − pengukuran kembali 0 | -4.092.315.199 |
| Investasi | hasil pelepasan 0 − capex 600.000.000 − kapitalisasi 91.551.116 | -691.551.116 |
| Pendanaan sebelum revolver | cair 0 − angsuran 200.000.000 − pokok sewa 45.000.000 + setoran modal 0 − dividen 0 | -245.000.000 |
| Revolver | kas sebelum revolver 5.111.766.385 lawan kas minimum 1.500.000.000, saldo lalu 0 | 0 |
| Kas akhir | 10.140.632.700 + -4.092.315.199 + -691.551.116 + -245.000.000 | 5.111.766.385 |
| Jumlah aset | kas 5.111.766.385 + MK 23.210.207.393 + aset tetap neto 10.999.166.667 + AdP 0 + hak guna 1.348.588.019 + pengembangan 178.524.677 + pajak tangguhan 18.000.000 | 40.866.253.140 |
| Jumlah liabilitas | MK 16.611.137.979 + KI 8.600.000.000 + rekening koran 0 + sewa 1.342.119.105 | 26.553.257.084 |
| Ekuitas | modal 6.000.000.000 + saldo laba (7.120.918.895 + 1.192.077.162 − 0) + OCI 0 | 14.312.996.056 |
| Cek | aset − liabilitas − ekuitas | 0 |


### Maret 2027-03

**Denda dan nilai kontrak (K-11).** SER: min(5%; 0 × 0,05%) = 0% × 52.000.000.000 = denda 0; nilai kontrak 52.000.000.000; HAN: min(5%; 40 × 0,1%) = 4% × 30.000.000.000 = denda 1.200.000.000; nilai kontrak 28.800.000.000; PJ: min(5%; 0 × 0,1%) = 0% × 11.000.000.000 = denda 0; nilai kontrak 11.000.000.000.

**Volume, progres (K-13).**
| Kontrak | Volume terpasang per item | Nilai terpasang | Kumulatif | Anggaran BL | Progres |
|---|---|---|---|---|---|
| SER | rekayasa kontrak 3; produksi dan integrasi 3,84; uji penerimaan 3,84 | 2.401.620.000 | 15.786.030.000 + 2.401.620.000 = 18.187.650.000 | 31.089.000.000 | 0,58501882 |
| HAN | rekayasa kontrak 16; produksi dan integrasi 1,4; uji penerimaan 2,4 | 1.045.680.000 | 10.333.520.000 + 1.045.680.000 = 11.379.200.000 | 16.728.000.000 | 0,68024868 |
| PJ | rekayasa kontrak 0; produksi dan integrasi 4,2; uji penerimaan 7,2 | 2.602.200.000 | 4.824.800.000 + 2.602.200.000 = 7.427.000.000 | 7.427.000.000 | 1 |

**Bahan (K-20..K-23).**
| Bahan | Pemakaian rencana | Target stok | Diterima | Harga beli | Harga rata-rata | Saldo Rp | Cadangan | Efek kurs memo |
|---|---|---|---|---|---|---|---|---|
| bahan baku dan komponen long-lead | 9,7232 | 9,7232 × 30 ÷ 31 = 9,409548 | max(0; 9,7232 + 9,409548 − 10,417714) = 8,715034 | 328.000.000 + 0 × 16.300 = 328.000.000 | (3.384.552.907 + 2.858.531.185) ÷ (10,417714 + 8,715034) = 326.303.569,48 | 3.070.369.226 | 0 | 0 |
| elektronik dan avionik | 9,5344 | 9,5344 × 45 ÷ 31 = 13,840258 | max(0; 9,5344 + 13,840258 − 15,323143) = 8,051515 | 0 + 12.200 × 16.300 = 198.860.000 | (2.957.803.576 + 1.601.124.314) ÷ (15,323143 + 8,051515) = 195.037.201,28 | 2.699.365.198 | 0 | 29.468.546 |
| suku cadang dan komponen purna jual | 39,648 | 39,648 × 60 ÷ 31 = 76,738065 | max(0; 39,648 + 76,738065 − 84,96) = 31,426065 | 9.300.000 + 0 × 16.300 = 9.300.000 | (771.588.505 + 292.262.400) ÷ (84,96 + 31,426065) = 9.140.706,92 | 701.440.157 | 21.043.205 | 0 |

**Sumber daya (K-25).** mesin perkakas dan oven komposit: tersedia 1.260 jam, dibutuhkan 1.151,8, milik sendiri 921,44, utilisasi 0,73130159; fasilitas uji: tersedia 552,5 jam, dibutuhkan 497,6, milik sendiri 497,6, utilisasi 0,90063348. Faktor serap = min(1; 0,90063348 ÷ 0,85) = 1.

**SDM (K-51..K-58).**
| Kelompok | Dasar upah | Gaji | Upah harian | THR | Bonus | BPJS | Jumlah |
|---|---|---|---|---|---|---|---|
| LANGSUNG | 9.010.000 | 466.267.500 | 172.788.480 | 33.787.500 | 16.893.750 | 44.153.505 | 733.890.735 |
| TIDAK_LANGSUNG | 9.752.000 | 257.452.800 | 0 | 19.504.000 | 9.752.000 | 25.487.827 | 312.196.627 |
| STAF_PABRIK | 16.960.000 | 237.440.000 | 0 | 19.786.667 | 19.786.667 | 21.130.816 | 298.144.149 |
| JUAL | 14.840.000 | 89.040.000 | 0 | 7.420.000 | 7.420.000 | 8.434.056 | 112.314.056 |
| UMUM | 17.490.000 | 209.880.000 | 0 | 17.490.000 | 17.490.000 | 18.423.132 | 263.283.132 |

Upah harian = jam orang item JAM 3.622,4 × 45.000 × 1,06 = 172.788.480. Kapitalisasi pengembangan (K-29b) = tenaga tidak langsung 312.196.627 × 15% = 46.829.494 + staf 298.144.149 × 15% = 44.721.622, jumlah 91.551.116; amortisasi = kapitalisasi s.d. bulan ini ÷ 60 = 4.577.556; saldo 178.524.677 + 91.551.116 − 4.577.556 = 265.498.238.

**Pool (K-29..K-32).**
| Pool | Nilai (dasar) | Bertarif | Variabel | Tetap | Tetap terserap | Basis total |
|---|---|---|---|---|---|---|
| sdm tidak langsung | 265.367.133 | 0 | 79.610.140 | 185.756.993 | 185.756.993 | 6.416 |
| staf program | 253.422.527 | 0 | 0 | 253.422.527 | 253.422.527 | 6.416 |
| penyusutan fasilitas | 226.031.086 | 0 | 0 | 226.031.086 | 226.031.086 | 1.649,4 |
| kantor program | 60.722.824 | 0 | 0 | 60.722.824 | 60.722.824 | 6.300 |
| utilitas lini rakit | 50.602.353 | 103.494.766 | 25.301.176 | 25.301.176 | 25.301.176 | 1.649,4 |
| pemeliharaan mesin | 30.361.412 | 41.731.761 | 12.144.565 | 18.216.847 | 18.216.847 | 1.649,4 |
| keselamatan kerja | 20.240.941 | 0 | 0 | 20.240.941 | 20.240.941 | 6.416 |
| asuransi program | 40.481.882 | 0 | 0 | 40.481.882 | 40.481.882 | 6.049.500.000 |
| pengamanan fasilitas | 35.421.647 | 0 | 0 | 35.421.647 | 35.421.647 | 6.300 |
| inspeksi mutu | 20.240.941 | 15.305.947 | 10.120.471 | 10.120.471 | 10.120.471 | 6.049.500.000 |

Beban kapasitas menganggur = 875.716.395 − 875.716.395 = 0.

**Biaya kontrak, EAC, pendapatan (K-14, K-15, K-34).**
| Kontrak | Bahan | Upah langsung | Subkon + sewa | Overhead kontrak | Tunda + mobilisasi | Biaya kontrak | Biaya kum | Sisa BL | Sisa overhead | EAC | POC | Pendapatan kum | Pendapatan bulan |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SER | 2.194.449.481 | 216.872.948 | 56.274.000 | 404.530.271 | 0 | 2.872.126.699 | 21.799.672.662 | 13.159.377.000 | 2.489.887.098 | 37.448.936.760 | 0,58211727 | 52.000.000.000 × POC = 30.270.097.805 | 30.270.097.805 − 26.253.224.918 = 4.016.872.887 |
| HAN | 800.059.706 | 291.909.158 | 21.280.000 | 339.723.668 | 150.000.000 | 1.602.972.532 | 15.142.262.084 | 5.669.728.000 | 1.279.005.261 | 22.090.995.344 | 0,68544952 | 28.800.000.000 × POC = 19.740.946.083 | 19.740.946.083 − 17.848.706.992 = 1.892.239.091 |
| PJ | 2.400.179.119 | 225.108.629 | 35.280.000 | 419.171.281 | 0 | 3.079.739.030 | 8.758.390.786 | 0 | 0 | 8.758.390.786 | 1 | 11.000.000.000 × POC = 11.000.000.000 | 11.000.000.000 − 7.356.568.782 = 3.643.431.218 |

**Termin, uang muka, retensi, posisi kontrak (K-19, K-19a..c).**
| Kontrak | Termin bruto | UM diterima | Pelunasan UM | Saldo UM | Retensi ditahan | Retensi ditagih | Saldo retensi | Dasar piutang | Dasar PPN | Posisi neto | Beban garansi | Perbaikan | Provisi garansi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SER | 4.160.000.000 | 0 | min(2.600.000.000; 416.000.000) = 416.000.000 | 2.184.000.000 | 0 | 0 | 0 | 3.744.000.000 | 3.744.000.000 | 253.224.918 + 4.016.872.887 − 4.160.000.000 = 110.097.805 | 60.253.093 | 30.000.000 | 393.897.940 |
| HAN | 1.440.000.000 | 0 | min(1.791.900.000; 216.000.000) = 216.000.000 | 1.575.900.000 | 72.000.000 | 0 | 929.700.000 | 1.152.000.000 | 1.224.000.000 | 694.706.992 + 1.892.239.091 − 1.440.000.000 = 1.146.946.083 | 37.844.782 | 25.000.000 | 327.925.280 |
| PJ | 5.500.000.000 | 0 | min(1.100.000.000; 1.100.000.000) = 1.100.000.000 | 0 | 275.000.000 | 550.000.000 | 0 | 4.675.000.000 | 4.400.000.000 | 1.856.568.782 + 3.643.431.218 − 5.500.000.000 = 0 | 36.434.312 | 0 | 110.000.000 |

**Laba rugi (K-100).**
| Pos | Hitung | Nilai |
|---|---|---|
| Pendapatan bersih | 4.016.872.887 + 1.892.239.091 + 3.643.431.218 | 9.552.543.195 |
| Beban pokok | biaya kontrak 7.554.838.262 + garansi 134.532.187 + rugi kontrak 0 + menganggur 0 + usang -2.104.450 | 7.687.265.998 |
| Beban penjualan | komisi 40.168.729 + promosi 25.301.176 + listing 6.000.000 + SDM JUAL 112.314.056 + penyusutan JUAL 2.000.000 + kerugian piutang 12.490.149 + tender 39.500.000 | 237.774.111 |
| Beban umum | 14 pos 129.542.024 + SDM UMUM 263.283.132 + penyusutan UMUM 1.666.667 + imbalan 20.000.000 + amortisasi prepaid 10.000.000 + biaya bersama 15.000.000 | 439.491.822 |
| Lain-lain | laba pelepasan 15.000.000 + input 0 − provisi 0 − amortisasi pengembangan 4.577.556 | 10.422.444 |
| Laba usaha |  | 1.198.433.708 |
| Penyusutan total | register 191.166.667 + hak guna 38.531.086 + amortisasi pengembangan 4.577.556 | 234.275.309 |
| EBITDA |  | 1.432.709.017 |
| Beban keuangan | bunga KI 71.666.667 + rekening koran 0 + bunga sewa 12.302.758 − pendapatan bunga 3.000.000 | 80.969.425 |
| Laba sebelum pajak |  | 1.117.464.283 |
| PPh tahun berjalan | max(0; 3.350.061.078 + koreksi 36.000.000) × 22% | 744.933.437 |
| Beban pajak kini | 744.933.437 − 496.451.295 | 248.482.142 |
| Beban pajak tangguhan | 18.000.000 − 10.000.000 | 8.000.000 |
| Laba bersih |  | 860.982.141 |
| OCI | negatif pengukuran kembali | -15.000.000 |

**Pajak tidak langsung dan modal kerja (K-80..K-96).**
| Pos | Hitung | Nilai |
|---|---|---|
| PPN keluaran | 5.624.000.000 × 1 + 3.744.000.000 × 0,4 × 11% | 783.376.000 |
| Dasar non-bahan | 14 pos 129.542.024 + pool 4–10 418.604.474 + promosi 25.301.176 + listing 6.000.000 + tender 39.500.000 | 618.947.674 |
| PPN masukan | (bahan 4.751.917.899 + subkon/sewa 112.834.000 + non-bahan 618.947.674 + capex 0) × 11% × 85% | 512.725.910 |
| Saldo PPN | -69.314.488 + 783.376.000 − 512.725.910 − setoran 0 | 201.335.602 |
| Utang PPh | 456.451.295 + 248.482.142 − PPh 25 60.000.000 − PPh 29 40.000.000 | 604.933.437 |
| Piutang usaha | 5.827.000.000 × (1 + 1 × 11%) × 45 ÷ 31 + 3.744.000.000 × (1 + 0,4 × 11%) × 40 ÷ 31 | 14.432.519.032 |
| Cadangan piutang | 46.944.944 + 50.435.303 | 97.380.247 |
| Persediaan | 6.471.174.581 − cadangan 21.043.205 | 6.450.131.377 |
| Utang usaha | 4.864.751.899 × 1,0935 × 30 ÷ 31 | 5.148.006.002 |
| Utang lain-lain | 618.947.674 × 1,0935 × 25 ÷ 31 | 545.822.001 |
| Akrual | (129.542.024 + 418.604.474) × 6 ÷ 31 | 106.092.870 |
| Aset modal kerja | piutang 14.432.519.032 − cadangan 97.380.247 + persediaan 6.450.131.377 + aset kontrak 1.257.043.888 + retensi 929.700.000 + UM pemasok 180.000.000 + prepaid 45.000.000 | 23.197.014.050 |
| Liabilitas modal kerja | utang usaha 5.148.006.002 + lain 545.822.001 + akrual 106.092.870 + THR 0 + gaji 231.107.868 + BPJS 37.944.947 + bonus 71.342.417 + imbalan 740.000.000 + PPh 604.933.437 + PPN 201.335.602 + provisi 43.000.000 + liab kontrak 0 + UM kontrak 3.759.900.000 + provisi garansi 831.823.220 + provisi rugi 0 | 12.321.308.364 |

**Arus kas dan neraca (K-102, K-103).**
| Pos | Hitung | Nilai |
|---|---|---|
| Operasi | laba 860.982.141 + penyusutan 234.275.309 + pajak tangguhan 8.000.000 − laba pelepasan 15.000.000 − Δ aset MK (23.197.014.050 − 23.210.207.393) + Δ liab MK (12.321.308.364 − 16.611.137.979) − pengukuran kembali 15.000.000 | -3.203.378.823 |
| Investasi | hasil pelepasan 45.000.000 − capex 0 − kapitalisasi 91.551.116 | -46.551.116 |
| Pendanaan sebelum revolver | cair 0 − angsuran 200.000.000 − pokok sewa 32.697.242 + setoran modal 0 − dividen 600.000.000 | -832.697.242 |
| Revolver | kas sebelum revolver 1.029.139.204 lawan kas minimum 1.500.000.000, saldo lalu 0 | 470.860.796 |
| Kas akhir | 5.111.766.385 + -3.203.378.823 + -46.551.116 + -361.836.446 | 1.500.000.000 |
| Jumlah aset | kas 1.500.000.000 + MK 23.197.014.050 + aset tetap neto 10.778.000.000 + AdP 0 + hak guna 1.310.056.933 + pengembangan 265.498.238 + pajak tangguhan 10.000.000 | 37.060.569.220 |
| Jumlah liabilitas | MK 12.321.308.364 + KI 8.400.000.000 + rekening koran 470.860.796 + sewa 1.309.421.864 | 22.501.591.024 |
| Ekuitas | modal 6.000.000.000 + saldo laba (8.312.996.056 + 860.982.141 − 600.000.000) + OCI -15.000.000 | 14.558.978.197 |
| Cek | aset − liabilitas − ekuitas | 0 |


Nilai kontrak ketiga kontrak diisi langsung, jadi mengikuti isian tiap bulan dan tidak terkunci (K-11).

**Akun TB yang diperbarui di revisi 10 (O.2), kredit negatif.**
| Akun | Isi | Januari | Februari | Maret |
|---|---|---|---|---|
| KAPITALISASI_BIAYA | kapitalisasi pengembangan kumulatif, sebelum amortisasi | -91.551.116 | -183.102.233 | -274.653.349 |
| PROVISI_PEMELIHARAAN | saldo provisi garansi, sudah dikurangi biaya perbaikan | -648.188.593 | -752.291.033 | -831.823.220 |
| SALDO_LABA | saldo laba laporan, sudah memuat laba berjalan | -7.120.918.895 | -8.312.996.056 | -8.573.978.197 |

Jumlah akun neraca TB nol setiap bulan; jumlah akun laba rugi berbeda dari laba bersih kumulatif hanya sebesar saldo IDLE.

## 4. Pemeriksaan sendiri

156 identitas diperiksa dalam pecahan penuh (neraca seimbang, kas tidak langsung = kas langsung, mutasi setiap saldo engine, pool habis teralokasi + menganggur, upah langsung = SDM LANGSUNG, kapitalisasi + pool 1–2 = SDM TL + staf); selisih tidak nol: 0.
