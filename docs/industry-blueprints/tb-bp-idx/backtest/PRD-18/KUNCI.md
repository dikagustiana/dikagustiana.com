# KUNCI PRD-18: skenario rekaan pabrik cat dan kimia formulasi

Dihitung tangan dari `KEBIJAKAN.md` PRD-18 dan `masukan/*.csv` apa adanya (masukan dibuat penyusun workbook dan tidak diubah). Tidak ada rumus registry, paket, skrip mesin, atau keluaran mesin yang dibaca. Hitungan pendamping: `/home/claude/skenario_prd18/kunci/hitung.py`. Presisi pecahan penuh (K-01); hanya angka di `kunci.csv` (rupiah) dan `kunci_rinci.csv` (6 desimal) yang dibulatkan. Angka di dokumen ini 2 desimal, pemisah ribuan titik, desimal koma.

## 1. Cerita bisnis

Pabrik cat dan kimia formulasi rekaan dengan satu jalur produksi lima stasiun berurutan: penimbangan dan premix, dispersi dan penggilingan, let-down dan tinting, blending kimia, uji dan pengisian. Empat produk (liter): cat dekoratif air, cat dekoratif solvent, cat industri dan coating (ketiganya melewati semua stasiun kecuali blending kimia), dan kimia formulasi (melewati penimbangan, blending, dan uji-pengisian saja). Lima kanal: distributor dan toko cat, kontraktor dan proyek, pabrik pengguna, ritel modern, daring. Penjualan naik tajam Februari dan Maret (musim proyek), sehingga dispersi dan penggilingan melampaui jam shift dasar dan membuka satu shift cadangan pada Februari dan Maret. Mesin giling baru dibeli Februari–Maret dan siap pakai Maret; kendaraan distribusi lama dijual Februari dengan laba. Gudang barang jadi disewa mulai Januari (PSAK 116). THR dibayar Maret; dividen Maret. Kas Januari tertekan pembelian bahan untuk musim ramai, sehingga rekening koran ditarik Januari, dilunasi Februari, dan ditarik lagi Maret. Semua bulan BP, tanpa skenario dan tanpa valas.

## 2. Angka masukan dalam bahasa biasa

### Kalender dan indeks (K-05, K-07)
| Bulan | Hari kalender | Hari libur | Hari kerja | Indeks inflasi | Indeks upah |
|---|---|---|---|---|---|
| 2027-01 | 31 | 6 | 25 | 1.004000000 | 1.0600 |
| 2027-02 | 28 | 5 | 23 | 1.008016000 | 1.0600 |
| 2027-03 | 31 | 5 | 26 | 1.012048064 | 1.0600 |

Inflasi 0,4% tiap bulan; kenaikan upah 6% diisi Januari dan berlaku penuh mulai Januari.

### Penjualan (K-10..K-16)
| Produk | Kanal | Volume Jan / Feb / Mar (liter) | Harga | Potongan kanal | Klaim | Retur |
|---|---|---|---|---|---|---|
| cat dekoratif air | distributor dan toko cat | 19.800 / 22.000 / 30.800 | 50.000 | 8% | 0% | 1% |
| cat dekoratif air | kontraktor dan proyek | 7.200 / 8.000 / 11.200 | 48.500 | 5% | 0.3% | 0.5% |
| cat dekoratif air | ritel modern | 5.400 / 6.000 / 8.400 | 54.000 | 12% | 0% | 2% |
| cat dekoratif air | daring | 3.600 / 4.000 / 5.600 | 56.000 | 6% | 0% | 3% |
| cat dekoratif solvent | distributor dan toko cat | 7.800 / 8.400 / 10.800 | 66.000 | 8% | 0% | 1% |
| cat dekoratif solvent | kontraktor dan proyek | 3.250 / 3.500 / 4.500 | 64.000 | 5% | 0% | 0.5% |
| cat dekoratif solvent | ritel modern | 1.300 / 1.400 / 1.800 | 70.000 | 12% | 0% | 2% |
| cat dekoratif solvent | daring | 650 / 700 / 900 | 72.000 | 6% | 0% | 3% |
| cat industri dan coating | kontraktor dan proyek | 2.400 / 2.850 / 3.150 | 86.000 | 5% | 0% | 0.5% |
| cat industri dan coating | pabrik pengguna | 5.600 / 6.650 / 7.350 | 83.000 | 2% | 0.4% | 0.3% |
| kimia formulasi | distributor dan toko cat | 2.800 / 3.200 / 3.400 | 74.000 | 8% | 0% | 1% |
| kimia formulasi | pabrik pengguna | 4.200 / 4.800 / 5.100 | 70.000 | 2% | 0.4% | 0.3% |

Afal terjual (porsi reject × harga bersih per liter): cat dekoratif air 30% @ 9.000; cat dekoratif solvent 25% @ 12.000; cat industri dan coating 20% @ 15.000; kimia formulasi 10% @ 6.000.
Per kanal: distributor dan toko cat: kirim 450/liter, komisi 0%, DSO 45 hari, cadangan 1%, kena PPN 100%, listing 0; kontraktor dan proyek: kirim 600/liter, komisi 1.5%, DSO 75 hari, cadangan 3%, kena PPN 100%, listing 0; pabrik pengguna: kirim 500/liter, komisi 0%, DSO 60 hari, cadangan 1%, kena PPN 100%, listing 0; ritel modern: kirim 550/liter, komisi 0%, DSO 60 hari, cadangan 1.5%, kena PPN 100%, listing 12.000.000; daring: kirim 900/liter, komisi 5%, DSO 7 hari, cadangan 0%, kena PPN 100%, listing 0. Promosi dasar 45.000.000 × indeks inflasi.

### Stasiun (K-20..K-22a, K-33)
| Stasiun | Golongan | Basis upah | Lini × shift × jam | Henti lain | Setup jam × kali | Shift cadangan | Biaya/shift |
|---|---|---|---|---|---|---|---|
| penimbangan dan premix | LAIN | BULANAN | 1 × 2 × 7 | 4% | 0,5 × 30 | 0 | 0 |
| dispersi dan penggilingan | GILING | BULANAN | 1 × 2 × 7 | 5% | 1,5 × 30 | 1 | 38.000.000 |
| let-down dan tinting | LAIN | JAM | 1 × 2 × 7 | 4% | 1 × 40 | 0 | 0 |
| blending kimia | LAIN | BULANAN | 1 × 1 × 7 | 3% | 1 × 10 | 0 | 0 |
| uji dan pengisian | LAIN | BORONG | 1 × 2 × 7 | 4% | 0,5 × 40 | 0 | 0 |

Kapasitas normal 85%. Tarif jam harian 24.000; tarif borongan uji dan pengisian 180/liter keluar (keduanya × indeks upah). Titik pakai bahan proses: let-down dan tinting.

| Produk | Stasiun | Lewat | Reject | Jam mesin/liter masuk | Jam orang/liter masuk | Energi/liter keluar |
|---|---|---|---|---|---|---|
| cat dekoratif air | penimbangan dan premix | ya | 0% | 0,0006 | 0,001 | listrik 0,02 |
| cat dekoratif air | dispersi dan penggilingan | ya | 1% | 0,0026 | 0,002 | listrik 0,15 |
| cat dekoratif air | let-down dan tinting | ya | 1.2% | 0,001 | 0,002 | listrik 0,03 |
| cat dekoratif air | blending kimia | tidak | 0% | 0 | 0 |  |
| cat dekoratif air | uji dan pengisian | ya | 0.5% | 0,0008 | 0,0015 | listrik 0,01 |
| cat dekoratif solvent | penimbangan dan premix | ya | 0% | 0,0007 | 0,0012 | listrik 0,02 |
| cat dekoratif solvent | dispersi dan penggilingan | ya | 1.2% | 0,00424 | 0,003 | listrik 0,2 |
| cat dekoratif solvent | let-down dan tinting | ya | 1.5% | 0,0012 | 0,0025 | listrik 0,03 |
| cat dekoratif solvent | blending kimia | tidak | 0% | 0 | 0 |  |
| cat dekoratif solvent | uji dan pengisian | ya | 0.6% | 0,0008 | 0,0015 | listrik 0,01 |
| cat industri dan coating | penimbangan dan premix | ya | 0% | 0,0009 | 0,0015 | listrik 0,03 |
| cat industri dan coating | dispersi dan penggilingan | ya | 1.5% | 0,00896 | 0,005 | listrik 0,35 |
| cat industri dan coating | let-down dan tinting | ya | 2% | 0,002 | 0,004 | listrik 0,05, uap 0,3 |
| cat industri dan coating | blending kimia | tidak | 0% | 0 | 0 |  |
| cat industri dan coating | uji dan pengisian | ya | 0.8% | 0,001 | 0,002 | listrik 0,012 |
| kimia formulasi | penimbangan dan premix | ya | 0% | 0,0004 | 0,0008 | listrik 0,01 |
| kimia formulasi | dispersi dan penggilingan | tidak | 0% | 0 | 0 |  |
| kimia formulasi | let-down dan tinting | tidak | 0% | 0 | 0 |  |
| kimia formulasi | blending kimia | ya | 1% | 0,003 | 0,004 | listrik 0,05, uap 0,2 |
| kimia formulasi | uji dan pengisian | ya | 0.4% | 0,0007 | 0,0012 | listrik 0,008 |

Jam mesin dispersi per liter = jam giling per batch × (1 + giling ulang) ÷ liter per batch: cat dekoratif air 5 × 1,04 ÷ 2.000 = 0,0026; cat dekoratif solvent 6 × 1,06 ÷ 1.500 = 0,00424; cat industri dan coating 8 × 1,12 ÷ 1.000 = 0,00896. Harga energi: listrik 1.450, uap 380 (× indeks inflasi).

### Produk: stok, resep (K-23, K-24)
| Produk | Liter/batch | Hari FG | Hapus | Hari WIP | Rework | Luas | Stok FG awal (liter) | Nilai FG awal | WIP awal |
|---|---|---|---|---|---|---|---|---|---|
| cat dekoratif air | 2.000 | 20 | 0.4% | 2 | 1% | 600 | 30.000 | 1.095.000.000 | 75.000.000 |
| cat dekoratif solvent | 1.500 | 25 | 0.5% | 2 | 0.8% | 350 | 12.500 | 512.500.000 | 40.000.000 |
| cat industri dan coating | 1.000 | 15 | 0.3% | 3 | 0.5% | 250 | 4.500 | 211.500.000 | 55.000.000 |
| kimia formulasi | 3.000 | 15 | 1% | 1 | 0% | 200 | 3.600 | 185.400.000 | 11.000.000 |

Resep per liter (kg atau buah):
| Produk | titanium dioksida | pigmen dan ekstender | resin dan binder | pelarut dan air | aditif | bahan aktif kimia | tinter | kaleng dan kemasan |
|---|---|---|---|---|---|---|---|---|
| cat dekoratif air | 0,25 | 0,35 | 0,3 | 0,35 | 0,03 | 0 | 0,006 | 0,32 |
| cat dekoratif solvent | 0,2 | 0,3 | 0,4 | 0,3 | 0,03 | 0 | 0,004 | 0,45 |
| cat industri dan coating | 0,15 | 0,25 | 0,5 | 0,35 | 0,04 | 0 | 0,008 | 0,055 |
| kimia formulasi | 0 | 0 | 0 | 0,8 | 0,1 | 0,255 | 0 | 0,052 |
FORMULA = takaran per batch ÷ liter per batch; AKTIF = takaran × (1 + kelebihan aktif) ÷ liter per batch; TINTER dan KEMASAN diisi per liter.

### Bahan (K-25..K-27)
| Bahan | Kelompok | Basis pakai | Harga PO Jan/Feb/Mar | Potongan lot | Angkut | Susut terima | Hari stok | Selisih pakai | Stok awal | Nilai awal |
|---|---|---|---|---|---|---|---|---|---|---|
| titanium dioksida | FORMULA | MASUK | 44.000 / 46.500 / 46.500 | 0.5% | 400 | 0.3% | 30 | 1% | 21.000 | 945.000.000 |
| pigmen dan ekstender | FORMULA | MASUK | 5.800 / 5.800 / 5.800 | 1% | 250 | 0.8% | 20 | 1.5% | 25.000 | 147.500.000 |
| resin dan binder | FORMULA | MASUK | 27.000 / 27.000 / 27.800 | 0.5% | 350 | 0.4% | 20 | 1% | 24.000 | 655.200.000 |
| pelarut dan air | FORMULA | MASUK | 9.500 / 9.500 / 9.500 | 0% | 300 | 1% | 15 | 2% | 22.000 | 213.400.000 |
| aditif | FORMULA | MASUK | 62.000 / 62.000 / 62.000 | 0% | 500 | 0.2% | 30 | 2% | 2.400 | 149.280.000 |
| bahan aktif kimia | AKTIF | MASUK | 118.000 / 118.000 / 118.000 | 1% | 800 | 0.2% | 25 | 0.5% | 1.900 | 225.150.000 |
| tinter | TINTER | PROSES | 88.000 / 88.000 / 88.000 | 0% | 600 | 0.2% | 30 | 3% | 150 | 13.245.000 |
| kaleng dan kemasan | KEMASAN | BAGUS | 6.200 / 6.200 / 6.200 | 1% | 150 | 0.5% | 20 | 1% | 17.000 | 106.250.000 |

### Overhead pabrik (K-29..K-31)
| Pool | Dasar/bulan | Tarif/jam mesin | Porsi variabel | Basis |
|---|---|---|---|---|
| SDM tidak langsung | biaya SDM TIDAK_LANGSUNG |  | 0% | jam orang |
| staf pabrik | biaya SDM STAF_PABRIK |  | 0% | jam orang |
| penyusutan pabrik | penyusutan PABRIK + hak guna |  | 0% | jam mesin |
| listrik pabrik | 30.000.000 × indeks inflasi | 30.000 | 40% | jam mesin |
| air dan utilitas | 10.000.000 × indeks inflasi | 5.000 | 30% | jam mesin |
| pemeliharaan mesin | 25.000.000 × indeks inflasi | 20.000 | 30% | jam mesin |
| pemeliharaan bangunan | 9.000.000 × indeks inflasi |  | 0% | luas |
| rumah tangga pabrik | 7.000.000 × indeks inflasi |  | 0% | jam orang |
| mutu dan sanitasi | 18.000.000 × indeks inflasi |  | 20% | produksi bagus |
| asuransi pabrik | 6.000.000 × indeks inflasi |  | 0% | jam mesin |
Porsi biaya bersama 1.

### SDM (K-50..K-58)
| Kelompok | Orang | Gaji pokok | Tunjangan | Lembur | THR | Bonus |
|---|---|---|---|---|---|---|
| LANGSUNG | 32 | 4.400.000 | 400.000 | 10% | 1 | 1 |
| TIDAK_LANGSUNG | 12 | 4.100.000 | 300.000 | 5% | 1 | 1 |
| STAF_PABRIK | 8 | 8.000.000 | 1.000.000 | 0% | 1 | 1 |
| JUAL | 14 | 5.800.000 | 1.500.000 | 0% | 1 | 1 |
| UMUM | 9 | 9.000.000 | 2.000.000 | 0% | 1 | 1 |
THR dibayar bulan 3, bonus bulan 12 (hanya diakru). BPJS: Kesehatan 4% (batas 12 jt), JHT 3,7%, JKK 0,54%, JKM 0,3%, JP 2% (batas 10 jt). Hari gaji belum dibayar 5, BPJS 10. Imbalan kerja 8.000.000/bulan; pesangon Februari 12.000.000.

### Lapis umum lain
- Beban umum dasar (keuangan dan umum): SEWA_KANTOR_DASAR 12.000.000, ATK_DASAR 2.500.000, PROFESIONAL_DASAR 18.000.000 (× indeks inflasi). Hari akrual 5, hari utang bahan 45, hari utang lain 20.
- Aset mesin dispersi dan giling: tujuan PABRIK, umur 120 bulan, nilai sisa 0, perolehan 2020-01, harga 3.000.000.000, akum awal 2.100.000.000.
- Aset tangki dan mesin pengisian: tujuan PABRIK, umur 96 bulan, nilai sisa 0, perolehan 2022-01, harga 1.200.000.000, akum awal 600.000.000.
- Aset mesin giling baru: tujuan PABRIK, umur 120 bulan, nilai sisa 50.000.000, capex 2027-02 350.000.000, 2027-03 250.000.000, siap pakai 2027-03.
- Aset kendaraan distribusi: tujuan JUAL, umur 96 bulan, nilai sisa 96.000.000, perolehan 2023-01, harga 480.000.000, akum awal 192.000.000; dilepas 2027-02 dengan hasil 300.000.000.
- Aset peralatan kantor: tujuan UMUM, umur 36 bulan, nilai sisa 0, perolehan 2025-07, harga 60.000.000, akum awal 30.000.000.
- Sewa gudang barang jadi (PABRIK): mulai 2027-01, 36 bulan, bayar 18.000.000 di muka tiap bulan, diskonto 11%/tahun.
- Biaya dibayar di muka: saldo awal 15.000.000 (÷ 12 bulan), bayar Januari 36.000.000 (÷ 12).
- Kredit investasi: saldo awal 1.800.000.000, bunga 10.5%, angsuran 40 jt/bulan, pencairan Februari 400 jt. Rekening koran: saldo awal 0, plafon 1.500.000.000, bunga 13%. Kas minimum 500.000.000.
- PPN 11%, porsi PPN masukan 90%. PPh 22%, koreksi fiskal 4 jt/bulan, PPh 25 30 jt/bulan. Pendapatan bunga 0,5 jt/bulan; lain-lain Februari +2 jt; dividen Maret 400 jt.

