## B. Penjualan dan pendapatan

**K-10 Pengakuan pendapatan dan volume jual.** Pendapatan diakui pada bulan barang dikirim ke pelanggan (kendali beralih saat penyerahan). Tidak ada pendapatan diterima di muka, konsinyasi, atau kontrak menurut progres.
- Volume jual per produk × kanal (box) = permintaan produk × kanal bulan itu × (1 − porsi SKU produk itu yang tertahan izin edar bulan itu). SKU tertahan dianggap penjualan yang hilang: tidak diproduksi, tidak dikirim, dan tidak ditunda ke bulan lain.
- Volume jual setelah skenario = volume jual × (1 + skenario volume). Angka inilah yang dipakai di semua kebijakan berikut (pendapatan, pengiriman K-40, target stok K-23).
- Pendapatan kotor = volume jual setelah skenario × harga daftar setelah skenario (K-10a).

Input: L3.PRD24.PERMINTAAN, L3.PRD24.TAHAN_IZIN_PCT (hasilnya mengisi L2.E2.VOL_JUAL; jangan mengisi L2.E2.VOL_JUAL).

**K-10a Harga daftar per produk × kanal.** Harga daftar per box diisi langsung per produk × kanal, tanpa PPN, dan tidak diindeks. Isian berperiode menimpa isian semua bulan (`*`) untuk bulan itu saja: di paket ini harga sarung tangan ke kanal ekspor 42.000 di Januari–Februari dan 43.500 di Maret. Pasangan produk × kanal tanpa harga bernilai nol; di masukan ini pasangan itu juga tanpa permintaan (kasa dan perban ke ekspor; produk steril ke ritel dan apotek dan ke ekspor). Harga setelah skenario = harga daftar × (1 + skenario harga).
Input: L3.PRD24.HARGA_BOX (mengisi L2.E2.HARGA; jangan mengisi L2.E2.HARGA).

**K-11 Potongan dagang.** Persen dari pendapatan kotor, sama untuk semua produk di satu kanal, dipotong di faktur. Mengurangi pendapatan dan dasar PPN. Kanal ekspor tanpa potongan.
Input: L3.PRD24.DISKON_KANAL (mengisi L2.E2.DISKON_PCT; jangan mengisi L2.E2.DISKON_PCT).

**K-12 Klaim pelanggan.** Persen dari pendapatan kotor (bukan dari pendapatan setelah potongan), per produk × kanal. Mengurangi pendapatan dan dasar PPN pada bulan penjualan. Di paket ini hanya sarung tangan ke rumah sakit dan klinik yang punya klaim.
Input: L2.E2.KLAIM_PCT.

**K-13 Retur penjualan.** Retur = persen retur produk × kanal × (pendapatan kotor − potongan dagang), diakui pada bulan penjualan, mengurangi pendapatan dan dasar PPN bulan itu. Barang retur **tidak** kembali ke persediaan; beban pokok tetap dihitung dari volume yang dikirim. Tidak ada biaya tarik atau musnah retur di paket ini (beban penjualan khusus engine kosong).
Input: L3.PRD24.RETUR_KANAL (mengisi L2.E2.RETUR_PCT; jangan mengisi L2.E2.RETUR_PCT), L2.E2.BEBAN_JUAL_LAIN (kosong).

**K-14 Pendapatan neto.** Per produk × kanal = kotor − potongan − klaim − retur. Inilah dasar piutang (K-90), PPN keluaran (K-80), dan komisi (K-41).

