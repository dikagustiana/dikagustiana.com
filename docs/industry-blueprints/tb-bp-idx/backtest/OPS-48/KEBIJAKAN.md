# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-48 (hotel: kamar per malam dan ruang pertemuan per sesi, dengan restoran, banquet, serta minibar dan laundry)

Paket: lapis 1 umum, engine E5 (penjualan kapasitas per satuan waktu: unit tersedia, okupansi, tarif, layanan tambahan), lapis khusus OPS-48 (kamar out of order, uang muka dan deposit jaminan dari porsi tagihan, no-show, pajak daerah dan service charge, jam orang dari jumlah kamar per attendant). Satu engine, tanpa eliminasi antar-engine.
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N adalah kebijakan lapis umum; yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, jadi jangan menyalin hitungan paket lain untuk nomor itu tanpa membaca ulang. Bagian B sampai E khusus engine E5 dan lapis khusus OPS-48. Urutan hitung yang aman: C (kapasitas dan volume), B (pendapatan, uang muka, deposit, pungutan), D (bahan dan energi), H (SDM; butuh jam orang dari C), I dan J (aset, sewa), E (pool dan beban pokok), lalu F, G, dan K sampai N.

Istilah tetap di dokumen ini:
- **tipe** = sumber daya yang dijual: `kamar hotel`, `ruang pertemuan`;
- **satuan waktu** = malam untuk kamar, sesi untuk ruang pertemuan;
- **kanal** = `kanal langsung`, `kanal OTA`, `kanal korporat`;
- **lini layanan** = `restoran` (cover), `banquet` (pax), `minibar dan laundry` (transaksi);
- **pungutan** = pajak daerah atas jasa hotel ditambah service charge;
- **deposit jaminan** = uang jaminan pelanggan; **uang muka** = pembayaran diterima di muka. Keduanya pos yang berbeda.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan jual kapasitas adalah malam dan sesi; satuan layanan adalah cover, pax, dan transaksi; bahan dalam satuan masing-masing; energi dalam kWh, m³, dan kg. Tidak ada pembulatan di langkah antara: kamar, malam terjual, cover, dan orang boleh pecahan. Hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Semua tarif jual adalah harga **tanpa pungutan** dan tanpa PPN; harga bahan dan energi dibaca apa adanya.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, aset kontrak, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03† Nilai bulan berikut di bulan terakhir.** Target stok bahan (K-26) memakai pemakaian bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Pengecualian: batas upah BPJS yang kosong berarti tanpa batas (K-55), dan sisa masa saldo pembuka biaya dibayar di muka yang kosong berarti sama dengan masa manfaat (K-65). Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral). Isian berperiode menimpa isian `*` untuk bulan itu saja.

