# KUNCI PRD-57: operator blok hulu minyak dan gas (REKAAN)

Dihitung tangan dari `KEBIJAKAN.md` PRD-57 dan `masukan/` yang sudah ditetapkan (tidak diubah), memakai `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan pola lapis umum PRD-01. Tidak ada rumus registry, skrip mesin, atau keluaran mesin yang dibaca. Semua angka rekaan.

Rupiah ditampilkan 2 desimal (ribuan titik, desimal koma); hitungan memakai pecahan penuh (K-01), dan hanya `kunci.csv` yang dibulatkan ke rupiah. Skrip: `/home/claude/skenario_prd57/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Sebuah perusahaan rekaan menjadi operator satu blok hulu dengan hak partisipasi 60%; mitra memegang 40% dan membayar 85% bagiannya lewat cash call, sisanya ditalangi operator. Blok menghasilkan **minyak mentah** (bbl) dan **gas bumi** (mmbtu). Produksi lapangan turun alami (minyak 1,5% dan gas 1% per bulan), ditambah sumur baru dan workover (minyak Februari dan Maret, gas Maret). Wilayah kerja memakai dua skema sekaligus: 70% bagi hasil biaya pulih dan 30% gross split. Hak kontraktor dijual lewat tiga jalur: pembeli minyak mentah, pembeli gas pipa (kontrak ambil-atau-bayar), dan kargo LNG. Lifting menyimpang dari hak (over dan underlifting), dan selisihnya dicatat sebagai aset atau liabilitas kontrak. Minyak disimpan di tangki (12 hari), gas tidak. Fasilitas dua tahap (angkat sumur dan pemisahan; pengolahan fasilitas dan titik serah) dengan perawatan besar di Februari. Belanja aset minyak dan gas tiap bulan (eksplorasi, sumur pengembangan, fasilitas, perawatan yang dikapitalisasi); satu sumur eksplorasi kering dihapus Februari, dan di Maret aset eksplorasi serta sumur sukses dipindah ke aset yang dideplesi. Provisi pembongkaran ditambah per boe dan berakresi 0,6% per bulan. Lapis umum: kantor pusat disewa mulai Februari (PSAK 116), perangkat lunak reservoir siap pakai Februari, kendaraan kantor dijual Maret, THR dibayar Maret, dividen Rp40 M di Maret sehingga rekening koran ditarik. Minyak dan gas bukan objek PPN dan PPN masukan tidak dikreditkan (porsi 0).

## 2. Angka masukan dalam bahasa biasa

| Bulan | Hari kalender | Hari libur | Indeks inflasi | Indeks upah | Kurs |
|---|---|---|---|---|---|
| 2027-01 | 31 | 0 | 1,005 | 1,05 | 16.200 |
| 2027-02 | 28 | 0 | 1,010025 | 1,05 | 16.200 |
| 2027-03 | 31 | 0 | 1,015075125 | 1,05 | 16.200 |

| Produk | Laju awal/hari | Turun/bln | Tambah laju Jan/Feb/Mar | Satuan per boe | Harga acuan USD Jan/Feb/Mar | Eskalasi/bln | Harga domestik USD | Porsi biaya pulih | Gross split dasar + komponen | Royalti + pungutan |
|---|---|---|---|---|---|---|---|---|---|---|
| minyak mentah | 3.000 | -1,5% | 0 / 150 / 400 | 1 | 72 / 75 / 74 | 0% | 60 | 60% | 43% + 5% | 4% + 1% |
| gas bumi | 25.000 | -1% | 0 / 0 / 1.500 | 5,8 | 6,5 / 6,5 / 6,5 | 0,3% | 6 | 40% | 48% + 7% | 3% + 1% |

Hak partisipasi 60%; tahap pertama 10%; batas pemulihan 90%; bagian kontraktor tahap pertama dan ekuitas 30%; bobot gross split 30%; porsi DMO 25%; rezim non-bagi-hasil 30%; biaya dapat dipulihkan 30.000.000.000 / 34.000.000.000 / 32.000.000.000.

| Produk | Jalur | Porsi hak | Premi | Penyimpangan lifting Jan/Feb/Mar |
|---|---|---|---|---|
| minyak mentah | pembeli minyak mentah | 100% | -1,5% | -8% / 10% / -2% |
| gas bumi | pembeli gas pipa | 70% | 0% | 0% / -15% / 2% |
| gas bumi | kargo LNG | 30% | 8% | 25% / -30% / 5% |

Hari piutang: pembeli minyak mentah dan gas pipa 30, kargo LNG 15; cadangan kerugian 0,5% / 0,5% / 0,2%. Hari bayar royalti 30; hari tagih mitra 30.

| Produk | Tahap | Rendemen | Jam fasilitas/satuan masuk | Jam orang/satuan masuk |
|---|---|---|---|---|
| minyak mentah | angkat sumur dan pemisahan | 1 | 0,012 | 0,004 |
| minyak mentah | pengolahan fasilitas dan titik serah | 0,995 | 0,01 | 0,003 |
| gas bumi | angkat sumur dan pemisahan | 1 | 0,0011 | 0,0004 |
| gas bumi | pengolahan fasilitas dan titik serah | 0,96 | 0,0013 | 0,0005 |

Fasilitas: 1 jalur, 3 giliran × 8 jam, henti tahap angkat 4%, tahap fasilitas 5% / 12% / 5%; utilisasi normal 85%. Bahan kimia 45.000 per satuan (0,8 dan 0,02 per satuan produksi; stok 30 hari, awal 25.000 satuan senilai Rp1,1 M); jasa angkat 90.000 (1 dan 0,17; tanpa stok). Energi: listrik 12 dan 0,6 kWh per satuan masuk tahap angkat × Rp1.500; gas bakar 0,08 dan 0,015 per satuan masuk tahap fasilitas × Rp100.000 (× indeks inflasi). Stok tangki minyak awal 28.000 bbl senilai Rp9,24 M; WIP minyak awal Rp300 jt (1 hari).

Pool dasar per bulan (× indeks inflasi): listrik fasilitas Rp600 jt, air Rp80 jt, perawatan besar dibebankan 60% × (1,5 / 4 / 2 M), pemeliharaan bangunan Rp60 jt, keamanan dan kamp Rp900 jt, uji sumur dan meter Rp300 jt, asuransi aset Rp500 jt. Tarif per jam fasilitas: listrik 400.000, air 30.000, pemeliharaan mesin 500.000. Porsi variabel: SDM tidak langsung 10%, listrik 60%, air 50%, pemeliharaan mesin 50%, mutu 20%. Luas: minyak 6, gas 4.

Aset minyak dan gas awal Rp1.455 M (eksplorasi 25 M, dalam penyelesaian 30 M, dideplesi 1.400 M); provisi pembongkaran awal Rp128 M; estimasi pembongkaran 420 M × faktor nilai kini 0,333333333333; akresi 0,6%/bln; realisasi Februari 1,5 M. Tarif rig Rp450 jt/hari.

| Bulan | Eksplorasi | Hari bor + NPT | Jasa & material sumur | Fasilitas | Perawatan total | Hapus sumur | Pindah E&E | Pindah AdP | Cadangan dikembangkan awal (boe) |
|---|---|---|---|---|---|---|---|---|---|
| 2027-01 | 8.000.000.000 | 20 + 2 | 6.000.000.000 | 3.000.000.000 | 1.500.000.000 | 0 | 0 | 0 | 8.000.000 + 6.200.000 = 14.200.000 |
| 2027-02 | 6.000.000.000 | 22 + 4 | 7.000.000.000 | 4.000.000.000 | 4.000.000.000 | 10.000.000.000 | 0 | 0 | 7.945.000 + 6.121.000 = 14.066.000 |
| 2027-03 | 3.000.000.000 | 25 + 1 | 5.000.000.000 | 5.000.000.000 | 2.000.000.000 | 0 | 12.000.000.000 | 40.000.000.000 | 7.895.000 + 6.050.000 = 13.945.000 |

| Kelompok | Orang | Gaji pokok + tunjangan | Lembur |
|---|---|---|---|
| LANGSUNG | 40 | 9.000.000 + 3.000.000 | 10% |
| TIDAK_LANGSUNG | 15 | 7.000.000 + 300.000 | 5% |
| STAF_PABRIK | 12 | 15.000.000 + 4.000.000 | 0% |
| JUAL | 3 | 15.000.000 + 1.000.000 | 0% |
| UMUM | 15 | 18.000.000 + 4.000.000 | 0% |

