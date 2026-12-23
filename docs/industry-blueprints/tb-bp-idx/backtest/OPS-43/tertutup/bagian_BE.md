## B. Penjualan dan pendapatan

**K-10 Pendapatan kotor kapasitas.** Per tipe × pelanggan = satuan waktu ditagih (K-22) × tarif efektif × (1 + skenario harga). Pendapatan diakui pada bulan kapasitas dipakai, bukan saat kas diterima. Tarif efektif per satuan waktu **tidak diisi langsung**; ia = tarif dermaga (K-10a) + tarif tumpuk efektif (K-10b). Untuk setiap tipe paling banyak satu dari keduanya tidak nol:
- `dermaga tambat`: hanya tarif dermaga;
- `lapangan penumpukan`: hanya tarif tumpuk efektif;
- `alat bongkar muat`: keduanya nol. Pemakaian alat **tidak** menghasilkan pendapatan kapasitas; imbalannya ditagih per ton lewat layanan bongkar muat (K-15).

Input: L2.E5.TARIF (diisi otomatis dari K-10a dan K-10b; jangan diisi).

**K-10a Tarif dermaga per meter-jam.** Per tipe × pelanggan = tarif tambat pelanggan (Rp per GT per etmal) × GT kapal per meter dermaga tipe itu ÷ jam per etmal. GT per meter hanya diisi untuk dermaga, jadi tarif ini nol di tipe lain.
Contoh pelanggan kontrak: 110 × 65 ÷ 24.
Input: L3.OPS43.TARIF_TAMBAT, L3.OPS43.GT_PER_METER, L3.OPS43.JAM_ETMAL.

**K-10b Tarif tumpuk efektif per m²-hari fisik.** Lapangan dijual per m²-hari yang benar-benar terpakai, termasuk hari bebas. Karena hari bebas tidak ditagih, tarifnya diratakan:
1. porsi hari bebas pelanggan = hari bebas ÷ hari tumpuk rata-rata (dwell), paling besar 1;
2. tarif rata-rata hari berbayar = (1 − porsi hari lanjut) × tarif tahap dasar + porsi hari lanjut × tarif tahap lanjut;
3. tarif tumpuk efektif = (1 − porsi hari bebas) × tarif rata-rata hari berbayar.

Porsi hari lanjut adalah porsi terhadap hari **berbayar**, bukan terhadap semua hari. Tarif tahap dasar dan lanjut hanya diisi untuk lapangan.
Input: L3.OPS43.HARI_BEBAS, L3.OPS43.DWELL_RATA, L3.OPS43.PORSI_HARI_LANJUT, L3.OPS43.TARIF_TUMPUK_DASAR, L3.OPS43.TARIF_TUMPUK_LANJUT.

**K-11 Potongan (diskon nota).** Potongan = pendapatan kotor kapasitas × persen diskon nota, per tipe × pelanggan, dipotong di faktur. Mengurangi pendapatan dan dasar PPN. Di masukan hanya diisi untuk pelanggan kontrak, di dermaga dan lapangan. Pendapatan layanan tidak didiskon.
Input: L3.OPS43.DISKON_NOTA (mengisi L2.E5.DISKON_PCT; jangan mengisi L2.E5.DISKON_PCT).

**K-12 Klaim susut atau kerusakan barang.** Klaim = (pendapatan kotor kapasitas − potongan) × persen klaim, per tipe × pelanggan. Jadi dasarnya pendapatan **setelah** potongan, bukan nilai barang. Klaim mengurangi pendapatan dan dasar PPN pada bulan itu. Di masukan hanya diisi untuk lapangan. Pendapatan layanan tidak kena klaim.
Input: L3.OPS43.KLAIM_SUSUT_PCT (mengisi L2.E5.KLAIM_PCT; jangan mengisi L2.E5.KLAIM_PCT).