**K-05† Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (di masukan: 6, 5, 5). Di engine ini hari kerja hanya dipakai pembanding kebutuhan operator (K-23a); kapasitas memakai hari jual (K-20) dan semua saldo berbasis hari memakai hari kalender.
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians beban pokok dan semua pembanding aktual tidak menambah angka apa pun pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya (inflasi 0,4%, 0,3%, 0,5%; kenaikan upah 4% di Februari). Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi indeks upah 1 di Januari, dan 1,04 di Februari dan Maret. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead operasi tunai (pool 4 sampai 10) dan ketiga tarif pool (K-29, K-29a), dan energi langsung listrik, air, dan gas (K-28).
- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam harian (K-52).
- Tidak diindeks (nilai nominal bulan itu): tarif kamar dan ruang, tarif ketiga layanan, harga ketiga bahan, beban penjualan khusus, listing, biaya bersama, sewa, angsuran, dan pos lain yang diisi per bulan.

Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong (di masukan ini kosong). Bila diisi, faktor (1 + persen skenario) dikalikan ke: permintaan malam dan sesi (SKEN_VOL); tarif kamar, tarif ruang, dan tarif layanan (SKEN_HARGA); harga bahan (SKEN_BAHAN); energi langsung dan pool listrik fasilitas, bagian dasar dan bagian bertarif (SKEN_ENERGI); dasar upah bulanan dan tarif jam harian (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD (kosong) dikonversi dengan kurs bulan itu. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada masukan ini seluruhnya kosong.
Input: L1.1.KURS, L2.E5.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Penjualan, pendapatan, uang muka, deposit, dan pungutan

**K-10 Pendapatan kotor kamar dan ruang.** Per tipe × kanal = malam atau sesi **terjual** (K-21; sama dengan yang ditagih, K-22) × tarif per malam atau sesi × (1 + skenario harga). Pendapatan diakui pada bulan kamar atau ruang dipakai, bukan saat kas diterima. Tarif tidak diindeks. Ruang pertemuan tidak dijual lewat OTA (permintaan dan tarifnya kosong), jadi selnya nol.
Input: L3.OPS48.TARIF_BAR (mengisi L2.E5.TARIF; jangan mengisi L2.E5.TARIF).

**K-11 Potongan.** Potongan = pendapatan kotor kamar atau ruang × persen tarif posting di bawah rate sheet, per tipe × kanal. Mengurangi pendapatan. Layanan (K-15) tidak kena potongan.
Input: L3.OPS48.DISKON_POSTING (mengisi L2.E5.DISKON_PCT; jangan mengisi L2.E5.DISKON_PCT).

**K-12 Klaim pelanggan.** Klaim = (pendapatan kotor − potongan) × persen klaim. Persennya kosong di masukan ini, jadi klaim nol.
Input: L2.E5.KLAIM_PCT (kosong).

**K-13 Beban penjualan khusus.** Nominal per kanal per bulan, tidak diindeks (di masukan hanya kanal korporat: 8, 8, 10 juta). Disajikan di beban penjualan (K-44), kena dasar PPN masukan (K-81), dan masuk utang lain-lain (K-92). Komisi OTA **tidak** lewat pos ini (lihat K-41).
Input: L2.E5.BEBAN_JUAL_LAIN.

**K-14 Pendapatan neto kapasitas.** Per tipe × kanal = pendapatan kotor − potongan − klaim.

**K-15 Layanan.** Pendapatan layanan per lini × kanal = volume layanan (K-23) × tarif layanan lini itu untuk kanal itu × (1 + skenario harga). Restoran memakai average check per cover, banquet harga per pax, minibar dan laundry tarif rata-rata per transaksi. Tidak ada potongan, klaim, dan indeks. Tarif banquet untuk OTA kosong; volumenya juga nol.
Input: L3.OPS48.AVERAGE_CHECK, L3.OPS48.HARGA_PER_PAX, L3.OPS48.TARIF_MINIBAR (per kanal; ketiganya mengisi L2.E5.TARIF_LAYANAN; jangan mengisi L2.E5.TARIF_LAYANAN).

**K-16 Pendapatan neto per kanal dan pendapatan total.** Pendapatan neto kanal = jumlah pendapatan neto kapasitas kedua tipe (K-14) + jumlah pendapatan layanan ketiga lini (K-15) − amortisasi insentif kontrak (nol, K-17). Pungutan (K-19b), komisi (K-41), dan tagihan no-show (K-19) **tidak** ada di angka ini. Angka inilah dasar komisi. Dasar tagihan untuk piutang (K-90) berangkat dari angka ini dan dikurangi uang muka yang diperhitungkan (K-18).
Pendapatan bersih di laporan = jumlah pendapatan neto ketiga kanal. Tidak ada penjualan produk sampingan dan tidak ada pelanggan internal.
Input: L2.E5.PORSI_INTERNAL (kosong).

**K-17 Blok yang tidak dipakai bisnis ini.** Semuanya netral (input kosong, tidak menghasilkan angka): pendapatan sewa garis lurus di atas tagihan; insentif kontrak yang ditangguhkan; properti investasi yang dikelola engine; seluruh blok konsesi (konstruksi, hak dan piutang konsesi, bagi hasil, liabilitas konsesi, provisi pemeliharaan besar, kompensasi, denda pelayanan, biaya layanan pembayaran); dan seluruh blok konten tayang. Dimensi perjanjian konsesi dan judul konten tidak diberi anggota.

Dua aturan blok konsesi berikut juga tidak hidup di paket ini, karena biaya konstruksi, saldo hak konsesi, dan tarif kapitalisasinya kosong:
- saldo utang kontraktor pembangunan konsesi = tagihan bulan itu (biaya konstruksi + PPN masukannya) × hari bayar kontraktor ÷ hari kalender, tetapi paling banyak saldo bulan lalu + tagihan bulan itu;
- bunga pinjaman yang dikapitalisasi ke hak konsesi mengurangi beban keuangan dan dicatat di akun pengurang tersendiri, `KAPITALISASI_BUNGA` (bagian O.2).

Input (semuanya kosong): L2.E5.TARIF_SELISIH, L2.E5.INSENTIF_BAYAR, L2.E5.MASA_INSENTIF, L2.E5.CAPEX_PROPERTI, L2.E5.KONSESI, L2.E5.MODE_KONSESI, L2.E5.PORSI_DIJAMIN, L2.E5.BIAYA_KONSTRUKSI, L2.E5.MARGIN_KONSTRUKSI, L2.E5.PORSI_KANAL_KONSTR, L2.E5.HARI_BAYAR_KONTRAKTOR, L2.E5.TARIF_KAPITAL, L2.E5.KEWAJIBAN_KONSESI, L2.E5.PORSI_LALIN, L2.E5.SISA_LALIN, L2.E5.SISA_BULAN, L2.E5.PORSI_GARIS_LURUS, L2.E5.TARIF_EFEKTIF, L2.E5.TERIMA_KETERSEDIAAN, L2.E5.PCT_BAGI, L2.E5.TARIF_AKRESI_LIAB, L2.E5.BAYAR_KONSESI, L2.E5.ESTIMASI_PEML, L2.E5.SIKLUS_BULAN, L2.E5.DISKONTO_PROVISI, L2.E5.PAKAI_PROVISI, L2.E5.KLAIM_KOMPENSASI, L2.E5.PORSI_KANAL_KOMP, L2.E5.TERIMA_KOMPENSASI, L2.E5.HARI_PELANGGARAN, L2.E5.DENDA_HARI, L2.E5.PCT_BIAYA_BAYAR, L2.E5.JUDUL, L2.E5.KAP_KONTEN, L2.E5.TAYANG, L2.E5.SISA_TAYANG, L2.E5.NILAI_PULIH.

**K-18 Uang muka tamu (pembayaran diterima di muka).**
- Uang muka diterima bulan itu per kanal = porsi tagihan dibayar di muka × jumlah pendapatan kotor kamar **dan** ruang pertemuan kanal itu bulan itu (K-10, sebelum potongan, tanpa layanan). Porsinya 15% untuk kanal langsung, 10% untuk korporat, kosong untuk OTA. Dasarnya penjualan **bulan itu sendiri**, bukan bulan menginap yang akan datang.
- Uang muka menambah kas dan liabilitas "pendapatan diterima di muka". Ia **tidak menambah pendapatan**.
- Setiap penerimaan dibagi rata selama masa (bulan) kanal itu, **mulai bulan penerimaan itu sendiri**: penerimaan bulan j bermasa n ikut dihitung sebesar penerimaan ÷ n pada bulan j sampai j+n−1. Jumlah bagian semua penerimaan sejak Januari 2027 yang masanya masih berjalan disebut **uang muka yang diperhitungkan** bulan itu. Kanal langsung bermasa 2: Januari ½ penerimaan Januari; Februari ½ Januari + ½ Februari; Maret ½ Februari + ½ Maret. Korporat bermasa 3: Maret memuat ⅓ dari ketiga penerimaan.
- Saldo = saldo bulan lalu + diterima − diperhitungkan. **Saldo pembuka tidak pernah ikut diperhitungkan**; ia tetap menempel di saldo (70 juta kanal langsung, 110 juta korporat).
- Yang diperhitungkan mengurangi dasar tagihan kanal (K-90) karena bagian itu sudah dibayar. Saldonya masuk liabilitas modal kerja (K-96).

Input: L3.OPS48.PORSI_MUKA (hasilnya mengisi L2.E5.TERIMA_MUKA), L3.OPS48.MASA_UANG_MUKA (mengisi L2.E5.MASA_MUKA). Jangan mengisi L2.E5.TERIMA_MUKA dan L2.E5.MASA_MUKA.
Saldo awal: L2.E5.SALDO_MUKA per kanal.

**K-19 Deposit jaminan dan no-show.** Semua dasarnya pendapatan kotor **kamar** kanal itu bulan itu (K-10; tanpa ruang pertemuan, tanpa layanan, sebelum potongan).
- Deposit diterima = porsi jaminan × pendapatan kotor kamar.
- No-show ditagih = porsi malam no-show × porsi no-show yang ditagih × pendapatan kotor kamar. Jumlah ini **dipotong** dari deposit dan diakui sebagai pendapatan lain-lain (K-100), bukan pendapatan bersih, tanpa pungutan dan tanpa PPN.
- Deposit dikembalikan atau diterapkan ke folio = deposit diterima − no-show ditagih.
- Saldo deposit = saldo bulan lalu + diterima − dikembalikan − dipotong. Karena yang dikembalikan adalah sisa penerimaan bulan yang sama, saldo ini **tidak pernah berubah** dari saldo pembuka (40, 20, 30 juta).

Malam no-show tidak mengurangi malam terjual: pendapatan kamarnya tetap penuh di K-10, dan tagihan no-show ditambahkan di pendapatan lain-lain. Pengaruh kas neto bulan itu = no-show ditagih.
Input: L3.OPS48.PORSI_JAMINAN, L3.OPS48.NOSHOW_PCT, L3.OPS48.NOSHOW_TAGIH_PCT (hasilnya mengisi L2.E5.DEPOSIT_TERIMA, L2.E5.DEPOSIT_KEMBALI, dan L2.E5.DEPOSIT_POTONG; jangan mengisi ketiganya).
Saldo awal: L2.E5.SALDO_DEPOSIT per kanal.

**K-19a Aset kontrak (pendapatan masih harus ditagih).** Saldo per kanal = pendapatan neto **kapasitas** kanal itu bulan itu (jumlah kedua tipe, K-14; **tanpa** layanan) × hari layanan belum bernota (OTA 2, korporat 3, langsung kosong) ÷ hari kalender. Dihitung ulang setiap bulan, tanpa pungutan, dan **tidak mengurangi** piutang usaha (K-90). Masuk aset modal kerja (K-95).
Input: L2.E5.HARI_BELUM_TAGIH.
Saldo awal: L2.E5.ASET_KONTRAK per kanal.

**K-19b Pungutan: pajak daerah dan service charge.**
- Persen pungutan = tarif pajak daerah + tarif service charge = 10% + 5% = 15%, dijumlah lurus (pajak tidak dihitung lagi atas service charge), sama untuk ketiga kanal.
- Pungutan bulan itu per kanal = persen pungutan × (pendapatan kotor − potongan) kamar dan ruang pertemuan kanal itu. Restoran, banquet, serta minibar dan laundry **tidak** dikenai.
- Pungutan ditagih di atas harga: bukan pendapatan dan bukan beban. Ia dianggap diterima tunai bulan itu dan **tidak** masuk piutang (K-90).
- Disetor seluruhnya bulan berikutnya: setoran bulan itu = saldo bulan lalu. Jadi saldo utang pungutan akhir bulan selalu sama dengan pungutan bulan itu, dan saldo pembuka 390 juta disetor di Januari.
- Saldonya masuk liabilitas modal kerja (K-96).

Input: L3.OPS48.TARIF_PB1, L3.OPS48.TARIF_SC (jumlahnya mengisi L2.E5.PUNGUT_PCT; jangan mengisi L2.E5.PUNGUT_PCT).
Saldo awal: L2.E5.SALDO_PUNGUT per kanal.

---

## C. Kapasitas, permintaan, dan volume

**K-20 Kapasitas per tipe.**
1. Kamar tidak tersedia (rata-rata per hari) = hari out of order bulan itu, dalam **unit-hari**, ÷ hari kalender. Contoh Januari: 62 unit-hari ÷ 31 = 2 kamar.
2. Unit tersedia = unit terpasang − unit tidak tersedia.
3. Hari jual = hari kalender − hari tutup tipe itu (ruang pertemuan 3 hari di Februari).
4. Kapasitas (malam atau sesi) = unit tersedia × hari jual × putaran per hari (kamar 1, ruang 2 sesi).
5. Luas tersedia = unit tersedia × luas per unit.

Hasilnya: kamar 3.658, 3.248, 3.689 malam; ruang 248, 200, 248 sesi.
Input: L3.OPS48.KAMAR_FISIK (mengisi L2.E5.UNIT_FISIK), L3.OPS48.HARI_OOO (hasilnya mengisi L2.E5.UNIT_TUTUP), L3.OPS48.PUTARAN_JUAL (mengisi L2.E5.PUTARAN), L2.E5.HARI_TUTUP, L2.E5.LUAS_UNIT. Jangan mengisi L2.E5.UNIT_FISIK, L2.E5.UNIT_TUTUP, dan L2.E5.PUTARAN.

**K-21 Permintaan, terjual, ditolak, okupansi.** Permintaan per tipe × kanal = input malam atau sesi diminta × (1 + skenario volume).
- Bila jumlah permintaan ketiga kanal untuk suatu tipe tidak melebihi kapasitas tipe itu, terjual = permintaan.
- Bila melebihi, permintaan dipenuhi **pro rata**: terjual per kanal = permintaan kanal × kapasitas tipe ÷ jumlah permintaan tipe. Tidak dibulatkan. Di masukan ini terjadi pada kamar di Maret (3.900 diminta, 3.689 terjual, 211 ditolak).
- Ditolak = permintaan − terjual.
- Okupansi tipe = jumlah terjual tipe ÷ kapasitas tipe.
- Okupansi total = jumlah terjual kedua tipe ÷ jumlah kapasitas kedua tipe. Malam dan sesi **dijumlah lurus**.

Input: L3.OPS48.MALAM_DIMINTA (mengisi L2.E5.PERMINTAAN; jangan mengisi L2.E5.PERMINTAAN).

**K-22 Satuan waktu ditagih.** Ditagih = yang lebih besar antara terjual dan minimum tagihan. Minimum kosong, jadi ditagih selalu sama dengan terjual.
Input: L2.E5.MIN_TAGIH (kosong).

**K-22a Shift tambahan.** Engine ini tidak punya blok shift cadangan. Tidak ada biaya berjenjang karena shift. Jam kerja per shift di K-23a hanya dipakai menurunkan jam orang per kamar.

**K-23 Volume layanan.** Per lini × kanal, dari satuan waktu **terjual** kanal itu:
- restoran = malam kamar terjual × cover per kamar terjual (0,8);
- banquet = sesi ruang pertemuan terjual × pax per sesi (25);
- minibar dan laundry = malam kamar terjual × transaksi per kamar terjual (0,3).

Volume lini = jumlah ketiga kanal.
Input: L3.OPS48.COVER_PER_KAMAR, L3.OPS48.PAX_PER_SESI, L3.OPS48.MINIBAR_PER_KAMAR (mengisi L2.E5.INTENSITAS; jangan mengisi L2.E5.INTENSITAS).

**K-23a Jam orang dan jam alat.**
- Jam orang per malam atau sesi = jam kerja per shift ÷ unit per attendant per shift: kamar 8 ÷ 14, ruang 8 ÷ 4 = 2 jam. Bila unit per attendant kosong, hasilnya nol.
- Jam orang tipe = jumlah terjual tipe × jam orang per satuan waktu.
- Jam alat tipe = jumlah terjual tipe × jam alat per satuan waktu (kamar 10, ruang 6).

Kebutuhan operator (jam orang kedua tipe ÷ (jam kerja per orang per hari × hari kerja)) dan jam orang tersedia hanya pembanding; tidak memengaruhi laporan. Jumlah pekerja harian juga tidak menggerakkan biaya.
Input: L3.OPS48.JAM_SHIFT, L3.OPS48.KAMAR_PER_ATTENDANT (hasilnya mengisi L2.E5.JAM_ORANG_UNIT; jangan mengisi L2.E5.JAM_ORANG_UNIT), L2.E5.JAM_ALAT_UNIT, L2.E5.JAM_ORANG_HARI, L2.E5.HC_HARIAN.

---

## D. Bahan dan energi

**K-24 Pemakaian bahan.** Per bahan, dalam satuan:
- amenities dan linen = malam kamar terjual × pemakaian per kamar (1);
- suku cadang perbaikan = malam kamar terjual × pemakaian per kamar (0,02);
- bahan makanan dan minuman = cover restoran × resep per cover (0,5) + pax banquet × resep per pax (0,6).

Ruang pertemuan serta minibar dan laundry tidak memakai bahan (resepnya kosong).
Input: L3.OPS48.AMENITI_KAMAR, L3.OPS48.SUKU_CADANG_KAMAR (mengisi L2.E5.RESEP_UNIT), L3.OPS48.RESEP_COVER, L3.OPS48.RESEP_PAX (mengisi L2.E5.RESEP_LAYANAN). Sel lain L2.E5.RESEP_UNIT dan L2.E5.RESEP_LAYANAN kosong.

**K-26 Pembelian bahan.** Per bahan:
- Target stok akhir = pemakaian bulan berikut (K-03) × hari stok bahan ÷ hari kalender **bulan itu**.
- Pembelian (satuan) = pemakaian bulan itu + target stok akhir − stok bulan lalu, minimal nol.
- Stok akhir = stok bulan lalu + pembelian − pemakaian.
- Pembelian (Rp) = pembelian satuan × harga bahan bulan itu.

Harga bahan = (harga rupiah + harga USD × kurs) × (1 + skenario bahan). Tidak diindeks inflasi. Harga amenities berubah di Maret, harga bahan makanan dan minuman di Februari.
Input: L2.E5.DIO_BAHAN, L3.OPS48.HARGA_AMENITI, L3.OPS48.HARGA_BAHAN_FNB, L3.OPS48.HARGA_SUKU_CADANG (ketiganya mengisi L2.E5.HARGA_LOKAL; jangan mengisi L2.E5.HARGA_LOKAL), L2.E5.HARGA_USD (kosong).
Saldo awal: L2.E5.STOK_UNIT per bahan.

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp bulan lalu + pembelian Rp) ÷ (stok bulan lalu + pembelian satuan). Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo bulan lalu + pembelian Rp − pemakaian Rp. Amenities dan suku cadang menjadi biaya bahan tipe kamar; bahan makanan dan minuman menjadi biaya bahan restoran dan banquet menurut pemakaian masing-masing.
Saldo awal: L2.E5.SALDO_BAHAN per bahan.

