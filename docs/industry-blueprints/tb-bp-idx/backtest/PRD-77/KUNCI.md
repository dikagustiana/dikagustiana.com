# KUNCI PRD-77: produsen listrik swasta (E3 pembangkitan + E5 perjanjian jual beli tenaga listrik)

Dihitung tangan oleh penyusun kunci dari `KEBIJAKAN.md` PRD-77 dan `masukan/` apa adanya, dengan skrip aritmetika sendiri (`/home/claude/skenario_prd77/kunci/hitung.py`, Fraction presisi penuh). Angka di bawah dibulatkan untuk dibaca; `kunci.csv` dibulatkan ke rupiah penuh hanya pada angka akhir.

## 1. Cerita bisnis (rekaan)

Perusahaan rekaan memiliki pembangkit termal dua unit yang menjual seluruh listriknya ke satu pembeli tunggal lewat perjanjian jual beli tenaga listrik jangka panjang. Engine pembangkitan (E3) membakar bahan bakar utama (MMBtu) dan bahan kimia, memakai air baku pendingin, menghasilkan abu yang dijual sebagai produk ikutan, dan memikul overhead pembangkit, penggantian komponen utama, provisi pembongkaran, serta kekurangan ambil-atau-bayar bahan bakar. E3 tidak punya pendapatan listrik. Engine perjanjian (E5) menagih kapasitas tersedia (MW-jam) dan energi neto (kWh), dicatat dengan model konsesi campuran: 60% nilai konstruksi sistem tambahan menjadi aset keuangan berbunga efektif yang dilunasi bagian dijamin pembayaran kapasitas; 40% menjadi hak takberwujud yang diamortisasi. Februari ada overhaul tiga hari (kapasitas kontrak) dan permintaan rendah (38 juta kWh, di bawah minimum ambil-atau-bayar pembeli 40 juta kWh); Maret ada derating 5 MW, denda ketersediaan 1%, dan kenaikan indeks bahan bakar 3%.

## 2. Angka masukan dalam bahasa biasa

- kWh neto diminta pembeli: Jan 55.000.000, Feb 38.000.000, Mar 57.000.000. Dipakai dua kali: volume dan produksi E3, permintaan energi E5 (K-151).
- Inflasi per bulan 0,4% / 0,3% / 0,5%; kenaikan upah 4% di Februari. Indeks inflasi: Januari 1,004000, Februari 1,007012, Maret 1,012047; indeks upah: Januari 1,00, Februari 1,04, Maret 1,04.
- Eskalasi tarif 1,5% di Januari (indeks tarif 1,015 sepanjang kuartal); eskalasi bahan bakar 3% di Maret; porsi komponen bahan bakar tarif 75%. Indeks energi: Januari 1,003750, Februari 1,003750, Maret 1,026250.
- Tarif kapasitas dasar Rp400.000/MW-jam (porsi dijamin 60%, jadi bagian pendapatan 40%); tarif energi dasar Rp780/kWh; minimum ambil-atau-bayar pembeli 40.000.000 kWh; sengketa 0,4% atas energi; aset kontrak 10 hari belum bernota.
- Kapasitas kontrak terbukti 90 MW, kapasitas neto terpasang 92.000 kW, 24 jam/hari; overhaul 3 hari Februari (tipe kapasitas); derating Maret 5 MW dan 5.000 kW; okupansi normal 75%.
- Pembangkit: 2 unit × 3 shift × 8 jam, henti paksa 2%, pemakaian sendiri 8%, heat rate 0,01 MMBtu per kWh bruto (+ susut opname 0,5%), bahan kimia 0,0004 kg/kWh bruto, jam mesin 0,00002 dan jam orang 0,00012 per kWh bruto, kapasitas normal 80%.
- Harga bahan bakar kontrak Rp55.000/MMBtu (Maret Rp56.650), potongan mutu 1%; bahan kimia Rp12.000/kg; stok 15 dan 30 hari. Minimum beli bahan bakar 540.000 MMBtu/bulan, kekurangan dibayar 30 hari.
- Abu 0,00005 ton/kWh bruto, harga Rp60.000/ton, biaya olah dan jual 30%, stok 10 hari. Air pendingin 0,0015 m³/kWh bruto × Rp6.000.
- Komponen utama Rp9 miliar diganti Februari, komponen lama tercatat Rp2,5 miliar dihapus, sisa umur 36 / 35 / 34 bulan (termasuk bulan berjalan). Estimasi pembongkaran NK Rp31,5 miliar, sisa umur pembangkit 300/299/298 bulan, diskonto 7%, dibayar Rp80 juta Maret.
- Konstruksi EPC Rp9 / 6 / 12 miliar, margin 5%, utang kontraktor 45 hari; bunga implisit aset keuangan 10,5%; kapitalisasi bunga 2% atas hak; amortisasi hak 25% garis lurus (sisa 288/287/286 bulan) dan 75% menurut lalu lintas (sisa 15,8 / 15,745 / 15,707 miliar).
- Porsi biaya bersama E3 85% dan E5 15% (jumlah 1). SDM: LANGSUNG 42 orang, TIDAK_LANGSUNG 30, STAF_PABRIK 16, JUAL 3, UMUM 22; THR dibayar Maret.
- Kredit investasi Rp1,5 triliun 9,5% angsuran Rp8 miliar/bulan; rekening koran plafon Rp100 miliar 11%; kas minimum Rp30 miliar; kas dibatasi 46 / 46 / 47 miliar; dividen Rp10 miliar Maret; PPh 29 Rp2,5 miliar Maret.


## 3.1 Januari 2027 (31 hari)

