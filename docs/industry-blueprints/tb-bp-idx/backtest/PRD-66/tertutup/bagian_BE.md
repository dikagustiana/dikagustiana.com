## B. Penjualan dan pendapatan

**K-10 Pengakuan pendapatan dan volume jual.** Pendapatan diakui pada bulan rokok dikirim ke pelanggan (kendali beralih saat penyerahan). Tidak ada pendapatan diterima di muka, konsinyasi, atau penjualan internal.
- Volume jual per produk × kanal (pak) diisi langsung dari lapis khusus (penjualan pak per saluran), per bulan. Tidak ada porsi tertahan atau penjualan hilang.
- Volume jual setelah skenario = volume jual × (1 + skenario volume). Angka inilah yang dipakai di semua kebijakan berikut (pendapatan, dasar PPN hasil tembakau K-16a, pengiriman K-40, target stok K-23, beban cukai K-35b dan K-35c).
- Pendapatan kotor = volume jual setelah skenario × harga transaksi setelah skenario (K-10a).

Input: L3.PRD66.VOL_PAK (mengisi L2.E2.VOL_JUAL; jangan mengisi L2.E2.VOL_JUAL).

**K-10a Harga transaksi per produk × kanal.** Harga per pak diisi langsung per produk × kanal: harga ke distributor dan grosir, **tanpa PPN** dan **tanpa cukai terpisah** (cukai sudah melekat di harga; tidak ada baris cukai di pendapatan). Harga tidak diindeks. Isian berperiode menimpa isian semua bulan (`*`) untuk bulan itu saja: di paket ini harga kretek mesin ke grosir dan pengecer besar 13.800 di Januari–Februari dan 14.000 di Maret. Harga setelah skenario = harga × (1 + skenario harga). Harga jual eceran (K-16a) bukan harga transaksi dan tidak dipakai di pendapatan.
Input: L3.PRD66.HARGA_PAK (mengisi L2.E2.HARGA; jangan mengisi L2.E2.HARGA).

**K-11 Potongan dagang.** Persen dari pendapatan kotor, sama untuk semua produk di satu kanal (diskon tunai, bonus volume, dan promosi), dipotong di faktur: distributor wilayah 2%, grosir dan pengecer besar 1%. Mengurangi pendapatan neto dan dasar piutang. Tidak ada liabilitas rabat terutang (K-17).
Input: L3.PRD66.DISKON_KANAL (mengisi L2.E2.DISKON_PCT; jangan mengisi L2.E2.DISKON_PCT).

**K-12 Klaim pelanggan.** Tidak ada (kosong, nol).
Input: L2.E2.KLAIM_PCT.

**K-13 Retur penjualan.** Retur kemasan rusak = persen retur produk × kanal × (pendapatan kotor − potongan dagang), diakui pada bulan penjualan dan mengurangi pendapatan neto. Barang retur **tidak** kembali ke persediaan dan volume jual (pengiriman, beban pokok, beban cukai) tidak dikurangi retur. Rokok putih mesin ke grosir dan pengecer besar tidak punya persen retur (nol). Tidak ada biaya tarik atau musnah retur (beban penjualan khusus engine kosong).
Input: L3.PRD66.RETUR_PAK (mengisi L2.E2.RETUR_PCT; jangan mengisi L2.E2.RETUR_PCT), L2.E2.BEBAN_JUAL_LAIN (kosong).

**K-14 Pendapatan neto.** Per produk × kanal = kotor − potongan − klaim (nol) − retur. Inilah dasar piutang (K-90) dan komisi (K-41). Dasar PPN keluaran **bukan** pendapatan neto, melainkan K-16a.

**K-15 Penjualan afal dan reject.** Tidak ada penjualan afal: porsi afal terjual dan harga afal kosong. Seluruh reject dan susut proses (K-21a) dibuang tanpa hasil, dan biayanya tetap dibebankan ke pak bagus (K-35).
Input: L2.E2.GRADE2_PCT, L2.E2.NRV_GRADE2 (keduanya kosong).

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal (+ penjualan afal, nol). Tidak ada kanal internal (eliminasi nol).
Input: L2.E2.PORSI_INTERNAL (kosong).

**K-16a Dasar PPN hasil tembakau.** Untuk produk yang tarif efektif PPN hasil tembakaunya diisi (di paket ini ketiga produk), PPN keluaran tidak dihitung dari harga transaksi, tetapi dari harga jual eceran (HJE):
- HJE per pak = HJE per batang × batang per pak (K-24).
- Dasar PPN setara produk × kanal = volume jual setelah skenario × HJE per pak × tarif efektif PPN hasil tembakau ÷ tarif PPN umum (L1.13.TARIF_PPN). Dasar setara inilah yang **menggantikan** pendapatan neto produk itu di dasar PPN keluaran kanal (K-80). Dengan porsi kena PPN kanal 100%, PPN keluaran produk itu = volume jual × HJE per pak × tarif efektif (9,9%).
- Selisih dasar = dasar setara − pendapatan neto produk × kanal; selisih ini hanya mengubah PPN keluaran. Pendapatan, piutang (K-90), dan komisi tetap memakai pendapatan neto.
- Produk yang tarif efektifnya kosong memakai dasar biasa (pendapatan neto). HJE tidak diindeks dan tidak terkena skenario harga.
- PPN hasil tembakau dicatat sebagai PPN keluaran bulan penjualan; pembayarannya mengikuti setoran PPN lapis umum (K-82). Tidak ada saldo PPN dibayar di muka saat tebus pita (memo saja, bagian O).

