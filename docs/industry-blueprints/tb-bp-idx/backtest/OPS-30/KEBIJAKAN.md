# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-30 (jaringan toko ritel tiga format dengan pusat distribusi sendiri: beli per kg, potong dan kemas ulang, simpan, kirim ke toko, jual)

Paket: lapis 1 umum, engine E1 (perdagangan dan distribusi: beli, simpan, layani, jual barang), lapis khusus OPS-30 (permintaan dari jumlah toko × struk × hari buka × unit per struk, pemenuhan dari fill rate pusat distribusi × ketersediaan rak × kepatuhan planogram, harga beli per kg, susut trimming, rabat target pemasok, karyawan toko sebagai jumlah orang penjualan, listrik toko dan pusat distribusi sebagai pool listrik, selisih kas kasir sebagai beban penjualan khusus, luas area jual sebagai kapasitas ruang).
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03 dan OPS-31. Kebijakan lapis umum yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E1 dan lapis khusus OPS-30. Urutan hitung yang aman: B (penjualan, toko, dan pengiriman), D (pembelian dan persediaan, butuh unit terjual B), C (kapasitas, butuh unit dibeli D, trip B, dan stok akhir D; jam awak per unit K-15b dihitung di sini, sesudah K-21), H (SDM, butuh jam orang C dan jumlah karyawan toko B), I dan J (aset, sewa), E (pool dan beban pokok), lalu F sampai N.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan barang adalah **unit** kemasan siap jual di toko; harga beli dinyatakan per kg lalu diubah ke per unit dengan berat per unit (K-26). Tidak ada pembulatan di langkah antara (toko, struk, unit, trip, dan jam boleh pecahan); hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga beli, ongkos masuk, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Target stok memakai penjualan bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral). Isian berperiode menimpa isian `*` untuk bulan itu saja.

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (di masukan: 5, 4, 5, jadi 26, 24, 26). Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan. Hari kerja hanya dipakai kapasitas pusat distribusi (K-20, K-22); hari buka toko adalah input lapis khusus tersendiri (K-10).
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians biaya gudang dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah 5% yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), pool gudang tunai dasar (termasuk listrik toko dan pusat distribusi yang mengisi pool listrik, K-29) dan ketiga tarif pool (K-29a), serta harga BBM dan perawatan armada per km (K-15a).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan (K-52).
- Tidak diindeks (nilai nominal bulan itu): harga jual daftar, harga beli per kg, ongkos masuk per unit, tarif jasa angkut, tol per trip, insentif per unit, kompensasi penurunan harga per unit, selisih kas kasir, uang muka pemasok, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong (di masukan ini kosong). Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual terpenuhi (SKEN_VOL); harga jual daftar dan tarif jasa pendukung (SKEN_HARGA); harga beli per unit dari harga per kg, **tidak** termasuk ongkos masuk (SKEN_BAHAN); BBM armada dan pool listrik, bagian dasar maupun bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga beli dalam USD dan bea masuk kosong di paket ini (K-17). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada masukan ini seluruhnya kosong.
Input: L1.1.KURS, L2.E1.HARGA_USD, L2.E1.BEA_PCT, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Penjualan toko, pendapatan, dan beban penjualan engine

**K-10 Permintaan toko, pemenuhan, volume jual, dan pendapatan kotor.** Pendapatan diakui pada bulan barang terjual di toko. Tidak ada pendapatan diterima di muka selain uang muka pelanggan lapis umum (K-93). Kanal adalah format toko.
1. Jumlah struk per kanal (traffic) = jumlah toko × struk per hari per toko × hari buka bulan itu. Jumlah toko minimarket diisi per bulan (6, 7, 7); swalayan 1 dan gerai segar 3 untuk ketiga bulan. Struk per hari diisi per bulan per kanal (turun di Maret). Hari buka diisi per bulan per kanal (31, 28, 31 untuk ketiga kanal).
2. Permintaan per produk × kanal = jumlah toko × struk per hari × hari buka × unit per struk produk × kanal itu (unit per struk satu angka untuk ketiga bulan). Hasilnya sama dengan traffic × unit per struk.
3. Tingkat pemenuhan per produk × kanal = fill rate pusat distribusi produk itu × (1 − porsi waktu rak kosong kanal itu) × kepatuhan planogram kanal itu. Ketiga faktor diisi untuk semua produk dan kanal.
4. Volume terpenuhi = permintaan × tingkat pemenuhan. Volume jual = volume terpenuhi × (1 + skenario volume). Inilah "unit terjual" atau "unit dikirim ke toko", **sebelum** retur.
5. Harga jual = harga daftar per produk × kanal × (1 + skenario harga). Harga daftar barang segar di gerai segar diisi per bulan (28.500; 28.500; 29.500); lainnya satu harga untuk ketiga bulan.
6. Pendapatan kotor = volume jual × harga jual.
7. Unit terjual per produk = jumlah volume jual atas semua kanal. Unit dikirim per kanal = jumlah volume jual atas semua produk.

Input: L3.OPS30.JUMLAH_TOKO, L3.OPS30.STRUK_HARI, L3.OPS30.HARI_BUKA, L3.OPS30.UNIT_PER_STRUK (hasil butir 2 mengisi L2.E1.VOL_PESAN; jangan mengisi L2.E1.VOL_PESAN), L3.OPS30.FILL_DC, L3.OPS30.RAK_KOSONG_PCT, L3.OPS30.KOMPLIANSI_PLANOGRAM (hasil butir 3 mengisi L2.E1.PEMENUHAN; jangan mengisi L2.E1.PEMENUHAN), L3.OPS30.HARGA_DAFTAR (mengisi L2.E1.HARGA; jangan mengisi L2.E1.HARGA).

**K-11 Potongan penjualan (diskon anggota).** Potongan = pendapatan kotor × persen diskon pelanggan produk × kanal itu (di masukan: 1% minimarket, 2% swalayan, 1% gerai segar, untuk semua produk). Potongan mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: L3.OPS30.DISKON_PELANGGAN (mengisi L2.E1.DISKON_PCT; jangan mengisi L2.E1.DISKON_PCT).

**K-12 Promo rak.** Promo = (pendapatan kotor − potongan) × persen promo rak, per produk × kanal. Di masukan ini persen promo diisi untuk lima pasangan (barang kering di minimarket 3% dan swalayan 4%, barang berpendingin di swalayan 3%, barang dagang lain di minimarket 2%, barang segar di gerai segar 2%); pasangan lain nol. Promo mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: L3.OPS30.PROMO_RAK (mengisi L2.E1.PROMO_PCT; jangan mengisi L2.E1.PROMO_PCT).

**K-13 Retur penjualan.**
- Tingkat retur per produk × kanal diisi langsung di engine, hanya enam pasangan: barang kering di minimarket 0,2%; barang segar di swalayan 0,4% dan di gerai segar 0,5%; barang berpendingin di swalayan 0,3%; barang dagang lain di minimarket 0,2% dan di swalayan 0,3%. Pasangan lain nol.
- Nilai retur = (pendapatan kotor − potongan − promo) × tingkat retur, per produk × kanal, diakui pada bulan penjualan. Mengurangi pendapatan dan dasar PPN.
- Unit retur per produk = jumlah atas kanal dari (volume jual kanal itu × tingkat retur kanal itu).
- Unit retur layak = unit retur × porsi retur layak jual (satu porsi per produk untuk semua kanal: 80%, 30%, 50%, 80% untuk barang kering, segar, berpendingin, dagang lain); unit ini **kembali ke stok** (K-25). Unit retur rusak = unit retur − unit retur layak; nilainya dibebankan (K-28).

Input: L2.E1.RETUR_PCT, L2.E1.LAYAK_PCT.

**K-14 Pendapatan neto.** Per produk × kanal = pendapatan kotor − potongan − promo − retur. Pendapatan neto per kanal (jumlah atas produk) adalah dasar piutang (K-90), dasar PPN keluaran (K-80), dan dasar biaya saluran (K-15).

**K-15 Biaya saluran dan beban penjualan khusus.**
- Biaya saluran per kanal = pendapatan neto kanal itu (K-14) × persen komisi saluran kanal itu (di masukan dipakai sebagai biaya kartu dan dompet digital: 0,6% minimarket, 0,7% swalayan, 0,5% gerai segar).
- Beban penjualan khusus per kanal = **selisih kas kasir** yang dibebankan, nominal per bulan dari lapis khusus (minimarket 1,2; 1,4; 1,1 juta; swalayan 0,8 juta; gerai segar 0,6 juta per bulan). Tidak diindeks dan tidak bergantung jumlah toko.

