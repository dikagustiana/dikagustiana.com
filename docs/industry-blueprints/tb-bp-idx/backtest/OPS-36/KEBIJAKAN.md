# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-36 (distributor perangkat TI dua tingkat: impor dalam USD dari dua prinsipal, satu gudang pusat, jual ke reseller, proyek special bid, dan system integrator)

Paket: lapis 1 umum, engine E1 (perdagangan dan distribusi: beli, simpan, layani, jual barang), lapis khusus OPS-36 (harga daftar dan diskon, pemenuhan dan pesanan tertahan kredit, RMA dan layak jual, garansi, rute armada dan jam awak, harga USD dengan bea dan angkut impor, stok pengaman dan tambahan target sell-in, selisih terima dan opname, umur stok dan NRV, rebate target sell-in, MDF dan backend special bid, price protection, klaim rusak dan klaim ditolak, hari tagih klaim).
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03 dan OPS-31. Kebijakan lapis umum yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E1 dan lapis khusus OPS-36. Urutan hitung yang aman: B (penjualan dan pengiriman), D (pembelian dan persediaan, butuh unit terjual B), C (kapasitas, butuh unit dibeli D dan trip B; jam awak per unit K-15b dihitung di sini, sesudah K-21), H (SDM, butuh jam orang C), I dan J (aset, sewa), E (pool dan beban pokok), lalu F sampai N.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan produk adalah **unit** (satu perangkat atau satu kemasan komponen; tidak ada konversi berat atau volume). Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Unit, trip, dan titik antar boleh pecahan. Harga jual, harga beli USD, bea masuk, angkut impor, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, piutang prinsipal, utang pembiayaan persediaan, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Target stok memakai penjualan bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral). Isian berperiode menimpa isian `*` untuk bulan itu saja.

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (di masukan: 5, 4, 5, jadi 26, 24, 26). Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan.
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians biaya gudang dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah 5% yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), pool gudang tunai dasar dan ketiga tarif pool (K-29, K-29a), serta harga BBM dan perawatan armada per km (K-15a).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan (K-52).
- Tidak diindeks (nilai nominal bulan itu): harga jual, harga beli USD, kurs, bea masuk, angkut impor, insentif (MDF dan backend) dan kompensasi per unit, tarif jasa angkut per unit, biaya tol per trip, listing, uang muka prinsipal, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong (di masukan ini kosong). Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual terpenuhi (SKEN_VOL); harga jual daftar dan tarif jasa pendukung (SKEN_HARGA); harga beli impor per unit (harga USD × kurs × (1 + bea masuk)), **tidak** termasuk angkut impor (SKEN_BAHAN); BBM armada dan pool listrik gudang, bagian dasar maupun bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Kurs per bulan (16.000, 16.250, 16.150 rupiah per USD) hanya dipakai untuk mengubah harga beli USD menjadi harga perolehan rupiah pada bulan pembelian (K-26). Utang usaha kepada prinsipal dihitung dalam rupiah dari nilai pembelian (K-91) dan **tidak** direvaluasi; tidak ada laba rugi selisih kurs atas pembelian. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas diisi; pada masukan ini porsi valas seluruhnya kosong, jadi laba selisih kurs nol.
Input: L1.1.KURS, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Penjualan, pendapatan, dan beban penjualan engine

**K-10 Volume jual dan pendapatan kotor.** Pendapatan diakui pada bulan barang dikirim ke pelanggan. Tidak ada pendapatan diterima di muka (uang muka proyek diperlakukan di K-93).
- Tingkat pemenuhan per produk × kanal **tidak diisi langsung** = pemenuhan dari stok produk itu × (1 − porsi pesanan ditahan kanal itu). Porsi pesanan ditahan adalah pesanan yang tertahan karena batas kredit pelanggan; penjualannya hilang dari bulan itu (tidak dipindah ke bulan berikut).
- Volume terpenuhi per produk × kanal = unit dipesan pelanggan × tingkat pemenuhan. Unit dipesan **diisi langsung di engine** per bulan untuk sebelas pasangan produk × kanal; pasangan komponen × proyek special bid tidak diisi (nol), jadi komponen tidak dijual ke kanal itu.
- Volume jual = volume terpenuhi × (1 + skenario volume). Inilah "unit terjual" atau "unit terkirim", **sebelum** retur.
- Harga jual = harga daftar per produk × kanal × (1 + skenario harga). Harga daftar laptop dan desktop diisi per bulan untuk ketiga kanal (reseller 9,6 juta di Januari lalu 9,3 juta di Februari dan Maret; proyek special bid 9,2 lalu 8,9 juta; system integrator 9,5 lalu 9,2 juta); pasangan lain satu harga untuk ketiga bulan. Harga daftar komponen × proyek special bid kosong.
- Pendapatan kotor = volume jual × harga jual.
- Unit terjual per produk = jumlah volume jual atas semua kanal. Unit terkirim per kanal = jumlah volume jual atas semua produk.

Contoh: laptop dan desktop ke reseller Januari: 950 × 0,97 × (1 − 0,03) = 893,855 unit; pendapatan kotor 893,855 × 9.600.000.
Input: L2.E1.VOL_PESAN (diisi langsung), L3.OPS36.PEMENUHAN_STOK, L3.OPS36.PORSI_TAHAN_KREDIT (hasilnya mengisi L2.E1.PEMENUHAN; jangan mengisi L2.E1.PEMENUHAN), L3.OPS36.HARGA_DAFTAR (mengisi L2.E1.HARGA; jangan mengisi L2.E1.HARGA).

**K-11 Potongan penjualan.** Potongan = pendapatan kotor × persen diskon pelanggan produk × kanal itu. Potongan mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: L3.OPS36.DISKON_PELANGGAN (mengisi L2.E1.DISKON_PCT; jangan mengisi L2.E1.DISKON_PCT).

**K-12 Promo dan rafaksi.** Promo dan rafaksi = (pendapatan kotor − potongan) × persen promo, per produk × kanal. Di masukan ini hanya satu pasangan yang berpromo: laptop dan desktop × reseller (0,5%); pasangan lain nol.
Input: L2.E1.PROMO_PCT (diisi langsung di engine).

**K-13 Retur penjualan (RMA).**
- Tingkat retur per produk × kanal = persen RMA pasangan itu (satu angka, tidak dipecah menurut alasan). Pasangan yang kosong bernilai nol (di masukan ini hanya komponen × proyek special bid, yang memang tidak dijual).
- Nilai retur = (pendapatan kotor − potongan − promo dan rafaksi) × tingkat retur, per produk × kanal, diakui pada bulan penjualan. Mengurangi pendapatan dan dasar PPN.
- Unit retur per produk = jumlah atas kanal dari (volume jual kanal itu × tingkat retur kanal itu).
- Unit retur layak = unit retur × porsi RMA layak jual kembali (satu porsi per produk, berlaku untuk semua kanal: laptop dan desktop 50%, server dan penyimpanan 60%, komponen 40%, perangkat jaringan 50%); unit ini **kembali ke stok** (K-25). Unit retur rusak = unit retur − unit retur layak; nilainya dibebankan (K-28).

Input: L3.OPS36.RMA_PCT (mengisi L2.E1.RETUR_PCT), L3.OPS36.LAYAK_RMA_PCT (mengisi L2.E1.LAYAK_PCT). Jangan mengisi L2.E1.RETUR_PCT dan L2.E1.LAYAK_PCT.

**K-14 Pendapatan neto.** Per produk × kanal = pendapatan kotor − potongan − promo dan rafaksi − retur. Pendapatan neto per kanal (jumlah atas produk) adalah dasar piutang (K-90), dasar PPN keluaran (K-80), dan dasar biaya saluran (K-15). Pendapatan neto per produk (jumlah atas kanal) adalah dasar beban garansi (K-15c).

**K-15 Biaya saluran dan beban penjualan khusus.**
- Biaya saluran per kanal = pendapatan neto kanal itu (K-14) × persen komisi saluran kanal itu. Di masukan ini ketiga kanal berkomisi: reseller 0,3%, proyek special bid 0,5%, system integrator 0,4%.
- Beban penjualan khusus per kanal diisi langsung sebagai nominal; kosong di masukan ini (nol).

Keduanya disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L2.E1.KOMISI_SALURAN_PCT (diisi langsung), L2.E1.BEBAN_JUAL_LAIN (kosong).

