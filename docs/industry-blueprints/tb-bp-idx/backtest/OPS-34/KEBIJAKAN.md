# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-34 (diler mobil: unit baru dari prinsipal dengan wholesale financing, unit bekas tukar tambah, suku cadang, bengkel servis dan garansi, refund leasing; tiga kanal)

Paket: lapis 1 umum, engine E1 (perdagangan dan distribusi: beli, simpan, layani, jual barang), lapis khusus OPS-34 (SPK dan konversi ke faktur, harga daftar dan diskon, harga faktur atau appraisal, biaya masuk PDI, rekondisi, dan selisih BBN, stok pengaman dan tambahan, selisih terima dan opname, umur stok dan NRV, rabat target dan insentif prinsipal, hari tagih klaim, wholesale financing, jam jasa bengkel dan mekanik, tarif servis dan garansi, refund leasing).
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03 dan OPS-31. Kebijakan lapis umum yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E1 dan lapis khusus OPS-34. Urutan hitung yang aman: B (penjualan, pengiriman, jasa bengkel, jumlah mekanik), D (pembelian dan persediaan, butuh unit terjual B), C (kapasitas, butuh unit dibeli D), H (SDM, butuh jam orang C dan jumlah mekanik B), I dan J (aset, sewa), E (pool dan beban pokok), lalu F sampai N.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan produk adalah **unit**: satu mobil untuk unit baru dan unit bekas, satu butir untuk suku cadang. Engine menjumlahkan unit ketiga produk apa adanya (tanpa konversi) di unit terkirim per kanal, unit ditangani gudang, dan basis pool. Satuan lini jasa adalah **jam** (untuk `refund`: unit yang menghasilkan refund). Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Unit, jam, trip, titik antar, dan jumlah mekanik boleh pecahan. Harga jual, harga faktur, appraisal, biaya masuk, ongkos masuk, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, piutang prinsipal, utang pembiayaan persediaan, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Target stok memakai penjualan bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral). Isian berperiode menimpa isian `*` untuk bulan itu saja.

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (di masukan: 5, 4, 5, jadi 26, 24, 26). Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan.
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians biaya gudang dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah 5% yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), pool gudang tunai dasar dan ketiga tarif pool (K-29, K-29a), harga BBM dan perawatan armada per km (K-15a), serta bahan habis pakai bengkel per unit jasa (K-17).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan (K-52).
- Tidak diindeks (nilai nominal bulan itu): harga jual, harga faktur dan appraisal, biaya PDI, rekondisi, BBN, ongkos masuk, insentif dan kompensasi per unit, tarif servis, tarif garansi, nilai pembiayaan dan persen refund, tarif jasa angkut per unit, biaya tol per trip, listing, uang muka prinsipal, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong (di masukan ini kosong). Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual terpenuhi (SKEN_VOL); harga jual daftar dan tarif ketiga lini jasa termasuk refund (SKEN_HARGA); harga faktur atau appraisal per unit, **tidak** termasuk ongkos masuk dan biaya masuk PDI, rekondisi, dan selisih BBN (SKEN_BAHAN); BBM armada dan pool listrik gudang, bagian dasar maupun bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga beli dalam USD dan bea masuk kosong di paket ini (K-17a). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada masukan ini seluruhnya kosong.
Input: L1.1.KURS, L2.E1.HARGA_USD, L2.E1.BEA_PCT, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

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

## C. Kapasitas dan kegiatan gudang

**K-20 Jam tersedia dan kapasitas aktivitas.** Per aktivitas:
- jam tersedia = hari kerja (K-05) × shift per hari × jam efektif per shift × jumlah lini × (1 − persen henti). Persen henti kosong (aktivitas `simpan` dan `retur`) berarti nol;
- kapasitas unit per bulan = jam tersedia × kapasitas unit per jam per lini.

Input: L2.E1.SHIFT, L2.E1.JAM_SHIFT, L2.E1.LINI, L2.E1.HENTI_PCT, L2.E1.KAP_JAM.

**K-21 Unit yang ditangani.** Per produk × aktivitas = unit dibeli bulan itu (K-25, unit dibayar, **sebelum** dikurangi selisih terima) × bobot arus masuk aktivitas + unit terjual produk (K-10, sebelum retur) × bobot arus keluar aktivitas + unit retur produk (K-13, seluruh retur: layak dan rusak) × bobot arus retur aktivitas. Bobot adalah porsi arus yang melewati aktivitas itu; aktivitas yang tidak menangani suatu arus bobotnya kosong. Di masukan ini: `terima` dan `simpan` menangani arus masuk penuh; `ambil dan kemas` dan `muat dan kirim` arus keluar penuh; `retur` arus retur penuh dan `simpan` setengah arus retur.
Input: L2.E1.BOBOT_MASUK, L2.E1.BOBOT_KELUAR, L2.E1.BOBOT_RETUR.

**K-22 Jam alat, jam orang, dan utilisasi.**
- Jam alat per aktivitas = jumlah atas produk dari (unit ditangani × jam alat per unit). Jam orang per aktivitas dihitung sama dengan jam orang per unit. Jam alat per unit aktivitas `retur` kosong (nol). Jam orang per unit diisi langsung per produk untuk semua aktivitas termasuk `muat dan kirim`; aktivitas `retur` hanya diisi untuk suku cadang. Jam alat dan jam orang per unit mobil jauh lebih besar dari per butir suku cadang (mis. `ambil dan kemas` 2,3 jam orang per mobil lawan 0,025 per butir).
- Jam alat **per produk** dan jam orang **per produk** = jumlah yang sama atas semua aktivitas.
- Kebutuhan operator aktivitas = orang per lini per shift × jumlah lini × shift per hari. Jam orang tersedia = kebutuhan operator × jam efektif per shift × hari kerja (tanpa faktor henti).
- Utilisasi aktivitas = yang **terbesar** dari tiga rasio: jam alat ÷ jam tersedia; jumlah unit ditangani semua produk ÷ kapasitas unit per bulan; jam orang ÷ jam orang tersedia. Rasio yang pembaginya nol bernilai nol. Nilainya boleh di atas 1.
- Utilisasi penentu = utilisasi tertinggi di antara aktivitas (di masukan ini `ambil dan kemas` di ketiga bulan, dari rasio jam orang: sekitar 0,893, 0,945, 0,696). Jam mekanik bengkel (K-17, K-18) tidak masuk kapasitas gudang.

Jumlah pekerja harian (8) hanya dipakai cek kecukupan operator (memo).
Input: L2.E1.JAM_MESIN_UNIT, L2.E1.JAM_ORANG_UNIT, L2.E1.ORANG_PER_LINI, L2.E1.HC_HARIAN.

**K-22a Shift tambahan.** Engine E1 **tidak punya** blok shift tambahan: tidak ada shift cadangan, tidak ada biaya shift, dan tidak ada pembulatan ke atas. Kapasitas hanya dari shift dasar (K-20). Utilisasi di atas 1 tidak menimbulkan biaya apa pun; ia hanya memunculkan cek kapasitas (memo).

**K-23 Ruang simpan.** Ruang terpakai per produk = stok **akhir** bulan itu dalam unit (K-25) × ruang per unit. Ruang per unit: 12 untuk mobil baru dan bekas, 0,005 per butir suku cadang. Utilisasi ruang = jumlah ruang terpakai semua produk ÷ kapasitas ruang simpan (1.600); nol bila kapasitas ruang kosong. Utilisasi ruang ikut menentukan faktor serap (K-31); di masukan ini ia selalu di bawah utilisasi penentu aktivitas (sekitar 0,50, 0,48, 0,38), jadi tidak mengubah faktor serap.
Input: L2.E1.RUANG_UNIT, L2.E1.KAP_RUANG.