Input: L3.PRD66.HJE_BATANG (dikali batang per pak, mengisi L2.E2.PPN_HT_HJE; jangan mengisi L2.E2.PPN_HT_HJE), L3.PRD66.TARIF_PPN_HT (mengisi L2.E2.PPN_HT_TARIF; jangan mengisi L2.E2.PPN_HT_TARIF).

**K-17 Blok engine yang tidak dipakai paket ini.** Semua input blok berikut kosong, sehingga blok netral (tidak menghasilkan angka). Bila diisi, maknanya:
- liabilitas rabat dan retur terutang (hari rabat terutang, hari retur terutang) dengan tagihan bruto pasangannya, dan aset hak pengembalian barang: kosong;
- garansi produk (persen pendapatan neto, nilai per unit terjual, porsi saldo provisi dipakai): kosong;
- royalti (persen pendapatan neto, minimum per bulan, hari bayar): kosong;
- PPnBM (tarif, hari setor) dengan utang dan piutang PPnBM: kosong;
- cadangan usang bahan dan barang jadi (persen saldo): kosong;
- kapitalisasi biaya pengembangan dari pool SDM pabrik: kosong, jadi pool 1 dan 2 seluruhnya tetap di overhead (K-29);
- porsi rework (K-25) dan harga bahan dalam USD (K-26): kosong;
- tarif borongan **stasiun** di engine: sengaja kosong, karena upah borongan paket ini memakai tarif **per produk** (K-33). Bila diisi, tarif stasiun hanya berlaku untuk produk yang tarif borongan produknya kosong;
- penanda rute "tidak lewat": kosong, jadi **semua produk melewati semua stasiun** (K-21).

Blok **pungutan cukai, pita, pajak rokok, dan jaminan penundaan** (K-35a–K-35d), **PPN hasil tembakau** (K-16a), **cadangan penurunan nilai ke nilai bersih terealisasi** (K-35e), **basis pakai PROSES dengan stasiun titik pakai** (K-25), dan **penghapusan barang jadi** (K-23) dipakai di paket ini.
Input: L2.E2.HARI_LIAB_DISKON, L2.E2.HARI_LIAB_RETUR, L2.E2.HAK_KEMBALI_PCT, L2.E2.GARANSI_PCT, L2.E2.GARANSI_UNIT, L2.E2.GARANSI_PAKAI_PCT, L2.E2.ROYALTI_PCT, L2.E2.ROYALTI_MIN, L2.E2.HARI_BAYAR_ROYALTI, L2.E2.PPNBM_TARIF, L2.E2.HARI_SETOR_PPNBM, L2.E2.USANG_BAHAN_PCT, L2.E2.USANG_JADI_PCT, L2.E2.PORSI_KAPITAL, L2.E2.MASA_AMORT_PENGEMBANGAN, L2.E2.SISA_MASA_PENGEMBANGAN_AWAL, L2.E2.REWORK_PCT, L2.E2.TARIF_BORONG, L2.E2.HARGA_USD, L2.E2.TIDAK_LEWAT.

---

## C. Kapasitas, rute, dan rencana produksi

**K-20 Jam tersedia (shift dasar).** Jam tersedia stasiun = hari kerja (K-05) × jumlah shift × jam efektif per shift × jumlah lini atau mesin × (1 − persen henti). Persen henti diisi langsung (tanpa bagian setup).
Kapasitas per jam (pak), operator per lini per shift, dan jumlah pelinting harian hanya dipakai pembanding kapasitas dan cek jumlah orang (memo, tidak memengaruhi laporan). Kapasitas linting per jam dalam pak = batang baik per jam per mesin ÷ isi pak standar (nol bila isi pak standar kosong).
Input: L3.PRD66.LINI_ST (mengisi L2.E2.LINI), L3.PRD66.SHIFT_ST (mengisi L2.E2.SHIFT), L3.PRD66.JAM_SHIFT_ST (mengisi L2.E2.JAM_SHIFT), L3.PRD66.HENTI_ST (mengisi L2.E2.HENTI_PCT); jangan mengisi keempat baris engine itu. Memo: L3.PRD66.KAP_JAM_RACIK, L3.PRD66.KAP_JAM_KEMAS, L3.PRD66.BATANG_PER_JAM, L3.PRD66.ISI_PAK_STD (ketiganya mengisi L2.E2.KAP_JAM; jangan mengisi L2.E2.KAP_JAM), L3.PRD66.ORANG_STASIUN (mengisi L2.E2.ORANG_PER_LINI), L2.E2.HC_HARIAN.

