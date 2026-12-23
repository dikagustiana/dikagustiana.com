**K-01 Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan volume konsultasi: **jam** untuk jam konsultasi, **unit** untuk perangkat keras dan lisensi; satuan item proyek: **hari orang**. Penjumlahan lintas satuan (volume jual per kanal, unit dikerjakan untuk pool 6) menjumlahkan apa adanya. Orang, jam, unit, dan hari orang boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif jam, harga jual dan beli, nilai kontrak, termin, harga subkontraktor, dan tarif sewa adalah nilai **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, utang lain-lain, akrual, utang gaji, utang BPJS, pekerjaan belum ditagih, uang muka perjalanan). Yang tidak diisi di `saldo_awal.csv` bersaldo pembuka nol.

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (11, 9, 9), jadi 20, 19, dan 22 hari. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan. Hari kerja dipakai untuk jam tersedia orang dan lingkungan kerja (K-10, K-11, K-125). Semua saldo berbasis hari (piutang, utang, akrual, stok, pekerjaan belum ditagih) memakai hari **kalender**.
Input: L1.1.HARI_LIBUR.

**K-06 Status bulan.** Semua bulan berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians kedua engine (K-36, K-136) dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07 Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Di masukan ini indeks inflasi 1,003; 1,007012; 1,010033036 dan indeks upah 1,07 di ketiga bulan. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: beban umum dasar (K-45), promosi dasar (K-42), pool tunai dasar dan tarif pool kedua engine (K-29, K-29a, K-129, K-129a), biaya perjalanan (K-26), dan subkontraktor **konsultasi** (K-27).
- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam tenaga lepas (K-52).
- Tidak diindeks (nilai nominal bulan itu): tarif jam dan harga jual, harga beli perangkat, lisensi, dan cloud; anggaran proyek; harga subkontraktor **proyek**; tarif sewa kapasitas; biaya langsung lain; overhead keterlambatan dan biaya transisi; beban penjualan engine; listing; ongkos kirim; penagihan di muka; biaya bersama; imbalan kerja; sewa; angsuran; dan pos lain yang diisi per bulan.

Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08 Skenario.** Semua input skenario kosong di masukan ini (faktor 1). Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume ditagih konsultasi, tidak termasuk jam tanpa tagihan (K-12), dan bagian volume terpasang proyek dari porsi penyelesaian, tidak termasuk VO (K-113) (SKEN_VOL); harga pengakuan konsultasi (K-13) (SKEN_HARGA; nilai kontrak proyek yang diisi langsung **tidak** terkena); harga beli perangkat, lisensi, dan cloud (K-24, K-121) (SKEN_BAHAN); pool utilitas kedua engine, bagian dasar dan bagian bertarif (K-29, K-29a, K-129, K-129a) (SKEN_ENERGI); dasar upah bulanan dan upah harian (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Tidak ada pembelian valas di kedua engine (K-17, K-117). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; di masukan ini seluruhnya kosong, jadi selisih kurs nol.
Input (kosong): L1.1.KURS, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

**K-40 Pengiriman.** Volume jual kanal (K-12 butir 2, jumlah atas lini) × ongkos kirim per unit kanal itu. Hanya kanal `perangkat dan lisensi pihak ketiga` yang berisi (75.000 per unit), dan volumenya menjumlahkan unit perangkat **dan** unit lisensi: (20 + 300) × 75.000 = 24.000.000 di Januari. Volume memuat porsi agen. Tidak diindeks; masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tidak masuk akrual.
Input: L1.8.KIRIM_UNIT.

**K-41 Komisi.** Pendapatan neto kanal **sebelum** eliminasi internal (K-16) × persen komisi kanal itu: `jam orang (T&M)` 1%, `perangkat dan lisensi pihak ketiga` 2%, kanal proyek kosong. Komisi jam orang karena itu juga dihitung atas 10% penjualan ke proyek; penagihan ulang perjalanan bukan dasarnya. Dibayar tunai di bulan yang sama, tanpa PPN masukan, tanpa utang, dan tanpa akrual.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi (40 juta) × indeks inflasi. Masuk dasar PPN masukan (K-81) dan utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan (4 juta di `perangkat dan lisensi pihak ketiga`), tidak diindeks. Masuk dasar PPN masukan dan utang lain-lain, tidak masuk akrual.
Input: L1.8.LISTING.

**K-44 Isi beban penjualan.** Pengiriman (K-40) + komisi (K-41) + promosi (K-42) + listing (K-43) + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (hanya kendaraan pemasaran, Januari dan Februari) + beban kerugian piutang (K-90; boleh negatif) + beban penjualan engine (K-18 konsultasi + K-118 proyek). Beban penjualan engine masuk dasar PPN masukan dan utang lain-lain, tidak masuk akrual.

**K-45 Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi. Di masukan ini ada dua departemen dan tujuh pos yang berisi: sewa kantor 60 juta, listrik dan air 15 juta, telepon dan internet 20 juta, ATK 5 juta, jasa profesional 35 juta, TI 25 + 10 juta, administrasi bank 3 juta; jumlah dasarnya 173 juta per bulan. Semuanya masuk dasar PPN masukan, akrual, dan utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM (peralatan kantor).
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (20 juta × 25% = 5 juta per bulan). Tidak diindeks, dibayar tunai di bulan yang sama, tidak kena PPN, dan tidak masuk akrual maupun utang. Ini berbeda dari pembagian biaya bersama kedua engine (K-143).

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (konsultan dan tim proyek, 130 orang), TIDAK_LANGSUNG (14), STAF_PABRIK (staf operasi konsultasi dan proyek, 12), JUAL (8), UMUM (16); tetap sepanjang horizon. Jumlah orang bulanan = jumlah dasar + jumlah khusus (kosong). Jumlah orang LANGSUNG **diisi**, tidak mengikuti jam dibutuhkan kedua engine. Tenaga lepas (K-10) tidak menambah jumlah orang kelompok LANGSUNG; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (LANGSUNG dan TIDAK_LANGSUNG 5%, kelompok lain kosong) dan tidak terkait dengan jam lembur di K-10. Contoh LANGSUNG: 130 × 16.000.000 × 1,07 × 1,05 = 2.336.880.000.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52 Upah harian tenaga lepas.** Hanya untuk kelompok LANGSUNG, **di atas** gaji bulanannya. Upah harian = jumlah jam tenaga lepas engine konsultasi (K-10, jam **tersedia**) × tarif jam harian (120.000) × indeks upah × (1 + skenario upah). Engine proyek menyumbang nol (K-128). Tidak ada upah borongan dan tidak ada biaya shift (K-11a, K-111a), jadi angka ini sudah angka akhir yang masuk ke biaya SDM. Januari: 456 × 120.000 × 1,07 = 58.550.400.
Input: L1.9.TARIF_JAM_HARIAN; jamnya dari K-10.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus (0,5 untuk kelima kelompok) dan bulan bonus (di masukan: 2). Jadi seluruh utang bonus (saldo pembuka + akrual Januari + akrual Februari) dibayar di Februari, dan di akhir Maret saldonya hanya akrual Maret.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (JHT, JKK, JKM). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur dan upah harian. Di masukan ini batas Kesehatan (12 juta) dan batas JP (10 juta) mengikat untuk semua kelompok **kecuali** TIDAK_LANGSUNG (dasar upah 8,56 juta). Iuran bagian karyawan, potongan PPh 21, dan iuran atas tenaga lepas tidak dimodelkan.
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian bulan itu, hanya LANGSUNG) × hari gaji belum dibayar (5) ÷ hari kalender, untuk **kelima** kelompok termasuk LANGSUNG. Inilah satu-satunya utang gaji di model; kedua engine tidak mencatat utang gaji sendiri. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor (10) ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan (25 juta) diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum dan bersifat nonkas. Pembayaran pesangon (40 juta di Februari) mengurangi liabilitas dan kas, tanpa beban. Pengukuran kembali (positif = liabilitas naik; 15 juta di Maret) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tiga kelompok pertama dibagi 0,65 konsultasi dan 0,35 proyek (K-143). Tujuannya:
- LANGSUNG: 65% ke upah langsung per lini jasa dan beban tenaga menganggur (K-33); 35% ke upah langsung per kontrak (K-133);
- TIDAK_LANGSUNG: ke pool 1 kedua engine (K-29, K-129), kecuali bagian konsultasi yang dikapitalisasi (K-28);
- STAF_PABRIK: ke pool 2 kedua engine, kecuali bagian konsultasi yang dikapitalisasi;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo aset dalam penyelesaian (AdP) aset itu, termasuk belanja bulan itu, dipindah ke harga perolehan. Di masukan ini perangkat lab pengujian baru dibelanjakan Januari (400 juta) dan Februari (200 juta) dan siap pakai Februari: AdP 400 juta di akhir Januari dan nol sesudahnya.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62 Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis, dihitung dari bulan perolehan. Aset dalam penyelesaian tidak disusutkan. Nilai sisa yang kosong berarti nol. Penyusutan per tujuan:
- PABRIK (server dan perangkat jaringan, laptop konsultan, perangkat lab pengujian baru mulai Februari): dibagi ke pool 3 konsultasi (65%) dan pool 3 proyek (35%) (K-143);
- JUAL (kendaraan pemasaran) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Aset pengembangan kelolaan engine tidak dicatat di register ini (K-28). Jumlah unit lingkungan kerja di K-11 dan K-125 tidak dihitung dari register ini.
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan pemasaran dilepas Maret dengan hasil 260 juta; nilai bukunya akhir Februari 233.333.333,33, jadi **laba** 26.666.666,67.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

