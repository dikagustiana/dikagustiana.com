## F. Beban penjualan

**K-40 Pengiriman.** Unit terjual per kanal (K-143) × ongkos kirim per unit. Ongkosnya kosong di masukan ini, jadi pos ini **nol**.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu. Hanya kanal `fee proyek kampanye` yang berisi (2%): 47.040.000; 23.520.000; 53.508.000. Dasarnya pendapatan neto **sebelum** eliminasi penjualan internal (K-142) dan tanpa penagihan ulang biaya dinas. Ini komisi yang **dibayar**, berbeda dari komisi media yang diterima (K-12). Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi (40 juta) × indeks inflasi. Masuk dasar PPN masukan (K-81) dan utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Kosong di masukan ini (nol).
Input: L1.8.LISTING (kosong).

**K-44 Isi beban penjualan.** Pengiriman (nol) + komisi (K-41) + promosi (K-42) + listing (nol) + biaya SDM kelompok JUAL (K-58, termasuk tenaga pitch, K-50) + penyusutan aset tetap dan aset hak guna bertujuan JUAL (kendaraan pemasaran, Januari dan Februari) + beban kerugian piutang (K-90; boleh negatif) + beban penjualan engine: beban promo engine media (K-15, nol) + beban penjualan khusus engine media (K-18) + beban penjualan khusus engine kreatif (K-118). Dari beban penjualan engine, hanya kedua beban khusus yang masuk dasar PPN masukan dan utang lain-lain.

---

## G. Beban umum dan administrasi

**K-45 Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-operasi, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini ada dua departemen dan tujuh pos yang berisi (sewa kantor, listrik dan air, telepon dan internet, ATK, jasa profesional, TI di kedua departemen, administrasi bank); jumlah dasarnya 132 juta per bulan. Semuanya masuk dasar PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM (peralatan kantor).
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (20 juta × 25% = 5 juta per bulan). Tidak diindeks, dibayar tunai di bulan yang sama, tidak kena PPN, dan tidak masuk akrual maupun utang.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (tim kreatif dan tim media), TIDAK_LANGSUNG, STAF_PABRIK (staf penyelia dan staf layanan), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar (80, 8, 8, 8, 20) + jumlah khusus.
- Jumlah khusus hanya berisi di kelompok JUAL: **tenaga pitch** = jam pitch bulan itu (480; 320; 640) ÷ jam produktif per orang pitch (160) = 3; 2; 4 orang. Bila jam produktif kosong, nol. Jadi kelompok JUAL 11; 10; 12 orang. Tenaga pitch digaji, mendapat THR, bonus, dan BPJS seperti orang JUAL lain, dan seluruh biayanya di beban penjualan.
- Orang LANGSUNG dibagi ke peran engine kreatif dengan porsi peran (60 orang, K-110) dan ke engine media dengan porsi bersama (20 orang, K-30).
- Pekerja harian (K-30, K-110) tidak menambah jumlah orang; biayanya mengikuti K-52.

Jumlah orang **tidak** mengikuti volume atau jam dibutuhkan.
Input: L1.9.HC_DASAR, L3.OPS68.JAM_PITCH, L3.OPS68.JAM_PER_ORANG_PITCH (hasilnya mengisi L1.9.HC_KHUSUS kelompok JUAL; jangan mengisi L1.9.HC_KHUSUS), L1.9.KELOMPOK.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (LANGSUNG 10%, TIDAK_LANGSUNG 5%, kelompok lain kosong) dan tidak terkait dengan jam lembur di K-110. Contoh LANGSUNG: 80 × 15.000.000 × 1,06 × 1,10 = 1.399.200.000 per bulan.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52 Upah harian.** Hanya untuk kelompok LANGSUNG, **di atas** gaji bulanannya. Jumlah dua engine:
- engine media = tenaga lepas harian (2) × jam kerja per hari (8) × hari kerja (K-05, **tanpa** dikurangi hari tidak hadir) × tarif jam harian × indeks upah × (1 + skenario upah) = 21.369.600; 19.334.400; 21.369.600;
- engine kreatif = jumlah jam pekerja harian semua peran (K-110, **sesudah** hari tidak hadir) × tarif jam harian × indeks upah × (1 + skenario upah) = 39.686.400; 35.616.000; 39.686.400.

