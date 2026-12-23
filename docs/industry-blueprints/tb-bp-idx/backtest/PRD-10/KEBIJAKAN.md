# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-10 (kebun dan pabrik pengolahan hasil perkebunan: karet, tebu, kakao)

Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus PRD-10.
- **E4 (kebun):** kohort tanaman (karet belum menghasilkan dan menghasilkan, tebu tanaman pertama dan keprasan, kakao menghasilkan), biaya dikapitalisasi ke aset biologis atau menjadi biaya hasil, amortisasi sepanjang sisa umur ekonomis, hasil sadap dan panen berulang, tebang tebu, persediaan hasil kebun; hasil dijual ke pabrik sendiri pada harga pokok dan ke pembeli luar.
- **E3 (pabrik):** karet remah, gula kristal, dan biji kakao kering dari bahan kebun sendiri dan bahan petani (karet per kg kering, tebu rakyat bagi hasil, kakao basah dengan refaksi), rute tahap per produk, rendemen, produk ikutan tetes serta ampas dan blotong.
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; kebijakan ini menerangkan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03, PRD-11, PRD-06, dan OPS-78. Kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus kedua engine dan PRD-10, dengan subjudul per engine: pabrik (E3) bernomor K-10 sampai K-38, kebun (E4) bernomor K-110 sampai K-137, dan aliran antar-engine K-140 sampai K-143. Kata "kanal" di lapis umum berarti salah satu dari empat kanal paket (K-140).

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, dan persen ditulis sebagai pecahan. Satuan:
- produk olahan, produk ikutan, hasil kebun, bahan pabrik selain kemasan, pupuk, dan pestisida: **kg**;
- kemasan dan karung: satuan; energi: kWh atau satuan bahan bakar;
- populasi kebun: **pokok** untuk karet dan kakao, **hektare** untuk tebu; populasi-hari = populasi × hari;
- luas: hektare; jam untuk jam mesin dan jam orang.

Kg, populasi, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara: hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, harga bibit, dan tarif adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi pabrik (K-36), varians biaya kohort kebun (K-136), dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dasar pool tunai dan tarif pool pabrik (K-29, K-29a), harga energi proses (K-28), serta dasar pool tunai dan tarif pool kebun (K-129, K-129a).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian (kedua engine), tarif borongan dan biaya shift pabrik (kosong), dan upah borongan dan premi per populasi-hari kebun (K-123a, K-133).
- Tidak diindeks (nilai nominal bulan itu):
  - harga jual produk olahan, hasil kebun, dan produk ikutan;
  - harga bahan pabrik (termasuk harga petani, harga gula acuan, tarif jasa tebang) dan persen refaksi;
  - harga pupuk, pestisida, dan bibit;
  - ongkos kirim, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: volume jual pabrik (K-10) dan hasil berulang kebun (K-122). Kg tebu ditebang tidak ikut, dan kuantitas transfer tidak menyesuaikan sendiri (K-142);
- SKEN_HARGA: harga jual pabrik, harga produk ikutan, harga jual kebun ke pembeli luar, dan harga afkir (kosong). Harga transfer ke pabrik dinetralkan sehingga tetap = harga pokok per kg kebun (K-111);
- SKEN_BAHAN: harga bahan pabrik (K-25; untuk bahan kebun sendiri dinetralkan) dan harga pupuk dan pestisida (K-126). Harga bibit tidak ikut;
- SKEN_ENERGI: harga energi proses (K-28), pool listrik pabrik bagian dasar dan bagian bertarif (K-29, K-29a), dan pool listrik dan air kebun bagian dasar dan bagian bertarif (K-129, K-129a);
- SKEN_UPAH: dasar upah bulanan, tarif jam harian, tarif borongan dan biaya shift pabrik, dan upah harian dan borongan kebun (K-51, K-33, K-133).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD (pabrik dan kebun) dikonversi dengan kurs bulan itu; di paket ini keduanya kosong. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E3.HARGA_USD, L2.E4.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Kanal, volume, dan pendapatan

Paket ini memakai dua engine dalam satu entitas perkebunan dan pengolahan hasil perkebunan:
- **Engine pabrik (E3)**, konversi rendemen: karet remah, gula kristal, dan biji kakao kering, dengan produk ikutan tetes tebu serta ampas dan blotong. Kanal miliknya `pembeli domestik` dan `pembeli ekspor`. Nomor kebijakannya K-10 sampai K-38.
- **Engine kebun (E4)**, kohort biologis: blok karet belum menghasilkan, blok karet menghasilkan, petak tebu tanaman pertama, petak tebu keprasan, dan blok kakao menghasilkan. Hasilnya karet kering, tebu tebang, dan biji kakao basah. Kanal miliknya `pabrik pengolahan sendiri` dan `pembeli luar`. Nomor kebijakannya K-110 sampai K-137.

Sebagian besar hasil kebun diserahkan ke pabrik sendiri dengan harga sama dengan harga pokok per kg kebun, lalu dieliminasi. Aliran antar-engine (lingkup kanal, biaya bersama, harga transfer, eliminasi, urutan hitung) ada di K-140 sampai K-143. Kalimat "per kanal" di bagian engine hanya berlaku untuk kanal milik engine itu; kanal milik engine lain bernilai nol di engine ini.

**Urutan hitung yang disarankan untuk tiap bulan** (dasarnya K-141 dan K-142):
1. kuantitas pabrik: volume produksi, kg masuk tiap tahap, jam orang, dan upah harian pabrik (K-20 sampai K-23, K-33);
2. kuantitas kebun: populasi, populasi-hari, hasil, tebang, dan upah borongan kebun (K-118 sampai K-123a);
3. biaya SDM dan penyusutan lapis umum (bagian H dan I), karena upah harian kedua engine masuk biaya SDM LANGSUNG;
4. biaya kebun sampai harga pokok per kg hasil kebun (K-124 sampai K-136b);
5. harga bahan kebun sendiri di pabrik = harga pokok per kg itu, lalu biaya pabrik (K-24 sampai K-37);
6. lapis umum (bagian F sampai N).

### B.1 Engine pabrik (E3)

**K-10 Volume jual dan harga.** Pendapatan diakui pada bulan produk olahan dikirim ke pelanggan. Tidak ada pendapatan diterima di muka, kontrak menurut progres, atau konsinyasi.
- Volume jual per produk × kanal (kg) = input volume penjualan produk olahan × (1 + skenario volume).
- Harga jual = harga jual produk olahan per kg (tanpa PPN, tidak diindeks) × (1 + skenario harga).
- Pendapatan kotor = volume jual × harga jual.

Di masukan ini karet remah dan biji kakao kering dijual ke kedua kanal; gula kristal hanya ke `pembeli domestik`. Pasangan produk × kanal tanpa volume tidak menghasilkan pendapatan.
Input: L3.PRD10.VOL_JUAL_OLAHAN (mengisi L2.E3.VOL_JUAL), L3.PRD10.HARGA_OLAHAN (mengisi L2.E3.HARGA). Jangan mengisi L2.E3.VOL_JUAL dan L2.E3.HARGA.

**K-11 Potongan mutu.** Persen dari pendapatan kotor, per produk × kanal (premi atau diskon mutu, dipotong di faktur). Mengurangi pendapatan dan dasar PPN.
Input: L3.PRD10.POTONGAN_MUTU (mengisi L2.E3.DISKON_PCT; jangan mengisi L2.E3.DISKON_PCT).

**K-12 Klaim pelanggan.** Persen dari pendapatan **kotor** (bukan sesudah potongan). Mengurangi pendapatan dan dasar PPN pada bulan penjualan. Di masukan ini hanya karet remah dan biji kakao kering di `pembeli ekspor` yang punya klaim.
Input: L2.E3.KLAIM_PCT.

**K-13 Retur.** Retur = persen retur × (pendapatan kotor − potongan mutu), **tidak** dikurangi klaim. Diakui pada bulan penjualan dan mengurangi pendapatan dan dasar PPN. Barang retur dianggap rusak: **tidak** kembali ke persediaan, dan beban pokok tetap dihitung dari volume yang dikirim. Tidak ada biaya penanganan retur. Di masukan ini retur hanya ada di `pembeli domestik` (ketiga produk).
Input: L2.E3.RETUR_PCT.

**K-14 Pendapatan neto.** Per produk × kanal = kotor − potongan mutu − klaim − retur. Pendapatan neto per kanal (jumlah atas ketiga produk) adalah dasar piutang (K-90), dasar PPN keluaran (K-80), dan dasar komisi (K-41). Porsi penjualan internal kedua kanal pabrik kosong, jadi dasar tagihan dan dasar PPN = pendapatan neto.

**K-15 Penjualan produk ikutan.** Dua produk ikutan (tetes tebu, ampas dan blotong) terbentuk di proses gula (K-23a) dan dijual dari persediaannya (K-23b).
- Pendapatannya = kg produk ikutan terjual × harga jual produk ikutan × (1 + skenario harga). Disajikan sebagai bagian pendapatan bersih ("penjualan produk sampingan"), dianggap tunai (tanpa piutang), dan dikenai PPN keluaran penuh pada tarif umum (tanpa porsi kena PPN kanal).
- Beban olah dan jual produk ikutan = pendapatan produk ikutan × persen biaya jual jenis itu. Beban ini disajikan di beban penjualan (K-44), kena PPN masukan, dan masuk utang lain-lain.

Input: L3.PRD10.HARGA_IKUTAN_L3 (mengisi L2.E3.HARGA_IKUTAN), L3.PRD10.BIAYA_JUAL_IKUTAN (mengisi L2.E3.BIAYA_IKUTAN_PCT). Jangan mengisi L2.E3.HARGA_IKUTAN dan L2.E3.BIAYA_IKUTAN_PCT.

**K-16 Pendapatan pabrik yang diekspor ke lapis umum.** Pendapatan neto per kanal (K-14) dan penjualan produk ikutan (K-15). Pabrik tidak menjual ke engine lain: porsi penjualan internal pabrik kosong. Eliminasi penjualan kebun ke pabrik ada di K-142.
Input: L2.E3.PORSI_INTERNAL (kosong).

**K-17 Blok engine pabrik yang tidak dipakai bisnis ini.** Netral karena inputnya kosong:
- kontrak menurut progres, royalti dan iuran, cukai dan pita, pajak rokok, PPN berbasis harga eceran;
- cadangan penurunan nilai barang jadi, kemasan beredar dan jaminannya;
- aset tetap dan provisi yang dikelola engine;
- harga bahan dalam USD, tarif borongan per tahap dan per produk, bahan kembali ke proses (rework);
- shift cadangan dan biaya shift tambahan (K-22a);
- beban penjualan khusus engine.

Input: L2.E3.NILAI_KONTRAK, L2.E3.PCT_SELESAI, L2.E3.BEBAN_ROYALTI, L2.E3.HARI_BAYAR_ROYALTI, L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.KEMASAN, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.CAPEX_ASET_LAIN, L2.E3.DEPLESI_ASET_LAIN, L2.E3.BEBAN_PROVISI, L2.E3.AKRESI_LAIN, L2.E3.REALISASI_PROVISI, L2.E3.HARGA_USD, L2.E3.TARIF_BORONG, L2.E3.TARIF_BORONG_PRODUK, L2.E3.REWORK_PCT, L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR, L2.E3.BEBAN_JUAL_LAIN.
Saldo awal (nol): L2.E3.SALDO_ASET_LAIN, L2.E3.SALDO_PROVISI_LAIN, L2.E3.SALDO_UTANG_ROYALTI, L2.E3.SALDO_ASET_KONTRAK, L2.E3.SALDO_LIAB_KONTRAK, L2.E3.PITA_STOK_UNIT, L2.E3.PITA_SALDO, L2.E3.CUKAI_JADI_SALDO, L2.E3.UTANG_CUKAI, L2.E3.UTANG_PAJAK_ROKOK, L2.E3.CAD_NRV, L2.E3.KEM_PASAR, L2.E3.KEM_MILIK, L2.E3.SALDO_KEMASAN, L2.E3.SALDO_JAMINAN.

### B.2 Engine kebun (E4)

Istilah: "kohort" = blok atau petak tanaman yang dilacak bersama (dimensi `h`); "hamparan" = wilayah kerja kebun (dimensi `s`; di engine disebut kandang); "bahan" = pupuk serta pestisida dan herbisida (dimensi `m`). **Populasi** karet dan kakao dihitung dalam **pokok**; populasi tebu dihitung dalam **hektare** (kepadatan 1 per hektare). "Populasi-hari" = populasi × hari (di engine disebut ekor-hari). Semua hasil kebun diukur dalam kg. Populasi, populasi-hari, dan kg boleh pecahan.

