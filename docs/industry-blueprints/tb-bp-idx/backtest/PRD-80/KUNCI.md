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

Bahan: umpan olah = Rp250.000 + (acuan umpan 545 / 555 / 550 USD − 8 USD) × kurs, stok 15 hari; gas umpan 6,5 USD × kurs, tanpa stok; katalis dan bahan kimia Rp25.000, stok 45 hari. Energi: gas bakar 0,9 mmbtu dan listrik 35 kWh per ton masuk unit utama × bobot unit utama, gas bakar 5 mmbtu per ton masuk unit pupuk; gas bakar 6,5 USD × kurs bulan itu tanpa indeks; listrik Rp1.500/kWh × indeks inflasi.

Produk ikutan: belerang (0,3% / 0,6% / 1,5% dari ton masuk unit utama ringan/tengah/berat; harga 2,40 / 2,45 / 2,50 juta; biaya jual 8%; stok 20 hari), gas sisa terjual (3% untuk ketiganya; 3,8 juta; biaya jual 4%; tanpa stok).

Pool overhead dasar per bulan (× indeks inflasi): listrik 3 M, air 1,5 M, pemeliharaan mesin 4 M (+ turnaround dibebankan 9 M Februari), bangunan 0,8 M, limbah/emisi 1,2 M, mutu 1 M, asuransi 2,2 M. Tarif per jam mesin: listrik 1.200.000, air 250.000, pemeliharaan 900.000. Porsi variabel: SDM tidak langsung 10%, listrik 60%, air 50%, pemeliharaan mesin 50%, mutu 20%.

Aset kelolaan engine awal: katalis 40 M, turnaround 6 M (jumlah 46 M). Hak ambil-atau-bayar gas awal 2 M (aset operasi, terpisah). Volume minimum gas 16.000 mmbtu/hari × 90%; 80% kekurangan masih dapat diambil. Umur katalis tersisa (ton umpan) 1.100.000 / 1.600.000 / 1.550.000; bulan ke turnaround berikutnya 2 / 48 / 47; gas susulan diambil 5.000 / 0 / 30.000 dari sisa 20.000 / 190.000 / 185.000. Provisi pembongkaran awal 140 M; estimasi 600 M × 0,25; 240 bulan; akresi 0,5% per bulan; realisasi Maret 0,6 M.

SDM: jumlah orang LANGSUNG 76, TIDAK_LANGSUNG 30, STAF_PABRIK 25, JUAL 10, UMUM 30; upah naik 5% Januari; lembur LANGSUNG 10%, TIDAK_LANGSUNG 5%; THR Maret, bonus Desember; BPJS 4% (batas 12 jt), 3,7%, 0,24%, 0,3%, 2% (batas 10 jt). Aset tetap: peralatan kilang 2.400 M (akum 900 M, 300 bulan), tangki baru (belanja 20 M Januari dan 15 M Februari, 240 bulan), truk tangki 30 M (akum 12 M, 96 bulan, sisa 3 M, dijual Maret 15 M), peralatan kantor 6 M (akum 3 M, 36 bulan). Sewa gudang 1,5 M per bulan di muka, 24 bulan, 12% setahun. Pinjaman 1.500 M bunga 10%, angsuran 25 M; rekening koran 12%, plafon 800 M, kas minimum 200 M. PPN 11% (porsi masukan 90%), PPh 22%, koreksi fiskal 2 M, PPh 25 25 M per bulan.

## 3. Langkah hitung per bulan

### 2027-01

**K-20 / K-10 kapasitas dan umpan.**
- unit proses utama: henti 0,030000; jam tersedia = 31 × 3 × 8 × 1 × (1 − 0,030000) = 721,6800; kapasitas = 129.902,40 ton.
- blending dan tangki penerima: henti 0,020000; jam tersedia = 31 × 3 × 8 × 1 × (1 − 0,020000) = 729,1200; kapasitas = 218.736,00 ton.
- unit amonia dan urea: henti 0,040000; jam tersedia = 31 × 3 × 8 × 1 × (1 − 0,040000) = 714,2400; kapasitas = 28.569,60 ton.
- Umpan gabungan diolah = 129.902,40 × 0,92 − 25.000 = **94.510,2080** ton.

**K-11 / K-24 harga komersial, NRV titik pisah, bobot.**
- produk ringan: harga komersial = (760,00 + 15,00) × 16.200 × (1 + -0,0100) = 12.429.450,00; NRV = 12.029.450,00; bobot = 12.029.450,00 ÷ 11.052.767,56 = **1,088365**
- produk tengah: harga komersial = (740,00 + 20,00) × 16.200 × (1 + -0,0100) = 12.188.880,00; NRV = 11.938.880,00; bobot = 11.938.880,00 ÷ 11.052.767,56 = **1,080171**
- produk berat: harga komersial = (500,00 + -15,00) × 16.200 × (1 + -0,0100) = 7.778.430,00; NRV = 7.678.430,00; bobot = 7.678.430,00 ÷ 11.052.767,56 = **0,694707**
- pupuk urea: harga komersial = (380,00 + 5,00) × 16.200 × (1 + 0,0000) = 6.237.000,00; bobot 1
- jasa olah umpan pelanggan: harga komersial = (0,00 + 0,00) × 16.200 × (1 + 0,0000) = 0,00; bobot 1
- Rata-rata NRV tertimbang ton masuk unit (input produksi K-21, tabel berikut; sebelum olah ulang) = 982.844.002.599,02 ÷ 88.922,8872 = 11.052.767,56.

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
| unit proses utama | 632,9049 | 6.835,3732 | 721,6800 | 0,876988 |
| blending dan tangki penerima | 426,4985 | 1.919,2432 | 729,1200 | 0,584950 |
| unit amonia dan urea | 528,5122 | 4.228,0974 | 714,2400 | 0,739964 |

Utilisasi penentu 0,876988; faktor serap = min(1; 0,876988 ÷ 0,85) = **1,000000**.

**K-23a / K-23b produk ikutan.**
- belerang: terbentuk 620,9800 ton; NRV = 2.400.000 × (1 − 8,00%) = 2.208.000; nilai masuk 1.371.123.883,92; target 211,9447; terjual = max(0; 1.500,0000 + 620,9800 − 211,9447) = 1.909,0354; rata-rata = (3.300.000.000,00 + 1.371.123.883,92) ÷ (1.500,0000 + 620,9800) = 2.202.342,24; HPP 4.204.349.198,29; pendapatan 4.581.684.854,18; biaya jual 366.534.788,33; saldo akhir 466.774.685,63.
- gas sisa terjual: terbentuk 2.667,6866 ton; NRV = 3.800.000 × (1 − 4,00%) = 3.648.000; nilai masuk 9.731.720.773,03; target 0,0000; terjual = max(0; 0,0000 + 2.667,6866 − 0,0000) = 2.667,6866; rata-rata = (0,00 + 9.731.720.773,03) ÷ (0,0000 + 2.667,6866) = 3.648.000,00; HPP 9.731.720.773,03; pendapatan 10.137.209.138,57; biaya jual 405.488.365,54; saldo akhir 0,00.
Kredit per produk: produk ringan 3.264.939.331,55; produk tengah 5.116.051.246,89; produk berat 2.721.854.078,50; pupuk urea 0,00; jasa olah umpan pelanggan 0,00.

**K-24..K-27 bahan.**
| Bahan | Pakai | Target akhir | Stok awal | Beli | Harga | Beli Rp | Rata-rata | Pakai Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| umpan olah | 88.565,0350 | 22.052,8782 | 50.000,0000 | 60.617,9133 | 8.949.400,00 | 542.493.952.878,66 | 8.972.271,5217 | 794.629.541.517,90 | 197.864.411.360,76 |
| gas umpan | 465.090,7176 | 0,0000 | 0,0000 | 465.090,7176 | 105.300,00 | 48.974.052.560,90 | 105.300,0000 | 48.974.052.560,90 | 0,00 |
| katalis dan bahan kimia penolong | 147.143,9076 | 111.109,0893 | 200.000,0000 | 58.252,9968 | 25.000,00 | 1.456.324.920,72 | 24.225,5656 | 3.564.644.387,66 | 2.691.680.533,06 |

