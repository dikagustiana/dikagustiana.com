# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-37 (angkutan barang truk dengan armada sendiri dan truk vendor: kontrak dedicated per trip, order spot dan muatan balik per ton)

Paket: lapis 1 umum, engine E6 (armada dan pengangkutan), lapis khusus OPS-37 (tarif per trip dari tarif kontrak atau tarif per ton × muatan, surcharge BBM, porsi km kosong dari perjalanan balik, klaim susut muatan, servis per km dari biaya dan interval servis, pemakaian ban dari jumlah dan umur ban, jam awak dari jam jalan dan jam henti). Satu engine, tanpa eliminasi antar-engine.
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N adalah kebijakan lapis umum; yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, jadi jangan menyalin hitungan paket lain untuk nomor itu tanpa membaca ulang. Bagian B sampai E khusus engine E6 dan lapis khusus OPS-37. Urutan hitung yang aman: B (armada, trip, pendapatan), C (biaya operasi dan persediaan input), D (aset kelolaan engine), H (SDM, butuh trip armada sendiri dari B), I dan J (aset, sewa), E (pool dan beban pokok), lalu F, G, dan K sampai N.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan layanan adalah **trip**; jarak dalam km, muatan dalam ton, input operasi dalam liter (solar, pelumas) dan buah (ban). Tidak ada pembulatan di langkah antara (unit, trip, ban, orang, dan hari boleh pecahan); hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif angkut, harga input, tarif vendor, uang jalan, dan harga beli unit adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, kasbon, piutang klaim, dan seterusnya).

**K-03† Nilai bulan berikut di bulan terakhir.** Target stok input operasi (K-22) memakai pemakaian bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Dua pengecualian: batas upah BPJS yang kosong berarti tanpa batas (K-55), dan tarif per trip kontrak yang kosong berarti tarif dihitung per ton (K-13). Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral). Isian berperiode menimpa isian `*` untuk bulan itu saja.