### Saldo pembuka 31 Des 2026
| Akun TB | Nilai (debit +, kredit −) |
|---|---|
| KAS | 1.500.000.000 |
| PIUTANG | 4.560.000.000 |
| CKPN | -67.800.000 |
| PREPAID | 15.000.000 |
| PERS_BAHAN | 2.455.025.000 |
| PERS_WIP | 181.000.000 |
| PERS_JADI | 2.004.400.000 |
| ASET_TETAP | 4.740.000.000 |
| AKUM | -2.922.000.000 |
| UTANG_USAHA | -2.600.000.000 |
| UTANG_LAIN | -380.000.000 |
| AKRUAL | -22.000.000 |
| UTANG_THR | -359.600.000 |
| UTANG_GAJI | -77.400.000 |
| UTANG_BPJS | -48.000.000 |
| LIAB_IMBALAN | -340.000.000 |
| UTANG_PPN | -150.000.000 |
| UTANG_BANK | -1.800.000.000 |
| MODAL | -4.000.000.000 |
| SALDO_LABA | -2.688.625.000 |
| **Jumlah** | 0 |
Neraca pembuka: aset 12.465.625.000 = liabilitas 5.777.000.000 + ekuitas 6.688.625.000.

## 3. Tafsiran utama (rinci di `CATATAN-PENYUSUN.md`)

- Tanda `kunci.csv`: pos laba rugi positif menurut labelnya; `L1.15.LAIN` positif = pendapatan; arus kas bertanda; `L1.13.SALDO_PPN` dan `L1.13.UTANG_PPH` bertanda (K-104).
- Baris `AKUN:` debit +, kredit −; akun neraca saldo akhir, akun laba rugi kumulatif sejak Januari. PPN dan PPh dipisah bruto (`UTANG_PPN` vs `PPN_MASUK`, `UTANG_PPH` vs `PPH25`). Akun biaya menurut sifat yang sebagian terserap persediaan (gaji, upah, BPJS, THR, bonus, penyusutan, energi, overhead pabrik) tidak diberikan.
- `L2.E2.UPAH_VARIABEL` = upah harian + borongan + biaya shift tambahan (definisi K-52†); `L2.E2.UPAH_VAR_PRODUK` tanpa shift (K-33).
- `L2.E2.POOL_NILAI` = nilai pool menurut K-29 tanpa bagian mengikuti kegiatan (K-29a dicatat terpisah).

## 4. Hitungan tangan Januari 2027 (2027-01, 31 hari, hari kerja 25)

### 4.1 Rencana barang jadi dan alur liter (K-23, K-21)
- **cat dekoratif air**: jual 36.000,00; target akhir = jual Februari 40.000,00 × 20 ÷ 31 = 25.806,45; dihapus = 30.000,00 × 0.4% = 120,00; produksi bagus = 36.000,00 + 25.806,45 + 120,00 − 30.000,00 = **31.926,45**; stok akhir 25.806,45.
  - liter masuk: penimbangan dan premix 32.804,65 (keluar 32.804,65); dispersi dan penggilingan 32.804,65 (keluar 32.476,61); let-down dan tinting 32.476,61 (keluar 32.086,89); uji dan pengisian 32.086,89 (keluar 31.926,45). Unit input = 31.926,45 ÷ (1 − 0,01) × (1 − 0,012) × (1 − 0,005) = 32.804,65; reject = 878,20.
- **cat dekoratif solvent**: jual 13.000,00; target akhir = jual Februari 14.000,00 × 25 ÷ 31 = 11.290,32; dihapus = 12.500,00 × 0.5% = 62,50; produksi bagus = 13.000,00 + 11.290,32 + 62,50 − 12.500,00 = **11.852,82**; stok akhir 11.290,32.
  - liter masuk: penimbangan dan premix 12.252,99 (keluar 12.252,99); dispersi dan penggilingan 12.252,99 (keluar 12.105,96); let-down dan tinting 12.105,96 (keluar 11.924,37); uji dan pengisian 11.924,37 (keluar 11.852,82). Unit input = 11.852,82 ÷ (1 − 0,012) × (1 − 0,015) × (1 − 0,006) = 12.252,99; reject = 400,17.
- **cat industri dan coating**: jual 8.000,00; target akhir = jual Februari 9.500,00 × 15 ÷ 31 = 4.596,77; dihapus = 4.500,00 × 0.3% = 13,50; produksi bagus = 8.000,00 + 4.596,77 + 13,50 − 4.500,00 = **8.110,27**; stok akhir 4.596,77.
  - liter masuk: penimbangan dan premix 8.469,57 (keluar 8.469,57); dispersi dan penggilingan 8.469,57 (keluar 8.342,53); let-down dan tinting 8.342,53 (keluar 8.175,68); uji dan pengisian 8.175,68 (keluar 8.110,27). Unit input = 8.110,27 ÷ (1 − 0,015) × (1 − 0,02) × (1 − 0,008) = 8.469,57; reject = 359,30.
- **kimia formulasi**: jual 7.000,00; target akhir = jual Februari 8.000,00 × 15 ÷ 31 = 3.870,97; dihapus = 3.600,00 × 1% = 36,00; produksi bagus = 7.000,00 + 3.870,97 + 36,00 − 3.600,00 = **7.306,97**; stok akhir 3.870,97.
  - liter masuk: penimbangan dan premix 7.410,42 (keluar 7.410,42); blending kimia 7.410,42 (keluar 7.336,31); uji dan pengisian 7.336,31 (keluar 7.306,97). Unit input = 7.306,97 ÷ (1 − 0,01) × (1 − 0,004) = 7.410,42; reject = 103,45.

### 4.2 Jam tersedia, jam mesin, utilisasi, shift tambahan (K-20..K-22a, K-31)
- penimbangan dan premix: jam kotor 350,00; henti = 0,04 + 0,5×30 ÷ 350,00 = 8.286%; jam tersedia 321,00; jam mesin = 32.804,65×0,0006 + 12.252,99×0,0007 + 8.469,57×0,0009 + 7.410,42×0,0004 = 38,85; utilisasi 12.1%.
- dispersi dan penggilingan: jam kotor 350,00; henti = 0,05 + 1,5×30 ÷ 350,00 = 17.86%; jam tersedia 287,50; jam mesin = 32.804,65×0,0026 + 12.252,99×0,00424 + 8.469,57×0,00896 = 213,13; utilisasi 74.13%; kekurangan 0,00 ÷ jam per shift 143,75 → dibulatkan ke atas, dibatasi cadangan → 0 shift; biaya = 0 × 38.000.000 × 1,06 = 0,00.
- let-down dan tinting: jam kotor 350,00; henti = 0,04 + 1×40 ÷ 350,00 = 15.43%; jam tersedia 296,00; jam mesin = 32.476,61×0,001 + 12.105,96×0,0012 + 8.342,53×0,002 = 63,69; utilisasi 21.52%.
- blending kimia: jam kotor 175,00; henti = 0,03 + 1×10 ÷ 175,00 = 8.714%; jam tersedia 159,75; jam mesin = 7.410,42×0,003 = 22,23; utilisasi 13.92%.
- uji dan pengisian: jam kotor 350,00; henti = 0,04 + 0,5×40 ÷ 350,00 = 9.714%; jam tersedia 316,00; jam mesin = 32.086,89×0,0008 + 11.924,37×0,0008 + 8.175,68×0,001 + 7.336,31×0,0007 = 48,52; utilisasi 15.35%.
- Utilisasi penentu 74.13%; faktor serap = min(1; 74.13% ÷ 85%) = **0.8721521078**.
- Jam mesin per produk: cat dekoratif air 163,12; cat dekoratif solvent 84,60; cat industri dan coating 108,37; kimia formulasi 30,33 (jumlah 386,42). Jam orang per produk: cat dekoratif air 211,50; cat dekoratif solvent 99,61; cat industri dan coating 104,77; kimia formulasi 44,37.

### 4.3 Bahan (K-24..K-27)
- **cat dekoratif air**: titanium dioksida = 32.804,65 × 0,25 × (1 − 0,01) × 1,01 = 8.200,3428; pigmen dan ekstender = 32.804,65 × 0,35 × (1 − 0,01) × 1,015 = 11.537,3140; resin dan binder = 32.804,65 × 0,3 × (1 − 0,01) × 1,01 = 9.840,4114; pelarut dan air = 32.804,65 × 0,35 × (1 − 0,01) × 1,02 = 11.594,1481; aditif = 32.804,65 × 0,03 × (1 − 0,01) × 1,02 = 993,7841; tinter = keluar let-down 32.086,89 × 0,006 × 1,03 = 198,2970; kaleng dan kemasan = 31.926,45 × 0,32 × 1,01 = 10.318,6292.
- **cat dekoratif solvent**: titanium dioksida = 12.252,99 × 0,2 × (1 − 0,008) × 1,01 = 2.455,3040; pigmen dan ekstender = 12.252,99 × 0,3 × (1 − 0,008) × 1,015 = 3.701,1884; resin dan binder = 12.252,99 × 0,4 × (1 − 0,008) × 1,01 = 4.910,6079; pelarut dan air = 12.252,99 × 0,3 × (1 − 0,008) × 1,02 = 3.719,4209; aditif = 12.252,99 × 0,03 × (1 − 0,008) × 1,02 = 371,9421; tinter = keluar let-down 11.924,37 × 0,004 × 1,03 = 49,1284; kaleng dan kemasan = 11.852,82 × 0,45 × 1,01 = 5.387,1079.
- **cat industri dan coating**: titanium dioksida = 8.469,57 × 0,15 × (1 − 0,005) × 1,01 = 1.276,7247; pigmen dan ekstender = 8.469,57 × 0,25 × (1 − 0,005) × 1,015 = 2.138,4086; resin dan binder = 8.469,57 × 0,5 × (1 − 0,005) × 1,01 = 4.255,7491; pelarut dan air = 8.469,57 × 0,35 × (1 − 0,005) × 1,02 = 3.008,5197; aditif = 8.469,57 × 0,04 × (1 − 0,005) × 1,02 = 343,8308; tinter = keluar let-down 8.175,68 × 0,008 × 1,03 = 67,3676; kaleng dan kemasan = 8.110,27 × 0,055 × 1,01 = 450,5257.
- **kimia formulasi**: pelarut dan air = 7.410,42 × 0,8 × (1 − 0) × 1,02 = 6.046,9004; aditif = 7.410,42 × 0,1 × (1 − 0) × 1,02 = 755,8626; bahan aktif kimia = 7.410,42 × 0,255 × (1 − 0) × 1,005 = 1.899,1047; kaleng dan kemasan = 7.306,97 × 0,052 × 1,01 = 383,7619.

| Bahan | Landed | Stok awal | Nilai awal | Pakai | Pakai bln berikut | Target | Beli | Beli Rp | Harga rata | Pakai Rp | Stok akhir | Nilai akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| titanium dioksida | 44.312,9388 | 21.000,0000 | 945.000.000,00 | 11.932,3715 | 19.507,9020 | 18.878,6148 | 9.810,9864 | 434.753.638,38 | 44.781,2226 | 534.346.186,09 | 18.878,6148 | 845.407.452,30 |
| pigmen dan ekstender | 6.040,3226 | 25.000,0000 | 147.500.000,00 | 17.376,9110 | 28.283,1490 | 18.247,1929 | 10.624,1039 | 64.173.014,79 | 5.941,8481 | 103.250.966,11 | 18.247,1929 | 108.422.048,68 |
| resin dan binder | 27.324,2972 | 24.000,0000 | 655.200.000,00 | 19.006,7685 | 30.071,5651 | 19.401,0097 | 14.407,7782 | 393.682.413,51 | 27.309,1145 | 519.058.016,61 | 19.401,0097 | 529.824.396,90 |
| pelarut dan air | 9.898,9899 | 22.000,0000 | 213.400.000,00 | 24.368,9890 | 36.757,1288 | 17.785,7075 | 20.154,6965 | 199.511.137,22 | 9.795,1396 | 238.697.649,57 | 17.785,7075 | 174.213.487,65 |
| aditif | 62.625,2505 | 2.400,0000 | 149.280.000,00 | 2.465,4196 | 3.630,3266 | 3.513,2193 | 3.578,6389 | 224.113.157,67 | 62.454,5425 | 153.976.652,02 | 3.513,2193 | 219.416.505,65 |
| bahan aktif kimia | 117.855,7114 | 1.900,0000 | 225.150.000,00 | 1.899,1047 | 2.266,6977 | 1.827,9820 | 1.827,0867 | 215.332.598,23 | 118.184,1578 | 224.444.084,80 | 1.827,9820 | 216.038.513,43 |
| tinter | 88.777,5551 | 150,0000 | 13.245.000,00 | 314,7930 | 502,8862 | 486,6641 | 651,4570 | 57.834.763,66 | 88.688,1763 | 27.918.413,12 | 486,6641 | 43.161.350,53 |
| kaleng dan kemasan | 6.319,5980 | 17.000,0000 | 106.250.000,00 | 16.540,0247 | 27.154,0397 | 17.518,7353 | 17.058,7600 | 107.804.505,45 | 6.284,8590 | 103.951.723,64 | 17.518,7353 | 110.102.781,82 |
Landed = (PO × (1 − potongan lot) + angkut) ÷ (1 − susut terima); target = pakai bulan berikut × hari stok ÷ 31; beli = pakai + target − stok awal. Pembelian bahan = **1.697.205.228,92**; persediaan bahan = **2.246.586.536,95**.

### 4.4 Energi proses (K-28)
- cat dekoratif air: penimbangan dan premix/listrik: 32.804,65 × 0,02 × 1.450 × 1.004000000 = 955.140,24 + dispersi dan penggilingan/listrik: 32.476,61 × 0,15 × 1.450 × 1.004000000 = 7.091.916,30 + let-down dan tinting/listrik: 32.086,89 × 0,03 × 1.450 × 1.004000000 = 1.401.362,66 + uji dan pengisian/listrik: 31.926,45 × 0,01 × 1.450 × 1.004000000 = 464.785,28; jumlah **9.913.204,49**.
- cat dekoratif solvent: penimbangan dan premix/listrik: 12.252,99 × 0,02 × 1.450 × 1.004000000 = 356.758,18 + dispersi dan penggilingan/listrik: 12.105,96 × 0,2 × 1.450 × 1.004000000 = 3.524.770,78 + let-down dan tinting/listrik: 11.924,37 × 0,03 × 1.450 × 1.004000000 = 520.784,88 + uji dan pengisian/listrik: 11.852,82 × 0,01 × 1.450 × 1.004000000 = 172.553,39; jumlah **4.574.867,23**.
- cat industri dan coating: penimbangan dan premix/listrik: 8.469,57 × 0,03 × 1.450 × 1.004000000 = 369.900,17 + dispersi dan penggilingan/listrik: 8.342,53 × 0,35 × 1.450 × 1.004000000 = 4.250.769,43 + let-down dan tinting/listrik: 8.175,68 × 0,05 × 1.450 × 1.004000000 = 595.107,72 + let-down dan tinting/uap: 8.175,68 × 0,3 × 380 × 1.004000000 = 935.755,59 + uji dan pengisian/listrik: 8.110,27 × 0,012 × 1.450 × 1.004000000 = 141.683,25; jumlah **6.293.216,15**.
- kimia formulasi: penimbangan dan premix/listrik: 7.410,42 × 0,01 × 1.450 × 1.004000000 = 107.880,85 + blending kimia/listrik: 7.336,31 × 0,05 × 1.450 × 1.004000000 = 534.010,22 + blending kimia/uap: 7.336,31 × 0,2 × 380 × 1.004000000 = 559.790,03 + uji dan pengisian/listrik: 7.306,97 × 0,008 × 1.450 × 1.004000000 = 85.099,87; jumlah **1.286.780,97**.
- Energi total 22.068.068,84.