**K-28 Energi langsung.** Dibebankan langsung, tidak lewat pool dan tidak lewat persediaan:
- kamar = malam kamar terjual × (listrik per kamar × harga listrik + air per kamar × harga air + gas per kamar × harga gas) × indeks inflasi × (1 + skenario energi);
- restoran dan banquet = cover atau pax × gas per cover (0,15) atau per pax (0,1) × harga gas × indeks inflasi × (1 + skenario energi).

Ruang pertemuan serta minibar dan laundry tidak punya energi langsung. Biaya ini dibayar dengan faktur: masuk dasar akrual (K-66), dasar pembelian non-bahan (K-81), dan utang lain-lain (K-92).
Input: L3.OPS48.LISTRIK_KAMAR, L3.OPS48.AIR_KAMAR, L3.OPS48.GAS_KAMAR (mengisi L2.E5.ENERGI_UNIT untuk kamar), L3.OPS48.HARGA_LISTRIK, L3.OPS48.HARGA_AIR, L3.OPS48.HARGA_GAS (mengisi L2.E5.HARGA_ENERGI), L2.E5.ENERGI_UNIT_Q (diisi langsung). Jangan mengisi L2.E5.HARGA_ENERGI; sel L2.E5.ENERGI_UNIT ruang pertemuan kosong.

