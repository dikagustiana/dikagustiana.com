# KUNCI PRD-80: kompleks kilang dan pabrik pupuk rekaan (REKAAN)

Disusun buta dari `KONTRAK.md`, `KEBIJAKAN.md` PRD-80, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, masukan yang sudah ditetapkan di `masukan/` (dibaca apa adanya, tidak diubah), serta pola hitung lapis umum PRD-01. Tidak ada rumus registry, skrip mesin, isi paket, atau keluaran mesin yang dibaca. Semua angka rekaan.

Hitungan memakai pecahan penuh (K-01); angka di dokumen ini dibulatkan untuk dibaca (ribuan titik, desimal koma), dan hanya `kunci.csv` (rupiah) serta `kunci_rinci.csv` (6 desimal) yang dibulatkan saat ditulis. Skrip: `/home/claude/skenario_prd80/kunci/hitung.py`, `tulis.py`, `kunci_md.py`. Tafsiran ada di `CATATAN-PENYUSUN.md`.

## 1. Cerita bisnis

Sebuah kompleks rekaan berisi kilang dan pabrik pupuk. **Unit proses utama** (180 ton/jam) mengolah umpan gabungan menjadi tiga produk gabungan (produk ringan 30%, tengah 40%, berat 22%), dua produk ikutan (belerang dan gas sisa terjual), dan susut/suar bakar. Hasilnya lewat **blending dan tangki penerima** (rendemen 0,997). **Unit amonia dan urea** mengolah gas umpan (22 mmbtu per ton masuk) menjadi pupuk urea (rendemen 0,98). Kilang juga menjual **jasa olah** umpan milik pelanggan (Rp950.000 per ton). Produk tengah dan urea sebagian dijual ke **pemerintah penugasan** pada HET ditambah klaim subsidi yang dihitung dari biaya per ton bulan itu. Harga komersial mengikuti harga acuan USD. Februari ada **turnaround** 10 hari di ketiga unit: faktor operasi turun, katalis baru dipasang (Rp45 M), inspeksi besar dikapitalisasi (Rp60 M) dan inspeksi lama dihapus (Rp3 M), pengambilan gas di bawah volume minimum sehingga timbul pembayaran ambil-atau-bayar, dan sebagian overhead tetap tidak terserap. Tangki timbun baru siap Februari, gudang pupuk disewa mulai Februari, truk tangki dijual Maret, THR dibayar Maret, dividen Maret. Provisi pembongkaran bertambah tiap bulan dan ada realisasi pembongkaran Maret.

## 2. Angka masukan dalam bahasa biasa

| Bulan | Hari | Kurs | Indeks inflasi | Indeks upah | Faktor operasi | Hari henti turnaround | Umpan jasa olah (ton) | Urea (ton) |
|---|---|---|---|---|---|---|---|---|
| 2027-01 | 31 | 16.200 | 1,005000 | 1,0500 | 0,92 | 0 | 25.000 | 25.000 |
| 2027-02 | 28 | 16.300 | 1,010025 | 1,0500 | 0,80 | 10 | 15.000 | 11.500 |
| 2027-03 | 31 | 16.250 | 1,015075 | 1,0500 | 0,90 | 0 | 25.000 | 24.000 |

| Produk | Hasil % | Acuan USD (2027-01 / 2027-02 / 2027-03) | Premi USD | Penyesuaian | Potongan | Klaim mutu | Biaya olah lanjut | HET | Margin subsidi | Hari stok (2027-01 / 2027-02 / 2027-03) | Susut tangki | Hari WIP | Kimia/ton | Olah ulang | Luas |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| produk ringan | 30,00% | 760 / 775 / 770 | 15 | -1,00% | 0,00% | 0,10% | 400.000 | kosong | 0,00% | 15 / 7 / 8 | 0,20% | 1,00 | 1,50 | 0,00% | 3 |
| produk tengah | 40,00% | 740 / 750 / 745 | 20 | -1,00% | 1,00% | 0,00% | 250.000 | 9.000.000 | 5,00% | 20 / 9 / 10 | 0,10% | 1,00 | 1,00 | 0,50% | 4 |
| produk berat | 22,00% | 500 / 490 / 505 | -15 | -1,00% | 1,50% | 0,30% | 100.000 | kosong | 0,00% | 15 / 7 / 8 | 0,05% | 1,50 | 0,50 | 1,00% | 2 |
| pupuk urea | 0,00% | 380 / 390 / 385 | 5 | 0,00% | 0,00% | 0,00% | 0 | 2.250.000 | 10,00% | 10 / 3 / 5 | 0,10% | 0,50 | 2,00 | 0,00% | 5 |
| jasa olah umpan pelanggan | 0,00% | 0 / 0 / 0 | 0 | 0,00% | 0,00% | 0,00% | 0 | kosong | 0,00% | 0 / 0 / 0 | 0,00% | 0,00 | 0,80 | 0,00% | 1 |

Porsi kanal: ringan dan berat 100% komersial; tengah 60% komersial / 40% pemerintah; urea 30% / 70%; jasa olah 100% pelanggan jasa olah. Koreksi verifikasi subsidi 2%. Ongkos distribusi: komersial Rp150.000, pemerintah Rp400.000 per ton. Tarif olah Rp950.000 per ton.

Unit: henti di luar turnaround 3% / 2% / 4%, 3 giliran × 8 jam × 1 lini, kapasitas 180 / 300 / 40 ton per jam. Jam mesin per ton masuk: unit utama 0,005555555556 × bobot unit utama; blending 0,003333333333; unit pupuk 0,025 (urea). Jam orang: 0,06 × bobot / 0,015 / 0,2. Kapasitas normal 85%.

Bahan: umpan olah = Rp250.000 + (acuan umpan 545 / 555 / 550 USD − 8 USD) × kurs, stok 15 hari; gas umpan 6,5 USD × kurs, tanpa stok; katalis dan bahan kimia Rp25.000, stok 45 hari. Energi: gas bakar 0,9 mmbtu dan listrik 35 kWh per ton masuk unit utama × bobot unit utama, gas bakar 5 mmbtu per ton masuk unit pupuk; gas bakar 6,5 USD × kurs, listrik Rp1.500/kWh, keduanya × indeks inflasi.

Produk ikutan: belerang (0,3% / 0,6% / 1,5% dari ton masuk unit utama ringan/tengah/berat; harga 2,40 / 2,45 / 2,50 juta; biaya jual 8%; stok 20 hari), gas sisa terjual (3% untuk ketiganya; 3,8 juta; biaya jual 4%; tanpa stok).

Pool overhead dasar per bulan (× indeks inflasi): listrik 3 M, air 1,5 M, pemeliharaan mesin 4 M (+ turnaround dibebankan 9 M Februari), bangunan 0,8 M, limbah/emisi 1,2 M, mutu 1 M, asuransi 2,2 M. Tarif per jam mesin: listrik 1.200.000, air 250.000, pemeliharaan 900.000. Porsi variabel: SDM tidak langsung 10%, listrik 60%, air 50%, pemeliharaan mesin 50%, mutu 20%.

Aset kelolaan engine awal: katalis 40 M, turnaround 6 M, hak ambil-atau-bayar 2 M. Volume minimum gas 16.000 mmbtu/hari × 90%; 80% kekurangan masih dapat diambil. Umur katalis tersisa (ton umpan) 1.100.000 / 1.600.000 / 1.550.000; bulan ke turnaround berikutnya 2 / 48 / 47; gas susulan diambil 5.000 / 0 / 30.000 dari sisa 20.000 / 190.000 / 185.000. Provisi pembongkaran awal 140 M; estimasi 600 M × 0,25; 240 bulan; akresi 0,5% per bulan; realisasi Maret 0,6 M.

SDM: jumlah orang LANGSUNG 76, TIDAK_LANGSUNG 30, STAF_PABRIK 25, JUAL 10, UMUM 30; upah naik 5% Januari; lembur LANGSUNG 10%, TIDAK_LANGSUNG 5%; THR Maret, bonus Desember; BPJS 4% (batas 12 jt), 3,7%, 0,24%, 0,3%, 2% (batas 10 jt). Aset tetap: peralatan kilang 2.400 M (akum 900 M, 300 bulan), tangki baru (belanja 20 M Januari dan 15 M Februari, 240 bulan), truk tangki 30 M (akum 12 M, 96 bulan, sisa 3 M, dijual Maret 15 M), peralatan kantor 6 M (akum 3 M, 36 bulan). Sewa gudang 1,5 M per bulan di muka, 24 bulan, 12% setahun. Pinjaman 1.500 M bunga 10%, angsuran 25 M; rekening koran 12%, plafon 800 M, kas minimum 200 M. PPN 11% (porsi masukan 90%), PPh 22%, koreksi fiskal 2 M, PPh 25 25 M per bulan.

## 3. Langkah hitung per bulan

### 2027-01

