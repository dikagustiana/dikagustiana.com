## B. Armada, trip, dan pendapatan

Satuan "layanan" engine di paket ini adalah **trip** (satu perjalanan bermuatan yang ditagih). Semua hitungan per kelas armada (`v`: truk engkel, truk tronton, trailer kontainer, truk tangki) dan, bila disebut, per jenis order (`c`: kontrak dedicated, order spot, muatan balik). Unit, trip, ton, km, dan jam boleh pecahan; tidak ada pembulatan di langkah mana pun. Kata "kanal" di lapis umum berarti jenis order.

**K-10 Mutasi unit armada.** Per kelas armada:
- Unit tersedia bulan itu = unit armada **akhir bulan lalu**. Truk yang dibeli bulan itu baru beroperasi bulan berikutnya.
- Truk baru masuk armada dan truk dilepas diisi langsung per bulan (di masukan: 4 tronton dibeli Januari, 2 tangki dibeli Maret, 2 engkel dilepas Februari).
- Unit armada akhir bulan = unit akhir bulan lalu + truk baru − truk dilepas.

Truk dilepas di sini **hanya mengurangi jumlah unit** (dan lewat itu hari siap, awak, servis tetap, dan asuransi, mulai bulan berikutnya). Ia tidak menimbulkan hasil penjualan, laba rugi pelepasan, atau pengurangan nilai buku. Akibat keuangan pelepasan hanya timbul lewat K-28b (unit kelolaan engine, diisi tersendiri) atau K-63 (aset lama di register aset). Di masukan ini 2 engkel yang dilepas Februari juga diisi sebagai unit kelolaan dilepas (K-28b), jadi keduanya selaras; bila hanya salah satu diisi, model tidak menyelaraskannya.
Input: L3.OPS37.PEMBELIAN_TRUK (mengisi L2.E6.UNIT_BELI), L3.OPS37.PELEPASAN_TRUK (mengisi L2.E6.UNIT_LEPAS). Jangan mengisi L2.E6.UNIT_BELI dan L2.E6.UNIT_LEPAS.
Saldo awal: unit armada per kelas (L2.E6.UNIT_AKHIR di `saldo_awal.csv`).

**K-11 Hari siap, unit-hari siap, dan awak.** Per kelas armada:
- Hari siap per unit = hari kerja (K-05) + hari libur yang tetap jalan − hari truk tidak jalan karena servis.
- Unit-hari siap = unit tersedia (K-10) × hari siap per unit.
- Kebutuhan awak (sopir) = unit tersedia × sopir per truk. Orang-hari siap = kebutuhan awak × hari siap per unit.
- Trip per hari jalan diisi per kelas. Ia dipakai sebagai **pembagi** di K-31 (hari jalan = trip armada sendiri ÷ trip per hari jalan) dan wajib tidak nol. Kapasitas trip per bulan (unit-hari siap × trip per hari jalan) hanya memo.

Kebutuhan awak hanya dasar alokasi (K-32, K-33) dan memo; gaji sopir dihitung dari jumlah orang kelompok LANGSUNG (K-50, K-51), bukan dari kebutuhan awak.
Input: L3.OPS37.HARI_SERVIS (mengisi L2.E6.HARI_OFF), L3.OPS37.HARI_LIBUR_OPERASI (mengisi L2.E6.HARI_LIBUR_JALAN), L3.OPS37.SOPIR_PER_TRUK (mengisi L2.E6.AWAK_UNIT), L3.OPS37.TRIP_PER_HARI (mengisi L2.E6.LAYANAN_HARI), L1.1.HARI_LIBUR. Jangan mengisi L2.E6.HARI_OFF, L2.E6.HARI_LIBUR_JALAN, L2.E6.AWAK_UNIT, dan L2.E6.LAYANAN_HARI.

**K-11a Shift tambahan.** Engine E6 **tidak punya** blok shift: tidak ada shift dasar, shift cadangan, biaya shift, atau pembulatan ke atas. Kapasitas hanya dari unit-hari siap (K-11). Trip yang melebihi kapasitas tidak dibatasi dan tidak menimbulkan biaya; ia hanya memunculkan cek kapasitas (memo).

**K-12 Volume trip.** Per kelas × jenis order:
1. Trip terjual diisi langsung (per bulan).
2. Volume = trip terjual × (1 + skenario volume). Inilah "unit terjual" lapis umum (per jenis order: jumlah atas kelas).
3. Trip dengan truk vendor = volume × porsi trip dengan truk vendor. Trip armada sendiri = volume − trip vendor.

