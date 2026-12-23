## B. Penjualan, pendapatan, jasa bengkel, dan beban penjualan engine

**K-10 Volume jual dan pendapatan kotor.** Pendapatan unit dan suku cadang diakui pada bulan faktur dan serah terima ke pelanggan. Tanda jadi SPK yang diterima sebelum faktur adalah uang muka pelanggan (K-93) dan tidak mengubah pendapatan.
- Volume faktur per produk × kanal **tidak diisi langsung** = SPK terbuka bulan itu (unit) × persen konversi SPK menjadi faktur. Untuk suku cadang, "SPK" adalah pesanan butir. SPK diisi per bulan untuk tujuh pasangan: unit baru ke ketiga kanal, unit bekas ke kanal tunai dan leasing, suku cadang ke kanal tunai dan korporasi. Dua pasangan lain (unit bekas × korporasi, suku cadang × leasing) kosong, jadi volumenya nol. Konversi: unit baru 85% (tunai), 80% (leasing), 95% (korporasi); unit bekas 90% (tunai), 85% (leasing); suku cadang 95% (tunai), 98% (korporasi).
- Volume terpenuhi per produk × kanal = volume faktur × tingkat pemenuhan. Tingkat pemenuhan **diisi langsung di engine**: unit baru 95%, unit bekas 90%, suku cadang 97% (untuk pasangan yang ber-SPK).
- Volume jual = volume terpenuhi × (1 + skenario volume). Inilah "unit terjual" atau "unit terkirim", **sebelum** retur. Satuan unit untuk mobil dan butir untuk suku cadang dijumlah apa adanya (K-01).
- Harga jual = harga daftar per produk × kanal × (1 + skenario harga). Harga daftar unit baru di kanal tunai dan leasing diisi per bulan (232 juta, 232 juta, 236 juta); pasangan lain satu harga untuk ketiga bulan (unit baru korporasi 228 juta; unit bekas tunai 150 juta dan leasing 152 juta; suku cadang tunai 120.000 dan korporasi 110.000 per butir). Harga daftar adalah harga tanpa BBN (K-26).
- Pendapatan kotor = volume jual × harga jual.
- Unit terjual per produk = jumlah volume jual atas semua kanal. Unit terkirim per kanal = jumlah volume jual atas semua produk.

Contoh: unit baru ke kanal leasing Januari: 50 × 0,8 × 0,95 = 38 unit; suku cadang tunai Januari: 6.000 × 0,95 × 0,97 = 5.529 butir.
Input: L3.OPS34.SPK_TERBUKA, L3.OPS34.KONVERSI_SPK (hasilnya mengisi L2.E1.VOL_PESAN; jangan mengisi L2.E1.VOL_PESAN), L2.E1.PEMENUHAN (diisi langsung), L3.OPS34.HARGA_DAFTAR (mengisi L2.E1.HARGA; jangan mengisi L2.E1.HARGA).

**K-11 Potongan penjualan.** Potongan = pendapatan kotor × persen diskon pelanggan produk × kanal itu (unit baru 3% tunai, 2% leasing, 5% korporasi; unit bekas 1% tunai dan leasing; suku cadang korporasi 8%; pasangan lain nol). Potongan mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: L3.OPS34.DISKON_PELANGGAN (mengisi L2.E1.DISKON_PCT; jangan mengisi L2.E1.DISKON_PCT).

**K-12 Promo dan rafaksi.** Promo dan rafaksi = (pendapatan kotor − potongan) × persen promo, per produk × kanal. Di masukan ini promo adalah aksesori hadiah unit baru di kanal tunai dan leasing (1%); pasangan lain nol.
Input: L2.E1.PROMO_PCT (diisi langsung di engine).

**K-13 Retur penjualan.**
- Tingkat retur per produk × kanal diisi langsung di engine. Di masukan ini hanya suku cadang yang diretur: kanal tunai 1%, kanal korporasi 1,5%; unit baru dan bekas tidak punya retur.
- Nilai retur = (pendapatan kotor − potongan − promo dan rafaksi) × tingkat retur, per produk × kanal, diakui pada bulan penjualan. Mengurangi pendapatan dan dasar PPN.
- Unit retur per produk = jumlah atas kanal dari (volume jual kanal itu × tingkat retur kanal itu).
- Unit retur layak = unit retur × porsi retur layak jual kembali (satu porsi per produk untuk semua kanal; suku cadang 60%); unit ini **kembali ke stok** (K-25). Unit retur rusak = unit retur − unit retur layak; nilainya dibebankan (K-28).

Input: L2.E1.RETUR_PCT, L2.E1.LAYAK_PCT (keduanya diisi langsung di engine).

