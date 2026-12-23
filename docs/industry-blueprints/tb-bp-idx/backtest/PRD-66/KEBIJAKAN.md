# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-66 (pabrik rokok: kretek mesin, kretek lintingan tangan, rokok putih mesin)

Paket: lapis 1 umum, engine E2 (manufaktur berbasis resep dan stasiun: reject per stasiun, basis pakai MASUK/PROSES/BAGUS, shift tambahan, pool overhead dengan tarif kegiatan, penghapusan barang jadi, pita cukai dan cukai melekat, utang cukai ditunda dan jaminan, PPN hasil tembakau, cadangan NRV), lapis khusus PRD-66 (resep dari gram per batang, borongan linting per batang, tarif cukai per batang, harga jual eceran, hari simpan dan matang daun).
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ditetapkan; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03 dan PRD-24; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E2 dan PRD-66. "Unit" berarti pak; "jam" berarti jam mesin atau jam orang menurut konteks.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah pak; bahan memakai satuannya sendiri (kg untuk daun, cengkeh, saus; satuan untuk kertas dan kemasan); pita cukai dihitung dalam pak. Unit produk, unit bahan, pita, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga transaksi, harga bahan, dan tarif jasa adalah harga **tanpa PPN**; cukai sudah melekat di harga transaksi.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), tarif pool mengikuti kegiatan (K-29a), dan harga listrik proses (K-28).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, tarif borongan (K-33, K-52), dan biaya per shift tambahan (K-22a).
- Tidak diindeks (nilai nominal bulan itu): harga transaksi per pak (K-10a), harga bahan (K-26), tarif cukai, pajak rokok, harga jual eceran (K-16a, K-35a), NRV per pak (K-35e), ongkos kirim per unit, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual (SKEN_VOL; ikut mengubah dasar PPN hasil tembakau dan beban cukai); harga transaksi (SKEN_HARGA; tidak mengubah harga jual eceran); harga bahan (SKEN_BAHAN); harga listrik proses dan pool listrik pabrik, baik bagian dasar maupun bagian mengikuti kegiatan (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya per shift tambahan (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E2.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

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

---

## F. Beban penjualan

**K-40 Pengiriman.** Volume jual (pak dikirim, semua produk, sebelum retur) per kanal × ongkos kirim per unit kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban penjualan khusus engine per kanal (K-13; kosong di paket ini). Tidak ada biaya tarik dan musnah retur. Beban penjualan khusus engine, bila diisi, kena PPN masukan dan masuk utang lain-lain.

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

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-66). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di stasiun berbasis JAM × tarif jam harian + pak keluar stasiun berbasis BORONG per produk × tarif borongan produk itu, atau tarif borongan stasiun bila tarif produk kosong) × indeks upah × (1 + skenario upah), **ditambah biaya shift tambahan semua stasiun (K-22a)**. Di paket ini tidak ada stasiun JAM; satu-satunya stasiun BORONG adalah linting, dengan tarif **per produk**: 660 per pak untuk kretek lintingan tangan, nol untuk kedua produk mesin, dan tarif stasiun kosong (K-33 bagian 1). Penjumlahan dengan biaya shift terjadi di angka yang dikirim engine ke lapis umum (K-38); angka engine "upah harian dan borongan" sendiri (pos rinci) tanpa biaya shift. Stasiun berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG. Pembebanan ke produk di K-33.
Input: L2.E2.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E2.TARIF_BORONG, L2.E2.TARIF_BORONG_PRODUK (basis upah dan tarif per produk diisi lapis khusus, tarif stasiun kosong; lihat K-33).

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

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Tidak ada pelepasan di masukan ini.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Nilai kini dihitung dari pembayaran sewa yang diisi; di paket ini pembayaran sama setiap bulan sejak bulan mulai (Januari 2027).
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62. Sewa gudang pematangan daun bertujuan PABRIK, jadi penyusutannya masuk pool 3 (K-29).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (kosong di paket ini); cicilan berhenti saat saldo pembuka habis. Cicilan saldo pembuka dan cicilan pembayaran baru dijumlahkan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai (K-38: pool 4–10, bagian dasar dan bagian mengikuti kegiatan, + energi proses)) bulan itu × hari akrual ÷ hari kalender. Cukai dan jaminan tidak masuk akrual. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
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

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = jumlah atas kanal dari (pendapatan neto kanal, semua produk, + selisih dasar PPN hasil tembakau semua produk kanal itu, K-16a) × porsi kena PPN kanal itu, ditambah penjualan afal (nol). PPN keluaran = dasar × tarif PPN. Karena ketiga produk memakai dasar hasil tembakau dan porsi kena PPN kedua kanal 100%, PPN keluaran = jumlah atas produk × kanal dari volume jual × HJE per pak × tarif efektif PPN hasil tembakau.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan (K-26, lima bahan; penebusan pita cukai tidak termasuk) + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (K-38: pool 4–10, bagian dasar dan bagian mengikuti kegiatan) + energi proses + pengiriman + promosi + listing + beban penjualan khusus engine (kosong). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Di masukan ini saldonya negatif (PPh 25 melebihi beban pajak kini). Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-66 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Pendapatan neto kanal adalah jumlah semua produk. Piutang termasuk PPN pada tarif PPN **umum** atas pendapatan neto (bukan PPN hasil tembakau K-16a); penjualan afal (nol) tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = pembelian bahan bulan itu (lima bahan; penebusan pita tidak termasuk) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi tanpa cukai (K-35) + saldo pita cukai (K-35a) + cukai melekat di barang jadi (K-35b), semua produk, dikurangi cadangan penurunan nilai ke NRV (K-35e). Cadangan usang nol.

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-66; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (nol, K-17) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine = utang cukai + utang pajak rokok semua produk (K-35d). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, dikurangi beban provisi
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa + beban jaminan penundaan cukai (K-35d) − pendapatan bunga − laba selisih kurs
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
  - − kenaikan aset modal kerja (K-95, termasuk persediaan dengan pita dan cukai melekat, piutang neto, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk perubahan utang cukai, utang pajak rokok, saldo PPN, dan utang PPh bertanda)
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