Semua pendapatan (K-13 sampai K-15) memakai **seluruh** volume (butir 2), termasuk trip vendor. Semua biaya operasi armada sendiri (bagian C) memakai trip armada sendiri (butir 3).
Input: L3.OPS37.VOL_TRIP (mengisi L2.E6.VOL_LAYANAN; jangan mengisi L2.E6.VOL_LAYANAN), L3.OPS37.PORSI_VENDOR (mengisi L2.E6.SUBKON_PCT; jangan mengisi L2.E6.SUBKON_PCT).

**K-13 Tarif per trip dan pendapatan tarif dasar.** Pendapatan diakui pada bulan trip terjadi. Tidak ada pendapatan diterima di muka.
- Muatan efektif per trip, per kelas × jenis order = yang **lebih kecil** antara tonase per trip dan kapasitas muat truk kelas itu (ton). Susut muatan (K-15) **tidak** mengurangi muatan efektif.
- Tarif per trip: bila tarif per trip kontrak **diisi**, pakai tarif itu; bila **kosong**, tarif per trip = tarif per ton × muatan efektif. Tarif kontrak yang diisi nol dianggap terisi (tarif nol). Sel yang kedua tarifnya kosong bertarif nol. Di masukan tarif kontrak diisi untuk keempat kelas pada `kontrak dedicated`; order spot dan muatan balik memakai tarif per ton.
- Tarif setelah skenario = tarif per trip × (1 + skenario harga).
- Pendapatan tarif dasar = volume (K-12 butir 2) × tarif setelah skenario.

Input: L3.OPS37.TARIF_TRIP_KONTRAK, L3.OPS37.TARIF_TON, L3.OPS37.TONASE_TRIP (mengisi L2.E6.MUATAN_LAYANAN), L3.OPS37.KAP_TONASE (mengisi L2.E6.KAP_MUATAN). Tarif per trip hasilnya mengisi L2.E6.HARGA. Jangan mengisi L2.E6.HARGA, L2.E6.MUATAN_LAYANAN, dan L2.E6.KAP_MUATAN.

**K-14 Surcharge BBM dan waktu tunggu.** Per kelas × jenis order:
- Pendapatan tambahan (surcharge BBM) = volume × surcharge per trip.
- Pendapatan waktu tunggu dan denda = volume × jam melewati waktu bebas per trip × tarif per jam lewat.

Keduanya memakai seluruh volume (K-12 butir 2, termasuk trip vendor), tidak diindeks, tidak terkena skenario harga, dan tidak dikurangi potongan atau klaim.
Input: L3.OPS37.SURCHARGE_TRIP (mengisi L2.E6.TAMBAHAN_UNIT; jangan mengisi L2.E6.TAMBAHAN_UNIT), L2.E6.JAM_LEWAT, L2.E6.TARIF_JAM_LEWAT.

**K-15 Potongan kontrak dan klaim susut.** Per kelas × jenis order:
- Potongan = pendapatan tarif dasar (K-13) × persen potongan kontrak.
- Persen klaim susut = susut muatan × rasio klaim terhadap tarif per satuan susut.
- Klaim pelanggan = pendapatan tarif dasar (K-13) × persen klaim susut.

Dasar keduanya **hanya pendapatan tarif dasar**: klaim tidak dihitung setelah potongan, dan surcharge serta waktu tunggu tidak ikut dasar. Keduanya mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: L2.E6.DISKON_PCT, L3.OPS37.SUSUT_PCT, L3.OPS37.PORSI_TANGGUNG (persen klaim susut mengisi L2.E6.KLAIM_PCT; jangan mengisi L2.E6.KLAIM_PCT).

**K-16 Pendapatan neto dan pendapatan total.** Pendapatan neto per kelas × jenis order = pendapatan tarif dasar + surcharge + waktu tunggu − potongan − klaim pelanggan. Pendapatan neto per jenis order (jumlah atas kelas) adalah dasar piutang (K-90), dasar PPN keluaran (K-80), dan dasar komisi lapis umum (K-41). Pendapatan bersih di laporan = jumlah pendapatan neto semua kelas dan jenis order. Tidak ada pendapatan sampingan dan tidak ada penjualan internal (K-17).

