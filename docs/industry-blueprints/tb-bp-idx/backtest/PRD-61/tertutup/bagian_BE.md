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