**O.1 Pos yang tidak memengaruhi laporan.** Pos berikut adalah memo, analisis, peta, atau cek, dan tidak masuk KUNCI kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: kapasitas per bulan (dengan dan tanpa shift tambahan), cek kapasitas unit, mesin, dan jam orang, kebutuhan operator per stasiun, stasiun penentu, unit terjual per produk, harga bersih per pak, laba kotor dan margin per pak (tanpa cukai melekat), bagian variabel beban pokok dan overhead variabel per produk, cek alokasi habis, cek upah langsung habis terbagi, cek mutasi bahan, barang jadi, pita (saldo Rp = unit × rata-rata), cukai melekat, dan cadangan NRV (saldo = kebutuhan), dan cek pemakaian lawan buku besar;
- di lapis khusus (rumus dalam kata-kata, semua per bulan):
  - yield racikan = 1 − susut racikan; kapasitas linting per jam dalam pak (K-20); upah borongan model per satuan tarif = tarif borongan per pak × batang per satuan ÷ batang per pak (nol bila batang per satuan kosong atau batang per pak nol), sebelum indeks upah; tarif borongan rata-rata stasiun linting (K-33 bagian 1; tampilan, dinilai sebagai pos rinci);
  - harga neto per pak = pendapatan neto produk semua kanal ÷ volume jual produk (nol bila volume nol); biaya per pak termasuk cukai = biaya per pak K-35 + rata-rata pungutan melekat K-35b; margin per pak = harga neto per pak − biaya per pak termasuk cukai;
  - biaya racikan per pak = biaya bahan daun + cengkeh + saus produk ÷ volume produksi; biaya kemasan per pak = biaya bahan kemasan ÷ volume produksi; konversi per pak = (overhead per produk + upah langsung produk) ÷ volume produksi; ketiganya nol bila volume produksi nol;
  - PPN hasil tembakau per pak = HJE per pak × tarif efektif; memo beban jaminan = beban jaminan K-35d; porsi saldo daun yang sudah matang = hari pematangan ÷ hari persediaan daun (nol bila hari pematangan kosong atau hari persediaan nol);
  - peta pos laporan (FSLI 1–18): pendapatan penjualan (jumlah pendapatan neto); beban pokok bahan dan konversi (jumlah beban pokok produk K-35); beban cukai dan pajak rokok (jumlah beban cukai jual + keluar + hapus); beban jaminan; persediaan tembakau dan cengkeh (saldo daun × (1 − porsi matang) + saldo cengkeh); uang muka pembelian (saldo uang muka pemasok); persediaan bahan siap racik (saldo daun × porsi matang); barang dalam proses; barang jadi (saldo barang jadi + cukai melekat); pita cukai; utang cukai; utang pajak rokok; arus potongan dagang bulan itu (bukan saldo liabilitas); piutang usaha; cadangan NRV; kerugian produksi abnormal (afkir + kapasitas menganggur + varians); PPN hasil tembakau atas pita ditebus bulan itu (pita ditebus × HJE per pak × tarif efektif; bukan saldo, tidak masuk neraca); utang usaha pemasok bahan.