**K-17 Blok dan isian yang tidak dipakai.** Semuanya netral bila kosong:
- porsi penjualan internal antar-engine;
- harga input dalam valuta asing;
- luas area per kelas (tidak ada pool berbasis luas, jadi isian ini tidak mengubah angka apa pun);
- jumlah pekerja harian (diisi 8 di masukan, tetapi hanya memo; tidak mengubah angka laporan);
- perawatan besar (docking) di K-28.

Input: L2.E6.PORSI_INTERNAL, L2.E6.HARGA_USD, L2.E6.LUAS_ARMADA (ketiganya kosong), L2.E6.HC_HARIAN (memo).

**K-18 Beban penjualan khusus engine.** Nominal rupiah per jenis order per bulan (mis. biaya pemesanan lewat pihak ketiga), diisi langsung dan tidak diindeks. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L2.E6.BEBAN_JUAL_LAIN.

---

## C. Biaya operasi armada

Semua biaya di bagian ini dihitung dari **trip armada sendiri** (K-12 butir 3), kecuali sewa truk vendor (K-25), dan seluruhnya menjadi beban pokok bulan itu (K-37).

**K-20 Jarak tempuh.**
- Km bermuatan per kelas = jumlah atas jenis order dari (trip armada sendiri × jarak bermuatan per trip).
- Porsi km kosong per kelas = porsi jarak perjalanan balik × (1 − porsi perjalanan balik yang dapat muatan). Ini porsi terhadap km **total**, dan wajib di bawah 1.
- Km total per kelas = km bermuatan ÷ (1 − porsi km kosong). Km kosong = km total − km bermuatan.

Trip jenis order `muatan balik` adalah trip tersendiri dengan jarak bermuatannya sendiri: km-nya ikut km bermuatan, **terpisah** dari porsi perjalanan balik yang dapat muatan di atas. Model tidak menyelaraskan keduanya.
Input: L3.OPS37.JARAK_TRIP (mengisi L2.E6.JARAK_LAYANAN; jangan mengisi L2.E6.JARAK_LAYANAN), L3.OPS37.PORSI_JARAK_BALIK, L3.OPS37.ORDER_BALIK_PCT (hasilnya mengisi L2.E6.KOSONG_PCT; jangan mengisi L2.E6.KOSONG_PCT).

**K-21 Pemakaian input operasi (solar, ban, pelumas).**
- Pemakaian standar per km, per kelas × input: solar = solar per km kelas itu; ban = ban terpasang per truk ÷ umur ban (km per ban), nol bila umur ban kosong; pelumas = diisi langsung per kelas.
- Pemakaian standar per kelas × input = km total kelas (K-20) × pemakaian standar per km.
- Pemakaian rencana per kelas × input = pemakaian standar × (1 + persen selisih pemakaian input itu).
- Pemakaian per input = jumlah pemakaian rencana atas semua kelas.

Setiap input diberi kelompok `BBM`, `PERAWATAN`, atau `LAIN` (ejaan wajib persis): solar berkelompok BBM; ban dan pelumas berkelompok PERAWATAN.
Input: L3.OPS37.KONSUMSI_BBM (mengisi L2.E6.STANDAR untuk solar), L3.OPS37.JUMLAH_BAN, L3.OPS37.UMUR_BAN_KM (hasilnya mengisi L2.E6.STANDAR untuk ban), L2.E6.STANDAR (hanya untuk pelumas, dengan indeks kelas dan input), L2.E6.SELISIH_PAKAI, L3.OPS37.KELOMPOK_INPUT (mengisi L2.E6.JENIS_INPUT; jangan mengisi L2.E6.JENIS_INPUT; cara menulisnya di bagian P).

**K-22 Harga, rencana pembelian, dan stok input (satuan).** Per input:
- Harga beli setelah skenario = harga beli rupiah × (1 + skenario bahan × (1 − porsi harga mengikuti energi) + skenario energi × porsi harga mengikuti energi). Harga tanpa PPN dan **tidak diindeks inflasi**. Harga solar dan harga ban diisi di lapis khusus (satu angka per bulan); harga pelumas diisi langsung. Porsi harga mengikuti energi diisi 1 untuk solar.
- Target stok akhir = pemakaian input itu **bulan berikut** (K-03) × hari stok ÷ hari kalender **bulan itu**.
- Jumlah dibeli = pemakaian + target stok akhir − stok akhir bulan lalu, **minimal nol**.
- Stok akhir = stok akhir bulan lalu + jumlah dibeli − pemakaian.
- Nilai pembelian = jumlah dibeli × harga beli setelah skenario.

