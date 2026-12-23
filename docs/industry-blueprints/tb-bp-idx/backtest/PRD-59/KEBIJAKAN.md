# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-59 (hutan tanaman industri dengan pembibitan dan pabrik chip)

Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus PRD-59.
- **E4 (kebun):** kohort tanaman (blok tanam muda, menengah, dan siap tebang) dalam pohon; tanam dan sulam, afkir bibit saat tanam, kematian, penjarangan, dan tebang; biaya dikapitalisasi penuh ke aset biologis; blok menengah dan siap tebang diukur pada nilai wajar; persediaan kayu bulat (m3); kayu dijual ke pabrik chip sendiri pada harga pokok dan ke pembeli log; kayu jarangan dijual sebagai produk sampingan.
- **E3 (pabrik):** pembibitan (bibit siap tanam, hanya dijual ke kebun sendiri pada biaya bulan lalu) dan pengolahan log menjadi chip kayu (ton kering) dengan produk ikutan kulit kayu; shift tambahan pengolahan log; pungutan hasil hutan atas kayu tebang; jalan hutan sebagai aset tetap yang dikelola engine.

Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; kebijakan ini menerangkan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03, PRD-08, PRD-09, dan PRD-10 (lapis umum dan antarmuka kedua engine sama persis). Kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus kedua engine dan PRD-59, dengan subjudul per engine: pabrik (E3) bernomor K-10 sampai K-38, kebun (E4) bernomor K-110 sampai K-137, dan aliran antar-engine K-140 sampai K-143. Kata "kanal" di lapis umum berarti salah satu dari empat kanal paket (K-140).

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, dan persen ditulis sebagai pecahan. Satuan:
- bibit siap tanam: batang; chip kayu dan kulit kayu: **ton kering**;
- kayu bulat (hasil tebang, persediaan kebun, bahan pabrik) dan jasa angkut dan penimbunan: **m3**;
- media tanam, bahan penolong, pupuk, herbisida dan pestisida: satuan masing-masing; energi: kWh;
- populasi kebun: **pohon**; pohon-hari = pohon × hari; volume per pohon: m3 per pohon;
- luas: hektare; jam untuk jam mesin dan jam orang.

Satuan, pohon, m3, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara: hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, harga bibit, harga wajar, dan tarif adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi pabrik (K-36), varians biaya kohort kebun (K-136), dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dasar pool tunai dan tarif pool pabrik (K-29, K-29a), harga energi proses (K-28), serta dasar pool tunai dan tarif pool kebun (K-129, K-129a).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian (kedua engine), biaya dasar shift tambahan pabrik (K-22a), dan tarif borongan per pohon-hari kebun (K-123a, K-133).
- Tidak diindeks (nilai nominal bulan itu):
  - harga jual chip, kayu bulat, kayu jarangan, dan produk ikutan;
  - harga bahan pabrik (media tanam, jasa angkut dan penimbunan, bahan penolong) dan persen refaksi;
  - harga pupuk, herbisida dan pestisida, dan bibit;
  - harga wajar per m3 dan persen biaya untuk menjual, tarif pungutan hasil hutan, belanja jalan hutan;
  - ongkos kirim, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: volume jual chip (K-10) dan hasil berulang kebun (tidak dipakai). Volume jual bibit dinetralkan sehingga tetap = pohon masuk kebun (K-10). M3 tebang tidak ikut, dan kuantitas transfer kayu tidak menyesuaikan sendiri (K-142);
- SKEN_HARGA: harga jual chip, produk ikutan, kayu bulat ke pembeli log, dan kayu jarangan. Harga transfer kayu dan harga bibit dinetralkan sehingga tetap = harga pokok per m3 kebun dan biaya per bibit bulan lalu (K-10, K-111). Harga wajar tidak ikut;
- SKEN_BAHAN: harga bahan pabrik (K-25; untuk kayu bulat kebun sendiri dinetralkan) dan harga pupuk dan herbisida (K-126). Harga bibit tidak ikut;
- SKEN_ENERGI: harga energi proses (K-28), pool listrik pabrik bagian dasar dan bagian bertarif (K-29, K-29a), dan pool listrik dan air kebun bagian dasar dan bagian bertarif (K-129, K-129a);
- SKEN_UPAH: dasar upah bulanan, tarif jam harian, biaya shift tambahan pabrik, dan upah harian dan borongan kebun (K-51, K-22a, K-33, K-133).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD (pabrik dan kebun) dikonversi dengan kurs bulan itu; di paket ini keduanya kosong. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E3.HARGA_USD, L2.E4.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Kanal, volume, dan pendapatan

Paket ini memakai dua engine dalam satu entitas hutan tanaman industri:
- **Engine pabrik (E3)**, konversi rendemen: pembibitan menghasilkan bibit siap tanam, dan pabrik chip mengolah kayu bulat menjadi chip kayu (ton kering), dengan produk ikutan kulit kayu dan limbah. Kanal miliknya `kebun tanam sendiri` (bibit, kanal internal) dan `pabrik pulp dan pembeli chip`. Engine ini juga memikul pungutan hasil hutan (K-17a) dan mengelola aset jalan hutan (K-17b). Nomor kebijakannya K-10 sampai K-38.
- **Engine kebun (E4)**, kohort biologis: blok tanam muda, blok tanam menengah, dan blok tanam siap tebang. Populasi dihitung dalam **pohon**; volume kayu dalam **m3**. Hasilnya kayu bulat hasil tebang. Kanal miliknya `pabrik chip sendiri` (kanal internal) dan `pembeli log pihak ketiga`. Nomor kebijakannya K-110 sampai K-137.

Ada dua aliran barang antar-engine, keduanya dieliminasi:
- bibit dari pabrik ke kebun, pada biaya per bibit pabrik **bulan lalu**;
- kayu bulat dari kebun ke pabrik chip, pada harga pokok per m3 kebun **bulan itu**.

Aliran antar-engine (lingkup kanal, biaya bersama, harga transfer, eliminasi) ada di K-140 sampai K-143. Kalimat "per kanal" di bagian engine hanya berlaku untuk kanal milik engine itu; kanal milik engine lain bernilai nol di engine ini.

**Urutan hitung yang disarankan** (dasarnya K-141 dan K-142):
1. kuantitas kebun **ketiga bulan**: pohon masuk, mati, dijarangkan, ditebang, populasi, pohon-hari, volume per pohon, dan m3 tebang (K-118 sampai K-123a). Kuantitas ini tidak bergantung pada rupiah;
2. kuantitas pabrik **ketiga bulan**: volume jual bibit (= pohon masuk kebun), volume produksi, satuan masuk tahap, jam mesin dan jam orang, shift tambahan, upah harian pabrik, pemakaian dan pembelian bahan dalam satuan (K-10, K-20 sampai K-26, K-33). Target stok memakai angka bulan berikut, jadi ketiga bulan dihitung dahulu;
3. lalu untuk tiap bulan secara berurutan:
   - biaya SDM dan penyusutan lapis umum bulan itu (bagian H dan I), karena upah harian dan borongan kedua engine serta biaya shift masuk biaya SDM LANGSUNG;
   - biaya kebun sampai harga pokok per m3 kayu (K-124 sampai K-137). Harga bibit yang dipakai adalah biaya per bibit pabrik bulan lalu (K-128);
   - biaya pabrik (K-17a sampai K-37), dengan harga kayu bulat kebun sendiri = harga pokok per m3 kebun bulan itu. Hasilnya, biaya per bibit bulan itu, menjadi harga bibit bulan berikut;
   - lapis umum (bagian F sampai N).

### B.1 Engine pabrik (E3)

**K-10 Volume jual dan harga.** Pendapatan diakui pada bulan produk dikirim. Tidak ada pendapatan diterima di muka, kontrak menurut progres, atau konsinyasi. Hanya dua pasangan produk × kanal yang terisi:
- **Bibit siap tanam ke `kebun tanam sendiri`.**
  - Volume = jumlah pohon masuk semua kohort kebun bulan itu (K-118a), yaitu angka **bruto** sebelum afkir bibit saat tanam. Volume ini ditulis lapis khusus sesudah dibagi (1 + skenario volume), lalu engine mengalikannya lagi dengan (1 + skenario volume). Jadi volume jual bibit tepat sama dengan pohon masuk, berapa pun skenarionya.
  - Harga per bibit = biaya rata-rata per bibit barang jadi pabrik (K-35) **bulan lalu** ÷ (1 + skenario harga), lalu dikali (1 + skenario harga). Jadi harga jual = biaya per bibit bulan lalu. Untuk Januari dipakai saldo pembuka biaya per bibit (1.400).
- **Chip kayu ke `pabrik pulp dan pembeli chip`.** Volume (ton kering) dan harga per ton diisi per bulan. Volume jual = isian × (1 + skenario volume); harga jual = isian × (1 + skenario harga), tanpa PPN, tidak diindeks.

Pendapatan kotor = volume jual × harga jual. Pasangan lain (bibit ke pabrik pulp, chip ke kebun) bernilai nol.
Input: L3.PRD59.VOL_CHIP (mengisi L2.E3.VOL_JUAL chip), L3.PRD59.HARGA_CHIP (mengisi L2.E3.HARGA chip). Volume dan harga bibit adalah rumus lapis khusus tanpa isian. Jangan mengisi L2.E3.VOL_JUAL dan L2.E3.HARGA.
Saldo awal: L2.E3.HPP_UNIT (biaya per bibit Desember 2026; untuk chip tidak dipakai).

**K-11 Potongan mutu.** Persen dari pendapatan kotor, hanya untuk chip ke pabrik pulp. Mengurangi pendapatan dan dasar PPN.
Input: L3.PRD59.POTONGAN_MUTU_CHIP (mengisi L2.E3.DISKON_PCT; jangan mengisi L2.E3.DISKON_PCT).

**K-12 Klaim pelanggan.** Tidak dipakai (persen klaim kosong).
Input: L2.E3.KLAIM_PCT (kosong).

**K-13 Retur.** Retur = persen retur × (pendapatan kotor − potongan mutu), hanya untuk chip ke pabrik pulp. Diakui pada bulan penjualan dan mengurangi pendapatan dan dasar PPN. Barang retur **tidak** kembali ke persediaan, dan beban pokok tetap dihitung dari volume yang dikirim. Tidak ada biaya penanganan retur.
Input: L3.PRD59.RETUR_CHIP (mengisi L2.E3.RETUR_PCT; jangan mengisi L2.E3.RETUR_PCT).

**K-14 Pendapatan neto.** Per produk × kanal = kotor − potongan mutu − klaim − retur. Pendapatan neto per kanal = jumlah atas kedua produk.
- Dasar tagihan (piutang) dan dasar PPN per kanal = pendapatan neto kanal × (1 − porsi penjualan internal kanal itu).
- Porsi penjualan internal kanal `kebun tanam sendiri` = 1 (rumus lapis khusus, bukan isian); kanal pabrik pulp = 0.

Jadi penjualan bibit ke kebun tidak berpiutang dan tidak dikenai PPN keluaran.

**K-15 Penjualan produk ikutan.** Kulit kayu dan limbah terbentuk di pengolahan chip (K-23a) dan dijual dari persediaannya (K-23b).
- Pendapatannya = ton terjual × harga jual × (1 + skenario harga). Disajikan sebagai bagian pendapatan bersih ("penjualan produk sampingan"), dianggap tunai (tanpa piutang), dan dikenai PPN keluaran penuh pada tarif umum.
- Beban olah dan jual produk ikutan = pendapatan produk ikutan × persen biaya jual. Beban ini masuk beban penjualan (K-44), kena PPN masukan, dan masuk utang lain-lain.

Input: L3.PRD59.HARGA_KULIT (mengisi L2.E3.HARGA_IKUTAN; jangan mengisi L2.E3.HARGA_IKUTAN), L2.E3.BIAYA_IKUTAN_PCT.

**K-16 Pendapatan pabrik yang diekspor ke lapis umum.** Pendapatan neto per kanal (K-14), termasuk kanal `kebun tanam sendiri`, dan penjualan produk ikutan (K-15). Penjualan internal pabrik = pendapatan neto kanal `kebun tanam sendiri` × 1; eliminasinya di K-142.

**K-17 Blok engine pabrik yang tidak dipakai bisnis ini.** Netral karena inputnya kosong:
- kontrak menurut progres, cukai dan pita, pajak rokok, PPN berbasis harga eceran;
- cadangan penurunan nilai barang jadi, kemasan beredar dan jaminannya;
- provisi yang dikelola engine (beban, akresi, realisasi);
- harga bahan dalam USD, tarif borongan per tahap dan per produk, bahan kembali ke proses (rework), klaim pelanggan;
- beban penjualan khusus engine;
- hak ambil-atau-bayar bahan: pembayaran, pemakaian, dan bagian hangus semuanya kosong, jadi saldo hak nol. Bila kelak diisi: saldo hak = saldo awal + pembayaran − pemakaian − hangus dan disajikan sebagai aset operasi lain engine (K-95); pembayaran masuk dasar PPN masukan (K-81); pemakaian dan bagian hangus masuk beban pokok pabrik (K-37) dan bukan penyusutan.

Input: L2.E3.NILAI_KONTRAK, L2.E3.PCT_SELESAI, L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.KEMASAN, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.BEBAN_PROVISI, L2.E3.AKRESI_LAIN, L2.E3.REALISASI_PROVISI, L2.E3.HARGA_USD, L2.E3.TARIF_BORONG, L2.E3.TARIF_BORONG_PRODUK, L2.E3.REWORK_PCT, L2.E3.BEBAN_JUAL_LAIN, L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN.
Saldo awal (nol): L2.E3.SALDO_PROVISI_LAIN, L2.E3.SALDO_HAK_BAHAN.

**K-17a Pungutan hasil hutan (blok royalti engine pabrik).** Pungutan dihitung dari kayu yang **ditebang** di kebun, tetapi dibebankan di pabrik.
- Beban pungutan bulan itu = tarif pungutan per m3 × jumlah m3 tebang semua kohort kebun bulan itu (K-121). Yang dipakai adalah m3 tebang **sebelum** susut tebang (K-136a), bukan m3 yang masuk persediaan, dan bukan m3 yang diterima pabrik.
- Beban ini langsung masuk beban pokok penjualan pabrik (K-37) bulan itu. Beban ini **tidak** masuk biaya produksi chip, harga pokok kayu, atau persediaan.
- Pungutan tidak kena PPN masukan dan tidak masuk akrual atau utang lain-lain.
- Saldo utang pungutan akhir bulan = beban pungutan **bulan itu** × hari bayar ÷ hari kalender bulan itu. Saldo ini **tidak** menumpuk dari bulan ke bulan. Yang dibayar tunai bulan itu = saldo awal + beban − saldo akhir. Saldo utang pungutan adalah bagian liabilitas operasi lain engine (K-96).

