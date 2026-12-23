# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-79 (angkutan penyeberangan penumpang dan kendaraan)

Paket: lapis 1 umum, dua engine, dan lapis khusus OPS-79:
- engine **E5, penjualan kapasitas angkut**: tempat penumpang dan ruang kendaraan yang dijual dalam kapasitas-km, tiket di muka, pungutan penumpang, pendapatan nontarif, makanan penumpang, kompensasi layanan publik (PSO), provisi pengembalian kapal sewa, kompensasi penumpang, dan biaya terminal. **Seluruh** pendapatan usaha ada di engine ini;
- engine **E6, operasi armada**: perjalanan, kapal, bahan bakar, komponen, jasa prasarana, awak, perawatan, docking, kapal kelolaan engine, dan overhead armada. Engine ini **tidak punya pendapatan**;
- lapis khusus: isian operasional yang diteruskan ke kedua engine, tiket di muka neto refund, beban penjualan kanal, klaim kompensasi, penyisihan pengembalian, porsi biaya bersama, dan pos memo per perjalanan.

Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `masukan/`, dan BP-SKEMA §1–§3. Masukan sudah ada dan tidak boleh diubah.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Tanda † di nomor berarti isi kebijakan lapis umum **disesuaikan** untuk paket ini; jangan menyalin hitungan paket lain untuk yang bertanda itu. Angka yang diberi kata "di masukan ini" atau "contoh" hanya penanda untuk memeriksa hitungan; sumber angka tetap `masukan/`. Tiga angka yang dipisah titik koma selalu berarti Januari; Februari; Maret.

Penomoran bagian B sampai E: K-10 sampai K-38 untuk E5 (subbagian .1), K-110 sampai K-137 untuk E6 (subbagian .2), K-150 sampai K-154 untuk aliran antar-engine (E.3).

Istilah:
- **tipe** = dimensi `t` milik E5: `kapasitas penumpang` dan `kapasitas barang dan kendaraan`;
- **kelas** = dimensi `v` milik E6: `armada penumpang` dan `armada barang dan kendaraan`;
- **kanal** = dimensi `c`: penumpang berjadwal, barang kendaraan dan pos, layanan publik bersubsidi; dipakai bersama kedua engine dan lapis umum;
- satuan jual E5 adalah **kapasitas-km** (tempat-km penumpang atau ruang-km kendaraan); satuan kegiatan E6 adalah **perjalanan** dan **km**.

Tujuan "PABRIK" dan kelompok SDM "pabrik" di lapis umum berarti operasi terminal, penjualan, dan armada bersama-sama.

Urutan hitung yang aman: B dan C (E5: kapasitas, terjual, pendapatan, tiket di muka; E6: perjalanan, unit, km), D (makanan, bahan bakar, beban operasi, docking, kapal), H (SDM, butuh premi awak), I dan J (aset, sewa), E.1 dan E.2 (pool dan beban pokok), lalu F, G, dan K sampai N.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Kapasitas-km, satuan nontarif, porsi makanan, perjalanan, unit-hari, km, dan satuan bahan bakar boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Semua harga dan tarif adalah harga **tanpa PPN**.

**K-02† Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, aset kontrak, kasbon, utang usaha, utang lain-lain, akrual, utang gaji, utang BPJS). Tidak ada penerimaan, pembayaran, atau pengeluaran sebelum Januari 2027 yang diketahui; yang ada hanya saldonya.

**K-03† Nilai bulan berikut di bulan terakhir.** Target stok makanan (K-26) dan target stok bahan bakar serta komponen (K-122) memakai pemakaian bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04† Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Tiga input dibedakan antara kosong dan nol: sisa masa saldo awal biaya dibayar di muka (K-65; kosong di masukan ini), sisa umur saldo docking (K-128), dan sisa umur kapal kelolaan (K-128a). Isian berperiode `*` berlaku untuk semua bulan; isian per bulan menimpanya untuk bulan itu saja. Kombinasi anggota yang tidak punya baris isian bernilai nol.

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (31, 28, 31). Hari kerja = hari kalender − hari libur (di masukan ini 25; 23; 26). E5 menghitung kapasitas dari hari **kalender** (K-20); E6 menghitung hari siap dari hari **kerja** (K-118).
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06 Status bulan.** Semua bulan berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians beban pokok kedua engine dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Di masukan ini indeks inflasi 1,004; 1,007012; 1,01204706 dan indeks upah 1; 1,04; 1,04.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42); di E5 listrik langsung (K-28), pool tunai dasar dan ketiga tarif pool (K-29, K-29a); di E6 jasa prasarana dan tunjangan awak per perjalanan (K-124), servis per km dan servis per unit (K-126), pool tunai dasar, premi asuransi armada, dan kedua tarif pool (K-129, K-129a).
- Diindeks upah: gaji pokok + tunjangan (K-51) dan premi awak per perjalanan (K-52).
- Tidak diindeks (nilai nominal bulan itu): tarif per kapasitas-km (yield), tarif nontarif, tarif kompensasi layanan publik, nilai kompensasi penumpang, estimasi pengembalian, harga makanan, harga bahan bakar dan komponen, perbaikan darurat, docking, harga kapal, sewa, angsuran, dan pos lain yang diisi per bulan.

Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Semua input skenario kosong di masukan ini (faktor 1). Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: permintaan kapasitas-km E5 (K-21) dan perjalanan E6 (K-112), masing-masing sendiri; unit layanan publik (K-17) tidak ikut;
- SKEN_HARGA: yield (K-10) dan tarif nontarif (K-15);
- SKEN_BAHAN: harga makanan (K-26) dan bagian harga input armada yang tidak mengikuti energi (K-122);
- SKEN_ENERGI: bagian harga input armada yang mengikuti energi (bahan bakar 100%), listrik langsung (K-28), listrik terminal (pool 4 E5, bagian dasar dan bagian bertarif), dan utilitas pool armada (pool 8 E6, bagian dasar dan bagian bertarif);
- SKEN_UPAH: dasar upah bulanan dan premi awak.

Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Kurs diisi per bulan (16.100; 16.350; 16.250 rupiah per USD) dan **hanya** dipakai untuk mengubah harga bahan bakar USD menjadi rupiah (K-122), dengan kurs bulan pembelian. Semua porsi valas pinjaman, sewa, dan kas kosong, jadi tidak ada laba rugi selisih kurs dan tidak ada efek kurs atas kas. Utang atas pembelian bahan bakar tidak direvaluasi.
Input: L1.1.KURS; kosong: L2.E5.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Penjualan dan pendapatan

### B.1 Engine penjualan kapasitas angkut (E5)

Lapis khusus mengisi banyak input engine; input engine yang disebut "jangan diisi" sudah terisi lewat jalur itu.

**K-10 Pendapatan kotor angkutan.** Per tipe × kanal = kapasitas-km **ditagih** (K-22; di masukan ini sama dengan terjual) × yield per kapasitas-km × (1 + skenario harga). Pendapatan diakui penuh pada bulan perjalanan (bulan kapasitas-km terjual), bukan saat tiket dibayar. Contoh penumpang berjadwal, Januari: 5.800.000 × 1.550 = 8.990.000.000.
Input: L3.OPS79.YIELD_KELAS (mengisi L2.E5.TARIF; jangan mengisi L2.E5.TARIF).

**K-11 Potongan tarif promosi dan korporat.** Per tipe × kanal = pendapatan kotor × persen potongan. Di masukan ini 4% untuk kapasitas penumpang di kanal berjadwal dan 2% untuk kapasitas barang dan kendaraan di kanal barang. Mengurangi pendapatan, dasar piutang, dasar PPN, dan dasar pungutan (K-19b), tetapi **tidak** mengurangi dasar tiket di muka (K-18) dan dasar beban penjualan kanal (K-13). Pendapatan nontarif tidak dipotong.
Input: L3.OPS79.POTONGAN_KELAS_PCT (mengisi L2.E5.DISKON_PCT; jangan mengisi L2.E5.DISKON_PCT).

**K-12 Klaim pelanggan.** Kosong (nol). Bila diisi: (pendapatan kotor − potongan) × persen klaim. Kompensasi kepada penumpang tidak lewat sini, melainkan K-17b.
Input (kosong): L2.E5.KLAIM_PCT.

**K-13 Beban penjualan kanal.** Per kanal = (persen komisi agen + persen biaya pembayaran dan chargeback) × pendapatan **kotor** angkutan kanal itu, kedua tipe (K-10: sebelum potongan, tanpa nontarif dan tanpa kompensasi layanan publik). Berjadwal 4% + 1,2%; barang 1,5% + 0,5%; layanan publik nol. Jumlahnya 606.680.000; 429.415.000; 658.980.000. Disajikan di beban penjualan (K-44) sebagai beban penjualan khusus engine, kena PPN masukan (K-81), dan masuk utang lain-lain (K-92); tidak masuk akrual (K-66) dan tidak mengurangi pendapatan. Komisi lapis umum (K-41) terpisah dan kosong.
Input: L3.OPS79.KOMISI_PCT, L3.OPS79.BIAYA_BAYAR_PCT (hasilnya mengisi L2.E5.BEBAN_JUAL_LAIN; jangan mengisi L2.E5.BEBAN_JUAL_LAIN).

**K-14 Pendapatan neto angkutan.** Per tipe × kanal = pendapatan kotor − potongan − klaim (nol). Tanpa nontarif dan tanpa kompensasi layanan publik.

**K-15 Pendapatan nontarif.** Tiga komponen: pendapatan tambahan penumpang; biaya administrasi dan penalti refund; tiket kedaluwarsa tidak terpakai.
- Volume komponen × kanal = jumlah atas kedua tipe dari (kapasitas-km **terjual** tipe × kanal × satuan komponen per kapasitas-km tipe itu).
- Pendapatan komponen × kanal = volume × tarif komponen untuk kanal itu × (1 + skenario harga). Kombinasi yang tarifnya kosong nol walaupun volumenya ada (misalnya biaya refund di layanan publik).

Contoh pendapatan tambahan, berjadwal, Januari: 5.800.000 × 0,004 × 35.000 = 812.000.000. Tidak dipotong, tidak dikenai pungutan (K-19b). Tiket kedaluwarsa diakui di sini dari volumenya sendiri; ia **tidak** mengurangi saldo tiket di muka (K-18).
Input: L3.OPS79.INTENSITAS_NONTARIF (mengisi L2.E5.INTENSITAS), L3.OPS79.TARIF_NONTARIF (mengisi L2.E5.TARIF_LAYANAN). Jangan mengisi L2.E5.INTENSITAS dan L2.E5.TARIF_LAYANAN.

**K-16 Pendapatan neto kanal dan pendapatan bersih.**
- Pendapatan neto kanal = jumlah pendapatan neto angkutan kedua tipe (K-14) + jumlah ketiga komponen nontarif (K-15). **Tidak** memuat kompensasi layanan publik. Dari angka inilah dasar piutang (K-90) dan dasar PPN keluaran (K-80) berangkat.
- Pendapatan bersih kanal di laporan = pendapatan neto kanal + kompensasi layanan publik kanal itu (K-17).

Pendapatan bersih laporan = jumlah ketiga kanal: 17.690.760.000; 12.959.940.000; 19.104.360.000. Tidak ada produk sampingan dan penjualan internal.

**K-17 Kompensasi layanan publik (PSO).**
- Klaim bulan itu = unit layanan publik yang diselenggarakan × kompensasi per unit (840; 784; 840 juta). Diakui sebagai **pendapatan** pada bulan layanan diberikan, dibebankan ke kanal menurut porsi kanal (100% layanan publik bersubsidi).
- Unit layanan diisi langsung (60; 56; 60); tidak dihitung dari jadwal (K-151).
- Piutang kompensasi = saldo bulan lalu + klaim − kompensasi diterima kas (Februari 2,4 M, melunasi saldo pembuka). Masuk aset modal kerja (K-95), terpisah dari piutang usaha: tanpa PPN, tanpa cadangan kerugian, dan tidak memakai hari piutang.
- Kompensasi **tidak** kena PPN keluaran dan tidak masuk dasar piutang usaha, dasar tiket di muka, atau dasar pungutan.

