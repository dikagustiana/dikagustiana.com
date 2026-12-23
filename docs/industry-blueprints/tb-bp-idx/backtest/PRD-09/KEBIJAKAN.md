# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-09 (kebun kelapa sawit dan pabrik kelapa sawit dalam satu entitas)

Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus PRD-09.
- **E4 (kebun):** blok tanaman belum menghasilkan dan blok tanaman menghasilkan; pokok ditanam, dirawat, dan dipanen; hasil berupa tandan buah segar (TBS). TBS dijual ke pabrik sendiri dengan harga sama dengan biaya, dan sebagian ke pabrik kelapa sawit pihak ketiga.
- **E3 (pabrik kelapa sawit, disingkat PKS):** TBS dari kebun sendiri, plasma, dan pihak ketiga diolah dalam tiga tahap menjadi minyak sawit mentah (CPO); tandan kosong, inti sawit, dan cangkang adalah produk ikutan. CPO dijual ke pembeli domestik dan ekspor.

Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03. Kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus kedua engine dan PRD-09, dengan subjudul per engine:
- PKS (E3): K-10 sampai K-37;
- kebun (E4): K-110 sampai K-137;
- aliran antar-engine: E.3 (K-140 sampai K-143).

Kata "kanal" di lapis umum berarti salah satu dari empat kanal paket (K-140).

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, dan persen ditulis sebagai pecahan. Satuan:
- PKS (E3): kg untuk TBS, CPO, dan produk ikutan; kg untuk bahan kimia dan penolong; jasa angkut TBS dihitung per kg TBS diangkut; listrik dalam kWh dan solar dalam liter;
- kebun (E4): pokok (satu tanaman sawit), pokok-hari, janjang (tandan), kg TBS, dan hektare; pupuk dalam kg dan herbisida dan pestisida dalam liter;
- jam untuk jam mesin dan jam orang.

Pokok, janjang, kg, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara: hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Porsi kanal TBS di masukan ditulis dengan 34 digit; pakai apa adanya. Harga jual, harga bahan, harga bibit, dan tarif adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03† Nilai bulan berikut di bulan terakhir.** Target stok yang memakai arus **bulan berikutnya**:
- barang jadi CPO (penjualan bulan berikut, K-23);
- bahan PKS (pemakaian bulan berikut, K-26);
- produk ikutan (kg terbentuk bulan berikut, K-23b);
- bahan kebun (pemakaian bulan berikut, K-126).

Target stok TBS di kebun memakai produksi **bulan itu**, bukan bulan berikut (K-136b). Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi PKS (K-36), varians biaya blok kebun (K-136), dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dasar pool tunai dan tarif pool PKS (K-29, K-29a), harga energi proses PKS (K-28), dan dasar pool tunai dan tarif pool kebun (K-129, K-129a).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian (PKS dan kebun), tarif borongan per kg PKS, dan tarif borongan per pokok-hari kebun (K-52).
- Tidak diindeks (nilai nominal bulan itu):
  - PKS: harga CPO, harga TBS plasma dan pihak ketiga dan potongannya, harga jasa angkut, harga bahan kimia, harga produk ikutan, dan harga transfer TBS kebun sendiri;
  - kebun: harga TBS ke pihak ketiga, harga bibit, harga pupuk dan herbisida;
  - ongkos kirim, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: volume jual CPO per kanal (K-10) dan janjang dipanen kebun (K-122). Jumlah pokok, penanaman, dan volume TBS terjual kebun tidak dikalikan langsung;
- SKEN_HARGA: harga CPO (K-10), harga produk ikutan untuk nilai realisasi neto dan pendapatannya (K-23a, K-15), dan harga TBS kebun ke kedua kanal (K-111). Untuk kanal pabrik sendiri, pengali ini dihapus lagi oleh harga transfer;
- SKEN_BAHAN: harga semua bahan PKS (K-25; untuk TBS kebun sendiri dihapus lagi oleh rumus harga lapis khusus) dan harga pupuk dan herbisida (K-126). Harga bibit **tidak** ikut;
- SKEN_ENERGI: harga energi proses PKS (K-28), pool listrik PKS bagian dasar dan bagian bertarif (K-29, K-29a), dan pool listrik dan air emplasemen kebun bagian dasar dan bagian bertarif (K-129, K-129a);
- SKEN_UPAH: dasar upah bulanan, tarif jam harian, tarif borongan PKS, dan tarif borongan kebun (K-51, K-52).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Tidak ada harga bahan dalam USD di paket ini (harga USD PKS dan kebun kosong, kurs kosong). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E3.HARGA_USD, L2.E4.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Kanal, volume, dan pendapatan

Paket ini memakai dua engine dalam satu entitas perkebunan sawit:
- **Engine PKS (E3)**, pengolahan TBS menjadi CPO. Kanal miliknya `kilang dan pembeli domestik` dan `pembeli ekspor`. Nomor kebijakannya K-10 sampai K-37.
- **Engine kebun (E4)**, blok tanaman sawit. Kanal miliknya `PKS sendiri` dan `pabrik kelapa sawit pihak ketiga`. Nomor kebijakannya K-110 sampai K-137.

TBS kebun yang dijual ke kanal `PKS sendiri` adalah transfer ke PKS dengan harga sama dengan biaya per kg TBS, lalu dieliminasi. Aliran antar-engine (penjualan internal, biaya bersama, eliminasi, dan lingkup kanal) ada di K-140 sampai K-143. Lapis umum memakai keempat kanal sekaligus (K-140). Kalimat "per kanal" di bagian engine hanya berlaku untuk kanal milik engine itu; tiap engine hanya mendaftar kanalnya sendiri.

**Urutan hitung yang disarankan untuk satu bulan.**
1. PKS: volume jual dan rencana produksi CPO, alur massa, jam, dan produk ikutan terbentuk (K-10, K-20 sampai K-23b). Ini tidak bergantung pada harga.
2. Kebun: pokok, pokok-hari, janjang, jam orang, jam kurang, dan tarif borongan (K-118 sampai K-123b).
3. Upah harian dan borongan kedua engine (K-52), lalu biaya SDM per kelompok (K-58) dan penyusutan (K-62, K-64).
4. Kebun: bahan, pool, biaya blok, aset biologis, persediaan TBS, dan biaya per kg TBS (K-124 sampai K-137), lalu penjualan TBS (K-110 sampai K-113).
5. PKS: harga bahan (memakai biaya per kg TBS kebun dari langkah 4), bahan, pool, biaya produksi, barang jadi, dan penjualan (K-24 sampai K-37, K-10 sampai K-15).
6. Lapis umum (bagian F sampai N).

### B.1 Engine PKS (E3)

Satuan volume E3 adalah **kg**. Objek biaya E3 adalah produk `p`; di paket ini hanya satu produk, **CPO**. Karena itu semua alokasi "ke produk" di E3 jatuh seluruhnya ke CPO selama basisnya tidak nol.

**K-10 Volume jual dan pendapatan kotor CPO.** Per kanal (`kilang dan pembeli domestik`, `pembeli ekspor`):
- Volume jual = volume isian bulan itu × (1 + skenario volume).
- Harga setelah skenario = harga isian bulan itu × (1 + skenario harga). Harga per kg, tanpa PPN, tidak diindeks.
- Pendapatan kotor = volume jual × harga setelah skenario. Pendapatan diakui pada bulan CPO diserahkan. Tidak ada kontrak menurut progres, pendapatan diterima di muka, atau konsinyasi.

Pada masukan ini pengapalan ekspor Februari kecil, sehingga stok CPO naik di Februari (K-23).
Input: L3.PRD09.VOL_JUAL_CPO (mengisi L2.E3.VOL_JUAL), L3.PRD09.HARGA_CPO (mengisi L2.E3.HARGA). Jangan mengisi L2.E3.VOL_JUAL dan L2.E3.HARGA.

**K-11 Potongan mutu (FFA).** Potongan = pendapatan kotor × persen potongan kanal itu (0,5% domestik, 1% ekspor). Potongan mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: L3.PRD09.POTONGAN_FFA (mengisi L2.E3.DISKON_PCT; jangan mengisi L2.E3.DISKON_PCT).

**K-12 Klaim pelanggan.** Klaim = pendapatan kotor × persen klaim. Dasarnya pendapatan **kotor**, bukan sesudah potongan. Di masukan ini hanya kanal ekspor (0,2%), diisi langsung di engine. Klaim mengurangi pendapatan pada bulan penjualan.
Input: L2.E3.KLAIM_PCT.

**K-13 Retur.** Retur = (pendapatan kotor − potongan) × persen retur. Kosong di masukan ini (nol). Bila diisi: barang retur dianggap rusak dan tidak kembali ke persediaan, dan beban pokok tetap dihitung dari volume yang dikirim.
Input: L2.E3.RETUR_PCT (kosong).

**K-14 Pendapatan neto CPO.** Per kanal = kotor − potongan − klaim − retur. Porsi penjualan internal kedua kanal E3 kosong, jadi dasar piutang dan dasar PPN keluaran per kanal E3 = pendapatan neto kanal itu. Angka per kanal ini juga dasar komisi lapis umum (K-41).
Input: L2.E3.PORSI_INTERNAL (kosong).

**K-15 Penjualan produk ikutan.** Tiga produk ikutan (`tandan kosong`, `inti sawit`, `cangkang`) terbentuk di proses (K-23a) dan dijual dari persediaannya (K-23b).
- Pendapatan produk ikutan = kg terjual × harga jual produk ikutan × (1 + skenario harga). Disajikan sebagai bagian pendapatan bersih ("penjualan produk sampingan"), dianggap tunai (tanpa piutang), tidak masuk kanal mana pun, dan dikenai PPN keluaran penuh pada tarif umum (tanpa porsi kena PPN kanal, K-80).
- Beban olah dan jual produk ikutan = pendapatan produk ikutan × persen biaya olah dan jual jenis itu. Beban ini disajikan di beban penjualan (K-44), kena PPN masukan, dan masuk utang lain-lain, tetapi **tidak** masuk akrual.

Harga produk ikutan per kg tetap sepanjang horizon.
Input: L3.PRD09.HARGA_IKUTAN_L3 (mengisi L2.E3.HARGA_IKUTAN), L3.PRD09.BIAYA_JUAL_IKUTAN (mengisi L2.E3.BIAYA_IKUTAN_PCT). Jangan mengisi kedua baris L2 itu.

**K-16 Pendapatan total.** Pendapatan bersih di laporan dibentuk di K-142: jumlah pendapatan neto semua kanal kedua engine + penjualan produk ikutan − penjualan internal TBS.

**K-17 Blok E3 yang tidak hidup.** Blok berikut netral karena isiannya kosong:
- kontrak menurut progres (pendapatan progres, aset dan liabilitas kontrak);
- royalti dan iuran atas penjualan;
- cukai dan pajak rokok, pita, penundaan dan jaminannya, PPN atas harga jual eceran;
- cadangan penurunan nilai barang jadi;
- kemasan beredar dan jaminannya;
- aset tetap dan provisi yang dikelola engine;
- harga bahan dalam USD, tarif borongan per produk, bahan kembali ke proses (rework), resep per kg barang jadi, dan penanda "produk tidak melalui tahap";
- shift tambahan (K-22a); beban penjualan khusus E3 per kanal.

Input: L2.E3.NILAI_KONTRAK, L2.E3.PCT_SELESAI, L2.E3.BEBAN_ROYALTI, L2.E3.HARI_BAYAR_ROYALTI, L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.KEMASAN, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.CAPEX_ASET_LAIN, L2.E3.DEPLESI_ASET_LAIN, L2.E3.BEBAN_PROVISI, L2.E3.AKRESI_LAIN, L2.E3.REALISASI_PROVISI, L2.E3.TARIF_BORONG_PRODUK, L2.E3.REWORK_PCT, L2.E3.RESEP_KELUAR, L2.E3.TIDAK_LEWAT, L2.E3.BEBAN_JUAL_LAIN (semuanya kosong).
Saldo awal (nol): L2.E3.SALDO_ASET_LAIN, L2.E3.SALDO_PROVISI_LAIN, L2.E3.SALDO_UTANG_ROYALTI, L2.E3.SALDO_ASET_KONTRAK, L2.E3.SALDO_LIAB_KONTRAK, L2.E3.PITA_STOK_UNIT, L2.E3.PITA_SALDO, L2.E3.CUKAI_JADI_SALDO, L2.E3.UTANG_CUKAI, L2.E3.UTANG_PAJAK_ROKOK, L2.E3.CAD_NRV, L2.E3.KEM_PASAR, L2.E3.KEM_MILIK, L2.E3.SALDO_KEMASAN, L2.E3.SALDO_JAMINAN.

### B.2 Engine kebun (E4)

Istilah: "blok" = kelompok tanaman yang dikelola bersama (dimensi `h`, empat blok); "hamparan" = jenis areal (dimensi `s`, dua hamparan); "pokok" = satu tanaman sawit; "janjang" = satu tandan buah. Satu-satunya produk kebun adalah `TBS panen kebun`, diukur dalam **kg**. Kosakata engine berasal dari peternakan: "ekor" berarti pokok, "kandang" berarti hamparan, "kohort/flok" berarti blok, "pakan dan OVK" berarti pupuk dan herbisida.

