# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-31 (perdagangan busana multikanal: toko sendiri, konsinyasi di department store, dan daring)

Paket: lapis 1 umum, engine E1 (perdagangan dan distribusi: beli, simpan, layani, jual barang dagang), lapis khusus OPS-31.
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N sama dengan kebijakan lapis umum yang sudah teruji di back test PRD-03, dengan penyesuaian pada kalimat yang menyebut apa yang diekspor engine; bagian B sampai E khusus engine E1 dan OPS-31.

---

## A. Konvensi umum

**K-01 Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan, satuan produk adalah pcs (unit). Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga beli barang dagang, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07 Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool gudang tunai dasar dan tarif pool (K-29, K-29a), serta harga BBM dan perawatan armada per km (K-15a).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan tarif borongan (K-52).
- Tidak diindeks (nilai nominal bulan itu): harga jual, harga beli barang dagang, ongkos kirim masuk, ongkos transfer, subsidi ongkos kirim per pcs, biaya per trip, tarif jasa angkut, insentif dan kompensasi prinsipal per unit, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08 Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual terpenuhi (SKEN_VOL); harga jual daftar dan tarif jasa pendukung (SKEN_HARGA); harga beli barang dagang dari vendor, tidak termasuk ongkos kirim masuk dan biaya transfer (SKEN_BAHAN); BBM armada dan pool listrik gudang, baik bagian dasar maupun bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan tarif borongan (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Harga beli dalam USD dikonversi dengan kurs bulan itu; di OPS-31 tidak ada pembelian valas (K-17). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E1.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Penjualan, pendapatan, dan beban penjualan engine

**K-10 Volume jual dan pendapatan kotor.** Pendapatan diakui pada bulan barang terjual ke pelanggan (untuk konsinyasi: bulan terjual di counter). Tidak ada pendapatan diterima di muka.
- Volume terpenuhi per produk × kanal = permintaan (pcs) × porsi alokasi ukuran yang tepat (tingkat pemenuhan).
- Volume jual = volume terpenuhi × (1 + skenario volume). Inilah "unit terjual" atau "unit terkirim", **sebelum** retur.
- Harga jual = harga daftar per produk × kanal × (1 + skenario harga).
- Pendapatan kotor = volume jual × harga jual.
- Unit terjual per produk = jumlah volume jual atas semua kanal. Unit terkirim per kanal = jumlah volume jual atas semua produk.

Input: L3.OPS31.PERMINTAAN_PCS (mengisi L2.E1.VOL_PESAN), L3.OPS31.ALOKASI_TEPAT_PCT (mengisi L2.E1.PEMENUHAN), L3.OPS31.HARGA_DAFTAR (mengisi L2.E1.HARGA). Jangan mengisi L2.E1.VOL_PESAN, L2.E1.PEMENUHAN, dan L2.E1.HARGA.

**K-11 Potongan penjualan.** Potongan = pendapatan kotor × persen potongan gabungan. Persen potongan gabungan per produk × kanal **tidak diisi langsung**: ia adalah markdown rate produk × kanal itu **ditambah** persen margin department store kanal itu (dua persen dijumlahkan, bukan dikalikan). Margin department store diisi hanya pada kanal konsinyasi; di kanal lain kosong. Potongan mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: L3.OPS31.MARKDOWN_RATE, L3.OPS31.MARGIN_DS_PCT (hasilnya mengisi L2.E1.DISKON_PCT; jangan mengisi L2.E1.DISKON_PCT).

**K-12 Promo dan rafaksi.** Promo dan rafaksi = (pendapatan kotor − potongan) × persen promo, per produk × kanal. Mengurangi pendapatan dan dasar PPN.
Input: L2.E1.PROMO_PCT.

**K-13 Retur penjualan.**
- Nilai retur = (pendapatan kotor − potongan − promo dan rafaksi) × persen retur, per produk × kanal, diakui pada bulan penjualan. Mengurangi pendapatan dan dasar PPN.
- Unit retur per produk = jumlah atas kanal dari (volume jual kanal itu × persen retur kanal itu).
- Unit retur layak jual = unit retur × porsi layak jual kembali produk itu; unit ini **kembali ke stok** (K-25). Unit retur rusak = unit retur − unit retur layak; nilainya dibebankan (K-28).

Persen retur diisi per produk × kanal; kanal tanpa retur dikosongkan.
Input: L3.OPS31.RETUR_ONLINE_PCT (mengisi L2.E1.RETUR_PCT), L3.OPS31.LAYAK_RETUR_ONLINE (mengisi L2.E1.LAYAK_PCT). Jangan mengisi L2.E1.RETUR_PCT dan L2.E1.LAYAK_PCT.

**K-14 Pendapatan neto.** Per produk × kanal = pendapatan kotor − potongan − promo dan rafaksi − retur. Pendapatan neto per kanal (jumlah atas produk) adalah dasar piutang (K-90), dasar PPN keluaran (K-80), dan dasar biaya saluran (K-15).

**K-15 Biaya saluran dan beban penjualan khusus.**
- Biaya saluran per kanal = pendapatan neto kanal itu (K-14) × persen komisi marketplace dan biaya platform kanal itu. Diisi pada kanal daring; kanal lain kosong.
- Beban penjualan khusus per kanal (subsidi ongkos kirim dan kemasan) **tidak diisi langsung**: ia adalah unit terkirim kanal itu (K-10, sebelum retur) × subsidi per pcs kanal itu. Tidak diindeks.

Keduanya disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L3.OPS31.KOMISI_MARKETPLACE (mengisi L2.E1.KOMISI_SALURAN_PCT), L3.OPS31.ONGKIR_SUBSIDI_UNIT (hasilnya mengisi L2.E1.BEBAN_JUAL_LAIN). Jangan mengisi L2.E1.KOMISI_SALURAN_PCT dan L2.E1.BEBAN_JUAL_LAIN.

**K-15a Biaya pengiriman.** Dihitung per kanal, tanpa pembulatan di langkah mana pun (trip boleh pecahan):
1. Titik antar = unit terkirim kanal ÷ unit per titik antar.
2. Trip armada sendiri = yang **lebih besar** dari dua hitungan: (titik antar × porsi armada sendiri ÷ titik antar per trip) dan (unit terkirim kanal × porsi armada sendiri ÷ kapasitas muat per trip).
3. Jarak tempuh = trip × km per trip.
4. BBM = jarak tempuh × liter per km × harga BBM per liter × indeks inflasi × (1 + skenario energi). Harga BBM satu angka untuk semua kanal, pada harga Desember 2026.
5. Perawatan armada = jarak tempuh × perawatan per km × indeks inflasi.
6. Biaya trip lain (tol, parkir, retribusi) = trip × biaya per trip. Tidak diindeks.
7. Jasa angkut pihak ketiga = unit terkirim kanal × (1 − porsi armada sendiri) × tarif jasa angkut per unit. Tidak diindeks.
8. Biaya pengiriman kanal = BBM + perawatan + biaya trip lain + jasa angkut.

Biaya pengiriman disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tidak masuk akrual. Gaji awak tidak dihitung di sini (lewat K-33 atau K-51). Unit per titik antar, titik antar per trip, dan kapasitas muat per trip **wajib tidak nol di setiap kanal**, juga pada kanal yang seluruhnya memakai jasa angkut (porsi armada sendiri nol), karena ketiganya pembagi.
Input: L2.E1.UKURAN_DROP, L2.E1.PORSI_SENDIRI, L2.E1.DROP_TRIP, L2.E1.KAP_MUAT, L2.E1.KM_TRIP, L2.E1.LITER_KM, L2.E1.HARGA_BBM, L2.E1.PERAWATAN_KM, L2.E1.TOL_TRIP, L2.E1.TARIF_ANGKUT.

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal (K-14) + pendapatan jasa pendukung (nol, K-17) − penjualan ke kanal internal (nol, K-17).

**K-17 Blok yang tidak dipakai bisnis ini.** Semuanya netral bila kosong:
- jasa pendukung (pendapatan jasa, beban pokok jasa). Dimensi lini jasa `v` diberi satu anggota dan seluruh isiannya dikosongkan;
- garansi dan servis;
- kanal transfer internal antar-engine;
- pembelian dalam valuta asing dan bea masuk;
- biaya proses yang dikapitalisasi dan susut penanganan sebelum masuk stok.

Input (semuanya kosong): L2.E1.VOL_JASA, L2.E1.TARIF_JASA, L2.E1.BIAYA_JASA_UNIT, L2.E1.GARANSI_PCT, L2.E1.PORSI_INTERNAL, L2.E1.HARGA_USD, L2.E1.BEA_PCT, L2.E1.BIAYA_PROSES_UNIT, L2.E1.SUSUT_PROSES_PCT.

**K-18 Tenaga penjual counter (SPG).** Jumlah orang khusus kelompok JUAL **tidak diisi langsung**: ia adalah jumlah atas kanal dari (jumlah counter kanal itu × SPG per counter kanal itu). Hasilnya boleh pecahan dan tidak dibulatkan. Gaji, THR, bonus, dan BPJS SPG mengikuti K-50 sampai K-58 dengan gaji pokok dan tunjangan kelompok JUAL, dan masuk beban penjualan lewat biaya SDM kelompok JUAL (K-44). Tidak ada beban SPG di beban penjualan khusus engine.
Input: L3.OPS31.JUMLAH_COUNTER, L3.OPS31.SPG_PER_COUNTER (hasilnya mengisi L1.9.HC_KHUSUS kelompok JUAL; jangan mengisi L1.9.HC_KHUSUS untuk kelompok JUAL).

---

## C. Kapasitas dan kegiatan gudang serta toko

**K-20 Jam tersedia dan kapasitas aktivitas.** Per aktivitas:
- jam tersedia = hari kerja (K-05) × shift per hari × jam efektif per shift × jumlah lini × (1 − persen henti);
- kapasitas unit per bulan = jam tersedia × kapasitas unit per jam per lini.

Input: L2.E1.SHIFT, L2.E1.JAM_SHIFT, L2.E1.LINI, L2.E1.HENTI_PCT, L2.E1.KAP_JAM.

**K-21 Unit yang ditangani.** Per produk × aktivitas = unit dibeli bulan itu (K-25, jumlah yang dipesan, **sebelum** dikurangi selisih terima) × bobot arus masuk aktivitas + unit terjual produk (K-10, sebelum retur) × bobot arus keluar aktivitas + unit retur produk (K-13, seluruh retur: layak dan rusak) × bobot arus retur aktivitas. Bobot adalah porsi arus yang melewati aktivitas itu; aktivitas yang tidak menangani suatu arus bobotnya kosong.
Input: L2.E1.BOBOT_MASUK, L2.E1.BOBOT_KELUAR, L2.E1.BOBOT_RETUR.

**K-22 Jam alat, jam orang, dan utilisasi.**
- Jam alat per aktivitas = jumlah atas produk dari (unit ditangani × jam alat per unit). Jam orang per aktivitas dihitung sama dengan jam orang per unit.
- Jam alat **per produk** dan jam orang **per produk** = jumlah yang sama atas semua aktivitas.
- Kebutuhan operator aktivitas = orang per lini per shift × jumlah lini × shift per hari. Jam orang tersedia = kebutuhan operator × jam efektif per shift × hari kerja (tanpa faktor henti).
- Utilisasi aktivitas = yang **terbesar** dari tiga rasio: jam alat ÷ jam tersedia; jumlah unit ditangani semua produk ÷ kapasitas unit per bulan; jam orang ÷ jam orang tersedia. Nilainya boleh di atas 1.
- Utilisasi penentu = utilisasi tertinggi di antara aktivitas.

Jam tersedia, kapasitas unit, dan jam orang tersedia adalah pembagi: shift, jam per shift, lini, kapasitas per jam, dan orang per lini **wajib tidak nol di setiap aktivitas**. Jumlah pekerja harian hanya dipakai cek kecukupan operator (memo).
Input: L2.E1.JAM_MESIN_UNIT, L2.E1.JAM_ORANG_UNIT, L2.E1.ORANG_PER_LINI, L2.E1.HC_HARIAN.

**K-22a Shift tambahan.** Engine E1 **tidak punya** blok shift tambahan: tidak ada shift cadangan, tidak ada biaya shift, dan tidak ada pembulatan ke atas. Kapasitas hanya dari shift dasar (K-20). Utilisasi di atas 1 tidak menimbulkan biaya apa pun; ia hanya memunculkan cek kapasitas (memo).

**K-23 Ruang simpan.** Ruang terpakai per produk = stok **akhir** bulan itu dalam unit (K-25) × ruang per unit. Utilisasi ruang = jumlah ruang terpakai semua produk ÷ kapasitas ruang simpan. Kapasitas ruang wajib tidak nol.
Input: L2.E1.RUANG_UNIT, L2.E1.KAP_RUANG.

---

## D. Pembelian, prinsipal, dan persediaan barang dagang

**K-24 Susut dan penghapusan (unit).** Unit susut (selisih opname) = stok unit **akhir bulan lalu** × persen selisih opname. Unit dihapus (rusak atau usang) = stok unit akhir bulan lalu × persen penghapusan.
Input: L3.OPS31.SELISIH_OPNAME_PCT (mengisi L2.E1.SUSUT_PCT; jangan mengisi L2.E1.SUSUT_PCT), L2.E1.HAPUS_PCT.

**K-25 Rencana pembelian dan stok unit.**
- Hari pengaman **tidak diisi langsung** = hari pengaman dasar + hari stok tambahan.
- Target stok akhir (unit) = unit terjual produk **bulan berikut** (K-03) × (hari waktu tunggu + hari siklus pesan + hari pengaman) ÷ hari kalender **bulan itu**. Hari waktu tunggu, siklus, dan pengaman memakai isian bulan itu.
- Kebutuhan unit layak = unit terjual − unit retur layak + unit dihapus + unit susut + target stok akhir − stok akhir bulan lalu, **minimal nol**.
- Persen selisih terima **tidak diisi langsung** = persen rusak saat terima + persen kurang saat terima.
- Faktor terima = (1 − persen selisih terima) × (1 − persen susut penanganan); susut penanganan kosong di paket ini (K-17).
- Unit dibeli = kebutuhan unit layak ÷ faktor terima. Tidak dibulatkan.
- Unit layak masuk stok = unit dibeli × faktor terima. Unit diklaim saat terima = unit dibeli × persen selisih terima.
- Stok akhir (unit) = stok akhir bulan lalu + unit layak masuk stok − unit terjual + unit retur layak − unit susut − unit dihapus.

Input: L3.OPS31.LEAD_TIME_PRINSIPAL (mengisi L2.E1.LEAD_TIME), L3.OPS31.SIKLUS_PESAN_SKU (mengisi L2.E1.SIKLUS_PESAN), L3.OPS31.HARI_PENGAMAN_DASAR, L3.OPS31.HARI_STOK_TAMBAH (jumlahnya mengisi L2.E1.PENGAMAN), L3.OPS31.RUSAK_TERIMA_PCT, L3.OPS31.KURANG_TERIMA_PCT (jumlahnya mengisi L2.E1.SELISIH_TERIMA_PCT). Jangan mengisi L2.E1.LEAD_TIME, L2.E1.SIKLUS_PESAN, L2.E1.PENGAMAN, dan L2.E1.SELISIH_TERIMA_PCT.
Saldo awal: stok unit per produk (L2.E1.STOK_UNIT di `saldo_awal.csv`).

**K-26 Harga perolehan dan nilai pembelian.**
- Biaya transfer antartoko per pcs **tidak diisi langsung** = porsi stok yang dipindah × ongkos transfer per pcs dipindah.
- Harga perolehan per unit dibeli = harga beli dari vendor × (1 + skenario bahan) + ongkos kirim masuk per pcs + biaya transfer per pcs. Skenario bahan hanya mengenai harga beli vendor. Semua harga tanpa PPN dan tidak diindeks inflasi. (Bagian valuta asing, bea masuk, dan biaya proses kosong, K-17.)
- Nilai pembelian per produk = unit dibeli × harga perolehan per unit. Dasarnya unit **dibeli**, bukan unit layak.

Nilai pembelian **bruto** ini (sebelum rabat, klaim, dan kompensasi di K-27) adalah "pembelian barang dagang" yang dipakai PPN masukan (K-81) dan utang usaha (K-91).
Input: L3.OPS31.HARGA_BELI_VENDOR (mengisi L2.E1.HARGA_LOKAL), L3.OPS31.ONGKOS_KIRIM_MASUK (mengisi L2.E1.ONGKOS_MASUK), L3.OPS31.PORSI_TRANSFER, L3.OPS31.ONGKOS_TRANSFER (hasil kalinya mengisi L2.E1.BIAYA_MASUK_UNIT). Jangan mengisi L2.E1.HARGA_LOKAL, L2.E1.ONGKOS_MASUK, dan L2.E1.BIAYA_MASUK_UNIT.

**K-27 Pengurang nilai persediaan dari prinsipal.** Tiga pos, per produk, semuanya mengurangi nilai persediaan pada bulan itu:
- Rabat pembelian = nilai pembelian produk (K-26, bruto) × jumlah atas prinsipal dari (porsi pembelian produk itu dari prinsipal × persen rabat prinsipal itu).
- Klaim saat terima = unit diklaim saat terima (K-25) × harga perolehan per unit (K-26) **di luar biaya proses sendiri**. Biaya proses sendiri per unit tidak ditagihkan ke vendor, jadi dikeluarkan lebih dulu dari harga perolehan. Di paket ini biaya proses sendiri kosong (nol, K-17), jadi dasarnya harga perolehan penuh, termasuk ongkos kirim masuk dan biaya transfer.
- Kompensasi penurunan harga = stok unit **akhir bulan lalu** × kompensasi per unit stok. Tidak diindeks.

Porsi pembelian per produk dari semua prinsipal harus berjumlah 1.
Input: L2.E1.PORSI_PRINSIPAL, L2.E1.RABAT_BELI_PCT, L2.E1.PP_UNIT.

**K-28 Persediaan barang dagang: rata-rata tertimbang bulanan.** Per produk:
- Biaya rata-rata per unit = (saldo Rp akhir bulan lalu + nilai pembelian − klaim saat terima − rabat pembelian − kompensasi penurunan harga) ÷ (stok unit akhir bulan lalu + unit layak masuk stok). Pembagi ini wajib tidak nol.
- Beban pokok barang terjual = (unit terjual − unit retur, seluruh retur) × biaya rata-rata.
- Beban barang rusak dari retur = unit retur rusak × biaya rata-rata.
- Beban susut dan selisih persediaan = unit susut × biaya rata-rata.
- Penghapusan persediaan = unit dihapus × biaya rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − klaim saat terima − rabat pembelian − kompensasi penurunan harga − beban pokok barang terjual − beban barang rusak dari retur − beban susut − penghapusan.

Biaya gudang dan layan (K-34) **tidak** dikapitalisasi ke persediaan. Saldo awal: saldo Rp per produk (L2.E1.SALDO_DAGANG) dan stok unit per produk (L2.E1.STOK_UNIT), dua-duanya diisi.

**K-28a Penyisihan penurunan nilai persediaan.** Saldo penyisihan per produk = saldo persediaan Rp akhir bulan itu (K-28) × porsi nilai stok usang × persen selisih biaya terhadap nilai realisasi bersih. Beban penurunan nilai bulan itu = jumlah saldo penyisihan semua produk akhir bulan itu − jumlah saldo penyisihan akhir bulan lalu (boleh negatif = pemulihan). Beban ini masuk beban pokok penjualan (K-37) dan nonkas. Persediaan di neraca disajikan setelah dikurangi penyisihan (K-94).
Input: L2.E1.USANG_PCT, L3.OPS31.NRV_POTONGAN (mengisi L2.E1.NRV_POTONG_PCT; jangan mengisi L2.E1.NRV_POTONG_PCT).
Saldo awal: L2.E1.PENYISIHAN_SALDO per produk.

**K-28b Insentif dan klaim barang rusak (pengurang beban pokok).**
- Insentif prinsipal per produk = unit terjual produk (K-10, sebelum retur) × insentif per unit terjual. Tidak diindeks.
- Klaim barang rusak per produk = beban barang rusak dari retur (K-28) × porsi yang dapat diklaim.

Keduanya mengurangi beban pokok penjualan (K-37), bukan persediaan.
Input: L2.E1.INSENTIF_UNIT, L2.E1.KLAIM_RUSAK_PCT.

**K-28c Klaim terhitung per prinsipal, klaim ditolak, dan piutang prinsipal.**
- Klaim dan rabat terhitung per prinsipal = jumlah atas produk dari [(klaim saat terima + klaim barang rusak + insentif + kompensasi penurunan harga) produk itu × porsi pembelian produk itu dari prinsipal] **ditambah** [jumlah atas produk dari (nilai pembelian produk × porsi pembelian dari prinsipal)] × persen rabat prinsipal itu. Jadi rabat dihitung dengan tarif tiap prinsipal sendiri; pos lain dibagi menurut porsi pembelian.
- Klaim dan rabat ditolak per prinsipal = klaim terhitung prinsipal × persen ditolak. Jumlahnya menambah beban pokok penjualan (K-37).
- Saldo piutang klaim dan rabat per prinsipal = (klaim terhitung − klaim ditolak) bulan itu × hari tagih klaim ÷ hari kalender. Tanpa PPN. Sisanya dianggap diterima tunai bulan itu.
- Uang muka kepada vendor diisi sebagai **saldo akhir bulan** per prinsipal; perubahannya arus kas operasi.

Piutang prinsipal dan uang muka vendor adalah "aset operasi lain engine" (K-95).
Input: L2.E1.TOLAK_PCT, L2.E1.HARI_TAGIH_KLAIM, L3.OPS31.UANG_MUKA_VENDOR (mengisi L2.E1.UM_PRINSIPAL; jangan mengisi isian L2.E1.UM_PRINSIPAL).
Saldo awal: L2.E1.PIUTANG_PRINSIPAL dan L2.E1.UM_PRINSIPAL per prinsipal.

**K-28d Pembiayaan persediaan.** Saldo utang pembiayaan persediaan = jumlah atas produk dari (saldo persediaan Rp akhir bulan itu, K-28, **sebelum** penyisihan × porsi dibiayai produk itu). Bunga bulan itu = saldo pembiayaan **akhir bulan lalu** × suku bunga tahunan ÷ 12, dibayar tunai bulan itu. Saldo pembiayaan adalah "liabilitas operasi lain engine" (K-96), sehingga perubahannya berada di arus kas operasi; bunganya masuk beban keuangan (K-100), bukan beban pokok.
Input: L2.E1.PORSI_DIBIAYAI, L2.E1.BUNGA_STOK_PCT.
Saldo awal: L2.E1.SALDO_PEMBIAYAAN.

---

## E. Upah layan langsung, biaya gudang, dan beban pokok

**K-29 Pool biaya gudang dan toko.** Sepuluh pool, dengan sifat dan basis alokasi. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti gudang, toko, dan armada operasi.

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | SEMI | jam orang |
| 2 | Staf gudang dan toko | Biaya SDM kelompok STAF_PABRIK | TETAP | jam orang |
| 3 | Penyusutan | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK | TETAP | jam alat |
| 4 | Listrik | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam alat |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | jam alat |
| 6 | Pemeliharaan alat angkut dan rak | Bagian dasar: dasar × indeks inflasi | SEMI | jam alat |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas per produk |
| 8 | Keamanan dan kebersihan | Dasar × indeks inflasi | TETAP | luas per produk |
| 9 | Pengendalian mutu dan opname | Dasar × indeks inflasi | TETAP | unit terjual per produk (K-10) |
| 10 | Asuransi persediaan | Dasar × indeks inflasi | TETAP | luas per produk |

Porsi biaya bersama engine = 100% karena paket hanya berisi satu engine; isian ini **wajib 1** (kosong berarti nol, bukan 1).
Input: L2.E1.POOL_LISTRIK_DASAR, L2.E1.POOL_AIR_DASAR, L2.E1.POOL_PEML_ALAT_DASAR, L2.E1.POOL_PEML_BANG_DASAR, L2.E1.POOL_KEAMANAN_DASAR, L2.E1.POOL_MUTU_DASAR, L2.E1.POOL_ASURANSI_STOK_DASAR, L2.E1.LUAS_PRODUK, L2.E1.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 boleh punya tarif per **jam alat**, pada harga Desember 2026. Bagian mengikuti kegiatan pool itu = tarif × jumlah jam alat semua produk bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool gudang tunai (pool 4–10), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam alat produk terhadap jumlah jam alat semua produk (ketiga pool memakai basis yang sama), tanpa faktor serap. Bila jumlah jam alat nol, bagian ini nol. Ia menambah biaya gudang per produk (K-32 butir 5).

Input: L2.E1.POOL_LISTRIK_TARIF, L2.E1.POOL_AIR_TARIF, L2.E1.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E1.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur.** Utilisasi acuan = **yang lebih tinggi** antara utilisasi penentu aktivitas (K-22) dan utilisasi ruang simpan (K-23). Faktor serap = min(1; utilisasi acuan ÷ utilisasi kapasitas normal). Bagian tetap yang diserap produk = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap (jumlah bagian tetap semua pool − jumlah yang diserap) dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu.
Input: L2.E1.KAP_NORMAL (wajib tidak nol).

**K-32 Urutan dan cara alokasi biaya gudang.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk (jam orang per produk, jam alat per produk, luas per produk, atau unit terjual per produk; lihat tabel K-29).
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a). Hasilnya **biaya gudang per produk**.