**K-14 Pendapatan neto.** Per produk × kanal = pendapatan kotor − potongan − promo dan rafaksi − retur. Pendapatan neto per kanal (jumlah atas produk) adalah dasar piutang (K-90), dasar PPN keluaran (K-80), dan dasar biaya saluran (K-15). Pendapatan neto per produk (jumlah atas kanal) adalah dasar beban garansi (K-15c).

**K-15 Biaya saluran dan beban penjualan khusus.**
- Biaya saluran per kanal = pendapatan neto kanal itu (K-14) × persen komisi saluran kanal itu (tunai 0,5%, leasing 1%, korporasi 0,5%).
- Beban penjualan khusus per kanal diisi langsung sebagai nominal; kosong di masukan ini (nol).

Keduanya disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L2.E1.KOMISI_SALURAN_PCT (diisi langsung), L2.E1.BEBAN_JUAL_LAIN (kosong).

**K-15a Biaya pengiriman.** Dihitung per kanal, tanpa pembulatan di langkah mana pun (trip boleh pecahan). Seluruh isian blok ini **diisi langsung di engine** (lapis khusus OPS-34 tidak punya baris pengiriman).
1. Titik antar = unit terkirim kanal ÷ ukuran drop kanal itu (tunai 200, leasing 1, korporasi 100 unit per titik antar). Bila ukuran drop nol, titik antar nol.
2. Trip armada sendiri = yang **lebih besar** dari dua hitungan: (titik antar × porsi armada sendiri ÷ titik antar per rute; 1, 1, 2) dan (unit terkirim kanal × porsi armada sendiri ÷ kapasitas muat per trip; 400, 1, 300). Hitungan yang pembaginya nol bernilai nol. Porsi armada sendiri: tunai 1, leasing 1, korporasi 0,8.
3. Jarak tempuh = trip × km per rute (30, 35, 40).
4. BBM = jarak tempuh × liter BBM per km (0,2; 0,12; 0,15) × harga BBM per liter × indeks inflasi × (1 + skenario energi). Harga BBM satu angka untuk semua kanal (10.000 per liter), pada harga Desember 2026.
5. Perawatan armada = jarak tempuh × perawatan per km kanal itu (600, 900, 700) × indeks inflasi.
6. Biaya trip lain (tol, parkir, retribusi) = trip × biaya per trip (20.000, 50.000, 30.000). Tidak diindeks.
7. Jasa angkut pihak ketiga = unit terkirim kanal × (1 − porsi armada sendiri) × tarif jasa angkut per unit kanal itu (korporasi 2.000; kanal lain kosong). Tidak diindeks.
8. Biaya pengiriman kanal = BBM + perawatan + biaya trip lain + jasa angkut.

Contoh trip Januari: tunai 5.553,25 unit ÷ 200 = 27,77 titik antar × 1 ÷ 1 = 27,77 (hitungan muatan 5.553,25 ÷ 400 = 13,88); leasing 44,12 unit ÷ 1 = 44,12 titik antar = 44,12 trip (kedua hitungan sama); korporasi 2.383,72 ÷ 100 = 23,84 × 0,8 ÷ 2 = 9,53 (hitungan muatan 2.383,72 × 0,8 ÷ 300 = 6,36). Unit terkirim mencampur mobil dan butir suku cadang (K-01).
Biaya pengiriman disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tidak masuk akrual. Gaji sopir tidak dihitung di sini (lewat K-51).
Input: L2.E1.UKURAN_DROP, L2.E1.PORSI_SENDIRI, L2.E1.DROP_TRIP, L2.E1.KAP_MUAT, L2.E1.KM_TRIP, L2.E1.LITER_KM, L2.E1.HARGA_BBM, L2.E1.PERAWATAN_KM, L2.E1.TOL_TRIP, L2.E1.TARIF_ANGKUT (semuanya diisi langsung).