**K-110 Volume jual TBS.** Tidak ada input permintaan: TBS yang dijual adalah pasokan di atas stok target. Volume jual TBS (kg) dihitung di K-136b. Volume jual per kanal = volume jual TBS × porsi kanal itu bulan itu. Kedua porsi berjumlah 1 setiap bulan. Porsi kanal `PKS sendiri` di masukan ini sudah dipilih supaya kg TBS yang dijual ke PKS sendiri sama dengan kg TBS kebun sendiri yang dibeli PKS (K-26); sisanya dijual ke pabrik pihak ketiga.
Input: L3.PRD09.PORSI_KANAL_TBS (mengisi L2.E4.PORSI_KANAL; jangan mengisi L2.E4.PORSI_KANAL).

**K-111 Harga TBS dan pendapatan kotor.**
- Kanal `pabrik kelapa sawit pihak ketiga`: harga daftar per kg diisi per bulan (tanpa PPN, tidak diindeks).
- Kanal `PKS sendiri`: harga daftar adalah **harga transfer** = biaya rata-rata per kg TBS bulan itu (K-136b) ÷ (1 + skenario harga). Bila (1 + skenario harga) nol, harga transfer nol. Harga transfer adalah rumus lapis khusus, bukan isian.
- Harga jual = harga daftar × (1 + skenario harga). Untuk kanal PKS sendiri, pembagi di atas menghapus pengali ini, sehingga harga jual tepat sama dengan biaya rata-rata per kg TBS bulan itu.
- Pendapatan kotor per kanal = volume jual kanal itu (K-110) × harga jual.

Input: L3.PRD09.HARGA_TBS_LUAR (mengisi L2.E4.HARGA kanal pihak ketiga). Jangan mengisi L2.E4.HARGA untuk kedua kanal.

**K-112 Potongan, klaim, dan retur TBS.** Persen potongan, klaim, dan retur kebun kosong, jadi pendapatan neto sama dengan pendapatan kotor. Bila diisi, cara hitungnya sama dengan K-11 sampai K-13.
Input: L2.E4.DISKON_PCT, L2.E4.KLAIM_PCT, L2.E4.RETUR_PCT (kosong).

**K-113 Pendapatan neto TBS dan porsi internal.** Per kanal = kotor − potongan − klaim − retur. Porsi penjualan internal kanal `PKS sendiri` = 1 (rumus lapis khusus, bukan isian); kanal pihak ketiga 0. Dasar piutang dan dasar PPN keluaran per kanal E4 = pendapatan neto kanal × (1 − porsi internal), jadi kanal PKS sendiri berdasar nol. Pendapatan neto per kanal **sebelum** eliminasi tetap dipakai sebagai dasar komisi lapis umum (K-41) dan dasar penjualan internal (K-142).
Input: L2.E4.PORSI_INTERNAL (diisi lapis khusus untuk kanal PKS sendiri; jangan mengisi).

**K-114 Penjualan pokok culling.** Rumus engine: pokok di-culling × bobot rata-rata × porsi dijual × harga jual afkir × (1 + skenario harga), tunai dan kena PPN penuh. Di masukan ini persen culling, porsi, harga, dan bobot kosong, jadi nol.
Input: L2.E4.CULL_PCT, L2.E4.PORSI_AFKIR_JUAL, L2.E4.HARGA_AFKIR (kosong).

**K-115 Beban penjualan khusus kebun.** Nominal per kanal; kosong (nol). Bila diisi: beban penjualan, dasar PPN masukan, dan utang lain-lain, tetapi tidak akrual.
Input: L2.E4.BEBAN_JUAL_LAIN (kosong).

**K-117 Blok E4 yang tidak hidup.** Netral karena isiannya kosong:
- pengukuran nilai wajar aset biologis (K-135a);
- kemitraan plasma kebun (K-135b; TBS plasma dibeli PKS sebagai bahan, K-25, bukan lewat blok ini);
- culling dan panen pokok (K-119), pertambahan bobot, dosis sekali per pokok masuk;
- harga bahan USD; penanda pakan (hanya rasio konversi pakan, memo).

Input: L2.E4.PORSI_PANEN, L2.E4.BOBOT_MASUK, L2.E4.ADG, L2.E4.DOSIS_MASUK, L2.E4.TANDA_PAKAN, L2.E4.HARGA_WAJAR, L2.E4.BIAYA_JUAL_NW, L2.E4.PORSI_NW, L2.E4.TARIF_PLASMA, L2.E4.HARI_BAYAR_PLASMA, L2.E4.BAURAN_PANEN (semuanya kosong).
Saldo awal (nol, hanya memo): L2.E4.BOBOT, L2.E4.KG_HIDUP, L2.E4.HASIL_KG_KUM, L2.E4.ADJ_NW, L2.E4.UTANG_PLASMA.

---

## C. Proses PKS (E3) dan populasi kebun (E4)

### C.1 Engine PKS (E3): tahap, rendemen, dan rencana produksi

Ada tiga tahap berurutan dari hulu ke hilir: `sterilisasi dan perontokan`, `pengepresan dan pemisahan inti`, `klarifikasi dan pemurnian minyak`.

**K-20 Jam tersedia (shift dasar).** Jam tersedia per tahap = hari kerja (K-05) × shift per hari × jam efektif per shift × jumlah lini × (1 − persen henti tahap itu).
Kapasitas kg per jam per lini, orang per lini, dan jumlah pekerja harian PKS hanya dipakai pembanding kapasitas dan cek kebutuhan operator (memo).
Input: L3.PRD09.LINI_TAHAP (mengisi L2.E3.LINI), L3.PRD09.SHIFT_TAHAP (mengisi L2.E3.SHIFT), L3.PRD09.JAM_SHIFT_TAHAP (mengisi L2.E3.JAM_SHIFT), L3.PRD09.HENTI_TAHAP (mengisi L2.E3.HENTI_PCT), L3.PRD09.KAP_JAM_TAHAP (mengisi L2.E3.KAP_JAM), L3.PRD09.ORANG_LINI (mengisi L2.E3.ORANG_PER_LINI), L2.E3.HC_HARIAN. Jangan mengisi keenam baris L2 yang diisi lapis khusus.

**K-21 Rendemen dan alur massa.** Rendemen tahap = kg keluar bagus ÷ kg masuk tahap itu. Di paket ini rendemen **dihitung** oleh lapis khusus, bukan diisi:
- Rendemen tahap = 1 − jumlah koefisien produk ikutan tahap itu (K-23a) − kehilangan minyak (oil losses) tahap itu.
- Sterilisasi dan perontokan: 1 − 0,22 (tandan kosong) − 0,10 = 0,68. Pengepresan dan pemisahan inti: 1 − 0,074 (inti) − 0,088 (cangkang) − 0,438 = 0,40. Klarifikasi dan pemurnian: 1 − 0,228 = 0,772.

Alur massa per bulan:
1. CPO melalui ketiga tahap (penanda "tidak melalui tahap" kosong).
2. Kg masuk tahap s = volume produksi CPO (K-23) ÷ hasil kali rendemen semua tahap dari s sampai tahap terakhir (termasuk s).
3. Kg keluar tahap = kg masuk × rendemen tahap. Kg keluar tahap terakhir = volume produksi.
4. **Input produksi** (TBS diolah) = kg masuk tahap pertama (sterilisasi). Rendemen minyak (OER) = volume produksi ÷ input produksi = 0,68 × 0,40 × 0,772 = 0,209984 (memo).

Input: L3.PRD09.KOEF_IKUTAN_TAHAP, L3.PRD09.LOSS_TAHAP (keduanya membentuk rendemen yang mengisi L2.E3.REND_PCT untuk CPO; jangan mengisi L2.E3.REND_PCT).

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin per tahap = kg **masuk** tahap × jam mesin per kg masuk. Jam orang per tahap = kg masuk tahap × jam orang per kg masuk. Jam mesin dan jam orang **per produk** = jumlah atas ketiga tahap. Utilisasi tahap = jam mesin ÷ jam tersedia shift dasar (K-20); bila jam tersedia nol, utilisasi nol. Utilisasi penentu = utilisasi **tertinggi** di antara ketiga tahap (di masukan ini tahap sterilisasi di ketiga bulan).
Input: L3.PRD09.JAM_MESIN_KG (mengisi L2.E3.JAM_MESIN_UNIT; jangan mengisi L2.E3.JAM_MESIN_UNIT), L2.E3.JAM_ORANG_UNIT (diisi langsung di engine).

**K-22a Shift tambahan.** Engine punya blok shift cadangan: bila jam mesin melebihi jam tersedia shift dasar, shift tambahan dibuka sebanyak kekurangan jam ÷ jam satu shift, dibulatkan ke atas, paling banyak sebanyak shift cadangan; biayanya = shift dibuka × biaya per shift × indeks upah × (1 + skenario upah), masuk upah harian lapis umum (K-52 butir 2) dan menambah kebutuhan operator (memo) tanpa mengubah utilisasi. Di masukan ini shift cadangan dan biaya shift kosong, jadi tidak ada shift dibuka dan biaya shift nol di ketiga bulan.
Input: L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR (kosong).

**K-23 Rencana barang jadi CPO.**
- Target stok akhir = volume jual CPO bulan berikut (jumlah kedua kanal, K-03) × hari stok barang jadi ÷ hari kalender **bulan itu**.
- Kg dihapus (susut tangki) = stok CPO **awal** bulan × persen susut tangki.
- Volume produksi = volume jual + target stok akhir + kg dihapus − stok awal; bila negatif dipakai nol.
- Stok akhir = stok awal + produksi − jual − dihapus.

Input: L3.PRD09.DIO_JADI_L3 (mengisi L2.E3.DIO_JADI), L3.PRD09.SUSUT_TANGKI (mengisi L2.E3.PENGHAPUSAN_PCT). Jangan mengisi kedua baris L2 itu.
Saldo awal: L2.E3.STOK_JADI_UNIT.

**K-23a Produk ikutan terbentuk dan kreditnya.** Produk ikutan terbentuk (kg) = kg masuk tahap asalnya × koefisien produk ikutan per kg masuk tahap itu:
- tandan kosong: tahap sterilisasi dan perontokan;
- inti sawit dan cangkang: tahap pengepresan dan pemisahan inti.

Nilai realisasi neto (NRV) per kg = harga jual produk ikutan × (1 + skenario harga) × (1 − persen biaya olah dan jual jenis itu). Produk ikutan dinilai pada NRV saat terbentuk: nilai masuk persediaan produk ikutan = kg terbentuk × NRV. Jumlah yang sama **mengurangi** biaya produksi CPO (kredit produk ikutan, K-34).
Input: L3.PRD09.KOEF_IKUTAN_TAHAP (mengisi L2.E3.KOEF_IKUTAN untuk CPO; jangan mengisi L2.E3.KOEF_IKUTAN), L3.PRD09.HARGA_IKUTAN_L3, L3.PRD09.BIAYA_JUAL_IKUTAN.

**K-23b Persediaan dan penjualan produk ikutan.** Per jenis:
- Target stok akhir (kg) = kg terbentuk bulan berikut (K-03) × hari stok produk ikutan ÷ hari kalender bulan itu.
- Kg terjual = stok awal + kg terbentuk − target stok akhir; bila negatif dipakai nol. Stok akhir = stok awal + terbentuk − terjual.
- Nilai rata-rata per kg = (saldo Rp awal + nilai masuk bulan itu) ÷ (stok awal + kg terbentuk); nol bila pembaginya nol.
- Beban pokok produk ikutan = kg terjual × nilai rata-rata. Saldo akhir Rp = saldo awal + nilai masuk − beban pokok produk ikutan.

Beban pokok produk ikutan masuk beban pokok penjualan (K-37). Pendapatannya (K-15) memakai harga jual penuh, bukan NRV.
Input: L3.PRD09.DIO_IKUTAN_L3 (mengisi L2.E3.DIO_IKUTAN; jangan mengisi L2.E3.DIO_IKUTAN).
Saldo awal: L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN.

### C.2 Engine kebun (E4): pokok, produksi TBS, dan kapasitas hamparan

**K-118 Penempatan blok di hamparan.** Setiap blok ditempatkan di satu hamparan, diisi sebagai **teks nama anggota hamparan** (ejaan persis seperti di `anggota.csv`): blok tanaman belum menghasilkan di `hamparan tanaman belum menghasilkan`, tiga blok tanaman menghasilkan di `hamparan tanaman menghasilkan`. Semua blok punya penempatan. Hitungan per hamparan (K-123 sampai K-123b) menjumlah blok yang ditempatkan di hamparan itu.
Input: L3.PRD09.HAMPARAN_BLOK (mengisi L2.E4.KANDANG_H; jangan mengisi L2.E4.KANDANG_H).

