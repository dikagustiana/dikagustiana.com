## B. Penjualan, pendapatan, uang muka, tiket hangus, dan pungutan

**K-10 Pendapatan kotor tiket dan venue.** Per tipe × kanal = jumlah **terjual** (K-21; sama dengan yang ditagih, K-22) × harga × (1 + skenario harga).
- Harga tiket efektif per kanal = harga tiket dasar kanal × (1 + premi musim kanal itu bulan itu). Premi 15% di Januari, kosong di Februari, 5% di Maret, sama untuk ketiga kanal. Contoh Januari kanal loket: 100.000 × 1,15 = 115.000.
- Harga venue per slot = tarif venue kanal itu, **tanpa** premi musim. Venue tidak dijual di loket (permintaan dan tarifnya kosong), jadi selnya nol.

Tarif tidak diindeks. Pendapatan diakui pada bulan pengunjung datang atau venue dipakai, bukan saat kas diterima.
Input: L3.OPS55.HARGA_TIKET, L3.OPS55.PREMI_MUSIM (hasilnya mengisi L2.E5.TARIF untuk kuota pengunjung), L3.OPS55.TARIF_VENUE (mengisi L2.E5.TARIF untuk slot venue). Jangan mengisi L2.E5.TARIF.

**K-11 Potongan.** Potongan = pendapatan kotor **tiket** × persen diskon paket rombongan dan terusan kanal itu (loket kosong, online 5%, agen 10%). Mengurangi pendapatan. Venue dan belanja pengunjung tidak kena potongan.
Input: L3.OPS55.DISKON_PAKET (mengisi L2.E5.DISKON_PCT untuk kuota pengunjung; sel slot venue kosong. Jangan mengisi L2.E5.DISKON_PCT).

**K-12 Kompensasi jam henti wahana (klaim pelanggan).**
1. Porsi jam henti = jam henti wahana bulan itu ÷ (jam operasi wahana per hari × **hari jual** kuota pengunjung, K-20). Januari 20 ÷ (10 × 31); Februari 40 ÷ (10 × 25) = 16%; Maret 10 ÷ (10 × 31).
2. Persen kompensasi kanal = porsi tiket dikompensasi kanal itu (loket 50%, online 50%, agen 30%) × porsi jam henti.
3. Kompensasi (Rp) per kanal = (pendapatan kotor tiket − potongan) × persen kompensasi kanal.

Mengurangi pendapatan, bukan beban. Venue dan belanja pengunjung tidak kena kompensasi. Satu angka jam henti berlaku untuk seluruh tiket.
Input: L3.OPS55.JAM_HENTI_WAHANA, L3.OPS55.JAM_OPERASI_WAHANA, L3.OPS55.KOMPENSASI_PCT (hasilnya mengisi L2.E5.KLAIM_PCT untuk kuota pengunjung; sel slot venue kosong. Jangan mengisi L2.E5.KLAIM_PCT).

**K-13 Beban penjualan khusus.** Nominal per kanal per bulan, tidak diindeks (di masukan hanya kanal agen: 6, 4, 6 juta). Disajikan di beban penjualan (K-44), kena dasar PPN masukan (K-81), dan masuk utang lain-lain (K-92). Komisi agen **tidak** lewat pos ini (lihat K-41).
Input: L2.E5.BEBAN_JUAL_LAIN.

**K-14 Pendapatan neto kapasitas.** Per tipe × kanal = pendapatan kotor − potongan − kompensasi. Untuk venue potongan dan kompensasinya nol, jadi neto = kotor.

**K-15 Belanja pengunjung.** Pendapatan per lini × kanal = volume transaksi (K-23) × nilai per transaksi lini itu untuk kanal itu × (1 + skenario harga). Tidak ada potongan, kompensasi, premi musim, pungutan, dan indeks.
Input: L3.OPS55.CHECK_FNB, L3.OPS55.CHECK_MERCH, L3.OPS55.TARIF_WAHANA_TAMBAHAN (per kanal; ketiganya mengisi L2.E5.TARIF_LAYANAN; jangan mengisi L2.E5.TARIF_LAYANAN).