Keduanya disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66). Selisih kas pun diperlakukan begitu (masuk dasar PPN masukan dan utang lain-lain) karena ia bagian dari beban penjualan engine.
Input: L2.E1.KOMISI_SALURAN_PCT, L3.OPS30.SELISIH_KAS (mengisi L2.E1.BEBAN_JUAL_LAIN; jangan mengisi L2.E1.BEBAN_JUAL_LAIN).

**K-15a Biaya pengiriman dari pusat distribusi ke toko.** Dihitung per kanal, tanpa pembulatan di langkah mana pun (titik antar dan trip boleh pecahan):
1. Titik antar = unit dikirim kanal ÷ unit per titik antar (diisi langsung di engine: 1.500; 2.500; 800). Bila unit per titik antar kosong, titik antar nol.
2. Trip armada sendiri = yang **lebih besar** dari dua hitungan: (titik antar × porsi armada sendiri ÷ titik antar per rute) dan (unit dikirim kanal × porsi armada sendiri ÷ kapasitas muat per trip dalam unit). Kapasitas muat per trip diisi langsung di engine (3.500; 5.000; 2.500 unit). Hitungan yang pembaginya nol bernilai nol. Di masukan ini hitungan titik antar selalu yang lebih besar di ketiga kanal.
3. Jarak tempuh = trip × km per rute.
4. BBM = jarak tempuh × liter per km × harga BBM per liter × indeks inflasi × (1 + skenario energi). Harga BBM satu angka untuk semua kanal (diisi langsung di engine, 10.000), pada harga Desember 2026.
5. Perawatan armada = jarak tempuh × perawatan per km (diisi langsung di engine: 600; 800; 700) × indeks inflasi.
6. Biaya trip lain (tol, parkir, retribusi) = trip × biaya per trip. Tidak diindeks.
7. Jasa angkut pihak ketiga = unit dikirim kanal × (1 − porsi armada sendiri) × tarif jasa angkut per unit (diisi langsung di engine). Tidak diindeks. Porsi armada sendiri diisi langsung di engine: minimarket dan swalayan 1 (jasa angkut nol), gerai segar 0,6 dengan tarif 450 per unit.
8. Biaya pengiriman kanal = BBM + perawatan + biaya trip lain + jasa angkut.

Biaya pengiriman disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tidak masuk akrual. Gaji awak dan sopir tidak dihitung di sini; jam awak masuk jam orang aktivitas `muat dan kirim` (K-15b, K-22).
Input: L2.E1.UKURAN_DROP, L2.E1.PORSI_SENDIRI, L2.E1.KAP_MUAT, L3.OPS30.DROP_RUTE (mengisi L2.E1.DROP_TRIP), L3.OPS30.KM_RUTE (mengisi L2.E1.KM_TRIP), L3.OPS30.BBM_KM (mengisi L2.E1.LITER_KM), L3.OPS30.TOL_PER_TRIP (mengisi L2.E1.TOL_TRIP), L2.E1.HARGA_BBM, L2.E1.PERAWATAN_KM, L2.E1.TARIF_ANGKUT. Jangan mengisi L2.E1.DROP_TRIP, L2.E1.KM_TRIP, L2.E1.LITER_KM, dan L2.E1.TOL_TRIP.

**K-15b Jam awak armada.** Jam awak per unit ditangani = jumlah atas kanal dari (trip armada sendiri K-15a × jam awak per trip) ÷ jumlah atas produk dari **unit ditangani** aktivitas `muat dan kirim` (K-21; termasuk unit gerai segar yang dikirim pihak ketiga); nol bila jumlah unit ditangani itu nol. Pembaginya **unit berbobot aktivitas `muat dan kirim`, bukan unit terkirim**, sehingga jam orang aktivitas itu sama dengan jumlah trip × jam awak per trip. Di masukan ini bobot arus keluar aktivitas itu 1 dan bobot arus masuk serta returnya kosong, jadi jumlah unit ditanganinya sama dengan jumlah unit terkirim semua kanal. Satu angka per bulan, tanpa dimensi produk, dan dipakai sebagai **jam orang per unit** aktivitas `muat dan kirim` untuk **setiap** produk (K-22). Isian jam orang per unit aktivitas lain tetap dari engine.
Input: L3.OPS30.JAM_TRIP (hasilnya mengisi L2.E1.JAM_ORANG_UNIT untuk aktivitas `muat dan kirim`; jangan mengisi isian itu).

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal (K-14) + pendapatan jasa pendukung (nol, K-17) − penjualan ke kanal internal (nol, K-17).

**K-17 Blok yang tidak dipakai bisnis ini.** Semuanya netral bila kosong:
- jasa pendukung (pendapatan jasa, beban pokok jasa). Dimensi lini jasa `v` diberi satu anggota dan seluruh isiannya dikosongkan;
- garansi dan servis;
- kanal transfer internal antar-engine;
- pembelian dalam valuta asing dan bea masuk;
- biaya masuk per unit di luar ongkos masuk dan biaya proses yang dikapitalisasi (K-26). Susut proses **dipakai** lewat susut trimming (K-25).

Input (semuanya kosong): L2.E1.VOL_JASA, L2.E1.TARIF_JASA, L2.E1.BIAYA_JASA_UNIT, L2.E1.GARANSI_PCT, L2.E1.PORSI_INTERNAL, L2.E1.BIAYA_MASUK_UNIT, L2.E1.BIAYA_PROSES_UNIT.

**K-18 Karyawan toko, listrik toko, dan luas area jual.** Tiga hitungan lapis khusus yang mengisi lapis umum atau engine:
- Jumlah karyawan toko = jumlah atas kanal dari (jumlah toko × karyawan per toko); karyawan per toko 6 (minimarket), 28 (swalayan), 4 (gerai segar), jadi 76 orang di Januari dan 82 orang di Februari dan Maret. Angka ini menjadi **jumlah orang khusus** kelompok JUAL (K-50); biayanya dihitung lapis umum (K-51 sampai K-55) dan disajikan di beban penjualan. Kelompok lain tidak punya jumlah orang khusus.
- Listrik toko dan pusat distribusi = jumlah atas kanal dari (jumlah toko × listrik per toko per bulan) + listrik pusat distribusi (12, 60, 9 juta per toko; pusat distribusi 30 juta), jadi 189 juta di Januari dan 201 juta di Februari dan Maret, pada harga Desember 2026. Angka ini menjadi **bagian dasar pool listrik** (pool 4, K-29), sehingga listrik toko ikut biaya gudang dan beban pokok, bukan beban penjualan.
- Ruang jual seluruh toko = jumlah atas kanal dari (jumlah toko × luas area jual per toko); luas 150, 1.200, 80, jadi 2.340 di Januari dan 2.490 di Februari dan Maret. Angka ini menjadi **kapasitas ruang simpan** (K-23).

Input: L3.OPS30.KARYAWAN_TOKO (jumlahnya mengisi L1.9.HC_KHUSUS kelompok JUAL; jangan mengisi L1.9.HC_KHUSUS JUAL), L3.OPS30.LISTRIK_TOKO, L3.OPS30.LISTRIK_DC (jumlahnya mengisi L2.E1.POOL_LISTRIK_DASAR; jangan mengisi L2.E1.POOL_LISTRIK_DASAR), L3.OPS30.LUAS_JUAL_TOKO (jumlahnya mengisi L2.E1.KAP_RUANG; jangan mengisi L2.E1.KAP_RUANG).

---

## C. Kapasitas dan kegiatan pusat distribusi

**K-20 Jam tersedia dan kapasitas aktivitas.** Per aktivitas:
- jam tersedia = hari kerja (K-05) × shift per hari × jam efektif per shift × jumlah lini × (1 − persen henti). Persen henti kosong (aktivitas `simpan` dan `retur`) berarti nol;
- kapasitas unit per bulan = jam tersedia × kapasitas unit per jam per lini.

Input: L2.E1.SHIFT, L2.E1.JAM_SHIFT, L2.E1.LINI, L2.E1.HENTI_PCT, L2.E1.KAP_JAM.

**K-21 Unit yang ditangani.** Per produk × aktivitas = unit dibeli bulan itu (K-25, unit dipesan dan dibayar, **sebelum** dikurangi selisih terima dan susut trimming) × bobot arus masuk aktivitas + unit terjual produk (K-10, sebelum retur) × bobot arus keluar aktivitas + unit retur produk (K-13, seluruh retur: layak dan rusak) × bobot arus retur aktivitas. Bobot adalah porsi arus yang melewati aktivitas itu; aktivitas yang tidak menangani suatu arus bobotnya kosong. Di masukan ini: `terima` dan `simpan` menangani arus masuk penuh; `ambil dan kemas` dan `muat dan kirim` arus keluar penuh; `retur` arus retur penuh dan `simpan` setengah arus retur.
Input: L2.E1.BOBOT_MASUK, L2.E1.BOBOT_KELUAR, L2.E1.BOBOT_RETUR.

