# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-13 (produksi dan pengolahan benih: beli calon benih, keringkan, sortasi, beri perlakuan, kemas, simpan, jual)

Paket: lapis 1 umum, engine E1 (perdagangan dan distribusi: beli, simpan, layani, jual barang), lapis khusus PRD-13 (kontrak penangkar, harga beli per kg basah, susut pengeringan dan sortasi, biaya proses yang dikapitalisasi, uji daya kecambah).
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03 dan OPS-31. Kebijakan lapis umum yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E1 dan lapis khusus PRD-13. Urutan hitung yang aman: B (penjualan), D (pembelian dan persediaan, butuh unit terjual B), C (kapasitas, butuh unit dibeli D), H (SDM, butuh jam orang C), I dan J (aset, sewa), E (pool dan beban pokok), lalu F sampai N.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan produk adalah **kg** (kata "unit" di dokumen ini berarti kg). Unit dibeli adalah kg yang dibayar dan diterima di gudang **sebelum** pengeringan dan sortasi; unit di stok dan unit terjual adalah kg benih atau komoditas siap jual. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga beli, biaya proses, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Target stok memakai penjualan bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral). Isian berperiode menimpa isian `*` untuk bulan itu saja.

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (di masukan: 5, 4, 5, jadi 26, 24, 26). Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan.
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians biaya gudang dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah 5% yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), pool gudang tunai dasar dan ketiga tarif pool (K-29, K-29a), serta harga BBM dan perawatan armada per km (K-15a).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan (K-52).
- Tidak diindeks (nilai nominal bulan itu): harga jual, harga kontrak dan harga harian calon benih, biaya energi dan perlakuan per kg, kemasan dan ongkos pindah per kg, tarif jasa angkut, biaya tol per trip, uang muka kontrak dan nilai benih sumber, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong (di masukan ini kosong). Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual terpenuhi (SKEN_VOL); harga jual daftar dan tarif jasa pendukung (SKEN_HARGA); harga beli per kg dari K-26b, **tidak** termasuk kemasan, ongkos pindah, dan biaya proses (SKEN_BAHAN); BBM armada dan pool listrik gudang, bagian dasar maupun bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH). Biaya energi pengeringan per kg (K-26) tidak terkena skenario energi.
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga beli dalam USD dan bea masuk kosong di paket ini (K-17). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada masukan ini seluruhnya kosong.
Input: L1.1.KURS, L2.E1.HARGA_USD, L2.E1.BEA_PCT, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Penjualan, pendapatan, dan beban penjualan engine

**K-10 Volume jual dan pendapatan kotor.** Pendapatan diakui pada bulan barang dikirim ke pelanggan. Tidak ada pendapatan diterima di muka.
- Volume terpenuhi per produk × kanal = permintaan (kg) × tingkat pemenuhan. Pasangan produk × kanal tanpa permintaan bernilai nol.
- Volume jual = volume terpenuhi × (1 + skenario volume). Inilah "unit terjual" atau "unit terkirim", **sebelum** retur.
- Harga jual = harga daftar per produk × kanal × (1 + skenario harga). Harga daftar komoditas kering asalan diisi per bulan; produk lain satu harga untuk ketiga bulan.
- Pendapatan kotor = volume jual × harga jual.
- Unit terjual per produk = jumlah volume jual atas semua kanal. Unit terkirim per kanal = jumlah volume jual atas semua produk.

Input: L3.PRD13.PERMINTAAN_KG (mengisi L2.E1.VOL_PESAN; jangan mengisi L2.E1.VOL_PESAN), L2.E1.PEMENUHAN (diisi langsung di engine), L3.PRD13.HARGA_DAFTAR (mengisi L2.E1.HARGA; jangan mengisi L2.E1.HARGA).

**K-11 Potongan penjualan.** Potongan = pendapatan kotor × persen diskon pelanggan produk × kanal itu. Potongan mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: L3.PRD13.DISKON_PELANGGAN (mengisi L2.E1.DISKON_PCT; jangan mengisi L2.E1.DISKON_PCT).

**K-12 Promo dan rafaksi.** Promo dan rafaksi = (pendapatan kotor − potongan) × persen promo, per produk × kanal. Persen promo kosong di masukan ini, jadi promo **nol**.
Input: L2.E1.PROMO_PCT (kosong).

**K-13 Retur penjualan.**
- Nilai retur = (pendapatan kotor − potongan − promo dan rafaksi) × tingkat retur, per produk × kanal, diakui pada bulan penjualan. Mengurangi pendapatan dan dasar PPN.
- Unit retur per produk = jumlah atas kanal dari (volume jual kanal itu × tingkat retur kanal itu).
- Unit retur layak = unit retur × porsi retur yang lolos uji daya kecambah sampel (satu porsi per produk, berlaku untuk semua kanal); unit ini **kembali ke stok** (K-25). Unit retur rusak = unit retur − unit retur layak; nilainya dibebankan (K-28).

Input: L3.PRD13.TINGKAT_RETUR (mengisi L2.E1.RETUR_PCT), L3.PRD13.DAYA_KECAMBAH_RETUR (mengisi L2.E1.LAYAK_PCT). Jangan mengisi L2.E1.RETUR_PCT dan L2.E1.LAYAK_PCT.

**K-14 Pendapatan neto.** Per produk × kanal = pendapatan kotor − potongan − promo dan rafaksi − retur. Pendapatan neto per kanal (jumlah atas produk) adalah dasar piutang (K-90), dasar PPN keluaran (K-80), dan dasar biaya saluran (K-15).

**K-15 Biaya saluran dan beban penjualan khusus.**
- Biaya saluran per kanal = pendapatan neto kanal itu (K-14) × persen komisi saluran kanal itu. Di masukan ini hanya `distributor cabang` yang berkomisi (2%).
- Beban penjualan khusus per kanal diisi langsung sebagai nominal; kosong di masukan ini (nol).

Keduanya disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L2.E1.KOMISI_SALURAN_PCT, L2.E1.BEBAN_JUAL_LAIN (kosong).

**K-15a Biaya pengiriman.** Dihitung per kanal, tanpa pembulatan di langkah mana pun (trip boleh pecahan):
1. Titik antar = unit terkirim kanal ÷ unit per titik antar. Bila unit per titik antar kosong, titik antar nol.
2. Trip armada sendiri = yang **lebih besar** dari dua hitungan: (titik antar × porsi armada sendiri ÷ titik antar per trip) dan (unit terkirim kanal × porsi armada sendiri ÷ kapasitas muat per trip). Hitungan yang pembaginya kosong bernilai nol. Di masukan ini kanal `pabrik pakan dan industri` tidak punya porsi armada sendiri, titik antar per trip, dan kapasitas muat, jadi tripnya nol.
3. Jarak tempuh = trip × km per trip.
4. BBM = jarak tempuh × liter per km × harga BBM per liter × indeks inflasi × (1 + skenario energi). Harga BBM satu angka untuk semua kanal, pada harga Desember 2026.
5. Perawatan armada = jarak tempuh × perawatan per km × indeks inflasi.
6. Biaya trip lain (tol, parkir, retribusi) = trip × biaya per trip. Tidak diindeks.
7. Jasa angkut pihak ketiga = unit terkirim kanal × (1 − porsi armada sendiri) × tarif jasa angkut per unit. Tidak diindeks. Kanal dengan porsi armada sendiri kosong (pabrik pakan) memakai jasa angkut untuk seluruh unitnya.
8. Biaya pengiriman kanal = BBM + perawatan + biaya trip lain + jasa angkut.