Tarif jam harian satu angka (60.000). Upah ini tidak bergantung pada volume. Tidak ada upah borongan atau biaya shift. Jumlah kedua engine masuk biaya SDM LANGSUNG, baru dibagi 25 : 75 (K-141).
Input: L1.9.TARIF_JAM_HARIAN; isian lain disebut di K-30 dan K-110.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok (dasar upah tanpa lembur). Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus (0,5 untuk LANGSUNG dan TIDAK_LANGSUNG, 1 untuk kelompok lain) dan bulan bonus (di masukan: 2). Jadi seluruh utang bonus (akrual Januari + akrual Februari; saldo pembukanya nol) dibayar di Februari, dan di akhir Maret saldonya hanya akrual Maret.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (JHT, JKK, JKM). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur dan upah harian. Di masukan ini batas Kesehatan (12 juta) dan batas JP (10 juta) mengikat untuk semua kelompok kecuali TIDAK_LANGSUNG. Iuran bagian karyawan, potongan PPh 21, dan iuran atas pekerja harian tidak dimodelkan.
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian kedua engine bulan itu, hanya LANGSUNG) × hari gaji belum dibayar (5) ÷ hari kalender, untuk **kelima** kelompok termasuk LANGSUNG. Ini satu-satunya utang gaji; engine tidak mencatat utang gaji tersendiri. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor (10) ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan (18 juta) diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum dan bersifat nonkas. Pembayaran pesangon (40 juta di Februari) mengurangi liabilitas dan kas, tanpa beban. Pengukuran kembali (positif = liabilitas naik; 15 juta di Maret) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK dibagi ke kedua engine menurut K-141, seluruhnya menjadi beban pokok bulan itu;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil apa adanya dari register aset (saldo per 31 Des 2026), sama dengan saldo pembuka neraca untuk aset itu; akumulasi tidak dihitung ulang dari tanggal perolehan.
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo aset dalam penyelesaian (AdP) aset itu, termasuk belanja bulan itu, dipindah ke harga perolehan. Di masukan ini sistem manajemen aset digital dibelanjakan Januari (360 juta) dan Februari (240 juta) dan siap pakai Februari: AdP 360 juta di akhir Januari dan nol sesudahnya.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62 Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis, dihitung dari bulan perolehan. Aset dalam penyelesaian tidak disusutkan. Nilai sisa yang kosong berarti nol. Penyusutan per tujuan:
- PABRIK (komputer dan peralatan studio kreatif, kendaraan produksi, sistem manajemen aset digital mulai Februari) dibagi ke pool 3 kedua engine menurut porsi bersama (K-141), lalu ke beban pokok; tidak ada bagian yang masuk persediaan;
- JUAL (kendaraan pemasaran) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Jumlah unit peralatan di K-111 diisi tersendiri dan tidak dihitung dari register ini.
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan pemasaran dilepas Maret dengan hasil 200 juta; nilai bukunya akhir Februari 197,5 juta, jadi **laba** 2,5 juta.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64 Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini studio produksi (tujuan **PABRIK**) mulai Februari, 45 juta per bulan untuk 36 bulan, diskonto 11% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai untuk seluruh 36 bulan.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka (pembayaran pertama tidak didiskonto). Aset hak guna awal sama besar (di masukan ini 1.387.119.105,42).
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa. Karena bertujuan PABRIK, penyusutannya dibagi ke pool 3 kedua engine (K-141).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65 Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak, dan berhenti saat saldo pembuka habis. Di masukan ini saldo pembuka 18 juta ÷ sisa masa 3 bulan = 6 juta per bulan (habis di Maret), dan pembayaran Januari 72 juta bermasa 12 bulan menambah 6 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, 14 pos K-45 + overhead tunai engine) bulan itu × hari akrual (5) ÷ hari kalender. **Overhead tunai engine** (1.238.519.440,40; 805.120.699,58; 1.415.231.627,15) terdiri atas:
- engine media: pool 4 sampai 9, bagian dasar dan bagian bertarif (K-32, K-32a);
- engine kreatif: pool 4 sampai 10, bagian dasar dan bagian bertarif (K-129, K-129a) + biaya dinas bruto (K-126) + subkontraktor dan biaya langsung lain (K-127), kedua lini.