**K-13 Retur dan beban penjualan khusus.** Tidak ada retur. Beban penjualan khusus engine diisi sebagai nominal per pelanggan per bulan (tidak diindeks). Ia disajikan di beban penjualan (K-44), kena PPN masukan (K-81), dan masuk utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L2.E5.BEBAN_JUAL_LAIN.

**K-14 Pendapatan neto kapasitas.** Per tipe × pelanggan = pendapatan kotor − potongan − klaim. Untuk alat nilainya nol.

**K-15 Layanan.** Tiga lini layanan: jasa kapal (per kunjungan kapal), bongkar muat (per ton), timbang dan gerbang (per truk). Volume tiap lini per pelanggan dihitung di K-23. Pendapatan layanan per lini × pelanggan = volume layanan × tarif layanan lini itu untuk pelanggan itu × (1 + skenario harga). Tidak ada potongan dan klaim atas layanan. Tarif tidak diindeks.
Input: L3.OPS43.TARIF_JASA_KAPAL, L3.OPS43.TARIF_BONGKAR_MUAT, L3.OPS43.TARIF_GERBANG (masing-masing per pelanggan; ketiganya mengisi L2.E5.TARIF_LAYANAN; jangan mengisi L2.E5.TARIF_LAYANAN).

**K-16 Pendapatan neto per pelanggan dan pendapatan total.** Pendapatan neto pelanggan = jumlah pendapatan neto kapasitas semua tipe (K-14) + jumlah pendapatan layanan semua lini (K-15) − amortisasi insentif kontrak (nol, K-17). Angka inilah dasar komisi (K-41). Dasar tagihan untuk piutang (K-90) dan dasar PPN keluaran (K-80) berangkat dari angka ini dan disesuaikan dengan pembayaran di muka (K-18).
Pendapatan bersih di laporan = jumlah pendapatan neto kedua pelanggan. Tidak ada penjualan produk sampingan dan tidak ada pelanggan internal.
Input: L2.E5.PORSI_INTERNAL (kosong).

**K-17 Blok yang tidak dipakai bisnis ini.** Semuanya netral (input kosong, tidak menghasilkan angka):
- pungutan atas nama pihak ketiga;
- pendapatan sewa garis lurus di atas tagihan;
- insentif kontrak yang ditangguhkan;
- properti investasi yang dikelola engine;
- seluruh blok konsesi (konstruksi, hak konsesi, piutang konsesi, bagi hasil, liabilitas konsesi, provisi pemeliharaan besar, kompensasi, denda pelayanan, biaya layanan pembayaran);
- seluruh blok konten tayang.

Dimensi perjanjian konsesi dan judul konten tidak diberi anggota.

Dua aturan blok konsesi berikut juga tidak hidup di paket ini, karena biaya konstruksi, saldo hak konsesi, dan tarif kapitalisasinya kosong:
- saldo utang kontraktor pembangunan konsesi = tagihan bulan itu (biaya konstruksi + PPN masukannya) × hari bayar kontraktor ÷ hari kalender, tetapi paling banyak saldo bulan lalu + tagihan bulan itu;
- bunga pinjaman yang dikapitalisasi ke hak konsesi mengurangi beban keuangan dan dicatat di akun pengurang tersendiri, `KAPITALISASI_BUNGA` (bagian O.2).

