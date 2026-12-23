## B. Pendapatan, penerimaan di muka, dan uang jaminan

**K-10 Pendapatan kotor tarif dan sewa.** Per tipe × kanal = satuan waktu **ditagih** (K-22) × tarif berlaku × (1 + skenario harga).
- Tarif berlaku per tipe × kanal = tarif usulan bila sel tarif usulan bulan itu **terisi**; bila kosong, tarif lama. Tidak dikalikan dan tidak dijumlah. Tidak ada tarif harian atau perubahan di tengah bulan.
- Di masukan: lajur jalan atau rel 12.000 untuk pengguna tunai dan uang elektronik di Januari dan Februari, 12.600 di Maret (tarif usulan); lajur untuk maskapai dan operator kereta 35.000; terminal dan landasan untuk maskapai dan operator kereta 50.000; ruang komersial untuk penyewa komersial 7.000 per m²-hari. Sel tipe × kanal lain kosong, jadi nol.

Input: L3.OPS75.TARIF_LAMA, L3.OPS75.TARIF_USUL (hasilnya mengisi L2.E5.TARIF; jangan mengisi L2.E5.TARIF).

**K-11 Potongan langganan dan program.** Potongan = pendapatan kotor × persen potongan sel itu (lajur × uang elektronik 2%; terminal dan landasan × maskapai dan operator kereta 3%; sel lain kosong). Mengurangi pendapatan. Lajur × maskapai dan operator kereta tidak kena potongan.
Input: L3.OPS75.DISKON_LANGGANAN (mengisi L2.E5.DISKON_PCT; jangan mengisi L2.E5.DISKON_PCT).

**K-12 Transaksi tak terbayar.** Nilai transaksi tak terbayar = (pendapatan kotor − potongan) × persen transaksi tanpa bayar dan kartu gagal sel itu (lajur × tunai 0,4%; lajur × uang elektronik 0,6%; sel lain kosong). Mengurangi **pendapatan**, bukan beban dan bukan lewat cadangan piutang. Lalu lintasnya tetap dihitung sebagai terjual. Penagihan ulang tidak dimodelkan.
Input: L3.OPS75.KEBOCORAN_PCT (mengisi L2.E5.KLAIM_PCT; jangan mengisi L2.E5.KLAIM_PCT).

**K-13 Beban penjualan khusus.** Kosong (nol) di masukan ini.
Input: L2.E5.BEBAN_JUAL_LAIN (kosong).

**K-14 Pendapatan neto kapasitas.** Per tipe × kanal = pendapatan kotor − potongan − transaksi tak terbayar.

**K-15 Bagi hasil omzet penyewa.** Satu lini layanan, hanya untuk kanal `penyewa komersial`. Pendapatan = omzet penyewa (K-23) × persen bagi hasil (7%) × (1 + skenario harga). Tanpa potongan dan tanpa transaksi tak terbayar. Ini pendapatan **dari** penyewa, berbeda dari bagi hasil **kepada** pemberi konsesi (K-35g).
Input: L3.OPS75.PERSEN_OMZET (mengisi L2.E5.TARIF_LAYANAN untuk penyewa komersial; sel kanal lain kosong. Jangan mengisi L2.E5.TARIF_LAYANAN).

**K-16 Pendapatan neto kanal, pendapatan bersih kanal, dan pendapatan total.**
1. **Pendapatan neto kanal** = jumlah pendapatan neto kapasitas ketiga tipe (K-14) + bagi hasil omzet (K-15) − amortisasi insentif kontrak (nol, K-17). Dipakai untuk piutang (K-90), PPN keluaran (K-80), bagi hasil kepada pemberi konsesi (K-35g).
2. **Pendapatan bersih kanal** = pendapatan neto kanal + pendapatan konstruksi kanal itu (K-35a) + kompensasi kanal itu (K-35j). Dipakai untuk pendapatan laporan dan dasar komisi (K-41).
3. Pendapatan bersih di laporan = jumlah pendapatan **bersih** keenam kanal.

Kanal `konstruksi` hanya berisi pendapatan konstruksi, kanal `pemberi konsesi` hanya berisi kompensasi; pendapatan neto keduanya nol. Bunga efektif piutang konsesi dan pembayaran ketersediaan **tidak** masuk pendapatan (K-35f). Tidak ada penjualan produk sampingan dan tidak ada pelanggan internal. Contoh Januari: 40.361.310.000 (neto keempat kanal) + 1.500.000.000 + 20.880.000.000 = 62.741.310.000.
Input: L2.E5.PORSI_INTERNAL (kosong).

**K-17 Blok yang tidak dipakai.** Semuanya netral (input kosong, tidak menghasilkan angka): selisih tarif akibat penundaan penyesuaian dan pendapatan sewa garis lurus di atas tagihan; insentif kontrak yang ditangguhkan; properti investasi; pungutan pihak ketiga; deposit yang dipotong; dan seluruh blok konten tayang (dimensi judul tidak diberi anggota).
Input (semuanya kosong): L3.OPS75.SELISIH_TARIF_TUNDA, L2.E5.TARIF_SELISIH, L2.E5.INSENTIF_BAYAR, L2.E5.MASA_INSENTIF, L2.E5.CAPEX_PROPERTI, L2.E5.PUNGUT_PCT, L2.E5.DEPOSIT_POTONG, L2.E5.JUDUL, L2.E5.KAP_KONTEN, L2.E5.TAYANG, L2.E5.SISA_TAYANG, L2.E5.NILAI_PULIH.