THR dan bonus faktor 1 (THR dibayar Maret, bonus Desember). BPJS: Kes 4% (batas 12 jt), JHT 3,7%, JKK 0,24%, JKM 0,3%, JP 2% (batas 10 jt). Hari gaji belum dibayar 5, BPJS 10, akrual 5, utang bahan dan utang lain 30. Imbalan kerja Rp60 jt/bln; pesangon Februari Rp80 jt. Beban umum dasar: sewa kantor 60 jt, jasa profesional 400 jt, ATK 15 jt; promosi 20 jt. Kredit investasi Rp40 M (12%, angsuran 2 M/bln); rekening koran plafon 50 M (15%), kas minimum 20 M. PPh 40%, koreksi fiskal 500 jt/bln, PPh 25 Rp6 M/bln. Pendapatan bunga 150 jt/bln; lain-lain Februari 50 jt. Uang muka pelanggan gas pipa dan kas dibatasi diisi apa adanya (cocok dengan saldo ambil-atau-bayar model dan 50% provisi; diperiksa ulang oleh penyusun, selisih 0).

## 3. Langkah hitung per bulan

### 3.1 Januari 2027 (31 hari)

**B. Produksi, hak, lifting (K-10..K-12)**

- minyak mentah: indeks turun 0,985; produksi lapangan = (3.000 × 0,985 + 0) × 31 = 91.605,0000; bagian entitas × 0,6 = **54.963,0000** (PRODUKSI_ENT); boe = ÷ 1 = **54.963,0000**.
  - harga acuan Rp = 72 × 1 × 16.200 = 1.166.400,0000; tahap pertama = 10% × ent = 5.496,3000; pemulihan = min(30.000.000.000 × 0,6 ÷ 1.166.400,0000 = 15.432,0988; 90% × (ent − FTP) = 44.520,0300) = **15.432,0988**; ekuitas = 34.034,6012.
  - hak bagi hasil = 15.432,0988 + 30% × 5.496,3000 + 30% × 34.034,6012 = 27.291,3691; hak gross split = 48% × ent = 26.382,2400; **hak = 0,7 × 27.291,3691 + 0,3 × 26.382,2400 = 27.018,6304** (49,1579% dari ent).
  - DMO = 25% × max(0; 1 − 60 ÷ (72 × 1)) = **4,1667%**.
- gas bumi: indeks turun 0,99; produksi lapangan = (25.000 × 0,99 + 0) × 31 = 767.250,0000; bagian entitas × 0,6 = **460.350,0000** (PRODUKSI_ENT); boe = ÷ 5,8 = **79.370,6897**.
  - harga acuan Rp = 6,5 × 1,003 × 16.200 = 105.615,9000; tahap pertama = 10% × ent = 46.035,0000; pemulihan = min(30.000.000.000 × 0,4 ÷ 105.615,9000 = 113.619,2562; 90% × (ent − FTP) = 372.883,5000) = **113.619,2562**; ekuitas = 300.695,7438.
  - hak bagi hasil = 113.619,2562 + 30% × 46.035,0000 + 30% × 300.695,7438 = 217.638,4793; hak gross split = 55% × ent = 253.192,5000; **hak = 0,7 × 217.638,4793 + 0,3 × 253.192,5000 = 228.304,6855** (49,5937% dari ent).
  - DMO = 25% × max(0; 1 − 6 ÷ (6,5 × 1,003)) = **1,9921%**.

| Produk | Jalur | Harga realisasi | Lifting = hak × porsi × (1+dev) | Kotor | Klaim DMO | Neto | Nilai hak |
|---|---|---|---|---|---|---|---|
| minyak mentah | pembeli minyak mentah | 1.148.904,0000 | 27.018,63 × 1 × 0,92 = 24.857,1400 | 28.558.467.532,58 | 1.189.936.147,19 | 27.368.531.385,38 | 29.748.403.679,77 |
| gas bumi | pembeli gas pipa | 105.615,9000 | 228.304,69 × 0,7 × 1 = 159.813,2799 | 16.878.823.385,81 | 336.243.145,52 | 16.542.580.240,29 | 16.542.580.240,29 |
| gas bumi | kargo LNG | 114.065,1720 | 228.304,69 × 0,3 × 1,25 = 85.614,2571 | 9.765.604.958,93 | 194.540.677,05 | 9.571.064.281,88 | 7.656.851.425,51 |

| Jalur | Neto | Nilai hak | Penyesuaian = hak − neto | Posisi = aset0 − liab0 + penyesuaian | Aset kontrak | Liab kontrak |
|---|---|---|---|---|---|---|
| pembeli minyak mentah | 27.368.531.385,38 | 29.748.403.679,77 | 2.379.872.294,38 | 0,00 − 0,00 + 2.379.872.294,38 = 2.379.872.294,38 | 2.379.872.294,38 | 0,00 |
| pembeli gas pipa | 16.542.580.240,29 | 16.542.580.240,29 | 0,00 | 0,00 − 0,00 + 0,00 = 0,00 | 0,00 | 0,00 |
| kargo LNG | 9.571.064.281,88 | 7.656.851.425,51 | -1.914.212.856,38 | 0,00 − 0,00 + -1.914.212.856,38 = -1.914.212.856,38 | 0,00 | 1.914.212.856,38 |

Pendapatan bersih = jumlah nilai hak = **53.947.835.345,56**.
Royalti = Σ (tarif royalti + pungutan) × 30% × hak × harga acuan Rp = 472.717.957,39 (minyak mentah) + 289.351.258,04 (gas bumi) = **762.069.215,43**; utang royalti = × 30 ÷ 31 = 737.486.337,52; setor = 900.000.000,00 + 762.069.215,43 − 737.486.337,52 = 924.582.877,92.

**C. Rencana produksi engine, jam, utilisasi (K-20..K-23)**

- minyak mentah: lifting 24.857,1400; target stok = lifting bulan berikut 29.072,5675 × 12 ÷ 31 = 11.253,8971; produksi engine = max(0; 24.857,1400 + 11.253,8971 − 28.000,0000) = **8.111,0371**; stok akhir 11.253,8971; satuan masuk tahap: angkat sumur dan pemisahan 8.151,7961, pengolahan fasilitas dan titik serah 8.151,7961.
- gas bumi: lifting 245.427,5369; target stok = lifting bulan berikut 174.905,2373 × 0 ÷ 31 = 0,0000; produksi engine = max(0; 245.427,5369 + 0,0000 − 0,0000) = **245.427,5369**; stok akhir 0,0000; satuan masuk tahap: angkat sumur dan pemisahan 255.653,6843, pengolahan fasilitas dan titik serah 255.653,6843.

| Tahap | Jam tersedia | Jam fasilitas | Utilisasi | Jam orang |
|---|---|---|---|---|
| angkat sumur dan pemisahan | 31 × 24 × (1 − 4%) = 714,2400 | 379,0406 | 53,0691% | 134,8687 |
| pengolahan fasilitas dan titik serah | 31 × 24 × (1 − 5%) = 706,8000 | 413,8678 | 58,5551% | 152,2822 |

Utilisasi penentu 58,5551%; faktor serap = min(1; 58,5551% ÷ 85%) = **0,688884034**. Jam fasilitas per produk: minyak mentah 179,3395, gas bumi 613,5688; jam orang per produk: minyak mentah 57,0626, gas bumi 230,0883.

**D. Bahan dan energi (K-24..K-28)**

| Bahan | Pemakaian | Target stok | Stok awal | Beli (satuan) | Beli Rp | Harga rata-rata | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|
| bahan kimia produksi | 11.397,3804 | 26.726,8314 | 25.000,0000 | 13.124,2118 | 590.589.530,41 | 44.344,2487 | 1.185.181.259,02 |
| jasa angkat dan perawatan sumur | 49.833,7184 | 0,0000 | 0,0000 | 49.833,7184 | 4.485.034.652,10 | 90.000,0000 | 0,00 |

- energi minyak mentah: angkat sumur dan pemisahan/listrik fasilitas: 8.151,7961 × 12 × 1.500 × 1,005 = 147.465.990,65 + pengolahan fasilitas dan titik serah/gas bakar fasilitas: 8.151,7961 × 0,08 × 100.000 × 1,005 = 65.540.440,29 = **213.006.430,94**.
- energi gas bumi: angkat sumur dan pemisahan/listrik fasilitas: 255.653,6843 × 0,6 × 1.500 × 1,005 = 231.238.757,47 + pengolahan fasilitas dan titik serah/gas bakar fasilitas: 255.653,6843 × 0,015 × 100.000 × 1,005 = 385.397.929,12 = **616.636.686,58**.

**E. SDM, pool, biaya produksi (K-29..K-35, K-51..K-58)**