Biaya pengiriman disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tidak masuk akrual. Gaji sopir tidak dihitung di sini (lewat K-51).
Input: L2.E1.UKURAN_DROP, L2.E1.PORSI_SENDIRI, L2.E1.DROP_TRIP, L2.E1.KAP_MUAT, L2.E1.KM_TRIP, L2.E1.LITER_KM, L2.E1.HARGA_BBM, L2.E1.PERAWATAN_KM, L2.E1.TOL_TRIP, L2.E1.TARIF_ANGKUT.

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal (K-14) + pendapatan jasa pendukung (nol, K-17) − penjualan ke kanal internal (nol, K-17).

**K-17 Blok yang tidak dipakai bisnis ini.** Semuanya netral bila kosong:
- jasa pendukung (pendapatan jasa, beban pokok jasa). Dimensi lini jasa `v` diberi satu anggota dan seluruh isiannya dikosongkan;
- garansi dan servis;
- kanal transfer internal antar-engine;
- pembelian dalam valuta asing dan bea masuk;
- ongkos kirim masuk engine (biaya angkut masuk paket ini lewat ongkos pindah antar-gudang, K-26);
- rabat, kompensasi penurunan harga, insentif, klaim barang rusak, dan persen ditolak prinsipal (K-27, K-28b, K-28c);
- pembiayaan persediaan (K-28d) dan ruang simpan (K-23).

Biaya proses yang dikapitalisasi dan susut proses **dipakai** di paket ini (K-26, K-26a).
Input (semuanya kosong): L2.E1.VOL_JASA, L2.E1.TARIF_JASA, L2.E1.BIAYA_JASA_UNIT, L2.E1.GARANSI_PCT, L2.E1.PORSI_INTERNAL, L2.E1.ONGKOS_MASUK.

**K-18 Tenaga penjual khusus.** Tidak ada jumlah orang khusus di paket ini: L1.9.HC_KHUSUS kosong untuk semua kelompok. Tenaga penjual kios dan distributor masuk jumlah dasar kelompok JUAL (K-50).

---

## C. Kapasitas dan kegiatan gudang

**K-20 Jam tersedia dan kapasitas aktivitas.** Per aktivitas:
- jam tersedia = hari kerja (K-05) × shift per hari × jam efektif per shift × jumlah lini × (1 − persen henti). Persen henti kosong (aktivitas `simpan` dan `retur`) berarti nol;
- kapasitas unit per bulan = jam tersedia × kapasitas unit per jam per lini.

Input: L2.E1.SHIFT, L2.E1.JAM_SHIFT, L2.E1.LINI, L2.E1.HENTI_PCT, L2.E1.KAP_JAM.

**K-21 Unit yang ditangani.** Per produk × aktivitas = unit dibeli bulan itu (K-25, kg dibayar, **sebelum** dikurangi selisih terima dan susut proses) × bobot arus masuk aktivitas + unit terjual produk (K-10, sebelum retur) × bobot arus keluar aktivitas + unit retur produk (K-13, seluruh retur: layak dan rusak) × bobot arus retur aktivitas. Bobot adalah porsi arus yang melewati aktivitas itu; aktivitas yang tidak menangani suatu arus bobotnya kosong. Di masukan ini: `terima` dan `simpan` menangani arus masuk penuh; `ambil dan kemas` dan `muat dan kirim` arus keluar penuh; `retur` arus retur penuh dan `simpan` setengah arus retur.
Input: L2.E1.BOBOT_MASUK, L2.E1.BOBOT_KELUAR, L2.E1.BOBOT_RETUR.

**K-22 Jam alat, jam orang, dan utilisasi.**
- Jam alat per aktivitas = jumlah atas produk dari (unit ditangani × jam alat per unit). Jam orang per aktivitas dihitung sama dengan jam orang per unit. Jam alat per unit aktivitas `retur` kosong (nol).
- Jam alat **per produk** dan jam orang **per produk** = jumlah yang sama atas semua aktivitas.
- Kebutuhan operator aktivitas = orang per lini per shift × jumlah lini × shift per hari. Jam orang tersedia = kebutuhan operator × jam efektif per shift × hari kerja (tanpa faktor henti).
- Utilisasi aktivitas = yang **terbesar** dari tiga rasio: jam alat ÷ jam tersedia; jumlah unit ditangani semua produk ÷ kapasitas unit per bulan; jam orang ÷ jam orang tersedia. Rasio yang pembaginya nol bernilai nol. Nilainya boleh di atas 1.
- Utilisasi penentu = utilisasi tertinggi di antara aktivitas.

Jumlah pekerja harian hanya dipakai cek kecukupan operator (memo).
Input: L2.E1.JAM_MESIN_UNIT, L2.E1.JAM_ORANG_UNIT, L2.E1.ORANG_PER_LINI, L2.E1.HC_HARIAN.

**K-22a Shift tambahan.** Engine E1 **tidak punya** blok shift tambahan: tidak ada shift cadangan, tidak ada biaya shift, dan tidak ada pembulatan ke atas. Kapasitas hanya dari shift dasar (K-20). Utilisasi di atas 1 tidak menimbulkan biaya apa pun; ia hanya memunculkan cek kapasitas (memo).

**K-23 Ruang simpan.** Ruang terpakai per produk = stok **akhir** bulan itu dalam unit (K-25) × ruang per unit. Utilisasi ruang = jumlah ruang terpakai semua produk ÷ kapasitas ruang simpan; bila kapasitas ruang kosong, utilisasi ruang nol. Di masukan ini ruang per unit dan kapasitas ruang kosong, jadi utilisasi ruang **nol** dan tidak memengaruhi faktor serap (K-31).
Input: L2.E1.RUANG_UNIT (kosong), L2.E1.KAP_RUANG (kosong).

---

## D. Pembelian calon benih, proses, prinsipal, dan persediaan

**K-24 Susut dan penghapusan (unit).** Unit susut (selisih opname) = stok unit **akhir bulan lalu** × persen selisih opname. Unit dihapus (kedaluwarsa atau rusak) = stok unit akhir bulan lalu × persen penghapusan.
Input: L3.PRD13.SELISIH_OPNAME_PCT (mengisi L2.E1.SUSUT_PCT), L3.PRD13.HAPUS_KADALUWARSA (mengisi L2.E1.HAPUS_PCT). Jangan mengisi L2.E1.SUSUT_PCT dan L2.E1.HAPUS_PCT.