Jumlah nilai pembelian semua input adalah "pembelian bahan" lapis umum: dasar PPN masukan (K-81) dan utang usaha (K-91).
Input: L3.OPS37.HARGA_SOLAR (mengisi L2.E6.HARGA_LOKAL untuk solar), L3.OPS37.HARGA_BAN (mengisi L2.E6.HARGA_LOKAL untuk ban), L2.E6.HARGA_LOKAL (hanya untuk pelumas), L2.E6.PORSI_ENERGI, L2.E6.DIO_INPUT.
Saldo awal: stok per input (L2.E6.STOK_UNIT di `saldo_awal.csv`).

**K-23 Persediaan input: rata-rata tertimbang bulanan, dan beban input per kelas.** Per input:
- Harga rata-rata = (saldo Rp akhir bulan lalu + nilai pembelian) ÷ (stok akhir bulan lalu + jumlah dibeli). Pembagi ini wajib tidak nol.
- Nilai input dipakai = pemakaian per input (K-21) × harga rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − nilai input dipakai.

Beban per kelas:
- Biaya input per kelas × input = pemakaian rencana kelas × input (K-21) × harga rata-rata input itu.
- Beban BBM per kelas = jumlah biaya input yang berkelompok BBM.
- Beban ban dan pelumas per kelas = jumlah biaya input yang berkelompok PERAWATAN.
- Beban input operasi lain per kelas = jumlah biaya input yang berkelompok LAIN (nol di masukan ini).

Saldo awal: saldo Rp per input (L2.E6.SALDO_BAHAN) dan stok per input (L2.E6.STOK_UNIT), dua-duanya diisi.

**K-24 Uang jalan, biaya rute, penanganan muatan, dan kasbon.** Per kelas, dijumlahkan atas jenis order, masing-masing × indeks inflasi:
- Beban uang jalan dan tol = trip armada sendiri × uang jalan dan tol per trip.
- Beban biaya rute (pelabuhan dan agen) = trip armada sendiri × biaya rute per trip.
- Beban penanganan muatan = trip armada sendiri × muatan efektif per trip (K-13, ton) × tarif penanganan per ton.

Saldo uang muka operasional (kasbon sopir) = jumlah beban uang jalan dan tol semua kelas bulan itu × hari kasbon belum dipertanggungjawabkan ÷ hari kalender. Saldo dihitung ulang tiap bulan, tanpa PPN.

Uang jalan dan tol **dibayar tunai lewat kasbon**, bukan ditagih pemasok. Karena itu beban uang jalan dan tol masuk beban pokok (K-37) seperti biasa, tetapi **tidak** berakrual (K-66), **tidak** menimbulkan utang lain-lain (K-92), dan **tidak** masuk dasar PPN masukan (K-81). Satu-satunya pos neraca yang mengikutinya adalah saldo kasbon di atas. Biaya rute dan penanganan muatan tetap diperlakukan sebagai tagihan pemasok: berakrual, berutang, dan masuk dasar PPN masukan.
Input: L3.OPS37.UJ_TRIP (mengisi L2.E6.UJ_LAYANAN; jangan mengisi L2.E6.UJ_LAYANAN), L2.E6.RUTE_LAYANAN, L2.E6.TARIF_TANGANI, L3.OPS37.HARI_KASBON_SOPIR (mengisi L2.E6.HARI_KASBON; jangan mengisi L2.E6.HARI_KASBON).
Saldo awal: L2.E6.KASBON_SALDO.

**K-25 Sewa truk vendor.** Per kelas = jumlah atas jenis order dari (trip dengan truk vendor, K-12 butir 3 × tarif vendor per trip). Tidak diindeks.
Input: L3.OPS37.TARIF_VENDOR_TRIP (mengisi L2.E6.TARIF_VENDOR; jangan mengisi L2.E6.TARIF_VENDOR).

**K-26 Servis dan suku cadang.**
- Servis per km per kelas = biaya per kejadian servis ÷ km antar servis (nol bila km antar servis kosong).
- Beban servis per kelas = (km total kelas, K-20 × servis per km + unit tersedia, K-10 × servis tetap per unit per bulan) × indeks inflasi.

Input: L3.OPS37.BIAYA_SERVIS_EVENT, L3.OPS37.KM_INTERVAL_SERVIS (hasilnya mengisi L2.E6.SERVIS_KM; jangan mengisi L2.E6.SERVIS_KM), L2.E6.SERVIS_BULAN_UNIT.