**K-110 Volume jual hasil kebun.** Tidak ada input permintaan: hasil kebun yang dijual adalah pasokan di atas stok target. Volume jual per produk (kg) dihitung di K-136b.
- Volume jual per produk × kanal = volume jual produk × porsi kanal itu. Porsi kanal tiap produk harus berjumlah 1.
- Volume jual per kanal (dipakai K-40) = jumlah kg semua produk di kanal itu.

Volume ke kanal `pabrik pengolahan sendiri` adalah kuantitas transfer ke pabrik (K-142).
Input: L3.PRD10.PORSI_KANAL_KEBUN (mengisi L2.E4.PORSI_KANAL; jangan mengisi L2.E4.PORSI_KANAL).

**K-111 Harga jual dan pendapatan kotor kebun.** Pendapatan diakui pada bulan hasil dijual atau diserahkan.
- Kanal `pembeli luar`: harga jual daftar per kg per produk (tanpa PPN, tidak diindeks) diisi di lapis khusus.
- Kanal `pabrik pengolahan sendiri`: harga transfer = harga pokok rata-rata per kg produk itu **bulan itu** (K-136b) ÷ (1 + skenario harga).
- Harga jual = harga daftar × (1 + skenario harga). Untuk kanal pabrik sendiri, harga jual sesudah skenario tepat sama dengan harga pokok per kg bulan itu.
- Pendapatan kotor per produk × kanal = volume jual (K-110) × harga jual.

Input: L3.PRD10.HARGA_JUAL_LUAR (mengisi L2.E4.HARGA kanal pembeli luar). Harga transfer adalah rumus lapis khusus (tanpa isian) yang mengisi L2.E4.HARGA kanal pabrik sendiri. Jangan mengisi L2.E4.HARGA.

**K-112 Potongan, klaim, dan retur kebun.** Per produk × kanal:
- potongan = pendapatan kotor × persen potongan;
- klaim = pendapatan kotor × persen klaim;
- retur = (pendapatan kotor − potongan) × persen retur.

Ketiganya diakui pada bulan penjualan dan mengurangi pendapatan, dasar piutang, dan dasar PPN; retur tidak kembali ke persediaan. Di masukan ini hanya karet kering dan biji kakao basah di `pembeli luar` yang punya potongan; klaim dan retur kosong; kanal pabrik sendiri tanpa potongan.
Input: L2.E4.DISKON_PCT, L2.E4.KLAIM_PCT (kosong), L2.E4.RETUR_PCT (kosong).

**K-113 Pendapatan neto kebun.** Per produk × kanal = kotor − potongan − klaim − retur. Pendapatan neto per kanal = jumlah atas produk.
- Dasar tagihan (piutang) dan dasar PPN per kanal = pendapatan neto kanal × (1 − porsi penjualan internal kanal itu).
- Porsi penjualan internal kanal `pabrik pengolahan sendiri` = 1 (rumus lapis khusus, bukan isian); kanal `pembeli luar` = 0.

Jadi kanal pabrik sendiri tidak berpiutang dan tidak dikenai PPN.

**K-114 Penjualan populasi afkir.** Tidak dipakai: porsi afkir dijual dan harga afkir kosong, jadi nol. (Bila diisi: populasi di-culling × bobot akhir bulan × porsi dijual × harga per kg × (1 + skenario harga), tunai, kena PPN penuh.)
Input: L2.E4.PORSI_AFKIR_JUAL, L2.E4.HARGA_AFKIR (kosong).

**K-115 Beban penjualan khusus kebun.** Kosong (nol). Bila diisi: nominal per kanal per bulan, ke beban penjualan, dasar PPN masukan, dan utang lain-lain, tanpa akrual.
Input: L2.E4.BEBAN_JUAL_LAIN (kosong).

**K-116 Pendapatan kebun yang diekspor ke lapis umum.** Pendapatan neto per kanal (K-113), termasuk kanal pabrik sendiri, + penjualan afkir (nol). Penjualan internal kebun = pendapatan neto kanal pabrik sendiri × 1; eliminasinya di K-142.

**K-117 Blok engine kebun yang tidak dipakai bisnis ini.** Netral karena inputnya kosong:
- mati saat tanam, culling, hari hamparan kosong, bobot saat masuk, pemakaian bahan sekali per populasi masuk;
- harga bahan dalam USD, susut pengolahan hasil;
- nilai wajar aset biologis (K-135a), kemitraan plasma (K-135b), penjualan afkir (K-114);
- penanda pakan (hanya membentuk rasio konversi pakan, memo).

Input: L2.E4.MATI_TIBA_PCT, L2.E4.CULL_PCT, L2.E4.HARI_KOSONG, L2.E4.BOBOT_MASUK, L2.E4.DOSIS_MASUK, L2.E4.HARGA_USD, L2.E4.SUSUT_PROSES, L2.E4.TANDA_PAKAN, L2.E4.FCR_AKTUAL.

---

## C. Kapasitas dan proses pabrik (E3); populasi, pertumbuhan, dan hasil kebun (E4)

### C.1 Engine pabrik (E3): tahap, rute, rendemen, dan rencana produksi

**K-20 Jam tersedia (shift dasar).** Jam tersedia per tahap = hari kerja (K-05) × jumlah shift × jam olah per shift × jumlah lini × (1 − persen waktu henti tahap itu).
Input: L3.PRD10.SHIFT_TAHAP, L3.PRD10.JAM_SHIFT_TAHAP, L3.PRD10.LINI_TAHAP, L3.PRD10.HENTI_TAHAP (masing-masing mengisi L2.E3.SHIFT, L2.E3.JAM_SHIFT, L2.E3.LINI, L2.E3.HENTI_PCT; jangan mengisi keempat baris L2 itu).
Input yang hanya dipakai pembanding kapasitas dan cek jumlah orang (tidak memengaruhi laporan): L3.PRD10.KAP_JAM_TAHAP (kg masuk per jam per lini; mengisi L2.E3.KAP_JAM), L3.PRD10.ORANG_LINI (mengisi L2.E3.ORANG_PER_LINI), L2.E3.HC_HARIAN.

**K-21 Rute dan rendemen.** Tujuh tahap, dengan urutan tetap dari hulu ke hilir:
1. penggilingan dan pencucian karet;
2. pengeringan karet;
3. pengepresan dan kemas karet;
4. penggilingan tebu dan ekstraksi nira;
5. pemurnian dan kristalisasi gula;
6. fermentasi kakao;
7. pengeringan kakao.

Rute tiap produk:
- karet remah melewati tahap 1–3;
- gula kristal melewati tahap 4–5;
- biji kakao kering melewati tahap 6–7.

Tahap yang tidak dilalui ditandai "tidak melalui tahap" = YA (14 pasangan produk × tahap). Di tahap itu produk tidak masuk: kg masuk, kg keluar, jam mesin, jam orang, energi, dan produk ikutan semuanya nol, dan rendemennya dianggap 1 (tidak memengaruhi hitungan tahap lain).

Rendemen suatu tahap = kg keluar bagus ÷ kg masuk tahap itu; kg keluar tahap = kg masuk × rendemen. Kg keluar tahap terakhir rute = volume produksi (kg barang jadi, K-23). Karena itu:
- kg masuk tahap s pada rute produk = volume produksi ÷ hasil kali rendemen semua tahap rute dari s sampai tahap terakhir rute (termasuk s);
- **input produksi** = kg masuk tahap pertama rute = volume produksi ÷ hasil kali rendemen semua tahap rute.

Rendemen **tidak** dikurangi porsi produk ikutan. Selisih 1 − rendemen − jumlah porsi produk ikutan tahap itu adalah susut tak terpakai (memo). Rendemen kosong di tahap yang dilalui berarti 1 (tidak terjadi di masukan ini).
Input: L3.PRD10.REND_TAHAP (mengisi L2.E3.REND_PCT; jangan mengisi L2.E3.REND_PCT), L2.E3.TIDAK_LEWAT.

**K-22 Jam mesin, jam orang, utilisasi.**
- Jam mesin per tahap = jumlah atas produk dari kg **masuk** tahap × jam mesin per kg masuk. Jam orang per tahap dihitung dengan cara yang sama memakai jam orang per kg masuk.
- Jam mesin dan jam orang **per produk** = jumlah atas ketujuh tahap.
- Utilisasi tahap = jam mesin ÷ jam tersedia shift dasar (K-20); boleh di atas 1; tahap dengan jam tersedia nol berutilisasi nol.
- Utilisasi penentu = utilisasi tertinggi di antara ketujuh tahap.

Di masukan ini tahap penentu adalah penggilingan tebu di Januari dan Maret, dan pengeringan kakao di Februari.
Input: L3.PRD10.JAM_MESIN_KG (mengisi L2.E3.JAM_MESIN_UNIT; jangan mengisi L2.E3.JAM_MESIN_UNIT), L2.E3.JAM_ORANG_UNIT (diisi langsung).

**K-22a Shift tambahan pabrik.** Engine pabrik punya blok shift cadangan, tetapi di masukan ini shift cadangan dan biaya per shift kosong. Jadi tidak ada shift yang dibuka, biaya shift nol, dan jam tersedia termasuk shift tambahan = jam tersedia shift dasar. Bila diisi, aturan PRD-11 berlaku:
- shift dibuka = min(shift cadangan; kekurangan jam ÷ jam satu shift, dibulatkan ke atas);
- biaya shift = shift dibuka × biaya per shift × indeks upah × (1 + skenario upah), ditambahkan di upah harian lapis umum (K-52), bukan di upah harian engine (K-33).

Kebutuhan operator per tahap (orang per lini × lini × shift) hanya untuk cek jumlah orang (memo).
Input: L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR (kosong).

**K-23 Rencana barang jadi.** Per produk:
- target stok akhir barang jadi (kg) = volume jual produk itu **bulan berikut** (semua kanal, K-03) × hari stok barang jadi ÷ hari kalender **bulan itu**;
- kg dihapus (susut gudang) = stok barang jadi awal bulan × persen susut gudang;
- volume produksi = volume jual + target stok akhir + kg dihapus − stok awal, minimal nol;
- stok akhir = stok awal + produksi − jual − dihapus.

Input: L3.PRD10.DIO_JADI_L3 (mengisi L2.E3.DIO_JADI), L3.PRD10.SUSUT_GUDANG (mengisi L2.E3.PENGHAPUSAN_PCT). Jangan mengisi L2.E3.DIO_JADI dan L2.E3.PENGHAPUSAN_PCT.
Saldo awal: L2.E3.STOK_JADI_UNIT.

**K-23a Produk ikutan terbentuk dan kreditnya.** Produk ikutan terbentuk = kg **masuk** tahap asalnya × porsi produk ikutan per kg masuk tahap itu. Di masukan ini hanya gula kristal yang menghasilkan produk ikutan:
- ampas dan blotong: di penggilingan tebu dan ekstraksi nira, dan di pemurnian dan kristalisasi gula;
- tetes tebu: di pemurnian dan kristalisasi gula.

Jumlah per jenis = jumlah atas produk dan tahap.
- Nilai realisasi neto (NRV) per kg = harga jual produk ikutan × (1 + skenario harga) × (1 − persen biaya jual jenis itu).
- Produk ikutan masuk persediaannya pada NRV: nilai masuk = kg terbentuk × NRV.
- Jumlah yang sama **mengurangi** biaya produksi produk utama asalnya: kredit produk ikutan per produk = jumlah atas jenis dari (kg terbentuk asal produk itu × NRV jenis itu).

Input: L3.PRD10.KOEF_IKUTAN_TAHAP (mengisi L2.E3.KOEF_IKUTAN; jangan mengisi L2.E3.KOEF_IKUTAN).

**K-23b Persediaan dan penjualan produk ikutan.** Per jenis:
- target stok akhir (kg) = kg terbentuk **bulan berikut** (K-03) × hari stok produk ikutan ÷ hari kalender bulan itu;
- kg terjual = max(0; stok awal + kg terbentuk − target stok akhir);
- stok akhir = stok awal + terbentuk − terjual;
- nilai rata-rata per kg = (saldo Rp awal + nilai masuk bulan itu) ÷ (stok awal + kg terbentuk); nol bila pembaginya nol;
- beban pokok produk ikutan = kg terjual × nilai rata-rata; masuk beban pokok penjualan (K-37);
- saldo akhir Rp = saldo awal + nilai masuk − beban pokok produk ikutan.

Pendapatannya (K-15) memakai harga jual penuh, bukan NRV.
Input: L3.PRD10.DIO_IKUTAN_L3 (mengisi L2.E3.DIO_IKUTAN; jangan mengisi L2.E3.DIO_IKUTAN).
Saldo awal: L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN.

### C.2 Engine kebun (E4): populasi, pertumbuhan, hasil, dan kapasitas hamparan

**K-118 Kohort dan hamparan.** Tiap kohort ditempatkan di satu hamparan, diisi sebagai teks nama anggota hamparan (ejaan persis seperti di `anggota.csv`):
- blok karet belum menghasilkan dan blok karet menghasilkan di `hamparan karet`;
- kedua petak tebu di `hamparan tebu`;
- blok kakao menghasilkan di `hamparan kakao`.