Umpan per produk = input produksi × bobot × (1 − olah ulang); gas = input produksi urea × 22; kimia = produksi × resep.

**K-29..K-32 pool overhead.**
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 303.319.380,00 | 30.331.938,00 | 272.987.442,00 | 272.987.442,00 | 0,00 |
| staf pabrik | 651.760.000,00 | 0,00 | 651.760.000,00 | 651.760.000,00 | 0,00 |
| penyusutan pabrik | 8.000.000.000,00 | 0,00 | 8.000.000.000,00 | 8.000.000.000,00 | 0,00 |
| listrik pabrik | 3.015.000.000,00 | 1.809.000.000,00 | 1.206.000.000,00 | 1.206.000.000,00 | 1.915.026.196,41 |
| air dan utilitas | 1.507.500.000,00 | 753.750.000,00 | 753.750.000,00 | 753.750.000,00 | 398.963.790,92 |
| pemeliharaan mesin | 4.020.000.000,00 | 2.010.000.000,00 | 2.010.000.000,00 | 2.010.000.000,00 | 1.436.269.647,31 |
| pemeliharaan bangunan | 804.000.000,00 | 0,00 | 804.000.000,00 | 804.000.000,00 | 0,00 |
| rumah tangga pabrik | 1.206.000.000,00 | 0,00 | 1.206.000.000,00 | 1.206.000.000,00 | 0,00 |
| mutu dan sanitasi | 1.005.000.000,00 | 201.000.000,00 | 804.000.000,00 | 804.000.000,00 | 0,00 |
| asuransi pabrik | 2.211.000.000,00 | 0,00 | 2.211.000.000,00 | 2.211.000.000,00 | 0,00 |

Bagian mengikuti kegiatan = tarif × jam mesin total 1.587,9156 × 1,005000. Beban kapasitas menganggur = jumlah tetap − terserap = **0,00**.

**K-28, K-33, K-34, K-35 biaya produk.**
| Produk | Bahan | Upah langsung | Energi | Overhead | Kredit ikutan | Biaya produksi | WIP akhir | Biaya selesai | Biaya/ton | HPP | Susut | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| produk ringan | 275.635.128.520,61 | 205.573.475,17 | 4.516.895.240,14 | 4.367.998.880,41 | 3.264.939.331,55 | 281.460.656.784,78 | 9.079.376.025,32 | 302.381.280.759,46 | 11.533.140,33 | 326.999.847.338,90 | 207.596.525,87 | 74.173.836.894,69 |
| produk tengah | 403.042.116.961,92 | 302.840.883,62 | 6.645.276.427,28 | 6.420.689.531,62 | 5.116.051.246,89 | 411.294.872.557,55 | 13.267.576.534,11 | 438.027.296.023,44 | 11.351.125,81 | 429.118.904.596,99 | 124.862.383,93 | 129.783.529.042,52 |
| produk berat | 118.028.634.203,12 | 97.864.408,98 | 1.956.844.185,53 | 2.295.881.298,15 | 2.721.854.078,50 | 119.657.370.017,28 | 5.789.872.742,77 | 128.867.497.274,50 | 7.340.202,20 | 152.619.287.970,70 | 29.360.808,78 | 34.618.848.495,03 |
| pupuk urea | 49.977.847.468,45 | 419.909.686,67 | 11.130.466.491,11 | 9.676.854.604,76 | 0,00 | 71.205.078.250,98 | 1.148.469.004,05 | 74.056.609.246,94 | 3.498.075,69 | 87.451.892.243,93 | 27.984.605,52 | 12.976.732.397,49 |
| jasa olah umpan pelanggan | 484.511.312,36 | 173.222.265,56 | 3.688.312.500,00 | 3.712.414.699,70 | 0,00 | 8.058.460.777,62 | 0,00 | 8.058.460.777,62 | 322.338,43 | 8.058.460.777,62 | 0,00 | 0,00 |

Biaya/ton = (saldo jadi awal + biaya selesai) ÷ (stok awal + produksi). Harga gas bakar 105.300 (tanpa indeks). Biaya konversi diserap (upah + energi + overhead, kelima produk) = 55.611.044.578,71.

**K-39 / K-39a / K-39b aset kelolaan engine, provisi, dan hak ambil-atau-bayar.**
- Ambil-atau-bayar: minimum = 16.000 × 31 × 0,9 = 446.400; gas diambil 465.090,7176; kekurangan 0,0000; bayar 0,00; hangus 0,00; pemakaian hak = (2.000.000.000,00 + 0,00 − 0,00) × 5.000 ÷ 20.000 = 500.000.000,00; beban hak 500.000.000,00; saldo hak **1.500.000.000,00**.
- Katalis: (40.000.000.000,00 + 0,00) × 94.510,2080 ÷ 1.100.000 = 3.436.734.836,36; saldo 36.563.265.163,64.
- Turnaround: (6.000.000.000,00 + 0,00) ÷ 2 = 3.000.000.000,00; dihapus 0,00; saldo 3.000.000.000,00.
- Belanja 0,00; beban (deplesi total) 6.436.734.836,36; saldo aset engine 46.000.000.000,00 + 0,00 − 6.436.734.836,36 = **39.563.265.163,64**.
- Provisi: penambahan = max(0; 150.000.000.000 − 140.000.000.000,00) ÷ 240 = 41.666.666,67; akresi = 140.000.000.000,00 × 0,5% = 700.000.000,00; realisasi 0,00; saldo **140.741.666.666,67**.

**K-12..K-16 pendapatan.**
| Produk | Kanal | Volume | Harga | Kotor | Potongan | Klaim | Neto |
|---|---|---|---|---|---|---|---|
| produk ringan | pembeli komersial | 28.353,0624 | 12.429.450,00 | 352.412.971.447,68 | 0,00 | 352.412.971,45 | 352.060.558.476,23 |
| produk tengah | pembeli komersial | 22.682,4499 | 12.188.880,00 | 276.473.660.180,89 | 2.764.736.601,81 | 0,00 | 273.708.923.579,08 |
| produk tengah | pemerintah penugasan | 15.121,6333 | 11.918.682,10 | 180.229.939.930,74 | 0,00 | 882.704.808,21 | 179.347.235.122,52 |
| produk berat | pembeli komersial | 20.792,2458 | 7.778.430,00 | 161.731.028.186,96 | 2.425.965.422,80 | 485.193.084,56 | 158.819.869.679,59 |
| pupuk urea | pembeli komersial | 7.500,0000 | 6.237.000,00 | 46.777.500.000,00 | 0,00 | 0,00 | 46.777.500.000,00 |
| pupuk urea | pemerintah penugasan | 17.500,0000 | 3.847.883,26 | 67.337.957.027,83 | 0,00 | 559.259.140,56 | 66.778.697.887,27 |
| jasa olah umpan pelanggan | pelanggan jasa olah | 25.000,0000 | 950.000,00 | 23.750.000.000,00 | 0,00 | 0,00 | 23.750.000.000,00 |

Klaim subsidi per ton: produk tengah = max(0; 11.351.125,81 × (1 + 5,00%) − 9.000.000) = 2.918.682,10; pupuk urea = max(0; 3.498.075,69 × (1 + 10,00%) − 2.250.000) = 1.597.883,26.
Pendapatan bersih = neto 1.101.242.784.744,70 + produk ikutan 14.718.893.992,75 = **1.115.961.678.737,45**.

**K-37 beban pokok.** HPP produk 1.004.248.392.928,14 + kapasitas menganggur 0,00 + susut 389.804.324,10 + HPP ikutan 13.936.069.971,33 + beban aset engine 6.436.734.836,36 + penambahan provisi 41.666.666,67 + beban hak ambil-atau-bayar 500.000.000,00 = **1.025.552.668.726,59**.

