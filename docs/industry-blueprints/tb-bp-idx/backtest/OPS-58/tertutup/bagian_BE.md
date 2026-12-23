## B. Penjualan, pendapatan, mobilisasi di muka, dan aset kontrak

**K-10 Pendapatan kotor tarif harian.** Per kelas rig × kode tagih = hari rig **terjual** (K-21; sama dengan yang ditagih, K-22) × tarif harian × (1 + skenario harga). Hari pindah juga ditagih di sini dengan tarif pindah dan **seluruhnya** diakui pada bulan hari pindahnya, termasuk bagian yang uangnya diterima di muka (K-18). Tarif tidak diindeks dan sudah dalam rupiah. Contoh Januari: rig darat operasi 88 × 100 juta = 8,8 miliar.
Input: L3.OPS58.TARIF_HARIAN (mengisi L2.E5.TARIF; jangan mengisi L2.E5.TARIF).

**K-11 Potongan henti kontraktor.** Potongan = pendapatan kotor kelas rig itu untuk **`tarif operasi` saja** × porsi jam henti kontraktor kelas itu (rig darat 3%, 2%, 4%; rig lepas pantai 2%). Kode siaga dan kode pindah tidak dipotong. Mengurangi pendapatan. Layanan (K-15) tidak dipotong. Porsi jam henti ini tidak mengurangi hari rig terjual dan tidak mengurangi kapasitas.
Input: L3.OPS58.NPT_KONTRAKTOR (mengisi L2.E5.DISKON_PCT untuk tarif operasi; sel lain kosong. Jangan mengisi L2.E5.DISKON_PCT).

**K-12 Tagihan disengketakan (pembatas pendapatan).** Per kelas rig × kode tagih = (pendapatan kotor − potongan) × porsi disengketakan. Hanya dua sel terisi: rig darat × operasi 1%, dan rig lepas pantai × siaga 5%. Bagian ini **tidak diakui** sebagai pendapatan; tidak dicatat sebagai liabilitas, dan tidak pernah diakui kembali di bulan berikut. Di engine pos ini disebut klaim.
Input: L3.OPS58.SENGKETA_PCT (mengisi L2.E5.KLAIM_PCT; jangan mengisi L2.E5.KLAIM_PCT).

**K-13 Beban penjualan khusus.** Nominal per kode tagih per bulan, tidak diindeks (di masukan hanya kode operasi: 60, 60, 75 juta, jaminan penawaran). Disajikan di beban penjualan (K-44), kena PPN masukan (K-81), dan masuk utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L2.E5.BEBAN_JUAL_LAIN.

**K-14 Pendapatan neto kapasitas.** Per kelas rig × kode tagih = pendapatan kotor − potongan − tagihan disengketakan. Tanpa layanan.

**K-15 Layanan.** Pendapatan per lini × kode tagih = volume layanan (K-23) × tarif layanan neto × (1 + skenario harga). Tarif layanan neto = tarif kontrak lini itu untuk kode tagih itu × (1 − porsi layanan ditolak operator lini itu). Porsi ditolak: crew dan katering 1%, sub-kontrak 4%, mobilisasi diamortisasi kosong.

| Lini | Tarif kontrak | Kode tagih yang punya tarif |
|---|---|---|
| layanan tambahan crew dan katering | 6 juta | ketiga kode |
| sub-kontrak dan sewa alat diteruskan | 25 juta | operasi saja |
| mobilisasi diamortisasi | 4 juta | operasi dan siaga |

Volume pada sel tanpa tarif menghasilkan pendapatan **nol**, tetapi volumenya tetap ada dan tetap memakai bahan (K-24). Layanan ditolak mengurangi pendapatan lewat tarif, bukan beban. Tidak ada potongan henti, sengketa, dan indeks atas layanan. Tarif sama untuk kedua kelas rig.
Input: L3.OPS58.TARIF_LAYANAN_KONTRAK, L3.OPS58.LAYANAN_DITOLAK_PCT (hasilnya mengisi L2.E5.TARIF_LAYANAN; jangan mengisi L2.E5.TARIF_LAYANAN).

