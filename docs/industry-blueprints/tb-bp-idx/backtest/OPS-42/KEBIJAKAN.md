# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-42 (distributor BBM industri dan gas dengan depot, armada truk, dan tabung sendiri)

Paket: lapis 1 umum, engine E1 (perdagangan: tebus, timbun, isi, jual) untuk **depot**, engine E6 (armada dan trip) untuk **armada**, lapis khusus OPS-42 (alokasi pemasok, uang muka tebusan, susut terima, tangki, dan angkut, volume depot menjadi trip truk, porsi biaya bersama, register tabung).
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Kebijakan lapis umum yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E ditulis per engine: K-10 sampai K-37 untuk depot (E1), K-110 sampai K-137 untuk armada (E6), dan K-150 sampai K-154 untuk aliran antar-engine. Angka yang diberi kata "di masukan ini" atau "contoh" hanya penanda untuk memeriksa hitungan; sumber angka tetap `masukan/`.

Istilah: **produk** `p` = BBM industri (liter), LPG tabung (kg), gas curah (kg); **segmen** `c` = pelanggan industri, agen dan pangkalan ("kanal" di lapis umum, sama untuk kedua engine); **pemasok** `r` ("prinsipal" di label registry); **kelas armada** `v` = truk tangki BBM, truk dan skid gas, tabung beredar; satuan layanan armada adalah **trip**, satuan aktivitasnya **km**; **input operasi** `m` = solar, ban, pelumas.

Urutan hitung yang aman: B.1 (penjualan depot), D.1 (pembelian dan persediaan depot), C.1 (kapasitas depot), E.3 K-150 (volume menjadi trip), B.2 dan C.2 (armada, jarak, input), D.2 (unit baru), H (SDM, butuh upah borongan depot dan premi armada), I dan J (aset, sewa), E.1 dan E.2 (pool dan beban pokok), lalu F, G, dan K sampai N.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan produk adalah liter untuk BBM industri dan kg untuk LPG tabung dan gas curah; di hitungan yang menjumlah lintas produk (unit ditangani depot, unit terjual sebagai basis pool) liter dan kg **dijumlah apa adanya**, tanpa konversi. Trip, km, unit-hari, dan satuan input boleh pecahan. Tidak ada pembulatan di langkah mana pun; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga beli, harga input, harga unit armada, dan tarif adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, piutang klaim pemasok, pembiayaan stok, kasbon, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Target stok produk (K-25) memakai penjualan bulan berikutnya dan target stok input armada (K-122) memakai pemakaian bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Pasangan produk × segmen yang tidak diisi (gas curah ke agen dan pangkalan) tidak punya volume. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral). Isian berperiode menimpa isian `*` untuk bulan itu saja.

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (di masukan: 5, 4, 5, jadi 26, 24, 26).
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06 Status bulan.** Semua bulan berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians kedua engine dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Di masukan ini indeks inflasi 1,004; 1,010024; 1,01507412 dan indeks upah 1,05 di ketiga bulan. Input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), pool depot tunai dasar dan ketiga tarif pool depot (K-29, K-29a), pool armada tunai dasar, premi asuransi armada, dan kedua tarif pool armada (K-129, K-129a), uang jalan (K-124), serta servis per km dan servis per unit per bulan (K-126).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif borongan depot, tarif jam harian, dan premi trip armada (K-52).
- Tidak diindeks (nilai nominal bulan itu): harga jual dan harga beli produk, insentif dan kompensasi per unit, harga solar, ban, dan pelumas, biaya perbaikan darurat, harga unit armada, uang muka, listing, biaya bersama entitas, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Semua input skenario kosong di masukan ini (faktor 1). Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: volume jual depot sesudah pemenuhan (K-10), jadi volume hasil skenario tidak dibatasi lagi oleh alokasi pemasok; dan jumlah trip armada (K-112), juga **satu kali**, karena trip dasar K-150 dihitung sebelum skenario;
- SKEN_HARGA: harga jual produk (K-10);
- SKEN_BAHAN: harga beli produk (K-26) dan bagian harga input armada yang tidak mengikuti energi (K-122);
- SKEN_ENERGI: listrik depot, utilitas pool armada (bagian dasar dan bertarif), dan bagian harga input armada yang mengikuti energi (solar 100%);
- SKEN_UPAH: dasar upah bulanan, tarif borongan, tarif jam harian, dan premi trip.
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Tidak ada pembelian, pinjaman, sewa, atau kas valas di masukan ini; kurs kosong. Bila ada, harga dalam USD dikonversi dengan kurs bulan itu.
Input (kosong): L1.1.KURS, L2.E1.HARGA_USD, L2.E1.BEA_PCT, L2.E6.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Penjualan, armada, dan pendapatan

### B.1 Engine depot (E1): volume dan pendapatan

**K-10 Volume jual, pemenuhan karena alokasi pemasok, dan pendapatan kotor.** Pendapatan diakui pada bulan barang dikirim. Volume jual adalah liter atau kg yang **diterima pelanggan** (susut angkut dihitung terpisah, K-24 dan K-150).
- Volume dibutuhkan diisi per produk × segmen per bulan.
- Tingkat pemenuhan per produk **tidak diisi langsung** = yang lebih kecil antara 1 dan (alokasi pemasok produk itu ÷ jumlah volume dibutuhkan produk itu atas semua segmen); nol bila jumlah volume dibutuhkan nol. Satu angka untuk semua segmen produk itu. Di masukan ini hanya LPG tabung di Maret yang kurang dari 1: 500.000 ÷ 560.000 = 0,892857.
- Volume jual = volume dibutuhkan × tingkat pemenuhan × (1 + skenario volume). Permintaan yang tidak terpenuhi hilang dari bulan itu (tidak dipindah ke bulan berikut).
- Pendapatan kotor = volume jual × harga jual per unit × (1 + skenario harga).
- Unit terjual per produk = jumlah volume jual atas semua segmen.

Input: L3.OPS42.VOLUME_DIBUTUHKAN (mengisi L2.E1.VOL_PESAN), L3.OPS42.ALOKASI_PEMASOK (hasilnya mengisi L2.E1.PEMENUHAN), L3.OPS42.HARGA_JUAL (mengisi L2.E1.HARGA). Jangan mengisi L2.E1.VOL_PESAN, L2.E1.PEMENUHAN, dan L2.E1.HARGA.

**K-11 Potongan penjualan.** Potongan = pendapatan kotor × persen diskon. Di masukan ini hanya BBM industri × pelanggan industri (0,3%). Potongan mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: L2.E1.DISKON_PCT (diisi langsung).

**K-14 Pendapatan neto.** Per produk × segmen = pendapatan kotor − potongan − promo dan rafaksi (nol) − retur (nol). Pendapatan neto per segmen (jumlah atas produk) adalah dasar piutang (K-90), dasar PPN keluaran (K-80), dan dasar komisi (K-41).

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto depot semua produk dan segmen. Armada tidak menyumbang pendapatan (K-113) dan tidak ada penjualan internal (K-153).

**K-17 Blok depot yang kosong di masukan ini.** Semuanya nol dan tidak perlu dihitung:
- promo dan rafaksi, retur (nilai, unit, layak, rusak) dan klaim barang rusak;
- biaya saluran, beban penjualan khusus, garansi, dan **seluruh blok pengiriman depot** (titik antar, trip, BBM, perawatan, tol, jasa angkut): pengiriman dilakukan armada E6 dan biayanya ada di beban pokok (K-137), bukan beban penjualan;
- jasa pendukung: lini `jasa pendukung` punya anggota tetapi tanpa isian, jadi pendapatan dan beban pokoknya nol;
- penghapusan stok, penyisihan penurunan nilai, susut proses, biaya proses dikapitalisasi, ongkos masuk, dan bobot arus retur;
- penjualan internal.
Input (semuanya kosong): L2.E1.PROMO_PCT, L2.E1.RETUR_PCT, L2.E1.LAYAK_PCT, L2.E1.KLAIM_RUSAK_PCT, L2.E1.KOMISI_SALURAN_PCT, L2.E1.BEBAN_JUAL_LAIN, L2.E1.GARANSI_PCT, L2.E1.UKURAN_DROP, L2.E1.PORSI_SENDIRI, L2.E1.DROP_TRIP, L2.E1.KM_TRIP, L2.E1.LITER_KM, L2.E1.HARGA_BBM, L2.E1.PERAWATAN_KM, L2.E1.TOL_TRIP, L2.E1.TARIF_ANGKUT, L2.E1.KAP_MUAT, L2.E1.VOL_JASA, L2.E1.TARIF_JASA, L2.E1.BIAYA_JASA_UNIT, L2.E1.HAPUS_PCT, L2.E1.USANG_PCT, L2.E1.NRV_POTONG_PCT, L2.E1.SUSUT_PROSES_PCT, L2.E1.BIAYA_PROSES_UNIT, L2.E1.ONGKOS_MASUK, L2.E1.BIAYA_MASUK_UNIT, L2.E1.BOBOT_RETUR, L2.E1.PORSI_INTERNAL.

### B.2 Engine armada (E6): unit, hari siap, trip

**K-110 Mutasi armada.** Per kelas armada:
- Unit tersedia bulan itu = armada **akhir bulan lalu**. Unit yang masuk bulan itu baru beroperasi bulan berikutnya; unit yang keluar bulan itu masih dihitung penuh pada bulan keluarnya.
- Armada akhir bulan = armada akhir bulan lalu + unit masuk − unit keluar.

Di masukan ini unit tersedia truk tangki BBM 6, 6, 7 (masuk 1 di Februari); truk dan skid gas 5 setiap bulan; tabung beredar 4.000, 3.960, 4.220 (masuk 300 di Februari, keluar 40 setiap bulan). Unit keluar di sini **hanya** mengurangi jumlah unit: tidak ada penghapusan nilai buku, laba rugi, atau kas.
Input: L3.OPS42.UNIT_MASUK (mengisi L2.E6.UNIT_BELI), L3.OPS42.UNIT_KELUAR (mengisi L2.E6.UNIT_LEPAS). Jangan mengisi L2.E6.UNIT_BELI dan L2.E6.UNIT_LEPAS.
Saldo awal: L2.E6.UNIT_AKHIR per kelas.

**K-111 Hari siap, unit-hari siap, dan awak.** Per kelas armada:
- Hari siap per unit = hari **kerja** (K-05) + hari libur yang tetap beroperasi − hari servis per unit. Di masukan ini truk tangki BBM 27; 24,5; 27 dan truk dan skid gas 27; 24; 27. Untuk tabung beredar hari servis diisi sama dengan hari kerja, jadi hari siap dan unit-hari siapnya **nol**.
- Unit-hari siap = unit tersedia (K-110) × hari siap per unit.
- Kebutuhan awak = unit tersedia × awak per unit (truk 2; tabung kosong = nol). Orang-hari siap = kebutuhan awak × hari siap per unit.

