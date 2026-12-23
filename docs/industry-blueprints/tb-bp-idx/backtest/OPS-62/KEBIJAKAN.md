# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-62 (pengelolaan limbah terpadu: fasilitas olah dan armada angkut)

Paket: lapis 1 umum, dua engine, dan lapis khusus OPS-62:
- engine **E5, fasilitas olah**: dua jalur olah berkapasitas ton per hari, tiga kanal penerimaan, retainer dan surcharge sebagai layanan, uang muka, uang jaminan, pungutan titipan, dan provisi penutupan lahan urug. **Seluruh** pendapatan paket ada di engine ini;
- engine **E6, armada angkut**: dua kelas truk yang mengangkut limbah ke fasilitas. Armada **tidak punya pendapatan**; ia hanya menambah beban pokok;
- lapis khusus: ton setelah penolakan, uang muka, trip dari ton ditagih, volume sel terpakai, dan penyisihan penutupan.

Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `masukan/`, dan BP-SKEMA §1–§3. Masukan sudah ada dan tidak boleh diubah.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Tanda † di nomor berarti isi kebijakan lapis umum **disesuaikan** untuk paket ini; jangan menyalin hitungan paket lain untuk yang bertanda itu. Angka yang diberi kata "di masukan ini" atau "contoh" hanya penanda untuk memeriksa hitungan; sumber angka tetap `masukan/`. Tiga angka berurutan selalu berarti Januari; Februari; Maret.

Penomoran bagian B sampai E: K-10 sampai K-38 untuk E5 (subbagian .1), K-110 sampai K-137 untuk E6 (subbagian .2), K-150 sampai K-156 untuk aliran antar-engine (E.3).

Istilah: **jalur** = dimensi `t` milik E5; "jalur timbun" = `jalur penimbunan dan insinerasi`, "jalur sortir" = `jalur sortir dan daur ulang`. **Kanal** = dimensi `c`, dipakai bersama; "umum" = `jasa limbah umum`, "berbahaya" = `jasa limbah industri berbahaya`, "material" = `material pulihan dan energi`. **Truk** = dimensi `v` milik E6; "truk umum" = `truk angkut limbah umum`, "truk khusus" = `truk khusus limbah berbahaya`. **Ton terolah** = ton yang benar-benar diolah setelah batas kapasitas (K-21); **ton ditagih** = ton terolah setelah minimum tagih (K-22). Keduanya berbeda di Februari dan dipakai di tempat yang berbeda; perhatikan kata yang dipakai. Satuan E6 adalah **trip** dan km.

Urutan hitung yang aman: C.1 (kapasitas, ton terolah, ton ditagih), B.1 (pendapatan, uang muka, provisi), K-150 (trip), C.2 (armada dan km), D (bahan, energi, input armada, beban langsung, docking, unit kelolaan), H (SDM, butuh upah harian kedua engine), I dan J (aset, sewa), E.1 dan E.2 (pool dan beban pokok), lalu F, G, dan K sampai N.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Ton, trip, unit-hari, km, jam, liter, dan m³ boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif, harga bahan, dan harga input adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03† Nilai bulan berikut di bulan terakhir.** Target stok bahan olah (K-26) dan target stok input armada (K-118) memakai pemakaian bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04† Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Empat input dibedakan antara kosong dan nol: siklus provisi (K-19c), sisa umur saldo pembuka docking (K-123), sisa umur saldo pembuka unit kelolaan (K-124), dan sisa masa saldo awal biaya dibayar di muka (K-65). Isian berperiode `*` berlaku untuk semua bulan; isian per bulan hanya untuk bulan itu. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun.

**K-05† Kalender.** Hari kalender per bulan diambil dari `periode.csv` (31, 28, 31). Hari kerja = hari kalender − hari libur (di masukan ini 25, 23, 26). Kapasitas fasilitas (K-20) memakai hari **kalender**; hari siap truk (K-111) memakai hari **kerja**.
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06† Status bulan.** Semua bulan berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians biaya kedua engine dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Di masukan ini indeks inflasi 1,004; 1,007012; 1,01204706 dan indeks upah 1; 1,04; 1,04.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42); di E5 energi langsung (K-28), pool tunai dasar dan ketiga tarif pool (K-29, K-29a); di E6 pool tunai dasar, kedua tarif pool, dan premi asuransi truk (K-129, K-129a), uang jalan dan retribusi (K-120), servis per km dan servis bulanan (K-121).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan premi lembur per trip (K-52).
- Tidak diindeks (nilai nominal bulan itu): tarif per ton, tarif retainer dan surcharge, harga bahan olah, harga BBM serta ban dan pelumas, tarif angkutan pihak ketiga (K-120), perbaikan darurat, docking, harga unit baru, estimasi penutupan, pekerjaan penutupan, sanksi, beban penjualan khusus engine, sewa, angsuran, dan pos lain yang diisi per bulan.

Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Semua input skenario kosong di masukan ini (faktor 1). Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: ton diminta (K-21), lalu **sekali lagi** ke trip (K-110), karena trip sudah dibentuk dari ton setelah skenario;
- SKEN_HARGA: tarif per ton (K-10) dan tarif retainer dan surcharge (K-15);
- SKEN_BAHAN: harga bahan olah (K-26) dan bagian harga input armada yang tidak mengikuti energi (K-118);
- SKEN_ENERGI: energi langsung (K-28), pool listrik E5, pool utilitas E6 (bagian dasar dan bertarif), dan bagian harga input armada yang mengikuti energi;
- SKEN_UPAH: dasar upah bulanan, tarif jam harian, dan premi lembur per trip.

Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Kurs, harga dalam USD, dan semua porsi valas kosong. Tidak ada laba rugi selisih kurs.
Input (kosong): L1.1.KURS, L2.E5.HARGA_USD, L2.E6.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Pendapatan, uang muka, titipan, dan provisi

### B.1 Engine fasilitas olah (E5)

**K-10 Pendapatan kotor tonase.** Per jalur × kanal = **ton ditagih** (K-22) × tarif per ton × (1 + skenario harga). Pendapatan diakui pada bulan ton itu ditagih, bukan saat kas diterima. Contoh jalur timbun, umum: 7.524 × 280.000 = 2.106.720.000; 6.500 × 280.000 = 1.820.000.000; 8.118 × 280.000 = 2.273.040.000.
Input: L3.OPS62.TARIF_TON (mengisi L2.E5.TARIF; jangan mengisi L2.E5.TARIF).

**K-11 Potongan.** Potongan = pendapatan kotor tonase × persen pengurangan tarif limbah khusus. Di masukan ini hanya jalur timbun, berbahaya (5%). Retainer dan surcharge tidak dipotong.
Input: L3.OPS62.POTONGAN_KHUSUS_PCT (mengisi L2.E5.DISKON_PCT; jangan mengisi L2.E5.DISKON_PCT).

**K-12 Tagihan yang disengketakan (klaim pelanggan).** Klaim = (pendapatan kotor tonase − potongan) × persen tagihan disengketakan, per jalur × kanal. Dasarnya **setelah** potongan. Di masukan ini jalur timbun saja: umum 0,5%, berbahaya 1%. Mengurangi pendapatan.
Input: L3.OPS62.SENGKETA_PCT (mengisi L2.E5.KLAIM_PCT; jangan mengisi L2.E5.KLAIM_PCT).

**K-13 Beban penjualan khusus.** Nominal per kanal per bulan, tidak diindeks (di masukan ini hanya material: 15, 12, 16 juta). Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tidak masuk akrual (K-66). Terpisah dari komisi lapis umum (K-41).
Input: L2.E5.BEBAN_JUAL_LAIN.

**K-14 Pendapatan neto tonase.** Per jalur × kanal = pendapatan kotor − potongan − klaim.

**K-15 Retainer dan surcharge (layanan).** Dua komponen tagihan. Pendapatan per komponen × kanal = volume komponen (K-23) × tarif komponen untuk kanal itu × (1 + skenario harga). Tanpa potongan, klaim, dan indeks. Retainer 15 juta per kontrak-bulan untuk umum dan berbahaya; surcharge 100.000 per satuan hanya untuk berbahaya. Sel lain bertarif kosong, jadi pendapatannya nol walaupun volumenya ada. Contoh retainer umum Januari: 15,402 × 15.000.000 = 231.030.000.
Input: L3.OPS62.TARIF_KOMPONEN (mengisi L2.E5.TARIF_LAYANAN; jangan mengisi L2.E5.TARIF_LAYANAN).

**K-16 Pendapatan neto per kanal dan pendapatan total.** Pendapatan neto kanal = jumlah pendapatan neto tonase kedua jalur (K-14) + jumlah pendapatan kedua komponen layanan (K-15). Angka inilah dasar komisi (K-41). Dasar piutang dan dasar PPN berangkat dari angka ini dan disesuaikan dengan uang muka (K-18). Di masukan ini:

| Kanal | Januari | Februari | Maret |
|---|---|---|---|
| umum | 3.013.216.400 | 2.558.765.000 | 3.272.184.800 |
| berbahaya | 3.188.778.000 | 2.338.437.200 | 3.613.948.400 |
| material | 1.080.000.000 | 960.000.000 | 1.200.000.000 |

Pendapatan bersih di laporan = jumlah ketiga kanal. Tidak ada produk sampingan. Material pulihan dianggap terjual di bulan dipilah; tidak ada persediaan material pulihan.

**K-17 Blok E5 yang kosong.** Netral, tidak menghasilkan angka: sewa garis lurus, insentif kontrak, properti investasi, konten tayang, serta bagian blok konsesi berikut: konstruksi, hak dan piutang konsesi, kewajiban dan bagi hasil kepada pemberi konsesi, kompensasi, dan biaya layanan pembayaran. Dari blok konsesi hanya provisi (K-19c) dan denda (K-19d) yang hidup. Dimensi judul konten tidak punya anggota. Bila konstruksi konsesi diisi, utang kontraktor akhir bulan = tagihan bulan itu (biaya konstruksi × (1 + tarif PPN × porsi PPN masukan)) × hari bayar kontraktor ÷ hari kalender, tetapi **paling banyak** saldo utang kontraktor akhir bulan lalu + tagihan bulan itu; di sini nol.
Input (semuanya kosong): L2.E5.TARIF_SELISIH, L2.E5.INSENTIF_BAYAR, L2.E5.MASA_INSENTIF, L2.E5.CAPEX_PROPERTI, L2.E5.MODE_KONSESI, L2.E5.PORSI_DIJAMIN, L2.E5.BIAYA_KONSTRUKSI, L2.E5.MARGIN_KONSTRUKSI, L2.E5.PORSI_KANAL_KONSTR, L2.E5.HARI_BAYAR_KONTRAKTOR, L2.E5.TARIF_KAPITAL, L2.E5.KEWAJIBAN_KONSESI, L2.E5.PORSI_LALIN, L2.E5.SISA_LALIN, L2.E5.SISA_BULAN, L2.E5.PORSI_GARIS_LURUS, L2.E5.TARIF_EFEKTIF, L2.E5.TERIMA_KETERSEDIAAN, L2.E5.PCT_BAGI, L2.E5.TARIF_AKRESI_LIAB, L2.E5.BAYAR_KONSESI, L2.E5.KLAIM_KOMPENSASI, L2.E5.PORSI_KANAL_KOMP, L2.E5.TERIMA_KOMPENSASI, L2.E5.PCT_BIAYA_BAYAR, L2.E5.JUDUL, L2.E5.KAP_KONTEN, L2.E5.TAYANG, L2.E5.SISA_TAYANG, L2.E5.NILAI_PULIH.