**K-20 / K-10 kapasitas dan umpan.**
- unit proses utama: henti 0,030000; jam tersedia = 31 × 3 × 8 × 1 × (1 − 0,030000) = 721,6800; kapasitas = 129.902,40 ton.
- blending dan tangki penerima: henti 0,020000; jam tersedia = 31 × 3 × 8 × 1 × (1 − 0,020000) = 729,1200; kapasitas = 218.736,00 ton.
- unit amonia dan urea: henti 0,040000; jam tersedia = 31 × 3 × 8 × 1 × (1 − 0,040000) = 714,2400; kapasitas = 28.569,60 ton.
- Umpan gabungan diolah = 129.902,40 × 0,92 − 25.000 = **94.510,2080** ton.

**K-11 / K-24 harga komersial, NRV titik pisah, bobot.**
- produk ringan: harga komersial = (760,00 + 15,00) × 16.200 × (1 + -0,0100) = 12.429.450,00; NRV = 12.029.450,00; bobot = 12.029.450,00 × 0,92 ÷ 10.073.641,60 = **1,098619**
- produk tengah: harga komersial = (740,00 + 20,00) × 16.200 × (1 + -0,0100) = 12.188.880,00; NRV = 11.938.880,00; bobot = 11.938.880,00 × 0,92 ÷ 10.073.641,60 = **1,090347**
- produk berat: harga komersial = (500,00 + -15,00) × 16.200 × (1 + -0,0100) = 7.778.430,00; NRV = 7.678.430,00; bobot = 7.678.430,00 × 0,92 ÷ 10.073.641,60 = **0,701251**
- pupuk urea: harga komersial = (380,00 + 5,00) × 16.200 × (1 + 0,0000) = 6.237.000,00; bobot 1
- jasa olah umpan pelanggan: harga komersial = (0,00 + 0,00) × 16.200 × (1 + 0,0000) = 0,00; bobot 1

**K-10 / K-23 / K-21 volume jual, produksi, alur massa.**
| Produk | Jual | Stok awal | Target akhir | Dihapus | Produksi | Stok akhir | Masuk unit utama | Masuk blending | Masuk unit pupuk |
|---|---|---|---|---|---|---|---|---|---|
| produk ringan | 28.353,0624 | 9.000,0000 | 6.431,3652 | 18,0000 | 25.802,4276 | 6.431,3652 | 28.130,5084 | 25.880,0678 | 0,0000 |
| produk tengah | 37.804,0832 | 11.000,0000 | 11.433,5381 | 11,0000 | 38.248,6213 | 11.433,5381 | 41.699,6874 | 38.363,7124 | 0,0000 |
| produk berat | 20.792,2458 | 8.000,0000 | 4.716,3345 | 4,0000 | 17.512,5802 | 4.716,3345 | 19.092,6913 | 17.565,2760 | 0,0000 |
| pupuk urea | 25.000,0000 | 8.000,0000 | 3.709,6774 | 8,0000 | 20.717,6774 | 3.709,6774 | 0,0000 | 21.140,4872 | 21.140,4872 |
| jasa olah umpan pelanggan | 25.000,0000 | 0,0000 | 0,0000 | 0,0000 | 25.000,0000 | 0,0000 | 25.000,0000 | 25.000,0000 | 0,0000 |

Target = jual bulan berikut × hari stok ÷ 31; dihapus = stok awal × susut; produksi = jual + target + dihapus − stok awal; masuk tahap = produksi ÷ hasil kali rendemen tahap itu sampai hilir (joint 0,92 × 0,997; urea 0,98).

**K-22 / K-31 jam dan utilisasi.**
| Unit | Jam mesin | Jam orang | Jam tersedia | Utilisasi |
|---|---|---|---|---|
| unit proses utama | 637,5591 | 6.885,6382 | 721,6800 | 0,883437 |
| blending dan tangki penerima | 426,4985 | 1.919,2432 | 729,1200 | 0,584950 |
| unit amonia dan urea | 528,5122 | 4.228,0974 | 714,2400 | 0,739964 |

Utilisasi penentu 0,883437; faktor serap = min(1; 0,883437 ÷ 0,85) = **1,000000**.

**K-23a / K-23b produk ikutan.**
- belerang: terbentuk 620,9800 ton; NRV = 2.400.000 × (1 − 8,00%) = 2.208.000; nilai masuk 1.371.123.883,92; target 211,9447; terjual = max(0; 1.500,0000 + 620,9800 − 211,9447) = 1.909,0354; rata-rata = (3.300.000.000,00 + 1.371.123.883,92) ÷ (1.500,0000 + 620,9800) = 2.202.342,24; HPP 4.204.349.198,29; pendapatan 4.581.684.854,18; biaya jual 366.534.788,33; saldo akhir 466.774.685,63.
- gas sisa terjual: terbentuk 2.667,6866 ton; NRV = 3.800.000 × (1 − 4,00%) = 3.648.000; nilai masuk 9.731.720.773,03; target 0,0000; terjual = max(0; 0,0000 + 2.667,6866 − 0,0000) = 2.667,6866; rata-rata = (0,00 + 9.731.720.773,03) ÷ (0,0000 + 2.667,6866) = 3.648.000,00; HPP 9.731.720.773,03; pendapatan 10.137.209.138,57; biaya jual 405.488.365,54; saldo akhir 0,00.
Kredit per produk: produk ringan 3.264.939.331,55; produk tengah 5.116.051.246,89; produk berat 2.721.854.078,50; pupuk urea 0,00; jasa olah umpan pelanggan 0,00.

**K-24..K-27 bahan.**
| Bahan | Pakai | Target akhir | Stok awal | Beli | Harga | Beli Rp | Rata-rata | Pakai Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| umpan olah | 89.399,4130 | 22.042,3119 | 50.000,0000 | 61.441,7250 | 8.949.400,00 | 549.866.573.419,84 | 8.972.102,4483 | 802.100.692.574,99 | 197.765.880.844,85 |
| gas umpan | 465.090,7176 | 0,0000 | 0,0000 | 465.090,7176 | 105.300,00 | 48.974.052.560,90 | 105.300,0000 | 48.974.052.560,90 | 0,00 |
| katalis dan bahan kimia penolong | 147.143,9076 | 111.109,0893 | 200.000,0000 | 58.252,9968 | 25.000,00 | 1.456.324.920,72 | 24.225,5656 | 3.564.644.387,66 | 2.691.680.533,06 |

Umpan per produk = input produksi × bobot × (1 − olah ulang); gas = input produksi urea × 22; kimia = produksi × resep.

**K-29..K-32 pool overhead.**
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 303.319.380,00 | 30.331.938,00 | 272.987.442,00 | 272.987.442,00 | 0,00 |
| staf pabrik | 651.760.000,00 | 0,00 | 651.760.000,00 | 651.760.000,00 | 0,00 |
| penyusutan pabrik | 8.000.000.000,00 | 0,00 | 8.000.000.000,00 | 8.000.000.000,00 | 0,00 |
| listrik pabrik | 3.015.000.000,00 | 1.809.000.000,00 | 1.206.000.000,00 | 1.206.000.000,00 | 1.920.639.117,19 |
| air dan utilitas | 1.507.500.000,00 | 753.750.000,00 | 753.750.000,00 | 753.750.000,00 | 400.133.149,41 |
| pemeliharaan mesin | 4.020.000.000,00 | 2.010.000.000,00 | 2.010.000.000,00 | 2.010.000.000,00 | 1.440.479.337,89 |
| pemeliharaan bangunan | 804.000.000,00 | 0,00 | 804.000.000,00 | 804.000.000,00 | 0,00 |
| rumah tangga pabrik | 1.206.000.000,00 | 0,00 | 1.206.000.000,00 | 1.206.000.000,00 | 0,00 |
| mutu dan sanitasi | 1.005.000.000,00 | 201.000.000,00 | 804.000.000,00 | 804.000.000,00 | 0,00 |
| asuransi pabrik | 2.211.000.000,00 | 0,00 | 2.211.000.000,00 | 2.211.000.000,00 | 0,00 |

Bagian mengikuti kegiatan = tarif × jam mesin total 1.592,5697 × 1,005000. Beban kapasitas menganggur = jumlah tetap − terserap = **0,00**.

