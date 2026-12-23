# Celah registry dan mesin yang dilaporkan agen paket (kumpulan), 19 Des 2026

Dikumpulkan mekanis dari bagian "Celah" tiap `backtest/<KODE>/CATATAN-PAKET.md`. Belum ada yang diperbaiki di registry dan belum ditinjau mandor satu per satu; ini bahan keputusan pemilik, bukan temuan yang sudah dipastikan. Untuk paket ber-kunci tangan lihat juga `SELISIH.md` dan `tertutup/CATATAN-PENULIS.md` paketnya.

## OPS-27 (E1)

1. `L3.OPS27.JAM_AWAK_UNIT` berdimensi `-` dan mengisi `JAM_ORANG_UNIT[p, s=muat dan kirim]` untuk semua produk dengan angka yang sama, padahal berat per produk berbeda (`BERAT_UNIT`). Catatan registry menyebut upah awak dibayar lewat tarif jam harian, tetapi itu hanya benar bila atribut `BASIS_UPAH` aktivitas muat dan kirim = JAM; registry tidak menetapkannya. Di skenario ini diisi JAM.
2. `UNIT_PER_PESANAN` membagi dengan `PESANAN_BULAN`; bulan dengan pesanan kosong akan menjadi pembagi nol (sejenis temuan terbuka "pembagi nol tanpa penjaga").
3. Tiga baris CEK lapis khusus hanya bermakna di bulan AKTUAL; di skenario BP tidak bisa diuji.
4. Engine mengizinkan isian langsung untuk input penting distributor (volume dipesan, harga beli, porsi prinsipal) yang tidak punya baris lapis khusus OPS-27. Bukan galat, tetapi pemilik paket mungkin mengharapkan baris L3 untuk itu.

## OPS-28 (E1)

1. `UKURAN_DROP` tidak punya pengisi L3, padahal `DROP_SIZE` L3 hanya membacanya. Logisnya ukuran drop = pesanan dari kunjungan ÷ outlet belanja; sekarang angka tetap yang tidak ikut turun saat kunjungan turun.
2. `TARIF_ANGKUT` tidak punya pengisi L3 (OPS-27 punya `TARIF_KG_ANGKUT`); jasa angkut diisi per unit di engine walau berat per kanal dihitung di L3.
3. `BIAYA_SALESMAN` membagi seluruh `L1.9.BIAYA_SDM[k=JUAL]` menurut jumlah salesman, termasuk biaya penyelia dari `HC_DASAR[JUAL]`; biaya salesman per kanal jadi lebih besar dari biaya salesman sebenarnya bila HC_DASAR JUAL > 0.
4. `FAKTUR_TUNAI` = seluruh pendapatan neto kanal, termasuk penjualan kredit (modern trade DSO 45). `CEK_SETORAN` akan bernilai bukan nol di kanal kredit walau setoran benar. Perlu porsi tunai per kanal.
5. Pembagi nol tanpa penjaga: `EFFECTIVE_CALL` (outlet dikunjungi 0), `UNIT_PER_SALESMAN_HARI` dan `BIAYA_SALESMAN` (salesman 0), `TINGKAT_KLAIM` (klaim 0).
6. Sama dengan OPS-27: `JAM_AWAK_UNIT` berdimensi `-` mengisi `JAM_ORANG_UNIT[p, s=muat dan kirim]` sama rata untuk semua produk; berlaku sebagai upah hanya bila `BASIS_UPAH` muat dan kirim = JAM (di skenario diisi JAM; registry tidak menetapkannya).
7. Empat CEK L3 hanya bermakna di bulan AKTUAL; di skenario BP tidak bisa diuji.

## OPS-29 (E1)

1. `L3.OPS29.JAM_AWAK_UNIT` berdimensi `-` dan mengisi `JAM_ORANG_UNIT[p, s=muat dan kirim]` dengan angka sama untuk semua produk (sama dengan temuan OPS-27); catatan upah awak hanya benar bila `BASIS_UPAH` muat dan kirim = JAM, yang tidak ditetapkan registry. Di skenario diisi JAM.
2. `L2.E1.KAP_MUAT` tidak punya pengisi L3, padahal `L2.E1.TRIP` membaginya (kosong = pembagi nol) dan `L3.OPS29.UTIL_MUATAN` merujuknya. `UKURAN_DROP`, `TARIF_ANGKUT`, `TOLAK_PCT` juga tanpa pengisi L3 (OPS-27 punya). Diisi langsung di engine.
3. `L3.OPS29.LISTRIK_RANTAI_DINGIN` dan `PEMELIHARAAN_PENDINGIN` mengisi SELURUH `POOL_LISTRIK_DASAR` dan `POOL_PEML_ALAT_DASAR` (listrik gudang dan toko; alat angkut dan rak). Labelnya hanya ruang pendingin, jadi listrik dan pemeliharaan non-pendingin tidak punya tempat. Di skenario angkanya dimaksudkan sebagai seluruh pool.
4. `L3.OPS29.HPP_PER_UNIT` berlabel "landed cost dikurangi pendapatan prinsipal ditambah susut", tetapi rumusnya `HPP_BARANG / VOL_JUAL_P` (HPP bersih retur dibagi volume kotor; tanpa susut dan insentif).
5. Baris kembar: `DROP_SIZE` = `PESANAN_PER_FAKTUR` (keduanya `UKURAN_DROP[c]`); `UNIT_DIAMBIL` ("per batch") = `VOL_TEREALISASI` (keduanya `UNIT_KANAL[c]`).
6. Tiga baris CEK lapis khusus hanya bermakna di bulan AKTUAL; di skenario BP tidak bisa diuji.

## OPS-30 (E1)

1. `L3.OPS30.PENJUALAN_HILANG = JUMLAH_c(JUMLAH_p(L2.E1.PDPT_HILANG[p]))`: `PDPT_HILANG` sudah dijumlah per kanal di engine, jadi `JUMLAH_c` menggandakannya sebanyak jumlah kanal. Bukti: Jan 1.571.412.312 = 3 x 523.804.104 (jumlah empat `PDPT_HILANG`). Pos memo; workbook mengikuti mesin.
2. `BIAYA_TOKO` membagi seluruh `L1.9.BIAYA_SDM[k=JUAL]` ke toko, padahal kelompok JUAL juga memuat `HC_DASAR` (5 tenaga penjualan kantor pusat). Biaya toko dan kontribusi per toko jadi terlalu berat sekitar 5/81.
3. `RUANG_JUAL_TOTAL` (luas area jual toko) mengisi `KAP_RUANG`, sedangkan `RUANG_PAKAI` = stok pusat distribusi x ruang rak per unit. Satuan dan tempatnya berbeda (rak toko lawan stok DC); utilisasi ruang di sini 0,17-0,21 dan tidak pernah jadi penentu.
4. `LISTRIK_TOKO_TOTAL` mengisi `POOL_LISTRIK_DASAR`: listrik toko masuk biaya gudang dan toko (beban pokok), diindeks inflasi, dan ikut kapasitas menganggur pusat distribusi. Sesuai catatan registry, tetapi pemilik paket perlu tahu listrik toko tidak tampil di beban penjualan.
5. `CEK_SETORAN` memakai `PDPT_NETO` (tanpa PPN) x porsi tunai, padahal setoran tunai memuat PPN keluaran. Di bulan AKTUAL cek ini akan bukan nol sebesar PPN tunai.
6. `L3.OPS30.JAM_AWAK_UNIT` berdimensi `-` dan mengisi `JAM_ORANG_UNIT[p, s=muat dan kirim]` dengan angka sama untuk semua produk (temuan sama dengan OPS-27). Di skenario ini `BASIS_UPAH` muat dan kirim diisi JAM, sesuai catatan registry.
7. Tiga baris CEK lapis khusus hanya bermakna di bulan AKTUAL; di skenario BP tidak bisa diuji.

## OPS-32 (E1)

1. `BIAYA_TEKNISI_JASA` membagi seluruh `L1.9.BIAYA_SDM[k=JUAL]` ke lini jasa, padahal kelompok JUAL juga memuat `HC_DASAR` (66 pramuniaga). Bukti Jan: jumlah tiga `BIAYA_TEKNISI_JASA` = 471.007.693 = `BIAYA_SDM[k=JUAL]`, sedangkan teknisi hanya 4,69 dari 70,69 orang. Akibatnya `MARGIN_PAKET` servis dan pemasangan negatif (-100 jt, -250 jt) dan `MARGIN_TRANSAKSI` tertekan. Pos memo; workbook mengikuti mesin. (Pola sama dengan celah 2 OPS-30.)
2. `NRV_MODEL_LAMA` mengurangkan `PP_DITERIMA_UNIT` bulan yang sama. Price protection adalah arus sekali (`PP_RP` = stok awal x PP), sedangkan penurunan harga adalah keadaan yang bertahan. Bulan sesudah PP diterima, penyisihan naik lagi seolah kompensasi tidak ada: NRV ponsel 2,1% (Feb) lalu 8,3% (Mar), penyisihan ponsel 3,38 jt lalu 10,37 jt. Masuk laporan (beban penurunan nilai).
3. Penyisihan = saldo x `PORSI_UMUR_LAMA` x NRV%: penurunan harga hanya dikenakan pada porsi stok berumur, sedangkan `EKSPOSUR_MODEL_LAMA` memakai seluruh stok. Maret: eksposur 228 jt lawan penyisihan 21,8 jt. Dua konsep (umur stok dan penurunan harga) tercampur.
4. `TAGIHAN_LEASING` dihitung untuk semua kanal, termasuk tunai dan kartu (Jan 4,46 M), sebagai arus bulan tanpa PPN, padahal berlabel piutang pembiayaan (F7). Tidak punya `masuk_ke`, sehingga `UANG_MUKA_PCT` tidak memengaruhi piutang di neraca (`L1.14.PIUTANG` dari DSO). Di workbook diberi label "analisis, bukan saldo neraca".
5. `UNIT_SERVIS_GARANSI` adalah jumlah unit per bulan, bukan per unit terjual: skenario volume tidak menggerakkan beban garansi. `GARANSI_DARI_SERVIS` membagi dengan pendapatan produk hanya untuk dikalikan kembali di engine; produk tanpa pendapatan akan membagi nol.
6. `HC_TEKNISI` pecahan (4,33–4,91 orang) masuk `HC_KHUSUS[k=JUAL]`, sehingga teknisi digaji dengan gaji pokok kelompok penjualan; tidak ada tarif upah teknisi sendiri.
7. `SUBSIDI_CICILAN` bertanda MEMO dan fsli "Analisis", padahal mengisi `BEBAN_JUAL_LAIN` (beban penjualan nyata, F9).
8. Empat baris CEK lapis khusus hanya bermakna di bulan AKTUAL; di skenario BP tidak bisa diuji.

## OPS-34 (E1)

1. **Refund leasing masuk pendapatan usaha.** `L3.OPS34.REFUND_PER_UNIT` mengisi `TARIF_JASA[v=refund]`, sehingga refund masuk `PDPT_JASA`, yaitu pendapatan usaha (jasa pendukung). Padahal `L3.OPS34.PENDAPATAN_REFUND` menunjuk FSLI F5 "Pendapatan lain – insentif leasing". Workbook mengikuti mesin. Bukti: Jan Rp171,3 juta ada di baris Pendapatan jasa pendukung.
2. **Volume refund tidak terkait unit leasing.** Volume refund diisi lewat `UNIT_ENTRY_HARI[refund] x HARI_KAL x JAM_PER_ENTRY[refund]` ("unit masuk bengkel per hari"), tidak terkait unit yang benar-benar dijual lewat leasing. Bukti Jan: volume refund 40,3 lawan unit baru leasing terjual 38,0. Penyusun harus menyelaraskan secara manual.
3. **`KAPASITAS_JASA[refund]` tidak punya pilihan yang benar.** Bila dikosongkan, `UTIL_MEKANIK[refund]` bagi nol tanpa penjaga. Bila diisi, kapasitas itu ikut `HC_MEKANIK` (masuk `L1.9.HC_KHUSUS[k=JUAL]`) dan menambah gaji mekanik fiktif.
4. **Biaya bengkel menanggung seluruh SDM kelompok JUAL.** `BIAYA_MEKANIK_UNIT`, `LABA_BENGKEL`, dan `LABA_KOTOR_DILER` mengurangkan seluruh `L1.9.BIAYA_SDM[k=JUAL]`, padahal kelompok itu juga memuat 14 tenaga penjual (`HC_DASAR`). Akibatnya biaya mekanik dan laba bengkel terdistorsi sekitar 14/24. Ini temuan yang sama dengan OPS-30 butir 2.
5. **`MARGIN_UNIT_BARU` menambahkan refund ke semua unit baru.** `REFUND_PER_UNIT` ditambahkan ke setiap unit baru, termasuk unit tunai dan korporasi yang tidak memberi refund. Pos memo.
6. **BBN dalam harga OTR tidak punya pasangan biaya.** Hanya selisih BBN (aktual dikurangi BBN dalam OTR) yang dikapitalisasi. Bila harga daftar adalah harga OTR, BBN yang ditagih ke pelanggan menjadi pendapatan tanpa biaya. Bila harga daftar tanpa BBN, input `BBN_DALAM_OTR_UNIT` tidak bermakna. Skenario ini memperlakukan harga daftar tanpa BBN dan hanya mengisi selisih kecil (Rp300 ribu per unit baru).
7. **Satuan unit bercampur di engine.** `UNIT_KANAL` dan aktivitas gudang menjumlahkan mobil dan butir suku cadang dalam satu satuan "unit". Drop, trip, dan jam aktivitas didominasi suku cadang. Ini sifat engine E1 untuk produk bersatuan beda, bukan galat hitung.
8. **SPK untuk suku cadang.** `SPK_TERBUKA` dan `KONVERSI_SPK` adalah satu-satunya jalur volume lapis khusus. Volume suku cadang terpaksa diisi sebagai "SPK" (pesanan butir).
9. **CEK lapis khusus belum bisa diuji.** Tiga baris CEK lapis khusus hanya bermakna di bulan AKTUAL; di skenario BP tidak bisa diuji.

## OPS-35 (E1)

1. **`LANDED_ASUMSI` tidak mengenal harga rupiah.**
   - Rumusnya hanya `HARGA_USD x KURS_PENAWARAN x (1+bea) + freight + PPJK`, padahal `HARGA_JUAL_PENAWARAN` mengisi `HARGA[p,c]` semua produk.
   - Akibatnya produk yang dibeli dalam rupiah (`HARGA_LOKAL`) mendapat harga jual hanya dari freight dan PPJK. Bea juga per produk, bukan per pemasok.
   - Jalan keluar di skenario: semua produk ditagih dalam USD, termasuk dari pemasok lokal.
2. **`LABA_RUGI_KURS` menunjuk FSLI F7 "Laba/rugi selisih kurs", padahal engine mengkapitalisasi selisih kurs.**
   - Engine memasukkan selisih kurs ke `HARGA_BELI`, jadi ke persediaan dan beban pokok. `L1.12.SELISIH_KURS` tetap 0.
   - Bila baris itu dibukukan sebagai laba rugi, selisihnya terhitung dua kali. Februari Rp91,9 juta; Maret Rp36,0 juta.
   - Di workbook baris ini ditandai analisis.
3. **`GROSS_MARGIN_RP` tidak sama dengan laba kotor.**
   - Label menyebut "+ pendapatan prinsipal", tetapi rumusnya hanya `MARGIN_UNIT x VOL_JUAL_P`. Retur, biaya gudang, susut, dan rabat tidak ikut.
   - Bukti Januari: memo Rp1.136 juta, laba kotor laporan Rp954 juta. Pos memo.
4. **`MARGIN_PER_ORDER` adalah jumlah rupiah sebulan, bukan per pesanan.** Labelnya menyesatkan. Pos memo.

Celah yang sudah dikenal dan juga muncul di sini: `JAM_AWAK_UNIT` satu angka untuk semua produk; pembagi tanpa penjaga di pos memo (lihat catatan uji); empat CEK AKTUAL lapis khusus belum bisa diuji di bulan BP.

## OPS-36 (E1)

Celah lama hanya dirujuk: `JAM_AWAK_UNIT` satu angka untuk semua produk (E1). Di paket ini nilainya 0,047 jam/unit, baik untuk server maupun komponen.

1. `BACKEND_BID_UNIT` hanya berdimensi `p`, masuk `INSENTIF_UNIT[p]`, lalu dikali `VOL_JUAL_P` semua kanal. Akibatnya backend special bid juga dibayar atas penjualan reseller dan SI. Bukti Jan: insentif laptop = 1.467,6 unit x (40 rb + 60 rb) = 146,8 jt, padahal unit special bid laptop hanya sekitar 330.
2. `REBATE_RATE` = pencapaian x tarif, linier dan tanpa batas atau ambang. Pencapaian dihitung bulanan dari `BELI_UNIT`. Jan pencapaian 104,6% memberi tarif 2,09% (di atas tarif 2%). Menambah stok juga menaikkan rebate, tanpa periode program (kuartal).
3. Kurs: `HARGA_BELI` memakai `L1.1.KURS` bulan itu, sedangkan `SELISIH_KURS_BAYAR` hanya memo. Utang usaha prinsipal (USD) tidak direvaluasi karena `L1.12.SELISIH_KURS` hanya mencakup kas, pinjaman, dan sewa valas. Akibatnya selisih kurs pembelian masuk persediaan/HPP, bukan laba rugi selisih kurs. Feb: selisih kurs 1,75 jt per unit server, semuanya di harga perolehan.
4. `PORSI_TAHAN_KREDIT` mengurangi `PEMENUHAN`, sehingga pesanan ditahan diperlakukan hilang, tidak tertunda ke bulan berikut, padahal labelnya "tertunda". `PENJUALAN_TERTAHAN` (722 jt Jan) hanya memo.
5. Price protection (`SELISIH_HARGA_PRINSIPAL`) tidak terhubung ke `HARGA_USD_PO` maupun `HARGA_DAFTAR`. Ketiganya harus diubah serentak oleh pengguna; tidak ada cek keselarasan.
6. `KLAIM_TERBUKA[r]` sama persis dengan `PIUTANG_PRINSIPAL[r]`, dan jumlahnya sama dengan `PIUTANG_RABAT`. Ini duplikasi pos memo.

Jumlah celah registry BARU: 6.

## PRD-13 (E1)

Celah yang sudah dikenal (pembagi memo tanpa penjaga, `JAM_AWAK_UNIT`, dll.) tidak diulang. Yang baru:
1. **Pembagi L3 tanpa penjaga di jalur bukan memo.** `LOLOS_SERT` membagi dengan `LUAS_KONTRAK` dan mengalir ke `HARGA_LOKAL`; `PORSI_GAGAL_UJI` membagi dengan `DAYA_MINIMUM_PCT` dan mengalir ke `USANG_PCT`. Produk tanpa kontrak penangkar atau tanpa uji kecambah (komoditas asalan, kemasan eceran) membuat galat di harga beli. Diakali dengan mengisi luas kontrak kecil untuk semua produk dan daya kecambah komoditas = minimumnya; dicatat di sini.
2. **Kadar air kemungkinan dihitung dua kali.** `HARGA_BELI_KERING` membagi harga harian dengan `FAKTOR_KERING` (harga per kg kering), tetapi dikalikan `BELI_UNIT` dalam kg basah; `SUSUT_PROSES_PCT` (susut pengeringan) juga mengurangi kg layak. Untuk porsi harian, susut air membebani biaya dua kali. Perlu keputusan pemilik: harga per kg basah atau per kg kering.
3. **Pembagi engine E1 tanpa penjaga di baris laporan.** `TRIP` membagi dengan `DROP_TRIP` dan `KAP_MUAT` walau `PORSI_SENDIRI` nol; `UTIL_RUANG` membagi dengan `KAP_RUANG` dan mengalir ke `FAKTOR_SERAP`. Kanal tanpa armada sendiri dan paket tanpa data ruang simpan menghasilkan galat. Diakali dengan mengisi drop per trip dan muatan untuk pabrik pakan serta ruang simpan.
4. Catatan: `BIAYA_LANDED_CABANG` berlabel "di cabang" tetapi rumusnya `HARGA_BELI` tanpa dimensi kanal; `KG_KIRIM_CABANG` tidak tersambung ke engine (hanya cek AKTUAL).

## PRD-17 (E2)

1. `L3.PRD17.JAM_MESIN_MOLDING = WAKTU_SIKLUS[p] / CAVITY_AKTIF[p]` tanpa penjaga. Produk yang tidak lewat molding (kantong) membuat bagi nol, lalu galat merambat ke laba rugi dan neraca. **Dicatat, bukan disembunyikan:** kantong diisi cavity 1 dan siklus kosong supaya jam mesin molding-nya nol. Usul: `JIKA(CAVITY_AKTIF[p], …, NOL)`.
2. Engine E2: `INPUT_STASIUN[p,s]` tidak mengenal rute. Produk yang tidak lewat stasiun tetap punya unit masuk di stasiun itu. Akibatnya:
   - `CEK_KAP_UNIT` molding negatif;
   - upah borongan dan bahan berbasis PROSES ikut dihitung untuk produk yang tidak lewat stasiunnya. Karena itu skenario menaruh borongan di "uji dan kemas" (dilewati semua produk) dan resep tinta, perekat, dan film laminasi hanya untuk kantong.
   Jam mesin, jam orang, energi, dan reject aman karena isiannya nol untuk stasiun yang tidak dilewati.
3. Cek pembanding aktual L3 berkatalog "Hanya bulan AKTUAL", tetapi rumusnya tidak menjaga status, sehingga di bulan BP nilainya tidak nol. Mesin memang tidak menilainya, tetapi workbook tidak bisa menampilkannya di jumlah cek.
4. `REWORK_PCT` (dari REGRIND_PCT) mengurangi semua bahan berbasis MASUK, termasuk masterbatch, bukan hanya resin baru.
5. `BERAT_FILM_PCS` hanya cocok dengan gram bila satuannya mikron × gram/cm³ × m². Faktor ini tidak tertulis di registry selain "faktor satuan ada pada isian".
6. `HARGA_JUAL_RESIN` berdimensi p dan mengisi `L2.E2.HARGA[p,c]`: harga daftar sama untuk semua kanal. Beda kanal hanya lewat potongan. Ini sesuai catatan registry, bukan galat.
7. `KAP_JAM_L3` dan `ORANG_LINI` hanya menggerakkan cek memo (KAP_BULAN, HC_STASIUN, CEK_HC), tidak laporan.

