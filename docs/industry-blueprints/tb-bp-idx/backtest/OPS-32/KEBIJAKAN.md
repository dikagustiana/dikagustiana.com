# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-32 (jaringan toko elektronik dan gadget dengan satu gudang pusat: beli dari distributor, simpan, kirim ke toko, jual tunai atau cicilan, ditambah jasa servis, garansi tambahan, dan pemasangan)

Paket: lapis 1 umum, engine E1 (perdagangan dan distribusi: beli, simpan, layani, jual barang), lapis khusus OPS-32 (permintaan dari unit per toko × jumlah toko, harga daftar dan diskon per cara bayar, rabat target distributor, price protection dan penurunan harga model lama sebagai dasar penyisihan, jasa pendukung dari attach rate dengan teknisi sebagai jumlah orang penjualan, beban garansi dari unit servis × biaya kirim, MDR dan subsidi cicilan sebagai beban metode bayar).
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03 dan OPS-31. Kebijakan lapis umum yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E1 dan lapis khusus OPS-32. Urutan hitung yang aman: B (penjualan, jasa, garansi, metode bayar, pengiriman, dan jumlah teknisi), D (pembelian dan persediaan, butuh unit terjual B), C (kapasitas, butuh unit dibeli dan stok akhir D), H (SDM, butuh jam orang C dan jumlah teknisi B), I dan J (aset, sewa), E (pool dan beban pokok), lalu F sampai N.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan barang adalah **unit** (satu perangkat); satuan jasa adalah **unit jasa** (satu paket servis, garansi, atau pemasangan). Tidak ada pembulatan di langkah antara (unit, unit jasa, trip, jam, dan jumlah teknisi boleh pecahan); hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga beli, ongkos masuk, tarif jasa, suku cadang, dan tarif angkut adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Target stok memakai penjualan bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral). Isian berperiode menimpa isian `*` untuk bulan itu saja.

**K-05† Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (di masukan: 5, 4, 5, jadi 26, 24, 26). Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan. Hari kerja hanya dipakai kapasitas gudang pusat (K-20, K-22). Hari kalender dipakai target stok, saldo berbasis hari, dan penjualan harian.
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians biaya gudang dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya (inflasi 0,4%, 0,6%, 0,5%; kenaikan upah 5% di Januari). Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah 5% yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), pool gudang tunai dasar dan ketiga tarif pool (K-29, K-29a), harga BBM dan perawatan armada per km (K-15a), dan suku cadang per unit jasa (K-14a).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan (K-52).
- Tidak diindeks (nilai nominal bulan itu): harga jual daftar, tarif jasa, harga beli, ongkos masuk, tarif jasa angkut, tol per trip, insentif per unit, price protection dan penurunan harga per unit, biaya kirim servis garansi, subsidi cicilan per unit, uang muka distributor, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong (di masukan ini kosong). Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual terpenuhi (SKEN_VOL); harga jual daftar dan tarif jasa pendukung (SKEN_HARGA); harga beli per unit, **tidak** termasuk ongkos masuk (SKEN_BAHAN); BBM armada dan pool listrik, bagian dasar maupun bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga beli dalam USD dan bea masuk kosong di paket ini (K-17). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada masukan ini seluruhnya kosong.
Input: L1.1.KURS, L2.E1.HARGA_USD, L2.E1.BEA_PCT, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Penjualan toko, jasa pendukung, garansi, metode bayar, dan pengiriman

Kanal `c` adalah **cara bayar**: `tunai dan kartu`, `cicilan lewat pembiayaan`, `cicilan kartu bank`. Semua toko menjual lewat ketiga kanal; jumlah toko tidak dipecah per kanal.

**K-10 Permintaan, pemenuhan, volume jual, dan pendapatan kotor.** Pendapatan diakui pada bulan barang terjual di toko. Tidak ada pendapatan diterima di muka selain uang muka pelanggan lapis umum (K-93).
1. Permintaan per produk × kanal = unit terjual per toko untuk produk × kanal itu × jumlah toko bulan itu. Jumlah toko satu angka untuk semua kanal: 8 (Januari), 9 (Februari dan Maret). Unit per toko diisi per bulan untuk setiap produk × kanal (turun di Maret). Contoh ponsel, tunai dan kartu, Januari: 95 × 8 = 760.
2. Tingkat pemenuhan per produk × kanal diisi langsung di engine (0,94 sampai 0,98; satu angka untuk ketiga bulan).
3. Volume terpenuhi = permintaan × tingkat pemenuhan. Volume jual = volume terpenuhi × (1 + skenario volume). Inilah "unit terjual" atau "unit dikirim", **sebelum** retur. Contoh di atas: 760 × 0,98 = 744,8.
4. Harga jual = harga daftar per produk × kanal × (1 + skenario harga). Harga daftar ponsel diisi per bulan (turun 200.000 sejak Februari) dan televisi dan audio per bulan (turun 300.000 di Maret); peralatan rumah tangga dan komputer dan aksesoris satu harga untuk ketiga bulan.
5. Pendapatan kotor = volume jual × harga jual.
6. Unit terjual per produk = jumlah volume jual atas semua kanal. Unit dikirim per kanal = jumlah volume jual atas semua produk.

Input: L3.OPS32.JUMLAH_TOKO, L3.OPS32.UNIT_PER_TOKO_MODEL (hasil butir 1 mengisi L2.E1.VOL_PESAN; jangan mengisi L2.E1.VOL_PESAN), L2.E1.PEMENUHAN, L3.OPS32.HARGA_DAFTAR (mengisi L2.E1.HARGA; jangan mengisi L2.E1.HARGA).

**K-11 Potongan penjualan (diskon pelanggan).** Potongan = pendapatan kotor × persen diskon pelanggan produk × kanal itu. Di masukan: 3% untuk `tunai dan kartu` dan 1% untuk `cicilan kartu bank`, untuk keempat produk; kanal `cicilan lewat pembiayaan` kosong (nol). Potongan mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: L3.OPS32.DISKON_PELANGGAN (mengisi L2.E1.DISKON_PCT; jangan mengisi L2.E1.DISKON_PCT).

**K-12 Promo.** Promo = (pendapatan kotor − potongan) × persen promo, per produk × kanal, diisi langsung di engine hanya untuk tiga pasangan: ponsel di `tunai dan kartu` 2%, televisi dan audio di `tunai dan kartu` 1%, komputer dan aksesoris di `cicilan kartu bank` 1,5%. Pasangan lain nol. Promo mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: L2.E1.PROMO_PCT.

**K-13 Retur penjualan.**
- Tingkat retur per produk × kanal diisi langsung di engine untuk semua dua belas pasangan (0,4% sampai 1,2%).
- Nilai retur = (pendapatan kotor − potongan − promo) × tingkat retur, per produk × kanal, diakui pada bulan penjualan. Mengurangi pendapatan dan dasar PPN.
- Unit retur per produk = jumlah atas kanal dari (volume jual kanal itu × tingkat retur kanal itu).
- Unit retur layak = unit retur × porsi retur layak jual (satu porsi per produk untuk semua kanal: 60%, 50%, 60%, 70% untuk ponsel, televisi dan audio, peralatan rumah tangga, komputer dan aksesoris); unit ini **kembali ke stok** (K-25). Unit retur rusak = unit retur − unit retur layak; nilainya dibebankan (K-28).

Input: L2.E1.RETUR_PCT, L2.E1.LAYAK_PCT.

**K-14 Pendapatan neto barang.** Per produk × kanal = pendapatan kotor − potongan − promo − retur. Pendapatan neto per kanal (jumlah atas produk) adalah dasar piutang (K-90), dasar PPN keluaran barang (K-80), dan dasar MDR (K-15). Pendapatan neto per produk (jumlah atas kanal) adalah dasar persen garansi (K-14b).

**K-14a Jasa pendukung (servis berbayar, garansi tambahan, pemasangan dan aksesoris).** Per lini jasa:
1. Volume jasa (unit jasa) = attach rate lini itu × **jumlah unit terjual semua produk dan kanal** bulan itu (K-10, setelah skenario volume, **sebelum** retur). Attach rate: servis 4%, garansi tambahan 15%, pemasangan 20%.
2. Pendapatan jasa = volume jasa × tarif paket × (1 + skenario harga). Tarif paket 250.000; 350.000; 150.000. Tidak diindeks.
3. Beban pokok jasa = volume jasa × suku cadang per unit jasa × indeks inflasi. Suku cadang 90.000; 60.000; 70.000 pada harga Desember 2026. Beban pokok jasa **hanya bahan**; gaji teknisi dihitung lapis umum (K-18, K-50).