### 4.5 SDM (K-51..K-58)
| Kelompok | Dasar upah | Gaji+lembur | Upah harian+borongan+shift | THR akru | Bonus akru | BPJS | Biaya SDM | Utang gaji | Utang BPJS | THR dibayar | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.088.000,00 | 179.097.600,00 | 14.565.979,77 | 13.568.000,00 | 13.568.000,00 | 17.160.806,40 | 237.960.386,17 | 31.236.061,25 | 5.535.744,00 | 0,00 | 128.768.000,00 | 13.568.000,00 |
| TIDAK_LANGSUNG | 4.664.000,00 | 58.766.400,00 | 0,00 | 4.664.000,00 | 4.664.000,00 | 5.899.027,20 | 73.993.427,20 | 9.478.451,61 | 1.902.912,00 | 0,00 | 44.264.000,00 | 4.664.000,00 |
| STAF_PABRIK | 9.540.000,00 | 76.320.000,00 | 0,00 | 6.360.000,00 | 6.360.000,00 | 8.044.128,00 | 97.084.128,00 | 12.309.677,42 | 2.594.880,00 | 0,00 | 60.360.000,00 | 6.360.000,00 |
| JUAL | 7.738.000,00 | 108.332.000,00 | 0,00 | 9.027.666,67 | 9.027.666,67 | 11.418.192,80 | 137.805.526,13 | 17.472.903,23 | 3.683.288,00 | 0,00 | 85.627.666,67 | 9.027.666,67 |
| UMUM | 11.660.000,00 | 104.940.000,00 | 0,00 | 8.745.000,00 | 8.745.000,00 | 10.761.876,00 | 133.191.876,00 | 16.925.806,45 | 3.471.572,90 | 0,00 | 82.945.000,00 | 8.745.000,00 |
Upah harian LANGSUNG = jam orang let-down 128,59 × 24.000 × 1,06 = 3.271.284,49; borongan = liter keluar uji 59.196,52 × 180 × 1,06 = 11.294.695,28; shift tambahan 0,00; jumlah (K-52) **14.565.979,77**. Utang gaji = (gaji + harian) × 5 ÷ 31; utang BPJS = BPJS × 10 ÷ 31.

### 4.6 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
- mesin dispersi dan giling (PABRIK): harga awal 3.000.000.000,00, akum awal 2.100.000.000,00, capex 0,00, pindah AdP 0,00, penyusutan 25.000.000,00 → harga 3.000.000.000,00, akum 2.125.000.000,00, AdP 0,00.
- tangki dan mesin pengisian (PABRIK): harga awal 1.200.000.000,00, akum awal 600.000.000,00, capex 0,00, pindah AdP 0,00, penyusutan 12.500.000,00 → harga 1.200.000.000,00, akum 612.500.000,00, AdP 0,00.
- mesin giling baru (PABRIK): harga awal 0,00, akum awal 0,00, capex 0,00, pindah AdP 0,00, penyusutan 0,00 → harga 0,00, akum 0,00, AdP 0,00.
- kendaraan distribusi (JUAL): harga awal 480.000.000,00, akum awal 192.000.000,00, capex 0,00, pindah AdP 0,00, penyusutan 4.000.000,00 → harga 480.000.000,00, akum 196.000.000,00, AdP 0,00.
- peralatan kantor (UMUM): harga awal 60.000.000,00, akum awal 30.000.000,00, capex 0,00, pindah AdP 0,00, penyusutan 1.666.666,67 → harga 60.000.000,00, akum 31.666.666,67, AdP 0,00.
- Sewa: PV = 18.000.000 × (1 − (1 + 0,00916667)^−36) ÷ 0,00916667 × (1 + 0,00916667) = 554.847.642,17; bunga 0; liabilitas akhir 536.847.642,17; penyusutan hak guna 15.412.434,50; hak guna akhir 539.435.207,66; pokok 18.000.000,00.
- Prepaid: 15.000.000,00 + 36.000.000,00 − amortisasi 4.250.000,00 = 46.750.000,00.
- Penyusutan PABRIK (pool 3) 52.912.434,50; JUAL 4.000.000,00; UMUM 1.666.666,67; **penyusutan total 58.579.101,17** (K-101).

### 4.7 Pool overhead dan alokasi (K-29..K-32)
| Pool | Nilai | Variabel | Tetap | Terserap | Tidak terserap | ke cat dekoratif air | ke cat dekoratif solvent | ke cat industri dan coating | ke kimia formulasi |
|---|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 73.993.427,20 | 0,00 | 73.993.427,20 | 64.533.523,49 | 9.459.903,71 | 29.654.356,12 | 13.967.019,96 | 14.690.466,72 | 6.221.680,70 |
| staf pabrik | 97.084.128,00 | 0,00 | 97.084.128,00 | 84.672.126,87 | 12.412.001,13 | 38.908.419,49 | 18.325.627,08 | 19.274.835,69 | 8.163.244,61 |
| penyusutan pabrik | 52.912.434,50 | 0,00 | 52.912.434,50 | 46.147.691,28 | 6.764.743,22 | 19.480.556,93 | 10.102.841,95 | 12.942.063,47 | 3.622.228,93 |
| listrik pabrik | 30.120.000,00 | 12.048.000,00 | 18.072.000,00 | 15.761.532,89 | 2.310.467,11 | 11.739.377,93 | 6.088.177,06 | 7.799.149,42 | 2.182.828,48 |
| air dan utilitas | 10.040.000,00 | 3.012.000,00 | 7.028.000,00 | 6.129.485,01 | 898.514,99 | 3.858.941,03 | 2.001.291,41 | 2.563.718,27 | 717.534,30 |
| pemeliharaan mesin | 25.100.000,00 | 7.530.000,00 | 17.570.000,00 | 15.323.712,53 | 2.246.287,47 | 9.647.352,57 | 5.003.228,53 | 6.409.295,67 | 1.793.835,76 |
| pemeliharaan bangunan | 9.036.000,00 | 0,00 | 9.036.000,00 | 7.880.766,45 | 1.155.233,55 | 3.377.471,33 | 1.970.191,61 | 1.407.279,72 | 1.125.823,78 |
| rumah tangga pabrik | 7.028.000,00 | 0,00 | 7.028.000,00 | 6.129.485,01 | 898.514,99 | 2.816.612,54 | 1.326.607,24 | 1.395.321,23 | 590.944,00 |
| mutu dan sanitasi | 18.072.000,00 | 3.614.400,00 | 14.457.600,00 | 12.609.226,31 | 1.848.373,69 | 8.749.886,89 | 3.248.430,43 | 2.222.733,13 | 2.002.575,86 |
| asuransi pabrik | 6.024.000,00 | 0,00 | 6.024.000,00 | 5.253.844,30 | 770.155,70 | 2.217.831,71 | 1.150.193,15 | 1.473.434,20 | 412.385,24 |
Bagian mengikuti kegiatan (K-29a) = tarif × jam mesin 386,42 × 1.004000000: listrik pabrik 11.638.940,62; air dan utilitas 1.939.823,44; pemeliharaan mesin 7.759.293,75; jumlah 21.338.057,80, dibagi per jam mesin: cat dekoratif air 9.007.541,62; cat dekoratif solvent 4.671.415,18; cat industri dan coating 5.984.232,16; kimia formulasi 1.674.868,84.
Beban kapasitas menganggur = Σ tetap × (1 − faktor serap) = **38.764.195,55**. Overhead per produk = alokasi pool + bagian kegiatan: cat dekoratif air 139.458.348,16; cat dekoratif solvent 67.855.023,60; cat industri dan coating 76.162.529,69; kimia formulasi 28.507.950,50.

### 4.8 Upah langsung, biaya produksi, WIP, barang jadi (K-33..K-37)
Sisa upah LANGSUNG = 237.960.386,17 − upah variabel 14.565.979,77 − shift 0,00 = 223.394.406,40, dibagi jam orang (jumlah 460,26).
- **cat dekoratif air**: upah variabel 7.743.976,65 (harian 1.652.409,68 + borongan 6.091.566,97) + shift 0,00 + sisa 223.394.406,40 × 211,50 ÷ 460,26 = 102.653.890,93 → upah langsung 110.397.867,57.
  - biaya produksi = bahan 962.577.624,71 + upah 110.397.867,57 + energi 9.913.204,49 + overhead 139.458.348,16 = **1.222.347.044,93**; WIP akhir = × 2 ÷ 31 = 78.861.099,67; selesai = 1.222.347.044,93 + 75.000.000,00 − 78.861.099,67 = 1.218.485.945,26.
  - biaya per liter = (1.095.000.000,00 + 1.218.485.945,26) ÷ (30.000,00 + 31.926,45) = 37.358,6066; beban pokok = 36.000,00 × itu = 1.344.909.838,37; dihapus = 120,00 × itu = 4.483.032,79; barang jadi akhir 964.093.074,10.
- **cat dekoratif solvent**: upah variabel 3.031.457,49 (harian 769.938,94 + borongan 2.261.518,55) + shift 0,00 + sisa 223.394.406,40 × 99,61 ÷ 460,26 = 48.349.353,39 → upah langsung 51.380.810,88.
  - biaya produksi = bahan 363.923.808,56 + upah 51.380.810,88 + energi 4.574.867,23 + overhead 67.855.023,60 = **487.734.510,28**; WIP akhir = × 2 ÷ 31 = 31.466.742,60; selesai = 487.734.510,28 + 40.000.000,00 − 31.466.742,60 = 496.267.767,68.
  - biaya per liter = (512.500.000,00 + 496.267.767,68) ÷ (12.500,00 + 11.852,82) = 41.423,0328; beban pokok = 13.000,00 × itu = 538.499.425,94; dihapus = 62,50 × itu = 2.588.939,55; barang jadi akhir 467.679.402,18.
- **cat industri dan coating**: upah variabel 2.396.376,19 (harian 848.935,88 + borongan 1.547.440,32) + shift 0,00 + sisa 223.394.406,40 × 104,77 ÷ 460,26 = 50.853.694,55 → upah langsung 53.250.070,74.
  - biaya produksi = bahan 245.849.000,66 + upah 53.250.070,74 + energi 6.293.216,15 + overhead 76.162.529,69 = **381.554.817,25**; WIP akhir = × 3 ÷ 31 = 36.924.659,73; selesai = 381.554.817,25 + 55.000.000,00 − 36.924.659,73 = 399.630.157,51.
  - biaya per liter = (211.500.000,00 + 399.630.157,51) ÷ (4.500,00 + 8.110,27) = 48.462,8762; beban pokok = 8.000,00 × itu = 387.703.009,87; dihapus = 13,50 × itu = 654.248,83; barang jadi akhir 222.772.898,82.
- **kimia formulasi**: upah variabel 1.394.169,45 (harian 0,00 + borongan 1.394.169,45) + shift 0,00 + sisa 223.394.406,40 × 44,37 ÷ 460,26 = 21.537.467,53 → upah langsung 22.931.636,98.
  - biaya produksi = bahan 333.293.258,03 + upah 22.931.636,98 + energi 1.286.780,97 + overhead 28.507.950,50 = **386.019.626,48**; WIP akhir = × 1 ÷ 31 = 12.452.246,02; selesai = 386.019.626,48 + 11.000.000,00 − 12.452.246,02 = 384.567.380,46.
  - biaya per liter = (185.400.000,00 + 384.567.380,46) ÷ (3.600,00 + 7.306,97) = 52.257,1804; beban pokok = 7.000,00 × itu = 365.800.262,51; dihapus = 36,00 × itu = 1.881.258,49; barang jadi akhir 202.285.859,46.
- **Beban pokok penjualan** = 2.636.912.536,70 + menganggur 38.764.195,55 + afkir 9.607.479,66 = **2.685.284.211,91** (K-37). Persediaan = 2.246.586.536,95 + 159.704.748,02 + 1.856.831.234,55.

### 4.9 Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| cat dekoratif air | distributor dan toko cat | 19.800 × 50.000 = 990.000.000,00 | 79.200.000,00 | 0,00 | 9.108.000,00 | 901.692.000,00 |
| cat dekoratif air | kontraktor dan proyek | 7.200 × 48.500 = 349.200.000,00 | 17.460.000,00 | 1.047.600,00 | 1.658.700,00 | 329.033.700,00 |
| cat dekoratif air | ritel modern | 5.400 × 54.000 = 291.600.000,00 | 34.992.000,00 | 0,00 | 5.132.160,00 | 251.475.840,00 |
| cat dekoratif air | daring | 3.600 × 56.000 = 201.600.000,00 | 12.096.000,00 | 0,00 | 5.685.120,00 | 183.818.880,00 |
| cat dekoratif solvent | distributor dan toko cat | 7.800 × 66.000 = 514.800.000,00 | 41.184.000,00 | 0,00 | 4.736.160,00 | 468.879.840,00 |
| cat dekoratif solvent | kontraktor dan proyek | 3.250 × 64.000 = 208.000.000,00 | 10.400.000,00 | 0,00 | 988.000,00 | 196.612.000,00 |
| cat dekoratif solvent | ritel modern | 1.300 × 70.000 = 91.000.000,00 | 10.920.000,00 | 0,00 | 1.601.600,00 | 78.478.400,00 |
| cat dekoratif solvent | daring | 650 × 72.000 = 46.800.000,00 | 2.808.000,00 | 0,00 | 1.319.760,00 | 42.672.240,00 |
| cat industri dan coating | kontraktor dan proyek | 2.400 × 86.000 = 206.400.000,00 | 10.320.000,00 | 0,00 | 980.400,00 | 195.099.600,00 |
| cat industri dan coating | pabrik pengguna | 5.600 × 83.000 = 464.800.000,00 | 9.296.000,00 | 1.859.200,00 | 1.366.512,00 | 452.278.288,00 |
| kimia formulasi | distributor dan toko cat | 2.800 × 74.000 = 207.200.000,00 | 16.576.000,00 | 0,00 | 1.906.240,00 | 188.717.760,00 |
| kimia formulasi | pabrik pengguna | 4.200 × 70.000 = 294.000.000,00 | 5.880.000,00 | 1.176.000,00 | 864.360,00 | 286.079.640,00 |
Afal: cat dekoratif air 878,20 × 30% × 9.000 = 2.371.140,57; cat dekoratif solvent 400,17 × 25% × 12.000 = 1.200.514,54; cat industri dan coating 359,30 × 20% × 15.000 = 1.077.898,95; kimia formulasi 103,45 × 10% × 6.000 = 62.069,65. **Pendapatan bersih** = neto 3.574.838.188,00 + afal 4.711.623,72 = **3.579.549.811,72**.

### 4.10 Beban penjualan (K-40..K-44, K-90)
- Pengiriman = 30.400×450 + 12.850×600 + 9.800×500 + 6.700×550 + 4.250×900 = 33.800.000,00; komisi = 720.745.300,00×1.5% + 226.491.120,00×5% = 22.135.735,50; promosi 45.180.000,00; listing 12.000.000,00.
- Piutang: distributor dan toko cat 1.559.289.600,00 × 1,11 × 45 ÷ 31 = 2.512.468.242,58 (cadangan 25.124.682,43); kontraktor dan proyek 720.745.300,00 × 1,11 × 75 ÷ 31 = 1.935.549.878,23 (cadangan 58.066.496,35); pabrik pengguna 738.357.928,00 × 1,11 × 60 ÷ 31 = 1.586.278.645,32 (cadangan 15.862.786,45); ritel modern 329.954.240,00 × 1,11 × 60 ÷ 31 = 708.869.431,74 (cadangan 10.633.041,48); daring 226.491.120,00 × 1,11 × 7 ÷ 31 = 56.768.903,30 (cadangan 0,00). Beban kerugian piutang = 109.687.006,70 − 67.800.000,00 = 41.887.006,70.
- **Beban penjualan** = 33.800.000,00 + 22.135.735,50 + 45.180.000,00 + 12.000.000,00 + SDM JUAL 137.805.526,13 + penyusutan JUAL 4.000.000,00 + 41.887.006,70 = **296.808.268,34**.

### 4.11 Beban umum, lain-lain, keuangan, pajak
- Beban umum = tunai 32.630.000,00 + SDM UMUM 133.191.876,00 + penyusutan UMUM 1.666.666,67 + imbalan 8.000.000,00 + amortisasi prepaid 4.250.000,00 = **179.738.542,67**.
- Lain-lain = laba pelepasan 0,00 + input 0,00 − provisi 0,00 = **0,00**. Laba usaha = **417.718.788,81**; EBITDA 476.297.889,98.
- Beban keuangan = bunga kredit investasi 1.800.000.000,00 × 10.5%/12 = 15.750.000,00 + bunga rekening koran 0,00 × 13%/12 = 0,00 + bunga sewa 0,00 − pendapatan bunga 500.000,00 = **15.250.000,00**. LSP **402.468.788,81**.
- PPh: PKP kumulatif 406.468.788,81 × 22% = 89.423.133,54; beban bulan ini = 89.423.133,54 − 0 = **89.423.133,54**; tangguhan 0,00. **Laba bersih 313.045.655,27**. Utang PPh = 0,00 + 89.423.133,54 − 30.000.000,00 = **59.423.133,54**.