**K-18 Uang muka pelanggan.** Di masukan ini hanya kanal berbahaya (porsi 20%, masa 3 bulan).
- Uang muka diterima bulan itu = porsi dibayar di muka × jumlah pendapatan **kotor** tonase kanal itu di kedua jalur (K-10; sebelum potongan dan klaim, **tanpa** retainer dan surcharge). Dasarnya pendapatan bulan itu sendiri. Di masukan ini 640.200.000; 469.480.000; 725.560.000.
- Uang muka menambah kas dan liabilitas; ia **tidak menambah pendapatan**.
- Setiap penerimaan dibagi rata selama masanya, **mulai bulan penerimaan itu sendiri**. Jumlah bagian semua penerimaan sejak Januari 2027 yang masanya masih berjalan disebut **uang muka yang diperhitungkan**: ⅓ penerimaan Januari; ⅓ dari dua penerimaan; ⅓ dari ketiga penerimaan (213.400.000; 369.893.333; 611.746.667).
- Saldo = saldo bulan lalu + diterima − diperhitungkan. **Saldo pembuka tidak pernah ikut diperhitungkan**; 1,3 miliar tetap menempel di saldo.
- Dasar piutang kanal (K-90) = pendapatan neto kanal − diperhitungkan. Dasar PPN keluaran (K-80) = pendapatan neto kanal − diperhitungkan **+ diterima**: PPN terutang saat uang muka diterima.
- Saldonya masuk liabilitas modal kerja (K-96).

Input: L3.OPS62.PORSI_UANG_MUKA (hasilnya mengisi L2.E5.TERIMA_MUKA), L3.OPS62.MASA_UANG_MUKA (mengisi L2.E5.MASA_MUKA). Jangan mengisi L2.E5.TERIMA_MUKA dan L2.E5.MASA_MUKA.
Saldo awal: L2.E5.SALDO_MUKA per kanal.

**K-19 Uang jaminan pelanggan.** Saldo per kanal = saldo bulan lalu + diterima − dikembalikan − dipotong. Penerimaan dan pengembalian adalah kas bulan itu. Jumlah yang dipotong diakui sebagai **pendapatan lain-lain** (K-100), tanpa PPN dan tanpa kas baru. Di masukan ini hanya kanal berbahaya: diterima 300 juta (Januari), dipotong 20 juta (Februari), dikembalikan 100 juta (Maret); saldo 1.100, 1.080, 980 juta. Masuk liabilitas modal kerja (K-96).
Input: L2.E5.DEPOSIT_TERIMA, L2.E5.DEPOSIT_KEMBALI, L2.E5.DEPOSIT_POTONG.
Saldo awal: L2.E5.SALDO_DEPOSIT per kanal.

**K-19a Aset kontrak (layanan selesai belum bernota).** Saldo per kanal = pendapatan neto **tonase** kanal itu bulan itu (jumlah kedua jalur, K-14; **tanpa** retainer dan surcharge) × hari belum bernota (umum 5, berbahaya 7) ÷ hari kalender. Dihitung ulang tiap bulan, tanpa PPN, dan **tidak mengurangi** piutang usaha (K-90). Masuk aset modal kerja (K-95).
Input: L3.OPS62.HARI_BELUM_BERNOTA (mengisi L2.E5.HARI_BELUM_TAGIH; jangan mengisi L2.E5.HARI_BELUM_TAGIH).
Saldo awal: L2.E5.ASET_KONTRAK per kanal.

**K-19b Retribusi titipan (pungutan atas nama pihak ketiga).** Pungutan bulan itu per kanal = persen pungutan (umum 2%) × (pendapatan kotor tonase − potongan) kanal itu di kedua jalur. Klaim **tidak** mengurangi dasarnya; retainer dan surcharge **tidak** ikut. Pungutan ditagih di atas harga: bukan pendapatan dan bukan beban, dianggap diterima tunai bulan itu, dan **tidak** masuk piutang (K-90). Seluruhnya disetor bulan berikutnya: setoran bulan itu = saldo bulan lalu. Jadi saldo akhir selalu sama dengan pungutan bulan itu (55.854.400; 47.670.000; 60.650.800), dan saldo pembuka 60 juta disetor di Januari. Masuk liabilitas modal kerja (K-96).
Input: L3.OPS62.PUNGUT_TITIPAN (mengisi L2.E5.PUNGUT_PCT; jangan mengisi L2.E5.PUNGUT_PCT).
Saldo awal: L2.E5.SALDO_PUNGUT per kanal.

**K-19c Provisi penutupan lahan urug.** Hanya untuk kewajiban `penutupan lahan urug`.
1. Ton ditimbun = 60% × **ton terolah** jalur timbun (semua kanal) + 30% × ton terolah jalur sortir (residu, semua kanal). Ton terolah, bukan ton ditagih. Di masukan ini 6.480,6; 5.120,4; 7.071,6.
2. Volume sel terpakai (m³) = ton ditimbun ÷ kepadatan (0,9).
3. Penyisihan bulan itu = estimasi biaya penutupan seluruh kapasitas (45 miliar) × volume sel terpakai ÷ kapasitas urug yang diizinkan (1.500.000 m³): 216.020.000; 170.680.000; 235.720.000. Siklus provisinya satu bulan, jadi seluruh angka ini dibebankan di bulan itu juga. Masuk **beban pokok E5 langsung** (K-37), tidak lewat pool dan tidak dibagi ke jalur.
4. Akresi = saldo provisi akhir **bulan lalu** × 8% ÷ 12. Masuk **beban keuangan** (K-100), bukan beban pokok.
5. Pekerjaan penutupan dibayar (Maret 350 juta) mengurangi saldo dan kas (operasi), tidak masuk laba rugi, dan **masuk dasar PPN masukan** (K-81). Ia tidak masuk akrual dan utang lain-lain.
6. Saldo = saldo bulan lalu + penyisihan + akresi − pekerjaan dibayar (6.759.353.333; 6.975.095.689; 6.907.316.327). Masuk liabilitas modal kerja (K-96). Penyisihan dan akresi nonkas.

Provisi ini terpisah dari provisi umum lapis 1 (K-67) dan tidak mengubah nilai aset sel penimbunan.
Input: L3.OPS62.PORSI_TIMBUN, L3.OPS62.RESIDU_SORTIR_PCT, L3.OPS62.KEPADATAN_URUG, L3.OPS62.KAPASITAS_URUG_TOTAL, L3.OPS62.ESTIMASI_PENUTUPAN (hasilnya mengisi L2.E5.ESTIMASI_PEML), L3.OPS62.DISKONTO_PENUTUPAN (mengisi L2.E5.DISKONTO_PROVISI), L3.OPS62.PEKERJAAN_PENUTUPAN (mengisi L2.E5.PAKAI_PROVISI). Jangan mengisi ketiga baris engine itu dan L2.E5.SIKLUS_BULAN (siklus satu bulan sudah diisi lapis khusus).
Saldo awal: L2.E5.SALDO_PROVISI per kewajiban.

**K-19d Sanksi lingkungan.** Beban = jumlah kejadian × denda per kejadian (Februari 2 × 75 juta = 150.000.000), hanya untuk kewajiban `sanksi lingkungan`. Dibayar tunai bulan itu dan disajikan sebagai pengurang di **pendapatan (beban) lain-lain** (K-100), bukan beban pokok. Tanpa PPN masukan, akrual, dan utang. Tidak otomatis menjadi koreksi fiskal (K-83).
Input: L3.OPS62.HARI_SANKSI (mengisi L2.E5.HARI_PELANGGARAN), L3.OPS62.NILAI_SANKSI (mengisi L2.E5.DENDA_HARI). Jangan mengisi kedua baris engine itu.

### B.2 Engine armada angkut (E6)

**K-110 Trip.** Trip per truk × kanal dibentuk dari ton fasilitas (K-150), dikalikan (1 + skenario volume). Trip dilayani pihak ketiga = trip × porsi subkontrak (truk umum, kanal umum: 10%; lainnya nol). Trip dilayani sendiri = trip − trip pihak ketiga. Di masukan ini trip sendiri truk umum: 750,8475 + 45 = 795,8475; 680,13625; 865,7825; truk khusus 194; 142,2667; 219,8667.
Input: L3.OPS62.PORSI_SUBKON_ANGKUT (mengisi L2.E6.SUBKON_PCT). Jangan mengisi L2.E6.SUBKON_PCT dan L2.E6.VOL_LAYANAN.

**K-110a Tidak ada pendapatan armada.** Tarif per trip, tagihan tambahan, waktu tunggu, potongan, klaim, dan beban penjualan khusus E6 kosong. Pendapatan, dasar piutang, dan dasar PPN keluaran E6 nol.
Input (kosong): L2.E6.HARGA, L2.E6.TAMBAHAN_UNIT, L2.E6.JAM_LEWAT, L2.E6.TARIF_JAM_LEWAT, L2.E6.DISKON_PCT, L2.E6.KLAIM_PCT, L2.E6.BEBAN_JUAL_LAIN.

---

## C. Kapasitas dan kegiatan

### C.1 Engine fasilitas olah (E5)

**K-20 Kapasitas per jalur.** Hari operasi = hari **kalender** − hari jalur berhenti (timbun 1, 3, 1; sortir 2 tiap bulan). Kapasitas ton per bulan = jumlah jalur × hari operasi × ton olah per jalur per hari: jalur timbun 2 × 200 × (30; 25; 30) = 12.000; 10.000; 12.000; jalur sortir 1 × 150 × (29; 26; 29) = 4.350; 3.900; 4.350. Luas tersedia = jumlah jalur × luas per jalur (80.000 dan 6.000 m²), tidak bergantung hari.
Input: L3.OPS62.UNIT_JALUR, L3.OPS62.TON_PER_JALUR_HARI, L3.OPS62.HARI_JALUR_HENTI (mengisi L2.E5.UNIT_FISIK, L2.E5.PUTARAN, L2.E5.HARI_TUTUP; jangan mengisi ketiga baris engine itu), L2.E5.LUAS_UNIT, L2.E5.UNIT_TUTUP (kosong).

**K-21 Ton diterima, terolah, dan okupansi.**
- Ton diminta per jalur × kanal = ton diterima × (1 − porsi ditolak) × (1 + skenario volume).
- Bila jumlah ton diminta ketiga kanal di suatu jalur tidak melebihi kapasitas jalur itu, ton terolah = ton diminta. Bila melebihi, tiap kanal dikecilkan pro rata sehingga jumlahnya sama dengan kapasitas. Di masukan ini kapasitas tidak pernah mengikat.
- Okupansi total = jumlah ton **terolah** kedua jalur ÷ jumlah kapasitas kedua jalur (0,7720; 0,7238; 0,8443).

Input: L3.OPS62.TON_DITERIMA, L3.OPS62.TOLAK_PCT (hasilnya mengisi L2.E5.PERMINTAAN; jangan mengisi L2.E5.PERMINTAAN).

**K-22 Ton ditagih (minimum tagih).** Per jalur × kanal = yang **lebih besar** antara ton terolah dan minimum tagih. Minimum hanya diisi untuk jalur timbun, umum: 6.500 ton per bulan. Ia mengikat di Februari: terolah 5.940, ditagih 6.500. Tidak dibatasi kapasitas.

| Dipakai | Pos |
|---|---|
| ton **ditagih** | pendapatan tonase (K-10) dan semua turunannya (potongan, klaim, uang muka, pungutan, aset kontrak); trip angkut (K-150); ton jasa di pos memo per ton |
| ton **terolah** | retainer dan surcharge (K-23), jam orang dan jam alat (K-23a), bahan (K-24), energi (K-28), okupansi (K-21), ton ditimbun (K-19c), tarif pool air (K-29a), basis alokasi (K-29) |

Input: L2.E5.MIN_TAGIH (diisi langsung).

**K-22a Shift tambahan.** Kedua engine tidak punya blok shift cadangan. Tidak ada biaya berjenjang karena shift.

**K-23 Volume retainer dan surcharge.** Per komponen × kanal = jumlah atas jalur dari (ton **terolah** kanal itu di jalur itu × intensitas komponen di jalur itu). Retainer: 0,0015 kontrak-bulan per ton di kedua jalur. Surcharge: 1 satuan per ton di jalur timbun saja, untuk semua kanal di jalur itu (yang bertarif hanya berbahaya, K-15).
Input: L3.OPS62.INTENSITAS_TAGIHAN (mengisi L2.E5.INTENSITAS; jangan mengisi L2.E5.INTENSITAS).

