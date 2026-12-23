# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-04 (pabrik minuman dua lini: susu dan minuman nonsusu)

Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus PRD-04.
- **E3 (lini susu, konversi rendemen):** susu pasteurisasi dan yoghurt, susu UHT dan kental; susu segar dibayar per kg padatan; tahap standardisasi menghasilkan krim terpisah sebagai produk ikutan; shift tambahan di perlakuan panas; seperempat penjualan susu di kanal horeka dan institusi adalah penjualan internal ke lini minuman.
- **E2 (lini minuman nonsusu, resep dan stasiun):** teh dan minuman siap minum, sari buah, air minum dalam kemasan; harga bahan landed; reject per stasiun dan rute produk; batch disetel ulang; shift tambahan di pengisian minuman.

Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03. Kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus kedua engine dan PRD-04, dengan subjudul per engine: E3 memakai nomor K-10 sampai K-37, E2 memakai nomor K-110 sampai K-137, dan aliran antar-engine ada di E.3 (K-140 sampai K-143). Kata "kanal" di lapis umum berarti salah satu dari empat kanal paket (K-140).

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, dan persen ditulis sebagai pecahan. Satuan produk kedua engine adalah **liter** (susu, krim, dan minuman). Bahan memakai satuannya sendiri: liter untuk susu segar dan air proses, kg untuk gula dan konsentrat, lembar atau satuan untuk kemasan, karton, kultur, dan perisa. Jam berarti jam mesin atau jam orang menurut konteks.

Liter, satuan bahan, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara, kecuali shift tambahan yang dibulatkan ke atas (K-22a, K-122a): hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, harga krim, dan tarif jasa adalah harga **tanpa PPN**.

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
- Tidak diindeks (nilai nominal bulan itu): harga jual per liter (K-10, K-110), harga krim (K-15), harga susu per kg padatan dan potongan mutu (K-25), harga bahan susu lain, harga pesanan dan ongkos angkut bahan minuman (K-125), ongkos kirim per liter, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: volume jual kedua engine semua kanal, termasuk bagian internal (K-10, K-110);
- SKEN_HARGA: harga jual daftar kedua engine (K-10, K-110) dan harga krim, baik untuk pendapatan krim maupun nilai realisasi netonya (K-15, K-23a);
- SKEN_BAHAN: harga bahan kedua engine (K-25, K-125);
- SKEN_ENERGI: harga energi proses kedua engine (K-28, K-128) dan pool listrik pabrik kedua engine, bagian dasar dan bagian mengikuti kegiatan (K-29, K-29a, K-129, K-129a);
- SKEN_UPAH: dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya shift tambahan kedua engine (K-51, K-33, K-133, K-22a, K-122a).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD (kedua engine) dikonversi dengan kurs bulan itu; di masukan ini harga USD kosong. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E2.HARGA_USD, L2.E3.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Kanal, volume, dan pendapatan

Paket ini memakai dua engine dalam satu entitas pabrik minuman. Satuan produk kedua engine adalah **liter**.
- **Engine susu (E3)**, konversi rendemen: `susu pasteurisasi dan yoghurt` dan `susu UHT dan kental`, dengan produk ikutan `krim terpisah`. Nomor kebijakannya K-10 sampai K-37.
- **Engine minuman nonsusu (E2)**, produksi berbasis resep dan stasiun: `teh dan minuman siap minum`, `sari buah`, dan `air minum dalam kemasan`. Nomor kebijakannya K-110 sampai K-137.

Kedua engine menjual ke empat kanal yang sama namanya: `ritel modern`, `distributor dan pasar tradisional`, `horeka dan institusi`, `daring`. Lapis umum membaca angka per kanal sebagai jumlah kedua engine (K-140). Seperempat penjualan susu di kanal `horeka dan institusi` adalah penjualan internal ke lini minuman yang dieliminasi (K-142). Biaya SDM pabrik dan penyusutan pabrik lapis umum dibagi 55% ke E3 dan 45% ke E2 (K-141). Aliran antar-engine ada di K-140 sampai K-143.

Dalam bagian engine, "per kanal" berarti per kanal **milik engine itu**. Angka engine untuk pasangan produk dan kanal yang volumenya kosong bernilai nol. Kata "bulan berikut" mengikuti K-03: di Maret dipakai angka Maret sendiri.

### B.1 Engine susu (E3)

**K-10 Volume jual dan pendapatan kotor E3.** Pendapatan diakui pada bulan barang dikirim. Tidak ada pendapatan diterima di muka, konsinyasi, atau kontrak menurut progres. Per produk dan kanal:
- Volume jual = volume isian × (1 + skenario volume).
- Harga setelah skenario = harga daftar × (1 + skenario harga). Harga per liter, tanpa PPN, tidak diindeks, dan sama setiap bulan.
- Pendapatan kotor = volume jual × harga setelah skenario.

Di masukan ini kedua produk susu dijual di keempat kanal (delapan pasangan).
Input: L2.E3.VOL_JUAL, L2.E3.HARGA (diisi langsung di sel engine).

**K-11 Potongan dagang E3.** Potongan = pendapatan kotor × persen program dagang kanal itu. Persennya sama untuk kedua produk di satu kanal: ritel modern 8%, distributor dan pasar tradisional 10%, horeka dan institusi 3%, daring 5%. Potongan mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: L3.PRD04.TRADE_E3 (per kanal; mengisi L2.E3.DISKON_PCT untuk semua produk; jangan mengisi L2.E3.DISKON_PCT).

**K-12 Klaim pelanggan E3.** Klaim = pendapatan kotor (bukan pendapatan setelah potongan) × persen klaim. Di masukan ini hanya kanal ritel modern, 0,5% untuk kedua produk. Klaim mengurangi pendapatan pada bulan penjualan.
Input: L2.E3.KLAIM_PCT.

**K-13 Retur E3.** Retur = (pendapatan kotor − potongan) × persen retur produk dan kanal. Di masukan ini: susu pasteurisasi dan yoghurt di ritel modern 2% dan di distributor 1,5%; susu UHT dan kental di ritel modern 0,5%. Retur mengurangi pendapatan pada bulan penjualan. Barang retur **tidak** kembali ke persediaan, beban pokok tetap dihitung dari volume jual penuh, dan tidak ada biaya penanganan retur.
Input: L3.PRD04.RETUR_E3 (mengisi L2.E3.RETUR_PCT; jangan mengisi L2.E3.RETUR_PCT).

**K-14 Pendapatan neto E3.** Per produk dan kanal = kotor − potongan − klaim − retur. Pendapatan neto per kanal E3 = jumlah atas kedua produk. Angka ini **sebelum** eliminasi, termasuk bagian internal kanal `horeka dan institusi`. Ia dipakai sebagai dasar komisi lapis umum (K-41) dan dasar penjualan internal (K-142). Dasar piutang dan dasar PPN keluaran per kanal E3 = pendapatan neto kanal × (1 − porsi penjualan internal kanal itu). Untuk kanal `horeka dan institusi` porsinya 0,25, jadi dasarnya 75% pendapatan neto kanal itu; kanal lain 100%.

**K-15 Penjualan krim terpisah (produk ikutan).** Krim terbentuk di tahap standardisasi (K-23a) dan dijual dari persediaannya (K-23b).
- Pendapatan krim = liter krim terjual × harga jual krim bulan itu × (1 + skenario harga). Harga krim 26.000 per liter di Januari dan Februari, 27.000 di Maret.
- Pendapatan ini disajikan di pendapatan bersih sebagai "penjualan produk sampingan". Ia dianggap tunai (tanpa piutang) dan dikenai PPN keluaran penuh pada tarif umum, tanpa porsi kena PPN kanal.
- Beban olah dan jual krim = pendapatan krim × 8%. Beban ini masuk beban penjualan (K-44), dasar PPN masukan, dan utang lain-lain, tetapi tidak masuk akrual.

Input: L3.PRD04.HARGA_KRIM (per bulan; mengisi L2.E3.HARGA_IKUTAN), L3.PRD04.BIAYA_KRIM_PCT (mengisi L2.E3.BIAYA_IKUTAN_PCT). Jangan mengisi kedua baris L2 itu.

**K-16 Pendapatan E3 yang dikirim ke lapis umum.** E3 mengirim pendapatan neto per kanal (K-14) dan penjualan krim (K-15). Eliminasi penjualan internal terjadi sekali di lapis umum (K-142).
Input: L2.E3.PORSI_INTERNAL (diisi langsung di sel engine: `horeka dan institusi` 0,25; kanal lain kosong).

**K-17 Blok E3 yang tidak hidup.** Blok berikut netral karena isiannya kosong:
- kontrak menurut progres (pendapatan progres, aset dan liabilitas kontrak);
- royalti dan iuran atas penjualan dengan utangnya;
- cukai, pita, pajak rokok, penundaan dan jaminannya, PPN atas harga jual eceran;
- cadangan penurunan nilai barang jadi (kosong berarti tanpa cadangan);
- kemasan beredar dan jaminannya;
- aset tetap dan provisi yang dikelola engine;
- beban penjualan khusus per kanal E3;
- hak ambil-atau-bayar bahan (uang muka hak, pemakaian, dan hak yang hangus);
- harga bahan dalam USD, proses ulang (rework), dan tarif borongan per produk;
- penanda "tidak melalui tahap": kedua produk susu melewati keempat tahap.

Input: L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN, L2.E3.NILAI_KONTRAK, L2.E3.PCT_SELESAI, L2.E3.BEBAN_ROYALTI, L2.E3.HARI_BAYAR_ROYALTI, L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.CAPEX_ASET_LAIN, L2.E3.DEPLESI_ASET_LAIN, L2.E3.BEBAN_PROVISI, L2.E3.AKRESI_LAIN, L2.E3.REALISASI_PROVISI, L2.E3.BEBAN_JUAL_LAIN, L2.E3.HARGA_USD, L2.E3.REWORK_PCT, L2.E3.TARIF_BORONG_PRODUK, L2.E3.TIDAK_LEWAT (semuanya kosong).
Saldo awal (nol): L2.E3.SALDO_HAK_BAHAN, L2.E3.SALDO_ASET_LAIN, L2.E3.SALDO_PROVISI_LAIN, L2.E3.SALDO_UTANG_ROYALTI, L2.E3.SALDO_ASET_KONTRAK, L2.E3.SALDO_LIAB_KONTRAK, L2.E3.PITA_STOK_UNIT, L2.E3.PITA_SALDO, L2.E3.CUKAI_JADI_SALDO, L2.E3.UTANG_CUKAI, L2.E3.UTANG_PAJAK_ROKOK, L2.E3.CAD_NRV, L2.E3.KEM_PASAR, L2.E3.KEM_MILIK, L2.E3.SALDO_KEMASAN, L2.E3.SALDO_JAMINAN.

### B.2 Engine minuman nonsusu (E2)

**K-110 Volume jual dan pendapatan kotor E2.** Pengakuan sama dengan K-10. Per produk dan kanal: volume jual = volume isian × (1 + skenario volume); pendapatan kotor = volume jual × harga daftar × (1 + skenario harga). Harga per liter, tanpa PPN, tidak diindeks. Di masukan ini teh dan sari buah dijual di keempat kanal; air minum dalam kemasan tidak dijual di kanal daring (volume dan harga kosong).
Input: L2.E2.VOL_JUAL, L2.E2.HARGA (diisi langsung di sel engine).

**K-111 Potongan dagang E2.** Potongan = pendapatan kotor × persen program dagang kanal, sama untuk ketiga produk di satu kanal: ritel modern 9%, distributor dan pasar tradisional 11%, horeka dan institusi 4%, daring 6%.
Input: L3.PRD04.TRADE_E2 (per kanal; mengisi L2.E2.DISKON_PCT; jangan mengisi L2.E2.DISKON_PCT).