**K-16 Pendapatan neto per kode tagih dan pendapatan total.** Pendapatan neto kode tagih = jumlah pendapatan neto kapasitas kedua kelas rig (K-14) + jumlah pendapatan ketiga lini layanan (K-15) − amortisasi insentif kontrak (nol, K-17). Mobilisasi diterima di muka **tidak** ditambahkan atau dikurangkan. Dasar piutang (K-90) dan dasar PPN keluaran (K-80) berangkat dari angka ini dan disesuaikan dengan mobilisasi di muka (K-18).
Pendapatan bersih di laporan = jumlah ketiga kode tagih. Tidak ada penjualan produk sampingan dan tidak ada pelanggan internal.
Input: L2.E5.PORSI_INTERNAL (kosong).

**K-17 Blok yang tidak dipakai bisnis ini.** Semuanya netral (input kosong, tidak menghasilkan angka): pungutan atas nama pihak ketiga; pendapatan sewa garis lurus di atas tagihan; insentif kontrak yang ditangguhkan; properti investasi yang dikelola engine; seluruh blok konsesi (konstruksi, hak dan piutang konsesi, bagi hasil, liabilitas konsesi, provisi pemeliharaan besar, kompensasi, denda pelayanan, biaya layanan pembayaran); dan seluruh blok konten tayang. Dimensi perjanjian konsesi dan judul konten tidak diberi anggota. Untuk kelengkapan, bila konstruksi konsesi hidup, saldo utang kontraktor akhir bulan = yang lebih kecil antara (a) saldo akhir bulan lalu + biaya konstruksi bulan itu termasuk PPN, dan (b) biaya konstruksi bulan itu termasuk PPN × hari bayar kontraktor ÷ hari kalender; "termasuk PPN" di sini berarti × (1 + tarif PPN × porsi PPN masukan). Bunga pinjaman yang dikapitalisasi ke hak konsesi mengurangi beban keuangan, dan di TB dicatat di akun `KAPITALISASI_BUNGA` (O.2). Di masukan ini keduanya nol.
Input (semuanya kosong): L2.E5.PUNGUT_PCT, L2.E5.TARIF_SELISIH, L2.E5.INSENTIF_BAYAR, L2.E5.MASA_INSENTIF, L2.E5.CAPEX_PROPERTI, L2.E5.KONSESI, L2.E5.MODE_KONSESI, L2.E5.PORSI_DIJAMIN, L2.E5.BIAYA_KONSTRUKSI, L2.E5.MARGIN_KONSTRUKSI, L2.E5.PORSI_KANAL_KONSTR, L2.E5.HARI_BAYAR_KONTRAKTOR, L2.E5.TARIF_KAPITAL, L2.E5.KEWAJIBAN_KONSESI, L2.E5.PORSI_LALIN, L2.E5.SISA_LALIN, L2.E5.SISA_BULAN, L2.E5.PORSI_GARIS_LURUS, L2.E5.TARIF_EFEKTIF, L2.E5.TERIMA_KETERSEDIAAN, L2.E5.PCT_BAGI, L2.E5.TARIF_AKRESI_LIAB, L2.E5.BAYAR_KONSESI, L2.E5.ESTIMASI_PEML, L2.E5.SIKLUS_BULAN, L2.E5.DISKONTO_PROVISI, L2.E5.PAKAI_PROVISI, L2.E5.KLAIM_KOMPENSASI, L2.E5.PORSI_KANAL_KOMP, L2.E5.TERIMA_KOMPENSASI, L2.E5.HARI_PELANGGARAN, L2.E5.DENDA_HARI, L2.E5.PCT_BIAYA_BAYAR, L2.E5.JUDUL, L2.E5.KAP_KONTEN, L2.E5.TAYANG, L2.E5.SISA_TAYANG, L2.E5.NILAI_PULIH.

