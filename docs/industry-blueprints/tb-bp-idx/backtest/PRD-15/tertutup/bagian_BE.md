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