**K-112 Klaim pelanggan E2.** Klaim = pendapatan kotor × persen klaim. Di masukan ini hanya kanal ritel modern, 0,4% untuk ketiga produk.
Input: L2.E2.KLAIM_PCT.

**K-113 Retur E2.** Retur = (pendapatan kotor − potongan) × persen retur. Di masukan ini: teh di ritel modern 0,8%; sari buah di ritel modern 1,2% dan di distributor 1%. Barang retur tidak kembali ke persediaan, dan tidak ada biaya penanganan retur.
Input: L3.PRD04.RETUR_E2 (mengisi L2.E2.RETUR_PCT; jangan mengisi L2.E2.RETUR_PCT).

**K-114 Pendapatan neto E2.** Per produk dan kanal = kotor − potongan − klaim − retur. Pendapatan neto per kanal E2 = jumlah atas ketiga produk. E2 tidak menjual ke engine lain: porsi penjualan internal E2 kosong, jadi dasar piutang dan dasar PPN keluaran per kanal E2 = pendapatan neto kanal itu.
Input: L2.E2.PORSI_INTERNAL (kosong).

**K-115 Produk KW (tidak hidup).** Rumus blok ini: penjualan produk KW = (input produksi − volume produksi) × porsi reject terjual × harga bersih KW. Porsi dan harganya kosong, jadi nol.
Input: L2.E2.GRADE2_PCT, L2.E2.NRV_GRADE2 (kosong).

**K-116 Pendapatan E2 yang dikirim ke lapis umum.** E2 mengirim pendapatan neto per kanal (K-114). Tidak ada pendapatan sampingan E2.

**K-117 Blok E2 yang tidak hidup.** Semua input blok berikut kosong, sehingga blok netral:
- liabilitas rabat dan retur terutang dengan tagihan brutonya, serta aset hak pengembalian barang;
- garansi produk dan provisinya;
- royalti dan utangnya; PPnBM dengan utang dan piutangnya;
- cukai, pita, pajak rokok, penundaan dan jaminannya; PPN atas harga jual eceran;
- cadangan penurunan nilai barang jadi dan cadangan usang bahan dan barang jadi;
- kapitalisasi biaya pengembangan dari pool SDM pabrik. Porsi kapitalisasi kosong, jadi pool 1 dan 2 E2 seluruhnya tetap di overhead (K-129);
- basis pakai bahan dan stasiun titik pakai (K-124: kosong berarti semua bahan mengikuti input), tarif borongan per produk, harga bahan dalam USD;
- beban penjualan khusus per kanal E2.

Penghapusan barang jadi **dipakai** di E2 (K-123, K-135), bukan blok netral.
Input: L2.E2.HARI_LIAB_DISKON, L2.E2.HARI_LIAB_RETUR, L2.E2.HAK_KEMBALI_PCT, L2.E2.GARANSI_PCT, L2.E2.GARANSI_UNIT, L2.E2.GARANSI_PAKAI_PCT, L2.E2.ROYALTI_PCT, L2.E2.ROYALTI_MIN, L2.E2.HARI_BAYAR_ROYALTI, L2.E2.PPNBM_TARIF, L2.E2.HARI_SETOR_PPNBM, L2.E2.PUNGUT_TARIF, L2.E2.PUNGUT_PAJAK_PCT, L2.E2.PUNGUT_PORSI_KELUAR, L2.E2.PUNGUT_RUSAK_PCT, L2.E2.PUNGUT_DIO_PITA, L2.E2.PUNGUT_TUNDA_PCT, L2.E2.PUNGUT_HARI_TUNDA, L2.E2.PUNGUT_JAMINAN_PCT, L2.E2.PUNGUT_REFUND_PCT, L2.E2.PPN_HT_HJE, L2.E2.PPN_HT_TARIF, L2.E2.CAD_NRV_UNIT, L2.E2.USANG_BAHAN_PCT, L2.E2.USANG_JADI_PCT, L2.E2.PORSI_KAPITAL, L2.E2.MASA_AMORT_PENGEMBANGAN, L2.E2.SISA_MASA_PENGEMBANGAN_AWAL, L2.E2.BASIS_PAKAI, L2.E2.STASIUN_PROSES, L2.E2.TARIF_BORONG_PRODUK, L2.E2.HARGA_USD, L2.E2.BEBAN_JUAL_LAIN (semuanya kosong).

---

## C. Kapasitas, alur produksi, dan rencana produksi

### C.1 Engine susu (E3): tahap, rendemen, krim, dan rencana produksi

Ada empat tahap berurutan dari hulu ke hilir: `penerimaan dan standardisasi`, `perlakuan panas`, `pengisian`, `pengemasan`. Kedua produk melewati keempat tahap.

**K-20 Jam tersedia E3 (shift dasar).** Jam tersedia per tahap = hari kerja (K-05) × shift per hari × jam efektif per shift × jumlah lini × (1 − persen henti tahap itu). Di masukan ini semua tahap satu lini dan 8 jam per shift:
- penerimaan dan standardisasi: 1 shift, henti 3%;
- perlakuan panas: 2 shift, henti 6%;
- pengisian: 2 shift, henti (waktu henti dan CIP filler) 7%;
- pengemasan: 2 shift, henti 4%.

Kapasitas input per jam, operator per lini, dan jumlah pekerja harian hanya dipakai pembanding kapasitas dan cek jumlah orang (memo, bagian O.3).
Input: L2.E3.LINI, L2.E3.SHIFT, L2.E3.JAM_SHIFT, L2.E3.HENTI_PCT (tiga tahap selain pengisian), L3.PRD04.HENTI_ISI_E3 (mengisi L2.E3.HENTI_PCT tahap pengisian). Memo: L2.E3.KAP_JAM (tiga tahap), L3.PRD04.KAP_ISI_E3 (mengisi L2.E3.KAP_JAM tahap pengisian), L2.E3.ORANG_PER_LINI, L2.E3.HC_HARIAN.

**K-21 Rendemen dan liter masuk tahap.** Rendemen suatu tahap = liter keluar bagus ÷ liter masuk tahap itu. Rendemen per produk:
- penerimaan dan standardisasi: 1 − porsi krim terpisah − susut standardisasi tak terpakai (pasteurisasi 1 − 0,04 − 0,005 = 0,955; UHT 1 − 0,025 − 0,005 = 0,97);
- perlakuan panas: 1 − loss hold-up dan flush (0,99; 0,985);
- pengisian: 1 − reject isi kurang dan kemasan rusak − produk terbuang saat flush ganti produk (1 − 0,01 − 0,006 = 0,984; 1 − 0,008 − 0,01 = 0,982);
- pengemasan: 1 − batch ditahan dan dimusnahkan (0,988; 0,996).

Rendemen yang tidak diisi dianggap 1. Liter keluar tahap = liter masuk × rendemen tahap. Liter keluar tahap terakhir = volume produksi (K-23). Karena itu liter masuk tahap s = volume produksi ÷ hasil kali rendemen semua tahap dari s sampai tahap terakhir (termasuk s). Liter masuk tahap pertama disebut **input produksi** (susu segar masuk lini).

Rendemen **tidak** memuat krim sebagai keluaran bagus: krim adalah angka terpisah (K-23a). Susut tak terpakai per tahap = liter masuk × (1 − rendemen − porsi krim) adalah memo neraca massa.

Contoh susu pasteurisasi: input produksi = volume produksi ÷ (0,955 × 0,99 × 0,984 × 0,988).
Input: L3.PRD04.KRIM_PCT, L3.PRD04.SUSUT_STD, L3.PRD04.LOSS_PANAS, L3.PRD04.LOSS_ISI_E3, L3.PRD04.FLUSH_CIP_E3, L3.PRD04.BATCH_GAGAL_E3 (lewat rendemen tahap mengisi L2.E3.REND_PCT; jangan mengisi L2.E3.REND_PCT).
Rendemen tahap penerimaan dan standardisasi adalah pos rinci L3.PRD04.REND_STD.

**K-22 Jam mesin, jam orang, utilisasi E3.** Jam mesin per tahap = jumlah atas produk dari liter **masuk** tahap × jam mesin per liter masuk. Jam orang dihitung dengan cara yang sama memakai jam orang per liter masuk. Jam mesin dan jam orang **per produk** = jumlah atas keempat tahap.

Utilisasi tahap = jam mesin ÷ jam tersedia **shift dasar** (K-20); nilainya boleh di atas 1, dan tahap dengan jam tersedia nol berutilisasi nol. Utilisasi penentu E3 = utilisasi tertinggi di antara keempat tahap. Di masukan ini tahap penentu adalah perlakuan panas di ketiga bulan: sedikit di atas normal di Januari, di bawah normal 0,90 di Februari, dan di atas 1 di Maret.

Jam mesin per liter masuk: penerimaan dan standardisasi 0,0009 (kedua produk), perlakuan panas 0,0041 dan 0,0039, pengisian 0,0028 dan 0,0022, pengemasan 0,0016 dan 0,0012 (pasteurisasi, lalu UHT).
Input: L2.E3.JAM_MESIN_UNIT (penerimaan dan pengemasan), L3.PRD04.JAM_PANAS (mengisi L2.E3.JAM_MESIN_UNIT perlakuan panas), L3.PRD04.JAM_ISI_E3 (mengisi L2.E3.JAM_MESIN_UNIT pengisian), L3.PRD04.JAM_ORANG_E3 (keempat tahap; mengisi L2.E3.JAM_ORANG_UNIT; jangan mengisi L2.E3.JAM_ORANG_UNIT).

**K-22a Shift tambahan E3.** Tiap tahap boleh punya shift cadangan. Di masukan ini hanya perlakuan panas yang punya satu shift cadangan, dengan biaya 24 juta per shift per bulan.
- Jam mesin per shift = hari kerja × jam per shift × jumlah lini × (1 − persen henti).
- Kekurangan jam = jam mesin dibutuhkan − jam tersedia shift dasar; bila negatif dipakai nol.
- Shift tambahan dibuka = yang lebih kecil antara shift cadangan dan (kekurangan jam ÷ jam mesin per shift, **dibulatkan ke atas** ke bilangan bulat). Bila shift cadangan kosong atau jam per shift nol, tidak ada shift dibuka.
- Biaya shift tambahan tahap = shift dibuka × biaya per shift × indeks upah × (1 + skenario upah). Biaya ini melompat saat shift dibuka dan tidak bergantung pada berapa jam yang kurang.

Di masukan ini satu shift dibuka di perlakuan panas hanya di Maret.

Biaya shift **tidak** termasuk upah harian dan borongan engine E3 (K-33 butir 1, pos rinci). Ia baru ditambahkan pada angka upah harian yang dikirim E3 ke lapis umum (K-52, K-143). Karena itu ia masuk biaya SDM kelompok LANGSUNG dan dasar utang gaji (K-56), tetapi tidak menambah dasar BPJS. Lewat biaya SDM LANGSUNG ia dibagi ke kedua engine menurut porsi biaya bersama (K-141). Shift tambahan **tidak** mengubah utilisasi (K-22) dan faktor serap (K-31). Jam tersedia termasuk shift tambahan hanya dipakai cek kapasitas dan kebutuhan operator (memo).
Input: L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR.

**K-23 Rencana barang jadi E3.** Per produk (liter):
- Target stok akhir = volume jual produk bulan berikut (semua kanal) × hari stok barang jadi ÷ hari kalender **bulan itu**. Hari stok 4 untuk pasteurisasi dan 8 untuk UHT.
- Liter dihapus (kedaluwarsa di gudang) = stok barang jadi **awal** bulan × persen kedaluwarsa (pasteurisasi 1,2%; UHT 0,3%).
- Volume produksi = volume jual + target stok akhir + liter dihapus − stok awal; bila negatif dipakai nol.
- Stok akhir = stok awal + produksi − jual − dihapus.