Kebutuhan awak hanya dasar alokasi (K-132, K-133) dan cek kecukupan (memo); gaji awak dihitung dari jumlah orang kelompok LANGSUNG (K-50).
Input: L3.OPS42.HARI_SERVIS (mengisi L2.E6.HARI_OFF), L3.OPS42.HARI_LIBUR_OPERASI (mengisi L2.E6.HARI_LIBUR_JALAN), L3.OPS42.AWAK_PER_UNIT (mengisi L2.E6.AWAK_UNIT). Jangan mengisi L2.E6.HARI_OFF, L2.E6.HARI_LIBUR_JALAN, dan L2.E6.AWAK_UNIT.

**K-111a Shift tambahan.** Kedua engine **tidak punya** blok shift tambahan: tidak ada shift cadangan, biaya shift, atau pembulatan ke atas. Kelebihan beban di atas kapasitas hanya memunculkan cek kapasitas (memo).

**K-112 Trip armada.** Trip per kelas × segmen **tidak diisi langsung** = trip dasar dari volume jual depot **sebelum** skenario volume (K-150) × (1 + skenario volume, K-08). Jadi trip naik sebanding dengan volume jual hasil skenario, satu kali. Seluruh trip dilayani armada sendiri (porsi pihak ketiga kosong). Tabung beredar tidak punya trip.
Input: L2.E6.SUBKON_PCT (kosong). Jangan mengisi L2.E6.VOL_LAYANAN.

**K-113 Pendapatan armada.** Nol. Armada hanya mengantar barang depot: tidak ada tarif, tambahan, denda waktu, potongan, atau klaim pelanggan, dan tidak ada tagihan internal ke depot.
Input (kosong): L2.E6.HARGA, L2.E6.TAMBAHAN_UNIT, L2.E6.JAM_LEWAT, L2.E6.TARIF_JAM_LEWAT, L2.E6.DISKON_PCT, L2.E6.KLAIM_PCT, L2.E6.BEBAN_JUAL_LAIN, L2.E6.PORSI_INTERNAL.

---

## C. Kapasitas depot dan operasi armada

### C.1 Engine depot (E1)

**K-20 Jam tersedia dan kapasitas aktivitas.** Per aktivitas (`bongkar dan terima`, `timbun dan dipping`, `pengisian dan muat`):
- jam tersedia = hari kerja (K-05) × shift per hari × jam efektif per shift × jumlah lini × (1 − persen henti; kosong berarti nol);
- kapasitas unit per bulan = jam tersedia × kapasitas unit per jam per lini.
Input: L2.E1.SHIFT, L2.E1.JAM_SHIFT, L2.E1.LINI, L2.E1.HENTI_PCT, L2.E1.KAP_JAM.

**K-21 Unit yang ditangani.** Per produk × aktivitas = unit dibeli bulan itu (K-25, unit ditebus **sebelum** dikurangi susut terima) × bobot arus masuk aktivitas + unit terjual produk (K-10) × bobot arus keluar aktivitas. Di masukan ini `bongkar dan terima` menangani arus masuk penuh, `timbun dan dipping` setengah arus masuk dan setengah arus keluar, `pengisian dan muat` arus keluar penuh.
Input: L2.E1.BOBOT_MASUK, L2.E1.BOBOT_KELUAR.

**K-22 Jam pompa, jam orang, dan utilisasi.**
- Jam pompa (jam alat) per aktivitas = jumlah atas produk dari (unit ditangani × jam pompa per unit). Jam orang per aktivitas dihitung sama dengan jam orang per unit.
- Jam pompa **per produk** dan jam orang **per produk** = jumlah yang sama atas semua aktivitas.
- Kebutuhan operator aktivitas = orang per lini per shift × jumlah lini × shift per hari. Jam orang tersedia = kebutuhan operator × jam efektif per shift × hari kerja (tanpa faktor henti).
- Utilisasi aktivitas = yang **terbesar** dari tiga rasio: jam pompa ÷ jam tersedia; jumlah unit ditangani semua produk ÷ kapasitas unit per bulan; jam orang ÷ jam orang tersedia. Rasio yang pembaginya nol bernilai nol. Tidak dibatasi 1.
- Utilisasi penentu = utilisasi tertinggi di antara aktivitas. Di masukan ini `pengisian dan muat` di ketiga bulan, dari rasio unit ditangani: 0,8479; 0,7588; 0,8995.

Jumlah pekerja harian (6) hanya dipakai cek kecukupan operator (memo).
Input: L2.E1.JAM_MESIN_UNIT, L2.E1.JAM_ORANG_UNIT, L2.E1.ORANG_PER_LINI, L2.E1.HC_HARIAN.

**K-23 Ruang tangki.** Ruang terpakai per produk = stok **akhir** bulan itu dalam unit (K-25) × ruang per unit. Utilisasi ruang = jumlah ruang terpakai semua produk ÷ kapasitas tangki (1.100.000); nol bila kapasitas kosong. Di masukan ini 0,4578; 0,6458; 0,5833, selalu di bawah utilisasi penentu.
Input: L3.OPS42.RUANG_PER_UNIT (mengisi L2.E1.RUANG_UNIT), L3.OPS42.KAP_TANGKI (mengisi L2.E1.KAP_RUANG). Jangan mengisi L2.E1.RUANG_UNIT dan L2.E1.KAP_RUANG.

### C.2 Engine armada (E6)

Semua biaya di bagian ini menjadi beban pokok bulan itu (K-137).

**K-120 Jarak tempuh.** Per kelas armada:
- Jarak bermuatan = jumlah atas segmen dari (trip, K-112 × km bermuatan per trip).
- Jarak total = jarak bermuatan ÷ (1 − porsi km tanpa muatan). Porsi km kosong adalah porsi terhadap jarak **total**, bukan tambahan persen atas jarak bermuatan. Bila porsinya tepat 1, jarak total nol.

Contoh Januari, truk tangki BBM: (175,2629 × 90 + 30,0451 × 60) ÷ 0,5 = 35.152,73 km. Tabung beredar nol.
Input: L3.OPS42.KM_TRIP (mengisi L2.E6.JARAK_LAYANAN), L3.OPS42.KOSONG_BALIK (mengisi L2.E6.KOSONG_PCT). Jangan mengisi L2.E6.JARAK_LAYANAN dan L2.E6.KOSONG_PCT.

**K-121 Pemakaian solar, ban, dan pelumas.**
- Pemakaian rencana per kelas × input = jarak total kelas (K-120) × pemakaian standar per km × (1 + persen selisih pemakaian input itu). Selisih pemakaian di masukan ini hanya solar (3%).
- Pemakaian per input = jumlah pemakaian rencana atas semua kelas.

Pemakaian standar solar dan ban diisi di lapis khusus; pelumas diisi langsung di engine. Tiap input punya kelompok lewat atribut anggota: solar `BBM`; ban dan pelumas `PERAWATAN`.
Input: L3.OPS42.KONSUMSI_SOLAR (mengisi L2.E6.STANDAR untuk solar), L3.OPS42.BAN_PER_KM (mengisi L2.E6.STANDAR untuk ban), L2.E6.STANDAR (diisi langsung hanya untuk pelumas), L2.E6.SELISIH_PAKAI, L3.OPS42.KELOMPOK_INPUT (mengisi L2.E6.JENIS_INPUT; jangan mengisi L2.E6.JENIS_INPUT).

**K-122 Harga, rencana pembelian, dan stok input (satuan).** Per input:
- Harga beli = harga beli rupiah × (1 + skenario bahan × (1 − porsi harga mengikuti energi) + skenario energi × porsi harga mengikuti energi). Tidak diindeks inflasi.
- Target stok akhir = pemakaian input itu **bulan berikut** (K-03) × hari stok ÷ hari kalender **bulan itu**.
- Jumlah dibeli = pemakaian + target stok akhir − stok akhir bulan lalu, **minimal nol** (di masukan ini selalu positif).
- Stok akhir = stok akhir bulan lalu + jumlah dibeli − pemakaian.
- Nilai pembelian = jumlah dibeli × harga beli.

Jumlah nilai pembelian semua input adalah bagian "pembelian bahan" lapis umum (K-81, K-91).
Input: L3.OPS42.HARGA_SOLAR (mengisi L2.E6.HARGA_LOKAL untuk solar), L3.OPS42.HARGA_BAN (mengisi L2.E6.HARGA_LOKAL untuk ban), L2.E6.HARGA_LOKAL (diisi langsung hanya untuk pelumas), L2.E6.PORSI_ENERGI, L2.E6.DIO_INPUT.
Saldo awal: L2.E6.STOK_UNIT per input.

**K-123 Persediaan input: rata-rata tertimbang bulanan, dan beban input per kelas.** Per input:
- Harga rata-rata = (saldo Rp akhir bulan lalu + nilai pembelian) ÷ (stok akhir bulan lalu + jumlah dibeli); nol bila pembaginya nol.
- Nilai input dipakai = pemakaian per input × harga rata-rata. Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − nilai input dipakai.

Beban per kelas = pemakaian rencana kelas × input × harga rata-rata input itu. Beban BBM = solar; beban ban dan pelumas = ban + pelumas; beban input operasi lain nol (tidak ada input berkelompok `LAIN`).
Saldo awal: L2.E6.SALDO_BAHAN dan L2.E6.STOK_UNIT per input.

**K-124 Uang jalan dan kasbon.** Beban uang jalan dan tol per kelas = jumlah atas segmen dari (trip × uang jalan per trip) × indeks inflasi. Saldo uang muka operasional (kasbon sopir) = jumlah beban uang jalan semua kelas bulan itu × hari kasbon (2) ÷ hari kalender; dihitung ulang tiap bulan, tanpa PPN.

**Uang jalan dibayar tunai lewat kasbon: tidak berakrual (K-66), tidak berutang (K-92), dan tidak berPPN masukan (K-81).** Bebannya tetap masuk beban pokok per kelas (K-137).
Input: L3.OPS42.UJ_TRIP (mengisi L2.E6.UJ_LAYANAN; jangan mengisi L2.E6.UJ_LAYANAN), L2.E6.HARI_KASBON.
Saldo awal: L2.E6.KASBON_SALDO.

**K-125 Biaya rute, penanganan muatan, dan sewa armada pihak ketiga.** Kosong (nol) di masukan ini.
Input (kosong): L2.E6.RUTE_LAYANAN, L2.E6.TARIF_TANGANI, L2.E6.TARIF_VENDOR.

**K-126 Servis dan suku cadang.** Per kelas = (jarak **total** kelas, K-120 × servis per km + unit tersedia, K-110 × servis per unit per bulan) × indeks inflasi. Tabung beredar hanya punya bagian per unit (2.500 per tabung per bulan, uji dan perbaikan tabung): Januari 4.000 × 2.500 × 1,004 = 10.040.000.
Input: L3.OPS42.SERVIS_KM (mengisi L2.E6.SERVIS_KM; jangan mengisi L2.E6.SERVIS_KM), L2.E6.SERVIS_BULAN_UNIT.