Penempatan dipakai untuk tiga hitungan per hamparan: populasi-hari terisi dan utilisasi (K-123), jam orang dan jam kurang (K-123a), serta upah borongan dan premi per populasi-hari (K-123a, K-52). Semua hitungan lain per kohort.
Input: L3.PRD10.HAMPARAN_BLOK (mengisi L2.E4.KANDANG_H; jangan mengisi L2.E4.KANDANG_H).

**K-118a Populasi masuk (tanam atau sisip).** Populasi masuk kohort bulan itu = luas ditanam atau disisip bulan itu (ha) × kepadatan (populasi per ha).
- Di masukan ini: sisip 20 ha blok karet belum menghasilkan di Februari (× 500 pokok per ha) dan tanam 120 ha petak tebu tanaman pertama di Januari (× 1).
- Kohort tanpa isian luas tanam tidak punya populasi masuk.

Kepadatan juga dipakai jam orang per populasi-hari (K-123a). Luas kohort (ha) adalah basis alokasi pool 3 dan 5 (K-129) dan hanya memo untuk biaya per ha dan hasil per ha; luas tidak menghitung populasi.
Input: L3.PRD10.LUAS_TANAM, L3.PRD10.KEPADATAN (hasilnya mengisi L2.E4.MASUK; jangan mengisi L2.E4.MASUK), L3.PRD10.LUAS_BLOK (mengisi L2.E4.LUAS_H; jangan mengisi L2.E4.LUAS_H).

**K-119 Mutasi populasi.** Per kohort, berurutan:
1. Populasi tersedia = populasi akhir bulan lalu + populasi masuk.
2. Populasi mati = populasi tersedia × persen mati bulanan.
3. Populasi hidup sebelum tebang = populasi tersedia × (1 − persen mati).
4. Populasi ditebang = populasi hidup sebelum tebang × porsi petak ditebang bulan itu. Hanya petak tebu keprasan yang punya porsi tebang; kohort lain nol.
5. Populasi akhir = populasi akhir bulan lalu + populasi masuk − mati − ditebang.

Regenerasi keprasan sesudah tebang tidak dimodelkan: hektare yang ditebang keluar dari kohort.
Input: L3.PRD10.MORT_POPULASI (mengisi L2.E4.MORT_PCT), L3.PRD10.PORSI_TEBANG (mengisi L2.E4.PORSI_PANEN). Jangan mengisi L2.E4.MORT_PCT dan L2.E4.PORSI_PANEN.
Saldo awal: L2.E4.POP per kohort. L2.E4.MASUK_KUM dan L2.E4.KELUAR_KUM hanya membentuk deplesi kumulatif (memo).

**K-120 Populasi-hari.** Per kohort:
- populasi-hari terisi = [populasi akhir bulan lalu + (masuk − mati − ditebang) × porsi bulan] × hari kalender;
- porsi bulan adalah satu angka per kohort untuk seluruh mutasi bersih bulan itu. Di masukan ini porsi bulan 0,5 untuk blok karet belum menghasilkan dan petak tebu tanaman pertama, dan **kosong (nol)** untuk tiga kohort lain. Jadi mati dan tebang di kohort itu tidak mengurangi populasi-hari bulan itu.
- populasi-hari produktif = populasi-hari terisi × porsi populasi menghasilkan. Porsi itu 1 untuk blok karet menghasilkan dan blok kakao menghasilkan, dan 0 untuk tiga kohort lain.

Input: L2.E4.PORSI_BULAN, L3.PRD10.PORSI_PRODUKTIF_BLOK (mengisi L2.E4.PORSI_PRODUKTIF; jangan mengisi L2.E4.PORSI_PRODUKTIF).

**K-121 Umur dan biomassa.** Dihitung per kohort pada akhir bulan, dengan dua keadaan:
- **Bulan tanpa populasi masuk:** umur = umur akhir bulan lalu + hari kalender; bobot per populasi = bobot akhir bulan lalu + pertambahan harian × hari kalender.
- **Bulan dengan populasi masuk** (berapa pun jumlahnya): umur = umur saat tercatat + hari kalender × porsi bulan; bobot = 0 + pertambahan harian × hari kalender × porsi bulan (bobot saat masuk kosong).

Pada keadaan kedua, umur dan bobot populasi lama **tidak** dirata-ratakan: seluruh kohort memakai angka populasi masuk. Di masukan ini umur blok karet belum menghasilkan turun di Februari karena sisip; tidak berpengaruh ke uang karena kohort itu tidak diamortisasi.

Bobot hanya berarti untuk tebu: biomassa tebu (kg per ha), dengan pertambahan harian = pertambahan biomassa per ha per hari. Untuk karet dan kakao bobot nol.
- Bobot populasi = populasi akhir × bobot akhir bulan (memo).
- Kg ditebang = populasi ditebang (ha) × bobot **akhir bulan itu** (kg per ha), bukan bobot tengah bulan.

Input: L3.PRD10.UMUR_TANAM (mengisi L2.E4.UMUR_MASUK), L3.PRD10.PERTUMBUHAN_TEBU (mengisi L2.E4.ADG). Jangan mengisi L2.E4.UMUR_MASUK dan L2.E4.ADG.
Saldo awal: L2.E4.UMUR, L2.E4.BOBOT per kohort; L2.E4.KG_HIDUP dan L2.E4.HASIL_KG_KUM (memo).

**K-122 Hasil berulang dan keluaran kohort.** Per kohort:
- satuan hasil = populasi-hari produktif (K-120) × target hasil per populasi produktif per hari × (1 + skenario volume);
- hasil berulang (kg) = satuan hasil × berat per satuan hasil (kg). Di masukan ini hasil berulang ada di blok karet menghasilkan (sadap; target turun di Februari–Maret karena gugur daun) dan blok kakao menghasilkan;
- keluaran kohort (kg) = hasil berulang + kg ditebang (K-121). Keluaran ini basis alokasi pool 8 (K-129) dan dasar hasil rata-rata per hamparan (K-123a).

Input: L3.PRD10.TARGET_HASIL (mengisi L2.E4.HASIL_EKOR_HARI), L3.PRD10.BERAT_PER_HASIL (mengisi L2.E4.BERAT_HASIL). Jangan mengisi L2.E4.HASIL_EKOR_HARI dan L2.E4.BERAT_HASIL.

**K-122a Shift tambahan kebun.** Engine kebun **tidak punya** blok shift tambahan. Kekurangan jam pekerja bulanan ditutup pekerja harian per jam (K-123a, K-52), tanpa jenjang dan tanpa pembulatan.

**K-123 Kapasitas dan utilisasi hamparan.**
- Kapasitas populasi-hari hamparan = jumlah hanca atau petak kerja × populasi per hanca × (hari kalender − hari kosong; hari kosong kosong).
- Populasi-hari terisi hamparan = jumlah populasi-hari terisi semua kohort di hamparan itu.
- Utilisasi rata-rata = jumlah populasi-hari terisi semua hamparan ÷ jumlah kapasitas semua hamparan. Ini rasio dua jumlah, bukan rata-rata utilisasi per hamparan.

Jumlah ini mencampur pokok-hari karet dan kakao dengan hektare-hari tebu, sehingga tebu praktis tidak berpengaruh pada utilisasi rata-rata.
Input: L3.PRD10.JML_PLOT (mengisi L2.E4.JML_KANDANG), L3.PRD10.POPULASI_PLOT (mengisi L2.E4.KAP_EKOR). Jangan mengisi L2.E4.JML_KANDANG dan L2.E4.KAP_EKOR.

**K-123a Jam orang, jam kurang, dan tarif borongan per populasi-hari.**
1. Jam orang per populasi-hari kohort = hari kerja per ha per tahun × jam per hari kerja ÷ kepadatan ÷ 12 ÷ hari kalender bulan itu (nol bila kepadatan kosong).
2. Jam orang kohort = populasi-hari terisi × jam orang per populasi-hari. Jam orang dibutuhkan hamparan = jumlah atas kohort di hamparan itu.
3. Kebutuhan pekerja bulanan hamparan = jumlah hanca × pekerja per hanca. Jam orang tersedia = kebutuhan itu × jam kerja per orang per hari × **hari kerja** (K-05).
4. Jam kurang hamparan = jam dibutuhkan − jam tersedia, **minimal nol**, dihitung per hamparan. Kelebihan jam di satu hamparan tidak menutup kekurangan hamparan lain. Di masukan ini jam kurang hanya timbul di Februari, di hamparan karet dan hamparan kakao.
5. Hasil rata-rata per populasi-hari hamparan = jumlah keluaran kohort (K-122) di hamparan itu ÷ jumlah populasi-hari terisi kohort di hamparan itu; nol bila pembaginya nol.
6. Upah borongan dan premi per populasi-hari hamparan = borongan perawatan per populasi-hari + premi sadap, tebang, atau panen per kg × hasil rata-rata (butir 5). Tarif ini pada harga Desember 2026; indeks upah dikalikan di K-52.

Jumlah pekerja harian hanya dipakai cek kecukupan pekerja (memo).
Input: L3.PRD10.HK_HA_TAHUN, L3.PRD10.JAM_PER_HK (lewat butir 1 mengisi L2.E4.JAM_ORANG_EKOR_HARI; jangan mengisi L2.E4.JAM_ORANG_EKOR_HARI), L3.PRD10.PEKERJA_PLOT (mengisi L2.E4.ORANG_PER_KANDANG), L2.E4.JAM_ORANG_HARI, L3.PRD10.BORONG_RAWAT, L3.PRD10.PREMI_KG (lewat butir 6 mengisi L2.E4.TARIF_UPAH_EKOR; jangan mengisi L2.E4.TARIF_UPAH_EKOR dan L2.E4.ORANG_PER_KANDANG), L2.E4.HC_HARIAN.

---

## D. Bahan dan energi

### D.1 Engine pabrik (E3): bahan dan energi proses

**K-24 Pemakaian bahan pabrik.** Dua jalur, dijumlahkan per produk × bahan, lalu dikali (1 + persen selisih pemakaian bahan itu):
- **Jalur masuk:** input produksi (K-21) × kg bahan per kg input produksi. Porsinya per bulan:
  - karet remah: karet kebun sendiri + karet petani (jumlah porsinya 1), dalam kg kering;
  - gula kristal: tebu kebun sendiri + tebu rakyat (jumlah 1), ditambah jasa tebang dan angkut tebu dengan porsi yang sama dengan tebu kebun sendiri (jadi kg jasa tebang = kg tebu kebun sendiri);
  - biji kakao kering: biji kakao basah kebun sendiri + petani (jumlah 1).
- **Jalur keluar:** volume produksi (kg barang jadi, K-23) × pemakaian per kg barang jadi:
  - kemasan dan karung (satuan per kg produk), untuk ketiga produk;
  - bahan penolong olah (kg per kg), untuk karet remah dan gula kristal. Walaupun label isiannya "per kg masuk", isian ini dikalikan kg **barang jadi**, bukan kg masuk.

Selisih pemakaian: bahan penolong 2% dan kemasan 1%; bahan lain kosong. Pemakaian per bahan = jumlah atas produk.
Input: L3.PRD10.PORSI_BAHAN_MASUK (mengisi L2.E3.RESEP_MASUK), L3.PRD10.KEMASAN_KG, L3.PRD10.PENOLONG_KG (mengisi L2.E3.RESEP_KELUAR kemasan dan bahan penolong), L2.E3.SELISIH_PAKAI. Jangan mengisi L2.E3.RESEP_MASUK dan L2.E3.RESEP_KELUAR.

**K-25 Harga bahan pabrik.** Harga beli per satuan (tanpa PPN, tidak diindeks):
- karet kebun sendiri, tebu kebun sendiri, biji kakao basah kebun sendiri: harga pokok per kg hasil kebun bulan itu (K-136b), lewat harga transfer (K-142);
- karet petani: harga lump per kg basah ÷ kadar karet kering (nol bila kadar kosong);
- biji kakao basah petani: harga biji basah dari petani;
- tebu rakyat: porsi gula untuk petani × rendemen gula bulan itu × harga gula acuan bagi hasil. Rendemen gula = volume produksi gula kristal ÷ input produksi gula kristal (K-21), yaitu hasil kali rendemen kedua tahap gula;
- jasa tebang dan angkut tebu, bahan penolong olah, kemasan dan karung: tarif atau harga per satuan.

Harga bahan = harga beli ÷ (1 − refaksi bahan itu) × (1 + skenario bahan); nol bila (1 − refaksi) nol. Refaksi diisi hanya untuk karet petani (3%) dan biji kakao basah petani (2%).
- Kg pemakaian, pembelian, dan stok adalah kg **bersih** sesudah refaksi.
- Untuk bahan kebun sendiri, harga transfer sudah disesuaikan sehingga refaksi dan skenario bahan tidak mengubah harga: harga bahan = harga pokok per kg kebun.

