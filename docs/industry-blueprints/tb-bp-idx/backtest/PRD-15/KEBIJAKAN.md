# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-15 (pabrik keramik dua lini: ubin dan sanitasi)

Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus PRD-15.
- **E3 (lini ubin, konversi rendemen):** ubin keramik dan ubin granit porselen dalam m² setara; bahan body dan glasir dengan harga landed; sortir menghasilkan ubin grade kedua dan afal sebagai produk ikutan; reject mentah dan regrind didaur ke body; shift tambahan press di Februari; kapasitas menganggur di Januari; seluruh kanal transfer adalah penjualan internal ke lini sanitasi.
- **E2 (lini sanitasi, resep dan stasiun):** kloset, wastafel dan perlengkapan, paket kloset dan ubin proyek dalam buah; slip casting dengan cetakan gips; reject per stasiun dan produk KW; ubin lantai dibeli dari lini ubin; shift tambahan sortir sanitasi di Februari dan Maret.

Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03. Kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus kedua engine dan PRD-15, dengan subjudul per engine: E3 memakai nomor K-10 sampai K-37, E2 memakai nomor K-110 sampai K-137, dan aliran antar-engine ada di E.3 (K-140 sampai K-143). Kata "kanal" di lapis umum berarti salah satu dari tiga kanal paket (K-140).

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, dan persen ditulis sebagai pecahan. Satuan produk E3 adalah **meter persegi setara** (m²; ubin dan produk ikutannya), satuan produk E2 adalah **buah** (unit sanitasi). Bahan memakai satuannya sendiri: kg untuk bahan body, slip, dan glasir; liter untuk tinta digital; satuan untuk kemasan dan karton; buah untuk cetakan gips; m² untuk ubin lantai yang dibeli lini sanitasi. Jam berarti jam mesin atau jam orang menurut konteks.

M², buah, satuan bahan, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara, kecuali shift tambahan yang dibulatkan ke atas (K-22a, K-122a): hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, harga produk ikutan dan produk KW, dan tarif jasa adalah harga **tanpa PPN**.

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
- Tidak diindeks (nilai nominal bulan itu): harga jual per m² dan per buah (K-10, K-110), harga ikutan dan harga bersih produk KW (K-15, K-115), harga pesanan, ongkos angkut, dan potongan lot bahan kedua engine (K-25, K-125), ongkos kirim per unit, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: volume jual kedua engine semua kanal, termasuk kanal transfer (K-10, K-110);
- SKEN_HARGA: harga jual daftar kedua engine (K-10, K-110) dan harga ikutan E3, baik untuk pendapatan ikutan maupun nilai realisasi netonya (K-15, K-23a); harga bersih produk KW E2 **tidak** dikali skenario harga (K-115);
- SKEN_BAHAN: harga bahan kedua engine (K-25, K-125);
- SKEN_ENERGI: harga energi proses kedua engine (K-28, K-128) dan pool listrik pabrik kedua engine, bagian dasar dan bagian mengikuti kegiatan (K-29, K-29a, K-129, K-129a);
- SKEN_UPAH: dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya shift tambahan kedua engine (K-51, K-33, K-133, K-22a, K-122a).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD (kedua engine) dikonversi dengan kurs bulan itu; di masukan ini harga USD kosong. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E2.HARGA_USD, L2.E3.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Kanal, volume, dan pendapatan

Paket ini memakai dua engine dalam satu entitas pabrik keramik.
- **Engine ubin (E3)**, konversi rendemen: `ubin keramik` dan `ubin granit porselen`, dengan dua produk ikutan dari tahap sortir: `ubin grade kedua` dan `afal dan pecahan`. Satuan produk E3 adalah **meter persegi setara** (m²). Nomor kebijakannya K-10 sampai K-37.
- **Engine sanitasi (E2)**, produksi berbasis resep dan stasiun: `kloset`, `wastafel dan perlengkapan`, dan `paket kloset dan ubin proyek`. Satuan produk E2 adalah **buah** (unit). Nomor kebijakannya K-110 sampai K-137.

Lapis umum memakai tiga kanal: `toko bangunan dan distributor`, `proyek dan pengembang`, dan `transfer ke lini sanitasi`. E3 memakai ketiganya; E2 hanya memakai dua kanal pertama. Lapis umum membaca angka per kanal sebagai jumlah kedua engine (K-140). Seluruh penjualan E3 di kanal `transfer ke lini sanitasi` adalah penjualan internal ke lini sanitasi. Lini sanitasi membelinya sebagai bahan `ubin lantai paket proyek`, dan penjualan itu dieliminasi (K-142). Biaya SDM pabrik dan penyusutan pabrik lapis umum dibagi 60% ke E3 dan 40% ke E2 (K-141). Aliran antar-engine ada di K-140 sampai K-143.

Dalam bagian engine, "per kanal" berarti per kanal **milik engine itu**. Angka engine untuk pasangan produk dan kanal yang volumenya kosong bernilai nol. Kata "bulan berikut" mengikuti K-03: di Maret dipakai angka Maret sendiri.

### B.1 Engine ubin (E3)

**K-10 Volume jual dan pendapatan kotor E3.** Pendapatan diakui pada bulan barang dikirim. Tidak ada pendapatan diterima di muka, konsinyasi, atau kontrak menurut progres. Per produk dan kanal:
- Volume jual (m²) = volume isian × (1 + skenario volume).
- Harga daftar per m² = harga dasar seri × (1 + premi seri). Harga ini **sama untuk semua kanal** produk itu, termasuk kanal transfer: ubin keramik 62.000 × (1 + 0) = 62.000, ubin granit porselen 100.000 × (1 + 0,15) = 115.000.
- Harga setelah skenario = harga daftar × (1 + skenario harga). Harga tanpa PPN, tidak diindeks, dan sama setiap bulan.
- Pendapatan kotor = volume jual × harga setelah skenario.

Di masukan ini kedua produk dijual di kanal toko bangunan dan proyek. Kanal transfer hanya berisi ubin keramik, dengan volume pecahan (mis. 1.016,92 m² di Januari).
Input: L2.E3.VOL_JUAL (diisi langsung), L3.PRD15.HARGA_DASAR_SERI, L3.PRD15.PREMIUM_SERI (harga daftar mengisi L2.E3.HARGA semua kanal; jangan mengisi L2.E3.HARGA).
Harga daftar per m² adalah pos rinci L3.PRD15.HARGA_SERI.

**K-11 Potongan dagang E3.** Potongan = pendapatan kotor × persen program dagang kanal itu. Persennya sama untuk kedua produk di satu kanal: toko bangunan dan distributor 12%, proyek dan pengembang 6%, transfer ke lini sanitasi 20%. Potongan mengurangi pendapatan, dasar piutang, dan dasar PPN. Harga transfer neto ubin keramik = 62.000 × (1 − 0,20) = 49.600 per m².
Input: L3.PRD15.TRADE_E3 (per kanal; mengisi L2.E3.DISKON_PCT untuk semua produk; jangan mengisi L2.E3.DISKON_PCT).

**K-12 Klaim pelanggan E3.** Klaim = pendapatan kotor (bukan pendapatan setelah potongan) × persen klaim. Di masukan ini hanya ubin granit porselen di kanal proyek dan pengembang, 0,5%. Klaim mengurangi pendapatan pada bulan penjualan.
Input: L2.E3.KLAIM_PCT.

**K-13 Retur E3.** Retur = (pendapatan kotor − potongan) × persen retur produk dan kanal. Di masukan ini: ubin keramik di toko bangunan 1%; ubin granit porselen di toko bangunan 0,6% dan di proyek 0,4%. Retur mengurangi pendapatan pada bulan penjualan. Barang retur **tidak** kembali ke persediaan, beban pokok tetap dihitung dari volume jual penuh, dan tidak ada biaya penanganan retur.
Input: L3.PRD15.RETUR_E3 (mengisi L2.E3.RETUR_PCT; jangan mengisi L2.E3.RETUR_PCT).

**K-14 Pendapatan neto E3.** Per produk dan kanal = kotor − potongan − klaim − retur. Pendapatan neto per kanal E3 = jumlah atas kedua produk. Angka ini **sebelum** eliminasi, termasuk kanal transfer. Ia dipakai sebagai dasar komisi lapis umum (K-41) dan dasar penjualan internal (K-142).

Dasar piutang dan dasar PPN keluaran per kanal E3 = pendapatan neto kanal × (1 − porsi penjualan internal kanal itu). Porsi kanal transfer 1, jadi dasarnya nol; dua kanal lain 100%.

**K-15 Penjualan produk ikutan ubin.** Grade kedua dan afal terbentuk di tahap sortir (K-23a) dan dijual dari persediaannya (K-23b).
- Pendapatan ikutan = m² terjual × harga jual ikutan × (1 + skenario harga). Harga ubin grade kedua 32.000 per m², afal dan pecahan 1.500 per m² setara, sama setiap bulan.
- Pendapatan ini disajikan di pendapatan bersih sebagai "penjualan produk sampingan dan produk KW". Ia dianggap tunai (tanpa piutang) dan dikenai PPN keluaran penuh pada tarif umum, tanpa porsi kena PPN kanal.
- Beban olah dan jual ikutan = pendapatan ikutan × persen biaya olah jualnya: grade kedua 5%, afal 20%. Beban ini masuk beban penjualan (K-44), dasar PPN masukan, dan utang lain-lain, tetapi tidak masuk akrual.

Input: L3.PRD15.HARGA_GRADE_B, L3.PRD15.HARGA_AFAL (mengisi L2.E3.HARGA_IKUTAN), L3.PRD15.BIAYA_IKUT_E3 (mengisi L2.E3.BIAYA_IKUTAN_PCT). Jangan mengisi kedua baris L2 itu.

**K-16 Pendapatan E3 yang dikirim ke lapis umum.** E3 mengirim pendapatan neto per kanal (K-14) dan penjualan ikutan (K-15). Eliminasi penjualan internal terjadi sekali di lapis umum (K-142).
Input: L2.E3.PORSI_INTERNAL (diisi langsung: `transfer ke lini sanitasi` 1; kanal lain kosong).

**K-17 Blok E3 yang tidak hidup.** Blok berikut netral karena isiannya kosong:
- kontrak menurut progres (pendapatan progres, aset dan liabilitas kontrak);
- royalti dan iuran atas penjualan dengan utangnya;
- cukai, pita, pajak rokok, penundaan dan jaminannya, PPN atas harga jual eceran;
- cadangan penurunan nilai barang jadi (kosong berarti tanpa cadangan);
- kemasan beredar dan jaminannya;
- aset tetap dan provisi yang dikelola engine;
- beban penjualan khusus per kanal E3;
- hak ambil-atau-bayar bahan (uang muka hak, pemakaian, dan hak yang hangus);
- harga bahan dalam USD dan tarif borongan per produk;
- penghapusan barang jadi di gudang (persen kosong, jadi tidak ada m² dihapus dan afkir nol);
- penanda "tidak melalui tahap": kedua produk ubin melewati kelima tahap.

Input: L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN, L2.E3.NILAI_KONTRAK, L2.E3.PCT_SELESAI, L2.E3.BEBAN_ROYALTI, L2.E3.HARI_BAYAR_ROYALTI, L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.CAPEX_ASET_LAIN, L2.E3.DEPLESI_ASET_LAIN, L2.E3.BEBAN_PROVISI, L2.E3.AKRESI_LAIN, L2.E3.REALISASI_PROVISI, L2.E3.BEBAN_JUAL_LAIN, L2.E3.HARGA_USD, L2.E3.TARIF_BORONG_PRODUK, L2.E3.PENGHAPUSAN_PCT, L2.E3.TIDAK_LEWAT (semuanya kosong).
Saldo awal (nol): L2.E3.SALDO_HAK_BAHAN, L2.E3.SALDO_ASET_LAIN, L2.E3.SALDO_PROVISI_LAIN, L2.E3.SALDO_UTANG_ROYALTI, L2.E3.SALDO_ASET_KONTRAK, L2.E3.SALDO_LIAB_KONTRAK, L2.E3.PITA_STOK_UNIT, L2.E3.PITA_SALDO, L2.E3.CUKAI_JADI_SALDO, L2.E3.UTANG_CUKAI, L2.E3.UTANG_PAJAK_ROKOK, L2.E3.CAD_NRV, L2.E3.KEM_PASAR, L2.E3.KEM_MILIK, L2.E3.SALDO_KEMASAN, L2.E3.SALDO_JAMINAN.

### B.2 Engine sanitasi (E2)

**K-110 Volume jual dan pendapatan kotor E2.** Pengakuan sama dengan K-10. Per produk dan kanal: volume jual (buah) = volume isian × (1 + skenario volume); pendapatan kotor = volume jual × harga daftar × (1 + skenario harga). Harga per buah, tanpa PPN, tidak diindeks, dan berbeda per kanal:
- kloset: toko bangunan 620.000, proyek 590.000;
- wastafel dan perlengkapan: toko bangunan 280.000, proyek 265.000;
- paket kloset dan ubin proyek: hanya kanal proyek, 900.000.

Input: L2.E2.VOL_JUAL, L2.E2.HARGA (diisi langsung di sel engine).

**K-111 Potongan dagang E2.** Potongan = pendapatan kotor × persen program dagang kanal, sama untuk ketiga produk di satu kanal: toko bangunan dan distributor 10%, proyek dan pengembang 5%.
Input: L3.PRD15.TRADE_E2 (per kanal; mengisi L2.E2.DISKON_PCT; jangan mengisi L2.E2.DISKON_PCT).

