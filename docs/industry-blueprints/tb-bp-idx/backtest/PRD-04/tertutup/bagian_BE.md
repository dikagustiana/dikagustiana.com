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