**K-25 Rencana pembelian dan stok unit.**
- Hari pengaman **tidak diisi langsung** = hari pengaman dasar + hari stok tambahan (hari stok tambahan hanya diisi untuk dua produk benih, nol di Januari dan Maret).
- Target stok akhir (unit) = unit terjual produk **bulan berikut** (K-03) × (hari waktu tunggu + hari siklus pesan + hari pengaman) ÷ hari kalender **bulan itu**. Hari waktu tunggu, siklus, dan pengaman memakai isian bulan itu.
- Kebutuhan unit layak = unit terjual − unit retur layak + unit dihapus + unit susut + target stok akhir − stok akhir bulan lalu, **minimal nol**.
- Persen selisih terima **tidak diisi langsung** = persen rusak saat terima + persen kurang saat terima.
- Faktor terima = (1 − persen selisih terima) × (1 − persen susut proses); susut proses dari K-26a.
- Unit dibeli = kebutuhan unit layak ÷ faktor terima. Tidak dibulatkan.
- Unit layak masuk stok = unit dibeli × faktor terima (sama dengan kebutuhan unit layak). Unit diklaim saat terima = unit dibeli × persen selisih terima. Selisih antara unit dibeli dan (unit layak + unit diklaim) adalah susut proses; ia tidak punya baris nilai sendiri dan bebannya melekat di biaya rata-rata (K-28).
- Stok akhir (unit) = stok akhir bulan lalu + unit layak masuk stok − unit terjual + unit retur layak − unit susut − unit dihapus.

Input: L3.PRD13.LEAD_TIME_PRINSIPAL (mengisi L2.E1.LEAD_TIME), L3.PRD13.SIKLUS_PESAN_SKU (mengisi L2.E1.SIKLUS_PESAN), L3.PRD13.HARI_PENGAMAN_DASAR, L3.PRD13.HARI_STOK_TAMBAH (jumlahnya mengisi L2.E1.PENGAMAN), L3.PRD13.RUSAK_TERIMA_PCT, L3.PRD13.KURANG_TERIMA_PCT (jumlahnya mengisi L2.E1.SELISIH_TERIMA_PCT). Jangan mengisi L2.E1.LEAD_TIME, L2.E1.SIKLUS_PESAN, L2.E1.PENGAMAN, dan L2.E1.SELISIH_TERIMA_PCT.
Saldo awal: stok unit per produk (L2.E1.STOK_UNIT di `saldo_awal.csv`).

**K-26a Susut proses (pengeringan dan sortasi).** Per produk, satu angka untuk semua bulan bila inputnya tetap:
- Susut kering = 1 − (1 − kadar air awal pengeringan) ÷ (1 − kadar air akhir pengeringan). Bila kadar air akhir 100%, bagian hasil bagi dianggap nol (susut kering 100%).
- Rendemen proses = (1 − susut kering) × rendemen sortasi.
- Persen susut proses = 1 − rendemen proses. Inilah persen susut proses di faktor terima (K-25).

Contoh: benih padi dan jagung, kadar air 22% ke 11%, sortasi 90%: susut kering = 1 − 0,78 ÷ 0,89; rendemen proses = 0,78 ÷ 0,89 × 0,9 = 0,78876…; susut proses 0,21124…. Produk kemasan eceran (kadar air awal = akhir, sortasi 100%) tidak bersusut.
Input: L3.PRD13.KADAR_AIR_AWAL, L3.PRD13.KADAR_AIR_AKHIR, L3.PRD13.RENDEMEN_SORTASI (hasilnya mengisi L2.E1.SUSUT_PROSES_PCT; jangan mengisi L2.E1.SUSUT_PROSES_PCT).

**K-26b Harga beli per kg dibeli (kontrak penangkar dan harga harian).** Per produk dan bulan:
1. Target produksi kontrak (kg) = luas tanam kontrak × hasil rencana per hektar.
2. Porsi lolos sertifikasi = luas lolos ÷ luas kontrak; nol bila luas kontrak kosong.
3. Kg calon benih dari kontrak = target produksi × porsi lolos sertifikasi.
4. Porsi kontrak = yang lebih kecil antara 1 dan (kg calon benih ÷ unit dibeli bulan itu, K-25); nol bila unit dibeli nol. Jadi porsi kontrak memakai unit dibeli (kg sebelum susut proses), bukan kebutuhan unit layak.
5. Harga beli per kg = porsi kontrak × harga kontrak per kg + (1 − porsi kontrak) × harga harian per kg. Harga harian dipakai **apa adanya**, tidak dibagi atau dikali faktor kadar air apa pun.

Harga ini adalah harga per **kg basah** dan dipakai untuk **setiap kg dibeli** (kg basah sebelum proses, K-25). Hilangnya air sudah dihitung satu kali lewat susut proses di faktor terima (K-26a), yang menaikkan jumlah kg yang harus dibeli; karena itu harganya tidak disetarakan kering lagi. Produk tanpa luas kontrak (komoditas kering asalan, produk kemasan eceran) dibeli seluruhnya dengan harga harian. Contoh komoditas Januari: porsi kontrak nol, jadi harga beli = harga harian 4.600 per kg.
Input: L3.PRD13.LUAS_KONTRAK, L3.PRD13.YIELD_RENCANA, L3.PRD13.LUAS_LOLOS, L3.PRD13.HARGA_KONTRAK_KG, L3.PRD13.HARGA_HARIAN_KG (hasilnya mengisi L2.E1.HARGA_LOKAL; jangan mengisi L2.E1.HARGA_LOKAL).

Kadar air saat diterima dan kadar air standar jual **tidak memengaruhi rupiah apa pun**: tidak masuk harga beli, nilai pembelian, persediaan, beban pokok, pajak, atau kas. Keduanya hanya dipakai untuk:
- Faktor setara kering (tampilan, ikut dinilai di `POS-RINCI.csv`) = (1 − kadar air saat diterima) ÷ (1 − kadar air standar jual); nol bila kadar air standar 100%.
- Harga beli per kg setara kering (tampilan) = porsi kontrak × harga kontrak per kg + (1 − porsi kontrak) × harga harian per kg ÷ faktor setara kering (bagian harian nol bila faktornya nol). **Jangan** dipakai untuk menghitung pembelian.
- Cek kadar air jual per produk = yang lebih kecil antara nol dan (susut kering K-26a − (1 − faktor setara kering)). Negatif berarti pengeringan kurang untuk mencapai kadar air standar. Di masukan ini nol untuk keempat produk.

Input (hanya cek dan tampilan): L3.PRD13.KADAR_AIR_TERIMA, L3.PRD13.KADAR_AIR_STANDAR. Jangan tertukar dengan kadar air awal dan akhir pengeringan (K-26a), yang tetap memengaruhi kg dibeli.

**K-26 Harga perolehan, nilai pembelian, dan biaya proses dikapitalisasi.**
- Biaya masuk per kg **tidak diisi langsung** = kemasan per kg + ongkos pindah antar-gudang per kg.
- Biaya proses per kg **tidak diisi langsung** = energi dan bahan bakar pengeringan per kg + bahan perlakuan benih per kg.
- Harga perolehan per kg dibeli = harga beli per kg (K-26b) × (1 + skenario bahan) + biaya masuk per kg + biaya proses per kg. Tidak diindeks inflasi.
- Nilai pembelian per produk = unit dibeli × (harga perolehan − biaya proses per kg) = unit dibeli × (harga beli + biaya masuk).
- Biaya proses dikapitalisasi per produk = unit dibeli × biaya proses per kg. Dasarnya unit **dibeli**, bukan unit layak.