Input: L3.PRD10.HARGA_BASAH_KARET, L3.PRD10.KKK_PCT, L3.PRD10.HARGA_BASAH_KAKAO, L3.PRD10.PORSI_PETANI, L3.PRD10.HARGA_GULA_REF, L3.PRD10.HARGA_JASA_TEBANG, L3.PRD10.HARGA_PENOLONG, L3.PRD10.HARGA_KEMASAN (langsung atau lewat rumus lapis khusus mengisi L2.E3.HARGA_LOKAL; jangan mengisi L2.E3.HARGA_LOKAL), L2.E3.REFAKSI_PCT.

**K-26 Pembelian bahan pabrik.** Per bahan:
- target stok akhir = pemakaian bahan **bulan berikut** (K-03) × hari stok bahan ÷ hari kalender bulan itu;
- pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol;
- pembelian (Rp) = pembelian satuan × harga bahan bulan itu (K-25).

Hari stok tebu kebun sendiri, kakao kebun sendiri, dan jasa tebang nol, jadi pembeliannya = pemakaiannya. Karet kebun sendiri punya hari stok 2.
Input: L3.PRD10.DIO_BAHAN_PABRIK (mengisi L2.E3.DIO_BAHAN; jangan mengisi L2.E3.DIO_BAHAN).

**K-27 Metode biaya bahan pabrik: rata-rata tertimbang bulanan.** Per bahan:
- harga rata-rata = (saldo Rp awal + pembelian Rp) ÷ (stok awal + pembelian satuan); nol bila pembaginya nol;
- pemakaian Rp = pemakaian satuan × harga rata-rata;
- saldo akhir Rp = saldo awal + pembelian − pemakaian;
- biaya bahan per produk = pemakaian produk itu × harga rata-rata bahan.

Saldo awal: L2.E3.STOK_UNIT, L2.E3.SALDO_BAHAN.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: kg **masuk** tahap × pemakaian energi per kg masuk × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas tahap dan jenis energi.
- Listrik jaringan dipakai di ketujuh tahap pada rute masing-masing produk.
- Bahan bakar dryer dan boiler dipakai di pengeringan karet, penggilingan tebu, dan pengeringan kakao.

Input: L3.PRD10.ENERGI_KG (mengisi L2.E3.ENERGI_UNIT), L3.PRD10.HARGA_ENERGI_L3 (mengisi L2.E3.HARGA_ENERGI). Jangan mengisi L2.E3.ENERGI_UNIT dan L2.E3.HARGA_ENERGI.

### D.2 Engine kebun (E4): pupuk, pestisida, dan bibit

**K-124 Pemakaian bahan per populasi-hari.** Per kohort × bahan: pemakaian per populasi-hari = dosis per populasi per tahun ÷ 12 ÷ hari kalender **bulan itu**. Untuk tebu, dosis diisi per hektare per tahun.
Input: L3.PRD10.DOSIS_TAHUN (lewat rumus ini mengisi L2.E4.KONS_EKOR_HARI; jangan mengisi L2.E4.KONS_EKOR_HARI).

**K-125 Pemakaian bahan kebun.** Per kohort × bahan:
- pemakaian standar = populasi-hari terisi (K-120) × pemakaian per populasi-hari (pemakaian sekali per populasi masuk kosong);
- pemakaian rencana = pemakaian standar × (1 + persen selisih pemakaian bahan itu). Selisih pemakaian hanya diisi untuk pupuk (2%).

Pemakaian per bahan = jumlah pemakaian rencana semua kohort.
Input: L2.E4.SELISIH_PAKAI.

**K-126 Harga, pembelian, dan stok bahan kebun.** Per bahan:
- harga bahan = harga beli × (1 + skenario bahan), tanpa PPN, tidak diindeks (harga pupuk naik di Maret);
- target stok akhir = pemakaian **bulan berikut** (K-03) × hari stok ÷ hari kalender bulan itu;
- unit dibeli = pemakaian + target stok akhir − stok awal, minimal nol;
- stok akhir = stok awal + unit dibeli − pemakaian;
- nilai pembelian = unit dibeli × harga bahan.

Karena target stok memakai pemakaian bulan berikut, hitung dahulu populasi dan populasi-hari ketiga bulan.
Input: L3.PRD10.HARGA_PUPUK, L3.PRD10.HARGA_PESTISIDA (mengisi L2.E4.HARGA_LOKAL), L3.PRD10.DIO_BAHAN_KEBUN (mengisi L2.E4.DIO_BAHAN). Jangan mengisi L2.E4.HARGA_LOKAL dan L2.E4.DIO_BAHAN.
Saldo awal: L2.E4.STOK_UNIT.

**K-127 Persediaan bahan kebun: rata-rata tertimbang bulanan.** Per bahan:
- harga rata-rata = (saldo Rp awal + nilai pembelian) ÷ (stok awal + unit dibeli); nol bila pembaginya nol;
- nilai bahan dipakai = pemakaian × harga rata-rata;
- saldo akhir Rp = saldo awal + pembelian − pemakaian;
- biaya bahan per kohort = jumlah atas bahan dari (pemakaian rencana kohort itu × harga rata-rata bahan).

Saldo awal: L2.E4.SALDO_BAHAN.

**K-128 Bibit dan bahan tanam.** Pembelian bibit per kohort = populasi masuk (K-118a) × harga bibit per populasi. Untuk tebu, harga diisi per hektare. Pembelian bibit:
- tidak diindeks dan tidak terkena skenario;
- langsung menambah aset biologis (K-135), tidak lewat persediaan;
- bersama pembelian bahan (K-126) adalah "pembelian kebun" yang dipakai PPN masukan (K-81) dan utang usaha (K-91).

Input: L3.PRD10.BIBIT_HARGA (mengisi L2.E4.HARGA_MASUK; jangan mengisi L2.E4.HARGA_MASUK).

---

## E. Pool biaya, aset biologis, beban pokok, dan aliran antar-engine

### E.1 Engine pabrik (E3): upah langsung, overhead pabrik, dan beban pokok

**K-29 Pool overhead pabrik.** Sepuluh pool (nama anggota `g` pabrik sesuai urutan), dengan sifat dan basis alokasi:

| No | Pool | Isi | Sifat | Basis alokasi ke produk |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM TIDAK_LANGSUNG (K-58) × porsi bersama pabrik | SEMI | jam orang |
| 2 | staf pabrik | Biaya SDM STAF_PABRIK × porsi bersama pabrik | TETAP | jam orang |
| 3 | penyusutan pabrik | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK × porsi bersama pabrik | TETAP | jam mesin |
| 4 | listrik pabrik | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam mesin |
| 5 | air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 6 | pemeliharaan mesin | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 7 | pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas per produk |
| 8 | rumah tangga pabrik | Dasar × indeks inflasi | TETAP | jam orang |
| 9 | mutu dan laboratorium | Dasar × indeks inflasi | TETAP | volume produksi (kg jadi) |
| 10 | asuransi pabrik | Dasar × indeks inflasi | TETAP | jam mesin |

Porsi biaya bersama pabrik = 0,38 (K-141). Jam orang dan jam mesin per produk menurut K-22, volume produksi menurut K-23.
Input: L2.E3.POOL_LISTRIK_DASAR, L2.E3.POOL_AIR_DASAR, L2.E3.POOL_PEML_MESIN_DASAR, L2.E3.POOL_PEML_BANG_DASAR, L2.E3.POOL_RT_PABRIK_DASAR, L2.E3.POOL_MUTU_DASAR, L2.E3.POOL_ASURANSI_PABRIK_DASAR, L2.E3.LUAS_PRODUK; porsi bersama: K-141.

**K-29a Bagian pool pabrik yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per **jam mesin**, pada harga Desember 2026; ketiganya diisi.
- Bagian mengikuti kegiatan = tarif × jumlah jam mesin semua produk bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap.

Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap pabrik.** Bagian variabel pool = nilai pool (pool 4–6: bagian dasar saja) × porsi variabel pool itu; sisanya tetap. Porsi variabel diisi untuk SDM tidak langsung, listrik pabrik, air dan utilitas, pemeliharaan mesin, serta mutu dan laboratorium; pool lain seluruhnya tetap.
Input: L2.E3.POOL_VAR_PCT.

**K-31 Kapasitas normal pabrik dan beban kapasitas menganggur (PSAK 202).**
- Faktor serap = min(1; utilisasi penentu (K-22) ÷ utilisasi kapasitas normal).
- Bagian tetap yang diserap produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung menjadi "Beban kapasitas menganggur" di beban pokok penjualan bulan itu.
- Bila jumlah basis suatu pool atas semua produk nol, bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (tidak terjadi di masukan ini).

Di masukan ini faktor serap di bawah 1 hanya di Februari.
Input: L2.E3.KAP_NORMAL.

**K-32 Urutan dan cara alokasi overhead pabrik.**
1. Kumpulkan sepuluh pool (K-29; pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk.
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a). Hasilnya **overhead per produk**.

Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool.

**K-33 Upah langsung pabrik.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58) × porsi biaya bersama pabrik (0,38) dialokasikan ke produk menurut porsi jam orang produk (semua tahap) terhadap jumlah jam orang semua produk. Biaya SDM LANGSUNG itu sudah memuat upah harian kedua engine (K-52). Tidak ada penelusuran per tahap, dan tidak terkena faktor serap.
**Upah harian pabrik** (pos rinci L2.E3.UPAH_VARIABEL) = jam orang di tahap berbasis JAM × tarif jam harian × indeks upah × (1 + skenario upah).
- Basis upah tahap diisi sebagai atribut anggota tahap: JAM di pengepresan dan kemas karet dan di fermentasi kakao; BULANAN di lima tahap lain. Tidak ada tahap BORONG.
- Pos ini **tidak** memuat biaya shift tambahan (nol di sini) dan **tidak** memuat upah borongan dan harian kebun (K-52).

Input: L2.E3.BASIS_UPAH (atribut anggota `s` pabrik), L1.9.TARIF_JAM_HARIAN.

**K-34 Biaya produksi dan barang dalam proses.** Per produk:
- biaya produksi bulan itu = biaya bahan (K-27) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32) − kredit produk ikutan (K-23a);
- saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari WIP produk ÷ hari kalender bulan itu. WIP tidak dilacak dalam kg;
- biaya selesai = biaya produksi + WIP awal − WIP akhir (− varians, nol pada bulan BP).

Input: L2.E3.HARI_WIP.
Saldo awal: L2.E3.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Per produk:
- biaya per kg = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal + volume produksi); nol bila pembaginya nol;
- beban pokok produk = volume jual (semua kanal) × biaya per kg;
- susut gudang = kg dihapus (K-23) × biaya per kg, ke beban pokok penjualan;
- saldo akhir = saldo awal + biaya selesai − beban pokok − susut gudang.

Saldo awal: L2.E3.SALDO_JADI.

**K-36 Varians produksi pabrik.** Pada bulan BP varians nol.
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR (kosong pada bulan BP).

**K-37 Beban pokok penjualan pabrik.** Jumlah atas produk dari:
- beban pokok produk (K-35) + susut gudang (K-35);
- \+ beban kapasitas menganggur (K-31);
- \+ beban pokok produk ikutan terjual (K-23b);
- \+ varians (nol) + pos blok yang tidak dipakai (nol, K-17).

Biaya bahan kebun sendiri di dalamnya dinilai pada harga transfer (= harga pokok kebun, K-142).

**K-38 Pos memo pabrik.** Rendemen kumulatif, bahan per kg, biaya olah per kg, kredit produk samping per kg, biaya dan margin per kg, utilisasi pabrik, hari stok, cek kapasitas per tahap, cek karet, cek gula, dan cek kakao hanya memo dan tidak memengaruhi laporan. Cek kapasitas tahap pemurnian dan kristalisasi gula negatif di ketiga bulan (kapasitas per jam terisi pada skala gula, bukan kg nira masuk); cek ini tidak menggerakkan uang.

### E.2 Engine kebun (E4): upah langsung, overhead kebun, aset biologis, dan beban pokok

**K-129 Pool biaya kebun.** Sembilan pool (nama anggota `g` kebun sesuai urutan). "Tujuan PABRIK" dan kelompok SDM pabrik di lapis umum dibagi ke kebun dengan porsi biaya bersama kebun 0,62 (K-141).