| Kelompok | Dasar upah | Gaji (+lembur) | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 12.600.000,00 | 554.400.000,00 | 42.000.000,00 | 42.000.000,00 | 48.569.600,00 | 686.969.600,00 | 89.419.354,84 | 15.667.612,90 | 1.242.000.000,00 |
| TIDAK_LANGSUNG | 7.665.000,00 | 120.723.750,00 | 9.581.250,00 | 9.581.250,00 | 11.773.440,00 | 151.659.690,00 | 19.471.572,58 | 3.797.883,87 | 309.581.250,00 |
| STAF_PABRIK | 19.950.000,00 | 239.400.000,00 | 19.950.000,00 | 19.950.000,00 | 18.310.560,00 | 297.610.560,00 | 38.612.903,23 | 5.906.632,26 | 589.950.000,00 |
| JUAL | 16.800.000,00 | 50.400.000,00 | 4.200.000,00 | 4.200.000,00 | 4.176.960,00 | 62.976.960,00 | 8.129.032,26 | 1.347.406,45 | 124.200.000,00 |
| UMUM | 23.100.000,00 | 346.500.000,00 | 28.875.000,00 | 28.875.000,00 | 24.891.600,00 | 429.141.600,00 | 55.887.096,77 | 8.029.548,39 | 828.875.000,00 |

| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 151.659.690,00 | 15.165.969,00 | 136.493.721,00 | 94.028.345,19 |  |
| staf pabrik | 297.610.560,00 | 0,00 | 297.610.560,00 | 205.019.163,25 |  |
| penyusutan pabrik | 250.000.000,00 | 0,00 | 250.000.000,00 | 172.221.008,60 |  |
| listrik pabrik | 603.000.000,00 | 361.800.000,00 | 241.200.000,00 | 166.158.829,09 | 400.000 × 792,9084 × 1,005 = 318.749.158,95 |
| air dan utilitas | 80.400.000,00 | 40.200.000,00 | 40.200.000,00 | 27.693.138,18 | 30.000 × 792,9084 × 1,005 = 23.906.186,92 |
| pemeliharaan mesin | 904.500.000,00 | 452.250.000,00 | 452.250.000,00 | 311.547.804,55 | 500.000 × 792,9084 × 1,005 = 398.436.448,69 |
| pemeliharaan bangunan | 60.300.000,00 | 0,00 | 60.300.000,00 | 41.539.707,27 |  |
| rumah tangga pabrik | 904.500.000,00 | 0,00 | 904.500.000,00 | 623.095.609,10 |  |
| mutu dan sanitasi | 301.500.000,00 | 60.300.000,00 | 241.200.000,00 | 166.158.829,09 |  |
| asuransi pabrik | 502.500.000,00 | 0,00 | 502.500.000,00 | 346.164.227,28 |  |

Penyusutan pabrik = aset PABRIK + hak guna = 250.000.000,00. Beban kapasitas menganggur = Σ (tetap − terserap) = **972.627.619,41**.

| Produk | Bahan | Upah langsung | Energi | Overhead (alokasi + gerak) | Biaya produksi | WIP akhir | Biaya selesai | Biaya/satuan | HPP | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|
| minyak mentah | 1.017.735.613,26 | 136.514.474,20 | 213.006.430,94 | 643.203.212,79 + 167.619.676,04 = 810.822.888,82 | 2.178.079.407,22 | 70.260.626,04 | 2.407.818.781,18 | (9.240.000.000,00 + 2.407.818.781,18) ÷ (28.000,0000 + 8.111,0371) = 322.555,6429 | 24.857,1400 × 322.555,6429 = 8.017.810.762,63 | 3.630.008.018,56 |
| gas bumi | 3.972.707.310,23 | 550.455.125,80 | 616.636.686,58 | 2.440.139.417,81 + 573.472.118,52 = 3.013.611.536,33 | 8.153.410.658,94 | 0,00 | 8.153.410.658,94 | (0,00 + 8.153.410.658,94) ÷ (0,0000 + 245.427,5369) = 33.221,2545 | 245.427,5369 × 33.221,2545 = 8.153.410.658,94 | 0,00 |

**Aset minyak dan gas, provisi, mitra (K-39..K-39b)**

- Biaya sumur pengembangan = (20 + 2) × 450.000.000 + 6.000.000.000 = 15.900.000.000,00; belanja = 8.000.000.000,00 + 15.900.000.000,00 + 3.000.000.000,00 + 40% × 1.500.000.000,00 = **27.500.000.000,00** (CAPEX_TOTAL).
- E&E = 25.000.000.000,00 + 8.000.000.000,00 − 0,00 − 0,00 = **33.000.000.000,00**; AdP = 30.000.000.000,00 + 15.900.000.000,00 − 0,00 = 45.900.000.000,00.
- Tarif deplesi = (1.400.000.000.000,00 + 3.600.000.000,00) ÷ 14.200.000 = **98.845,070423**/boe; deplesi = × 134.333,6897 boe = 13.278.223.014,08; beban = 13.278.223.014,08 + 0,00 + 0,00 = **13.278.223.014,08**; dideplesi akhir = 1.400.000.000.000,00 + 3.600.000.000,00 − 13.278.223.014,08 = **1.390.321.776.985,92**; saldo aset = 1.455.000.000.000,00 + 27.500.000.000,00 − 13.278.223.014,08 = 1.469.221.776.985,92.
- Provisi: estimasi NK 139.999.999.999,86; tambah/boe = max(0; 139.999.999.999,86 − 128.000.000.000,00) ÷ 14.200.000 = 845,070423; tambah = × 134.333,6897 = **113.521.427,88**; akresi = 128.000.000.000,00 × 0,6% = 768.000.000,00; saldo = 128.000.000.000,00 + 113.521.427,88 + 768.000.000,00 − 0,00 = **128.881.521.427,88**.
- Mitra: biaya sendiri = Σ biaya produksi + belanja = 37.831.490.066,16; bagian mitra × 0,4 ÷ 0,6 = 25.220.993.377,44; tagihan = × 15% = **3.783.149.006,62**; piutang talangan = × 30 ÷ 31 = 3.661.111.941,89.

**Laba rugi (K-100)**

| Pos | Hitung | Nilai |
|---|---|---|
| Pendapatan bersih | Σ nilai hak | 53.947.835.345,56 |
| Beban pokok | HPP 16.171.221.421,57 + menganggur 972.627.619,41 + deplesi 13.278.223.014,08 + provisi 113.521.427,88 + royalti 762.069.215,43 | 31.297.662.698,37 |
| Laba kotor |  | 22.650.172.647,19 |
| Beban penjualan | promosi 20.100.000,00 + SDM JUAL 62.976.960,00 + penyusutan JUAL 21.875.000,00 + kerugian piutang -25.264.558,96 (= 221.735.441,04 − 247.000.000,00) | 79.687.401,04 |
| Beban umum | beban tunai 477.375.000,00 + SDM UMUM 429.141.600,00 + penyusutan UMUM 33.333.333,33 + imbalan 60.000.000,00 + amortisasi 175.000.000,00 | 1.174.849.933,33 |
| Lain-lain | laba lepas 0,00 + input 0,00 | 0,00 |
| Laba usaha |  | 21.395.635.312,82 |
| Penyusutan total | aset tetap 305.208.333,33 + hak guna 0,00 + beban aset migas 13.278.223.014,08 | 13.583.431.347,42 |
| EBITDA |  | 34.979.066.660,23 |
| Beban keuangan | bunga KI 400.000.000,00 + bunga RK 0,00 + bunga sewa 0,00 + akresi 768.000.000,00 − pdpt bunga 150.000.000,00 | 1.018.000.000,00 |
| Laba sebelum pajak |  | 20.377.635.312,82 |
| PPh | PKP kumulatif 20.877.635.312,82 × 40% = 8.351.054.125,13 − bulan lalu | 8.351.054.125,13 |
| Laba bersih |  | 12.026.581.187,69 |

**Neraca dan arus kas (K-95..K-103)**