**K-64 Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini ruang kantor proyek (tujuan **PABRIK**) mulai Februari, 45 juta per bulan untuk 24 bulan, diskonto 11% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai untuk seluruh 24 bulan.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka (pembayaran pertama tidak didiskonto). Aset hak guna awal sama besar (di masukan ini 974.353.279,56).
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa. Karena bertujuan PABRIK, penyusutannya dibagi ke pool 3 **kedua** engine (65% dan 35%), walau namanya ruang proyek.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65 Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak, dan berhenti saat saldo pembuka habis. Di masukan ini saldo pembuka 24 juta ÷ sisa masa 3 bulan = 8 juta per bulan (habis di Maret), dan pembayaran Januari 120 juta bermasa 12 bulan menambah 10 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, 14 pos K-45 + overhead tunai **kedua** engine) bulan itu × hari akrual (5) ÷ hari kalender. Overhead tunai konsultasi = K-38 (pool 4–10 + biaya perjalanan + subkontraktor konsultasi + biaya langsung lain); overhead tunai proyek = pool 4–10 (bagian dasar + bagian mengikuti kegiatan, K-129, K-129a). Akrual tanpa PPN.
Tidak masuk dasar akrual: pembelian perangkat, lisensi, dan cloud; subkontraktor dan sewa proyek; overhead keterlambatan dan biaya transisi; pengiriman; komisi; promosi; listing; beban penjualan engine; biaya bersama; semua biaya SDM; kapitalisasi pengembangan. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-71 Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas, nol). Bila kas itu di bawah kas minimum (2 miliar), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon 3 miliar − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Kas akhir = kas sebelum revolver + penarikan − pelunasan. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu; saldo pembuka nol). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Pada masukan ini saldo revolver nol di Januari dan Februari (kas di atas minimum, tidak ada yang dilunasi); di Maret kas sebelum revolver **negatif** sekitar 99 juta (THR dan dividen), sehingga revolver ditarik dan kas akhir **tepat 2 miliar**. Penarikan Maret belum berbunga.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-80 PPN keluaran.** Terutang pada bulan penagihan. Dasar per kanal:
- konsultasi: (dasar tagihan + penagihan di muka diterima bulan itu) × (1 − porsi penjualan internal) (K-19 butir 7). Pendapatan yang diakui dari uang muka tidak dikenai PPN lagi;
- proyek: uang muka diterima + termin bruto − pelunasan uang muka (K-119). Uang muka proyek **dikenai** PPN saat diterima, dan retensi ditahan tidak mengurangi dasar.