### 4.12 PPN (K-80..K-82)
- Keluaran = (neto 3.574.838.188,00 + afal 4.711.623,72) × 11% = 393.750.479,29.
- Dasar non-bahan = beban umum tunai 32.630.000,00 + pool 4–10 termasuk bagian kegiatan 126.758.057,80 + energi 22.068.068,84 + kirim 33.800.000,00 + promosi 45.180.000,00 + listing 12.000.000,00 = **272.436.126,64**.
- Masukan = (1.697.205.228,92 + 272.436.126,64 + capex 0,00) × 11% × 90% = 194.994.494,20; setoran 150.000.000,00; saldo = 150.000.000,00 + 393.750.479,29 − 194.994.494,20 − 150.000.000,00 = **198.755.985,09**.

### 4.13 Modal kerja (K-90..K-96)
- Utang bahan = 1.697.205.228,92 × 1,099 × 45 ÷ 31 = 2.707.589.825,68; utang lain = 272.436.126,64 × 1,099 × 20 ÷ 31 = 193.166.002,05; akrual = (32.630.000,00 + 126.758.057,80 + 22.068.068,84) × 5 ÷ 31 = 29.267.117,20; imbalan 348.000.000,00.
- **Aset MK** = piutang 6.799.935.101,17 − cadangan 109.687.006,70 + persediaan 4.263.122.519,53 + prepaid 46.750.000,00 = **11.000.120.613,99**.
- **Liabilitas MK** = 2.707.589.825,68 + 193.166.002,05 + 29.267.117,20 + THR 401.964.666,67 + gaji 87.422.899,96 + BPJS 17.188.396,90 + bonus 42.364.666,67 + imbalan 348.000.000,00 + PPh 59.423.133,54 + PPN 198.755.985,09 = **4.085.142.693,76**.

### 4.14 Arus kas (K-103, K-71)
- Operasi = 313.045.655,27 + 58.579.101,17 + 0,00 − 0,00 − (11.000.120.613,99 − 9.147.625.000,00) + (4.085.142.693,76 − 3.977.000.000,00) = **-1.372.728.163,79**.
- Investasi = 0,00 − 0,00 = **0,00**. Pendanaan sebelum revolver = cair 0,00 − angsuran 40.000.000,00 − pokok sewa 18.000.000,00 − dividen 0,00 = **-58.000.000,00**.
- Kas sebelum revolver = 1.500.000.000,00 + -1.372.728.163,79 + 0,00 + -58.000.000,00 = 69.271.836,21; kas minimum 500.000.000,00; revolver awal 0,00 → tarik 430.728.163,79. Pendanaan **372.728.163,79**; kas akhir **500.000.000,00**. Metode langsung: 500.000.000,00.

### 4.15 Neraca (K-102)
- Aset = kas 500.000.000,00 + MK 11.000.120.613,99 + aset tetap (4.740.000.000,00 − 2.965.166.666,67) + AdP 0,00 + hak guna 539.435.207,66 + pajak tangguhan 0,00 = **13.814.389.154,99**.
- Liabilitas = MK 4.085.142.693,76 + pinjaman 1.760.000.000,00 + 430.728.163,79 + sewa 536.847.642,17 = **6.812.718.499,72**.
- Ekuitas = modal 4.000.000.000,00 + saldo laba (2.688.625.000,00 + 313.045.655,27 − 0,00 = 3.001.670.655,27) + OCI 0,00 = **7.001.670.655,27**; selisih 0,00.

## 5. Hitungan tangan Februari 2027 (2027-02, 28 hari, hari kerja 23)

### 5.1 Rencana barang jadi dan alur liter (K-23, K-21)
- **cat dekoratif air**: jual 40.000,00; target akhir = jual Maret 56.000,00 × 20 ÷ 28 = 40.000,00; dihapus = 25.806,45 × 0.4% = 103,23; produksi bagus = 40.000,00 + 40.000,00 + 103,23 − 25.806,45 = **54.296,77**; stok akhir 40.000,00.
  - liter masuk: penimbangan dan premix 55.790,31 (keluar 55.790,31); dispersi dan penggilingan 55.790,31 (keluar 55.232,41); let-down dan tinting 55.232,41 (keluar 54.569,62); uji dan pengisian 54.569,62 (keluar 54.296,77). Unit input = 54.296,77 ÷ (1 − 0,01) × (1 − 0,012) × (1 − 0,005) = 55.790,31; reject = 1.493,54.
- **cat dekoratif solvent**: jual 14.000,00; target akhir = jual Maret 18.000,00 × 25 ÷ 28 = 16.071,43; dihapus = 11.290,32 × 0.5% = 56,45; produksi bagus = 14.000,00 + 16.071,43 + 56,45 − 11.290,32 = **18.837,56**; stok akhir 16.071,43.
  - liter masuk: penimbangan dan premix 19.473,55 (keluar 19.473,55); dispersi dan penggilingan 19.473,55 (keluar 19.239,86); let-down dan tinting 19.239,86 (keluar 18.951,27); uji dan pengisian 18.951,27 (keluar 18.837,56). Unit input = 18.837,56 ÷ (1 − 0,012) × (1 − 0,015) × (1 − 0,006) = 19.473,55; reject = 635,99.
- **cat industri dan coating**: jual 9.500,00; target akhir = jual Maret 10.500,00 × 15 ÷ 28 = 5.625,00; dihapus = 4.596,77 × 0.3% = 13,79; produksi bagus = 9.500,00 + 5.625,00 + 13,79 − 4.596,77 = **10.542,02**; stok akhir 5.625,00.
  - liter masuk: penimbangan dan premix 11.009,05 (keluar 11.009,05); dispersi dan penggilingan 11.009,05 (keluar 10.843,91); let-down dan tinting 10.843,91 (keluar 10.627,03); uji dan pengisian 10.627,03 (keluar 10.542,02). Unit input = 10.542,02 ÷ (1 − 0,015) × (1 − 0,02) × (1 − 0,008) = 11.009,05; reject = 467,03.
- **kimia formulasi**: jual 8.000,00; target akhir = jual Maret 8.500,00 × 15 ÷ 28 = 4.553,57; dihapus = 3.870,97 × 1% = 38,71; produksi bagus = 8.000,00 + 4.553,57 + 38,71 − 3.870,97 = **8.721,31**; stok akhir 4.553,57.
  - liter masuk: penimbangan dan premix 8.844,79 (keluar 8.844,79); blending kimia 8.844,79 (keluar 8.756,34); uji dan pengisian 8.756,34 (keluar 8.721,31). Unit input = 8.721,31 ÷ (1 − 0,01) × (1 − 0,004) = 8.844,79; reject = 123,47.

### 5.2 Jam tersedia, jam mesin, utilisasi, shift tambahan (K-20..K-22a, K-31)
- penimbangan dan premix: jam kotor 322,00; henti = 0,04 + 0,5×30 ÷ 322,00 = 8.658%; jam tersedia 294,12; jam mesin = 55.790,31×0,0006 + 19.473,55×0,0007 + 11.009,05×0,0009 + 8.844,79×0,0004 = 60,55; utilisasi 20.59%.
- dispersi dan penggilingan: jam kotor 322,00; henti = 0,05 + 1,5×30 ÷ 322,00 = 18.98%; jam tersedia 260,90; jam mesin = 55.790,31×0,0026 + 19.473,55×0,00424 + 11.009,05×0,00896 = 326,26; utilisasi 125.1%; kekurangan 65,36 ÷ jam per shift 130,45 → dibulatkan ke atas, dibatasi cadangan → 1 shift; biaya = 1 × 38.000.000 × 1,06 = 40.280.000,00.
- let-down dan tinting: jam kotor 322,00; henti = 0,04 + 1×40 ÷ 322,00 = 16.42%; jam tersedia 269,12; jam mesin = 55.232,41×0,001 + 19.239,86×0,0012 + 10.843,91×0,002 = 100,01; utilisasi 37.16%.
- blending kimia: jam kotor 161,00; henti = 0,03 + 1×10 ÷ 161,00 = 9.211%; jam tersedia 146,17; jam mesin = 8.844,79×0,003 = 26,53; utilisasi 18.15%.
- uji dan pengisian: jam kotor 322,00; henti = 0,04 + 0,5×40 ÷ 322,00 = 10.21%; jam tersedia 289,12; jam mesin = 54.569,62×0,0008 + 18.951,27×0,0008 + 10.627,03×0,001 + 8.756,34×0,0007 = 75,57; utilisasi 26.14%.
- Utilisasi penentu 125.1%; faktor serap = min(1; 125.1% ÷ 85%) = **1.0000000000**.
- Jam mesin per produk: cat dekoratif air 277,42; cat dekoratif solvent 134,45; cat industri dan coating 140,86; kimia formulasi 36,20 (jumlah 588,93). Jam orang per produk: cat dekoratif air 359,69; cat dekoratif solvent 158,32; cat industri dan coating 136,19; kimia formulasi 52,96.

### 5.3 Bahan (K-24..K-27)
- **cat dekoratif air**: titanium dioksida = 55.790,31 × 0,25 × (1 − 0,01) × 1,01 = 13.946,1838; pigmen dan ekstender = 55.790,31 × 0,35 × (1 − 0,01) × 1,015 = 19.621,3141; resin dan binder = 55.790,31 × 0,3 × (1 − 0,01) × 1,01 = 16.735,4206; pelarut dan air = 55.790,31 × 0,35 × (1 − 0,01) × 1,02 = 19.717,9708; aditif = 55.790,31 × 0,03 × (1 − 0,01) × 1,02 = 1.690,1118; tinter = keluar let-down 54.569,62 × 0,006 × 1,03 = 337,2403; kaleng dan kemasan = 54.296,77 × 0,32 × 1,01 = 17.548,7174.
- **cat dekoratif solvent**: titanium dioksida = 19.473,55 × 0,2 × (1 − 0,008) × 1,01 = 3.902,1870; pigmen dan ekstender = 19.473,55 × 0,3 × (1 − 0,008) × 1,015 = 5.882,2571; resin dan binder = 19.473,55 × 0,4 × (1 − 0,008) × 1,01 = 7.804,3740; pelarut dan air = 19.473,55 × 0,3 × (1 − 0,008) × 1,02 = 5.911,2337; aditif = 19.473,55 × 0,03 × (1 − 0,008) × 1,02 = 591,1234; tinter = keluar let-down 18.951,27 × 0,004 × 1,03 = 78,0792; kaleng dan kemasan = 18.837,56 × 0,45 × 1,01 = 8.561,6699.
- **cat industri dan coating**: titanium dioksida = 11.009,05 × 0,15 × (1 − 0,005) × 1,01 = 1.659,5312; pigmen dan ekstender = 11.009,05 × 0,25 × (1 − 0,005) × 1,015 = 2.779,5778; resin dan binder = 11.009,05 × 0,5 × (1 − 0,005) × 1,01 = 5.531,7705; pelarut dan air = 11.009,05 × 0,35 × (1 − 0,005) × 1,02 = 3.910,5784; aditif = 11.009,05 × 0,04 × (1 − 0,005) × 1,02 = 446,9232; tinter = keluar let-down 10.627,03 × 0,008 × 1,03 = 87,5667; kaleng dan kemasan = 10.542,02 × 0,055 × 1,01 = 585,6090.
- **kimia formulasi**: pelarut dan air = 8.844,79 × 0,8 × (1 − 0) × 1,02 = 7.217,3459; aditif = 8.844,79 × 0,1 × (1 − 0) × 1,02 = 902,1682; bahan aktif kimia = 8.844,79 × 0,255 × (1 − 0) × 1,005 = 2.266,6977; kaleng dan kemasan = 8.721,31 × 0,052 × 1,01 = 458,0434.

| Bahan | Landed | Stok awal | Nilai awal | Pakai | Pakai bln berikut | Target | Beli | Beli Rp | Harga rata | Pakai Rp | Stok akhir | Nilai akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| titanium dioksida | 46.807,9238 | 18.878,6148 | 845.407.452,30 | 19.507,9020 | 18.423,5281 | 19.739,4944 | 20.368,7816 | 953.420.376,21 | 45.833,0486 | 894.106.620,11 | 19.739,4944 | 904.721.208,39 |
| pigmen dan ekstender | 6.040,3226 | 18.247,1929 | 108.422.048,68 | 28.283,1490 | 26.685,3446 | 19.060,9604 | 29.096,9165 | 175.754.761,74 | 6.002,3689 | 169.765.894,17 | 19.060,9604 | 114.410.916,25 |
| resin dan binder | 27.324,2972 | 19.401,0097 | 529.824.396,90 | 30.071,5651 | 28.195,8360 | 20.139,8829 | 30.810,4382 | 841.873.570,76 | 27.318,4308 | 821.507.970,75 | 20.139,8829 | 550.189.996,90 |
| pelarut dan air | 9.898,9899 | 17.785,7075 | 174.213.487,65 | 36.757,1288 | 34.580,9533 | 18.525,5107 | 37.496,9320 | 371.181.751,38 | 9.865,5788 | 362.630.352,32 | 18.525,5107 | 182.764.886,71 |
| aditif | 62.625,2505 | 3.513,2193 | 219.416.505,65 | 3.630,3266 | 3.407,3535 | 3.650,7359 | 3.767,8433 | 235.962.127,70 | 62.542,8814 | 227.051.088,11 | 3.650,7359 | 228.327.545,24 |
| bahan aktif kimia | 117.855,7114 | 1.827,9820 | 216.038.513,43 | 2.266,6977 | 2.106,4814 | 1.880,7870 | 2.319,5026 | 273.366.634,53 | 118.000,4725 | 267.471.397,39 | 1.880,7870 | 221.933.750,57 |
| tinter | 88.777,5551 | 486,6641 | 43.161.350,53 | 502,8862 | 476,1005 | 510,1077 | 526,3298 | 46.726.276,85 | 88.734,6156 | 44.623.415,90 | 510,1077 | 45.264.211,48 |
| kaleng dan kemasan | 6.319,5980 | 17.518,7353 | 110.102.781,82 | 27.154,0397 | 25.390,0950 | 18.135,7822 | 27.771,0866 | 175.502.103,01 | 6.306,1605 | 171.237.732,08 | 18.135,7822 | 114.367.152,75 |
Landed = (PO × (1 − potongan lot) + angkut) ÷ (1 − susut terima); target = pakai bulan berikut × hari stok ÷ 28; beli = pakai + target − stok awal. Pembelian bahan = **3.073.787.602,18**; persediaan bahan = **2.361.979.668,30**.

### 5.4 Energi proses (K-28)
- cat dekoratif air: penimbangan dan premix/listrik: 55.790,31 × 0,02 × 1.450 × 1.008016000 = 1.630.888,36 + dispersi dan penggilingan/listrik: 55.232,41 × 0,15 × 1.450 × 1.008016000 = 12.109.346,05 + let-down dan tinting/listrik: 54.569,62 × 0,03 × 1.450 × 1.008016000 = 2.392.806,78 + uji dan pengisian/listrik: 54.296,77 × 0,01 × 1.450 × 1.008016000 = 793.614,25; jumlah **16.926.655,43**.
- cat dekoratif solvent: penimbangan dan premix/listrik: 19.473,55 × 0,02 × 1.450 × 1.008016000 = 569.259,72 + dispersi dan penggilingan/listrik: 19.239,86 × 0,2 × 1.450 × 1.008016000 = 5.624.286,07 + let-down dan tinting/listrik: 18.951,27 × 0,03 × 1.450 × 1.008016000 = 830.988,27 + uji dan pengisian/listrik: 18.837,56 × 0,01 × 1.450 × 1.008016000 = 275.334,11; jumlah **7.299.868,17**.
- cat industri dan coating: penimbangan dan premix/listrik: 11.009,05 × 0,03 × 1.450 × 1.008016000 = 482.732,32 + dispersi dan penggilingan/listrik: 10.843,91 × 0,35 × 1.450 × 1.008016000 = 5.547.398,96 + let-down dan tinting/listrik: 10.627,03 × 0,05 × 1.450 × 1.008016000 = 776.635,85 + let-down dan tinting/uap: 10.627,03 × 0,3 × 380 × 1.008016000 = 1.221.192,93 + uji dan pengisian/listrik: 10.542,02 × 0,012 × 1.450 × 1.008016000 = 184.901,46; jumlah **8.212.861,53**.
- kimia formulasi: penimbangan dan premix/listrik: 8.844,79 × 0,01 × 1.450 × 1.008016000 = 129.277,45 + blending kimia/listrik: 8.756,34 × 0,05 × 1.450 × 1.008016000 = 639.923,39 + blending kimia/uap: 8.756,34 × 0,2 × 380 × 1.008016000 = 670.816,24 + uji dan pengisian/listrik: 8.721,31 × 0,008 × 1.450 × 1.008016000 = 101.978,19; jumlah **1.541.995,28**.
- Energi total 33.981.380,41.