Input: L3.OPS79.UNIT_LAYANAN_PUBLIK, L3.OPS79.TARIF_KOMPENSASI (hasilnya mengisi L2.E5.KLAIM_KOMPENSASI), L3.OPS79.PORSI_KANAL_KOMPENSASI (mengisi L2.E5.PORSI_KANAL_KOMP), L3.OPS79.KOMPENSASI_DITERIMA (mengisi L2.E5.TERIMA_KOMPENSASI). Jangan mengisi ketiga baris engine itu.
Saldo awal: L2.E5.SALDO_PIUT_KOMP.

**K-17a Provisi kondisi pengembalian kapal sewa.**
- Penyisihan bulan itu = (estimasi biaya pengembalian − bagian yang diharapkan diklaim dari deposit lessor) × jam operasi bulan itu ÷ jam sampai pengembalian. Contoh Januari: (7,5 M − 2,5 M) × 420 ÷ 24.000 = 87.500.000. Jam sampai pengembalian memakai isian apa adanya (24.000 di ketiga bulan); tidak dikurangi jam yang sudah berjalan. Penyisihan masuk **beban pokok E5** (K-37), nonkas, tidak lewat pool.
- Akresi bulan itu = saldo provisi akhir bulan lalu × tingkat diskonto tahunan ÷ 12. Masuk **beban keuangan** (K-100), nonkas.
- Saldo provisi = saldo bulan lalu + penyisihan + akresi − pekerjaan pengembalian dibayar (Maret 60 juta). Pekerjaan itu dibayar tunai, tidak menjadi beban lagi, dan **kena PPN masukan** (K-81) tanpa utang.
- Saldonya masuk liabilitas modal kerja (K-96), terpisah dari provisi umum (K-67).

Input: L3.OPS79.ESTIMASI_KONDISI_KEMBALI, L3.OPS79.DEPOSIT_DIKLAIM_DIHARAPKAN, L3.OPS79.JAM_OPERASI_BULAN, L3.OPS79.JAM_SAMPAI_KEMBALI (hasilnya mengisi L2.E5.ESTIMASI_PEML, dengan L2.E5.SIKLUS_BULAN terisi 1 bulan), L3.OPS79.DISKONTO_KEMBALI (mengisi L2.E5.DISKONTO_PROVISI), L3.OPS79.PEKERJAAN_KEMBALI_BAYAR (mengisi L2.E5.PAKAI_PROVISI). Jangan mengisi keempat baris engine itu.
Saldo awal: L2.E5.SALDO_PROVISI.

**K-17b Kompensasi keterlambatan dan pembatalan kepada penumpang.** Beban = kejadian × nilai per kejadian (12; 36; 8 juta). Disajikan sebagai pengurang **pendapatan (beban) lain-lain** (K-100), bukan pengurang pendapatan dan bukan beban pokok. Dibayar tunai bulan itu, tanpa PPN, tidak masuk akrual atau utang.
Input: L3.OPS79.KEJADIAN_KOMPENSASI_PENUMPANG (mengisi L2.E5.HARI_PELANGGARAN), L3.OPS79.NILAI_KOMPENSASI_PENUMPANG (mengisi L2.E5.DENDA_HARI). Jangan mengisi kedua baris engine itu.

**K-17c Blok E5 yang tidak dipakai.** Netral (input kosong): sewa garis lurus, insentif kontrak, properti investasi, konstruksi dan hak konsesi, piutang konsesi, bagi hasil, liabilitas konsesi, biaya layanan pembayaran di beban pokok (biaya pembayaran paket ini lewat K-13), dan konten tayang. Dimensi judul konten tidak punya anggota. Dimensi konsesi punya tiga anggota, tetapi hanya untuk K-17 sampai K-17b. Bila konstruksi konsesi diisi, utang kontraktor akhir bulan = tagihan bulan itu (biaya konstruksi × (1 + tarif PPN × porsi PPN masukan)) × hari bayar kontraktor ÷ hari kalender, tetapi **paling banyak** saldo utang kontraktor akhir bulan lalu + tagihan bulan itu; di sini nol.
Input (kosong): L2.E5.TARIF_SELISIH, L2.E5.INSENTIF_BAYAR, L2.E5.MASA_INSENTIF, L2.E5.CAPEX_PROPERTI, L2.E5.MODE_KONSESI, L2.E5.PORSI_DIJAMIN, L2.E5.BIAYA_KONSTRUKSI, L2.E5.MARGIN_KONSTRUKSI, L2.E5.PORSI_KANAL_KONSTR, L2.E5.HARI_BAYAR_KONTRAKTOR, L2.E5.TARIF_KAPITAL, L2.E5.KEWAJIBAN_KONSESI, L2.E5.PORSI_LALIN, L2.E5.SISA_LALIN, L2.E5.SISA_BULAN, L2.E5.PORSI_GARIS_LURUS, L2.E5.TARIF_EFEKTIF, L2.E5.TERIMA_KETERSEDIAAN, L2.E5.PCT_BAGI, L2.E5.TARIF_AKRESI_LIAB, L2.E5.BAYAR_KONSESI, L2.E5.PCT_BIAYA_BAYAR, L2.E5.JUDUL, L2.E5.KAP_KONTEN, L2.E5.TAYANG, L2.E5.SISA_TAYANG, L2.E5.NILAI_PULIH.

**K-18 Tiket diterima di muka.** Per kanal:
- Penerimaan tiket di muka bulan itu = porsi tiket di muka × (1 − porsi refund) × pendapatan **kotor** angkutan kanal itu, kedua tipe (K-10: sebelum potongan, tanpa nontarif). Contoh berjadwal, Januari: 0,55 × 0,97 × 8.990.000.000 = 4.796.165.000. Refund hanya mengurangi penerimaan ini; tidak ada pos refund lain.
- Penerimaan dibagi rata selama masa jual ke berangkat (berjadwal 2 bulan, barang 1, layanan publik 2), **mulai bulan penerimaan itu sendiri**. Bagian yang diperhitungkan bulan itu = jumlah (penerimaan ÷ masanya) atas semua penerimaan sejak Januari 2027 yang masanya masih berjalan. Contoh berjadwal, Februari: (4.796.165.000 + 3.328.373.125) ÷ 2 = 4.062.269.062,5. Kanal barang bermasa 1 bulan, jadi diperhitungkan seluruhnya di bulan penerimaan dan saldonya selalu nol.
- Saldo tiket di muka = saldo bulan lalu + penerimaan − yang diperhitungkan. Masuk liabilitas modal kerja (K-96).
- Aliran ini **tidak mengubah pendapatan** (K-10 sampai K-16). Yang diperhitungkan mengurangi dasar piutang (K-90); dasar PPN keluaran dikurangi yang diperhitungkan dan **ditambah** penerimaan bulan itu (K-80).

Input: L3.OPS79.PORSI_TIKET_DIMUKA, L3.OPS79.REFUND_PCT (hasilnya mengisi L2.E5.TERIMA_MUKA), L3.OPS79.MASA_JUAL_KE_BERANGKAT (mengisi L2.E5.MASA_MUKA). Jangan mengisi L2.E5.TERIMA_MUKA dan L2.E5.MASA_MUKA.
Saldo awal (nol): L2.E5.SALDO_MUKA.

**K-19 Uang jaminan pelanggan.** Hanya kanal barang. Saldo = saldo bulan lalu + diterima − dikembalikan − dipotong (900; 885; 785 juta). Penerimaan dan pengembalian adalah kas; pemotongan (Februari 15 juta) diakui sebagai **pendapatan lain-lain** (K-100) tanpa kas baru dan tanpa PPN. Saldonya masuk liabilitas modal kerja (K-96).
Input: L2.E5.DEPOSIT_TERIMA, L2.E5.DEPOSIT_KEMBALI, L2.E5.DEPOSIT_POTONG.
Saldo awal: L2.E5.SALDO_DEPOSIT.

**K-19a Aset kontrak (angkutan selesai belum bernota).** Per kanal = pendapatan neto **angkutan** bulan itu, kedua tipe (K-14; tanpa nontarif dan tanpa kompensasi) × hari belum ditagih ÷ hari **kalender**. Hanya kanal barang (6 hari). Dihitung ulang tiap bulan, tanpa PPN, dan tidak mengurangi piutang usaha. Masuk aset modal kerja (K-95).
Input: L2.E5.HARI_BELUM_TAGIH.
Saldo awal: L2.E5.ASET_KONTRAK.

**K-19b Pungutan jasa penumpang dan iuran wajib.** Dipungut atas nama pihak ketiga; bukan pendapatan dan bukan beban.
- Pungutan bulan itu per kanal = (pendapatan kotor − potongan) angkutan kedua tipe × persen pungutan (berjadwal 6%, layanan publik 3%). Nontarif tidak dikenai.
- Pungutan disetor bulan itu = **seluruh** saldo akhir bulan lalu. Karena itu saldo akhir = pungutan bulan itu saja.
- Tidak kena PPN dan tidak masuk piutang usaha. Saldonya masuk liabilitas modal kerja (K-96); hanya perubahannya yang memengaruhi kas.

Input: L3.OPS79.PUNGUTAN_PENUMPANG_PCT (mengisi L2.E5.PUNGUT_PCT; jangan mengisi L2.E5.PUNGUT_PCT).
Saldo awal: L2.E5.SALDO_PUNGUT.

### B.2 Engine operasi armada (E6)

**K-110 Tanpa pendapatan.** Harga per perjalanan, tambahan, waktu tunggu, potongan, klaim, dan beban penjualan khusus E6 kosong. Armada adalah pusat biaya; semua pendapatan ada di E5. Satu-satunya pos laba rugi E6 yang menambah laba adalah klaim asuransi yang pulih (K-127).
Input (kosong): L2.E6.HARGA, L2.E6.TAMBAHAN_UNIT, L2.E6.JAM_LEWAT, L2.E6.TARIF_JAM_LEWAT, L2.E6.DISKON_PCT, L2.E6.KLAIM_PCT, L2.E6.BEBAN_JUAL_LAIN.

---

## C. Kapasitas dan kegiatan

### C.1 Engine penjualan kapasitas angkut (E5)

**K-20 Kapasitas per tipe.**
- Tempat tersedia = tempat terpasang − tempat tutup karena docking (penumpang Maret 1.750 − 250).
- Hari jual = hari **kalender** − hari tutup (kendaraan Februari 28 − 1).
- Kapasitas bulan itu (kapasitas-km) = tempat tersedia × hari jual × km per tempat per hari. Penumpang 9.300.000; 8.400.000; 9.300.000. Kendaraan 1.116.000; 972.000; 1.116.000.
- Luas tersedia = tempat tersedia × luas per tempat (dasar alokasi, K-29).

Input: L3.OPS79.KAP_TEMPAT_TERPASANG (mengisi L2.E5.UNIT_FISIK), L3.OPS79.TEMPAT_TUTUP_PERAWATAN (mengisi L2.E5.UNIT_TUTUP), L3.OPS79.HARI_TUTUP_PERAWATAN (mengisi L2.E5.HARI_TUTUP), L3.OPS79.KM_PER_TEMPAT_HARI (mengisi L2.E5.PUTARAN); jangan mengisi keempat baris engine itu. L2.E5.LUAS_UNIT diisi langsung.

**K-21 Permintaan, terjual, okupansi.** Permintaan per tipe × kanal = isian × (1 + skenario volume).
- Bila jumlah permintaan semua kanal suatu tipe tidak melebihi kapasitasnya, terjual = permintaan. Ini berlaku di ketiga bulan masukan ini.
- Bila melebihi, terjual per kanal = permintaan × kapasitas tipe ÷ jumlah permintaan tipe (pro rata).
- Okupansi total = jumlah terjual kedua tipe ÷ jumlah kapasitas kedua tipe. Tempat-km dan ruang-km **dijumlah lurus**. Di masukan ini 0,6847; 0,5451; 0,7385.