**K-15a Biaya pengiriman.** Dihitung per kanal, tanpa pembulatan di langkah mana pun (trip boleh pecahan). Ukuran drop (unit per titik antar), kapasitas muat per trip (unit), tarif jasa angkut per unit, harga BBM, dan perawatan per km **diisi langsung di engine** (lapis khusus OPS-36 tidak punya baris untuk kelimanya).
1. Titik antar = unit terkirim kanal ÷ ukuran drop kanal itu (reseller 20, proyek special bid 30, system integrator 15). Bila ukuran drop nol, titik antar nol.
2. Trip armada sendiri = yang **lebih besar** dari dua hitungan: (titik antar × porsi armada sendiri ÷ titik antar per rute) dan (unit terkirim kanal × porsi armada sendiri ÷ kapasitas muat per trip; 300, 200, 150 unit). Hitungan yang pembaginya nol bernilai nol.
3. Jarak tempuh = trip × km per rute.
4. BBM = jarak tempuh × liter BBM per km × harga BBM per liter × indeks inflasi × (1 + skenario energi). Harga BBM satu angka untuk semua kanal (10.000 per liter), pada harga Desember 2026.
5. Perawatan armada = jarak tempuh × perawatan per km kanal itu (850, 900, 850) × indeks inflasi.
6. Biaya trip lain (tol, parkir, retribusi) = trip × biaya per trip. Tidak diindeks.
7. Jasa angkut pihak ketiga = unit terkirim kanal × (1 − porsi armada sendiri) × tarif jasa angkut per unit kanal itu (reseller 25.000, system integrator 30.000). Tidak diindeks. Kanal `proyek special bid` (porsi armada sendiri 1, tarif kosong) tidak memakai jasa angkut.
8. Biaya pengiriman kanal = BBM + perawatan + biaya trip lain + jasa angkut.

Contoh trip Januari: reseller 7.453,24 unit ÷ 20 = 372,66 titik antar × 0,7 ÷ 8 = 32,61; proyek special bid 549,70 ÷ 30 = 18,32 × 1 ÷ 2 = 9,16; system integrator 2.287,91 ÷ 15 = 152,53 × 0,8 ÷ 5 = 24,40. Di masukan ini hitungan titik antar selalu lebih besar dari hitungan muatan (muatan per trip = titik antar per rute × ukuran drop = 160, 60, 75 unit, di bawah kapasitas muat).
Biaya pengiriman disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tidak masuk akrual. Gaji sopir dan awak tidak dihitung di sini (lewat K-51); jam awak lewat K-15b.
Input: L3.OPS36.PORSI_ARMADA_SENDIRI (mengisi L2.E1.PORSI_SENDIRI), L3.OPS36.DROP_RUTE (mengisi L2.E1.DROP_TRIP), L3.OPS36.KM_RUTE (mengisi L2.E1.KM_TRIP), L3.OPS36.BBM_KM (mengisi L2.E1.LITER_KM), L3.OPS36.TOL_PER_TRIP (mengisi L2.E1.TOL_TRIP), L2.E1.UKURAN_DROP, L2.E1.KAP_MUAT, L2.E1.TARIF_ANGKUT, L2.E1.HARGA_BBM, L2.E1.PERAWATAN_KM (kelimanya diisi langsung). Jangan mengisi L2.E1.PORSI_SENDIRI, L2.E1.DROP_TRIP, L2.E1.KM_TRIP, L2.E1.LITER_KM, L2.E1.TOL_TRIP.

**K-15b Jam awak (lapis khusus).** Jam awak per unit ditangani **tidak diisi langsung**, satu angka per bulan untuk semua kanal dan produk = jumlah atas kanal dari (trip armada sendiri K-15a × jam awak per trip kanal itu) ÷ jumlah atas produk dari **unit ditangani** aktivitas `muat dan kirim` (K-21); nol bila jumlah unit ditangani itu nol. Pembaginya **unit berbobot aktivitas `muat dan kirim`, bukan unit terkirim**. Di masukan ini aktivitas itu berbobot 1 untuk arus keluar dan kosong untuk arus lain, jadi kedua jumlah itu kebetulan sama besar. Angka ini **menggantikan** jam orang per unit aktivitas `muat dan kirim` untuk **setiap** produk (produk tidak dibedakan) dan dipakai di K-22. Contoh Januari: (32,61 × 8 + 9,16 × 6 + 24,40 × 7) ÷ (10.290,84 unit terkirim × 1) ≈ 0,0473 jam per unit. Karena basis upah `muat dan kirim` di masukan ini BULANAN, jam awak **tidak** menimbulkan upah harian (K-52); ia hanya ikut menentukan jam orang (utilisasi, K-22) dan porsi jam orang per produk (alokasi upah layan langsung K-33 dan pool berbasis jam orang K-32).
Input: L3.OPS36.JAM_TRIP (hasilnya mengisi L2.E1.JAM_ORANG_UNIT untuk aktivitas `muat dan kirim`). Jangan mengisi L2.E1.JAM_ORANG_UNIT untuk `muat dan kirim`.