## PRD-18 (E2)

1. **Rute stasiun.** `L2.E2.INPUT_STASIUN[p,s]` tidak mengenal rute: cat ikut "masuk" blending kimia, kimia formulasi ikut "masuk" dispersi dan let-down. Akibatnya CEK_KAP_UNIT blending negatif. Jam mesin, jam orang, energi, dan reject aman karena isiannya nol di stasiun yang tidak dilewati. Sama dengan PRD-17 celah 2. **Dicatat, tidak disembunyikan**: KAP_JAM blending tidak dinaikkan.
2. **KAP_BULAN memakai jam shift dasar** (`JAM_TERSEDIA`), bukan `JAM_EFEKTIF`. Di bulan shift tambahan terbuka, CEK_KAP_UNIT stasiun penentu bisa negatif walau jam mesin tertampung (dispersi Feb).
3. **REWORK_L3** berlabel "porsi batch reject dipakai ulang", tetapi `masuk_ke` REWORK_PCT mengurangi semua bahan berbasis MASUK per unit masuk, termasuk bahan aktif. Diisi sebagai porsi dari input (0,5–1%), bukan porsi dari reject.
4. **GRUP_STASIUN=GILING tidak dipakai rumus mana pun.** JAM_MESIN_GILING menulis langsung ke `s=dispersi dan penggilingan`. Kalau golongan dispersi diubah ke LAIN, dua pengisi menulis sel yang sama.
5. **Kemasan satu anggota.** KEMASAN_L dan harga "kaleng dan kemasan" satu harga untuk semua ukuran; BAURAN_UKURAN berlabel "per SKU dan ukuran" tetapi hanya per produk. Tidak ada dimensi ukuran.
6. **Harga jual** tidak punya baris lapis 3; DISKON_KANAL sama untuk semua produk di satu kanal (sesuai catatan registry).
7. `SPREAD_KG` berlabel "per liter" tetapi id-nya KG.
8. Cek pembanding aktual L3 berkatalog "Hanya bulan AKTUAL" tanpa penjaga status di rumus (sama dengan PRD-17 celah 3).

## PRD-21 (E2)

1. **Bagi nol tanpa penjaga yang masuk laporan; diakali dengan isian dan DICATAT di sini:**
   - `KONSUMSI_KAIN = METER_PCS_STD / MARKER_EFF`. Catatan registry: "kosong untuk garmen CMT dan pabrik kain", tetapi MARKER_EFF kosong membuat galat di RESEP → laporan. Isian: MARKER_EFF = 1 untuk CMT dan kain jadi.
   - `JAM_ORANG_JAHIT = SAM_JAM / EFISIENSI_LINI`. Kain jadi tidak lewat jahit. Isian: EFISIENSI_LINI kain jadi = 1.
   - `KARTON_PER_PCS = 1 / PCS_PER_KARTON` untuk semua produk. Kain jadi diisi meter per kemasan gulungan (80).
   - `KLAIM_CMT` membagi dengan `HARGA_BP[p,c]` untuk SEMUA pasangan p,c. Isian: HARGA_FOB_CMT diisi untuk 16 pasangan, termasuk yang tidak berpenjualan.
   - Usul: `JIKA(pembagi, …, NOL)`, dan KLAIM_CMT hanya untuk p berkain titipan.
2. `TARGET_JAM` dan `METER_PCS_AKT` bagi nol di memo (lihat di atas). Cek "Hanya bulan AKTUAL" tidak dijaga status.
3. Engine E2: `INPUT_STASIUN[p,s]` tidak mengenal rute (sama dengan PRD-17). Kain jadi "masuk" potong, jahit, dan washing; garmen "masuk" tenun dan celup. Akibatnya:
   - CEK_KAP_UNIT negatif;
   - CEK_POTONG_MODEL memakai unit masuk stasiun pertama (potong) untuk kain;
   - bahan PROSES dijumlah atas semua stasiun bertanda YA. Karena itu hanya washing dan finishing yang bertanda YA, dan zat warna kain jadi dihitung di keluaran washing (bukan celup; beda kecil karena reject tenun).
   - Upah borongan ditaruh di uji dan kemas (dilewati semua produk). Jam mesin, jam orang, energi, dan reject aman karena isiannya nol di stasiun yang tidak dilewati.
4. `L2.E2.CEK_JAM_ORANG` tidak menghitung operator shift cadangan. Bila utilisasi jahit di atas ±1/(1 − henti) ≈ 111%, cek ini negatif walau shift tambahan sudah dibayar. Skenario Maret dijaga 110%.
5. `BIAYA_KAIN_M` (biaya kain jadi per meter) dihitung untuk semua produk; hanya bermakna untuk kain jadi.
6. `KELOMPOK_GL` adalah atribut dimensi n (akun GL), AKTUAL; tidak diisi.

## PRD-22 (E2)

1. Engine E2: `INPUT_STASIUN[p,s]` tidak mengenal rute (sama dengan PRD-17). Komponen logam tetap "masuk" mixing, building, curing; ban tetap "masuk" stamping dan pelapisan. Akibatnya `CEK_KAP_UNIT` negatif. Skenario menjaga biaya tetap benar: jam mesin, jam orang, energi, dan reject diisi hanya pada stasiun rute; borongan hanya di inspeksi (dilewati semua produk); cat berbasis PROSES hanya punya resep komponen logam.
2. `L2.E2.HARGA_RATA` = (saldo awal + beli) / (stok awal + beli unit) tanpa penjaga. Bahan tanpa stok awal dan tanpa pembelian membuat bagi nol di mesin (GALAT merambat ke pemakaian, saldo bahan, laporan), sedangkan pembangkit Excel memakai `IF(penyebut=0,0,…)`. Bukti: uji ubah dengan `SUBKON_PCS` komponen = 0 → mesin GALAT pada HARGA_RATA/PAKAI_RP/SALDO_BAHAN `m=jasa subkon`, 226 dari 2841 sel tidak cocok. Kasus itu diganti 0,5 di uji ubah; celahnya tetap. Usul: `JIKA(stok awal + beli unit, …, NOL)`.
3. Jasa subkon lewat persediaan bahan (sesuai catatan registry): ikut DPO bahan dan PPN masukan; hari stok diisi 0. Kandidat naik lapis yang sudah ditulis registry: jalur jasa luar di engine.
4. Cek pembanding aktual L3 berkatalog "Hanya bulan AKTUAL", tetapi rumusnya tidak menjaga status (sama dengan PRD-17).
5. `KAP_JAM_L3` satu angka per stasiun untuk produk yang berbeda (ban baru vs vulkanisir di curing); hanya menggerakkan memo KAP_BULAN dan CEK_KAP_UNIT.
6. `BAURAN_KANAL` berlabel "OEM dan aftermarket" tetapi berdimensi semua kanal. `HARGA_JUAL_BAHAN` berdimensi p: harga daftar sama untuk semua kanal termasuk ekspor; beda kanal hanya lewat potongan.
7. `OUTPUT_JAM_BUILDING` membagi dengan jam mesin building tanpa penjaga (aman di skenario ini).
8. Garansi relevan untuk ban, tetapi blok GARANSI engine tidak ditautkan dari L3: kandidat isian lapis khusus.

## PRD-23 (E2)

1. Engine E2: `INPUT_STASIUN[p,s]` tidak mengenal rute (sama dengan PRD-17/PRD-21). Kabel "masuk" stasiun panel dan lampu, panel dan lampu "masuk" stasiun kabel. Akibatnya:
   - `CEK_KAP_UNIT` negatif di stasiun panel dan lampu: meter kabel ikut dijumlah dengan unit.
   - Upah borongan per stasiun dikalikan keluaran SEMUA produk. Borongan di perakitan lampu membuat kabel instalasi menanggung ±2,2 miliar per bulan (dicoba, lalu dibatalkan). Isian: perakitan lampu BULANAN; borongan ditaruh di uji dan rilis kabel (12 per meter). Panel dan lampu ikut terhitung ±0,1 juta per bulan.
   - Basis pakai PROSES (cat) dijumlah atas keluaran semua produk di fabrikasi box. Aman karena resep cat kabel kosong.
   - Jam mesin, jam orang, energi, dan reject aman karena isiannya per produk dan stasiun.
2. **Bagi nol tanpa penjaga yang masuk laporan; diakali dengan isian dan DICATAT di sini:** `DRUM_PER_UNIT = 1 / PANJANG_DRUM[p]` untuk semua produk, lalu masuk `RESEP[p, kemasan dan drum]`. Panel dan lampu tidak punya "panjang kabel per drum". Isian: panel 1 (satu peti per unit), lampu 50 (unit per karton). Harga satu bahan "kemasan dan drum" dipakai untuk drum dan karton. Usul: `JIKA(PANJANG_DRUM, …, NOL)` dan bahan kemasan terpisah dari drum.
3. `PENY_UNIT` hanya memakai `L1.11.PENY_TUJUAN[u=PABRIK]`. Penyusutan aset hak guna pabrik (`L1.12.PENY_ROU_TUJUAN`, gudang sewaan mulai Februari) masuk pool penyusutan engine, tetapi tidak dikurangkan di `CASH_COST_U`. Biaya tunai per unit sedikit terlalu tinggi.
4. `HARGA_JUAL_TEMBAGA` berdimensi p saja, lalu masuk `L2.E2.HARGA[p,c]`. Harga daftar sama untuk semua kanal. `DISKON_KANAL` juga per kanal saja.
5. `MARGIN_PANEL` merujuk `L2.E2.MARGIN_UNIT`, yang tidak disusun di `susunan_e2.py`. Di workbook baris itu dilebur (LEBUR di `susunan_prd23.py`); nilainya sama dengan MARGIN_U panel.
6. `CEK_JAM_ESTIMASI` membandingkan dua ASUMSI tanpa catatan "Hanya bulan AKTUAL". Di bulan BP nilainya hanya selisih dua isian rencana.
7. `L2.E2.CEK_JAM_ORANG` tidak menghitung operator shift cadangan (celah 4 PRD-21). Skenario Maret dijaga: jam orang ekstrusi masih di bawah jam orang shift dasar.
8. Lapis umum: `L1.8.KIRIM_UNIT` per kanal dikalikan volume jual semua produk. Meter kabel dan unit panel atau lampu dicampur dalam satu tarif.
9. Duplikat ringan: `UTIL_STASIUN` sama dengan `L2.E2.UTILISASI`, dan `HARGA_LOT_TERPAKAI` sama dengan `L2.E2.HARGA_RATA`. `KELOMPOK_GL` dan `OVH_GL` AKTUAL tidak diisi.

## PRD-24 (E2)

1. **`SIKLUS_PER_BOX` membagi nol tanpa penjaga dan masuk ke laporan.** Rumusnya 1 / (BOX_PER_PALET[p] × PALET_PER_SIKLUS) untuk semua p, padahal catatannya "hanya produk steril". Hasil ini masuk ke `RESEP[p, m=jasa sterilisasi EO]`.
   - Bukti: dengan box per palet diisi hanya untuk produk steril, mesin GALAT pada SIKLUS_PER_BOX untuk tiga produk lain, lalu merambat ke laporan (519 sel GALAT, CEK_NERACA GALAT).
   - **Diakali dengan isian dan dicatat di sini:** BOX_PER_PALET produk tidak steril = 10^12, sehingga ±7,75e-7 rupiah per box. Nilai ini tampil di Asumsi.
   - Usul: `JIKA(BOX_PER_PALET[p], …, NOL)`.
2. Engine E2: `INPUT_STASIUN[p,s]` tidak mengenal rute (sama dengan PRD-17/21/22). Semua produk "masuk" semua stasiun. Akibatnya:
   - `CEK_KAP_UNIT` negatif;
   - **memo L3 `OUTPUT_JAM_LINI` dan `OUTPUT_JAM_MASKER` salah makna:** pembilangnya output semua produk di stasiun itu. Hasilnya ±305–318 dan ±254 box per jam, padahal standar lini 120 dan 110.
   - Biaya tetap benar karena isian dijaga: jam mesin, jam orang, energi, dan reject diisi hanya pada stasiun rute, dan borongan hanya di inspeksi dan kemas.
3. Jasa sterilisasi EO lewat persediaan bahan (sesuai catatan registry): ikut DPO bahan dan PPN masukan; hari stok 0. Celah PRD-22 (HARGA_RATA bagi nol bila bahan tanpa stok awal dan tanpa pembelian) tetap ada. Di skenario ini aman karena EO dibeli tiap bulan. Kandidat naik lapis yang sudah ditulis registry: jalur jasa luar di engine.
4. `CEK_KAP_UNIT` dan `KAP_JAM_L3` tidak menghitung shift cadangan. Di Februari lini celup tetap tampak lewat kapasitas unit walau shift tambahan sudah dibayar.
5. Cek pembanding aktual L3 berkatalog "Hanya bulan AKTUAL", tetapi rumusnya tidak menjaga status (sama dengan PRD-17/22). `CEK_JAM_LINI` bahkan tanpa catatan "Hanya bulan AKTUAL".
6. `KELOMPOK_GL` adalah atribut dimensi n (akun GL), AKTUAL; tidak diisi.

## PRD-25 (E2)

Yang sudah dikenal cukup dirujuk: rute dan shift tambahan pada `CEK_KAP_UNIT` (E2), cek pembanding aktual tidak dijaga status bulan, pembagi tanpa penjaga.
1. **BARU: `BULK_PER_PCS` membagi `RENDEMEN_BULK[p]` tanpa penjaga, dan hasilnya masuk ke laporan** lewat `RESEP[p, m=bahan baku bulk]`. Sabun batangan tidak memakai bulk.
   - Rendemen kosong berarti GALAT di resep, lalu merambat ke HPP dan neraca.
   - **Diakali dengan isian dan dicatat di sini:** sabun batangan diisi takaran 0 dan rendemen 1, sehingga bulk = 0 tepat. Nilai ini terlihat di Asumsi.
   - Usul: `JIKA(L3.PRD25.RENDEMEN_BULK[p], …, NOL)`.
   - Pola ini sama dengan `SIKLUS_PER_BOX` di PRD-24.
2. **BARU: `HARGA_PO` hanya berdimensi m, sedangkan `KEMASAN_PCS` berdimensi p.** Botol, pouch, dan refill dipaksa memakai satu harga kemasan primer.
   - Skenario mengisi kemasan dalam "unit setara" dengan harga 1.000 per unit setara.
   - Selain itu, satuan `HARGA_PO` tertulis Rp/kg untuk semua bahan, termasuk kemasan, label, dan karton yang dihitung per unit.
3. **BARU: `BERAT_BATANG_STD` tidak terhubung ke `NOODLE_PCS`.** Berat standar hanya dipakai di `CEK_BERAT_BATANG`. Akibatnya, mengubah berat batangan tidak mengubah resep noodle.
4. Turunan celah rute yang sudah dikenal:
   - memo `OUTPUT_JAM_LINI` ±1.430–1.500 pcs per jam, padahal kapasitas filling 600; pembilangnya ikut memuat sabun batangan yang tidak lewat filling;
   - `OUTPUT_JAM_LINI` juga membagi `JAM_MESIN[filling]` tanpa penjaga;
   - biaya tetap benar karena jam, energi, dan reject diisi hanya pada stasiun rute.

**Jumlah celah registry BARU: 3** (butir 1–3).

## PRD-26 (E2)

1. `CEK_REVISI = REVISI_KALI − REVISI_DITAGIH` tidak berpusat di nol. Labelnya "ditagih tidak melebihi terjadi", tetapi setiap revisi yang tidak ditagih membuat cek ini tidak nol, dan mesin menilainya. Usul: `MIN(NOL, REVISI_KALI − REVISI_DITAGIH)`.
2. Pembagi tanpa penjaga di baris yang masuk laporan, bukan memo: `KERTAS_PCS` (÷UP), `PLATE_PCS` (÷PCS_PER_JOB), `TINTA_PCS` (÷UP), `JAM_MESIN_CETAK` (÷LEMBAR_PER_JAM, ÷PCS_PER_JOB), dan `HARGA_JOB` (÷PCS_PER_JOB). Produk yang tidak dicetak, misalnya jasa finishing saja, akan menimbulkan galat yang merambat ke laba rugi. Di skenario ini celah tersebut tidak terpicu karena semua produk dicetak.
3. Pengisi engine memakai nama anggota tetap: `[s=cetak]`, `[s=uji dan kemas]`, `[m=kertas dan karton]`, `[m=plate]`, `[m=tinta]`, dan seterusnya. Kalau nama stasiun atau bahan di anggota.csv berbeda, isian itu tidak masuk ke engine tanpa galat. Mesin hanya memberi peringatan dan nilai 0. Jadi templat generik bergantung pada ejaan anggota.

Catatan, bukan galat:
- `HARGA_JOB` berdimensi p,c tetapi rumusnya hanya p, sehingga harga daftar sama untuk semua kanal.
- `JAM_MESIN_LAIN` dan `REJECT_LAIN` untuk stasiun bergolongan QC diabaikan oleh selektor.
- Jasa subkon lewat persediaan bahan; registry sudah mencatatnya sebagai kandidat naik lapis.

## PRD-61 (E2)

Semua di bawah ini celah **baru**.
1. **`PORSI_INTERNAL_PC` (penjualan ke pihak berelasi dalam grup) masuk ke `L2.E2.PORSI_INTERNAL`.** Engine membacanya sebagai penjualan antar-engine dalam paket, lalu mengeliminasinya.
   - Bukti: dengan porsi armada 30%, pendapatan turun 2,14 / 2,68 / 2,68 miliar dan beban pokok turun dengan jumlah persis sama, sehingga laba kotor tetap.
   - Akibat lain: piutang armada turun 30%, dan PPnBM tidak dipungut atas porsi itu. Penjualan ke pihak berelasi di luar entitas bukan eliminasi.
   - Penanganan: input dibiarkan kosong.
2. **Satuan campur di basis lapis umum dan engine.** Unit kendaraan dan suku cadang dijumlah sebagai "unit".
   - `L1.8.KIRIM_UNIT` per kanal dikalikan `IF_VOL_JUAL`. Di kanal dealer, 11.230 unit di Januari hampir semuanya suku cadang. Karena itu ongkos kirim hanya diisi untuk armada.
   - Pool mutu dan uji tipe berbasis VOL_OUTPUT. Di Januari, suku cadang menyerap 258 juta dari 265 juta, padahal suku cadang tidak diuji tipe. Biaya per suku cadang naik dan biaya per unit rakitan turun.
3. **`FSLI_20` dan `CEK_PERKAKAS_TERPULIH` tanpa penjaga status.**
   - Dengan `TERPULIH_AKT` kosong, memo penurunan nilai perkakas = seluruh nilai buku register: 59,5 miliar di Januari.
   - Akibatnya, memo bulan BP menyiratkan seluruh aset turun nilai. Masuk keluarga celah "cek pembanding aktual tidak dijaga status bulan", tetapi `FSLI_20` adalah baris peta pos, bukan CEK.
4. Peta pos perkakas (`FSLI_12` sampai `FSLI_14`, `PERKAKAS_PENY_UNIT`) memakai seluruh register aset dan penyusutan pabrik. Hasilnya hanya batas atas; registry sendiri sudah mencatatnya.

Celah yang sudah dikenal, hanya dirujuk: `CEK_KAP_UNIT` tidak mengenal rute dan shift tambahan (E2); cek pembanding aktual tidak dijaga status bulan.

## PRD-66 (E2)

1. **Borongan linting salah bagi ke produk.**
   - Engine memakai satu `TARIF_BORONG[s]` per stasiun. Registry L3 menyiasatinya dengan `TARIF_BORONG_LINTING`, yaitu tarif per produk dibobot output linting. Total upah borongan benar, tetapi `UPAH_VAR_PRODUK` membagi borongan ke semua produk menurut output linting.
   - Bukti, Januari: hanya kretek tangan yang dibayar borongan, tetapi kretek mesin menerima 89,5 juta dan rokok putih 18,2 juta. Kretek tangan hanya menerima 53,2 juta.
   - Akibatnya biaya per pak kretek mesin terlalu tinggi dan kretek tangan terlalu rendah. Ini masuk ke laporan lewat HPP per produk dan saldo barang jadi, walaupun jumlah total benar.
   - Usul: tarif borongan berdimensi p,s di engine.
2. **Biaya per pak, margin per pak, dan target NRV tidak memuat porsi lunas keluar.**
   - `BIAYA_PAK` memakai HPP_UNIT + RATA_JADI_PUNGUT, dan `CAD_TARGET` memakai dasar yang sama. Keduanya tidak memasukkan `BEBAN_CUKAI_KELUAR`.
   - Bukti: rokok putih memiliki MARGIN_PAK ±3.500, padahal margin sesudah cukai keluar (0,2 × 13.376 = 2.675) hanya ±850.
   - Karena itu NRV harus diisi bersih dari cukai yang masih dibayar saat keluar. Catatan registry tidak menyebut hal ini.
3. **Stasiun linting mencampur mesin dan tangan.**
   - `KAP_JAM_LINTING` hanya kapasitas mesin, tetapi `INPUT_STASIUN` kretek tangan ikut dijumlah di CEK_KAP_UNIT linting.
   - `HC_STASIUN` linting juga mencampur operator mesin dan pelinting.
   - Di skenario ini tidak menimbulkan angka salah karena kapasitas mesin jauh di atas volume. Tetapi cek kapasitas linting tidak bermakna untuk kretek tangan.