### E3 pembangkitan
- Henti total = 0 hari overhaul ÷ 31 + 2% = 2,0000% (K-20).
- Jam tersedia = 31 × 3 × 8 × 2 × (1 − 2,0000%) = 1.458,2400 jam.
- kWh bruto = 55.000.000 ÷ 0,92 = 59.782.608,70; abu terbentuk = × 0,00005 = 2.989,1304 ton (K-21).
- Jam mesin = 1.195,6522; jam orang = 7.173,9130; utilisasi = 1.195,6522 ÷ 1.458,2400 = 0,819928; faktor serap = min(1; ÷ 0,8) = 1,000000 (K-22, K-31).
- bahan bakar utama: pemakaian rencana 600.815,2174; target stok = 415.108,70 × hari stok ÷ 31 = 200.859,0463; beli = max(0; 600.815,22 + 200.859,05 − 290.000,00) = 511.674,2637 × Rp54.450,00 = Rp27.860.663.657; harga rata = (Rp15.790.500.000 + Rp27.860.663.657) ÷ (290.000,00 + 511.674,26) = Rp54.450,0000; pemakaian Rp32.714.388.587; saldo akhir Rp10.936.775.070 (K-24..K-27).
- bahan kimia dan penolong: pemakaian rencana 23.913,0435; target stok = 16.521,74 × hari stok ÷ 31 = 15.988,7798; beli = max(0; 23.913,04 + 15.988,78 − 24.000,00) = 15.901,8233 × Rp12.000,00 = Rp190.821.879; harga rata = (Rp288.000.000 + Rp190.821.879) ÷ (24.000,00 + 15.901,82) = Rp12.000,0000; pemakaian Rp286.956.522; saldo akhir Rp191.865.358 (K-24..K-27).
- Kekurangan ambil-atau-bayar = max(0; 540.000 − 511.674,2637) × Rp54.450,00 = Rp1.542.336.343; utang = × 30 ÷ 31 = Rp1.492.583.558 (K-17a).
- Abu: NRV = 60.000 × 0,7 = Rp42.000/ton; kredit = 2.989,1304 × NRV = Rp125.543.478; target stok = 2.065,2174 × 10 ÷ 31 = 666,1992; terjual = 900,0000 + 2.989,1304 − 666,1992 = 3.222,9313 ton; nilai rata = Rp42.000,0000; beban pokok abu Rp135.363.114; penjualan abu = 3.222,9313 × 60.000 = Rp193.375.877; olah dan jual 30% = Rp58.012.763; saldo abu Rp27.980.365 (K-15, K-23a, K-23b).
- Energi proses = 59.782.608,70 × 0,0015 × 6.000 × 1,004000 = Rp540.195.652 (K-28).
- Pool E3 (bagian dasar; variabel / tetap / terserap):
  - SDM tidak langsung: Rp252.845.250; var Rp25.284.525; tetap Rp227.560.725; terserap Rp227.560.725.
  - staf pembangkit: Rp289.477.813; var Rp0; tetap Rp289.477.813; terserap Rp289.477.813.
  - penyusutan pembangkit: Rp492.291.667; var Rp0; tetap Rp492.291.667; terserap Rp492.291.667.
  - listrik pembangkit: Rp0; var Rp0; tetap Rp0; terserap Rp0.
  - air dan utilitas: Rp401.600.000; var Rp200.800.000; tetap Rp200.800.000; terserap Rp200.800.000.
  - pemeliharaan mesin: Rp2.510.000.000; var Rp753.000.000; tetap Rp1.757.000.000; terserap Rp1.757.000.000.
  - pemeliharaan bangunan: Rp301.200.000; var Rp0; tetap Rp301.200.000; terserap Rp301.200.000.
  - keamanan dan rumah tangga: Rp351.400.000; var Rp0; tetap Rp351.400.000; terserap Rp351.400.000.
  - pemantauan emisi dan laboratorium: Rp251.000.000; var Rp50.200.000; tetap Rp200.800.000; terserap Rp200.800.000.
  - asuransi pembangkit: Rp1.204.800.000; var Rp0; tetap Rp1.204.800.000; terserap Rp1.204.800.000.
  - Bagian bertarif: listrik 150.000 × jam mesin × indeks = Rp180.065.217; air 50.000 × … = Rp60.021.739; pemeliharaan 1.500.000 × … = Rp1.800.652.174.
- Beban kapasitas menganggur E3 = Rp0; overhead produk = alokasi Rp6.054.614.730 + bertarif Rp2.040.739.130 = Rp8.095.353.860 (K-29..K-32).
- Upah langsung = SDM LANGSUNG Rp518.641.200 × 0,85 = Rp440.845.020 (K-33).
- Biaya produksi = bahan Rp33.001.345.109 + upah Rp440.845.020 + energi Rp540.195.652 + overhead Rp8.095.353.860 − kredit abu Rp125.543.478 = Rp41.952.196.163 = beban pokok listrik (K-34, K-35).
- Komponen utama: deplesi = Rp24.000.000.000 ÷ 36 + hapus Rp0 = Rp666.666.667; tambah Rp0; saldo Rp23.333.333.333 (K-17b).
- Provisi pembongkaran: tambah = max(0; 31,5 M − Rp30.000.000.000) ÷ 300 = Rp5.000.000; akresi = × 7% ÷ 12 = Rp175.000.000; bayar Rp0; saldo Rp30.180.000.000 (K-17c).
- Beban pokok E3 = 41.952.196.163 + menganggur 0 + abu 135.363.114 + deplesi 666.666.667 + provisi 5.000.000 + ambil-atau-bayar 1.542.336.343 = Rp44.301.562.286 (K-37).

### E5 perjanjian
- kapasitas kontrak tersedia: kapasitas = 90 × 31 hari × 24 = 66.960; permintaan 66.960; terjual 66.960; ditagih 66.960; tarif Rp162.400,0000; kotor Rp10.874.304.000; denda Rp0; sengketa Rp0; neto Rp10.874.304.000 (K-111..K-116).
- energi neto terkirim: kapasitas = 92.000 × 31 hari × 24 = 68.448.000; permintaan 55.000.000; terjual 55.000.000; ditagih 55.000.000; tarif Rp782,9250; kotor Rp43.060.875.000; denda Rp0; sengketa Rp172.243.500; neto Rp42.888.631.500 (K-111..K-116).
- Okupansi total = (66.960 + 55.000.000) ÷ (66.960 + 68.448.000) = 0,803722; faktor serap = min(1; ÷ 0,75) = 1,000000.
- Aset kontrak = Rp53.762.935.500 × 10 ÷ 31 = Rp17.342.882.419 (K-117).
- Perlengkapan: pakai 1.100,0000; beli 735,4839 × Rp25.000; harga rata Rp25.000,0000; saldo Rp18.387.097. Energi langsung kapasitas = 66.960 × 0,5 × 1.500 × indeks = Rp50.420.880.
- Pool E5 dasar: SDM tidak langsung Rp44.619.750; staf penagihan Rp51.084.320; penyusutan bersama Rp86.875.000; listrik kantor Rp30.120.000; air dan utilitas Rp8.032.000; pemeliharaan perangkat Rp25.100.000; pemeliharaan ruang Rp15.060.000; kebersihan dan keamanan Rp20.080.000; mutu layanan Rp12.048.000; asuransi operasi Rp10.040.000. Bertarif: listrik Rp10.179.757, air Rp2.764.361, pemeliharaan Rp15.269.635. Menganggur E5 Rp0.
- Beban pokok kapasitas kontrak tersedia = perlengkapan Rp0 + upah Rp12.013.173 + energi Rp50.420.880 + overhead Rp55.638.785 = Rp118.072.838 (K-134).
- Beban pokok energi neto terkirim = perlengkapan Rp27.500.000 + upah Rp65.783.007 + energi Rp0 + overhead Rp275.634.039 = Rp368.917.046 (K-134).
- Konstruksi: beban Rp9.000.000.000, pendapatan × 1,05 = Rp9.450.000.000; utang kontraktor = × 1,11 × 45 ÷ 31 = Rp14.501.612.903, paling besar saldo awal + tagihan Rp23.990.000.000, jadi Rp14.501.612.903 (K-141).
- Aset keuangan: Rp1.650.000.000.000 + tambah 60% Rp5.670.000.000 + bunga efektif (× 10,5% ÷ 12) Rp14.437.500.000 − penerimaan dijamin (0,6 × 400.000 × 1,015 × 66.960) Rp16.311.456.000 = Rp1.653.796.044.000 (K-142).
- Hak: bunga dikapitalisasi = min(Rp950.000.000.000 × 2% ÷ 12; bunga pinjaman Rp11.875.000.000) = Rp1.583.333.333; tambah = 40% konstruksi + bunga = Rp5.363.333.333; lalu lintas 55.066.960; amortisasi = (Rp950.000.000.000 + Rp5.363.333.333) × (0,25 × 1/288 + 0,75 × 0,00348525) = Rp3.326.568.946; saldo Rp952.036.764.388 (K-143..K-145).
- Beban pokok E5 = per tipe Rp486.989.883 + menganggur Rp0 + konstruksi Rp9.000.000.000 + amortisasi Rp3.326.568.946 = Rp12.813.558.829 (K-137).