**K-23a Jam orang dan jam alat.** Per jalur, dari jumlah ton terolah ketiga kanal: jam orang = ton × jam operator per ton (0,08 timbun; 0,25 sortir); jam alat = ton × jam alat per ton (0,01; 0,006). Label input jam alat berbunyi "per jalur per hari", tetapi angkanya dipakai **per ton**.
Kebutuhan operator dan jumlah pekerja harian E5 (10 orang) hanya pembanding; tidak memengaruhi laporan. Upah harian mengikuti K-52.
Input: L3.OPS62.JAM_ORANG_JALUR, L3.OPS62.JAM_ALAT_JALUR (mengisi L2.E5.JAM_ORANG_UNIT dan L2.E5.JAM_ALAT_UNIT; jangan mengisi keduanya), L2.E5.JAM_ORANG_HARI, L2.E5.HC_HARIAN.

### C.2 Engine armada angkut (E6)

**K-111 Truk tersedia, hari siap, dan awak.** Per kelas:
- Truk akhir bulan = truk akhir bulan lalu + unit baru − unit dilepas: truk umum 18; 18; 17 dan truk khusus 6; 8; 8.
- **Truk tersedia** bulan itu = truk akhir **bulan lalu**. Unit yang dibeli Februari baru beroperasi Maret; unit yang dilepas Maret masih dihitung penuh di Maret sebagai truk tersedia (penyusutannya sudah berhenti, K-124): truk umum 18; 18; 18 dan truk khusus 6; 6; 8.
- Hari siap per truk = hari kerja + hari libur yang tetap beroperasi − hari servis: truk umum 27; 25; 28 dan truk khusus 23; 21; 24.
- Unit-hari siap = truk tersedia × hari siap: 486; 450; 504 dan 138; 126; 192.
- Kebutuhan awak = truk tersedia × awak per truk (2,5; 2). Orang-hari siap = kebutuhan awak × hari siap. Keduanya hanya basis alokasi (K-129, K-133); gaji dihitung dari jumlah orang di K-50.

Jumlah pekerja harian E6 (6 orang) hanya pembanding.
Input: L3.OPS62.UNIT_BARU, L3.OPS62.HARI_LIBUR_ANGKUT, L3.OPS62.HARI_SERVIS, L3.OPS62.AWAK_PER_UNIT (mengisi L2.E6.UNIT_BELI, L2.E6.HARI_LIBUR_JALAN, L2.E6.HARI_OFF, L2.E6.AWAK_UNIT; jangan mengisi keempat baris engine itu), L2.E6.UNIT_LEPAS, L2.E6.HC_HARIAN.
Saldo awal: L2.E6.UNIT_AKHIR per kelas.

**K-112 Unit-hari terpakai dan utilisasi armada.** Unit-hari terpakai per kelas = trip **sendiri** kelas itu ÷ trip per truk per hari (2; 1,5). Utilisasi armada = jumlah unit-hari terpakai kedua kelas ÷ jumlah unit-hari siap kedua kelas (0,8450; 0,7551; 0,8326). Trip pihak ketiga tidak dihitung. Trip yang melebihi kapasitas tidak dibatasi (tidak terjadi).
Input: L3.OPS62.TRIP_PER_UNIT_HARI (mengisi L2.E6.LAYANAN_HARI; jangan mengisi L2.E6.LAYANAN_HARI).

**K-113 Km tempuh.** Per kelas: km bermuatan = jumlah atas kanal dari (trip sendiri × km per trip). Km total = km bermuatan ÷ (1 − porsi km kosong). Porsi km kosong (45%; 50%) adalah porsi terhadap km **total**, bukan tambahan persen. Di masukan ini km total truk umum 66.342,07; 56.738,42; 72.200,39 dan truk khusus 46.560; 34.144; 52.768.
Input: L3.OPS62.KM_PER_TRIP, L3.OPS62.KOSONG_KM_PCT (mengisi L2.E6.JARAK_LAYANAN dan L2.E6.KOSONG_PCT; jangan mengisi keduanya).

---

## D. Bahan, energi, dan beban operasi armada

### D.1 Engine fasilitas olah (E5)

**K-24 Pemakaian bahan olah.** Per jalur × bahan = ton terolah jalur itu × pemakaian per ton (bahan kimia 1,2 dan 0,3; solar alat berat 1,5 dan 0,8). Retainer dan surcharge tidak memakai bahan.
Input: L3.OPS62.PAKAI_BAHAN_TON (mengisi L2.E5.RESEP_UNIT; jangan mengisi L2.E5.RESEP_UNIT), L2.E5.RESEP_LAYANAN (kosong).

**K-26 Pembelian bahan olah.** Per bahan:
- Target stok akhir = pemakaian **bulan berikut** (K-03) × hari stok (20; 7) ÷ hari kalender **bulan itu**.
- Jumlah dibeli = pemakaian bulan itu + target stok akhir − stok bulan lalu, minimal nol (tidak mengikat).
- Stok akhir = stok bulan lalu + jumlah dibeli − pemakaian. Nilai pembelian = jumlah dibeli × harga bulan itu × (1 + skenario bahan). Tidak diindeks.

Input: L3.OPS62.HARGA_BAHAN_OLAH, L3.OPS62.STOK_BAHAN_OLAH (mengisi L2.E5.HARGA_LOKAL dan L2.E5.DIO_BAHAN; jangan mengisi keduanya).
Saldo awal: L2.E5.STOK_UNIT per bahan.

**K-27 Harga rata-rata tertimbang bulanan.** Harga rata-rata = (saldo Rp bulan lalu + nilai pembelian) ÷ (stok bulan lalu + jumlah dibeli). Beban bahan per jalur = pemakaian jalur × harga rata-rata. Saldo Rp akhir = saldo bulan lalu + nilai pembelian − jumlah pemakaian × harga rata-rata.
Saldo awal: L2.E5.SALDO_BAHAN dan L2.E5.STOK_UNIT per bahan.

**K-28 Energi langsung (listrik proses).** Per jalur = ton terolah × kWh per ton (25; 8) × harga per kWh (1.500) × indeks inflasi × (1 + skenario energi). Dibebankan langsung ke jalur, tidak lewat pool dan persediaan. Termasuk overhead tunai (K-38).
Input: L2.E5.ENERGI_UNIT, L2.E5.HARGA_ENERGI, L2.E5.ENERGI_UNIT_Q (kosong).

### D.2 Engine armada angkut (E6)

**K-117 Pemakaian BBM serta ban dan pelumas.** Per kelas × input = km total (K-113) × standar per km × (1 + selisih pemakaian). Selisih pemakaian hanya untuk BBM (3%). BBM berkelompok `BBM`; ban dan pelumas berkelompok `PERAWATAN`.
Input: L3.OPS62.LITER_PER_KM, L3.OPS62.BAN_PER_KM (mengisi L2.E6.STANDAR), L3.OPS62.KELOMPOK_INPUT_ARMADA (mengisi L2.E6.JENIS_INPUT), L2.E6.SELISIH_PAKAI. Jangan mengisi L2.E6.STANDAR dan L2.E6.JENIS_INPUT.

**K-118 Harga, pembelian, dan stok input armada.** Cara yang sama dengan K-26: target stok akhir dari pemakaian bulan berikut × hari stok (BBM 4, ban dan pelumas 30) ÷ hari kalender bulan itu. Harga beli = harga × (1 + skenario bahan × (1 − porsi mengikuti energi) + skenario energi × porsi mengikuti energi); porsi mengikuti energi BBM 100%, ban dan pelumas nol. Tidak diindeks.
Input: L3.OPS62.HARGA_BBM, L3.OPS62.HARGA_BAN (mengisi L2.E6.HARGA_LOKAL), L3.OPS62.STOK_INPUT_ARMADA (mengisi L2.E6.DIO_INPUT), L2.E6.PORSI_ENERGI. Jangan mengisi L2.E6.HARGA_LOKAL dan L2.E6.DIO_INPUT.
Saldo awal: L2.E6.STOK_UNIT per input.

**K-119 Persediaan dan beban input armada.** Harga rata-rata dan saldo Rp dihitung per input dengan cara K-27. Beban BBM per kelas = pemakaian BBM kelas × harga rata-rata BBM; beban ban dan pelumas per kelas dengan cara yang sama. Tidak ada input berkelompok `LAIN`.
Saldo awal: L2.E6.SALDO_BAHAN dan L2.E6.STOK_UNIT per input.

**K-120 Uang jalan, retribusi, kasbon, dan angkutan pihak ketiga.** Per kelas, jumlah atas kanal:
- uang jalan = trip **sendiri** × uang jalan per trip × indeks inflasi;
- tol dan retribusi = trip **sendiri** × retribusi per trip × indeks inflasi;
- beban angkutan pihak ketiga = trip **pihak ketiga** × tarif per trip (1.400.000), **tidak** diindeks: 116.798.500; 99.576.750; 126.899.500, seluruhnya di truk umum.

Saldo kasbon = jumlah uang jalan kedua kelas bulan itu × hari kasbon (3) ÷ hari kalender; dihitung ulang tiap bulan.

**Uang jalan dibayar tunai lewat kasbon.** Karena itu uang jalan **tidak** berakrual (K-66), **tidak** menimbulkan utang lain-lain (K-92), dan **tidak** masuk dasar PPN masukan (K-81). Bebannya tetap penuh di beban pokok (K-137). Tol dan retribusi serta angkutan pihak ketiga tetap masuk ketiganya, lewat overhead tunai (K-138).

Penanganan muatan tidak bertarif (nol); muatan per trip hanya dipakai di K-150 dan kapasitas muatan hanya memo.
Input: L3.OPS62.UANG_JALAN_TRIP, L3.OPS62.RETRIBUSI_TRIP, L3.OPS62.TARIF_VENDOR_TRIP, L3.OPS62.KAP_MUATAN_TON (mengisi L2.E6.UJ_LAYANAN, L2.E6.RUTE_LAYANAN, L2.E6.TARIF_VENDOR, L2.E6.KAP_MUATAN; jangan mengisi keempat baris engine itu), L2.E6.HARI_KASBON, L2.E6.TARIF_TANGANI (kosong).
Saldo awal: L2.E6.KASBON_SALDO.

**K-121 Servis dan suku cadang.** Per kelas = (km total × servis per km + truk **tersedia** × servis tetap per truk per bulan) × indeks inflasi.
Input: L3.OPS62.SERVIS_PER_KM, L3.OPS62.SERVIS_BULANAN (mengisi L2.E6.SERVIS_KM dan L2.E6.SERVIS_BULAN_UNIT; jangan mengisi keduanya).

**K-122 Perbaikan darurat dan klaim asuransi.** Biaya perbaikan darurat diisi nominal (truk umum, Februari 45 juta), tidak diindeks, seluruhnya masuk beban pokok. Klaim asuransi yang pulih = biaya itu × 60% = 27.000.000, diakui sebagai **pendapatan lain-lain** (K-100) di bulan yang sama. Piutang klaim akhir bulan = jumlah dua bagian, dihitung ulang tiap bulan: (a) klaim pulih **bulan itu** × (hari klaim ÷ hari kalender bulan itu, **paling banyak 1**); (b) klaim pulih **bulan lalu** × ((hari klaim − hari kalender bulan itu, paling sedikit nol) ÷ hari kalender **bulan lalu**, paling banyak 1). Klaim yang lebih lama dari bulan lalu tidak ikut. Di Januari bagian (b) nol: saldo pembuka piutang klaim dianggap cair di bulan itu (di masukan ini saldonya nol). Dengan hari klaim 30: Januari nol; Februari 27.000.000 (30 hari melebihi 28 hari kalender, jadi seluruh klaim, tidak lebih); Maret nol (30 hari kurang dari 31 hari kalender, jadi klaim Februari sudah cair).
Input: L2.E6.DARURAT, L2.E6.KLAIM_PULIH_PCT, L2.E6.HARI_KLAIM.
Saldo awal: L2.E6.PIUTANG_KLAIM.