**K-44 beban penjualan.** Promosi 50.250.000,00 + SDM JUAL 197.228.000,00 + penyusutan JUAL 281.250.000,00 + kerugian piutang -239.519.012,04 (cadangan 3.335.480.987,96 − 3.575.000.000,00) + distribusi 24.947.817.024,00 + biaya jual ikutan 772.023.153,88 = **26.009.049.165,84**.

**K-45 beban umum.** Beban tunai 984.900.000,00 + SDM UMUM 896.368.800,00 + penyusutan UMUM 166.666.666,67 + imbalan kerja 150.000.000,00 + amortisasi dibayar di muka 833.333.333,33 = **3.031.268.800,00**.

**K-100 lain-lain, keuangan, laba.** Lain-lain = laba pelepasan 0,00 + input 0,00 = 0,00. Laba usaha 61.368.692.045,02. Keuangan = bunga pinjaman 12.500.000.000,00 + rekening koran 0,00 + bunga sewa 0,00 + akresi 700.000.000,00 − pendapatan bunga 500.000.000,00 = 12.700.000.000,00. Laba sebelum pajak 48.668.692.045,02.

**K-83 PPh.** Penghasilan kena pajak kumulatif 50.668.692.045,02; PPh tahun berjalan 11.147.112.249,90; beban bulan ini 11.147.112.249,90; laba bersih **37.521.579.795,12**. Utang PPh = 0,00 + 11.147.112.249,90 − 25.000.000.000,00 = **-13.852.887.750,10**.

**K-80..K-82 PPN.** Keluaran = (1.101.242.784.744,70 + 14.718.893.992,75) × 11% = 122.755.784.661,12. Dasar masukan = bahan 592.924.330.360,28 + non-bahan 72.211.544.656,59 + capex 20.000.000.000,00 + belanja engine 0,00 + ambil-atau-bayar 0,00; PPN masukan × 11% × 90% = 67.828.451.626,67. Setoran 20.000.000.000,00. Saldo = 20.000.000.000,00 + 122.755.784.661,12 − 67.828.451.626,67 − 20.000.000.000,00 = **54.927.333.034,45**.
Dasar non-bahan = beban umum tunai 984.900.000,00 + pool tunai 4–10 17.518.759.634,64 + energi 27.937.794.844,07 + promosi 50.250.000,00 + beban penjualan khusus engine 25.719.840.177,88.

**K-90..K-96 modal kerja.**
- Piutang: pembeli komersial 831.366.851.734,90 × 1,11 × 30 ÷ 31 = 893.048.908.476,53; pemerintah penugasan 246.125.933.009,79 × 1,11 × 60 ÷ 31 = 528.773.778.659,74; pelanggan jasa olah 23.750.000.000,00 × 1,11 × 30 ÷ 31 = 25.512.096.774,19.
- Utang bahan 592.924.330.360,28 × 1,099 × 30 ÷ 31 = 630.603.715.225,11; utang lain 72.211.544.656,59 × 1,099 × 30 ÷ 31 = 76.800.471.849,28; akrual (984.900.000,00 + 17.518.759.634,64 + 27.937.794.844,07) × 5 ÷ 31 = 7.490.557.173,99.
- THR 6.709.562.500,00, bonus 209.562.500,00, utang gaji 421.617.338,71, utang BPJS 69.333.677,42, imbalan kerja 25.150.000.000,00, provisi engine 140.741.666.666,67.
- Persediaan: bahan 200.556.091.893,82 + WIP 29.285.294.306,25 + jadi 251.552.946.829,73 + ikutan 466.774.685,63; dibayar di muka 9.166.666.666,67; hak ambil-atau-bayar 1.500.000.000,00.
- Aset modal kerja **1.936.527.077.304,60**; liabilitas modal kerja (termasuk PPN 54.927.333.034,45 dan PPh -13.852.887.750,10 bertanda) **929.270.932.215,52**.

**K-103 arus kas.** Operasi = laba bersih 37.521.579.795,12 + penyusutan total 14.884.651.503,03 − laba pelepasan 0,00 − kenaikan aset MK -392.797.922.695,40 + kenaikan liabilitas MK -252.738.067.784,48 = **192.466.086.209,07**. Investasi = hasil jual 0,00 − capex 20.000.000.000,00 − belanja engine 0,00 = **-20.000.000.000,00**. Pendanaan = −angsuran 25.000.000.000,00 − pokok sewa 0,00 − dividen 0,00 + rekening koran 0,00 = **-25.000.000.000,00**. Kas akhir = 350.000.000.000,00 + 147.466.086.209,07 = **497.466.086.209,07** (metode langsung: 497.466.086.209,07).

**K-102 neraca.** Aset = kas 497.466.086.209,07 + MK 1.936.527.077.304,60 + aset tetap neto 1.512.552.083.333,33 + AdP 20.000.000.000,00 + hak guna 0,00 + aset engine 39.563.265.163,64 = **4.006.108.512.010,64**. Liabilitas = MK 929.270.932.215,52 + pinjaman 1.475.000.000.000,00 + rekening koran 0,00 + sewa 0,00 = 2.404.270.932.215,52; ekuitas = modal 1.500.000.000.000,00 + saldo laba 101.837.579.795,12 = 1.601.837.579.795,12; jumlah **4.006.108.512.010,64**.

### 2027-02

**K-20 / K-10 kapasitas dan umpan.**
- unit proses utama: henti 0,387143; jam tersedia = 28 × 3 × 8 × 1 × (1 − 0,387143) = 411,8400; kapasitas = 74.131,20 ton.
- blending dan tangki penerima: henti 0,377143; jam tersedia = 28 × 3 × 8 × 1 × (1 − 0,377143) = 418,5600; kapasitas = 125.568,00 ton.
- unit amonia dan urea: henti 0,397143; jam tersedia = 28 × 3 × 8 × 1 × (1 − 0,397143) = 405,1200; kapasitas = 16.204,80 ton.
- Umpan gabungan diolah = 74.131,20 × 0,80 − 15.000 = **44.304,9600** ton.

**K-11 / K-24 harga komersial, NRV titik pisah, bobot.**
- produk ringan: harga komersial = (775,00 + 15,00) × 16.300 × (1 + -0,0100) = 12.748.230,00; NRV = 12.348.230,00; bobot = 12.348.230,00 ÷ 11.123.995,27 = **1,110054**
- produk tengah: harga komersial = (750,00 + 20,00) × 16.300 × (1 + -0,0100) = 12.425.490,00; NRV = 12.175.490,00; bobot = 12.175.490,00 ÷ 11.123.995,27 = **1,094525**
- produk berat: harga komersial = (490,00 + -15,00) × 16.300 × (1 + -0,0100) = 7.665.075,00; NRV = 7.565.075,00; bobot = 7.565.075,00 ÷ 11.123.995,27 = **0,680068**
- pupuk urea: harga komersial = (390,00 + 5,00) × 16.300 × (1 + 0,0000) = 6.438.500,00; bobot 1
- jasa olah umpan pelanggan: harga komersial = (0,00 + 0,00) × 16.300 × (1 + 0,0000) = 0,00; bobot 1
- Rata-rata NRV tertimbang ton masuk unit (input produksi K-21, tabel berikut; sebelum olah ulang) = 509.021.120.483,89 ÷ 45.758,8401 = 11.123.995,27.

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
| unit proses utama | 337,5491 | 3.645,5304 | 411,8400 | 0,819612 |
| blending dan tangki penerima | 225,5838 | 1.015,1270 | 418,5600 | 0,538952 |
| unit amonia dan urea | 264,4250 | 2.115,4002 | 405,1200 | 0,652708 |

Utilisasi penentu 0,819612; faktor serap = min(1; 0,819612 ÷ 0,85) = **0,964250**.