**K-112 Klaim pelanggan E2.** Klaim = pendapatan kotor × persen klaim. Di masukan ini 0,4% untuk kloset dan untuk paket kloset dan ubin proyek, keduanya di kanal proyek.
Input: L2.E2.KLAIM_PCT.

**K-113 Retur E2.** Retur = (pendapatan kotor − potongan) × persen retur. Di masukan ini: kloset di toko bangunan 0,8%, wastafel dan perlengkapan di toko bangunan 1%. Barang retur tidak kembali ke persediaan, dan tidak ada biaya penanganan retur.
Input: L3.PRD15.RETUR_E2 (mengisi L2.E2.RETUR_PCT; jangan mengisi L2.E2.RETUR_PCT).

**K-114 Pendapatan neto E2.** Per produk dan kanal = kotor − potongan − klaim − retur. Pendapatan neto per kanal E2 = jumlah atas ketiga produk. E2 tidak menjual ke engine lain: porsi penjualan internal E2 kosong, jadi dasar piutang dan dasar PPN keluaran per kanal E2 = pendapatan neto kanal itu.
Input: L2.E2.PORSI_INTERNAL (kosong).

**K-115 Produk KW sanitasi (hidup).** Sebagian unit yang di-reject di sepanjang stasiun dijual sebagai produk grade kedua (KW).
- Unit reject produk = input produksi (K-121a) − volume produksi (K-123). Ini adalah **seluruh** unit yang hilang di kelima stasiun, bukan hanya reject sortir.
- Penjualan produk KW = unit reject × porsi reject terjual sebagai KW × harga bersih KW per unit.
- Porsi dan harga: kloset 35% dan 380.000; wastafel dan perlengkapan 30% dan 140.000; paket kloset dan ubin proyek 35% dan 380.000.

Penjualan KW diakui pada bulan produksi, tanpa persediaan KW dan tanpa beban pokok tersendiri. Ia **tidak** mengurangi biaya produksi produk utama, dan porsi daur ulang slip (K-124) tidak mengurangi unit reject. Seperti penjualan ikutan E3, ia disajikan sebagai pendapatan sampingan, dianggap tunai tanpa piutang, dan dikenai PPN keluaran penuh. Tidak ada beban olah dan jual KW.
Input: L3.PRD15.GRADE_B_E2 (mengisi L2.E2.GRADE2_PCT), L3.PRD15.NRV_B_E2 (mengisi L2.E2.NRV_GRADE2). Jangan mengisi kedua baris L2 itu.

**K-116 Pendapatan E2 yang dikirim ke lapis umum.** E2 mengirim pendapatan neto per kanal (K-114) dan penjualan produk KW (K-115) sebagai pendapatan sampingan.

**K-117 Blok E2 yang tidak hidup.** Semua input blok berikut kosong, sehingga blok netral:
- liabilitas rabat dan retur terutang dengan tagihan brutonya, serta aset hak pengembalian barang;
- garansi produk dan provisinya;
- royalti dan utangnya; PPnBM dengan utang dan piutangnya;
- cukai, pita, pajak rokok, penundaan dan jaminannya; PPN atas harga jual eceran;
- cadangan penurunan nilai barang jadi dan cadangan usang bahan dan barang jadi;
- kapitalisasi biaya pengembangan dari pool SDM pabrik. Porsi kapitalisasi kosong, jadi pool 1 dan 2 E2 seluruhnya tetap di overhead (K-129);
- penghapusan barang jadi di gudang (afkir nol);
- rute produk: tidak ada penanda "tidak lewat", jadi ketiga produk melewati kelima stasiun;
- basis pakai PROSES dan stasiun titik pakai, tarif borongan per produk, harga bahan dalam USD;
- beban penjualan khusus per kanal E2.

Input: L2.E2.HARI_LIAB_DISKON, L2.E2.HARI_LIAB_RETUR, L2.E2.HAK_KEMBALI_PCT, L2.E2.GARANSI_PCT, L2.E2.GARANSI_UNIT, L2.E2.GARANSI_PAKAI_PCT, L2.E2.ROYALTI_PCT, L2.E2.ROYALTI_MIN, L2.E2.HARI_BAYAR_ROYALTI, L2.E2.PPNBM_TARIF, L2.E2.HARI_SETOR_PPNBM, L2.E2.PUNGUT_TARIF, L2.E2.PUNGUT_PAJAK_PCT, L2.E2.PUNGUT_PORSI_KELUAR, L2.E2.PUNGUT_RUSAK_PCT, L2.E2.PUNGUT_DIO_PITA, L2.E2.PUNGUT_TUNDA_PCT, L2.E2.PUNGUT_HARI_TUNDA, L2.E2.PUNGUT_JAMINAN_PCT, L2.E2.PUNGUT_REFUND_PCT, L2.E2.PPN_HT_HJE, L2.E2.PPN_HT_TARIF, L2.E2.CAD_NRV_UNIT, L2.E2.USANG_BAHAN_PCT, L2.E2.USANG_JADI_PCT, L2.E2.PORSI_KAPITAL, L2.E2.MASA_AMORT_PENGEMBANGAN, L2.E2.SISA_MASA_PENGEMBANGAN_AWAL, L2.E2.PENGHAPUSAN_PCT, L2.E2.TIDAK_LEWAT, L2.E2.STASIUN_PROSES, L2.E2.TARIF_BORONG_PRODUK, L2.E2.HARGA_USD, L2.E2.BEBAN_JUAL_LAIN (semuanya kosong).

---

## C. Kapasitas, alur produksi, dan rencana produksi

### C.1 Engine ubin (E3): tahap, rendemen, ikutan, dan rencana produksi

Ada lima tahap berurutan dari hulu ke hilir: `giling dan spray dryer`, `press`, `glasir dan dekorasi`, `kiln`, `sortir`. Kedua produk melewati kelima tahap.

**K-20 Jam tersedia E3 (shift dasar).** Jam tersedia per tahap = hari kerja (K-05) × shift per hari × jam efektif per shift × jumlah lini × (1 − persen henti tahap itu). Di masukan ini semua tahap satu lini dan 8 jam per shift:
- giling dan spray dryer: 3 shift, henti 5%;
- press: 2 shift, henti (ganti cetakan dan henti press) 8%;
- glasir dan dekorasi: 2 shift, henti 6%;
- kiln: 3 shift, henti (celah kosong dan henti kiln) 5%;
- sortir: 2 shift, henti 4%.

Kapasitas per jam (termasuk kapasitas press = ketukan per jam × keping per ketukan × m² per keping = 600 × 2 × 0,16 = 192 m² per jam), operator per lini, dan jumlah pekerja harian hanya dipakai pembanding kapasitas dan cek jumlah orang (memo, bagian O.3).
Input: L2.E3.LINI, L2.E3.SHIFT, L2.E3.JAM_SHIFT, L2.E3.HENTI_PCT (giling, glasir, sortir), L3.PRD15.HENTI_PRESS, L3.PRD15.HENTI_KILN (mengisi L2.E3.HENTI_PCT tahap press dan kiln). Memo: L2.E3.KAP_JAM (giling, glasir, sortir), L3.PRD15.KETUKAN_JAM, L3.PRD15.KEPING_KETUKAN, L3.PRD15.M2_KEPING (mengisi L2.E3.KAP_JAM press), L3.PRD15.KAP_KILN (mengisi L2.E3.KAP_JAM kiln), L2.E3.ORANG_PER_LINI, L2.E3.HC_HARIAN.

**K-21 Rendemen dan m² masuk tahap.** Rendemen suatu tahap = m² keluar bagus ÷ m² masuk tahap itu. Rendemen per produk (ubin keramik; ubin granit porselen):
- giling dan spray dryer: 1 − susut serbuk body dan kadar air (0,94; 0,93);
- press: 1 − reject ubin mentah retak atau pecah (0,98; 0,97);
- glasir dan dekorasi: isian langsung (0,99; 0,995);
- kiln: 1 − susut bakar (0,985; 0,98);
- sortir: 1 − porsi grade kedua − porsi afal − porsi reject sortir didaur ulang − sampel uji destruktif (1 − 0,05 − 0,01 − 0,01 − 0,002 = 0,928; 1 − 0,06 − 0,012 − 0,012 − 0,003 = 0,913).

Rendemen yang tidak diisi dianggap 1. M² keluar tahap = m² masuk × rendemen tahap. M² keluar tahap terakhir = volume produksi (K-23). Karena itu m² masuk tahap s = volume produksi ÷ hasil kali rendemen semua tahap dari s sampai tahap terakhir (termasuk s). M² masuk tahap pertama disebut **input produksi**.

Rendemen **tidak** memuat produk ikutan sebagai keluaran bagus: grade kedua dan afal adalah angka terpisah (K-23a). Susut tak terpakai per tahap = m² masuk × (1 − rendemen − porsi ikutan tahap itu) adalah memo neraca massa. Reject mentah dan regrind yang didaur ulang tidak kembali sebagai m² masuk; pengaruhnya hanya penghematan bahan body (K-24).

Contoh ubin keramik: input produksi = volume produksi ÷ (0,94 × 0,98 × 0,99 × 0,985 × 0,928).
Input: L3.PRD15.SUSUT_BODY, L3.PRD15.REJECT_MENTAH, L3.PRD15.SUSUT_BAKAR, L3.PRD15.PORSI_GRADE_B, L3.PRD15.PORSI_AFAL, L3.PRD15.REGRIND_RATE, L3.PRD15.SAMPEL_UJI (lewat rendemen tahap mengisi L2.E3.REND_PCT tahap giling, press, kiln, dan sortir; jangan mengisi L2.E3.REND_PCT untuk tahap itu), L2.E3.REND_PCT (tahap glasir dan dekorasi, diisi langsung).
Rendemen sortir grade utama adalah pos rinci L3.PRD15.REND_SORTIR.

**K-22 Jam mesin, jam orang, utilisasi E3.** Jam mesin per tahap = jumlah atas produk dari m² **masuk** tahap × jam mesin per m² masuk. Jam orang dihitung dengan cara yang sama memakai jam orang per m² masuk. Jam mesin dan jam orang **per produk** = jumlah atas kelima tahap.

Utilisasi tahap = jam mesin ÷ jam tersedia **shift dasar** (K-20); nilainya boleh di atas 1, dan tahap dengan jam tersedia nol berutilisasi nol. Utilisasi penentu E3 = utilisasi tertinggi di antara kelima tahap. Di masukan ini tahap penentu adalah press di ketiga bulan: di bawah normal 0,85 di Januari (sekitar 0,76), di atas 1 di Februari, dan sedikit di bawah 1 di Maret.

Jam mesin per m² masuk (keramik; granit): giling 0,0035 dan 0,0042; press 0,0054 dan 0,0074; glasir 0,0045 dan 0,0045; kiln 0,0066 dan 0,0083; sortir 0,0042 dan 0,005.
Jam orang per m² masuk (keramik; granit): giling 0,0012 dan 0,0014; press 0,001 dan 0,0012; glasir 0,0018 dan 0,002; kiln 0,0008 dan 0,001; sortir 0,003 dan 0,0036.
Input: L3.PRD15.JAM_GILING, L3.PRD15.JAM_PRESS, L3.PRD15.JAM_KILN (mengisi L2.E3.JAM_MESIN_UNIT tahap giling, press, kiln), L2.E3.JAM_MESIN_UNIT (glasir dan sortir, diisi langsung), L3.PRD15.JAM_ORANG_E3 (kelima tahap; mengisi L2.E3.JAM_ORANG_UNIT; jangan mengisi L2.E3.JAM_ORANG_UNIT).

**K-22a Shift tambahan E3.** Tiap tahap boleh punya shift cadangan. Di masukan ini hanya press yang punya satu shift cadangan, dengan biaya 45 juta per shift per bulan.
- Jam mesin per shift = hari kerja × jam per shift × jumlah lini × (1 − persen henti).
- Kekurangan jam = jam mesin dibutuhkan − jam tersedia shift dasar; bila negatif dipakai nol.
- Shift tambahan dibuka = yang lebih kecil antara shift cadangan dan (kekurangan jam ÷ jam mesin per shift, **dibulatkan ke atas** ke bilangan bulat). Bila shift cadangan kosong atau jam per shift nol, tidak ada shift dibuka.
- Biaya shift tambahan tahap = shift dibuka × biaya per shift × indeks upah × (1 + skenario upah). Biaya ini melompat saat shift dibuka dan tidak bergantung pada berapa jam yang kurang.

Di masukan ini satu shift dibuka di press hanya di Februari. Di Maret utilisasi press sedikit di bawah 1, jadi tidak ada kekurangan jam.

Biaya shift **tidak** termasuk upah harian dan borongan engine E3 (K-33 butir 1, pos rinci). Ia baru ditambahkan pada angka upah harian yang dikirim E3 ke lapis umum (K-52, K-143). Karena itu ia masuk biaya SDM kelompok LANGSUNG dan dasar utang gaji (K-56), tetapi tidak menambah dasar BPJS. Lewat biaya SDM LANGSUNG ia dibagi ke kedua engine menurut porsi biaya bersama (K-141), jadi 40% biaya shift press ikut dipikul produk sanitasi. Shift tambahan **tidak** mengubah utilisasi (K-22) dan faktor serap (K-31). Jam tersedia termasuk shift tambahan hanya dipakai cek kapasitas dan kebutuhan operator (memo).
Input: L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR.