- lapis umum: analisis kontribusi (biaya variabel termasuk beban cukai jual dan keluar, biaya tetap, rasio kontribusi, titik impas, DOL, margin keamanan) dan cek jumlah orang (jumlah orang LANGSUNG + 72 pelinting harian lawan kebutuhan operator).

Pembanding aktual (pak baik berpita, pita rusak, cukai dibayar, dokumen cukai dan pita, utang cukai menurut buku besar, opname daun, upah borongan menurut buku besar, setoran PPN hasil tembakau, penyisihan persediaan menurut buku besar) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai (cek itu bernilai bukan nol karena pembandingnya kosong).
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD66.PAK_BAIK_AKT, L3.PRD66.PITA_RUSAK_AKT, L3.PRD66.CUKAI_BAYAR_AKT, L3.PRD66.CUKAI_DOKUMEN_AKT, L3.PRD66.UTANG_CUKAI_GL, L3.PRD66.STOK_DAUN_FISIK, L3.PRD66.UPAH_BORONG_GL, L3.PRD66.PITA_DOKUMEN_AKT, L3.PRD66.PPN_HT_SETOR_AKT, L3.PRD66.PENYISIHAN_GL, L2.E2.GARANSI_PAKAI_GL.

**O.2 Isi akun TB laba rugi.** Neraca saldo pembuka (`tb_awal.csv`) hanya berisi akun neraca, jadi setiap akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = **jumlah kumulatif** Januari sampai bulan itu, debit positif: beban, potongan, klaim, dan retur bertanda positif; pendapatan bertanda negatif. Biaya pabrik dicatat bruto **menurut sifatnya** di akun SDM, penyusutan, overhead, dan energi. Bagian yang dibebankan ke produk bulan itu dikeluarkan lagi dari beban lewat akun pengurang **BIAYA_DISERAP** (kredit), lalu kembali sebagai beban lewat HPP dan AFKIR saat barang terjual atau dihapus. Jadi biaya pabrik **tidak** tercatat dua kali; selisih antara BIAYA_DISERAP dan bagian konversi di HPP dan AFKIR adalah perubahan persediaan barang dalam proses dan barang jadi. Bahan tidak punya akun beban menurut sifat: pembelian langsung ke persediaan.

Hubungan kontrol TB: (1) jumlah semua akun neraca = nol (SALDO_LABA sudah memuat laba berjalan); (2) jumlah semua akun laba rugi = minus laba bersih kumulatif **ditambah saldo akun IDLE**. IDLE mencatat ulang overhead tetap yang sudah ada di akun menurut sifatnya dan belum punya akun lawan; itulah satu-satunya akun reklasifikasi paket ini. Pos laporan tetap dihitung dari kebijakan K-100, bukan dari TB. Satu engine, tanpa eliminasi.