**K-18 Penerimaan di muka (sewa dan langganan).** Per kanal:
- Penerimaan bulan itu dibaca dari isian: Januari 2,4 miliar dari penyewa komersial dan 300 juta dari pengguna uang elektronik; bulan lain nol. Kasnya masuk bulan itu dan menjadi liabilitas. Ia **tidak menambah pendapatan**.
- Tiap penerimaan dibagi rata selama masa kanal itu (penyewa komersial 6 bulan, uang elektronik 3 bulan), **mulai bulan penerimaan itu sendiri**. Bagian bulan itu dari semua penerimaan sejak Januari 2027 yang masanya masih berjalan disebut **penerimaan di muka yang diperhitungkan**: 400 juta dan 100 juta per bulan, di ketiga bulan.
- Saldo = saldo bulan lalu + diterima − diperhitungkan. **Saldo pembuka tidak pernah ikut diperhitungkan**; saldo pembuka 800 juta (penyewa komersial) tetap menempel.
- Yang diperhitungkan mengurangi dasar piutang (K-90) dan dasar PPN keluaran (K-80), karena bagian itu sudah dibayar dan PPN-nya sudah terutang saat diterima. Ia tidak dikurangkan dari pendapatan.
- Saldonya masuk liabilitas modal kerja (K-96).

Input: L3.OPS75.TERIMA_MUKA_KANAL, L3.OPS75.MASA_MUKA_KANAL (mengisi L2.E5.TERIMA_MUKA dan L2.E5.MASA_MUKA; jangan mengisi L2.E5.TERIMA_MUKA dan L2.E5.MASA_MUKA).
Saldo awal: L2.E5.SALDO_MUKA per kanal.

**K-19 Uang jaminan sewa.** Saldo per kanal = saldo bulan lalu + diterima − dikembalikan − dipotong (kosong). Hanya penyewa komersial: saldo pembuka 3 miliar, diterima 500 juta (Januari) dan 200 juta (Maret), dikembalikan 150 juta (Februari). Bukan pendapatan dan tanpa PPN. Masuk liabilitas modal kerja (K-96).
Input: L3.OPS75.JAMINAN_TERIMA, L3.OPS75.JAMINAN_KEMBALI (mengisi L2.E5.DEPOSIT_TERIMA dan L2.E5.DEPOSIT_KEMBALI; jangan mengisi L2.E5.DEPOSIT_TERIMA dan L2.E5.DEPOSIT_KEMBALI).
Saldo awal: L2.E5.SALDO_DEPOSIT per kanal.

**K-19a Aset kontrak (pendapatan masih harus ditagih).** Saldo per kanal = pendapatan neto **kapasitas** kanal itu bulan itu (jumlah ketiga tipe, K-14; **tanpa** bagi hasil omzet) × hari belum bernota (maskapai dan operator kereta 10, penyewa komersial 5, kanal lain kosong) ÷ hari kalender. Dihitung ulang setiap bulan, tanpa PPN, dan **tidak mengurangi** piutang usaha. Untuk ruang komersial angkanya memakai sewa minimum yang ditagih (K-22), bukan ruang tersewa. Masuk aset modal kerja (K-95).
Input: L3.OPS75.HARI_TAGIH_KOMERSIAL (mengisi L2.E5.HARI_BELUM_TAGIH; jangan mengisi L2.E5.HARI_BELUM_TAGIH).
Saldo awal: L2.E5.ASET_KONTRAK per kanal.

---

## C. Kapasitas, lalu lintas, dan volume

**K-20 Kapasitas per tipe.**
1. Unit terpasang: 160 lajur-km; 10 unit terminal dan landasan; 12.000 m² ruang komersial.
2. Unit tersedia = unit terpasang − unit tidak tersedia. Hanya lajur di Februari yang berkurang 12 lajur-km, jadi 148.
3. Hari jual = hari kalender − hari tutup (kosong).
4. Kapasitas = unit tersedia × hari jual × lalu lintas maksimum per unit per hari (lajur 500, terminal 900, ruang komersial 1).
5. Luas tersedia = unit tersedia × luas per unit (3.500, 2.000, dan 1 m²). Tidak bergantung pada hari.

Hasilnya: lajur 2.480.000, 2.072.000, 2.480.000; terminal 279.000, 252.000, 279.000; ruang komersial 372.000, 336.000, 372.000. Biaya konstruksi konsesi tidak menambah unit terpasang.
Input: L3.OPS75.LAJUR_KM, L3.OPS75.KAP_TERMINAL, L3.OPS75.RUANG_SEWA (mengisi L2.E5.UNIT_FISIK), L3.OPS75.PUTARAN_HARI (mengisi L2.E5.PUTARAN), L2.E5.UNIT_TUTUP, L2.E5.LUAS_UNIT (diisi langsung), L2.E5.HARI_TUTUP (kosong). Jangan mengisi L2.E5.UNIT_FISIK dan L2.E5.PUTARAN.

