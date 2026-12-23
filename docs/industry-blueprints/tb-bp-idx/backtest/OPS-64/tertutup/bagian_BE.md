## B. Struktur engine, jasa manajemen, dan biaya pendukung

Engine E9 adalah engine **induk usaha (holding)**. Ia tidak memproduksi, tidak membeli bahan, dan tidak menyimpan persediaan. Uangnya bergerak lewat tiga jalur: (1) jasa manajemen kepada entitas anak, yang menjadi pendapatan bersih lapis umum; (2) investasi pada investee (penyertaan dan investasi keuangan), yang menghasilkan dividen, bagian laba, perubahan nilai wajar, bunga, dan laba rugi pelepasan; (3) pinjaman kepada entitas anak dan titipan kas dari entitas anak. Hasil jalur 2 dan 3 dikumpulkan sebagai **pendapatan investasi neto** (K-36) dan disajikan di luar pendapatan bersih.

**K-10 Dimensi dan metode investee.**
- Investee `b`: setiap investee punya **satu** metode pengukuran yang sama selama horizon, ditulis persis salah satu dari: `BIAYA` (entitas anak di laporan tersendiri), `EKUITAS` (asosiasi dan ventura bersama), `NW_LR` (investasi nilai wajar melalui laba rugi), `NW_OCI` (investasi nilai wajar melalui penghasilan komprehensif lain). Investee tanpa metode yang sah tidak menghasilkan akuisisi, pelepasan, dividen, bagian laba, nilai wajar, atau penurunan nilai sama sekali; karena itu setiap investee wajib bermetode sah (bagian P).
- Per investee ada empat saldo: lembar dimiliki, nilai tercatat penyertaan (hanya untuk BIAYA dan EKUITAS), nilai tercatat investasi nilai wajar (hanya untuk NW_LR dan NW_OCI), dan piutang dividen. Saldo pembuka nilai tercatat penyertaan investee NW wajib nol, dan saldo pembuka nilai tercatat nilai wajar investee BIAYA atau EKUITAS wajib nol.
- Pinjaman `q`: satu anggota per perjanjian pinjaman kepada entitas anak.
- Kanal `c`: kanal jasa kepada pihak berelasi; dipakai bersama lapis umum (piutang, porsi kena PPN, komisi, uang muka pelanggan, listing).

Input: L3.OPS64.INVESTEE (mengisi L2.E9.INVESTEE), L3.OPS64.PINJAMAN (mengisi L2.E9.PINJAMAN), L3.OPS64.KANAL (mengisi L2.E9.KANAL), L3.OPS64.METODE_INVESTEE (mengisi L2.E9.METODE; jangan mengisi L2.E9.METODE; cara menulisnya di bagian P).

**K-11 Satuan engine.** "Lembar" adalah satuan kepemilikan: lembar saham untuk penyertaan dan saham, unit nominal untuk obligasi. Lembar boleh pecahan. Harga beli, harga jual, dan harga pasar adalah harga per lembar dalam rupiah. Persentase kepemilikan, persen jasa, persen biaya transaksi, rasio pembayaran dividen, suku bunga, dan tarif pajak final ditulis sebagai pecahan; suku bunga adalah tarif **tahunan**.

**K-12 Pendapatan jasa manajemen.** Per kanal: pendapatan jasa = dasar jasa menurut perjanjian (mis. pendapatan atau biaya entitas anak) × (1 + skenario volume) × persen jasa × (1 + skenario harga). Tidak diindeks inflasi. Diakui pada bulan itu. Pendapatan jasa adalah pendapatan usaha lapis umum: kena PPN keluaran menurut porsi kena PPN kanal (K-80), menimbulkan piutang menurut hari piutang kanal (K-90), dan menjadi dasar komisi kanal (K-41).
Input: L3.OPS64.DASAR_FEE (mengisi L2.E9.DASAR_JASA), L3.OPS64.PERSEN_FEE (mengisi L2.E9.PERSEN_JASA). Jangan mengisi L2.E9.DASAR_JASA dan L2.E9.PERSEN_JASA.

**K-16 Pendapatan bersih.** Pendapatan bersih di laporan = jumlah pendapatan jasa manajemen semua kanal (K-12). Pendapatan neto per kanal (dasar komisi) = pendapatan jasa kanal itu; dasar piutang dan dasar PPN keluaran per kanal = pendapatan jasa kanal itu × (1 − porsi penjualan internal) = pendapatan jasa, karena porsi internal kosong (K-17). Dividen, bunga, bagian laba, nilai wajar, dan laba pelepasan **bukan** pendapatan bersih; semuanya masuk pendapatan investasi neto (K-36).