---

## E. Upah langsung, overhead operasi, dan beban pokok

**K-29 Pool overhead operasi.** Sepuluh pool, dengan sifat dan basis alokasi:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | SEMI | jam orang |
| 2 | Staf operasi | Biaya SDM kelompok STAF_PABRIK | TETAP | jam orang |
| 3 | Penyusutan aset operasi | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK | TETAP | jam alat |
| 4 | Listrik fasilitas | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam alat |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | malam dan sesi terjual |
| 6 | Pemeliharaan peralatan | Bagian dasar: dasar × indeks inflasi | SEMI | jam alat |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas tersedia |
| 8 | Kebersihan dan keamanan | Dasar × indeks inflasi | TETAP | luas tersedia |
| 9 | Keselamatan dan mutu | Dasar × indeks inflasi | TETAP | malam dan sesi terjual |
| 10 | Asuransi operasi | Dasar × indeks inflasi | TETAP | jam alat |

Porsi biaya bersama engine = 1 karena paket hanya berisi satu engine. Porsi ini dikalikan ke pool 1, 2, 3, dan ke upah langsung (K-33). Listrik, air, dan gas per kamar dan per cover (K-28) **tidak** masuk pool 4 dan 5.
Input: L2.E5.POOL_LISTRIK_DASAR, L2.E5.POOL_AIR_DASAR, L2.E5.POOL_PEML_ALAT_DASAR, L2.E5.POOL_PEML_BANG_DASAR, L2.E5.POOL_KEBERSIHAN_DASAR, L2.E5.POOL_MUTU_DASAR, L2.E5.POOL_ASURANSI_DASAR, L2.E5.PORSI_BERSAMA.

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per satuan basis alokasinya, pada harga awal. Basisnya **berbeda antarpool**:
- pool 4 (listrik fasilitas): 1.500 × jumlah jam alat kedua tipe (K-23a) × indeks inflasi × (1 + skenario energi);
- pool 5 (air dan utilitas): 1.000 × jumlah malam dan sesi terjual kedua tipe (K-21) × indeks inflasi;
- pool 6 (pemeliharaan peralatan): 400 × jumlah jam alat kedua tipe × indeks inflasi.

Perlakuannya:
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk dasar akrual (K-66), dasar pembelian non-bahan (K-81), dan utang lain-lain (K-92).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke tipe menurut porsi basis pool asalnya: pool 4 dan 6 menurut jam alat tipe, pool 5 menurut malam dan sesi terjual tipe. Tanpa faktor serap. Ia menambah overhead per tipe (K-32 langkah 5).

Input: L2.E5.POOL_LISTRIK_TARIF, L2.E5.POOL_AIR_TARIF, L2.E5.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu (pool 1: 20%, pool 4: 50%, pool 5: 40%, pool 6: 30%). Sisanya bagian tetap. Pool lain tidak punya porsi variabel, jadi seluruhnya tetap.
Input: L2.E5.POOL_VAR_PCT.

**K-31 Okupansi normal dan beban kapasitas menganggur.** Faktor serap = okupansi total (K-21) ÷ okupansi normal (0,7), paling besar 1. Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Jumlah bagian tetap yang tidak terserap langsung menjadi "beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak dibebankan ke tipe. Di masukan ini faktor serap 1 di Januari dan Maret (menganggur nol) dan di bawah 1 di Februari. Bila suatu pool tidak punya basis sama sekali, bagian variabel dan bagian terserapnya juga masuk beban ini; tidak terjadi di masukan ini.
Input: L2.E5.OKUPANSI_NORMAL.

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke tipe menurut porsi basis tipe itu terhadap jumlah basis kedua tipe: jam orang atau jam alat (K-23a), malam dan sesi terjual (K-21), atau luas tersedia (K-20).
5. Tambahkan bagian mengikuti kegiatan per tipe (K-29a). Hasilnya overhead per tipe.

Tidak ada alokasi bertahap antarpool. Restoran, banquet, serta minibar dan laundry tidak menerima alokasi pool.

**K-33 Upah langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian, THR, bonus, BPJS) × porsi biaya bersama dialokasikan ke tipe menurut porsi jam orang tipe terhadap jumlah jam orang kedua tipe. Tidak terkena faktor serap. Lini layanan tidak menerima upah langsung.

**K-34 Beban pokok per tipe dan per layanan.**
- Per tipe = biaya bahan tipe (K-27; amenities dan suku cadang, hanya kamar) + upah langsung tipe (K-33) + energi langsung tipe (K-28; hanya kamar) + overhead tipe (K-32).
- Per lini layanan = biaya bahan makanan dan minuman (K-27) + gas (K-28). Minibar dan laundry nol.

Seluruh biaya operasi bulan itu menjadi beban pokok bulan itu. Persediaan hanya ketiga bahan.