**K-15c Beban garansi dan servis.** Beban garansi per produk = pendapatan neto produk itu atas semua kanal (K-14) × persen garansi dan servis produk itu (laptop dan desktop 0,2%, server dan penyimpanan 0,3%, komponen 0,1%, perangkat jaringan 0,2%). Diakui pada bulan penjualan, tanpa provisi garansi di neraca. Disajikan di beban penjualan engine (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tidak masuk akrual.
Input: L3.OPS36.GARANSI_PCT_SERVIS (mengisi L2.E1.GARANSI_PCT; jangan mengisi L2.E1.GARANSI_PCT).

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal (K-14) + pendapatan jasa pendukung (nol, K-17) − penjualan ke kanal internal (nol, K-17).

**K-17 Blok yang tidak dipakai bisnis ini.** Semuanya netral bila kosong:
- jasa pendukung (pendapatan jasa, beban pokok jasa). Dimensi lini jasa `v` tidak diberi anggota dan seluruh isiannya kosong;
- kanal transfer internal antar-engine;
- harga beli lokal dalam rupiah (semua barang diimpor dalam USD, K-26);
- biaya masuk per unit lapis khusus dan biaya proses dikapitalisasi; susut proses (faktor terima hanya memuat selisih terima, K-25);
- beban penjualan khusus per kanal.

Blok yang **dipakai**: pembelian dalam USD dengan bea masuk dan angkut impor (K-26), garansi (K-15c), rabat target, kompensasi penurunan harga (price protection), insentif, klaim barang rusak, klaim ditolak, dan hari tagih klaim prinsipal (K-27 sampai K-28c), pembiayaan persediaan (K-28d), dan ruang simpan (K-23).
Input (semuanya kosong): L2.E1.VOL_JASA, L2.E1.TARIF_JASA, L2.E1.BIAYA_JASA_UNIT, L2.E1.PORSI_INTERNAL, L2.E1.HARGA_LOKAL, L2.E1.BIAYA_MASUK_UNIT, L2.E1.BIAYA_PROSES_UNIT, L2.E1.SUSUT_PROSES_PCT.

**K-18 Tenaga penjual khusus.** Tidak ada jumlah orang khusus di paket ini: L1.9.HC_KHUSUS kosong untuk semua kelompok. Tenaga penjual masuk jumlah dasar kelompok JUAL (K-50).

---

## C. Kapasitas dan kegiatan gudang

**K-20 Jam tersedia dan kapasitas aktivitas.** Per aktivitas:
- jam tersedia = hari kerja (K-05) × shift per hari × jam efektif per shift × jumlah lini × (1 − persen henti). Persen henti kosong (aktivitas `simpan` dan `retur`) berarti nol;
- kapasitas unit per bulan = jam tersedia × kapasitas unit per jam per lini.

Input: L2.E1.SHIFT, L2.E1.JAM_SHIFT, L2.E1.LINI, L2.E1.HENTI_PCT, L2.E1.KAP_JAM.

**K-21 Unit yang ditangani.** Per produk × aktivitas = unit dibeli bulan itu (K-25, unit dibayar, **sebelum** dikurangi selisih terima) × bobot arus masuk aktivitas + unit terjual produk (K-10, sebelum retur) × bobot arus keluar aktivitas + unit retur produk (K-13, seluruh retur: layak dan rusak) × bobot arus retur aktivitas. Bobot adalah porsi arus yang melewati aktivitas itu; aktivitas yang tidak menangani suatu arus bobotnya kosong. Di masukan ini: `terima` dan `simpan` menangani arus masuk penuh; `ambil dan kemas` dan `muat dan kirim` arus keluar penuh; `retur` arus retur penuh dan `simpan` setengah arus retur.
Input: L2.E1.BOBOT_MASUK, L2.E1.BOBOT_KELUAR, L2.E1.BOBOT_RETUR.

**K-22 Jam alat, jam orang, dan utilisasi.**
- Jam alat per aktivitas = jumlah atas produk dari (unit ditangani × jam alat per unit). Jam orang per aktivitas dihitung sama dengan jam orang per unit. Jam alat per unit aktivitas `retur` kosong (nol). Jam orang per unit aktivitas `muat dan kirim` adalah jam awak per unit ditangani dari K-15b (sama untuk semua produk). Karena pembaginya unit ditangani yang sama, jam orang aktivitas itu tepat sama dengan jumlah atas kanal dari (trip armada sendiri × jam awak per trip). Aktivitas lain diisi langsung per produk.
- Jam alat **per produk** dan jam orang **per produk** = jumlah yang sama atas semua aktivitas.
- Kebutuhan operator aktivitas = orang per lini per shift × jumlah lini × shift per hari. Jam orang tersedia = kebutuhan operator × jam efektif per shift × hari kerja (tanpa faktor henti).
- Utilisasi aktivitas = yang **terbesar** dari tiga rasio: jam alat ÷ jam tersedia; jumlah unit ditangani semua produk ÷ kapasitas unit per bulan; jam orang ÷ jam orang tersedia. Rasio yang pembaginya nol bernilai nol. Nilainya boleh di atas 1.
- Utilisasi penentu = utilisasi tertinggi di antara aktivitas (di masukan ini `terima` di Januari sekitar 0,894, lalu `ambil dan kemas` di Februari sekitar 0,967 dan Maret sekitar 0,701).

Jumlah pekerja harian (6) hanya dipakai cek kecukupan operator (memo).
Input: L2.E1.JAM_MESIN_UNIT, L2.E1.JAM_ORANG_UNIT (untuk aktivitas selain `muat dan kirim`), L2.E1.ORANG_PER_LINI, L2.E1.HC_HARIAN.

**K-22a Shift tambahan.** Engine E1 **tidak punya** blok shift tambahan: tidak ada shift cadangan, tidak ada biaya shift, dan tidak ada pembulatan ke atas. Kapasitas hanya dari shift dasar (K-20). Utilisasi di atas 1 tidak menimbulkan biaya apa pun; ia hanya memunculkan cek kapasitas (memo).

**K-23 Ruang simpan.** Ruang terpakai per produk = stok **akhir** bulan itu dalam unit (K-25) × ruang per unit. Utilisasi ruang = jumlah ruang terpakai semua produk ÷ kapasitas ruang simpan (300); nol bila kapasitas ruang kosong. Utilisasi ruang ikut menentukan faktor serap (K-31); di masukan ini ia selalu di bawah utilisasi penentu aktivitas (sekitar 0,66, 0,58, 0,52), jadi tidak mengubah faktor serap.
Input: L2.E1.RUANG_UNIT, L2.E1.KAP_RUANG.

---

## D. Pembelian, prinsipal, dan persediaan

**K-24 Susut dan penghapusan (unit).** Unit susut (selisih opname) = stok unit **akhir bulan lalu** × persen selisih opname. Unit dihapus = stok unit akhir bulan lalu × persen penghapusan; di masukan ini hanya komponen (0,1%, diisi langsung di engine), produk lain kosong (nol).
Input: L3.OPS36.SELISIH_OPNAME_PCT (mengisi L2.E1.SUSUT_PCT; jangan mengisi L2.E1.SUSUT_PCT), L2.E1.HAPUS_PCT (diisi langsung).

**K-25 Rencana pembelian dan stok unit.**
- Hari pengaman **tidak diisi langsung** = hari pengaman dasar + hari stok tambahan untuk mengejar target sell-in (diisi hanya untuk perangkat jaringan: 0, 7, 0; produk lain kosong).
- Target stok akhir (unit) = unit terjual produk **bulan berikut** (K-03) × (hari waktu tunggu + hari siklus pesan + hari pengaman) ÷ hari kalender **bulan itu**. Hari waktu tunggu, siklus, dan pengaman memakai isian bulan itu.
- Kebutuhan unit layak = unit terjual − unit retur layak + unit dihapus + unit susut + target stok akhir − stok akhir bulan lalu, **minimal nol**.
- Persen selisih terima **tidak diisi langsung** = persen rusak saat terima + persen kurang saat terima.
- Faktor terima = 1 − persen selisih terima (tidak ada susut proses, K-17).
- Unit dibeli = kebutuhan unit layak ÷ faktor terima. Tidak dibulatkan.
- Unit layak masuk stok = unit dibeli × faktor terima (sama dengan kebutuhan unit layak). Unit diklaim saat terima = unit dibeli × persen selisih terima.
- Stok akhir (unit) = stok akhir bulan lalu + unit layak masuk stok − unit terjual + unit retur layak − unit susut − unit dihapus.

Input: L3.OPS36.LEAD_TIME_PRINSIPAL (mengisi L2.E1.LEAD_TIME), L3.OPS36.SIKLUS_PESAN_SKU (mengisi L2.E1.SIKLUS_PESAN), L3.OPS36.HARI_PENGAMAN_DASAR, L3.OPS36.HARI_STOK_TAMBAH (jumlahnya mengisi L2.E1.PENGAMAN), L3.OPS36.RUSAK_TERIMA_PCT, L3.OPS36.KURANG_TERIMA_PCT (jumlahnya mengisi L2.E1.SELISIH_TERIMA_PCT). Jangan mengisi L2.E1.LEAD_TIME, L2.E1.SIKLUS_PESAN, L2.E1.PENGAMAN, dan L2.E1.SELISIH_TERIMA_PCT.
Saldo awal: stok unit per produk (L2.E1.STOK_UNIT di `saldo_awal.csv`).

**K-26 Harga perolehan dan nilai pembelian (impor USD).**
- Harga perolehan per unit = harga USD per unit × **kurs bulan itu** (kurs model per bulan: 16.000, 16.250, 16.150) × (1 + persen bea masuk) × (1 + skenario bahan) + angkut impor per unit. Tidak diindeks inflasi.
- Harga USD laptop dan desktop diisi per bulan (520, 502, 502); produk lain satu harga (server dan penyimpanan 7.000, komponen 35, perangkat jaringan 150). Bea masuk: laptop dan desktop 2%, server dan penyimpanan 1%, komponen 5%, perangkat jaringan 2,5%. Angkut impor per unit: 60.000, 800.000, 5.000, 15.000.
- **Kurs acuan PO** (16.000) **tidak** dipakai untuk harga perolehan; ia hanya dipakai pos memo (harga PO rupiah, landed PO, selisih kurs bayar; O.3). Selisih antara kurs bulan itu dan kurs acuan seluruhnya ikut harga perolehan (masuk persediaan, lalu beban pokok lewat biaya rata-rata); tidak ada laba rugi selisih kurs atas pembelian, dan utang usaha tidak direvaluasi (K-09).
- Nilai pembelian per produk = unit dibeli × harga perolehan. Dasarnya unit **dibeli** (termasuk yang nanti diklaim), bruto sebelum rabat dan klaim.

Contoh Januari: laptop dan desktop 520 × 16.000 × 1,02 + 60.000 = 8.546.400 per unit; Februari 502 × 16.250 × 1,02 + 60.000 = 8.380.650.
Nilai pembelian menambah persediaan (K-28) dan adalah "pembelian barang dagang" yang dipakai PPN masukan (K-81) dan utang usaha (K-91).
Input: L3.OPS36.HARGA_USD_PO (mengisi L2.E1.HARGA_USD), L3.OPS36.BEA_IMPOR_PCT (mengisi L2.E1.BEA_PCT), L3.OPS36.ANGKUT_IMPOR_UNIT (mengisi L2.E1.ONGKOS_MASUK), L1.1.KURS. Jangan mengisi L2.E1.HARGA_USD, L2.E1.BEA_PCT, dan L2.E1.ONGKOS_MASUK. L3.OPS36.KURS_ACUAN_PO hanya untuk memo.

**K-27 Pengurang nilai persediaan dari prinsipal.** Tiga pos, per produk, semuanya mengurangi nilai persediaan pada bulan itu:
- Pencapaian target sell-in per prinsipal = jumlah atas produk dari (unit **dibeli** bulan itu, K-25 × porsi pembelian produk itu dari prinsipal) ÷ target sell-in prinsipal itu (unit per bulan; prinsipal perangkat 6.000, prinsipal jaringan 4.200); nol bila target nol. Pencapaian dihitung **bulanan**, tanpa batas atas dan tanpa ambang minimum.
- Persen rabat per prinsipal **tidak diisi langsung** = pencapaian target × tarif rebate atas pencapaian target (prinsipal perangkat 2%, prinsipal jaringan 2,5%). Di masukan ini pencapaian sekitar 1,046, 0,811, 0,670 (perangkat) dan 1,031, 0,843, 0,599 (jaringan), jadi persen rabat Januari di atas tarif.
- Rabat pembelian per produk = nilai pembelian produk (K-26) × jumlah atas prinsipal dari (porsi pembelian produk itu dari prinsipal × persen rabat prinsipal itu).
- Klaim saat terima = unit diklaim saat terima (K-25) × harga perolehan per unit (K-26) **di luar biaya proses sendiri**. Biaya proses sendiri per unit tidak ditagihkan ke prinsipal, jadi dikeluarkan lebih dulu dari harga perolehan. Di paket ini biaya proses sendiri kosong (nol, K-17), jadi dasarnya harga perolehan penuh, termasuk bea masuk, angkut impor, dan pengaruh kurs.
- Kompensasi penurunan harga (price protection) = stok unit akhir **bulan lalu** × kompensasi per unit stok. Kompensasi per unit **tidak diisi langsung** = selisih harga prinsipal per unit × porsi stok yang berhak price protection. Di masukan ini: laptop dan desktop Februari 290.000 × 80% = 232.000 per unit; komponen Maret 20.000 × 100%; bulan dan produk lain nol.

Porsi pembelian per produk dari kedua prinsipal: laptop dan desktop dan server dan penyimpanan 100% prinsipal perangkat; perangkat jaringan 100% prinsipal jaringan; komponen 60% prinsipal perangkat dan 40% prinsipal jaringan.
Input: L2.E1.PORSI_PRINSIPAL (diisi langsung), L3.OPS36.TARGET_SELLIN, L3.OPS36.TARIF_REBATE_TARGET (hasilnya mengisi L2.E1.RABAT_BELI_PCT), L3.OPS36.SELISIH_HARGA_PRINSIPAL, L3.OPS36.PORSI_BERHAK_PP (hasilnya mengisi L2.E1.PP_UNIT). Jangan mengisi L2.E1.RABAT_BELI_PCT dan L2.E1.PP_UNIT.

**K-28 Persediaan: rata-rata tertimbang bulanan.** Per produk:
- Biaya rata-rata per unit = (saldo Rp akhir bulan lalu + nilai pembelian − klaim saat terima − rabat − kompensasi) ÷ (stok unit akhir bulan lalu + unit layak masuk stok).
- Beban pokok barang terjual = (unit terjual − unit retur, seluruh retur) × biaya rata-rata.
- Beban barang rusak dari retur = unit retur rusak × biaya rata-rata.
- Beban susut dan selisih persediaan = unit susut × biaya rata-rata.
- Penghapusan persediaan = unit dihapus × biaya rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − klaim saat terima − rabat − kompensasi − beban pokok barang terjual − beban barang rusak dari retur − beban susut − penghapusan. Hasilnya sama dengan stok unit akhir × biaya rata-rata.

Biaya gudang dan layan (K-34) **tidak** dikapitalisasi ke persediaan. Saldo awal: saldo Rp per produk (L2.E1.SALDO_DAGANG) dan stok unit per produk (L2.E1.STOK_UNIT).

**K-28a Penyisihan penurunan nilai persediaan.**
- Porsi stok berisiko **tidak diisi langsung** = porsi nilai stok yang melewati batas umur (diisi per produk; tanpa batas atas).
- Saldo penyisihan per produk = saldo persediaan Rp akhir bulan itu (K-28) × porsi stok berisiko × persen selisih biaya terhadap nilai realisasi bersih.
- Beban penurunan nilai bulan itu = jumlah saldo penyisihan semua produk akhir bulan itu − jumlah saldo penyisihan akhir bulan lalu (boleh negatif = pemulihan; di masukan ini negatif di ketiga bulan karena saldo persediaan turun). Beban ini masuk beban pokok penjualan (K-37) dan nonkas. Persediaan di neraca disajikan setelah dikurangi penyisihan (K-94).

Input: L3.OPS36.PORSI_UMUR_LAMA (mengisi L2.E1.USANG_PCT), L3.OPS36.NRV_POTONGAN (mengisi L2.E1.NRV_POTONG_PCT). Jangan mengisi L2.E1.USANG_PCT dan L2.E1.NRV_POTONG_PCT.
Saldo awal: L2.E1.PENYISIHAN_SALDO per produk.

**K-28b Insentif dan klaim barang rusak (pengurang beban pokok).**
- Insentif prinsipal per produk = (unit terjual produk di **semua kanal** × dana pengembangan pasar (MDF) per unit) + (unit terjual produk di kanal `proyek special bid` **saja** × backend special bid per unit). Kedua unit terjual itu adalah volume jual K-10, **sebelum** retur. Unit yang dijual ke reseller dan system integrator tidak mendapat backend special bid.
- Tarif per unit (MDF; backend): laptop dan desktop 40.000; 60.000. Server dan penyimpanan 500.000; 1.500.000. Komponen 3.000; kosong. Perangkat jaringan 15.000; 20.000.
- Insentif per unit **tidak diisi langsung** = insentif prinsipal produk itu ÷ unit terjual produk itu di semua kanal, yaitu MDF + backend × porsi unit kanal `proyek special bid`. Ini angka rata-rata yang berubah tiap bulan; bila produk itu tidak terjual sama sekali, bagian backend nol.
- Contoh Januari, laptop dan desktop: 1.467,61 unit × 40.000 + 336,105 unit special bid × 60.000 = 78.870.700.
- Klaim barang rusak = beban barang rusak dari retur (K-28) × porsi barang rusak yang dapat diklaim ke prinsipal.

Keduanya mengurangi beban pokok penjualan (K-37) bulan itu; keduanya tidak mengurangi nilai persediaan.
Input: L3.OPS36.MDF_UNIT, L3.OPS36.BACKEND_BID_UNIT (rata-rata per unit terjual dari keduanya mengisi L2.E1.INSENTIF_UNIT), L3.OPS36.KLAIM_RUSAK_DITERIMA (mengisi L2.E1.KLAIM_RUSAK_PCT). Jangan mengisi L2.E1.INSENTIF_UNIT dan L2.E1.KLAIM_RUSAK_PCT.

**K-28c Klaim terhitung per prinsipal, klaim ditolak, piutang prinsipal, dan uang muka prinsipal.**
- Klaim terhitung per prinsipal = jumlah atas produk dari [(klaim saat terima + klaim barang rusak + insentif + kompensasi) produk itu × porsi pembelian produk itu dari prinsipal] + [jumlah atas produk dari (nilai pembelian × porsi pembelian dari prinsipal)] × persen rabat prinsipal itu. Jadi bagian rabat dihitung dengan persen rabat prinsipal sendiri, sedangkan pos lain dibagi menurut porsi pembelian.
- Klaim ditolak = klaim terhitung × persen klaim ditolak prinsipal itu (prinsipal perangkat 2%, prinsipal jaringan 4%). Jumlah klaim ditolak semua prinsipal **menambah** beban pokok penjualan (K-37). Rabat, klaim, dan insentif yang sudah dicatat tidak dikoreksi.
- Saldo piutang klaim prinsipal = (klaim terhitung − klaim ditolak) × hari tagih klaim ÷ hari kalender (prinsipal perangkat 45 hari, prinsipal jaringan 60 hari). Saldo ini dihitung ulang setiap bulan; perubahannya dari bulan lalu adalah arus kas operasi.
- Uang muka kepada prinsipal diisi langsung sebagai **saldo akhir bulan** (prinsipal jaringan 1 M setiap bulan; prinsipal perangkat kosong = nol). Perubahannya arus kas operasi.

Piutang prinsipal dan uang muka prinsipal adalah "aset operasi lain engine" (K-95).
Input: L3.OPS36.KLAIM_DITOLAK_PCT (mengisi L2.E1.TOLAK_PCT), L3.OPS36.HARI_TAGIH (mengisi L2.E1.HARI_TAGIH_KLAIM), L2.E1.UM_PRINSIPAL (diisi langsung). Jangan mengisi L2.E1.TOLAK_PCT dan L2.E1.HARI_TAGIH_KLAIM.
Saldo awal: L2.E1.PIUTANG_PRINSIPAL per prinsipal (prinsipal perangkat 900 juta, prinsipal jaringan 420 juta); L2.E1.UM_PRINSIPAL per prinsipal (nol dan 1 M).

**K-28d Pembiayaan persediaan (trust receipt).** Saldo utang pembiayaan persediaan = jumlah atas produk dari (saldo persediaan Rp akhir bulan itu, K-28, **sebelum** penyisihan × porsi dibiayai). Porsi dibiayai diisi untuk laptop dan desktop dan server dan penyimpanan (masing-masing 60%). Bunga = saldo utang pembiayaan **akhir bulan lalu** × suku bunga tahunan ÷ 12 (Januari: 22.649,1 juta × 9% ÷ 12). Bunga dibayar tunai bulan itu dan disajikan di beban keuangan (K-100). Saldo utang pembiayaan adalah liabilitas operasi lain engine (K-96): perubahannya arus kas **operasi**, bukan pendanaan.
Input: L2.E1.PORSI_DIBIAYAI, L2.E1.BUNGA_STOK_PCT (keduanya diisi langsung).
Saldo awal: L2.E1.SALDO_PEMBIAYAAN (22.649,1 juta).

---

## E. Upah layan langsung, biaya gudang, dan beban pokok

**K-29 Pool biaya gudang.** Sepuluh pool, dengan sifat dan basis alokasi. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti gudang pusat dan armada operasi.

| No | Pool | Isi | Basis alokasi |
|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × porsi biaya bersama | jam orang |
| 2 | Staf gudang | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama | jam orang |
| 3 | Penyusutan | Penyusutan aset tetap **dan aset hak guna** bertujuan PABRIK × porsi biaya bersama (di paket ini hanya aset tetap; sewa kantor cabang bertujuan JUAL, K-64) | jam alat |
| 4 | Listrik | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | jam alat |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | jam alat |
| 6 | Pemeliharaan alat | Bagian dasar: dasar × indeks inflasi | jam alat |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | luas per produk |
| 8 | Keamanan dan kebersihan | Dasar × indeks inflasi | luas per produk |
| 9 | Mutu dan opname | Dasar × indeks inflasi | unit terjual per produk (K-10) |
| 10 | Asuransi persediaan | Dasar × indeks inflasi | luas per produk |

Bagian dasar pool 4–10 diisi langsung di engine (listrik 60 juta, air 8 juta, pemeliharaan alat 20 juta, pemeliharaan bangunan 15 juta, keamanan 30 juta, mutu 10 juta, asuransi persediaan 45 juta per bulan, pada harga Desember 2026); lapis khusus OPS-36 tidak mengisi pool.
Porsi biaya bersama engine = 1 (paket satu engine; isian ini **wajib 1**, kosong berarti nol).
Input: L2.E1.POOL_LISTRIK_DASAR, L2.E1.POOL_AIR_DASAR, L2.E1.POOL_PEML_ALAT_DASAR, L2.E1.POOL_PEML_BANG_DASAR, L2.E1.POOL_KEAMANAN_DASAR, L2.E1.POOL_MUTU_DASAR, L2.E1.POOL_ASURANSI_STOK_DASAR, L2.E1.LUAS_PRODUK, L2.E1.PORSI_BERSAMA.

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per **jam alat**, pada harga Desember 2026 (di masukan ini 20.000, 3.000, dan 15.000 per jam alat). Bagian mengikuti kegiatan pool itu = tarif × jumlah jam alat semua produk bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool gudang tunai (pool 4–10), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan ketiga pool dibebankan **langsung** ke produk menurut porsi jam alat produk terhadap jumlah jam alat semua produk, tanpa faktor serap. Bila jumlah jam alat nol, bagian ini nol. Ia menambah biaya gudang per produk (K-32 butir 5).

Input: L2.E1.POOL_LISTRIK_TARIF, L2.E1.POOL_AIR_TARIF, L2.E1.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap. Di masukan ini porsi variabel diisi untuk SDM tidak langsung (20%), listrik (30%), air dan utilitas (50%), dan pemeliharaan alat (40%).
Input: L2.E1.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur.** Utilisasi acuan = yang lebih tinggi antara utilisasi penentu aktivitas (K-22) dan utilisasi ruang simpan (K-23). Faktor serap = yang lebih kecil antara 1 dan (utilisasi acuan ÷ utilisasi kapasitas normal 0,85). Bagian tetap yang diserap produk = bagian tetap tiap pool × faktor serap. Beban kapasitas menganggur = jumlah bagian tetap semua pool − jumlah yang diserap, **ditambah** (variabel + tetap terserap) pool yang jumlah basisnya atas semua produk nol (tidak terjadi di masukan ini). Disajikan di beban pokok penjualan bulan itu. Di masukan ini faktor serap tepat 1 di Januari dan Februari (utilisasi penentu di atas 0,85) dan sekitar 0,825 di Maret (beban kapasitas menganggur sekitar 46,7 juta).
Input: L2.E1.KAP_NORMAL.

**K-32 Urutan dan cara alokasi biaya gudang.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk (jam orang per produk, jam alat per produk, luas per produk, atau unit terjual per produk; lihat tabel K-29). Pool yang jumlah basisnya nol tidak dialokasikan (masuk K-31). Jam orang per produk sudah memuat jam awak aktivitas `muat dan kirim` (K-15b).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a). Hasilnya **biaya gudang per produk**.