---

## D. Pembelian, prinsipal, dan persediaan

**K-24 Susut dan penghapusan (unit).** Unit susut (selisih opname) = stok unit **akhir bulan lalu** × persen selisih opname (suku cadang 0,3%; unit baru dan bekas kosong). Unit dihapus (rusak atau usang di gudang) = stok unit akhir bulan lalu × persen penghapusan (suku cadang 0,2%, diisi langsung di engine; unit baru dan bekas kosong).
Input: L3.OPS34.SELISIH_OPNAME_PCT (mengisi L2.E1.SUSUT_PCT; jangan mengisi L2.E1.SUSUT_PCT), L2.E1.HAPUS_PCT (diisi langsung).

**K-25 Rencana pembelian dan stok unit.**
- Hari pengaman **tidak diisi langsung** = hari pengaman dasar (unit baru 7, unit bekas 10, suku cadang 10) + hari stok tambahan untuk mengejar target (hanya unit baru: 0, 5, 0; produk lain kosong).
- Target stok akhir (unit) = unit terjual produk **bulan berikut** (K-03) × (hari waktu tunggu + hari siklus pesan + hari pengaman) ÷ hari kalender **bulan itu**. Waktu tunggu: unit baru 14, unit bekas 7, suku cadang 10 hari; siklus pesan 7 hari untuk ketiganya. Hari waktu tunggu, siklus, dan pengaman memakai isian bulan itu. Contoh unit baru Januari: 58,52 unit terjual Februari × (14 + 7 + 7 + 0) ÷ 31 = 52,86 unit.
- Kebutuhan unit layak = unit terjual − unit retur layak + unit dihapus + unit susut + target stok akhir − stok akhir bulan lalu, **minimal nol**.
- Persen selisih terima **tidak diisi langsung** = persen rusak saat terima + persen kurang saat terima (unit baru 0,2% + 0; suku cadang 0,3% + 0,2%; unit bekas kosong).
- Faktor terima = 1 − persen selisih terima (tidak ada susut proses, K-17a).
- Unit dibeli = kebutuhan unit layak ÷ faktor terima. Tidak dibulatkan (unit mobil boleh pecahan).
- Unit layak masuk stok = unit dibeli × faktor terima (sama dengan kebutuhan unit layak). Unit diklaim saat terima = unit dibeli × persen selisih terima.
- Stok akhir (unit) = stok akhir bulan lalu + unit layak masuk stok − unit terjual + unit retur layak − unit susut − unit dihapus.

Unit bekas "dibeli" dari tukar tambah dengan cara yang sama; tidak ada prinsipal untuk unit bekas (K-27).
Input: L3.OPS34.LEAD_TIME_PRINSIPAL (mengisi L2.E1.LEAD_TIME), L3.OPS34.SIKLUS_PESAN_SKU (mengisi L2.E1.SIKLUS_PESAN), L3.OPS34.HARI_PENGAMAN_DASAR, L3.OPS34.HARI_STOK_TAMBAH (jumlahnya mengisi L2.E1.PENGAMAN), L3.OPS34.RUSAK_TERIMA_PCT, L3.OPS34.KURANG_TERIMA_PCT (jumlahnya mengisi L2.E1.SELISIH_TERIMA_PCT). Jangan mengisi L2.E1.LEAD_TIME, L2.E1.SIKLUS_PESAN, L2.E1.PENGAMAN, dan L2.E1.SELISIH_TERIMA_PCT.
Saldo awal: stok unit per produk (L2.E1.STOK_UNIT di `saldo_awal.csv`: 55 unit baru, 13 unit bekas, 7.000 butir suku cadang).

**K-26 Harga perolehan dan nilai pembelian.**
- Harga perolehan dasar per unit = harga faktur prinsipal untuk unit baru (212 juta Januari, 215 juta Februari dan Maret), nilai appraisal tukar tambah untuk unit bekas (128 juta), dan harga beli suku cadang (72.000 per butir).
- Biaya masuk per unit **tidak diisi langsung** = jam pemeriksaan sebelum serah terima (PDI) × biaya teknisi per jam PDI + biaya rekondisi per unit + selisih BBN per unit. Selisih BBN = biaya BBN aktual − biaya BBN yang sudah termasuk harga jual (OTR); hanya selisih ini yang dikapitalisasi, BBN yang termasuk harga jual tidak menjadi biaya dan tidak menjadi pendapatan terpisah. Di masukan ini: unit baru 3 jam × 80.000 + 0 + (24,8 juta − 24,5 juta) = 540.000; unit bekas 2 jam × 80.000 + 4,5 juta + (3 juta − 3 juta) = 4.660.000; suku cadang nol.
- Harga beli per unit = harga perolehan dasar × (1 + skenario bahan) + ongkos masuk per unit (diisi langsung di engine: unit baru 1,2 juta, unit bekas 300.000, suku cadang 1.500) + biaya masuk per unit. Tidak diindeks inflasi. Contoh unit baru Januari: 212.000.000 + 1.200.000 + 540.000 = 213.740.000.
- Nilai pembelian per produk = unit dibeli × harga beli. Dasarnya unit **dibeli** (termasuk yang nanti diklaim), bruto sebelum rabat dan klaim. Biaya PDI, rekondisi, dan selisih BBN ikut dalam nilai pembelian ini.

Nilai pembelian menambah persediaan (K-28) dan adalah "pembelian barang dagang" yang dipakai PPN masukan (K-81) dan utang usaha (K-91); karena biaya masuk ada di dalamnya, PDI, rekondisi, dan selisih BBN juga ikut dasar PPN masukan dan utang usaha.
Input: L3.OPS34.HARGA_PEROLEHAN (mengisi L2.E1.HARGA_LOKAL), L3.OPS34.JAM_PDI, L3.OPS34.TARIF_PDI_JAM, L3.OPS34.REKONDISI_UNIT, L3.OPS34.BBN_AKTUAL_UNIT, L3.OPS34.BBN_DALAM_OTR_UNIT (hasilnya mengisi L2.E1.BIAYA_MASUK_UNIT), L2.E1.ONGKOS_MASUK (diisi langsung). Jangan mengisi L2.E1.HARGA_LOKAL dan L2.E1.BIAYA_MASUK_UNIT.

**K-27 Pengurang nilai persediaan dari prinsipal.** Tiga pos, per produk, semuanya mengurangi nilai persediaan pada bulan itu:
- Persen rabat per prinsipal **tidak diisi langsung** = pencapaian target beli prinsipal itu × tarif rabat atas pencapaian target. Di masukan ini: ATPM utama 1,05 × 1,5% = 1,575%; ATPM pendukung 0,9 × 1% = 0,9%.
- Rabat pembelian per produk = nilai pembelian produk (K-26) × jumlah atas prinsipal dari (porsi pembelian produk itu dari prinsipal × persen rabat prinsipal itu).
- Klaim saat terima = unit diklaim saat terima (K-25) × harga beli per unit (K-26) **di luar biaya proses sendiri**. Biaya proses sendiri per unit tidak ditagihkan ke prinsipal, jadi dikeluarkan lebih dulu dari harga beli. Di paket ini biaya proses sendiri kosong (nol, K-17a), jadi dasarnya harga beli penuh, termasuk ongkos masuk dan biaya masuk (PDI, rekondisi, selisih BBN).
- Kompensasi penurunan harga (price protection) = stok unit akhir **bulan lalu** × kompensasi per unit stok. Di masukan ini hanya unit baru di Februari (1,5 juta per unit), saat harga faktur prinsipal naik.

