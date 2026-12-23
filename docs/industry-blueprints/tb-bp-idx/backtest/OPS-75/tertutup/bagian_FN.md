## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Satuan waktu terjual per kanal (semua tipe) × ongkos kirim per unit. Di OPS-75 ongkosnya kosong, jadi pos ini **nol**.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Pendapatan bersih kanal (K-16) × persen komisi kanal itu. Di masukan hanya `pengguna uang elektronik` (0,2%), dan kanal itu tidak punya pendapatan konstruksi atau kompensasi, jadi dasarnya sama dengan pendapatan neto kanalnya: sesudah potongan langganan dan transaksi tak terbayar, tanpa PPN, dan tanpa dikurangi penerimaan di muka. Dibayar tunai bulan itu, tanpa PPN masukan, tanpa utang, dan tanpa akrual. Disajikan di beban penjualan. Berbeda dari biaya layanan pembayaran 1% (K-35l) yang ada di beban pokok.
Input: L1.8.KOMISI_PCT.

**K-42† Promosi.** Dasar promosi × indeks inflasi (dasar 300, 200, dan 250 juta). Masuk dasar PPN masukan (K-81) dan utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Kosong (nol) di masukan ini.
Input: L1.8.LISTING (kosong).

**K-44† Isi beban penjualan.** Pengiriman lapis umum (nol) + komisi + promosi + listing (nol) + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (di masukan hanya kendaraan operasional, Januari dan Februari) + beban kerugian piutang (K-90; boleh negatif) + beban penjualan khusus engine (K-13, nol).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-operasi, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini satu departemen (`keuangan dan umum`) dan sembilan pos diisi: listrik dan air 45 juta, telepon dan internet 40 juta, ATK 25 juta, perjalanan 60 juta, jasa profesional 350 juta, perizinan 50 juta, asuransi non-operasi 30 juta, TI 220 juta, administrasi bank 15 juta (jumlah dasar 835 juta). Semuanya masuk dasar PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM (peralatan kantor).
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (600 juta × 25% = 150 juta per bulan). Tidak diindeks, dibayar tunai di bulan yang sama, tidak kena PPN, dan tidak masuk akrual maupun utang.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (petugas gerbang, jalur, dan terminal), TIDAK_LANGSUNG, STAF_PABRIK (staf operasi konsesi), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus; jumlah khusus kosong di OPS-75, jadi 90, 60, 25, 8, dan 30 orang tetap sepanjang horizon. Pekerja harian tidak dihitung per orang; biayanya mengikuti K-52. Jumlah orang **tidak** mengikuti kebutuhan staf (K-23a).
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (LANGSUNG 10%, TIDAK_LANGSUNG 5%, kelompok lain kosong).
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian.** Hanya untuk kelompok LANGSUNG, **di atas** gaji bulanannya. Upah harian = jam orang tipe yang berbasis upah JAM (K-23a; di masukan hanya `kapasitas terminal dan landasan`) × tarif jam harian (30.000) × indeks upah × (1 + skenario upah). Lajur jalan atau rel dan ruang komersial berbasis BULANAN, jadi jam orangnya tidak menimbulkan upah harian. Tidak ada tipe berbasis BORONG dan tidak ada tarif borongan layanan. Engine ini tidak punya biaya shift tambahan (K-22a), jadi angka ini sudah angka akhir yang masuk ke biaya SDM. Contoh Januari: 230.000 × 0,02 × 30.000 = 138.000.000; Februari: 160.000 × 0,02 × 30.000 × 1,04 = 99.840.000.
Input: L2.E5.BASIS_UPAH (juga atribut di `anggota.csv`), L1.9.TARIF_JAM_HARIAN, L2.E5.TARIF_BORONG, L2.E5.TARIF_BORONG_Q (keduanya kosong).

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok (dasar upah tanpa lembur). Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54† Bonus.** Sama dengan THR, memakai faktor bonus (2 untuk UMUM, 1 untuk kelompok lain) dan bulan bonus (di masukan: 12). Bulan bonus berada di luar horizon, jadi bonus hanya diakru dan utangnya bertambah setiap bulan tanpa pembayaran.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (JHT, JKK, JKM). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur dan upah harian. Di masukan ini batas Kesehatan (12 juta) mengikat untuk STAF_PABRIK dan UMUM, dan batas JP (10 juta) mengikat untuk STAF_PABRIK, JUAL, dan UMUM.
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian bulan itu, hanya LANGSUNG) × hari gaji belum dibayar (4) ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor (12) ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas, tanpa beban. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah langsung per tipe (K-33), lalu ke beban pokok penjualan bulan itu;
- TIDAK_LANGSUNG ke pool 1 (K-29);
- STAF_PABRIK ke pool 2 (K-29);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60† Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil **apa adanya** dari register aset (saldo per 31 Des 2026), sama dengan saldo pembuka neraca untuk aset itu. Untuk `gedung kantor dan gerbang` dan `peralatan tol dan sistem`, akumulasi pembukanya lebih kecil daripada penyusutan bulanan × jumlah bulan sejak perolehan; jangan dihitung ulang. Hak konsesi **bukan** aset register; ia dihitung di K-35d dan K-35e.
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini `peralatan gerbang baru` (tujuan PABRIK, umur 96 bulan, tanpa nilai sisa) dibelanjakan Januari (4 miliar) dan Februari (3 miliar) dan siap pakai Maret: 7 miliar tetap di AdP sampai akhir Februari.
Biaya konstruksi konsesi **tidak** termasuk belanja modal ini (K-35a).
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis, dihitung dari bulan perolehan. Aset dalam penyelesaian tidak disusutkan. Nilai sisa yang kosong berarti nol. Penyusutan per tujuan:
- PABRIK (gedung kantor dan gerbang, peralatan tol dan sistem, peralatan gerbang baru mulai Maret) ke pool 3 (K-29), lalu ke beban pokok lewat overhead per tipe atau beban kapasitas menganggur;
- JUAL (kendaraan operasional) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan operasional dilepas Maret dengan hasil 3,5 miliar; nilai bukunya akhir Februari 3.031.250.000, jadi **laba** 468.750.000.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini kendaraan patroli sewa (tujuan **PABRIK**) mulai Februari, 180 juta per bulan untuk 24 bulan, diskonto 12% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai untuk seluruh 24 bulan.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka (pembayaran pertama tidak didiskonto). Aset hak guna awal sama besar (di masukan ini 3.862.047.803).
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa. Karena bertujuan PABRIK, penyusutannya masuk pool 3 (K-29).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak, dan berhenti saat saldo pembuka habis. Di masukan ini sisa masa kosong, jadi saldo pembuka 300 juta dibagi 12 bulan = 25 juta per bulan; pembayaran Januari 1,8 miliar bermasa 12 bulan menambah 150 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL (kosong).

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, 14 pos K-45 + **biaya operasi tunai engine**, K-38) bulan itu × hari akrual (6) ÷ hari kalender. Akrual tanpa PPN.
Tidak masuk dasar akrual: pembelian bahan, biaya konstruksi, amortisasi hak, bagi hasil, tambahan provisi, pekerjaan pemeliharaan besar, denda, komisi, promosi, listing, beban penjualan khusus engine, biaya bersama, dan semua biaya SDM. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67† Provisi umum.** Terpisah dari provisi pemeliharaan besar konsesi (K-35i). Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70† Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Seluruh bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi, kecuali bagian yang dikapitalisasi ke hak konsesi (K-35c): bagian itu mengurangi beban keuangan (K-100) dan keluar di arus kas investasi sebagai bagian penambahan hak (K-103); pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas, nol). Bila kas itu di bawah kas minimum (40 miliar), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon 150 miliar − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Kas akhir = kas sebelum revolver + penarikan − pelunasan. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu; saldo pembuka nol). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Pada masukan ini revolver tidak bergerak di Januari (kas 60,96 miliar, saldo revolver nol), lalu ditarik di Februari (sekitar 15,63 miliar) dan di Maret (sekitar 13,97 miliar), sehingga kas akhir kedua bulan itu tepat 40 miliar. Penarikan Februari baru berbunga di Maret; penarikan Maret belum berbunga.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Setoran modal dan dividen kosong di masukan ini.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN (keduanya kosong).

