# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-61 (pabrik perakitan kendaraan bermotor: unit rakitan dan suku cadang purna jual)

Paket: lapis 1 umum, engine E2 (manufaktur berbasis resep dan pusat kerja: rute produk, reject per pusat kerja, rework, shift tambahan, pool overhead dengan tarif kegiatan, penghapusan barang jadi, insentif dan retur terutang, hak pengembalian, PPnBM, garansi, cadangan usang, harga bahan dalam USD), lapis khusus PRD-61 (unit diserahkan per kanal, harga daftar, insentif dealer, kit terurai impor dengan bea masuk, garansi dan recall, memo peta pos dan efek kurs).
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ditetapkan; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03 dan PRD-24; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E2 dan PRD-61. "Unit" berarti satu kendaraan rakitan atau satu suku cadang; "stasiun" sama dengan pusat kerja; "jam" berarti jam mesin atau jam orang menurut konteks.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah unit (satu kendaraan rakitan atau satu suku cadang); bahan memakai satuannya sendiri (set komponen lokal, kit, unit suku cadang beli jadi, liter cat). Unit produk, unit bahan, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, nilai pabean kit, dan tarif jasa adalah harga **tanpa PPN**; harga jual juga tanpa PPnBM.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), tarif pool mengikuti kegiatan (K-29a), dan harga energi proses (K-28).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, tarif borongan (K-52), dan biaya per shift tambahan (K-22a).
- Tidak diindeks (nilai nominal bulan itu): harga jual per unit (K-10a), harga bahan lokal dan nilai pabean kit dalam USD (K-26), provisi garansi dan recall per unit (K-16b), ongkos kirim per unit, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL, K-10); harga jual daftar (SKEN_HARGA); harga bahan, termasuk kit sesudah dikonversi dengan kurs (SKEN_BAHAN; tidak mengubah harga jual); harga energi proses dan pool listrik pabrik, baik bagian dasar maupun bagian mengikuti kegiatan (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya per shift tambahan (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD (di paket ini hanya kit terurai impor, termasuk bea masuk) dikonversi dengan kurs bulan itu: 16.200 (Januari), 16.350 (Februari), 16.300 (Maret); lihat K-26. Tidak ada utang atau kas valas, jadi tidak ada laba (rugi) selisih kurs di laporan; selisih antara kurs bulan itu dan kurs pencatatan kit hanya memo (O.1). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E2.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Penjualan, pendapatan, dan pos penjualan engine

**K-10 Pengakuan pendapatan dan volume jual.** Pendapatan diakui pada bulan unit diserahkan ke dealer atau pembeli armada (kendali beralih saat berita acara serah). Tidak ada pendapatan diterima di muka, konsinyasi, atau kontrak menurut progres.
- Volume jual per produk × kanal = unit diserahkan ke kanal itu bulan itu, diisi langsung. Unit rakitan dijual ke dealer resmi dan penjualan armada; suku cadang purna jual hanya ke dealer resmi. Satu unit suku cadang dihitung sebagai satu unit, sama seperti satu unit kendaraan.
- Volume jual setelah skenario = volume jual × (1 + skenario volume). Angka inilah yang dipakai di semua kebijakan berikut (pendapatan, pengiriman K-40, target stok K-23, garansi K-16b, unit retur K-13b).
- Pendapatan kotor = volume jual setelah skenario × harga daftar setelah skenario (K-10a).

Input: L3.PRD61.VOL_JUAL_PC (mengisi L2.E2.VOL_JUAL; jangan mengisi L2.E2.VOL_JUAL).

**K-10a Harga daftar per produk × kanal.** Harga daftar per unit diisi langsung per produk × kanal, tanpa PPN dan tanpa PPnBM, dan tidak diindeks. Isian berperiode menimpa isian semua bulan (`*`) untuk bulan itu saja: di paket ini harga unit rakitan ke dealer resmi 198 juta di Januari–Februari dan 201 juta di Maret. Pasangan produk × kanal tanpa harga bernilai nol; di masukan ini pasangan itu (suku cadang ke penjualan armada) juga tanpa volume. Harga setelah skenario = harga daftar × (1 + skenario harga).
Input: L3.PRD61.HARGA_DAFTAR (mengisi L2.E2.HARGA; jangan mengisi L2.E2.HARGA).

**K-11 Insentif dealer dan potongan dagang.** Persen dari pendapatan kotor, **per produk × kanal**, dipotong dari harga transaksi. Mengurangi pendapatan, dasar PPN, dan dasar PPnBM. Isian berperiode menimpa `*`: insentif unit rakitan ke dealer resmi 5% di Januari dan 4% di Februari–Maret; unit rakitan ke penjualan armada 6%; suku cadang ke dealer resmi 8%. Bagian yang belum dikreditkan ke pembeli disajikan sebagai liabilitas (K-13a).
Input: L3.PRD61.INSENTIF_DEALER (mengisi L2.E2.DISKON_PCT; jangan mengisi L2.E2.DISKON_PCT).

**K-12 Klaim pelanggan.** Tidak ada klaim di paket ini (persen klaim kosong, nol).
Input: L2.E2.KLAIM_PCT (kosong).

**K-13 Retur penjualan.** Retur = persen retur produk × kanal × (pendapatan kotor − insentif), diakui pada bulan penjualan, mengurangi pendapatan, dasar PPN, dan dasar PPnBM bulan itu. Di paket ini retur hanya dari dealer resmi: unit rakitan 0,2% dan suku cadang 1,5%; penjualan armada tanpa retur. Barang retur **tidak** kembali ke persediaan dan tidak menambah produksi; beban pokok tetap dihitung dari volume yang dikirim (K-35). Bagian biaya barang retur yang diperkirakan dapat dipulihkan dicatat terpisah sebagai aset hak pengembalian (K-13b). Tidak ada biaya tarik atau musnah retur (beban penjualan khusus engine kosong).
Input: L3.PRD61.RETUR_DEALER (mengisi L2.E2.RETUR_PCT; jangan mengisi L2.E2.RETUR_PCT), L2.E2.BEBAN_JUAL_LAIN (kosong).

**K-13a Liabilitas insentif dan retur terutang, dengan tagihan bruto pasangannya.** Insentif dan retur sudah mengurangi pendapatan neto bulan penjualan (K-11, K-13); sebagian belum dikreditkan ke pembeli pada akhir bulan. Saldo dihitung ulang setiap bulan dari arus bulan itu (bukan mutasi dari saldo lalu), per produk:
- liabilitas insentif terutang = jumlah insentif produk itu (semua kanal) bulan itu × hari insentif terutang produk itu ÷ hari kalender bulan itu (unit rakitan 45 hari, suku cadang 30 hari);
- liabilitas retur terutang = jumlah retur produk itu (semua kanal) bulan itu × hari retur terutang produk itu ÷ hari kalender (30 hari untuk kedua produk);
- tagihan bruto atas insentif dan retur terutang (piutang usaha yang masih tercatat bruto sampai nota kredit terbit) = liabilitas insentif terutang + liabilitas retur terutang produk itu.

Ketiga saldo tidak memengaruhi laba dan tidak menimbulkan kas bersih: tagihan bruto masuk aset modal kerja (K-95) sebagai aset operasi lain engine, kedua liabilitas masuk liabilitas modal kerja (K-96) sebagai liabilitas operasi lain engine, dan nilainya sama besar. Tagihan bruto ini **di luar** piutang usaha per kanal (K-90), tidak termasuk PPN, dan tidak dicadangkan.
Input: L3.PRD61.HARI_INSENTIF (mengisi L2.E2.HARI_LIAB_DISKON; jangan mengisi L2.E2.HARI_LIAB_DISKON), L2.E2.HARI_LIAB_RETUR.
Saldo awal: L2.E2.LIAB_DISKON, L2.E2.LIAB_RETUR, L2.E2.PIUTANG_BRUTO.

**K-13b Aset hak pengembalian barang.** Per produk:
- unit retur = jumlah atas kanal dari (volume jual setelah skenario × persen retur kanal itu); unit boleh pecahan;
- aset hak pengembalian akhir bulan = unit retur × biaya per unit barang jadi bulan itu (K-35) × porsi barang retur yang dapat dipulihkan × hari retur terutang (K-13a) ÷ hari kalender bulan itu. Porsi dapat dipulihkan: unit rakitan 95%, suku cadang 80%;
- beban pokok – penyesuaian hak pengembalian = aset hak pengembalian bulan lalu (Januari: saldo pembuka) − aset hak pengembalian bulan itu. Kenaikan aset **mengurangi** beban pokok (angka negatif); penurunan menambahnya.

Aset ini masuk aset modal kerja sebagai aset operasi lain engine (K-95). Persediaan barang jadi dalam unit dan rupiah **tidak** berubah karenanya.
Input: L2.E2.HAK_KEMBALI_PCT, L2.E2.HARI_LIAB_RETUR.
Saldo awal: L2.E2.ASET_HAK.

**K-14 Pendapatan neto.** Per produk × kanal = kotor − insentif − klaim (nol) − retur. Inilah dasar piutang (K-90), PPN keluaran (K-80), PPnBM (K-16a), dan komisi (K-41). PPnBM tidak termasuk pendapatan.

**K-15 Penjualan afal dan reject.** Unit reject unit rakitan (input produksi K-21a − volume produksi K-23) dibuang tanpa nilai: porsi afal terjual dan harga afal kosong, sehingga penjualan produk sampingan nol. Biaya reject tidak dipisah: seluruh biaya produksi dibebankan ke unit bagus (K-35).
Input: L2.E2.GRADE2_PCT, L2.E2.NRV_GRADE2 (keduanya kosong).

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal + penjualan afal (nol). Tidak ada kanal internal: porsi penjualan ke engine lain dalam paket (satu angka per kanal, diisi langsung di engine; lapis khusus tidak lagi punya baris isian untuk ini) kosong, jadi tidak ada eliminasi dan seluruh penjualan kena PPnBM menurut K-16a.
Input: L2.E2.PORSI_INTERNAL (kosong).

**K-16a PPnBM dipungut dari pembeli.** PPnBM adalah pungutan: bukan pendapatan dan bukan beban. Hanya unit rakitan yang kena (tarif 15%); suku cadang tanpa tarif.
- Pungutan PPnBM per produk × kanal = pendapatan neto produk × kanal (K-14) × tarif PPnBM produk × (1 − porsi internal kanal; nol di paket ini).
- Utang PPnBM produk (belum disetor) = jumlah pungutan produk itu atas semua kanal × hari setor PPnBM produk (30 hari) ÷ hari kalender bulan itu.
- Piutang PPnBM dari pembeli = jumlah atas kanal dari (pungutan produk × kanal × hari piutang kanal itu, L1.14.DSO) ÷ hari kalender bulan itu. Piutang ini ditagih bersama faktur tetapi dicatat **terpisah** dari piutang usaha K-90, tanpa PPN dan tanpa cadangan kerugian.
- Kedua saldo dihitung ulang tiap bulan dari pungutan bulan itu. Utang PPnBM masuk liabilitas modal kerja, piutang PPnBM masuk aset modal kerja (aset dan liabilitas operasi lain engine, K-95, K-96). Perubahan keduanya hanya muncul di arus kas operasi lewat modal kerja.

PPnBM tidak masuk dasar PPN keluaran (K-80) dan tidak masuk dasar piutang usaha (K-90).
Input: L3.PRD61.PPNBM_TARIF_PRODUK (mengisi L2.E2.PPNBM_TARIF), L3.PRD61.HARI_SETOR_PPNBM_PRODUK (mengisi L2.E2.HARI_SETOR_PPNBM); jangan mengisi kedua baris engine itu. L1.14.DSO.
Saldo awal: L2.E2.UTANG_PPNBM, L2.E2.PIUTANG_PPNBM.

**K-16b Provisi garansi dan recall.** Garansi dan kampanye recall berbagi satu provisi per produk.
- Provisi per unit terjual = estimasi biaya garansi per unit + peluang unit terkena recall × biaya perbaikan recall per unit terdampak. Unit rakitan: 1.500.000 + 0,4% × 8.000.000 = 1.532.000; suku cadang: 6.000 (tanpa recall). Tidak diindeks.
- Beban garansi bulan itu = volume jual produk setelah skenario (semua kanal) × provisi per unit + pendapatan neto produk × persen garansi atas pendapatan (kosong, nol). Beban ini masuk beban pokok penjualan pada bulan jual; **bukan** biaya persediaan.
- Pemakaian provisi bulan itu = saldo provisi **awal** bulan (Januari: saldo pembuka) × porsi pemakaian per bulan (unit rakitan 8%, suku cadang 10%). Pemakaian dianggap dibayar tunai; kasnya tampak lewat perubahan liabilitas modal kerja.
- Saldo provisi akhir = saldo awal + beban garansi − pemakaian. Saldo masuk liabilitas modal kerja sebagai liabilitas operasi lain engine (K-96), terpisah dari provisi umum lapis umum (K-67).

Input: L3.PRD61.GARANSI_PER_UNIT, L3.PRD61.PELUANG_RECALL, L3.PRD61.BIAYA_RECALL_UNIT (ketiganya mengisi L2.E2.GARANSI_UNIT; jangan mengisi L2.E2.GARANSI_UNIT), L3.PRD61.GARANSI_PAKAI_PRODUK (mengisi L2.E2.GARANSI_PAKAI_PCT; jangan mengisi L2.E2.GARANSI_PAKAI_PCT), L2.E2.GARANSI_PCT (kosong).
Saldo awal: L2.E2.SALDO_GARANSI.

**K-17 Blok engine yang tidak dipakai paket ini.** Semua input blok berikut kosong, sehingga blok netral (tidak menghasilkan angka). Bila diisi, maknanya:
- royalti (persen pendapatan neto, royalti minimum per bulan, hari bayar) ke beban pokok dan utang royalti: kosong;
- cukai, pita, pajak rokok, dan jaminan penundaannya; PPN hasil tembakau atas harga eceran: kosong;
- cadangan penurunan nilai barang jadi ke nilai bersih terealisasi per unit: kosong (cadangan **usang** dipakai, K-27a dan K-35a);
- kapitalisasi biaya pengembangan dari pool SDM pabrik (porsi dikapitalisasi, masa amortisasi, sisa masa saldo awal): kosong, jadi pool 1 dan 2 seluruhnya tetap di overhead (K-29);
- stasiun titik pakai bahan proses (K-25) dan tarif borongan stasiun maupun khusus per produk (K-33): kosong;
- penjualan afal (K-15), klaim (K-12), dan persen garansi atas pendapatan (K-16b): kosong.

Dipakai di paket ini, bukan blok netral: insentif dan retur terutang dengan tagihan bruto (K-13a), hak pengembalian (K-13b), PPnBM (K-16a), garansi dan recall per unit (K-16b), harga bahan dalam USD (K-26), rework (K-25), cadangan usang bahan dan barang jadi (K-27a, K-35a), penghapusan barang jadi (K-23, K-35), shift tambahan (K-22a), dan tarif pool mengikuti kegiatan (K-29a).
Input: L2.E2.ROYALTI_PCT, L2.E2.ROYALTI_MIN, L2.E2.HARI_BAYAR_ROYALTI, L2.E2.PUNGUT_TARIF, L2.E2.PUNGUT_PAJAK_PCT, L2.E2.PUNGUT_PORSI_KELUAR, L2.E2.PUNGUT_RUSAK_PCT, L2.E2.PUNGUT_DIO_PITA, L2.E2.PUNGUT_TUNDA_PCT, L2.E2.PUNGUT_HARI_TUNDA, L2.E2.PUNGUT_JAMINAN_PCT, L2.E2.PUNGUT_REFUND_PCT, L2.E2.PPN_HT_HJE, L2.E2.PPN_HT_TARIF, L2.E2.CAD_NRV_UNIT, L2.E2.PORSI_KAPITAL, L2.E2.MASA_AMORT_PENGEMBANGAN, L2.E2.SISA_MASA_PENGEMBANGAN_AWAL, L2.E2.STASIUN_PROSES, L2.E2.TARIF_BORONG, L2.E2.TARIF_BORONG_PRODUK.

---

## C. Kapasitas, rute, dan rencana produksi

**K-20 Jam tersedia (shift dasar).** Jam tersedia pusat kerja = hari kerja (K-05) × jumlah shift per hari × jam efektif per shift × jumlah lini × (1 − persen waktu henti). Tidak ada komponen setup terpisah: persen henti diisi langsung (press dan las 8%, cat 8%, rakit dan uji akhir 6%).
Kapasitas nominal per jam, operator per lini, dan jumlah pekerja harian hanya dipakai pembanding kapasitas dan cek jumlah orang (memo, tidak memengaruhi laporan).
Input: L3.PRD61.LINI_PUSAT (mengisi L2.E2.LINI), L3.PRD61.SHIFT_PUSAT (mengisi L2.E2.SHIFT), L3.PRD61.JAM_SHIFT_PUSAT (mengisi L2.E2.JAM_SHIFT), L3.PRD61.HENTI_PUSAT (mengisi L2.E2.HENTI_PCT); jangan mengisi keempat baris engine itu. Memo: L3.PRD61.KAP_JAM_PUSAT (mengisi L2.E2.KAP_JAM), L3.PRD61.ORANG_PUSAT (mengisi L2.E2.ORANG_PER_LINI), L2.E2.HC_HARIAN.

**K-21 Urutan pusat kerja dan rute produk.** Tiga pusat kerja (stasiun), berurutan dari hulu ke hilir menurut daftar anggota (bagian P): press dan las, cat, rakit dan uji akhir. Sel produk × stasiun yang ditandai "tidak lewat" (nilai `YA`) berarti produk itu tidak melewati stasiun itu. Rute di paket ini:
- unit rakitan: press dan las → cat → rakit dan uji akhir;
- suku cadang purna jual: tidak melewati pusat kerja mana pun (dibeli jadi lalu dijual kembali), ditandai `YA` di ketiga stasiun.

Input: L2.E2.TIDAK_LEWAT.

**K-21a Alur unit antarstasiun dan reject.** Persen reject suatu stasiun adalah persen dari unit yang **masuk** stasiun itu. Untuk produk p:
- Faktor hilir stasiun s = hasil kali (1 − reject) atas stasiun **yang dilewati** p, dari s sampai stasiun terakhir dalam daftar. Reject stasiun yang tidak dilewati diabaikan (faktor 1).
- Unit masuk stasiun s = volume produksi (K-23) ÷ faktor hilir s, bila p melewati s; nol bila tidak.
- Unit keluar stasiun = unit masuk × (1 − reject stasiun). Unit keluar stasiun terakhir yang dilewati = volume produksi.
- **Input produksi** produk = volume produksi ÷ faktor hilir stasiun pertama dalam daftar = volume produksi ÷ hasil kali (1 − reject) semua stasiun yang dilewati. Unit rakitan: volume produksi ÷ (0,997 × 0,995 × 0,998). Suku cadang tidak melewati stasiun apa pun, jadi input produksinya **sama dengan** volume produksinya (tanpa reject), walaupun unit masuk dan keluarnya di setiap stasiun nol.
- Unit boleh pecahan; tidak ada pembulatan.

Input: L3.PRD61.REJECT_PS (mengisi L2.E2.REJECT_PCT; jangan mengisi L2.E2.REJECT_PCT).

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin stasiun = jumlah atas produk dari unit **masuk** stasiun × jam mesin per unit masuk. Jam orang dihitung dengan cara yang sama memakai jam orang per unit masuk. Jam mesin dan jam orang hanya diisi untuk unit rakitan; suku cadang tidak punya jam. Utilisasi stasiun = jam mesin ÷ jam tersedia **shift dasar** (K-20), nol bila jam tersedia nol; nilainya boleh di atas 1. Utilisasi penentu = utilisasi tertinggi di antara ketiga stasiun (titik sempit; di masukan ini rakit dan uji akhir setiap bulan). Jam mesin dan jam orang **per produk** = jumlah atas semua stasiun.
Input: L3.PRD61.JAM_MESIN_UNIT_PS (mengisi L2.E2.JAM_MESIN_UNIT), L3.PRD61.JAM_ORANG_UNIT_PS (mengisi L2.E2.JAM_ORANG_UNIT); jangan mengisi kedua baris engine itu.

**K-22a Shift tambahan.** Stasiun boleh punya shift cadangan. Di paket ini hanya rakit dan uji akhir yang punya shift cadangan (satu), dengan biaya 180 juta per shift per bulan pada tingkat upah awal.
- Jam mesin satu shift = hari kerja × jam efektif per shift × jumlah lini × (1 − persen henti stasiun, K-20).
- Kekurangan jam = max(0; jam mesin dibutuhkan − jam tersedia shift dasar).
- Shift tambahan yang dibuka = min(shift cadangan; kekurangan jam ÷ jam mesin satu shift, **dibulatkan ke atas ke bilangan bulat**). Bila shift cadangan kosong atau jam satu shift nol, tidak ada shift dibuka. Kekurangan sekecil apa pun (mis. kurang dari satu jam) membuka satu shift penuh.
- Biaya shift tambahan stasiun = shift dibuka × biaya per shift per bulan × indeks upah × (1 + skenario upah). Biaya ini melompat saat shift dibuka; tidak bergantung pada berapa jam yang benar-benar kurang.
- Biaya ini **tidak** termasuk upah harian dan borongan engine (K-33 bagian 1); ia ditambahkan sesudahnya pada angka upah harian dan borongan yang dikirim ke lapis umum (K-38, K-52). Ia ikut dasar utang gaji (K-56), tidak menambah dasar BPJS, dan dibebankan ke produk menurut K-33 bagian 2.
- Shift tambahan **tidak** mengubah utilisasi (K-22) dan faktor serap (K-31). Jam tersedia termasuk shift tambahan hanya dipakai cek kapasitas.

Input: L2.E2.SHIFT_CADANGAN, L2.E2.BIAYA_SHIFT_DASAR.

**K-23 Rencana barang jadi dan penghapusan.** Untuk tiap produk (unit):
- Target stok akhir barang jadi = volume jual produk bulan berikut (semua kanal, K-10, K-03) × hari stok barang jadi ÷ hari kalender **bulan itu** (unit rakitan 10 hari, suku cadang 45 hari).
- Unit dihapus (rusak atau usang di gudang) = stok barang jadi **awal** bulan (= stok akhir bulan lalu; Januari: saldo pembuka) × persen penghapusan produk itu. Hanya suku cadang yang punya persen penghapusan (0,2% per bulan). Unit boleh pecahan.
- Volume produksi (unit bagus; untuk suku cadang: unit yang diterima dari bahan suku cadang beli jadi) = volume jual + target stok akhir + unit dihapus − stok awal, minimal nol. Jadi unit yang dihapus diganti produksi bulan itu.
- Stok akhir = stok awal + produksi − jual − dihapus.

Input: L3.PRD61.DIO_JADI_PRODUK (mengisi L2.E2.DIO_JADI), L3.PRD61.AFKIR_PRODUK (mengisi L2.E2.PENGHAPUSAN_PCT); jangan mengisi kedua baris engine itu.
Saldo awal: L2.E2.STOK_JADI_UNIT.

---

## D. Bahan dan energi

**K-24 Resep per unit.** Resep diisi dari lapis khusus sebagai bilangan tetap:
- unit rakitan: 1 set komponen lokal, 1 kit terurai impor, dan 14 liter cat dan bahan habis per unit;
- suku cadang purna jual: 1 suku cadang beli jadi per suku cadang (dijual kembali tanpa pengolahan).

Bahan tanpa angka untuk suatu produk bernilai nol. Resep ini dipakai untuk pemakaian (K-25).
Input: L3.PRD61.RESEP_UNIT_LOKAL, L3.PRD61.RESEP_UNIT_KIT, L3.PRD61.RESEP_UNIT_CAT, L3.PRD61.RESEP_SUKU_CADANG (semuanya mengisi sel L2.E2.RESEP; jangan mengisi L2.E2.RESEP).

**K-25 Pemakaian bahan menurut basis pakai.** Tiap bahan punya basis pakai:
- **MASUK** (bawaan bila basis kosong): input produksi (K-21a) × (1 − porsi rework produk) × resep;
- **PROSES**: jumlah unit **keluar** stasiun bertanda titik pakai × resep (tidak dipakai di paket ini);
- **BAGUS**: volume produksi (K-23) × resep (tidak dipakai di paket ini).

Basis pakai keempat bahan kosong, jadi semuanya berbasis MASUK: bahan ikut reject semua stasiun. Porsi rework unit rakitan 1% **mengurangi** pemakaian bahan semua bahan unit rakitan sebesar 1% dari input produksi; suku cadang tanpa rework. Pemakaian rencana produk × bahan = pemakaian menurut basis × (1 + selisih pemakaian bahan itu): komponen lokal 0,5%, cat dan bahan habis 3%, kit dan suku cadang beli jadi tanpa selisih. Pemakaian per bahan = jumlah atas produk. Contoh: pemakaian suku cadang beli jadi = volume produksi suku cadang.
Input: L2.E2.BASIS_PAKAI (kosong), L3.PRD61.REWORK_PRODUK (mengisi L2.E2.REWORK_PCT), L3.PRD61.SELISIH_PAKAI_M (mengisi L2.E2.SELISIH_PAKAI); jangan mengisi kedua baris engine itu.

**K-26 Harga bahan, kurs kit impor, dan pembelian.**
- Bahan lokal (komponen lokal, cat dan bahan habis, suku cadang beli jadi): harga rupiah per satuan diisi langsung. Komponen lokal 16,5 juta per set di Januari–Februari dan 16,8 juta di Maret; cat 160.000 per liter; suku cadang beli jadi 345.000 per unit.
- Kit terurai impor: harga dalam USD per kit = nilai pabean × (1 + tarif bea masuk) = 7.500 × 1,10 = 8.250 USD. Bea masuk ikut harga pokok persediaan. Harga rupiah = harga USD × kurs bulan itu (K-09); kurs pencatatan kit hanya dipakai memo selisih kurs dan tidak memengaruhi laporan.
- Harga bahan = (harga rupiah + harga USD × kurs) × (1 + skenario bahan). Harga tanpa PPN; tidak diindeks inflasi.
- Target stok akhir bahan (satuan) = pemakaian bahan bulan berikut (K-03) × hari stok bahan ÷ hari kalender bulan itu (komponen lokal 10, kit 30, suku cadang beli jadi 10, cat 15 hari).
- Pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol. Pembelian (Rp) = pembelian satuan × harga bahan. Seluruh pembelian, termasuk kit dengan bea masuknya, masuk PPN masukan (K-81) dan utang usaha bahan (K-91); PPN impor tidak dimodelkan terpisah.

Input: L3.PRD61.HARGA_KOMPONEN, L3.PRD61.HARGA_CAT, L3.PRD61.HARGA_SUKU_CADANG_BELI (ketiganya mengisi sel L2.E2.HARGA_LOKAL; jangan mengisi L2.E2.HARGA_LOKAL), L3.PRD61.HARGA_PABEAN_KIT, L3.PRD61.TARIF_BEA_KIT (keduanya mengisi L2.E2.HARGA_USD untuk kit; jangan mengisi L2.E2.HARGA_USD), L1.1.KURS, L3.PRD61.DIO_BAHAN_M (mengisi L2.E2.DIO_BAHAN; jangan mengisi L2.E2.DIO_BAHAN). Memo: L3.PRD61.KURS_CATAT.

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan); bila pembaginya nol, harga rata-rata nol. Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian; stok akhir satuan = stok awal + pembelian − pemakaian. Biaya bahan per produk = pemakaian produk itu × harga rata-rata bahan. Saldo ini **bruto**, sebelum cadangan usang (K-27a).
Saldo awal: L2.E2.STOK_UNIT, L2.E2.SALDO_BAHAN.

**K-27a Cadangan usang bahan.** Cadangan usang bahan akhir bulan = saldo bahan akhir (Rp, K-27) × porsi bahan yang diperkirakan usang (komponen lokal 1%, kit 0,5%, suku cadang beli jadi 2%; cat tanpa cadangan). Cadangan dihitung ulang tiap bulan dari saldo akhir, tidak diamortisasi. Perubahannya (cadangan akhir − cadangan bulan lalu; Januari: saldo pembuka) masuk beban usang (K-35a). Cadangan mengurangi persediaan di neraca (K-94) tetapi tidak mengubah harga rata-rata, pemakaian, atau biaya produk.
Input: L3.PRD61.USANG_BAHAN (mengisi L2.E2.USANG_BAHAN_PCT; jangan mengisi L2.E2.USANG_BAHAN_PCT).
Saldo awal: L2.E2.CAD_USANG_BAHAN.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: unit **keluar** stasiun × pemakaian listrik per unit keluar × harga listrik × indeks inflasi × (1 + skenario energi), dijumlah atas stasiun. Satu jenis energi: listrik pabrik (1.500 per satuan). Suku cadang tanpa energi.
Input: L3.PRD61.ENERGI_PS (mengisi L2.E2.ENERGI_UNIT), L3.PRD61.HARGA_LISTRIK (mengisi L2.E2.HARGA_ENERGI); jangan mengisi kedua baris engine itu.

---

## E. Upah langsung, overhead pabrik, dan biaya produk

**K-29 Pool overhead pabrik.** Sepuluh pool, berurutan, dengan sifat dan basis alokasi:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × porsi biaya bersama | SEMI | jam orang |
| 2 | Staf pabrik | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama | TETAP | jam orang |
| 3 | Penyusutan pabrik | (Penyusutan aset tetap + penyusutan aset hak guna) bertujuan PABRIK × porsi biaya bersama | TETAP | jam mesin |
| 4 | Listrik pabrik | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam mesin |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 6 | Pemeliharaan mesin | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas per produk |
| 8 | Rumah tangga pabrik | Dasar × indeks inflasi | TETAP | jam orang |
| 9 | Mutu dan uji tipe | Dasar × indeks inflasi | TETAP | volume produksi (unit bagus, K-23) |
| 10 | Asuransi pabrik | Dasar × indeks inflasi | TETAP | jam mesin |

Porsi biaya bersama engine = 1 (100%) karena paket hanya berisi satu engine. Pool 1 dan 2 tidak dikapitalisasi (K-17). Pool 3 memuat penyusutan aset hak guna gudang suku cadang (bertujuan PABRIK, K-64) mulai Februari, dan penyusutan perkakas dan cetakan model baru mulai bulan siap pakainya, Maret (K-61, K-62).
Karena suku cadang tidak punya jam mesin dan jam orang, suku cadang hanya menerima pool 7 (menurut luas: unit rakitan 18.000, suku cadang 3.000) dan pool 9 (menurut volume produksi, yang menjumlah unit kendaraan dan unit suku cadang apa adanya). Semua pool berbasis jam jatuh seluruhnya ke unit rakitan.
Input: L3.PRD61.LISTRIK_POOL (mengisi L2.E2.POOL_LISTRIK_DASAR), L2.E2.POOL_AIR_DASAR, L3.PRD61.PEML_MESIN_POOL (mengisi L2.E2.POOL_PEML_MESIN_DASAR), L3.PRD61.PEML_BANGUNAN_POOL (mengisi L2.E2.POOL_PEML_BANG_DASAR), L2.E2.POOL_RT_PABRIK_DASAR, L3.PRD61.MUTU_POOL (mengisi L2.E2.POOL_MUTU_DASAR), L3.PRD61.ASURANSI_POOL (mengisi L2.E2.POOL_ASURANSI_PABRIK_DASAR), L2.E2.LUAS_PRODUK, L3.PRD61.PORSI_BERSAMA_PABRIK (= 1, mengisi L2.E2.PORSI_BERSAMA); jangan mengisi baris engine yang diisi lapis khusus.

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 masing-masing punya tarif per jam mesin, pada harga awal: listrik 150.000, air dan utilitas 20.000, pemeliharaan mesin 80.000. Bagian mengikuti kegiatan pool itu = tarif × jumlah jam mesin semua produk bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead pabrik tunai (K-38), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap (nol bila jumlah jam mesin nol). Di masukan ini seluruhnya jatuh ke unit rakitan. Ia menambah overhead per produk (K-34).

Input: L2.E2.POOL_LISTRIK_TARIF, L2.E2.POOL_AIR_TARIF, L2.E2.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap; di paket ini porsi variabel hanya diisi untuk listrik pabrik (40%), air dan utilitas (30%), dan pemeliharaan mesin (30%), sehingga pool 1 (bersifat SEMI) pun seluruhnya tetap.
Input: L2.E2.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu (K-22) ÷ utilisasi kapasitas normal 85%). Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak masuk persediaan. Bila utilisasi di atas normal, overhead tetap tidak diserap lebih dari 100%. Bila jumlah basis alokasi suatu pool semua produk nol, seluruh bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (tidak terjadi di paket ini).
Input: L3.PRD61.KAP_NORMAL_PABRIK (mengisi L2.E2.KAP_NORMAL; jangan mengisi L2.E2.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk: jam orang per produk, jam mesin per produk (K-22), luas per produk, atau volume produksi (unit bagus, K-23).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a).

Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool.

