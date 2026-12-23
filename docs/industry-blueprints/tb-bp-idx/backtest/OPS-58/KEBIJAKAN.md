# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-58 (jasa pengeboran per hari rig: rig darat dan rig lepas pantai, dengan layanan crew dan katering, sub-kontrak yang diteruskan, serta mobilisasi)

Paket: lapis 1 umum, engine E5 (penjualan kapasitas per satuan waktu: unit tersedia, okupansi, tarif, layanan tambahan), lapis khusus OPS-58 (hari rig per kode tagih, potongan henti kontraktor, tagihan disengketakan, layanan ditolak operator, mobilisasi diterima di muka, bahan rupiah dan dolar, biaya pool rig). Satu engine, tanpa eliminasi antar-engine.
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N adalah kebijakan lapis umum; yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, jadi jangan menyalin hitungan paket lain untuk nomor itu tanpa membaca ulang. Bagian B sampai E khusus engine E5 dan lapis khusus OPS-58. Urutan hitung yang aman: C (kapasitas dan volume), B (pendapatan, mobilisasi di muka, aset kontrak), D (bahan), H (SDM), I dan J (aset, sewa), E (pool dan beban pokok), lalu F, G, dan K sampai N.

Istilah tetap di dokumen ini:
- **kelas rig** = sumber daya yang dijual: `rig darat`, `rig lepas pantai` ("tipe" di engine);
- **hari rig** = satu rig selama satu hari; satuan jual untuk kedua kelas;
- **kode tagih** = `tarif operasi`, `tarif siaga`, `tarif pindah dan mobilisasi` (selanjutnya "kode pindah"). Kode tagih menempati dimensi "kanal" di lapis umum: piutang, PPN, dan aset kontrak dihitung per kode tagih, bukan per pelanggan;
- **operator** = pelanggan yang menyewa rig;
- **lini layanan** = `layanan tambahan crew dan katering`, `sub-kontrak dan sewa alat diteruskan`, `mobilisasi diamortisasi`;
- **mobilisasi** muncul di tiga tempat yang berbeda: tagihan hari pindah (K-10, kode pindah), lini layanan `mobilisasi diamortisasi` per hari rig (K-15), dan **biaya** mobilisasi (pool 7, K-29).

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan jual adalah hari rig; satuan layanan mengikuti lini masing-masing; bahan dalam satuan masing-masing (BBM dalam liter). Tidak ada pembulatan di langkah antara: hari rig, satuan layanan, mata bor, dan stok boleh pecahan. Hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif harian, tarif layanan, dan harga bahan adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, aset kontrak, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03† Nilai bulan berikut di bulan terakhir.** Target stok bahan (K-26) memakai pemakaian bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Pengecualian: batas upah BPJS yang kosong berarti tanpa batas (K-55), dan sisa masa saldo pembuka biaya dibayar di muka yang kosong berarti sama dengan masa manfaat (K-65). Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral). Isian berperiode menimpa isian `*` untuk bulan itu saja.

