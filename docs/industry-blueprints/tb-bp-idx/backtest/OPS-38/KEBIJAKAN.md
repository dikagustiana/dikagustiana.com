# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-38 (pelayaran barang: tug dan tongkang, kapal kontainer, kapal kargo umum; kontrak angkut per ton, sewa berjangka per hari, voyage spot)

Paket: lapis 1 umum, engine E6 (armada dan trip: unit armada, hari siap, layanan, dan biaya operasi per kelas unit), lapis khusus OPS-38 (hari voyage, freight per ton atau sewa per hari, laytime dan demurrage, off-hire dan docking, ballast, bunker, biaya pelabuhan, klaim susut muatan).
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `masukan/`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Tanda † di nomor berarti isinya **disesuaikan** untuk paket ini; jangan menyalin hitungan paket lain untuk yang bertanda itu. Bagian B sampai E khusus engine E6 dan lapis khusus OPS-38. Angka yang diberi kata "di masukan ini" hanya penanda untuk memeriksa hitungan; sumber angka tetap `masukan/`.

Istilah: **kelas kapal** = dimensi `v`; **jenis kontrak** = dimensi `c`, yaitu "kanal" di lapis umum; satuan layanan engine adalah **voyage** ("unit terjual" lapis umum = voyage terjual); satuan aktivitas engine adalah **hari layar**; input operasi `m` = bunker dan pelumas.

Urutan hitung yang aman: B (armada, hari voyage, pendapatan), C (hari layar, input operasi, biaya voyage), D (aset kelolaan engine), H (SDM), I dan J (aset register, sewa), E (pool dan beban pokok), lalu F, G, dan K sampai N.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan jual adalah voyage. Kapal, voyage, hari, ton, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif angkut, tarif sewa, demurrage, harga input operasi, harga kapal, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Target stok input operasi (K-22) memakai pemakaian bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol, dan pasangan kelas × jenis kontrak yang tidak diisi tidak punya voyage. Batas upah BPJS yang kosong berarti tanpa batas. Tiga input dibedakan antara kosong dan nol: tarif sewa per hari (K-13), sisa umur saldo pembuka docking (K-28), dan sisa umur saldo pembuka unit kelolaan (K-28a). Isian berperiode `*` berlaku untuk semua bulan.

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (di masukan ini 26, 24, 26).
Input: L1.1.HARI_LIBUR.