| Pos | Hitung | Nilai |
|---|---|---|
| Piutang usaha | 27.368.531.385,38 × 30 ÷ 31 + 16.542.580.240,29 × 30 ÷ 31 + 9.571.064.281,88 × 15 ÷ 31 | 47.125.784.290,27 |
| Aset modal kerja | piutang − cadangan 221.735.441,04 + persediaan 4.885.449.903,62 + aset kontrak 2.379.872.294,38 + talangan 3.661.111.941,89 + prepaid 1.925.000.000,00 | 59.755.482.989,12 |
| Liabilitas modal kerja | utang bahan 4.911.894.370,18 + utang lain 5.249.912.818,14 + uang muka 1.601.278.274,19 + akrual 871.743.534,21 + THR 3.094.606.250,00 + gaji 211.519.959,68 + BPJS 34.749.083,87 + imbalan 6.060.000.000,00 + PPh 2.351.054.125,13 + provisi 128.881.521.427,88 + liab kontrak 1.914.212.856,38 + royalti 737.486.337,52 | 156.024.585.287,15 |
| Arus kas operasi | laba bersih + penyusutan 13.583.431.347,42 − laba lepas − Δ aset MK -10.537.517.010,88 + Δ liab MK 2.581.585.287,15 | 38.729.114.833,14 |
| Arus kas investasi | hasil 0,00 − capex aset tetap 3.000.000.000,00 − belanja migas 27.500.000.000,00 − Δ kas dibatasi 440.760.713,94 | -30.940.760.713,94 |
| Pendanaan sebelum RK | − angsuran 2.000.000.000,00 − pokok sewa 0,00 − dividen 0,00 | -2.000.000.000,00 |
| Rekening koran | kas sebelum RK 45.788.354.119,21 vs minimum 20.000.000.000,00; saldo RK awal 0,00 | 0,00 |
| Kas akhir | 40.000.000.000,00 + 38.729.114.833,14 + -30.940.760.713,94 + -2.000.000.000,00 (cek metode langsung: 45.788.354.119,21) | 45.788.354.119,21 |
| Jumlah aset | kas + MK + aset tetap neto 16.894.791.666,67 + AdP 3.000.000.000,00 + hak guna 0,00 + aset migas 1.469.221.776.985,92 + kas dibatasi 64.440.760.713,94 | 1.659.101.166.474,84 |
| Jumlah liabilitas | MK + KI 38.000.000.000,00 + RK 0,00 + sewa 0,00 | 194.024.585.287,15 |
| Ekuitas | modal 300.000.000.000,00 + saldo laba 1.165.076.581.187,69 | 1.465.076.581.187,69 |


### 3.2 Februari 2027 (28 hari)

**B. Produksi, hak, lifting (K-10..K-12)**

- minyak mentah: indeks turun 0,970225; produksi lapangan = (3.000 × 0,970225 + 150) × 28 = 85.698,9000; bagian entitas × 0,6 = **51.419,3400** (PRODUKSI_ENT); boe = ÷ 1 = **51.419,3400**.
  - harga acuan Rp = 75 × 1 × 16.200 = 1.215.000,0000; tahap pertama = 10% × ent = 5.141,9340; pemulihan = min(34.000.000.000 × 0,6 ÷ 1.215.000,0000 = 16.790,1235; 90% × (ent − FTP) = 41.649,6654) = **16.790,1235**; ekuitas = 29.487,2825.
  - hak bagi hasil = 16.790,1235 + 30% × 5.141,9340 + 30% × 29.487,2825 = 27.178,8884; hak gross split = 48% × ent = 24.681,2832; **hak = 0,7 × 27.178,8884 + 0,3 × 24.681,2832 = 26.429,6069** (51,4001% dari ent).
  - DMO = 25% × max(0; 1 − 60 ÷ (75 × 1)) = **5%**.
- gas bumi: indeks turun 0,9801; produksi lapangan = (25.000 × 0,9801 + 0) × 28 = 686.070,0000; bagian entitas × 0,6 = **411.642,0000** (PRODUKSI_ENT); boe = ÷ 5,8 = **70.972,7586**.
  - harga acuan Rp = 6,5 × 1,006009 × 16.200 = 105.932,7477; tahap pertama = 10% × ent = 41.164,2000; pemulihan = min(34.000.000.000 × 0,4 ÷ 105.932,7477 = 128.383,3403; 90% × (ent − FTP) = 333.430,0200) = **128.383,3403**; ekuitas = 242.094,4597.
  - hak bagi hasil = 128.383,3403 + 30% × 41.164,2000 + 30% × 242.094,4597 = 213.360,9382; hak gross split = 55% × ent = 226.403,1000; **hak = 0,7 × 213.360,9382 + 0,3 × 226.403,1000 = 217.273,5868** (52,7822% dari ent).
  - DMO = 25% × max(0; 1 − 6 ÷ (6,5 × 1,006009)) = **2,0609%**.

| Produk | Jalur | Harga realisasi | Lifting = hak × porsi × (1+dev) | Kotor | Klaim DMO | Neto | Nilai hak |
|---|---|---|---|---|---|---|---|
| minyak mentah | pembeli minyak mentah | 1.196.775,0000 | 26.429,61 × 1 × 1,1 = 29.072,5675 | 34.793.322.016,74 | 1.739.666.100,84 | 33.053.655.915,90 | 30.048.778.105,36 |
| gas bumi | pembeli gas pipa | 105.932,7477 | 217.273,59 × 0,7 × 0,85 = 129.277,7841 | 13.694.750.888,72 | 282.237.567,99 | 13.412.513.320,73 | 15.779.427.436,15 |
| gas bumi | kargo LNG | 114.407,3675 | 217.273,59 × 0,3 × 0,7 = 45.627,4532 | 5.220.116.809,35 | 107.582.320,03 | 5.112.534.489,31 | 7.303.620.699,02 |

| Jalur | Neto | Nilai hak | Penyesuaian = hak − neto | Posisi = aset0 − liab0 + penyesuaian | Aset kontrak | Liab kontrak |
|---|---|---|---|---|---|---|
| pembeli minyak mentah | 33.053.655.915,90 | 30.048.778.105,36 | -3.004.877.810,54 | 2.379.872.294,38 − 0,00 + -3.004.877.810,54 = -625.005.516,16 | 0,00 | 625.005.516,16 |
| pembeli gas pipa | 13.412.513.320,73 | 15.779.427.436,15 | 2.366.914.115,42 | 0,00 − 0,00 + 2.366.914.115,42 = 2.366.914.115,42 | 2.366.914.115,42 | 0,00 |
| kargo LNG | 5.112.534.489,31 | 7.303.620.699,02 | 2.191.086.209,71 | 0,00 − 1.914.212.856,38 + 2.191.086.209,71 = 276.873.353,33 | 276.873.353,33 | 0,00 |

Pendapatan bersih = jumlah nilai hak = **53.131.826.240,54**.
Royalti = Σ (tarif royalti + pungutan) × 30% × hak × harga acuan Rp = 481.679.584,91 (minyak mentah) + 276.196.656,58 (gas bumi) = **757.876.241,49**; utang royalti = × 30 ÷ 28 = 812.010.258,74; setor = 737.486.337,52 + 757.876.241,49 − 812.010.258,74 = 683.352.320,27.

**C. Rencana produksi engine, jam, utilisasi (K-20..K-23)**

- minyak mentah: lifting 29.072,5675; target stok = lifting bulan berikut 28.771,9970 × 12 ÷ 28 = 12.330,8558; produksi engine = max(0; 29.072,5675 + 12.330,8558 − 11.253,8971) = **30.149,5263**; stok akhir 12.330,8558; satuan masuk tahap: angkat sumur dan pemisahan 30.301,0314, pengolahan fasilitas dan titik serah 30.301,0314.
- gas bumi: lifting 174.905,2373; target stok = lifting bulan berikut 245.610,6446 × 0 ÷ 28 = 0,0000; produksi engine = max(0; 174.905,2373 + 0,0000 − 0,0000) = **174.905,2373**; stok akhir 0,0000; satuan masuk tahap: angkat sumur dan pemisahan 182.192,9556, pengolahan fasilitas dan titik serah 182.192,9556.

| Tahap | Jam tersedia | Jam fasilitas | Utilisasi | Jam orang |
|---|---|---|---|---|
| angkat sumur dan pemisahan | 28 × 24 × (1 − 4%) = 645,1200 | 564,0246 | 87,4294% | 194,0813 |
| pengolahan fasilitas dan titik serah | 28 × 24 × (1 − 12%) = 591,3600 | 539,8612 | 91,2915% | 181,9996 |

Utilisasi penentu 91,2915%; faktor serap = min(1; 91,2915% ÷ 85%) = **1**. Jam fasilitas per produk: minyak mentah 666,6227, gas bumi 437,2631; jam orang per produk: minyak mentah 212,1072, gas bumi 163,9737.

**D. Bahan dan energi (K-24..K-28)**

| Bahan | Pemakaian | Target stok | Stok awal | Beli (satuan) | Beli Rp | Harga rata-rata | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|
| bahan kimia produksi | 27.617,7258 | 28.901,9610 | 26.726,8314 | 29.792,8553 | 1.340.678.490,64 | 44.689,9106 | 1.291.626.053,01 |
| jasa angkat dan perawatan sumur | 59.883,4166 | 0,0000 | 0,0000 | 59.883,4166 | 5.389.507.496,13 | 90.000,0000 | 0,00 |

- energi minyak mentah: angkat sumur dan pemisahan/listrik fasilitas: 30.301,0314 × 12 × 1.500 × 1,010025 = 550.886.386,91 + pengolahan fasilitas dan titik serah/gas bakar fasilitas: 30.301,0314 × 0,08 × 100.000 × 1,010025 = 244.838.394,18 = **795.724.781,09**.
- energi gas bumi: angkat sumur dan pemisahan/listrik fasilitas: 182.192,9556 × 0,6 × 1.500 × 1,010025 = 165.617.495,95 + pengolahan fasilitas dan titik serah/gas bakar fasilitas: 182.192,9556 × 0,015 × 100.000 × 1,010025 = 276.029.159,92 = **441.646.655,87**.