**K-21 Permintaan, terjual, ditolak, utilisasi.** Permintaan per tipe × kanal = lalu lintas atau ruang diminta × (1 + skenario volume).
- Bila jumlah permintaan semua kanal untuk suatu tipe tidak melebihi kapasitas tipe itu, terjual = permintaan. Bila melebihi, dipenuhi **pro rata** menurut kapasitas ÷ jumlah permintaan. Pada masukan ini kapasitas selalu cukup, jadi terjual = permintaan dan ditolak = 0.
- Utilisasi total (okupansi seluruh tipe) = jumlah terjual ketiga tipe ÷ jumlah kapasitas ketiga tipe. Transaksi, unit layanan, dan m²-hari **dijumlah lurus**.
- **Lalu lintas total** (pos memo) = jumlah terjual lajur dan terminal, semua kanal, **tanpa** ruang komersial: 2.430.000, 1.787.000, 2.360.000.

Input: L3.OPS75.LALIN_DIMINTA (mengisi L2.E5.PERMINTAAN; jangan mengisi L2.E5.PERMINTAAN).

**K-22 Satuan waktu ditagih.** Per tipe × kanal = yang lebih besar antara terjual dan minimum yang ditagih per kontrak. Minimum hanya diisi untuk ruang komersial × penyewa komersial (290.000, 270.000, 290.000 m²-hari). Minimum mengikat **hanya di Februari**: terjual 252.000, ditagih 270.000. Ditagih hanya dipakai untuk pendapatan kotor (K-10). Semua yang lain (omzet penyewa, jam orang, jam alat, bahan, energi, utilisasi, lalu lintas perjanjian, alokasi) memakai **terjual**.
Input: L3.OPS75.MIN_TAGIH_KONTRAK (mengisi L2.E5.MIN_TAGIH; jangan mengisi L2.E5.MIN_TAGIH).

**K-22a Shift tambahan.** Engine ini tidak punya blok shift cadangan. Tidak ada biaya berjenjang karena shift.

**K-23 Omzet penyewa.** Volume lini bagi hasil omzet per kanal = ruang komersial **terjual** kanal itu (bukan ditagih) × omzet per m²-hari (30.000). Satuannya rupiah omzet. Lajur dan terminal tidak menghasilkan omzet.
Input: L3.OPS75.OMZET_PER_RUANG (mengisi L2.E5.INTENSITAS untuk ruang komersial; sel tipe lain kosong. Jangan mengisi L2.E5.INTENSITAS).

**K-23a Jam orang dan jam alat.**
- Jam orang tipe = jumlah terjual tipe × jam per satuan waktu (lajur 0,004; terminal 0,02; ruang komersial 0,002).
- Jam alat tipe = jumlah terjual tipe × jam alat per satuan waktu (lajur 0,0005; terminal 0,002; ruang komersial kosong, jadi nol).

Kebutuhan staf (jumlah jam orang ÷ (8 jam × hari kerja)) dan jam orang tersedia hanya pembanding; tidak memengaruhi laporan.
Input: L3.OPS75.JAM_ORANG_UNIT, L3.OPS75.JAM_ALAT_UNIT (mengisi L2.E5.JAM_ORANG_UNIT dan L2.E5.JAM_ALAT_UNIT; jangan mengisi L2.E5.JAM_ORANG_UNIT dan L2.E5.JAM_ALAT_UNIT), L2.E5.JAM_ORANG_HARI, L2.E5.HC_HARIAN (kosong).

---

## D. Bahan dan energi

**K-24 Pemakaian material pemeliharaan.** Satu bahan. Pemakaian = lajur terjual × 0,01 + terminal terjual × 0,002, dalam satuan bahan. Ruang komersial dan omzet penyewa tidak memakai bahan. Pekerjaan pemeliharaan besar (K-35i) dan konstruksi (K-35a) tidak memakai bahan ini.
Input: L3.OPS75.PAKAI_MATERIAL (mengisi L2.E5.RESEP_UNIT; jangan mengisi L2.E5.RESEP_UNIT), L2.E5.RESEP_LAYANAN (kosong).

**K-26 Pembelian material.**
- Target stok akhir = pemakaian bulan berikut (K-03) × hari stok (20) ÷ hari kalender **bulan itu**.
- Pembelian (satuan) = pemakaian bulan itu + target stok akhir − stok bulan lalu, minimal nol.
- Stok akhir = stok bulan lalu + pembelian − pemakaian.
- Pembelian (Rp) = pembelian satuan × harga bulan itu (15.000; 15.000; 15.500) × (1 + skenario bahan).