Input: L2.E3.DIO_JADI (diisi langsung), L3.PRD04.KEDALUWARSA_E3 (mengisi L2.E3.PENGHAPUSAN_PCT; jangan mengisi L2.E3.PENGHAPUSAN_PCT).
Saldo awal: L2.E3.STOK_JADI_UNIT.

**K-23a Krim terbentuk dan kreditnya.** Krim terbentuk = liter masuk tahap penerimaan dan standardisasi × porsi krim produk itu (pasteurisasi 4%, UHT 2,5%). Jumlah krim = jumlah atas kedua produk.
- Nilai realisasi neto per liter krim = harga krim bulan itu × (1 + skenario harga) × (1 − 8%).
- Krim dinilai pada nilai realisasi neto saat terbentuk: nilai masuk persediaan krim = liter terbentuk × nilai realisasi neto.
- Jumlah yang sama **mengurangi** biaya produksi produk asalnya: kredit krim per produk = liter krim dari produk itu × nilai realisasi neto.

Input: L3.PRD04.KRIM_PCT (mengisi L2.E3.KOEF_IKUTAN untuk krim di tahap standardisasi; jangan mengisi L2.E3.KOEF_IKUTAN), L3.PRD04.HARGA_KRIM, L3.PRD04.BIAYA_KRIM_PCT.

**K-23b Persediaan dan penjualan krim.**
- Target stok akhir = krim terbentuk bulan berikut × 5 hari ÷ hari kalender bulan itu.
- Liter terjual = stok awal + terbentuk − target stok akhir; bila negatif, nol. Stok akhir = stok awal + terbentuk − terjual.
- Nilai rata-rata per liter (rata-rata tertimbang bulanan) = (saldo Rp awal + nilai masuk bulan itu) ÷ (stok awal + liter terbentuk); nol bila pembaginya nol.
- Beban pokok krim = liter terjual × nilai rata-rata. Saldo akhir Rp = saldo awal + nilai masuk − beban pokok krim.

Beban pokok krim masuk beban pokok E3 (K-37). Pendapatannya di K-15 memakai harga jual penuh, bukan nilai realisasi neto.
Input: L2.E3.DIO_IKUTAN (diisi langsung, 5).
Saldo awal: L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN.

### C.2 Engine minuman nonsusu (E2): stasiun, rute, reject, dan rencana produksi

Ada tiga stasiun berurutan dari hulu ke hilir: `pencampuran sirup`, `pengisian minuman`, `pengemasan minuman`.

**K-120 Jam tersedia E2 (shift dasar).** Jam tersedia per stasiun = hari kerja × shift per hari × jam efektif per shift × jumlah lini × (1 − persen henti). Di masukan ini 8 jam per shift:
- pencampuran sirup: 1 lini, 1 shift, henti 5%;
- pengisian minuman: 2 lini, 1 shift, henti (waktu henti dan CIP filler) 8%;
- pengemasan minuman: 1 lini, 2 shift, henti 4%.

Kapasitas per jam, operator per lini, dan pekerja harian hanya memo.
Input: L2.E2.LINI, L2.E2.SHIFT, L2.E2.JAM_SHIFT, L2.E2.HENTI_PCT (pencampuran dan pengemasan), L3.PRD04.HENTI_ISI_E2 (mengisi L2.E2.HENTI_PCT pengisian). Memo: L2.E2.KAP_JAM, L2.E2.ORANG_PER_LINI, L2.E2.HC_HARIAN.

**K-121 Rute produk.** Satu daftar stasiun berlaku untuk semua produk. Sel produk dan stasiun bertanda `YA` pada penanda "tidak lewat" berarti produk itu tidak melewati stasiun itu. Di masukan ini air minum dalam kemasan **tidak** melewati pencampuran sirup; teh dan sari buah melewati ketiga stasiun.
Input: L2.E2.TIDAK_LEWAT (diisi langsung; lapis khusus tidak punya baris rute).

**K-121a Alur unit antarstasiun dan reject.** Persen reject stasiun adalah persen dari liter yang **masuk** stasiun itu:
- pencampuran sirup: reject di luar spesifikasi (teh 0,5%, sari buah 0,8%);
- pengisian minuman: reject isi kurang dan kemasan rusak + produk terbuang saat flush (teh 0,8% + 0,4% = 1,2%; sari buah 1% + 0,6% = 1,6%; air minum 0,4% + 0,2% = 0,6%);
- pengemasan minuman: batch ditahan dan dimusnahkan (teh 0,3%, sari buah 0,4%, air minum 0,2%).

Untuk produk p:
1. Faktor hilir stasiun s = hasil kali (1 − reject) atas stasiun **yang dilewati** p, dari s sampai stasiun terakhir. Reject stasiun yang tidak dilewati diabaikan (faktor 1).
2. Liter masuk stasiun = volume produksi (K-123) ÷ faktor hilir stasiun itu, bila p melewati stasiun itu; nol bila tidak. Liter keluar stasiun = liter masuk × (1 − reject).
3. **Input produksi** = volume produksi ÷ faktor hilir stasiun **pertama dalam daftar** (pencampuran sirup), walaupun produk tidak melewatinya. Untuk air minum dalam kemasan nilainya sama dengan liter masuk pengisian minuman.

Input: L3.PRD04.REJECT_CAMPUR_E2, L3.PRD04.LOSS_ISI_E2, L3.PRD04.FLUSH_CIP_E2, L3.PRD04.BATCH_GAGAL_E2 (mengisi L2.E2.REJECT_PCT; jangan mengisi L2.E2.REJECT_PCT).

**K-122 Jam mesin, jam orang, utilisasi E2.** Jam mesin stasiun = jumlah atas produk dari liter **masuk** stasiun × jam mesin per liter masuk. Jam orang sama, memakai jam orang per liter masuk. Utilisasi stasiun = jam mesin ÷ jam tersedia shift dasar (nol bila jam tersedia nol). Utilisasi penentu E2 = utilisasi tertinggi di antara ketiga stasiun. Di masukan ini stasiun penentu adalah pengisian minuman di ketiga bulan, di atas 1 di Februari dan Maret. Jam mesin dan jam orang per produk = jumlah atas semua stasiun.

Jam mesin per liter masuk:
- pencampuran sirup: teh 0,0007, sari buah 0,0009;
- pengisian minuman: teh 0,0011, sari buah 0,0013, air minum 0,0009;
- pengemasan minuman: teh 0,0003, sari buah 0,0004, air minum 0,00025.

Air minum dalam kemasan tidak punya jam di pencampuran sirup.
Input: L2.E2.JAM_MESIN_UNIT (pencampuran dan pengemasan), L3.PRD04.JAM_ISI_E2 (mengisi L2.E2.JAM_MESIN_UNIT pengisian), L3.PRD04.JAM_ORANG_E2 (mengisi L2.E2.JAM_ORANG_UNIT; jangan mengisi L2.E2.JAM_ORANG_UNIT).

**K-122a Shift tambahan E2.** Aturannya sama dengan K-22a. Di masukan ini hanya pengisian minuman yang punya satu shift cadangan, dengan biaya 20 juta per shift per bulan. Satu shift dibuka di Februari dan Maret.

Biaya shift E2 **tidak** termasuk upah harian dan borongan engine E2 (K-133 butir 1). Ia ditambahkan pada angka upah harian yang dikirim E2 ke lapis umum (K-52, K-143), masuk dasar utang gaji, dan tidak menambah dasar BPJS. Pembebanannya ke produk E2 mengikuti K-133 butir 2. Shift tambahan tidak mengubah utilisasi dan faktor serap.
Input: L2.E2.SHIFT_CADANGAN, L2.E2.BIAYA_SHIFT_DASAR.

**K-123 Rencana barang jadi E2.** Sama dengan K-23:
- target stok akhir = volume jual bulan berikut × hari stok barang jadi ÷ hari kalender bulan itu (teh 12, sari buah 15, air minum 7);
- liter dihapus = stok awal × persen kedaluwarsa atau rusak di gudang (teh 0,4%, sari buah 0,8%, air minum 0,1%);
- volume produksi = jual + target + dihapus − stok awal, minimal nol;
- stok akhir = stok awal + produksi − jual − dihapus.

Input: L2.E2.DIO_JADI (diisi langsung), L3.PRD04.KEDALUWARSA_E2 (mengisi L2.E2.PENGHAPUSAN_PCT; jangan mengisi L2.E2.PENGHAPUSAN_PCT).
Saldo awal: L2.E2.STOK_JADI_UNIT.

---

## D. Bahan dan energi

### D.1 Engine susu (E3)

Bahan `m`: `susu segar` (liter), `kultur dan bahan penstabil`, `gula dan perisa susu`, `kemasan primer susu` (lembar kemasan), `karton dan palet susu` (satuan masing-masing).

**K-24 Pemakaian bahan E3.** Per produk dan bahan, dua jalur dijumlahkan:
- bahan yang mengikuti input: input produksi (K-21) × pemakaian per liter masuk × (1 − porsi proses ulang; kosong, jadi × 1);
- bahan yang mengikuti produk jadi: volume produksi × pemakaian per liter barang jadi.

Pemakaian rencana = jumlah kedua jalur × (1 + selisih pemakaian bahan itu). Pemakaian per bahan = jumlah atas produk. Di masukan ini:
- susu segar mengikuti input, 1 liter per liter masuk;
- kultur dan penstabil (0,012 dan 0,002) serta gula dan perisa (0,05 dan 0,03) mengikuti input;
- kemasan primer (4 dan 1 per liter, termasuk kemasan rusak) serta karton dan palet (1/48 dan 1/24 per liter) mengikuti produk jadi;
- selisih pemakaian: susu segar 0,2%, kultur dan gula 1%, kemasan dan karton 0,5%.

Input: L2.E3.RESEP_MASUK (susu segar, diisi langsung), L3.PRD04.KULTUR_E3, L3.PRD04.PERISA_E3 (mengisi L2.E3.RESEP_MASUK bahan masing-masing), L3.PRD04.KEMASAN_E3, L3.PRD04.KARTON_E3 (mengisi L2.E3.RESEP_KELUAR), L3.PRD04.SELISIH_PAKAI_E3 (mengisi L2.E3.SELISIH_PAKAI). Jangan mengisi L2.E3.RESEP_KELUAR dan L2.E3.SELISIH_PAKAI, dan jangan mengisi L2.E3.RESEP_MASUK untuk kultur dan gula.

**K-25 Harga susu segar menurut padatan.** Susu segar dibayar per kg padatan menurut tabel mutu:
1. Kg padatan per liter = (kadar lemak + kadar padatan bukan lemak) × berat jenis = (0,038 + 0,082) × 1,03 = 0,1236.
2. Harga per liter dibayar = harga per kg padatan × kg padatan per liter − potongan mutu per liter (120). Harga per kg padatan 58.000 di Januari dan Februari, 60.000 di Maret.
3. Harga bahan = harga per liter dibayar ÷ (1 − susut timbang terima 0,4%) × (1 + skenario bahan). Bila (1 − susut) nol, harga nol.

Liter pemakaian, pembelian, dan stok adalah liter **diterima** sesudah susut timbang. Bahan lain dibeli dengan harga isian per satuan: kultur 85.000, gula dan perisa 16.000, kemasan primer 550 (Januari dan Februari) dan 580 (Maret), karton dan palet 4.200; tanpa susut. Semua harga tanpa PPN dan tidak diindeks.
Input: L3.PRD04.LEMAK, L3.PRD04.SNF, L3.PRD04.BJ_SUSU, L3.PRD04.HARGA_PADATAN, L3.PRD04.POTONGAN_MUTU (harga per liter mengisi L2.E3.HARGA_LOKAL susu segar), L3.PRD04.SUSUT_TERIMA_E3 (mengisi L2.E3.REFAKSI_PCT susu segar), L2.E3.HARGA_LOKAL (empat bahan lain). Jangan mengisi L2.E3.HARGA_LOKAL susu segar dan L2.E3.REFAKSI_PCT.
Harga per liter dibayar (butir 2) adalah pos rinci L3.PRD04.HARGA_SUSU_LITER.