**K-06 Status bulan.** Semua bulan berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians beban pokok dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Di masukan ini indeks inflasi 1,004; 1,010024; 1,01507412 dan indeks upah 1,05 di ketiga bulan. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), pool armada tunai dasar dan kedua tarif pool (K-29, K-29a), premi asuransi kapal (K-29), uang jalan awak, biaya pelabuhan dan agen, dan biaya penanganan muatan (K-24), serta servis per hari layar dan perawatan kapal per bulan (K-26).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam awak harian, dan premi awak per voyage (K-52).
- Tidak diindeks (nilai nominal bulan itu): tarif angkut per ton, tarif sewa per hari, tarif demurrage, harga bunker dan pelumas, tarif kapal carteran masuk, biaya perbaikan darurat, beban penjualan khusus engine, harga perolehan dan hasil lepas kapal, pengeluaran docking, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Semua input skenario kosong di masukan ini (faktor 1). Bila diisi, faktor (1 + persen skenario) dikalikan ke: voyage terjual (SKEN_VOL, K-12); freight atau sewa per voyage saja, tidak termasuk demurrage dan tambahan tarif (SKEN_HARGA, K-13); harga input operasi, yaitu bagian harga yang tidak mengikuti energi (SKEN_BAHAN) dan bagian yang mengikuti energi (SKEN_ENERGI), keduanya di K-22; utilitas pool, bagian dasar dan bagian bertarif (SKEN_ENERGI, K-29, K-29a); dasar upah bulanan, tarif jam harian, dan premi awak (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah; tidak ada pembelian, pinjaman, sewa, atau kas valas di masukan ini. Bila ada, harga input dalam USD dikonversi dengan kurs bulan itu.
Input (kosong): L1.1.KURS, L2.E6.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Armada, hari voyage, dan pendapatan

Semua hitungan per kelas kapal (`v`) dan, bila disebut, per jenis kontrak (`c`). Lapis khusus mengisi banyak input engine; input engine yang disebut "jangan diisi" sudah diisi lewat jalur itu.

**K-10 Mutasi armada.** Per kelas kapal:
- Kapal tersedia bulan itu = armada **akhir bulan lalu**. Kapal yang dibeli bulan itu baru beroperasi bulan berikutnya, dan kapal yang dilepas bulan itu masih beroperasi penuh pada bulan pelepasannya.
- Armada akhir bulan = armada akhir bulan lalu + kapal baru masuk − kapal dilepas.

Di masukan ini tug dan tongkang tersedia 10, 10, 11 (beli 1 di Februari, lepas 1 di Maret); kapal kontainer 2 dan kapal kargo umum 4 di setiap bulan. Kapal dilepas di sini hanya mengurangi jumlah kapal; akibat keuangannya timbul lewat K-28b (unit kelolaan engine, diisi tersendiri) atau K-63 (aset lama di register).
Input: L3.OPS38.PEMBELIAN_KAPAL (mengisi L2.E6.UNIT_BELI), L3.OPS38.PELEPASAN_KAPAL (mengisi L2.E6.UNIT_LEPAS). Jangan mengisi L2.E6.UNIT_BELI dan L2.E6.UNIT_LEPAS.
Saldo awal: L2.E6.UNIT_AKHIR per kelas.

**K-11 Hari siap, unit-hari siap, dan awak.** Per kelas kapal:
- Hari kapal tidak siap (per kapal per bulan) = jam off-hire ÷ jam per hari (24) + hari docking.
- Hari siap per kapal = hari **kerja** (K-05) + hari libur yang tetap berlayar − hari kapal tidak siap. Di masukan ini semua hari libur tetap berlayar, jadi hasilnya sama dengan hari kalender − hari tidak siap.
- Unit-hari siap = kapal tersedia (K-10) × hari siap per kapal.
- Kebutuhan awak = kapal tersedia × awak per kapal. Orang-hari siap = kebutuhan awak × hari siap per kapal.

Kebutuhan awak hanya dasar alokasi (K-32, K-33) dan cek kecukupan (memo); gaji awak dihitung dari jumlah orang kelompok LANGSUNG (K-50), bukan dari kebutuhan awak.
Input: L3.OPS38.JAM_OFF_HIRE, L3.OPS38.HARI_DOCKING, L3.OPS38.JAM_PER_HARI (hasilnya mengisi L2.E6.HARI_OFF), L3.OPS38.HARI_LIBUR_OPERASI (mengisi L2.E6.HARI_LIBUR_JALAN), L3.OPS38.AWAK_PER_KAPAL (mengisi L2.E6.AWAK_UNIT), L1.1.HARI_LIBUR. Jangan mengisi L2.E6.HARI_OFF, L2.E6.HARI_LIBUR_JALAN, dan L2.E6.AWAK_UNIT.

**K-11a Shift tambahan.** Engine E6 **tidak punya** blok shift: tidak ada shift dasar, shift cadangan, biaya shift, atau pembulatan ke atas. Kapasitas hanya dari unit-hari siap (K-11). Voyage yang melebihi kapasitas tidak dibatasi dan tidak menimbulkan biaya; ia hanya memunculkan cek kapasitas (memo).

**K-11b Hari voyage.** Per kelas × jenis kontrak, per satu voyage:
1. Hari layar = mil per voyage ÷ mil per hari layar kelas itu. Ini **hanya** kaki bermuatan; hari ballast tidak masuk (lihat K-20).
2. Hari pelabuhan = (jam dari NOR sampai mulai muat + jam muat + jam tunggu + jam bongkar) ÷ jam per hari.
3. Hari tunda = jam tunda ÷ jam per hari.
4. Hari voyage = hari layar + hari pelabuhan + hari tunda.

Contoh: tug dan tongkang, kontrak angkut per ton: 500 ÷ 130 + 84 ÷ 24 + 6 ÷ 24 = 3,846154 + 3,5 + 0,25 = 7,596154 hari.
Input: L3.OPS38.MIL_VOYAGE, L3.OPS38.MIL_PER_HARI (hari layar mengisi L2.E6.JARAK_LAYANAN; jangan mengisi L2.E6.JARAK_LAYANAN), L3.OPS38.JAM_NOR, L3.OPS38.JAM_MUAT, L3.OPS38.JAM_TUNGGU, L3.OPS38.JAM_BONGKAR, L3.OPS38.JAM_TUNDA, L3.OPS38.JAM_PER_HARI.

**K-11c Hari voyage rata-rata dan voyage per hari kapal.** Per kelas kapal:
- Hari voyage rata-rata = jumlah atas jenis kontrak dari (voyage armada sendiri, K-12 × hari voyage) ÷ jumlah voyage armada sendiri kelas itu. Ini rata-rata **tertimbang** voyage armada sendiri; voyage kapal carteran masuk tidak ikut. Nol bila tidak ada voyage armada sendiri.
- Voyage per hari kapal = 1 ÷ hari voyage rata-rata (nol bila rata-ratanya nol). Dipakai sebagai pembagi di K-31.

Input: tidak ada input sendiri; hasilnya mengisi L2.E6.LAYANAN_HARI (jangan mengisi L2.E6.LAYANAN_HARI).

**K-12 Voyage terjual.** Per kelas × jenis kontrak:
- Voyage terjual = voyage yang diisi × (1 + skenario volume). Inilah "unit terjual" lapis umum (per jenis kontrak: jumlah atas kelas).
- Voyage dilayani kapal carteran masuk = voyage terjual × porsi dilayani pihak ketiga. Voyage armada sendiri = voyage terjual − voyage kapal carteran masuk.

Di masukan ini hanya kapal kargo umum, voyage spot, yang memakai kapal carteran masuk (25%). Kapal kontainer tidak punya voyage spot dan kapal kargo umum tidak punya sewa berjangka.
Input: L3.OPS38.VOL_VOYAGE (mengisi L2.E6.VOL_LAYANAN; jangan mengisi L2.E6.VOL_LAYANAN), L2.E6.SUBKON_PCT.

**K-13 Freight atau sewa per voyage dan pendapatan tarif dasar.** Pendapatan diakui penuh pada bulan voyage dicatat terjual; tidak ada pengakuan bertahap atas voyage yang melintasi akhir bulan.
- Muatan efektif per voyage = yang **lebih kecil** antara tonase muat per voyage dan kapasitas muat kapal kelas itu. Batas ini mengikat hanya di kapal kargo umum, voyage spot (muat 7.200 t, kapasitas 7.000 t).
- Bila tarif sewa per hari sel itu **kosong**: freight per voyage = tarif per ton × muatan efektif.
- Bila tarif sewa per hari sel itu **diisi**: sewa per voyage = tarif sewa per hari × hari voyage (K-11b butir 4: termasuk hari pelabuhan dan hari tunda, tanpa hari ballast). Tarif per ton diabaikan. Tarif sewa yang diisi nol dianggap terisi (sewa nol).
- Freight setelah skenario = freight atau sewa per voyage × (1 + skenario harga).
- Pendapatan tarif dasar = voyage terjual (**seluruhnya**, termasuk yang dilayani kapal carteran masuk) × freight setelah skenario.

Freight memakai tonase **muat**, bukan tonase bongkar. Contoh: tug dan tongkang, sewa berjangka, Januari: 110.000.000 × 5,910256 = 650.128.205 per voyage.
Input: L3.OPS38.TON_MUAT (mengisi L2.E6.MUATAN_LAYANAN), L3.OPS38.KAP_TON (mengisi L2.E6.KAP_MUATAN), L3.OPS38.TARIF_TON, L3.OPS38.TARIF_SEWA_HARI (hasilnya mengisi L2.E6.HARGA). Jangan mengisi L2.E6.MUATAN_LAYANAN, L2.E6.KAP_MUATAN, dan L2.E6.HARGA.

**K-14 Demurrage dan pendapatan tambahan.** Per kelas × jenis kontrak:
- Laytime terpakai per voyage = jam dari NOR sampai mulai muat + jam muat + jam tunggu + jam bongkar (jam tunda tidak ikut).
- Jam melewati laytime = laytime terpakai − laytime yang diizinkan, **minimal nol**. Laytime yang diizinkan yang kosong dibaca nol, sehingga untuk sewa berjangka jam lewat = seluruh laytime terpakai (64 jam tug dan tongkang, 44 jam kapal kontainer); rupiahnya nol karena tarif demurrage sel itu kosong. Jam laytime yang tidak terpakai (kapal kontainer, kontrak angkut: 54 lawan 60 jam) tidak menimbulkan despatch.
- Tarif demurrage per jam = tarif demurrage per hari ÷ jam per hari.
- Pendapatan demurrage = voyage terjual (**seluruhnya**, termasuk kapal carteran masuk) × jam melewati laytime × tarif demurrage per jam.
- Pendapatan tambahan = voyage terjual × tambahan tarif per voyage; kosong (nol) di masukan ini.

Keduanya tidak diindeks dan tidak terkena skenario harga.
Input: L3.OPS38.JAM_IZIN, L3.OPS38.TARIF_DEM_HARI (hasilnya mengisi L2.E6.JAM_LEWAT dan L2.E6.TARIF_JAM_LEWAT), L2.E6.TAMBAHAN_UNIT (kosong). Jangan mengisi L2.E6.JAM_LEWAT dan L2.E6.TARIF_JAM_LEWAT.

**K-15 Potongan kontrak dan klaim susut muatan.** Per kelas × jenis kontrak:
- Potongan = pendapatan tarif dasar (K-13) × persen potongan kontrak.
- Persen klaim susut = susut muatan (%) × rasio klaim terhadap freight per satuan susut. Klaim pelanggan = pendapatan tarif dasar (K-13) × persen klaim susut.

Dasar keduanya **hanya pendapatan tarif dasar**: klaim tidak dihitung setelah potongan, dan demurrage tidak ikut dasar. Keduanya mengurangi pendapatan, dasar piutang, dan dasar PPN. Klaim diakui di bulan voyage itu, tanpa provisi.
Input: L2.E6.DISKON_PCT, L3.OPS38.SUSUT_PCT, L3.OPS38.PORSI_TANGGUNG (hasilnya mengisi L2.E6.KLAIM_PCT; jangan mengisi L2.E6.KLAIM_PCT).

**K-16 Pendapatan neto dan pendapatan total.** Pendapatan neto per kelas × jenis kontrak = pendapatan tarif dasar + pendapatan tambahan + pendapatan demurrage − potongan − klaim pelanggan. Pendapatan neto per jenis kontrak (jumlah atas kelas) adalah dasar piutang (K-90), dasar PPN keluaran (K-80), dan dasar komisi (K-41). Pendapatan bersih di laporan = jumlah pendapatan neto semua kelas dan jenis kontrak (di masukan ini Januari sekitar 59,54 M, Februari 44,93 M, Maret 59,79 M). Tidak ada pendapatan sampingan dan tidak ada penjualan internal.

**K-17 Isian engine yang tidak mengubah angka di paket ini.** Porsi penjualan internal, harga input valuta asing, dan luas area per kelas kosong. Jumlah pekerja harian (8) hanya dipakai cek kecukupan awak (memo).
Input: L2.E6.PORSI_INTERNAL (kosong), L2.E6.LUAS_ARMADA (kosong), L2.E6.HC_HARIAN.

**K-18 Beban penjualan khusus engine.** Nominal rupiah per jenis kontrak per bulan (komisi broker dan agen), diisi langsung dan tidak diindeks. Di masukan ini hanya voyage spot (150, 90, 160 juta). Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66). Ia terpisah dari, dan ditambahkan ke, komisi lapis umum (K-41).
Input: L2.E6.BEBAN_JUAL_LAIN.

---

## C. Biaya operasi kapal

Semua biaya di bagian ini dihitung dari **voyage armada sendiri** (K-12), kecuali sewa kapal carteran masuk (K-25), dan seluruhnya menjadi beban pokok bulan itu (K-37).

**K-20 Hari layar total.** Per kelas kapal:
- Hari layar bermuatan = jumlah atas jenis kontrak dari (voyage armada sendiri × hari layar per voyage, K-11b butir 1).
- Hari layar total = hari layar bermuatan ÷ (1 − porsi hari layar tanpa muatan). Porsi ballast adalah porsi terhadap hari layar **total**, bukan tambahan persen atas hari bermuatan. Bila porsinya tepat 1, hari layar total nol.

Hari ballast (= total − bermuatan) menaikkan pemakaian bunker, pelumas, dan servis per hari layar, tetapi **tidak** masuk hari voyage, voyage per hari kapal, unit-hari terpakai, atau sewa per voyage. Contoh Januari, tug dan tongkang: 139,2308 ÷ 0,55 = 253,1469 hari layar.
Input: L3.OPS38.BALLAST_PCT (mengisi L2.E6.KOSONG_PCT; jangan mengisi L2.E6.KOSONG_PCT).

**K-21 Pemakaian input operasi (bunker dan pelumas).**
- Pemakaian standar per kelas × input = hari layar total kelas (K-20) × pemakaian standar per hari layar. Tidak ada pemakaian saat di pelabuhan.
- Pemakaian rencana per kelas × input = pemakaian standar × (1 + persen selisih pemakaian input itu).
- Pemakaian per input = jumlah pemakaian rencana atas semua kelas.

Pemakaian standar bunker diisi di lapis khusus (ton per hari layar); pelumas diisi langsung per kelas (satuan pelumas per hari layar). Tiap input punya kelompok lewat atribut anggota: bunker `BBM`, pelumas `PERAWATAN`.
Input: L3.OPS38.BBM_PER_HARI (mengisi L2.E6.STANDAR untuk bunker), L2.E6.STANDAR (hanya untuk pelumas), L2.E6.SELISIH_PAKAI, L3.OPS38.KELOMPOK_INPUT (mengisi L2.E6.JENIS_INPUT; jangan mengisi L2.E6.JENIS_INPUT).