**K-18 Mobilisasi diterima di muka.** Hanya kode pindah.
- Diterima di muka bulan itu = 60% × pendapatan kotor kode pindah **bulan itu juga**, kedua kelas rig (K-10; sesudah pembatasan kapasitas). Januari 624 juta, Februari 576 juta.
- Penerimaan menambah kas dan liabilitas "pendapatan diterima di muka". Ia **tidak menambah dan tidak menunda pendapatan**: pendapatan hari pindah sudah diakui penuh di K-10.
- Setiap penerimaan dibagi rata selama 3 bulan, **mulai bulan penerimaan itu sendiri**. Jumlah bagian semua penerimaan sejak Januari 2027 yang masanya masih berjalan disebut **mobilisasi di muka yang diperhitungkan** bulan itu: Januari ⅓ penerimaan Januari (208 juta); Februari ⅓ dari dua penerimaan; Maret ⅓ dari ketiga penerimaan.
- Saldo = saldo bulan lalu + diterima − diperhitungkan. **Saldo pembuka 400 juta tidak pernah ikut diperhitungkan**; ia tetap menempel di saldo.
- Yang diperhitungkan mengurangi dasar piutang kode pindah (K-90) dan dasar PPN keluaran; penerimaan bulan itu menambah dasar PPN keluaran (K-80). Saldonya masuk liabilitas modal kerja (K-96).

Lini layanan `mobilisasi diamortisasi` (K-15) tidak berhubungan dengan saldo ini.
Input: L3.OPS58.PORSI_MOBILISASI_MUKA (hasilnya mengisi L2.E5.TERIMA_MUKA), L3.OPS58.MASA_MOBILISASI (mengisi L2.E5.MASA_MUKA). Jangan mengisi L2.E5.TERIMA_MUKA dan L2.E5.MASA_MUKA.
Saldo awal: L2.E5.SALDO_MUKA per kode tagih.

**K-19 Uang jaminan pelanggan.** Tidak dipakai: penerimaan, pengembalian, pemotongan, dan saldo pembuka kosong atau nol, jadi saldonya nol dan tidak ada yang masuk pendapatan lain-lain.
Input: L2.E5.DEPOSIT_TERIMA, L2.E5.DEPOSIT_KEMBALI, L2.E5.DEPOSIT_POTONG (semuanya kosong).
Saldo awal: L2.E5.SALDO_DEPOSIT per kode tagih (nol).

**K-19a Aset kontrak (pendapatan masih harus ditagih).** Saldo per kode tagih = pendapatan neto **kapasitas** kode tagih itu bulan itu (jumlah kedua kelas rig, K-14; **tanpa** layanan) × hari belum bernota (operasi 12, siaga 12, pindah 8) ÷ hari kalender. Dihitung ulang setiap bulan, tanpa PPN, dan **tidak mengurangi** piutang usaha (K-90). Kode pindah dihitung dari pendapatan penuhnya, tanpa dikurangi mobilisasi di muka. Masuk aset modal kerja (K-95).
Input: L3.OPS58.HARI_BELUM_BERNOTA (mengisi L2.E5.HARI_BELUM_TAGIH; jangan mengisi L2.E5.HARI_BELUM_TAGIH).
Saldo awal: L2.E5.ASET_KONTRAK per kode tagih.

---

## C. Kapasitas, permintaan, dan volume

**K-20 Kapasitas per kelas rig.**
1. Rig tersedia = rig dimiliki (4 darat, 1 lepas pantai) − rig dalam perawatan besar atau sertifikasi ulang (1 rig darat di Februari).
2. Hari jual = hari kalender − hari henti inspeksi kelas itu (darat 2 hari di Januari; lepas pantai 3 hari di Maret). Hari henti berlaku untuk **setiap** rig di kelas itu: 2 hari × 4 rig = 8 hari rig hilang.
3. Kapasitas (hari rig) = rig tersedia × hari jual × hari rig per rig per hari (1).