**K-05† Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (di masukan: 5, 4, 5, jadi 26, 24, 26). Hari kerja hanya dipakai untuk hari siap armada (K-11). Hari kalender dipakai target stok dan semua saldo berbasis hari.
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians beban pokok dan semua pembanding aktual tidak menambah angka apa pun pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya (inflasi 0,4%, 0,6%, 0,5%; kenaikan upah 5% di Januari). Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah 5% yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: beban umum dasar (K-45), promosi dasar (K-42), pool tunai armada (pool 4 sampai 9, termasuk premi asuransi) dan kedua tarif pool (K-29, K-29a), uang jalan dan tol, biaya rute, penanganan muatan (K-24), serta servis dan suku cadang (K-26).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam harian, dan premi sopir per trip (K-52).
- Tidak diindeks (nilai nominal bulan itu): tarif trip dan tarif per ton, surcharge, tarif jam lewat, harga input operasi, tarif vendor, biaya darurat di jalan, beban penjualan khusus engine, listing, harga beli dan harga jual unit, biaya bersama, sewa, angsuran, dan pos lain yang diisi per bulan.

Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong (di masukan ini kosong). Bila diisi, faktor (1 + persen skenario) dikalikan ke: trip terjual (SKEN_VOL); tarif per trip hasil K-13, baik kontrak maupun per ton, **tidak** termasuk surcharge dan waktu tunggu (SKEN_HARGA); harga input operasi untuk porsi yang tidak mengikuti energi (SKEN_BAHAN) dan untuk porsi yang mengikuti energi (SKEN_ENERGI), lihat K-22; pool utilitas, bagian dasar dan bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan premi sopir (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga input dalam USD kosong di paket ini (K-17). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada masukan ini seluruhnya kosong.
Input: L1.1.KURS, L2.E6.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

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


## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Volume jual per jenis order × ongkos kirim per unit. Di OPS-37 pos ini **kosong (nol)**: biaya mengangkut adalah beban pokok engine (bagian C).
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Pendapatan neto jenis order (K-16) × persen komisi jenis order itu (di masukan hanya `order spot`, 2%). Dibayar tunai bulan itu, tanpa PPN masukan, tanpa utang, dan tanpa akrual. Dasarnya sudah termasuk surcharge dan waktu tunggu serta sudah dikurangi potongan dan klaim, dan mencakup trip vendor.
Input: L1.8.KOMISI_PCT.

**K-42† Promosi.** Dasar promosi × indeks inflasi (dasar 15 juta per bulan). Kena PPN masukan dan masuk utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per jenis order per bulan, tidak diindeks (di masukan hanya `kontrak dedicated`, 10 juta di Februari, misalnya biaya mengikuti tender). Kena PPN masukan dan masuk utang lain-lain, tidak masuk akrual.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman lapis umum (nol) + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (di masukan ini hanya kendaraan pemasaran, Januari dan Februari) + beban kerugian piutang (K-90; boleh negatif) + beban penjualan khusus engine (K-18).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-armada, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini tujuh pos diisi, untuk dua departemen: `keuangan` (sewa kantor 20 juta, jasa profesional 15 juta, TI 9 juta, administrasi bank 1,5 juta) dan `SDM dan umum` (listrik dan air 6 juta, telepon dan internet 4 juta, ATK 2,5 juta, TI 3 juta). Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM (peralatan kantor).
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (20 juta × 25% per bulan). Tidak diindeks, dibayar tunai di bulan yang sama, tidak kena PPN, dan tidak masuk akrual maupun utang.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (sopir), TIDAK_LANGSUNG (mekanik dan pengawas), STAF_PABRIK (staf pool dan operasi armada), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus; jumlah khusus kosong di OPS-37, jadi 165, 10, 12, 8, dan 14 orang tetap sepanjang horizon. Jumlah sopir **tidak** mengikuti kebutuhan awak (K-11).
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (LANGSUNG 10%, TIDAK_LANGSUNG 5%, kelompok lain kosong).
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan premi sopir.** Hanya untuk kelompok LANGSUNG, di atas gaji bulanan sopir.
- Jam awak per trip, per kelas × jenis order = jam jalan per trip + jam henti per trip.
- Jumlah jam awak = jumlah atas semua kelas dan jenis order dari (**trip armada sendiri**, K-12 × jam awak per trip). Tidak dikalikan jumlah sopir per truk.
- Premi sopir = jumlah atas semua kelas dan jenis order dari (trip armada sendiri × premi sopir per trip).
- Upah harian dan premi = (jumlah jam awak × tarif jam harian + premi sopir) × indeks upah × (1 + skenario upah).

Trip vendor tidak menimbulkan upah harian maupun premi. Engine ini tidak punya biaya shift tambahan (K-11a), jadi angka ini sudah angka akhir yang masuk ke biaya SDM.
Input: L3.OPS37.JAM_JALAN_TRIP, L3.OPS37.JAM_HENTI_TRIP (jumlahnya mengisi L2.E6.JAM_ORANG_LAYANAN; jangan mengisi L2.E6.JAM_ORANG_LAYANAN), L3.OPS37.PREMI_SOPIR_TRIP (mengisi L2.E6.PREMI_LAYANAN; jangan mengisi L2.E6.PREMI_LAYANAN), L1.9.TARIF_JAM_HARIAN.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok (dasar upah tanpa lembur). Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54† Bonus.** Sama dengan THR, memakai faktor bonus (0,5 untuk LANGSUNG dan TIDAK_LANGSUNG, 1 untuk kelompok lain) dan bulan bonus (di masukan: 2). Jadi seluruh utang bonus dibayar di Februari dan utangnya mulai terkumpul lagi di Maret.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (JHT, JKK, JKM). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur, upah harian, dan premi sopir. Di masukan ini batas JP (10 juta) mengikat untuk kelompok UMUM; batas Kesehatan (12 juta) tidak mengikat.
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan premi bulan itu, hanya LANGSUNG) × hari gaji belum dibayar (5) ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor (10) ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas, tanpa beban. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian dan premi (hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah awak per kelas (K-33), lalu ke beban pokok penjualan bulan itu;
- TIDAK_LANGSUNG ke pool 1 (K-29);
- STAF_PABRIK ke pool 2 (K-29);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60† Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil **apa adanya** dari register aset (saldo per 31 Des 2026). Untuk keempat kelas armada lama, akumulasi pembuka di masukan lebih kecil daripada penyusutan bulanan × jumlah bulan sejak perolehan; jangan dihitung ulang atau disesuaikan. Register ini memuat truk lama, tidak termasuk unit kelolaan engine (bagian D).
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini peralatan bengkel baru (tujuan PABRIK, umur 60 bulan, nilai sisa 20 juta) dibelanjakan Januari (120 juta) dan Februari (150 juta) dan siap pakai Februari. Pembelian truk lewat engine **bukan** bagian pos ini (K-28a).
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis, dihitung dari bulan perolehan, bukan dari akumulasi. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (empat kelas armada lama, peralatan bengkel baru) ke pool 3 (K-29), lalu ke beban pokok lewat overhead per kelas atau beban kapasitas menganggur;
- JUAL (kendaraan pemasaran) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Pelepasan 2 truk engkel (K-10, K-28b) tidak mengurangi penyusutan armada lama di register.
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan pemasaran dilepas Maret dengan hasil 150 juta.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini sewa lahan pool (tujuan **PABRIK**) mulai Februari, 25 juta per bulan untuk 36 bulan, diskonto 12% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai untuk seluruh 36 bulan.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka (pembayaran pertama tidak didiskonto). Aset hak guna awal sama besar.
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa. Karena bertujuan PABRIK, penyusutannya masuk pool 3 (K-29).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak, dan berhenti saat saldo pembuka habis. Di masukan ini sisa masa diisi 2 bulan: 6 juta ÷ 2 = 3 juta di Januari dan Februari, nol di Maret. Pembayaran Januari 24 juta bermasa 12 bulan menambah 2 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, 14 pos K-45 + **biaya operasi tunai engine**) bulan itu × hari akrual (5) ÷ hari kalender. Akrual tanpa PPN.

