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

[[K-02]]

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