Input: L3.OPS79.PERMINTAAN_KAPASITAS_KM (mengisi L2.E5.PERMINTAAN; jangan mengisi L2.E5.PERMINTAAN).

**K-22 Kapasitas-km ditagih.** Yang lebih besar antara terjual dan minimum tagihan. Minimum kosong, jadi ditagih = terjual. Engine ini tidak punya blok shift.
Input (kosong): L2.E5.MIN_TAGIH.

**K-23 Jam orang dan jam alat.** Per tipe: jam orang = terjual × jam orang per kapasitas-km (0,001 dan 0,003); jam alat = terjual × jam alat per kapasitas-km (0,0002 dan 0,001). Keduanya dasar alokasi (K-29, K-33); jam alat juga dasar tarif pool (K-29a). Basis upah kedua tipe `BULANAN`, jadi E5 **tidak** menimbulkan upah harian atau borongan. Kebutuhan operator dan jam orang tersedia hanya memo.
Input: L2.E5.JAM_ORANG_UNIT, L2.E5.JAM_ALAT_UNIT, L2.E5.BASIS_UPAH (lewat atribut `anggota.csv`); memo: L2.E5.JAM_ORANG_HARI; kosong: L2.E5.TARIF_BORONG, L2.E5.TARIF_BORONG_Q, L2.E5.HC_HARIAN.

### C.2 Engine operasi armada (E6)

**K-112 Perjalanan.** Per kelas × kanal = perjalanan dijadwalkan × (1 + skenario volume). Semua dilayani armada sendiri; tidak ada yang diserahkan ke pihak ketiga. Jumlahnya 640; 536; 660. Perjalanan **tidak** dibatasi kapasitas armada.
Input: L3.OPS79.JADWAL_PERJALANAN (mengisi L2.E6.VOL_LAYANAN; jangan mengisi L2.E6.VOL_LAYANAN); kosong: L2.E6.SUBKON_PCT, L2.E6.TARIF_VENDOR.

**K-118 Unit tersedia, hari siap, dan awak.** Per kelas:
- Unit akhir bulan = unit akhir bulan lalu + kapal baru − kapal dilepas (kosong; isian ini hanya mengubah jumlah kapal, sedangkan penyusutan mengikuti isian pelepasan di K-128a). **Unit tersedia** bulan itu = unit akhir bulan **lalu**, jadi kapal yang dibeli Februari baru tersedia di Maret. Penumpang 6; 6; 7. Kendaraan 4; 4; 4 (termasuk kapal sewa).
- Hari siap per unit = hari **kerja** (K-05) + hari libur tetap beroperasi − hari tidak siap. Penumpang 28; 26; 25. Kendaraan 28; 25; 29.
- Unit-hari siap = unit tersedia × hari siap. Awak = unit tersedia × awak per unit. Orang-hari siap = awak × hari siap.

Awak hanya dasar alokasi (K-129, K-133) dan memo; gaji dihitung dari jumlah orang di K-50.
Input: L3.OPS79.HARI_LIBUR_ARMADA (mengisi L2.E6.HARI_LIBUR_JALAN), L3.OPS79.WAKTU_SIAP_ARMADA (mengisi L2.E6.HARI_OFF; isiannya hari **tidak** siap), L3.OPS79.AWAK_PER_UNIT (mengisi L2.E6.AWAK_UNIT), L3.OPS79.UNIT_BARU (mengisi L2.E6.UNIT_BELI); jangan mengisi keempat baris engine itu. Kosong: L2.E6.UNIT_LEPAS, L2.E6.HC_HARIAN.
Saldo awal: L2.E6.UNIT_AKHIR.

**K-119 Utilisasi armada.** Unit-hari terpakai per kelas = perjalanan kelas (semua kanal) ÷ perjalanan per unit per hari siap (2 dan 3). Utilisasi armada = jumlah unit-hari terpakai kedua kelas ÷ jumlah unit-hari siap kedua kelas (0,9583; 0,8724; 0,9507). Januari: (330 ÷ 2 + 310 ÷ 3) ÷ 280. Engine ini tidak punya blok shift.
Input: L3.OPS79.PERJALANAN_PER_HARI_SIAP (mengisi L2.E6.LAYANAN_HARI; jangan mengisi L2.E6.LAYANAN_HARI).

**K-120 Km tempuh.** Per kelas: km bermuatan = jumlah atas kanal dari (perjalanan × jarak per perjalanan); km total = km bermuatan ÷ (1 − porsi km posisi kosong). Porsi itu adalah porsi terhadap km **total**, bukan tambahan persen. Penumpang Januari: 33.000 ÷ 0,94 = 35.106,383.
Input: L3.OPS79.JARAK_PERJALANAN (mengisi L2.E6.JARAK_LAYANAN), L3.OPS79.POSISI_KOSONG_PCT (mengisi L2.E6.KOSONG_PCT). Jangan mengisi kedua baris engine itu.

**K-120a Muatan per perjalanan.** Muatan dan kapasitas tempat per perjalanan hanya dipakai untuk memo dan cek jadwal (K-151); tarif penanganan muatan kosong, jadi tidak ada biaya atau pendapatan yang mengikuti muatan.
Input: L3.OPS79.MUATAN_PER_PERJALANAN (mengisi L2.E6.MUATAN_LAYANAN), L3.OPS79.KAP_TEMPAT_ARMADA (mengisi L2.E6.KAP_MUATAN); jangan mengisi kedua baris engine itu. Kosong: L2.E6.TARIF_TANGANI.

---

## D. Bahan, energi, beban perjalanan, dan aset armada

### D.1 Engine penjualan kapasitas angkut (E5)

**K-24 Pemakaian makanan penumpang.** Volume komponen `pendapatan tambahan penumpang` semua kanal (K-15) × pemakaian per satuan (0,5). Komponen lain dan kapasitas-km tidak memakai bahan. Contoh Januari: 6.400.000 × 0,004 × 0,5 = 12.800 porsi.
Input: L3.OPS79.PAKAI_MAKANAN_TAMBAHAN (mengisi L2.E5.RESEP_LAYANAN; jangan mengisi L2.E5.RESEP_LAYANAN); kosong: L2.E5.RESEP_UNIT.

**K-26 Pembelian makanan.**
- Target stok akhir = pemakaian **bulan berikut** (K-03) × hari stok (7) ÷ hari kalender **bulan itu**.
- Jumlah dibeli = pemakaian + target stok akhir − stok bulan lalu, minimal nol.
- Stok akhir = stok bulan lalu + dibeli − pemakaian. Nilai pembelian = jumlah dibeli × harga makanan × (1 + skenario bahan). Tidak diindeks.

Input: L3.OPS79.HARGA_MAKANAN (mengisi L2.E5.HARGA_LOKAL), L3.OPS79.STOK_MAKANAN (mengisi L2.E5.DIO_BAHAN). Jangan mengisi kedua baris engine itu.
Saldo awal: L2.E5.STOK_UNIT.

**K-27 Rata-rata tertimbang bulanan.** Harga rata-rata = (saldo Rp bulan lalu + nilai pembelian) ÷ (stok bulan lalu + jumlah dibeli); nol bila pembaginya nol. Biaya makanan = pemakaian × harga rata-rata; menjadi beban pokok komponen pendapatan tambahan. Saldo akhir = saldo bulan lalu + nilai pembelian − biaya makanan.
Saldo awal: L2.E5.SALDO_BAHAN.

**K-28 Listrik langsung terminal dan dermaga.** Per tipe = terjual × kWh per kapasitas-km (0,005 dan 0,02) × harga listrik × indeks inflasi × (1 + skenario energi). Dibebankan langsung ke tipe, tidak lewat pool. Ini **terpisah** dari pool listrik terminal (K-29 pool 4). Termasuk overhead tunai E5 (K-38).
Input: L2.E5.ENERGI_UNIT, L2.E5.HARGA_ENERGI; kosong: L2.E5.ENERGI_UNIT_Q.

### D.2 Engine operasi armada (E6)

**K-121 Pemakaian bahan bakar dan komponen.** Per kelas × input = km total (K-120) × pemakaian per km × (1 + persen selisih pemakaian input itu). Selisih hanya diisi untuk bahan bakar (2%). Pemakaian per input = jumlah kedua kelas.
Input: L3.OPS79.KONSUMSI_BAHAN_BAKAR, L3.OPS79.KONSUMSI_KOMPONEN (keduanya mengisi L2.E6.STANDAR; jangan mengisi L2.E6.STANDAR), L3.OPS79.KELOMPOK_INPUT_ARMADA (mengisi L2.E6.JENIS_INPUT: BBM dan PERAWATAN; jangan mengisi L2.E6.JENIS_INPUT), L2.E6.SELISIH_PAKAI.

**K-122 Harga, pembelian, dan stok input armada.** Per input:
- Harga beli bahan bakar = harga USD × kurs bulan itu (K-09): 12.558; 13.080; 13.325 rupiah. Harga komponen = harga rupiah. Keduanya × (1 + skenario bahan × (1 − porsi energi) + skenario energi × porsi energi). Tidak diindeks inflasi.
- Target stok akhir = pemakaian **bulan berikut** (K-03) × hari stok (5 dan 45) ÷ hari kalender **bulan itu**. Hari stok komponen lebih dari sebulan; tidak dibatasi.
- Jumlah dibeli = pemakaian + target stok akhir − stok bulan lalu, minimal nol (tidak mengikat). Stok akhir = stok bulan lalu + dibeli − pemakaian.

Input: L3.OPS79.HARGA_BAHAN_BAKAR_USD (mengisi L2.E6.HARGA_USD), L3.OPS79.HARGA_KOMPONEN (mengisi L2.E6.HARGA_LOKAL), L3.OPS79.STOK_INPUT_ARMADA (mengisi L2.E6.DIO_INPUT); jangan mengisi ketiga baris engine itu. L2.E6.PORSI_ENERGI diisi langsung.
Saldo awal: L2.E6.STOK_UNIT.

**K-123 Persediaan input dan beban input.** Rata-rata tertimbang per input seperti K-27. Beban bahan bakar per kelas = pemakaian bahan bakar × harga rata-ratanya (**bukan** harga beli bulan itu); beban komponen per kelas = pemakaian komponen × harga rata-ratanya. Saldo akhir Rp = saldo bulan lalu + nilai pembelian − pemakaian × harga rata-rata.
Saldo awal: L2.E6.SALDO_BAHAN.

**K-124 Jasa prasarana, tunjangan awak, dan kasbon.** Per kelas, jumlah atas kanal, masing-masing × indeks inflasi:
- jasa prasarana (labuh, tambat) = perjalanan × jasa per perjalanan. Akun dan pos engine menyebutnya "biaya rute";
- tunjangan dan akomodasi awak = perjalanan × tunjangan per perjalanan. Akun dan pos engine menyebutnya "uang jalan".

Saldo kasbon = jumlah tunjangan awak kedua kelas bulan itu × hari kasbon (5) ÷ hari kalender, dihitung ulang tiap bulan.

**Tunjangan awak ("uang jalan") dibayar tunai lewat kasbon.** Karena itu ia **tidak** berakrual (K-66), **tidak** menimbulkan utang lain-lain (K-92), dan **tidak** masuk dasar PPN masukan (K-81). Bebannya tetap penuh di beban pokok (K-137). Jasa prasarana tetap masuk ketiganya, lewat overhead tunai (K-138).

Premi awak per perjalanan **bukan** di sini, melainkan di upah (K-52).
Input: L3.OPS79.JASA_PRASARANA_PERJALANAN (mengisi L2.E6.RUTE_LAYANAN), L3.OPS79.TUNJANGAN_AWAK_PERJALANAN (mengisi L2.E6.UJ_LAYANAN); jangan mengisi kedua baris engine itu. L2.E6.HARI_KASBON.
Saldo awal: L2.E6.KASBON_SALDO.

