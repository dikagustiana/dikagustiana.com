# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-20 (kayu olahan dan mebel dalam satu entitas)

Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus PRD-20.
- **E3 (unit kayu olahan, konversi rendemen, satuan m³ papan):** kayu bulat digergaji (rendemen 50%, sebetan dan serbuk 44% menjadi produk ikutan pada nilai realisasi neto) lalu dikeringkan di kiln; papan kering dijual ke pihak luar dan ditransfer ke unit mebel pada biaya per m³; shift cadangan di penggergajian (tidak terbuka di masukan ini).
- **E2 (unit mebel, resep dan stasiun, satuan buah):** mebel ruang makan, ruang tidur, lemari dan rak; papan dari unit kayu olahan, bahan lain dibeli pada harga landed; reject per stasiun, sebagian dijual sebagai produk KW dan sebagian didaur ulang; harga ekspor USD × kurs; shift tambahan di stasiun komponen.

Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03 dan PRD-04 (registry lapis umum dan antarmuka engine paket ini sama dengan PRD-04). Kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus kedua engine dan PRD-20, dengan subjudul per engine: E3 memakai nomor K-10 sampai K-37, E2 memakai nomor K-110 sampai K-137, dan aliran antar-engine ada di E.3 (K-140 sampai K-143). Kata "kanal" di lapis umum berarti salah satu dari lima kanal paket (K-140).

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, dan persen ditulis sebagai pecahan. Satuan produk E3 adalah **m³ papan** (kayu bulat dan sebetan juga dalam m³); satuan produk E2 adalah **buah** mebel. Bahan E2 memakai satuannya sendiri: m³ untuk papan, pcs untuk hardware, kg untuk lem, liter untuk cat, satuan untuk amplas dan kemasan. Energi dalam kWh (listrik) atau satuan energi (panas boiler, udara tekan). Jam berarti jam mesin atau jam orang menurut konteks.

M³, buah, satuan bahan, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara, kecuali shift tambahan yang dibulatkan ke atas (K-22a, K-122a): hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, harga sebetan, harga produk KW, harga transfer, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi kedua engine (K-36, K-136) dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dasar pool tunai dan tarif pool mengikuti kegiatan kedua engine (K-29, K-29a, K-129, K-129a), dan harga energi proses kedua engine (K-28, K-128).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian dan tarif borongan kedua engine (K-33, K-133, K-52), dan biaya per shift tambahan kedua engine (K-22a, K-122a).
- Tidak diindeks (nilai nominal bulan itu): harga jual papan dan mebel (K-10, K-110; harga ekspor ikut kurs bulan itu), harga sebetan (K-15), harga bersih produk KW (K-115), harga pesanan, ongkos, dan potongan bahan kedua engine (K-25, K-125), harga transfer (K-142), ongkos kirim per unit, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: volume jual kedua engine. Volume kanal transfer tetap sama dengan pembelian papan E2, karena tautannya membagi dulu dengan faktor yang sama (K-142);
- SKEN_HARGA: harga jual daftar kedua engine, termasuk harga ekspor (K-10, K-110), dan harga sebetan, baik untuk pendapatan maupun nilai realisasi netonya (K-15, K-23a). Harga transfer tidak berubah karena dinetralkan (K-142). Harga bersih produk KW tidak dikali (K-115);
- SKEN_BAHAN: harga bahan kedua engine (K-25, K-125). Harga papan di E2 tidak berubah karena dinetralkan (K-142);
- SKEN_ENERGI: harga energi proses kedua engine (K-28, K-128) dan pool listrik pabrik kedua engine, bagian dasar dan bagian mengikuti kegiatan (K-29, K-29a, K-129, K-129a);
- SKEN_UPAH: dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya shift tambahan kedua engine (K-51, K-33, K-133, K-22a, K-122a).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga kontrak ekspor mebel dalam USD dikonversi dengan kurs bulan itu menjadi harga jual rupiah (K-110); piutang ekspor tidak direvaluasi. Harga bahan dalam USD (kedua engine) juga dikonversi dengan kurs bulan itu; di masukan ini harga USD bahan kosong. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L3.PRD20.HARGA_KONTRAK_USD, L2.E2.HARGA_USD, L2.E3.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Kanal, volume, dan pendapatan

Paket ini memakai dua engine dalam satu entitas industri kayu olahan dan mebel.
- **Engine kayu olahan (E3)**, konversi rendemen: satu produk `papan kayu kering`, satuan **m³ papan**, dengan produk ikutan `sebetan dan serbuk`. Nomor kebijakannya K-10 sampai K-37.
- **Engine mebel (E2)**, produksi berbasis resep dan stasiun: `mebel ruang makan`, `mebel ruang tidur`, `lemari dan rak`, satuan **buah** (di `POS-RINCI.csv` ditulis `unit`). Nomor kebijakannya K-110 sampai K-137.

Kedua engine **tidak** memakai kanal bersama. E3 punya dua kanal: `penjualan kayu olahan ke pihak luar` dan `transfer ke produksi mebel`. E2 punya tiga kanal: `ekspor per kontainer`, `pembeli lokal dan toko mebel`, `proyek dan institusi`. Lapis umum memakai kelima kanal itu (K-140). Seluruh penjualan kanal transfer adalah penjualan internal papan ke unit mebel, pada harga sebesar biaya per m³ papan, dan dieliminasi (K-142). Biaya SDM pabrik dan penyusutan pabrik lapis umum dibagi 35% ke E3 dan 65% ke E2 (K-141). Aliran antar-engine ada di K-140 sampai K-143.

Dalam bagian engine, "per kanal" berarti per kanal **milik engine itu**. Angka engine untuk pasangan produk dan kanal yang volumenya kosong bernilai nol. Kata "bulan berikut" mengikuti K-03: di Maret dipakai angka Maret sendiri.

### B.1 Engine kayu olahan (E3)

**K-10 Volume jual dan pendapatan kotor E3.** Pendapatan diakui pada bulan barang dikirim atau diserahkan. Tidak ada pendapatan diterima di muka, konsinyasi, atau kontrak menurut progres.
- Kanal pihak luar: volume jual = volume isian (240 / 150 / 300 m³) × (1 + skenario volume). Harga daftar 7.800.000 per m³, tanpa PPN, tidak diindeks, sama setiap bulan; harga setelah skenario = harga daftar × (1 + skenario harga).
- Kanal transfer: volume dan harganya **tidak diisi**, tetapi ditautkan lapis khusus ke unit mebel (K-142): volume jual = m³ papan yang **dibeli** unit mebel bulan itu (K-126), dan harga = biaya rata-rata per m³ papan kering bulan itu (K-35).
- Pendapatan kotor = volume jual × harga.

Input: L2.E3.VOL_JUAL, L2.E3.HARGA (kanal pihak luar, diisi langsung; jangan mengisi sel kanal transfer).
Sel kanal transfer diisi oleh pos rinci L3.PRD20.TRANSFER_VOL dan L3.PRD20.TRANSFER_HARGA (K-142).

**K-11 Potongan dagang E3.** Potongan = pendapatan kotor × persen program dagang kanal itu: pihak luar 3%; kanal transfer kosong (nol). Potongan mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: L3.PRD20.TRADE_E3 (per kanal; mengisi L2.E3.DISKON_PCT; jangan mengisi L2.E3.DISKON_PCT).

**K-12 Klaim pelanggan E3.** Klaim = pendapatan kotor (bukan sesudah potongan) × persen klaim. Hanya kanal pihak luar, 0,4%. Klaim mengurangi pendapatan pada bulan penjualan.
Input: L2.E3.KLAIM_PCT.

**K-13 Retur E3.** Retur = (pendapatan kotor − potongan) × persen retur. Hanya kanal pihak luar, 0,5%. Retur mengurangi pendapatan pada bulan penjualan. Barang retur **tidak** kembali ke persediaan, beban pokok tetap dihitung dari volume jual penuh, dan tidak ada biaya penanganan retur.
Input: L3.PRD20.RETUR_E3 (mengisi L2.E3.RETUR_PCT; jangan mengisi L2.E3.RETUR_PCT).

**K-14 Pendapatan neto E3.** Per kanal = kotor − potongan − klaim − retur. Kanal transfer tidak punya potongan, klaim, dan retur, jadi pendapatan netonya = volume transfer × biaya per m³ papan. Angka ini **sebelum** eliminasi. Ia dipakai sebagai dasar penjualan internal (K-142) dan dasar komisi lapis umum (K-41; komisi kanal transfer kosong). Dasar piutang dan dasar PPN keluaran per kanal E3 = pendapatan neto kanal × (1 − porsi penjualan internal kanal itu): kanal transfer berporsi 1, jadi dasarnya nol; kanal pihak luar 100%.

**K-15 Penjualan sebetan dan serbuk (produk ikutan).** Sebetan terbentuk di penggergajian (K-23a) dan dijual dari persediaannya (K-23b).
- Pendapatan sebetan = m³ sebetan terjual × harga jual sebetan (160.000 per m³) × (1 + skenario harga).
- Pendapatan ini disajikan di pendapatan bersih sebagai "penjualan produk sampingan". Ia dianggap tunai (tanpa piutang) dan dikenai PPN keluaran penuh pada tarif umum, tanpa porsi kena PPN kanal.
- Beban olah dan jual sebetan = pendapatan sebetan × 15%. Beban ini masuk beban penjualan (K-44), dasar PPN masukan, dan utang lain-lain, tetapi tidak masuk akrual.

Input: L3.PRD20.HARGA_SEBETAN (mengisi L2.E3.HARGA_IKUTAN), L3.PRD20.BIAYA_SEBETAN (mengisi L2.E3.BIAYA_IKUTAN_PCT). Jangan mengisi kedua baris L2 itu.

**K-16 Pendapatan E3 yang dikirim ke lapis umum.** E3 mengirim pendapatan neto per kanal (K-14) dan penjualan sebetan (K-15). Eliminasi penjualan internal terjadi sekali di lapis umum (K-142).
Input: L3.PRD20.PORSI_INTERNAL_E3 (1; mengisi L2.E3.PORSI_INTERNAL kanal transfer; jangan mengisi L2.E3.PORSI_INTERNAL).

**K-17 Blok E3 yang tidak hidup.** Blok berikut netral karena isiannya kosong:
- kontrak menurut progres (pendapatan progres, aset dan liabilitas kontrak);
- royalti dan iuran atas penjualan dengan utangnya;
- cukai, pita, pajak rokok, penundaan dan jaminannya, PPN atas harga jual eceran;
- cadangan penurunan nilai barang jadi (kosong berarti tanpa cadangan);
- penghapusan barang jadi di gudang (persen kosong: tidak ada unit dihapus dan tidak ada afkir, K-23, K-35);
- kemasan beredar dan jaminannya;
- aset tetap dan provisi yang dikelola engine;
- hak ambil-atau-bayar bahan. Bila diisi, pembayarannya menjadi uang muka di aset operasi lain (K-95) dan masuk dasar PPN masukan (K-81), sedangkan bagian yang dipakai atau hangus masuk beban pokok E3 (K-37). Ketiga isian dan saldo awalnya kosong, jadi semuanya nol;
- beban penjualan khusus per kanal E3;
- harga bahan dalam USD, proses ulang (rework), bahan yang mengikuti produk jadi, dan tarif borongan per produk;
- penanda "tidak melalui tahap": papan melewati kedua tahap.

Input: L2.E3.NILAI_KONTRAK, L2.E3.PCT_SELESAI, L2.E3.BEBAN_ROYALTI, L2.E3.HARI_BAYAR_ROYALTI, L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.PENGHAPUSAN_PCT, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.CAPEX_ASET_LAIN, L2.E3.DEPLESI_ASET_LAIN, L2.E3.BEBAN_PROVISI, L2.E3.AKRESI_LAIN, L2.E3.REALISASI_PROVISI, L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN, L2.E3.BEBAN_JUAL_LAIN, L2.E3.HARGA_USD, L2.E3.REWORK_PCT, L2.E3.RESEP_KELUAR, L2.E3.TARIF_BORONG_PRODUK, L2.E3.TIDAK_LEWAT (semuanya kosong).
Saldo awal (nol): L2.E3.SALDO_ASET_LAIN, L2.E3.SALDO_HAK_BAHAN, L2.E3.SALDO_PROVISI_LAIN, L2.E3.SALDO_UTANG_ROYALTI, L2.E3.SALDO_ASET_KONTRAK, L2.E3.SALDO_LIAB_KONTRAK, L2.E3.PITA_STOK_UNIT, L2.E3.PITA_SALDO, L2.E3.CUKAI_JADI_SALDO, L2.E3.UTANG_CUKAI, L2.E3.UTANG_PAJAK_ROKOK, L2.E3.CAD_NRV, L2.E3.KEM_PASAR, L2.E3.KEM_MILIK, L2.E3.SALDO_KEMASAN, L2.E3.SALDO_JAMINAN.

### B.2 Engine mebel (E2)

