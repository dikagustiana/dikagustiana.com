
## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Volume jual per jenis order × ongkos kirim per unit. Di OPS-37 pos ini **kosong (nol)**: biaya mengangkut adalah beban pokok engine (bagian C).
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Pendapatan neto jenis order (K-16) × persen komisi jenis order itu (di masukan hanya `order spot`, 2%). Dibayar tunai bulan itu, tanpa PPN masukan, tanpa utang, dan tanpa akrual. Dasarnya sudah termasuk surcharge dan waktu tunggu serta sudah dikurangi potongan dan klaim, dan mencakup trip vendor.
Input: L1.8.KOMISI_PCT.

**K-42† Promosi.** Dasar promosi × indeks inflasi (dasar 15 juta per bulan). Kena PPN masukan dan masuk utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per jenis order per bulan, tidak diindeks (di masukan hanya `kontrak dedicated`, 10 juta di Februari, misalnya biaya mengikuti tender). Kena PPN masukan dan masuk utang lain-lain, tidak masuk akrual.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman lapis umum (nol) + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (di masukan ini hanya kendaraan pemasaran, Januari dan Februari) + beban kerugian piutang (K-90; boleh negatif) + beban penjualan khusus engine (K-18).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-armada, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini tujuh pos diisi, untuk dua departemen: `keuangan` (sewa kantor 20 juta, jasa profesional 15 juta, TI 9 juta, administrasi bank 1,5 juta) dan `SDM dan umum` (listrik dan air 6 juta, telepon dan internet 4 juta, ATK 2,5 juta, TI 3 juta). Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM (peralatan kantor).
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (20 juta × 25% per bulan). Tidak diindeks, dibayar tunai di bulan yang sama, tidak kena PPN, dan tidak masuk akrual maupun utang.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (sopir), TIDAK_LANGSUNG (mekanik dan pengawas), STAF_PABRIK (staf pool dan operasi armada), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus; jumlah khusus kosong di OPS-37, jadi 165, 10, 12, 8, dan 14 orang tetap sepanjang horizon. Jumlah sopir **tidak** mengikuti kebutuhan awak (K-11).
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (LANGSUNG 10%, TIDAK_LANGSUNG 5%, kelompok lain kosong).
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan premi sopir.** Hanya untuk kelompok LANGSUNG, di atas gaji bulanan sopir.
- Jam awak per trip, per kelas × jenis order = jam jalan per trip + jam henti per trip.
- Jumlah jam awak = jumlah atas semua kelas dan jenis order dari (**trip armada sendiri**, K-12 × jam awak per trip). Tidak dikalikan jumlah sopir per truk.
- Premi sopir = jumlah atas semua kelas dan jenis order dari (trip armada sendiri × premi sopir per trip).
- Upah harian dan premi = (jumlah jam awak × tarif jam harian + premi sopir) × indeks upah × (1 + skenario upah).