**K-22 Harga, rencana pembelian, dan stok input (satuan).** Per input:
- Harga beli setelah skenario = harga beli rupiah × (1 + skenario bahan × (1 − porsi harga mengikuti energi) + skenario energi × porsi harga mengikuti energi). Harga tanpa PPN dan **tidak diindeks inflasi**. Harga bunker diisi di lapis khusus (satu angka per bulan); harga pelumas diisi langsung.
- Target stok akhir = pemakaian input itu **bulan berikut** (K-03) × hari stok ÷ hari kalender **bulan itu**.
- Jumlah dibeli = pemakaian + target stok akhir − stok akhir bulan lalu, **minimal nol**. Di masukan ini batas nol mengikat sekali: pelumas Januari (stok pembuka 60.000 melebihi kebutuhan), sehingga stok akhir Januari pelumas di atas target.
- Stok akhir = stok akhir bulan lalu + jumlah dibeli − pemakaian.
- Nilai pembelian = jumlah dibeli × harga beli setelah skenario.

Jumlah nilai pembelian semua input adalah "pembelian bahan" lapis umum: dasar PPN masukan (K-81) dan utang usaha (K-91).
Input: L3.OPS38.HARGA_BUNKER (mengisi L2.E6.HARGA_LOKAL untuk bunker), L2.E6.HARGA_LOKAL (hanya untuk pelumas), L2.E6.PORSI_ENERGI, L3.OPS38.HARI_ROB (mengisi L2.E6.DIO_INPUT untuk bunker dan pelumas; jangan mengisi L2.E6.DIO_INPUT).
Saldo awal: L2.E6.STOK_UNIT per input.

**K-23 Persediaan input: rata-rata tertimbang bulanan, dan beban input per kelas.** Per input:
- Harga rata-rata = (saldo Rp akhir bulan lalu + nilai pembelian) ÷ (stok akhir bulan lalu + jumlah dibeli); nol bila pembaginya nol.
- Nilai input dipakai = pemakaian per input (K-21) × harga rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − nilai input dipakai.

Beban per kelas:
- Biaya input per kelas × input = pemakaian rencana kelas × input (K-21) × harga rata-rata input itu (bukan harga beli bulan itu).
- Beban BBM per kelas = biaya bunker. Beban ban dan pelumas per kelas = biaya pelumas. Beban input operasi lain nol, karena tidak ada input berkelompok `LAIN`.

Bunker dibebankan untuk **semua** jenis kontrak, termasuk sewa berjangka.
Saldo awal: L2.E6.SALDO_BAHAN dan L2.E6.STOK_UNIT per input.

**K-24 Uang jalan awak, biaya pelabuhan, penanganan muatan, dan kasbon.** Per kelas, dijumlahkan atas jenis kontrak, masing-masing × indeks inflasi:
- Beban uang jalan = voyage armada sendiri × uang jalan per voyage.
- Beban biaya rute = voyage armada sendiri × biaya pelabuhan dan agen per voyage. Voyage kapal carteran masuk tidak menanggung biaya pelabuhan.
- Beban penanganan muatan = voyage armada sendiri × muatan efektif (K-13) × biaya penanganan per ton (hanya kapal kargo umum, voyage spot).

Saldo uang muka operasional (kasbon) = jumlah beban uang jalan semua kelas bulan itu × hari uang jalan belum dipertanggungjawabkan ÷ hari kalender. Saldo dihitung ulang tiap bulan, tanpa PPN.

Uang jalan **dibayar tunai lewat kasbon**, bukan ditagih pemasok. Karena itu beban uang jalan masuk beban pokok (K-37) seperti biasa, tetapi **tidak** berakrual (K-66), **tidak** menimbulkan utang lain-lain (K-92), dan **tidak** masuk dasar PPN masukan (K-81). Satu-satunya pos neraca yang mengikutinya adalah saldo kasbon di atas. Biaya pelabuhan dan agen serta penanganan muatan tetap diperlakukan sebagai tagihan pemasok: berakrual, berutang, dan masuk dasar PPN masukan.
Input: L2.E6.UJ_LAYANAN, L3.OPS38.PELABUHAN_VOYAGE (mengisi L2.E6.RUTE_LAYANAN; jangan mengisi L2.E6.RUTE_LAYANAN), L2.E6.TARIF_TANGANI, L2.E6.HARI_KASBON.
Saldo awal: L2.E6.KASBON_SALDO.

**K-25 Sewa kapal carteran masuk.** Per kelas = jumlah atas jenis kontrak dari (voyage dilayani kapal carteran masuk, K-12 × tarif pihak ketiga per voyage). Tidak diindeks.
Input: L2.E6.TARIF_VENDOR.

**K-26 Servis dan suku cadang.** Per kelas = (hari layar **total** kelas, K-20 × servis per hari layar + kapal tersedia, K-10 × perawatan kapal per bulan) × indeks inflasi. Servis per hari layar hanya diisi untuk kapal kargo umum.
Input: L2.E6.SERVIS_KM (dibaca per hari layar), L3.OPS38.SERVIS_BULAN_KAPAL (mengisi L2.E6.SERVIS_BULAN_UNIT; jangan mengisi L2.E6.SERVIS_BULAN_UNIT).

**K-27 Perbaikan darurat, klaim asuransi, dan piutang klaim.**
- Biaya perbaikan darurat per kelas diisi nominal per bulan dan tidak diindeks. Seluruhnya masuk beban pokok kelas itu.
- Klaim asuransi yang pulih per kelas = biaya perbaikan darurat × porsi yang diklaim dan pulih. Diakui sebagai **pendapatan lain-lain** (K-100) pada bulan yang sama, tanpa PPN; tidak mengurangi beban pokok.
- Saldo piutang klaim akhir bulan = bagian klaim bulan itu yang belum cair + bagian klaim bulan lalu yang belum cair:
  - bagian bulan itu = jumlah klaim yang pulih semua kelas bulan itu × (hari klaim sampai diterima ÷ hari kalender bulan itu, paling banyak 1);
  - bagian bulan lalu = jumlah klaim yang pulih semua kelas **bulan lalu** × (kelebihan hari ÷ hari kalender **bulan lalu**, paling banyak 1). Kelebihan hari = hari klaim − hari kalender bulan itu, paling sedikit nol.
- Januari tidak punya bagian bulan lalu: saldo pembuka piutang klaim (300 juta) dianggap cair seluruhnya di Januari.
- Saldo hanya memuat klaim bulan itu dan bulan lalu, jadi tidak pernah melebihi jumlah klaim kedua bulan itu. Dihitung ulang tiap bulan, bukan ditumpuk dari saldo bulan lalu; selebihnya dianggap sudah diterima tunai.
- Di masukan ini hari klaim 60. Karena itu di ketiga bulan porsi klaim bulan itu adalah 1 (seluruhnya masih piutang). Kelebihan harinya 60 − 28 = 32 hari di Februari (atas 31 hari Januari) dan 60 − 31 = 29 hari di Maret (atas 28 hari Februari); keduanya melewati batas 1, jadi porsi klaim bulan lalu juga 1 (seluruhnya masih piutang).
- Cek hari klaim (memo) = hari kalender bulan itu + hari kalender bulan lalu − hari klaim, bila hasilnya negatif; selain itu nol. Januari selalu nol. **Di masukan ini cek bernilai −1 hari di Februari dan Maret**, karena 60 hari melebihi 59 hari kalender kedua bulan itu (31 + 28 dan 28 + 31). Ini bukan salah hitung dan tidak perlu dikoreksi: saldo memang hanya memuat dua bulan, dan cek itu memberi tahu bahwa satu hari klaim yang lebih lama tidak ikut terhitung.

Kasbon (K-24) dan piutang klaim adalah "aset operasi lain engine" (K-95).
Input: L2.E6.DARURAT, L2.E6.KLAIM_PULIH_PCT, L2.E6.HARI_KLAIM.
Saldo awal: L2.E6.PIUTANG_KLAIM.

---

## D. Docking dan kapal yang dikelola engine

Ada dua kelompok aset kapal. Armada **lama** dicatat di register aset lapis umum dengan tujuan PABRIK (K-60 sampai K-63); penyusutannya masuk pool penyusutan armada (K-29). Kapal **kelolaan engine** (dua set tug dan tongkang di saldo pembuka dan yang dibeli lewat K-10) dan docking yang dikapitalisasi dicatat di bagian ini, per kelas kapal, dan tidak ada di register aset.

**K-28 Docking yang dikapitalisasi.** Per kelas kapal:
- Pengeluaran docking diisi nominal per bulan, dibayar tunai bulan itu, dan dikapitalisasi.
- Amortisasi pengeluaran baru: tiap pengeluaran diamortisasi garis lurus sebesar pengeluaran ÷ interval manfaat (bulan), **mulai bulan pengeluaran itu sendiri**, selama interval manfaatnya. Amortisasi bulan itu = jumlah cicilan semua pengeluaran sejak Januari 2027 yang intervalnya masih berjalan. Contoh: tug dan tongkang 4,5 M ÷ 30 = 150 juta per bulan mulai Februari; kapal kargo umum 7 M ÷ 30 = 233,33 juta mulai Maret.
- Amortisasi saldo pembuka: setiap bulan mulai Januari sebesar saldo pembuka 31 Des 2026 **semula** ÷ sisa umur manfaat (18, 20, 12 bulan), paling banyak sebesar sisa saldo pembuka yang belum diamortisasi. Cicilannya tetap (333,33; 450; 416,67 juta), tidak dihitung ulang dari sisa saldo. Bila sisa umur kosong, saldo pembuka tidak diamortisasi.
- Amortisasi docking = amortisasi pengeluaran baru + amortisasi saldo pembuka.
- Saldo akhir = saldo akhir bulan lalu + pengeluaran − amortisasi.