Biaya operasi tunai engine = pool armada tunai (pool 4 sampai 9: asuransi, izin, pemeliharaan pool dan bengkel, telematika, utilitas, rumah tangga; termasuk bagian bertarif K-29a) + jumlah semua kelas dari: servis dan suku cadang (K-26) + biaya rute + penanganan muatan (K-24) + sewa truk vendor (K-25) + biaya darurat di jalan (K-27, bruto). Istilah ini dipakai lagi di K-81 dan K-92. **Uang jalan dan tol tidak termasuk**, karena dibayar tunai lewat kasbon (K-24).

Saldo pembuka akrual (180 juta) ditetapkan sebelum ketentuan uang jalan ini dan masih menurut cara lama; ia dipakai apa adanya dan tidak dihitung ulang. Perubahan saldo di Januari karena itu memuat penyesuaian sekali yang masuk arus kas operasi dan kas Januari. Hal yang sama berlaku untuk utang lain-lain (K-92).

Tidak masuk dasar akrual: uang jalan dan tol, pembelian input operasi (solar, ban, pelumas), komisi, promosi, listing, beban penjualan khusus engine, biaya bersama, dan semua biaya SDM. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas, nol). Bila kas itu di bawah kas minimum (1,5 miliar), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon 3 miliar − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Kas akhir = kas sebelum revolver + penarikan − pelunasan. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu; saldo pembuka 800 juta). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Hitung bulan demi bulan: pada masukan ini tidak semua bulan searah.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL (kosong), L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan trip terjadi. Dasar = pendapatan neto per jenis order (K-16: tarif dasar + surcharge + waktu tunggu − potongan − klaim susut) × porsi kena PPN jenis order itu. PPN keluaran = dasar × tarif PPN (11%). Di masukan ini porsi kena PPN 1 untuk ketiga jenis order. Klaim asuransi yang pulih, hasil pelepasan unit, dan pendapatan lain tidak kena PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian input operasi + dasar pembelian non-bahan + belanja modal lapis umum (K-61) + pengeluaran aset kelolaan engine (K-28c: pembelian truk K-28a; perawatan besar nol).
- Pembelian input operasi = jumlah nilai pembelian solar, ban, dan pelumas (K-22), yaitu nilai yang **dibeli**, bukan yang dipakai.
- Dasar pembelian non-bahan = 14 pos beban umum tunai (K-45) + biaya operasi tunai engine (K-66, tanpa uang jalan dan tol) + pengiriman lapis umum (nol) + promosi + listing + beban penjualan khusus engine (K-18).

PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (0,9). Satu porsi berlaku untuk semua jenis pembelian.
Tidak masuk dasar PPN masukan: uang jalan dan tol (K-24), gaji, upah harian dan premi, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi biaya bersama, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset.

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (5 juta per bulan) − rugi fiskal awal tahun (60 juta, dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh (22%). Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Rugi fiskal awal adalah angka tetap untuk setahun, dikurangkan **sekali** dari angka kumulatif, bukan setiap bulan dari laba bulanan.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (120 juta per bulan) dan pelunasan PPh 29 (60 juta di Maret) dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer (12, 9, 5 juta; saldo pembuka 15 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-37 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per jenis order = pendapatan neto jenis order bulan itu (K-16) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. DSO 45 (`kontrak dedicated`), 30 (`order spot`), 21 (`muatan balik`); faktor hari boleh di atas 1. Saldo cadangan kerugian per jenis order = saldo piutang × persen cadangan (1%, 2%, 2%). Beban kerugian piutang bulan itu = jumlah saldo cadangan akhir bulan itu − jumlah saldo cadangan akhir bulan lalu (boleh negatif = pemulihan); disajikan di beban penjualan (K-44) dan nonkas. Penghapusan piutang tidak dimodelkan. Pendapatan truk vendor ikut piutang.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per jenis order.

**K-91† Utang usaha.** Saldo = pembelian input operasi bulan itu (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan (14) ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain.** Saldo = dasar pembelian non-bahan (K-81; jadi termasuk sewa truk vendor, servis, biaya rute, penanganan, dan biaya darurat, tetapi **tidak** termasuk uang jalan dan tol) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain (21) ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal, pembelian truk, serta uang jalan dan tol tidak menimbulkan utang. Saldo pembuka utang lain-lain (650 juta) masih menurut cara lama dan dipakai apa adanya, sehingga kas Januari memuat penyesuaian sekali (K-66).
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pelanggan (di masukan hanya `order spot`: 40, 30, 45 juta) dan uang muka pemasok (30, 30, 20 juta) diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model. Kasbon sopir ada di K-24, bukan di sini.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = jumlah saldo Rp persediaan input operasi (solar, ban, pelumas; K-23). Tidak ada persediaan lain.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (kasbon sopir K-24 + piutang klaim asuransi K-27) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). Saldo PPN lebih bayar dan PPh badan lebih bayar **tidak** masuk sini (tetap bertanda di K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo bertanda, K-84) + saldo PPN (saldo bertanda, K-82) + utang PPh final (nol) + provisi. Engine ini tidak punya liabilitas operasi lain.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset tetap (K-63) + laba (rugi) pelepasan unit kelolaan engine (K-28b) + klaim asuransi yang pulih (K-27) + input lain-lain, dikurangi beban provisi (K-67)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman (berjangka dan revolver) + bunga sewa − pendapatan bunga − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap di register (semua tujuan) + penyusutan aset hak guna + penyusutan unit armada baru kelolaan engine (K-28a) + amortisasi perawatan besar (nol). Yang dipakai adalah **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang menjadi beban kapasitas menganggur. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap di register + aset dalam penyelesaian + aset hak guna + aset tetap kelolaan engine (K-28c) + saldo pajak tangguhan neto (bertanda, K-85).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset tetap (K-63)
  - − laba (rugi) pelepasan unit kelolaan engine (K-28b)
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja (pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba)
  - − laba selisih kurs nonkas, − perubahan nilai wajar derivatif di laba rugi + kas derivatif (semuanya nol)

  Karena itu bunga, pajak, PPN atas pembelian (termasuk atas belanja modal dan pembelian truk), klaim asuransi yang pulih, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal − pengeluaran aset kelolaan engine (pembelian truk, tanpa PPN) + hasil kas pelepasan unit kelolaan engine.
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen (dividen 1,5 miliar di Maret). Di bulan mulai sewa bunga nol, jadi seluruh pembayaran adalah pokok.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81 (tanpa pembelian input, belanja modal, dan pembelian truk).
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.
- OCI pengukuran kembali = − pengukuran kembali imbalan kerja; OCI lindung nilai nol.

---


## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang tidak punya isian (misalnya truk tangki pada `muatan balik`) bernilai nol.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS37.HARGA_TRIP | Tarif per trip per kelas × jenis order (K-13) = tarif kontrak bila diisi, selain itu tarif per ton × muatan efektif; **sebelum** skenario harga; **tidak** termasuk surcharge, waktu tunggu, potongan, dan klaim; tanpa PPN. |
| L2.E6.UNIT_AKHIR | Unit armada akhir bulan per kelas (K-10) = akhir bulan lalu + truk baru − truk dilepas; **termasuk** truk baru yang belum beroperasi; **termasuk** truk lama dan unit kelolaan engine; **bukan** unit tersedia. |
| L2.E6.UNIT_HARI_SIAP | Unit-hari siap per kelas (K-11) = unit akhir **bulan lalu** × (hari kerja + hari libur tetap jalan − hari servis); **tidak** termasuk truk yang dibeli bulan itu dan truk vendor. |
| L2.E6.VOL_SENDIRI | Trip armada sendiri per kelas × jenis order (K-12) = trip terjual × (1 + skenario volume) × (1 − porsi vendor); **tidak** termasuk trip vendor. |
| L2.E6.PDPT_KOTOR | Pendapatan tarif dasar per kelas × jenis order (K-13) = **seluruh** trip (termasuk vendor) × tarif setelah skenario; **tidak** termasuk surcharge dan waktu tunggu; **sebelum** potongan dan klaim. |
| L2.E6.PDPT_TAMBAHAN | Surcharge BBM per kelas × jenis order (K-14) = seluruh trip (termasuk vendor) × surcharge per trip; **tidak** termasuk waktu tunggu. |
| L2.E6.PDPT_LEWAT | Pendapatan waktu tunggu per kelas × jenis order (K-14) = seluruh trip (termasuk vendor) × jam lewat per trip × tarif per jam; tidak diindeks. |
| L2.E6.DISKON | Potongan kontrak per kelas × jenis order (K-15) = pendapatan tarif dasar × persen potongan; dasarnya **tidak** termasuk surcharge dan waktu tunggu. |
| L2.E6.KLAIM | Klaim susut per kelas × jenis order (K-15) = pendapatan tarif dasar × susut muatan × rasio klaim; dasarnya **tidak** dikurangi potongan; **tidak** termasuk klaim asuransi. |
| L2.E6.PDPT_NETO | Pendapatan neto per kelas × jenis order (K-16) = tarif dasar + surcharge + waktu tunggu − potongan − klaim susut; **tidak** dikurangi komisi dan sewa vendor; tanpa PPN. |
| L3.OPS37.LF | Muatan terhadap kapasitas per kelas × jenis order = tonase per trip × (1 − susut muatan) ÷ kapasitas muat; **tidak** dibatasi kapasitas dan **bukan** muatan efektif; pos memo, tidak memengaruhi laporan. |
| L2.E6.JARAK_TOTAL | Km total per kelas (K-20) = km bermuatan trip armada sendiri ÷ (1 − porsi km kosong); **termasuk** km kosong; **tidak** termasuk km truk vendor. |
| L2.E6.PAKAI | Pemakaian rencana per kelas × input (K-21) = km total × pemakaian standar per km × (1 + selisih pemakaian); dalam satuan (liter, buah), **bukan** rupiah. |
| L2.E6.BELI_UNIT | Jumlah input dibeli per input (K-22) = pemakaian semua kelas + target stok akhir − stok akhir bulan lalu, minimal nol; tidak dibulatkan. |
| L2.E6.HARGA_RATA | Harga rata-rata tertimbang per input (K-23) = (saldo Rp lalu + nilai pembelian) ÷ (stok lalu + jumlah dibeli); **bukan** harga beli bulan itu; tanpa PPN. |
| L2.E6.SALDO_BAHAN | Saldo Rp persediaan per input akhir bulan (K-23) = saldo lalu + nilai pembelian − nilai dipakai. |
| L2.E6.BEBAN_BBM | Beban solar per kelas (K-23) = pemakaian rencana solar × harga rata-rata; **tidak** termasuk ban, pelumas, dan BBM truk vendor. |
| L2.E6.BEBAN_BAHAN_AWAT | Beban ban **dan** pelumas per kelas (K-23) = pemakaian rencana × harga rata-rata; **tidak** termasuk servis dan suku cadang. |
| L2.E6.BEBAN_UJ | Uang jalan dan tol per kelas (K-24) = trip armada sendiri × uang jalan per trip × indeks inflasi; **tidak** termasuk premi sopir, biaya rute, dan trip vendor; dibayar tunai lewat kasbon, jadi tidak berakrual, berutang, atau berPPN masukan. |
| L2.E6.BEBAN_RUTE | Biaya rute (pelabuhan dan agen) per kelas (K-24) = trip armada sendiri × biaya rute per trip × indeks inflasi; **tidak** termasuk uang jalan dan tol. |
| L2.E6.BEBAN_TANGANI | Penanganan muatan per kelas (K-24) = trip armada sendiri × muatan efektif per trip × tarif per ton × indeks inflasi. |
| L2.E6.KASBON_SALDO | **Saldo** kasbon sopir (K-24) = jumlah beban uang jalan dan tol semua kelas × hari kasbon ÷ hari kalender; **tidak** termasuk biaya rute, penanganan, dan uang muka pemasok. |
| L2.E6.SEWA_VENDOR | Sewa truk vendor per kelas (K-25) = trip vendor × tarif vendor per trip; tidak diindeks; **tidak** dikurangi pendapatan trip vendor. |
| L2.E6.BEBAN_SERVIS | Servis dan suku cadang per kelas (K-26) = (km total × servis per km + unit tersedia × servis tetap per unit) × indeks inflasi; **tidak** termasuk ban, pelumas, biaya darurat, dan pool bengkel. |
| L2.E6.KLAIM_PULIH | Klaim asuransi yang pulih per kelas (K-27) = biaya darurat × porsi diklaim; **arus** bulan itu, pendapatan lain-lain; **bukan** klaim susut. |
| L2.E6.PIUTANG_KLAIM | **Saldo** piutang klaim asuransi (K-27) = klaim pulih semua kelas bulan itu yang belum cair + sisa klaim pulih **bulan lalu** yang belum cair (hanya bila hari klaim melebihi hari kalender bulan itu; Januari tanpa sisa bulan lalu); paling banyak sebesar klaim kedua bulan itu; **tidak** memuat saldo pembuka, klaim yang lebih lama, dan klaim susut. |
| L2.E6.LABA_LEPAS | Laba (rugi) pelepasan unit kelolaan per kelas (K-28b) = hasil kas − nilai buku unit dilepas; **tidak** termasuk laba pelepasan aset di register (K-63). |
| L2.E6.PENY_UNIT | Penyusutan unit kelolaan engine per kelas (K-28a) = cicilan saldo pembuka + cicilan pembelian baru; mulai bulan pembelian; **tidak** memuat porsi unit yang dilepas, sejak bulan lepas; **tidak** termasuk penyusutan armada lama di register. |
| L2.E6.ASET_UNIT_SALDO | Nilai buku akhir unit kelolaan engine per kelas (K-28a) = lalu + pembelian − penyusutan − nilai buku dilepas; **tidak** termasuk armada lama. |
| L2.E6.UPAH_VARIABEL | Upah harian dan premi sopir (K-52) = (jam awak trip armada sendiri × tarif jam + premi) × indeks upah; **tidak** termasuk gaji bulanan, lembur, THR, bonus, dan BPJS; engine tanpa biaya shift. |
| L2.E6.UPAH_ARMADA | Upah awak per kelas (K-33) = **seluruh** biaya SDM kelompok LANGSUNG × porsi kebutuhan awak kelas; **termasuk** upah harian, premi, THR, bonus, BPJS; **tidak** termasuk uang jalan. |
| L2.E6.POOL_ASURANSI | Asuransi armada (pool 4, K-29) = jumlah (unit tersedia × premi per tahun) ÷ 12 × indeks inflasi; **tidak** termasuk truk yang dibeli bulan itu. |
| L2.E6.POOL_BENGKEL_GERAK | Pool pemeliharaan, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah unit-hari siap × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E6.POOL_UTILITAS_GERAK | Pool utilitas, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah unit-hari siap × indeks inflasi × (1 + skenario energi); **tidak** termasuk bagian dasar. |
| L2.E6.UTIL_ARMADA | Utilisasi armada (K-31) = jumlah hari jalan semua kelas ÷ jumlah unit-hari siap semua kelas; **bukan** rata-rata utilisasi per kelas; **tidak** memuat trip vendor. |
| L2.E6.FAKTOR_SERAP | Faktor serap (K-31) = min(1; utilisasi armada ÷ kapasitas normal). |
| L2.E6.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap sembilan pool (bagian dasar) yang tidak terserap; **tidak** termasuk bagian mengikuti kegiatan, upah awak, dan penyusutan unit kelolaan. |
| L2.E6.OVH_ARMADA | Overhead per kelas (K-32) = alokasi (variabel + tetap terserap) sembilan pool + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, upah awak, dan servis per km. |
| L2.E6.HPP | Beban pokok per kelas (K-37); **termasuk** sewa vendor, biaya darurat bruto, dan penyusutan unit kelolaan; **tidak** termasuk beban kapasitas menganggur. |
| L3.OPS37.MT_KM | Ban, servis, dan penyusutan per km per kelas = ban per km × harga rata-rata ban + servis per km (**tanpa** indeks inflasi, tanpa servis tetap) + alokasi pool penyusutan armada (pool 3, sesudah faktor serap, K-32) ÷ km total; **tidak** termasuk pelumas dan penyusutan unit kelolaan; pos memo. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM armada dan penyusutan dicatat di akun SDM dan penyusutan, bukan di akun beban pokok, dan beban kapasitas menganggur dicatat lagi di akunnya sendiri walau isinya sudah ada di akun sifat. Paket ini satu engine; tidak ada eliminasi.

Kontrol TB: jumlah semua akun neraca = 0, dan jumlah akun laba rugi **tanpa IDLE** = − laba bersih kumulatif (K-100). IDLE adalah satu-satunya akun reklasifikasi di paket ini: ia mencatat ulang biaya yang sudah ada di akun sifatnya dan belum punya akun lawan. Bila IDLE ikut dijumlahkan, jumlah akun laba rugi berbeda dari laba tepat sebesar saldo IDLE.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| ARM_PDPT_DASAR | pendapatan tarif dasar semua kelas dan jenis order (K-13); kredit |
| ARM_PDPT_TAMBAHAN | surcharge BBM (K-14); kredit |
| ARM_PDPT_LEWAT | pendapatan waktu tunggu (K-14); kredit |
| POTONGAN, KLAIM | potongan kontrak, klaim susut (K-15); debit |
| ARM_BBM, ARM_BAHAN_AWAT | beban BBM; beban ban dan pelumas (K-23) |
| ARM_INPUT_LAIN | nol |
| ARM_UJ, ARM_RUTE, ARM_TANGANI | uang jalan dan tol; biaya rute; penanganan muatan (K-24) |
| ARM_SEWA_VENDOR | sewa truk vendor (K-25) |
| ARM_SERVIS | servis dan suku cadang (K-26) |
| ARM_DARURAT | biaya darurat di jalan, bruto (K-27) |
| ARM_PDPT_KLAIM | klaim asuransi yang pulih (K-27); kredit |
| ARM_PENY_UNIT | penyusutan unit kelolaan engine (K-28a) |
| ARM_AMORT_DOCKING | nol |
| OVH_ARM_ASURANSI, OVH_ARM_IZIN, OVH_ARM_TELEMATIKA, OVH_ARM_RT | pool 4, 5, 7, 9 (K-29) |
| OVH_ARM_BENGKEL, OVH_ARM_UTILITAS | pool 6 dan 8: bagian dasar + bagian mengikuti kegiatan (K-29a) |
| IDLE | beban kapasitas menganggur (K-31) |
| VARIANS | nol |
| JUAL_KHUSUS | beban penjualan khusus engine (K-18) |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | kelima kelompok (K-51, K-53 sampai K-55); GAJI_POKOK memuat gaji bulanan termasuk tunjangan dan lembur |
| UPAH_HARIAN | upah harian dan premi sopir (K-52) |
| IMBALAN | K-57 |
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90); bisa kredit |
| KIRIM | nol (K-40) |
| KOMISI, PROMOSI, LISTING | K-41, K-42, K-43 |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PROFESIONAL, GA_TI, GA_BANK | beban umum tunai yang diisi, jumlah kedua departemen (K-45); tujuh akun GA lain nol |
| JASA_MANAJEMEN | alokasi biaya bersama (K-45) |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64); **tidak** termasuk ARM_PENY_UNIT |
| BUNGA_BANK, BUNGA_SEWA | K-70, K-71, K-64 |
| PDPT_BUNGA, LAIN_LAIN | input bulanan; kredit |
| LABA_JUAL_ASET | laba pelepasan aset register (K-63) **dan** laba (rugi) pelepasan unit kelolaan engine (K-28b); kredit bila laba |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | nol |
| HPP | tidak dipakai engine ini dan tidak muncul di TB; beban pokok tersebar di akun ARM_*, OVH_ARM_*, SDM, penyusutan |
| PPN_MASUK, PPH25 | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) dan jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29); debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit): ARM_PERS_OPS dari K-23, ARM_UM_OPS (kasbon) dari K-24, ARM_PIUTANG_KLAIM dari K-27, ARM_ASET_UNIT dari K-28a, ARM_DOCKING nol, UM_JUAL dan UM_BELI dari K-93, CKPN dari K-90; ASET_TETAP, AKUM, dan ADP hanya register |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** kapasitas trip per bulan; unit lama yang dilepas lewat register; porsi unit kelolaan dilepas serta harga perolehan pembelian yang dilepas, yang masih dimiliki, dan yang disusutkan (langkah antara K-28a dan K-28b); pendapatan neto, beban pokok, dan margin per trip; pendapatan, beban pokok, dan margin per unit-hari siap; utilisasi per kelas; unit-hari menganggur, tidak siap, dan libur tidak beroperasi; bagian variabel beban pokok; km kosong; cek kapasitas, cek mutasi persediaan input, cek pemakaian lawan beban, cek pelepasan unit kelolaan, cek hari klaim (K-27), dan cek alokasi.