**K-27 Biaya darurat di jalan, klaim asuransi yang pulih, dan piutang klaim.**
- Biaya darurat di jalan per kelas diisi nominal per bulan dan tidak diindeks. Seluruhnya masuk beban pokok kelas itu.
- Klaim asuransi yang pulih per kelas = biaya darurat × porsi yang diklaim. Diakui sebagai **pendapatan lain-lain** (K-100) pada bulan yang sama, tanpa PPN; tidak mengurangi beban pokok.
- Saldo piutang klaim akhir bulan = bagian klaim bulan itu yang belum cair + bagian klaim bulan lalu yang belum cair:
  - bagian bulan itu = jumlah klaim yang pulih semua kelas bulan itu × (hari klaim asuransi cair ÷ hari kalender bulan itu, paling banyak 1);
  - bagian bulan lalu = jumlah klaim yang pulih semua kelas **bulan lalu** × (kelebihan hari ÷ hari kalender **bulan lalu**, paling banyak 1). Kelebihan hari = hari klaim − hari kalender bulan itu, paling sedikit nol.
- Januari tidak punya bagian bulan lalu: saldo pembuka piutang klaim (25 juta) dianggap cair seluruhnya di Januari.
- Saldo hanya memuat klaim bulan itu dan bulan lalu, jadi tidak pernah melebihi jumlah klaim kedua bulan itu. Dihitung ulang tiap bulan, bukan ditumpuk dari saldo bulan lalu; selebihnya dianggap sudah diterima tunai.
- Di masukan ini hari klaim 45, lebih panjang dari satu bulan. Karena itu di ketiga bulan porsi klaim bulan itu adalah 1 (seluruhnya masih piutang), ditambah 17/31 klaim Januari di akhir Februari (45 − 28 = 17 hari) dan 14/28 klaim Februari di akhir Maret (45 − 31 = 14 hari).
- Cek hari klaim (memo) = hari kalender bulan itu + hari kalender bulan lalu − hari klaim, bila hasilnya negatif; selain itu nol. Januari selalu nol. Di masukan ini nol di ketiga bulan.

Klaim susut muatan (K-15) berbeda: ia mengurangi pendapatan, bukan biaya darurat. Kasbon (K-24) dan piutang klaim adalah "aset operasi lain engine" (K-95).
Input: L3.OPS37.DARURAT_JALAN (mengisi L2.E6.DARURAT), L3.OPS37.KLAIM_ASURANSI_PCT (mengisi L2.E6.KLAIM_PULIH_PCT), L3.OPS37.HARI_KLAIM_ASURANSI (mengisi L2.E6.HARI_KLAIM). Jangan mengisi L2.E6.DARURAT, L2.E6.KLAIM_PULIH_PCT, dan L2.E6.HARI_KLAIM.
Saldo awal: L2.E6.PIUTANG_KLAIM.

---

## D. Aset armada yang dikelola engine

Ada dua kelompok aset armada. Truk **lama** dicatat di register aset lapis umum dengan tujuan PABRIK (K-60 sampai K-63); penyusutannya masuk pool penyusutan armada (K-29). Truk **baru** yang dibeli lewat K-10 dan unit kelolaan engine yang sudah ada di saldo awal (di masukan: 6 engkel dengan nilai buku 1,5 miliar) dicatat di bagian ini, per kelas, dan tidak boleh dicatat juga di register aset.

**K-28 Perawatan besar yang dikapitalisasi (docking).** Tidak dipakai di paket ini: saldo awal nol di semua kelas dan tidak ada pengeluaran, jadi amortisasi dan saldonya nol. Bila diisi, aturannya: pengeluaran dibayar tunai dan dikapitalisasi; diamortisasi garis lurus sebesar pengeluaran ÷ interval manfaat mulai bulan pengeluaran; saldo pembuka diamortisasi sebesar saldo pembuka ÷ sisa umur, paling banyak sisa saldo pembuka; amortisasinya masuk beban pokok kelas itu langsung (K-37).
Input (kosong): L2.E6.DOCKING_BAYAR, L2.E6.INTERVAL_DOCKING, L2.E6.DOCKING_SISA_UMUR.
Saldo awal: L2.E6.DOCKING_SALDO per kelas (nol). Baris memo L2.E6.DOCKING_BUKA_ASAL dan L2.E6.DOCKING_BUKA_AKHIR **tidak diisi**.