**K-05† Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (di masukan: 6, 5, 5). Di engine ini hari kerja hanya dipakai pembanding kebutuhan crew (K-23a); kapasitas memakai hari kalender dikurangi hari henti inspeksi (K-20) dan semua saldo berbasis hari memakai hari kalender.
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians beban pokok dan semua pembanding aktual tidak menambah angka apa pun pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya (inflasi 0,4%, 0,3%, 0,5%; kenaikan upah 4% di Februari). Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi indeks upah 1 di Januari, dan 1,04 di Februari dan Maret. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead operasi tunai (pool 4 sampai 10) dan ketiga tarif pool (K-29, K-29a).
- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam harian (K-52; tidak menghasilkan angka di masukan ini).
- Tidak diindeks (nilai nominal bulan itu): tarif harian, tarif layanan, harga kelima bahan (rupiah maupun dolar), beban penjualan khusus, listing, biaya bersama, sewa, angsuran, dan pos lain yang diisi per bulan.

Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong (di masukan ini kosong). Bila diisi, faktor (1 + persen skenario) dikalikan ke: hari rig diminta (SKEN_VOL); tarif harian dan tarif layanan (SKEN_HARGA); harga bahan (SKEN_BAHAN); pool listrik fasilitas, bagian dasar dan bagian bertarif (SKEN_ENERGI); dasar upah bulanan dan tarif jam harian (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Kurs diisi 16.000, 16.150, dan 16.300 rupiah per USD (Jan, Feb, Mar) dan di masukan ini hanya dipakai untuk **harga beli mata bor**: harga dolar × kurs bulan pembelian (K-26). BBM, tarif harian, dan pos lain sudah dalam rupiah. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas diisi; semuanya kosong, jadi laba selisih kurs nol. Utang usaha atas mata bor juga tidak direvaluasi.
Input: L1.1.KURS, L3.OPS58.HARGA_BAHAN_USD (mengisi L2.E5.HARGA_USD; jangan mengisi L2.E5.HARGA_USD), L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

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

## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Hari rig terjual per kode tagih × ongkos kirim per unit. Ongkosnya kosong, jadi pos ini **nol**.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Pendapatan neto kode tagih (K-16) × persen komisi. Persennya kosong untuk ketiga kode tagih, jadi komisi **nol**.
Input: L1.8.KOMISI_PCT (kosong).

**K-42† Promosi.** Dasar promosi × indeks inflasi (dasar 40 juta per bulan). Kena PPN masukan dan masuk utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per kode tagih per bulan, tidak diindeks (di masukan hanya `tarif operasi`, 180 juta di Februari, misalnya biaya mengikuti tender). Kena PPN masukan dan masuk utang lain-lain, tidak masuk akrual.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman lapis umum (nol) + komisi (nol) + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (di masukan hanya kendaraan operasional, Januari dan Februari) + beban kerugian piutang (K-90; boleh negatif) + beban penjualan khusus engine (K-13).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-operasi, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini satu departemen (`keuangan dan umum`) dan delapan pos diisi: sewa kantor 60 juta, listrik dan air 12 juta, jasa profesional 90 juta, ATK 8 juta, TI 35 juta, telepon dan internet 15 juta, perjalanan 40 juta, perizinan 25 juta (jumlah dasar 285 juta). Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM (peralatan kantor).
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (200 juta × 25% = 50 juta per bulan). Tidak diindeks, dibayar tunai di bulan yang sama, tidak kena PPN, dan tidak masuk akrual maupun utang.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (crew rig), TIDAK_LANGSUNG (pendukung lapangan), STAF_PABRIK (staf operasi rig), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus; jumlah khusus kosong di OPS-58, jadi 190, 40, 25, 6, dan 22 orang tetap sepanjang horizon. Pekerja harian (20 orang) tidak termasuk di sini dan tidak menimbulkan biaya (K-52). Jumlah orang **tidak** mengikuti kebutuhan crew (K-23a).
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (LANGSUNG 10%, TIDAK_LANGSUNG 5%, kelompok lain kosong).
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian.** Upah harian = jam orang kelas rig yang berbasis upah JAM × tarif jam harian × indeks upah × (1 + skenario upah), hanya untuk kelompok LANGSUNG. Di masukan ini **kedua** kelas rig berbasis `BULANAN`, jadi upah harian **nol** di semua bulan, walaupun tarif jam harian (30.000) dan jumlah pekerja harian (20) terisi. Seluruh crew dibayar lewat gaji bulanan (K-51). Tidak ada tarif borongan per hari rig maupun per layanan, dan engine ini tidak punya biaya shift tambahan (K-22a).
Input: L3.OPS58.BASIS_UPAH_CREW (atribut di `anggota.csv`; mengisi L2.E5.BASIS_UPAH, jangan mengisi L2.E5.BASIS_UPAH), L1.9.TARIF_JAM_HARIAN, L2.E5.TARIF_BORONG, L2.E5.TARIF_BORONG_Q (keduanya kosong).

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok (dasar upah tanpa lembur). Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54† Bonus.** Sama dengan THR, memakai faktor bonus (2 untuk UMUM, 1 untuk kelompok lain) dan bulan bonus (di masukan: 12). Bulan bonus berada di luar horizon, jadi bonus hanya diakru dan utangnya bertambah setiap bulan tanpa pembayaran.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (JHT, JKK, JKM). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur dan upah harian. Batas dibandingkan dengan dasar upah **sesudah** indeks upah. Di masukan ini batas Kesehatan (12 juta) mengikat untuk STAF_PABRIK, JUAL, dan UMUM di semua bulan, dan untuk LANGSUNG mulai Februari (12 juta × 1,04; di Januari tepat sama dengan batas). Batas JP (10 juta) mengikat untuk semua kelompok kecuali TIDAK_LANGSUNG.
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan termasuk lembur + upah harian, yang nol) × hari gaji belum dibayar (4) ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor (12) ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas, tanpa beban. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (nol) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah langsung per kelas rig (K-33), lalu ke beban pokok penjualan bulan itu;
- TIDAK_LANGSUNG ke pool 1 (K-29);
- STAF_PABRIK ke pool 2 (K-29);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60† Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil apa adanya dari register aset (saldo per 31 Des 2026), sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini perawatan besar rig darat yang dikapitalisasi (tujuan PABRIK, umur 48 bulan, tanpa nilai sisa) dibelanjakan Januari (3 miliar) dan Februari (5 miliar) dan siap pakai Maret. Selama Januari dan Februari ia aset dalam penyelesaian (3 dan 8 miliar), masuk aset, dan tidak disusutkan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis, dihitung dari bulan perolehan. Rig yang sedang tidak bisa dijual tetap disusutkan. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (rig darat dan peralatan, rig lepas pantai dan peralatan, perawatan besar rig darat mulai Maret) ke pool 3 (K-29), lalu ke beban pokok lewat overhead per kelas rig atau beban kapasitas menganggur;
- JUAL (kendaraan operasional) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan operasional dilepas Maret dengan hasil 320 juta; nilai bukunya akhir Februari 291,25 juta, jadi **laba** 28,75 juta.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini kamp lapangan sewa (tujuan **PABRIK**) mulai Februari, 90 juta per bulan untuk 24 bulan, diskonto 12% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai untuk seluruh 24 bulan.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka (pembayaran pertama tidak didiskonto). Aset hak guna awal sama besar (di masukan ini 1.931.023.901,72).
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa. Karena bertujuan PABRIK, penyusutannya masuk pool 3 (K-29).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak, dan berhenti saat saldo pembuka habis. Di masukan ini sisa masa kosong, jadi saldo pembuka 300 juta dibagi 12 bulan = 25 juta per bulan; pembayaran Januari 600 juta bermasa 12 bulan menambah 50 juta per bulan. Asuransi rig (pool 10, K-29) **tidak** diambil dari sini; ia pos biaya tersendiri.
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

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas, nol). Bila kas itu di bawah kas minimum (8 miliar), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon 15 miliar − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Kas akhir = kas sebelum revolver + penarikan − pelunasan. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu; saldo pembuka 2 miliar). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Pada masukan ini revolver ditarik di Januari (sekitar 2,01 miliar, saldo menjadi 4,01 miliar), lunas seluruhnya di Februari, dan ditarik lagi di Maret (sekitar 11,58 miliar). Kas akhir Januari dan Maret tepat 8 miliar; Februari di atasnya. Penarikan Maret belum berbunga di Maret.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL (kosong), L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan jasa diserahkan atau tagihan mobilisasi diterima di muka. Dasar per kode tagih = (pendapatan neto kode tagih (K-16; tarif harian **dan** layanan) − mobilisasi di muka yang diperhitungkan bulan itu + mobilisasi yang diterima di muka bulan itu (K-18)) × porsi kena PPN kode tagih itu. PPN keluaran = jumlah dasar ketiga kode tagih × tarif PPN (11%). Di masukan ini porsi kena PPN 1 untuk ketiganya. Hasil pelepasan aset dan pendapatan lain tidak masuk dasar.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal (K-61).
- Pembelian bahan = jumlah nilai pembelian kelima bahan (K-26), termasuk mata bor (dalam rupiah) dan jasa sub-kontrak, yaitu nilai yang **dibeli**, bukan yang dipakai.
- Dasar pembelian non-bahan = 14 pos beban umum tunai (K-45) + biaya operasi tunai engine (K-38) + pengiriman lapis umum (nol) + promosi (K-42) + listing (K-43) + beban penjualan khusus engine (K-13).

PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (0,9). Satu porsi berlaku untuk semua jenis pembelian.
Tidak masuk dasar PPN masukan: gaji, BPJS, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi biaya bersama, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Saldo pembuka 1,8 miliar disetor di Januari. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset.

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (40 juta per bulan) − rugi fiskal awal tahun (kosong). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh (22%). Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Selisih itu boleh **negatif**: di Februari ada rugi sebelum pajak, PPh tahun berjalan turun, dan beban pajak kini Februari menjadi manfaat (sekitar −173,7 juta).
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL (kosong).

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (450 juta per bulan) dan pelunasan PPh 29 (900 juta di Maret) dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini (Februari negatif) − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer (450, 470, 460 juta; saldo pembuka 450 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Jadi nol di Januari, manfaat 20 juta di Februari, dan beban 10 juta di Maret. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-58 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kode tagih = (pendapatan neto kode tagih bulan itu (K-16) − mobilisasi di muka yang diperhitungkan bulan itu (K-18)) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. DSO 60 (operasi), 75 (siaga), dan 45 hari (pindah), jadi faktor harinya di atas 1 di semua bulan; pendapatan **bulan itu saja** yang dikalikan, bukan pendapatan bulan sebelumnya. Aset kontrak (K-19a) tidak dikurangkan, dan yang dikurangkan adalah mobilisasi yang **diperhitungkan**, bukan yang diterima. Saldo cadangan kerugian per kode tagih = saldo piutang × persen cadangan (1%, 2%, 1%). Beban kerugian piutang bulan itu = jumlah saldo cadangan akhir bulan itu − jumlah saldo cadangan akhir bulan lalu (negatif = pemulihan, terjadi di Februari); disajikan di beban penjualan (K-44) dan nonkas. Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per kode tagih.

**K-91† Utang usaha.** Saldo = pembelian kelima bahan bulan itu, termasuk jasa sub-kontrak (K-81), × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan (45) ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain.** Saldo = dasar pembelian non-bahan (K-81; jadi termasuk pool 4 sampai 10) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain (30) ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka lapis umum.** Uang muka pelanggan dan uang muka pemasok lapis umum kosong (nol) di masukan ini. Uang muka pelanggan yang hidup adalah mobilisasi diterima di muka di engine (K-18).
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK (keduanya kosong).

**K-94† Persediaan di neraca.** Persediaan = jumlah saldo Rp kelima bahan (K-27): BBM, lumpur dan bahan kimia, mata bor, suku cadang, dan jasa sub-kontrak (selalu nol karena hari stoknya nol). Tidak ada barang dalam proses, barang jadi, dan cadangan penurunan nilai.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak, K-19a) + piutang talangan (nol) + uang muka pemasok (nol) + biaya dibayar di muka + PPh final dibayar di muka (nol). Saldo PPN lebih bayar dan PPh badan lebih bayar **tidak** masuk sini (tetap bertanda di K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha + utang lain-lain + uang muka pelanggan lapis umum (nol) + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo bertanda, K-84) + saldo PPN (saldo bertanda, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (mobilisasi diterima di muka, K-18; uang jaminan nol, K-19).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset tetap (K-63) + input lain-lain, dikurangi beban provisi (K-67)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman (berjangka dan revolver) + bunga sewa − pendapatan bunga − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja)
- = Laba komprehensif