**K-15c Beban garansi diler.** Beban garansi per produk = pendapatan neto produk itu atas semua kanal (K-14) × persen garansi produk itu. Di masukan ini hanya unit bekas (1%); unit baru (garansinya ditanggung prinsipal) dan suku cadang kosong. Beban garansi disajikan di beban penjualan sebagai bagian beban penjualan engine (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tidak masuk akrual. Tidak ada provisi garansi: seluruhnya beban bulan itu.
Input: L2.E1.GARANSI_PCT (diisi langsung).

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal (K-14) + pendapatan jasa ketiga lini (servis, garansi, refund leasing; K-17) − penjualan ke kanal internal (nol, K-17a).

**K-17 Jasa bengkel dan refund leasing (lini jasa `v`).** Tiga lini jasa: `servis` (jam servis ditagih ke pelanggan), `garansi` (jam garansi ditagih ke prinsipal), dan `refund` (refund dari perusahaan leasing, dicatat sebagai jasa pendukung ketiga).
- Volume jasa per lini **tidak diisi langsung** = unit masuk bengkel per hari × hari **kalender** bulan itu × jam terjual per unit masuk. Servis: 24, 25, 20 unit per hari × 1,6 jam; garansi: 4, 4, 3 unit per hari × 2,5 jam; refund: 1,3, 1,4, 1 "unit per hari" × 1. Untuk refund volume ini dibaca sebagai jumlah unit yang menghasilkan refund; ia **tidak** dihitung dari unit baru yang terjual lewat kanal leasing (K-10).
- Tarif per lini **tidak diisi langsung**: servis = tarif jam servis (180.000); garansi = tarif jam garansi yang ditagih ke prinsipal (150.000); refund = nilai pembiayaan leasing per unit (170 juta) × persen refund (2,5%) = 4.250.000 per unit. Tidak diindeks.
- Pendapatan jasa per lini = volume × tarif × (1 + skenario harga). Contoh Januari: servis 24 × 31 × 1,6 = 1.190,4 jam × 180.000 = 214.272.000; garansi 310 jam × 150.000 = 46.500.000; refund 40,3 × 4.250.000 = 171.275.000.
- Beban pokok jasa per lini = volume × bahan habis pakai bengkel per unit jasa × indeks inflasi (servis 25.000, garansi 20.000 per jam; refund kosong = nol). Contoh Januari servis: 1.190,4 × 25.000 × 1,004 = 29.879.040.

Perlakuan: pendapatan ketiga lini, **termasuk refund**, masuk pendapatan usaha (K-16), bukan pendapatan lain-lain. Pendapatan jasa **tidak** masuk piutang usaha (dianggap diterima tunai bulan itu, K-90) dan **tidak** masuk piutang prinsipal (jam garansi tidak menjadi klaim K-28c), tetapi seluruhnya masuk dasar PPN keluaran dengan tarif penuh, tanpa porsi kena PPN kanal (K-80). Beban pokok jasa masuk beban pokok penjualan (K-37), dibayar tunai bulan itu, dan **tidak** masuk dasar PPN masukan, utang lain-lain, atau akrual. Upah mekanik **tidak** masuk beban pokok jasa: mekanik adalah karyawan bulanan kelompok JUAL (K-18).
Input: L3.OPS34.UNIT_ENTRY_HARI, L3.OPS34.JAM_PER_ENTRY (hasilnya mengisi L2.E1.VOL_JASA; jangan mengisi L2.E1.VOL_JASA), L3.OPS34.TARIF_SERVIS, L3.OPS34.TARIF_GARANSI_ATPM, L3.OPS34.NILAI_PEMBIAYAAN_UNIT, L3.OPS34.REFUND_LEASING_PCT (hasilnya mengisi L2.E1.TARIF_JASA untuk lini `servis`, `garansi`, dan `refund`; jangan mengisi L2.E1.TARIF_JASA), L2.E1.BIAYA_JASA_UNIT (diisi langsung).

**K-17a Blok yang tidak dipakai bisnis ini.** Semuanya netral bila kosong:
- kanal transfer internal antar-engine;
- pembelian dalam valuta asing dan bea masuk;
- biaya proses dikapitalisasi; susut proses (faktor terima hanya memuat selisih terima, K-25);
- beban penjualan khusus per kanal.

Blok yang **dipakai**: biaya masuk per unit lapis khusus dan ongkos masuk (K-26), rabat, kompensasi penurunan harga, insentif, klaim barang rusak, klaim ditolak, dan hari tagih klaim prinsipal (K-27 sampai K-28c), pembiayaan persediaan (wholesale financing, K-28d), ruang simpan (K-23), jasa bengkel (K-17), dan garansi (K-15c).
Input (semuanya kosong): L2.E1.PORSI_INTERNAL, L2.E1.BIAYA_PROSES_UNIT, L2.E1.SUSUT_PROSES_PCT.

**K-18 Mekanik bengkel (jumlah orang khusus).** Jumlah mekanik **tidak diisi langsung** = jumlah kapasitas jasa (jam hadir mekanik) semua lini ÷ jam hadir per mekanik per bulan; nol bila jam hadir per mekanik kosong. Di masukan ini (1.400 jam servis + 350 jam garansi; refund kosong) ÷ 175 = 10 orang setiap bulan. Jumlah ini adalah jumlah orang khusus kelompok **JUAL** (K-50), sehingga gaji, THR, bonus, dan BPJS mekanik masuk biaya SDM kelompok JUAL dan disajikan di **beban penjualan**, bukan beban pokok. Tenaga penjual (14 orang) masuk jumlah dasar kelompok JUAL. Kapasitas jasa tidak membatasi volume jasa (K-17): tidak ada pemotongan volume bila jam terjual melebihi jam hadir.
Input: L3.OPS34.KAPASITAS_JASA, L3.OPS34.JAM_HADIR_MEKANIK_BULAN (hasilnya mengisi L1.9.HC_KHUSUS untuk kelompok JUAL; jangan mengisi L1.9.HC_KHUSUS).

---

