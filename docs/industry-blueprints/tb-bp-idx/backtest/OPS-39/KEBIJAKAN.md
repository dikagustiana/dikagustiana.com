# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-39 (freight forwarder lima moda dengan gudang konsolidasi)

Paket: lapis 1 umum, dua engine, dan lapis khusus OPS-39:
- engine **E6, operasi freight**: lima moda, dua kanal pelanggan, berat ditagih (chargeable weight), sell rate dan buy rate per kg, beban carrier, serta delapan pickup milik sendiri;
- engine **E1, gudang konsolidasi dan jasa**: kargo LCL milik pelanggan yang diterima, disimpan, dan dimuat (m3), ditambah tiga jasa pendukung. Barang **bukan milik** perusahaan: tidak ada penjualan barang, pembelian barang, atau persediaan barang;
- lapis khusus: pembentuk tarif per shipment, aliran volume dari E6 ke E1, porsi biaya bersama, dan talangan bea dan pajak.

Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `masukan/`, dan BP-SKEMA §1–§3. Masukan sudah ada dan tidak boleh diubah.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Tanda † di nomor berarti isi kebijakan lapis umum **disesuaikan** untuk paket ini; jangan menyalin hitungan paket lain untuk yang bertanda itu. Angka yang diberi kata "di masukan ini" atau "contoh" hanya penanda untuk memeriksa hitungan; sumber angka tetap `masukan/`.

Penomoran bagian B sampai E: K-10 sampai K-37 untuk E6 (subbagian .1), K-110 sampai K-137 untuk E1 (subbagian .2), K-150 sampai K-156 untuk aliran antar-engine (E.3).

Istilah: **moda** = dimensi `v` milik E6; **jasa** = dimensi `v` milik E1 (huruf sama, daftar berbeda; jangan dicampur); **kanal** = dimensi `c` (pelanggan kontrak, pelanggan spot), dipakai bersama lapis umum. Satuan layanan E6 adalah **shipment**; satuan aktivitas E6 adalah **km**; satuan E1 adalah **m3**. "Pickup" di dokumen ini berarti moda `pickup dan trucking lokal`; empat moda lain disebut "moda carrier".

Urutan hitung yang aman: B.1 (shipment dan pendapatan freight), C.1 dan D.1 (armada, km, solar, beban operasi), K-150 dan K-151 (m3 dan volume jasa), D.2 dan C.2 (m3 diterima lalu kapasitas gudang), B.2 (jasa), H (SDM, butuh upah harian kedua engine), I dan J (aset, sewa), E.1 dan E.2 (pool dan beban pokok), lalu F, G, dan K sampai N.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Shipment, unit pickup, unit-hari, km, jam, dan m3 boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif jual, tarif beli, biaya tambahan, tarif jasa, dan harga input operasi adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03† Nilai bulan berikut di bulan terakhir.** Target stok solar dan pelumas (K-22) memakai pemakaian bulan berikutnya, dan target isi gudang (K-122) memakai m3 keluar bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04† Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Satu input dibedakan antara kosong dan nol: sisa masa saldo awal biaya dibayar di muka (K-65). Isian berperiode `*` berlaku untuk semua bulan; isian per bulan menimpanya untuk bulan itu saja. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun.

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (di masukan ini 26, 24, 26).
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06 Status bulan.** Semua bulan berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians beban pokok kedua engine dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Di masukan ini indeks inflasi 1,004; 1,010024; 1,01507412 dan indeks upah 1,05 di ketiga bulan.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42); di E6 pool tunai dasar, kedua tarif pool, dan premi asuransi pickup (K-29, K-29a), uang jalan dan biaya rute (K-24), servis per km dan servis per unit (K-26); di E1 pool gudang tunai dasar dan ketiga tarif pool (K-129, K-129a), serta **biaya langsung jasa per unit** (K-111).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, premi pengemudi per shipment, dan tarif borongan gudang (K-52).
- Tidak diindeks (nilai nominal bulan itu): sell rate, buy rate, biaya tambahan per shipment, tarif jam lewat, **tarif jasa** (K-111), harga solar dan pelumas, perbaikan darurat, beban penjualan khusus engine, listing, talangan, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Semua input skenario kosong di masukan ini (faktor 1). Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: shipment (K-12) dan m3 yang ditangani gudang (K-110), masing-masing **satu kali**: m3 gudang dibentuk dari shipment yang diisi, sebelum skenario (K-150). Volume ketiga jasa ikut naik satu kali lewat keduanya (K-151);
- SKEN_HARGA: tarif jual per shipment (K-13, tidak termasuk biaya tambahan dan jam lewat) dan tarif jasa (K-111);
- SKEN_BAHAN dan SKEN_ENERGI: bagian harga solar dan pelumas yang tidak mengikuti dan yang mengikuti energi (K-22); SKEN_ENERGI juga ke pool utilitas operasi E6 dan pool listrik E1, bagian dasar dan bagian bertarif;
- SKEN_UPAH: dasar upah bulanan, tarif jam harian, premi pengemudi, dan tarif borongan.

Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Kurs dan semua porsi valas kosong; tarif carrier diisi langsung dalam rupiah. Tidak ada laba rugi selisih kurs.
Input (kosong): L1.1.KURS, L2.E6.HARGA_USD, L2.E1.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Volume dan pendapatan

### B.1 Engine operasi freight (E6)

Semua hitungan per moda × kanal. Lapis khusus mengisi banyak input engine; input engine yang disebut "jangan diisi" sudah diisi lewat jalur itu.

**K-10 Berat ditagih per shipment (chargeable weight).** Berat ditagih = yang **lebih besar** antara berat aktual per shipment (kg) dan berat volumetrik. Berat volumetrik = volume per shipment (m3) × faktor volumetrik moda itu (kg per m3). Faktor nol (laut FCL) berarti selalu berat aktual. Di masukan ini:

| Moda | Pelanggan kontrak | Pelanggan spot |
|---|---|---|
| laut FCL | 18.000 (aktual) | 16.500 (aktual) |
| laut LCL konsolidasi | 4.000 (volumetrik) | 3.200 (volumetrik) |
| udara | 260 (aktual) | 267,2 (volumetrik) |
| darat dan domestik | 3.200 (aktual) | 3.500 (volumetrik) |
| pickup dan trucking lokal | 2.000 (aktual) | 1.800 (volumetrik) |

Input: L3.OPS39.BERAT_AKTUAL, L3.OPS39.VOLUME_M3, L3.OPS39.FAKTOR_VOLUMETRIK.

**K-11 Muatan efektif.** Muatan efektif per shipment = yang **lebih kecil** antara berat ditagih (K-10) dan kapasitas ruang dipesan moda itu. Di masukan ini kapasitas tidak pernah mengikat, jadi muatan efektif = berat ditagih. Muatan efektif inilah kg yang dikalikan sell rate dan buy rate.
Input: L3.OPS39.KAP_RUANG (mengisi L2.E6.KAP_MUATAN); berat ditagih mengisi L2.E6.MUATAN_LAYANAN. Jangan mengisi L2.E6.KAP_MUATAN dan L2.E6.MUATAN_LAYANAN.

**K-12 Shipment terjual, dilayani carrier, dan dilayani sendiri.**
- Shipment terjual = shipment yang diisi × (1 + skenario volume). Inilah "unit terjual" E6 bagi lapis umum.
- Shipment dilayani pihak ketiga (carrier atau vendor truk) = shipment terjual × porsi diangkut carrier.
- Shipment dilayani armada sendiri = shipment terjual − shipment dilayani pihak ketiga.

Di masukan ini keempat moda carrier berporsi 100%, jadi volume sendirinya nol. Pickup berporsi 35% (kontrak) dan 50% (spot): volume sendiri Januari 260 × 0,65 + 120 × 0,5 = 229.
Input: L3.OPS39.VOL_SHIPMENT (mengisi L2.E6.VOL_LAYANAN), L3.OPS39.PORSI_CARRIER (mengisi L2.E6.SUBKON_PCT). Jangan mengisi L2.E6.VOL_LAYANAN dan L2.E6.SUBKON_PCT.

**K-13 Tarif jual, tarif beli, dan pendapatan tarif dasar.**
- Tarif jual per shipment = sell rate per kg × muatan efektif.
- Tarif beli per shipment = buy rate per kg × muatan efektif. Dipakai di K-25.
- Pendapatan tarif dasar = shipment terjual (**seluruhnya**, termasuk yang diangkut carrier) × tarif jual per shipment × (1 + skenario harga). Pendapatan dicatat **bruto**: beban carrier berada di beban pokok, tidak dikurangkan dari pendapatan.

Pendapatan diakui penuh pada bulan shipment diisi. Contoh laut FCL, kontrak, Januari: 60 × 2.000 × 18.000 = 2.160.000.000.
Input: L3.OPS39.TARIF_JUAL_KG (hasilnya mengisi L2.E6.HARGA), L3.OPS39.TARIF_BELI_KG (hasilnya mengisi L2.E6.TARIF_VENDOR). Jangan mengisi L2.E6.HARGA dan L2.E6.TARIF_VENDOR.

**K-14 Biaya tambahan yang ditagih dan jam lewat.**
- Pendapatan tambahan = shipment terjual × biaya tambahan ditagih per shipment.
- Pendapatan jam lewat (demurrage) = shipment terjual × jam lewat per shipment × tarif per jam. Di masukan ini hanya laut FCL, spot: 1 jam × 900.000.

Keduanya atas **seluruh** shipment terjual, tidak diindeks, dan tidak terkena skenario harga.
Input: L3.OPS39.BIAYA_TAMBAHAN (mengisi L2.E6.TAMBAHAN_UNIT; jangan mengisi L2.E6.TAMBAHAN_UNIT), L2.E6.JAM_LEWAT, L2.E6.TARIF_JAM_LEWAT.