Sengketa, potongan henti, dan layanan ditolak sudah mengurangi pendapatan (K-11, K-12, K-15), jadi tidak muncul lagi di sini. Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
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
  - − laba pelepasan aset tetap (K-63)
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja (pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba)
  - − laba selisih kurs nonkas, − perubahan nilai wajar derivatif di laba rugi + kas derivatif (semuanya nol)

  Karena itu bunga, pajak, PPN atas pembelian (termasuk atas belanja modal), mobilisasi diterima di muka, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen (dividen 4 miliar di Maret; angsuran 2,5 miliar per bulan). Di bulan mulai sewa bunga nol, jadi seluruh pembayaran adalah pokok.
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

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang tidak punya isian bernilai nol. Pos "per hari rig" semuanya dibagi dengan jumlah hari rig terjual kedua kelas dan ketiga kode tagih (139, 83, 151), bukan hari operasi saja.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS58.POTONGAN_HENTI_PCT | Porsi jam henti kontraktor kelas rig itu, ditulis **sama untuk ketiga kode tagih** (juga siaga dan pindah); pecahan, **bukan** rupiah. Yang dipakai menghitung potongan hanya sel kode operasi (K-11). |
| L3.OPS58.TARIF_LAYANAN_NETO | Tarif layanan per lini × kode tagih = tarif kontrak × (1 − porsi ditolak) (K-15); **sebelum** skenario harga; tanpa PPN; nol bila tarif kontraknya kosong. |
| L2.E5.KAP_BULAN | Kapasitas per kelas rig dalam hari rig (K-20), **sudah** dikurangi rig dalam perawatan besar dan hari henti inspeksi; tidak dibatasi permintaan; **tidak** dikurangi jam henti kontraktor. |
| L2.E5.TERJUAL | Hari rig terjual per kelas × kode tagih (K-21), sesudah pembatasan kapasitas pro rata; **tidak** termasuk permintaan ditolak. |
| L2.E5.DITOLAK | Permintaan ditolak per kelas × kode tagih (K-21) = permintaan − terjual. |
| L2.E5.OKUPANSI_TOTAL | Jumlah terjual kedua kelas ÷ jumlah kapasitas kedua kelas (K-21); **termasuk** hari siaga dan pindah; **bukan** rata-rata utilisasi per kelas. |
| L2.E5.PDPT_KOTOR | Pendapatan kotor tarif harian per kelas × kode tagih (K-10); **termasuk** hari pindah penuh; **tidak** termasuk layanan; **sebelum** potongan dan sengketa. |
| L2.E5.DISKON | Potongan henti per kelas × kode tagih (K-11) = pendapatan kotor kode operasi × porsi jam henti; nol untuk siaga dan pindah; angka positif (pengurang pendapatan). |
| L2.E5.KLAIM | Tagihan disengketakan per kelas × kode tagih (K-12) = (kotor − potongan) × porsi disengketakan; **tidak** termasuk layanan yang ditolak operator; angka positif (pengurang pendapatan). |
| L2.E5.PDPT_NETO | Pendapatan neto kapasitas per kelas × kode tagih (K-14) = kotor − potongan − disengketakan; **tidak** termasuk layanan. |
| L2.E5.VOL_LAYANAN | Volume layanan per lini × kode tagih (K-23), dari hari rig **terjual**; **termasuk** sel yang tidak punya tarif. |
| L2.E5.PDPT_LAYANAN | Pendapatan layanan per lini × kode tagih (K-15), **sudah** dikurangi layanan ditolak; **tidak** ada potongan henti, sengketa, dan indeks. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto per kode tagih (K-16) = pendapatan neto kapasitas kedua kelas + pendapatan ketiga lini layanan; **tidak** disesuaikan dengan mobilisasi di muka. |
| L3.OPS58.MOBILISASI_DITERIMA | Mobilisasi **diterima** di muka bulan itu per kode tagih (K-18) = porsi × pendapatan kotor kedua kelas; nol kecuali kode pindah; **bukan** tambahan pendapatan; **tidak** termasuk lini mobilisasi diamortisasi. |
| L2.E5.DIAKUI_MUKA | Mobilisasi di muka yang **diperhitungkan** bulan itu per kode tagih (K-18), mulai bulan penerimaan; **bukan** tambahan pendapatan; **tidak** termasuk saldo pembuka. |
| L2.E5.SALDO_MUKA | **Saldo** mobilisasi di muka per kode tagih (K-18) = lalu + diterima − diperhitungkan; **termasuk** saldo pembuka yang tidak bergerak. |
| L2.E5.ASET_KONTRAK | **Saldo** aset kontrak per kode tagih (K-19a) = pendapatan neto **kapasitas** × hari belum bernota ÷ hari kalender; **tidak** termasuk layanan; tanpa PPN; tidak menumpuk dari bulan lalu. |
| L2.E5.JAM_ORANG_T | Jam orang per kelas rig (K-23a) = terjual ketiga kode tagih × jam crew per hari rig; **bukan** jam kerja tersedia dan **bukan** dasar pembayaran upah. |
| L2.E5.JAM_MESIN_T | Jam alat per kelas rig (K-23a) = terjual ketiga kode tagih × jam operasi rig per hari rig; **tidak** dikurangi jam henti. |
| L2.E5.UPAH_T | Upah langsung per kelas rig (K-33) = **seluruh** biaya SDM kelompok LANGSUNG × porsi jam orang kelas; **termasuk** gaji, lembur, THR, bonus, BPJS. |
| L2.E5.PAKAI_M | Pemakaian per bahan (K-24) dalam satuan, **bukan** rupiah; jasa sub-kontrak **termasuk** volume kode siaga dan pindah. |
| L2.E5.BELI_RP | Nilai pembelian per bahan (K-26) = jumlah dibeli × harga beli bulan itu dalam rupiah; tanpa PPN; **bukan** nilai dipakai. |
| L2.E5.HARGA_RATA | Harga rata-rata tertimbang per bahan (K-27) dalam rupiah, juga untuk mata bor; **bukan** harga beli bulan itu. |
| L2.E5.SALDO_BAHAN | **Saldo** Rp persediaan per bahan (K-27) = lalu + pembelian − pemakaian; nol untuk jasa sub-kontrak. |
| L2.E5.POOL_LISTRIK_GERAK | Pool listrik, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah jam alat kedua kelas × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E5.POOL_AIR_GERAK | Pool air dan utilitas, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah hari rig terjual × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E5.POOL_PEML_ALAT_GERAK | Pool pemeliharaan peralatan, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah jam alat kedua kelas × indeks inflasi; **tidak** termasuk perawatan rutin dasar dan suku cadang. |
| L2.E5.FAKTOR_SERAP | Faktor serap (K-31) = utilisasi total ÷ utilisasi normal, paling besar 1; satu angka untuk kedua kelas. |
| L2.E5.IDLE | Beban kapasitas menganggur (K-31) = **seluruh** pool 7 dan pool 8 + bagian tetap delapan pool lain yang tidak terserap; **tidak** termasuk bagian mengikuti kegiatan dan upah langsung. |
| L2.E5.OVH_T | Overhead per kelas rig (K-32) = alokasi (variabel + tetap terserap) delapan pool + bagian mengikuti kegiatan; **tidak** termasuk biaya mobilisasi (pool 7), akomodasi crew (pool 8), beban kapasitas menganggur, dan upah langsung. |
| L2.E5.HPP_T | Beban pokok per kelas rig (K-34) = empat bahan + upah langsung + overhead; **tidak** termasuk jasa sub-kontrak dan beban kapasitas menganggur. |
| L2.E5.HPP_Q | Beban pokok per lini layanan (K-34): **hanya** jasa sub-kontrak yang dipakai; nol untuk dua lini lain; **tidak** ada upah dan overhead. |
| L3.OPS58.F_KLAIM_DITOLAK | Nilai layanan yang ditolak operator = jumlah atas lini dan kode tagih dari volume layanan × tarif **kontrak** × porsi ditolak; **tanpa** faktor skenario harga; sudah tercermin di pendapatan layanan, jadi **tidak** dikurangkan lagi; pos memo. |
| L3.OPS58.KETERSEDIAAN_TEKNIS | Per kelas rig = 1 − hari henti inspeksi ÷ hari kalender; **tidak** memperhitungkan rig dalam perawatan besar dan jam henti kontraktor; pos memo. |
| L3.OPS58.BACKLOG | Jumlah atas kelas rig dari hari kontrak tersisa × tarif **operasi** kelas itu; **tidak** dikurangi hari terjual bulan itu; pos memo. |
| L3.OPS58.LABA_KOTOR_PER_HARI | (Pendapatan bersih − beban pokok penjualan laporan, K-37, **termasuk** beban kapasitas menganggur) ÷ hari rig terjual; pos memo. |
| L3.OPS58.CREW_PER_HARI_RIG | Upah langsung kedua kelas (K-33) ÷ hari rig terjual; upah harian yang ditambahkan di atasnya nol; **tidak** termasuk SDM tidak langsung dan staf operasi; pos memo. |
| L3.OPS58.PERAWATAN_PER_HARI_RIG | (Pool 6, bagian dasar **dan** bagian mengikuti kegiatan, **sebelum** faktor serap, + nilai suku cadang yang dipakai kedua kelas) ÷ hari rig terjual; **tidak** termasuk perawatan besar yang dikapitalisasi; pos memo. |
| L3.OPS58.BAHAN_PER_HARI_RIG | Nilai BBM, lumpur, dan mata bor yang dipakai (K-27) ÷ hari rig terjual; **tidak** termasuk suku cadang dan jasa sub-kontrak; pos memo. |
| L3.OPS58.POTONGAN_PCT_PDPT | (Potongan henti + tagihan disengketakan, semua sel) ÷ pendapatan kotor tarif harian; pembagi dan pembilang **tidak** memuat layanan; pos memo. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM operasi dan penyusutan dicatat di akun SDM dan penyusutan, bukan di akun beban pokok. Satu-satunya biaya yang lewat akun HPP adalah nilai bahan yang dipakai (K-27); nilai yang sama mengurangi akun persediaan. Beban kapasitas menganggur dicatat lagi di akunnya sendiri (IDLE) walau isinya sudah ada di akun sifat, tanpa akun lawan. Paket ini satu engine; tidak ada eliminasi.

