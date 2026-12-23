## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Kosong (nol) di OPS-49. Bila diisi: (hari rawat terisi E5 + layanan ditagih E8) per penjamin × ongkos kirim per unit.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi (fee pengelola klaim).** Pendapatan neto penjamin dari **kedua engine** (K-16) × persen komisi penjamin itu. Di masukan ini hanya asuransi, 2%: 61.912.593,20; 46.954.607,00; 71.272.862,92. Dasarnya setelah potongan dan selisih klaim. Dibayar tunai di bulan yang sama, tanpa PPN masukan, utang, dan akrual.
Input: L1.8.KOMISI_PCT.

**K-42† Promosi.** Dasar promosi (45 juta) × indeks inflasi. Masuk dasar pembelian non-bahan (K-81) dan utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang.** Nominal per penjamin per bulan, tidak diindeks (di masukan ini umum, Maret 12 juta). Masuk dasar pembelian non-bahan (K-81) dan utang lain-lain, tidak masuk akrual.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman (nol) + komisi (K-41) + promosi (K-42) + listing (K-43) + biaya SDM kelompok JUAL (K-58) + penyusutan aset tetap bertujuan JUAL (kendaraan operasional, Januari dan Februari saja) + beban kerugian piutang (K-90, negatif di Februari) + beban penjualan khusus engine (hanya E5, K-13).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini tujuh pos diisi untuk satu departemen (listrik dan air, jasa profesional, ATK, TI, telepon dan internet, perjalanan, perizinan); jumlah dasarnya 92 juta per bulan. Semuanya masuk dasar pembelian non-bahan (K-81), akrual, dan utang lain-lain.
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM (peralatan kantor).
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (60 juta × 25% = 15 juta per bulan), tidak diindeks. Dibayar tunai di bulan yang sama, tidak masuk K-81, akrual, dan utang. Ini **bukan** biaya bersama kedua engine (K-152).

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (perawat bangsal dan tenaga layanan), TIDAK_LANGSUNG, STAF_PABRIK (staf penyelia rumah sakit), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar (150, 70, 16, 6, 24) + jumlah khusus (kosong). Kebutuhan operator (K-23a) dan jam dibutuhkan (K-120) tidak mengubahnya.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong).

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (diisi untuk LANGSUNG 10% dan TIDAK_LANGSUNG 5%).
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian, jasa visite, dan pengganti.** Hanya untuk kelompok LANGSUNG, di atas gaji bulanannya. Jumlahnya = bagian E5 + bagian E8, masing-masing × indeks upah × (1 + skenario upah):
- **E5** = jam orang kamar berbasis upah `JAM` (hanya intensif; K-23a) × tarif jam harian (32.000) + jumlah atas layanan harian dari (volume layanan, K-23 × jasa visite per layanan, K-15a). Januari: 2.700 × 32.000 + 3.928 × 82.218,94 = 409.356.000. Ketiga bulan: 409.356.000; 292.746.688; 493.306.944. Kamar berbasis BULANAN tidak menimbulkan upah harian.
- **E8** = jumlah jam pekerja harian ketiga peran (K-110) × tarif jam harian: 31.808.000; 30.284.800; 34.478.080.