**K-15 Penjualan afal dan reject.** Unit reject total produk bulan itu = input produksi (K-21a) − volume produksi (K-23); ini jumlah reject di semua stasiun yang dilewati, termasuk inspeksi dan kemas. Unit yang dihapus dari gudang barang jadi (K-23) **tidak** termasuk. Sebagian reject (porsi afal terjual) dijual dengan harga bersih afal per box:
penjualan afal produk = unit reject total × porsi afal terjual × harga bersih afal.
Hasilnya diakui sebagai pendapatan "produk sampingan" pada bulan yang sama, dianggap tunai (tanpa piutang), dan dikenai PPN keluaran penuh pada tarif umum. Biaya reject tidak dipisah: seluruh biaya produksi dibebankan ke unit bagus (K-35). Harga afal tidak diindeks dan tidak terkena skenario harga. Produk steril tidak punya porsi afal terjual (reject dimusnahkan), jadi penjualan afalnya nol.
Input: L3.PRD24.AFAL_JUAL_PCT (mengisi L2.E2.GRADE2_PCT), L3.PRD24.NRV_AFAL (mengisi L2.E2.NRV_GRADE2); jangan mengisi kedua baris engine itu.

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal + penjualan afal semua produk. Tidak ada kanal internal (eliminasi nol).
Input: L2.E2.PORSI_INTERNAL (kosong).

**K-17 Blok engine yang tidak dipakai paket ini.** Semua input blok berikut kosong, sehingga blok netral (tidak menghasilkan angka). Bila diisi, maknanya:
- liabilitas rabat dan retur terutang (hari rabat terutang, hari retur terutang) dengan tagihan bruto pasangannya, dan aset hak pengembalian barang (porsi barang retur dipulihkan pada biaya pokok): kosong;
- garansi produk (persen pendapatan neto, nilai per unit terjual, porsi saldo provisi dipakai per bulan) ke beban pokok dan provisi garansi: kosong;
- royalti (persen pendapatan neto, royalti minimum per bulan, hari bayar): kosong;
- PPnBM (tarif, hari setor) dengan utang dan piutang PPnBM: kosong;
- cukai, pita, pajak rokok, dan jaminan penundaannya; PPN hasil tembakau atas harga eceran: kosong;
- cadangan penurunan nilai barang jadi ke nilai bersih terealisasi per unit, dan cadangan usang bahan dan barang jadi (persen saldo): kosong;
- kapitalisasi biaya pengembangan dari pool SDM pabrik (porsi dikapitalisasi, masa amortisasi, sisa masa saldo awal): kosong, jadi pool 1 dan 2 seluruhnya tetap di overhead (K-29);
- porsi rework (K-25), stasiun titik pakai bahan proses (K-25), dan tarif borongan khusus per produk (K-33): kosong;
- harga bahan dalam USD (K-26): kosong.

Penghapusan barang jadi **dipakai** di paket ini (K-23, K-35), bukan blok netral.
Input: L2.E2.HARI_LIAB_DISKON, L2.E2.HARI_LIAB_RETUR, L2.E2.HAK_KEMBALI_PCT, L2.E2.GARANSI_PCT, L2.E2.GARANSI_UNIT, L2.E2.GARANSI_PAKAI_PCT, L2.E2.ROYALTI_PCT, L2.E2.ROYALTI_MIN, L2.E2.HARI_BAYAR_ROYALTI, L2.E2.PPNBM_TARIF, L2.E2.HARI_SETOR_PPNBM, L2.E2.PUNGUT_TARIF, L2.E2.PUNGUT_PAJAK_PCT, L2.E2.PUNGUT_PORSI_KELUAR, L2.E2.PUNGUT_RUSAK_PCT, L2.E2.PUNGUT_DIO_PITA, L2.E2.PUNGUT_TUNDA_PCT, L2.E2.PUNGUT_HARI_TUNDA, L2.E2.PUNGUT_JAMINAN_PCT, L2.E2.PUNGUT_REFUND_PCT, L2.E2.PPN_HT_HJE, L2.E2.PPN_HT_TARIF, L2.E2.CAD_NRV_UNIT, L2.E2.USANG_BAHAN_PCT, L2.E2.USANG_JADI_PCT, L2.E2.PORSI_KAPITAL, L2.E2.MASA_AMORT_PENGEMBANGAN, L2.E2.SISA_MASA_PENGEMBANGAN_AWAL, L2.E2.REWORK_PCT, L2.E2.STASIUN_PROSES, L2.E2.TARIF_BORONG_PRODUK.

---

## C. Kapasitas, rute, dan rencana produksi