**K-33 Upah langsung per produk.** Biaya SDM kelompok LANGSUNG (K-58) × porsi biaya bersama dibebankan ke produk dalam tiga bagian, tanpa faktor serap:
1. **Upah harian dan borongan, ditelusuri langsung.** Upah variabel produk = (jam orang produk di stasiun berbasis JAM × tarif jam harian + unit **keluar** produk di stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Stasiun berbasis BULANAN **atau berbasis kosong** tidak menimbulkan upah variabel. Di paket ini hanya stasiun cat yang berbasis JAM (pembantu cat dibayar per jam, 30.000 per jam pada tingkat upah awal); press dan las serta rakit dan uji akhir berbasis kosong; tidak ada stasiun BORONG. Bagian ini **tidak** memuat biaya shift tambahan.
2. **Biaya shift tambahan (K-22a).** Biaya shift stasiun dibagi ke produk menurut porsi jam mesin produk **di stasiun itu** (unit masuk × jam mesin per unit masuk) terhadap jam mesin stasiun itu; nol bila jam mesin stasiun nol. Di paket ini rakit dan uji akhir hanya dilewati unit rakitan, jadi seluruh biaya shift jatuh ke unit rakitan.
3. **Sisa** = biaya SDM LANGSUNG × porsi biaya bersama − upah harian dan borongan seluruhnya **termasuk** biaya shift (K-52). Sisa ini adalah gaji bulanan, THR, bonus, dan BPJS kelompok LANGSUNG. Sisa dibagi menurut porsi jam orang produk (semua stasiun) terhadap jumlah jam orang semua produk; karena suku cadang tanpa jam orang, seluruh sisa jatuh ke unit rakitan.

Upah langsung produk = bagian 1 + bagian 2 + bagian 3. Jumlah atas produk sama dengan biaya SDM LANGSUNG × porsi biaya bersama. Suku cadang tidak menerima upah langsung. Upah staf pabrik dan pekerja tidak langsung masuk pool, bukan upah langsung.
Input: L2.E2.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN.

**K-34 Biaya produksi dan barang dalam proses.** Biaya produksi produk bulan itu = biaya bahan (K-27) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (alokasi pool + bagian mengikuti kegiatan, K-32). Tiga komponen selain bahan (upah langsung, energi proses, overhead per produk) bersama-sama disebut **biaya konversi**; jumlahnya untuk semua produk juga menjadi isi akun TB BIAYA_DISERAP (O.2). Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari barang dalam proses produk ÷ hari kalender bulan itu (unit rakitan 3 hari; suku cadang kosong, jadi nol). WIP tidak dilacak dalam unit. Biaya selesai (pindah ke barang jadi) = biaya produksi + WIP awal − WIP akhir − varians produksi produk (nol pada bulan BP, K-36).
Input: L3.PRD61.HARI_WIP_PRODUK (mengisi L2.E2.HARI_WIP; jangan mengisi L2.E2.HARI_WIP).
Saldo awal: L2.E2.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Biaya per unit = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal unit + volume produksi); nol bila pembaginya nol. Beban pokok produk = volume jual (dikirim, semua kanal) × biaya per unit. Afkir = unit dihapus (K-23) × biaya per unit yang sama, dibebankan ke "Beban pokok – afkir dan kedaluwarsa". Saldo akhir = saldo awal + biaya selesai − beban pokok − afkir. Saldo ini **bruto**, sebelum cadangan usang (K-35a). Biaya per unit ini juga dipakai aset hak pengembalian (K-13b).
Saldo awal: L2.E2.SALDO_JADI.