Keduanya menambah persediaan (K-28). "Pembelian barang dagang" yang dipakai PPN masukan (K-81) dan utang usaha (K-91) adalah **nilai pembelian + biaya proses dikapitalisasi**, keduanya bruto sebelum klaim saat terima. Biaya proses tidak muncul sendiri di beban pokok; ia masuk beban pokok lewat biaya rata-rata saat barang terjual.
Input: L3.PRD13.KEMASAN_KG, L3.PRD13.ANGKUT_PINDAH_KG (jumlahnya mengisi L2.E1.BIAYA_MASUK_UNIT), L3.PRD13.ENERGI_KG, L3.PRD13.PERLAKUAN_KG (jumlahnya mengisi L2.E1.BIAYA_PROSES_UNIT). Jangan mengisi L2.E1.BIAYA_MASUK_UNIT dan L2.E1.BIAYA_PROSES_UNIT.

**K-27 Pengurang nilai persediaan dari prinsipal.** Tiga pos, per produk, semuanya mengurangi nilai persediaan pada bulan itu:
- Rabat pembelian = nilai pembelian produk (K-26) × jumlah atas prinsipal dari (porsi pembelian produk itu dari prinsipal × persen rabat prinsipal itu). Persen rabat kosong, jadi **nol**.
- Klaim saat terima = unit diklaim saat terima (K-25) × (harga perolehan per kg − biaya proses per kg) (K-26), yaitu × (harga beli per kg + biaya masuk per kg). Biaya proses sendiri **tidak** ditagihkan ke pemasok; dasarnya sama dengan nilai pembelian. Biaya proses atas kg yang diklaim tetap dikapitalisasi penuh (K-26, atas seluruh kg dibeli), jadi tetap menjadi biaya persediaan.
- Kompensasi penurunan harga = stok unit akhir bulan lalu × kompensasi per unit stok. Kosong, jadi **nol**.

Porsi pembelian per produk dari kedua prinsipal (`penangkar kontrak`, `petani dan pengepul`) diisi tetapi hanya memengaruhi pembagian klaim terhitung (K-28c); ia **tidak** dipakai untuk harga beli (K-26b memakai porsi kontrak dari luas dan kg calon benih).
Input: L2.E1.PORSI_PRINSIPAL, L2.E1.RABAT_BELI_PCT (kosong), L2.E1.PP_UNIT (kosong).

**K-28 Persediaan: rata-rata tertimbang bulanan.** Per produk:
- Biaya rata-rata per unit = (saldo Rp akhir bulan lalu + nilai pembelian + biaya proses dikapitalisasi − klaim saat terima − rabat − kompensasi) ÷ (stok unit akhir bulan lalu + unit layak masuk stok).
- Beban pokok barang terjual = (unit terjual − unit retur, seluruh retur) × biaya rata-rata.
- Beban barang rusak dari retur = unit retur rusak × biaya rata-rata.
- Beban susut dan selisih persediaan = unit susut × biaya rata-rata.
- Penghapusan persediaan (kedaluwarsa) = unit dihapus × biaya rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian + biaya proses dikapitalisasi − klaim saat terima − rabat − kompensasi − beban pokok barang terjual − beban barang rusak dari retur − beban susut − penghapusan. Hasilnya sama dengan stok unit akhir × biaya rata-rata.

Biaya gudang dan layan (K-34) **tidak** dikapitalisasi ke persediaan. Saldo awal: saldo Rp per produk (L2.E1.SALDO_DAGANG) dan stok unit per produk (L2.E1.STOK_UNIT).

**K-28a Penyisihan penurunan nilai persediaan.**
- Porsi gagal uji = (daya kecambah minimum − daya kecambah uji ulang) ÷ daya kecambah minimum, minimal nol; nol bila daya kecambah minimum kosong.
- Porsi stok berisiko **tidak diisi langsung** = yang lebih kecil antara 1 dan (porsi stok lewat umur + porsi gagal uji).
- Saldo penyisihan per produk = saldo persediaan Rp akhir bulan itu (K-28) × porsi stok berisiko × persen selisih biaya terhadap nilai realisasi bersih.
- Beban penurunan nilai bulan itu = jumlah saldo penyisihan semua produk akhir bulan itu − jumlah saldo penyisihan akhir bulan lalu (boleh negatif = pemulihan). Beban ini masuk beban pokok penjualan (K-37) dan nonkas. Persediaan di neraca disajikan setelah dikurangi penyisihan (K-94).

Di masukan ini komoditas kering asalan tidak punya porsi lewat umur dan daya kecambah, jadi saldo penyisihannya nol walau persen NRV diisi.
Input: L3.PRD13.PORSI_LEWAT_UMUR, L3.PRD13.DAYA_KECAMBAH_PCT, L3.PRD13.DAYA_MINIMUM_PCT (hasilnya mengisi L2.E1.USANG_PCT), L3.PRD13.NRV_POTONGAN (mengisi L2.E1.NRV_POTONG_PCT). Jangan mengisi L2.E1.USANG_PCT dan L2.E1.NRV_POTONG_PCT.
Saldo awal: L2.E1.PENYISIHAN_SALDO per produk.

**K-28b Insentif dan klaim barang rusak (pengurang beban pokok).** Insentif = unit terjual × insentif per unit; klaim barang rusak = beban barang rusak dari retur × porsi yang dapat diklaim. Keduanya mengurangi beban pokok. Inputnya kosong, jadi keduanya **nol**.
Input: L2.E1.INSENTIF_UNIT (kosong), L2.E1.KLAIM_RUSAK_PCT (kosong).

**K-28c Klaim terhitung per prinsipal, piutang prinsipal, dan uang muka penangkar.**
- Klaim terhitung per prinsipal = jumlah atas produk dari [(klaim saat terima + klaim barang rusak + insentif + kompensasi) produk itu × porsi pembelian produk itu dari prinsipal] + [jumlah atas produk dari (nilai pembelian × porsi pembelian dari prinsipal)] × persen rabat prinsipal. Di masukan ini isinya hanya klaim saat terima yang dibagi menurut porsi pembelian.
- Klaim ditolak = klaim terhitung × persen ditolak (kosong, **nol**); jumlahnya menambah beban pokok (K-37).
- Saldo piutang klaim prinsipal = (klaim terhitung − klaim ditolak) × hari tagih klaim ÷ hari kalender. Hari tagih kosong, jadi piutang prinsipal **nol**: klaim dianggap diterima tunai bulan itu (sudah tercermin lewat persediaan).
- Uang muka kepada prinsipal **tidak diisi langsung**: per prinsipal = uang muka kontrak + kg benih sumber yang diserahkan × nilai benih sumber per kg. Hasilnya adalah **saldo akhir bulan**; perubahannya arus kas operasi. Benih sumber hanya untuk `penangkar kontrak`; `petani dan pengepul` hanya uang muka 20 juta.