**K-15 Potongan dan klaim pelanggan.** Potongan = pendapatan tarif dasar × persen potongan (laut FCL kontrak 2%, udara kontrak 1%). Klaim pelanggan = pendapatan tarif dasar × persen klaim (udara spot 0,3%). Dasar keduanya **hanya pendapatan tarif dasar**, tanpa biaya tambahan dan jam lewat; klaim tidak dihitung setelah potongan. Keduanya mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: L2.E6.DISKON_PCT, L2.E6.KLAIM_PCT.

**K-16 Pendapatan neto freight.** Per moda × kanal = pendapatan tarif dasar + pendapatan tambahan + pendapatan jam lewat − potongan − klaim. Jumlah atas moda per kanal adalah dasar piutang (K-90), dasar PPN keluaran (K-80), dan dasar komisi (K-41). Di masukan ini jumlah kedua kanal 6.197.236.672; 4.728.044.704; 6.875.822.656.

**K-17 Beban penjualan khusus engine.** Nominal rupiah per kanal per bulan, diisi langsung dan tidak diindeks (hanya spot: 18, 14, 20 juta). Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tidak masuk akrual (K-66). Terpisah dari komisi lapis umum (K-41).
Input: L2.E6.BEBAN_JUAL_LAIN.

### B.2 Engine gudang konsolidasi dan jasa (E1)

**K-110 Kargo konsolidasi yang keluar gudang.** Per kanal: m3 keluar = m3 konsolidasi dari shipment LCL (K-150) × porsi kargo yang ditangani (kontrak 95%, spot 90%) × (1 + skenario volume). M3 konsolidasi itu dihitung **sebelum** skenario volume, jadi faktor skenario hanya masuk sekali, di sini. Kargo ini milik pelanggan: harga jual kosong, jadi pendapatan barang, potongan, promo, dan retur semuanya nol. Sisa 5% dan 10% tidak ditangani gudang dan tidak muncul lagi di mana pun.

M3 keluar tetap merupakan "unit terjual" E1 bagi lapis umum; karena ongkos kirim lapis umum kosong (K-40), ini tidak menimbulkan biaya. Jumlah kedua kanal di masukan ini 791,2; 558,56; 877 m3.
Input: L3.OPS39.PEMENUHAN_KONSOL (mengisi L2.E1.PEMENUHAN); m3 konsolidasi mengisi L2.E1.VOL_PESAN. Jangan mengisi L2.E1.PEMENUHAN dan L2.E1.VOL_PESAN.

**K-111 Jasa pendukung.** Tiga jasa: kepabeanan dan dokumen, agen tujuan, handling konsolidasi. Volume tiap jasa dibentuk dari volume kedua engine (K-151), tidak diisi langsung, dan sudah memuat skenario volume tepat satu kali. Per jasa:
- pendapatan jasa = volume × tarif jasa × (1 + skenario harga). Tarif jasa **tidak** diindeks;
- beban pokok jasa = volume × biaya langsung per unit × **indeks inflasi**.

Pendapatan jasa diperlakukan sebagai penerimaan **tunai tanpa kanal**: masuk pendapatan (K-100) dan kena PPN keluaran penuh (K-80), tetapi tidak masuk piutang, cadangan kerugian, atau komisi. Beban pokok jasa dibayar tunai bulan itu: **tidak** masuk overhead tunai, akrual, utang, maupun dasar PPN masukan. Jumlah pendapatan jasa di masukan ini 669.112.000; 492.464.600; 740.590.000.
Input: L3.OPS39.TARIF_JASA (mengisi L2.E1.TARIF_JASA), L3.OPS39.BIAYA_JASA (mengisi L2.E1.BIAYA_JASA_UNIT). Jangan mengisi L2.E1.TARIF_JASA, L2.E1.BIAYA_JASA_UNIT, dan L2.E1.VOL_JASA.

**K-112 Blok E1 yang kosong.** Karena barang bukan milik perusahaan dan gudang tidak mengirim, seluruh blok berikut nol: harga jual dan harga beli barang, potongan, promo, retur, bea dan ongkos masuk, biaya proses, rabat, insentif, klaim, dan uang muka prinsipal (dimensi prinsipal tidak punya anggota), susut dan penghapusan, penyisihan, pembiayaan persediaan, pengiriman armada gudang, biaya saluran, garansi, dan beban penjualan khusus E1.
Input (kosong): L2.E1.HARGA, L2.E1.DISKON_PCT, L2.E1.PROMO_PCT, L2.E1.RETUR_PCT, L2.E1.LAYAK_PCT, L2.E1.BOBOT_RETUR, L2.E1.KOMISI_SALURAN_PCT, L2.E1.BEBAN_JUAL_LAIN, L2.E1.GARANSI_PCT, L2.E1.UKURAN_DROP, L2.E1.PORSI_SENDIRI, L2.E1.DROP_TRIP, L2.E1.KM_TRIP, L2.E1.LITER_KM, L2.E1.HARGA_BBM, L2.E1.PERAWATAN_KM, L2.E1.TOL_TRIP, L2.E1.TARIF_ANGKUT, L2.E1.KAP_MUAT, L2.E1.SUSUT_PCT, L2.E1.HAPUS_PCT, L2.E1.SUSUT_PROSES_PCT, L2.E1.HARGA_LOKAL, L2.E1.BEA_PCT, L2.E1.ONGKOS_MASUK, L2.E1.BIAYA_MASUK_UNIT, L2.E1.BIAYA_PROSES_UNIT, L2.E1.PORSI_PRINSIPAL, L2.E1.RABAT_BELI_PCT, L2.E1.PP_UNIT, L2.E1.INSENTIF_UNIT, L2.E1.KLAIM_RUSAK_PCT, L2.E1.TOLAK_PCT, L2.E1.HARI_TAGIH_KLAIM, L2.E1.UM_PRINSIPAL, L2.E1.USANG_PCT, L2.E1.NRV_POTONG_PCT, L2.E1.PORSI_DIBIAYAI, L2.E1.BUNGA_STOK_PCT.

---

## C. Kapasitas dan kegiatan

### C.1 Engine operasi freight (E6): pickup sendiri

Hanya pickup yang punya unit, awak, dan km. Untuk keempat moda carrier semua hitungan C.1 bernilai nol.

**K-18 Unit tersedia, hari siap, dan awak.** Per moda:
- Unit tersedia bulan itu = armada akhir bulan lalu. Tidak ada pembelian atau pelepasan unit, jadi 8 pickup di setiap bulan.
- Hari siap per unit = hari **kerja** (K-05) + hari libur yang tetap beroperasi − hari tidak siap. Di masukan ini 26 + 2 − 1 = 27; 24 + 2 − 1 = 25; 26 + 2 − 1,5 = 26,5.
- Unit-hari siap = unit tersedia × hari siap per unit (216; 200; 212).
- Kebutuhan awak = unit tersedia × awak per unit. Orang-hari siap = kebutuhan awak × hari siap per unit.

Kebutuhan awak hanya dasar alokasi (K-32, K-33) dan cek (memo); gaji dihitung dari jumlah orang di K-50. Jumlah pekerja harian (2) hanya untuk cek kecukupan (memo).
Input: L2.E6.HARI_LIBUR_JALAN, L2.E6.HARI_OFF, L2.E6.AWAK_UNIT, L2.E6.HC_HARIAN; kosong: L2.E6.UNIT_BELI, L2.E6.UNIT_LEPAS.
Saldo awal: L2.E6.UNIT_AKHIR per moda.

**K-19 Unit-hari terpakai dan utilisasi armada.**
- Unit-hari terpakai per moda = shipment armada sendiri (K-12, kedua kanal) ÷ shipment per hari per unit; nol bila shipment per hari kosong. Pickup: 229 ÷ 1,3 = 176,1538 di Januari.
- Utilisasi armada = jumlah unit-hari terpakai semua moda ÷ jumlah unit-hari siap semua moda (0,8155; 0,6894; 0,9053).

Engine E6 **tidak punya** blok shift tambahan. Shipment sendiri yang melebihi kapasitas tidak dibatasi dan tidak menimbulkan biaya; ia hanya memunculkan cek (memo).
Input: L2.E6.LAYANAN_HARI.

**K-20 Km tempuh.** Per moda:
- Km bermuatan = jumlah atas kanal dari (shipment armada sendiri × km per shipment).
- Km total = km bermuatan ÷ (1 − porsi km kosong). Porsi km kosong adalah porsi terhadap km **total**, bukan tambahan persen atas km bermuatan.

Pickup Januari: (169 × 45 + 60 × 55) ÷ 0,6 = 18.175 km.
Input: L2.E6.JARAK_LAYANAN, L2.E6.KOSONG_PCT.

### C.2 Engine gudang konsolidasi (E1): kapasitas gudang

**K-120 Jam tersedia dan kapasitas aktivitas.** Tiga aktivitas: terima dan cek, simpan dan konsolidasi, stuffing dan muat. Per aktivitas:
- jam tersedia = hari kerja × shift per hari × jam efektif per shift × jumlah titik kerja × (1 − persen henti). Persen henti kosong (simpan dan konsolidasi) berarti nol;
- kapasitas m3 per bulan = jam tersedia × kapasitas per jam per titik kerja.

Engine E1 **tidak punya** blok shift tambahan: tidak ada shift cadangan, biaya shift, atau pembulatan ke atas.
Input: L3.OPS39.SHIFT_GUDANG, L3.OPS39.JAM_SHIFT_GUDANG, L3.OPS39.LINI_GUDANG, L3.OPS39.KAP_JAM_GUDANG (mengisi L2.E1.SHIFT, L2.E1.JAM_SHIFT, L2.E1.LINI, L2.E1.KAP_JAM; jangan mengisi keempat baris engine itu), L2.E1.HENTI_PCT (diisi langsung).