4. **Catatan `FSLI_13` usang.** Catatannya menyebut "saldo liabilitas belum ada baris engine", padahal engine sudah punya `L2.E2.LIAB_DISKON` (dengan HARI_LIAB_DISKON). Registry L3 tidak menautkannya.
5. **Satuan beberapa CEK L3 salah.** `CEK_BERAT_DAUN` (kg) dan `CEK_PITA_PAKAI` (keping) bersatuan Rp di registry.

Celah yang sudah dikenal dan hanya dirujuk: CEK_KAP_UNIT tanpa shift tambahan (E2); cek pembanding aktual tidak dijaga status; pembagi tanpa penjaga di pos memo (`TARIF_BORONG_LINTING`, `RACIKAN_PAK`, `KONVERSI_PAK`, `PORSI_MATANG_DAUN`); timing PPN hasil tembakau dibayar di muka belum dimodelkan (FSLI_17 memo, sudah ditulis registry).

## PRD-71 (E2)

**Baru: 4.**
1. **Peta pos beban pokok tidak lengkap.** `FSLI_2` hanya obat sendiri + lisensi. Beban pokok jasa maklon, beban cadangan usang, dan beban hak pengembalian tidak punya peta pos; piutang bruto engine (rabat + retur) juga tidak.
   - Bukti Januari: `L1.15.HPP` − (FSLI_2 + FSLI_13 + FSLI_14 + FSLI_16) = 925,6 juta = HPP maklon 896,6 + beban usang 31,3 − hak kembali 2,3.
2. **`FSLI_13` berlabel "Beban riset dan pengembangan", tetapi engine membebankan `AMORT_PENGEMBANGAN` ke beban pokok** (`IF_HPP`). Workbook mengikuti engine.
3. **Catatan `REJECT_PS` tidak sesuai engine.** Catatan: yield di bawah standar menjadi beban kerugian produksi abnormal. Di engine, biaya reject menempel ke biaya per kotak (input > output). `AFKIR` hanya dari penghapusan kedaluwarsa, yang dipetakan `FSLI_14` sebagai kerugian produksi abnormal.
   - Bukti Februari: FSLI_14 = 21,6 juta, seluruhnya afkir kedaluwarsa (10,3 + 11,4), walau reject tercatat ±22 ribu kotak.
4. **`KURS_BEDA_MEMO` memakai harga bahan aktif termasuk bea masuk.** Bea dibayar rupiah saat impor, sehingga memo selisih kurs lebih besar sebesar tarif bea (5%).

Dirujuk saja, sudah dikenal: `PORSI_INTERNAL_C` dieliminasi sebagai penjualan antar-engine (PRD-61 no. 1). `FSLI_20`/`CEK_PENG_TERPULIH` dengan nilai terpulihkan kosong = seluruh nilai buku, 5,99 miliar di Januari (pola PRD-61 no. 3). Cek pembanding aktual tidak dijaga status bulan.

## PRD-02 (E3)

1. **KOEF_TURUN_KELAS.** Labelnya "porsi reject kemas dijual turun kelas", tetapi `masuk_ke` mengarah ke KOEF_IKUTAN, yaitu bagian dari **masuk tahap kemas**. Kalau diisi sebagai porsi dari reject (mis. 60%), CEK_REND menjadi negatif. Di skenario ini nilainya diisi sebagai bagian dari masuk tahap dan dijaga ≤ REJECT_KEMAS. Label atau rumusnya perlu diputuskan pemilik.
2. **LOSS_TAK_JELAS** membagi dengan KELUAR_AKTUAL tanpa penjaga nol, sehingga galat di setiap bulan BP.
3. **Pengisi dan minyak** masuk lewat RESEP_KELUAR (per kg jadi), jadi massanya tidak ikut rantai rendemen. Arti RESEP_PROTEIN ("protein per kg masuk tahap pertama") juga kabur kalau nilainya di bawah 1.
4. **REND_KUM dan REND_PROTEIN_KUM** punya rumus yang sama persis. Barisnya ganda.
5. **Energi jenis "uap"** ada sebagai anggota, tetapi tidak punya baris pemakaian lapis 3. Pemakaiannya diisi langsung di sel engine.
6. **Komponen per pak** di Unit Economics tidak berjumlah sama dengan BIAYA_UNIT. Kredit produk ikutan tidak punya baris per pak, dan BIAYA_UNIT memakai HPP rata-rata stok. Hal yang sama terjadi di PRD-01.

## PRD-05 (E3)

1. **Satuan bercampur.** HARGA_JAGUNG berlabel "per kg", BBM_DRYER "per kg basah", dan PORSI_FORMULA "kg/kg, per kg campuran". Sebaliknya, BIAYA_FORMULA berlabel "per ton campuran", HARGA_JUAL/BIAYA_UNIT "Rp/ton", dan KARUNG_TON, LISTRIK_*, UAP_TON, serta JAM_GILING "per ton". Baris AKTUAL juga bercampur kg dan ton. Skenario ini memakai ton secara konsisten: harga jagung diisi per ton dan porsi formula per ton per ton.
2. **KA_BAHAN.** Labelnya "kadar air bahan basah", tetapi `masuk_ke` mengarah ke REFAKSI_PCT, dan HARGA_BAHAN dibagi (1 − KA). Kalau diisi dengan kadar air penuh (mis. 17%), biaya per ton bahan naik ±20% dan formula menjadi berbasis bahan kering mutlak. Di skenario ini nilainya diisi sebagai **susut air sampai kadar simpan** (3–5%). Selain itu, REFAKSI_RP dan KA sama-sama mengoreksi kadar air. Arti keduanya perlu diputuskan pemilik.
3. **LAJU_PELET.** Baris ini masuk ke KAP_JAM tanpa dimensi produk, sedangkan jam mesin pelet per produk tidak punya baris lapis 3. Keselarasan jam = 1/laju dijaga manual di skenario.
4. **CEK_KAP_UNIT.** Cek ini membandingkan input dengan kapasitas **shift dasar** (KAP_BULAN memakai JAM_TERSEDIA, bukan JAM_EFEKTIF). Begitu shift cadangan terbuka, cek ini akan negatif walaupun CEK_KAP nol. Di skenario dasar tidak ada shift terbuka, jadi efek ini tidak terlihat.
   - Bukti dari kasus ubah "laju pelet 2,6": pada Februari–Maret, SHIFT_AKTIF pelet = 1 dan CEK_KAP = 0, tetapi CEK_KAP_UNIT = −67 / −125 ton.
   - Januari juga −38 ton, karena jam pelet produk lain tetap 1/3 sementara laju 2,6 (celah 3).
5. **Tidak ada baris lapis 3** untuk kapasitas tahap selain pelet, jam mesin campur/pelet/kemas, energi tahap campur dan kemas, biaya jual debu, penghapusan barang jadi, dan hari WIP. Semuanya diisi di sel engine.
6. **Pos memo yang tidak tersambung.** SELISIH_SHRINK_RP (fsli "Beban pokok – varians") dan SELISIH_FORMULA_RP (fsli "Barang dalam proses") hanya pos memo yang bernilai 0 di BP. Keduanya tidak tersambung ke HPP atau BDP.
7. **Pajak dan formula.**
   - Pakan ternak umumnya dibebaskan PPN, tetapi lapis umum tidak membebankan PPN masukan yang tak dapat dikreditkan ke biaya. Skenario ini memakai porsi kena PPN 1, sama dengan paket lain. Perlakuan pembebasan perlu diputuskan pemilik.
   - Batas gizi formula dan durabilitas pelet dinilai di luar BP, sesuai catatan registry.

## PRD-11 (E3)

1. **Tempering.** Gandum menyerap air, jadi rendemennya sebenarnya di atas 1. Tetapi CEK_REND = MIN(0, 1 − REND − KOEF) menandai rendemen > 1 sebagai salah, dan air hanya ada sebagai AKTUAL (AIR_AKTUAL). Di skenario ini REND_PECAH tepung diisi 1.
2. **LOSS_TAK_JELAS** membagi dengan GKG_AKTUAL tanpa penjaga nol, sehingga galat di setiap bulan BP. Pola ini sama dengan PRD-02.
3. **Satu anggota bahan "kemasan" untuk dua ukuran sak** (5 kg dan 25 kg). HARGA_KARUNG berlaku satu harga per sak untuk kedua produk, padahal ISI_SAK berbeda per produk.
4. **PPN.** Beras dibebaskan PPN, tetapi PORSI_KENA_PPN hanya ada per kanal. Di skenario ini porsinya didekati dengan bagian tepung di tiap kanal. PORSI_PPN_MASUKAN juga hanya satu angka (0,45), padahal gabah dari petani tidak ber-PPN.
5. **BIAYA_GKG** memakai ENERGI[p] semua tahap, bukan hanya tahap pengeringan. Untuk tepung, barisnya juga memakai bahan gabah (nol), jadi tidak bermakna.
6. **FSLI_3 dan FSLI_OVH** sama-sama memuat JUMLAH ENERGI, sehingga energi terpeta dua kali.
7. **SPREAD_GILING** membagi dengan rendemen tahap roller saja, bukan rendemen kumulatif. Labelnya kabur.
8. **KAP_JAM** tidak punya baris lapis 3. Di skenario ini KAP_JAM diisi kebalikan jam mesin per kg produk tercepat. Akibatnya CEK_KAP_UNIT tetap 0 di Maret, walaupun jam pengering melewati shift dasar. CEK_KAP_UNIT memakai jam shift dasar, bukan JAM_EFEKTIF. Basis kedua cek kapasitas itu perlu diputuskan pemilik.

## PRD-12 (E3)

1. **Satu bahan segar untuk empat produk.** HARGA_BAHAN_L3 dan RAFAKSI tidak berdimensi produk, dan anggota bahan hanya "bahan segar" dan "kemasan". Akibatnya umbi, kelapa, jagung, dan kacang dibeli dengan harga per kg yang sama. Di skenario ini harga jual disesuaikan supaya margin positif (pati Rp 18.500–19.000 per kg). Hal serupa berlaku untuk HARGA_KEMASAN (sak dan jeriken satu harga) dan HARGA_IKUTAN grade bawah (satu harga untuk semua produk).
2. **LOSS_EKSTRAKSI hanya memakai KOEF_AMPAS.** Zat utama yang tertinggal di bungkil (KOEF_BUNGKIL) tidak ikut, jadi loss minyak kasar terlalu kecil. Selain itu, label KOEF_AMPAS ("ampas dan bungkil") tumpang tindih dengan KOEF_BUNGKIL.
3. **KADAR_UTAMA wajib terisi untuk setiap produk.** LOSS_EKSTRAKSI membaginya tanpa penjaga, dan REND_EKSTRAKSI serta REND_KERING selalu berupa rumus. Akibatnya tidak ada produk yang bisa melewati tahap ekstraksi atau pengeringan, walaupun engine membaca "rendemen kosong" sebagai tahap yang tidak dilalui. Untuk minyak kasar, pengeringan diisi kecil (susut air 1%).
4. **LOSS_TAK_JELAS** membagi dengan BAHAN_AKTUAL tanpa penjaga nol, sehingga galat di setiap bulan BP (sama dengan PRD-02).
5. **Komponen per kg di Unit Economics menghitung kemasan dua kali.** BAHAN_UNIT menjumlah semua bahan termasuk kemasan, dan UPAH_KEMAS_KG menambah kemasan lagi. Tidak ada baris overhead per kg, sehingga komponen tidak berjumlah BIAYA_UNIT.
6. **Baris ganda.** BIAYA_GRADE sama persis dengan BIAYA_UNIT (= HPP_UNIT). HARGA_BERSIH hanya cermin HARGA_BAHAN. Keduanya dilebur di workbook.
7. **Listrik di pengeringan serta sortasi dan kemas,** dan KAP_JAM, tidak punya baris lapis 3. Nilainya diisi langsung di sel engine.
8. **Catatan engine:** KAP_BULAN memakai jam shift dasar saja, tanpa shift tambahan. Di Maret CEK_KAP_UNIT tetap nol hanya karena KAP_JAM diberi ruang.

## PRD-14 (E3)

1. **Rendemen kosong.** Catatan L2.E3.REND_PCT berbunyi "kosong = tahap tidak dilalui, rendemen penuh". Tetapi mesin (dan K-04) menghitung kosong sebagai 0, sehingga INPUT_STASIUN membagi nol di semua produk. Pengisi lapis 3 juga ikut bermasalah:
   - REND_KILN = REND_KLINKER_FISIK / (…) bernilai 0 untuk produk tanpa klinker;
   - LOSS_FINISH, REND_PACK, dan LOSS_MORTAR yang kosong meneruskan kosong.

   Akibatnya semua tahap yang tidak dilalui harus diisi 1.
2. **Label tertukar.** LOSS_FINISH dan LOSS_MORTAR berlabel susut, tetapi `masuk_ke` langsung REND_PCT, padahal LOSS_RAW lewat REND_RAW = 1 − LOSS_RAW. Di sini keduanya diisi rendemen (0,99 dan 0,985). Kalau diisi susut, rendemennya akan menjadi 1%.
3. **E3 tidak punya rute per produk.** Produk yang tidak melewati suatu tahap tetap mengalir di INPUT_STASIUN dan OUTPUT_STASIUN tahap itu. Ada tiga akibat:
   - CEK_KAP_UNIT negatif (lihat di atas);
   - CEK_MASSA dan CEK_MASSA_RANTAI ikut memuat arus semu;
   - upah BORONG akan membayar output semu, misalnya bata ringan dan mortar di pengantongan.

   Karena itu pengantongan memakai basis JAM.
4. **KANTONG_TON = 1 / ISI_SAK untuk semua p.** Semen curah dan bata ringan tidak berkantong, tetapi ISI_SAK kosong berarti bagi nol. Di sini dipakai satu segel muatan per 30 t untuk curah dan satu bungkus palet per 2 m3 untuk bata ringan, dengan harga kantong yang sama. CEK_SAK juga dinilai untuk curah dan bata ringan. ISI_SAK[mortar] dan ISI_SAK_MORTAR adalah dua isian untuk besaran yang sama.
5. **Semen untuk bata ringan dan mortar dimodelkan sebagai bahan beli** (HARGA_SEMEN_BATA). Tidak ada transfer internal dari semen produksi sendiri. Mortar memakai SEMEN_M3 dan PASIR_M3, yang berlabel per m3.
6. **Biaya tambang sendiri** (BIAYA_QUARRY) masuk sebagai harga beli bahan. Akibatnya biaya itu ikut utang usaha bahan, DPO, dan PPN masukan (porsi PPN masukan hanya satu angka). Selain itu, royalti atau iuran tambang dan provisi reklamasi tidak punya baris lapis 3, padahal blok engine untuk keduanya tersedia.
7. **FSLI_3 dan FSLI_4 identik** (JUMLAH ENERGI).
8. **CEK_FAKTOR_KLINKER memakai FAKTOR_KLINKER semen kantong** untuk seluruh semen, padahal faktor curah berbeda.
9. **Satuan campuran.** DA_TON membagi penyusutan dengan jumlah volume ton dan m3. Kiln berjalan terus, tetapi jam tersedia memakai hari kerja lapis 1, karena tidak ada kalender per tahap. KAP_JAM tidak punya baris lapis 3. Di skenario ini KAP_JAM diisi kebalikan jam mesin per unit tercepat.

## PRD-16 (E3)

1. **REND_PCT kosong.** Catatan registry berbunyi "kosong berarti tahap tidak dilalui produk itu dan dianggap rendemen penuh". Tetapi mesin menghitung kosong sebagai nol (MESIN.md, aritmetika), sehingga INPUT_STASIUN = VOL_PROD / PRODUK_HILIR membagi dengan nol.
   - Bukti: run pertama menghasilkan 33 galat "pembagian dengan nol" di INPUT_STASIUN, dan CEK_NERACA ikut GALAT.
   - Di skenario ini tahap yang tidak dilalui diisi 1. Akibatnya REND_MILL, REND_SLIT, dan REND_FAB terisi untuk produk yang tidak melaluinya.
2. **Arus semu di tahap yang tidak dilalui.** Dengan rendemen 1, INPUT_STASIUN dan OUTPUT_STASIUN tetap terisi untuk semua produk di semua tahap. Rumus yang menjumlah per tahap tanpa koefisien per produk ikut terkena:
   - CEK_KAP_UNIT menjumlah input semua produk.
   - UPAH_VARIABEL basis BORONG menjumlah OUTPUT_STASIUN semua produk. Bukti: dengan fabrikasi berbasis BORONG Rp 650 rb/t, upah borong menjadi Rp 261 jt, bukan sekitar Rp 30 jt, karena batang dan lembaran ikut dihitung. Karena itu fabrikasi memakai basis JAM.

   Perlu penanda "produk melalui tahap" atau koefisien per (p,s).
3. **KAP_JAM tidak punya baris lapis 3, dan CEK_KAP_UNIT memakai jam shift dasar**, bukan JAM_EFEKTIF. Pola ini sama dengan PRD-11. Di sini KAP_JAM diisi kebalikan jam mesin per ton dari produk yang melalui tahap itu.
4. **Lingkup kontrak per kanal, bukan per produk.** TERMIN_BULAN = semua PDPT_NETO kanal proyek. Akibatnya batang dan lembaran yang dijual ke kontraktor ikut dianggap tagihan kontrak fabrikasi, padahal label L3.PRD16.NILAI_KONTRAK berbunyi "kontrak proyek fabrikasi".
5. **Biaya pesanan mengikuti pengiriman, bukan progres.** Ini sudah tertulis di catatan registry. Akibatnya pendapatan progres masuk laba kotor tanpa biaya, sehingga laba kotor Januari tertekan (−292 jt) dan Februari–Maret terangkat (+336 / +380 jt).
6. **REWORK_PCT (ULANG_FAB) mengurangi pemakaian bahan** (PAKAI_STD × (1 − rework)). Tidak ada biaya kerja ulang yang menambah upah atau jam. Arti "pekerjaan ulang dan reject didaur ulang" perlu dipastikan pemilik.

## PRD-19 (E3)

1. **`L3.PRD19.JAM_MESIN_KERTAS = 1 / TON_JAM[p]` tanpa penjaga.** Karton gelombang tidak melalui mesin kertas, tetapi masuk_ke JAM_MESIN_UNIT[p, s=mesin kertas] berlaku untuk semua p.
   - Bukti: `python3 -I tulis_masukan.py --tanpa-tambal` menghasilkan galat "pembagian dengan nol" di JAM_MESIN_KERTAS[karton] tiap bulan. Galat itu bukan di pos memo: ia merambat, dan CEK_NERACA menjadi GALAT di ketiga bulan.
   - **Tambalan masukan (tercatat, bukan disembunyikan):** karton diberi KECEPATAN, LEBAR, dan GSM sama dengan kertas, tetapi FAKTOR_KAP = 1. Akibatnya TON_JAM karton 40.500, dan jam mesin kertas semu karton hanya 0,007 / 0,007 / 0,010 jam per bulan. Dampaknya ke alokasi overhead dapat diabaikan, tetapi tidak nol.
   - Perlu `JIKA(TON_JAM[p], 1/TON_JAM[p], NOL)` atau selektor produk di masuk_ke.
2. **FSLI tumpang tindih dan klasifikasi bahan bakar.**
   - FSLI_6 (semua persediaan bahan) sudah termasuk bahan bakar boiler, padahal FSLI_8 memisahkan persediaan bahan bakar. Saldo bahan bakar tersaji dua kali bila keduanya dipakai.
   - Bahan bakar boiler masuk lewat RESEP_KELUAR, sehingga ikut FSLI_2 "bahan baku", bukan FSLI_4 "energi".
3. **Kertas roll untuk converting tidak terhubung ke produksi kertas sendiri.** Karton membeli roll pada HARGA_ROLL seperti bahan luar. Karena itu tidak ada pemakaian kertas kemasan internal, tidak ada eliminasi, dan stok kertas tidak berkurang. Catatan registry menyebut harga transfer dan "kandidat naik lapis".
4. **RESEP_KERTAS "per ton masuk converting" masuk ke RESEP_MASUK, yang per ton masuk *tahap pertama*.** Hasilnya benar hanya karena tahap sebelum converting diisi rendemen 1 (bergantung pada celah PRD-16 no. 1). Kalau celah itu diperbaiki dengan arus nol, pemakaian kertas roll ikut berubah.

## PRD-45 (E3)

1. **`L3.PRD45.CEK_DILUSI` bertipe CEK, padahal nilainya memang tidak nol.**
   - Catatannya sendiri menyebut "selisih adalah dilusi". Baris ini juga menggandakan `DILUSI`.
   - Mesin menilainya sebagai cek (dinilai YA) dan melaporkan 100 kal/unit tiap bulan.
   - Usul: ubah ke RUMUS/MEMO atau hapus.
   - Baris ini tidak ditaruh di workbook.

Catatan, bukan celah:
- Royalti dihitung atas harga acuan tanpa koreksi kualitas.
- Kuota dan kapasitas angkut dibandingkan dengan ton jual, bukan ton digali atau diangkut.
- `UMUR_CADANGAN` memakai ton jual.

Ketiganya pilihan desain registry yang perlu dikonfirmasi pemilik.

## PRD-57 (E3)

1. **Dimensi ikutan E3 tanpa anggota.** Bila paket tidak mengisi anggota `b`, mesin memakai teks catatan registry L2.E3.IKUTAN sebagai anggota ("Diisi lapis khusus", "dinilai pada nilai realisasi neto").
   - Bukti: run pertama menghasilkan galat bagi nol di HARGA_RATA_IKUTAN, dan CEK_NERACA ikut GALAT di ketiga bulan.
   - Di sini kondensat diisi sebagai produk ikutan. Paket E3 tanpa produk ikutan butuh penanda "tanpa anggota".