Pendapatan jasa masuk pendapatan bersih (K-16) dan **seluruhnya** dasar PPN keluaran (K-80, tanpa porsi kena PPN). Pendapatan jasa **tidak** menimbulkan piutang (dianggap diterima tunai bulan itu, K-90) dan tidak masuk dasar MDR, subsidi, atau garansi. Beban pokok jasa masuk beban pokok penjualan (K-37), dibayar tunai bulan itu, dan **tidak** masuk dasar PPN masukan, utang lain-lain, maupun akrual.
Input: L3.OPS32.ATTACH_RATE (hasil butir 1 mengisi L2.E1.VOL_JASA; jangan mengisi L2.E1.VOL_JASA), L3.OPS32.TARIF_PAKET (mengisi L2.E1.TARIF_JASA; jangan mengisi L2.E1.TARIF_JASA), L3.OPS32.SUKU_CADANG_UNIT (mengisi L2.E1.BIAYA_JASA_UNIT; jangan mengisi L2.E1.BIAYA_JASA_UNIT).

**K-14b Beban garansi.** Per produk:
1. Persen garansi = (unit masuk servis garansi bulan itu × biaya kirim ke pusat servis per unit) ÷ pendapatan neto produk itu (jumlah atas kanal, K-14). Pembagi ini tidak dijaga; pada masukan ini tidak nol.
2. Beban garansi = pendapatan neto produk × persen garansi. Hasilnya sama dengan unit servis garansi × biaya kirim per unit. Contoh ponsel Januari: 25 × 75.000 = 1.875.000.

Unit servis garansi adalah jumlah unit per bulan (diisi per bulan per produk), **bukan** per unit terjual; biaya kirim per unit tidak diindeks. Beban garansi masuk beban penjualan engine (K-44), dasar PPN masukan (K-81), dan utang lain-lain (K-92); tidak masuk akrual.
Input: L3.OPS32.UNIT_SERVIS_GARANSI, L3.OPS32.KIRIM_SERVIS_UNIT (hasil butir 1 mengisi L2.E1.GARANSI_PCT; jangan mengisi L2.E1.GARANSI_PCT).

**K-15 Biaya metode bayar: MDR dan subsidi cicilan.**
- Biaya saluran (MDR) per kanal = pendapatan neto kanal itu (K-14) × persen MDR kanal itu: `tunai dan kartu` 0,7%, `cicilan kartu bank` 2,5%, `cicilan lewat pembiayaan` kosong (nol).
- Beban penjualan khusus (subsidi cicilan) per kanal = unit dikirim kanal itu (K-10, sebelum retur) × subsidi cicilan per unit: `cicilan lewat pembiayaan` 150.000, `cicilan kartu bank` 100.000, `tunai dan kartu` kosong (nol). Tidak diindeks.

Keduanya disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66). Porsi uang muka pelanggan cicilan hanya dipakai pos memo tagihan pembiayaan (O.3) dan tidak mengubah angka laporan mana pun.
Input: L3.OPS32.MDR_PCT (mengisi L2.E1.KOMISI_SALURAN_PCT; jangan mengisi L2.E1.KOMISI_SALURAN_PCT), L3.OPS32.SUBSIDI_CICILAN_UNIT (hasil kalinya mengisi L2.E1.BEBAN_JUAL_LAIN; jangan mengisi L2.E1.BEBAN_JUAL_LAIN), L3.OPS32.UANG_MUKA_PCT (memo).

**K-15a Biaya pengiriman dari gudang pusat.** Dihitung per kanal, tanpa pembulatan di langkah mana pun (titik antar dan trip boleh pecahan). Semua isian blok ini diisi langsung di engine:
1. Titik antar = unit dikirim kanal ÷ unit per titik antar (2,5; 2; 2,5). Bila unit per titik antar kosong, titik antar nol.
2. Trip armada sendiri = yang **lebih besar** dari dua hitungan: (titik antar × porsi armada sendiri ÷ titik antar per trip) dan (unit dikirim kanal × porsi armada sendiri ÷ kapasitas muat per trip dalam unit). Titik antar per trip 10 dan kapasitas muat 40 unit untuk ketiga kanal; porsi armada sendiri 0,7; 0,7; 0,6. Hitungan yang pembaginya nol bernilai nol. Di masukan ini hitungan titik antar selalu yang lebih besar.
3. Jarak tempuh = trip × km per trip (25; 30; 25).
4. BBM = jarak tempuh × liter per km (0,12) × harga BBM per liter (10.000, satu angka untuk semua kanal) × indeks inflasi × (1 + skenario energi).
5. Perawatan armada = jarak tempuh × perawatan per km (900) × indeks inflasi.
6. Biaya trip lain (tol, parkir) = trip × biaya per trip (5.000). Tidak diindeks.
7. Jasa angkut pihak ketiga = unit dikirim kanal × (1 − porsi armada sendiri) × tarif jasa angkut per unit (35.000). Tidak diindeks.
8. Biaya pengiriman kanal = BBM + perawatan + biaya trip lain + jasa angkut.

Biaya pengiriman disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tidak masuk akrual. Gaji awak dan sopir tidak dihitung di sini; jam orang aktivitas `muat dan kirim` diisi langsung di engine per produk (K-22) dan aktivitas itu berbasis upah BULANAN (K-52).
Input: L2.E1.UKURAN_DROP, L2.E1.PORSI_SENDIRI, L2.E1.DROP_TRIP, L2.E1.KAP_MUAT, L2.E1.KM_TRIP, L2.E1.LITER_KM, L2.E1.HARGA_BBM, L2.E1.PERAWATAN_KM, L2.E1.TOL_TRIP, L2.E1.TARIF_ANGKUT.

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto barang semua produk dan kanal (K-14) + pendapatan jasa semua lini (K-14a) − penjualan ke kanal internal (nol, K-17).

**K-17 Blok yang tidak dipakai bisnis ini.** Semuanya netral bila kosong:
- kanal transfer internal antar-engine;
- pembelian dalam valuta asing dan bea masuk;
- biaya masuk per unit di luar ongkos masuk, biaya proses yang dikapitalisasi, dan susut proses (K-25, K-26).

Input (semuanya kosong): L2.E1.PORSI_INTERNAL, L2.E1.BIAYA_MASUK_UNIT, L2.E1.BIAYA_PROSES_UNIT, L2.E1.SUSUT_PROSES_PCT.

**K-18 Teknisi sebagai jumlah orang penjualan.** Jumlah teknisi = jumlah atas lini jasa dari (volume jasa K-14a × jam teknisi per unit jasa) ÷ jam kerja per teknisi per bulan (173); nol bila jam per teknisi kosong. Jam teknisi per unit jasa: servis 2; garansi tambahan 0,3; pemasangan 1. Hasilnya pecahan (sekitar 4,69; 4,90; 4,33 orang) dan **tidak dibulatkan**. Angka ini menjadi **jumlah orang khusus** kelompok JUAL (K-50); teknisi digaji dengan gaji pokok dan tunjangan kelompok JUAL (K-51 sampai K-55) dan biayanya disajikan di beban penjualan, **bukan** di beban pokok jasa.
Input: L3.OPS32.JAM_TEKNISI, L3.OPS32.JAM_TEKNISI_BULAN (hasilnya mengisi L1.9.HC_KHUSUS kelompok JUAL; jangan mengisi L1.9.HC_KHUSUS JUAL).

---

## C. Kapasitas dan kegiatan gudang pusat

**K-20 Jam tersedia dan kapasitas aktivitas.** Per aktivitas:
- jam tersedia = hari kerja (K-05) × shift per hari × jam efektif per shift × jumlah lini × (1 − persen henti). Persen henti kosong (aktivitas `simpan` dan `retur`) berarti nol;
- kapasitas unit per bulan = jam tersedia × kapasitas unit per jam per lini.

Di masukan ini semua aktivitas satu shift 8 jam; `ambil dan kemas` dua lini, lainnya satu lini.
Input: L2.E1.SHIFT, L2.E1.JAM_SHIFT, L2.E1.LINI, L2.E1.HENTI_PCT, L2.E1.KAP_JAM.