**K-23a / K-23b produk ikutan.**
- belerang: terbentuk 328,5142 ton; NRV = 2.450.000 × (1 − 8,00%) = 2.254.000; nilai masuk 740.471.072,56; target 475,1348; terjual = max(0; 211,9447 + 328,5142 − 475,1348) = 65,3241; rata-rata = (466.774.685,63 + 740.471.072,56) ÷ (211,9447 + 328,5142) = 2.233.742,05; HPP 145.917.137,19; pendapatan 160.043.987,82; biaya jual 12.803.519,03; saldo akhir 1.061.328.621,00.
- gas sisa terjual: terbentuk 1.372,7652 ton; NRV = 3.800.000 × (1 − 4,00%) = 3.648.000; nilai masuk 5.007.847.458,06; target 0,0000; terjual = max(0; 0,0000 + 1.372,7652 − 0,0000) = 1.372,7652; rata-rata = (0,00 + 5.007.847.458,06) ÷ (0,0000 + 1.372,7652) = 3.648.000,00; HPP 5.007.847.458,06; pendapatan 5.216.507.768,81; biaya jual 208.660.310,75; saldo akhir 0,00.
Kredit per produk: produk ringan 1.744.017.847,36; produk tengah 2.428.762.501,03; produk berat 1.575.538.182,22; pupuk urea 0,00; jasa olah umpan pelanggan 0,00.

**K-24..K-27 bahan.**
| Bahan | Pakai | Target akhir | Stok awal | Beli | Harga | Beli Rp | Rata-rata | Pakai Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| umpan olah | 45.575,9484 | 49.452,6136 | 22.052,8782 | 72.975,6837 | 9.166.100,00 | 668.902.414.634,84 | 9.121.119,0412 | 415.703.650.341,20 | 451.063.175.654,40 |
| gas umpan | 232.694,0186 | 0,0000 | 0,0000 | 232.694,0186 | 105.950,00 | 24.653.931.272,92 | 105.950,0000 | 24.653.931.272,92 | 0,00 |
| katalis dan bahan kimia penolong | 76.541,8171 | 256.067,8379 | 111.109,0893 | 221.500,5656 | 25.000,00 | 5.537.514.140,98 | 24.741,2983 | 1.893.743.924,64 | 6.335.450.749,40 |

Umpan per produk = input produksi × bobot × (1 − olah ulang); gas = input produksi urea × 22; kimia = produksi × resep.

**K-29..K-32 pool overhead.**
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 303.319.380,00 | 30.331.938,00 | 272.987.442,00 | 263.228.062,63 | 0,00 |
| staf pabrik | 651.760.000,00 | 0,00 | 651.760.000,00 | 628.459.393,01 | 0,00 |
| penyusutan pabrik | 9.486.822.153,97 | 0,00 | 9.486.822.153,97 | 9.147.665.540,22 | 0,00 |
| listrik pabrik | 3.030.075.000,00 | 1.818.045.000,00 | 1.212.030.000,00 | 1.168.699.579,77 | 1.003.025.015,80 |
| air dan utilitas | 1.515.037.500,00 | 757.518.750,00 | 757.518.750,00 | 730.437.237,36 | 208.963.544,96 |
| pemeliharaan mesin | 13.130.325.000,00 | 6.565.162.500,00 | 6.565.162.500,00 | 6.330.456.057,09 | 752.268.761,85 |
| pemeliharaan bangunan | 808.020.000,00 | 0,00 | 808.020.000,00 | 779.133.053,18 | 0,00 |
| rumah tangga pabrik | 1.212.030.000,00 | 0,00 | 1.212.030.000,00 | 1.168.699.579,77 | 0,00 |
| mutu dan sanitasi | 1.010.025.000,00 | 202.005.000,00 | 808.020.000,00 | 779.133.053,18 | 0,00 |
| asuransi pabrik | 2.222.055.000,00 | 0,00 | 2.222.055.000,00 | 2.142.615.896,25 | 0,00 |

Bagian mengikuti kegiatan = tarif × jam mesin total 827,5579 × 1,010025. Beban kapasitas menganggur = jumlah tetap − terserap = **857.878.393,51**.

**K-28, K-33, K-34, K-35 biaya produk.**
| Produk | Bahan | Upah langsung | Energi | Overhead | Kredit ikutan | Biaya produksi | WIP akhir | Biaya selesai | Biaya/ton | HPP | Susut | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| produk ringan | 152.470.924.284,12 | 213.600.149,15 | 2.472.068.182,88 | 5.857.183.650,24 | 1.744.017.847,36 | 159.269.758.419,03 | 5.688.205.657,82 | 162.660.928.786,53 | 11.725.792,05 | 155.853.224.342,95 | 150.825.700,98 | 80.830.715.637,29 |
| produk tengah | 196.650.465.194,63 | 277.849.287,98 | 3.207.834.307,98 | 7.642.257.557,69 | 2.428.762.501,03 | 205.349.643.847,26 | 7.333.915.851,69 | 211.283.304.529,68 | 11.541.753,27 | 204.542.766.790,46 | 131.963.075,35 | 136.392.103.706,40 |
| produk berat | 67.666.199.292,24 | 106.304.172,49 | 1.109.854.258,29 | 3.222.119.802,33 | 1.575.538.182,22 | 70.528.939.343,12 | 3.778.336.036,24 | 72.540.476.049,65 | 7.238.236,29 | 70.551.749.289,94 | 17.068.971,60 | 36.590.506.283,14 |
| pupuk urea | 25.166.841.188,74 | 402.524.053,41 | 5.603.166.198,39 | 12.202.500.510,87 | 0,00 | 43.375.031.951,42 | 774.554.141,99 | 43.748.946.813,48 | 4.030.204,05 | 46.347.346.604,53 | 14.950.756,97 | 10.363.381.849,46 |
| jasa olah umpan pelanggan | 296.895.579,03 | 199.133.056,96 | 2.225.719.687,50 | 5.551.786.441,92 | 0,00 | 8.273.534.765,42 | 0,00 | 8.273.534.765,42 | 551.568,98 | 8.273.534.765,42 | 0,00 | 0,00 |

Biaya/ton = (saldo jadi awal + biaya selesai) ÷ (stok awal + produksi). Harga gas bakar 105.950 (tanpa indeks). Biaya konversi diserap (upah + energi + overhead, kelima produk) = 50.293.901.318,10.

**K-39 / K-39a / K-39b aset kelolaan engine, provisi, dan hak ambil-atau-bayar.**
- Ambil-atau-bayar: minimum = 16.000 × 28 × 0,9 = 403.200; gas diambil 232.694,0186; kekurangan 170.505,9814; bayar 18.065.108.727,08; hangus 3.613.021.745,42; pemakaian hak = (1.500.000.000,00 + 18.065.108.727,08 − 3.613.021.745,42) × 0 ÷ 190.000 = 0,00; beban hak 3.613.021.745,42; saldo hak **15.952.086.981,66**.
- Katalis: (36.563.265.163,64 + 45.000.000.000,00) × 44.304,9600 ÷ 1.600.000 = 2.258.535.750,34; saldo 79.304.729.413,30.
- Turnaround: (3.000.000.000,00 + 60.000.000.000,00) ÷ 48 = 1.312.500.000,00; dihapus 3.000.000.000,00; saldo 58.687.500.000,00.
- Belanja 105.000.000.000,00; beban (deplesi total) 6.571.035.750,34; saldo aset engine 39.563.265.163,64 + 105.000.000.000,00 − 6.571.035.750,34 = **137.992.229.413,30**.
- Provisi: penambahan = max(0; 150.000.000.000 − 140.741.666.666,67) ÷ 240 = 38.576.388,89; akresi = 140.741.666.666,67 × 0,5% = 703.708.333,33; realisasi 0,00; saldo **141.483.951.388,89**.