**E. SDM, pool, biaya produksi (K-29..K-35, K-51..K-58)**

| Kelompok | Dasar upah | Gaji (+lembur) | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 12.600.000,00 | 554.400.000,00 | 42.000.000,00 | 42.000.000,00 | 48.569.600,00 | 686.969.600,00 | 99.000.000,00 | 17.346.285,71 | 1.284.000.000,00 |
| TIDAK_LANGSUNG | 7.665.000,00 | 120.723.750,00 | 9.581.250,00 | 9.581.250,00 | 11.773.440,00 | 151.659.690,00 | 21.557.812,50 | 4.204.800,00 | 319.162.500,00 |
| STAF_PABRIK | 19.950.000,00 | 239.400.000,00 | 19.950.000,00 | 19.950.000,00 | 18.310.560,00 | 297.610.560,00 | 42.750.000,00 | 6.539.485,71 | 609.900.000,00 |
| JUAL | 16.800.000,00 | 50.400.000,00 | 4.200.000,00 | 4.200.000,00 | 4.176.960,00 | 62.976.960,00 | 9.000.000,00 | 1.491.771,43 | 128.400.000,00 |
| UMUM | 23.100.000,00 | 346.500.000,00 | 28.875.000,00 | 28.875.000,00 | 24.891.600,00 | 429.141.600,00 | 61.875.000,00 | 8.889.857,14 | 857.750.000,00 |

| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 151.659.690,00 | 15.165.969,00 | 136.493.721,00 | 136.493.721,00 |  |
| staf pabrik | 297.610.560,00 | 0,00 | 297.610.560,00 | 297.610.560,00 |  |
| penyusutan pabrik | 656.647.391,48 | 0,00 | 656.647.391,48 | 656.647.391,48 |  |
| listrik pabrik | 606.015.000,00 | 363.609.000,00 | 242.406.000,00 | 242.406.000,00 | 400.000 × 1.103,8858 × 1,010025 = 445.980.895,95 |
| air dan utilitas | 80.802.000,00 | 40.401.000,00 | 40.401.000,00 | 40.401.000,00 | 30.000 × 1.103,8858 × 1,010025 = 33.448.567,20 |
| pemeliharaan mesin | 2.424.060.000,00 | 1.212.030.000,00 | 1.212.030.000,00 | 1.212.030.000,00 | 500.000 × 1.103,8858 × 1,010025 = 557.476.119,93 |
| pemeliharaan bangunan | 60.601.500,00 | 0,00 | 60.601.500,00 | 60.601.500,00 |  |
| rumah tangga pabrik | 909.022.500,00 | 0,00 | 909.022.500,00 | 909.022.500,00 |  |
| mutu dan sanitasi | 303.007.500,00 | 60.601.500,00 | 242.406.000,00 | 242.406.000,00 |  |
| asuransi pabrik | 505.012.500,00 | 0,00 | 505.012.500,00 | 505.012.500,00 |  |

Penyusutan pabrik = aset PABRIK + hak guna = 656.647.391,48. Beban kapasitas menganggur = Σ (tetap − terserap) = **0,00**.

| Produk | Bahan | Upah langsung | Energi | Overhead (alokasi + gerak) | Biaya produksi | WIP akhir | Biaya selesai | Biaya/satuan | HPP | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|
| minyak mentah | 3.791.361.072,88 | 387.446.477,17 | 795.724.781,09 | 3.427.112.126,30 + 626.174.193,12 = 4.053.286.319,41 | 9.027.818.650,55 | 322.422.094,66 | 8.775.657.181,93 | (3.630.008.018,56 + 8.775.657.181,93) ÷ (11.253,8971 + 30.149,5263) = 299.628,9723 | 29.072,5675 × 299.628,9723 = 8.710.983.534,76 | 3.694.681.665,72 |
| gas bumi | 2.832.380.119,90 | 299.523.122,83 | 441.646.655,87 | 2.567.326.515,19 + 410.731.389,96 = 2.978.057.905,14 | 6.551.607.803,74 | 0,00 | 6.551.607.803,74 | (0,00 + 6.551.607.803,74) ÷ (0,0000 + 174.905,2373) = 37.458,0424 | 174.905,2373 × 37.458,0424 = 6.551.607.803,74 | 0,00 |

**Aset minyak dan gas, provisi, mitra (K-39..K-39b)**

- Biaya sumur pengembangan = (22 + 4) × 450.000.000 + 7.000.000.000 = 18.700.000.000,00; belanja = 6.000.000.000,00 + 18.700.000.000,00 + 4.000.000.000,00 + 40% × 4.000.000.000,00 = **30.300.000.000,00** (CAPEX_TOTAL).
- E&E = 33.000.000.000,00 + 6.000.000.000,00 − 10.000.000.000,00 − 0,00 = **29.000.000.000,00**; AdP = 45.900.000.000,00 + 18.700.000.000,00 − 0,00 = 64.600.000.000,00.
- Tarif deplesi = (1.390.321.776.985,92 + 5.600.000.000,00) ÷ 14.066.000 = **99.240,848641**/boe; deplesi = × 122.392,0986 boe = 12.146.295.734,08; beban = 12.146.295.734,08 + 10.000.000.000,00 + 0,00 = **22.146.295.734,08**; dideplesi akhir = 1.390.321.776.985,92 + 5.600.000.000,00 − 12.146.295.734,08 = **1.383.775.481.251,83**; saldo aset = 1.469.221.776.985,92 + 30.300.000.000,00 − 22.146.295.734,08 = 1.477.375.481.251,83.
- Provisi: estimasi NK 139.999.999.999,86; tambah/boe = max(0; 139.999.999.999,86 − 128.881.521.427,88) ÷ 14.066.000 = 790,450631; tambah = × 122.392,0986 = **96.744.911,55**; akresi = 128.881.521.427,88 × 0,6% = 773.289.128,57; saldo = 128.881.521.427,88 + 96.744.911,55 + 773.289.128,57 − 1.500.000.000,00 = **128.251.555.468,00**.
- Mitra: biaya sendiri = Σ biaya produksi + belanja = 45.879.426.454,30; bagian mitra × 0,4 ÷ 0,6 = 30.586.284.302,86; tagihan = × 15% = **4.587.942.645,43**; piutang talangan = × 30 ÷ 28 = 4.915.652.834,39.

**Laba rugi (K-100)**

| Pos | Hitung | Nilai |
|---|---|---|
| Pendapatan bersih | Σ nilai hak | 53.131.826.240,54 |
| Beban pokok | HPP 15.262.591.338,51 + menganggur 0,00 + deplesi 22.146.295.734,08 + provisi 96.744.911,55 + royalti 757.876.241,49 | 38.263.508.225,63 |
| Laba kotor |  | 14.868.318.014,91 |
| Beban penjualan | promosi 20.200.500,00 + SDM JUAL 62.976.960,00 + penyusutan JUAL 21.875.000,00 + kerugian piutang 32.668.181,11 (= 254.403.622,15 − 221.735.441,04) | 137.720.641,11 |
| Beban umum | beban tunai 479.761.875,00 + SDM UMUM 429.141.600,00 + penyusutan UMUM 33.333.333,33 + imbalan 60.000.000,00 + amortisasi 175.000.000,00 | 1.177.236.808,33 |
| Lain-lain | laba lepas 0,00 + input 50.000.000,00 | 50.000.000,00 |
| Laba usaha |  | 13.603.360.565,47 |
| Penyusutan total | aset tetap 398.958.333,33 + hak guna 312.897.391,48 + beban aset migas 22.146.295.734,08 | 22.858.151.458,90 |
| EBITDA |  | 36.461.512.024,37 |
| Beban keuangan | bunga KI 380.000.000,00 + bunga RK 0,00 + bunga sewa 0,00 + akresi 773.289.128,57 − pdpt bunga 150.000.000,00 | 1.003.289.128,57 |
| Laba sebelum pajak |  | 12.600.071.436,90 |
| PPh | PKP kumulatif 33.977.706.749,71 × 40% = 13.591.082.699,89 − bulan lalu | 5.240.028.574,76 |
| Laba bersih |  | 7.360.042.862,14 |

**Neraca dan arus kas (K-95..K-103)**