Input: L2.E5.DIO_BAHAN (diisi langsung), L3.OPS75.HARGA_MATERIAL (mengisi L2.E5.HARGA_LOKAL; jangan mengisi L2.E5.HARGA_LOKAL), L2.E5.HARGA_USD (kosong).
Saldo awal: L2.E5.STOK_UNIT per bahan.

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp bulan lalu + pembelian Rp) ÷ (stok bulan lalu + pembelian satuan). Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo bulan lalu + pembelian Rp − pemakaian Rp. Biaya bahan per tipe = pemakaian tipe itu × harga rata-rata.
Saldo awal: L2.E5.SALDO_BAHAN per bahan.

**K-28 Energi langsung.** Per tipe = jumlah **terjual** tipe × energi per satuan waktu (lajur 0,05; terminal 1,5; ruang komersial 0,3) × harga energi (1.500) × indeks inflasi × (1 + skenario energi). Harga diisi pada tingkat Desember 2026 dan **ikut diindeks**. Ketiga tipe punya energi langsung; bagi hasil omzet tidak. Biaya ini tidak lewat pool dan tidak lewat persediaan. Ia masuk dasar akrual (K-66), dasar pembelian non-bahan (K-81), dan utang lain-lain (K-92).
Input: L3.OPS75.ENERGI_PER_UNIT, L3.OPS75.HARGA_ENERGI_OPS (mengisi L2.E5.ENERGI_UNIT dan L2.E5.HARGA_ENERGI; jangan mengisi L2.E5.ENERGI_UNIT dan L2.E5.HARGA_ENERGI), L2.E5.ENERGI_UNIT_Q (kosong).

---

## E. Beban pokok operasi dan perjanjian konsesi

### E.1 Upah langsung, overhead, dan beban pokok operasi

**K-29 Pool overhead operasi.** Sepuluh pool, dengan sifat, porsi variabel, dan basis alokasi:

| No | Pool | Isi | Sifat | Porsi variabel | Basis alokasi |
|---|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | SEMI | 20% | jam orang |
| 2 | Staf operasi | Biaya SDM kelompok STAF_PABRIK (K-58) | TETAP | 0 | jam orang |
| 3 | Penyusutan aset operasi | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK; **bukan** amortisasi hak konsesi | TETAP | 0 | jam alat |
| 4 | Listrik fasilitas | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | 50% | jam alat |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | 40% | satuan waktu terjual |
| 6 | Pemeliharaan peralatan | Bagian dasar: dasar × indeks inflasi | SEMI | 30% | jam alat |
| 7 | Pemeliharaan bangunan | Pemeliharaan rutin perkerasan, jalur, dan terminal: dasar × indeks inflasi | TETAP | 0 | luas tersedia |
| 8 | Kebersihan dan keamanan | Dasar × indeks inflasi | TETAP | 0 | luas tersedia |
| 9 | Keselamatan dan mutu | Dasar × indeks inflasi | TETAP | 0 | satuan waktu terjual |
| 10 | Asuransi operasi | Asuransi aset konsesi: dasar × indeks inflasi | TETAP | 0 | jam alat |

Basis "satuan waktu terjual" menjumlah transaksi, unit layanan, dan m²-hari apa adanya. Ruang komersial tidak punya jam alat, jadi tidak menerima pool 3, 4, 6, dan 10. Porsi biaya bersama engine = 1 karena paket hanya berisi satu engine; porsi ini dikalikan ke pool 1, 2, 3, dan upah langsung (K-33).
Input: L3.OPS75.LISTRIK_FASILITAS, L3.OPS75.AIR_FASILITAS, L3.OPS75.PEML_ALAT_RUTIN, L3.OPS75.PEML_JALAN_REL, L3.OPS75.KEAMANAN_KEBERSIHAN, L3.OPS75.KESELAMATAN_LAYANAN, L3.OPS75.ASURANSI_ASET (berturut-turut mengisi L2.E5.POOL_LISTRIK_DASAR, L2.E5.POOL_AIR_DASAR, L2.E5.POOL_PEML_ALAT_DASAR, L2.E5.POOL_PEML_BANG_DASAR, L2.E5.POOL_KEBERSIHAN_DASAR, L2.E5.POOL_MUTU_DASAR, L2.E5.POOL_ASURANSI_DASAR; jangan mengisi ketujuh baris dasar itu), L2.E5.PORSI_BERSAMA.

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per satuan basis alokasinya, pada harga awal:
- pool 4 (listrik fasilitas): 120.000 × jumlah jam alat ketiga tipe (K-23a) × indeks inflasi × (1 + skenario energi);
- pool 5 (air dan utilitas): 15 × jumlah satuan waktu terjual ketiga tipe (K-21, **termasuk** ruang komersial) × indeks inflasi;
- pool 6 (pemeliharaan peralatan): 90.000 × jumlah jam alat ketiga tipe × indeks inflasi.

Perlakuannya:
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk biaya operasi tunai (K-38).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke tipe menurut porsi basis pool asalnya: pool 4 dan 6 menurut jam alat, pool 5 menurut satuan waktu terjual. Tanpa faktor serap.

Input: L2.E5.POOL_LISTRIK_TARIF, L2.E5.POOL_AIR_TARIF, L2.E5.POOL_PEML_ALAT_TARIF (diisi langsung).

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (pool 4 sampai 6: bagian dasar saja) × porsi variabel di tabel K-29. Sisanya bagian tetap.
Input: L2.E5.POOL_VAR_PCT.