**K-127 Perbaikan darurat, klaim asuransi, dan piutang klaim asuransi.**
- Biaya perbaikan darurat per kelas diisi nominal per bulan (truk tangki BBM Februari 8 juta), tidak diindeks, seluruhnya masuk beban pokok kelas itu.
- Klaim asuransi yang pulih = biaya perbaikan darurat × porsi pulih (60%). Diakui sebagai **pendapatan lain-lain** (K-100) pada bulan yang sama, tanpa PPN; tidak mengurangi beban pokok.
- Saldo piutang klaim asuransi akhir bulan dihitung ulang tiap bulan sebagai jumlah dua bagian:
  - klaim **bulan itu** yang belum cair = klaim yang pulih semua kelas bulan itu × hari klaim (30) ÷ hari kalender bulan itu, **paling banyak** sebesar klaim bulan itu;
  - klaim **bulan lalu** yang belum cair = klaim yang pulih semua kelas bulan lalu × (hari klaim − hari kalender **bulan itu**, minimal nol) ÷ hari kalender **bulan lalu**, **paling banyak** sebesar klaim bulan lalu. Bagian ini nol di Januari: saldo pembuka dianggap cair di Januari.
- Klaim yang lebih lama dari bulan lalu tidak pernah ikut. Di masukan ini Januari nol; Februari 4.800.000 (30 hari melebihi 28 hari, jadi seluruh klaim Februari); Maret nol, karena tidak ada klaim baru dan 30 hari tidak melebihi 31 hari.

Kasbon dan piutang klaim asuransi adalah "aset operasi lain engine" armada (K-95).
Input: L2.E6.DARURAT, L2.E6.KLAIM_PULIH_PCT, L2.E6.HARI_KLAIM.
Saldo awal: L2.E6.PIUTANG_KLAIM.

---

## D. Pembelian, persediaan, dan aset engine

### D.1 Engine depot (E1)

**K-24 Susut tangki dan susut angkut (unit).** Persen susut tangki dan persen susut angkut diisi terhadap **volume terjual**. Mesin mengubahnya dulu menjadi persen terhadap stok pembuka: (persen susut tangki + persen susut angkut) × unit terjual ÷ stok unit akhir bulan lalu; nol bila stok akhir bulan lalu nol. Unit susut = stok unit akhir bulan lalu × persen itu. Jadi selama stok pembuka tidak nol, unit susut = (persen tangki + persen angkut) × unit terjual bulan itu. Contoh BBM industri Januari: (0,1% + 0,15%) × 1.550.000 = 3.875 liter. Susut **terima** tidak masuk sini (K-25). Label registry menyebut susut ini "selisih opname".
Input: L3.OPS42.SUSUT_TANGKI_PCT, L3.OPS42.SUSUT_ANGKUT_PCT (hasilnya mengisi L2.E1.SUSUT_PCT; jangan mengisi L2.E1.SUSUT_PCT).

**K-25 Rencana tebusan dan stok unit.**
- Target stok akhir (unit) = unit terjual produk **bulan berikut** (K-03) × (hari waktu tunggu + hari siklus tebus + hari pengaman) ÷ hari kalender **bulan itu**. Contoh BBM industri Januari: 1.270.000 × (2 + 3 + 2) ÷ 31 = 286.774,19 liter.
- Kebutuhan unit layak = unit terjual + unit susut (K-24) + target stok akhir − stok akhir bulan lalu, **minimal nol** (di masukan ini selalu positif, jadi stok akhir sama dengan target).
- Unit dibeli (ditebus) = kebutuhan unit layak ÷ (1 − persen susut terima). Unit layak masuk stok = unit dibeli × (1 − persen susut terima). Unit diklaim saat terima = unit dibeli × persen susut terima.
- Stok akhir (unit) = stok akhir bulan lalu + unit layak masuk stok − unit terjual − unit susut.

Alokasi pemasok (K-10) membatasi **volume jual**, bukan unit dibeli.
Input: L3.OPS42.LEAD_TIME_TEBUS (mengisi L2.E1.LEAD_TIME), L3.OPS42.SIKLUS_TEBUS (mengisi L2.E1.SIKLUS_PESAN), L3.OPS42.HARI_PENGAMAN (mengisi L2.E1.PENGAMAN), L3.OPS42.SUSUT_TERIMA_PCT (mengisi L2.E1.SELISIH_TERIMA_PCT). Jangan mengisi L2.E1.LEAD_TIME, L2.E1.SIKLUS_PESAN, L2.E1.PENGAMAN, dan L2.E1.SELISIH_TERIMA_PCT.
Saldo awal: L2.E1.STOK_UNIT per produk.

**K-26 Harga beli dan nilai pembelian.** Harga beli per unit = harga tebus rupiah bulan itu × (1 + skenario bahan). Nilai pembelian per produk = unit dibeli (termasuk yang nanti diklaim) × harga beli; bruto sebelum rabat dan klaim. Nilai ini menambah persediaan (K-28) dan menjadi dasar PPN masukan (K-81) dan utang usaha (K-91).
Input: L3.OPS42.HARGA_BELI (mengisi L2.E1.HARGA_LOKAL; jangan mengisi L2.E1.HARGA_LOKAL).

**K-27 Pengurang nilai persediaan dari pemasok.** Tiga pos, per produk, semuanya mengurangi nilai persediaan bulan itu:
- Rabat pembelian = nilai pembelian produk × jumlah atas pemasok dari (porsi pembelian produk itu dari pemasok × persen rabat pemasok itu). Di masukan ini hanya pemasok utama (0,2%). Contoh LPG tabung: 0,8 × 0,2% = 0,16%.
- Klaim saat terima = unit diklaim saat terima (K-25) × harga beli (K-26), **tanpa** biaya proses sendiri per unit, karena biaya itu tidak ditagihkan ke pemasok. Di masukan ini biaya proses kosong, jadi nilainya sama dengan unit diklaim × harga beli.
- Kompensasi penurunan harga = stok unit akhir **bulan lalu** × kompensasi per unit. Di masukan ini hanya LPG tabung di Maret (150 per kg).
Input: L3.OPS42.PORSI_PEMASOK (mengisi L2.E1.PORSI_PRINSIPAL; jangan mengisi L2.E1.PORSI_PRINSIPAL), L2.E1.RABAT_BELI_PCT, L2.E1.PP_UNIT.

**K-28 Persediaan: rata-rata tertimbang bulanan.** Per produk:
- Biaya rata-rata per unit = (saldo Rp akhir bulan lalu + nilai pembelian − klaim saat terima − rabat − kompensasi) ÷ (stok unit akhir bulan lalu + unit layak masuk stok); nol bila pembaginya nol.
- Beban pokok barang terjual = unit terjual × biaya rata-rata.
- Beban susut dan selisih persediaan = unit susut (K-24) × biaya rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − klaim saat terima − rabat − kompensasi − beban pokok barang terjual − beban susut. Hasilnya sama dengan stok unit akhir × biaya rata-rata.

Biaya depot dan biaya armada **tidak** dikapitalisasi ke persediaan. Tidak ada barang rusak dari retur, penghapusan, dan penyisihan (K-17).
Saldo awal: L2.E1.SALDO_DAGANG, L2.E1.STOK_UNIT, L2.E1.PENYISIHAN_SALDO (nol) per produk.

**K-28b Insentif pemasok (pengurang beban pokok).** Insentif = unit terjual produk × insentif per unit terjual (hanya BBM industri, 15 per liter). Mengurangi beban pokok penjualan bulan itu (K-37), tidak mengurangi nilai persediaan.
Input: L2.E1.INSENTIF_UNIT.

**K-28c Klaim terhitung per pemasok, klaim ditolak, piutang klaim pemasok, dan uang muka tebusan.**
- Klaim terhitung per pemasok = jumlah atas produk dari [(klaim saat terima + insentif + kompensasi) produk itu × porsi pembelian produk itu dari pemasok] + [jumlah atas produk dari (nilai pembelian × porsi pembelian dari pemasok)] × persen rabat pemasok itu.
- Klaim ditolak = klaim terhitung × persen klaim ditolak pemasok itu (30% dan 50%). Persen ini mengenai **seluruh** klaim terhitung, termasuk rabat dan insentif, bukan hanya klaim susut terima. Jumlah klaim ditolak semua pemasok **menambah** beban pokok penjualan (K-37); rabat, klaim, dan insentif yang sudah dicatat tidak dikoreksi.
- Saldo piutang klaim pemasok = (klaim terhitung − klaim ditolak) × hari tagih klaim ÷ hari kalender (30 dan 45 hari; tidak dibatasi). Dihitung ulang setiap bulan.
- Uang muka tebusan kepada pemasok diisi sebagai **saldo akhir bulan** per pemasok; perubahannya arus kas operasi. Uang muka ini **berbeda** dari uang muka pemasok lapis umum (K-93) dan tidak mengurangi utang usaha.

Piutang klaim pemasok dan uang muka tebusan adalah "aset operasi lain engine" depot (K-95).
Input: L3.OPS42.KLAIM_DITOLAK_PCT (mengisi L2.E1.TOLAK_PCT), L3.OPS42.HARI_TAGIH_KLAIM (mengisi L2.E1.HARI_TAGIH_KLAIM), L3.OPS42.UANG_MUKA_TEBUSAN (mengisi L2.E1.UM_PRINSIPAL). Jangan mengisi L2.E1.TOLAK_PCT, L2.E1.HARI_TAGIH_KLAIM, dan L2.E1.UM_PRINSIPAL.
Saldo awal: L2.E1.PIUTANG_PRINSIPAL dan L2.E1.UM_PRINSIPAL per pemasok.

**K-28d Pembiayaan persediaan.** Saldo pembiayaan stok = jumlah atas produk dari (saldo persediaan Rp akhir bulan itu, K-28 × porsi stok dibiayai; hanya BBM industri, 50%). Bunga = saldo pembiayaan **akhir bulan lalu** × suku bunga tahunan (9,5%) ÷ 12 (Januari 2.211.000.000 × 9,5% ÷ 12 = 17.503.750). Bunga dibayar tunai bulan itu dan disajikan di beban keuangan (K-100). Saldo ini adalah liabilitas operasi lain engine (K-96): perubahannya arus kas **operasi**, dan ia **bukan** fasilitas pinjaman lapis umum (K-70, K-71).
Input: L2.E1.PORSI_DIBIAYAI, L2.E1.BUNGA_STOK_PCT.
Saldo awal: L2.E1.SALDO_PEMBIAYAAN.

### D.2 Engine armada (E6): unit baru yang dikelola engine

Ada dua kelompok aset armada. Truk dan tabung **lama** dicatat di register aset lapis umum (K-60 sampai K-62) dan penyusutannya masuk pool bersama (K-151). Truk dan tabung yang **dibeli lewat K-110** dicatat di bagian ini, per kelas, dan tidak ada di register aset.