2. **CEK_KAP_UNIT menjumlah satuan alami berbeda.** Input tahap menjumlah bbl dan mmbtu, sedangkan KAP_JAM_FAS hanya satu angka. Akibatnya KAP_JAM_FAS diisi 450 "satuan gabungan per jam" supaya cek bermakna. Utilisasi tetap memakai jam fasilitas.
3. **KLAIM_DMO berdimensi (p,c), tetapi rumusnya hanya bergantung pada p.** Pengurang DMO ikut dikenakan ke kargo LNG ekspor. Perlu penanda jalur domestik.
4. **Volume engine adalah lifting hak, bukan produksi.** VOL_PROD engine = lifting hak + perubahan stok tangki, bukan produksi bagian entitas. Akibatnya:
   - biaya angkat, energi, jam fasilitas, dan utilisasi mengikuti hak (sekitar separuh produksi entitas);
   - BIAYA_SENDIRI, dasar tagihan mitra, juga hanya sebesar itu;
   - LIFTING_BOE membagi biaya ini dengan produksi boe penuh.
5. **Ambil-atau-bayar tidak mengalir ke buku.** TAGIHAN_TOP dan SALDO_TOP hanya memo, sedangkan liabilitasnya (L1.14.UM_PELANGGAN) dan kas dibatasi (L1.12.KAS_DIBATASI_LAIN) adalah isian lapis umum. Di skenario dasar keduanya diselaraskan dari hasil mesin. Bila asumsi gas atau provisi diubah, CEK_TOP_UM dan CEK_DANA tidak lagi nol sampai isian buku ikut diubah.
- **Dirujuk saja (dikenal):**
  - pembagi tanpa penjaga di pos memo (FIND_BOE; juga TARIF_DEPLESI dan ARO_BOE bila cadangan kosong);
  - cek pembanding aktual tidak dijaga status bulan;
  - Excel menulis 0 saat mesin galat bagi nol.
- **Bukan registry (alat):** `bangun_excel.py` belum mengenal `INDEKS_KUMULATIF`, dan `lengkapi` tidak menyusun baris kas dibatasi lapis umum. Keduanya ditangani di susunan paket.

## PRD-65 (E3)

1. **PITA_RATA membagi nol bila produk seluruhnya dilunasi saat keluar.** Penjaganya hanya KOSONG(PUNGUT_TARIF). Bukti: run pertama dengan PORSI_LUNAS_KELUAR bir = 1 menghasilkan galat "bagi nol" di L2.E3.PITA_RATA[bir], yang merambat sampai CEK_NERACA GALAT di ketiga bulan. Skenario memakai porsi 0,6 (bir sebagian berpita). Mode lunas-keluar penuh per golongan belum bisa dipakai.
2. **SUSUT_PENGUAPAN berlabel "per bulan pematangan", tetapi REND_PEMATANGAN = 1 − susut**, tidak dikalikan lama pematangan (HARI_MATANG). Spirit 90 hari dan bir 14 hari kena susut yang sama.
3. **Barang dalam proses berumur panjang memperbesar gejolak.** SALDO_WIP = BIAYA_PROD × HARI_WIP / HARI_KAL. Bila HARI_WIP jauh di atas 30 hari, perubahan produksi bulanan dikalikan beberapa kali di BIAYA_SELESAI. Bukti: run awal dengan pematangan anggur 60 dan spirit 90 hari memberi BIAYA_SELESAI Februari negatif (anggur −122,6 jt, spirit −202,1 jt) dan HPP per botol melompat 44,5 rb → 13,2 rb. Skenario memendekkan pematangan (30 hari).
4. **BIAYA_BOTOL dan MARGIN_BOTOL tidak memuat cukai lunas-keluar** (BEBAN_CUKAI_KELUAR); hanya cukai melekat. Margin bir per botol terlalu tinggi ±5.580 (60% × 9.300). Hal yang sama di CAD_TARGET: NRV dibandingkan dengan biaya tanpa cukai lunas-keluar.
5. **KEMASAN_KELUAR = jumlah penjualan semua produk × koefisien per kemasan.** Tidak ada koefisien per produk, padahal anggur dan spirit tidak memakai botol beredar. Skenario memakai koefisien rata-rata (botol 0,85 per botol terjual).
6. **Satuan produk ikutan dan rugi ganda.** KOEF_AMPAS dan KOEF_CO2 relatif terhadap input stasiun dalam setara botol, jadi HARGA_AMPAS dan HARGA_CO2 per setara botol, bukan per kg. Resep bahan dibagi YIELD_ALKOHOL sementara INPUT_UNIT sudah dibesarkan oleh REND_FERMENTASI, sehingga susut fermentasi bisa terhitung dua kali. Arti keduanya perlu dipastikan pemilik.
7. **BEA_ANGKUT bercatatan "pengali harga landed", tetapi engine membagi (1 − refaksi)**: 10% menjadi 11,1%.

Catatan (bukan galat): refund cukai barang musnah mengurangi CUKAI_JADI_SALDO penuh tetapi beban hanya (1 − refund); tidak ada baris piutang refund, jadi mesin memperlakukan refund sebagai kas masuk bulan itu lewat perubahan persediaan. Neraca tetap seimbang (diuji dengan refund 50%). Pool pemeliharaan bangunan berbasis LUAS menghasilkan galat ALOKASI bila LUAS_PRODUK kosong; LUAS_PRODUK tidak punya baris lapis 3 (pola temuan terbuka pembagi nol tanpa penjaga), jadi diisi di sel engine.

## PRD-80 (E3)

1. **Produk yang lewat unit tanpa diolah dihitung sebagai input unit (E3).** REND_UTAMA dan REND_PUPUK_P memberi rendemen penuh pada produk yang tidak memakai unit itu, sehingga INPUT_STASIUN memuat urea di unit utama dan produk kilang plus jasa olah di unit pupuk. Jam dan energi benar (bobotnya 0), tetapi CEK_KAP_UNIT negatif. Sejenis celah dikenal "CEK_KAP_UNIT tidak mengenal rute" (E2), kini juga di E3. Butuh penanda rute atau rendemen kosong = tidak lewat yang dihormati rumus L3.
2. **CEK_UMPAN_TAGIHAN membandingkan pemakaian (PAKAI_M) dengan volume tagihan pemasok.** Tagihan mengikuti pembelian (BELI_UNIT); selisih stok umpan akan tampil sebagai selisih.
3. **Ambil-atau-bayar hanya menghitung gas umpan.** GAS_DIAMBIL = PAKAI_M[gas umpan], padahal HARGA_GAS_USD berlaku untuk gas umpan dan gas bakar; gas bakar (energi) tidak ikut memenuhi minimum kontrak.
4. **Piutang kanal pemerintah satu DSO.** Catatan HARGA_PEM menyebut bagian HET dan bagian klaim subsidi punya hari tagih berbeda, tetapi lapis umum hanya punya L1.14.DSO per kanal.
5. **CEK_MASSA_GABUNGAN mengabaikan susut blending dan olah ulang.** Rumus memakai VOL_PROD (sesudah blending) dan loss terukur unit utama saja; susut tangki penerima (rendemen blending engine) dan REWORK akan tampil sebagai selisih neraca massa.
- **Dirujuk saja (dikenal):** pembagi tanpa penjaga di pos memo; cek pembanding aktual tidak dijaga status bulan; Excel menulis 0 saat mesin galat bagi nol.
- **Catatan, bukan celah:** katalis lama tidak dihapus saat katalis baru dipasang (AMORT_KAT memakai saldo awal + pasang dibagi umur sisa); umur sisa harus diisi ulang per bulan.

## PRD-06 (E4)

1. **Pembagi tanpa penjaga di pos memo lapis 3** (daftar di atas). FCR_TELUR dan AFKIR_PER_KG_TELUR selalu galat untuk flok broiler. FCR_HIDUP galat untuk layer dewasa.
2. **HDP.** Labelnya "butir per ekor hidup per hari", tetapi engine mengalikannya dengan ekor-hari **produktif** (FASE_PRODUKSI). Kalau diisi per ekor hidup, produksi telur terpotong dua kali. Di skenario ini HDP diisi per ekor produktif.
3. **NILAI_AFKIR_EKOR** memakai harga ayam afkir layer untuk semua flok, termasuk broiler dan pullet. Barisnya hanya bermakna untuk layer.
4. **PPN keluaran atas penjualan ekor culling** (L1.13.PPN_KELUARAN menambahkan PDPT_SAMPINGAN tanpa porsi kena PPN). Akibatnya PPN tetap timbul walau semua kanal diisi bebas PPN. Nilainya sekitar Rp 1,6 jt per bulan.
5. **Sekam dan litter** bukan pakan maupun OVK, tetapi hanya bisa diisi lewat OVK_EKOR_HARI.
6. **Flok kemitraan di kandang plasma.** Kandang plasma tidak punya anggota, jadi KANDANG_FLOK dikosongkan dan flok itu tidak ikut utilisasi maupun cek kapasitas.
7. **Bobot pada bulan ada chick-in.** Bobot seluruh flok diganti BOBOT_MASUK + ADG × hari × porsi bulan (sama dengan PRD-07). Panen broiler yang terjadi sepanjang bulan dinilai pada bobot akhir bulan, dan bobot itu bergantung pada panjang bulan.
8. **IP** tanpa pengali skala (sesuai catatan registry), jadi nilainya sekitar 0,03, bukan sekitar 300 seperti kebiasaan industri.

## OPS-43 (E5)

1. `JAM_OPERASI_HARI` (satuan jam/hari) mengisi `PUTARAN[t]` untuk semua tipe, padahal lapangan bersatuan m²-hari. Lapangan harus diisi 1; registry tidak menyatakannya.
2. `KETERSEDIAAN_FISIK` membagi jam turun dan jam hilang dengan hari jual × jam operasi satu unit. Untuk alat lebih dari satu unit, isian harus rata-rata per unit; registry tidak menyatakannya. Di skenario diisi per unit.
3. Truk timbang dan gerbang dihitung dari dua sumber (jam alat × truk per jam alat, dan m²-hari lapangan × truk per m²-hari). Barang yang dibongkar ke lapangan lalu keluar dengan truk terhitung dua kali, kecuali tafsirannya bongkar alat selalu langsung ke truk.
4. Diskon nota, klaim susut, dan hari belum bernota hanya menjangkau pendapatan kapasitas (tambat dan tumpuk), karena dasar engine `PDPT_NETO[t,c]`. Pendapatan bongkar muat (sekitar 70% pendapatan) tidak bisa didiskon dan tidak ikut aset kontrak.
5. `CEK_ANTREAN[t]` mengurangkan jam tunggu kapal dengan permintaan ditolak semua tipe (jam alat, m²-hari). Satuan bercampur; seharusnya hanya dermaga.
6. `F_TKBM` menyebut sewa alat, tetapi registry mencatat sewa alat belum punya baris. Upah TKBM masuk upah langsung dan dibagi ke tipe menurut jam orang, sehingga sebagian jatuh ke beban pokok dermaga dan lapangan; `HPP_Q[bongkar muat]` = 0.
7. Engine: `OKUPANSI_TOTAL` (dasar faktor serap) dan basis pool air menjumlah meter-jam, jam alat, dan m²-hari. Faktor serap didominasi lapangan. `MARGIN_T` per tipe tidak memasukkan pendapatan layanan, sehingga margin per jam alat negatif dan `MARGIN_PCT` alat bagi nol.

## OPS-48 (E5)

1. `L2.E5.PUNGUT` berdasar pendapatan kapasitas saja (kamar dan sewa ruang). Restoran, banquet, minibar dan laundry tidak dikenai pajak daerah dan service charge, padahal di hotel biasanya kena.
2. Pungutan tidak masuk `IF_DASAR_PIUTANG`: model menganggapnya diterima tunai saat ditagih walau korporat dan OTA bertermin 45 dan 30 hari. Piutang city ledger terlalu kecil, kas terlalu besar.
3. Service charge diperlakukan sebagai pungutan pihak ketiga yang disetor bulan berikutnya; di praktik dibagikan ke karyawan. Akunnya perlu diputuskan.
4. `JAMINAN_KEMBALI = JAMINAN_TERIMA - NOSHOW_TAGIH`, sehingga `SALDO_DEPOSIT` tidak pernah bergerak dari saldo pembuka. Bila `PORSI_JAMINAN` < `NOSHOW_PCT × NOSHOW_TAGIH_PCT`, deposit kembali menjadi negatif tanpa cek.
5. No-show: malam no-show tidak mengurangi malam terjual, sehingga pendapatan kamar penuh tetap diakui dan tagihan no-show ditambahkan lagi sebagai pendapatan lain (berpotensi dihitung dua kali).
6. Komisi kanal lewat `L1.8.KOMISI` = `PDPT_NETO[c] × KOMISI_PCT`, termasuk F&B dan minibar tamu OTA; catatan registry menyebut komisi atas kamar. Pos F7 (`F_AMENITI_KOMISI`) dan `BIAYA_OPS_KAMAR` memasukkan komisi ke beban pokok, padahal laporan membukukannya di beban penjualan.
7. `JAM_ORANG_KAMAR = JAM_SHIFT / KAMAR_PER_ATTENDANT[t]`: tipe yang kosong menjadi bagi nol. Registry tidak menyatakan isian ini wajib untuk ruang pertemuan.
8. Lapis umum: tidak ada jalur PPN masukan yang tidak dapat dikreditkan ke beban. Dengan porsi PPN masukan nol, PPN atas pembelian hilang dari model.
9. Engine (sama dengan OPS-43): `OKUPANSI_TOTAL` dan basis pool air menjumlah kamar-malam dan sesi, sehingga faktor serap didominasi kamar.

## OPS-51 (E5)

1. `SISWA_AWAL[c]` isian bulanan, tidak terhubung ke siswa aktif (`TERJUAL`) bulan lalu. Penyusun harus menyalin sendiri; tanpa itu keluar, lulus, dan ditolak tidak terbawa ke bulan berikut.
2. Uang pangkal dihitung dua kali di penagihan: `TARIF_EFEKTIF` memasukkan `UP_BULAN` untuk SEMUA siswa, tetapi `IF_DASAR_PIUTANG` hanya mengurangkan `DIAKUI_MUKA`, yang (GARIS_LURUS mode kohort) hanya mengamortisasi uang pangkal yang diterima di dalam horizon. Bagian uang pangkal siswa lama (sudah dibayar, ada di saldo pembuka `SALDO_MUKA`) ditagih lagi sebagai piutang SPP: sekitar Rp220 jt per bulan di skenario ini, dan diakui muka hanya Rp9–13 jt. Akibatnya `SALDO_MUKA` pembuka Rp3,75 M tidak pernah turun, sementara piutang dan kas terlalu besar. Tidak diakali dengan angka masukan.
3. Akibat celah 2: `F_SPP + F_PANGKAL` (Rp1,02–1,03 M) tidak sama dengan pendapatan kursi (Rp1,23–1,24 M); pos menurut fungsi tidak menjumlah ke laporan.
4. `UANG_PANGKAL_TERIMA = UANG_PANGKAL × SISWA_BARU` tidak dikurangi `POTONGAN_PCT` dan tidak mengikuti siswa baru yang ditolak karena kursi penuh (dasarnya siswa baru sebelum penjatahan kapasitas).
5. `CEK_KUOTA` memakai kursi tersedia dikurangi siswa lanjut, sehingga di bulan BP bernilai sisa kursi (mis. 22,68 di Januari), bukan nol; ikut celah dikenal tentang cek pembanding aktual.
6. `GURU_FTE = L1.9.HC[k=LANGSUNG]` juga menghitung pengasuh asrama (SDM langsung yang sama), sehingga `SISWA_PER_GURU` terlalu kecil. Registry tidak memisahkan guru dari pengasuh.
7. Lapis umum: PPN per kanal, bukan per layanan; buku dan seragam koperasi tidak dapat dikenai PPN terpisah dari jasa pendidikan (sama dengan celah 8 OPS-48 untuk PPN masukan).

Celah dikenal (dirujuk saja): pembagi tanpa penjaga di pos memo; cek pembanding aktual tidak dijaga status bulan; Excel menulis 0 saat mesin galat bagi nol.

## OPS-55 (E5)

Yang sudah dikenal (cukup dirujuk): komisi kanal atas seluruh pendapatan kanal termasuk belanja dan venue (pola OPS-48 no. 6); pungutan hanya atas pendapatan kapasitas, jadi pajak restoran atas F&B tidak terjangkau (pola OPS-48 no. 1); `OKUPANSI_TOTAL` dan basis pool air menjumlah pengunjung dan slot.
Baru:
1. Tiket hangus dihitung dua kali. `TIKET_HANGUS` (→ `DEPOSIT_POTONG`) dan `TIKET_HANGUS_TERIMA` (→ `DEPOSIT_TERIMA`) dihitung dari `PDPT_KOTOR` yang sudah memuat tiket itu (di `TERJUAL`, ditagih dan dibayar). Hasilnya pendapatan lain dan penerimaan kas tambahan (Jan Rp66,1 jt). `SALDO_DEPOSIT` tidak pernah bergerak.
2. `MASA_TIKET_MUKA` berlabel "bulan dari pembelian sampai kunjungan", tetapi engine mengakui uang muka dengan `GARIS_LURUS` mulai bulan diterima. Tiket mestinya diakui saat dikunjungi (tertunda), bukan dibagi rata.
3. `MUKA_TERIMA` berdasar `PDPT_KOTOR` sebelum diskon dan klaim, dan memakai satu porsi untuk tiket dan venue. Dengan porsi tinggi dan diskon besar, uang muka diakui bisa melebihi tagihan tiket neto; `CEK_MUKA` tidak menangkapnya karena pembandingnya memuat pendapatan belanja.
4. Satu wahana mewakili seluruh taman: `KAP_WAHANA_JAM`, `SIKLUS_JAM`, `PENUMPANG_SIKLUS`, `JAM_OPERASI_WAHANA`, `JAM_HENTI_WAHANA` tanpa dimensi. `CEK_KAP_WAHANA` membandingkan kuota harian dengan kemampuan satu wahana, dan `RASIO_HENTI` satu wahana dipakai sebagai klaim atas seluruh pendapatan tiket.
5. `JAM_ALAT_UNIT` dan `ENERGI_UNIT` tidak punya pengisi L3, padahal L3 mendeklarasikan energi listrik dan air dan jam operasi wahana. `LISTRIK_TETAP` dan `AIR_TETAP` mengisi pool dasar, sehingga listrik dan air ada di dua jalur (energi langsung dan pool) tanpa batas yang dinyatakan.
6. Pajak hiburan (PBJT jasa hiburan) tidak punya baris L3; diisi langsung di `L2.E5.PUNGUT_PCT`. PPN merchandise tidak bisa dipisah karena `PORSI_KENA_PPN` hanya per kanal.
7. Pos F tidak menjumlah ke laporan: `F_HPP_FNB + F_BIAYA_TETAP` (Jan 2.031,9 jt) lebih kecil dari beban pokok laporan (2.666,1 jt). `F_BIAYA_TETAP` tidak memuat upah harian, SDM tidak langsung, staf operasi, kebersihan, mutu, asuransi, energi langsung, dan kimia; `UTILITAS_PEML` memakai pool penuh, bukan bagian yang diserap.
8. Unit economics mencampur venue ke per pengunjung: `MARGIN_PENGUNJUNG` dan `NOI_HARI` memakai `PDPT_NETO_KANAL` (termasuk venue). `NOI_HARI` = pendapatan per hari − biaya tetap per hari, tanpa biaya variabel, jadi bukan NOI.

## OPS-56 (E5)

Yang sudah dikenal (cukup dirujuk): pembagi tanpa penjaga di pos memo (`REVERSION`, juga `ATRIUM_INTENSITAS` bila ritel kosong); saldo pembuka tidak ikut `GARIS_LURUS` kohort (pola OPS-51 no. 2), di sini berlaku untuk `SALDO_MUKA` pembuka Rp1,9 M dan `SALDO_INSENTIF` pembuka Rp2,5 M yang tidak pernah turun.
Baru:
1. Properti investasi tanpa penyusutan. `SALDO_PROPERTI` hanya bertambah perolehan, sedangkan `PENYUSUTAN_PROPERTI` ("Penyusutan bangunan") dan `CEK_NILAI` memakai `POOL_PENY` dari register aset tetap tujuan PABRIK. Bangunan harus dipilih di salah satu tempat: di properti (tidak pernah disusutkan) atau di register (lalu `NILAI_PROPERTI`, `F_PROPERTI`, `IMPLIED_CAP` tidak memuatnya). Di keduanya, bangunan tercatat dua kali.
2. `M2_BARU` mencampur perjanjian baru dan perpanjangan, tetapi dipakai untuk luas tertunda serah terima (`M2_TUNDA`), kontribusi fit-out, deposit masuk penuh, dan komisi. Perpanjangan ikut menunda luas, dan deposit barunya diterima tanpa deposit lama dikembalikan (`DEPOSIT_KELUAR` hanya atas habis − diperpanjang), sehingga saldo jaminan menggelembung.
3. `BATAS_ZONA` (kebijakan batas tarif zona) bertipe AKTUAL, sehingga `CEK_BATAS_ZONA` tidak pernah dinilai di bulan rencana.
4. `CEK_ACUAN` bertipe CEK tetapi tidak dimaksudkan nol (catatannya: dasar target tarif rata-rata). Mesin menilainya dan bernilai tidak nol tiap bulan; mestinya memo.
5. `TOR_PER_M2` berdimensi t,c, tetapi omzet dan persen hanya per kategori. Di zona kantor (tanpa sewa efektif) nilainya omzet × persen penuh (kantor × anchor 102 rb, kantor × lini 350 rb per m²). Tidak dipakai `TOR_TARIF`, tetapi menyesatkan. Di workbook dilebur.
6. Label pos F tidak cocok dengan rumusnya: `F_PROPERTI` berlabel "Insentif sewa ditangguhkan" tetapi menjumlah nilai properti dan saldo insentif; `F_PIUTANG` berlabel "piutang dan cadangan" tetapi tanpa cadangan.
7. PPh final sewa tanah dan bangunan (atas bruto) tidak punya baris: L3 tanpa baris, `IF_PPH_FINAL_BEBAN` E5 nol. Paket dikenai PPh badan tarif umum.
8. Komisi agen sewa (`KOMISI_AGEN` → `BEBAN_JUAL_LAIN`) dibebankan sekaligus saat perjanjian atas nilai sewa seluruh masa, bukan biaya langsung awal yang ditangguhkan selama masa sewa. Maret: Rp601,8 jt (7% pendapatan).
9. Luas terisi tidak bergulir dari perjanjian: `M2_DIMINTA` diisi terpisah, dan luas baru, habis, serta diperpanjang hanya mengurangi lewat luas tertunda dan kosong. Konsistensi luas diminta dengan arus perjanjian tidak dicek.