**K-20 Jam tersedia (shift dasar).** Jam kerja kotor stasiun = hari kerja (K-05) × jumlah shift × jam efektif per shift × jumlah lini. Persen henti stasiun = henti lain + (jam per setup × jumlah setup per bulan) ÷ jam kerja kotor; bila jam kerja kotor nol, bagian setup nol. Jam tersedia = jam kerja kotor × (1 − persen henti). Inspeksi dan kemas tidak punya setup (bagian setup nol).
Kapasitas nominal per jam, operator per lini, dan jumlah pekerja harian hanya dipakai pembanding kapasitas dan cek jumlah orang (memo, tidak memengaruhi laporan).
Input: L3.PRD24.LINI_L3 (mengisi L2.E2.LINI), L3.PRD24.SHIFT_L3 (mengisi L2.E2.SHIFT), L3.PRD24.JAM_SHIFT_L3 (mengisi L2.E2.JAM_SHIFT), L3.PRD24.HENTI_LAIN_PCT, L3.PRD24.SETUP_JAM, L3.PRD24.SETUP_KALI (ketiganya mengisi L2.E2.HENTI_PCT; jangan mengisi L2.E2.LINI, L2.E2.SHIFT, L2.E2.JAM_SHIFT, L2.E2.HENTI_PCT). Memo: L3.PRD24.KAP_JAM_L3 (mengisi L2.E2.KAP_JAM), L3.PRD24.ORANG_LINI (mengisi L2.E2.ORANG_PER_LINI), L2.E2.HC_HARIAN.

**K-21 Urutan stasiun dan rute produk.** Enam stasiun, berurutan dari hulu ke hilir menurut daftar anggota (bagian P): compounding, lini celup, perakitan masker, potong dan lipat kasa, sterilisasi, inspeksi dan kemas. Satu daftar berlaku untuk semua produk. Sel produk × stasiun yang ditandai "tidak lewat" (nilai `YA`) berarti produk itu tidak melewati stasiun itu. Rute di paket ini:
- sarung tangan: compounding → lini celup → inspeksi dan kemas;
- masker medis: perakitan masker → inspeksi dan kemas;
- kasa dan perban: potong dan lipat kasa → inspeksi dan kemas;
- produk steril: potong dan lipat kasa → sterilisasi → inspeksi dan kemas.

Input: L2.E2.TIDAK_LEWAT.

**K-21a Alur unit antarstasiun dan reject.** Persen reject suatu stasiun adalah persen dari unit yang **masuk** stasiun itu. Untuk produk p:
- Faktor hilir stasiun s = hasil kali (1 − reject) atas stasiun **yang dilewati** p, dari s sampai stasiun terakhir dalam daftar. Reject stasiun yang tidak dilewati diabaikan (faktor 1).
- Unit masuk stasiun s = volume produksi (K-23) ÷ faktor hilir s, bila p melewati s; nol bila tidak.
- Unit keluar stasiun = unit masuk × (1 − reject stasiun). Unit keluar stasiun terakhir yang dilewati = volume produksi.
- **Input produksi** produk = volume produksi ÷ faktor hilir stasiun pertama dalam daftar = volume produksi ÷ hasil kali (1 − reject) semua stasiun yang dilewati. Nilainya sama dengan unit masuk stasiun pertama yang dilewati produk itu.
- Unit boleh pecahan; tidak ada pembulatan.

Input: L3.PRD24.REJECT_STASIUN (mengisi L2.E2.REJECT_PCT; jangan mengisi L2.E2.REJECT_PCT).

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin stasiun = jumlah atas produk dari unit **masuk** stasiun × jam mesin per unit masuk. Jam orang dihitung dengan cara yang sama memakai jam orang per unit masuk. Utilisasi stasiun = jam mesin ÷ jam tersedia **shift dasar** (K-20), nol bila jam tersedia nol; nilainya boleh di atas 1. Utilisasi penentu = utilisasi tertinggi di antara keenam stasiun (titik sempit). Jam mesin dan jam orang **per produk** = jumlah atas semua stasiun.
Input: L3.PRD24.JAM_MESIN_STD (mengisi L2.E2.JAM_MESIN_UNIT), L3.PRD24.JAM_ORANG_STD (mengisi L2.E2.JAM_ORANG_UNIT); jangan mengisi kedua baris engine itu.