**K-119 Mutasi pokok.** Per blok, dalam pokok:
1. Pokok masuk (ditanam) = luas tanam bulan itu (ha) × pokok per hektare blok itu (rumus lapis khusus). Di masukan ini hanya blok tanaman belum menghasilkan di Februari: 50 ha × 136 = 6.800 pokok.
2. Pokok masuk hidup = pokok masuk × (1 − persen bibit afkir saat tanam).
3. Pokok tersedia = pokok akhir bulan lalu + pokok masuk hidup.
4. Pokok mati = pokok masuk × persen bibit afkir + pokok tersedia × persen kematian bulanan.
5. Pokok di-culling dan pokok dipanen: nol (isian kosong, K-117).
6. Pokok akhir = pokok akhir bulan lalu + pokok masuk − pokok mati − culling − panen.

Persen bibit afkir yang diisi untuk semua bulan hanya berpengaruh pada bulan ada pokok masuk.
Input: L3.PRD09.LUAS_TANAM, L3.PRD09.POKOK_HA (keduanya membentuk pokok masuk yang mengisi L2.E4.MASUK), L3.PRD09.AFKIR_BIBIT_PCT (mengisi L2.E4.MATI_TIBA_PCT), L3.PRD09.MORT_POKOK (mengisi L2.E4.MORT_PCT). Jangan mengisi L2.E4.MASUK, L2.E4.MATI_TIBA_PCT, dan L2.E4.MORT_PCT.
Saldo awal: L2.E4.POP per blok; L2.E4.MASUK_KUM dan L2.E4.KELUAR_KUM hanya untuk memo deplesi kumulatif.

**K-120 Pokok-hari.** Per blok:
- Pokok-hari terisi = [pokok akhir bulan lalu + (pokok masuk − pokok mati − culling − panen) × porsi bulan] × hari kalender bulan itu. Porsi bulan adalah satu angka per blok (0,5 untuk semua blok) yang berlaku untuk seluruh mutasi bersih bulan itu.
- Pokok-hari produktif = pokok-hari terisi × porsi tanaman menghasilkan blok itu (0 untuk blok tanaman belum menghasilkan, 1 untuk blok tanaman menghasilkan).

Input: L2.E4.PORSI_BULAN, L3.PRD09.PORSI_TM (mengisi L2.E4.PORSI_PRODUKTIF; jangan mengisi L2.E4.PORSI_PRODUKTIF).

**K-121 Umur blok.** Dihitung per blok pada akhir bulan, dengan dua keadaan:
- **Bulan tanpa pokok masuk**: umur = umur akhir bulan lalu + hari kalender.
- **Bulan dengan pokok masuk** (berapa pun jumlahnya): umur = umur tanam + hari kalender × porsi bulan. Umur pokok lama **tidak** dirata-ratakan; seluruh blok memakai angka ini.

Contoh: blok tanaman belum menghasilkan berumur 540 hari di akhir Desember, 571 di akhir Januari, 365 + 28 × 0,5 = 379 di akhir Februari (bulan tanam), dan 410 di akhir Maret. Umur dipakai sisa umur ekonomis (K-135). Bobot per pokok tidak dipakai (bobot masuk dan pertambahan bobot kosong, jadi nol).
Input: L3.PRD09.UMUR_TANAM (mengisi L2.E4.UMUR_MASUK; jangan mengisi L2.E4.UMUR_MASUK).
Saldo awal: L2.E4.UMUR per blok.

**K-122 Produksi TBS.** Per blok:
- Janjang dipanen = pokok-hari **produktif** (K-120) × janjang per pokok per hari bulan itu × (1 + skenario volume).
- TBS dipanen (kg) = janjang × berat janjang rata-rata (kg per janjang, BJR).
- Keluaran blok (kg) = TBS dipanen + bobot pokok dipanen (nol). Angka ini basis alokasi pool 8 kebun (K-129).

Blok tanaman belum menghasilkan tidak berproduksi. Februari musim trek: janjang per pokok per hari lebih rendah.
Input: L3.PRD09.JANJANG_POKOK_HARI (mengisi L2.E4.HASIL_EKOR_HARI), L3.PRD09.BJR (mengisi L2.E4.BERAT_HASIL). Jangan mengisi kedua baris L2 itu.

**K-122a Shift tambahan kebun.** Engine kebun **tidak punya** blok shift tambahan. Kekurangan jam kerja ditutup pekerja harian per jam (K-123a, K-52).

**K-123 Kapasitas dan utilisasi hamparan.**
- Kapasitas pokok-hari hamparan = jumlah ancak × pokok per ancak × (hari kalender − hari hamparan tidak dipakai; kosong = 0).
- Pokok-hari terisi hamparan = jumlah pokok-hari terisi (K-120) blok yang ditempatkan di hamparan itu (K-118).
- Utilisasi rata-rata kebun = jumlah pokok-hari terisi semua hamparan ÷ jumlah kapasitas pokok-hari semua hamparan (rasio dua jumlah, bukan rata-rata utilisasi per hamparan); bila jumlah kapasitas nol, nol.

Input: L3.PRD09.JML_ANCAK (mengisi L2.E4.JML_KANDANG), L3.PRD09.POKOK_ANCAK (mengisi L2.E4.KAP_EKOR), L2.E4.HARI_KOSONG (kosong). Jangan mengisi L2.E4.JML_KANDANG dan L2.E4.KAP_EKOR.

**K-123a Jam orang dan kekurangan jam.**
- Jam orang per pokok-hari blok (rumus lapis khusus) = hari orang kerja per hektare per tahun × jam per hari orang kerja ÷ pokok per hektare blok itu ÷ 12 ÷ hari kalender bulan itu. Bila pokok per hektare kosong, nol. Yang dipakai adalah **isian** pokok per hektare, bukan pokok hidup sebenarnya.
- Jam orang blok = pokok-hari terisi blok × jam orang per pokok-hari.
- Jam orang dibutuhkan hamparan = jumlah jam orang blok di hamparan itu.
- Pemanen dan perawat tetap hamparan = jumlah ancak × orang per ancak. Jam orang tersedia hamparan = orang itu × jam kerja per orang per hari × **hari kerja** (K-05).
- Jam kurang hamparan = jam orang dibutuhkan − jam orang tersedia, **minimal nol**, per hamparan (kelebihan jam di satu hamparan tidak menutup kekurangan hamparan lain). Jam kurang dibayar dengan tarif jam harian (K-52).

Jumlah orang hamparan dan pekerja harian kebun hanya dipakai cek kebutuhan operator (memo).
Input: L3.PRD09.HK_HA_TAHUN, L3.PRD09.JAM_PER_HK (keduanya membentuk L2.E4.JAM_ORANG_EKOR_HARI; jangan mengisi L2.E4.JAM_ORANG_EKOR_HARI), L3.PRD09.PEMANEN_ANCAK (mengisi L2.E4.ORANG_PER_KANDANG; jangan mengisi), L2.E4.JAM_ORANG_HARI, L2.E4.HC_HARIAN.

**K-123b Tarif borongan per pokok-hari.** Per hamparan (rumus lapis khusus):
- Janjang rata-rata hamparan = jumlah janjang dipanen blok di hamparan itu ÷ jumlah pokok-hari **terisi** blok di hamparan itu; nol bila pembaginya nol.
- Tarif borongan per pokok-hari = borongan rawat per pokok-hari + premi per janjang × janjang rata-rata hamparan.

Hamparan tanaman belum menghasilkan hanya punya borongan rawat (4 per pokok-hari). Contoh hamparan tanaman menghasilkan Januari: 2 + 400 × (jumlah janjang ÷ jumlah pokok-hari) ≈ 11,38. Tarif ini dipakai upah borongan kebun (K-52); ia tidak diindeks di sini, indeks upah dikalikan di K-52.
Input: L3.PRD09.BORONG_RAWAT, L3.PRD09.PREMI_JANJANG (keduanya membentuk L2.E4.TARIF_UPAH_EKOR; jangan mengisi L2.E4.TARIF_UPAH_EKOR).

---

## D. Bahan dan energi

### D.1 Engine PKS (E3): TBS, jasa angkut, bahan kimia, dan energi

Bahan `m`: `TBS kebun sendiri`, `TBS plasma`, `TBS pihak ketiga` (kg), `jasa angkut TBS` (kg diangkut), `bahan kimia dan penolong PKS` (kg).

**K-24 Pemakaian bahan.** Per bahan: pemakaian rencana = input produksi (TBS diolah, K-21 butir 4) × kg bahan per kg TBS diolah bulan itu × (1 − porsi rework; kosong) × (1 + selisih pemakaian bahan itu). Jalur per kg barang jadi kosong.
- Porsi ketiga sumber TBS berjumlah 1 per bulan (Januari 0,52 / 0,25 / 0,23; Februari 0,50 / 0,25 / 0,25; Maret 0,53 / 0,25 / 0,22).
- Jasa angkut TBS per kg TBS diolah = 0,77 / 0,75 / 0,78 (TBS kebun sendiri dan plasma yang diangkut perusahaan).
- Bahan kimia 0,0003 kg per kg TBS diolah, dengan selisih pemakaian 2%. Selisih pemakaian bahan lain kosong.

Input: L3.PRD09.PORSI_BAHAN_MASUK (mengisi L2.E3.RESEP_MASUK; jangan mengisi L2.E3.RESEP_MASUK), L2.E3.SELISIH_PAKAI.

**K-25 Harga bahan PKS.** Harga bahan per kg (bersih sesudah refaksi) = (harga lokal + harga USD × kurs) ÷ (1 − persen refaksi bahan itu) × (1 + skenario bahan). Bila (1 − refaksi) nol, harga nol. Tanpa PPN, tidak diindeks. Kg pemakaian, pembelian, dan stok adalah kg bersih. Harga lokal per bahan:
- **TBS kebun sendiri (rumus lapis khusus):** harga transfer TBS (K-111) × (1 + skenario harga) × (1 − refaksi TBS kebun sendiri) ÷ (1 + skenario bahan); bila (1 + skenario bahan) nol, nol. Sesudah dibagi (1 − refaksi) dan dikali (1 + skenario bahan), **harga bahan TBS kebun sendiri tepat sama dengan biaya rata-rata per kg TBS kebun bulan itu (K-136b)**. Harga lokal antaranya = biaya per kg × 0,99.
- **TBS plasma (rumus lapis khusus):** harga TBS plasma bulan itu × (1 − potongan harga plasma); lalu dibagi (1 − refaksi plasma 3%).
- **TBS pihak ketiga (rumus lapis khusus):** harga TBS pihak ketiga bulan itu × (1 − potongan harga pihak ketiga); lalu dibagi (1 − refaksi pihak ketiga 5%).
- Jasa angkut: 120 per kg; bahan kimia: 25.000 per kg (refaksi kosong).

Input: L3.PRD09.HARGA_TBS_PLASMA, L3.PRD09.POTONGAN_PLASMA, L3.PRD09.HARGA_TBS_PIHAK3, L3.PRD09.POTONGAN_PIHAK3 (membentuk L2.E3.HARGA_LOKAL kedua TBS beli), L3.PRD09.HARGA_ANGKUT, L3.PRD09.HARGA_KIMIA_PKS (mengisi L2.E3.HARGA_LOKAL bahan masing-masing), L2.E3.REFAKSI_PCT (diisi langsung untuk ketiga TBS). Jangan mengisi L2.E3.HARGA_LOKAL. L2.E3.HARGA_USD kosong (K-09).

**K-26 Pembelian bahan PKS.** Target stok akhir = pemakaian bahan bulan berikut (K-03) × hari stok bahan ÷ hari kalender bulan itu (TBS 0,5 hari, jasa angkut 0, bahan kimia 30). Pembelian (kg) = pemakaian + target stok akhir − stok awal; bila negatif, nol. Pembelian (Rp) = pembelian kg × harga bahan (K-25). Pembelian TBS kebun sendiri (kg) adalah TBS yang diterima dari kebun (K-142).
Input: L3.PRD09.DIO_BAHAN_PKS (mengisi L2.E3.DIO_BAHAN; jangan mengisi L2.E3.DIO_BAHAN).

**K-27 Biaya bahan PKS: rata-rata tertimbang bulanan.** Harga rata-rata = (saldo Rp awal + pembelian Rp) ÷ (stok kg awal + pembelian kg); nol bila pembaginya nol. Nilai bahan dipakai = pemakaian × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian Rp. Biaya bahan CPO = jumlah atas bahan dari nilai bahan dipakai.
Saldo awal: L2.E3.STOK_UNIT, L2.E3.SALDO_BAHAN per bahan.

**K-28 Energi proses.** Biaya energi CPO = jumlah atas tahap dan jenis energi dari (kg **masuk** tahap × pemakaian energi per kg masuk × harga energi) × indeks inflasi × (1 + skenario energi). Listrik jaringan di ketiga tahap; solar hanya di sterilisasi. Energi dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool.
Input: L3.PRD09.ENERGI_KG (mengisi L2.E3.ENERGI_UNIT), L3.PRD09.HARGA_ENERGI_L3 (mengisi L2.E3.HARGA_ENERGI). Jangan mengisi kedua baris L2 itu.