**K-28, K-33, K-34, K-35 biaya produk.**
| Produk | Bahan | Upah langsung | Energi | Overhead | Kredit ikutan | Biaya produksi | WIP akhir | Biaya selesai | Biaya/ton | HPP | Susut | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| produk ringan | 278.217.849.765,98 | 206.373.308,72 | 4.574.093.455,36 | 4.383.246.253,20 | 3.264.939.331,55 | 284.116.623.451,70 | 9.165.052.369,41 | 304.951.571.082,29 | 11.606.994,09 | 329.093.827.759,68 | 208.925.893,65 | 74.648.817.428,95 |
| produk tengah | 406.822.829.424,60 | 304.016.058,57 | 6.729.426.696,68 | 6.443.085.522,55 | 5.116.051.246,89 | 415.183.306.455,51 | 13.393.009.885,66 | 441.790.296.569,85 | 11.427.534,05 | 432.007.448.115,28 | 125.702.874,58 | 130.657.145.579,99 |
| produk berat | 119.136.351.552,17 | 98.176.963,10 | 1.981.624.037,38 | 2.301.694.769,09 | 2.721.854.078,50 | 120.795.993.243,24 | 5.844.967.415,00 | 129.951.025.828,24 | 7.382.672,56 | 153.502.342.204,74 | 29.530.690,23 | 34.819.152.933,27 |
| pupuk urea | 49.977.847.468,45 | 418.290.199,30 | 11.186.118.823,57 | 9.653.263.294,13 | 0,00 | 71.235.519.785,44 | 1.148.959.996,54 | 74.086.559.788,90 | 3.499.118,62 | 87.477.965.506,69 | 27.992.948,96 | 12.980.601.333,25 |
| jasa olah umpan pelanggan | 484.511.312,36 | 172.554.190,31 | 3.700.158.750,00 | 3.703.541.145,52 | 0,00 | 8.060.765.398,19 | 0,00 | 8.060.765.398,19 | 322.430,62 | 8.060.765.398,19 | 0,00 | 0,00 |

Biaya/ton = (saldo jadi awal + biaya selesai) ÷ (stok awal + produksi). Harga gas bakar 105.300 × indeks.

**K-39 / K-39a aset kelolaan engine dan provisi.**
- Ambil-atau-bayar: minimum = 16.000 × 31 × 0,9 = 446.400; gas diambil 465.090,7176; kekurangan 0,0000; bayar 0,00; hangus 0,00; pemakaian hak = (2.000.000.000,00 + 0,00 − 0,00) × 5.000 ÷ 20.000 = 500.000.000,00; saldo hak 1.500.000.000,00.
- Katalis: (40.000.000.000,00 + 0,00) × 94.510,2080 ÷ 1.100.000 = 3.436.734.836,36; saldo 36.563.265.163,64.
- Turnaround: (6.000.000.000,00 + 0,00) ÷ 2 = 3.000.000.000,00; dihapus 0,00; saldo 3.000.000.000,00.
- Belanja 0,00; beban (deplesi total) 6.936.734.836,36; saldo aset engine 48.000.000.000,00 + 0,00 − 6.936.734.836,36 = **41.063.265.163,64**.
- Provisi: penambahan = max(0; 150.000.000.000 − 140.000.000.000,00) ÷ 240 = 41.666.666,67; akresi = 140.000.000.000,00 × 0,5% = 700.000.000,00; realisasi 0,00; saldo **140.741.666.666,67**.

**K-12..K-16 pendapatan.**
| Produk | Kanal | Volume | Harga | Kotor | Potongan | Klaim | Neto |
|---|---|---|---|---|---|---|---|
| produk ringan | pembeli komersial | 28.353,0624 | 12.429.450,00 | 352.412.971.447,68 | 0,00 | 352.412.971,45 | 352.060.558.476,23 |
| produk tengah | pembeli komersial | 22.682,4499 | 12.188.880,00 | 276.473.660.180,89 | 2.764.736.601,81 | 0,00 | 273.708.923.579,08 |
| produk tengah | pemerintah penugasan | 15.121,6333 | 11.998.910,76 | 181.443.128.208,42 | 0,00 | 906.968.573,77 | 180.536.159.634,65 |
| produk berat | pembeli komersial | 20.792,2458 | 7.778.430,00 | 161.731.028.186,96 | 2.425.965.422,80 | 485.193.084,56 | 158.819.869.679,59 |
| pupuk urea | pembeli komersial | 7.500,0000 | 6.237.000,00 | 46.777.500.000,00 | 0,00 | 0,00 | 46.777.500.000,00 |
| pupuk urea | pemerintah penugasan | 17.500,0000 | 3.849.030,48 | 67.358.033.440,15 | 0,00 | 559.660.668,80 | 66.798.372.771,35 |
| jasa olah umpan pelanggan | pelanggan jasa olah | 25.000,0000 | 950.000,00 | 23.750.000.000,00 | 0,00 | 0,00 | 23.750.000.000,00 |

Klaim subsidi per ton: produk tengah = max(0; 11.427.534,05 × (1 + 5,00%) − 9.000.000) = 2.998.910,76; pupuk urea = max(0; 3.499.118,62 × (1 + 10,00%) − 2.250.000) = 1.599.030,48.
Pendapatan bersih = neto 1.102.451.384.140,90 + produk ikutan 14.718.893.992,75 = **1.117.170.278.133,65**.

**K-37 beban pokok.** HPP produk 1.010.142.348.984,58 + kapasitas menganggur 0,00 + susut 392.152.407,43 + HPP ikutan 13.936.069.971,33 + beban aset engine 6.936.734.836,36 + penambahan provisi 41.666.666,67 = **1.031.448.972.866,37**.

**K-44 beban penjualan.** Promosi 50.250.000,00 + SDM JUAL 197.228.000,00 + penyusutan JUAL 281.250.000,00 + kerugian piutang -236.922.472,69 (cadangan 3.338.077.527,31 − 3.575.000.000,00) + distribusi 24.947.817.024,00 + biaya jual ikutan 772.023.153,88 = **26.011.645.705,19**.

**K-45 beban umum.** Beban tunai 984.900.000,00 + SDM UMUM 896.368.800,00 + penyusutan UMUM 166.666.666,67 + imbalan kerja 150.000.000,00 + amortisasi dibayar di muka 833.333.333,33 = **3.031.268.800,00**.

**K-100 lain-lain, keuangan, laba.** Lain-lain = laba pelepasan 0,00 + input 0,00 = 0,00. Laba usaha 56.678.390.762,10. Keuangan = bunga pinjaman 12.500.000.000,00 + rekening koran 0,00 + bunga sewa 0,00 + akresi 700.000.000,00 − pendapatan bunga 500.000.000,00 = 12.700.000.000,00. Laba sebelum pajak 43.978.390.762,10.

**K-83 PPh.** Penghasilan kena pajak kumulatif 45.978.390.762,10; PPh tahun berjalan 10.115.245.967,66; beban bulan ini 10.115.245.967,66; laba bersih **33.863.144.794,43**. Utang PPh = 0,00 + 10.115.245.967,66 − 25.000.000.000,00 = **-14.884.754.032,34**.

**K-80..K-82 PPN.** Keluaran = (1.102.451.384.140,90 + 14.718.893.992,75) × 11% = 122.888.730.594,70. Dasar masukan = bahan 600.296.950.901,46 + non-bahan 72.456.163.545,36 + capex 20.000.000.000,00 + belanja engine 0,00; PPN masukan × 11% × 90% = 68.582.558.330,24. Setoran 20.000.000.000,00. Saldo = 20.000.000.000,00 + 122.888.730.594,70 − 68.582.558.330,24 − 20.000.000.000,00 = **54.306.172.264,47**.
Dasar non-bahan = beban umum tunai 984.900.000,00 + pool tunai 4–10 17.529.751.604,49 + energi 28.171.421.762,99 + promosi 50.250.000,00 + beban penjualan khusus engine 25.719.840.177,88.

**K-90..K-96 modal kerja.**
- Piutang: pembeli komersial 831.366.851.734,90 × 1,11 × 30 ÷ 31 = 893.048.908.476,53; pemerintah penugasan 247.334.532.406,00 × 1,11 × 60 ÷ 31 = 531.370.318.007,72; pelanggan jasa olah 23.750.000.000,00 × 1,11 × 30 ÷ 31 = 25.512.096.774,19.
- Utang bahan 600.296.950.901,46 × 1,099 × 30 ÷ 31 = 638.444.853.910,36; utang lain 72.456.163.545,36 × 1,099 × 30 ÷ 31 = 77.060.635.873,89; akrual (984.900.000,00 + 17.529.751.604,49 + 28.171.421.762,99) × 5 ÷ 31 = 7.530.011.833,47.
- THR 6.709.562.500,00, bonus 209.562.500,00, utang gaji 421.617.338,71, utang BPJS 69.333.677,42, imbalan kerja 25.150.000.000,00, provisi engine 140.741.666.666,67.
- Persediaan: bahan 200.457.561.377,91 + WIP 29.551.989.666,61 + jadi 253.105.717.275,46 + ikutan 466.774.685,63; dibayar di muka 9.166.666.666,67.
- Aset modal kerja **1.939.341.955.403,40**; liabilitas modal kerja (termasuk PPN 54.306.172.264,47 dan PPh -14.884.754.032,34 bertanda) **935.758.662.532,63**.

**K-103 arus kas.** Operasi = laba bersih 33.863.144.794,43 + penyusutan total 15.384.651.503,03 − laba pelepasan 0,00 − kenaikan aset MK -387.983.044.596,60 + kenaikan liabilitas MK -246.250.337.467,37 = **190.980.503.426,70**. Investasi = hasil jual 0,00 − capex 20.000.000.000,00 − belanja engine 0,00 = **-20.000.000.000,00**. Pendanaan = −angsuran 25.000.000.000,00 − pokok sewa 0,00 − dividen 0,00 + rekening koran 0,00 = **-25.000.000.000,00**. Kas akhir = 350.000.000.000,00 + 145.980.503.426,70 = **495.980.503.426,70** (metode langsung: 495.980.503.426,70).