**K-35a Cadangan usang barang jadi dan beban usang.** Cadangan usang barang jadi akhir bulan = saldo barang jadi akhir (Rp, K-35) × porsi diperkirakan usang (unit rakitan 0,5%, suku cadang 3%), dihitung ulang tiap bulan.
**Beban penurunan nilai persediaan usang** bulan itu = (jumlah cadangan usang bahan akhir − jumlah cadangan usang bahan bulan lalu, K-27a) + (jumlah cadangan usang barang jadi akhir − jumlah cadangan usang barang jadi bulan lalu); Januari memakai saldo pembuka. Beban ini masuk beban pokok penjualan, bersifat nonkas, dan **boleh negatif** (pemulihan) bila saldo persediaan turun. Cadangan mengurangi persediaan di neraca (K-94).
Input: L3.PRD61.USANG_JADI (mengisi L2.E2.USANG_JADI_PCT; jangan mengisi L2.E2.USANG_JADI_PCT).
Saldo awal: L2.E2.CAD_USANG_JADI.

**K-36 Varians produksi.** Pada bulan BP varians nol. Varians hanya timbul di bulan aktual sebagai selisih biaya produksi menurut GL terhadap kartu biaya, lalu dibagi ke produk menurut porsi biaya produksi.
Input: L2.E2.COGM_GL, L2.E2.COGM_KARTU, L2.E2.PAKAI_GL (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok semua produk (K-35) + beban kapasitas menganggur (K-31) + afkir semua produk (K-35) + beban garansi dan recall semua produk (K-16b) + beban penyesuaian hak pengembalian semua produk (K-13b, boleh negatif) + beban penurunan nilai persediaan usang (K-35a, boleh negatif) + varians (nol) + pos blok yang tidak dipakai (nol, K-17: cukai, penurunan nilai ke nilai bersih terealisasi, amortisasi pengembangan, royalti).

**K-38 Angka engine yang dipakai lapis umum.**
- Upah harian dan borongan kelompok LANGSUNG yang dikirim ke lapis umum (K-52) = upah variabel semua produk (K-33 bagian 1) + biaya shift semua stasiun (K-22a). Angka engine "upah harian dan borongan" sendiri (pos rinci) **tidak** memuat biaya shift; penjumlahan dengan biaya shift baru terjadi di angka yang dikirim ke lapis umum.
- Overhead pabrik tunai = jumlah biaya pool 4–10 (bagian dasar + bagian mengikuti kegiatan) + energi proses semua produk. Angka ini masuk akrual (K-66) dan dasar pembelian non-bahan (K-81, K-92).
- Pembelian bahan (Rp) semua bahan, termasuk kit impor, masuk PPN masukan (K-81) dan utang usaha bahan (K-91).
- Persediaan (K-94) = saldo bahan + barang dalam proses + barang jadi − cadangan usang bahan − cadangan usang barang jadi.
- Aset operasi lain engine (K-95) = tagihan bruto atas insentif dan retur terutang (K-13a) + aset hak pengembalian (K-13b) + piutang PPnBM (K-16a), semua produk.
- Liabilitas operasi lain engine (K-96) = provisi garansi dan recall (K-16b) + liabilitas insentif terutang + liabilitas retur terutang (K-13a) + utang PPnBM (K-16a), semua produk.
- Engine tidak punya aset tetap sendiri, beban keuangan, pendapatan investasi, PPh final, koreksi fiskal, atau penjualan internal di paket ini: semuanya nol.

---

## F. Beban penjualan

**K-40† Pengiriman.** Volume jual (unit dikirim, semua produk, sebelum retur) per kanal × ongkos kirim per unit kanal itu. Di paket ini ongkos kirim hanya diisi untuk penjualan armada (1,2 juta per unit), dan kanal itu hanya berisi unit rakitan; kanal dealer resmi tanpa ongkos kirim. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90, boleh negatif bila cadangan turun) + beban penjualan khusus engine per kanal (K-13; kosong di paket ini). Tidak ada biaya tarik dan musnah retur. Insentif dealer bukan beban penjualan (mengurangi pendapatan, K-11); garansi bukan beban penjualan (beban pokok, K-16b).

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

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-61). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di stasiun berbasis JAM × tarif jam harian + unit keluar stasiun berbasis BORONG × tarif borongan stasiun itu, atau tarif khusus produk bila diisi) × indeks upah × (1 + skenario upah), **ditambah biaya shift tambahan semua stasiun (K-22a)**. Penjumlahan dengan biaya shift terjadi di angka yang dikirim engine ke lapis umum (K-38); angka engine "upah harian dan borongan" sendiri (pos rinci, K-33 bagian 1) tanpa biaya shift. Jam orang dijumlah atas semua produk (K-22). Di paket ini hanya stasiun cat yang berbasis JAM; tidak ada stasiun BORONG. Stasiun berbasis BULANAN atau berbasis kosong tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG. Pembebanan ke produk di K-33.
Input: L2.E2.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E2.TARIF_BORONG, L2.E2.TARIF_BORONG_PRODUK (kedua tarif borongan kosong, lihat K-33).

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu, termasuk biaya shift tambahan, hanya LANGSUNG) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan (K-52, termasuk biaya shift tambahan, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke biaya produk (K-33);
- TIDAK_LANGSUNG ke pool 1;
- STAF_PABRIK ke pool 2;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62 Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK ke pool penyusutan pabrik (lalu ke persediaan, beban pokok, atau kapasitas menganggur);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Tidak ada pelepasan di paket ini (bulan lepas dan hasil jual kosong), jadi laba pelepasan nol. Bila diisi: Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Nilai kini dihitung dari pembayaran sewa yang diisi; di paket ini pembayaran sama setiap bulan sejak bulan mulai, dan sebelum bulan mulai tidak ada pembayaran.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62. Sewa gudang suku cadang bertujuan PABRIK dan mulai Februari, jadi penyusutannya masuk pool 3 (K-29) mulai Februari.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (kosong di paket ini); cicilan berhenti saat saldo pembuka habis. Cicilan saldo pembuka dan cicilan pembayaran baru dijumlahkan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai (K-38: pool 4–10, bagian dasar dan bagian mengikuti kegiatan, + energi proses)) bulan itu × hari akrual ÷ hari kalender. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di skenario dasar.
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

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = jumlah atas kanal dari (pendapatan neto kanal, semua produk, setelah insentif, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan afal (nol, K-15). PPN keluaran = dasar × tarif PPN. Kedua kanal berporsi 1. PPnBM (K-16a) tidak masuk dasar PPN.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan (K-26, semua bahan; untuk kit termasuk bea masuk di harganya) + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (K-38: pool 4–10, bagian dasar dan bagian mengikuti kegiatan) + energi proses + pengiriman + promosi + listing + beban penjualan khusus engine (kosong). Pemakaian provisi garansi tidak masuk dasar ini. PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96). PPnBM disetor terpisah menurut K-16a dan tidak masuk saldo ini.

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-61 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Pendapatan neto kanal adalah jumlah semua produk. Piutang termasuk PPN; PPnBM yang ditagih bersama faktur dicatat terpisah sebagai piutang PPnBM (K-16a), dan tagihan bruto atas insentif dan retur terutang juga terpisah (K-13a); keduanya tidak dicadangkan. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = pembelian bahan bulan itu (semua bahan, termasuk kit impor dengan bea masuknya) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan (K-27) + barang dalam proses (K-34) + barang jadi (K-35), semua bahan dan produk, dikurangi cadangan usang bahan (K-27a) dan cadangan usang barang jadi (K-35a). Cadangan penurunan nilai ke nilai bersih terealisasi nol (K-17).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-61; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha (K-90) − cadangan kerugian piutang + persediaan (K-94, neto cadangan usang) + aset operasi lain engine (K-38: tagihan bruto atas insentif dan retur terutang K-13a + aset hak pengembalian K-13b + piutang PPnBM K-16a) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi umum (K-67) + liabilitas operasi lain engine (K-38: provisi garansi dan recall K-16b + liabilitas insentif terutang + liabilitas retur terutang K-13a + utang PPnBM K-16a). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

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
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi lain dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan neto cadangan usang, piutang neto, aset operasi lain engine, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk perubahan saldo PPN dan utang PPh bertanda, provisi garansi, liabilitas insentif dan retur, dan utang PPnBM)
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