**K-21 Urutan stasiun dan rute produk.** Tiga stasiun, berurutan dari hulu ke hilir menurut daftar anggota (bagian P): racik dan saus → linting → kemas dan pita. Tidak ada sel "tidak lewat", jadi ketiga produk melewati ketiga stasiun. Kretek lintingan tangan melewati stasiun linting secara manual: jam mesin dan energi linting untuk produk itu kosong (nol), tetapi unit masuk, unit keluar, reject, dan jam orangnya tetap dihitung.
Input: L2.E2.TIDAK_LEWAT (kosong).

**K-21a Alur unit antarstasiun dan reject.** Semua unit dinyatakan dalam pak setara. Persen reject suatu stasiun adalah persen dari unit yang **masuk** stasiun itu: di racik dan saus = susut proses racikan; di linting = batang cacat; di kemas dan pita = pak cacat. Untuk produk p:
- Faktor hilir stasiun s = hasil kali (1 − reject) dari s sampai stasiun terakhir.
- Unit masuk stasiun s = volume produksi (K-23) ÷ faktor hilir s.
- Unit keluar stasiun = unit masuk × (1 − reject stasiun). Unit keluar kemas dan pita = volume produksi.
- **Input produksi** = unit masuk racik dan saus = volume produksi ÷ hasil kali (1 − reject) ketiga stasiun.
- Unit boleh pecahan; tidak ada pembulatan.

Input: L3.PRD66.SUSUT_RACIK, L3.PRD66.REJECT_LINTING, L3.PRD66.REJECT_KEMAS (ketiganya mengisi L2.E2.REJECT_PCT; jangan mengisi L2.E2.REJECT_PCT). Memo: yield racikan = 1 − susut racikan.

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin stasiun = jumlah atas produk dari unit **masuk** stasiun × jam mesin per pak. Jam orang dihitung dengan cara yang sama memakai jam kru per pak (kretek lintingan tangan di linting: 0,04 jam per pak). Utilisasi stasiun = jam mesin ÷ jam tersedia **shift dasar** (K-20), nol bila jam tersedia nol; boleh di atas 1. Utilisasi penentu = utilisasi tertinggi di antara ketiga stasiun (di masukan ini kemas dan pita). Jam mesin dan jam orang **per produk** = jumlah atas ketiga stasiun.
Input: L3.PRD66.JAM_MESIN_PAK (mengisi L2.E2.JAM_MESIN_UNIT), L3.PRD66.JAM_ORANG_PAK (mengisi L2.E2.JAM_ORANG_UNIT); jangan mengisi kedua baris engine itu.

**K-22a Shift tambahan.** Stasiun boleh punya shift cadangan. Di paket ini hanya kemas dan pita yang punya shift cadangan (satu), dengan biaya dasar 60 juta per shift per bulan.
- Jam mesin satu shift = hari kerja × jam efektif per shift × jumlah lini × (1 − persen henti).
- Kekurangan jam = max(0; jam mesin dibutuhkan − jam tersedia shift dasar).
- Shift tambahan yang dibuka = min(shift cadangan; kekurangan jam ÷ jam mesin satu shift, **dibulatkan ke atas ke bilangan bulat**). Bila shift cadangan kosong atau jam satu shift nol, tidak ada shift dibuka.
- Biaya shift tambahan = shift dibuka × biaya per shift × indeks upah × (1 + skenario upah). Biaya melompat saat shift dibuka; tidak bergantung pada berapa jam yang kurang.
- Biaya ini **tidak** termasuk upah borongan engine (K-33 bagian 1); ia ditambahkan sesudahnya pada angka upah harian dan borongan yang dikirim ke lapis umum (K-38, K-52). Ia ikut dasar utang gaji (K-56), tidak menambah dasar BPJS, dan dibebankan ke produk menurut K-33 bagian 2.
- Shift tambahan **tidak** mengubah utilisasi (K-22) dan faktor serap (K-31). Jam tersedia termasuk shift tambahan hanya dipakai cek kapasitas (memo).

Input: L2.E2.SHIFT_CADANGAN, L2.E2.BIAYA_SHIFT_DASAR.

**K-23 Rencana barang jadi dan penghapusan.** Untuk tiap produk (pak):
- Target stok akhir barang jadi = volume jual produk bulan berikut (semua kanal, K-10, K-03) × hari persediaan barang jadi ÷ hari kalender **bulan itu**.
- Unit dihapus (afkir atau kedaluwarsa di gudang) = stok barang jadi **awal** bulan (Januari: saldo pembuka) × persen afkir produk itu.
- Volume produksi (pak bagus berpita) = volume jual + target stok akhir + unit dihapus − stok awal, minimal nol.
- Stok akhir = stok awal + produksi − jual − dihapus.