**K-102 neraca.** Aset = kas 495.980.503.426,70 + MK 1.939.341.955.403,40 + aset tetap neto 1.512.552.083.333,33 + AdP 20.000.000.000,00 + hak guna 0,00 + aset engine 41.063.265.163,64 = **4.008.937.807.327,07**. Liabilitas = MK 935.758.662.532,63 + pinjaman 1.475.000.000.000,00 + rekening koran 0,00 + sewa 0,00 = 2.410.758.662.532,63; ekuitas = modal 1.500.000.000.000,00 + saldo laba 98.179.144.794,43 = 1.598.179.144.794,43; jumlah **4.008.937.807.327,07**.

### 2027-02

**K-20 / K-10 kapasitas dan umpan.**
- unit proses utama: henti 0,387143; jam tersedia = 28 × 3 × 8 × 1 × (1 − 0,387143) = 411,8400; kapasitas = 74.131,20 ton.
- blending dan tangki penerima: henti 0,377143; jam tersedia = 28 × 3 × 8 × 1 × (1 − 0,377143) = 418,5600; kapasitas = 125.568,00 ton.
- unit amonia dan urea: henti 0,397143; jam tersedia = 28 × 3 × 8 × 1 × (1 − 0,397143) = 405,1200; kapasitas = 16.204,80 ton.
- Umpan gabungan diolah = 74.131,20 × 0,80 − 15.000 = **44.304,9600** ton.

**K-11 / K-24 harga komersial, NRV titik pisah, bobot.**
- produk ringan: harga komersial = (775,00 + 15,00) × 16.300 × (1 + -0,0100) = 12.748.230,00; NRV = 12.348.230,00; bobot = 12.348.230,00 × 0,92 ÷ 10.238.981,50 = **1,109522**
- produk tengah: harga komersial = (750,00 + 20,00) × 16.300 × (1 + -0,0100) = 12.425.490,00; NRV = 12.175.490,00; bobot = 12.175.490,00 × 0,92 ÷ 10.238.981,50 = **1,094000**
- produk berat: harga komersial = (490,00 + -15,00) × 16.300 × (1 + -0,0100) = 7.665.075,00; NRV = 7.565.075,00; bobot = 7.565.075,00 × 0,92 ÷ 10.238.981,50 = **0,679742**
- pupuk urea: harga komersial = (390,00 + 5,00) × 16.300 × (1 + 0,0000) = 6.438.500,00; bobot 1
- jasa olah umpan pelanggan: harga komersial = (0,00 + 0,00) × 16.300 × (1 + 0,0000) = 0,00; bobot 1

**K-10 / K-23 / K-21 volume jual, produksi, alur massa.**
| Produk | Jual | Stok awal | Target akhir | Dihapus | Produksi | Stok akhir | Masuk unit utama | Masuk blending | Masuk unit pupuk |
|---|---|---|---|---|---|---|---|---|---|
| produk ringan | 13.291,4880 | 6.431,3652 | 6.893,4120 | 12,8627 | 13.766,3976 | 6.893,4120 | 15.008,5011 | 13.807,8210 | 0,0000 |
| produk tengah | 17.721,9840 | 11.433,5381 | 11.817,2777 | 11,4335 | 18.117,1572 | 11.817,2777 | 19.751,8176 | 18.171,6722 | 0,0000 |
| produk berat | 9.747,0912 | 4.716,3345 | 5.055,1688 | 2,3582 | 10.088,2837 | 5.055,1688 | 10.998,5213 | 10.118,6396 | 0,0000 |
| pupuk urea | 11.500,0000 | 3.709,6774 | 2.571,4286 | 3,7097 | 10.365,4608 | 2.571,4286 | 0,0000 | 10.577,0008 | 10.577,0008 |
| jasa olah umpan pelanggan | 15.000,0000 | 0,0000 | 0,0000 | 0,0000 | 15.000,0000 | 0,0000 | 15.000,0000 | 15.000,0000 | 0,0000 |

Target = jual bulan berikut × hari stok ÷ 28; dihapus = stok awal × susut; produksi = jual + target + dihapus − stok awal; masuk tahap = produksi ÷ hasil kali rendemen tahap itu sampai hilir (joint 0,92 × 0,997; urea 0,98).

**K-22 / K-31 jam dan utilisasi.**
| Unit | Jam mesin | Jam orang | Jam tersedia | Utilisasi |
|---|---|---|---|---|
| unit proses utama | 337,4273 | 3.644,2149 | 411,8400 | 0,819317 |
| blending dan tangki penerima | 225,5838 | 1.015,1270 | 418,5600 | 0,538952 |
| unit amonia dan urea | 264,4250 | 2.115,4002 | 405,1200 | 0,652708 |

Utilisasi penentu 0,819317; faktor serap = min(1; 0,819317 ÷ 0,85) = **0,963902**.

**K-23a / K-23b produk ikutan.**
- belerang: terbentuk 328,5142 ton; NRV = 2.450.000 × (1 − 8,00%) = 2.254.000; nilai masuk 740.471.072,56; target 475,1348; terjual = max(0; 211,9447 + 328,5142 − 475,1348) = 65,3241; rata-rata = (466.774.685,63 + 740.471.072,56) ÷ (211,9447 + 328,5142) = 2.233.742,05; HPP 145.917.137,19; pendapatan 160.043.987,82; biaya jual 12.803.519,03; saldo akhir 1.061.328.621,00.
- gas sisa terjual: terbentuk 1.372,7652 ton; NRV = 3.800.000 × (1 − 4,00%) = 3.648.000; nilai masuk 5.007.847.458,06; target 0,0000; terjual = max(0; 0,0000 + 1.372,7652 − 0,0000) = 1.372,7652; rata-rata = (0,00 + 5.007.847.458,06) ÷ (0,0000 + 1.372,7652) = 3.648.000,00; HPP 5.007.847.458,06; pendapatan 5.216.507.768,81; biaya jual 208.660.310,75; saldo akhir 0,00.
Kredit per produk: produk ringan 1.744.017.847,36; produk tengah 2.428.762.501,03; produk berat 1.575.538.182,22; pupuk urea 0,00; jasa olah umpan pelanggan 0,00.

**K-24..K-27 bahan.**
| Bahan | Pakai | Target akhir | Stok awal | Beli | Harga | Beli Rp | Rata-rata | Pakai Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| umpan olah | 45.554,1113 | 49.440,7202 | 22.042,3119 | 72.952,5196 | 9.166.100,00 | 668.690.090.078,44 | 9.121.085,3979 | 415.502.939.615,17 | 450.953.031.308,12 |
| gas umpan | 232.694,0186 | 0,0000 | 0,0000 | 232.694,0186 | 105.950,00 | 24.653.931.272,92 | 105.950,0000 | 24.653.931.272,92 | 0,00 |
| katalis dan bahan kimia penolong | 76.541,8171 | 256.067,8379 | 111.109,0893 | 221.500,5656 | 25.000,00 | 5.537.514.140,98 | 24.741,2983 | 1.893.743.924,64 | 6.335.450.749,40 |

Umpan per produk = input produksi × bobot × (1 − olah ulang); gas = input produksi urea × 22; kimia = produksi × resep.

**K-29..K-32 pool overhead.**
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 303.319.380,00 | 30.331.938,00 | 272.987.442,00 | 263.133.077,52 | 0,00 |
| staf pabrik | 651.760.000,00 | 0,00 | 651.760.000,00 | 628.232.615,19 | 0,00 |
| penyusutan pabrik | 9.486.822.153,97 | 0,00 | 9.486.822.153,97 | 9.144.364.630,62 | 0,00 |
| listrik pabrik | 3.030.075.000,00 | 1.818.045.000,00 | 1.212.030.000,00 | 1.168.277.857,79 | 1.002.877.386,11 |
| air dan utilitas | 1.515.037.500,00 | 757.518.750,00 | 757.518.750,00 | 730.173.661,12 | 208.932.788,77 |
| pemeliharaan mesin | 13.130.325.000,00 | 6.565.162.500,00 | 6.565.162.500,00 | 6.328.171.729,68 | 752.158.039,58 |
| pemeliharaan bangunan | 808.020.000,00 | 0,00 | 808.020.000,00 | 778.851.905,19 | 0,00 |
| rumah tangga pabrik | 1.212.030.000,00 | 0,00 | 1.212.030.000,00 | 1.168.277.857,79 | 0,00 |
| mutu dan sanitasi | 1.010.025.000,00 | 202.005.000,00 | 808.020.000,00 | 778.851.905,19 | 0,00 |
| asuransi pabrik | 2.222.055.000,00 | 0,00 | 2.222.055.000,00 | 2.141.842.739,28 | 0,00 |