Porsi pembelian per produk: unit baru 100% ATPM utama; suku cadang 70% ATPM utama dan 30% ATPM pendukung; unit bekas tidak punya prinsipal (porsi kosong), jadi tidak ada rabat, kompensasi, atau bagian klaim untuk unit bekas.
Input: L2.E1.PORSI_PRINSIPAL, L2.E1.PP_UNIT (keduanya diisi langsung), L3.OPS34.CAPAI_TARGET, L3.OPS34.TARIF_RABAT_TARGET (hasilnya mengisi L2.E1.RABAT_BELI_PCT; jangan mengisi L2.E1.RABAT_BELI_PCT).

**K-28 Persediaan: rata-rata tertimbang bulanan.** Per produk:
- Biaya rata-rata per unit = (saldo Rp akhir bulan lalu + nilai pembelian − klaim saat terima − rabat − kompensasi) ÷ (stok unit akhir bulan lalu + unit layak masuk stok).
- Beban pokok barang terjual = (unit terjual − unit retur, seluruh retur) × biaya rata-rata.
- Beban barang rusak dari retur = unit retur rusak × biaya rata-rata.
- Beban susut dan selisih persediaan = unit susut × biaya rata-rata.
- Penghapusan persediaan = unit dihapus × biaya rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − klaim saat terima − rabat − kompensasi − beban pokok barang terjual − beban barang rusak dari retur − beban susut − penghapusan. Hasilnya sama dengan stok unit akhir × biaya rata-rata.

Biaya gudang dan layan (K-34) **tidak** dikapitalisasi ke persediaan. Saldo awal: saldo Rp per produk (L2.E1.SALDO_DAGANG) dan stok unit per produk (L2.E1.STOK_UNIT).

**K-28a Penyisihan penurunan nilai persediaan.**
- Porsi stok berisiko **tidak diisi langsung** = porsi nilai stok yang melewati batas umur (unit baru 5%, unit bekas 15%, suku cadang 8%; tanpa batas atas).
- Saldo penyisihan per produk = saldo persediaan Rp akhir bulan itu (K-28) × porsi stok berisiko × persen selisih biaya terhadap nilai realisasi bersih (unit baru 5%, unit bekas 10%, suku cadang 30%).
- Beban penurunan nilai bulan itu = jumlah saldo penyisihan semua produk akhir bulan itu − jumlah saldo penyisihan akhir bulan lalu (boleh negatif = pemulihan; di masukan ini negatif di ketiga bulan karena stok turun). Beban ini masuk beban pokok penjualan (K-37) dan nonkas. Persediaan di neraca disajikan setelah dikurangi penyisihan (K-94).

Input: L3.OPS34.PORSI_UMUR_LAMA (mengisi L2.E1.USANG_PCT), L3.OPS34.NRV_POTONGAN (mengisi L2.E1.NRV_POTONG_PCT). Jangan mengisi L2.E1.USANG_PCT dan L2.E1.NRV_POTONG_PCT.
Saldo awal: L2.E1.PENYISIHAN_SALDO per produk.

**K-28b Insentif dan klaim barang rusak (pengurang beban pokok).**
- Insentif prinsipal = unit terjual produk (K-10, **sebelum** retur) × insentif per unit terjual. Di masukan ini hanya unit baru (2,5 juta per unit).
- Klaim barang rusak = beban barang rusak dari retur (K-28) × porsi barang rusak yang dapat diklaim ke prinsipal (suku cadang 50%, diisi langsung di engine).

Keduanya mengurangi beban pokok penjualan (K-37) bulan itu; keduanya tidak mengurangi nilai persediaan.
Input: L3.OPS34.INSENTIF_TARGET_UNIT (mengisi L2.E1.INSENTIF_UNIT; jangan mengisi L2.E1.INSENTIF_UNIT), L2.E1.KLAIM_RUSAK_PCT (diisi langsung).

**K-28c Klaim terhitung per prinsipal, klaim ditolak, piutang prinsipal, dan uang muka prinsipal.**
- Klaim terhitung per prinsipal = jumlah atas produk dari [(klaim saat terima + klaim barang rusak + insentif + kompensasi) produk itu × porsi pembelian produk itu dari prinsipal] + [jumlah atas produk dari (nilai pembelian × porsi pembelian dari prinsipal)] × persen rabat prinsipal itu. Jadi bagian rabat dihitung dengan persen rabat prinsipal sendiri, sedangkan pos lain dibagi menurut porsi pembelian. Jam garansi bengkel (K-17) **tidak** termasuk di sini.
- Klaim ditolak = klaim terhitung × persen klaim ditolak prinsipal itu (diisi langsung di engine: ATPM utama 2%, ATPM pendukung 5%). Jumlah klaim ditolak semua prinsipal **menambah** beban pokok penjualan (K-37). Rabat, klaim, dan insentif yang sudah dicatat tidak dikoreksi.
- Saldo piutang klaim prinsipal = (klaim terhitung − klaim ditolak) × hari tagih klaim ÷ hari kalender (ATPM utama 30 hari, ATPM pendukung 45 hari). Saldo ini dihitung ulang setiap bulan; perubahannya dari bulan lalu adalah arus kas operasi.
- Uang muka kepada prinsipal diisi langsung sebagai **saldo akhir bulan** (ATPM utama 500, 600, 400 juta; ATPM pendukung kosong = nol). Perubahannya arus kas operasi.

Piutang prinsipal dan uang muka prinsipal adalah "aset operasi lain engine" (K-95).
Input: L2.E1.TOLAK_PCT, L2.E1.UM_PRINSIPAL (keduanya diisi langsung), L3.OPS34.HARI_TAGIH (mengisi L2.E1.HARI_TAGIH_KLAIM; jangan mengisi L2.E1.HARI_TAGIH_KLAIM).
Saldo awal: L2.E1.PIUTANG_PRINSIPAL per prinsipal (ATPM utama 340 juta, ATPM pendukung 8 juta); L2.E1.UM_PRINSIPAL per prinsipal (500 juta dan nol).

**K-28d Pembiayaan persediaan (wholesale financing).** Saldo utang pembiayaan persediaan = jumlah atas produk dari (saldo persediaan Rp akhir bulan itu, K-28, **sebelum** penyisihan × porsi dibiayai). Porsi dibiayai hanya untuk unit baru (80%). Bunga = saldo utang pembiayaan **akhir bulan lalu** × suku bunga tahunan (9%) ÷ 12 (Januari: 9.152 juta × 9% ÷ 12 = 68,64 juta). Bunga dibayar tunai bulan itu dan disajikan di beban keuangan (K-100). Saldo utang pembiayaan adalah liabilitas operasi lain engine (K-96): perubahannya arus kas **operasi**, bukan pendanaan.
Input: L3.OPS34.PORSI_WHOLESALE (mengisi L2.E1.PORSI_DIBIAYAI), L3.OPS34.BUNGA_WHOLESALE (mengisi L2.E1.BUNGA_STOK_PCT). Jangan mengisi L2.E1.PORSI_DIBIAYAI dan L2.E1.BUNGA_STOK_PCT.
Saldo awal: L2.E1.SALDO_PEMBIAYAAN (9.152 juta).

---

## E. Upah layan langsung, biaya gudang, dan beban pokok

**K-29 Pool biaya gudang.** Sepuluh pool, dengan sifat dan basis alokasi. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti gudang dan armada operasi.