### Lapis umum
- Pendapatan bersih = neto E5 Rp53.762.935.500 + konstruksi Rp9.450.000.000 + abu Rp193.375.877 = **Rp63.406.311.377**.
- Beban pokok = E3 Rp44.301.562.286 + E5 Rp12.813.558.829 = **Rp57.115.121.115**; laba kotor Rp6.291.190.261.
- Beban penjualan = SDM JUAL Rp67.491.600 + penyusutan JUAL Rp17.187.500 + kerugian piutang (Rp115.503.597 − Rp112.000.000) Rp3.503.597 + olah abu Rp58.012.763 = **Rp146.195.460**.
- Beban umum = 14 pos tunai Rp958.820.000 + SDM UMUM Rp584.936.000 + penyusutan UMUM Rp50.000.000 + imbalan Rp60.000.000 + amortisasi di muka Rp233.333.333 + jasa manajemen Rp125.000.000 = **Rp2.012.089.333**.
- Lain-lain = laba lepas Rp0 + input Rp0 − provisi Rp0 + bunga efektif Rp14.437.500.000 = **Rp14.437.500.000**; laba usaha **Rp18.570.405.468**.
- Penyusutan total = register Rp646.354.167 + hak guna Rp0 + deplesi Rp666.666.667 + amortisasi hak Rp3.326.568.946 = Rp4.639.589.779; EBITDA Rp23.209.995.247.
- Beban keuangan = bunga KI Rp11.875.000.000 + RK Rp0 + sewa Rp0 + akresi Rp175.000.000 − kapitalisasi Rp1.583.333.333 − pendapatan bunga Rp180.000.000 = **Rp10.286.666.667**; laba sebelum pajak **Rp8.283.738.801**.
- PPh: PKP kumulatif Rp8.403.738.801 × 22% = Rp1.848.822.536; beban bulan ini Rp1.848.822.536; pajak tangguhan = Rp-2.350.000.000 − Rp-2.400.000.000 = Rp50.000.000; laba bersih **Rp6.384.916.265**; OCI Rp0.
- PPN keluaran = (Rp53.762.935.500 + Rp193.375.877) × 11% = Rp5.935.194.251; PPN masukan = (bahan Rp28.069.872.633 + non-bahan Rp8.816.882.179 + capex Rp3.600.000.000 + engine Rp9.000.000.000) × 11% = Rp5.443.543.029; setoran Rp2.500.000.000; saldo PPN Rp2.500.000.000 → **Rp491.651.222**.
- Utang PPh = Rp2.500.000.000 + Rp1.848.822.536 − PPh 25 Rp1.500.000.000 − PPh 29 Rp0 = **Rp2.848.822.536**.
- Piutang = Rp53.762.935.500 × 1,11 × 30 ÷ 31 = Rp57.751.798.456; utang bahan = Rp28.069.872.633 × 1,11 × 30 ÷ 31 = Rp30.152.476.087; utang lain = Rp8.816.882.179 × 1,11 × 30 ÷ 31 = Rp9.471.037.954; akrual = (Rp958.820.000 + Rp7.800.049.416) × 6 ÷ 31 = Rp1.695.265.048.
- Aset modal kerja **Rp1.742.516.895.835**; liabilitas modal kerja **Rp98.716.863.325** (termasuk provisi pembongkaran, utang ambil-atau-bayar, utang kontraktor, PPN dan PPh bertanda).
- Arus kas operasi = laba bersih + penyusutan + pajak tangguhan − laba lepas − Δaset MK (Rp3.285.095.835) + Δliab MK (Rp655.175.260) − pengukuran kembali Rp0 = **Rp8.444.585.469**.
- Investasi = hasil lepas Rp0 − capex Rp3.600.000.000 − komponen Rp0 − tambah hak Rp5.363.333.333 − Δkas dibatasi Rp1.000.000.000 = **Rp-9.963.333.333**.
- Pendanaan sebelum revolver = − angsuran Rp8.000.000.000 − pokok sewa Rp0 − dividen Rp0 = Rp-8.000.000.000; kas sebelum revolver Rp50.481.252.136; revolver Rp0; pendanaan **Rp-8.000.000.000**.
- Kas akhir = Rp60.000.000.000 + Rp-9.518.747.864 = **Rp50.481.252.136** (cek metode langsung: Rp50.481.252.136).
- Neraca: aset **Rp2.893.221.891.525** = liabilitas Rp1.590.716.863.325 + ekuitas Rp1.302.505.028.200 (selisih 0,000000).

## 3.2 Februari 2027 (28 hari)