Input: L3.PRD59.TARIF_PUNGUTAN (lewat rumus lapis khusus mengisi L2.E3.BEBAN_ROYALTI), L3.PRD59.HARI_BAYAR_PUNGUTAN (mengisi L2.E3.HARI_BAYAR_ROYALTI). Jangan mengisi L2.E3.BEBAN_ROYALTI dan L2.E3.HARI_BAYAR_ROYALTI.
Saldo awal: L2.E3.SALDO_UTANG_ROYALTI.

**K-17b Jalan hutan (aset tetap yang dikelola engine pabrik).** Jalan hutan tidak ada di register aset lapis umum; asetnya dikelola engine pabrik.
- Belanja jalan bulan itu dibayar tunai pada bulan itu, tanpa utang. Belanja ini masuk arus kas investasi dan dasar PPN masukan (K-81).
- Deplesi bulan itu = (saldo jalan akhir bulan lalu + belanja jalan bulan itu) ÷ sisa umur jalan bulan itu (bulan). Sisa umur diisi per bulan, **termasuk bulan berjalan**, dan berkurang satu tiap bulan: 90 di Januari, 89 di Februari, 88 di Maret. Pakai angka yang diisi untuk bulan itu apa adanya; jangan dikurangi satu lagi. Belanja bulan itu langsung ikut didepresiasi satu bulan penuh, dengan sisa umur yang sama. Tanpa belanja baru, cara ini memberi deplesi yang sama tiap bulan (garis lurus atas sisa umur); di masukan ini deplesi naik tiap bulan karena ada belanja jalan tiap bulan.
- Saldo jalan akhir = saldo awal + belanja − deplesi. Saldo ini disajikan di jumlah aset sebagai aset tetap engine (K-102), bukan di aset modal kerja.
- Deplesi langsung masuk beban pokok penjualan pabrik (K-37) bulan itu. Deplesi **tidak** masuk pool penyusutan, biaya produksi, atau persediaan, dan **tidak** dibagi porsi bersama. Deplesi ini ikut penyusutan total dan EBITDA (K-101).

Input: L3.PRD59.JALAN_CAPEX (mengisi L2.E3.CAPEX_ASET_LAIN), L3.PRD59.SISA_UMUR_JALAN (lewat rumus lapis khusus mengisi L2.E3.DEPLESI_ASET_LAIN). Jangan mengisi L2.E3.CAPEX_ASET_LAIN dan L2.E3.DEPLESI_ASET_LAIN.
Saldo awal: L2.E3.SALDO_ASET_LAIN.

### B.2 Engine kebun (E4)

Istilah:
- "kohort" = blok tanaman yang dilacak bersama (dimensi `h`);
- "hamparan" = wilayah kerja kebun (dimensi `s`; di engine disebut kandang);
- "bahan kebun" = pupuk serta herbisida dan pestisida (dimensi `m`).

**Populasi** dihitung dalam **pohon**. "Pohon-hari" = pohon × hari (di engine disebut ekor-hari). "Volume per pohon" (di engine disebut bobot) dalam m3 per pohon. Volume kayu dalam **m3** (di engine disebut kg). Pohon, pohon-hari, dan m3 boleh pecahan.

**K-110 Volume jual kayu bulat.** Tidak ada input permintaan: kayu yang dijual adalah pasokan di atas stok target. Volume jual (m3) dihitung di K-136b.
- Volume jual per kanal = volume jual × porsi kanal itu. Porsi kanal diisi per bulan dengan 34 digit dan berjumlah 1; pakai apa adanya, tanpa pembulatan.
- Volume jual per kanal (dipakai K-40) = m3 kayu di kanal itu.

Volume ke kanal `pabrik chip sendiri` adalah kuantitas transfer ke pabrik (K-142).
Input: L3.PRD59.PORSI_KANAL_KAYU (mengisi L2.E4.PORSI_KANAL; jangan mengisi L2.E4.PORSI_KANAL).

**K-111 Harga jual dan pendapatan kotor kebun.** Pendapatan diakui pada bulan kayu dijual atau diserahkan.
- Kanal `pembeli log pihak ketiga`: harga jual daftar per m3 (tanpa PPN, tidak diindeks) diisi per bulan di lapis khusus.
- Kanal `pabrik chip sendiri`: harga transfer = harga pokok rata-rata per m3 kayu **bulan itu** (K-136b) ÷ (1 + skenario harga).
- Harga jual = harga daftar × (1 + skenario harga). Untuk kanal pabrik sendiri, harga jual sesudah skenario tepat sama dengan harga pokok per m3 bulan itu.
- Pendapatan kotor per kanal = volume jual (K-110) × harga jual.

Input: L3.PRD59.HARGA_LOG_LUAR (mengisi L2.E4.HARGA kanal pembeli log). Harga transfer adalah rumus lapis khusus tanpa isian. Jangan mengisi L2.E4.HARGA.

**K-112 Potongan mutu, klaim, dan retur kebun.** Hanya untuk kanal `pembeli log pihak ketiga`:
- potongan mutu = pendapatan kotor × persen potongan;
- retur = (pendapatan kotor − potongan) × persen retur;
- klaim tidak dipakai.

Keduanya diakui pada bulan penjualan dan mengurangi pendapatan, dasar piutang, dan dasar PPN. Retur tidak kembali ke persediaan. Kanal pabrik sendiri tanpa potongan dan retur.
Input: L3.PRD59.POTONGAN_MUTU_LOG (mengisi L2.E4.DISKON_PCT), L3.PRD59.RETUR_LOG (mengisi L2.E4.RETUR_PCT), L2.E4.KLAIM_PCT (kosong). Jangan mengisi L2.E4.DISKON_PCT dan L2.E4.RETUR_PCT.

**K-113 Pendapatan neto kebun.** Per kanal = kotor − potongan − klaim − retur.
- Dasar tagihan (piutang) dan dasar PPN per kanal = pendapatan neto kanal × (1 − porsi penjualan internal kanal itu).
- Porsi penjualan internal kanal `pabrik chip sendiri` = 1 (rumus lapis khusus, bukan isian); kanal pembeli log = 0.

Jadi kanal pabrik sendiri tidak berpiutang dan tidak dikenai PPN.

**K-114 Penjualan kayu jarangan.** Pohon yang dijarangkan (K-119) sebagian dijual.
- Penjualan = pohon dijarangkan bulan itu × volume per pohon **akhir bulan itu** (K-121) × porsi kayu jarangan dijual × harga per m3 × (1 + skenario harga).
- Disajikan sebagai "penjualan produk sampingan" di pendapatan bersih. Penjualan ini tunai (tanpa piutang), kena PPN keluaran penuh, dan tanpa beban pokok tersendiri: biaya pohon yang dijarangkan sudah dibebankan sebagai beban kematian dan penjarangan (K-135 butir 3).
- Di masukan ini hanya blok tanam menengah di Februari yang dijarangkan.

Input: L3.PRD59.PORSI_JUAL_JARANG (mengisi L2.E4.PORSI_AFKIR_JUAL), L3.PRD59.HARGA_JARANG (mengisi L2.E4.HARGA_AFKIR). Jangan mengisi kedua baris L2 itu.

**K-115 Beban penjualan khusus kebun.** Kosong (nol).
Input: L2.E4.BEBAN_JUAL_LAIN (kosong).

**K-116 Pendapatan kebun yang diekspor ke lapis umum.** Ada tiga bagian:
- pendapatan neto per kanal (K-113), termasuk kanal pabrik sendiri;
- penjualan kayu jarangan (K-114), sebagai pendapatan sampingan;
- penjualan internal kebun = pendapatan neto kanal pabrik sendiri × 1, yang dieliminasi di K-142.

**K-117 Blok engine kebun yang tidak dipakai bisnis ini.** Netral karena inputnya kosong:
- hasil berulang (target hasil per pohon-hari dan berat per satuan hasil kosong): kayu hanya keluar lewat tebang;
- porsi populasi menghasilkan kosong, sehingga pohon-hari produktif nol dan **amortisasi aset biologis nol** di semua kohort (K-135 butir 6);
- kemitraan plasma (K-135b), harga bahan dalam USD, klaim kebun;
- penanda pakan (hanya membentuk rasio konversi pakan, memo).

Input: L2.E4.HASIL_EKOR_HARI, L2.E4.BERAT_HASIL, L2.E4.PORSI_PRODUKTIF, L2.E4.HARGA_USD, L2.E4.TANDA_PAKAN, L2.E4.FCR_AKTUAL.

---

## C. Kapasitas dan proses pabrik (E3); populasi, pertumbuhan, dan tebang kebun (E4)

### C.1 Engine pabrik (E3): tahap, rute, rendemen, shift, dan rencana produksi

**K-20 Jam tersedia (shift dasar).** Jam tersedia per tahap = hari kerja (K-05) × jumlah shift × jam olah per shift × jumlah lini × (1 − persen waktu henti tahap itu).
Input: L3.PRD59.SHIFT_TAHAP, L3.PRD59.JAM_SHIFT_TAHAP, L3.PRD59.LINI_TAHAP, L3.PRD59.HENTI_TAHAP (masing-masing mengisi L2.E3.SHIFT, L2.E3.JAM_SHIFT, L2.E3.LINI, L2.E3.HENTI_PCT; jangan mengisi keempat baris L2 itu).
Input yang hanya dipakai pembanding kapasitas dan cek jumlah orang (tidak memengaruhi laporan): L3.PRD59.KAP_JAM_TAHAP (mengisi L2.E3.KAP_JAM), L3.PRD59.ORANG_TAHAP (mengisi L2.E3.ORANG_PER_LINI), L2.E3.HC_HARIAN.

**K-21 Rute dan rendemen.** Dua tahap, dengan urutan tetap: (1) `pembibitan`, (2) `pengolahan log menjadi chip`.
- Bibit siap tanam hanya melewati pembibitan; rendemennya = bibit jadi ÷ bibit (benih) masuk.
- Chip kayu hanya melewati pengolahan log; rendemennya = ton chip keluar ÷ ton bahan masuk tahap.

Tahap yang tidak dilalui ditandai "tidak melalui tahap" = YA (bibit di pengolahan log, chip di pembibitan). Di tahap itu produk tidak masuk: satuan masuk, jam mesin, jam orang, energi, dan produk ikutan semuanya nol, dan rendemennya dianggap 1.

Karena tiap produk hanya punya satu tahap:
- satuan masuk tahap = **input produksi** = volume produksi (K-23) ÷ rendemen tahap itu;
- satuan keluar tahap = volume produksi.

Rendemen **tidak** dikurangi porsi produk ikutan. Selisih 1 − rendemen − porsi produk ikutan adalah susut tak terpakai (memo).
Input: L3.PRD59.REND_BIBIT, L3.PRD59.REND_CHIP (mengisi L2.E3.REND_PCT; jangan mengisi L2.E3.REND_PCT), L2.E3.TIDAK_LEWAT.

**K-22 Jam mesin, jam orang, utilisasi.**
- Jam mesin per tahap = satuan **masuk** tahap × jam mesin per satuan masuk. Jam orang per tahap dihitung dengan cara yang sama.
- Jam mesin dan jam orang per produk = jumlah atas kedua tahap (praktis: tahap rutenya saja).
- Utilisasi tahap = jam mesin ÷ jam tersedia **shift dasar** (K-20); boleh di atas 1; tahap dengan jam tersedia nol berutilisasi nol.
- Utilisasi penentu = utilisasi tertinggi di antara kedua tahap.

Di masukan ini tahap penentu adalah pengolahan log di ketiga bulan. Utilisasi Maret di atas 1; shift tambahan (K-22a) **tidak** menurunkan utilisasi ini.
Input: L3.PRD59.JAM_MESIN_UNIT_L3 (mengisi L2.E3.JAM_MESIN_UNIT), L3.PRD59.JAM_ORANG_UNIT_L3 (mengisi L2.E3.JAM_ORANG_UNIT). Jangan mengisi kedua baris L2 itu.

**K-22a Shift tambahan pabrik.** Engine pabrik punya blok shift cadangan, dan di masukan ini blok itu terisi untuk pengolahan log (satu shift cadangan, biaya dasar per shift diisi). Per tahap, tiap bulan:
1. Jam satu shift = hari kerja × jam olah per shift × jumlah lini × (1 − persen waktu henti).
2. Kekurangan jam = jam mesin − jam tersedia shift dasar, minimal nol.
3. Shift dibuka = min(shift cadangan; kekurangan jam ÷ jam satu shift, **dibulatkan ke atas** ke bilangan bulat). Bila shift cadangan kosong atau jam satu shift nol, shift dibuka = 0. Kekurangan sekecil apa pun membuka satu shift penuh.
4. Biaya shift = shift dibuka × biaya dasar per shift × indeks upah × (1 + skenario upah).

Di masukan ini kekurangan jam hanya ada di Maret (pengolahan log), sehingga satu shift dibuka.

Biaya shift masuk upah harian kelompok LANGSUNG di lapis umum (K-52), lalu ikut biaya SDM LANGSUNG yang dibagi ke kedua engine (K-141). Biaya ini **tidak** masuk upah harian pabrik (K-33), tidak masuk pool, dan tidak dibebankan langsung ke tahap atau produk.

Jam tersedia untuk utilisasi dan faktor serap (K-31) tetap jam shift dasar. Kebutuhan operator per tahap = orang per lini × lini × (shift dasar + shift dibuka); angka ini hanya untuk cek jumlah orang (memo).
Input: L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR.

**K-23 Rencana barang jadi.** Per produk (bibit dalam batang, chip dalam ton kering):
- target stok akhir = volume jual produk itu **bulan berikut** (semua kanal, K-03) × hari stok barang jadi ÷ hari kalender **bulan itu**. Untuk bibit, volume jual bulan berikut = pohon masuk kebun bulan berikut (K-10);
- satuan diafkir = stok barang jadi awal bulan × persen afkir bibit di pembibitan. Persen ini hanya diisi untuk bibit; chip nol;
- volume produksi = volume jual + target stok akhir + satuan diafkir − stok awal, minimal nol;
- stok akhir = stok awal + produksi − jual − diafkir.

Input: L3.PRD59.DIO_PRODUK_E3 (mengisi L2.E3.DIO_JADI), L3.PRD59.AFKIR_BIBIT_NURSERY (mengisi L2.E3.PENGHAPUSAN_PCT). Jangan mengisi L2.E3.DIO_JADI dan L2.E3.PENGHAPUSAN_PCT.
Saldo awal: L2.E3.STOK_JADI_UNIT.