### 5.5 SDM (K-51..K-58)
| Kelompok | Dasar upah | Gaji+lembur | Upah harian+borongan+shift | THR akru | Bonus akru | BPJS | Biaya SDM | Utang gaji | Utang BPJS | THR dibayar | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.088.000,00 | 179.097.600,00 | 63.046.830,50 | 13.568.000,00 | 13.568.000,00 | 17.160.806,40 | 286.441.236,90 | 43.240.076,87 | 6.128.859,43 | 0,00 | 142.336.000,00 | 27.136.000,00 |
| TIDAK_LANGSUNG | 4.664.000,00 | 58.766.400,00 | 0,00 | 4.664.000,00 | 4.664.000,00 | 5.899.027,20 | 73.993.427,20 | 10.494.000,00 | 2.106.795,43 | 0,00 | 48.928.000,00 | 9.328.000,00 |
| STAF_PABRIK | 9.540.000,00 | 76.320.000,00 | 0,00 | 6.360.000,00 | 6.360.000,00 | 8.044.128,00 | 97.084.128,00 | 13.628.571,43 | 2.872.902,86 | 0,00 | 66.720.000,00 | 12.720.000,00 |
| JUAL | 7.738.000,00 | 108.332.000,00 | 0,00 | 9.027.666,67 | 9.027.666,67 | 11.418.192,80 | 137.805.526,13 | 19.345.000,00 | 4.077.926,00 | 0,00 | 94.655.333,33 | 18.055.333,33 |
| UMUM | 11.660.000,00 | 104.940.000,00 | 0,00 | 8.745.000,00 | 8.745.000,00 | 10.761.876,00 | 133.191.876,00 | 18.739.285,71 | 3.843.527,14 | 0,00 | 91.690.000,00 | 17.490.000,00 |
Upah harian LANGSUNG = jam orang let-down 201,94 × 24.000 × 1,06 = 5.137.356,72; borongan = liter keluar uji 92.397,66 × 180 × 1,06 = 17.629.473,77; shift tambahan 40.280.000,00; jumlah (K-52) **63.046.830,50**. Utang gaji = (gaji + harian) × 5 ÷ 28; utang BPJS = BPJS × 10 ÷ 28.

### 5.6 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
- mesin dispersi dan giling (PABRIK): harga awal 3.000.000.000,00, akum awal 2.125.000.000,00, capex 0,00, pindah AdP 0,00, penyusutan 25.000.000,00 → harga 3.000.000.000,00, akum 2.150.000.000,00, AdP 0,00.
- tangki dan mesin pengisian (PABRIK): harga awal 1.200.000.000,00, akum awal 612.500.000,00, capex 0,00, pindah AdP 0,00, penyusutan 12.500.000,00 → harga 1.200.000.000,00, akum 625.000.000,00, AdP 0,00.
- mesin giling baru (PABRIK): harga awal 0,00, akum awal 0,00, capex 350.000.000,00, pindah AdP 0,00, penyusutan 0,00 → harga 0,00, akum 0,00, AdP 350.000.000,00.
- kendaraan distribusi (JUAL): harga awal 480.000.000,00, akum awal 196.000.000,00, capex 0,00, pindah AdP 0,00, penyusutan 0,00; **dilepas**: laba = 300.000.000,00 − (480.000.000,00 − 196.000.000,00) = 16.000.000,00 → harga 0,00, akum 0,00, AdP 0,00.
- peralatan kantor (UMUM): harga awal 60.000.000,00, akum awal 31.666.666,67, capex 0,00, pindah AdP 0,00, penyusutan 1.666.666,67 → harga 60.000.000,00, akum 33.333.333,33, AdP 0,00.
- Sewa: bunga = 536.847.642,17 × 11%/12 = 4.921.103,39; liabilitas akhir = 536.847.642,17 + 4.921.103,39 − 18.000.000,00 = 523.768.745,56; penyusutan 15.412.434,50; hak guna 524.022.773,16; pokok 13.078.896,61.
- Prepaid: 46.750.000,00 + 0,00 − amortisasi 4.250.000,00 = 42.500.000,00.
- Penyusutan PABRIK (pool 3) 52.912.434,50; JUAL 0,00; UMUM 1.666.666,67; **penyusutan total 54.579.101,17** (K-101).

### 5.7 Pool overhead dan alokasi (K-29..K-32)
| Pool | Nilai | Variabel | Tetap | Terserap | Tidak terserap | ke cat dekoratif air | ke cat dekoratif solvent | ke cat industri dan coating | ke kimia formulasi |
|---|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 73.993.427,20 | 0,00 | 73.993.427,20 | 73.993.427,20 | 0,00 | 37.636.225,71 | 16.565.355,22 | 14.250.100,34 | 5.541.745,92 |
| staf pabrik | 97.084.128,00 | 0,00 | 97.084.128,00 | 97.084.128,00 | 0,00 | 49.381.144,96 | 21.734.809,80 | 18.697.046,73 | 7.271.126,51 |
| penyusutan pabrik | 52.912.434,50 | 0,00 | 52.912.434,50 | 52.912.434,50 | 0,00 | 24.924.505,47 | 12.079.478,18 | 12.655.912,68 | 3.252.538,17 |
| listrik pabrik | 30.240.480,00 | 12.096.192,00 | 18.144.288,00 | 18.144.288,00 | 0,00 | 14.244.837,08 | 6.903.655,48 | 7.233.098,95 | 1.858.888,49 |
| air dan utilitas | 10.080.160,00 | 3.024.048,00 | 7.056.112,00 | 7.056.112,00 | 0,00 | 4.748.279,03 | 2.301.218,49 | 2.411.032,98 | 619.629,50 |
| pemeliharaan mesin | 25.200.400,00 | 7.560.120,00 | 17.640.280,00 | 17.640.280,00 | 0,00 | 11.870.697,57 | 5.753.046,23 | 6.027.582,46 | 1.549.073,74 |
| pemeliharaan bangunan | 9.072.144,00 | 0,00 | 9.072.144,00 | 9.072.144,00 | 0,00 | 3.888.061,71 | 2.268.036,00 | 1.620.025,71 | 1.296.020,57 |
| rumah tangga pabrik | 7.056.112,00 | 0,00 | 7.056.112,00 | 7.056.112,00 | 0,00 | 3.589.040,73 | 1.579.694,39 | 1.358.908,59 | 528.468,29 |
| mutu dan sanitasi | 18.144.288,00 | 3.628.857,60 | 14.515.430,40 | 14.515.430,40 | 0,00 | 10.662.351,13 | 3.699.163,65 | 2.070.153,88 | 1.712.619,34 |
| asuransi pabrik | 6.048.096,00 | 0,00 | 6.048.096,00 | 6.048.096,00 | 0,00 | 2.848.967,42 | 1.380.731,10 | 1.446.619,79 | 371.777,70 |
Bagian mengikuti kegiatan (K-29a) = tarif × jam mesin 588,93 × 1.008016000: listrik pabrik 17.809.557,35; air dan utilitas 2.968.259,56; pemeliharaan mesin 11.873.038,23; jumlah 32.650.855,13, dibagi per jam mesin: cat dekoratif air 15.380.248,99; cat dekoratif solvent 7.453.924,51; cat industri dan coating 7.809.626,90; kimia formulasi 2.007.054,74.
Beban kapasitas menganggur = Σ tetap × (1 − faktor serap) = **0,00**. Overhead per produk = alokasi pool + bagian kegiatan: cat dekoratif air 179.174.359,80; cat dekoratif solvent 81.719.113,06; cat industri dan coating 75.580.109,01; kimia formulasi 26.008.942,97.

### 5.8 Upah langsung, biaya produksi, WIP, barang jadi (K-33..K-37)
Sisa upah LANGSUNG = 286.441.236,90 − upah variabel 22.766.830,50 − shift 40.280.000,00 = 223.394.406,40, dibagi jam orang (jumlah 707,16).
- **cat dekoratif air**: upah variabel 13.170.049,60 (harian 2.810.225,08 + borongan 10.359.824,52) + shift 17.908.237,84 + sisa 223.394.406,40 × 359,69 ÷ 707,16 = 113.627.961,57 → upah langsung 144.706.249,01.
  - biaya produksi = bahan 1.654.979.488,09 + upah 144.706.249,01 + energi 16.926.655,43 + overhead 179.174.359,80 = **1.995.786.752,33**; WIP akhir = × 2 ÷ 28 = 142.556.196,60; selesai = 1.995.786.752,33 + 78.861.099,67 − 142.556.196,60 = 1.932.091.655,41.
  - biaya per liter = (964.093.074,10 + 1.932.091.655,41) ÷ (25.806,45 + 54.296,77) = 36.155,6567; beban pokok = 40.000,00 × itu = 1.446.226.266,35; dihapus = 103,23 × itu = 3.732.196,82; barang jadi akhir 1.446.226.266,35.
- **cat dekoratif solvent**: upah variabel 4.817.861,29 (harian 1.223.655,30 + borongan 3.594.205,99) + shift 10.193.693,88 + sisa 223.394.406,40 × 158,32 ÷ 707,16 = 50.012.654,32 → upah langsung 65.024.209,49.
  - biaya produksi = bahan 583.567.747,98 + upah 65.024.209,49 + energi 7.299.868,17 + overhead 81.719.113,06 = **737.610.938,69**; WIP akhir = × 2 ÷ 28 = 52.686.495,62; selesai = 737.610.938,69 + 31.466.742,60 − 52.686.495,62 = 716.391.185,67.
  - biaya per liter = (467.679.402,18 + 716.391.185,67) ÷ (11.290,32 + 18.837,56) = 39.301,4902; beban pokok = 14.000,00 × itu = 550.220.862,82; dihapus = 56,45 × itu = 2.218.632,51; barang jadi akhir 631.631.092,52.
- **cat industri dan coating**: upah variabel 3.114.893,02 (harian 1.103.476,34 + borongan 2.011.416,68) + shift 12.178.068,28 + sisa 223.394.406,40 × 136,19 ÷ 707,16 = 43.022.641,72 → upah langsung 58.315.603,01.
  - biaya produksi = bahan 321.859.847,00 + upah 58.315.603,01 + energi 8.212.861,53 + overhead 75.580.109,01 = **463.968.420,56**; WIP akhir = × 3 ÷ 28 = 49.710.902,20; selesai = 463.968.420,56 + 36.924.659,73 − 49.710.902,20 = 451.182.178,09.
  - biaya per liter = (222.772.898,82 + 451.182.178,09) ÷ (4.596,77 + 10.542,02) = 44.518,4234; beban pokok = 9.500,00 × itu = 422.925.022,03; dihapus = 13,79 × itu = 613.923,42; barang jadi akhir 250.416.131,46.
- **kimia formulasi**: upah variabel 1.664.026,59 (harian 0,00 + borongan 1.664.026,59) + shift 0,00 + sisa 223.394.406,40 × 52,96 ÷ 707,16 = 16.731.148,79 → upah langsung 18.395.175,38.
  - biaya produksi = bahan 397.987.387,76 + upah 18.395.175,38 + energi 1.541.995,28 + overhead 26.008.942,97 = **443.933.501,39**; WIP akhir = × 1 ÷ 28 = 15.854.767,91; selesai = 443.933.501,39 + 12.452.246,02 − 15.854.767,91 = 440.530.979,50.
  - biaya per liter = (202.285.859,46 + 440.530.979,50) ÷ (3.870,97 + 8.721,31) = 51.048,4823; beban pokok = 8.000,00 × itu = 408.387.858,27; dihapus = 38,71 × itu = 1.976.070,28; barang jadi akhir 232.452.910,40.
- **Beban pokok penjualan** = 2.827.760.009,47 + menganggur 0,00 + afkir 8.540.823,03 = **2.836.300.832,49** (K-37). Persediaan = 2.361.979.668,30 + 260.808.362,33 + 2.560.726.400,73.

### 5.9 Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| cat dekoratif air | distributor dan toko cat | 22.000 × 50.000 = 1.100.000.000,00 | 88.000.000,00 | 0,00 | 10.120.000,00 | 1.001.880.000,00 |
| cat dekoratif air | kontraktor dan proyek | 8.000 × 48.500 = 388.000.000,00 | 19.400.000,00 | 1.164.000,00 | 1.843.000,00 | 365.593.000,00 |
| cat dekoratif air | ritel modern | 6.000 × 54.000 = 324.000.000,00 | 38.880.000,00 | 0,00 | 5.702.400,00 | 279.417.600,00 |
| cat dekoratif air | daring | 4.000 × 56.000 = 224.000.000,00 | 13.440.000,00 | 0,00 | 6.316.800,00 | 204.243.200,00 |
| cat dekoratif solvent | distributor dan toko cat | 8.400 × 66.000 = 554.400.000,00 | 44.352.000,00 | 0,00 | 5.100.480,00 | 504.947.520,00 |
| cat dekoratif solvent | kontraktor dan proyek | 3.500 × 64.000 = 224.000.000,00 | 11.200.000,00 | 0,00 | 1.064.000,00 | 211.736.000,00 |
| cat dekoratif solvent | ritel modern | 1.400 × 70.000 = 98.000.000,00 | 11.760.000,00 | 0,00 | 1.724.800,00 | 84.515.200,00 |
| cat dekoratif solvent | daring | 700 × 72.000 = 50.400.000,00 | 3.024.000,00 | 0,00 | 1.421.280,00 | 45.954.720,00 |
| cat industri dan coating | kontraktor dan proyek | 2.850 × 86.000 = 245.100.000,00 | 12.255.000,00 | 0,00 | 1.164.225,00 | 231.680.775,00 |
| cat industri dan coating | pabrik pengguna | 6.650 × 83.000 = 551.950.000,00 | 11.039.000,00 | 2.207.800,00 | 1.622.733,00 | 537.080.467,00 |
| kimia formulasi | distributor dan toko cat | 3.200 × 74.000 = 236.800.000,00 | 18.944.000,00 | 0,00 | 2.178.560,00 | 215.677.440,00 |
| kimia formulasi | pabrik pengguna | 4.800 × 70.000 = 336.000.000,00 | 6.720.000,00 | 1.344.000,00 | 987.840,00 | 326.948.160,00 |
Afal: cat dekoratif air 1.493,54 × 30% × 9.000 = 4.032.558,51; cat dekoratif solvent 635,99 × 25% × 12.000 = 1.907.964,26; cat industri dan coating 467,03 × 20% × 15.000 = 1.401.090,50; kimia formulasi 123,47 × 10% × 6.000 = 74.083,93. **Pendapatan bersih** = neto 4.009.674.082,00 + afal 7.415.697,20 = **4.017.089.779,20**.

### 5.10 Beban penjualan (K-40..K-44, K-90)
- Pengiriman = 33.600×450 + 14.350×600 + 11.450×500 + 7.400×550 + 4.700×900 = 37.755.000,00; komisi = 809.009.775,00×1.5% + 250.197.920,00×5% = 24.645.042,62; promosi 45.360.720,00; listing 12.000.000,00.
- Piutang: distributor dan toko cat 1.722.504.960,00 × 1,11 × 45 ÷ 28 = 3.072.825.812,57 (cadangan 30.728.258,13); kontraktor dan proyek 809.009.775,00 × 1,11 × 75 ÷ 28 = 2.405.359.420,31 (cadangan 72.160.782,61); pabrik pengguna 864.028.627,00 × 1,11 × 60 ÷ 28 = 2.055.153.805,65 (cadangan 20.551.538,06); ritel modern 363.932.800,00 × 1,11 × 60 ÷ 28 = 865.640.160,00 (cadangan 12.984.602,40); daring 250.197.920,00 × 1,11 × 7 ÷ 28 = 69.429.922,80 (cadangan 0,00). Beban kerugian piutang = 136.425.181,19 − 109.687.006,70 = 26.738.174,49.
- **Beban penjualan** = 37.755.000,00 + 24.645.042,62 + 45.360.720,00 + 12.000.000,00 + SDM JUAL 137.805.526,13 + penyusutan JUAL 0,00 + 26.738.174,49 = **284.304.463,25**.

