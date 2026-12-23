## B. Penjualan, pendapatan, dan beban penjualan engine

**K-10 Volume jual, harga penawaran, dan pendapatan kotor.** Pendapatan diakui pada bulan barang dikirim ke pelanggan. Tidak ada pendapatan diterima di muka (uang muka proyek K-93 tidak mengubah pendapatan).
- Unit dipesan per produk × kanal **tidak diisi langsung** = unit dalam permintaan penawaran (RFQ) bulan itu × hit rate kanal itu (pabrik 45%, proyek 25%, stockist dan reseller 60%). Unit RFQ diisi per bulan untuk ke-12 pasangan produk × kanal.
- Tingkat pemenuhan per produk × kanal **tidak diisi langsung** = pemenuhan dari stok produk itu (bearing dan perkakas 96%, valve dan kabel 92%, bahan kimia 98%, alat safety dan suku cadang 95%) × (1 − porsi pesanan ditahan karena batas kredit kanal itu; pabrik 3%, proyek 8%, stockist dan reseller 5%). Penjualan yang tertahan hilang dari bulan itu (tidak dipindah ke bulan berikut).
- Volume jual = unit dipesan × tingkat pemenuhan × (1 + skenario volume). Inilah "unit terjual" atau "unit terkirim", **sebelum** retur.
- Landed cost penawaran per produk **tidak diisi langsung**, satu angka untuk semua kanal dan bulan = harga beli dalam rupiah (harga lokal; kosong untuk semua produk di paket ini, K-17) + harga beli dalam USD × kurs penawaran (16.000, satu angka untuk semua produk dan bulan) × (1 + bea masuk dan pungutan impor produk itu) + freight dan asuransi per unit + biaya PPJK dan dokumen per unit. Harga lokal masuk apa adanya, tanpa kurs dan tanpa bea. Kurs penawaran **bukan** kurs aktual bulan itu (K-09, K-26). Di masukan ini: bearing dan perkakas 12 × 16.000 × 1,05 + 6.000 + 2.500 = 210.100; valve dan kabel 45 USD, bea 7,5%, freight 20.000, PPJK 8.000 = 802.000; bahan kimia 3,2 USD, bea 5%, freight 2.000, PPJK 800 = 56.560; alat safety dan suku cadang 8 USD, bea 10%, freight 4.000, PPJK 1.500 = 146.300.
- Harga jual dasar per produk × kanal **tidak diisi langsung** = landed cost penawaran produk itu × (1 + markup target kanal itu; pabrik 30%, proyek 24%, stockist dan reseller 16%). Contoh bearing dan perkakas ke pabrik: 210.100 × 1,3 = 273.130. Harga jual = harga jual dasar × (1 + skenario harga).
- Pendapatan kotor = volume jual × harga jual.
- Unit terjual per produk = jumlah volume jual atas semua kanal. Unit terkirim per kanal = jumlah volume jual atas semua produk.

Contoh volume: bearing dan perkakas ke pabrik Januari: 9.000 × 0,45 × 0,96 × (1 − 0,03) = 3.771,36 unit.
Input: L3.OPS35.UNIT_RFQ, L3.OPS35.HIT_RATE (hasilnya mengisi L2.E1.VOL_PESAN), L3.OPS35.PEMENUHAN_STOK, L3.OPS35.PORSI_TAHAN_KREDIT (hasilnya mengisi L2.E1.PEMENUHAN), L3.OPS35.HARGA_USD_PEMASOK, L3.OPS35.KURS_PENAWARAN, L3.OPS35.BEA_PUNGUTAN_PCT, L3.OPS35.FREIGHT_UNIT, L3.OPS35.PPJK_UNIT, L3.OPS35.MARKUP_TARGET (hasilnya mengisi L2.E1.HARGA). Jangan mengisi L2.E1.VOL_PESAN, L2.E1.PEMENUHAN, dan L2.E1.HARGA.

**K-11 Potongan penjualan.** Potongan = pendapatan kotor × persen diskon yang disepakati di PO pelanggan, per produk × kanal (di masukan ini sama untuk keempat produk: pabrik 2%, proyek 4%, stockist dan reseller 3%). Potongan mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: L3.OPS35.DISKON_PO (mengisi L2.E1.DISKON_PCT; jangan mengisi L2.E1.DISKON_PCT).

**K-12 Promo dan rafaksi.** Promo dan rafaksi = (pendapatan kotor − potongan) × persen promo, per produk × kanal. Di masukan ini hanya alat safety dan suku cadang × stockist dan reseller (2%); pasangan lain nol.
Input: L2.E1.PROMO_PCT (diisi langsung di engine).