**K-23a Produk ikutan terbentuk dan kreditnya.** Kulit kayu dan limbah (ton) = ton **masuk** pengolahan log untuk chip × porsi kulit per ton masuk. Bibit tidak menghasilkan produk ikutan.
- Nilai realisasi neto (NRV) per ton = harga jual produk ikutan × (1 + skenario harga) × (1 − persen biaya jual).
- Produk ikutan masuk persediaannya pada NRV: nilai masuk = ton terbentuk × NRV.
- Jumlah yang sama **mengurangi** biaya produksi chip: kredit produk ikutan = ton terbentuk × NRV.

Input: L3.PRD59.KOEF_KULIT (mengisi L2.E3.KOEF_IKUTAN; jangan mengisi L2.E3.KOEF_IKUTAN).

**K-23b Persediaan dan penjualan produk ikutan.**
- target stok akhir (ton) = ton terbentuk **bulan berikut** (K-03) × hari stok produk ikutan ÷ hari kalender bulan itu;
- ton terjual = max(0; stok awal + ton terbentuk − target stok akhir);
- stok akhir = stok awal + terbentuk − terjual;
- nilai rata-rata per ton = (saldo Rp awal + nilai masuk bulan itu) ÷ (stok awal + ton terbentuk); nol bila pembaginya nol;
- beban pokok produk ikutan = ton terjual × nilai rata-rata; masuk beban pokok penjualan (K-37);
- saldo akhir Rp = saldo awal + nilai masuk − beban pokok produk ikutan.

Pendapatannya (K-15) memakai harga jual penuh, bukan NRV.
Input: L2.E3.DIO_IKUTAN.
Saldo awal: L2.E3.STOK_IKUTAN_UNIT, L2.E3.SALDO_IKUTAN.

### C.2 Engine kebun (E4): populasi, pertumbuhan, tebang, dan kapasitas hamparan

**K-118 Kohort dan hamparan.** Tiap kohort ditempatkan di satu hamparan, diisi sebagai teks nama anggota hamparan (ejaan persis seperti di `anggota.csv`):
- blok tanam muda dan blok tanam menengah di `hamparan tanam dan pemeliharaan`;
- blok tanam siap tebang di `hamparan tebang`.

Penempatan dipakai untuk tiga hitungan per hamparan: pohon-hari terisi dan utilisasi (K-123), jam orang dan jam kurang (K-123a), serta upah borongan per pohon-hari (K-123a, K-133). Semua hitungan lain per kohort.
Input: L3.PRD59.HAMPARAN_BLOK (mengisi L2.E4.KANDANG_H; jangan mengisi L2.E4.KANDANG_H).

**K-118a Pohon masuk (tanam dan sulam).** Pohon masuk kohort bulan itu = luas ditanam bulan itu (ha) × pohon per ha × (1 + persen sulam).
- Di masukan ini hanya blok tanam muda yang ditanami, setiap bulan.
- Pohon masuk ini angka **bruto**: termasuk bibit yang mati saat tanam (K-119).

Pohon per ha juga dipakai jam orang per pohon-hari (K-123a). Luas blok (ha) diisi per kohort per bulan; luas ini basis alokasi pool 3 dan 5 kebun (K-129) dan memo per ha, dan **tidak** menghitung populasi. Luas blok tanam muda naik mengikuti luas tanam; luas blok siap tebang turun.
Input: L3.PRD59.LUAS_TANAM, L3.PRD59.POKOK_HA, L3.PRD59.SULAM_PCT (hasilnya mengisi L2.E4.MASUK; jangan mengisi L2.E4.MASUK), L3.PRD59.LUAS_BLOK (mengisi L2.E4.LUAS_H; jangan mengisi L2.E4.LUAS_H).

**K-119 Mutasi populasi.** Per kohort, berurutan:
1. Bibit mati saat tanam = pohon masuk × persen afkir bibit saat tanam.
2. Populasi tersedia = populasi akhir bulan lalu + pohon masuk × (1 − persen afkir bibit saat tanam).
3. Pohon mati = bibit mati saat tanam + populasi tersedia × persen mati bulanan.
4. Pohon dijarangkan = populasi tersedia × persen penjarangan bulan itu.
5. Sisa hidup = populasi tersedia × (1 − persen mati − persen penjarangan).
6. Pohon ditebang = sisa hidup × porsi tebang bulan itu. Hanya blok siap tebang yang punya porsi tebang.
7. Populasi akhir = populasi akhir bulan lalu + pohon masuk (bruto) − pohon mati (butir 3) − pohon dijarangkan − pohon ditebang.

Persen afkir bibit saat tanam hanya diisi untuk blok tanam muda. Penjarangan hanya ada di blok menengah, di Februari. Tebang adalah keluarnya pohon dari kohort; tidak ada regenerasi atau trubusan.
Input: L3.PRD59.AFKIR_BIBIT_PCT (mengisi L2.E4.MATI_TIBA_PCT), L3.PRD59.MORT_POHON (mengisi L2.E4.MORT_PCT), L3.PRD59.PENJARANGAN (mengisi L2.E4.CULL_PCT), L3.PRD59.PORSI_PANEN_BLOK (mengisi L2.E4.PORSI_PANEN). Jangan mengisi keempat baris L2 itu.
Saldo awal: L2.E4.POP per kohort. L2.E4.MASUK_KUM dan L2.E4.KELUAR_KUM hanya membentuk deplesi kumulatif dan persen hidup (memo).

**K-120 Pohon-hari.** Per kohort: pohon-hari terisi = [populasi akhir bulan lalu + (pohon masuk − pohon mati − dijarangkan − ditebang) × porsi bulan] × hari kalender.
- Porsi bulan adalah satu angka per kohort untuk seluruh mutasi bersih bulan itu; di masukan ini 0,5 untuk ketiga kohort.
- Pohon-hari **tidak** memakai hari kerja.
- Pohon-hari produktif = 0 di semua kohort (K-117).

Input: L3.PRD59.PORSI_BULAN_BLOK (mengisi L2.E4.PORSI_BULAN; jangan mengisi L2.E4.PORSI_BULAN).

**K-121 Umur, volume per pohon, volume tegakan, dan m3 tebang.** Dihitung per kohort pada akhir bulan, dengan dua keadaan:
- **Bulan tanpa pohon masuk:** umur = umur akhir bulan lalu + hari kalender; volume per pohon = volume per pohon akhir bulan lalu + riap per pohon per hari × hari kalender.
- **Bulan dengan pohon masuk** (berapa pun jumlahnya): umur = umur saat tanam + hari kalender × porsi bulan; volume per pohon = volume per pohon saat tanam + riap × hari kalender × porsi bulan.

Pada keadaan kedua, umur dan volume pohon lama **tidak** dirata-ratakan: seluruh kohort memakai angka pohon baru. Blok tanam muda ditanami setiap bulan, jadi umur dan volume per pohonnya tidak bertambah dari bulan ke bulan. Ini rumus apa adanya.

Turunannya:
- volume tegakan (m3) = populasi akhir × volume per pohon akhir bulan. Angka ini dasar nilai wajar (K-135a);
- m3 tebang = pohon ditebang × volume per pohon **akhir bulan itu**, bukan volume awal atau tengah bulan.

Input: L3.PRD59.UMUR_TANAM (mengisi L2.E4.UMUR_MASUK), L3.PRD59.BOBOT_AWAL (mengisi L2.E4.BOBOT_MASUK), L3.PRD59.RIAP_POHON (mengisi L2.E4.ADG). Jangan mengisi ketiga baris L2 itu.
Saldo awal: L2.E4.UMUR, L2.E4.BOBOT per kohort; L2.E4.KG_HIDUP (volume tegakan Desember 2026) dan L2.E4.HASIL_KG_KUM (memo).

**K-122 Keluaran kohort.** Tidak ada hasil berulang (K-117). Keluaran kohort (m3) = m3 tebang (K-121). Keluaran ini basis alokasi pool 8 kebun (K-129). Hanya blok siap tebang yang punya keluaran.

**K-122a Shift tambahan kebun.** Engine kebun **tidak punya** blok shift tambahan. Kekurangan jam pekerja bulanan ditutup pekerja harian per jam (K-123a, K-133), tanpa jenjang dan tanpa pembulatan.

**K-123 Kapasitas dan utilisasi hamparan.**
- Kapasitas pohon-hari hamparan = jumlah hamparan × pohon per hamparan × (hari kalender − hari hamparan kosong). Hari kosong hanya diisi untuk hamparan tebang di Februari (2 hari, musim hujan).
- Pohon-hari terisi hamparan = jumlah pohon-hari terisi kohort di hamparan itu.
- Utilisasi rata-rata = jumlah pohon-hari terisi semua hamparan ÷ jumlah kapasitas semua hamparan. Ini rasio dua jumlah, bukan rata-rata utilisasi per hamparan.

Input: L3.PRD59.JML_HAMPARAN (mengisi L2.E4.JML_KANDANG), L3.PRD59.POHON_HAMPARAN (mengisi L2.E4.KAP_EKOR), L2.E4.HARI_KOSONG. Jangan mengisi L2.E4.JML_KANDANG dan L2.E4.KAP_EKOR.

**K-123a Jam orang, jam kurang, dan tarif borongan per pohon-hari.**
1. Jam orang per pohon-hari kohort = hari kerja per ha per tahun × jam per hari kerja ÷ pohon per ha ÷ 12 ÷ hari kalender bulan itu (nol bila pohon per ha kosong).
2. Jam orang kohort = pohon-hari terisi × jam orang per pohon-hari. Jam orang dibutuhkan hamparan = jumlah atas kohort di hamparan itu.
3. Kebutuhan pekerja bulanan hamparan = jumlah hamparan × pekerja per hamparan. Jam orang tersedia = kebutuhan itu × jam kerja per orang per hari × **hari kerja** (K-05).
4. Jam kurang hamparan = jam dibutuhkan − jam tersedia, **minimal nol**, dihitung per hamparan. Kelebihan jam di satu hamparan tidak menutup kekurangan hamparan lain. Di masukan ini jam kurang nol di kedua hamparan dan ketiga bulan.
5. Tarif upah borongan per pohon-hari diisi langsung per hamparan, pada harga Desember 2026:
   - hamparan tanam dan pemeliharaan: borongan tanam dan rawat;
   - hamparan tebang: borongan tebang.
   Indeks upah dikalikan di K-133.

Jumlah pekerja harian hanya dipakai cek kecukupan pekerja (memo).
Input: L3.PRD59.HK_HA_TAHUN, L3.PRD59.JAM_PER_HK (lewat butir 1 mengisi L2.E4.JAM_ORANG_EKOR_HARI; jangan mengisi L2.E4.JAM_ORANG_EKOR_HARI), L3.PRD59.PEKERJA_HAMPARAN (mengisi L2.E4.ORANG_PER_KANDANG), L3.PRD59.JAM_ORANG_HAMPARAN (mengisi L2.E4.JAM_ORANG_HARI), L3.PRD59.TARIF_BORONG (mengisi L2.E4.TARIF_UPAH_EKOR), L2.E4.HC_HARIAN. Jangan mengisi L2.E4.ORANG_PER_KANDANG, L2.E4.JAM_ORANG_HARI, dan L2.E4.TARIF_UPAH_EKOR.

---

## D. Bahan dan energi

### D.1 Engine pabrik (E3): bahan dan energi proses

**K-24 Pemakaian bahan pabrik.** Dua jalur, dijumlahkan per produk × bahan, lalu dikali (1 + persen selisih pemakaian bahan itu):
- **Jalur masuk** = input produksi (satuan masuk tahap, K-21) × pemakaian per satuan input. Hanya untuk chip:
  - kayu bulat kebun sendiri: m3 per ton input chip;
  - jasa angkut dan penimbunan kayu: angka per ton yang **sama** dengan kayu bulat (rumus lapis khusus), jadi m3 jasa angkut = m3 kayu bulat sebelum selisih pemakaian.
- **Jalur keluar** = volume produksi (barang jadi, K-23) × pemakaian per satuan barang jadi:
  - media tanam dan bahan bibit: per batang bibit jadi;
  - bahan penolong pabrik chip: per ton chip jadi.

Selisih pemakaian: media tanam 2% dan bahan penolong 1%; kayu bulat dan jasa angkut kosong. Pemakaian per bahan = jumlah atas produk.
Input: L3.PRD59.RESEP_LOG (mengisi L2.E3.RESEP_MASUK kayu bulat, dan lewat rumus lapis khusus jasa angkut), L3.PRD59.RESEP_MEDIA, L3.PRD59.RESEP_PENOLONG (mengisi L2.E3.RESEP_KELUAR), L2.E3.SELISIH_PAKAI. Jangan mengisi L2.E3.RESEP_MASUK dan L2.E3.RESEP_KELUAR.

**K-25 Harga bahan pabrik.** Harga beli per satuan (tanpa PPN, tidak diindeks):
- kayu bulat kebun sendiri: harga pokok per m3 kayu kebun bulan itu (K-136b), lewat harga transfer (K-142);
- media tanam, jasa angkut dan penimbunan, bahan penolong: harga per satuan yang diisi.

Harga bahan = harga beli ÷ (1 − refaksi bahan itu) × (1 + skenario bahan); nol bila (1 − refaksi) nol.
- Refaksi diisi hanya untuk kayu bulat kebun sendiri (2%).
- Satuan pemakaian, pembelian, dan stok adalah satuan **bersih**.
- Untuk kayu bulat kebun sendiri, harga yang dikirim lapis khusus sudah dikali (1 − refaksi) dan dibagi (1 + skenario bahan). Jadi harga bahan kayu bulat = harga pokok per m3 kebun, tidak terpengaruh refaksi dan skenario.

Input: L3.PRD59.HARGA_MEDIA, L3.PRD59.HARGA_ANGKUT, L3.PRD59.HARGA_PENOLONG (mengisi L2.E3.HARGA_LOKAL; harga kayu bulat lewat rumus lapis khusus; jangan mengisi L2.E3.HARGA_LOKAL), L2.E3.REFAKSI_PCT.

**K-26 Pembelian bahan pabrik.** Per bahan:
- target stok akhir = pemakaian bahan **bulan berikut** (K-03) × hari stok bahan ÷ hari kalender bulan itu;
- pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol;
- pembelian (Rp) = pembelian satuan × harga bahan bulan itu (K-25).

Hari stok jasa angkut nol, jadi pembeliannya = pemakaiannya. Kayu bulat kebun sendiri punya hari stok 3.
Input: L3.PRD59.DIO_KAYU_PABRIK (mengisi L2.E3.DIO_BAHAN untuk keempat bahan; jangan mengisi L2.E3.DIO_BAHAN).