| No | Pool | Isi | Sifat | Basis alokasi ke kohort |
|---|---|---|---|---|
| 1 | SDM tidak langsung kebun | Biaya SDM TIDAK_LANGSUNG × porsi bersama kebun | SEMI | jam orang kohort (K-123a) |
| 2 | staf kebun | Biaya SDM STAF_PABRIK × porsi bersama kebun | TETAP | jam orang kohort |
| 3 | penyusutan kebun | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK × porsi bersama kebun | TETAP | luas kohort (ha) |
| 4 | listrik dan air kebun | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | populasi-hari terisi kohort |
| 5 | pemeliharaan jalan dan saluran | Dasar × indeks inflasi | TETAP | luas kohort (ha) |
| 6 | pengendalian hama dan limbah | Bagian dasar: dasar × indeks inflasi | SEMI | populasi-hari terisi kohort |
| 7 | rumah tangga dan keamanan kebun | Dasar × indeks inflasi | TETAP | jam orang kohort |
| 8 | laboratorium tanah dan daun | Dasar × indeks inflasi | TETAP | keluaran kohort (kg, K-122) |
| 9 | asuransi tanaman | Dasar × indeks inflasi | TETAP | populasi-hari terisi kohort |

Basis populasi-hari menjumlah pokok-hari karet dan kakao dengan hektare-hari tebu apa adanya, sehingga petak tebu hampir tidak mendapat bagian pool 4, 6, dan 9. Luas kohort diisi per kohort per bulan; luas blok karet belum menghasilkan naik dari 300 ke 320 ha di Februari. Kohort tanpa keluaran (blok karet belum menghasilkan, petak tebu tanaman pertama) tidak mendapat bagian pool 8.
Input: L2.E4.POOL_LISTRIK_DASAR, L2.E4.POOL_PEML_KDG_DASAR, L2.E4.POOL_SANITASI_DASAR, L2.E4.POOL_RT_FARM_DASAR, L2.E4.POOL_LAB_KESEHATAN_DASAR, L2.E4.POOL_ASURANSI_TERNAK_DASAR; luas: K-118a; porsi bersama: K-141.

**K-129a Bagian pool kebun yang mengikuti kegiatan (tarif pool).** Pool 4 dan pool 6 punya tarif per **populasi-hari**, pada harga Desember 2026; keduanya diisi.
- Bagian mengikuti kegiatan = tarif × jumlah populasi-hari terisi **semua kohort** bulan itu (K-120; pokok-hari dan hektare-hari dijumlah apa adanya) × indeks inflasi, dan untuk pool 4 juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-130), faktor serap (K-131), dan alokasi pool (K-132).
- Bagian mengikuti kegiatan dibebankan **langsung** ke kohort menurut porsi populasi-hari terisi kohort terhadap jumlah populasi-hari semua kohort, tanpa faktor serap.

Input: L2.E4.POOL_LISTRIK_TARIF, L2.E4.POOL_SANITASI_TARIF.

**K-130 Pemisahan variabel dan tetap kebun.** Bagian variabel pool = nilai pool (pool 4 dan 6: bagian dasar saja) × porsi variabel pool itu; sisanya tetap. Porsi variabel diisi untuk SDM tidak langsung kebun, listrik dan air kebun, serta pengendalian hama dan limbah.
Input: L2.E4.POOL_VAR_PCT.

**K-131 Kapasitas normal kebun dan beban kapasitas menganggur.**
- Faktor serap = min(1; utilisasi rata-rata hamparan (K-123) ÷ utilisasi normal).
- Bagian tetap yang tidak terserap menjadi "Beban kapasitas menganggur" kebun di beban pokok bulan itu.

Di masukan ini utilisasi rata-rata di atas utilisasi normal di ketiga bulan, jadi faktor serap kebun = 1 dan beban kapasitas menganggur kebun nol.
Input: L2.E4.KAP_NORMAL.

**K-132 Urutan dan cara alokasi overhead kebun.**
1. Kumpulkan sembilan pool (K-129; pool 4 dan 6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-130).
3. Hitung faktor serap dan beban kapasitas menganggur (K-131).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke kohort menurut porsi basis kohort terhadap jumlah basis semua kohort. Bila jumlah basis suatu pool nol, seluruh (variabel + tetap terserap) pool itu masuk beban kapasitas menganggur.
5. Tambahkan bagian mengikuti kegiatan per kohort (K-129a). Hasilnya **overhead per kohort**.

**K-133 Upah langsung per kohort.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58) × porsi biaya bersama kebun (0,62) dialokasikan ke kohort menurut porsi jam orang kohort (K-123a) terhadap jumlah jam orang semua kohort. Tidak terkena faktor serap.
**Upah harian dan borongan kebun** (pos rinci L2.E4.UPAH_VARIABEL) = (jumlah jam kurang semua hamparan × tarif jam harian + jumlah atas hamparan dari (populasi-hari terisi hamparan × upah borongan dan premi per populasi-hari hamparan, K-123a)) × indeks upah × (1 + skenario upah). Pos ini masuk upah harian lapis umum (K-52) bersama upah harian pabrik, tidak langsung ke kohort.

**K-134 Biaya kohort bulan itu dan kapitalisasi.** Per kohort:
- biaya kohort = biaya bahan (K-127) + upah langsung (K-133) + overhead (K-132). Pembelian bibit (K-128) **tidak** termasuk di sini;
- biaya dikapitalisasi ke aset biologis = biaya kohort × porsi biaya dikapitalisasi;
- biaya langsung menjadi biaya hasil = biaya kohort × (1 − porsi dikapitalisasi).

Porsi dikapitalisasi 1 untuk blok karet belum menghasilkan dan kedua petak tebu; 0 untuk blok karet menghasilkan dan blok kakao menghasilkan. Biaya tebu dikapitalisasi lalu keluar lewat tebang (K-135 butir 4).
Input: L3.PRD10.PORSI_KAPITAL_BLOK (mengisi L2.E4.PORSI_KAPITAL; jangan mengisi L2.E4.PORSI_KAPITAL).

**K-135 Aset biologis menurut biaya akumulasi.** Per kohort, berurutan:
1. Biaya tersedia = saldo akhir bulan lalu + pembelian bibit bulan itu (K-128) + biaya dikapitalisasi bulan itu (K-134).
2. Biaya per populasi = biaya tersedia ÷ (populasi akhir bulan lalu + populasi masuk); nol bila pembaginya nol.
3. Beban kematian tanaman = populasi mati (K-119) × biaya per populasi, langsung ke beban pokok penjualan (K-137).
4. Biaya tanaman ditebang = populasi ditebang × biaya per populasi; pindah ke persediaan hasil (K-136a).
5. Sisa hari produksi = umur ekonomis − umur akhir bulan (K-121) + hari kalender, **paling sedikit** hari kalender bulan itu.
6. Porsi amortisasi = porsi populasi menghasilkan (K-120) × hari kalender ÷ sisa hari produksi. Kohort dengan porsi menghasilkan nol tidak diamortisasi.
7. Amortisasi = (biaya tersedia − beban kematian − biaya ditebang) × porsi amortisasi. Amortisasi menjadi biaya hasil (K-136a), bukan beban langsung dan bukan penyusutan (K-101).
8. Saldo akhir = biaya tersedia − beban kematian − biaya ditebang − amortisasi.

Di masukan ini yang diamortisasi hanya blok karet menghasilkan dan blok kakao menghasilkan.
Input: L3.PRD10.UMUR_EKONOMIS (mengisi L2.E4.UMUR_AFKIR; jangan mengisi L2.E4.UMUR_AFKIR).
Saldo awal: L2.E4.BIO_BIAYA per kohort.

**K-135a Nilai wajar aset biologis.** Tidak dipakai: porsi nilai wajar kosong, jadi penyesuaian nilai wajar, penyesuaian dilepas saat tebang, dan keuntungan (kerugian) nilai wajar semuanya nol. Aset biologis tercatat = saldo biaya akumulasi (K-135). Jumlahnya atas kohort adalah "aset operasi lain engine" (K-95). Pemisahan tanaman belum menghasilkan dan menghasilkan (aset biologis × (1 − porsi menghasilkan) dan × porsi menghasilkan) hanya memo.
Input: L2.E4.HARGA_WAJAR, L2.E4.BIAYA_JUAL_NW, L2.E4.PORSI_NW (kosong).
Saldo awal: L2.E4.ADJ_NW (nol).

**K-135b Kemitraan plasma.** Tidak dipakai: tarif dan hari bayar kosong, biaya kemitraan nol, utang plasma nol.
Input: L2.E4.TARIF_PLASMA, L2.E4.HARI_BAYAR_PLASMA (kosong).
Saldo awal: L2.E4.UTANG_PLASMA (nol).

**K-136 Varians biaya kohort.** Pada bulan BP varians nol.
Input: L2.E4.COGM_KARTU, L2.E4.COGM_GL, L2.E4.PAKAI_GL, L2.E4.BIO_GL (kosong pada bulan BP).

**K-136a Hasil kebun dan biaya yang masuk persediaan hasil.** Per kohort:
- biaya hasil berulang = biaya langsung menjadi biaya hasil (K-134) + amortisasi (K-135 butir 7);
- biaya tanaman ditebang yang pindah ke persediaan = biaya ditebang (K-135 butir 4) + penyesuaian nilai wajar dilepas (nol) + biaya kemitraan (nol).

Per kohort × produk:
- hasil masuk persediaan (kg) = (hasil berulang (K-122) × bauran hasil berulang produk itu + kg ditebang (K-121) × bauran tebang produk itu) × (1 − susut pengolahan; kosong);
- biaya masuk persediaan = biaya hasil berulang × bauran hasil berulang + biaya ditebang × bauran tebang.

Di masukan ini:
- karet menghasilkan → karet kering kebun (bauran 1);
- kakao menghasilkan → biji kakao basah kebun (bauran 1);
- tebu keprasan dan tebu tanaman pertama → tebu tebang kebun (bauran tebang 1; tanaman pertama belum ditebang).

Blok karet belum menghasilkan tidak punya bauran; biaya hasilnya nol karena seluruh biayanya dikapitalisasi. Hasil per produk dan biaya masuk per produk = jumlah atas kohort.
Input: L3.PRD10.BAURAN_HASIL_KEBUN (mengisi L2.E4.BAURAN_HASIL), L3.PRD10.BAURAN_TEBANG (mengisi L2.E4.BAURAN_PANEN). Jangan mengisi L2.E4.BAURAN_HASIL dan L2.E4.BAURAN_PANEN.

**K-136b Persediaan hasil kebun: stok, volume jual, dan harga pokok per kg.** Per produk, dalam kg:
- target stok akhir = hasil masuk persediaan **bulan itu** (K-136a) × hari stok ÷ hari kalender (bukan hasil bulan berikut);
- susut persediaan (kg) = stok akhir bulan lalu × persen susut;
- volume jual = stok akhir bulan lalu + hasil masuk − target stok akhir − susut, **minimal nol**;
- stok akhir = stok akhir bulan lalu + hasil masuk − volume jual − susut;
- **harga pokok rata-rata per kg** = (saldo Rp akhir bulan lalu + biaya masuk persediaan bulan itu) ÷ (stok kg akhir bulan lalu + hasil masuk bulan itu); nol bila pembaginya nol;
- beban pokok produk terjual = volume jual × harga pokok per kg (semua kanal, termasuk kanal pabrik sendiri);
- beban susut persediaan = susut (kg) × harga pokok per kg;
- saldo akhir Rp = saldo awal + biaya masuk − beban pokok − beban susut.

Harga pokok per kg ini juga harga transfer ke pabrik (K-111, K-142).
Input: L3.PRD10.DIO_HASIL_KEBUN (mengisi L2.E4.DIO_STOK; jangan mengisi L2.E4.DIO_STOK), L2.E4.SUSUT_PCT.
Saldo awal: L2.E4.STOK_KG, L2.E4.SALDO_HASIL.

**K-137 Beban pokok penjualan kebun.** Jumlah atas semua produk dari beban pokok produk terjual (K-136b)
- \+ beban kapasitas menganggur kebun (K-131, K-132 butir 4)
- \+ beban kematian tanaman semua kohort (K-135 butir 3)
- \+ beban susut persediaan hasil (K-136b)
- \+ varians (nol, K-136).

Pupuk, pestisida, upah, overhead, bibit, dan amortisasi aset biologis **tidak** muncul sendiri di beban pokok; pengaruhnya lewat aset biologis dan persediaan hasil. Beban pokok kebun ini masih memuat biaya hasil yang diserahkan ke pabrik; bagian itu dieliminasi di K-142.

### E.3 Aliran antar-engine dan lingkup

**K-140 Lingkup kanal.** Lapis umum memakai keempat kanal dengan urutan `pembeli domestik`, `pembeli ekspor`, `pabrik pengolahan sendiri`, `pembeli luar`. Kanal-kanal ini menjadi dasar piutang, cadangan kerugian, hari piutang, porsi kena PPN, komisi, pengiriman, listing, dan uang muka pelanggan lapis umum.
- Pabrik hanya mengisi `pembeli domestik` dan `pembeli ekspor`; kebun hanya mengisi `pabrik pengolahan sendiri` dan `pembeli luar`.
- Angka per kanal yang dibaca lapis umum (pendapatan neto, dasar piutang, dasar PPN, kg terjual untuk pengiriman) = angka pabrik kanal itu + angka kebun kanal itu.
- Isian lapis umum kanal `pabrik pengolahan sendiri` (porsi kena PPN, hari piutang, cadangan, ongkos kirim) kosong.