Piutang prinsipal dan uang muka penangkar adalah "aset operasi lain engine" (K-95).
Input: L2.E1.TOLAK_PCT (kosong), L2.E1.HARI_TAGIH_KLAIM (kosong), L3.PRD13.UANG_MUKA_KONTRAK, L3.PRD13.BENIH_SUMBER_KG, L3.PRD13.HARGA_BENIH_SUMBER (hasilnya mengisi L2.E1.UM_PRINSIPAL; jangan mengisi isian L2.E1.UM_PRINSIPAL).
Saldo awal: L2.E1.UM_PRINSIPAL per prinsipal (200 juta dan 15 juta); L2.E1.PIUTANG_PRINSIPAL tidak ada (nol).

**K-28d Pembiayaan persediaan.** Saldo utang pembiayaan persediaan = jumlah atas produk dari (saldo persediaan Rp akhir bulan itu × porsi dibiayai); bunga = saldo bulan lalu × suku bunga ÷ 12. Porsi dibiayai, suku bunga, dan saldo awal kosong, jadi saldo dan bunganya **nol**.
Input: L2.E1.PORSI_DIBIAYAI (kosong), L2.E1.BUNGA_STOK_PCT (kosong).
Saldo awal: L2.E1.SALDO_PEMBIAYAAN (tidak ada, nol).

---

## E. Upah layan langsung, biaya gudang, dan beban pokok

**K-29 Pool biaya gudang.** Sepuluh pool, dengan sifat dan basis alokasi. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti gudang, unit pengering dan sortasi, dan armada operasi.

| No | Pool | Isi | Basis alokasi |
|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × porsi biaya bersama | jam orang |
| 2 | Staf gudang | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama | jam orang |
| 3 | Penyusutan | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK × porsi biaya bersama | jam alat |
| 4 | Listrik | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | jam alat |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | jam alat |
| 6 | Pemeliharaan alat | Bagian dasar: dasar × indeks inflasi | jam alat |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | luas per produk |
| 8 | Keamanan dan kebersihan | Dasar × indeks inflasi | luas per produk |
| 9 | Mutu dan opname | Dasar × indeks inflasi | unit terjual per produk (K-10) |
| 10 | Asuransi persediaan | Dasar × indeks inflasi | luas per produk |

Porsi biaya bersama engine = 1 (paket satu engine; isian ini **wajib 1**, kosong berarti nol).
Input: L2.E1.POOL_LISTRIK_DASAR, L2.E1.POOL_AIR_DASAR, L2.E1.POOL_PEML_ALAT_DASAR, L2.E1.POOL_PEML_BANG_DASAR, L2.E1.POOL_KEAMANAN_DASAR, L2.E1.POOL_MUTU_DASAR, L2.E1.POOL_ASURANSI_STOK_DASAR, L2.E1.LUAS_PRODUK, L2.E1.PORSI_BERSAMA.

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per **jam alat**, pada harga Desember 2026 (di masukan ini ketiganya diisi: 3.000, 300, dan 1.500 per jam alat). Bagian mengikuti kegiatan pool itu = tarif × jumlah jam alat semua produk bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool gudang tunai (pool 4–10), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan ketiga pool dibebankan **langsung** ke produk menurut porsi jam alat produk terhadap jumlah jam alat semua produk, tanpa faktor serap. Bila jumlah jam alat nol, bagian ini nol. Ia menambah biaya gudang per produk (K-32 butir 5).

Input: L2.E1.POOL_LISTRIK_TARIF, L2.E1.POOL_AIR_TARIF, L2.E1.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap. Di masukan ini porsi variabel diisi untuk SDM tidak langsung, listrik, air dan utilitas, dan pemeliharaan alat.
Input: L2.E1.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur.** Utilisasi acuan = yang lebih tinggi antara utilisasi penentu aktivitas (K-22) dan utilisasi ruang simpan (K-23, nol di sini). Faktor serap = yang lebih kecil antara 1 dan (utilisasi acuan ÷ utilisasi kapasitas normal). Bagian tetap yang diserap produk = bagian tetap tiap pool × faktor serap. Beban kapasitas menganggur = jumlah bagian tetap semua pool − jumlah yang diserap, **ditambah** (variabel + tetap terserap) pool yang jumlah basisnya atas semua produk nol (tidak terjadi di masukan ini). Disajikan di beban pokok penjualan bulan itu. Di masukan ini faktor serap 1 di Januari dan Februari dan di bawah 1 di Maret.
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

**K-34 Biaya gudang dan layan.** Per produk = upah layan langsung (K-33) + biaya gudang per produk (K-32). Seluruhnya dibebankan ke beban pokok penjualan **bulan itu**; tidak ada bagian yang masuk persediaan. (Biaya pengeringan dan perlakuan yang **dikapitalisasi** hanya biaya proses per kg di K-26; tenaga dan pool gudang tidak.)