### E3 pembangkitan
- Henti total = 3 hari overhaul ÷ 28 + 2% = 12,7143% (K-20).
- Jam tersedia = 28 × 3 × 8 × 2 × (1 − 12,7143%) = 1.173,1200 jam.
- kWh bruto = 38.000.000 ÷ 0,92 = 41.304.347,83; abu terbentuk = × 0,00005 = 2.065,2174 ton (K-21).
- Jam mesin = 826,0870; jam orang = 4.956,5217; utilisasi = 826,0870 ÷ 1.173,1200 = 0,704179; faktor serap = min(1; ÷ 0,8) = 0,880224 (K-22, K-31).
- bahan bakar utama: pemakaian rencana 415.108,6957; target stok = 622.663,04 × hari stok ÷ 28 = 333.569,4876; beli = max(0; 415.108,70 + 333.569,49 − 200.859,05) = 547.819,1369 × Rp54.450,00 = Rp29.828.752.007; harga rata = (Rp10.936.775.070 + Rp29.828.752.007) ÷ (200.859,05 + 547.819,14) = Rp54.450,0000; pemakaian Rp22.602.668.478; saldo akhir Rp18.162.858.599 (K-24..K-27).
- bahan kimia dan penolong: pemakaian rencana 16.521,7391; target stok = 24.782,61 × hari stok ÷ 28 = 26.552,7950; beli = max(0; 16.521,74 + 26.552,80 − 15.988,78) = 27.085,7544 × Rp12.000,00 = Rp325.029.052; harga rata = (Rp191.865.358 + Rp325.029.052) ÷ (15.988,78 + 27.085,75) = Rp12.000,0000; pemakaian Rp198.260.870; saldo akhir Rp318.633.540 (K-24..K-27).
- Kekurangan ambil-atau-bayar = max(0; 540.000 − 547.819,1369) × Rp54.450,00 = Rp0; utang = × 30 ÷ 28 = Rp0 (K-17a).
- Abu: NRV = 60.000 × 0,7 = Rp42.000/ton; kredit = 2.065,2174 × NRV = Rp86.739.130; target stok = 3.097,8261 × 10 ÷ 28 = 1.106,3665; terjual = 666,1992 + 2.065,2174 − 1.106,3665 = 1.625,0501 ton; nilai rata = Rp42.000,0000; beban pokok abu Rp68.252.104; penjualan abu = 1.625,0501 × 60.000 = Rp97.503.005; olah dan jual 30% = Rp29.250.902; saldo abu Rp46.467.391 (K-15, K-23a, K-23b).
- Energi proses = 41.304.347,83 × 0,0015 × 6.000 × 1,007012 = Rp374.345.765 (K-28).
- Pool E3 (bagian dasar; variabel / tetap / terserap):
  - SDM tidak langsung: Rp262.959.060; var Rp26.295.906; tetap Rp236.663.154; terserap Rp208.316.652.
  - staf pembangkit: Rp300.687.006; var Rp0; tetap Rp300.687.006; terserap Rp264.672.000.
  - penyusutan pembangkit: Rp560.682.097; var Rp0; tetap Rp560.682.097; terserap Rp493.525.989.
  - listrik pembangkit: Rp0; var Rp0; tetap Rp0; terserap Rp0.
  - air dan utilitas: Rp402.804.800; var Rp201.402.400; tetap Rp201.402.400; terserap Rp177.279.281.
  - pemeliharaan mesin: Rp2.517.530.000; var Rp755.259.000; tetap Rp1.762.271.000; terserap Rp1.551.193.705.
  - pemeliharaan bangunan: Rp302.103.600; var Rp0; tetap Rp302.103.600; terserap Rp265.918.921.
  - keamanan dan rumah tangga: Rp352.454.200; var Rp0; tetap Rp352.454.200; terserap Rp310.238.741.
  - pemantauan emisi dan laboratorium: Rp251.753.000; var Rp50.350.600; tetap Rp201.402.400; terserap Rp177.279.281.
  - asuransi pembangkit: Rp1.208.414.400; var Rp0; tetap Rp1.208.414.400; terserap Rp1.063.675.683.
  - Bagian bertarif: listrik 150.000 × jam mesin × indeks = Rp124.781.922; air 50.000 × … = Rp41.593.974; pemeliharaan 1.500.000 × … = Rp1.247.819.217.
- Beban kapasitas menganggur E3 = Rp613.980.005; overhead produk = alokasi Rp5.545.408.158 + bertarif Rp1.414.195.113 = Rp6.959.603.271 (K-29..K-32).
- Upah langsung = SDM LANGSUNG Rp539.386.848 × 0,85 = Rp458.478.821 (K-33).
- Biaya produksi = bahan Rp22.800.929.348 + upah Rp458.478.821 + energi Rp374.345.765 + overhead Rp6.959.603.271 − kredit abu Rp86.739.130 = Rp30.506.618.074 = beban pokok listrik (K-34, K-35).
- Komponen utama: deplesi = Rp23.333.333.333 ÷ 35 + hapus Rp2.500.000.000 = Rp3.166.666.667; tambah Rp9.000.000.000; saldo Rp29.166.666.667 (K-17b).
- Provisi pembongkaran: tambah = max(0; 31,5 M − Rp30.180.000.000) ÷ 299 = Rp4.414.716; akresi = × 7% ÷ 12 = Rp176.050.000; bayar Rp0; saldo Rp30.360.464.716 (K-17c).
- Beban pokok E3 = 30.506.618.074 + menganggur 613.980.005 + abu 68.252.104 + deplesi 3.166.666.667 + provisi 4.414.716 + ambil-atau-bayar 0 = Rp34.359.931.565 (K-37).