**K-22a Shift tambahan.** Stasiun boleh punya shift cadangan. Di paket ini hanya lini celup yang punya shift cadangan (satu).
- Jam mesin satu shift = hari kerja × jam efektif per shift × jumlah lini × (1 − persen henti stasiun, K-20).
- Kekurangan jam = max(0; jam mesin dibutuhkan − jam tersedia shift dasar).
- Shift tambahan yang dibuka = min(shift cadangan; kekurangan jam ÷ jam mesin satu shift, **dibulatkan ke atas ke bilangan bulat**). Bila shift cadangan kosong atau jam satu shift nol, tidak ada shift dibuka.
- Biaya shift tambahan stasiun = shift dibuka × biaya per shift per bulan × indeks upah × (1 + skenario upah). Biaya ini melompat saat shift dibuka; tidak bergantung pada berapa jam yang benar-benar kurang.
- Biaya ini **tidak** termasuk upah harian dan borongan engine (K-33 bagian 1); ia ditambahkan sesudahnya pada angka upah harian dan borongan yang dikirim ke lapis umum (K-38, K-52). Ia ikut dasar utang gaji (K-56), tidak menambah dasar BPJS, dan dibebankan ke produk menurut K-33 bagian 2.
- Shift tambahan **tidak** mengubah utilisasi (K-22) dan faktor serap (K-31). Jam tersedia termasuk shift tambahan hanya dipakai cek kapasitas.

Input: L2.E2.SHIFT_CADANGAN, L2.E2.BIAYA_SHIFT_DASAR.

**K-23 Rencana barang jadi dan penghapusan.** Untuk tiap produk (box):
- Target stok akhir barang jadi = volume jual produk bulan berikut (semua kanal, K-10, K-03) × hari stok barang jadi ÷ hari kalender **bulan itu**.
- Unit dihapus (rusak atau usang di gudang) = stok barang jadi **awal** bulan (= stok akhir bulan lalu; Januari: saldo pembuka) × persen penghapusan produk itu. Unit boleh pecahan.
- Volume produksi (unit bagus) = volume jual + target stok akhir + unit dihapus − stok awal, minimal nol. Jadi unit yang dihapus diganti produksi bulan itu.
- Stok akhir = stok awal + produksi − jual − dihapus.

Input: L3.PRD24.HARI_FG (mengisi L2.E2.DIO_JADI), L3.PRD24.HAPUS_PCT (mengisi L2.E2.PENGHAPUSAN_PCT); jangan mengisi kedua baris engine itu.
Saldo awal: L2.E2.STOK_JADI_UNIT.

---

## D. Bahan dan energi

**K-24 Resep per box.** Angka resep per produk × bahan diisi dari lapis khusus:
- bahan berkelompok FORMULA (atribut kelompok bahan: lateks atau nitril, bahan kimia compound, non-woven dan komponen masker, kain kasa dan kapas): koefisien bahan per box. Koefisien yang diisi untuk bahan berkelompok LAIN diabaikan;
- jasa sterilisasi EO: siklus per box = 1 ÷ (box per palet produk × palet per siklus), bila hasil kali itu tidak nol; nol bila salah satunya kosong. Box per palet hanya diisi untuk produk steril (60 box per palet × 20 palet per siklus = 1/1.200 siklus per box), sehingga tiga produk lain tidak memakai jasa ini. Jasa luar ini diperlakukan sebagai bahan, lewat persediaan bahan (K-26);
- kemasan primer: kemasan primer per box;
- box dan karton: box dan karton per box.