**K-123 Perawatan besar yang dikapitalisasi (docking).** Per kelas; di masukan ini hanya truk khusus.
- Pengeluaran (Maret 180 juta) dibayar tunai dan dikapitalisasi. Diamortisasi garis lurus = pengeluaran ÷ interval (24 bulan), **mulai bulan pengeluaran itu sendiri**: 7.500.000 di Maret.
- Saldo pembuka (150 juta) diamortisasi setiap bulan sebesar saldo pembuka semula ÷ sisa umur (15 bulan) = 10.000.000, paling banyak sisa saldo pembuka. Bila sisa umur kosong, saldo pembuka tidak diamortisasi.
- Saldo akhir = saldo bulan lalu + pengeluaran − amortisasi: 140.000.000; 130.000.000; 292.500.000.

Input: L2.E6.DOCKING_BAYAR, L2.E6.INTERVAL_DOCKING, L2.E6.DOCKING_SISA_UMUR.
Saldo awal: L2.E6.DOCKING_SALDO per kelas. Baris memo L2.E6.DOCKING_BUKA_ASAL dan L2.E6.DOCKING_BUKA_AKHIR tidak diisi dan tidak diperlukan.

**K-124 Truk kelolaan engine: pembelian dan penyusutan.** Semua 24 truk pembuka dan unit baru dicatat di sini per kelas, **bukan** di register aset lapis umum (K-60).
- Pengeluaran pembelian = unit baru × harga per unit (Februari 2 × 1,4 miliar = 2.800.000.000), dibayar tunai bulan itu tanpa utang.
- **Truk yang dilepas tidak disusutkan di bulan lepas** dan sesudahnya. Bagian yang berhenti dihitung dengan **porsi unit dilepas** = unit kelolaan dilepas (K-125) ÷ unit kelolaan akhir bulan lalu; nol bila tidak ada unit kelolaan bulan lalu. Porsi ini **rata-rata per kelas truk**, bukan umur dan harga truk tertentu, dan memotong saldo pembuka dan pembelian baru dengan porsi yang sama. Di masukan ini hanya truk umum di Maret: 1 ÷ 18.
- Penyusutan saldo pembuka = dasar penyusutan ÷ sisa umur, setiap bulan mulai Januari. Dasar = nilai buku pembuka semula; di setiap bulan pelepasan dasar dikalikan (1 − porsi unit dilepas), dan hasilnya dipakai terus di bulan berikutnya. Truk umum 6.480 juta ÷ 72 = 90.000.000 di Januari dan Februari, lalu 6.120 juta ÷ 72 = 85.000.000 di Maret; truk khusus 4.200 juta ÷ 60 = 70.000.000. Paling banyak sisa nilai buku pembuka yang belum disusutkan (sisa ini juga dikalikan (1 − porsi unit dilepas) di bulan lepas), dan paling banyak nilai buku bulan lalu − nilai buku unit dilepas (kedua batas tidak mengikat). Bila sisa umur kosong, saldo pembuka tidak disusutkan.
- Penyusutan pembelian baru = pengeluaran ÷ umur manfaat (96 bulan), **mulai bulan pembelian itu sendiri** walaupun truknya baru beroperasi bulan berikutnya: 29.166.667 di Februari dan Maret. Tanpa nilai sisa. Bila ada pelepasan, cicilannya dikurangi harga perolehan pembelian yang ikut dilepas ÷ umur manfaat, mulai bulan lepas itu sendiri. Harga perolehan pembelian yang ikut dilepas = porsi unit dilepas × harga perolehan pembelian yang masih dimiliki akhir bulan lalu; yang masih dimiliki = jumlah pembelian sejak Januari − yang sudah ikut dilepas, tanpa saldo pembuka. Hasil akhirnya paling sedikit nol dan paling banyak nilai buku yang tersisa. Di masukan ini pengurangan itu nol, karena kelas yang dilepas (truk umum) tidak punya pembelian, dan kedua batas tidak mengikat.
- Nilai buku akhir = nilai buku bulan lalu + pembelian − penyusutan − nilai buku unit dilepas: truk umum 6.390.000.000; 6.300.000.000; 5.865.000.000 dan truk khusus 4.130.000.000; 6.830.833.333; 6.731.666.667.

Input: L3.OPS62.HARGA_UNIT_BARU, L3.OPS62.UMUR_UNIT_BARU (mengisi L2.E6.HARGA_UNIT dan L2.E6.UMUR_UNIT; jangan mengisi keduanya), L2.E6.UNIT_SISA_UMUR.
Saldo awal: L2.E6.ASET_UNIT_SALDO dan L2.E6.UNIT_KELOLA per kelas. Baris memo L2.E6.UNIT_BUKA_ASAL, L2.E6.UNIT_BUKA_AKHIR, dan L2.E6.BRUTO_BARU tidak diisi dan tidak diperlukan.

**K-125 Pelepasan truk kelolaan engine.** Unit kelolaan dilepas = yang lebih kecil antara yang diisi (truk umum, Maret 1) dan unit kelolaan bulan lalu (18). Nilai buku per unit = nilai buku bulan lalu ÷ unit kelolaan bulan lalu = 6.300.000.000 ÷ 18 = 350.000.000. Hasil kas = unit dilepas × hasil per unit = 150.000.000. Laba (rugi) pelepasan = hasil kas − nilai buku = **rugi 200.000.000**, di pendapatan (beban) lain-lain (K-100). Tanpa PPN keluaran. Nilai buku per unit memakai nilai buku akhir **bulan lalu**, jadi truk yang dilepas tidak disusutkan lagi di bulan lepas (K-124). Isian ini terpisah dari unit dilepas di K-111, yang hanya mengubah jumlah truk dan tidak mengubah penyusutan.
Input: L2.E6.UNIT_LEPAS_KELOLA, L2.E6.HASIL_LEPAS_UNIT.

**K-126 Penyajian aset kelolaan engine.**
- Neraca: saldo docking (K-123) + nilai buku truk (K-124) = "aset tetap kelolaan engine", bagian jumlah aset (K-102), di luar modal kerja.
- Arus kas investasi (K-103): pengeluaran docking dan pembelian truk; hasil kas pelepasan sebagai penerimaan.
- PPN masukan (K-81): pengeluaran docking dan pembelian truk masuk dasar, tanpa utang.
- Laba rugi: amortisasi docking dan penyusutan truk masuk beban pokok kelasnya **langsung** (K-137), tidak lewat pool dan tanpa faktor serap; keduanya termasuk penyusutan total (K-101).

---

## E. Upah, pool biaya, beban pokok, dan aliran antar-engine

"Tujuan PABRIK" dan kelompok SDM LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK di lapis umum berarti fasilitas **dan** armada bersama-sama. Biayanya dibagi 55% ke E5 dan 45% ke E6 (K-152).

### E.1 Engine fasilitas olah (E5)

**K-29 Pool overhead fasilitas.** Sepuluh pool, berurutan:

| No | Pool | Isi | Porsi variabel di masukan | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM TIDAK_LANGSUNG (K-58) × 55% | 20% | jam orang |
| 2 | staf operasi | Biaya SDM STAF_PABRIK × 55% | kosong (tetap) | jam orang |
| 3 | penyusutan aset operasi | Penyusutan aset tetap register **dan aset hak guna** bertujuan PABRIK (K-62, K-64) × 55% | kosong (tetap) | jam alat |
| 4 | listrik fasilitas | Bagian dasar: listrik fasilitas × indeks inflasi × (1 + skenario energi) | 50% | jam alat |
| 5 | air dan utilitas | Bagian dasar × indeks inflasi | 40% | ton terolah |
| 6 | pemeliharaan peralatan | Bagian dasar: perawatan alat berat × indeks inflasi | 30% | jam alat |
| 7 | pemeliharaan bangunan | Perawatan jalan dan area timbun × indeks inflasi | kosong (tetap) | luas |
| 8 | kebersihan dan keamanan | Pengolahan lindi dan tindakan korektif × indeks inflasi | 30% | luas |
| 9 | keselamatan dan mutu | Pemantauan lingkungan × indeks inflasi | kosong (tetap) | ton terolah |
| 10 | asuransi operasi | Asuransi fasilitas dan pencemaran × indeks inflasi | kosong (tetap) | jam alat |

Input: L3.OPS62.LISTRIK_FASILITAS, L3.OPS62.PEML_ALAT_FASILITAS, L3.OPS62.PEML_AREA, L3.OPS62.KOREKTIF_LINDI, L3.OPS62.PEMANTAUAN_LINGKUNGAN, L3.OPS62.ASURANSI_FASILITAS (berurutan mengisi L2.E5.POOL_LISTRIK_DASAR, L2.E5.POOL_PEML_ALAT_DASAR, L2.E5.POOL_PEML_BANG_DASAR, L2.E5.POOL_KEBERSIHAN_DASAR, L2.E5.POOL_MUTU_DASAR, L2.E5.POOL_ASURANSI_DASAR; jangan mengisi keenam baris engine itu), L2.E5.POOL_AIR_DASAR (diisi langsung).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool E5).** Pool 4, 5, dan 6 punya tarif; basisnya berbeda:
- pool 4: 150.000 × jumlah jam **alat** kedua jalur × indeks inflasi × (1 + skenario energi);
- pool 5: 2.000 × jumlah **ton terolah** kedua jalur × indeks inflasi;
- pool 6: 80.000 × jumlah jam alat kedua jalur × indeks inflasi.

Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan; jumlah inilah yang dibayar (K-38). **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi (K-32). Bagian mengikuti kegiatan dibebankan langsung ke jalur menurut porsi basisnya sendiri (jam alat untuk pool 4 dan 6, ton terolah untuk pool 5), tanpa faktor serap.
Input: L2.E5.POOL_LISTRIK_TARIF, L2.E5.POOL_AIR_TARIF, L2.E5.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap E5.** Bagian variabel pool = nilai pool (pool 4 sampai 6: bagian dasar saja) × porsi variabel. Sisanya bagian tetap.
Input: L2.E5.POOL_VAR_PCT.

**K-31 Faktor serap dan beban kapasitas menganggur E5.** Faktor serap = yang lebih kecil antara 1 dan (okupansi total, K-21 ÷ utilisasi normal 0,75). Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap = beban kapasitas menganggur E5, di beban pokok bulan itu, tidak dibagi ke jalur. Di masukan ini faktor serap 1; 0,9651; 1 dan beban menganggur hanya Februari (36.508.198).
Input: L3.OPS62.UTIL_NORMAL (mengisi L2.E5.OKUPANSI_NORMAL; jangan mengisi L2.E5.OKUPANSI_NORMAL).

**K-32 Alokasi overhead E5.** (1) Kumpulkan sepuluh pool. (2) Pecah variabel dan tetap. (3) Hitung faktor serap. (4) Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke jalur menurut porsi basis jalur itu terhadap jumlah basis kedua jalur. (5) Tambahkan bagian mengikuti kegiatan (K-29a). Hasilnya **overhead per jalur**. Pool yang jumlah basisnya nol masuk beban menganggur (tidak terjadi).

**K-33 Upah operator fasilitas.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian **kedua engine**, THR, bonus, BPJS) × 55%, dibagi ke jalur menurut porsi jam orang. Tidak terkena faktor serap.

**K-34 Beban pokok per jalur.** Biaya kedua bahan (K-27) + upah operator (K-33) + energi langsung (K-28) + overhead per jalur (K-32). **Tidak** memuat penyisihan penutupan dan beban menganggur. Retainer dan surcharge tidak punya beban pokok sendiri.

**K-37 Beban pokok E5.** Jumlah beban pokok kedua jalur (K-34) + beban kapasitas menganggur (K-31) + **penyisihan penutupan** (K-19c) + varians (nol). Akresi dan sanksi **tidak** termasuk. Di masukan ini 2.659.380.502; 2.463.769.853; 2.839.942.565.
Input (kosong pada bulan BP): L2.E5.BIAYA_OPS_GL, L2.E5.PAKAI_GL, L2.E5.PDPT_GL.