## O. Pos memo, akun TB laba rugi, dan definisi pos rinci

**O.1 Pos yang tidak memengaruhi laporan.** Pos berikut adalah memo, analisis, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: kapasitas unit per bulan (dengan dan tanpa shift tambahan), cek kapasitas unit, mesin, dan jam orang, jam orang tersedia, kebutuhan operator per stasiun, stasiun penentu, unit terjual per produk, unit retur, harga bersih per unit, laba kotor dan margin per unit, bagian variabel beban pokok dan overhead variabel per produk, upah variabel dan biaya shift per produk, pungutan PPnBM per produk × kanal sebelum dijadikan saldo, pemakaian provisi garansi, cek alokasi habis, cek upah langsung habis terbagi, cek mutasi bahan dan barang jadi (saldo Rp = unit × harga rata-rata), dan cek pemakaian lawan buku besar;
- di lapis khusus: laba kotor per unit rakitan dan per suku cadang, harga neto per unit rakitan, biaya unit persediaan per unit rakitan, beban pokok per suku cadang, porsi unit rakitan dalam unit terjual, bahan dan komponen per unit rakitan, bea masuk kit per unit dan bea masuk bulan itu, jam orang per unit rakitan, utilisasi pusat kerja penentu, efek kurs kit impor terhadap kurs catat (= harga USD kit × kit dibeli × (kurs bulan itu − kurs catat); **tidak** dibukukan ke laba rugi), penyusutan pabrik per unit sebagai pendekatan amortisasi perkakas, dan 21 baris peta pos lapis khusus (pendapatan, beban pokok, persediaan, piutang dealer, liabilitas insentif, provisi garansi, perkakas, kerugian produksi abnormal, selisih kurs, usang, PPnBM). Peta pos itu hanya penjumlahan ulang angka engine dan lapis umum; baris perkakas memakai seluruh register aset (batas atas), dan memo penurunan nilai perkakas pada bulan BP sama dengan seluruh nilai buku register karena nilai terpulihkan kosong. Tidak satu pun memengaruhi laporan;
- lapis umum: analisis kontribusi (biaya variabel, biaya tetap, rasio kontribusi, titik impas, DOL, margin keamanan) dan cek jumlah orang (jumlah orang LANGSUNG + pekerja harian lawan kebutuhan operator).