Bahan tanpa angka untuk suatu produk bernilai nol. Resep ini dipakai untuk pemakaian (K-25).
Input: L3.PRD24.KOEF_BAHAN, L3.PRD24.KELOMPOK_BAHAN, L3.PRD24.BOX_PER_PALET, L3.PRD24.PALET_PER_SIKLUS, L3.PRD24.KEMASAN_PRIMER_BOX, L3.PRD24.KARTON_BOX (semuanya mengisi L2.E2.RESEP; jangan mengisi L2.E2.RESEP).

**K-25 Pemakaian bahan menurut basis pakai.** Tiap bahan punya basis pakai:
- **MASUK** (bahan yang ikut massa masuk proses): input produksi (K-21a) × resep × (1 − porsi rework produk; kosong di paket ini, jadi × 1);
- **PROSES** (bahan yang dipakai di stasiun titik pakai): jumlah unit **keluar** stasiun bertanda titik pakai × resep. Tidak dipakai di paket ini (tidak ada bahan berbasis PROSES dan tidak ada stasiun titik pakai);
- **BAGUS** (bahan yang mengikuti unit bagus): volume produksi (K-23) × resep.

Basis lain atau kosong diperlakukan seperti MASUK. Pemakaian rencana produk × bahan = pemakaian menurut basis × (1 + selisih pemakaian bahan itu). Pemakaian per bahan = jumlah atas produk.
Di paket ini: empat bahan FORMULA berbasis MASUK (jadi ikut reject semua stasiun); jasa sterilisasi EO, kemasan primer, dan box dan karton berbasis BAGUS. Jasa sterilisasi EO tidak punya selisih pemakaian.
Input: L2.E2.BASIS_PAKAI, L3.PRD24.SELISIH_PAKAI_STD (mengisi L2.E2.SELISIH_PAKAI; jangan mengisi L2.E2.SELISIH_PAKAI).

**K-26 Harga landed dan pembelian bahan.**
- Harga landed per satuan **diterima** = (harga pesanan beli × (1 − porsi lot ditolak atau dipotong) + ongkos angkut masuk per satuan) ÷ (1 − susut terima). Bila susut terima = 100%, harga landed nol. Harga pesanan dan ongkos angkut tidak diindeks inflasi. Untuk jasa sterilisasi EO satuannya siklus: 15 juta per siklus + angkut 0,5 juta, tanpa potongan dan susut.
- Harga bahan = (harga landed + harga USD × kurs) × (1 + skenario bahan). Harga tanpa PPN.
- Target stok akhir bahan (satuan) = pemakaian bahan bulan berikut (K-03) × hari stok bahan ÷ hari kalender bulan itu.
- Pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol. Pembelian (Rp) = pembelian satuan × harga bahan.
- Jasa sterilisasi EO tidak punya hari stok dan saldo awal, sehingga pembeliannya sama dengan pemakaiannya. Jasa ini ikut utang usaha bahan (K-91) dan PPN masukan (K-81) seperti bahan lain.

Input: L3.PRD24.HARGA_PO, L3.PRD24.POTONGAN_LOT, L3.PRD24.ONGKOS_ANGKUT, L3.PRD24.SUSUT_TERIMA (hasilnya mengisi L2.E2.HARGA_LOKAL; jangan mengisi L2.E2.HARGA_LOKAL), L2.E2.HARGA_USD (kosong), L1.1.KURS, L3.PRD24.HARI_STOK (mengisi L2.E2.DIO_BAHAN; jangan mengisi L2.E2.DIO_BAHAN).

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan); bila pembaginya nol, harga rata-rata nol. Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian; stok akhir satuan = stok awal + pembelian − pemakaian. Biaya bahan per produk = pemakaian produk itu × harga rata-rata bahan.
Saldo awal: L2.E2.STOK_UNIT, L2.E2.SALDO_BAHAN.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: unit **keluar** stasiun × pemakaian energi per unit keluar × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas stasiun dan jenis energi (listrik, gas). Energi di stasiun yang tidak dilewati produk nol karena unit keluarnya nol. Gas hanya dipakai sarung tangan di lini celup.
Input: L3.PRD24.ENERGI_STD (mengisi L2.E2.ENERGI_UNIT), L3.PRD24.HARGA_ENERGI_L3 (mengisi L2.E2.HARGA_ENERGI); jangan mengisi kedua baris engine itu.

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
| 9 | Mutu dan sanitasi | Dasar × indeks inflasi | TETAP | volume produksi (unit bagus) |
| 10 | Asuransi pabrik | Dasar × indeks inflasi | TETAP | jam mesin |