**K-38 Overhead tunai E5.** Pool 4 sampai 10 (bagian dasar dan bagian mengikuti kegiatan) + energi langsung kedua jalur (K-28): 1.171.032.388; 1.082.400.060; 1.219.886.145. **Tidak** termasuk pool 1 sampai 3, upah, pembelian bahan, penyisihan, dan pekerjaan penutupan. Dipakai di K-66, K-81, K-92.

### E.2 Engine armada angkut (E6)

**K-129 Pool biaya armada.** Sembilan pool, berurutan:

| No | Pool | Isi | Porsi variabel di masukan | Basis alokasi |
|---|---|---|---|---|
| 1 | sdm tidak langsung | Biaya SDM TIDAK_LANGSUNG × 45% | 20% | orang-hari siap |
| 2 | staf armada | Biaya SDM STAF_PABRIK × 45% | kosong (tetap) | orang-hari siap |
| 3 | penyusutan armada | Penyusutan aset tetap register **dan aset hak guna** bertujuan PABRIK × 45% (bukan penyusutan truk, K-124) | kosong (tetap) | unit-hari siap |
| 4 | asuransi armada | Jumlah atas kelas dari (truk tersedia × premi per truk per tahun) ÷ 12 × indeks inflasi | kosong (tetap) | unit-hari siap |
| 5 | izin dan uji berkala | Dasar × indeks inflasi | kosong (tetap) | unit-hari siap |
| 6 | pemeliharaan pool | Bagian dasar × indeks inflasi | 40% | unit-hari siap |
| 7 | telematika | Dasar × indeks inflasi | kosong (tetap) | unit-hari siap |
| 8 | utilitas pool | Bagian dasar × indeks inflasi × (1 + skenario energi) | 50% | unit-hari siap |
| 9 | rumah tangga pool | Dasar × indeks inflasi | kosong (tetap) | orang-hari siap |

Input: L3.OPS62.ASURANSI_ARMADA, L3.OPS62.IZIN_UJI_ARMADA, L3.OPS62.BENGKEL_ARMADA (mengisi L2.E6.PREMI_UNIT_TAHUN, L2.E6.POOL_IZIN_DASAR, L2.E6.POOL_BENGKEL_DASAR; jangan mengisi ketiganya), L2.E6.POOL_TELEMATIKA_DASAR, L2.E6.POOL_UTILITAS_DASAR, L2.E6.POOL_RT_DASAR, L2.E6.LUAS_ARMADA (kosong).

**K-129a Bagian pool yang mengikuti kegiatan (tarif pool E6).** Pool 6 (20.000) dan pool 8 (5.000) bertarif per **unit-hari siap**, bukan unit-hari terpakai. Bagian mengikuti kegiatan = tarif × jumlah unit-hari siap kedua kelas × indeks inflasi (pool 8 juga × (1 + skenario energi)). Perlakuannya sama dengan K-29a: dibayar, tidak masuk K-130 sampai K-132 kecuali sebagai tambahan akhir, dibagi ke kelas menurut unit-hari siap tanpa faktor serap.
Input: L2.E6.POOL_BENGKEL_TARIF, L2.E6.POOL_UTILITAS_TARIF.

**K-130 Pemisahan variabel dan tetap E6.** Seperti K-30; pool 6 dan 8 dari bagian dasar saja.
Input: L2.E6.POOL_VAR_PCT.

**K-131 Faktor serap dan beban kapasitas menganggur E6.** Faktor serap = yang lebih kecil antara 1 dan (utilisasi armada, K-112 ÷ utilisasi normal 0,80): 1; 0,9438; 1. Beban menganggur hanya Februari (31.245.730). Faktor serap kedua engine terpisah.
Input: L3.OPS62.KAP_NORMAL_ARMADA (mengisi L2.E6.KAP_NORMAL; jangan mengisi L2.E6.KAP_NORMAL).

**K-132 Alokasi pool E6.** Langkahnya sama dengan K-32, dengan basis orang-hari siap atau unit-hari siap per kelas (K-111). Hasilnya **overhead per kelas truk**.

**K-133 Upah awak.** **Seluruh** biaya SDM kelompok LANGSUNG × 45%, dibagi ke kelas menurut porsi **kebutuhan awak** (K-111; bukan orang-hari). Tidak terkena faktor serap.

**K-137 Beban pokok E6.** Per kelas = upah awak (K-133) + beban BBM dan beban ban dan pelumas (K-119) + servis (K-121) + perbaikan darurat bruto (K-122) + uang jalan, retribusi, dan angkutan pihak ketiga (K-120) + amortisasi docking (K-123) + penyusutan truk (K-124) + overhead per kelas (K-132).
Beban pokok E6 = jumlah kedua kelas + beban kapasitas menganggur (K-131) + varians (nol). Di masukan ini 2.101.781.897; 2.004.137.043; 2.332.942.522.
Input (kosong pada bulan BP): L2.E6.HPP_GL.

**K-138 Overhead tunai E6.** Pool 4 sampai 9 (bagian dasar dan bagian bertarif) + servis (K-121) + tol dan retribusi + angkutan pihak ketiga (K-120) + perbaikan darurat bruto (K-122): 502.462.057; 498.276.138; 544.837.129. **Tidak** termasuk uang jalan (dibayar tunai lewat kasbon, K-120), BBM, ban dan pelumas, docking, dan pembelian truk. Dipakai di K-66, K-81, K-92.

### E.3 Aliran antar-engine dan lingkup

**K-150 Trip dari ton fasilitas.** Trip per truk × kanal = porsi ton kanal yang diangkut kelas itu × jumlah **ton ditagih** kanal itu di kedua jalur (K-22) ÷ muatan rata-rata per trip; nol bila muatan kosong.

| Truk × kanal | Porsi | Muatan | Januari | Februari | Maret |
|---|---|---|---|---|---|
| truk umum × umum | 65% | 8 ton | 834,275 | 711,2625 | 906,425 |
| truk umum × material | 50% | 10 ton | 45 | 40 | 50 |
| truk khusus × berbahaya | 80% | 6 ton | 194 | 142,2667 | 219,8667 |

Karena memakai ton **ditagih**, trip Februari kanal umum dihitung dari 6.500 + 2.254 ton, termasuk 560 ton minimum tagih yang tidak benar-benar ada. Ikuti apa adanya.
Input: L3.OPS62.PORSI_ANGKUT, L3.OPS62.MUATAN_TON_TRIP (juga mengisi L2.E6.MUATAN_LAYANAN; jangan mengisi L2.E6.MUATAN_LAYANAN).

**K-152 Biaya bersama lapis umum.** Biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58) serta penyusutan aset tetap register dan aset hak guna bertujuan PABRIK (K-62, K-64) dihitung **sekali** di lapis umum, lalu dibagi dengan porsi tetap: E5 55%, E6 45%. Porsi yang sama berlaku untuk **semua** jenis biaya itu tanpa penelusuran: 45% penyusutan sel penimbunan dan insinerator dipikul armada. Kedua porsi diisi terpisah dan tidak dipaksa berjumlah 1 (di masukan ini tepat 1). Bagian E5 837.524.164; 867.972.043; 903.054.801 dan bagian E6 685.247.043; 710.158.944; 738.863.019.
Input: L3.OPS62.PORSI_BERSAMA_E5 (mengisi L2.E5.PORSI_BERSAMA), L3.OPS62.PORSI_BERSAMA_E6 (mengisi L2.E6.PORSI_BERSAMA). Jangan mengisi kedua baris engine itu.

**K-153 Upah harian kedua engine.** Upah harian operator sortir (E5) dan upah harian serta premi awak (E6) dijumlah lebih dahulu di lapis umum (K-52), masuk biaya SDM LANGSUNG, baru dibagi 55 : 45. Jadi premi awak ikut dipikul fasilitas dan upah harian sortir ikut dipikul armada.

**K-154 Penjualan internal dan eliminasi.** Tidak ada. Armada tidak menagih fasilitas; aliran K-150 hanya kuantitas, tanpa harga transfer. Tidak ada eliminasi di pendapatan, beban pokok, PPN, atau utang.
Input (kosong): L2.E5.PORSI_INTERNAL, L2.E6.PORSI_INTERNAL.

**K-155 Penjumlahan kedua engine di lapis umum.** Lapis umum memakai jumlah E5 + E6:

| Pos lapis umum | E5 | E6 |
|---|---|---|
| Pendapatan neto per kanal | K-16 | nol |
| Dasar piutang dan dasar PPN per kanal | K-18 | nol |
| Unit terjual per kanal (dasar ongkos kirim, K-40) | ton terolah | trip |
| Beban pokok | K-37 | K-137 |
| Pembelian bahan | kedua bahan olah (K-26) | BBM, ban dan pelumas (K-118) |
| Persediaan | K-27 | K-119 |
| Aset operasi lain | aset kontrak (K-19a) | kasbon (K-120) + piutang klaim (K-122) |
| Liabilitas operasi lain | uang muka (K-18) + uang jaminan (K-19) + pungutan (K-19b) + provisi penutupan (K-19c) | nol |
| Pendapatan (beban) lain-lain | uang jaminan dipotong (K-19) − sanksi (K-19d) | klaim pulih (K-122) + laba (rugi) pelepasan truk (K-125) |
| Overhead tunai | K-38 | K-138 (tanpa uang jalan) |
| Beban penjualan khusus engine | K-13 | nol |
| Upah harian | K-52 | K-52 |
| Beban keuangan engine | akresi provisi (K-19c) | nol |
| Aset tetap kelolaan engine dan penyusutannya | nol | K-123, K-124 |
| Tambahan dasar PPN masukan | pekerjaan penutupan (K-19c) | docking dibayar + pembelian truk (K-126) |

**K-156 Lingkup dimensi.** Kanal dipakai bersama kedua engine dan lapis umum. Huruf `m` berarti bahan olah di E5 dan input armada di E6; huruf `g` berarti sepuluh pool di E5 dan sembilan pool di E6. Jalur, komponen layanan, energi, dan kewajiban hanya milik E5; truk hanya milik E6. Yang dijumlah lintas engine hanya pos di K-155.

---

## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Kosong (nol) di OPS-62; biaya angkut ada di beban pokok E6. Bila diisi: (ton terolah E5 + trip E6) per kanal × ongkos kirim per unit.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Pendapatan neto kanal (K-16) × persen komisi kanal itu. Di masukan ini hanya material, 2% (21.600.000; 19.200.000; 24.000.000). Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang.** Kosong (nol) di OPS-62.
Input: L1.8.LISTING (kosong).

**K-44† Isi beban penjualan.** Pengiriman lapis umum (nol) + komisi (K-41) + promosi (K-42) + listing (nol) + biaya SDM kelompok JUAL (K-58) + penyusutan aset register bertujuan JUAL (kendaraan operasional, Januari dan Februari saja) + beban kerugian piutang (K-90, negatif di Februari) + beban penjualan khusus engine (hanya E5, K-13).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini sepuluh pos diisi untuk satu departemen (pemeliharaan kantor, representasi, sumbangan, dan lain-lain kosong); jumlah dasarnya 214 juta per bulan. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (200 juta × 25% = 50 juta per bulan), tidak diindeks. Dibayar tunai di bulan yang sama dan tidak kena PPN. Ini **bukan** biaya bersama kedua engine (K-152).

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (operator fasilitas dan awak truk), TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar (72, 14, 8, 4, 12) + jumlah khusus (kosong). Kebutuhan operator (K-23a) dan kebutuhan awak (K-111) tidak mengubahnya.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong).

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (diisi untuk LANGSUNG 10% dan TIDAK_LANGSUNG 5%).
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan premi.** Hanya untuk kelompok LANGSUNG. Jumlahnya = bagian E5 + bagian E6, masing-masing × indeks upah × (1 + skenario upah):
- **E5** (pos rinci upah variabel E5) = jam orang jalur berbasis upah `JAM` × tarif jam harian (25.000). Hanya jalur sortir berbasis JAM; jalur timbun berbasis BULANAN (tanpa upah harian). Januari 911 × 25.000 = 22.775.000. Upah borongan kosong.
- **E6** (pos rinci upah variabel E6) = jumlah atas truk dan kanal dari trip **sendiri** × (jam harian per trip × tarif jam harian + premi lembur per trip). Jam harian hanya truk umum × umum (1 jam). Januari: 750,8475 × (25.000 + 40.000) + 45 × 40.000 + 194 × 120.000 = 73.885.087,5.