**K-110 Volume jual dan pendapatan kotor E2.** Pengakuan sama dengan K-10. Per produk dan kanal: volume jual = volume isian × (1 + skenario volume); pendapatan kotor = volume jual × harga × (1 + skenario harga). Harga per buah, tanpa PPN, tidak diindeks. Ketiga produk dijual di ketiga kanal.
- Pembeli lokal dan toko: 3.400.000 (ruang makan), 4.300.000 (ruang tidur), 2.700.000 (lemari dan rak).
- Proyek dan institusi: 3.100.000, 3.950.000, 2.450.000.
- Ekspor per kontainer: harga kontrak dalam USD × kurs bulan itu (16.200 / 16.250 / 16.300). Harga kontrak 190, 245, dan 155 USD per buah. Contoh ruang makan Januari: 190 × 16.200 = 3.078.000. Selisih kurs atas piutang ekspor tidak dihitung.

Input: L2.E2.VOL_JUAL, L2.E2.HARGA (kanal lokal dan proyek, diisi langsung), L3.PRD20.HARGA_KONTRAK_USD dan L1.1.KURS (harga ekspor mengisi L2.E2.HARGA kanal ekspor; jangan mengisi sel itu).
Harga ekspor dalam rupiah adalah pos rinci L3.PRD20.HARGA_FOB.

**K-111 Potongan dagang E2.** Potongan = pendapatan kotor × persen program dagang kanal, sama untuk ketiga produk di satu kanal: ekspor 1%, pembeli lokal dan toko 12%, proyek dan institusi 5%.
Input: L3.PRD20.TRADE_E2 (per kanal; mengisi L2.E2.DISKON_PCT; jangan mengisi L2.E2.DISKON_PCT).

**K-112 Klaim pelanggan E2.** Klaim = pendapatan kotor × persen klaim. Hanya kanal ekspor, 0,6% untuk ketiga produk.
Input: L2.E2.KLAIM_PCT.

**K-113 Retur E2.** Retur = (pendapatan kotor − potongan) × persen retur. Hanya kanal pembeli lokal dan toko: ruang makan 1%, ruang tidur 0,8%, lemari dan rak 1,2%. Barang retur tidak kembali ke persediaan, dan tidak ada biaya penanganan retur.
Input: L3.PRD20.RETUR_E2 (mengisi L2.E2.RETUR_PCT; jangan mengisi L2.E2.RETUR_PCT).

**K-114 Pendapatan neto E2.** Per produk dan kanal = kotor − potongan − klaim − retur. Pendapatan neto per kanal E2 = jumlah atas ketiga produk. E2 tidak menjual ke engine lain: porsi penjualan internal E2 kosong, jadi dasar piutang dan dasar PPN per kanal E2 = pendapatan neto kanal itu. Kanal ekspor tetap menjadi dasar piutang, tetapi porsi kena PPN-nya kosong (K-80, K-90).
Input: L2.E2.PORSI_INTERNAL (kosong).

**K-115 Produk KW (hidup).** Sebagian unit reject dijual sebagai produk kualitas kedua.
- Unit reject produk = input produksi (K-121a) − volume produksi (K-123). Ini **semua** unit yang hilang di ketiga stasiun yang punya reject.
- Penjualan produk KW = unit reject × porsi reject yang terjual sebagai KW × harga bersih KW per buah.
- Porsi: ruang makan 50%, ruang tidur 50%, lemari dan rak 40%. Harga bersih: 1.200.000, 1.500.000, 900.000. Harga ini tidak diindeks dan **tidak** dikali skenario harga.
- Unit reject yang dikembalikan sebagai bahan daur ulang (K-124) tidak mengurangi unit reject di sini.

Penjualan KW disajikan di pendapatan bersih sebagai "penjualan produk sampingan" bersama penjualan sebetan. Ia tunai (tanpa piutang), dikenai PPN keluaran penuh, dan tidak dikenai komisi. Penjualan KW **tidak** mengurangi biaya produksi mebel, dan tidak ada persediaan produk KW.
Input: L3.PRD20.GRADE_KW_E2 (mengisi L2.E2.GRADE2_PCT), L3.PRD20.NRV_KW_E2 (mengisi L2.E2.NRV_GRADE2). Jangan mengisi kedua baris L2 itu.

**K-116 Pendapatan E2 yang dikirim ke lapis umum.** E2 mengirim pendapatan neto per kanal (K-114) dan penjualan produk KW (K-115) sebagai pendapatan sampingan.

**K-117 Blok E2 yang tidak hidup.** Semua input blok berikut kosong, sehingga blok netral:
- liabilitas rabat dan retur terutang dengan tagihan brutonya, serta aset hak pengembalian barang;
- garansi produk dan provisinya;
- royalti dan utangnya; PPnBM dengan utang dan piutangnya;
- cukai, pita, pajak rokok, penundaan dan jaminannya; PPN atas harga jual eceran;
- cadangan penurunan nilai barang jadi dan cadangan usang bahan dan barang jadi;
- penghapusan barang jadi di gudang (persen kosong: tidak ada unit dihapus dan tidak ada afkir);
- kapitalisasi biaya pengembangan dari pool SDM pabrik. Porsi kapitalisasi kosong, jadi pool 1 dan 2 E2 seluruhnya tetap di overhead (K-129);
- basis pakai bahan dan stasiun titik pakai (K-124: kosong berarti semua bahan mengikuti input), tarif borongan per produk, harga bahan dalam USD;
- penanda rute "tidak lewat": ketiga produk melewati keempat stasiun;
- beban penjualan khusus per kanal E2.

Input: L2.E2.HARI_LIAB_DISKON, L2.E2.HARI_LIAB_RETUR, L2.E2.HAK_KEMBALI_PCT, L2.E2.GARANSI_PCT, L2.E2.GARANSI_UNIT, L2.E2.GARANSI_PAKAI_PCT, L2.E2.ROYALTI_PCT, L2.E2.ROYALTI_MIN, L2.E2.HARI_BAYAR_ROYALTI, L2.E2.PPNBM_TARIF, L2.E2.HARI_SETOR_PPNBM, L2.E2.PUNGUT_TARIF, L2.E2.PUNGUT_PAJAK_PCT, L2.E2.PUNGUT_PORSI_KELUAR, L2.E2.PUNGUT_RUSAK_PCT, L2.E2.PUNGUT_DIO_PITA, L2.E2.PUNGUT_TUNDA_PCT, L2.E2.PUNGUT_HARI_TUNDA, L2.E2.PUNGUT_JAMINAN_PCT, L2.E2.PUNGUT_REFUND_PCT, L2.E2.PPN_HT_HJE, L2.E2.PPN_HT_TARIF, L2.E2.CAD_NRV_UNIT, L2.E2.USANG_BAHAN_PCT, L2.E2.USANG_JADI_PCT, L2.E2.PENGHAPUSAN_PCT, L2.E2.PORSI_KAPITAL, L2.E2.MASA_AMORT_PENGEMBANGAN, L2.E2.SISA_MASA_PENGEMBANGAN_AWAL, L2.E2.BASIS_PAKAI, L2.E2.STASIUN_PROSES, L2.E2.TARIF_BORONG_PRODUK, L2.E2.HARGA_USD, L2.E2.TIDAK_LEWAT, L2.E2.BEBAN_JUAL_LAIN (semuanya kosong).
Saldo awal (nol): L2.E2.PITA_STOK_UNIT, L2.E2.PITA_SALDO, L2.E2.CUKAI_JADI_SALDO, L2.E2.UTANG_CUKAI, L2.E2.UTANG_PAJAK_ROKOK, L2.E2.CAD_NRV, L2.E2.SALDO_GARANSI, L2.E2.AMORT_PENGEMBANGAN_AWAL, L2.E2.SISA_PENGEMBANGAN_AWAL, L2.E2.SALDO_PENGEMBANGAN, L2.E2.SALDO_UTANG_ROYALTI, L2.E2.LIAB_DISKON, L2.E2.LIAB_RETUR, L2.E2.PIUTANG_BRUTO, L2.E2.ASET_HAK, L2.E2.UTANG_PPNBM, L2.E2.PIUTANG_PPNBM, L2.E2.CAD_USANG_BAHAN, L2.E2.CAD_USANG_JADI.

---

## C. Kapasitas, alur produksi, dan rencana produksi

Hari kerja (K-05): Januari 31 − 6 = 25, Februari 28 − 5 = 23, Maret 31 − 5 = 26.

### C.1 Engine kayu olahan (E3): tahap, rendemen, sebetan, dan rencana produksi

Ada dua tahap berurutan: `penggergajian` lalu `pengeringan kiln`. Papan melewati keduanya. Satuan masuk penggergajian adalah m³ kayu bulat; satuan keluar dan satuan tahap kiln adalah m³ papan.

**K-20 Jam tersedia E3 (shift dasar).** Jam tersedia per tahap = hari kerja × shift per hari × jam efektif per shift × jumlah lini × (1 − persen henti tahap itu). Di masukan ini 8 jam per shift:
- penggergajian: 2 lini, 1 shift, henti 10%;
- pengeringan kiln: 3 kiln (lini), 3 shift, henti 5%.

Kapasitas input per jam, operator per lini, dan jumlah pekerja harian hanya dipakai pembanding kapasitas dan cek jumlah orang (memo, bagian O.3).
Input: L2.E3.LINI, L2.E3.SHIFT, L2.E3.JAM_SHIFT, L2.E3.HENTI_PCT. Memo: L2.E3.KAP_JAM, L2.E3.ORANG_PER_LINI, L2.E3.HC_HARIAN.

**K-21 Rendemen dan m³ masuk tahap.** Rendemen suatu tahap = m³ keluar bagus ÷ m³ masuk tahap itu:
- penggergajian: rendemen gergaji papan terhadap kayu bulat, 0,5 (diisi langsung sebagai rendemen; sebetan **tidak** dikurangkan lagi);
- pengeringan kiln: 1 − susut pecah dan melengkung = 1 − 0,04 = 0,96.

Rendemen yang tidak diisi dianggap 1. M³ keluar tahap = m³ masuk × rendemen. M³ keluar kiln = volume produksi (K-23). Karena itu m³ masuk kiln = volume produksi ÷ 0,96, dan m³ masuk penggergajian = volume produksi ÷ (0,5 × 0,96) = volume produksi ÷ 0,48. M³ masuk penggergajian disebut **input produksi** (kayu bulat masuk lini).

Susut tak terpakai per tahap = m³ masuk × (1 − rendemen − porsi sebetan): penggergajian 1 − 0,5 − 0,44 = 6% (susut ukur), kiln 4%. Angka ini memo neraca massa.
Input: L3.PRD20.REND_GERGAJI (mengisi L2.E3.REND_PCT penggergajian), L3.PRD20.SUSUT_KILN (lewat rendemen kiln mengisi L2.E3.REND_PCT kiln). Jangan mengisi L2.E3.REND_PCT.

**K-22 Jam mesin, jam orang, utilisasi E3.** Jam mesin per tahap = m³ **masuk** tahap × jam mesin per m³ masuk: penggergajian 0,25, kiln 2,5. Jam orang dengan cara yang sama: penggergajian 1,2, kiln 0,4 per m³ masuk. Jam mesin dan jam orang **per produk** = jumlah atas kedua tahap.

Utilisasi tahap = jam mesin ÷ jam tersedia **shift dasar** (K-20); tahap dengan jam tersedia nol berutilisasi nol. Utilisasi penentu E3 = utilisasi tertinggi di antara kedua tahap. Di masukan ini tahap penentu adalah pengeringan kiln di ketiga bulan: di bawah normal 0,85 di Januari, dan di atasnya (tetapi di bawah 1) di Februari dan Maret.
Input: L3.PRD20.JAM_GERGAJI (mengisi L2.E3.JAM_MESIN_UNIT penggergajian), L3.PRD20.JAM_KILN_M3 (mengisi L2.E3.JAM_MESIN_UNIT kiln), L3.PRD20.JAM_ORANG_E3 (mengisi L2.E3.JAM_ORANG_UNIT). Jangan mengisi L2.E3.JAM_MESIN_UNIT dan L2.E3.JAM_ORANG_UNIT.

**K-22a Shift tambahan E3.** Tiap tahap boleh punya shift cadangan. Di masukan ini hanya penggergajian yang punya satu shift cadangan, dengan biaya 30 juta per shift per bulan.
- Jam mesin per shift = hari kerja × jam per shift × jumlah lini × (1 − persen henti).
- Kekurangan jam = jam mesin dibutuhkan − jam tersedia shift dasar; bila negatif dipakai nol.
- Shift tambahan dibuka = yang lebih kecil antara shift cadangan dan (kekurangan jam ÷ jam mesin per shift, **dibulatkan ke atas** ke bilangan bulat). Bila shift cadangan kosong atau jam per shift nol, tidak ada shift dibuka.
- Biaya shift tambahan tahap = shift dibuka × biaya per shift × indeks upah × (1 + skenario upah).

Di masukan ini utilisasi penggergajian selalu di bawah 1, jadi **tidak ada** shift E3 yang dibuka dan biaya shift E3 nol di ketiga bulan.

Bila dibuka, biaya shift E3 **tidak** termasuk upah harian dan borongan engine E3 (K-33 butir 1). Ia baru ditambahkan pada upah harian yang dikirim E3 ke lapis umum (K-52, K-143), lalu dibagi ke kedua engine lewat biaya SDM LANGSUNG (K-141). Shift tambahan **tidak** mengubah utilisasi dan faktor serap. Jam tersedia termasuk shift tambahan hanya dipakai cek kapasitas dan kebutuhan operator (memo).
Input: L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR.