Bagian mengikuti kegiatan = tarif × jam mesin total 827,4361 × 1,010025. Beban kapasitas menganggur = jumlah tetap − terserap = **866.227.866,61**.

**K-28, K-33, K-34, K-35 biaya produk.**
| Produk | Bahan | Upah langsung | Energi | Overhead | Kredit ikutan | Biaya produksi | WIP akhir | Biaya selesai | Biaya/ton | HPP | Susut | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| produk ringan | 152.397.554.692,07 | 213.556.830,70 | 2.486.802.185,12 | 5.854.747.884,92 | 1.744.017.847,36 | 159.208.643.745,45 | 5.686.022.990,91 | 162.687.673.123,96 | 11.750.632,67 | 156.183.393.094,83 | 151.145.219,12 | 81.001.952.238,95 |
| produk tengah | 196.555.734.511,76 | 277.793.207,64 | 3.226.953.617,97 | 7.639.090.682,17 | 2.428.762.501,03 | 205.270.809.518,51 | 7.331.100.339,95 | 211.332.719.064,22 | 11.572.988,78 | 205.096.322.019,87 | 132.320.207,75 | 136.761.222.416,59 |
| produk berat | 67.633.588.841,13 | 106.286.745,05 | 1.116.469.203,31 | 3.220.950.148,52 | 1.575.538.182,22 | 70.501.756.755,78 | 3.776.879.826,20 | 72.569.844.344,58 | 7.253.749,88 | 70.702.961.638,07 | 17.105.555,24 | 36.668.930.084,53 |
| pupuk urea | 25.166.841.188,74 | 402.602.213,16 | 5.659.337.939,53 | 12.201.226.926,40 | 0,00 | 43.430.008.267,83 | 775.535.861,93 | 43.803.432.402,44 | 4.034.349,98 | 46.395.024.788,76 | 14.966.137,03 | 10.374.042.809,91 |
| jasa olah umpan pelanggan | 296.895.579,03 | 199.171.723,45 | 2.240.058.695,62 | 5.551.193.739,83 | 0,00 | 8.287.319.737,93 | 0,00 | 8.287.319.737,93 | 552.487,98 | 8.287.319.737,93 | 0,00 | 0,00 |

Biaya/ton = (saldo jadi awal + biaya selesai) ÷ (stok awal + produksi). Harga gas bakar 105.950 × indeks.

**K-39 / K-39a aset kelolaan engine dan provisi.**
- Ambil-atau-bayar: minimum = 16.000 × 28 × 0,9 = 403.200; gas diambil 232.694,0186; kekurangan 170.505,9814; bayar 18.065.108.727,08; hangus 3.613.021.745,42; pemakaian hak = (1.500.000.000,00 + 18.065.108.727,08 − 3.613.021.745,42) × 0 ÷ 190.000 = 0,00; saldo hak 15.952.086.981,66.
- Katalis: (36.563.265.163,64 + 45.000.000.000,00) × 44.304,9600 ÷ 1.600.000 = 2.258.535.750,34; saldo 79.304.729.413,30.
- Turnaround: (3.000.000.000,00 + 60.000.000.000,00) ÷ 48 = 1.312.500.000,00; dihapus 3.000.000.000,00; saldo 58.687.500.000,00.
- Belanja 123.065.108.727,08; beban (deplesi total) 10.184.057.495,76; saldo aset engine 41.063.265.163,64 + 123.065.108.727,08 − 10.184.057.495,76 = **153.944.316.394,96**.
- Provisi: penambahan = max(0; 150.000.000.000 − 140.741.666.666,67) ÷ 240 = 38.576.388,89; akresi = 140.741.666.666,67 × 0,5% = 703.708.333,33; realisasi 0,00; saldo **141.483.951.388,89**.

**K-12..K-16 pendapatan.**
| Produk | Kanal | Volume | Harga | Kotor | Potongan | Klaim | Neto |
|---|---|---|---|---|---|---|---|
| produk ringan | pembeli komersial | 13.291,4880 | 12.748.230,00 | 169.442.946.066,24 | 0,00 | 169.442.946,07 | 169.273.503.120,17 |
| produk tengah | pembeli komersial | 10.633,1904 | 12.425.490,00 | 132.122.600.983,30 | 1.321.226.009,83 | 0,00 | 130.801.374.973,46 |
| produk tengah | pemerintah penugasan | 7.088,7936 | 12.151.638,22 | 86.140.455.248,34 | 0,00 | 446.826.256,97 | 85.693.628.991,38 |
| produk berat | pembeli komersial | 9.747,0912 | 7.665.075,00 | 74.712.185.079,84 | 1.120.682.776,20 | 224.136.555,24 | 73.367.365.748,40 |
| pupuk urea | pembeli komersial | 3.450,0000 | 6.438.500,00 | 22.212.825.000,00 | 0,00 | 0,00 | 22.212.825.000,00 |
| pupuk urea | pemerintah penugasan | 8.050,0000 | 4.437.784,98 | 35.724.169.087,34 | 0,00 | 352.233.381,75 | 35.371.935.705,60 |
| jasa olah umpan pelanggan | pelanggan jasa olah | 15.000,0000 | 950.000,00 | 14.250.000.000,00 | 0,00 | 0,00 | 14.250.000.000,00 |

Klaim subsidi per ton: produk tengah = max(0; 11.572.988,78 × (1 + 5,00%) − 9.000.000) = 3.151.638,22; pupuk urea = max(0; 4.034.349,98 × (1 + 10,00%) − 2.250.000) = 2.187.784,98.
Pendapatan bersih = neto 530.970.633.539,01 + produk ikutan 5.376.551.756,63 = **536.347.185.295,65**.

**K-37 beban pokok.** HPP produk 486.665.021.279,46 + kapasitas menganggur 866.227.866,61 + susut 315.537.119,14 + HPP ikutan 5.153.764.595,25 + beban aset engine 10.184.057.495,76 + penambahan provisi 38.576.388,89 = **503.223.184.745,10**.

**K-44 beban penjualan.** Promosi 50.501.250,00 + SDM JUAL 197.228.000,00 + penyusutan JUAL 281.250.000,00 + kerugian piutang -1.553.737.063,52 (cadangan 1.784.340.463,79 − 3.338.077.527,31) + distribusi 11.623.782.880,00 + biaya jual ikutan 221.463.829,78 = **10.820.488.896,26**.

**K-45 beban umum.** Beban tunai 989.824.500,00 + SDM UMUM 896.368.800,00 + penyusutan UMUM 166.666.666,67 + imbalan kerja 150.000.000,00 + amortisasi dibayar di muka 833.333.333,33 = **3.036.193.300,00**.

**K-100 lain-lain, keuangan, laba.** Lain-lain = laba pelepasan 0,00 + input 200.000.000,00 = 200.000.000,00. Laba usaha 19.467.318.354,29. Keuangan = bunga pinjaman 12.291.666.666,67 + rekening koran 0,00 + bunga sewa 0,00 + akresi 703.708.333,33 − pendapatan bunga 500.000.000,00 = 12.495.375.000,00. Laba sebelum pajak 6.971.943.354,29.

**K-83 PPh.** Penghasilan kena pajak kumulatif 54.950.334.116,38; PPh tahun berjalan 12.089.073.505,60; beban bulan ini 1.973.827.537,94; laba bersih **4.998.115.816,34**. Utang PPh = -14.884.754.032,34 + 1.973.827.537,94 − 25.000.000.000,00 = **-37.910.926.494,40**.

**K-80..K-82 PPN.** Keluaran = (530.970.633.539,01 + 5.376.551.756,63) × 11% = 58.998.190.382,52. Dasar masukan = bahan 698.881.535.492,35 + non-bahan 52.506.729.815,80 + capex 15.000.000.000,00 + belanja engine 123.065.108.727,08; PPN masukan × 11% × 90% = 88.055.884.029,49. Setoran 54.306.172.264,47. Saldo = 54.306.172.264,47 + 58.998.190.382,52 − 88.055.884.029,49 − 54.306.172.264,47 = **-29.057.693.646,97**.
Dasar non-bahan = beban umum tunai 989.824.500,00 + pool tunai 4–10 24.891.535.714,47 + energi 14.729.621.641,56 + promosi 50.501.250,00 + beban penjualan khusus engine 11.845.246.709,78.

**K-90..K-96 modal kerja.**
- Piutang: pembeli komersial 395.655.068.842,04 × 1,11 × 30 ÷ 28 = 470.546.921.158,57; pemerintah penugasan 121.065.564.696,97 × 1,11 × 60 ÷ 28 = 287.963.093.172,09; pelanggan jasa olah 14.250.000.000,00 × 1,11 × 30 ÷ 28 = 16.947.321.428,57.
- Utang bahan 698.881.535.492,35 × 1,099 × 30 ÷ 28 = 822.933.008.042,24; utang lain 52.506.729.815,80 × 1,099 × 30 ÷ 28 = 61.826.674.358,11; akrual (989.824.500,00 + 24.891.535.714,47 + 14.729.621.641,56) × 5 ÷ 28 = 7.251.961.045,72.
- THR 6.919.125.000,00, bonus 419.125.000,00, utang gaji 466.790.625,00, utang BPJS 76.762.285,71, imbalan kerja 25.100.000.000,00, provisi engine 141.483.951.388,89.
- Persediaan: bahan 457.288.482.057,52 + WIP 17.569.539.018,98 + jadi 264.806.147.549,99 + ikutan 1.061.328.621,00; dibayar di muka 8.333.333.333,33.
- Aset modal kerja **1.522.731.825.876,26**; liabilitas modal kerja (termasuk PPN -29.057.693.646,97 dan PPh -37.910.926.494,40 bertanda) **999.508.777.604,31**.