| No | Pool | Isi | Basis alokasi |
|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × porsi biaya bersama | jam orang |
| 2 | Staf gudang | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama | jam orang |
| 3 | Penyusutan | Penyusutan aset tetap **dan aset hak guna** bertujuan PABRIK × porsi biaya bersama (di paket ini hanya rak dan alat angkut gudang; sewa ruang pamer dan peralatan bengkel bertujuan JUAL) | jam alat |
| 4 | Listrik | Bagian dasar: dasar (25 juta) × indeks inflasi × (1 + skenario energi) | jam alat |
| 5 | Air dan utilitas | Bagian dasar: dasar (5 juta) × indeks inflasi | jam alat |
| 6 | Pemeliharaan alat | Bagian dasar: dasar (8 juta) × indeks inflasi | jam alat |
| 7 | Pemeliharaan bangunan | Dasar (10 juta) × indeks inflasi | luas per produk (unit baru 800, unit bekas 300, suku cadang 200) |
| 8 | Keamanan dan kebersihan | Dasar (15 juta) × indeks inflasi | luas per produk |
| 9 | Mutu dan opname | Dasar (3 juta) × indeks inflasi | unit terjual per produk (K-10; butir suku cadang mendominasi) |
| 10 | Asuransi persediaan | Dasar (12 juta) × indeks inflasi | luas per produk |

Semua bagian dasar pool diisi langsung di engine (lapis khusus OPS-34 tidak mengisi pool). Biaya bengkel di luar bahan habis pakai (K-17) tidak punya pool sendiri.
Porsi biaya bersama engine = 1 (paket satu engine; isian ini **wajib 1**, kosong berarti nol).
Input: L2.E1.POOL_LISTRIK_DASAR, L2.E1.POOL_AIR_DASAR, L2.E1.POOL_PEML_ALAT_DASAR, L2.E1.POOL_PEML_BANG_DASAR, L2.E1.POOL_KEAMANAN_DASAR, L2.E1.POOL_MUTU_DASAR, L2.E1.POOL_ASURANSI_STOK_DASAR, L2.E1.LUAS_PRODUK, L2.E1.PORSI_BERSAMA.

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per **jam alat**, pada harga Desember 2026 (di masukan ini 1.500, 300, dan 1.000 per jam alat). Bagian mengikuti kegiatan pool itu = tarif × jumlah jam alat semua produk bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool gudang tunai (pool 4–10), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan ketiga pool dibebankan **langsung** ke produk menurut porsi jam alat produk terhadap jumlah jam alat semua produk, tanpa faktor serap. Bila jumlah jam alat nol, bagian ini nol. Ia menambah biaya gudang per produk (K-32 butir 5).

Input: L2.E1.POOL_LISTRIK_TARIF, L2.E1.POOL_AIR_TARIF, L2.E1.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap. Di masukan ini porsi variabel diisi untuk SDM tidak langsung (20%), listrik (30%), air dan utilitas (50%), dan pemeliharaan alat (40%).
Input: L2.E1.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur.** Utilisasi acuan = yang lebih tinggi antara utilisasi penentu aktivitas (K-22) dan utilisasi ruang simpan (K-23). Faktor serap = yang lebih kecil antara 1 dan (utilisasi acuan ÷ utilisasi kapasitas normal 0,85). Bagian tetap yang diserap produk = bagian tetap tiap pool × faktor serap. Beban kapasitas menganggur = jumlah bagian tetap semua pool − jumlah yang diserap, **ditambah** (variabel + tetap terserap) pool yang jumlah basisnya atas semua produk nol (tidak terjadi di masukan ini). Disajikan di beban pokok penjualan bulan itu. Di masukan ini faktor serap tepat 1 di Januari dan Februari (utilisasi penentu di atas 0,85) dan sekitar 0,819 di Maret (beban kapasitas menganggur sekitar 20,6 juta). Utilisasi mekanik (memo, O.3) tidak ikut.
Input: L2.E1.KAP_NORMAL.

**K-32 Urutan dan cara alokasi biaya gudang.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk (jam orang per produk, jam alat per produk, luas per produk, atau unit terjual per produk; lihat tabel K-29). Pool yang jumlah basisnya nol tidak dialokasikan (masuk K-31).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a). Hasilnya **biaya gudang per produk**.

Tidak ada alokasi bertahap antarpool.

**K-33 Upah layan langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan borongan, THR, bonus, BPJS) × porsi biaya bersama (= 1) dialokasikan ke produk menurut porsi jam orang produk (semua aktivitas, K-22) terhadap jumlah jam orang semua produk. Mekanik bengkel bukan kelompok LANGSUNG (K-18). Tidak terkena faktor serap.
Upah harian dan borongan sendiri dihitung di K-52 dari basis upah tiap aktivitas.
Input: L2.E1.BASIS_UPAH, L2.E1.TARIF_BORONG, L1.9.TARIF_JAM_HARIAN.

**K-34 Biaya gudang dan layan.** Per produk = upah layan langsung (K-33) + biaya gudang per produk (K-32). Seluruhnya dibebankan ke beban pokok penjualan **bulan itu**; tidak ada bagian yang masuk persediaan.