Kedua engine tidak punya biaya shift tambahan.
Input: L3.OPS62.BASIS_UPAH_FASILITAS (mengisi L2.E5.BASIS_UPAH; atribut `anggota.csv` berisi hal yang sama), L3.OPS62.PREMI_LEMBUR_TRIP (mengisi L2.E6.PREMI_LAYANAN), L2.E6.JAM_ORANG_LAYANAN, L1.9.TARIF_JAM_HARIAN; kosong: L2.E5.TARIF_BORONG, L2.E5.TARIF_BORONG_Q. Jangan mengisi L2.E5.BASIS_UPAH dan L2.E6.PREMI_LAYANAN.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54† Bonus.** Diakru setiap bulan sebesar jumlah orang × dasar upah × faktor bonus ÷ 12, per kelompok (faktor 1; UMUM 2). Dibayar seluruhnya di bulan bonus (Desember), jadi tidak ada pembayaran di horizon ini dan saldonya terus bertambah.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (di masukan ini batas hanya untuk Kesehatan 12 juta dan JP 10 juta). Dasar iuran tidak termasuk lembur. Iuran atas upah harian dan premi tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan premi kedua engine bulan itu, hanya LANGSUNG) × hari gaji belum dibayar (4) ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor (12) ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57† Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diisi langsung (25 juta). Seluruhnya disajikan di beban umum (tidak dialokasi ke engine) dan bersifat nonkas. Pembayaran pesangon (Februari 40 juta) mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik; Maret 15 juta) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian kedua engine (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG: 55% ke upah operator fasilitas (K-33), 45% ke upah awak (K-133);
- TIDAK_LANGSUNG: 55% ke pool 1 E5 (K-29), 45% ke pool 1 E6 (K-129);
- STAF_PABRIK: 55% ke pool 2 E5, 45% ke pool 2 E6;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap (register lapis umum)

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini alat berat baru dibelanjakan Januari (2,4 miliar) dan Februari (1,2 miliar) dan siap pakai Maret: saldo AdP 2,4 miliar; 3,6 miliar; nol. Pembelian truk lewat engine **bukan** bagian pos ini (K-124).
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Contoh: sel penimbunan 60 miliar ÷ 120 = 500.000.000; insinerator (36 − 1,2 miliar) ÷ 180 = 193.333.333; alat berat baru (3,6 − 0,2 miliar) ÷ 96 = 35.416.667 mulai Maret. Sel penimbunan disusutkan menurut waktu, **bukan** menurut volume terpakai. Penyusutan per tujuan:
- PABRIK (sel penimbunan, insinerator, alat berat baru) dibagi 55 : 45 ke pool 3 kedua engine (K-29, K-129), **bukan** menurut pemakai asetnya;
- JUAL (kendaraan operasional) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset register.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Tanpa PPN keluaran. Di masukan ini kendaraan operasional dilepas Maret dengan hasil 550 juta (nilai buku akhir Februari 483.333.333; laba 66.666.667). Pelepasan truk diatur di K-125, dengan aturan yang berbeda.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi, kas dibatasi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini satu sewa, ekskavator (tujuan **PABRIK**): mulai Februari, 45 juta per bulan untuk 24 bulan, diskonto 12% setahun. Pembayaran diisi untuk Februari dan Maret saja; nilai kini memakai pembayaran bulan mulai sepanjang masa sewa.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar (di masukan ini 965.511.951).
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (Maret 9.205.120); liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa (40.229.665 per bulan), mulai bulan mulai sewa. Penyusutannya masuk pool 3 **kedua** engine, 55 : 45.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (12 bulan), mulai bulan pembayaran. Saldo pembuka diamortisasi mulai Januari sebesar saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila kosong; berhenti saat habis. Di masukan ini sisa masa kosong: 120 juta ÷ 12 = 10 juta, ditambah pembayaran Januari 480 juta ÷ 12 = 40 juta, jadi amortisasi 50 juta setiap bulan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL (kosong).

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai E5, K-38 + overhead tunai E6, K-138) bulan itu × hari akrual (6) ÷ hari kalender. Uang jalan (K-120), pembelian bahan dan input armada, beban penjualan, upah harian, docking, pembelian truk, dan pekerjaan penutupan tidak masuk dasar akrual. Akrual tanpa PPN. Saldo pembuka akrual dipakai apa adanya dari masukan dan tidak dihitung ulang, jadi perubahan saldo Januari, dan karena itu kas Januari, bisa memuat penyesuaian sekali. Hari akrual (sebelum faktur) dan hari utang lain-lain (sesudah faktur, K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67† Provisi umum.** Beban provisi (Februari 60 juta) disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi (Maret 25 juta) mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian. Terpisah dari provisi penutupan (K-19c).
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68† Kas dibatasi (dana jaminan reklamasi) dan derivatif.** Saldo kas dibatasi diisi langsung sebagai saldo akhir bulan (1,95; 2,00; 2,05 miliar; pembuka 1,90 miliar). Ia **bukan** bagian kas dan setara kas dan **bukan** modal kerja; ia pos tersendiri dalam jumlah aset (K-102). Kenaikannya (50 juta per bulan) adalah pengeluaran arus kas **investasi** (K-103). Tidak ada bunga atau laba rugi dari saldo ini. Derivatif tidak dipakai.
Input: L1.12.KAS_DIBATASI_LAIN; kosong: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG.
Saldo awal: L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver. Bila kas itu di bawah kas minimum (3 miliar), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon 10 miliar − saldo revolver akhir bulan lalu). Bila di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70. Di masukan ini saldo revolver nol sampai Februari (kas sebelum revolver 5.897.256.743 dan 3.685.100.071). Di Maret kas sebelum revolver 1.798.943.844, jadi ditarik 1.201.056.156 dan kas akhir tepat 3.000.000.000; penarikan itu belum berbunga di Maret.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72† Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu. Di masukan ini dividen 2 miliar dibayar Maret; tidak ada setoran modal.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Dasar per kanal = (pendapatan neto kanal, K-16 − uang muka diperhitungkan + uang muka diterima, K-18) × porsi kena PPN kanal itu (di masukan ini 1 untuk ketiganya). PPN keluaran = jumlah dasar × 11%. Januari: (3.013.216.400 + 3.615.578.000 + 1.080.000.000) × 0,11 = 847.967.384. Tidak kena PPN keluaran: pungutan titipan, uang jaminan (diterima maupun dipotong), klaim asuransi, dan pelepasan aset atau truk.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. PPN masukan = dasar × 11% × porsi yang dapat dikreditkan (90%; satu porsi untuk semua jenis pembelian). Dasar = jumlah dari:
1. pembelian bahan olah (K-26) dan input armada (K-118);
2. **dasar pembelian non-bahan** = beban umum tunai (K-45) + overhead tunai E5 (K-38) + overhead tunai E6 (K-138) + pengiriman lapis umum (nol) + promosi + listing (nol) + beban penjualan khusus engine (K-13);
3. belanja modal register (K-61);
4. pekerjaan penutupan dibayar (K-19c);
5. docking dibayar dan pembelian truk (K-126).

Butir 4 dan 5 **tidak** termasuk angka "pembelian non-bahan kena PPN" di pos laporan; angka itu hanya butir 2.
Tidak masuk dasar: uang jalan (dibayar tunai lewat kasbon, K-120), gaji, upah, BPJS, komisi, sanksi, uang jaminan, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan, penyisihan, akresi, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif). Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldo 319.192.448; **−22.094.957** (karena pembelian truk dan alat berat); 511.057.336. Setoran 450.000.000; 319.192.448; nol.

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (kosong). PPh tahun berjalan = max(0; penghasilan kena pajak) × 22%. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruhnya). Koreksi fiskal (25 juta per bulan) menambah penghasilan kena pajak; hanya angka yang diisi inilah koreksinya, sanksi lingkungan tidak ditambahkan otomatis.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL (kosong).

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (300 juta per bulan) dan pelunasan PPh 29 (Maret 450 juta) dibayar tunai. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Di masukan ini 498.700.965; 270.105.424; **−80.402.814** (lebih bayar). Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi langsung. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi. Di masukan ini saldonya aset dan **naik** setiap bulan, jadi hasilnya manfaat: −10, −10, −15 juta (menambah laba bersih).
Input: L1.13.PAJAK_TANGGUHAN_SALDO.
Saldo awal: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-62 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = (pendapatan neto kanal, K-16 − uang muka diperhitungkan, K-18) × (1 + porsi kena PPN × 11%) × hari piutang (umum 45, berbahaya 30, material 14) ÷ hari kalender. Uang muka **diterima** tidak ditambahkan di sini walaupun ada di dasar PPN. Pungutan titipan tidak ditambahkan dan aset kontrak tidak dikurangkan. Hari piutang boleh melebihi satu bulan; saldo tidak dibatasi. Cadangan kerugian per kanal = saldo piutang (termasuk PPN) × persen cadangan (2%; 1%; 0,5%). Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (di beban penjualan, nonkas; negatif di Februari).
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per kanal.

**K-91† Utang usaha.** Saldo = nilai pembelian bahan olah dan input armada bulan itu (K-26, K-118) × (1 + 11% × 90%) × hari utang bahan (30) ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain.** Saldo = dasar pembelian non-bahan (K-81 butir 2) × (1 + 11% × 90%) × hari utang lain (25) ÷ hari kalender. Uang jalan (K-120), belanja modal, docking, pembelian truk, dan pekerjaan penutupan tidak menimbulkan utang. Saldo pembuka utang lain-lain dipakai apa adanya dari masukan dan tidak dihitung ulang, jadi perubahan saldo Januari, dan karena itu kas Januari, bisa memuat penyesuaian sekali.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka lapis umum dan talangan.** Uang muka pelanggan lapis umum, uang muka pemasok, dan dana talangan kosong (nol). Uang muka pelanggan yang hidup ada di engine (K-18).
Input (kosong): L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK, L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN.

**K-94† Persediaan di neraca.** Saldo Rp kedua bahan olah (K-27) + BBM serta ban dan pelumas (K-119): 296.793.999; 456.719.649; 416.973.110.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset kontrak (K-19a) + kasbon (K-120) + piutang klaim (K-122) + biaya dibayar di muka (K-65). PPN lebih bayar, PPh lebih bayar, dan kas dibatasi **tidak** masuk sini.