**K-121 M3 ditangani, jam alat, jam orang, dan utilisasi gudang.**
- M3 ditangani per aktivitas = m3 diterima bulan itu (K-122, **sebelum** dikurangi selisih terima) × porsi arus masuk aktivitas + m3 keluar (K-110) × porsi arus keluar aktivitas. Terima dan cek: arus masuk penuh; simpan dan konsolidasi: setengah arus masuk + setengah arus keluar; stuffing dan muat: arus keluar penuh.
- Jam alat (forklift) per aktivitas = m3 ditangani × jam alat per m3. Jam orang per aktivitas = m3 ditangani × jam handling per m3. Jumlah ketiga aktivitas adalah jam alat gudang dan jam orang gudang.
- Kebutuhan operator = operator per titik kerja × titik kerja × shift. Jam orang tersedia = kebutuhan operator × jam efektif per shift × hari kerja (tanpa faktor henti).
- Utilisasi aktivitas = yang **terbesar** dari tiga rasio: jam alat ÷ jam tersedia; m3 ditangani ÷ kapasitas m3; jam orang ÷ jam orang tersedia.
- Utilisasi penentu = utilisasi tertinggi di antara ketiga aktivitas. Di masukan ini selalu terima dan cek: 0,8562; 0,7386; 0,9639.
- Utilisasi ruang = isi gudang **akhir** bulan (K-122) × ruang per m3 (1,25) ÷ kapasitas ruang (450). Di masukan ini 0,2002; 0,3480; 0,3143, selalu di bawah utilisasi penentu.

Input: L3.OPS39.BOBOT_MASUK_GUDANG, L3.OPS39.BOBOT_KELUAR_GUDANG, L3.OPS39.JAM_HANDLING, L3.OPS39.ORANG_PER_TITIK (mengisi L2.E1.BOBOT_MASUK, L2.E1.BOBOT_KELUAR, L2.E1.JAM_ORANG_UNIT, L2.E1.ORANG_PER_LINI; jangan mengisi keempat baris engine itu), L2.E1.JAM_MESIN_UNIT, L2.E1.RUANG_UNIT, L2.E1.KAP_RUANG, L2.E1.HC_HARIAN (hanya cek, memo).

---

## D. Input operasi, beban freight, dan isi gudang

### D.1 Engine operasi freight (E6)

**K-21 Pemakaian solar serta pelumas dan ban.** Pemakaian per moda × input = km total (K-20) × standar per km × (1 + persen selisih pemakaian input itu). Pemakaian per input = jumlah semua moda. Selisih pemakaian hanya diisi untuk solar (2%). Kelompok input ada di atribut anggota: solar `BBM`, pelumas dan ban `PERAWATAN`.
Input: L2.E6.STANDAR, L2.E6.SELISIH_PAKAI, L2.E6.JENIS_INPUT (lewat atribut `anggota.csv`).

**K-22 Harga, pembelian, dan stok input.** Per input:
- Harga beli = harga rupiah × (1 + skenario bahan × (1 − porsi mengikuti energi) + skenario energi × porsi mengikuti energi). Tidak diindeks inflasi.
- Target stok akhir = pemakaian **bulan berikut** (K-03) × hari stok ÷ hari kalender **bulan itu**.
- Jumlah dibeli = pemakaian + target stok akhir − stok akhir bulan lalu, **minimal nol** (batas ini tidak mengikat di masukan ini).
- Stok akhir = stok akhir bulan lalu + jumlah dibeli − pemakaian. Nilai pembelian = jumlah dibeli × harga beli.

Jumlah nilai pembelian kedua input adalah "pembelian bahan" E6: dasar PPN masukan (K-81) dan utang usaha (K-91).
Input: L2.E6.HARGA_LOKAL, L2.E6.PORSI_ENERGI, L2.E6.DIO_INPUT.
Saldo awal: L2.E6.STOK_UNIT per input.

**K-23 Persediaan input dan beban input.** Per input:
- Harga rata-rata = (saldo Rp akhir bulan lalu + nilai pembelian) ÷ (stok akhir bulan lalu + jumlah dibeli); nol bila pembaginya nol.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − pemakaian × harga rata-rata.
- Beban BBM per moda = pemakaian solar × harga rata-rata solar. Beban ban dan pelumas per moda = pemakaian pelumas dan ban × harga rata-ratanya. Tidak ada input berkelompok `LAIN`.

Saldo awal: L2.E6.SALDO_BAHAN dan L2.E6.STOK_UNIT per input.

**K-24 Uang jalan, biaya rute, dan kasbon.** Per moda, jumlah atas kanal, masing-masing × indeks inflasi:
- uang jalan = shipment armada sendiri × uang jalan per shipment;
- biaya rute = shipment armada sendiri × biaya rute per shipment (hanya pickup spot, 25.000).

Saldo kasbon = jumlah uang jalan bulan itu × hari kasbon (3) ÷ hari kalender; dihitung ulang tiap bulan. Penanganan muatan kosong (nol).

**Uang jalan dibayar tunai lewat kasbon: tidak berakrual (K-66), tidak berutang (K-92), dan tidak berPPN masukan (K-81).** Bebannya tetap masuk beban pokok pickup (K-37). Biaya rute **tidak** diperlakukan begitu: ia tetap masuk overhead tunai, jadi berakrual, berutang lain-lain, dan masuk dasar PPN masukan.
Input: L2.E6.UJ_LAYANAN, L2.E6.RUTE_LAYANAN, L2.E6.HARI_KASBON, L2.E6.TARIF_TANGANI (kosong).
Saldo awal: L2.E6.KASBON_SALDO.

**K-25 Beban carrier dan vendor.** Per moda = jumlah atas kanal dari (shipment dilayani pihak ketiga, K-12 × tarif beli per shipment, K-13). Tidak diindeks. Pickup ikut di sini hanya untuk bagian yang diserahkan ke vendor. Beban carrier adalah bagian terbesar beban pokok (Januari 4.758.848.000) dan termasuk overhead tunai engine (K-66): kena PPN masukan, akrual, dan utang lain-lain, **bukan** utang usaha.

**K-26 Servis kendaraan.** Per moda = (km total × servis per km + unit tersedia × servis per unit per bulan) × indeks inflasi.
Input: L2.E6.SERVIS_KM, L2.E6.SERVIS_BULAN_UNIT.

**K-27 Perbaikan darurat dan klaim asuransi.** Biaya perbaikan darurat diisi nominal (pickup, Februari 6 juta), tidak diindeks, dan seluruhnya masuk beban pokok. Klaim asuransi yang pulih = biaya itu × porsi pulih (50%), diakui sebagai **pendapatan lain-lain** (K-100) pada bulan yang sama; tidak mengurangi beban pokok. Saldo piutang klaim akhir bulan dihitung ulang tiap bulan sebagai jumlah dua bagian:
- Klaim **bulan itu** yang belum cair = klaim pulih bulan itu (semua moda) × hari klaim (45) ÷ hari kalender bulan itu, **paling banyak** sebesar klaim bulan itu.
- Klaim **bulan lalu** yang belum cair = klaim pulih bulan lalu (semua moda) × (hari klaim − hari kalender **bulan itu**, minimal nol) ÷ hari kalender **bulan lalu**, **paling banyak** sebesar klaim bulan lalu. Bagian ini nol di Januari: saldo pembuka dianggap cair di Januari.

Klaim yang lebih lama dari bulan lalu tidak pernah ikut. Di masukan ini Januari nol; Februari 3.000.000 (45 hari melebihi 28 hari, jadi seluruh klaim Februari); Maret 1.500.000 = 3.000.000 × (45 − 31) ÷ 28, seluruhnya sisa klaim Februari.
Input: L2.E6.DARURAT, L2.E6.KLAIM_PULIH_PCT, L2.E6.HARI_KLAIM.
Saldo awal: L2.E6.PIUTANG_KLAIM.

**K-28 Docking dan unit kelolaan engine.** Kosong. Kedelapan pickup dicatat di register aset lapis umum (K-60), jadi amortisasi docking, penyusutan unit kelolaan, dan laba pelepasannya nol.

Ketentuan bila kelak diisi (tidak hidup di masukan ini): unit kelolaan yang dilepas **tidak disusutkan di bulan lepas** dan sesudahnya. Porsi yang dilepas dihitung **rata-rata per kelas unit** (di paket ini per moda) = unit kelolaan dilepas ÷ unit kelolaan akhir bulan lalu (nol bila unit bulan lalu nol), bukan per unit tertentu. Cicilan saldo pembuka dan cicilan pembelian baru sama-sama turun menurut porsi itu, dan penyusutan pembelian baru paling sedikit nol.
Input (kosong): L2.E6.UNIT_LEPAS_KELOLA, L2.E6.DOCKING_BAYAR, L2.E6.INTERVAL_DOCKING, L2.E6.DOCKING_SISA_UMUR, L2.E6.HARGA_UNIT, L2.E6.UMUR_UNIT, L2.E6.HASIL_LEPAS_UNIT, L2.E6.UNIT_SISA_UMUR.
Saldo awal (nol): L2.E6.DOCKING_SALDO, L2.E6.UNIT_KELOLA, L2.E6.ASET_UNIT_SALDO. Baris memo L2.E6.BRUTO_BARU (harga perolehan pembelian yang masih dimiliki) tidak diisi dan mulai dari nol.

### D.2 Engine gudang konsolidasi (E1)

**K-122 M3 diterima dan isi gudang.** M3 diterima **bukan** m3 yang dikirim E6 (K-150), melainkan dihitung mundur dari m3 keluar:
- Target isi akhir = m3 keluar **bulan berikut** (K-03) × hari putaran (4; hari tunggu dan hari pengaman kosong) ÷ hari kalender **bulan itu**.
- Kebutuhan = m3 keluar + target isi akhir − isi akhir bulan lalu, **minimal nol** (tidak mengikat).
- M3 diterima = kebutuhan ÷ (1 − persen selisih terima 0,2%). Di masukan ini 769,8119; 612,9995; 866,6088.
- Isi akhir = isi akhir bulan lalu + m3 diterima × (1 − persen selisih terima) − m3 keluar.