Porsi biaya bersama engine = 1 (100%) karena paket hanya berisi satu engine. Pool 1 dan 2 tidak dikapitalisasi (K-17). Pool 3 memuat penyusutan aset hak guna gudang karantina dan barang jadi yang bertujuan PABRIK (K-64), mulai Februari, dan penyusutan ruang aerasi steril baru mulai bulan siap pakainya (K-61, K-62).
Input: L2.E2.POOL_LISTRIK_DASAR, L2.E2.POOL_AIR_DASAR, L2.E2.POOL_PEML_MESIN_DASAR, L2.E2.POOL_PEML_BANG_DASAR, L2.E2.POOL_RT_PABRIK_DASAR, L2.E2.POOL_MUTU_DASAR, L2.E2.POOL_ASURANSI_PABRIK_DASAR, L2.E2.LUAS_PRODUK, L2.E2.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 masing-masing punya tarif per jam mesin, pada harga awal. Bagian mengikuti kegiatan pool itu = tarif × jumlah jam mesin semua produk bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead pabrik tunai (K-38), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap (nol bila jumlah jam mesin nol). Ia menambah overhead per produk (K-34).

Input: L2.E2.POOL_LISTRIK_TARIF, L2.E2.POOL_AIR_TARIF, L2.E2.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap; di paket ini porsi variabel hanya diisi untuk listrik pabrik (50%), air dan utilitas (40%), dan pemeliharaan mesin (30%), sehingga pool 1 (bersifat SEMI) pun seluruhnya tetap.
Input: L3.PRD24.POOL_VAR_L3 (mengisi L2.E2.POOL_VAR_PCT; jangan mengisi L2.E2.POOL_VAR_PCT).

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu (K-22) ÷ utilisasi kapasitas normal). Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak masuk persediaan. Bila utilisasi di atas normal, overhead tetap tidak diserap lebih dari 100%. Bila jumlah basis alokasi suatu pool semua produk nol, seluruh bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (tidak terjadi di paket ini).
Input: L3.PRD24.UTIL_NORMAL (mengisi L2.E2.KAP_NORMAL; jangan mengisi L2.E2.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk: jam orang per produk, jam mesin per produk (K-22), luas per produk, atau volume produksi (unit bagus, K-23).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a).

Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool.

