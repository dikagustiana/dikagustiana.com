# KUNCI PRD-72: pengembang properti dan sewa ruang (REKAAN)

Disusun buta dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-72, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, masukan yang sudah ditetapkan di `masukan/` (tidak diubah), serta pola lapis umum hitung tangan OPS-40. Tidak ada registry, skrip mesin, isi paket, atau keluaran mesin yang dibaca. Semua angka rekaan.

Angka rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), hanya `kunci.csv` yang dibulatkan ke rupiah. Hitungan pendamping: `/home/claude/skenario_prd72/kunci/hitung.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Sebuah pengembang properti rekaan menjalankan dua usaha. **Penjualan unit (E11)**: tiga proyek. *Kluster rumah tapak tahap awal* sedang serah terima rumah subsidi dan komersial (pendapatan diakui saat serah). *Kluster rumah tapak tahap lanjutan* baru diluncurkan: sudah ada pesanan dan PPJB, membeli tanah tambahan 20.000 m² di Februari (uang muka lahan dibayar Januari), memindahkan tanah cadangan ke pengembangan, dan belum ada serah. *Kawasan apartemen dan ruko* diakui sepanjang waktu (porsi 100%) menurut tagihan kontraktor terhadap nilai kontrak; 5% penjualan kelas apartemen dan ruko dibeli pihak internal grup dan dieliminasi. **Sewa ruang (E5)**: gedung ritel (14.000 m²) dan perkantoran (18.000 m²) disewakan per m²-hari, dengan service charge dan parkir, sewa di muka, uang jaminan, insentif fit-out, sewa garis lurus perkantoran, dan perolehan properti investasi setiap bulan. Biaya SDM pabrik dan penyusutan alat dibagi 65% ke proyek (dikapitalisasi) dan 35% ke gedung sewa.

Horizon Januari sampai Maret 2027, semua BP. Februari sepi: luas lokasi aktif turun ke 85.000 m² (normal 110.000) sehingga overhead proyek tidak terserap, dan okupansi sewa 75,2% di bawah normal 77% sehingga ada beban kapasitas menganggur E5. Upah naik 4% mulai Februari. THR dibayar Maret. Alat berat baru siap pakai Maret; kendaraan operasional dijual Maret; sewa kendaraan proyek mulai Februari. Kas turun di bawah kas minimum di Maret, sehingga rekening koran ditarik.

## 2. Angka masukan dalam bahasa biasa

### Kalender dan indeks (K-05, K-07)
| Bulan | Hari | Libur | Inflasi | Indeks inflasi | Kenaikan upah | Indeks upah |
|---|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 0,4% | 1,004 | 0% | 1 |
| 2027-02 | 28 | 5 | 0,3% | 1,007012 | 4% | 1,04 |
| 2027-03 | 31 | 5 | 0,5% | 1,01204706 | 0% | 1,04 |

### E11: tipe unit (K-110, K-111, K-118, K-120, K-121, K-133..K-137)
| Tipe | Kelas | Luas bangunan (m²) | Luas tanah (m²) | Porsi KPR | Ditahan bank | Komisi | Hangus | PPh final | Garansi/unit | NRV/unit | Iuran/unit |
|---|---|---|---|---|---|---|---|---|---|---|---|
| rumah tapak subsidi | penjualan rumah tapak | 36 | 72 | 95% | 5% | 1% | 10% | 1% | 1.500.000 | 150.000.000 | 100.000 |
| rumah tapak komersial | penjualan rumah tapak | 70 | 120 | 80% | 10% | 2,5% | 30% | 2,5% | 4.000.000 | 440.000.000 | 300.000 |
| unit apartemen | penjualan apartemen dan ruko | 45 | 10 | 70% | 10% | 3% | 30% | 2,5% | 6.000.000 | 900.000.000 | 0 |
| ruko | penjualan apartemen dan ruko | 120 | 80 | 60% | 10% | 3% | 30% | 2,5% | 10.000.000 | 2.000.000.000 | 0 |

Dana ditahan dilepas 15% per bulan; utang pengembalian dibayar 50% per bulan; provisi garansi dipakai 5% per bulan; retensi dibayar 5% per bulan; suku diskonto akresi 8% per tahun; porsi internal kelas apartemen dan ruko 5%; porsi biaya bersama E11 65%.

### E11: proyek × tipe (hanya pasangan nyata; enam pasangan lain semua input kosong)
| Pasangan | Rencana tapak | Harga/m² Jan/Feb/Mar | Dipesan | PPJB | Batal | Rencana serah | Mulai bangun | Selesai bangun | Tanda jadi | DP PPJB | Cicilan DP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| tahap awal × subsidi | 240 | 4.500.000 / 4.500.000 / 4.500.000 | 8 / 6 / 10 | 10 / 8 / 12 | 1 / 0 / 1 | 14 / 10 / 16 | 6 / 0 / 4 | 10 / 8 / 12 | 1.000.000 | 1.620.000 | 0 |
| tahap awal × komersial | 160 | 9.500.000 / 9.500.000 / 9.500.000 | 6 / 4 / 7 | 6 / 5 / 8 | 0 / 1 / 0 | 8 / 6 / 9 | 4 / 0 / 4 | 6 / 5 / 8 | 5.000.000 | 33.250.000 | 6.000.000 |
| tahap lanjutan × subsidi | 180 | 4.500.000 / 4.500.000 / 4.500.000 | 10 / 7 / 12 | 6 / 5 / 8 | 0 / 0 / 0 | 0 / 0 / 0 | 20 / 0 / 20 | 0 / 0 / 0 | 1.000.000 | 1.620.000 | 0 |
| tahap lanjutan × komersial | 200 | 10.200.000 / 10.200.000 / 10.500.000 | 12 / 8 / 15 | 8 / 6 / 10 | 1 / 0 / 1 | 0 / 0 / 0 | 15 / 0 / 15 | 0 / 0 / 0 | 5.000.000 | 35.700.000 | 6.000.000 |
| kawasan × apartemen | 320 | 18.000.000 / 18.000.000 / 18.000.000 | 6 / 4 / 8 | 5 / 4 / 7 | 1 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 10.000.000 | 40.000.000 | 8.000.000 |
| kawasan × ruko | 40 | 15.000.000 / 15.000.000 / 15.000.000 | 1 / 1 / 2 | 1 / 1 / 1 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 | 25.000.000 | 90.000.000 | 25.000.000 |

### E11: proyek (K-125..K-139)
| Proyek | Sepanjang waktu | Porsi UM jauh | Kontrak bangunan | Progres bangunan | Kontrak prasarana | Progres prasarana | Retensi | Potong UM | Hari utang | Aktif | Sisa biaya Jan/Feb/Mar | Kawasan Jan/Feb/Mar | Jam tim | Jam alat | Luas lokasi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tahap awal | 0% | 0% | 60.000.000.000 | 3% / 2% / 3% | 25.000.000.000 | 1% / 1% / 1% | 5% | 0% | 30 | 100% / 100% / 100% | 6.382.000.000 / 4.862.000.000 / 2.742.000.000 | 180.000.000 / 175.000.000 / 185.000.000 | 5.200 / 4.800 / 5.000 | 300 / 250 / 280 | 40.000 / 40.000 / 38.000 |
| tahap lanjutan | 0% | 30% | 120.000.000.000 | 2% / 1% / 3% | 30.000.000.000 | 4% / 2% / 5% | 5% | 10% | 30 | 100% / 50% / 100% | 80.852.000.000 / 78.932.000.000 / 68.912.000.000 | 60.000.000 / 60.000.000 / 65.000.000 | 6.000 / 3.500 / 6.500 | 900 / 400 / 1.000 | 60.000 / 30.000 / 65.000 |
| kawasan | 100% | 50% | 160.000.000.000 | 3,5% / 3% / 4% | 20.000.000.000 | 0% / 0% / 0% | 5% | 10% | 30 | 100% / 100% / 100% | 66.230.000.000 / 60.980.000.000 / 54.130.000.000 | 0 / 0 / 0 | 7.000 / 6.800 / 7.200 | 600 / 600 / 650 | 15.000 / 15.000 / 15.000 |

Tahap lanjutan: uang muka lahan Rp5.000.000.000 (Jan); beli 20.000 m² × Rp900.000 (Feb), BPHTB 5%, izin Rp500.000.000 (Feb); pindah ke pengembangan 8.000 / 0 / 6.000 m²; uang muka kontraktor Rp3.000.000.000 (Jan). Luas lokasi normal 110.000 m². Pool E11 dasar (× indeks inflasi): perizinan 150 jt, keamanan 250 jt, asuransi 120 jt, pemeliharaan lokasi 100 jt; porsi variabel: SDM langsung 60%, perizinan 50%, keamanan 20%, pemeliharaan lokasi 30%.

### E5: zona dan kelas (K-10..K-33)
| Zona | Luas sewa | Tidak disewakan Jan/Feb/Mar | Hari tutup Jan/Feb/Mar | Terisi Jan/Feb/Mar (kelas sejenis) | Tarif/m²/bulan | Potongan | Selisih garis lurus/m²-hari | Jam orang/m²-hari | Jam alat/m²-hari | Bahan/m²-hari | kWh/m²-hari |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ruang sewa ritel | 14.000 | 500 / 500 / 0 | 0 / 0 / 0 | 11.500 / 11.000 / 12.200 | 260.000 | 5% | 0 | 0,002 | 0,01 | 0,001 | 0,5 |
| ruang sewa perkantoran | 18.000 | 1.200 / 1.200 / 1.200 | 0 / 0 / 1 | 12.000 / 11.800 / 12.500 | 165.000 | 8% | 300 | 0,0015 | 0,008 | 0,0006 | 0,35 |

Layanan: intensitas service charge 1 per m²-hari kedua zona; parkir 0,03 (ritel) dan 0,015 (perkantoran). Tarif service charge Rp3.000 (ritel) dan Rp2.700 (perkantoran); parkir Rp5.000. Sewa di muka: ritel Rp6 M (Jan, 6 bulan), perkantoran Rp3 M (Mar, 3 bulan). Uang jaminan ritel terima 300/150/450 jt, kembali 100/200/0 jt, dipotong 40 jt (Feb); perkantoran terima 200/0/250 jt, kembali 0/150/0 jt. Insentif fit-out ritel Rp1,2 M (Feb, 36 bulan). Hari belum bernota ritel 3. Properti investasi diperoleh 800/600/900 jt. Bahan pemeliharaan: harga 250.000/250.000/260.000, hari stok 20. Listrik Rp1.600/kWh. Pool E5 dasar (× indeks inflasi): listrik 900 jt, air 150 jt, pemeliharaan alat 250 jt, bangunan 200 jt, kebersihan 450 jt, mutu 60 jt, asuransi 120 jt; tarif pool: listrik Rp20.000/jam alat, air Rp50/m²-hari, pemeliharaan alat Rp5.000/jam alat. Porsi variabel: SDM tidak langsung 20%, listrik 50%, air 40%, pemeliharaan alat 30%, kebersihan 10%. Okupansi normal 77%. Beban penjualan khusus ritel 40/35/60 jt.

### Lapis umum
| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Faktor THR | Faktor bonus |
|---|---|---|---|---|---|---|
| LANGSUNG | 80 | 7.500.000 | 1.000.000 | 10% | 1 | 1 |
| TIDAK_LANGSUNG | 45 | 5.500.000 | 600.000 | 5% | 1 | 1 |
| STAF_PABRIK | 20 | 14.000.000 | 2.500.000 | 0% | 1 | 1 |
| JUAL | 30 | 8.000.000 | 2.000.000 | 0% | 1 | 1 |
| UMUM | 35 | 11.000.000 | 2.500.000 | 0% | 1 | 2 |

THR bulan 3, bonus bulan 12. BPJS: Kesehatan 4% (batas 12 jt), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10 jt). Hari gaji 4, BPJS 12, akrual 6. Imbalan kerja 30 jt per bulan; pesangon 20 jt (Feb); rugi aktuaria 5 jt (Mar). Beban umum dasar (× indeks): listrik kantor 40 jt, jasa profesional 150 jt, ATK 15 jt, TI 60 jt, telepon 15 jt, perjalanan 20 jt, perizinan 30 jt. Biaya bersama 100 jt × 25%. Provisi: beban 120 jt (Feb), pakai 40 jt (Mar). Lain-lain 25 jt (Mar). Pendapatan bunga 30 jt per bulan. Komisi sewa ritel 1%. Promosi 300 jt × indeks. Listing sewa ritel 150 jt (Mar). DSO: rumah tapak 30, apartemen 30, ritel 20, perkantoran 25; cadangan 0,2% / 0,2% / 1% / 1%; porsi kena PPN 60% / 100% / 100% / 100%. PPN 11%, porsi PPN masukan 80%. Hari utang bahan dan lain-lain 30. PPh 22%, koreksi 40 jt per bulan, PPh 25 150 jt per bulan, PPh 29 250 jt (Mar). Saldo pajak tangguhan 60/62/61 jt. Kredit investasi 150 M bunga 10%, angsuran 2 M per bulan; rekening koran bunga 12%, plafon 20 M; kas minimum 10 M.

| Aset | Tujuan | Umur | Nilai sisa | Tanggal | Harga awal | Akumulasi awal | Penyusutan per bulan |
|---|---|---|---|---|---|---|---|
| kantor proyek dan galeri pemasaran | JUAL | 120 | 0 | 2021-01 | 9.000.000.000 | 4.500.000.000 | 75.000.000 / 75.000.000 / 75.000.000 |
| alat berat proyek | PABRIK | 96 | 1.500.000.000 | 2022-01 | 18.000.000.000 | 10.312.500.000 | 171.875.000 / 171.875.000 / 171.875.000 |
| alat berat baru | PABRIK | 96 | 0 | - | 0 | 0 | 0 / 0 / 41.666.667 |
| kendaraan operasional | JUAL | 96 | 100.000.000 | 2023-01 | 1.200.000.000 | 550.000.000 | 11.458.333 / 11.458.333 / 0 |
| peralatan kantor | UMUM | 48 | 0 | 2024-07 | 900.000.000 | 562.500.000 | 18.750.000 / 18.750.000 / 18.750.000 |

Alat berat baru: belanja 2,5 M (Jan) dan 1,5 M (Feb), siap Maret. Kendaraan operasional dijual Maret Rp700 jt. Sewa kendaraan proyek (PABRIK): mulai Feb, 24 bulan, 30 jt di muka, diskonto 12%; nilai kini = 30.000.000 × (1 − 1,01^−24) ÷ 0,01 × 1,01 = 643.674.633,91. Biaya dibayar di muka: saldo awal 120 jt dan bayar 600 jt (Jan), masa 12 bulan.

### Neraca pembuka (K-02)
Jumlah aset 659.714.275.000,00 = liabilitas 200.969.257.742,00 + ekuitas 458.745.017.258,00. Aset modal kerja 221.481.275.000,00; liabilitas modal kerja 50.969.257.742,00. Saldo per akun ada di `masukan/tb_awal.csv` (berjumlah nol, selaras dengan `saldo_awal.csv`).

## 3. Januari 2027 (hari 31, indeks inflasi 1,004, indeks upah 1)

### SDM (K-51..K-58)
| Kelompok | Dasar upah | Gaji (× (1+lembur)) | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 8.500.000 | 748.000.000,00 | 56.666.666,67 | 56.666.666,67 | 71.672.000,00 | 933.005.333,33 | 96.516.129,03 | 27.744.000,00 | 566.666.666,67 |
| TIDAK_LANGSUNG | 6.100.000 | 288.225.000,00 | 22.875.000,00 | 22.875.000,00 | 28.932.300,00 | 362.907.300,00 | 37.190.322,58 | 11.199.600,00 | 228.750.000,00 |
| STAF_PABRIK | 16.500.000 | 330.000.000,00 | 27.500.000,00 | 27.500.000,00 | 28.582.000,00 | 413.582.000,00 | 42.580.645,16 | 11.064.000,00 | 275.000.000,00 |
| JUAL | 10.000.000 | 300.000.000,00 | 25.000.000,00 | 25.000.000,00 | 31.620.000,00 | 381.620.000,00 | 38.709.677,42 | 12.240.000,00 | 250.000.000,00 |
| UMUM | 13.500.000 | 472.500.000,00 | 39.375.000,00 | 78.750.000,00 | 45.251.500,00 | 635.876.500,00 | 60.967.741,94 | 17.516.709,68 | 393.750.000,00 |

Penyusutan PABRIK (aset + hak guna) = 171.875.000,00; dibagi E11 65% dan E5 35% (K-142).

### E5: volume, pendapatan, saldo per kelas
| Zona | Kapasitas = luas tersedia × hari jual | Terjual = terisi × hari kalender | Jam orang | Jam alat |
|---|---|---|---|---|
| ruang sewa ritel | 13.500 × 31 = 418.500 | 356.500 | 713,00 | 3.565,00 |
| ruang sewa perkantoran | 16.800 × 31 = 520.800 | 372.000 | 558,00 | 2.976,00 |

Okupansi total = 728.500 ÷ 939.300 = 77,5578%; faktor serap = min(1; okupansi ÷ 77%) = 1.

| Kelas | Sewa kotor = m²-hari × tarif/hari | Potongan | Layanan (SC + parkir) | Amortisasi insentif | Pendapatan neto | Selisih garis lurus | Sewa di muka diperhitungkan | Sewa di muka diterima | Dasar tagihan = neto − diperhitungkan − selisih | Dasar PPN = dasar tagihan + diterima | Aset kontrak sewa |
|---|---|---|---|---|---|---|---|---|---|---|---|
| sewa ritel | 356.500 × 8.387,0968 = 2.990.000.000,00 | 149.500.000,00 | 1.069.500.000,00 + 53.475.000,00 | 0,00 | 3.963.475.000,00 | 0,00 | 1.000.000.000,00 | 6.000.000.000,00 | 2.963.475.000,00 | 8.963.475.000,00 | 274.887.096,77 |
| sewa perkantoran | 372.000 × 5.322,5806 = 1.980.000.000,00 | 158.400.000,00 | 1.004.400.000,00 + 27.900.000,00 | 0,00 | 2.853.900.000,00 | 111.600.000,00 | 0,00 | 0,00 | 2.742.300.000,00 | 2.742.300.000,00 | 0,00 |

| Kelas | Sewa di muka awal → akhir | Uang jaminan awal → akhir | Insentif awal → akhir | Aset garis lurus awal → akhir |
|---|---|---|---|---|
| sewa ritel | 2.000.000.000,00 → 7.000.000.000,00 | 8.500.000.000,00 → 8.700.000.000,00 | 0,00 → 0,00 | 0,00 → 0,00 |
| sewa perkantoran | 600.000.000,00 → 600.000.000,00 | 5.500.000.000,00 → 5.700.000.000,00 | 0,00 → 0,00 | 1.500.000.000,00 → 1.611.600.000,00 |

Properti investasi: 380.000.000.000,00 + 800.000.000,00 = 380.800.000.000,00.

Bahan (K-24..K-27): pakai 579,7; target = pakai bulan berikut 506,24 × 20 ÷ 31 = 326,6065; beli = 579,7 + 326,6065 − 250 = 656,3065 × 250.000 = 164.076.612,90; rata-rata = (62.500.000,00 + 164.076.612,90) ÷ (250 + 656,3065) = 250.000,00; pakai Rp 144.925.000,00; saldo 81.651.612,90.

### E5: pool, upah langsung, beban pokok (K-28..K-37)
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Ke zona ritel | Ke zona perkantoran |
|---|---|---|---|---|---|---|
| SDM tidak langsung | 127.017.555,00 | 25.403.511,00 | 101.614.044,00 | 101.614.044,00 | 71.253.750,37 | 55.763.804,63 |
| staf operasi | 144.753.700,00 | 0,00 | 144.753.700,00 | 144.753.700,00 | 81.203.295,12 | 63.550.404,88 |
| penyusutan aset operasi | 60.156.250,00 | 0,00 | 60.156.250,00 | 60.156.250,00 | 32.786.581,75 | 27.369.668,25 |
| listrik fasilitas | 903.600.000,00 | 451.800.000,00 | 451.800.000,00 | 451.800.000,00 | 492.483.412,32 | 411.116.587,68 |
| air dan utilitas | 150.600.000,00 | 60.240.000,00 | 90.360.000,00 | 90.360.000,00 | 73.697.872,34 | 76.902.127,66 |
| pemeliharaan peralatan | 251.000.000,00 | 75.300.000,00 | 175.700.000,00 | 175.700.000,00 | 136.800.947,87 | 114.199.052,13 |
| pemeliharaan bangunan | 200.800.000,00 | 0,00 | 200.800.000,00 | 200.800.000,00 | 89.465.346,53 | 111.334.653,47 |
| kebersihan dan keamanan | 451.800.000,00 | 45.180.000,00 | 406.620.000,00 | 406.620.000,00 | 201.297.029,70 | 250.502.970,30 |
| keselamatan dan mutu | 60.240.000,00 | 0,00 | 60.240.000,00 | 60.240.000,00 | 29.479.148,94 | 30.760.851,06 |
| asuransi operasi | 120.480.000,00 | 0,00 | 120.480.000,00 | 120.480.000,00 | 65.664.454,98 | 54.815.545,02 |

Bagian mengikuti kegiatan: listrik 131.343.280,00, air 36.570.700,00, pemeliharaan alat 32.835.820,00. Beban kapasitas menganggur = Σ(tetap − terserap) = 0,00.

| Zona | Bahan | Upah langsung = LANGSUNG × 35% × porsi jam orang | Energi | Overhead alokasi | Overhead kegiatan | Beban pokok zona |
|---|---|---|---|---|---|---|
| ruang sewa ritel | 89.125.000,00 | 183.187.632,52 | 286.340.800,00 | 1.274.131.839,92 | 107.377.800,00 | 1.940.163.072,44 |
| ruang sewa perkantoran | 55.800.000,00 | 143.364.234,15 | 209.153.280,00 | 1.196.315.665,08 | 93.372.000,00 | 1.698.005.179,22 |

Beban pokok E5 = 1.940.163.072,44 + 1.698.005.179,22 + 0,00 = 3.638.168.251,67. Overhead tunai E5 (pool 4–10 + kegiatan + energi) = 2.834.763.880,00.

### E11: arus unit, uang muka, akresi (K-111..K-114)
| Pasangan | Harga unit | Terjual pra-serah | PPJB pra-serah | Siap serah | Serah = min(...) | Batal | Stok terjual akhir | Kum. terjual | UM diterima | UM dilepas serah / batal | UM akhir | Akresi | Akresi dilepas serah / batal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tahap awal × subsidi | 162.000.000 | 58 | 50 | 50 | min(14; 57; 49; 50) = 14 | 1 | 43 | 207 | 24.200.000,00 | 33.551.724,14 / 2.396.551,72 | 103.051.724,14 | 0,00 | 0,00 / 0,00 |
| tahap awal × komersial | 665.000.000 | 41 | 36 | 46 | min(8; 41; 36; 46) = 8 | 0 | 33 | 126 | 409.500.000,00 | 728.682.926,83 / 0,00 | 3.005.817.073,17 | 0,00 | 0,00 / 0,00 |
| tahap lanjutan × subsidi | 162.000.000 | 50 | 16 | 0 | min(0; 50; 16; 0) = 0 | 0 | 50 | 50 | 19.720.000,00 | 0,00 / 0,00 | 75.920.000,00 | 112.400,00 | 0,00 / 0,00 |
| tahap lanjutan × komersial | 714.000.000 | 72 | 33 | 0 | min(0; 71; 32; 0) = 0 | 1 | 71 | 71 | 495.600.000,00 | 0,00 / 29.695.833,33 | 2.108.404.166,67 | 3.285.000,00 | 0,00 / 253.958,33 |
| kawasan × apartemen | 810.000.000 | 206 | 185 | 0 | min(0; 205; 184; 0) = 0 | 1 | 205 | 205 | 1.700.000.000,00 | 0,00 / 204.854.368,93 | 41.995.145.631,07 | 135.000.000,00 | 0,00 / 6.480.582,52 |
| kawasan × ruko | 1.800.000.000 | 25 | 23 | 0 | min(0; 25; 23; 0) = 0 | 0 | 25 | 25 | 665.000.000,00 | 0,00 / 0,00 | 13.625.000.000,00 | 43.200.000,00 | 0,00 / 0,00 |

Porsi serah = serah ÷ terjual pra-serah; porsi batal = batal ÷ terjual pra-serah. UM diterima = dipesan × tanda jadi + PPJB × DP + stok PPJB awal × cicilan. Akresi = UM awal × porsi UM jauh × 8% ÷ 12.

### E11: tanah, kontraktor, pengembangan (K-125..K-127)
| Proyek | Tanah cadangan: awal + perolehan − pindah | Biaya rata-rata/m² | UM lahan akhir | Tagihan bangunan | Tagihan prasarana | Retensi: awal + tahan − bayar | UM kontraktor dipotong / akhir | Utang kontraktor | Pengembangan: awal + masuk + prasarana − ke RE | Luas ke RE (m²) |
|---|---|---|---|---|---|---|---|---|---|---|
| tahap awal | 0,00 + 0,00 − 0,00 = 0,00 | 0,00 | 0,00 | 1.800.000.000,00 | 250.000.000,00 | 3.500.000.000,00 + 102.500.000,00 − 175.000.000,00 = 3.427.500.000,00 | 0,00 / 0,00 | 2.059.258.064,52 | 3.300.000.000,00 + 0,00 + 250.000.000,00 − 1.079.200.000,00 = 2.470.800.000,00 | 912 |
| tahap lanjutan | 22.500.000.000,00 + 0,00 − 6.000.000.000,00 = 16.500.000.000,00 | 750.000,00 | 5.000.000.000,00 | 2.400.000.000,00 | 1.200.000.000,00 | 400.000.000,00 + 180.000.000,00 − 20.000.000,00 = 560.000.000,00 | 360.000.000,00 / 2.640.000.000,00 | 3.267.870.967,74 | 5.000.000.000,00 + 6.000.000.000,00 + 1.200.000.000,00 − 3.040.615.384,62 = 9.159.384.615,38 | 3240 |
| kawasan | 0,00 + 0,00 − 0,00 = 0,00 | 0,00 | 0,00 | 5.600.000.000,00 | 0,00 | 5.400.000.000,00 + 280.000.000,00 − 270.000.000,00 = 5.410.000.000,00 | 560.000.000,00 / 3.440.000.000,00 | 5.083.354.838,71 | 0,00 + 0,00 + 0,00 − 0,00 = 0,00 | 0 |

Utang kontraktor = ((bangunan + prasarana) × (1 + 11% × 80%) − retensi ditahan − UM dipotong) × hari utang ÷ hari kalender. Nilai ke RE = luas ke RE × (saldo awal + masuk + prasarana) ÷ (luas awal + luas masuk).

### E11: overhead proyek (K-138, K-139)
| Pool | Nilai | Variabel | Tetap | Terserap | tahap awal | tahap lanjutan | kawasan |
|---|---|---|---|---|---|---|---|
| SDM langsung proyek | 606.453.466,67 | 363.872.080,00 | 242.581.386,67 | 242.581.386,67 | 173.272.419,05 | 199.929.714,29 | 233.251.333,33 |
| SDM tidak langsung proyek | 235.889.745,00 | 0,00 | 235.889.745,00 | 235.889.745,00 | 67.397.070,00 | 77.765.850,00 | 90.726.825,00 |
| staf proyek | 268.828.300,00 | 0,00 | 268.828.300,00 | 268.828.300,00 | 76.808.085,71 | 88.624.714,29 | 103.395.500,00 |
| penyusutan alat dan fasilitas proyek | 111.718.750,00 | 0,00 | 111.718.750,00 | 111.718.750,00 | 18.619.791,67 | 55.859.375,00 | 37.239.583,33 |
| perizinan dan legalitas | 150.600.000,00 | 75.300.000,00 | 75.300.000,00 | 75.300.000,00 | 64.190.163,93 | 86.409.836,07 | 0,00 |
| keamanan dan kebersihan lokasi | 251.000.000,00 | 50.200.000,00 | 200.800.000,00 | 200.800.000,00 | 87.304.347,83 | 130.956.521,74 | 32.739.130,43 |
| asuransi pekerjaan konstruksi | 120.480.000,00 | 0,00 | 120.480.000,00 | 120.480.000,00 | 41.906.086,96 | 62.859.130,43 | 15.714.782,61 |
| pemeliharaan lokasi dan fasilitas sementara | 100.400.000,00 | 30.120.000,00 | 70.280.000,00 | 70.280.000,00 | 34.921.739,13 | 52.382.608,70 | 13.095.652,17 |

Faktor serap = min(1; 115.000 ÷ 110.000) = 1; overhead tidak terserap = 0,00. Overhead dikapitalisasi: tahap awal 564.419.704,28; tahap lanjutan 754.787.750,51; kawasan 526.162.806,88.

### E11: kapitalisasi bunga (K-132)
Bunga pinjaman = 1.250.000.000,00 + 0,00 = 1.250.000.000,00; saldo pinjaman awal 150.000.000.000,00; suku efektif = 0,0083333333.

| Proyek | (Pengembangan awal + RE awal) | Aktif | 1 − sepanjang × porsi terjual | Dasar | Bunga potensial | Dikapitalisasi |
|---|---|---|---|---|---|---|
| tahap awal | 3.300.000.000,00 + 34.500.000.000,00 | 100% | 1 | 37.800.000.000,00 | 315.000.000,00 | 315.000.000,00 |
| tahap lanjutan | 5.000.000.000,00 + 3.000.000.000,00 | 100% | 1 | 8.000.000.000,00 | 66.666.666,67 | 66.666.666,67 |
| kawasan | 0,00 + 62.972.000.000,00 | 100% | 0,36111111 | 22.739.888.888,89 | 189.499.074,07 | 189.499.074,07 |

Dikapitalisasi total = min(571.165.740,74; 1.250.000.000,00) = 571.165.740,74.

### E11: biaya per unit (K-130)
| Proyek | Biaya dikapitalisasi bulan ini | Terkumpul akhir | Sisa biaya | Estimasi total | Nilai jual rencana | Biaya per unit |
|---|---|---|---|---|---|---|
| tahap awal | 2.929.419.704,28 | 99.029.419.704,28 | 6.382.000.000,00 | 105.411.419.704,28 | 145.280.000.000,00 | subsidi 117.543.020,32; komersial 482.506.842,67 |
| tahap lanjutan | 10.421.454.417,17 | 39.821.454.417,17 | 80.852.000.000,00 | 120.673.454.417,17 | 171.960.000.000,00 | subsidi 113.683.994,04; komersial 501.051.677,45 |
| kawasan | 6.315.661.880,96 | 149.315.661.880,96 | 66.230.000.000,00 | 215.545.661.880,96 | 331.200.000.000,00 | apartemen 527.149.716,56; ruko 1.171.443.814,57 |

Biaya per unit = estimasi total × (unit rencana × harga unit) ÷ Σ nilai jual rencana ÷ unit rencana. Biaya dikapitalisasi = tanah masuk pengembangan + bangunan + prasarana + bunga + overhead.

### E11: pendapatan, beban pokok, KPR, posisi kontrak (K-115..K-121, K-131, K-133..K-137)
| Pasangan | Pendapatan saat serah | Sepanjang waktu (kum. akhir − awal) | Pendapatan properti | Beban pokok | Plafon KPR | Tagihan sisa | Kas diterima | Posisi kontrak awal → akhir | Refund akhir | Uang hangus | Iuran | Cadangan NRV | Garansi | Komisi timbul / amortisasi | PPh final beban / setor |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tahap awal × subsidi | 2.268.000.000,00 | 0,00 − 0,00 = 0,00 | 2.268.000.000,00 | 1.645.602.284,48 | 2.154.600.000,00 | 79.848.275,86 | 2.321.070.000,00 | -114.800.000,00 → -103.051.724,14 | 2.156.896,55 | 239.655,17 | 16.400.000,00 | 0,00 | 21.000.000,00 | 12.960.000,00 / 24.300.000,00 | 22.703.965,52 / 23.210.700,00 |
| tahap awal × komersial | 5.320.000.000,00 | 0,00 − 0,00 = 0,00 | 5.320.000.000,00 | 3.860.054.741,37 | 4.256.000.000,00 | 335.317.073,17 | 5.058.900.000,00 | -3.325.000.000,00 → -3.005.817.073,17 | 25.000.000,00 | 0,00 | 27.900.000,00 | 212.534.213,36 | 32.000.000,00 | 99.750.000,00 / 133.000.000,00 | 133.000.000,00 / 126.472.500,00 |
| tahap lanjutan × subsidi | 0,00 | 0,00 − 0,00 = 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 19.720.000,00 | -56.200.000,00 → -76.032.400,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 16.200.000,00 / 0,00 | 0,00 / 197.200,00 |
| tahap lanjutan × komersial | 0,00 | 0,00 − 0,00 = 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 495.600.000,00 | -1.657.500.000,00 → -2.126.435.208,33 | 20.787.083,33 | 9.162.708,33 | 0,00 | 0,00 | 0,00 | 214.200.000,00 / 17.850.000,00 | 742.395,83 / 12.390.000,00 |
| kawasan × apartemen | 0,00 | 104.796.000.000,00 − 97.200.000.000,00 = 7.596.000.000,00 | 7.596.000.000,00 | 5.021.458.884,29 | 0,00 | 0,00 | 1.700.000.000,00 | 55.500.000.000,00 → 61.472.334.951,46 | 143.398.058,25 | 67.936.893,20 | 0,00 | 0,00 | 0,00 | 145.800.000,00 / 24.300.000,00 | 195.021.359,22 / 42.500.000,00 |
| kawasan × ruko | 0,00 | 28.400.000.000,00 − 25.920.000.000,00 = 2.480.000.000,00 | 2.480.000.000,00 | 1.634.780.185,44 | 0,00 | 0,00 | 665.000.000,00 | 12.610.000.000,00 → 14.381.800.000,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 54.000.000,00 / 0,00 | 62.000.000,00 / 16.625.000,00 |

Pendapatan sepanjang waktu kumulatif = porsi × % selesai × kum. terjual × harga unit bulan ini; % selesai: tahap awal 79.550.000.000,00 ÷ 85.000.000.000,00 = 93,5882%; tahap lanjutan 12.000.000.000,00 ÷ 150.000.000.000,00 = 8%; kawasan 113.600.000.000,00 ÷ 180.000.000.000,00 = 63,1111%. Tagihan sisa = serah × harga − UM dilepas serah − plafon; kas diterima = UM diterima + KPR cair + dana ditahan dilepas + tagihan sisa bulan lalu. Posisi kontrak akhir = awal + pendapatan − UM diterima − akresi − plafon − tagihan sisa + UM batal + akresi batal.

| Proyek | RE neto: awal + tanah ke RE + bangunan + bunga + overhead − beban pokok | Persediaan RE | Taksiran biaya | Provisi garansi |
|---|---|---|---|---|
| tahap awal | 34.500.000.000,00 + 1.079.200.000,00 + 1.800.000.000,00 + 315.000.000,00 + 564.419.704,28 − 5.505.657.025,85 = 32.752.962.678,42 | 32.752.962.678,42 | 0,00 | 908.000.000,00 |
| tahap lanjutan | 3.000.000.000,00 + 3.040.615.384,62 + 2.400.000.000,00 + 66.666.666,67 + 754.787.750,51 − 0,00 = 9.262.069.801,79 | 9.262.069.801,79 | 0,00 | 0,00 |
| kawasan | 62.972.000.000,00 + 0,00 + 5.600.000.000,00 + 189.499.074,07 + 526.162.806,88 − 6.656.239.069,73 = 62.631.422.811,22 | 62.631.422.811,22 | 0,00 | 0,00 |

| Kelas | Pendapatan | Dasar tagihan | Dasar PPN keluaran | Unit diserahkan | Pendapatan internal |
|---|---|---|---|---|---|
| penjualan rumah tapak | 7.588.000.000,00 | 415.165.349,03 | 7.895.290.000,00 | 22 | 0,00 |
| penjualan apartemen dan ruko | 10.076.000.000,00 | 0,00 | 2.246.750.000,00 | 0 | 503.800.000,00 |

Beban pokok E11 (K-140) = properti 12.161.896.095,59 + garansi 53.000.000,00 + NRV 18.534.213,36 + tidak terserap 0,00 + kawasan 240.000.000,00 = 12.473.430.308,95. Koreksi fiskal (K-137) = -5.068.056.504,41. Akresi 181.597.400,00; amortisasi komisi 199.450.000,00; uang hangus 77.339.256,71; iuran 44.300.000,00.

### Laba rugi (K-100)
- Pendapatan = E11 17.664.000.000,00 + E5 6.817.375.000,00 + iuran 44.300.000,00 − internal 503.800.000,00 = **24.021.875.000,00**
- Beban pokok = E11 12.473.430.308,95 + E5 3.638.168.251,67 − internal 503.800.000,00 = **15.607.798.560,61**; laba kotor 8.414.076.439,39
- Beban penjualan = komisi 39.634.750,00 + promosi 301.200.000,00 + listing 0,00 + SDM JUAL 381.620.000,00 + penyusutan JUAL 86.458.333,33 + kerugian piutang (46.626.892,77 − 33.900.000,00) 12.726.892,77 + amortisasi komisi E11 199.450.000,00 + khusus E5 40.000.000,00 = **1.061.089.976,10**
- Beban umum = beban tunai 331.320.000,00 + SDM UMUM 635.876.500,00 + penyusutan UMUM 18.750.000,00 + imbalan 30.000.000,00 + amortisasi dibayar di muka 60.000.000,00 + biaya bersama 25.000.000,00 = **1.100.946.500,00**
- Lain-lain = laba pelepasan 0,00 + input 0,00 − provisi 0,00 + uang hangus 77.339.256,71 + jaminan dipotong 0,00 = **77.339.256,71**
- Laba usaha **6.329.379.220,00**; penyusutan total 277.083.333,33; EBITDA 6.606.462.553,33
- Beban keuangan = bunga pinjaman 1.250.000.000,00 + bunga sewa 0,00 + akresi 181.597.400,00 − bunga dikapitalisasi 571.165.740,74 − pendapatan bunga 30.000.000,00 = **830.431.659,26**
- Laba sebelum pajak **5.498.947.560,74**
- PPh tahun berjalan = max(0; LSP kum + koreksi kum + koreksi fiskal E11 kum = 470.891.056,33) × 22% = 103.596.032,39; beban bulan ini 103.596.032,39; tangguhan = 58.000.000,00 − 60.000.000,00 = -2.000.000,00; PPh final 413.467.720,57
- Laba bersih **4.983.883.807,77**; OCI 0,00; laba komprehensif 4.983.883.807,77

### Pajak tidak langsung dan saldo pajak (K-80..K-86)
- PPN keluaran = (Σ dasar kelas × porsi kena [penjualan rumah tapak 4.737.174.000,00; penjualan apartemen dan ruko 2.246.750.000,00; sewa ritel 8.963.475.000,00; sewa perkantoran 2.742.300.000,00] + iuran 44.300.000,00) × 11% = 2.060.739.890,00
- Dasar non-bahan = beban umum tunai 331.320.000,00 + overhead tunai E5 2.834.763.880,00 + overhead tunai E11 862.480.000,00 + promosi 301.200.000,00 + listing 0,00 + khusus E5 40.000.000,00 = 4.369.763.880,00
- PPN masukan = (bahan 164.076.612,90 − internal 503.800.000,00 + non-bahan 4.369.763.880,00 + belanja modal 2.500.000.000,00 + tagihan kontraktor 11.250.000.000,00 + properti investasi 800.000.000,00) × 11% × 80% = 1.635.043.563,38
- Saldo PPN = 650.000.000,00 + 2.060.739.890,00 − 1.635.043.563,38 − setor 650.000.000,00 = 425.696.326,62
- Utang PPh = 300.000.000,00 + 103.596.032,39 − PPh 25 150.000.000,00 − PPh 29 0,00 = 253.596.032,39
- Saldo PPh final = 250.000.000,00 + 413.467.720,57 − setor 221.395.400,00 = 442.072.320,57

### Modal kerja (K-90..K-96)
| Kelas | Dasar tagihan | Piutang = dasar × (1 + porsi kena × 11%) × DSO ÷ hari | Cadangan |
|---|---|---|---|
| penjualan rumah tapak | 415.165.349,03 | 428.289.931,03 | 856.579,86 |
| penjualan apartemen dan ruko | 0,00 | 0,00 | 0,00 |
| sewa ritel | 2.963.475.000,00 | 2.122.230.483,87 | 21.222.304,84 |
| sewa perkantoran | 2.742.300.000,00 | 2.454.800.806,45 | 24.548.008,06 |

Utang bahan = (164.076.612,90 − 503.800.000,00) × 1,088 × 30 ÷ 31 = -357.695.850,16; utang lain = 4.369.763.880,00 × 1,088 × 30 ÷ 31 = 4.600.938.485,26; akrual = (331.320.000,00 + 3.697.243.880,00) × 6 ÷ 31 = 779.722.041,29; imbalan kerja 3.530.000.000,00; provisi 200.000.000,00.

Persediaan = bahan 81.651.612,90 + E11 (tanah cadangan + pengembangan + RE − NRV) 132.564.105.693,46 = 132.645.757.306,36. Aset operasi lain E11 99.760.599.951,46; E5 1.886.487.096,77. Liabilitas operasi lain E11 26.218.662.314,75; E5 22.000.000.000,00.
**Aset modal kerja 239.911.538.683,19**; **liabilitas modal kerja 60.373.678.829,88** (utang PPh dan saldo PPN bertanda di dalamnya).

### Arus kas dan neraca (K-102, K-103)
- Operasi = laba bersih 4.983.883.807,77 + penyusutan 277.083.333,33 + tangguhan -2.000.000,00 − laba pelepasan 0,00 − kenaikan aset MK (239.911.538.683,19 − 221.481.275.000,00) + kenaikan liabilitas MK (60.373.678.829,88 − 50.969.257.742,00) − pengukuran kembali 0,00 = **-3.766.875.454,20**
- Investasi = hasil jual 0,00 − belanja modal 2.500.000.000,00 − properti investasi 800.000.000,00 = **-3.300.000.000,00**
- Pendanaan sebelum rekening koran = − angsuran 2.000.000.000,00 − pokok sewa 0,00 = **-2.000.000.000,00**; kas sebelum rekening koran 35.933.124.545,80 (minimum 10.000.000.000,00) → rekening koran 0,00; pendanaan **-2.000.000.000,00**
- Kas akhir = 45.000.000.000,00 + -9.066.875.454,20 = **35.933.124.545,80**
- Jumlah aset = kas + aset MK + aset tetap neto 12.897.916.666,67 + AdP 2.500.000.000,00 + hak guna 0,00 + properti investasi 380.800.000.000,00 + pajak tangguhan 60.000.000,00 = **672.102.579.895,65**
- Jumlah liabilitas = liabilitas MK + pinjaman 148.000.000.000,00 + liabilitas sewa 0,00 = **208.373.678.829,88**
- Ekuitas = modal 300.000.000.000,00 + saldo laba 163.728.901.065,77 + OCI 0,00 = **463.728.901.065,77**; selisih aset − liabilitas − ekuitas = 0,00

## 4. Februari 2027 (hari 28, indeks inflasi 1,007012, indeks upah 1,04)

### SDM (K-51..K-58)
| Kelompok | Dasar upah | Gaji (× (1+lembur)) | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 8.840.000 | 777.920.000,00 | 58.933.333,33 | 58.933.333,33 | 74.538.880,00 | 970.325.546,67 | 111.131.428,57 | 31.945.234,29 | 625.600.000,00 |
| TIDAK_LANGSUNG | 6.344.000 | 299.754.000,00 | 23.790.000,00 | 23.790.000,00 | 30.089.592,00 | 377.423.592,00 | 42.822.000,00 | 12.895.539,43 | 252.540.000,00 |
| STAF_PABRIK | 17.160.000 | 343.200.000,00 | 28.600.000,00 | 28.600.000,00 | 29.181.280,00 | 429.581.280,00 | 49.028.571,43 | 12.506.262,86 | 303.600.000,00 |
| JUAL | 10.400.000 | 312.000.000,00 | 26.000.000,00 | 26.000.000,00 | 32.644.800,00 | 396.644.800,00 | 44.571.428,57 | 13.990.628,57 | 276.000.000,00 |
| UMUM | 14.040.000 | 491.400.000,00 | 40.950.000,00 | 81.900.000,00 | 46.109.560,00 | 660.359.560,00 | 70.200.000,00 | 19.761.240,00 | 434.700.000,00 |

Penyusutan PABRIK (aset + hak guna) = 198.694.776,41; dibagi E11 65% dan E5 35% (K-142).

### E5: volume, pendapatan, saldo per kelas
| Zona | Kapasitas = luas tersedia × hari jual | Terjual = terisi × hari kalender | Jam orang | Jam alat |
|---|---|---|---|---|
| ruang sewa ritel | 13.500 × 28 = 378.000 | 308.000 | 616,00 | 3.080,00 |
| ruang sewa perkantoran | 16.800 × 28 = 470.400 | 330.400 | 495,60 | 2.643,20 |

Okupansi total = 638.400 ÷ 848.400 = 75,2475%; faktor serap = min(1; okupansi ÷ 77%) = 0,97724058.

| Kelas | Sewa kotor = m²-hari × tarif/hari | Potongan | Layanan (SC + parkir) | Amortisasi insentif | Pendapatan neto | Selisih garis lurus | Sewa di muka diperhitungkan | Sewa di muka diterima | Dasar tagihan = neto − diperhitungkan − selisih | Dasar PPN = dasar tagihan + diterima | Aset kontrak sewa |
|---|---|---|---|---|---|---|---|---|---|---|---|
| sewa ritel | 308.000 × 9.285,7143 = 2.860.000.000,00 | 143.000.000,00 | 924.000.000,00 + 46.200.000,00 | 33.333.333,33 | 3.653.866.666,67 | 0,00 | 1.000.000.000,00 | 0,00 | 2.653.866.666,67 | 2.653.866.666,67 | 291.107.142,86 |
| sewa perkantoran | 330.400 × 5.892,8571 = 1.947.000.000,00 | 155.760.000,00 | 892.080.000,00 + 24.780.000,00 | 0,00 | 2.708.100.000,00 | 99.120.000,00 | 0,00 | 0,00 | 2.608.980.000,00 | 2.608.980.000,00 | 0,00 |

| Kelas | Sewa di muka awal → akhir | Uang jaminan awal → akhir | Insentif awal → akhir | Aset garis lurus awal → akhir |
|---|---|---|---|---|
| sewa ritel | 7.000.000.000,00 → 6.000.000.000,00 | 8.700.000.000,00 → 8.610.000.000,00 | 0,00 → 1.166.666.666,67 | 0,00 → 0,00 |
| sewa perkantoran | 600.000.000,00 → 600.000.000,00 | 5.700.000.000,00 → 5.550.000.000,00 | 0,00 → 0,00 | 1.611.600.000,00 → 1.710.720.000,00 |

Properti investasi: 380.800.000.000,00 + 600.000.000,00 = 381.400.000.000,00.

Bahan (K-24..K-27): pakai 506,24; target = pakai bulan berikut 610,7 × 20 ÷ 28 = 436,2143; beli = 506,24 + 436,2143 − 326,6065 = 615,8478 × 250.000 = 153.961.958,53; rata-rata = (81.651.612,90 + 153.961.958,53) ÷ (326,6065 + 615,8478) = 250.000,00; pakai Rp 126.560.000,00; saldo 109.053.571,43.

### E5: pool, upah langsung, beban pokok (K-28..K-37)
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Ke zona ritel | Ke zona perkantoran |
|---|---|---|---|---|---|---|
| SDM tidak langsung | 132.098.257,20 | 26.419.651,44 | 105.678.605,76 | 103.273.422,11 | 71.870.217,08 | 57.822.856,47 |
| staf operasi | 150.353.448,00 | 0,00 | 150.353.448,00 | 146.931.490,91 | 81.422.992,44 | 65.508.498,47 |
| penyusutan aset operasi | 69.543.171,74 | 0,00 | 69.543.171,74 | 67.960.409,57 | 36.573.605,94 | 31.386.803,64 |
| listrik fasilitas | 906.310.800,00 | 453.155.400,00 | 453.155.400,00 | 442.841.846,47 | 482.190.298,98 | 413.806.947,49 |
| air dan utilitas | 151.051.800,00 | 60.420.720,00 | 90.631.080,00 | 88.568.369,29 | 71.880.700,98 | 77.108.388,32 |
| pemeliharaan peralatan | 251.753.000,00 | 75.525.900,00 | 176.227.100,00 | 172.216.273,63 | 133.325.044,52 | 114.417.129,11 |
| pemeliharaan bangunan | 201.402.400,00 | 0,00 | 201.402.400,00 | 196.818.598,43 | 87.691.454,75 | 109.127.143,68 |
| kebersihan dan keamanan | 453.155.400,00 | 45.315.540,00 | 407.839.860,00 | 398.557.661,82 | 197.765.287,94 | 246.107.913,88 |
| keselamatan dan mutu | 60.420.720,00 | 0,00 | 60.420.720,00 | 59.045.579,53 | 28.486.902,40 | 30.558.677,12 |
| asuransi operasi | 120.841.440,00 | 0,00 | 120.841.440,00 | 118.091.159,06 | 63.551.993,62 | 54.539.165,44 |

Bagian mengikuti kegiatan: listrik 115.266.621,57, air 32.143.823,04, pemeliharaan alat 28.816.655,39. Beban kapasitas menganggur = Σ(tetap − terserap) = 41.788.414,67.

| Zona | Bahan | Upah langsung = LANGSUNG × 35% × porsi jam orang | Energi | Overhead alokasi | Overhead kegiatan | Beban pokok zona |
|---|---|---|---|---|---|---|
| ruang sewa ritel | 77.000.000,00 | 188.199.161,44 | 248.127.756,80 | 1.254.758.498,65 | 93.047.908,80 | 1.861.133.325,69 |
| ruang sewa perkantoran | 49.560.000,00 | 151.414.779,89 | 186.321.388,29 | 1.200.383.523,62 | 83.179.191,20 | 1.670.858.883,00 |

Beban pokok E5 = 1.861.133.325,69 + 1.670.858.883,00 + 41.788.414,67 = 3.573.780.623,37. Overhead tunai E5 (pool 4–10 + kegiatan + energi) = 2.755.611.805,09.

### E11: arus unit, uang muka, akresi (K-111..K-114)
| Pasangan | Harga unit | Terjual pra-serah | PPJB pra-serah | Siap serah | Serah = min(...) | Batal | Stok terjual akhir | Kum. terjual | UM diterima | UM dilepas serah / batal | UM akhir | Akresi | Akresi dilepas serah / batal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tahap awal × subsidi | 162.000.000 | 49 | 43 | 44 | min(10; 49; 43; 44) = 10 | 0 | 39 | 213 | 18.960.000,00 | 24.900.351,86 / 0,00 | 97.111.372,27 | 0,00 | 0,00 / 0,00 |
| tahap awal × komersial | 665.000.000 | 37 | 33 | 43 | min(6; 36; 32; 43) = 6 | 1 | 30 | 129 | 354.250.000,00 | 544.875.741,60 / 90.812.623,60 | 2.724.378.707,98 | 0,00 | 0,00 / 0,00 |
| tahap lanjutan × subsidi | 162.000.000 | 57 | 21 | 0 | min(0; 57; 21; 0) = 0 | 0 | 57 | 57 | 15.100.000,00 | 0,00 / 0,00 | 91.020.000,00 | 151.840,00 | 0,00 / 0,00 |
| tahap lanjutan × komersial | 714.000.000 | 79 | 38 | 0 | min(0; 79; 38; 0) = 0 | 0 | 79 | 79 | 446.200.000,00 | 0,00 / 0,00 | 2.554.604.166,67 | 4.216.808,33 | 0,00 / 0,00 |
| kawasan × apartemen | 810.000.000 | 209 | 188 | 0 | min(0; 209; 188; 0) = 0 | 0 | 209 | 209 | 1.672.000.000,00 | 0,00 / 0,00 | 43.667.145.631,07 | 139.983.818,77 | 0,00 / 0,00 |
| kawasan × ruko | 1.800.000.000 | 26 | 24 | 0 | min(0; 26; 24; 0) = 0 | 0 | 26 | 26 | 690.000.000,00 | 0,00 / 0,00 | 14.315.000.000,00 | 45.416.666,67 | 0,00 / 0,00 |

Porsi serah = serah ÷ terjual pra-serah; porsi batal = batal ÷ terjual pra-serah. UM diterima = dipesan × tanda jadi + PPJB × DP + stok PPJB awal × cicilan. Akresi = UM awal × porsi UM jauh × 8% ÷ 12.

### E11: tanah, kontraktor, pengembangan (K-125..K-127)
| Proyek | Tanah cadangan: awal + perolehan − pindah | Biaya rata-rata/m² | UM lahan akhir | Tagihan bangunan | Tagihan prasarana | Retensi: awal + tahan − bayar | UM kontraktor dipotong / akhir | Utang kontraktor | Pengembangan: awal + masuk + prasarana − ke RE | Luas ke RE (m²) |
|---|---|---|---|---|---|---|---|---|---|---|
| tahap awal | 0,00 + 0,00 − 0,00 = 0,00 | 0,00 | 0,00 | 1.200.000.000,00 | 250.000.000,00 | 3.427.500.000,00 + 72.500.000,00 − 171.375.000,00 = 3.328.625.000,00 | 0,00 / 0,00 | 1.612.607.142,86 | 2.470.800.000,00 + 0,00 + 250.000.000,00 − 0,00 = 2.720.800.000,00 | 0 |
| tahap lanjutan | 16.500.000.000,00 + 19.400.000.000,00 − 0,00 = 35.900.000.000,00 | 854.761,90 | 0,00 | 1.200.000.000,00 | 600.000.000,00 | 560.000.000,00 + 90.000.000,00 − 28.000.000,00 = 622.000.000,00 | 180.000.000,00 / 2.460.000.000,00 | 1.809.000.000,00 | 9.159.384.615,38 + 0,00 + 600.000.000,00 − 0,00 = 9.759.384.615,38 | 0 |
| kawasan | 0,00 + 0,00 − 0,00 = 0,00 | 0,00 | 0,00 | 4.800.000.000,00 | 0,00 | 5.410.000.000,00 + 240.000.000,00 − 270.500.000,00 = 5.379.500.000,00 | 480.000.000,00 / 2.960.000.000,00 | 4.824.000.000,00 | 0,00 + 0,00 + 0,00 − 0,00 = 0,00 | 0 |

Utang kontraktor = ((bangunan + prasarana) × (1 + 11% × 80%) − retensi ditahan − UM dipotong) × hari utang ÷ hari kalender. Nilai ke RE = luas ke RE × (saldo awal + masuk + prasarana) ÷ (luas awal + luas masuk).

### E11: overhead proyek (K-138, K-139)
| Pool | Nilai | Variabel | Tetap | Terserap | tahap awal | tahap lanjutan | kawasan |
|---|---|---|---|---|---|---|---|
| SDM langsung proyek | 630.711.605,33 | 378.426.963,20 | 252.284.642,13 | 194.947.223,47 | 182.264.642,12 | 132.901.301,55 | 258.208.243,00 |
| SDM tidak langsung proyek | 245.325.334,80 | 0,00 | 245.325.334,80 | 189.569.576,89 | 60.260.527,75 | 43.939.968,15 | 85.369.080,98 |
| staf proyek | 279.227.832,00 | 0,00 | 279.227.832,00 | 215.766.961,09 | 68.588.173,06 | 50.012.209,52 | 97.166.578,50 |
| penyusutan alat dan fasilitas proyek | 129.151.604,67 | 0,00 | 129.151.604,67 | 99.798.967,24 | 19.959.793,45 | 31.935.669,52 | 47.903.504,28 |
| perizinan dan legalitas | 151.051.800,00 | 75.525.900,00 | 75.525.900,00 | 58.360.922,73 | 133.886.822,73 | 0,00 | 0,00 |
| keamanan dan kebersihan lokasi | 251.753.000,00 | 50.350.600,00 | 201.402.400,00 | 155.629.127,27 | 96.931.636,36 | 72.698.727,27 | 36.349.363,64 |
| asuransi pekerjaan konstruksi | 120.841.440,00 | 0,00 | 120.841.440,00 | 93.377.476,36 | 43.942.341,82 | 32.956.756,36 | 16.478.378,18 |
| pemeliharaan lokasi dan fasilitas sementara | 100.701.200,00 | 30.210.360,00 | 70.490.840,00 | 54.470.194,55 | 39.849.672,73 | 29.887.254,55 | 14.943.627,27 |

Faktor serap = min(1; 85.000 ÷ 110.000) = 0,77272727; overhead tidak terserap = 312.329.544,00. Overhead dikapitalisasi: tahap awal 645.683.610,02; tahap lanjutan 394.331.886,92; kawasan 556.418.775,86.

### E11: kapitalisasi bunga (K-132)
Bunga pinjaman = 1.233.333.333,33 + 0,00 = 1.233.333.333,33; saldo pinjaman awal 148.000.000.000,00; suku efektif = 0,0083333333.

| Proyek | (Pengembangan awal + RE awal) | Aktif | 1 − sepanjang × porsi terjual | Dasar | Bunga potensial | Dikapitalisasi |
|---|---|---|---|---|---|---|
| tahap awal | 2.470.800.000,00 + 32.752.962.678,42 | 100% | 1 | 35.223.762.678,42 | 293.531.355,65 | 293.531.355,65 |
| tahap lanjutan | 9.159.384.615,38 + 9.262.069.801,79 | 50% | 1 | 9.210.727.208,59 | 76.756.060,07 | 76.756.060,07 |
| kawasan | 0,00 + 62.631.422.811,22 | 100% | 0,34722222 | 21.747.021.809,45 | 181.225.181,75 | 181.225.181,75 |

Dikapitalisasi total = min(551.512.597,47; 1.233.333.333,33) = 551.512.597,47.

### E11: biaya per unit (K-130)
| Proyek | Biaya dikapitalisasi bulan ini | Terkumpul akhir | Sisa biaya | Estimasi total | Nilai jual rencana | Biaya per unit |
|---|---|---|---|---|---|---|
| tahap awal | 2.389.214.965,67 | 101.418.634.669,95 | 4.862.000.000,00 | 106.280.634.669,95 | 145.280.000.000,00 | subsidi 118.512.271,59; komersial 486.485.559,30 |
| tahap lanjutan | 2.271.087.946,99 | 42.092.542.364,17 | 78.932.000.000,00 | 121.024.542.364,17 | 171.960.000.000,00 | subsidi 114.014.746,82; komersial 502.509.439,68 |
| kawasan | 5.537.643.957,60 | 154.853.305.838,56 | 60.980.000.000,00 | 215.833.305.838,56 | 331.200.000.000,00 | apartemen 527.853.193,63; ruko 1.173.007.096,95 |

Biaya per unit = estimasi total × (unit rencana × harga unit) ÷ Σ nilai jual rencana ÷ unit rencana. Biaya dikapitalisasi = tanah masuk pengembangan + bangunan + prasarana + bunga + overhead.

### E11: pendapatan, beban pokok, KPR, posisi kontrak (K-115..K-121, K-131, K-133..K-137)
| Pasangan | Pendapatan saat serah | Sepanjang waktu (kum. akhir − awal) | Pendapatan properti | Beban pokok | Plafon KPR | Tagihan sisa | Kas diterima | Posisi kontrak awal → akhir | Refund akhir | Uang hangus | Iuran | Cadangan NRV | Garansi | Komisi timbul / amortisasi | PPh final beban / setor |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tahap awal × subsidi | 1.620.000.000,00 | 0,00 − 0,00 = 0,00 | 1.620.000.000,00 | 1.185.122.715,90 | 1.539.000.000,00 | 56.099.648,14 | 1.730.017.775,86 | -103.051.724,14 → -97.111.372,27 | 1.078.448,28 | 0,00 | 17.400.000,00 | 0,00 | 15.000.000,00 | 9.720.000,00 / 16.200.000,00 | 16.200.000,00 / 17.300.177,76 |
| tahap awal × komersial | 3.990.000.000,00 | 0,00 − 0,00 = 0,00 | 3.990.000.000,00 | 2.918.913.355,82 | 3.192.000.000,00 | 253.124.258,40 | 4.072.457.073,17 | -3.005.817.073,17 → -2.724.378.707,98 | 76.068.836,52 | 27.243.787,08 | 29.700.000,00 | 325.398.915,12 | 24.000.000,00 | 66.500.000,00 / 116.375.000,00 | 102.020.315,59 / 101.811.426,83 |
| tahap lanjutan × subsidi | 0,00 | 0,00 − 0,00 = 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 15.100.000,00 | -76.032.400,00 → -91.284.240,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 11.340.000,00 / 0,00 | 0,00 / 151.000,00 |
| tahap lanjutan × komersial | 0,00 | 0,00 − 0,00 = 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 446.200.000,00 | -2.126.435.208,33 → -2.576.852.016,67 | 10.393.541,67 | 0,00 | 0,00 | 0,00 | 0,00 | 142.800.000,00 / 0,00 | 0,00 / 11.155.000,00 |
| kawasan × apartemen | 0,00 | 111.355.200.000,00 − 104.796.000.000,00 = 6.559.200.000,00 | 6.559.200.000,00 | 4.365.452.161,34 | 0,00 | 0,00 | 1.672.000.000,00 | 61.472.334.951,46 → 66.219.551.132,69 | 71.699.029,13 | 0,00 | 0,00 | 0,00 | 0,00 | 97.200.000,00 / 0,00 | 163.980.000,00 / 41.800.000,00 |
| kawasan × ruko | 0,00 | 30.784.000.000,00 − 28.400.000.000,00 = 2.384.000.000,00 | 2.384.000.000,00 | 1.578.247.854,82 | 0,00 | 0,00 | 690.000.000,00 | 14.381.800.000,00 → 16.030.383.333,33 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 54.000.000,00 / 0,00 | 59.600.000,00 / 17.250.000,00 |

Pendapatan sepanjang waktu kumulatif = porsi × % selesai × kum. terjual × harga unit bulan ini; % selesai: tahap awal 81.000.000.000,00 ÷ 85.000.000.000,00 = 95,2941%; tahap lanjutan 13.800.000.000,00 ÷ 150.000.000.000,00 = 9,2%; kawasan 118.400.000.000,00 ÷ 180.000.000.000,00 = 65,7778%. Tagihan sisa = serah × harga − UM dilepas serah − plafon; kas diterima = UM diterima + KPR cair + dana ditahan dilepas + tagihan sisa bulan lalu. Posisi kontrak akhir = awal + pendapatan − UM diterima − akresi − plafon − tagihan sisa + UM batal + akresi batal.

| Proyek | RE neto: awal + tanah ke RE + bangunan + bunga + overhead − beban pokok | Persediaan RE | Taksiran biaya | Provisi garansi |
|---|---|---|---|---|
| tahap awal | 32.752.962.678,42 + 0,00 + 1.200.000.000,00 + 293.531.355,65 + 645.683.610,02 − 4.104.036.071,71 = 30.788.141.572,38 | 30.788.141.572,38 | 0,00 | 901.600.000,00 |
| tahap lanjutan | 9.262.069.801,79 + 0,00 + 1.200.000.000,00 + 76.756.060,07 + 394.331.886,92 − 0,00 = 10.933.157.748,78 | 10.933.157.748,78 | 0,00 | 0,00 |
| kawasan | 62.631.422.811,22 + 0,00 + 4.800.000.000,00 + 181.225.181,75 + 556.418.775,86 − 5.943.700.016,16 = 62.225.366.752,67 | 62.225.366.752,67 | 0,00 | 0,00 |

| Kelas | Pendapatan | Dasar tagihan | Dasar PPN keluaran | Unit diserahkan | Pendapatan internal |
|---|---|---|---|---|---|
| penjualan rumah tapak | 5.610.000.000,00 | 309.223.906,54 | 6.263.774.849,03 | 16 | 0,00 |
| penjualan apartemen dan ruko | 8.943.200.000,00 | 0,00 | 2.243.900.000,00 | 0 | 447.160.000,00 |

Beban pokok E11 (K-140) = properti 10.047.736.087,87 + garansi 39.000.000,00 + NRV 112.864.701,76 + tidak terserap 312.329.544,00 + kawasan 235.000.000,00 = 10.746.930.333,64. Koreksi fiskal (K-137) = -4.144.119.778,36. Akresi 189.769.133,77; amortisasi komisi 132.575.000,00; uang hangus 27.243.787,08; iuran 47.100.000,00.

### Laba rugi (K-100)
- Pendapatan = E11 14.553.200.000,00 + E5 6.361.966.666,67 + iuran 47.100.000,00 − internal 447.160.000,00 = **20.515.106.666,67**
- Beban pokok = E11 10.746.930.333,64 + E5 3.573.780.623,37 − internal 447.160.000,00 = **13.873.550.957,00**; laba kotor 6.641.555.709,67
- Beban penjualan = komisi 36.538.666,67 + promosi 302.103.600,00 + listing 0,00 + SDM JUAL 396.644.800,00 + penyusutan JUAL 86.458.333,33 + kerugian piutang (47.604.582,54 − 46.626.892,77) 977.689,77 + amortisasi komisi E11 132.575.000,00 + khusus E5 35.000.000,00 = **990.298.089,77**
- Beban umum = beban tunai 332.313.960,00 + SDM UMUM 660.359.560,00 + penyusutan UMUM 18.750.000,00 + imbalan 30.000.000,00 + amortisasi dibayar di muka 60.000.000,00 + biaya bersama 25.000.000,00 = **1.126.423.520,00**
- Lain-lain = laba pelepasan 0,00 + input 0,00 − provisi 120.000.000,00 + uang hangus 27.243.787,08 + jaminan dipotong 40.000.000,00 = **-52.756.212,92**
- Laba usaha **4.472.077.886,97**; penyusutan total 303.903.109,75; EBITDA 4.775.980.996,72
- Beban keuangan = bunga pinjaman 1.233.333.333,33 + bunga sewa 0,00 + akresi 189.769.133,77 − bunga dikapitalisasi 551.512.597,47 − pendapatan bunga 30.000.000,00 = **841.589.869,63**
- Laba sebelum pajak **3.630.488.017,34**
- PPh tahun berjalan = max(0; LSP kum + koreksi kum + koreksi fiskal E11 kum = -2.740.704,69) × 22% = 0,00; beban bulan ini -103.596.032,39; tangguhan = 60.000.000,00 − 62.000.000,00 = -2.000.000,00; PPh final 341.800.315,59
- Laba bersih **3.394.283.734,14**; OCI 0,00; laba komprehensif 3.394.283.734,14

### Pajak tidak langsung dan saldo pajak (K-80..K-86)
- PPN keluaran = (Σ dasar kelas × porsi kena [penjualan rumah tapak 3.758.264.909,42; penjualan apartemen dan ruko 2.243.900.000,00; sewa ritel 2.653.866.666,67; sewa perkantoran 2.608.980.000,00] + iuran 47.100.000,00) × 11% = 1.244.332.273,37
- Dasar non-bahan = beban umum tunai 332.313.960,00 + overhead tunai E5 2.755.611.805,09 + overhead tunai E11 859.347.440,00 + promosi 302.103.600,00 + listing 0,00 + khusus E5 35.000.000,00 = 4.284.376.805,09
- PPN masukan = (bahan 153.961.958,53 − internal 447.160.000,00 + non-bahan 4.284.376.805,09 + belanja modal 1.500.000.000,00 + tagihan kontraktor 8.050.000.000,00 + properti investasi 600.000.000,00) × 11% × 80% = 1.244.423.731,20
- Saldo PPN = 425.696.326,62 + 1.244.332.273,37 − 1.244.423.731,20 − setor 425.696.326,62 = -91.457,83
- Utang PPh = 253.596.032,39 + -103.596.032,39 − PPh 25 150.000.000,00 − PPh 29 0,00 = 0,00
- Saldo PPh final = 442.072.320,57 + 341.800.315,59 − setor 189.467.604,59 = 594.405.031,58

### Modal kerja (K-90..K-96)
| Kelas | Dasar tagihan | Piutang = dasar × (1 + porsi kena × 11%) × DSO ÷ hari | Cadangan |
|---|---|---|---|
| penjualan rumah tapak | 309.223.906,54 | 353.177.876,11 | 706.355,75 |
| penjualan apartemen dan ruko | 0,00 | 0,00 | 0,00 |
| sewa ritel | 2.653.866.666,67 | 2.104.137.142,86 | 21.041.371,43 |
| sewa perkantoran | 2.608.980.000,00 | 2.585.685.535,71 | 25.856.855,36 |

Utang bahan = (153.961.958,53 − 447.160.000,00) × 1,088 × 30 ÷ 28 = -341.785.145,49; utang lain = 4.284.376.805,09 × 1,088 × 30 ÷ 28 = 4.994.359.247,07; akrual = (332.313.960,00 + 3.614.959.245,09) × 6 ÷ 28 = 845.844.258,23; imbalan kerja 3.540.000.000,00; provisi 320.000.000,00.

Persediaan = bahan 109.053.571,43 + E11 (tanah cadangan + pengembangan + RE − NRV) 152.001.451.774,10 = 152.110.505.345,53. Aset operasi lain E11 100.462.284.966,02; E5 3.168.493.809,52. Liabilitas operasi lain E11 24.126.198.335,36; E5 20.760.000.000,00.
**Aset modal kerja 261.336.680.093,22**; **liabilitas modal kerja 57.570.237.602,64** (utang PPh dan saldo PPN bertanda di dalamnya).

### Arus kas dan neraca (K-102, K-103)
- Operasi = laba bersih 3.394.283.734,14 + penyusutan 303.903.109,75 + tangguhan -2.000.000,00 − laba pelepasan 0,00 − kenaikan aset MK (261.336.680.093,22 − 239.911.538.683,19) + kenaikan liabilitas MK (57.570.237.602,64 − 60.373.678.829,88) − pengukuran kembali 0,00 = **-20.532.395.793,38**
- Investasi = hasil jual 0,00 − belanja modal 1.500.000.000,00 − properti investasi 600.000.000,00 = **-2.100.000.000,00**
- Pendanaan sebelum rekening koran = − angsuran 2.000.000.000,00 − pokok sewa 30.000.000,00 = **-2.030.000.000,00**; kas sebelum rekening koran 11.270.728.752,42 (minimum 10.000.000.000,00) → rekening koran 0,00; pendanaan **-2.030.000.000,00**
- Kas akhir = 35.933.124.545,80 + -24.662.395.793,38 = **11.270.728.752,42**
- Jumlah aset = kas + aset MK + aset tetap neto 12.620.833.333,33 + AdP 4.000.000.000,00 + hak guna 616.854.857,49 + properti investasi 381.400.000.000,00 + pajak tangguhan 62.000.000,00 = **671.307.097.036,46**
- Jumlah liabilitas = liabilitas MK + pinjaman 146.000.000.000,00 + liabilitas sewa 613.674.633,91 = **204.183.912.236,55**
- Ekuitas = modal 300.000.000.000,00 + saldo laba 167.123.184.799,91 + OCI 0,00 = **467.123.184.799,91**; selisih aset − liabilitas − ekuitas = 0,00

## 5. Maret 2027 (hari 31, indeks inflasi 1,01204706, indeks upah 1,04)

### SDM (K-51..K-58)
| Kelompok | Dasar upah | Gaji (× (1+lembur)) | THR | Bonus | BPJS | Biaya SDM | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 8.840.000 | 777.920.000,00 | 58.933.333,33 | 58.933.333,33 | 74.538.880,00 | 970.325.546,67 | 100.376.774,19 | 28.853.760,00 | 0,00 |
| TIDAK_LANGSUNG | 6.344.000 | 299.754.000,00 | 23.790.000,00 | 23.790.000,00 | 30.089.592,00 | 377.423.592,00 | 38.677.935,48 | 11.647.584,00 | 0,00 |
| STAF_PABRIK | 17.160.000 | 343.200.000,00 | 28.600.000,00 | 28.600.000,00 | 29.181.280,00 | 429.581.280,00 | 44.283.870,97 | 11.295.979,35 | 0,00 |
| JUAL | 10.400.000 | 312.000.000,00 | 26.000.000,00 | 26.000.000,00 | 32.644.800,00 | 396.644.800,00 | 40.258.064,52 | 12.636.696,77 | 0,00 |
| UMUM | 14.040.000 | 491.400.000,00 | 40.950.000,00 | 81.900.000,00 | 46.109.560,00 | 660.359.560,00 | 63.406.451,61 | 17.848.861,94 | 0,00 |

Penyusutan PABRIK (aset + hak guna) = 240.361.443,08; dibagi E11 65% dan E5 35% (K-142).

### E5: volume, pendapatan, saldo per kelas
| Zona | Kapasitas = luas tersedia × hari jual | Terjual = terisi × hari kalender | Jam orang | Jam alat |
|---|---|---|---|---|
| ruang sewa ritel | 14.000 × 31 = 434.000 | 378.200 | 756,40 | 3.782,00 |
| ruang sewa perkantoran | 16.800 × 30 = 504.000 | 387.500 | 581,25 | 3.100,00 |

Okupansi total = 765.700 ÷ 938.000 = 81,6311%; faktor serap = min(1; okupansi ÷ 77%) = 1.

| Kelas | Sewa kotor = m²-hari × tarif/hari | Potongan | Layanan (SC + parkir) | Amortisasi insentif | Pendapatan neto | Selisih garis lurus | Sewa di muka diperhitungkan | Sewa di muka diterima | Dasar tagihan = neto − diperhitungkan − selisih | Dasar PPN = dasar tagihan + diterima | Aset kontrak sewa |
|---|---|---|---|---|---|---|---|---|---|---|---|
| sewa ritel | 378.200 × 8.387,0968 = 3.172.000.000,00 | 158.600.000,00 | 1.134.600.000,00 + 56.730.000,00 | 33.333.333,33 | 4.171.396.666,67 | 0,00 | 1.000.000.000,00 | 0,00 | 3.171.396.666,67 | 3.171.396.666,67 | 291.619.354,84 |
| sewa perkantoran | 387.500 × 5.322,5806 = 2.062.500.000,00 | 165.000.000,00 | 1.046.250.000,00 + 29.062.500,00 | 0,00 | 2.972.812.500,00 | 116.250.000,00 | 1.000.000.000,00 | 3.000.000.000,00 | 1.856.562.500,00 | 4.856.562.500,00 | 0,00 |

| Kelas | Sewa di muka awal → akhir | Uang jaminan awal → akhir | Insentif awal → akhir | Aset garis lurus awal → akhir |
|---|---|---|---|---|
| sewa ritel | 6.000.000.000,00 → 5.000.000.000,00 | 8.610.000.000,00 → 9.060.000.000,00 | 1.166.666.666,67 → 1.133.333.333,33 | 0,00 → 0,00 |
| sewa perkantoran | 600.000.000,00 → 2.600.000.000,00 | 5.550.000.000,00 → 5.800.000.000,00 | 0,00 → 0,00 | 1.710.720.000,00 → 1.826.970.000,00 |

Properti investasi: 381.400.000.000,00 + 900.000.000,00 = 382.300.000.000,00.

Bahan (K-24..K-27): pakai 610,7; target = pakai bulan berikut 610,7 × 20 ÷ 31 = 394; beli = 610,7 + 394 − 436,2143 = 568,4857 × 260.000 = 147.806.285,71; rata-rata = (109.053.571,43 + 147.806.285,71) ÷ (436,2143 + 568,4857) = 255.658,26; pakai Rp 156.130.501,40; saldo 100.729.355,74.

### E5: pool, upah langsung, beban pokok (K-28..K-37)
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Ke zona ritel | Ke zona perkantoran |
|---|---|---|---|---|---|---|
| SDM tidak langsung | 132.098.257,20 | 26.419.651,44 | 105.678.605,76 | 105.678.605,76 | 74.697.508,13 | 57.400.749,07 |
| staf operasi | 150.353.448,00 | 0,00 | 150.353.448,00 | 150.353.448,00 | 85.020.257,97 | 65.333.190,03 |
| penyusutan aset operasi | 84.126.505,08 | 0,00 | 84.126.505,08 | 84.126.505,08 | 46.231.682,97 | 37.894.822,11 |
| listrik fasilitas | 910.842.354,00 | 455.421.177,00 | 455.421.177,00 | 455.421.177,00 | 500.553.005,35 | 410.289.348,65 |
| air dan utilitas | 151.807.059,00 | 60.722.823,60 | 91.084.235,40 | 91.084.235,40 | 74.981.624,28 | 76.825.434,72 |
| pemeliharaan peralatan | 253.011.765,00 | 75.903.529,50 | 177.108.235,50 | 177.108.235,50 | 139.042.501,49 | 113.969.263,51 |
| pemeliharaan bangunan | 202.409.412,00 | 0,00 | 202.409.412,00 | 202.409.412,00 | 92.004.278,18 | 110.405.133,82 |
| kebersihan dan keamanan | 455.421.177,00 | 45.542.117,70 | 409.879.059,30 | 409.879.059,30 | 207.009.625,91 | 248.411.551,09 |
| keselamatan dan mutu | 60.722.823,60 | 0,00 | 60.722.823,60 | 60.722.823,60 | 29.992.649,71 | 30.730.173,89 |
| asuransi operasi | 121.445.647,20 | 0,00 | 121.445.647,20 | 121.445.647,20 | 66.740.400,71 | 54.705.246,49 |

Bagian mengikuti kegiatan: listrik 139.298.157,34, air 38.746.221,69, pemeliharaan alat 34.824.539,33. Beban kapasitas menganggur = Σ(tetap − terserap) = 0,00.

| Zona | Bahan | Upah langsung = LANGSUNG × 35% × porsi jam orang | Energi | Overhead alokasi | Overhead kegiatan | Beban pokok zona |
|---|---|---|---|---|---|---|
| ruang sewa ritel | 96.689.955,18 | 192.041.255,35 | 306.204.958,47 | 1.316.273.534,70 | 114.826.859,43 | 2.026.036.563,14 |
| ruang sewa perkantoran | 59.440.546,22 | 147.572.685,98 | 219.614.212,02 | 1.205.964.913,38 | 98.042.058,94 | 1.730.634.416,53 |

Beban pokok E5 = 2.026.036.563,14 + 1.730.634.416,53 + 0,00 = 3.756.670.979,67. Overhead tunai E5 (pool 4–10 + kegiatan + energi) = 2.894.348.326,66.

### E11: arus unit, uang muka, akresi (K-111..K-114)
| Pasangan | Harga unit | Terjual pra-serah | PPJB pra-serah | Siap serah | Serah = min(...) | Batal | Stok terjual akhir | Kum. terjual | UM diterima | UM dilepas serah / batal | UM akhir | Akresi | Akresi dilepas serah / batal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tahap awal × subsidi | 162.000.000 | 49 | 45 | 46 | min(16; 48; 44; 46) = 16 | 1 | 32 | 222 | 29.440.000,00 | 41.322.897,07 / 2.582.681,07 | 82.645.794,14 | 0,00 | 0,00 / 0,00 |
| tahap awal × komersial | 665.000.000 | 37 | 34 | 45 | min(9; 37; 34; 45) = 9 | 0 | 28 | 136 | 457.000.000,00 | 773.848.874,91 / 0,00 | 2.407.529.833,06 | 0,00 | 0,00 / 0,00 |
| tahap lanjutan × subsidi | 162.000.000 | 69 | 29 | 0 | min(0; 69; 29; 0) = 0 | 0 | 69 | 69 | 24.960.000,00 | 0,00 / 0,00 | 115.980.000,00 | 182.040,00 | 0,00 / 0,00 |
| tahap lanjutan × komersial | 735.000.000 | 94 | 48 | 0 | min(0; 93; 47; 0) = 0 | 1 | 93 | 93 | 660.000.000,00 | 0,00 / 34.197.916,67 | 3.180.406.250,00 | 5.109.208,33 | 0,00 / 291.032,54 |
| kawasan × apartemen | 810.000.000 | 217 | 195 | 0 | min(0; 217; 195; 0) = 0 | 0 | 217 | 217 | 1.864.000.000,00 | 0,00 / 0,00 | 45.531.145.631,07 | 145.557.152,10 | 0,00 / 0,00 |
| kawasan × ruko | 1.800.000.000 | 28 | 25 | 0 | min(0; 28; 25; 0) = 0 | 0 | 28 | 28 | 740.000.000,00 | 0,00 / 0,00 | 15.055.000.000,00 | 47.716.666,67 | 0,00 / 0,00 |

Porsi serah = serah ÷ terjual pra-serah; porsi batal = batal ÷ terjual pra-serah. UM diterima = dipesan × tanda jadi + PPJB × DP + stok PPJB awal × cicilan. Akresi = UM awal × porsi UM jauh × 8% ÷ 12.

### E11: tanah, kontraktor, pengembangan (K-125..K-127)
| Proyek | Tanah cadangan: awal + perolehan − pindah | Biaya rata-rata/m² | UM lahan akhir | Tagihan bangunan | Tagihan prasarana | Retensi: awal + tahan − bayar | UM kontraktor dipotong / akhir | Utang kontraktor | Pengembangan: awal + masuk + prasarana − ke RE | Luas ke RE (m²) |
|---|---|---|---|---|---|---|---|---|---|---|
| tahap awal | 0,00 + 0,00 − 0,00 = 0,00 | 0,00 | 0,00 | 1.800.000.000,00 | 250.000.000,00 | 3.328.625.000,00 + 102.500.000,00 − 166.431.250,00 = 3.264.693.750,00 | 0,00 / 0,00 | 2.059.258.064,52 | 2.720.800.000,00 + 0,00 + 250.000.000,00 − 1.092.708.045,98 = 1.878.091.954,02 | 768 |
| tahap lanjutan | 35.900.000.000,00 + 0,00 − 5.128.571.428,57 = 30.771.428.571,43 | 854.761,90 | 0,00 | 3.600.000.000,00 | 1.500.000.000,00 | 622.000.000,00 + 255.000.000,00 − 31.100.000,00 = 845.900.000,00 | 510.000.000,00 / 1.950.000.000,00 | 4.629.483.870,97 | 9.759.384.615,38 + 5.128.571.428,57 + 1.500.000.000,00 − 3.369.097.562,34 = 13.018.858.481,62 | 3240 |
| kawasan | 0,00 + 0,00 − 0,00 = 0,00 | 0,00 | 0,00 | 6.400.000.000,00 | 0,00 | 5.379.500.000,00 + 320.000.000,00 − 268.975.000,00 = 5.430.525.000,00 | 640.000.000,00 / 2.320.000.000,00 | 5.809.548.387,10 | 0,00 + 0,00 + 0,00 − 0,00 = 0,00 | 0 |

Utang kontraktor = ((bangunan + prasarana) × (1 + 11% × 80%) − retensi ditahan − UM dipotong) × hari utang ÷ hari kalender. Nilai ke RE = luas ke RE × (saldo awal + masuk + prasarana) ÷ (luas awal + luas masuk).

### E11: overhead proyek (K-138, K-139)
| Pool | Nilai | Variabel | Tetap | Terserap | tahap awal | tahap lanjutan | kawasan |
|---|---|---|---|---|---|---|---|
| SDM langsung proyek | 630.711.605,33 | 378.426.963,20 | 252.284.642,13 | 252.284.642,13 | 168.639.466,67 | 219.231.306,67 | 242.840.832,00 |
| SDM tidak langsung proyek | 245.325.334,80 | 0,00 | 245.325.334,80 | 245.325.334,80 | 65.595.009,30 | 85.273.512,10 | 94.456.813,40 |
| staf proyek | 279.227.832,00 | 0,00 | 279.227.832,00 | 279.227.832,00 | 74.659.848,13 | 97.057.802,57 | 107.510.181,30 |
| penyusutan alat dan fasilitas proyek | 156.234.938,00 | 0,00 | 156.234.938,00 | 156.234.938,00 | 22.666.208,62 | 80.950.745,08 | 52.617.984,30 |
| perizinan dan legalitas | 151.807.059,00 | 75.903.529,50 | 75.903.529,50 | 75.903.529,50 | 67.469.804,00 | 84.337.255,00 | 0,00 |
| keamanan dan kebersihan lokasi | 253.011.765,00 | 50.602.353,00 | 202.409.412,00 | 202.409.412,00 | 81.478.365,00 | 139.370.887,50 | 32.162.512,50 |
| asuransi pekerjaan konstruksi | 121.445.647,20 | 0,00 | 121.445.647,20 | 121.445.647,20 | 39.109.615,20 | 66.898.026,00 | 15.438.006,00 |
| pemeliharaan lokasi dan fasilitas sementara | 101.204.706,00 | 30.361.411,80 | 70.843.294,20 | 70.843.294,20 | 32.591.346,00 | 55.748.355,00 | 12.865.005,00 |

Faktor serap = min(1; 118.000 ÷ 110.000) = 1; overhead tidak terserap = 0,00. Overhead dikapitalisasi: tahap awal 552.209.662,92; tahap lanjutan 828.867.889,91; kawasan 557.891.334,50.

### E11: kapitalisasi bunga (K-132)
Bunga pinjaman = 1.216.666.666,67 + 0,00 = 1.216.666.666,67; saldo pinjaman awal 146.000.000.000,00; suku efektif = 0,0083333333.

| Proyek | (Pengembangan awal + RE awal) | Aktif | 1 − sepanjang × porsi terjual | Dasar | Bunga potensial | Dikapitalisasi |
|---|---|---|---|---|---|---|
| tahap awal | 2.720.800.000,00 + 30.788.141.572,38 | 100% | 1 | 33.508.941.572,38 | 279.241.179,77 | 279.241.179,77 |
| tahap lanjutan | 9.759.384.615,38 + 10.933.157.748,78 | 100% | 1 | 20.692.542.364,17 | 172.437.853,03 | 172.437.853,03 |
| kawasan | 0,00 + 62.225.366.752,67 | 100% | 0,31944444 | 19.877.547.712,66 | 165.646.230,94 | 165.646.230,94 |

Dikapitalisasi total = min(617.325.263,74; 1.216.666.666,67) = 617.325.263,74.

### E11: biaya per unit (K-130)
| Proyek | Biaya dikapitalisasi bulan ini | Terkumpul akhir | Sisa biaya | Estimasi total | Nilai jual rencana | Biaya per unit |
|---|---|---|---|---|---|---|
| tahap awal | 2.881.450.842,69 | 104.300.085.512,64 | 2.742.000.000,00 | 107.042.085.512,64 | 145.280.000.000,00 | subsidi 119.361.356,37; komersial 489.970.999,90 |
| tahap lanjutan | 11.229.877.171,51 | 53.322.419.535,68 | 68.912.000.000,00 | 122.234.419.535,68 | 176.160.000.000,00 | subsidi 112.409.037,04; komersial 510.003.964,34 |
| kawasan | 7.123.537.565,44 | 161.976.843.404,01 | 54.130.000.000,00 | 216.106.843.404,01 | 331.200.000.000,00 | apartemen 528.522.171,37; ruko 1.174.493.714,15 |

Biaya per unit = estimasi total × (unit rencana × harga unit) ÷ Σ nilai jual rencana ÷ unit rencana. Biaya dikapitalisasi = tanah masuk pengembangan + bangunan + prasarana + bunga + overhead.

### E11: pendapatan, beban pokok, KPR, posisi kontrak (K-115..K-121, K-131, K-133..K-137)
| Pasangan | Pendapatan saat serah | Sepanjang waktu (kum. akhir − awal) | Pendapatan properti | Beban pokok | Plafon KPR | Tagihan sisa | Kas diterima | Posisi kontrak awal → akhir | Refund akhir | Uang hangus | Iuran | Cadangan NRV | Garansi | Komisi timbul / amortisasi | PPh final beban / setor |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tahap awal × subsidi | 2.592.000.000,00 | 0,00 − 0,00 = 0,00 | 2.592.000.000,00 | 1.909.781.701,88 | 2.462.400.000,00 | 88.277.102,93 | 2.580.147.723,14 | -97.111.372,27 → -82.645.794,14 | 2.863.637,10 | 258.268,11 | 19.000.000,00 | 0,00 | 24.000.000,00 | 16.200.000,00 / 27.540.000,00 | 25.945.826,81 / 25.801.477,23 |
| tahap awal × komersial | 5.985.000.000,00 | 0,00 − 0,00 = 0,00 | 5.985.000.000,00 | 4.409.738.999,13 | 4.788.000.000,00 | 423.151.125,09 | 5.500.780.758,40 | -2.724.378.707,98 → -2.407.529.833,06 | 38.034.418,26 | 0,00 | 32.400.000,00 | 399.767.999,22 | 36.000.000,00 | 116.375.000,00 / 149.625.000,00 | 149.625.000,00 / 137.519.518,96 |
| tahap lanjutan × subsidi | 0,00 | 0,00 − 0,00 = 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 24.960.000,00 | -91.284.240,00 → -116.426.280,00 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 19.440.000,00 / 0,00 | 0,00 / 249.600,00 |
| tahap lanjutan × komersial | 0,00 | 0,00 − 0,00 = 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 660.000.000,00 | -2.576.852.016,67 → -3.207.472.275,80 | 29.135.312,50 | 10.550.407,54 | 0,00 | 0,00 | 0,00 | 275.625.000,00 / 17.933.776,60 | 854.947,92 / 16.500.000,00 |
| kawasan × apartemen | 0,00 | 121.867.200.000,00 − 111.355.200.000,00 = 10.512.000.000,00 | 10.512.000.000,00 | 6.951.011.377,33 | 0,00 | 0,00 | 1.864.000.000,00 | 66.219.551.132,69 → 74.721.993.980,58 | 35.849.514,56 | 0,00 | 0,00 | 0,00 | 0,00 | 194.400.000,00 / 0,00 | 262.800.000,00 / 46.600.000,00 |
| kawasan × ruko | 0,00 | 34.944.000.000,00 − 30.784.000.000,00 = 4.160.000.000,00 | 4.160.000.000,00 | 2.739.809.930,48 | 0,00 | 0,00 | 740.000.000,00 | 16.030.383.333,33 → 19.402.666.666,67 | 0,00 | 0,00 | 0,00 | 0,00 | 0,00 | 108.000.000,00 / 0,00 | 104.000.000,00 / 18.500.000,00 |

Pendapatan sepanjang waktu kumulatif = porsi × % selesai × kum. terjual × harga unit bulan ini; % selesai: tahap awal 83.050.000.000,00 ÷ 85.000.000.000,00 = 97,7059%; tahap lanjutan 18.900.000.000,00 ÷ 150.000.000.000,00 = 12,6%; kawasan 124.800.000.000,00 ÷ 180.000.000.000,00 = 69,3333%. Tagihan sisa = serah × harga − UM dilepas serah − plafon; kas diterima = UM diterima + KPR cair + dana ditahan dilepas + tagihan sisa bulan lalu. Posisi kontrak akhir = awal + pendapatan − UM diterima − akresi − plafon − tagihan sisa + UM batal + akresi batal.

| Proyek | RE neto: awal + tanah ke RE + bangunan + bunga + overhead − beban pokok | Persediaan RE | Taksiran biaya | Provisi garansi |
|---|---|---|---|---|
| tahap awal | 30.788.141.572,38 + 1.092.708.045,98 + 1.800.000.000,00 + 279.241.179,77 + 552.209.662,92 − 6.319.520.701,00 = 28.192.779.760,05 | 28.192.779.760,05 | 0,00 | 916.520.000,00 |
| tahap lanjutan | 10.933.157.748,78 + 3.369.097.562,34 + 3.600.000.000,00 + 172.437.853,03 + 828.867.889,91 − 0,00 = 18.903.561.054,06 | 18.903.561.054,06 | 0,00 | 0,00 |
| kawasan | 62.225.366.752,67 + 0,00 + 6.400.000.000,00 + 165.646.230,94 + 557.891.334,50 − 9.690.821.307,81 = 59.658.083.010,30 | 59.658.083.010,30 | 0,00 | 0,00 |

| Kelas | Pendapatan | Dasar tagihan | Dasar PPN keluaran | Unit diserahkan | Pendapatan internal |
|---|---|---|---|---|---|
| penjualan rumah tapak | 8.577.000.000,00 | 511.428.228,02 | 8.765.888.481,54 | 25 | 0,00 |
| penjualan apartemen dan ruko | 14.672.000.000,00 | 0,00 | 2.473.800.000,00 | 0 | 733.600.000,00 |

Beban pokok E11 (K-140) = properti 16.010.342.008,81 + garansi 60.000.000,00 + NRV 74.369.084,10 + tidak terserap 0,00 + kawasan 250.000.000,00 = 16.394.711.092,92. Koreksi fiskal (K-137) = -6.784.994.147,49. Akresi 198.565.067,10; amortisasi komisi 195.098.776,60; uang hangus 10.808.675,64; iuran 51.400.000,00.

### Laba rugi (K-100)
- Pendapatan = E11 23.249.000.000,00 + E5 7.144.209.166,67 + iuran 51.400.000,00 − internal 733.600.000,00 = **29.711.009.166,67**
- Beban pokok = E11 16.394.711.092,92 + E5 3.756.670.979,67 − internal 733.600.000,00 = **19.417.782.072,59**; laba kotor 10.293.227.094,08
- Beban penjualan = komisi 41.713.966,67 + promosi 303.614.118,00 + listing 150.000.000,00 + SDM JUAL 396.644.800,00 + penyusutan JUAL 75.000.000,00 + kerugian piutang (40.385.713,01 − 47.604.582,54) -7.218.869,53 + amortisasi komisi E11 195.098.776,60 + khusus E5 60.000.000,00 = **1.214.852.791,73**
- Beban umum = beban tunai 333.975.529,80 + SDM UMUM 660.359.560,00 + penyusutan UMUM 18.750.000,00 + imbalan 30.000.000,00 + amortisasi dibayar di muka 60.000.000,00 + biaya bersama 25.000.000,00 = **1.128.085.089,80**
- Lain-lain = laba pelepasan 72.916.666,67 + input 25.000.000,00 − provisi 0,00 + uang hangus 10.808.675,64 + jaminan dipotong 0,00 = **108.725.342,31**
- Laba usaha **8.059.014.554,86**; penyusutan total 334.111.443,08; EBITDA 8.393.125.997,94
- Beban keuangan = bunga pinjaman 1.216.666.666,67 + bunga sewa 6.136.746,34 + akresi 198.565.067,10 − bunga dikapitalisasi 617.325.263,74 − pendapatan bunga 30.000.000,00 = **774.043.216,37**
- Laba sebelum pajak **7.284.971.338,49**
- PPh tahun berjalan = max(0; LSP kum + koreksi kum + koreksi fiskal E11 kum = 537.236.486,31) × 22% = 118.192.026,99; beban bulan ini 118.192.026,99; tangguhan = 62.000.000,00 − 61.000.000,00 = 1.000.000,00; PPh final 543.225.774,73
- Laba bersih **6.622.553.536,78**; OCI -5.000.000,00; laba komprehensif 6.617.553.536,78

### Pajak tidak langsung dan saldo pajak (K-80..K-86)
- PPN keluaran = (Σ dasar kelas × porsi kena [penjualan rumah tapak 5.259.533.088,92; penjualan apartemen dan ruko 2.473.800.000,00; sewa ritel 3.171.396.666,67; sewa perkantoran 4.856.562.500,00] + iuran 51.400.000,00) × 11% = 1.739.396.148,11
- Dasar non-bahan = beban umum tunai 333.975.529,80 + overhead tunai E5 2.894.348.326,66 + overhead tunai E11 877.469.177,20 + promosi 303.614.118,00 + listing 150.000.000,00 + khusus E5 60.000.000,00 = 4.619.407.151,66
- PPN masukan = (bahan 147.806.285,71 − internal 733.600.000,00 + non-bahan 4.619.407.151,66 + belanja modal 0,00 + tagihan kontraktor 13.550.000.000,00 + properti investasi 900.000.000,00) × 11% × 80% = 1.626.557.982,49
- Saldo PPN = -91.457,83 + 1.739.396.148,11 − 1.626.557.982,49 − setor 0,00 = 112.746.707,80
- Utang PPh = 0,00 + 118.192.026,99 − PPh 25 150.000.000,00 − PPh 29 250.000.000,00 = -281.807.973,01
- Saldo PPh final = 594.405.031,58 + 543.225.774,73 − setor 245.170.596,19 = 892.460.210,11

### Modal kerja (K-90..K-96)
| Kelas | Dasar tagihan | Piutang = dasar × (1 + porsi kena × 11%) × DSO ÷ hari | Cadangan |
|---|---|---|---|
| penjualan rumah tapak | 511.428.228,02 | 527.595.959,10 | 1.055.191,92 |
| penjualan apartemen dan ruko | 0,00 | 0,00 | 0,00 |
| sewa ritel | 3.171.396.666,67 | 2.271.129.225,81 | 22.711.292,26 |
| sewa perkantoran | 1.856.562.500,00 | 1.661.922.883,06 | 16.619.228,83 |

Utang bahan = (147.806.285,71 − 733.600.000,00) × 1,088 × 30 ÷ 31 = -616.784.091,43; utang lain = 4.619.407.151,66 × 1,088 × 30 ÷ 31 = 4.863.788.691,29; akrual = (333.975.529,80 + 3.771.817.503,86) × 6 ÷ 31 = 794.669.619,42; imbalan kerja 3.575.000.000,00; provisi 280.000.000,00.

Persediaan = bahan 100.729.355,74 + E11 (tanah cadangan + pengembangan + RE − NRV) 152.023.034.832,26 = 152.123.764.188,00. Aset operasi lain E11 111.687.087.795,65; E5 3.251.922.688,17. Liabilitas operasi lain E11 28.875.886.138,00; E5 22.460.000.000,00.
**Aset modal kerja 272.023.037.026,79**; **liabilitas modal kerja 61.974.483.614,35** (utang PPh dan saldo PPN bertanda di dalamnya).

### Arus kas dan neraca (K-102, K-103)
- Operasi = laba bersih 6.622.553.536,78 + penyusutan 334.111.443,08 + tangguhan 1.000.000,00 − laba pelepasan 72.916.666,67 − kenaikan aset MK (272.023.037.026,79 − 261.336.680.093,22) + kenaikan liabilitas MK (61.974.483.614,35 − 57.570.237.602,64) − pengukuran kembali 5.000.000,00 = **597.637.391,33**
- Investasi = hasil jual 700.000.000,00 − belanja modal 0,00 − properti investasi 900.000.000,00 = **-200.000.000,00**
- Pendanaan sebelum rekening koran = − angsuran 2.000.000.000,00 − pokok sewa 23.863.253,66 = **-2.023.863.253,66**; kas sebelum rekening koran 9.644.502.890,09 (minimum 10.000.000.000,00) → rekening koran 355.497.109,91; pendanaan **-1.668.366.143,75**
- Kas akhir = 11.270.728.752,42 + -1.270.728.752,42 = **10.000.000.000,00**
- Jumlah aset = kas + aset MK + aset tetap neto 15.686.458.333,33 + AdP 0,00 + hak guna 590.035.081,08 + properti investasi 382.300.000.000,00 + pajak tangguhan 61.000.000,00 = **680.660.530.441,20**
- Jumlah liabilitas = liabilitas MK + pinjaman 144.355.497.109,91 + liabilitas sewa 589.811.380,25 = **206.919.792.104,51**
- Ekuitas = modal 300.000.000.000,00 + saldo laba 173.745.738.336,69 + OCI -5.000.000,00 = **473.740.738.336,69**; selisih aset − liabilitas − ekuitas = 0,00

## 6. Pemeriksaan identitas

403 identitas diperiksa (neraca seimbang tiap bulan dan pembuka, kas awal + arus kas bersih = kas akhir, mutasi semua saldo engine menutup, pool E5 dan E11 habis teralokasi ditambah beban menganggur/tidak terserap, biaya bersama terserap 100%, biaya proyek teralokasi habis ke tipe, bunga dikapitalisasi terbagi habis); semua bernilai nol.

## 7. Akun TB (`AKUN:` di kunci.csv)

Debit positif, kredit negatif; akun laba rugi kumulatif sejak Januari. Isi akun yang didefinisikan O.1: HPP = bahan pemeliharaan gedung yang dipakai E5; KAPITALISASI_BIAYA = minus overhead proyek E11 yang dikapitalisasi; KAPITALISASI_BUNGA = minus bunga dikapitalisasi; BUNGA_BANK dan K15_OVH_* penuh; K15_HPP_OVH_IDLE dan IDLE mencatat ulang biaya yang sudah ada menurut sifat.

- 2027-01, arus bulan itu: bahan dipakai 89.125.000,00 + 55.800.000,00; overhead dikapitalisasi 564.419.704,28 + 754.787.750,51 + 526.162.806,88; bunga pinjaman 1.250.000.000,00, dikapitalisasi 571.165.740,74; pool 5 sampai 8 E11 150.600.000,00 + 251.000.000,00 + 120.480.000,00 + 100.400.000,00.
- 2027-02, arus bulan itu: bahan dipakai 77.000.000,00 + 49.560.000,00; overhead dikapitalisasi 645.683.610,02 + 394.331.886,92 + 556.418.775,86; bunga pinjaman 1.233.333.333,33, dikapitalisasi 551.512.597,47; pool 5 sampai 8 E11 151.051.800,00 + 251.753.000,00 + 120.841.440,00 + 100.701.200,00.
- 2027-03, arus bulan itu: bahan dipakai 96.689.955,18 + 59.440.546,22; overhead dikapitalisasi 552.209.662,92 + 828.867.889,91 + 557.891.334,50; bunga pinjaman 1.216.666.666,67, dikapitalisasi 617.325.263,74; pool 5 sampai 8 E11 151.807.059,00 + 253.011.765,00 + 121.445.647,20 + 101.204.706,00.

| Akun | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| KAS | 35.933.124.546 | 11.270.728.752 | 10.000.000.000 |
| PIUTANG | 5.005.321.221 | 5.043.000.555 | 4.460.648.068 |
| CKPN | -46.626.893 | -47.604.583 | -40.385.713 |
| UM_BELI | 0 | 0 | 0 |
| PREPAID | 660.000.000 | 600.000.000 | 540.000.000 |
| PPH25 | 150.000.000 | 300.000.000 | 450.000.000 |
| PPN_MASUK | 1.635.043.563 | 2.879.467.295 | 4.506.025.277 |
| ASET_TETAP | 29.100.000.000 | 29.100.000.000 | 31.900.000.000 |
| AKUM | -16.202.083.333 | -16.479.166.667 | -16.213.541.667 |
| ADP | 2.500.000.000 | 4.000.000.000 | 0 |
| ROU | 0 | 616.854.857 | 590.035.081 |
| UTANG_USAHA | 357.695.850 | 341.785.145 | 616.784.091 |
| UTANG_LAIN | -4.600.938.485 | -4.994.359.247 | -4.863.788.691 |
| UM_JUAL | -7.600.000.000 | -6.600.000.000 | -7.600.000.000 |
| AKRUAL | -779.722.041 | -845.844.258 | -794.669.619 |
| UTANG_THR | -1.714.166.667 | -1.892.440.000 | 0 |
| UTANG_GAJI | -275.964.516 | -317.753.429 | -287.003.097 |
| UTANG_BPJS | -79.764.310 | -91.098.905 | -82.282.882 |
| ASET_PAJAK_TANGGUHAN | 60.000.000 | 62.000.000 | 61.000.000 |
| UTANG_BONUS | -210.791.667 | -430.015.000 | -649.238.333 |
| LIAB_IMBALAN | -3.530.000.000 | -3.540.000.000 | -3.575.000.000 |
| UTANG_PPH | -403.596.032 | -300.000.000 | -168.192.027 |
| UTANG_PPN | -2.060.739.890 | -2.879.375.837 | -4.618.771.985 |
| UTANG_BANK | -148.000.000.000 | -146.000.000.000 | -144.355.497.110 |
| LIAB_SEWA | 0 | -613.674.634 | -589.811.380 |
| PROVISI | -200.000.000 | -320.000.000 | -280.000.000 |
| MODAL | -300.000.000.000 | -300.000.000.000 | -300.000.000.000 |
| AKUM_OCI | 0 | 0 | 5.000.000 |
| UTANG_PPH_FINAL | -442.072.321 | -594.405.032 | -892.460.210 |
| PERS_BAHAN | 81.651.613 | 109.053.571 | 100.729.356 |
| K15_PERS_BANK_TANAH | 16.500.000.000 | 35.900.000.000 | 30.771.428.571 |
| K15_PERS_TANAH_KEMBANG | 11.630.184.615 | 12.480.184.615 | 14.896.950.436 |
| K15_PERS_REAL_ESTAT | 104.646.455.291 | 103.946.666.074 | 106.754.423.824 |
| K15_CAD_NRV | -212.534.213 | -325.398.915 | -399.767.999 |
| K15_UM_LAHAN | 5.000.000.000 | 0 | 0 |
| K15_UM_KONTRAKTOR | 6.080.000.000 | 5.420.000.000 | 4.270.000.000 |
| K15_ASET_KONTRAK | 75.854.134.951 | 82.249.934.466 | 94.124.660.647 |
| K15_ASET_KOMISI | 8.298.135.000 | 8.547.120.000 | 9.082.061.223 |
| K15_ASET_KPR_TAHAN | 4.528.330.000 | 4.245.230.500 | 4.210.365.925 |
| K15_LIAB_KONTRAK | -5.311.336.406 | -5.489.626.337 | -5.814.074.183 |
| K15_UTANG_KONTRAKTOR | -10.410.483.871 | -8.245.607.143 | -12.498.290.323 |
| K15_UTANG_RETENSI | -9.397.500.000 | -9.330.125.000 | -9.541.118.750 |
| K15_UTANG_REFUND | -191.342.038 | -159.239.856 | -105.882.882 |
| K15_PROVISI_GARANSI | -908.000.000 | -901.600.000 | -916.520.000 |
| K15_TAKSIRAN_BIAYA | 0 | 0 | 0 |
| K5_JAMINAN | -14.400.000.000 | -14.160.000.000 | -14.860.000.000 |
| K5_UTANG_PUNGUT | 0 | 0 | 0 |
| K5_ASET_KONTRAK | 274.887.097 | 291.107.143 | 291.619.355 |
| K5_INSENTIF_TANGGUH | 0 | 1.166.666.667 | 1.133.333.333 |
| K5_ASET_SEWA_GL | 1.611.600.000 | 1.710.720.000 | 1.826.970.000 |
| K5_PROP_INV | 380.800.000.000 | 381.400.000.000 | 382.300.000.000 |
| PENJUALAN | -4.970.000.000 | -9.777.000.000 | -15.011.500.000 |
| POTONGAN | 307.900.000 | 606.660.000 | 930.260.000 |
| K5_PDPT_LAYANAN | -2.155.275.000 | -4.042.335.000 | -6.308.977.500 |
| IDLE | 0 | 41.788.415 | 41.788.415 |
| K15_PDPT_PROPERTI | -17.664.000.000 | -32.217.200.000 | -55.466.200.000 |
| K15_PDPT_HANGUS | -77.339.257 | -104.583.044 | -115.391.719 |
| K15_PDPT_IURAN | -44.300.000 | -91.400.000 | -142.800.000 |
| K15_HPP_PROPERTI | 12.161.896.096 | 22.209.632.183 | 38.219.974.192 |
| K15_HPP_GARANSI | 53.000.000 | 92.000.000 | 152.000.000 |
| K15_HPP_OVH_IDLE | 0 | 312.329.544 | 312.329.544 |
| K15_BEBAN_KAWASAN | 240.000.000 | 475.000.000 | 725.000.000 |
| K15_AMORT_KOMISI | 199.450.000 | 332.025.000 | 527.123.777 |
| K15_BEBAN_PENDANAAN | 181.597.400 | 371.366.534 | 569.931.601 |
| BEBAN_NRV | 18.534.213 | 131.398.915 | 205.767.999 |
| KOMISI | 39.634.750 | 76.173.417 | 117.887.383 |
| PROMOSI | 301.200.000 | 603.303.600 | 906.917.718 |
| LISTING | 0 | 0 | 150.000.000 |
| JUAL_KHUSUS | 40.000.000 | 75.000.000 | 135.000.000 |
| CKPN_BEBAN | 12.726.893 | 13.704.583 | 6.485.713 |
| IMBALAN | 30.000.000 | 60.000.000 | 90.000.000 |
| AMORT_PREPAID | 60.000.000 | 120.000.000 | 180.000.000 |
| JASA_MANAJEMEN | 25.000.000 | 50.000.000 | 75.000.000 |
| BUNGA_SEWA | 0 | 0 | 6.136.746 |
| PDPT_BUNGA | -30.000.000 | -60.000.000 | -90.000.000 |
| LABA_JUAL_ASET | 0 | 0 | -72.916.667 |
| PROVISI_BEBAN | 0 | 120.000.000 | 120.000.000 |
| PAJAK_KINI | 103.596.032 | 0 | 118.192.027 |
| PAJAK_TANGGUHAN | -2.000.000 | -4.000.000 | -3.000.000 |
| PPH_FINAL | 413.467.721 | 755.268.036 | 1.298.493.811 |
| HPP | 144.925.000 | 271.485.000 | 427.615.501 |
| KAPITALISASI_BIAYA | -1.845.370.262 | -3.441.804.534 | -5.380.773.422 |
| KAPITALISASI_BUNGA | -571.165.741 | -1.122.678.338 | -1.740.003.602 |
| BUNGA_BANK | 1.250.000.000 | 2.483.333.333 | 3.700.000.000 |
| K15_OVH_PERIZINAN | 150.600.000 | 301.651.800 | 453.458.859 |
| K15_OVH_KEAMANAN | 251.000.000 | 502.753.000 | 755.764.765 |
| K15_OVH_ASURANSI | 120.480.000 | 241.321.440 | 362.767.087 |
| K15_OVH_PEML_LOKASI | 100.400.000 | 201.101.200 | 302.305.906 |
| SALDO_LABA | -163.728.901.066 | -167.123.184.800 | -173.745.738.337 |
| GA_UTIL_KANTOR | 40.160.000 | 80.440.480 | 120.922.362 |
| GA_KOMUNIKASI | 15.060.000 | 30.165.180 | 45.345.886 |
| GA_ATK | 15.060.000 | 30.165.180 | 45.345.886 |
| GA_PERJALANAN | 20.080.000 | 40.220.240 | 60.461.181 |
| GA_PROFESIONAL | 150.600.000 | 301.651.800 | 453.458.859 |
| GA_IZIN | 30.120.000 | 60.330.360 | 90.691.772 |
| GA_TI | 60.240.000 | 120.660.720 | 181.383.544 |

Kontrol O.1 (pecahan penuh, di `tulis.py`): jumlah akun neraca nol; jumlah akun laba rugi = minus laba bersih kumulatif + saldo IDLE + saldo K15_HPP_OVH_IDLE. Keduanya lulus tiap bulan. Biaya SDM, penyusutan, pool dan energi E5, dan amortisasi insentif penyewa ikut dihitung di kontrol, tetapi akunnya tidak ditulis di kunci.