Semuanya hanya kuantitas. Harga beli kosong, jadi nilai pembelian, biaya rata-rata, saldo persediaan Rp, beban pokok barang, dan klaim selisih terima nol. Bila kelak diisi, klaim selisih terima = m3 yang diklaim × harga perolehan per unit **tanpa** biaya proses sendiri, karena biaya proses sendiri tidak ditagihkan ke pemasok.
Input: L2.E1.SIKLUS_PESAN, L2.E1.SELISIH_TERIMA_PCT; kosong: L2.E1.LEAD_TIME, L2.E1.PENGAMAN.
Saldo awal: L2.E1.STOK_UNIT (95 m3); nol: L2.E1.SALDO_DAGANG, L2.E1.PENYISIHAN_SALDO, L2.E1.SALDO_PEMBIAYAAN.

---

## E. Upah, pool biaya, beban pokok, dan aliran antar-engine

"Tujuan PABRIK" dan kelompok SDM LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK di lapis umum berarti operasi freight **dan** gudang bersama-sama. Biayanya dibagi 45% ke E6 dan 55% ke E1 (K-152).

### E.1 Engine operasi freight (E6)

**K-29 Pool biaya operasi freight.** Sembilan pool, berurutan:

| No | Pool | Isi | Porsi variabel di masukan | Basis alokasi |
|---|---|---|---|---|
| 1 | sdm tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × porsi biaya bersama E6 | 20% | orang-hari siap |
| 2 | staf operasi | Biaya SDM kelompok STAF_PABRIK (K-58) × porsi E6 | kosong (tetap) | orang-hari siap |
| 3 | penyusutan operasi | Penyusutan aset tetap **dan aset hak guna** bertujuan PABRIK (K-62, K-64) × porsi E6 | kosong (tetap) | unit-hari siap |
| 4 | asuransi armada | Jumlah atas moda dari (unit tersedia × premi per unit per tahun) ÷ 12 × indeks inflasi | kosong (tetap) | unit-hari siap |
| 5 | izin dan lisensi | Dasar × indeks inflasi | kosong (tetap) | unit-hari siap |
| 6 | pemeliharaan armada | Bagian dasar: dasar × indeks inflasi | 40% | unit-hari siap |
| 7 | sistem pelacakan | Dasar × indeks inflasi | kosong (tetap) | unit-hari siap |
| 8 | utilitas operasi | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | 50% | unit-hari siap |
| 9 | rumah tangga operasi | Dasar × indeks inflasi | kosong (tetap) | orang-hari siap |

Karena unit-hari siap dan orang-hari siap keempat moda carrier nol, **seluruh** pool E6 jatuh ke pickup; moda carrier tidak memikul overhead apa pun.
Input: L2.E6.PREMI_UNIT_TAHUN, L2.E6.POOL_IZIN_DASAR, L2.E6.POOL_BENGKEL_DASAR, L2.E6.POOL_TELEMATIKA_DASAR, L2.E6.POOL_UTILITAS_DASAR, L2.E6.POOL_RT_DASAR; kosong: L2.E6.LUAS_ARMADA.

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool E6).** Pool 6 dan 8 punya tarif per **unit-hari siap** (bukan unit-hari terpakai). Bagian mengikuti kegiatan = tarif × jumlah unit-hari siap semua moda × indeks inflasi, dan untuk pool 8 juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool tunai (pool 4 sampai 9), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi (K-32).
- Bagian mengikuti kegiatan dibebankan langsung ke moda menurut porsi unit-hari siap, tanpa faktor serap.

Input: L2.E6.POOL_BENGKEL_TARIF, L2.E6.POOL_UTILITAS_TARIF.

**K-30 Pemisahan variabel dan tetap E6.** Bagian variabel pool = nilai pool (pool 6 dan 8: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap.
Input: L2.E6.POOL_VAR_PCT.

**K-31 Faktor serap dan beban kapasitas menganggur E6.** Faktor serap = yang lebih kecil antara 1 dan (utilisasi armada, K-19 ÷ utilisasi normal 0,80). Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Jumlah bagian tetap yang tidak terserap = beban kapasitas menganggur E6, di beban pokok bulan itu. Di masukan ini faktor serap 1; 0,8618; 1 dan beban menganggur hanya Februari (30.524.024).
Input: L2.E6.KAP_NORMAL.

**K-32 Alokasi pool E6.** (1) Kumpulkan sembilan pool, bagian dasar saja untuk pool 6 dan 8. (2) Pecah variabel dan tetap. (3) Hitung faktor serap. (4) Alokasikan (variabel + tetap terserap) tiap pool langsung ke moda menurut porsi basis moda itu; pool yang jumlah basisnya nol masuk beban kapasitas menganggur (tidak terjadi). (5) Tambahkan bagian mengikuti kegiatan (K-29a). Hasilnya **overhead per moda**.

**K-33 Upah pengemudi per moda.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian **kedua engine**, THR, bonus, BPJS) × porsi biaya bersama E6 (45%), dibagi ke moda menurut porsi kebutuhan awak (K-18). Hanya pickup yang punya awak, jadi seluruhnya ke pickup. Tidak terkena faktor serap.

**K-37 Beban pokok E6.** Per moda = upah pengemudi (K-33) + beban BBM dan beban ban dan pelumas (K-23) + servis (K-26) + perbaikan darurat bruto (K-27) + uang jalan dan biaya rute (K-24) + beban carrier (K-25) + overhead per moda (K-32). Untuk moda carrier isinya hanya beban carrier.
Beban pokok E6 = jumlah semua moda + beban kapasitas menganggur E6 (K-31) + varians (nol, K-06). Di masukan ini 5.143.453.864; 4.032.679.811; 5.830.029.961.
Input (kosong pada bulan BP): L2.E6.HPP_GL.

### E.2 Engine gudang konsolidasi (E1)

**K-129 Pool biaya gudang.** Sepuluh pool, berurutan:

| No | Pool | Isi | Porsi variabel di masukan | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama E1 | 20% | jam orang |
| 2 | staf gudang | Biaya SDM kelompok STAF_PABRIK × porsi E1 | kosong (tetap) | jam orang |
| 3 | penyusutan gudang | Penyusutan aset tetap **dan aset hak guna** bertujuan PABRIK × porsi E1 | kosong (tetap) | jam alat |
| 4 | listrik | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | 50% | jam alat |
| 5 | air dan utilitas | Bagian dasar: dasar × indeks inflasi | 50% | jam alat |
| 6 | pemeliharaan alat | Bagian dasar: dasar × indeks inflasi | 40% | jam alat |
| 7 | pemeliharaan bangunan | Dasar × indeks inflasi | kosong (tetap) | luas |
| 8 | keamanan dan kebersihan | Dasar × indeks inflasi | kosong (tetap) | luas |
| 9 | mutu dan opname | Dasar × indeks inflasi | kosong (tetap) | m3 keluar |
| 10 | asuransi gudang dan kargo | Dasar × indeks inflasi | kosong (tetap) | luas |

Hanya ada satu produk (kargo konsolidasi) dan semua basisnya tidak nol, jadi alokasi selalu 100% ke kargo itu.
Input: L3.OPS39.LISTRIK_GUDANG (mengisi L2.E1.POOL_LISTRIK_DASAR), L3.OPS39.PEML_GUDANG (mengisi L2.E1.POOL_PEML_BANG_DASAR), L3.OPS39.KEAMANAN_GUDANG (mengisi L2.E1.POOL_KEAMANAN_DASAR), L3.OPS39.ASURANSI_GUDANG (mengisi L2.E1.POOL_ASURANSI_STOK_DASAR); jangan mengisi keempat baris engine itu. Diisi langsung: L2.E1.POOL_AIR_DASAR, L2.E1.POOL_PEML_ALAT_DASAR, L2.E1.POOL_MUTU_DASAR, L2.E1.LUAS_PRODUK.

**K-129a Bagian pool yang mengikuti kegiatan (tarif pool E1).** Pool 4, 5, dan 6 punya tarif per **jam alat** (12.000; 1.500; 9.000). Bagian mengikuti kegiatan = tarif × jam alat gudang (K-121) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi). Ketentuannya sama dengan K-29a: jumlah yang dibayar = bagian dasar + bagian bertarif (pool tunai E1 = pool 4 sampai 10); hanya bagian dasar masuk K-130 sampai K-132; bagian bertarif dibebankan langsung ke kargo tanpa faktor serap.
Input: L2.E1.POOL_LISTRIK_TARIF, L2.E1.POOL_AIR_TARIF, L2.E1.POOL_PEML_ALAT_TARIF.

**K-130 Pemisahan variabel dan tetap E1.** Seperti K-30, dengan pool 4, 5, dan 6 dihitung dari bagian dasar saja.
Input: L2.E1.POOL_VAR_PCT.

**K-131 Faktor serap dan beban kapasitas menganggur E1.** Faktor serap = yang lebih kecil antara 1 dan (yang **lebih tinggi** antara utilisasi penentu dan utilisasi ruang, K-121 ÷ utilisasi normal gudang 0,80). Bagian tetap yang tidak terserap = beban kapasitas menganggur E1. Di masukan ini faktor serap 1; 0,9233; 1 dan beban menganggur hanya Februari (16.985.157). Faktor serap kedua engine terpisah.
Input: L3.OPS39.UTIL_NORMAL_GUDANG (mengisi L2.E1.KAP_NORMAL; jangan mengisi L2.E1.KAP_NORMAL).

**K-132 Biaya gudang per produk.** (Variabel + tetap terserap) kesepuluh pool + bagian mengikuti kegiatan (K-129a), seluruhnya ke kargo konsolidasi.

**K-133 Upah gudang.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58, termasuk upah harian **kedua engine**) × porsi biaya bersama E1 (55%), dibagi menurut jam orang (satu produk: seluruhnya). Tidak terkena faktor serap.

**K-137 Beban pokok E1.** Biaya layan gudang (upah gudang K-133 + biaya gudang K-132) + beban kapasitas menganggur E1 (K-131) + beban pokok ketiga jasa (K-111) + varians (nol) + semua pos barang (nol, K-112). Di masukan ini 657.775.871; 598.166.737; 717.212.498. Biaya gudang tidak pernah dikapitalisasi ke persediaan.
Input (kosong pada bulan BP): L2.E1.GL_LISTRIK, L2.E1.GL_AIR, L2.E1.GL_PEML_ALAT, L2.E1.GL_PEML_BANG, L2.E1.GL_KEAMANAN, L2.E1.GL_MUTU, L2.E1.GL_ASURANSI_STOK.