**K-23 Rencana barang jadi E3.** Untuk papan (m³):
- Volume jual papan = kanal pihak luar + kanal transfer (K-10).
- Target stok akhir = volume jual bulan berikut (kedua kanal) × 8 hari ÷ hari kalender **bulan itu**.
- Volume produksi = volume jual + target stok akhir + unit dihapus (nol, K-17) − stok awal; bila negatif dipakai nol.
- Stok akhir = stok awal + produksi − jual.

Contoh Januari: (240 + 244,12) + (150 + 342,42) × 8 ÷ 31 − 120 = 491,19 m³. Volume transfer berasal dari pembelian papan E2 (K-126), jadi hitung rencana E2 sampai pembelian satuan papan lebih dahulu.
Input: L2.E3.DIO_JADI (diisi langsung).
Saldo awal: L2.E3.STOK_JADI_UNIT.

**K-23a Sebetan terbentuk dan kreditnya.** Sebetan dan serbuk terbentuk = m³ masuk penggergajian × 0,44.
- Nilai realisasi neto per m³ sebetan = harga sebetan × (1 + skenario harga) × (1 − 15%) = 136.000.
- Sebetan dinilai pada nilai realisasi neto saat terbentuk: nilai masuk persediaan sebetan = m³ terbentuk × nilai realisasi neto.
- Jumlah yang sama **mengurangi** biaya produksi papan (kredit sebetan).

Input: L3.PRD20.SEBETAN_PCT (mengisi L2.E3.KOEF_IKUTAN sebetan di penggergajian; jangan mengisi L2.E3.KOEF_IKUTAN), L3.PRD20.HARGA_SEBETAN, L3.PRD20.BIAYA_SEBETAN.

**K-23b Persediaan dan penjualan sebetan.**
- Target stok akhir = sebetan terbentuk bulan berikut × 7 hari ÷ hari kalender bulan itu.
- M³ terjual = stok awal + terbentuk − target stok akhir; bila negatif, nol. Stok akhir = stok awal + terbentuk − terjual.
- Nilai rata-rata per m³ (rata-rata tertimbang bulanan) = (saldo Rp awal + nilai masuk bulan itu) ÷ (stok awal + m³ terbentuk); nol bila pembaginya nol.
- Beban pokok sebetan = m³ terjual × nilai rata-rata. Saldo akhir Rp = saldo awal + nilai masuk − beban pokok sebetan.

Beban pokok sebetan masuk beban pokok E3 (K-37). Pendapatannya di K-15 memakai harga jual penuh, bukan nilai realisasi neto.
Input: L2.E3.DIO_IKUTAN (diisi langsung, 7).
Saldo awal: L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN.

### C.2 Engine mebel (E2): stasiun, reject, dan rencana produksi

Ada empat stasiun berurutan dari hulu ke hilir: `komponen`, `perakitan`, `ampelas dan finishing`, `kemas`. Ketiga produk melewati keempatnya.

**K-120 Jam tersedia E2 (shift dasar).** Jam tersedia per stasiun = hari kerja × shift per hari × jam efektif per shift × jumlah lini × (1 − persen henti). Di masukan ini 8 jam per shift dan 2 shift di semua stasiun:
- komponen (CNC): 4 lini, henti 8%;
- perakitan: 2 lini, henti 5%;
- ampelas dan finishing: 2 lini, henti 6%;
- kemas: 1 lini, henti 5%.

Kapasitas per jam, operator per lini, dan pekerja harian hanya memo.
Input: L2.E2.LINI, L2.E2.SHIFT, L2.E2.JAM_SHIFT, L2.E2.HENTI_PCT. Memo: L2.E2.KAP_JAM, L2.E2.ORANG_PER_LINI, L2.E2.HC_HARIAN.

**K-121 Rute produk.** Satu daftar stasiun berlaku untuk semua produk. Penanda "tidak lewat" kosong, jadi ketiga produk melewati keempat stasiun (K-117).

**K-121a Alur unit antarstasiun dan reject.** Persen reject stasiun adalah persen dari unit yang **masuk** stasiun itu:

| Produk | Komponen | Perakitan | Ampelas dan finishing | Kemas |
|---|---|---|---|---|
| mebel ruang makan | 3% | 1,5% | 2% | – |
| mebel ruang tidur | 3% | 2% | 2,5% | – |
| lemari dan rak | 2,5% | 1% | 1,5% | – |

Reject finishing adalah unit yang tidak cocok dengan sampel pembeli. Untuk produk p:
1. Faktor hilir stasiun s = hasil kali (1 − reject) atas stasiun dari s sampai stasiun terakhir.
2. Unit masuk stasiun = volume produksi (K-123) ÷ faktor hilir stasiun itu. Unit keluar stasiun = unit masuk × (1 − reject).
3. **Input produksi** = unit masuk stasiun komponen = volume produksi ÷ ((1 − reject komponen) × (1 − reject perakitan) × (1 − reject finishing)).

Contoh ruang makan: input produksi = volume produksi ÷ (0,97 × 0,985 × 0,98).
Input: L3.PRD20.REJECT_KOMPONEN, L3.PRD20.REJECT_RAKIT, L3.PRD20.REJECT_FINISH (mengisi L2.E2.REJECT_PCT; jangan mengisi L2.E2.REJECT_PCT).

**K-122 Jam mesin, jam orang, utilisasi E2.** Jam mesin stasiun = jumlah atas produk dari unit **masuk** stasiun × jam mesin per unit masuk. Jam orang sama, memakai jam orang per unit masuk. Utilisasi stasiun = jam mesin ÷ jam tersedia shift dasar (nol bila jam tersedia nol). Utilisasi penentu E2 = utilisasi tertinggi di antara keempat stasiun. Di masukan ini stasiun penentu adalah komponen di ketiga bulan, di atas 1 di Februari dan Maret. Jam mesin dan jam orang per produk = jumlah atas semua stasiun.

| Per unit masuk | Ruang makan | Ruang tidur | Lemari dan rak |
|---|---|---|---|
| Jam mesin komponen | 0,8 | 1 | 0,7 |
| Jam mesin perakitan | 0,3 | 0,4 | 0,3 |
| Jam mesin ampelas dan finishing | 0,25 | 0,3 | 0,25 |
| Jam mesin kemas | 0,1 | 0,1 | 0,1 |
| Jam orang komponen | 2,2 | 2,8 | 2 |
| Jam orang perakitan | 1,5 | 2 | 1,6 |
| Jam orang ampelas dan finishing | 1,8 × 1,08 = 1,944 | 2,2 × 1,06 = 2,332 | 1,6 × 1,05 = 1,68 |
| Jam orang kemas | 0,4 | 0,5 | 0,4 |

Jam orang finishing = jam dasar × (1 + porsi unit yang diulang finishing). Porsi ulang finishing: 8%, 6%, 5%.
Input: L3.PRD20.JAM_MESIN_KOMP (mengisi L2.E2.JAM_MESIN_UNIT komponen), L2.E2.JAM_MESIN_UNIT (tiga stasiun lain, diisi langsung), L3.PRD20.JAM_KOMPONEN, L3.PRD20.JAM_RAKIT, L3.PRD20.JAM_FINISH_DASAR, L3.PRD20.FINISH_ULANG, L3.PRD20.JAM_KEMAS_E2 (mengisi L2.E2.JAM_ORANG_UNIT; jangan mengisi L2.E2.JAM_ORANG_UNIT).

**K-122a Shift tambahan E2.** Aturannya sama dengan K-22a. Di masukan ini hanya stasiun komponen yang punya satu shift cadangan, dengan biaya 40 juta per shift per bulan. Satu shift dibuka di Februari dan Maret; biayanya 40 juta × indeks upah 1,05 = 42 juta per bulan.

Biaya shift E2 **tidak** termasuk upah harian dan borongan engine E2 (K-133 butir 1). Ia ditambahkan pada angka upah harian yang dikirim E2 ke lapis umum (K-52, K-143), masuk dasar utang gaji, dan tidak menambah dasar BPJS. Pembebanannya ke produk mebel mengikuti K-133 butir 2. Lewat biaya SDM LANGSUNG, 35% darinya juga ikut dipikul papan (K-33, K-141). Shift tambahan tidak mengubah utilisasi dan faktor serap.
Input: L2.E2.SHIFT_CADANGAN, L2.E2.BIAYA_SHIFT_DASAR.

**K-123 Rencana barang jadi E2.** Sama dengan K-23, per produk (buah):
- target stok akhir = volume jual bulan berikut (ketiga kanal) × hari stok barang jadi ÷ hari kalender bulan itu (ruang makan 15, ruang tidur 15, lemari dan rak 12);
- volume produksi = jual + target − stok awal, minimal nol (unit dihapus nol, K-117);
- stok akhir = stok awal + produksi − jual.

Contoh ruang makan Januari: 660 + 570 × 15 ÷ 31 − 330 = 605,81 buah.
Input: L2.E2.DIO_JADI (diisi langsung).
Saldo awal: L2.E2.STOK_JADI_UNIT.

---

## D. Bahan dan energi

### D.1 Engine kayu olahan (E3)

Bahan `m`: `kayu bulat` (m³) dan `bahan penolong penggergajian` (satuan).

**K-24 Pemakaian bahan E3.** Kedua bahan mengikuti input: pemakaian standar = input produksi (K-21) × pemakaian per m³ masuk (keduanya 1) × (1 − porsi proses ulang; kosong, jadi × 1). Pemakaian rencana = pemakaian standar × (1 + selisih pemakaian): kayu bulat 1%, bahan penolong nol. Tidak ada bahan yang mengikuti produk jadi.
Input: L2.E3.RESEP_MASUK (diisi langsung), L2.E3.SELISIH_PAKAI (kayu bulat, diisi langsung).

**K-25 Harga landed bahan E3.**
1. Harga landed per satuan **menurut surat jalan** = harga pesanan beli + ongkos angkut per satuan − potongan harga lot bersyarat per satuan × porsi lot yang diterima dengan potongan.
2. Harga bahan = harga landed ÷ (1 − susut terima) × (1 + skenario bahan). Bila (1 − susut) nol, harga nol. Harga tanpa PPN dan tidak diindeks.

| Bahan | Harga pesanan | Ongkos | Potongan × porsi | Susut terima |
|---|---|---|---|---|
| kayu bulat | 2.300.000 (Jan, Feb), 2.380.000 (Mar) | 170.000 | 90.000 × 0,4 | 2% |
| bahan penolong penggergajian | 42.000 | 0 | – | – |

Contoh kayu bulat Januari: landed = 2.300.000 + 170.000 − 36.000 = 2.434.000; harga bahan = 2.434.000 ÷ 0,98 = 2.483.673,47. M³ pemakaian, pembelian, dan stok adalah m³ **diterima** sesudah susut.
Input: L3.PRD20.HARGA_PO_E3, L3.PRD20.ONGKOS_E3, L3.PRD20.POTONGAN_E3, L3.PRD20.PORSI_POTONG_E3 (landed mengisi L2.E3.HARGA_LOKAL), L3.PRD20.SUSUT_TERIMA_E3 (mengisi L2.E3.REFAKSI_PCT). Jangan mengisi L2.E3.HARGA_LOKAL dan L2.E3.REFAKSI_PCT.
Harga landed (butir 1, **sebelum** dibagi susut) adalah pos rinci L3.PRD20.HARGA_LANDED_E3.

**K-26 Pembelian bahan E3.** Target stok akhir = pemakaian bulan berikut × hari stok bahan ÷ hari kalender bulan itu (kayu bulat 20, bahan penolong 30). Pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol. Pembelian (Rp) = pembelian satuan × harga bahan bulan itu (K-25).
Input: L3.PRD20.HARI_STOK_E3 (mengisi L2.E3.DIO_BAHAN; jangan mengisi L2.E3.DIO_BAHAN).

**K-27 Biaya bahan E3: rata-rata tertimbang bulanan.** Harga rata-rata = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan); nol bila pembaginya nol. Pemakaian Rp = pemakaian × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian Rp. Biaya bahan papan = pemakaian × harga rata-rata, dijumlah atas kedua bahan.
Saldo awal: L2.E3.STOK_UNIT, L2.E3.SALDO_BAHAN.

**K-28 Energi proses E3.** Biaya energi = jumlah atas tahap dan jenis energi dari (m³ **masuk** tahap × energi per m³ masuk × harga energi) × indeks inflasi × (1 + skenario energi). Energi dibebankan langsung ke papan sebagai biaya variabel, tidak lewat pool. Di masukan ini:
- penggergajian: listrik 18 kWh per m³ masuk;
- pengeringan kiln: listrik 30 kWh dan panas boiler 1,2 satuan per m³ masuk kiln;
- harga: listrik 1.450, panas boiler 210.000 per satuan.

Input: L2.E3.ENERGI_UNIT (listrik kedua tahap, diisi langsung), L3.PRD20.BAKAR_BOILER (mengisi L2.E3.ENERGI_UNIT panas boiler di kiln), L3.PRD20.HARGA_ENERGI_E3 (mengisi L2.E3.HARGA_ENERGI; jangan mengisi L2.E3.HARGA_ENERGI).