**K-23 Rencana barang jadi E3.** Per produk (m²):
- Target stok akhir = volume jual produk bulan berikut (semua kanal, termasuk kanal transfer) × hari stok barang jadi ÷ hari kalender **bulan itu**. Hari stok 20 untuk kedua produk.
- Volume produksi = volume jual + target stok akhir − stok awal; bila negatif dipakai nol. Tidak ada m² dihapus (K-17).
- Stok akhir = stok awal + produksi − jual.

Di Januari stok awal yang besar dihabiskan, sehingga produksi Januari rendah dan press berutilisasi di bawah normal (K-31).
Input: L2.E3.DIO_JADI (diisi langsung).
Saldo awal: L2.E3.STOK_JADI_UNIT.

**K-23a Produk ikutan terbentuk dan kreditnya.** Kedua ikutan terbentuk di tahap sortir. M² ikutan terbentuk per produk = m² **masuk** tahap sortir × porsi ikutan produk itu:
- ubin grade kedua: keramik 5%, granit 6%;
- afal dan pecahan: keramik 1%, granit 1,2%.

Jumlah per ikutan = jumlah atas kedua produk. Untuk tiap ikutan:
- Nilai realisasi neto per m² = harga jual ikutan × (1 + skenario harga) × (1 − persen biaya olah jual ikutan itu): grade kedua 32.000 × 0,95 = 30.400; afal 1.500 × 0,80 = 1.200.
- Ikutan dinilai pada nilai realisasi neto saat terbentuk: nilai masuk persediaan ikutan = m² terbentuk × nilai realisasi neto.
- Jumlah yang sama **mengurangi** biaya produksi produk asalnya: kredit ikutan per produk = jumlah atas kedua ikutan dari (m² ikutan dari produk itu × nilai realisasi neto).

Reject sortir yang didaur ulang (regrind) dan sampel uji bukan produk ikutan: keduanya hanya mengurangi rendemen sortir (K-21), dan regrind juga menghemat bahan body (K-24).
Input: L3.PRD15.PORSI_GRADE_B, L3.PRD15.PORSI_AFAL (mengisi L2.E3.KOEF_IKUTAN tahap sortir; jangan mengisi L2.E3.KOEF_IKUTAN), L3.PRD15.HARGA_GRADE_B, L3.PRD15.HARGA_AFAL, L3.PRD15.BIAYA_IKUT_E3.

**K-23b Persediaan dan penjualan ikutan.** Untuk tiap ikutan:
- Target stok akhir = m² terbentuk bulan berikut × hari stok ikutan ÷ hari kalender bulan itu. Hari stok: grade kedua 20, afal 10.
- M² terjual = stok awal + terbentuk − target stok akhir; bila negatif, nol. Stok akhir = stok awal + terbentuk − terjual.
- Nilai rata-rata per m² (rata-rata tertimbang bulanan) = (saldo Rp awal + nilai masuk bulan itu) ÷ (stok awal + m² terbentuk); nol bila pembaginya nol.
- Beban pokok ikutan = m² terjual × nilai rata-rata. Saldo akhir Rp = saldo awal + nilai masuk − beban pokok ikutan.

Beban pokok ikutan masuk beban pokok E3 (K-37). Pendapatannya di K-15 memakai harga jual penuh, bukan nilai realisasi neto. Saldo awal grade kedua dinilai 30.000 per m², di bawah nilai realisasi neto 30.400, jadi nilai rata-rata Januari berada di antara keduanya.
Input: L2.E3.DIO_IKUTAN (diisi langsung).
Saldo awal: L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN.

### C.2 Engine sanitasi (E2): stasiun, reject, dan rencana produksi

Ada lima stasiun berurutan dari hulu ke hilir: `slip casting`, `pengeringan dan rapikan`, `glasir sanitasi`, `pembakaran sanitasi`, `sortir sanitasi`. Ketiga produk melewati kelima stasiun.

**K-120 Jam tersedia E2 (shift dasar).** Jam tersedia per stasiun = hari kerja × shift per hari × jam efektif per shift × jumlah lini × (1 − persen henti). Di masukan ini semua stasiun satu lini dan 8 jam per shift:
- slip casting: 2 shift, henti 5%;
- pengeringan dan rapikan: 2 shift, henti 3%;
- glasir sanitasi: 2 shift, henti 5%;
- pembakaran sanitasi: 3 shift, henti (celah kosong dan henti kiln sanitasi) 5%;
- sortir sanitasi: 1 shift, henti 3%.

Kapasitas per jam, operator per lini, dan pekerja harian hanya memo. Kapasitas tuang per jam = tuang per cetakan per hari × cetakan aktif ÷ (lini × shift × jam per shift slip casting) = 1 × 280 ÷ 16 = 17,5 unit per jam (nol bila pembaginya nol).
Input: L2.E2.LINI, L2.E2.SHIFT, L2.E2.JAM_SHIFT, L2.E2.HENTI_PCT (empat stasiun selain pembakaran), L3.PRD15.HENTI_KILN_E2 (mengisi L2.E2.HENTI_PCT pembakaran). Memo: L2.E2.KAP_JAM (pengeringan, glasir, sortir), L3.PRD15.TUANG_CETAKAN_HARI, L3.PRD15.CETAKAN_AKTIF (mengisi L2.E2.KAP_JAM slip casting), L3.PRD15.KAP_KILN_E2 (mengisi L2.E2.KAP_JAM pembakaran), L2.E2.ORANG_PER_LINI, L2.E2.HC_HARIAN.

**K-121 Rute produk.** Satu daftar stasiun berlaku untuk semua produk. Penanda "tidak lewat" kosong di masukan ini, jadi ketiga produk melewati kelima stasiun.

**K-121a Alur unit antarstasiun dan reject.** Persen reject stasiun adalah persen dari unit yang **masuk** stasiun itu (kloset; wastafel dan perlengkapan; paket kloset dan ubin proyek):
- slip casting: reject tuang 4%, 3%, 4%;
- pengeringan dan rapikan: retak kering 5%, 3%, 5%;
- glasir sanitasi: reject glasir dan warna 2%, 1,5%, 2%;
- pembakaran sanitasi: reject bakar 6%, 4%, 6%;
- sortir sanitasi: reject sortir 3%, 2%, 2%.

Untuk produk p:
1. Faktor hilir stasiun s = hasil kali (1 − reject) atas stasiun dari s sampai stasiun terakhir.
2. Unit masuk stasiun = volume produksi (K-123) ÷ faktor hilir stasiun itu. Unit keluar stasiun = unit masuk × (1 − reject).
3. **Input produksi** = unit masuk stasiun pertama (slip casting) = unit dituang.

Contoh kloset: input produksi = volume produksi ÷ (0,96 × 0,95 × 0,98 × 0,94 × 0,97). Unit reject di seluruh rantai = input produksi − volume produksi (dasar produk KW, K-115).
Input: L3.PRD15.TUANG_REJECT, L3.PRD15.RETAK_KERING, L3.PRD15.REJECT_GLASIR_E2, L3.PRD15.REJECT_BAKAR_E2, L3.PRD15.REJECT_SORTIR_E2 (mengisi L2.E2.REJECT_PCT; jangan mengisi L2.E2.REJECT_PCT).

**K-122 Jam mesin, jam orang, utilisasi E2.** Jam mesin stasiun = jumlah atas produk dari unit **masuk** stasiun × jam mesin per unit masuk. Jam orang sama, memakai jam orang per unit masuk. Utilisasi stasiun = jam mesin ÷ jam tersedia shift dasar (nol bila jam tersedia nol). Utilisasi penentu E2 = utilisasi tertinggi di antara kelima stasiun. Di masukan ini stasiun penentu adalah sortir sanitasi di ketiga bulan: sekitar 0,90 di Januari, di atas 1 di Februari dan Maret. Jam mesin dan jam orang per produk = jumlah atas semua stasiun.

Jam mesin per unit masuk (kloset; wastafel; paket):
- slip casting: 0,065; 0,043; 0,065;
- pengeringan dan rapikan: 0,058; 0,043; 0,058;
- glasir sanitasi: 0,072; 0,05; 0,072;
- pembakaran sanitasi: 0,118; 0,083; 0,118;
- sortir sanitasi: 0,06; 0,04; 0,065.

Jam orang per unit masuk (kloset; wastafel; paket): slip casting 0,03; 0,02; 0,03; pengeringan 0,012; 0,008; 0,012; glasir 0,015; 0,01; 0,015; pembakaran 0,006; 0,005; 0,006; sortir 0,012; 0,009; 0,014.
Input: L2.E2.JAM_MESIN_UNIT (empat stasiun selain pembakaran), L3.PRD15.JAM_KILN_E2 (mengisi L2.E2.JAM_MESIN_UNIT pembakaran), L3.PRD15.JAM_ORANG_E2 (mengisi L2.E2.JAM_ORANG_UNIT; jangan mengisi L2.E2.JAM_ORANG_UNIT).

**K-122a Shift tambahan E2.** Aturannya sama dengan K-22a. Di masukan ini hanya sortir sanitasi yang punya satu shift cadangan, dengan biaya 25 juta per shift per bulan. Satu shift dibuka di Februari dan Maret.

Biaya shift E2 **tidak** termasuk upah harian dan borongan engine E2 (K-133 butir 1). Ia ditambahkan pada angka upah harian yang dikirim E2 ke lapis umum (K-52, K-143), masuk dasar utang gaji, dan tidak menambah dasar BPJS. Pembebanannya ke produk E2 mengikuti K-133 butir 2. Shift tambahan tidak mengubah utilisasi dan faktor serap.
Input: L2.E2.SHIFT_CADANGAN, L2.E2.BIAYA_SHIFT_DASAR.

**K-123 Rencana barang jadi E2.** Sama dengan K-23:
- target stok akhir = volume jual bulan berikut × hari stok barang jadi ÷ hari kalender bulan itu (kloset 20, wastafel 20, paket 10);
- volume produksi = jual + target − stok awal, minimal nol; tidak ada unit dihapus (K-117);
- stok akhir = stok awal + produksi − jual.

Input: L2.E2.DIO_JADI (diisi langsung).
Saldo awal: L2.E2.STOK_JADI_UNIT.

---

## D. Bahan dan energi

### D.1 Engine ubin (E3)

Bahan `m` dan kelompoknya: `tanah liat`, `feldspar`, `pasir silika dan frit` (kelompok BODY, kg); `glasir` (GLASIR, kg); `tinta digital` (GLASIR, liter); `kemasan dan karton ubin` (KEMASAN, satuan karton).

**K-24 Pemakaian bahan E3.** Per produk dan bahan, dua jalur dijumlahkan:
- bahan body mengikuti input: input produksi (K-21) × kg bahan per m² masuk × (1 − porsi daur ulang);
- glasir, tinta, dan kemasan mengikuti produk jadi: volume produksi × pemakaian per m² barang jadi. Jalur ini **tidak** dikurangi porsi daur ulang.

Pemakaian rencana = jumlah kedua jalur × (1 + selisih pemakaian bahan itu). Pemakaian per bahan = jumlah atas produk.

Kg bahan body per m² masuk = porsi bahan dalam resep body × kg body kering per m² setara. Hanya bahan berkelompok BODY yang mendapat angka ini; bahan lain nol di jalur input.

| Produk | Kg body per m² | Tanah liat | Feldspar | Pasir silika dan frit |
|---|---|---|---|---|
| ubin keramik | 18 | 0,62 → 11,16 | 0,24 → 4,32 | 0,14 → 2,52 |
| ubin granit porselen | 22 | 0,45 → 9,9 | 0,38 → 8,36 | 0,17 → 3,74 |

Porsi daur ulang (bahan body yang digantikan bahan daur ulang) = reject mentah × porsi reject mentah dikembalikan ke silo + porsi reject sortir didaur ulang: keramik 0,02 × 0,8 + 0,01 = 0,026; granit 0,03 × 0,8 + 0,012 = 0,036. Bahan daur ulang dianggap bernilai sama dengan bahan baru yang dihemat, jadi tidak ada nilai tersendiri.

Pemakaian per m² barang jadi: glasir 0,55 dan 0,35 kg; tinta digital 0,008 dan 0,012 liter; kemasan dan karton 0,694444444444 dan 0,925925925926 (keramik, lalu granit).

Selisih pemakaian: tanah liat 1%, feldspar 0,5%, glasir 1%, kemasan dan karton 0,5%; pasir silika dan tinta nol.
Input: L3.PRD15.KELOMPOK_BAHAN_E3 (teks per bahan; atribut anggota, bagian P), L3.PRD15.KG_BODY_M2, L3.PRD15.PORSI_BODY (mengisi L2.E3.RESEP_MASUK bahan BODY; jangan mengisi L2.E3.RESEP_MASUK), L3.PRD15.GLASIR_M2, L3.PRD15.TINTA_M2, L3.PRD15.KEMASAN_M2 (mengisi L2.E3.RESEP_KELUAR; jangan mengisi L2.E3.RESEP_KELUAR), L3.PRD15.PORSI_DAUR_MENTAH (dengan L3.PRD15.REJECT_MENTAH dan L3.PRD15.REGRIND_RATE mengisi L2.E3.REWORK_PCT; jangan mengisi L2.E3.REWORK_PCT), L2.E3.SELISIH_PAKAI (diisi langsung).
Porsi daur ulang adalah pos rinci L3.PRD15.REWORK_E3.