**K-128 Pembelian dan penyusutan unit baru.** Per kelas armada:
- Pengeluaran pembelian = unit masuk (K-110) × harga perolehan per unit (truk tangki 1,15 M; tabung 1,4 juta). Dibayar tunai bulan itu, tanpa utang.
- Penyusutan: tiap pengeluaran pembelian disusutkan garis lurus sebesar pengeluaran ÷ umur manfaat (bulan), **mulai bulan pembelian itu sendiri** (walau unitnya baru beroperasi bulan berikutnya), selama umur manfaatnya, tanpa nilai sisa. Bila ada unit kelolaan yang dilepas, harga perolehan pembelian yang ikut dilepas ÷ umur manfaat dikurangkan dari jumlah cicilan sejak bulan lepas (K-128a; nol di masukan ini). Hasilnya paling sedikit nol dan paling banyak nilai buku akhir bulan lalu + pembelian bulan itu − nilai buku unit dilepas − penyusutan saldo pembuka unit kelolaan (dua pos terakhir nol; kedua batas tidak mengikat di masukan ini). Mulai Februari: truk tangki 1.150 juta ÷ 96 = 11.979.166,67 dan tabung 420 juta ÷ 120 = 3.500.000 per bulan.
- Nilai buku akhir = nilai buku akhir bulan lalu + pengeluaran pembelian − penyusutan − nilai buku unit dilepas (nol di masukan ini).

Unit keluar tabung (K-110) **tidak** mengurangi nilai buku atau penyusutan mana pun; ia bukan pelepasan unit kelolaan (K-128a).
Input: L2.E6.HARGA_UNIT, L2.E6.UMUR_UNIT.
Saldo awal: L2.E6.ASET_UNIT_SALDO dan L2.E6.UNIT_KELOLA per kelas (semuanya nol). Baris memo L2.E6.UNIT_BUKA_ASAL, L2.E6.UNIT_BUKA_AKHIR, dan L2.E6.BRUTO_BARU (harga perolehan pembelian yang masih dimiliki, mulai dari nol) tidak diperlukan.

**K-128a Pelepasan unit kelolaan dan docking.** Kosong (nol) di masukan ini: tidak ada unit kelolaan yang dilepas, saldo pembuka unit kelolaan, atau biaya docking dan perawatan besar yang dikapitalisasi.

Ketentuan bila kelak diisi (tidak hidup di masukan ini): unit kelolaan yang dilepas **tidak disusutkan di bulan lepas** dan sesudahnya. Porsi yang dilepas dihitung **rata-rata per kelas unit** = unit kelolaan dilepas ÷ unit kelolaan akhir bulan lalu (nol bila unit bulan lalu nol), bukan per unit tertentu. Harga perolehan pembelian yang ikut dilepas = porsi itu × harga perolehan pembelian yang masih dimiliki akhir bulan lalu, dan cicilan saldo pembuka turun menurut porsi yang sama.
Input (kosong): L2.E6.UNIT_LEPAS_KELOLA, L2.E6.HASIL_LEPAS_UNIT, L2.E6.UNIT_SISA_UMUR, L2.E6.DOCKING_BAYAR, L2.E6.INTERVAL_DOCKING, L2.E6.DOCKING_SISA_UMUR.
Saldo awal: L2.E6.DOCKING_SALDO (nol). Baris memo L2.E6.DOCKING_BUKA_ASAL dan L2.E6.DOCKING_BUKA_AKHIR tidak diperlukan.

**K-128b Penyajian unit baru.** Nilai buku semua kelas = "aset tetap kelolaan engine", bagian dari jumlah aset (K-102), di luar modal kerja. Pengeluaran pembelian masuk arus kas investasi (K-103) dan dasar PPN masukan (K-81), tanpa utang. Penyusutannya masuk beban pokok kelasnya **langsung** (K-137), tidak lewat pool dan tidak terkena faktor serap, dan termasuk penyusutan total (K-101).

---

## E. Pool biaya, beban pokok, dan aliran antar-engine

"Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti depot **dan** armada bersama-sama. Biaya bersama itu dibagi ke kedua engine dengan porsi tetap: depot 40%, armada 60% (K-151).

### E.1 Engine depot (E1): pool depot, upah layan, dan beban pokok

**K-29 Pool biaya depot.** Sepuluh pool, berurutan:

| No | Pool | Isi | Porsi variabel di masukan | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × porsi depot | 20% | jam orang |
| 2 | Staf depot | Biaya SDM kelompok STAF_PABRIK × porsi depot | kosong (tetap) | jam orang |
| 3 | Penyusutan depot | (Penyusutan register aset **dan aset hak guna** bertujuan PABRIK) × porsi depot; jadi memuat 40% penyusutan truk dan tabung lama dan 40% sewa lahan pool truk | kosong (tetap) | jam pompa |
| 4 | Listrik | Bagian dasar: dasar (25 juta) × indeks inflasi × (1 + skenario energi) | 40% | jam pompa |
| 5 | Air dan utilitas | Bagian dasar: dasar (2,5 juta) × indeks inflasi | 50% | jam pompa |
| 6 | Pemeliharaan pompa | Bagian dasar: dasar (10 juta) × indeks inflasi | 40% | jam pompa |
| 7 | Pemeliharaan tangki | Dasar (8 juta) × indeks inflasi | kosong (tetap) | luas per produk (2.400; 1.600; 800) |
| 8 | Keamanan depot | Dasar (18 juta) × indeks inflasi | kosong (tetap) | luas per produk |
| 9 | Tera dan dipping | Dasar (6 juta) × indeks inflasi | kosong (tetap) | unit terjual per produk (K-10) |
| 10 | Asuransi stok dan depot | Dasar (15 juta) × indeks inflasi | kosong (tetap) | luas per produk |

Input: L3.OPS42.LISTRIK_DEPOT (mengisi L2.E1.POOL_LISTRIK_DASAR), L2.E1.POOL_AIR_DASAR (diisi langsung), L3.OPS42.PEML_POMPA (mengisi L2.E1.POOL_PEML_ALAT_DASAR), L3.OPS42.PEML_TANGKI (mengisi L2.E1.POOL_PEML_BANG_DASAR), L3.OPS42.KEAMANAN_DEPOT (mengisi L2.E1.POOL_KEAMANAN_DASAR), L3.OPS42.TERA_DIPPING (mengisi L2.E1.POOL_MUTU_DASAR), L3.OPS42.ASURANSI_DEPOT (mengisi L2.E1.POOL_ASURANSI_STOK_DASAR), L2.E1.LUAS_PRODUK. Jangan mengisi L2.E1.POOL_LISTRIK_DASAR, L2.E1.POOL_PEML_ALAT_DASAR, L2.E1.POOL_PEML_BANG_DASAR, L2.E1.POOL_KEAMANAN_DASAR, L2.E1.POOL_MUTU_DASAR, dan L2.E1.POOL_ASURANSI_STOK_DASAR.

**K-29a Bagian pool depot yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per **jam pompa**, pada harga Desember 2026 (35.000, 2.000, 12.000). Bagian mengikuti kegiatan = tarif × jumlah jam pompa semua produk bulan itu (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool depot tunai (pool 4–10), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam pompa produk, tanpa faktor serap.
Input: L2.E1.POOL_LISTRIK_TARIF, L2.E1.POOL_AIR_TARIF, L2.E1.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap (depot).** Bagian variabel pool = nilai pool (pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E1.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur (depot).** Utilisasi acuan = yang lebih tinggi antara utilisasi penentu aktivitas (K-22) dan utilisasi ruang tangki (K-23). Faktor serap = yang lebih kecil antara 1 dan (utilisasi acuan ÷ utilisasi normal depot 0,80). Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Beban kapasitas menganggur = jumlah bagian tetap semua pool − jumlah yang diserap, ditambah (variabel + tetap terserap) pool yang jumlah basisnya nol (tidak terjadi di masukan ini). Di masukan ini faktor serap 1; 0,948531; 1 dan beban kapasitas menganggur hanya Februari (12.138.940).
Input: L3.OPS42.UTIL_NORMAL_DEPOT (mengisi L2.E1.KAP_NORMAL; jangan mengisi L2.E1.KAP_NORMAL).

**K-32 Urutan dan cara alokasi biaya depot.**
1. Kumpulkan sepuluh pool (K-29; pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk.
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a). Hasilnya **biaya gudang per produk** (biaya depot per produk).

**K-33 Upah layan langsung (depot).** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah borongan depot **dan premi trip armada**, THR, bonus, BPJS) × porsi depot dialokasikan ke produk menurut porsi jam orang produk (K-22). Tidak terkena faktor serap.

**K-34 Biaya gudang dan layan.** Per produk = upah layan langsung (K-33) + biaya gudang per produk (K-32). Seluruhnya dibebankan ke beban pokok bulan itu; tidak ada bagian yang masuk persediaan.

**K-36 Varians biaya depot.** Pada bulan BP nol.
Input (kosong): L2.E1.GL_LISTRIK, L2.E1.GL_AIR, L2.E1.GL_PEML_ALAT, L2.E1.GL_PEML_BANG, L2.E1.GL_KEAMANAN, L2.E1.GL_MUTU, L2.E1.GL_ASURANSI_STOK, L2.E1.STOK_AKTUAL_GL.

**K-37 Beban pokok depot.** Jumlah atas semua produk dari beban pokok barang terjual (K-28) dan beban susut dan selisih persediaan (K-28)
- \+ biaya gudang dan layan semua produk (K-34)
- \+ beban kapasitas menganggur depot (K-31)
- \+ klaim ditolak semua pemasok (K-28c)
- − insentif pemasok (K-28b).

Rabat, klaim saat terima, dan kompensasi penurunan harga tidak muncul sendiri; pengaruhnya lewat biaya rata-rata (K-28). Bunga pembiayaan stok ada di beban keuangan. Contoh Januari: 29.097.375.004.

### E.2 Engine armada (E6): pool armada, upah awak, dan beban pokok

**K-129 Pool biaya armada.** Sembilan pool, berurutan:

| No | Pool | Isi | Porsi variabel di masukan | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG × porsi armada | 20% | orang-hari siap |
| 2 | Staf armada | Biaya SDM kelompok STAF_PABRIK × porsi armada | kosong (tetap) | orang-hari siap |
| 3 | Penyusutan armada | (Penyusutan register aset **dan aset hak guna** bertujuan PABRIK) × porsi armada; jadi memuat 60% penyusutan tangki, pompa, dan sistem otomasi depot, dan **tidak** memuat penyusutan unit baru (K-128) | kosong (tetap) | unit-hari siap |
| 4 | Asuransi armada | Jumlah atas **ketiga** kelas dari (unit tersedia × premi per unit per tahun) ÷ 12 × indeks inflasi | kosong (tetap) | unit-hari siap |
| 5 | Izin dan uji berkala | Dasar (15 juta) × indeks inflasi | kosong (tetap) | unit-hari siap |
| 6 | Pemeliharaan pool | Bagian dasar: dasar (12 juta) × indeks inflasi | 40% | unit-hari siap |
| 7 | Telematika | Dasar (9 juta) × indeks inflasi | kosong (tetap) | unit-hari siap |
| 8 | Utilitas pool | Bagian dasar: dasar (6 juta) × indeks inflasi × (1 + skenario energi) | 50% | unit-hari siap |
| 9 | Rumah tangga pool | Dasar (5 juta) × indeks inflasi | kosong (tetap) | orang-hari siap |

Karena unit-hari siap dan orang-hari siap tabung nol (K-111), tabung tidak menerima overhead sama sekali; premi asuransi tabung (30.000 per tabung per tahun) ikut pool 4 dan dibebankan ke kedua kelas truk. Contoh pool 4 Januari: (6 × 18 juta + 5 × 12 juta + 4.000 × 30.000) ÷ 12 × 1,004 = 24.096.000.
Input: L3.OPS42.PREMI_ASURANSI (mengisi L2.E6.PREMI_UNIT_TAHUN), L3.OPS42.IZIN_KIR (mengisi L2.E6.POOL_IZIN_DASAR), L3.OPS42.BENGKEL_POOL (mengisi L2.E6.POOL_BENGKEL_DASAR), L3.OPS42.TELEMATIKA (mengisi L2.E6.POOL_TELEMATIKA_DASAR), L3.OPS42.UTILITAS_POOL (mengisi L2.E6.POOL_UTILITAS_DASAR), L2.E6.POOL_RT_DASAR (diisi langsung). Jangan mengisi L2.E6.PREMI_UNIT_TAHUN, L2.E6.POOL_IZIN_DASAR, L2.E6.POOL_BENGKEL_DASAR, L2.E6.POOL_TELEMATIKA_DASAR, dan L2.E6.POOL_UTILITAS_DASAR.

**K-129a Bagian pool armada yang mengikuti kegiatan (tarif pool).** Pool 6 dan 8 punya tarif per **unit-hari siap** (20.000; dan 5.000, 5.000, 5.500), pada harga Desember 2026. Bagian mengikuti kegiatan = tarif × jumlah unit-hari siap semua kelas bulan itu (K-111; bukan unit-hari terpakai; tabung nol) × indeks inflasi, dan untuk utilitas juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan; jumlah inilah yang dibayar dan masuk pool armada tunai (pool 4–9).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-130), faktor serap (K-131), dan alokasi pool (K-132).
- Bagian mengikuti kegiatan dibebankan **langsung** ke kelas menurut porsi unit-hari siap, tanpa faktor serap.
Input: L2.E6.POOL_BENGKEL_TARIF, L2.E6.POOL_UTILITAS_TARIF.