Input: L3.PRD66.HARI_JADI (mengisi L2.E2.DIO_JADI), L3.PRD66.AFKIR_PCT (mengisi L2.E2.PENGHAPUSAN_PCT); jangan mengisi kedua baris engine itu.
Saldo awal: L2.E2.STOK_JADI_UNIT.

---

## D. Bahan dan energi

**K-24 Resep per pak.** Lima bahan, angka per pak dari lapis khusus:
- tembakau daun (kg) = gram per batang × batang per pak × (1 − porsi cengkeh) ÷ 1.000;
- cengkeh (kg) = gram per batang × batang per pak × porsi cengkeh ÷ 1.000. Rokok putih mesin tidak punya porsi cengkeh (kosong), jadi cengkehnya nol dan seluruh racikannya daun;
- saus dan perisa (kg per pak), kertas rokok dan filter (satuan per pak), kemasan pak dan karton (satuan per pak): diisi langsung.

Gram per batang adalah berat racikan per batang sebelum susut proses (susut ditangani lewat reject racik, K-21a). Pita cukai bukan bahan (K-35a).
Input: L3.PRD66.GRAM_BATANG, L3.PRD66.ISI_PAK, L3.PRD66.PORSI_CENGKEH, L3.PRD66.SAUS_PAK, L3.PRD66.KERTAS_PAK, L3.PRD66.KEMASAN_PAK (semuanya mengisi L2.E2.RESEP; jangan mengisi L2.E2.RESEP).

**K-25 Pemakaian bahan menurut basis pakai.** Tiap bahan punya basis pakai:
- **MASUK** (tembakau daun, cengkeh, saus dan perisa): input produksi (K-21a) × resep × (1 − porsi rework; kosong, jadi × 1). Bahan ini ikut menanggung susut racik, reject linting, dan reject kemas;
- **PROSES** (kertas rokok dan filter): jumlah unit **keluar** stasiun bertanda titik pakai × resep. Satu-satunya stasiun titik pakai adalah linting, jadi pemakaian kertas = unit keluar linting × kertas per pak (ikut reject kemas, tidak ikut susut racik dan reject linting);
- **BAGUS** (kemasan pak dan karton): volume produksi (K-23) × resep.

Basis lain atau kosong diperlakukan seperti MASUK. Pemakaian rencana produk × bahan = pemakaian menurut basis × (1 + selisih pemakaian bahan itu). Selisih pemakaian:
- tembakau daun = susut simpan daun + selisih gram aktual terhadap standar (1,5% + 1% = 2,5%);
- cengkeh = susut simpan cengkeh + selisih gram (0,5% + 1% = 1,5%);
- tiga bahan lain: nol.

Pemakaian per bahan = jumlah atas produk.
Input: L2.E2.BASIS_PAKAI, L2.E2.STASIUN_PROSES, L3.PRD66.SUSUT_SIMPAN_DAUN, L3.PRD66.SUSUT_SIMPAN_CENGKEH, L3.PRD66.SELISIH_GRAM (ketiganya mengisi L2.E2.SELISIH_PAKAI; jangan mengisi L2.E2.SELISIH_PAKAI).

**K-26 Harga dan pembelian bahan.**
- Harga bahan per satuan diisi langsung dari lapis khusus (daun: harga rata-rata grade per kg, isian berperiode 70.000 Januari dan 72.000 Februari–Maret; cengkeh, saus, kertas, kemasan: satu harga semua bulan). Harga tanpa PPN dan tidak diindeks inflasi.
- Harga bahan = (harga lokal + harga USD × kurs; USD kosong) × (1 + skenario bahan).
- Hari persediaan bahan: tembakau daun = hari simpan sebelum pematangan + hari pematangan (150 + 90 = 240 hari); cengkeh, saus, kertas, kemasan diisi langsung.
- Target stok akhir bahan (satuan) = pemakaian bahan bulan berikut (K-03) × hari persediaan ÷ hari kalender bulan itu.
- Pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol. Pembelian (Rp) = pembelian satuan × harga bahan. Pembelian ikut utang usaha bahan (K-91) dan PPN masukan (K-81).

Input: L3.PRD66.HARGA_DAUN, L3.PRD66.HARGA_CENGKEH, L3.PRD66.HARGA_SAUS, L3.PRD66.HARGA_KERTAS, L3.PRD66.HARGA_KEMASAN (mengisi L2.E2.HARGA_LOKAL; jangan mengisi L2.E2.HARGA_LOKAL), L2.E2.HARGA_USD (kosong), L1.1.KURS, L3.PRD66.HARI_SIMPAN_DAUN, L3.PRD66.HARI_MATANG, L3.PRD66.HARI_CENGKEH, L3.PRD66.HARI_SAUS, L3.PRD66.HARI_KERTAS, L3.PRD66.HARI_KEMASAN (mengisi L2.E2.DIO_BAHAN; jangan mengisi L2.E2.DIO_BAHAN).

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan); bila pembaginya nol, harga rata-rata nol. Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian; stok akhir satuan = stok awal + pembelian − pemakaian. Biaya bahan per produk = jumlah atas bahan dari pemakaian produk × harga rata-rata bahan.
Saldo awal: L2.E2.STOK_UNIT, L2.E2.SALDO_BAHAN.