### E.3 Aliran antar-engine dan lingkup

**K-150 Volume LCL dari E6 ke gudang E1.** M3 konsolidasi per kanal = shipment yang **diisi** untuk moda **laut LCL konsolidasi** kanal itu (K-12, **sebelum** skenario volume) × volume m3 per shipment LCL kanal itu (K-10). Di masukan ini kontrak 560; 400; 620 dan spot 288; 198,4; 320. Moda lain tidak masuk gudang. M3 ini adalah m3 **sebelum** porsi yang ditangani dan **sebelum** skenario volume; keduanya baru dikalikan di K-110.

**K-151 Volume jasa E1 dari kedua engine.** Semua shipment di sini adalah shipment terjual kedua kanal (K-12), termasuk yang diangkut carrier:
- jasa kepabeanan dan dokumen = porsi kepabeanan (55%) × (laut FCL + laut LCL konsolidasi + udara). Darat dan pickup tidak ikut;
- jasa agen tujuan = porsi agen (30%) × (laut FCL + laut LCL konsolidasi + udara + darat dan domestik). Pickup tidak ikut;
- jasa handling konsolidasi = m3 **keluar** gudang kedua kanal (K-110, sesudah skenario volume satu kali), bukan m3 diterima.

Contoh Januari: 0,55 × (84 + 230 + 110) = 233,2; 0,3 × (424 + 160) = 175,2; 791,2.
Input: L3.OPS39.PORSI_KEPABEANAN, L3.OPS39.PORSI_AGEN.

**K-152 Biaya bersama lapis umum.** Biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58) serta penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) dihitung **sekali** di lapis umum, lalu dibagi dengan porsi tetap: E6 45%, E1 55%. Porsi yang sama berlaku untuk **semua** jenis biaya itu, tanpa penelusuran: penyusutan bangunan gudang pun 45% dipikul E6, dan penyusutan pickup 55% dipikul E1. Kedua porsi diisi terpisah dan tidak dipaksa berjumlah 1 (di masukan ini tepat 1). Jumlah yang dibagi di masukan ini 526.330.747; 561.376.341; 566.169.287.
Input: L3.OPS39.PORSI_BERSAMA_FREIGHT (mengisi L2.E6.PORSI_BERSAMA), L3.OPS39.PORSI_BERSAMA_GUDANG_KONSOL (mengisi L2.E1.PORSI_BERSAMA). Jangan mengisi kedua baris engine itu.

**K-153 Upah harian kedua engine.** Upah harian dan premi pengemudi (E6) dan borongan stuffing (E1) dijumlah lebih dahulu di lapis umum (K-52), masuk biaya SDM LANGSUNG, baru dibagi 45 : 55. Jadi borongan gudang ikut dipikul pickup dan premi pengemudi ikut dipikul gudang.

**K-154 Penjualan internal dan eliminasi.** Tidak ada. Porsi internal kedua engine kosong; aliran K-150 dan K-151 hanya kuantitas, tanpa harga transfer. Tidak ada eliminasi di pendapatan, beban pokok, PPN, atau utang.
Input (kosong): L2.E6.PORSI_INTERNAL, L2.E1.PORSI_INTERNAL.

**K-155 Penjumlahan kedua engine di lapis umum.** Lapis umum memakai jumlah E6 + E1:

| Pos lapis umum | E6 | E1 |
|---|---|---|
| Pendapatan neto, dasar tagihan, dan dasar PPN per kanal | K-16 | nol |
| Pendapatan tunai tanpa kanal | nol | pendapatan jasa (K-111) |
| Unit terjual per kanal (dasar ongkos kirim, K-40) | shipment | m3 keluar |
| Beban pokok | K-37 | K-137 |
| Pembelian bahan | solar, pelumas dan ban (K-22) | nol |
| Persediaan | solar, pelumas dan ban (K-23) | nol |
| Aset operasi lain | kasbon (K-24) + piutang klaim (K-27) | nol |
| Pendapatan lain-lain | klaim asuransi pulih (K-27) | nol |
| Overhead tunai | pool 4–9 termasuk bagian bertarif + servis + biaya rute + beban carrier + perbaikan darurat; **tanpa** uang jalan (K-24) | pool 4–10 termasuk bagian bertarif |
| Beban penjualan khusus engine | K-17 | nol |
| Upah harian | K-52 | K-52 |
| Liabilitas operasi lain, beban keuangan engine, aset kelolaan engine | nol | nol |

**K-156 Lingkup dimensi.** Kanal dipakai bersama kedua engine dan lapis umum. Huruf `v` berarti moda di E6 dan jasa di E1; huruf `g` berarti sembilan pool di E6 dan sepuluh pool di E1. Moda, input `m`, dan pool E6 tidak pernah dijumlah dengan jasa, aktivitas, dan pool E1; yang dijumlah hanya pos di K-155.

---

## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Kosong (nol) di OPS-39. Bila diisi: (shipment E6 + m3 keluar E1) per kanal × ongkos kirim per unit, kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Pendapatan neto freight per kanal (K-16) × persen komisi kanal itu. Di masukan ini hanya spot, 1,5%. Pendapatan jasa (K-111) tidak ikut dasar. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan, tidak diindeks. Di masukan ini hanya pelanggan kontrak, 15 juta di Maret. Kena PPN masukan dan masuk utang lain-lain; tidak masuk akrual.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman lapis umum (nol) + komisi (K-41) + promosi (K-42) + listing (K-43) + biaya SDM kelompok JUAL (K-58) + penyusutan aset register bertujuan JUAL (kendaraan pemasaran, Januari dan Februari saja) + beban kerugian piutang (K-90, bisa negatif) + beban penjualan khusus engine (hanya E6, K-17).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini tujuh pos diisi (sewa kantor, listrik dan air, telepon dan internet, ATK, jasa profesional, TI, administrasi bank) untuk dua departemen; jumlah dasarnya 96 juta per bulan. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (20 juta × 25% = 5 juta per bulan), tidak diindeks. Dibayar tunai di bulan yang sama dan tidak kena PPN. Ini **bukan** biaya bersama kedua engine (K-152).

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (pengemudi dan kru gudang), TIDAK_LANGSUNG, STAF_PABRIK (staf operasi dan gudang), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar (30, 6, 16, 10, 12) + jumlah khusus (kosong). Kebutuhan awak (K-18) dan kebutuhan operator gudang (K-121) tidak mengubahnya. Pekerja harian tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong).

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (diisi untuk LANGSUNG 10% dan TIDAK_LANGSUNG 5%).
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian, premi, dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = bagian E6 + bagian E1, masing-masing × indeks upah × (1 + skenario upah):
- **E6** (pos rinci upah variabel E6) = jumlah atas moda dan kanal dari shipment **armada sendiri** × jam harian per shipment × tarif jam harian, ditambah shipment armada sendiri × premi pengemudi per shipment. Jam harian hanya di pickup spot (1 jam). Januari: (60 × 25.000 + 169 × 15.000 + 60 × 20.000) × 1,05 = 5.496.750.
- **E1** (pos rinci upah variabel E1) = jumlah jam orang aktivitas berbasis JAM × tarif jam harian + jumlah atas aktivitas berbasis BORONG dari (m3 ditangani, K-121 × tarif borongan per m3). Di masukan ini terima dan cek serta simpan dan konsolidasi berbasis BULANAN (tanpa upah harian); hanya stuffing dan muat berbasis BORONG (9.000 per m3). Januari: 791,2 × 9.000 × 1,05 = 7.476.840.

Kedua engine tidak punya biaya shift tambahan.
Input: L2.E6.JAM_ORANG_LAYANAN, L2.E6.PREMI_LAYANAN, L1.9.TARIF_JAM_HARIAN, L2.E1.BASIS_UPAH (lewat atribut `anggota.csv`), L2.E1.TARIF_BORONG.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus (di masukan: 2, jadi utang bonus nol di akhir Februari dan mulai terakru lagi di Maret).
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (di masukan ini batas hanya untuk Kesehatan 12 juta dan JP 10 juta). Dasar iuran tidak termasuk lembur. Iuran atas upah harian, premi, dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian, premi, dan borongan kedua engine bulan itu, hanya LANGSUNG) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diisi langsung. Seluruhnya disajikan di beban umum (tidak dialokasi ke engine) dan bersifat nonkas. Pembayaran pesangon (Februari 30 juta) mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik; Maret 15 juta) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian kedua engine (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG: 45% ke upah pengemudi (K-33), 55% ke upah gudang (K-133);
- TIDAK_LANGSUNG: 45% ke pool 1 E6 (K-29), 55% ke pool 1 E1 (K-129);
- STAF_PABRIK: 45% ke pool 2 E6, 55% ke pool 2 E1;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini forklift baru dibelanjakan 450 juta di Februari dan siap pakai bulan itu juga, jadi saldo AdP akhir bulan selalu nol.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Contoh: armada pickup (2.800 − 560 juta) ÷ 96 = 23.333.333; forklift baru (450 − 45 juta) ÷ 96 = 4.218.750 mulai Februari. Penyusutan per tujuan:
- PABRIK (armada pickup, bangunan gudang konsolidasi, forklift dan rak gudang, forklift baru) dibagi 45 : 55 ke pool 3 kedua engine (K-29, K-129), **bukan** menurut pemakai asetnya;
- JUAL (kendaraan pemasaran) ke beban penjualan;
- UMUM (peralatan kantor dan sistem) ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan pemasaran dilepas Maret dengan hasil 150 juta (nilai buku akhir Februari 140 juta, laba 10 juta).
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini satu sewa, perluasan gudang konsolidasi (tujuan **PABRIK**): mulai Februari, 40 juta per bulan untuk 36 bulan, diskonto 11% setahun. Pembayaran diisi untuk Februari dan Maret saja; nilai kini memakai pembayaran bulan mulai sepanjang masa sewa.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar (di masukan ini 1.232.994.760).
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa (34.249.854 per bulan), mulai bulan mulai sewa. Karena tujuannya PABRIK, penyusutannya masuk pool 3 **kedua** engine, 45 : 55, walaupun yang disewa adalah gudang.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak; cicilan berhenti saat saldo pembuka habis. Di masukan ini sisa masa 2 bulan: 6 juta ÷ 2 = 3 juta di Januari dan Februari, nol di Maret; pembayaran Januari 24 juta bermasa 12 bulan menambah 2 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai kedua engine) bulan itu × hari akrual ÷ hari kalender.
- **Overhead tunai E6** = pool 4 sampai 9 (bagian dasar dan bagian bertarif, K-29a) + servis (K-26) + biaya rute (K-24) + **beban carrier dan vendor semua moda** (K-25) + perbaikan darurat bruto (K-27). **Uang jalan tidak termasuk**, karena dibayar tunai lewat kasbon (K-24). Di masukan ini 4.859.396.341; 3.742.853.994; 5.522.346.058.
- **Overhead tunai E1** = pool 4 sampai 10 (bagian dasar dan bagian bertarif, K-129a). Di masukan ini 65.174.312; 63.530.911; 66.825.237. Beban pokok jasa (K-111) **tidak** termasuk.