**Memo lapis khusus:** porsi BBM yang diteruskan (surcharge ÷ beban BBM); margin trip vendor (tarif per trip setelah skenario − tarif vendor, tanpa surcharge dan klaim); upah sopir per trip; BBM per trip (km bermuatan ÷ (1 − porsi km kosong) × solar per km × harga rata-rata, **tanpa** selisih pemakaian); kecepatan rata-rata; tonase bongkar per trip; piutang trip (= seluruh piutang usaha, penjumlah ulang); porsi km kosong terhadap km total; pendapatan per km total; ban per km dalam satuan dan rupiah; penyusutan armada per km; biaya dan margin per trip; trip per truk per bulan.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: unit menurut register, pemakaian input dan beban pokok menurut buku besar, nilai buku unit menurut buku besar, unit-hari menurut log perjalanan, saldo kasbon menurut buku, liter solar menurut voucher, km menurut pelacak, dan trip ditagih menurut faktur.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E6.UNIT_REGISTER, L2.E6.PAKAI_GL, L2.E6.ASET_UNIT_GL, L2.E6.HARI_JALAN_AKTUAL, L3.OPS37.KASBON_BUKU, L3.OPS37.LITER_VOUCHER, L3.OPS37.KM_GPS, L3.OPS37.TRIP_FAKTUR, dan pembanding beban pokok di K-36.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E6` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kelas armada `v` | E6 | `truk engkel`, `truk tronton`, `trailer kontainer`, `truk tangki` | K-10 sampai K-37 |
| jenis order `c` | E6 | `kontrak dedicated`, `order spot`, `muatan balik` | "kanal" lapis umum; K-12 sampai K-16, K-41, K-43, K-80, K-90, K-93 |
| input operasi `m` | E6 | `solar`, `ban`, `pelumas`; atribut `L3.OPS37.KELOMPOK_INPUT` = `BBM`, `PERAWATAN`, `PERAWATAN` | K-21 sampai K-23 |
| pool `g` | E6 | `sdm tidak langsung`, `staf armada`, `penyusutan armada`, `asuransi armada`, `izin dan uji berkala`, `pemeliharaan pool`, `telematika`, `utilitas pool`, `rumah tangga pool` (**wajib sembilan, berurutan** seperti tabel K-29) | K-29 sampai K-32 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50; dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan`, `SDM dan umum` | K-45 |
| aset `a` | L1 | `armada lama truk engkel`, `armada lama truk tronton`, `armada lama trailer kontainer`, `armada lama truk tangki`, `peralatan bengkel baru` (semuanya `PABRIK`), `kendaraan pemasaran` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `lahan pool`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E6.ARMADA, L2.E6.KANAL, L2.E6.BAHAN_OPS, L2.E6.POOL (lewat `anggota.csv` lingkup E6); L3.OPS37.ARMADA, L3.OPS37.KANAL, L3.OPS37.BAHAN (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Nama yang dirujuk langsung oleh rumus engine dan lapis khusus: input `solar` dan `ban` (menerima pemakaian standar dan harga dari lapis khusus, K-21, K-22) dan pool `penyusutan armada` (pos memo). Nama kelas armada dan jenis order tidak dirujuk.
- Nilai atribut kelompok input wajib persis `BBM`, `PERAWATAN`, atau `LAIN`; atribut ini hanya ditulis di `anggota.csv`.
- Urutan pool menentukan basis alokasi (K-29).
- Isian teks lain: status `BP`; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini yang bernilai nol:
- jam jalan per trip untuk truk tangki pada `muatan balik` (sel tanpa trip): kecepatan rata-rata (memo) = 0;
- unit kelolaan akhir bulan lalu: nol di trailer kontainer (setiap bulan), di truk tronton pada Januari, dan di truk tangki setiap bulan (2 truk yang dibeli Maret baru terhitung sebagai unit bulan lalu sesudah horizon): nilai buku per unit dan porsi unit dilepas (K-28b) = 0;
- km menurut pelacak (pembanding aktual kosong): hanya cek memo.

Dijaga dan tidak nol pada masukan ini: 1 − porsi km kosong (K-20), umur ban dan km antar servis (K-21, K-26), stok lalu + jumlah dibeli (K-23), trip per hari jalan (K-31), jumlah unit-hari siap dan jumlah orang-hari siap (K-29a, K-31, K-32), kapasitas muat, trip terjual per kelas, dan km total per kelas.

Isian kosong yang bukan pembagi: sisa umur unit kelolaan kosong di tronton, trailer, dan tangki (penyusutan saldo pembuka nol; saldonya juga nol), dan sisa umur serta interval perawatan besar kosong di semua kelas (K-28).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol: utilisasi kapasitas normal (0,82; K-31), jumlah kebutuhan awak semua kelas (K-33), hari kalender, umur ekonomis unit di bulan ada pembelian (tronton dan tangki 120; K-28a), sisa umur saldo pembuka truk engkel (40), umur aset dan masa sewa (K-62, K-64).