Hasilnya: rig darat 116, 84, 124; rig lepas pantai 31, 28, 28.
Luas per rig **kosong**, jadi luas tersedia nol di kedua kelas; akibatnya di K-31.
Input: L3.OPS58.RIG_DIMILIKI, L3.OPS58.RIG_PERAWATAN_BESAR, L3.OPS58.HARI_HENTI_INSPEKSI, L3.OPS58.HARI_RIG_PER_HARI (berurutan mengisi L2.E5.UNIT_FISIK, L2.E5.UNIT_TUTUP, L2.E5.HARI_TUTUP, L2.E5.PUTARAN; jangan mengisi keempatnya), L2.E5.LUAS_UNIT (kosong).

**K-21 Permintaan, terjual, ditolak, utilisasi.** Permintaan per kelas rig × kode tagih = hari rig diminta × (1 + skenario volume).
- Bila jumlah permintaan ketiga kode tagih untuk suatu kelas tidak melebihi kapasitas kelas itu, terjual = permintaan.
- Bila melebihi, permintaan dipenuhi **pro rata**: terjual per kode tagih = permintaan kode itu × kapasitas kelas ÷ jumlah permintaan kelas. Tidak dibulatkan. Di masukan ini terjadi pada rig darat di Maret: 129 diminta, 124 terjual (operasi 105 × 124 ÷ 129, dan seterusnya), 5 ditolak.
- Ditolak = permintaan − terjual.
- Utilisasi kelas = jumlah terjual kelas ÷ kapasitas kelas. Hari siaga dan hari pindah ikut dihitung terpakai.
- Utilisasi total = jumlah terjual kedua kelas ÷ jumlah kapasitas kedua kelas; satu hari rig darat dan satu hari rig lepas pantai berbobot sama. Hasilnya 139 ÷ 147, 83 ÷ 112, dan 151 ÷ 152.

Input: L3.OPS58.HARI_RIG_DIMINTA (mengisi L2.E5.PERMINTAAN; jangan mengisi L2.E5.PERMINTAAN).

**K-21a Hari kontrak tersisa (pembanding).** Sisa hari kontrak per kelas rig dipakai untuk backlog dan satu cek (bagian O). Ia **tidak** membatasi hari rig terjual dan tidak menghasilkan angka laporan.
Input: L3.OPS58.HARI_KONTRAK_SISA.

**K-22 Hari rig ditagih.** Ditagih = yang lebih besar antara terjual dan minimum tagihan. Minimum kosong, jadi ditagih selalu sama dengan terjual.
Input: L2.E5.MIN_TAGIH (kosong).

**K-22a Shift tambahan.** Engine ini tidak punya blok shift cadangan. Tidak ada biaya berjenjang karena shift.

**K-23 Volume layanan.** Per lini × kode tagih = jumlah atas kedua kelas rig dari (hari rig **terjual** kelas × kode tagih itu × satuan layanan per hari rig). Satuan per hari rig: crew dan katering 1 dan 1; sub-kontrak 0,3 (darat) dan 0,5 (lepas pantai); mobilisasi diamortisasi 1 dan 1. Berlaku untuk **ketiga** kode tagih, juga yang tidak punya tarif. Volume lini = jumlah ketiga kode tagih. Contoh Januari sub-kontrak: operasi 39,4; siaga 5,1; pindah 3,4; jumlah 47,9.
Input: L3.OPS58.LAYANAN_PER_HARI_RIG (mengisi L2.E5.INTENSITAS; jangan mengisi L2.E5.INTENSITAS).

**K-23a Jam orang dan jam alat.**
- Jam orang kelas = jumlah terjual kelas (ketiga kode tagih) × jam crew per hari rig (144 darat; 400 lepas pantai).
- Jam alat kelas = jumlah terjual kelas × jam operasi rig per hari rig (20 darat; 22 lepas pantai).