Akrual tanpa PPN. Tidak masuk dasar akrual: pembelian blok, biaya pemasangan, selisih tagihan pemilik media, pembelian bahan, komisi, promosi, beban penjualan khusus engine, biaya bersama antarentitas, dan semua biaya SDM. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi (8; 8; 12 juta) disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi (15 juta di Maret) mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71 Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas, nol). Bila kas itu di bawah kas minimum (2 miliar), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon 10 miliar − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Kas akhir = kas sebelum revolver + penarikan − pelunasan. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu; saldo pembuka 3 miliar). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Pada masukan ini revolver lunas seluruhnya di Januari (pelunasan 3 miliar), tidak dipakai di Februari, lalu **ditarik lagi di Maret**: kas sebelum revolver Maret berada di bawah kas minimum, jadi penarikannya sebesar kekurangan itu dan kas akhir Maret tepat 2 miliar. Penarikan Maret belum berbunga di Maret (K-70).
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen (1,5 miliar di Maret) mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80 PPN keluaran.** Terutang pada bulan penjualan atau penagihan. Dasar per kanal:
- kanal media AGEN = komisi neto (K-12) + fee kinerja, **bukan** nilai media;
- kanal media PRINSIPAL = nilai ditagih (K-20), yaitu NTB sesudah refund;
- kanal kreatif = (dasar tagihan (K-119 butir 5) + uang muka kontrak diterima bulan itu) × (1 − porsi internal) (K-142).

PPN keluaran = (jumlah dari dasar kanal × porsi kena PPN kanal itu + penagihan ulang biaya dinas (K-115, tanpa porsi)) × tarif PPN (11%). Porsi kena PPN 1 di keenam kanal. Dasar engine media dihitung dari seluruh penjualan bulan itu, tunai maupun kredit, dan **tidak** dikurangi promo (K-15): dasar digital Januari 217,9 juta, sedangkan pendapatan netonya 207,9 juta. Uang muka **kontrak** engine kreatif kena PPN keluaran pada bulan diterima, dan pendapatan yang diakui darinya tidak kena lagi; saldo pembuka uang muka kontrak dianggap sudah dipungut PPN-nya sebelum horizon (K-119). Uang muka **pengiklan** engine media (K-26) dan dana titipan tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81 PPN masukan dan dasar pembelian non-bahan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. PPN masukan = (a + b + c + d) × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (90%), dengan:
- a. pembelian bahan bersih = nilai pembelian bahan engine kreatif (K-124) − penjualan internal (K-142) = 118.739.807,74; 173.406.572,26; 145.961.542,12;
- b. **dasar pembelian non-bahan** = 14 pos beban umum tunai (K-45) + overhead tunai engine (K-66) + pengiriman (nol) + promosi (K-42) + listing (nol) + beban penjualan khusus kedua engine (K-18, K-118);
- c. belanja modal register aset (K-61);
- d. dasar PPN masukan engine media = pembelian blok + biaya pemasangan (K-29c).