**K-17 Blok dan isian yang tidak dipakai.** Netral bila kosong:
- porsi penjualan internal per kanal (kosong; bila diisi, mengurangi pendapatan bersih, beban pokok, dasar piutang, dasar PPN keluaran, dan dasar PPN masukan sekaligus).

Engine ini juga tidak mengekspor angka ke pos lapis umum berikut, sehingga pos itu selalu nol apa pun isiannya di lapis umum: unit terjual (pengiriman K-40 selalu nol), upah harian dan borongan (K-52), kebutuhan operator dan pekerja harian (hanya cek, memo), pembelian bahan dan saldo persediaan (K-91, K-94), overhead tunai engine (K-66), beban penjualan khusus engine (K-44), aset operasi lain engine, laba rugi lain engine, aset tetap dan penyusutan engine (K-101), beban keuangan engine, kas dibatasi engine, dan bunga dikapitalisasi.
Input (kosong): L2.E9.PORSI_INTERNAL.

**K-18 Biaya jasa pendukung investasi.** Penilai, konsultan, dan kustodian: beban = anggaran dasar × indeks inflasi (K-07). Dibayar tunai pada bulan yang sama: **tidak** masuk dasar PPN masukan, utang lain-lain, atau akrual. Disajikan sebagai pengurang pendapatan investasi neto (K-36), bukan di beban pokok penjualan (K-37) dan bukan di beban umum (K-45).
Input: L2.E9.BIAYA_PENDUKUNG_DASAR.

---

## C. Investee: lembar, akuisisi, dan pelepasan

**K-20 Lembar dan persentase kepemilikan.** Per investee:
- Lembar akhir = lembar akhir bulan lalu + lembar dibeli (K-21) − lembar dilepas. Lembar dilepas diisi langsung dan wajib tidak melebihi lembar akhir bulan lalu + lembar dibeli.
- Persentase kepemilikan = lembar akhir **bulan itu** ÷ lembar beredar investee (diisi per investee per bulan). Persentase ini hanya dipakai bagian laba (K-27).

Lembar beredar adalah pembagi di sini dan di dividen per lembar (K-24), sehingga wajib tidak nol di **setiap** investee setiap bulan, juga obligasi.
Input: L3.OPS64.LEMBAR_BEREDAR (hasilnya mengisi L2.E9.PERSEN; jangan mengisi L2.E9.PERSEN), L2.E9.LEMBAR_JUAL.
Saldo awal: lembar per investee (L2.E9.LEMBAR_AKHIR di `saldo_awal.csv`).

**K-21 Akuisisi dan biaya transaksi.** Per investee, per bulan:
- Lembar dibeli = anggaran investasi ÷ harga beli per lembar, **bila harga beli diisi** bulan itu; bila harga beli kosong, lembar dibeli nol (anggaran tidak dibelikan lembar). Harga beli diisi lebih dari nol atau dikosongkan, tidak diisi nol.
- Harga akuisisi = lembar dibeli × harga beli (jadi sama dengan anggaran bila harga beli diisi).
- Biaya transaksi = anggaran investasi × persen biaya transaksi. Biaya ini dihitung dari anggaran **walaupun harga beli kosong**.
- Perlakuan menurut metode:
  - BIAYA dan EKUITAS: harga akuisisi + biaya transaksi menambah nilai tercatat penyertaan (dikapitalisasi);
  - NW_OCI: harga akuisisi + biaya transaksi menambah nilai tercatat nilai wajar sebelum pengukuran ulang (K-28);
  - NW_LR: hanya harga akuisisi menambah nilai tercatat nilai wajar; biaya transaksi dibebankan bulan itu sebagai "beban biaya transaksi investasi" (pengurang pendapatan investasi neto, K-36).
- Kas akuisisi yang dikapitalisasi (bagian kapitalisasi di atas) dibayar tunai bulan itu dan masuk **arus kas investasi** (K-38). Biaya transaksi NW_LR juga dibayar tunai bulan itu, tetapi lewat arus kas operasi (sebagai beban). Tidak ada utang akuisisi dan tidak ada PPN masukan atas akuisisi atau biaya transaksi.

