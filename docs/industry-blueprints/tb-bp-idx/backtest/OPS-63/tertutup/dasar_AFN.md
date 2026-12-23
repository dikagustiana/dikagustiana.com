## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan jual adalah **orang-bulan ditempatkan**; jumlah orang, orang-bulan, set seragam, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif per orang-bulan, harga seragam, biaya per kandidat, dan tarif jasa adalah harga **tanpa PPN**.

**K-02† Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, utang lain-lain, akrual, utang gaji, utang BPJS, aset kontrak, utang gaji tenaga jasa). Pos yang dihitung ulang dari hari tidak punya saldo bulan lalu selain yang diisi di `saldo_awal.csv`; bila tidak diisi, saldo pembukanya nol.

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05† Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (5, 4, 5), jadi 26, 24, dan 26 hari. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu). Hari kerja dipakai untuk jam tersedia orang dan jam alat tersedia (K-10, K-11). Posisi kosong (K-12) dan semua saldo berbasis hari (piutang, utang, akrual, stok, aset kontrak) memakai hari **kalender**.
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians biaya layanan dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Di masukan ini indeks inflasi 1,004; 1,010024; 1,01507412 dan indeks upah 1,06 di ketiga bulan. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), serta pool layanan tunai dasar dan tarif pool (K-29, K-29a).
- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam pekerja harian (K-52).
- Diindeks eskalasi kontrak, bukan inflasi atau upah: tarif per orang-bulan (K-13).
- Tidak diindeks (nilai nominal bulan itu): harga seragam, biaya per kandidat, beban penjualan khusus engine, uang muka kontrak diterima, biaya bersama, imbalan kerja, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Semua input skenario kosong di masukan ini (faktor 1). Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume dilayani dan ditagih, tidak termasuk orang-bulan tanpa tagihan (SKEN_VOL, K-12); tarif per orang-bulan (SKEN_HARGA, K-13); harga beli seragam (SKEN_BAHAN, K-24); utilitas operasi, bagian dasar dan bagian bertarif (SKEN_ENERGI, K-29, K-29a); dasar upah bulanan dan upah harian (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu; di OPS-52 tidak ada pembelian valas (K-17). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; di masukan ini seluruhnya kosong, jadi selisih kurs nol.
Input: L1.1.KURS, L2.E8.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## F. Beban penjualan

**K-40† Pengiriman.** Orang-bulan ditagih (volume setelah skenario, K-12 butir 4) per jenis klien × ongkos kirim per unit. Ongkosnya kosong di masukan ini, jadi pos ini **nol**.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Pendapatan neto jenis klien (K-16, jumlah atas lini; tidak dikurangi bagian yang belum ditagih atau yang dilunasi dari uang muka) × persen komisi jenis klien itu (di masukan hanya `klien ritel`, 1%). Dibayar tunai di bulan yang sama, tanpa PPN masukan, tanpa utang, dan tanpa akrual.
Input: L1.8.KOMISI_PCT.

**K-42† Promosi.** Dasar promosi (8 juta) × indeks inflasi. Masuk dasar PPN masukan (K-81) dan utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Kosong di masukan ini (nol).
Input: L1.8.LISTING (kosong).

**K-44† Isi beban penjualan.** Pengiriman (nol) + komisi (K-41) + promosi (K-42) + listing (nol) + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (di masukan hanya kendaraan pemasaran, Januari dan Februari) + beban kerugian piutang (K-90; boleh negatif) + beban penjualan khusus engine (K-18, jumlah semua jenis klien). Beban penjualan khusus engine masuk dasar PPN masukan dan utang lain-lain.

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-operasi, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini ada dua departemen dan tujuh pos yang berisi (sewa kantor, listrik dan air, telepon dan internet, ATK, jasa profesional, TI di kedua departemen, administrasi bank); jumlah dasarnya 57,5 juta per bulan. Semuanya masuk dasar PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM (peralatan kantor).
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (20 juta × 25% = 5 juta per bulan). Tidak diindeks, dibayar tunai di bulan yang sama, tidak kena PPN, dan tidak masuk akrual maupun utang.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (tenaga tetap di daftar gaji), TIDAK_LANGSUNG, STAF_PABRIK (staf penyelia operasi), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus; jumlah khusus kosong. LANGSUNG 484, 484, 492 orang; kelompok lain 8, 6, 6, dan 10 orang tetap sepanjang horizon. Jumlah orang LANGSUNG **diisi**, tidak mengikuti posisi kontrak, tenaga keluar, atau penambahan tenaga di lapis khusus. Tenaga pengganti dihitung di K-10, tidak menambah jumlah orang kelompok LANGSUNG, dan biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.

**K-51† Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (LANGSUNG dan TIDAK_LANGSUNG 5%, kelompok lain kosong) dan tidak terkait dengan jam lembur dibayar di K-10. Contoh LANGSUNG Januari: 484 × 4.700.000 × 1,06 × 1,05 = 2.531.852.400.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian tenaga pengganti.** Hanya untuk kelompok LANGSUNG, **di atas** gaji bulanannya. Upah harian = jumlah jam pekerja harian (K-10; hanya tenaga pengganti, sama dengan jam dibutuhkannya, **termasuk** jam untuk orang-bulan tanpa tagihan) × tarif jam harian (30.000) × indeks upah × (1 + skenario upah). Engine ini tidak punya upah borongan dan tidak punya biaya shift (K-11a), jadi angka ini sudah angka akhir yang masuk ke biaya SDM. Contoh Januari: 8.537,7464516 jam × 30.000 × 1,06 = 271.500.337,16.
Input: L1.9.TARIF_JAM_HARIAN; jamnya dari K-10.

**K-53† THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok (dasar upah tanpa lembur). Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54† Bonus.** Sama dengan THR, memakai faktor bonus (**nol untuk LANGSUNG**, 0,5 untuk TIDAK_LANGSUNG, 1 untuk kelompok lain) dan bulan bonus (di masukan: 2). Jadi seluruh utang bonus (saldo pembuka + akrual Januari + akrual Februari) dibayar di Februari, dan di akhir Maret saldonya hanya akrual Maret.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (JHT, JKK, JKM). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur dan upah harian. Di masukan ini batas Kesehatan (12 juta) mengikat untuk kelompok UMUM, dan batas JP (10 juta) mengikat untuk STAF_PABRIK dan UMUM. Iuran bagian karyawan, potongan PPh 21, dan iuran atas pekerja harian tidak dimodelkan.
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian bulan itu, hanya LANGSUNG) × hari gaji belum dibayar (5) ÷ hari kalender, untuk **kelima** kelompok termasuk LANGSUNG. Utang gaji tenaga jasa di engine (K-34) dihitung tersendiri dan ditambahkan, bukan pengganti saldo ini. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor (10) ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57† Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan (22 juta) diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum dan bersifat nonkas. Pembayaran pesangon (35 juta di Februari) mengurangi liabilitas dan kas, tanpa beban. Pengukuran kembali (positif = liabilitas naik; 12 juta di Maret) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah langsung per lini penempatan dan beban tenaga menganggur (K-33), keduanya beban pokok penjualan bulan itu;
- TIDAK_LANGSUNG ke pool 1 (K-29), kecuali bagian yang dikapitalisasi sebagai aset pengembangan (K-28);
- STAF_PABRIK ke pool 2 (K-29), kecuali bagian yang dikapitalisasi (K-28);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60† Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil apa adanya dari register aset (saldo per 31 Des 2026), sama dengan saldo pembuka neraca untuk aset itu; akumulasi tidak dihitung ulang dari tanggal perolehan.
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo aset dalam penyelesaian (AdP) aset itu, termasuk belanja bulan itu, dipindah ke harga perolehan. Di masukan ini kendaraan patroli baru dibelanjakan Januari (280 juta) dan Februari (140 juta) dan siap pakai Februari: AdP 280 juta di akhir Januari dan nol sesudahnya.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis, dihitung dari bulan perolehan. Aset dalam penyelesaian tidak disusutkan. Nilai sisa yang kosong berarti nol. Penyusutan per tujuan:
- PABRIK (peralatan pos dan komunikasi, kendaraan antar-jemput, kendaraan patroli baru mulai Februari) ke pool penyusutan peralatan layanan (pool 3, K-29), lalu ke beban pokok lewat overhead per lini; tidak ada bagian yang masuk persediaan;
- JUAL (kendaraan pemasaran) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Aset pengembangan kelolaan engine tidak dicatat di register ini (K-28). Jumlah unit peralatan di K-11 diisi tersendiri dan tidak dihitung dari register ini.
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan pemasaran dilepas Maret dengan hasil 150 juta; nilai bukunya akhir Februari 140 juta, jadi **laba** 10 juta.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini kantor cabang dan mes (tujuan **PABRIK**) mulai Februari, 30 juta per bulan untuk 36 bulan, diskonto 12% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai untuk seluruh 36 bulan.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka (pembayaran pertama tidak didiskonto). Aset hak guna awal sama besar (di masukan ini 912.257.402,63).
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa. Karena bertujuan PABRIK, penyusutannya masuk pool 3 (K-29).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak, dan berhenti saat saldo pembuka habis. Di masukan ini saldo pembuka 9 juta ÷ sisa masa 3 bulan = 3 juta per bulan (habis di Maret), dan pembayaran Januari 36 juta bermasa 12 bulan menambah 3 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, 14 pos K-45 + overhead tunai engine) bulan itu × hari akrual (5) ÷ hari kalender. **Overhead tunai engine** = pool layanan tunai (pool 4–10, bagian dasar dan bagian bertarif, K-29a) + biaya rekrutmen semua lini (K-27) + biaya perjalanan dinas dan subkontraktor (nol). Akrual tanpa PPN.
Tidak masuk dasar akrual: pembelian seragam, komisi, promosi, beban penjualan khusus engine, biaya bersama, semua biaya SDM, dan kapitalisasi aset pengembangan. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68† Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas, nol). Bila kas itu di bawah kas minimum (1 miliar), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon 3,5 miliar − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Kas akhir = kas sebelum revolver + penarikan − pelunasan. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu; saldo pembuka 400 juta). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Pada masukan ini revolver dilunasi sebagian di Januari, ditarik di Februari, dan ditarik besar di Maret (THR dan dividen; kas sebelum revolver negatif), sehingga kas akhir **tepat 1 miliar di ketiga bulan**.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan penagihan. Dasar = **dasar tagihan** per jenis klien (K-19 butir 5, bukan pendapatan neto) × porsi kena PPN jenis klien itu (1 untuk keempatnya). PPN keluaran = dasar × tarif PPN (11%), atas **seluruh** tagihan, bukan hanya atas markup atau imbalan jasa. Uang muka kontrak diterima (K-19 butir 2) dan pendapatan yang diakui dari uang muka **tidak** dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan dan dasar pembelian non-bahan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. PPN masukan = (pembelian bahan + dasar pembelian non-bahan + belanja modal register aset, K-61) × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (90%). Satu porsi berlaku untuk semua jenis pembelian.
- Pembelian bahan = nilai pembelian seragam (K-24), yaitu nilai yang **dibeli**, bukan yang dipakai.
- Dasar pembelian non-bahan = 14 pos beban umum tunai (K-45) + overhead tunai engine (K-66: pool 4–10 dan biaya rekrutmen) + pengiriman (nol) + promosi (K-42) + listing (nol) + beban penjualan khusus engine (K-18).