**K-103 arus kas.** Operasi = laba bersih 4.998.115.816,34 + penyusutan total 20.118.796.316,39 − laba pelepasan 0,00 − kenaikan aset MK -416.610.129.527,14 + kenaikan liabilitas MK 63.750.115.071,67 = **505.477.156.731,55**. Investasi = hasil jual 0,00 − capex 15.000.000.000,00 − belanja engine 123.065.108.727,08 = **-138.065.108.727,08**. Pendanaan = −angsuran 25.000.000.000,00 − pokok sewa 1.500.000.000,00 − dividen 0,00 + rekening koran 0,00 = **-26.500.000.000,00**. Kas akhir = 495.980.503.426,70 + 340.912.048.004,47 = **836.892.551.431,17** (metode langsung: 836.892.551.431,17).

**K-102 neraca.** Aset = kas 836.892.551.431,17 + MK 1.522.731.825.876,26 + aset tetap neto 1.538.958.333.333,33 + AdP 0,00 + hak guna 30.842.742.874,67 + aset engine 153.944.316.394,96 = **4.083.369.769.910,39**. Liabilitas = MK 999.508.777.604,31 + pinjaman 1.450.000.000.000,00 + rekening koran 0,00 + sewa 30.683.731.695,31 = 2.480.192.509.299,61; ekuitas = modal 1.500.000.000.000,00 + saldo laba 103.177.260.610,78 = 1.603.177.260.610,78; jumlah **4.083.369.769.910,39**.

### 2027-03

**K-20 / K-10 kapasitas dan umpan.**
- unit proses utama: henti 0,030000; jam tersedia = 31 × 3 × 8 × 1 × (1 − 0,030000) = 721,6800; kapasitas = 129.902,40 ton.
- blending dan tangki penerima: henti 0,020000; jam tersedia = 31 × 3 × 8 × 1 × (1 − 0,020000) = 729,1200; kapasitas = 218.736,00 ton.
- unit amonia dan urea: henti 0,040000; jam tersedia = 31 × 3 × 8 × 1 × (1 − 0,040000) = 714,2400; kapasitas = 28.569,60 ton.
- Umpan gabungan diolah = 129.902,40 × 0,90 − 25.000 = **91.912,1600** ton.

**K-11 / K-24 harga komersial, NRV titik pisah, bobot.**
- produk ringan: harga komersial = (770,00 + 15,00) × 16.250 × (1 + -0,0100) = 12.628.687,50; NRV = 12.228.687,50; bobot = 12.228.687,50 × 0,92 ÷ 10.203.613,75 = **1,102589**
- produk tengah: harga komersial = (745,00 + 20,00) × 16.250 × (1 + -0,0100) = 12.306.937,50; NRV = 12.056.937,50; bobot = 12.056.937,50 × 0,92 ÷ 10.203.613,75 = **1,087103**
- produk berat: harga komersial = (505,00 + -15,00) × 16.250 × (1 + -0,0100) = 7.882.875,00; NRV = 7.782.875,00; bobot = 7.782.875,00 × 0,92 ÷ 10.203.613,75 = **0,701736**
- pupuk urea: harga komersial = (385,00 + 5,00) × 16.250 × (1 + 0,0000) = 6.337.500,00; bobot 1
- jasa olah umpan pelanggan: harga komersial = (0,00 + 0,00) × 16.250 × (1 + 0,0000) = 0,00; bobot 1

**K-10 / K-23 / K-21 volume jual, produksi, alur massa.**
| Produk | Jual | Stok awal | Target akhir | Dihapus | Produksi | Stok akhir | Masuk unit utama | Masuk blending | Masuk unit pupuk |
|---|---|---|---|---|---|---|---|---|---|
| produk ringan | 27.573,6480 | 6.893,4120 | 7.115,7801 | 13,7868 | 27.809,8030 | 7.115,7801 | 30.319,0037 | 27.893,4834 | 0,0000 |
| produk tengah | 36.764,8640 | 11.817,2777 | 11.859,6335 | 11,8173 | 36.819,0371 | 11.859,6335 | 40.141,1159 | 36.929,8266 | 0,0000 |
| produk berat | 20.220,6752 | 5.055,1688 | 5.218,2388 | 2,5276 | 20.386,2727 | 5.218,2388 | 22.225,6691 | 20.447,6156 | 0,0000 |
| pupuk urea | 24.000,0000 | 2.571,4286 | 3.870,9677 | 2,5714 | 25.302,1106 | 3.870,9677 | 0,0000 | 25.818,4802 | 25.818,4802 |
| jasa olah umpan pelanggan | 25.000,0000 | 0,0000 | 0,0000 | 0,0000 | 25.000,0000 | 0,0000 | 25.000,0000 | 25.000,0000 | 0,0000 |

Target = jual bulan berikut × hari stok ÷ 31; dihapus = stok awal × susut; produksi = jual + target + dihapus − stok awal; masuk tahap = produksi ÷ hasil kali rendemen tahap itu sampai hilir (joint 0,92 × 0,997; urea 0,98).

**K-22 / K-31 jam dan utilisasi.**
| Unit | Jam mesin | Jam orang | Jam tersedia | Utilisasi |
|---|---|---|---|---|
| unit proses utama | 653,6861 | 7.059,8099 | 721,6800 | 0,905784 |
| blending dan tangki penerima | 453,6314 | 2.041,3411 | 729,1200 | 0,622163 |
| unit amonia dan urea | 645,4620 | 5.163,6960 | 714,2400 | 0,903705 |

Utilisasi penentu 0,905784; faktor serap = min(1; 0,905784 ÷ 0,85) = **1,000000**.

**K-23a / K-23b produk ikutan.**
- belerang: terbentuk 665,1887 ton; NRV = 2.500.000 × (1 − 8,00%) = 2.300.000; nilai masuk 1.529.934.109,12; target 429,1540; terjual = max(0; 475,1348 + 665,1887 − 429,1540) = 711,1695; rata-rata = (1.061.328.621,00 + 1.529.934.109,12) ÷ (475,1348 + 665,1887) = 2.272.392,52; HPP 1.616.056.326,31; pendapatan 1.777.923.829,47; biaya jual 142.233.906,36; saldo akhir 975.206.403,81.
- gas sisa terjual: terbentuk 2.780,5737 ton; NRV = 3.800.000 × (1 − 4,00%) = 3.648.000; nilai masuk 10.143.532.713,34; target 0,0000; terjual = max(0; 0,0000 + 2.780,5737 − 0,0000) = 2.780,5737; rata-rata = (0,00 + 10.143.532.713,34) ÷ (0,0000 + 2.780,5737) = 3.648.000,00; HPP 10.143.532.713,34; pendapatan 10.566.179.909,73; biaya jual 422.647.196,39; saldo akhir 0,00.
Kredit per produk: produk ringan 3.527.312.890,36; produk tengah 4.946.991.118,64; produk berat 3.199.162.813,46; pupuk urea 0,00; jasa olah umpan pelanggan 0,00.

**K-24..K-27 bahan.**
| Bahan | Pakai | Target akhir | Stok awal | Beli | Harga | Beli Rp | Rata-rata | Pakai Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| umpan olah | 92.289,3444 | 44.656,1344 | 49.440,7202 | 87.504,7586 | 9.057.500,00 | 792.574.350.953,08 | 9.080.455,9084 | 838.029.322.828,20 | 405.498.059.433,00 |
| gas umpan | 568.006,5645 | 0,0000 | 0,0000 | 568.006,5645 | 105.625,00 | 59.995.693.372,05 | 105.625,0000 | 59.995.693.372,05 | 0,00 |
| katalis dan bahan kimia penolong | 159.331,0991 | 231.287,0794 | 256.067,8379 | 134.550,3406 | 25.000,00 | 3.363.758.515,25 | 24.830,4093 | 3.956.256.410,58 | 5.742.952.854,07 |

Umpan per produk = input produksi × bobot × (1 − olah ulang); gas = input produksi urea × 22; kimia = produksi × resep.