## OPS-58 (E5)

Yang sudah dikenal cukup dirujuk: pembagi tanpa penjaga di pos memo (di sini tidak memicu galat); pola beda `UTANG_PPN` dan `UTANG_PPH` di `tb_rekon` seperti OPS-40 dan OPS-43.

Baru:
1. **Pool berbasis LUAS tanpa pengisi luas.** `BIAYA_MOBILISASI` (→ `POOL_PEML_BANG_DASAR`) dan `CAMP_KEAMANAN` (→ `POOL_KEBERSIHAN_DASAR`) dialokasikan menurut LUAS, tetapi tidak ada baris L3 yang mengisi `LUAS_UNIT`.
   - Bukti: sebelum `LUAS_UNIT` diisi, mesin galat bagi nol di `ALOKASI` dan `OVH_VAR_T`, dan `CEK_NERACA` = GALAT ketiga bulan.
   - Diatasi dengan isian engine langsung (luas lokasi sumur atau geladak), tanpa menyembunyikan apa pun.
   - Luas juga dasar yang janggal untuk biaya mobilisasi.
2. **Pendapatan mobilisasi tidak benar-benar ditangguhkan.** Catatan `PORSI_MOBILISASI_MUKA` dan label `F_LIAB_MOBILISASI` menyebut pendapatan mobilisasi ditangguhkan dan diakui sepanjang kontrak. Kenyataannya:
   - Seluruh `PDPT_KOTOR` kode pindah sudah diakui sebagai pendapatan di bulan hari pindah.
   - `TERIMA_MUKA` hanya kas di muka yang mengurangi dasar piutang secara garis lurus.
   - Layanan "mobilisasi diamortisasi" (q) dapat menagih mobilisasi lagi per hari rig, sehingga ada risiko dihitung dua kali.
3. **`F_KLAIM_DITOLAK` tidak ikut skenario harga.** Pos ini memakai `TARIF_LAYANAN_KONTRAK` tanpa faktor `SKEN_HARGA`, sedangkan `PDPT_LAYANAN` memakai `TARIF_LAYANAN_BP`. Memo pengurang tidak konsisten bila skenario harga diisi.
4. **`KETERSEDIAAN_TEKNIS` mengabaikan rig dalam perawatan besar.** Rumusnya hanya `HARI_TUTUP/HARI_KAL`, tanpa `UNIT_TUTUP`. Akibatnya Februari rig darat tampil 100% padahal 1 dari 4 rig sedang sertifikasi ulang.
5. **`CEK_KONTRAK_CUKUP` mencampur saldo dan arus.** Saldo hari kontrak tersisa dibandingkan dengan permintaan satu bulan, dan dijumlah lintas kelas rig. Kekurangan kontrak rig darat bisa tertutup surplus lepas pantai.
6. **Tarif layanan tidak membedakan kelas rig.** `TARIF_LAYANAN_KONTRAK` berdimensi q,c (engine `TARIF_LAYANAN[q,c]`), padahal volume layanan berasal dari kedua kelas rig. Katering dan sub-kontrak bertarif sama untuk darat dan lepas pantai.
7. **Satuan `HARGA_BAHAN_USD` keliru.** Tertulis "Rp/satuan", padahal isinya USD per satuan yang dikali kurs.

Catatan lain: `POTONGAN_HENTI_PCT` dihitung untuk semua kode tagih, tetapi hanya sel tarif operasi yang mengalir ke `DISKON_PCT`.

## OPS-75 (E5)

Yang sudah dikenal cukup dirujuk: cek pembanding aktual tidak dijaga status bulan. Baru:
1. **`SELISIH_TARIF_TUNDA` → `L2.E5.TARIF_SELISIH`.** Di engine baris ini adalah selisih sewa garis lurus: `SELISIH_SEWA` mengurangi dasar piutang dan menumpuk `SALDO_SEWA_GL`. Padahal selisih tarif akibat penundaan adalah dasar klaim kompensasi, bukan pengurang tagihan. Kalau diisi, kas tol berkurang tanpa klaim. Karena itu tidak diisi.
2. **`L2.E5.LALIN_PERIODE` menjumlah TERJUAL semua tipe, termasuk m²-hari ruang komersial.** `L3.OPS75.LALIN_TOTAL` justru mengecualikannya. Akibatnya Januari: lalu lintas tol 2.179.600 lawan 1.944.000 tanpa ruang komersial, jadi amortisasi hak tol sekitar 12% lebih besar.
3. **`BAGI_HASIL` = seluruh `PDPT_NETO_KANAL` × `PORSI_LALIN` × `PCT_BAGI`.** Bagi hasil tol ikut menghitung pendapatan aeronautika dan komersial. Dasarnya bukan pendapatan per perjanjian.
4. **`BUNGA_KAPITAL` berbasis `AWAL(SALDO_HAK[o])` utuh.** Basisnya bukan aset kualifikasian dalam pembangunan. Konsesi yang sudah beroperasi tetap mengkapitalisasi bunga atas seluruh haknya bila tarif diisi. Bagian yang dijamin (piutang) tidak ikut.
5. **`L2.E5.PORSI_GARIS_LURUS` tidak punya pengisi L3.** Catatan L3 juga tidak menyebut pilihan garis lurus.
6. **Klasifikasi arus kas tidak sejajar antarmodel.** Aset keuangan konsesi lewat `IF_ASET_OPS_LAIN` → modal kerja, jadi konstruksi model keuangan menjadi arus kas operasi. Konstruksi model takberwujud menjadi arus kas investasi (`IF_CAPEX_LAIN`). Di workbook aset keuangan disajikan tidak lancar, tetapi arus kasnya tetap operasi supaya sama dengan engine.
7. **`F_ADP` semua-atau-tidak per perjanjian.** Seluruh hak masuk ADP selama `SISA_LALIN` kosong. Bandara yang sudah berpendapatan aeronautika tetap tersaji sebagai aset dalam pengerjaan Rp330–360 M.
8. **Satuan cek kuantitas tertulis Rp:** `CEK_LALIN` dan `CEK_RENT_ROLL`.

## OPS-37 (E6)

1. **(baru) Jam awak bisa terbayar dua kali.** `L3.OPS37.JAM_AWAK_TRIP` masuk ke `JAM_ORANG_LAYANAN`, yang dihargai engine dengan `L1.9.TARIF_JAM_HARIAN` sebagai upah harian variabel. Padahal sopir sudah bergaji tetap lewat `SOPIR_PER_TRUK` → `AWAK_UNIT` → `UPAH_ARMADA`. Jam sopir bisa terbayar dua kali. Di skenario ini tarif jam diisi kecil (Rp12.000, dibaca sebagai uang makan dan lembur), dan pemilik perlu memutuskan artinya.
2. **(baru) Pembelian dan pelepasan truk tanpa harga di lapis khusus.** `PEMBELIAN_TRUK` dan `PELEPASAN_TRUK` hanya mengisi jumlah unit. Harga beli, umur, dan hasil lepas tidak punya baris L3, sehingga harus diisi langsung di engine. Pelepasan truk lama (di luar kelolaan engine) mengurangi unit tanpa nilai buku atau hasil jual.
3. **(baru) Muatan balik bisa terhitung dua kali di jarak.** Ada dua jalur untuk muatan balik: `ORDER_BALIK_PCT`, yang mengurangi porsi jarak kosong, dan trip kanal "muatan balik" di `VOL_TRIP`, yang menambah km bermuatan. Tidak ada cek yang menyelaraskan keduanya, jadi muatan balik bisa terhitung dua kali di jarak.
4. Tiga CEK lapis khusus hanya bermakna di bulan AKTUAL dan tidak bisa diuji di skenario BP.

## OPS-38 (E6)

1. **(baru) Kaki ballast memakan bunker, tetapi tidak memakan waktu kapal.**
   - `HARI_LAYAR` (hanya kaki bermuatan) masuk ke `JARAK_LAYANAN`, dan `BALLAST_PCT` menaikkan `JARAK_TOTAL`, sehingga bunker ikut naik. Tetapi `HARI_VOYAGE`, yang menjadi dasar `LAYANAN_HARI`, `HARI_JALAN`, dan `KAP_LAYANAN`, tidak memuat hari ballast.
   - Bukti, tug dan tongkang Januari: hari layar total 253 terdiri dari 139 hari bermuatan dan 114 hari ballast. Hari voyage 272, unit-hari siap 305. Waktu fisik yang sebenarnya dibutuhkan 272 + 114 = 386 hari, melebihi 305, tetapi `CEK_KAP` tetap 0.
   - Akibatnya utilisasi, kapasitas, TCE per hari, dan faktor serap terlalu optimistis untuk kelas dengan ballast besar.
2. **(baru) Sewa berjangka tetap menanggung bunker.** Konsumsi bunker dihitung per kelas dari seluruh hari layar, tanpa penanda kanal "bunker ditanggung penyewa". Biaya pelabuhan bisa dikosongkan per kanal, tetapi bunker tidak bisa. Contoh: `BBM_VOYAGE` sewa berjangka kontainer Rp0,7 M per voyage. Di skenario ini tarif sewa diisi all-in.
3. **(baru) Laytime kosong dibaca nol.** Untuk sewa berjangka (`JAM_IZIN` kosong), `JAM_LEWAT_LAYTIME` sama dengan seluruh jam pelabuhan: 64 jam untuk tongkang dan 44 jam untuk kontainer. Rupiahnya nol karena tarif demurrage kosong, tetapi baris jam lewat menyesatkan.
4. **(baru, kecil) `PENY_HARI` bergantung pada nama anggota.** Rumusnya menyebut anggota pool `g=penyusutan armada` secara harfiah. Kalau nama anggota itu diganti, rumusnya gagal.
5. Kapal berlayar di hari libur hanya bisa diatur lewat `HARI_LIBUR_OPERASI`, yang diisi per bulan sama dengan `L1.1.HARI_LIBUR`. Kalender engine masih berbasis hari kerja. Ini catatan, bukan galat.
6. Empat CEK lapis khusus hanya bermakna di bulan AKTUAL dan tidak bisa diuji di skenario BP.

## PRD-60 (E7)

1. **BARU: `L3.PRD60.PORSI_INTERNAL_C` salah makna.**
   - Labelnya "porsi pendapatan dari pihak berelasi dalam grup", tetapi `masuk_ke` = `L2.E7.PORSI_INTERNAL`. Baris engine itu adalah porsi penjualan ke engine lain dalam paket.
   - Lapis umum mengeliminasinya dari pendapatan **dan** beban pokok (`L1.15.PENDAPATAN`/`HPP` dikurangi `L2.IF.PDPT_INTERNAL`), juga dari piutang dan PPN.
   - Di paket satu engine, mengisinya akan menghapus penjualan nyata ke pihak berelasi. Karena itu sengaja dikosongkan.
   - Usul: pisahkan baris memo pihak berelasi dari eliminasi antar-engine.
2. **BARU: saldo pembuka aset pengembangan tidak pernah diamortisasi.**
   - `AMORT_PENGEMBANGAN` = `GARIS_LURUS(KAPITAL_PENGEMBANGAN, …, PERIODE)` hanya menyusutkan kapitalisasi di dalam horizon. `AWAL(SALDO_PENGEMBANGAN)` tidak ikut.
   - Skenario ini memakai saldo pembuka 0, jadi angkanya tidak terdampak.
3. **BARU (catatan): `KOEF[i,m]` tidak berdimensi kontrak.**
   - Pekerjaan purna jual dan perawatan memakai koefisien bahan yang sama dengan produksi serial: per unit produksi dan integrasi = 1 kit, 1 set avionik, 4 suku cadang.
   - Akibatnya, `FSLI_8` (persediaan suku cadang) tidak benar-benar memisahkan bahan purna jual. Skenario menerima keterbatasan ini.
4. Celah yang sudah dikenal dan hanya dirujuk: pembagi tanpa penjaga di pos memo (`TARIF_JAM_MEMO` dibagi `JAM_ORANG_TOTAL`, `FSLI_19` dibagi `NILAI_EFEKTIF`; di skenario ini tidak nol); cek pembanding aktual tidak dijaga status bulan.

## OPS-50 (E8)

1. **Baru.** Pembagi tanpa penjaga di jalur `masuk_ke` (bukan memo): `KM_PER_PARAM` dan `JAM_SAMPLING_PARAM` (÷ sampel per order × parameter per sampel), `PORSI_QC` (÷ sampel per batch), `JAM_ANALIS_PARAM` dan `REAGEN_PER_PARAM` (÷ parameter per sampel), `HENTI_PCT` (÷ unit × jam operasi × hari kerja). Satu lini atau instrumen yang dibiarkan kosong membuat laporan galat. Bukti: menghapus `SAMPEL_PER_ORDER` kalibrasi alat saja → `CEK_NERACA` dan `LABA_BERSIH` GALAT ketiga bulan (783 sel galat). Skenario ini mengisi semua lini.
2. **Baru.** Sampel QC hanya menambah jam (`QC_PCT`), tidak menambah reagen dan jam instrumen; di laboratorium sampel QC ikut dianalisis. Biaya bahan dan beban alat terlalu kecil.
3. **Baru.** Jam sampling dan verifikasi masuk `JAM_UNIT`, sehingga `ULANG_PCT` dan `QC_PCT` juga menambah jam petugas sampling; pengulangan analisis tidak memerlukan sampling ulang.
4. **Baru.** `PENY_JAM_RUN` dan `PENY_SAMPEL` memakai seluruh penyusutan tujuan PABRIK (termasuk kendaraan dan hak guna gedung), bukan hanya instrumen; label "penyusutan instrumen" melebihi isinya (pos memo dan F4).
5. **Baru.** `ORDER_TOLAK` berlabel "order" tetapi bersatuan parameter (mengisi `TOLAK_UNIT`); `NILAI_TOLAK` konsisten dengan parameter, labelnya menyesatkan.
6. **Baru (lapis umum).** Porsi kena PPN hanya per kanal; klinik mitra membeli pemeriksaan klinik (bukan objek PPN) dan uji mikrobiologi (objek PPN) sekaligus, sehingga porsi 20% adalah taksiran campuran.
7. Dikenal: pembagi tanpa penjaga di pos memo (`BIAYA_INJEKSI`); cek pembanding aktual tidak dijaga status bulan; Excel menulis 0 saat mesin galat bagi nol.

## OPS-52 (E8)

1. **Baru.** Pembagi tanpa penjaga di jalur `masuk_ke`.
   - `FILL_RATE` membagi dengan `POS_KONTRAK[p,c] × HARI_KAL`, lalu mengalir ke `ORANG_BULAN` dan `PERMINTAAN`. Satu lini × klien tanpa posisi membuat laporan galat. Bukti: dengan 17 kombinasi saja, terjadi 21 galat dan `CEK_NERACA` GALAT ketiga bulan. Skenario ini terpaksa mengisi ke-24 kombinasi; 7 kombinasi kecil yang kurang lazim (mis. promotor di klien perkantoran) diisi hanya karena celah ini.
   - `BIAYA_REKRUT_ORANG` membagi dengan `DITERIMA_ORANG`, lalu mengalir ke `BIAYA_LAIN`. Bukti: pengemudi tanpa keluar dan tanpa penambahan → `CEK_NERACA` GALAT ketiga bulan.
2. **Baru.** `HC_PENGGANTI` menghitung tenaga harian persis dari jam yang dibutuhkan. Akibatnya `UTIL_TOTAL[pengganti]` selalu 1, `UTIL_PENENTU` ≥ 1, `FAKTOR_SERAP` selalu 1, dan kapasitas menganggur pool tidak pernah muncul; menganggur hanya tampak sebagai beban tenaga menganggur. `HC_PENGGANTI` juga tidak mengurangi tenaga pengganti bulanan (`PORSI_PERAN[pengganti]` > 0 menggandakan kapasitas).
3. **Baru.** Lembur:
   - `JAM_LEMBUR` hanya menambah kapasitas. Jam dibutuhkan tidak memuat permintaan lembur, dan lembur tertagih tidak menghasilkan pendapatan: `JAM_LEMBUR_TERTAGIH` hanya mengisi memo.
   - `L1.9.CEK_HC` tidak menghitung lembur. Kalau headcount dipasang agar `CEK_HC` = 0, jam lembur dibayar pasti menjadi jam menganggur.
4. **Baru (mirip celah E1 yang dikenal).** Kapasitas tenaga tetap memakai `JAM_SHIFT[r]` × (`HARI_KERJA` lapis umum − absen), sedangkan jam dibutuhkan memakai `JAM_PER_SHIFT[p]` × `SHIFT_PER_BULAN[p]`. Akibatnya:
   - shift per lini (mis. satpam 12 jam, pengemudi 9 jam) tidak masuk kapasitas;
   - shift per bulan harus diselaraskan tangan dengan hari kerja.
5. **Baru.** `CEK_FEE` membandingkan markup kontrak per lini × klien (atas biaya per orang kontrak) dengan `MARKUP_TENAGA` per lini (atas upah terserap). Basis dan dimensinya berbeda, sehingga tidak pernah nol, padahal bertipe CEK dan dinilai di bulan BP.
6. Dikenal:
   - cek pembanding aktual tidak dijaga status bulan (`CEK_ORANG_BULAN`, `CEK_THR`);
   - `UTANG_GAJI_BPJS` belum mencakup utang BPJS (sudah ditandai BELUM di registry);
   - Excel menulis 0 saat mesin galat bagi nol (tidak terjadi di skenario ini).

## OPS-53 (E8)

1. **Baru. Pembagi tanpa penjaga di jalur `masuk_ke`:** `POTONGAN_KPI_PCT` dibagi (`PDPT_KOTOR − DISKON`) dan mengisi `POTONGAN_SLA_PCT` di **semua** sel lingkup × lokasi.
   - Akibatnya, satu pasangan lingkup × lokasi yang tidak dilayani membuat laporan galat.
   - Bukti: menghapus luas taman × lokasi pabrik saja membuat `LABA_BERSIH` dan `CEK_NERACA` GALAT ketiga bulan (270 sel galat).
   - Skenario ini karena itu melayani semua 18 pasangan.
2. **Baru. Hari kerja untuk pos 24 jam:** `JAM_UNIT_LOKASI` memakai `L1.1.HARI_KERJA` (hari kalender − libur).
   - Pos keamanan 24 jam × 7 hari tetap dijaga di hari libur, jadi jam keamanan dan pos lain yang buka setiap hari terlalu kecil.
   - Rumus `JAM_UNIT_LOKASI` tidak punya pilihan hari kalender.
3. **Baru. Dua satuan dalam satu dimensi:** `VOL_LAYANAN` menjumlah m² (kontrak) dan order (tambahan) di dimensi lingkup yang sama.
   - Pool lisensi berbasis `VOL_OUTPUT` membandingkan m² dengan order, sehingga pekerjaan tambahan hampir tidak menanggung pool itu.
   - `MATERIAL_PER_M2` memasukkan material pekerjaan tambahan ke pembilang, tetapi pembaginya hanya luas.
4. **Baru. CEK yang tidak nol menurut rancangan:** `CEK_MARGIN_LOKASI` bertipe CEK, tetapi catatannya sendiri menyatakan selisihnya wajar (tenaga dan kapasitas menganggur). Di workbook baris ini akan merah terus, maka tidak ditampilkan. Lebih cocok sebagai RUMUS rekonsiliasi.
5. **Baru.** Biaya per lokasi (`BIAYA_ORANG_LOKASI`, `BIAYA_LOKASI`, `PENY_LOKASI`, `JAM_RENCANA_LOKASI`) dibagi menurut volume ditagih. Order tanpa tagihan dan jam pos kosong tidak memengaruhi pembagian itu, dan jam pos kosong tidak mengurangi jam dibutuhkan.
6. **Baru (catatan).** Tarif = biaya dasar input × (1 + markup). Biaya dasar tidak terhubung ke biaya per unit model (`BIAYA_UNIT`), sehingga perubahan produktivitas atau upah tidak mengubah tarif.
7. **Dikenal:** pembagi tanpa penjaga di pos memo (`KEPATUHAN_PPM`); cek pembanding aktual tidak dijaga status bulan; Excel menulis 0 saat mesin galat bagi nol.

## OPS-39 (E1+E6)

1. **E6 tidak jalan tanpa armada dan awak sendiri,** padahal catatan `L3.OPS39.ARMADA` "aset sendiri kosong" dan `JAM_HANDLING` "engine armada
   tidak mengisi awak". Tanpa `AWAK_UNIT`: `UPAH_ARMADA`, `UPAH_VAR_ARMADA`, `ALOKASI`, `OVH_VAR_ARMADA` bagi nol, 123 galat, CEK_NERACA GALAT.
   Skenario memakai 8 pickup sendiri dengan 1 sopir.
2. **`L2.E6.HARI_JALAN` = VOL_SENDIRI_V / LAYANAN_HARI tanpa penjaga.** Moda 100% carrier tanpa `LAYANAN_HARI` → galat ke UTIL_ARMADA,
   FAKTOR_SERAP, IDLE, CEK_NERACA GALAT. Skenario mengisi `LAYANAN_HARI` = 1 di moda carrier (tanpa akibat angka).
3. **`L2.E1.DROP` = UNIT_KANAL / UKURAN_DROP tanpa penjaga** walau `PORSI_SENDIRI` = 0 (gudang jasa tidak mengirim). Tanpa isian: CEK_NERACA
   GALAT. Skenario mengisi `UKURAN_DROP`, `DROP_TRIP`, `KAP_MUAT` = 1 (biaya kirim 0).