Input: L3.OPS64.ANGGARAN_INVESTASI, L2.E9.HARGA_BELI, L3.OPS64.BIAYA_TRANS_PCT (hasilnya mengisi L2.E9.LEMBAR_BELI dan L2.E9.TRANS; jangan mengisi L2.E9.LEMBAR_BELI dan L2.E9.TRANS).

**K-22 Pelepasan.** Per investee:
- Hasil pelepasan = lembar dilepas × harga jual per lembar. Diterima tunai bulan itu, masuk arus kas investasi (K-38), tanpa PPN keluaran.
- Porsi dilepas = lembar dilepas ÷ lembar akhir **bulan lalu**, paling banyak 1; bila lembar akhir bulan lalu nol, porsi dilepas nol. Lembar yang dibeli bulan itu tidak ikut pembagi.
- Nilai tercatat dilepas = nilai tercatat akhir **bulan lalu** × porsi dilepas (nilai tercatat penyertaan untuk BIAYA dan EKUITAS; nilai tercatat nilai wajar untuk NW_LR dan NW_OCI). Akuisisi, bagian laba, dividen, nilai wajar, dan penurunan nilai bulan itu tidak ikut dasar ini (biaya rata-rata atas saldo awal bulan).
- Laba (rugi) pelepasan ke laba rugi = hasil pelepasan − nilai tercatat dilepas, untuk BIAYA, EKUITAS, dan NW_LR. Untuk NW_OCI laba rugi pelepasan **nol**; selisih hasil − nilai tercatat dilepas masuk penghasilan komprehensif lain (K-28) dan tidak dipindah ke saldo laba.
- Nilai tercatat berkurang sebesar nilai tercatat dilepas.

Laba (rugi) pelepasan adalah bagian pendapatan investasi neto (K-36), bukan pendapatan (beban) lain-lain. Porsi pelepasan melalui bursa dan pajaknya di K-34 dan K-35.
Input: L2.E9.LEMBAR_JUAL, L2.E9.HARGA_JUAL.

---

## D. Hasil investasi dan nilai tercatat

**K-24 Dividen diumumkan.** Per investee:
- Dividen per lembar = laba bersih investee bulan itu × rasio pembayaran dividen investee ÷ lembar beredar (K-20).
- Dividen diumumkan = dividen per lembar × lembar akhir **bulan lalu** (lembar pada tanggal hak didekati lembar awal bulan: lembar yang dibeli bulan itu belum berhak, lembar yang dilepas bulan itu masih berhak).

Dihitung untuk setiap investee yang bermetode sah, termasuk obligasi bila laba investee dan rasio pembayarannya diisi (biasanya keduanya kosong untuk obligasi). Tidak ada batas nol: bila laba investee negatif dan rasio pembayaran diisi, dividen ikut negatif.
Input: L2.E9.LABA_INVESTEE, L3.OPS64.PAYOUT_INVESTEE, L3.OPS64.LEMBAR_BEREDAR (hasilnya mengisi L2.E9.DPS; jangan mengisi L2.E9.DPS).

**K-25 Perlakuan dividen menurut metode.**
- BIAYA, NW_LR, NW_OCI: dividen diumumkan diakui sebagai **pendapatan dividen** bulan itu (bagian pendapatan investasi neto, K-36).
- EKUITAS: dividen diumumkan **bukan pendapatan**; ia mengurangi nilai tercatat penyertaan (K-30, K-31).

**K-26 Piutang dividen dan kas dividen.** Untuk semua metode, termasuk EKUITAS:
- Piutang dividen akhir = yang **lebih kecil** antara (a) piutang dividen akhir bulan lalu + dividen diumumkan bulan itu, dan (b) dividen diumumkan bulan itu × hari dari tanggal hak ke tanggal kas ÷ hari kalender bulan itu.
- Kas dividen diterima = piutang dividen akhir bulan lalu + dividen diumumkan − piutang dividen akhir.

Akibatnya: bila butir (b) yang lebih kecil, seluruh piutang bulan lalu diterima bulan ini bersama bagian dividen bulan itu di luar butir (b); bila butir (a) yang lebih kecil (mis. hari tanggal hak ke kas lebih besar dari hari kalender dan piutang bulan lalu kecil), tidak ada kas dividen bulan itu dan seluruhnya menjadi piutang. Pada bulan tanpa dividen, piutang akhir nol dan seluruh piutang bulan lalu diterima. Kas dividen (semua metode) masuk **arus kas operasi**. Piutang dividen bagian dari saldo investasi (K-38), bukan aset modal kerja.
Input: L2.E9.HARI_KAS_DIV.
Saldo awal: L2.E9.PIUT_DIV per investee.