Uang jalan, pembelian solar dan pelumas, beban penjualan, dan upah harian tidak masuk dasar akrual. Akrual tanpa PPN. Saldo pembuka akrual dan utang lain-lain dipakai **apa adanya** dari masukan dan tidak dihitung ulang tanpa uang jalan, jadi arus kas operasi dan kas Januari bisa memuat penyesuaian sekali. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input (kosong): L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas). Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70. Di masukan ini saldo pembuka revolver nol dan kas (sekitar 6,04 M; 5,74 M; 4,42 M) selalu di atas kas minimum 2 M, jadi revolver tidak bergerak.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72† Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu. Di masukan ini dividen 800 juta dibayar Maret; tidak ada setoran modal.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Dasar = jumlah atas kanal dari (pendapatan neto freight kanal itu, K-16 × porsi kena PPN kanal itu, di masukan ini **10%** untuk kedua kanal) + **seluruh** pendapatan jasa pendukung (K-111, tanpa porsi, jadi 100%). PPN keluaran = dasar × tarif PPN (11%). Januari: (6.197.236.672 × 0,1 + 669.112.000) × 0,11 = 141.771.923. Klaim asuransi yang pulih, hasil pelepasan aset, talangan (K-93a), dan uang muka pelanggan tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian solar, pelumas dan ban (K-22) + dasar pembelian non-bahan + belanja modal (K-61). Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai kedua engine (K-66, **termasuk beban carrier penuh**, **tanpa** uang jalan) + pengiriman lapis umum (nol) + promosi + listing + beban penjualan khusus engine (K-17). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (90%). Satu porsi berlaku untuk semua jenis pembelian; beban carrier **tidak** dikecilkan walaupun pendapatan freight hanya 10% kena PPN.

Tidak masuk dasar PPN masukan: uang jalan (K-24), gaji, upah, BPJS, komisi, beban pokok jasa pendukung (K-111), talangan, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif). Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldo pembuka 45 juta disetor Januari, lalu saldo **negatif di ketiga bulan** dan makin besar (sekitar −361 juta; −693 juta; −1.108 juta), jadi setoran Februari dan Maret nol.

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (nol di masukan ini; bila diisi, dikurangkan sekali dari angka kumulatif). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Koreksi fiskal positif menambah penghasilan kena pajak (5 juta per bulan).
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Di masukan ini saldo positif di ketiga bulan. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi langsung. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi. Di masukan ini saldonya aset dan turun setiap bulan (beban 1, 2, 2 juta).
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-39 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto **freight** kanal bulan itu (K-16) × (1 + porsi kena PPN × tarif PPN, yaitu 1,011) × hari piutang (DSO; kontrak 45, spot 14) ÷ hari kalender. Pendapatan jasa pendukung **tidak** masuk piutang (K-111). Hari piutang kontrak lebih panjang dari satu bulan, jadi saldonya melebihi tagihan satu bulan; tidak dibatasi. Cadangan kerugian per kanal = saldo piutang (termasuk PPN) × persen cadangan (1% dan 2%). Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (di beban penjualan; negatif di Januari dan Februari). Uang muka pelanggan tidak dipotong dari piutang. Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha.** Saldo = pembelian solar, pelumas dan ban bulan itu (K-22) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender. Utang kepada carrier **tidak** di sini (K-92).
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain.** Saldo = dasar pembelian non-bahan (K-81, termasuk beban carrier, **tanpa** uang jalan) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain (30) ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal dan uang jalan tidak menimbulkan utang. Saldo pembuka utang lain-lain dipakai apa adanya dari masukan (K-66).
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pelanggan (hanya spot: 120, 90, 140 juta) dan uang muka pemasok (250, 200, 300 juta) diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-93a Piutang dana talangan pelanggan.** Bea dan pajak yang dibayar atas nama pelanggan **bukan** pendapatan dan **bukan** beban; tidak kena PPN dan tidak masuk piutang usaha atau cadangan kerugian. Saldo piutang talangan = talangan bulan itu × hari tagih talangan (18) ÷ hari kalender (551.612.903; 488.571.429; 609.677.419), dihitung ulang tiap bulan. Hanya perubahan saldonya yang memengaruhi kas (operasi).
Input: L3.OPS39.TALANGAN_BULAN (mengisi L1.14.TALANGAN), L3.OPS39.HARI_TAGIH_TALANGAN (mengisi L1.14.HARI_TAGIH_TALANGAN). Jangan mengisi L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN.
Saldo awal: L1.14.PIUTANG_TALANGAN (560 juta).

**K-94† Persediaan di neraca.** Persediaan = saldo solar serta pelumas dan ban E6 (K-23). Isi gudang konsolidasi (K-122) bukan persediaan.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (kasbon, K-24, dan piutang klaim, K-27) + piutang talangan (K-93a) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Utang usaha (K-91) + utang lain-lain (K-92) + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (nol). Saldo PPN yang lebih bayar mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih = pendapatan neto freight kedua kanal (K-16) + pendapatan jasa pendukung (K-111). Di masukan ini 6.866.348.672; 5.220.509.304; 7.616.412.656
- − Beban pokok penjualan = beban pokok E6 (K-37) + beban pokok E1 (K-137)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset (K-63) + input lain-lain − beban provisi + klaim asuransi yang pulih (K-27)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset register + penyusutan aset hak guna, yaitu **seluruh** penyusutan bulan itu (termasuk yang masuk pool kedua engine). EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian (nol) + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset (K-63)
  - − kenaikan aset modal kerja (K-95, termasuk piutang talangan)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja (pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba; Maret 15 juta)

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk atas belanja modal), klaim yang pulih, talangan, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih.

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81.
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.
- OCI pengukuran kembali = − pengukuran kembali imbalan kerja (K-57); OCI lindung nilai nol.

---

## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Pos per moda atau per moda × kanal ditulis untuk semua anggota; yang tidak berisi bernilai nol. Pos bernama sama di E6 dan E1 adalah pos berbeda.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS39.CW_SHIPMENT | Berat ditagih per shipment (K-10) = yang lebih besar antara berat aktual dan berat volumetrik; **sebelum** dibatasi kapasitas ruang; kg per satu shipment, bukan jumlah bulan. |
| L3.OPS39.HARGA_SHIPMENT | Tarif jual per shipment (K-13) = sell rate × muatan efektif; **tidak** termasuk skenario harga, biaya tambahan, jam lewat, dan potongan. |
| L3.OPS39.BUY_SHIPMENT | Tarif beli per shipment (K-13) = buy rate × muatan efektif; dihitung untuk satu shipment penuh dan **tidak** dikalikan porsi carrier. |
| L2.E6.VOL_SENDIRI | Shipment dilayani armada sendiri (K-12) = shipment terjual × (1 − porsi carrier); nol untuk moda carrier. |
| L2.E6.PDPT_KOTOR | Pendapatan tarif dasar (K-13) = shipment terjual × tarif jual; **termasuk** shipment yang diangkut carrier; **tidak** termasuk biaya tambahan, jam lewat, dan PPN; sebelum potongan dan klaim. |
| L2.E6.PDPT_TAMBAHAN | Biaya tambahan ditagih (K-14) = **seluruh** shipment terjual × biaya tambahan per shipment; **tidak** termasuk jam lewat. |
| L2.E6.DISKON | Potongan (K-15) = pendapatan tarif dasar × persen potongan; dasarnya **tanpa** biaya tambahan; **tidak** termasuk klaim; angka positif. |
| L2.E6.PDPT_NETO | Pendapatan neto freight (K-16) = tarif dasar + tambahan + jam lewat − potongan − klaim; **tidak** termasuk pendapatan jasa E1 dan klaim asuransi yang pulih; **tidak** dikurangi beban carrier dan komisi. |
| L2.E6.SEWA_VENDOR | Beban carrier dan vendor per moda (K-25) = shipment dilayani pihak ketiga × tarif beli; tidak diindeks; **tidak** termasuk biaya jasa E1. |
| L2.E6.UNIT_HARI_SIAP | Unit-hari siap per moda (K-18) = unit tersedia × (hari kerja + libur beroperasi − hari tidak siap); nol untuk moda carrier. |
| L2.E6.JARAK_TOTAL | Km total per moda (K-20) = km bermuatan armada sendiri ÷ (1 − porsi km kosong); **termasuk** km kosong; **tidak** termasuk shipment yang diserahkan ke vendor. |
| L2.E6.PAKAI | Pemakaian per moda × input (K-21); **termasuk** selisih pemakaian; satuan input, bukan rupiah. |
| L2.E6.BELI_UNIT | Jumlah solar serta pelumas dan ban dibeli (K-22) = pemakaian + target stok − stok lalu, minimal nol; satuan input, bukan rupiah. |
| L2.E6.HARGA_RATA | Harga rata-rata tertimbang per input (K-23), dari saldo lalu + pembelian; **bukan** harga beli bulan itu. |
| L2.E6.SALDO_BAHAN | Saldo Rp akhir per input (K-23); **tidak** termasuk PPN dan kasbon. |
| L2.E6.BEBAN_SERVIS | Servis per moda (K-26) = (km total × servis per km + unit × servis per unit) × indeks inflasi; **tidak** termasuk perbaikan darurat, ban dan pelumas, dan pool pemeliharaan armada. |
| L2.E6.BEBAN_UJ | Uang jalan per moda (K-24) = shipment armada sendiri × uang jalan × indeks inflasi; **tidak** termasuk biaya rute dan premi pengemudi; dibayar tunai lewat kasbon, jadi tidak berakrual, berutang, atau berPPN masukan. |
| L2.E6.UPAH_VARIABEL | Upah harian dan premi pengemudi E6 (K-52), sudah × indeks upah; **tidak** termasuk borongan gudang E1, gaji bulanan, THR, bonus, BPJS, dan uang jalan; tanpa biaya shift; sebelum porsi bersama. |
| L2.E6.UPAH_ARMADA | Upah pengemudi per moda (K-33) = 45% × **seluruh** biaya SDM LANGSUNG (termasuk upah harian kedua engine, THR, bonus, BPJS); **tidak** termasuk TIDAK_LANGSUNG dan STAF_PABRIK. |
| L2.E6.UTIL_ARMADA | Utilisasi armada (K-19) = unit-hari terpakai ÷ unit-hari siap; **tidak** memuat shipment vendor dan tidak dibatasi 1. |
| L2.E6.FAKTOR_SERAP | Faktor serap E6 (K-31) = min(1; utilisasi armada ÷ 0,80). |
| L2.E6.IDLE | Beban kapasitas menganggur E6 (K-31) = bagian tetap pool dasar yang tidak terserap; **tidak** termasuk bagian bertarif, upah pengemudi, dan beban menganggur E1. |
| L2.E6.OVH_ARMADA | Overhead per moda (K-32) = alokasi (variabel + tetap terserap) sembilan pool + bagian bertarif; **tidak** termasuk upah pengemudi, servis, dan beban menganggur. |
| L2.E6.HPP | Beban pokok per moda (K-37), semua komponennya; **tidak** termasuk beban kapasitas menganggur. |
| L3.OPS39.GP_PER_KG | (Pendapatan neto freight per shipment − beban pokok per shipment) ÷ jumlah muatan efektif kedua kanal. Per moda: pendapatan neto (K-16) dan beban pokok (K-37) masing-masing dijumlah atas kanal lalu dibagi shipment terjual kedua kanal; pembaginya adalah muatan efektif **per shipment** pelanggan kontrak **ditambah** pelanggan spot (K-11), dijumlah apa adanya tanpa ditimbang shipment. **Tidak** memuat beban menganggur. |
| L3.OPS39.M3_KONSOL | M3 konsolidasi per kanal (K-150) = shipment LCL yang diisi × m3 per shipment; **sebelum** porsi yang ditangani dan **sebelum** skenario volume. |
| L2.E1.VOL_JUAL_BP | M3 keluar gudang per kanal (K-110) = m3 konsolidasi × porsi ditangani × (1 + skenario volume); faktor skenario hanya sekali. |
| L2.E1.BELI_UNIT | M3 diterima (K-122) = kebutuhan ÷ (1 − selisih terima); **termasuk** m3 selisih terima; **bukan** m3 konsolidasi K-150. |
| L2.E1.STOK_UNIT | Isi gudang akhir (K-122), m3; milik pelanggan, tanpa nilai rupiah. |
| L2.E1.UNIT_AKTIVITAS | M3 ditangani per aktivitas (K-121) = m3 diterima × porsi masuk + m3 keluar × porsi keluar. |
| L2.E1.UTILISASI | Utilisasi per aktivitas (K-121) = yang terbesar dari rasio jam alat, rasio kapasitas m3, dan rasio jam orang; **tidak** memuat utilisasi ruang. |
| L2.E1.UPAH_VARIABEL | Upah borongan gudang E1 (K-52) = m3 stuffing × tarif borongan × indeks upah; **tidak** termasuk upah harian dan premi E6 dan gaji bulanan; tanpa biaya shift; sebelum porsi bersama. |
| L2.E1.OVH_GERAK | Bagian mengikuti kegiatan ketiga pool gudang (K-129a) = (12.000 + 1.500 + 9.000) × jam alat × indeks inflasi; **tanpa** faktor serap. |
| L2.E1.FAKTOR_SERAP | Faktor serap E1 (K-131) = min(1; max(utilisasi penentu, utilisasi ruang) ÷ 0,80). |
| L2.E1.IDLE | Beban kapasitas menganggur E1 (K-131); **tidak** termasuk bagian bertarif, upah gudang, dan beban menganggur E6. |
| L2.E1.BIAYA_LAYAN | Biaya layan gudang (K-137) = upah gudang (55% SDM LANGSUNG, K-133) + biaya gudang (K-132); **tidak** termasuk beban menganggur dan beban pokok jasa. |
| L3.OPS39.VOL_KEPABEANAN | Volume jasa kepabeanan (K-151) = 55% × (FCL + LCL + udara), kedua kanal; **tidak** termasuk darat dan pickup. |
| L3.OPS39.VOL_AGEN | Volume jasa agen tujuan (K-151) = 30% × (FCL + LCL + udara + darat), kedua kanal; **tidak** termasuk pickup. |
| L2.E1.PDPT_JASA | Pendapatan per jasa (K-111) = volume × tarif; tidak diindeks, tanpa PPN; **tidak** termasuk pendapatan freight dan talangan. |
| L2.E1.HPP_JASA | Beban pokok per jasa (K-111) = volume × biaya per unit × indeks inflasi; **tidak** termasuk biaya layan gudang dan beban carrier. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. Akun neraca = saldo akhir bulan (aset debit positif, liabilitas dan ekuitas kredit negatif). Beban dicatat **menurut sifat** dan **sebelum** dibagi ke engine: gaji pengemudi dan kru gudang di akun SDM, penyusutan di akun PENY dan PENY_ROU. Tidak ada eliminasi antar-engine.

Kontrol TB: jumlah semua akun neraca = 0, dan jumlah akun laba rugi **tanpa IDLE** = − laba bersih kumulatif. IDLE hanya menunjukkan bagian overhead yang tidak terserap; biayanya sudah ada di akun sifatnya, jadi jangan dijumlahkan lagi.

| Akun | Engine | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| ARM_PDPT_DASAR | E6 | pendapatan tarif dasar (K-13), sebelum potongan dan klaim; kredit |
| ARM_PDPT_TAMBAHAN, ARM_PDPT_LEWAT | E6 | biaya tambahan ditagih; jam lewat (K-14); kredit |
| POTONGAN, KLAIM | E6 saja | K-15; debit |
| ARM_PDPT_KLAIM | E6 | klaim asuransi yang pulih (K-27); kredit |
| PDPT_JASA | E1 | pendapatan ketiga jasa (K-111); kredit |
| HPP_JASA | E1 | beban pokok ketiga jasa (K-111) |
| ARM_SEWA_VENDOR | E6 | beban carrier dan vendor semua moda (K-25) |
| ARM_BBM, ARM_BAHAN_AWAT | E6 | beban solar; beban pelumas dan ban (K-23) |
| ARM_SERVIS, ARM_DARURAT | E6 | K-26; perbaikan darurat bruto (K-27) |
| ARM_UJ, ARM_RUTE | E6 | uang jalan; biaya rute (K-24) |
| OVH_ARM_ASURANSI, OVH_ARM_IZIN, OVH_ARM_TELEMATIKA, OVH_ARM_RT | E6 | pool 4, 5, 7, 9 (K-29), penuh sebelum faktor serap |
| OVH_ARM_BENGKEL, OVH_ARM_UTILITAS | E6 | pool 6 dan 8: bagian dasar **+** bagian bertarif (K-29a) |
| GDG_LISTRIK, GDG_AIR, GDG_PEML_ALAT | E1 | pool 4, 5, 6: bagian dasar **+** bagian bertarif (K-129a) |
| GDG_PEML_BANG, GDG_KEAMANAN, GDG_MUTU, GDG_ASURANSI | E1 | pool 7 sampai 10 (K-129) |
| IDLE | E6 + E1 | beban kapasitas menganggur **kedua** engine (K-31, K-131); hanya Februari berisi, 47.509.181 |
| JUAL_KHUSUS | E6 | beban penjualan khusus engine (K-17) |
| GAJI_POKOK | umum | gaji bulanan termasuk tunjangan dan lembur, kelima kelompok (K-51); tanpa upah harian |
| UPAH_HARIAN | E6 + E1 | upah harian dan premi E6 + borongan E1 (K-52) |
| THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | umum | beban akrual kelima kelompok (K-53 sampai K-55), bukan pembayarannya |
| IMBALAN | umum | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| KOMISI, PROMOSI, LISTING | umum | K-41, K-42, K-43 |
| CKPN_BEBAN | umum | beban kerugian piutang (K-90); saldonya kredit di ketiga bulan |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PROFESIONAL, GA_TI, GA_BANK | umum | beban umum tunai yang diisi (K-45), jumlah kedua departemen; tujuh akun GA lain nol |
| JASA_MANAJEMEN | umum | alokasi biaya bersama antarentitas (K-45), 5 juta per bulan |
| AMORT_PREPAID | umum | K-65 |
| PENY, PENY_ROU | umum | penyusutan register semua tujuan (K-62); penyusutan aset hak guna (K-64) |
| BUNGA_BANK, BUNGA_SEWA | umum | bunga pinjaman (K-70); bunga sewa (K-64) |
| PDPT_BUNGA, LAIN_LAIN | umum | input bulanan (K-100); kredit |
| LABA_JUAL_ASET | umum | laba pelepasan aset register (K-63); kredit |
| PROVISI_BEBAN | umum | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | umum | K-83, K-85 |
| PPN_MASUK, PPH25 | umum | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) dan jumlah PPh 25 dibayar sejak Januari; debit |
| UTANG_PPN | umum | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| UTANG_PPH | umum | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| SALDO_LABA | umum | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| ARM_PERS_OPS, ARM_UM_OPS, ARM_PIUTANG_KLAIM | E6 | persediaan solar, pelumas dan ban (K-23); kasbon (K-24); piutang klaim asuransi (K-27) = klaim bulan itu ditambah sisa klaim bulan lalu yang belum cair |
| PIUTANG_TALANGAN | umum | piutang dana talangan (K-93a) |
| ASET_TETAP, AKUM, ADP | umum | harga perolehan, akumulasi penyusutan (kredit), aset dalam penyelesaian (nol) |
| akun neraca lain yang berisi | umum | saldo pos itu: KAS, PIUTANG (bruto), CKPN (kredit), UM_BELI (uang muka pemasok), PREPAID, ROU, ASET_PAJAK_TANGGUHAN (bertanda), UTANG_USAHA, UTANG_LAIN, UM_JUAL (uang muka pelanggan), AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI |
| akun yang nol di ketiga bulan | E1 | PENJ_DAGANG, PROMO_RAFAKSI, RETUR, HPP, RUSAK_RETUR, SUSUT_SELISIH, AFKIR, BEBAN_NRV, BEBAN_KLAIM_TOLAK, PENGURANG_PRINSIPAL, PERS_DAGANG, PENYISIHAN_PERS, PIUTANG_PRINSIPAL, UM_PRINSIPAL, UTANG_PEMBIAYAAN, BEBAN_BUNGA_STOK, KIRIM_BBM, KIRIM_PERAWATAN, KIRIM_TOL, KIRIM_JASA, BIAYA_SALURAN, BEBAN_GARANSI, VARIANS_GUDANG (K-112) |
| akun yang nol di ketiga bulan | E6 | ARM_TANGANI, ARM_INPUT_LAIN, ARM_DOCKING, ARM_ASET_UNIT, ARM_AMORT_DOCKING, ARM_PENY_UNIT, VARIANS |
| akun yang nol di ketiga bulan | umum | KIRIM, PPH_FINAL, UTANG_PPH_FINAL, SELISIH_KURS, DERIVATIF, DERIVATIF_LR, KAS_DIBATASI_LAIN |