**K-29..K-32 pool overhead.**
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 303.319.380,00 | 30.331.938,00 | 272.987.442,00 | 272.987.442,00 | 0,00 |
| staf pabrik | 651.760.000,00 | 0,00 | 651.760.000,00 | 651.760.000,00 | 0,00 |
| penyusutan pabrik | 9.486.822.153,97 | 0,00 | 9.486.822.153,97 | 9.486.822.153,97 | 0,00 |
| listrik pabrik | 3.045.225.375,00 | 1.827.135.225,00 | 1.218.090.150,00 | 1.218.090.150,00 | 2.135.043.390,46 |
| air dan utilitas | 1.522.612.687,50 | 761.306.343,75 | 761.306.343,75 | 761.306.343,75 | 444.800.706,35 |
| pemeliharaan mesin | 4.060.300.500,00 | 2.030.150.250,00 | 2.030.150.250,00 | 2.030.150.250,00 | 1.601.282.542,84 |
| pemeliharaan bangunan | 812.060.100,00 | 0,00 | 812.060.100,00 | 812.060.100,00 | 0,00 |
| rumah tangga pabrik | 1.218.090.150,00 | 0,00 | 1.218.090.150,00 | 1.218.090.150,00 | 0,00 |
| mutu dan sanitasi | 1.015.075.125,00 | 203.015.025,00 | 812.060.100,00 | 812.060.100,00 | 0,00 |
| asuransi pabrik | 2.233.165.275,00 | 0,00 | 2.233.165.275,00 | 2.233.165.275,00 | 0,00 |

Bagian mengikuti kegiatan = tarif × jam mesin total 1.752,7795 × 1,015075. Beban kapasitas menganggur = jumlah tetap − terserap = **0,00**.

**K-28, K-33, K-34, K-35 biaya produk.**
| Produk | Bahan | Upah langsung | Energi | Overhead | Kredit ikutan | Biaya produksi | WIP akhir | Biaya selesai | Biaya/ton | HPP | Susut | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| produk ringan | 304.589.991.563,64 | 203.827.705,65 | 5.007.290.404,05 | 4.640.558.422,54 | 3.527.312.890,36 | 310.914.355.205,52 | 10.029.495.329,21 | 306.570.882.867,22 | 11.168.211,23 | 307.948.325.365,34 | 153.974.162,68 | 79.470.535.578,15 |
| produk tengah | 395.181.752.924,68 | 266.723.541,01 | 6.536.337.330,00 | 6.091.420.713,08 | 4.946.991.118,64 | 403.129.243.390,13 | 13.004.169.141,62 | 397.456.174.588,46 | 10.983.920,12 | 403.822.329.416,80 | 129.800.034,46 | 130.265.267.553,81 |
| produk berat | 140.460.703.037,41 | 104.471.989,76 | 2.336.161.737,67 | 2.616.924.717,26 | 3.199.162.813,46 | 142.319.098.668,65 | 6.886.408.000,10 | 139.209.570.494,75 | 6.913.071,35 | 139.786.970.344,82 | 17.473.371,29 | 36.074.056.863,18 |
| pupuk urea | 61.252.216.898,42 | 466.734.541,22 | 13.840.939.988,43 | 11.543.447.823,72 | 0,00 | 87.103.339.251,79 | 1.404.892.568,58 | 86.473.982.545,14 | 3.474.550,71 | 83.389.217.074,40 | 8.934.558,97 | 13.449.873.721,68 |
| jasa olah umpan pelanggan | 496.608.186,68 | 157.652.942,35 | 3.744.675.578,32 | 3.637.205.709,52 | 0,00 | 8.036.142.416,87 | 0,00 | 8.036.142.416,87 | 321.445,70 | 8.036.142.416,87 | 0,00 | 0,00 |

Biaya/ton = (saldo jadi awal + biaya selesai) ÷ (stok awal + produksi). Harga gas bakar 105.625 × indeks.

**K-39 / K-39a aset kelolaan engine dan provisi.**
- Ambil-atau-bayar: minimum = 16.000 × 31 × 0,9 = 446.400; gas diambil 568.006,5645; kekurangan 0,0000; bayar 0,00; hangus 0,00; pemakaian hak = (15.952.086.981,66 + 0,00 − 0,00) × 30.000 ÷ 185.000 = 2.586.824.915,95; saldo hak 13.365.262.065,72.
- Katalis: (79.304.729.413,30 + 0,00) × 91.912,1600 ÷ 1.550.000 = 4.702.625.147,48; saldo 74.602.104.265,82.
- Turnaround: (58.687.500.000,00 + 0,00) ÷ 47 = 1.248.670.212,77; dihapus 0,00; saldo 57.438.829.787,23.
- Belanja 0,00; beban (deplesi total) 8.538.120.276,19; saldo aset engine 153.944.316.394,96 + 0,00 − 8.538.120.276,19 = **145.406.196.118,77**.
- Provisi: penambahan = max(0; 150.000.000.000 − 141.483.951.388,89) ÷ 240 = 35.483.535,88; akresi = 141.483.951.388,89 × 0,5% = 707.419.756,94; realisasi 600.000.000,00; saldo **141.626.854.681,71**.

**K-12..K-16 pendapatan.**
| Produk | Kanal | Volume | Harga | Kotor | Potongan | Klaim | Neto |
|---|---|---|---|---|---|---|---|
| produk ringan | pembeli komersial | 27.573,6480 | 12.628.687,50 | 348.218.983.827,00 | 0,00 | 348.218.983,83 | 347.870.764.843,17 |
| produk tengah | pembeli komersial | 22.058,9184 | 12.306.937,50 | 271.477.730.066,40 | 2.714.777.300,66 | 0,00 | 268.762.952.765,74 |
| produk tengah | pemerintah penugasan | 14.705,9456 | 11.533.116,13 | 169.605.378.355,05 | 0,00 | 745.037.359,10 | 168.860.340.995,95 |
| produk berat | pembeli komersial | 20.220,6752 | 7.882.875,00 | 159.397.055.017,20 | 2.390.955.825,26 | 478.191.165,05 | 156.527.908.026,89 |
| pupuk urea | pembeli komersial | 7.200,0000 | 6.337.500,00 | 45.630.000.000,00 | 0,00 | 0,00 | 45.630.000.000,00 |
| pupuk urea | pemerintah penugasan | 16.800,0000 | 3.822.005,78 | 64.209.697.147,29 | 0,00 | 528.193.942,95 | 63.681.503.204,34 |
| jasa olah umpan pelanggan | pelanggan jasa olah | 25.000,0000 | 950.000,00 | 23.750.000.000,00 | 0,00 | 0,00 | 23.750.000.000,00 |

Klaim subsidi per ton: produk tengah = max(0; 10.983.920,12 × (1 + 5,00%) − 9.000.000) = 2.533.116,13; pupuk urea = max(0; 3.474.550,71 × (1 + 10,00%) − 2.250.000) = 1.572.005,78.
Pendapatan bersih = neto 1.075.083.469.836,10 + produk ikutan 12.344.103.739,20 = **1.087.427.573.575,29**.

**K-37 beban pokok.** HPP produk 942.982.984.618,22 + kapasitas menganggur 0,00 + susut 310.182.127,40 + HPP ikutan 11.759.589.039,65 + beban aset engine 8.538.120.276,19 + penambahan provisi 35.483.535,88 = **963.626.359.597,34**.

**K-44 beban penjualan.** Promosi 50.753.756,25 + SDM JUAL 197.228.000,00 + penyusutan JUAL 0,00 + kerugian piutang 1.481.431.962,81 (cadangan 3.265.772.426,61 − 1.784.340.463,79) + distribusi 24.160.364.480,00 + biaya jual ikutan 564.881.102,75 = **26.454.659.301,81**.

**K-45 beban umum.** Beban tunai 994.773.622,50 + SDM UMUM 896.368.800,00 + penyusutan UMUM 166.666.666,67 + imbalan kerja 150.000.000,00 + amortisasi dibayar di muka 833.333.333,33 = **3.041.142.422,50**.

**K-100 lain-lain, keuangan, laba.** Lain-lain = laba pelepasan -2.437.500.000,00 + input 0,00 = -2.437.500.000,00. Laba usaha 91.867.912.253,64. Keuangan = bunga pinjaman 12.083.333.333,33 + rekening koran 0,00 + bunga sewa 306.837.316,95 + akresi 707.419.756,94 − pendapatan bunga 500.000.000,00 = 12.597.590.407,23. Laba sebelum pajak 79.270.321.846,41.

**K-83 PPh.** Penghasilan kena pajak kumulatif 136.220.655.962,79; PPh tahun berjalan 29.968.544.311,81; beban bulan ini 17.879.470.806,21; laba bersih **61.390.851.040,20**. Utang PPh = -37.910.926.494,40 + 17.879.470.806,21 − 25.000.000.000,00 = **-45.031.455.688,19**.

**K-80..K-82 PPN.** Keluaran = (1.075.083.469.836,10 + 12.344.103.739,20) × 11% = 119.617.033.093,28. Dasar masukan = bahan 855.933.802.840,38 + non-bahan 75.323.833.852,11 + capex 0,00 + belanja engine 0,00; PPN masukan × 11% × 90% = 92.194.506.032,56. Setoran 0,00. Saldo = -29.057.693.646,97 + 119.617.033.093,28 − 92.194.506.032,56 − 0,00 = **-1.635.166.586,24**.
Dasar non-bahan = beban umum tunai 994.773.622,50 + pool tunai 4–10 18.087.655.852,15 + energi 31.465.405.038,47 + promosi 50.753.756,25 + beban penjualan khusus engine 24.725.245.582,75.