**K-13 Retur penjualan.**
- Tingkat retur per produk × kanal **diisi langsung di engine** untuk ke-12 pasangan (pabrik, proyek, stockist dan reseller): bearing dan perkakas 0,4%, 0,6%, 0,8%; valve dan kabel 0,6%, 1%, 0,6%; bahan kimia 0,3%, 0,4%, 0,5%; alat safety dan suku cadang 0,8%, 1%, 1,2%.
- Nilai retur = (pendapatan kotor − potongan − promo dan rafaksi) × tingkat retur, per produk × kanal, diakui pada bulan penjualan. Mengurangi pendapatan dan dasar PPN.
- Unit retur per produk = jumlah atas kanal dari (volume jual kanal itu × tingkat retur kanal itu).
- Unit retur layak = unit retur × porsi retur layak jual kembali (satu porsi per produk untuk semua kanal: 80%, 60%, 50%, 70%); unit ini **kembali ke stok** (K-25). Unit retur rusak = unit retur − unit retur layak; nilainya dibebankan (K-28).

Input: L2.E1.RETUR_PCT, L2.E1.LAYAK_PCT (keduanya diisi langsung di engine).

**K-14 Pendapatan neto.** Per produk × kanal = pendapatan kotor − potongan − promo dan rafaksi − retur. Pendapatan neto per kanal (jumlah atas produk) adalah dasar piutang (K-90), dasar PPN keluaran (K-80), dan dasar biaya saluran (K-15).

**K-15 Biaya saluran dan beban penjualan khusus.**
- Biaya saluran per kanal = pendapatan neto kanal itu (K-14) × persen komisi saluran kanal itu. Di masukan ini hanya kanal `proyek` (1,5%).
- Beban penjualan khusus per kanal diisi langsung sebagai nominal bulanan, tidak diindeks. Di masukan ini hanya kanal `proyek`: komisi agen proyek dan beban tender 25, 30, dan 20 juta.

Keduanya disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L2.E1.KOMISI_SALURAN_PCT, L2.E1.BEBAN_JUAL_LAIN (keduanya diisi langsung).

**K-15a Biaya pengiriman.** Dihitung per kanal, tanpa pembulatan di langkah mana pun (trip boleh pecahan). Ukuran drop (unit per titik antar), kapasitas muat per trip (unit), tarif jasa angkut per unit, harga BBM, dan perawatan per km **diisi langsung di engine**; porsi armada sendiri, titik antar per rute, km, BBM per km, dan tol diisi di lapis khusus.
1. Titik antar = unit terkirim kanal ÷ ukuran drop kanal itu (pabrik 120, proyek 80, stockist dan reseller 300). Bila ukuran drop nol, titik antar nol.
2. Trip armada sendiri = yang **lebih besar** dari dua hitungan: (titik antar × porsi armada sendiri ÷ titik antar per rute; porsi 0,8, 0,5, 0,9; titik antar per rute 6, 3, 5) dan (unit terkirim kanal × porsi armada sendiri ÷ kapasitas muat per trip; 1.200, 600, 2.000). Hitungan yang pembaginya nol bernilai nol.
3. Jarak tempuh = trip × km per rute (60, 110, 45).
4. BBM = jarak tempuh × liter BBM per km (0,12; 0,14; 0,12) × harga BBM per liter × indeks inflasi × (1 + skenario energi). Harga BBM satu angka untuk semua kanal (6.800 per liter), pada harga Desember 2026.
5. Perawatan armada = jarak tempuh × perawatan per km kanal itu (1.200 untuk ketiganya) × indeks inflasi.
6. Biaya trip lain (tol, parkir, retribusi) = trip × biaya per trip (90.000, 160.000, 40.000). Tidak diindeks.
7. Jasa angkut pihak ketiga = unit terkirim kanal × (1 − porsi armada sendiri) × tarif jasa angkut per unit kanal itu (2.500, 3.500, 1.800). Tidak diindeks.
8. Biaya pengiriman kanal = BBM + perawatan + biaya trip lain + jasa angkut.