**K-28 Energi proses.** Satu jenis energi: listrik pabrik. Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: unit **keluar** stasiun × listrik per pak di stasiun itu × harga listrik × indeks inflasi × (1 + skenario energi), dijumlah atas stasiun. Kretek lintingan tangan tidak memakai listrik di linting (kosong).
Input: L3.PRD66.ENERGI_PAK (mengisi L2.E2.ENERGI_UNIT), L3.PRD66.HARGA_LISTRIK (mengisi L2.E2.HARGA_ENERGI); jangan mengisi kedua baris engine itu.

---

## E. Upah langsung, overhead pabrik, biaya produk, dan pungutan

**K-29 Pool overhead pabrik.** Sepuluh pool, berurutan, dengan sifat dan basis alokasi:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × porsi biaya bersama | SEMI | jam orang |
| 2 | Staf pabrik | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama | TETAP | jam orang |
| 3 | Penyusutan pabrik | (Penyusutan aset tetap + penyusutan aset hak guna) bertujuan PABRIK × porsi biaya bersama | TETAP | jam mesin |
| 4 | Listrik pabrik | Bagian dasar: listrik dan utilitas pabrik tetap × indeks inflasi × (1 + skenario energi) | SEMI | jam mesin |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 6 | Pemeliharaan mesin | Bagian dasar: pemeliharaan mesin linting dan kemas × indeks inflasi | SEMI | jam mesin |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas per produk |
| 8 | Rumah tangga pabrik | Dasar × indeks inflasi | TETAP | jam orang |
| 9 | Mutu dan sanitasi | Mutu, fumigasi, dan laboratorium pabrik × indeks inflasi | TETAP | volume produksi (pak bagus) |
| 10 | Asuransi pabrik | Dasar × indeks inflasi | TETAP | jam mesin |

Porsi biaya bersama engine = 1 (100%) karena paket hanya berisi satu engine. Pool 3 memuat penyusutan aset hak guna gudang pematangan daun (bertujuan PABRIK, mulai Januari) dan penyusutan mesin kemas tambahan mulai bulan siap pakainya (Maret) (K-62, K-64).
Input: L3.PRD66.LISTRIK_PABRIK (mengisi L2.E2.POOL_LISTRIK_DASAR), L2.E2.POOL_AIR_DASAR, L3.PRD66.PEML_MESIN (mengisi L2.E2.POOL_PEML_MESIN_DASAR), L2.E2.POOL_PEML_BANG_DASAR, L2.E2.POOL_RT_PABRIK_DASAR, L3.PRD66.MUTU_PABRIK (mengisi L2.E2.POOL_MUTU_DASAR), L2.E2.POOL_ASURANSI_PABRIK_DASAR, L2.E2.LUAS_PRODUK, L3.PRD66.PORSI_BERSAMA_PABRIK (= 1, mengisi L2.E2.PORSI_BERSAMA); jangan mengisi L2.E2.POOL_LISTRIK_DASAR, L2.E2.POOL_PEML_MESIN_DASAR, L2.E2.POOL_MUTU_DASAR, L2.E2.PORSI_BERSAMA.

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 masing-masing punya tarif per jam mesin, pada harga awal (listrik 20.000, air dan utilitas 3.000, pemeliharaan mesin 15.000). Bagian mengikuti kegiatan pool itu = tarif × jumlah jam mesin semua produk bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead pabrik tunai (K-38), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap (nol bila jumlah jam mesin nol). Ia menambah overhead per produk (K-34).

Input: L2.E2.POOL_LISTRIK_TARIF, L2.E2.POOL_AIR_TARIF, L2.E2.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Porsi variabel hanya diisi untuk listrik pabrik (50%), air dan utilitas (40%), dan pemeliharaan mesin (30%); pool lain, termasuk pool 1 yang bersifat SEMI, seluruhnya tetap.
Input: L2.E2.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu (K-22) ÷ utilisasi normal pabrik). Bagian tetap yang diserap ke produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak masuk persediaan. Bila utilisasi di atas normal, overhead tetap tidak diserap lebih dari 100%. Bila jumlah basis alokasi suatu pool semua produk nol, seluruh bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (tidak terjadi di paket ini).
Input: L3.PRD66.KAP_NORMAL_PABRIK (mengisi L2.E2.KAP_NORMAL; jangan mengisi L2.E2.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk: jam orang per produk, jam mesin per produk (K-22), luas per produk, atau volume produksi (pak bagus, K-23).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a).

Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool.