**K-130 Pemisahan variabel dan tetap (armada).** Sama dengan K-30, dengan porsi variabel pool armada (pool 6 dan 8: bagian dasar saja).
Input: L2.E6.POOL_VAR_PCT.

**K-131 Utilisasi armada, kapasitas normal, dan beban kapasitas menganggur (armada).**
- Unit-hari terpakai per kelas = jumlah trip kelas itu atas semua segmen ÷ trip per unit per hari (truk tangki 1,5; truk dan skid gas 2); nol bila trip per hari kosong (tabung).
- Utilisasi armada = jumlah unit-hari terpakai semua kelas ÷ jumlah unit-hari siap semua kelas. Boleh di atas 1.
- Faktor serap = yang lebih kecil antara 1 dan (utilisasi armada ÷ utilisasi normal armada 0,80). Satu faktor untuk semua pool dan kelas.
- Beban kapasitas menganggur = jumlah bagian tetap semua pool × (1 − faktor serap), ditambah pool yang jumlah basisnya nol (tidak terjadi di masukan ini).

Di masukan ini utilisasi armada 0,830053; 0,764584; 0,802538, faktor serap 1; 0,955730; 1, dan beban kapasitas menganggur hanya Februari (13.838.432). Faktor serap armada tidak terkait faktor serap depot.
Input: L3.OPS42.TRIP_PER_HARI (mengisi L2.E6.LAYANAN_HARI), L3.OPS42.UTIL_NORMAL_ARMADA (mengisi L2.E6.KAP_NORMAL). Jangan mengisi L2.E6.LAYANAN_HARI dan L2.E6.KAP_NORMAL.

**K-132 Urutan dan cara alokasi pool armada.** Seperti K-32: kumpulkan sembilan pool (bagian dasar saja untuk pool 6 dan 8), pecah variabel dan tetap, kalikan bagian tetap dengan faktor serap armada, alokasikan (variabel + tetap terserap) tiap pool langsung ke kelas menurut porsi basisnya (orang-hari siap atau unit-hari siap), lalu tambahkan bagian mengikuti kegiatan per kelas (K-129a). Hasilnya **overhead per kelas**.

**K-133 Upah awak per kelas.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58, termasuk upah borongan depot dan premi trip) × porsi armada dialokasikan ke kelas menurut porsi **kebutuhan awak** (K-111; 12 : 10 di Januari dan Februari, 14 : 10 di Maret), bukan orang-hari siap. Tidak terkena faktor serap.

**K-136 Varians beban pokok armada dan isian yang tidak mengubah angka.** Varians nol pada bulan BP. Pekerja harian armada dan luas per kelas kosong.
Input (kosong): L2.E6.HPP_GL, L2.E6.HC_HARIAN, L2.E6.LUAS_ARMADA, L2.E6.UNIT_REGISTER, L2.E6.PAKAI_GL, L2.E6.ASET_UNIT_GL, L2.E6.HARI_JALAN_AKTUAL.

**K-137 Beban pokok armada dan beban pokok penjualan di laporan.** Beban pokok per kelas = upah awak (K-133) + beban BBM + beban ban dan pelumas (K-123) + beban uang jalan (K-124) + servis (K-126) + perbaikan darurat bruto (K-127) + penyusutan unit baru (K-128) + overhead per kelas (K-132). Beban pokok armada = jumlah beban pokok semua kelas + beban kapasitas menganggur armada (K-131). Beban pokok tabung beredar hanya servis per unit dan penyusutan tabung baru.

**Beban pokok penjualan di laporan = beban pokok depot (K-37) + beban pokok armada.** Biaya angkut ke pelanggan jadi ada di beban pokok, bukan di beban penjualan. Contoh Januari: 29.097.375.004 + 957.540.366 = 30.054.915.370.

### E.3 Aliran antar-engine dan lingkup

**K-150 Volume depot menjadi trip armada.** Per segmen:
1. Muatan efektif per trip = yang lebih kecil antara isi per trip kelas × segmen itu dan kapasitas isi kelas itu (8.000 liter; 4.500 kg). Di masukan ini kapasitas tidak pernah mengikat (isi 8.000 dan 5.000 liter; 4.000 dan 3.000 kg).
2. Volume dimuat per produk = volume jual produk itu ke segmen itu **sebelum skenario volume** (volume jual K-10 ÷ (1 + skenario volume); di masukan ini sama dengan volume jual K-10) ÷ (1 − persen susut angkut produk itu). Hanya susut **angkut**; susut tangki dan susut terima tidak ikut.
3. Trip truk tangki BBM = volume dimuat BBM industri ÷ muatan efektif truk tangki di segmen itu.
4. Trip truk dan skid gas = (volume dimuat LPG tabung + volume dimuat gas curah) ÷ muatan efektif truk gas di segmen itu.

Hasilnya trip dasar; faktor skenario volume baru dikalikan di K-112. Trip pecahan, tidak dibulatkan; nol bila muatan efektif nol atau bila 1 + skenario volume nol. Contoh Januari, pelanggan industri: BBM 1.400.000 ÷ 0,9985 ÷ 8.000 = 175,2629 trip; gas (120.000 ÷ 0,9995 + 250.000 ÷ 0,999) ÷ 4.000 = 92,5776 trip.
Input: L3.OPS42.ISI_PER_TRIP (mengisi L2.E6.MUATAN_LAYANAN), L3.OPS42.KAP_ISI (mengisi L2.E6.KAP_MUATAN), L3.OPS42.SUSUT_ANGKUT_PCT. Jangan mengisi L2.E6.MUATAN_LAYANAN dan L2.E6.KAP_MUATAN.

**K-151 Biaya bersama.** Lima biaya lapis umum dibagi ke kedua engine dengan porsi tetap (depot 40%, armada 60%), satu porsi untuk kelimanya: biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, penyusutan register aset bertujuan PABRIK, dan penyusutan aset hak guna bertujuan PABRIK. Tidak ada penelusuran langsung: premi trip armada ikut dibagi 40% ke depot, borongan depot 60% ke armada, penyusutan tangki depot 60% ke armada, dan penyusutan truk 40% ke depot. Jumlah kedua porsi harus 1; bila kurang, sisanya tidak masuk beban pokok mana pun (cek biaya bersama tidak nol). Diserap depot 328,5; 335,0; 342,6 juta dan armada 492,8; 502,5; 513,9 juta.
Input: L3.OPS42.PORSI_BERSAMA_DEPOT (mengisi L2.E1.PORSI_BERSAMA), L3.OPS42.PORSI_BERSAMA_ARMADA (mengisi L2.E6.PORSI_BERSAMA). Jangan mengisi L2.E1.PORSI_BERSAMA dan L2.E6.PORSI_BERSAMA.

**K-152 Pos lapis umum yang menjumlah kedua engine.** Sebelum masuk lapis umum, dijumlahkan: beban pokok (K-137); pembelian = nilai pembelian produk (K-26) + nilai pembelian input armada (K-122); upah variabel (K-52); persediaan (K-94); aset operasi lain (K-95); overhead tunai. **Overhead tunai gabungan** = pool depot tunai (pool 4–10 depot, termasuk bagian bertarif) + pool armada tunai (pool 4–9 armada, termasuk bagian bertarif) + beban servis + biaya perbaikan darurat semua kelas. **Uang jalan tidak termasuk**, karena dibayar tunai lewat kasbon (K-124). Beban BBM, ban, dan pelumas armada tidak masuk overhead tunai (lewat pembelian), begitu juga biaya SDM dan penyusutan.

**K-153 Penjualan internal dan eliminasi.** Tidak ada: armada tidak menagih depot, solar armada dibeli dari luar, porsi internal kedua engine kosong. Eliminasi nol di pendapatan, beban pokok, PPN, dan utang usaha.

**K-154 Lingkup dimensi.** Segmen `c` dipakai bersama lapis umum dan kedua engine dengan nama yang sama. Produk, pemasok, dan aktivitas hanya milik depot; kelas armada dan input operasi hanya milik armada. Kedua engine punya daftar pool sendiri; porsi variabel diisi per engine per nama pool.

---

## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Kosong (nol): pengiriman dilakukan armada dan dibebankan di beban pokok (K-137).
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Pendapatan neto segmen (K-14) × persen komisi segmen itu (hanya agen dan pangkalan, 0,2%). Dibayar tunai bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi (20 juta) × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per segmen per bulan, tidak diindeks (hanya pelanggan industri di Januari, 12 juta). Kena PPN masukan dan masuk utang lain-lain; tidak masuk akrual.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Komisi (K-41) + promosi (K-42) + listing (K-43) + biaya SDM kelompok JUAL (K-58) + penyusutan aset bertujuan JUAL (kendaraan pemasaran, 3 juta di Januari dan Februari) + beban kerugian piutang (K-90; boleh negatif). Pengiriman lapis umum dan beban penjualan khusus kedua engine nol.

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi. Di masukan ini tujuh pos berisi (sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, jasa profesional, TI, administrasi bank), tersebar di dua departemen; TI berisi di keduanya. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain.
- Biaya SDM kelompok UMUM.
- Penyusutan aset bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama entitas (20 juta) × porsi entitas (25%) = 5 juta per bulan. Dibayar tunai di bulan yang sama, tidak kena PPN, tidak masuk akrual dan utang. Ini **bukan** biaya bersama antar-engine di K-151.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (operator depot dan awak truk, 48), TIDAK_LANGSUNG (8), STAF_PABRIK (staf depot dan armada, 12), JUAL (10), UMUM (14). Jumlah orang = jumlah dasar + jumlah khusus (kosong). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (diisi untuk LANGSUNG 10% dan TIDAK_LANGSUNG 5%).
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah borongan depot dan premi trip armada.** Hanya untuk kelompok LANGSUNG. Jumlahnya = upah variabel depot + upah variabel armada:
- Upah variabel depot = (jam orang aktivitas berbasis JAM × tarif jam harian + jumlah atas aktivitas berbasis BORONG dari (unit ditangani semua produk di aktivitas itu, K-21 × tarif borongan)) × indeks upah × (1 + skenario upah). Di masukan ini hanya `pengisian dan muat` berbasis BORONG (12 per liter atau kg); dua aktivitas lain BULANAN dan tidak ada yang berbasis JAM, jadi tarif jam harian tidak terpakai. Contoh Januari: 2.300.000 × 12 × 1,05 = 28.980.000.
- Upah variabel armada = jumlah atas kelas dan segmen dari (trip × premi per trip) × indeks upah × (1 + skenario upah); jam orang harian per trip kosong.
Input: L2.E1.BASIS_UPAH, L2.E1.TARIF_BORONG, L1.9.TARIF_JAM_HARIAN, L3.OPS42.PREMI_TRIP (mengisi L2.E6.PREMI_LAYANAN; jangan mengisi L2.E6.PREMI_LAYANAN), L2.E6.JAM_ORANG_LAYANAN (kosong).

**K-53† THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran (nomor bulan 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54† Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus (2). Jadi saldo utang bonus nol di akhir Februari dan berisi akrual Maret saja di akhir Maret.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (di masukan ini batas hanya untuk Kesehatan 12 juta dan JP 10 juta). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah borongan dan premi bulan itu, hanya LANGSUNG) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah borongan dan premi (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG: 40% ke upah layan depot (K-33), 60% ke upah awak armada (K-133);
- TIDAK_LANGSUNG: 40% ke pool 1 depot, 60% ke pool 1 armada;
- STAF_PABRIK: 40% ke pool 2 depot, 60% ke pool 2 armada;
- JUAL ke beban penjualan; UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian (register lapis umum).** Belanja modal dibayar tunai pada bulan diisi (tanpa utang), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo aset dalam penyelesaian aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini sistem otomasi tangki dibelanjakan Februari (150 juta) dan Maret (200 juta) dan siap pakai Maret. Pembelian truk dan tabung lewat K-110 tidak masuk sini (K-128).
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Garis lurus: (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register), dan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (tangki timbun dan pipa depot; pompa, meter, dan filling plant; truk tangki dan truk gas; tabung gas lama; sistem otomasi tangki mulai Maret) dibagi 40% ke pool 3 depot dan 60% ke pool 3 armada (K-151);
- JUAL (kendaraan pemasaran) ke beban penjualan;
- UMUM (peralatan kantor dan sistem) ke beban umum.

Contoh: truk tangki dan truk gas (9.350 − 1.870 juta) ÷ 96 = 77.916.666,67 per bulan; sistem otomasi 350 juta ÷ 60 = 5.833.333,33 di Maret.
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi), disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Tidak dikenai PPN keluaran. Di masukan ini kendaraan pemasaran dilepas Maret: hasil 230 juta, nilai buku akhir Februari 210 juta, laba 20 juta.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** mulai bulan mulai sewa. Di masukan ini lahan pool truk (tujuan **PABRIK**) mulai Februari, 30 juta per bulan, masa 36 bulan, diskonto 10% setahun; nilai kini memakai pembayaran bulan mulai.
- Liabilitas sewa awal = nilai kini 36 pembayaran dengan tarif diskonto ÷ 12, sebagai anuitas di muka (937.484.876). Aset hak guna awal sama besar.
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (Februari nol; Maret 7.562.374). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan nilai awal ÷ masa sewa mulai bulan mulai sewa (26.041.247 per bulan) dan masuk pool 3 kedua engine (K-151).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa ini tidak masuk dasar PPN masukan.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (12 bulan), mulai bulan pembayaran. Saldo pembuka diamortisasi garis lurus mulai Januari sebesar saldo pembuka ÷ **sisa masa saldo awal** (bila kosong, ÷ masa manfaat), dan berhenti saat habis. Di masukan ini saldo pembuka 6 juta bersisa 2 bulan: 3 juta di Januari dan Februari, nol di Maret; pembayaran Januari 24 juta menambah 2 juta per bulan. Jadi amortisasi 5, 5, 2 juta. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.
Saldo awal: L1.12.PREPAID_SALDO.

**K-66† Akrual beban.** Akrual = (beban umum tunai K-45 + overhead tunai gabungan kedua engine K-152) bulan itu × hari akrual (5) ÷ hari kalender. Uang jalan (K-124), promosi, listing, komisi, pembelian produk dan input armada tidak masuk dasar akrual. Akrual tanpa PPN. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan. Saldo pembuka akrual dan utang lain-lain dipakai **apa adanya** dari masukan dan tidak dihitung ulang tanpa uang jalan, jadi kas Januari sebelum revolver bisa memuat penyesuaian sekali; di masukan ini penyesuaian itu tampak di arus kas operasi dan saldo revolver, karena kas akhir selalu tepat di kas minimum.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver. Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sisa plafon (plafon − saldo akhir bulan lalu). Bila di atas kas minimum, kelebihannya melunasi revolver, paling banyak sebesar saldo akhir bulan lalu. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu). Di masukan ini kas akhir tepat 3 M setiap bulan; revolver dilunasi 3,27 M di Januari dan 0,03 M di Februari, dan ditarik 5,88 M di Maret (saldo 5,73; 5,70; 11,57 M; plafon 20 M). Pembiayaan stok (K-28d) bukan fasilitas di sini.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72† Ekuitas.** Setoran modal (kosong) menambah modal disetor dan kas. Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan); di masukan ini 1,5 M di Maret. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per segmen (K-14) × porsi kena PPN segmen itu (1 untuk keduanya). PPN keluaran = dasar × tarif PPN.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian + dasar pembelian non-bahan + belanja modal register (K-61) + pembelian unit armada baru (K-128).
- Pembelian = nilai pembelian produk depot (bruto sebelum rabat dan klaim, K-26) + nilai pembelian solar, ban, dan pelumas (K-122).
- Dasar pembelian non-bahan = beban umum tunai (K-45) + overhead tunai gabungan kedua engine (K-152: termasuk servis dan perbaikan darurat, **tanpa** uang jalan) + promosi + listing. **Tidak** memuat pembelian unit armada baru dan belanja modal.

PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (90%, satu porsi untuk semua jenis pembelian).
Tidak masuk dasar: uang jalan (K-124), gaji, upah, premi, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi biaya bersama entitas, uang muka, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldo PPN positif di ketiga bulan.

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (nol). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (Januari: seluruhnya). Beban bulanan bisa negatif: di Februari −550.721, karena bulan itu rugi sebelum pajak.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (180 juta per bulan) dan pelunasan PPh 29 (140 juta di Maret) dibayar tunai sesuai input. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini positif di Januari (53,2 juta) dan negatif di Februari (−127,4 juta) dan Maret (−327,7 juta). Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per segmen = pendapatan neto segmen bulan itu (K-14) × (1 + porsi kena PPN × tarif PPN) × hari piutang ÷ hari kalender (pelanggan industri 30 hari, agen dan pangkalan 7 hari). Cadangan kerugian = saldo piutang × persen cadangan (0,5% dan 0,2%). Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (beban penjualan; negatif di Januari dan Februari). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha.** Saldo = pembelian kedua engine bulan itu (K-81: produk depot + input armada) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan (7) ÷ hari kalender. Rabat, klaim, dan uang muka tebusan tidak mengurangi dasar ini.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81, **tanpa** uang jalan) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain (30) ÷ hari kalender. Belanja modal, pembelian unit armada baru, dan uang jalan tidak menimbulkan utang. Saldo pembuka utang lain-lain dipakai apa adanya dari masukan (K-66).
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pelanggan (hanya agen dan pangkalan) dan uang muka pemasok lapis umum diisi sebagai saldo akhir bulan; perubahannya arus kas operasi. Uang muka pelanggan tidak dikenai PPN. Uang muka tebusan ada di K-28c. Deposit tabung pelanggan tidak dimodelkan pada bulan BP.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Jumlah saldo persediaan produk depot (K-28, tanpa penyisihan) + jumlah saldo persediaan solar, ban, dan pelumas armada (K-123).

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain kedua engine (piutang klaim pemasok + uang muka tebusan, K-28c; kasbon, K-124; piutang klaim asuransi, K-127) + uang muka pemasok lapis umum + biaya dibayar di muka. Piutang talangan nol. Saldo PPN dan PPh lebih bayar **tidak** masuk sini (tetap bertanda di K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo bertanda, K-84) + saldo PPN (saldo bertanda, K-82) + provisi + pembiayaan stok depot (K-28d).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-137: depot + armada)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain (6 juta di Februari) − beban provisi (K-67) + klaim asuransi yang pulih (K-127)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman (berjangka dan revolver) + bunga sewa + bunga pembiayaan stok (K-28d) − pendapatan bunga
- = Laba sebelum pajak
- − Pajak (beban pajak kini + beban pajak tangguhan)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset register + penyusutan aset hak guna + penyusutan unit armada baru (K-128). EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset register + aset dalam penyelesaian + aset hak guna + nilai buku unit armada baru (K-128) + saldo pajak tangguhan neto (bertanda, K-85).
- Jumlah liabilitas = liabilitas modal kerja (K-96, termasuk pembiayaan stok) + pinjaman (berjangka dan revolver) + liabilitas sewa.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset register
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja (pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba)

  Karena itu bunga, pajak, PPN atas belanja modal dan unit baru, uang muka tebusan, piutang klaim, dan perubahan pembiayaan stok berada di operasi.