**K-26 Pembelian bahan E3.** Target stok akhir = pemakaian bahan bulan berikut × hari stok bahan ÷ hari kalender bulan itu. Hari stok: susu segar 2, kultur 30, gula dan perisa 20, kemasan primer 25, karton dan palet 25. Pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol. Pembelian (Rp) = pembelian satuan × harga bahan bulan itu (K-25).
Input: L3.PRD04.HARI_STOK_E3 (mengisi L2.E3.DIO_BAHAN; jangan mengisi L2.E3.DIO_BAHAN).

**K-27 Biaya bahan E3: rata-rata tertimbang bulanan.** Harga rata-rata = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan); nol bila pembaginya nol. Pemakaian Rp = pemakaian × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian Rp. Biaya bahan per produk = pemakaian produk itu × harga rata-rata bahan.
Saldo awal: L2.E3.STOK_UNIT, L2.E3.SALDO_BAHAN.

**K-28 Energi proses E3.** Biaya energi per produk = jumlah atas tahap dan jenis energi dari (liter **masuk** tahap × energi per liter masuk × harga energi) × indeks inflasi × (1 + skenario energi). Energi dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool. Di masukan ini:
- perlakuan panas: uap 0,03 dan 0,05, listrik 0,05 dan 0,07, pendingin 0,06 dan 0,02 per liter masuk (pasteurisasi, lalu UHT);
- pengisian: listrik 0,02 dan 0,03 per liter masuk;
- harga: uap 450, listrik 1.450, pendingin 1.300 per satuan energi.

Input: L3.PRD04.UAP_E3, L3.PRD04.LISTRIK_E3, L3.PRD04.PENDINGIN_E3 (mengisi L2.E3.ENERGI_UNIT tahap perlakuan panas), L2.E3.ENERGI_UNIT (listrik tahap pengisian, diisi langsung), L3.PRD04.HARGA_ENERGI_E3 (mengisi L2.E3.HARGA_ENERGI; jangan mengisi L2.E3.HARGA_ENERGI).

### D.2 Engine minuman nonsusu (E2)

Bahan `m`: `gula dan pemanis` (kg), `konsentrat dan perisa` (kg), `air proses dan bahan curah` (liter), `kemasan primer minuman`, `karton minuman` (satuan masing-masing).

**K-124 Pemakaian bahan E2.** Semua bahan E2 mengikuti input, karena basis pakai bahan kosong (kosong diperlakukan seperti MASUK):
- Pemakaian standar produk dan bahan = input produksi (K-121a) × resep per liter masuk × (1 − porsi batch disetel ulang produk itu).
- Pemakaian rencana = pemakaian standar × (1 + selisih pemakaian bahan itu). Pemakaian per bahan = jumlah atas produk.

Porsi batch disetel ulang (menggantikan bahan baru): teh 1%, sari buah 1,5%, air minum 0,2%. Porsi ini mengurangi **semua** bahan produk itu, termasuk kemasan dan karton. Resep per liter masuk:

| Produk | Gula | Konsentrat | Air proses | Kemasan primer | Karton |
|---|---|---|---|---|---|
| teh dan minuman siap minum | 0,07 | 0,004 | 0,95 | 2 | 1/48 |
| sari buah | 0,09 | 0,03 | 0,9 | 4 | 1/96 |
| air minum dalam kemasan | – | 0,0001 | 1,05 | 2/3 | 1/16 |

Selisih pemakaian: gula 1,5% (gula terbuang karena Brix di atas spesifikasi), kemasan primer 0,6%, karton 0,4%; bahan lain nol.
Input: L3.PRD04.GULA_E2, L3.PRD04.KONSENTRAT_E2, L3.PRD04.AIR_E2, L3.PRD04.KEMASAN_E2, L3.PRD04.KARTON_E2 (mengisi L2.E2.RESEP; jangan mengisi L2.E2.RESEP), L3.PRD04.SETEL_ULANG_E2 (mengisi L2.E2.REWORK_PCT; jangan mengisi L2.E2.REWORK_PCT), L3.PRD04.BRIX_LEBIH_E2 (mengisi L2.E2.SELISIH_PAKAI gula), L2.E2.SELISIH_PAKAI (kemasan dan karton, diisi langsung). Basis pakai dan stasiun titik pakai: K-117.

**K-125 Harga landed bahan E2.**
1. Harga landed per satuan **diterima** = (harga pesanan beli + ongkos angkut per satuan − potongan harga lot bersyarat per satuan × porsi lot yang diterima dengan potongan) ÷ (1 − susut terima). Bila (1 − susut) nol, harga landed nol.
2. Harga bahan = harga landed × (1 + skenario bahan). Harga tanpa PPN dan tidak diindeks.

| Bahan | Harga pesanan | Ongkos | Potongan × porsi | Susut terima |
|---|---|---|---|---|
| gula dan pemanis | 13.500 (Jan, Feb), 14.200 (Mar) | 300 | 400 × 0,5 | 0,5% |
| konsentrat dan perisa | 95.000 | 1.500 | – | 0,2% |
| air proses dan bahan curah | 35 | 0 | – | – |
| kemasan primer minuman | 620 | 15 | 30 × 0,8 | 1% |
| karton minuman | 3.800 | 120 | – | 0,5% |

Contoh gula Januari: (13.500 + 300 − 400 × 0,5) ÷ 0,995 = 13.668,34.
Input: L3.PRD04.HARGA_PO_E2, L3.PRD04.ONGKOS_E2, L3.PRD04.POTONGAN_E2, L3.PRD04.PORSI_POTONG_E2, L3.PRD04.SUSUT_TERIMA_E2 (hasilnya mengisi L2.E2.HARGA_LOKAL; jangan mengisi L2.E2.HARGA_LOKAL). L2.E2.HARGA_USD kosong (K-117).
Harga landed (butir 1) adalah pos rinci L3.PRD04.HARGA_LANDED_E2.

**K-126 Pembelian bahan E2.** Sama dengan K-26: target stok akhir = pemakaian bulan berikut × hari stok bahan ÷ hari kalender bulan itu; pembelian satuan = pemakaian + target − stok awal, minimal nol; pembelian Rp = pembelian satuan × harga bahan. Hari stok: gula 20, konsentrat 30, air proses 1, kemasan primer 25, karton 25.
Input: L3.PRD04.HARI_STOK_E2 (mengisi L2.E2.DIO_BAHAN; jangan mengisi L2.E2.DIO_BAHAN).

**K-127 Biaya bahan E2: rata-rata tertimbang bulanan.** Sama dengan K-27.
Saldo awal: L2.E2.STOK_UNIT, L2.E2.SALDO_BAHAN.

**K-128 Energi proses E2.** Biaya energi per produk = jumlah atas stasiun dan jenis energi dari (liter **keluar** stasiun × energi per liter keluar × harga energi) × indeks inflasi × (1 + skenario energi). Perhatikan bedanya dengan E3: dasar energi E2 adalah liter **keluar** stasiun, sedangkan dasar energi E3 adalah liter **masuk** tahap. Di masukan ini:
- listrik di pengisian minuman: teh 0,03, sari buah 0,035, air minum 0,02 per liter keluar;
- uap di pencampuran sirup: teh 0,02, sari buah 0,04 per liter keluar;
- harga: listrik 1.450, uap 450.

Input: L3.PRD04.LISTRIK_E2, L3.PRD04.UAP_E2 (mengisi L2.E2.ENERGI_UNIT), L3.PRD04.HARGA_ENERGI_E2 (mengisi L2.E2.HARGA_ENERGI). Jangan mengisi kedua baris L2 itu.

---

## E. Upah langsung, overhead pabrik, beban pokok, dan aliran antar-engine

### E.1 Engine susu (E3)

**K-29 Pool overhead pabrik E3.** Sepuluh pool, **berurutan** menurut nama anggota `g` E3 (bagian P):

| No | Pool | Isi | Sifat | Basis alokasi ke produk |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × porsi biaya bersama E3 | SEMI | jam orang per produk |
| 2 | Staf pabrik | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama E3 | TETAP | jam orang per produk |
| 3 | Penyusutan pabrik | (Penyusutan aset tetap + penyusutan aset hak guna) bertujuan PABRIK × porsi biaya bersama E3 | TETAP | jam mesin per produk |
| 4 | Listrik pabrik | Bagian dasar: 16 juta × indeks inflasi × (1 + skenario energi) | SEMI | jam mesin per produk |
| 5 | Air dan utilitas | Bagian dasar: 7 juta × indeks inflasi | SEMI | jam mesin per produk |
| 6 | Pemeliharaan mesin | Bagian dasar: 9 juta × indeks inflasi | SEMI | jam mesin per produk |
| 7 | Pemeliharaan bangunan | 3 juta × indeks inflasi | TETAP | luas per produk (300 dan 500) |
| 8 | Rumah tangga pabrik | 2,5 juta × indeks inflasi | TETAP | jam orang per produk |
| 9 | Mutu dan sanitasi | 9 juta × indeks inflasi | TETAP | volume produksi per produk (K-23) |
| 10 | Asuransi pabrik | 2,5 juta × indeks inflasi | TETAP | jam mesin per produk |

Kolom sifat hanya label; pemisahan variabel dan tetap mengikuti porsi variabel isian (K-30). Porsi biaya bersama E3 = 0,55 (K-141). Pool 3 memuat penyusutan lini proses dan pengisian, mesin pengisi aseptik baru mulai Februari, dan aset hak guna gudang dingin mulai Februari (K-61, K-62, K-64). Pool 4 sampai 10 adalah **pool tunai E3**. Jumlahnya (bagian dasar + bagian mengikuti kegiatan, K-29a) ditambah energi proses (K-28) adalah overhead tunai E3 (K-66, K-81, K-92).
Input: L2.E3.POOL_LISTRIK_DASAR, L2.E3.POOL_AIR_DASAR, L2.E3.POOL_PEML_MESIN_DASAR, L2.E3.POOL_PEML_BANG_DASAR, L2.E3.POOL_RT_PABRIK_DASAR, L2.E3.POOL_MUTU_DASAR, L2.E3.POOL_ASURANSI_PABRIK_DASAR, L2.E3.LUAS_PRODUK (diisi langsung). Porsi biaya bersama: K-141.