Pembanding aktual (unit terkirim menurut surat jalan, pendapatan menurut buku besar, hitung fisik komponen, realisasi klaim garansi, bea masuk menurut dokumen pabean, nilai terpulihkan perkakas, selisih kurs kit menurut buku besar, pemakaian provisi garansi menurut buku besar) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD61.UNIT_KIRIM_AKT, L3.PRD61.PDPT_GL, L3.PRD61.STOK_KOMPONEN_FISIK, L3.PRD61.KLAIM_GARANSI_GL, L3.PRD61.BEA_DOKUMEN, L3.PRD61.TERPULIH_AKT, L3.PRD61.KURS_GL, L2.E2.GARANSI_PAKAI_GL.

**O.2 Isi akun TB laba rugi.** Neraca saldo pembuka (`tb_awal.csv`) hanya berisi akun neraca, jadi setiap akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = **jumlah kumulatif** Januari sampai bulan itu, debit positif: beban, potongan, dan retur bertanda positif; pendapatan dan pemulihan bertanda negatif. PPnBM tidak punya akun laba rugi (K-16a). Biaya pabrik dicatat **menurut sifatnya** di akun SDM, penyusutan, overhead, dan energi. Akun BIAYA_DISERAP adalah lawan dari pencatatan menurut sifat itu: biaya pabrik yang dibebankan ke produk (biaya konversi, K-34) dikurangkan lagi dari beban, lalu masuk beban pokok (akun HPP dan AFKIR) saat barangnya keluar dari persediaan. Jadi biaya pabrik **tidak** terhitung dua kali di TB. Nilai BIAYA_DISERAP bulan itu juga sama dengan seluruh biaya pabrik menurut sifat (biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK, penyusutan bertujuan PABRIK, pool 4–10 termasuk bagian mengikuti kegiatan, dan energi proses) dikurangi beban kapasitas menganggur. Dan setiap bulan: biaya bahan yang dipakai + biaya konversi = beban pokok produk + afkir + kenaikan saldo barang dalam proses + kenaikan saldo barang jadi (saldo rupiah bruto, sebelum cadangan usang).