### D.2 Engine kebun (E4): pupuk, herbisida, dan bibit

Bahan `m`: `pupuk` (kg), `herbisida dan pestisida` (liter).

**K-124 Pemakaian per pokok-hari.** Pemakaian per pokok-hari, per blok × bahan (rumus lapis khusus) = dosis per pokok per tahun ÷ 12 ÷ hari kalender bulan itu. Dosis sekali per pokok masuk kosong.
Input: L3.PRD09.DOSIS_TAHUN (membentuk L2.E4.KONS_EKOR_HARI; jangan mengisi L2.E4.KONS_EKOR_HARI).

**K-125 Pemakaian bahan kebun.** Per blok × bahan: pemakaian rencana = pokok-hari **terisi** (K-120) × pemakaian per pokok-hari × (1 + selisih pemakaian bahan itu; pupuk 2%, herbisida kosong). Karena pemakaian per pokok-hari dibagi hari kalender dan pokok-hari dikali hari kalender, hasilnya ≈ pokok rata-rata × dosis tahunan ÷ 12. Pemakaian per bahan = jumlah atas blok.
Input: L2.E4.SELISIH_PAKAI.

**K-126 Harga, pembelian, dan stok bahan kebun.** Per bahan:
- Harga = harga beli rupiah bulan itu × (1 + skenario bahan). Tanpa PPN, tidak diindeks.
- Target stok akhir = pemakaian bulan berikut (K-03) × hari stok bahan ÷ hari kalender bulan itu.
- Pembelian (satuan) = pemakaian + target stok akhir − stok akhir bulan lalu, minimal nol. Pembelian (Rp) = satuan × harga.

Input: L3.PRD09.HARGA_PUPUK, L3.PRD09.HARGA_HERBISIDA (mengisi L2.E4.HARGA_LOKAL bahan masing-masing), L3.PRD09.DIO_BAHAN_KEBUN (mengisi L2.E4.DIO_BAHAN). Jangan mengisi L2.E4.HARGA_LOKAL dan L2.E4.DIO_BAHAN.
Saldo awal: L2.E4.STOK_UNIT per bahan.

**K-127 Persediaan bahan kebun: rata-rata tertimbang bulanan.** Harga rata-rata = (saldo Rp akhir bulan lalu + pembelian Rp) ÷ (stok akhir bulan lalu + pembelian satuan); nol bila pembaginya nol. Nilai bahan dipakai = pemakaian × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − nilai dipakai. Biaya bahan per blok = jumlah atas bahan dari pemakaian blok itu × harga rata-rata.
Saldo awal: L2.E4.SALDO_BAHAN per bahan.

**K-128 Pembelian bibit.** Pembelian bibit per blok = pokok masuk (bruto, termasuk bibit afkir, K-119) × harga bibit per pokok. Tidak diindeks, tidak terkena skenario. Nilainya langsung menambah aset biologis (K-135), tidak lewat persediaan. Bersama pembelian pupuk dan herbisida, ia adalah pembelian kebun yang dipakai PPN masukan (K-81) dan utang usaha (K-91). Di masukan ini hanya Februari: 6.800 × 45.000.
Input: L3.PRD09.HARGA_BIBIT (mengisi L2.E4.HARGA_MASUK; jangan mengisi L2.E4.HARGA_MASUK).

---

## E. Pool biaya, aset biologis, beban pokok, dan aliran antar-engine

### E.1 Engine PKS (E3): upah langsung, overhead PKS, dan beban pokok

**K-29 Pool overhead PKS.** Sepuluh pool, **berurutan** menurut nama anggota `g` lingkup E3 (bagian P):

| No | Pool | Isi | Sifat | Basis alokasi ke produk |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama E3 | SEMI | jam orang |
| 2 | Staf PKS | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama E3 | TETAP | jam orang |
| 3 | Penyusutan PKS | (Penyusutan aset tetap + aset hak guna bertujuan PABRIK) × porsi biaya bersama E3 | TETAP | jam mesin |
| 4 | Listrik PKS | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam mesin |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 6 | Pemeliharaan mesin | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas per produk |
| 8 | Rumah tangga PKS | Dasar × indeks inflasi | TETAP | jam orang |
| 9 | Mutu dan laboratorium | Dasar × indeks inflasi | TETAP | volume produksi (kg CPO) |
| 10 | Asuransi PKS | Dasar × indeks inflasi | TETAP | jam mesin |

Kolom sifat hanya label; pemisahan variabel dan tetap mengikuti porsi variabel isian (K-30). Pool 4 sampai 10 adalah **pool tunai PKS**; jumlahnya (bagian dasar + bagian mengikuti kegiatan, K-29a) ditambah energi proses (K-28) menjadi overhead tunai PKS (K-66, K-81, K-92). Porsi biaya bersama E3 (0,35): K-141. Penyusutan PABRIK yang dikalikan porsi itu adalah **seluruh** penyusutan PABRIK register dan aset hak guna, termasuk jalan dan bangunan kebun.
Input: L2.E3.POOL_LISTRIK_DASAR, L2.E3.POOL_AIR_DASAR, L2.E3.POOL_PEML_MESIN_DASAR, L2.E3.POOL_PEML_BANG_DASAR, L2.E3.POOL_RT_PABRIK_DASAR, L2.E3.POOL_MUTU_DASAR, L2.E3.POOL_ASURANSI_PABRIK_DASAR, L2.E3.LUAS_PRODUK (semuanya diisi langsung di engine).

**K-29a Bagian pool PKS yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per jam mesin pada harga Desember 2026:
- Bagian mengikuti kegiatan = tarif × jumlah jam mesin semua produk bulan itu (K-22) × indeks inflasi; untuk pool listrik juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar dan masuk overhead tunai PKS.
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin, seluruhnya variabel dan tanpa faktor serap. Bila jumlah jam mesin nol, bagian ini tidak dibebankan ke produk.

Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap PKS.** Bagian variabel pool = nilai pool (pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap. Di masukan ini porsi variabel diisi untuk pool 1, 4, 5, 6, dan 9.
Input: L2.E3.POOL_VAR_PCT.

**K-31 Faktor serap dan beban kapasitas menganggur PKS.** Faktor serap = yang lebih kecil antara 1 dan (utilisasi penentu PKS (K-22) ÷ utilisasi kapasitas normal PKS 0,75). Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap menjadi **beban kapasitas menganggur PKS**, langsung di beban pokok bulan itu, tidak masuk biaya produk atau persediaan. Di masukan ini faktor serap di bawah 1 hanya di Februari (utilisasi sterilisasi ±0,676). Utilisasi kapasitas normal wajib tidak nol.
Input: L2.E3.KAP_NORMAL.

**K-32 Urutan alokasi overhead PKS.**
1. Kumpulkan sepuluh pool (K-29; pool 4–6 bagian dasar saja).
2. Pecah tiap pool (K-30), lalu hitung faktor serap (K-31).
3. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk terhadap jumlah basis semua produk. Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu ditambahkan ke beban kapasitas menganggur (tidak terjadi di masukan ini).
4. Tambahkan bagian mengikuti kegiatan (K-29a). Hasilnya adalah **overhead per produk**.

Dengan satu produk: overhead CPO = jumlah (variabel + tetap terserap) sepuluh pool + jumlah bagian mengikuti kegiatan. Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool.

**K-33 Upah langsung PKS.** Biaya SDM kelompok LANGSUNG seluruhnya (K-58: gaji bulanan, upah harian dan borongan **kedua** engine, THR, bonus, BPJS) × porsi biaya bersama E3 (0,35) dialokasikan ke produk menurut porsi jam orang produk (semua tahap) terhadap jumlah jam orang semua produk; dengan satu produk seluruhnya ke CPO. Upah langsung tidak terkena faktor serap. Jumlah jam orang semua produk wajib tidak nol.

**K-34 Biaya produksi dan barang dalam proses CPO.**
- Biaya produksi = biaya bahan (K-27) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32) − kredit produk ikutan (K-23a).
- Saldo barang dalam proses akhir (Rp) = biaya produksi bulan itu × hari barang dalam proses (0,5) ÷ hari kalender bulan itu. Tidak dilacak dalam kg.
- Biaya selesai = biaya produksi + saldo barang dalam proses bulan lalu − saldo barang dalam proses akhir − varians (nol, K-36).

Input: L2.E3.HARI_WIP.
Saldo awal: L2.E3.SALDO_WIP.

**K-35 Barang jadi CPO: rata-rata tertimbang bulanan.**
- Biaya rata-rata per kg = (saldo barang jadi Rp bulan lalu + biaya selesai) ÷ (stok barang jadi bulan lalu + volume produksi); nol bila pembaginya nol.
- Beban pokok CPO = volume jual kedua kanal × biaya rata-rata per kg.
- Susut tangki = kg dihapus (K-23) × biaya rata-rata per kg, dibebankan ke "Beban pokok – afkir dan kedaluwarsa".
- Saldo barang jadi akhir = saldo bulan lalu + biaya selesai − beban pokok − susut tangki.

Saldo awal: L2.E3.SALDO_JADI.

**K-36 Varians produksi PKS.** Varians = biaya produksi menurut buku besar − menurut kartu biaya, **hanya** di bulan AKTUAL; nol di bulan BP.
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR (pembanding aktual; kosong).

**K-37 Beban pokok PKS.** Beban pokok E3 = beban pokok CPO (K-35) + beban kapasitas menganggur PKS (K-31) + susut tangki (K-35) + beban pokok produk ikutan (K-23b) + varians (nol) + pos blok yang tidak hidup (nol, K-17). Beban pokok di laporan dibentuk di K-142.

### E.2 Engine kebun (E4): upah, overhead kebun, aset biologis, persediaan TBS, dan beban pokok

**K-129 Pool biaya kebun.** Sembilan pool, **berurutan** menurut nama anggota `g` lingkup E4 (bagian P). "Tujuan PABRIK" dan kelompok SDM "pabrik" lapis umum berarti operasi kebun dan PKS bersama, dibagi dengan porsi biaya bersama (K-141).

| No | Pool | Isi | Sifat | Basis alokasi ke blok |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama E4 | SEMI | jam orang blok (K-123a) |
| 2 | Staf kebun | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama E4 | TETAP | jam orang blok |
| 3 | Penyusutan kebun | (Penyusutan aset tetap + aset hak guna bertujuan PABRIK) × porsi biaya bersama E4 | TETAP | luas blok |
| 4 | Listrik dan air emplasemen | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | pokok-hari terisi blok (K-120) |
| 5 | Pemeliharaan jalan dan jembatan | Dasar × indeks inflasi | TETAP | luas blok |
| 6 | Pengendalian hama dan sanitasi | Bagian dasar: dasar × indeks inflasi | SEMI | pokok-hari terisi blok |
| 7 | Rumah tangga dan keamanan kebun | Dasar × indeks inflasi | TETAP | jam orang blok |
| 8 | Riset agronomi dan analisa daun | Dasar × indeks inflasi | TETAP | keluaran blok (kg TBS, K-122) |
| 9 | Asuransi tanaman | Dasar × indeks inflasi | TETAP | pokok-hari terisi blok |

Luas blok diisi per blok per bulan (blok tanaman belum menghasilkan 400 ha di Januari, 450 ha mulai Februari). Blok tanaman belum menghasilkan tidak punya keluaran, jadi tidak mendapat bagian pool 8. Pool 4 sampai 9 adalah **pool tunai kebun** (overhead tunai kebun, K-66, K-81, K-92). Pool 3 kebun memuat 65% **seluruh** penyusutan PABRIK, termasuk mesin PKS, boiler baru, dan aset hak guna tangki timbun.
Input: L2.E4.POOL_LISTRIK_DASAR, L2.E4.POOL_PEML_KDG_DASAR, L2.E4.POOL_SANITASI_DASAR, L2.E4.POOL_RT_FARM_DASAR, L2.E4.POOL_LAB_KESEHATAN_DASAR, L2.E4.POOL_ASURANSI_TERNAK_DASAR, L3.PRD09.LUAS_BLOK (mengisi L2.E4.LUAS_H; jangan mengisi L2.E4.LUAS_H).

**K-129a Bagian pool kebun yang mengikuti kegiatan (tarif pool).** Pool 4 dan pool 6 punya tarif per **pokok-hari** pada harga Desember 2026:
- Bagian mengikuti kegiatan = tarif × jumlah pokok-hari terisi **semua blok** bulan itu × indeks inflasi; untuk pool 4 juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan; jumlah ini yang dibayar dan masuk overhead tunai kebun.
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap, faktor serap, dan alokasi (K-130 sampai K-132).
- Bagian mengikuti kegiatan dibebankan **langsung** ke blok menurut porsi pokok-hari terisi blok terhadap jumlah pokok-hari semua blok, tanpa faktor serap.