**K-28a Unit armada baru: pembelian dan penyusutan.** Per kelas armada:
- Pengeluaran pembelian unit = truk baru (K-10) × harga beli per unit. Dibayar tunai bulan itu, tanpa utang. Pembiayaan kredit investasi dicatat tersendiri di pinjaman lapis umum (K-70), tidak dihubungkan ke pembelian ini.
- Unit kelolaan akhir bulan = unit kelolaan akhir bulan lalu + truk baru − unit kelolaan dilepas (K-28b).
- Penyusutan saldo pembuka = **dasar saldo pembuka** ÷ sisa umur manfaat saldo awal, setiap bulan mulai Januari. Dasar saldo pembuka mula-mula nilai buku 31 Des 2026; pada setiap bulan pelepasan ia dikalikan (1 − porsi unit dilepas bulan itu, K-28b) **sebelum** cicilan bulan itu dihitung, dan tetap sebesar itu untuk bulan-bulan berikutnya. Cicilannya **paling banyak** yang terkecil dari: (a) sisa saldo pembuka, yaitu sisa akhir bulan lalu × (1 − porsi unit dilepas bulan itu), dengan sisa akhir bulan = angka itu − cicilan bulan itu (sisa mula-mula = nilai buku 31 Des 2026), dan (b) nilai buku akhir bulan lalu − nilai buku unit dilepas bulan itu (K-28b). Bila sisa umur dikosongkan, penyusutan ini nol.
- Penyusutan pembelian baru: tiap pengeluaran pembelian disusutkan garis lurus sebesar pengeluaran ÷ umur ekonomis (bulan), **mulai bulan pembelian itu sendiri** (walau truknya baru beroperasi bulan berikutnya), selama umur ekonomisnya. Pada bulan pelepasan (K-28b), harga perolehan pembelian yang ikut dilepas ÷ umur ekonomis **dikurangkan** dari jumlah cicilan, mulai bulan lepas itu sendiri dan selama umur ekonomis dihitung dari bulan lepas. Hasilnya **paling sedikit nol** dan **paling banyak** (nilai buku akhir bulan lalu + pengeluaran pembelian bulan itu − nilai buku unit dilepas − penyusutan saldo pembuka bulan itu). Tanpa nilai sisa.
- Penyusutan unit baru = penyusutan saldo pembuka + penyusutan pembelian baru.
- Nilai buku akhir = nilai buku akhir bulan lalu + pengeluaran pembelian − penyusutan unit baru − nilai buku unit dilepas.

**Unit yang dilepas tidak disusutkan lagi sejak bulan lepas**: di bulan lepas itu sendiri ia sudah tidak disusutkan, walau truknya masih dihitung beroperasi sampai akhir bulan itu (K-10). Porsi yang dilepas adalah rata-rata per kelas armada, bukan umur atau harga unit tertentu. Di masukan ini (truk engkel): dasar saldo pembuka 1,5 miliar ÷ 40 = 37,5 juta di Januari; 2 dari 6 unit dilepas Februari, porsi 1/3, jadi dasar menjadi 1 miliar dan cicilan 25 juta di Februari dan Maret. Truk tronton dan truk tangki tidak dilepas, jadi pengurang harga perolehan pembelian nol dan cicilannya penuh.
Input: L2.E6.HARGA_UNIT, L2.E6.UMUR_UNIT, L2.E6.UNIT_SISA_UMUR (ketiganya diisi langsung di engine; tidak ada baris lapis khusus untuk harga dan umur truk).
Saldo awal: nilai buku per kelas (L2.E6.ASET_UNIT_SALDO) dan unit kelolaan per kelas (L2.E6.UNIT_KELOLA). Baris memo L2.E6.UNIT_BUKA_ASAL, L2.E6.UNIT_BUKA_AKHIR, dan L2.E6.BRUTO_BARU **tidak diisi**: dua yang pertama mulai dari nilai buku pembuka, yang ketiga (harga perolehan pembelian, K-28b) mulai dari nol karena unit pembuka disusutkan lewat saldo pembuka.