Input (semuanya kosong): L2.E5.PUNGUT_PCT, L2.E5.TARIF_SELISIH, L2.E5.INSENTIF_BAYAR, L2.E5.MASA_INSENTIF, L2.E5.CAPEX_PROPERTI, L2.E5.KONSESI, L2.E5.MODE_KONSESI, L2.E5.PORSI_DIJAMIN, L2.E5.BIAYA_KONSTRUKSI, L2.E5.MARGIN_KONSTRUKSI, L2.E5.PORSI_KANAL_KONSTR, L2.E5.HARI_BAYAR_KONTRAKTOR, L2.E5.TARIF_KAPITAL, L2.E5.KEWAJIBAN_KONSESI, L2.E5.PORSI_LALIN, L2.E5.SISA_LALIN, L2.E5.SISA_BULAN, L2.E5.PORSI_GARIS_LURUS, L2.E5.TARIF_EFEKTIF, L2.E5.TERIMA_KETERSEDIAAN, L2.E5.PCT_BAGI, L2.E5.TARIF_AKRESI_LIAB, L2.E5.BAYAR_KONSESI, L2.E5.ESTIMASI_PEML, L2.E5.SIKLUS_BULAN, L2.E5.DISKONTO_PROVISI, L2.E5.PAKAI_PROVISI, L2.E5.KLAIM_KOMPENSASI, L2.E5.PORSI_KANAL_KOMP, L2.E5.TERIMA_KOMPENSASI, L2.E5.HARI_PELANGGARAN, L2.E5.DENDA_HARI, L2.E5.PCT_BIAYA_BAYAR, L2.E5.JUDUL, L2.E5.KAP_KONTEN, L2.E5.TAYANG, L2.E5.SISA_TAYANG, L2.E5.NILAI_PULIH.

**K-18 Pembayaran diterima di muka.** Di masukan hanya pelanggan kontrak: 300 juta diterima Januari dengan masa 3 bulan. Kebijakannya:
- Pembayaran dicatat sebagai liabilitas "pendapatan diterima di muka" per pelanggan pada bulan diterima. Kasnya masuk bulan itu.
- Pembayaran ini **tidak menambah pendapatan**. Pendapatan tetap diakui dari pemakaian (K-10 sampai K-16).
- Setiap penerimaan dibagi rata selama masa (bulan) yang berlaku pada bulan penerimaan itu, **mulai bulan penerimaan itu sendiri**. Bagian bulan itu = jumlah (penerimaan ÷ masanya) atas semua penerimaan sejak Januari 2027 yang masanya masih berjalan. Penerimaan bulan j bermasa n ikut dihitung pada bulan j, j+1, sampai j+n−1. Hasilnya disebut **pembayaran di muka yang diperhitungkan** bulan itu.
- Saldo pendapatan diterima di muka = saldo bulan lalu + penerimaan − yang diperhitungkan. Saldo pembuka tidak ikut diperhitungkan oleh aturan ini (di masukan saldo pembukanya nol).
- Yang diperhitungkan bulan itu mengurangi dasar tagihan pelanggan (K-90), karena bagian pendapatan itu sudah dibayar. Ia juga mengurangi dasar PPN keluaran, sedangkan penerimaan bulan itu menambah dasar PPN keluaran (K-80): PPN terutang saat uang muka diterima.
- Saldonya masuk liabilitas modal kerja (K-96).

Yang diperhitungkan tidak dibatasi pendapatan neto pelanggan (hanya diperiksa, memo).
Input: L2.E5.TERIMA_MUKA, L2.E5.MASA_MUKA.
Saldo awal: L2.E5.SALDO_MUKA per pelanggan.

**K-19 Uang jaminan pelanggan.** Saldo uang jaminan per pelanggan = saldo bulan lalu + diterima − dikembalikan − dipotong. Penerimaan dan pengembalian adalah kas bulan itu; pemotongan tidak menimbulkan kas baru. Jumlah yang dipotong (hangus) diakui sebagai pendapatan lain-lain pada bulan itu (K-100), tanpa PPN. Saldonya masuk liabilitas modal kerja (K-96). Saldo pelanggan kontrak tetap sebesar saldo pembukanya karena tidak ada mutasi.
Input: L2.E5.DEPOSIT_TERIMA, L2.E5.DEPOSIT_KEMBALI, L2.E5.DEPOSIT_POTONG.
Saldo awal: L2.E5.SALDO_DEPOSIT per pelanggan.