**K-141 Biaya bersama lapis umum.** Biaya berikut dibagi ke kedua engine dengan porsi biaya bersama kebun 0,62 dan pabrik 0,38 (jumlahnya harus 1):
- biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58);
- penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64).

Bagian masing-masing engine:
- pabrik: LANGSUNG ke upah langsung per produk (K-33); TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK ke pool 1, 2, dan 3 (K-29);
- kebun: LANGSUNG ke upah langsung per kohort (K-133); TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK ke pool 1, 2, dan 3 (K-129).

Akibatnya:
- 62% penyusutan pabrik gula, pabrik karet dan kakao, dryer baru, dan gudang sewaan ikut dipikul kebun;
- 38% upah borongan dan premi kebun ikut dipikul pabrik.

Lapis umum tidak membebankan biaya bersama ini di tempat lain. Bila jumlah kedua porsi bukan 1, sebagian biaya hilang atau terhitung dua kali (cek porsi bersama, memo).
Input: L3.PRD10.PORSI_BERSAMA_E4 (mengisi L2.E4.PORSI_BERSAMA), L3.PRD10.PORSI_BERSAMA_E3 (mengisi L2.E3.PORSI_BERSAMA). Jangan mengisi kedua baris L2 itu.

**K-142 Transfer hasil kebun ke pabrik, harga transfer, dan eliminasi.**
1. **Kuantitas.** Kebun menyerahkan ke pabrik volume jual kanal `pabrik pengolahan sendiri` (K-110). Pabrik mencatat pembelian bahan "kebun sendiri" menurut rencana pembeliannya sendiri (K-26). Kedua kuantitas **tidak** ditautkan; di masukan ini porsi kanal kebun sudah diisi sehingga keduanya sama tiap bulan dan produk (cek transfer kuantitas, memo, nol).
2. **Harga.** Harga transfer per kg = harga pokok rata-rata per kg hasil kebun bulan itu (K-136b), untuk karet kering, tebu tebang, dan biji kakao basah. Di sisi pabrik, harga bahan kebun sendiri (K-25) = angka yang sama.
3. **Penjualan internal** = jumlah atas kanal dari (pendapatan neto kanal kebun × porsi penjualan internal kanal itu) + jumlah yang sama untuk pabrik (nol). Jadi penjualan internal = pendapatan neto kanal pabrik sendiri = nilai pembelian bahan kebun sendiri di pabrik (cek transfer nilai, memo, nol).
4. **Eliminasi di lapis umum** (sekali):
   - Pendapatan bersih = pendapatan neto semua kanal kedua engine + penjualan produk sampingan − penjualan internal.
   - Beban pokok = beban pokok pabrik (K-37) + beban pokok kebun (K-137) − penjualan internal.
   - Pembelian bersih untuk PPN masukan dan utang usaha bahan = pembelian bahan pabrik + pembelian bahan dan bibit kebun − penjualan internal (K-81, K-91). Bila kuantitas transfer tidak sama, selisihnya ikut menjadi pembelian bersih.
   - Dasar piutang dan dasar PPN kanal pabrik sendiri sudah nol di kebun (K-113).
5. Komisi lapis umum (K-41) memakai pendapatan neto kanal **sebelum** eliminasi.

Porsi penjualan internal kanal pabrik sendiri = 1 adalah rumus lapis khusus (tanpa isian); porsi pabrik kosong.
Input: L2.E4.PORSI_INTERNAL, L2.E3.PORSI_INTERNAL (keduanya tidak diisi).

**K-143 Penjumlahan ekspor kedua engine ke lapis umum.** Setiap angka yang dibaca lapis umum dari engine adalah jumlah angka pabrik dan kebun:

| Angka di lapis umum | Pabrik (E3) | Kebun (E4) |
|---|---|---|
| Pendapatan neto per kanal | K-14 | K-113 (termasuk kanal pabrik sendiri) |
| Pendapatan sampingan tunai | penjualan produk ikutan (K-15) | penjualan afkir (nol) |
| Penjualan internal (K-142) | nol | pendapatan neto kanal pabrik sendiri |
| Beban pokok | K-37 | K-137 |
| Beban penjualan engine (K-44) | beban olah dan jual produk ikutan (+ beban penjualan khusus, nol) | beban penjualan khusus (nol) |
| Overhead tunai (K-66, K-81, K-92) | pool 4–10 termasuk bagian mengikuti kegiatan + energi proses | pool 4–9 termasuk bagian mengikuti kegiatan |
| Pembelian (K-81, K-91) | pembelian bahan Rp | pembelian bahan Rp + pembelian bibit |
| Persediaan (K-94) | bahan + barang dalam proses + barang jadi + produk ikutan | bahan kebun + persediaan hasil |
| Aset operasi lain (K-95) | aset kontrak (nol) | aset biologis (biaya akumulasi + nilai wajar, nol) |
| Liabilitas operasi lain (K-96) | provisi, royalti, kontrak, cukai, jaminan (nol) | utang plasma (nol) |
| Upah harian kelompok LANGSUNG (K-52) | upah harian + biaya shift (nol) | upah harian dan borongan |
| Laba rugi lain engine (K-100) | jaminan kemasan hangus (nol) | keuntungan (kerugian) nilai wajar (nol) |
| Kebutuhan operator dan pekerja harian (memo) | operator per tahap; pekerja harian | pekerja bulanan per hamparan; pekerja harian |

Pos ekspor lain (aset tetap engine, belanja dan penyusutan aset engine, beban keuangan engine, investasi, PPh final, koreksi fiskal, kas dibatasi, bunga dikapitalisasi, pelepasan aset engine, dasar PPN masukan engine) nol di kedua engine.

---

## F. Beban penjualan

**K-40† Pengiriman.** Kg terjual per kanal (K-140) × ongkos kirim per kg kanal itu:
- kanal pabrik: volume jual produk olahan (kg, sesudah skenario volume, sebelum retur);
- kanal kebun: volume jual hasil kebun (kg).

Di masukan ini ongkos kirim hanya diisi untuk `pembeli domestik` dan `pembeli ekspor`. Tidak diindeks. Pengiriman kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41† Komisi.** Pendapatan neto kanal sebelum eliminasi internal (K-14, K-113, K-142) × persen komisi kanal itu. Di masukan ini komisi hanya diisi untuk `pembeli ekspor`. Komisi dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Beban penjualan terdiri atas:
- pengiriman (K-40), komisi (K-41), promosi, dan listing;
- biaya SDM kelompok JUAL dan penyusutan aset tetap dan aset hak guna bertujuan JUAL;
- beban kerugian piutang (K-90);
- beban penjualan engine (K-143): beban olah dan jual produk ikutan pabrik (K-15) + beban penjualan khusus pabrik dan kebun (kosong).

Beban penjualan engine kena PPN masukan dan masuk utang lain-lain. Tidak ada biaya retur.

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

**K-50† Kelompok dan jumlah orang.** Lima kelompok:
- LANGSUNG: operator pabrik dan pekerja kebun bulanan, dipikul kedua engine (K-141);
- TIDAK_LANGSUNG: mandor, supervisor, dan administrasi operasi, dipikul kedua engine;
- STAF_PABRIK: staf teknik pabrik dan kebun, dipikul kedua engine;
- JUAL;
- UMUM.

Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-10). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52. Kebutuhan operator pabrik, kebutuhan pekerja kebun, dan jumlah pekerja harian hanya dipakai cek jumlah orang (memo).
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG, dan berasal dari kedua engine. Upah harian kelompok LANGSUNG di lapis umum = jumlah tiga bagian:
1. upah harian pabrik (K-33): jam orang di tahap berbasis JAM × tarif jam harian × indeks upah × (1 + skenario upah). Tahap BULANAN tidak menimbulkan upah harian, dan tidak ada tahap BORONG;
2. biaya shift tambahan pabrik (K-22a), nol di masukan ini;
3. upah harian dan borongan kebun (K-133): (jam kurang semua hamparan × tarif jam harian + populasi-hari terisi × upah borongan dan premi per populasi-hari per hamparan) × indeks upah × (1 + skenario upah).

Upah ini masuk biaya SDM LANGSUNG, lalu dibagi ke kedua engine (K-141): 38% ke pabrik dan 62% ke kebun, apa pun asal engine-nya.
Input: L2.E3.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN; tarif borongan kebun: K-123a; tarif borongan pabrik dan biaya shift: K-17.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian, borongan, premi kebun, dan biaya shift tambahan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan kelompok itu bulan itu (K-52, kedua engine; hanya LANGSUNG)) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian dan borongan (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tiga kelompok pertama dibagi ke kedua engine menurut porsi biaya bersama (K-141). Tujuannya:
- LANGSUNG: bagian pabrik ke upah langsung per produk (K-33), bagian kebun ke upah langsung per kohort (K-133);
- TIDAK_LANGSUNG: ke pool 1 pabrik (K-29) dan pool 1 kebun (K-129);
- STAF_PABRIK: ke pool 2 pabrik dan pool 2 kebun;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (pabrik gula dan gilingan, pabrik karet dan kakao, dryer karet baru): dibagi ke pool 3 pabrik dan pool 3 kebun menurut porsi biaya bersama (K-141). Bagian pabrik lalu ke biaya produk atau beban kapasitas menganggur; bagian kebun ke biaya kohort, lalu ke aset biologis atau persediaan hasil;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Aset biologis kebun (K-135) bukan bagian register ini, dan amortisasinya bukan penyusutan.
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Nilai kini dihitung ulang setiap bulan dari pembayaran sewa yang diisi bulan itu; karena itu pembayaran sewa diisi sama setiap bulan sejak bulan mulai. Penyusutan hak guna bulan itu = nilai kini tersebut ÷ masa sewa, mulai bulan mulai sewa. Sewa gudang bertujuan PABRIK, jadi penyusutannya ikut dibagi ke kedua engine (K-141). Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (di sini kosong). Cicilan tidak melebihi sisa saldo pembuka, sehingga berhenti saat saldo pembuka habis.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai engine) bulan itu × hari akrual ÷ hari kalender.

**Overhead tunai engine** terdiri atas:
- pabrik: pool 4 sampai 10, bagian dasar dan bagian mengikuti kegiatan (K-29, K-29a), ditambah energi proses (K-28);
- kebun: pool 4 sampai 9, bagian dasar dan bagian mengikuti kegiatan (K-129, K-129a).

Yang **tidak** masuk dasar akrual: pembelian bahan, pupuk, pestisida, dan bibit, upah, dan beban olah dan jual produk ikutan. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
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

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar per kanal = pendapatan neto kanal × (1 − porsi penjualan internal kanal itu):
- kanal pabrik: pendapatan neto (K-14), porsi internal nol;
- kanal kebun: pendapatan neto (K-113); kanal `pabrik pengolahan sendiri` berdasar nol.

PPN keluaran = (jumlah atas kanal dari (dasar × porsi kena PPN kanal itu) + penjualan produk sampingan (produk ikutan pabrik, K-15; afkir kebun, nol), seluruhnya kena PPN) × tarif PPN. Di masukan ini porsi kena PPN: `pembeli domestik` 1, `pembeli ekspor` 0, `pembeli luar` 1. Hasil pelepasan aset tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar terdiri atas:
- pembelian engine bersih = pembelian bahan pabrik (K-26, termasuk bahan kebun sendiri, bahan petani, dan jasa tebang) + pembelian pupuk dan pestisida (K-126) + pembelian bibit (K-128) − penjualan internal (K-142). Karena pembelian bahan kebun sendiri sama dengan penjualan internal, angka ini = pembelian bahan pabrik dari pihak luar + pembelian kebun;
- dasar pembelian non-bahan;
- belanja modal register aset (K-61).

Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai engine (K-66) + pengiriman (K-40) + promosi + listing + beban penjualan engine (K-44). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah harian dan borongan, BPJS, komisi, amortisasi aset biologis, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-10 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = dasar tagihan kanal itu bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Dasar tagihan = pendapatan neto kanal × (1 − porsi penjualan internal), jadi kanal `pabrik pengolahan sendiri` tidak berpiutang (K-113). Piutang termasuk PPN; penjualan produk sampingan tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = pembelian engine bersih (K-81: pembelian bahan pabrik + pembelian pupuk, pestisida, dan bibit kebun − penjualan internal) bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender. Utang kepada petani karet, kakao, dan tebu termasuk di sini.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang. Dasar ini memuat overhead tunai kedua engine dan beban olah dan jual produk ikutan.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** (Di masukan ini keduanya kosong.) Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan pabrik (K-27) + barang dalam proses (K-34) + barang jadi (K-35) + produk ikutan (K-23b) + pita dan cukai (nol) − cadangan penurunan nilai (nol) + saldo pupuk dan pestisida (K-127) + persediaan hasil kebun (K-136b). Aset biologis **bukan** bagian persediaan (K-95).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-10; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Aset modal kerja = piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol).