**K-27 Metode biaya bahan pabrik: rata-rata tertimbang bulanan.** Per bahan:
- harga rata-rata = (saldo Rp awal + pembelian Rp) ÷ (stok awal + pembelian satuan); nol bila pembaginya nol;
- pemakaian Rp = pemakaian satuan × harga rata-rata;
- saldo akhir Rp = saldo awal + pembelian − pemakaian;
- biaya bahan per produk = pemakaian produk itu × harga rata-rata bahan.

Saldo awal: L2.E3.STOK_UNIT, L2.E3.SALDO_BAHAN.

**K-28 Energi proses.** Dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool. Energi = ton **masuk** pengolahan log untuk chip × pemakaian listrik dan solar per ton masuk × harga energi × indeks inflasi × (1 + skenario energi). Bibit tidak memakai energi proses.
Input: L3.PRD59.LISTRIK_UNIT (mengisi L2.E3.ENERGI_UNIT), L3.PRD59.HARGA_ENERGI_CHIP (mengisi L2.E3.HARGA_ENERGI). Jangan mengisi L2.E3.ENERGI_UNIT dan L2.E3.HARGA_ENERGI.

### D.2 Engine kebun (E4): pupuk, herbisida dan pestisida, dan bibit

**K-124 Pemakaian bahan per pohon-hari.** Per kohort × bahan: pemakaian per pohon-hari = dosis per pohon per tahun ÷ 12 ÷ hari kalender **bulan itu**.
Input: L3.PRD59.DOSIS_TAHUN (lewat rumus ini mengisi L2.E4.KONS_EKOR_HARI; jangan mengisi L2.E4.KONS_EKOR_HARI).

**K-125 Pemakaian bahan kebun.** Per kohort × bahan:
- pemakaian standar = pohon-hari terisi (K-120) × pemakaian per pohon-hari + pohon masuk (bruto, K-118a) × dosis saat tanam per pohon;
- pemakaian rencana = pemakaian standar × (1 + persen selisih pemakaian bahan itu). Selisih pemakaian hanya diisi untuk pupuk (2%).

Dosis saat tanam hanya diisi untuk blok tanam muda. Pemakaian per bahan = jumlah pemakaian rencana semua kohort.
Input: L3.PRD59.DOSIS_TANAM (mengisi L2.E4.DOSIS_MASUK; jangan mengisi L2.E4.DOSIS_MASUK), L2.E4.SELISIH_PAKAI.

**K-126 Harga, pembelian, dan stok bahan kebun.** Per bahan:
- harga bahan = harga beli × (1 + skenario bahan), tanpa PPN, tidak diindeks (harga pupuk naik di Maret);
- target stok akhir = pemakaian **bulan berikut** (K-03) × hari stok ÷ hari kalender bulan itu;
- unit dibeli = pemakaian + target stok akhir − stok awal, minimal nol;
- stok akhir = stok awal + unit dibeli − pemakaian;
- nilai pembelian = unit dibeli × harga bahan.

Karena target stok memakai pemakaian bulan berikut, hitung dahulu populasi dan pohon-hari ketiga bulan.
Input: L3.PRD59.HARGA_PUPUK, L3.PRD59.HARGA_HERBISIDA (mengisi L2.E4.HARGA_LOKAL), L3.PRD59.DIO_BAHAN_KEBUN (mengisi L2.E4.DIO_BAHAN). Jangan mengisi L2.E4.HARGA_LOKAL dan L2.E4.DIO_BAHAN.
Saldo awal: L2.E4.STOK_UNIT.

**K-127 Persediaan bahan kebun: rata-rata tertimbang bulanan.** Per bahan:
- harga rata-rata = (saldo Rp awal + nilai pembelian) ÷ (stok awal + unit dibeli); nol bila pembaginya nol;
- nilai bahan dipakai = pemakaian × harga rata-rata;
- saldo akhir Rp = saldo awal + pembelian − pemakaian;
- biaya bahan per kohort = jumlah atas bahan dari (pemakaian rencana kohort itu × harga rata-rata bahan).

Saldo awal: L2.E4.SALDO_BAHAN.

**K-128 Bibit.** Pembelian bibit per kohort = pohon masuk (bruto, K-118a) × harga bibit.
- Harga bibit = biaya rata-rata per bibit barang jadi pabrik **bulan lalu** (K-35); untuk Januari saldo pembuka 1.400 (K-10). Harga ini rumus lapis khusus, tanpa isian.
- Pembelian bibit tidak diindeks dan tidak terkena skenario.
- Pembelian bibit langsung menambah aset biologis (K-135), tidak lewat persediaan bahan kebun.
- Bersama pembelian bahan kebun (K-126), pembelian bibit adalah "pembelian kebun" yang dipakai PPN masukan (K-81) dan utang usaha (K-91), sesudah dikurangi penjualan internal (K-142).

Input: tidak ada isian; harga bibit adalah rumus lapis khusus yang mengisi L2.E4.HARGA_MASUK. Jangan mengisi L2.E4.HARGA_MASUK.

---

## E. Pool biaya, aset biologis, beban pokok, dan aliran antar-engine

### E.1 Engine pabrik (E3): upah langsung, overhead pabrik, dan beban pokok

**K-29 Pool overhead pabrik.** Sepuluh pool (nama anggota `g` pabrik sesuai urutan), dengan sifat dan basis alokasi:

| No | Pool | Isi | Sifat | Basis alokasi ke produk |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM TIDAK_LANGSUNG (K-58) × porsi bersama pabrik | SEMI | jam orang |
| 2 | staf pabrik | Biaya SDM STAF_PABRIK × porsi bersama pabrik | TETAP | jam orang |
| 3 | penyusutan kebun dan pabrik | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK × porsi bersama pabrik | TETAP | jam mesin |
| 4 | listrik pabrik | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam mesin |
| 5 | air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 6 | pemeliharaan alat | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 7 | pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas per produk |
| 8 | rumah tangga, izin, dan keamanan | (Iuran izin + keamanan pabrik) × indeks inflasi | TETAP | jam orang |
| 9 | mutu dan uji kadar air | Dasar × indeks inflasi | TETAP | volume produksi (batang bibit dan ton chip dijumlah apa adanya) |
| 10 | asuransi pabrik | Dasar × indeks inflasi | TETAP | jam mesin |

Porsi biaya bersama pabrik = 0,15 (K-141). Jam orang dan jam mesin per produk menurut K-22, volume produksi menurut K-23. Basis volume produksi pool 9 menjumlah batang bibit dengan ton chip, sehingga hampir seluruh pool 9 jatuh ke bibit.
Input: L3.PRD59.LISTRIK_PABRIK (mengisi L2.E3.POOL_LISTRIK_DASAR), L2.E3.POOL_AIR_DASAR, L3.PRD59.PEML_ALAT_CHIP (mengisi L2.E3.POOL_PEML_MESIN_DASAR), L2.E3.POOL_PEML_BANG_DASAR, L3.PRD59.IURAN_IZIN dan L3.PRD59.KEAMANAN_PABRIK (jumlahnya mengisi L2.E3.POOL_RT_PABRIK_DASAR), L3.PRD59.MUTU_UKUR (mengisi L2.E3.POOL_MUTU_DASAR), L3.PRD59.ASURANSI_PABRIK (mengisi L2.E3.POOL_ASURANSI_PABRIK_DASAR), L2.E3.LUAS_PRODUK. Jangan mengisi kelima baris dasar L2 yang diisi lapis khusus. Porsi bersama: K-141.

**K-29a Bagian pool pabrik yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per **jam mesin**, pada harga Desember 2026; ketiganya diisi.
- Bagian mengikuti kegiatan = tarif × jumlah jam mesin semua produk bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk, seluruhnya variabel, tanpa faktor serap.

Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap pabrik.** Bagian variabel pool = nilai pool (pool 4–6: bagian dasar saja) × porsi variabel pool itu; sisanya tetap. Porsi variabel diisi untuk SDM tidak langsung (0,2), listrik pabrik (0,5), pemeliharaan alat (0,4), serta mutu dan uji kadar air (0,3). Pool lain, termasuk air dan utilitas, seluruhnya tetap.
Input: L2.E3.POOL_VAR_PCT.

**K-31 Kapasitas normal pabrik dan beban kapasitas menganggur (PSAK 202).**
- Faktor serap = min(1; utilisasi penentu (K-22) ÷ utilisasi kapasitas normal).
- Bagian tetap yang diserap produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap langsung menjadi "Beban kapasitas menganggur" di beban pokok penjualan bulan itu.
- Bila jumlah basis suatu pool atas semua produk nol, bagian variabel dan bagian tetap terserap pool itu juga masuk beban kapasitas menganggur (tidak terjadi di masukan ini).

Di masukan ini faktor serap di bawah 1 hanya di Februari (musim hujan). Di Maret utilisasi penentu di atas 1, jadi faktor serap 1.
Input: L3.PRD59.KAP_NORMAL_E3 (mengisi L2.E3.KAP_NORMAL; jangan mengisi L2.E3.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead pabrik.**
1. Kumpulkan sepuluh pool (K-29; pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk.
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a). Hasilnya **overhead per produk**.

Tidak ada alokasi bertahap antarpool. Energi proses, upah langsung, pungutan hasil hutan, dan deplesi jalan tidak masuk pool.

**K-33 Upah langsung pabrik.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58) × porsi biaya bersama pabrik (0,15) dialokasikan ke produk menurut porsi jam orang produk terhadap jumlah jam orang semua produk. Biaya SDM LANGSUNG itu sudah memuat upah harian kedua engine dan biaya shift (K-52). Tidak ada penelusuran per tahap, dan tidak terkena faktor serap.

**Upah harian pabrik** (pos rinci L2.E3.UPAH_VARIABEL) = jam orang di tahap berbasis JAM × tarif jam harian × indeks upah × (1 + skenario upah).
- Basis upah tahap diisi sebagai atribut anggota tahap: JAM di pengolahan log, BULANAN di pembibitan. Tidak ada tahap BORONG.
- Pos ini **tidak** memuat biaya shift tambahan (K-22a) dan **tidak** memuat upah harian dan borongan kebun (K-133). Keduanya baru ditambahkan di upah harian lapis umum (K-52).

Input: L2.E3.BASIS_UPAH (atribut anggota `s` pabrik), L1.9.TARIF_JAM_HARIAN.

**K-34 Biaya produksi dan barang dalam proses.** Per produk:
- biaya konversi bulan itu = upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32); tidak termasuk bahan dan beban kapasitas menganggur. Angka ini juga menjadi bagian pabrik di akun TB `BIAYA_DISERAP` (O.2);
- biaya produksi bulan itu = biaya bahan (K-27) + biaya konversi − kredit produk ikutan (K-23a);
- saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari WIP produk ÷ hari kalender bulan itu. WIP tidak dilacak dalam satuan;
- biaya selesai = biaya produksi + WIP awal − WIP akhir (− varians, nol pada bulan BP).

Input: L3.PRD59.HARI_WIP_E3 (mengisi L2.E3.HARI_WIP; jangan mengisi L2.E3.HARI_WIP).
Saldo awal: L2.E3.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Per produk:
- biaya per satuan = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal + volume produksi); nol bila pembaginya nol;
- beban pokok produk = volume jual (semua kanal) × biaya per satuan;
- beban afkir = satuan diafkir (K-23) × biaya per satuan, ke beban pokok penjualan;
- saldo akhir = saldo awal + biaya selesai − beban pokok − beban afkir.

Biaya per bibit bulan itu menjadi harga jual bibit ke kebun bulan **berikut** (K-10, K-128).
Saldo awal: L2.E3.SALDO_JADI.

**K-36 Varians produksi pabrik.** Pada bulan BP varians nol.
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR (kosong pada bulan BP).

**K-37 Beban pokok penjualan pabrik.** Jumlah dari:
- beban pokok produk dan beban afkir semua produk (K-35), termasuk beban pokok bibit yang diserahkan ke kebun;
- \+ beban kapasitas menganggur (K-31);
- \+ beban pokok produk ikutan terjual (K-23b);
- \+ deplesi jalan hutan (K-17b);
- \+ beban pungutan hasil hutan (K-17a);
- \+ varians (nol) + pos blok yang tidak dipakai (nol, K-17).

Biaya kayu bulat kebun sendiri di dalamnya dinilai pada harga transfer (= harga pokok kebun, K-142).

**K-38 Pos memo pabrik.** Hal berikut hanya memo dan tidak memengaruhi laporan:
- rendemen chip, biaya dan margin per m3 kayu, pungutan per m3, iuran per m3, jalan per m3;
- utilisasi, kapasitas input per bulan, kebutuhan operator, susut per tahap;
- cek kapasitas per tahap, cek jam orang, cek rendemen, cek massa, cek tiket chip, dan cek pendapatan.

Cek kapasitas dan cek jam orang tidak mengenal shift tambahan dengan cara yang sama, jadi angkanya di Maret jangan dipakai untuk menghitung uang.

### E.2 Engine kebun (E4): upah langsung, overhead kebun, aset biologis, dan beban pokok

**K-129 Pool biaya kebun.** Sembilan pool (nama anggota `g` kebun sesuai urutan). "Tujuan PABRIK" dan kelompok SDM pabrik di lapis umum dibagi ke kebun dengan porsi biaya bersama kebun 0,85 (K-141).

| No | Pool | Isi | Sifat | Basis alokasi ke kohort |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM TIDAK_LANGSUNG × porsi bersama kebun | SEMI | jam orang kohort (K-123a) |
| 2 | staf kebun | Biaya SDM STAF_PABRIK × porsi bersama kebun | TETAP | jam orang kohort |
| 3 | penyusutan kebun dan pabrik | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK × porsi bersama kebun | TETAP | luas blok (ha, K-118a) |
| 4 | listrik dan air kebun | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | pohon-hari terisi kohort |
| 5 | pemeliharaan jalan dan alat kebun | Dasar × indeks inflasi | TETAP | luas blok (ha) |
| 6 | perlindungan hutan | Bagian dasar: dasar × indeks inflasi | SEMI | pohon-hari terisi kohort |
| 7 | kamp dan logistik | Dasar × indeks inflasi | TETAP | jam orang kohort |
| 8 | inventarisasi dan plot ukur | Dasar × indeks inflasi | TETAP | keluaran kohort (m3 tebang, K-122) |
| 9 | asuransi tanaman | Dasar × indeks inflasi | TETAP | pohon-hari terisi kohort |