**K-21 Unit yang ditangani.** Per produk × aktivitas = unit dibeli bulan itu (K-25, **sebelum** dikurangi selisih terima) × bobot arus masuk aktivitas + unit terjual produk (K-10, sebelum retur) × bobot arus keluar aktivitas + unit retur produk (K-13, seluruh retur: layak dan rusak) × bobot arus retur aktivitas. Bobot adalah porsi arus yang melewati aktivitas itu; aktivitas yang tidak menangani suatu arus bobotnya kosong. Di masukan ini: `terima` dan `simpan` menangani arus masuk penuh; `ambil dan kemas` dan `muat dan kirim` arus keluar penuh; `retur` arus retur penuh dan `simpan` setengah arus retur.
Input: L2.E1.BOBOT_MASUK, L2.E1.BOBOT_KELUAR, L2.E1.BOBOT_RETUR.

**K-22 Jam alat, jam orang, dan utilisasi.**
- Jam alat per aktivitas = jumlah atas produk dari (unit ditangani × jam alat per unit). Jam orang per aktivitas dihitung sama dengan jam orang per unit. Kedua isian per unit diisi langsung di engine per produk × aktivitas; jam alat per unit aktivitas `retur` kosong (nol).
- Jam alat **per produk** dan jam orang **per produk** = jumlah yang sama atas semua aktivitas.
- Kebutuhan operator aktivitas = orang per lini per shift × jumlah lini × shift per hari. Jam orang tersedia = kebutuhan operator × jam efektif per shift × hari kerja (tanpa faktor henti).
- Utilisasi aktivitas = yang **terbesar** dari tiga rasio: jam alat ÷ jam tersedia; jumlah unit ditangani semua produk ÷ kapasitas unit per bulan; jam orang ÷ jam orang tersedia. Rasio yang pembaginya nol bernilai nol. Nilainya boleh di atas 1.
- Utilisasi penentu = utilisasi tertinggi di antara aktivitas (di masukan ini `ambil dan kemas` di ketiga bulan: sekitar 0,867; 0,981; 0,800).

Jumlah pekerja harian hanya dipakai cek kecukupan operator (memo).
Input: L2.E1.JAM_MESIN_UNIT, L2.E1.JAM_ORANG_UNIT, L2.E1.ORANG_PER_LINI, L2.E1.HC_HARIAN.

**K-22a Shift tambahan.** Engine E1 **tidak punya** blok shift tambahan: tidak ada shift cadangan, tidak ada biaya shift, dan tidak ada pembulatan ke atas. Kapasitas hanya dari shift dasar (K-20). Utilisasi di atas 1 tidak menimbulkan biaya apa pun; ia hanya memunculkan cek kapasitas (memo).

**K-23 Ruang simpan.** Ruang terpakai per produk = stok **akhir** bulan itu dalam unit (K-25) × ruang per unit (diisi langsung di engine). Utilisasi ruang = jumlah ruang terpakai semua produk ÷ kapasitas ruang gudang (diisi langsung di engine, 900); bila kapasitas ruang nol, utilisasi ruang nol. Utilisasi ruang (sekitar 0,446; 0,451; 0,393) lebih rendah daripada utilisasi penentu aktivitas, jadi tidak menentukan faktor serap (K-31), tetapi tetap harus dibandingkan.
Input: L2.E1.RUANG_UNIT, L2.E1.KAP_RUANG.

---

## D. Pembelian dari distributor, persediaan, dan klaim distributor

Di engine dan lapis khusus, "prinsipal" berarti distributor. Anggota dimensi `r`: `distributor utama` dan `distributor pendukung`.

**K-24 Susut dan penghapusan (unit).** Unit susut (selisih opname) = stok unit **akhir bulan lalu** × persen selisih opname (ponsel 0,2%; televisi dan audio 0,1%; peralatan rumah tangga 0,1%; komputer dan aksesoris 0,3%). Unit dihapus = stok unit akhir bulan lalu × persen penghapusan yang diisi langsung di engine (ponsel 0,1%, komputer dan aksesoris 0,2%; produk lain nol).
Input: L3.OPS32.SELISIH_OPNAME_PCT (mengisi L2.E1.SUSUT_PCT; jangan mengisi L2.E1.SUSUT_PCT), L2.E1.HAPUS_PCT.

**K-25 Rencana pembelian dan stok unit.**
- Hari pengaman **tidak diisi langsung** = hari pengaman dasar + hari stok tambahan (hari stok tambahan hanya diisi untuk Februari: ponsel 3, peralatan rumah tangga 2).
- Target stok akhir (unit) = unit terjual produk **bulan berikut** (K-03) × (hari waktu tunggu + hari siklus pesan + hari pengaman) ÷ hari kalender **bulan itu**. Hari waktu tunggu, siklus, dan pengaman memakai isian bulan itu.
- Kebutuhan unit layak = unit terjual − unit retur layak + unit dihapus + unit susut + target stok akhir − stok akhir bulan lalu, **minimal nol**.
- Persen selisih terima **tidak diisi langsung** = persen rusak saat terima + persen kurang saat terima.
- Faktor terima = (1 − persen selisih terima) × (1 − persen susut proses). Susut proses kosong (K-17), jadi faktor terima = 1 − persen selisih terima.
- Unit dibeli = kebutuhan unit layak ÷ faktor terima. Tidak dibulatkan.
- Unit layak masuk stok = unit dibeli × faktor terima (sama dengan kebutuhan unit layak). Unit diklaim saat terima = unit dibeli × persen selisih terima.
- Stok akhir (unit) = stok akhir bulan lalu + unit layak masuk stok − unit terjual + unit retur layak − unit susut − unit dihapus.

Input: L3.OPS32.LEAD_TIME_PRINSIPAL (mengisi L2.E1.LEAD_TIME), L3.OPS32.SIKLUS_PESAN_SKU (mengisi L2.E1.SIKLUS_PESAN), L3.OPS32.HARI_PENGAMAN_DASAR, L3.OPS32.HARI_STOK_TAMBAH (jumlahnya mengisi L2.E1.PENGAMAN), L3.OPS32.RUSAK_TERIMA_PCT, L3.OPS32.KURANG_TERIMA_PCT (jumlahnya mengisi L2.E1.SELISIH_TERIMA_PCT). Jangan mengisi L2.E1.LEAD_TIME, L2.E1.SIKLUS_PESAN, L2.E1.PENGAMAN, dan L2.E1.SELISIH_TERIMA_PCT.
Saldo awal: stok unit per produk (L2.E1.STOK_UNIT di `saldo_awal.csv`).

**K-26 Harga perolehan dan nilai pembelian.**
- Harga perolehan per unit dibeli = harga beli per unit (diisi langsung di engine; ponsel 2.550.000 di Januari dan 2.400.000 sejak Februari, televisi dan audio 4.600.000; 4.600.000; 4.650.000, peralatan rumah tangga 2.650.000, komputer dan aksesoris 6.100.000) × (1 + skenario bahan) + ongkos masuk per unit (diisi langsung di engine: 5.000; 40.000; 35.000; 15.000) + biaya masuk lain per unit (kosong) + biaya proses per unit (kosong). Tidak diindeks inflasi. Contoh ponsel Februari: 2.400.000 + 5.000 = 2.405.000.
- Nilai pembelian per produk = unit dibeli × (harga perolehan − biaya proses per unit) = unit dibeli × harga perolehan. Biaya proses dikapitalisasi = nol.

Nilai pembelian menambah persediaan (K-28). "Pembelian barang dagang" yang dipakai PPN masukan (K-81) dan utang usaha (K-91) adalah **nilai pembelian + biaya proses dikapitalisasi (nol)**, bruto sebelum klaim saat terima, rabat, dan price protection.
Input: L2.E1.HARGA_LOKAL, L2.E1.ONGKOS_MASUK.

**K-27 Pengurang nilai persediaan dari distributor.** Tiga pos, per produk, semuanya mengurangi nilai persediaan pada bulan itu:
- Persen rabat per distributor **tidak diisi langsung** = pencapaian target beli × tarif rabat atas pencapaian (distributor utama 1,05 × 2% = 2,1%; distributor pendukung 0,9 × 1% = 0,9%). Pencapaian di atas 1 tidak dipotong dan pencapaian di bawah 1 tetap memberi rabat.
- Rabat pembelian = nilai pembelian produk (K-26) × jumlah atas distributor dari (porsi pembelian produk itu dari distributor × persen rabat distributor itu). Porsi pembelian (diisi langsung di engine): ponsel 80% utama dan 20% pendukung; televisi dan audio 100% utama; peralatan rumah tangga 60% utama dan 40% pendukung; komputer dan aksesoris 100% pendukung.
- Klaim saat terima = unit diklaim saat terima (K-25) × (harga perolehan per unit − biaya proses per unit) (K-26). Biaya proses sendiri tidak ditagihkan ke distributor. Di masukan ini biaya proses per unit kosong (nol), jadi klaim = unit diklaim × harga perolehan.
- Price protection = stok unit akhir **bulan lalu** × price protection per unit stok bulan itu. Di masukan ini hanya ponsel di Februari (150.000 per unit) dan televisi dan audio di Maret (300.000 per unit).