**K-36 Varians biaya operasi.** Pada bulan BP varians nol.
Input: L2.E5.BIAYA_OPS_GL, L2.E5.PAKAI_GL, L2.E5.PDPT_GL (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok kedua tipe + jumlah beban pokok ketiga lini layanan + beban kapasitas menganggur (K-31) + varians (nol) + pos blok yang tidak dipakai (nol, K-17). Komisi OTA **tidak** termasuk; ia ada di beban penjualan.

**K-38 Biaya operasi tunai engine.** Istilah ini dipakai di K-66, K-81, dan K-92. Isinya: pool 4 sampai 10, **termasuk** bagian mengikuti kegiatan pool 4–6 (K-29a), + energi langsung kamar, restoran, dan banquet (K-28). **Tidak** termasuk pool 1 sampai 3 (SDM dan penyusutan), upah langsung, dan pembelian bahan.

---

## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Malam dan sesi terjual per kanal (semua tipe) × ongkos kirim per unit. Di OPS-48 ongkosnya kosong, jadi pos ini **nol**.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Pendapatan neto kanal (K-16) × persen komisi kanal itu (di masukan hanya `kanal OTA`, 15%). Dasarnya **seluruh** pendapatan neto kanal: kamar **dan** layanan (restoran, minibar dan laundry) tamu OTA, sesudah potongan, tanpa pungutan, dan tanpa dikurangi uang muka. Dibayar tunai bulan itu, tanpa PPN masukan, tanpa utang, dan tanpa akrual. Disajikan di beban penjualan.
Input: L1.8.KOMISI_PCT.

**K-42† Promosi.** Dasar promosi × indeks inflasi (dasar 40 juta per bulan). Masuk dasar PPN masukan (K-81) dan utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan, tidak diindeks (di masukan hanya `kanal OTA`, 15 juta di Februari). Masuk dasar PPN masukan (K-81) dan utang lain-lain, tidak masuk akrual.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman lapis umum (nol) + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (di masukan hanya kendaraan operasional, Januari dan Februari) + beban kerugian piutang (K-90; boleh negatif) + beban penjualan khusus engine (K-13).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-operasi, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini satu departemen (`keuangan dan umum`) dan tujuh pos diisi: listrik dan air 6 juta, jasa profesional 30 juta, ATK 4 juta, TI 15 juta, telepon dan internet 5 juta, perjalanan 5 juta, perizinan 6 juta (jumlah dasar 71 juta). Semuanya masuk dasar PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM (peralatan kantor).
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (60 juta × 25% = 15 juta per bulan). Tidak diindeks, dibayar tunai di bulan yang sama, tidak kena PPN, dan tidak masuk akrual maupun utang.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (housekeeping), TIDAK_LANGSUNG, STAF_PABRIK (staf operasi hotel), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus; jumlah khusus kosong di OPS-48, jadi 18, 20, 6, 5, dan 8 orang tetap sepanjang horizon. Pekerja harian tidak dihitung per orang; biayanya mengikuti K-52. Jumlah orang **tidak** mengikuti kebutuhan operator (K-23a).
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (LANGSUNG 10%, TIDAK_LANGSUNG 5%, kelompok lain kosong).
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian.** Hanya untuk kelompok LANGSUNG, **di atas** gaji bulanannya. Upah harian = jam orang tipe yang berbasis upah JAM (K-23a; di masukan hanya `kamar hotel`) × tarif jam harian (25.000) × indeks upah × (1 + skenario upah). Ruang pertemuan berbasis BULANAN, jadi jam orangnya tidak menimbulkan upah harian. Tidak ada tipe berbasis BORONG dan tidak ada tarif borongan layanan. Engine ini tidak punya biaya shift tambahan (K-22a), jadi angka ini sudah angka akhir yang masuk ke biaya SDM. Contoh Januari: 2.850 × 8 ÷ 14 × 25.000 = 40.714.286.
Input: L2.E5.BASIS_UPAH (juga atribut di `anggota.csv`), L1.9.TARIF_JAM_HARIAN, L2.E5.TARIF_BORONG, L2.E5.TARIF_BORONG_Q (keduanya kosong).

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok (dasar upah tanpa lembur). Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54† Bonus.** Sama dengan THR, memakai faktor bonus (2 untuk UMUM, 1 untuk kelompok lain) dan bulan bonus (di masukan: 12). Bulan bonus berada di luar horizon, jadi bonus hanya diakru dan utangnya bertambah setiap bulan tanpa pembayaran.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (JHT, JKK, JKM). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur dan upah harian. Di masukan ini batas Kesehatan (12 juta) mengikat untuk kelompok UMUM, dan batas JP (10 juta) mengikat untuk STAF_PABRIK dan UMUM.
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

**K-60† Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil apa adanya dari register aset (saldo per 31 Des 2026), sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini renovasi kamar (tujuan PABRIK, umur 96 bulan, tanpa nilai sisa) dibelanjakan Januari (900 juta) dan Februari (600 juta) dan siap pakai Maret: 1,5 miliar tetap di AdP sampai akhir Februari.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis, dihitung dari bulan perolehan. Aset dalam penyelesaian tidak disusutkan. Nilai sisa yang kosong berarti nol. Penyusutan per tujuan:
- PABRIK (bangunan hotel, mesin dan instalasi gedung, renovasi kamar mulai Maret) ke pool 3 (K-29), lalu ke beban pokok lewat overhead per tipe atau beban kapasitas menganggur;
- JUAL (kendaraan operasional) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan operasional dilepas Maret dengan hasil 230 juta; nilai bukunya akhir Februari 232,5 juta, jadi **rugi** 2,5 juta.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini kendaraan antar jemput sewa (tujuan **PABRIK**) mulai Februari, 18 juta per bulan untuk 24 bulan, diskonto 12% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai untuk seluruh 24 bulan.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka (pembayaran pertama tidak didiskonto). Aset hak guna awal sama besar (di masukan ini 386.204.780).
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa. Karena bertujuan PABRIK, penyusutannya masuk pool 3 (K-29).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak, dan berhenti saat saldo pembuka habis. Di masukan ini sisa masa kosong, jadi saldo pembuka 30 juta dibagi 12 bulan = 2,5 juta per bulan; pembayaran Januari 180 juta bermasa 12 bulan menambah 15 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL (kosong).

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, 14 pos K-45 + **biaya operasi tunai engine**, K-38) bulan itu × hari akrual (6) ÷ hari kalender. Akrual tanpa PPN.
Tidak masuk dasar akrual: pembelian bahan, komisi, promosi, listing, beban penjualan khusus engine, biaya bersama, dan semua biaya SDM. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas, nol). Bila kas itu di bawah kas minimum (1,5 miliar), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon 3 miliar − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Kas akhir = kas sebelum revolver + penarikan − pelunasan. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu; saldo pembuka 500 juta). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Pada masukan ini revolver lunas di Januari, tidak bergerak di Februari, dan **ditarik lagi** di Maret (sekitar 1,02 miliar, karena dividen), sehingga kas akhir Maret tepat 1,5 miliar. Penarikan Maret belum berbunga di Maret.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL (kosong), L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Dasar per kanal = (pendapatan neto kanal (K-16) − uang muka yang diperhitungkan bulan itu + uang muka diterima bulan itu (K-18)) × porsi kena PPN kanal itu. PPN keluaran = jumlah dasar × tarif PPN (11%). Di masukan ini porsi kena PPN **nol** untuk ketiga kanal (jasa hotel dikenai pungutan daerah, K-19b), jadi PPN keluaran **nol**.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan dan dasar pembelian non-bahan.** PPN masukan = (pembelian bahan + dasar pembelian non-bahan + belanja modal, K-61) × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Di masukan ini porsinya **nol**, jadi PPN masukan **nol**. PPN yang tidak dapat dikreditkan tidak ditambahkan ke beban mana pun: harga dan beban dipakai apa adanya.