**K-12..K-16 pendapatan.**
| Produk | Kanal | Volume | Harga | Kotor | Potongan | Klaim | Neto |
|---|---|---|---|---|---|---|---|
| produk ringan | pembeli komersial | 13.291,4880 | 12.748.230,00 | 169.442.946.066,24 | 0,00 | 169.442.946,07 | 169.273.503.120,17 |
| produk tengah | pembeli komersial | 10.633,1904 | 12.425.490,00 | 132.122.600.983,30 | 1.321.226.009,83 | 0,00 | 130.801.374.973,46 |
| produk tengah | pemerintah penugasan | 7.088,7936 | 12.118.840,93 | 85.907.962.051,99 | 0,00 | 442.176.393,04 | 85.465.785.658,95 |
| produk berat | pembeli komersial | 9.747,0912 | 7.665.075,00 | 74.712.185.079,84 | 1.120.682.776,20 | 224.136.555,24 | 73.367.365.748,40 |
| pupuk urea | pembeli komersial | 3.450,0000 | 6.438.500,00 | 22.212.825.000,00 | 0,00 | 0,00 | 22.212.825.000,00 |
| pupuk urea | pemerintah penugasan | 8.050,0000 | 4.433.224,46 | 35.687.456.885,49 | 0,00 | 351.499.137,71 | 35.335.957.747,78 |
| jasa olah umpan pelanggan | pelanggan jasa olah | 15.000,0000 | 950.000,00 | 14.250.000.000,00 | 0,00 | 0,00 | 14.250.000.000,00 |

Klaim subsidi per ton: produk tengah = max(0; 11.541.753,27 × (1 + 5,00%) − 9.000.000) = 3.118.840,93; pupuk urea = max(0; 4.030.204,05 × (1 + 10,00%) − 2.250.000) = 2.183.224,46.
Pendapatan bersih = neto 530.706.812.248,77 + produk ikutan 5.376.551.756,63 = **536.083.364.005,41**.

**K-37 beban pokok.** HPP produk 485.568.621.793,30 + kapasitas menganggur 857.878.393,51 + susut 314.808.504,90 + HPP ikutan 5.153.764.595,25 + beban aset engine 6.571.035.750,34 + penambahan provisi 38.576.388,89 + beban hak ambil-atau-bayar 3.613.021.745,42 = **502.117.707.171,60**.

**K-44 beban penjualan.** Promosi 50.501.250,00 + SDM JUAL 197.228.000,00 + penyusutan JUAL 281.250.000,00 + kerugian piutang -1.551.768.041,95 (cadangan 1.783.712.946,01 − 3.335.480.987,96) + distribusi 11.623.782.880,00 + biaya jual ikutan 221.463.829,78 = **10.822.457.917,83**.

**K-45 beban umum.** Beban tunai 989.824.500,00 + SDM UMUM 896.368.800,00 + penyusutan UMUM 166.666.666,67 + imbalan kerja 150.000.000,00 + amortisasi dibayar di muka 833.333.333,33 = **3.036.193.300,00**.

**K-100 lain-lain, keuangan, laba.** Lain-lain = laba pelepasan 0,00 + input 200.000.000,00 = 200.000.000,00. Laba usaha 20.307.005.615,98. Keuangan = bunga pinjaman 12.291.666.666,67 + rekening koran 0,00 + bunga sewa 0,00 + akresi 703.708.333,33 − pendapatan bunga 500.000.000,00 = 12.495.375.000,00. Laba sebelum pajak 7.811.630.615,98.

**K-83 PPh.** Penghasilan kena pajak kumulatif 60.480.322.661,00; PPh tahun berjalan 13.305.670.985,42; beban bulan ini 2.158.558.735,52; laba bersih **5.653.071.880,46**. Utang PPh = -13.852.887.750,10 + 2.158.558.735,52 − 25.000.000.000,00 = **-36.694.329.014,58**.

**K-80..K-82 PPN.** Keluaran = (530.706.812.248,77 + 5.376.551.756,63) × 11% = 58.969.170.040,59. Dasar masukan = bahan 699.093.860.048,75 + non-bahan 52.396.039.917,41 + capex 15.000.000.000,00 + belanja engine 105.000.000.000,00 + ambil-atau-bayar 18.065.108.727,08; PPN masukan × 11% × 90% = 88.065.945.860,63. Setoran 54.927.333.034,45. Saldo = 54.927.333.034,45 + 58.969.170.040,59 − 88.065.945.860,63 − 54.927.333.034,45 = **-29.096.775.820,04**.
Dasar non-bahan = beban umum tunai 989.824.500,00 + pool tunai 4–10 24.891.824.822,60 + energi 14.618.642.635,04 + promosi 50.501.250,00 + beban penjualan khusus engine 11.845.246.709,78.

**K-90..K-96 modal kerja.**
- Piutang: pembeli komersial 395.655.068.842,04 × 1,11 × 30 ÷ 28 = 470.546.921.158,57; pemerintah penugasan 120.801.743.406,73 × 1,11 × 60 ÷ 28 = 287.335.575.388,87; pelanggan jasa olah 14.250.000.000,00 × 1,11 × 30 ÷ 28 = 16.947.321.428,57.
- Utang bahan 699.093.860.048,75 × 1,099 × 30 ÷ 28 = 823.183.020.207,40; utang lain 52.396.039.917,41 × 1,099 × 30 ÷ 28 = 61.696.337.002,75; akrual (989.824.500,00 + 24.891.824.822,60 + 14.618.642.635,04) × 5 ÷ 28 = 7.232.194.992,43.
- THR 6.919.125.000,00, bonus 419.125.000,00, utang gaji 466.790.625,00, utang BPJS 76.762.285,71, imbalan kerja 25.100.000.000,00, provisi engine 141.483.951.388,89.
- Persediaan: bahan 457.398.626.403,80 + WIP 17.575.011.687,74 + jadi 264.176.707.476,29 + ikutan 1.061.328.621,00; dibayar di muka 8.333.333.333,33; hak ambil-atau-bayar 15.952.086.981,66.
- Aset modal kerja **1.537.543.199.533,82**; liabilitas modal kerja (termasuk PPN -29.096.775.820,04 dan PPh -36.694.329.014,58 bertanda) **1.000.786.201.667,58**.

**K-103 arus kas.** Operasi = laba bersih 5.653.071.880,46 + penyusutan total 16.505.774.570,98 − laba pelepasan 0,00 − kenaikan aset MK -398.983.877.770,77 + kenaikan liabilitas MK 71.515.269.452,06 = **492.657.993.674,27**. Investasi = hasil jual 0,00 − capex 15.000.000.000,00 − belanja engine 105.000.000.000,00 = **-120.000.000.000,00**. Pendanaan = −angsuran 25.000.000.000,00 − pokok sewa 1.500.000.000,00 − dividen 0,00 + rekening koran 0,00 = **-26.500.000.000,00**. Kas akhir = 497.466.086.209,07 + 346.157.993.674,27 = **843.624.079.883,35** (metode langsung: 843.624.079.883,35).

**K-102 neraca.** Aset = kas 843.624.079.883,35 + MK 1.537.543.199.533,82 + aset tetap neto 1.538.958.333.333,33 + AdP 0,00 + hak guna 30.842.742.874,67 + aset engine 137.992.229.413,30 = **4.088.960.585.038,47**. Liabilitas = MK 1.000.786.201.667,58 + pinjaman 1.450.000.000.000,00 + rekening koran 0,00 + sewa 30.683.731.695,31 = 2.481.469.933.362,89; ekuitas = modal 1.500.000.000.000,00 + saldo laba 107.490.651.675,58 = 1.607.490.651.675,58; jumlah **4.088.960.585.038,47**.

### 2027-03

**K-20 / K-10 kapasitas dan umpan.**
- unit proses utama: henti 0,030000; jam tersedia = 31 × 3 × 8 × 1 × (1 − 0,030000) = 721,6800; kapasitas = 129.902,40 ton.
- blending dan tangki penerima: henti 0,020000; jam tersedia = 31 × 3 × 8 × 1 × (1 − 0,020000) = 729,1200; kapasitas = 218.736,00 ton.
- unit amonia dan urea: henti 0,040000; jam tersedia = 31 × 3 × 8 × 1 × (1 − 0,040000) = 714,2400; kapasitas = 28.569,60 ton.
- Umpan gabungan diolah = 129.902,40 × 0,90 − 25.000 = **91.912,1600** ton.