**K-16 Pendapatan neto per kanal dan pendapatan total.** Pendapatan neto kanal = jumlah pendapatan neto kapasitas kedua tipe (K-14) + jumlah pendapatan belanja ketiga lini (K-15) − amortisasi insentif kontrak (nol, K-17). Pungutan (K-19b), komisi (K-41), dan tiket hangus (K-19) **tidak** ada di angka ini. Angka inilah dasar komisi. Dasar tagihan untuk piutang (K-90) berangkat dari angka ini dan dikurangi uang muka yang diperhitungkan (K-18).
Pendapatan bersih di laporan = jumlah pendapatan neto ketiga kanal. Tidak ada penjualan produk sampingan dan tidak ada pelanggan internal.
Input: L2.E5.PORSI_INTERNAL (kosong).

**K-17 Blok yang tidak dipakai bisnis ini.** Semuanya netral (input kosong, tidak menghasilkan angka): pendapatan sewa garis lurus di atas tagihan; insentif kontrak yang ditangguhkan; properti investasi yang dikelola engine; seluruh blok konsesi (konstruksi, hak dan piutang konsesi, bagi hasil, liabilitas konsesi, provisi pemeliharaan besar, kompensasi, denda pelayanan, biaya layanan pembayaran); dan seluruh blok konten tayang. Dimensi perjanjian konsesi dan judul konten tidak diberi anggota. Dua aturan konsesi, bernilai nol di sini karena tidak ada perjanjian konsesi: (1) utang kontraktor akhir bulan = tagihan pembangunan bulan itu, termasuk PPN yang dapat dikreditkan, × hari bayar kontraktor ÷ hari kalender, **paling banyak** sebesar saldo bulan lalu + tagihan bulan itu; (2) bunga pinjaman yang dikapitalisasi ke hak konsesi mengurangi beban keuangan dan di TB dicatat di akun tersendiri, KAPITALISASI_BUNGA (O.2).
Input (semuanya kosong): L2.E5.TARIF_SELISIH, L2.E5.INSENTIF_BAYAR, L2.E5.MASA_INSENTIF, L2.E5.CAPEX_PROPERTI, L2.E5.KONSESI, L2.E5.MODE_KONSESI, L2.E5.PORSI_DIJAMIN, L2.E5.BIAYA_KONSTRUKSI, L2.E5.MARGIN_KONSTRUKSI, L2.E5.PORSI_KANAL_KONSTR, L2.E5.HARI_BAYAR_KONTRAKTOR, L2.E5.TARIF_KAPITAL, L2.E5.KEWAJIBAN_KONSESI, L2.E5.PORSI_LALIN, L2.E5.SISA_LALIN, L2.E5.SISA_BULAN, L2.E5.PORSI_GARIS_LURUS, L2.E5.TARIF_EFEKTIF, L2.E5.TERIMA_KETERSEDIAAN, L2.E5.PCT_BAGI, L2.E5.TARIF_AKRESI_LIAB, L2.E5.BAYAR_KONSESI, L2.E5.ESTIMASI_PEML, L2.E5.SIKLUS_BULAN, L2.E5.DISKONTO_PROVISI, L2.E5.PAKAI_PROVISI, L2.E5.KLAIM_KOMPENSASI, L2.E5.PORSI_KANAL_KOMP, L2.E5.TERIMA_KOMPENSASI, L2.E5.HARI_PELANGGARAN, L2.E5.DENDA_HARI, L2.E5.PCT_BIAYA_BAYAR, L2.E5.JUDUL, L2.E5.KAP_KONTEN, L2.E5.TAYANG, L2.E5.SISA_TAYANG, L2.E5.NILAI_PULIH.