### E5 perjanjian
- kapasitas kontrak tersedia: kapasitas = 90 × 25 hari × 24 = 54.000; permintaan 60.480; terjual 54.000; ditagih 54.000; tarif Rp162.400,0000; kotor Rp8.769.600.000; denda Rp0; sengketa Rp0; neto Rp8.769.600.000 (K-111..K-116).
- energi neto terkirim: kapasitas = 92.000 × 28 hari × 24 = 61.824.000; permintaan 38.000.000; terjual 38.000.000; ditagih 40.000.000; tarif Rp782,9250; kotor Rp31.317.000.000; denda Rp0; sengketa Rp125.268.000; neto Rp31.191.732.000 (K-111..K-116).
- Okupansi total = (54.000 + 38.000.000) ÷ (54.000 + 61.824.000) = 0,614984; faktor serap = min(1; ÷ 0,75) = 0,819979.
- Aset kontrak = Rp39.961.332.000 × 10 ÷ 28 = Rp14.271.904.286 (K-117).
- Perlengkapan: pakai 760,0000; beli 1.245,9447 × Rp25.000; harga rata Rp25.000,0000; saldo Rp30.535.714. Energi langsung kapasitas = 54.000 × 0,5 × 1.500 × indeks = Rp40.783.986.
- Pool E5 dasar: SDM tidak langsung Rp46.404.540; staf penagihan Rp53.062.413; penyusutan bersama Rp98.943.899; listrik kantor Rp30.210.360; air dan utilitas Rp8.056.096; pemeliharaan perangkat Rp25.175.300; pemeliharaan ruang Rp15.105.180; kebersihan dan keamanan Rp20.140.240; mutu layanan Rp12.084.144; asuransi operasi Rp10.070.120. Bertarif: listrik Rp7.210.206, air Rp1.916.042, pemeliharaan Rp10.815.309. Menganggur E5 Rp53.101.684.
- Beban pokok kapasitas kontrak tersedia = perlengkapan Rp0 + upah Rp14.215.944 + energi Rp40.783.986 + overhead Rp52.380.795 = Rp107.380.725 (K-134).
- Beban pokok energi neto terkirim = perlengkapan Rp19.000.000 + upah Rp66.692.083 + energi Rp0 + overhead Rp233.711.370 = Rp319.403.453 (K-134).
- Konstruksi: beban Rp6.000.000.000, pendapatan × 1,05 = Rp6.300.000.000; utang kontraktor = × 1,11 × 45 ÷ 28 = Rp10.703.571.429, paling besar saldo awal + tagihan Rp21.161.612.903, jadi Rp10.703.571.429 (K-141).
- Aset keuangan: Rp1.653.796.044.000 + tambah 60% Rp3.780.000.000 + bunga efektif (× 10,5% ÷ 12) Rp14.470.715.385 − penerimaan dijamin (0,6 × 400.000 × 1,015 × 54.000) Rp13.154.400.000 = Rp1.658.892.359.385 (K-142).
- Hak: bunga dikapitalisasi = min(Rp952.036.764.388 × 2% ÷ 12; bunga pinjaman Rp11.811.666.667) = Rp1.586.727.941; tambah = 40% konstruksi + bunga = Rp4.106.727.941; lalu lintas 38.054.000; amortisasi = (Rp952.036.764.388 + Rp4.106.727.941) × (0,25 × 1/287 + 0,75 × 0,00241689) = Rp2.566.050.890; saldo Rp953.577.441.439 (K-143..K-145).
- Beban pokok E5 = per tipe Rp426.784.178 + menganggur Rp53.101.684 + konstruksi Rp6.000.000.000 + amortisasi Rp2.566.050.890 = Rp9.045.936.752 (K-137).

### Lapis umum
- Pendapatan bersih = neto E5 Rp39.961.332.000 + konstruksi Rp6.300.000.000 + abu Rp97.503.005 = **Rp46.358.835.005**.
- Beban pokok = E3 Rp34.359.931.565 + E5 Rp9.045.936.752 = **Rp43.405.868.317**; laba kotor Rp2.952.966.689.
- Beban penjualan = SDM JUAL Rp70.109.664 + penyusutan JUAL Rp17.187.500 + kerugian piutang (Rp95.050.883 − Rp115.503.597) Rp-20.452.714 + olah abu Rp29.250.902 = **Rp96.095.351**.
- Beban umum = 14 pos tunai Rp961.696.460 + SDM UMUM Rp607.735.040 + penyusutan UMUM Rp50.000.000 + imbalan Rp60.000.000 + amortisasi di muka Rp233.333.333 + jasa manajemen Rp125.000.000 = **Rp2.037.764.833**.
- Lain-lain = laba lepas Rp0 + input Rp35.000.000 − provisi Rp150.000.000 + bunga efektif Rp14.470.715.385 = **Rp14.355.715.385**; laba usaha **Rp15.174.821.889**.
- Penyusutan total = register Rp646.354.167 + hak guna Rp80.459.329 + deplesi Rp3.166.666.667 + amortisasi hak Rp2.566.050.890 = Rp6.459.531.052; EBITDA Rp21.634.352.941.
- Beban keuangan = bunga KI Rp11.811.666.667 + RK Rp0 + sewa Rp0 + akresi Rp176.050.000 − kapitalisasi Rp1.586.727.941 − pendapatan bunga Rp180.000.000 = **Rp10.220.988.726**; laba sebelum pajak **Rp4.953.833.163**.
- PPh: PKP kumulatif Rp13.477.571.965 × 22% = Rp2.965.065.832; beban bulan ini Rp1.116.243.296; pajak tangguhan = Rp-2.400.000.000 − Rp-2.450.000.000 = Rp50.000.000; laba bersih **Rp3.787.589.867**; OCI Rp0.
- PPN keluaran = (Rp39.961.332.000 + Rp97.503.005) × 11% = Rp4.406.471.851; PPN masukan = (bahan Rp30.184.929.677 + non-bahan Rp7.996.115.222 + capex Rp2.400.000.000 + engine Rp15.000.000.000) × 11% = Rp6.113.914.939; setoran Rp491.651.222; saldo PPN Rp491.651.222 → **Rp-1.707.443.088**.
- Utang PPh = Rp2.848.822.536 + Rp1.116.243.296 − PPh 25 Rp1.500.000.000 − PPh 29 Rp0 = **Rp2.465.065.832**.
- Piutang = Rp39.961.332.000 × 1,11 × 30 ÷ 28 = Rp47.525.441.271; utang bahan = Rp30.184.929.677 × 1,11 × 30 ÷ 28 = Rp35.898.505.651; utang lain = Rp7.996.115.222 × 1,11 × 30 ÷ 28 = Rp9.509.665.604; akrual = (Rp961.696.460 + Rp7.005.167.861) × 6 ÷ 28 = Rp1.707.185.212.
- Aset modal kerja **Rp1.741.486.482.637**; liabilitas modal kerja **Rp97.250.483.885** (termasuk provisi pembongkaran, utang ambil-atau-bayar, utang kontraktor, PPN dan PPh bertanda).
- Arus kas operasi = laba bersih + penyusutan + pajak tangguhan − laba lepas − Δaset MK (Rp-1.030.413.197) + Δliab MK (Rp-1.466.379.440) − pengukuran kembali Rp0 = **Rp9.861.154.677**.
- Investasi = hasil lepas Rp0 − capex Rp2.400.000.000 − komponen Rp9.000.000.000 − tambah hak Rp4.106.727.941 − Δkas dibatasi Rp0 = **Rp-15.506.727.941**.
- Pendanaan sebelum revolver = − angsuran Rp8.000.000.000 − pokok sewa Rp90.000.000 − dividen Rp0 = Rp-8.090.000.000; kas sebelum revolver Rp36.745.678.872; revolver Rp0; pendanaan **Rp-8.090.000.000**.
- Kas akhir = Rp50.481.252.136 + Rp-13.735.573.264 = **Rp36.745.678.872** (cek metode langsung: Rp36.745.678.872).
- Neraca: aset **Rp2.889.384.125.854** = liabilitas Rp1.583.091.507.787 + ekuitas Rp1.306.292.618.067 (selisih 0,000000).