| Pos | Hitung | Nilai |
|---|---|---|
| Piutang usaha | 33.053.655.915,90 × 30 ÷ 28 + 13.412.513.320,73 × 30 ÷ 28 + 5.112.534.489,31 × 15 ÷ 28 | 52.524.039.087,10 |
| Aset modal kerja | piutang − cadangan 254.403.622,15 + persediaan 5.308.729.813,40 + aset kontrak 2.643.787.468,75 + talangan 4.915.652.834,39 + prepaid 1.750.000.000,00 | 66.887.805.581,49 |
| Liabilitas modal kerja | utang bahan 7.210.913.557,26 + utang lain 8.210.100.423,25 + uang muka 3.923.558.837,71 + akrual 1.364.742.838,40 + THR 3.199.212.500,00 + gaji 234.182.812,50 + BPJS 38.472.200,00 + imbalan 6.040.000.000,00 + PPh 1.591.082.699,89 + provisi 128.251.555.468,00 + liab kontrak 625.005.516,16 + royalti 812.010.258,74 | 161.710.049.611,89 |
| Arus kas operasi | laba bersih + penyusutan 22.858.151.458,90 − laba lepas − Δ aset MK 7.132.322.592,37 + Δ liab MK 5.685.464.324,73 | 28.771.336.053,40 |
| Arus kas investasi | hasil 0,00 − capex aset tetap 1.500.000.000,00 − belanja migas 30.300.000.000,00 − Δ kas dibatasi -314.982.979,94 | -31.485.017.020,06 |
| Pendanaan sebelum RK | − angsuran 2.000.000.000,00 − pokok sewa 350.000.000,00 − dividen 0,00 | -2.350.000.000,00 |
| Rekening koran | kas sebelum RK 40.724.673.152,55 vs minimum 20.000.000.000,00; saldo RK awal 0,00 | 0,00 |
| Kas akhir | 45.788.354.119,21 + 28.771.336.053,40 + -31.485.017.020,06 + -2.350.000.000,00 (cek metode langsung: 40.724.673.152,55) | 40.724.673.152,55 |
| Jumlah aset | kas + MK + aset tetap neto 20.995.833.333,33 + AdP 0,00 + hak guna 7.196.640.004,09 + aset migas 1.477.375.481.251,83 + kas dibatasi 64.125.777.734,00 | 1.677.306.211.057,29 |
| Jumlah liabilitas | MK + KI 36.000.000.000,00 + RK 0,00 + sewa 7.159.537.395,57 | 204.869.587.007,46 |
| Ekuitas | modal 300.000.000.000,00 + saldo laba 1.172.436.624.049,83 | 1.472.436.624.049,83 |


### 3.3 Maret 2027 (31 hari)

**B. Produksi, hak, lifting (K-10..K-12)**

- minyak mentah: indeks turun 0,955671625; produksi lapangan = (3.000 × 0,955671625 + 400) × 31 = 101.277,4611; bagian entitas × 0,6 = **60.766,4767** (PRODUKSI_ENT); boe = ÷ 1 = **60.766,4767**.
  - harga acuan Rp = 74 × 1 × 16.200 = 1.198.800,0000; tahap pertama = 10% × ent = 6.076,6477; pemulihan = min(32.000.000.000 × 0,6 ÷ 1.198.800,0000 = 16.016,0160; 90% × (ent − FTP) = 49.220,8461) = **16.016,0160**; ekuitas = 38.673,8130.
  - hak bagi hasil = 16.016,0160 + 30% × 6.076,6477 + 30% × 38.673,8130 = 29.441,1542; hak gross split = 48% × ent = 29.167,9088; **hak = 0,7 × 29.441,1542 + 0,3 × 29.167,9088 = 29.359,1806** (48,3148% dari ent).
  - DMO = 25% × max(0; 1 − 60 ÷ (74 × 1)) = **4,7297%**.
- gas bumi: indeks turun 0,970299; produksi lapangan = (25.000 × 0,970299 + 1.500) × 31 = 798.481,7250; bagian entitas × 0,6 = **479.089,0350** (PRODUKSI_ENT); boe = ÷ 5,8 = **82.601,5578**.
  - harga acuan Rp = 6,5 × 1,009027027 × 16.200 = 106.250,5459; tahap pertama = 10% × ent = 47.908,9035; pemulihan = min(32.000.000.000 × 0,4 ÷ 106.250,5459 = 120.469,9692; 90% × (ent − FTP) = 388.062,1184) = **120.469,9692**; ekuitas = 310.710,1623.
  - hak bagi hasil = 120.469,9692 + 30% × 47.908,9035 + 30% × 310.710,1623 = 228.055,6890; hak gross split = 55% × ent = 263.498,9693; **hak = 0,7 × 228.055,6890 + 0,3 × 263.498,9693 = 238.688,6730** (49,8214% dari ent).
  - DMO = 25% × max(0; 1 − 6 ÷ (6,5 × 1,009027027)) = **2,1295%**.

| Produk | Jalur | Harga realisasi | Lifting = hak × porsi × (1+dev) | Kotor | Klaim DMO | Neto | Nilai hak |
|---|---|---|---|---|---|---|---|
| minyak mentah | pembeli minyak mentah | 1.180.818,0000 | 29.359,18 × 1 × 0,98 = 28.771,9970 | 33.974.491.928,73 | 1.606.901.645,28 | 32.367.590.283,45 | 33.028.153.350,46 |
| gas bumi | pembeli gas pipa | 106.250,5459 | 238.688,67 × 0,7 × 1,02 = 170.423,7126 | 18.107.612.500,58 | 385.606.910,07 | 17.722.005.590,51 | 17.374.515.284,81 |
| gas bumi | kargo LNG | 114.750,5896 | 238.688,67 × 0,3 × 1,05 = 75.186,9320 | 8.627.744.779,69 | 183.730.351,27 | 8.444.014.428,42 | 8.041.918.503,26 |

| Jalur | Neto | Nilai hak | Penyesuaian = hak − neto | Posisi = aset0 − liab0 + penyesuaian | Aset kontrak | Liab kontrak |
|---|---|---|---|---|---|---|
| pembeli minyak mentah | 32.367.590.283,45 | 33.028.153.350,46 | 660.563.067,01 | 0,00 − 625.005.516,16 + 660.563.067,01 = 35.557.550,85 | 35.557.550,85 | 0,00 |
| pembeli gas pipa | 17.722.005.590,51 | 17.374.515.284,81 | -347.490.305,70 | 2.366.914.115,42 − 0,00 + -347.490.305,70 = 2.019.423.809,73 | 2.019.423.809,73 | 0,00 |
| kargo LNG | 8.444.014.428,42 | 8.041.918.503,26 | -402.095.925,16 | 276.873.353,33 − 0,00 + -402.095.925,16 = -125.222.571,83 | 0,00 | 125.222.571,83 |

Pendapatan bersih = jumlah nilai hak = **58.444.587.138,53**.
Royalti = Σ (tarif royalti + pungutan) × 30% × hak × harga acuan Rp = 527.936.785,38 (minyak mentah) + 304.329.621,86 (gas bumi) = **832.266.407,24**; utang royalti = × 30 ÷ 31 = 805.419.103,78; setor = 812.010.258,74 + 832.266.407,24 − 805.419.103,78 = 838.857.562,20.

**C. Rencana produksi engine, jam, utilisasi (K-20..K-23)**

- minyak mentah: lifting 28.771,9970; target stok = lifting bulan berikut 28.771,9970 × 12 ÷ 31 = 11.137,5472; produksi engine = max(0; 28.771,9970 + 11.137,5472 − 12.330,8558) = **27.578,6883**; stok akhir 11.137,5472; satuan masuk tahap: angkat sumur dan pemisahan 27.717,2747, pengolahan fasilitas dan titik serah 27.717,2747.
- gas bumi: lifting 245.610,6446; target stok = lifting bulan berikut 245.610,6446 × 0 ÷ 31 = 0,0000; produksi engine = max(0; 245.610,6446 + 0,0000 − 0,0000) = **245.610,6446**; stok akhir 0,0000; satuan masuk tahap: angkat sumur dan pemisahan 255.844,4214, pengolahan fasilitas dan titik serah 255.844,4214.

| Tahap | Jam tersedia | Jam fasilitas | Utilisasi | Jam orang |
|---|---|---|---|---|
| angkat sumur dan pemisahan | 31 × 24 × (1 − 4%) = 714,2400 | 614,0362 | 85,9706% | 213,2069 |
| pengolahan fasilitas dan titik serah | 31 × 24 × (1 − 5%) = 706,8000 | 609,7705 | 86,272% | 211,0740 |

Utilisasi penentu 86,272%; faktor serap = min(1; 86,272% ÷ 85%) = **1**. Jam fasilitas per produk: minyak mentah 609,7800, gas bumi 614,0266; jam orang per produk: minyak mentah 194,0209, gas bumi 230,2600.

**D. Bahan dan energi (K-24..K-28)**

| Bahan | Pemakaian | Target stok | Stok awal | Beli (satuan) | Beli Rp | Harga rata-rata | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|
| bahan kimia produksi | 26.975,1636 | 26.104,9970 | 28.901,9610 | 24.178,1996 | 1.088.018.982,25 | 44.831,1574 | 1.170.317.230,46 |
| jasa angkat dan perawatan sumur | 69.332,4979 | 0,0000 | 0,0000 | 69.332,4979 | 6.239.924.813,20 | 90.000,0000 | 0,00 |