**K-36 Varians biaya gudang.** Pada bulan BP varians nol.
Input: L2.E1.GL_LISTRIK, L2.E1.GL_AIR, L2.E1.GL_PEML_ALAT, L2.E1.GL_PEML_BANG, L2.E1.GL_KEAMANAN, L2.E1.GL_MUTU, L2.E1.GL_ASURANSI_STOK (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah atas semua produk dari beban pokok barang terjual (K-28)
- \+ biaya gudang dan layan semua produk (K-34)
- \+ beban kapasitas menganggur (K-31)
- \+ beban barang rusak dari retur, beban susut dan selisih persediaan, dan penghapusan persediaan (K-28)
- \+ beban penurunan nilai persediaan (K-28a, boleh negatif)
- \+ klaim ditolak semua prinsipal (K-28c)
- − insentif prinsipal dan klaim barang rusak (K-28b)
- \+ beban pokok jasa ketiga lini (K-17) + varians (nol, K-36).

Rabat, klaim saat terima, dan kompensasi penurunan harga **tidak** muncul sendiri di beban pokok; pengaruhnya lewat biaya rata-rata (K-28). Biaya pengiriman, biaya saluran, beban garansi diler (K-15c), dan biaya mekanik (K-18) ada di beban penjualan, bukan beban pokok. Bunga wholesale financing ada di beban keuangan.

---

## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Volume jual (unit terkirim, sebelum retur) per kanal × ongkos kirim per unit kanal itu. Di OPS-34 pos ini **kosong (nol)**: biaya pengiriman dihitung engine (K-15a), dan mengisi keduanya berarti menghitung ganda.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi lapis umum.** Pendapatan neto kanal × persen komisi kanal itu, dibayar tunai tanpa PPN. Di OPS-34 pos ini **kosong (nol)**: komisi ketiga kanal dihitung engine sebagai biaya saluran (K-15).
Input: L1.8.KOMISI_PCT (kosong).

**K-42† Promosi.** Dasar promosi (120 juta) × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan, tidak diindeks. Di masukan ini program armada (listing) hanya kanal korporasi, 10 juta per bulan. Kena PPN masukan dan masuk utang lain-lain; tidak masuk akrual.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman lapis umum (nol) + komisi lapis umum (nol) + promosi + listing + biaya SDM kelompok JUAL (tenaga penjual **dan** mekanik bengkel, K-18) + penyusutan aset tetap dan aset hak guna bertujuan JUAL (peralatan bengkel baru mulai Februari, kendaraan operasional lama sampai bulan sebelum dilepas, aset hak guna ruang pamer mulai Februari) + beban kerugian piutang (K-90) + beban penjualan engine. Beban penjualan engine = jumlah atas kanal dari (biaya pengiriman K-15a + biaya saluran K-15 + beban penjualan khusus K-15, nol) + jumlah atas produk dari beban garansi diler (K-15c). **Seluruh** beban penjualan engine, termasuk biaya saluran dan beban garansi, kena PPN masukan dan masuk utang lain-lain (K-81, K-92).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini hanya lima yang diisi (sewa kantor, telepon dan internet, ATK, jasa profesional, TI) untuk satu departemen. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (kosong, nol). Bila diisi: dibayar tunai di bulan yang sama dan tidak kena PPN.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (operator gudang dan awak), TIDAK_LANGSUNG, STAF_PABRIK (staf gudang dan toko), JUAL (tenaga penjual dan mekanik bengkel), UMUM. Jumlah orang bulanan = jumlah dasar (LANGSUNG 6, TIDAK_LANGSUNG 2, STAF_PABRIK 3, JUAL 14, UMUM 8) + jumlah khusus. Jumlah khusus hanya kelompok JUAL = jumlah mekanik dari lapis khusus (K-18; 10 orang); kelompok lain nol. Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.KELOMPOK. L1.9.HC_KHUSUS diisi lapis khusus (K-18), jangan diisi.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (diisi untuk LANGSUNG 10% dan TIDAK_LANGSUNG 5%).
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jumlah jam orang semua aktivitas berbasis JAM (K-22) × tarif jam harian + jumlah atas aktivitas berbasis BORONG dari (unit ditangani semua produk di aktivitas itu, K-21 × tarif borongan aktivitas itu)) × indeks upah × (1 + skenario upah). Di masukan ini `terima` berbasis BORONG (300 per unit ditangani, mobil dan butir sama), `simpan` dan `muat dan kirim` BULANAN, `ambil dan kemas` dan `retur` berbasis JAM (tarif 18.000 per jam). Aktivitas berbasis BULANAN tidak menimbulkan upah harian. Mekanik bengkel tidak menimbulkan upah harian (K-18). Engine ini tidak punya biaya shift tambahan (K-22a).
Input: L2.E1.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E1.TARIF_BORONG.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus (di masukan: 12, jadi utang bonus naik sepanjang horizon).
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (di masukan ini batas hanya untuk Kesehatan 12 juta dan JP 10 juta). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu, hanya LANGSUNG) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan (hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah layan langsung per produk (K-33), lalu ke beban pokok penjualan bulan itu;
- TIDAK_LANGSUNG ke pool 1 (K-29);
- STAF_PABRIK ke pool 2 (K-29);
- JUAL (termasuk mekanik bengkel) ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini peralatan bengkel baru (tujuan JUAL) dibelanjakan Januari (100 juta) dan Februari (250 juta) dan siap pakai Februari.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Contoh: peralatan bengkel baru (350 − 30 juta) ÷ 60 = 5,33 juta per bulan mulai Februari. Penyusutan per tujuan:
- PABRIK (rak dan alat angkut gudang) ke pool penyusutan (pool 3, K-29), lalu ke beban pokok lewat biaya gudang per produk atau beban kapasitas menganggur; tidak ada bagian yang masuk persediaan;
- JUAL (peralatan bengkel baru, kendaraan operasional lama) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan operasional lama dilepas Maret dengan hasil 150 juta (nilai buku akhir Februari 140 juta).
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini sewa ruang pamer tambahan (tujuan **JUAL**) mulai Februari, 30 juta per bulan untuk 24 bulan, diskonto 12% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62. Karena tujuannya JUAL, penyusutan aset hak guna masuk **beban penjualan** (K-44), bukan pool penyusutan gudang atau beban umum.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak (di masukan ini sisa masa kosong: 6 juta ÷ 12 = 0,5 juta per bulan), dan berhenti saat saldo pembuka habis. Pembayaran Januari 12 juta bermasa 12 bulan menambah 1 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + pool gudang tunai, yaitu pool 4–10 termasuk bagian bertarif K-29a) bulan itu × hari akrual ÷ hari kalender. Beban penjualan engine, promosi, dan listing tidak masuk dasar akrual. Akrual tanpa PPN. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas). Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Di masukan ini saldo pembuka revolver 100 juta dilunasi penuh di Januari; Februari dan Maret tidak ada penarikan maupun saldo. Kas akhir di atas kas minimum (1 M) setiap bulan (sekitar 4,09 M, 4,39 M, 6,04 M); plafon 500 juta tidak terpakai.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72† Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu. Di masukan ini dividen 400 juta dibayar Maret; tidak ada setoran modal.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (K-14: setelah potongan, promo, dan retur) × porsi kena PPN kanal itu (di masukan ini 1 untuk ketiga kanal), ditambah **seluruh** pendapatan jasa ketiga lini (servis, garansi, refund; K-17), tanpa porsi kena PPN. PPN keluaran = dasar × tarif PPN. Biaya saluran tidak mengubah dasar ini. Uang muka pelanggan (tanda jadi SPK) tidak dikenai PPN dalam model.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian barang dagang + dasar pembelian non-bahan + belanja modal.
- Pembelian barang dagang = jumlah atas produk dari nilai pembelian (K-26, termasuk ongkos masuk dan biaya masuk PDI, rekondisi, selisih BBN), bruto sebelum rabat dan klaim saat terima.
- Dasar pembelian non-bahan = 14 pos beban umum tunai + pool gudang tunai (pool 4–10, bagian dasar dan bagian bertarif K-29a) + pengiriman lapis umum (nol) + promosi + listing + seluruh beban penjualan engine (K-44: biaya pengiriman, biaya saluran, beban penjualan khusus, beban garansi diler).

PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.
Tidak masuk dasar PPN masukan: gaji, upah, BPJS (termasuk mekanik), beban pokok jasa bengkel (K-17), komisi lapis umum, biaya dibayar di muka, sewa PSAK 116, bunga (termasuk bunga wholesale financing), imbalan kerja, alokasi antarperusahaan, uang muka prinsipal, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldo PPN positif di ketiga bulan.

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Rugi fiskal awal adalah angka tetap untuk setahun (kosong di masukan ini).
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldo positif di ketiga bulan. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-34 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu (K-14) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Hari piutang: tunai 1, leasing 12, korporasi 30. Piutang termasuk PPN dan tidak dikurangi biaya saluran. Pendapatan jasa bengkel dan refund (K-17) **tidak** masuk piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan (korporasi 0,5%; tunai dan leasing kosong). Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan; boleh negatif). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha (prinsipal dan pemasok unit).** Saldo = pembelian barang dagang bulan itu (K-81: nilai pembelian bruto) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender. Rabat dan klaim tidak mengurangi dasar ini. Hari utang bahan di masukan ini 7.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan adalah tanda jadi SPK: kanal tunai 400, 450, 300 juta dan kanal leasing 200, 220, 150 juta (korporasi kosong). Uang muka pemasok 20, 20, 15 juta. Uang muka pelanggan tidak dikenai PPN dalam model. Uang muka kepada prinsipal diisi di engine (K-28c), bukan di sini.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = jumlah saldo persediaan semua produk (K-28) dikurangi jumlah saldo penyisihan penurunan nilai (K-28a). Tidak ada bahan dan barang dalam proses terpisah.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (piutang klaim prinsipal + uang muka prinsipal, K-28c) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). Saldo PPN lebih bayar dan PPh badan lebih bayar **tidak** masuk sini (tetap bertanda di K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo bertanda, K-84) + saldo PPN (saldo bertanda, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (utang wholesale financing, K-28d).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16; termasuk jasa bengkel dan refund leasing)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, dikurangi beban provisi
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman (berjangka dan revolver) + bunga sewa + bunga wholesale financing (K-28d) − pendapatan bunga − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101 Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna, yaitu **seluruh** penyusutan yang terjadi bulan itu (termasuk yang masuk pool gudang). EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (bertanda, K-85).
- Jumlah liabilitas = liabilitas modal kerja (K-96, termasuk utang pembiayaan persediaan) + pinjaman (berjangka dan revolver) + liabilitas sewa.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103 Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja (pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba)
  - − laba selisih kurs nonkas, − perubahan nilai wajar derivatif di laba rugi + kas derivatif (semuanya nol)

  Karena itu bunga, pajak, PPN atas pembelian (termasuk atas belanja modal), uang muka dan piutang prinsipal, perubahan utang pembiayaan persediaan, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81.
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.
- OCI pengukuran kembali = − pengukuran kembali imbalan kerja; OCI lindung nilai nol.