**K-31 Utilisasi normal dan beban kapasitas menganggur.** Faktor serap = utilisasi total (K-21) ÷ utilisasi normal (0,80), paling besar 1. Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Jumlah bagian tetap yang tidak terserap langsung menjadi "beban kapasitas menganggur" di beban pokok bulan itu, tidak dibebankan ke tipe. Di masukan ini faktor serap 1 di Januari dan Maret; di Februari utilisasi total sekitar 0,7665, faktor serap sekitar 0,958, dan beban menganggur 228.975.780. Upah langsung, energi langsung, dan amortisasi hak konsesi tidak terkena faktor serap.
Input: L3.OPS75.UTIL_NORMAL (mengisi L2.E5.OKUPANSI_NORMAL; jangan mengisi L2.E5.OKUPANSI_NORMAL).

**K-32 Alokasi overhead.** (Bagian variabel + bagian tetap terserap) tiap pool dialokasikan **langsung** ke tipe menurut porsi basis tipe itu terhadap jumlah basis ketiga tipe: jam orang atau jam alat (K-23a), satuan waktu terjual (K-21), atau luas tersedia (K-20; di Februari lajur 518.000 m²). Overhead per tipe = jumlah alokasi sepuluh pool + bagian mengikuti kegiatan tipe itu (K-29a). Tidak ada alokasi bertahap antarpool. Bagi hasil omzet tidak menerima overhead.

**K-33 Upah langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian, THR, bonus, BPJS) × porsi biaya bersama, dialokasikan ke tipe menurut porsi jam orang tipe terhadap jumlah jam orang ketiga tipe. Upah harian terminal karena itu ikut terbagi ke lajur dan ruang komersial.

**K-34 Beban pokok per tipe.** Biaya material (K-27) + upah langsung (K-33) + energi langsung (K-28) + overhead (K-32). Beban pokok lini bagi hasil omzet nol. Beban konsesi (E.2) tidak dibagi ke tipe.

### E.2 Perjanjian konsesi

Semua angka di bagian ini dihitung per perjanjian per bulan. "Saldo bulan lalu" di Januari = saldo pembuka. Isian yang kosong untuk suatu perjanjian bernilai nol. Label model akuntansi (aset takberwujud, aset keuangan, campuran) **tidak** menggerakkan hitungan; yang menggerakkan hanya porsi dijamin.
Input: L3.OPS75.MODE_AKUNTANSI (mengisi L2.E5.MODE_KONSESI; jangan mengisi L2.E5.MODE_KONSESI; hanya label untuk cek).

**K-35a Pendapatan dan biaya konstruksi.**
- Biaya konstruksi = nilai sertifikat kemajuan bulan itu, tanpa PPN. Dibebankan seluruhnya ke beban pokok bulan itu.
- Pendapatan konstruksi = biaya konstruksi × (1 + margin): jalan tol 3%, jalur rel 5%, bandara 4%. Contoh Januari: rel 8 miliar × 1,05 = 8,4 miliar; bandara 12 miliar × 1,04 = 12,48 miliar.
- Seluruh pendapatan konstruksi masuk kanal `konstruksi` (porsi kanal 1) dan masuk pendapatan bersih (K-16). Ia tidak ditagih: lawannya piutang konsesi atau hak konsesi, bukan piutang usaha dan bukan kas.
- **Bagian dijamin** = pendapatan konstruksi × porsi dijamin pemberi konsesi (jalan tol kosong, rel 1, bandara 0,4); menambah piutang konsesi (K-35f). **Bagian takberwujud** = pendapatan konstruksi × (1 − porsi dijamin); menambah hak konsesi (K-35d). Yang dibagi adalah pendapatan **termasuk margin**, bukan biayanya.

Input: L3.OPS75.BIAYA_SERTIFIKAT, L3.OPS75.MARGIN_KONSTR, L3.OPS75.PORSI_KANAL_KONSTRUKSI, L3.OPS75.PORSI_JAMINAN (berturut-turut mengisi L2.E5.BIAYA_KONSTRUKSI, L2.E5.MARGIN_KONSTRUKSI, L2.E5.PORSI_KANAL_KONSTR, L2.E5.PORSI_DIJAMIN; jangan mengisi keempatnya).

**K-35b Utang kontraktor.** Dihitung per perjanjian. Tagihan bulan itu = **biaya** konstruksi bulan itu (tanpa margin) × (1 + tarif PPN × porsi PPN masukan; di sini 1,11). Saldo akhir = yang **lebih kecil** dari dua angka:
1. menurut hari: tagihan bulan itu × hari utang kontraktor (45) ÷ hari kalender;
2. batas: saldo utang kontraktor perjanjian itu **akhir bulan lalu** (Januari: saldo pembuka) + tagihan bulan itu, keduanya termasuk PPN.