- energi minyak mentah: angkat sumur dan pemisahan/listrik fasilitas: 27.717,2747 × 12 × 1.500 × 1,015075125 = 506.432.089,86 + pengolahan fasilitas dan titik serah/gas bakar fasilitas: 27.717,2747 × 0,08 × 100.000 × 1,015075125 = 225.080.928,83 = **731.513.018,68**.
- energi gas bumi: angkat sumur dan pemisahan/listrik fasilitas: 255.844,4214 × 0,6 × 1.500 × 1,015075125 = 233.731.177,25 + pengolahan fasilitas dan titik serah/gas bakar fasilitas: 255.844,4214 × 0,015 × 100.000 × 1,015075125 = 389.551.962,08 = **623.283.139,33**.

**E. SDM, pool, biaya produksi (K-29..K-35, K-51..K-58)**

| Kelompok | Dasar upah | Gaji (+lembur) | THR | Bonus | BPJS | Jumlah | Utang gaji | Utang BPJS | Utang THR akhir |
|---|---|---|---|---|---|---|---|---|---|
| LANGSUNG | 12.600.000,00 | 554.400.000,00 | 42.000.000,00 | 42.000.000,00 | 48.569.600,00 | 686.969.600,00 | 89.419.354,84 | 15.667.612,90 | 0,00 |
| TIDAK_LANGSUNG | 7.665.000,00 | 120.723.750,00 | 9.581.250,00 | 9.581.250,00 | 11.773.440,00 | 151.659.690,00 | 19.471.572,58 | 3.797.883,87 | 0,00 |
| STAF_PABRIK | 19.950.000,00 | 239.400.000,00 | 19.950.000,00 | 19.950.000,00 | 18.310.560,00 | 297.610.560,00 | 38.612.903,23 | 5.906.632,26 | 0,00 |
| JUAL | 16.800.000,00 | 50.400.000,00 | 4.200.000,00 | 4.200.000,00 | 4.176.960,00 | 62.976.960,00 | 8.129.032,26 | 1.347.406,45 | 0,00 |
| UMUM | 23.100.000,00 | 346.500.000,00 | 28.875.000,00 | 28.875.000,00 | 24.891.600,00 | 429.141.600,00 | 55.887.096,77 | 8.029.548,39 | 0,00 |

| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 151.659.690,00 | 15.165.969,00 | 136.493.721,00 | 136.493.721,00 |  |
| staf pabrik | 297.610.560,00 | 0,00 | 297.610.560,00 | 297.610.560,00 |  |
| penyusutan pabrik | 656.647.391,48 | 0,00 | 656.647.391,48 | 656.647.391,48 |  |
| listrik pabrik | 609.045.075,00 | 365.427.045,00 | 243.618.030,00 | 243.618.030,00 | 400.000 × 1.223,8067 × 1,015075125 = 496.902.277,44 |
| air dan utilitas | 81.206.010,00 | 40.603.005,00 | 40.603.005,00 | 40.603.005,00 | 30.000 × 1.223,8067 × 1,015075125 = 37.267.670,81 |
| pemeliharaan mesin | 1.218.090.150,00 | 609.045.075,00 | 609.045.075,00 | 609.045.075,00 | 500.000 × 1.223,8067 × 1,015075125 = 621.127.846,80 |
| pemeliharaan bangunan | 60.904.507,50 | 0,00 | 60.904.507,50 | 60.904.507,50 |  |
| rumah tangga pabrik | 913.567.612,50 | 0,00 | 913.567.612,50 | 913.567.612,50 |  |
| mutu dan sanitasi | 304.522.537,50 | 60.904.507,50 | 243.618.030,00 | 243.618.030,00 |  |
| asuransi pabrik | 507.537.562,50 | 0,00 | 507.537.562,50 | 507.537.562,50 |  |

Penyusutan pabrik = aset PABRIK + hak guna = 656.647.391,48. Beban kapasitas menganggur = Σ (tetap − terserap) = **0,00**.

| Produk | Bahan | Upah langsung | Energi | Overhead (alokasi + gerak) | Biaya produksi | WIP akhir | Biaya selesai | Biaya/satuan | HPP | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|
| minyak mentah | 3.471.189.566,70 | 314.146.772,03 | 731.513.018,68 | 2.221.433.793,37 + 575.644.475,47 = 2.797.078.268,84 | 7.313.927.626,25 | 235.933.149,23 | 7.400.416.571,68 | (3.694.681.665,72 + 7.400.416.571,68) ÷ (12.330,8558 + 27.578,6883) = 278.006,1376 | 28.771,9970 × 278.006,1376 = 7.998.791.752,54 | 3.096.306.484,86 |
| gas bumi | 3.978.063.051,31 | 372.822.827,97 | 623.283.139,33 | 2.579.357.303,12 + 579.653.319,58 = 3.159.010.622,69 | 8.133.179.641,30 | 0,00 | 8.133.179.641,30 | (0,00 + 8.133.179.641,30) ÷ (0,0000 + 245.610,6446) = 33.114,1171 | 245.610,6446 × 33.114,1171 = 8.133.179.641,30 | 0,00 |

**Aset minyak dan gas, provisi, mitra (K-39..K-39b)**

- Biaya sumur pengembangan = (25 + 1) × 450.000.000 + 5.000.000.000 = 16.700.000.000,00; belanja = 3.000.000.000,00 + 16.700.000.000,00 + 5.000.000.000,00 + 40% × 2.000.000.000,00 = **25.500.000.000,00** (CAPEX_TOTAL).
- E&E = 29.000.000.000,00 + 3.000.000.000,00 − 0,00 − 12.000.000.000,00 = **20.000.000.000,00**; AdP = 64.600.000.000,00 + 16.700.000.000,00 − 40.000.000.000,00 = 41.300.000.000,00.
- Tarif deplesi = (1.383.775.481.251,83 + 57.800.000.000,00) ÷ 13.945.000 = **103.375,796433**/boe; deplesi = × 143.368,0344 boe = 14.820.784.742,54; beban = 14.820.784.742,54 + 0,00 + 0,00 = **14.820.784.742,54**; dideplesi akhir = 1.383.775.481.251,83 + 57.800.000.000,00 − 14.820.784.742,54 = **1.426.754.696.509,29**; saldo aset = 1.477.375.481.251,83 + 25.500.000.000,00 − 14.820.784.742,54 = 1.488.054.696.509,29.
- Provisi: estimasi NK 139.999.999.999,86; tambah/boe = max(0; 139.999.999.999,86 − 128.251.555.468,00) ÷ 13.945.000 = 842,484369; tambah = × 143.368,0344 = **120.785.328,09**; akresi = 128.251.555.468,00 × 0,6% = 769.509.332,81; saldo = 128.251.555.468,00 + 120.785.328,09 + 769.509.332,81 − 0,00 = **129.141.850.128,89**.
- Mitra: biaya sendiri = Σ biaya produksi + belanja = 40.947.107.267,55; bagian mitra × 0,4 ÷ 0,6 = 27.298.071.511,70; tagihan = × 15% = **4.094.710.726,75**; piutang talangan = × 30 ÷ 31 = 3.962.623.283,96.

**Laba rugi (K-100)**

| Pos | Hitung | Nilai |
|---|---|---|
| Pendapatan bersih | Σ nilai hak | 58.444.587.138,53 |
| Beban pokok | HPP 16.131.971.393,84 + menganggur 0,00 + deplesi 14.820.784.742,54 + provisi 120.785.328,09 + royalti 832.266.407,24 | 31.905.807.871,72 |
| Laba kotor |  | 26.538.779.266,81 |
| Beban penjualan | promosi 20.301.502,50 + SDM JUAL 62.976.960,00 + penyusutan JUAL 0,00 + kerugian piutang -3.862.982,99 (= 250.540.639,16 − 254.403.622,15) | 79.415.479,51 |
| Beban umum | beban tunai 482.160.684,38 + SDM UMUM 429.141.600,00 + penyusutan UMUM 33.333.333,33 + imbalan 60.000.000,00 + amortisasi 175.000.000,00 | 1.179.635.617,71 |
| Lain-lain | laba lepas -356.250.000,00 + input 0,00 | -356.250.000,00 |
| Laba usaha |  | 24.923.478.169,60 |
| Penyusutan total | aset tetap 377.083.333,33 + hak guna 312.897.391,48 + beban aset migas 14.820.784.742,54 | 15.510.765.467,36 |
| EBITDA |  | 40.434.243.636,96 |
| Beban keuangan | bunga KI 360.000.000,00 + bunga RK 0,00 + bunga sewa 71.595.373,96 + akresi 769.509.332,81 − pdpt bunga 150.000.000,00 | 1.051.104.706,76 |
| Laba sebelum pajak |  | 23.872.373.462,83 |
| PPh | PKP kumulatif 58.350.080.212,55 × 40% = 23.340.032.085,02 − bulan lalu | 9.748.949.385,13 |
| Laba bersih |  | 14.123.424.077,70 |

