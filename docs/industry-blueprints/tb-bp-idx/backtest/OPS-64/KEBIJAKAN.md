# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-64 (induk usaha: penyertaan pada entitas anak, asosiasi, dan ventura bersama, investasi nilai wajar, pinjaman kepada entitas anak, dan jasa manajemen)

Paket: lapis 1 umum, engine E9 (investasi dan induk usaha: kepemilikan, dividen, bagian laba, nilai wajar, dan pinjaman per investee), lapis khusus OPS-64.
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03 dan OPS-41; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E9 dan OPS-64. Kata "kanal" di lapis umum berarti kanal jasa kepada pihak berelasi (K-10); "pendapatan neto kanal" berarti pendapatan jasa manajemen kanal itu (K-12, K-16).

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Tidak ada satuan produk; satuan kepemilikan adalah lembar (K-11), dan lembar boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Pendapatan jasa manajemen dan biaya jasa adalah nilai **tanpa PPN**; harga beli, harga jual, dan harga pasar lembar tidak mengenal PPN.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Semua pembanding aktual (register penyertaan dan efek, laporan investee, harga bursa, konfirmasi, nota bunga, rekening koran) bernilai kosong pada bulan BP. Tidak ada varians produksi.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dan biaya jasa pendukung investasi (K-18).
- Diindeks upah: gaji pokok + tunjangan (K-51). Tidak ada upah harian atau borongan (K-52).
- Tidak diindeks (nilai nominal bulan itu): dasar dan persen jasa manajemen, anggaran investasi, harga beli, harga jual, dan harga pasar per lembar, laba investee, suku bunga, pencairan dan pelunasan pinjaman anak, titipan kas, jumlah terpulihkan, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: pendapatan jasa manajemen, dua kali, sekali untuk volume (SKEN_VOL) dan sekali untuk harga (SKEN_HARGA) (K-12); dasar upah bulanan (SKEN_UPAH, K-51). Skenario bahan dan energi (SKEN_BAHAN, SKEN_ENERGI) tidak mengubah angka apa pun di paket ini. Hasil investasi (dividen, nilai wajar, bunga) tidak terkena skenario.
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Engine ini tidak punya harga valas: investasi, dividen, dan pinjaman anak dicatat dalam rupiah. Revaluasi pinjaman induk, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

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

---

## F. Beban penjualan

**K-40† Pengiriman.** Pengiriman = unit terjual per kanal × ongkos kirim per unit. Engine ini tidak punya unit terjual (K-17), jadi pengiriman **selalu nol** walaupun ongkos kirim diisi.
Input: L1.8.KIRIM_UNIT.