| Akun | Isi (per bulan, lalu dikumulatifkan) |
|---|---|
| PENJUALAN | Pendapatan kotor semua produk × kanal (K-10), sebelum potongan dan retur; kredit |
| POTONGAN, RETUR | Potongan dagang (K-11) dan retur (K-13) semua produk × kanal; masing-masing debit |
| KLAIM, PDPT_SAMPINGAN | Nol (K-12, K-15) |
| HPP | Beban pokok produk saja (K-35: volume jual × biaya per pak tanpa cukai), tanpa kapasitas menganggur, afkir, cukai, dan NRV |
| BIAYA_DISERAP | Biaya konversi semua produk yang dibebankan ke produksi bulan itu (K-34) = upah langsung per produk (K-33: borongan + shift tambahan + sisa SDM LANGSUNG) + energi proses (K-28) + overhead per produk (K-32: alokasi pool variabel dan tetap terserap + bagian mengikuti kegiatan). **Kredit, ditulis negatif.** Menurut produksi, bukan penjualan. Tidak termasuk bahan, cukai, dan kapasitas menganggur |
| KAPITALISASI_BIAYA | Nol (kapitalisasi pengembangan kosong, K-17) |
| IDLE | Beban kapasitas menganggur (K-31); tercatat ulang di samping akun menurut sifat, lihat hubungan kontrol di atas |
| AFKIR | Afkir barang jadi dihapus semua produk (K-35), tanpa cukai melekat |
| K18_BEBAN_CUKAI | Beban cukai barang terjual + beban cukai keluar pabrik + beban cukai barang dihapus, semua produk (K-35b, K-35c) |
| BEBAN_NRV | Beban (pemulihan) penurunan nilai ke NRV semua produk (K-35e); bisa negatif |
| K18_BEBAN_JAMINAN_CUKAI | Beban jaminan penundaan cukai (K-35d) |
| VARIANS, JUAL_KHUSUS, K18_BEBAN_GARANSI, K18_BEBAN_AMORT_PENGEMBANGAN, K3_ROYALTI, K20_BEBAN_HAK_KEMBALI | Nol (K-36, K-17) |
| ENERGI | Energi proses semua produk (K-28) |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | Nilai pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29, K-29a), sebelum alokasi |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | Nilai pool 7–10 (K-29), sebelum alokasi |
| GAJI_POKOK | Gaji bulanan termasuk lembur (K-51), lima kelompok |
| UPAH_HARIAN | Upah harian dan borongan kelompok LANGSUNG yang dikirim ke lapis umum, **termasuk** biaya shift tambahan (K-38, K-52) |
| THR, BONUS | Akrual THR dan bonus (K-53, K-54), lima kelompok |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | Iuran BPJS perusahaan per program (K-55), lima kelompok |
| IMBALAN | Beban imbalan kerja (K-57) |
| KIRIM, KOMISI, PROMOSI, LISTING, CKPN_BEBAN | K-40, K-41, K-42, K-43, dan beban kerugian piutang (K-90; bisa negatif) |
| GA_\* (14 akun) | Beban umum tunai per jenis (K-45), semua departemen; di masukan ini hanya sewa kantor, jasa profesional, dan ATK yang tidak nol |
| AMORT_PREPAID | Amortisasi biaya dibayar di muka (K-65) |
| PENY | Penyusutan semua aset tetap, semua tujuan (K-62) |
| PENY_ROU | Penyusutan aset hak guna (K-64) |
| BUNGA_SEWA, BUNGA_BANK | Bunga sewa (K-64) dan bunga pinjaman berjangka + revolver (K-70, K-71) |
| PDPT_BUNGA, LAIN_LAIN | Pendapatan bunga dan pendapatan (beban) lain-lain input (K-100); kredit bila pendapatan |
| PAJAK_KINI | Beban pajak kini (K-83) |
| LABA_JUAL_ASET, PAJAK_TANGGUHAN, PPH_FINAL, PROVISI_BEBAN, JASA_MANAJEMEN, SELISIH_KURS, DERIVATIF_LR | Nol di masukan ini |