Hubungan yang berlaku di TB setiap akhir bulan:
- jumlah semua akun neraca = nol (SALDO_LABA sudah memuat laba tahun berjalan);
- jumlah semua akun laba rugi, termasuk akun pajak = − laba bersih kumulatif sejak Januari (K-100) + saldo akun IDLE. IDLE adalah satu-satunya akun reklasifikasi di paket ini: ia mencatat ulang biaya yang sudah ada di akun sifat.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| PENJUALAN | pendapatan kotor tarif harian, kedua kelas rig dan ketiga kode tagih (K-10), termasuk hari pindah, **tanpa** layanan; kredit |
| K5_PDPT_LAYANAN | pendapatan ketiga lini layanan (K-15), sudah neto dari layanan ditolak; kredit |
| POTONGAN | potongan henti kontraktor (K-11); debit |
| KLAIM | tagihan disengketakan (K-12); debit. Layanan ditolak operator **tidak** di sini |
| ENERGI | nol (K-28); BBM ada di persediaan lalu di HPP saat dipakai, listrik di K5_OPS_LISTRIK |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29a) |
| K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | pool 7 (biaya mobilisasi), 8 (akomodasi crew dan keamanan), 9 (inspeksi), 10 (asuransi rig) (K-29) |
| IDLE | beban kapasitas menganggur (K-31); berisi di **ketiga** bulan. Pool 7 dan 8 jadi tercatat dua kali di TB: di akun sifatnya dan di sini |
| VARIANS | nol |
| JUAL_KHUSUS | beban penjualan khusus engine (K-13) |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | beban kelima kelompok (K-51, K-53 sampai K-55), bukan pembayarannya; GAJI_POKOK memuat gaji bulanan termasuk tunjangan dan lembur |
| UPAH_HARIAN | nol (K-52) |
| IMBALAN | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90); arus Februari kredit |
| KIRIM | nol (K-40) |
| KOMISI, PROMOSI, LISTING | nol (K-41); K-42; K-43 |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_IZIN, GA_TI | beban umum tunai yang diisi (K-45); enam akun GA lain nol |
| JASA_MANAJEMEN | alokasi biaya bersama (K-45) |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan aset tetap dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA | bunga kedua fasilitas (K-70, K-71); bunga sewa (K-64) |
| PDPT_BUNGA | input bulanan; kredit |
| LAIN_LAIN | input lain-lain (K-100); kredit |
| LABA_JUAL_ASET | laba (rugi) pelepasan aset tetap (K-63); di masukan ini laba di Maret, jadi **kredit** |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83 (arus Februari kredit), K-85 (manfaat = kredit) |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, semua akun K17_* | nol |
| HPP | nilai pemakaian **kelima** bahan pada harga rata-rata (K-24, K-27): BBM, lumpur, mata bor, dan suku cadang kedua kelas rig + jasa sub-kontrak lini layanan, termasuk volume hari siaga dan pindah; debit. Sama dengan jumlah pembelian kelima bahan (K-26) dikurangi kenaikan saldo persediaannya. **Tidak** memuat upah, overhead, dan beban kapasitas menganggur, jadi **bukan** beban pokok penjualan laporan (K-37); biaya itu ada di akun K5_OPS_*, SDM, dan penyusutan |
| KAPITALISASI_BUNGA | pengurang beban bunga: bunga pinjaman yang dikapitalisasi ke hak konsesi (K-17); bila berisi, kredit (ditulis negatif). **Nol** di paket ini, jadi BUNGA_BANK adalah seluruh bunga pinjaman |
| PPN_MASUK | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) sejak Januari; debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| PPH25 | akun aset tanpa saldo sendiri: jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29); debit |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| K5_UTANG_PUNGUT, K5_JAMINAN | nol (K-17, K-19) |
| UM_JUAL | − saldo mobilisasi diterima di muka (K-18; uang muka lapis umum nol) |
| K5_ASET_KONTRAK, PERS_BAHAN | saldo aset kontrak (K-19a); saldo kelima bahan (K-27) |
| SALDO_LABA | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit): KAS, PIUTANG (bruto), CKPN (kredit), PREPAID, ASET_TETAP, AKUM (kredit), ADP, ROU, ASET_PAJAK_TANGGUHAN (bertanda), UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI |
| UM_BELI, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, UTANG_PPH_FINAL, K5_INSENTIF_TANGGUH, K5_ASET_SEWA_GL, K5_PROP_INV | nol |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** tarif neto, pendapatan, biaya, dan margin per hari rig (tersedia dan terjual) per kelas; porsi permintaan ditolak; bagian variabel beban pokok; kebutuhan crew dan jam orang tersedia; cek kapasitas, jam orang, pembayaran di muka, uang jaminan, mutasi bahan, dan alokasi. Margin per kelas tidak memuat pendapatan dan beban pokok layanan, biaya mobilisasi dan akomodasi crew (pool 7 dan 8), serta beban kapasitas menganggur, jadi tidak menyambung ke laba kotor laporan.