Karena 45 hari lebih panjang dari satu bulan, angka pertama selalu lebih besar daripada tagihan bulan itu; batas menjaga supaya utang tidak melebihi tagihan yang pernah ada. Contoh Januari rel: angka pertama 8 miliar × 1,11 × 45/31 = 12.890.322.581, batasnya 11,28 miliar + 8,88 miliar = 20,16 miliar, jadi saldonya 12.890.322.581. Contoh Maret jalan tol, bulan pertama konstruksinya: saldo bulan lalu nol dan tagihan 5 miliar × 1,11 = 5,55 miliar, sedangkan angka pertama 8.056.451.613, jadi saldonya 5.550.000.000. Di masukan ini hanya sel itu yang terkena batas; rel dan bandara mengikuti angka pertama di ketiga bulan. Perjanjian tanpa biaya bulan itu bersaldo nol, berapa pun saldo bulan lalunya. Masuk liabilitas modal kerja.
Input: L3.OPS75.HARI_UTANG_KONTRAKTOR (mengisi L2.E5.HARI_BAYAR_KONTRAKTOR; jangan mengisi L2.E5.HARI_BAYAR_KONTRAKTOR).
Saldo awal: L2.E5.UTANG_KONTRAKTOR per perjanjian.

**K-35c Bunga dikapitalisasi.** Per perjanjian = saldo hak konsesi **bulan lalu, seluruhnya** (bukan hanya bagian dalam pembangunan, dan tanpa penambahan bulan itu) × tingkat kapitalisasi setahun ÷ 12, paling banyak sebesar bunga pinjaman bulan itu (jumlah bunga kedua fasilitas, K-70 dan K-71; tanpa bunga sewa). Hanya bandara yang punya tingkat kapitalisasi (9,5%). Contoh Januari: 320 miliar × 9,5% ÷ 12 = 2.533.333.333. Batasnya tidak pernah tercapai di masukan ini. Bunga ini menambah hak konsesi dan mengurangi beban keuangan (K-100); di TB pengurangnya punya akun sendiri, KAPITALISASI_BUNGA (O.2). Piutang konsesi bandara tidak ikut menjadi dasar.
Input: L3.OPS75.TARIF_BUNGA_KAPITAL (mengisi L2.E5.TARIF_KAPITAL; jangan mengisi L2.E5.TARIF_KAPITAL).

**K-35d Hak konsesi.**
- Penambahan hak = bagian takberwujud pendapatan konstruksi (K-35a) + bunga dikapitalisasi (K-35c) + kewajiban pembayaran tetap yang baru diakui bulan itu (K-35h; bandara 10 miliar di Februari).
- Saldo hak = saldo bulan lalu + penambahan − amortisasi (K-35e).
- Contoh Januari bandara: 12,48 miliar × 0,6 + 2.533.333.333 = 10.021.333.333. Rel tidak punya hak karena seluruhnya dijamin.

Saldonya masuk jumlah aset sebagai aset tidak lancar (K-102), tidak masuk aset tetap dan tidak masuk modal kerja. Penambahannya seluruhnya arus kas **investasi** (K-103).
Saldo awal: L2.E5.SALDO_HAK per perjanjian.

**K-35e Amortisasi hak menurut lalu lintas.**
1. Lalu lintas perjanjian = jumlah **terjual ketiga tipe, semua kanal** (K-21), **termasuk m²-hari ruang komersial**, × porsi lalu lintas perjanjian (jalan tol 0,80; rel 0,05; bandara 0,15). Bukan lalu lintas total memo di K-21, dan bukan angka ditagih. Contoh Januari: 2.724.500 × 0,8 = 2.179.600.
2. Porsi amortisasi = lalu lintas perjanjian ÷ sisa lalu lintas proyeksi yang diisi untuk bulan itu, paling besar 1. Sisa lalu lintas **dibaca dari isian tiap bulan**, tidak dihitung dari bulan lalu.
3. Amortisasi = (saldo hak bulan lalu + penambahan hak bulan itu) × porsi amortisasi.

Bila sisa lalu lintas kosong, amortisasi nol. Rel dan bandara kosong di ketiga bulan, jadi **hanya jalan tol** yang diamortisasi, walaupun bandara sudah berpendapatan. Di Maret penambahan hak jalan tol 5,15 miliar ikut diamortisasi penuh sebulan. Porsi garis lurus kosong, jadi amortisasi seluruhnya menurut lalu lintas; sisa bulan masa konsesi hanya dipakai cek akhir masa dan tidak memengaruhi angka. Amortisasi masuk beban pokok dan penyusutan total (K-101).
Input: L3.OPS75.PORSI_LALIN_KONSESI, L3.OPS75.SISA_LALIN_PROYEKSI, L3.OPS75.SISA_BULAN_MASA (mengisi L2.E5.PORSI_LALIN, L2.E5.SISA_LALIN, L2.E5.SISA_BULAN; jangan mengisi ketiganya), L2.E5.PORSI_GARIS_LURUS (kosong).

