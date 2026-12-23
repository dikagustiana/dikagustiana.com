# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-42 (distributor BBM industri dan gas dengan depot, armada truk, dan tabung sendiri)

Paket: lapis 1 umum, engine E1 (perdagangan: tebus, timbun, isi, jual) untuk **depot**, engine E6 (armada dan trip) untuk **armada**, lapis khusus OPS-42 (alokasi pemasok, uang muka tebusan, susut terima, tangki, dan angkut, volume depot menjadi trip truk, porsi biaya bersama, register tabung).
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Kebijakan lapis umum yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E ditulis per engine: K-10 sampai K-37 untuk depot (E1), K-110 sampai K-137 untuk armada (E6), dan K-150 sampai K-154 untuk aliran antar-engine. Angka yang diberi kata "di masukan ini" atau "contoh" hanya penanda untuk memeriksa hitungan; sumber angka tetap `masukan/`.

Istilah: **produk** `p` = BBM industri (liter), LPG tabung (kg), gas curah (kg); **segmen** `c` = pelanggan industri, agen dan pangkalan ("kanal" di lapis umum, sama untuk kedua engine); **pemasok** `r` ("prinsipal" di label registry); **kelas armada** `v` = truk tangki BBM, truk dan skid gas, tabung beredar; satuan layanan armada adalah **trip**, satuan aktivitasnya **km**; **input operasi** `m` = solar, ban, pelumas.

Urutan hitung yang aman: B.1 (penjualan depot), D.1 (pembelian dan persediaan depot), C.1 (kapasitas depot), E.3 K-150 (volume menjadi trip), B.2 dan C.2 (armada, jarak, input), D.2 (unit baru), H (SDM, butuh upah borongan depot dan premi armada), I dan J (aset, sewa), E.1 dan E.2 (pool dan beban pokok), lalu F, G, dan K sampai N.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan produk adalah liter untuk BBM industri dan kg untuk LPG tabung dan gas curah; di hitungan yang menjumlah lintas produk (unit ditangani depot, unit terjual sebagai basis pool) liter dan kg **dijumlah apa adanya**, tanpa konversi. Trip, km, unit-hari, dan satuan input boleh pecahan. Tidak ada pembulatan di langkah mana pun; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga beli, harga input, harga unit armada, dan tarif adalah harga **tanpa PPN**.

[[K-02]]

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