**K-25 Harga landed bahan E3.**
1. Harga landed per satuan surat jalan = harga pesanan beli + ongkos angkut per satuan − potongan harga lot bersyarat per satuan × porsi lot yang diterima dengan potongan. Angka ini **belum** memperhitungkan susut terima.
2. Harga bahan per satuan **diterima** = harga landed ÷ (1 − susut terima) × (1 + skenario bahan). Bila (1 − susut) nol, harga nol.

Satuan pemakaian, pembelian, dan stok adalah satuan **diterima** sesudah susut terima. Harga tanpa PPN dan tidak diindeks.

| Bahan | Harga pesanan | Ongkos | Potongan × porsi | Susut terima |
|---|---|---|---|---|
| tanah liat | 330 | 60 | – | 3% |
| feldspar | 900 (Jan, Feb), 940 (Mar) | 70 | 40 × 0,5 | 1% |
| pasir silika dan frit | 1.150 | 60 | – | 1% |
| glasir | 9.000 | 200 | 300 × 0,6 | – |
| tinta digital | 180.000 | 0 | – | – |
| kemasan dan karton ubin | 3.400 | 50 | – | – |

Contoh tanah liat: harga landed 390, harga bahan 390 ÷ 0,97 = 402,06.
Input: L3.PRD15.HARGA_PO_E3, L3.PRD15.ONGKOS_E3, L3.PRD15.POTONGAN_E3, L3.PRD15.PORSI_POTONG_E3 (harga landed mengisi L2.E3.HARGA_LOKAL; jangan mengisi L2.E3.HARGA_LOKAL), L3.PRD15.SUSUT_TERIMA_E3 (mengisi L2.E3.REFAKSI_PCT; jangan mengisi L2.E3.REFAKSI_PCT). L2.E3.HARGA_USD kosong (K-17).
Harga landed (butir 1) adalah pos rinci L3.PRD15.HARGA_LANDED_E3.

**K-26 Pembelian bahan E3.** Target stok akhir = pemakaian bahan bulan berikut × hari stok bahan ÷ hari kalender bulan itu. Hari stok: tanah liat 25, feldspar 30, pasir silika 30, glasir 20, tinta digital 30, kemasan 15. Pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol. Pembelian (Rp) = pembelian satuan × harga bahan bulan itu (K-25).
Input: L3.PRD15.HARI_STOK_E3 (mengisi L2.E3.DIO_BAHAN; jangan mengisi L2.E3.DIO_BAHAN).

**K-27 Biaya bahan E3: rata-rata tertimbang bulanan.** Harga rata-rata = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan); nol bila pembaginya nol. Pemakaian Rp = pemakaian × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian Rp. Biaya bahan per produk = pemakaian produk itu × harga rata-rata bahan.
Saldo awal: L2.E3.STOK_UNIT, L2.E3.SALDO_BAHAN.

**K-28 Energi proses E3.** Biaya energi per produk = jumlah atas tahap dan jenis energi dari (m² **masuk** tahap × energi per m² masuk × harga energi) × indeks inflasi × (1 + skenario energi). Energi dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool. Di masukan ini (keramik; granit):
- giling dan spray dryer: gas 0,9 dan 1,1 m³; listrik 1,6 dan 2,2 kWh;
- press: listrik 0,5 dan 0,8;
- glasir dan dekorasi: listrik 0,3 dan 0,3;
- kiln: gas 1,2 dan 1,6; listrik 0,4 dan 0,5;
- harga: gas 4.500 per m³, listrik 1.450 per kWh.

Input: L3.PRD15.GAS_SPRAY, L3.PRD15.LISTRIK_GILING (mengisi L2.E3.ENERGI_UNIT tahap giling), L3.PRD15.GAS_KILN (mengisi L2.E3.ENERGI_UNIT gas tahap kiln), L2.E3.ENERGI_UNIT (listrik press, glasir, dan kiln, diisi langsung), L3.PRD15.HARGA_ENERGI_E3 (mengisi L2.E3.HARGA_ENERGI; jangan mengisi L2.E3.HARGA_ENERGI).

### D.2 Engine sanitasi (E2)

Bahan `m` dan kelompoknya: `slip tanah liat dan kaolin`, `feldspar dan silika sanitasi` (SLIP, kg); `glasir sanitasi` (GLASIR, kg); `cetakan gips` (CETAKAN, buah cetakan); `kemasan sanitasi` (KEMASAN, satuan); `ubin lantai paket proyek` (tanpa kelompok, m²; dibeli dari lini ubin, K-142).

**K-124 Pemakaian bahan E2.** Basis pakai per bahan menentukan dasar pemakaian:
- **Ubin lantai paket proyek** berbasis BAGUS: pemakaian standar = volume produksi (K-123) × resep per unit bagus. Basis ini tidak dikurangi daur ulang dan tidak ikut reject stasiun.
- **Semua bahan lain** basisnya kosong (diperlakukan seperti MASUK): pemakaian standar = input produksi (unit dituang, K-121a) × resep per unit masuk × (1 − porsi daur ulang slip produk itu).

Pemakaian rencana = pemakaian standar × (1 + selisih pemakaian bahan itu). Pemakaian per bahan = jumlah atas produk.

Porsi daur ulang slip (reject mentah digiling ulang menjadi slip): kloset 6%, wastafel 4,5%, paket 6%. Porsi ini mengurangi **semua** bahan berbasis masuk, termasuk cetakan, glasir, dan kemasan, bukan hanya slip. Resep per unit:

| Produk | Slip tanah liat | Feldspar dan silika | Cetakan gips | Glasir | Kemasan | Ubin (per unit bagus) |
|---|---|---|---|---|---|---|
| kloset | 24 × 0,72 = 17,28 | 24 × 0,28 = 6,72 | 1/90 | 1,3 | 1 | – |
| wastafel dan perlengkapan | 10 × 0,72 = 7,2 | 10 × 0,28 = 2,8 | 1/110 | 0,6 | 1 | – |
| paket kloset dan ubin proyek | 17,28 | 6,72 | 1/90 | 1,3 | 1 | 3 m² |

Bahan slip per unit masuk = porsi bahan dalam resep slip × kg slip kering per unit, hanya untuk bahan berkelompok SLIP. Cetakan gips per unit dituang = 1 ÷ umur cetakan dalam jumlah tuang (nol bila umur kosong); biaya cetakan masuk biaya bahan, bukan aset tetap.

Selisih pemakaian: slip tanah liat 1%, glasir 1,5%, ubin lantai 1%; bahan lain nol.
Input: L3.PRD15.KELOMPOK_BAHAN_E2 (teks per bahan; atribut anggota, bagian P), L3.PRD15.BERAT_SLIP, L3.PRD15.PORSI_SLIP (mengisi L2.E2.RESEP bahan SLIP), L3.PRD15.UMUR_TUANG (mengisi L2.E2.RESEP cetakan gips), L3.PRD15.GLASIR_UNIT (mengisi L2.E2.RESEP glasir sanitasi), L3.PRD15.KEMASAN_UNIT_E2 (mengisi L2.E2.RESEP kemasan sanitasi), L2.E2.RESEP (ubin lantai paket proyek, diisi langsung), L2.E2.BASIS_PAKAI (diisi langsung `BAGUS` untuk ubin lantai paket proyek), L3.PRD15.DAUR_SLIP (mengisi L2.E2.REWORK_PCT; jangan mengisi L2.E2.REWORK_PCT), L2.E2.SELISIH_PAKAI. Basis PROSES dan stasiun titik pakai: K-117.
Cetakan per unit dituang adalah pos rinci L3.PRD15.RESEP_CETAKAN.

**K-125 Harga landed bahan E2.**
1. Harga landed per satuan **diterima** = (harga pesanan beli + ongkos angkut per satuan − potongan harga lot bersyarat per satuan × porsi lot yang diterima dengan potongan) ÷ (1 − susut terima). Bila (1 − susut) nol, harga landed nol. Berbeda dengan E3 (K-25), harga landed E2 **sudah** dibagi susut terima.
2. Harga bahan = harga landed × (1 + skenario bahan). Harga tanpa PPN dan tidak diindeks.

| Bahan | Harga pesanan | Ongkos | Potongan × porsi | Susut terima |
|---|---|---|---|---|
| slip tanah liat dan kaolin | 850 (Jan, Feb), 880 (Mar) | 50 | – | 2% |
| feldspar dan silika sanitasi | 1.600 | 80 | – | 1% |
| glasir sanitasi | 15.000 | 250 | 600 × 0,5 | – |
| cetakan gips | 1.500.000 | 0 | – | – |
| kemasan sanitasi | 22.000 | 500 | – | – |
| ubin lantai paket proyek | 49.600 | 0 | – | – |

Contoh slip Januari: (850 + 50) ÷ 0,98 = 918,37. Harga pesanan ubin lantai sama dengan harga transfer neto lini ubin (K-11, K-142).
Input: L3.PRD15.HARGA_PO_E2, L3.PRD15.ONGKOS_E2, L3.PRD15.POTONGAN_E2, L3.PRD15.PORSI_POTONG_E2, L3.PRD15.SUSUT_TERIMA_E2 (hasilnya mengisi L2.E2.HARGA_LOKAL; jangan mengisi L2.E2.HARGA_LOKAL). L2.E2.HARGA_USD kosong (K-117).
Harga landed (butir 1) adalah pos rinci L3.PRD15.HARGA_LANDED_E2.

**K-126 Pembelian bahan E2.** Sama dengan K-26: target stok akhir = pemakaian bulan berikut × hari stok bahan ÷ hari kalender bulan itu; pembelian satuan = pemakaian + target − stok awal, minimal nol; pembelian Rp = pembelian satuan × harga bahan. Hari stok: slip tanah liat 25, feldspar dan silika 30, glasir 20, cetakan gips 30, kemasan 15, ubin lantai 10.
Input: L3.PRD15.HARI_STOK_E2 (mengisi L2.E2.DIO_BAHAN; jangan mengisi L2.E2.DIO_BAHAN).

**K-127 Biaya bahan E2: rata-rata tertimbang bulanan.** Sama dengan K-27.
Saldo awal: L2.E2.STOK_UNIT, L2.E2.SALDO_BAHAN.

**K-128 Energi proses E2.** Biaya energi per produk = jumlah atas stasiun dan jenis energi dari (unit **keluar** stasiun × energi per unit keluar × harga energi) × indeks inflasi × (1 + skenario energi). Perhatikan bedanya dengan E3: dasar energi E2 adalah unit **keluar** stasiun, sedangkan dasar energi E3 adalah m² **masuk** tahap. Di masukan ini (kloset; wastafel; paket):
- listrik slip di slip casting: 2,5; 1,2; 2,5 kWh per unit keluar;
- gas di pengeringan dan rapikan: 1,2; 0,6; 1,2 m³ per unit keluar;
- gas di pembakaran sanitasi: 7,5; 3,5; 7,5 m³ per unit keluar;
- harga: gas 4.500, listrik 1.450.

Input: L3.PRD15.LISTRIK_SLIP, L3.PRD15.GAS_SAN (mengisi L2.E2.ENERGI_UNIT slip casting dan pembakaran), L2.E2.ENERGI_UNIT (gas pengeringan, diisi langsung), L3.PRD15.HARGA_ENERGI_E2 (mengisi L2.E2.HARGA_ENERGI; jangan mengisi L2.E2.HARGA_ENERGI).

---

## E. Upah langsung, overhead pabrik, beban pokok, dan aliran antar-engine

### E.1 Engine ubin (E3)

**K-29 Pool overhead pabrik E3.** Sepuluh pool, **berurutan** menurut nama anggota `g` E3 (bagian P):

| No | Pool | Isi | Basis alokasi ke produk |
|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × porsi biaya bersama E3 | jam orang per produk |
| 2 | Staf pabrik | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama E3 | jam orang per produk |
| 3 | Penyusutan pabrik | (Penyusutan aset tetap + penyusutan aset hak guna) bertujuan PABRIK × porsi biaya bersama E3 | jam mesin per produk |
| 4 | Listrik pabrik | Bagian dasar: 48 juta × indeks inflasi × (1 + skenario energi) | jam mesin per produk |
| 5 | Air dan utilitas | Bagian dasar: 14 juta × indeks inflasi | jam mesin per produk |
| 6 | Pemeliharaan mesin | Bagian dasar: 36 juta × indeks inflasi | jam mesin per produk |
| 7 | Pemeliharaan bangunan | 8 juta × indeks inflasi | luas per produk (keramik 4.000, granit 2.500) |
| 8 | Rumah tangga pabrik | 7 juta × indeks inflasi | jam orang per produk |
| 9 | Mutu dan laboratorium | 14 juta × indeks inflasi | volume produksi per produk (K-23) |
| 10 | Asuransi pabrik | 9 juta × indeks inflasi | jam mesin per produk |

Porsi biaya bersama E3 = 0,6 (K-141). Pool 3 memuat penyusutan lini press dan kiln, kiln sanitasi baru mulai Februari, dan aset hak guna gudang barang jadi mulai Februari (K-61, K-62, K-64). Walaupun kiln sanitasi baru melayani lini sanitasi, 60% penyusutannya masuk pool E3 karena pembagian memakai satu porsi untuk seluruh penyusutan PABRIK. Pool 4 sampai 10 adalah **pool tunai E3**. Jumlahnya (bagian dasar + bagian mengikuti kegiatan, K-29a) ditambah energi proses (K-28) adalah overhead tunai E3 (K-66, K-81, K-92).
Input: L2.E3.POOL_LISTRIK_DASAR, L2.E3.POOL_AIR_DASAR, L2.E3.POOL_PEML_MESIN_DASAR, L2.E3.POOL_PEML_BANG_DASAR, L2.E3.POOL_RT_PABRIK_DASAR, L2.E3.POOL_MUTU_DASAR, L2.E3.POOL_ASURANSI_PABRIK_DASAR, L2.E3.LUAS_PRODUK (diisi langsung). Porsi biaya bersama: K-141.