**K-41† Komisi.** Pendapatan neto kanal (pendapatan jasa manajemen, K-16) × persen komisi kanal itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman (nol, K-40) + komisi (K-41) + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang usaha (K-90). Tidak ada biaya retur dan tidak ada beban penjualan khusus engine. Beban kerugian kredit pinjaman anak **tidak** di sini (K-32, K-36).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92). Biaya jasa pendukung investasi tidak di sini (K-18).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas. Alokasi ini dibayar tunai di bulan yang sama dan tidak kena PPN.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (tim investasi dan jasa manajemen yang langsung melayani investee dan entitas anak), TIDAK_LANGSUNG (pendukung tim investasi), STAF_PABRIK (staf portofolio, treasuri investasi, dan administrasi investee), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di OPS-64). Tidak ada pekerja harian atau borongan (K-52).
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Engine ini tidak punya stasiun, jam kerja harian, atau borongan, jadi upah harian dan borongan **selalu nol** untuk semua kelompok, walaupun tarif jam harian diisi. Kelompok LANGSUNG dibayar lewat gaji bulanan (K-51).
Input (tidak berpengaruh): L1.9.TARIF_JAM_HARIAN.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu, yang nol di paket ini) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + THR + bonus + iuran BPJS (lima program); upah harian dan borongan nol (K-52). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK ke beban pokok penjualan bulan itu, dikali porsi biaya bersama (= 1), tanpa pool dan tanpa persediaan (K-37);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (aset unit pengelola investasi dan jasa manajemen) langsung ke beban pokok penjualan bulan itu, dikali porsi biaya bersama (= 1) (K-37); tidak ada pool, persediaan, atau kapasitas menganggur;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64 Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi; cicilan berhenti saat saldo pembuka habis.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = beban umum tunai (14 pos K-45) bulan itu × hari akrual ÷ hari kalender. Engine ini tidak punya overhead tunai; biaya jasa pendukung investasi, biaya transaksi, dan beban penjualan tidak masuk dasar akrual. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di skenario dasar.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71 Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas). Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu). Penarikan dan pelunasan revolver masuk arus kas pendanaan.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan jasa manajemen diakui. Dasar = pendapatan jasa manajemen per kanal (K-16) × porsi kena PPN kanal itu. PPN keluaran = dasar × tarif PPN. Dividen, bunga, bagian laba, nilai wajar, hasil pelepasan investasi, dan hasil pelepasan aset tetap tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = dasar pembelian non-bahan + belanja modal register aset (K-61). Tidak ada pembelian bahan. Dasar pembelian non-bahan = 14 pos beban umum tunai + pengiriman (nol) + promosi + listing. PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan, pajak, biaya jasa pendukung investasi (K-18), akuisisi dan biaya transaksi investasi (K-21), dan pencairan pinjaman anak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (input) + koreksi fiskal dari investasi kumulatif (K-35) − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Laba sebelum pajak di sini sudah memuat seluruh pendapatan investasi neto (K-36), baik bagian di atas maupun di bawah laba usaha. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Beban PPh final = PPh final atas bunga obligasi dan hasil penjualan saham di bursa (K-34). Disetor tunai bulan itu sebesar bebannya, sehingga saldo utang (dibayar di muka) PPh final tetap sebesar saldo pembuka: saldo positif masuk liabilitas modal kerja (K-96), saldo negatif masuk aset modal kerja sebagai PPh final dibayar di muka (K-95).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan jasa manajemen kanal bulan itu (K-16) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN dan tidak dikurangi komisi. Piutang dividen (K-26) dan pinjaman anak (K-32) bukan piutang usaha. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = pembelian bahan bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender. Engine ini tidak membeli bahan, jadi saldo ini **selalu nol** walaupun hari utang bahan diisi; saldo pembuka, bila ada, lunas di Januari.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal, akuisisi investasi, dan biaya jasa pendukung tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Tidak ada persediaan (nol). Investasi bukan persediaan (K-38).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di OPS-64; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (nol) + aset operasi lain engine (nol) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (saldo PPh final bila negatif, K-86). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96). Piutang dividen dan pinjaman anak tidak di sini (K-38).