**K-90..K-96 modal kerja.**
- Piutang: pembeli komersial 818.791.625.635,80 × 1,11 × 30 ÷ 31 = 879.540.681.731,36; pemerintah penugasan 232.541.844.200,30 × 1,11 × 60 ÷ 31 = 499.589.897.539,99; pelanggan jasa olah 23.750.000.000,00 × 1,11 × 30 ÷ 31 = 25.512.096.774,19.
- Utang bahan 855.933.802.840,38 × 1,099 × 30 ÷ 31 = 910.327.015.472,49; utang lain 75.323.833.852,11 × 1,099 × 30 ÷ 31 = 80.110.542.003,36; akrual (994.773.622,50 + 18.087.655.852,15 + 31.465.405.038,47) × 5 ÷ 31 = 8.152.876.534,37.
- THR 0,00, bonus 628.687.500,00, utang gaji 421.617.338,71, utang BPJS 69.333.677,42, imbalan kerja 25.250.000.000,00, provisi engine 141.626.854.681,71.
- Persediaan: bahan 411.241.012.287,07 + WIP 31.324.965.039,50 + jadi 259.259.733.716,81 + ikutan 975.206.403,81; dibayar di muka 7.500.000.000,00.
- Aset modal kerja **2.111.677.821.066,12**; liabilitas modal kerja (termasuk PPN -1.635.166.586,24 dan PPh -45.031.455.688,19 bertanda) **1.119.920.304.933,64**.

**K-103 arus kas.** Operasi = laba bersih 61.390.851.040,20 + penyusutan total 18.191.609.096,83 − laba pelepasan -2.437.500.000,00 − kenaikan aset MK 588.945.995.189,87 + kenaikan liabilitas MK 120.411.527.329,34 = **-386.514.507.723,50**. Investasi = hasil jual 15.000.000.000,00 − capex 0,00 − belanja engine 0,00 = **15.000.000.000,00**. Pendanaan = −angsuran 25.000.000.000,00 − pokok sewa 1.193.162.683,05 − dividen 150.000.000.000,00 + rekening koran 0,00 = **-176.193.162.683,05**. Kas akhir = 836.892.551.431,17 + -547.707.670.406,55 = **289.184.881.024,63** (metode langsung: 289.184.881.024,63).

**K-102 neraca.** Aset = kas 289.184.881.024,63 + MK 2.111.677.821.066,12 + aset tetap neto 1.513.208.333.333,33 + AdP 0,00 + hak guna 29.501.754.054,03 + aset engine 145.406.196.118,77 = **4.088.978.985.596,88**. Liabilitas = MK 1.119.920.304.933,64 + pinjaman 1.425.000.000.000,00 + rekening koran 0,00 + sewa 29.490.569.012,26 = 2.574.410.873.945,90; ekuitas = modal 1.500.000.000.000,00 + saldo laba 14.568.111.650,98 = 1.514.568.111.650,98; jumlah **4.088.978.985.596,88**.

## 4. Ringkasan pos laporan (rupiah, dibulatkan)

| Pos | Label | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|---|
| L1.13.PPH_YTD | PPh badan tahun berjalan | 10.115.245.968 | 12.089.073.506 | 29.968.544.312 |
| L1.13.PPH | Beban PPh badan bulan ini | 10.115.245.968 | 1.973.827.538 | 17.879.470.806 |
| L1.13.PAJAK_TANGGUHAN | Beban (manfaat) pajak tangguhan | 0 | 0 | 0 |
| L1.13.UTANG_PPH | Utang (lebih bayar) PPh badan | -14.884.754.032 | -37.910.926.494 | -45.031.455.688 |
| L1.13.PPH_FINAL | Beban PPh final | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | Utang (dibayar di muka) PPh final | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | PPN keluaran | 122.888.730.595 | 58.998.190.383 | 119.617.033.093 |
| L1.13.DASAR_BELI_LAIN | Pembelian non-bahan kena PPN | 72.456.163.545 | 52.506.729.816 | 75.323.833.852 |
| L1.13.PPN_MASUKAN | PPN masukan | 68.582.558.330 | 88.055.884.029 | 92.194.506.033 |
| L1.13.SETOR_PPN | Setoran PPN | 20.000.000.000 | 54.306.172.264 | 0 |
| L1.13.SALDO_PPN | Saldo PPN kurang (lebih) bayar | 54.306.172.264 | -29.057.693.647 | -1.635.166.586 |
| L1.13.OCI_UKUR_ULANG | OCI pengukuran kembali imbalan kerja | 0 | 0 | 0 |
| L1.13.OCI_LINDUNG | OCI lindung nilai arus kas | 0 | 0 | 0 |
| L1.13.OCI | Penghasilan komprehensif lain | 0 | 0 | 0 |
| L1.13.AKUM_OCI | Akumulasi penghasilan komprehensif lain | 0 | 0 | 0 |
| L1.13.MODAL | Modal disetor | 1.500.000.000.000 | 1.500.000.000.000 | 1.500.000.000.000 |
| L1.13.SALDO_LABA | Saldo laba | 98.179.144.794 | 103.177.260.611 | 14.568.111.651 |
| L1.15.PENDAPATAN | Pendapatan bersih | 1.117.170.278.134 | 536.347.185.296 | 1.087.427.573.575 |
| L1.15.HPP | Beban pokok penjualan | 1.031.448.972.866 | 503.223.184.745 | 963.626.359.597 |
| L1.15.LABA_KOTOR | Laba kotor | 85.721.305.267 | 33.124.000.551 | 123.801.213.978 |
| L1.15.BEBAN_JUAL | Beban penjualan | 26.011.645.705 | 10.820.488.896 | 26.454.659.302 |
| L1.15.BEBAN_UMUM | Beban umum dan administrasi | 3.031.268.800 | 3.036.193.300 | 3.041.142.423 |
| L1.15.LAIN | Pendapatan (beban) lain-lain | 0 | 200.000.000 | -2.437.500.000 |
| L1.15.EBIT | Laba usaha | 56.678.390.762 | 19.467.318.354 | 91.867.912.254 |
| L1.15.PENY_TOTAL | Penyusutan | 15.384.651.503 | 20.118.796.316 | 18.191.609.097 |
| L1.15.EBITDA | Laba usaha sebelum penyusutan (EBITDA) | 72.063.042.265 | 39.586.114.671 | 110.059.521.350 |
| L1.15.KEUANGAN | Beban keuangan bersih | 12.700.000.000 | 12.495.375.000 | 12.597.590.407 |
| L1.15.LSP | Laba sebelum pajak | 43.978.390.762 | 6.971.943.354 | 79.270.321.846 |
| L1.15.LABA_BERSIH | Laba bersih | 33.863.144.794 | 4.998.115.816 | 61.390.851.040 |
| L1.15.LABA_KOMPREHENSIF | Laba komprehensif | 33.863.144.794 | 4.998.115.816 | 61.390.851.040 |
| L1.15.KAS | Kas dan setara kas | 495.980.503.427 | 836.892.551.431 | 289.184.881.025 |
| L1.15.MK_ASET | Aset modal kerja | 1.939.341.955.403 | 1.522.731.825.876 | 2.111.677.821.066 |
| L1.15.MK_LIAB | Liabilitas modal kerja | 935.758.662.533 | 999.508.777.604 | 1.119.920.304.934 |
| L1.15.TOTAL_ASET | Jumlah aset | 4.008.937.807.327 | 4.083.369.769.910 | 4.088.978.985.597 |
| L1.15.TOTAL_LIAB | Jumlah liabilitas | 2.410.758.662.533 | 2.480.192.509.300 | 2.574.410.873.946 |
| L1.15.EKUITAS | Ekuitas | 1.598.179.144.794 | 1.603.177.260.611 | 1.514.568.111.651 |
| L1.15.AK_OPERASI | Arus kas operasi | 190.980.503.427 | 505.477.156.732 | -386.514.507.724 |
| L1.15.AK_INVESTASI | Arus kas investasi | -20.000.000.000 | -138.065.108.727 | 15.000.000.000 |
| L1.15.AK_PENDANAAN_DASAR | Arus kas pendanaan sebelum rekening koran | -25.000.000.000 | -26.500.000.000 | -176.193.162.683 |
| L1.15.AK_PENDANAAN | Arus kas pendanaan | -25.000.000.000 | -26.500.000.000 | -176.193.162.683 |
| L1.15.ARUS_KAS_BERSIH | Arus kas bersih | 145.980.503.427 | 340.912.048.004 | -547.707.670.407 |

Baris `AKUN:` (saldo akun TB; akun laba rugi kumulatif sejak Januari; debit positif) ada di `kunci.csv`.