Butir b adalah pos laporan "Pembelian non-bahan kena PPN"; butir a, c, dan d tidak termasuk di dalamnya. Tidak masuk dasar mana pun: kewajiban kepada pemilik media atas peran agen (K-22, K-23), selisih tagihan pemilik media, beban promo, deposit, gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi biaya bersama antarentitas, penyusutan, dan pajak. PPN yang tidak dapat dikreditkan (10%) tidak ditambahkan ke beban mana pun.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82 Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif; saldo pembuka 300 juta disetor Januari); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldonya positif di ketiga bulan.

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (6; 5; 7 juta) − rugi fiskal awal tahun (50 juta, angka tetap untuk setahun, dikurangkan sekali dari angka kumulatif). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh (22%). Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Koreksi fiskal positif menambah penghasilan kena pajak. Beban pajak kini boleh **negatif**: rugi Februari menurunkan PPh tahun berjalan dari 148.991.762,21 menjadi 78.182.264,34, jadi beban pajak kini Februari −70.809.497,87.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84 Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (80 juta per bulan) dan pelunasan PPh 29 (60 juta di Maret) dibayar tunai sesuai input bulanan. Utang PPh akhir = awal (60 juta) + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldonya positif di Januari dan Maret dan **negatif** di Februari (−21.817.735,66); saldo negatif itu mengurangi liabilitas modal kerja. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85 Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer (pembuka 10 juta; lalu 12, 14, dan 15 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu (−2, −2, dan −1 juta, yaitu manfaat); nonkas. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di OPS-68 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90 Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal dihitung dari tagihan bulan itu, **bukan** dari pendapatan neto:
- kanal media = (tagihan kredit + PPN atas tagihan kredit, K-20) × hari piutang (DSO) ÷ hari kalender. Di kanal AGEN tagihan memuat nilai media penuh, tetapi PPN-nya hanya atas komisi neto dan fee kinerja; jangan mengalikan seluruh tagihan dengan (1 + 11%). Di luar ruang hasilnya sama dengan tagihan kredit × 1,11;
- kanal kreatif = dasar tagihan (K-119 butir 5) × (1 − porsi internal) × (1 + porsi kena PPN × tarif PPN) × DSO ÷ hari kalender. PPN atas uang muka kontrak diterima tidak menimbulkan piutang; ia diterima bersama uang mukanya.

Contoh televisi Januari: (5.497.800.000 + 60.722.640) × 45 ÷ 31 = 8.068.823.187,10. DSO televisi, cetak, dan fee proyek 45, digital 40, luar ruang dan retainer 30 hari; faktor hari boleh di atas 1, dan saldo tetap dihitung dari tagihan bulan itu saja. Penagihan ulang biaya dinas tidak menimbulkan piutang; uang muka pengiklan (K-26) dan aset kontrak (K-119) tidak dikurangkan lagi.

Cadangan kerugian per kanal = saldo piutang × persen cadangan. Beban kerugian piutang bulan itu = jumlah cadangan akhir − jumlah cadangan bulan lalu (negatif = pemulihan: −11.342.929,84; −3.212.328,48; 13.158.248,26); disajikan di beban penjualan (K-44) dan nonkas. Penghapusan piutang tidak dimodelkan.

**Saldo pembuka** piutang kanal media AGEN dan cadangannya masih menurut cara lama (PPN atas nilai media penuh). Tidak ada koreksi saldo pembuka: selisihnya masuk penurunan piutang Januari, jadi kas Januari memuat penyesuaian sekali, dan pemulihan cadangan Januari ikut memuatnya (K-02).
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per kanal.

**K-91 Utang usaha bahan.** Saldo = pembelian bahan **bersih** bulan itu (K-81 butir a, sesudah dikurangi penjualan internal) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan (30) ÷ hari kalender. Pembelian blok dan biaya pemasangan tidak di sini (K-29c). Tidak dibatasi nol.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81 butir b) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain (30) ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka lapis umum.** Uang muka pemasok diisi sebagai saldo akhir bulan (20, 20, 25 juta; pembuka 20 juta); perubahannya adalah arus kas operasi. Uang muka pelanggan lapis umum kosong (nol); uang muka kontrak dan uang muka pengiklan dicatat di engine (K-119, K-26).
Input: L1.14.UM_PELANGGAN (kosong), L1.14.UM_PEMASOK.

**K-94 Persediaan di neraca.** Persediaan = saldo Rp blok titik reklame (K-28a) + saldo Rp bahan (K-125). Tidak ada barang dalam proses, barang jadi, atau penyisihan penurunan nilai.

**K-95 Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (engine media: piutang refund, K-21, dan deposit, K-28b; engine kreatif: aset kontrak, K-119, dan uang muka dinas, K-126) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap bertanda di liabilitas modal kerja (K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96 Liabilitas modal kerja.** Utang usaha bahan (K-91) + utang lain-lain (K-92) + uang muka pelanggan lapis umum (nol) + akrual + utang THR + utang gaji (K-56) + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (engine media: dana titipan, K-22, utang pemilik media, K-23, uang muka pengiklan atas bagian yang tidak dijual kredit, K-26, dan utang biaya langsung, K-29c; engine kreatif: liabilitas kontrak, K-119). Engine tidak menambah utang gaji; utang gaji kelompok LANGSUNG hanya ada di K-56.

---

## N. Laporan

**K-100 Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-142: pendapatan neto keenam kanal + penagihan ulang biaya dinas − penjualan internal)
- − Beban pokok penjualan (K-142: beban pokok kedua engine, K-37 dan K-137, − penjualan internal)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain (3 juta di Februari) − beban provisi (K-67); kedua engine tidak menyumbang pos ini
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman (berjangka dan revolver) + bunga sewa − pendapatan bunga − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja, K-57)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101 Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna, yaitu **seluruh** penyusutan yang terjadi bulan itu, sebelum dibagi ke engine. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102 Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85; di masukan ini positif) + kas dibatasi dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103 Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset register (K-63; rugi ditambahkan)
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, piutang refund, deposit, aset kontrak, uang muka dinas, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk seluruh liabilitas operasi lain kedua engine)
  - − pengukuran kembali imbalan kerja (15 juta di Maret: pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba, jadi dikurangkan)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dana titipan dan setoran ke pemilik media, uang muka pengiklan dan uang muka kontrak, deposit, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap register − belanja modal register (tanpa PPN).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81 (butir b; tanpa pembelian bahan, belanja modal, dan pembelian blok).
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.
- OCI pengukuran kembali = − pengukuran kembali imbalan kerja; OCI lindung nilai nol.

---