**K-29a Bagian pool E3 yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 masing-masing punya tarif per jam mesin pada harga Desember 2026: listrik 15.000, air dan utilitas 3.000, pemeliharaan mesin 20.000.
- Bagian mengikuti kegiatan = tarif × jumlah jam mesin semua produk dan semua tahap bulan itu (K-22) × indeks inflasi; untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar dan masuk overhead tunai E3.
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap. Bila jumlah jam mesin nol, bagian ini tidak dibebankan.

Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap E3.** Bagian variabel pool = nilai pool (pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap. Di masukan ini: SDM tidak langsung 20%, listrik pabrik 50%, air dan utilitas 50%, pemeliharaan mesin 40%, mutu dan laboratorium 20%.
Input: L2.E3.POOL_VAR_PCT.

**K-31 Faktor serap dan beban kapasitas menganggur E3 (PSAK 202).** Faktor serap = yang lebih kecil antara 1 dan (utilisasi penentu E3 (K-22) ÷ utilisasi kapasitas normal E3, 0,85). Utilisasi penentu memakai jam tersedia shift dasar, walaupun shift tambahan dibuka.
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap.
- Bagian tetap yang tidak terserap menjadi **beban kapasitas menganggur E3**, langsung di beban pokok bulan itu, tidak masuk biaya produk atau persediaan.
- Bila jumlah basis alokasi suatu pool atas semua produk nol, bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (tidak terjadi di masukan ini).

Di masukan ini faktor serap di bawah 1 hanya di Januari (sekitar 0,90), jadi beban kapasitas menganggur E3 hanya timbul di Januari. Bagian tetap pool 1, 2, dan 3 (SDM dan penyusutan dari lapis umum) ikut terkena faktor serap.
Input: L3.PRD15.KAP_NORMAL_E3 (mengisi L2.E3.KAP_NORMAL; jangan mengisi L2.E3.KAP_NORMAL).

**K-32 Urutan alokasi overhead E3.**
1. Kumpulkan sepuluh pool (K-29; pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30), lalu hitung faktor serap (K-31).
3. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk terhadap jumlah basis semua produk.
4. Tambahkan bagian mengikuti kegiatan per produk (K-29a). Hasilnya adalah **overhead per produk**.

Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool. Kontrol: jumlah overhead semua produk + beban kapasitas menganggur E3 = jumlah nilai sepuluh pool (bagian dasar) + bagian mengikuti kegiatan.

**K-33 Upah langsung E3.**
1. Upah harian dan borongan **engine E3** (pos rinci) = (jam orang di tahap berbasis JAM × tarif jam harian + m² **keluar** tahap berbasis BORONG × tarif borongan tahap itu) × indeks upah × (1 + skenario upah). Basis upah E3: giling BULANAN, press BULANAN, glasir dan dekorasi JAM, kiln BULANAN, sortir BORONG (450 per m² keluar sortir; m² keluar sortir = volume produksi). Angka ini **tidak** memuat biaya shift tambahan (K-22a).
2. Upah langsung per produk E3 = **seluruh** biaya SDM kelompok LANGSUNG lapis umum (K-58: gaji bulanan, upah harian kedua engine termasuk biaya shift E3 dan E2, THR, bonus, BPJS) × porsi biaya bersama E3 (0,6), dialokasikan menurut porsi jam orang produk (semua tahap) terhadap jumlah jam orang kedua produk ubin.

Tidak ada penelusuran langsung per tahap, dan upah langsung tidak terkena faktor serap. Akibatnya 60% upah harian, borongan, dan biaya shift E2 ikut dipikul produk ubin, dan 40% upah harian, borongan, dan biaya shift E3 dipikul produk sanitasi (K-133, K-141). Jumlah jam orang kedua produk ubin wajib tidak nol (tidak dijaga).
Input: L2.E3.BASIS_UPAH, L2.E3.TARIF_BORONG (diisi langsung), L1.9.TARIF_JAM_HARIAN.

**K-34 Biaya produksi dan barang dalam proses E3.** Per produk:
- Biaya produksi = biaya bahan (K-27) + upah langsung (K-33 butir 2) + energi proses (K-28) + overhead per produk (K-32) − kredit ikutan (K-23a). Upah langsung, energi proses, dan overhead per produk bersama-sama disebut **biaya konversi** (dipakai untuk akun TB `BIAYA_DISERAP`, O.2).
- Saldo barang dalam proses akhir (Rp) = biaya produksi bulan itu × hari barang dalam proses ÷ hari kalender bulan itu. Hari barang dalam proses: keramik 1, granit 1,5. Tidak dilacak dalam m².
- Biaya selesai = biaya produksi + saldo barang dalam proses bulan lalu − saldo akhir − varians produksi per produk (K-36, nol).

Input: L2.E3.HARI_WIP (diisi langsung).
Saldo awal: L2.E3.SALDO_WIP.

**K-35 Barang jadi E3: rata-rata tertimbang bulanan.** Per produk:
- Biaya rata-rata per m² = (saldo barang jadi Rp bulan lalu + biaya selesai) ÷ (stok barang jadi bulan lalu + volume produksi); nol bila pembaginya nol.
- Beban pokok produk = volume jual semua kanal (termasuk kanal transfer) × biaya rata-rata per m².
- Saldo barang jadi akhir = saldo bulan lalu + biaya selesai − beban pokok. Afkir nol (K-17).

Saldo awal: L2.E3.SALDO_JADI.

**K-36 Varians produksi E3.** Varians = biaya produksi menurut buku besar − jumlah biaya produksi menurut kartu biaya, hanya di bulan AKTUAL; nol di bulan BP. Varians dibagi ke produk menurut porsi biaya produksi; jumlah biaya produksi kedua produk wajib tidak nol (tidak dijaga).
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR (pembanding aktual; kosong).

**K-37 Beban pokok E3.** Beban pokok E3 = jumlah beban pokok kedua produk (K-35, termasuk bagian yang dijual ke lini sanitasi) + beban kapasitas menganggur E3 (K-31) + beban pokok ikutan kedua ikutan (K-23b) + varians (nol) + afkir dan blok tidak hidup (nol, K-17). Beban pokok di laporan dibentuk di K-142 dan K-143.

### E.2 Engine sanitasi (E2)

**K-129 Pool overhead pabrik E2.** Sepuluh pool dengan urutan dan basis yang sama dengan K-29, memakai angka E2 dan porsi biaya bersama E2 (0,4):

| No | Pool | Isi E2 | Basis |
|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM TIDAK_LANGSUNG × 0,4 | jam orang |
| 2 | Staf pabrik | Biaya SDM STAF_PABRIK × 0,4 | jam orang |
| 3 | Penyusutan pabrik | Penyusutan aset tetap dan aset hak guna PABRIK × 0,4 | jam mesin |
| 4 | Listrik pabrik | 22 juta × indeks inflasi × (1 + skenario energi) | jam mesin |
| 5 | Air dan utilitas | 10 juta × indeks inflasi | jam mesin |
| 6 | Pemeliharaan mesin | 15 juta × indeks inflasi | jam mesin |
| 7 | Pemeliharaan bangunan | 6 juta × indeks inflasi | luas (kloset 1.500, wastafel 900, paket 400) |
| 8 | Rumah tangga pabrik | 5 juta × indeks inflasi | jam orang |
| 9 | Mutu dan laboratorium | 10 juta × indeks inflasi | volume produksi |
| 10 | Asuransi pabrik | 5,5 juta × indeks inflasi | jam mesin |

Pool 1 dan 2 tidak dikapitalisasi (K-117). Pool 4 sampai 10 adalah pool tunai E2; jumlahnya (termasuk bagian mengikuti kegiatan) ditambah energi proses E2 adalah overhead tunai E2.
Input: L2.E2.POOL_LISTRIK_DASAR, L2.E2.POOL_AIR_DASAR, L2.E2.POOL_PEML_MESIN_DASAR, L2.E2.POOL_PEML_BANG_DASAR, L2.E2.POOL_RT_PABRIK_DASAR, L2.E2.POOL_MUTU_DASAR, L2.E2.POOL_ASURANSI_PABRIK_DASAR, L2.E2.LUAS_PRODUK.

**K-129a Bagian pool E2 yang mengikuti kegiatan.** Aturannya sama dengan K-29a, memakai jumlah jam mesin semua produk E2: tarif listrik 9.000, air dan utilitas 2.500, pemeliharaan mesin 8.000 per jam mesin, × indeks inflasi (listrik juga × (1 + skenario energi)).
Input: L2.E2.POOL_LISTRIK_TARIF, L2.E2.POOL_AIR_TARIF, L2.E2.POOL_PEML_MESIN_TARIF.

**K-130 Pemisahan variabel dan tetap E2.** Sama dengan K-30. Porsi variabel: SDM tidak langsung 15%, listrik pabrik 50%, air dan utilitas 50%, pemeliharaan mesin 35%, mutu dan laboratorium 20%.
Input: L2.E2.POOL_VAR_PCT.

**K-131 Faktor serap dan beban kapasitas menganggur E2.** Faktor serap = yang lebih kecil antara 1 dan (utilisasi penentu E2 (K-122) ÷ utilisasi kapasitas normal E2, 0,80). Faktor serap E2 terpisah dari faktor serap E3. Di masukan ini utilisasi penentu E2 selalu di atas 0,80, jadi faktor serap E2 = 1 dan beban kapasitas menganggur E2 nol di ketiga bulan.
Input: L3.PRD15.KAP_NORMAL_E2 (mengisi L2.E2.KAP_NORMAL; jangan mengisi L2.E2.KAP_NORMAL).

**K-132 Urutan alokasi overhead E2.** Sama dengan K-32, memakai basis produk E2 (K-122, K-123).

**K-133 Upah langsung E2.** Biaya SDM kelompok LANGSUNG × porsi biaya bersama E2 (0,4) dibebankan ke produk E2 dalam tiga bagian, tanpa faktor serap:
1. **Upah harian dan borongan E2, ditelusuri langsung.** Upah variabel produk = (jam orang produk di stasiun berbasis JAM × tarif jam harian + unit **keluar** produk di stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Basis upah E2: slip casting BORONG (9.000 per unit keluar slip casting, yaitu unit dituang dikurangi reject tuang), pengeringan dan rapikan JAM, glasir, pembakaran, dan sortir BULANAN. Jumlah atas produk adalah pos rinci "upah harian dan borongan E2". Bagian ini **tidak** memuat biaya shift.
2. **Biaya shift tambahan E2 (K-122a).** Biaya shift stasiun dibagi ke produk menurut porsi jam mesin produk **di stasiun itu** (unit masuk × jam mesin per unit masuk) terhadap jam mesin stasiun itu; nol bila jam mesin stasiun nol.
3. **Sisa** = biaya SDM LANGSUNG × 0,4 − (upah harian dan borongan E2 + biaya shift E2). Sisa dibagi menurut porsi jam orang produk (semua stasiun) terhadap jumlah jam orang semua produk E2.

Upah langsung produk E2 = bagian 1 + bagian 2 + bagian 3; jumlahnya atas produk = biaya SDM LANGSUNG × 0,4. Yang dikurangkan di bagian 3 hanya upah harian, borongan, dan biaya shift **E2**. Upah harian, borongan, dan biaya shift E3 tetap berada di biaya SDM LANGSUNG, sehingga 40% darinya masuk sisa E2. Sebaliknya 60% upah variabel dan shift E2 ikut masuk upah produk ubin (K-33). Jumlah jam orang semua produk E2 wajib tidak nol (tidak dijaga).
Input: L2.E2.BASIS_UPAH, L2.E2.TARIF_BORONG (diisi langsung), L1.9.TARIF_JAM_HARIAN.

**K-134 Biaya produksi dan barang dalam proses E2.** Biaya produksi produk = biaya bahan (K-127, termasuk ubin lantai dari lini ubin pada harga transfer) + upah langsung (K-133) + energi proses (K-128) + overhead per produk (K-132). Tiga komponen terakhir adalah **biaya konversi** E2 (O.2). Tidak ada kredit produk ikutan di E2; penjualan KW (K-115) tidak mengurangi biaya produksi. Saldo barang dalam proses akhir = biaya produksi bulan itu × hari barang dalam proses (kloset 4, wastafel 3, paket 4) ÷ hari kalender bulan itu. Biaya selesai = biaya produksi + saldo bulan lalu − saldo akhir − varians per produk (nol).
Input: L2.E2.HARI_WIP (diisi langsung).
Saldo awal: L2.E2.SALDO_WIP.

**K-135 Barang jadi E2: rata-rata tertimbang bulanan.** Sama dengan K-35: biaya rata-rata per unit = (saldo Rp bulan lalu + biaya selesai) ÷ (stok bulan lalu + volume produksi), nol bila pembaginya nol; beban pokok = volume jual × biaya rata-rata; saldo akhir = saldo bulan lalu + biaya selesai − beban pokok. Afkir nol (K-117).
Saldo awal: L2.E2.SALDO_JADI.

**K-136 Varians produksi E2.** Nol di bulan BP.
Input: L2.E2.COGM_GL, L2.E2.COGM_KARTU, L2.E2.PAKAI_GL (pembanding aktual; kosong).

**K-137 Beban pokok E2.** Beban pokok E2 = jumlah beban pokok ketiga produk (K-135) + beban kapasitas menganggur E2 (K-131, nol) + varians (nol) + afkir dan blok tidak hidup (nol, K-117: cukai, penurunan nilai, garansi, amortisasi pengembangan, royalti, hak pengembalian, usang). Penjualan KW tidak punya beban pokok.

### E.3 Aliran antar-engine dan lingkup

**K-140 Lingkup kanal.** Lapis umum memakai tiga kanal dengan urutan `toko bangunan dan distributor`, `proyek dan pengembang`, `transfer ke lini sanitasi`. Kanal-kanal ini menjadi dasar piutang, cadangan kerugian, hari piutang, porsi kena PPN, komisi lapis umum, pengiriman, listing, dan uang muka pelanggan lapis umum.
- E3 memakai ketiga kanal; E2 memakai dua kanal pertama dengan nama yang sama.
- Angka per kanal yang dibaca lapis umum (pendapatan neto, dasar piutang, dasar PPN, unit terjual untuk pengiriman) = angka E3 kanal itu + angka E2 kanal itu. Kanal transfer hanya berisi angka E3.
- "Unit terjual" untuk pengiriman = volume jual kedua engine, sebelum retur, dijumlah **apa adanya** walaupun satuannya berbeda: m² ubin + buah sanitasi. Contoh Januari kanal toko bangunan: 37.000 m² + 2.600 buah = 39.600 unit × 1.800.

**K-141 Biaya bersama lapis umum.** Biaya berikut dibagi ke kedua engine dengan porsi biaya bersama E3 0,6 dan E2 0,4 (jumlahnya harus 1):
- biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58);
- penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64).