**K-28b Pelepasan unit kelolaan engine.** Per kelas armada:
- Unit kelolaan dilepas = yang **lebih kecil** antara unit kelolaan dilepas yang diisi dan unit kelolaan akhir bulan lalu. Isian ini berdiri sendiri: tidak dihitung dari, dan tidak mengubah, truk dilepas di K-10.
- Porsi unit dilepas = unit kelolaan dilepas ÷ unit kelolaan akhir bulan lalu (nol bila unit kelolaan bulan lalu nol). Satu porsi per kelas untuk semua unit kelolaannya, unit pembuka maupun pembelian baru, tanpa membedakan unit mana yang keluar. Penyebutnya unit kelolaan engine, bukan seluruh armada kelas itu; truk yang dibeli bulan itu belum terhitung.
- Harga perolehan pembelian yang ikut dilepas = porsi unit dilepas × harga perolehan pembelian yang masih dimiliki akhir bulan lalu. Harga perolehan pembelian yang masih dimiliki = akhir bulan lalu + pengeluaran pembelian − yang ikut dilepas; mulai dari nol di 31 Des 2026 (nilai buku pembuka tidak termasuk). Angka ini hanya dipakai untuk menurunkan cicilan di K-28a.
- Nilai buku per unit = nilai buku akhir bulan lalu ÷ unit kelolaan akhir bulan lalu (nol bila unit kelolaan bulan lalu nol).
- Nilai buku unit dilepas = unit kelolaan dilepas × nilai buku per unit.
- Hasil kas pelepasan = unit kelolaan dilepas × harga jual per unit saat dilepas.
- Laba (rugi) pelepasan = hasil kas pelepasan − nilai buku unit dilepas.

Pelepasan tidak dikenai PPN keluaran. Hasil kas diterima tunai bulan itu.
Input: L2.E6.UNIT_LEPAS_KELOLA, L2.E6.HASIL_LEPAS_UNIT (keduanya diisi langsung di engine).

**K-28c Penyajian aset kelolaan engine.**
- Neraca: saldo perawatan besar (K-28, nol) + nilai buku unit baru (K-28a) semua kelas = "aset tetap kelolaan engine", bagian dari jumlah aset (K-102), di luar modal kerja.
- Arus kas investasi (K-103): pengeluaran perawatan besar dan pengeluaran pembelian unit sebagai pengeluaran; hasil kas pelepasan (K-28b) sebagai penerimaan.
- PPN masukan (K-81): pengeluaran perawatan besar dan pembelian unit masuk dasar PPN masukan, tanpa utang.
- Laba rugi: amortisasi perawatan besar dan penyusutan unit baru masuk beban pokok kelasnya **langsung** (K-37), tidak lewat pool dan tidak terkena faktor serap; keduanya termasuk penyusutan total (K-101). Laba (rugi) pelepasan masuk pendapatan (beban) lain-lain (K-100) dan dikeluarkan dari arus kas operasi (K-103).

---

## E. Upah awak, pool biaya armada, dan beban pokok

**K-29 Pool biaya armada.** Sembilan pool, dengan sifat dan basis alokasi. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti armada, pool truk, dan bengkel.

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | SEMI | orang-hari siap |
| 2 | Staf armada | Biaya SDM kelompok STAF_PABRIK | TETAP | orang-hari siap |
| 3 | Penyusutan armada | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) | TETAP | unit-hari siap |
| 4 | Asuransi armada | Jumlah atas kelas dari (unit tersedia × premi per unit per tahun) ÷ 12 × indeks inflasi | TETAP | unit-hari siap |
| 5 | Izin, uji berkala, dan pajak kendaraan | Dasar × indeks inflasi | TETAP | unit-hari siap |
| 6 | Pemeliharaan pool dan bengkel | Bagian dasar: dasar × indeks inflasi | SEMI | unit-hari siap |
| 7 | Telematika | Dasar × indeks inflasi | TETAP | unit-hari siap |
| 8 | Utilitas pool | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | unit-hari siap |
| 9 | Rumah tangga pool | Dasar × indeks inflasi | TETAP | orang-hari siap |