**K-27 Bagian laba asosiasi dan ventura bersama (EKUITAS).** Bagian laba = laba bersih investee bulan itu × persentase kepemilikan (K-20, memakai lembar akhir **bulan itu**). Laba investee negatif menghasilkan bagian rugi. Bagian laba menambah (bagian rugi mengurangi) nilai tercatat penyertaan dan bersifat nonkas. Nilai tercatat tidak dibatasi nol. Untuk BIAYA, NW_LR, dan NW_OCI laba investee hanya dipakai menghitung dividen (K-24).

**K-28 Nilai wajar (NW_LR dan NW_OCI).** Per investee nilai wajar:
- Nilai tercatat akhir = lembar akhir (K-20) × harga pasar per lembar akhir bulan. Harga pasar wajib diisi setiap bulan untuk investee nilai wajar; bila kosong, nilai akhir nol dan seluruh nilai turun sebagai rugi nilai wajar.
- Perubahan nilai wajar = nilai tercatat akhir − (nilai tercatat akhir bulan lalu + akuisisi yang dikapitalisasi bulan itu (K-21) − nilai tercatat dilepas (K-22)).
- NW_LR: perubahan nilai wajar masuk laba rugi ("keuntungan (kerugian) nilai wajar investasi", bagian pendapatan investasi neto, K-36).
- NW_OCI: perubahan nilai wajar masuk penghasilan komprehensif lain. Penghasilan komprehensif lain investasi bulan itu = jumlah atas investee NW_OCI dari (perubahan nilai wajar + hasil pelepasan − nilai tercatat dilepas). Tidak didaur ulang ke laba rugi.

Karena biaya transaksi NW_OCI ditambahkan sebelum pengukuran ulang, biaya itu muncul sebagai pengurang perubahan nilai wajar di penghasilan komprehensif lain. Harga pasar dikosongkan untuk investee BIAYA dan EKUITAS.
Input: L2.E9.HARGA_AKHIR.

**K-29 Bunga obligasi dan surat utang.** Per investee: bunga = nilai tercatat nilai wajar akhir **bulan lalu** × suku bunga efektif tahunan ÷ 12. Suku bunga dikosongkan untuk saham. Bunga diterima tunai bulan itu (arus kas operasi), tanpa piutang bunga dan tanpa PPN, dan dikenai PPh final (K-34). Bunga deposito bank tetap di pendapatan bunga lapis umum (K-100), bukan di sini.
Input: L2.E9.KUPON_PCT.

**K-30 Penurunan nilai penyertaan (BIAYA dan EKUITAS).** Per investee:
- Nilai tercatat sebelum penurunan nilai = nilai tercatat penyertaan akhir bulan lalu + akuisisi yang dikapitalisasi (K-21) − nilai tercatat dilepas (K-22) + bagian laba (K-27) − dividen EKUITAS (K-25).
- Bila jumlah terpulihkan **diisi** bulan itu: penurunan nilai = yang lebih besar antara nol dan (nilai sebelum penurunan nilai − jumlah terpulihkan). Bila jumlah terpulihkan **kosong**, penurunan nilai nol. Jumlah terpulihkan yang diisi nol (bukan kosong) berarti seluruh nilai sebelum penurunan diturunkan.
- Tidak ada pemulihan penurunan nilai. Pada bulan berikutnya jumlah terpulihkan yang sama tidak menimbulkan penurunan lagi bila nilai tercatat sudah di bawahnya.
- Beban penurunan nilai bersifat nonkas, mengurangi pendapatan investasi neto (K-36), dan menjadi koreksi fiskal positif (K-35).

Jumlah terpulihkan hanya diisi untuk investee BIAYA dan EKUITAS; untuk investee nilai wajar dikosongkan.
Input: L3.OPS64.TERPULIHKAN (hasilnya mengisi L2.E9.PENURUNAN_NILAI; jangan mengisi L2.E9.PENURUNAN_NILAI).