**K-126 Servis armada.** Per kelas = (km total × servis per km + unit **tersedia** × servis per unit per bulan) × indeks inflasi.
Input: L3.OPS79.SERVIS_PER_KM (mengisi L2.E6.SERVIS_KM), L3.OPS79.SERVIS_BULANAN (mengisi L2.E6.SERVIS_BULAN_UNIT). Jangan mengisi kedua baris engine itu.

**K-127 Perbaikan darurat dan klaim asuransi.** Perbaikan darurat diisi nominal (kelas kendaraan, Februari 120 juta), tidak diindeks, seluruhnya di beban pokok. Klaim yang pulih = biaya itu × porsi pulih (70%), diakui sebagai **pendapatan lain-lain** (K-100) di bulan yang sama, tidak mengurangi beban pokok dan tanpa PPN. Piutang klaim akhir bulan = jumlah dua bagian, dihitung ulang tiap bulan: (a) klaim pulih **bulan itu** × (hari klaim ÷ hari kalender bulan itu, **paling banyak 1**); (b) klaim pulih **bulan lalu** × ((hari klaim − hari kalender bulan itu, paling sedikit nol) ÷ hari kalender **bulan lalu**, paling banyak 1). Klaim yang lebih lama dari bulan lalu tidak ikut. Di Januari bagian (b) nol: saldo pembuka piutang klaim dianggap cair di bulan itu (di masukan ini saldonya nol). Dengan hari klaim 45: Januari nol; Februari 84.000.000 (45 hari melebihi 28 hari kalender, jadi seluruh klaim, tidak lebih); Maret 84.000.000 × (45 − 31) ÷ 28 = 42.000.000, sisa klaim Februari yang belum cair.
Input: L2.E6.DARURAT, L2.E6.KLAIM_PULIH_PCT, L2.E6.HARI_KLAIM.
Saldo awal: L2.E6.PIUTANG_KLAIM.

**K-128 Docking yang dikapitalisasi.** Per kelas:
- Pengeluaran docking dibayar tunai bulan itu dan dikapitalisasi (penumpang, Maret 2,4 M).
- Amortisasi pengeluaran baru = pengeluaran ÷ interval sampai docking berikut (30 bulan), **mulai bulan pengeluaran itu sendiri**: 80 juta di Maret.
- Amortisasi saldo pembuka = saldo pembuka 31 Des 2026 **semula** ÷ sisa umur, tetap tiap bulan (2,2 M ÷ 15 = 146.666.667; 3,6 M ÷ 20 = 180.000.000), paling banyak sisa saldo pembuka yang belum diamortisasi. Tidak dihitung ulang dari sisa saldo. Bila sisa umur kosong, saldo pembuka tidak diamortisasi.
- Saldo akhir = saldo bulan lalu + pengeluaran − kedua amortisasi.

Input: L3.OPS79.PERAWATAN_BERAT_BAYAR (mengisi L2.E6.DOCKING_BAYAR), L3.OPS79.INTERVAL_PERAWATAN_BERAT (mengisi L2.E6.INTERVAL_DOCKING), L3.OPS79.SISA_UMUR_DOCKING (mengisi L2.E6.DOCKING_SISA_UMUR). Jangan mengisi ketiga baris engine itu.
Saldo awal: L2.E6.DOCKING_SALDO. Baris memo L2.E6.DOCKING_BUKA_ASAL dan L2.E6.DOCKING_BUKA_AKHIR tidak diisi dan tidak diperlukan.

**K-128a Kapal kelolaan engine.** Semua kapal milik sendiri (6 penumpang dan 3 kendaraan di saldo pembuka, 1 penumpang dibeli Februari) dicatat di engine, **bukan** di register aset lapis umum. Per kelas:
- Pembelian = kapal baru × harga per unit (Februari 21 M). Dibayar tunai bulan itu, tanpa utang.
- Penyusutan saldo pembuka = nilai buku pembuka 31 Des 2026 ÷ sisa umur, tetap tiap bulan (78 M ÷ 150 = 520 juta; 54 M ÷ 180 = 300 juta), paling banyak sisa nilai buku pembuka itu dan paling banyak nilai buku bulan lalu − nilai buku kapal dilepas. Bila sisa umur kosong, saldo pembuka tidak disusutkan.
- Penyusutan pembelian baru = pengeluaran ÷ umur manfaat (240), **mulai bulan pembelian itu sendiri** (87,5 juta sejak Februari) walaupun kapalnya baru tersedia bulan berikutnya (K-118). Tanpa nilai sisa. Paling banyak nilai buku yang tersisa (tidak mengikat).
- Nilai buku akhir = nilai buku bulan lalu + pembelian − penyusutan − nilai buku kapal dilepas (nol).

Tidak ada pelepasan kapal di masukan ini: porsi unit dilepas, hasil, nilai buku dilepas, dan laba pelepasan nol, jadi kedua cicilan di atas tidak berkurang. Bila ada pelepasan, aturannya:
- **Kapal yang dilepas tidak disusutkan di bulan lepas** dan sesudahnya. Bagian yang berhenti dihitung dengan **porsi unit dilepas** = unit kelolaan dilepas ÷ unit kelolaan akhir bulan lalu (nol bila tidak ada unit bulan lalu). Unit kelolaan dilepas = yang lebih kecil antara isian dan unit kelolaan bulan lalu. Porsi ini **rata-rata per kelas kapal**, bukan umur dan harga kapal tertentu.
- Dasar penyusutan saldo pembuka dan sisanya dikalikan (1 − porsi unit dilepas) di bulan lepas, dan hasilnya dipakai terus di bulan berikutnya.
- Cicilan pembelian baru dikurangi harga perolehan pembelian yang ikut dilepas ÷ umur manfaat, mulai bulan lepas itu sendiri, dan paling sedikit nol. Harga perolehan yang ikut dilepas = porsi unit dilepas × harga perolehan pembelian yang masih dimiliki akhir bulan lalu (jumlah pembelian sejak Januari − yang sudah ikut dilepas, tanpa saldo pembuka).
- Nilai buku kapal dilepas = unit dilepas × nilai buku bulan lalu ÷ unit kelolaan bulan lalu. Laba pelepasan = unit dilepas × hasil per unit − nilai buku itu, di pendapatan (beban) lain-lain.

Input: L3.OPS79.HARGA_UNIT_BARU (mengisi L2.E6.HARGA_UNIT), L3.OPS79.UMUR_UNIT_BARU (mengisi L2.E6.UMUR_UNIT); jangan mengisi kedua baris engine itu. L2.E6.UNIT_SISA_UMUR diisi langsung. Kosong: L2.E6.UNIT_LEPAS_KELOLA, L2.E6.HASIL_LEPAS_UNIT.
Saldo awal: L2.E6.ASET_UNIT_SALDO, L2.E6.UNIT_KELOLA. Baris memo L2.E6.UNIT_BUKA_ASAL, L2.E6.UNIT_BUKA_AKHIR, dan L2.E6.BRUTO_BARU tidak diisi dan tidak diperlukan.

**K-128b Penyajian aset kelolaan engine.**
- Neraca: saldo docking + nilai buku kapal, kedua kelas = "aset tetap kelolaan engine", di luar aset modal kerja (K-102).
- Arus kas investasi: pengeluaran docking dan pembelian kapal, tanpa PPN (K-103).
- PPN masukan: keduanya masuk dasar (K-81), tanpa utang.
- Laba rugi: amortisasi docking dan penyusutan kapal masuk beban pokok kelasnya **langsung** (K-137), tidak lewat pool, tidak dibagi porsi bersama, dan tidak terkena faktor serap. Keduanya termasuk penyusutan total (K-101).

---

## E. Upah, pool biaya, beban pokok, dan aliran antar-engine

Biaya bersama lapis umum dibagi 30% ke E5 dan 70% ke E6 (K-150).

### E.1 Engine penjualan kapasitas angkut (E5)

**K-29 Pool biaya terminal dan penjualan.** Sepuluh pool, berurutan:

| No | Pool | Isi | Porsi variabel di masukan | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × porsi bersama E5 | 20% | jam orang |
| 2 | staf operasi | Biaya SDM kelompok STAF_PABRIK (K-58) × porsi E5 | kosong (tetap) | jam orang |
| 3 | penyusutan aset operasi | Penyusutan aset register **dan aset hak guna** bertujuan PABRIK (K-62, K-64) × porsi E5 | kosong (tetap) | jam alat |
| 4 | listrik terminal | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | 40% | jam alat |
| 5 | air dan utilitas | Bagian dasar: dasar × indeks inflasi | 40% | kapasitas-km terjual |
| 6 | pemeliharaan peralatan | Bagian dasar: dasar × indeks inflasi | 30% | jam alat |
| 7 | pemeliharaan terminal | Dasar × indeks inflasi | kosong (tetap) | luas tersedia |
| 8 | kebersihan dan keamanan | Dasar × indeks inflasi | 20% | luas tersedia |
| 9 | keselamatan dan mutu | Dasar × indeks inflasi | kosong (tetap) | kapasitas-km terjual |
| 10 | asuransi operasi | Dasar × indeks inflasi | kosong (tetap) | jam alat |

Input: L2.E5.POOL_LISTRIK_DASAR, L2.E5.POOL_AIR_DASAR, L2.E5.POOL_PEML_ALAT_DASAR, L2.E5.POOL_PEML_BANG_DASAR, L2.E5.POOL_KEBERSIHAN_DASAR, L2.E5.POOL_MUTU_DASAR, L2.E5.POOL_ASURANSI_DASAR.

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool E5).** Basisnya **berbeda antarpool**:
- pool 4: tarif × jumlah jam alat kedua tipe (K-23) × indeks inflasi × (1 + skenario energi);
- pool 5: tarif × jumlah kapasitas-km **terjual** kedua tipe × indeks inflasi;
- pool 6: tarif × jumlah jam alat kedua tipe × indeks inflasi.

Perlakuannya:
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead tunai (K-38), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi (K-32).
- Bagian mengikuti kegiatan dibebankan langsung ke tipe menurut porsi basis pool asalnya, tanpa faktor serap.

Input: L2.E5.POOL_LISTRIK_TARIF, L2.E5.POOL_AIR_TARIF, L2.E5.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap E5.** Bagian variabel pool = nilai pool (pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap.
Input: L2.E5.POOL_VAR_PCT.

**K-31 Faktor serap dan beban kapasitas menganggur E5.** Faktor serap = yang lebih kecil antara 1 dan (okupansi total, K-21 ÷ utilisasi normal 0,60). Bagian tetap yang diserap = bagian tetap × faktor serap. Jumlah bagian tetap yang tidak terserap = beban kapasitas menganggur E5, langsung di beban pokok bulan itu. Di masukan ini faktor serap 1; 0,9086; 1 dan beban menganggur hanya Februari (50.393.233).
Input: L3.OPS79.UTIL_NORMAL (mengisi L2.E5.OKUPANSI_NORMAL; jangan mengisi L2.E5.OKUPANSI_NORMAL).

**K-32 Alokasi pool E5.** (Variabel + tetap terserap) tiap pool dibagi langsung ke kedua tipe menurut porsi basis di K-29; pool yang jumlah basisnya nol masuk beban kapasitas menganggur (tidak terjadi). Tambahkan bagian mengikuti kegiatan (K-29a). Hasilnya **overhead per tipe**. Komponen nontarif tidak menerima overhead.

**K-33 Upah langsung E5.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58, termasuk premi awak armada, THR, bonus, BPJS) × porsi bersama E5 (30%), dibagi ke tipe menurut porsi jam orang. Tidak terkena faktor serap.

**K-34 Beban pokok per tipe dan per komponen.** Per tipe = upah langsung (K-33) + listrik langsung (K-28) + overhead per tipe (K-32). Per komponen nontarif = biaya makanan (K-27): hanya pendapatan tambahan; dua komponen lain nol.