Tidak ada alokasi bertahap antarpool. Jumlah basis tiap pool atas semua produk wajib tidak nol.

**K-33 Upah layan langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan borongan, THR, bonus, BPJS) × porsi biaya bersama (= 1) dialokasikan ke produk menurut porsi jam orang produk (semua aktivitas, K-22) terhadap jumlah jam orang semua produk. Tidak terkena faktor serap.
Upah harian dan borongan sendiri dihitung di K-52 dari basis upah tiap aktivitas.
Input: L2.E1.BASIS_UPAH, L2.E1.TARIF_BORONG, L1.9.TARIF_JAM_HARIAN.

**K-34 Biaya gudang dan layan.** Per produk = upah layan langsung (K-33) + biaya gudang per produk (K-32). Seluruhnya dibebankan ke beban pokok penjualan **bulan itu**; tidak ada bagian yang masuk persediaan dan tidak ada barang dalam proses.

**K-36 Varians biaya gudang.** Pada bulan BP varians nol.
Input: L2.E1.GL_LISTRIK, L2.E1.GL_AIR, L2.E1.GL_PEML_ALAT, L2.E1.GL_PEML_BANG, L2.E1.GL_KEAMANAN, L2.E1.GL_MUTU, L2.E1.GL_ASURANSI_STOK (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah atas semua produk dari beban pokok barang terjual (K-28)
- \+ biaya gudang dan layan semua produk (K-34)
- \+ beban kapasitas menganggur (K-31)
- \+ beban barang rusak dari retur, beban susut dan selisih persediaan, dan penghapusan persediaan (K-28)
- \+ beban penurunan nilai persediaan (K-28a)
- \+ klaim dan rabat ditolak semua prinsipal (K-28c)
- − insentif prinsipal dan klaim barang rusak (K-28b)
- \+ beban pokok jasa pendukung (nol, K-17) + varians (nol, K-36).

Rabat pembelian, klaim saat terima, dan kompensasi penurunan harga **tidak** muncul sendiri di beban pokok; pengaruhnya lewat biaya rata-rata (K-28). Biaya pengiriman, biaya saluran, dan subsidi ongkos kirim ada di beban penjualan, bukan beban pokok.

---

## F. Beban penjualan

**K-40 Pengiriman (lapis umum).** Volume jual (unit terkirim, sebelum retur) per kanal × ongkos kirim per unit kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain. Di OPS-31 pos ini **kosong (nol)**: biaya pengiriman dihitung engine (K-15a), dan mengisi keduanya berarti menghitung ganda.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41 Komisi (lapis umum).** Pendapatan neto kanal × persen komisi kanal itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang. Di OPS-31 pos ini **kosong (nol)**: komisi marketplace dan biaya platform dihitung engine sebagai biaya saluran (K-15).
Input: L1.8.KOMISI_PCT (kosong).

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44 Isi beban penjualan.** Pengiriman lapis umum (nol, K-40) + komisi lapis umum (nol, K-41) + promosi + listing + biaya SDM kelompok JUAL (termasuk SPG, K-18) + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban penjualan engine. Beban penjualan engine = jumlah atas kanal dari (biaya pengiriman K-15a + biaya saluran K-15 + beban penjualan khusus K-15) + beban garansi (nol, K-17). **Seluruh** beban penjualan engine, termasuk biaya saluran, kena PPN masukan dan masuk utang lain-lain (K-81, K-92).

---

## G. Beban umum dan administrasi

**K-45 Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-63).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas. Alokasi ini dibayar tunai di bulan yang sama dan tidak kena PPN.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (operator gudang dan toko), TIDAK_LANGSUNG, STAF_PABRIK (staf gudang dan toko), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus. Di OPS-31 jumlah khusus hanya ada pada kelompok JUAL, yaitu SPG counter yang dihitung lapis khusus (K-18); untuk kelompok lain kosong. Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L3.OPS31.JUMLAH_COUNTER, L3.OPS31.SPG_PER_COUNTER (mengisi L1.9.HC_KHUSUS kelompok JUAL; L1.9.HC_KHUSUS kelompok lain kosong).

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52 Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jumlah jam orang semua aktivitas berbasis JAM (K-22) × tarif jam harian + jumlah atas aktivitas berbasis BORONG dari (unit ditangani semua produk di aktivitas itu, K-21 × tarif borongan aktivitas itu)) × indeks upah × (1 + skenario upah). Aktivitas berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG. Engine ini tidak punya biaya shift tambahan (K-22a).
Input: L2.E1.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E1.TARIF_BORONG.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah layan langsung per produk (K-33), lalu ke beban pokok penjualan bulan itu;
- TIDAK_LANGSUNG ke pool 1 (K-29);
- STAF_PABRIK ke pool 2 (K-29);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62 Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (gudang, toko, dan armada operasi) ke pool penyusutan (pool 3, K-29), lalu ke beban pokok lewat biaya gudang per produk atau beban kapasitas menganggur; tidak ada bagian yang masuk persediaan;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64 Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65 Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi habis selama masa manfaat yang diisi, mulai Januari.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT.