Pool 8 seluruhnya jatuh ke blok siap tebang, satu-satunya kohort dengan keluaran.
Input: L2.E4.POOL_LISTRIK_DASAR, L2.E4.POOL_PEML_KDG_DASAR, L3.PRD59.LINDUNG_HUTAN (mengisi L2.E4.POOL_SANITASI_DASAR), L3.PRD59.KAMP_LOGISTIK (mengisi L2.E4.POOL_RT_FARM_DASAR), L3.PRD59.UKUR_PLOT (mengisi L2.E4.POOL_LAB_KESEHATAN_DASAR), L3.PRD59.ASURANSI_TANAMAN (mengisi L2.E4.POOL_ASURANSI_TERNAK_DASAR). Jangan mengisi keempat baris dasar L2 yang diisi lapis khusus. Luas: K-118a; porsi bersama: K-141.

**K-129a Bagian pool kebun yang mengikuti kegiatan (tarif pool).** Pool 4 (listrik dan air kebun) dan pool 6 (perlindungan hutan) punya tarif per **pohon-hari**, pada harga Desember 2026; keduanya diisi.
- Bagian mengikuti kegiatan = tarif × jumlah pohon-hari terisi **semua kohort** bulan itu (K-120) × indeks inflasi, dan untuk pool 4 juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-130), faktor serap (K-131), dan alokasi pool (K-132).
- Bagian mengikuti kegiatan dibebankan **langsung** ke kohort menurut porsi pohon-hari terisi kohort terhadap jumlah pohon-hari semua kohort, tanpa faktor serap.

Input: L2.E4.POOL_LISTRIK_TARIF, L2.E4.POOL_SANITASI_TARIF.

**K-130 Pemisahan variabel dan tetap kebun.** Bagian variabel pool = nilai pool (pool 4 dan 6: bagian dasar saja) × porsi variabel pool itu; sisanya tetap. Porsi variabel diisi untuk SDM tidak langsung (0,2), pemeliharaan jalan dan alat kebun (0,3), dan perlindungan hutan (0,2). Pool lain, termasuk listrik dan air kebun, seluruhnya tetap.
Input: L2.E4.POOL_VAR_PCT.

**K-131 Kapasitas normal kebun dan beban kapasitas menganggur.**
- Faktor serap = min(1; utilisasi rata-rata hamparan (K-123) ÷ utilisasi normal).
- Bagian tetap yang tidak terserap menjadi "Beban kapasitas menganggur" kebun di beban pokok bulan itu.

Di masukan ini utilisasi rata-rata di atas utilisasi normal di ketiga bulan, jadi faktor serap kebun = 1 dan beban kapasitas menganggur kebun nol.
Input: L3.PRD59.KAP_NORMAL_E4 (mengisi L2.E4.KAP_NORMAL; jangan mengisi L2.E4.KAP_NORMAL).

**K-132 Urutan dan cara alokasi overhead kebun.**
1. Kumpulkan sembilan pool (K-129; pool 4 dan 6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-130).
3. Hitung faktor serap dan beban kapasitas menganggur (K-131).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke kohort menurut porsi basis kohort terhadap jumlah basis semua kohort. Bila jumlah basis suatu pool nol, seluruh (variabel + tetap terserap) pool itu masuk beban kapasitas menganggur.
5. Tambahkan bagian mengikuti kegiatan per kohort (K-129a). Hasilnya **overhead per kohort**.

**K-133 Upah langsung per kohort.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58) × porsi biaya bersama kebun (0,85) dialokasikan ke kohort menurut porsi jam orang kohort (K-123a) terhadap jumlah jam orang semua kohort. Tidak terkena faktor serap.

**Upah harian dan borongan kebun** (pos rinci L2.E4.UPAH_VARIABEL) = (jumlah jam kurang semua hamparan × tarif jam harian + jumlah atas hamparan dari (pohon-hari terisi hamparan × tarif borongan per pohon-hari hamparan itu)) × indeks upah × (1 + skenario upah).
- Pos ini masuk upah harian lapis umum (K-52) bersama upah harian pabrik dan biaya shift, lalu kembali ke kohort lewat biaya SDM LANGSUNG × 0,85 di atas. Pos ini **tidak** dibebankan langsung ke kohort tebang atau tanam, dan tidak masuk persediaan kayu sendiri.
- Pos ini **tidak** termasuk upah harian pabrik dan biaya shift tambahan pabrik.

**K-134 Biaya kohort bulan itu dan kapitalisasi.** Per kohort:
- biaya konversi = upah langsung (K-133) + overhead (K-132); tidak termasuk bahan, bibit, dan beban kapasitas menganggur. Angka ini juga menjadi bagian kebun di akun TB `BIAYA_DISERAP` (O.2), seluruhnya, tanpa dikalikan porsi dikapitalisasi;
- biaya kohort = biaya bahan (K-127) + biaya konversi. Pembelian bibit (K-128) **tidak** termasuk di sini;
- biaya dikapitalisasi ke aset biologis = biaya kohort × porsi biaya dikapitalisasi;
- biaya langsung menjadi biaya hasil = biaya kohort × (1 − porsi dikapitalisasi).

Porsi dikapitalisasi 1 untuk ketiga kohort, jadi seluruh biaya kohort masuk aset biologis. Biaya keluar dari aset biologis hanya lewat kematian, penjarangan, dan tebang (K-135).
Input: L3.PRD59.PORSI_KAPITAL_BLOK (mengisi L2.E4.PORSI_KAPITAL; jangan mengisi L2.E4.PORSI_KAPITAL).

**K-135 Aset biologis menurut biaya akumulasi.** Per kohort, berurutan:
1. Biaya tersedia = saldo akhir bulan lalu + pembelian bibit bulan itu (K-128) + biaya dikapitalisasi bulan itu (K-134).
2. Biaya per pohon = biaya tersedia ÷ (populasi akhir bulan lalu + pohon masuk **bruto**); nol bila pembaginya nol.
3. Beban kematian dan penjarangan = (pohon mati, termasuk bibit mati saat tanam, + pohon dijarangkan) (K-119) × biaya per pohon. Langsung ke beban pokok penjualan (K-137).
4. Biaya tebang = pohon ditebang × biaya per pohon; pindah ke persediaan kayu (K-136a).
5. Sisa hari produksi = umur daur − umur akhir bulan (K-121) + hari kalender, **paling sedikit** hari kalender bulan itu.
6. Porsi amortisasi = porsi populasi menghasilkan × hari kalender ÷ sisa hari produksi. Porsi menghasilkan kosong, jadi amortisasi nol di semua kohort.
7. Saldo akhir = biaya tersedia − beban kematian dan penjarangan − biaya tebang − amortisasi (nol).

Input: L3.PRD59.UMUR_DAUR (mengisi L2.E4.UMUR_AFKIR; jangan mengisi L2.E4.UMUR_AFKIR).
Saldo awal: L2.E4.BIO_BIAYA per kohort.

**K-135a Nilai wajar aset biologis (PSAK 241).** Hanya kohort dengan porsi nilai wajar yang diukur pada nilai wajar. Di masukan ini porsinya 1 untuk blok tanam menengah dan blok siap tebang. Blok tanam muda kosong (0): harga wajarnya diisi, tetapi tidak dipakai, dan blok ini tetap pada biaya akumulasi. Per kohort, sesudah K-135:
1. Nilai wajar terukur = volume tegakan akhir bulan (K-121) × harga wajar per m3 × (1 − persen biaya untuk menjual). Angka ini dihitung juga untuk kohort berporsi nol, tetapi hanya sebagai memo.
2. Penyesuaian dilepas saat tebang = porsi nilai wajar × (m3 tebang × harga wajar × (1 − persen biaya untuk menjual) − biaya tebang (K-135 butir 4)). Penyesuaian ini ikut pindah ke persediaan kayu bersama biaya tebang (K-136a).
3. Penyesuaian target = porsi nilai wajar × (nilai wajar terukur − saldo akhir biaya akumulasi (K-135 butir 7)).
4. Keuntungan (kerugian) nilai wajar bulan itu = penyesuaian target − (saldo penyesuaian akhir bulan lalu − penyesuaian dilepas).
5. Saldo penyesuaian akhir = saldo akhir bulan lalu − penyesuaian dilepas + keuntungan bulan itu. Hasilnya sama dengan penyesuaian target.

Aturan penyajian:
- Keuntungan nilai wajar disajikan di pendapatan (beban) lain-lain (K-100) dan bersifat nonkas. Angka ini bukan pendapatan dan tidak kena PPN.
- Aset biologis tercatat per kohort = saldo biaya akumulasi + saldo penyesuaian nilai wajar. Jumlahnya atas kohort adalah "aset operasi lain engine" (K-95).
- Kematian dan penjarangan tidak melepas penyesuaian nilai wajar secara terpisah; pengaruhnya masuk keuntungan bulan itu lewat butir 3 dan 4.

Input: L3.PRD59.HARGA_WAJAR (mengisi L2.E4.HARGA_WAJAR), L3.PRD59.BIAYA_JUAL_NW (mengisi L2.E4.BIAYA_JUAL_NW), L3.PRD59.PORSI_NW (mengisi L2.E4.PORSI_NW). Jangan mengisi ketiga baris L2 itu.
Saldo awal: L2.E4.ADJ_NW.

**K-135b Kemitraan plasma.** Tidak dipakai: tarif dan hari bayar kosong, biaya kemitraan nol, utang plasma nol.
Input: L2.E4.TARIF_PLASMA, L2.E4.HARI_BAYAR_PLASMA (kosong).
Saldo awal: L2.E4.UTANG_PLASMA (nol).

**K-136 Varians biaya kohort.** Pada bulan BP varians nol.
Input: L2.E4.COGM_KARTU, L2.E4.COGM_GL, L2.E4.PAKAI_GL, L2.E4.BIO_GL (kosong pada bulan BP).

**K-136a Kayu masuk persediaan dan biayanya.** Per kohort:
- m3 masuk persediaan = m3 tebang (K-121) × bauran tebang (1) × (1 − persen susut tebang);
- biaya masuk persediaan = (biaya tebang (K-135 butir 4) + penyesuaian dilepas (K-135a butir 2) + biaya kemitraan (nol)) × bauran tebang.

Susut tebang **mengurangi m3** tetapi **tidak** mengurangi biaya masuk; biayanya terbagi ke m3 yang tersisa. Hanya blok siap tebang yang mengisi persediaan. Bauran hasil berulang diisi di sel engine tetapi tidak berpengaruh karena hasil berulang nol. Bauran tebang = 1 adalah rumus lapis khusus, tanpa isian.
Input: L3.PRD59.SUSUT_TEBANG (mengisi L2.E4.SUSUT_PROSES; jangan mengisi L2.E4.SUSUT_PROSES), L2.E4.BAURAN_HASIL. Bauran tebang diisi rumus lapis khusus ke L2.E4.BAURAN_PANEN; jangan mengisi L2.E4.BAURAN_PANEN.

**K-136b Persediaan kayu: stok, volume jual, dan harga pokok per m3.** Dalam m3:
- target stok akhir = m3 masuk persediaan **bulan itu** (K-136a) × hari stok ÷ hari kalender (bukan m3 bulan berikut);
- susut persediaan (m3) = stok akhir bulan lalu × persen susut;
- volume jual = stok akhir bulan lalu + m3 masuk − target stok akhir − susut, **minimal nol**;
- stok akhir = stok akhir bulan lalu + m3 masuk − volume jual − susut;
- **harga pokok rata-rata per m3** = (saldo Rp akhir bulan lalu + biaya masuk bulan itu) ÷ (stok m3 akhir bulan lalu + m3 masuk bulan itu); nol bila pembaginya nol;
- beban pokok kayu terjual = volume jual × harga pokok per m3 (semua kanal, termasuk kanal pabrik sendiri);
- beban susut persediaan = susut (m3) × harga pokok per m3;
- saldo akhir Rp = saldo awal + biaya masuk − beban pokok − beban susut.

Harga pokok per m3 ini juga harga transfer ke pabrik (K-111, K-142). Karena biaya masuk memuat penyesuaian nilai wajar yang dilepas, harga transfer pada dasarnya mendekati nilai wajar saat tebang, bukan biaya historis.
Input: L3.PRD59.DIO_KAYU (mengisi L2.E4.DIO_STOK), L3.PRD59.SUSUT_KAYU (mengisi L2.E4.SUSUT_PCT). Jangan mengisi kedua baris L2 itu.
Saldo awal: L2.E4.STOK_KG, L2.E4.SALDO_HASIL.

**K-137 Beban pokok penjualan kebun.** Jumlah dari:
- beban pokok kayu terjual (K-136b);
- \+ beban kapasitas menganggur kebun (K-131, K-132 butir 4; nol di masukan ini);
- \+ beban kematian dan penjarangan semua kohort (K-135 butir 3);
- \+ beban susut persediaan kayu (K-136b);
- \+ varians (nol, K-136).

Pupuk, upah, overhead, dan bibit **tidak** muncul sendiri di beban pokok; pengaruhnya lewat aset biologis dan persediaan kayu. Keuntungan nilai wajar tidak masuk beban pokok (K-135a). Beban pokok kebun ini masih memuat biaya kayu yang diserahkan ke pabrik; bagian itu dieliminasi di K-142.

### E.3 Aliran antar-engine dan lingkup

**K-140 Lingkup kanal.** Lapis umum memakai keempat kanal dengan urutan `kebun tanam sendiri`, `pabrik pulp dan pembeli chip`, `pabrik chip sendiri`, `pembeli log pihak ketiga`. Kanal-kanal ini menjadi dasar piutang, cadangan kerugian, hari piutang, porsi kena PPN, komisi, pengiriman, listing, dan uang muka pelanggan lapis umum.
- Pabrik hanya mengisi `kebun tanam sendiri` dan `pabrik pulp dan pembeli chip`; kebun hanya mengisi `pabrik chip sendiri` dan `pembeli log pihak ketiga`.
- Angka per kanal yang dibaca lapis umum (pendapatan neto, dasar piutang, dasar PPN, volume terjual untuk pengiriman) = angka pabrik kanal itu + angka kebun kanal itu.
- Dua kanal internal (`kebun tanam sendiri` dan `pabrik chip sendiri`) tidak punya isian lapis umum (porsi kena PPN, hari piutang, cadangan, ongkos kirim, komisi semuanya kosong).

**K-141 Biaya bersama lapis umum.** Biaya berikut dibagi ke kedua engine dengan porsi biaya bersama kebun 0,85 dan pabrik 0,15 (jumlahnya harus 1):
- biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58);
- penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64).

Bagian masing-masing engine:
- pabrik: LANGSUNG ke upah langsung per produk (K-33); TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK ke pool 1, 2, dan 3 (K-29);
- kebun: LANGSUNG ke upah langsung per kohort (K-133); TIDAK_LANGSUNG, STAF_PABRIK, dan penyusutan PABRIK ke pool 1, 2, dan 3 (K-129).