### D.2 Engine mebel (E2)

Bahan `m`: `papan kayu kering` (m³, dari unit kayu olahan lewat transfer), `hardware dan fitting` (pcs), `lem` (kg), `cat dan bahan finishing` (liter), `amplas dan thinner`, `kemasan dan karton mebel` (satuan masing-masing). Kelompok asal bahan: papan `INTERNAL`, lima bahan lain `BELI`.

**K-124 Pemakaian bahan E2.** Semua bahan E2 mengikuti input, karena basis pakai bahan kosong (kosong diperlakukan seperti MASUK):
- Pemakaian standar produk dan bahan = input produksi (K-121a) × resep per unit masuk × (1 − porsi reject daur ulang produk itu).
- Pemakaian rencana = pemakaian standar × (1 + selisih pemakaian bahan itu). Pemakaian per bahan = jumlah atas produk.

Porsi reject yang dikembalikan ke tahap awal sebagai bahan daur ulang: ruang makan 3%, ruang tidur 3%, lemari dan rak 2%. Porsi ini mengurangi **semua** bahan produk itu, termasuk hardware dan kemasan. Resep per unit masuk:

| Produk | Papan (m³) | Hardware | Lem | Cat | Amplas | Kemasan |
|---|---|---|---|---|---|---|
| mebel ruang makan | 0,11 × 1,55 = 0,1705 | 12 | 0,3 | 1,1 × 1,08 = 1,188 | 2,5 | 1 |
| mebel ruang tidur | 0,14 × 1,5 = 0,21 | 18 | 0,4 | 1,4 × 1,06 = 1,484 | 3 | 1,2 |
| lemari dan rak | 0,09 × 1,6 = 0,144 | 24 | 0,35 | 1,2 × 1,05 = 1,26 | 2,5 | 1 |

- Papan per unit (kayu kotor) = kayu bersih menurut cutting list × faktor sisa standar.
- Cat per unit = cat sebelum ulang × (1 + porsi ulang finishing, K-122).
- Selisih pemakaian: papan kayu kering 2%; bahan lain nol.

Input: L3.PRD20.M3_BERSIH, L3.PRD20.FAKTOR_SISA (lewat kayu kotor mengisi L2.E2.RESEP papan), L3.PRD20.HARDWARE_UNIT, L3.PRD20.LEM_UNIT, L3.PRD20.CAT_UNIT, L3.PRD20.FINISH_ULANG, L3.PRD20.AMPLAS_UNIT, L3.PRD20.KEMASAN_MEBEL (mengisi L2.E2.RESEP; jangan mengisi L2.E2.RESEP), L3.PRD20.DAUR_REJECT_E2 (mengisi L2.E2.REWORK_PCT; jangan mengisi L2.E2.REWORK_PCT), L3.PRD20.SELISIH_KAYU (mengisi L2.E2.SELISIH_PAKAI papan; jangan mengisi L2.E2.SELISIH_PAKAI). Basis pakai dan stasiun titik pakai: K-117.
Kayu kotor per unit adalah pos rinci L3.PRD20.BOM_KOTOR.

**K-125 Harga bahan E2.**
1. Bahan berkelompok `BELI`: harga landed per satuan **diterima** = (harga pesanan beli + ongkos angkut per satuan − potongan harga lot bersyarat per satuan × porsi lot yang diterima dengan potongan) ÷ (1 − susut terima). Bila (1 − susut) nol, harga landed nol.
2. Papan kayu kering (`INTERNAL`): harganya **tidak** diisi dan tidak dihitung dari harga pesanan. Harganya = harga transfer = biaya rata-rata per m³ papan E3 bulan itu (K-35, K-142). Harga landed baris lapis khusus untuk papan bernilai nol dan tidak dipakai.
3. Harga bahan = harga dari butir 1 atau 2 × (1 + skenario bahan); untuk papan, skenario bahan dan skenario harga dinetralkan (K-142), jadi harga papan di E2 selalu sama dengan biaya per m³ papan E3. Harga tanpa PPN dan tidak diindeks.

| Bahan BELI | Harga pesanan | Ongkos | Potongan × porsi | Susut terima | Harga landed |
|---|---|---|---|---|---|
| hardware dan fitting | 6.500 | 0 | – | – | 6.500 |
| lem | 38.000 | 1.000 | – | 1% | 39.393,94 |
| cat dan bahan finishing | 85.000 (Jan, Feb), 88.000 (Mar) | 1.500 | 3.000 × 0,5 | 2% | 86.734,69 (Jan, Feb), 89.795,92 (Mar) |
| amplas dan thinner | 12.000 | 0 | – | – | 12.000 |
| kemasan dan karton mebel | 65.000 | 2.500 | – | – | 67.500 |

Input: L3.PRD20.KELOMPOK_BAHAN_E2 (teks `BELI` atau `INTERNAL`, juga sebagai atribut anggota bahan), L3.PRD20.HARGA_PO_E2, L3.PRD20.ONGKOS_E2, L3.PRD20.POTONGAN_E2, L3.PRD20.PORSI_POTONG_E2, L3.PRD20.SUSUT_TERIMA_E2 (hasilnya mengisi L2.E2.HARGA_LOKAL bahan BELI; jangan mengisi L2.E2.HARGA_LOKAL). L2.E2.HARGA_USD kosong (K-117).
Harga landed (butir 1; nol untuk papan) adalah pos rinci L3.PRD20.HARGA_LANDED_E2.

**K-126 Pembelian bahan E2.** Sama dengan K-26: target stok akhir = pemakaian bulan berikut × hari stok bahan ÷ hari kalender bulan itu; pembelian satuan = pemakaian + target − stok awal, minimal nol; pembelian Rp = pembelian satuan × harga bahan. Hari stok: papan 12, hardware 30, lem 20, cat 25, amplas 20, kemasan 15. Pembelian satuan papan adalah volume transfer E3 bulan itu (K-142).
Input: L3.PRD20.HARI_STOK_E2 (mengisi L2.E2.DIO_BAHAN; jangan mengisi L2.E2.DIO_BAHAN).

**K-127 Biaya bahan E2: rata-rata tertimbang bulanan.** Sama dengan K-27, per bahan. Papan yang dibeli dari E3 masuk rata-rata tertimbang bersama saldo papan awal.
Saldo awal: L2.E2.STOK_UNIT, L2.E2.SALDO_BAHAN.

**K-128 Energi proses E2.** Biaya energi per produk = jumlah atas stasiun dan jenis energi dari (unit **keluar** stasiun × energi per unit keluar × harga energi) × indeks inflasi × (1 + skenario energi). Perhatikan bedanya dengan E3: dasar energi E2 adalah unit **keluar** stasiun, sedangkan dasar energi E3 adalah m³ **masuk** tahap. Di masukan ini:
- listrik mesin di komponen: 9, 11, 8 kWh per unit keluar komponen (ruang makan, ruang tidur, lemari dan rak);
- udara tekan di ampelas dan finishing: 4, 5, 4 per unit keluar finishing;
- harga: listrik 1.450, udara tekan 600.

Input: L3.PRD20.LISTRIK_E2 (mengisi L2.E2.ENERGI_UNIT listrik di komponen), L2.E2.ENERGI_UNIT (udara tekan, diisi langsung), L3.PRD20.HARGA_ENERGI_E2 (mengisi L2.E2.HARGA_ENERGI; jangan mengisi L2.E2.HARGA_ENERGI).

---

## E. Upah langsung, overhead pabrik, beban pokok, dan aliran antar-engine

### E.1 Engine kayu olahan (E3)

**K-29 Pool overhead pabrik E3.** Sepuluh pool, **berurutan** menurut nama anggota `g` E3 (bagian P):

| No | Pool | Isi | Basis alokasi ke produk |
|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × porsi biaya bersama E3 | jam orang |
| 2 | Staf pabrik | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama E3 | jam orang |
| 3 | Penyusutan pabrik | (Penyusutan aset tetap + penyusutan aset hak guna) bertujuan PABRIK × porsi biaya bersama E3 | jam mesin |
| 4 | Listrik pabrik | Bagian dasar: 30 juta × indeks inflasi × (1 + skenario energi) | jam mesin |
| 5 | Air dan utilitas | Bagian dasar: 6 juta × indeks inflasi | jam mesin |
| 6 | Pemeliharaan mesin | Bagian dasar: 28 juta × indeks inflasi | jam mesin |
| 7 | Pemeliharaan bangunan | 6 juta × indeks inflasi | luas (6.000) |
| 8 | Rumah tangga pabrik | 5 juta × indeks inflasi | jam orang |
| 9 | Mutu dan laboratorium | 6 juta × indeks inflasi | volume produksi |
| 10 | Asuransi pabrik | 7 juta × indeks inflasi | jam mesin |

Porsi biaya bersama E3 = 0,35 (K-141). Pool 3 memuat penyusutan lini gergaji dan kiln, mesin komponen CNC baru mulai Februari, dan aset hak guna gudang kontainer mulai Februari (K-61, K-62, K-64), semuanya × 0,35. Karena E3 hanya punya satu produk, basis alokasi tidak mengubah hasil: seluruh nilai yang dialokasikan jatuh ke papan. Pool 4 sampai 10 adalah **pool tunai E3**. Jumlahnya (bagian dasar + bagian mengikuti kegiatan, K-29a) ditambah energi proses (K-28) adalah overhead tunai E3 (K-66, K-81, K-92).
Input: L2.E3.POOL_LISTRIK_DASAR, L2.E3.POOL_AIR_DASAR, L2.E3.POOL_PEML_MESIN_DASAR, L2.E3.POOL_PEML_BANG_DASAR, L2.E3.POOL_RT_PABRIK_DASAR, L2.E3.POOL_MUTU_DASAR, L2.E3.POOL_ASURANSI_PABRIK_DASAR, L2.E3.LUAS_PRODUK (diisi langsung). Porsi biaya bersama: K-141.