Dasar pembelian non-bahan tetap dihitung, karena ia pos laporan dan dasar utang lain-lain (K-92). Isinya: 14 pos beban umum tunai (K-45) + biaya operasi tunai engine (K-38) + pengiriman lapis umum (nol) + promosi (K-42) + listing (K-43) + beban penjualan khusus engine (K-13). **Tidak** termasuk: pembelian bahan, belanja modal, gaji, upah harian, BPJS, komisi, pungutan, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi biaya bersama, dan pajak.
Pembelian bahan = jumlah nilai pembelian ketiga bahan (K-26), yaitu nilai yang **dibeli**, bukan yang dipakai.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldo pembuka, PPN keluaran, PPN masukan, setoran, dan saldo PPN semuanya **nol** di ketiga bulan.

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (8 juta per bulan) − rugi fiskal awal tahun (kosong). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh (22%). Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari).
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL (kosong).

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (180 juta per bulan) dan pelunasan PPh 29 (150 juta di Maret) dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer (12, 13, 12,5 juta; saldo pembuka 11 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Jadi manfaat 1 juta di Januari dan Februari, beban 0,5 juta di Maret. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-48 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = (pendapatan neto kanal bulan itu (K-16) − uang muka yang diperhitungkan bulan itu (K-18)) × (1 + porsi kena PPN × tarif PPN; di sini 1) × hari piutang (DSO) ÷ hari kalender. DSO 2 (langsung), 30 (OTA), 45 (korporat); faktor hari boleh di atas 1. **Pungutan (K-19b) tidak ditambahkan** ke piutang, komisi dan deposit jaminan tidak dikurangkan, dan aset kontrak (K-19a) tidak dikurangkan. Saldo cadangan kerugian per kanal = saldo piutang × persen cadangan (0,5%, 1%, 2%). Beban kerugian piutang bulan itu = jumlah saldo cadangan akhir bulan itu − jumlah saldo cadangan akhir bulan lalu (negatif = pemulihan, terjadi di Februari); disajikan di beban penjualan (K-44) dan nonkas. Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per kanal.

**K-91† Utang usaha.** Saldo = nilai pembelian ketiga bahan bulan itu (K-81) × (1 + tarif PPN × porsi PPN masukan; di sini 1) × hari utang bahan (30) ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain.** Saldo = dasar pembelian non-bahan (K-81; jadi termasuk pool 4 sampai 10 dan energi langsung) × (1 + tarif PPN × porsi PPN masukan; di sini 1) × hari utang lain (25) ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka lapis umum.** Uang muka pelanggan dan uang muka pemasok lapis umum kosong (nol) di masukan ini. Uang muka pelanggan yang hidup adalah uang muka tamu di engine (K-18).
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK (keduanya kosong).

**K-94† Persediaan di neraca.** Persediaan = jumlah saldo Rp amenities dan linen, bahan makanan dan minuman, dan suku cadang (K-27). Tidak ada barang dalam proses, barang jadi, persediaan energi, dan cadangan penurunan nilai.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak, K-19a) + piutang talangan (nol) + uang muka pemasok (nol) + biaya dibayar di muka + PPh final dibayar di muka (nol). Saldo PPN lebih bayar dan PPh badan lebih bayar **tidak** masuk sini (tetap bertanda di K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha + utang lain-lain + uang muka pelanggan lapis umum (nol) + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo bertanda, K-84) + saldo PPN (saldo bertanda, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (uang muka tamu, K-18, + deposit jaminan, K-19, + utang pungutan, K-19b).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba (rugi) pelepasan aset tetap (K-63) + no-show ditagih dari deposit, ketiga kanal (K-19) + input lain-lain, dikurangi beban provisi (K-67)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman (berjangka dan revolver) + bunga sewa − pendapatan bunga − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap di register (semua tujuan) + penyusutan aset hak guna. Yang dipakai adalah **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang menjadi beban kapasitas menganggur. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap di register + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (bertanda, K-85).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset tetap (K-63; rugi berarti ditambahkan)
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja (pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba)
  - − laba selisih kurs nonkas, − perubahan nilai wajar derivatif di laba rugi + kas derivatif (semuanya nol)

  Karena itu bunga, pajak, uang muka tamu, no-show ditagih, pungutan yang diterima dan disetor, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen (dividen 2 miliar di Maret). Di bulan mulai sewa bunga nol, jadi seluruh pembayaran adalah pokok.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81 (tanpa pembelian bahan dan belanja modal).
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.
- OCI pengukuran kembali = − pengukuran kembali imbalan kerja; OCI lindung nilai nol.

---

## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang tidak punya isian (misalnya ruang pertemuan × OTA) bernilai nol.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS48.KAMAR_TUTUP | Rata-rata unit tidak tersedia per tipe (K-20 langkah 1) = unit-hari out of order ÷ hari kalender; dalam unit, **bukan** unit-hari; **tidak** termasuk hari tutup ruang pertemuan. |
| L2.E5.KAP_BULAN | Kapasitas per tipe dalam malam atau sesi (K-20 langkah 4), **sudah** dikurangi unit tidak tersedia dan hari tutup; tidak dibatasi permintaan. |
| L2.E5.TERJUAL | Malam atau sesi terjual per tipe × kanal (K-21), sesudah pembatasan kapasitas pro rata; **termasuk** malam no-show; **tidak** termasuk permintaan ditolak. |
| L2.E5.DITOLAK | Permintaan ditolak per tipe × kanal (K-21) = permintaan − terjual. |
| L2.E5.OKUPANSI_TOTAL | Jumlah terjual kedua tipe ÷ jumlah kapasitas kedua tipe (K-21); **bukan** rata-rata okupansi per tipe dan **bukan** okupansi kamar saja. |
| L2.E5.PDPT_KOTOR | Pendapatan kotor kamar dan ruang per tipe × kanal (K-10), **sebelum** potongan; **tidak** termasuk layanan, pungutan, dan tagihan no-show. |
| L2.E5.DISKON | Potongan per tipe × kanal (K-11) = pendapatan kotor × persen potongan; dasarnya **tidak** termasuk layanan; angka positif (pengurang pendapatan). |
| L2.E5.PDPT_NETO | Pendapatan neto kapasitas per tipe × kanal (K-14) = kotor − potongan − klaim (nol); **tidak** termasuk layanan dan **tidak** dikurangi komisi. |
| L2.E5.VOL_LAYANAN | Volume layanan per lini × kanal (K-23), dalam cover, pax, atau transaksi; dihitung dari malam atau sesi **terjual**. |
| L2.E5.PDPT_LAYANAN | Pendapatan layanan per lini × kanal (K-15) = volume × tarif; **tanpa** potongan, pungutan, dan indeks. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto per kanal (K-16) = pendapatan neto kapasitas kedua tipe + pendapatan ketiga layanan; **tidak** dikurangi komisi dan uang muka; **tidak** termasuk pungutan dan no-show ditagih. |
| L3.OPS48.MUKA_TERIMA | Uang muka **diterima** bulan itu per kanal (K-18) = porsi × pendapatan kotor kamar **dan** ruang pertemuan; **tidak** termasuk layanan dan deposit jaminan. |
| L2.E5.DIAKUI_MUKA | Uang muka yang **diperhitungkan** bulan itu per kanal (K-18), mulai bulan penerimaan; **bukan** tambahan pendapatan; **tidak** termasuk saldo pembuka. |
| L2.E5.SALDO_MUKA | **Saldo** uang muka per kanal (K-18) = lalu + diterima − diperhitungkan; **termasuk** saldo pembuka yang tidak bergerak; **tidak** termasuk deposit jaminan. |
| L3.OPS48.JAMINAN_TERIMA | Deposit jaminan **diterima** bulan itu per kanal (K-19) = porsi jaminan × pendapatan kotor **kamar**; **tidak** termasuk ruang pertemuan dan uang muka; arus, bukan saldo. |
| L3.OPS48.NOSHOW_TAGIH | No-show ditagih per kanal (K-19) = porsi no-show × porsi ditagih × pendapatan kotor **kamar**; masuk pendapatan lain-lain, **bukan** pendapatan bersih. |
| L2.E5.SALDO_DEPOSIT | **Saldo** deposit jaminan per kanal (K-19); **tidak** termasuk uang muka; sama dengan saldo pembuka di semua bulan. |
| L2.E5.PUNGUT | Pajak daerah **dan** service charge yang ditagih bulan itu per kanal (K-19b) = 15% × (kotor − potongan) kamar dan ruang; **tidak** termasuk pungutan atas layanan (tidak ada). |
| L2.E5.SALDO_PUNGUT | **Saldo** utang pungutan per kanal (K-19b) = lalu + ditagih − disetor; setoran = saldo bulan lalu, jadi saldonya sama dengan pungutan bulan itu. |
| L2.E5.ASET_KONTRAK | **Saldo** aset kontrak per kanal (K-19a) = pendapatan neto **kapasitas** × hari belum bernota ÷ hari kalender; **tidak** termasuk layanan dan pungutan; tidak menumpuk dari bulan lalu. |
| L2.E5.JAM_ORANG_T | Jam orang per tipe (K-23a) = terjual tipe × jam per shift ÷ unit per attendant; **termasuk** ruang pertemuan walaupun upahnya bulanan; **bukan** jam kerja tersedia. |
| L2.E5.JAM_MESIN_T | Jam alat per tipe (K-23a) = terjual tipe × jam alat per malam atau sesi. |
| L2.E5.UPAH_VARIABEL | Upah harian (K-52) = jam orang **kamar saja** × tarif jam × indeks upah; **tidak** termasuk gaji bulanan, lembur, THR, bonus, dan BPJS; engine tanpa biaya shift. |
| L2.E5.UPAH_T | Upah langsung per tipe (K-33) = **seluruh** biaya SDM kelompok LANGSUNG × porsi jam orang tipe; **termasuk** gaji, upah harian, THR, bonus, BPJS. |
| L2.E5.PAKAI_M | Pemakaian per bahan (K-24) dalam satuan, **bukan** rupiah. |
| L2.E5.BELI_RP | Nilai pembelian per bahan (K-26) = jumlah dibeli × harga beli bulan itu; **bukan** nilai dipakai. |
| L2.E5.HARGA_RATA | Harga rata-rata tertimbang per bahan (K-27) = (saldo Rp lalu + pembelian Rp) ÷ (stok lalu + jumlah dibeli); **bukan** harga beli bulan itu. |
| L2.E5.SALDO_BAHAN | **Saldo** Rp persediaan per bahan (K-27) = lalu + pembelian − pemakaian. |
| L2.E5.ENERGI_T | Listrik, air, dan gas kamar (K-28), sesudah indeks inflasi; nol untuk ruang pertemuan; **tidak** termasuk pool 4 dan 5 dan gas dapur. |
| L2.E5.ENERGI_Q | Gas dapur per lini layanan (K-28), sesudah indeks inflasi; nol untuk minibar dan laundry. |
| L2.E5.POOL_LISTRIK_GERAK | Pool listrik, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah jam alat kedua tipe × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E5.POOL_AIR_GERAK | Pool air dan utilitas, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah malam dan sesi terjual × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E5.POOL_PEML_ALAT_GERAK | Pool pemeliharaan peralatan, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah jam alat kedua tipe × indeks inflasi; **tidak** termasuk bagian dasar dan suku cadang. |
| L2.E5.FAKTOR_SERAP | Faktor serap (K-31) = okupansi total ÷ okupansi normal, paling besar 1; satu angka untuk kedua tipe. |
| L2.E5.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap sepuluh pool (bagian dasar) yang tidak terserap; **tidak** termasuk bagian mengikuti kegiatan, upah langsung, dan energi langsung. |
| L2.E5.OVH_T | Overhead per tipe (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, upah langsung, dan energi langsung. |
| L2.E5.HPP_T | Beban pokok per tipe (K-34) = bahan + upah langsung + energi langsung + overhead; **tidak** termasuk beban kapasitas menganggur, komisi, dan beban pokok layanan. |
| L2.E5.HPP_Q | Beban pokok per lini layanan (K-34): **hanya** bahan makanan dan minuman + gas dapur; **tidak** ada upah dan overhead. |
| L3.OPS48.ADR_BERSIH | Tarif rata-rata kamar setelah komisi = (pendapatan neto **kamar** ketiga kanal − **seluruh** komisi K-41, termasuk komisi atas layanan) ÷ malam kamar terjual ketiga kanal; pos memo. |
| L3.OPS48.BIAYA_OPS_KAMAR | Biaya operasi per kamar tersedia = (beban pokok kedua tipe + ketiga lini layanan + beban kapasitas menganggur + **seluruh komisi**) ÷ kapasitas **kamar** (malam, K-20); **tidak** termasuk beban penjualan lain dan beban umum; pos memo. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM operasi, penyusutan, energi langsung, dan pool overhead tunai dicatat di akunnya masing-masing, bukan di akun `HPP`. Akun `HPP` **hanya** memuat nilai bahan yang dipakai (amenities dan linen, suku cadang perbaikan, serta bahan makanan dan minuman); jadi saldonya bukan beban pokok penjualan di laporan (K-37). Paket ini satu engine; tidak ada eliminasi.

Hubungan kontrol yang berlaku setiap akhir bulan:
- Jumlah semua akun neraca = nol (`SALDO_LABA` sudah memuat laba tahun berjalan dan dividen).
- Jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari + saldo akun `IDLE`. `IDLE` adalah satu-satunya akun reklasifikasi yang bernilai di paket ini: isinya bagian biaya tetap yang sudah tercatat di akun SDM, penyusutan, dan pool, dicatat sekali lagi tanpa akun lawan.
- Saldo akun `HPP` = saldo pembuka persediaan bahan + nilai pembelian bahan sejak Januari (K-26) − saldo `PERS_BAHAN` akhir bulan itu.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| PENJUALAN | pendapatan kotor kamar dan ruang pertemuan, semua kanal (K-10), **tanpa** layanan dan pungutan; kredit |
| K5_PDPT_LAYANAN | pendapatan ketiga lini layanan (K-15); kredit |
| POTONGAN | potongan (K-11); debit |
| KLAIM | nol (K-12) |
| ENERGI | energi langsung kamar **+** gas restoran dan banquet (K-28) |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29a) |
| K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | pool 7, 8, 9, 10 (K-29) |
| IDLE | beban kapasitas menganggur (K-31); hanya Februari yang berisi arus, jadi saldo Maret sama dengan saldo Februari; debit. Akun reklasifikasi: isinya sudah ada di akun SDM, penyusutan, dan pool |
| VARIANS | nol |
| JUAL_KHUSUS | beban penjualan khusus engine (K-13), tanpa komisi |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | beban kelima kelompok (K-51, K-53 sampai K-55), bukan pembayarannya; GAJI_POKOK memuat gaji bulanan termasuk tunjangan dan lembur |
| UPAH_HARIAN | upah harian (K-52) |
| IMBALAN | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90); arus Februari kredit |
| KIRIM | nol (K-40) |
| KOMISI, PROMOSI, LISTING | K-41, K-42, K-43 |
| GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_IZIN, GA_TI | beban umum tunai yang diisi (K-45); tujuh akun GA lain nol |
| JASA_MANAJEMEN | alokasi biaya bersama (K-45) |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan aset tetap dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA | bunga kedua fasilitas (K-70, K-71); bunga sewa (K-64); BUNGA_BANK **bruto**, sebelum bunga dikapitalisasi |
| PDPT_BUNGA | input bulanan; kredit |
| LAIN_LAIN | input lain-lain (K-100) **dan** no-show ditagih dari deposit, ketiga kanal (K-19); kredit |
| LABA_JUAL_ASET | laba (rugi) pelepasan aset tetap (K-63); di masukan ini rugi, jadi **debit** 2,5 juta di Maret |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 (manfaat = kredit) |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, semua akun K17_* | nol |
| HPP | nilai bahan yang dipakai (K-24, K-27): biaya bahan tipe kamar (amenities dan linen + suku cadang perbaikan) + biaya bahan restoran dan banquet (bahan makanan dan minuman), masing-masing pemakaian satuan × harga rata-rata tertimbang bulan itu; debit. **Tidak** termasuk upah langsung, energi langsung, overhead, dan beban kapasitas menganggur, yang ada di akun ENERGI, K5_OPS_*, SDM, penyusutan, dan IDLE |
| KAPITALISASI_BUNGA | pengurang beban bunga: bunga pinjaman yang dikapitalisasi ke hak konsesi; bersaldo kredit (negatif) bila ada. Nol di paket ini (K-17) |
| PPN_MASUK, UTANG_PPN | nol (K-80 sampai K-82) |
| PPH25 | akun aset tanpa saldo sendiri: jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29); debit |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| K5_UTANG_PUNGUT | − saldo utang pungutan ketiga kanal (K-19b). Pungutan **tidak** punya akun pendapatan maupun beban |
| K5_JAMINAN, UM_JUAL | − saldo deposit jaminan (K-19); − saldo uang muka tamu (K-18; uang muka lapis umum nol) |
| K5_ASET_KONTRAK, PERS_BAHAN | saldo aset kontrak (K-19a); saldo ketiga bahan (K-27) |
| SALDO_LABA | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit): KAS, PIUTANG (bruto), CKPN (kredit), PREPAID, ASET_TETAP, AKUM (kredit), ADP, ROU, ASET_PAJAK_TANGGUHAN (bertanda), UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI |
| UM_BELI, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, UTANG_PPH_FINAL, K5_INSENTIF_TANGGUH, K5_ASET_SEWA_GL, K5_PROP_INV | nol |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** tarif neto, pendapatan, biaya, dan margin per malam atau sesi (tersedia dan terjual) per tipe; porsi permintaan ditolak; bagian variabel beban pokok; kebutuhan operator dan jam orang tersedia; cek kapasitas, jam orang, uang muka, deposit, mutasi bahan, dan alokasi. Margin per tipe tidak memuat pendapatan layanan.