**K-37 Beban pokok E5.** Beban pokok kedua tipe + beban pokok ketiga komponen + beban kapasitas menganggur E5 (K-31) + penyisihan pengembalian kapal sewa (K-17a) + varians (nol). Di masukan ini 2.091.121.677; 1.979.712.914; 2.190.425.625. Akresi provisi, kompensasi penumpang, dan beban penjualan kanal tidak termasuk.
Input (kosong pada bulan BP): L2.E5.BIAYA_OPS_GL, L2.E5.PAKAI_GL, L2.E5.PDPT_GL.

**K-38 Overhead tunai E5.** Pool 4 sampai 10 (bagian dasar dan bagian bertarif) + listrik langsung (K-28): 615.604.608; 536.658.094; 644.104.195. **Tidak** termasuk pool 1 sampai 3, upah, makanan, penyisihan pengembalian, kompensasi penumpang, dan beban penjualan kanal. Dipakai di K-66, K-81, dan K-92.

### E.2 Engine operasi armada (E6)

**K-129 Pool biaya armada.** Sembilan pool, berurutan:

| No | Pool | Isi | Porsi variabel di masukan | Basis alokasi |
|---|---|---|---|---|
| 1 | sdm tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG × porsi bersama E6 | 20% | orang-hari siap |
| 2 | staf armada | Biaya SDM kelompok STAF_PABRIK × porsi E6 | kosong (tetap) | orang-hari siap |
| 3 | penyusutan armada | Penyusutan aset register **dan aset hak guna** bertujuan PABRIK × porsi E6; **tanpa** docking dan kapal kelolaan (K-128b) | kosong (tetap) | unit-hari siap |
| 4 | asuransi armada | Jumlah atas kelas dari (unit tersedia × premi per unit per tahun) ÷ 12 × indeks inflasi | kosong (tetap) | unit-hari siap |
| 5 | izin dan kelaikan | Dasar × indeks inflasi | kosong (tetap) | unit-hari siap |
| 6 | hangar galangan dan bengkel | Bagian dasar: dasar × indeks inflasi | 40% | unit-hari siap |
| 7 | sistem operasi | Dasar × indeks inflasi | kosong (tetap) | unit-hari siap |
| 8 | utilitas pool | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | 50% | unit-hari siap |
| 9 | rumah tangga pool | Dasar × indeks inflasi | kosong (tetap) | orang-hari siap |

Input: L3.OPS79.ASURANSI_ARMADA (mengisi L2.E6.PREMI_UNIT_TAHUN), L3.OPS79.IZIN_KELAIKAN (mengisi L2.E6.POOL_IZIN_DASAR), L3.OPS79.HANGAR_BENGKEL (mengisi L2.E6.POOL_BENGKEL_DASAR), L3.OPS79.SISTEM_OPERASI (mengisi L2.E6.POOL_TELEMATIKA_DASAR); jangan mengisi keempat baris engine itu. L2.E6.POOL_UTILITAS_DASAR, L2.E6.POOL_RT_DASAR; kosong: L2.E6.LUAS_ARMADA.

**K-129a Bagian pool yang mengikuti kegiatan (tarif pool E6).** Pool 6 dan 8 punya tarif per **unit-hari siap** (bukan unit-hari terpakai). Bagian mengikuti kegiatan = tarif × jumlah unit-hari siap kedua kelas × indeks inflasi, dan untuk pool 8 juga × (1 + skenario energi). Perlakuannya sama dengan K-29a; dibebankan langsung ke kelas menurut porsi unit-hari siap, tanpa faktor serap.
Input: L2.E6.POOL_BENGKEL_TARIF, L2.E6.POOL_UTILITAS_TARIF.

**K-130 Pemisahan variabel dan tetap E6.** Seperti K-30, dengan pool 6 dan 8 dihitung dari bagian dasar saja.
Input: L2.E6.POOL_VAR_PCT.

**K-131 Faktor serap dan beban kapasitas menganggur E6.** Faktor serap = yang lebih kecil antara 1 dan (utilisasi armada, K-119 ÷ utilisasi normal 0,90). Bagian tetap yang tidak terserap = beban kapasitas menganggur E6. Di masukan ini faktor serap 1; 0,9693; 1 dan beban menganggur hanya Februari (36.695.870). Faktor serap kedua engine terpisah. Amortisasi docking dan penyusutan kapal kelolaan tidak ikut.
Input: L3.OPS79.KAP_NORMAL_ARMADA (mengisi L2.E6.KAP_NORMAL; jangan mengisi L2.E6.KAP_NORMAL).

**K-132 Alokasi pool E6.** (Variabel + tetap terserap) tiap pool dibagi langsung ke kedua kelas menurut porsi basis di K-129, lalu ditambah bagian mengikuti kegiatan (K-129a). Hasilnya **overhead per kelas**.

**K-133 Upah awak per kelas.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58) × porsi bersama E6 (70%), dibagi ke kelas menurut porsi awak (K-118; 108 : 88 di Januari dan Februari, 126 : 88 di Maret). Tidak terkena faktor serap.

**K-137 Beban pokok E6.** Per kelas = upah awak (K-133) + bahan bakar dan komponen (K-123) + servis (K-126) + perbaikan darurat bruto (K-127) + tunjangan awak dan jasa prasarana (K-124) + amortisasi docking (K-128) + penyusutan kapal kelolaan (K-128a) + overhead per kelas (K-132).
Beban pokok E6 = jumlah kedua kelas + beban kapasitas menganggur E6 (K-131) + varians (nol). Di masukan ini 11.355.915.946; 10.763.083.147; 12.186.988.045.
Input (kosong pada bulan BP): L2.E6.HPP_GL.

**K-138 Overhead tunai E6.** Pool 4 sampai 9 (bagian dasar dan bagian bertarif) + servis (K-126) + jasa prasarana (K-124) + perbaikan darurat bruto (K-127): 2.553.627.469; 2.430.469.217; 2.685.915.231. **Tidak** termasuk tunjangan awak (dibayar tunai lewat kasbon, K-124), bahan bakar, komponen, upah, docking, dan penyusutan. Dipakai di K-66, K-81, dan K-92.

### E.3 Aliran antar-engine dan lingkup

**K-150 Biaya bersama lapis umum.** Biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58) serta penyusutan aset register dan aset hak guna bertujuan PABRIK (K-62, K-64) dihitung **sekali** di lapis umum, lalu dibagi: E5 30%, E6 70%. Porsi yang sama berlaku untuk **semua** jenis biaya itu, tanpa penelusuran: 30% penyusutan hak guna kapal sewa dan 30% premi awak dipikul penjualan, dan 70% penyusutan dermaga dan terminal dipikul armada. Kedua porsi diisi terpisah dan tidak dipaksa berjumlah 1 (di masukan ini tepat 1). Jumlah yang dibagi 3.988.216.809; 4.125.490.228; 4.147.538.228.
Input: L3.OPS79.PORSI_BERSAMA_E5 (mengisi L2.E5.PORSI_BERSAMA), L3.OPS79.PORSI_BERSAMA_E6 (mengisi L2.E6.PORSI_BERSAMA). Jangan mengisi kedua baris engine itu.

**K-151 Jadwal, muatan, dan permintaan.** Jadwal E6 **tidak** menghitung penjualan E5: permintaan kapasitas-km (K-21) dan unit layanan publik (K-17) diisi sendiri. Di masukan ini isiannya selaras (permintaan = perjalanan × muatan × jarak; unit layanan publik = jumlah perjalanan kanal itu di kedua kelas), tetapi tidak ada rumus yang memaksanya. Satu cek memo membandingkan jumlah kapasitas-km E5 dengan jumlah (perjalanan × kapasitas tempat × jarak) E6; hasilnya nol di ketiga bulan dan tidak memengaruhi laporan.

**K-152 Penjualan internal dan eliminasi.** Tidak ada. Armada tidak menagih penjualan kapasitas. Tidak ada eliminasi di pendapatan, beban pokok, PPN, atau utang.
Input (kosong): L2.E5.PORSI_INTERNAL, L2.E6.PORSI_INTERNAL.

**K-153 Penjumlahan kedua engine di lapis umum.** Lapis umum memakai jumlah E5 + E6:

| Pos lapis umum | E5 | E6 |
|---|---|---|
| Pendapatan bersih per kanal | K-16 (termasuk kompensasi, K-17) | nol |
| Dasar piutang per kanal | pendapatan neto kanal − tiket di muka diperhitungkan (K-16, K-18) | nol |
| Dasar PPN keluaran per kanal | dasar piutang + penerimaan tiket di muka (K-18) | nol |
| Beban pokok | K-37 | K-137 |
| Pembelian bahan | makanan (K-26) | bahan bakar dan komponen (K-122) |
| Persediaan | makanan (K-27) | bahan bakar dan komponen (K-123) |
| Aset operasi lain | aset kontrak (K-19a) + piutang kompensasi (K-17) | kasbon (K-124) + piutang klaim (K-127) |
| Liabilitas operasi lain | tiket di muka (K-18) + uang jaminan (K-19) + pungutan (K-19b) + provisi pengembalian (K-17a) | nol |
| Pendapatan (beban) lain-lain | uang jaminan dipotong (K-19) − kompensasi penumpang (K-17b) | klaim asuransi pulih (K-127) |
| Beban keuangan engine | akresi provisi (K-17a) | nol |
| Overhead tunai | K-38 | K-138 (tanpa tunjangan awak) |
| Beban penjualan khusus engine | K-13 | nol |
| Upah harian dan premi | nol | premi awak (K-52) |
| Aset tetap kelolaan engine, pengeluaran investasi, dan penyusutannya | nol | docking dan kapal (K-128, K-128a) |
| Dasar PPN masukan tambahan (tanpa utang) | pekerjaan pengembalian dibayar (K-17a) | docking dan pembelian kapal |

**K-154 Lingkup dimensi.** Kanal dipakai bersama. Huruf `m` berarti makanan di E5 dan input armada di E6; huruf `g` berarti sepuluh pool di E5 dan sembilan pool di E6. Tipe `t` (E5) dan kelas `v` (E6) bernama mirip tetapi berbeda: tidak ada pemetaan otomatis di antara keduanya. Yang dijumlah lintas engine hanya pos di K-153.

---

## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Kosong (nol). Bila diisi: (kapasitas-km terjual + perjalanan) per kanal × ongkos kirim per unit, kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi lapis umum.** Kosong (nol); komisi agen paket ini lewat K-13. Bila diisi: pendapatan bersih kanal (K-16, termasuk kompensasi) × persen komisi.
Input: L1.8.KOMISI_PCT (kosong).

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain; tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing.** Kosong (nol).
Input: L1.8.LISTING (kosong).