**K-29a Bagian pool E3 yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 masing-masing punya tarif per jam mesin pada harga Desember 2026: listrik 12.000, air dan utilitas 2.000, pemeliharaan mesin 15.000.
- Bagian mengikuti kegiatan = tarif × jumlah jam mesin kedua tahap bulan itu (K-22) × indeks inflasi; untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar dan masuk overhead tunai E3.
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap. Bila jumlah jam mesin nol, bagian ini tidak dibebankan.

Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap E3.** Bagian variabel pool = nilai pool (pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap. Di masukan ini: SDM tidak langsung 20%, listrik pabrik 50%, air dan utilitas 50%, pemeliharaan mesin 40%, mutu dan laboratorium 20%.
Input: L2.E3.POOL_VAR_PCT.

**K-31 Faktor serap dan beban kapasitas menganggur E3 (PSAK 202).** Faktor serap = yang lebih kecil antara 1 dan (utilisasi penentu E3 (K-22) ÷ utilisasi kapasitas normal E3, 0,85). Utilisasi penentu memakai jam tersedia shift dasar.
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap.
- Bagian tetap yang tidak terserap menjadi **beban kapasitas menganggur E3**, langsung di beban pokok bulan itu, tidak masuk biaya produk atau persediaan.
- Bila jumlah basis alokasi suatu pool atas semua produk nol, bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (tidak terjadi di masukan ini).

Di masukan ini faktor serap di bawah 1 hanya di Januari (kiln menganggur, kira-kira 0,88), jadi beban kapasitas menganggur E3 hanya timbul di Januari.
Input: L3.PRD20.KAP_NORMAL_E3 (mengisi L2.E3.KAP_NORMAL; jangan mengisi L2.E3.KAP_NORMAL).

**K-32 Urutan alokasi overhead E3.**
1. Kumpulkan sepuluh pool (K-29; pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30), lalu hitung faktor serap (K-31).
3. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk terhadap jumlah basis semua produk (di E3: seluruhnya ke papan).
4. Tambahkan bagian mengikuti kegiatan (K-29a). Hasilnya adalah **overhead per produk**.

Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool. Kontrol: overhead papan + beban kapasitas menganggur E3 = jumlah nilai sepuluh pool (bagian dasar) + bagian mengikuti kegiatan.

**K-33 Upah langsung E3.**
1. Upah harian dan borongan **engine E3** (pos rinci) = (jam orang di tahap berbasis JAM × tarif jam harian + m³ **keluar** tahap berbasis BORONG × tarif borongan tahap itu) × indeks upah × (1 + skenario upah). Basis upah E3: penggergajian BORONG (35.000 per m³ keluar penggergajian, yaitu m³ papan basah = input produksi × 0,5), pengeringan kiln BULANAN. Tidak ada tahap E3 berbasis JAM. Angka ini **tidak** memuat biaya shift tambahan (K-22a).
2. Upah langsung papan = **seluruh** biaya SDM kelompok LANGSUNG lapis umum (K-58: gaji bulanan, upah harian semua engine termasuk biaya shift kedua engine, THR, bonus, BPJS) × porsi biaya bersama E3 (0,35). Karena E3 hanya punya satu produk, seluruh angka ini jatuh ke papan (pembagian menurut jam orang produk terhadap jumlah jam orang).

Tidak ada penelusuran langsung per tahap, dan upah langsung tidak terkena faktor serap. Akibatnya 35% upah harian dan biaya shift E2 ikut dipikul papan, dan 65% upah borongan penggergajian dipikul mebel (K-133, K-141). Jumlah jam orang papan wajib tidak nol (tidak dijaga).
Input: L2.E3.BASIS_UPAH, L2.E3.TARIF_BORONG (diisi langsung), L1.9.TARIF_JAM_HARIAN.

**K-34 Biaya produksi dan barang dalam proses E3.** Untuk papan:
- Biaya produksi = biaya bahan (K-27) + upah langsung (K-33 butir 2) + energi proses (K-28) + overhead (K-32) − kredit sebetan (K-23a). Upah langsung, energi proses, dan overhead bersama-sama disebut **biaya konversi**, sebelum kredit sebetan (dipakai untuk akun TB `BIAYA_DISERAP`, O.2).
- Saldo barang dalam proses akhir (Rp) = biaya produksi bulan itu × 6 hari ÷ hari kalender bulan itu. Tidak dilacak dalam m³.
- Biaya selesai = biaya produksi + saldo barang dalam proses bulan lalu − saldo akhir − varians produksi (K-36, nol).

Input: L2.E3.HARI_WIP (diisi langsung).
Saldo awal: L2.E3.SALDO_WIP.

**K-35 Barang jadi E3: rata-rata tertimbang bulanan.**
- Biaya rata-rata per m³ papan = (saldo barang jadi Rp bulan lalu + biaya selesai) ÷ (stok barang jadi bulan lalu + volume produksi); nol bila pembaginya nol. Angka ini juga **harga transfer** bulan itu (K-142).
- Beban pokok papan = volume jual kedua kanal (termasuk transfer) × biaya rata-rata per m³.
- Afkir = unit dihapus × biaya rata-rata; nol di masukan ini (K-17).
- Saldo barang jadi akhir = saldo bulan lalu + biaya selesai − beban pokok − afkir.

Saldo awal: L2.E3.SALDO_JADI.

**K-36 Varians produksi E3.** Varians = biaya produksi menurut buku besar − biaya produksi menurut kartu biaya, hanya di bulan AKTUAL; nol di bulan BP. Varians dibagi ke produk menurut porsi biaya produksi; jumlah biaya produksi wajib tidak nol (tidak dijaga).
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR (pembanding aktual; kosong).

**K-37 Beban pokok E3.** Beban pokok E3 = beban pokok papan (K-35, termasuk bagian transfer) + beban kapasitas menganggur E3 (K-31) + afkir (nol) + beban pokok sebetan (K-23b) + varians (nol) + blok tidak hidup (nol, K-17). Beban pokok di laporan dibentuk di K-142 dan K-143.

### E.2 Engine mebel (E2)

**K-129 Pool overhead pabrik E2.** Sepuluh pool dengan urutan dan basis yang sama dengan K-29, memakai angka E2 dan porsi biaya bersama E2 (0,65):

| No | Pool | Isi E2 | Basis |
|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM TIDAK_LANGSUNG × 0,65 | jam orang |
| 2 | Staf pabrik | Biaya SDM STAF_PABRIK × 0,65 | jam orang |
| 3 | Penyusutan pabrik | Penyusutan aset tetap dan aset hak guna PABRIK × 0,65 | jam mesin |
| 4 | Listrik pabrik | 25 juta × indeks inflasi × (1 + skenario energi) | jam mesin |
| 5 | Air dan utilitas | 8 juta × indeks inflasi | jam mesin |
| 6 | Pemeliharaan mesin | 20 juta × indeks inflasi | jam mesin |
| 7 | Pemeliharaan bangunan | 7 juta × indeks inflasi | luas (ruang makan 1.800, ruang tidur 2.000, lemari dan rak 1.600) |
| 8 | Rumah tangga pabrik | 6 juta × indeks inflasi | jam orang |
| 9 | Mutu dan laboratorium | 9 juta × indeks inflasi | volume produksi |
| 10 | Asuransi pabrik | 6 juta × indeks inflasi | jam mesin |

Jam orang dan jam mesin per produk dijumlah atas keempat stasiun (K-122). Pool 1 dan 2 tidak dikapitalisasi (K-117). Pool 4 sampai 10 adalah pool tunai E2; jumlahnya (termasuk bagian mengikuti kegiatan) ditambah energi proses E2 adalah overhead tunai E2.
Input: L2.E2.POOL_LISTRIK_DASAR, L2.E2.POOL_AIR_DASAR, L2.E2.POOL_PEML_MESIN_DASAR, L2.E2.POOL_PEML_BANG_DASAR, L2.E2.POOL_RT_PABRIK_DASAR, L2.E2.POOL_MUTU_DASAR, L2.E2.POOL_ASURANSI_PABRIK_DASAR, L2.E2.LUAS_PRODUK.

**K-129a Bagian pool E2 yang mengikuti kegiatan.** Aturannya sama dengan K-29a, memakai jumlah jam mesin semua produk dan semua stasiun E2: tarif listrik 4.000, air dan utilitas 1.000, pemeliharaan mesin 3.500 per jam mesin, × indeks inflasi (listrik juga × (1 + skenario energi)). Bagian ini dibagi ke produk menurut porsi jam mesin produk (semua stasiun).
Input: L2.E2.POOL_LISTRIK_TARIF, L2.E2.POOL_AIR_TARIF, L2.E2.POOL_PEML_MESIN_TARIF.

**K-130 Pemisahan variabel dan tetap E2.** Sama dengan K-30. Porsi variabel: SDM tidak langsung 15%, listrik pabrik 50%, air dan utilitas 50%, pemeliharaan mesin 35%, mutu dan laboratorium 20%.
Input: L2.E2.POOL_VAR_PCT.

**K-131 Faktor serap dan beban kapasitas menganggur E2.** Faktor serap = yang lebih kecil antara 1 dan (utilisasi penentu E2 (K-122) ÷ utilisasi kapasitas normal E2, 0,80). Faktor serap E2 terpisah dari faktor serap E3. Di masukan ini utilisasi penentu E2 selalu di atas 0,80, jadi faktor serap E2 = 1 dan beban kapasitas menganggur E2 nol di ketiga bulan.
Input: L3.PRD20.KAP_NORMAL_E2 (mengisi L2.E2.KAP_NORMAL; jangan mengisi L2.E2.KAP_NORMAL).

**K-132 Urutan alokasi overhead E2.** Sama dengan K-32, memakai basis produk E2 (K-122, K-123): (variabel + tetap terserap) tiap pool dibagi menurut porsi basisnya, lalu ditambah bagian mengikuti kegiatan per produk.

**K-133 Upah langsung E2.** Biaya SDM kelompok LANGSUNG × porsi biaya bersama E2 (0,65) dibebankan ke produk mebel dalam tiga bagian, tanpa faktor serap:
1. **Upah harian dan borongan E2, ditelusuri langsung.** Upah variabel produk = (jam orang produk di stasiun berbasis JAM × tarif jam harian 23.000 + unit **keluar** produk di stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Basis upah E2: komponen JAM, perakitan BORONG (45.000 per unit keluar perakitan), ampelas dan finishing JAM, kemas BULANAN. Jumlah atas produk adalah pos rinci "upah harian dan borongan E2". Bagian ini **tidak** memuat biaya shift.
2. **Biaya shift tambahan E2 (K-122a).** Biaya shift stasiun dibagi ke produk menurut porsi jam mesin produk **di stasiun itu** (unit masuk × jam mesin per unit masuk) terhadap jam mesin stasiun itu; nol bila jam mesin stasiun nol. Di masukan ini hanya stasiun komponen, Februari dan Maret.
3. **Sisa** = biaya SDM LANGSUNG × 0,65 − (upah harian dan borongan E2 + biaya shift E2). Sisa dibagi menurut porsi jam orang produk (semua stasiun) terhadap jumlah jam orang semua produk E2.

Upah langsung produk mebel = bagian 1 + bagian 2 + bagian 3; jumlahnya atas produk = biaya SDM LANGSUNG × 0,65. Yang dikurangkan di bagian 3 hanya upah harian dan biaya shift **E2**. Upah borongan penggergajian E3 tetap berada di biaya SDM LANGSUNG, sehingga 65% darinya masuk sisa E2. Jumlah jam orang semua produk E2 wajib tidak nol (tidak dijaga).
Input: L2.E2.BASIS_UPAH (komponen, finishing, kemas; diisi langsung), L3.PRD20.BASIS_UPAH_RAKIT (teks `BORONG`; mengisi L2.E2.BASIS_UPAH perakitan), L3.PRD20.TARIF_BORONG_RAKIT (mengisi L2.E2.TARIF_BORONG perakitan; jangan mengisi L2.E2.TARIF_BORONG), L1.9.TARIF_JAM_HARIAN.

**K-134 Biaya produksi dan barang dalam proses E2.** Biaya produksi produk = biaya bahan (K-127, termasuk papan pada harga transfer) + upah langsung (K-133) + energi proses (K-128) + overhead per produk (K-132). Ketiga suku terakhir adalah **biaya konversi** E2 (akun TB `BIAYA_DISERAP`, O.2). Tidak ada kredit produk ikutan dan tidak ada pengurang dari penjualan KW. Saldo barang dalam proses akhir = biaya produksi bulan itu × hari barang dalam proses (ruang makan 6, ruang tidur 6, lemari dan rak 5) ÷ hari kalender bulan itu. Biaya selesai = biaya produksi + saldo bulan lalu − saldo akhir − varians per produk (nol).
Input: L2.E2.HARI_WIP (diisi langsung).
Saldo awal: L2.E2.SALDO_WIP.

**K-135 Barang jadi E2: rata-rata tertimbang bulanan.** Sama dengan K-35: biaya rata-rata per buah = (saldo Rp bulan lalu + biaya selesai) ÷ (stok bulan lalu + volume produksi), nol bila pembaginya nol; beban pokok = volume jual ketiga kanal × biaya rata-rata; afkir nol (K-117); saldo akhir = saldo bulan lalu + biaya selesai − beban pokok.
Saldo awal: L2.E2.SALDO_JADI.

**K-136 Varians produksi E2.** Nol di bulan BP.
Input: L2.E2.COGM_GL, L2.E2.COGM_KARTU, L2.E2.PAKAI_GL, L2.E2.GARANSI_PAKAI_GL (pembanding aktual; kosong).

**K-137 Beban pokok E2.** Beban pokok E2 = jumlah beban pokok ketiga produk (K-135) + beban kapasitas menganggur E2 (K-131, nol) + afkir (nol) + varians (nol) + blok tidak hidup (nol, K-117: cukai, penurunan nilai, garansi, amortisasi pengembangan, royalti, hak pengembalian, usang).

### E.3 Aliran antar-engine dan lingkup

**K-140 Lingkup kanal.** Lapis umum memakai lima kanal dengan urutan `penjualan kayu olahan ke pihak luar`, `transfer ke produksi mebel`, `ekspor per kontainer`, `pembeli lokal dan toko mebel`, `proyek dan institusi`. Kanal-kanal ini menjadi dasar piutang, cadangan kerugian, hari piutang, porsi kena PPN, komisi lapis umum, pengiriman, listing, dan uang muka pelanggan lapis umum.
- Dua kanal pertama milik E3, tiga kanal terakhir milik E2. Tidak ada kanal yang dipakai kedua engine.
- Angka per kanal yang dibaca lapis umum (pendapatan neto, dasar piutang, dasar PPN, unit terjual untuk pengiriman) = angka engine pemilik kanal itu; engine lain menyumbang nol.
- "Unit terjual" untuk pengiriman = m³ papan (kanal E3) atau buah mebel (kanal E2), sebelum retur.
- Semua parameter lapis umum kanal transfer kosong (ongkos kirim, komisi, hari piutang, cadangan, porsi kena PPN, listing, uang muka): kanal transfer tidak menimbulkan pengiriman, komisi, piutang, atau PPN keluaran.

**K-141 Biaya bersama lapis umum.** Biaya berikut dibagi ke kedua engine dengan porsi biaya bersama E3 0,35 dan E2 0,65 (jumlahnya harus 1):
- biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58);
- penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64).

Bagian masing-masing engine:
- LANGSUNG ke upah langsung per produk (E3: K-33 butir 2; E2: K-133);
- TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK ke pool 1, 2, dan 3 (K-29, K-129).

Lapis umum tidak membebankan biaya bersama ini di tempat lain. Bila jumlah kedua porsi bukan 1, sebagian biaya hilang dari laba rugi atau terhitung dua kali, dan cek biaya bersama (memo) tidak nol.
Input: L3.PRD20.PORSI_BERSAMA_E3 (mengisi L2.E3.PORSI_BERSAMA), L3.PRD20.PORSI_BERSAMA_E2 (mengisi L2.E2.PORSI_BERSAMA). Jangan mengisi kedua baris L2 itu.