**K-35f Piutang konsesi dan bunga efektif.**
- Bunga efektif = saldo piutang konsesi **bulan lalu** × suku bunga efektif setahun ÷ 12 (rel dan bandara 9%). Penambahan bulan itu belum berbunga. Contoh Januari rel: 150 miliar × 9% ÷ 12 = 1.125.000.000.
- Saldo = saldo bulan lalu + bagian dijamin pendapatan konstruksi (K-35a) + bunga efektif − pembayaran ketersediaan diterima (rel 5 miliar di Maret).
- Bunga efektif disajikan di **pendapatan (beban) lain-lain**, di atas laba usaha; bukan di pendapatan bersih dan bukan di beban keuangan. Pembayaran ketersediaan hanya mengurangi piutang; bukan pendapatan dan tanpa PPN.
- Saldonya masuk **aset modal kerja** (K-95), jadi seluruh perubahannya arus kas operasi.

Input: L3.OPS75.SUKU_EFEKTIF, L3.OPS75.PEMBAYARAN_KETERSEDIAAN (mengisi L2.E5.TARIF_EFEKTIF dan L2.E5.TERIMA_KETERSEDIAAN; jangan mengisi L2.E5.TARIF_EFEKTIF dan L2.E5.TERIMA_KETERSEDIAAN).
Saldo awal: L2.E5.SALDO_PIUT_KONS per perjanjian.

**K-35g Bagi hasil kepada pemberi konsesi.** Bagi hasil = jumlah pendapatan **neto** keenam kanal (K-16 langkah 1; tarif, aeronautika, sewa, **dan** bagi hasil omzet; **tanpa** konstruksi, kompensasi, dan bunga efektif) × porsi lalu lintas perjanjian (K-35e) × persen bagi hasil (jalan tol 1%, bandara 5%, rel kosong). Dasarnya pendapatan **seluruh usaha** yang dibagi menurut porsi lalu lintas, bukan pendapatan perjanjian itu sendiri. Contoh Januari jalan tol: 40.361.310.000 × 0,8 × 1% = 322.890.480.
- Masuk beban pokok bulan itu. Disetor seluruhnya bulan berikutnya: setoran bulan itu = saldo utang bulan lalu. Jadi saldo utang akhir bulan = bagi hasil bulan itu.
- Tanpa PPN masukan dan tidak masuk akrual atau utang lain-lain. Saldonya masuk liabilitas modal kerja.

Input: L3.OPS75.PERSEN_BAGI_HASIL (mengisi L2.E5.PCT_BAGI; jangan mengisi L2.E5.PCT_BAGI).
Saldo awal: L2.E5.SALDO_UTANG_BAGI per perjanjian.

**K-35h Liabilitas konsesi (pembayaran tetap).**
- Akresi = saldo liabilitas konsesi **bulan lalu** × tingkat akresi setahun ÷ 12 (bandara 8,5%). Kewajiban baru bulan itu belum diakresi.
- Saldo = saldo bulan lalu + kewajiban tetap yang baru diakui (bandara 10 miliar di Februari; nilainya sudah nilai kini) + akresi − pembayaran tetap (bandara 3 miliar di Maret).
- Akresi disajikan di beban keuangan. Kewajiban baru menambah hak konsesi (K-35d), tanpa beban dan tanpa kas. Pembayaran tetap hanya mengurangi liabilitas.

Input: L3.OPS75.KEWAJIBAN_TETAP, L3.OPS75.TARIF_AKRESI, L3.OPS75.BAYAR_TETAP (mengisi L2.E5.KEWAJIBAN_KONSESI, L2.E5.TARIF_AKRESI_LIAB, L2.E5.BAYAR_KONSESI; jangan mengisi ketiganya).
Saldo awal: L2.E5.SALDO_LIAB_KONS per perjanjian.

**K-35i Provisi pemeliharaan besar.**
- Tambahan provisi = estimasi biaya siklus ÷ panjang siklus (bulan): jalan tol 60 miliar ÷ 60 = 1 miliar; bandara 24 miliar ÷ 96 = 250 juta per bulan. Rata, tidak didiskonto dan tidak diindeks. Masuk **beban pokok**. Rel tidak punya siklus, jadi nol.
- Akresi provisi = saldo provisi **bulan lalu** × tingkat diskonto setahun ÷ 12 (8%). Masuk **beban keuangan**.
- Pekerjaan pemeliharaan besar yang dibayar (jalan tol 6 miliar di Februari) mengurangi provisi. Bukan beban. Ia kena PPN masukan (K-81) dan tidak menimbulkan utang.
- Saldo = saldo bulan lalu + tambahan + akresi − pekerjaan dibayar. Masuk liabilitas modal kerja.

Provisi umum lapis umum (K-67) adalah saldo lain.
Input: L3.OPS75.ESTIMASI_BESAR, L3.OPS75.SIKLUS_PEML, L3.OPS75.DISKONTO_PEML, L3.OPS75.PEKERJAAN_BESAR (mengisi L2.E5.ESTIMASI_PEML, L2.E5.SIKLUS_BULAN, L2.E5.DISKONTO_PROVISI, L2.E5.PAKAI_PROVISI; jangan mengisi keempatnya).
Saldo awal: L2.E5.SALDO_PROVISI per perjanjian.