Akun HPP nol karena hanya memuat beban pokok **barang**; beban pokok laporan (K-100) tersebar di akun sifat di atas.

### O.3 Pos memo yang tidak memengaruhi laporan

Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** porsi unit kelolaan dilepas serta harga perolehan pembelian yang dilepas, yang masih dimiliki, dan yang disusutkan (semuanya nol, K-28), kapasitas shipment per bulan, km kosong, unit-hari menganggur, pendapatan, beban pokok, dan margin per shipment dan per unit-hari, bagian variabel beban pokok, titik pesan ulang, hari isi gudang, margin dan kontribusi per m3 (harga nol), biaya layan per m3, cek hari klaim (nol selama hari klaim tidak melebihi hari kalender bulan itu ditambah bulan lalu; nol di ketiga bulan, K-27), dan semua cek kapasitas, mutasi, serta alokasi.

**Memo lapis khusus** (per bulan):
- Isi kontainer terhadap kapasitas = muatan efektif ÷ kapasitas ruang (K-11).
- GP per shipment per moda = pembilang GP per kg di O.1. GP menurut penawaran per moda = jumlah atas kanal dari shipment × (sell rate − buy rate) × muatan efektif.
- Pendapatan usaha jasa forwarding menurut lapis khusus hanya memuat pendapatan neto freight (6.197.236.672 di Januari) dan **tidak** memuat pendapatan jasa; biaya pihak ketiga menurut lapis khusus hanya memuat beban carrier. Jangan memakainya sebagai pendapatan atau beban pokok laporan; pakai K-100.
- Beban trucking, handling, dan pelabuhan = beban vendor pickup + beban pokok ketiga jasa + biaya layan gudang.
- Piutang talangan menurut model = K-93a. Akrual biaya carrier = 8% × beban carrier semua moda; memo saja, **tidak** masuk akrual K-66.
- Biaya aktual dikurangi biaya dibebankan = − beban carrier, karena biaya aktual kosong; abaikan.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: saldo talangan dan akrual carrier menurut buku besar, biaya carrier per nomor shipment, biaya aktual carrier, m3 diterima gudang, unit menurut register, pemakaian input, nilai buku unit kelolaan, beban pokok, unit-hari menurut log, dan persediaan menurut buku besar. Cek volume LCL lawan terima gudang bertulis galat di keluaran mesin; itu cek memo dan tidak memengaruhi laporan. Cek GP final lawan GP penawaran wajar tidak nol, karena GP final memuat biaya tambahan, potongan, dan overhead.
Input (kosong pada bulan BP): L3.OPS39.TALANGAN_GL, L3.OPS39.BIAYA_PER_SHIPMENT, L3.OPS39.BIAYA_AKTUAL_CARRIER, L3.OPS39.AKRUAL_CARRIER_GL, L3.OPS39.M3_GUDANG_TERIMA, L2.E6.UNIT_REGISTER, L2.E6.PAKAI_GL, L2.E6.ASET_UNIT_GL, L2.E6.HARI_JALAN_AKTUAL, L2.E1.STOK_AKTUAL_GL.
Input memo: L3.OPS39.PORSI_BELUM_TAGIH.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota).

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1, E6, E1 | `pelanggan kontrak`, `pelanggan spot` | satu daftar dipakai bersama (K-156) |
| moda `v` | E6 | `laut FCL`, `laut LCL konsolidasi`, `udara`, `darat dan domestik`, `pickup dan trucking lokal` | K-10 sampai K-37; nama dirujuk aliran antar-engine (K-150, K-151), wajib persis |
| input operasi `m` | E6 | `solar` (`L2.E6.JENIS_INPUT=BBM`, liter), `pelumas dan ban` (`L2.E6.JENIS_INPUT=PERAWATAN`) | K-21 sampai K-23 |
| pool `g` | E6 | `sdm tidak langsung`, `staf operasi`, `penyusutan operasi`, `asuransi armada`, `izin dan lisensi`, `pemeliharaan armada`, `sistem pelacakan`, `utilitas operasi`, `rumah tangga operasi` | **wajib sembilan, berurutan** seperti tabel K-29 |
| produk `p` | E1 | `kargo konsolidasi` | m3 milik pelanggan |
| aktivitas `s` | E1 | `terima dan cek`, `simpan dan konsolidasi` (keduanya `L2.E1.BASIS_UPAH=BULANAN`), `stuffing dan muat` (`L2.E1.BASIS_UPAH=BORONG`) | K-120, K-121, K-52 |
| jasa `v` | E1 | `jasa kepabeanan dan dokumen`, `jasa agen tujuan`, `jasa handling konsolidasi` | K-111, K-151 |
| pool `g` | E1 | `SDM tidak langsung`, `staf gudang`, `penyusutan gudang`, `listrik`, `air dan utilitas`, `pemeliharaan alat`, `pemeliharaan bangunan`, `keamanan dan kebersihan`, `mutu dan opname`, `asuransi gudang dan kargo` | **wajib sepuluh, berurutan** seperti tabel K-129 |
| prinsipal `r` | E1 | tidak ada anggota | K-112 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | nama wajib persis |
| departemen `d` | L1 | `keuangan`, `SDM dan umum` | K-45 |
| aset `a` | L1 | `armada pickup`, `bangunan gudang konsolidasi`, `forklift dan rak gudang`, `forklift baru` (keempatnya `PABRIK`), `kendaraan pemasaran` (`JUAL`; dilepas Maret), `peralatan kantor dan sistem` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `perluasan gudang konsolidasi` (`L1.12.TUJUAN_SEWA=PABRIK`) | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E6.ARMADA, L2.E6.KANAL, L2.E6.BAHAN_OPS, L2.E6.POOL, L2.E1.PRODUK, L2.E1.KANAL, L2.E1.AKTIVITAS, L2.E1.LAYANAN, L2.E1.POOL, L2.E1.PRINSIPAL, L3.OPS39.ARMADA, L3.OPS39.KANAL, L3.OPS39.KANAL_E1, L3.OPS39.PRODUK_E1, L3.OPS39.AKTIVITAS_E1, L3.OPS39.LAYANAN_E1 (semuanya lewat `anggota.csv`).

Isian teks lain: status `BP`; tanggal perolehan, bulan siap, bulan lepas, dan bulan mulai sewa (`YYYY-MM`).

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol):
- bernilai nol di masukan ini: shipment per hari per unit keempat moda carrier (K-19, unit-hari terpakainya nol); unit-hari siap per moda carrier (hanya memo); ukuran titik antar dan kapasitas muat gudang (K-112); harga jual barang E1 (margin persen, memo); unit kelolaan akhir bulan lalu semua moda (porsi unit dilepas dan nilai buku per unit, K-28);
- tidak nol di masukan ini: 1 − porsi km kosong (K-20), stok lalu + jumlah dibeli tiap input (K-23), jumlah unit-hari siap semua moda (K-19, K-29a), jumlah basis tiap pool kedua engine, jam tersedia, kapasitas m3, dan jam orang tersedia tiap aktivitas, kapasitas ruang (K-121), jam alat gudang (K-129a), isi gudang lalu + m3 diterima layak (K-122), shipment terjual dan muatan efektif per moda (GP per kg, O.1).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan); semuanya tidak nol di masukan ini: jumlah kebutuhan awak semua moda (K-33), jam orang gudang (K-133), 1 − selisih terima (K-122), utilisasi normal kedua engine (K-31, K-131), umur aset, masa sewa, masa manfaat biaya dibayar di muka, dan hari kalender.