---

## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Satuan `unit` adalah mobil atau butir suku cadang (K-01); satuan `unit jasa` adalah jam (K-17).

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E1.VOL_JUAL_BP | Volume jual per produk × kanal (K-10) = SPK × konversi × pemenuhan × (1 + skenario volume); **sebelum** retur; unit mobil atau butir suku cadang. |
| L2.E1.PDPT_KOTOR | Volume jual × harga daftar × (1 + skenario harga) (K-10); **sebelum** potongan, promo, dan retur, tanpa PPN dan tanpa BBN. |
| L2.E1.DISKON | Potongan = pendapatan kotor × diskon pelanggan (K-11); **tidak** termasuk promo aksesori dan retur. |
| L2.E1.RETUR | Nilai retur = (kotor − potongan − promo) × tingkat retur (K-13); **termasuk** retur layak dan rusak; **bukan** nilai biaya barang retur. |
| L2.E1.PDPT_NETO | Kotor − potongan − promo − retur per produk × kanal (K-14); **tidak** termasuk pendapatan jasa bengkel dan refund, **tidak** dikurangi biaya saluran, tanpa PPN. |
| L2.E1.BIAYA_SALURAN | Komisi saluran per kanal = pendapatan neto kanal × persen komisi saluran (K-15); **bukan** komisi lapis umum (nol) dan bukan listing program armada. |
| L2.E1.TRIP | Trip armada sendiri per kanal (K-15a) = yang lebih besar dari hitungan titik antar dan hitungan muatan, keduanya × porsi armada sendiri; pecahan, tidak dibulatkan; **tidak** termasuk angkutan pihak ketiga. |
| L2.E1.BIAYA_KIRIM | Biaya pengiriman per kanal (K-15a) = BBM + perawatan + tol + jasa angkut pihak ketiga; **tidak** termasuk gaji sopir dan biaya saluran. |
| L2.E1.BEBAN_GARANSI | Beban garansi diler per produk (K-15c) = pendapatan neto produk semua kanal × persen garansi; **tidak** termasuk beban pokok jasa garansi bengkel (K-17) dan bukan provisi. |
| L2.E1.PDPT_JASA | Pendapatan jasa per lini (K-17) = unit masuk per hari × hari kalender × jam per unit × tarif × (1 + skenario harga); untuk `refund` tarif = nilai pembiayaan × persen refund; **tidak** termasuk penjualan suku cadang (K-10) dan tanpa PPN. |
| L2.E1.HPP_JASA | Beban pokok jasa per lini (K-17) = volume jasa × bahan habis pakai per unit jasa × indeks inflasi; **tidak** termasuk gaji mekanik (kelompok JUAL, K-18) dan suku cadang yang dijual. |
| L2.E1.UNIT_AKTIVITAS | Unit ditangani per produk × aktivitas (K-21) = unit dibeli × bobot masuk + unit terjual × bobot keluar + unit retur × bobot retur; arus masuk memakai unit **dibeli**, bukan unit layak. |
| L2.E1.JAM_ORANG | Jam orang per aktivitas (K-22) = jumlah atas produk dari unit ditangani × jam orang per unit (diisi langsung, termasuk `muat dan kirim`); **tidak** termasuk jam alat dan jam mekanik bengkel. |
| L2.E1.UTILISASI | Utilisasi per aktivitas (K-22) = yang terbesar dari rasio jam alat, rasio unit ditangani terhadap kapasitas, dan rasio jam orang; **tidak** dibatasi 1 dan **tidak** memuat utilisasi ruang atau utilisasi mekanik. |
| L2.E1.STOK_TARGET | Target stok akhir per produk (K-25) = unit terjual bulan **berikut** × hari (tunggu + siklus + pengaman dasar + tambahan) ÷ hari kalender bulan itu; Maret memakai penjualan Maret. |
| L2.E1.BELI_UNIT | Unit dibeli per produk (K-25) = kebutuhan unit layak ÷ (1 − selisih terima); **termasuk** unit yang diklaim saat terima, tidak dibulatkan. |
| L2.E1.STOK_UNIT | Stok akhir unit per produk (K-25) = stok lalu + unit layak − terjual + retur layak − susut − dihapus; **tidak** termasuk retur rusak. |
| L2.E1.HARGA_BELI | Harga beli per unit (K-26) = harga faktur atau appraisal × (1 + skenario bahan) + ongkos masuk + biaya masuk (PDI + rekondisi + selisih BBN); **tidak** dikurangi rabat dan kompensasi, **tidak** termasuk BBN yang sudah dalam harga OTR. |
| L2.E1.BELI_RP | Nilai pembelian per produk (K-26) = unit dibeli × harga beli; **tidak** dikurangi rabat, klaim saat terima, dan kompensasi. |
| L2.E1.RABAT_BELI_RP | Rabat pembelian per produk (K-27) = nilai pembelian × Σ(porsi prinsipal × pencapaian target × tarif rabat); **tidak** termasuk insentif per unit. |
| L2.E1.KLAIM_TERIMA_RP | Klaim saat terima per produk (K-27) = unit dibeli × selisih terima × harga beli di luar biaya proses sendiri (nol di paket ini); **tidak** termasuk klaim barang rusak dari retur. |
| L2.E1.PP_RP | Kompensasi penurunan harga per produk (K-27) = stok unit akhir **bulan lalu** × kompensasi per unit; **bukan** dari stok akhir bulan itu. |
| L2.E1.HPP_UNIT | Biaya rata-rata per unit (K-28) = (saldo lalu + pembelian − klaim saat terima − rabat − kompensasi) ÷ (stok lalu + unit layak); **tidak** termasuk biaya gudang dan layan dan bunga wholesale. |
| L2.E1.HPP_BARANG | Beban pokok barang terjual per produk (K-28) = (unit terjual − unit retur seluruhnya) × biaya rata-rata; **tidak** termasuk retur rusak, susut, penghapusan, insentif, dan biaya layan. |
| L2.E1.SALDO_DAGANG | Saldo persediaan Rp akhir per produk (K-28), **sebelum** penyisihan. |
| L2.E1.PENYISIHAN_SALDO | Saldo penyisihan per produk (K-28a) = saldo persediaan × porsi umur lama × persen NRV; **saldo**, bukan beban bulan itu. |
| L2.E1.INSENTIF_RP | Insentif prinsipal per produk (K-28b) = unit terjual **sebelum** retur × insentif per unit; **tidak** termasuk rabat pembelian. |
| L2.E1.KLAIM_TERHITUNG | Klaim dan rabat terhitung per prinsipal (K-28c) = bagian porsi dari (klaim saat terima + klaim barang rusak + insentif + kompensasi) + pembelian berporsi × rabat prinsipal itu; **sebelum** klaim ditolak; **tidak** termasuk jam garansi bengkel. |
| L2.E1.PIUTANG_PRINSIPAL | Saldo piutang klaim per prinsipal (K-28c) = (klaim terhitung − klaim ditolak) × hari tagih ÷ hari kalender; **saldo**, tidak termasuk uang muka prinsipal. |
| L2.E1.SALDO_PEMBIAYAAN | Saldo wholesale financing (K-28d) = Σ saldo persediaan **sebelum** penyisihan × porsi dibiayai; **tidak** termasuk bunga. |
| L2.E1.UPAH_VARIABEL | Upah harian dan borongan (K-52) = (jam orang aktivitas berbasis JAM × tarif jam + unit ditangani `terima` × tarif borongan) × indeks upah; **tidak** termasuk gaji bulanan LANGSUNG, THR, bonus, dan BPJS; engine tanpa biaya shift. |
| L2.E1.FAKTOR_SERAP | Faktor serap (K-31) = min(1; max(utilisasi penentu, utilisasi ruang) ÷ kapasitas normal); **tidak** memakai utilisasi mekanik. |
| L2.E1.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap pool dasar yang tidak terserap (+ pool tanpa basis); **tidak** termasuk bagian mengikuti kegiatan. |
| L2.E1.OVH_PRODUK | Biaya gudang per produk (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk upah layan langsung dan beban menganggur. |
| L2.E1.UPAH_PRODUK | Upah layan langsung per produk (K-33) = seluruh biaya SDM LANGSUNG × porsi jam orang produk; **termasuk** upah harian dan borongan, THR, bonus, BPJS; **tidak** termasuk mekanik. |
| L3.OPS34.VOLUME_FAKTUR | Volume faktur per produk × kanal (K-10) = SPK terbuka × konversi SPK; **sebelum** tingkat pemenuhan dan skenario volume. |
| L3.OPS34.BIAYA_MASUK_TOTAL | Biaya masuk per unit (K-26) = jam PDI × tarif PDI + rekondisi + (BBN aktual − BBN dalam OTR); **tidak** termasuk harga faktur atau appraisal dan ongkos masuk engine. |
| L3.OPS34.HC_MEKANIK | Jumlah mekanik (K-18) = Σ kapasitas jasa semua lini ÷ jam hadir per mekanik per bulan; **tidak** termasuk 14 tenaga penjual jumlah dasar JUAL. |
| L3.OPS34.REFUND_PER_UNIT | Refund leasing per unit (K-17) = nilai pembiayaan per unit × persen refund; tarif lini `refund`, **bukan** pendapatan bulan itu dan tidak dikalikan unit leasing terjual. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya gudang dan upah layan dicatat di akun SDM, penyusutan, dan pool; biaya layan yang dibebankan ke beban pokok laporan tidak punya akun sendiri, dan akun HPP hanya memuat barang. Rabat, klaim saat terima, dan kompensasi tidak punya akun laba rugi (masuk akun persediaan). **Hubungan kontrol TB:** jumlah semua akun neraca nol; jumlah semua akun laba rugi = minus laba bersih kumulatif sejak Januari (K-100) + saldo akun IDLE. IDLE satu-satunya akun yang mencatat ulang biaya tanpa akun lawan, karena biaya kapasitas menganggur sudah ada di akun SDM, penyusutan, dan pool. Paket ini satu engine; semua akun engine diisi E1 saja.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| PENJ_DAGANG | pendapatan kotor semua produk dan kanal (K-10); kredit |
| POTONGAN, PROMO_RAFAKSI, RETUR | K-11, K-12, K-13; debit |
| BIAYA_SALURAN | K-15 |
| KIRIM_BBM, KIRIM_PERAWATAN, KIRIM_TOL, KIRIM_JASA | butir 4, 5, 6, 7 K-15a, jumlah kanal |
| JUAL_KHUSUS | nol |
| BEBAN_GARANSI | beban garansi diler semua produk (K-15c); debit |
| GDG_LISTRIK, GDG_AIR, GDG_PEML_ALAT | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29a) |
| GDG_PEML_BANG, GDG_KEAMANAN, GDG_MUTU, GDG_ASURANSI | pool 7 sampai 10 |
| IDLE | beban kapasitas menganggur (K-31) |
| HPP | beban pokok barang terjual semua produk (K-28), tanpa biaya layan |
| RUSAK_RETUR, SUSUT_SELISIH, AFKIR | K-28 |
| BEBAN_NRV | beban (pemulihan) penurunan nilai (K-28a), jumlah kumulatif; di masukan ini kredit di ketiga bulan |
| BEBAN_KLAIM_TOLAK | klaim ditolak semua prinsipal (K-28c); debit |
| PENGURANG_PRINSIPAL | − (insentif + klaim barang rusak) semua produk (K-28b); kredit |
| BEBAN_BUNGA_STOK | bunga wholesale financing (K-28d) |
| PDPT_JASA | pendapatan jasa ketiga lini termasuk refund leasing (K-17); kredit |
| HPP_JASA | beban pokok jasa ketiga lini (K-17); debit |
| VARIANS_GUDANG | nol |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | kelima kelompok (K-51 sampai K-55), termasuk mekanik di JUAL |
| UPAH_HARIAN | upah harian dan borongan LANGSUNG (K-52) |
| IMBALAN | K-57 |
| KIRIM, KOMISI | nol (K-40, K-41) |
| PROMOSI, LISTING | K-42, K-43 |
| CKPN_BEBAN | beban kerugian piutang K-90 (bisa kredit) |
| GA_SEWA_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PROFESIONAL, GA_TI | beban umum tunai yang diisi (K-45); sembilan akun GA lain nol |
| JASA_MANAJEMEN | nol |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA | K-70, K-71, K-64 |
| PDPT_BUNGA, LAIN_LAIN | input bulanan; kredit |
| LABA_JUAL_ASET | laba pelepasan (K-63); kredit bila laba |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | nol |
| PPN_MASUK, PPH25 | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) dan jumlah PPh 25 dibayar sejak Januari; debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit); PIUTANG_PRINSIPAL dan UM_PRINSIPAL dari K-28c; UTANG_PEMBIAYAAN dari K-28d; UM_JUAL = jumlah uang muka pelanggan; UM_BELI = uang muka pemasok |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** titik pesan ulang, hari stok, harga neto dan margin per unit, biaya kirim per unit, volume faktur dan penjualan terpenuhi sebelum skenario, muatan per trip, penjualan hilang karena pemenuhan, komitmen pembelian terbuka, bagian variabel beban pokok, upah dan overhead variabel per produk, biaya layan per unit, kontribusi per unit, semua cek kapasitas (unit, jam alat, jam orang, ruang), cek pemenuhan, cek muatan, cek mutasi persediaan, cek klaim, dan cek alokasi.