4. **Overhead E6 hanya bisa jatuh ke moda berarmada sendiri** (basis HARI_ORANG, UNIT_HARI_SIAP, VOL_SENDIRI_V). Seluruh pool E6 dan 45% SDM
   bersama masuk ke pickup: `MARGIN_LAYANAN` pickup −129 rb / −345 rb / −106 rb per shipment, moda carrier tanpa overhead.
5. **`CEK_GP_FINAL` tidak bisa nol bila `BIAYA_TAMBAHAN` diisi:** final GP memuat surcharge, diskon, demurrage, overhead; GP penawaran hanya
   selisih rate. Bukti LCL Januari 39.000.000 = 140 × 150.000 + 90 × 200.000. (Tidak dinilai di bulan BP.)
6. **Pendapatan jasa E1 lewat `PDPT_SAMPINGAN` tanpa piutang dan tanpa kanal:** jasa 669 / 492 / 741 jt per bulan dianggap tunai (tidak masuk
   DSO, CKPN, komisi). PPN keluaran penuh atas PDPT_SAMPINGAN sudah tercatat (PRD-06).

Celah yang sudah dikenal, mengenai paket ini: baris FSLI mencampur dua engine (pola PRD-04 celah 2): `PENDAPATAN_FORWARDING` dan
`BIAYA_PIHAK_KETIGA` (huruf v dibaca di E6) kehilangan suku E1: Januari 6.197.236.672 = pendapatan 6.866.348.672 − jasa 669.112.000;
`BIAYA_PIHAK_KETIGA` = `BEBAN_CARRIER`. `BEBAN_TRUCKING_HANDLING` (v di E1, pickup lewat anggota tetap) benar. Baris FSLI tidak ditampilkan.
Pembagi tanpa penjaga di pos memo; cek pembanding aktual tidak dijaga status bulan; Excel menulis 0 saat mesin galat. `kerja/LINGKUP-L3-SISA.md`
tidak mengenai OPS-39 (lingkup huruf semua baris L3 sesuai).

## OPS-42 (E1+E6)

1. **Tabung beredar sebagai kelas armada E6 ikut unit-hari siap.** Tanpa isian `HARI_SERVIS` tabung = hari kerja (26/24/26, dipakai skenario):
   unit-hari siap tabung 104.000 / 95.040 / 109.720 masuk `UTIL_ARMADA` (0,00) dan basis tarif bengkel dan utilitas; `POOL_BENGKEL_GERAK`
   2,09 M per bulan (vs 6,0 jt), overhead 2,6 M ke tabung, laba bersih −2,28 / −2,41 / −2,32 M. `TRIP_PER_HARI` tabung diisi 1 karena
   `HARI_JALAN` tanpa penjaga (celah OPS-39 no. 2).
2. **Skenario volume dihitung dua kali di trip:** `TRIP_*` memakai `VOL_JUAL_BP` (sudah × (1+SKEN_VOL)), lalu `L2.E6.VOL_BP` mengalikan lagi.
   SKEN_VOL 10%: trip tangki industri Jan 212,07 (= 175,26 × 1,21); `CEK_VOLUME_E1_E6_BBM` −170.756 liter, `_GAS` −82.555 kg.
3. **`TRIP_BBM`/`TRIP_GAS` membagi `MUATAN_EFEKTIF` setiap segmen tanpa penjaga:** segmen tanpa BBM dan tanpa `ISI_PER_TRIP` → `TRIP_BBM` galat →
   CEK_NERACA GALAT (bukan pos memo). Skenario mengisi isi per trip semua segmen.
4. **`SUSUT_PCT_GABUNG` membagi `AWAL(STOK_UNIT)`:** produk dengan stok pembuka 0 (gas curah dinolkan) → galat → CEK_NERACA GALAT.
5. **`ASET_TABUNG_TRUK` hanya menjumlah register lapis umum** (`L1.11.NILAI_BUKU`), tidak memuat unit yang dibeli lewat E6 (`ASET_UNIT_SALDO`):
   Februari 15.864.166.667 lawan 17.418.687.500 bila truk dan tabung baru ikut. `MODAL_TERTANAM` ikut kurang.
6. **Deposit tabung pelanggan tanpa baris BP:** `DEPOSIT_TABUNG_GL` (akun Uang jaminan pelanggan, `K5_JAMINAN`) AKTUAL yang tidak dirujuk baris mana pun;
   tidak ada penggerak deposit × tabung di pelanggan. Juga: CEK lapis khusus bersatuan `Rp` padahal liter/kg/unit.

Celah dikenal yang mengenai paket ini (dirujuk saja): pembagi tanpa penjaga di pos memo; Excel menulis 0 saat mesin galat; cek pembanding aktual
tidak dijaga status bulan; `L2.E1.DROP` tanpa penjaga (OPS-39 no. 3, skenario mengisi `UKURAN_DROP`, `DROP_TRIP`, `KAP_MUAT` = 1, biaya kirim E1 0);
sisi pembeli penjualan internal (PRD-04). Unit keluar tabung (`UNIT_LEPAS`) tidak menghapus register aset lama (tanpa `UNIT_LEPAS_KELOLA`): unit saja.

## PRD-04 (E2+E3)

1. **Baris lapis khusus E2 dibaca di lingkup E3 — SUDAH DIPERBAIKI DI MESIN (langkah 3b, MESIN.md §3.1).** Sebelumnya
   `HARGA_PO_E2, ONGKOS_E2, POTONGAN_E2, PORSI_POTONG_E2, SUSUT_TERIMA_E2` (m) dan `LOSS_ISI_E2, FLUSH_CIP_E2` (p) jatuh ke lingkup E3,
   sehingga `HARGA_LANDED_E2` dan `REJECT_ISI_E2` = 0 dan harga bahan E2 diisi sementara lewat `HARGA_USD`/`KURS`. Jalan sementara itu sudah
   dibuang: isian kembali di lapis khusus; `HARGA_LANDED_E2` gula 13.668 / 13.668 / 14.372, `REJECT_ISI_E2` teh 1,2%. Sisa baris yang masih
   salah lingkup di paket multi-engine lain: `kerja/LINGKUP-L3-SISA.md` (8 baris, PRD-15 dan PRD-20; PRD-04 tidak ada).
2. **Baris FSLI lapis khusus mencampur dua engine dalam satu baris.** `L3.PRD04.FSLI_1` = `JUMLAH_c(JUMLAH_p(E3...)) + JUMLAH_c(JUMLAH_p(E2...))`;
   mesin mengikat `p` ke satu lingkup per baris (E3), jadi suku E2 = 0. Bukti: FSLI_1 Januari 1.681.013.000 = penjualan E3 saja
   (704.326.400 + 976.686.600); penjualan E2 1.590.411.600 tidak ikut. Sama untuk FSLI_2 sampai FSLI_8. Baris FSLI tidak ditampilkan di workbook.
3. **Sisi pembeli penjualan internal tidak dimodelkan.** Tidak ada kanal transfer internal di DIMENSI kanal L3 dan tidak ada bahan E2 yang
   menerima susu dari E3, padahal eliminasi `L1.15.HPP = IF_HPP − PDPT_INTERNAL` dan `UTANG_BAHAN/PPN_MASUKAN = (IF_BELI − PDPT_INTERNAL)`
   menganggap pembelian internal sudah ada di beban pokok dan pembelian engine pembeli. Akibat di rekaan ini: laba kotor gabungan lebih tinggi
   sebesar penjualan internal, utang bahan dan PPN masukan lebih rendah sebesarnya (dikali tarif). Butuh baris registry yang menautkan
   `IF_PDPT_INTERNAL` ke pembelian engine pembeli.
4. Cek pembanding aktual (`CEK_PDPT_E2/E3`, `CEK_STOK_E2`, `CEK_LITER_BAGUS_E3`) tidak nol di bulan BP karena isian aktual kosong (celah yang
   sudah dikenal: tidak dijaga status bulan); tidak ditampilkan. `CEK_PADATAN` (memo) −677 / −577 / −799 kg karena padatan produk rekaan tidak
   disetel menutup neraca padatan; tidak ditampilkan.
5. Pembagi tanpa penjaga di pos memo (`*_UNIT_E2/E3` dibagi volume produksi): sudah dikenal; tidak ada galat di skenario ini (galat.csv hanya 7 peringatan BERIKUT).

## PRD-15 (E2+E3)

BARU (1):
1. **Upah variabel dan biaya shift tambahan milik satu engine ikut dibagi porsi biaya bersama.** `L2.E2/E3.UPAH_PRODUK` menjumlah ke
   `PORSI_BERSAMA × L1.9.BIAYA_SDM[LANGSUNG]`, dan `BIAYA_SDM[LANGSUNG]` memuat `L2.IF.UPAH_VARIABEL` semua engine (A-02). Bukti Februari:
   upah lini sanitasi 251,19 juta = 0,4 × 627,98 juta; shift tambahan press ubin 47,25 juta, 40% (18,9 juta) dibebankan ke produk sanitasi;
   upah variabel sanitasi 76,4 juta, 60% (45,8 juta) ke produk ubin. Paket satu engine tidak terkena (porsi 1).

Sudah dikenal, terlihat di paket ini: baris FSLI mencampur dua engine dengan huruf sama (FSLI_1 Januari = penjualan ubin saja 3.609.843.844;
FSLI_7 yang memakai huruf b dan p benar), sama dengan PRD-04 celah 2; `L1.8.KIRIM_UNIT` dikalikan volume campuran m² dan buah (Januari toko
bangunan 39.600 = 37.000 m² + 2.600 buah); laba antar-lini di persediaan tidak dieliminasi (di sini tidak nol: harga transfer 49.600 >
HPP ubin keramik 48.115–49.011; stok ubin di lini sanitasi Maret 453 m², selisih sekitar 0,3 juta); tidak ada baris registry yang menautkan
penjualan internal ke pembelian engine pembeli (PRD-04 celah 3; di sini ditutup lewat isian, kasus ubah 1 sengaja membuatnya tidak sama);
gugus AKTUAL `CEK_KUANTITAS_E2` salah lingkup (`kerja/LINGKUP-L3-SISA.md`); CEK_KAP_UNIT dan shift tambahan; cek pembanding aktual tidak
dijaga status bulan; pembagi tanpa penjaga di pos memo.

## PRD-20 (E2+E3)

BARU (1):
1. **`CEK_PDPT_E3` (dan `CEK_PDPT_E2` bila ada transfer) memakai harga bersih campuran dan seluruh pendapatan termasuk kanal transfer**, padahal
   catatan `KANAL_E3` menyatakan transfer tidak ditagih (tidak ada faktur). Di bulan AKTUAL, dengan volume faktur = volume pihak luar, cek tidak nol
   secara struktural. Bukti dari angka BP Januari: `HARGA_NETO` 7.042.421 = (1.799.272.800 + 1.610.076.897) / 484; 240 m³ faktur × 7.042.421 −
   3.409.349.697 = −1.719.168.698, padahal penjualan luar persis 240 × 7.496.970 = 1.799.272.800. Usul: pembanding pakai kanal non-internal
   (`PDPT_NETO × (1 − PORSI_INTERNAL)`). Hanya berpengaruh di bulan AKTUAL; tidak diuji dengan isian aktual.

Sudah dikenal, terlihat di paket ini: upah variabel dan shift tambahan satu engine ikut dibagi porsi bersama (PRD-15 celah 1; di sini Februari
shift komponen mebel 42 juta, 35% = 14,7 juta dibebankan ke papan); gugus AKTUAL `*_AKT_E2`/`CEK_KUANTITAS_E2` salah lingkup (`kerja/LINGKUP-L3-SISA.md`;
cek.csv menulis `CEK_KUANTITAS_E2` dengan indeks `p=papan kayu kering`); baris FSLI mencampur dua engine (PRD-04 celah 2); `CEK_KAP_UNIT` dan shift
tambahan; cek pembanding aktual tidak dijaga status bulan (`CEK_ALOKASI_E2/E3`, `CEK_PDPT_E2/E3`, `CEK_STOK_E2/E3` tidak nol di bulan BP, dinilai TIDAK);
pembagi tanpa penjaga di pos memo. `KELOMPOK_BAHAN_E2` sekarang terbaca di E2 (harga lem 39.394 = (38.000 + 1.000) / 0,99).

## PRD-47 (E2+E7)

1. **Harga beli elemen di kontrak tidak punya pengisi, dan catatan `L3.PRD47.ALIRAN` bertentangan dengan rumus.** ALIRAN menyuruh harga beli elemen
   di engine kontrak dibiarkan kosong, tetapi `HARGA_PASOK_*` memberi plant pendapatan internal yang lalu dieliminasi dari beban pokok
   (`L1.15.HPP = IF_HPP − PDPT_INTERNAL`), dan `CEK_ELIMINASI_INTERNAL` membandingkannya dengan `L2.E7.BELI_RP[elemen]`. Bukti (mesin, masukan
   tanpa baris `L2.E7.HARGA_LOKAL[m=elemen]`): `CEK_ELIMINASI_INTERNAL` = 1.029 / 1.486 / 1.754 jt, laba kotor 2.505 / 2.471 / 2.914 jt lawan
   1.692 / 1.399 / 1.602 jt (biaya elemen hilang dari laporan), POC infrastruktur 0,02/0,04 lawan 0,05/0,11. Di paket ini `L2.E7.HARGA_LOKAL[m=elemen]`
   diisi tangan sebesar `L2.E2.HPP_UNIT` hasil mesin (dibaca `tulis_masukan.py` dari keluaran putaran sebelumnya). Akibatnya di uji ubah yang menggeser
   HPP plant cek ini tidak nol (angka tetap cocok dengan mesin). Butuh baris registry `TRANSFER_* → L2.E7.HARGA_LOKAL[m=elemen]` dan ALIRAN diperbaiki.
2. **Nilai kontrak yang dihitung dari RAP mengambang tiap bulan.** RAP elemen = HPP per unit plant bulan berjalan, jadi `NILAI_KONTRAK_AWAL`
   kontrak infrastruktur (tanpa nilai langsung) 14.375 jt (Feb, bulan tanda tangan, = `KONTRAK_BARU`) lalu 14.619 jt (Mar) tanpa VO. `BUKU_PESANAN`
   Maret 12.703 jt tidak memuat kenaikan 243,6 jt itu, dan pendapatan POC ikut mengejar. Butuh nilai kontrak dibekukan di bulan tanda tangan.
3. **Upah variabel dan biaya shift satu engine dibagi ke engine lain.** `L1.9.UPAH_HARIAN[k=LANGSUNG] = L2.IF.UPAH_VARIABEL` (jumlah dua engine;
   Feb 198,9 jt = plant 144,5 + kontrak 54,4, termasuk shift tambahan pencetakan 47,7 jt), lalu dibagi `PORSI_BERSAMA`. Kontrak ikut memikul 30% shift
   plant (14,3 jt Februari) dan plant 70% upah variabel kru ereksi. Butuh upah variabel tiap engine dikeluarkan dari pembagian porsi bersama.
4. **Borongan stasiun E2 dihitung untuk produk yang tidak melewati stasiun itu.** `UPAH_VARIABEL` E2 = `OUTPUT_STASIUN[p,s: BASIS_UPAH=BORONG] × TARIF_BORONG[s]`
   untuk semua p; ready mix tercatat keluar dari pencetakan dan curing (`OUTPUT_STASIUN[ready mix, curing]` = 5.532 m3 Januari). Bila curing borongan
   25.000, ready mix kena ±138 jt/bulan upah yang tidak ada. Dihindari di data (borongan hanya di batching). Sejenis celah `CEK_KAP_UNIT` tanpa rute
   yang sudah dikenal, tetapi yang ini mengubah biaya, bukan hanya cek.
Celah dikenal yang mengenai paket ini: `CEK_KAP_UNIT` tanpa rute (pencetakan −5.284 unit Januari, karena ready mix ikut dihitung); cek pembanding aktual tidak dijaga status bulan.
`kerja/LINGKUP-L3-SISA.md` tidak memuat PRD-47; baris lapis khusus yang mencampur huruf dua engine (`PDPT_PRECAST`: p plant + r kontrak) dihitung benar.

## PRD-08 (E3+E4)

BARU:
1. **`LUAS_KOLAM` dipakai untuk dua hal** (registry L3): `TEBAR = LUAS_KOLAM × KEPADATAN` (→ `MASUK`) dan `masuk_ke L2.E4.LUAS_H` (basis alokasi LUAS).
   Bulan tanpa tebar harus diberi luas 0 (kepadatan 0 membuat `DOSIS_PERSIAPAN = PERSIAPAN_M2 / KEPADATAN` galat; uji: kepadatan intensif
   0/120/0 dengan luas tetap → `L1.15.CEK_NERACA` GALAT tiga bulan). Akibatnya pool berbasis LUAS (penyusutan tambak, pemeliharaan kolam)
   jatuh seluruhnya ke kohort yang menebar bulan itu (hasil.csv `L2.E4.ALOKASI[g=penyusutan tambak]`: Jan 23,2 juta semua ke tradisional,
   Feb 42,5 juta semua ke intensif, Mar semua ke ikan), dan bulan tanpa kohort menebar akan galat (`ALOKASI` dibagi `JUMLAH_h(LUAS_H)` = 0).
   Rekaan ini sengaja memberi satu kohort menebar per bulan. Butuh luas kolam terpakai terpisah dari luas tebar.
2. **Kuantitas transfer tidak ditautkan** (registry): `L2.E3.BELI_UNIT[m=* tambak sendiri]` dan `L2.E4.VOL_JUAL_BP[c=pabrik pengolahan sendiri]`
   dihitung terpisah; hanya `CEK_TRANSFER_*` yang menjaganya. Rekaan ini mengisi `PORSI_KANAL_PANEN` pabrik = kebutuhan bahan sendiri /
   `JUAL_P` dari jalan mesin sementara (`tulis_masukan.py`, presisi Decimal 34 digit). Bila berbeda (uji ubah kasus 1), eliminasi memakai sisi tambak
   sedangkan pembelian pabrik memakai sisi pabrik, sehingga utang bahan dan PPN masukan bergeser.
3. **Pembangkit, bukan registry: eliminasi internal ganda** di `susunan_multi.gabung` untuk engine yang daftar rangkanya sudah memuat
   `L1.0.NOL - L2.E<n>.IF_PDPT_INTERNAL` (E1, E4, E8, E9, E12: baris `INTERNAL`/`HPP_INTERNAL`), karena gabung menambah `ELIM` gabungan.
   Bukti: tanpa penyaring, banding 4314 dari 4338 (`L1.15.PENDAPATAN` Jan Excel 9.554 juta, mesin 12.129 juta; beda = `PDPT_INTERNAL`).
   Diatasi di `susunan_prd08.py` (spek E4 disaring); `susunan_multi.py` tidak diubah. Paket multi lain dengan engine itu kena hal yang sama.
Yang sudah dikenal, mengenai paket ini:
- `BEBAN_KERUGIAN_BIO` mencampur `JUMLAH_p` E4 dan E3 dalam satu baris L3: suku E3 (`AFKIR`) = 0 (Jan 196,6 juta = kematian 195,1 + susut 1,5;
  afkir pabrik 9,9 juta tidak ikut). Sama dengan PRD-04 celah 2 (MESIN.md §3.1). Tidak ditampilkan.
- `CEK_KAP_UNIT[pembekuan]` Feb −4.995 kg: tidak mengenal shift tambahan (sama dengan celah E2 yang dikenal, di E3).
- Cek pembanding aktual (`CEK_KOHORT_TUTUP`, `CEK_TERIMA`, `CEK_BIAYA_TAHAP`, `CEK_FCR`, `CEK_PAKAI_GL`, `CEK_MASSA`) tidak nol di bulan BP; tidak ditampilkan.
- `kerja/LINGKUP-L3-SISA.md`: tidak ada baris PRD-08.

## PRD-09 (E3+E4)

**BARU (1):**
1. **`L3.PRD09.BEBAN_PANEN_ANGKUT` tidak memakai `L1.1.IDX_UPAH` dan `L1.17.SKEN_UPAH`.** Engine membukukan upah borongan lewat `L2.E4.UPAH_VARIABEL`, yang dikali indeks upah. Baris L3 ber-FSLI "Beban pokok – panen dan angkut" ini tidak.
   - Bukti Januari (kenaikan upah 5%): borongan menurut L3 = 1.642.343 × 4 + 10.212.642 × 11,379 = 122,8 juta.
   - Bagian borongan di `UPAH_VARIABEL` = 231,79 − (4.884 + 559) × 18.000 × 1,05 = 128,9 juta.
   - Selisih 6,1 juta. Baris ini hanya ringkasan di Unit Economics, tidak masuk laporan.

**Sudah dikenal dan mengenai paket ini:**
- Kuantitas transfer tidak ditautkan registry (sama dengan PRD-08 celah 2).
  - Porsi kanal PKS sendiri diisi = `BELI_UNIT[TBS kebun sendiri]` / `JUAL_P` dari jalan mesin sementara (Decimal 34 digit).
  - Bila berbeda (uji ubah kasus 1), `CEK_TRANSFER_TBS` menyala.
- `UMUR` E4 dihitung ulang untuk seluruh blok pada bulan ada pokok masuk. Blok TBM Februari berumur 365 + 14 hari, bukan 571 hari. Ini tafsiran K-21 PRD-07. Tidak berdampak angka karena TBM tidak diamortisasi.
- Cek pembanding aktual tidak nol di bulan BP dan tidak ditampilkan: `CEK_CPO_SOUNDING`, `CEK_TBS_PKS`, `CEK_TBM_TM`, `CEK_PAKAI_GL`, `CEK_MASSA`.
- `kerja/LINGKUP-L3-SISA.md`: tidak ada baris PRD-09. Baris L3 lintas engine sudah dicocokkan tangan dengan hasil mesin bulan Januari: `BEBAN_PANEN_ANGKUT`, `PENDAPATAN_USAHA`, `PERS_TBS`, `DA_CPO_KG`.
- Celah PRD-08 nomor 1 (luas dipakai dua kali) tidak terjadi di sini, karena `LUAS_BLOK` terpisah dari `LUAS_TANAM`.