**K-18 Uang muka tiket dan venue (pembayaran diterima di muka).**
- Uang muka diterima bulan itu per kanal = porsi penjualan dibayar di muka × jumlah pendapatan kotor tiket **dan** venue kanal itu bulan itu (K-10; sebelum potongan dan kompensasi, tanpa belanja pengunjung). Porsinya 50% untuk kanal online, 30% untuk kanal agen, kosong untuk loket. Dasarnya penjualan **bulan itu sendiri**, bukan bulan kunjungan yang akan datang.
- Uang muka menambah kas dan liabilitas "pendapatan diterima di muka". Ia **tidak menambah pendapatan**.
- Setiap penerimaan dibagi rata selama masa (bulan) kanal itu, **mulai bulan penerimaan itu sendiri**: penerimaan bulan j bermasa n ikut dihitung sebesar penerimaan ÷ n pada bulan j sampai j+n−1. Jumlah bagian semua penerimaan sejak Januari 2027 yang masanya masih berjalan disebut **uang muka yang diperhitungkan** bulan itu. Kanal online bermasa 2: Januari ½ penerimaan Januari; Februari ½ Januari + ½ Februari; Maret ½ Februari + ½ Maret. Kanal agen bermasa 3: Januari ⅓ Januari; Februari ⅓ dari dua penerimaan; Maret ⅓ dari ketiga penerimaan.
- Saldo = saldo bulan lalu + diterima − diperhitungkan. **Saldo pembuka tidak pernah ikut diperhitungkan**; ia tetap menempel di saldo (450 juta kanal online, 250 juta kanal agen).
- Yang diperhitungkan mengurangi dasar tagihan kanal (K-90) karena bagian itu sudah dibayar. Saldonya masuk liabilitas modal kerja (K-96).

Input: L3.OPS55.PORSI_MUKA (hasilnya mengisi L2.E5.TERIMA_MUKA), L3.OPS55.MASA_TIKET_MUKA (mengisi L2.E5.MASA_MUKA). Jangan mengisi L2.E5.TERIMA_MUKA dan L2.E5.MASA_MUKA.
Saldo awal: L2.E5.SALDO_MUKA per kanal.

**K-19 Tiket hangus.** Tiket hangus per kanal = porsi tiket tidak dipakai (online 3%, agen 1%, loket kosong) × pendapatan kotor **tiket** kanal itu bulan itu (K-10; tanpa venue, tanpa belanja, sebelum potongan dan kompensasi).
- Angka itu diterima sebagai deposit (kas masuk) dan pada bulan yang sama langsung dipotong dari deposit untuk diakui, **satu kali**, sebagai **pendapatan lain-lain** (K-100). Bukan pendapatan bersih, tanpa pungutan, tanpa PPN, dan tidak masuk piutang.
- Saldo deposit = saldo bulan lalu + diterima − dikembalikan (kosong) − dipotong. Karena diterima = dipotong, saldonya tetap nol di semua bulan.

Tiket hangus tidak mengurangi pengunjung terjual: pendapatan tiketnya tetap penuh di K-10, dan belanja serta pemakaian bahannya tetap dihitung. Jadi laba dan kas bertambah lagi sebesar tiket hangus. Contoh Januari: 57.913.425 (online) + 8.181.675 (agen).
Input: L3.OPS55.NOSHOW_PCT (hasilnya mengisi L2.E5.DEPOSIT_TERIMA dan L2.E5.DEPOSIT_POTONG; jangan mengisi keduanya), L2.E5.DEPOSIT_KEMBALI (kosong).
Saldo awal: L2.E5.SALDO_DEPOSIT per kanal (nol).

**K-19a Aset kontrak (pendapatan masih harus ditagih).** Saldo per kanal = pendapatan neto **kapasitas** kanal itu bulan itu (jumlah kedua tipe, K-14; **tanpa** belanja pengunjung) × hari belum bernota (hanya kanal agen, 2 hari) ÷ hari kalender. Dihitung ulang setiap bulan, tanpa pungutan, dan **tidak mengurangi** piutang usaha (K-90). Masuk aset modal kerja (K-95).
Input: L2.E5.HARI_BELUM_TAGIH.
Saldo awal: L2.E5.ASET_KONTRAK per kanal.