Saldo pembuka uang muka kontrak kedua engine dianggap sudah dipungut PPN-nya sebelum horizon.

PPN keluaran = (jumlah atas kanal dari dasar kanal × porsi kena PPN kanal itu (1 untuk keempatnya) + penagihan ulang biaya perjalanan (K-15), seluruhnya) × tarif PPN (11%).
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81 PPN masukan dan dasar pembelian non-bahan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. PPN masukan = (pembelian bersih + dasar pembelian non-bahan + belanja modal register aset, K-61) × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (90%). Satu porsi berlaku untuk semua jenis pembelian.
- **Pembelian bersih** = nilai pembelian perangkat dan lisensi (K-24) + pembelian proyek (nilai cloud diterima + subkontraktor + sewa, K-125) − penjualan internal (K-142). Yang dihitung yang **dibeli**, bukan yang dipakai.
- **Dasar pembelian non-bahan** = 14 pos beban umum tunai (K-45) + overhead tunai kedua engine (K-66) + pengiriman (K-40) + promosi (K-42) + listing (K-43) + beban penjualan kedua engine (K-18, K-118).

Tidak masuk dasar: kapitalisasi aset pengembangan (K-28); overhead keterlambatan dan biaya transisi (K-126); biaya perbaikan garansi (K-119b); gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi biaya bersama, penyusutan dan amortisasi, dan pajak. PPN yang tidak dapat dikreditkan (10%) tidak ditambahkan ke beban mana pun.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82 Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif; saldo pembuka 350 juta disetor Januari); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldonya positif di ketiga bulan.

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (10 juta per bulan) − rugi fiskal awal tahun (kosong, nol). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh (22%). Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Februari rugi, jadi beban pajak kininya **negatif** (−58.926.657,98). Koreksi fiskal positif menambah penghasilan kena pajak.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL (kosong).

