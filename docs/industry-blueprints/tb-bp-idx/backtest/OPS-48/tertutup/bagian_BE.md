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