Tidak ada alokasi bertahap antarpool.

**K-33 Upah layan langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan borongan, THR, bonus, BPJS) × porsi biaya bersama (= 1) dialokasikan ke produk menurut porsi jam orang produk (semua aktivitas, K-22, termasuk jam awak) terhadap jumlah jam orang semua produk. Tidak terkena faktor serap.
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
- \+ beban pokok jasa pendukung (nol, K-17) + varians (nol, K-36).

Rabat, klaim saat terima, dan kompensasi penurunan harga **tidak** muncul sendiri di beban pokok; pengaruhnya lewat biaya rata-rata (K-28). Biaya pengiriman, biaya saluran, dan beban garansi ada di beban penjualan, bukan beban pokok. Bunga pembiayaan persediaan ada di beban keuangan.

---

## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Volume jual (unit terkirim, sebelum retur) per kanal × ongkos kirim per unit kanal itu. Di OPS-36 pos ini **kosong (nol)**: biaya pengiriman dihitung engine (K-15a), dan mengisi keduanya berarti menghitung ganda.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi lapis umum.** Pendapatan neto kanal × persen komisi kanal itu, dibayar tunai tanpa PPN. Di OPS-36 pos ini **kosong (nol)**: komisi ketiga kanal dihitung engine sebagai biaya saluran (K-15).
Input: L1.8.KOMISI_PCT (kosong).

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan, tidak diindeks. Di masukan ini hanya kanal reseller, 40 juta per bulan. Kena PPN masukan dan masuk utang lain-lain; tidak masuk akrual.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman lapis umum (nol) + komisi lapis umum (nol) + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (kendaraan operasional lama sampai bulan sebelum dilepas, dan aset hak guna kantor cabang penjualan mulai Februari, K-64) + beban kerugian piutang (K-90) + beban penjualan engine. Beban penjualan engine = jumlah atas kanal dari (biaya pengiriman K-15a + biaya saluran K-15 + beban penjualan khusus K-15, nol) + jumlah atas produk dari beban garansi (K-15c). **Seluruh** beban penjualan engine, termasuk biaya saluran dan garansi, kena PPN masukan dan masuk utang lain-lain (K-81, K-92).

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

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (operator gudang dan awak tetap), TIDAK_LANGSUNG, STAF_PABRIK (staf gudang), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus; jumlah khusus kosong di semua kelompok (K-18). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (diisi untuk LANGSUNG 10% dan TIDAK_LANGSUNG 5%).
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jumlah jam orang semua aktivitas berbasis JAM (K-22) × tarif jam harian + jumlah atas aktivitas berbasis BORONG dari (unit ditangani semua produk di aktivitas itu, K-21 × tarif borongan aktivitas itu)) × indeks upah × (1 + skenario upah). Di masukan ini `terima` berbasis BORONG (500 per unit ditangani), `simpan` dan `muat dan kirim` BULANAN, dan `ambil dan kemas` dan `retur` berbasis JAM (tarif 18.000 per jam). Aktivitas berbasis BULANAN tidak menimbulkan upah harian; karena itu jam awak (K-15b) tidak menimbulkan upah harian di paket ini. Engine ini tidak punya biaya shift tambahan (K-22a).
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
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini rak gudang tambahan dibelanjakan Januari (400 juta) dan Februari (300 juta) dan siap pakai Februari.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Contoh: rak gudang tambahan (700 − 30 juta) ÷ 60 ≈ 11,17 juta per bulan mulai Februari. Penyusutan per tujuan:
- PABRIK (rak dan alat angkut gudang, rak gudang tambahan) ke pool penyusutan (pool 3, K-29), lalu ke beban pokok lewat biaya gudang per produk atau beban kapasitas menganggur; tidak ada bagian yang masuk persediaan;
- JUAL (kendaraan operasional lama) ke beban penjualan, bersama penyusutan aset hak guna kantor cabang penjualan (K-64);
- UMUM (peralatan kantor) ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan operasional lama dilepas Maret dengan hasil 150 juta (nilai buku akhir Februari 140 juta).
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini sewa kantor cabang penjualan (tujuan **JUAL**) mulai Februari, 25 juta per bulan untuk 24 bulan, diskonto 12% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62. Karena tujuannya JUAL, penyusutan aset hak guna masuk **beban penjualan** (K-44), bukan pool gudang.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak (di masukan ini sisa masa kosong: 30 juta ÷ 12 = 2,5 juta per bulan), dan berhenti saat saldo pembuka habis. Pembayaran Januari 12 juta bermasa 12 bulan menambah 1 juta per bulan.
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

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas). Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Di masukan ini saldo pembuka revolver nol. Januari: kas sebelum revolver di atas kas minimum dan tidak ada saldo untuk dilunasi, jadi revolver tidak bergerak (kas akhir sekitar 4,21 M). Februari: revolver ditarik sekitar 2,76 M sehingga kas akhir tepat sama dengan kas minimum (3 M). Maret: seluruh saldo revolver dilunasi dan kas akhir di atas minimum (sekitar 6,40 M). Plafon (15 M) tidak tercapai.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (K-14: setelah potongan, promo, dan retur) × porsi kena PPN kanal itu (di masukan ini 1 untuk ketiga kanal), ditambah pendapatan jasa pendukung (nol, K-17). PPN keluaran = dasar × tarif PPN. Biaya saluran tidak mengubah dasar ini.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian barang dagang + dasar pembelian non-bahan + belanja modal.
- Pembelian barang dagang = jumlah atas produk dari nilai pembelian (K-26), bruto sebelum rabat dan klaim saat terima.
- Dasar pembelian non-bahan = 14 pos beban umum tunai + pool gudang tunai (pool 4–10, bagian dasar dan bagian bertarif K-29a) + pengiriman lapis umum (nol) + promosi + listing + seluruh beban penjualan engine (K-44: biaya pengiriman, biaya saluran, beban garansi, beban penjualan khusus).

PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.
Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi lapis umum, biaya dibayar di muka, sewa PSAK 116, bunga (termasuk bunga pembiayaan persediaan), imbalan kerja, alokasi antarperusahaan, uang muka prinsipal, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldo PPN positif di ketiga bulan.

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Rugi fiskal awal adalah angka tetap untuk setahun (kosong di masukan ini).
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldo negatif (lebih bayar) di ketiga bulan, karena angsuran PPh 25 (150 juta per bulan) lebih besar dari beban pajak kini; saldo negatif itu tetap mengurangi liabilitas modal kerja. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-36 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu (K-14) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN dan tidak dikurangi biaya saluran. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan (reseller 0,4%, proyek special bid 0,2%, system integrator 0,3%). Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan; boleh negatif). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha (prinsipal).** Saldo = pembelian barang dagang bulan itu (K-81: nilai pembelian bruto) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender. Rabat dan klaim tidak mengurangi dasar ini.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal; di masukan ini hanya uang muka proyek special bid 500, 600, 400 juta) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model. Uang muka kepada prinsipal diisi di engine (K-28c), bukan di sini.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = jumlah saldo persediaan semua produk (K-28) dikurangi jumlah saldo penyisihan penurunan nilai (K-28a). Tidak ada bahan dan barang dalam proses terpisah.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (piutang klaim prinsipal + uang muka prinsipal, K-28c) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). Saldo PPN lebih bayar dan PPh badan lebih bayar **tidak** masuk sini (tetap bertanda di K-96).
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

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Satuan `unit` adalah unit barang (K-01).

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E1.VOL_JUAL_BP | Volume jual per produk × kanal (K-10) = dipesan × pemenuhan dari stok × (1 − porsi ditahan) × (1 + skenario volume); **sebelum** retur; komponen × proyek special bid nol. |
| L2.E1.PDPT_KOTOR | Volume jual × harga daftar × (1 + skenario harga) (K-10); **sebelum** potongan, promo, dan retur, tanpa PPN. |
| L2.E1.DISKON | Potongan = pendapatan kotor × diskon pelanggan (K-11); **tidak** termasuk promo dan rafaksi dan retur. |
| L2.E1.RETUR | Nilai retur = (kotor − potongan − promo) × persen RMA (K-13); **termasuk** retur layak dan rusak; **bukan** nilai biaya barang retur. |
| L2.E1.PDPT_NETO | Kotor − potongan − promo − retur per produk × kanal (K-14); **tidak** dikurangi biaya saluran dan garansi, tanpa PPN. |
| L2.E1.BIAYA_SALURAN | Komisi saluran per kanal = pendapatan neto kanal × persen komisi saluran (K-15); **bukan** komisi lapis umum (nol), bukan listing, dan bukan garansi. |
| L2.E1.TRIP | Trip armada sendiri per kanal (K-15a) = yang lebih besar dari hitungan titik antar dan hitungan muatan, keduanya × porsi armada sendiri; pecahan, tidak dibulatkan; **tidak** termasuk angkutan pihak ketiga. |
| L2.E1.BIAYA_KIRIM | Biaya pengiriman per kanal (K-15a) = BBM + perawatan + tol + jasa angkut pihak ketiga; **tidak** termasuk gaji sopir dan awak, biaya saluran, dan beban garansi. |
| L2.E1.BEBAN_GARANSI | Beban garansi per produk (K-15c) = pendapatan neto produk atas semua kanal × persen garansi; **bukan** dari pendapatan kotor dan **tidak** termasuk klaim barang rusak dari retur. |
| L2.E1.UNIT_AKTIVITAS | Unit ditangani per produk × aktivitas (K-21) = unit dibeli × bobot masuk + unit terjual × bobot keluar + unit retur × bobot retur; arus masuk memakai unit **dibeli**, bukan unit layak. |
| L2.E1.JAM_ORANG | Jam orang per aktivitas (K-22) = jumlah atas produk dari unit ditangani × jam orang per unit; untuk `muat dan kirim` jam per unit = jam awak per unit ditangani K-15b, sehingga jumlahnya = Σ(trip × jam awak per trip); **tidak** termasuk jam alat. |
| L2.E1.UTILISASI | Utilisasi per aktivitas (K-22) = yang terbesar dari rasio jam alat, rasio unit ditangani terhadap kapasitas, dan rasio jam orang; **tidak** dibatasi 1 dan **tidak** memuat utilisasi ruang. |
| L2.E1.STOK_TARGET | Target stok akhir per produk (K-25) = unit terjual bulan **berikut** × hari (tunggu + siklus + pengaman dasar + tambahan) ÷ hari kalender bulan itu; Maret memakai penjualan Maret. |
| L2.E1.BELI_UNIT | Unit dibeli per produk (K-25) = kebutuhan unit layak ÷ (1 − selisih terima); **termasuk** unit yang diklaim saat terima, tidak dibulatkan. |
| L2.E1.STOK_UNIT | Stok akhir unit per produk (K-25) = stok lalu + unit layak − terjual + retur layak − susut − dihapus; **tidak** termasuk retur rusak. |
| L2.E1.HARGA_BELI | Harga perolehan per unit (K-26) = harga USD × kurs **bulan itu** × (1 + bea) × (1 + skenario bahan) + angkut impor; **bukan** kurs acuan PO dan **tidak** dikurangi rabat. |
| L2.E1.BELI_RP | Nilai pembelian per produk (K-26) = unit dibeli × harga perolehan; **tidak** dikurangi rabat, klaim saat terima, dan kompensasi. |
| L2.E1.RABAT_BELI_RP | Rabat pembelian per produk (K-27) = nilai pembelian × Σ(porsi prinsipal × pencapaian target × tarif rebate); **tidak** termasuk MDF dan backend. |
| L2.E1.KLAIM_TERIMA_RP | Klaim saat terima per produk (K-27) = unit dibeli × selisih terima × harga perolehan di luar biaya proses sendiri (nol di paket ini); **tidak** termasuk klaim barang rusak dari retur. |
| L2.E1.PP_RP | Kompensasi penurunan harga per produk (K-27) = stok unit akhir **bulan lalu** × selisih harga prinsipal × porsi berhak; **bukan** dari stok akhir bulan itu. |
| L2.E1.HPP_UNIT | Biaya rata-rata per unit (K-28) = (saldo lalu + pembelian − klaim saat terima − rabat − kompensasi) ÷ (stok lalu + unit layak); **tidak** termasuk biaya gudang dan layan. |
| L2.E1.HPP_BARANG | Beban pokok barang terjual per produk (K-28) = (unit terjual − unit retur seluruhnya) × biaya rata-rata; **tidak** termasuk retur rusak, susut, penghapusan, insentif, dan biaya layan. |
| L2.E1.SALDO_DAGANG | Saldo persediaan Rp akhir per produk (K-28), **sebelum** penyisihan. |
| L2.E1.PENYISIHAN_SALDO | Saldo penyisihan per produk (K-28a) = saldo persediaan × porsi umur lama × persen NRV; **saldo**, bukan beban bulan itu. |
| L2.E1.INSENTIF_RP | Insentif prinsipal per produk (K-28b) = unit terjual semua kanal × MDF per unit + unit terjual kanal `proyek special bid` saja × backend special bid per unit, keduanya **sebelum** retur; **tidak** termasuk backend atas unit reseller dan system integrator, dan **tidak** termasuk rabat pembelian. |
| L2.E1.KLAIM_BARANG | Klaim barang rusak per produk (K-28b) = beban barang rusak dari retur × porsi dapat diklaim; **tidak** termasuk klaim saat terima. |
| L2.E1.KLAIM_TERHITUNG | Klaim dan rabat terhitung per prinsipal (K-28c) = bagian porsi dari (klaim saat terima + klaim barang rusak + insentif + kompensasi) + pembelian berporsi × rabat prinsipal itu; **sebelum** klaim ditolak. |
| L2.E1.PIUTANG_PRINSIPAL | Saldo piutang klaim per prinsipal (K-28c) = (klaim terhitung − klaim ditolak) × hari tagih ÷ hari kalender; **saldo**, tidak termasuk uang muka prinsipal. |
| L2.E1.SALDO_PEMBIAYAAN | Saldo utang pembiayaan persediaan (K-28d) = Σ saldo persediaan **sebelum** penyisihan × porsi dibiayai; **tidak** termasuk bunga. |
| L2.E1.UPAH_VARIABEL | Upah harian dan borongan (K-52) = (jam orang `ambil dan kemas` dan `retur` × tarif jam + unit ditangani `terima` × tarif borongan) × indeks upah; **tidak** termasuk jam awak `muat dan kirim` (basis BULANAN), gaji bulanan LANGSUNG, THR, bonus, dan BPJS; engine tanpa biaya shift. |
| L2.E1.OVH_GERAK | Bagian mengikuti kegiatan ketiga pool per produk (K-29a) menurut porsi jam alat produk; **tanpa** faktor serap dan **tidak** termasuk alokasi bagian dasar. |
| L2.E1.FAKTOR_SERAP | Faktor serap (K-31) = min(1; max(utilisasi penentu, utilisasi ruang) ÷ kapasitas normal). |
| L2.E1.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap pool dasar yang tidak terserap (+ pool tanpa basis); **tidak** termasuk bagian mengikuti kegiatan. |
| L2.E1.OVH_PRODUK | Biaya gudang per produk (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk upah layan langsung dan beban menganggur. |
| L2.E1.UPAH_PRODUK | Upah layan langsung per produk (K-33) = seluruh biaya SDM LANGSUNG × porsi jam orang produk (termasuk jam awak); **termasuk** upah harian dan borongan, THR, bonus, BPJS. |
| L3.OPS36.PEMENUHAN_GABUNG | Tingkat pemenuhan per produk × kanal (K-10) = pemenuhan dari stok × (1 − porsi pesanan ditahan kanal); **tidak** termasuk skenario volume. |
| L3.OPS36.PENCAPAIAN_TARGET | Pencapaian target sell-in per prinsipal (K-27) = Σ produk (unit **dibeli** × porsi prinsipal) ÷ target sell-in; **bukan** unit terjual dan **bukan** unit layak; tanpa batas atas. |
| L3.OPS36.REBATE_RATE | Persen rabat per prinsipal (K-27) = pencapaian target × tarif rebate; **tidak** dibatasi tarif dan tanpa ambang. |
| L3.OPS36.KIRIM_PER_UNIT | Biaya kirim per unit per kanal (K-15a) = (biaya pengiriman kanal ÷ titik antar) ÷ ukuran drop, yaitu biaya pengiriman kanal ÷ unit terkirim kanal (nol bila titik antar atau ukuran drop nol); **termasuk** jasa angkut pihak ketiga, **tidak** termasuk biaya saluran, garansi, dan gaji awak. |
| L3.OPS36.JAM_AWAK_UNIT | Jam awak per unit ditangani muat dan kirim (K-15b) = Σ(trip × jam per trip) ÷ Σ unit ditangani aktivitas `muat dan kirim` semua produk (K-21, sudah berbobot), **bukan** ÷ unit terkirim; satu angka untuk semua produk; **tidak** termasuk jam orang aktivitas lain. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya gudang dan upah layan dicatat di akun SDM, penyusutan, dan pool; biaya layan yang dibebankan ke beban pokok laporan tidak punya akun sendiri, dan akun HPP hanya memuat barang. Rabat, klaim saat terima, dan kompensasi tidak punya akun laba rugi (masuk akun persediaan). **Hubungan kontrol TB:** jumlah semua akun neraca nol; jumlah semua akun laba rugi = minus laba bersih kumulatif sejak Januari (K-100) + saldo akun IDLE. IDLE satu-satunya akun yang mencatat ulang biaya tanpa akun lawan, karena biaya kapasitas menganggur sudah ada di akun SDM, penyusutan, dan pool. Paket ini satu engine; semua akun engine diisi E1 saja, tanpa eliminasi.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| PENJ_DAGANG | pendapatan kotor semua produk dan kanal (K-10); kredit |
| POTONGAN, PROMO_RAFAKSI, RETUR | K-11, K-12, K-13; debit |
| BIAYA_SALURAN | K-15 |
| KIRIM_BBM, KIRIM_PERAWATAN, KIRIM_TOL, KIRIM_JASA | butir 4, 5, 6, 7 K-15a, jumlah kanal |
| BEBAN_GARANSI | beban garansi semua produk (K-15c); debit |
| JUAL_KHUSUS | nol |
| GDG_LISTRIK, GDG_AIR, GDG_PEML_ALAT | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29a) |
| GDG_PEML_BANG, GDG_KEAMANAN, GDG_MUTU, GDG_ASURANSI | pool 7 sampai 10 |
| IDLE | beban kapasitas menganggur (K-31); hanya Maret |
| HPP | beban pokok barang terjual semua produk (K-28), tanpa biaya layan |
| RUSAK_RETUR, SUSUT_SELISIH, AFKIR | K-28 (AFKIR hanya komponen) |
| BEBAN_NRV | beban (pemulihan) penurunan nilai (K-28a), jumlah kumulatif; di masukan ini kredit di ketiga bulan |
| BEBAN_KLAIM_TOLAK | klaim ditolak semua prinsipal (K-28c); debit |
| PENGURANG_PRINSIPAL | − (insentif + klaim barang rusak) semua produk (K-28b); kredit |
| BEBAN_BUNGA_STOK | bunga pembiayaan persediaan (K-28d) |
| VARIANS_GUDANG, PDPT_JASA, HPP_JASA | nol |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | kelima kelompok (K-51 sampai K-55) |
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
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | nol (selisih kurs pembelian ada di harga perolehan, K-26) |
| PPN_MASUK, PPH25 | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) dan jumlah PPh 25 dibayar sejak Januari; debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit); PIUTANG_PRINSIPAL dan UM_PRINSIPAL dari K-28c; UTANG_PEMBIAYAAN dari K-28d; UM_JUAL = jumlah uang muka pelanggan; UM_BELI = uang muka pemasok |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** titik pesan ulang, hari stok, harga neto dan margin per unit, biaya kirim per unit, muatan per trip, penjualan hilang karena pemenuhan, komitmen pembelian terbuka, bagian variabel beban pokok, upah dan overhead variabel per produk, biaya layan per unit, kontribusi per unit, semua cek kapasitas (unit, jam alat, jam orang, ruang), cek pemenuhan, cek muatan, cek mutasi persediaan, cek klaim, dan cek alokasi.