**Aset operasi lain engine** = aset biologis kebun semua kohort (biaya akumulasi K-135 + penyesuaian nilai wajar, nol) + aset kontrak pabrik (nol).

**PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Liabilitas modal kerja = utang usaha bahan (K-91) + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi umum + liabilitas operasi lain engine (utang plasma kebun dan provisi, royalti, kontrak, cukai, jaminan pabrik; semuanya nol). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-142: pendapatan neto kedua engine + penjualan produk sampingan − penjualan internal)
- − Beban pokok penjualan (K-142: beban pokok pabrik K-37 + beban pokok kebun K-137 − penjualan internal)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi umum + laba rugi lain engine (keuntungan nilai wajar dan jaminan hangus, nol, K-143)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + deplesi dan amortisasi aset tetap engine (nol). Jumlah ini adalah **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang dipikul kebun dan masih melekat di aset biologis, persediaan hasil, barang dalam proses, atau barang jadi. Amortisasi aset biologis (K-135) **bukan** penyusutan dan tidak masuk angka ini. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95, termasuk aset biologis) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + aset tetap, investasi, dan kas dibatasi yang dikelola engine (nol) + kas dibatasi lain dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan kedua engine, aset biologis, piutang neto, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk perubahan saldo PPN dan utang PPh bertanda)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), pembayaran biaya dibayar di muka, dan pembelian bibit berada di operasi. Amortisasi aset biologis tidak punya baris penyesuaian sendiri: ia nonkas dan ternetralkan lewat perubahan aset biologis dan persediaan hasil.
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

## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan menurut kebijakan yang dirujuk. Label registry kebun memakai kata "ekor" dan "kandang"; di paket ini artinya populasi (pokok atau ha) dan hamparan. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E4.POP | Populasi akhir bulan per kohort (K-119 butir 5): pokok untuk karet dan kakao, ha untuk tebu; termasuk populasi sisip atau tanam bulan itu; **tidak** termasuk populasi mati dan ha ditebang bulan itu. |
| L2.E4.EKOR_HARI | Populasi-hari terisi per kohort (K-120) = (populasi awal + mutasi bersih × porsi bulan) × hari kalender; **tidak** dikali porsi populasi menghasilkan dan tidak memakai hari kerja. |
| L2.E4.UMUR | Umur kohort akhir bulan dalam hari (K-121); pada bulan ada populasi masuk = umur saat tercatat + hari × porsi bulan untuk **seluruh** kohort; **tidak** dirata-ratakan dengan populasi lama. |
| L2.E4.BOBOT | Biomassa tebu per ha akhir bulan (K-121), nol untuk karet dan kakao; **tidak** dikali populasi (bobot populasi hanya memo). |
| L2.E4.PANEN_KG | Kg tebu ditebang per kohort (K-121) = ha ditebang × biomassa per ha akhir bulan; **tidak** termasuk hasil sadap karet dan panen kakao (itu hasil berulang). |
| L2.E4.HASIL_KG | Hasil berulang per kohort dalam kg (K-122) = populasi-hari produktif × target hasil × berat per satuan × (1 + skenario volume); **tidak** termasuk kg tebu ditebang. |
| L2.E4.UTIL_RATA | Utilisasi rata-rata hamparan kebun (K-123) = jumlah populasi-hari terisi semua hamparan ÷ jumlah kapasitas semua hamparan; **tidak** sama dengan rata-rata utilisasi per hamparan dan tidak terkait utilisasi pabrik. |
| L2.E4.JAM_KURANG | Jam orang kurang per hamparan yang dibayar harian (K-123a butir 4) = jam dibutuhkan − jam tersedia pekerja bulanan, minimal nol; **tidak** dinetto antarhamparan. |
| L3.PRD10.TARIF_UPAH_POPULASI | Upah borongan dan premi per populasi-hari per hamparan (K-123a butir 6; mengisi L2.E4.TARIF_UPAH_EKOR) = borongan perawatan + premi per kg × hasil rata-rata per populasi-hari, pada harga Desember 2026; **tidak** dikali indeks upah. |
| L2.E4.UPAH_VARIABEL | Upah harian dan borongan kebun (K-133) = (jam kurang × tarif jam harian + populasi-hari terisi × tarif borongan per hamparan) × indeks upah × (1 + skenario upah); **tidak** termasuk upah harian pabrik dan tidak dibagi porsi bersama. |
| L2.E4.BELI_RP | Nilai pembelian pupuk atau pestisida (K-126) = unit dibeli × harga × (1 + skenario bahan), tanpa PPN; **tidak** termasuk pembelian bibit. |
| L2.E4.BELI_MASUK | Pembelian bibit atau bahan tanam per kohort (K-128) = populasi masuk × harga bibit; **tidak** termasuk pupuk dan pestisida, dan tidak lewat persediaan bahan. |
| L2.E4.UPAH_H | Upah langsung per kohort (K-133) = biaya SDM LANGSUNG seluruhnya × 0,62 × porsi jam orang kohort; termasuk upah harian kedua engine yang ada di biaya SDM LANGSUNG; **tidak** termasuk bagian pabrik 0,38. |
| L2.E4.OVH_H | Overhead per kohort (K-132): alokasi sembilan pool (variabel + tetap terserap) + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, upah langsung, dan bahan. |
| L2.E4.BIAYA_PERIODE | Biaya kohort bulan itu (K-134) = bahan + upah langsung + overhead (varians nol); **tidak** termasuk pembelian bibit dan amortisasi. |
| L2.E4.KEMATIAN_RP | Beban kematian tanaman per kohort (K-135 butir 3) = populasi mati × biaya per populasi; **tidak** termasuk biaya ha ditebang. |
| L2.E4.AMORT | Amortisasi aset biologis per kohort (K-135 butir 7), hanya kohort dengan porsi menghasilkan; **tidak** termasuk biaya langsung hasil dan tidak masuk penyusutan total (K-101). |
| L2.E4.BIO_BIAYA | Saldo aset biologis biaya akumulasi akhir per kohort (K-135 butir 8), termasuk bibit dan biaya dikapitalisasi; **tidak** termasuk penyesuaian nilai wajar (nol) dan persediaan hasil. |
| L2.E4.JUAL_P | Volume jual hasil kebun per produk dalam kg (K-136b), semua kanal termasuk ke pabrik sendiri; **tidak** termasuk susut persediaan. |
| L2.E4.HPP_KG | Harga pokok rata-rata per kg hasil kebun (K-136b), juga harga transfer ke pabrik; **tidak** termasuk beban kematian, susut, dan beban kapasitas menganggur. |
| L2.E4.SALDO_HASIL | Saldo persediaan hasil kebun akhir per produk dalam rupiah (K-136b); **tidak** termasuk persediaan bahan kebun dan bahan kebun sendiri yang sudah diterima pabrik. |
| L2.E4.PDPT_NETO | Pendapatan neto kebun per produk dan kanal (K-113), termasuk kanal `pabrik pengolahan sendiri`; **tidak** dikurangi eliminasi penjualan internal. |
| L2.E3.VOL_PROD | Volume produksi barang jadi pabrik per produk dalam kg (K-23); **tidak** termasuk produk ikutan dan barang dalam proses. |
| L2.E3.INPUT_STASIUN | Kg masuk per produk per tahap (K-21); nol di tahap yang tidak dilalui; **tidak** sama dengan kg keluar tahap. |
| L2.E3.UTIL_PENENTU | Utilisasi tertinggi di antara tujuh tahap pabrik (K-22), dari jam tersedia shift dasar; **tidak** terkait utilisasi kebun. |
| L2.E3.FAKTOR_SERAP | Faktor serap overhead tetap pabrik (K-31), paling besar 1; **tidak** terkait faktor serap kebun. |
| L2.E3.IDLE | Beban kapasitas menganggur pabrik (K-31, K-32); **tidak** termasuk beban kapasitas menganggur kebun. |
| L2.E3.HARGA_BAHAN | Harga bahan pabrik per satuan sesudah refaksi dan skenario (K-25); untuk bahan kebun sendiri = harga pokok per kg kebun; **tidak** termasuk PPN dan tidak diindeks. |
| L2.E3.BELI_RP | Nilai pembelian bahan pabrik per bahan (K-26), termasuk bahan kebun sendiri pada harga transfer; **tidak** dikurangi eliminasi dan tidak termasuk pembelian kebun. |
| L2.E3.UPAH_VARIABEL | Upah harian pabrik (K-33) = jam orang di tahap berbasis JAM × tarif jam harian × indeks upah × (1 + skenario upah); **tidak** termasuk biaya shift (nol) dan upah borongan kebun. |
| L2.E3.ENERGI | Biaya energi proses per produk (K-28), diindeks inflasi; **tidak** termasuk pool listrik pabrik (pool 4) dan bagian mengikuti kegiatannya. |
| L2.E3.KREDIT_IKUTAN | Kredit produk ikutan per produk (K-23a) = kg ikutan terbentuk × NRV; **tidak** sama dengan penjualan produk ikutan. |
| L2.E3.PDPT_IKUTAN | Penjualan produk ikutan per jenis (K-15) = kg terjual × harga jual penuh × (1 + skenario harga); **tidak** dikurangi beban olah dan jual. |
| L2.E3.OVH_PRODUK | Overhead per produk pabrik (K-32): alokasi sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, energi, dan upah langsung. |
| L2.E3.BIAYA_PROD | Biaya produksi per produk (K-34) = bahan + upah langsung + energi + overhead − kredit ikutan; **tidak** termasuk perubahan barang dalam proses. |
| L2.E3.HPP_UNIT | Biaya rata-rata per kg barang jadi (K-35), sesudah perubahan barang dalam proses; **tidak** termasuk beban kapasitas menganggur dan susut gudang. |
| L2.E3.SALDO_JADI | Saldo barang jadi pabrik akhir per produk (K-35); **tidak** termasuk barang dalam proses dan produk ikutan. |
| L2.E3.PDPT_NETO | Pendapatan neto pabrik per produk dan kanal (K-14) = kotor − potongan mutu − klaim − retur; **tidak** termasuk penjualan produk ikutan. |
| L2.IF.PDPT_INTERNAL | Penjualan internal yang dieliminasi (K-142) = pendapatan neto kanal `pabrik pengolahan sendiri` kebun; **tidak** termasuk penjualan kebun ke pembeli luar. |

### O.2 Isi akun TB laba rugi

Saldo TB akun laba rugi = jumlah arus Januari sampai bulan itu (tidak ada saldo pembuka laba rugi). Tanda mengikuti `KONTRAK.md`: debit positif, kredit negatif; pendapatan bersaldo kredit, kecuali akun potongan, klaim, dan retur (debit).
- TB **tidak** memuat eliminasi penjualan internal: akun penjualan dan beban pokok dicatat sebelum eliminasi (K-142).
- Biaya gaji, penyusutan, overhead, dan energi dicatat menurut sifat; bagian yang sudah masuk biaya produk dan biaya kohort dikurangkan lagi lewat akun BIAYA_DISERAP, jadi tidak tercatat dua kali.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E3 + E4 | pendapatan kotor semua produk dan kanal pabrik (K-10) + kebun (K-111), **termasuk** kanal pabrik sendiri |
| POTONGAN | E3 + E4 | potongan mutu pabrik (K-11) + potongan kebun (K-112) |
| KLAIM, RETUR | E3 (+ E4, nol) | K-12, K-13 |
| PDPT_SAMPINGAN | E3 (+ E4 afkir, nol) | penjualan produk ikutan (K-15) |
| JUAL_KHUSUS | E3 (+ E4, nol) | beban olah dan jual produk ikutan (K-15) |
| HPP_IKUTAN | E3 | beban pokok produk ikutan terjual (K-23b) |
| HPP | E3 + E4 | beban pokok produk pabrik (K-35) + beban pokok hasil kebun terjual (K-136b), termasuk yang diserahkan ke pabrik |
| IDLE | E3 + E4 | beban kapasitas menganggur pabrik (K-31) + kebun (K-131, nol) |
| AFKIR | E3 | susut gudang barang jadi (K-35) |
| BEBAN_DEPLESI | E4 | beban kematian tanaman (K-135 butir 3) |
| SUSUT_PERS | E4 | beban susut persediaan hasil kebun (K-136b) |
| BIAYA_DISERAP | E3 + E4 | pengurang beban, saldo kredit (negatif): biaya konversi pabrik (K-33, K-28, K-32) + biaya konversi kebun (K-133, K-132); komponen dan yang tidak termasuk di bawah tabel |
| ENERGI | E3 | energi proses (K-28), menurut sifat |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | E3 | pool 4, 5, 6 pabrik: bagian dasar + bagian mengikuti kegiatan |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | E3 | pool 7 sampai 10 pabrik |
| OVH_T_LISTRIK, OVH_T_SANITASI | E4 | pool 4 dan 6 kebun: bagian dasar + bagian mengikuti kegiatan |
| OVH_T_PEML_KDG, OVH_T_RT_FARM, OVH_T_LAB_KESEHATAN, OVH_T_ASURANSI_TERNAK | E4 | pool 5, 7, 8, 9 kebun |
| VARIANS, UNTUNG_NW | E3, E4 | nol pada masukan ini |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55) |
| UPAH_HARIAN | lapis umum | upah harian pabrik + upah harian dan borongan kebun (K-52) |
| KIRIM, KOMISI, PROMOSI, LISTING, CKPN_BEBAN | lapis umum | K-40 sampai K-43, K-90 |
| IMBALAN, AMORT_PREPAID, JASA_MANAJEMEN | lapis umum | K-57, K-65, K-45 |
| GA_SEWA_KANTOR sampai GA_LAIN_UMUM | lapis umum | 14 pos beban umum tunai (K-45) |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-70, K-71, K-64, K-100 |
| LABA_JUAL_ASET, LAIN_LAIN, PROVISI_BEBAN | lapis umum | K-63, K-100, K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, akun K3_ dan K18_, BEBAN_NRV | lapis umum dan E3 | nol pada masukan ini |