**Memo lapis khusus** (dihitung, tidak masuk laporan; semuanya per bulan):
- Penjualan rata-rata per hari per produk = unit terjual (K-10) ÷ hari kalender. Hari stok per produk = stok akhir unit ÷ penjualan rata-rata per hari (nol bila penjualan nol). Usulan unit beli = unit dibeli (K-25). Titik pesan ulang per produk = unit terjual × (hari tunggu + hari pengaman dasar + hari tambahan) ÷ hari kalender (tanpa hari siklus).
- Nilai bersih mengejar target per produk = harga beli (K-26) × Σ(porsi prinsipal × persen rabat prinsipal) − biaya rata-rata (K-28) × (bunga wholesale setahun ÷ 12 × hari stok tambahan ÷ hari kalender + persen penghapusan).
- Komitmen pembelian terbuka = Σ produk (nilai pembelian × hari tunggu) ÷ hari kalender.
- Rabat per unit dibeli (= rabat ÷ unit dibeli) dan harga beli neto (= harga beli − rabat per unit), nilai unit masuk (= unit layak × harga beli), nilai stok lama (= saldo persediaan × porsi umur lama), susut dan rusak per unit terjual, nilai susut + rusak + penghapusan, penyisihan total, persediaan total, beban pokok barang total, selisih terima gabungan, hari pengaman total, selisih BBN per unit (= BBN aktual − BBN dalam OTR).
- Harga jual neto per unit per produk = Σ kanal pendapatan neto ÷ unit terjual; margin kotor per unit = harga jual neto − biaya rata-rata (K-28); porsi pendapatan per kanal = pendapatan neto kanal ÷ pendapatan neto semua kanal (tanpa jasa); volume terealisasi per kanal = unit terkirim kanal; pendapatan neto total (tanpa jasa); piutang usaha total (= Σ saldo piutang kanal K-90, sebelum cadangan).
- Persen rabat per prinsipal, nilai klaim per prinsipal (= klaim terhitung), piutang rabat (= Σ piutang prinsipal), pendapatan dari prinsipal per unit (= (rabat + insentif) ÷ unit terjual) dan totalnya (= Σ rabat + insentif).
- Bunga stok per unit per produk = biaya rata-rata × bunga wholesale setahun ÷ 12 × hari stok (memo di atas) ÷ hari kalender; saldo dan beban bunga wholesale = K-28d.
- Jam jasa terjual per lini = volume jasa (K-17). Utilisasi mekanik per lini = jam terjual ÷ kapasitas jasa lini itu (nol bila kapasitas kosong, yaitu lini `refund`). Biaya mekanik per unit jasa per lini = [seluruh biaya SDM kelompok JUAL (K-58, termasuk tenaga penjual) × kapasitas lini ÷ Σ kapasitas semua lini] ÷ jam terjual lini itu (refund nol).
- Pendapatan jasa servis dan garansi (= servis + garansi K-17) dan pendapatan refund (= lini `refund` K-17); keduanya memo, penyajian laporannya tetap K-16.
- Laba per unit baru = margin kotor per unit baru + (rabat + insentif unit baru) ÷ unit baru terjual + refund per unit (K-17, ditambahkan ke **setiap** unit baru, termasuk tunai dan korporasi) − bunga stok per unit baru. Selisih BBN tidak dikurangkan lagi, karena sudah ada di harga beli (K-26) dan karena itu di biaya rata-rata yang mengurangi margin.
- Laba unit bekas dan laba suku cadang = margin kotor per unit × unit terjual (sebelum retur).
- Laba bengkel = pendapatan jasa servis + garansi − beban pokok jasa servis + garansi − **seluruh** biaya SDM kelompok JUAL.
- Laba kotor diler = Σ produk (margin kotor per unit × unit terjual) + Σ ketiga lini (pendapatan jasa − beban pokok jasa) − seluruh biaya SDM kelompok JUAL.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai (cek lapis khusus tidak dijaga status bulan, jadi nilainya tidak nol di bulan BP; abaikan): stok opname, rabat dan klaim diterima, jam ditagih menurut faktur servis dan klaim garansi, saldo persediaan menurut buku besar, tujuh pembanding biaya gudang di K-36.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.OPS34.STOK_OPNAME, L3.OPS34.RABAT_DITERIMA, L3.OPS34.JAM_DITAGIH, L2.E1.STOK_AKTUAL_GL.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E1` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| produk `p` | E1 | `baru` (unit mobil baru), `bekas` (unit mobil bekas tukar tambah), `part` (suku cadang, per butir) | K-10, K-25, K-26; nama wajib persis karena memo lapis khusus merujuk `baru`, `bekas`, `part` |
| kanal `c` | E1 | `tunai`, `leasing`, `korporasi` | K-10, K-15a; tidak semua pasangan produk × kanal ber-SPK (K-10) |
| prinsipal `r` | E1 | `ATPM utama`, `ATPM pendukung` | K-27, K-28c; unit bekas tanpa prinsipal |
| aktivitas `s` | E1 | `terima`, `simpan`, `ambil dan kemas`, `muat dan kirim`, `retur`; atribut `L2.E1.BASIS_UPAH` = `BORONG`, `BULANAN`, `JAM`, `BULANAN`, `JAM` | K-20 sampai K-22, K-52 |
| lini jasa `v` | E1 | `servis`, `garansi`, `refund` | K-17, K-18; nama wajib persis karena tarif lapis khusus mengisi ketiga anggota itu menurut nama |
| pool `g` | E1 | `SDM tidak langsung`, `staf gudang dan toko`, `penyusutan`, `listrik`, `air dan utilitas`, `pemeliharaan alat`, `pemeliharaan bangunan`, `keamanan dan kebersihan`, `mutu dan opname`, `asuransi persediaan` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis; mekanik masuk `JUAL` (K-18) |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `rak dan alat angkut gudang` (`PABRIK`), `peralatan bengkel baru` (`JUAL`; belanja Jan dan Feb, siap Feb), `kendaraan operasional lama` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `ruang pamer`, atribut `L1.12.TUJUAN_SEWA=JUAL` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E1.PRODUK, L2.E1.KANAL, L2.E1.PRINSIPAL, L2.E1.AKTIVITAS, L2.E1.LAYANAN, L2.E1.POOL (lewat `anggota.csv` lingkup E1); L3.OPS34.PRODUK, L3.OPS34.KANAL, L3.OPS34.PRINSIPAL, L3.OPS34.AKTIVITAS, L3.OPS34.LAYANAN (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Nama anggota yang dirujuk lapis khusus secara langsung: produk `baru`, `bekas`, `part` (memo laba per produk) dan lini jasa `servis`, `garansi`, `refund` (tarif jasa K-17). Selain itu yang wajib persis adalah nilai atribut basis upah (`JAM`, `BORONG`, `BULANAN`), nama kelompok `k`, tujuan `u`, dan jenis fasilitas.
- Urutan pool menentukan basis alokasi (K-29).
- Isian teks lain: status `BP`; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini satu pembagi dijaga bernilai nol: kapasitas jasa lini `refund` (kosong), sehingga utilisasi mekanik lini `refund` nol dan biaya mekanik per unit jasa lini `refund` nol (memo, O.3). Daftar lengkapnya: ukuran drop, titik antar per rute, dan kapasitas muat (K-15a), jam tersedia, kapasitas unit, dan jam orang tersedia tiap aktivitas (K-22; jam alat aktivitas `retur` nol tetapi itu pembilang), kapasitas ruang (K-23), jumlah jam alat (K-29a), jumlah basis tiap pool (K-32), stok lalu + unit layak tiap produk (K-28), jam hadir per mekanik (K-18); untuk memo: unit terjual per produk, penjualan per hari, unit dibeli, pendapatan neto total, kapasitas jasa per lini dan jumlahnya, jam terjual per lini.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol: faktor terima tiap produk (K-25); kapasitas normal (K-31); jumlah jam orang semua produk (K-33); hari kalender; umur aset dan masa sewa (K-62, K-64).