**K-22 Jam alat, jam orang, dan utilisasi.**
- Jam alat per aktivitas = jumlah atas produk dari (unit ditangani × jam alat per unit). Jam orang per aktivitas dihitung sama dengan jam orang per unit. Jam alat per unit aktivitas `retur` kosong (nol). Jam orang per unit aktivitas `muat dan kirim` adalah jam awak per unit ditangani dari K-15b (sama untuk semua produk). Karena pembaginya unit ditangani yang sama, jam orang aktivitas itu tepat sama dengan jumlah atas kanal dari (trip armada sendiri × jam awak per trip). Aktivitas lain dari isian engine.
- Jam alat **per produk** dan jam orang **per produk** = jumlah yang sama atas semua aktivitas.
- Kebutuhan operator aktivitas = orang per lini per shift × jumlah lini × shift per hari. Jam orang tersedia = kebutuhan operator × jam efektif per shift × hari kerja (tanpa faktor henti).
- Utilisasi aktivitas = yang **terbesar** dari tiga rasio: jam alat ÷ jam tersedia; jumlah unit ditangani semua produk ÷ kapasitas unit per bulan; jam orang ÷ jam orang tersedia. Rasio yang pembaginya nol bernilai nol. Nilainya boleh di atas 1.
- Utilisasi penentu = utilisasi tertinggi di antara aktivitas (di masukan ini `muat dan kirim` di Januari dan Maret, `simpan` di Februari).

Jumlah pekerja harian hanya dipakai cek kecukupan operator (memo).
Input: L2.E1.JAM_MESIN_UNIT, L2.E1.JAM_ORANG_UNIT (semua aktivitas kecuali `muat dan kirim`), L2.E1.ORANG_PER_LINI, L2.E1.HC_HARIAN.

**K-22a Shift tambahan.** Engine E1 **tidak punya** blok shift tambahan: tidak ada shift cadangan, tidak ada biaya shift, dan tidak ada pembulatan ke atas. Kapasitas hanya dari shift dasar (K-20). Utilisasi di atas 1 tidak menimbulkan biaya apa pun; ia hanya memunculkan cek kapasitas (memo).

**K-23 Ruang simpan.** Ruang terpakai per produk = stok **akhir** bulan itu dalam unit (K-25, stok di pusat distribusi) × ruang rak per unit. Utilisasi ruang = jumlah ruang terpakai semua produk ÷ kapasitas ruang; bila kapasitas ruang nol, utilisasi ruang nol. Kapasitas ruang di paket ini **bukan** isian engine, melainkan ruang jual seluruh toko dari K-18 (jadi stok pusat distribusi dibandingkan dengan luas area jual toko). Utilisasi ruang (sekitar 0,20; 0,21; 0,17) lebih rendah daripada utilisasi penentu aktivitas, jadi tidak menentukan faktor serap (K-31), tetapi tetap harus dibandingkan.
Input: L3.OPS30.LUAS_RAK_UNIT (mengisi L2.E1.RUANG_UNIT; jangan mengisi L2.E1.RUANG_UNIT); kapasitas ruang dari K-18.

---

## D. Pembelian dari pemasok, persediaan, dan klaim pemasok

Di engine dan lapis khusus, "prinsipal" berarti pemasok. Anggota dimensi `r`: `pemasok utama` dan `pemasok pendukung`.

**K-24 Susut dan penghapusan (unit).** Unit susut (selisih opname) = stok unit **akhir bulan lalu** × persen selisih opname (0,2%; 1%; 0,4%; 0,2%). Unit dihapus (kedaluwarsa atau rusak) = stok unit akhir bulan lalu × persen penghapusan (0,2%; 3%; 1%; 0,1%).
Input: L3.OPS30.SELISIH_OPNAME_PCT (mengisi L2.E1.SUSUT_PCT), L3.OPS30.HAPUS_KADALUWARSA (mengisi L2.E1.HAPUS_PCT). Jangan mengisi L2.E1.SUSUT_PCT dan L2.E1.HAPUS_PCT.

**K-25 Rencana pembelian, susut trimming, dan stok unit.**
- Hari pengaman **tidak diisi langsung** = hari pengaman dasar + hari stok tambahan (hari stok tambahan hanya diisi untuk barang kering: 0, 3, 0; dan barang dagang lain: 2 setiap bulan).
- Target stok akhir (unit) = unit terjual produk **bulan berikut** (K-03) × (hari waktu tunggu + hari siklus pesan + hari pengaman) ÷ hari kalender **bulan itu**. Hari waktu tunggu, siklus, dan pengaman memakai isian bulan itu.
- Kebutuhan unit layak = unit terjual − unit retur layak + unit dihapus + unit susut + target stok akhir − stok akhir bulan lalu, **minimal nol**.
- Persen selisih terima **tidak diisi langsung** = persen rusak saat terima + persen kurang saat terima.
- Persen susut trimming dan kemas ulang per produk diisi di lapis khusus (barang segar 8%, barang berpendingin 2%; barang kering dan dagang lain kosong, nol).
- Faktor terima = (1 − persen selisih terima) × (1 − persen susut trimming).
- Unit dibeli = kebutuhan unit layak ÷ faktor terima. Tidak dibulatkan.
- Unit layak masuk stok = unit dibeli × faktor terima (sama dengan kebutuhan unit layak). Unit diklaim saat terima = unit dibeli × persen selisih terima (**hanya** selisih terima; unit yang hilang karena trimming tidak diklaim dan tidak punya beban sendiri, biayanya tetap melekat pada unit layak lewat biaya rata-rata K-28).
- Stok akhir (unit) = stok akhir bulan lalu + unit layak masuk stok − unit terjual + unit retur layak − unit susut − unit dihapus.

Input: L3.OPS30.LEAD_TIME_PRINSIPAL (mengisi L2.E1.LEAD_TIME), L3.OPS30.SIKLUS_PESAN_SKU (mengisi L2.E1.SIKLUS_PESAN), L3.OPS30.HARI_PENGAMAN_DASAR, L3.OPS30.HARI_STOK_TAMBAH (jumlahnya mengisi L2.E1.PENGAMAN), L3.OPS30.RUSAK_TERIMA_PCT, L3.OPS30.KURANG_TERIMA_PCT (jumlahnya mengisi L2.E1.SELISIH_TERIMA_PCT), L3.OPS30.TRIMMING_PCT (mengisi L2.E1.SUSUT_PROSES_PCT). Jangan mengisi L2.E1.LEAD_TIME, L2.E1.SIKLUS_PESAN, L2.E1.PENGAMAN, L2.E1.SELISIH_TERIMA_PCT, dan L2.E1.SUSUT_PROSES_PCT.
Saldo awal: stok unit per produk (L2.E1.STOK_UNIT di `saldo_awal.csv`).

**K-26 Harga perolehan dan nilai pembelian.**
- Harga beli per unit **tidak diisi langsung** = harga beli per kg × berat per unit (kg). Harga per kg barang kering dan barang segar diisi per bulan; lainnya satu harga.
- Harga perolehan per unit dibeli = harga beli per unit × (1 + skenario bahan) + ongkos masuk per unit (diisi langsung di engine: 300; 250; 350; 100) + biaya masuk lain per unit (kosong) + biaya proses per unit (kosong). Tidak diindeks inflasi. Contoh barang kering Januari: 11.000 × 1 + 300 = 11.300; barang segar Januari: 38.000 × 0,5 + 250 = 19.250.
- Nilai pembelian per produk = unit dibeli × (harga perolehan − biaya proses per unit) = unit dibeli × harga perolehan (biaya proses nol). Biaya proses dikapitalisasi = unit dibeli × biaya proses per unit = nol.

Nilai pembelian menambah persediaan (K-28). "Pembelian barang dagang" yang dipakai PPN masukan (K-81) dan utang usaha (K-91) adalah **nilai pembelian + biaya proses dikapitalisasi (nol)**, bruto sebelum klaim saat terima dan rabat.
Input: L3.OPS30.HARGA_PER_KG, L3.OPS30.KG_PER_UNIT (hasil kalinya mengisi L2.E1.HARGA_LOKAL; jangan mengisi L2.E1.HARGA_LOKAL), L2.E1.ONGKOS_MASUK.