**K-29a Bagian pool E3 yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 masing-masing punya tarif per jam mesin pada harga Desember 2026: listrik 30.000, air dan utilitas 9.000, pemeliharaan mesin 12.000.
- Bagian mengikuti kegiatan = tarif × jumlah jam mesin semua produk dan semua tahap bulan itu (K-22) × indeks inflasi; untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar dan masuk overhead tunai E3.
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap. Bila jumlah jam mesin nol, bagian ini tidak dibebankan.

Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap E3.** Bagian variabel pool = nilai pool (pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap. Di masukan ini: SDM tidak langsung 20%, listrik pabrik 60%, air dan utilitas 50%, pemeliharaan mesin 40%, mutu dan sanitasi 30%.
Input: L2.E3.POOL_VAR_PCT.

**K-31 Faktor serap dan beban kapasitas menganggur E3 (PSAK 202).** Faktor serap = yang lebih kecil antara 1 dan (utilisasi penentu E3 (K-22) ÷ utilisasi kapasitas normal E3, 0,90). Utilisasi penentu memakai jam tersedia shift dasar, walaupun shift tambahan dibuka.
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap.
- Bagian tetap yang tidak terserap menjadi **beban kapasitas menganggur E3**, langsung di beban pokok bulan itu, tidak masuk biaya produk atau persediaan.
- Bila jumlah basis alokasi suatu pool atas semua produk nol, bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (tidak terjadi di masukan ini).

Di masukan ini faktor serap di bawah 1 hanya di Februari, jadi beban kapasitas menganggur E3 hanya timbul di Februari.
Input: L3.PRD04.KAP_NORMAL_E3 (mengisi L2.E3.KAP_NORMAL; jangan mengisi L2.E3.KAP_NORMAL).

**K-32 Urutan alokasi overhead E3.**
1. Kumpulkan sepuluh pool (K-29; pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30), lalu hitung faktor serap (K-31).
3. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk terhadap jumlah basis semua produk.
4. Tambahkan bagian mengikuti kegiatan per produk (K-29a). Hasilnya adalah **overhead per produk**.

Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool. Kontrol: jumlah overhead semua produk + beban kapasitas menganggur E3 = jumlah nilai sepuluh pool (bagian dasar) + bagian mengikuti kegiatan.

**K-33 Upah langsung E3.**
1. Upah harian dan borongan **engine E3** (pos rinci) = (jam orang di tahap berbasis JAM × tarif jam harian + liter **keluar** tahap berbasis BORONG × tarif borongan tahap itu) × indeks upah × (1 + skenario upah). Basis upah E3: penerimaan dan standardisasi BULANAN, perlakuan panas BULANAN, pengisian JAM, pengemasan BORONG (140 per liter keluar; liter keluar pengemasan = volume produksi). Angka ini **tidak** memuat biaya shift tambahan (K-22a).
2. Upah langsung per produk E3 = **seluruh** biaya SDM kelompok LANGSUNG lapis umum (K-58: gaji bulanan, upah harian semua engine termasuk biaya shift E3 dan E2, THR, bonus, BPJS) × porsi biaya bersama E3 (0,55), dialokasikan menurut porsi jam orang produk (semua tahap) terhadap jumlah jam orang kedua produk susu.

Tidak ada penelusuran langsung per tahap, dan upah langsung tidak terkena faktor serap. Akibatnya 55% upah harian dan biaya shift E2 ikut dipikul produk susu, dan 45% upah harian dan biaya shift E3 dipikul produk minuman (K-133, K-141). Jumlah jam orang kedua produk susu wajib tidak nol (tidak dijaga).
Input: L2.E3.BASIS_UPAH, L2.E3.TARIF_BORONG (diisi langsung), L1.9.TARIF_JAM_HARIAN.

**K-34 Biaya produksi dan barang dalam proses E3.** Per produk:
- Biaya produksi = biaya bahan (K-27) + upah langsung (K-33 butir 2) + energi proses (K-28) + overhead per produk (K-32) − kredit krim (K-23a). Upah langsung, energi proses, dan overhead per produk bersama-sama disebut **biaya konversi** (dipakai untuk akun TB `BIAYA_DISERAP`, O.2).
- Saldo barang dalam proses akhir (Rp) = biaya produksi bulan itu × hari tahan inkubasi dan pelepasan batch (1 hari untuk kedua produk) ÷ hari kalender bulan itu. Tidak dilacak dalam liter.
- Biaya selesai = biaya produksi + saldo barang dalam proses bulan lalu − saldo akhir − varians produksi per produk (K-36, nol).

Input: L3.PRD04.HARI_INKUBASI_E3 (mengisi L2.E3.HARI_WIP; jangan mengisi L2.E3.HARI_WIP).
Saldo awal: L2.E3.SALDO_WIP.

**K-35 Barang jadi E3: rata-rata tertimbang bulanan.** Per produk:
- Biaya rata-rata per liter = (saldo barang jadi Rp bulan lalu + biaya selesai) ÷ (stok barang jadi bulan lalu + volume produksi); nol bila pembaginya nol.
- Beban pokok produk = volume jual semua kanal (termasuk bagian internal) × biaya rata-rata per liter.
- Afkir (kedaluwarsa) = liter dihapus (K-23) × biaya rata-rata per liter yang sama, dibebankan ke "Beban pokok – afkir dan kedaluwarsa".
- Saldo barang jadi akhir = saldo bulan lalu + biaya selesai − beban pokok − afkir.

Saldo awal: L2.E3.SALDO_JADI.

**K-36 Varians produksi E3.** Varians = biaya produksi menurut buku besar − jumlah biaya produksi menurut kartu biaya, hanya di bulan AKTUAL; nol di bulan BP. Varians dibagi ke produk menurut porsi biaya produksi; jumlah biaya produksi kedua produk wajib tidak nol (tidak dijaga).
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR (pembanding aktual; kosong).

**K-37 Beban pokok E3.** Beban pokok E3 = jumlah beban pokok kedua produk (K-35, termasuk bagian yang dijual internal) + beban kapasitas menganggur E3 (K-31) + afkir (K-35) + beban pokok krim (K-23b) + varians (nol) + blok tidak hidup (nol, K-17). Beban pokok di laporan dibentuk di K-142 dan K-143.

### E.2 Engine minuman nonsusu (E2)

**K-129 Pool overhead pabrik E2.** Sepuluh pool dengan urutan, sifat, dan basis yang sama dengan K-29, memakai angka E2 dan porsi biaya bersama E2 (0,45):

| No | Pool | Isi E2 | Basis |
|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM TIDAK_LANGSUNG × 0,45 | jam orang |
| 2 | Staf pabrik | Biaya SDM STAF_PABRIK × 0,45 | jam orang |
| 3 | Penyusutan pabrik | Penyusutan aset tetap dan aset hak guna PABRIK × 0,45 | jam mesin |
| 4 | Listrik pabrik | 12 juta × indeks inflasi × (1 + skenario energi) | jam mesin |
| 5 | Air dan utilitas | 9 juta × indeks inflasi | jam mesin |
| 6 | Pemeliharaan mesin | 7 juta × indeks inflasi | jam mesin |
| 7 | Pemeliharaan bangunan | 2,5 juta × indeks inflasi | luas (teh 400, sari buah 200, air minum 600) |
| 8 | Rumah tangga pabrik | 2 juta × indeks inflasi | jam orang |
| 9 | Mutu dan sanitasi | 5 juta × indeks inflasi | volume produksi |
| 10 | Asuransi pabrik | 2 juta × indeks inflasi | jam mesin |

Pool 1 dan 2 tidak dikapitalisasi (K-117). Pool 4 sampai 10 adalah pool tunai E2; jumlahnya (termasuk bagian mengikuti kegiatan) ditambah energi proses E2 adalah overhead tunai E2.
Input: L2.E2.POOL_LISTRIK_DASAR, L2.E2.POOL_AIR_DASAR, L2.E2.POOL_PEML_MESIN_DASAR, L2.E2.POOL_PEML_BANG_DASAR, L2.E2.POOL_RT_PABRIK_DASAR, L2.E2.POOL_MUTU_DASAR, L2.E2.POOL_ASURANSI_PABRIK_DASAR, L2.E2.LUAS_PRODUK.

**K-129a Bagian pool E2 yang mengikuti kegiatan.** Aturannya sama dengan K-29a, memakai jumlah jam mesin semua produk E2: tarif listrik 25.000, air dan utilitas 10.000, pemeliharaan mesin 8.000 per jam mesin, × indeks inflasi (listrik juga × (1 + skenario energi)).
Input: L2.E2.POOL_LISTRIK_TARIF, L2.E2.POOL_AIR_TARIF, L2.E2.POOL_PEML_MESIN_TARIF.

**K-130 Pemisahan variabel dan tetap E2.** Sama dengan K-30. Porsi variabel: SDM tidak langsung 15%, listrik pabrik 60%, air dan utilitas 60%, pemeliharaan mesin 40%, mutu dan sanitasi 25%.
Input: L2.E2.POOL_VAR_PCT.

**K-131 Faktor serap dan beban kapasitas menganggur E2.** Faktor serap = yang lebih kecil antara 1 dan (utilisasi penentu E2 (K-122) ÷ utilisasi kapasitas normal E2, 0,80). Faktor serap E2 terpisah dari faktor serap E3. Di masukan ini utilisasi penentu E2 selalu di atas 0,80, jadi faktor serap E2 = 1 dan beban kapasitas menganggur E2 nol di ketiga bulan.
Input: L3.PRD04.KAP_NORMAL_E2 (mengisi L2.E2.KAP_NORMAL; jangan mengisi L2.E2.KAP_NORMAL).

**K-132 Urutan alokasi overhead E2.** Sama dengan K-32, memakai basis produk E2 (K-122, K-123).

**K-133 Upah langsung E2.** Biaya SDM kelompok LANGSUNG × porsi biaya bersama E2 (0,45) dibebankan ke produk E2 dalam tiga bagian, tanpa faktor serap:
1. **Upah harian dan borongan E2, ditelusuri langsung.** Upah variabel produk = (jam orang produk di stasiun berbasis JAM × tarif jam harian + liter **keluar** produk di stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Basis upah E2: pencampuran sirup BULANAN, pengisian minuman JAM, pengemasan minuman BORONG (45 per liter keluar). Jumlah atas produk adalah pos rinci "upah harian dan borongan E2". Bagian ini **tidak** memuat biaya shift.
2. **Biaya shift tambahan E2 (K-122a).** Biaya shift stasiun dibagi ke produk menurut porsi jam mesin produk **di stasiun itu** (liter masuk × jam mesin per liter masuk) terhadap jam mesin stasiun itu; nol bila jam mesin stasiun nol.
3. **Sisa** = biaya SDM LANGSUNG × 0,45 − (upah harian dan borongan E2 + biaya shift E2). Sisa dibagi menurut porsi jam orang produk (semua stasiun) terhadap jumlah jam orang semua produk E2.

Upah langsung produk E2 = bagian 1 + bagian 2 + bagian 3; jumlahnya atas produk = biaya SDM LANGSUNG × 0,45. Yang dikurangkan di bagian 3 hanya upah harian dan biaya shift **E2**. Upah harian dan biaya shift E3 tetap berada di biaya SDM LANGSUNG, sehingga 45% darinya masuk sisa E2. Jumlah jam orang semua produk E2 wajib tidak nol (tidak dijaga).
Input: L2.E2.BASIS_UPAH, L2.E2.TARIF_BORONG (diisi langsung), L1.9.TARIF_JAM_HARIAN.

**K-134 Biaya produksi dan barang dalam proses E2.** Biaya produksi produk = biaya bahan (K-127) + upah langsung (K-133) + energi proses (K-128) + overhead per produk (K-132). Tiga komponen terakhir adalah **biaya konversi** E2 (O.2). Tidak ada kredit produk ikutan di E2. Saldo barang dalam proses akhir = biaya produksi bulan itu × hari barang dalam proses (teh 0,5, sari buah 0,5, air minum 0,25) ÷ hari kalender bulan itu. Biaya selesai = biaya produksi + saldo bulan lalu − saldo akhir − varians per produk (nol).
Input: L2.E2.HARI_WIP (diisi langsung).
Saldo awal: L2.E2.SALDO_WIP.

**K-135 Barang jadi E2: rata-rata tertimbang bulanan.** Sama dengan K-35: biaya rata-rata per liter = (saldo Rp bulan lalu + biaya selesai) ÷ (stok bulan lalu + volume produksi), nol bila pembaginya nol; beban pokok = volume jual × biaya rata-rata; afkir = liter dihapus × biaya rata-rata; saldo akhir = saldo bulan lalu + biaya selesai − beban pokok − afkir.
Saldo awal: L2.E2.SALDO_JADI.

**K-136 Varians produksi E2.** Nol di bulan BP.
Input: L2.E2.COGM_GL, L2.E2.COGM_KARTU, L2.E2.PAKAI_GL (pembanding aktual; kosong).

**K-137 Beban pokok E2.** Beban pokok E2 = jumlah beban pokok ketiga produk (K-135) + beban kapasitas menganggur E2 (K-131, nol) + afkir (K-135) + varians (nol) + blok tidak hidup (nol, K-117: cukai, penurunan nilai, garansi, amortisasi pengembangan, royalti, hak pengembalian, usang).

### E.3 Aliran antar-engine dan lingkup

**K-140 Lingkup kanal.** Lapis umum memakai empat kanal dengan urutan `ritel modern`, `distributor dan pasar tradisional`, `horeka dan institusi`, `daring`. Kanal-kanal ini menjadi dasar piutang, cadangan kerugian, hari piutang, porsi kena PPN, komisi lapis umum, pengiriman, listing, dan uang muka pelanggan lapis umum.
- E3 dan E2 sama-sama memakai keempat kanal dengan nama yang sama.
- Angka per kanal yang dibaca lapis umum (pendapatan neto, dasar piutang, dasar PPN, liter terjual untuk pengiriman) = angka E3 kanal itu + angka E2 kanal itu.
- "Unit terjual" untuk pengiriman = volume jual liter kedua engine, sebelum retur dan termasuk bagian internal E3.

**K-141 Biaya bersama lapis umum.** Biaya berikut dibagi ke kedua engine dengan porsi biaya bersama E3 0,55 dan E2 0,45 (jumlahnya harus 1):
- biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58);
- penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64).