**K-33 Upah langsung per produk.** Biaya SDM kelompok LANGSUNG (K-58) × porsi biaya bersama dibebankan ke produk dalam tiga bagian, tanpa faktor serap. Basis upah stasiun: **BORONG untuk linting**, BULANAN untuk racik dan saus serta kemas dan pita; tidak ada stasiun berbasis JAM.
1. **Upah borongan, ditelusuri ke produk.**
   - Tarif borongan per pak produk = tarif per satuan borongan × batang per pak ÷ batang per satuan tarif; nol bila batang per satuan kosong atau nol. Di paket ini hanya kretek lintingan tangan yang punya tarif: 55.000 per 1.000 batang × 12 batang = 660 per pak. Produk mesin bertarif nol.
   - Upah borongan produk = unit **keluar** linting produk itu × tarif borongan per pak **produk itu sendiri** × indeks upah × (1 + skenario upah). Jadi hanya kretek lintingan tangan yang memikul upah borongan; kretek mesin dan rokok putih mesin nol, walaupun keduanya juga melewati stasiun linting. Jumlah atas produk = unit keluar linting kretek lintingan tangan × 660 × indeks upah × (1 + skenario upah).
   - Tarif borongan rata-rata **stasiun linting** = jumlah atas produk (unit keluar linting × tarif per pak) ÷ jumlah unit keluar linting semua produk; nol bila jumlah itu nol. Angka ini hanya tampilan (pos rinci) dan pembanding upah borongan menurut buku besar; **tidak** dipakai untuk membayar atau membebankan upah.
   - Bagian ini **tidak** memuat biaya shift tambahan. Stasiun BULANAN tidak menimbulkan upah variabel.
2. **Biaya shift tambahan (K-22a).** Biaya shift stasiun dibagi ke produk menurut porsi jam mesin produk **di stasiun itu** (unit masuk × jam mesin per pak) terhadap jam mesin stasiun itu; nol bila jam mesin stasiun nol. Shift kemas dan pita dibagi ke ketiga produk.
3. **Sisa** = biaya SDM LANGSUNG × porsi biaya bersama − upah harian dan borongan seluruhnya **termasuk** biaya shift (K-52). Sisa ini adalah gaji bulanan, THR, bonus, dan BPJS kelompok LANGSUNG. Sisa dibagi menurut porsi jam orang produk (semua stasiun) terhadap jumlah jam orang semua produk.

Upah langsung produk = bagian 1 + bagian 2 + bagian 3. Jumlah atas produk sama dengan biaya SDM LANGSUNG × porsi biaya bersama. Upah staf pabrik dan pekerja tidak langsung masuk pool, bukan upah langsung.
Input: L3.PRD66.BASIS_UPAH_ST (mengisi L2.E2.BASIS_UPAH), L3.PRD66.TARIF_SATUAN_BORONG, L3.PRD66.BATANG_PER_SATUAN (keduanya, bersama batang per pak, mengisi L2.E2.TARIF_BORONG_PRODUK di stasiun linting), L1.9.TARIF_JAM_HARIAN (tidak terpakai: tidak ada stasiun JAM); jangan mengisi L2.E2.BASIS_UPAH dan L2.E2.TARIF_BORONG_PRODUK. L2.E2.TARIF_BORONG (tarif stasiun) dibiarkan kosong.

**K-34 Biaya produksi dan barang dalam proses.** Biaya konversi produk bulan itu = upah langsung (K-33, ketiga bagian) + energi proses (K-28) + overhead per produk (alokasi pool + bagian mengikuti kegiatan, K-32); tidak termasuk bahan, cukai, dan beban kapasitas menganggur (K-31). Biaya produksi produk = biaya bahan (K-27) + biaya konversi. Biaya konversi semua produk juga dicatat di TB sebagai akun pengurang beban BIAYA_DISERAP (O.2). Biaya produksi **tidak** memuat cukai (cukai lewat K-35a–K-35b). Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari barang dalam proses produk ÷ hari kalender bulan itu. WIP tidak dilacak dalam unit. Biaya selesai (pindah ke barang jadi) = biaya produksi + WIP awal − WIP akhir − varians produksi produk (nol pada bulan BP, K-36).
Input: L3.PRD66.HARI_BDP (mengisi L2.E2.HARI_WIP; jangan mengisi L2.E2.HARI_WIP).
Saldo awal: L2.E2.SALDO_WIP.

**K-35 Barang jadi tanpa cukai: rata-rata tertimbang bulanan.** Biaya per pak = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal unit + volume produksi); nol bila pembaginya nol. Beban pokok produk = volume jual (dikirim, semua kanal) × biaya per pak. Afkir = unit dihapus (K-23) × biaya per pak yang sama, dibebankan ke "Beban pokok – afkir dan kedaluwarsa". Saldo akhir = saldo awal + biaya selesai − beban pokok − afkir. Semua angka di kebijakan ini **tanpa** cukai melekat; cukai melekat dilacak terpisah dengan unit yang sama (K-35b).
Saldo awal: L2.E2.SALDO_JADI.