Trip vendor tidak menimbulkan upah harian maupun premi. Engine ini tidak punya biaya shift tambahan (K-11a), jadi angka ini sudah angka akhir yang masuk ke biaya SDM.
Input: L3.OPS37.JAM_JALAN_TRIP, L3.OPS37.JAM_HENTI_TRIP (jumlahnya mengisi L2.E6.JAM_ORANG_LAYANAN; jangan mengisi L2.E6.JAM_ORANG_LAYANAN), L3.OPS37.PREMI_SOPIR_TRIP (mengisi L2.E6.PREMI_LAYANAN; jangan mengisi L2.E6.PREMI_LAYANAN), L1.9.TARIF_JAM_HARIAN.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok (dasar upah tanpa lembur). Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54† Bonus.** Sama dengan THR, memakai faktor bonus (0,5 untuk LANGSUNG dan TIDAK_LANGSUNG, 1 untuk kelompok lain) dan bulan bonus (di masukan: 2). Jadi seluruh utang bonus dibayar di Februari dan utangnya mulai terkumpul lagi di Maret.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (JHT, JKK, JKM). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur, upah harian, dan premi sopir. Di masukan ini batas JP (10 juta) mengikat untuk kelompok UMUM; batas Kesehatan (12 juta) tidak mengikat.
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan premi bulan itu, hanya LANGSUNG) × hari gaji belum dibayar (5) ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor (10) ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas, tanpa beban. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian dan premi (hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah awak per kelas (K-33), lalu ke beban pokok penjualan bulan itu;
- TIDAK_LANGSUNG ke pool 1 (K-29);
- STAF_PABRIK ke pool 2 (K-29);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60† Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil **apa adanya** dari register aset (saldo per 31 Des 2026). Untuk keempat kelas armada lama, akumulasi pembuka di masukan lebih kecil daripada penyusutan bulanan × jumlah bulan sejak perolehan; jangan dihitung ulang atau disesuaikan. Register ini memuat truk lama, tidak termasuk unit kelolaan engine (bagian D).
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini peralatan bengkel baru (tujuan PABRIK, umur 60 bulan, nilai sisa 20 juta) dibelanjakan Januari (120 juta) dan Februari (150 juta) dan siap pakai Februari. Pembelian truk lewat engine **bukan** bagian pos ini (K-28a).
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis, dihitung dari bulan perolehan, bukan dari akumulasi. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (empat kelas armada lama, peralatan bengkel baru) ke pool 3 (K-29), lalu ke beban pokok lewat overhead per kelas atau beban kapasitas menganggur;
- JUAL (kendaraan pemasaran) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Pelepasan 2 truk engkel (K-10, K-28b) tidak mengurangi penyusutan armada lama di register.
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan pemasaran dilepas Maret dengan hasil 150 juta.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini sewa lahan pool (tujuan **PABRIK**) mulai Februari, 25 juta per bulan untuk 36 bulan, diskonto 12% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai untuk seluruh 36 bulan.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka (pembayaran pertama tidak didiskonto). Aset hak guna awal sama besar.
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa. Karena bertujuan PABRIK, penyusutannya masuk pool 3 (K-29).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak, dan berhenti saat saldo pembuka habis. Di masukan ini sisa masa diisi 2 bulan: 6 juta ÷ 2 = 3 juta di Januari dan Februari, nol di Maret. Pembayaran Januari 24 juta bermasa 12 bulan menambah 2 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, 14 pos K-45 + **biaya operasi tunai engine**) bulan itu × hari akrual (5) ÷ hari kalender. Akrual tanpa PPN.

Biaya operasi tunai engine = pool armada tunai (pool 4 sampai 9: asuransi, izin, pemeliharaan pool dan bengkel, telematika, utilitas, rumah tangga; termasuk bagian bertarif K-29a) + jumlah semua kelas dari: servis dan suku cadang (K-26) + biaya rute + penanganan muatan (K-24) + sewa truk vendor (K-25) + biaya darurat di jalan (K-27, bruto). Istilah ini dipakai lagi di K-81 dan K-92. **Uang jalan dan tol tidak termasuk**, karena dibayar tunai lewat kasbon (K-24).

Saldo pembuka akrual (180 juta) ditetapkan sebelum ketentuan uang jalan ini dan masih menurut cara lama; ia dipakai apa adanya dan tidak dihitung ulang. Perubahan saldo di Januari karena itu memuat penyesuaian sekali yang masuk arus kas operasi dan kas Januari. Hal yang sama berlaku untuk utang lain-lain (K-92).

Tidak masuk dasar akrual: uang jalan dan tol, pembelian input operasi (solar, ban, pelumas), komisi, promosi, listing, beban penjualan khusus engine, biaya bersama, dan semua biaya SDM. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas, nol). Bila kas itu di bawah kas minimum (1,5 miliar), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon 3 miliar − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Kas akhir = kas sebelum revolver + penarikan − pelunasan. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu; saldo pembuka 800 juta). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Hitung bulan demi bulan: pada masukan ini tidak semua bulan searah.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL (kosong), L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan trip terjadi. Dasar = pendapatan neto per jenis order (K-16: tarif dasar + surcharge + waktu tunggu − potongan − klaim susut) × porsi kena PPN jenis order itu. PPN keluaran = dasar × tarif PPN (11%). Di masukan ini porsi kena PPN 1 untuk ketiga jenis order. Klaim asuransi yang pulih, hasil pelepasan unit, dan pendapatan lain tidak kena PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian input operasi + dasar pembelian non-bahan + belanja modal lapis umum (K-61) + pengeluaran aset kelolaan engine (K-28c: pembelian truk K-28a; perawatan besar nol).
- Pembelian input operasi = jumlah nilai pembelian solar, ban, dan pelumas (K-22), yaitu nilai yang **dibeli**, bukan yang dipakai.
- Dasar pembelian non-bahan = 14 pos beban umum tunai (K-45) + biaya operasi tunai engine (K-66, tanpa uang jalan dan tol) + pengiriman lapis umum (nol) + promosi + listing + beban penjualan khusus engine (K-18).

PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (0,9). Satu porsi berlaku untuk semua jenis pembelian.
Tidak masuk dasar PPN masukan: uang jalan dan tol (K-24), gaji, upah harian dan premi, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi biaya bersama, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset.

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (5 juta per bulan) − rugi fiskal awal tahun (60 juta, dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh (22%). Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Rugi fiskal awal adalah angka tetap untuk setahun, dikurangkan **sekali** dari angka kumulatif, bukan setiap bulan dari laba bulanan.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (120 juta per bulan) dan pelunasan PPh 29 (60 juta di Maret) dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer (12, 9, 5 juta; saldo pembuka 15 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-37 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per jenis order = pendapatan neto jenis order bulan itu (K-16) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. DSO 45 (`kontrak dedicated`), 30 (`order spot`), 21 (`muatan balik`); faktor hari boleh di atas 1. Saldo cadangan kerugian per jenis order = saldo piutang × persen cadangan (1%, 2%, 2%). Beban kerugian piutang bulan itu = jumlah saldo cadangan akhir bulan itu − jumlah saldo cadangan akhir bulan lalu (boleh negatif = pemulihan); disajikan di beban penjualan (K-44) dan nonkas. Penghapusan piutang tidak dimodelkan. Pendapatan truk vendor ikut piutang.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per jenis order.

**K-91† Utang usaha.** Saldo = pembelian input operasi bulan itu (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan (14) ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain.** Saldo = dasar pembelian non-bahan (K-81; jadi termasuk sewa truk vendor, servis, biaya rute, penanganan, dan biaya darurat, tetapi **tidak** termasuk uang jalan dan tol) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain (21) ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal, pembelian truk, serta uang jalan dan tol tidak menimbulkan utang. Saldo pembuka utang lain-lain (650 juta) masih menurut cara lama dan dipakai apa adanya, sehingga kas Januari memuat penyesuaian sekali (K-66).
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pelanggan (di masukan hanya `order spot`: 40, 30, 45 juta) dan uang muka pemasok (30, 30, 20 juta) diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model. Kasbon sopir ada di K-24, bukan di sini.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = jumlah saldo Rp persediaan input operasi (solar, ban, pelumas; K-23). Tidak ada persediaan lain.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (kasbon sopir K-24 + piutang klaim asuransi K-27) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). Saldo PPN lebih bayar dan PPh badan lebih bayar **tidak** masuk sini (tetap bertanda di K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo bertanda, K-84) + saldo PPN (saldo bertanda, K-82) + utang PPh final (nol) + provisi. Engine ini tidak punya liabilitas operasi lain.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset tetap (K-63) + laba (rugi) pelepasan unit kelolaan engine (K-28b) + klaim asuransi yang pulih (K-27) + input lain-lain, dikurangi beban provisi (K-67)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman (berjangka dan revolver) + bunga sewa − pendapatan bunga − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap di register (semua tujuan) + penyusutan aset hak guna + penyusutan unit armada baru kelolaan engine (K-28a) + amortisasi perawatan besar (nol). Yang dipakai adalah **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang menjadi beban kapasitas menganggur. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap di register + aset dalam penyelesaian + aset hak guna + aset tetap kelolaan engine (K-28c) + saldo pajak tangguhan neto (bertanda, K-85).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset tetap (K-63)
  - − laba (rugi) pelepasan unit kelolaan engine (K-28b)
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja (pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba)
  - − laba selisih kurs nonkas, − perubahan nilai wajar derivatif di laba rugi + kas derivatif (semuanya nol)

  Karena itu bunga, pajak, PPN atas pembelian (termasuk atas belanja modal dan pembelian truk), klaim asuransi yang pulih, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal − pengeluaran aset kelolaan engine (pembelian truk, tanpa PPN) + hasil kas pelepasan unit kelolaan engine.
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen (dividen 1,5 miliar di Maret). Di bulan mulai sewa bunga nol, jadi seluruh pembayaran adalah pokok.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81 (tanpa pembelian input, belanja modal, dan pembelian truk).
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.
- OCI pengukuran kembali = − pengukuran kembali imbalan kerja; OCI lindung nilai nol.

---