Kapitalisasi aset pengembangan (K-28) **tidak** masuk dasar. Tidak masuk juga: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi biaya bersama, penyusutan dan amortisasi, dan pajak. PPN yang tidak dapat dikreditkan (10%) tidak ditambahkan ke beban mana pun.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif; saldo pembuka 330 juta disetor Januari); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldonya positif di ketiga bulan.

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (4 juta per bulan) − rugi fiskal awal tahun (50 juta, angka tetap untuk setahun, dikurangkan sekali dari angka kumulatif). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh (22%). Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Koreksi fiskal positif menambah penghasilan kena pajak.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (40 juta per bulan) dan pelunasan PPh 29 (20 juta di Maret) dibayar tunai sesuai input bulanan. Utang PPh akhir = awal (25 juta) + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldonya positif di Januari dan **negatif** di Februari dan Maret; saldo negatif itu mengurangi liabilitas modal kerja. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer (pembuka 10 juta; lalu 8, 5, dan −2 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu (2, 3, dan 7 juta); nonkas. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi. Saldo negatif di Maret tidak dipindah ke liabilitas.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di OPS-52 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per jenis klien = **dasar tagihan** jenis klien bulan itu (K-19 butir 5, bukan pendapatan neto) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. DSO klien manufaktur 45, perkantoran 30, ritel 60, dan jasa keuangan 30 hari; faktor hari boleh di atas 1 (mis. 60 ÷ 31), dan saldo tetap dihitung dari tagihan bulan itu saja. Piutang termasuk PPN dan tidak dikurangi komisi atau beban penjualan; aset kontrak (K-19) tidak dikurangkan lagi. Cadangan kerugian per jenis klien = saldo piutang × persen cadangan. Beban kerugian piutang bulan itu = jumlah cadangan akhir − jumlah cadangan bulan lalu (negatif = pemulihan, terjadi di Maret); disajikan di beban penjualan (K-44) dan nonkas. Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per jenis klien.

**K-91† Utang usaha bahan.** Saldo = nilai pembelian seragam bulan itu (K-24, K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan (30) ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain (20) ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal dan kapitalisasi aset pengembangan tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka lapis umum.** Uang muka pemasok diisi sebagai saldo akhir bulan (15, 15, 10 juta; pembuka 12 juta); perubahannya adalah arus kas operasi. Uang muka pelanggan lapis umum kosong (nol); uang muka kontrak dicatat di engine (K-19).
Input: L1.14.UM_PELANGGAN (kosong), L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo Rp seragam dan perlengkapan (K-25). Tidak ada barang dalam proses, barang jadi, atau penyisihan penurunan nilai.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak semua jenis klien, K-19; uang muka dinas nol, K-26) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap bertanda di liabilitas modal kerja (K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha bahan (K-91) + utang lain-lain (K-92) + uang muka pelanggan lapis umum (nol) + akrual + utang THR + utang gaji (K-56) + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (liabilitas kontrak semua jenis klien, K-19, **dan** utang gaji tenaga jasa, K-34).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain (3 juta di Februari) − beban provisi (K-67); engine tidak menyumbang pos ini
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman (berjangka dan revolver) + bunga sewa − pendapatan bunga − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja, K-57)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + amortisasi aset pengembangan kelolaan engine (K-28), yaitu **seluruh** penyusutan dan amortisasi yang terjadi bulan itu. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + aset pengembangan kelolaan engine (K-28) + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset register (K-63; rugi ditambahkan)
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, aset kontrak, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk liabilitas kontrak dan utang gaji tenaga jasa)
  - − pengukuran kembali imbalan kerja (12 juta di Maret: pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba, jadi dikurangkan)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), uang muka kontrak diterima, dan pembayaran biaya dibayar di muka berada di operasi. Biaya SDM yang dikapitalisasi tidak ada di laba bersih dan tidak ada di operasi; ia muncul di investasi.
- **Investasi** = hasil pelepasan aset tetap register − belanja modal register (tanpa PPN) − biaya pengembangan yang dikapitalisasi bulan itu (K-28).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104† Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81 (tanpa pembelian bahan dan belanja modal).
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.
- OCI pengukuran kembali = − pengukuran kembali imbalan kerja; OCI lindung nilai nol.

---