**K-11 / K-24 harga komersial, NRV titik pisah, bobot.**
- produk ringan: harga komersial = (770,00 + 15,00) × 16.250 × (1 + -0,0100) = 12.628.687,50; NRV = 12.228.687,50; bobot = 12.228.687,50 ÷ 11.088.217,15 = **1,102854**
- produk tengah: harga komersial = (745,00 + 20,00) × 16.250 × (1 + -0,0100) = 12.306.937,50; NRV = 12.056.937,50; bobot = 12.056.937,50 ÷ 11.088.217,15 = **1,087365**
- produk berat: harga komersial = (505,00 + -15,00) × 16.250 × (1 + -0,0100) = 7.882.875,00; NRV = 7.782.875,00; bobot = 7.782.875,00 ÷ 11.088.217,15 = **0,701905**
- pupuk urea: harga komersial = (385,00 + 5,00) × 16.250 × (1 + 0,0000) = 6.337.500,00; bobot 1
- jasa olah umpan pelanggan: harga komersial = (0,00 + 0,00) × 16.250 × (1 + 0,0000) = 0,00; bobot 1
- Rata-rata NRV tertimbang ton masuk unit (input produksi K-21, tabel berikut; sebelum olah ulang) = 1.027.720.151.227,78 ÷ 92.685,7887 = 11.088.217,15.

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
| unit proses utama | 653,8099 | 7.061,1473 | 721,6800 | 0,905955 |
| blending dan tangki penerima | 453,6314 | 2.041,3411 | 729,1200 | 0,622163 |
| unit amonia dan urea | 645,4620 | 5.163,6960 | 714,2400 | 0,903705 |

Utilisasi penentu 0,905955; faktor serap = min(1; 0,905955 ÷ 0,85) = **1,000000**.

**K-23a / K-23b produk ikutan.**
- belerang: terbentuk 665,1887 ton; NRV = 2.500.000 × (1 − 8,00%) = 2.300.000; nilai masuk 1.529.934.109,12; target 429,1540; terjual = max(0; 475,1348 + 665,1887 − 429,1540) = 711,1695; rata-rata = (1.061.328.621,00 + 1.529.934.109,12) ÷ (475,1348 + 665,1887) = 2.272.392,52; HPP 1.616.056.326,31; pendapatan 1.777.923.829,47; biaya jual 142.233.906,36; saldo akhir 975.206.403,81.
- gas sisa terjual: terbentuk 2.780,5737 ton; NRV = 3.800.000 × (1 − 4,00%) = 3.648.000; nilai masuk 10.143.532.713,34; target 0,0000; terjual = max(0; 0,0000 + 2.780,5737 − 0,0000) = 2.780,5737; rata-rata = (0,00 + 10.143.532.713,34) ÷ (0,0000 + 2.780,5737) = 3.648.000,00; HPP 10.143.532.713,34; pendapatan 10.566.179.909,73; biaya jual 422.647.196,39; saldo akhir 0,00.
Kredit per produk: produk ringan 3.527.312.890,36; produk tengah 4.946.991.118,64; produk berat 3.199.162.813,46; pupuk urea 0,00; jasa olah umpan pelanggan 0,00.

**K-24..K-27 bahan.**
| Bahan | Pakai | Target akhir | Stok awal | Beli | Harga | Beli Rp | Rata-rata | Pakai Rp | Saldo akhir Rp |
|---|---|---|---|---|---|---|---|---|---|
| umpan olah | 92.311,5454 | 44.666,8768 | 49.452,6136 | 87.525,8086 | 9.057.500,00 | 792.765.011.468,18 | 9.080.468,0545 | 838.232.039.147,83 | 405.596.147.974,75 |
| gas umpan | 568.006,5645 | 0,0000 | 0,0000 | 568.006,5645 | 105.625,00 | 59.995.693.372,05 | 105.625,0000 | 59.995.693.372,05 | 0,00 |
| katalis dan bahan kimia penolong | 159.331,0991 | 231.287,0794 | 256.067,8379 | 134.550,3406 | 25.000,00 | 3.363.758.515,25 | 24.830,4093 | 3.956.256.410,58 | 5.742.952.854,07 |

Umpan per produk = input produksi × bobot × (1 − olah ulang); gas = input produksi urea × 22; kimia = produksi × resep.

**K-29..K-32 pool overhead.**
| Pool | Nilai (dasar) | Variabel | Tetap | Tetap terserap | Bagian mengikuti kegiatan |
|---|---|---|---|---|---|
| SDM tidak langsung | 303.319.380,00 | 30.331.938,00 | 272.987.442,00 | 272.987.442,00 | 0,00 |
| staf pabrik | 651.760.000,00 | 0,00 | 651.760.000,00 | 651.760.000,00 | 0,00 |
| penyusutan pabrik | 9.486.822.153,97 | 0,00 | 9.486.822.153,97 | 9.486.822.153,97 | 0,00 |
| listrik pabrik | 3.045.225.375,00 | 1.827.135.225,00 | 1.218.090.150,00 | 1.218.090.150,00 | 2.135.194.237,35 |
| air dan utilitas | 1.522.612.687,50 | 761.306.343,75 | 761.306.343,75 | 761.306.343,75 | 444.832.132,78 |
| pemeliharaan mesin | 4.060.300.500,00 | 2.030.150.250,00 | 2.030.150.250,00 | 2.030.150.250,00 | 1.601.395.678,01 |
| pemeliharaan bangunan | 812.060.100,00 | 0,00 | 812.060.100,00 | 812.060.100,00 | 0,00 |
| rumah tangga pabrik | 1.218.090.150,00 | 0,00 | 1.218.090.150,00 | 1.218.090.150,00 | 0,00 |
| mutu dan sanitasi | 1.015.075.125,00 | 203.015.025,00 | 812.060.100,00 | 812.060.100,00 | 0,00 |
| asuransi pabrik | 2.233.165.275,00 | 0,00 | 2.233.165.275,00 | 2.233.165.275,00 | 0,00 |

Bagian mengikuti kegiatan = tarif × jam mesin total 1.752,9033 × 1,015075. Beban kapasitas menganggur = jumlah tetap − terserap = **0,00**.

**K-28, K-33, K-34, K-35 biaya produk.**
| Produk | Bahan | Upah langsung | Energi | Overhead | Kredit ikutan | Biaya produksi | WIP akhir | Biaya selesai | Biaya/ton | HPP | Susut | Saldo jadi |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| produk ringan | 304.663.420.247,13 | 203.849.162,60 | 4.960.576.451,64 | 4.640.993.909,46 | 3.527.312.890,36 | 310.941.526.880,45 | 10.030.371.834,85 | 306.599.360.703,42 | 11.164.097,53 | 307.834.895.530,29 | 153.917.447,77 | 79.441.263.362,66 |
| produk tengah | 395.277.124.839,08 | 266.751.488,80 | 6.475.358.611,71 | 6.091.987.652,98 | 4.946.991.118,64 | 403.164.231.473,93 | 13.005.297.789,48 | 397.492.849.536,14 | 10.977.084,82 | 403.571.030.572,30 | 129.719.259,83 | 130.184.203.410,42 |
| produk berat | 140.494.618.759,15 | 104.481.121,57 | 2.314.367.246,15 | 2.617.105.978,94 | 3.199.162.813,46 | 142.331.410.292,35 | 6.887.003.723,82 | 139.222.742.604,77 | 6.910.506,57 | 139.735.108.768,68 | 17.466.888,60 | 36.060.673.230,63 |
| pupuk urea | 61.252.216.898,42 | 466.690.784,70 | 13.635.384.857,28 | 11.542.768.579,84 | 0,00 | 86.897.061.120,25 | 1.401.565.501,94 | 86.270.049.760,30 | 3.466.851,88 | 83.204.445.063,37 | 8.914.761,97 | 13.420.071.784,42 |
| jasa olah umpan pelanggan | 496.608.186,68 | 157.638.162,34 | 3.708.848.601,56 | 3.636.996.673,39 | 0,00 | 8.000.091.623,96 | 0,00 | 8.000.091.623,96 | 320.003,66 | 8.000.091.623,96 | 0,00 | 0,00 |