**K-96† Liabilitas modal kerja.** Utang usaha (K-91) + utang lain-lain (K-92) + akrual (K-66) + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja (K-57) + utang PPh badan (**bertanda**, K-84) + saldo PPN (**bertanda**, K-82) + provisi umum (K-67) + liabilitas operasi lain E5: uang muka pelanggan (K-18), uang jaminan (K-19), pungutan titipan (K-19b), dan **provisi penutupan** (K-19c). Saldo lebih bayar masuk sebagai angka negatif.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16): 7.281.994.400; 5.857.202.200; 8.086.133.200
- − Beban pokok penjualan = beban pokok E5 (K-37) + beban pokok E6 (K-137)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + laba (rugi) pelepasan truk (K-125) + uang jaminan dipotong (K-19) + klaim asuransi pulih (K-122) + input lain-lain − beban provisi umum (K-67) − sanksi (K-19d). Di masukan ini nol; −151.000.000; −133.333.333
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa + **akresi provisi penutupan** (K-19c) − pendapatan bunga
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset register + penyusutan aset hak guna + amortisasi docking (K-123) + penyusutan truk (K-124), yaitu **seluruh** penyusutan bulan itu (884.166.667; 953.562.998; 983.146.331). EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka, penyisihan, dan akresi bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset register + aset dalam penyelesaian + aset hak guna + aset tetap kelolaan engine (K-126) + saldo pajak tangguhan neto (**bertanda**, K-85) + kas dibatasi (K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan (di sini manfaat, jadi mengurangi)
  - − laba pelepasan aset register (K-63)
  - − laba pelepasan truk (K-125; di Maret rugi, jadi **menambah** 200 juta)
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja (nonkas, menaikkan liabilitas tanpa lewat laba; Maret 15 juta)

  Karena itu bunga, pajak, sanksi, uang muka, uang jaminan, pungutan, pekerjaan penutupan, dan seluruh PPN (termasuk atas belanja modal dan truk) berada di operasi.
- **Investasi** = hasil pelepasan aset register + hasil pelepasan truk − belanja modal register − docking dibayar − pembelian truk (semua tanpa PPN) − kenaikan kas dibatasi (K-68). Di masukan ini −2.450.000.000; −4.050.000.000; 470.000.000.
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih.

**K-104† Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = K-81 butir 2 saja.
- Saldo PPN dan utang PPh = saldo bertanda di K-82 dan K-84.
- OCI pengukuran kembali = − pengukuran kembali imbalan kerja (K-57); OCI lindung nilai nol.

---

## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk, dan ditulis untuk semua anggota dimensinya; yang tidak berisi bernilai nol. Pos bernama sama di E5 dan E6 adalah pos berbeda.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E5.TERJUAL | Ton **terolah** per jalur × kanal (K-21) = ton diterima × (1 − porsi ditolak), dibatasi kapasitas; **tidak** memuat minimum tagih. |
| L2.E5.TAGIH | Ton **ditagih** per jalur × kanal (K-22) = yang lebih besar antara ton terolah dan minimum tagih. |
| L2.E5.PDPT_KOTOR | Pendapatan kotor tonase (K-10) = ton ditagih × tarif; sebelum potongan dan klaim; **tidak** termasuk retainer, surcharge, pungutan titipan, dan PPN. |
| L2.E5.KLAIM | Tagihan disengketakan (K-12) = (kotor − potongan) × persen; **tidak** termasuk potongan; angka positif. |
| L2.E5.PDPT_LAYANAN | Pendapatan retainer dan surcharge per komponen × kanal (K-15) = ton **terolah** × intensitas × tarif; **tidak** termasuk pendapatan tonase. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto kanal (K-16) = tonase neto kedua jalur + retainer + surcharge; **belum** dikurangi uang muka diperhitungkan dan komisi; tanpa pungutan titipan. |
| L2.E5.DIAKUI_MUKA | Uang muka yang diperhitungkan (K-18) = bagian bulan itu dari penerimaan sejak Januari 2027; **tidak** memuat saldo pembuka; bukan pendapatan tambahan. |
| L2.E5.SALDO_MUKA | Saldo uang muka pelanggan akhir bulan (K-18); **termasuk** saldo pembuka yang tidak pernah berkurang; **tidak** termasuk uang jaminan. |
| L2.E5.PUNGUT | Pungutan titipan bulan itu (K-19b) = 2% × (kotor − potongan); klaim, retainer, dan surcharge **tidak** memengaruhinya; bukan setorannya. |
| L2.E5.ASET_KONTRAK | Aset kontrak akhir bulan (K-19a), dari pendapatan neto **tonase**; **tanpa** retainer, surcharge, dan PPN. |
| L2.E5.BELI_UNIT | Jumlah bahan olah dibeli per bahan (K-26); satuan bahan, bukan rupiah. |
| L2.E5.HARGA_RATA | Harga rata-rata tertimbang bahan olah (K-27), dari saldo lalu + pembelian; **bukan** harga beli bulan itu. |
| L2.E5.ENERGI_T | Energi langsung per jalur (K-28), sudah × indeks inflasi; **tidak** termasuk pool listrik fasilitas dan solar alat berat. |
| L2.E5.UPAH_VARIABEL | Upah harian E5 (K-52) = jam orang jalur sortir × tarif jam × indeks upah; **tidak** termasuk upah harian dan premi E6, gaji bulanan, dan jalur timbun; sebelum porsi bersama. |
| L2.E5.UPAH_T | Upah operator per jalur (K-33) = 55% × **seluruh** biaya SDM LANGSUNG (termasuk upah harian kedua engine, THR, bonus, BPJS); **tidak** termasuk TIDAK_LANGSUNG dan STAF_PABRIK. |
| L2.E5.OKUPANSI_TOTAL | Ton terolah kedua jalur ÷ kapasitas kedua jalur (K-21); **tidak** memakai ton ditagih. |
| L2.E5.IDLE | Beban kapasitas menganggur E5 (K-31) = bagian tetap pool dasar yang tidak terserap; **tidak** termasuk bagian bertarif, upah operator, penyisihan, dan beban menganggur E6. |
| L2.E5.OVH_T | Overhead per jalur (K-32) = alokasi (variabel + tetap terserap) sepuluh pool **+** bagian mengikuti kegiatan; **tidak** termasuk upah operator, energi langsung, dan beban menganggur. |
| L2.E5.HPP_T | Beban pokok per jalur (K-34) = bahan + upah operator + energi langsung + overhead; **tidak** termasuk beban menganggur, penyisihan penutupan, dan biaya angkut E6. |
| L2.E5.SALDO_PROVISI | Saldo provisi per kewajiban (K-19c); hanya penutupan lahan urug berisi; **tidak** termasuk provisi umum K-67 dan sanksi. |
| L3.OPS62.TON_TIMBUN | Ton ditimbun (K-19c butir 1) = 60% ton terolah jalur timbun + 30% ton terolah jalur sortir, semua kanal; **bukan** dari ton ditagih. |
| L3.OPS62.PENYISIHAN_BULAN | Penyisihan penutupan bulan itu (K-19c butir 3); **tidak** termasuk akresi. |
| L3.OPS62.TRIP_ANGKUT | Trip per truk × kanal (K-150), dari ton **ditagih**; **termasuk** trip yang diserahkan ke pihak ketiga; sebelum skenario volume. |
| L3.OPS62.HPP_PER_TON | (Beban pokok E5, K-37 + beban pokok E6, K-137) ÷ ton jasa. Ton jasa = ton **ditagih** kanal umum dan berbahaya di kedua jalur; ton material **tidak** ikut pembagi, walaupun biayanya ikut pembilang. |
| L3.OPS62.HARI_PIUTANG | Hari piutang gabungan = jumlah piutang usaha bruto ketiga kanal akhir bulan (K-90; **termasuk** PPN, sebelum cadangan) × hari kalender ÷ (pendapatan jasa + pendapatan material). Kedua pendapatan itu pos memo di O.3: pendapatan kotor tonase ketiga kanal + retainer dan surcharge, **sebelum** potongan dan klaim, tanpa PPN. Aset kontrak **tidak** ikut pembilang; uang muka diperhitungkan sudah mengurangi piutang (K-90) tetapi **tidak** mengurangi pembagi. |
| L2.E6.VOL_SENDIRI | Trip dilayani truk sendiri (K-110) = trip × (1 − porsi subkontrak). |
| L2.E6.SEWA_VENDOR | Beban angkutan pihak ketiga per kelas (K-120) = trip pihak ketiga × tarif; tidak diindeks. |
| L2.E6.UNIT_HARI_SIAP | Unit-hari siap per kelas (K-111) = truk tersedia (akhir **bulan lalu**) × hari siap. |
| L2.E6.JARAK_TOTAL | Km total per kelas (K-113) = km bermuatan ÷ (1 − porsi km kosong); **termasuk** km kosong; **tidak** termasuk trip pihak ketiga. |
| L2.E6.SALDO_BAHAN | Saldo Rp akhir per input armada (K-119); **tidak** termasuk PPN, kasbon, dan bahan olah E5. |
| L2.E6.BEBAN_SERVIS | Servis per kelas (K-121), sudah × indeks inflasi; **tidak** termasuk ban dan pelumas, perbaikan darurat, docking, dan pool pemeliharaan. |
| L2.E6.UPAH_VARIABEL | Upah harian dan premi awak E6 (K-52), sudah × indeks upah; **tidak** termasuk upah harian sortir E5, gaji bulanan, dan uang jalan; sebelum porsi bersama. |
| L2.E6.UTIL_ARMADA | Unit-hari terpakai ÷ unit-hari siap (K-112); **tidak** memuat trip pihak ketiga. |
| L2.E6.IDLE | Beban kapasitas menganggur E6 (K-131); **tidak** termasuk bagian bertarif, upah awak, penyusutan truk, dan beban menganggur E5. |
| L2.E6.OVH_ARMADA | Overhead per kelas (K-132) = alokasi sembilan pool + bagian bertarif; **tidak** termasuk upah awak, servis, penyusutan truk, docking, dan beban menganggur. |
| L2.E6.DOCKING_AMORT | Amortisasi docking per kelas (K-123) = pengeluaran baru + saldo pembuka. |
| L2.E6.PENY_UNIT | Penyusutan truk kelolaan engine per kelas (K-124) = saldo pembuka + pembelian baru; **tidak** termasuk truk yang dilepas sejak bulan lepas, amortisasi docking, dan penyusutan register lapis umum. |
| L2.E6.ASET_UNIT_SALDO | Nilai buku truk per kelas akhir bulan (K-124), setelah pembelian, penyusutan, dan nilai buku yang dilepas; **tidak** termasuk saldo docking. |
| L2.E6.LABA_LEPAS | Laba (rugi negatif) pelepasan truk (K-125); **tidak** termasuk pelepasan aset register (K-63). |
| L2.E6.HPP | Beban pokok per kelas truk (K-137), semua komponennya; **tidak** termasuk beban kapasitas menganggur. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. Akun neraca = saldo akhir bulan (aset debit positif, liabilitas dan ekuitas kredit negatif). Beban dicatat **menurut sifat** dan **sebelum** dibagi ke engine: gaji operator dan awak di akun SDM, penyusutan register di PENY. Tidak ada eliminasi antar-engine.

Kontrol TB: jumlah semua akun neraca = 0, dan jumlah akun laba rugi **tanpa IDLE** = − laba bersih kumulatif. Bila IDLE ikut dijumlah, selisihnya tepat sebesar saldo IDLE, karena IDLE mencatat ulang bagian overhead yang tidak terserap, yang biayanya sudah ada di akun sifatnya, dan belum punya akun lawan. IDLE satu-satunya akun seperti itu di paket ini.

| Akun | Engine | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E5 | pendapatan kotor tonase semua kanal (K-10); kredit |
| K5_PDPT_LAYANAN | E5 | retainer dan surcharge (K-15); kredit |
| POTONGAN, KLAIM | E5 | K-11, K-12; debit |
| HPP | E5 | biaya pemakaian kedua bahan olah di kedua jalur: pemakaian (K-24) × harga rata-rata (K-27); debit. **Hanya bahan**: upah operator, energi, overhead, penyisihan penutupan, dan seluruh biaya armada E6 tidak ada di sini (BBM, ban, dan pelumas di ARM_BBM dan ARM_BAHAN_AWAT). Lawannya PERS_BAHAN |
| ENERGI | E5 | energi langsung kedua jalur (K-28) |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT | E5 | pool 4, 5, 6: bagian dasar **+** bagian mengikuti kegiatan (K-29a), penuh sebelum faktor serap |
| K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | E5 | pool 7 sampai 10 (K-29) |
| K17_BEBAN_PEML_PERIODIK | E5 | penyisihan penutupan (K-19c butir 3) |
| K17_BEBAN_AKRESI_PROVISI | E5 | akresi provisi penutupan (K-19c butir 4) |
| K17_BEBAN_DENDA | E5 | sanksi lingkungan (K-19d) |
| ARM_BBM, ARM_BAHAN_AWAT | E6 | beban BBM; beban ban dan pelumas (K-119) |
| ARM_SERVIS, ARM_DARURAT | E6 | K-121; perbaikan darurat bruto (K-122) |
| ARM_UJ, ARM_RUTE, ARM_SEWA_VENDOR | E6 | uang jalan (dibayar tunai lewat kasbon, tidak ada di AKRUAL, UTANG_LAIN, dan PPN_MASUK); tol dan retribusi; angkutan pihak ketiga (K-120) |
| ARM_AMORT_DOCKING, ARM_PENY_UNIT | E6 | K-123; K-124 |
| ARM_PDPT_KLAIM | E6 | klaim asuransi yang pulih (K-122); kredit |
| OVH_ARM_ASURANSI, OVH_ARM_IZIN, OVH_ARM_TELEMATIKA, OVH_ARM_RT | E6 | pool 4, 5, 7, 9 (K-129) |
| OVH_ARM_BENGKEL, OVH_ARM_UTILITAS | E6 | pool 6 dan 8: bagian dasar **+** bagian bertarif (K-129a) |
| IDLE | E5 + E6 | beban kapasitas menganggur **kedua** engine (K-31, K-131); hanya Februari berisi, 67.753.928 |
| JUAL_KHUSUS | E5 | beban penjualan khusus engine (K-13) |
| LABA_JUAL_ASET | umum + E6 | − (laba pelepasan aset register K-63 + laba (rugi) pelepasan truk K-125); Maret debit 133.333.333 |
| LAIN_LAIN | umum + E5 | − (input lain-lain + uang jaminan dipotong, K-19); kredit |
| GAJI_POKOK | umum | gaji bulanan termasuk tunjangan dan lembur, kelima kelompok (K-51); tanpa upah harian |
| UPAH_HARIAN | E5 + E6 | upah harian sortir + upah harian dan premi awak (K-52) |
| THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | umum | beban akrual kelima kelompok (K-53 sampai K-55), bukan pembayarannya |
| IMBALAN | umum | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| KOMISI, PROMOSI | umum | K-41, K-42 |
| CKPN_BEBAN | umum | beban kerugian piutang (K-90) |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_IZIN, GA_ASURANSI, GA_TI, GA_BANK | umum | beban umum tunai yang diisi (K-45); GA_PEML_KANTOR, GA_REPRESENTASI, GA_SUMBANGAN, dan GA_LAIN_UMUM nol |
| JASA_MANAJEMEN | umum | alokasi biaya bersama antarentitas (K-45) |
| AMORT_PREPAID | umum | K-65 |
| PENY, PENY_ROU | umum | penyusutan register semua tujuan (K-62), tanpa truk dan docking; penyusutan aset hak guna (K-64) |
| BUNGA_BANK, BUNGA_SEWA | umum | bunga pinjaman (K-70); bunga sewa (K-64) |
| PDPT_BUNGA | umum | input bulanan (K-100); kredit |
| PROVISI_BEBAN | umum | beban provisi umum (K-67) |
| PAJAK_KINI, PAJAK_TANGGUHAN | umum | K-83, K-85 (pajak tangguhan kredit) |
| PPN_MASUK, PPH25 | umum | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) dan jumlah PPh 25 dibayar sejak Januari; debit |
| UTANG_PPN | umum | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| UTANG_PPH | umum | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| SALDO_LABA | umum | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| PERS_BAHAN | E5 | saldo bahan olah (K-27) |
| K5_ASET_KONTRAK | E5 | K-19a |
| UM_JUAL | E5 | − saldo uang muka pelanggan engine (K-18); uang muka lapis umum nol |
| K5_JAMINAN, K5_UTANG_PUNGUT | E5 | − uang jaminan (K-19); − pungutan titipan (K-19b) |
| K17_PROVISI_PEML | E5 | − saldo provisi penutupan (K-19c); nama akunnya "pemeliharaan besar konsesi" |
| ARM_PERS_OPS, ARM_UM_OPS, ARM_PIUTANG_KLAIM | E6 | persediaan BBM, ban dan pelumas (K-119); kasbon (K-120); piutang klaim (K-122) |
| ARM_DOCKING, ARM_ASET_UNIT | E6 | saldo docking (K-123); nilai buku truk (K-124), neto tanpa akun akumulasi |
| ASET_TETAP, AKUM, ADP | umum | register: harga perolehan, akumulasi penyusutan (kredit), aset dalam penyelesaian |
| KAS_DIBATASI_LAIN | umum | K-68 |
| akun neraca lain yang berisi | umum | saldo pos itu: KAS, PIUTANG (bruto), CKPN (kredit), PREPAID, ROU, ASET_PAJAK_TANGGUHAN (bertanda), UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI (umum saja), UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI |
| akun yang nol di ketiga bulan | E5 | VARIANS, KAPITALISASI_BUNGA (pengurang beban bunga, kredit; tidak ada bunga yang dikapitalisasi ke hak konsesi), K5_INSENTIF_TANGGUH, K5_ASET_SEWA_GL, K5_PROP_INV, K17_HAK_KONSESI, K17_PIUT_KONSESI, K17_PIUT_KOMPENSASI, K17_ASET_KONTEN, K17_UTANG_KONTRAKTOR, K17_LIAB_KONSESI, K17_UTANG_PEMBERI, K17_PDPT_KONSTRUKSI, K17_PDPT_KOMPENSASI, K17_PDPT_BUNGA_EFEKTIF, K17_BEBAN_KONSTRUKSI, K17_BEBAN_AMORT_HAK, K17_BEBAN_BAGI_HASIL, K17_BEBAN_LAYANAN_BAYAR, K17_BEBAN_AMORT_KONTEN, K17_BEBAN_TURUN_KONTEN, K17_BEBAN_AKRESI_LIAB (K-17) |
| akun yang nol di ketiga bulan | E6 | ARM_PDPT_DASAR, ARM_PDPT_TAMBAHAN, ARM_PDPT_LEWAT, ARM_TANGANI, ARM_INPUT_LAIN |
| akun yang nol di ketiga bulan | umum | KIRIM, LISTING, UM_BELI, PIUTANG_TALANGAN, PPH_FINAL, UTANG_PPH_FINAL, SELISIH_KURS, DERIVATIF, DERIVATIF_LR |