## PRD-10 (E3+E4)

1. **Populasi-hari menjumlah satuan berbeda.** Registry L3 menetapkan populasi tebu dalam hektare, karet dan kakao dalam pokok. Basis JAM_MESIN E4
   (`EKOR_HARI`: listrik, sanitasi, asuransi, `OVH_GERAK`) dan `UTIL_RATA` menjumlah keduanya. Bukti hasil.csv Jan `L2.E4.ALOKASI[g=listrik dan air kebun]`:
   tebu keprasan 400 ha 11.100 Rp, karet menghasilkan 1.200 ha 14,43 juta (28 lawan 12.025 Rp/ha). `UTIL_RATA` praktis hanya karet dan kakao.
2. **Sisip/tanam ke kohort yang sudah berisi mengulang umur seluruh kohort** (engine E4 `UMUR` = `UMUR_MASUK` + hari bila `MASUK` ≠ 0; `BOBOT` sama).
   Bukti: `L2.E4.UMUR[blok karet belum menghasilkan]` 931 → 134 hari di Februari (sisip 20 ha). Tidak berdampak di sini (porsi produktif 0, tanpa
   amortisasi), tetapi sisip di blok menghasilkan akan mengubah `SISA_HARI_PRODUKSI` dan amortisasi; tebu keprasan yang masuk ke kohort berbobot akan mengulang bobot.
3. **`PENOLONG_KG` berlabel "per kg masuk" tetapi `masuk_ke` `RESEP_KELUAR`** (dikali `VOL_PROD`, kg produk). Di sini diisi per kg produk
   (gula 0,02, karet 0,005); bila diisi per kg tebu masuk, pemakaian gula 13 kali lebih kecil dari maksudnya.
Yang sudah dikenal, mengenai paket ini (dirujuk saja):
- Rendemen kosong = 0 → tahap yang tidak dilalui diisi 1 (PRD-16 no. 1); `CEK_KAP_UNIT` negatif di 6 dari 7 tahap karena arus semu (PRD-16 no. 2, PRD-17);
  borongan dihindari karena sebab yang sama.
- Satu `PORSI_BERSAMA` juga membagi penyusutan pabrik ke kebun (OPS-62 no. 3); upah harian/borongan ikut dibagi porsi bersama (OPS-49 no. 2).
- Kuantitas transfer tidak ditautkan (PRD-08 no. 2). `kerja/LINGKUP-L3-SISA.md`: tidak ada baris PRD-10; `BEBAN_SADAP_PANEN` (huruf s E4 dan p E3
  dalam satu baris) dihitung benar di mesin (Jan 257,9 + 510,6 = 768,5 juta, diperiksa tangan).

## PRD-59 (E3+E4)

**BARU: 2.**
1. **Kohort yang menerima tanaman tiap bulan kehilangan umur dan volume.** Di E4, `UMUR` dan `BOBOT` direset ke nilai masuk setiap bulan `MASUK` ≠ 0. Akibatnya pohon yang ditanam bulan sebelumnya tidak menua dan tidak tumbuh.
   - Bukti: `UMUR[blok tanam muda]` 135,5 / 134,0 / 135,5 hari, padahal seharusnya naik sekitar 30 hari per bulan.
   - Dampak di rekaan ini kecil: blok muda pada biaya akumulasi, dan KG_HIDUP hanya memo.
   - Bila `PORSI_NW` blok yang terus ditanami diisi, nilai wajarnya jatuh setiap bulan tanam.
   - Butuh kohort per bulan tanam, atau umur/bobot rata-rata tertimbang.
2. **Upah borongan kebun (tebang dan tanam) ikut terbagi ke pabrik.** `L2.E4.UPAH_VARIABEL` masuk `L1.9.UPAH_HARIAN[LANGSUNG]`. Nilai ini lalu dibagi lagi ke engine lewat `PORSI_BERSAMA` (`UPAH_H` E4, `UPAH_PRODUK` E3).
   - Bukti, Januari: upah variabel E4 672 juta dari BIAYA_SDM LANGSUNG 2.103 juta; 15% darinya masuk biaya bibit dan chip.
   - Butuh upah variabel per engine yang tidak dibagi porsi bersama.

**Dikenal, mengenai paket ini:**
- REND_PCT kosong dihitung nol (PRD-16 no. 1): tahap yang tidak dilalui diisi 1 di sel engine.
- Kuantitas kayu transfer tidak ditautkan registry (PRD-08 no. 2).
- `FSLI_15/16/17` dan `CEK_PDPT_GL` mencampur huruf p E4 dan E3 dalam satu baris, sehingga suku E3 = 0. Bukti: FSLI_15 Januari 1,19 miliar tanpa chip 6,5 miliar (PRD-04 no. 2). Tidak ditampilkan.
- `CEK_KAP_UNIT` tidak mengenal shift tambahan; cek pembanding aktual tidak dijaga status bulan.
- `kerja/LINGKUP-L3-SISA.md`: tidak ada baris PRD-59.
- Pembangkit: AWAL dari baris TARIF (`HPP_UNIT`) butuh baris saldo awal di workbook. Ditambahkan di `susunan_prd59.py` (`SW(L2.E3.HPP_UNIT)`); berkas bersama tidak diubah.

## PRD-77 (E3+E5)

1. **Registry, `L3.PRD77.PERMINTAAN_KAPASITAS[c]` tanpa selektor kanal.** Permintaan kapasitas penuh disiarkan ke setiap kanal E5, termasuk
   kanal `konstruksi pembangkit` dari catatan registry; `TERJUAL` dibagi pro rata, jadi kapasitas terjual pembeli separuh. Bukti
   (`python3 -I tulis_masukan.py konstruksi`, dua kanal): `PERMINTAAN[kapasitas]` 66.960 MW-jam di kedua kanal, `TERJUAL` 33.480 masing-masing,
   `F_KAPASITAS` Januari 5.437.152.000 lawan 10.874.304.000 (satu kanal). **Jalan sementara (dicatat):** anggota kanal hanya pembeli;
   `PORSI_KANAL_KONSTRUKSI` diisi di kanal pembeli. Usul: `[t=kapasitas kontrak tersedia, c=pembeli...]` atau selektor kanal di masuk_ke.
2. **Registry, `LABA_KOTOR_KWH` dan `BIAYA_PER_KWH` (memo) memakai `L2.E5.IF_HPP` yang memuat beban konstruksi 9 / 6 / 12 M**, sedangkan
   `PDPT_USAHA` tanpa pendapatan konstruksi (dan tanpa bunga efektif bagian kapasitas dijamin). Laba kotor per kWh −61 / −90 / −95.
3. **Registry, denda ketersediaan hanya memotong bagian pendapatan.** `PENERIMAAN_KAPASITAS_DIJAMIN` = porsi dijamin × tarif dasar × indeks ×
   Σ TAGIH, tanpa `DENDA_KETERSEDIAAN_PCT`. Maret: denda 102.701.760 (1% × 10,27 M bagian pendapatan), penerimaan dijamin tetap
   15.405.264.000 (= 0,6 × 400.000 × 1,015 × 63.240). Perlu dikonfirmasi pemilik apakah denda perjanjian juga memotong bagian dijamin.
- **Pembangkit (bukan registry):** `susunan_multi` blok KONSESI menaruh aset keuangan konsesi (1,65 T) di aset lancar lain, berbeda dengan
  `E5.konsesi_luas` paket satu engine; dipindah ke aset tidak lancar secara lokal di `susunan_prd77.py` (jumlah aset tetap).
- **Catatan uji:** kasus ubah 6 dengan DSO 45 memberi `L1.15.ARUS_KAS_BERSIH` Februari −3,8e−6 (Excel, float) lawan 0 (mesin, Decimal) saat kas
  di batas minimum dua bulan; di atas toleransi 1e−6. Pembanding tidak dilonggarkan; kasus memakai DSO 35.
Sudah dikenal, hanya dirujuk: dimensi ikutan E3 tanpa anggota memberi galat di jalur beban pokok (PRD-57; di sini abu diisi sebagai produk
ikutan); hari kerja untuk pos 24 jam (OPS-53; di sini `HARI_LIBUR` kosong); `OKUPANSI_TOTAL` menjumlah satuan berbeda (MW-jam + kWh,
OPS-43/48); `BUNGA_KAPITAL` atas seluruh hak (OPS-75); `INDEKS_KUMULATIF` belum dikenal `bangun_excel.py` (ditulis berantai di susunan);
pembagi tanpa penjaga di pos memo; cek pembanding aktual tidak dijaga status bulan. `LINGKUP-L3-SISA.md` tidak memuat PRD-77; huruf `t`
E5 di `HENTI_TOTAL_PCT` (baris E3) terbaca benar.

## OPS-62 (E5+E6)

1. **Registry, `L3.OPS62.HARI_PIUTANG` salah urutan operasi:** `(F_PIUTANG × HARI_KAL) / F_JASA + F_MATERIAL`. Januari = 1.080.000.041,6
   (= F_MATERIAL 1.080.000.000 + 41,6 hari). Seharusnya `/ (F_JASA + F_MATERIAL)`. Memo; tidak ditampilkan.
2. **Registry, `F_ASET_SEL` dan `F_AMORT_KAPASITAS` menjumlah semua aset tetap**, bukan hanya lahan dan sel: Januari F_ASET_SEL 59,21 M = nilai buku
   sel 29,5 M + insinerator 26,53 M + kendaraan 0,49 M + kantor 0,29 M + ADP 2,4 M. Memo; amortisasi kapasitas tidak ditampilkan.
3. **Catatan desain:** satu `PORSI_BERSAMA` per engine berlaku juga untuk penyusutan aset pabrik (`L2.E6.POOL_PENY = PENY_TUJUAN[u=PABRIK] × PORSI`),
   jadi armada memikul 45% penyusutan sel penimbunan dan insinerator, padahal basis porsi di catatan registry adalah jam orang dan luas.
4. **Pembangkit (bukan registry):** (a) `susunan_multi.engine` tidak membawa `JUDUL` blok pilihan (KeyError 'Konsesi Fasilitas'); ditambal lokal di
   `susunan_ops62.py`. (b) `susunan_umum.ringkas_cek` menjumlah kolom Total saja, sehingga baris cek HITUNGAN yang jadi "tetap" (isian konstan)
   tidak ikut `Jumlah cek`; terlihat pada build pertama (`Jumlah cek = D58+SUM(H32:H57)`, cek porsi hanya di kolom D). Dihindari dengan membuat
   porsi bersama isian bulanan.
Sudah dikenal, hanya dirujuk: pembagi tanpa penjaga di pos memo; cek pembanding aktual tidak dijaga status bulan; Excel menulis 0 saat mesin galat
bagi nol; provisi penutupan memakai akun provisi pemeliharaan besar (catatan registry); material pulihan tanpa persediaan. `LINGKUP-L3-SISA.md`
tidak memuat OPS-62.

## OPS-79 (E5+E6)

1. **`CEK_JADWAL_KAPASITAS` menjumlah semua t dan v** dalam satu angka, padahal satuannya beda (tempat-km penumpang lawan ruang-km kendaraan).
   Bukti: varian tempat penumpang Februari 1.190 → kapasitas 6.664.000 < jadwal kapal penumpang 268 x 250 x 100 = 6.700.000, tetapi cek = 0
   karena sisa ruang kendaraan 972.000 − 804.000 menutupinya.
2. **Amortisasi docking terhitung dua kali di rincian per perjalanan:** `F_PENYUSUTAN` memuat `DOCKING_AMORT` dan `PERAWATAN_PER_PERJALANAN`
   menambah `F_PENYUSUTAN_PERAWATAN` (= `DOCKING_AMORT`). Januari 326,7 jt / 640 perjalanan = 510 rb per perjalanan masuk ke dua komponen.
3. **`POIN_BEREDAR_MODEL` berangkat dari `POIN_AWAL` bertipe AKTUAL**, bukan `AWAL(POIN_BEREDAR_MODEL)`: di bulan BP tidak bergulir.
   Januari 650.000, Februari 310.000 (bukan 960.000). Akibatnya `F_LIAB_LOYALITAS` hanya arus bulan itu.
4. **`TIKET_DIMUKA_NETO` memakai `PDPT_KOTOR` (sebelum potongan kelas).** Januari berjadwal 0,55 x 0,97 x 8,99 M = 4,796 M; atas tarif setelah
   potongan 4% = 4,604 M (selisih 192 jt). Perlu keputusan pemilik: dasar kotor atau neto.
Sudah dikenal, hanya dirujuk: pembagi tanpa penjaga di pos memo; cek pembanding aktual tidak dijaga status bulan; Excel menulis 0 saat mesin galat
bagi nol; satu `PORSI_BERSAMA` juga membagi penyusutan aset pabrik (terminal dan dermaga ikut ke `F_PENYUSUTAN` armada; OPS-62 catatan 3);
kompensasi penumpang di laba rugi lain (catatan registry); provisi memakai akun pemeliharaan besar; saldo pendapatan diterima di muka sebelum
horizon tidak diamortisasi (MESIN §4, saldo pembuka diisi nol). `LINGKUP-L3-SISA.md` tidak memuat OPS-79.

## OPS-49 (E5+E8)

1. **BARU (mesin): anggota hantu dari catatan DIMENSI.**
   - Catatan `L2.E5.KONSESI` (o) dan `L2.E5.JUDUL` (w) berbunyi "Anggota ditulis di lapis khusus; tiap anggota ...". Paket yang tidak mengisi o atau w di `anggota.csv` mendapat satu anggota bernama kalimat itu (MESIN.md §3.1 langkah 3 membuang butir "Tiap ...", tetapi tidak membuang butir pertama).
   - Bukti: `hasil.csv` OPS-49 memuat 171 sel `o=Anggota ditulis di lapis khusus` (OPS-48, satu engine: 147 sel). Nilainya 0.
   - Akibat di workbook multi-engine: ekspor `L2.E5.IF_ASET_TETAP_LAIN` dan `IF_BUNGA_DIKAPITALISASI` dirujuk lengkapi gabungan. Ekspor itu menjumlah baris konsesi berdimensi o, sehingga pembangkit meminta baris konsesi ditempatkan.
   - Penanganan: `susunan_ops49.py` menulis `L2.E5.BLOK_ASET_TETAP` dan `BLOK_BUNGA_KAP` sebagai 0 (blok konsesi tidak dipakai paket ini). Bila paket E5 multi-engine lain menghidupkan konsesi, pakai `MM.spek(E5, 'KONSESI')`.
2. **BARU (registry): upah harian dan borongan engine ikut dibagi porsi bersama.**
   - `L1.9.UPAH_HARIAN[k=LANGSUNG]` = `L2.IF.UPAH_VARIABEL` (jumlah kedua engine). Nilai itu masuk `BIAYA_SDM[LANGSUNG]`, lalu dibagi `PORSI_BERSAMA` ke kedua engine.
   - Akibat: jasa visite dokter (borongan E5, dari `L3.OPS49.JASA_VISITE`) dan jam perawat ruang intensif sebagian dibebankan ke engine layanan.
   - Bukti Januari: upah variabel E5 409,36 jt = 3.928 visite × 82.219 + 2.700 jam × 32.000. Sebesar 55% (225,1 jt) masuk upah terserap dan tenaga menganggur E8. Upah variabel E8 31,8 jt × 45% masuk E5. Total laporan benar; laba kotor per engine tidak.
3. **BARU (registry): orang langsung tidak dibagi per engine.**
   - E8 `HC_PERAN = L1.9.HC[LANGSUNG] × PORSI_PERAN`, dan `CEK_HC_PERAN` meminta jumlah porsi peran 100%.
   - E5 `JAM_ORANG_TERSEDIA` juga memakai seluruh `L1.9.HC[LANGSUNG]`.
   - Di skenario ini porsi peran layanan 46% (69 orang). Akibatnya cek batas operasi "Orang langsung tidak habis terbagi ke peran (layanan)" = 81 orang tiap bulan (perawat bangsal; peringatan, tidak masuk jumlah cek).
   - Jam tersedia E5 31.200 jam Januari = (150 + 6) × 8 × 25 hari, termasuk 69 orang layanan. Butuh porsi orang per engine.
4. **Pola sudah dikenal (PRD-04 no. 2), kasus baru: baris L3 mencampur huruf m dua engine.**
   - `BEBAN_OBAT_BMHP` = `JUMLAH_m(E8.PAKAI_RP) + JUMLAH_m(E5.PAKAI_RP)`. Mesin mengikat m ke lingkup E8, jadi suku E5 = 0.
   - Bukti Januari: 1.968.247.640 = bahan E8 saja (346,3 + 736,3 + 333,4 + 552,3 jt). Bahan E5 590,3 jt tidak ikut.
   - Sama untuk `PERSEDIAAN_OBAT` (1.537.190.277 = E8 saja).
   - `PENGURANG_KLAIM` (huruf c) benar karena nama penjamin di kedua engine sama: 473,96 jt = 142,63 + 331,33.
5. **Susunan (bukan registry): eliminasi ganda penjualan antar-engine E8 di workbook multi-engine.**
   - `susunan_e8.PENDAPATAN/BEBAN_POKOK` memuat `INTERNAL`/`HPP_INTERNAL` (−`IF_PDPT_INTERNAL`). `susunan_multi.gabung` menambah `ELIM_PDPT/ELIM_HPP` (−`L2.IF.PDPT_INTERNAL`) lagi.
   - Bukti: tanpa saringan, kasus ubah 2 cocok 4326 dari 4350. Pendapatan Januari Excel 10.349.770.340 lawan mesin 10.475.515.940; selisih 125,7 jt = penjualan internal E8.
   - Diatasi di `susunan_ops49.py` (baris itu dibuang dari spek E8). Pola sama ada di `susunan_e1/e4/e9/e12`. `susunan_multi.py` tidak diubah.
6. Sudah dikenal, cukup dirujuk: cek pembanding aktual tidak dijaga status bulan; pembagi tanpa penjaga di pos memo (tidak terjadi di skenario ini).

## OPS-44 (E6+E7)

1. **`JAM_OP_PLAN = VOL_BCM / PRODUKTIVITAS` tanpa penjaga** (baris operasi, bukan memo). Kombinasi kelas–jenis yang tidak dikerjakan: 12 galat, CEK_NERACA GALAT
   tiap bulan. Data mengisi `PRODUKTIVITAS` = 1 di kombinasi itu (volume 0).
2. **ALIRAN menyuruh bahan, sumber daya, pool, dan upah E7 kosong, tetapi E7 tidak jalan tanpanya.** (a) `HARGA_RATA` E7 = saldo/stok tanpa penjaga: material
   tanpa stok → CEK_NERACA GALAT. Data: stok pembuka 400 × 25 rb, tanpa pemakaian. (b) Tanpa sumber daya dan jam orang: `UTILISASI`, `HC_LAPANGAN`,
   `FAKTOR_SERAP` galat (27 galat), CEK_NERACA GALAT; `UPAH_PROYEK` 0 padahal `IF_SDM_DISERAP` E7 499 jt (porsi SDM langsung hilang dari beban).
   Catatan `PORSI_BERSAMA_E7` sendiri menyebut basis jam orang kontrak. Data: regu survei dan pengawas lapangan (bukan armada) dan pool lapangan kecil.
3. **`MOBIL_SISA` tidak konsisten dengan `BEBAN_MOBIL`.** BEBAN_MOBIL = BIAYA_MOBILISASI × EV/BAC tiap bulan (benar bila isian = total kontrak, `*`);
   MOBIL_SISA menambahkan BIAYA_MOBILISASI tiap bulan: kontrak utama 2.880 / 5.781 / 8.649 jt untuk biaya total 3.000 jt. Isian sekali di bulan bayar
   membuat beban hanya terakui sebulan. Mobilisasi dikapitalisasi juga tanpa akun neraca (memo): kas keluar mengikuti amortisasi. MOBIL_SISA tidak ditampilkan.
4. **Eskalasi solar menilai ulang seluruh nilai kontrak** (`NILAI_TARIF` → `NILAI_KONTRAK_LANGSUNG`): indeks Maret 1,04 → 1,08 menaikkan pendapatan Maret
   2.081 jt (19.773 lawan 17.692; kontrak utama +1.679 jt), padahal eskalasi atas volume Maret ±0,2 M. Sejenis PRD-47 celah 2: `BUKU_PESANAN` kontrak sewa alat
   Maret −313 jt.
5. **Alokasi biaya armada memakai EV yang memuat RAP alat sewa pihak ketiga.** Kontrak sewa alat (50% alat sewa) menerima 1.313 jt biaya armada Januari,
   sekitar dua kali porsi RAP alat sendirinya (±650 jt); kontrak utama kekurangan. Persentase penyelesaian dan pendapatan antar kontrak bergeser.
6. **`TOT_BCM` menjumlah volume per kelas alat:** pengupasan yang sama dihitung excavator, dump truck, dan alat bantu, dan batubara dihitung di coal getting
   dan hauling: 1,42 juta lawan volume fisik 0,56 juta (Januari). Semua biaya/margin per satuan dan `CEK_SURVEI`/`GAP_SURVEI` lawan survei bias.
7. **Catatan `L2.E6.HARGA`/ALIRAN lawan rumus `RAP_BIAYA_E7 → RAP_UPAH_UNIT`:** biaya armada rencana masuk "upah RAP" (label saja; BAC dan EAC konsisten). Catatan.
Celah dikenal yang mengenai paket ini: pembagi tanpa penjaga di pos memo (MARGIN_PCT); cek pembanding aktual tidak dijaga status bulan; Excel menulis 0 saat
mesin galat. Porsi bersama tunggal untuk SDM langsung dan penyusutan sama dengan PRD-47 celah 3. `kerja/LINGKUP-L3-SISA.md` tidak memuat OPS-44.

## OPS-63 (E7+E8)