Input: L3.OPS32.CAPAI_TARGET, L3.OPS32.TARIF_RABAT_TARGET (hasil kalinya mengisi L2.E1.RABAT_BELI_PCT; jangan mengisi L2.E1.RABAT_BELI_PCT), L2.E1.PORSI_PRINSIPAL, L3.OPS32.PP_DITERIMA_UNIT (mengisi L2.E1.PP_UNIT; jangan mengisi L2.E1.PP_UNIT).

**K-28 Persediaan: rata-rata tertimbang bulanan.** Per produk:
- Biaya rata-rata per unit = (saldo Rp akhir bulan lalu + nilai pembelian + biaya proses dikapitalisasi (nol) − klaim saat terima − rabat − price protection) ÷ (stok unit akhir bulan lalu + unit layak masuk stok). Bila pembagi nol, biaya rata-rata nol.
- Beban pokok barang terjual = (unit terjual − unit retur, seluruh retur) × biaya rata-rata.
- Beban barang rusak dari retur = unit retur rusak × biaya rata-rata.
- Beban susut dan selisih persediaan = unit susut × biaya rata-rata.
- Penghapusan persediaan = unit dihapus × biaya rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian + biaya proses dikapitalisasi − klaim saat terima − rabat − price protection − beban pokok barang terjual − beban barang rusak dari retur − beban susut − penghapusan. Hasilnya sama dengan stok unit akhir × biaya rata-rata.

Biaya gudang dan layan (K-34) **tidak** dikapitalisasi ke persediaan. Saldo awal: saldo Rp per produk (L2.E1.SALDO_DAGANG) dan stok unit per produk (L2.E1.STOK_UNIT).

**K-28a Penyisihan penurunan nilai persediaan (model lama).** Per produk:
1. Porsi stok berumur **tidak diisi langsung** = porsi nilai stok melewati batas umur dari lapis khusus (ponsel 8%, televisi dan audio 6%, peralatan rumah tangga 4%, komputer dan aksesoris 12%).
2. Persen selisih biaya terhadap nilai realisasi **tidak diisi langsung** = max(0; penurunan harga per unit − price protection **kumulatif** per unit) ÷ **biaya rata-rata per unit persediaan** bulan itu (K-28), bukan harga perolehan unit yang baru dibeli. Bila biaya rata-rata nol, persen ini nol.
   - Penurunan harga per unit yang diisi adalah penurunan **kumulatif yang masih berlaku** pada bulan itu, bukan tambahan penurunan bulan itu; angkanya dipakai apa adanya dan tidak dijumlahkan antarbulan. Di masukan: ponsel 200.000 di Februari dan Maret; televisi dan audio 300.000 di Maret; komputer dan aksesoris 400.000 setiap bulan; peralatan rumah tangga kosong.
   - Price protection kumulatif per unit = kumulatif akhir bulan lalu + price protection per unit bulan itu (K-27). Isian price protection adalah tambahan bulan itu, jadi dijumlahkan sejak Januari. Kumulatif sebelum Januari 2027 nol (tidak ada saldo pembuka). Ia tidak berkurang ketika stok lama terjual.
   - Contoh pembilang: ponsel Februari 200.000 − 150.000 = 50.000 dan ponsel Maret juga 200.000 − 150.000 = 50.000 (price protection Februari tetap dihitung walau isian Maret kosong); televisi dan audio Maret 300.000 − 300.000 = nol; komputer dan aksesoris 400.000 setiap bulan. Tiap pembilang dibagi biaya rata-rata produk itu pada bulan yang sama.
3. Saldo penyisihan = saldo persediaan Rp akhir bulan itu (K-28) × porsi stok berumur × persen selisih (butir 2).
4. Beban penurunan nilai bulan itu = jumlah saldo penyisihan semua produk akhir bulan itu − jumlah saldo penyisihan akhir bulan lalu (boleh negatif = pemulihan; di masukan ini Januari dan Maret negatif, Februari positif). Beban ini masuk beban pokok penjualan (K-37) dan nonkas. Persediaan di neraca disajikan setelah dikurangi penyisihan (K-94).

Input: L3.OPS32.PORSI_UMUR_LAMA (mengisi L2.E1.USANG_PCT; jangan mengisi L2.E1.USANG_PCT), L3.OPS32.PENURUNAN_HARGA_UNIT (hasil butir 2 mengisi L2.E1.NRV_POTONG_PCT; jangan mengisi L2.E1.NRV_POTONG_PCT).
Saldo awal: L2.E1.PENYISIHAN_SALDO per produk (hanya komputer dan aksesoris, 14.317.580); L3.OPS32.PP_KUM_UNIT per produk (tidak ada di `saldo_awal.csv`, nol).

**K-28b Insentif dan klaim barang rusak (pengurang beban pokok).**
- Insentif distributor = unit terjual produk (K-10, sebelum retur) × insentif per unit terjual (30.000; 60.000; 25.000; 50.000).
- Klaim barang rusak = beban barang rusak dari retur (K-28) × porsi barang rusak yang dapat diklaim (diisi langsung di engine: 80%, 90%, 70%, 60%).

Keduanya mengurangi beban pokok penjualan bulan itu (K-37) dan tidak mengubah nilai persediaan.
Input: L3.OPS32.INSENTIF_TARGET_UNIT (mengisi L2.E1.INSENTIF_UNIT; jangan mengisi L2.E1.INSENTIF_UNIT), L2.E1.KLAIM_RUSAK_PCT.

**K-28c Klaim terhitung per distributor, klaim ditolak, piutang distributor, dan uang muka distributor.**
- Klaim terhitung per distributor = jumlah atas produk dari [(klaim saat terima + klaim barang rusak + insentif + price protection) produk itu × porsi pembelian produk itu dari distributor] + [jumlah atas produk dari (nilai pembelian × porsi pembelian dari distributor)] × persen rabat distributor (K-27). Bagian kedua sama dengan rabat pembelian yang jatuh ke distributor itu.
- Klaim ditolak = klaim terhitung × persen klaim ditolak distributor itu (2% utama, 6% pendukung). Jumlahnya **menambah** beban pokok penjualan (K-37); rabat, insentif, price protection, dan klaim yang sudah dicatat tidak dikoreksi.
- Saldo piutang klaim distributor = (klaim terhitung − klaim ditolak) × hari tagih klaim ÷ hari kalender (45 hari utama, 30 hari pendukung). Saldo ini dihitung ulang setiap bulan; sisanya dianggap diterima atau dipotong tunai bulan itu.
- Uang muka kepada distributor (engine) diisi langsung sebagai **saldo akhir bulan** (distributor utama 150, 250, 100 juta; pendukung kosong, nol); perubahannya arus kas operasi.

Piutang distributor dan uang muka distributor engine adalah "aset operasi lain engine" (K-95). Uang muka pemasok lapis umum (K-93) adalah pos lain.
Input: L2.E1.TOLAK_PCT, L3.OPS32.HARI_TAGIH (mengisi L2.E1.HARI_TAGIH_KLAIM; jangan mengisi L2.E1.HARI_TAGIH_KLAIM), L2.E1.UM_PRINSIPAL.
Saldo awal: L2.E1.PIUTANG_PRINSIPAL dan L2.E1.UM_PRINSIPAL per distributor.

**K-28d Pembiayaan persediaan.** Saldo utang pembiayaan persediaan akhir bulan = jumlah atas produk dari (saldo persediaan Rp akhir bulan itu, K-28, **sebelum** penyisihan × porsi dibiayai); di masukan ini televisi dan audio serta peralatan rumah tangga masing-masing 30%. Bunga bulan itu = saldo utang pembiayaan **akhir bulan lalu** × suku bunga tahunan (10%) ÷ 12. Bunga disajikan di beban keuangan (K-100) dan dibayar tunai; perubahan saldo utang pembiayaan adalah liabilitas modal kerja (K-96), bukan arus pendanaan.
Input: L2.E1.PORSI_DIBIAYAI, L2.E1.BUNGA_STOK_PCT.
Saldo awal: L2.E1.SALDO_PEMBIAYAAN (1.215,78 juta).