Input: L2.E4.POOL_LISTRIK_TARIF, L2.E4.POOL_SANITASI_TARIF.

**K-130 Pemisahan variabel dan tetap kebun.** Bagian variabel pool = nilai pool (pool 4 dan 6: bagian dasar saja) × porsi variabel pool itu; sisanya tetap. Di masukan ini porsi variabel diisi untuk pool 1, 4, dan 6.
Input: L2.E4.POOL_VAR_PCT.

**K-131 Faktor serap dan beban kapasitas menganggur kebun.** Faktor serap kebun = yang lebih kecil antara 1 dan (utilisasi rata-rata kebun (K-123) ÷ utilisasi normal kebun 0,90). Bagian tetap yang tidak terserap menjadi beban kapasitas menganggur kebun di beban pokok. Faktor serap kebun terpisah dari faktor serap PKS. Di masukan ini utilisasi kebun 0,93–0,95, jadi faktor serap 1 dan beban kapasitas menganggur kebun nol.
Input: L2.E4.KAP_NORMAL.

**K-132 Alokasi pool kebun ke blok.**
1. Kumpulkan sembilan pool (K-129; pool 4 dan 6 bagian dasar saja).
2. Pecah tiap pool (K-130), lalu hitung faktor serap (K-131).
3. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke blok menurut porsi basis blok terhadap jumlah basis semua blok. Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu masuk beban kapasitas menganggur kebun.
4. Tambahkan bagian mengikuti kegiatan per blok (K-129a). Hasilnya adalah **overhead per blok**.

**K-133 Upah langsung per blok.** Biaya SDM kelompok LANGSUNG seluruhnya (K-58, termasuk upah harian dan borongan kedua engine) × porsi biaya bersama E4 (0,65) dialokasikan ke blok menurut porsi jam orang blok (K-123a) terhadap jumlah jam orang semua blok. Tidak terkena faktor serap. Jumlah jam orang semua blok wajib tidak nol.

**K-134 Biaya blok bulan itu dan kapitalisasi.** Per blok:
- Biaya blok = pupuk dan herbisida (K-127) + upah langsung (K-133) + overhead per blok (K-132). Pembelian bibit (K-128) tidak termasuk di sini.
- Biaya dikapitalisasi ke aset biologis = biaya blok × porsi kapitalisasi (blok tanaman belum menghasilkan 1; blok tanaman menghasilkan 0).
- Biaya langsung menjadi biaya TBS = biaya blok × (1 − porsi kapitalisasi); diteruskan ke persediaan TBS pada bulan itu (K-136a).

Input: L3.PRD09.PORSI_KAPITAL_BLOK (mengisi L2.E4.PORSI_KAPITAL; jangan mengisi L2.E4.PORSI_KAPITAL).

**K-135 Aset biologis (tanaman) menurut biaya akumulasi.** Per blok, berurutan:
1. Biaya tersedia = saldo biaya akumulasi akhir bulan lalu + pembelian bibit bulan itu (K-128) + biaya dikapitalisasi bulan itu (K-134).
2. Biaya per pokok = biaya tersedia ÷ (pokok akhir bulan lalu + pokok masuk bruto); nol bila pembaginya nol.
3. Beban kematian pokok = (pokok mati + pokok culling, K-119) × biaya per pokok. Langsung ke beban pokok bulan itu (K-137). Bibit afkir saat tanam termasuk pokok mati.
4. Biaya pokok dipanen = pokok dipanen × biaya per pokok (nol).
5. Sisa hari produksi = umur ekonomis blok (hari) − umur akhir bulan itu (K-121) + hari kalender bulan itu, **paling sedikit** hari kalender bulan itu.
6. Porsi amortisasi bulan itu = porsi tanaman menghasilkan (K-120) × hari kalender ÷ sisa hari produksi. Blok tanaman belum menghasilkan tidak diamortisasi.
7. Amortisasi = (biaya tersedia − beban kematian − biaya pokok dipanen) × porsi amortisasi. Amortisasi menjadi biaya TBS (K-136a); ia **bukan** penyusutan (K-101).
8. Saldo biaya akumulasi akhir = biaya tersedia − beban kematian − biaya pokok dipanen − amortisasi.

Pemisahan tanaman belum menghasilkan dan menghasilkan hanya memo: saldo × (1 − porsi tanaman menghasilkan) dan saldo × porsi tanaman menghasilkan. Neraca menyajikan jumlahnya sebagai aset biologis di aset operasi lain engine (K-95).
Input: L3.PRD09.UMUR_EKONOMIS (mengisi L2.E4.UMUR_AFKIR; jangan mengisi L2.E4.UMUR_AFKIR).
Saldo awal: L2.E4.BIO_BIAYA per blok.

**K-135a Nilai wajar (tidak hidup).** Porsi nilai wajar kosong, jadi penyesuaian nilai wajar dan keuntungan (kerugian) nilai wajar nol (K-117).

**K-135b Kemitraan plasma kebun (tidak hidup).** Tarif plasma kosong, jadi biaya kemitraan dan utang plasma nol (K-117).

**K-136 Varians biaya blok.** Nol pada bulan BP.
Input: L2.E4.COGM_KARTU, L2.E4.COGM_GL, L2.E4.PAKAI_GL, L2.E4.BIO_GL (kosong pada bulan BP).

**K-136a TBS jadi dan biaya yang masuk persediaan TBS.** Per blok:
- Biaya TBS blok = biaya langsung menjadi biaya TBS (K-134) + amortisasi (K-135 butir 7).
- TBS jadi (kg) = TBS dipanen (K-122) × bauran TBS blok (1) × (1 − susut pengolahan TBS 1%). Susut pengolahan mengurangi kg, **bukan** biaya.
- Biaya masuk persediaan = biaya TBS blok × bauran TBS (1).

TBS jadi dan biaya masuk = jumlah atas semua blok. Blok tanaman belum menghasilkan punya bauran 1 tetapi tanpa produksi dan tanpa biaya langsung.
Input: L3.PRD09.BAURAN_TBS (mengisi L2.E4.BAURAN_HASIL; jangan mengisi L2.E4.BAURAN_HASIL), L2.E4.SUSUT_PROSES.

**K-136b Persediaan TBS di kebun: stok, volume jual, dan rata-rata tertimbang bulanan.** Dalam kg:
- Stok target akhir = TBS jadi **bulan itu** × hari stok TBS (0,5) ÷ hari kalender.
- Susut persediaan (kg) = stok akhir bulan lalu × persen susut persediaan (1%).
- Volume jual = stok akhir bulan lalu + TBS jadi − stok target akhir − susut persediaan, **minimal nol**.
- Stok akhir = stok akhir bulan lalu + TBS jadi − volume jual − susut persediaan.
- **Biaya rata-rata per kg TBS** = (saldo Rp akhir bulan lalu + biaya masuk bulan itu) ÷ (stok kg akhir bulan lalu + TBS jadi bulan itu); nol bila pembaginya nol. Angka ini juga harga transfer ke PKS (K-111) dan harga bahan TBS kebun sendiri (K-25).
- Beban pokok TBS terjual = volume jual (kedua kanal) × biaya rata-rata.
- Beban susut persediaan = susut (kg) × biaya rata-rata.
- Saldo akhir Rp = saldo awal + biaya masuk − beban pokok TBS − beban susut.

Input: L3.PRD09.DIO_TBS_KEBUN (mengisi L2.E4.DIO_STOK; jangan mengisi L2.E4.DIO_STOK), L2.E4.SUSUT_PCT.
Saldo awal: L2.E4.STOK_KG, L2.E4.SALDO_HASIL.

**K-137 Beban pokok kebun.** Beban pokok E4 = beban pokok TBS terjual ke kedua kanal (K-136b, termasuk TBS yang ditransfer ke PKS sendiri) + beban kapasitas menganggur kebun (K-131) + beban kematian pokok (K-135 butir 3) + beban susut persediaan TBS (K-136b) + varians (nol). Pupuk, upah, overhead, bibit, dan amortisasi tidak muncul sendiri; pengaruhnya lewat aset biologis dan persediaan TBS. Beban pokok di laporan dibentuk di K-142.

### E.3 Aliran antar-engine dan lingkup

**K-140 Lingkup kanal.** Lapis umum memakai keempat kanal dengan urutan `kilang dan pembeli domestik`, `pembeli ekspor`, `PKS sendiri`, `pabrik kelapa sawit pihak ketiga`. Kanal-kanal ini menjadi dasar piutang, cadangan kerugian, hari piutang, porsi kena PPN, komisi lapis umum, pengiriman, listing, dan uang muka pelanggan lapis umum.
- E3 hanya mendaftar dan mengisi dua kanal pertama; E4 hanya mendaftar dan mengisi dua kanal terakhir.
- Angka per kanal yang dibaca lapis umum (pendapatan neto, dasar piutang, dasar PPN, kg terjual untuk pengiriman) = angka E3 kanal itu + angka E4 kanal itu (yang tidak didaftar engine dihitung nol).
- "Unit terjual" untuk pengiriman: kg CPO terjual (E3) atau kg TBS terjual (E4).

**K-141 Biaya bersama lapis umum.** Biaya berikut dibagi ke kedua engine dengan porsi biaya bersama E4 dan E3 (masukan: 0,65 dan 0,35; jumlahnya harus 1):
- biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58);
- penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64).

Bagian masing-masing engine:
- E4: LANGSUNG ke upah langsung per blok (K-133); TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK ke pool 1, 2, dan 3 kebun (K-129).
- E3: LANGSUNG ke upah langsung CPO (K-33); TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK ke pool 1, 2, dan 3 PKS (K-29).

Biaya SDM LANGSUNG memuat upah harian dan borongan dari **kedua** engine (K-52), jadi 35% upah borongan kebun ikut dipikul PKS dan 65% upah harian PKS ikut dipikul kebun. Bila jumlah kedua porsi bukan 1, sebagian biaya hilang dari laba rugi atau terhitung dua kali, dan cek porsi biaya bersama (memo) tidak nol.
Input: L3.PRD09.PORSI_BERSAMA_E4 (mengisi L2.E4.PORSI_BERSAMA), L3.PRD09.PORSI_BERSAMA_E3 (mengisi L2.E3.PORSI_BERSAMA). Jangan mengisi kedua baris L2 itu.

**K-142 Penjualan internal TBS dan eliminasi.**
- Penjualan internal = jumlah atas kanal dari (pendapatan neto kanal E4 × porsi internal kanal itu) + jumlah yang sama untuk E3. Di masukan ini hanya kanal `PKS sendiri` E4 berporsi 1; porsi E3 kosong. Jadi penjualan internal = kg TBS ke PKS sendiri × biaya rata-rata per kg TBS (K-111, K-136b).
- Di sisi PKS, TBS yang sama dicatat sebagai pembelian bahan TBS kebun sendiri (K-26) pada harga bahan yang sama dengan biaya per kg TBS (K-25). Karena kg-nya sama (K-110) dan harganya sama, pembelian itu sama dengan penjualan internal (cek transfer kg dan Rp, memo, nol). Kuantitas ini tidak ditautkan registry: kesamaannya bergantung pada porsi kanal isian.

Eliminasi di lapis umum (sekali):
- Pendapatan bersih = jumlah pendapatan neto semua kanal kedua engine + penjualan produk ikutan (K-15) + penjualan pokok culling (nol) − penjualan internal.
- Beban pokok = beban pokok E3 (K-37) + beban pokok E4 (K-137) − penjualan internal. Sesudah eliminasi, biaya TBS kebun sendiri tercermin di biaya CPO, bukan di beban pokok TBS kebun.
- Dasar piutang dan dasar PPN keluaran setiap kanal sudah dikalikan (1 − porsi internal) di engine pemiliknya (K-14, K-113).
- Pembelian bersih untuk PPN masukan dan utang usaha bahan = pembelian bahan PKS (termasuk TBS kebun sendiri) + pembelian pupuk dan herbisida + pembelian bibit − penjualan internal (K-81, K-91). Bila pembelian TBS kebun sendiri tidak sama dengan penjualan internal, selisihnya ikut menjadi pembelian bersih.

Komisi lapis umum (K-41) memakai pendapatan neto kanal **sebelum** eliminasi.

**K-143 Penjumlahan ekspor kedua engine ke lapis umum.** Setiap angka yang dibaca lapis umum dari engine adalah jumlah angka E3 dan E4:

| Angka di lapis umum | E3 (PKS) | E4 (kebun) |
|---|---|---|
| Pendapatan neto per kanal | K-14 (+ pendapatan progres, nol) | K-113 |
| Pendapatan sampingan tunai | penjualan produk ikutan (K-15) | penjualan pokok culling (nol) |
| Penjualan internal (K-142) | nol | kanal `PKS sendiri` |
| Beban pokok | K-37 | K-137 |
| Beban penjualan engine (K-44) | beban olah dan jual produk ikutan (+ beban penjualan khusus, nol) | beban penjualan khusus (nol) |
| Overhead tunai (K-66, K-81, K-92) | pool 4–10 termasuk bagian mengikuti kegiatan + energi proses | pool 4–9 termasuk bagian mengikuti kegiatan |
| Pembelian (K-81, K-91) | pembelian bahan Rp (termasuk TBS kebun sendiri) | pembelian pupuk dan herbisida Rp + pembelian bibit |
| Persediaan (K-94) | bahan + barang dalam proses + CPO + produk ikutan | pupuk dan herbisida + TBS |
| Aset operasi lain (K-95) | aset kontrak (nol) | aset biologis (biaya akumulasi + penyesuaian nilai wajar, nol) |
| Liabilitas operasi lain (K-96) | nol (provisi, utang royalti, liabilitas kontrak, utang cukai, jaminan kemasan) | utang plasma (nol) |
| Upah harian kelompok LANGSUNG (K-52) | upah harian dan borongan PKS + biaya shift (nol) | upah harian jam kurang + upah borongan kebun |
| Biaya bersama yang dipikul (memo) | 35% dari LANGSUNG + TIDAK_LANGSUNG + STAF_PABRIK + penyusutan PABRIK | 65% dari jumlah yang sama |
| Laba (rugi) lain engine (K-100) | jaminan kemasan hangus (nol) | keuntungan nilai wajar (nol) |
| Kebutuhan operator dan pekerja harian (memo) | operator per tahap; pekerja harian PKS | orang per hamparan; pekerja harian kebun |

Pos ekspor lain (aset tetap engine, belanja dan penyusutan aset engine, beban keuangan engine, investasi, pendapatan investasi, PPh final, koreksi fiskal, kas dibatasi, bunga dikapitalisasi, pelepasan aset engine) nol di kedua engine. Khususnya, amortisasi tanaman menghasilkan (K-135) **tidak** diekspor sebagai penyusutan engine.

---

## F. Beban penjualan

**K-40† Pengiriman.** "Unit terjual" per kanal (K-140) dikalikan ongkos kirim per unit kanal itu:
- kanal E3: kg CPO terjual (sebelum retur);
- kanal E4: kg TBS terjual, termasuk kanal `PKS sendiri` (ongkos kirim kanal itu kosong, jadi nol).

Di masukan ini ongkos kirim diisi untuk kanal domestik, ekspor, dan pabrik pihak ketiga. Tidak diindeks. Pengiriman kena PPN masukan dan masuk utang lain-lain, tetapi tidak masuk akrual.
Input: L1.8.KIRIM_UNIT.

**K-41† Komisi.** Pendapatan neto kanal sebelum eliminasi internal (K-14, K-113, K-142) × persen komisi kanal itu. Di masukan ini hanya kanal ekspor (0,5%). Komisi dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain. Kosong di masukan ini.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Beban penjualan terdiri atas:
- pengiriman (K-40), komisi (K-41), promosi, dan listing;
- biaya SDM kelompok JUAL dan penyusutan aset tetap dan aset hak guna bertujuan JUAL (truk tangki CPO, sampai dilepas);
- beban kerugian piutang (K-90);
- beban penjualan engine (K-143): beban olah dan jual produk ikutan PKS (K-15) dan beban penjualan khusus kedua engine (nol).

Beban penjualan engine seluruhnya masuk dasar PPN masukan dan utang lain-lain. Tidak ada biaya retur.

---

## G. Beban umum dan administrasi

**K-45 Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92). Di masukan ini hanya sewa kantor, ATK, dan jasa profesional yang diisi.
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (kosong). Alokasi ini dibayar tunai di bulan yang sama dan tidak kena PPN.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok:
- LANGSUNG: pemanen dan perawat kebun serta operator PKS bulanan, dipikul kedua engine (K-141);
- TIDAK_LANGSUNG: mandor, krani, dan pengawas operasi, dipikul kedua engine;
- STAF_PABRIK: staf kebun dan PKS, dipikul kedua engine;
- JUAL;
- UMUM.

Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-09). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG, dari kedua engine:
1. Upah harian dan borongan **PKS** = (jam orang di tahap berbasis JAM (K-22) × tarif jam harian + jumlah atas tahap berbasis BORONG dari kg **keluar** tahap × tarif borongan tahap itu, ditambah selisih tarif borongan per produk bila diisi) × indeks upah × (1 + skenario upah). Tahap berbasis BULANAN tidak menimbulkan upah harian. Di masukan ini: sterilisasi BULANAN, pengepresan JAM, klarifikasi BORONG (25 per kg keluar; kg keluar klarifikasi = volume produksi CPO).
2. Upah harian dan borongan **kebun** = (jumlah jam kurang semua hamparan (K-123a) × tarif jam harian + jumlah atas hamparan dari pokok-hari terisi hamparan × tarif borongan per pokok-hari hamparan itu (K-123b)) × indeks upah × (1 + skenario upah).
3. Upah harian kelompok LANGSUNG di lapis umum = butir 1 + biaya shift tambahan PKS (nol, K-22a) + butir 2.

Upah ini masuk biaya SDM LANGSUNG, lalu dibagi ke kedua engine (K-141).
Input: L1.9.TARIF_JAM_HARIAN, L2.E3.BASIS_UPAH (diisi sebagai atribut anggota tahap, bagian P), L2.E3.TARIF_BORONG (diisi langsung untuk tahap klarifikasi). Tarif borongan kebun: K-123b.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran. Di masukan ini THR dibayar Maret.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus (Desember; tidak ada pembayaran dalam horizon).
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian dan borongan kedua engine tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian kelompok itu (K-52 butir 3; hanya LANGSUNG) bulan itu) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (K-52 butir 3, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tiga kelompok pertama dibagi ke kedua engine menurut porsi biaya bersama (K-141). Tujuannya:
- LANGSUNG: bagian kebun ke upah langsung per blok (K-133); bagian PKS ke upah langsung CPO (K-33);
- TIDAK_LANGSUNG: ke pool 1 kebun dan pool 1 PKS;
- STAF_PABRIK: ke pool 2 kebun dan pool 2 PKS;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini boiler dan turbin baru: belanja Januari dan Februari, siap pakai Februari.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (mesin dan instalasi PKS, jalan jembatan dan bangunan kebun, boiler dan turbin baru): dibagi ke pool 3 kebun (65%) dan pool 3 PKS (35%) menurut porsi biaya bersama (K-141). Bagian kebun lalu ke biaya blok (dikapitalisasi untuk blok tanaman belum menghasilkan, menjadi biaya TBS untuk blok tanaman menghasilkan); bagian PKS ke biaya CPO (sebagian melekat di barang dalam proses dan barang jadi) atau beban kapasitas menganggur;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Tanaman (aset biologis, K-135) bukan bagian register ini; amortisasinya bukan penyusutan.
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini truk tangki CPO dilepas Maret.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64 Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini. Di masukan ini tangki timbun sewaan (tujuan PABRIK) mulai Februari.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (kosong di sini). Cicilan berhenti saat saldo pembuka habis.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai engine) bulan itu × hari akrual ÷ hari kalender.

**Overhead tunai engine** terdiri atas:
- PKS: pool 4 sampai 10, bagian dasar dan bagian mengikuti kegiatan (K-29, K-29a), ditambah energi proses (K-28);
- kebun: pool 4 sampai 9, bagian dasar dan bagian mengikuti kegiatan (K-129, K-129a).

Yang **tidak** masuk dasar akrual: pembelian bahan, TBS, pupuk, herbisida, dan bibit; beban olah dan jual produk ikutan; pengiriman, promosi, dan listing; upah. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68† Derivatif dan kas dibatasi.** Tidak dipakai di skenario dasar. Kedua engine tidak punya kas dibatasi.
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

**K-80† PPN keluaran.** Terutang pada bulan penyerahan. Dasar per kanal:
- kanal E3: pendapatan neto CPO kanal itu (K-14) × (1 − porsi internal, kosong) + selisih dasar PPN harga jual eceran (nol, K-17);
- kanal E4: pendapatan neto TBS kanal itu (K-113) × (1 − porsi internal). Kanal `PKS sendiri` berdasar nol.

PPN keluaran = (jumlah atas kanal dari (dasar × porsi kena PPN kanal itu) + penjualan produk ikutan PKS (K-15, seluruhnya kena PPN) + penjualan pokok culling (nol)) × tarif PPN. Di masukan ini porsi kena PPN: domestik 1, ekspor 0, pabrik pihak ketiga 1, PKS sendiri kosong. Hasil pelepasan aset tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar terdiri atas:
- pembelian engine bersih: pembelian bahan PKS (K-26, termasuk TBS kebun sendiri) + pembelian pupuk dan herbisida (K-126) + pembelian bibit (K-128) − penjualan internal (K-142);
- dasar pembelian non-bahan;
- belanja modal register aset (K-61);
- dasar PPN masukan engine tanpa utang (nol di kedua engine).

Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai engine (K-66) + pengiriman (K-40) + promosi + listing + beban penjualan engine (K-44, beban olah dan jual produk ikutan). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (0,6). Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah harian dan borongan, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan, amortisasi tanaman, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldo Februari negatif (lebih bayar). Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi. Kosong di masukan ini.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-09 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = dasar tagihan kanal itu bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Dasar tagihan per kanal = pendapatan neto kanal × (1 − porsi internal) (K-14, K-113); kanal `PKS sendiri` tidak berpiutang. Penjualan produk ikutan dan pokok culling tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan; boleh negatif). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = pembelian engine bersih (K-81: pembelian bahan PKS + pembelian pupuk, herbisida, dan bibit − penjualan internal) bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81, termasuk beban olah dan jual produk ikutan) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model. Di masukan ini keduanya kosong.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan PKS (K-27) + barang dalam proses (K-34) + barang jadi CPO (K-35) + produk ikutan (K-23b) + pita dan cukai melekat (nol) − cadangan penurunan nilai (nol) + saldo pupuk dan herbisida (K-127) + persediaan TBS di kebun (K-136b).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-09; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Aset modal kerja = piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol).

**Aset operasi lain engine** (K-143): aset biologis kebun = jumlah saldo biaya akumulasi semua blok (K-135) + penyesuaian nilai wajar (nol); aset kontrak PKS (nol). Karena aset biologis berada di modal kerja, pembelian bibit dan biaya yang dikapitalisasi ke blok tanaman belum menghasilkan keluar sebagai kas di arus kas **operasi** (K-103).

**PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Liabilitas modal kerja = utang usaha bahan (K-91) + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi umum + liabilitas operasi lain engine (utang plasma kebun dan pos PKS, semuanya nol).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-142: jumlah pendapatan neto kedua engine + penjualan produk ikutan − penjualan internal)
- − Beban pokok penjualan (K-142: beban pokok PKS + beban pokok kebun − penjualan internal)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset (K-63) + input lain-lain − beban provisi umum + keuntungan (kerugian) nilai wajar aset biologis (nol) + jaminan kemasan hangus (nol)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa + beban keuangan engine (nol) − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + penyusutan aset engine (nol). Jumlah ini adalah **seluruh** penyusutan register yang terjadi bulan itu, termasuk bagian yang dikapitalisasi ke blok tanaman belum menghasilkan dan bagian yang melekat di persediaan. Amortisasi tanaman menghasilkan (K-135) dan amortisasi biaya dibayar di muka **bukan** bagian penyusutan total. EBITDA = laba usaha + penyusutan total.

**K-102† Neraca.**
- Jumlah aset terdiri atas:
  - kas dan aset modal kerja (K-95, termasuk aset biologis);
  - nilai buku aset tetap register, aset dalam penyelesaian, dan aset hak guna;
  - aset tetap engine (nol);
  - saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset);
  - kas dibatasi dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, aset biologis, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu pos-pos berikut berada di arus kas operasi: bunga pinjaman, bunga sewa, dan pajak; PPN atas pembelian, termasuk PPN atas belanja modal; pembelian bibit dan biaya yang dikapitalisasi ke tanaman belum menghasilkan; pembayaran biaya dibayar di muka.
- **Investasi** = hasil pelepasan aset tetap register − belanja modal register (tanpa PPN).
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

## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E4.POP | Pokok hidup akhir bulan per blok (K-119) = awal + ditanam (bruto) − mati (termasuk bibit afkir) − culling − panen; **tidak** dikali porsi bulan. |
| L2.E4.EKOR_HARI | Pokok-hari terisi per blok (K-120), dengan mutasi bersih × porsi bulan 0,5; **tidak** dikali porsi tanaman menghasilkan (itu pokok-hari produktif). |
| L2.E4.UMUR | Umur blok akhir bulan dalam hari (K-121); di bulan tanam blok itu = umur tanam + hari kalender × porsi bulan, **tidak** dirata-ratakan dengan pokok lama. |
| L2.E4.HASIL_KG | Kg TBS dipanen per blok (K-122) = pokok-hari produktif × janjang per pokok per hari × BJR; **tidak** dikurangi susut pengolahan 1% (K-136a). |
| L2.E4.JAM_ORANG_H | Jam orang dibutuhkan per blok (K-123a) = pokok-hari terisi × jam orang per pokok-hari dari isian pokok per hektare; **tidak** dikurangi jam tersedia. |
| L2.E4.JAM_KURANG | Jam kurang per hamparan (K-123a), minimal nol; **tidak** saling menutup antarhamparan dan tidak dikali tarif. |
| L2.E4.SALDO_HASIL | Saldo persediaan TBS di kebun akhir bulan dalam rupiah (K-136b); **tidak** termasuk TBS kebun sendiri yang sudah diterima PKS (itu persediaan bahan PKS, K-27). |
| L2.E4.UPAH_VARIABEL | Upah harian dan borongan **kebun** (K-52 butir 2) = (jam kurang × tarif jam + pokok-hari hamparan × tarif borongan per pokok-hari) × indeks upah; **tidak** termasuk upah harian dan borongan PKS. |
| L2.E4.PAKAI_M | Pemakaian pupuk (kg) dan herbisida (liter) semua blok (K-125), termasuk selisih pemakaian; **tidak** termasuk target stok. |
| L2.E4.BELI_RP | Nilai pembelian pupuk dan herbisida (K-126), tanpa PPN; **tidak** termasuk pembelian bibit (K-128). |
| L2.E4.UTIL_RATA | Utilisasi rata-rata kebun (K-123) = jumlah pokok-hari terisi ÷ jumlah kapasitas pokok-hari hamparan; **tidak** sama dengan rata-rata utilisasi per hamparan. |
| L2.E4.UPAH_H | Upah langsung per blok (K-133) = biaya SDM LANGSUNG seluruhnya × 0,65 × porsi jam orang blok; **termasuk** upah harian dan borongan kedua engine; **tidak** termasuk bagian PKS 0,35. |
| L2.E4.OVH_H | Overhead per blok (K-132) = alokasi sembilan pool (variabel + tetap terserap) + bagian mengikuti kegiatan; **tidak** termasuk pupuk, upah langsung, dan beban kapasitas menganggur. |
| L2.E4.KAPITAL | Biaya blok yang dikapitalisasi ke aset biologis (K-134); **tidak** termasuk pembelian bibit. |
| L2.E4.KEMATIAN_RP | Beban kematian pokok per blok (K-135 butir 3) = (pokok mati + culling) × biaya per pokok; **termasuk** bibit afkir saat tanam. |
| L2.E4.AMORT | Amortisasi tanaman menghasilkan ke biaya TBS (K-135 butir 7); **tidak** termasuk penyusutan aset tetap register dan tidak masuk penyusutan total. |
| L2.E4.BIO_BIAYA | Saldo aset biologis per blok menurut biaya akumulasi (K-135 butir 8); **tidak** termasuk penyesuaian nilai wajar (nol). |
| L2.E4.HPP_KG | Biaya rata-rata per kg TBS (K-136b) = (saldo awal + biaya masuk) ÷ (stok awal + TBS jadi); sama dengan harga transfer ke PKS dan harga bahan TBS kebun sendiri; **tidak** termasuk refaksi PKS. |
| L2.E4.JUAL_P | Kg TBS terjual ke kedua kanal (K-136b), **termasuk** yang ditransfer ke PKS sendiri; **tidak** termasuk susut persediaan. |
| L2.E4.IF_HPP | Beban pokok kebun yang dikirim ke lapis umum (K-137), **sebelum** eliminasi; termasuk beban kematian dan susut TBS; **tidak** termasuk amortisasi dan biaya blok tanaman menghasilkan yang masih di persediaan TBS. |
| L2.E3.VOL_PROD | Produksi CPO (kg) (K-23) = jual + target stok + susut tangki − stok awal; **tidak** termasuk produk ikutan. |
| L2.E3.INPUT_UNIT | TBS diolah (kg masuk sterilisasi) (K-21 butir 4); **tidak** sama dengan TBS dibeli (beda karena stok TBS di PKS) dan **tidak** termasuk jasa angkut. |
| L2.E3.UTIL_PENENTU | Utilisasi tertinggi di antara tiga tahap PKS (K-22), dari jam tersedia shift dasar; **tidak** terkait utilisasi kebun. |
| L2.E3.FAKTOR_SERAP | Faktor serap overhead tetap PKS (K-31), paling besar 1; **tidak** terkait faktor serap kebun. |
| L2.E3.UPAH_VARIABEL | Upah harian dan borongan **PKS** (K-52 butir 1) = (jam orang pengepresan × tarif jam + kg keluar klarifikasi × 25) × indeks upah; **tidak** termasuk biaya shift tambahan dan upah kebun. |
| L2.E3.PAKAI_M | Pemakaian per bahan PKS (kg) (K-24) = TBS diolah × porsi bahan × (1 + selisih); **tidak** termasuk target stok. |
| L2.E3.HARGA_BAHAN | Harga per kg bersih sesudah refaksi dan skenario (K-25); untuk TBS kebun sendiri sama dengan biaya per kg TBS kebun; **tidak** termasuk PPN. |
| L2.E3.BELI_RP | Nilai pembelian bahan PKS (K-26), **termasuk** TBS kebun sendiri sebelum eliminasi; **tidak** termasuk pembelian kebun. |
| L2.E3.VOL_IKUTAN | Kg produk ikutan terbentuk per jenis (K-23a); **tidak** sama dengan kg terjual (K-23b). |
| L2.E3.PDPT_IKUTAN | Penjualan produk ikutan per jenis (K-15) = kg terjual × harga penuh; **tidak** dikurangi beban olah dan jual dan tidak dinilai pada NRV. |
| L2.E3.SALDO_IKUTAN | Saldo persediaan produk ikutan per jenis (K-23b) pada nilai rata-rata NRV; **tidak** termasuk CPO. |
| L2.E3.KREDIT_IKUTAN | Kredit produk ikutan ke biaya CPO (K-23a) = kg terbentuk × NRV, dijumlah atas jenis; **tidak** memakai kg terjual. |
| L2.E3.OVH_PRODUK | Overhead CPO (K-32) = sepuluh pool (variabel + tetap terserap) + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, energi, dan upah langsung. |
| L2.E3.BIAYA_PROD | Biaya produksi CPO (K-34) = bahan + upah langsung + energi + overhead − kredit produk ikutan; **tidak** termasuk perubahan barang dalam proses. |
| L2.E3.HPP_UNIT | Biaya rata-rata per kg CPO (K-35), sesudah perubahan barang dalam proses; **tidak** termasuk beban kapasitas menganggur dan susut tangki. |
| L2.E3.IDLE | Beban kapasitas menganggur PKS (K-31, K-32); **tidak** termasuk beban kapasitas menganggur kebun. |
| L2.E3.IF_HPP | Beban pokok PKS yang dikirim ke lapis umum (K-37) = beban pokok CPO + menganggur + susut tangki + beban pokok produk ikutan; **tidak** dikurangi eliminasi. |
| L2.IF.PDPT_INTERNAL | Penjualan internal TBS (K-142) = pendapatan neto kanal `PKS sendiri` × porsi internal 1; **tidak** termasuk TBS ke pabrik pihak ketiga. |
| L2.IF.UPAH_VARIABEL | Upah harian dan borongan yang masuk kelompok LANGSUNG (K-52 butir 3) = PKS + biaya shift (nol) + kebun; **tidak** termasuk gaji bulanan. |

### O.2 Isi akun TB laba rugi

Saldo TB akun laba rugi = jumlah arus Januari sampai bulan itu (tidak ada saldo pembuka laba rugi; horizon dalam satu tahun). Tanda mengikuti `KONTRAK.md`: debit positif, kredit negatif; akun pendapatan bersaldo kredit (negatif) bila hasilnya pendapatan, akun potongan dan klaim bersaldo debit; laba pelepasan yang rugi tampil debit. TB **tidak** memuat eliminasi penjualan internal: penjualan TBS ke PKS sendiri ada di akun penjualan dan beban pokoknya ada di akun beban pokok (K-142). Biaya gaji, penyusutan, overhead, dan energi dicatat menurut sifat; bagian yang sudah masuk biaya CPO dan biaya blok dikurangkan lagi lewat akun BIAYA_DISERAP, jadi tidak tercatat dua kali.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E3 + E4 | pendapatan kotor CPO kedua kanal (K-10) + pendapatan kotor TBS kedua kanal (K-111), **termasuk** kanal PKS sendiri |
| POTONGAN | E3 | potongan FFA (K-11); potongan kebun nol |
| KLAIM | E3 | klaim ekspor (K-12) |
| RETUR | E3 + E4 | nol |
| PDPT_SAMPINGAN | E3 (+ E4) | penjualan produk ikutan (K-15) + penjualan pokok culling (nol) |
| JUAL_KHUSUS | E3 (+ E4) | beban olah dan jual produk ikutan (K-15) + beban penjualan khusus (nol) |
| HPP | E3 + E4 | beban pokok CPO (K-35) + beban pokok TBS terjual kedua kanal (K-136b), sebelum eliminasi |
| HPP_IKUTAN | E3 | beban pokok produk ikutan (K-23b) |
| AFKIR | E3 | susut tangki CPO (K-35) |
| IDLE | E3 + E4 | beban kapasitas menganggur PKS (K-31) + kebun (nol, K-131) |
| VARIANS | E3 + E4 | nol pada bulan BP |
| BIAYA_DISERAP | E3 + E4 | pengurang beban, saldo kredit (negatif): biaya konversi PKS (K-33, K-28, K-32) + biaya konversi kebun (K-133, K-132); komponen dan yang tidak termasuk di bawah tabel |
| ENERGI | E3 | energi proses (K-28), menurut sifat |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | E3 | pool 4, 5, 6 PKS: bagian dasar + bagian mengikuti kegiatan |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | E3 | pool 7 sampai 10 PKS |
| OVH_T_LISTRIK, OVH_T_SANITASI | E4 | pool 4 dan 6 kebun (listrik dan air emplasemen; pengendalian hama dan sanitasi): bagian dasar + bagian mengikuti kegiatan |
| OVH_T_PEML_KDG, OVH_T_RT_FARM, OVH_T_LAB_KESEHATAN, OVH_T_ASURANSI_TERNAK | E4 | pool 5, 7, 8, 9 kebun (pemeliharaan jalan dan jembatan; rumah tangga dan keamanan; riset agronomi; asuransi tanaman) |
| BEBAN_DEPLESI | E4 | beban kematian pokok (K-135 butir 3) |
| SUSUT_PERS | E4 | beban susut persediaan TBS (K-136b) |
| UNTUNG_NW | E4 | nol |
| K3_*, K18_*, BEBAN_NRV | E3 | nol |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55) |
| UPAH_HARIAN | lapis umum, dari kedua engine | upah harian dan borongan PKS + kebun (K-52 butir 3) |
| IMBALAN, PROMOSI, CKPN_BEBAN, AMORT_PREPAID, JASA_MANAJEMEN | lapis umum | K-57, K-42, K-90, K-65, K-45 (jasa manajemen nol) |
| GA_SEWA_KANTOR sampai GA_LAIN_UMUM | lapis umum | 14 pos beban umum tunai (K-45) |
| KIRIM, KOMISI, LISTING | lapis umum | K-40, K-41, K-43 |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-70, K-71, K-64, K-100 |
| LABA_JUAL_ASET, LAIN_LAIN, PROVISI_BEBAN | lapis umum | K-63, K-100, K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | lapis umum | nol di masukan ini |

**Akun BIAYA_DISERAP.** Biaya konversi yang bulan itu dibebankan ke produk PKS dan ke blok kebun, dicatat **kredit (negatif)**, kumulatif sejak Januari. Nilai per bulan adalah jumlah dua sumber:
1. PKS (E3): jumlah semua produk dari upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32). Ini biaya produksi K-34 tanpa bahan dan **sebelum** dikurangi kredit produk ikutan (K-23a).
2. Kebun (E4): jumlah semua blok dari upah langsung (K-133) + overhead per blok (K-132). Ini biaya blok K-134 tanpa bahan, seluruhnya, baik yang dikapitalisasi ke aset biologis maupun yang langsung menjadi biaya hasil.

Tidak termasuk: pupuk dan herbisida (K-127) serta bahan PKS (K-27), pembelian bibit (K-128) dan amortisasi aset biologis (K-135), dan beban kapasitas menganggur kedua engine. TBS yang dikirim ke PKS sendiri adalah bahan bagi PKS; upah kebun di dalamnya tidak dihitung lagi sebagai biaya konversi PKS. Nilainya mengikuti **produksi dan pekerjaan** bulan itu, bukan penjualan. Biaya ini kembali ke laba rugi lewat HPP, HPP_IKUTAN, AFKIR, SUSUT_PERS, dan BEBAN_DEPLESI saat barang terjual, susut, atau populasi mati; yang belum kembali masih berada di aset biologis tanaman dan persediaan.