1. **Registry: penjualan internal E8 tidak punya pasangan biaya di E7 (dan sebaliknya).** `PORSI_INTERNAL_E8/_E7` ada, tetapi tidak ada baris yang
   mengisi biaya pembeli (`HARGA_SUBKON`, `BIAYA_ENGINE_LAIN`, atau `HARGA_LOKAL` E7). Eliminasi registry (`L1.15.HPP = IF_HPP − PDPT_INTERNAL`,
   `UTANG_BAHAN = (IF_BELI − PDPT_INTERNAL) …`) menganggap biaya itu ada. Bukti (mesin, masukan tanpa baris `HARGA_SUBKON_E7`): beban pokok
   5.233 / 4.750 / 5.785 jt lawan 5.623 / 5.028 / 6.197 jt, laba kotor naik 34 / 111 / 250 jt, POC proyek 0,20/0,30/0,42 lawan 0,23/0,33/0,47,
   utang usaha turun 412 / 326 / 437 jt. Arah sebaliknya lebih buruk: E8 tidak punya baris pembelian jasa sama sekali, jadi penjualan proyek ke
   konsultan (kasus ubah 2) dieliminasi dari beban pokok dan utang tanpa biaya lawan. Di paket ini harga subkon diisi tangan dari hasil mesin;
   di uji ubah yang menggeser penjualan internal, peringatan `O63_SUBKON_INTERNAL` tidak nol (angka tetap cocok dengan mesin).
2. **Registry: pos lapis khusus tidak mengeliminasi penjualan antar-engine.** `FSLI_1` (jam), `PDPT_TOTAL_MEMO`, `HPP_TOTAL_MEMO`, dan `FSLI_5`
   (subkon) memuat penjualan/subkon internal. Bukti Januari: `FSLI_1+2+3+15` = 8.090.892.708 = Σ pendapatan engine sebelum eliminasi, sedangkan
   pendapatan laporan tanpa penagihan ulang dinas = 7.703.782.908; selisih 387.109.800 = `PDPT_INTERNAL`. `CEK_PDPT` (lawan GL konsolidasi) dan
   `CEK_SUBKON` (lawan faktur vendor, `FSLI_5` 443,0 jt, 387,1 jt di antaranya internal) akan selalu berselisih sebesar penjualan internal.
   Memo; ditampilkan di Unit Economics dengan judul "sebelum eliminasi antar-engine".
3. **Catatan desain:** penjualan kembali porsi agen hanya mengakui selisih harga sebagai pendapatan, dan piutang (`TAGIHAN`) dihitung dari
   pendapatan neto itu; tagihan bruto ke pelanggan dan utang ke prinsipal untuk porsi agen tidak tercatat (Januari perangkat 4 unit agen × 68 jt
   = 272 jt di luar neraca). Laba benar, neraca dan PPN keluaran bisa kurang saji bila faktur dibuat bruto.
Sudah dikenal, hanya dirujuk: orang langsung tidak dibagi per engine (`E8_HC_PERAN` 46 orang = tim proyek, peringatan; `CEK_JAM_ORANG` E7
memakai seluruh orang langsung; OPS-49 no. 3); upah konsultan lepas E8 (58,6 / 55,5 / 64,7 jt) ikut dibagi porsi bersama ke proyek (OPS-49 no. 2);
cek pembanding aktual tidak dijaga status bulan; akun pendapatan E7 bernama "jasa konstruksi". `LINGKUP-L3-SISA.md` tidak memuat OPS-63.

## OPS-70 (E1+E12)

1. **`L2.E12.HARGA_RATA` = (saldo blok + beli) / (stok awal + beli unit) tanpa penjaga.** Kanal AGEN tanpa blok kuota (marketplace) → bagi nol,
   GALAT merambat ke beban pokok dan `CEK_NERACA` GALAT tiga bulan. Bukti: `/tmp/o70exp` (masukan dengan `STOK_UNIT` E12 = 0): 2 galat
   (`HARGA_RATA` kedua kanal marketplace, Jan), CEK_NERACA = GALAT Jan–Mar. Skenario mengisi `STOK_UNIT` awal 1 unit bernilai 0 di dua kanal
   marketplace (tanpa akibat angka; ditulis di catatan workbook). Pola sama dengan celah E2 PRD-22, kini di E12. Usul: `JIKA(penyebut, …, NOL)`.
2. **Catatan `L3.OPS70.TARIF_ANGKUT_E1` "per paket", rumus `L2.E1.BIAYA_ANGKUT` per unit** (UNIT_KANAL × tarif). Skenario mengisi per unit.

Celah yang sudah dikenal, mengenai paket ini: baris lapis khusus yang menjumlah huruf c dari dua engine (pola PRD-04 celah 2):
`PDPT_NETO_TOTAL` Jan 5.369.837.055 = E1 saja (E12 5.777.660.000 hilang); `VOUCHER_SUBSIDI_TOTAL`, `BIAYA_PEMBAYARAN_TOTAL` kehilangan suku E12,
`RETUR_REFUND_TOTAL` kehilangan suku E1 (220.380.361); `LABA_KOTOR_PER_PESANAN` ikut salah. Tidak ditampilkan. Sisi pembeli penjualan internal
tidak dimodelkan (PRD-04 celah 3: beban iklan di ritel tidak ada). Nama baris E12 bernuansa perjalanan (TINJAUAN K23). `kerja/LINGKUP-L3-SISA.md`
tidak memuat OPS-70. Pembagi tanpa penjaga di memo; Excel menulis 0 saat mesin galat.

## OPS-78 (E3+E10)

1. **Registry E3, `HARGA_RATA_IKUTAN[b]` tanpa penjaga 0/0**, padahal DIMENSI L3 `IKUTAN_E3` hanya memberi "produk ikutan olah tidak dipakai". Run
   pertama: galat `L2.E3.HARGA_RATA_IKUTAN` Januari, `L1.15.CEK_NERACA` = GALAT tiga bulan. Stok pembuka tidak menolong (terjual habis bulan
   pertama). Diakali dengan endapan lumpur 0,2% di tahap pengolahan air, tanpa nilai jual (dicatat di `tulis_masukan.py`). Pola sama dengan celah 1 OPS-69 (E5).
2. **Catatan L3 `REND_PCT_E3` "kosong berarti tahap tidak dilalui dan dianggap rendemen penuh" tidak sesuai mesin:** kosong = 0, `INPUT_STASIUN`
   bagi nol. Bukti: tanpa `REND_PCT_E3[jasa sewa tangki, penerimaan]` → galat `L2.E3.INPUT_STASIUN` tiga bulan, `CEK_NERACA` = GALAT. Diisi 100%.
   Akibatnya semua produk tetap "lewat" semua tahap: `INPUT/OUTPUT_STASIUN[gas, terminal]` = 3,15 jt m3; `CEK_KAP_UNIT` menjumlah satuan campur
   dan upah borongan akan membayar volume yang hanya lewat, sehingga `TARIF_BORONG_E3` tidak diisi (terminal memakai basis JAM).
3. **Registry L3, `BIAYA_PASOKAN_RITEL` satu tarif campuran gas dan air** (VOL_DISTRIBUSI skalar): 3.034 Rp/m3 Januari, padahal HPP gas 4.444 dan air
   1.677. Memo `BIAYA_UNIT[o]` jadi salah arah: rumah tangga air 4.521, industri gas 3.303 (di bawah biaya gasnya). Total pasokan tetap = penjualan
   internal (laporan tidak terdampak). Memo.
4. **Registry L3, `CEK_VOL_ENGINE`** membandingkan `VOL_JUAL_BP` (ikut skenario volume) dengan `VOL_DISTRIBUSI` (tidak ikut): uji ubah kasus 7
   (volume +10%) menyalakan cek 1.924.500 m3 walau data konsisten; volume masuk jaringan juga harus diisi terpisah dari pasok (dua isian). Catatan.
Pembangkit (bukan registry): cek bersatuan selain Rp/unit/jam/satuan/hari/orang (di sini m3) tidak mendapat kolom Total, sehingga tidak ikut
`Jumlah cek`; di paket ini diatasi `TOTAL` di `susunan_ops78.py`. Paket lain dengan cek bersatuan kg/m3/pohon (misal PRD-08, PRD-59) belum diperiksa.
Sudah dikenal, hanya dirujuk: pembagi tanpa penjaga di pos memo; cek pembanding aktual tidak dijaga status bulan; Excel menulis 0 saat mesin galat bagi nol.

## OPS-69 (E5+E10)

1. **Registry E5, `HARGA_RATA[m]` tanpa penjaga 0/0** padahal DIMENSI L3 `BAHAN_E5` hanya memberi anggota "perlengkapan siaran tidak dipakai". Run
   pertama dengan stok pembuka 0: galat `L2.E5.HARGA_RATA` Januari, merambat ke `L1.15.CEK_NERACA` = GALAT tiga bulan. Diakali dengan stok diam
   50 unit (10 jt) di saldo awal, dicatat di `tulis_masukan.py`.
2. **Registry L3, `F_UTANG_PAJAK` = `L1.14.UTANG_LAIN`**, sama dengan `F_UTANG_HAK_SIAR`: dua pos FSLI bernilai sama (9.003 / 9.638 / 9.327 jt).
   Utang pajak lain seharusnya bukan utang usaha lain. Memo.
3. **Registry E10, `VOL_DISTRIBUSI` dipakai dua arti:** biaya pasokan dari engine lain (`BIAYA_PASOKAN`) dan susut jaringan lawan `VOL_TERTAGIH_TOTAL`.
   Di paket ini satuannya beda (paket lisensi lawan film pay-per-view): `SUSUT_JARINGAN` ≈ −15.513 satuan. Memo.
4. **Registry L3, `TAYANG_SESUAI_ORDER`** berlabel "porsi permintaan iklan yang ditolak" dan berumus `TOLAK_PCT`, berlawanan dengan namanya;
   `CEK_DETIK_TAYANG` bersatuan Rp padahal detik. Catatan.
5. **Catatan desain (tanpa bukti angka, dihindari di data):** `L1.8.KOMISI = L2.IF.PDPT_NETO[c] × KOMISI_PCT` memakai pendapatan sebelum eliminasi
   internal; `F_PDPT_LISENSI` juga memuat bagian internal.
Sudah dikenal, hanya dirujuk: pembagi tanpa penjaga di pos memo; cek pembanding aktual tidak dijaga status bulan; Excel menulis 0 saat mesin galat bagi nol.
Pembangkit: isian L3 per bulan yang diuji `KOSONG()` (`NILAI_PULIH_E5`, `SISA_TAYANG_E5`) harus masuk `KOSONG_SEL` (mekanisme yang sudah ada); tanpa itu
build pertama salah 17,6 M di `PENURUNAN_KONTEN` Januari. `LINGKUP-L3-SISA.md` tidak memuat OPS-69.

## OPS-76 (E5+E10)

1. **Pembangkit, blok E5 KONSESI + SEWA bersama** (pertama kali dipakai bersama): `E5_REKON_HAK` membandingkan hak saja, `E5_REKON_PROPERTI` dan
   `E5_REKON_CAPEX_PROPERTI` properti saja, dengan ekspor `IF_ASET_TETAP_LAIN`/`IF_CAPEX_LAIN` yang memuat keduanya. Build pertama: jumlah cek
   70,6 / 71,0 / 73,2 M (42,0 M = properti, 26,2 M = hak, 2,4 M = kewajiban hak Januari). Diganti di `susunan_ops76.py` dengan satu cek gabungan; berkas
   bersama tidak diubah. Paket lain yang memakai `MM.spek(E5M, 'KONSESI', 'SEWA')` akan kena hal yang sama.
2. **Registry L3, `PDPT_NETO_TOTAL`, `HPP_TOTAL`, `LABA_KOTOR` dan `F_PDPT_KAPASITAS` tanpa eliminasi internal:** `PDPT_NETO_TOTAL` 36.541,6 jt
   lawan pendapatan laporan 35.650,6 jt Januari (selisih 891 jt = penjualan internal); `HPP_TOTAL` 22.043,5 lawan 21.152,5 jt. Memo.
3. **Registry L3, `F_PIUTANG_PASCA` = `JUMLAH_c(L1.14.PIUTANG[c])`** menjumlah semua kanal (grosir, menara, interkoneksi) padahal berlabel
   pascabayar dan tumpang tindih dengan `F_PIUTANG_IC`: 33.709 jt lawan piutang pascabayar 4.566 jt Januari. Memo.
Catatan tanpa nomor celah: `F_UTANG_IC` = seluruh `L1.14.UTANG_LAIN` (15,6 M) sudah diakui di kolom catatan registry; `F_PIUTANG_DISTRIBUTOR`
hanya memo (piutang kanal prabayar di neraca 0).
Sudah dikenal, hanya dirujuk: pembagi tanpa penjaga di pos memo; cek pembanding aktual tidak dijaga status bulan; Excel menulis 0 saat mesin galat
bagi nol; `VOL_DISTRIBUSI` dua arti (OPS-69 celah 3). `LINGKUP-L3-SISA.md` tidak memuat OPS-76.

## PRD-72 (E5+E11)

1. **`L2.E11.BIAYA_M2` = BIAYA_ALOKASI / (UNIT_RENCANA × LUAS_JUAL) tanpa penjaga, di jalur beban pokok (bukan memo).** Pasangan
   proyek–tipe tanpa unit (rumah tapak tidak punya apartemen) memberi galat bagi nol yang merambat ke HPP dan neraca. Bukti (run pertama,
   rencana tapak hanya pasangan nyata): `galat.csv` 6 baris `BIAYA_M2 … pembagian dengan nol`, dan `L1.15.CEK_NERACA` = GALAT ketiga bulan.
   **Jalan sementara di masukan (dicatat di skrip):** pasangan kosong diisi 1 unit berharga nol (nilai jual relatif nol, biaya teralokasi nol).
   Efek samping: penyebut `PCT_TERJUAL` (dasar bunga proyek sepanjang waktu) dan `V_LUAS_JUAL`/`V_TINGKAT_JUAL` naik 2 unit per proyek.
   Perbaikan yang diusulkan: penjaga `JIKA(SAMA(UNIT_RENCANA,0),0,…)` di registry.
2. **Eliminasi penjualan internal salah bila pembeli mengkapitalisasi (properti investasi), bukan membeli bahan.** Registry mengurangkan
   `PDPT_INTERNAL` dari `L1.15.HPP`, dari dasar `UTANG_BAHAN` dan dari dasar `PPN_MASUKAN` (`IF_BELI − IF_PDPT_INTERNAL`). E5 di sini tidak
   membeli bahan dari E11; pembeliannya lewat `CAPEX_PROPERTI` (isian, tidak tertaut ke `IF_PDPT_INTERNAL`). Bukti:
   `L1.14.UTANG_BAHAN` = −357.695.850 / −341.785.145 / −616.784.091 (IF_BELI 164 / 154 / 148 juta < PDPT_INTERNAL 504 / 447 / 734 juta);
   beban pokok gabungan turun sebesar harga jual internal, bukan sebesar biaya E11; properti investasi tidak dikurangi laba internal.
   Ini varian celah 3 PRD-04 (sisi pembeli tidak dimodelkan) dengan akibat baru: utang usaha negatif. Tidak ditutup dengan angka.

## OPS-74 (E8+E10)

1. **Registry E10: pemeliharaan atas lisensi baru jatuh di kanal lisensi.** `PDPT_PEMELIHARAAN[o,c]` memakai `LIS_TERPASANG[o,c]` kanal yang sama; tidak ada jalur
   pindah basis terpasang ke kanal pemeliharaan. Bukti: `PDPT_PEMELIHARAAN[perpetual, lisensi perpetual]` 0 / 30 / 45 jt (4 × 450 jt × 20% / 12 di Februari).
2. **Registry E8: `UTANG_GAJI` = (`GAJI_BULANAN[LANGSUNG]` + upah variabel) × hari / hari kalender, di samping `L1.9.UTANG_GAJI[LANGSUNG]`** atas gaji yang sama,
   dan tanpa `PORSI_BERSAMA` (ikut gaji tenaga teknologi E10). Bukti Januari: gaji LANGSUNG 2.420 jt; `L2.E8.UTANG_GAJI` 241,8 jt dan `L1.9.UTANG_GAJI[LANGSUNG]` 322,4 jt.
   Diperiksa pemilik: apakah utang gaji jasa memang pos terpisah.
3. **Registry: tidak ada cek yang menautkan biaya pasokan engine pembeli dengan penjualan internal engine penjual.** Perluasan PRD-04 no. 3: di sini sisi pembeli
   ada (`L2.E10.BIAYA_PASOKAN`), tetapi kesamaannya hanya dari data. Bukti: kasus ubah 1 (internal E8 30% ≈ 761,8 jt Januari, pasokan 660 jt) jumlah cek tetap 0.
4. **Registry L3: `PDPT_NETO_TOTAL`, `HPP_TOTAL`, `LABA_KOTOR_PEL` sebelum eliminasi internal** (memo). Bukti Januari: `HPP_TOTAL` 9.520,5 jt lawan `L1.15.HPP` 9.012,7 jt (selisih 507,9 jt).
Sudah dikenal, hanya dirujuk: orang langsung tidak dibagi per engine (OPS-49 no. 3; peringatan "orang langsung tidak habis terbagi ke peran" 60,5 orang = tenaga
teknologi E10); `VOL_DISTRIBUSI` dua arti (OPS-69 no. 3; `SUSUT_JARINGAN` ≈ −9,07 jt satuan); pembagi tanpa penjaga di pos memo; cek pembanding aktual tidak
dijaga status bulan. Pembangkit (catatan, bukan registry): baris CEK yang statis nol dibuang, jadi `CEK_KEPEMILIKAN_KANAL` tidak tampil di workbook (juga OPS-69).

## OPS-68 (E8+E12)

1. **Eliminasi penjualan internal dari `L2.IF.BELI` membuat utang bahan negatif bila engine pembeli tidak mengekspor pembelian lewat IF_BELI.**
   `L1.14.UTANG_BAHAN = (L2.IF.BELI − L2.IF.PDPT_INTERNAL) × …`, dan `L1.13.PPN_MASUKAN` sama. Di sini pembeli internal adalah E12, yang
   `IF_BELI = L1.0.NOL` (pembelian blok lewat `IF_DASAR_PPN_MASUKAN` dan `UTANG_BIAYA`), jadi pengurangnya hanya mengenai bahan E8.
   Bukti (`/tmp/o68exp`, porsi internal 10%): `UTANG_BAHAN` −48,8 / 107,3 / −43,9 jt; `L2.IF.BELI` 189 / 209 / 226 jt lawan
   `PDPT_INTERNAL` 235 / 118 / 268 jt. Skenario dasar memakai 3% (utang bahan 126 / 204 / 155 jt, positif); uji ubah kasus 1 (10%)
   tetap cocok penuh Excel lawan mesin, tetapi neracanya memuat utang bahan negatif. Perluasan PRD-04 celah 3 (sisi pembeli tidak dimodelkan).

## OPS-73 (E10+E12)

1. **Registry E10, blok perangkat tanpa penjaga bagi nol:** `HARGA_RATA[v]`, `ALOK_PERANGKAT[o,v]` (SSP_PERANGKAT + SSP_BERULANG), `PENY_PERANGKAT[v]`
   (÷ UMUR_PERANGKAT). Lapis khusus OPS-73 tidak punya DIMENSI perangkat, jadi paket tanpa perangkat tetap harus mengisi anggota v. Bukti `/tmp/o73exp/k`
   (stok perangkat 0, SSP dan umur tidak diisi): 11 galat asal (`HARGA_RATA`, `PENY_PERANGKAT` Jan, `ALOK_PERANGKAT` 3 plan × 3 bulan), `CEK_NERACA` GALAT
   Jan–Mar. Skenario mengisi 1 unit bernilai 0, SSP 1, umur 1 (tanpa akibat angka). Sama polanya dengan E12 `HARGA_RATA` (celah OPS-70, juga diakali
   di sini: bukti `/tmp/o73exp/k2`, CEK_NERACA GALAT). Usul: `JIKA(penyebut, …, NOL)`.
2. **Registry L3, `HPP_TOTAL` = `E12.IF_HPP + E10.IF_HPP`** sebelum eliminasi internal: Jan 11.890,3 jt lawan beban pokok laporan 11.679,5 jt (selisih 210,8 jt
   = penjualan internal). Memo; label workbook menyebut "sebelum eliminasi".
3. **Catatan registry L3:** `BEBAN_PEMASARAN_TOTAL` (dasar `CAC_PER_PENGGUNA`) hanya beban jual engine, tanpa promosi lapis umum: Jan 1.422,7 jt lawan
   beban penjualan laporan 3.892,5 jt; CAC juga membagi beban promosi marketplace dengan pengguna baru langganan. Memo.
Sudah dikenal, hanya dirujuk: baris L3 yang menjumlah huruf c dua engine (`PDPT_NETO_TOTAL` Jan 7.027,4 jt = E12 saja, suku E10 14.728,7 jt hilang;
`ARPU_TOTAL`, `LABA_KOTOR_PER_PENGGUNA` ikut salah; tidak ditampilkan); `VOL_DISTRIBUSI` E10 dua arti (OPS-69 celah 3: `SUSUT_JARINGAN` tak bermakna; uji ubah
dengan voucher 0 memberi `SUSUT_PCT` GALAT di mesin, 0 di Excel); nama pool E12 bernuansa perjalanan; Excel menulis 0 saat mesin galat bagi nol.
`kerja/LINGKUP-L3-SISA.md` tidak memuat OPS-73.

## OPS-33 (E1+E2+E5)

Tidak ada. Kedua cacat sudah dikenal (MESIN.md §9.3). Yang baru hanya bukti bahwa galat tidak bisa dihindari dengan data, karena urutan pengikatan indeks di hitung.py terjadi sebelum saringan.
Des 2026: DITUTUP lewat peta `L3.OPS33.PRODUK_ASAL` (BP-SKEMA §16); celah baru paket ini di `backtest/OPS-33/CATATAN-PAKET.md`.
