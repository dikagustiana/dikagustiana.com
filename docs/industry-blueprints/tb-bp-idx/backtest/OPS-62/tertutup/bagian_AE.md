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

[[K-02]]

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