Input: L3.OPS38.ANGGARAN_DOCKING (mengisi L2.E6.DOCKING_BAYAR), L3.OPS38.INTERVAL_DOCK (mengisi L2.E6.INTERVAL_DOCKING), L2.E6.DOCKING_SISA_UMUR. Jangan mengisi L2.E6.DOCKING_BAYAR dan L2.E6.INTERVAL_DOCKING.
Saldo awal: L2.E6.DOCKING_SALDO per kelas. Baris memo sisa saldo pembuka (L2.E6.DOCKING_BUKA_ASAL, L2.E6.DOCKING_BUKA_AKHIR) tidak diisi dan tidak diperlukan.

**K-28a Kapal kelolaan engine: pembelian dan penyusutan.** Per kelas kapal (di masukan ini hanya tug dan tongkang yang berisi):
- Pengeluaran pembelian = kapal baru masuk (K-10) × harga perolehan per unit. Dibayar tunai bulan itu, tanpa utang.
- Unit kelolaan akhir bulan = unit kelolaan akhir bulan lalu + kapal baru masuk − unit kelolaan dilepas (K-28b).
- Penyusutan saldo pembuka = **dasar saldo pembuka** ÷ sisa umur manfaat, setiap bulan mulai Januari. Dasar saldo pembuka mula-mula nilai buku 31 Des 2026; pada setiap bulan pelepasan ia dikalikan (1 − porsi unit dilepas bulan itu, K-28b) **sebelum** cicilan bulan itu dihitung, dan tetap sebesar itu untuk bulan-bulan berikutnya. Cicilannya **paling banyak** yang terkecil dari: (a) sisa saldo pembuka, yaitu sisa akhir bulan lalu × (1 − porsi unit dilepas bulan itu), dengan sisa akhir bulan = angka itu − cicilan bulan itu (sisa mula-mula = nilai buku 31 Des 2026), dan (b) nilai buku akhir bulan lalu − nilai buku unit dilepas bulan itu (K-28b). Bila sisa umur kosong, penyusutan ini nol.
- Penyusutan pembelian baru: tiap pengeluaran pembelian disusutkan garis lurus sebesar pengeluaran ÷ umur manfaat (bulan), **mulai bulan pembelian itu sendiri** (walau kapalnya baru beroperasi bulan berikutnya), selama umur manfaatnya. Pada bulan pelepasan (K-28b), harga perolehan pembelian yang ikut dilepas ÷ umur manfaat **dikurangkan** dari jumlah cicilan, mulai bulan lepas itu sendiri dan selama umur manfaat dihitung dari bulan lepas. Hasilnya **paling sedikit nol** dan **paling banyak** (nilai buku akhir bulan lalu + pengeluaran pembelian bulan itu − nilai buku unit dilepas − penyusutan saldo pembuka bulan itu). Tanpa nilai sisa.
- Penyusutan unit kelolaan = penyusutan saldo pembuka + penyusutan pembelian baru.
- Nilai buku akhir = nilai buku akhir bulan lalu + pengeluaran pembelian − penyusutan − nilai buku unit dilepas.

**Unit yang dilepas tidak disusutkan lagi sejak bulan lepas**: di bulan lepas itu sendiri ia sudah tidak disusutkan, walau kapalnya masih beroperasi penuh pada bulan itu (K-10). Porsi yang dilepas adalah rata-rata per kelas kapal, bukan umur atau harga kapal tertentu. Di masukan ini (tug dan tongkang):
- Januari dan Februari: cicilan saldo pembuka 44 M ÷ 110 = 400 juta; cicilan pembelian Februari 34 M ÷ 180 = 188,89 juta mulai Februari.
- Maret, 1 dari 3 unit dilepas, porsi 1/3: dasar saldo pembuka menjadi 29,33 M, cicilannya 266,67 juta; harga perolehan pembelian yang ikut dilepas 34 M × 1/3 = 11,33 M, jadi cicilan pembelian 188,89 − 62,96 = 125,93 juta. Jumlahnya 392,59 juta.

Kedua batas "paling banyak" dan batas nol tidak pernah mengikat di masukan ini.
Input: L2.E6.HARGA_UNIT, L2.E6.UMUR_UNIT, L2.E6.UNIT_SISA_UMUR.
Saldo awal: L2.E6.ASET_UNIT_SALDO dan L2.E6.UNIT_KELOLA per kelas. Baris memo L2.E6.UNIT_BUKA_ASAL, L2.E6.UNIT_BUKA_AKHIR, dan L2.E6.BRUTO_BARU tidak diisi: dua yang pertama mulai dari nilai buku pembuka, yang ketiga (harga perolehan pembelian, K-28b) mulai dari nol karena unit pembuka disusutkan lewat saldo pembuka.

**K-28b Pelepasan kapal kelolaan engine.** Per kelas kapal:
- Unit kelolaan dilepas = yang **lebih kecil** antara unit kelolaan dilepas yang diisi dan unit kelolaan akhir bulan lalu. Isian ini berdiri sendiri: tidak dihitung dari, dan tidak mengubah, kapal dilepas di K-10.
- Porsi unit dilepas = unit kelolaan dilepas ÷ unit kelolaan akhir bulan lalu (nol bila unit kelolaan bulan lalu nol). Satu porsi per kelas untuk semua unit kelolaannya, unit pembuka maupun pembelian baru, tanpa membedakan kapal mana yang keluar. Penyebutnya unit kelolaan engine, bukan seluruh armada kelas itu; kapal yang dibeli bulan itu belum terhitung.
- Harga perolehan pembelian yang ikut dilepas = porsi unit dilepas × harga perolehan pembelian yang masih dimiliki akhir bulan lalu. Harga perolehan pembelian yang masih dimiliki = akhir bulan lalu + pengeluaran pembelian − yang ikut dilepas; mulai dari nol di 31 Des 2026 (nilai buku pembuka tidak termasuk). Angka ini hanya dipakai untuk menurunkan cicilan di K-28a.
- Nilai buku per unit = nilai buku akhir bulan lalu ÷ unit kelolaan akhir bulan lalu (nol bila unit kelolaan bulan lalu nol). Ini rata-rata **semua** unit kelolaan, lama dan baru; pembaginya unit kelolaan, bukan armada seluruhnya.
- Nilai buku unit dilepas = unit kelolaan dilepas × nilai buku per unit.
- Hasil kas pelepasan = unit kelolaan dilepas × hasil pelepasan per unit.
- Laba (rugi) pelepasan = hasil kas pelepasan − nilai buku unit dilepas.

Pelepasan tidak dikenai PPN keluaran. Hasil kas diterima tunai bulan itu. Di masukan ini (Maret): nilai buku per unit 77.011.111.111 ÷ 3 = 25.670.370.370; hasil 22,8 M; rugi 2.870.370.370.
Input: L2.E6.UNIT_LEPAS_KELOLA, L2.E6.HASIL_LEPAS_UNIT.

**K-28c Penyajian aset kelolaan engine.**
- Neraca: saldo docking (K-28) + nilai buku kapal kelolaan (K-28a) semua kelas = "aset tetap kelolaan engine", bagian dari jumlah aset (K-102), di luar modal kerja.
- Arus kas investasi (K-103): pengeluaran docking dan pembelian kapal sebagai pengeluaran; hasil kas pelepasan (K-28b) sebagai penerimaan.
- PPN masukan (K-81): pengeluaran docking dan pembelian kapal masuk dasar PPN masukan, tanpa utang.
- Laba rugi: amortisasi docking dan penyusutan kapal kelolaan masuk beban pokok kelasnya **langsung** (K-37), tidak lewat pool dan tidak terkena faktor serap; keduanya termasuk penyusutan total (K-101). Laba (rugi) pelepasan masuk pendapatan (beban) lain-lain (K-100) dan dikeluarkan dari arus kas operasi (K-103).

---

## E. Upah awak, pool biaya armada, dan beban pokok

**K-29 Pool biaya armada.** Sembilan pool, dengan basis alokasi menurut urutan. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti armada, pangkalan, dan bengkel.