**K-19a Aset kontrak (pendapatan masih harus ditagih).** Saldo per pelanggan = pendapatan neto **kapasitas** pelanggan itu bulan itu (jumlah semua tipe, K-14: tambat dan tumpuk; **tanpa** layanan) × hari layanan selesai belum bernota ÷ hari kalender. Saldo dihitung ulang setiap bulan, tanpa PPN, dan **tidak mengurangi** piutang usaha (K-90). Masuk aset modal kerja (K-95).
Input: L3.OPS43.HARI_BELUM_NOTA (mengisi L2.E5.HARI_BELUM_TAGIH; jangan mengisi L2.E5.HARI_BELUM_TAGIH).
Saldo awal: L2.E5.ASET_KONTRAK per pelanggan.

---

## C. Kapasitas, permintaan, dan volume

**K-20 Kapasitas per tipe.** Berurutan:
1. Hari jual tipe = hari kalender − hari tutup tipe itu (di masukan hanya lapangan di Maret, 2 hari).
2. Jam hilang karena terminal = jam henti alat × (1 − porsi henti karena pelanggan). Jam henti yang disebabkan pelanggan tidak mengurangi kapasitas.
3. Ketersediaan fisik = 1 − (jam turun karena perawatan + jam hilang karena terminal) ÷ (hari jual × jam operasi per hari). Pembaginya jam operasi **satu unit** dalam sebulan, tidak dikali jumlah unit; isian jam turun dan jam henti adalah jam rata-rata per unit.
4. Kapasitas tidak siap = kapasitas fisik × (1 − ketersediaan fisik), dalam meter, unit alat, atau m². Boleh pecahan.
5. Unit tersedia = kapasitas fisik − kapasitas tidak siap.
6. Kapasitas bulan itu (satuan waktu) = unit tersedia × hari jual × jam operasi per hari. Untuk lapangan, jam operasi per hari diisi 1 karena satuannya m²-hari.
7. Luas tersedia tipe = unit tersedia × luas per satuan kapasitas (dasar alokasi pool, K-29).

Input: L3.OPS43.KAPASITAS_FISIK (mengisi L2.E5.UNIT_FISIK), L3.OPS43.JAM_OPERASI_HARI (mengisi L2.E5.PUTARAN), L3.OPS43.LUAS_PER_UNIT (mengisi L2.E5.LUAS_UNIT), L3.OPS43.JAM_TURUN_ALAT, L3.OPS43.JAM_HENTI_ALAT, L3.OPS43.PORSI_HENTI_PELANGGAN (hasil langkah 4 mengisi L2.E5.UNIT_TUTUP), L2.E5.HARI_TUTUP. Jangan mengisi L2.E5.UNIT_FISIK, L2.E5.PUTARAN, L2.E5.LUAS_UNIT, dan L2.E5.UNIT_TUTUP.

**K-21 Permintaan, terjual, ditolak, okupansi.** Permintaan per tipe × pelanggan = input permintaan × (1 + skenario volume).
- Bila jumlah permintaan kedua pelanggan untuk suatu tipe tidak melebihi kapasitas tipe itu, terjual = permintaan.
- Bila melebihi, permintaan dipenuhi **pro rata**: terjual per pelanggan = permintaan pelanggan × kapasitas tipe ÷ jumlah permintaan tipe. Tidak dibulatkan. Di masukan ini terjadi pada lapangan di Februari.
- Ditolak = permintaan − terjual.
- Okupansi tipe = jumlah terjual tipe ÷ kapasitas tipe.
- Okupansi total = jumlah terjual ketiga tipe ÷ jumlah kapasitas ketiga tipe. Meter-jam, jam alat, dan m²-hari **dijumlah lurus** walaupun satuannya berbeda.

Kapasitas tiap tipe berdiri sendiri: kekurangan di satu tipe tidak mengurangi penjualan tipe lain.
Input: L3.OPS43.JAM_DIMINTA (mengisi L2.E5.PERMINTAAN; jangan mengisi L2.E5.PERMINTAAN).

**K-22 Satuan waktu ditagih.** Ditagih = yang lebih besar antara terjual dan minimum tagihan kontrak. Minimum kontrak kosong di masukan ini, jadi ditagih selalu sama dengan terjual.
Input: L2.E5.MIN_TAGIH (kosong).