Biaya/ton = (saldo jadi awal + biaya selesai) ÷ (stok awal + produksi). Harga gas bakar 105.625 (tanpa indeks). Biaya konversi diserap (upah + energi + overhead, kelima produk) = 60.823.799.282,96.

**K-39 / K-39a / K-39b aset kelolaan engine, provisi, dan hak ambil-atau-bayar.**
- Ambil-atau-bayar: minimum = 16.000 × 31 × 0,9 = 446.400; gas diambil 568.006,5645; kekurangan 0,0000; bayar 0,00; hangus 0,00; pemakaian hak = (15.952.086.981,66 + 0,00 − 0,00) × 30.000 ÷ 185.000 = 2.586.824.915,95; beban hak 2.586.824.915,95; saldo hak **13.365.262.065,72**.
- Katalis: (79.304.729.413,30 + 0,00) × 91.912,1600 ÷ 1.550.000 = 4.702.625.147,48; saldo 74.602.104.265,82.
- Turnaround: (58.687.500.000,00 + 0,00) ÷ 47 = 1.248.670.212,77; dihapus 0,00; saldo 57.438.829.787,23.
- Belanja 0,00; beban (deplesi total) 5.951.295.360,24; saldo aset engine 137.992.229.413,30 + 0,00 − 5.951.295.360,24 = **132.040.934.053,05**.
- Provisi: penambahan = max(0; 150.000.000.000 − 141.483.951.388,89) ÷ 240 = 35.483.535,88; akresi = 141.483.951.388,89 × 0,5% = 707.419.756,94; realisasi 600.000.000,00; saldo **141.626.854.681,71**.

**K-12..K-16 pendapatan.**
| Produk | Kanal | Volume | Harga | Kotor | Potongan | Klaim | Neto |
|---|---|---|---|---|---|---|---|
| produk ringan | pembeli komersial | 27.573,6480 | 12.628.687,50 | 348.218.983.827,00 | 0,00 | 348.218.983,83 | 347.870.764.843,17 |
| produk tengah | pembeli komersial | 22.058,9184 | 12.306.937,50 | 271.477.730.066,40 | 2.714.777.300,66 | 0,00 | 268.762.952.765,74 |
| produk tengah | pemerintah penugasan | 14.705,9456 | 11.525.939,06 | 169.499.832.840,36 | 0,00 | 742.926.448,81 | 168.756.906.391,56 |
| produk berat | pembeli komersial | 20.220,6752 | 7.882.875,00 | 159.397.055.017,20 | 2.390.955.825,26 | 478.191.165,05 | 156.527.908.026,89 |
| pupuk urea | pembeli komersial | 7.200,0000 | 6.337.500,00 | 45.630.000.000,00 | 0,00 | 0,00 | 45.630.000.000,00 |
| pupuk urea | pemerintah penugasan | 16.800,0000 | 3.813.537,07 | 64.067.422.698,80 | 0,00 | 525.348.453,98 | 63.542.074.244,82 |
| jasa olah umpan pelanggan | pelanggan jasa olah | 25.000,0000 | 950.000,00 | 23.750.000.000,00 | 0,00 | 0,00 | 23.750.000.000,00 |

Klaim subsidi per ton: produk tengah = max(0; 10.977.084,82 × (1 + 5,00%) − 9.000.000) = 2.525.939,06; pupuk urea = max(0; 3.466.851,88 × (1 + 10,00%) − 2.250.000) = 1.563.537,07.
Pendapatan bersih = neto 1.074.840.606.272,18 + produk ikutan 12.344.103.739,20 = **1.087.184.710.011,38**.

**K-37 beban pokok.** HPP produk 942.345.571.558,61 + kapasitas menganggur 0,00 + susut 310.018.358,16 + HPP ikutan 11.759.589.039,65 + beban aset engine 5.951.295.360,24 + penambahan provisi 35.483.535,88 + beban hak ambil-atau-bayar 2.586.824.915,95 = **962.988.782.768,48**.

**K-44 beban penjualan.** Promosi 50.753.756,25 + SDM JUAL 197.228.000,00 + penyusutan JUAL 0,00 + kerugian piutang 1.481.537.715,65 (cadangan 3.265.250.661,66 − 1.783.712.946,01) + distribusi 24.160.364.480,00 + biaya jual ikutan 564.881.102,75 = **26.454.765.054,65**.

**K-45 beban umum.** Beban tunai 994.773.622,50 + SDM UMUM 896.368.800,00 + penyusutan UMUM 166.666.666,67 + imbalan kerja 150.000.000,00 + amortisasi dibayar di muka 833.333.333,33 = **3.041.142.422,50**.

**K-100 lain-lain, keuangan, laba.** Lain-lain = laba pelepasan -2.437.500.000,00 + input 0,00 = -2.437.500.000,00. Laba usaha 92.262.519.765,75. Keuangan = bunga pinjaman 12.083.333.333,33 + rekening koran 0,00 + bunga sewa 306.837.316,95 + akresi 707.419.756,94 − pendapatan bunga 500.000.000,00 = 12.597.590.407,23. Laba sebelum pajak 79.664.929.358,51.

**K-83 PPh.** Penghasilan kena pajak kumulatif 142.145.252.019,52; PPh tahun berjalan 31.271.955.444,29; beban bulan ini 17.966.284.458,87; laba bersih **61.698.644.899,64**. Utang PPh = -36.694.329.014,58 + 17.966.284.458,87 − 25.000.000.000,00 = **-43.728.044.555,71**.

**K-80..K-82 PPN.** Keluaran = (1.074.840.606.272,18 + 12.344.103.739,20) × 11% = 119.590.318.101,25. Dasar masukan = bahan 856.124.463.355,48 + non-bahan 74.953.259.990,48 + capex 0,00 + belanja engine 0,00 + ambil-atau-bayar 0,00; PPN masukan × 11% × 90% = 92.176.694.611,25. Setoran 0,00. Saldo = -29.096.775.820,04 + 119.590.318.101,25 − 92.176.694.611,25 − 0,00 = **-1.683.152.330,03**.
Dasar non-bahan = beban umum tunai 994.773.622,50 + pool tunai 4–10 18.087.951.260,64 + energi 31.094.535.768,34 + promosi 50.753.756,25 + beban penjualan khusus engine 24.725.245.582,75.

**K-90..K-96 modal kerja.**
- Piutang: pembeli komersial 818.791.625.635,80 × 1,11 × 30 ÷ 31 = 879.540.681.731,36; pemerintah penugasan 232.298.980.636,38 × 1,11 × 60 ÷ 31 = 499.068.132.592,99; pelanggan jasa olah 23.750.000.000,00 × 1,11 × 30 ÷ 31 = 25.512.096.774,19.
- Utang bahan 856.124.463.355,48 × 1,099 × 30 ÷ 31 = 910.529.792.155,81; utang lain 74.953.259.990,48 × 1,099 × 30 ÷ 31 = 79.716.418.770,52; akrual (994.773.622,50 + 18.087.951.260,64 + 31.094.535.768,34) × 5 ÷ 31 = 8.093.106.556,69.
- THR 0,00, bonus 628.687.500,00, utang gaji 421.617.338,71, utang BPJS 69.333.677,42, imbalan kerja 25.250.000.000,00, provisi engine 141.626.854.681,71.
- Persediaan: bahan 411.339.100.828,82 + WIP 31.324.238.850,10 + jadi 259.106.211.788,12 + ikutan 975.206.403,81; dibayar di muka 7.500.000.000,00; hak ambil-atau-bayar 13.365.262.065,72.
- Aset modal kerja **2.124.465.680.373,45**; liabilitas modal kerja (termasuk PPN -1.683.152.330,03 dan PPh -43.728.044.555,71 bertanda) **1.120.924.613.795,12**.

