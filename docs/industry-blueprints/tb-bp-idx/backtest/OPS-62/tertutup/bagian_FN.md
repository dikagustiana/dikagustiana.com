## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Kosong (nol) di OPS-62; biaya angkut ada di beban pokok E6. Bila diisi: (ton terolah E5 + trip E6) per kanal × ongkos kirim per unit.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Pendapatan neto kanal (K-16) × persen komisi kanal itu. Di masukan ini hanya material, 2% (21.600.000; 19.200.000; 24.000.000). Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

[[K-42]]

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

[[K-51]]

**K-52† Upah harian dan premi.** Hanya untuk kelompok LANGSUNG. Jumlahnya = bagian E5 + bagian E6, masing-masing × indeks upah × (1 + skenario upah):
- **E5** (pos rinci upah variabel E5) = jam orang jalur berbasis upah `JAM` × tarif jam harian (25.000). Hanya jalur sortir berbasis JAM; jalur timbun berbasis BULANAN (tanpa upah harian). Januari 911 × 25.000 = 22.775.000. Upah borongan kosong.
- **E6** (pos rinci upah variabel E6) = jumlah atas truk dan kanal dari trip **sendiri** × (jam harian per trip × tarif jam harian + premi lembur per trip). Jam harian hanya truk umum × umum (1 jam). Januari: 750,8475 × (25.000 + 40.000) + 45 × 40.000 + 194 × 120.000 = 73.885.087,5.

Kedua engine tidak punya biaya shift tambahan.
Input: L3.OPS62.BASIS_UPAH_FASILITAS (mengisi L2.E5.BASIS_UPAH; atribut `anggota.csv` berisi hal yang sama), L3.OPS62.PREMI_LEMBUR_TRIP (mengisi L2.E6.PREMI_LAYANAN), L2.E6.JAM_ORANG_LAYANAN, L1.9.TARIF_JAM_HARIAN; kosong: L2.E5.TARIF_BORONG, L2.E5.TARIF_BORONG_Q. Jangan mengisi L2.E5.BASIS_UPAH dan L2.E6.PREMI_LAYANAN.

[[K-53]]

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

[[K-60]]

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

[[K-70]]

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

[[K-87]]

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