**K-27 Pengurang nilai persediaan dari pemasok.** Tiga pos, per produk, semuanya mengurangi nilai persediaan pada bulan itu:
- Persen rabat per pemasok **tidak diisi langsung** = pencapaian target beli × tarif rabat atas pencapaian (pemasok utama 1,02 × 2% = 2,04%; pemasok pendukung 0,9 × 1% = 0,9%). Pencapaian di atas 1 tidak dipotong dan pencapaian di bawah 1 tetap memberi rabat.
- Rabat pembelian = nilai pembelian produk (K-26) × jumlah atas pemasok dari (porsi pembelian produk itu dari pemasok × persen rabat pemasok itu). Porsi pembelian: barang kering 80% utama dan 20% pendukung; barang segar 100% pendukung; barang berpendingin 100% utama; barang dagang lain 50% utama dan 50% pendukung.
- Klaim saat terima = unit diklaim saat terima (K-25) × (harga perolehan per unit (K-26) − biaya proses sendiri per unit). Biaya proses sendiri tidak ditagihkan ke pemasok, sama seperti pada nilai pembelian. Di masukan ini biaya proses per unit kosong (nol) untuk semua produk, jadi pengalinya sama dengan harga perolehan per unit.
- Kompensasi penurunan harga = stok unit akhir bulan lalu × kompensasi per unit stok. Di masukan ini hanya barang berpendingin di Februari (300 per unit).

Input: L3.OPS30.CAPAI_TARGET, L3.OPS30.TARIF_RABAT_TARGET (hasil kalinya mengisi L2.E1.RABAT_BELI_PCT; jangan mengisi L2.E1.RABAT_BELI_PCT), L2.E1.PORSI_PRINSIPAL, L2.E1.PP_UNIT.

**K-28 Persediaan: rata-rata tertimbang bulanan.** Per produk:
- Biaya rata-rata per unit = (saldo Rp akhir bulan lalu + nilai pembelian + biaya proses dikapitalisasi (nol) − klaim saat terima − rabat − kompensasi) ÷ (stok unit akhir bulan lalu + unit layak masuk stok). Bila pembagi nol, biaya rata-rata nol. Karena pembilang memuat nilai seluruh unit dibeli dikurangi hanya nilai unit yang diklaim, sedangkan pembagi hanya unit layak, biaya unit yang hilang karena trimming terserap ke biaya rata-rata unit layak.
- Beban pokok barang terjual = (unit terjual − unit retur, seluruh retur) × biaya rata-rata.
- Beban barang rusak dari retur = unit retur rusak × biaya rata-rata.
- Beban susut dan selisih persediaan = unit susut × biaya rata-rata.
- Penghapusan persediaan (kedaluwarsa) = unit dihapus × biaya rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian + biaya proses dikapitalisasi − klaim saat terima − rabat − kompensasi − beban pokok barang terjual − beban barang rusak dari retur − beban susut − penghapusan. Hasilnya sama dengan stok unit akhir × biaya rata-rata.

Biaya pusat distribusi dan layan (K-34) **tidak** dikapitalisasi ke persediaan. Saldo awal: saldo Rp per produk (L2.E1.SALDO_DAGANG) dan stok unit per produk (L2.E1.STOK_UNIT).

**K-28a Penyisihan penurunan nilai persediaan.**
- Saldo penyisihan per produk = saldo persediaan Rp akhir bulan itu (K-28) × porsi stok berisiko × persen selisih biaya terhadap nilai realisasi bersih. Keduanya diisi langsung di engine hanya untuk barang kering (1% dan 30%) dan barang dagang lain (3% dan 40%); produk lain nol.
- Beban penurunan nilai bulan itu = jumlah saldo penyisihan semua produk akhir bulan itu − jumlah saldo penyisihan akhir bulan lalu (boleh negatif = pemulihan; di masukan ini Januari dan Maret negatif, Februari positif). Beban ini masuk beban pokok penjualan (K-37) dan nonkas. Persediaan di neraca disajikan setelah dikurangi penyisihan (K-94).

Input: L2.E1.USANG_PCT, L2.E1.NRV_POTONG_PCT.
Saldo awal: L2.E1.PENYISIHAN_SALDO per produk.

**K-28b Insentif dan klaim barang rusak (pengurang beban pokok).**
- Insentif pemasok = unit terjual produk (K-10, sebelum retur) × insentif per unit (barang kering 150, barang berpendingin 300; lainnya nol).
- Klaim barang rusak = beban barang rusak dari retur (K-28) × porsi barang rusak yang dapat diklaim (diisi langsung di engine: barang kering 30%, berpendingin 50%, dagang lain 20%; barang segar nol).

Keduanya mengurangi beban pokok penjualan bulan itu (K-37) dan tidak mengubah nilai persediaan.
Input: L3.OPS30.INSENTIF_TARGET_UNIT (mengisi L2.E1.INSENTIF_UNIT; jangan mengisi L2.E1.INSENTIF_UNIT), L2.E1.KLAIM_RUSAK_PCT.

**K-28c Klaim terhitung per pemasok, klaim ditolak, piutang pemasok, dan uang muka pemasok.**
- Klaim terhitung per pemasok = jumlah atas produk dari [(klaim saat terima + klaim barang rusak + insentif + kompensasi penurunan harga) produk itu × porsi pembelian produk itu dari pemasok] + [jumlah atas produk dari (nilai pembelian × porsi pembelian dari pemasok)] × persen rabat pemasok (K-27). Bagian kedua sama dengan rabat pembelian yang jatuh ke pemasok itu.
- Klaim ditolak = klaim terhitung × persen klaim ditolak pemasok itu (3% utama, 8% pendukung). Jumlahnya **menambah** beban pokok penjualan (K-37); rabat, insentif, dan klaim yang sudah dicatat tidak dikoreksi.
- Saldo piutang klaim pemasok = (klaim terhitung − klaim ditolak) × hari tagih klaim ÷ hari kalender (30 hari utama, 45 hari pendukung). Saldo ini dihitung ulang setiap bulan; sisanya dianggap diterima atau dipotong tunai bulan itu.
- Uang muka kepada pemasok (engine) diisi langsung sebagai **saldo akhir bulan** (pemasok utama 60, 80, 50 juta; pendukung kosong, nol); perubahannya arus kas operasi.

Piutang pemasok dan uang muka pemasok engine adalah "aset operasi lain engine" (K-95). Uang muka pemasok lapis umum (K-93) adalah pos lain.
Input: L2.E1.TOLAK_PCT, L2.E1.HARI_TAGIH_KLAIM, L2.E1.UM_PRINSIPAL.
Saldo awal: L2.E1.PIUTANG_PRINSIPAL dan L2.E1.UM_PRINSIPAL per pemasok.

**K-28d Pembiayaan persediaan.** Saldo utang pembiayaan persediaan akhir bulan = jumlah atas produk dari (saldo persediaan Rp akhir bulan itu, K-28, **sebelum** penyisihan × porsi dibiayai); di masukan ini hanya barang kering 30%. Bunga bulan itu = saldo utang pembiayaan **akhir bulan lalu** × suku bunga tahunan (10%) ÷ 12. Bunga disajikan di beban keuangan (K-100) dan dibayar tunai; perubahan saldo utang pembiayaan adalah liabilitas modal kerja (K-96), bukan arus pendanaan.
Input: L2.E1.PORSI_DIBIAYAI, L2.E1.BUNGA_STOK_PCT.
Saldo awal: L2.E1.SALDO_PEMBIAYAAN (264,42 juta).

---

## E. Upah layan langsung, biaya pusat distribusi dan toko, dan beban pokok

**K-29 Pool biaya gudang dan toko.** Sepuluh pool, dengan sifat dan basis alokasi. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti pusat distribusi.

| No | Pool | Isi | Basis alokasi |
|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × porsi biaya bersama | jam orang |
| 2 | Staf gudang dan toko | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama | jam orang |
| 3 | Penyusutan | Penyusutan aset tetap **dan** aset hak guna bertujuan PABRIK × porsi biaya bersama | jam alat |
| 4 | Listrik | Bagian dasar: listrik toko dan pusat distribusi (K-18) × indeks inflasi × (1 + skenario energi) | jam alat |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | jam alat |
| 6 | Pemeliharaan alat | Bagian dasar: dasar × indeks inflasi | jam alat |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | luas per produk |
| 8 | Keamanan dan kebersihan | Dasar × indeks inflasi | luas per produk |
| 9 | Mutu dan opname | Dasar × indeks inflasi | unit terjual per produk (K-10) |
| 10 | Asuransi persediaan | Dasar × indeks inflasi | luas per produk |