Bagian masing-masing engine:
- LANGSUNG ke upah langsung per produk (E3: K-33 butir 2; E2: K-133);
- TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK ke pool 1, 2, dan 3 (K-29, K-129).

Lapis umum tidak membebankan biaya bersama ini di tempat lain. Bila jumlah kedua porsi bukan 1, sebagian biaya hilang dari laba rugi atau terhitung dua kali, dan cek biaya bersama (memo) tidak nol. Porsi dipakai apa adanya, juga untuk upah variabel dan biaya shift yang sebenarnya milik satu engine (K-33, K-133).
Input: L3.PRD15.PORSI_BERSAMA_E3 (mengisi L2.E3.PORSI_BERSAMA), L3.PRD15.PORSI_BERSAMA_E2 (mengisi L2.E2.PORSI_BERSAMA). Jangan mengisi kedua baris L2 itu.

**K-142 Penjualan internal dan eliminasi.** Seluruh penjualan ubin keramik di kanal `transfer ke lini sanitasi` adalah ubin yang diserahkan ke lini sanitasi untuk paket kloset dan ubin proyek.
- Penjualan internal = jumlah atas kanal dari (pendapatan neto kanal E3 × porsi penjualan internal kanal itu) + jumlah yang sama untuk E2. Di masukan ini = 1 × pendapatan neto E3 kanal transfer; porsi E2 kosong.
- **Pendapatan bersih** = jumlah pendapatan neto semua kanal kedua engine + penjualan ikutan E3 + penjualan KW E2 − penjualan internal.
- **Beban pokok** = beban pokok E3 + beban pokok E2 − penjualan internal. Yang dikurangkan adalah **nilai penjualan** internal (harga transfer neto), bukan biaya produksi ubinnya.
- Dasar piutang dan dasar PPN keluaran kanal transfer sudah nol di engine (K-14).
- **Pembelian bersih** untuk PPN masukan dan utang usaha bahan = pembelian bahan E3 + pembelian bahan E2 − penjualan internal (K-81, K-91).

Sisi pembeli: lini sanitasi mencatat pembelian `ubin lantai paket proyek` pada harga pesanan 49.600 per m² (K-125), sama dengan harga transfer neto. Volume transfer di masukan sama dengan m² ubin yang dibeli lini sanitasi (K-126), sehingga pembelian ubin E2 (Rp) sama persis dengan penjualan internal di ketiga bulan. Kesamaan ini berasal dari isian, bukan dari aturan model: model tidak menautkan keduanya, dan pengurangan di atas dilakukan apa adanya walaupun keduanya berbeda.

Ubin yang dibeli lini sanitasi melewati persediaan bahan E2, biaya produksi paket, barang dalam proses, dan barang jadi E2 pada harga transfer. Selisih harga transfer di atas biaya produksi ubin yang masih melekat di persediaan E2 **tidak** dieliminasi. Komisi lapis umum (K-41) memakai pendapatan neto kanal **sebelum** eliminasi.
Input: L2.E3.PORSI_INTERNAL, L2.E2.PORSI_INTERNAL (K-16, K-114).

**K-143 Penjumlahan ekspor kedua engine ke lapis umum.** Setiap angka yang dibaca lapis umum dari engine adalah jumlah angka E3 dan E2:

| Angka di lapis umum | E3 | E2 |
|---|---|---|
| Pendapatan neto per kanal | K-14 (tiga kanal) | K-114 (dua kanal) |
| Dasar piutang dan dasar PPN per kanal | K-14 (× (1 − porsi internal); transfer nol) | K-114 |
| Unit terjual per kanal (pengiriman) | volume jual E3 (m²) | volume jual E2 (buah) |
| Pendapatan sampingan tunai | penjualan ikutan (K-15) | penjualan KW (K-115) |
| Penjualan internal (K-142) | 100% kanal transfer | nol |
| Beban pokok | K-37 | K-137 |
| Beban penjualan engine (K-44) | beban olah dan jual ikutan (K-15) | nol |
| Overhead tunai (K-66, K-81, K-92) | pool 4–10 termasuk bagian mengikuti kegiatan + energi proses | sama, angka E2 |
| Pembelian (K-81, K-91) | pembelian bahan Rp | pembelian bahan Rp, termasuk ubin lantai dari E3 |
| Persediaan (K-94) | bahan + barang dalam proses + barang jadi + ikutan | bahan + barang dalam proses + barang jadi |
| Upah harian kelompok LANGSUNG (K-52) | upah harian dan borongan E3 (K-33 butir 1) + biaya shift E3 | upah harian dan borongan E2 (K-133 butir 1) + biaya shift E2 |
| Biaya bersama diserap (cek, memo) | 0,6 × (SDM LANGSUNG + TIDAK_LANGSUNG + STAF_PABRIK + penyusutan PABRIK) | 0,4 × jumlah yang sama |
| Kebutuhan operator dan pekerja harian (memo) | operator per tahap; 6 pekerja harian | operator per stasiun; 6 pekerja harian |

Pos ekspor lain (aset dan liabilitas operasi lain, aset tetap engine, beban keuangan engine, investasi, PPh final, koreksi fiskal, kas dibatasi, bunga dikapitalisasi, pelepasan aset engine, pendapatan lain engine) nol di kedua engine.

---

## F. Beban penjualan

**K-40† Pengiriman.** Unit terjual per kanal (K-140: volume jual E3 dalam m² + volume jual E2 dalam buah, dijumlah apa adanya, sebelum retur dan termasuk kanal transfer) × ongkos kirim per unit kanal itu. Di masukan ini kanal transfer tidak punya ongkos kirim. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41† Komisi.** Pendapatan neto kanal kedua engine **sebelum** eliminasi internal (K-14, K-114, K-142) × persen komisi kanal itu. Penjualan ikutan dan produk KW tidak dikenai komisi. Di masukan ini hanya kanal toko bangunan dan distributor yang berkomisi (1,5%). Komisi ini dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Beban penjualan terdiri atas:
- pengiriman (K-40), komisi (K-41), promosi, dan listing;
- biaya SDM kelompok JUAL dan penyusutan aset tetap dan aset hak guna bertujuan JUAL;
- beban kerugian piutang (K-90);
- beban penjualan engine (K-143): beban olah dan jual ikutan E3 (K-15); beban penjualan khusus per kanal kedua engine kosong.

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
- LANGSUNG: operator kedua lini, dipikul kedua engine (K-141);
- TIDAK_LANGSUNG: supervisor dan pekerja tidak langsung pabrik, dipikul kedua engine;
- STAF_PABRIK: staf teknik dan mutu pabrik, dipikul kedua engine;
- JUAL;
- UMUM.

Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-15). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Upah harian kelompok LANGSUNG di lapis umum = jumlah empat angka:
1. upah harian dan borongan engine E3 (K-33 butir 1);
2. biaya shift tambahan E3 (K-22a);
3. upah harian dan borongan engine E2 (K-133 butir 1);
4. biaya shift tambahan E2 (K-122a).

Angka 1 dan 3 masing-masing = (jam orang di tahap atau stasiun berbasis JAM × tarif jam harian + m² atau buah **keluar** tahap atau stasiun berbasis BORONG × tarif borongan) × indeks upah × (1 + skenario upah). Tahap atau stasiun berbasis BULANAN tidak menimbulkan upah harian; operatornya dibayar lewat gaji bulanan LANGSUNG. Pos rinci "upah harian dan borongan" tiap engine tidak memuat biaya shift.

Upah ini masuk biaya SDM LANGSUNG, lalu dibagi ke kedua engine (K-141): E3 lewat K-33 butir 2, E2 lewat K-133.
Input: L2.E3.BASIS_UPAH, L2.E3.TARIF_BORONG, L2.E2.BASIS_UPAH, L2.E2.TARIF_BORONG, L1.9.TARIF_JAM_HARIAN.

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
- LANGSUNG: 60% ke upah langsung produk ubin (K-33 butir 2), 40% ke upah langsung produk sanitasi (K-133);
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
- PABRIK (lini press dan kiln; kiln sanitasi baru mulai Februari): dibagi ke pool 3 E3 (60%) dan pool 3 E2 (40%) (K-141), lalu ke biaya produk (sebagian melekat di persediaan), beban pokok, atau beban kapasitas menganggur;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Nilai kini dihitung dari pembayaran sewa yang diisi. Di masukan ini sewa gudang barang jadi mulai Februari, 45 juta per bulan untuk 24 bulan dengan diskonto 12% setahun, dan sebelum bulan mulai tidak ada pembayaran.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62. Gudang barang jadi bertujuan PABRIK, jadi penyusutannya dibagi ke pool 3 kedua engine (K-141).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (kosong di masukan ini). Cicilan berhenti saat saldo pembuka habis. Cicilan saldo pembuka dan cicilan pembayaran baru dijumlahkan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai kedua engine) bulan itu × hari akrual ÷ hari kalender.

**Overhead tunai engine** = pool 4 sampai 10 (bagian dasar + bagian mengikuti kegiatan) + energi proses, untuk E3 (K-29, K-29a, K-28) dan E2 (K-129, K-129a, K-128).

Yang **tidak** masuk dasar akrual: pembelian bahan, beban olah dan jual ikutan, upah, dan biaya shift. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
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

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar per kanal = pendapatan neto E3 kanal itu × (1 − porsi penjualan internal kanal itu) + pendapatan neto E2 kanal itu (K-14, K-114). Kanal `transfer ke lini sanitasi` berporsi internal 1, jadi dasarnya nol.

PPN keluaran = (jumlah atas kanal dari (dasar × porsi kena PPN kanal itu) + pendapatan sampingan (penjualan ikutan E3, K-15, dan penjualan KW E2, K-115; seluruhnya kena PPN)) × tarif PPN. Di masukan ini ketiga kanal berporsi kena PPN 1. Hasil pelepasan aset tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar terdiri atas:
- pembelian bersih: pembelian bahan E3 (K-26) + pembelian bahan E2 (K-126) − penjualan internal (K-142);
- dasar pembelian non-bahan;
- belanja modal register aset (K-61).

Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai kedua engine (K-66) + pengiriman (K-40) + promosi + listing + beban penjualan engine (beban olah dan jual ikutan, K-44). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, biaya shift, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-15 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = dasar piutang kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Dasar piutang per kanal = pendapatan neto E3 kanal itu × (1 − porsi penjualan internal kanal itu) + pendapatan neto E2 kanal itu (K-14, K-114). Kanal transfer tidak menimbulkan piutang (dasar nol; hari piutang dan persen cadangan kanal itu juga kosong). Piutang termasuk PPN; penjualan ikutan dan produk KW tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = pembelian bersih bulan itu (K-81: pembelian bahan E3 + pembelian bahan E2 − penjualan internal, K-142) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Dasar pembelian non-bahan memuat beban olah dan jual ikutan (K-81). Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi kedua engine (K-27, K-34, K-35, K-127, K-134, K-135) + persediaan ikutan (K-23b) + pita dan pungutan melekat (nol) − cadangan penurunan nilai dan cadangan usang (nol).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-15; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Aset modal kerja = piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (nol, K-17, K-117) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol).

**PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Liabilitas modal kerja = utang usaha bahan (K-91) + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (nol, K-17, K-117). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-142: jumlah pendapatan neto kedua engine + penjualan ikutan dan KW − penjualan internal)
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
  - − kenaikan aset modal kerja (K-95, termasuk persediaan kedua engine dan ikutan, piutang neto, dan biaya dibayar di muka)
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