## 3.3 Maret 2027 (31 hari)

### E3 pembangkitan
- Henti total = 0 hari overhaul ÷ 31 + 2% = 2,0000% (K-20).
- Jam tersedia = 31 × 3 × 8 × 2 × (1 − 2,0000%) = 1.458,2400 jam.
- kWh bruto = 57.000.000 ÷ 0,92 = 61.956.521,74; abu terbentuk = × 0,00005 = 3.097,8261 ton (K-21).
- Jam mesin = 1.239,1304; jam orang = 7.434,7826; utilisasi = 1.239,1304 ÷ 1.458,2400 = 0,849744; faktor serap = min(1; ÷ 0,8) = 1,000000 (K-22, K-31).
- bahan bakar utama: pemakaian rencana 622.663,0435; target stok = 622.663,04 × hari stok ÷ 31 = 301.288,5694; beli = max(0; 622.663,04 + 301.288,57 − 333.569,49) = 590.382,1253 × Rp56.083,50 = Rp33.110.695.926; harga rata = (Rp18.162.858.599 + Rp33.110.695.926) ÷ (333.569,49 + 590.382,13) = Rp55.493,7659; pemakaian Rp34.553.917.179; saldo akhir Rp16.719.637.345 (K-24..K-27).
- bahan kimia dan penolong: pemakaian rencana 24.782,6087; target stok = 24.782,61 × hari stok ÷ 31 = 23.983,1697; beli = max(0; 24.782,61 + 23.983,17 − 26.552,80) = 22.212,9834 × Rp12.000,00 = Rp266.555.800; harga rata = (Rp318.633.540 + Rp266.555.800) ÷ (26.552,80 + 22.212,98) = Rp12.000,0000; pemakaian Rp297.391.304; saldo akhir Rp287.798.036 (K-24..K-27).
- Kekurangan ambil-atau-bayar = max(0; 540.000 − 590.382,1253) × Rp56.083,50 = Rp0; utang = × 30 ÷ 31 = Rp0 (K-17a).
- Abu: NRV = 60.000 × 0,7 = Rp42.000/ton; kredit = 3.097,8261 × NRV = Rp130.108.696; target stok = 3.097,8261 × 10 ÷ 31 = 999,2987; terjual = 1.106,3665 + 3.097,8261 − 999,2987 = 3.204,8938 ton; nilai rata = Rp42.000,0000; beban pokok abu Rp134.605.540; penjualan abu = 3.204,8938 × 60.000 = Rp192.293.629; olah dan jual 30% = Rp57.688.089; saldo abu Rp41.970.547 (K-15, K-23a, K-23b).
- Energi proses = 61.956.521,74 × 0,0015 × 6.000 × 1,012047 = Rp564.326.241 (K-28).
- Pool E3 (bagian dasar; variabel / tetap / terserap):
  - SDM tidak langsung: Rp262.959.060; var Rp26.295.906; tetap Rp236.663.154; terserap Rp236.663.154.
  - staf pembangkit: Rp300.687.006; var Rp0; tetap Rp300.687.006; terserap Rp300.687.006.
  - penyusutan pembangkit: Rp603.182.097; var Rp0; tetap Rp603.182.097; terserap Rp603.182.097.
  - listrik pembangkit: Rp0; var Rp0; tetap Rp0; terserap Rp0.
  - air dan utilitas: Rp404.818.824; var Rp202.409.412; tetap Rp202.409.412; terserap Rp202.409.412.
  - pemeliharaan mesin: Rp2.530.117.650; var Rp759.035.295; tetap Rp1.771.082.355; terserap Rp1.771.082.355.
  - pemeliharaan bangunan: Rp303.614.118; var Rp0; tetap Rp303.614.118; terserap Rp303.614.118.
  - keamanan dan rumah tangga: Rp354.216.471; var Rp0; tetap Rp354.216.471; terserap Rp354.216.471.
  - pemantauan emisi dan laboratorium: Rp253.011.765; var Rp50.602.353; tetap Rp202.409.412; terserap Rp202.409.412.
  - asuransi pembangkit: Rp1.214.456.472; var Rp0; tetap Rp1.214.456.472; terserap Rp1.214.456.472.
  - Bagian bertarif: listrik 150.000 × jam mesin × indeks = Rp188.108.747; air 50.000 × … = Rp62.702.916; pemeliharaan 1.500.000 × … = Rp1.881.087.470.
- Beban kapasitas menganggur E3 = Rp0; overhead produk = alokasi Rp6.227.063.462 + bertarif Rp2.131.899.133 = Rp8.358.962.595 (K-29..K-32).
- Upah langsung = SDM LANGSUNG Rp539.386.848 × 0,85 = Rp458.478.821 (K-33).
- Biaya produksi = bahan Rp34.851.308.484 + upah Rp458.478.821 + energi Rp564.326.241 + overhead Rp8.358.962.595 − kredit abu Rp130.108.696 = Rp44.102.967.445 = beban pokok listrik (K-34, K-35).
- Komponen utama: deplesi = Rp29.166.666.667 ÷ 34 + hapus Rp0 = Rp857.843.137; tambah Rp0; saldo Rp28.308.823.529 (K-17b).
- Provisi pembongkaran: tambah = max(0; 31,5 M − Rp30.360.464.716) ÷ 298 = Rp3.823.944; akresi = × 7% ÷ 12 = Rp177.102.711; bayar Rp80.000.000; saldo Rp30.461.391.370 (K-17c).
- Beban pokok E3 = 44.102.967.445 + menganggur 0 + abu 134.605.540 + deplesi 857.843.137 + provisi 3.823.944 + ambil-atau-bayar 0 = Rp45.099.240.066 (K-37).