**K-19b Pungutan: pajak hiburan.**
- Pungutan bulan itu per kanal = persen pungutan (10%, sama untuk ketiga kanal) × (pendapatan kotor − potongan) tiket **dan** venue kanal itu. Kompensasi jam henti **tidak** mengurangi dasar pungutan. Belanja pengunjung **tidak** dikenai.
- Pungutan ditagih di atas harga: bukan pendapatan dan bukan beban. Ia dianggap diterima tunai bulan itu dan **tidak** masuk piutang (K-90).
- Disetor seluruhnya bulan berikutnya: setoran bulan itu = saldo bulan lalu. Jadi saldo utang pungutan akhir bulan selalu sama dengan pungutan bulan itu, dan saldo pembuka 360 juta disetor di Januari.
- Saldonya masuk liabilitas modal kerja (K-96).

Input: L2.E5.PUNGUT_PCT (diisi langsung; lapis khusus tidak punya baris untuk ini).
Saldo awal: L2.E5.SALDO_PUNGUT per kanal.

---

## C. Kapasitas, permintaan, dan volume

**K-20 Kapasitas per tipe.**
1. Unit terpasang = kuota aman 1.200 pengunjung per hari; 3 slot venue per hari.
2. Unit tersedia = unit terpasang − unit tidak tersedia (kosong).
3. Hari jual = hari kalender − hari tutup tipe itu (3 hari di Februari untuk **kedua** tipe).
4. Kapasitas = unit tersedia × hari jual × putaran jual per hari (1 untuk kedua tipe).
5. Luas tersedia = unit tersedia × luas per unit (25 per kuota pengunjung, 400 per slot venue): 30.000 dan 1.200. Tidak bergantung pada hari.

Hasilnya: kuota 37.200, 30.000, 37.200 pengunjung; venue 93, 75, 93 slot.
Input: L3.OPS55.KAP_HARIAN, L3.OPS55.SLOT_HARIAN (mengisi L2.E5.UNIT_FISIK), L3.OPS55.HARI_TUTUP_OPS (mengisi L2.E5.HARI_TUTUP), L3.OPS55.PUTARAN_HARI (mengisi L2.E5.PUTARAN), L2.E5.UNIT_TUTUP (kosong), L2.E5.LUAS_UNIT. Jangan mengisi L2.E5.UNIT_FISIK, L2.E5.HARI_TUTUP, dan L2.E5.PUTARAN.

**K-20a Kemampuan wahana (pembanding).** Kemampuan per hari = yang lebih kecil antara siklus per jam × penumpang per siklus × jam operasi per hari (10 × 30 × 10 = 3.000) dan kapasitas wahana per jam × jam operasi per hari (250 × 10 = 2.500). Hanya dibandingkan dengan kuota harian; **tidak** membatasi pengunjung terjual dan tidak menghasilkan angka laporan. Yang dipakai di laporan hanya jam operasi per hari (K-12).
Input: L3.OPS55.KAP_WAHANA_JAM, L3.OPS55.SIKLUS_JAM, L3.OPS55.PENUMPANG_SIKLUS, L3.OPS55.JAM_OPERASI_WAHANA.

**K-21 Permintaan, terjual, ditolak, okupansi.** Permintaan per tipe × kanal = pengunjung atau slot diminta × (1 + skenario volume).
- Bila jumlah permintaan ketiga kanal untuk suatu tipe tidak melebihi kapasitas tipe itu, terjual = permintaan.
- Bila melebihi, permintaan dipenuhi **pro rata**: terjual per kanal = permintaan kanal × kapasitas tipe ÷ jumlah permintaan tipe. Tidak dibulatkan. Di masukan ini terjadi pada kuota pengunjung di Januari (40.000 diminta, 37.200 terjual, 2.800 ditolak; loket 11.160, online 17.670, agen 8.370).
- Ditolak = permintaan − terjual.
- Okupansi tipe = jumlah terjual tipe ÷ kapasitas tipe.
- Okupansi total = jumlah terjual kedua tipe ÷ jumlah kapasitas kedua tipe. Pengunjung dan slot **dijumlah lurus**.