**K-22a Shift tambahan.** Engine ini tidak punya blok shift cadangan. Tidak ada biaya berjenjang karena shift.

**K-23 Volume layanan.** Volume layanan per lini × pelanggan = jumlah atas tipe dari (satuan waktu **terjual** tipe × pelanggan × intensitas lini itu pada tipe itu). Volume per lini = jumlah kedua pelanggan. Intensitas **tidak diisi langsung**:

| Lini | Tipe pendorong | Intensitas per satuan waktu terjual |
|---|---|---|
| jasa kapal | dermaga | kunjungan per meter-jam = 1 ÷ (jam tambat per kunjungan × meter dermaga per kapal) |
| bongkar muat | alat | ton per jam alat = produktivitas alat |
| timbang dan gerbang | alat | truk per jam alat = produktivitas alat ÷ ton per truk |
| timbang dan gerbang | lapangan | truk per m²-hari = kepadatan tumpukan ÷ (dwell × ton per truk) |

Pasangan lain nol. Volume timbang dan gerbang adalah **jumlah** truk dari alat dan truk dari lapangan. Tarif dan volume layanan memakai terjual, jadi m²-hari yang ditolak tidak menghasilkan truk.
Input: L3.OPS43.JAM_TAMBAT_KUNJUNGAN, L3.OPS43.METER_PER_KAPAL, L3.OPS43.PRODUKTIVITAS_ALAT, L3.OPS43.TON_PER_TRUK, L3.OPS43.KEPADATAN_TUMPUK, L3.OPS43.DWELL_RATA (hasilnya mengisi L2.E5.INTENSITAS; jangan mengisi L2.E5.INTENSITAS).

**K-23a Jam orang dan jam alat.**
- Jam orang tipe = jumlah terjual tipe (kedua pelanggan) × jam orang per satuan waktu. Untuk alat, jam orang per jam alat = orang per regu + jam mekanik per jam alat (4 + 0,3). Untuk dermaga dan lapangan diisi langsung (0,002 dan 0,0005).
- Jam alat tipe = jumlah terjual tipe × jam alat per satuan waktu. Hanya diisi untuk `alat bongkar muat` (1), jadi jam alat dermaga dan lapangan nol, dan jumlah jam alat = jam alat terjual.

Kebutuhan operator (jam orang semua tipe ÷ (jam kerja per orang per hari × hari kerja)) dan jam orang tersedia hanya pembanding; tidak memengaruhi laporan.
Input: L3.OPS43.ORANG_PER_REGU, L3.OPS43.JAM_MEKANIK_PER_JAM (jumlahnya mengisi L2.E5.JAM_ORANG_UNIT untuk alat; jangan mengisi sel alat), L2.E5.JAM_ORANG_UNIT (dermaga dan lapangan), L2.E5.JAM_ALAT_UNIT, L2.E5.JAM_ORANG_HARI, L2.E5.HC_HARIAN.

---

## D. Bahan dan solar

**K-24 Pemakaian bahan.** Dua jalur:
- `suku cadang alat` menurut tipe: jumlah jam alat terjual × suku cadang per jam alat;
- `air bersih` menurut layanan: jumlah kunjungan kapal kedua pelanggan (volume jasa kapal, K-23) × air per kunjungan (ton).

Sel pemakaian lain kosong.
Input: L3.OPS43.SUKU_CADANG_PER_JAM (mengisi L2.E5.RESEP_UNIT untuk alat dan suku cadang), L3.OPS43.AIR_PER_KUNJUNGAN (mengisi L2.E5.RESEP_LAYANAN untuk jasa kapal dan air bersih). L2.E5.RESEP_UNIT dan L2.E5.RESEP_LAYANAN sel lain kosong.

