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