**K-35a Persediaan pita cukai.** Pita ditebus di muka dan dicatat sebagai persediaan tersendiri (bukan bahan):
- Tarif cukai per pak = tarif cukai per batang × batang per pak. Nilai pita per pak = tarif cukai per pak × (1 + pajak rokok sebagai persen cukai).
- Pita terpakai (pak) = volume produksi × (1 + persen pita rusak) × (1 − porsi dilunasi saat keluar pabrik, K-35c). Pita rusak ikut terpakai dan nilainya melekat ke barang jadi baik.
- Target stok pita akhir = pita terpakai bulan berikut (K-03) × hari persediaan pita ÷ hari kalender bulan itu.
- Pita ditebus (pak) = max(0; pita terpakai + target − stok pita awal). Nilai pita ditebus = pita ditebus × nilai pita per pak.
- Nilai rata-rata pita = (saldo pita Rp awal + nilai ditebus) ÷ (stok pita awal + pita ditebus); nol bila pembaginya nol atau tarif cukai kosong. Nilai pita terpakai = pita terpakai × nilai rata-rata. Saldo pita akhir = awal + nilai ditebus − nilai terpakai; stok pita akhir = awal + ditebus − terpakai.
- Penebusan pita tidak lewat pembelian bahan: tanpa PPN masukan dan tanpa utang usaha. Pelunasannya tunai, kecuali bagian yang ditunda (K-35d).

Input: L3.PRD66.TARIF_BATANG (dikali batang per pak, mengisi L2.E2.PUNGUT_TARIF; jangan mengisi L2.E2.PUNGUT_TARIF), L3.PRD66.PAJAK_ROKOK_PCT (mengisi L2.E2.PUNGUT_PAJAK_PCT), L3.PRD66.PITA_RUSAK (mengisi L2.E2.PUNGUT_RUSAK_PCT), L3.PRD66.HARI_PITA (mengisi L2.E2.PUNGUT_DIO_PITA); jangan mengisi ketiga baris engine itu.
Saldo awal: L2.E2.PITA_STOK_UNIT, L2.E2.PITA_SALDO.

**K-35b Cukai melekat di barang jadi dan beban cukai.** Cukai dan pajak rokok yang melekat pada barang jadi dilacak dengan rata-rata tertimbang tersendiri, memakai unit barang jadi yang sama dengan K-35:
- Rata-rata pungutan melekat per pak = (cukai melekat awal + nilai pita terpakai, K-35a) ÷ (stok barang jadi awal unit + volume produksi); nol bila pembaginya nol atau tarif cukai kosong.
- Beban cukai barang terjual = volume jual × rata-rata pungutan melekat.
- Beban cukai barang dihapus = unit dihapus (K-23) × rata-rata pungutan melekat × (1 − porsi pungutan barang musnah yang dikembalikan).
- Saldo cukai melekat akhir = awal + nilai pita terpakai − volume jual × rata-rata − unit dihapus × rata-rata. Jadi seluruh cukai melekat unit dihapus keluar dari persediaan; bagian yang dikembalikan **tidak** menjadi beban dan tidak dicatat sebagai piutang (efeknya masuk kas lewat penurunan persediaan di arus kas operasi).
- Cukai melekat adalah bagian dari persediaan barang jadi di neraca (K-94), tetapi tidak masuk biaya per pak K-35.

Input: L3.PRD66.REFUND_PCT (mengisi L2.E2.PUNGUT_REFUND_PCT; jangan mengisi L2.E2.PUNGUT_REFUND_PCT).
Saldo awal: L2.E2.CUKAI_JADI_SALDO.

**K-35c Cukai dilunasi saat keluar pabrik.** Untuk porsi produk yang dilunasi saat keluar pabrik (di paket ini rokok putih mesin 20%; produk lain kosong), tidak ada pita dan tidak ada persediaan: beban cukai keluar = volume jual × porsi dilunasi saat keluar × nilai pita per pak (K-35a). Beban ini langsung masuk beban pokok bulan penjualan dan tidak melekat ke persediaan.
Input: L3.PRD66.PORSI_LUNAS_KELUAR (mengisi L2.E2.PUNGUT_PORSI_KELUAR; jangan mengisi L2.E2.PUNGUT_PORSI_KELUAR).