Akibatnya:
- 85% penyusutan mesin chipper dan konveyor, bangunan pembibitan dan pabrik chip, dan lapangan penimbunan sewaan dipikul kebun;
- 15% penyusutan alat berat kebun baru dipikul pabrik;
- 15% upah borongan tanam, rawat, dan tebang kebun serta upah harian kebun ikut dipikul pabrik; 85% biaya shift tambahan pabrik dipikul kebun.

Lapis umum tidak membebankan biaya bersama ini di tempat lain. Bila jumlah kedua porsi bukan 1, sebagian biaya hilang atau terhitung dua kali (cek porsi bersama, memo).
Input: L3.PRD59.PORSI_BERSAMA_E4 (mengisi L2.E4.PORSI_BERSAMA), L3.PRD59.PORSI_BERSAMA_E3 (mengisi L2.E3.PORSI_BERSAMA). Jangan mengisi kedua baris L2 itu.

**K-142 Transfer antar-engine, harga transfer, dan eliminasi.** Ada dua transfer.

**(a) Bibit dari pabrik ke kebun.**
- Kuantitas: volume jual bibit ke `kebun tanam sendiri` = pohon masuk kebun (bruto), ditautkan oleh rumus (K-10). Cek transfer bibit kuantitas nol.
- Harga: biaya per bibit pabrik bulan lalu, di kedua sisi (K-10, K-128).
- Nilai: penjualan internal pabrik = pendapatan neto kanal `kebun tanam sendiri` = pembelian bibit kebun. Cek transfer bibit nilai nol.
- Beban pokok bibit di pabrik dihitung dengan biaya per bibit **bulan itu** (K-35), sedangkan nilai transfer memakai biaya bulan lalu. Selisihnya **tidak** dieliminasi dan tetap ada di laba kotor gabungan.

**(b) Kayu bulat dari kebun ke pabrik chip.**
- Kuantitas: kebun menyerahkan volume jual kanal `pabrik chip sendiri` (K-110). Pabrik mencatat pembelian kayu bulat kebun sendiri menurut rencana pembeliannya sendiri (K-26). Kedua kuantitas **tidak** ditautkan; di masukan ini porsi kanal kebun sudah diisi sehingga keduanya sama tiap bulan (cek transfer kayu kuantitas, memo, nol).
- Harga: harga pokok rata-rata per m3 kayu kebun bulan itu (K-136b), di kedua sisi (K-111, K-25).
- Nilai: penjualan internal kebun = pendapatan neto kanal `pabrik chip sendiri` = nilai pembelian kayu bulat kebun sendiri di pabrik (cek transfer kayu nilai, memo, nol).

**Eliminasi di lapis umum** (sekali, atas jumlah kedua penjualan internal):
- Pendapatan bersih = pendapatan neto semua kanal kedua engine + penjualan produk sampingan (produk ikutan dan kayu jarangan) − penjualan internal pabrik − penjualan internal kebun.
- Beban pokok = beban pokok pabrik (K-37) + beban pokok kebun (K-137) − kedua penjualan internal.
- Pembelian bersih untuk PPN masukan dan utang usaha bahan = pembelian bahan pabrik + pembelian bahan kebun + pembelian bibit − kedua penjualan internal (K-81, K-91). Bila kuantitas transfer kayu tidak sama, selisihnya ikut menjadi pembelian bersih.
- Dasar piutang dan dasar PPN kedua kanal internal sudah nol di engine (K-14, K-113).
- Komisi lapis umum (K-41) memakai pendapatan neto kanal **sebelum** eliminasi; kanal internal tidak berkomisi.

Porsi penjualan internal kedua kanal internal = 1 adalah rumus lapis khusus (tanpa isian).
Input: L2.E4.PORSI_INTERNAL, L2.E3.PORSI_INTERNAL (keduanya tidak diisi).

**K-143 Penjumlahan ekspor kedua engine ke lapis umum.** Setiap angka yang dibaca lapis umum dari engine adalah jumlah angka pabrik dan kebun:

| Angka di lapis umum | Pabrik (E3) | Kebun (E4) |
|---|---|---|
| Pendapatan neto per kanal | K-14 (termasuk kanal kebun tanam sendiri) | K-113 (termasuk kanal pabrik chip sendiri) |
| Pendapatan sampingan tunai | penjualan produk ikutan (K-15) | penjualan kayu jarangan (K-114) |
| Penjualan internal (K-142) | pendapatan neto kanal kebun tanam sendiri | pendapatan neto kanal pabrik chip sendiri |
| Beban pokok | K-37 (termasuk pungutan dan deplesi jalan) | K-137 |
| Beban penjualan engine (K-44) | beban olah dan jual produk ikutan (+ beban penjualan khusus, nol) | beban penjualan khusus (nol) |
| Overhead tunai (K-66, K-81, K-92) | pool 4–10 termasuk bagian mengikuti kegiatan + energi proses | pool 4–9 termasuk bagian mengikuti kegiatan |
| Pembelian (K-81, K-91) | pembelian bahan Rp (termasuk kayu bulat kebun sendiri) | pembelian bahan kebun Rp + pembelian bibit |
| Persediaan (K-94) | bahan + barang dalam proses + barang jadi + produk ikutan | bahan kebun + persediaan kayu |
| Aset operasi lain (K-95) | aset kontrak (nol) + hak ambil-atau-bayar bahan (nol, K-17) | aset biologis (biaya akumulasi + penyesuaian nilai wajar) |
| Liabilitas operasi lain (K-96) | utang pungutan hasil hutan (+ provisi, kontrak, cukai, jaminan: nol) | utang plasma (nol) |
| Aset tetap engine (K-102) | saldo jalan hutan (K-17b) | nol |
| Belanja aset engine (K-81, K-103) | belanja jalan hutan | nol |
| Deplesi aset engine (K-101) | deplesi jalan hutan | nol |
| Upah harian kelompok LANGSUNG (K-52) | upah harian + biaya shift tambahan | upah harian dan borongan |
| Laba rugi lain engine (K-100) | jaminan kemasan hangus (nol) | keuntungan (kerugian) nilai wajar |
| Kebutuhan operator dan pekerja harian (memo) | operator per tahap termasuk shift dibuka; pekerja harian | pekerja bulanan per hamparan; pekerja harian |

Pos ekspor lain bernilai nol di kedua engine: investasi, beban keuangan engine, PPh final, koreksi fiskal, kas dibatasi, bunga dikapitalisasi, dan pelepasan aset engine.

---

## F. Beban penjualan

**K-40† Pengiriman.** Volume terjual per kanal (K-140) × ongkos kirim per satuan kanal itu:
- kanal pabrik: volume jual (sesudah skenario volume, sebelum retur): bibit dalam batang, chip dalam ton;
- kanal kebun: volume jual kayu bulat (m3).

Di masukan ini ongkos kirim hanya diisi untuk `pabrik pulp dan pembeli chip` (per ton chip) dan `pembeli log pihak ketiga` (per m3); kedua kanal internal tanpa ongkos kirim. Penjualan produk ikutan dan kayu jarangan tidak menimbulkan ongkos kirim. Tidak diindeks. Pengiriman kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41† Komisi.** Pendapatan neto kanal sebelum eliminasi internal (K-14, K-113, K-142) × persen komisi kanal itu. Di masukan ini komisi hanya diisi untuk `pembeli log pihak ketiga`. Komisi dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Beban penjualan terdiri atas:
- pengiriman (K-40), komisi (K-41), promosi, dan listing;
- biaya SDM kelompok JUAL dan penyusutan aset tetap dan aset hak guna bertujuan JUAL (truk pengangkut chip sampai dilepas, K-63);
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
- LANGSUNG: operator pembibitan dan pabrik chip serta pekerja kebun bulanan, dipikul kedua engine (K-141);
- TIDAK_LANGSUNG: mandor, supervisor, dan administrasi operasi, dipikul kedua engine;
- STAF_PABRIK: staf teknik pabrik dan kebun, dipikul kedua engine;
- JUAL;
- UMUM.

Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-59). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52. Kebutuhan operator pabrik (termasuk shift dibuka, K-22a), kebutuhan pekerja kebun, dan jumlah pekerja harian hanya dipakai cek jumlah orang (memo).
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG, dan berasal dari kedua engine. Upah harian kelompok LANGSUNG di lapis umum = jumlah tiga bagian:
1. upah harian pabrik (K-33): jam orang di tahap berbasis JAM (pengolahan log) × tarif jam harian × indeks upah × (1 + skenario upah). Tahap BULANAN (pembibitan) tidak menimbulkan upah harian, dan tidak ada tahap BORONG;
2. biaya shift tambahan pabrik (K-22a): shift dibuka × biaya dasar per shift × indeks upah × (1 + skenario upah). Di masukan ini hanya terisi di Maret;
3. upah harian dan borongan kebun (K-133): (jam kurang semua hamparan × tarif jam harian + pohon-hari terisi per hamparan × tarif borongan per pohon-hari hamparan itu) × indeks upah × (1 + skenario upah).

Upah ini masuk biaya SDM LANGSUNG, lalu dibagi ke kedua engine (K-141): 15% ke pabrik dan 85% ke kebun, apa pun asal engine-nya.
Input: L2.E3.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN; biaya shift: K-22a; tarif borongan kebun: K-123a; tarif borongan pabrik (kosong): K-17.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian, borongan kebun, dan biaya shift tambahan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan kelompok itu bulan itu (K-52, termasuk biaya shift; hanya LANGSUNG)) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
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

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini alat berat kebun baru dibangun Januari–Februari dan siap pakai Februari. Belanja jalan hutan **bukan** belanja register ini; jalan hutan dikelola engine pabrik (K-17b), tetapi diperlakukan sama: tunai, tanpa utang, kena PPN masukan, dan masuk arus kas investasi.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (mesin chipper dan konveyor, bangunan pembibitan dan pabrik chip, alat berat kebun baru): dibagi ke pool 3 pabrik dan pool 3 kebun menurut porsi biaya bersama (K-141). Bagian pabrik lalu ke biaya produk atau beban kapasitas menganggur; bagian kebun ke biaya kohort, lalu ke aset biologis;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Aset biologis kebun (K-135) dan jalan hutan (K-17b) bukan bagian register ini.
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

Nilai kini dihitung ulang setiap bulan dari pembayaran sewa yang diisi bulan itu; karena itu pembayaran sewa diisi sama setiap bulan sejak bulan mulai. Penyusutan hak guna bulan itu = nilai kini tersebut ÷ masa sewa, mulai bulan mulai sewa. Lapangan penimbunan sewaan mulai Februari dan bertujuan PABRIK, jadi penyusutannya ikut dibagi ke kedua engine (K-141). Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (di sini kosong). Cicilan tidak melebihi sisa saldo pembuka, sehingga berhenti saat saldo pembuka habis.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai engine) bulan itu × hari akrual ÷ hari kalender.

**Overhead tunai engine** terdiri atas:
- pabrik: pool 4 sampai 10, bagian dasar dan bagian mengikuti kegiatan (K-29, K-29a), ditambah energi proses (K-28);
- kebun: pool 4 sampai 9, bagian dasar dan bagian mengikuti kegiatan (K-129, K-129a).

Yang **tidak** masuk dasar akrual: pembelian bahan, pupuk, herbisida, dan bibit, upah dan biaya shift, beban olah dan jual produk ikutan, pungutan hasil hutan (K-17a), dan belanja serta deplesi jalan hutan (K-17b). Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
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
- kanal pabrik: pendapatan neto (K-14); kanal `kebun tanam sendiri` berdasar nol;
- kanal kebun: pendapatan neto (K-113); kanal `pabrik chip sendiri` berdasar nol.

PPN keluaran = (jumlah atas kanal dari (dasar × porsi kena PPN kanal itu) + penjualan produk sampingan (produk ikutan pabrik, K-15, dan kayu jarangan kebun, K-114), seluruhnya kena PPN) × tarif PPN. Di masukan ini porsi kena PPN: `pabrik pulp dan pembeli chip` 1, `pembeli log pihak ketiga` 1; kedua kanal internal kosong. Hasil pelepasan aset tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar terdiri atas:
- pembelian engine bersih = pembelian bahan pabrik (K-26, termasuk kayu bulat kebun sendiri) + pembelian pupuk dan herbisida (K-126) + pembelian bibit (K-128) − penjualan internal pabrik dan kebun (K-142). Karena pembelian kayu bulat kebun sendiri = penjualan internal kebun dan pembelian bibit = penjualan internal pabrik, angka ini = pembelian media tanam, jasa angkut dan penimbunan, dan bahan penolong + pembelian pupuk dan herbisida;
- dasar pembelian non-bahan;
- belanja modal register aset (K-61) + belanja jalan hutan (K-17b) + pembayaran hak ambil-atau-bayar bahan (nol, K-17).

Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai engine (K-66) + pengiriman (K-40) + promosi + listing + beban penjualan engine (K-44). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah harian dan borongan, biaya shift, BPJS, komisi, pungutan hasil hutan, deplesi jalan hutan, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldo Februari negatif (angsuran PPh 25 bulan itu melebihi saldo awal ditambah beban pajak kini bulan itu). Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-59 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = dasar tagihan kanal itu bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Dasar tagihan = pendapatan neto kanal × (1 − porsi penjualan internal), jadi kedua kanal internal (`kebun tanam sendiri`, `pabrik chip sendiri`) tidak berpiutang (K-14, K-113). Piutang termasuk PPN; penjualan produk sampingan tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = pembelian engine bersih (K-81: pembelian bahan pabrik + pembelian pupuk, herbisida, dan bibit kebun − kedua penjualan internal) bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender. Pembelian kayu bulat kebun sendiri dan bibit tidak menimbulkan utang karena tereliminasi.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal, termasuk belanja jalan hutan, tidak menimbulkan utang. Dasar ini memuat overhead tunai kedua engine dan beban olah dan jual produk ikutan, tetapi tidak memuat pungutan hasil hutan (utangnya tersendiri, K-17a).
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** (Di masukan ini keduanya kosong.) Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan pabrik (K-27) + barang dalam proses (K-34) + barang jadi bibit dan chip (K-35) + produk ikutan (K-23b) + pita dan cukai (nol) − cadangan penurunan nilai (nol) + saldo pupuk dan herbisida (K-127) + persediaan kayu bulat kebun (K-136b). Aset biologis **bukan** bagian persediaan (K-95).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-59; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Aset modal kerja = piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol).

**Aset operasi lain engine** = aset biologis kebun semua kohort (biaya akumulasi K-135 + penyesuaian nilai wajar K-135a) + aset kontrak pabrik (nol) + hak ambil-atau-bayar bahan pabrik (nol, K-17).

**PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96). Jalan hutan (K-17b) juga tidak masuk pos ini.

**K-96† Liabilitas modal kerja.** Liabilitas modal kerja = utang usaha bahan (K-91) + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi umum + liabilitas operasi lain engine. Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