| No | Pool | Isi | Porsi variabel di masukan | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | 20% | orang-hari siap |
| 2 | Staf armada | Biaya SDM kelompok STAF_PABRIK (K-58) | kosong (tetap) | orang-hari siap |
| 3 | Penyusutan armada | Penyusutan aset register **dan aset hak guna** bertujuan PABRIK (K-62, K-64): armada lama, peralatan bengkel baru, dan lahan pool | kosong (tetap) | unit-hari siap |
| 4 | Asuransi armada | Jumlah atas kelas dari (kapal tersedia × premi per kapal per tahun) ÷ 12 × indeks inflasi | kosong (tetap) | unit-hari siap |
| 5 | Izin dan uji berkala | Dasar × indeks inflasi | kosong (tetap) | unit-hari siap |
| 6 | Pemeliharaan pool dan bengkel | Bagian dasar: dasar × indeks inflasi | 40% | unit-hari siap |
| 7 | Telematika | Dasar × indeks inflasi | kosong (tetap) | unit-hari siap |
| 8 | Utilitas pool | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | 50% | unit-hari siap |
| 9 | Rumah tangga pool | Dasar × indeks inflasi | kosong (tetap) | orang-hari siap |

Unit-hari siap dan orang-hari siap per kelas ada di K-11. Pool 1, 2, dan 3 dikalikan porsi biaya bersama engine, yang = 100% karena paket hanya berisi satu engine. Penyusutan kapal kelolaan engine dan amortisasi docking (bagian D) **tidak** masuk pool 3.
Input: L3.OPS38.PREMI_KAPAL (mengisi L2.E6.PREMI_UNIT_TAHUN; jangan mengisi L2.E6.PREMI_UNIT_TAHUN), L2.E6.POOL_IZIN_DASAR, L2.E6.POOL_BENGKEL_DASAR, L2.E6.POOL_TELEMATIKA_DASAR, L2.E6.POOL_UTILITAS_DASAR, L2.E6.POOL_RT_DASAR, L2.E6.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 6 dan 8 punya tarif per **unit-hari siap**, pada harga Desember 2026. Bagian mengikuti kegiatan pool itu = tarif × jumlah unit-hari siap semua kelas bulan itu (K-11; bukan unit-hari terpakai) × indeks inflasi, dan untuk utilitas pool juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool armada tunai (pool 4–9), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke kelas menurut porsi unit-hari siap kelas terhadap jumlah unit-hari siap semua kelas (kedua pool memakai basis yang sama), tanpa faktor serap. Ia menambah overhead per kelas (K-32 butir 5).

Input: L2.E6.POOL_BENGKEL_TARIF, L2.E6.POOL_UTILITAS_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 6 dan 8: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E6.POOL_VAR_PCT.

**K-31 Utilisasi armada, kapasitas normal, dan beban kapasitas menganggur.**
- Unit-hari terpakai per kelas = voyage armada sendiri kelas itu ÷ voyage per hari kapal (K-11c); nol bila pembaginya nol. Hasilnya sama dengan jumlah atas jenis kontrak dari (voyage armada sendiri × hari voyage). Voyage kapal carteran masuk dan hari ballast tidak ikut.
- Utilisasi armada = jumlah unit-hari terpakai semua kelas ÷ jumlah unit-hari siap semua kelas. Nilainya boleh di atas 1.
- Faktor serap = yang lebih kecil antara 1 dan (utilisasi armada ÷ utilisasi kapasitas normal). Satu faktor untuk semua pool dan semua kelas.
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap, dijumlahkan atas semua pool, dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu.

Di masukan ini utilisasi armada 0,8820; 0,7473; 0,9001 dengan kapasitas normal 0,80, jadi faktor serap 1; 0,9341; 1 dan beban kapasitas menganggur hanya Februari (340.301.926).
Input: L2.E6.KAP_NORMAL.

**K-32 Urutan dan cara alokasi pool.**
1. Kumpulkan sembilan pool (K-29; untuk pool 6 dan 8 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke kelas kapal menurut porsi basis kelas itu terhadap jumlah basis semua kelas (orang-hari siap atau unit-hari siap; lihat tabel K-29). Pool yang jumlah basisnya nol tidak dialokasikan dan masuk beban kapasitas menganggur (tidak terjadi di masukan ini).
5. Tambahkan bagian mengikuti kegiatan per kelas (K-29a). Hasilnya **overhead per kelas**.

Tidak ada alokasi bertahap antarpool.

**K-33 Upah awak per kelas.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan premi, THR, bonus, BPJS) × porsi biaya bersama (= 1) dialokasikan ke kelas menurut porsi kebutuhan awak kelas (K-11) terhadap jumlah kebutuhan awak semua kelas (di masukan ini 90 : 44 : 72 di Januari dan Februari, 99 : 44 : 72 di Maret). Basisnya jumlah awak, **bukan** orang-hari siap. Tidak terkena faktor serap. Premi dan upah harian ikut dialokasikan dengan cara yang sama, tidak ditelusuri ke kelas yang menimbulkannya. Upah harian dan premi sendiri dihitung di K-52.

**K-36 Varians beban pokok.** Pada bulan BP varians nol.
Input: L2.E6.HPP_GL (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Beban pokok per kelas = upah awak (K-33)
- \+ beban BBM, beban ban dan pelumas, dan beban input operasi lain (K-23)
- \+ servis dan suku cadang (K-26)
- \+ biaya perbaikan darurat (K-27, bruto; klaim yang pulih tidak dikurangkan)
- \+ uang jalan, biaya rute, dan penanganan muatan (K-24)
- \+ sewa kapal carteran masuk (K-25)
- \+ amortisasi docking (K-28) dan penyusutan kapal kelolaan (K-28a)
- \+ overhead per kelas (K-32).

Beban pokok penjualan di laporan = jumlah beban pokok semua kelas + beban kapasitas menganggur (K-31) + varians (nol, K-36). Seluruh biaya kapal dibebankan pada bulan terjadinya; yang tersisa di neraca hanya persediaan input (K-23) dan aset bagian D. Sebagai kontrol: jumlah overhead semua kelas + beban kapasitas menganggur = jumlah nilai sembilan pool + bagian mengikuti kegiatan.

---

## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Kosong (nol) di OPS-38: tidak ada ongkos kirim di luar voyage. Bila diisi: voyage terjual (K-12) per jenis kontrak × ongkos kirim per voyage, kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Pendapatan neto jenis kontrak (K-16) × persen komisi jenis kontrak itu. Di masukan ini hanya voyage spot, 1,25%. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per jenis kontrak per bulan, tidak diindeks. Di masukan ini hanya voyage spot, 75 juta di Februari. Kena PPN masukan dan masuk utang lain-lain; tidak masuk akrual.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman lapis umum (nol) + komisi (K-41) + promosi (K-42) + listing (K-43) + biaya SDM kelompok JUAL (K-58) + penyusutan aset register bertujuan JUAL (kendaraan pemasaran, Januari dan Februari saja) + beban kerugian piutang (K-90, bisa negatif) + beban penjualan khusus engine (K-18, jumlah semua jenis kontrak). Beban penjualan khusus engine kena PPN masukan dan masuk utang lain-lain.

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini tujuh pos diisi (sewa kantor, listrik dan air, telepon dan internet, ATK, jasa profesional, TI, administrasi bank) untuk dua departemen; jumlah dasarnya 61 juta per bulan. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (di masukan ini 20 juta × 25% = 5 juta per bulan), tidak diindeks. Alokasi ini dibayar tunai di bulan yang sama dan tidak kena PPN.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (awak kapal), TIDAK_LANGSUNG, STAF_PABRIK (staf armada, pangkalan, dan bengkel), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar (210, 20, 15, 10, 20) + jumlah khusus (kosong). Jumlah awak diisi langsung sebagai orang kelompok LANGSUNG; kebutuhan awak (K-11: 206 lalu 215 orang) tidak mengubahnya. Pekerja harian tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong).

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (diisi untuk LANGSUNG 10% dan TIDAK_LANGSUNG 5%).
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan premi awak.** Hanya untuk kelompok LANGSUNG. Jam awak harian total = jumlah atas kelas dan jenis kontrak dari (voyage **armada sendiri**, K-12 × jam awak harian per voyage). Upah harian dan premi = (jam awak harian total × tarif jam harian + jumlah atas kelas dan jenis kontrak dari (voyage armada sendiri × premi awak per voyage)) × indeks upah × (1 + skenario upah). Di masukan ini jam awak harian hanya di kapal kargo umum, voyage spot (40 jam), dan premi hanya di tug dan tongkang, kontrak angkut (3 juta). Contoh Januari: (4,5 × 40 × 30.000 + 22 × 3.000.000) × 1,05 = 74.970.000. Engine ini tidak punya biaya shift (K-11a).
Input: L2.E6.JAM_ORANG_LAYANAN, L1.9.TARIF_JAM_HARIAN, L2.E6.PREMI_LAYANAN.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus (di masukan: 2, jadi utang bonus nol di akhir Februari dan mulai terakru lagi di Maret).
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (di masukan ini batas hanya untuk Kesehatan 12 juta dan JP 10 juta). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas upah harian dan premi tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan premi bulan itu, hanya LANGSUNG) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke armada) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian dan premi (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah awak per kelas (K-33), lalu ke beban pokok penjualan bulan itu;
- TIDAK_LANGSUNG ke pool 1 (K-29);
- STAF_PABRIK ke pool 2 (K-29);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini peralatan bengkel baru dibelanjakan Januari (900 juta) dan Februari (600 juta) dan siap pakai Februari.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Contoh: armada lama tug dan tongkang (256 − 25,6 M) ÷ 180 = 1,28 M per bulan; peralatan bengkel baru (1.500 − 50 juta) ÷ 60 = 24,17 juta mulai Februari. Penyusutan per tujuan:
- PABRIK (armada lama ketiga kelas dan peralatan bengkel baru) ke pool penyusutan armada (pool 3, K-29), lalu ke beban pokok lewat overhead per kelas atau beban kapasitas menganggur; tidak ada bagian yang masuk persediaan;
- JUAL (kendaraan pemasaran) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Kapal kelolaan engine dan docking tidak dicatat di register ini (K-28, K-28a).
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap register.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Pelepasan di register ini tidak mengubah jumlah kapal di K-10. Di masukan ini kendaraan pemasaran dilepas Maret dengan hasil 150 juta (nilai buku akhir Februari 140 juta, laba 10 juta). Kapal yang dilepas Maret adalah kapal kelolaan engine (K-28b), bukan aset register.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini satu sewa, lahan pool (tujuan **PABRIK**): mulai Februari, 25 juta per bulan untuk 36 bulan, diskonto 12% setahun. Pembayaran diisi untuk Februari dan Maret saja; nilai kini memakai pembayaran bulan mulai sepanjang masa sewa.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar (di masukan ini 760.214.502).
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62. Karena tujuannya PABRIK, penyusutan aset hak guna masuk **pool penyusutan armada** (pool 3, K-29).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi; cicilan berhenti saat saldo pembuka habis. Di masukan ini sisa masa 2 bulan: 300 juta ÷ 2 = 150 juta di Januari dan Februari, nol di Maret; pembayaran Januari 24 juta bermasa 12 bulan menambah 2 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai engine) bulan itu × hari akrual ÷ hari kalender. **Overhead tunai engine** = pool armada tunai (pool 4–9, bagian dasar dan bagian bertarif, K-29a) + servis dan suku cadang (K-26) + biaya pelabuhan dan agen dan penanganan muatan (K-24) + sewa kapal carteran masuk (K-25) + biaya perbaikan darurat bruto (K-27), semua kelas. **Uang jalan tidak termasuk**, karena dibayar tunai lewat kasbon (K-24). Pembelian input operasi, beban penjualan, dan pengeluaran aset kelolaan engine tidak masuk dasar akrual. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.