Contoh trip Januari: pabrik 23.972,58 unit ÷ 120 = 199,77 titik antar × 0,8 ÷ 6 = 26,64 (hitungan muatan 23.972,58 × 0,8 ÷ 1.200 = 15,98); proyek 4.286,74 ÷ 80 = 53,58 × 0,5 ÷ 3 = 8,93 (hitungan muatan 3,57); stockist dan reseller 14.247,72 ÷ 300 = 47,49 × 0,9 ÷ 5 = 8,55 (hitungan muatan 6,41). Di masukan ini hitungan titik antar selalu lebih besar dari hitungan muatan (muatan per trip = titik antar per rute × ukuran drop = 720, 240, 1.500 unit, di bawah kapasitas muat).
Biaya pengiriman disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tidak masuk akrual. Gaji sopir tidak dihitung di sini (lewat K-51); upah awak harian lewat jam awak (K-15b, K-52).
Input: L3.OPS35.PORSI_ARMADA_SENDIRI (mengisi L2.E1.PORSI_SENDIRI), L3.OPS35.DROP_RUTE (mengisi L2.E1.DROP_TRIP), L3.OPS35.KM_RUTE (mengisi L2.E1.KM_TRIP), L3.OPS35.BBM_KM (mengisi L2.E1.LITER_KM), L3.OPS35.TOL_PER_TRIP (mengisi L2.E1.TOL_TRIP), L2.E1.UKURAN_DROP, L2.E1.KAP_MUAT, L2.E1.TARIF_ANGKUT, L2.E1.HARGA_BBM, L2.E1.PERAWATAN_KM (kelimanya diisi langsung). Jangan mengisi L2.E1.PORSI_SENDIRI, L2.E1.DROP_TRIP, L2.E1.KM_TRIP, L2.E1.LITER_KM, L2.E1.TOL_TRIP.

**K-15b Jam awak (lapis khusus).** Jam awak per unit ditangani **tidak diisi langsung**, satu angka per bulan untuk semua kanal dan produk = jumlah atas kanal dari (trip armada sendiri K-15a × jam awak per trip kanal itu; 9, 11, 8) ÷ jumlah atas produk dari **unit ditangani** aktivitas `muat dan kirim` (K-21); nol bila jumlah unit ditangani itu nol. Pembaginya **unit berbobot aktivitas `muat dan kirim`, bukan unit terkirim**, sehingga jam orang aktivitas itu sama dengan jumlah trip × jam awak per trip. Di masukan ini bobot arus keluar aktivitas itu 1 dan bobot arus masuk serta returnya kosong, jadi jumlah unit ditanganinya sama dengan jumlah unit terkirim semua kanal. Angka ini **menggantikan** jam orang per unit aktivitas `muat dan kirim` untuk **setiap** produk (produk tidak dibedakan) dan dipakai di K-22 dan K-52. Contoh Januari: (26,64 × 9 + 8,93 × 11 + 8,55 × 8) ÷ (42.507,04 unit terkirim × 1) ≈ 0,00956 jam per unit.
Input: L3.OPS35.JAM_TRIP (hasilnya mengisi L2.E1.JAM_ORANG_UNIT untuk aktivitas `muat dan kirim`). Jangan mengisi L2.E1.JAM_ORANG_UNIT untuk `muat dan kirim`.

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal (K-14) + pendapatan jasa pendukung (nol, K-17) − penjualan ke kanal internal (nol, K-17).

**K-17 Blok yang tidak dipakai bisnis ini.** Semuanya netral bila kosong:
- jasa pendukung (pendapatan jasa, beban pokok jasa). Dimensi lini jasa `v` **tidak diberi anggota** di masukan ini, jadi semua jumlah atas lini jasa bernilai nol;
- garansi;
- kanal transfer internal antar-engine;
- harga beli dalam rupiah (harga lokal): semua produk, termasuk yang dari pemasok lokal, ditagih dalam USD (K-26);
- biaya proses dikapitalisasi; susut proses (faktor terima hanya memuat selisih terima, K-25).

Blok yang **dipakai**: harga beli USD, kurs aktual, dan bea (K-26), freight dan PPJK (K-26), rabat, kompensasi penurunan harga, insentif, klaim barang rusak, klaim ditolak, dan hari tagih klaim pemasok (K-27 sampai K-28c), pembiayaan persediaan dengan pinjaman modal kerja (K-28d), beban penjualan khusus kanal proyek (K-15), dan ruang simpan (K-23).
Input (semuanya kosong): L2.E1.LAYANAN, L2.E1.VOL_JASA, L2.E1.TARIF_JASA, L2.E1.BIAYA_JASA_UNIT, L2.E1.GARANSI_PCT, L2.E1.PORSI_INTERNAL, L2.E1.HARGA_LOKAL, L2.E1.BIAYA_PROSES_UNIT, L2.E1.SUSUT_PROSES_PCT.

**K-18 Tenaga penjual khusus.** Tidak ada jumlah orang khusus di paket ini: L1.9.HC_KHUSUS kosong untuk semua kelompok. Sales engineer dan tenaga penjual masuk jumlah dasar kelompok JUAL (K-50).

---