**K-31 Mutasi nilai tercatat.**
- Penyertaan (BIAYA, EKUITAS): nilai akhir = nilai sebelum penurunan nilai (K-30) − penurunan nilai.
- Nilai wajar (NW_LR, NW_OCI): nilai akhir = lembar akhir × harga pasar (K-28); sama dengan nilai bulan lalu + akuisisi yang dikapitalisasi − nilai dilepas + perubahan nilai wajar.
- Penyertaan investee NW tetap nol dan nilai wajar investee BIAYA atau EKUITAS tetap nol (K-10).

Saldo awal: L2.E9.NILAI_PNY dan L2.E9.NILAI_NW per investee. Baris jumlah per investee (L2.E9.NILAI_TOTAL) dan baris saldo investasi (L2.E9.INVESTASI_TOTAL, L2.E9.IF_INVESTASI) **tidak diisi** di `saldo_awal.csv`; mesin menyusunnya dari komponen.

---

## E. Pinjaman ke entitas anak, titipan, pajak investasi, dan penyajian

**K-32 Pinjaman kepada entitas anak.** Per pinjaman:
- Pokok akhir = pokok akhir bulan lalu + pencairan − pelunasan. Pelunasan wajib tidak melebihi pokok bulan lalu + pencairan.
- Suku bunga efektif tahunan = suku acuan + margin.
- Bunga = pokok akhir **bulan lalu** × suku bunga efektif ÷ 12. Pencairan bulan itu belum berbunga; pelunasan bulan itu tetap berbunga penuh bulan itu. Bunga diterima tunai bulan itu (arus kas operasi), tanpa piutang bunga dan tanpa PPN. Bunga ini kena PPh badan biasa (tidak dikoreksi).
- Cadangan kerugian kredit = pokok akhir bulan itu × tingkat kerugian kredit. Beban kerugian kredit = cadangan akhir − cadangan akhir bulan lalu (negatif berarti pemulihan); nonkas; mengurangi pendapatan investasi neto (K-36) dan menjadi koreksi fiskal positif (K-35).
- Pencairan dan pelunasan masuk arus kas investasi (K-38).

Input: L2.E9.CAIR, L2.E9.LUNAS, L3.OPS64.ACUAN_BUNGA, L3.OPS64.MARGIN_BUNGA (hasilnya mengisi L2.E9.SUKU_EFEKTIF; jangan mengisi L2.E9.SUKU_EFEKTIF), L2.E9.CKPN_PCT.
Saldo awal: L2.E9.POKOK dan L2.E9.CKPN_SALDO per pinjaman.

**K-33 Titipan kas dari entitas anak.** Saldo utang pihak berelasi (titipan) = saldo bulan lalu + titipan diterima − titipan dikembalikan. Pengembalian wajib tidak melebihi saldo bulan lalu + titipan diterima. Saldo ini adalah "liabilitas operasi lain engine" di liabilitas modal kerja (K-96), sehingga perubahannya masuk **arus kas operasi** (bukan pendanaan). Tanpa bunga.
Input: L2.E9.TITIPAN_TERIMA, L2.E9.TITIPAN_KEMBALI.
Saldo awal: L2.E9.TITIPAN_SALDO.

**K-34 PPh final atas bunga obligasi dan penjualan saham di bursa.**
- Hasil pelepasan melalui bursa per investee = hasil pelepasan (K-22, semua metode) × porsi pelepasan melalui bursa (kosong = di luar bursa).
- Beban PPh final = jumlah bunga obligasi semua investee (K-29) × tarif final bunga + jumlah hasil pelepasan melalui bursa × tarif final saham.
- PPh final disetor tunai bulan itu sebesar beban yang sama. Jadi saldo utang (dibayar di muka) PPh final tidak bergerak dan tetap sebesar saldo pembukanya.
- Beban PPh final disajikan di pajak (K-86, K-87), bukan pengurang pendapatan investasi.

Input: L2.E9.TARIF_FINAL_BUNGA, L2.E9.TARIF_FINAL_SAHAM, L2.E9.PORSI_BURSA.
Saldo awal: L1.13.SALDO_PPH_FINAL (boleh nol).