**K-142 Transfer papan dan eliminasi.** Papan kering yang dipakai unit mebel diserahkan oleh unit kayu olahan lewat kanal transfer. Tautannya dibuat lapis khusus, bukan isian:
- **Volume transfer** (pos rinci L3.PRD20.TRANSFER_VOL) = m³ papan yang dibeli E2 bulan itu (K-126), ÷ (1 + skenario volume). Lalu volume jual kanal transfer E3 = volume ini × (1 + skenario volume), jadi m³ yang diserahkan E3 selalu sama dengan m³ yang dibeli E2.
- **Harga transfer** (pos rinci L3.PRD20.TRANSFER_HARGA) = biaya rata-rata per m³ papan E3 bulan itu (K-35) ÷ (1 + skenario harga). Pendapatan kotor kanal transfer = volume × harga transfer × (1 + skenario harga) = m³ transfer × biaya per m³.
- **Harga papan di E2** = harga transfer × (1 + skenario harga) ÷ (1 + skenario bahan), lalu dikali (1 + skenario bahan) di K-125. Jadi pembelian papan E2 (Rp) = m³ transfer × biaya per m³ papan E3 = pendapatan neto kanal transfer.
- **Penjualan internal** = jumlah atas kanal dari (pendapatan neto kanal E3 × porsi penjualan internal kanal itu) + jumlah yang sama untuk E2 = pendapatan neto kanal transfer × 1.
- **Pendapatan bersih** = jumlah pendapatan neto semua kanal kedua engine + penjualan sebetan + penjualan produk KW − penjualan internal.
- **Beban pokok** = beban pokok E3 + beban pokok E2 − penjualan internal. Karena harga transfer = biaya per m³ papan bulan itu, yang dikurangkan sama persis dengan beban pokok papan yang ditransfer; beban pokok laporan memuat papan yang dijual ke pihak luar dan papan yang sudah menjadi biaya mebel terjual (lewat bahan E2).
- **Pembelian bersih** untuk PPN masukan dan utang usaha bahan = pembelian bahan E3 + pembelian bahan E2 − penjualan internal (K-81, K-91) = pembelian dari pihak luar saja.
- Dasar piutang dan dasar PPN keluaran kanal transfer sudah nol di engine (K-14).

Tidak ada laba antar-unit di persediaan, karena papan dipindah pada biaya. Papan yang dibeli E2 masuk rata-rata tertimbang persediaan papan E2 (K-127) dan baru menjadi beban pokok saat mebel terjual. Komisi lapis umum memakai pendapatan neto kanal **sebelum** eliminasi, tetapi komisi kanal transfer kosong. Cek kuantitas dan nilai transfer (memo) nol tiap bulan.
Input: L3.PRD20.PORSI_INTERNAL_E3, L2.E2.PORSI_INTERNAL (K-16, K-114).

**K-143 Penjumlahan ekspor kedua engine ke lapis umum.** Setiap angka yang dibaca lapis umum dari engine adalah jumlah angka E3 dan E2:

| Angka di lapis umum | E3 | E2 |
|---|---|---|
| Pendapatan neto per kanal | K-14 (dua kanal E3) | K-114 (tiga kanal E2) |
| Dasar piutang dan dasar PPN per kanal | K-14 (kanal transfer nol) | K-114 |
| Unit terjual per kanal (pengiriman) | m³ papan per kanal | buah mebel per kanal |
| Pendapatan sampingan tunai | penjualan sebetan (K-15) | penjualan produk KW (K-115) |
| Penjualan internal (K-142) | pendapatan neto kanal transfer | nol |
| Beban pokok | K-37 | K-137 |
| Beban penjualan engine (K-44) | beban olah dan jual sebetan (K-15) | nol |
| Overhead tunai (K-66, K-81, K-92) | pool 4–10 termasuk bagian mengikuti kegiatan + energi proses | sama, angka E2 |
| Pembelian (K-81, K-91) | pembelian bahan Rp | pembelian bahan Rp, termasuk papan dari E3 |
| Persediaan (K-94) | bahan + barang dalam proses + barang jadi + sebetan | bahan (termasuk papan) + barang dalam proses + barang jadi |
| Upah harian kelompok LANGSUNG (K-52) | upah borongan E3 (K-33 butir 1) + biaya shift E3 (nol) | upah harian dan borongan E2 (K-133 butir 1) + biaya shift E2 |
| Biaya bersama diserap (cek, memo) | 0,35 × (SDM LANGSUNG + TIDAK_LANGSUNG + STAF_PABRIK + penyusutan PABRIK) | 0,65 × jumlah yang sama |
| Kebutuhan operator dan pekerja harian (memo) | operator per tahap; 4 pekerja harian | operator per stasiun; 15 pekerja harian |

Pos ekspor lain (aset dan liabilitas operasi lain, aset tetap engine, beban keuangan engine, investasi, PPh final, koreksi fiskal, kas dibatasi, bunga dikapitalisasi, pelepasan aset engine, pendapatan lain engine) nol di kedua engine.

---

## F. Beban penjualan

**K-40† Pengiriman.** Unit terjual per kanal (K-140: m³ papan untuk kanal E3, buah mebel untuk kanal E2, sebelum retur) × ongkos kirim per unit kanal itu. Ongkos kanal transfer kosong, jadi transfer papan tidak menimbulkan biaya kirim. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41† Komisi.** Pendapatan neto kanal **sebelum** eliminasi internal (K-14, K-114, K-142) × persen komisi kanal itu. Di masukan ini hanya kanal ekspor (2%) dan pembeli lokal dan toko (1,5%) yang berkomisi; kanal transfer kosong. Penjualan sebetan dan produk KW tidak dikenai komisi. Komisi ini dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Beban penjualan terdiri atas:
- pengiriman (K-40), komisi (K-41), promosi, dan listing;
- biaya SDM kelompok JUAL dan penyusutan aset tetap dan aset hak guna bertujuan JUAL;
- beban kerugian piutang (K-90);
- beban penjualan engine (K-143): beban olah dan jual sebetan E3 (K-15); beban penjualan khusus per kanal kedua engine kosong.

Beban penjualan engine kena PPN masukan dan masuk utang lain-lain, tetapi tidak masuk akrual. Tidak ada biaya tarik dan musnah retur.

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas. Alokasi ini dibayar tunai di bulan yang sama dan tidak kena PPN.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok:
- LANGSUNG: operator kedua unit, dipikul kedua engine (K-141);
- TIDAK_LANGSUNG: supervisor dan pekerja tidak langsung pabrik, dipikul kedua engine;
- STAF_PABRIK: staf teknik dan mutu pabrik, dipikul kedua engine;
- JUAL;
- UMUM.

Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-20). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Upah harian kelompok LANGSUNG di lapis umum = jumlah empat angka:
1. upah harian dan borongan engine E3 (K-33 butir 1: borongan penggergajian);
2. biaya shift tambahan E3 (K-22a; nol di masukan ini);
3. upah harian dan borongan engine E2 (K-133 butir 1);
4. biaya shift tambahan E2 (K-122a; Februari dan Maret).

Angka 1 dan 3 masing-masing = (jam orang di tahap atau stasiun berbasis JAM × tarif jam harian + unit **keluar** tahap atau stasiun berbasis BORONG × tarif borongan) × indeks upah × (1 + skenario upah). Tahap atau stasiun berbasis BULANAN tidak menimbulkan upah harian; operatornya dibayar lewat gaji bulanan LANGSUNG. Pos rinci "upah harian dan borongan" tiap engine tidak memuat biaya shift.

Upah ini masuk biaya SDM LANGSUNG, lalu dibagi ke kedua engine (K-141): E3 lewat K-33 butir 2, E2 lewat K-133.
Input: L2.E3.BASIS_UPAH, L2.E3.TARIF_BORONG, L2.E2.BASIS_UPAH, L3.PRD20.BASIS_UPAH_RAKIT, L3.PRD20.TARIF_BORONG_RAKIT, L1.9.TARIF_JAM_HARIAN.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian, borongan, dan biaya shift tambahan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian kelompok itu (K-52, termasuk biaya shift kedua engine; hanya LANGSUNG) bulan itu) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tiga kelompok pertama dibagi ke kedua engine menurut porsi biaya bersama (K-141). Tujuannya:
- LANGSUNG: 35% ke upah langsung papan (K-33 butir 2), 65% ke upah langsung produk mebel (K-133);
- TIDAK_LANGSUNG: ke pool 1 E3 dan pool 1 E2 (K-29, K-129);
- STAF_PABRIK: ke pool 2 E3 dan pool 2 E2;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (lini gergaji dan kiln; mesin komponen CNC baru mulai Februari): dibagi ke pool 3 E3 (35%) dan pool 3 E2 (65%) (K-141), lalu ke biaya produk (sebagian melekat di persediaan), beban pokok, atau beban kapasitas menganggur;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Nilai kini dihitung dari pembayaran sewa yang diisi. Di masukan ini sewa gudang kontainer mulai Februari, 40 juta per bulan untuk 24 bulan dengan diskonto 12% setahun, dan sebelum bulan mulai tidak ada pembayaran.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62. Gudang kontainer bertujuan PABRIK, jadi penyusutannya dibagi ke pool 3 kedua engine (K-141).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (kosong di masukan ini). Cicilan berhenti saat saldo pembuka habis. Cicilan saldo pembuka dan cicilan pembayaran baru dijumlahkan. Di masukan ini: saldo pembuka 24 juta ÷ 12 = 2 juta per bulan, ditambah pembayaran Januari 48 juta ÷ 12 = 4 juta per bulan mulai Januari.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai kedua engine) bulan itu × hari akrual ÷ hari kalender.

**Overhead tunai engine** = pool 4 sampai 10 (bagian dasar + bagian mengikuti kegiatan) + energi proses, untuk E3 (K-29, K-29a, K-28) dan E2 (K-129, K-129a, K-128).

Yang **tidak** masuk dasar akrual: pembelian bahan (termasuk papan dari E3), beban olah dan jual sebetan, upah, dan biaya shift. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68† Derivatif dan kas dibatasi.** Tidak dipakai di skenario dasar. Kedua engine tidak punya kas dibatasi.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71 Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas). Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu). Penarikan dan pelunasan revolver masuk arus kas pendanaan.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar per kanal = pendapatan neto kanal itu × (1 − porsi penjualan internal kanal itu) (K-14, K-114, K-140). Kanal transfer berporsi internal 1, jadi dasarnya nol.

PPN keluaran = (jumlah atas kanal dari (dasar × porsi kena PPN kanal itu) + penjualan sebetan (K-15) + penjualan produk KW (K-115)) × tarif PPN. Penjualan sebetan dan KW seluruhnya kena PPN. Porsi kena PPN: pihak luar, pembeli lokal dan toko, dan proyek dan institusi 1; kanal ekspor **kosong** (ekspor tanpa PPN keluaran); kanal transfer kosong. Hasil pelepasan aset tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar terdiri atas:
- pembelian bersih: pembelian bahan E3 (K-26) + pembelian bahan E2 (K-126, termasuk papan dari E3) − penjualan internal (K-142). Karena pembelian papan E2 sama dengan penjualan internal, pembelian bersih = pembelian dari pihak luar;
- dasar pembelian non-bahan;
- belanja modal register aset (K-61).

Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai kedua engine (K-66) + pengiriman (K-40) + promosi + listing + beban penjualan engine (beban olah dan jual sebetan, K-44). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, biaya shift, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-20 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = dasar piutang kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Dasar piutang per kanal = pendapatan neto kanal itu × (1 − porsi penjualan internal kanal itu) (K-14, K-114). Kanal transfer tidak menimbulkan piutang (dasar nol, hari piutang kosong); piutang ekspor tanpa PPN karena porsi kena PPN-nya kosong. Piutang termasuk PPN; penjualan sebetan dan produk KW tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = pembelian bersih bulan itu (K-81: pembelian bahan E3 + pembelian bahan E2 − penjualan internal, K-142) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender. Papan dari E3 tidak menimbulkan utang usaha.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Dasar pembelian non-bahan memuat beban olah dan jual sebetan (K-81). Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi kedua engine (K-27, K-34, K-35, K-127, K-134, K-135; bahan E2 termasuk papan pada harga transfer) + persediaan sebetan (K-23b) + pita dan pungutan melekat (nol) − cadangan penurunan nilai dan cadangan usang (nol).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-20; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Aset modal kerja = piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (nol, K-17, K-117) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol).

**PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Liabilitas modal kerja = utang usaha bahan (K-91) + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (nol, K-17, K-117). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-142: jumlah pendapatan neto kedua engine + penjualan sebetan + penjualan produk KW − penjualan internal)
- − Beban pokok penjualan (K-142: beban pokok E3 + beban pokok E2 − penjualan internal)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, dikurangi beban provisi
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101 Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + amortisasi aset lain engine (nol), yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang masih melekat di persediaan. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + aset tetap engine (nol) + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan kedua engine dan sebetan, piutang neto, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk perubahan saldo PPN dan utang PPh bertanda)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dan pembayaran biaya dibayar di muka berada di operasi.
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

---

## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Satuan `unit` di `POS-RINCI.csv` berarti m³ papan untuk baris E3 dan buah mebel untuk baris E2.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.PRD20.HARGA_LANDED_E3 | Harga landed bahan E3 per satuan (K-25 butir 1) = harga pesanan + ongkos − potongan × porsi lot dipotong; **sebelum** dibagi (1 − susut terima) dan sebelum skenario bahan, jadi tidak sama dengan harga bahan kayu bulat. |
| L3.PRD20.HARGA_LANDED_E2 | Harga landed bahan E2 berkelompok BELI per satuan diterima (K-125 butir 1) = (harga pesanan + ongkos − potongan × porsi) ÷ (1 − susut terima); **nol** untuk papan kayu kering (INTERNAL), dan tidak dikali skenario bahan. |
| L3.PRD20.TRANSFER_HARGA | Harga transfer papan per m³ (K-142) = biaya rata-rata per m³ papan E3 bulan itu (K-35) ÷ (1 + skenario harga); **tidak** sama dengan harga jual papan ke pihak luar dan tidak dikurangi potongan. |
| L3.PRD20.TRANSFER_VOL | Volume transfer papan (K-142) = m³ papan yang **dibeli** E2 bulan itu ÷ (1 + skenario volume); **bukan** m³ papan yang dipakai E2 bulan itu. |
| L3.PRD20.BOM_KOTOR | Kayu kotor per unit masuk (K-124) = kayu bersih cutting list × faktor sisa; **sebelum** dikurangi porsi reject daur ulang dan sebelum selisih pemakaian kayu 2%. |
| L3.PRD20.HARGA_FOB | Harga ekspor per buah dalam rupiah (K-110) = harga kontrak USD × kurs bulan itu; **sebelum** potongan 1% dan klaim 0,6%, dan tidak dikali skenario harga. |
| L2.E3.PDPT_NETO | Pendapatan neto E3 per kanal (K-14): kotor − potongan − klaim − retur, **termasuk** kanal transfer (volume transfer × biaya per m³); **tidak** dikurangi eliminasi dan tidak termasuk penjualan sebetan. |
| L2.E3.VOL_PROD | Volume produksi papan kering dalam m³ (K-23) = jual kedua kanal + target stok − stok awal, minimal nol; **tidak** termasuk sebetan dan m³ yang hilang di rendemen. |
| L2.E3.INPUT_UNIT | Input produksi E3 (K-21): m³ kayu bulat masuk penggergajian = volume produksi ÷ 0,48; **termasuk** m³ yang kemudian menjadi sebetan dan susut, dan **tidak** dikalikan selisih pemakaian kayu 1%. |
| L2.E3.UTIL_PENENTU | Utilisasi tertinggi di antara dua tahap E3 (K-22), dari jam tersedia shift dasar; **tidak** memakai jam shift tambahan. |
| L2.E3.UPAH_VARIABEL | Upah borongan E3 (K-33 butir 1): m³ keluar penggergajian × 35.000 × indeks upah; **tidak** termasuk biaya shift tambahan (K-22a) dan tidak termasuk upah harian E2. |
| L2.E3.BELI_RP | Nilai pembelian bahan E3 per bahan (K-26) = satuan dibeli × harga bahan (sesudah dibagi susut terima), tanpa PPN; **tidak** termasuk PPN masukan. |
| L2.E3.ENERGI | Biaya energi proses papan (K-28), dari m³ **masuk** tahap, diindeks inflasi; **tidak** termasuk pool listrik pabrik (pool 4) dan bagian mengikuti kegiatannya. |
| L2.E3.KREDIT_IKUTAN | Kredit sebetan ke biaya papan (K-23a) = m³ sebetan terbentuk × nilai realisasi neto (160.000 × (1 − 15%)); **tidak** memakai harga jual penuh dan **tidak** sama dengan pendapatan sebetan. |
| L2.E3.PDPT_IKUTAN | Penjualan sebetan dan serbuk (K-15) = m³ terjual × harga jual penuh; **tidak** dikurangi beban olah dan jual 15% (beban itu di beban penjualan). |
| L2.E3.HPP_IKUTAN | Beban pokok sebetan terjual (K-23b) = m³ terjual × nilai rata-rata tertimbang persediaan sebetan; **tidak** sama dengan kredit sebetan bulan itu. |
| L2.E3.IDLE | Beban kapasitas menganggur E3 (K-31, K-32): bagian tetap pool E3 yang tidak terserap ditambah pool tanpa basis; **tidak** termasuk beban kapasitas menganggur E2. |
| L2.E3.OVH_PRODUK | Overhead papan (K-32): alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-29a); **tidak** termasuk beban kapasitas menganggur, energi proses, dan upah langsung. |
| L2.E3.UPAH_PRODUK | Upah langsung papan (K-33 butir 2) = biaya SDM LANGSUNG seluruhnya × 0,35, **termasuk** 35% upah harian dan biaya shift E2; **tidak** termasuk bagian 65% yang dipikul mebel. |
| L2.E3.BIAYA_PROD | Biaya produksi papan (K-34) = bahan + upah langsung + energi + overhead − kredit sebetan; **tidak** termasuk perubahan barang dalam proses dan beban kapasitas menganggur. |
| L2.E3.HPP_UNIT | Biaya rata-rata per m³ papan jadi (K-35), dari saldo barang jadi awal + biaya selesai sesudah perubahan barang dalam proses; **tidak** termasuk beban kapasitas menganggur dan beban pokok sebetan. |
| L2.E3.HPP | Beban pokok papan (K-35) = volume jual kedua kanal × biaya rata-rata per m³, **termasuk** papan yang ditransfer; **tidak** dikurangi eliminasi dan tidak termasuk beban pokok sebetan. |
| L2.E3.IF_PDPT_INTERNAL | Penjualan internal E3 (K-142) = pendapatan neto kanal transfer × porsi internal 1; **tidak** termasuk penjualan papan ke pihak luar dan penjualan sebetan. |
| L2.E3.IF_HPP | Beban pokok E3 yang dikirim ke lapis umum (K-37) = beban pokok papan + beban kapasitas menganggur E3 + beban pokok sebetan; **sebelum** eliminasi penjualan internal. |
| L2.E2.PDPT_NETO | Pendapatan neto E2 per produk dan kanal (K-114): kotor − potongan − klaim − retur; **tidak** termasuk penjualan produk KW. |
| L2.E2.VOL_PROD | Volume produksi mebel jadi per produk dalam buah (K-123); **tidak** termasuk unit reject di stasiun. |
| L2.E2.INPUT_STASIUN | Unit masuk per produk dan stasiun E2 (K-121a); **tidak** sama dengan unit keluar stasiun (sesudah reject). |
| L2.E2.UTIL_PENENTU | Utilisasi tertinggi di antara empat stasiun E2 (K-122), dari jam tersedia shift dasar; **tidak** memakai jam shift tambahan. |
| L2.E2.BIAYA_SHIFT | Biaya shift tambahan per stasiun E2 (K-122a) = shift dibuka × biaya per shift × indeks upah; **tidak** termasuk upah harian dan borongan E2. |
| L2.E2.SHIFT_PRODUK | Biaya shift E2 yang dibebankan ke produk (K-133 butir 2), menurut porsi jam mesin produk di stasiun yang membuka shift; **tidak** dibagi menurut jam orang dan tidak termasuk biaya shift E3. |
| L2.E2.UPAH_VARIABEL | Upah harian dan borongan E2 (K-133 butir 1, jumlah atas produk): jam orang komponen dan finishing × 23.000 + unit keluar perakitan × 45.000, × indeks upah; **tidak** termasuk biaya shift tambahan dan tidak termasuk upah borongan E3. |
| L2.E2.UPAH_PRODUK | Upah langsung per produk mebel (K-133) = butir 1 + butir 2 + butir 3; jumlahnya = biaya SDM LANGSUNG × 0,65, **termasuk** 65% upah borongan E3 lewat butir 3. |
| L2.E2.PAKAI_M | Pemakaian per bahan E2 dalam satuan bahan (K-124) = jumlah atas produk dari input produksi × resep × (1 − porsi daur ulang) × (1 + selisih); **tidak** termasuk target stok. |
| L2.E2.BELI_UNIT | Pembelian satuan per bahan E2 (K-126) = pemakaian + target stok − stok awal, minimal nol; untuk papan sama dengan m³ transfer E3; **tidak** sama dengan pemakaian. |
| L2.E2.BELI_RP | Nilai pembelian bahan E2 per bahan (K-126) = satuan dibeli × harga bahan, tanpa PPN; papan dinilai pada harga transfer; **tidak** dikurangi penjualan internal (pengurangan itu baru di lapis umum, K-142). |
| L2.E2.ENERGI | Biaya energi proses per produk mebel (K-128), dari unit **keluar** stasiun, diindeks inflasi; **tidak** termasuk pool listrik pabrik E2. |
| L2.E2.OVH_PRODUK | Overhead per produk mebel (K-132): alokasi sepuluh pool E2 + bagian mengikuti kegiatan E2; **tidak** termasuk energi proses dan upah langsung. |
| L2.E2.PDPT_GRADE2 | Penjualan produk KW per produk (K-115) = (input produksi − volume produksi) × porsi KW × harga bersih KW; **tidak** dikurangi porsi daur ulang dan **tidak** mengurangi biaya produksi. |
| L2.E2.BIAYA_PROD | Biaya produksi per produk mebel (K-134) = bahan (termasuk papan pada harga transfer) + upah langsung + energi + overhead; **tidak** termasuk perubahan barang dalam proses. |
| L2.E2.HPP | Beban pokok per produk mebel (K-135) = volume jual × biaya rata-rata per buah; **tidak** dikurangi penjualan produk KW. |

### O.2 Isi akun TB laba rugi

Saldo TB akun laba rugi = jumlah arus Januari sampai bulan itu (tidak ada saldo pembuka laba rugi; horizon dalam satu tahun). Tanda mengikuti `KONTRAK.md`: debit positif, kredit negatif. Pendapatan bersaldo kredit, kecuali akun potongan, klaim, dan retur yang bersaldo debit. Akun pengurang beban juga bersaldo kredit.

TB **tidak** memuat eliminasi penjualan internal: akun penjualan dan beban pokok dicatat sebelum eliminasi (K-142), dan tidak ada akun eliminasi yang terisi. Jadi akun PENJUALAN dan HPP memuat transfer papan sebesar nilai yang sama. Keduanya saling menutup, jadi jumlah akun laba rugi tidak terpengaruh.

Biaya pabrik dicatat penuh **menurut sifatnya** di akun gaji, upah, BPJS, penyusutan, overhead, dan energi. Bagian yang bulan itu dibebankan ke produk dikeluarkan lagi dari beban lewat akun pengurang `BIAYA_DISERAP`, karena menjadi persediaan; ia baru menjadi beban lewat HPP saat barangnya terjual. Jadi biaya konversi **tidak** tercatat dua kali. Yang masih tercatat ulang hanya beban kapasitas menganggur: biayanya sudah ada di akun menurut sifat dan muncul sekali lagi di IDLE, akun reklasifikasi yang belum punya akun lawan.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E3 + E2 | pendapatan kotor semua produk dan kanal kedua engine (K-10, K-110), **termasuk** kanal transfer E3 |
| POTONGAN, KLAIM, RETUR | E3 + E2 | K-11 sampai K-13, K-111 sampai K-113 (kanal transfer nol) |
| PDPT_SAMPINGAN | E3 + E2 | penjualan sebetan (K-15) + penjualan produk KW (K-115) |
| JUAL_KHUSUS | E3 | beban olah dan jual sebetan (K-15) |
| HPP | E3 + E2 | beban pokok per produk (K-35, K-135), sebelum eliminasi |
| HPP_IKUTAN | E3 | beban pokok sebetan (K-23b) |
| IDLE | E3 + E2 | beban kapasitas menganggur E3 (K-31, hanya Januari) + E2 (K-131, nol) |
| BIAYA_DISERAP | E3 + E2 | pengurang beban, **kredit (negatif)**: biaya konversi yang bulan itu dibebankan ke produk kedua engine = upah langsung (K-33 butir 2, K-133) + energi proses (K-28, K-128) + overhead per produk (K-32, K-132, termasuk bagian mengikuti kegiatan). **Tidak** termasuk biaya bahan (termasuk papan dari E3), beban kapasitas menganggur, dan perubahan barang dalam proses; **tidak** dikurangi kredit sebetan. Menurut produksi bulan itu, bukan penjualan |
| KAPITALISASI_BIAYA | E2 | nol: gaji pabrik yang dikapitalisasi menjadi aset pengembangan; porsi kapitalisasi kosong (K-117). Biaya konversi bukan di akun ini, melainkan di BIAYA_DISERAP |
| AFKIR, VARIANS | E3 + E2 | nol di masukan ini |
| ENERGI | E3 + E2 | energi proses (K-28, K-128), menurut sifat |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | E3 + E2 | pool 4, 5, 6 kedua engine: bagian dasar + bagian mengikuti kegiatan |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | E3 + E2 | pool 7 sampai 10 kedua engine |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55) |
| UPAH_HARIAN | lapis umum, dari kedua engine | upah borongan E3 + biaya shift E3 (nol) + upah harian dan borongan E2 + biaya shift E2 (K-52) |
| IMBALAN, PROMOSI, LISTING, KIRIM, KOMISI, CKPN_BEBAN, AMORT_PREPAID | lapis umum | K-57, K-42, K-43, K-40, K-41, K-90, K-65 |
| GA_SEWA_KANTOR, GA_PROFESIONAL, GA_ATK | lapis umum | tiga pos beban umum tunai yang diisi (K-45); 11 akun GA lain nol |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-70, K-71, K-64, K-100 |
| LABA_JUAL_ASET, LAIN_LAIN | lapis umum | K-63 (truk angkut, Maret), K-100 (Februari) |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 (tangguhan nol) |
| JASA_MANAJEMEN, PROVISI_BEBAN, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | lapis umum | nol di masukan ini |
| akun blok tidak hidup (K18_*, K20_*, K3_*, BEBAN_NRV) | E3, E2 | nol (K-17, K-117); termasuk K3_BEBAN_HAK_BAHAN (hak ambil-atau-bayar bahan yang dipakai atau hangus) dan akun **neraca** K3_HAK_BAHAN (saldo uang mukanya) |