**Memo lapis khusus:** hari rig tertagih; utilisasi rig; pendapatan bersih per hari rig; tarif operasi; rasio (tarif siaga + tarif pindah) terhadap tarif operasi, dijumlah, jadi di atas 1; pendapatan layanan per hari rig; beban pokok, sub-kontrak, biaya mobilisasi, penyusutan (pool 3), dan asuransi per hari rig; dan penjumlah ulang pendapatan tarif harian, layanan, potongan henti, sengketa, pendapatan masih harus ditagih, saldo mobilisasi di muka, biaya mobilisasi, bahan, persediaan, sub-kontrak, upah crew, perawatan, penyusutan, asuransi, dan piutang bruto. Penjumlah ulang "aset tetap rig" memuat **semua** aset di register (juga kendaraan dan peralatan kantor) dan aset dalam penyelesaian. Penjumlah ulang upah crew = jumlah upah langsung kedua kelas rig (K-33) **saja**; upah harian, bila ada, sudah termasuk di sana dan tidak ditambahkan lagi.
Cek hari kontrak: yang lebih kecil antara nol dan (jumlah hari kontrak tersisa kedua kelas − jumlah hari rig diminta). Nol di ketiga bulan.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: hari rig menurut laporan harian, pendapatan jasa menurut buku besar, pembelian BBM menurut pemasok, jam crew menurut daftar hadir, penyusutan menurut register, dan tagihan yang terbit bulan berikutnya.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.OPS58.HARI_RIG_LAPORAN, L3.OPS58.PDPT_JASA_GL, L3.OPS58.BBM_PEMASOK, L3.OPS58.JAM_ORANG_DAFTAR_HADIR, L3.OPS58.PENY_REGISTER, L3.OPS58.TAGIHAN_BELUM_PERIODE_BERIKUT, dan pembanding beban pokok di K-36.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E5` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kelas rig `t` | E5 | `rig darat`, `rig lepas pantai`; atribut `L3.OPS58.BASIS_UPAH_CREW` = `BULANAN` untuk keduanya | "tipe" di engine; K-20 sampai K-34 |
| kode tagih `c` | E5 | `tarif operasi`, `tarif siaga`, `tarif pindah dan mobilisasi` | "kanal" lapis umum; K-10 sampai K-19a, K-43, K-80, K-90 |
| lini layanan `q` | E5 | `layanan tambahan crew dan katering`, `sub-kontrak dan sewa alat diteruskan`, `mobilisasi diamortisasi` | K-15, K-23 |
| bahan `m` | E5 | `BBM`, `lumpur dan bahan kimia pengeboran`, `mata bor`, `suku cadang dan bahan perawatan`, `jasa sub-kontrak dan sewa alat` | K-24 sampai K-27 |
| energi `j` | E5 | `listrik jaringan` (tanpa isian apa pun) | K-28 |
| pool `g` | E5 | `SDM tidak langsung`, `staf operasi`, `penyusutan aset operasi`, `listrik fasilitas`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan bangunan`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi operasi` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 sampai K-32 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50; dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `rig darat dan peralatan`, `rig lepas pantai dan peralatan`, `perawatan besar rig darat` (ketiganya `PABRIK`; yang terakhir belanja Jan dan Feb, siap Maret), `kendaraan operasional` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `kamp lapangan sewa`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL (lewat `anggota.csv` lingkup E5); L3.OPS58.UNIT_TIPE, L3.OPS58.KANAL, L3.OPS58.LAYANAN, L3.OPS58.BAHAN (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Nama ketiga kode tagih dan kelima bahan dirujuk langsung oleh lapis khusus, jadi harus persis. Nama kelas rig dan lini layanan tidak dirujuk rumus, hanya dipakai isian.
- Urutan pool menentukan isi dan basis alokasinya (K-29). Nama pool 7 dan 8 berbeda dari isinya di paket ini.
- Isian teks lain: status `BP`; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa. Basis upah hanya tertulis di `anggota.csv`; tujuan aset, tujuan sewa, dan jenis fasilitas tertulis di `anggota.csv` **dan** `isian.csv` dengan nilai yang sama.

**(b) Pembagi.**

Pembagi yang bernilai **nol** pada masukan ini: jumlah luas tersedia, basis pool 7 dan 8. Dijaga: kedua pool tidak dialokasikan dan masuk penuh ke beban kapasitas menganggur (K-31).

Pembagi lain yang **dijaga** (bila nol, hasilnya nol) dan tidak nol di sini: jumlah permintaan dan kapasitas per kelas (K-21), stok lalu + jumlah dibeli (K-27), jumlah jam alat dan jumlah hari rig terjual (K-29a), jumlah basis delapan pool lain (K-32), dan pembagi semua memo.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan) dan tidak nol di sini: utilisasi normal (K-31), jumlah jam orang kedua kelas (K-33), hari kalender, umur aset, dan masa sewa (K-62, K-64). Masa mobilisasi wajib diisi pada kode tagih dan bulan yang ada penerimaan (K-18); kode operasi dan siaga tidak punya masa, tetapi penerimaannya nol sehingga bagian yang diperhitungkan nol.