Keduanya hanya dasar alokasi (K-32, K-33) dan dasar tarif pool (K-29a). Kebutuhan crew (jam orang ÷ (8 jam × hari kerja)), jumlah pekerja harian, dan jam orang tersedia hanya pembanding; tidak memengaruhi laporan.
Input: L3.OPS58.JAM_ORANG_RIG, L3.OPS58.JAM_ALAT_RIG (mengisi L2.E5.JAM_ORANG_UNIT dan L2.E5.JAM_ALAT_UNIT; jangan mengisi keduanya), L2.E5.JAM_ORANG_HARI, L2.E5.HC_HARIAN.

---

## D. Bahan

**K-24 Pemakaian bahan.** Dua jalur:
- menurut hari rig: jumlah hari rig **terjual** kelas (ketiga kode tagih, termasuk siaga dan pindah) × pemakaian per hari rig;
- menurut layanan: `jasa sub-kontrak dan sewa alat` = volume lini sub-kontrak **ketiga** kode tagih (K-23) × 1.

| Bahan | Rig darat per hari rig | Rig lepas pantai per hari rig |
|---|---|---|
| BBM (liter) | 1.000 | 3.000 |
| lumpur dan bahan kimia pengeboran | 1 | 2 |
| mata bor | 0,04 | 0,06 |
| suku cadang dan bahan perawatan | 0,5 | 1 |

Jadi hari siaga dan pindah menimbulkan biaya sub-kontrak walaupun tidak menghasilkan pendapatan sub-kontrak (K-15).
Input: L3.OPS58.PAKAI_BAHAN_HARI_RIG, L3.OPS58.PAKAI_BAHAN_LAYANAN (mengisi L2.E5.RESEP_UNIT dan L2.E5.RESEP_LAYANAN; jangan mengisi keduanya).

**K-26 Pembelian bahan.** Per bahan:
- Target stok akhir = pemakaian bulan berikut (K-03) × hari stok bahan ÷ hari kalender **bulan itu**. Hari stok: BBM 7, lumpur 20, mata bor 45, suku cadang 60, jasa sub-kontrak kosong (nol).
- Pembelian (satuan) = pemakaian bulan itu + target stok akhir − stok bulan lalu, minimal nol.
- Stok akhir = stok bulan lalu + pembelian − pemakaian.
- Pembelian (Rp) = pembelian satuan × harga bahan bulan itu.

Harga bahan = (harga rupiah + harga dolar × kurs bulan itu) × (1 + skenario bahan). Tiap bahan mengisi salah satu saja: mata bor 10.000 USD (jadi 160, 161,5, dan 163 juta rupiah); empat bahan lain dalam rupiah (BBM 13.500 lalu 13.800 mulai Februari). Tanpa PPN dan tidak diindeks inflasi. Jasa sub-kontrak tidak punya stok: pembelian = pemakaian.
Input: L3.OPS58.HARGA_BAHAN_RP (mengisi L2.E5.HARGA_LOKAL), L3.OPS58.HARGA_BAHAN_USD (mengisi L2.E5.HARGA_USD), L3.OPS58.HARI_STOK_BAHAN (mengisi L2.E5.DIO_BAHAN). Jangan mengisi ketiga baris engine itu.
Saldo awal: L2.E5.STOK_UNIT per bahan.

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp bulan lalu + pembelian Rp) ÷ (stok bulan lalu + pembelian satuan). Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo bulan lalu + pembelian Rp − pemakaian Rp. Empat bahan pertama menjadi biaya bahan kelas rig pemakainya; jasa sub-kontrak menjadi biaya bahan lini sub-kontrak.
Saldo awal: L2.E5.SALDO_BAHAN per bahan.