Hubungan kontrol di setiap akhir bulan:
- jumlah semua akun **neraca** di TB sama dengan nol. Saldo laba di TB sudah memuat laba tahun berjalan, jadi akun laba rugi tidak dijumlahkan bersama akun neraca;
- jumlah semua akun **laba rugi** di TB = minus laba bersih kumulatif sejak Januari (K-100) **+ saldo akun IDLE**. IDLE satu-satunya akun reklasifikasi yang masih tanpa akun lawan di paket ini: beban kapasitas menganggur sudah tercatat menurut sifat di akun gaji, penyusutan, dan overhead, lalu tercatat sekali lagi di IDLE.

Laporan tetap dihitung dari kebijakan K-100, bukan dari TB.

| Akun | Isi (per bulan, lalu dikumulatifkan) |
|---|---|
| PENJUALAN | Pendapatan kotor semua produk × kanal (K-10), sebelum insentif dan retur; kredit |
| POTONGAN | Insentif dealer dan potongan dagang semua produk × kanal (K-11); debit |
| RETUR | Retur semua produk × kanal (K-13); debit |
| KLAIM, PDPT_SAMPINGAN | Nol (K-12, K-15) |
| HPP | Beban pokok produk saja (K-35: volume jual × biaya per unit), kedua produk; tanpa kapasitas menganggur, afkir, garansi, hak pengembalian, dan usang |
| IDLE | Beban kapasitas menganggur (K-31) |
| AFKIR | Afkir barang jadi dihapus (K-35); di masukan ini hanya suku cadang |
| K18_BEBAN_GARANSI | Beban garansi dan recall kedua produk (K-16b) |
| K20_BEBAN_HAK_KEMBALI | Beban penyesuaian hak pengembalian kedua produk (K-13b); kredit (negatif) bila aset hak pengembalian naik |
| BEBAN_NRV | Beban penurunan nilai persediaan **usang** (K-35a: perubahan cadangan usang bahan dan barang jadi); boleh negatif. Penurunan nilai ke nilai bersih terealisasi nol (K-17) |
| VARIANS, JUAL_KHUSUS, K18_BEBAN_CUKAI, K18_BEBAN_JAMINAN_CUKAI, K18_BEBAN_AMORT_PENGEMBANGAN, K3_ROYALTI | Nol (K-36, K-17) |
| BIAYA_DISERAP | Biaya konversi yang diserap ke persediaan bulan itu, semua produk: jumlah upah langsung per produk (K-33, ketiga bagian) + energi proses per produk (K-28) + overhead per produk (K-32, alokasi pool + bagian mengikuti kegiatan). **Tidak** termasuk biaya bahan dan **tidak** termasuk beban kapasitas menganggur (K-31). Mengikuti produksi bulan itu, bukan penjualan. Pengurang beban: kredit, ditulis negatif. Suku cadang tidak punya upah langsung dan energi, jadi bagiannya hanya overhead yang dialokasikan kepadanya |
| KAPITALISASI_BIAYA | Nol: tidak ada biaya SDM pabrik yang dikapitalisasi (K-17) |
| ENERGI | Energi proses semua produk (K-28), seluruhnya; bagian yang diserap ke persediaan dikurangkan lewat BIAYA_DISERAP |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | Nilai pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29, K-29a), sebelum alokasi |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | Nilai pool 7–10 (K-29), sebelum alokasi |
| GAJI_POKOK | Gaji bulanan termasuk lembur (K-51), lima kelompok |
| UPAH_HARIAN | Upah harian kelompok LANGSUNG yang dikirim ke lapis umum, **termasuk** biaya shift tambahan (K-38, K-52) |
| THR, BONUS | Akrual THR dan bonus (K-53, K-54), lima kelompok |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | Iuran BPJS perusahaan per program (K-55), lima kelompok |
| IMBALAN | Beban imbalan kerja (K-57) |
| KIRIM, KOMISI, PROMOSI, LISTING | K-40 (hanya penjualan armada punya ongkos kirim), K-41 (hanya penjualan armada punya komisi), K-42, K-43 (hanya dealer resmi) |
| CKPN_BEBAN | Beban kerugian piutang (K-90); kredit (negatif) bila cadangan turun |
| GA_\* (14 akun) | Beban umum tunai per jenis (K-45), semua departemen; di masukan ini hanya sewa kantor, jasa profesional, dan ATK yang tidak nol |
| AMORT_PREPAID | Amortisasi biaya dibayar di muka (K-65) |
| PENY | Penyusutan semua aset tetap, semua tujuan (K-62) |
| PENY_ROU | Penyusutan aset hak guna (K-64) |
| BUNGA_SEWA, BUNGA_BANK | Bunga sewa (K-64) dan bunga pinjaman berjangka + revolver (K-70, K-71) |
| PDPT_BUNGA | Pendapatan bunga (K-100); kredit |
| PAJAK_KINI | Beban pajak kini (K-83) |
| LAIN_LAIN, LABA_JUAL_ASET, PAJAK_TANGGUHAN, PPH_FINAL, PROVISI_BEBAN, JASA_MANAJEMEN, SELISIH_KURS, DERIVATIF_LR | Nol di masukan ini (memo efek kurs kit tidak dibukukan, O.1) |