Unit-hari siap dan orang-hari siap per kelas ada di K-11. Pool 1, 2, dan 3 dikalikan porsi biaya bersama engine, yang = 100% karena paket hanya berisi satu engine; isian ini **wajib 1** (kosong berarti nol, bukan 1). Penyusutan unit baru dan amortisasi perawatan besar (bagian D) **tidak** masuk pool 3. Aset hak guna lahan pool (mulai Februari) bertujuan PABRIK, jadi penyusutannya masuk pool 3.
Input: L2.E6.PREMI_UNIT_TAHUN, L2.E6.POOL_IZIN_DASAR, L2.E6.POOL_BENGKEL_DASAR, L2.E6.POOL_TELEMATIKA_DASAR, L2.E6.POOL_UTILITAS_DASAR, L2.E6.POOL_RT_DASAR, L2.E6.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 6 dan 8 punya tarif per **unit-hari siap**, pada harga Desember 2026 (di masukan: pemeliharaan pool dan bengkel 6.000; utilitas pool 2.500 di Januari dan Februari, 3.000 di Maret). Bagian mengikuti kegiatan pool itu = tarif × jumlah unit-hari siap semua kelas bulan itu (K-11) × indeks inflasi, dan untuk utilitas pool juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool armada tunai (pool 4–9), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke kelas menurut porsi unit-hari siap kelas terhadap jumlah unit-hari siap semua kelas (kedua pool memakai basis yang sama), tanpa faktor serap. Bila jumlah unit-hari siap nol, bagian ini nol. Ia menambah overhead per kelas (K-32 butir 5).

Input: L2.E6.POOL_BENGKEL_TARIF, L2.E6.POOL_UTILITAS_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 6 dan 8: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap (di masukan porsi variabel hanya diisi untuk pool 1, 6, dan 8).
Input: L2.E6.POOL_VAR_PCT.

**K-31 Utilisasi armada, kapasitas normal, dan beban kapasitas menganggur.**
- Hari jalan per kelas = trip armada sendiri kelas itu (jumlah atas jenis order, K-12 butir 3) ÷ trip per hari jalan (K-11).
- Utilisasi armada = jumlah hari jalan semua kelas ÷ jumlah unit-hari siap semua kelas. Nilainya boleh di atas 1.
- Faktor serap = min(1; utilisasi armada ÷ utilisasi kapasitas normal).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap (jumlah bagian tetap semua pool − jumlah yang diserap) dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu.

Trip vendor tidak menambah hari jalan.
Input: L2.E6.KAP_NORMAL (wajib tidak nol).

**K-32 Urutan dan cara alokasi pool.**
1. Kumpulkan sembilan pool (K-29; untuk pool 6 dan 8 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke kelas armada menurut porsi basis kelas itu terhadap jumlah basis semua kelas (orang-hari siap atau unit-hari siap; lihat tabel K-29).
5. Tambahkan bagian mengikuti kegiatan per kelas (K-29a). Hasilnya **overhead per kelas**.

Tidak ada alokasi bertahap antarpool. Jumlah orang-hari siap dan jumlah unit-hari siap semua kelas wajib tidak nol.

**K-33 Upah awak per kelas.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan premi sopir, THR, bonus, BPJS) × porsi biaya bersama (= 1) dialokasikan ke kelas menurut porsi kebutuhan awak kelas (K-11) terhadap jumlah kebutuhan awak semua kelas. Tidak terkena faktor serap. Jumlah kebutuhan awak semua kelas wajib tidak nol.
Upah harian dan premi sopir sendiri dihitung di K-52 dari jam awak dan premi per trip; keduanya **tidak** dibebankan ke kelas menurut trip kelas itu, melainkan ikut porsi kebutuhan awak di atas.
Input: L3.OPS37.JAM_JALAN_TRIP, L3.OPS37.JAM_HENTI_TRIP, L3.OPS37.PREMI_SOPIR_TRIP, L1.9.TARIF_JAM_HARIAN (rinciannya di K-52).

**K-36 Varians beban pokok.** Pada bulan BP varians nol.
Input: L2.E6.HPP_GL (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Beban pokok per kelas = upah awak (K-33)
- \+ beban BBM, beban ban dan pelumas, dan beban input operasi lain (K-23)
- \+ servis dan suku cadang (K-26)
- \+ biaya darurat di jalan (K-27, bruto; klaim asuransi yang pulih tidak dikurangkan)
- \+ uang jalan dan tol, biaya rute, dan penanganan muatan (K-24)
- \+ sewa truk vendor (K-25)
- \+ amortisasi perawatan besar (K-28, nol) dan penyusutan unit baru (K-28a)
- \+ overhead per kelas (K-32).

Beban pokok penjualan di laporan = jumlah beban pokok semua kelas + beban kapasitas menganggur (K-31) + varians (nol, K-36). Seluruh biaya armada dibebankan pada bulan terjadinya; yang tersisa di neraca hanya persediaan input (K-23). Sebagai kontrol: jumlah overhead semua kelas + beban kapasitas menganggur = jumlah nilai sembilan pool + bagian mengikuti kegiatan.

---