Saldo pembuka akrual (2 M) ditetapkan sebelum ketentuan uang jalan ini dan masih menurut cara lama; ia dipakai apa adanya dan tidak dihitung ulang. Perubahan saldo di Januari karena itu memuat penyesuaian sekali yang masuk arus kas operasi dan kas Januari. Hal yang sama berlaku untuk utang lain-lain (K-92).
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input (kosong): L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas). Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Di masukan ini saldo pembuka revolver 5 M dilunasi penuh di Januari; Februari dan Maret tidak ada penarikan maupun saldo, dan kas akhir (sekitar 42,07 M, 36,60 M, 39,84 M) di atas kas minimum 15 M.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72† Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu. Di masukan ini dividen 12 M dibayar Maret; tidak ada setoran modal.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan voyage dicatat terjual. Dasar = pendapatan neto per jenis kontrak (K-16: termasuk demurrage, setelah potongan dan klaim susut) × porsi kena PPN jenis kontrak itu (di masukan ini 1 untuk ketiganya). PPN keluaran = dasar × tarif PPN. Klaim asuransi yang pulih (K-27), hasil pelepasan kapal dan aset (K-28b, K-63), dan uang muka pelanggan tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian input operasi + dasar pembelian non-bahan + belanja modal register aset (K-61) + pengeluaran aset kelolaan engine (pengeluaran docking dan pembelian kapal, K-28c). Pembelian input operasi = jumlah nilai pembelian semua input (K-22). Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai engine (K-66, tanpa uang jalan) + pengiriman lapis umum (nol) + promosi + listing + beban penjualan khusus engine (K-18). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: uang jalan (K-24), gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan dan amortisasi, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldo **positif di Januari dan negatif di Februari dan Maret** (sekitar +3,67 M, −2,30 M, −0,25 M; karena PPN masukan atas kapal, docking, dan bunker), jadi setoran Maret nol.

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun (60 juta di masukan ini), dikurangkan sekali dari angka kumulatif, bukan setiap bulan.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Di masukan ini saldo positif di ketiga bulan. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi. Di masukan ini saldonya aset dan turun setiap bulan (beban 20, 30, 30 juta).
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-38 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per jenis kontrak = pendapatan neto jenis kontrak bulan itu (K-16) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO; 30, 15, 21) ÷ hari kalender. Piutang termasuk PPN dan tidak dikurangi komisi atau beban penjualan. Cadangan kerugian per jenis kontrak = saldo piutang (termasuk PPN) × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan; bisa negatif, seperti Februari). Uang muka pelanggan (K-93) tidak dipotong dari piutang. Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha (pembelian input operasi).** Saldo = pembelian input operasi bulan itu (K-22, K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81; **tidak** termasuk uang jalan) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal, pengeluaran aset kelolaan engine, dan uang jalan tidak menimbulkan utang. Saldo pembuka utang lain-lain (6 M) masih menurut cara lama dan dipakai apa adanya, sehingga kas Januari memuat penyesuaian sekali (K-66).
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pelanggan (per jenis kontrak; di masukan ini hanya sewa berjangka) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = jumlah saldo persediaan input operasi (bunker dan pelumas; K-23). Tidak ada barang dalam proses, barang jadi, atau penyisihan penurunan nilai.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (kasbon, K-24, dan piutang klaim, K-27) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).
Input (kosong): L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN.

**K-96† Liabilitas modal kerja.** Utang usaha (K-91) + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (nol). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi + klaim asuransi yang pulih (K-27) + laba (rugi) pelepasan kapal kelolaan engine (K-28b)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + penyusutan aset kelolaan engine (amortisasi docking, K-28, + penyusutan kapal kelolaan, K-28a), yaitu **seluruh** penyusutan yang terjadi bulan itu. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + aset tetap kelolaan engine (K-28c) + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba (rugi) pelepasan aset register (K-63) dan pelepasan kapal kelolaan engine (K-28b)
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, kasbon, piutang klaim, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja (pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba; Maret 15 juta)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal dan atas docking dan pembelian kapal), klaim yang pulih, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap register + hasil kas pelepasan kapal kelolaan engine (K-28b) − belanja modal register − pengeluaran docking (K-28) − pengeluaran pembelian kapal (K-28a); semuanya tanpa PPN.
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81.
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.
- OCI pengukuran kembali = − pengukuran kembali imbalan kerja (K-57); OCI lindung nilai nol.

---

## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Pos per kelas × jenis kontrak ditulis untuk kesembilan pasangan; pasangan tanpa isian bernilai nol, kecuali disebut lain.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS38.HARI_TIDAK_SIAP | Hari tidak siap **per kapal** per kelas (K-11) = jam off-hire ÷ 24 + hari docking; **tidak** dikalikan jumlah kapal dan **tidak** termasuk hari libur atau hari tunda voyage. |
| L2.E6.UNIT_HARI_SIAP | Unit-hari siap per kelas (K-11) = kapal tersedia (armada akhir bulan **lalu**) × hari siap per kapal; **tidak** termasuk kapal yang dibeli bulan itu; kapal yang dilepas bulan itu masih dihitung. |
| L3.OPS38.HARI_LAYAR | Hari layar per voyage (K-11b) = mil per voyage ÷ mil per hari layar; **hanya** kaki bermuatan, tidak termasuk ballast. |
| L3.OPS38.HARI_VOYAGE | Hari voyage per voyage (K-11b) = hari layar + hari pelabuhan + hari tunda; **termasuk** jam NOR dan jam tunggu; **tidak** termasuk hari ballast. |
| L3.OPS38.HARI_VOYAGE_RATA | Hari voyage rata-rata per kelas (K-11c), tertimbang voyage **armada sendiri**; **tidak** memuat voyage kapal carteran masuk. |
| L3.OPS38.HARGA_VOYAGE | Freight atau sewa per voyage (K-13), **sebelum** skenario harga: tarif per ton × muatan efektif, atau tarif sewa per hari × hari voyage bila tarif sewa diisi; **tidak** termasuk demurrage, potongan, dan klaim. |
| L2.E6.MUATAN_EFEKTIF | Ton per voyage (K-13) = yang lebih kecil antara tonase muat dan kapasitas muat kelas; **tidak** dikurangi susut; dihitung juga untuk sewa berjangka (walau tidak dipakai menghitung sewanya) dan nol untuk pasangan tanpa isian tonase. |
| L2.E6.PDPT_KOTOR | Pendapatan tarif dasar (K-13) = voyage terjual × freight setelah skenario; **termasuk** voyage kapal carteran masuk; **sebelum** potongan dan klaim, tanpa demurrage dan tanpa PPN. |
| L3.OPS38.JAM_LEWAT_LAYTIME | Jam lewat **per voyage** (K-14) = laytime terpakai − laytime diizinkan, minimal nol; laytime diizinkan kosong dibaca nol, jadi sewa berjangka **tidak** nol (64 dan 44 jam); **tidak** termasuk jam tunda. |
| L2.E6.PDPT_LEWAT | Pendapatan demurrage (K-14) = voyage terjual × jam lewat × tarif demurrage per jam; **termasuk** voyage kapal carteran masuk; nol untuk sewa berjangka. |
| L2.E6.KLAIM | Klaim susut muatan (K-15) = pendapatan tarif dasar × susut × rasio klaim; dasarnya **sebelum** potongan dan **tanpa** demurrage; angka positif (pengurang pendapatan). |
| L2.E6.PDPT_NETO | Pendapatan neto (K-16) = tarif dasar + tambahan (nol) + demurrage − potongan − klaim; **tidak** dikurangi komisi dan beban penjualan; **tidak** termasuk klaim asuransi yang pulih. |
| L2.E6.JARAK_TOTAL | Hari layar total per kelas (K-20) = hari layar bermuatan armada sendiri ÷ (1 − porsi ballast); **termasuk** ballast; **tidak** termasuk hari pelabuhan, hari tunda, dan voyage kapal carteran masuk. |
| L2.E6.PAKAI | Pemakaian rencana per kelas × input dalam satuan input (K-21); **termasuk** selisih pemakaian terhadap standar dan pemakaian kaki ballast. |
| L2.E6.BELI_UNIT | Jumlah dibeli per input (K-22) = pemakaian + target stok − stok lalu, minimal nol; satuan input, bukan rupiah; pelumas Januari nol. |
| L2.E6.HARGA_RATA | Harga rata-rata tertimbang per input (K-23), dari saldo lalu + pembelian bulan itu; **bukan** harga beli bulan itu; tanpa PPN. |
| L2.E6.SALDO_BAHAN | Saldo persediaan Rp akhir per input (K-23); **tidak** termasuk PPN dan kasbon. |
| L2.E6.BEBAN_BBM | Beban bunker per kelas (K-23) = pemakaian rencana bunker × harga rata-rata; **termasuk** bunker sewa berjangka dan ballast; **tidak** termasuk pelumas. |
| L2.E6.BEBAN_RUTE | Biaya pelabuhan dan agen per kelas (K-24) = voyage armada sendiri × biaya per voyage × indeks inflasi; **tidak** termasuk voyage kapal carteran masuk, uang jalan, dan penanganan muatan. |
| L2.E6.BEBAN_TANGANI | Penanganan muatan per kelas (K-24) = voyage armada sendiri × muatan **efektif** × biaya per ton × indeks inflasi; **tidak** memakai tonase muat di atas kapasitas. |
| L2.E6.SEWA_VENDOR | Sewa kapal carteran masuk per kelas (K-25) = voyage kapal carteran masuk × tarif pihak ketiga; tidak diindeks. |
| L2.E6.BEBAN_SERVIS | Servis per kelas (K-26) = (hari layar total × servis per hari layar + kapal tersedia × perawatan per bulan) × indeks inflasi; **tidak** termasuk pelumas, perbaikan darurat, docking, dan pool bengkel. |
| L2.E6.KASBON_SALDO | Saldo kasbon semua kelas (K-24) = beban uang jalan bulan itu × 7 ÷ hari kalender; **saldo**, bukan beban. |
| L2.E6.PIUTANG_KLAIM | Saldo piutang klaim asuransi semua kelas (K-27) = klaim pulih bulan itu yang belum cair + sisa klaim pulih **bulan lalu** yang belum cair (hanya bila hari klaim melebihi hari kalender bulan itu; Januari tanpa sisa bulan lalu); **saldo**; paling banyak sebesar klaim kedua bulan itu; **tidak** memuat saldo pembuka, klaim yang lebih lama, dan klaim susut pelanggan. |
| L2.E6.DOCKING_AMORT | Amortisasi docking per kelas (K-28) = cicilan saldo pembuka + cicilan pengeluaran baru; **tidak** termasuk penyusutan kapal. |
| L2.E6.DOCKING_SALDO | Saldo docking akhir per kelas (K-28), setelah amortisasi bulan itu; **tidak** termasuk nilai buku kapal. |
| L2.E6.PENY_UNIT | Penyusutan kapal kelolaan engine per kelas (K-28a) = cicilan saldo pembuka + cicilan pembelian baru; **tidak** memuat porsi kapal yang dilepas, sejak bulan lepas; **tidak** termasuk armada lama di register (pool 3) dan docking. |
| L2.E6.LABA_LEPAS | Laba (rugi) pelepasan kapal kelolaan per kelas (K-28b); rugi = negatif; **tidak** termasuk pelepasan aset register (K-63). |
| L2.E6.ASET_UNIT_SALDO | Nilai buku kapal kelolaan akhir per kelas (K-28a), setelah penyusutan dan pelepasan; **tidak** termasuk armada lama dan docking. |
| L2.E6.UPAH_VARIABEL | Upah awak harian dan premi, semua kelas (K-52) = (jam awak harian × tarif jam + voyage × premi) × indeks upah, dari voyage armada sendiri; **tidak** termasuk gaji bulanan, THR, bonus, BPJS, dan uang jalan; engine tanpa biaya shift. |
| L2.E6.UPAH_ARMADA | Upah awak per kelas (K-33) = **seluruh** biaya SDM LANGSUNG × porsi kebutuhan awak; **termasuk** upah harian dan premi, THR, bonus, BPJS; **tidak** termasuk TIDAK_LANGSUNG dan STAF_PABRIK. |
| L2.E6.POOL_ASURANSI | Asuransi kapal semua kelas (K-29) = Σ(kapal tersedia × premi setahun) ÷ 12 × indeks inflasi; seluruh armada termasuk unit kelolaan; **tidak** termasuk asuransi kantor (K-45). |
| L2.E6.POOL_BENGKEL_GERAK | Bagian mengikuti kegiatan pool bengkel (K-29a) = tarif × unit-hari **siap** × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E6.POOL_UTILITAS_GERAK | Bagian mengikuti kegiatan utilitas pool (K-29a) = tarif × unit-hari **siap** × indeks inflasi × (1 + skenario energi); **tidak** termasuk bagian dasar. |
| L2.E6.HARI_JALAN | Unit-hari terpakai per kelas (K-31) = Σ(voyage armada sendiri × hari voyage); **tidak** termasuk hari ballast dan voyage kapal carteran masuk. |
| L2.E6.FAKTOR_SERAP | Faktor serap (K-31) = min(1; utilisasi armada ÷ 0,80); satu angka untuk semua kelas. |
| L2.E6.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap pool dasar yang tidak terserap; **tidak** termasuk bagian mengikuti kegiatan, upah awak, docking, dan penyusutan kapal kelolaan. |
| L2.E6.OVH_ARMADA | Overhead per kelas (K-32) = alokasi (variabel + tetap terserap) sembilan pool + bagian mengikuti kegiatan; **tidak** termasuk upah awak, servis, docking, dan beban menganggur. |
| L2.E6.HPP | Beban pokok per kelas (K-37), semua komponennya; **tidak** termasuk beban kapasitas menganggur. |
| L3.OPS38.TCE_HARI | TCE per unit-hari terpakai per kelas = (Σ jenis kontrak (pendapatan tarif dasar + tambahan + demurrage) − beban BBM − beban biaya rute) ÷ unit-hari terpakai (K-31); pendapatannya **sebelum** potongan dan klaim dan **termasuk** voyage kapal carteran masuk; **tidak** dikurangi sewa kapal carteran masuk, uang jalan, penanganan muatan, dan pelumas; pembaginya hanya armada sendiri dan tanpa hari ballast. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. Akun neraca = saldo akhir bulan (aset debit positif, liabilitas dan ekuitas kredit negatif). Beban dicatat **menurut sifat**: gaji awak ada di akun SDM, penyusutan armada lama di akun PENY; tidak ada akun beban pokok gabungan. Paket ini satu engine; semua akun engine diisi E6 saja, tanpa eliminasi.