**K-44† Isi beban penjualan.** Pengiriman (nol) + komisi lapis umum (nol) + promosi (K-42) + listing (nol) + biaya SDM kelompok JUAL (K-58) + penyusutan aset register bertujuan JUAL (kendaraan operasional) + beban kerugian piutang (K-90, bisa negatif) + beban penjualan kanal (K-13).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini sepuluh pos diisi untuk satu departemen (yang kosong: pemeliharaan kantor, representasi, sumbangan, lain-lain); jumlah dasarnya 363 juta per bulan. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset register dan aset hak guna bertujuan UMUM (hanya peralatan kantor).
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (250 juta × 25% = 62,5 juta per bulan), tidak diindeks. Dibayar tunai di bulan yang sama dan tidak kena PPN. Ini **bukan** biaya bersama kedua engine (K-150).

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (awak kapal dan petugas terminal, satu kumpulan), TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar (262, 40, 15, 25, 20) + jumlah khusus (kosong). Awak menurut kapal (K-118) dan kebutuhan operator terminal (K-23) tidak mengubahnya.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong).

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (diisi untuk LANGSUNG 10% dan TIDAK_LANGSUNG 5%).
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Premi awak (upah variabel).** Hanya untuk kelompok LANGSUNG. Jumlahnya = jumlah atas kelas dan kanal dari (perjalanan, K-112 × premi awak per perjalanan) × indeks upah × (1 + skenario upah). Januari: 330 × 150.000 + 310 × 200.000 = 111.500.000. Jam pekerja harian per perjalanan kosong, jadi tarif jam harian yang terisi tidak menghasilkan biaya. E5 tidak menyumbang (K-23). Tidak ada biaya shift tambahan di kedua engine.
Input: L3.OPS79.PREMI_AWAK_PERJALANAN (mengisi L2.E6.PREMI_LAYANAN; jangan mengisi L2.E6.PREMI_LAYANAN), L1.9.TARIF_JAM_HARIAN; kosong: L2.E6.JAM_ORANG_LAYANAN.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54† Bonus.** Sama dengan THR, memakai faktor bonus (2 untuk UMUM, 1 untuk kelompok lain) dan bulan bonus (di masukan: 12). Karena bulan bonus di luar horizon, utang bonus terus bertambah dan tidak ada pembayaran.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (di masukan ini batas hanya untuk Kesehatan 12 juta dan JP 10 juta). Dasar iuran tidak termasuk lembur. Iuran atas upah harian, premi, dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + premi awak bulan itu, hanya LANGSUNG) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diisi langsung (45 juta). Seluruhnya di beban umum (tidak dialokasi ke engine) dan bersifat nonkas. Pembayaran pesangon (Februari 60 juta) mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik; Maret 20 juta) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + premi awak (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG: 30% ke upah langsung E5 (K-33), 70% ke upah awak E6 (K-133);
- TIDAK_LANGSUNG: 30% ke pool 1 E5 (K-29), 70% ke pool 1 E6 (K-129);
- STAF_PABRIK: 30% ke pool 2 E5, 70% ke pool 2 E6;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal register dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu dipindah ke harga perolehan. Di masukan ini gangway dan peralatan sandar baru dibelanjakan Januari (1,5 M) dan siap pakai Februari, jadi AdP akhir Januari 1,5 M lalu nol.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Berhenti setelah umur habis. AdP tidak disusutkan. Di masukan ini per bulan: dermaga dan terminal 100.000.000; peralatan terminal dan tiket 50.000.000; gangway baru (1.500 − 100 juta) ÷ 96 = 14.583.333 mulai Februari; kendaraan operasional 11.458.333; peralatan kantor 16.666.667. Penyusutan per tujuan:
- PABRIK (tiga aset pertama) dibagi 30 : 70 ke pool 3 kedua engine (K-29, K-129), bukan menurut pemakai asetnya;
- JUAL (kendaraan operasional) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Kapal milik sendiri dan docking tidak ada di register ini (K-128, K-128a).
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Tidak ada pelepasan di masukan ini (nol). Bila ada: harga perolehan dan akumulasi per akhir bulan lalu dihapus, aset tidak disusutkan bulan itu, dan laba = hasil − nilai buku di pendapatan (beban) lain-lain.
Input (kosong): L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa kapal (PSAK 116).** Satu sewa, kapal roro (tujuan **PABRIK**), sudah berjalan **sejak Juli 2026**: 380 juta per bulan dibayar di muka, 60 bulan, diskonto 10% setahun. Aset hak guna dan liabilitasnya masuk lewat saldo pembuka; tidak ada penambahan di horizon.
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif diskonto ÷ 12. Liabilitas akhir = awal + bunga − pembayaran.
- Penyusutan aset hak guna = nilai kini awal ÷ masa sewa (60). Nilai kini awal **dihitung ulang** dari pembayaran bulan itu: anuitas **di muka** sebesar pembayaran bulanan selama 60 bulan dengan tarif bulanan 10% ÷ 12 = 18.033.880.564, jadi penyusutan 300.564.676 per bulan. Angka ini tidak diambil dari saldo pembuka aset hak guna.
- Aset hak guna akhir = awal − penyusutan. Karena tujuannya PABRIK, penyusutannya masuk pool 3 **kedua** engine, 30 : 70.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila **kosong**. Di masukan ini sisa masa kosong: 200 juta ÷ 12 = 16.666.667, ditambah pembayaran Januari 1,2 M ÷ 12 = 100.000.000, jadi 116.666.667 per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL (kosong).

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, 14 pos K-45 + overhead tunai E5, K-38 + overhead tunai E6, K-138) bulan itu × hari akrual ÷ hari kalender. Tunjangan awak (K-124), pembelian makanan, bahan bakar, dan komponen, beban penjualan, premi awak, dan pengeluaran aset tidak masuk dasar akrual. Akrual tanpa PPN. Saldo pembuka akrual dipakai apa adanya dari masukan dan tidak dihitung ulang, jadi perubahan saldo Januari, dan karena itu kas Januari, bisa memuat penyesuaian sekali. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi (Februari 80 juta) disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian (Maret 30 juta) mengurangi saldo provisi dan kas, tanpa PPN. Saldo = awal + beban − pemakaian. Terpisah dari provisi pengembalian kapal sewa (K-17a).
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input (kosong): L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver. Bila kas itu di bawah kas minimum (6 M), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70. Di masukan ini revolver tidak bergerak di Januari dan Februari; di Maret kas sebelum revolver 1.706.931.559, jadi ditarik 4.293.068.441 dan kas akhir tepat 6 M. Penarikan itu belum berbunga di Maret.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72† Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu. Di masukan ini dividen 3 M dibayar Maret; tidak ada setoran modal.
Input: L1.13.SETOR_MODAL (kosong), L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Dasar per kanal = pendapatan neto kanal (K-16, **tanpa** kompensasi layanan publik) − tiket di muka yang diperhitungkan bulan itu + penerimaan tiket di muka bulan itu (K-18). PPN keluaran = jumlah atas kanal dari (dasar × porsi kena PPN kanal, di masukan ini 1 untuk ketiganya) × tarif PPN. Jadi PPN atas tiket di muka terutang saat uang diterima. Di masukan ini 2.121.964.955; 1.257.918.757; 2.113.254.681. Tidak kena PPN keluaran: kompensasi layanan publik, pungutan (K-19b), uang jaminan yang dipotong, dan klaim asuransi yang pulih.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian makanan, bahan bakar, dan komponen (K-26, K-122) + dasar pembelian non-bahan + belanja modal register (K-61) + pengeluaran docking dan pembelian kapal (K-128, K-128a) + pekerjaan pengembalian kapal sewa yang dibayar (K-17a). Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai E5 (K-38) + overhead tunai E6 (K-138) + pengiriman (nol) + promosi + listing (nol) + beban penjualan kanal (K-13). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (90%). Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: tunjangan awak (dibayar tunai lewat kasbon, K-124), gaji, premi awak, BPJS, penyisihan dan akresi provisi, kompensasi penumpang, pungutan, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, pemakaian provisi umum, alokasi antarperusahaan, penyusutan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif). Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini setoran 900 juta; 1.100.743.016; nol, dan saldonya 1.100.743.016; −1.643.831.980 (karena PPN masukan atas kapal); −718.016.555.

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (40 juta per bulan) − rugi fiskal awal tahun (kosong). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruhnya). Di masukan ini kumulatif Februari rugi, jadi PPh tahun berjalan 360.080.242; 0; 299.253.692 dan beban pajak kini Februari **negatif** (−360.080.242).
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL (kosong).

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (350 juta per bulan) dan pelunasan PPh 29 (Maret 600 juta) dibayar tunai. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Di masukan ini 610.080.242; −100.000.000; −750.746.308. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi langsung. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi. Di masukan ini saldonya aset dan naik setiap bulan, jadi ada **manfaat** 10, 10, 15 juta (beban negatif, menambah laba).
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-79 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = (pendapatan neto kanal, K-16, **tanpa** kompensasi layanan publik − tiket di muka yang diperhitungkan bulan itu, K-18) × (1 + porsi kena PPN × tarif PPN) × hari piutang (7, 30, 10) ÷ hari kalender. Contoh berjadwal, Januari: (9.570.000.000 − 2.398.082.500) × 1,11 × 7 ÷ 31. Cadangan kerugian per kanal = saldo piutang (termasuk PPN) × persen cadangan (0,5%, 2%, 1%). Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (di beban penjualan; negatif di Januari dan Februari). Aset kontrak (K-19a) dan piutang kompensasi (K-17) tidak mengurangi piutang dan tidak dicadangkan. Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha.** Saldo = pembelian makanan, bahan bakar, dan komponen bulan itu (K-26, K-122) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain.** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Tunjangan awak (K-124), belanja modal, docking, pembelian kapal, dan pekerjaan pengembalian tidak menimbulkan utang. Saldo pembuka utang lain-lain dipakai apa adanya dari masukan dan tidak dihitung ulang, jadi perubahan saldo Januari, dan karena itu kas Januari, bisa memuat penyesuaian sekali.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pemasok diisi sebagai saldo akhir bulan (5; 1,5; 1,6 M); perubahannya adalah arus kas operasi. Uang muka ini **tidak** otomatis dipakai saat kapal dibeli: pembelian Februari tetap 21 M di arus kas investasi. Uang muka pelanggan lapis umum kosong; tiket di muka ada di K-18.
Input: L1.14.UM_PEMASOK, L1.14.UM_PELANGGAN (kosong).

**K-94† Persediaan di neraca.** Persediaan = makanan E5 (K-27) + bahan bakar dan komponen E6 (K-123).

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak, K-19a; piutang kompensasi, K-17; kasbon, K-124; piutang klaim, K-127) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).
Input (kosong): L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN.

**K-96† Liabilitas modal kerja.** Utang usaha (K-91) + utang lain-lain (K-92) + uang muka pelanggan lapis umum (nol) + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi umum (K-67) + liabilitas operasi lain engine (tiket di muka, K-18; uang jaminan, K-19; pungutan, K-19b; provisi pengembalian, K-17a). Saldo PPN atau PPh yang lebih bayar mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih = jumlah ketiga kanal (K-16), termasuk kompensasi layanan publik
- − Beban pokok penjualan = beban pokok E5 (K-37) + beban pokok E6 (K-137)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: input lain-lain (15 juta di Februari) − beban provisi umum (K-67) + uang jaminan dipotong (K-19) − kompensasi penumpang (K-17b) + klaim asuransi pulih (K-127) + laba pelepasan aset (nol). Di masukan ini −12; −2; −8 juta
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa + akresi provisi pengembalian (K-17a) − pendapatan bunga − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja)
- = Laba komprehensif

Pendapatan bunga dan input lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset register + penyusutan aset hak guna + amortisasi docking (K-128) + penyusutan kapal kelolaan (K-128a), yaitu **seluruh** penyusutan bulan itu: 1.625.356.343; 1.727.439.676; 1.807.439.676. EBITDA = laba usaha + penyusutan total. Penyisihan pengembalian dan amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset register + aset dalam penyelesaian + aset hak guna + aset tetap kelolaan engine (K-128b) + saldo pajak tangguhan neto (**bertanda**, K-85).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan (di masukan ini negatif)
  - − laba pelepasan aset (nol)
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk penyisihan dan akresi provisi pengembalian, yang nonkas)
  - − pengukuran kembali imbalan kerja (menaikkan liabilitas imbalan kerja tanpa lewat laba; Maret 20 juta)

  Karena itu bunga, pajak, pungutan, uang jaminan, tiket di muka, kompensasi pemerintah yang diterima, pekerjaan pengembalian, uang muka pemasok, dan PPN atas pembelian (termasuk atas kapal dan docking) berada di operasi.
- **Investasi** = − belanja modal register − pengeluaran docking − pembelian kapal, semuanya tanpa PPN (hasil pelepasan nol): −1,5; −21; −2,4 M.
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih.

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81.
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.
- OCI pengukuran kembali = − pengukuran kembali imbalan kerja (K-57); OCI lindung nilai nol.

---

## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Pos berdimensi ditulis untuk semua anggota; yang tidak berisi bernilai nol. Pos bernama sama di E5 dan E6 adalah pos berbeda.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS79.TIKET_DIMUKA_NETO | Penerimaan tiket di muka per kanal bulan itu (K-18) = porsi di muka × (1 − refund) × pendapatan **kotor** angkutan; dasarnya **tidak** dikurangi potongan dan **tidak** memuat nontarif; ini arus penerimaan, **bukan** saldo. |
| L3.OPS79.BEBAN_PENJUALAN_KANAL | Komisi agen + biaya pembayaran per kanal (K-13), dari pendapatan kotor angkutan; **tidak** termasuk promosi, SDM penjualan, dan PPN. |
| L3.OPS79.PENYISIHAN_KEMBALI | Penyisihan pengembalian kapal sewa bulan itu (K-17a), setelah dikurangi bagian yang diklaim dari deposit; **tidak** termasuk akresi. |
| L2.E5.KAP_BULAN | Kapasitas per tipe (K-20) = tempat tersedia × hari jual × km per tempat per hari; **setelah** tempat tutup dan hari tutup; kapasitas-km. |
| L2.E5.TERJUAL | Kapasitas-km terjual per tipe × kanal (K-21), setelah skenario dan batas kapasitas; **termasuk** layanan publik. |
| L2.E5.OKUPANSI_TOTAL | Jumlah terjual kedua tipe ÷ jumlah kapasitas kedua tipe (K-21); **bukan** rata-rata okupansi per tipe; tidak dibatasi utilisasi normal. |
| L2.E5.PDPT_NETO | Pendapatan neto angkutan per tipe × kanal (K-14) = kotor − potongan − klaim (nol); **tidak** termasuk nontarif, kompensasi layanan publik, dan PPN. |
| L2.E5.PDPT_LAYANAN | Pendapatan nontarif per komponen × kanal (K-15); **tidak** termasuk pendapatan angkutan dan PPN. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto kanal (K-16) = angkutan neto kedua tipe + ketiga komponen nontarif; **tidak** termasuk kompensasi layanan publik; **tidak** dikurangi beban penjualan kanal. |
| L2.E5.SALDO_MUKA | Saldo akhir tiket di muka per kanal (K-18) = saldo lalu + penerimaan − yang diperhitungkan; tanpa PPN; **tidak** termasuk uang jaminan dan pungutan. |
| L2.E5.SALDO_PUNGUT | Saldo akhir pungutan pihak ketiga per kanal (K-19b) = pungutan bulan itu, karena saldo lalu disetor penuh. |
| L2.E5.ASET_KONTRAK | Angkutan selesai belum bernota per kanal (K-19a), dari pendapatan neto angkutan dan hari kalender; tanpa PPN; **tidak** termasuk piutang usaha dan piutang kompensasi. |
| L2.E5.SALDO_PIUT_KOMP | Saldo akhir piutang kompensasi pemerintah (K-17), di anggota `kompensasi layanan publik`; dua anggota lain nol. |
| L2.E5.SALDO_PROVISI | Saldo akhir provisi pengembalian kapal sewa (K-17a), di anggota `kondisi pengembalian armada`; **termasuk** akresi dan dikurangi pekerjaan dibayar; **tidak** termasuk provisi umum. |
| L2.E5.SALDO_BAHAN | Saldo Rp akhir makanan penumpang (K-27); tanpa PPN; **tidak** termasuk persediaan armada. |
| L2.E5.ENERGI_T | Listrik langsung terminal dan dermaga per tipe (K-28), sudah diindeks; **tidak** termasuk pool listrik terminal. |
| L2.E5.UPAH_T | Upah langsung per tipe (K-33) = 30% × **seluruh** biaya SDM LANGSUNG (termasuk premi awak, THR, bonus, BPJS) menurut jam orang; **tidak** termasuk TIDAK_LANGSUNG dan STAF_PABRIK. |
| L2.E5.OVH_GERAK | Bagian mengikuti kegiatan pool 4, 5, dan 6 per tipe (K-29a); **tanpa** faktor serap; **tidak** termasuk bagian dasar dan listrik langsung. |
| L2.E5.OVH_T | Overhead per tipe (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian bertarif; **tidak** termasuk upah langsung, listrik langsung, dan beban menganggur. |
| L2.E5.IDLE | Beban kapasitas menganggur E5 (K-31) = bagian tetap pool dasar yang tidak terserap; **tidak** termasuk beban menganggur E6. |
| L2.E5.HPP_T | Beban pokok per tipe (K-34) = upah + listrik langsung + overhead; **tidak** termasuk makanan, beban menganggur, penyisihan pengembalian, dan biaya armada E6. |
| L2.E5.HPP_Q | Beban pokok per komponen nontarif (K-34) = biaya makanan; hanya pendapatan tambahan yang berisi. |
| L2.E6.UNIT_HARI_SIAP | Unit-hari siap per kelas (K-118) = unit tersedia (**akhir bulan lalu**) × hari siap; kapal baru ikut mulai bulan berikutnya; termasuk kapal sewa. |
| L2.E6.JARAK_TOTAL | Km total per kelas (K-120), **termasuk** km posisi kosong. |
| L2.E6.BELI_UNIT | Jumlah bahan bakar dan komponen dibeli (K-122) = pemakaian + target stok − stok lalu, minimal nol; satuan input, bukan rupiah. |
| L2.E6.HARGA_RATA | Harga rata-rata tertimbang per input (K-123), dari saldo lalu + pembelian; rupiah; **bukan** harga beli bulan itu. |
| L2.E6.BEBAN_BBM | Beban bahan bakar per kelas (K-123) = pemakaian (termasuk selisih 2%) × harga rata-rata; **tidak** termasuk komponen. |
| L2.E6.BEBAN_SERVIS | Servis per kelas (K-126), bagian per km + bagian per unit, sudah diindeks; **tidak** termasuk komponen, perbaikan darurat, docking, dan pool bengkel. |
| L2.E6.BEBAN_RUTE | Jasa prasarana per kelas (K-124), sudah diindeks; **tidak** termasuk tunjangan awak. |
| L2.E6.UTIL_ARMADA | Utilisasi armada (K-119) = unit-hari terpakai ÷ unit-hari siap, kedua kelas dijumlah; tidak dibatasi 1. |
| L2.E6.UPAH_VARIABEL | Premi awak kedua kelas (K-52), sudah × indeks upah; **tidak** termasuk gaji bulanan, THR, bonus, BPJS, tunjangan awak (K-124), dan biaya shift (tidak ada); **sebelum** porsi bersama. |
| L2.E6.UPAH_ARMADA | Upah awak per kelas (K-133) = 70% × **seluruh** biaya SDM LANGSUNG menurut porsi awak; **tidak** termasuk tunjangan awak dan pool SDM. |
| L2.E6.DOCKING_SALDO | Saldo docking dikapitalisasi per kelas (K-128) = saldo lalu + pengeluaran − amortisasi; **tidak** termasuk nilai buku kapal. |
| L2.E6.ASET_UNIT_SALDO | Nilai buku kapal kelolaan engine per kelas (K-128a), lama dan baru; **tidak** termasuk docking dan aset hak guna kapal sewa. |
| L2.E6.PENY_UNIT | Penyusutan kapal kelolaan per kelas (K-128a), saldo pembuka + pembelian baru, tanpa kapal yang dilepas sejak bulan lepas (tidak ada di masukan ini); **tidak** termasuk amortisasi docking dan pool penyusutan. |
| L2.E6.OVH_ARMADA | Overhead per kelas (K-132) = alokasi (variabel + tetap terserap) sembilan pool + bagian bertarif; **tidak** termasuk upah awak, servis, docking, penyusutan kapal, dan beban menganggur. |
| L2.E6.IDLE | Beban kapasitas menganggur E6 (K-131); **tidak** termasuk beban menganggur E5, docking, dan penyusutan kapal. |
| L2.E6.HPP | Beban pokok per kelas (K-137), semua komponennya; **tidak** termasuk beban menganggur. |
| L3.OPS79.LABA_KOTOR_PER_PERJALANAN | (Pendapatan bersih laporan, termasuk kompensasi layanan publik − beban pokok kedua engine, termasuk beban menganggur dan penyisihan pengembalian) ÷ jumlah perjalanan kedua kelas (K-112). |
| L3.OPS79.PERAWATAN_PER_PERJALANAN | (Servis, K-126 + beban komponen, K-123 + amortisasi docking, K-128) kedua kelas ÷ jumlah perjalanan; **tidak** termasuk perbaikan darurat, pool bengkel, dan penyisihan pengembalian. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. Akun neraca = saldo akhir bulan (aset debit positif, liabilitas dan ekuitas kredit negatif). Beban dicatat **menurut sifat** dan **sebelum** dibagi ke engine: gaji di akun SDM, penyusutan di akun PENY dan PENY_ROU. Tidak ada eliminasi antar-engine.

Kontrol TB: jumlah semua akun neraca = 0, dan jumlah akun laba rugi **tanpa IDLE** = − laba bersih kumulatif. Bila IDLE ikut dijumlah, selisihnya tepat sebesar saldo IDLE, karena IDLE mencatat ulang bagian overhead yang tidak terserap, yang biayanya sudah ada di akun sifatnya, dan belum punya akun lawan. IDLE satu-satunya akun seperti itu di paket ini.

| Akun | Engine | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E5 | pendapatan **kotor** angkutan (K-10), sebelum potongan; tanpa nontarif dan kompensasi; kredit |
| POTONGAN | E5 | K-11; debit |
| K5_PDPT_LAYANAN | E5 | pendapatan ketiga komponen nontarif (K-15); kredit |
| K17_PDPT_KOMPENSASI | E5 | klaim kompensasi layanan publik (K-17), bukan kas yang diterima; kredit |
| K17_BEBAN_PEML_PERIODIK | E5 | penyisihan pengembalian kapal sewa (K-17a) |
| K17_BEBAN_AKRESI_PROVISI | E5 | akresi provisi pengembalian (K-17a) |
| K17_BEBAN_DENDA | E5 | kompensasi penumpang (K-17b) |
| HPP | E5 | biaya makanan penumpang: pemakaian (K-24) × harga rata-rata (K-27); debit. **Hanya bahan**: upah, listrik, overhead, penyisihan pengembalian, dan seluruh biaya armada E6 tidak ada di sini (bahan bakar dan komponen di ARM_BBM dan ARM_BAHAN_AWAT). Lawannya PERS_BAHAN |
| ENERGI | E5 | listrik langsung (K-28) |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT | E5 | pool 4, 5, 6: bagian dasar **+** bagian bertarif (K-29a) |
| K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | E5 | pool 7 sampai 10 (K-29), penuh sebelum faktor serap |
| JUAL_KHUSUS | E5 | beban penjualan kanal (K-13) |
| ARM_BBM, ARM_BAHAN_AWAT | E6 | beban bahan bakar; beban komponen (K-123) |
| ARM_SERVIS, ARM_DARURAT | E6 | K-126; perbaikan darurat bruto (K-127) |
| ARM_UJ, ARM_RUTE | E6 | tunjangan awak (dibayar tunai lewat kasbon, tidak ada di AKRUAL, UTANG_LAIN, dan PPN_MASUK); jasa prasarana (K-124) |
| ARM_AMORT_DOCKING, ARM_PENY_UNIT | E6 | K-128; K-128a |
| ARM_PDPT_KLAIM | E6 | klaim asuransi yang pulih (K-127); kredit |
| OVH_ARM_ASURANSI, OVH_ARM_IZIN, OVH_ARM_TELEMATIKA, OVH_ARM_RT | E6 | pool 4, 5, 7, 9 (K-129), penuh sebelum faktor serap |
| OVH_ARM_BENGKEL, OVH_ARM_UTILITAS | E6 | pool 6 dan 8: bagian dasar **+** bagian bertarif (K-129a) |
| IDLE | E5 + E6 | beban kapasitas menganggur **kedua** engine (K-31, K-131); hanya Februari berisi, 87.089.103 |
| GAJI_POKOK | umum | gaji bulanan termasuk tunjangan dan lembur, kelima kelompok (K-51); tanpa premi awak |
| UPAH_HARIAN | E6 | premi awak (K-52) |
| THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | umum | beban akrual kelima kelompok (K-53 sampai K-55), bukan pembayarannya |
| IMBALAN | umum | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| PROMOSI | umum | K-42 |
| CKPN_BEBAN | umum | beban kerugian piutang (K-90); bisa kredit |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_IZIN, GA_ASURANSI, GA_TI, GA_BANK | umum | sepuluh beban umum tunai yang diisi (K-45); empat akun GA lain nol |
| JASA_MANAJEMEN | umum | alokasi biaya bersama antarentitas (K-45) |
| AMORT_PREPAID | umum | K-65 |
| PENY, PENY_ROU | umum | penyusutan register semua tujuan (K-62); penyusutan aset hak guna (K-64). **Tidak** termasuk docking dan kapal kelolaan |
| BUNGA_BANK, BUNGA_SEWA | umum | bunga pinjaman (K-70); bunga sewa (K-64) |
| PDPT_BUNGA | umum | input bulanan (K-100); kredit |
| LAIN_LAIN | umum + E5 | input lain-lain (K-100) **+ uang jaminan pelanggan yang dipotong** (K-19); kredit |
| PROVISI_BEBAN | umum | beban provisi umum (K-67) |
| PAJAK_KINI, PAJAK_TANGGUHAN | umum | K-83 (turun di Februari), K-85 (kredit) |
| PPN_MASUK, PPH25 | umum | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) dan jumlah PPh 25 dibayar sejak Januari; debit |
| UTANG_PPN | umum | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| UTANG_PPH | umum | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| SALDO_LABA | umum | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| PERS_BAHAN | E5 | saldo makanan (K-27) |
| K5_ASET_KONTRAK, K17_PIUT_KOMPENSASI | E5 | aset kontrak (K-19a); piutang kompensasi (K-17) |
| UM_JUAL | E5 | − saldo tiket di muka (K-18); uang muka pelanggan lapis umum nol |
| K5_JAMINAN, K5_UTANG_PUNGUT, K17_PROVISI_PEML | E5 | − uang jaminan (K-19); − pungutan (K-19b); − provisi pengembalian (K-17a) |
| ARM_PERS_OPS, ARM_UM_OPS, ARM_PIUTANG_KLAIM | E6 | persediaan bahan bakar dan komponen (K-123); kasbon (K-124); piutang klaim (K-127) |
| ARM_ASET_UNIT, ARM_DOCKING | E6 | nilai buku kapal kelolaan (K-128a); saldo docking (K-128) |
| ASET_TETAP, AKUM, ADP | umum | harga perolehan register, akumulasi penyusutan (kredit), aset dalam penyelesaian (Januari 1,5 M) |
| AKUM_OCI | umum | − akumulasi penghasilan komprehensif lain (K-72; Maret debit 20 juta) |
| akun neraca lain yang berisi | umum | saldo pos itu: KAS, PIUTANG (bruto), CKPN (kredit), UM_BELI (uang muka pemasok), PREPAID, ROU, ASET_PAJAK_TANGGUHAN, UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI (umum), UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL |
| akun yang nol di ketiga bulan | E5 | KLAIM, KAPITALISASI_BUNGA (pengurang beban bunga, kredit; tidak ada bunga yang dikapitalisasi ke hak konsesi), K5_ASET_SEWA_GL, K5_INSENTIF_TANGGUH, K5_PROP_INV, K17_BEBAN_KONSTRUKSI, K17_PDPT_KONSTRUKSI, K17_HAK_KONSESI, K17_BEBAN_AMORT_HAK, K17_PIUT_KONSESI, K17_PDPT_BUNGA_EFEKTIF, K17_BEBAN_BAGI_HASIL, K17_UTANG_PEMBERI, K17_LIAB_KONSESI, K17_BEBAN_AKRESI_LIAB, K17_UTANG_KONTRAKTOR, K17_BEBAN_LAYANAN_BAYAR, K17_ASET_KONTEN, K17_BEBAN_AMORT_KONTEN, K17_BEBAN_TURUN_KONTEN |
| akun yang nol di ketiga bulan | E6 | ARM_PDPT_DASAR, ARM_PDPT_TAMBAHAN, ARM_PDPT_LEWAT, ARM_TANGANI, ARM_SEWA_VENDOR, ARM_INPUT_LAIN, VARIANS |
| akun yang nol di ketiga bulan | umum | KIRIM, KOMISI, LISTING, GA_PEML_KANTOR, GA_REPRESENTASI, GA_SUMBANGAN, GA_LAIN_UMUM, LABA_JUAL_ASET, SELISIH_KURS, DERIVATIF, DERIVATIF_LR, PPH_FINAL, UTANG_PPH_FINAL, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN |

Beban pokok laporan (K-100) tersebar di akun sifat di atas dan akun HPP (makanan saja); tidak ada akun yang memuat jumlahnya.

### O.3 Pos memo yang tidak memengaruhi laporan

Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** permintaan ditolak, okupansi dan biaya per kapasitas-km per tipe, margin per tipe, kebutuhan operator dan jam orang tersedia, muatan efektif per perjalanan, kapasitas perjalanan, unit-hari menganggur, km kosong, langkah antara penyusutan kapal (porsi unit dilepas, harga perolehan pembelian yang ikut dilepas dan yang masih dimiliki, dasar penyusutan; K-128a), bagian variabel beban pokok, beban pokok per perjalanan dan per unit-hari, dan semua cek. Margin per kelas E6 hanya berisi biaya (margin persennya nol) karena armada tidak punya pendapatan; abaikan.

**Memo lapis khusus** (per bulan):
- Perjalanan, penumpang menurut model (= kapasitas-km penumpang terjual ÷ jarak rata-rata per penumpang), dan per perjalanan: pendapatan, beban pokok, bahan bakar, jasa prasarana, awak (upah awak + tunjangan awak), perawatan, kepemilikan armada, dan beban penjualan kanal.
- Penyusutan armada menurut lapis khusus = pool 3 E6 + penyusutan kapal kelolaan + amortisasi docking. Amortisasi docking ada **juga** di perawatan per perjalanan; jangan menjumlahkan keduanya.
- Pecahan uang muka pemasok (K-93) menurut porsi pembelian, deposit sewa, dan dana perawatan. Hanya tampilan.
- Program loyalitas: pendapatan = (poin ditukar + poin kedaluwarsa) × nilai wajar; liabilitas = poin beredar × nilai wajar. Tidak ada di laba rugi, neraca, atau TB.
- Antarpengangkut = (porsi diangkut untuk pengangkut lain − porsi diterima) × pendapatan neto angkutan tipe penumpang. Tidak ada di laba rugi atau neraca.
- Pendapatan, beban, dan saldo lain di lapis khusus hanya menampilkan ulang pos K-10 sampai K-137.

Input memo: L3.OPS79.JARAK_RATA_PENUMPANG, L3.OPS79.PORSI_UM_PEMBELIAN, L3.OPS79.PORSI_DEPOSIT_SEWA, L3.OPS79.PORSI_DEPOSIT_PERAWATAN, L3.OPS79.POIN_DIBERIKAN, L3.OPS79.POIN_DITUKAR, L3.OPS79.POIN_KEDALUWARSA, L3.OPS79.NILAI_WAJAR_POIN, L3.OPS79.PORSI_DITERIMA_DARI_PENGANGKUT, L3.OPS79.PORSI_DIANGKUT_UNTUK_PENGANGKUT.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Input (kosong pada bulan BP): L3.OPS79.POIN_AWAL, L3.OPS79.POIN_SISTEM, L3.OPS79.BAGIAN_NETO_CLEARING, L3.OPS79.PDPT_PENUMPANG_GL, L3.OPS79.BAHAN_BAKAR_PEMASOK, L3.OPS79.PENUMPANG_BOARDING, L3.OPS79.KOMPENSASI_PEMERINTAH, L3.OPS79.LIAB_SEWA_LESSOR, L3.OPS79.UM_TIKET_GL, L3.OPS79.LIAB_POIN_GL, L2.E6.UNIT_REGISTER, L2.E6.PAKAI_GL, L2.E6.ASET_UNIT_GL, L2.E6.HARI_JALAN_AKTUAL.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota).

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1, E5, E6 | `penumpang berjadwal`, `barang kendaraan dan pos`, `layanan publik bersubsidi` | satu daftar dipakai bersama (K-154) |
| tipe `t` | E5 | `kapasitas penumpang`, `kapasitas barang dan kendaraan` (keduanya `L2.E5.BASIS_UPAH=BULANAN`) | K-10, K-20 |
| komponen `q` | E5 | `pendapatan tambahan penumpang`, `biaya administrasi dan penalti refund`, `tiket kedaluwarsa tidak terpakai` | K-15 |
| bahan `m` | E5 | `makanan dan minuman penumpang` | K-24 sampai K-27 |
| energi `j` | E5 | `listrik terminal dan dermaga` | K-28 |
| konsesi `o` | E5 | `kompensasi layanan publik`, `kondisi pengembalian armada`, `kompensasi penumpang` | K-17, K-17a, K-17b; nama wajib persis |
| pool `g` | E5 | `SDM tidak langsung`, `staf operasi`, `penyusutan aset operasi`, `listrik terminal`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan terminal`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi operasi` | **wajib sepuluh, berurutan** seperti tabel K-29 |
| kelas `v` | E6 | `armada penumpang`, `armada barang dan kendaraan` | K-112 sampai K-137 |
| input armada `m` | E6 | `bahan bakar` (BBM), `komponen perawatan` (PERAWATAN); kelompoknya diisi lewat L3.OPS79.KELOMPOK_INPUT_ARMADA | K-121 sampai K-123; nama wajib persis |
| pool `g` | E6 | `sdm tidak langsung`, `staf armada`, `penyusutan armada`, `asuransi armada`, `izin dan kelaikan`, `hangar galangan dan bengkel`, `sistem operasi`, `utilitas pool`, `rumah tangga pool` | **wajib sembilan, berurutan** seperti tabel K-129 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `dermaga dan terminal`, `peralatan terminal dan tiket`, `gangway dan peralatan sandar baru` (ketiganya `PABRIK`), `kendaraan operasional` (`JUAL`), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `kapal roro sewa` (`L1.12.TUJUAN_SEWA=PABRIK`) | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL, L2.E5.KONSESI, L2.E6.ARMADA, L2.E6.KANAL, L2.E6.BAHAN_OPS, L2.E6.POOL, L3.OPS79.UNIT_TIPE, L3.OPS79.KANAL_E5, L3.OPS79.KANAL_E6, L3.OPS79.LAYANAN, L3.OPS79.BAHAN_E5, L3.OPS79.ARMADA, L3.OPS79.BAHAN_E6, L3.OPS79.KONSESI (semuanya lewat `anggota.csv`).

Isian teks lain: status `BP`; tanggal perolehan, bulan siap, dan bulan mulai sewa (`YYYY-MM`).

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol); semuanya tidak nol di masukan ini: jumlah permintaan per tipe dan jumlah kapasitas (K-21), jam sampai pengembalian (K-17a), stok lalu + jumlah dibeli tiap bahan dan input (K-27, K-123), jumlah basis tiap pool kedua engine, 1 − porsi km kosong (K-120), perjalanan per unit per hari siap dan jumlah unit-hari siap (K-119, K-129a), unit kelolaan bulan lalu (porsi unit dilepas dan nilai buku per unit, K-128a), jumlah perjalanan (O.1). Pendapatan per perjalanan E6 nol (K-110), jadi margin persennya (memo) nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan); semuanya tidak nol di masukan ini: jumlah jam orang kedua tipe (K-33), jumlah awak kedua kelas (K-133), utilisasi normal kedua engine (K-31, K-131), masa tiket di muka bagi kanal yang menerima tiket di muka (K-18), sisa umur docking dan kapal kelolaan bila diisi nol (K-128, K-128a), interval docking dan umur kapal baru bila ada pengeluaran, umur aset, masa sewa, masa manfaat biaya dibayar di muka, dan hari kalender (bulan itu, dan bulan lalu untuk piutang klaim K-127).