**K-35 Koreksi fiskal dari investasi.** Setiap bulan engine menambahkan koreksi fiskal ke penghasilan kena pajak (K-83):
- \+ beban penurunan nilai penyertaan (K-30) + beban kerugian kredit pinjaman anak (K-32);
- − pendapatan dividen (K-25; seluruhnya, apa pun persentase kepemilikannya);
- − bagian laba (rugi) EKUITAS (K-27);
- − perubahan nilai wajar NW_LR di laba rugi (K-28);
- − bunga obligasi (K-29, penghasilan final);
- − untuk setiap investee, laba (rugi) pelepasan ke laba rugi × porsi pelepasan melalui bursa (K-22, K-34).

Tidak dikoreksi: jasa manajemen, bunga pinjaman anak, laba pelepasan di luar bursa, biaya transaksi NW_LR, biaya jasa pendukung, dan semua pos penghasilan komprehensif lain.

**K-36 Pendapatan investasi neto dan letaknya di laba rugi.**
- Pendapatan investasi neto = pendapatan dividen (K-25) + bagian laba EKUITAS (K-27) + perubahan nilai wajar NW_LR (K-28) + laba (rugi) pelepasan (K-22) + bunga pinjaman anak (K-32) + bunga obligasi (K-29) − beban penurunan nilai penyertaan (K-30) − beban kerugian kredit pinjaman anak (K-32) − biaya transaksi NW_LR (K-21) − biaya jasa pendukung (K-18), semuanya dijumlah atas investee dan pinjaman.
- Porsi pendapatan investasi sebagai usaha pokok (pecahan 0–1, satu angka per bulan) membagi angka itu: **pendapatan investasi neto × porsi** ditambahkan ke laba usaha (sesudah pendapatan (beban) lain-lain, K-100); **pendapatan investasi neto × (1 − porsi)** ditambahkan sesudah beban keuangan bersih, sebelum laba sebelum pajak. Porsi kosong berarti seluruhnya di bawah beban keuangan.
- Pendapatan investasi neto tidak masuk pendapatan bersih (K-16), beban pokok (K-37), atau beban umum, dan tidak menjadi dasar PPN, piutang, atau komisi.

Input: L2.E9.POSISI_USAHA.

**K-37 Beban pokok penjualan.** Beban pokok penjualan = porsi biaya bersama yang dipikul engine × (biaya SDM kelompok LANGSUNG + TIDAK_LANGSUNG + STAF_PABRIK (K-58) + penyusutan aset tetap register bertujuan PABRIK (K-62) + penyusutan aset hak guna bertujuan PABRIK (K-64)). Porsi ini **wajib 1** karena paket hanya berisi satu engine (kosong berarti nol, bukan 1). Tidak ada pool, faktor serap, beban kapasitas menganggur, persediaan, atau varians: seluruhnya dibebankan bulan terjadinya. Biaya jasa pendukung, biaya transaksi, penurunan nilai, dan kerugian kredit **tidak** masuk beban pokok penjualan; ketiganya mengurangi pendapatan investasi neto (K-36).
Input: L2.E9.PORSI_BERSAMA (= 1).

**K-38 Saldo investasi di neraca dan arus kas investasi engine.**
- Saldo investasi (satu pos di jumlah aset, K-102) = jumlah nilai tercatat penyertaan + jumlah nilai tercatat nilai wajar + jumlah pokok pinjaman anak − jumlah cadangan kerugian kredit + jumlah piutang dividen.
- Arus kas investasi engine = jumlah hasil pelepasan semua investee (K-22) − jumlah kas akuisisi yang dikapitalisasi (K-21) − jumlah pencairan pinjaman anak + jumlah pelunasan pinjaman anak (K-32).
- Arus kas operasi: laba bersih memuat seluruh pendapatan investasi neto; bagian nonkasnya dikeluarkan, yaitu pendapatan investasi neto − kas diterima dari investasi, dengan **kas diterima dari investasi** = kas dividen semua metode termasuk EKUITAS (K-26) + bunga pinjaman anak + bunga obligasi − biaya transaksi NW_LR − biaya jasa pendukung. Jadi bagian laba, nilai wajar NW_LR, laba pelepasan, penurunan nilai, kerugian kredit, dan selisih dividen dengan kas dividen tidak memengaruhi kas operasi.
- Penghasilan komprehensif lain investasi (K-28) masuk penghasilan komprehensif lain lapis umum dan akumulasinya (K-72).

Sebagai kontrol: perubahan saldo investasi = (pendapatan investasi neto − kas diterima dari investasi) − arus kas investasi engine + penghasilan komprehensif lain investasi.