---

## E. Upah layan langsung, biaya gudang, dan beban pokok

**K-29 Pool biaya gudang.** Sepuluh pool, dengan sifat dan basis alokasi. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti gudang pusat.

| No | Pool | Isi | Basis alokasi |
|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × porsi biaya bersama | jam orang |
| 2 | Staf gudang dan toko | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama | jam orang |
| 3 | Penyusutan | Penyusutan aset tetap **dan** aset hak guna bertujuan PABRIK × porsi biaya bersama | jam alat |
| 4 | Listrik | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | jam alat |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | jam alat |
| 6 | Pemeliharaan alat | Bagian dasar: dasar × indeks inflasi | jam alat |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | luas per produk |
| 8 | Keamanan dan kebersihan | Dasar × indeks inflasi | luas per produk |
| 9 | Mutu dan opname | Dasar × indeks inflasi | unit terjual per produk (K-10) |
| 10 | Asuransi persediaan | Dasar × indeks inflasi | luas per produk |

Nilai dasar per bulan (diisi langsung di engine): listrik 18 juta, air 3 juta, pemeliharaan alat 5 juta, pemeliharaan bangunan 6 juta, keamanan 15 juta, mutu 4 juta, asuransi persediaan 12 juta. Porsi biaya bersama engine = 1 (paket satu engine; isian ini **wajib 1**, kosong berarti nol). Di masukan ini pool penyusutan hanya berisi penyusutan rak dan alat angkut gudang; sewa toko baru dan perlengkapan toko baru bertujuan JUAL.
Input: L2.E1.POOL_LISTRIK_DASAR, L2.E1.POOL_AIR_DASAR, L2.E1.POOL_PEML_ALAT_DASAR, L2.E1.POOL_PEML_BANG_DASAR, L2.E1.POOL_KEAMANAN_DASAR, L2.E1.POOL_MUTU_DASAR, L2.E1.POOL_ASURANSI_STOK_DASAR, L2.E1.LUAS_PRODUK, L2.E1.PORSI_BERSAMA.

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per **jam alat**, pada harga Desember 2026 (di masukan ini ketiganya diisi: 9.000, 1.500, dan 4.000 per jam alat). Bagian mengikuti kegiatan pool itu = tarif × jumlah jam alat semua produk bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool gudang tunai (pool 4–10), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan ketiga pool dibebankan **langsung** ke produk menurut porsi jam alat produk terhadap jumlah jam alat semua produk, tanpa faktor serap. Bila jumlah jam alat nol, bagian ini nol. Ia menambah biaya gudang per produk (K-32 butir 5).

Input: L2.E1.POOL_LISTRIK_TARIF, L2.E1.POOL_AIR_TARIF, L2.E1.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap. Di masukan ini porsi variabel diisi untuk SDM tidak langsung (20%), listrik (40%), air dan utilitas (50%), dan pemeliharaan alat (40%).
Input: L2.E1.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur.** Utilisasi acuan = yang lebih tinggi antara utilisasi penentu aktivitas (K-22) dan utilisasi ruang (K-23). Faktor serap = yang lebih kecil antara 1 dan (utilisasi acuan ÷ utilisasi kapasitas normal, 0,85). Bagian tetap yang diserap produk = bagian tetap tiap pool × faktor serap. Beban kapasitas menganggur = jumlah bagian tetap semua pool − jumlah yang diserap, **ditambah** (variabel + tetap terserap) pool yang jumlah basisnya atas semua produk nol (tidak terjadi di masukan ini). Disajikan di beban pokok penjualan bulan itu. Di masukan ini hasil bagi di Januari dan Februari di atas 1 sehingga dibatasi menjadi 1 (beban menganggur nol); di Maret faktor serap sekitar 0,941 (beban menganggur sekitar 6,86 juta).
Input: L2.E1.KAP_NORMAL.

**K-32 Urutan dan cara alokasi biaya gudang.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk (jam orang per produk, jam alat per produk, luas per produk, atau unit terjual per produk; lihat tabel K-29). Pool yang jumlah basisnya nol tidak dialokasikan (masuk K-31).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a). Hasilnya **biaya gudang per produk**.

Tidak ada alokasi bertahap antarpool.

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
- \+ klaim ditolak semua distributor (K-28c)
- − insentif distributor dan klaim barang rusak semua produk (K-28b)
- \+ beban pokok jasa semua lini (K-14a)
- \+ varians (nol, K-36).

Klaim saat terima, rabat, dan price protection **tidak** muncul sendiri di beban pokok; pengaruhnya lewat biaya rata-rata (K-28). Biaya pengiriman, MDR, subsidi cicilan, dan garansi ada di beban penjualan, bukan beban pokok. Gaji teknisi ada di beban penjualan (K-18). Bunga pembiayaan persediaan ada di beban keuangan.

---

## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Volume jual (unit dikirim, sebelum retur) per kanal × ongkos kirim per unit kanal itu. Di OPS-32 pos ini **kosong (nol)**: biaya pengiriman dihitung engine (K-15a), dan mengisi keduanya berarti menghitung ganda.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi lapis umum.** Pendapatan neto kanal × persen komisi kanal itu, dibayar tunai tanpa PPN. Di OPS-32 pos ini **kosong (nol)**: MDR dihitung engine sebagai biaya saluran (K-15).
Input: L1.8.KOMISI_PCT (kosong).

**K-42† Promosi.** Dasar promosi × indeks inflasi (dasar 90 juta per bulan). Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan, tidak diindeks. Di OPS-32 **kosong (nol)** untuk semua kanal.
Input: L1.8.LISTING (kosong).

**K-44† Isi beban penjualan.** Pengiriman lapis umum (nol) + komisi lapis umum (nol) + promosi + listing (nol) + biaya SDM kelompok JUAL (pramuniaga dan teknisi, K-18, K-50) + penyusutan aset tetap dan aset hak guna bertujuan JUAL (di masukan ini kendaraan operasional lama di Januari dan Februari, perlengkapan toko baru mulai Februari, dan aset hak guna toko baru mulai Februari) + beban kerugian piutang (K-90; boleh negatif) + beban penjualan engine. Beban penjualan engine = jumlah atas kanal dari (biaya pengiriman K-15a + MDR K-15 + subsidi cicilan K-15) + jumlah atas produk dari beban garansi (K-14b). **Seluruh** beban penjualan engine kena PPN masukan dan masuk utang lain-lain (K-81, K-92).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini hanya lima yang diisi (sewa kantor 20 juta, telepon dan internet 2 juta, ATK 1,5 juta, jasa profesional 10 juta, TI 4 juta per bulan) untuk satu departemen. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (kosong, nol). Bila diisi: dibayar tunai di bulan yang sama dan tidak kena PPN.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (operator gudang), TIDAK_LANGSUNG, STAF_PABRIK (staf gudang dan toko), JUAL (pramuniaga toko dan teknisi), UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus. Jumlah khusus hanya kelompok JUAL = jumlah teknisi (K-18, pecahan), jadi kelompok JUAL = 66 + jumlah teknisi (sekitar 70,69; 70,90; 70,33 orang). Kelompok lain tanpa jumlah khusus (LANGSUNG 10, TIDAK_LANGSUNG 3, STAF_PABRIK 4, UMUM 8). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kelompok selain JUAL kosong), L1.9.KELOMPOK.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (diisi untuk LANGSUNG 10% dan TIDAK_LANGSUNG 5%). Teknisi memakai gaji pokok dan tunjangan kelompok JUAL; jumlah orang pecahan dikalikan apa adanya.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jumlah jam orang semua aktivitas berbasis JAM (K-22) × tarif jam harian + jumlah atas aktivitas berbasis BORONG dari (unit ditangani semua produk di aktivitas itu, K-21 × tarif borongan aktivitas itu)) × indeks upah × (1 + skenario upah). Di masukan ini `terima` berbasis BORONG (2.500 per unit ditangani), `simpan` dan `muat dan kirim` BULANAN, `ambil dan kemas` dan `retur` berbasis JAM (tarif jam 18.000). Aktivitas berbasis BULANAN tidak menimbulkan upah harian. Engine ini tidak punya biaya shift tambahan (K-22a).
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

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini sewa toko baru (tujuan **JUAL**) mulai Februari, 25 juta per bulan untuk 24 bulan, diskonto 12% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62. Karena bertujuan JUAL, penyusutannya masuk beban penjualan.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak (di masukan ini sisa masa kosong: 6 juta ÷ 12 = 0,5 juta per bulan), dan berhenti saat saldo pembuka habis. Pembayaran Januari 12 juta bermasa 12 bulan menambah 1 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + pool gudang tunai, yaitu pool 4–10 termasuk bagian bertarif K-29a) bulan itu × hari akrual (5) ÷ hari kalender. Beban penjualan engine (pengiriman, MDR, subsidi cicilan, garansi), beban pokok jasa, promosi, listing, dan pembelian barang dagang tidak masuk dasar akrual. Akrual tanpa PPN. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas). Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu; Januari masih berbunga atas saldo pembuka 100 juta). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Di masukan ini kas di atas kas minimum (1,5 miliar) setiap bulan: saldo revolver pembuka 100 juta dilunasi penuh di Januari, tidak ada penarikan, dan kas akhir = kas sebelum revolver (dikurangi pelunasan di Januari).
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto barang per kanal (K-14: setelah potongan, promo, dan retur) × porsi kena PPN kanal itu, **ditambah** pendapatan jasa seluruhnya (K-14a, tanpa porsi kena PPN). PPN keluaran = dasar × tarif PPN (11%). Di masukan ini porsi kena PPN 1 untuk ketiga kanal. MDR, subsidi cicilan, dan uang muka pelanggan cicilan tidak mengubah dasar ini.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian barang dagang + dasar pembelian non-bahan + belanja modal.
- Pembelian barang dagang = jumlah atas produk dari (nilai pembelian + biaya proses dikapitalisasi, nol) (K-26), bruto sebelum klaim saat terima, rabat, dan price protection.
- Dasar pembelian non-bahan = 14 pos beban umum tunai + pool gudang tunai (pool 4–10, bagian dasar dan bagian bertarif K-29a) + pengiriman lapis umum (nol) + promosi + listing (nol) + seluruh beban penjualan engine (K-44: biaya pengiriman, MDR, subsidi cicilan, beban garansi).

PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (0,95). Satu porsi berlaku untuk semua jenis pembelian.
Tidak masuk dasar PPN masukan: beban pokok jasa (suku cadang), gaji, upah, BPJS, komisi lapis umum, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, uang muka distributor, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldo positif di ketiga bulan.

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh (22%). Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan (PPh 25: 60 juta per bulan). Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi. Di masukan ini saldo positif di ketiga bulan.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer (10, 12, 9 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-32 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto barang kanal bulan itu (K-14) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. DSO 2 (`tunai dan kartu`: settlement kartu), 14 (`cicilan lewat pembiayaan`: tagihan ke perusahaan pembiayaan), 5 (`cicilan kartu bank`). Piutang termasuk PPN dan tidak dikurangi MDR, subsidi, atau uang muka pelanggan cicilan. Pendapatan jasa **tidak** menimbulkan piutang. Saldo cadangan kerugian per kanal = saldo piutang kanal itu × persen cadangan kanal itu (hanya `cicilan lewat pembiayaan` 0,3%; kanal lain kosong). Beban kerugian piutang bulan itu = jumlah saldo cadangan semua kanal akhir bulan itu − jumlah saldo cadangan akhir bulan lalu (boleh negatif = pemulihan; di masukan ini Januari dan Februari positif, Maret negatif); disajikan di beban penjualan (K-44) dan nonkas. Penghapusan piutang tidak dimodelkan. Porsi uang muka pelanggan cicilan (K-15) tidak mengubah piutang.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per kanal.

**K-91† Utang usaha (distributor).** Saldo = pembelian barang dagang bulan itu (K-81: nilai pembelian + biaya proses dikapitalisasi, nol) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan (30) ÷ hari kalender. Tidak dikurangi rabat, klaim, price protection, atau uang muka distributor.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain (20) ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pelanggan (per kanal; di masukan hanya `tunai dan kartu`: 40, 70, 30 juta, misalnya pesanan unit inden) dan uang muka pemasok lapis umum (12, 12, 8 juta) diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model. Uang muka distributor engine ada di K-28c, bukan di sini.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = jumlah saldo persediaan semua produk (K-28) dikurangi jumlah saldo penyisihan penurunan nilai (K-28a). Persediaan toko tidak dipisah dari persediaan gudang pusat; suku cadang jasa tidak disimpan sebagai persediaan.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (piutang klaim distributor + uang muka distributor engine, K-28c) + piutang talangan (nol) + uang muka pemasok lapis umum + biaya dibayar di muka + PPh final dibayar di muka (nol). Saldo PPN lebih bayar dan PPh badan lebih bayar **tidak** masuk sini (tetap bertanda di K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo bertanda, K-84) + saldo PPN (saldo bertanda, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (utang pembiayaan persediaan, K-28d).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16: barang + jasa)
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

  Karena itu bunga, pajak, PPN atas pembelian (termasuk atas belanja modal), uang muka distributor, perubahan utang pembiayaan persediaan, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen (dividen 400 juta di Maret).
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

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Satuan `unit` berarti unit barang; `unit jasa` berarti paket jasa.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E1.VOL_JUAL_BP | Volume jual per produk × kanal (K-10) = unit per toko × jumlah toko × pemenuhan × (1 + skenario volume); **sebelum** retur; **tidak** termasuk permintaan yang tidak terpenuhi. |
| L2.E1.PDPT_KOTOR | Volume jual × harga daftar × (1 + skenario harga) (K-10); **sebelum** diskon, promo, dan retur, tanpa PPN; **tidak** termasuk pendapatan jasa. |
| L2.E1.DISKON | Diskon pelanggan = pendapatan kotor × persen diskon pelanggan (K-11); **tidak** termasuk promo, MDR, dan subsidi cicilan. |
| L2.E1.PROMO | Promo = (pendapatan kotor − diskon) × persen promo engine (K-12); **tidak** termasuk diskon, retur, dan insentif distributor. |
| L2.E1.RETUR | Nilai retur = (kotor − diskon − promo) × tingkat retur (K-13); **termasuk** retur layak dan rusak; **bukan** nilai biaya barang retur. |
| L2.E1.PDPT_NETO | Kotor − diskon − promo − retur per produk × kanal (K-14); **tidak** dikurangi MDR, subsidi, dan garansi, tanpa PPN, **tanpa** pendapatan jasa. |
| L2.E1.PDPT_JASA | Pendapatan jasa per lini (K-14a) = volume jasa × tarif paket × (1 + skenario harga); **tidak** dikurangi suku cadang dan gaji teknisi; tanpa PPN. |
| L2.E1.HPP_JASA | Beban pokok jasa per lini (K-14a) = volume jasa × suku cadang per unit jasa × indeks inflasi; **hanya** bahan, **tidak** termasuk gaji teknisi (beban penjualan lewat K-18) dan beban garansi. |
| L2.E1.BEBAN_GARANSI | Beban garansi per produk (K-14b) = pendapatan neto produk × persen garansi = unit servis garansi × biaya kirim per unit; **tidak** termasuk suku cadang jasa dan gaji teknisi; tidak diindeks. |
| L2.E1.BIAYA_SALURAN | MDR per kanal = pendapatan neto kanal × persen MDR (K-15); **tidak** termasuk subsidi cicilan dan komisi lapis umum (nol); nol untuk `cicilan lewat pembiayaan`. |
| L2.E1.TRIP | Trip armada sendiri per kanal (K-15a) = yang lebih besar dari hitungan titik antar dan hitungan kapasitas muat, keduanya × porsi armada sendiri; pecahan, tidak dibulatkan; **tidak** termasuk angkutan pihak ketiga. |
| L2.E1.BIAYA_KIRIM | Biaya pengiriman per kanal (K-15a) = BBM + perawatan + biaya trip lain + jasa angkut pihak ketiga; **tidak** termasuk upah awak, MDR, subsidi, dan biaya kirim servis garansi. |
| L2.E1.UNIT_AKTIVITAS | Unit ditangani per produk × aktivitas (K-21) = unit dibeli × bobot masuk + unit terjual × bobot keluar + unit retur × bobot retur; arus masuk memakai unit **dibeli** (sebelum selisih terima), bukan unit layak. |
| L2.E1.UTILISASI | Utilisasi per aktivitas (K-22) = yang terbesar dari rasio jam alat, rasio unit ditangani terhadap kapasitas, dan rasio jam orang; **tidak** dibatasi 1. |
| L2.E1.UTIL_RUANG | Utilisasi ruang (K-23) = jumlah stok unit **akhir** × ruang per unit ÷ kapasitas ruang gudang (900); **bukan** stok awal dan **bukan** utilisasi aktivitas. |
| L2.E1.STOK_TARGET | Target stok akhir per produk (K-25) = unit terjual bulan **berikut** × hari (tunggu + siklus + pengaman dasar + stok tambahan) ÷ hari kalender bulan itu; Maret memakai penjualan Maret. |
| L2.E1.BELI_UNIT | Unit dibeli per produk (K-25) = kebutuhan unit layak ÷ (1 − selisih terima); **termasuk** unit yang nanti diklaim; tidak dibulatkan. |
| L2.E1.STOK_UNIT | Stok akhir unit per produk (K-25) = stok lalu + unit layak masuk − unit terjual + retur layak − susut − dihapus; **tidak** termasuk retur rusak dan unit diklaim. |
| L2.E1.HARGA_BELI | Harga perolehan per unit dibeli (K-26) = harga beli × (1 + skenario bahan) + ongkos masuk; **sebelum** rabat dan price protection, tanpa PPN. |
| L2.E1.RABAT_BELI_RP | Rabat pembelian per produk (K-27) = nilai pembelian × jumlah (porsi distributor × pencapaian × tarif rabat); **tidak** termasuk insentif per unit terjual dan price protection. |
| L2.E1.PP_RP | Price protection per produk (K-27) = stok unit akhir **bulan lalu** × price protection per unit bulan itu; **bukan** stok akhir bulan itu; **tidak** termasuk penyisihan penurunan nilai. |
| L2.E1.HPP_UNIT | Biaya rata-rata per unit (K-28) = (saldo lalu + pembelian − klaim terima − rabat − price protection) ÷ (stok lalu + unit layak); **tidak** termasuk biaya gudang, layan, dan pengiriman. |
| L2.E1.HPP_BARANG | Beban pokok barang terjual per produk (K-28) = (unit terjual − unit retur seluruhnya) × biaya rata-rata; **tidak** termasuk retur rusak, susut, penghapusan, biaya layan, beban pokok jasa, dan pengurang insentif. |
| L2.E1.SALDO_DAGANG | Saldo persediaan Rp akhir per produk (K-28), **sebelum** penyisihan. |
| L2.E1.PENYISIHAN_SALDO | Saldo penyisihan per produk (K-28a) = saldo persediaan × porsi umur lama × max(0; penurunan harga − price protection **kumulatif**) ÷ biaya rata-rata per unit; **saldo**, bukan beban bulan itu. |
| L2.E1.INSENTIF_RP | Insentif distributor per produk (K-28b) = unit terjual (sebelum retur) × insentif per unit; **tidak** termasuk rabat pembelian dan price protection. |
| L2.E1.KLAIM_TERHITUNG | Klaim terhitung per distributor (K-28c) = (klaim terima + klaim barang + insentif + price protection) × porsi distributor + rabat yang jatuh ke distributor; **sebelum** dikurangi klaim ditolak. |
| L2.E1.PIUTANG_PRINSIPAL | Saldo piutang klaim per distributor (K-28c) = (klaim terhitung − ditolak) × hari tagih ÷ hari kalender; **saldo**, bukan arus; **tidak** termasuk uang muka distributor. |
| L2.E1.UPAH_VARIABEL | Upah harian dan borongan (K-52) = (jam orang aktivitas JAM × tarif jam + unit ditangani `terima` × tarif borongan) × indeks upah; **tidak** termasuk gaji bulanan LANGSUNG, THR, bonus, BPJS, dan gaji teknisi; engine tanpa biaya shift. |
| L2.E1.FAKTOR_SERAP | Faktor serap (K-31) = min(1; max(utilisasi penentu, utilisasi ruang) ÷ kapasitas normal). |
| L2.E1.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap pool dasar yang tidak terserap (+ pool tanpa basis); **tidak** termasuk bagian mengikuti kegiatan. |
| L2.E1.BIAYA_LAYAN | Biaya gudang dan layan per produk (K-34) = upah layan langsung + biaya gudang; seluruhnya beban pokok bulan itu, **tidak** masuk persediaan dan **tidak** termasuk biaya pengiriman maupun beban kapasitas menganggur. |
| L2.E1.SALDO_PEMBIAYAAN | Saldo utang pembiayaan persediaan (K-28d) = jumlah saldo persediaan Rp **sebelum** penyisihan × porsi dibiayai; **saldo**, bukan bunga. |
| L3.OPS32.UNIT_PESAN_MODEL | Permintaan per produk × kanal (K-10) = unit per toko × jumlah toko; **sebelum** pemenuhan dan skenario volume. |
| L3.OPS32.VOL_PAKET | Volume jasa per lini (K-14a) = attach rate × jumlah unit terjual semua produk dan kanal (sebelum retur); **bukan** unit dipesan. |
| L3.OPS32.HC_TEKNISI | Jumlah teknisi (K-18) = jumlah (volume jasa × jam teknisi per unit jasa) ÷ jam per teknisi per bulan; pecahan; **tidak** termasuk 66 orang jumlah dasar kelompok JUAL. |
| L3.OPS32.NRV_MODEL_LAMA | Persen selisih biaya terhadap nilai realisasi per produk (K-28a) = max(0; penurunan harga − price protection **kumulatif** sejak Januari) ÷ biaya rata-rata per unit persediaan bulan itu; pembaginya **bukan** harga perolehan unit dibeli; **belum** dikali porsi umur lama. |
| L3.OPS32.GARANSI_DARI_SERVIS | Persen garansi per produk (K-14b) = unit servis garansi × biaya kirim per unit ÷ pendapatan neto produk; **bukan** beban garansi dalam rupiah. |
| L3.OPS32.SUBSIDI_CICILAN | Subsidi cicilan per kanal (K-15) = unit dikirim kanal (sebelum retur) × subsidi per unit; **tidak** termasuk MDR; nol untuk `tunai dan kartu`. |
| L3.OPS32.RABAT_PCT | Persen rabat per distributor (K-27) = pencapaian target × tarif rabat; pencapaian di atas 1 **tidak** dipotong. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya gudang hanya dicatat di akun SDM, penyusutan, dan pool; biaya layan yang dibebankan ke beban pokok laporan (K-34) tidak punya akun sendiri. Klaim saat terima, rabat, dan price protection tidak punya akun laba rugi (masuk akun persediaan). Paket ini satu engine; tidak ada eliminasi.

Hubungan kontrol yang berlaku setiap akhir bulan: (1) jumlah semua akun neraca, termasuk SALDO_LABA yang sudah memuat laba berjalan, adalah nol; (2) jumlah semua akun laba rugi = minus laba bersih kumulatif sejak Januari (K-100) **ditambah** saldo akun IDLE. IDLE adalah satu-satunya akun reklasifikasi di paket ini: ia mencatat ulang bagian biaya tetap yang sudah ada di akun SDM, penyusutan, dan pool, tanpa akun lawan. Di Januari dan Februari IDLE nol, jadi keduanya sama.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| PENJ_DAGANG | pendapatan kotor semua produk dan kanal (K-10); kredit |
| POTONGAN, PROMO_RAFAKSI, RETUR | K-11, K-12, K-13; debit |
| PDPT_JASA | pendapatan jasa semua lini (K-14a); kredit |
| HPP_JASA | beban pokok jasa semua lini (K-14a) |
| BIAYA_SALURAN | MDR semua kanal (K-15) |
| JUAL_KHUSUS | subsidi cicilan semua kanal (K-15) |
| BEBAN_GARANSI | beban garansi semua produk (K-14b) |
| KIRIM_BBM, KIRIM_PERAWATAN, KIRIM_TOL, KIRIM_JASA | butir 4, 5, 6, 7 K-15a, jumlah kanal |
| GDG_LISTRIK, GDG_AIR, GDG_PEML_ALAT | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29a) |
| GDG_PEML_BANG, GDG_KEAMANAN, GDG_MUTU, GDG_ASURANSI | pool 7 sampai 10 |
| IDLE | beban kapasitas menganggur (K-31) |
| HPP | beban pokok barang terjual semua produk (K-28), tanpa biaya layan |
| RUSAK_RETUR, SUSUT_SELISIH, AFKIR | K-28 |
| BEBAN_NRV | beban (pemulihan) penurunan nilai (K-28a); bisa kredit |
| BEBAN_KLAIM_TOLAK | klaim ditolak semua distributor (K-28c); debit |
| PENGURANG_PRINSIPAL | insentif + klaim barang rusak semua produk (K-28b); kredit |
| BEBAN_BUNGA_STOK | bunga pembiayaan persediaan (K-28d) |
| VARIANS_GUDANG | nol |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | kelima kelompok (K-51 sampai K-55), termasuk teknisi |
| UPAH_HARIAN | upah harian dan borongan LANGSUNG (K-52) |
| IMBALAN | K-57 |
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90); bisa kredit |
| KIRIM, KOMISI, LISTING | nol (K-40, K-41, K-43) |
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
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit); CKPN dari K-90, UM_PRINSIPAL dan PIUTANG_PRINSIPAL dari K-28c, UTANG_PEMBIAYAAN dari K-28d, UM_JUAL dan UM_BELI dari K-93 |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** titik pesan ulang, hari stok, harga neto dan margin per unit, biaya kirim per unit, muatan rencana per trip (titik antar per trip × unit per titik antar), penjualan hilang per produk (permintaan − volume terpenuhi, dikali harga jual, dijumlah atas kanal), komitmen pembelian terbuka, bagian variabel beban pokok, upah dan overhead variabel per produk, biaya layan per unit, kontribusi per unit, semua cek kapasitas (unit, jam alat, jam orang, ruang), cek pemenuhan, cek muatan, cek mutasi persediaan, cek klaim, dan cek alokasi.