**K-84 Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (230 juta per bulan) dan pelunasan PPh 29 (150 juta di Maret) dibayar tunai sesuai input bulanan. Utang PPh akhir = awal (300 juta) + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldonya positif di Januari dan Februari dan **negatif** di Maret; saldo negatif itu mengurangi liabilitas modal kerja. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85 Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer (pembuka 38 juta; lalu 40, 42, dan 45 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu (−2, −2, dan −3 juta: manfaat); nonkas. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-90 Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = dasar piutang kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Dasar piutang: K-19 butir 6 untuk dua kanal konsultasi (sesudah pekerjaan belum ditagih, uang muka, dan porsi internal), K-119 untuk dua kanal proyek (termin sesudah uang muka dan retensi). Keduanya **bukan** pendapatan. DSO 40 (`jam orang (T&M)`), 30 (perangkat dan lisensi), 45 (proyek), 30 (layanan terkelola); faktor hari boleh di atas 1, dan saldo tetap dihitung dari tagihan bulan itu saja. Kanal proyek nol di Januari karena tidak ada termin, walau saldo pembukanya 1,4 M. Cadangan kerugian per kanal = saldo piutang × persen cadangan. Beban kerugian piutang bulan itu = jumlah cadangan akhir − jumlah cadangan bulan lalu (negatif = pemulihan, terjadi di Januari); disajikan di beban penjualan (K-44) dan nonkas. Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per kanal.

**K-91 Utang usaha.** Saldo = pembelian bersih bulan itu (K-81, sudah dikurangi penjualan internal; termasuk subkontraktor dan sewa proyek) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan (30) ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-93 Uang muka lapis umum.** Uang muka pemasok diisi sebagai saldo akhir bulan (20, 20, 15 juta; pembuka 15 juta); perubahannya adalah arus kas operasi. Uang muka pelanggan lapis umum kosong (nol); uang muka pelanggan dicatat di engine (K-19, K-119).
Input: L1.14.UM_PELANGGAN (kosong), L1.14.UM_PEMASOK.

**K-94 Persediaan di neraca.** Persediaan = saldo Rp perangkat dan lisensi untuk dijual kembali (K-25) + saldo Rp lisensi dan cloud proyek (K-122) − cadangan lisensi tidak terpakai (K-123).

**K-95 Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain kedua engine (konsultasi: pekerjaan belum ditagih semua kanal, K-19, dan uang muka perjalanan, K-26; proyek: aset kontrak, K-119a, dan piutang retensi, K-119) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap bertanda di liabilitas modal kerja (K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96 Liabilitas modal kerja.** Utang usaha (K-91) + utang lain-lain (K-92) + uang muka pelanggan lapis umum (nol) + akrual + utang THR + utang gaji (K-56) + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain kedua engine (konsultasi: liabilitas kontrak, K-19; proyek: liabilitas kontrak, K-119a, saldo uang muka, K-119, provisi garansi, K-119b, dan provisi kerugian kontrak, K-119c).

**K-100 Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-142)
- − Beban pokok penjualan (K-142)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain (5 juta di Februari) − beban provisi (K-67); kedua engine tidak menyumbang pos ini
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman (berjangka dan revolver) + bunga sewa − pendapatan bunga − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja, K-57)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-103 Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset register (K-63)
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja (15 juta di Maret: pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba, jadi dikurangkan)
  - − laba selisih kurs nonkas (nol)
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif (nol)

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), uang muka pelanggan kedua engine, biaya perbaikan garansi, dan pembayaran biaya dibayar di muka berada di operasi. Biaya SDM yang dikapitalisasi tidak ada di laba bersih dan tidak ada di operasi; ia muncul di investasi.
- **Investasi** = hasil pelepasan aset tetap register − belanja modal register (tanpa PPN) − biaya pengembangan yang dikapitalisasi bulan itu (K-28).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).