**K-36 Varians biaya gudang.** Pada bulan BP varians nol.
Input: L2.E1.GL_LISTRIK, L2.E1.GL_AIR, L2.E1.GL_PEML_ALAT, L2.E1.GL_PEML_BANG, L2.E1.GL_KEAMANAN, L2.E1.GL_MUTU, L2.E1.GL_ASURANSI_STOK (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah atas semua produk dari beban pokok barang terjual (K-28)
- \+ biaya gudang dan layan semua produk (K-34)
- \+ beban kapasitas menganggur (K-31)
- \+ beban barang rusak dari retur, beban susut dan selisih persediaan, dan penghapusan persediaan (K-28)
- \+ beban penurunan nilai persediaan (K-28a)
- \+ klaim ditolak semua prinsipal (nol, K-28c)
- − insentif dan klaim barang rusak (nol, K-28b)
- \+ beban pokok jasa pendukung (nol, K-17) + varians (nol, K-36).

Klaim saat terima dan biaya proses dikapitalisasi **tidak** muncul sendiri di beban pokok; pengaruhnya lewat biaya rata-rata (K-28). Biaya pengiriman dan biaya saluran ada di beban penjualan, bukan beban pokok.

---

## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Volume jual (unit terkirim, sebelum retur) per kanal × ongkos kirim per unit kanal itu. Di PRD-13 pos ini **kosong (nol)**: biaya pengiriman dihitung engine (K-15a), dan mengisi keduanya berarti menghitung ganda.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi lapis umum.** Pendapatan neto kanal × persen komisi kanal itu, dibayar tunai tanpa PPN. Di PRD-13 pos ini **kosong (nol)**: komisi distributor dihitung engine sebagai biaya saluran (K-15).
Input: L1.8.KOMISI_PCT (kosong).

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan; kosong di masukan ini (nol). Bila diisi: kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING (kosong).

**K-44† Isi beban penjualan.** Pengiriman lapis umum (nol) + komisi lapis umum (nol) + promosi + listing (nol) + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (kendaraan operasional, sewa gudang cabang) + beban kerugian piutang (K-90) + beban penjualan engine. Beban penjualan engine = jumlah atas kanal dari (biaya pengiriman K-15a + biaya saluran K-15 + beban penjualan khusus K-15, nol) + beban garansi (nol, K-17). **Seluruh** beban penjualan engine, termasuk biaya saluran, kena PPN masukan dan masuk utang lain-lain (K-81, K-92).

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

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (operator gudang, pengering, sortasi), TIDAK_LANGSUNG, STAF_PABRIK (staf gudang), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus; jumlah khusus kosong di semua kelompok (K-18). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (diisi untuk LANGSUNG dan TIDAK_LANGSUNG).
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jumlah jam orang semua aktivitas berbasis JAM (K-22) × tarif jam harian + jumlah atas aktivitas berbasis BORONG dari (unit ditangani semua produk di aktivitas itu, K-21 × tarif borongan aktivitas itu)) × indeks upah × (1 + skenario upah). Di masukan ini `terima` berbasis BORONG (15 per kg ditangani), `simpan` BULANAN, dan `ambil dan kemas`, `muat dan kirim`, `retur` berbasis JAM. Aktivitas berbasis BULANAN tidak menimbulkan upah harian. Engine ini tidak punya biaya shift tambahan (K-22a).
Input: L2.E1.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E1.TARIF_BORONG.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus (di masukan: 12, jadi utang bonus naik sepanjang horizon).
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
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

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini mesin pengering baru dibelanjakan Januari dan Februari dan siap pakai Februari.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62 Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (gudang, mesin pengering, rak dan alat angkut) ke pool penyusutan (pool 3, K-29), lalu ke beban pokok lewat biaya gudang per produk atau beban kapasitas menganggur; tidak ada bagian yang masuk persediaan;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini sewa gudang cabang (tujuan JUAL) mulai Februari, 12 juta per bulan untuk 24 bulan, diskonto 12% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak (di masukan ini sisa masa kosong: 6 juta ÷ 12 = 0,5 juta per bulan), dan berhenti saat saldo pembuka habis. Pembayaran Januari 12 juta bermasa 12 bulan menambah 1 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + pool gudang tunai, yaitu pool 4–10 termasuk bagian bertarif K-29a) bulan itu × hari akrual ÷ hari kalender. Beban penjualan engine dan biaya proses dikapitalisasi tidak masuk dasar akrual. Akrual tanpa PPN. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71 Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas). Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Di masukan ini seluruh saldo revolver pembuka dilunasi di Januari.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (K-14: setelah potongan, promo, dan retur) × porsi kena PPN kanal itu, ditambah pendapatan jasa pendukung (nol, K-17). PPN keluaran = dasar × tarif PPN. Porsi kena PPN kecil di kanal benih (sebagian besar benih tidak dipungut PPN) dan setengah di kanal pabrik pakan. Biaya saluran tidak mengubah dasar ini.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian barang dagang + dasar pembelian non-bahan + belanja modal.
- Pembelian barang dagang = jumlah atas produk dari (nilai pembelian + biaya proses dikapitalisasi) (K-26), bruto sebelum klaim saat terima.
- Dasar pembelian non-bahan = 14 pos beban umum tunai + pool gudang tunai (pool 4–10, bagian dasar dan bagian bertarif K-29a) + pengiriman lapis umum (nol) + promosi + listing (nol) + seluruh beban penjualan engine (K-44: biaya pengiriman, biaya saluran, beban penjualan khusus).

PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.
Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi lapis umum, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, uang muka penangkar, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset.

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di PRD-13 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu (K-14) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN dan tidak dikurangi biaya saluran. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan (kosong untuk pabrik pakan). Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan; boleh negatif). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha (pemasok dan penangkar).** Saldo = pembelian barang dagang bulan itu (K-81: nilai pembelian + biaya proses dikapitalisasi) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model. Uang muka penangkar dihitung di K-28c, bukan di sini.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = jumlah saldo persediaan semua produk (K-28, sudah memuat biaya proses dikapitalisasi) dikurangi jumlah saldo penyisihan penurunan nilai (K-28a). Tidak ada bahan dan barang dalam proses terpisah.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (piutang klaim prinsipal, nol, + uang muka penangkar, K-28c) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). Saldo PPN lebih bayar dan PPh badan lebih bayar **tidak** masuk sini (tetap bertanda di K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo bertanda, K-84) + saldo PPN (saldo bertanda, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (utang pembiayaan persediaan, nol, K-28d).

---

## N. Laporan

**K-100 Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, dikurangi beban provisi
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman (berjangka dan revolver) + bunga sewa + bunga pembiayaan persediaan (nol) − pendapatan bunga − laba selisih kurs (nol)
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

  Karena itu bunga, pajak, PPN atas pembelian (termasuk atas belanja modal), uang muka penangkar, dan pembayaran biaya dibayar di muka berada di operasi.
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

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Satuan `unit` berarti kg.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E1.VOL_JUAL_BP | Volume jual per produk × kanal (K-10) = permintaan × pemenuhan × (1 + skenario volume); **sebelum** retur; pasangan tanpa permintaan nol. |
| L2.E1.PDPT_KOTOR | Volume jual × harga daftar × (1 + skenario harga) (K-10); **sebelum** potongan dan retur, tanpa PPN. |
| L2.E1.DISKON | Potongan = pendapatan kotor × diskon pelanggan (K-11); **tidak** termasuk retur dan promo. |
| L2.E1.RETUR | Nilai retur = (kotor − potongan − promo) × tingkat retur (K-13); **termasuk** retur layak dan rusak; **bukan** nilai biaya barang retur. |
| L2.E1.PDPT_NETO | Kotor − potongan − promo − retur per produk × kanal (K-14); **tidak** dikurangi biaya saluran dan tanpa PPN. |
| L2.E1.BIAYA_SALURAN | Komisi saluran per kanal = pendapatan neto kanal × persen komisi saluran (K-15); **bukan** komisi lapis umum (nol). |
| L2.E1.TRIP | Trip armada sendiri per kanal (K-15a) = yang lebih besar dari hitungan titik antar dan hitungan muatan, keduanya × porsi armada sendiri; pecahan, tidak dibulatkan; **tidak** termasuk angkutan pihak ketiga. |
| L2.E1.BIAYA_KIRIM | Biaya pengiriman per kanal (K-15a) = BBM + perawatan + tol + jasa angkut pihak ketiga; **tidak** termasuk gaji sopir dan biaya saluran. |
| L2.E1.UNIT_AKTIVITAS | Kg ditangani per produk × aktivitas (K-21) = unit dibeli × bobot masuk + unit terjual × bobot keluar + unit retur × bobot retur; arus masuk memakai kg **dibeli**, bukan kg layak. |
| L2.E1.JAM_MESIN | Jam alat per aktivitas (K-22) = jumlah atas produk dari kg ditangani × jam alat per kg; **tidak** termasuk jam orang. |
| L2.E1.UTILISASI | Utilisasi per aktivitas (K-22) = yang terbesar dari rasio jam alat, rasio kg ditangani terhadap kapasitas, dan rasio jam orang; **tidak** dibatasi 1. |
| L2.E1.STOK_TARGET | Target stok akhir per produk (K-25) = unit terjual bulan **berikut** × hari (tunggu + siklus + pengaman) ÷ hari kalender bulan itu; Maret memakai penjualan Maret. |
| L2.E1.FAKTOR_TERIMA | Faktor kg layak per kg dibeli (K-25) = (1 − selisih terima) × (1 − susut proses); **termasuk** susut pengeringan dan sortasi. |
| L2.E1.BELI_UNIT | Kg dibeli per produk (K-25) = kebutuhan kg layak ÷ faktor terima; kg **basah sebelum** proses, tidak dibulatkan. |
| L2.E1.STOK_UNIT | Stok akhir kg per produk (K-25) = stok lalu + kg layak − kg terjual + retur layak − susut − dihapus; **tidak** termasuk retur rusak. |
| L2.E1.HARGA_BELI | Harga perolehan per kg dibeli (K-26) = harga beli K-26b × (1 + skenario bahan) + kemasan + ongkos pindah + biaya proses; **termasuk** biaya proses per kg. |
| L2.E1.BELI_RP | Nilai pembelian per produk (K-26) = kg dibeli × (harga beli + kemasan + ongkos pindah); **tidak** termasuk biaya proses dan tidak dikurangi klaim saat terima. |
| L2.E1.PROSES_KAP | Biaya proses dikapitalisasi per produk (K-26) = kg **dibeli** × (energi + perlakuan per kg); **tidak** termasuk tenaga dan pool gudang. |
| L2.E1.KLAIM_TERIMA_RP | Klaim saat terima per produk (K-27) = kg dibeli × selisih terima × (harga beli K-26b × (1 + skenario bahan) + kemasan + ongkos pindah); **tidak** termasuk biaya proses per kg dan **tidak** termasuk kg susut proses. |
| L2.E1.HPP_UNIT | Biaya rata-rata per kg (K-28) = (saldo lalu + pembelian + biaya proses − klaim − rabat − kompensasi) ÷ (stok lalu + kg layak); **tidak** termasuk biaya gudang dan layan. |
| L2.E1.HPP_BARANG | Beban pokok barang terjual per produk (K-28) = (kg terjual − kg retur seluruhnya) × biaya rata-rata; **tidak** termasuk retur rusak, susut, penghapusan, dan biaya layan. |
| L2.E1.SALDO_DAGANG | Saldo persediaan Rp akhir per produk (K-28), **sebelum** penyisihan; termasuk biaya proses yang belum terjual. |
| L2.E1.PENYISIHAN_SALDO | Saldo penyisihan per produk (K-28a) = saldo persediaan × porsi stok berisiko × persen NRV; **saldo**, bukan beban bulan itu. |
| L2.E1.UPAH_VARIABEL | Upah harian dan borongan (K-52) = (jam orang aktivitas JAM × tarif jam + kg ditangani `terima` × tarif borongan) × indeks upah; **tidak** termasuk gaji bulanan LANGSUNG, THR, bonus, dan BPJS; engine tanpa biaya shift. |
| L2.E1.POOL_LISTRIK_GERAK | Bagian listrik mengikuti kegiatan (K-29a) = tarif × jam alat semua produk × indeks inflasi; **tidak** termasuk bagian dasar listrik. |
| L2.E1.POOL_AIR_GERAK | Bagian air dan utilitas mengikuti kegiatan (K-29a) = tarif × jam alat semua produk × indeks inflasi; **tidak** termasuk bagian dasar dan tidak terkena skenario energi. |
| L2.E1.POOL_PEML_ALAT_GERAK | Bagian pemeliharaan alat mengikuti kegiatan (K-29a) = tarif × jam alat semua produk × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E1.OVH_GERAK | Bagian mengikuti kegiatan ketiga pool per produk (K-29a) menurut porsi jam alat produk; **tanpa** faktor serap dan **tidak** termasuk alokasi bagian dasar. |
| L2.E1.FAKTOR_SERAP | Faktor serap (K-31) = min(1; utilisasi acuan ÷ kapasitas normal); utilisasi ruang nol di masukan ini. |
| L2.E1.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap pool dasar yang tidak terserap (+ pool tanpa basis); **tidak** termasuk bagian mengikuti kegiatan. |
| L2.E1.OVH_PRODUK | Biaya gudang per produk (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk upah layan langsung dan beban menganggur. |
| L2.E1.UPAH_PRODUK | Upah layan langsung per produk (K-33) = seluruh biaya SDM LANGSUNG × porsi jam orang produk; **termasuk** upah harian dan borongan, THR, bonus, BPJS. |
| L2.E1.BIAYA_LAYAN | Biaya gudang dan layan per produk (K-34) = upah layan + biaya gudang; seluruhnya beban pokok bulan itu, **tidak** masuk persediaan. |
| L3.PRD13.PORSI_KONTRAK | Porsi kg dibeli dari kontrak penangkar (K-26b) = min(1; kg calon benih ÷ kg dibeli); **bukan** porsi pembelian prinsipal isian. |
| L3.PRD13.FAKTOR_KERING | Faktor setara kering (K-26b) = (1 − kadar air terima) ÷ (1 − kadar air standar); **bukan** faktor susut pengeringan K-26a; hanya tampilan dan cek, **tidak** dipakai di harga beli. |
| L3.PRD13.HARGA_BELI_BASAH | Harga beli per kg **basah** dibeli (K-26b) = porsi kontrak × harga kontrak + (1 − porsi kontrak) × harga harian; **tidak** dibagi faktor setara kering, **sebelum** skenario bahan, dan **tanpa** kemasan, ongkos pindah, dan biaya proses. |
| L3.PRD13.SUSUT_PROSES_HITUNG | Susut proses (K-26a) = 1 − (1 − susut kering) × rendemen sortasi; **tidak** termasuk selisih terima. |
| L3.PRD13.PORSI_BERISIKO | Porsi stok berisiko (K-28a) = min(1; lewat umur + gagal uji); **tidak** dikali persen NRV. |
| L3.PRD13.UANG_MUKA_PENANGKAR | Saldo uang muka per prinsipal (K-28c) = uang muka kontrak + kg benih sumber × nilai per kg; **saldo** akhir bulan, bukan arus kas. |
| L3.PRD13.BIAYA_PROSES_RP | Jumlah biaya proses dikapitalisasi semua produk bulan itu (K-26); **bukan** biaya proses yang sudah dibebankan lewat beban pokok. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya gudang hanya dicatat di akun SDM, penyusutan, dan pool; biaya layan yang dibebankan ke beban pokok laporan (K-34) tidak punya akun sendiri. Biaya proses dan klaim saat terima tidak punya akun laba rugi (masuk akun persediaan).

Hubungan kontrol yang berlaku setiap akhir bulan: (1) jumlah semua akun neraca, termasuk SALDO_LABA yang sudah memuat laba berjalan, adalah nol; (2) jumlah semua akun laba rugi = minus laba bersih kumulatif sejak Januari (K-100) **ditambah** saldo akun IDLE. IDLE adalah satu-satunya akun reklasifikasi di paket ini: ia mencatat ulang bagian biaya tetap yang sudah ada di akun SDM, penyusutan, dan pool, tanpa akun lawan. Di Januari dan Februari IDLE nol, jadi keduanya sama.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| PENJ_DAGANG | pendapatan kotor semua produk dan kanal (K-10); kredit |
| POTONGAN, RETUR | K-11, K-13; debit |
| PROMO_RAFAKSI | nol (K-12) |
| BIAYA_SALURAN | K-15 |
| KIRIM_BBM, KIRIM_PERAWATAN, KIRIM_TOL, KIRIM_JASA | butir 4, 5, 6, 7 K-15a, jumlah kanal |
| JUAL_KHUSUS, BEBAN_GARANSI | nol |
| GDG_LISTRIK, GDG_AIR, GDG_PEML_ALAT | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29a) |
| GDG_PEML_BANG, GDG_KEAMANAN, GDG_MUTU, GDG_ASURANSI | pool 7 sampai 10 |
| IDLE | beban kapasitas menganggur (K-31) |
| HPP | beban pokok barang terjual semua produk (K-28), tanpa biaya layan |
| RUSAK_RETUR, SUSUT_SELISIH, AFKIR | K-28 |
| BEBAN_NRV | beban (pemulihan) penurunan nilai (K-28a); bisa kredit |
| BEBAN_KLAIM_TOLAK, PENGURANG_PRINSIPAL, BEBAN_BUNGA_STOK, VARIANS_GUDANG, PDPT_JASA, HPP_JASA | nol |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | kelima kelompok (K-51 sampai K-55) |
| UPAH_HARIAN | upah harian dan borongan LANGSUNG (K-52) |
| IMBALAN | K-57 |
| KIRIM, KOMISI, LISTING | nol (K-40, K-41, K-43) |
| PROMOSI, CKPN_BEBAN | K-42; beban kerugian piutang K-90 (bisa kredit) |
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
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit); UM_PRINSIPAL = uang muka penangkar (K-28c) |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** titik pesan ulang, hari stok, harga neto dan margin per unit, biaya kirim per unit, muatan per trip, penjualan hilang karena pemenuhan, komitmen pembelian terbuka, bagian variabel beban pokok, upah dan overhead variabel per produk, biaya layan per unit, kontribusi per unit, semua cek kapasitas (unit, jam alat, jam orang, ruang), cek pemenuhan, cek muatan, cek mutasi persediaan, cek klaim, dan cek alokasi.