**Memo lapis khusus:** price protection kumulatif per unit stok (jumlah price protection per unit sejak Januari; dipakai K-28a butir 2, tidak punya akun); penjualan rata-rata per hari dan hari stok; usulan unit beli; titik pesan ulang; komitmen pembelian; rabat per unit dibeli dan harga beli neto; nilai unit masuk persediaan (unit layak × harga perolehan); nilai stok melewati batas umur (saldo persediaan × porsi umur lama); susut dan rusak per unit terjual; nilai susut, rusak, dan penghapusan; harga jual neto per unit; porsi pendapatan per kanal; margin kotor per unit; volume terealisasi per kanal (= unit dikirim kanal); volume per toko (unit terjual ÷ jumlah toko); pendapatan neto, beban pokok barang, piutang usaha, persediaan sebelum penyisihan, saldo penyisihan, pendapatan jasa (penjumlah ulang); pendapatan dari distributor per unit terjual; piutang rabat dan nilai klaim; risiko stok model lama (stok akhir unit × max(0; penurunan harga − price protection kumulatif), **seluruh** stok, bukan hanya porsi umur lama); biaya teknisi per lini jasa (**seluruh** biaya SDM kelompok JUAL, termasuk 66 pramuniaga, dibagi menurut porsi volume jasa × jam teknisi lini itu) dan margin paket (pendapatan jasa − beban pokok jasa − biaya teknisi lini itu, sehingga bisa negatif); biaya garansi per unit terjual; biaya metode bayar per unit (MDR + subsidi ÷ unit dikirim kanal); jumlah MDR, subsidi, dan garansi; pengurang beban pokok dari distributor (rabat + insentif + klaim barang rusak; price protection **tidak** termasuk walau labelnya menyebut); margin per unit transaksi (margin kotor per unit + (rabat + insentif − beban garansi produk) ÷ unit terjual produk + jumlah margin paket ÷ jumlah unit terjual − jumlah MDR dan subsidi ÷ jumlah unit terjual); tagihan ke perusahaan pembiayaan per kanal (pendapatan neto kanal × (1 − porsi uang muka), dihitung untuk **semua** kanal, tanpa PPN, arus bulan itu dan **bukan** saldo neraca).

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai (cek lapis khusus tidak dijaga status bulan, jadi nilainya tidak nol di bulan BP; abaikan): stok opname, rabat dan klaim diterima, tagihan pembiayaan menurut buku pembantu, HPP per nomor seri, saldo persediaan menurut buku besar, tujuh pembanding biaya gudang di K-36.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.OPS32.STOK_OPNAME, L3.OPS32.RABAT_DITERIMA, L3.OPS32.TAGIHAN_LEASING_BUKU, L3.OPS32.HPP_SN_BUKU, L2.E1.STOK_AKTUAL_GL.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E1` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| produk `p` | E1 | `ponsel`, `televisi dan audio`, `peralatan rumah tangga`, `komputer dan aksesoris` | K-10, K-25 |
| kanal `c` | E1 | `tunai dan kartu`, `cicilan lewat pembiayaan`, `cicilan kartu bank` | cara bayar; K-10, K-15, K-15a, K-90 |
| prinsipal `r` | E1 | `distributor utama`, `distributor pendukung` | K-27, K-28c |
| aktivitas `s` | E1 | `terima`, `simpan`, `ambil dan kemas`, `muat dan kirim`, `retur`; atribut `L2.E1.BASIS_UPAH` = `BORONG`, `BULANAN`, `JAM`, `BULANAN`, `JAM` | K-20 sampai K-22, K-52 |
| lini jasa `v` | E1 | `servis berbayar`, `garansi tambahan`, `pemasangan dan aksesoris` | K-14a, K-18 |
| pool `g` | E1 | `SDM tidak langsung`, `staf gudang dan toko`, `penyusutan`, `listrik`, `air dan utilitas`, `pemeliharaan alat`, `pemeliharaan bangunan`, `keamanan dan kebersihan`, `mutu dan opname`, `asuransi persediaan` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis (teknisi masuk `JUAL`) |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `rak dan alat angkut gudang` (`PABRIK`), `perlengkapan toko baru` (`JUAL`; belanja Jan dan Feb, siap Feb), `kendaraan operasional lama` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `toko baru`, atribut `L1.12.TUJUAN_SEWA=JUAL` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E1.PRODUK, L2.E1.KANAL, L2.E1.PRINSIPAL, L2.E1.AKTIVITAS, L2.E1.LAYANAN, L2.E1.POOL (lewat `anggota.csv` lingkup E1); L3.OPS32.PRODUK, L3.OPS32.KANAL, L3.OPS32.PRINSIPAL, L3.OPS32.AKTIVITAS, L3.OPS32.LAYANAN (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Rumus merujuk nama kelompok `JUAL` (K-18) secara langsung; nama produk, kanal, lini jasa, dan distributor tidak dirujuk. Yang juga wajib persis adalah nilai atribut basis upah (`JAM`, `BORONG`, `BULANAN`), nama kelompok `k`, tujuan `u`, dan jenis fasilitas.
- Urutan pool menentukan basis alokasi (K-29).
- Isian teks lain: status `BP`; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini **tidak ada** pembagi dijaga yang bernilai nol. Angka nol yang muncul bukan karena pembagi: MDR `cicilan lewat pembiayaan` dan subsidi `tunai dan kartu` nol karena isiannya kosong, diskon nol di kanal pembiayaan, promo nol di sembilan pasangan, rasio jam alat aktivitas `retur` nol karena jam alat per unitnya kosong, persen selisih NRV nol untuk peralatan rumah tangga (tanpa penurunan harga), untuk televisi dan audio di Maret (price protection kumulatif menutup penuh), dan untuk ponsel dan televisi di Januari.

Jaga yang ada (semuanya tidak nol pada masukan ini): unit per titik antar, titik antar per trip, dan kapasitas muat (K-15a), jam tersedia, kapasitas unit, dan jam orang tersedia tiap aktivitas (K-22), kapasitas ruang (K-23), jumlah jam alat (K-29a), jumlah basis tiap pool (K-32), stok lalu + unit layak tiap produk (K-28), biaya rata-rata per unit (K-28a), jam per teknisi per bulan (K-18); di memo lapis khusus: unit terjual, jumlah toko, unit dibeli, unit dikirim kanal, pendapatan neto, dan jumlah volume jasa × jam teknisi.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol: pendapatan neto per produk di persen garansi (K-14b); faktor terima tiap produk (K-25); kapasitas normal (K-31); jumlah jam orang semua produk (K-33); hari kalender; umur aset dan masa sewa (K-62, K-64).