**Akun BIAYA_DISERAP.** Biaya konversi yang bulan itu dibebankan ke produk pabrik dan ke kohort kebun, dicatat **kredit (negatif)**, kumulatif sejak Januari. Nilai per bulan adalah jumlah dua sumber:
1. Pabrik (E3): jumlah semua produk dari upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32). Ini biaya produksi K-34 tanpa bahan dan **sebelum** dikurangi kredit produk ikutan (K-23a).
2. Kebun (E4): jumlah semua kohort dari upah langsung (K-133) + overhead per kohort (K-132). Ini biaya kohort K-134 tanpa bahan, seluruhnya, baik yang dikapitalisasi ke aset biologis maupun yang langsung menjadi biaya hasil.

Tidak termasuk: pupuk dan pestisida (K-127) serta bahan pabrik (K-27), pembelian bibit (K-128) dan amortisasi aset biologis (K-135), dan beban kapasitas menganggur kedua engine. Hasil kebun yang dikirim ke pabrik sendiri adalah bahan bagi pabrik; upah kebun di dalamnya tidak dihitung lagi sebagai biaya konversi pabrik. Nilainya mengikuti **produksi dan pekerjaan** bulan itu, bukan penjualan. Biaya ini kembali ke laba rugi lewat HPP, HPP_IKUTAN, AFKIR, SUSUT_PERS, dan BEBAN_DEPLESI saat barang terjual, susut, atau populasi mati; yang belum kembali masih berada di aset biologis tanaman dan persediaan.

**Hubungan kontrol TB.** Jumlah semua akun neraca = nol. Jumlah semua akun laba rugi = minus laba bersih kumulatif (K-100) + saldo IDLE. IDLE adalah satu-satunya akun reklasifikasi yang masih tanpa lawan di paket ini: overhead yang tidak terserap sudah tercatat di akun gaji, penyusutan, dan overhead, tidak ikut dikurangkan lewat BIAYA_DISERAP, lalu dicatat sekali lagi di IDLE. Penjualan internal tidak menimbulkan selisih, karena penjualan dan beban pokoknya sama-sama bruto di TB (K-142).

Akun K3_HAK_BAHAN (uang muka hak ambil-atau-bayar bahan, neraca) dan K3_BEBAN_HAK_BAHAN (beban ambil-atau-bayar bahan, laba rugi) ada di daftar akun tetapi nol, karena paket ini tidak punya kontrak ambil-atau-bayar.
Input (kosong di masukan ini): L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN.
Saldo awal (nol): L2.E3.SALDO_HAK_BAHAN.

### O.3 Pos memo yang tidak memengaruhi laporan

Pos analisis berikut adalah memo, rasio, cek, atau penjumlah ulang. Pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo di pabrik (E3):** kapasitas input per bulan, jam orang tersedia, kebutuhan operator, tahap penentu, kg keluar dan susut per tahap, harga neto dan margin per produk, bagian variabel beban pokok, cek kapasitas, cek jam orang, cek rendemen, cek massa, cek kredit ikutan, dan cek mutasi persediaan (K-38).

**Memo di kebun (E4):**
- populasi masuk dan keluar kumulatif dan deplesi kumulatif;
- bobot populasi dan pertambahan biomassa;
- kapasitas, utilisasi, dan cek kapasitas per hamparan;
- kebutuhan pekerja bulanan;
- rasio konversi pakan (nol: tidak ada bahan bertanda pakan);
- tanaman belum menghasilkan dan menghasilkan (K-135a);
- bagian variabel beban pokok;
- harga neto per kg;
- cek bauran, cek alokasi, dan cek mutasi.

**Memo di lapis khusus:**
- saldo tanaman belum dan sudah menghasilkan, beban pemeliharaan kebun, biaya pemeliharaan per ha, hasil per ha;
- rendemen kumulatif, bahan per kg, biaya olah per kg, kredit produk samping per kg, biaya dan margin per kg, utilisasi pabrik, penyusutan dan amortisasi per kg, hari stok, modal kerja persediaan;
- beban sadap, tebang angkut, dan panen. Pos ini memakai tarif borongan per populasi-hari **tanpa** indeks upah, ditambah jasa tebang di pabrik, jadi tidak sama dengan upah harian kebun di laporan;
- persediaan bahan dari petani, utang petani, dan utang petani tebu (tanpa PPN). Ini hanya penjumlah ulang dan tidak menambah utang usaha bahan, karena pembeliannya sudah ada di K-91;
- gula bagian pabrik dan bagian petani;
- cek karet, gula, kakao, cek transfer kuantitas dan nilai, dan cek porsi bersama. Semua cek ini nol di masukan ini.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai:
- pabrik: susut terukur, pemakaian bahan menurut buku besar, biaya produksi menurut buku besar dan kartu biaya;
- kebun: pemakaian bahan menurut buku besar, biaya kohort menurut kartu biaya dan buku besar, aset biologis menurut buku besar, rasio konversi pakan menurut rekap.

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E3` dan `E4` mengisi dimensi engine itu; isinya menggantikan catatan baris DIMENSI lapis khusus. Nama dicocokkan tanpa membedakan huruf besar kecil.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | `pembeli domestik`, `pembeli ekspor`, `pabrik pengolahan sendiri`, `pembeli luar` (urutan ini) | kanal lapis umum (K-140) |
| kanal `c` | E3 | `pembeli domestik`, `pembeli ekspor` | kanal pabrik (K-10) |
| kanal `c` | E4 | `pabrik pengolahan sendiri`, `pembeli luar` | kanal kebun (K-110); yang pertama kanal internal |
| produk `p` | E3 | `karet remah`, `gula kristal`, `biji kakao kering` | K-10, K-21 |
| tahap `s` | E3 | tujuh tahap K-21 (**berurutan** hulu ke hilir); atribut basis upah `JAM` untuk `pengepresan dan kemas karet` dan `fermentasi kakao`, `BULANAN` untuk lima lainnya | K-20 sampai K-22, K-33 |
| bahan `m` | E3 | `karet kebun sendiri`, `karet petani`, `tebu kebun sendiri`, `tebu rakyat`, `biji kakao basah kebun sendiri`, `biji kakao basah petani`, `jasa tebang dan angkut tebu`, `bahan penolong olah`, `kemasan dan karung` | K-24 sampai K-27; tiga yang bernama "kebun sendiri" wajib persis karena dirujuk rumus harga transfer |
| ikutan `b` | E3 | `tetes tebu`, `ampas dan blotong` | K-15, K-23a |
| energi `j` | E3 | `bahan bakar dryer dan boiler`, `listrik jaringan` | K-28 |
| pool `g` | E3 | sepuluh nama pool K-29 (**berurutan**) | porsi variabel diisi per nama |
| kohort `h` | E4 | `blok karet belum menghasilkan`, `blok karet menghasilkan`, `petak tebu tanaman pertama`, `petak tebu keprasan`, `blok kakao menghasilkan` | K-118 sampai K-122 |
| hamparan `s` | E4 | `hamparan karet`, `hamparan tebu`, `hamparan kakao` | K-118, K-123, K-123a |
| bahan `m` | E4 | `pupuk`, `pestisida dan herbisida` | K-124 sampai K-127; keduanya wajib persis karena dirujuk pengisi harga lapis khusus |
| produk `p` | E4 | `karet kering kebun`, `tebu tebang kebun`, `biji kakao basah kebun` | K-136a; wajib persis karena dirujuk rumus harga transfer |
| pool `g` | E4 | sembilan nama pool K-129 (**berurutan**) | porsi variabel diisi per nama |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `pabrik gula dan gilingan`, `pabrik karet dan kakao`, `dryer karet baru` (atribut `L1.11.TUJUAN=PABRIK`), `truk angkut produk` (`JUAL`, dilepas Maret), `peralatan kantor` (`UMUM`) | K-60 sampai K-63 |
| sewa `l` | L1 | `gudang penyangga sewaan`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.IKUTAN, L2.E3.JENIS_ENERGI, L2.E3.POOL, L2.E4.KOHORT, L2.E4.KANDANG, L2.E4.BAHAN, L2.E4.PRODUK, L2.E4.KANAL, L2.E4.POOL (diisi lewat `anggota.csv` lingkup engine); L3.PRD10.BLOK, L3.PRD10.HAMPARAN, L3.PRD10.BAHAN_K, L3.PRD10.PRODUK_K, L3.PRD10.KANAL_K, L3.PRD10.TAHAP, L3.PRD10.IKUTAN, L3.PRD10.PRODUK_P, L3.PRD10.KANAL_P, L3.PRD10.BAHAN_P, L3.PRD10.ENERGI (catatannya diganti `anggota.csv`).

Hal yang berlaku untuk tabel di atas:
- Basis upah tahap pabrik hanya diisi sebagai atribut anggota `s` E3, dengan teks persis `JAM`, `BORONG`, atau `BULANAN`.
- Penanda rute L2.E3.TIDAK_LEWAT diisi teks persis `YA` per pasangan produk dan tahap (14 sel, K-21). Sel tanpa penanda berarti tahap dilalui.
- Hamparan tiap kohort (L3.PRD10.HAMPARAN_BLOK) diisi teks nama anggota hamparan E4, ejaan persis.
- Dimensi `s`, `m`, `p`, `c`, dan `g` dipakai kedua engine dengan anggota berbeda. Isian lapis khusus diarahkan ke engine tujuannya; misalnya L3.PRD10.DIO_BAHAN_KEBUN berindeks bahan kebun, dan L3.PRD10.DIO_BAHAN_PABRIK berindeks bahan pabrik.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini tidak ada pembagi dijaga yang nol pada baris laporan atau pos rinci:
- jumlah populasi awal + masuk tiap kohort tidak nol, termasuk petak tebu tanaman pertama di Januari (0 + 120 ha);
- stok + pembelian setiap bahan, dan stok + hasil masuk setiap produk kebun, tidak nol;
- populasi-hari setiap hamparan tidak nol (hasil rata-rata per populasi-hari, K-123a);
- keluaran kohort dijumlah atas kohort tidak nol (pool 8 kebun).

Satu-satunya pembagi nol ada di memo: rasio konversi pakan blok karet belum menghasilkan (pertambahan bobot dan hasil sama-sama nol). Mesin memberi nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol, dan perhitungan tangan memakainya apa adanya:
- utilisasi normal pabrik (K-31) dan kebun (K-131);
- jumlah jam orang semua produk pabrik (K-33) dan semua kohort kebun (K-133);
- jumlah biaya produksi semua produk dan jumlah biaya kohort (pembagi varians, K-36, K-136);
- hasil kali rendemen tahap hilir pada rute tiap produk (K-21);
- volume produksi tiap produk pabrik (memo bagian variabel beban pokok);
- hari kalender (target stok, barang dalam proses, pemakaian per populasi-hari, jam orang per populasi-hari).

Pembagi lain dijaga di registry:
- harga rata-rata bahan dan biaya rata-rata per kg barang jadi dan hasil kebun;
- harga bahan bila (1 − refaksi) nol;
- harga karet petani bila kadar karet kering kosong;
- jam orang per populasi-hari bila kepadatan kosong;
- harga transfer bila (1 + skenario harga) nol;
- harga bahan kebun sendiri bila (1 + skenario bahan) nol;
- utilisasi tahap bila jam tersedia nol;
- sisa hari produksi (paling sedikit hari kalender);
- alokasi pool bila jumlah basis nol (K-32, K-132);
- bagian mengikuti kegiatan bila jumlah basis nol (K-29a, K-129a);
- rasio memo.