**Memo lapis khusus:** penjualan rata-rata per hari, hari stok, usulan unit beli, titik pesan ulang, target produksi kontrak, kg calon benih, porsi lolos sertifikasi, harga beli per kg setara kering dan cek kadar air jual (K-26b), rabat per unit dan harga beli neto, nilai unit masuk persediaan (kg layak × harga perolehan termasuk biaya proses), biaya landed di cabang (= harga perolehan per kg, tanpa dimensi kanal), kemasan dan angkut per kg, susut dan rusak per kg terjual, kerugian retur dan kedaluwarsa per kg terjual, nilai susut, nilai stok berisiko, nilai penyisihan, harga jual neto per kg, porsi pendapatan per kanal, margin kotor per kg, retur penjualan total, utang pemasok dan penangkar (= utang usaha K-91), siklus kas per kanal. Kg dikirim ke cabang (L3.PRD13.KG_KIRIM_CABANG) hanya dipakai cek mutasi gudang dan tidak memengaruhi angka.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai (cek lapis khusus tidak dijaga status bulan, jadi nilainya tidak nol di bulan BP; abaikan): stok opname, kg diterima cabang, kg dalam perjalanan, kg retur menurut kartu retur, saldo persediaan menurut buku besar, tujuh pembanding biaya gudang di K-36.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP atau memo): L3.PRD13.STOK_OPNAME, L3.PRD13.TERIMA_CABANG, L3.PRD13.DALAM_PERJALANAN, L3.PRD13.KG_RETUR_AKTUAL, L3.PRD13.KG_KIRIM_CABANG, L2.E1.STOK_AKTUAL_GL.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E1` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| produk `p` | E1 | `benih padi dan jagung`, `benih kedelai dan hortikultura`, `komoditas kering asalan`, `produk kemasan eceran` | K-10; satuan kg |
| kanal `c` | E1 | `kios tani`, `distributor cabang`, `pabrik pakan dan industri` | K-10, K-15a; benih dan kemasan dijual ke dua kanal pertama, komoditas hanya ke pabrik pakan |
| prinsipal `r` | E1 | `penangkar kontrak`, `petani dan pengepul` | K-27, K-28c |
| aktivitas `s` | E1 | `terima`, `simpan`, `ambil dan kemas`, `muat dan kirim`, `retur`; atribut `L2.E1.BASIS_UPAH` = `BORONG`, `BULANAN`, `JAM`, `JAM`, `JAM` | K-20 sampai K-22, K-52 |
| lini jasa `v` | E1 | `jasa pendukung` (tanpa isian) | K-17 |
| pool `g` | E1 | `SDM tidak langsung`, `staf gudang dan toko`, `penyusutan`, `listrik`, `air dan utilitas`, `pemeliharaan alat`, `pemeliharaan bangunan`, `keamanan dan kebersihan`, `mutu dan opname`, `asuransi persediaan` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `rak dan alat angkut gudang` (`PABRIK`), `mesin pengering baru` (`PABRIK`; belanja Jan dan Feb, siap Feb), `kendaraan operasional lama` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `gudang cabang`, atribut `L1.12.TUJUAN_SEWA=JUAL` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E1.PRODUK, L2.E1.KANAL, L2.E1.PRINSIPAL, L2.E1.AKTIVITAS, L2.E1.LAYANAN, L2.E1.POOL (lewat `anggota.csv` lingkup E1); L3.PRD13.PRODUK, L3.PRD13.KANAL, L3.PRD13.PRINSIPAL, L3.PRD13.AKTIVITAS (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Tidak ada rumus yang merujuk nama anggota produk, kanal, prinsipal, atau aktivitas secara langsung; yang wajib persis adalah nilai atribut basis upah (`JAM`, `BORONG`, `BULANAN`), nama kelompok `k`, tujuan `u`, dan jenis fasilitas.
- Urutan pool menentukan basis alokasi (K-29).
- Isian teks lain: status `BP`; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini yang benar-benar nol:
- luas kontrak komoditas kering asalan dan produk kemasan eceran (porsi lolos nol, K-26b);
- daya kecambah minimum komoditas kering asalan (porsi gagal uji nol, K-28a);
- titik antar per trip dan kapasitas muat kanal pabrik pakan (trip nol, K-15a);
- kapasitas ruang simpan (utilisasi ruang nol, K-23).

Jaga lain tidak bernilai nol pada masukan ini: unit dibeli (porsi kontrak, K-26b), (1 − kadar air akhir) (K-26a), (1 − kadar air standar) dan faktor setara kering (keduanya hanya cek dan tampilan, K-26b), unit per titik antar (K-15a), jam tersedia, kapasitas unit, dan jam orang tersedia tiap aktivitas (K-22), jumlah jam alat (K-29a), jumlah basis tiap pool (K-32), dan stok lalu + kg layak tiap produk (K-28).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol: faktor terima tiap produk (K-25); kapasitas normal (K-31); jumlah jam orang semua produk (K-33); hari kalender; umur aset dan masa sewa (K-62, K-64).