**K-28 Energi langsung.** Kosong di paket ini: **nol**. BBM rig diperlakukan sebagai bahan dengan persediaan (K-24), bukan energi. Listrik ada di pool 4.
Input: L2.E5.ENERGI_UNIT, L2.E5.ENERGI_UNIT_Q, L2.E5.HARGA_ENERGI (semuanya kosong).

---

## E. Upah langsung, overhead operasi, dan beban pokok

**K-29 Pool overhead operasi.** Sepuluh pool, dengan sifat dan basis alokasi:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | SEMI | jam orang |
| 2 | Staf operasi | Biaya SDM kelompok STAF_PABRIK | TETAP | jam orang |
| 3 | Penyusutan aset operasi | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK (kedua rig, perawatan besar, kamp sewa) | TETAP | jam alat |
| 4 | Listrik fasilitas | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam alat |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | hari rig terjual |
| 6 | Pemeliharaan peralatan | Bagian dasar: perawatan rutin rig × indeks inflasi | SEMI | jam alat |
| 7 | Pemeliharaan bangunan | **Biaya mobilisasi** dan penyiapan lokasi × indeks inflasi | TETAP | luas tersedia (**nol**) |
| 8 | Kebersihan dan keamanan | Akomodasi crew, keamanan, kebersihan lokasi × indeks inflasi | TETAP | luas tersedia (**nol**) |
| 9 | Keselamatan dan mutu | Inspeksi dan sertifikasi × indeks inflasi | TETAP | hari rig terjual |
| 10 | Asuransi operasi | Asuransi rig × indeks inflasi | TETAP | jam alat |

Porsi biaya bersama engine = 1 karena paket hanya berisi satu engine. Porsi ini dikalikan ke pool 1, 2, 3, dan ke upah langsung (K-33). Biaya mobilisasi dibebankan pada bulan terjadinya, tidak ditangguhkan. Suku cadang (K-24) dan perawatan besar yang dikapitalisasi (K-61) **tidak** masuk pool 6. Asuransi rig diperlakukan sebagai biaya tunai bulan itu, terpisah dari biaya dibayar di muka (K-65).
Input: L2.E5.POOL_LISTRIK_DASAR, L2.E5.POOL_AIR_DASAR (diisi langsung), L3.OPS58.PEML_RIG_RUTIN (mengisi L2.E5.POOL_PEML_ALAT_DASAR), L3.OPS58.BIAYA_MOBILISASI (mengisi L2.E5.POOL_PEML_BANG_DASAR), L3.OPS58.CAMP_KEAMANAN (mengisi L2.E5.POOL_KEBERSIHAN_DASAR), L3.OPS58.INSPEKSI_SERTIFIKASI (mengisi L2.E5.POOL_MUTU_DASAR), L3.OPS58.ASURANSI_RIG (mengisi L2.E5.POOL_ASURANSI_DASAR), L3.OPS58.PORSI_BERSAMA_RIG (mengisi L2.E5.PORSI_BERSAMA). Jangan mengisi baris engine yang diisi lapis khusus.

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per satuan basis alokasinya, pada harga awal. Basisnya **berbeda antarpool**:
- pool 4 (listrik fasilitas): 30.000 × jumlah jam alat kedua kelas (K-23a) × indeks inflasi × (1 + skenario energi);
- pool 5 (air dan utilitas): 400.000 × jumlah hari rig terjual kedua kelas (K-21) × indeks inflasi;
- pool 6 (pemeliharaan peralatan): 150.000 × jumlah jam alat kedua kelas × indeks inflasi.

Perlakuannya:
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk akrual (K-66), dasar PPN masukan (K-81), dan utang lain-lain (K-92).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke kelas rig menurut porsi basis pool asalnya: pool 4 dan 6 menurut jam alat, pool 5 menurut hari rig terjual. Tanpa faktor serap. Ia menambah overhead per kelas rig (K-32 langkah 5).