Pembatasan memakai kapasitas **sebulan**, bukan kuota per hari.
Input: L3.OPS55.PENGUNJUNG_DIMINTA, L3.OPS55.SLOT_DIMINTA (mengisi L2.E5.PERMINTAAN; jangan mengisi L2.E5.PERMINTAAN).

**K-22 Satuan waktu ditagih.** Ditagih = yang lebih besar antara terjual dan minimum tagihan. Minimum kosong, jadi ditagih selalu sama dengan terjual.
Input: L2.E5.MIN_TAGIH (kosong).

**K-22a Shift tambahan.** Engine ini tidak punya blok shift cadangan. Tidak ada biaya berjenjang karena shift.

**K-23 Volume belanja pengunjung.** Per lini × kanal = pengunjung **terjual** kanal itu × transaksi per pengunjung: makanan dan minuman 1; merchandise 0,1; wahana berbayar 0,4. Slot venue tidak menghasilkan belanja (intensitasnya kosong). Volume lini = jumlah ketiga kanal.
Input: L3.OPS55.BELANJA_FNB, L3.OPS55.BELANJA_MERCH, L3.OPS55.BELANJA_WAHANA (mengisi L2.E5.INTENSITAS untuk kuota pengunjung; jangan mengisi L2.E5.INTENSITAS).

**K-23a Jam orang dan jam alat.**
- Jam orang tipe = jumlah terjual tipe × jam staf per satuan (0,25 per pengunjung; 12 per slot).
- Jam alat tipe = jumlah terjual tipe × jam alat per satuan (0,05 per pengunjung; 6 per slot).

Kebutuhan staf (jam orang kedua tipe ÷ (jam kerja per orang per hari × hari kerja)) dan jam orang tersedia hanya pembanding; tidak memengaruhi laporan. **Jumlah** pekerja harian lepas (25, 8, 15 orang) juga tidak menggerakkan biaya: upah harian dihitung dari jam orang (K-52).
Input: L3.OPS55.JAM_ORANG_PENGUNJUNG, L3.OPS55.JAM_ORANG_SLOT (mengisi L2.E5.JAM_ORANG_UNIT), L3.OPS55.HARIAN_LEPAS (mengisi L2.E5.HC_HARIAN), L2.E5.JAM_ALAT_UNIT, L2.E5.JAM_ORANG_HARI. Jangan mengisi L2.E5.JAM_ORANG_UNIT dan L2.E5.HC_HARIAN.

---

## D. Bahan dan energi

**K-24 Pemakaian bahan.** Per bahan, dalam satuan:
- bahan makanan minuman = transaksi makanan dan minuman × 0,35;
- stok merchandise = transaksi merchandise × 1;
- bahan kimia kolam = pengunjung terjual × 0,02 kg.

Slot venue dan wahana berbayar tidak memakai bahan (resepnya kosong).
Input: L3.OPS55.RESEP_FNB, L3.OPS55.RESEP_MERCH (mengisi L2.E5.RESEP_LAYANAN), L3.OPS55.KIMIA_PENGUNJUNG (mengisi L2.E5.RESEP_UNIT). Sel lain L2.E5.RESEP_UNIT dan L2.E5.RESEP_LAYANAN kosong.

**K-26 Pembelian bahan.** Per bahan:
- Target stok akhir = pemakaian bulan berikut (K-03) × hari stok bahan (7, 45, 30 hari) ÷ hari kalender **bulan itu**.
- Pembelian (satuan) = pemakaian bulan itu + target stok akhir − stok bulan lalu, minimal nol.
- Stok akhir = stok bulan lalu + pembelian − pemakaian.
- Pembelian (Rp) = pembelian satuan × harga bahan bulan itu.