Bagian masing-masing engine:
- LANGSUNG ke upah langsung per produk (E3: K-33 butir 2; E2: K-133);
- TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK ke pool 1, 2, dan 3 (K-29, K-129).

Lapis umum tidak membebankan biaya bersama ini di tempat lain. Bila jumlah kedua porsi bukan 1, sebagian biaya hilang dari laba rugi atau terhitung dua kali, dan cek biaya bersama (memo) tidak nol.
Input: L3.PRD04.PORSI_BERSAMA_E3 (mengisi L2.E3.PORSI_BERSAMA), L3.PRD04.PORSI_BERSAMA_E2 (mengisi L2.E2.PORSI_BERSAMA). Jangan mengisi kedua baris L2 itu.

**K-142 Penjualan internal dan eliminasi.** Seperempat penjualan susu di kanal `horeka dan institusi` adalah susu yang diserahkan ke lini minuman.
- Penjualan internal = jumlah atas kanal dari (pendapatan neto kanal E3 × porsi penjualan internal kanal itu) + jumlah yang sama untuk E2. Di masukan ini = 0,25 × pendapatan neto E3 kanal `horeka dan institusi` (kedua produk susu); porsi E2 kosong.
- **Pendapatan bersih** = jumlah pendapatan neto semua kanal kedua engine + penjualan krim − penjualan internal.
- **Beban pokok** = beban pokok E3 + beban pokok E2 − penjualan internal. Yang dikurangkan adalah **nilai penjualan** internal (harga jual neto), bukan biaya produksinya.
- Dasar piutang dan dasar PPN keluaran kanal `horeka dan institusi` E3 sudah dikalikan 0,75 di engine (K-14).
- **Pembelian bersih** untuk PPN masukan dan utang usaha bahan = pembelian bahan E3 + pembelian bahan E2 − penjualan internal (K-81, K-91).

Lini minuman **tidak** mencatat pembelian susu dari lini susu: tidak ada bahan E2 yang menerima susu, dan pembelian bahan E2 tidak memuat penjualan internal. Pengurangan di beban pokok dan pembelian bersih tetap dilakukan apa adanya menurut aturan di atas, walaupun tidak ada pasangan pembelian internal. Komisi lapis umum (K-41) memakai pendapatan neto kanal **sebelum** eliminasi.
Input: L2.E3.PORSI_INTERNAL, L2.E2.PORSI_INTERNAL (K-16, K-114).

**K-143 Penjumlahan ekspor kedua engine ke lapis umum.** Setiap angka yang dibaca lapis umum dari engine adalah jumlah angka E3 dan E2:

| Angka di lapis umum | E3 | E2 |
|---|---|---|
| Pendapatan neto per kanal | K-14 | K-114 |
| Dasar piutang dan dasar PPN per kanal | K-14 (× (1 − porsi internal)) | K-114 |
| Liter terjual per kanal (pengiriman) | volume jual E3 | volume jual E2 |
| Pendapatan sampingan tunai | penjualan krim (K-15) | nol (K-115) |
| Penjualan internal (K-142) | 25% kanal horeka dan institusi | nol |
| Beban pokok | K-37 | K-137 |
| Beban penjualan engine (K-44) | beban olah dan jual krim (K-15) | nol |
| Overhead tunai (K-66, K-81, K-92) | pool 4–10 termasuk bagian mengikuti kegiatan + energi proses | sama, angka E2 |
| Pembelian (K-81, K-91) | pembelian bahan Rp | pembelian bahan Rp |
| Persediaan (K-94) | bahan + barang dalam proses + barang jadi + krim | bahan + barang dalam proses + barang jadi |
| Upah harian kelompok LANGSUNG (K-52) | upah harian E3 (K-33 butir 1) + biaya shift E3 | upah harian E2 (K-133 butir 1) + biaya shift E2 |
| Biaya bersama diserap (cek, memo) | 0,55 × (SDM LANGSUNG + TIDAK_LANGSUNG + STAF_PABRIK + penyusutan PABRIK) | 0,45 × jumlah yang sama |
| Kebutuhan operator dan pekerja harian (memo) | operator per tahap; 5 pekerja harian | operator per stasiun; 4 pekerja harian |

Pos ekspor lain (aset dan liabilitas operasi lain, aset tetap engine, beban keuangan engine, investasi, PPh final, koreksi fiskal, kas dibatasi, bunga dikapitalisasi, pelepasan aset engine, pendapatan lain engine) nol di kedua engine.

---

## F. Beban penjualan

**K-40† Pengiriman.** Liter terjual per kanal (K-140: volume jual E3 + volume jual E2, sebelum retur dan termasuk bagian internal E3) × ongkos kirim per liter kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41† Komisi.** Pendapatan neto kanal kedua engine **sebelum** eliminasi internal (K-14, K-114, K-142) × persen komisi kanal itu. Penjualan krim tidak dikenai komisi. Komisi ini dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Beban penjualan terdiri atas:
- pengiriman (K-40), komisi (K-41), promosi, dan listing;
- biaya SDM kelompok JUAL dan penyusutan aset tetap dan aset hak guna bertujuan JUAL;
- beban kerugian piutang (K-90);
- beban penjualan engine (K-143): beban olah dan jual krim E3 (K-15); beban penjualan khusus per kanal kedua engine kosong.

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

Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-04). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Upah harian kelompok LANGSUNG di lapis umum = jumlah empat angka:
1. upah harian dan borongan engine E3 (K-33 butir 1);
2. biaya shift tambahan E3 (K-22a);
3. upah harian dan borongan engine E2 (K-133 butir 1);
4. biaya shift tambahan E2 (K-122a).

Angka 1 dan 3 masing-masing = (jam orang di tahap atau stasiun berbasis JAM × tarif jam harian + liter **keluar** tahap atau stasiun berbasis BORONG × tarif borongan) × indeks upah × (1 + skenario upah). Tahap atau stasiun berbasis BULANAN tidak menimbulkan upah harian; operatornya dibayar lewat gaji bulanan LANGSUNG. Pos rinci "upah harian dan borongan" tiap engine tidak memuat biaya shift.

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
- LANGSUNG: 55% ke upah langsung produk susu (K-33 butir 2), 45% ke upah langsung produk minuman (K-133);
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
- PABRIK (lini proses dan pengisian; mesin pengisi aseptik baru mulai Februari): dibagi ke pool 3 E3 (55%) dan pool 3 E2 (45%) (K-141), lalu ke biaya produk (sebagian melekat di persediaan), beban pokok, atau beban kapasitas menganggur;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Nilai kini dihitung dari pembayaran sewa yang diisi. Di masukan ini sewa gudang dingin mulai Februari, 30 juta per bulan untuk 24 bulan, dan sebelum bulan mulai tidak ada pembayaran.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62. Gudang dingin bertujuan PABRIK, jadi penyusutannya dibagi ke pool 3 kedua engine (K-141).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (kosong di masukan ini). Cicilan berhenti saat saldo pembuka habis. Cicilan saldo pembuka dan cicilan pembayaran baru dijumlahkan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai kedua engine) bulan itu × hari akrual ÷ hari kalender.

**Overhead tunai engine** = pool 4 sampai 10 (bagian dasar + bagian mengikuti kegiatan) + energi proses, untuk E3 (K-29, K-29a, K-28) dan E2 (K-129, K-129a, K-128).

Yang **tidak** masuk dasar akrual: pembelian bahan, beban olah dan jual krim, upah, dan biaya shift. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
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

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar per kanal = pendapatan neto E3 kanal itu × (1 − porsi penjualan internal kanal itu) + pendapatan neto E2 kanal itu (K-14, K-114). Kanal `horeka dan institusi` E3 hanya 75% yang menjadi dasar.

PPN keluaran = (jumlah atas kanal dari (dasar × porsi kena PPN kanal itu) + penjualan krim (K-15, seluruhnya kena PPN)) × tarif PPN. Di masukan ini keempat kanal berporsi kena PPN 1. Hasil pelepasan aset tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar terdiri atas:
- pembelian bersih: pembelian bahan E3 (K-26) + pembelian bahan E2 (K-126) − penjualan internal (K-142);
- dasar pembelian non-bahan;
- belanja modal register aset (K-61).

Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai kedua engine (K-66) + pengiriman (K-40) + promosi + listing + beban penjualan engine (beban olah dan jual krim, K-44). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, biaya shift, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-04 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = dasar piutang kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Dasar piutang per kanal = pendapatan neto E3 kanal itu × (1 − porsi penjualan internal kanal itu) + pendapatan neto E2 kanal itu (K-14, K-114). Bagian internal kanal `horeka dan institusi` tidak menimbulkan piutang. Piutang termasuk PPN; penjualan krim tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = pembelian bersih bulan itu (K-81: pembelian bahan E3 + pembelian bahan E2 − penjualan internal, K-142) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Dasar pembelian non-bahan memuat beban olah dan jual krim (K-81). Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi kedua engine (K-27, K-34, K-35, K-127, K-134, K-135) + persediaan krim (K-23b) + pita dan pungutan melekat (nol) − cadangan penurunan nilai dan cadangan usang (nol).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-04; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Aset modal kerja = piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (nol, K-17, K-117) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol).

**PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Liabilitas modal kerja = utang usaha bahan (K-91) + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (nol, K-17, K-117). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-142: jumlah pendapatan neto kedua engine + penjualan krim − penjualan internal)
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
  - − kenaikan aset modal kerja (K-95, termasuk persediaan kedua engine dan krim, piutang neto, dan biaya dibayar di muka)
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