### 5.11 Beban umum, lain-lain, keuangan, pajak
- Beban umum = tunai 32.760.520,00 + SDM UMUM 133.191.876,00 + penyusutan UMUM 1.666.666,67 + imbalan 8.000.000,00 + amortisasi prepaid 4.250.000,00 = **179.869.062,67**.
- Lain-lain = laba pelepasan 16.000.000,00 + input 2.000.000,00 − provisi 0,00 = **18.000.000,00**. Laba usaha = **734.615.420,79**; EBITDA 789.194.521,97.
- Beban keuangan = bunga kredit investasi 1.760.000.000,00 × 10.5%/12 = 15.400.000,00 + bunga rekening koran 430.728.163,79 × 13%/12 = 4.666.221,77 + bunga sewa 4.921.103,39 − pendapatan bunga 500.000,00 = **24.487.325,16**. LSP **710.128.095,63**.
- PPh: PKP kumulatif 1.120.596.884,44 × 22% = 246.531.314,58; beban bulan ini = 246.531.314,58 − 89.423.133,54 = **157.108.181,04**; tangguhan 0,00. **Laba bersih 553.019.914,59**. Utang PPh = 59.423.133,54 + 157.108.181,04 − 30.000.000,00 = **186.531.314,58**.

### 5.12 PPN (K-80..K-82)
- Keluaran = (neto 4.009.674.082,00 + afal 7.415.697,20) × 11% = 441.879.875,71.
- Dasar non-bahan = beban umum tunai 32.760.520,00 + pool 4–10 termasuk bagian kegiatan 138.492.535,13 + energi 33.981.380,41 + kirim 37.755.000,00 + promosi 45.360.720,00 + listing 12.000.000,00 = **300.350.155,55**.
- Masukan = (3.073.787.602,18 + 300.350.155,55 + capex 350.000.000,00) × 11% × 90% = 368.689.638,01; setoran 198.755.985,09; saldo = 198.755.985,09 + 441.879.875,71 − 368.689.638,01 − 198.755.985,09 = **73.190.237,70**.

### 5.13 Modal kerja (K-90..K-96)
- Utang bahan = 3.073.787.602,18 × 1,099 × 45 ÷ 28 = 5.429.077.352,34; utang lain = 300.350.155,55 × 1,099 × 20 ÷ 28 = 235.774.872,10; akrual = (32.760.520,00 + 138.492.535,13 + 33.981.380,41) × 5 ÷ 28 = 36.649.006,35; imbalan 344.000.000,00.
- **Aset MK** = piutang 8.468.409.121,33 − cadangan 136.425.181,19 + persediaan 5.183.514.431,36 + prepaid 42.500.000,00 = **13.557.998.371,50**.
- **Liabilitas MK** = 5.429.077.352,34 + 235.774.872,10 + 36.649.006,35 + THR 444.329.333,33 + gaji 105.446.934,02 + BPJS 19.030.010,86 + bonus 84.729.333,33 + imbalan 344.000.000,00 + PPh 186.531.314,58 + PPN 73.190.237,70 = **6.958.758.394,61**.

### 5.14 Arus kas (K-103, K-71)
- Operasi = 553.019.914,59 + 54.579.101,17 + 0,00 − 16.000.000,00 − (13.557.998.371,50 − 11.000.120.613,99) + (6.958.758.394,61 − 4.085.142.693,76) = **907.336.959,11**.
- Investasi = 300.000.000,00 − 350.000.000,00 = **-50.000.000,00**. Pendanaan sebelum revolver = cair 400.000.000,00 − angsuran 40.000.000,00 − pokok sewa 13.078.896,61 − dividen 0,00 = **346.921.103,39**.
- Kas sebelum revolver = 500.000.000,00 + 907.336.959,11 + -50.000.000,00 + 346.921.103,39 = 1.704.258.062,49; kas minimum 500.000.000,00; revolver awal 430.728.163,79 → lunasi 430.728.163,79. Pendanaan **-83.807.060,41**; kas akhir **1.273.529.898,70**. Metode langsung: 1.273.529.898,70.

### 5.15 Neraca (K-102)
- Aset = kas 1.273.529.898,70 + MK 13.557.998.371,50 + aset tetap (4.260.000.000,00 − 2.808.333.333,33) + AdP 350.000.000,00 + hak guna 524.022.773,16 + pajak tangguhan 0,00 = **17.157.217.710,03**.
- Liabilitas = MK 6.958.758.394,61 + pinjaman 2.120.000.000,00 + 0,00 + sewa 523.768.745,56 = **9.602.527.140,17**.
- Ekuitas = modal 4.000.000.000,00 + saldo laba (3.001.670.655,27 + 553.019.914,59 − 0,00 = 3.554.690.569,86) + OCI 0,00 = **7.554.690.569,86**; selisih 0,00.

## 6. Hitungan tangan Maret 2027 (2027-03, 31 hari, hari kerja 26)

### 6.1 Rencana barang jadi dan alur liter (K-23, K-21)
- **cat dekoratif air**: jual 56.000,00; target akhir = jual Maret 56.000,00 × 20 ÷ 31 = 36.129,03; dihapus = 40.000,00 × 0.4% = 160,00; produksi bagus = 56.000,00 + 36.129,03 + 160,00 − 40.000,00 = **52.289,03**; stok akhir 36.129,03.
  - liter masuk: penimbangan dan premix 53.727,35 (keluar 53.727,35); dispersi dan penggilingan 53.727,35 (keluar 53.190,07); let-down dan tinting 53.190,07 (keluar 52.551,79); uji dan pengisian 52.551,79 (keluar 52.289,03). Unit input = 52.289,03 ÷ (1 − 0,01) × (1 − 0,012) × (1 − 0,005) = 53.727,35; reject = 1.438,31.
- **cat dekoratif solvent**: jual 18.000,00; target akhir = jual Maret 18.000,00 × 25 ÷ 31 = 14.516,13; dihapus = 16.071,43 × 0.5% = 80,36; produksi bagus = 18.000,00 + 14.516,13 + 80,36 − 16.071,43 = **16.525,06**; stok akhir 14.516,13.
  - liter masuk: penimbangan dan premix 17.082,97 (keluar 17.082,97); dispersi dan penggilingan 17.082,97 (keluar 16.877,98); let-down dan tinting 16.877,98 (keluar 16.624,81); uji dan pengisian 16.624,81 (keluar 16.525,06). Unit input = 16.525,06 ÷ (1 − 0,012) × (1 − 0,015) × (1 − 0,006) = 17.082,97; reject = 557,91.
- **cat industri dan coating**: jual 10.500,00; target akhir = jual Maret 10.500,00 × 15 ÷ 31 = 5.080,65; dihapus = 5.625,00 × 0.3% = 16,88; produksi bagus = 10.500,00 + 5.080,65 + 16,88 − 5.625,00 = **9.972,52**; stok akhir 5.080,65.
  - liter masuk: penimbangan dan premix 10.414,32 (keluar 10.414,32); dispersi dan penggilingan 10.414,32 (keluar 10.258,11); let-down dan tinting 10.258,11 (keluar 10.052,94); uji dan pengisian 10.052,94 (keluar 9.972,52). Unit input = 9.972,52 ÷ (1 − 0,015) × (1 − 0,02) × (1 − 0,008) = 10.414,32; reject = 441,80.
- **kimia formulasi**: jual 8.500,00; target akhir = jual Maret 8.500,00 × 15 ÷ 31 = 4.112,90; dihapus = 4.553,57 × 1% = 45,54; produksi bagus = 8.500,00 + 4.112,90 + 45,54 − 4.553,57 = **8.104,87**; stok akhir 4.112,90.
  - liter masuk: penimbangan dan premix 8.219,61 (keluar 8.219,61); blending kimia 8.219,61 (keluar 8.137,42); uji dan pengisian 8.137,42 (keluar 8.104,87). Unit input = 8.104,87 ÷ (1 − 0,01) × (1 − 0,004) = 8.219,61; reject = 114,75.

### 6.2 Jam tersedia, jam mesin, utilisasi, shift tambahan (K-20..K-22a, K-31)
- penimbangan dan premix: jam kotor 364,00; henti = 0,04 + 0,5×30 ÷ 364,00 = 8.121%; jam tersedia 334,44; jam mesin = 53.727,35×0,0006 + 17.082,97×0,0007 + 10.414,32×0,0009 + 8.219,61×0,0004 = 56,86; utilisasi 17%.
- dispersi dan penggilingan: jam kotor 364,00; henti = 0,05 + 1,5×30 ÷ 364,00 = 17.36%; jam tersedia 300,80; jam mesin = 53.727,35×0,0026 + 17.082,97×0,00424 + 10.414,32×0,00896 = 305,44; utilisasi 101.5%; kekurangan 4,64 ÷ jam per shift 150,40 → dibulatkan ke atas, dibatasi cadangan → 1 shift; biaya = 1 × 38.000.000 × 1,06 = 40.280.000,00.
- let-down dan tinting: jam kotor 364,00; henti = 0,04 + 1×40 ÷ 364,00 = 14.99%; jam tersedia 309,44; jam mesin = 53.190,07×0,001 + 16.877,98×0,0012 + 10.258,11×0,002 = 93,96; utilisasi 30.36%.
- blending kimia: jam kotor 182,00; henti = 0,03 + 1×10 ÷ 182,00 = 8.495%; jam tersedia 166,54; jam mesin = 8.219,61×0,003 = 24,66; utilisasi 14.81%.
- uji dan pengisian: jam kotor 364,00; henti = 0,04 + 0,5×40 ÷ 364,00 = 9.495%; jam tersedia 329,44; jam mesin = 52.551,79×0,0008 + 16.624,81×0,0008 + 10.052,94×0,001 + 8.137,42×0,0007 = 71,09; utilisasi 21.58%.
- Utilisasi penentu 101.5%; faktor serap = min(1; 101.5% ÷ 85%) = **1.0000000000**.
- Jam mesin per produk: cat dekoratif air 267,16; cat dekoratif solvent 117,94; cat industri dan coating 133,25; kimia formulasi 33,64 (jumlah 552,00). Jam orang per produk: cat dekoratif air 346,39; cat dekoratif solvent 138,88; cat industri dan coating 128,83; kimia formulasi 49,22.

### 6.3 Bahan (K-24..K-27)
- **cat dekoratif air**: titanium dioksida = 53.727,35 × 0,25 × (1 − 0,01) × 1,01 = 13.430,4932; pigmen dan ekstender = 53.727,35 × 0,35 × (1 − 0,01) × 1,015 = 18.895,7731; resin dan binder = 53.727,35 × 0,3 × (1 − 0,01) × 1,01 = 16.116,5918; pelarut dan air = 53.727,35 × 0,35 × (1 − 0,01) × 1,02 = 18.988,8557; aditif = 53.727,35 × 0,03 × (1 − 0,01) × 1,02 = 1.627,6162; tinter = keluar let-down 52.551,79 × 0,006 × 1,03 = 324,7701; kaleng dan kemasan = 52.289,03 × 0,32 × 1,01 = 16.899,8152.
- **cat dekoratif solvent**: titanium dioksida = 17.082,97 × 0,2 × (1 − 0,008) × 1,01 = 3.423,1542; pigmen dan ekstender = 17.082,97 × 0,3 × (1 − 0,008) × 1,015 = 5.160,1508; resin dan binder = 17.082,97 × 0,4 × (1 − 0,008) × 1,01 = 6.846,3084; pelarut dan air = 17.082,97 × 0,3 × (1 − 0,008) × 1,02 = 5.185,5702; aditif = 17.082,97 × 0,03 × (1 − 0,008) × 1,02 = 518,5570; tinter = keluar let-down 16.624,81 × 0,004 × 1,03 = 68,4942; kaleng dan kemasan = 16.525,06 × 0,45 × 1,01 = 7.510,6387.
- **cat industri dan coating**: titanium dioksida = 10.414,32 × 0,15 × (1 − 0,005) × 1,01 = 1.569,8807; pigmen dan ekstender = 10.414,32 × 0,25 × (1 − 0,005) × 1,015 = 2.629,4207; resin dan binder = 10.414,32 × 0,5 × (1 − 0,005) × 1,01 = 5.232,9358; pelarut dan air = 10.414,32 × 0,35 × (1 − 0,005) × 1,02 = 3.699,3229; aditif = 10.414,32 × 0,04 × (1 − 0,005) × 1,02 = 422,7798; tinter = keluar let-down 10.052,94 × 0,008 × 1,03 = 82,8363; kaleng dan kemasan = 9.972,52 × 0,055 × 1,01 = 553,9735.
- **kimia formulasi**: pelarut dan air = 8.219,61 × 0,8 × (1 − 0) × 1,02 = 6.707,2045; aditif = 8.219,61 × 0,1 × (1 − 0) × 1,02 = 838,4006; bahan aktif kimia = 8.219,61 × 0,255 × (1 − 0) × 1,005 = 2.106,4814; kaleng dan kemasan = 8.104,87 × 0,052 × 1,01 = 425,6676.

| Bahan | Landed | Stok awal | Nilai awal | Pakai | Pakai bln berikut | Target | Beli | Beli Rp | Harga rata | Pakai Rp | Stok akhir | Nilai akhir |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| titanium dioksida | 46.807,9238 | 19.739,4944 | 904.721.208,39 | 18.423,5281 | 18.423,5281 | 17.829,2208 | 16.513,2545 | 772.951.157,09 | 46.277,1077 | 852.587.595,57 | 17.829,2208 | 825.084.769,91 |
| pigmen dan ekstender | 6.040,3226 | 19.060,9604 | 114.410.916,25 | 26.685,3446 | 26.685,3446 | 17.216,3513 | 24.840,7355 | 150.046.055,58 | 6.023,8441 | 160.748.355,43 | 17.216,3513 | 103.708.616,40 |
| resin dan binder | 28.123,4940 | 20.139,8829 | 550.189.996,90 | 28.195,8360 | 28.195,8360 | 18.190,8619 | 26.246,8151 | 738.152.146,32 | 27.773,9567 | 783.109.930,20 | 18.190,8619 | 505.232.213,03 |
| pelarut dan air | 9.898,9899 | 18.525,5107 | 182.764.886,71 | 34.580,9533 | 34.580,9533 | 16.732,7194 | 32.788,1620 | 324.569.684,25 | 9.886,9277 | 341.899.384,78 | 16.732,7194 | 165.435.186,18 |
| aditif | 62.625,2505 | 3.650,7359 | 228.327.545,24 | 3.407,3535 | 3.407,3535 | 3.297,4389 | 3.054,0565 | 191.261.054,68 | 62.580,4008 | 213.233.550,78 | 3.297,4389 | 206.355.049,14 |
| bahan aktif kimia | 117.855,7114 | 1.880,7870 | 221.933.750,57 | 2.106,4814 | 2.106,4814 | 1.698,7753 | 1.924,4698 | 226.809.752,68 | 117.927,2610 | 248.411.582,16 | 1.698,7753 | 200.331.921,09 |
| tinter | 88.777,5551 | 510,1077 | 45.264.211,48 | 476,1005 | 476,1005 | 460,7424 | 426,7353 | 37.884.513,62 | 88.754,1747 | 42.255.909,48 | 460,7424 | 40.892.815,62 |
| kaleng dan kemasan | 6.319,5980 | 18.135,7822 | 114.367.152,75 | 25.390,0950 | 25.390,0950 | 16.380,7065 | 23.635,0193 | 149.363.820,77 | 6.313,7638 | 160.307.062,34 | 16.380,7065 | 103.423.911,18 |
Landed = (PO × (1 − potongan lot) + angkut) ÷ (1 − susut terima); target = pakai bulan berikut × hari stok ÷ 31; beli = pakai + target − stok awal. Pembelian bahan = **2.591.038.185,00**; persediaan bahan = **2.150.464.482,57**.

### 6.4 Energi proses (K-28)
- cat dekoratif air: penimbangan dan premix/listrik: 53.727,35 × 0,02 × 1.450 × 1.012048064 = 1.576.865,02 + dispersi dan penggilingan/listrik: 53.190,07 × 0,15 × 1.450 × 1.012048064 = 11.708.222,81 + let-down dan tinting/listrik: 52.551,79 × 0,03 × 1.450 × 1.012048064 = 2.313.544,83 + uji dan pengisian/listrik: 52.289,03 × 0,01 × 1.450 × 1.012048064 = 767.325,70; jumlah **16.365.958,36**.
- cat dekoratif solvent: penimbangan dan premix/listrik: 17.082,97 × 0,02 × 1.450 × 1.012048064 = 501.374,87 + dispersi dan penggilingan/listrik: 16.877,98 × 0,2 × 1.450 × 1.012048064 = 4.953.583,68 + let-down dan tinting/listrik: 16.624,81 × 0,03 × 1.450 × 1.012048064 = 731.891,99 + uji dan pengisian/listrik: 16.525,06 × 0,01 × 1.450 × 1.012048064 = 242.500,21; jumlah **6.429.350,74**.
- cat industri dan coating: penimbangan dan premix/listrik: 10.414,32 × 0,03 × 1.450 × 1.012048064 = 458.481,00 + dispersi dan penggilingan/listrik: 10.258,11 × 0,35 × 1.450 × 1.012048064 = 5.268.710,79 + let-down dan tinting/listrik: 10.052,94 × 0,05 × 1.450 × 1.012048064 = 737.619,51 + let-down dan tinting/uap: 10.052,94 × 0,3 × 380 × 1.012048064 = 1.159.843,09 + uji dan pengisian/listrik: 9.972,52 × 0,012 × 1.450 × 1.012048064 = 175.612,45; jumlah **7.800.266,85**.
- kimia formulasi: penimbangan dan premix/listrik: 8.219,61 × 0,01 × 1.450 × 1.012048064 = 120.620,33 + blending kimia/listrik: 8.137,42 × 0,05 × 1.450 × 1.012048064 = 597.070,65 + blending kimia/uap: 8.137,42 × 0,2 × 380 × 1.012048064 = 625.894,76 + uji dan pengisian/listrik: 8.104,87 × 0,008 × 1.450 × 1.012048064 = 95.149,18; jumlah **1.438.734,92**.
- Energi total 32.034.310,88.