**O.3 Definisi pos rinci.** Satu kalimat per pos di `POS-RINCI.csv`; semua angka per bulan, bukan kumulatif; saldo adalah saldo akhir bulan.

| Pos | Termasuk | Tidak termasuk |
|---|---|---|
| L2.E2.INPUT_STASIUN | Unit masuk stasiun per produk × stasiun (K-21a) | Nol untuk stasiun yang tidak dilewati; suku cadang nol di ketiga stasiun |
| L2.E2.INPUT_UNIT | Input produksi = volume produksi ÷ hasil kali (1 − reject) stasiun yang dilewati (K-21a); suku cadang = volume produksinya | Unit dihapus di gudang; pengurangan rework (K-25) |
| L2.E2.VOL_PROD | Unit bagus diproduksi (suku cadang: unit diterima), termasuk pengganti unit dihapus (K-23) | Reject |
| L2.E2.UNIT_HAPUS | Stok barang jadi awal bulan × persen penghapusan (K-23) | Reject proses; unit retur |
| L2.E2.JAM_MESIN | Jam mesin dibutuhkan per stasiun, semua produk (K-22) | Jam shift tambahan yang tersedia |
| L2.E2.JAM_ORANG_P | Jam orang per produk, semua stasiun, apa pun basis upahnya (K-22) | — |
| L2.E2.UTIL_PENENTU | Utilisasi tertinggi di antara stasiun, terhadap jam shift dasar (K-22) | Jam shift tambahan |
| L2.E2.FAKTOR_SERAP | min(1; utilisasi penentu ÷ normal) (K-31) | — |
| L2.E2.SHIFT_AKTIF | Jumlah shift tambahan dibuka per stasiun (bilangan bulat, K-22a) | — |
| L2.E2.BIAYA_SHIFT | Biaya shift tambahan per stasiun, sudah diindeks upah (K-22a) | Upah jam harian |
| L2.E2.PDPT_KOTOR | Volume jual setelah skenario × harga setelah skenario (K-10) | PPN, PPnBM |
| L2.E2.DISKON | Insentif dan potongan per produk × kanal = pendapatan kotor × persen insentif (K-11) | Saldo yang belum dikreditkan (K-13a) |
| L2.E2.PDPT_NETO | Kotor − insentif − klaim (nol) − retur (K-14) | PPN, PPnBM, afal |
| L2.E2.HARGA_BAHAN | Harga per satuan setelah kurs dan skenario; kit = harga USD termasuk bea masuk × kurs bulan itu (K-26) | PPN |
| L2.E2.PAKAI_M | Jumlah pemakaian per bahan atas produk, sesudah rework dan selisih pemakaian (K-25) | — |
| L2.E2.BELI_RP | Pembelian satuan × harga bahan (K-26) | PPN |
| L2.E2.SALDO_BAHAN | Saldo persediaan bahan akhir (Rp), bruto (K-27) | Cadangan usang bahan |
| L2.E2.UPAH_VARIABEL | Upah jam harian stasiun JAM (+ borongan stasiun BORONG, tidak ada) semua produk, sudah diindeks (K-33 bagian 1) | **Biaya shift tambahan** (baru ditambahkan di angka ke lapis umum, K-38) |
| L2.E2.UPAH_PRODUK | Upah langsung per produk = bagian 1 + 2 + 3 K-33 | — |
| L2.E2.ENERGI | Energi proses per produk (K-28) | Pool listrik pabrik |
| L2.E2.POOL_NILAI | Nilai sepuluh pool; untuk pool 4–6 hanya bagian dasar (K-29, K-32 butir 1) | Bagian mengikuti kegiatan |
| L2.E2.IDLE | Bagian tetap pool yang tidak terserap (K-31) | — |
| L2.E2.OVH_PRODUK | Alokasi pool (variabel + tetap terserap) + bagian mengikuti kegiatan per produk (K-32) | Energi proses, upah langsung |
| L2.E2.BIAYA_PROD | Bahan + upah langsung + energi + overhead per produk (K-34) | WIP awal; garansi |
| L2.E2.SALDO_WIP | Saldo barang dalam proses akhir (K-34) | — |
| L2.E2.HPP_UNIT | Biaya rata-rata per unit barang jadi bulan itu (K-35) | Garansi, cadangan usang |
| L2.E2.HPP | Beban pokok produk = volume jual × biaya per unit (K-35) | Afkir, kapasitas menganggur, garansi, hak pengembalian, usang |
| L2.E2.AFKIR | Unit dihapus × biaya per unit (K-35) | — |
| L2.E2.SALDO_JADI | Saldo barang jadi akhir (Rp), bruto (K-35) | Cadangan usang barang jadi |
| L2.E2.CAD_USANG_BAHAN | Saldo bahan akhir × porsi usang bahan (K-27a) | — |
| L2.E2.CAD_USANG_JADI | Saldo barang jadi akhir × porsi usang produk (K-35a) | — |
| L2.E2.BEBAN_USANG | Perubahan cadangan usang bahan + barang jadi bulan itu (K-35a), boleh negatif | — |
| L2.E2.BEBAN_GARANSI | Volume jual × provisi garansi dan recall per unit (K-16b) | Pemakaian provisi |
| L2.E2.SALDO_GARANSI | Saldo provisi garansi dan recall akhir = awal + beban − pemakaian (K-16b) | Provisi umum lapis umum |
| L2.E2.LIAB_DISKON | Insentif bulan itu (semua kanal) × hari insentif terutang ÷ hari kalender (K-13a) | — |
| L2.E2.LIAB_RETUR | Retur bulan itu (semua kanal) × hari retur terutang ÷ hari kalender (K-13a) | — |
| L2.E2.ASET_HAK | Unit retur × biaya per unit × porsi dapat dipulihkan × hari retur terutang ÷ hari kalender (K-13b) | — |
| L2.E2.BEBAN_HAK_KEMBALI | Aset hak pengembalian bulan lalu − bulan itu (K-13b), boleh negatif | — |
| L2.E2.UTANG_PPNBM | Pungutan PPnBM bulan itu (semua kanal) × hari setor ÷ hari kalender (K-16a) | PPN |
| L2.E2.PIUTANG_PPNBM | Jumlah atas kanal dari pungutan PPnBM × hari piutang kanal ÷ hari kalender (K-16a) | Piutang usaha K-90 |