**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + pool gudang tunai, yaitu pool 4–10 termasuk bagian bertarif K-29a) bulan itu × hari akrual ÷ hari kalender. Beban penjualan engine tidak masuk dasar akrual. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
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

**K-80 PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (K-14: setelah potongan, promo dan rafaksi, dan retur) × porsi kena PPN kanal itu, ditambah pendapatan jasa pendukung (nol, K-17; bila ada seluruhnya kena PPN). PPN keluaran = dasar × tarif PPN. Biaya saluran dan margin department store tidak mengubah dasar ini selain lewat potongan K-11.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81 PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian barang dagang + dasar pembelian non-bahan + belanja modal. Pembelian barang dagang = jumlah nilai pembelian **bruto** semua produk (K-26), sebelum rabat, klaim, dan kompensasi prinsipal. Dasar pembelian non-bahan = 14 pos beban umum tunai + pool gudang tunai (pool 4–10, bagian dasar dan bagian bertarif K-29a) + pengiriman lapis umum (nol) + promosi + listing + seluruh beban penjualan engine (K-44: biaya pengiriman, biaya saluran, beban penjualan khusus). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi lapis umum, bunga pembiayaan persediaan, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82 Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Saldo kurang bayar disajikan sebagai liabilitas, dan saldo lebih bayar sebagai aset (pajak dibayar di muka).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84 Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo positif disajikan sebagai utang pajak, saldo negatif sebagai aset (pajak dibayar di muka). Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85 Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo positif disajikan sebagai aset, negatif sebagai liabilitas.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di OPS-31 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90 Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu (K-14) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN dan tidak dikurangi biaya saluran; pendapatan jasa pendukung (nol) tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91 Utang usaha (pembelian barang dagang).** Saldo = pembelian barang dagang bulan itu (nilai bruto, K-26 dan K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94 Persediaan di neraca.** Persediaan = jumlah saldo persediaan barang dagang semua produk (K-28) dikurangi jumlah saldo penyisihan penurunan nilai (K-28a). Tidak ada bahan, barang dalam proses, atau barang jadi.

**K-95 Aset modal kerja.** (Piutang dana talangan tidak dipakai di OPS-31; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (piutang klaim dan rabat prinsipal + uang muka vendor, K-28c) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + pajak dibayar di muka (PPN lebih bayar, PPh badan lebih bayar, PPh final dibayar di muka).

**K-96 Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (bila kurang bayar) + utang PPN (bila kurang bayar) + utang PPh final + provisi + liabilitas operasi lain engine (utang pembiayaan persediaan, K-28d).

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
- − Beban keuangan bersih: bunga pinjaman + bunga sewa + bunga pembiayaan persediaan (K-28d) − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101 Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + amortisasi aset lain engine (nol), yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang masih melekat di persediaan. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102 Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + aset pajak tangguhan (bila positif).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa + liabilitas pajak tangguhan (bila negatif).
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103 Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, biaya dibayar di muka, pajak dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, bunga pembiayaan persediaan, perubahan utang pembiayaan persediaan, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dan pembayaran biaya dibayar di muka berada di operasi.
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

## O. Lapis khusus OPS-31 yang tidak memengaruhi laporan
Analisis per pcs dan per produk (penjualan rata-rata per hari, hari stok, usulan unit beli, titik pesan ulang, nilai bersih mengejar target rabat, komitmen pembelian terbuka, rabat per unit dan harga beli neto, nilai unit masuk, susut dan rusak per unit terjual, nilai susut, penyisihan nilai persediaan, harga jual neto per unit, porsi pendapatan per kanal, margin kotor per unit, volume terealisasi, pendapatan neto, beban pokok barang dagang, piutang usaha, persediaan, siklus kas, sell-through, biaya saluran per pcs, HPP per pcs, susut dan stok lama per pcs, potongan harga, beban komisi dan gaji SPG, margin realisasi musim) adalah memo atau subtotal ulang. Begitu juga di engine: titik pesan ulang, hari stok, harga bersih dan margin per unit, biaya kirim per unit, muatan per trip, penjualan hilang, bagian variabel beban pokok, semua cek kapasitas, cek pemenuhan, cek muatan, cek mutasi persediaan, cek klaim, dan cek alokasi. Pos-pos ini tidak masuk KUNCI.
Pembanding aktual (stok opname, laporan penjualan department store, dana pencairan marketplace, saldo persediaan dan biaya gudang menurut buku besar) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
**Hubungan kontrol TB.** Saldo akun laba rugi di TB bersifat kumulatif sejak Januari (debit positif, kredit negatif). Jumlah semua akun neraca nol. Jumlah semua akun laba rugi = minus laba bersih kumulatif (K-100) + saldo akun IDLE (beban kapasitas menganggur, K-31). IDLE satu-satunya akun yang mencatat ulang biaya tanpa akun lawan, karena biaya itu sudah ada di akun SDM, penyusutan, dan pool.
Input (kosong pada bulan BP): L3.OPS31.STOK_OPNAME, L3.OPS31.LAPORAN_JUAL_DS, L3.OPS31.DANA_CAIR, L2.E1.STOK_AKTUAL_GL, dan tujuh pembanding biaya gudang di K-36.

---

## P. Anggota dimensi dan syarat skenario

**Anggota dimensi engine** (ditulis di `anggota.csv` dengan lingkup `E1`; daftar ini mengisi L2.E1.PRODUK, L2.E1.KANAL, L2.E1.PRINSIPAL, L2.E1.AKTIVITAS, L2.E1.LAYANAN, L2.E1.POOL dan menggantikan daftar di L3.OPS31.PRODUK, L3.OPS31.KANAL, L3.OPS31.PRINSIPAL, L3.OPS31.AKTIVITAS). Tidak ada selektor anggota tetap ke dimensi engine di paket ini, jadi nama boleh generik; pakai nama berikut supaya seragam:
- produk `p`: `atasan`, `bawahan` (boleh ditambah `aksesoris dan sepatu`);
- kanal `c`: `toko`, `konsinyasi`, `online` (boleh ditambah `outlet dan bazar`);
- prinsipal `r`: `vendor utama`, `maklon`;
- aktivitas `s`, berurutan menurut arus barang: `terima`, `simpan`, `ambil dan kemas`, `muat dan kirim`, `retur`. Basis upah tiap aktivitas ditulis sebagai atribut `L2.E1.BASIS_UPAH` bernilai `JAM`, `BORONG`, atau `BULANAN` (ejaan wajib persis);
- lini jasa `v`: satu anggota `jasa pendukung`, tanpa isian (K-17);
- pool `g`, **wajib sepuluh dan berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf gudang dan toko`, `penyusutan`, `listrik`, `air dan utilitas`, `pemeliharaan alat`, `pemeliharaan bangunan`, `keamanan dan kebersihan`, `mutu dan opname`, `asuransi persediaan`. Porsi variabel pool (K-30) diisi menurut nama ini.

**Nama yang wajib persis** (dirujuk rumus engine dan lapis khusus; lingkup `L1`):
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`;
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM`.

Dimensi lapis umum lain mengikuti pola `PRD-03/masukan/anggota.csv`.

**Pembagi yang wajib tidak nol** (bila nol, mesin memberi galat, bukan nol): unit per titik antar, titik antar per trip, dan kapasitas muat per trip di setiap kanal (K-15a); shift, jam per shift, lini, kapasitas per jam, dan orang per lini di setiap aktivitas, dengan persen henti di bawah 1 (K-20, K-22); kapasitas ruang (K-23); faktor terima dan stok awal + unit layak tiap produk (K-25, K-28); utilisasi kapasitas normal (K-31); jumlah jam orang, jam alat, luas, dan unit terjual semua produk (K-32, K-33). Setiap produk terjual dan dibeli di setiap bulan, dan setiap kanal punya penjualan di setiap bulan.

**Syarat skenario** (supaya kunci menguji semua kebijakan di atas):
1. Tiga bulan, Januari sampai Maret 2027, semua berstatus BP. Paling sedikit dua produk, tiga kanal (satu toko sendiri, satu konsinyasi dengan margin department store dan counter ber-SPG, satu daring dengan komisi marketplace, subsidi ongkos kirim, dan retur), dua prinsipal, lima aktivitas, sepuluh pool.
2. Permintaan berbeda antarbulan (supaya "bulan berikut" berbeda dari "bulan itu"), dan tingkat pemenuhan di bawah 1 di paling sedikit satu sel.
3. Markdown, margin department store, promo dan rafaksi, retur, dan porsi retur layak (di antara 0 dan 1) tidak nol.
4. Waktu tunggu, siklus pesan, hari pengaman dasar, hari stok tambahan, persen rusak dan kurang saat terima, selisih opname, penghapusan, ongkos kirim masuk, porsi dan ongkos transfer tidak nol. Kebutuhan beli positif untuk setiap produk di setiap bulan.
5. Dua prinsipal dengan persen rabat **berbeda** (satu boleh nol), porsi pembelian per produk berjumlah 1 dan berbeda antarproduk; persen ditolak, hari tagih klaim, insentif per unit, porsi klaim barang rusak, dan uang muka vendor tidak nol. Kompensasi penurunan harga tidak nol di paling sedikit satu bulan.
6. Porsi stok usang dan selisih terhadap nilai realisasi bersih tidak nol; saldo awal penyisihan tidak nol.
7. Porsi persediaan dibiayai dan suku bunganya tidak nol; saldo awal pembiayaan tidak nol.
8. Engine ini tidak punya shift tambahan (K-22a); tidak ada syarat shift.
9. Tarif pool diisi untuk listrik dan pemeliharaan alat; tarif air dan utilitas dikosongkan. Jam alat per unit tidak nol di paling sedikit dua aktivitas dan berbeda antarproduk.
10. Faktor serap di bawah 1 di paling sedikit satu bulan, sehingga beban kapasitas menganggur tidak nol; dan di paling sedikit satu bulan utilisasi ruang simpan lebih tinggi daripada utilisasi penentu aktivitas.
11. Basis upah: paling sedikit satu aktivitas `JAM`, satu `BORONG`, satu `BULANAN`; tarif jam harian dan tarif borongan tidak nol.
12. Pengiriman: paling sedikit satu kanal dengan porsi armada sendiri di antara 0 dan 1, dan dua hitungan trip (menurut titik antar dan menurut muatan) memberi hasil berbeda. Harga BBM, perawatan per km, biaya per trip, dan tarif jasa angkut tidak nol.
13. Inflasi dan kenaikan upah tidak nol di paling sedikit satu bulan (K-07), supaya pos yang diindeks berbeda dari yang tidak.
14. Porsi biaya bersama engine = 1. Ongkos kirim per unit dan komisi lapis umum kosong (K-40, K-41). Blok K-17 kosong.
15. Semua input skenario (L1.17) kosong. Neraca pembuka seimbang, termasuk persediaan barang dagang, penyisihan, piutang prinsipal, uang muka vendor, dan utang pembiayaan persediaan; saldo awal Rp persediaan dan stok unit konsisten (biaya per unit awal wajar).