Harga bahan = (harga rupiah + harga USD × kurs) × (1 + skenario bahan). Tidak diindeks inflasi. Hanya harga bahan makanan minuman yang berubah (40.000 menjadi 41.500 di Maret).
Input: L2.E5.DIO_BAHAN, L3.OPS55.HARGA_FNB, L3.OPS55.HARGA_MERCH, L3.OPS55.HARGA_KIMIA (ketiganya mengisi L2.E5.HARGA_LOKAL; jangan mengisi L2.E5.HARGA_LOKAL), L2.E5.HARGA_USD (kosong).
Saldo awal: L2.E5.STOK_UNIT per bahan.

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp bulan lalu + pembelian Rp) ÷ (stok bulan lalu + pembelian satuan). Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo bulan lalu + pembelian Rp − pemakaian Rp. Bahan kimia menjadi biaya bahan tipe kuota pengunjung; bahan makanan minuman dan stok merchandise menjadi biaya bahan lini layanannya masing-masing. Di TB, pemakaian Rp ketiga bahan didebit ke akun HPP dan mengurangi PERS_BAHAN (O.2).
Saldo awal: L2.E5.SALDO_BAHAN per bahan.

**K-28 Energi langsung.** Dibebankan langsung, tidak lewat pool dan tidak lewat persediaan. Per tipe = jumlah terjual tipe × (listrik per satuan × harga listrik + air per satuan × harga air) × indeks inflasi × (1 + skenario energi). Pemakaian: 1,5 kWh dan 0,08 m³ per pengunjung; 250 kWh dan 3 m³ per slot. Harga 1.450 per kWh dan 12.000 per m³. **Kedua** tipe punya energi langsung; ketiga lini layanan tidak. Biaya ini dibayar dengan faktur: masuk dasar akrual (K-66), dasar pembelian non-bahan (K-81), dan utang lain-lain (K-92).
Input: L2.E5.ENERGI_UNIT, L2.E5.HARGA_ENERGI (diisi langsung), L2.E5.ENERGI_UNIT_Q (kosong).

---

## E. Upah langsung, overhead operasi, dan beban pokok

**K-29 Pool overhead operasi.** Sepuluh pool, dengan sifat dan basis alokasi:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | SEMI | jam orang |
| 2 | Staf operasi | Biaya SDM kelompok STAF_PABRIK | TETAP | jam orang |
| 3 | Penyusutan aset operasi | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK | TETAP | jam alat |
| 4 | Listrik fasilitas | Bagian dasar: listrik fasilitas bulanan × indeks inflasi × (1 + skenario energi) | SEMI | jam alat |
| 5 | Air dan utilitas | Bagian dasar: air fasilitas bulanan × indeks inflasi | SEMI | pengunjung dan slot terjual |
| 6 | Pemeliharaan peralatan | Bagian dasar: perawatan preventif wahana bulanan × indeks inflasi | SEMI | jam alat |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas tersedia |
| 8 | Kebersihan dan keamanan | Dasar × indeks inflasi | TETAP | luas tersedia |
| 9 | Keselamatan dan mutu | Dasar × indeks inflasi | TETAP | pengunjung dan slot terjual |
| 10 | Asuransi operasi | Asuransi wahana dan pengunjung × indeks inflasi | TETAP | jam alat |

Porsi biaya bersama engine = 1 karena paket hanya berisi satu engine. Porsi ini dikalikan ke pool 1, 2, 3, dan ke upah langsung (K-33). Listrik dan air per pengunjung dan per slot (K-28) serta bahan kimia (K-24) **tidak** masuk pool.
Input: L3.OPS55.LISTRIK_TETAP (mengisi L2.E5.POOL_LISTRIK_DASAR), L3.OPS55.AIR_TETAP (mengisi L2.E5.POOL_AIR_DASAR), L3.OPS55.PERAWATAN_WAHANA (mengisi L2.E5.POOL_PEML_ALAT_DASAR), L3.OPS55.ASURANSI_WAHANA (mengisi L2.E5.POOL_ASURANSI_DASAR), L2.E5.POOL_PEML_BANG_DASAR, L2.E5.POOL_KEBERSIHAN_DASAR, L2.E5.POOL_MUTU_DASAR, L2.E5.PORSI_BERSAMA. Jangan mengisi keempat baris dasar yang diisi lapis khusus.

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per satuan basis alokasinya, pada harga awal. Basisnya **berbeda antarpool**:
- pool 4 (listrik fasilitas): 20.000 × jumlah jam alat kedua tipe (K-23a) × indeks inflasi × (1 + skenario energi);
- pool 5 (air dan utilitas): 300 × jumlah pengunjung dan slot terjual (K-21) × indeks inflasi;
- pool 6 (pemeliharaan peralatan): 12.000 × jumlah jam alat kedua tipe × indeks inflasi.

