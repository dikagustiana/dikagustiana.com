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