**Neraca dan arus kas (K-95..K-103)**

| Pos | Hitung | Nilai |
|---|---|---|
| Piutang usaha | 32.367.590.283,45 × 30 ÷ 31 + 17.722.005.590,51 × 30 ÷ 31 + 8.444.014.428,42 × 15 ÷ 31 | 52.559.615.891,78 |
| Aset modal kerja | piutang − cadangan 250.540.639,16 + persediaan 4.502.556.864,55 + aset kontrak 2.054.981.360,58 + talangan 3.962.623.283,96 + prepaid 1.575.000.000,00 | 64.404.236.761,70 |
| Liabilitas modal kerja | utang bahan 7.091.558.511,72 + utang lain 6.491.060.898,33 + uang muka 2.329.800.648,56 + akrual 1.078.569.047,17 + THR 0,00 + gaji 211.519.959,68 + BPJS 34.749.083,87 + imbalan 6.100.000.000,00 + PPh 5.340.032.085,02 + provisi 129.141.850.128,89 + liab kontrak 125.222.571,83 + royalti 805.419.103,78 | 159.063.600.788,85 |
| Arus kas operasi | laba bersih + penyusutan 15.510.765.467,36 − laba lepas − Δ aset MK -2.483.568.819,79 + Δ liab MK -2.646.448.823,04 | 29.827.559.541,81 |
| Arus kas investasi | hasil 1.100.000.000,00 − capex aset tetap 0,00 − belanja migas 25.500.000.000,00 − Δ kas dibatasi 445.147.330,45 | -24.845.147.330,45 |
| Pendanaan sebelum RK | − angsuran 2.000.000.000,00 − pokok sewa 278.404.626,04 − dividen 40.000.000.000,00 | -42.278.404.626,04 |
| Rekening koran | kas sebelum RK 3.428.680.737,86 vs minimum 20.000.000.000,00; saldo RK awal 0,00 | 16.571.319.262,14 |
| Kas akhir | 40.724.673.152,55 + 29.827.559.541,81 + -24.845.147.330,45 + -25.707.085.363,91 (cek metode langsung: 20.000.000.000,00) | 20.000.000.000,00 |
| Jumlah aset | kas + MK + aset tetap neto 19.162.500.000,00 + AdP 0,00 + hak guna 6.883.742.612,61 + aset migas 1.488.054.696.509,29 + kas dibatasi 64.570.925.064,45 | 1.663.076.100.948,04 |
| Jumlah liabilitas | MK + KI 34.000.000.000,00 + RK 16.571.319.262,14 + sewa 6.881.132.769,53 | 216.516.052.820,51 |
| Ekuitas | modal 300.000.000.000,00 + saldo laba 1.146.560.048.127,53 | 1.446.560.048.127,53 |

## 4. Lapis umum pendukung

| Bulan | Penyusutan per aset | Sewa: PV / bunga / bayar / liab akhir / penyusutan | Prepaid: amortisasi / saldo |
|---|---|---|---|
| 2027-01 | kendaraan dan alat berat lapangan: 250.000.000,00; perangkat lunak reservoir: 0,00; kendaraan kantor: 21.875.000,00; peralatan kantor: 33.333.333,33 | 0,00 / 0,00 / 0,00 / 0,00 / 0,00 | 175.000.000,00 / 1.925.000.000,00 |
| 2027-02 | kendaraan dan alat berat lapangan: 250.000.000,00; perangkat lunak reservoir: 93.750.000,00; kendaraan kantor: 21.875.000,00; peralatan kantor: 33.333.333,33 | 7.509.537.395,57 / 0,00 / 350.000.000,00 / 7.159.537.395,57 / 312.897.391,48 | 175.000.000,00 / 1.750.000.000,00 |
| 2027-03 | kendaraan dan alat berat lapangan: 250.000.000,00; perangkat lunak reservoir: 93.750.000,00; kendaraan kantor: 0,00; peralatan kantor: 33.333.333,33 | 7.509.537.395,57 / 71.595.373,96 / 350.000.000,00 / 6.881.132.769,53 / 312.897.391,48 | 175.000.000,00 / 1.575.000.000,00 |

Pelepasan kendaraan kantor Maret: hasil 1.100.000.000,00 − (harga 2.400.000.000,00 − akum 943.750.000,00) = -356.250.000,00. PPN keluaran, PPN masukan, dan saldo PPN nol (porsi kena PPN kosong; porsi PPN masukan 0).

## 5. Ringkasan kunci (dibulatkan)

| Pos | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| L1.15.PENDAPATAN | 53.947.835.346 | 53.131.826.241 | 58.444.587.139 |
| L1.15.HPP | 31.297.662.698 | 38.263.508.226 | 31.905.807.872 |
| L1.15.EBIT | 21.395.635.313 | 13.603.360.565 | 24.923.478.170 |
| L1.15.LSP | 20.377.635.313 | 12.600.071.437 | 23.872.373.463 |
| L1.15.LABA_BERSIH | 12.026.581.188 | 7.360.042.862 | 14.123.424.078 |
| L1.15.KAS | 45.788.354.119 | 40.724.673.153 | 20.000.000.000 |
| L1.15.TOTAL_ASET | 1.659.101.166.475 | 1.677.306.211.057 | 1.663.076.100.948 |
| L1.15.TOTAL_LIAB | 194.024.585.287 | 204.869.587.007 | 216.516.052.821 |
| L1.15.EKUITAS | 1.465.076.581.188 | 1.472.436.624.050 | 1.446.560.048.128 |
| L1.15.AK_OPERASI | 38.729.114.833 | 28.771.336.053 | 29.827.559.542 |
| L1.15.AK_INVESTASI | -30.940.760.714 | -31.485.017.020 | -24.845.147.330 |
| L1.15.AK_PENDANAAN | -2.000.000.000 | -2.350.000.000 | -25.707.085.364 |
| L1.13.UTANG_PPH | 2.351.054.125 | 1.591.082.700 | 5.340.032.085 |

## 6. Akun TB pengurang beban `BIAYA_DISERAP` (revisi 11, O.2)

Arus bulan = −(upah langsung K-33 + energi proses K-28 + overhead per produk K-32), semua produk paket ini. Saldo TB = jumlah sejak Januari, tanpa saldo pembuka.

| Bulan | Upah langsung | Energi proses | Overhead: alokasi pool terserap | Overhead: mengikuti kegiatan | Biaya konversi bulan ini | Saldo `BIAYA_DISERAP` |
|---|---|---|---|---|---|---|
| 2027-01 | 686.969.600,00 | 829.643.117,52 | 3.083.342.630,59 | 741.091.794,56 | 5.341.047.142,67 | -5.341.047.143 |
| 2027-02 | 686.969.600,00 | 1.237.371.436,96 | 5.994.438.641,48 | 1.036.905.583,08 | 8.955.685.261,52 | -14.296.732.404 |
| 2027-03 | 686.969.600,00 | 1.354.796.158,01 | 4.800.791.096,48 | 1.155.297.795,05 | 7.997.854.649,55 | -22.294.587.054 |

Pemeriksaan silang: biaya SDM kelompok LANGSUNG + energi proses + kesepuluh pool + bagian mengikuti kegiatan − beban kapasitas menganggur.

| Bulan | SDM LANGSUNG | Energi proses | Kesepuluh pool | Mengikuti kegiatan | Menganggur | Hasil |
|---|---|---|---|---|---|---|
| 2027-01 | 686.969.600,00 | 829.643.117,52 | 4.055.970.250,00 | 741.091.794,56 | 972.627.619,41 | 5.341.047.142,67 |
| 2027-02 | 686.969.600,00 | 1.237.371.436,96 | 5.994.438.641,48 | 1.036.905.583,08 | 0,00 | 8.955.685.261,52 |
| 2027-03 | 686.969.600,00 | 1.354.796.158,01 | 4.800.791.096,48 | 1.155.297.795,05 | 0,00 | 7.997.854.649,55 |

Kontrol TB (pecahan penuh, di `tulis.py`): jumlah akun neraca nol, dan jumlah akun laba rugi = −laba bersih kumulatif + saldo `IDLE`, tiap bulan. Akun `SALDO_LABA` tidak ditulis di kunci dan hanya ditambahkan di dalam kontrol (saldo neraca akhir bulan). Akun hak bahan (`K3_HAK_BAHAN`, `K3_BEBAN_HAK_BAHAN`) nol dan tidak ditulis.