**K-35d Utang cukai, utang pajak rokok, dan beban jaminan.**
- Cukai timbul bulan itu per produk = (pita ditebus + volume jual × porsi dilunasi saat keluar) × tarif cukai per pak (**tanpa** pajak rokok).
- Saldo utang cukai akhir = cukai timbul bulan itu × porsi ditunda dengan jaminan × hari penundaan ÷ hari kalender bulan itu.
- Saldo utang pajak rokok akhir = cukai timbul bulan itu × pajak rokok (persen cukai) × porsi ditunda × hari penundaan ÷ hari kalender bulan itu.
- Saldo ini dihitung ulang tiap bulan dari arus bulan itu (seperti hari utang), bukan dari saldo bulan lalu; selebihnya dianggap dibayar tunai. Kas keluar tidak dicatat sebagai baris tersendiri, tetapi lewat perubahan persediaan pita dan cukai melekat (K-94) dan perubahan liabilitas modal kerja (K-96) di arus kas operasi.
- Beban jaminan bank bulan itu = (jumlah utang cukai + utang pajak rokok **akhir** bulan itu, semua produk) × tarif jaminan per tahun ÷ 12. Beban ini masuk **beban keuangan** (K-100), bukan beban pokok, dibayar tunai, dan tidak kena PPN.

Input: L3.PRD66.TUNDA_PCT (mengisi L2.E2.PUNGUT_TUNDA_PCT), L3.PRD66.HARI_TUNDA (mengisi L2.E2.PUNGUT_HARI_TUNDA), L3.PRD66.JAMINAN_PCT (mengisi L2.E2.PUNGUT_JAMINAN_PCT); jangan mengisi ketiga baris engine itu.
Saldo awal: L2.E2.UTANG_CUKAI, L2.E2.UTANG_PAJAK_ROKOK.

**K-35e Cadangan penurunan nilai ke nilai bersih terealisasi (NRV).** Per produk yang NRV per paknya diisi (ketiga produk):
- Kebutuhan cadangan = stok barang jadi **akhir** (unit, K-23) × max(0; biaya per pak bulan itu (K-35) + rata-rata pungutan melekat bulan itu (K-35b) − NRV per pak). NRV kosong berarti kebutuhan nol.
- Beban penurunan nilai bulan itu = kebutuhan − saldo cadangan awal; boleh negatif (pemulihan). Saldo cadangan akhir = kebutuhan.
- Cadangan mengurangi persediaan (K-94); bebannya masuk beban pokok (K-37). Biaya cukai yang dilunasi saat keluar (K-35c) tidak ikut dasar perbandingan.

Input: L3.PRD66.NRV_PAK (mengisi L2.E2.CAD_NRV_UNIT; jangan mengisi L2.E2.CAD_NRV_UNIT).
Saldo awal: L2.E2.CAD_NRV.

**K-36 Varians produksi.** Pada bulan BP varians nol. Varians hanya timbul di bulan aktual sebagai selisih biaya produksi menurut GL terhadap kartu biaya, lalu dibagi ke produk menurut porsi biaya produksi.
Input: L2.E2.COGM_GL, L2.E2.COGM_KARTU, L2.E2.PAKAI_GL (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah:
- beban pokok semua produk (K-35, tanpa cukai);
- beban kapasitas menganggur (K-31);
- afkir semua produk (K-35);
- varians (nol);
- beban cukai barang terjual + beban cukai keluar pabrik + beban cukai barang dihapus, semua produk (K-35b, K-35c);
- beban penurunan nilai ke NRV, semua produk (K-35e);
- pos blok yang tidak dipakai (nol, K-17: garansi, amortisasi pengembangan, royalti, hak pengembalian, usang).

**K-38 Angka engine yang dipakai lapis umum.**
- Upah harian dan borongan kelompok LANGSUNG yang dikirim ke lapis umum (K-52) = upah borongan semua produk (K-33 bagian 1) + biaya shift semua stasiun (K-22a). Angka engine "upah harian dan borongan" sendiri (pos rinci) **tidak** memuat biaya shift.
- Overhead pabrik tunai = jumlah biaya pool 4–10 (bagian dasar + bagian mengikuti kegiatan) + energi proses semua produk. Angka ini masuk akrual (K-66) dan dasar pembelian non-bahan (K-81, K-92).
- Pembelian bahan (Rp) lima bahan masuk PPN masukan (K-81) dan utang usaha bahan (K-91). Penebusan pita **tidak** termasuk.
- Persediaan (K-94) = saldo bahan + barang dalam proses + barang jadi (K-35) + saldo pita (K-35a) + cukai melekat (K-35b) − cadangan NRV (K-35e).
- Liabilitas operasi lain engine (K-96) = utang cukai + utang pajak rokok semua produk (K-35d).
- Beban keuangan engine (K-100) = beban jaminan (K-35d).
- Dasar PPN keluaran per kanal (K-80) = pendapatan neto kanal + selisih dasar PPN hasil tembakau semua produk (K-16a). Dasar piutang per kanal (K-90) = pendapatan neto kanal.
- Engine tidak punya aset operasi lain, aset tetap sendiri, pendapatan investasi, PPh final, atau koreksi fiskal di paket ini: semuanya nol.