---

## P. Anggota dimensi, isian teks, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Daftar resmi ada di `masukan/anggota.csv`; urutan baris di sana adalah urutan anggota.

Lingkup `E2` (daftar ini mengisi L2.E2.PRODUK, L2.E2.KANAL, L2.E2.STASIUN, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL dan menggantikan daftar di L3.PRD61.PRODUK, L3.PRD61.KANAL, L3.PRD61.STASIUN, L3.PRD61.BAHAN, L3.PRD61.ENERGI):
- produk `p` (satuan unit): `unit rakitan` (satu kendaraan), `suku cadang purna jual` (satu suku cadang). Kedua nama dirujuk langsung oleh rumus lapis khusus (resep, memo, peta pos) dan wajib persis;
- kanal `c`: `dealer resmi`, `penjualan armada`. Keduanya kena PPN penuh (porsi kena PPN 1). Kanal dipakai bersama lapis umum (piutang, cadangan, porsi kena PPN, komisi, pengiriman, listing) dan piutang PPnBM (K-16a);
- stasiun `s`, **berurutan dari hulu** (urutan ini menentukan faktor hilir dan input produksi, K-21a): `press dan las`, `cat`, `rakit dan uji akhir`. Basis upah (L2.E2.BASIS_UPAH, isian teks): `JAM` untuk cat; dua stasiun lain kosong (K-33);
- bahan `m`: `komponen lokal` (satuan set), `kit terurai impor` (satuan kit), `suku cadang beli jadi` (satuan unit), `cat dan bahan habis` (satuan liter). Keempat nama dirujuk langsung oleh rumus lapis khusus dan wajib persis. Basis pakai (L2.E2.BASIS_PAKAI) kosong untuk semua bahan (berarti MASUK, K-25);
- energi `j`: `listrik pabrik`;
- pool `g`, **berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan uji tipe`, `asuransi pabrik`. Porsi variabel pool (K-30) diisi menurut nama ini; isi tiap pool ditentukan oleh urutannya, bukan oleh namanya.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum`;
- aset `a` dengan atribut tujuan (`L1.11.TUJUAN`): `lini press, las, dan cat` (PABRIK), `lini rakit dan fasilitas uji` (PABRIK), `perkakas dan cetakan model berjalan` (PABRIK), `perkakas dan cetakan model baru` (PABRIK; aset baru tanpa saldo pembuka, belanja Januari 4 miliar dan Februari 3 miliar, siap pakai Maret, umur 48 bulan), `kendaraan operasional` (JUAL), `peralatan kantor` (UMUM). Tidak ada pelepasan aset;
- sewa `l`: `gudang suku cadang`, tujuan PABRIK (`L1.12.TUJUAN_SEWA`), mulai Februari, 36 bulan;
- fasilitas `f` dengan atribut jenis (`L1.12.JENIS`): `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS); penanda rute `YA` (L2.E2.TIDAK_LEWAT, tiga sel suku cadang × stasiun, K-21); basis upah `JAM` (L2.E2.BASIS_UPAH, stasiun cat); tujuan aset, tujuan sewa, dan jenis fasilitas seperti di atas; tanggal perolehan dan bulan siap pakai aset (`YYYY-MM`), bulan mulai sewa. Isian berperiode menimpa isian `*` untuk bulan itu (K-10a, K-11): harga unit rakitan ke dealer resmi Maret dan insentif unit rakitan ke dealer resmi Januari–Maret.

**(b) Pembagi yang bisa nol dan perlakuannya.** Pada masukan ini tidak ada pembagi bernilai nol yang memengaruhi pos laporan atau pos rinci: semua stasiun punya jam tersedia, rakit dan uji akhir punya jam mesin, setiap bahan punya stok awal, setiap produk punya volume produksi dan stok, dan jumlah basis setiap pool positif. Suku cadang tanpa stasiun tidak menimbulkan pembagian nol: hasil kali (1 − reject) atas stasiun yang tidak dilewati bernilai 1 (K-21a). Perlakuan bila nol:
- jam tersedia shift dasar (K-22): utilisasi nol; jam satu shift (K-22a): tidak ada shift dibuka;
- stok satuan awal + pembelian bahan (K-27): harga rata-rata nol;
- stok barang jadi awal + produksi (K-35): biaya per unit nol (dan aset hak pengembalian K-13b ikut nol);
- jumlah basis pool semua produk (K-31, K-32): pool itu tidak dialokasi dan seluruh bagian variabel dan tetap terserapnya masuk beban kapasitas menganggur;
- jumlah jam mesin semua produk (K-29a): bagian mengikuti kegiatan tidak dialokasi ke produk; jam mesin stasiun (K-33 bagian 2): biaya shift stasiun itu tidak dialokasi;
- volume jual produk (memo harga neto dan margin per unit): nol; volume produksi unit rakitan dan jumlah volume jual (memo lapis khusus per unit dan porsi unit): nol;
- **tanpa penjaga** (mesin memberi galat, bukan nol): utilisasi kapasitas normal (K-31), jumlah jam orang semua produk (K-33 bagian 3), hasil kali (1 − reject) di stasiun yang dilewati (K-21a; reject 100%), dan volume produksi per produk di memo bagian variabel beban pokok. Semuanya tidak nol di masukan ini.