**K-33 Upah langsung per produk.** Biaya SDM kelompok LANGSUNG (K-58) × porsi biaya bersama dibebankan ke produk dalam tiga bagian, tanpa faktor serap:
1. **Upah harian dan borongan, ditelusuri langsung.** Upah variabel produk = (jam orang produk di stasiun berbasis JAM × tarif jam harian + unit **keluar** produk di stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Bila tarif borongan khusus produk di stasiun itu diisi, tarif khusus itulah yang dipakai untuk produk itu (kosong di paket ini). Stasiun berbasis BULANAN tidak menimbulkan upah variabel. Bagian ini **tidak** memuat biaya shift tambahan.
2. **Biaya shift tambahan (K-22a).** Biaya shift stasiun dibagi ke produk menurut porsi jam mesin produk **di stasiun itu** (unit masuk × jam mesin per unit masuk) terhadap jam mesin stasiun itu; nol bila jam mesin stasiun nol. Di paket ini lini celup hanya dilewati sarung tangan, jadi seluruh biaya shift lini celup jatuh ke sarung tangan.
3. **Sisa** = biaya SDM LANGSUNG × porsi biaya bersama − upah harian dan borongan seluruhnya **termasuk** biaya shift (K-52). Sisa ini adalah gaji bulanan, THR, bonus, dan BPJS kelompok LANGSUNG. Sisa dibagi menurut porsi jam orang produk (semua stasiun) terhadap jumlah jam orang semua produk.

Upah langsung produk = bagian 1 + bagian 2 + bagian 3. Jumlah atas produk sama dengan biaya SDM LANGSUNG × porsi biaya bersama. Upah staf pabrik dan pekerja tidak langsung masuk pool, bukan upah langsung.
Basis upah stasiun di paket ini: BULANAN untuk compounding, lini celup, dan sterilisasi; JAM untuk perakitan masker dan potong dan lipat kasa; BORONG untuk inspeksi dan kemas (350 per box keluar).
Input: L3.PRD24.BASIS_UPAH_L3 (mengisi L2.E2.BASIS_UPAH), L3.PRD24.TARIF_BORONG_L3 (mengisi L2.E2.TARIF_BORONG), L1.9.TARIF_JAM_HARIAN; jangan mengisi L2.E2.BASIS_UPAH dan L2.E2.TARIF_BORONG.

**K-34 Biaya produksi dan barang dalam proses.** Biaya produksi produk bulan itu = biaya bahan (K-27) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (alokasi pool + bagian mengikuti kegiatan, K-32). Hari barang dalam proses produk = hari proses sampai sebelum karantina + hari karantina sampai rilis (karantina kosong untuk masker dan kasa, jadi nol). Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari barang dalam proses produk ÷ hari kalender bulan itu. WIP tidak dilacak dalam unit. Biaya selesai (pindah ke barang jadi) = biaya produksi + WIP awal − WIP akhir − varians produksi produk (nol pada bulan BP, K-36).
Input: L3.PRD24.HARI_PROSES, L3.PRD24.HARI_KARANTINA (keduanya dijumlah mengisi L2.E2.HARI_WIP; jangan mengisi L2.E2.HARI_WIP).
Saldo awal: L2.E2.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Biaya per box = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal unit + volume produksi); nol bila pembaginya nol. Beban pokok produk = volume jual (dikirim, semua kanal) × biaya per box. Afkir = unit dihapus (K-23) × biaya per box yang sama, dibebankan ke "Beban pokok – afkir dan kedaluwarsa". Saldo akhir = saldo awal + biaya selesai − beban pokok − afkir.
Saldo awal: L2.E2.SALDO_JADI.

**K-36 Varians produksi.** Pada bulan BP varians nol. Varians hanya timbul di bulan aktual sebagai selisih biaya produksi menurut GL terhadap kartu biaya, lalu dibagi ke produk menurut porsi biaya produksi.
Input: L2.E2.COGM_GL, L2.E2.COGM_KARTU, L2.E2.PAKAI_GL (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok semua produk (K-35) + beban kapasitas menganggur (K-31) + afkir semua produk (K-35) + varians (nol) + pos blok yang tidak dipakai (nol, K-17: cukai, penurunan nilai, garansi, amortisasi pengembangan, royalti, hak pengembalian, usang).

**K-38 Angka engine yang dipakai lapis umum.**
- Upah harian dan borongan kelompok LANGSUNG yang dikirim ke lapis umum (K-52) = upah variabel semua produk (K-33 bagian 1) + biaya shift semua stasiun (K-22a). Angka engine "upah harian dan borongan" sendiri (pos rinci) **tidak** memuat biaya shift; penjumlahan dengan biaya shift baru terjadi di angka yang dikirim ke lapis umum.
- Overhead pabrik tunai = jumlah biaya pool 4–10 (bagian dasar + bagian mengikuti kegiatan) + energi proses semua produk. Angka ini masuk akrual (K-66) dan dasar pembelian non-bahan (K-81, K-92).
- Pembelian bahan (Rp) semua bahan, termasuk jasa sterilisasi EO, masuk PPN masukan (K-81) dan utang usaha bahan (K-91).
- Persediaan (K-94) = saldo bahan + barang dalam proses + barang jadi.
- Engine tidak punya aset operasi lain, liabilitas operasi lain, aset tetap sendiri, beban keuangan, pendapatan investasi, PPh final, atau koreksi fiskal di paket ini: semuanya nol.
