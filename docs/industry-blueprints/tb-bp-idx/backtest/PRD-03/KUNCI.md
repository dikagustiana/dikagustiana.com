# KUNCI PRD-03: skenario rekaan pabrik roti dan makanan ringan

Disusun buta: hanya dari `KONTRAK.md`, `KEBIJAKAN.md`, `ISIAN-MINIMUM.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `spec-PRD-03.json`. Kunci akun TB diambil dari daftar akun (`kunci,nama,lapis,jenis`, tanpa rumus). Tidak ada rumus registry, skrip mesin, atau keluaran mesin yang dibaca.

Angka di dokumen ini ditampilkan dengan 2 desimal (pemisah ribuan titik, desimal koma); hitungan dilakukan dengan presisi pecahan penuh (K-01) dan hanya angka akhir di `kunci.csv` yang dibulatkan ke rupiah. Hitungan pendamping: `/home/claude/skenario_prd03/hitung.py` (versi penyusun, bukan mesin).

## 1. Cerita bisnis

Sebuah pabrik roti dan makanan ringan rekaan berskala kecil. Satu lini produksi dengan tiga stasiun berurutan: **campur** (pekerja bulanan), **oven** (oven untuk roti, penggorengan untuk makanan ringan; pekerja harian dibayar per jam), dan **kemas** (pekerja borongan dibayar per pak). Dua produk: **roti tawar** (dipanggang, 400 g per pak, tanpa minyak goreng) dan **makanan ringan goreng** (100 g per pak, digoreng). Dua kanal: **ritel modern** (potongan dagang 10%, bayar 45 hari, retur lebih tinggi, ada biaya listing) dan **pasar tradisional** (potongan 5%, bayar 15 hari, komisi agen 2%, hanya 80% penjualan kena PPN).

Horizon Januari sampai Maret 2027, semua bulan BP. Februari volume turun 10%, Maret naik 10% dari Januari. Harga tepung naik dari Rp10.000 ke Rp10.500/kg mulai Februari. Upah naik 5% mulai Januari; inflasi 0,5% per bulan. Mesin kemas baru dibeli Januari (Rp100 jt) dan Februari (Rp50 jt), siap pakai Februari. Gudang barang jadi disewa mulai Februari (PSAK 116). Kendaraan distribusi lama dijual Maret dengan laba. THR dibayar Maret. Kas lebih di Januari dipakai melunasi rekening koran; dividen besar di Maret membuat kas turun di bawah minimum sehingga rekening koran ditarik lagi. Skenario dasar: semua input skenario (SKEN_*) kosong, tanpa valas.

## 2. Angka masukan dalam bahasa biasa

### Kalender (K-05)
| Bulan | Hari kalender | Hari libur (termasuk Minggu) | Hari kerja |
|---|---|---|---|
| 2027-01 | 31 | 6 | 25 |
| 2027-02 | 28 | 5 | 23 |
| 2027-03 | 31 | 5 | 26 |

Inflasi 0,5% tiap bulan; kenaikan upah 5% diisi di Januari (K-07). Indeks inflasi: 2027-01 = 1.005000000, 2027-02 = 1.010025000, 2027-03 = 1.015075125. Indeks upah = 1,05 di ketiga bulan.

### Penjualan (K-10..K-16)
| Produk | Kanal | Volume Jan / Feb / Mar (pak) | Harga daftar | Potongan dagang | Klaim | Retur | Biaya tarik retur/pak |
|---|---|---|---|---|---|---|---|
| roti tawar | ritel modern | 12.000 / 10.800 / 13.200 | 15.000 | 10% | 1% | 5% | 500 |
| roti tawar | pasar tradisional | 18.000 / 16.200 / 19.800 | 14.000 | 5% | 0% | 4% | 300 |
| makanan ringan goreng | ritel modern | 15.000 / 13.500 / 16.500 | 10.000 | 10% | 0.5% | 2% | 500 |
| makanan ringan goreng | pasar tradisional | 9.000 / 8.100 / 9.900 | 9.500 | 5% | 0% | 1% | 300 |

Produk KW: porsi reject yang dijual roti 50% @ Rp3.000, makanan ringan 40% @ Rp2.000 (tunai, kena PPN penuh). Ongkos kirim/pak: ritel 300, pasar 200. Komisi: pasar 2% dari pendapatan neto. Promosi dasar Rp15 jt × indeks inflasi. Listing ritel Rp5 jt/bulan. Porsi kena PPN: ritel 100%, pasar 80%. Hari piutang: ritel 45, pasar 15. Cadangan kerugian: ritel 2%, pasar 3%.

### Produksi, kapasitas, upah langsung (K-20..K-23, K-33, K-52)
Semua stasiun: 1 lini, 2 shift, 8 jam/shift. Waktu henti hanya oven 10%. Kapasitas normal 90%. Basis upah: campur BULANAN, oven JAM, kemas BORONG. Tarif jam harian Rp20.000 (dasar Des 2026), tarif borongan kemas Rp150/pak keluar (dasar Des 2026); keduanya × indeks upah 1,05.

| Produk | Stasiun | Jam mesin/unit masuk | Jam orang/unit masuk |
|---|---|---|---|
| roti tawar | campur | 0.0007 | 0.002 |
| roti tawar | oven | 0.005 | 0.004 |
| roti tawar | kemas | 0.0007 | 0.006 |
| makanan ringan goreng | campur | 0.0004 | 0.0015 |
| makanan ringan goreng | oven | 0.006 | 0.005 |
| makanan ringan goreng | kemas | 0.0007 | 0.007 |

| Produk | Reject oven | Reject kemas | Hari stok jadi | Kedaluwarsa gudang | Hari WIP | Luas (m²) |
|---|---|---|---|---|---|---|
| roti tawar | 4% | 2% | 3 | 10% | 1 | 300 |
| makanan ringan goreng | 5% | 3% | 10 | 2% | 2 | 200 |

### Resep dan bahan (K-24..K-27)
- **roti tawar**: adonan 102 kg/batch, susut masak 10%, berat 400 g/pak, kelebihan berat 2% → pak per batch = 102 × (1 − 0.1) × 1.000 ÷ (400 × 1.02) = **225,00**. Takaran per batch: tepung 63.0 kg, gula 6.75 kg → per unit masuk tepung 0.28 kg, gula 0.03 kg. Trim 2% + rework kemas 1% = porsi rework 3%. Kemasan primer 1.02 lembar/pak bagus; karton 0.05/pak bagus. Tanpa minyak. Gas 0.1 m³/kg, listrik 0.05 kWh/kg hasil.
- **makanan ringan goreng**: adonan 103 kg/batch, susut masak 20%, berat 100 g/pak, kelebihan berat 3% → pak per batch = 103 × (1 − 0.2) × 1.000 ÷ (100 × 1.03) = **800,00**. Takaran per batch: tepung 64.0 kg, gula 8.0 kg → per unit masuk tepung 0.08 kg, gula 0.01 kg. Trim 1% + rework kemas 2% = porsi rework 3%. Kemasan primer 1.05 lembar/pak bagus; karton 0.025/pak bagus. Minyak 0.25 kg per kg hasil → 0.025 kg per pak keluar penggorengan. Gas 0.3 m³/kg, listrik 0.08 kWh/kg hasil.

| Bahan | Kelompok | Harga Jan / Feb / Mar | Hari stok | Selisih pakai | Stok awal | Harga Des | Nilai awal |
|---|---|---|---|---|---|---|---|
| tepung terigu | ADONAN | 10.000 / 10.500 / 10.500 | 10 | 1% | 3.000 | 9.800 | 29.400.000 |
| gula | ADONAN | 15.000 / 15.000 / 15.000 | 15 | 0% | 500 | 15.000 | 7.500.000 |
| minyak goreng | MINYAK | 20.000 / 20.000 / 20.000 | 7 | 2% | 150 | 19.000 | 2.850.000 |
| kemasan primer | KEMASAN | 500 / 500 / 500 | 20 | 0% | 35.000 | 480 | 16.800.000 |
| karton | KEMASAN | 4.000 / 4.000 / 4.000 | 20 | 0% | 1.400 | 4.000 | 5.600.000 |

Harga energi dasar Des 2026: gas Rp5.000/m³, listrik Rp1.500/kWh (× indeks inflasi).

### Overhead pabrik (K-29..K-32)
| Pool | Dasar/bulan | Porsi variabel | Basis |
|---|---|---|---|
| SDM tidak langsung | biaya SDM kelompok TIDAK_LANGSUNG | 0% | jam orang |
| staf pabrik | biaya SDM kelompok STAF_PABRIK | 0% | jam orang |
| penyusutan pabrik | penyusutan PABRIK + aset hak guna | 0% | jam mesin |
| listrik pabrik | 20.000.000 × indeks inflasi | 60% | jam mesin |
| air dan utilitas | 5.000.000 × indeks inflasi | 50% | jam mesin |
| pemeliharaan mesin | 8.000.000 × indeks inflasi | 40% | jam mesin |
| pemeliharaan bangunan | 3.000.000 × indeks inflasi | 0% | luas |
| rumah tangga pabrik | 2.000.000 × indeks inflasi | 0% | jam orang |
| mutu dan sanitasi | 4.000.000 × indeks inflasi | 0% | pak bagus |
| asuransi pabrik | 1.500.000 × indeks inflasi | 0% | jam mesin |

### SDM (K-50..K-58)
| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | Faktor THR | Faktor bonus |
|---|---|---|---|---|---|---|
| LANGSUNG | 6 | 4.000.000 | 500.000 | 10% | 1 | 1 |
| TIDAK_LANGSUNG | 4 | 3.800.000 | 300.000 | 5% | 1 | 1 |
| STAF_PABRIK | 3 | 7.000.000 | 1.000.000 | 0% | 1 | 1 |
| JUAL | 5 | 5.000.000 | 1.000.000 | 0% | 1 | 1 |
| UMUM | 4 | 8.000.000 | 2.000.000 | 0% | 1 | 1 |

THR dibayar bulan 3 (Maret); bonus dibayar bulan 12 (di luar horizon, jadi hanya diakru). BPJS perusahaan: Kesehatan 4% (batas Rp12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas Rp10 jt); batas JHT/JKK/JKM kosong (tanpa batas). Gaji dan upah belum dibayar 5 hari; BPJS belum disetor 10 hari. Beban imbalan kerja Rp3 jt/bulan; pesangon Rp5 jt dibayar Februari.

### Beban umum, aset, sewa, prepaid, pendanaan, pajak
- Beban umum dasar (departemen "keuangan dan umum"): sewa kantor jangka pendek Rp6 jt, jasa profesional Rp10 jt, ATK Rp1 jt (× indeks inflasi). Hari akrual 5; hari utang lain-lain 20; hari utang bahan 30.
- Aset tetap:
  - oven lini 1: tujuan PABRIK, umur 120 bulan, nilai sisa 0, diperoleh 2022-01, harga 600.000.000, akumulasi awal 300.000.000.
  - mesin kemas baru: tujuan PABRIK, umur 60 bulan, nilai sisa 30.000.000, capex Jan Rp100 jt + Feb Rp50 jt, siap pakai 2027-02.
  - kendaraan distribusi: tujuan JUAL, umur 96 bulan, nilai sisa 48.000.000, diperoleh 2023-01, harga 240.000.000, akumulasi awal 96.000.000, dilepas 2027-03 dengan hasil Rp150 jt.
  - peralatan kantor: tujuan UMUM, umur 36 bulan, nilai sisa 0, diperoleh 2025-07, harga 36.000.000, akumulasi awal 18.000.000.
- Sewa gudang barang jadi (PABRIK): mulai 2027-02, 24 bulan, bayar Rp10 jt di muka tiap awal bulan, diskonto 12%/tahun (1%/bulan).
- Biaya dibayar di muka: saldo awal Rp6 jt; bayar Rp12 jt di Januari; masa manfaat 12 bulan (`*`).
- Kredit investasi (BERJANGKA): saldo awal Rp500 jt, bunga 12%/tahun, angsuran Rp10 jt/bulan. Rekening koran (REVOLVER): saldo awal Rp50 jt, plafon Rp200 jt, bunga 15%/tahun. Kas minimum Rp150 jt.
- PPN 11%, porsi PPN masukan dapat dikreditkan 90%. PPh badan 22%, koreksi fiskal positif Rp2 jt/bulan, PPh 25 Rp5 jt/bulan, rugi fiskal awal kosong.
- Lain-lain Februari +Rp1 jt (pendapatan). Pendapatan bunga Rp200 rb/bulan. Dividen Maret Rp250 jt.

### Saldo pembuka 31 Des 2026 (neraca seimbang)
| Akun TB | Nilai (debit +, kredit −) | Keterangan |
|---|---|---|
| KAS | 300.000.000 | kas dan bank |
| PIUTANG | 610.000.000 | ritel 450 jt + pasar 160 jt (termasuk PPN) |
| CKPN | -13.800.000 | ritel 9 jt + pasar 4,8 jt |
| PREPAID | 6.000.000 |  |
| PERS_BAHAN | 62.150.000 | stok × harga Des, lihat tabel bahan |
| PERS_WIP | 11.000.000 | roti 6 jt + makanan ringan 5 jt |
| PERS_JADI | 47.500.000 | roti 3.000 pak × 6.500 + makanan ringan 8.000 pak × 3.500 |
| ASET_TETAP | 876.000.000 | oven 600 jt + kendaraan 240 jt + peralatan kantor 36 jt |
| AKUM | -414.000.000 | 300 jt + 96 jt + 18 jt |
| UTANG_USAHA | -175.000.000 | utang bahan termasuk PPN |
| UTANG_LAIN | -75.000.000 |  |
| AKRUAL | -11.000.000 |  |
| UTANG_THR | -103.050.000 | THR terakru Apr–Des 2026 = orang × (gaji pokok + tunjangan, upah lama) × 9/12, per kelompok: LANGSUNG 20.250.000, TIDAK_LANGSUNG 12.300.000, STAF_PABRIK 18.000.000, JUAL 22.500.000, UMUM 30.000.000 |
| UTANG_GAJI | -32.500.000 | LANGSUNG 15.000.000, TIDAK_LANGSUNG 2.500.000, STAF_PABRIK 3.800.000, JUAL 4.800.000, UMUM 6.400.000 |
| UTANG_BPJS | -4.800.000 | LANGSUNG 1.000.000, TIDAK_LANGSUNG 600.000, STAF_PABRIK 800.000, JUAL 1.100.000, UMUM 1.300.000 |
| LIAB_IMBALAN | -120.000.000 |  |
| UTANG_PPN | -15.000.000 | PPN kurang bayar Desember, disetor Januari |
| UTANG_BANK | -550.000.000 | kredit investasi 500 jt + rekening koran 50 jt |
| MODAL | -300.000.000 |  |
| SALDO_LABA | -98.500.000 | penyeimbang |
| **Jumlah** | 0 | |

Utang bonus, utang PPh, provisi, aset hak guna, liabilitas sewa, AdP, pajak tangguhan, OCI: nol.

## 3. Tafsiran (bila KEBIJAKAN ambigu)

- T-01 Tanda di `kunci.csv`: pos laba rugi disajikan sebagai besaran positif menurut labelnya (pendapatan, beban pokok, beban penjualan, beban umum, beban keuangan bersih, beban pajak positif = beban); `L1.15.LAIN` positif = pendapatan; laba-laba bisa negatif. Arus kas bertanda (+ masuk, − keluar). Pos neraca positif. `L1.13.SALDO_PPN` dan `L1.13.UTANG_PPH` bertanda sesuai K-104 (positif = kurang bayar/utang).
- T-02 Baris `AKUN:` memakai konvensi TB (debit +, kredit −) dan saldo kumulatif sejak 31 Des 2026. PPN dipisah sesuai nama akun TB: `AKUN:UTANG_PPN` = −(saldo awal + Σ PPN keluaran − Σ setoran) dan `AKUN:PPN_MASUK` = Σ PPN masukan; jumlah keduanya = −saldo PPN K-82. PPh juga dipisah: `AKUN:UTANG_PPH` = −(awal + Σ beban pajak kini), `AKUN:PPH25` = Σ angsuran PPh 25; jumlahnya = −utang PPh K-84. Bila TB mesin menyimpan PPN/PPh secara neto di satu akun, bandingkan pos `L1.13.SALDO_PPN`/`L1.13.UTANG_PPH`, bukan baris AKUN ini. `AKUN:SALDO_LABA` sengaja tidak diberikan (TB tanpa tutup buku bulanan).
- T-03 Biaya dibayar di muka: pengguna meminta saldo awal ≠ 0 (ISIAN-MINIMUM menyarankan 0). Sesuai K-65, saldo awal Rp6 jt diamortisasi rata selama MASA_MANFAAT (12 bulan) mulai Januari = Rp500 rb/bulan; pembayaran Januari Rp12 jt diamortisasi Rp1 jt/bulan mulai Januari.
- T-04 Koreksi fiskal (L1.13.KOREKSI) diisi per bulan Rp2 jt dan dijumlah kumulatif sejak Januari (K-83 "koreksi fiskal kumulatif").
- T-05 Karton diisi di `L2.E2.RESEP[p, m=karton]` dan, sesuai K-25, dibaca sebagai pemakaian per **pak bagus** (bukan per unit masuk seperti label baris RESEP). Selisih pemakaian karton dan kemasan primer nol, sehingga hanya pengalinya yang diuji.
- T-06 Stasiun campur tanpa reject (`L2.E2.REJECT_PCT` tidak diisi). Unit masuk campur = unit masuk oven. Unit reject total = unit masuk campur − pak bagus (K-15).
- T-07 Upah langsung BULANAN di K-33: seluruh biaya SDM LANGSUNG dikurangi upah harian dan borongan (yaitu gaji+lembur, THR, bonus, BPJS kelompok LANGSUNG) dialokasikan menurut jam orang semua stasiun.
- T-08 Beban kerugian piutang Januari = cadangan akhir Januari − cadangan pembuka 31 Des 2026 (K-90 + K-02).
- T-09 Akrual (K-66) dan utang lain-lain (K-92) dihitung terpisah atas dasar yang tumpang-tindih (beban umum tunai, overhead tunai pool 4–10, energi) sesuai kebijakan "dua periode berurutan"; keduanya dijumlah di liabilitas modal kerja.
- T-10 PPN masukan yang tidak dapat dikreditkan (10% porsi) tidak dimodelkan sebagai biaya; utang usaha/lain dan kas memakai faktor (1 + 11% × 90%) = 1,099, konsisten dengan K-81, K-91, K-92.
- T-11 Kas minimum dan rekening koran (K-71): Januari kas sebelum revolver di atas minimum → saldo revolver Rp50 jt dilunasi penuh; Maret kas sebelum revolver di bawah minimum → ditarik sebesar kekurangan (di bawah sisa plafon). Bunga rekening koran dari saldo akhir bulan lalu.
- T-12 Penyusutan aset hak guna gudang (PABRIK) masuk pool penyusutan pabrik (K-64, K-62, K-29). Pada Februari aset hak guna dan liabilitas sewa diakui sebesar PV anuitas di muka, pembayaran pertama mengurangi liabilitas, bunga Februari nol.
- T-13 Kedaluwarsa gudang memakai stok barang jadi awal bulan (unit) × persen (K-23); afkir dinilai dengan biaya per pak rata-rata bulan itu (K-35).
- T-14 `L1.15.PENY_TOTAL` mencakup penyusutan aset tetap + aset hak guna bulan itu (seluruhnya, termasuk yang melekat di persediaan, K-101); amortisasi biaya dibayar di muka tidak termasuk.
- T-15 Kunci akun TB diambil dari daftar akun TB (berkas daftar akun tanpa rumus) karena `tb_awal.csv` wajib memakai kunci akun itu (KONTRAK butir 4).

## 4. Hitungan tangan Januari 2027 (2027-01, 31 hari)

Indeks inflasi = 1.005000000 (K-07); indeks upah = 1.05.

### 4.1 Rencana barang jadi dan alur unit (K-23, K-21)
- **roti tawar**: jual = 30.000,00; target stok akhir = jual bulan berikut 27.000 × 3 ÷ 31 = 2.612,90; dihapus = stok awal 3.000,00 × 10% = 300,00; produksi = 30.000,00 + 2.612,90 + 300,00 − 3.000,00 = **29.912,90** pak bagus; stok akhir = 2.612,90.
  - unit masuk kemas = 29.912,90 ÷ (1 − 0.02) = 30.523,37 (= keluar oven); unit masuk oven = 30.523,37 ÷ (1 − 0.04) = 31.795,18 (= masuk campur); reject total = 31.795,18 − 29.912,90 = 1.882,27.
- **makanan ringan goreng**: jual = 24.000,00; target stok akhir = jual bulan berikut 21.600 × 10 ÷ 31 = 6.967,74; dihapus = stok awal 8.000,00 × 2% = 160,00; produksi = 24.000,00 + 6.967,74 + 160,00 − 8.000,00 = **23.127,74** pak bagus; stok akhir = 6.967,74.
  - unit masuk kemas = 23.127,74 ÷ (1 − 0.03) = 23.843,03 (= keluar oven); unit masuk oven = 23.843,03 ÷ (1 − 0.05) = 25.097,93 (= masuk campur); reject total = 25.097,93 − 23.127,74 = 1.970,19.

### 4.2 Jam, utilisasi, faktor serap (K-20, K-22, K-31)
Hari kerja = 31 − 6 = 25. Jam tersedia: campur = 25 × 2 × 8 × 1 × (1 − 0.0) = 400,00; oven = 25 × 2 × 8 × 1 × (1 − 0.1) = 360,00; kemas = 25 × 2 × 8 × 1 × (1 − 0.0) = 400,00.
- campur: jam mesin = 31.795,18 × 0.0007 + 25.097,93 × 0.0004 = 32,30; utilisasi = 32,30 ÷ 400,00 = 8.074%
- oven: jam mesin = 31.795,18 × 0.005 + 25.097,93 × 0.006 = 309,56; utilisasi = 309,56 ÷ 360,00 = 85.99%
- kemas: jam mesin = 30.523,37 × 0.0007 + 23.843,03 × 0.0007 = 38,06; utilisasi = 38,06 ÷ 400,00 = 9.514%
- Utilisasi penentu = 85.99%; faktor serap = min(1; 85.99% ÷ 90%) = **0.9554427935**.
- Jam mesin per produk: roti tawar 202,60; makanan ringan goreng 177,32. Jam orang per produk (semua stasiun): roti tawar = 31.795,18×0.002 + 31.795,18×0.004 + 30.523,37×0.006 = 373,91; makanan ringan goreng = 25.097,93×0.0015 + 25.097,93×0.005 + 23.843,03×0.007 = 330,04. Jam orang oven (basis JAM): roti tawar 127,18; makanan ringan goreng 125,49.

### 4.3 Bahan: pemakaian, pembelian, rata-rata tertimbang (K-24..K-27)
- **roti tawar**: tepung terigu = 31.795,18 × 0.28 × (1 − 0.03) × 1.01 = 8.721,9260; gula = 31.795,18 × 0.03 × (1 − 0.03) × 1.0 = 925,2397; kemasan primer = 29.912,90 × 1.02 = 30.511,1613; karton = 29.912,90 × 0.05 = 1.495,6452.
- **makanan ringan goreng**: tepung terigu = 25.097,93 × 0.08 × (1 − 0.03) × 1.01 = 1.967,0753; gula = 25.097,93 × 0.01 × (1 − 0.03) × 1.0 = 243,4499; minyak goreng = 23.843,03 × 0.25 × 100/1000 × 1.02 = 607,9973; kemasan primer = 23.127,74 × 1.05 = 24.284,1290; karton = 23.127,74 × 0.025 = 578,1935.

| Bahan | Stok awal | Nilai awal | Pakai | Pakai bln berikut | Target akhir | Beli (satuan) | Harga | Beli (Rp) | Harga rata | Pakai (Rp) | Stok akhir | Nilai akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tepung terigu | 3.000,0000 | 29.400.000,00 | 10.689,0013 | 10.276,1358 | 3.314,8825 | 11.003,8838 | 10.000 | 110.038.838,18 | 9.957,1547 | 106.432.039,93 | 3.314,8825 | 33.006.798,26 |
| gula | 500,0000 | 7.500.000,00 | 1.168,6896 | 1.126,5047 | 545,0829 | 1.213,7725 | 15.000 | 18.206.587,41 | 15.000,0000 | 17.530.343,81 | 545,0829 | 8.176.243,60 |
| minyak goreng | 150,0000 | 2.850.000,00 | 607,9973 | 636,1904 | 143,6559 | 601,6532 | 20.000 | 12.033.064,78 | 19.800,4399 | 12.038.614,78 | 143,6559 | 2.844.450,01 |
| kemasan primer | 35.000,0000 | 16.800.000,00 | 54.795,2903 | 54.157,9770 | 34.940,6303 | 54.735,9206 | 500 | 27.367.960,31 | 492,1993 | 26.970.205,37 | 34.940,6303 | 17.197.754,94 |
| karton | 1.400,0000 | 5.600.000,00 | 2.073,8387 | 2.014,2097 | 1.299,4901 | 1.973,3288 | 4.000 | 7.893.315,30 | 4.000,0000 | 8.295.354,84 | 1.299,4901 | 5.197.960,46 |
Rumus: target = pakai bulan berikut × hari stok ÷ 31; beli = pakai + target − stok awal; harga rata = (nilai awal + beli Rp) ÷ (stok awal + beli). Pembelian bahan total = **175.539.765,99**; persediaan bahan akhir = **66.423.207,26**.

### 4.4 Energi proses (K-28)
- roti tawar: gas = 30.523,37 × 0.1 × 400/1000 × 5.000 × 1.005000000 = 6.135.197,50; listrik = 30.523,37 × 0.05 × 400/1000 × 1.500 × 1.005000000 = 920.279,62; jumlah 7.055.477,12.
- makanan ringan goreng: gas = 23.843,03 × 0.3 × 100/1000 × 5.000 × 1.005000000 = 3.594.337,21; listrik = 23.843,03 × 0.08 × 100/1000 × 1.500 × 1.005000000 = 287.546,98; jumlah 3.881.884,19.
- Energi total = 10.937.361,31.

### 4.5 SDM per kelompok (K-51..K-58)
| Kelompok | Dasar upah | Gaji+lembur | Upah harian | Borongan | THR akru | Bonus akru | BPJS (Kes/JHT/JKK/JKM/JP) | Biaya SDM | Utang gaji | Utang BPJS | THR dibayar | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.725.000,00 | 31.185.000,00 | 5.306.077,52 | 8.353.901,61 | 2.362.500,00 | 2.362.500,00 | 1.134.000,00/1.048.950,00/68.040,00/85.050,00/567.000,00 = 2.903.040,00 | 52.473.019,13 | 7.233.061,15 | 936.464,52 | 0,00 | 22.612.500,00 | 2.362.500,00 |
| TIDAK_LANGSUNG | 4.305.000,00 | 18.081.000,00 | 0,00 | 0,00 | 1.435.000,00 | 1.435.000,00 | 688.800,00/637.140,00/41.328,00/51.660,00/344.400,00 = 1.763.328,00 | 22.714.328,00 | 2.916.290,32 | 568.815,48 | 0,00 | 13.735.000,00 | 1.435.000,00 |
| STAF_PABRIK | 8.400.000,00 | 25.200.000,00 | 0,00 | 0,00 | 2.100.000,00 | 2.100.000,00 | 1.008.000,00/932.400,00/60.480,00/75.600,00/504.000,00 = 2.580.480,00 | 31.980.480,00 | 4.064.516,13 | 832.412,90 | 0,00 | 20.100.000,00 | 2.100.000,00 |
| JUAL | 6.300.000,00 | 31.500.000,00 | 0,00 | 0,00 | 2.625.000,00 | 2.625.000,00 | 1.260.000,00/1.165.500,00/75.600,00/94.500,00/630.000,00 = 3.225.600,00 | 39.975.600,00 | 5.080.645,16 | 1.040.516,13 | 0,00 | 25.125.000,00 | 2.625.000,00 |
| UMUM | 10.500.000,00 | 42.000.000,00 | 0,00 | 0,00 | 3.500.000,00 | 3.500.000,00 | 1.680.000,00/1.554.000,00/100.800,00/126.000,00/800.000,00 = 4.260.800,00 | 53.260.800,00 | 6.774.193,55 | 1.374.451,61 | 0,00 | 33.500.000,00 | 3.500.000,00 |
Dasar upah = (gaji pokok + tunjangan) × 1.05; gaji = orang × dasar × (1 + lembur); THR/bonus akru = orang × dasar ÷ 12; BPJS Kesehatan dan JP memakai min(dasar; batas) (UMUM: dasar 10.500.000,00 > batas JP 10.000.000). Upah harian LANGSUNG = jam orang oven 252,67 × 20.000 × 1,05 = 5.306.077,52; borongan = pak keluar kemas 53.040,65 × 150 × 1,05 = 8.353.901,61. Utang gaji = (gaji + harian + borongan) × 5 ÷ 31; utang BPJS = BPJS × 10 ÷ 31.

### 4.6 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
- oven lini 1 (PABRIK): harga awal 600.000.000,00, akum awal 300.000.000,00, AdP awal 0,00, capex 0,00, pindah dari AdP 0,00, penyusutan 5.000.000,00 → harga akhir 600.000.000,00, akum akhir 305.000.000,00, AdP akhir 0,00.
- mesin kemas baru (PABRIK): harga awal 0,00, akum awal 0,00, AdP awal 0,00, capex 100.000.000,00, pindah dari AdP 0,00, penyusutan 0,00 → harga akhir 0,00, akum akhir 0,00, AdP akhir 100.000.000,00.
- kendaraan distribusi (JUAL): harga awal 240.000.000,00, akum awal 96.000.000,00, AdP awal 0,00, capex 0,00, pindah dari AdP 0,00, penyusutan 2.000.000,00 → harga akhir 240.000.000,00, akum akhir 98.000.000,00, AdP akhir 0,00.
- peralatan kantor (UMUM): harga awal 36.000.000,00, akum awal 18.000.000,00, AdP awal 0,00, capex 0,00, pindah dari AdP 0,00, penyusutan 1.000.000,00 → harga akhir 36.000.000,00, akum akhir 19.000.000,00, AdP akhir 0,00.
- Sewa belum mulai (nol).
- Biaya dibayar di muka: awal 6.000.000,00 + bayar 12.000.000,00 − amortisasi 1.500.000,00 (= 6.000.000/12 + 12.000.000/12) = 16.500.000,00.
- Penyusutan pabrik (pool 3) = oven + mesin kemas + hak guna = 5.000.000,00; penyusutan JUAL 2.000.000,00; UMUM 1.000.000,00; **penyusutan total = 8.000.000,00** (K-101).

### 4.7 Pool overhead, faktor serap, alokasi (K-29..K-32)
| Pool | Nilai | Variabel | Tetap | Tetap terserap | Tidak terserap | Basis roti | Basis makanan ringan | Ke roti | Ke makanan ringan |
|---|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 22.714.328,00 | 0,00 | 22.714.328,00 | 21.702.241,00 | 1.012.087,00 | 373,9113 | 330,0378 | 11.527.414,94 | 10.174.826,05 |
| staf pabrik | 31.980.480,00 | 0,00 | 31.980.480,00 | 30.555.519,15 | 1.424.960,85 | 373,9113 | 330,0378 | 16.229.943,63 | 14.325.575,52 |
| penyusutan pabrik | 5.000.000,00 | 0,00 | 5.000.000,00 | 4.777.213,97 | 222.786,03 | 202,5989 | 177,3169 | 2.547.560,03 | 2.229.653,94 |
| listrik pabrik | 20.100.000,00 | 12.060.000,00 | 8.040.000,00 | 7.681.760,06 | 358.239,94 | 202,5989 | 177,3169 | 10.527.750,95 | 9.214.009,11 |
| air dan utilitas | 5.025.000,00 | 2.512.500,00 | 2.512.500,00 | 2.400.550,02 | 111.949,98 | 202,5989 | 177,3169 | 2.619.997,75 | 2.293.052,27 |
| pemeliharaan mesin | 8.040.000,00 | 3.216.000,00 | 4.824.000,00 | 4.609.056,04 | 214.943,96 | 202,5989 | 177,3169 | 4.172.892,43 | 3.652.163,61 |
| pemeliharaan bangunan | 3.015.000,00 | 0,00 | 3.015.000,00 | 2.880.660,02 | 134.339,98 | 300,0000 | 200,0000 | 1.728.396,01 | 1.152.264,01 |
| rumah tangga pabrik | 2.010.000,00 | 0,00 | 2.010.000,00 | 1.920.440,01 | 89.559,99 | 373,9113 | 330,0378 | 1.020.065,57 | 900.374,44 |
| mutu dan sanitasi | 4.020.000,00 | 0,00 | 4.020.000,00 | 3.840.880,03 | 179.119,97 | 29.912,9032 | 23.127,7419 | 2.166.110,01 | 1.674.770,02 |
| asuransi pabrik | 1.507.500,00 | 0,00 | 1.507.500,00 | 1.440.330,01 | 67.169,99 | 202,5989 | 177,3169 | 768.089,35 | 672.240,66 |
Pool tunai: listrik/air/pemeliharaan/RT/mutu/asuransi = dasar × 1.005000000. Beban kapasitas menganggur = Σ tetap × (1 − faktor serap) = **3.815.157,69**. Alokasi = (variabel + tetap terserap) × basis produk ÷ jumlah basis.

### 4.8 Upah langsung, biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)
Bagian bulanan LANGSUNG = biaya SDM LANGSUNG 52.473.019,13 − harian 5.306.077,52 − borongan 8.353.901,61 = 38.813.040,00, dibagi jam orang (total 703,95).
- **roti tawar**: upah borongan 29.912,90 × 150 × 1,05 = 4.711.282,26; harian 127,18 × 20.000 × 1,05 = 2.670.794,93; bulanan 38.813.040,00 × 373,91 ÷ 703,95 = 20.616.028,42; upah langsung = 27.998.105,61.
  - biaya produksi = bahan 121.724.315,61 + upah 27.998.105,61 + energi 7.055.477,12 + overhead 53.308.220,68 = **210.086.119,03**.
  - WIP akhir = 210.086.119,03 × 1 ÷ 31 = 6.776.971,58; biaya selesai = 210.086.119,03 + 6.000.000,00 − 6.776.971,58 = 209.309.147,45.
  - biaya per pak = (19.500.000,00 + 209.309.147,45) ÷ (3.000,00 + 29.912,90) = 6.951,9588; beban pokok = 30.000,00 × 6.951,9588 = 208.558.764,22; afkir = 300,00 × 6.951,9588 = 2.085.587,64; barang jadi akhir = 19.500.000,00 + 209.309.147,45 − 208.558.764,22 − 2.085.587,64 = 18.164.795,59.
- **makanan ringan goreng**: upah borongan 23.127,74 × 150 × 1,05 = 3.642.619,35; harian 125,49 × 20.000 × 1,05 = 2.635.282,59; bulanan 38.813.040,00 × 330,04 ÷ 703,95 = 18.197.011,58; upah langsung = 24.474.913,52.
  - biaya produksi = bahan 49.542.243,11 + upah 24.474.913,52 + energi 3.881.884,19 + overhead 46.288.929,62 = **124.187.970,44**.
  - WIP akhir = 124.187.970,44 × 2 ÷ 31 = 8.012.127,13; biaya selesai = 124.187.970,44 + 5.000.000,00 − 8.012.127,13 = 121.175.843,32.
  - biaya per pak = (28.000.000,00 + 121.175.843,32) ÷ (8.000,00 + 23.127,74) = 4.792,3760; beban pokok = 24.000,00 × 4.792,3760 = 115.017.023,95; afkir = 160,00 × 4.792,3760 = 766.780,16; barang jadi akhir = 28.000.000,00 + 121.175.843,32 − 115.017.023,95 − 766.780,16 = 33.392.039,21.
- **Beban pokok penjualan** = 323.575.788,16 + kapasitas menganggur 3.815.157,69 + afkir 2.852.367,80 + varians 0 = **330.243.313,66** (K-37).
- Persediaan = bahan 66.423.207,26 + WIP 14.789.098,71 + barang jadi 51.556.834,80 = 132.769.140,77 (K-94).

### 4.9 Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur = % × (kotor − potongan) | Neto |
|---|---|---|---|---|---|---|
| roti tawar | ritel modern | 12.000 × 15.000 = 180.000.000,00 | 18.000.000,00 | 1.800.000,00 | 8.100.000,00 | 152.100.000,00 |
| roti tawar | pasar tradisional | 18.000 × 14.000 = 252.000.000,00 | 12.600.000,00 | 0,00 | 9.576.000,00 | 229.824.000,00 |
| makanan ringan goreng | ritel modern | 15.000 × 10.000 = 150.000.000,00 | 15.000.000,00 | 750.000,00 | 2.700.000,00 | 131.550.000,00 |
| makanan ringan goreng | pasar tradisional | 9.000 × 9.500 = 85.500.000,00 | 4.275.000,00 | 0,00 | 812.250,00 | 80.412.750,00 |
Produk KW: roti tawar 1.882,27 × 0.5 × 3000 = 2.823.411,78; makanan ringan goreng 1.970,19 × 0.4 × 2000 = 1.576.149,97. **Pendapatan bersih** = neto ritel 283.650.000,00 + neto pasar 310.236.750,00 + KW 4.399.561,75 = **598.286.311,75**.

### 4.10 Beban penjualan (K-40..K-44, K-90, K-13)
- Pengiriman = ritel 27.000 × 300 + pasar 27.000 × 200 = 13.500.000,00.
- Komisi = neto pasar 310.236.750,00 × 2% = 6.204.735,00.
- Promosi = 15.000.000 × 1.005000000 = 15.075.000,00; listing = 5.000.000,00.
- Biaya tarik dan musnah retur = Σ volume × % retur × biaya/pak = 12000×0.05×500 + 18000×0.04×300 + 15000×0.02×500 + 9000×0.01×300 = 693.000,00.
- Piutang: ritel modern = 283.650.000,00 × (1 + 1.0 × 0,11) × 45 ÷ 31 = 457.042.500,00, cadangan × 2% = 9.140.850,00; pasar tradisional = 310.236.750,00 × (1 + 0.8 × 0,11) × 15 ÷ 31 = 163.324.637,42, cadangan × 3% = 4.899.739,12. Beban kerugian piutang = 14.040.589,12 − 13.800.000,00 = 240.589,12.
- SDM JUAL 39.975.600,00; penyusutan JUAL 2.000.000,00.
- **Beban penjualan** = 13.500.000,00 + 6.204.735,00 + 15.075.000,00 + 5.000.000,00 + 39.975.600,00 + 2.000.000,00 + 240.589,12 + 693.000,00 = **82.688.924,12**.

### 4.11 Beban umum, lain-lain, keuangan, pajak (K-45, K-57, K-63, K-65, K-70, K-83..K-87)
- Beban umum tunai = (6.000.000 + 10.000.000 + 1.000.000) × 1.005000000 = 17.085.000,00; SDM UMUM 53.260.800,00; penyusutan UMUM 1.000.000,00; imbalan kerja 3.000.000; amortisasi prepaid 1.500.000,00. **Beban umum = 75.845.800,00**.
- Lain-lain = laba pelepasan 0,00 + input lain-lain 0,00 − provisi 0 = **0,00**.
- Laba usaha = 598.286.311,75 − 330.243.313,66 − 82.688.924,12 − 75.845.800,00 + 0,00 = **109.508.273,97**; EBITDA = 109.508.273,97 + 8.000.000,00 = 117.508.273,97.
- Bunga kredit investasi = 500.000.000,00 × 12% ÷ 12 = 5.000.000,00; bunga rekening koran = 50.000.000,00 × 15% ÷ 12 = 625.000,00; bunga sewa 0,00; pendapatan bunga 200.000. **Beban keuangan bersih = 5.425.000,00**.
- Laba sebelum pajak = 109.508.273,97 − 5.425.000,00 = **104.083.273,97**.
- PPh: penghasilan kena pajak kumulatif = LSP kumulatif + koreksi kumulatif 2.000.000 = 106.083.273,97; PPh tahun berjalan = 106.083.273,97 × 22% = 23.338.320,27; beban pajak kini = 23.338.320,27 − 0 = **23.338.320,27**; pajak tangguhan 0.
- **Laba bersih = 80.744.953,70**; OCI 0; laba komprehensif = 80.744.953,70.
- Utang PPh = 0,00 + 23.338.320,27 − PPh 25 5.000.000 = **18.338.320,27** (K-84).

### 4.12 PPN (K-80..K-82)
- PPN keluaran = (neto ritel 283.650.000,00 × 1 + neto pasar 310.236.750,00 × 0,8 + KW 4.399.561,75) × 11% = 58.986.285,79.
- Dasar pembelian non-bahan = beban umum tunai 17.085.000,00 + pool 4–10 43.717.500,00 + energi 10.937.361,31 + kirim 13.500.000,00 + promosi 15.075.000,00 + listing 5.000.000,00 + retur 693.000,00 = **106.007.861,31**.
- PPN masukan = (bahan 175.539.765,99 + non-bahan 106.007.861,31 + capex 100.000.000,00) × 11% × 90% = 37.773.215,10.
- Setoran = saldo kurang bayar awal 15.000.000,00. Saldo PPN = 15.000.000,00 + 58.986.285,79 − 37.773.215,10 − 15.000.000,00 = **21.213.070,69** (kurang bayar bila positif).

### 4.13 Modal kerja (K-90..K-96)
- Utang usaha bahan = 175.539.765,99 × 1,099 × 30 ÷ 31 = 186.695.034,99.
- Utang lain-lain = 106.007.861,31 × 1,099 × 20 ÷ 31 = 75.162.993,28.
- Akrual = (17.085.000,00 + 43.717.500,00 + 10.937.361,31) × 5 ÷ 31 = 11.570.945,37.
- Liabilitas imbalan = 120.000.000,00 + 3.000.000 − pesangon 0,00 = 123.000.000,00.
- **Aset modal kerja** = piutang 620.367.137,42 − cadangan 14.040.589,12 + persediaan 132.769.140,77 + prepaid 16.500.000,00 + PPN lebih bayar 0,00 + PPh lebih bayar 0,00 = **755.595.689,07**.
- **Liabilitas modal kerja** = utang bahan 186.695.034,99 + utang lain 75.162.993,28 + akrual 11.570.945,37 + THR 115.072.500,00 + gaji 26.068.706,31 + BPJS 4.752.660,65 + bonus 12.022.500,00 + imbalan 123.000.000,00 + utang PPh 18.338.320,27 + utang PPN 21.213.070,69 = **593.896.731,56**.

### 4.14 Arus kas dan rekening koran (K-103, K-71)
- Operasi = laba bersih 80.744.953,70 + penyusutan 8.000.000,00 − laba pelepasan 0,00 − kenaikan aset MK (755.595.689,07 − 722.850.000,00) + kenaikan liabilitas MK (593.896.731,56 − 536.350.000,00) = **113.545.996,19**.
- Investasi = hasil pelepasan 0,00 − capex 100.000.000,00 = **-100.000.000,00**.
- Pendanaan sebelum revolver = − angsuran 10.000.000 − pokok sewa 0,00 − dividen 0,00 = **-10.000.000,00**.
- Kas sebelum revolver = 300.000.000,00 + 113.545.996,19 + -100.000.000,00 + -10.000.000,00 = 303.545.996,19; kas minimum 150.000.000; saldo revolver awal 50.000.000,00; plafon 200.000.000 → kelebihan 153.545.996,19 melunasi revolver sebesar min(kelebihan; saldo) = 50.000.000,00.
- Pendanaan = -10.000.000,00 + -50.000.000,00 = **-60.000.000,00**; arus kas bersih = -46.454.003,81; **kas akhir = 253.545.996,19**; saldo rekening koran akhir 0,00; kredit investasi akhir 490.000.000,00.
- Pemeriksaan metode langsung: kas awal 300.000.000,00 + penerimaan 647.105.460,12 − pengeluaran 693.559.463,94 = 253.545.996,19 (selisih 0,00).

### 4.15 Neraca (K-102)
- Jumlah aset = kas 253.545.996,19 + aset MK 755.595.689,07 + nilai buku aset tetap (876.000.000,00 − 422.000.000,00) + AdP 100.000.000,00 + hak guna 0,00 = **1.563.141.685,25**.
- Jumlah liabilitas = liabilitas MK 593.896.731,56 + kredit investasi 490.000.000,00 + rekening koran 0,00 + liabilitas sewa 0,00 = **1.083.896.731,56**.
- Ekuitas = modal 300.000.000 + saldo laba (98.500.000,00 + 80.744.953,70 − dividen 0,00 = 179.244.953,70) + OCI 0 = **479.244.953,70**.
- Aset − (liabilitas + ekuitas) = 0,00.

## 5. Hitungan tangan Februari 2027 (2027-02, 28 hari)

Indeks inflasi = 1.010025000 (K-07); indeks upah = 1.05.

### 5.1 Rencana barang jadi dan alur unit (K-23, K-21)
- **roti tawar**: jual = 27.000,00; target stok akhir = jual bulan berikut 33.000 × 3 ÷ 28 = 3.535,71; dihapus = stok awal 2.612,90 × 10% = 261,29; produksi = 27.000,00 + 3.535,71 + 261,29 − 2.612,90 = **28.184,10** pak bagus; stok akhir = 3.535,71.
  - unit masuk kemas = 28.184,10 ÷ (1 − 0.02) = 28.759,29 (= keluar oven); unit masuk oven = 28.759,29 ÷ (1 − 0.04) = 29.957,59 (= masuk campur); reject total = 29.957,59 − 28.184,10 = 1.773,49.
- **makanan ringan goreng**: jual = 21.600,00; target stok akhir = jual bulan berikut 26.400 × 10 ÷ 28 = 9.428,57; dihapus = stok awal 6.967,74 × 2% = 139,35; produksi = 21.600,00 + 9.428,57 + 139,35 − 6.967,74 = **24.200,18** pak bagus; stok akhir = 9.428,57.
  - unit masuk kemas = 24.200,18 ÷ (1 − 0.03) = 24.948,64 (= keluar oven); unit masuk oven = 24.948,64 ÷ (1 − 0.05) = 26.261,73 (= masuk campur); reject total = 26.261,73 − 24.200,18 = 2.061,55.

### 5.2 Jam, utilisasi, faktor serap (K-20, K-22, K-31)
Hari kerja = 28 − 5 = 23. Jam tersedia: campur = 23 × 2 × 8 × 1 × (1 − 0.0) = 368,00; oven = 23 × 2 × 8 × 1 × (1 − 0.1) = 331,20; kemas = 23 × 2 × 8 × 1 × (1 − 0.0) = 368,00.
- campur: jam mesin = 29.957,59 × 0.0007 + 26.261,73 × 0.0004 = 31,48; utilisasi = 31,48 ÷ 368,00 = 8.553%
- oven: jam mesin = 29.957,59 × 0.005 + 26.261,73 × 0.006 = 307,36; utilisasi = 307,36 ÷ 331,20 = 92.8%
- kemas: jam mesin = 28.759,29 × 0.0007 + 24.948,64 × 0.0007 = 37,60; utilisasi = 37,60 ÷ 368,00 = 10.22%
- Utilisasi penentu = 92.8%; faktor serap = min(1; 92.8% ÷ 90%) = **1.0000000000**.
- Jam mesin per produk: roti tawar 190,89; makanan ringan goreng 185,54. Jam orang per produk (semua stasiun): roti tawar = 29.957,59×0.002 + 29.957,59×0.004 + 28.759,29×0.006 = 352,30; makanan ringan goreng = 26.261,73×0.0015 + 26.261,73×0.005 + 24.948,64×0.007 = 345,34. Jam orang oven (basis JAM): roti tawar 119,83; makanan ringan goreng 131,31.

### 5.3 Bahan: pemakaian, pembelian, rata-rata tertimbang (K-24..K-27)
- **roti tawar**: tepung terigu = 29.957,59 × 0.28 × (1 − 0.03) × 1.01 = 8.217,8465; gula = 29.957,59 × 0.03 × (1 − 0.03) × 1.0 = 871,7659; kemasan primer = 28.184,10 × 1.02 = 28.747,7834; karton = 28.184,10 × 0.05 = 1.409,2051.
- **makanan ringan goreng**: tepung terigu = 26.261,73 × 0.08 × (1 − 0.03) × 1.01 = 2.058,2894; gula = 26.261,73 × 0.01 × (1 − 0.03) × 1.0 = 254,7388; minyak goreng = 24.948,64 × 0.25 × 100/1000 × 1.02 = 636,1904; kemasan primer = 24.200,18 × 1.05 = 25.410,1935; karton = 24.200,18 × 0.025 = 605,0046.

| Bahan | Stok awal | Nilai awal | Pakai | Pakai bln berikut | Target akhir | Beli (satuan) | Harga | Beli (Rp) | Harga rata | Pakai (Rp) | Stok akhir | Nilai akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tepung terigu | 3.314,8825 | 33.006.798,26 | 10.276,1358 | 11.809,2015 | 4.217,5720 | 11.178,8253 | 10.500 | 117.377.665,34 | 10.375,8449 | 106.623.591,15 | 4.217,5720 | 43.760.872,44 |
| gula | 545,0829 | 8.176.243,60 | 1.126,5047 | 1.291,3549 | 691,7973 | 1.273,2190 | 15.000 | 19.098.285,27 | 15.000,0000 | 16.897.570,10 | 691,7973 | 10.376.958,77 |
| minyak goreng | 143,6559 | 2.844.450,01 | 636,1904 | 674,9910 | 168,7478 | 661,2823 | 20.000 | 13.225.645,37 | 19.964,3849 | 12.701.150,25 | 168,7478 | 3.368.945,13 |
| kemasan primer | 34.940,6303 | 17.197.754,94 | 54.157,9770 | 60.631,5691 | 43.308,2637 | 62.525,6103 | 500 | 31.262.805,16 | 497,2035 | 26.927.537,99 | 43.308,2637 | 21.533.022,11 |
| karton | 1.299,4901 | 5.197.960,46 | 2.014,2097 | 2.292,4735 | 1.637,4811 | 2.352,2006 | 4.000 | 9.408.802,54 | 4.000,0000 | 8.056.838,71 | 1.637,4811 | 6.549.924,29 |
Rumus: target = pakai bulan berikut × hari stok ÷ 28; beli = pakai + target − stok awal; harga rata = (nilai awal + beli Rp) ÷ (stok awal + beli). Pembelian bahan total = **190.373.203,68**; persediaan bahan akhir = **85.589.722,74**.

### 5.4 Energi proses (K-28)
- roti tawar: gas = 28.759,29 × 0.1 × 400/1000 × 5.000 × 1.010025000 = 5.809.519,80; listrik = 28.759,29 × 0.05 × 400/1000 × 1.500 × 1.010025000 = 871.427,97; jumlah 6.680.947,77.
- makanan ringan goreng: gas = 24.948,64 × 0.3 × 100/1000 × 5.000 × 1.010025000 = 3.779.813,07; listrik = 24.948,64 × 0.08 × 100/1000 × 1.500 × 1.010025000 = 302.385,05; jumlah 4.082.198,11.
- Energi total = 10.763.145,88.

### 5.5 SDM per kelompok (K-51..K-58)
| Kelompok | Dasar upah | Gaji+lembur | Upah harian | Borongan | THR akru | Bonus akru | BPJS (Kes/JHT/JKK/JKM/JP) | Biaya SDM | Utang gaji | Utang BPJS | THR dibayar | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.725.000,00 | 31.185.000,00 | 5.273.919,29 | 8.250.525,00 | 2.362.500,00 | 2.362.500,00 | 1.134.000,00/1.048.950,00/68.040,00/85.050,00/567.000,00 = 2.903.040,00 | 52.337.484,29 | 7.983.829,34 | 1.036.800,00 | 0,00 | 24.975.000,00 | 4.725.000,00 |
| TIDAK_LANGSUNG | 4.305.000,00 | 18.081.000,00 | 0,00 | 0,00 | 1.435.000,00 | 1.435.000,00 | 688.800,00/637.140,00/41.328,00/51.660,00/344.400,00 = 1.763.328,00 | 22.714.328,00 | 3.228.750,00 | 629.760,00 | 0,00 | 15.170.000,00 | 2.870.000,00 |
| STAF_PABRIK | 8.400.000,00 | 25.200.000,00 | 0,00 | 0,00 | 2.100.000,00 | 2.100.000,00 | 1.008.000,00/932.400,00/60.480,00/75.600,00/504.000,00 = 2.580.480,00 | 31.980.480,00 | 4.500.000,00 | 921.600,00 | 0,00 | 22.200.000,00 | 4.200.000,00 |
| JUAL | 6.300.000,00 | 31.500.000,00 | 0,00 | 0,00 | 2.625.000,00 | 2.625.000,00 | 1.260.000,00/1.165.500,00/75.600,00/94.500,00/630.000,00 = 3.225.600,00 | 39.975.600,00 | 5.625.000,00 | 1.152.000,00 | 0,00 | 27.750.000,00 | 5.250.000,00 |
| UMUM | 10.500.000,00 | 42.000.000,00 | 0,00 | 0,00 | 3.500.000,00 | 3.500.000,00 | 1.680.000,00/1.554.000,00/100.800,00/126.000,00/800.000,00 = 4.260.800,00 | 53.260.800,00 | 7.500.000,00 | 1.521.714,29 | 0,00 | 37.000.000,00 | 7.000.000,00 |
Dasar upah = (gaji pokok + tunjangan) × 1.05; gaji = orang × dasar × (1 + lembur); THR/bonus akru = orang × dasar ÷ 12; BPJS Kesehatan dan JP memakai min(dasar; batas) (UMUM: dasar 10.500.000,00 > batas JP 10.000.000). Upah harian LANGSUNG = jam orang oven 251,14 × 20.000 × 1,05 = 5.273.919,29; borongan = pak keluar kemas 52.384,29 × 150 × 1,05 = 8.250.525,00. Utang gaji = (gaji + harian + borongan) × 5 ÷ 28; utang BPJS = BPJS × 10 ÷ 28.

### 5.6 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
- oven lini 1 (PABRIK): harga awal 600.000.000,00, akum awal 305.000.000,00, AdP awal 0,00, capex 0,00, pindah dari AdP 0,00, penyusutan 5.000.000,00 → harga akhir 600.000.000,00, akum akhir 310.000.000,00, AdP akhir 0,00.
- mesin kemas baru (PABRIK): harga awal 0,00, akum awal 0,00, AdP awal 100.000.000,00, capex 50.000.000,00, pindah dari AdP 150.000.000,00, penyusutan 2.000.000,00 → harga akhir 150.000.000,00, akum akhir 2.000.000,00, AdP akhir 0,00.
- kendaraan distribusi (JUAL): harga awal 240.000.000,00, akum awal 98.000.000,00, AdP awal 0,00, capex 0,00, pindah dari AdP 0,00, penyusutan 2.000.000,00 → harga akhir 240.000.000,00, akum akhir 100.000.000,00, AdP akhir 0,00.
- peralatan kantor (UMUM): harga awal 36.000.000,00, akum awal 19.000.000,00, AdP awal 0,00, capex 0,00, pindah dari AdP 0,00, penyusutan 1.000.000,00 → harga akhir 36.000.000,00, akum akhir 20.000.000,00, AdP akhir 0,00.
- Sewa: PV = 10.000.000 × (1 − 1,01^−24) ÷ 0,01 × 1,01 = 214.558.211,30; aset hak guna dan liabilitas naik 214.558.211,30; bunga 0; bayar 10.000.000 → liabilitas akhir 204.558.211,30; penyusutan hak guna = 214.558.211,30 ÷ 24 = 8.939.925,47; aset hak guna akhir 205.618.285,83; porsi pokok (pendanaan) = 10.000.000,00.
- Biaya dibayar di muka: awal 16.500.000,00 + bayar 0,00 − amortisasi 1.500.000,00 (= 6.000.000/12 + 12.000.000/12) = 15.000.000,00.
- Penyusutan pabrik (pool 3) = oven + mesin kemas + hak guna = 15.939.925,47; penyusutan JUAL 2.000.000,00; UMUM 1.000.000,00; **penyusutan total = 18.939.925,47** (K-101).

### 5.7 Pool overhead, faktor serap, alokasi (K-29..K-32)
| Pool | Nilai | Variabel | Tetap | Tetap terserap | Tidak terserap | Basis roti | Basis makanan ringan | Ke roti | Ke makanan ringan |
|---|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 22.714.328,00 | 0,00 | 22.714.328,00 | 22.714.328,00 | 0,00 | 352,3013 | 345,3418 | 11.470.460,29 | 11.243.867,71 |
| staf pabrik | 31.980.480,00 | 0,00 | 31.980.480,00 | 31.980.480,00 | 0,00 | 352,3013 | 345,3418 | 16.149.754,72 | 15.830.725,28 |
| penyusutan pabrik | 15.939.925,47 | 0,00 | 15.939.925,47 | 15.939.925,47 | 0,00 | 190,8898 | 185,5391 | 8.083.249,58 | 7.856.675,90 |
| listrik pabrik | 20.200.500,00 | 12.120.300,00 | 8.080.200,00 | 8.080.200,00 | 0,00 | 190,8898 | 185,5391 | 10.243.817,22 | 9.956.682,78 |
| air dan utilitas | 5.050.125,00 | 2.525.062,50 | 2.525.062,50 | 2.525.062,50 | 0,00 | 190,8898 | 185,5391 | 2.560.954,31 | 2.489.170,69 |
| pemeliharaan mesin | 8.080.200,00 | 3.232.080,00 | 4.848.120,00 | 4.848.120,00 | 0,00 | 190,8898 | 185,5391 | 4.097.526,89 | 3.982.673,11 |
| pemeliharaan bangunan | 3.030.075,00 | 0,00 | 3.030.075,00 | 3.030.075,00 | 0,00 | 300,0000 | 200,0000 | 1.818.045,00 | 1.212.030,00 |
| rumah tangga pabrik | 2.020.050,00 | 0,00 | 2.020.050,00 | 2.020.050,00 | 0,00 | 352,3013 | 345,3418 | 1.020.100,76 | 999.949,24 |
| mutu dan sanitasi | 4.040.100,00 | 0,00 | 4.040.100,00 | 4.040.100,00 | 0,00 | 28.184,1014 | 24.200,1843 | 2.173.678,35 | 1.866.421,65 |
| asuransi pabrik | 1.515.037,50 | 0,00 | 1.515.037,50 | 1.515.037,50 | 0,00 | 190,8898 | 185,5391 | 768.286,29 | 746.751,21 |
Pool tunai: listrik/air/pemeliharaan/RT/mutu/asuransi = dasar × 1.010025000. Beban kapasitas menganggur = Σ tetap × (1 − faktor serap) = **0,00**. Alokasi = (variabel + tetap terserap) × basis produk ÷ jumlah basis.

### 5.8 Upah langsung, biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)
Bagian bulanan LANGSUNG = biaya SDM LANGSUNG 52.337.484,29 − harian 5.273.919,29 − borongan 8.250.525,00 = 38.813.040,00, dibagi jam orang (total 697,64).
- **roti tawar**: upah borongan 28.184,10 × 150 × 1,05 = 4.438.995,97; harian 119,83 × 20.000 × 1,05 = 2.516.437,62; bulanan 38.813.040,00 × 352,30 ÷ 697,64 = 19.600.114,69; upah langsung = 26.555.548,28.
  - biaya produksi = bahan 118.273.908,44 + upah 26.555.548,28 + energi 6.680.947,77 + overhead 58.385.873,40 = **209.896.277,88**.
  - WIP akhir = 209.896.277,88 × 1 ÷ 28 = 7.496.295,64; biaya selesai = 209.896.277,88 + 6.776.971,58 − 7.496.295,64 = 209.176.953,83.
  - biaya per pak = (18.164.795,59 + 209.176.953,83) ÷ (2.612,90 + 28.184,10) = 7.381,9435; beban pokok = 27.000,00 × 7.381,9435 = 199.312.475,75; afkir = 261,29 × 7.381,9435 = 1.928.830,41; barang jadi akhir = 18.164.795,59 + 209.176.953,83 − 199.312.475,75 − 1.928.830,41 = 26.100.443,25.
- **makanan ringan goreng**: upah borongan 24.200,18 × 150 × 1,05 = 3.811.529,03; harian 131,31 × 20.000 × 1,05 = 2.757.481,67; bulanan 38.813.040,00 × 345,34 ÷ 697,64 = 19.212.925,31; upah langsung = 25.781.936,01.
  - biaya produksi = bahan 52.932.779,77 + upah 25.781.936,01 + energi 4.082.198,11 + overhead 56.184.947,57 = **138.981.861,46**.
  - WIP akhir = 138.981.861,46 × 2 ÷ 28 = 9.927.275,82; biaya selesai = 138.981.861,46 + 8.012.127,13 − 9.927.275,82 = 137.066.712,77.
  - biaya per pak = (33.392.039,21 + 137.066.712,77) ÷ (6.967,74 + 24.200,18) = 5.469,0437; beban pokok = 21.600,00 × 5.469,0437 = 118.131.344,74; afkir = 139,35 × 5.469,0437 = 762.137,71; barang jadi akhir = 33.392.039,21 + 137.066.712,77 − 118.131.344,74 − 762.137,71 = 51.565.269,53.
- **Beban pokok penjualan** = 317.443.820,50 + kapasitas menganggur 0,00 + afkir 2.690.968,12 + varians 0 = **320.134.788,61** (K-37).
- Persediaan = bahan 85.589.722,74 + WIP 17.423.571,46 + barang jadi 77.665.712,78 = 180.679.006,98 (K-94).

### 5.9 Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur = % × (kotor − potongan) | Neto |
|---|---|---|---|---|---|---|
| roti tawar | ritel modern | 10.800 × 15.000 = 162.000.000,00 | 16.200.000,00 | 1.620.000,00 | 7.290.000,00 | 136.890.000,00 |
| roti tawar | pasar tradisional | 16.200 × 14.000 = 226.800.000,00 | 11.340.000,00 | 0,00 | 8.618.400,00 | 206.841.600,00 |
| makanan ringan goreng | ritel modern | 13.500 × 10.000 = 135.000.000,00 | 13.500.000,00 | 675.000,00 | 2.430.000,00 | 118.395.000,00 |
| makanan ringan goreng | pasar tradisional | 8.100 × 9.500 = 76.950.000,00 | 3.847.500,00 | 0,00 | 731.025,00 | 72.371.475,00 |
Produk KW: roti tawar 1.773,49 × 0.5 × 3000 = 2.660.234,06; makanan ringan goreng 2.061,55 × 0.4 × 2000 = 1.649.236,65. **Pendapatan bersih** = neto ritel 255.285.000,00 + neto pasar 279.213.075,00 + KW 4.309.470,71 = **538.807.545,71**.

### 5.10 Beban penjualan (K-40..K-44, K-90, K-13)
- Pengiriman = ritel 24.300 × 300 + pasar 24.300 × 200 = 12.150.000,00.
- Komisi = neto pasar 279.213.075,00 × 2% = 5.584.261,50.
- Promosi = 15.000.000 × 1.010025000 = 15.150.375,00; listing = 5.000.000,00.
- Biaya tarik dan musnah retur = Σ volume × % retur × biaya/pak = 10800×0.05×500 + 16200×0.04×300 + 13500×0.02×500 + 8100×0.01×300 = 623.700,00.
- Piutang: ritel modern = 255.285.000,00 × (1 + 1.0 × 0,11) × 45 ÷ 28 = 455.410.205,36, cadangan × 2% = 9.108.204,11; pasar tradisional = 279.213.075,00 × (1 + 0.8 × 0,11) × 15 ÷ 28 = 162.741.335,14, cadangan × 3% = 4.882.240,05. Beban kerugian piutang = 13.990.444,16 − 14.040.589,12 = -50.144,96.
- SDM JUAL 39.975.600,00; penyusutan JUAL 2.000.000,00.
- **Beban penjualan** = 12.150.000,00 + 5.584.261,50 + 15.150.375,00 + 5.000.000,00 + 39.975.600,00 + 2.000.000,00 + -50.144,96 + 623.700,00 = **80.433.791,54**.

### 5.11 Beban umum, lain-lain, keuangan, pajak (K-45, K-57, K-63, K-65, K-70, K-83..K-87)
- Beban umum tunai = (6.000.000 + 10.000.000 + 1.000.000) × 1.010025000 = 17.170.425,00; SDM UMUM 53.260.800,00; penyusutan UMUM 1.000.000,00; imbalan kerja 3.000.000; amortisasi prepaid 1.500.000,00. **Beban umum = 75.931.225,00**.
- Lain-lain = laba pelepasan 0,00 + input lain-lain 1.000.000,00 − provisi 0 = **1.000.000,00**.
- Laba usaha = 538.807.545,71 − 320.134.788,61 − 80.433.791,54 − 75.931.225,00 + 1.000.000,00 = **63.307.740,56**; EBITDA = 63.307.740,56 + 18.939.925,47 = 82.247.666,03.
- Bunga kredit investasi = 490.000.000,00 × 12% ÷ 12 = 4.900.000,00; bunga rekening koran = 0,00 × 15% ÷ 12 = 0,00; bunga sewa 0,00; pendapatan bunga 200.000. **Beban keuangan bersih = 4.700.000,00**.
- Laba sebelum pajak = 63.307.740,56 − 4.700.000,00 = **58.607.740,56**.
- PPh: penghasilan kena pajak kumulatif = LSP kumulatif + koreksi kumulatif 4.000.000 = 166.691.014,53; PPh tahun berjalan = 166.691.014,53 × 22% = 36.672.023,20; beban pajak kini = 36.672.023,20 − 23.338.320,27 = **13.333.702,92**; pajak tangguhan 0.
- **Laba bersih = 45.274.037,64**; OCI 0; laba komprehensif = 45.274.037,64.
- Utang PPh = 18.338.320,27 + 13.333.702,92 − PPh 25 5.000.000 = **26.672.023,20** (K-84).

### 5.12 PPN (K-80..K-82)
- PPN keluaran = (neto ritel 255.285.000,00 × 1 + neto pasar 279.213.075,00 × 0,8 + KW 4.309.470,71) × 11% = 53.126.142,38.
- Dasar pembelian non-bahan = beban umum tunai 17.170.425,00 + pool 4–10 43.936.087,50 + energi 10.763.145,88 + kirim 12.150.000,00 + promosi 15.150.375,00 + listing 5.000.000,00 + retur 623.700,00 = **104.793.733,38**.
- PPN masukan = (bahan 190.373.203,68 + non-bahan 104.793.733,38 + capex 50.000.000,00) × 11% × 90% = 34.171.526,77.
- Setoran = saldo kurang bayar awal 21.213.070,69. Saldo PPN = 21.213.070,69 + 53.126.142,38 − 34.171.526,77 − 21.213.070,69 = **18.954.615,61** (kurang bayar bila positif).

### 5.13 Modal kerja (K-90..K-96)
- Utang usaha bahan = 190.373.203,68 × 1,099 × 30 ÷ 28 = 224.164.447,34.
- Utang lain-lain = 104.793.733,38 × 1,099 × 20 ÷ 28 = 82.263.080,70.
- Akrual = (17.170.425,00 + 43.936.087,50 + 10.763.145,88) × 5 ÷ 28 = 12.833.867,57.
- Liabilitas imbalan = 123.000.000,00 + 3.000.000 − pesangon 5.000.000,00 = 121.000.000,00.
- **Aset modal kerja** = piutang 618.151.540,50 − cadangan 13.990.444,16 + persediaan 180.679.006,98 + prepaid 15.000.000,00 + PPN lebih bayar 0,00 + PPh lebih bayar 0,00 = **799.840.103,32**.
- **Liabilitas modal kerja** = utang bahan 224.164.447,34 + utang lain 82.263.080,70 + akrual 12.833.867,57 + THR 127.095.000,00 + gaji 28.837.579,34 + BPJS 5.261.874,29 + bonus 24.045.000,00 + imbalan 121.000.000,00 + utang PPh 26.672.023,20 + utang PPN 18.954.615,61 = **671.127.488,04**.

### 5.14 Arus kas dan rekening koran (K-103, K-71)
- Operasi = laba bersih 45.274.037,64 + penyusutan 18.939.925,47 − laba pelepasan 0,00 − kenaikan aset MK (799.840.103,32 − 755.595.689,07) + kenaikan liabilitas MK (671.127.488,04 − 593.896.731,56) = **97.200.305,34**.
- Investasi = hasil pelepasan 0,00 − capex 50.000.000,00 = **-50.000.000,00**.
- Pendanaan sebelum revolver = − angsuran 10.000.000 − pokok sewa 10.000.000,00 − dividen 0,00 = **-20.000.000,00**.
- Kas sebelum revolver = 253.545.996,19 + 97.200.305,34 + -50.000.000,00 + -20.000.000,00 = 280.746.301,52; kas minimum 150.000.000; saldo revolver awal 0,00; plafon 200.000.000 → kelebihan, tetapi saldo revolver 0, tidak ada pelunasan.
- Pendanaan = -20.000.000,00 + 0,00 = **-20.000.000,00**; arus kas bersih = 27.200.305,34; **kas akhir = 280.746.301,52**; saldo rekening koran akhir 0,00; kredit investasi akhir 480.000.000,00.
- Pemeriksaan metode langsung: kas awal 253.545.996,19 + penerimaan 595.349.285,01 − pengeluaran 568.148.979,67 = 280.746.301,52 (selisih 0,00).

### 5.15 Neraca (K-102)
- Jumlah aset = kas 280.746.301,52 + aset MK 799.840.103,32 + nilai buku aset tetap (1.026.000.000,00 − 432.000.000,00) + AdP 0,00 + hak guna 205.618.285,83 = **1.880.204.690,67**.
- Jumlah liabilitas = liabilitas MK 671.127.488,04 + kredit investasi 480.000.000,00 + rekening koran 0,00 + liabilitas sewa 204.558.211,30 = **1.355.685.699,34**.
- Ekuitas = modal 300.000.000 + saldo laba (179.244.953,70 + 45.274.037,64 − dividen 0,00 = 224.518.991,33) + OCI 0 = **524.518.991,33**.
- Aset − (liabilitas + ekuitas) = 0,00.

## 6. Hitungan tangan Maret 2027 (2027-03, 31 hari)

Indeks inflasi = 1.015075125 (K-07); indeks upah = 1.05.

### 6.1 Rencana barang jadi dan alur unit (K-23, K-21)
- **roti tawar**: jual = 33.000,00; target stok akhir = jual bulan berikut 33.000 × 3 ÷ 31 = 3.193,55; dihapus = stok awal 3.535,71 × 10% = 353,57; produksi = 33.000,00 + 3.193,55 + 353,57 − 3.535,71 = **33.011,41** pak bagus; stok akhir = 3.193,55.
  - unit masuk kemas = 33.011,41 ÷ (1 − 0.02) = 33.685,11 (= keluar oven); unit masuk oven = 33.685,11 ÷ (1 − 0.04) = 35.088,65 (= masuk campur); reject total = 35.088,65 − 33.011,41 = 2.077,25.
- **makanan ringan goreng**: jual = 26.400,00; target stok akhir = jual bulan berikut 26.400 × 10 ÷ 31 = 8.516,13; dihapus = stok awal 9.428,57 × 2% = 188,57; produksi = 26.400,00 + 8.516,13 + 188,57 − 9.428,57 = **25.676,13** pak bagus; stok akhir = 8.516,13.
  - unit masuk kemas = 25.676,13 ÷ (1 − 0.03) = 26.470,24 (= keluar oven); unit masuk oven = 26.470,24 ÷ (1 − 0.05) = 27.863,41 (= masuk campur); reject total = 27.863,41 − 25.676,13 = 2.187,28.

### 6.2 Jam, utilisasi, faktor serap (K-20, K-22, K-31)
Hari kerja = 31 − 5 = 26. Jam tersedia: campur = 26 × 2 × 8 × 1 × (1 − 0.0) = 416,00; oven = 26 × 2 × 8 × 1 × (1 − 0.1) = 374,40; kemas = 26 × 2 × 8 × 1 × (1 − 0.0) = 416,00.
- campur: jam mesin = 35.088,65 × 0.0007 + 27.863,41 × 0.0004 = 35,71; utilisasi = 35,71 ÷ 416,00 = 8.584%
- oven: jam mesin = 35.088,65 × 0.005 + 27.863,41 × 0.006 = 342,62; utilisasi = 342,62 ÷ 374,40 = 91.51%
- kemas: jam mesin = 33.685,11 × 0.0007 + 26.470,24 × 0.0007 = 42,11; utilisasi = 42,11 ÷ 416,00 = 10.12%
- Utilisasi penentu = 91.51%; faktor serap = min(1; 91.51% ÷ 90%) = **1.0000000000**.
- Jam mesin per produk: roti tawar 223,58; makanan ringan goreng 196,85. Jam orang per produk (semua stasiun): roti tawar = 35.088,65×0.002 + 35.088,65×0.004 + 33.685,11×0.006 = 412,64; makanan ringan goreng = 27.863,41×0.0015 + 27.863,41×0.005 + 26.470,24×0.007 = 366,40. Jam orang oven (basis JAM): roti tawar 140,35; makanan ringan goreng 139,32.

### 6.3 Bahan: pemakaian, pembelian, rata-rata tertimbang (K-24..K-27)
- **roti tawar**: tepung terigu = 35.088,65 × 0.28 × (1 − 0.03) × 1.01 = 9.625,3792; gula = 35.088,65 × 0.03 × (1 − 0.03) × 1.0 = 1.021,0798; kemasan primer = 33.011,41 × 1.02 = 33.671,6336; karton = 33.011,41 × 0.05 = 1.650,5703.
- **makanan ringan goreng**: tepung terigu = 27.863,41 × 0.08 × (1 − 0.03) × 1.01 = 2.183,8223; gula = 27.863,41 × 0.01 × (1 − 0.03) × 1.0 = 270,2750; minyak goreng = 26.470,24 × 0.25 × 100/1000 × 1.02 = 674,9910; kemasan primer = 25.676,13 × 1.05 = 26.959,9355; karton = 25.676,13 × 0.025 = 641,9032.

| Bahan | Stok awal | Nilai awal | Pakai | Pakai bln berikut | Target akhir | Beli (satuan) | Harga | Beli (Rp) | Harga rata | Pakai (Rp) | Stok akhir | Nilai akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tepung terigu | 4.217,5720 | 43.760.872,44 | 11.809,2015 | 11.809,2015 | 3.809,4198 | 11.401,0494 | 10.500 | 119.711.018,52 | 10.466,4738 | 123.600.698,04 | 3.809,4198 | 39.871.192,92 |
| gula | 691,7973 | 10.376.958,77 | 1.291,3549 | 1.291,3549 | 624,8491 | 1.224,4067 | 15.000 | 18.366.101,22 | 15.000,0000 | 19.370.323,04 | 624,8491 | 9.372.736,95 |
| minyak goreng | 168,7478 | 3.368.945,13 | 674,9910 | 674,9910 | 152,4173 | 658,6606 | 20.000 | 13.173.211,86 | 19.992,7364 | 13.494.917,54 | 152,4173 | 3.047.239,45 |
| kemasan primer | 43.308,2637 | 21.533.022,11 | 60.631,5691 | 60.631,5691 | 39.117,1414 | 56.440,4468 | 500 | 28.220.223,42 | 498,7859 | 30.242.168,85 | 39.117,1414 | 19.511.076,68 |
| karton | 1.637,4811 | 6.549.924,29 | 2.292,4735 | 2.292,4735 | 1.479,0152 | 2.134,0076 | 4.000 | 8.536.030,37 | 4.000,0000 | 9.169.894,01 | 1.479,0152 | 5.916.060,65 |
Rumus: target = pakai bulan berikut × hari stok ÷ 31; beli = pakai + target − stok awal; harga rata = (nilai awal + beli Rp) ÷ (stok awal + beli). Pembelian bahan total = **188.006.585,39**; persediaan bahan akhir = **77.718.306,64**.

### 6.4 Energi proses (K-28)
- roti tawar: gas = 33.685,11 × 0.1 × 400/1000 × 5.000 × 1.015075125 = 6.838.582,98; listrik = 33.685,11 × 0.05 × 400/1000 × 1.500 × 1.015075125 = 1.025.787,45; jumlah 7.864.370,43.
- makanan ringan goreng: gas = 26.470,24 × 0.3 × 100/1000 × 5.000 × 1.015075125 = 4.030.391,74; listrik = 26.470,24 × 0.08 × 100/1000 × 1.500 × 1.015075125 = 322.431,34; jumlah 4.352.823,07.
- Energi total = 12.217.193,50.

### 6.5 SDM per kelompok (K-51..K-58)
| Kelompok | Dasar upah | Gaji+lembur | Upah harian | Borongan | THR akru | Bonus akru | BPJS (Kes/JHT/JKK/JKM/JP) | Biaya SDM | Utang gaji | Utang BPJS | THR dibayar | Utang THR akhir | Utang bonus akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 4.725.000,00 | 31.185.000,00 | 5.873.104,60 | 9.243.286,69 | 2.362.500,00 | 2.362.500,00 | 1.134.000,00/1.048.950,00/68.040,00/85.050,00/567.000,00 = 2.903.040,00 | 53.929.431,29 | 7.467.966,34 | 936.464,52 | 27.337.500,00 | 0,00 | 7.087.500,00 |
| TIDAK_LANGSUNG | 4.305.000,00 | 18.081.000,00 | 0,00 | 0,00 | 1.435.000,00 | 1.435.000,00 | 688.800,00/637.140,00/41.328,00/51.660,00/344.400,00 = 1.763.328,00 | 22.714.328,00 | 2.916.290,32 | 568.815,48 | 16.605.000,00 | 0,00 | 4.305.000,00 |
| STAF_PABRIK | 8.400.000,00 | 25.200.000,00 | 0,00 | 0,00 | 2.100.000,00 | 2.100.000,00 | 1.008.000,00/932.400,00/60.480,00/75.600,00/504.000,00 = 2.580.480,00 | 31.980.480,00 | 4.064.516,13 | 832.412,90 | 24.300.000,00 | 0,00 | 6.300.000,00 |
| JUAL | 6.300.000,00 | 31.500.000,00 | 0,00 | 0,00 | 2.625.000,00 | 2.625.000,00 | 1.260.000,00/1.165.500,00/75.600,00/94.500,00/630.000,00 = 3.225.600,00 | 39.975.600,00 | 5.080.645,16 | 1.040.516,13 | 30.375.000,00 | 0,00 | 7.875.000,00 |
| UMUM | 10.500.000,00 | 42.000.000,00 | 0,00 | 0,00 | 3.500.000,00 | 3.500.000,00 | 1.680.000,00/1.554.000,00/100.800,00/126.000,00/800.000,00 = 4.260.800,00 | 53.260.800,00 | 6.774.193,55 | 1.374.451,61 | 40.500.000,00 | 0,00 | 10.500.000,00 |
Dasar upah = (gaji pokok + tunjangan) × 1.05; gaji = orang × dasar × (1 + lembur); THR/bonus akru = orang × dasar ÷ 12; BPJS Kesehatan dan JP memakai min(dasar; batas) (UMUM: dasar 10.500.000,00 > batas JP 10.000.000). Upah harian LANGSUNG = jam orang oven 279,67 × 20.000 × 1,05 = 5.873.104,60; borongan = pak keluar kemas 58.687,53 × 150 × 1,05 = 9.243.286,69. Utang gaji = (gaji + harian + borongan) × 5 ÷ 31; utang BPJS = BPJS × 10 ÷ 31. **Maret = bulan THR:** THR dibayar = utang THR awal bulan + akru bulan ini; utang THR akhir 0 (K-53).

### 6.6 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
- oven lini 1 (PABRIK): harga awal 600.000.000,00, akum awal 310.000.000,00, AdP awal 0,00, capex 0,00, pindah dari AdP 0,00, penyusutan 5.000.000,00 → harga akhir 600.000.000,00, akum akhir 315.000.000,00, AdP akhir 0,00.
- mesin kemas baru (PABRIK): harga awal 150.000.000,00, akum awal 2.000.000,00, AdP awal 0,00, capex 0,00, pindah dari AdP 0,00, penyusutan 2.000.000,00 → harga akhir 150.000.000,00, akum akhir 4.000.000,00, AdP akhir 0,00.
- kendaraan distribusi (JUAL): harga awal 240.000.000,00, akum awal 100.000.000,00, AdP awal 0,00, capex 0,00, pindah dari AdP 0,00, penyusutan 0,00, **dilepas**: harga 240.000.000,00 − akum per akhir bulan lalu 100.000.000,00 = nilai buku 140.000.000,00; laba = 150.000.000,00 − 140.000.000,00 = 10.000.000,00 → harga akhir 0,00, akum akhir 0,00, AdP akhir 0,00.
- peralatan kantor (UMUM): harga awal 36.000.000,00, akum awal 20.000.000,00, AdP awal 0,00, capex 0,00, pindah dari AdP 0,00, penyusutan 1.000.000,00 → harga akhir 36.000.000,00, akum akhir 21.000.000,00, AdP akhir 0,00.
- Sewa: bunga = 204.558.211,30 × 1% = 2.045.582,11; liabilitas akhir = 204.558.211,30 + 2.045.582,11 − 10.000.000 = 196.603.793,42; penyusutan hak guna 8.939.925,47; aset hak guna akhir 196.678.360,36; porsi pokok = 10.000.000 − 2.045.582,11 = 7.954.417,89.
- Biaya dibayar di muka: awal 15.000.000,00 + bayar 0,00 − amortisasi 1.500.000,00 (= 6.000.000/12 + 12.000.000/12) = 13.500.000,00.
- Penyusutan pabrik (pool 3) = oven + mesin kemas + hak guna = 15.939.925,47; penyusutan JUAL 0,00; UMUM 1.000.000,00; **penyusutan total = 16.939.925,47** (K-101).

### 6.7 Pool overhead, faktor serap, alokasi (K-29..K-32)
| Pool | Nilai | Variabel | Tetap | Tetap terserap | Tidak terserap | Basis roti | Basis makanan ringan | Ke roti | Ke makanan ringan |
|---|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 22.714.328,00 | 0,00 | 22.714.328,00 | 22.714.328,00 | 0,00 | 412,6426 | 366,4038 | 12.031.246,27 | 10.683.081,73 |
| staf pabrik | 31.980.480,00 | 0,00 | 31.980.480,00 | 31.980.480,00 | 0,00 | 412,6426 | 366,4038 | 16.939.309,45 | 15.041.170,55 |
| penyusutan pabrik | 15.939.925,47 | 0,00 | 15.939.925,47 | 15.939.925,47 | 0,00 | 223,5849 | 196,8550 | 8.476.662,05 | 7.463.263,42 |
| listrik pabrik | 20.301.502,50 | 12.180.901,50 | 8.120.601,00 | 8.120.601,00 | 0,00 | 223,5849 | 196,8550 | 10.796.096,63 | 9.505.405,87 |
| air dan utilitas | 5.075.375,62 | 2.537.687,81 | 2.537.687,81 | 2.537.687,81 | 0,00 | 223,5849 | 196,8550 | 2.699.024,16 | 2.376.351,47 |
| pemeliharaan mesin | 8.120.601,00 | 3.248.240,40 | 4.872.360,60 | 4.872.360,60 | 0,00 | 223,5849 | 196,8550 | 4.318.438,65 | 3.802.162,35 |
| pemeliharaan bangunan | 3.045.225,38 | 0,00 | 3.045.225,38 | 3.045.225,38 | 0,00 | 300,0000 | 200,0000 | 1.827.135,23 | 1.218.090,15 |
| rumah tangga pabrik | 2.030.150,25 | 0,00 | 2.030.150,25 | 2.030.150,25 | 0,00 | 412,6426 | 366,4038 | 1.075.322,93 | 954.827,32 |
| mutu dan sanitasi | 4.060.300,50 | 0,00 | 4.060.300,50 | 4.060.300,50 | 0,00 | 33.011,4055 | 25.676,1290 | 2.283.896,02 | 1.776.404,48 |
| asuransi pabrik | 1.522.612,69 | 0,00 | 1.522.612,69 | 1.522.612,69 | 0,00 | 223,5849 | 196,8550 | 809.707,25 | 712.905,44 |
Pool tunai: listrik/air/pemeliharaan/RT/mutu/asuransi = dasar × 1.015075125. Beban kapasitas menganggur = Σ tetap × (1 − faktor serap) = **0,00**. Alokasi = (variabel + tetap terserap) × basis produk ÷ jumlah basis.

### 6.8 Upah langsung, biaya produksi, WIP, barang jadi, beban pokok (K-33..K-37)
Bagian bulanan LANGSUNG = biaya SDM LANGSUNG 53.929.431,29 − harian 5.873.104,60 − borongan 9.243.286,69 = 38.813.040,00, dibagi jam orang (total 779,05).
- **roti tawar**: upah borongan 33.011,41 × 150 × 1,05 = 5.199.296,37; harian 140,35 × 20.000 × 1,05 = 2.947.446,92; bulanan 38.813.040,00 × 412,64 ÷ 779,05 = 20.558.356,07; upah langsung = 28.705.099,36.
  - biaya produksi = bahan 139.457.191,71 + upah 28.705.099,36 + energi 7.864.370,43 + overhead 61.256.838,63 = **237.283.500,12**.
  - WIP akhir = 237.283.500,12 × 1 ÷ 31 = 7.654.306,46; biaya selesai = 237.283.500,12 + 7.496.295,64 − 7.654.306,46 = 237.125.489,31.
  - biaya per pak = (26.100.443,25 + 237.125.489,31) ÷ (3.535,71 + 33.011,41) = 7.202,3715; beban pokok = 33.000,00 × 7.202,3715 = 237.678.258,05; afkir = 353,57 × 7.202,3715 = 2.546.552,76; barang jadi akhir = 26.100.443,25 + 237.125.489,31 − 237.678.258,05 − 2.546.552,76 = 23.001.121,75.
- **makanan ringan goreng**: upah borongan 25.676,13 × 150 × 1,05 = 4.043.990,32; harian 139,32 × 20.000 × 1,05 = 2.925.657,68; bulanan 38.813.040,00 × 366,40 ÷ 779,05 = 18.254.683,93; upah langsung = 25.224.331,93.
  - biaya produksi = bahan 56.420.809,78 + upah 25.224.331,93 + energi 4.352.823,07 + overhead 53.533.662,78 = **139.531.627,56**.
  - WIP akhir = 139.531.627,56 × 2 ÷ 31 = 9.002.040,49; biaya selesai = 139.531.627,56 + 9.927.275,82 − 9.002.040,49 = 140.456.862,89.
  - biaya per pak = (51.565.269,53 + 140.456.862,89) ÷ (9.428,57 + 25.676,13) = 5.469,9835; beban pokok = 26.400,00 × 5.469,9835 = 144.407.564,50; afkir = 188,57 × 5.469,9835 = 1.031.482,60; barang jadi akhir = 51.565.269,53 + 140.456.862,89 − 144.407.564,50 − 1.031.482,60 = 46.583.085,32.
- **Beban pokok penjualan** = 382.085.822,54 + kapasitas menganggur 0,00 + afkir 3.578.035,37 + varians 0 = **385.663.857,91** (K-37).
- Persediaan = bahan 77.718.306,64 + WIP 16.656.346,94 + barang jadi 69.584.207,07 = 163.958.860,65 (K-94).

### 6.9 Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur = % × (kotor − potongan) | Neto |
|---|---|---|---|---|---|---|
| roti tawar | ritel modern | 13.200 × 15.000 = 198.000.000,00 | 19.800.000,00 | 1.980.000,00 | 8.910.000,00 | 167.310.000,00 |
| roti tawar | pasar tradisional | 19.800 × 14.000 = 277.200.000,00 | 13.860.000,00 | 0,00 | 10.533.600,00 | 252.806.400,00 |
| makanan ringan goreng | ritel modern | 16.500 × 10.000 = 165.000.000,00 | 16.500.000,00 | 825.000,00 | 2.970.000,00 | 144.705.000,00 |
| makanan ringan goreng | pasar tradisional | 9.900 × 9.500 = 94.050.000,00 | 4.702.500,00 | 0,00 | 893.475,00 | 88.454.025,00 |
Produk KW: roti tawar 2.077,25 × 0.5 × 3000 = 3.115.872,46; makanan ringan goreng 2.187,28 × 0.4 × 2000 = 1.749.821,92. **Pendapatan bersih** = neto ritel 312.015.000,00 + neto pasar 341.260.425,00 + KW 4.865.694,39 = **658.141.119,39**.

### 6.10 Beban penjualan (K-40..K-44, K-90, K-13)
- Pengiriman = ritel 29.700 × 300 + pasar 29.700 × 200 = 14.850.000,00.
- Komisi = neto pasar 341.260.425,00 × 2% = 6.825.208,50.
- Promosi = 15.000.000 × 1.015075125 = 15.226.126,88; listing = 5.000.000,00.
- Biaya tarik dan musnah retur = Σ volume × % retur × biaya/pak = 13200×0.05×500 + 19800×0.04×300 + 16500×0.02×500 + 9900×0.01×300 = 762.300,00.
- Piutang: ritel modern = 312.015.000,00 × (1 + 1.0 × 0,11) × 45 ÷ 31 = 502.746.750,00, cadangan × 2% = 10.054.935,00; pasar tradisional = 341.260.425,00 × (1 + 0.8 × 0,11) × 15 ÷ 31 = 179.657.101,16, cadangan × 3% = 5.389.713,03. Beban kerugian piutang = 15.444.648,03 − 13.990.444,16 = 1.454.203,87.
- SDM JUAL 39.975.600,00; penyusutan JUAL 0,00.
- **Beban penjualan** = 14.850.000,00 + 6.825.208,50 + 15.226.126,88 + 5.000.000,00 + 39.975.600,00 + 0,00 + 1.454.203,87 + 762.300,00 = **84.093.439,25**.

### 6.11 Beban umum, lain-lain, keuangan, pajak (K-45, K-57, K-63, K-65, K-70, K-83..K-87)
- Beban umum tunai = (6.000.000 + 10.000.000 + 1.000.000) × 1.015075125 = 17.256.277,12; SDM UMUM 53.260.800,00; penyusutan UMUM 1.000.000,00; imbalan kerja 3.000.000; amortisasi prepaid 1.500.000,00. **Beban umum = 76.017.077,12**.
- Lain-lain = laba pelepasan 10.000.000,00 + input lain-lain 0,00 − provisi 0 = **10.000.000,00**.
- Laba usaha = 658.141.119,39 − 385.663.857,91 − 84.093.439,25 − 76.017.077,12 + 10.000.000,00 = **122.366.745,10**; EBITDA = 122.366.745,10 + 16.939.925,47 = 139.306.670,57.
- Bunga kredit investasi = 480.000.000,00 × 12% ÷ 12 = 4.800.000,00; bunga rekening koran = 0,00 × 15% ÷ 12 = 0,00; bunga sewa 2.045.582,11; pendapatan bunga 200.000. **Beban keuangan bersih = 6.645.582,11**.
- Laba sebelum pajak = 122.366.745,10 − 6.645.582,11 = **115.721.162,99**.
- PPh: penghasilan kena pajak kumulatif = LSP kumulatif + koreksi kumulatif 6.000.000 = 284.412.177,51; PPh tahun berjalan = 284.412.177,51 × 22% = 62.570.679,05; beban pajak kini = 62.570.679,05 − 36.672.023,20 = **25.898.655,86**; pajak tangguhan 0.
- **Laba bersih = 89.822.507,13**; OCI 0; laba komprehensif = 89.822.507,13.
- Utang PPh = 26.672.023,20 + 25.898.655,86 − PPh 25 5.000.000 = **47.570.679,05** (K-84).

### 6.12 PPN (K-80..K-82)
- PPN keluaran = (neto ritel 312.015.000,00 × 1 + neto pasar 341.260.425,00 × 0,8 + KW 4.865.694,39) × 11% = 64.887.793,78.
- Dasar pembelian non-bahan = beban umum tunai 17.256.277,12 + pool 4–10 44.155.767,94 + energi 12.217.193,50 + kirim 14.850.000,00 + promosi 15.226.126,88 + listing 5.000.000,00 + retur 762.300,00 = **109.467.665,44**.
- PPN masukan = (bahan 188.006.585,39 + non-bahan 109.467.665,44 + capex 0,00) × 11% × 90% = 29.449.950,83.
- Setoran = saldo kurang bayar awal 18.954.615,61. Saldo PPN = 18.954.615,61 + 64.887.793,78 − 29.449.950,83 − 18.954.615,61 = **35.437.842,95** (kurang bayar bila positif).

### 6.13 Modal kerja (K-90..K-96)
- Utang usaha bahan = 188.006.585,39 × 1,099 × 30 ÷ 31 = 199.954.100,65.
- Utang lain-lain = 109.467.665,44 × 1,099 × 20 ÷ 31 = 77.616.106,01.
- Akrual = (17.256.277,12 + 44.155.767,94 + 12.217.193,50) × 5 ÷ 31 = 11.875.683,64.
- Liabilitas imbalan = 121.000.000,00 + 3.000.000 − pesangon 0,00 = 124.000.000,00.
- **Aset modal kerja** = piutang 682.403.851,16 − cadangan 15.444.648,03 + persediaan 163.958.860,65 + prepaid 13.500.000,00 + PPN lebih bayar 0,00 + PPh lebih bayar 0,00 = **844.418.063,78**.
- **Liabilitas modal kerja** = utang bahan 199.954.100,65 + utang lain 77.616.106,01 + akrual 11.875.683,64 + THR 0,00 + gaji 26.303.611,50 + BPJS 4.752.660,65 + bonus 36.067.500,00 + imbalan 124.000.000,00 + utang PPh 47.570.679,05 + utang PPN 35.437.842,95 = **563.578.184,45**.

### 6.14 Arus kas dan rekening koran (K-103, K-71)
- Operasi = laba bersih 89.822.507,13 + penyusutan 16.939.925,47 − laba pelepasan 10.000.000,00 − kenaikan aset MK (844.418.063,78 − 799.840.103,32) + kenaikan liabilitas MK (563.578.184,45 − 671.127.488,04) = **-55.364.831,45**.
- Investasi = hasil pelepasan 150.000.000,00 − capex 0,00 = **150.000.000,00**.
- Pendanaan sebelum revolver = − angsuran 10.000.000 − pokok sewa 7.954.417,89 − dividen 250.000.000,00 = **-267.954.417,89**.
- Kas sebelum revolver = 280.746.301,52 + -55.364.831,45 + 150.000.000,00 + -267.954.417,89 = 107.427.052,18; kas minimum 150.000.000; saldo revolver awal 0,00; plafon 200.000.000 → kekurangan 42.572.947,82 ditarik sebesar min(kekurangan; sisa plafon 200.000.000,00) = 42.572.947,82.
- Pendanaan = -267.954.417,89 + 42.572.947,82 = **-225.381.470,07**; arus kas bersih = -130.746.301,52; **kas akhir = 150.000.000,00**; saldo rekening koran akhir 42.572.947,82; kredit investasi akhir 470.000.000,00.
- Pemeriksaan metode langsung: kas awal 280.746.301,52 + penerimaan 851.549.550,32 − pengeluaran 982.295.851,84 = 150.000.000,00 (selisih 0,00).

### 6.15 Neraca (K-102)
- Jumlah aset = kas 150.000.000,00 + aset MK 844.418.063,78 + nilai buku aset tetap (786.000.000,00 − 340.000.000,00) + AdP 0,00 + hak guna 196.678.360,36 = **1.637.096.424,14**.
- Jumlah liabilitas = liabilitas MK 563.578.184,45 + kredit investasi 470.000.000,00 + rekening koran 42.572.947,82 + liabilitas sewa 196.603.793,42 = **1.272.754.925,68**.
- Ekuitas = modal 300.000.000 + saldo laba (224.518.991,33 + 89.822.507,13 − dividen 250.000.000,00 = 64.341.498,46) + OCI 0 = **364.341.498,46**.
- Aset − (liabilitas + ekuitas) = 0,00.

## 7. Ringkasan kunci (dibulatkan, sama dengan `kunci.csv`)

| Pos | 2027-01 | 2027-02 | 2027-03 |
|---|---:|---:|---:|
| L1.13.PPH_YTD | 23.338.320 | 36.672.023 | 62.570.679 |
| L1.13.PPH | 23.338.320 | 13.333.703 | 25.898.656 |
| L1.13.PAJAK_TANGGUHAN | 0 | 0 | 0 |
| L1.13.UTANG_PPH | 18.338.320 | 26.672.023 | 47.570.679 |
| L1.13.PPH_FINAL | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | 58.986.286 | 53.126.142 | 64.887.794 |
| L1.13.DASAR_BELI_LAIN | 106.007.861 | 104.793.733 | 109.467.665 |
| L1.13.PPN_MASUKAN | 37.773.215 | 34.171.527 | 29.449.951 |
| L1.13.SETOR_PPN | 15.000.000 | 21.213.071 | 18.954.616 |
| L1.13.SALDO_PPN | 21.213.071 | 18.954.616 | 35.437.843 |
| L1.13.OCI_UKUR_ULANG | 0 | 0 | 0 |
| L1.13.OCI_LINDUNG | 0 | 0 | 0 |
| L1.13.OCI | 0 | 0 | 0 |
| L1.13.AKUM_OCI | 0 | 0 | 0 |
| L1.13.MODAL | 300.000.000 | 300.000.000 | 300.000.000 |
| L1.13.SALDO_LABA | 179.244.954 | 224.518.991 | 64.341.498 |
| L1.15.PENDAPATAN | 598.286.312 | 538.807.546 | 658.141.119 |
| L1.15.HPP | 330.243.314 | 320.134.789 | 385.663.858 |
| L1.15.LABA_KOTOR | 268.042.998 | 218.672.757 | 272.477.261 |
| L1.15.BEBAN_JUAL | 82.688.924 | 80.433.792 | 84.093.439 |
| L1.15.BEBAN_UMUM | 75.845.800 | 75.931.225 | 76.017.077 |
| L1.15.LAIN | 0 | 1.000.000 | 10.000.000 |
| L1.15.EBIT | 109.508.274 | 63.307.741 | 122.366.745 |
| L1.15.PENY_TOTAL | 8.000.000 | 18.939.925 | 16.939.925 |
| L1.15.EBITDA | 117.508.274 | 82.247.666 | 139.306.671 |
| L1.15.KEUANGAN | 5.425.000 | 4.700.000 | 6.645.582 |
| L1.15.LSP | 104.083.274 | 58.607.741 | 115.721.163 |
| L1.15.LABA_BERSIH | 80.744.954 | 45.274.038 | 89.822.507 |
| L1.15.LABA_KOMPREHENSIF | 80.744.954 | 45.274.038 | 89.822.507 |
| L1.15.KAS | 253.545.996 | 280.746.302 | 150.000.000 |
| L1.15.MK_ASET | 755.595.689 | 799.840.103 | 844.418.064 |
| L1.15.MK_LIAB | 593.896.732 | 671.127.488 | 563.578.184 |
| L1.15.TOTAL_ASET | 1.563.141.685 | 1.880.204.691 | 1.637.096.424 |
| L1.15.TOTAL_LIAB | 1.083.896.732 | 1.355.685.699 | 1.272.754.926 |
| L1.15.EKUITAS | 479.244.954 | 524.518.991 | 364.341.498 |
| L1.15.AK_OPERASI | 113.545.996 | 97.200.305 | -55.364.831 |
| L1.15.AK_INVESTASI | -100.000.000 | -50.000.000 | 150.000.000 |
| L1.15.AK_PENDANAAN_DASAR | -10.000.000 | -20.000.000 | -267.954.418 |
| L1.15.AK_PENDANAAN | -60.000.000 | -20.000.000 | -225.381.470 |
| L1.15.ARUS_KAS_BERSIH | -46.454.004 | 27.200.305 | -130.746.302 |
| AKUN:KAS | 253.545.996 | 280.746.302 | 150.000.000 |
| AKUN:PIUTANG | 620.367.137 | 618.151.541 | 682.403.851 |
| AKUN:CKPN | -14.040.589 | -13.990.444 | -15.444.648 |
| AKUN:PERS_BAHAN | 66.423.207 | 85.589.723 | 77.718.307 |
| AKUN:PERS_WIP | 14.789.099 | 17.423.571 | 16.656.347 |
| AKUN:PERS_JADI | 51.556.835 | 77.665.713 | 69.584.207 |
| AKUN:ASET_TETAP | 876.000.000 | 1.026.000.000 | 786.000.000 |
| AKUN:AKUM | -422.000.000 | -432.000.000 | -340.000.000 |
| AKUN:ADP | 100.000.000 | 0 | 0 |
| AKUN:ROU | 0 | 205.618.286 | 196.678.360 |
| AKUN:PREPAID | 16.500.000 | 15.000.000 | 13.500.000 |
| AKUN:UTANG_USAHA | -186.695.035 | -224.164.447 | -199.954.101 |
| AKUN:UTANG_LAIN | -75.162.993 | -82.263.081 | -77.616.106 |
| AKUN:AKRUAL | -11.570.945 | -12.833.868 | -11.875.684 |
| AKUN:UTANG_THR | -115.072.500 | -127.095.000 | 0 |
| AKUN:UTANG_GAJI | -26.068.706 | -28.837.579 | -26.303.611 |
| AKUN:UTANG_BPJS | -4.752.661 | -5.261.874 | -4.752.661 |
| AKUN:UTANG_BONUS | -12.022.500 | -24.045.000 | -36.067.500 |
| AKUN:LIAB_IMBALAN | -123.000.000 | -121.000.000 | -124.000.000 |
| AKUN:LIAB_SEWA | 0 | -204.558.211 | -196.603.793 |
| AKUN:UTANG_BANK | -490.000.000 | -480.000.000 | -512.572.948 |
| AKUN:UTANG_PPN | -58.986.286 | -90.899.357 | -136.832.536 |
| AKUN:PPN_MASUK | 37.773.215 | 71.944.742 | 101.394.693 |
| AKUN:UTANG_PPH | -23.338.320 | -36.672.023 | -62.570.679 |
| AKUN:PPH25 | 5.000.000 | 10.000.000 | 15.000.000 |
| AKUN:MODAL | -300.000.000 | -300.000.000 | -300.000.000 |

## 8. Pemeriksaan sendiri

| Bulan | Aset − (Liabilitas + Ekuitas) | Kas tidak langsung − kas langsung | Kas awal + arus bersih − kas akhir |
|---|---|---|---|
| 2027-01 | 0.000000 | 0.000000 | 0.000000 |
| 2027-02 | 0.000000 | 0.000000 | 0.000000 |
| 2027-03 | 0.000000 | 0.000000 | 0.000000 |

Neraca pembuka: aset 1.484.850.000 = liabilitas 1.086.350.000 + ekuitas 398.500.000; jumlah tb_awal = 0; saldo_awal.csv per akun = tb_awal.csv (diperiksa di tulis.py).
