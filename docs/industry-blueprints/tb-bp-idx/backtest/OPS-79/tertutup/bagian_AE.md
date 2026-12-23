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