---

## L. Pajak

**K-80† PPN keluaran.** Dasar per kanal = (pendapatan **neto** kanal (K-16) − penerimaan di muka yang diperhitungkan bulan itu + penerimaan di muka yang diterima bulan itu (K-18)) × porsi kena PPN kanal itu. PPN keluaran = jumlah dasar keenam kanal × tarif PPN (11%). Porsi kena PPN 1 untuk pengguna tunai, uang elektronik, maskapai dan operator kereta, dan penyewa komersial; 0 untuk pemberi konsesi dan konstruksi. Pendapatan konstruksi, kompensasi, bunga efektif, pembayaran ketersediaan, uang jaminan, dan hasil pelepasan aset **tidak** masuk dasar. Contoh Januari: (40.361.310.000 − 500.000.000 + 2.700.000.000) × 11% = 4.681.744.100.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan dan dasar pembelian non-bahan.** PPN masukan = (pembelian bahan + dasar pembelian non-bahan + belanja modal (K-61) + dasar PPN masukan konsesi) × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (di sini 1).
- Pembelian bahan = nilai pembelian material pemeliharaan (K-26), yaitu nilai yang **dibeli**, bukan yang dipakai.
- Dasar pembelian non-bahan (pos laporan, juga dasar utang lain-lain K-92) = 14 pos beban umum tunai (K-45) + biaya operasi tunai engine (K-38, **termasuk** biaya layanan pembayaran) + pengiriman lapis umum (nol) + promosi (K-42) + listing (nol) + beban penjualan khusus engine (nol).
- Dasar PPN masukan konsesi = biaya konstruksi ketiga perjanjian (K-35a, **biaya**, bukan pendapatan konstruksi) + pekerjaan pemeliharaan besar yang dibayar (K-35i). Bagian ini **tidak** masuk pos "pembelian non-bahan" dan tidak menimbulkan utang lain-lain.