Seluruh jam perawat intensif dibayar harian, **di samping** gaji bulanan 150 orang yang tidak dikurangi. Jasa medis E8 (K-127) **tidak** ada di sini. Kedua engine tidak punya biaya shift tambahan.
Input: L2.E5.BASIS_UPAH (atribut `anggota.csv` berisi hal yang sama), L1.9.TARIF_JAM_HARIAN, L2.E8.HC_HARIAN_R; kosong: L2.E5.TARIF_BORONG.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54† Bonus.** Diakru setiap bulan sebesar jumlah orang × dasar upah × faktor bonus ÷ 12, per kelompok (faktor 1; UMUM 2). Dibayar seluruhnya di bulan bonus (Desember), jadi tidak ada pembayaran di horizon ini dan saldonya terus bertambah.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† Iuran BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (di masukan ini batas hanya untuk Kesehatan 12 juta dan JP 10 juta; keduanya mengikat untuk STAF_PABRIK dan UMUM). Dasar iuran tidak termasuk lembur. Iuran atas upah harian, jasa visite, dan jasa medis tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang iuran BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + seluruh K-52 bulan itu, hanya LANGSUNG) × hari gaji belum dibayar (4) ÷ hari kalender, untuk **kelima** kelompok. Jasa visite dan upah harian kedua engine ikut di sini. Ini satu-satunya utang gaji di paket ini; engine E8 tidak mencatat utang gaji sendiri. Saldo utang iuran per kelompok = iuran perusahaan bulan itu × hari belum disetor (12) ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57† Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diisi langsung (20 juta). Seluruhnya disajikan di beban umum (tidak dialokasi ke engine) dan bersifat nonkas. Pembayaran pesangon (Februari 15 juta) mengurangi liabilitas dan kas, tanpa beban. Pengukuran kembali (positif = liabilitas naik; Maret 5 juta) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian dan jasa visite kedua engine (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Biaya SDM LANGSUNG 1.902.415.000; 1.842.732.528; 2.047.486.064. Tujuannya:
- LANGSUNG: 45% ke upah langsung bangsal (K-33), 55% ke upah langsung layanan dan tenaga menganggur (K-133);
- TIDAK_LANGSUNG: 45% ke pool 1 E5 (K-29), 55% ke pool 1 E8 (K-129);
- STAF_PABRIK: 45% ke pool 2 E5, 55% ke pool 2 E8;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex) dan dicatat ke aset dalam penyelesaian (AdP). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini CT scan baru dibelanjakan Januari (3 miliar) dan Februari (5 miliar) dan siap pakai Maret: saldo AdP 3 miliar; 8 miliar; nol. Jumlah unit alat radiologi di K-111 diisi tersendiri dan tidak dihitung dari sini.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Berhenti setelah umur habis. AdP tidak disusutkan. Nilai sisa kosong berarti nol. Contoh: gedung 110 miliar ÷ 360 = 305.555.555,56; alat medis (36 − 2 miliar) ÷ 96 = 354.166.666,67; CT scan 8 miliar ÷ 96 = 83.333.333,33 mulai Maret. Penyusutan per tujuan:
- PABRIK (gedung, alat medis dan instalasi, CT scan) dibagi 45 : 55 ke pool 3 kedua engine (K-29, K-129), **bukan** menurut pemakai asetnya;
- JUAL (kendaraan operasional) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Tanpa PPN keluaran. Di masukan ini kendaraan operasional dilepas Maret dengan hasil 260 juta (nilai buku akhir Februari 261.250.000; **rugi** 1.250.000).
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini satu sewa, genset (tujuan **PABRIK**): mulai Februari, 25 juta per bulan untuk 24 bulan, diskonto 12% setahun. Pembayaran diisi untuk Februari dan Maret saja; nilai kini memakai pembayaran bulan mulai sepanjang masa sewa.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka (pembayaran pertama tidak didiskonto). Aset hak guna awal sama besar (di masukan ini 536.395.528,26).
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (Maret 5.113.955,28); liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa (22.349.813,68 per bulan), mulai bulan mulai sewa. Penyusutannya masuk pool 3 **kedua** engine, 45 : 55.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (12 bulan), mulai bulan pembayaran. Saldo pembuka diamortisasi mulai Januari sebesar saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila kosong; berhenti saat habis. Di masukan ini sisa masa kosong: 40 juta ÷ 12, ditambah pembayaran Januari 240 juta ÷ 12, jadi amortisasi 23.333.333,33 setiap bulan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL (kosong).

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, K-45 + overhead tunai E5, K-38 + overhead tunai E8, K-138) bulan itu × hari akrual (6) ÷ hari kalender. Jasa medis **ikut**; jasa visite tidak. Pembelian bahan, beban penjualan, dan biaya SDM tidak masuk dasar akrual. Akrual tanpa PPN. Hari akrual (sebelum faktur) dan hari utang lain-lain (sesudah faktur, K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67† Provisi umum.** Beban provisi (Januari 25 juta) disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi (Maret 10 juta) mengurangi saldo provisi dan kas, tanpa beban. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68† Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input (kosong): L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver. Bila kas itu di bawah kas minimum (2 miliar), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon 6 miliar − saldo revolver akhir bulan lalu). Bila di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70. Di masukan ini saldo revolver nol sampai Februari (kas sebelum revolver 8.188.078.487,94 dan 3.859.863.219,49). Di Maret kas sebelum revolver **−1.631.159.090,46**, jadi ditarik 3.631.159.090,46 dan kas akhir tepat 2.000.000.000; penarikan itu belum berbunga di Maret.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72† Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu. Di masukan ini dividen 2,5 miliar dibayar Maret; tidak ada setoran modal.
Input: L1.13.SETOR_MODAL (kosong), L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Dasar per penjamin = [E5: pendapatan neto E5 − uang muka diperhitungkan + uang muka diterima, K-18] + [E8: dasar tagihan + uang muka kontrak diterima, K-116], dikalikan porsi kena PPN penjamin itu. PPN keluaran = jumlah dasar × 11%. Di masukan ini porsi kena PPN **nol** untuk keempat penjamin (jasa pelayanan kesehatan tidak dipungut PPN), jadi PPN keluaran nol di ketiga bulan. Uang muka **kedua** engine masuk dasar pada bulan diterima. Saldo pembuka uang muka kontrak E8 dianggap sudah dipungut PPN-nya sebelum horizon (K-116).
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† Dasar pembelian non-bahan dan PPN masukan.** **Dasar pembelian non-bahan** = beban umum tunai (K-45) + overhead tunai E5 (K-38) + overhead tunai E8 (K-138) + pengiriman (nol) + promosi + listing + beban penjualan khusus engine (K-13): 2.427.979.010,73; 2.047.338.413,32; 2.703.166.936,80. Pos laporan bernama "Pembelian non-bahan kena PPN" adalah angka ini, dan tetap berisi walaupun PPN-nya nol; ia juga dasar utang lain-lain (K-92).