Setiap pos rincian dihitung per bulan menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Satuan `unit` di `POS-RINCI.csv` berarti m² setara untuk pos E3 dan buah untuk pos E2.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.PRD15.HARGA_SERI | Harga daftar ubin per m² per produk (K-10) = harga dasar seri × (1 + premi seri), sama untuk semua kanal; **sebelum** skenario harga dan **sebelum** potongan program dagang, jadi tidak sama dengan harga transfer neto 49.600. |
| L3.PRD15.REND_SORTIR | Rendemen tahap sortir per produk ubin (K-21) = 1 − grade kedua − afal − regrind − sampel uji; **tidak** memasukkan grade kedua dan afal sebagai keluaran bagus. |
| L3.PRD15.REWORK_E3 | Porsi daur ulang bahan body per produk ubin (K-24) = reject mentah × porsi dikembalikan ke silo + porsi regrind sortir; **tidak** mengurangi glasir, tinta, dan kemasan. |
| L3.PRD15.HARGA_LANDED_E3 | Harga landed per satuan bahan ubin (K-25 butir 1) = harga pesanan + ongkos − potongan × porsi lot dipotong; **sebelum** dibagi (1 − susut terima) dan sebelum skenario bahan, jadi tidak sama dengan harga bahan E3. |
| L3.PRD15.HARGA_LANDED_E2 | Harga landed per satuan bahan sanitasi (K-125 butir 1) = (harga pesanan + ongkos − potongan × porsi lot dipotong) ÷ (1 − susut terima); **sudah** dibagi susut, tetapi **tidak** dikali skenario bahan dan tidak diindeks. |
| L3.PRD15.RESEP_CETAKAN | Cetakan gips per unit dituang (K-124) = 1 ÷ umur cetakan dalam tuang; **sebelum** dikurangi porsi daur ulang slip dan **tidak** dikali selisih pemakaian. |
| L2.E3.PDPT_NETO | Pendapatan neto E3 per produk dan kanal (K-14): kotor − potongan − klaim − retur, **termasuk** kanal transfer ke lini sanitasi; **tidak** dikurangi eliminasi dan tidak termasuk penjualan ikutan. |
| L2.E3.VOL_PROD | Volume produksi ubin grade utama per produk dalam m² (K-23) = jual (semua kanal) + target stok − stok awal, minimal nol; **tidak** termasuk grade kedua, afal, dan m² yang hilang di rendemen. |
| L2.E3.INPUT_UNIT | Input produksi per produk ubin (K-21): m² masuk tahap giling dan spray dryer; **termasuk** m² yang kemudian menjadi ikutan, regrind, sampel, dan susut, dan **tidak** dikali porsi daur ulang atau selisih pemakaian. |
| L2.E3.UTIL_PENENTU | Utilisasi tertinggi di antara lima tahap E3 (K-22), dari jam tersedia shift dasar; **tidak** memakai jam shift tambahan. |
| L2.E3.BIAYA_SHIFT | Biaya shift tambahan per tahap E3 (K-22a) = shift dibuka × biaya per shift × indeks upah; **tidak** termasuk upah harian dan borongan E3. |
| L2.E3.UPAH_VARIABEL | Upah harian dan borongan E3 (K-33 butir 1): jam orang tahap JAM × tarif jam + m² keluar tahap BORONG × 450, × indeks upah; **tidak** termasuk biaya shift tambahan (K-22a) dan tidak termasuk upah harian E2. |
| L2.E3.BELI_RP | Nilai pembelian bahan E3 per bahan (K-26) = satuan dibeli × harga bahan (sesudah dibagi susut terima), tanpa PPN; **tidak** dikurangi penjualan internal (pengurangan itu baru di lapis umum, K-142). |
| L2.E3.ENERGI | Biaya energi proses per produk ubin (K-28), dari m² **masuk** tahap, diindeks inflasi; **tidak** termasuk pool listrik pabrik (pool 4) dan bagian mengikuti kegiatannya. |
| L2.E3.VOL_IKUTAN | M² ikutan terbentuk per ikutan (K-23a) = jumlah atas produk dari m² masuk sortir × porsi ikutan; **tidak** termasuk regrind dan sampel uji, dan tidak sama dengan m² ikutan terjual. |
| L2.E3.KREDIT_IKUTAN | Kredit ikutan per produk ubin (K-23a) = jumlah atas grade kedua dan afal dari m² ikutan produk itu × nilai realisasi neto; **tidak** memakai harga jual penuh dan **tidak** sama dengan pendapatan ikutan. |
| L2.E3.PDPT_IKUTAN | Penjualan ikutan per ikutan (K-15) = m² terjual × harga jual ikutan penuh; **tidak** dikurangi beban olah dan jual (beban itu di beban penjualan). |
| L2.E3.HPP_IKUTAN | Beban pokok ikutan terjual per ikutan (K-23b) = m² terjual × nilai rata-rata tertimbang persediaan ikutan; **tidak** sama dengan kredit ikutan bulan itu. |
| L2.E3.IDLE | Beban kapasitas menganggur E3 (K-31, K-32): bagian tetap pool E3 yang tidak terserap ditambah pool tanpa basis; **tidak** termasuk beban kapasitas menganggur E2. |
| L2.E3.OVH_PRODUK | Overhead per produk ubin (K-32): alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-29a); **tidak** termasuk beban kapasitas menganggur, energi proses, dan upah langsung. |
| L2.E3.UPAH_PRODUK | Upah langsung per produk ubin (K-33 butir 2) = biaya SDM LANGSUNG seluruhnya × 0,6 menurut jam orang, **termasuk** 60% upah harian, borongan, dan biaya shift kedua engine; **tidak** termasuk bagian 40% yang dipikul E2. |
| L2.E3.HPP_UNIT | Biaya rata-rata per m² ubin jadi (K-35), dari saldo barang jadi awal + biaya selesai sesudah perubahan barang dalam proses; **tidak** termasuk beban kapasitas menganggur dan beban pokok ikutan. |
| L2.E3.HPP | Beban pokok per produk ubin (K-35) = volume jual semua kanal × biaya rata-rata per m², **termasuk** m² yang dijual ke lini sanitasi; **tidak** dikurangi eliminasi. |
| L2.E3.IF_PDPT_INTERNAL | Penjualan internal E3 (K-142) = pendapatan neto E3 kanal transfer × 1; **tidak** termasuk penjualan ikutan dan tidak termasuk kanal lain. |
| L2.E3.IF_HPP | Beban pokok E3 yang dikirim ke lapis umum (K-37) = beban pokok produk + beban kapasitas menganggur E3 + beban pokok ikutan; **sebelum** eliminasi penjualan internal. |
| L2.E2.PDPT_NETO | Pendapatan neto E2 per produk dan kanal (K-114): kotor − potongan − klaim − retur; **tidak** termasuk penjualan KW. |
| L2.E2.VOL_PROD | Volume produksi sanitasi jadi per produk dalam buah (K-123); **tidak** termasuk unit reject di stasiun, juga yang dijual sebagai KW. |
| L2.E2.INPUT_STASIUN | Unit masuk per produk dan stasiun E2 (K-121a); **tidak** sama dengan unit keluar stasiun (unit masuk stasiun berikutnya). |
| L2.E2.UTIL_PENENTU | Utilisasi tertinggi di antara lima stasiun E2 (K-122), dari jam tersedia shift dasar; **tidak** memakai jam shift tambahan. |
| L2.E2.BIAYA_SHIFT | Biaya shift tambahan per stasiun E2 (K-122a) = shift dibuka × biaya per shift × indeks upah; **tidak** termasuk upah harian dan borongan E2. |
| L2.E2.SHIFT_PRODUK | Biaya shift E2 yang dibebankan ke produk (K-133 butir 2), menurut porsi jam mesin produk di stasiun yang membuka shift; **tidak** dibagi menurut jam orang dan tidak termasuk biaya shift E3. |
| L2.E2.UPAH_VARIABEL | Upah harian dan borongan E2 (K-133 butir 1, jumlah atas produk): jam orang stasiun JAM × tarif jam + unit keluar slip casting × 9.000, × indeks upah; **tidak** termasuk biaya shift tambahan dan tidak termasuk upah harian E3. |
| L2.E2.UPAH_PRODUK | Upah langsung per produk sanitasi (K-133) = butir 1 + butir 2 + butir 3; jumlahnya = biaya SDM LANGSUNG × 0,4, **termasuk** 40% upah harian, borongan, dan biaya shift E3 lewat butir 3. |
| L2.E2.PAKAI_M | Pemakaian per bahan E2 dalam satuan bahan (K-124) = jumlah atas produk dari (input produksi × resep × (1 − daur ulang slip), atau volume produksi × resep untuk ubin lantai) × (1 + selisih); **tidak** termasuk target stok. |
| L2.E2.BELI_RP | Nilai pembelian bahan E2 per bahan (K-126) = satuan dibeli × harga landed × (1 + skenario bahan), tanpa PPN, **termasuk** ubin lantai yang dibeli dari lini ubin; **tidak** dikurangi penjualan internal. |
| L2.E2.ENERGI | Biaya energi proses per produk sanitasi (K-128), dari unit **keluar** stasiun, diindeks inflasi; **tidak** termasuk pool listrik pabrik E2. |
| L2.E2.PDPT_GRADE2 | Penjualan produk KW per produk (K-115) = (input produksi − volume produksi) × porsi KW × harga bersih KW; **tidak** mengurangi biaya produksi dan **tidak** termasuk penjualan ikutan ubin. |
| L2.E2.OVH_PRODUK | Overhead per produk sanitasi (K-132): alokasi sepuluh pool E2 + bagian mengikuti kegiatan E2; **tidak** termasuk energi proses dan upah langsung. |
| L2.E2.HPP_UNIT | Biaya rata-rata per buah sanitasi jadi (K-135), sesudah perubahan barang dalam proses, **termasuk** ubin lantai pada harga transfer untuk paket; **tidak** termasuk beban kapasitas menganggur. |
| L2.E2.HPP | Beban pokok per produk sanitasi (K-135) = volume jual × biaya rata-rata per buah; **tidak** dikurangi eliminasi. |

### O.2 Isi akun TB laba rugi

Saldo TB akun laba rugi = jumlah arus Januari sampai bulan itu (tidak ada saldo pembuka laba rugi; horizon dalam satu tahun). Tanda mengikuti `KONTRAK.md`: debit positif, kredit negatif. Pendapatan bersaldo kredit, kecuali akun potongan, klaim, dan retur yang bersaldo debit.

TB **tidak** memuat eliminasi penjualan internal: akun penjualan, potongan, dan beban pokok dicatat sebelum eliminasi (K-142), dan akun eliminasi tidak terisi.

Gaji, upah, penyusutan, overhead, dan energi dicatat penuh di akun menurut sifatnya. Bagian yang dibebankan ke produk masuk persediaan, lalu menjadi beban pokok per produk. Akun `BIAYA_DISERAP` adalah pengurang beban yang mencegah biaya itu tercatat dua kali:
- Isi per bulan = jumlah atas semua produk **kedua engine** dari biaya konversi: upah langsung per produk (K-33 butir 2, K-133) + energi proses per produk (K-28, K-128) + overhead per produk (K-32, K-132, termasuk bagian mengikuti kegiatan K-29a, K-129a).
- Tidak termasuk: biaya bahan, kredit ikutan (biaya konversi E3 **tidak** dikurangi kredit itu), perubahan barang dalam proses, dan beban kapasitas menganggur.
- Tanda dan saldo: bersaldo **kredit**, jadi ditulis **negatif**, dan kumulatif sejak Januari. Nilainya mengikuti produksi bulan itu, bukan penjualan. Selisihnya dengan biaya konversi yang sudah sampai ke beban pokok adalah perubahan biaya konversi di persediaan.
- Pemeriksaan: isi per bulan juga sama dengan biaya SDM LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK + penyusutan bertujuan PABRIK + overhead tunai kedua engine (K-66) − beban kapasitas menganggur kedua engine.

Tiga akun masuk daftar akun dengan nilai nol di ketiga bulan: `KAPITALISASI_BIAYA` (pengurang beban untuk biaya SDM pabrik yang dikapitalisasi; porsinya kosong, K-117), serta `K3_HAK_BAHAN` dan `K3_BEBAN_HAK_BAHAN` (uang muka dan beban hak ambil-atau-bayar bahan E3; isiannya kosong, K-17).