Beban pokok laporan (K-100) tersebar di akun sifat di atas dan akun HPP (bahan olah saja); tidak ada akun yang memuat jumlahnya.

### O.3 Pos memo yang tidak memengaruhi laporan

Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** tarif neto, pendapatan, biaya, dan margin per ton tersedia dan terjual per jalur; kebutuhan operator; kapasitas trip, km kosong, unit-hari menganggur; langkah antara penyusutan truk (porsi unit dilepas, harga perolehan pembelian yang ikut dilepas dan yang masih dimiliki, dasar penyusutan; K-124); pendapatan, beban pokok, dan margin per trip dan per unit-hari armada (pendapatannya nol, jadi marginnya negatif sebesar beban pokok); bagian variabel beban pokok; dan semua cek.

**Memo lapis khusus** (per bulan; semua angka per ton memakai pembagi ton jasa seperti di O.1):
- Pendapatan jasa = pendapatan kotor tonase kanal umum dan berbahaya + retainer dan surcharge, **sebelum** potongan dan klaim (6.402.987.500; 5.045.972.500; 7.113.352.500). Pendapatan material = pendapatan kotor tonase kanal material. Jumlahnya lebih besar dari pendapatan bersih K-100; jangan memakainya sebagai pendapatan laporan. Laba kotor per ton memakai angka kotor ini.
- Amortisasi kapasitas lahan urug = nilai buku **semua** aset register × volume sel terpakai ÷ kapasitas urug; tidak masuk laba rugi. "Aset sel" menjumlah nilai buku semua aset register dan AdP, bukan hanya sel.
- Hari piutang memakai jumlah kedua pendapatan di atas sebagai pembagi; pos ini masuk `POS-RINCI.csv` dan didefinisikan di O.1.
- Persediaan material pulihan nol. Penjumlah ulang beban per sifat (BBM, kru, olah, perbaikan, penyusutan) tidak menyambung penuh ke beban pokok laporan.

**Pembanding aktual** kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Input (kosong pada bulan BP): L3.OPS62.TON_TIMBANG, L3.OPS62.PDPT_JASA_GL, L3.OPS62.M3_SURVEI, L3.OPS62.BBM_PEMASOK, L3.OPS62.TON_MANIFEST_BERBAHAYA, L3.OPS62.PROVISI_GL, L2.E6.UNIT_REGISTER, L2.E6.PAKAI_GL, L2.E6.ASET_UNIT_GL, L2.E6.HARI_JALAN_AKTUAL.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota).

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1, E5, E6 | `jasa limbah umum`, `jasa limbah industri berbahaya`, `material pulihan dan energi` | satu daftar dipakai bersama (K-156) |
| jalur `t` | E5 | `jalur penimbunan dan insinerasi` (`L2.E5.BASIS_UPAH=BULANAN`), `jalur sortir dan daur ulang` (`L2.E5.BASIS_UPAH=JAM`) | K-10 sampai K-34; nama dirujuk K-19c, wajib persis |
| komponen layanan `q` | E5 | `retainer bulanan pelanggan`, `surcharge limbah khusus` | K-15, K-23 |
| bahan olah `m` | E5 | `bahan kimia pengolahan`, `solar alat berat` | K-24 sampai K-27 |
| energi `j` | E5 | `listrik proses` | K-28 |
| kewajiban `o` | E5 | `penutupan lahan urug`, `sanksi lingkungan` | K-19c, K-19d; nama wajib persis |
| judul `w` | E5 | tidak ada anggota | K-17 |
| pool `g` | E5 | `SDM tidak langsung`, `staf operasi`, `penyusutan aset operasi`, `listrik fasilitas`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan bangunan`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi operasi` | **wajib sepuluh, berurutan** seperti tabel K-29 |
| truk `v` | E6 | `truk angkut limbah umum`, `truk khusus limbah berbahaya` | K-110 sampai K-137 |
| input armada `m` | E6 | `BBM`, `ban dan pelumas` | K-117 sampai K-119; nama wajib persis |
| pool `g` | E6 | `sdm tidak langsung`, `staf armada`, `penyusutan armada`, `asuransi armada`, `izin dan uji berkala`, `pemeliharaan pool`, `telematika`, `utilitas pool`, `rumah tangga pool` | **wajib sembilan, berurutan** seperti tabel K-129 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `sel penimbunan dan lahan urug`, `insinerator dan instalasi olah`, `alat berat baru` (ketiganya `PABRIK`), `kendaraan operasional` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `ekskavator sewa` (`L1.12.TUJUAN_SEWA=PABRIK`) | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL, L2.E5.KONSESI, L2.E6.ARMADA, L2.E6.KANAL, L2.E6.BAHAN_OPS, L2.E6.POOL, L3.OPS62.UNIT_TIPE, L3.OPS62.KANAL_E5, L3.OPS62.KANAL_E6, L3.OPS62.LAYANAN, L3.OPS62.BAHAN_E5, L3.OPS62.ARMADA, L3.OPS62.BAHAN_E6, L3.OPS62.KONSESI (semuanya lewat `anggota.csv`).

Isian teks lain: status `BP`; kelompok input armada `BBM` dan `PERAWATAN`; tanggal perolehan, bulan siap, bulan lepas, dan bulan mulai sewa (`YYYY-MM`).

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol):
- bernilai nol di masukan ini: muatan per trip untuk pasangan truk × kanal yang tidak diisi (tripnya nol);
- tidak nol di masukan ini: unit kelolaan bulan lalu (porsi unit dilepas K-124 dan nilai buku per unit K-125), jumlah ton diminta dan kapasitas per jalur (K-21), jumlah kapasitas kedua jalur, stok lalu + jumlah dibeli tiap bahan dan input (K-27, K-119), jumlah basis tiap pool kedua engine, kepadatan dan kapasitas urug (K-19c), 1 − porsi km kosong (K-113), trip per truk per hari, jumlah unit-hari siap (K-112), ton jasa (O.1), dan jumlah pendapatan jasa dan material (hari piutang, O.1).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan); semuanya tidak nol di masukan ini: jumlah jam orang kedua jalur (K-33), jumlah kebutuhan awak kedua kelas (K-133), utilisasi normal kedua engine (K-31, K-131), masa uang muka kanal yang punya uang muka, interval docking dan umur unit baru yang punya pengeluaran, umur aset, masa sewa, masa manfaat biaya dibayar di muka, dan hari kalender (bulan itu, dan bulan lalu untuk piutang klaim K-122).