**O.3 Definisi pos rinci.** Satu kalimat per pos di `POS-RINCI.csv`; semua angka per bulan, bukan kumulatif; saldo adalah saldo akhir bulan.

| Pos | Termasuk | Tidak termasuk |
|---|---|---|
| L2.E2.INPUT_STASIUN | Unit masuk stasiun per produk × stasiun (K-21a) | — |
| L2.E2.OUTPUT_STASIUN | Unit masuk × (1 − reject stasiun) (K-21a); kemas dan pita = volume produksi | — |
| L2.E2.VOL_PROD | Pak bagus diproduksi, termasuk pengganti unit dihapus (K-23) | Reject dan susut |
| L2.E2.UNIT_HAPUS | Stok barang jadi awal bulan × persen afkir (K-23) | Reject proses |
| L2.E2.STOK_JADI_UNIT | Stok barang jadi akhir (pak) sesudah jual dan hapus (K-23) | — |
| L2.E2.JAM_MESIN | Jam mesin dibutuhkan per stasiun, semua produk (K-22) | Jam shift tambahan |
| L2.E2.JAM_MESIN_P | Jam mesin per produk, semua stasiun (K-22) | — |
| L2.E2.JAM_ORANG_P | Jam orang per produk, semua stasiun, apa pun basis upahnya (K-22) | — |
| L2.E2.FAKTOR_SERAP | min(1; utilisasi penentu ÷ normal) (K-31) | — |
| L2.E2.SHIFT_AKTIF | Jumlah shift tambahan dibuka per stasiun (bilangan bulat, K-22a) | — |
| L2.E2.BIAYA_SHIFT | Biaya shift tambahan per stasiun, sudah diindeks upah (K-22a) | — |
| L2.E2.SHIFT_PRODUK | Biaya shift tambahan yang dibebankan ke produk (K-33 bagian 2) | Upah borongan dan sisa upah |
| L2.E2.PDPT_NETO | Kotor − potongan − klaim − retur per produk × kanal (K-14) | Selisih dasar PPN hasil tembakau |
| L2.E2.PPN_HT_SELISIH | Dasar PPN setara (volume × HJE per pak × tarif efektif ÷ tarif PPN umum) − pendapatan neto, per produk × kanal (K-16a) | PPN itu sendiri |
| L2.E2.PAKAI_M | Jumlah pemakaian per bahan atas produk, termasuk selisih pemakaian (K-25) | Pita cukai |
| L2.E2.BELI_RP | Pembelian satuan × harga bahan (K-26) | PPN, penebusan pita |
| L2.E2.SALDO_BAHAN | Saldo persediaan bahan akhir (Rp) per bahan (K-27) | Pita cukai |
| L2.E2.UPAH_VARIABEL | Upah borongan linting, sudah diindeks: jumlah atas produk dari unit keluar linting × tarif borongan produk itu (K-33 bagian 1); hanya kretek lintingan tangan yang bernilai | **Biaya shift tambahan** (baru ditambahkan di angka ke lapis umum, K-38) |
| L2.E2.UPAH_VAR_PRODUK | Bagian 1 K-33 per produk: unit keluar linting × tarif borongan per pak produk itu sendiri × indeks; nol untuk kretek mesin dan rokok putih mesin | Biaya shift dan sisa upah |
| L2.E2.UPAH_PRODUK | Upah langsung per produk = bagian 1 + 2 + 3 K-33 | — |
| L2.E2.ENERGI | Listrik proses per produk (K-28) | Pool listrik pabrik |
| L2.E2.POOL_NILAI | Nilai sepuluh pool; untuk pool 4–6 hanya bagian dasar (K-29, K-32 butir 1) | Bagian mengikuti kegiatan |
| L2.E2.IDLE | Bagian tetap pool yang tidak terserap (K-31) | — |
| L2.E2.OVH_PRODUK | Alokasi pool (variabel + tetap terserap) + bagian mengikuti kegiatan per produk (K-32) | Energi proses, upah langsung |
| L2.E2.SALDO_WIP | Saldo barang dalam proses akhir (K-34) | Cukai |
| L2.E2.HPP_UNIT | Biaya rata-rata per pak barang jadi bulan itu (K-35) | Cukai melekat |
| L2.E2.HPP | Beban pokok produk = volume jual × biaya per pak (K-35) | Afkir, kapasitas menganggur, cukai, NRV |
| L2.E2.SALDO_JADI | Saldo barang jadi akhir (Rp) tanpa cukai (K-35) | Cukai melekat, cadangan NRV |
| L2.E2.PITA_TEBUS_UNIT | Pita ditebus bulan itu, dalam pak (K-35a) | Porsi dilunasi saat keluar |
| L2.E2.PITA_SALDO | Saldo persediaan pita akhir (Rp) (K-35a) | — |
| L2.E2.RATA_JADI_PUNGUT | Rata-rata cukai dan pajak rokok melekat per pak barang jadi (K-35b) | Cukai keluar pabrik |
| L2.E2.BEBAN_CUKAI_JUAL | Volume jual × rata-rata pungutan melekat (K-35b) | Cukai keluar pabrik, cukai barang dihapus |
| L2.E2.BEBAN_CUKAI_KELUAR | Volume jual × porsi dilunasi saat keluar × nilai pita per pak (K-35c) | — |
| L2.E2.BEBAN_CUKAI_HAPUS | Unit dihapus × rata-rata pungutan melekat × (1 − porsi dikembalikan) (K-35b) | Bagian yang dikembalikan |
| L2.E2.CUKAI_JADI_SALDO | Saldo cukai melekat di barang jadi akhir (K-35b) | — |
| L2.E2.UTANG_CUKAI | Saldo utang cukai ditunda akhir (K-35d) | Pajak rokok |
| L2.E2.UTANG_PAJAK_ROKOK | Saldo utang pajak rokok ditunda akhir (K-35d) | Cukai |
| L2.E2.BEBAN_JAMINAN_CUKAI | Beban jaminan atas utang cukai + utang pajak rokok akhir (K-35d) | — |
| L2.E2.BEBAN_NRV | Kebutuhan cadangan NRV − saldo cadangan awal (K-35e) | — |
| L3.PRD66.TARIF_BORONG_LINTING | Tarif borongan rata-rata stasiun linting per pak, tertimbang unit keluar linting semua produk (K-33 bagian 1), sebelum indeks upah; tampilan dan pembanding saja | Indeks upah, skenario upah |