Input: L2.E5.POOL_LISTRIK_TARIF, L2.E5.POOL_AIR_TARIF, L2.E5.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu (pool 1: 10%, pool 4: 50%, pool 5: 60%, pool 6: 40%). Sisanya bagian tetap. Pool lain tidak punya porsi variabel, jadi seluruhnya tetap.
Input: L2.E5.POOL_VAR_PCT.

**K-31 Utilisasi normal dan beban kapasitas menganggur.** Faktor serap = utilisasi total (K-21) ÷ utilisasi normal (0,85), paling besar 1. Hasilnya 1 di Januari dan Maret, dan (83 ÷ 112) ÷ 0,85 di Februari. Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap.
Beban kapasitas menganggur = jumlah dua hal, langsung menjadi beban pokok bulan itu dan tidak dibebankan ke kelas rig:
1. bagian tetap kesepuluh pool yang tidak terserap;
2. untuk pool yang **jumlah basisnya nol**: juga bagian variabel dan bagian terserapnya. Di masukan ini itu pool 7 dan pool 8, karena luas kosong (K-20).

Akibatnya pool 7 dan pool 8 masuk **seluruhnya** ke beban ini di semua bulan, apa pun faktor serapnya. Jadi beban kapasitas menganggur = pool 7 + pool 8 + (1 − faktor serap) × bagian tetap delapan pool lain. Januari 732.920.000 dan Maret 789.396.706,80 seluruhnya dari pool 7 dan 8 walaupun rig hampir penuh; Februari sekitar 1,15 miliar.
Input: L3.OPS58.UTIL_NORMAL (mengisi L2.E5.OKUPANSI_NORMAL; jangan mengisi L2.E5.OKUPANSI_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) pool 1–6, 9, dan 10 **langsung** ke kelas rig menurut porsi basis kelas itu terhadap jumlah basis kedua kelas: jam orang atau jam alat (K-23a), atau hari rig terjual (K-21). Pool 7 dan 8 tidak dialokasikan (nol ke kedua kelas).
5. Tambahkan bagian mengikuti kegiatan per kelas rig (K-29a). Hasilnya overhead per kelas rig.

Tidak ada alokasi bertahap antarpool. Lini layanan tidak menerima alokasi pool.

**K-33 Upah langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan dan lembur, THR, bonus, BPJS; upah harian nol) × porsi biaya bersama dialokasikan ke kelas rig menurut porsi jam orang kelas terhadap jumlah jam orang kedua kelas. Tidak terkena faktor serap: crew yang menganggur di Februari tetap dibebankan ke kelas rig, bukan ke beban kapasitas menganggur. Lini layanan tidak menerima upah langsung.

**K-34 Beban pokok per kelas rig dan per layanan.**
- Per kelas rig = biaya empat bahan kelas itu (K-27) + upah langsung kelas (K-33) + energi langsung (nol) + overhead kelas (K-32).
- Per lini layanan = biaya bahan lini itu (K-27): hanya jasa sub-kontrak. Crew dan katering serta mobilisasi diamortisasi nol.

Seluruh biaya operasi bulan itu menjadi beban pokok bulan itu. Persediaan hanya bahan.

**K-36 Varians biaya operasi.** Pada bulan BP varians nol.
Input: L2.E5.BIAYA_OPS_GL, L2.E5.PAKAI_GL, L2.E5.PDPT_GL (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok kedua kelas rig + jumlah beban pokok ketiga lini layanan + beban kapasitas menganggur (K-31) + varians (nol) + pos blok yang tidak dipakai (nol, K-17).

**K-38 Biaya operasi tunai engine.** Istilah ini dipakai di K-66, K-81, dan K-92. Isinya: pool 4 sampai 10, **termasuk** bagian mengikuti kegiatan pool 4–6 (K-29a) dan termasuk pool 7 dan 8 secara penuh. **Tidak** termasuk pool 1 sampai 3 (SDM dan penyusutan), upah langsung, dan pembelian bahan (termasuk BBM dan jasa sub-kontrak).