Porsi biaya bersama engine = 1 (paket satu engine; isian ini **wajib 1**, kosong berarti nol). Di masukan ini pool penyusutan hanya berisi penyusutan rak dan alat angkut gudang; sewa toko baru dan perlengkapan toko baru bertujuan JUAL.
Input: L2.E1.POOL_AIR_DASAR, L2.E1.POOL_PEML_ALAT_DASAR, L2.E1.POOL_PEML_BANG_DASAR, L2.E1.POOL_KEAMANAN_DASAR, L2.E1.POOL_MUTU_DASAR, L2.E1.POOL_ASURANSI_STOK_DASAR, L2.E1.LUAS_PRODUK, L2.E1.PORSI_BERSAMA; bagian dasar pool listrik dari K-18.

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per **jam alat**, pada harga Desember 2026 (di masukan ini ketiganya diisi: 2.500, 400, dan 1.500 per jam alat). Bagian mengikuti kegiatan pool itu = tarif × jumlah jam alat semua produk bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool gudang tunai (pool 4–10), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan ketiga pool dibebankan **langsung** ke produk menurut porsi jam alat produk terhadap jumlah jam alat semua produk, tanpa faktor serap. Bila jumlah jam alat nol, bagian ini nol. Ia menambah biaya gudang per produk (K-32 butir 5).

Input: L2.E1.POOL_LISTRIK_TARIF, L2.E1.POOL_AIR_TARIF, L2.E1.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap. Di masukan ini porsi variabel diisi untuk SDM tidak langsung (20%), listrik (30%), air dan utilitas (50%), dan pemeliharaan alat (40%).
Input: L2.E1.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur.** Utilisasi acuan = yang lebih tinggi antara utilisasi penentu aktivitas (K-22) dan utilisasi ruang (K-23). Faktor serap = yang lebih kecil antara 1 dan (utilisasi acuan ÷ utilisasi kapasitas normal, 0,85). Bagian tetap yang diserap produk = bagian tetap tiap pool × faktor serap. Beban kapasitas menganggur = jumlah bagian tetap semua pool − jumlah yang diserap, **ditambah** (variabel + tetap terserap) pool yang jumlah basisnya atas semua produk nol (tidak terjadi di masukan ini). Disajikan di beban pokok penjualan bulan itu. Di masukan ini hasil bagi di Januari dan Februari di atas 1 sehingga dibatasi menjadi 1 (beban menganggur nol); di Maret faktor serap sekitar 0,948. Karena listrik toko masuk pool listrik, bagian tetap listrik toko ikut menjadi beban menganggur di Maret.
Input: L2.E1.KAP_NORMAL.

**K-32 Urutan dan cara alokasi biaya gudang.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk (jam orang per produk, jam alat per produk, luas per produk, atau unit terjual per produk; lihat tabel K-29). Pool yang jumlah basisnya nol tidak dialokasikan (masuk K-31).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a). Hasilnya **biaya gudang per produk**.

Tidak ada alokasi bertahap antarpool. Jam orang per produk sudah memuat jam awak aktivitas `muat dan kirim` (K-15b, K-22).

**K-33 Upah layan langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan borongan, THR, bonus, BPJS) × porsi biaya bersama (= 1) dialokasikan ke produk menurut porsi jam orang produk (semua aktivitas, K-22) terhadap jumlah jam orang semua produk. Tidak terkena faktor serap.
Upah harian dan borongan sendiri dihitung di K-52 dari basis upah tiap aktivitas.
Input: L2.E1.BASIS_UPAH, L2.E1.TARIF_BORONG, L1.9.TARIF_JAM_HARIAN.

**K-34 Biaya gudang dan layan.** Per produk = upah layan langsung (K-33) + biaya gudang per produk (K-32). Seluruhnya dibebankan ke beban pokok penjualan **bulan itu**; tidak ada bagian yang masuk persediaan.

**K-36 Varians biaya gudang.** Pada bulan BP varians nol.
Input: L2.E1.GL_LISTRIK, L2.E1.GL_AIR, L2.E1.GL_PEML_ALAT, L2.E1.GL_PEML_BANG, L2.E1.GL_KEAMANAN, L2.E1.GL_MUTU, L2.E1.GL_ASURANSI_STOK (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah atas semua produk dari beban pokok barang terjual (K-28)
- \+ biaya gudang dan layan semua produk (K-34)
- \+ beban kapasitas menganggur (K-31)
- \+ beban barang rusak dari retur, beban susut dan selisih persediaan, dan penghapusan persediaan (K-28)
- \+ beban penurunan nilai persediaan (K-28a; boleh negatif)
- \+ klaim ditolak semua pemasok (K-28c)
- − insentif pemasok dan klaim barang rusak semua produk (K-28b)
- \+ beban pokok jasa pendukung (nol, K-17) + varians (nol, K-36).

Klaim saat terima, rabat, kompensasi penurunan harga, dan susut trimming **tidak** muncul sendiri di beban pokok; pengaruhnya lewat biaya rata-rata (K-28). Biaya pengiriman, biaya saluran, dan selisih kas ada di beban penjualan, bukan beban pokok. Bunga pembiayaan persediaan ada di beban keuangan.

---

## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Volume jual (unit dikirim, sebelum retur) per kanal × ongkos kirim per unit kanal itu. Di OPS-30 pos ini **kosong (nol)**: biaya pengiriman ke toko dihitung engine (K-15a), dan mengisi keduanya berarti menghitung ganda.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi lapis umum.** Pendapatan neto kanal × persen komisi kanal itu, dibayar tunai tanpa PPN. Di OPS-30 pos ini **kosong (nol)**: biaya kartu dan dompet digital dihitung engine sebagai biaya saluran (K-15).
Input: L1.8.KOMISI_PCT (kosong).

**K-42 Promosi.** Dasar promosi × indeks inflasi (dasar 30 juta per bulan). Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan, tidak diindeks. Di OPS-30 **kosong (nol)** untuk semua kanal.
Input: L1.8.LISTING (kosong).

**K-44† Isi beban penjualan.** Pengiriman lapis umum (nol) + komisi lapis umum (nol) + promosi + listing (nol) + biaya SDM kelompok JUAL (termasuk karyawan toko, K-18) + penyusutan aset tetap dan aset hak guna bertujuan JUAL (di masukan ini kendaraan operasional lama di Januari dan Februari, perlengkapan toko baru mulai Februari, dan aset hak guna toko baru mulai Februari) + beban kerugian piutang (nol, K-90) + beban penjualan engine. Beban penjualan engine = jumlah atas kanal dari (biaya pengiriman K-15a + biaya saluran K-15 + selisih kas kasir K-15) + beban garansi (nol, K-17). **Seluruh** beban penjualan engine, termasuk biaya saluran dan selisih kas, kena PPN masukan dan masuk utang lain-lain (K-81, K-92). Listrik toko **tidak** ada di beban penjualan; ia masuk pool listrik (K-18, K-29).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini hanya lima yang diisi (sewa kantor 12 juta, telepon dan internet 2 juta, ATK 1,5 juta, jasa profesional 10 juta, TI 4 juta per bulan) untuk satu departemen. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (kosong, nol). Bila diisi: dibayar tunai di bulan yang sama dan tidak kena PPN.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (operator pusat distribusi dan awak muat), TIDAK_LANGSUNG, STAF_PABRIK (staf pusat distribusi dan toko), JUAL (tenaga penjualan kantor pusat dan karyawan toko), UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus. Jumlah khusus hanya kelompok JUAL = jumlah karyawan toko (K-18: 76 orang di Januari, 82 di Februari dan Maret), jadi kelompok JUAL = 5 + 76 = 81 orang di Januari dan 5 + 82 = 87 orang di Februari dan Maret. Kelompok lain tanpa jumlah khusus (LANGSUNG 10, TIDAK_LANGSUNG 3, STAF_PABRIK 4, UMUM 7). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kelompok selain JUAL kosong), L1.9.KELOMPOK.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (diisi untuk LANGSUNG 10% dan TIDAK_LANGSUNG 5%). Karyawan toko memakai gaji pokok dan tunjangan kelompok JUAL.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jumlah jam orang semua aktivitas berbasis JAM (K-22) × tarif jam harian + jumlah atas aktivitas berbasis BORONG dari (unit ditangani semua produk di aktivitas itu, K-21 × tarif borongan aktivitas itu)) × indeks upah × (1 + skenario upah). Di masukan ini `terima` berbasis BORONG (60 per unit ditangani), `simpan` BULANAN, dan `ambil dan kemas`, `muat dan kirim`, `retur` berbasis JAM (tarif jam 18.000). Jam orang `muat dan kirim` adalah unit ditangani × jam awak per unit ditangani (K-15b), yaitu seluruh jam awak semua trip armada sendiri. Aktivitas berbasis BULANAN tidak menimbulkan upah harian. Engine ini tidak punya biaya shift tambahan (K-22a).
Input: L2.E1.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E1.TARIF_BORONG.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus (di masukan: 12, jadi utang bonus naik sepanjang horizon).
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (JHT, JKK, JKM). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model). Di masukan ini batas JP (10 juta) mengikat untuk kelompok UMUM; batas Kesehatan (12 juta) tidak mengikat.
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu, hanya LANGSUNG) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan (hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah layan langsung per produk (K-33), lalu ke beban pokok penjualan bulan itu;
- TIDAK_LANGSUNG ke pool 1 (K-29);
- STAF_PABRIK ke pool 2 (K-29);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini perlengkapan toko baru (tujuan JUAL, umur 60 bulan, nilai sisa 30 juta) dibelanjakan Januari (100 juta) dan Februari (250 juta) dan siap pakai Februari.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (rak dan alat angkut gudang) ke pool penyusutan (pool 3, K-29), lalu ke beban pokok lewat biaya gudang per produk atau beban kapasitas menganggur; tidak ada bagian yang masuk persediaan;
- JUAL (perlengkapan toko baru, kendaraan operasional lama) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan operasional lama dilepas Maret dengan hasil 150 juta.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini sewa toko baru (tujuan **JUAL**) mulai Februari, 15 juta per bulan untuk 24 bulan, diskonto 12% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62. Karena bertujuan JUAL, penyusutannya masuk beban penjualan.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak (di masukan ini sisa masa kosong: 6 juta ÷ 12 = 0,5 juta per bulan), dan berhenti saat saldo pembuka habis. Pembayaran Januari 12 juta bermasa 12 bulan menambah 1 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + pool gudang tunai, yaitu pool 4–10 termasuk listrik toko dan bagian bertarif K-29a) bulan itu × hari akrual ÷ hari kalender. Beban penjualan engine, promosi, listing, dan pembelian barang dagang tidak masuk dasar akrual. Akrual tanpa PPN. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas). Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu; Januari masih berbunga atas saldo pembuka 100 juta). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Di masukan ini kas jauh di atas kas minimum (400 juta) setiap bulan: saldo revolver pembuka 100 juta dilunasi penuh di Januari, tidak ada penarikan, dan kas akhir = kas sebelum revolver (dikurangi pelunasan di Januari).
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (K-14: setelah potongan, promo, dan retur) × porsi kena PPN kanal itu, ditambah pendapatan jasa pendukung (nol, K-17). PPN keluaran = dasar × tarif PPN. Di masukan ini porsi kena PPN 0,8 (minimarket), 0,75 (swalayan), 0,3 (gerai segar), karena barang segar dan bahan pokok sebagian tidak kena PPN. Biaya saluran tidak mengubah dasar ini.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian barang dagang + dasar pembelian non-bahan + belanja modal.
- Pembelian barang dagang = jumlah atas produk dari (nilai pembelian + biaya proses dikapitalisasi, nol) (K-26), bruto sebelum klaim saat terima, rabat, dan kompensasi.
- Dasar pembelian non-bahan = 14 pos beban umum tunai + pool gudang tunai (pool 4–10, bagian dasar termasuk listrik toko, dan bagian bertarif K-29a) + pengiriman lapis umum (nol) + promosi + listing (nol) + seluruh beban penjualan engine (K-44: biaya pengiriman, biaya saluran, selisih kas kasir).

PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (0,7). Satu porsi berlaku untuk semua jenis pembelian.
Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi lapis umum, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, uang muka pemasok, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldo positif di ketiga bulan.

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan (PPh 25: 25 juta per bulan). Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer (10, 12, 9 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-30 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu (K-14) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender (DSO 1 minimarket, 2 swalayan, 1 gerai segar: penjualan kartu dan dompet digital yang belum cair). Piutang termasuk PPN dan tidak dikurangi biaya saluran. Persen cadangan kosong di ketiga kanal, jadi cadangan dan beban kerugian piutang nol. Penghapusan piutang tidak dimodelkan. Porsi penjualan tunai (lapis khusus) tidak mengubah piutang.
Input: L1.14.DSO, L1.14.CKPN_PCT (kosong).

**K-91† Utang usaha (pemasok).** Saldo = pembelian barang dagang bulan itu (K-81: nilai pembelian + biaya proses dikapitalisasi, nol) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan (21) ÷ hari kalender. Tidak dikurangi rabat, klaim, atau uang muka pemasok.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pelanggan (per kanal; di masukan hanya swalayan: 25, 30, 20 juta) dan uang muka pemasok lapis umum (12, 12, 8 juta) diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model. Uang muka pemasok engine ada di K-28c, bukan di sini.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = jumlah saldo persediaan semua produk (K-28) dikurangi jumlah saldo penyisihan penurunan nilai (K-28a). Tidak ada bahan dan barang dalam proses terpisah; persediaan toko tidak dipisah dari persediaan pusat distribusi.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang (nol) + persediaan (K-94) + aset operasi lain engine (piutang klaim pemasok + uang muka pemasok engine, K-28c) + piutang talangan (nol) + uang muka pemasok lapis umum + biaya dibayar di muka + PPh final dibayar di muka (nol). Saldo PPN lebih bayar dan PPh badan lebih bayar **tidak** masuk sini (tetap bertanda di K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo bertanda, K-84) + saldo PPN (saldo bertanda, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (utang pembiayaan persediaan, K-28d).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, dikurangi beban provisi
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman (berjangka dan revolver) + bunga sewa + bunga pembiayaan persediaan (K-28d) − pendapatan bunga − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101 Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna, yaitu **seluruh** penyusutan yang terjadi bulan itu. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (bertanda, K-85).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa.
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

  Karena itu bunga, pajak, PPN atas pembelian (termasuk atas belanja modal), uang muka pemasok, perubahan utang pembiayaan persediaan, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen (dividen 200 juta di Maret).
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

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Satuan `unit` berarti unit kemasan siap jual.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E1.VOL_JUAL_BP | Volume jual per produk × kanal (K-10) = toko × struk per hari × hari buka × unit per struk × pemenuhan × (1 + skenario volume); **sebelum** retur; **tidak** termasuk permintaan yang hilang karena rak kosong, fill rate, atau planogram. |
| L2.E1.PDPT_KOTOR | Volume jual × harga daftar × (1 + skenario harga) (K-10); **sebelum** potongan, promo, dan retur, tanpa PPN. |
| L2.E1.PROMO | Promo rak = (pendapatan kotor − potongan) × persen promo rak (K-12); **tidak** termasuk diskon anggota, retur, dan insentif pemasok. |
| L2.E1.RETUR | Nilai retur = (kotor − potongan − promo) × tingkat retur isian engine (K-13); **termasuk** retur layak dan rusak; **bukan** nilai biaya barang retur. |
| L2.E1.PDPT_NETO | Kotor − potongan − promo − retur per produk × kanal (K-14); **tidak** dikurangi biaya saluran dan selisih kas, tanpa PPN. |
| L2.E1.BIAYA_SALURAN | Biaya kartu dan dompet digital per kanal = pendapatan neto kanal × persen komisi saluran (K-15); **tidak** termasuk selisih kas kasir dan komisi lapis umum (nol). |
| L2.E1.TRIP | Trip armada sendiri per kanal (K-15a) = yang lebih besar dari hitungan titik antar dan hitungan kapasitas muat, keduanya × porsi armada sendiri; pecahan, tidak dibulatkan; **tidak** termasuk angkutan pihak ketiga. |
| L2.E1.BIAYA_KIRIM | Biaya pengiriman ke toko per kanal (K-15a) = BBM + perawatan + tol + jasa angkut pihak ketiga; **tidak** termasuk upah awak (lewat upah harian K-52), biaya saluran, dan selisih kas. |
| L2.E1.UNIT_AKTIVITAS | Unit ditangani per produk × aktivitas (K-21) = unit dibeli × bobot masuk + unit terjual × bobot keluar + unit retur × bobot retur; arus masuk memakai unit **dibeli** (sebelum selisih terima dan trimming), bukan unit layak. |
| L2.E1.JAM_ORANG | Jam orang per aktivitas (K-22) = jumlah atas produk dari unit ditangani × jam orang per unit; untuk `muat dan kirim` jam per unit = jam awak per unit ditangani (K-15b), sehingga jumlahnya = jumlah (trip × jam awak per trip); **tidak** termasuk jam alat. |
| L2.E1.UTILISASI | Utilisasi per aktivitas (K-22) = yang terbesar dari rasio jam alat, rasio unit ditangani terhadap kapasitas, dan rasio jam orang; **tidak** dibatasi 1. |
| L2.E1.UTIL_RUANG | Utilisasi ruang (K-23) = jumlah stok unit **akhir** × ruang rak per unit ÷ ruang jual seluruh toko (K-18); **bukan** stok awal dan **bukan** utilisasi aktivitas. |
| L2.E1.STOK_TARGET | Target stok akhir per produk (K-25) = unit terjual bulan **berikut** × hari (tunggu + siklus + pengaman dasar + stok tambahan) ÷ hari kalender bulan itu; Maret memakai penjualan Maret. |
| L2.E1.FAKTOR_TERIMA | Faktor terima per produk (K-25) = (1 − selisih terima) × (1 − susut trimming); **termasuk** trimming, berbeda dengan persen unit diklaim yang hanya selisih terima. |
| L2.E1.BELI_UNIT | Unit dibeli per produk (K-25) = kebutuhan unit layak ÷ faktor terima; **termasuk** unit yang nanti diklaim dan unit yang hilang karena trimming; tidak dibulatkan. |
| L2.E1.STOK_UNIT | Stok akhir unit per produk (K-25) = stok lalu + unit layak masuk − unit terjual + retur layak − susut − dihapus; **tidak** termasuk retur rusak, unit diklaim, dan unit hilang karena trimming. |
| L2.E1.HARGA_BELI | Harga perolehan per unit dibeli (K-26) = harga per kg × kg per unit × (1 + skenario bahan) + ongkos masuk; **sebelum** rabat dan tanpa PPN. |
| L2.E1.RABAT_BELI_RP | Rabat pembelian per produk (K-27) = nilai pembelian × jumlah (porsi pemasok × pencapaian × tarif rabat); **tidak** termasuk insentif per unit terjual. |
| L2.E1.KLAIM_TERIMA_RP | Klaim saat terima per produk (K-27) = unit dibeli × (rusak + kurang terima) × (harga perolehan − biaya proses sendiri per unit, nol di masukan ini); **tidak** termasuk susut trimming dan klaim barang rusak dari retur. |
| L2.E1.HPP_UNIT | Biaya rata-rata per unit (K-28) = (saldo lalu + pembelian − klaim terima − rabat − kompensasi) ÷ (stok lalu + unit layak); **tidak** termasuk biaya gudang, layan, dan pengiriman. |
| L2.E1.HPP_BARANG | Beban pokok barang terjual per produk (K-28) = (unit terjual − unit retur seluruhnya) × biaya rata-rata; **tidak** termasuk retur rusak, susut, penghapusan, biaya layan, dan pengurang insentif. |
| L2.E1.SALDO_DAGANG | Saldo persediaan Rp akhir per produk (K-28), **sebelum** penyisihan. |
| L2.E1.PENYISIHAN_SALDO | Saldo penyisihan per produk (K-28a) = saldo persediaan × porsi stok berisiko × persen NRV; **saldo**, bukan beban bulan itu. |
| L2.E1.INSENTIF_RP | Insentif pemasok per produk (K-28b) = unit terjual (sebelum retur) × insentif per unit; **tidak** termasuk rabat pembelian. |
| L2.E1.KLAIM_TERHITUNG | Klaim terhitung per pemasok (K-28c) = (klaim terima + klaim barang + insentif + kompensasi) × porsi pemasok + rabat yang jatuh ke pemasok; **sebelum** dikurangi klaim ditolak. |
| L2.E1.PIUTANG_PRINSIPAL | Saldo piutang klaim per pemasok (K-28c) = (klaim terhitung − ditolak) × hari tagih ÷ hari kalender; **saldo**, bukan arus; **tidak** termasuk uang muka pemasok. |
| L2.E1.UPAH_VARIABEL | Upah harian dan borongan (K-52) = (jam orang aktivitas JAM, termasuk jam awak `muat dan kirim`, × tarif jam + unit ditangani `terima` × tarif borongan) × indeks upah; **tidak** termasuk gaji bulanan LANGSUNG, THR, bonus, BPJS, dan gaji karyawan toko; engine tanpa biaya shift. |
| L2.E1.FAKTOR_SERAP | Faktor serap (K-31) = min(1; max(utilisasi penentu, utilisasi ruang) ÷ kapasitas normal). |
| L2.E1.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap pool dasar (termasuk listrik toko) yang tidak terserap (+ pool tanpa basis); **tidak** termasuk bagian mengikuti kegiatan. |
| L2.E1.OVH_PRODUK | Biaya gudang per produk (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk upah layan langsung dan beban menganggur. |
| L2.E1.BIAYA_LAYAN | Biaya gudang dan layan per produk (K-34) = upah layan langsung + biaya gudang; seluruhnya beban pokok bulan itu, **tidak** masuk persediaan dan **tidak** termasuk biaya pengiriman. |
| L2.E1.SALDO_PEMBIAYAAN | Saldo utang pembiayaan persediaan (K-28d) = jumlah saldo persediaan Rp **sebelum** penyisihan × porsi dibiayai; **saldo**, bukan bunga. |
| L3.OPS30.PESANAN_DARI_STRUK | Permintaan per produk × kanal (K-10) = jumlah toko × struk per hari × hari buka × unit per struk; **sebelum** pemenuhan dan skenario volume. |
| L3.OPS30.PEMENUHAN_TOKO | Tingkat pemenuhan per produk × kanal (K-10) = fill rate pusat distribusi × (1 − rak kosong) × kepatuhan planogram; **bukan** porsi retur. |
| L3.OPS30.HARGA_BELI_KG | Harga beli per unit (K-26) = harga per kg × kg per unit; **tidak** termasuk ongkos masuk dan skenario bahan. |
| L3.OPS30.HC_TOKO_TOTAL | Jumlah karyawan toko (K-18) = jumlah atas kanal dari jumlah toko × karyawan per toko; **tidak** termasuk 5 orang jumlah dasar kelompok JUAL. |
| L3.OPS30.LISTRIK_TOKO_TOTAL | Listrik toko dan pusat distribusi (K-18) = jumlah (toko × listrik per toko) + listrik pusat distribusi, nominal harga Desember 2026; **sebelum** indeks inflasi dan **tidak** termasuk bagian bertarif per jam alat. |
| L3.OPS30.RUANG_JUAL_TOTAL | Ruang jual seluruh toko (K-18) = jumlah (toko × luas area jual per toko); dipakai sebagai kapasitas ruang (K-23); **bukan** ruang terpakai. |
| L3.OPS30.JAM_AWAK_UNIT | Jam awak per unit ditangani muat dan kirim (K-15b) = jumlah (trip × jam per trip) ÷ jumlah unit ditangani aktivitas `muat dan kirim` semua produk (K-21, sudah berbobot), **bukan** ÷ unit terkirim; **termasuk** unit kanal yang dikirim pihak ketiga di pembagi. |
| L3.OPS30.RABAT_PCT | Persen rabat per pemasok (K-27) = pencapaian target × tarif rabat; pencapaian di atas 1 **tidak** dipotong. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya gudang dicatat di akun SDM, penyusutan, dan pool. Biaya layan yang dibebankan ke beban pokok laporan **tidak** punya akun sendiri, jadi biaya itu tidak tercatat dua kali; klaim saat terima, rabat, kompensasi penurunan harga, dan susut trimming tidak punya akun laba rugi (masuk akun persediaan). Satu-satunya yang tercatat dua kali adalah beban kapasitas menganggur: akun IDLE mencatat ulang biaya tetap yang sudah ada di akun menurut sifat, tanpa akun lawan (akun reklasifikasi). Hubungan kontrol di tiap akhir bulan: jumlah semua akun neraca = nol; jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari (K-100) + saldo akun IDLE. Paket ini satu engine; tidak ada eliminasi.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| PENJ_DAGANG | pendapatan kotor semua produk dan kanal (K-10); kredit |
| POTONGAN, PROMO_RAFAKSI, RETUR | K-11, K-12, K-13; debit |
| BIAYA_SALURAN | K-15 (biaya kartu dan dompet digital) |
| JUAL_KHUSUS | selisih kas kasir semua kanal (K-15) |
| KIRIM_BBM, KIRIM_PERAWATAN, KIRIM_TOL, KIRIM_JASA | butir 4, 5, 6, 7 K-15a, jumlah kanal |
| BEBAN_GARANSI | nol |
| GDG_LISTRIK | pool 4: bagian dasar (listrik toko dan pusat distribusi, K-18, diindeks) + bagian mengikuti kegiatan (K-29a) |
| GDG_AIR, GDG_PEML_ALAT | pool 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29a) |
| GDG_PEML_BANG, GDG_KEAMANAN, GDG_MUTU, GDG_ASURANSI | pool 7 sampai 10 |
| IDLE | beban kapasitas menganggur (K-31); debit; akun reklasifikasi tanpa akun lawan |
| HPP | beban pokok barang terjual semua produk (K-28), tanpa biaya layan |
| RUSAK_RETUR, SUSUT_SELISIH, AFKIR | K-28 |
| BEBAN_NRV | beban (pemulihan) penurunan nilai (K-28a); bisa kredit |
| BEBAN_KLAIM_TOLAK | klaim ditolak semua pemasok (K-28c); debit |
| PENGURANG_PRINSIPAL | insentif + klaim barang rusak semua produk (K-28b); kredit |
| BEBAN_BUNGA_STOK | bunga pembiayaan persediaan (K-28d) |
| VARIANS_GUDANG, PDPT_JASA, HPP_JASA | nol |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | kelima kelompok (K-51 sampai K-55), termasuk karyawan toko |
| UPAH_HARIAN | upah harian dan borongan LANGSUNG (K-52) |
| IMBALAN | K-57 |
| KIRIM, KOMISI, LISTING, CKPN_BEBAN | nol (K-40, K-41, K-43, K-90) |
| PROMOSI | K-42 |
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
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit); UM_PRINSIPAL dan PIUTANG_PRINSIPAL dari K-28c, UTANG_PEMBIAYAAN dari K-28d, UM_JUAL dan UM_BELI dari K-93 |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** titik pesan ulang, hari stok, harga neto dan margin per unit, biaya kirim per unit, muatan rencana per trip (titik antar per rute × unit per titik antar), penjualan hilang per produk (permintaan − volume terpenuhi, dikali harga jual, dijumlah atas kanal), komitmen pembelian terbuka, bagian variabel beban pokok, upah dan overhead variabel per produk, biaya layan per unit, kontribusi per unit, semua cek kapasitas (unit, jam alat, jam orang, ruang), cek pemenuhan, cek muatan, cek mutasi persediaan, cek klaim, dan cek alokasi.

**Memo lapis khusus:** traffic (jumlah struk) per kanal; nilai per struk dan penjualan per toko (pendapatan neto kanal ÷ struk, ÷ toko); porsi pendapatan per kanal; penjualan rata-rata per hari dan hari stok; usulan unit beli; titik pesan ulang; komitmen pembelian; rabat per unit dibeli dan harga beli neto; nilai unit masuk persediaan (unit layak × harga perolehan); susut dan rusak per unit terjual; nilai susut, rusak, dan penghapusan; yield repack (1 − susut trimming); harga jual neto per unit; margin kotor per unit; front margin (harga neto − harga perolehan) dan back margin (rabat + insentif ÷ pendapatan neto); gross margin (pendapatan neto − beban pokok barang ÷ pendapatan neto); ukuran drop (= unit per titik antar isian engine); utilisasi muatan; biaya kirim per titik antar dan per unit; jumlah biaya pengiriman; pendapatan pemasok, piutang rabat, dan nilai klaim; siklus kas per kanal; pendapatan neto, beban pokok barang, utang pemasok, dan penyusutan aset hak guna toko (penjumlah ulang); penjualan hilang lapis khusus = jumlah penjualan hilang keempat produk (angka per produk dari memo engine, yang sudah dijumlah atas kanal; tidak dikali jumlah kanal); biaya toko per kanal (seluruh biaya SDM kelompok JUAL, termasuk 5 orang jumlah dasar, dibagi menurut porsi karyawan toko kanal itu, + listrik toko kanal itu + selisih kas kanal itu; listrik pusat distribusi tidak termasuk), biaya per toko, biaya pusat distribusi dan angkut per toko (biaya layan semua produk + biaya pengiriman semua kanal, ÷ jumlah toko seluruh kanal), dan kontribusi per toko (margin kotor per unit × volume jual kanal − biaya toko, ÷ jumlah toko kanal, − biaya pusat distribusi per toko). Porsi penjualan tunai hanya dipakai cek setoran.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai (cek lapis khusus tidak dijaga status bulan, jadi nilainya tidak nol di bulan BP; abaikan): stok opname, tutup kasir harian, setoran bank, saldo persediaan menurut buku besar, tujuh pembanding biaya gudang di K-36.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.OPS30.STOK_OPNAME, L3.OPS30.TUTUP_KASIR, L3.OPS30.SETORAN_BANK, L2.E1.STOK_AKTUAL_GL. Input memo: L3.OPS30.PORSI_TUNAI (hanya cek setoran).

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E1` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| produk `p` | E1 | `barang kering`, `barang segar`, `barang berpendingin`, `barang dagang lain` | K-10, K-25; dibeli per kg, dijual per unit |
| kanal `c` | E1 | `minimarket`, `swalayan`, `gerai segar` | format toko; K-10, K-15a, K-18 |
| prinsipal `r` | E1 | `pemasok utama`, `pemasok pendukung` | K-27, K-28c |
| aktivitas `s` | E1 | `terima`, `simpan`, `ambil dan kemas`, `muat dan kirim`, `retur`; atribut `L2.E1.BASIS_UPAH` = `BORONG`, `BULANAN`, `JAM`, `JAM`, `JAM` | K-20 sampai K-22, K-52; nama `muat dan kirim` **wajib persis** (jam awak K-15b masuk ke aktivitas bernama itu) |
| lini jasa `v` | E1 | `jasa pendukung` (tanpa isian) | K-17 |
| pool `g` | E1 | `SDM tidak langsung`, `staf gudang dan toko`, `penyusutan`, `listrik`, `air dan utilitas`, `pemeliharaan alat`, `pemeliharaan bangunan`, `keamanan dan kebersihan`, `mutu dan opname`, `asuransi persediaan` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis (karyawan toko masuk `JUAL`) |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `rak dan alat angkut gudang` (`PABRIK`), `perlengkapan toko baru` (`JUAL`; belanja Jan dan Feb, siap Feb), `kendaraan operasional lama` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `toko baru`, atribut `L1.12.TUJUAN_SEWA=JUAL` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E1.PRODUK, L2.E1.KANAL, L2.E1.PRINSIPAL, L2.E1.AKTIVITAS, L2.E1.LAYANAN, L2.E1.POOL (lewat `anggota.csv` lingkup E1); L3.OPS30.PRODUK, L3.OPS30.KANAL, L3.OPS30.PRINSIPAL, L3.OPS30.AKTIVITAS (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Rumus merujuk nama anggota aktivitas `muat dan kirim` (K-15b) dan kelompok `JUAL` (K-18) secara langsung; nama produk, kanal, dan pemasok tidak dirujuk. Yang juga wajib persis adalah nilai atribut basis upah (`JAM`, `BORONG`, `BULANAN`), nama kelompok `k`, tujuan `u`, dan jenis fasilitas.
- Urutan pool menentukan basis alokasi (K-29).
- Isian teks lain: status `BP`; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini **tidak ada** pembagi dijaga yang bernilai nol. Angka nol yang muncul bukan karena pembagi: jasa angkut minimarket dan swalayan nol karena porsi armada sendiri 1, rasio jam alat aktivitas `retur` nol karena jam alat per unitnya kosong, promo dan retur nol di pasangan tanpa persen, susut trimming nol untuk barang kering dan dagang lain, penyisihan nol untuk barang segar dan berpendingin.

Jaga yang ada (semuanya tidak nol pada masukan ini): unit per titik antar, titik antar per rute, dan kapasitas muat (K-15a), jumlah unit ditangani `muat dan kirim` (jam awak, K-15b), jam tersedia, kapasitas unit, dan jam orang tersedia tiap aktivitas (K-22), kapasitas ruang (K-23), jumlah jam alat (K-29a), jumlah basis tiap pool (K-32), stok lalu + unit layak tiap produk (K-28); di memo lapis khusus: traffic, jumlah toko, jumlah karyawan toko, unit terjual, dan pendapatan neto.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol: faktor terima tiap produk (K-25); kapasitas normal (K-31); jumlah jam orang semua produk (K-33); hari kalender; umur aset dan masa sewa (K-62, K-64).