**K-26 Pembelian bahan.** Per bahan:
- Target stok akhir = pemakaian bulan berikut (K-03) × hari stok bahan ÷ hari kalender **bulan itu**.
- Pembelian (satuan) = pemakaian bulan itu + target stok akhir − stok bulan lalu, minimal nol.
- Stok akhir = stok bulan lalu + pembelian − pemakaian.
- Pembelian (Rp) = pembelian satuan × harga bahan bulan itu.

Harga bahan = (harga rupiah + harga USD × kurs) × (1 + skenario bahan). Harga tanpa PPN dan tidak diindeks inflasi. Harga air berubah di Maret; harga suku cadang tetap.
Input: L2.E5.DIO_BAHAN, L2.E5.HARGA_LOKAL (air bersih), L3.OPS43.HARGA_SUKU_CADANG (mengisi L2.E5.HARGA_LOKAL untuk suku cadang; jangan mengisi sel itu), L2.E5.HARGA_USD (kosong).
Saldo awal: L2.E5.STOK_UNIT per bahan.

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp bulan lalu + pembelian Rp) ÷ (stok bulan lalu + pembelian satuan). Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo bulan lalu + pembelian Rp − pemakaian Rp. Suku cadang menjadi biaya bahan tipe alat; air bersih menjadi biaya bahan lini jasa kapal.
Saldo awal: L2.E5.SALDO_BAHAN per bahan.

**K-28 Solar (energi langsung).** Dibebankan langsung ke tipe alat, tidak lewat pool dan tidak lewat persediaan: jumlah jam alat terjual × solar per jam alat (liter) × harga solar × indeks inflasi × (1 + skenario energi). Dermaga, lapangan, dan lini layanan tidak punya energi langsung. Biaya ini dibayar tunai dengan faktur: masuk dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
Input: L3.OPS43.SOLAR_PER_JAM (mengisi L2.E5.ENERGI_UNIT untuk alat), L3.OPS43.HARGA_SOLAR (mengisi L2.E5.HARGA_ENERGI), L2.E5.ENERGI_UNIT_Q (kosong). Jangan mengisi L2.E5.ENERGI_UNIT dan L2.E5.HARGA_ENERGI.

---

## E. Upah langsung, overhead operasi, dan beban pokok

**K-29 Pool overhead operasi.** Sepuluh pool, dengan sifat dan basis alokasi:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | SEMI | jam orang |
| 2 | Staf operasi | Biaya SDM kelompok STAF_PABRIK | TETAP | jam orang |
| 3 | Penyusutan aset operasi | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK | TETAP | jam alat |
| 4 | Listrik fasilitas | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam alat |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | satuan waktu terjual |
| 6 | Pemeliharaan peralatan | Bagian dasar: dasar × indeks inflasi | SEMI | jam alat |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas tersedia |
| 8 | Kebersihan dan keamanan | Dasar × indeks inflasi | TETAP | luas tersedia |
| 9 | Keselamatan dan mutu | Dasar × indeks inflasi | TETAP | satuan waktu terjual |
| 10 | Asuransi operasi | Dasar × indeks inflasi | TETAP | jam alat |

Porsi biaya bersama engine = 1 karena paket hanya berisi satu engine. Porsi ini dikalikan ke pool 1, 2, 3, dan ke upah langsung (K-33).
Karena jam alat hanya ada di tipe alat, pool 3, 4, 6, dan 10 seluruhnya (bagian yang terserap) jatuh ke `alat bongkar muat`, termasuk penyusutan dermaga dan lapangan.
Input: L2.E5.POOL_LISTRIK_DASAR, L2.E5.POOL_AIR_DASAR, L2.E5.POOL_PEML_ALAT_DASAR, L2.E5.POOL_PEML_BANG_DASAR, L2.E5.POOL_KEBERSIHAN_DASAR, L2.E5.POOL_MUTU_DASAR, L2.E5.POOL_ASURANSI_DASAR, L2.E5.PORSI_BERSAMA.

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per satuan basis alokasinya, pada harga awal. Basisnya **berbeda antarpool**:
- pool 4 (listrik fasilitas): tarif × jumlah jam alat (K-23a) × indeks inflasi × (1 + skenario energi);
- pool 5 (air dan utilitas): tarif × jumlah satuan waktu terjual **ketiga tipe** (meter-jam + jam alat + m²-hari dijumlah lurus, K-21) × indeks inflasi;
- pool 6 (pemeliharaan peralatan): tarif × jumlah jam alat × indeks inflasi.