Hubungan kontrol TB setiap bulan: jumlah semua akun neraca (aset, liabilitas, ekuitas; saldo laba sudah memuat laba sampai bulan itu) = nol. Jumlah semua akun laba rugi = minus laba bersih kumulatif + saldo akun `IDLE`. `IDLE` satu-satunya akun yang masih mencatat ulang biaya tanpa akun lawan: overhead tetap yang tidak terserap sudah tercatat menurut sifat. Penjualan internal yang tidak dieliminasi tidak mengganggu hubungan ini, karena penjualan dan beban pokok di TB lebih besar dengan jumlah yang sama.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E3 + E2 | pendapatan kotor semua produk dan kanal kedua engine (K-10, K-110), **termasuk** kanal transfer E3 pada harga daftar 62.000 |
| POTONGAN | E3 + E2 | K-11, K-111, termasuk potongan 20% kanal transfer |
| KLAIM, RETUR | E3 + E2 | K-12, K-13, K-112, K-113 |
| PDPT_SAMPINGAN | E3 + E2 | penjualan ikutan ubin (K-15) + penjualan KW sanitasi (K-115) |
| JUAL_KHUSUS | E3 | beban olah dan jual ikutan (K-15) |
| HPP | E3 + E2 | beban pokok per produk (K-35, K-135), sebelum eliminasi |
| HPP_IKUTAN | E3 | beban pokok ikutan (K-23b) |
| IDLE | E3 + E2 | beban kapasitas menganggur E3 (K-31, hanya Januari) + E2 (K-131, nol) |
| AFKIR, VARIANS | E3 + E2 | nol di masukan ini |
| BIAYA_DISERAP | E3 + E2 | pengurang beban, **negatif**: upah langsung + energi proses + overhead per produk kedua engine (K-33, K-28, K-32, K-133, K-128, K-132) |
| KAPITALISASI_BIAYA | E2 | nol (K-117) |
| ENERGI | E3 + E2 | energi proses (K-28, K-128), menurut sifat |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | E3 + E2 | pool 4, 5, 6 kedua engine: bagian dasar + bagian mengikuti kegiatan |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | E3 + E2 | pool 7 sampai 10 kedua engine |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55) |
| UPAH_HARIAN | lapis umum, dari kedua engine | upah harian dan borongan E3 + biaya shift E3 + upah harian dan borongan E2 + biaya shift E2 (K-52) |
| IMBALAN, PROMOSI, LISTING, KIRIM, KOMISI, CKPN_BEBAN, AMORT_PREPAID | lapis umum | K-57, K-42, K-43, K-40, K-41, K-90, K-65 |
| GA_SEWA_KANTOR, GA_PROFESIONAL, GA_ATK | lapis umum | tiga pos beban umum tunai yang diisi (K-45); 11 akun GA lain nol |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-70, K-71, K-64, K-100 |
| LABA_JUAL_ASET, LAIN_LAIN | lapis umum | K-63 (Maret, rugi), K-100 (Februari) |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 (tangguhan nol) |
| JASA_MANAJEMEN, PROVISI_BEBAN, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | lapis umum | nol di masukan ini |
| akun blok tidak hidup (K18_*, K20_*, K3_*, BEBAN_NRV) | E3, E2 | nol (K-17, K-117) |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos analisis berikut adalah memo, rasio, cek, atau penjumlah ulang. Pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo di kedua engine:**
- Kapasitas input per bulan, dengan dan tanpa shift tambahan; jam orang tersedia, dengan dan tanpa shift tambahan; kebutuhan operator per tahap atau stasiun = operator per lini × lini × (shift dasar + shift tambahan dibuka); tahap atau stasiun penentu.
- M² atau unit keluar tahap; susut tak terpakai per tahap dan ikutan per tahap (E3).
- Harga neto per unit, laba kotor per unit, dan margin per produk; bagian variabel beban pokok, upah variabel per produk E3, dan overhead variabel per produk. Bagian variabel beban pokok membagi dengan volume produksi (tidak dijaga).
- Selisih tarif borongan per produk (nol).
- Cek: kapasitas input, kapasitas jam mesin, jam orang, rendemen, neraca massa per tahap dan sepanjang rantai (E3), kredit ikutan, mutasi bahan, barang jadi, ikutan, pita, cukai, cadangan, garansi, alokasi habis, dan upah utuh (E2). Cek neraca massa hanya bermakna di bulan aktual. Cek kapasitas input tidak nol di tahap yang membuka shift tambahan (press Februari, sortir sanitasi Februari dan Maret); ini tidak memengaruhi laporan.

**Memo di lapis khusus:**
- Per produk dan engine: harga jual bersih, biaya per unit jadi, margin per unit, biaya bahan per unit jadi, rendemen kumulatif (volume produksi ÷ input produksi), energi, upah, dan overhead per unit jadi, volume jual, utilisasi penentu. Rasio dibagi volume produksi atau input produksi dan bernilai nol bila pembaginya nol.
- Overhead tetap terserap per unit (jumlah bagian tetap terserap semua pool ÷ jumlah volume produksi; nol bila volume nol) dan biaya tunai per unit terjual ((beban pokok produk − pool penyusutan engine) ÷ volume jual; nol bila volume jual nol).
- Faktor muat kiln ubin dan kiln sanitasi (= utilisasi tahap kiln dan stasiun pembakaran).
- Cek mutasi barang jadi, cek pemindahan biaya ke barang jadi, dan cek alokasi overhead per engine.
- Peta FSLI lapis khusus (pendapatan, bahan, upah langsung, overhead dan energi, beban kapasitas menganggur, persediaan, penjualan ikutan dan KW, cetakan, persediaan ikutan). Peta ini hanya penjumlah ulang, bukan pos laporan, dan baris yang menjumlah dua engine tidak menjanjikan angka gabungan.

Input lapis khusus yang hanya dipakai memo: L3.PRD15.KETUKAN_JAM, L3.PRD15.KEPING_KETUKAN, L3.PRD15.M2_KEPING, L3.PRD15.KAP_KILN, L3.PRD15.TUANG_CETAKAN_HARI, L3.PRD15.CETAKAN_AKTIF, L3.PRD15.KAP_KILN_E2 (K-20, K-120).

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai:
- E3: susut terukur per tahap, pemakaian bahan menurut buku besar, biaya produksi menurut buku besar dan kartu biaya.
- E2: pemakaian bahan menurut buku besar, biaya produksi menurut buku besar dan kartu biaya, pemakaian provisi garansi menurut buku besar.
- Lapis khusus: stok fisik bahan kedua engine; m² masuk, baik, reject, dan susut ubin aktual; unit dituang, baik, reject, dan susut sanitasi aktual; gas menurut tagihan; kelompok akun GL overhead per engine; volume terjual menurut faktur (kedua engine).

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E3.SUSUT_UKUR, L2.E3.PAKAI_GL, L2.E2.PAKAI_GL, L2.E2.GARANSI_PAKAI_GL, L3.PRD15.STOK_FISIK_E3, L3.PRD15.STOK_FISIK_E2, L3.PRD15.M2_MASUK_AKT, L3.PRD15.M2_BAIK_AKT, L3.PRD15.M2_REJECT_AKT, L3.PRD15.M2_SUSUT_AKT, L3.PRD15.UNIT_MASUK_AKT, L3.PRD15.UNIT_BAIK_AKT, L3.PRD15.UNIT_REJECT_AKT, L3.PRD15.UNIT_SUSUT_AKT, L3.PRD15.GAS_TAGIHAN_AKT, L3.PRD15.KELOMPOK_GL, L3.PRD15.VOL_JUAL_AKT_E3, L3.PRD15.VOL_JUAL_AKT_E2.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E3` dan `E2` mengisi dimensi engine itu; isinya menggantikan daftar di catatan baris DIMENSI lapis khusus. Anggota `paket kloset dan ubin proyek`, `ubin lantai paket proyek`, dan kanal `transfer ke lini sanitasi` tidak ada di catatan registry; mereka ditambahkan masukan.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 dan E3 | `toko bangunan dan distributor`, `proyek dan pengembang`, `transfer ke lini sanitasi` (urutan ini) | K-140, K-142 |
| kanal `c` | E2 | `toko bangunan dan distributor`, `proyek dan pengembang` (nama sama dengan L1) | K-140 |
| produk `p` | E3 | `ubin keramik`, `ubin granit porselen` | K-10 |
| tahap `s` | E3 | `giling dan spray dryer`, `press`, `glasir dan dekorasi`, `kiln`, `sortir` (**berurutan** hulu ke hilir); atribut basis upah `BULANAN`, `BULANAN`, `JAM`, `BULANAN`, `BORONG` | K-20, K-21, K-33 |
| bahan `m` | E3 | `tanah liat`, `feldspar`, `pasir silika dan frit` (atribut kelompok `BODY`), `glasir`, `tinta digital` (`GLASIR`), `kemasan dan karton ubin` (`KEMASAN`) | K-24 sampai K-27 |
| energi `j` | E3 | `gas`, `listrik` | K-28 |
| ikutan `b` | E3 | `ubin grade kedua`, `afal dan pecahan` | K-15, K-23a, K-23b |
| pool `g` | E3 | `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan laboratorium`, `asuransi pabrik` | sepuluh pool K-29, **berurutan** |
| produk `p` | E2 | `kloset`, `wastafel dan perlengkapan`, `paket kloset dan ubin proyek` | K-110 |
| stasiun `s` | E2 | `slip casting`, `pengeringan dan rapikan`, `glasir sanitasi`, `pembakaran sanitasi`, `sortir sanitasi` (**berurutan**); atribut basis upah `BORONG`, `JAM`, `BULANAN`, `BULANAN`, `BULANAN` | K-120, K-121a, K-133 |
| bahan `m` | E2 | `slip tanah liat dan kaolin`, `feldspar dan silika sanitasi` (atribut kelompok `SLIP`), `glasir sanitasi` (`GLASIR`), `cetakan gips` (`CETAKAN`), `kemasan sanitasi` (`KEMASAN`), `ubin lantai paket proyek` (tanpa atribut) | K-124 sampai K-127 |
| energi `j` | E2 | `gas`, `listrik` | K-128 |
| pool `g` | E2 | sepuluh nama yang sama dengan pool E3, urutan sama | K-129, **berurutan** |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `lini press dan kiln`, `kiln sanitasi baru` (atribut `L1.11.TUJUAN=PABRIK`), `truk pengiriman` (`JUAL`), `peralatan kantor` (`UMUM`) | K-60 sampai K-63 |
| sewa `l` | L1 | `gudang barang jadi sewaan`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E3.STASIUN, L2.E3.PRODUK, L2.E3.KANAL, L2.E3.BAHAN, L2.E3.JENIS_ENERGI, L2.E3.IKUTAN, L2.E3.POOL, L2.E3.KEMASAN, L2.E2.STASIUN, L2.E2.PRODUK, L2.E2.KANAL, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL (diisi lewat `anggota.csv` lingkup engine); L3.PRD15.PRODUK_E3, L3.PRD15.STASIUN_E3, L3.PRD15.BAHAN_E3, L3.PRD15.KANAL_E3, L3.PRD15.ENERGI_E3, L3.PRD15.IKUTAN_E3, L3.PRD15.PRODUK_E2, L3.PRD15.STASIUN_E2, L3.PRD15.BAHAN_E2, L3.PRD15.KANAL_E2, L3.PRD15.ENERGI_E2 (catatannya diganti `anggota.csv`). Dimensi kemasan beredar `q` E3 tidak punya anggota (K-17).
Input (daftar anggota lapis umum): L1.1.PERIODE (dari `periode.csv`), L1.9.KELOMPOK, L1.10.TUJUAN, L1.10.DEPT, L1.11.ASET, L1.12.SEWA, L1.12.FASILITAS (lewat `anggota.csv` lingkup L1). L1.16.MAP_GL dan L1.18.ENTITAS tidak punya anggota: pemetaan GL hanya untuk bulan aktual, dan tidak ada alokasi antarentitas (K-45).

Hal yang berlaku untuk tabel di atas:
- Basis upah ditulis dua kali dengan nilai sama: sebagai atribut anggota `s` dan sebagai isian L2.E3.BASIS_UPAH dan L2.E2.BASIS_UPAH. Nilai teks ditulis persis `JAM`, `BORONG`, atau `BULANAN`.
- Kelompok bahan ditulis dua kali dengan nilai sama: sebagai atribut anggota `m` dan sebagai isian L3.PRD15.KELOMPOK_BAHAN_E3 dan L3.PRD15.KELOMPOK_BAHAN_E2. Hanya `BODY` (E3) dan `SLIP` (E2) yang dipakai hitungan (K-24, K-124); nilai lain hanya label.
- Basis pakai L2.E2.BASIS_PAKAI diisi teks persis `BAGUS` untuk ubin lantai paket proyek (K-124). Bahan tanpa basis mengikuti input.
- Dimensi `g` dipakai dua engine dengan nama yang sama; porsi variabel, dasar, dan tarif pool diisi per engine, di baris engine masing-masing.
- Bahan, energi, dan tahap kedua engine adalah daftar terpisah walaupun ada nama yang sama (`gas`, `listrik`, `glasir sanitasi` sebagai bahan dan sebagai stasiun). Harga energi diisi per engine.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini tidak ada pembagi dijaga yang bernilai nol pada pos laporan atau pos rinci. Jaga ini berlaku antara lain untuk:
- harga rata-rata bahan, biaya rata-rata per unit barang jadi, dan nilai rata-rata ikutan (K-27, K-35, K-23b, K-127, K-135);
- harga bahan E3 bila (1 − susut terima) nol (K-25) dan harga landed E2 bila (1 − susut terima) nol (K-125);
- cetakan per unit dituang bila umur cetakan kosong (K-124) dan kapasitas tuang per jam bila lini × shift × jam slip casting nol (memo);
- utilisasi tahap atau stasiun bila jam tersedia nol; shift tambahan bila jam per shift nol (K-22a, K-122a);
- alokasi pool dan bagian mengikuti kegiatan bila jumlah basis nol (K-29a, K-32, K-129a, K-132);
- pembagian biaya shift E2 ke produk bila jam mesin stasiun nol (K-133 butir 2);
- rasio memo lapis khusus dan harga neto per unit;
- nilai rata-rata pita, pungutan melekat, dan cadangan (blok kosong, K-17, K-117).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan perhitungan tangan memakainya apa adanya:
- E3: hasil kali rendemen tahap hilir (K-21); utilisasi kapasitas normal E3 (K-31); jumlah jam orang kedua produk ubin (K-33); jumlah biaya produksi (pembagi varians per produk, K-36); volume produksi tiap produk (memo bagian variabel beban pokok).
- E2: hasil kali (1 − reject) stasiun hilir (K-121a); utilisasi kapasitas normal E2 (K-131); jumlah jam orang semua produk E2 (K-133 butir 3); jumlah biaya produksi (K-136); volume produksi tiap produk (memo).
- Lapis umum: hari kalender (dari `periode.csv`); umur aset dan masa sewa (K-62, K-64).