- **Investasi** = hasil pelepasan aset register − belanja modal register − pembelian unit armada baru (keduanya tanpa PPN).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (− pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan. **Kas akhir** = kas awal + arus kas bersih.

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81.
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.
- OCI pengukuran kembali = − pengukuran kembali imbalan kerja; OCI lindung nilai nol.

---

## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Label registry E1 memakai kata gudang ("gudang" = depot, "prinsipal" = pemasok, "unit" = liter atau kg, "jam alat" = jam pompa). Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS42.PEMENUHAN_ALOKASI | Tingkat pemenuhan (K-10) = min(1; alokasi ÷ jumlah volume dibutuhkan semua segmen produk itu), sama untuk kedua segmen, juga di sel tanpa volume; **tidak** memuat skenario volume. |
| L2.E1.VOL_JUAL_BP | Volume jual per produk × segmen (K-10) = dibutuhkan × pemenuhan × (1 + skenario volume), yaitu yang diterima pelanggan; **tidak** termasuk susut angkut. |
| L2.E1.PDPT_NETO | Pendapatan kotor − potongan per produk × segmen (K-14), tanpa PPN; **tidak** dikurangi komisi, insentif, dan biaya angkut. |
| L2.E1.UNIT_SUSUT | Unit susut per produk (K-24) = (susut tangki + susut angkut) × unit terjual; **tidak** termasuk susut terima. |
| L2.E1.STOK_TARGET | Target stok akhir per produk (K-25), dari unit terjual bulan **berikut**; Maret memakai penjualan Maret. |
| L2.E1.BELI_UNIT | Unit ditebus per produk (K-25) = kebutuhan unit layak ÷ (1 − susut terima); **termasuk** unit yang diklaim saat terima. |
| L2.E1.BELI_RP | Nilai pembelian per produk (K-26) = unit ditebus × harga beli; **tidak** dikurangi rabat, klaim, dan kompensasi, tanpa PPN. |
| L2.E1.RABAT_BELI_RP | Rabat pembelian per produk (K-27) = nilai pembelian × jumlah (porsi pemasok × persen rabat); **tidak** termasuk insentif dan **tidak** dikurangi klaim ditolak. |
| L2.E1.HPP_UNIT | Biaya rata-rata per unit (K-28), sesudah rabat, klaim saat terima, dan kompensasi; **tidak** termasuk biaya depot dan biaya angkut. |
| L2.E1.HPP_BARANG | Beban pokok barang terjual per produk (K-28) = unit terjual × biaya rata-rata; **tidak** termasuk beban susut, insentif, dan biaya layan. |
| L2.E1.SALDO_DAGANG | Saldo persediaan Rp akhir per produk (K-28); **tidak** termasuk persediaan solar, ban, dan pelumas armada. |
| L2.E1.KLAIM_TERHITUNG | Klaim, insentif, kompensasi, dan rabat per pemasok (K-28c), **sebelum** klaim ditolak. |
| L2.E1.PIUTANG_PRINSIPAL | Saldo piutang klaim per pemasok (K-28c) = (klaim terhitung − klaim ditolak) × hari tagih ÷ hari kalender; **tidak** termasuk uang muka tebusan. |
| L2.E1.BUNGA_PEMBIAYAAN | Bunga pembiayaan stok (K-28d) dari saldo **akhir bulan lalu**; **tidak** termasuk bunga revolver dan kredit investasi. |
| L2.E1.UNIT_AKTIVITAS | Unit ditangani per produk × aktivitas (K-21); arus masuk memakai unit **ditebus**, bukan unit layak; liter dan kg tidak dikonversi. |
| L2.E1.UTILISASI | Utilisasi per aktivitas depot (K-22) = yang terbesar dari tiga rasio; **tidak** dibatasi 1 dan **tidak** memuat utilisasi ruang tangki. |
| L2.E1.UTIL_RUANG | Utilisasi ruang tangki (K-23), dari stok **akhir** × ruang per unit; **tidak** dari stok rata-rata. |
| L2.E1.FAKTOR_SERAP | Faktor serap depot (K-31) = min(1; utilisasi acuan ÷ 0,80); **tidak** terkait faktor serap armada. |
| L2.E1.UPAH_VARIABEL | Upah borongan depot (K-52) sesudah indeks upah, seluruhnya sebelum dibagi porsi 40/60; **tidak** termasuk premi trip armada, gaji bulanan, dan biaya shift (tidak ada). |
| L2.E1.OVH_PRODUK | Biaya gudang per produk (K-32) = alokasi sepuluh pool + bagian bertarif; **tidak** termasuk beban kapasitas menganggur dan upah layan. |
| L2.E1.BIAYA_LAYAN | Biaya gudang dan layan per produk (K-34) = upah layan langsung (40% SDM LANGSUNG) + biaya gudang; **tidak** termasuk beban kapasitas menganggur dan biaya armada. |
| L2.E1.IDLE | Beban kapasitas menganggur depot (K-31); **tidak** termasuk bagian armada. |
| L3.OPS42.TRIP_BBM | Trip truk tangki per segmen (K-150) = volume BBM industri **sebelum** skenario volume ÷ (1 − susut angkut) ÷ muatan efektif; pecahan; trip dasar, **tidak** memuat skenario volume (faktornya masuk di K-112). |
| L3.OPS42.TRIP_GAS | Trip truk dan skid gas per segmen (K-150), LPG tabung **dan** gas curah, **sebelum** skenario volume; pecahan; trip dasar, **tidak** memuat skenario volume (faktornya masuk di K-112). |
| L2.E6.UNIT_HARI_SIAP | Unit-hari siap per kelas (K-111), dari armada **akhir bulan lalu**; unit yang masuk bulan itu **tidak** ikut; tabung nol. |
| L2.E6.JARAK_TOTAL | Jarak total per kelas (K-120), **termasuk** km tanpa muatan. |
| L2.E6.PAKAI | Pemakaian rencana per kelas × input (K-121) dalam liter atau satuan, **termasuk** selisih pemakaian; **tidak** termasuk tambahan stok. |
| L2.E6.BELI_UNIT | Pembelian per input (K-122) dalam satuan = pemakaian + target stok − stok lalu; **tidak** termasuk produk depot. |
| L2.E6.SALDO_BAHAN | Saldo persediaan per input akhir bulan dalam rupiah (K-123); **tidak** termasuk stok depot. |
| L2.E6.BEBAN_BBM | Beban solar per kelas (K-123) = pemakaian × harga rata-rata; **tidak** termasuk ban dan pelumas. |
| L2.E6.BEBAN_SERVIS | Servis per kelas (K-126) = (km total × tarif + unit tersedia × tarif bulanan) × indeks inflasi; **tidak** termasuk ban, pelumas, dan perbaikan darurat. |
| L2.E6.BEBAN_UJ | Uang jalan per kelas (K-124) sesudah indeks inflasi; **tidak** termasuk premi trip (upah) dan solar; dibayar tunai lewat kasbon, jadi tidak berakrual, berutang, atau berPPN masukan. |
| L2.E6.UPAH_VARIABEL | Premi trip armada (K-52) sesudah indeks upah, seluruhnya sebelum dibagi porsi 40/60; **tidak** termasuk upah borongan depot dan gaji bulanan. |
| L2.E6.UTIL_ARMADA | Utilisasi armada (K-131) = unit-hari terpakai ÷ unit-hari siap, truk tangki dan truk gas digabung; tabung **tidak** memengaruhi. |
| L2.E6.UPAH_ARMADA | Upah awak per kelas (K-133) = 60% SDM LANGSUNG menurut kebutuhan awak; **tidak** termasuk bagian depot. |
| L2.E6.OVH_ARMADA | Overhead per kelas (K-132) = alokasi sembilan pool + bagian bertarif; **tidak** termasuk beban kapasitas menganggur dan penyusutan unit baru; tabung nol. |
| L2.E6.HPP | Beban pokok per kelas (K-137), **termasuk** perbaikan darurat bruto dan penyusutan unit baru; **tidak** termasuk beban kapasitas menganggur dan klaim asuransi. |
| L2.E6.IDLE | Beban kapasitas menganggur armada (K-131); **tidak** termasuk bagian depot. |
| L2.E6.ASET_UNIT_SALDO | Nilai buku akhir unit baru per kelas (K-128); **tidak** termasuk truk dan tabung lama di register dan **tidak** berkurang oleh tabung keluar. |
| L2.IF.OVH_TUNAI | Overhead tunai gabungan (K-152) = pool tunai kedua engine + servis + perbaikan darurat; **tidak** termasuk uang jalan, beban umum, promosi, SDM, penyusutan, solar, ban, dan pelumas. |

### O.2 Isi akun TB

Saldo TB akun laba rugi = jumlah arus Januari sampai bulan itu (tidak ada saldo pembuka laba rugi). Tanda mengikuti `KONTRAK.md`: debit positif, kredit negatif; pendapatan bersaldo kredit, kecuali akun potongan (debit). Tidak ada eliminasi (K-153), jadi angka sebelum dan sesudah eliminasi sama. TB tidak seimbang menurut fungsi: biaya SDM, penyusutan, dan pool kedua engine dicatat menurut sifat, dan bagian tetap yang tidak terserap dicatat **sekali lagi** di `IDLE`. Biaya layan per produk, upah awak, dan overhead per kelas tidak punya akun sendiri. Akun `HPP` hanya memuat beban pokok barang terjual depot, bukan beban pokok penjualan di laporan.

Kontrol TB: jumlah semua akun neraca = 0, dan jumlah akun laba rugi **tanpa `IDLE`** = − laba bersih kumulatif sejak Januari. `IDLE` satu-satunya akun yang mencatat ulang biaya tanpa akun lawan.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJ_DAGANG | E1 | pendapatan kotor (K-10), kredit |
| POTONGAN | E1 (E6 nol) | potongan (K-11), debit |
| HPP | E1 | beban pokok barang terjual semua produk (K-28); **tidak** memuat beban pokok armada |
| SUSUT_SELISIH | E1 | beban susut tangki dan angkut (K-28) |
| IDLE | E1 + E6 | beban kapasitas menganggur kedua engine (K-31, K-131) |
| BEBAN_KLAIM_TOLAK | E1 | klaim ditolak semua pemasok (K-28c) |
| PENGURANG_PRINSIPAL | E1 | insentif pemasok (K-28b), **kredit** |
| BEBAN_BUNGA_STOK | E1 | bunga pembiayaan stok (K-28d) |
| GDG_LISTRIK, GDG_AIR, GDG_PEML_ALAT | E1 | pool 4, 5, 6 depot: bagian dasar + bagian bertarif |
| GDG_PEML_BANG, GDG_KEAMANAN, GDG_MUTU, GDG_ASURANSI | E1 | pool 7 (tangki), 8 (keamanan), 9 (tera dan dipping), 10 (asuransi) depot |
| ARM_BBM, ARM_BAHAN_AWAT | E6 | beban solar; beban ban dan pelumas (K-123) |
| ARM_UJ, ARM_SERVIS, ARM_DARURAT | E6 | K-124, K-126, K-127 (bruto) |
| ARM_PENY_UNIT | E6 | penyusutan unit armada baru (K-128) |
| ARM_PDPT_KLAIM | E6 | klaim asuransi yang pulih (K-127), kredit |
| OVH_ARM_ASURANSI, OVH_ARM_IZIN, OVH_ARM_TELEMATIKA, OVH_ARM_RT | E6 | pool 4, 5, 7, 9 armada |
| OVH_ARM_BENGKEL, OVH_ARM_UTILITAS | E6 | pool 6 dan 8 armada: bagian dasar + bagian bertarif |
| UPAH_HARIAN | lapis umum, isi dari E1 + E6 | upah borongan depot + premi trip armada, sebelum dibagi 40/60 (K-52) |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55); GAJI_POKOK memuat tunjangan dan lembur |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64); **tidak** termasuk unit armada baru |
| KOMISI, PROMOSI, LISTING, CKPN_BEBAN | lapis umum | K-41, K-42, K-43, K-90 |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PROFESIONAL, GA_TI, GA_BANK | lapis umum | pos beban umum tunai, kedua departemen (K-45); pos GA_ lain nol |
| IMBALAN, AMORT_PREPAID, JASA_MANAJEMEN | lapis umum | K-57, K-65, alokasi biaya bersama entitas (K-45) |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | bunga kredit investasi dan revolver (K-70, K-71); K-64; K-100 (kredit) |
| LABA_JUAL_ASET, LAIN_LAIN, PROVISI_BEBAN | lapis umum | laba pelepasan register (kredit, K-63); input lain-lain (kredit); beban provisi (debit, K-67) |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 |
| KLAIM, RETUR, PROMO_RAFAKSI, PDPT_JASA, HPP_JASA, RUSAK_RETUR, AFKIR, BEBAN_NRV, VARIANS, VARIANS_GUDANG, JUAL_KHUSUS, KIRIM, KIRIM_BBM, KIRIM_PERAWATAN, KIRIM_TOL, KIRIM_JASA, BIAYA_SALURAN, BEBAN_GARANSI, ARM_PDPT_DASAR, ARM_PDPT_TAMBAHAN, ARM_PDPT_LEWAT, ARM_RUTE, ARM_TANGANI, ARM_SEWA_VENDOR, ARM_AMORT_DOCKING, ARM_INPUT_LAIN, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | — | nol di masukan ini |