**Memo lapis khusus:** porsi kamar-malam out of order; bauran kanal; okupansi per tipe dan utilisasi ruang; pendapatan per kamar tersedia (pendapatan neto kamar ÷ kapasitas kamar); biaya kamar per kamar terjual (amenities + upah langsung kamar, ÷ malam kamar terjual); pemakaian bahan teoritis; food cost (bahan ÷ pendapatan restoran dan banquet) dan margin makanan dan minuman per kamar tersedia (keduanya tanpa gas); energi per kamar tersedia (tanpa gas dapur); laba operasi per kamar tersedia (pendapatan neto ketiga kanal ÷ kapasitas kamar − biaya operasi per kamar tersedia); biaya tetap per kamar tersedia; dan penjumlah ulang pendapatan kamar, pendapatan makanan dan minuman (termasuk sewa ruang pertemuan), pendapatan lain (minibar dan laundry + no-show ditagih, jadi mencampur pendapatan bersih dan pendapatan lain-lain), uang muka tamu (uang muka + deposit), piutang city ledger (OTA + korporat), beban pokok makanan dan minuman, amenities dan komisi, energi dan pemeliharaan, serta utang pungutan.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: hari out of order menurut front office, kamar terisi menurut housekeeping, tarif rata-rata menurut night audit, dan pemakaian bahan menurut opname.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.OPS48.HARI_OOO_FO, L3.OPS48.KAMAR_TERISI_HK, L3.OPS48.ADR_AUDIT, L3.OPS48.BAHAN_OPNAME, dan pembanding beban pokok di K-36.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E5` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| tipe `t` | E5 | `kamar hotel`, `ruang pertemuan`; atribut `L2.E5.BASIS_UPAH` = `JAM`, `BULANAN` | K-20 sampai K-34 |
| kanal `c` | E5 | `kanal langsung`, `kanal OTA`, `kanal korporat` | dipakai bersama lapis umum; K-10 sampai K-19b, K-41, K-43, K-80, K-90 |
| lini layanan `q` | E5 | `restoran`, `banquet`, `minibar dan laundry` | K-15, K-23 |
| bahan `m` | E5 | `amenities dan linen`, `bahan makanan dan minuman`, `suku cadang perbaikan` | K-24 sampai K-27 |
| energi `j` | E5 | `listrik`, `air`, `gas` | K-28 |
| pool `g` | E5 | `SDM tidak langsung`, `staf operasi`, `penyusutan aset operasi`, `listrik fasilitas`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan bangunan`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi operasi` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 sampai K-32 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50; dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `bangunan hotel`, `mesin dan instalasi gedung`, `renovasi kamar` (ketiganya `PABRIK`; yang terakhir belanja Jan dan Feb, siap Maret), `kendaraan operasional` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `kendaraan antar jemput sewa`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL (lewat `anggota.csv` lingkup E5); L3.OPS48.UNIT_TIPE, L3.OPS48.KANAL, L3.OPS48.LAYANAN, L3.OPS48.BAHAN, L3.OPS48.JENIS_ENERGI (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Nama kedua tipe, ketiga lini layanan, ketiga bahan, ketiga energi, `kanal OTA`, dan `kanal korporat` dirujuk langsung oleh lapis khusus, jadi harus persis.
- Urutan pool menentukan isi dan basis alokasinya (K-29).
- Isian teks lain: status `BP`; basis upah; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa. Basis upah, tujuan aset, tujuan sewa, dan jenis fasilitas tertulis di `anggota.csv` **dan** `isian.csv` dengan nilai yang sama.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol): jumlah permintaan dan kapasitas per tipe (K-21), unit per attendant (K-23a), stok lalu + jumlah dibeli (K-27), jumlah jam alat serta jumlah malam dan sesi terjual (K-29a), jumlah basis tiap pool (K-32), dan pembagi semua memo. Pada masukan ini semuanya tidak nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan): okupansi normal (K-31), jumlah jam orang kedua tipe (K-33), hari kalender, umur aset, dan masa sewa (K-62, K-64). Pada masukan ini semuanya tidak nol. Masa uang muka wajib diisi pada kanal dan bulan yang ada penerimaan (K-18); masa OTA kosong, tetapi penerimaannya nol sehingga bagian yang diperhitungkan nol.