Setiap pos rincian dihitung per bulan menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Satuan `unit` di `POS-RINCI.csv` berarti liter.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.PRD04.HARGA_SUSU_LITER | Harga susu segar per liter dibayar (K-25 butir 2) = harga per kg padatan × kg padatan per liter − potongan mutu; **sebelum** dibagi (1 − susut timbang terima) dan sebelum skenario bahan, jadi tidak sama dengan harga bahan susu segar. |
| L3.PRD04.REND_STD | Rendemen tahap penerimaan dan standardisasi per produk susu (K-21) = 1 − porsi krim − susut standardisasi; **tidak** memasukkan krim sebagai keluaran bagus. |
| L2.E3.PDPT_NETO | Pendapatan neto E3 per produk dan kanal (K-14): kotor − potongan − klaim − retur, termasuk bagian internal kanal horeka dan institusi; **tidak** dikurangi eliminasi dan tidak termasuk penjualan krim. |
| L2.E3.VOL_PROD | Volume produksi susu jadi per produk dalam liter (K-23) = jual + target stok + liter dihapus − stok awal, minimal nol; **tidak** termasuk krim dan liter yang hilang di rendemen. |
| L2.E3.INPUT_UNIT | Input produksi per produk susu (K-21): liter masuk tahap penerimaan dan standardisasi; **termasuk** liter yang kemudian menjadi krim dan susut, dan **tidak** dikalikan selisih pemakaian bahan. |
| L2.E3.UTIL_PENENTU | Utilisasi tertinggi di antara empat tahap E3 (K-22), dari jam tersedia shift dasar; **tidak** memakai jam shift tambahan. |
| L2.E3.BIAYA_SHIFT | Biaya shift tambahan per tahap E3 (K-22a) = shift dibuka × biaya per shift × indeks upah; **tidak** termasuk upah harian dan borongan E3. |
| L2.E3.UPAH_VARIABEL | Upah harian dan borongan E3 (K-33 butir 1): jam orang tahap JAM × tarif jam + liter keluar tahap BORONG × tarif borongan, × indeks upah; **tidak** termasuk biaya shift tambahan (K-22a) dan tidak termasuk upah harian E2. |
| L2.E3.BELI_RP | Nilai pembelian bahan E3 per bahan (K-26) = satuan dibeli × harga bahan, tanpa PPN; **tidak** dikurangi penjualan internal (pengurangan itu baru di lapis umum, K-142). |
| L2.E3.SALDO_BAHAN | Saldo persediaan bahan E3 akhir bulan per bahan, dalam rupiah (K-27); **tidak** termasuk persediaan krim, barang dalam proses, dan barang jadi. |
| L2.E3.ENERGI | Biaya energi proses per produk susu (K-28), dari liter **masuk** tahap, diindeks inflasi; **tidak** termasuk pool listrik pabrik (pool 4) dan bagian mengikuti kegiatannya. |
| L2.E3.KREDIT_IKUTAN | Kredit krim per produk susu (K-23a) = liter krim terbentuk dari produk itu × nilai realisasi neto (harga krim × (1 − 8%)); **tidak** memakai harga jual penuh dan **tidak** sama dengan pendapatan krim. |
| L2.E3.PDPT_IKUTAN | Penjualan krim (K-15) = liter krim terjual × harga jual krim penuh; **tidak** dikurangi beban olah dan jual 8% (beban itu di beban penjualan). |
| L2.E3.HPP_IKUTAN | Beban pokok krim terjual (K-23b) = liter krim terjual × nilai rata-rata tertimbang persediaan krim; **tidak** sama dengan kredit krim bulan itu. |
| L2.E3.IDLE | Beban kapasitas menganggur E3 (K-31, K-32): bagian tetap pool E3 yang tidak terserap ditambah pool tanpa basis; **tidak** termasuk beban kapasitas menganggur E2. |
| L2.E3.OVH_PRODUK | Overhead per produk susu (K-32): alokasi sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan (K-29a); **tidak** termasuk beban kapasitas menganggur, energi proses, dan upah langsung. |
| L2.E3.UPAH_PRODUK | Upah langsung per produk susu (K-33 butir 2) = biaya SDM LANGSUNG seluruhnya × 0,55 menurut jam orang, **termasuk** 55% upah harian dan biaya shift kedua engine; **tidak** termasuk bagian 45% yang dipikul E2. |
| L2.E3.BIAYA_PROD | Biaya produksi per produk susu (K-34) = bahan + upah langsung + energi + overhead − kredit krim; **tidak** termasuk perubahan barang dalam proses dan beban kapasitas menganggur. |
| L2.E3.HPP_UNIT | Biaya rata-rata per liter susu jadi (K-35), dari saldo barang jadi awal + biaya selesai sesudah perubahan barang dalam proses; **tidak** termasuk beban kapasitas menganggur dan beban pokok krim. |
| L2.E3.HPP | Beban pokok per produk susu (K-35) = volume jual semua kanal × biaya rata-rata per liter, **termasuk** bagian yang dijual internal; **tidak** dikurangi eliminasi dan tidak termasuk afkir. |
| L2.E3.IF_PDPT_INTERNAL | Penjualan internal E3 (K-142) = 0,25 × pendapatan neto E3 kanal horeka dan institusi (kedua produk); **tidak** termasuk penjualan krim. |
| L2.E3.IF_HPP | Beban pokok E3 yang dikirim ke lapis umum (K-37) = beban pokok produk + beban kapasitas menganggur E3 + afkir + beban pokok krim; **sebelum** eliminasi penjualan internal. |
| L3.PRD04.HARGA_LANDED_E2 | Harga landed per satuan bahan E2 (K-125 butir 1) = (harga pesanan + ongkos − potongan × porsi lot dipotong) ÷ (1 − susut terima); **tidak** dikali skenario bahan dan tidak diindeks. |
| L2.E2.PDPT_NETO | Pendapatan neto E2 per produk dan kanal (K-114): kotor − potongan − klaim − retur; **tidak** dikurangi penjualan internal (E2 tidak punya). |
| L2.E2.VOL_PROD | Volume produksi minuman jadi per produk dalam liter (K-123); **tidak** termasuk liter reject di stasiun. |
| L2.E2.INPUT_STASIUN | Liter masuk per produk dan stasiun E2 (K-121a), nol untuk air minum dalam kemasan di pencampuran sirup; **tidak** sama dengan liter keluar stasiun. |
| L2.E2.UTIL_PENENTU | Utilisasi tertinggi di antara tiga stasiun E2 (K-122), dari jam tersedia shift dasar; **tidak** memakai jam shift tambahan. |
| L2.E2.BIAYA_SHIFT | Biaya shift tambahan per stasiun E2 (K-122a) = shift dibuka × biaya per shift × indeks upah; **tidak** termasuk upah harian dan borongan E2. |
| L2.E2.SHIFT_PRODUK | Biaya shift E2 yang dibebankan ke produk (K-133 butir 2), menurut porsi jam mesin produk di stasiun yang membuka shift; **tidak** dibagi menurut jam orang dan tidak termasuk biaya shift E3. |
| L2.E2.UPAH_VARIABEL | Upah harian dan borongan E2 (K-133 butir 1, jumlah atas produk): jam orang stasiun JAM × tarif jam + liter keluar stasiun BORONG × 45, × indeks upah; **tidak** termasuk biaya shift tambahan dan tidak termasuk upah harian E3. |
| L2.E2.UPAH_VAR_PRODUK | Upah harian dan borongan E2 per produk (K-133 butir 1); **tidak** termasuk biaya shift (butir 2) dan sisa biaya SDM LANGSUNG (butir 3). |
| L2.E2.UPAH_PRODUK | Upah langsung per produk minuman (K-133) = butir 1 + butir 2 + butir 3; jumlahnya = biaya SDM LANGSUNG × 0,45, **termasuk** 45% upah harian dan biaya shift E3 lewat butir 3. |
| L2.E2.PAKAI_M | Pemakaian per bahan E2 dalam satuan bahan (K-124) = jumlah atas produk dari input produksi × resep × (1 − setel ulang) × (1 + selisih); **tidak** termasuk target stok. |
| L2.E2.BELI_RP | Nilai pembelian bahan E2 per bahan (K-126) = satuan dibeli × harga landed × (1 + skenario bahan), tanpa PPN; **tidak** memuat pembelian susu dari lini susu. |
| L2.E2.ENERGI | Biaya energi proses per produk minuman (K-128), dari liter **keluar** stasiun, diindeks inflasi; **tidak** termasuk pool listrik pabrik E2. |
| L2.E2.OVH_PRODUK | Overhead per produk minuman (K-132): alokasi sepuluh pool E2 + bagian mengikuti kegiatan E2; **tidak** termasuk energi proses dan upah langsung. |
| L2.E2.BIAYA_PROD | Biaya produksi per produk minuman (K-134) = bahan + upah langsung + energi + overhead; **tidak** termasuk perubahan barang dalam proses. |
| L2.E2.HPP_UNIT | Biaya rata-rata per liter minuman jadi (K-135), sesudah perubahan barang dalam proses; **tidak** termasuk beban kapasitas menganggur. |
| L2.E2.HPP | Beban pokok per produk minuman (K-135) = volume jual × biaya rata-rata per liter; **tidak** termasuk afkir. |
| L2.E2.AFKIR | Penghapusan barang jadi minuman per produk (K-135) = liter dihapus (stok awal × persen kedaluwarsa) × biaya rata-rata per liter bulan itu; **tidak** termasuk reject di stasiun. |

### O.2 Isi akun TB laba rugi

Saldo TB akun laba rugi = jumlah arus Januari sampai bulan itu (tidak ada saldo pembuka laba rugi; horizon dalam satu tahun). Tanda mengikuti `KONTRAK.md`: debit positif, kredit negatif. Pendapatan bersaldo kredit, kecuali akun potongan, klaim, dan retur yang bersaldo debit.

TB **tidak** memuat eliminasi penjualan internal: akun penjualan dan beban pokok dicatat sebelum eliminasi (K-142), dan tidak ada akun eliminasi yang terisi.

Gaji, upah, penyusutan, overhead, dan energi dicatat penuh di akun menurut sifatnya. Bagian yang dibebankan ke produk masuk persediaan, lalu menjadi beban pokok per produk. Akun `BIAYA_DISERAP` adalah pengurang beban yang mencegah biaya itu tercatat dua kali:
- Isi per bulan = jumlah atas semua produk **kedua engine** dari biaya konversi: upah langsung per produk (K-33 butir 2, K-133) + energi proses per produk (K-28, K-128) + overhead per produk (K-32, K-132, termasuk bagian mengikuti kegiatan K-29a, K-129a).
- Tidak termasuk: biaya bahan, kredit krim (biaya konversi E3 **tidak** dikurangi kredit itu), perubahan barang dalam proses, dan beban kapasitas menganggur.
- Tanda dan saldo: bersaldo **kredit**, jadi ditulis **negatif**, dan kumulatif sejak Januari. Nilainya mengikuti produksi bulan itu, bukan penjualan. Selisihnya dengan biaya konversi yang sudah sampai ke beban pokok adalah perubahan biaya konversi di persediaan.
- Pemeriksaan: isi per bulan juga sama dengan biaya SDM LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK + penyusutan bertujuan PABRIK + overhead tunai kedua engine (K-66) − beban kapasitas menganggur kedua engine.

Tiga akun masuk daftar akun dengan nilai nol di ketiga bulan: `KAPITALISASI_BIAYA` (pengurang beban untuk biaya SDM pabrik yang dikapitalisasi; porsinya kosong, K-117), serta `K3_HAK_BAHAN` dan `K3_BEBAN_HAK_BAHAN` (uang muka dan beban hak ambil-atau-bayar bahan E3; isiannya kosong, K-17).