### E5 perjanjian
- kapasitas kontrak tersedia: kapasitas = 85 × 31 hari × 24 = 63.240; permintaan 66.960; terjual 63.240; ditagih 63.240; tarif Rp162.400,0000; kotor Rp10.270.176.000; denda Rp102.701.760; sengketa Rp0; neto Rp10.167.474.240 (K-111..K-116).
- energi neto terkirim: kapasitas = 87.000 × 31 hari × 24 = 64.728.000; permintaan 57.000.000; terjual 57.000.000; ditagih 57.000.000; tarif Rp800,4750; kotor Rp45.627.075.000; denda Rp0; sengketa Rp182.508.300; neto Rp45.444.566.700 (K-111..K-116).
- Okupansi total = (63.240 + 57.000.000) ÷ (63.240 + 64.728.000) = 0,880725; faktor serap = min(1; ÷ 0,75) = 1,000000.
- Aset kontrak = Rp55.612.040.940 × 10 ÷ 31 = Rp17.939.368.045 (K-117).
- Perlengkapan: pakai 1.140,0000; beli 1.021,7972 × Rp25.000; harga rata Rp25.000,0000; saldo Rp27.580.645. Energi langsung kapasitas = 63.240 × 0,5 × 1.500 × indeks = Rp48.001.392.
- Pool E5 dasar: SDM tidak langsung Rp46.404.540; staf penagihan Rp53.062.413; penyusutan bersama Rp106.443.899; listrik kantor Rp30.361.412; air dan utilitas Rp8.096.376; pemeliharaan perangkat Rp25.301.176; pemeliharaan ruang Rp15.180.706; kebersihan dan keamanan Rp20.240.941; mutu layanan Rp12.144.565; asuransi operasi Rp10.120.471. Bertarif: listrik Rp10.509.906, air Rp2.887.534, pemeliharaan Rp15.764.859. Menganggur E5 Rp0.
- Beban pokok kapasitas kontrak tersedia = perlengkapan Rp0 + upah Rp11.543.687 + energi Rp48.001.392 + overhead Rp55.898.326 = Rp115.443.404 (K-134).
- Beban pokok energi neto terkirim = perlengkapan Rp28.500.000 + upah Rp69.364.341 + energi Rp0 + overhead Rp300.620.474 = Rp398.484.814 (K-134).
- Konstruksi: beban Rp12.000.000.000, pendapatan × 1,05 = Rp12.600.000.000; utang kontraktor = × 1,11 × 45 ÷ 31 = Rp19.335.483.871, paling besar saldo awal + tagihan Rp24.023.571.429, jadi Rp19.335.483.871 (K-141).
- Aset keuangan: Rp1.658.892.359.385 + tambah 60% Rp7.560.000.000 + bunga efektif (× 10,5% ÷ 12) Rp14.515.308.145 − penerimaan dijamin (0,6 × 400.000 × 1,015 × 63.240) Rp15.405.264.000 = Rp1.665.562.403.530 (K-142).
- Hak: bunga dikapitalisasi = min(Rp953.577.441.439 × 2% ÷ 12; bunga pinjaman Rp11.748.333.333) = Rp1.589.295.736; tambah = 40% konstruksi + bunga = Rp6.629.295.736; lalu lintas 57.063.240; amortisasi = (Rp953.577.441.439 + Rp6.629.295.736) × (0,25 × 1/286 + 0,75 × 0,00363298) = Rp3.455.651.518; saldo Rp956.751.085.656 (K-143..K-145).
- Beban pokok E5 = per tipe Rp513.928.219 + menganggur Rp0 + konstruksi Rp12.000.000.000 + amortisasi Rp3.455.651.518 = Rp15.969.579.737 (K-137).

### Lapis umum
- Pendapatan bersih = neto E5 Rp55.612.040.940 + konstruksi Rp12.600.000.000 + abu Rp192.293.629 = **Rp68.404.334.569**.
- Beban pokok = E3 Rp45.099.240.066 + E5 Rp15.969.579.737 = **Rp61.068.819.803**; laba kotor Rp7.335.514.765.
- Beban penjualan = SDM JUAL Rp70.109.664 + penyusutan JUAL Rp0 + kerugian piutang (Rp119.476.191 − Rp95.050.883) Rp24.425.309 + olah abu Rp57.688.089 = **Rp152.223.061**.
- Beban umum = 14 pos tunai Rp966.504.942 + SDM UMUM Rp607.735.040 + penyusutan UMUM Rp50.000.000 + imbalan Rp60.000.000 + amortisasi di muka Rp233.333.333 + jasa manajemen Rp125.000.000 = **Rp2.042.573.316**.
- Lain-lain = laba lepas Rp-265.625.000 + input Rp0 − provisi Rp0 + bunga efektif Rp14.515.308.145 = **Rp14.249.683.145**; laba usaha **Rp19.390.401.533**.
- Penyusutan total = register Rp679.166.667 + hak guna Rp80.459.329 + deplesi Rp857.843.137 + amortisasi hak Rp3.455.651.518 = Rp5.073.120.652; EBITDA Rp24.463.522.184.
- Beban keuangan = bunga KI Rp11.748.333.333 + RK Rp0 + sewa Rp18.410.239 + akresi Rp177.102.711 − kapitalisasi Rp1.589.295.736 − pendapatan bunga Rp180.000.000 = **Rp10.174.550.547**; laba sebelum pajak **Rp9.215.850.985**.
- PPh: PKP kumulatif Rp22.813.422.950 × 22% = Rp5.018.953.049; beban bulan ini Rp2.053.887.217; pajak tangguhan = Rp-2.450.000.000 − Rp-2.500.000.000 = Rp50.000.000; laba bersih **Rp7.111.963.769**; OCI Rp-30.000.000.
- PPN keluaran = (Rp55.612.040.940 + Rp192.293.629) × 11% = Rp6.138.476.803; PPN masukan = (bahan Rp33.402.796.657 + non-bahan Rp8.979.263.044 + capex Rp0 + engine Rp12.000.000.000) × 11% = Rp5.982.026.567; setoran Rp0; saldo PPN Rp-1.707.443.088 → **Rp-1.550.992.853**.
- Utang PPh = Rp2.465.065.832 + Rp2.053.887.217 − PPh 25 Rp1.500.000.000 − PPh 29 Rp2.500.000.000 = **Rp518.953.049**.
- Piutang = Rp55.612.040.940 × 1,11 × 30 ÷ 31 = Rp59.738.095.590; utang bahan = Rp33.402.796.657 × 1,11 × 30 ÷ 31 = Rp35.881.068.667; utang lain = Rp8.979.263.044 × 1,11 × 30 ÷ 31 = Rp9.645.466.431; akrual = (Rp966.504.942 + Rp7.955.070.013) × 6 ÷ 31 = Rp1.726.756.443.
- Aset modal kerja **Rp1.762.297.377.547**; liabilitas modal kerja **Rp103.233.109.200** (termasuk provisi pembongkaran, utang ambil-atau-bayar, utang kontraktor, PPN dan PPh bertanda).
- Arus kas operasi = laba bersih + penyusutan + pajak tangguhan − laba lepas − Δaset MK (Rp20.810.894.910) + Δliab MK (Rp5.982.625.315) − pengukuran kembali Rp30.000.000 = **Rp-2.357.560.175**.
- Investasi = hasil lepas Rp700.000.000 − capex Rp0 − komponen Rp0 − tambah hak Rp6.629.295.736 − Δkas dibatasi Rp1.000.000.000 = **Rp-6.929.295.736**.
- Pendanaan sebelum revolver = − angsuran Rp8.000.000.000 − pokok sewa Rp71.589.761 − dividen Rp10.000.000.000 = Rp-18.071.589.761; kas sebelum revolver Rp9.387.233.200; revolver Rp20.612.766.800; pendanaan **Rp2.541.177.039**.
- Kas akhir = Rp36.745.678.872 + Rp-6.745.678.872 = **Rp30.000.000.000** (cek metode langsung: Rp30.000.000.000).
- Neraca: aset **Rp2.904.989.891.976** = liabilitas Rp1.601.615.310.140 + ekuitas Rp1.303.374.581.836 (selisih 0,000000).