**Hubungan kontrol TB**, berlaku setiap akhir bulan:
- Jumlah semua akun neraca = nol (SALDO_LABA sudah memuat laba berjalan).
- Jumlah semua akun laba rugi = −(laba bersih kumulatif sejak Januari) + saldo akun IDLE. Tanpa akun IDLE, jumlahnya tepat minus laba bersih kumulatif. IDLE satu-satunya akun reklasifikasi yang terisi di paket ini.
- Besar BIAYA_DISERAP (tanpa tanda) = biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58) + penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) + ketujuh akun OVH_ + ENERGI − IDLE, semuanya kumulatif dan untuk kedua engine bersama. Hubungan ini tidak berlaku per engine, karena biaya SDM dan penyusutan dibagi 0,35 dan 0,65 (K-141).
- BIAYA_DISERAP tidak sama dengan bagian konversi di beban pokok; selisihnya adalah perubahan barang dalam proses, barang jadi, dan persediaan papan di E2.

### O.3 Pos memo yang tidak memengaruhi laporan

Pos analisis berikut adalah memo, rasio, cek, atau penjumlah ulang. Pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo di kedua engine:**
- Kapasitas input per bulan, dengan dan tanpa shift tambahan; jam orang tersedia, dengan dan tanpa shift tambahan; kebutuhan operator per tahap atau stasiun = operator per lini × lini × (shift dasar + shift tambahan dibuka); tahap atau stasiun penentu.
- M³ atau unit keluar tahap; susut tak terpakai per tahap dan sebetan per tahap (E3).
- Harga neto per unit, laba kotor per unit, dan margin per produk; bagian variabel beban pokok, upah variabel per produk E3, dan overhead variabel per produk. Bagian variabel beban pokok membagi dengan volume produksi (tidak dijaga).
- Selisih tarif borongan per produk (nol).
- Cek: kapasitas input, kapasitas jam mesin, jam orang, rendemen, neraca massa per tahap dan sepanjang rantai (E3), kredit sebetan, mutasi bahan, barang jadi, sebetan, pita, cukai, cadangan, garansi, alokasi habis, dan upah utuh (E2). Cek neraca massa hanya bermakna di bulan aktual.
- Cek kebutuhan orang lapis umum = orang LANGSUNG (135) + pekerja harian kedua engine (4 + 15) − kebutuhan operator kedua engine; bila hasilnya positif dipakai nol. Di Februari dan Maret cek ini −9 karena shift tambahan komponen menambah kebutuhan operator 24 orang (6 × 4 lini). Cek ini tidak memengaruhi laporan.

**Memo di lapis khusus:**
- Per engine: harga jual bersih per unit, biaya per unit jadi, margin per unit, biaya bahan per m³ papan, biaya kayu bulat per m³ papan, rendemen kumulatif (volume produksi ÷ input produksi), energi, upah, kredit sebetan per m³ papan; biaya papan per buah mebel; biaya hardware, lem, dan cat per buah; overhead tetap terserap per unit (E3 dan E2); margin kotor per model mebel. Rasio dibagi volume produksi atau input produksi dan bernilai nol bila pembaginya nol.
- Cek kuantitas transfer (m³ jual kanal transfer − m³ papan dibeli E2) dan cek nilai transfer (penjualan internal E3 − pembelian papan E2 Rp): nol tiap bulan.
- Cek mutasi barang jadi, cek pemindahan biaya ke barang jadi, dan cek alokasi overhead per engine.
- Peta FSLI lapis khusus (pendapatan, bahan, upah langsung, overhead dan energi, kapasitas menganggur, persediaan, penjualan sampingan, persediaan sebetan). Peta ini hanya penjumlah ulang, bukan pos laporan.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai:
- E3: susut terukur per tahap, pemakaian bahan menurut buku besar, biaya produksi menurut buku besar dan kartu biaya.
- E2: pemakaian bahan menurut buku besar, biaya produksi menurut buku besar dan kartu biaya, pemakaian provisi garansi menurut buku besar.
- Lapis khusus: stok fisik bahan kedua engine; tally kayu bulat, papan, dan sebetan; m³ kayu keluar dan unit komponen menurut perintah kerja (pemakaian kayu lawan cutting list); volume terjual menurut faktur kedua engine; input, unit baik, reject, dan susut aktual kedua engine; kelompok akun GL overhead per engine.

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E3.SUSUT_UKUR, L2.E3.PAKAI_GL, L2.E2.PAKAI_GL, L2.E2.GARANSI_PAKAI_GL, L3.PRD20.STOK_FISIK_E3, L3.PRD20.STOK_FISIK_E2, L3.PRD20.KAYU_BULAT_AKT, L3.PRD20.PAPAN_AKT, L3.PRD20.SEBETAN_AKT, L3.PRD20.M3_KELUAR_AKT, L3.PRD20.UNIT_KOMPONEN_AKT, L3.PRD20.VOL_JUAL_AKT_E3, L3.PRD20.VOL_JUAL_AKT_E2, L3.PRD20.INPUT_AKT_E3, L3.PRD20.BAIK_AKT_E3, L3.PRD20.REJECT_AKT_E3, L3.PRD20.SUSUT_AKT_E3, L3.PRD20.INPUT_AKT_E2, L3.PRD20.BAIK_AKT_E2, L3.PRD20.REJECT_AKT_E2, L3.PRD20.SUSUT_AKT_E2, L3.PRD20.KELOMPOK_GL.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E3` dan `E2` mengisi dimensi engine itu; isinya menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | `penjualan kayu olahan ke pihak luar`, `transfer ke produksi mebel`, `ekspor per kontainer`, `pembeli lokal dan toko mebel`, `proyek dan institusi` (urutan ini) | K-140 |
| produk `p` | E3 | `papan kayu kering` | K-10 |
| kanal `c` | E3 | `penjualan kayu olahan ke pihak luar`, `transfer ke produksi mebel` | K-10, K-142 |
| tahap `s` | E3 | `penggergajian`, `pengeringan kiln` (**berurutan** hulu ke hilir); atribut basis upah `BORONG`, `BULANAN` | K-20, K-21, K-33 |
| bahan `m` | E3 | `kayu bulat`, `bahan penolong penggergajian` | K-24 sampai K-27 |
| energi `j` | E3 | `listrik`, `panas boiler` | K-28 |
| ikutan `b` | E3 | `sebetan dan serbuk` | K-15, K-23a, K-23b |
| pool `g` | E3 | `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan laboratorium`, `asuransi pabrik` | sepuluh pool K-29, **berurutan** |
| produk `p` | E2 | `mebel ruang makan`, `mebel ruang tidur`, `lemari dan rak` | K-110 |
| kanal `c` | E2 | `ekspor per kontainer`, `pembeli lokal dan toko mebel`, `proyek dan institusi` | K-110 |
| stasiun `s` | E2 | `komponen`, `perakitan`, `ampelas dan finishing`, `kemas` (**berurutan**); atribut basis upah `JAM`, `BORONG`, `JAM`, `BULANAN` | K-120, K-121a, K-133 |
| bahan `m` | E2 | `papan kayu kering` (atribut kelompok `INTERNAL`), `hardware dan fitting`, `lem`, `cat dan bahan finishing`, `amplas dan thinner`, `kemasan dan karton mebel` (atribut kelompok `BELI`) | K-124 sampai K-127 |
| energi `j` | E2 | `listrik`, `udara tekan` | K-128 |
| pool `g` | E2 | sepuluh nama yang sama dengan pool E3, urutan sama | K-129, **berurutan** |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `lini gergaji dan kiln`, `mesin komponen CNC baru` (atribut `L1.11.TUJUAN=PABRIK`), `truk angkut` (`JUAL`), `peralatan kantor` (`UMUM`) | K-60 sampai K-63 |
| sewa `l` | L1 | `gudang kontainer sewaan`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E3.STASIUN, L2.E3.PRODUK, L2.E3.KANAL, L2.E3.BAHAN, L2.E3.JENIS_ENERGI, L2.E3.IKUTAN, L2.E3.POOL, L2.E3.KEMASAN, L2.E2.STASIUN, L2.E2.PRODUK, L2.E2.KANAL, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL (diisi lewat `anggota.csv` lingkup engine); L3.PRD20.PRODUK_E3, L3.PRD20.STASIUN_E3, L3.PRD20.BAHAN_E3, L3.PRD20.KANAL_E3, L3.PRD20.ENERGI_E3, L3.PRD20.IKUTAN_E3, L3.PRD20.PRODUK_E2, L3.PRD20.STASIUN_E2, L3.PRD20.BAHAN_E2, L3.PRD20.KANAL_E2, L3.PRD20.ENERGI_E2 (catatannya diganti `anggota.csv`). Dimensi kemasan beredar `q` E3 tidak punya anggota (K-17).
Input (daftar anggota lapis umum): L1.1.PERIODE (dari `periode.csv`), L1.9.KELOMPOK, L1.10.TUJUAN, L1.10.DEPT, L1.11.ASET, L1.12.SEWA, L1.12.FASILITAS (lewat `anggota.csv` lingkup L1). L1.16.MAP_GL dan L1.18.ENTITAS tidak punya anggota: pemetaan GL hanya untuk bulan aktual, dan tidak ada alokasi antarentitas (K-45).

Hal yang berlaku untuk tabel di atas:
- Basis upah ditulis dua kali dengan nilai sama: sebagai atribut anggota `s` dan sebagai isian (L2.E3.BASIS_UPAH; L2.E2.BASIS_UPAH untuk komponen, finishing, dan kemas; L3.PRD20.BASIS_UPAH_RAKIT untuk perakitan). Nilai teks ditulis persis `JAM`, `BORONG`, atau `BULANAN`.
- Kelompok bahan E2 juga ditulis dua kali dengan nilai sama: sebagai atribut anggota `m` E2 dan sebagai isian L3.PRD20.KELOMPOK_BAHAN_E2. Nilai teks persis `BELI` atau `INTERNAL`. Hanya bahan `BELI` yang harganya dibentuk dari harga pesanan (K-125).
- Nama anggota `papan kayu kering` dipakai tiga kali dan harus persis sama: produk E3, bahan E2, dan indeks yang dirujuk tautan transfer (K-142). Nama kanal `transfer ke produksi mebel` juga harus persis sama di lingkup L1 dan E3.
- Dimensi `g` dipakai dua engine dengan nama yang sama; porsi variabel, dasar, dan tarif pool diisi per engine, di baris engine masing-masing.
- Bahan, energi, dan tahap kedua engine adalah daftar terpisah walaupun ada nama yang sama (`listrik`). Harga energi diisi per engine.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini tidak ada pembagi dijaga yang bernilai nol pada pos laporan atau pos rinci. Jaga ini berlaku antara lain untuk:
- harga rata-rata bahan, biaya rata-rata per unit barang jadi, dan nilai rata-rata sebetan (K-27, K-35, K-23b, K-127, K-135);
- harga bahan E3 bila (1 − susut terima) nol (K-25) dan harga landed E2 bila (1 − susut terima) nol (K-125);
- harga transfer dan volume transfer bila (1 + skenario harga), (1 + skenario bahan), atau (1 + skenario volume) nol (K-142);
- utilisasi tahap atau stasiun bila jam tersedia nol; shift tambahan bila jam per shift nol (K-22a, K-122a);
- alokasi pool dan bagian mengikuti kegiatan bila jumlah basis nol (K-29a, K-32, K-129a, K-132);
- pembagian biaya shift E2 ke produk bila jam mesin stasiun nol (K-133 butir 2);
- rasio memo lapis khusus dan harga neto per unit. Rasio pemakaian kayu lawan cutting list (memo) membagi dengan unit komponen aktual × kayu kotor; pembagi itu nol di ketiga bulan BP (aktual kosong), dan hasilnya nol;
- nilai rata-rata pita, pungutan melekat, dan cadangan (blok kosong, K-17, K-117).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan perhitungan tangan memakainya apa adanya:
- E3: hasil kali rendemen tahap hilir (K-21); utilisasi kapasitas normal E3 (K-31); jumlah jam orang papan (K-33); jumlah biaya produksi (pembagi varians, K-36); volume produksi papan (memo bagian variabel beban pokok).
- E2: hasil kali (1 − reject) stasiun hilir (K-121a); utilisasi kapasitas normal E2 (K-131); jumlah jam orang semua produk E2 (K-133 butir 3); jumlah biaya produksi (K-136); volume produksi tiap produk (memo).
- Lapis umum: hari kalender (dari `periode.csv`); umur aset dan masa sewa (K-62, K-64).