### 6.5 SDM (K-51..K-58)
| Kelompok | Dasar upah | Gaji+lembur | Upah harian+borongan+shift | THR akru | Bonus akru | BPJS | Biaya SDM | Utang gaji | Utang BPJS | THR dibayar | Utang THR | Utang bonus |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 5.088.000,00 | 179.097.600,00 | 61.682.508,91 | 13.568.000,00 | 13.568.000,00 | 17.160.806,40 | 285.076.915,31 | 38.835.501,44 | 5.535.744,00 | 155.904.000,00 | 0,00 | 40.704.000,00 |
| TIDAK_LANGSUNG | 4.664.000,00 | 58.766.400,00 | 0,00 | 4.664.000,00 | 4.664.000,00 | 5.899.027,20 | 73.993.427,20 | 9.478.451,61 | 1.902.912,00 | 53.592.000,00 | 0,00 | 13.992.000,00 |
| STAF_PABRIK | 9.540.000,00 | 76.320.000,00 | 0,00 | 6.360.000,00 | 6.360.000,00 | 8.044.128,00 | 97.084.128,00 | 12.309.677,42 | 2.594.880,00 | 73.080.000,00 | 0,00 | 19.080.000,00 |
| JUAL | 7.738.000,00 | 108.332.000,00 | 0,00 | 9.027.666,67 | 9.027.666,67 | 11.418.192,80 | 137.805.526,13 | 17.472.903,23 | 3.683.288,00 | 103.683.000,00 | 0,00 | 27.083.000,00 |
| UMUM | 11.660.000,00 | 104.940.000,00 | 0,00 | 8.745.000,00 | 8.745.000,00 | 10.761.876,00 | 133.191.876,00 | 16.925.806,45 | 3.471.572,90 | 100.435.000,00 | 0,00 | 26.235.000,00 |
Upah harian LANGSUNG = jam orang let-down 189,61 × 24.000 × 1,06 = 4.823.615,00; borongan = liter keluar uji 86.891,48 × 180 × 1,06 = 16.578.893,91; shift tambahan 40.280.000,00; jumlah (K-52) **61.682.508,91**. Utang gaji = (gaji + harian) × 5 ÷ 31; utang BPJS = BPJS × 10 ÷ 31.

### 6.6 Aset tetap, sewa, biaya dibayar di muka (K-60..K-65)
- mesin dispersi dan giling (PABRIK): harga awal 3.000.000.000,00, akum awal 2.150.000.000,00, capex 0,00, pindah AdP 0,00, penyusutan 25.000.000,00 → harga 3.000.000.000,00, akum 2.175.000.000,00, AdP 0,00.
- tangki dan mesin pengisian (PABRIK): harga awal 1.200.000.000,00, akum awal 625.000.000,00, capex 0,00, pindah AdP 0,00, penyusutan 12.500.000,00 → harga 1.200.000.000,00, akum 637.500.000,00, AdP 0,00.
- mesin giling baru (PABRIK): harga awal 0,00, akum awal 0,00, capex 250.000.000,00, pindah AdP 600.000.000,00, penyusutan 4.583.333,33 → harga 600.000.000,00, akum 4.583.333,33, AdP 0,00.
- kendaraan distribusi (JUAL): harga awal 0,00, akum awal 0,00, capex 0,00, pindah AdP 0,00, penyusutan 0,00 → harga 0,00, akum 0,00, AdP 0,00.
- peralatan kantor (UMUM): harga awal 60.000.000,00, akum awal 33.333.333,33, capex 0,00, pindah AdP 0,00, penyusutan 1.666.666,67 → harga 60.000.000,00, akum 35.000.000,00, AdP 0,00.
- Sewa: bunga = 523.768.745,56 × 11%/12 = 4.801.213,50; liabilitas akhir = 523.768.745,56 + 4.801.213,50 − 18.000.000,00 = 510.569.959,06; penyusutan 15.412.434,50; hak guna 508.610.338,65; pokok 13.198.786,50.
- Prepaid: 42.500.000,00 + 0,00 − amortisasi 4.250.000,00 = 38.250.000,00.
- Penyusutan PABRIK (pool 3) 57.495.767,84; JUAL 0,00; UMUM 1.666.666,67; **penyusutan total 59.162.434,50** (K-101).

### 6.7 Pool overhead dan alokasi (K-29..K-32)
| Pool | Nilai | Variabel | Tetap | Terserap | Tidak terserap | ke cat dekoratif air | ke cat dekoratif solvent | ke cat industri dan coating | ke kimia formulasi |
|---|---|---|---|---|---|---|---|---|---|
| SDM tidak langsung | 73.993.427,20 | 0,00 | 73.993.427,20 | 73.993.427,20 | 0,00 | 38.639.777,48 | 15.492.129,50 | 14.371.137,54 | 5.490.382,68 |
| staf pabrik | 97.084.128,00 | 0,00 | 97.084.128,00 | 97.084.128,00 | 0,00 | 50.697.869,32 | 20.326.668,74 | 18.855.855,30 | 7.203.734,64 |
| penyusutan pabrik | 57.495.767,84 | 0,00 | 57.495.767,84 | 57.495.767,84 | 0,00 | 27.827.038,42 | 12.284.866,02 | 13.879.652,04 | 3.504.211,35 |
| listrik pabrik | 30.361.441,92 | 12.144.576,77 | 18.216.865,15 | 18.216.865,15 | 0,00 | 14.694.455,66 | 6.487.194,80 | 7.329.343,79 | 1.850.447,67 |
| air dan utilitas | 10.120.480,64 | 3.036.144,19 | 7.084.336,45 | 7.084.336,45 | 0,00 | 4.898.151,89 | 2.162.398,27 | 2.443.114,60 | 616.815,89 |
| pemeliharaan mesin | 25.301.201,60 | 7.590.360,48 | 17.710.841,12 | 17.710.841,12 | 0,00 | 12.245.379,71 | 5.405.995,67 | 6.107.786,50 | 1.542.039,72 |
| pemeliharaan bangunan | 9.108.432,58 | 0,00 | 9.108.432,58 | 9.108.432,58 | 0,00 | 3.903.613,96 | 2.277.108,14 | 1.626.505,82 | 1.301.204,65 |
| rumah tangga pabrik | 7.084.336,45 | 0,00 | 7.084.336,45 | 7.084.336,45 | 0,00 | 3.699.479,73 | 1.483.259,55 | 1.375.932,67 | 525.664,50 |
| mutu dan sanitasi | 18.216.865,15 | 3.643.373,03 | 14.573.492,12 | 14.573.492,12 | 0,00 | 10.962.435,86 | 3.464.491,05 | 2.090.746,53 | 1.699.191,71 |
| asuransi pabrik | 6.072.288,38 | 0,00 | 6.072.288,38 | 6.072.288,38 | 0,00 | 2.938.891,13 | 1.297.438,96 | 1.465.868,76 | 370.089,53 |
Bagian mengikuti kegiatan (K-29a) = tarif × jam mesin 552,00 × 1.012048064: listrik pabrik 16.759.502,03; air dan utilitas 2.793.250,34; pemeliharaan mesin 11.173.001,35; jumlah 30.725.753,72, dibagi per jam mesin: cat dekoratif air 14.870.776,78; cat dekoratif solvent 6.565.035,69; cat industri dan coating 7.417.289,76; kimia formulasi 1.872.651,49.
Beban kapasitas menganggur = Σ tetap × (1 − faktor serap) = **0,00**. Overhead per produk = alokasi pool + bagian kegiatan: cat dekoratif air 185.377.869,94; cat dekoratif solvent 77.246.586,39; cat industri dan coating 76.963.233,30; kimia formulasi 25.976.433,84.

### 6.8 Upah langsung, biaya produksi, WIP, barang jadi (K-33..K-37)
Sisa upah LANGSUNG = 285.076.915,31 − upah variabel 21.402.508,91 − shift 40.280.000,00 = 223.394.406,40, dibagi jam orang (jumlah 663,32).
- **cat dekoratif air**: upah variabel 12.683.058,22 (harian 2.706.310,87 + borongan 9.976.747,35) + shift 18.422.098,15 + sisa 223.394.406,40 × 346,39 ÷ 663,32 = 116.657.796,25 → upah langsung 147.762.952,61.
  - biaya produksi = bahan 1.608.095.554,64 + upah 147.762.952,61 + energi 16.365.958,36 + overhead 185.377.869,94 = **1.957.602.335,56**; WIP akhir = × 2 ÷ 31 = 126.296.924,87; selesai = 1.957.602.335,56 + 142.556.196,60 − 126.296.924,87 = 1.973.861.607,28.
  - biaya per liter = (1.446.226.266,35 + 1.973.861.607,28) ÷ (40.000,00 + 52.289,03) = 37.058,4433; beban pokok = 56.000,00 × itu = 2.075.272.827,52; dihapus = 160,00 × itu = 5.929.350,94; barang jadi akhir 1.338.885.695,17.
- **cat dekoratif solvent**: upah variabel 4.226.420,27 (harian 1.073.439,28 + borongan 3.152.980,99) + shift 9.552.117,12 + sisa 223.394.406,40 × 138,88 ÷ 663,32 = 46.772.466,21 → upah langsung 60.551.003,60.
  - biaya produksi = bahan 516.867.102,94 + upah 60.551.003,60 + energi 6.429.350,74 + overhead 77.246.586,39 = **661.094.043,67**; WIP akhir = × 2 ÷ 31 = 42.651.228,62; selesai = 661.094.043,67 + 52.686.495,62 − 42.651.228,62 = 671.129.310,66.
  - biaya per liter = (631.631.092,52 + 671.129.310,66) ÷ (16.071,43 + 16.525,06) = 39.966,2834; beban pokok = 18.000,00 × itu = 719.393.100,58; dihapus = 80,36 × itu = 3.211.576,34; barang jadi akhir 580.155.726,27.
- **cat industri dan coating**: upah variabel 2.946.621,70 (harian 1.043.864,85 + borongan 1.902.756,85) + shift 12.305.784,74 + sisa 223.394.406,40 × 128,83 ÷ 663,32 = 43.388.066,51 → upah langsung 58.640.472,94.
  - biaya produksi = bahan 307.710.477,62 + upah 58.640.472,94 + energi 7.800.266,85 + overhead 76.963.233,30 = **451.114.450,72**; WIP akhir = × 3 ÷ 31 = 43.656.237,17; selesai = 451.114.450,72 + 49.710.902,20 − 43.656.237,17 = 457.169.115,75.
  - biaya per liter = (250.416.131,46 + 457.169.115,75) ÷ (5.625,00 + 9.972,52) = 45.365,2401; beban pokok = 10.500,00 × itu = 476.335.021,14; dihapus = 16,88 × itu = 765.538,43; barang jadi akhir 230.484.687,65.
- **kimia formulasi**: upah variabel 1.546.408,72 (harian 0,00 + borongan 1.546.408,72) + shift 0,00 + sisa 223.394.406,40 × 49,22 ÷ 663,32 = 16.576.077,43 → upah langsung 18.122.486,15.
  - biaya produksi = bahan 369.880.235,53 + upah 18.122.486,15 + energi 1.438.734,92 + overhead 25.976.433,84 = **415.417.890,44**; WIP akhir = × 1 ÷ 31 = 13.400.577,11; selesai = 415.417.890,44 + 15.854.767,91 − 13.400.577,11 = 417.872.081,24.
  - biaya per liter = (232.452.910,40 + 417.872.081,24) ÷ (4.553,57 + 8.104,87) = 51.374,8176; beban pokok = 8.500,00 × itu = 436.685.949,59; dihapus = 45,54 × itu = 2.339.389,02; barang jadi akhir 211.299.653,03.
- **Beban pokok penjualan** = 3.707.686.898,83 + menganggur 0,00 + afkir 12.245.854,72 = **3.719.932.753,55** (K-37). Persediaan = 2.150.464.482,57 + 226.004.967,78 + 2.360.825.762,12.

### 6.9 Pendapatan (K-10..K-16)
| Produk | Kanal | Kotor | Potongan | Klaim | Retur | Neto |
|---|---|---|---|---|---|---|
| cat dekoratif air | distributor dan toko cat | 30.800 × 50.000 = 1.540.000.000,00 | 123.200.000,00 | 0,00 | 14.168.000,00 | 1.402.632.000,00 |
| cat dekoratif air | kontraktor dan proyek | 11.200 × 48.500 = 543.200.000,00 | 27.160.000,00 | 1.629.600,00 | 2.580.200,00 | 511.830.200,00 |
| cat dekoratif air | ritel modern | 8.400 × 54.000 = 453.600.000,00 | 54.432.000,00 | 0,00 | 7.983.360,00 | 391.184.640,00 |
| cat dekoratif air | daring | 5.600 × 56.000 = 313.600.000,00 | 18.816.000,00 | 0,00 | 8.843.520,00 | 285.940.480,00 |
| cat dekoratif solvent | distributor dan toko cat | 10.800 × 66.000 = 712.800.000,00 | 57.024.000,00 | 0,00 | 6.557.760,00 | 649.218.240,00 |
| cat dekoratif solvent | kontraktor dan proyek | 4.500 × 64.000 = 288.000.000,00 | 14.400.000,00 | 0,00 | 1.368.000,00 | 272.232.000,00 |
| cat dekoratif solvent | ritel modern | 1.800 × 70.000 = 126.000.000,00 | 15.120.000,00 | 0,00 | 2.217.600,00 | 108.662.400,00 |
| cat dekoratif solvent | daring | 900 × 72.000 = 64.800.000,00 | 3.888.000,00 | 0,00 | 1.827.360,00 | 59.084.640,00 |
| cat industri dan coating | kontraktor dan proyek | 3.150 × 86.000 = 270.900.000,00 | 13.545.000,00 | 0,00 | 1.286.775,00 | 256.068.225,00 |
| cat industri dan coating | pabrik pengguna | 7.350 × 83.000 = 610.050.000,00 | 12.201.000,00 | 2.440.200,00 | 1.793.547,00 | 593.615.253,00 |
| kimia formulasi | distributor dan toko cat | 3.400 × 74.000 = 251.600.000,00 | 20.128.000,00 | 0,00 | 2.314.720,00 | 229.157.280,00 |
| kimia formulasi | pabrik pengguna | 5.100 × 70.000 = 357.000.000,00 | 7.140.000,00 | 1.428.000,00 | 1.049.580,00 | 347.382.420,00 |
Afal: cat dekoratif air 1.438,31 × 30% × 9.000 = 3.883.445,85; cat dekoratif solvent 557,91 × 25% × 12.000 = 1.673.742,42; cat industri dan coating 441,80 × 20% × 15.000 = 1.325.401,43; kimia formulasi 114,75 × 10% × 6.000 = 68.847,48. **Pendapatan bersih** = neto 5.107.007.778,00 + afal 6.951.437,18 = **5.113.959.215,18**.

### 6.10 Beban penjualan (K-40..K-44, K-90)
- Pengiriman = 45.000×450 + 18.850×600 + 12.450×500 + 10.200×550 + 6.500×900 = 49.245.000,00; komisi = 1.040.130.425,00×1.5% + 345.025.120,00×5% = 32.853.212,38; promosi 45.542.162,88; listing 12.000.000,00.
- Piutang: distributor dan toko cat 2.281.007.520,00 × 1,11 × 45 ÷ 31 = 3.675.365.342,71 (cadangan 36.753.653,43); kontraktor dan proyek 1.040.130.425,00 × 1,11 × 75 ÷ 31 = 2.793.253.480,04 (cadangan 83.797.604,40); pabrik pengguna 940.997.673,00 × 1,11 × 60 ÷ 31 = 2.021.627.258,77 (cadangan 20.216.272,59); ritel modern 499.847.040,00 × 1,11 × 60 ÷ 31 = 1.073.864.931,10 (cadangan 16.107.973,97); daring 345.025.120,00 × 1,11 × 7 ÷ 31 = 86.478.876,85 (cadangan 0,00). Beban kerugian piutang = 156.875.504,38 − 136.425.181,19 = 20.450.323,19.
- **Beban penjualan** = 49.245.000,00 + 32.853.212,38 + 45.542.162,88 + 12.000.000,00 + SDM JUAL 137.805.526,13 + penyusutan JUAL 0,00 + 20.450.323,19 = **297.896.224,58**.