Akun neraca: saldo akhir pos yang bersangkutan (aset debit, liabilitas dan ekuitas kredit). Catatan khusus:
- `PERS_DAGANG` = persediaan produk depot; `ARM_PERS_OPS` = solar, ban, dan pelumas; `PIUTANG_PRINSIPAL` = piutang klaim pemasok; `UM_PRINSIPAL` = uang muka tebusan; `UTANG_PEMBIAYAAN` = pembiayaan stok; `ARM_UM_OPS` = kasbon; `ARM_PIUTANG_KLAIM` = piutang klaim asuransi (K-127: klaim bulan itu ditambah sisa klaim bulan lalu yang belum cair); `ARM_ASET_UNIT` = nilai buku unit armada baru (neto, tanpa akun akumulasi).
- `UM_BELI` = uang muka pemasok lapis umum; `UM_JUAL` = uang muka pelanggan; `UTANG_BANK` = kredit investasi + revolver; `ASET_TETAP` dan `AKUM` = register lapis umum saja.
- `UTANG_PPN` = −(saldo PPN bertanda + PPN masukan kumulatif sejak Januari), dan `PPN_MASUK` = PPN masukan kumulatif (debit). `UTANG_PPH` = −(utang PPh bertanda + PPh 25 kumulatif), dan `PPH25` = PPh 25 kumulatif (debit).
- `ASET_PAJAK_TANGGUHAN` = saldo bertanda. `AKUM_OCI` = −akumulasi penghasilan komprehensif lain. `SALDO_LABA` = −saldo laba akhir (sudah memuat laba berjalan).
- `PENYISIHAN_PERS`, `ARM_DOCKING`, `K5_JAMINAN`, `PIUTANG_TALANGAN`, `UTANG_PPH_FINAL`, `DERIVATIF`, `KAS_DIBATASI_LAIN`, `ELIMINASI`, `MAP` nol.

### O.3 Pos memo yang tidak memengaruhi laporan

- **Tabung di tangan pelanggan** = saldo akhir bulan lalu + jumlah tabung keluar semua segmen − jumlah tabung kembali semua segmen (2.660; 2.600; 2.730). Putaran tabung = jumlah tabung kembali ÷ tabung beredar akhir bulan (K-110). Keduanya terpisah dari unit keluar K-110 dan tidak masuk laporan.
Input: L3.OPS42.TABUNG_KELUAR, L3.OPS42.TABUNG_KEMBALI.
Saldo awal: L3.OPS42.TABUNG_DI_PELANGGAN.
- Depot: pendapatan hilang karena alokasi, titik pesan, hari stok, PO terbuka, margin dan kontribusi per unit, bagian variabel beban pokok, semua cek.
- Armada: porsi unit kelolaan dilepas serta harga perolehan pembelian yang dilepas, yang masih dimiliki, dan yang disusutkan (langkah antara K-128 dan K-128a), kapasitas layanan, hari menganggur, hari tutup, beban pokok dan margin per trip dan per unit-hari, bagian variabel beban pokok, semua cek, termasuk cek hari klaim (nol selama hari klaim tidak melebihi hari kalender bulan itu ditambah bulan lalu; nol di ketiga bulan, K-127).
- Lapis khusus: spread, margin per unit setelah angkut (biaya angkut per unit = beban pokok semua kelas armada, tanpa kapasitas menganggur, ÷ unit terjual semua produk, satu angka untuk semua produk), hari penyesuaian harga, susut per unit, volume per trip terhadap kapasitas, hari piutang, penjumlah ulang pendapatan, beban pokok pembelian, nilai susut, persediaan, piutang klaim, aset tabung dan truk (nilai buku **seluruh** register lapis umum, termasuk aset kantor, tetapi tanpa unit baru K-128), modal tertanam, cek volume antar-engine.

Pembanding aktual kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Input (kosong pada bulan BP): L3.OPS42.TABUNG_GUDANG, L3.OPS42.TABUNG_BENGKEL, L3.OPS42.DEPOSIT_TABUNG_GL, L3.OPS42.STOK_DIPPING, L3.OPS42.LITER_DO. Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**P-a Dimensi, anggota, dan atribut yang dipakai `masukan/anggota.csv`.**
- Segmen `c` (lapis umum, E1, dan E6, nama sama): `pelanggan industri`, `agen dan pangkalan`.
- E1, produk `p`: `BBM industri` (liter), `LPG tabung` (kg), `gas curah` (kg). Pemasok `r`: `pemasok utama`, `pemasok pendukung`.
- E1, aktivitas `s`: `bongkar dan terima` dan `timbun dan dipping` (atribut basis upah `BULANAN`), `pengisian dan muat` (`BORONG`).
- E1, lini jasa `v`: `jasa pendukung` (tanpa isian). Huruf `v` di E1 **bukan** kelas armada.
- E1, pool `g`, sepuluh dan **berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf depot`, `penyusutan depot`, `listrik`, `air dan utilitas`, `pemeliharaan pompa`, `pemeliharaan tangki`, `keamanan depot`, `tera dan dipping`, `asuransi stok dan depot`. Urutan menentukan isi pool; porsi variabel diisi per nama.
- E6, kelas armada `v`: `truk tangki BBM` (membawa BBM industri), `truk dan skid gas` (membawa LPG tabung dan gas curah), `tabung beredar` (tabung 50 kg; tanpa trip, awak, dan unit-hari siap).
- E6, input `m`: `solar` (kelompok `BBM`), `ban` dan `pelumas` (kelompok `PERAWATAN`).
- E6, pool `g`, sembilan dan **berurutan** seperti tabel K-129: `sdm tidak langsung`, `staf armada`, `penyusutan armada`, `asuransi armada`, `izin dan uji berkala`, `pemeliharaan pool`, `telematika`, `utilitas pool`, `rumah tangga pool`.
- Lapis umum: kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`; tujuan `u`: `PABRIK`, `JUAL`, `UMUM`; departemen `d`: `keuangan`, `SDM dan umum`; fasilitas `f`: `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER); sewa `l`: `lahan pool truk` (PABRIK); aset `a` beratribut tujuan: `tangki timbun dan pipa depot`, `pompa, meter, dan filling plant`, `truk tangki dan truk gas`, `tabung gas lama`, `sistem otomasi tangki` (PABRIK), `kendaraan pemasaran` (JUAL), `peralatan kantor dan sistem` (UMUM).

Baris daftar anggota (tidak diisi angka): L2.E1.AKTIVITAS, L2.E1.PRODUK, L2.E1.KANAL, L2.E1.PRINSIPAL, L2.E1.LAYANAN, L2.E1.POOL, L2.E6.ARMADA, L2.E6.KANAL, L2.E6.BAHAN_OPS, L2.E6.POOL, L3.OPS42.PRODUK, L3.OPS42.KANAL, L3.OPS42.PRINSIPAL, L3.OPS42.ARMADA, L3.OPS42.KANAL_E6, L3.OPS42.BAHAN_OPS.

**P-b Pembagi yang bisa nol pada masukan ini dan perlakuannya.**
- Tabung beredar: trip per hari, kapasitas isi, isi per trip, unit-hari siap, dan jarak semuanya nol. Hasil bagi yang memakainya (unit-hari terpakai, utilisasi kelas, volume per trip terhadap kapasitas, angka per trip dan per unit-hari) bernilai nol.
- Unit kelolaan akhir bulan lalu nol: truk gas di ketiga bulan, truk tangki dan tabung di Januari dan Februari; porsi unit dilepas dan nilai buku per unit (K-128a) = 0.
- Armada tanpa pendapatan: rasio terhadap pendapatan armada nol.
- Gas curah × agen dan pangkalan: volume nol; pemenuhan tetap dihitung per produk (= 1).
- Tidak nol di masukan ini, sehingga perlakuan pembagi nol tidak terpakai: volume dibutuhkan per produk, stok pembuka per produk, 1 − susut angkut, 1 − susut terima, muatan efektif kedua kelas truk di kedua segmen, 1 − porsi km kosong, semua jumlah basis pool kedua engine, utilisasi normal kedua engine, kapasitas tangki, jam tersedia dan jam orang tersedia tiap aktivitas, jumlah kebutuhan awak.
- Lapis umum: masa manfaat dan sisa masa biaya dibayar di muka, masa sewa, diskonto, umur aset, dan hari kalender tidak nol.