PPN masukan = (pembelian bahan kedua engine + dasar pembelian non-bahan + belanja modal) × 11% × porsi yang dapat dikreditkan. Di masukan ini porsinya **nol**, jadi PPN masukan nol. PPN yang tidak dapat dikreditkan **tidak** ditambahkan ke harga bahan, beban, aset, atau utang mana pun.
Tidak masuk dasar: gaji, upah harian, jasa visite, iuran, komisi, deposit, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarentitas, penyusutan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran; setoran = saldo kurang bayar akhir bulan lalu (bila positif). Saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya di liabilitas modal kerja (K-96). Di masukan ini semuanya nol, termasuk saldo pembuka.

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (15 juta per bulan) − rugi fiskal awal tahun (kosong). PPh tahun berjalan = max(0; penghasilan kena pajak) × 22%. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruhnya). Beban ini **boleh negatif**: Februari rugi, jadi beban pajak kini −32.161.944,19 dan tidak dibatasi nol. PPh tahun berjalan 300.314.278,08; 268.152.333,89; 681.046.573,07.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL (kosong).

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (450 juta per bulan) dan pelunasan PPh 29 (Maret 300 juta) dibayar tunai. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Di masukan ini 270.314.278,08; **−211.847.666,11**; **−548.953.426,93** (lebih bayar di Februari dan Maret). Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi langsung (30, 32, 31 juta; pembuka 28 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu: −2, −2, +1 juta; nonkas. Saldo bertanda masuk jumlah aset (K-102).
Input: L1.13.PAJAK_TANGGUHAN_SALDO.
Saldo awal: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-49 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per penjamin = dasar piutang × (1 + porsi kena PPN × 11%) × hari piutang (BPJS 35, asuransi 40, perusahaan 45, umum 2) ÷ hari kalender. **Dasar piutang** = [E5: pendapatan neto E5 − uang muka diperhitungkan, K-18] + [E8: dasar tagihan, K-116]. Jadi kenaikan aset kontrak hanya mengurangi bagian E8; aset kontrak E5 tidak dikurangkan. Deposit pasien tidak dikurangkan. Contoh BPJS, Januari: 1.228.623.760 + 2.589.442.903,23 = 3.818.066.663,23; piutang 4.310.720.426,22. Hari piutang boleh melebihi satu bulan; saldo tidak dibatasi. Cadangan kerugian per penjamin = saldo piutang × persen cadangan (1%; 1%; 2%; 0,5%). Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (di beban penjualan, nonkas): 8.452.240,17; −3.976.132,14; 29.569.075,86. Selisih klaim (K-12, K-114) bukan bagian cadangan ini.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per penjamin.

**K-91† Utang usaha.** Saldo = nilai pembelian bahan bangsal dan bahan layanan bulan itu (K-26, K-124; jumlahnya 2.320.299.207,10; 2.971.450.092,62; 2.685.267.535,86) × hari utang bahan (35) ÷ hari kalender. Faktor PPN = 1 karena porsi yang dapat dikreditkan nol.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain.** Saldo = dasar pembelian non-bahan (K-81) × hari utang lain (25) ÷ hari kalender; faktor PPN = 1 dengan alasan yang sama. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka lapis umum dan talangan.** Uang muka pelanggan lapis umum, uang muka pemasok, dan dana talangan kosong (nol). Uang muka pelanggan yang hidup ada di engine (K-18, K-116).
Input (kosong): L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK, L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN.

**K-94† Persediaan di neraca.** Saldo Rp kedua bahan bangsal (K-27) + keempat bahan layanan (K-125): 1.672.967.567,10; 2.680.933.055,71; 2.435.866.108,61.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset kontrak E5 (K-19a) + aset kontrak E8 (K-116) + biaya dibayar di muka (K-65). PPh badan lebih bayar **tidak** masuk sini.

**K-96† Liabilitas modal kerja.** Utang usaha (K-91) + utang lain-lain (K-92) + akrual (K-66) + utang THR + utang gaji (K-56) + utang iuran BPJS + utang bonus + liabilitas imbalan kerja (K-57) + utang PPh badan (**bertanda**, K-84) + saldo PPN (nol) + provisi (K-67) + liabilitas operasi lain engine: uang muka rawat inap (K-18), deposit pasien (K-19), dan liabilitas kontrak E8 (K-116). Saldo lebih bayar masuk sebagai angka negatif.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan = beban pokok E5 (K-37) + beban pokok E8 (K-137): 8.140.951.672,95; 7.157.517.609,22; 9.053.593.077,78
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba (rugi) pelepasan aset tetap (K-63) + input lain-lain (Februari 4 juta) + deposit dipotong (nol) − beban provisi (K-67). Di masukan ini −25.000.000; 4.000.000; −1.250.000
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga (2,5 juta per bulan)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja, K-57)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna, yaitu **seluruh** penyusutan bulan itu (676.597.222,22; 698.947.035,90; 777.905.369,23). Kedua engine tidak menambah apa pun. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + AdP + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan (manfaat mengurangi)
  - − laba pelepasan aset tetap (K-63; di Maret rugi, jadi **menambah** 1.250.000)
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja (nonkas, menaikkan liabilitas tanpa lewat laba; Maret 5 juta)

  Karena itu bunga, pajak, kedua macam uang muka, deposit pasien, THR, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal: −3.000.000.000; −5.000.000.000; 260.000.000.
- **Pendanaan sebelum revolver** = pencairan pinjaman (kosong) − angsuran − porsi pokok sewa + setoran modal (kosong) − dividen: −600.000.000; −625.000.000; −3.119.886.044,72.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih.

**K-104† Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81 (tanpa pembelian bahan dan belanja modal).
- Saldo PPN dan utang PPh = saldo bertanda di K-82 dan K-84.
- OCI pengukuran kembali = − pengukuran kembali imbalan kerja (K-57); OCI lindung nilai nol.

---