**K-96† Liabilitas modal kerja.** Utang usaha bahan (nol, K-91) + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (saldo PPh final bila positif, K-86) + provisi + liabilitas operasi lain engine (titipan kas entitas anak, K-33). Saldo PPN atau PPh badan yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (jasa manajemen, K-16)
- − Beban pokok penjualan (biaya bersama, K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi
- \+ Pendapatan investasi neto × porsi usaha pokok (K-36)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman induk + bunga sewa − pendapatan bunga bank (deposito) − laba selisih kurs
- \+ Pendapatan investasi neto × (1 − porsi usaha pokok) (K-36)
- = Laba sebelum pajak
- − Pajak: PPh badan kini, pajak tangguhan, dan PPh final (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain: pengukuran kembali imbalan kerja (K-57), lindung nilai (nol, K-68), dan nilai wajar investasi NW_OCI termasuk selisih pelepasannya (K-28)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + amortisasi aset engine (nol), yaitu **seluruh** penyusutan yang terjadi bulan itu. Penurunan nilai penyertaan dan kerugian kredit bukan penyusutan. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + saldo investasi (K-38: penyertaan, nilai wajar, pinjaman anak neto cadangan, dan piutang dividen) + kas dibatasi dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96, termasuk titipan kas entitas anak) + pinjaman induk (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain (termasuk nilai wajar investasi NW_OCI).

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba (rugi) pelepasan aset register (K-63)
  - − bagian nonkas pendapatan investasi neto (pendapatan investasi neto − kas diterima dari investasi, K-38)
  - − kenaikan aset modal kerja (K-95, termasuk piutang usaha neto, biaya dibayar di muka, dan PPh final dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk titipan kas entitas anak)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak (termasuk PPh final), PPN atas pembelian (termasuk PPN atas belanja modal), pembayaran biaya dibayar di muka, kas dividen semua metode, bunga pinjaman anak dan obligasi, biaya transaksi NW_LR, biaya jasa pendukung, dan titipan kas berada di operasi.
- **Investasi** = hasil pelepasan aset tetap register − belanja modal (tanpa PPN) + arus kas investasi engine (K-38: hasil pelepasan investasi − kas akuisisi yang dikapitalisasi − pencairan pinjaman anak + pelunasan pinjaman anak) − kenaikan kas dibatasi lain (nol).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104† Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81.
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.
- Saldo PPh final = saldo bertanda di K-86 (tetap sebesar saldo pembuka).

---

## O. Engine dan lapis khusus OPS-64 yang tidak memengaruhi laporan
Analisis berikut adalah memo atau subtotal ulang dan tidak mengubah laporan: kapasitas pendanaan investasi (kas di atas kas minimum + penerimaan dari investasi + sisa plafon rekening koran) lawan kebutuhan dana (akuisisi yang dikapitalisasi + pencairan pinjaman anak) dan ceknya; persentase kepemilikan untuk investee selain EKUITAS; batas alokasi per investee terhadap nilai portofolio dan ceknya; hasil total, hasil dividen, dan hasil yang diminta per investee dan ceknya; hasil portofolio; rasio utang induk terhadap nilai portofolio; rasio dividen dibayar terhadap laba bersih; jumlah ulang per jenis hasil (jasa manajemen, bunga, bagian laba, nilai wajar, pelepasan, penurunan nilai, biaya transaksi, kas akuisisi); "laba kotor investasi" lapis khusus (pendapatan investasi usaha dikurangi penurunan nilai dan biaya transaksi; **bukan** laba kotor laporan, K-100); nilai tercatat, piutang dan utang pihak berelasi, utang induk, beban pendanaan, beban pajak, dan pos di bawah laba kotor (jumlah ulang lapis umum); serta cek lembar tidak negatif, cek partisi dividen menurut metode, cek isian di luar metode, cek penurunan nilai tidak melebihi nilai tercatat, cek pelunasan pinjaman, cek pengembalian titipan, dan cek mutasi saldo investasi (K-38). Pos-pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`. Hasil per investee yang dibagi nilai tercatat awal bulan boleh galat untuk investee yang nilai awalnya nol; galat itu tidak merambat ke laporan.
Input (memo): L3.OPS64.BATAS_ALOKASI, L3.OPS64.HASIL_DIMINTA.

Pembanding aktual (nilai tercatat menurut register penyertaan, laporan investee, dan register efek; ekuitas investee menurut laporannya; harga penutup bursa; saldo nilai wajar menurut GL; kas dividen menurut rekening koran; konfirmasi saldo pinjaman anak dan utang induk; nota bunga) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E9.REGISTER_PNY, L2.E9.REGISTER_NW, L3.OPS64.REK_KORAN_DIVIDEN, L3.OPS64.EKUITAS_INVESTEE_LAPORAN, L3.OPS64.HARGA_BURSA, L3.OPS64.NW_GL, L3.OPS64.KONFIRMASI_SALDO_ANAK, L3.OPS64.KONFIRMASI_UTANG_INDUK, L3.OPS64.NOTA_BUNGA. Baris AKTUAL bersaldo ini juga **tidak diisi** di `saldo_awal.csv`.

---

## P. Anggota dimensi dan syarat skenario

**Anggota dimensi engine** (ditulis di `anggota.csv` dengan lingkup `E9`; daftar ini mengisi L2.E9.INVESTEE, L2.E9.PINJAMAN, L2.E9.KANAL dan menggantikan daftar di L3.OPS64.INVESTEE, L3.OPS64.PINJAMAN, L3.OPS64.KANAL):
- investee `b`, tujuh anggota, masing-masing dengan atribut metode: `entitas anak operasi` (`BIAYA`), `entitas anak jasa` (`BIAYA`), `asosiasi` (`EKUITAS`), `ventura bersama` (`EKUITAS`), `saham tercatat nilai wajar laba rugi` (`NW_LR`), `saham tercatat nilai wajar OCI` (`NW_OCI`), `obligasi tercatat nilai wajar` (`NW_OCI`). Metode ditulis sebagai atribut anggota dengan kunci `L3.OPS64.METODE_INVESTEE`, mis. `L3.OPS64.METODE_INVESTEE=BIAYA` (kunci dan nilai wajib persis; **bukan** kunci `L2.E9.METODE`, yang tidak terbaca karena sel itu diisi lapis khusus; jangan ditulis juga di `isian.csv`);
- pinjaman `q`: `pinjaman modal kerja ke entitas anak`, `pinjaman investasi ke entitas anak`;
- kanal `c`: `jasa manajemen ke entitas anak`, `jasa pendukung ke pihak berelasi lain`.

**Nama yang wajib persis** (dirujuk rumus):
- nilai metode investee: `BIAYA`, `EKUITAS`, `NW_LR`, `NW_OCI`;
- kelompok SDM `k` (lingkup `L1`): `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`;
- tujuan `u` (lingkup `L1`): `PABRIK`, `JUAL`, `UMUM`.

Nama investee, pinjaman, dan kanal tidak dirujuk rumus, tetapi pakai nama di atas supaya seragam. Dimensi lapis umum lain mengikuti pola `PRD-03/masukan/anggota.csv`. Kanal `c` dipakai bersama lapis umum (piutang, porsi kena PPN, komisi, uang muka pelanggan, listing).

**Engine ini tidak punya blok shift** (tidak ada shift dasar, shift cadangan, biaya shift, atau pembulatan ke atas) **dan tidak punya pool overhead**, sehingga tidak ada tarif pool yang mengikuti kegiatan, faktor serap, atau beban kapasitas menganggur. Tidak ada syarat skenario untuk keduanya.

**Pembagi yang wajib tidak nol** (bila nol, mesin memberi galat, bukan nol):
- lembar beredar di **setiap** investee setiap bulan, termasuk obligasi dan investee tanpa dividen (K-20, K-24);
- harga beli per lembar: diisi lebih dari nol atau dikosongkan, **tidak diisi nol** (K-21), juga di bulan tanpa anggaran;
- umur aset register, masa sewa, dan masa manfaat biaya dibayar di muka bila ada saldo atau pembayaran (K-62, K-64, K-65);
- untuk pos memo saja (tidak merambat ke laporan): nilai tercatat awal bulan tiap investee, saldo investasi awal bulan, saldo investasi akhir bulan, laba bersih, pendapatan bersih, dan laba usaha.

**Syarat skenario** (supaya kunci menguji semua kebijakan di atas):
1. Tiga bulan, Januari sampai Maret 2027, semua berstatus BP. Tujuh investee, dua pinjaman, dua kanal. Hari libur (L1.1.HARI_LIBUR) tidak nol di setiap bulan.
2. Saldo awal: setiap investee punya lembar dan nilai tercatat pembuka lebih dari nol (penyertaan untuk BIAYA dan EKUITAS, nilai wajar untuk NW), dengan nilai tercatat per lembar berbeda dari harga beli dan harga jual yang dipakai. Piutang dividen awal tidak nol di paling sedikit satu investee dan nol di paling sedikit satu investee lain.
3. Jasa manajemen: dasar dan persen jasa tidak nol di kedua kanal setiap bulan dan dasar berubah antarbulan; porsi kena PPN 1 di satu kanal dan di antara 0 dan 1 di kanal lain; hari piutang tidak nol.
4. Biaya jasa pendukung tidak nol setiap bulan; inflasi dan kenaikan upah tidak nol di paling sedikit satu bulan (K-07).
5. Akuisisi pada Januari atau Februari, dengan anggaran, harga beli, dan persen biaya transaksi tidak nol, di paling sedikit: satu investee BIAYA, satu EKUITAS, satu NW_LR, dan satu NW_OCI. Biaya transaksi NW_LR dan NW_OCI berbeda nilainya bila jatuh di bulan yang sama. Di bulan tanpa akuisisi harga beli dikosongkan.
6. Pelepasan sebagian (porsi dilepas di antara 0 dan 1) dengan harga jual berbeda dari nilai tercatat per lembar awal bulan di paling sedikit: satu investee EKUITAS, satu NW_LR, dan satu NW_OCI. Pelepasan EKUITAS di luar bursa (porsi bursa kosong) dengan laba (rugi) pelepasan tidak nol; pelepasan NW_LR dan NW_OCI melalui bursa (porsi bursa 1). Paling sedikit satu pelepasan terjadi di bulan yang sama dengan akuisisi pada investee yang sama.
7. Dividen: laba investee dan rasio pembayaran (di antara 0 dan 1) tidak nol di paling sedikit satu investee BIAYA, satu EKUITAS, satu NW_LR, dan satu NW_OCI saham, dan paling sedikit satu di antaranya di bulan yang lembarnya berubah (dibeli atau dilepas) pada investee itu. Laba investee dan rasio pembayaran obligasi dikosongkan. Laba investee negatif hanya di bulan yang rasio pembayarannya kosong.
8. Hari dari tanggal hak ke kas dividen: tidak nol dan lebih kecil dari hari kalender di paling sedikit satu investee; lebih besar dari hari kalender di paling sedikit satu investee yang piutang dividen bulan lalunya nol pada bulan berdividen (supaya batas K-26 butir (a) teruji). Paling sedikit satu investee berpiutang dividen bulan lalu tidak nol pada bulan tanpa dividen.
9. Bagian laba: laba investee tidak nol di kedua investee EKUITAS setiap bulan; laba negatif (bagian rugi) di paling sedikit satu bulan pada salah satunya. Lembar beredar berbeda antarinvestee.
10. Nilai wajar: harga pasar diisi setiap bulan untuk ketiga investee NW dan berubah antarbulan, baik naik maupun turun. Suku bunga obligasi tidak nol; suku bunga saham kosong. Harga pasar kosong untuk BIAYA dan EKUITAS.
11. Penurunan nilai: jumlah terpulihkan diisi di paling sedikit satu bulan pada satu investee EKUITAS atau BIAYA dengan nilai di bawah nilai sebelum penurunan nilai, pada bulan yang nilai sebelum penurunan nilainya berbeda dari nilai akhir bulan lalu (ada bagian laba, dividen EKUITAS, akuisisi, atau pelepasan). Di satu investee lain jumlah terpulihkan diisi di atas nilai sebelum penurunan nilai (hasilnya nol). Bulan dan investee lain kosong (bukan nol).
12. Pinjaman anak: pokok awal tidak nol di kedua pinjaman; pencairan di satu pinjaman dan pelunasan di pinjaman lain, masing-masing di paling sedikit satu bulan; suku acuan dan margin tidak nol; tingkat kerugian kredit tidak nol dan cadangan awal tidak sama dengan pokok awal × tingkat itu di paling sedikit satu pinjaman.
13. Titipan kas: saldo awal, titipan diterima, dan titipan dikembalikan tidak nol di paling sedikit satu bulan masing-masing.
14. PPh final: tarif final bunga dan tarif final saham tidak nol. Saldo awal PPh final boleh nol atau tidak nol; bila tidak nol, tulis di KUNCI.md bahwa saldonya tetap.
15. PPh badan: tarif PPh tidak nol dan penghasilan kena pajak tahun berjalan positif di setiap bulan (supaya koreksi fiskal K-35 terlihat di beban pajak).
16. Porsi pendapatan investasi sebagai usaha pokok: 1 di paling sedikit satu bulan dan pecahan di antara 0 dan 1 yang tidak sama dengan setengah di paling sedikit satu bulan lain.
17. SDM: jumlah orang tidak nol di kelima kelompok. Paling sedikit satu aset register dan satu kontrak sewa bertujuan PABRIK, selain aset bertujuan UMUM. Porsi biaya bersama engine = 1. Upah harian, pekerja harian, pengiriman per unit, dan porsi internal dikosongkan.
18. Semua input skenario (L1.17) kosong. Neraca pembuka seimbang, termasuk nilai tercatat penyertaan dan nilai wajar, piutang dividen, pokok pinjaman anak dikurangi cadangannya, titipan kas, dan saldo PPh final.
19. Tidak ada lembar dilepas melebihi lembar bulan lalu + lembar dibeli, pelunasan melebihi pokok, atau pengembalian titipan melebihi saldo.
20. Saldo PPN dan utang PPh boleh menjadi lebih bayar (negatif); perlakuannya di K-82, K-84, K-95, dan K-96. Bila terjadi, tulis di KUNCI.md.