Perlakuannya:
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk dasar akrual (K-66), dasar pembelian non-bahan (K-81), dan utang lain-lain (K-92).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke tipe menurut porsi basis pool asalnya: pool 4 dan 6 menurut jam alat tipe, pool 5 menurut jumlah terjual tipe. Tanpa faktor serap. Ia menambah overhead per tipe (K-32 langkah 5).

Input: L2.E5.POOL_LISTRIK_TARIF, L2.E5.POOL_AIR_TARIF, L2.E5.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu (pool 1: 20%, pool 4: 50%, pool 5: 40%, pool 6: 30%). Sisanya bagian tetap. Pool lain tidak punya porsi variabel, jadi seluruhnya tetap.
Input: L2.E5.POOL_VAR_PCT.

**K-31 Okupansi normal dan beban kapasitas menganggur.** Faktor serap = okupansi total (K-21) ÷ okupansi normal (0,65), paling besar 1. Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Jumlah bagian tetap yang tidak terserap langsung menjadi "beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak dibebankan ke tipe. Di masukan ini faktor serap 1 di Januari dan Maret (menganggur nol) dan sekitar 0,795 di Februari (menganggur sekitar 192 juta). Bila suatu pool tidak punya basis sama sekali, bagian variabel dan bagian terserapnya juga masuk beban ini; tidak terjadi di masukan ini.
Input: L2.E5.OKUPANSI_NORMAL.

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke tipe menurut porsi basis tipe itu terhadap jumlah basis kedua tipe: jam orang atau jam alat (K-23a), pengunjung dan slot terjual (K-21), atau luas tersedia (K-20).
5. Tambahkan bagian mengikuti kegiatan per tipe (K-29a). Hasilnya overhead per tipe.

Tidak ada alokasi bertahap antarpool. Ketiga lini layanan tidak menerima alokasi pool.

**K-33 Upah langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian, THR, bonus, BPJS) × porsi biaya bersama dialokasikan ke tipe menurut porsi jam orang tipe terhadap jumlah jam orang kedua tipe. Tidak terkena faktor serap. Lini layanan tidak menerima upah langsung.

**K-34 Beban pokok per tipe dan per layanan.**
- Per tipe = biaya bahan tipe (K-27; bahan kimia, hanya kuota pengunjung) + upah langsung tipe (K-33) + energi langsung tipe (K-28) + overhead tipe (K-32).
- Per lini layanan = biaya bahan lini itu (K-27). Wahana berbayar nol.

Seluruh biaya operasi bulan itu menjadi beban pokok bulan itu. Persediaan hanya ketiga bahan.

**K-36 Varians biaya operasi.** Pada bulan BP varians nol.
Input: L2.E5.BIAYA_OPS_GL, L2.E5.PAKAI_GL, L2.E5.PDPT_GL (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok kedua tipe + jumlah beban pokok ketiga lini layanan + beban kapasitas menganggur (K-31) + varians (nol) + pos blok yang tidak dipakai (nol, K-17). Komisi agen **tidak** termasuk; ia ada di beban penjualan.

**K-38 Biaya operasi tunai engine.** Istilah ini dipakai di K-66, K-81, dan K-92. Isinya: pool 4 sampai 10, **termasuk** bagian mengikuti kegiatan pool 4–6 (K-29a), + energi langsung kedua tipe (K-28). **Tidak** termasuk pool 1 sampai 3 (SDM dan penyusutan), upah langsung, dan pembelian bahan (termasuk bahan kimia).