**Liabilitas operasi lain engine** = utang pungutan hasil hutan (K-17a) + utang plasma kebun, provisi engine, liabilitas kontrak, cukai, dan jaminan pabrik (semuanya nol).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-142: pendapatan neto kedua engine + penjualan produk sampingan − penjualan internal bibit dan kayu)
- − Beban pokok penjualan (K-142: beban pokok pabrik K-37 + beban pokok kebun K-137 − penjualan internal bibit dan kayu)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi umum + laba rugi lain engine (keuntungan nilai wajar aset biologis K-135a, dan jaminan hangus pabrik, nol, K-143)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + deplesi jalan hutan (K-17b). Jumlah ini adalah **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang dipikul kebun dan masih melekat di aset biologis, persediaan kayu, barang dalam proses, atau barang jadi. Amortisasi aset biologis (nol di sini) dan biaya pohon mati, dijarangkan, atau ditebang **bukan** penyusutan dan tidak masuk angka ini. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95, termasuk aset biologis) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + aset tetap yang dikelola engine (saldo jalan hutan, K-17b) + investasi dan kas dibatasi engine (nol) + kas dibatasi lain dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan kedua engine, aset biologis termasuk penyesuaian nilai wajar, piutang neto, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk perubahan saldo PPN dan utang PPh bertanda serta utang pungutan hasil hutan)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal dan belanja jalan hutan), pembayaran biaya dibayar di muka, dan pembayaran pungutan hasil hutan berada di operasi. Keuntungan nilai wajar tidak punya baris penyesuaian sendiri: ia nonkas dan ternetralkan lewat kenaikan aset biologis di aset modal kerja.
- **Investasi** = hasil pelepasan aset tetap − belanja modal register (tanpa PPN) − belanja jalan hutan (K-17b, tanpa PPN).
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

Setiap pos rincian dihitung per bulan menurut kebijakan yang dirujuk. Label registry kebun memakai kata peternakan:
- "ekor" berarti pohon;
- "kandang" berarti hamparan;
- "kg" dan "bobot" berarti m3 kayu dan m3 per pohon;
- "culling" berarti penjarangan;
- "panen" berarti tebang.

Label registry pabrik memakai "unit"; untuk bibit satuannya batang, untuk chip ton kering. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.PRD59.TANAM_POHON | Pohon masuk kohort bulan itu (K-118a) = luas tanam × pohon per ha × (1 + persen sulam), bruto; **tidak** dikurangi bibit mati saat tanam. Hanya blok tanam muda yang berisi. |
| L2.E4.MATI | Pohon mati per kohort (K-119 butir 3) = bibit mati saat tanam + populasi tersedia × persen mati bulanan; **tidak** termasuk pohon dijarangkan dan ditebang. |
| L2.E4.CULL | Pohon dijarangkan per kohort (K-119 butir 4) = populasi tersedia × persen penjarangan; **tidak** termasuk pohon mati. Hanya blok menengah di Februari. |
| L2.E4.PANEN | Pohon ditebang per kohort (K-119 butir 6) = sisa hidup sesudah mati dan penjarangan × porsi tebang; **tidak** dalam m3. |
| L2.E4.POP | Populasi pohon akhir bulan per kohort (K-119 butir 7); termasuk pohon masuk bulan itu; **tidak** termasuk pohon mati, dijarangkan, dan ditebang bulan itu. |
| L2.E4.EKOR_HARI | Pohon-hari terisi per kohort (K-120) = (populasi awal + mutasi bersih × porsi bulan) × hari kalender; **tidak** memakai hari kerja. |
| L2.E4.BOBOT | Volume per pohon (m3) akhir bulan per kohort (K-121); pada bulan ada pohon masuk = volume saat tanam + riap × hari × porsi bulan untuk **seluruh** kohort; **tidak** dirata-ratakan dengan pohon lama. |
| L2.E4.KG_HIDUP | Volume tegakan (m3) akhir bulan per kohort (K-121) = populasi akhir × volume per pohon akhir; **tidak** termasuk m3 ditebang bulan itu. Dasar nilai wajar (K-135a). |
| L2.E4.PANEN_KG | M3 tebang per kohort (K-121) = pohon ditebang × volume per pohon akhir bulan; **sebelum** susut tebang 5% (K-136a). Dasar pungutan hasil hutan (K-17a). |
| L2.E4.UTIL_RATA | Utilisasi rata-rata hamparan (K-123) = jumlah pohon-hari terisi ÷ jumlah kapasitas pohon-hari (dengan hari kosong); **tidak** sama dengan rata-rata utilisasi per hamparan dan tidak terkait utilisasi pabrik. |
| L2.E4.UPAH_VARIABEL | Upah harian dan borongan kebun (K-133) = (jam kurang × tarif jam harian + pohon-hari terisi hamparan × tarif borongan hamparan) × indeks upah × (1 + skenario upah); **tidak** termasuk upah harian pabrik dan biaya shift, dan **tidak** dibagi porsi bersama. |
| L2.E4.BELI_MASUK | Pembelian bibit per kohort (K-128) = pohon masuk bruto × biaya per bibit pabrik bulan lalu; **tidak** termasuk pupuk dan herbisida, dan tidak lewat persediaan bahan. |
| L2.E4.UPAH_H | Upah langsung per kohort (K-133) = biaya SDM LANGSUNG seluruhnya × 0,85 × porsi jam orang kohort; termasuk upah harian kedua engine dan biaya shift yang ada di biaya SDM LANGSUNG; **tidak** termasuk bagian pabrik 0,15. |
| L2.E4.OVH_H | Overhead per kohort (K-132): alokasi sembilan pool (variabel + tetap terserap) + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, upah langsung, bahan, dan bibit. |
| L2.E4.KEMATIAN_RP | Beban kematian dan penjarangan per kohort (K-135 butir 3) = (pohon mati termasuk bibit mati saat tanam + pohon dijarangkan) × biaya per pohon; **tidak** termasuk biaya pohon ditebang dan **tidak** dikurangi penjualan kayu jarangan. |
| L2.E4.BIO_BIAYA | Saldo aset biologis biaya akumulasi akhir per kohort (K-135 butir 7), termasuk bibit dan biaya dikapitalisasi; **tidak** termasuk penyesuaian nilai wajar dan persediaan kayu. |
| L2.E4.ADJ_LEPAS | Penyesuaian nilai wajar dilepas saat tebang per kohort (K-135a butir 2) = porsi nilai wajar × (m3 tebang × harga wajar × (1 − biaya jual) − biaya tebang); **tidak** termasuk biaya tebang itu sendiri. Masuk persediaan kayu. |
| L2.E4.UBAH_NW | Keuntungan (kerugian) nilai wajar bulan itu per kohort (K-135a butir 4); **tidak** termasuk penyesuaian yang dilepas ke persediaan kayu. Nol untuk blok tanam muda. |
| L2.E4.PDPT_AFKIR | Penjualan kayu jarangan per kohort (K-114) = pohon dijarangkan × volume per pohon akhir × porsi dijual × harga × (1 + skenario harga); **tidak** dikurangi beban penjarangan. |
| L2.E4.JUAL_P | Volume jual kayu bulat (m3, K-136b), semua kanal termasuk ke pabrik sendiri; **tidak** termasuk susut persediaan. |
| L2.E4.HPP_KG | Harga pokok rata-rata per m3 kayu bulat (K-136b), juga harga transfer ke pabrik; termasuk penyesuaian nilai wajar yang dilepas; **tidak** termasuk beban kematian, susut, dan pungutan hasil hutan. |
| L2.E4.SALDO_HASIL | Saldo persediaan kayu bulat kebun akhir dalam rupiah (K-136b); **tidak** termasuk kayu bulat yang sudah diterima pabrik (persediaan bahan pabrik). |
| L2.E3.VOL_PROD | Volume produksi barang jadi per produk (K-23): batang bibit, ton chip; **tidak** termasuk produk ikutan dan barang dalam proses. |
| L2.E3.INPUT_STASIUN | Satuan masuk per produk per tahap (K-21); nol di tahap yang tidak dilalui; **tidak** sama dengan satuan keluar tahap. |
| L2.E3.SHIFT_AKTIF | Jumlah shift tambahan yang dibuka per tahap (K-22a), bilangan bulat hasil pembulatan ke atas, paling banyak shift cadangan; **tidak** termasuk shift dasar. |
| L2.E3.BIAYA_SHIFT | Biaya shift tambahan per tahap (K-22a) = shift dibuka × biaya dasar per shift × indeks upah × (1 + skenario upah); **tidak** termasuk upah harian pabrik. |
| L2.E3.FAKTOR_SERAP | Faktor serap overhead tetap pabrik (K-31), paling besar 1, dari utilisasi shift dasar; **tidak** terkait faktor serap kebun. |
| L2.E3.IDLE | Beban kapasitas menganggur pabrik (K-31, K-32); **tidak** termasuk beban kapasitas menganggur kebun. |
| L2.E3.BELI_RP | Nilai pembelian bahan pabrik per bahan (K-26), termasuk kayu bulat kebun sendiri pada harga transfer; **tidak** dikurangi eliminasi dan tidak termasuk pembelian kebun. |
| L2.E3.UPAH_VARIABEL | Upah harian pabrik (K-33) = jam orang di tahap berbasis JAM × tarif jam harian × indeks upah × (1 + skenario upah); **tidak** termasuk biaya shift tambahan dan upah borongan kebun. |
| L2.E3.OVH_PRODUK | Overhead per produk pabrik (K-32): alokasi sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, energi, upah langsung, pungutan, dan deplesi jalan. |
| L2.E3.BIAYA_PROD | Biaya produksi per produk (K-34) = bahan + upah langsung + energi + overhead − kredit ikutan; **tidak** termasuk perubahan barang dalam proses, pungutan, dan deplesi jalan. |
| L2.E3.HPP_UNIT | Biaya rata-rata per satuan barang jadi (K-35), sesudah perubahan barang dalam proses; **tidak** termasuk beban kapasitas menganggur dan afkir. Biaya per bibit bulan ini = harga bibit bulan berikut. |
| L2.E3.AFKIR | Beban afkir barang jadi (K-35) = stok awal × persen afkir × biaya per satuan bulan itu; hanya bibit; **tidak** termasuk bibit mati saat tanam di kebun. |
| L2.E3.SALDO_JADI | Saldo barang jadi pabrik akhir per produk (K-35); **tidak** termasuk barang dalam proses dan produk ikutan. |
| L2.E3.PDPT_NETO | Pendapatan neto pabrik per produk dan kanal (K-14), termasuk bibit ke kanal `kebun tanam sendiri`; **tidak** termasuk penjualan produk ikutan dan tidak dikurangi eliminasi. |
| L3.PRD59.PUNGUTAN_BULAN | Beban pungutan hasil hutan bulan itu (K-17a) = tarif × m3 tebang semua kohort sebelum susut; **tidak** termasuk utang pungutan. |
| L3.PRD59.PENY_JALAN | Deplesi jalan hutan bulan itu (K-17b) = (saldo awal + belanja jalan bulan itu) ÷ sisa umur bulan itu (90, 89, 88; termasuk bulan berjalan); **termasuk** satu bulan deplesi atas belanja bulan itu; **tidak** termasuk penyusutan register aset. |
| L2.E3.SALDO_ASET_LAIN | Saldo jalan hutan akhir (K-17b) = awal + belanja − deplesi; **tidak** termasuk aset tetap register dan aset dalam penyelesaian. |
| L2.IF.PDPT_INTERNAL | Penjualan internal yang dieliminasi (K-142) = pendapatan neto kanal `kebun tanam sendiri` (bibit) + pendapatan neto kanal `pabrik chip sendiri` (kayu); **tidak** termasuk penjualan ke pabrik pulp dan pembeli log. |

### O.2 Isi akun TB laba rugi