**Hubungan kontrol TB.** Jumlah semua akun neraca = nol. Jumlah semua akun laba rugi = minus laba bersih kumulatif (K-100) + saldo IDLE. IDLE adalah satu-satunya akun reklasifikasi yang masih tanpa lawan di paket ini: overhead yang tidak terserap sudah tercatat di akun gaji, penyusutan, dan overhead, tidak ikut dikurangkan lewat BIAYA_DISERAP, lalu dicatat sekali lagi di IDLE. Penjualan internal tidak menimbulkan selisih, karena penjualan dan beban pokoknya sama-sama bruto di TB (K-142).

Akun K3_HAK_BAHAN (uang muka hak ambil-atau-bayar bahan, neraca) dan K3_BEBAN_HAK_BAHAN (beban ambil-atau-bayar bahan, laba rugi) ada di daftar akun tetapi nol, karena paket ini tidak punya kontrak ambil-atau-bayar.
Input (kosong di masukan ini): L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN.
Saldo awal (nol): L2.E3.SALDO_HAK_BAHAN.

### O.3 Pos memo yang tidak memengaruhi laporan

Pos analisis berikut adalah memo, rasio, cek, atau penjumlah ulang. Pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo di PKS (E3):**
- Kapasitas kg per bulan (shift dasar dan termasuk shift tambahan), jam orang tersedia, kebutuhan operator per tahap (orang per lini × lini × (shift dasar + shift tambahan)), tahap penentu.
- Susut tak terpakai (oil losses) per tahap, kg keluar tahap, produk ikutan per tahap, nilai produk ikutan.
- Harga neto per kg, margin per kg dan persen; bagian variabel beban pokok, upah variabel per produk, dan overhead variabel per produk. Bagian variabel beban pokok membagi dengan volume produksi.
- Cek: kapasitas kg dan jam mesin, jam orang, rendemen, neraca massa per tahap dan sepanjang rantai, kredit produk ikutan, mutasi bahan, barang jadi, produk ikutan, pita, cukai, cadangan, kemasan, alokasi habis. Cek massa hanya bermakna di bulan aktual.

**Memo di kebun (E4):**
- Kapasitas pokok-hari dan utilisasi per hamparan, orang per hamparan (jumlah ancak × orang per ancak), jam orang tersedia.
- Pokok masuk dan keluar kumulatif dan deplesi kumulatif (pokok keluar kumulatif ÷ pokok masuk kumulatif), janjang dipanen, kg TBS kumulatif, bobot hidup, pertambahan kg, rasio konversi pakan.
- Aset biologis tanaman belum menghasilkan dan tanaman menghasilkan secara terpisah (K-135), aset biologis total.
- Bagian variabel beban pokok TBS, overhead variabel per blok, harga neto per kg TBS.
- Cek: kapasitas hamparan, alokasi habis, bauran, mutasi bahan dan persediaan TBS.

**Memo di lapis khusus PRD-09 (rumus analisis, tidak menggerakkan laporan):**
- Biaya bibit per pokok (bulan tanpa tanam bernilai nol), biaya tanaman belum menghasilkan per hektare, luas tanaman belum menghasilkan dan menghasilkan, saldo tanaman belum menghasilkan, saldo tanaman menghasilkan, dan amortisasi tanaman menghasilkan total.
- Beban pemeliharaan (pupuk dan herbisida semua blok), biaya pemeliharaan per hektare ((pupuk + upah langsung blok) ÷ luas), janjang rata-rata per hamparan (dipakai tarif borongan, K-123b), kg TBS per hektare tanaman menghasilkan.
- **Beban panen dan angkut** = jumlah atas hamparan dari pokok-hari × tarif borongan per pokok-hari + biaya jasa angkut TBS yang dipakai PKS. Angka ini **tidak** dikali indeks upah, jadi berbeda dari upah borongan kebun di K-52 butir 2; ia hanya ringkasan dan tidak masuk laporan.
- Persediaan TBS gabungan (TBS di tiga persediaan bahan PKS + TBS di kebun), utang TBS plasma dan pihak ketiga (sudah termasuk dalam utang usaha bahan lapis umum), rendemen minyak (OER) dan rendemen inti (KER), utilisasi PKS, biaya olah per kg dan beban olah (upah langsung + energi + overhead CPO), margin CPO, kredit inti per kg, biaya CPO per kg, biaya TBS per kg CPO, biaya TBS kebun sendiri per kg, penyusutan dan amortisasi per kg CPO, hari stok CPO, persediaan CPO dan produk ikutan, pendapatan usaha (pendapatan neto CPO + produk ikutan + TBS ke pihak ketiga).
- Cek porsi biaya bersama (= porsi E4 + porsi E3 − 1), cek transfer TBS dalam kg (kg TBS ke PKS sendiri − kg TBS kebun sendiri dibeli PKS) dan dalam rupiah (penjualan internal − pembelian TBS kebun sendiri). Ketiganya nol di masukan ini.

**Memo di lapis umum:** biaya variabel dan tetap, kontribusi, titik impas, DOL, MOS; cek biaya bersama diserap; cek kebutuhan operator (orang LANGSUNG + pekerja harian kedua engine − kebutuhan operator kedua engine; negatif bila kurang, nol bila cukup); cek penyusutan per tujuan.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai:
- PKS: susut terukur per tahap, pemakaian bahan menurut buku besar, biaya produksi menurut buku besar dan kartu biaya, stok CPO menurut sounding tangki, restan TBS menurut hitung fisik.
- Kebun: pemakaian bahan menurut buku besar, biaya blok menurut kartu biaya dan buku besar, aset biologis menurut buku besar, rasio konversi pakan aktual.

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E3.SUSUT_UKUR, L2.E3.PAKAI_GL, L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E4.PAKAI_GL, L2.E4.COGM_KARTU, L2.E4.COGM_GL, L2.E4.BIO_GL, L2.E4.FCR_AKTUAL, L3.PRD09.CPO_SOUNDING, L3.PRD09.TBS_RESTAN_FISIK.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E3` dan `E4` mengisi dimensi engine itu; isinya menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | `kilang dan pembeli domestik`, `pembeli ekspor`, `PKS sendiri`, `pabrik kelapa sawit pihak ketiga` (urutan ini) | kanal lapis umum (K-140) |
| kanal `c` | E3 | `kilang dan pembeli domestik`, `pembeli ekspor` | kanal CPO (K-10) |
| kanal `c` | E4 | `PKS sendiri`, `pabrik kelapa sawit pihak ketiga` | kanal TBS (K-110); PKS sendiri = transfer internal |
| produk `p` | E3 | `CPO` | satu-satunya produk PKS |
| tahap `s` | E3 | `sterilisasi dan perontokan`, `pengepresan dan pemisahan inti`, `klarifikasi dan pemurnian minyak` (**berurutan** hulu ke hilir); atribut basis upah `BULANAN`, `JAM`, `BORONG` | K-20 sampai K-23a, K-52 |
| ikutan `b` | E3 | `tandan kosong`, `inti sawit`, `cangkang` | K-15, K-23a, K-23b |
| bahan `m` | E3 | `TBS kebun sendiri`, `TBS plasma`, `TBS pihak ketiga`, `jasa angkut TBS`, `bahan kimia dan penolong PKS` | K-24 sampai K-27; nama TBS kebun sendiri dipakai rumus harga transfer |
| energi `j` | E3 | `listrik jaringan`, `solar` | K-28 |
| pool `g` | E3 | `SDM tidak langsung`, `staf PKS`, `penyusutan PKS`, `listrik PKS`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga PKS`, `mutu dan laboratorium`, `asuransi PKS` | sepuluh pool K-29, **berurutan** |
| blok `h` | E4 | `blok tanaman belum menghasilkan`, `blok tanaman menghasilkan muda`, `blok tanaman menghasilkan prima`, `blok tanaman menghasilkan tua` | K-118 sampai K-136a |
| hamparan `s` | E4 | `hamparan tanaman belum menghasilkan`, `hamparan tanaman menghasilkan` | K-118, K-123 sampai K-123b |
| bahan `m` | E4 | `pupuk`, `herbisida dan pestisida` | K-124 sampai K-127; nama dipakai pengisi harga lapis khusus |
| produk `p` | E4 | `TBS panen kebun` | K-136a, K-136b; nama dipakai rumus harga transfer |
| pool `g` | E4 | `SDM tidak langsung`, `staf kebun`, `penyusutan kebun`, `listrik dan air emplasemen`, `pemeliharaan jalan dan jembatan`, `pengendalian hama dan sanitasi`, `rumah tangga dan keamanan kebun`, `riset agronomi dan analisa daun`, `asuransi tanaman` | sembilan pool K-129, **berurutan** |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `mesin dan instalasi PKS`, `jalan jembatan dan bangunan kebun`, `boiler dan turbin baru` (atribut `L1.11.TUJUAN=PABRIK`), `truk tangki CPO` (`JUAL`), `peralatan kantor` (`UMUM`) | K-60 sampai K-63 |
| sewa `l` | L1 | `tangki timbun sewaan`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E3.STASIUN, L2.E3.IKUTAN, L2.E3.PRODUK, L2.E3.KANAL, L2.E3.POOL, L2.E3.BAHAN, L2.E3.JENIS_ENERGI, L2.E3.KEMASAN, L2.E4.KOHORT, L2.E4.KANDANG, L2.E4.BAHAN, L2.E4.PRODUK, L2.E4.KANAL, L2.E4.POOL (diisi lewat `anggota.csv` lingkup engine; dimensi kemasan E3 tidak punya anggota); L3.PRD09.BLOK, L3.PRD09.HAMPARAN, L3.PRD09.BAHAN_K, L3.PRD09.PRODUK_K, L3.PRD09.KANAL_K, L3.PRD09.TAHAP, L3.PRD09.IKUTAN, L3.PRD09.PRODUK_M, L3.PRD09.KANAL_M, L3.PRD09.BAHAN_M, L3.PRD09.ENERGI (catatannya diganti `anggota.csv`).

Hal yang berlaku untuk tabel di atas:
- Basis upah tahap PKS hanya ditulis sebagai atribut anggota `s` lingkup E3 (`L2.E3.BASIS_UPAH=...`), nilai teks persis `JAM`, `BORONG`, atau `BULANAN`. Huruf `s` dipakai kedua engine dengan arti berbeda (tahap di E3, hamparan di E4).
- Penempatan blok di hamparan diisi teks persis nama anggota hamparan (K-118).
- Dimensi `g` dipakai dua engine dengan nama pool berbeda; porsi variabel diisi menurut nama pool di lingkup engine masing-masing. Nama `SDM tidak langsung` ada di kedua lingkup.
- Nama anggota yang dirujuk rumus lapis khusus (`TBS kebun sendiri`, `TBS plasma`, `TBS pihak ketiga`, `jasa angkut TBS`, `bahan kimia dan penolong PKS`, `pupuk`, `herbisida dan pestisida`, `TBS panen kebun`, `PKS sendiri`, `pabrik kelapa sawit pihak ketiga`, `CPO`, `inti sawit`) wajib persis; nama lain hanya label.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini pembagi berikut bernilai nol, dan hasilnya nol:
- biaya bibit per pokok di blok dan bulan tanpa tanam (memo lapis khusus);
- kg TBS per hektare tanaman menghasilkan di blok tanaman belum menghasilkan (luas tanaman menghasilkan nol; memo);
- rasio konversi pakan blok tanaman belum menghasilkan (pertambahan kg dan hasil nol; memo);
- nilai rata-rata pita, pungutan melekat, cadangan, dan nilai neto kemasan PKS: blok kosong (K-17).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan perhitungan tangan memakainya apa adanya:
- PKS: hasil kali rendemen tahap hilir (K-21); utilisasi kapasitas normal PKS (K-31); jumlah jam orang semua produk (K-33); jumlah biaya produksi semua produk (pembagi varians per produk, K-36); volume produksi CPO (memo bagian variabel beban pokok); hari kalender (barang dalam proses, target stok).
- Kebun: utilisasi normal kebun (K-131); jumlah jam orang semua blok (K-133); jumlah biaya blok semua blok (pembagi varians per blok, K-136); hari kalender (pemakaian per pokok-hari, jam orang per pokok-hari, target stok).
- Lapis umum: hari kalender (dari `periode.csv`).

Pembagi lain dijaga di registry: harga rata-rata bahan PKS dan kebun, biaya rata-rata per kg CPO, TBS, dan produk ikutan, harga bahan bila (1 − refaksi) nol, harga transfer bila (1 + skenario harga) nol, harga lokal TBS kebun sendiri bila (1 + skenario bahan) nol, jam orang per pokok-hari bila pokok per hektare kosong, janjang rata-rata hamparan bila pokok-hari hamparan nol, biaya per pokok bila pokok awal + masuk nol, porsi amortisasi bila sisa hari nol (sisa hari paling sedikit hari kalender), utilisasi tahap bila jam tersedia nol, utilisasi kebun bila kapasitas nol, shift tambahan bila jam per shift nol, alokasi pool bila jumlah basis nol (K-32, K-132), bagian mengikuti kegiatan bila jumlah basis nol (K-29a, K-129a), dan rasio memo.