Tidak masuk dasar mana pun: gaji, upah harian, BPJS, komisi, bagi hasil, kewajiban dan pembayaran tetap kepada pemberi konsesi, denda, bunga (termasuk yang dikapitalisasi), margin konstruksi, biaya dibayar di muka, sewa PSAK 116, imbalan kerja, alokasi biaya bersama, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldo pembuka 3 miliar disetor di Januari, saldo akhir Januari 1.383.123.494 disetor di Februari, saldo akhir Februari **negatif** (−129.100.248, lebih bayar) sehingga setoran Maret nol dan lebih bayar itu mengurangi saldo Maret.
Saldo awal: L1.13.SALDO_PPN.

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (150 juta per bulan) − rugi fiskal awal tahun (kosong). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh (22%). Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari).
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL (kosong).

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (2,8 miliar per bulan) dan pelunasan PPh 29 (4 miliar di Maret) dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer (210, 230, 240 juta; saldo pembuka 200 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Jadi manfaat 10 juta di Januari, 20 juta di Februari, dan 10 juta di Maret. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-75 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = (pendapatan **neto** kanal bulan itu (K-16) − penerimaan di muka yang diperhitungkan bulan itu (K-18)) × (1 + porsi kena PPN × tarif PPN; di sini 1,11) × hari piutang (DSO) ÷ hari kalender. DSO 1 (tunai), 2 (uang elektronik), 30 (maskapai dan operator kereta; di Februari 30/28, di atas 1), 15 (penyewa komersial). Kanal pemberi konsesi dan konstruksi tidak pernah punya piutang usaha: piutangnya dihitung di K-35f dan K-35j. Aset kontrak (K-19a) dan biaya layanan pembayaran (K-35l) tidak dikurangkan. Saldo cadangan kerugian per kanal = saldo piutang (termasuk PPN) × persen cadangan (maskapai dan operator kereta 1%, penyewa komersial 2%, kanal lain kosong). Beban kerugian piutang bulan itu = jumlah saldo cadangan akhir bulan itu − jumlah saldo cadangan akhir bulan lalu (negatif = pemulihan, terjadi di Januari dan Februari); disajikan di beban penjualan (K-44) dan nonkas. Penghapusan piutang tidak dimodelkan. Transaksi tak terbayar (K-12) mengurangi pendapatan, bukan lewat cadangan ini.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per kanal.

**K-91† Utang usaha.** Saldo = nilai pembelian material pemeliharaan bulan itu (K-81) × (1 + tarif PPN × porsi PPN masukan; di sini 1,11) × hari utang bahan (30) ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain.** Saldo = dasar pembelian non-bahan (K-81; jadi termasuk pool 4 sampai 10, energi langsung, dan biaya layanan pembayaran) × (1 + tarif PPN × porsi PPN masukan; di sini 1,11) × hari utang lain (30) ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang. Utang kontraktor konstruksi dihitung terpisah (K-35b).
Input: L1.14.DPO_LAIN.

**K-93† Uang muka lapis umum.** Uang muka pelanggan dan uang muka pemasok lapis umum kosong (nol) di masukan ini. Uang muka pelanggan yang hidup adalah penerimaan di muka di engine (K-18).
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK (keduanya kosong).

**K-94† Persediaan di neraca.** Persediaan = saldo Rp material pemeliharaan jalan dan rel (K-27). Tidak ada barang dalam proses, barang jadi, persediaan energi, dan cadangan penurunan nilai.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak, K-19a, + **piutang konsesi**, K-35f, + **piutang kompensasi**, K-35j) + piutang talangan (nol) + uang muka pemasok (nol) + biaya dibayar di muka + PPh final dibayar di muka (nol). Saldo PPN lebih bayar dan PPh badan lebih bayar **tidak** masuk sini (tetap bertanda di K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha + utang lain-lain + uang muka pelanggan lapis umum (nol) + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo bertanda, K-84) + saldo PPN (saldo bertanda, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine: penerimaan di muka (K-18) + uang jaminan (K-19) + utang pungutan (nol) + **utang kontraktor** (K-35b) + **utang bagi hasil** (K-35g) + **liabilitas konsesi** (K-35h) + **provisi pemeliharaan besar** (K-35i).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16; **termasuk** pendapatan konstruksi dan kompensasi)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba (rugi) pelepasan aset tetap (K-63) + bunga efektif piutang konsesi (K-35f) − denda pelayanan (K-35k) + input lain-lain − beban provisi umum (K-67)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman (berjangka dan revolver) + bunga sewa + akresi liabilitas konsesi (K-35h) + akresi provisi pemeliharaan besar (K-35i) − bunga dikapitalisasi (K-35c) − pendapatan bunga (input) − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap di register (semua tujuan) + penyusutan aset hak guna + **amortisasi hak konsesi** (K-35e). Yang dipakai adalah **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang menjadi beban kapasitas menganggur. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap di register + aset dalam penyelesaian + aset hak guna + **saldo hak konsesi ketiga perjanjian** (K-35d) + saldo pajak tangguhan neto (bertanda, K-85).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset tetap (K-63)
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja (pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba)
  - − laba selisih kurs nonkas, − perubahan nilai wajar derivatif di laba rugi + kas derivatif (semuanya nol)

  Karena itu bunga yang dibebankan, pajak, penerimaan di muka, uang jaminan, pembayaran biaya dibayar di muka, bagi hasil, pekerjaan pemeliharaan besar, pembayaran tetap kepada pemberi konsesi, dan semua perubahan piutang konsesi dan piutang kompensasi berada di operasi. Penambahan piutang konsesi dari konstruksi **mengurangi** arus kas operasi lewat kenaikan aset modal kerja.
- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN) − **penambahan hak konsesi** (K-35d) seluruhnya, yaitu bagian takberwujud pendapatan konstruksi termasuk marginnya, bunga dikapitalisasi, **dan** kewajiban tetap yang baru diakui walaupun nonkas (lawannya kenaikan liabilitas konsesi, ada di operasi).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen (setoran modal dan dividen nol). Di bulan mulai sewa bunga nol, jadi seluruh pembayaran adalah pokok.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81 (tanpa pembelian bahan, belanja modal, dan dasar PPN masukan konsesi).
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.
- OCI pengukuran kembali = − pengukuran kembali imbalan kerja; OCI lindung nilai nol.

---