**K-103 arus kas.** Operasi = laba bersih 61.698.644.899,64 + penyusutan total 15.604.784.180,88 − laba pelepasan -2.437.500.000,00 − kenaikan aset MK 586.922.480.839,62 + kenaikan liabilitas MK 120.138.412.127,54 = **-387.043.139.631,56**. Investasi = hasil jual 15.000.000.000,00 − capex 0,00 − belanja engine 0,00 = **15.000.000.000,00**. Pendanaan = −angsuran 25.000.000.000,00 − pokok sewa 1.193.162.683,05 − dividen 150.000.000.000,00 + rekening koran 0,00 = **-176.193.162.683,05**. Kas akhir = 843.624.079.883,35 + -548.236.302.314,60 = **295.387.777.568,74** (metode langsung: 295.387.777.568,74).

**K-102 neraca.** Aset = kas 295.387.777.568,74 + MK 2.124.465.680.373,45 + aset tetap neto 1.513.208.333.333,33 + AdP 0,00 + hak guna 29.501.754.054,03 + aset engine 132.040.934.053,05 = **4.094.604.479.382,60**. Liabilitas = MK 1.120.924.613.795,12 + pinjaman 1.425.000.000.000,00 + rekening koran 0,00 + sewa 29.490.569.012,26 = 2.575.415.182.807,38; ekuitas = modal 1.500.000.000.000,00 + saldo laba 19.189.296.575,22 = 1.519.189.296.575,22; jumlah **4.094.604.479.382,60**.

## 4. Ringkasan pos laporan (rupiah, dibulatkan)

| Pos | Label | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|---|
| L1.13.PPH_YTD | PPh badan tahun berjalan | 11.147.112.250 | 13.305.670.985 | 31.271.955.444 |
| L1.13.PPH | Beban PPh badan bulan ini | 11.147.112.250 | 2.158.558.736 | 17.966.284.459 |
| L1.13.PAJAK_TANGGUHAN | Beban (manfaat) pajak tangguhan | 0 | 0 | 0 |
| L1.13.UTANG_PPH | Utang (lebih bayar) PPh badan | -13.852.887.750 | -36.694.329.015 | -43.728.044.556 |
| L1.13.PPH_FINAL | Beban PPh final | 0 | 0 | 0 |
| L1.13.SALDO_PPH_FINAL | Utang (dibayar di muka) PPh final | 0 | 0 | 0 |
| L1.13.PPN_KELUARAN | PPN keluaran | 122.755.784.661 | 58.969.170.041 | 119.590.318.101 |
| L1.13.DASAR_BELI_LAIN | Pembelian non-bahan kena PPN | 72.211.544.657 | 52.396.039.917 | 74.953.259.990 |
| L1.13.PPN_MASUKAN | PPN masukan | 67.828.451.627 | 88.065.945.861 | 92.176.694.611 |
| L1.13.SETOR_PPN | Setoran PPN | 20.000.000.000 | 54.927.333.034 | 0 |
| L1.13.SALDO_PPN | Saldo PPN kurang (lebih) bayar | 54.927.333.034 | -29.096.775.820 | -1.683.152.330 |
| L1.13.OCI_UKUR_ULANG | OCI pengukuran kembali imbalan kerja | 0 | 0 | 0 |
| L1.13.OCI_LINDUNG | OCI lindung nilai arus kas | 0 | 0 | 0 |
| L1.13.OCI | Penghasilan komprehensif lain | 0 | 0 | 0 |
| L1.13.AKUM_OCI | Akumulasi penghasilan komprehensif lain | 0 | 0 | 0 |
| L1.13.MODAL | Modal disetor | 1.500.000.000.000 | 1.500.000.000.000 | 1.500.000.000.000 |
| L1.13.SALDO_LABA | Saldo laba | 101.837.579.795 | 107.490.651.676 | 19.189.296.575 |
| L1.15.PENDAPATAN | Pendapatan bersih | 1.115.961.678.737 | 536.083.364.005 | 1.087.184.710.011 |
| L1.15.HPP | Beban pokok penjualan | 1.025.552.668.727 | 502.117.707.172 | 962.988.782.768 |
| L1.15.LABA_KOTOR | Laba kotor | 90.409.010.011 | 33.965.656.834 | 124.195.927.243 |
| L1.15.BEBAN_JUAL | Beban penjualan | 26.009.049.166 | 10.822.457.918 | 26.454.765.055 |
| L1.15.BEBAN_UMUM | Beban umum dan administrasi | 3.031.268.800 | 3.036.193.300 | 3.041.142.423 |
| L1.15.LAIN | Pendapatan (beban) lain-lain | 0 | 200.000.000 | -2.437.500.000 |
| L1.15.EBIT | Laba usaha | 61.368.692.045 | 20.307.005.616 | 92.262.519.766 |
| L1.15.PENY_TOTAL | Penyusutan | 14.884.651.503 | 16.505.774.571 | 15.604.784.181 |
| L1.15.EBITDA | Laba usaha sebelum penyusutan (EBITDA) | 76.253.343.548 | 36.812.780.187 | 107.867.303.947 |
| L1.15.KEUANGAN | Beban keuangan bersih | 12.700.000.000 | 12.495.375.000 | 12.597.590.407 |
| L1.15.LSP | Laba sebelum pajak | 48.668.692.045 | 7.811.630.616 | 79.664.929.359 |
| L1.15.LABA_BERSIH | Laba bersih | 37.521.579.795 | 5.653.071.880 | 61.698.644.900 |
| L1.15.LABA_KOMPREHENSIF | Laba komprehensif | 37.521.579.795 | 5.653.071.880 | 61.698.644.900 |
| L1.15.KAS | Kas dan setara kas | 497.466.086.209 | 843.624.079.883 | 295.387.777.569 |
| L1.15.MK_ASET | Aset modal kerja | 1.936.527.077.305 | 1.537.543.199.534 | 2.124.465.680.373 |
| L1.15.MK_LIAB | Liabilitas modal kerja | 929.270.932.216 | 1.000.786.201.668 | 1.120.924.613.795 |
| L1.15.TOTAL_ASET | Jumlah aset | 4.006.108.512.011 | 4.088.960.585.038 | 4.094.604.479.383 |
| L1.15.TOTAL_LIAB | Jumlah liabilitas | 2.404.270.932.216 | 2.481.469.933.363 | 2.575.415.182.807 |
| L1.15.EKUITAS | Ekuitas | 1.601.837.579.795 | 1.607.490.651.676 | 1.519.189.296.575 |
| L1.15.AK_OPERASI | Arus kas operasi | 192.466.086.209 | 492.657.993.674 | -387.043.139.632 |
| L1.15.AK_INVESTASI | Arus kas investasi | -20.000.000.000 | -120.000.000.000 | 15.000.000.000 |
| L1.15.AK_PENDANAAN_DASAR | Arus kas pendanaan sebelum rekening koran | -25.000.000.000 | -26.500.000.000 | -176.193.162.683 |
| L1.15.AK_PENDANAAN | Arus kas pendanaan | -25.000.000.000 | -26.500.000.000 | -176.193.162.683 |
| L1.15.ARUS_KAS_BERSIH | Arus kas bersih | 147.466.086.209 | 346.157.993.674 | -548.236.302.315 |

Akun TB yang baru atau berganti isi di revisi 11 (O.2):

| Akun | 2027-01 | 2027-02 | 2027-03 |
|---|---|---|---|
| BIAYA_DISERAP | -55.611.044.579 | -105.904.945.897 | -166.728.745.180 |
| K3_BEBAN_HAK_BAHAN | 500.000.000 | 4.113.021.745 | 6.699.846.661 |
| K3_HAK_BAHAN | 1.500.000.000 | 15.952.086.982 | 13.365.262.066 |
| K3_DEPLESI | 6.436.734.836 | 13.007.770.587 | 18.959.065.947 |
| K3_ASET_ENGINE | 39.563.265.164 | 137.992.229.413 | 132.040.934.053 |
| IDLE | 0 | 857.878.394 | 857.878.394 |

Kontrol TB: jumlah akun neraca nol; jumlah akun laba rugi = minus laba bersih kumulatif + saldo IDLE, di ketiga bulan.

Baris `AKUN:` (saldo akun TB; akun laba rugi kumulatif sejak Januari; debit positif) ada di `kunci.csv`.