**K-35j Kompensasi dan subsidi.** Klaim yang diakui bulan itu (rel 1,5 miliar setiap bulan; jalan tol 2 miliar di Februari) menjadi pendapatan kanal `pemberi konsesi` (porsi kanal 1) dan masuk pendapatan bersih (K-16), tanpa PPN. Saldo piutang kompensasi = saldo bulan lalu + klaim − kas diterima (rel 3 miliar di Maret). Tanpa bunga dan tanpa cadangan kerugian. Masuk aset modal kerja, bukan piutang usaha.
Input: L3.OPS75.KLAIM_KOMP, L3.OPS75.PORSI_KANAL_KOMPENSASI, L3.OPS75.TERIMA_KOMP (mengisi L2.E5.KLAIM_KOMPENSASI, L2.E5.PORSI_KANAL_KOMP, L2.E5.TERIMA_KOMPENSASI; jangan mengisi ketiganya).
Saldo awal: L2.E5.SALDO_PIUT_KOMP per perjanjian.

**K-35k Denda pelayanan.** Hari pelanggaran × denda per hari (jalan tol 3 hari × 25 juta = 75 juta di Februari). Dibayar tunai bulan itu, tanpa PPN dan tanpa utang. Disajikan sebagai pengurang di **pendapatan (beban) lain-lain**, bukan di beban pokok.
Input: L3.OPS75.HARI_LANGGAR, L3.OPS75.DENDA_PER_HARI (mengisi L2.E5.HARI_PELANGGARAN dan L2.E5.DENDA_HARI; jangan mengisi L2.E5.HARI_PELANGGARAN dan L2.E5.DENDA_HARI).

**K-35l Biaya layanan pembayaran.** Per kanal = pendapatan neto **kapasitas** kanal itu (jumlah ketiga tipe, K-14; sesudah potongan dan transaksi tak terbayar, tanpa PPN) × persen biaya penerbit (hanya uang elektronik, 1%). Masuk **beban pokok**. Ia juga masuk biaya operasi tunai (K-38), sehingga ikut akrual, PPN masukan, dan utang lain-lain. Tidak dibagi ke tipe.
Input: L3.OPS75.PERSEN_BIAYA_PENERBIT (mengisi L2.E5.PCT_BIAYA_BAYAR; jangan mengisi L2.E5.PCT_BIAYA_BAYAR).

**K-35m Ringkasan tempat penyajian pos konsesi.**

| Pos | Laba rugi | Neraca | Arus kas |
|---|---|---|---|
| Pendapatan konstruksi | pendapatan bersih | piutang konsesi (dijamin) dan hak konsesi (sisanya) | dijamin: operasi (−); sisanya: investasi (−) |
| Biaya konstruksi | beban pokok | utang kontraktor | operasi |
| Bunga dikapitalisasi | mengurangi beban keuangan | hak konsesi | investasi (−) |
| Amortisasi hak | beban pokok | mengurangi hak | nonkas, ditambahkan kembali di operasi |
| Bunga efektif | pendapatan lain-lain | piutang konsesi | operasi, lewat perubahan piutang |
| Pembayaran ketersediaan | – | mengurangi piutang konsesi | operasi (+) |
| Bagi hasil | beban pokok | utang bagi hasil | operasi, saat disetor |
| Kewajiban tetap baru | – | hak dan liabilitas konsesi | investasi (−) dan operasi (+), saling meniadakan |
| Akresi liabilitas dan provisi | beban keuangan | liabilitas konsesi; provisi | nonkas, lewat kenaikan liabilitas |
| Tambahan provisi | beban pokok | provisi | nonkas, lewat kenaikan liabilitas |
| Pekerjaan pemeliharaan besar; pembayaran tetap | – | mengurangi provisi; mengurangi liabilitas | operasi (−) |
| Kompensasi | pendapatan bersih | piutang kompensasi | operasi, saat diterima |
| Denda | beban lain-lain | – | operasi (−) |
| Biaya layanan pembayaran | beban pokok | akrual dan utang lain-lain | operasi |

### E.3 Beban pokok penjualan

**K-36 Varians biaya operasi.** Pada bulan BP varians nol.
Input: L2.E5.BIAYA_OPS_GL, L2.E5.PAKAI_GL, L2.E5.PDPT_GL (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah dari:
1. beban pokok ketiga tipe (K-34);
2. beban kapasitas menganggur (K-31);
3. biaya konstruksi (K-35a), amortisasi hak (K-35e), bagi hasil kepada pemberi konsesi (K-35g), dan tambahan provisi (K-35i), ketiga perjanjian;
4. biaya layanan pembayaran (K-35l).

**Tidak** termasuk: akresi liabilitas dan akresi provisi (beban keuangan), denda (lain-lain), komisi (beban penjualan), dan varians (nol).

**K-38 Biaya operasi tunai engine.** Istilah ini dipakai di K-66, K-81, dan K-92. Isinya: pool 4 sampai 10, **termasuk** bagian mengikuti kegiatan pool 4 sampai 6 (K-29a), + energi langsung ketiga tipe (K-28) + **biaya layanan pembayaran** (K-35l). **Tidak** termasuk pool 1 sampai 3, upah langsung, pembelian material, biaya konstruksi, bagi hasil, tambahan provisi, pekerjaan pemeliharaan besar, dan denda.

---

