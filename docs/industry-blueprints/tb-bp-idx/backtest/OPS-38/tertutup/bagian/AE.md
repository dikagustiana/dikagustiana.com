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