### 6.11 Beban umum, lain-lain, keuangan, pajak
- Beban umum = tunai 32.891.562,08 + SDM UMUM 133.191.876,00 + penyusutan UMUM 1.666.666,67 + imbalan 8.000.000,00 + amortisasi prepaid 4.250.000,00 = **180.000.104,75**.
- Lain-lain = laba pelepasan 0,00 + input 0,00 − provisi 0,00 = **0,00**. Laba usaha = **916.130.132,31**; EBITDA 975.292.566,81.
- Beban keuangan = bunga kredit investasi 2.120.000.000,00 × 10.5%/12 = 18.550.000,00 + bunga rekening koran 0,00 × 13%/12 = 0,00 + bunga sewa 4.801.213,50 − pendapatan bunga 500.000,00 = **22.851.213,50**. LSP **893.278.918,80**.
- PPh: PKP kumulatif 2.017.875.803,24 × 22% = 443.932.676,71; beban bulan ini = 443.932.676,71 − 246.531.314,58 = **197.401.362,14**; tangguhan 0,00. **Laba bersih 695.877.556,67**. Utang PPh = 186.531.314,58 + 197.401.362,14 − 30.000.000,00 = **353.932.676,71**.

### 6.12 PPN (K-80..K-82)
- Keluaran = (neto 5.107.007.778,00 + afal 6.951.437,18) × 11% = 562.535.513,67.
- Dasar non-bahan = beban umum tunai 32.891.562,08 + pool 4–10 termasuk bagian kegiatan 136.990.800,44 + energi 32.034.310,88 + kirim 49.245.000,00 + promosi 45.542.162,88 + listing 12.000.000,00 = **308.703.836,27**.
- Masukan = (2.591.038.185,00 + 308.703.836,27 + capex 250.000.000,00) × 11% × 90% = 311.824.460,11; setoran 73.190.237,70; saldo = 73.190.237,70 + 562.535.513,67 − 311.824.460,11 − 73.190.237,70 = **250.711.053,56**.

### 6.13 Modal kerja (K-90..K-96)
- Utang bahan = 2.591.038.185,00 × 1,099 × 45 ÷ 31 = 4.133.541.723,84; utang lain = 308.703.836,27 × 1,099 × 20 ÷ 31 = 218.880.978,11; akrual = (32.891.562,08 + 136.990.800,44 + 32.034.310,88) × 5 ÷ 31 = 32.567.205,39; imbalan 352.000.000,00.
- **Aset MK** = piutang 9.650.589.889,47 − cadangan 156.875.504,38 + persediaan 4.737.295.212,47 + prepaid 38.250.000,00 = **14.269.259.597,55**.
- **Liabilitas MK** = 4.133.541.723,84 + 218.880.978,11 + 32.567.205,39 + THR 0,00 + gaji 95.022.340,15 + BPJS 17.188.396,90 + bonus 127.094.000,00 + imbalan 352.000.000,00 + PPh 353.932.676,71 + PPN 250.711.053,56 = **5.580.938.374,66**.

### 6.14 Arus kas (K-103, K-71)
- Operasi = 695.877.556,67 + 59.162.434,50 + 0,00 − 0,00 − (14.269.259.597,55 − 13.557.998.371,50) + (5.580.938.374,66 − 6.958.758.394,61) = **-1.334.041.254,83**.
- Investasi = 0,00 − 250.000.000,00 = **-250.000.000,00**. Pendanaan sebelum revolver = cair 0,00 − angsuran 40.000.000,00 − pokok sewa 13.198.786,50 − dividen 400.000.000,00 = **-453.198.786,50**.
- Kas sebelum revolver = 1.273.529.898,70 + -1.334.041.254,83 + -250.000.000,00 + -453.198.786,50 = -763.710.142,63; kas minimum 500.000.000,00; revolver awal 0,00 → tarik 1.263.710.142,63. Pendanaan **810.511.356,13**; kas akhir **500.000.000,00**. Metode langsung: 500.000.000,00.

### 6.15 Neraca (K-102)
- Aset = kas 500.000.000,00 + MK 14.269.259.597,55 + aset tetap (4.860.000.000,00 − 2.852.083.333,33) + AdP 0,00 + hak guna 508.610.338,65 + pajak tangguhan 0,00 = **17.285.786.602,87**.
- Liabilitas = MK 5.580.938.374,66 + pinjaman 2.080.000.000,00 + 1.263.710.142,63 + sewa 510.569.959,06 = **9.435.218.476,34**.
- Ekuitas = modal 4.000.000.000,00 + saldo laba (3.554.690.569,86 + 695.877.556,67 − 400.000.000,00 = 3.850.568.126,53) + OCI 0,00 = **7.850.568.126,53**; selisih 0,00.

## 7. Ringkasan kunci (sama dengan `kunci.csv`)

| Pos | 2027-01 | 2027-02 | 2027-03 |
|---|---:|---:|---:|
| L1.13.PPH_YTD | 89.423.134 | 246.531.315 | 443.932.677 |
| L1.13.PPH | 89.423.134 | 157.108.181 | 197.401.362 |
| L1.13.PAJAK_TANGGUHAN | 0 | 0 | 0 |
| L1.13.UTANG_PPH | 59.423.134 | 186.531.315 | 353.932.677 |
| L1.13.PPH_FINAL | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | 393.750.479 | 441.879.876 | 562.535.514 |
| L1.13.DASAR_BELI_LAIN | 272.436.127 | 300.350.156 | 308.703.836 |
| L1.13.PPN_MASUKAN | 194.994.494 | 368.689.638 | 311.824.460 |
| L1.13.SETOR_PPN | 150.000.000 | 198.755.985 | 73.190.238 |
| L1.13.SALDO_PPN | 198.755.985 | 73.190.238 | 250.711.054 |
| L1.13.OCI_UKUR_ULANG | 0 | 0 | 0 |
| L1.13.OCI_LINDUNG | 0 | 0 | 0 |
| L1.13.OCI | 0 | 0 | 0 |
| L1.13.AKUM_OCI | 0 | 0 | 0 |
| L1.13.MODAL | 4.000.000.000 | 4.000.000.000 | 4.000.000.000 |
| L1.13.SALDO_LABA | 3.001.670.655 | 3.554.690.570 | 3.850.568.127 |
| L1.15.PENDAPATAN | 3.579.549.812 | 4.017.089.779 | 5.113.959.215 |
| L1.15.HPP | 2.685.284.212 | 2.836.300.832 | 3.719.932.754 |
| L1.15.LABA_KOTOR | 894.265.600 | 1.180.788.947 | 1.394.026.462 |
| L1.15.BEBAN_JUAL | 296.808.268 | 284.304.463 | 297.896.225 |
| L1.15.BEBAN_UMUM | 179.738.543 | 179.869.063 | 180.000.105 |
| L1.15.LAIN | 0 | 18.000.000 | 0 |
| L1.15.EBIT | 417.718.789 | 734.615.421 | 916.130.132 |
| L1.15.PENY_TOTAL | 58.579.101 | 54.579.101 | 59.162.435 |
| L1.15.EBITDA | 476.297.890 | 789.194.522 | 975.292.567 |
| L1.15.KEUANGAN | 15.250.000 | 24.487.325 | 22.851.214 |
| L1.15.LSP | 402.468.789 | 710.128.096 | 893.278.919 |
| L1.15.LABA_BERSIH | 313.045.655 | 553.019.915 | 695.877.557 |
| L1.15.LABA_KOMPREHENSIF | 313.045.655 | 553.019.915 | 695.877.557 |
| L1.15.KAS | 500.000.000 | 1.273.529.899 | 500.000.000 |
| L1.15.MK_ASET | 11.000.120.614 | 13.557.998.371 | 14.269.259.598 |
| L1.15.MK_LIAB | 4.085.142.694 | 6.958.758.395 | 5.580.938.375 |
| L1.15.TOTAL_ASET | 13.814.389.155 | 17.157.217.710 | 17.285.786.603 |
| L1.15.TOTAL_LIAB | 6.812.718.500 | 9.602.527.140 | 9.435.218.476 |
| L1.15.EKUITAS | 7.001.670.655 | 7.554.690.570 | 7.850.568.127 |
| L1.15.AK_OPERASI | -1.372.728.164 | 907.336.959 | -1.334.041.255 |
| L1.15.AK_INVESTASI | 0 | -50.000.000 | -250.000.000 |
| L1.15.AK_PENDANAAN_DASAR | -58.000.000 | 346.921.103 | -453.198.786 |
| L1.15.AK_PENDANAAN | 372.728.164 | -83.807.060 | 810.511.356 |
| L1.15.ARUS_KAS_BERSIH | -1.000.000.000 | 773.529.899 | -773.529.899 |
| AKUN:KAS | 500.000.000 | 1.273.529.899 | 500.000.000 |
| AKUN:PIUTANG | 6.799.935.101 | 8.468.409.121 | 9.650.589.889 |
| AKUN:CKPN | -109.687.007 | -136.425.181 | -156.875.504 |
| AKUN:PREPAID | 46.750.000 | 42.500.000 | 38.250.000 |
| AKUN:PERS_BAHAN | 2.246.586.537 | 2.361.979.668 | 2.150.464.483 |
| AKUN:PERS_WIP | 159.704.748 | 260.808.362 | 226.004.968 |
| AKUN:PERS_JADI | 1.856.831.235 | 2.560.726.401 | 2.360.825.762 |
| AKUN:ASET_TETAP | 4.740.000.000 | 4.260.000.000 | 4.860.000.000 |
| AKUN:AKUM | -2.965.166.667 | -2.808.333.333 | -2.852.083.333 |
| AKUN:ADP | 0 | 350.000.000 | 0 |
| AKUN:ROU | 539.435.208 | 524.022.773 | 508.610.339 |
| AKUN:UTANG_USAHA | -2.707.589.826 | -5.429.077.352 | -4.133.541.724 |
| AKUN:UTANG_LAIN | -193.166.002 | -235.774.872 | -218.880.978 |
| AKUN:AKRUAL | -29.267.117 | -36.649.006 | -32.567.205 |
| AKUN:UTANG_THR | -401.964.667 | -444.329.333 | 0 |
| AKUN:UTANG_GAJI | -87.422.900 | -105.446.934 | -95.022.340 |
| AKUN:UTANG_BPJS | -17.188.397 | -19.030.011 | -17.188.397 |
| AKUN:UTANG_BONUS | -42.364.667 | -84.729.333 | -127.094.000 |
| AKUN:LIAB_IMBALAN | -348.000.000 | -344.000.000 | -352.000.000 |
| AKUN:LIAB_SEWA | -536.847.642 | -523.768.746 | -510.569.959 |
| AKUN:UTANG_BANK | -2.190.728.164 | -2.120.000.000 | -3.343.710.143 |
| AKUN:UTANG_PPN | -393.750.479 | -636.874.370 | -1.126.219.646 |
| AKUN:PPN_MASUK | 194.994.494 | 563.684.132 | 875.508.592 |
| AKUN:UTANG_PPH | -89.423.134 | -246.531.315 | -443.932.677 |
| AKUN:PPH25 | 30.000.000 | 60.000.000 | 90.000.000 |
| AKUN:MODAL | -4.000.000.000 | -4.000.000.000 | -4.000.000.000 |
| AKUN:PENJUALAN | -3.865.400.000 | -8.198.050.000 | -13.729.600.000 |
| AKUN:POTONGAN | 251.132.000 | 530.146.000 | 897.200.000 |
| AKUN:KLAIM | 4.082.800 | 8.798.600 | 14.296.400 |
| AKUN:RETUR | 35.347.012 | 74.593.130 | 126.583.552 |
| AKUN:PDPT_SAMPINGAN | -4.711.624 | -12.127.321 | -19.078.758 |
| AKUN:HPP | 2.636.912.537 | 5.464.672.546 | 9.172.359.445 |
| AKUN:IDLE | 38.764.196 | 38.764.196 | 38.764.196 |
| AKUN:BIAYA_DISERAP | -572.012.307 | -1.254.917.449 | -1.937.592.799 |
| AKUN:AFKIR | 9.607.480 | 18.148.303 | 30.394.157 |
| AKUN:KIRIM | 33.800.000 | 71.555.000 | 120.800.000 |
| AKUN:KOMISI | 22.135.736 | 46.780.778 | 79.633.991 |
| AKUN:PROMOSI | 45.180.000 | 90.540.720 | 136.082.883 |
| AKUN:LISTING | 12.000.000 | 24.000.000 | 36.000.000 |
| AKUN:CKPN_BEBAN | 41.887.007 | 68.625.181 | 89.075.504 |
| AKUN:IMBALAN | 8.000.000 | 16.000.000 | 24.000.000 |
| AKUN:AMORT_PREPAID | 4.250.000 | 8.500.000 | 12.750.000 |
| AKUN:BUNGA_SEWA | 0 | 4.921.103 | 9.722.317 |
| AKUN:BUNGA_BANK | 15.750.000 | 35.816.222 | 54.366.222 |
| AKUN:PDPT_BUNGA | -500.000 | -1.000.000 | -1.500.000 |
| AKUN:LABA_JUAL_ASET | 0 | -16.000.000 | -16.000.000 |
| AKUN:LAIN_LAIN | 0 | -2.000.000 | -2.000.000 |
| AKUN:PAJAK_KINI | 89.423.134 | 246.531.315 | 443.932.677 |
| AKUN:GA_SEWA_KANTOR | 12.048.000 | 24.144.192 | 36.288.769 |
| AKUN:GA_ATK | 2.510.000 | 5.030.040 | 7.560.160 |
| AKUN:GA_PROFESIONAL | 18.072.000 | 36.216.288 | 54.433.153 |

## 8. Pemeriksaan sendiri

89 identitas diperiksa dengan pecahan eksak (tb_awal jumlah nol; neraca pembuka dan tiap bulan seimbang; kas awal + arus bersih = kas akhir; kas tidak langsung = kas langsung; mutasi bahan, WIP, barang jadi Rp dan liter menutup; pool = alokasi + menganggur; upah langsung habis teralokasi; liter keluar stasiun terakhir = produksi bagus). Yang tidak nol: 0.

## 9. Akun BIAYA_DISERAP dan kontrol TB (revisi 11)

Biaya konversi yang bulan itu dibebankan ke produk (K-33, K-28, K-32; bagian O): pengurang beban, saldo kredit, kumulatif sejak Januari. Tidak termasuk bahan, beban kapasitas menganggur, dan perubahan barang dalam proses. Rp, dibulatkan ke rupiah untuk tampilan.

| Butir | 2027-01 | 2027-02 | 2027-03 |
|---|---:|---:|---:|
| Upah langsung per produk | 237.960.386 | 286.441.237 | 285.076.915 |
| Energi proses | 22.068.069 | 33.981.380 | 32.034.311 |
| Overhead per produk | 311.983.852 | 362.482.525 | 365.564.123 |
| Diserap bulan itu | 572.012.307 | 682.905.142 | 682.675.350 |
| **AKUN:BIAYA_DISERAP (kumulatif)** | **-572.012.307** | **-1.254.917.449** | **-1.937.592.799** |
| Jumlah akun neraca | 0 | 0 | 0 |
| Jumlah akun laba rugi | -274.281.460 | -827.301.374 | -1.523.178.931 |
| Laba bersih kumulatif | 313.045.655 | 866.065.570 | 1.561.943.127 |
| Saldo akun IDLE | 38.764.196 | 38.764.196 | 38.764.196 |
| Selisih: jumlah laba rugi + laba bersih kumulatif − IDLE | 0 | 0 | 0 |
| Selisih: BIAYA_DISERAP lawan SDM pabrik + penyusutan PABRIK + OVH_ + ENERGI − IDLE | 0 | 0 | 0 |
| Selisih: HPP + AFKIR lawan bahan dipakai + BIAYA_DISERAP − kenaikan barang dalam proses dan barang jadi | 0 | 0 | 0 |

Semua selisih diuji nol dalam pecahan tepat. Kontrol memakai akun yang tidak ditulis di `kunci.csv` (biaya menurut sifat dan SALDO_LABA) dari hitungan yang sama di `tulis.py`.