## 4. Pemeriksaan sendiri

- 2026-12 neraca pembuka aset - liab - ekuitas: 0,000000
- 2026-12 tb_awal jumlah: 0,000000
- 2027-01 aset - liab - ekuitas: 0,000000
- 2027-01 kas tidak langsung - kas langsung: 0,000000
- 2027-01 kas awal + arus kas bersih - kas akhir: 0,000000
- 2027-01 E3 pool dasar - (alokasi + menganggur): 0,000000
- 2027-01 E3 kredit abu - nilai masuk persediaan abu: 0,000000
- 2027-01 E5 pool dasar - (alokasi + menganggur): 0,000000
- 2027-01 E5 bertarif - alokasi bertarif: 0,000000
- 2027-01 SDM LANGSUNG x porsi - upah E3 - upah E5: 0,000000
- 2027-01 mutasi bahan bakar utama: 0,000000
- 2027-01 mutasi bahan kimia dan penolong: 0,000000
- 2027-01 mutasi komponen: 0,000000
- 2027-01 mutasi provisi: 0,000000
- 2027-01 mutasi aset keuangan: 0,000000
- 2027-01 mutasi hak: 0,000000
- 2027-01 mutasi abu: 0,000000
- 2027-02 aset - liab - ekuitas: 0,000000
- 2027-02 kas tidak langsung - kas langsung: 0,000000
- 2027-02 kas awal + arus kas bersih - kas akhir: 0,000000
- 2027-02 E3 pool dasar - (alokasi + menganggur): 0,000000
- 2027-02 E3 kredit abu - nilai masuk persediaan abu: 0,000000
- 2027-02 E5 pool dasar - (alokasi + menganggur): 0,000000
- 2027-02 E5 bertarif - alokasi bertarif: 0,000000
- 2027-02 SDM LANGSUNG x porsi - upah E3 - upah E5: 0,000000
- 2027-02 mutasi bahan bakar utama: 0,000000
- 2027-02 mutasi bahan kimia dan penolong: 0,000000
- 2027-02 mutasi komponen: 0,000000
- 2027-02 mutasi provisi: 0,000000
- 2027-02 mutasi aset keuangan: 0,000000
- 2027-02 mutasi hak: 0,000000
- 2027-02 mutasi abu: 0,000000
- 2027-03 aset - liab - ekuitas: 0,000000
- 2027-03 kas tidak langsung - kas langsung: 0,000000
- 2027-03 kas awal + arus kas bersih - kas akhir: 0,000000
- 2027-03 E3 pool dasar - (alokasi + menganggur): 0,000000
- 2027-03 E3 kredit abu - nilai masuk persediaan abu: 0,000000
- 2027-03 E5 pool dasar - (alokasi + menganggur): 0,000000
- 2027-03 E5 bertarif - alokasi bertarif: 0,000000
- 2027-03 SDM LANGSUNG x porsi - upah E3 - upah E5: 0,000000
- 2027-03 mutasi bahan bakar utama: 0,000000
- 2027-03 mutasi bahan kimia dan penolong: 0,000000
- 2027-03 mutasi komponen: 0,000000
- 2027-03 mutasi provisi: 0,000000
- 2027-03 mutasi aset keuangan: 0,000000
- 2027-03 mutasi hak: 0,000000
- 2027-03 mutasi abu: 0,000000

## 5. Akun TB yang ditambah atau berubah di revisi 11 (saldo kumulatif, debit positif)

| Akun | Isi | Januari | Februari | Maret |
|---|---|---|---|---|
| HPP | beban pokok listrik + pemakaian perlengkapan E5 | 41.979.696.163 | 72.505.314.237 | 116.636.781.683 |
| BIAYA_DISERAP | minus (upah langsung, energi, dan overhead produk E3) | -9.076.394.533 | -16.868.822.389 | -26.250.590.047 |
| KAPITALISASI_BUNGA | minus bunga dikapitalisasi ke hak | -1.583.333.333 | -3.170.061.274 | -4.759.357.010 |
| K3_DEPLESI | deplesi komponen utama, sisa umur 36 / 35 / 34, termasuk penghapusan | 666.666.667 | 3.833.333.333 | 4.691.176.471 |
| K3_ASET_ENGINE | saldo komponen utama | 23.333.333.333 | 29.166.666.667 | 28.308.823.529 |
| PAJAK_KINI | beban PPh kumulatif | 1.848.822.536 | 2.965.065.832 | 5.018.953.049 |
| UTANG_PPH | minus (utang PPh + PPh 25 kumulatif) | -4.348.822.536 | -5.465.065.832 | -5.018.953.049 |
| SALDO_LABA | saldo laba akhir termasuk laba berjalan | -602.505.028.200 | -606.292.618.067 | -603.404.581.836 |
| IDLE | beban kapasitas menganggur, tidak berubah | 0 | 667.081.689 | 667.081.689 |

Kontrol di tulis.py, presisi penuh: jumlah akun neraca nol; jumlah akun laba rugi = minus laba bersih kumulatif + saldo IDLE. Akun K3_HAK_BAHAN dan K3_BEBAN_HAK_BAHAN bernilai nol dan tidak ditulis di kunci.csv.