**Memo lapis khusus** (dihitung, tidak masuk laporan; semuanya per bulan):
- Penjualan rata-rata per hari per produk = unit terjual (K-10) ÷ hari kalender. Hari stok per produk = stok akhir unit ÷ penjualan rata-rata per hari (nol bila penjualan nol). Usulan unit beli = unit dibeli (K-25). Titik pesan ulang per produk = unit terjual × (hari tunggu + hari pengaman dasar + hari tambahan) ÷ hari kalender (tanpa hari siklus). Hari pengaman total = dasar + tambahan (K-25).
- Nilai bersih mengejar target per produk = harga perolehan (K-26) × Σ(porsi prinsipal × persen rabat prinsipal) − biaya rata-rata (K-28) × (bunga pembiayaan setahun ÷ 12 × hari stok tambahan ÷ hari kalender + persen penghapusan).
- Komitmen pembelian terbuka = Σ produk (nilai pembelian × hari tunggu) ÷ hari kalender.
- Harga PO rupiah per produk = harga USD × kurs acuan PO; landed PO = harga PO rupiah × (1 + bea) + angkut impor; selisih kurs bayar per unit = harga USD × (kurs bulan itu − kurs acuan PO) (Februari server dan penyimpanan 7.000 × 250 = 1,75 juta per unit). Ketiganya memo; harga perolehan yang dipakai adalah K-26. Landed cost per unit = harga perolehan K-26 (biaya masuk lain nol).
- Persen selisih terima, unit diklaim saat terima, rabat per unit dibeli (= rabat ÷ unit dibeli) dan harga beli neto (= harga perolehan − rabat per unit), nilai unit masuk (= unit layak × harga perolehan), nilai stok lama (= saldo persediaan × porsi umur lama), susut dan rusak per unit terjual, nilai susut + rusak + penghapusan, kerugian rusak setelah klaim, penyisihan total, persediaan total, beban pokok barang total, biaya rata-rata per unit (= K-28).
- Insentif per unit (= MDF + backend × unit terjual kanal `proyek special bid` ÷ unit terjual semua kanal, K-28b), kompensasi per unit (= selisih harga × porsi berhak), pencapaian target dan persen rabat per prinsipal (K-27), klaim ditolak per prinsipal (= K-28c).
- Kebocoran per unit per produk = (beban susut + beban rusak retur + penghapusan + **perubahan** saldo penyisihan bulan itu + Σ prinsipal klaim ditolak × porsi pembelian + beban garansi) ÷ unit terjual (nol bila penjualan nol). Perubahan saldo penyisihan = saldo penyisihan produk itu akhir bulan itu − akhir bulan lalu (K-28a; Januari terhadap saldo awal), boleh negatif; bukan saldonya.
- Harga jual neto per unit per produk = Σ kanal pendapatan neto ÷ unit terjual; margin kotor per unit = harga jual neto − biaya rata-rata (K-28). Volume jual per produk = unit terjual.
- Porsi pendapatan per kanal = pendapatan neto kanal ÷ pendapatan neto semua kanal; penjualan tertunda karena pesanan tertahan = Σ kanal [Σ produk (unit dipesan × harga jual K-10) × porsi pesanan ditahan kanal]; fill rate per produk = unit terjual ÷ Σ kanal unit dipesan.
- Drop size per kanal = ukuran drop (K-15a); utilisasi muatan = muatan per trip ÷ kapasitas muat; biaya kirim per drop = biaya pengiriman kanal ÷ titik antar; biaya pengiriman total; volume terealisasi per kanal = unit terkirim kanal; beban kirim dan garansi = biaya pengiriman total + beban garansi total.
- Pendapatan neto total, piutang usaha total (= Σ saldo piutang kanal K-90, sebelum cadangan), utang usaha prinsipal (= saldo utang usaha K-91), piutang rabat (= Σ piutang prinsipal), nilai klaim per prinsipal (= klaim terhitung), klaim terbuka per prinsipal (= piutang prinsipal), pendapatan dari prinsipal per unit (= (rabat + insentif) ÷ unit terjual).
- Siklus kas per kanal = hari stok rata-rata tertimbang unit terjual [Σ produk (stok akhir unit ÷ unit terjual × hari kalender × unit terjual) ÷ Σ unit terjual] + hari piutang kanal − hari utang bahan.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai (cek lapis khusus tidak dijaga status bulan, jadi nilainya tidak nol di bulan BP; abaikan): stok opname, rabat dan klaim diterima, nilai faktur prinsipal, sell-out menurut nomor seri, beban pokok menurut kartu seri, saldo persediaan menurut buku besar, tujuh pembanding biaya gudang di K-36.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.OPS36.STOK_OPNAME, L3.OPS36.RABAT_DITERIMA, L3.OPS36.NILAI_FAKTUR_PRINSIPAL, L3.OPS36.SELL_OUT_SERI, L3.OPS36.HPP_KOTOR_SERI, L2.E1.STOK_AKTUAL_GL.
Input memo: L3.OPS36.KURS_ACUAN_PO (lihat K-26).

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E1` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| produk `p` | E1 | `laptop dan desktop`, `server dan penyimpanan`, `komponen`, `perangkat jaringan` | K-10; satuan unit |
| kanal `c` | E1 | `reseller`, `proyek special bid`, `system integrator` | K-10, K-15a; backend special bid (K-28b) hanya atas anggota bernama persis `proyek special bid`; komponen tidak dijual ke `proyek special bid` (unit dipesan kosong) |
| prinsipal `r` | E1 | `prinsipal perangkat`, `prinsipal jaringan` | K-27, K-28c |
| aktivitas `s` | E1 | `terima`, `simpan`, `ambil dan kemas`, `muat dan kirim`, `retur`; atribut `L2.E1.BASIS_UPAH` = `BORONG`, `BULANAN`, `JAM`, `BULANAN`, `JAM` | K-20 sampai K-22, K-52; jam awak K-15b masuk ke anggota bernama persis `muat dan kirim` |
| lini jasa `v` | E1 | tidak ada anggota (`anggota.csv` tidak memuat dimensi `v`) | K-17; seluruh blok jasa kosong |
| pool `g` | E1 | `SDM tidak langsung`, `staf gudang dan toko`, `penyusutan`, `listrik`, `air dan utilitas`, `pemeliharaan alat`, `pemeliharaan bangunan`, `keamanan dan kebersihan`, `mutu dan opname`, `asuransi persediaan` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `rak dan alat angkut gudang` (`PABRIK`), `rak gudang tambahan` (`PABRIK`; belanja Jan dan Feb, siap Feb), `kendaraan operasional lama` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `kantor cabang penjualan`, atribut `L1.12.TUJUAN_SEWA=JUAL` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E1.PRODUK, L2.E1.KANAL, L2.E1.PRINSIPAL, L2.E1.AKTIVITAS, L2.E1.LAYANAN, L2.E1.POOL (lewat `anggota.csv` lingkup E1); L3.OPS36.PRODUK, L3.OPS36.KANAL, L3.OPS36.PRINSIPAL, L3.OPS36.AKTIVITAS (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Dua nama anggota engine dirujuk lapis khusus secara langsung dan harus tertulis persis: aktivitas `muat dan kirim` (K-15b) dan kanal `proyek special bid` (backend special bid, K-28b). Selain itu yang wajib persis adalah nilai atribut basis upah (`JAM`, `BORONG`, `BULANAN`), nama kelompok `k`, tujuan `u`, dan jenis fasilitas.
- Urutan pool menentukan basis alokasi (K-29).
- Isian teks lain: status `BP`; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini **tidak ada** pembagi dijaga yang bernilai nol di pos laporan. Daftarnya: ukuran drop, titik antar per rute, dan kapasitas muat (K-15a), jumlah unit ditangani `muat dan kirim` (jam awak, K-15b), unit terjual tiap produk (insentif per unit, K-28b), target sell-in tiap prinsipal (K-27), jam tersedia, kapasitas unit, dan jam orang tersedia tiap aktivitas (K-22; jam alat aktivitas `retur` nol tetapi itu pembilang), kapasitas ruang (K-23), jumlah jam alat (K-29a), jumlah basis tiap pool (K-32), dan stok lalu + unit layak tiap produk (K-28); untuk memo: unit terjual, unit dibeli, titik antar, unit dipesan, dan pendapatan neto total. Pasangan komponen × proyek special bid bernilai nol di semua pos per pasangan (volume, pendapatan, retur), tanpa pembagi nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol: faktor terima tiap produk (K-25); kapasitas normal (K-31); jumlah jam orang semua produk (K-33); hari kalender; umur aset dan masa sewa (K-62, K-64).