Saldo TB akun laba rugi = jumlah arus Januari sampai bulan itu (tidak ada saldo pembuka laba rugi). Tanda mengikuti `KONTRAK.md`: debit positif, kredit negatif; pendapatan bersaldo kredit, kecuali akun potongan, klaim, dan retur (debit).
- TB **tidak** memuat eliminasi penjualan internal: akun penjualan dan beban pokok dicatat bruto, sebelum eliminasi (K-142), untuk kedua transfer. Eliminasi mengurangi pendapatan dan beban pokok sama besar, jadi jumlah akun laba rugi tidak terpengaruh.
- Biaya SDM, penyusutan, overhead kedua engine, dan energi dicatat di akunnya menurut sifat. Bagian yang dibebankan ke produk pabrik dan kohort kebun dikeluarkan lagi dari beban lewat akun pengurang `BIAYA_DISERAP` (saldo kredit), lalu kembali menjadi beban lewat `HPP`, `AFKIR`, `BEBAN_DEPLESI`, atau `SUSUT_PERS` ketika barang terjual, diafkir, mati, dijarangkan, atau susut. Jadi biaya konversi **tidak** lagi tercatat dua kali di TB.
- Hubungan kontrol: jumlah semua akun neraca nol. Jumlah semua akun laba rugi = minus laba bersih kumulatif sejak Januari (K-100) + saldo akun `IDLE`. `IDLE` adalah satu-satunya akun reklasifikasi tanpa lawan di paket ini: isinya overhead tetap yang sudah tercatat menurut sifat dan tidak ikut `BIAYA_DISERAP`.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E3 + E4 | pendapatan kotor pabrik (K-10, **termasuk** bibit ke kebun) + kebun (K-111, **termasuk** kayu ke pabrik chip) |
| POTONGAN | E3 + E4 | potongan mutu chip (K-11) + potongan mutu kayu bulat ke pembeli log (K-112) |
| RETUR | E3 + E4 | retur chip (K-13) + retur kayu bulat ke pembeli log (K-112) |
| KLAIM | E3 + E4 | nol pada masukan ini |
| PDPT_SAMPINGAN | E3 + E4 | penjualan kulit kayu dan limbah (K-15) + penjualan kayu jarangan (K-114) |
| JUAL_KHUSUS | E3 (+ E4, nol) | beban olah dan jual produk ikutan (K-15) |
| HPP_IKUTAN | E3 | beban pokok produk ikutan terjual (K-23b) |
| HPP | E3 + E4 | beban pokok bibit dan chip (K-35, termasuk bibit ke kebun) + beban pokok kayu bulat terjual (K-136b, termasuk kayu ke pabrik chip) |
| BIAYA_DISERAP | E3 + E4 | pengurang beban, **saldo kredit (ditulis negatif)** = −(biaya konversi pabrik, jumlah kedua produk (K-34: upah langsung + energi proses + overhead per produk) + biaya konversi kebun, jumlah ketiga kohort (K-134: upah langsung + overhead per kohort)). Menurut biaya yang dibebankan bulan itu, bukan menurut penjualan. **Tidak** termasuk bahan, pupuk, bibit, beban kapasitas menganggur, pungutan, dan deplesi jalan; **tidak** dikurangi kredit produk ikutan |
| AFKIR | E3 | afkir bibit di pembibitan (K-35) |
| IDLE | E3 + E4 | beban kapasitas menganggur pabrik (K-31) + kebun (K-131, nol); mencatat ulang biaya yang sudah ada menurut sifat, tanpa akun lawan |
| K3_ROYALTI | E3 | beban pungutan hasil hutan (K-17a) |
| K3_DEPLESI | E3 | deplesi jalan hutan (K-17b) |
| K3_BEBAN_HAK_BAHAN | E3 | pemakaian dan bagian hangus hak ambil-atau-bayar bahan; nol pada masukan ini (K-17). Akun neraca pasangannya, `K3_HAK_BAHAN` (saldo hak, aset), juga nol |
| BEBAN_DEPLESI | E4 | beban kematian dan penjarangan pohon (K-135 butir 3) |
| SUSUT_PERS | E4 | beban susut persediaan kayu (K-136b) |
| UNTUNG_NW | E4 | keuntungan (kerugian) nilai wajar (K-135a); keuntungan bersaldo kredit |
| ENERGI | E3 | energi proses chip (K-28), menurut sifat |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | E3 | pool 4, 5, 6 pabrik: bagian dasar + bagian mengikuti kegiatan |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | E3 | pool 7 sampai 10 pabrik (OVH_RT_PABRIK = iuran izin + keamanan) |
| OVH_T_LISTRIK, OVH_T_SANITASI | E4 | pool 4 (listrik dan air kebun) dan pool 6 (perlindungan hutan): bagian dasar + bagian mengikuti kegiatan |
| OVH_T_PEML_KDG, OVH_T_RT_FARM, OVH_T_LAB_KESEHATAN, OVH_T_ASURANSI_TERNAK | E4 | pool 5 (pemeliharaan jalan dan alat), 7 (kamp dan logistik), 8 (inventarisasi dan plot ukur), 9 (asuransi tanaman) |
| VARIANS | E3, E4 | nol pada masukan ini |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55) |
| UPAH_HARIAN | lapis umum | upah harian pabrik + biaya shift tambahan pabrik + upah harian dan borongan kebun (K-52) |
| KIRIM, KOMISI, PROMOSI, LISTING, CKPN_BEBAN | lapis umum | K-40 sampai K-43, K-90 |
| IMBALAN, AMORT_PREPAID, JASA_MANAJEMEN | lapis umum | K-57, K-65, K-45 |
| GA_SEWA_KANTOR sampai GA_LAIN_UMUM | lapis umum | 14 pos beban umum tunai (K-45) |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64); **tidak** termasuk deplesi jalan hutan |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-70, K-71, K-64, K-100 |
| LABA_JUAL_ASET, LAIN_LAIN, PROVISI_BEBAN | lapis umum | K-63, K-100, K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, akun K3_ dan K18_ lain, BEBAN_NRV | lapis umum dan E3 | nol pada masukan ini |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos analisis berikut adalah memo, rasio, cek, atau penjumlah ulang. Pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo di pabrik (E3):** kapasitas input per bulan, jam orang tersedia dan efektif, kebutuhan operator, tahap penentu, satuan keluar dan susut per tahap, harga neto dan margin per produk, bagian variabel beban pokok, cek kapasitas, cek jam orang, cek rendemen, cek massa, cek kredit ikutan, dan cek mutasi persediaan (K-38).

**Memo di kebun (E4):**
- pohon masuk dan keluar kumulatif, deplesi kumulatif, dan persen hidup;
- pertambahan volume dan nilai wajar terukur blok muda (K-135a butir 1);
- kapasitas, utilisasi, dan cek kapasitas per hamparan;
- kebutuhan pekerja bulanan;
- rasio konversi pakan (nol: tidak ada bahan bertanda pakan);
- tanaman belum menghasilkan dan menghasilkan (porsi menghasilkan nol, jadi seluruh aset biologis tercatat sebagai belum menghasilkan);
- bagian variabel beban pokok, harga neto per m3;
- cek bauran, cek alokasi, dan cek mutasi.

**Memo di lapis khusus:**
- volume tebang, volume terjual, m3 per ha tebang, riap tahunan per ha, persen hidup, persen limbah tebang, rendemen chip;
- harga log rata-rata, potongan rata-rata, biaya per m3, margin per m3, nilai wajar saat tebang per m3, biaya tanam per ha, pemeliharaan per m3, upah tebang per m3, pungutan per m3, iuran izin per m3, jalan per m3;
- perubahan nilai wajar (penjumlah ulang K-135a);
- penjumlah ulang FSLI: persediaan bibit, afkir bibit, aset biologis biaya, beban pemeliharaan (nol karena dikapitalisasi penuh), beban kematian, keuntungan nilai wajar, aset biologis total, persediaan kayu kebun dan pabrik, persediaan chip, pungutan dan utangnya, susut kayu, pendapatan dan potongan (lihat catatan di bawah), beban pokok, piutang, jalan dan deplesinya, dan iuran izin;
- klaim asuransi tanaman = persen klaim × beban kematian. Angka ini hanya memo; tidak ada piutang klaim dan tidak ada pendapatan klaim di laporan;
- upah tebang per m3 dan penjumlah ulang upah tebang memakai tarif borongan per pohon-hari **tanpa** indeks upah, ditambah jasa angkut di pabrik, jadi tidak sama dengan upah harian kebun di laporan;
- penjumlah ulang pendapatan, potongan, dan beban pokok FSLI mencampur kanal kebun dan pabrik dalam satu baris; jangan dipakai sebagai pembanding laporan;
- cek transfer bibit dan kayu (kuantitas dan nilai), cek porsi bersama, dan cek luas izin. Semua cek ini nol di masukan ini.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai:
- pabrik: susut terukur, pemakaian bahan menurut buku besar, biaya produksi menurut buku besar dan kartu biaya;
- kebun: pemakaian bahan menurut buku besar, biaya kohort menurut kartu biaya dan buku besar, aset biologis menurut buku besar, rasio konversi pakan menurut rekap;
- lapis khusus: luas peta, nilai penilai, inventarisasi tegakan, laporan hasil tebang, opname kayu, tiket terima chip, pendapatan, pungutan, aset jalan, dan klaim menurut buku.

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.

Input yang hanya membentuk memo atau cek (tidak memengaruhi laporan): L3.PRD59.LUAS_IZIN (cek luas izin), L3.PRD59.KLAIM_ASURANSI_PCT (memo klaim asuransi tanaman); pembanding aktual lapis khusus (kosong): L3.PRD59.LUAS_PETA_AKT, L3.PRD59.NW_PENILAI_AKT, L3.PRD59.BIO_GL_AKT, L3.PRD59.INVENTARISASI_AKT, L3.PRD59.LHP_AKT, L3.PRD59.OPNAME_KAYU_AKT, L3.PRD59.TIKET_TERIMA_AKT, L3.PRD59.PDPT_GL_AKT, L3.PRD59.PUNGUTAN_GL_AKT, L3.PRD59.ASET_JALAN_AKT, L3.PRD59.KLAIM_AKT.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E3` dan `E4` mengisi dimensi engine itu; isinya menggantikan catatan baris DIMENSI lapis khusus. Nama dicocokkan tanpa membedakan huruf besar kecil.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1 | `kebun tanam sendiri`, `pabrik pulp dan pembeli chip`, `pabrik chip sendiri`, `pembeli log pihak ketiga` (urutan ini) | kanal lapis umum (K-140) |
| kanal `c` | E3 | `kebun tanam sendiri`, `pabrik pulp dan pembeli chip` | kanal pabrik (K-10); yang pertama kanal internal dan wajib persis karena dirujuk rumus volume dan harga bibit |
| kanal `c` | E4 | `pabrik chip sendiri`, `pembeli log pihak ketiga` | kanal kebun (K-110); yang pertama kanal internal; keduanya wajib persis karena dirujuk rumus lapis khusus |
| produk `p` | E3 | `bibit siap tanam`, `chip kayu` | K-10, K-21; wajib persis |
| tahap `s` | E3 | `pembibitan`, `pengolahan log menjadi chip` (**berurutan**); atribut basis upah `BULANAN` untuk pembibitan dan `JAM` untuk pengolahan log | K-20 sampai K-22a, K-33 |
| bahan `m` | E3 | `media tanam dan bahan bibit`, `kayu bulat kebun sendiri`, `jasa angkut dan penimbunan kayu`, `bahan penolong pabrik chip` | K-24 sampai K-27; wajib persis karena dirujuk pengisi lapis khusus |
| ikutan `b` | E3 | `kulit kayu dan limbah` | K-15, K-23a |
| energi `j` | E3 | `listrik dan solar pabrik chip` | K-28 |
| pool `g` | E3 | sepuluh nama pool K-29 (**berurutan**) | porsi variabel diisi per nama |
| kohort `h` | E4 | `blok tanam muda`, `blok tanam menengah`, `blok tanam siap tebang` | K-118 sampai K-122 |
| hamparan `s` | E4 | `hamparan tanam dan pemeliharaan`, `hamparan tebang` | K-118, K-123, K-123a |
| bahan `m` | E4 | `pupuk`, `herbisida dan pestisida` | K-124 sampai K-127; keduanya wajib persis karena dirujuk pengisi harga lapis khusus |
| produk `p` | E4 | `kayu bulat hasil tebang` | K-136a; wajib persis karena dirujuk rumus harga transfer |
| pool `g` | E4 | sembilan nama pool K-129 (**berurutan**) | porsi variabel diisi per nama |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `mesin chipper dan konveyor`, `bangunan pembibitan dan pabrik chip`, `alat berat kebun baru` (atribut `L1.11.TUJUAN=PABRIK`; alat berat dibangun Januari–Februari dan siap Februari), `truk pengangkut chip` (`JUAL`, dilepas Maret), `peralatan kantor` (`UMUM`) | K-60 sampai K-63 |
| sewa `l` | L1 | `lapangan penimbunan sewaan`, atribut `L1.12.TUJUAN_SEWA=PABRIK`, mulai Februari | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E3.PRODUK, L2.E3.KANAL, L2.E3.STASIUN, L2.E3.BAHAN, L2.E3.IKUTAN, L2.E3.JENIS_ENERGI, L2.E3.POOL, L2.E4.KOHORT, L2.E4.KANDANG, L2.E4.BAHAN, L2.E4.PRODUK, L2.E4.KANAL, L2.E4.POOL (diisi lewat `anggota.csv` lingkup engine); L3.PRD59.BLOK, L3.PRD59.HAMPARAN, L3.PRD59.BAHAN_K, L3.PRD59.PRODUK_K, L3.PRD59.KANAL_K, L3.PRD59.TAHAP, L3.PRD59.PRODUK_M, L3.PRD59.KANAL_M, L3.PRD59.BAHAN_M, L3.PRD59.ENERGI, L3.PRD59.IKUTAN (catatannya diganti `anggota.csv`).

Hal yang berlaku untuk tabel di atas:
- Basis upah tahap pabrik hanya diisi sebagai atribut anggota `s` E3, dengan teks persis `JAM`, `BORONG`, atau `BULANAN`.
- Penanda rute L2.E3.TIDAK_LEWAT diisi teks persis `YA` per pasangan produk dan tahap (2 sel, K-21). Sel tanpa penanda berarti tahap dilalui.
- Hamparan tiap kohort (L3.PRD59.HAMPARAN_BLOK) diisi teks nama anggota hamparan E4, ejaan persis.
- Dimensi `s`, `m`, `p`, `c`, dan `g` dipakai kedua engine dengan anggota berbeda. Isian diarahkan ke engine tujuannya; misalnya L3.PRD59.DIO_BAHAN_KEBUN berindeks bahan kebun, L3.PRD59.DIO_KAYU_PABRIK berindeks bahan pabrik, dan L2.E3.SELISIH_PAKAI berindeks bahan pabrik sedangkan L2.E4.SELISIH_PAKAI berindeks bahan kebun.
- Beberapa isian diisi langsung di sel engine karena tidak punya pengisi lapis khusus: dasar dan tarif pool tertentu, porsi variabel pool, hari kosong, pekerja harian, selisih pemakaian, bauran hasil, refaksi, shift cadangan dan biayanya, luas per produk, serta biaya jual dan hari stok produk ikutan. Semuanya sudah disebut di baris Input kebijakan yang bersangkutan.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini tidak ada pembagi dijaga yang nol pada baris laporan atau pos rinci:
- populasi awal + pohon masuk tiap kohort tidak nol (biaya per pohon, K-135);
- stok + pembelian setiap bahan, stok + produksi setiap barang jadi, stok + m3 masuk kayu, dan stok + terbentuk produk ikutan tidak nol;
- jumlah basis tiap pool kebun dan pabrik tidak nol, termasuk keluaran kohort untuk pool 8 kebun (hanya blok siap tebang yang berisi);
- jumlah pohon-hari dan jumlah jam mesin tidak nol (bagian mengikuti kegiatan);
- jam tersedia dan jam satu shift tiap tahap tidak nol (utilisasi, shift dibuka);
- sisa hari produksi paling sedikit hari kalender;
- harga transfer kayu dan bibit bila (1 + skenario harga) nol, harga kayu bulat pabrik bila (1 + skenario bahan) nol, volume bibit bila (1 + skenario volume) nol;
- harga bahan bila (1 − refaksi) nol; jam orang per pohon-hari bila pohon per ha kosong.

Beberapa pembagi dijaga ada di memo lapis khusus (luas blok, volume tebang, input chip, volume jual ke pembeli log). Semuanya tidak nol di masukan ini, kecuali m3 tebang per ha blok muda dan menengah, yang bernilai nol karena tidak ada tebang (bukan karena pembagi nol).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat). Pada masukan ini semuanya tidak nol, dan perhitungan tangan memakainya apa adanya:
- utilisasi normal pabrik (K-31) dan kebun (K-131);
- sisa umur jalan hutan (K-17b);
- jumlah jam orang semua produk pabrik (K-33) dan semua kohort kebun (K-133);
- jumlah biaya produksi semua produk dan jumlah biaya kohort (pembagi varians, K-36, K-136);
- rendemen tahap pada rute tiap produk (K-21);
- volume produksi tiap produk pabrik (memo bagian variabel beban pokok);
- hari kalender (target stok, barang dalam proses, pemakaian per pohon-hari, jam orang per pohon-hari, utang pungutan);
- jumlah iuran izin dan keamanan pabrik (memo iuran izin per m3 dan penjumlah ulangnya).