Hubungan kontrol TB setiap bulan: jumlah semua akun neraca (aset, liabilitas, ekuitas; saldo laba sudah memuat laba sampai bulan itu) = nol. Jumlah semua akun laba rugi = minus laba bersih kumulatif + saldo akun `IDLE`. `IDLE` satu-satunya akun yang masih mencatat ulang biaya tanpa akun lawan: overhead tetap yang tidak terserap sudah tercatat menurut sifat. Penjualan internal yang tidak dieliminasi tidak mengganggu hubungan ini, karena penjualan dan beban pokok di TB lebih besar dengan jumlah yang sama.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E3 + E2 | pendapatan kotor semua produk dan kanal kedua engine (K-10, K-110), **termasuk** bagian internal E3 |
| POTONGAN, KLAIM, RETUR | E3 + E2 | K-11 sampai K-13, K-111 sampai K-113 |
| PDPT_SAMPINGAN | E3 | penjualan krim (K-15) |
| JUAL_KHUSUS | E3 | beban olah dan jual krim (K-15) |
| HPP | E3 + E2 | beban pokok per produk (K-35, K-135), sebelum eliminasi |
| HPP_IKUTAN | E3 | beban pokok krim (K-23b) |
| IDLE | E3 + E2 | beban kapasitas menganggur E3 (K-31) + E2 (K-131, nol) |
| AFKIR | E3 + E2 | afkir barang jadi (K-35, K-135) |
| VARIANS | E3 + E2 | nol pada bulan BP |
| BIAYA_DISERAP | E3 + E2 | pengurang beban, **negatif**: upah langsung + energi proses + overhead per produk kedua engine (K-33, K-28, K-32, K-133, K-128, K-132) |
| KAPITALISASI_BIAYA | E2 | nol (K-117) |
| ENERGI | E3 + E2 | energi proses (K-28, K-128), menurut sifat |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | E3 + E2 | pool 4, 5, 6 kedua engine: bagian dasar + bagian mengikuti kegiatan |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | E3 + E2 | pool 7 sampai 10 kedua engine |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55) |
| UPAH_HARIAN | lapis umum, dari kedua engine | upah harian E3 + biaya shift E3 + upah harian E2 + biaya shift E2 (K-52) |
| IMBALAN, PROMOSI, LISTING, KIRIM, KOMISI, CKPN_BEBAN, AMORT_PREPAID | lapis umum | K-57, K-42, K-43, K-40, K-41, K-90, K-65 |
| GA_SEWA_KANTOR, GA_PROFESIONAL, GA_ATK | lapis umum | tiga pos beban umum tunai yang diisi (K-45); 11 akun GA lain nol |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-70, K-71, K-64, K-100 |
| LABA_JUAL_ASET, LAIN_LAIN | lapis umum | K-63 (Maret), K-100 (Februari) |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 (tangguhan nol) |
| JASA_MANAJEMEN, PROVISI_BEBAN, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | lapis umum | nol di masukan ini |
| akun blok tidak hidup (K18_*, K20_*, K3_*, BEBAN_NRV) | E3, E2 | nol (K-17, K-117) |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos analisis berikut adalah memo, rasio, cek, atau penjumlah ulang. Pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo di kedua engine:**
- Kapasitas input per bulan, dengan dan tanpa shift tambahan; jam orang tersedia, dengan dan tanpa shift tambahan; kebutuhan operator per tahap atau stasiun = operator per lini × lini × (shift dasar + shift tambahan dibuka); tahap atau stasiun penentu.
- Liter keluar tahap; susut tak terpakai per tahap dan krim per tahap (E3).
- Harga neto per liter, laba kotor per liter, dan margin per produk; bagian variabel beban pokok, upah variabel per produk E3, dan overhead variabel per produk. Bagian variabel beban pokok membagi dengan volume produksi (tidak dijaga).
- Selisih tarif borongan per produk (nol).
- Cek: kapasitas input, kapasitas jam mesin, jam orang, rendemen, neraca massa per tahap dan sepanjang rantai (E3), kredit krim, mutasi bahan, barang jadi, krim, pita, cukai, cadangan, garansi, alokasi habis, dan upah utuh (E2). Cek neraca massa hanya bermakna di bulan aktual.

**Memo di lapis khusus:**
- Per produk dan engine: harga jual bersih, biaya per liter jadi, margin per liter, biaya bahan per liter, rendemen kumulatif (volume produksi ÷ input produksi), energi, upah, overhead, kredit krim (E3), dan kemasan per liter jadi. Rasio dibagi volume produksi atau input produksi dan bernilai nol bila pembaginya nol.
- Cek mutasi barang jadi, cek pemindahan biaya ke barang jadi, dan cek alokasi overhead per engine.
- Cek hari stok susu jadi tidak melebihi umur simpan (pasteurisasi 14 hari, UHT 270 hari; nol di masukan ini).
- Cek keseimbangan padatan: kg padatan susu masuk − padatan produk jadi − padatan krim − padatan susut. Padatan produk, krim, dan susut rekaan tidak disetel menutup neraca, jadi cek ini tidak nol; ia tidak memengaruhi laporan.
- Peta FSLI lapis khusus (pendapatan, persediaan bahan, barang dalam proses, barang jadi, beban pokok bahan, upah langsung, overhead dan energi, afkir, beban kapasitas menganggur, saldo krim). Peta ini hanya penjumlah ulang, bukan pos laporan.

Input lapis khusus yang hanya dipakai memo: L3.PRD04.UMUR_SIMPAN_E3, L3.PRD04.PADATAN_PRODUK, L3.PRD04.PADATAN_KRIM, L3.PRD04.PADATAN_SUSUT, L3.PRD04.ISI_UNIT_E3.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai:
- E3: susut terukur per tahap, pemakaian bahan menurut buku besar, biaya produksi menurut buku besar dan kartu biaya.
- E2: pemakaian bahan menurut buku besar, biaya produksi menurut buku besar dan kartu biaya, pemakaian provisi garansi menurut buku besar.
- Lapis khusus: liter diproses, flush, reject, dan unit bagus filler aktual; volume terjual menurut faktur (kedua engine); stok fisik bahan minuman.

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E3.SUSUT_UKUR, L2.E3.PAKAI_GL, L2.E2.PAKAI_GL, L2.E2.GARANSI_PAKAI_GL, L3.PRD04.LITER_PROSES_AKT, L3.PRD04.FLUSH_AKT, L3.PRD04.REJECT_ISI_AKT, L3.PRD04.UNIT_BAGUS_AKT, L3.PRD04.VOL_JUAL_AKT_E3, L3.PRD04.VOL_JUAL_AKT_E2, L3.PRD04.STOK_FISIK_E2.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E3` dan `E2` mengisi dimensi engine itu; isinya menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1, E3, dan E2 | `ritel modern`, `distributor dan pasar tradisional`, `horeka dan institusi`, `daring` (urutan ini, nama sama di ketiga lingkup) | K-140 |
| produk `p` | E3 | `susu pasteurisasi dan yoghurt`, `susu UHT dan kental` | K-10 |
| tahap `s` | E3 | `penerimaan dan standardisasi`, `perlakuan panas`, `pengisian`, `pengemasan` (**berurutan** hulu ke hilir); atribut basis upah `BULANAN`, `BULANAN`, `JAM`, `BORONG` | K-20, K-21, K-33 |
| bahan `m` | E3 | `susu segar`, `kultur dan bahan penstabil`, `gula dan perisa susu`, `kemasan primer susu`, `karton dan palet susu` | K-24 sampai K-27 |
| energi `j` | E3 | `uap`, `listrik`, `pendingin` | K-28 |
| ikutan `b` | E3 | `krim terpisah` | K-15, K-23a, K-23b |
| pool `g` | E3 | `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik` | sepuluh pool K-29, **berurutan** |
| produk `p` | E2 | `teh dan minuman siap minum`, `sari buah`, `air minum dalam kemasan` | K-110 |
| stasiun `s` | E2 | `pencampuran sirup`, `pengisian minuman`, `pengemasan minuman` (**berurutan**); atribut basis upah `BULANAN`, `JAM`, `BORONG` | K-120, K-121, K-133 |
| bahan `m` | E2 | `gula dan pemanis`, `konsentrat dan perisa`, `air proses dan bahan curah`, `kemasan primer minuman`, `karton minuman` | K-124 sampai K-127 |
| energi `j` | E2 | `listrik`, `uap` | K-128 |
| pool `g` | E2 | sepuluh nama yang sama dengan pool E3, urutan sama | K-129, **berurutan** |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `lini proses dan pengisian`, `mesin pengisi aseptik baru` (atribut `L1.11.TUJUAN=PABRIK`), `kendaraan berpendingin` (`JUAL`), `peralatan kantor` (`UMUM`) | K-60 sampai K-63 |
| sewa `l` | L1 | `gudang dingin sewaan`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E3.STASIUN, L2.E3.PRODUK, L2.E3.KANAL, L2.E3.BAHAN, L2.E3.JENIS_ENERGI, L2.E3.IKUTAN, L2.E3.POOL, L2.E3.KEMASAN, L2.E2.STASIUN, L2.E2.PRODUK, L2.E2.KANAL, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL (diisi lewat `anggota.csv` lingkup engine); L3.PRD04.PRODUK_E3, L3.PRD04.STASIUN_E3, L3.PRD04.BAHAN_E3, L3.PRD04.KANAL_E3, L3.PRD04.ENERGI_E3, L3.PRD04.IKUTAN_E3, L3.PRD04.PRODUK_E2, L3.PRD04.STASIUN_E2, L3.PRD04.BAHAN_E2, L3.PRD04.KANAL_E2, L3.PRD04.ENERGI_E2 (catatannya diganti `anggota.csv`). Dimensi kemasan beredar `q` E3 tidak punya anggota (K-17).
Input (daftar anggota lapis umum): L1.1.PERIODE (dari `periode.csv`), L1.9.KELOMPOK, L1.10.TUJUAN, L1.10.DEPT, L1.11.ASET, L1.12.SEWA, L1.12.FASILITAS (lewat `anggota.csv` lingkup L1). L1.16.MAP_GL dan L1.18.ENTITAS tidak punya anggota: pemetaan GL hanya untuk bulan aktual, dan tidak ada alokasi antarentitas (K-45).

Hal yang berlaku untuk tabel di atas:
- Basis upah ditulis dua kali dengan nilai sama: sebagai atribut anggota `s` dan sebagai isian L2.E3.BASIS_UPAH dan L2.E2.BASIS_UPAH. Nilai teks ditulis persis `JAM`, `BORONG`, atau `BULANAN`.
- Penanda rute L2.E2.TIDAK_LEWAT diisi teks persis `YA` (K-121). Sel tanpa penanda berarti stasiun dilewati. E3 tidak memakai penanda rute.
- Dimensi `g` dipakai dua engine dengan nama yang sama; porsi variabel, dasar, dan tarif pool diisi per engine, di baris engine masing-masing.
- Bahan, energi, dan tahap kedua engine adalah daftar terpisah walaupun ada nama yang sama (`listrik`, `uap`). Harga energi diisi per engine.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini tidak ada pembagi dijaga yang bernilai nol pada pos laporan atau pos rinci. Jaga ini berlaku antara lain untuk:
- harga rata-rata bahan, biaya rata-rata per liter barang jadi, dan nilai rata-rata krim (K-27, K-35, K-23b, K-127, K-135);
- harga susu bila (1 − susut timbang) nol (K-25) dan harga landed bila (1 − susut terima) nol (K-125);
- utilisasi tahap atau stasiun bila jam tersedia nol; shift tambahan bila jam per shift nol (K-22a, K-122a);
- alokasi pool dan bagian mengikuti kegiatan bila jumlah basis nol (K-29a, K-32, K-129a, K-132);
- pembagian biaya shift E2 ke produk bila jam mesin stasiun nol (K-133 butir 2). Di pencampuran sirup air minum dalam kemasan berjam mesin nol, tetapi jam mesin stasiun itu tidak nol;
- rasio memo lapis khusus dan harga neto per liter;
- nilai rata-rata pita, pungutan melekat, dan cadangan (blok kosong, K-17, K-117).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan perhitungan tangan memakainya apa adanya:
- E3: hasil kali rendemen tahap hilir (K-21); utilisasi kapasitas normal E3 (K-31); jumlah jam orang kedua produk susu (K-33); jumlah biaya produksi (pembagi varians per produk, K-36); volume produksi tiap produk (memo bagian variabel beban pokok).
- E2: hasil kali (1 − reject) stasiun hilir yang dilewati (K-121a); utilisasi kapasitas normal E2 (K-131); jumlah jam orang semua produk E2 (K-133 butir 3); jumlah biaya produksi (K-136); volume produksi tiap produk (memo).
- Lapis umum: hari kalender (dari `periode.csv`); umur aset dan masa sewa (K-62, K-64).