Kontrol TB: jumlah semua akun neraca = 0, dan jumlah akun laba rugi **tanpa IDLE** = − laba bersih kumulatif. IDLE hanya menunjukkan bagian overhead yang tidak terserap; biayanya sudah ada di akun sifatnya (GAJI_POKOK, PENY, OVH_ARM_... dan seterusnya), jadi jangan dijumlahkan lagi.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| ARM_PDPT_DASAR | pendapatan tarif dasar semua kelas dan jenis kontrak (K-13), sebelum potongan dan klaim; kredit |
| ARM_PDPT_TAMBAHAN | nol (K-14) |
| ARM_PDPT_LEWAT | pendapatan demurrage (K-14); kredit |
| POTONGAN, KLAIM | potongan kontrak dan klaim susut muatan (K-15); debit |
| ARM_PDPT_KLAIM | klaim asuransi yang pulih (K-27); kredit |
| ARM_BBM, ARM_BAHAN_AWAT, ARM_INPUT_LAIN | beban bunker, beban pelumas, nol (K-23) |
| ARM_SERVIS, ARM_DARURAT | K-26; biaya perbaikan darurat bruto (K-27) |
| ARM_UJ, ARM_RUTE, ARM_TANGANI | uang jalan, biaya pelabuhan dan agen, penanganan muatan (K-24) |
| ARM_SEWA_VENDOR | sewa kapal carteran masuk (K-25) |
| ARM_AMORT_DOCKING, ARM_PENY_UNIT | amortisasi docking (K-28); penyusutan kapal kelolaan (K-28a) |
| OVH_ARM_ASURANSI, OVH_ARM_IZIN, OVH_ARM_TELEMATIKA, OVH_ARM_RT | pool 4, 5, 7, 9 (K-29), jumlah penuh sebelum faktor serap |
| OVH_ARM_BENGKEL, OVH_ARM_UTILITAS | pool 6 dan 8: bagian dasar **+** bagian mengikuti kegiatan (K-29a) |
| IDLE | beban kapasitas menganggur (K-31); hanya Februari yang berisi |
| VARIANS | nol (K-36) |
| GAJI_POKOK | gaji bulanan termasuk tunjangan dan lembur, kelima kelompok (K-51); tanpa upah harian |
| UPAH_HARIAN | upah awak harian dan premi (K-52) |
| THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | beban akrual kelima kelompok (K-53 sampai K-55), bukan pembayarannya |
| IMBALAN | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| KIRIM | nol (K-40) |
| KOMISI, PROMOSI, LISTING | K-41, K-42, K-43 |
| JUAL_KHUSUS | beban penjualan khusus engine (K-18) |
| CKPN_BEBAN | beban kerugian piutang (K-90); arus Februari kredit |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PROFESIONAL, GA_TI, GA_BANK | beban umum tunai yang diisi (K-45), jumlah kedua departemen; tujuh akun GA lain nol |
| JASA_MANAJEMEN | alokasi biaya bersama (K-45): 20 juta × 25% per bulan |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan register semua tujuan (K-62), tanpa docking dan kapal kelolaan; penyusutan aset hak guna (K-64) |
| BUNGA_BANK, BUNGA_SEWA | bunga kedua fasilitas (K-70, K-71); bunga sewa (K-64) |
| PDPT_BUNGA, LAIN_LAIN | input bulanan (K-100); kredit |
| LABA_JUAL_ASET | laba (rugi) pelepasan aset register (K-63) **+** kapal kelolaan engine (K-28b); di masukan ini Maret rugi neto, jadi debit |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | nol |
| PPN_MASUK, PPH25 | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) dan jumlah PPh 25 dibayar sejak Januari; debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| SALDO_LABA | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| ARM_PERS_OPS, ARM_UM_OPS, ARM_PIUTANG_KLAIM | saldo persediaan input (K-23), kasbon (K-24), piutang klaim (K-27) |
| ARM_DOCKING, ARM_ASET_UNIT | saldo docking (K-28), nilai buku kapal kelolaan (K-28a) |
| ASET_TETAP, AKUM, ADP | harga perolehan, akumulasi penyusutan (kredit), dan aset dalam penyelesaian register (K-60 sampai K-63) |
| akun neraca lain | saldo pos itu: KAS, PIUTANG (bruto), CKPN (kredit), UM_BELI (uang muka pemasok), PREPAID, ROU, ASET_PAJAK_TANGGUHAN (bertanda), UTANG_USAHA, UTANG_LAIN, UM_JUAL (jumlah uang muka pelanggan), AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI |
| PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, UTANG_PPH_FINAL | nol |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** kapasitas layanan per bulan, kebutuhan awak, unit lama yang dilepas lewat register, porsi unit kelolaan dilepas serta harga perolehan pembelian yang dilepas, yang masih dimiliki, dan yang disusutkan (langkah antara K-28a dan K-28b), pendapatan bersih, beban pokok, dan margin per voyage, pendapatan, beban pokok, dan margin per unit-hari siap, utilisasi per kelas, unit-hari menganggur, unit-hari tidak siap, unit-hari libur tidak beroperasi, hari ballast, bagian variabel beban pokok, dan semua cek (kapasitas, mutasi persediaan input, pemakaian lawan beban, pelepasan unit kelolaan, hari klaim, alokasi). Cek hari klaim bernilai −1 hari di Februari dan Maret; itu bukan salah hitung (K-27).

**Memo lapis khusus** (per bulan):
- Tonase bongkar per voyage = tonase muat (bukan muatan efektif) × (1 − susut muatan); tidak dipakai menghitung freight.
- Demurrage per voyage = jam melewati laytime × tarif demurrage per jam (K-14).
- BBM per voyage = hari layar per voyage ÷ (1 − porsi ballast) × standar bunker × harga rata-rata bunker; **tanpa** selisih pemakaian. Biaya voyage = BBM per voyage + biaya pelabuhan dan agen per voyage **tanpa** indeks inflasi. Karena itu keduanya tidak menyambung persis ke beban K-23 dan K-24.
- Per unit-hari siap per kelas: gaji awak (= upah awak K-33); penyusutan kapal dan docking (= alokasi pool 3 + amortisasi docking; **tidak** memuat penyusutan kapal kelolaan); biaya kapal (= upah awak + servis + overhead + amortisasi docking; juga tidak memuat penyusutan kapal kelolaan dan perbaikan darurat); margin (= margin per unit-hari siap engine).
- Hari kapal bekerja terhadap kalender = unit-hari terpakai ÷ (kapal tersedia × hari kalender).
- Saldo docking dikapitalisasi = jumlah saldo docking semua kelas. Piutang voyage = jumlah piutang usaha semua jenis kontrak (K-90, bruto).

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: kapal menurut register, pemakaian input dan beban pokok menurut buku besar, nilai buku kapal kelolaan menurut buku besar, unit-hari menurut log, TCE aktual, voyage ditagih menurut faktur, hari kapal bekerja menurut voyage account, dan bunker menurut laporan noon.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E6.UNIT_REGISTER, L2.E6.PAKAI_GL, L2.E6.ASET_UNIT_GL, L2.E6.HARI_JALAN_AKTUAL, L3.OPS38.TCE_AKTUAL, L3.OPS38.VOYAGE_FAKTUR, L3.OPS38.HARI_KERJA_AKTUAL, L3.OPS38.BBM_NOON.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E6` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kelas kapal `v` | E6 | `tug dan tongkang` (satu unit = satu set), `kapal kontainer`, `kapal kargo umum` | K-10 sampai K-37 |
| jenis kontrak `c` | E6 | `kontrak angkut per ton`, `sewa berjangka per hari`, `voyage spot` | K-12 sampai K-16; dipakai bersama lapis umum sebagai kanal (K-41, K-43, K-80, K-90, K-93) |
| input operasi `m` | E6 | `bunker` (atribut `L3.OPS38.KELOMPOK_INPUT=BBM`), `pelumas` (`L3.OPS38.KELOMPOK_INPUT=PERAWATAN`) | K-21 sampai K-23; nama `bunker` wajib persis karena menerima standar dan harga dari lapis khusus |
| pool `g` | E6 | `sdm tidak langsung`, `staf armada`, `penyusutan armada`, `asuransi armada`, `izin dan uji berkala`, `pemeliharaan pool`, `telematika`, `utilitas pool`, `rumah tangga pool` (**wajib sembilan, berurutan** seperti tabel K-29) | K-29; urutan menentukan isi dan basis alokasi; nama `penyusutan armada` dirujuk satu memo |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan`, `SDM dan umum` | K-45 |
| aset `a` | L1 | `armada lama tug dan tongkang`, `armada lama kapal kontainer`, `armada lama kapal kargo umum`, `peralatan bengkel baru` (keempatnya `PABRIK`; yang terakhir belanja Jan dan Feb, siap Feb), `kendaraan pemasaran` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `lahan pool`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E6.ARMADA, L2.E6.KANAL, L2.E6.BAHAN_OPS, L2.E6.POOL (lewat `anggota.csv` lingkup E6); L3.OPS38.ARMADA, L3.OPS38.KANAL, L3.OPS38.BAHAN (catatannya diganti `anggota.csv`).

Isian teks lain: status `BP`; tanggal perolehan, bulan siap, bulan lepas, dan bulan mulai sewa (`YYYY-MM`).

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol): jam per hari (K-11, K-11b, K-14), mil per hari layar (K-11b), jumlah voyage armada sendiri dan hari voyage rata-rata per kelas (K-11c), 1 − porsi ballast (K-20), stok lalu + jumlah dibeli tiap input (K-23), unit kelolaan bulan lalu (K-28b), voyage per hari kapal, jumlah unit-hari siap semua kelas (K-29a, K-31), jumlah basis tiap pool (K-32), dan pembagi semua memo. Pada masukan ini satu yang bernilai nol: unit kelolaan bulan lalu untuk kapal kontainer dan kapal kargo umum, sehingga nilai buku per unit, porsi unit dilepas, dan pelepasannya nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat): utilisasi kapasitas normal (K-31), jumlah kebutuhan awak semua kelas (K-33), sisa umur manfaat yang diisi (K-28, K-28a), interval manfaat docking di bulan ada pengeluaran (K-28), umur manfaat kapal di bulan ada pembelian (K-28a), umur aset register dan masa sewa (K-62, K-64), dan hari kalender. Pada masukan ini semuanya tidak nol. Interval docking terisi juga untuk kelas dan bulan tanpa pengeluaran; itu tidak berpengaruh.