---

## P. Anggota dimensi, isian teks, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Daftar resmi ada di `masukan/anggota.csv`; urutan baris di sana adalah urutan anggota.

Lingkup `E2` (daftar ini mengisi L2.E2.PRODUK, L2.E2.KANAL, L2.E2.STASIUN, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL dan menggantikan daftar di L3.PRD66.PRODUK, L3.PRD66.KANAL, L3.PRD66.STASIUN, L3.PRD66.BAHAN, L3.PRD66.ENERGI):
- produk `p` (satuan pak): `kretek mesin` (12 batang), `kretek lintingan tangan` (12 batang, dilinting borongan), `rokok putih mesin` (16 batang, tanpa cengkeh);
- kanal `c`: `distributor wilayah`, `grosir dan pengecer besar`. Kanal dipakai bersama lapis umum (piutang, cadangan, porsi kena PPN 100% untuk keduanya, komisi, pengiriman, listing);
- stasiun `s`, **berurutan dari hulu** (urutan ini menentukan faktor hilir dan input produksi, K-21a): `racik dan saus`, `linting`, `kemas dan pita`. Nama ketiganya dirujuk langsung oleh rumus lapis khusus (reject per stasiun, kapasitas per jam, tarif borongan linting) dan wajib persis. Basis upah (`L3.PRD66.BASIS_UPAH_ST`, diisi di `isian.csv`, bukan atribut anggota): `BULANAN` untuk racik dan saus serta kemas dan pita, `BORONG` untuk linting. Stasiun titik pakai bahan PROSES (`L2.E2.STASIUN_PROSES`): `YA` untuk linting;
- bahan `m`: `tembakau daun` (kg), `cengkeh` (kg), `saus dan perisa` (kg), `kertas rokok dan filter` (satuan), `kemasan pak dan karton` (satuan). Kelima nama dirujuk langsung oleh rumus lapis khusus (resep, harga, hari persediaan, selisih pakai, memo) dan wajib persis;
- energi `j`: `listrik pabrik` (nama dirujuk rumus lapis khusus; wajib persis);
- pool `g`, **berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) diisi menurut nama ini.