Perlakuannya:
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk akrual (K-66), dasar PPN masukan (K-81), dan utang lain-lain (K-92).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke tipe menurut porsi basis pool asalnya: pool 4 dan 6 menurut jam alat (jadi seluruhnya ke alat); pool 5 menurut satuan waktu terjual tipe terhadap jumlahnya. Tanpa faktor serap. Ia menambah overhead per tipe (K-32 langkah 5).

Input: L2.E5.POOL_LISTRIK_TARIF, L2.E5.POOL_AIR_TARIF, L2.E5.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel (2, 3, 7, 8, 9, 10) seluruhnya tetap.
Input: L2.E5.POOL_VAR_PCT.

**K-31 Okupansi normal dan beban kapasitas menganggur.** Faktor serap = okupansi total (K-21) ÷ okupansi normal, paling besar 1. Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Jumlah bagian tetap yang tidak terserap langsung menjadi "beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak dibebankan ke tipe. Di masukan ini faktor serap 1 di Januari dan Februari, dan di bawah 1 di Maret. Bila suatu pool tidak punya basis sama sekali (jumlah basis semua tipe nol), bagian variabel dan bagian terserapnya juga masuk beban kapasitas menganggur; ini tidak terjadi di masukan ini.
Input: L2.E5.OKUPANSI_NORMAL.

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke tipe menurut porsi basis tipe itu terhadap jumlah basis semua tipe: jam orang (K-23a), jam alat (K-23a), satuan waktu terjual (K-21), atau luas tersedia (K-20).
5. Tambahkan bagian mengikuti kegiatan per tipe (K-29a). Hasilnya overhead per tipe.

Tidak ada alokasi bertahap antarpool. Lini layanan tidak menerima alokasi pool. Solar dan upah langsung tidak masuk pool.

**K-33 Upah langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan upah TKBM, THR, bonus, BPJS) × porsi biaya bersama dialokasikan ke tipe menurut porsi jam orang tipe terhadap jumlah jam orang semua tipe. Tidak terkena faktor serap. Lini layanan tidak menerima upah langsung: upah TKBM bongkar muat pun ikut dialokasikan ke ketiga tipe lewat cara ini, sehingga sebagian kecil jatuh ke dermaga dan lapangan.

**K-34 Beban pokok per tipe dan per layanan.**
- Per tipe = biaya bahan tipe (K-27; hanya suku cadang di alat) + upah langsung tipe (K-33) + solar tipe (K-28; hanya alat) + overhead tipe (K-32).
- Per lini layanan = biaya bahan layanan (K-27; hanya air bersih di jasa kapal). Bongkar muat serta timbang dan gerbang nol.

Seluruh biaya operasi bulan itu menjadi beban pokok bulan itu. Persediaan hanya air bersih dan suku cadang.

**K-36 Varians biaya operasi.** Pada bulan BP varians nol.
Input: L2.E5.BIAYA_OPS_GL, L2.E5.PAKAI_GL, L2.E5.PDPT_GL (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok ketiga tipe + jumlah beban pokok ketiga lini layanan + beban kapasitas menganggur (K-31) + varians (nol) + pos blok yang tidak dipakai (nol, K-17).

**K-38 Biaya operasi tunai engine.** Istilah ini dipakai di K-66, K-81, dan K-92. Isinya: pool 4 sampai 10, **termasuk** bagian mengikuti kegiatan pool 4–6 (K-29a), + solar (K-28). **Tidak** termasuk pool 1 sampai 3 (SDM dan penyusutan), upah langsung, dan pembelian bahan.

---