Lingkup `L1`:
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (wajib persis);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum`;
- aset `a` dengan atribut tujuan (`L1.11.TUJUAN`): `mesin linting dan kemas` (PABRIK), `gudang daun dan ruang racik` (PABRIK), `mesin kemas tambahan` (PABRIK; aset baru, belanja Februari, siap pakai Maret), `kendaraan distribusi` (JUAL), `peralatan kantor` (UMUM). Tidak ada pelepasan;
- sewa `l`: `gudang pematangan daun`, tujuan PABRIK (`L1.12.TUJUAN_SEWA`), mulai Januari 2027;
- fasilitas `f` dengan atribut jenis (`L1.12.JENIS`): `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Isian teks di `isian.csv` (bukan angka): status bulan `BP` (L1.1.STATUS); basis pakai `MASUK`, `PROSES`, `BAGUS` (L2.E2.BASIS_PAKAI, K-25); penanda titik pakai `YA` (L2.E2.STASIUN_PROSES); basis upah `BULANAN`, `BORONG` (L3.PRD66.BASIS_UPAH_ST); tujuan aset dan sewa, jenis fasilitas. Isian berperiode menimpa isian `*` untuk bulan itu (K-10a: harga kretek mesin ke grosir dan pengecer besar Maret; K-26: harga daun per bulan).

**(b) Pembagi yang bisa nol dan perlakuannya.** Pada masukan ini pembagi yang bernilai nol hanya **batang per satuan tarif borongan** untuk kretek mesin dan rokok putih mesin (kosong): tarif borongan per pak produk itu nol (K-33). Perlakuan bila nol:
- batang per satuan tarif borongan (K-33): tarif per pak nol; jumlah unit keluar linting semua produk (K-33): tarif borongan rata-rata stasiun (tampilan) nol;
- jam tersedia shift dasar (K-22): utilisasi nol; jam satu shift (K-22a): tidak ada shift dibuka;
- stok satuan awal + pembelian bahan (K-27): harga rata-rata nol;
- stok barang jadi awal + produksi (K-35, K-35b): biaya per pak dan rata-rata pungutan melekat nol;
- stok pita awal + pita ditebus (K-35a): nilai rata-rata pita nol;
- jumlah basis pool semua produk (K-31, K-32): pool itu tidak dialokasi dan seluruh bagian variabel dan tetap terserapnya masuk beban kapasitas menganggur;
- jumlah jam mesin semua produk (K-29a): bagian mengikuti kegiatan tidak dialokasi ke produk; jam mesin stasiun (K-33 bagian 2): biaya shift stasiun itu tidak dialokasi;
- isi pak standar (K-20, memo), volume jual dan volume produksi (memo per pak, O.1), hari persediaan daun (memo porsi matang): memo nol;
- **tanpa penjaga** (mesin memberi galat, bukan nol): utilisasi normal pabrik (K-31), jumlah jam orang semua produk (K-33 bagian 3), hasil kali (1 − reject) (K-21a; reject 100%), dan tarif PPN umum (K-16a). Keempatnya tidak nol di masukan ini.
