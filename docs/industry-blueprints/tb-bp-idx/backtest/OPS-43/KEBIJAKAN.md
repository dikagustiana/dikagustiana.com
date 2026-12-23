# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-43 (terminal bongkar muat curah dan umum: dermaga tambat per meter-jam, alat bongkar muat per jam alat, lapangan penumpukan per m²-hari, dengan jasa kapal, bongkar muat per ton, serta timbang dan gerbang)

Paket: lapis 1 umum, engine E5 (penjualan kapasitas per satuan waktu: unit tersedia, okupansi, tarif, layanan tambahan), lapis khusus OPS-43 (kapasitas tidak siap dari jam turun dan jam henti alat, tarif dermaga dari tarif per GT per etmal, tarif tumpuk dari hari bebas dan tahap tarif, intensitas layanan dari pola kunjungan kapal, produktivitas alat, dan muatan truk). Satu engine, tanpa eliminasi antar-engine.
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N adalah kebijakan lapis umum; yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, jadi jangan menyalin hitungan paket lain untuk nomor itu tanpa membaca ulang. Bagian B sampai E khusus engine E5 dan lapis khusus OPS-43. Urutan hitung yang aman: C (kapasitas dan volume), B (tarif dan pendapatan), D (bahan dan solar), H (SDM; butuh jam orang dan ton dari C), I dan J (aset, sewa), E (pool dan beban pokok), lalu F, G, dan K sampai N.

Istilah tetap di dokumen ini:
- **tipe** = sumber daya yang dijual: `dermaga tambat`, `alat bongkar muat`, `lapangan penumpukan`;
- **pelanggan** = `pemilik barang kontrak`, `pemilik barang spot` ("kanal" di lapis umum);
- **satuan waktu** = meter-jam untuk dermaga, jam alat untuk alat, m²-hari untuk lapangan;
- **lini layanan** = `jasa kapal`, `bongkar muat`, `timbang dan gerbang`.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan jual kapasitas adalah satuan waktu per tipe (lihat istilah di atas); satuan layanan adalah kunjungan kapal, ton, dan truk; bahan dalam ton (air) dan satuan (suku cadang); solar dalam liter. Tidak ada pembulatan di langkah antara: unit, kunjungan, truk, dan orang boleh pecahan. Hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif jasa, harga bahan, dan harga solar adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, aset kontrak, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03† Nilai bulan berikut di bulan terakhir.** Target stok bahan (K-26) memakai pemakaian bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Pengecualian: batas upah BPJS yang kosong berarti tanpa batas (K-55), dan sisa masa saldo pembuka biaya dibayar di muka yang kosong berarti sama dengan masa manfaat (K-65). Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral). Isian berperiode menimpa isian `*` untuk bulan itu saja.

**K-05† Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (di masukan: 6, 5, 5). Di engine ini hari kerja hanya dipakai pembanding kebutuhan operator (K-23a); kapasitas memakai hari jual (K-20) dan semua saldo berbasis hari memakai hari kalender.
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians beban pokok dan semua pembanding aktual tidak menambah angka apa pun pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya (inflasi 0,4%, 0,3%, 0,5%; kenaikan upah 4% di Februari). Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi indeks upah 1 di Januari, dan 1,04 di Februari dan Maret. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead operasi tunai (pool 4 sampai 10) dan ketiga tarif pool (K-29, K-29a), dan biaya solar (K-28).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam harian, dan upah TKBM per ton (K-52).
- Tidak diindeks (nilai nominal bulan itu): tarif tambat, tarif tumpuk, tarif ketiga layanan, harga air dan harga suku cadang, beban penjualan khusus, listing, biaya bersama, sewa, angsuran, dan pos lain yang diisi per bulan.

Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong (di masukan ini kosong). Bila diisi, faktor (1 + persen skenario) dikalikan ke: permintaan satuan waktu (SKEN_VOL); tarif efektif kapasitas dan tarif layanan (SKEN_HARGA); harga air dan suku cadang (SKEN_BAHAN); biaya solar dan pool listrik fasilitas, bagian dasar dan bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan upah TKBM (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD (kosong) dikonversi dengan kurs bulan itu. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada masukan ini seluruhnya kosong.
Input: L1.1.KURS, L2.E5.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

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

## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Satuan waktu terjual per pelanggan (semua tipe) × ongkos kirim per unit. Di OPS-43 ongkosnya kosong, jadi pos ini **nol**.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Pendapatan neto pelanggan (K-16) × persen komisi pelanggan itu (di masukan hanya `pemilik barang spot`, 1,5%). Dasarnya kapasitas **dan** layanan, sesudah potongan dan klaim, tanpa dikurangi pembayaran di muka. Dibayar tunai bulan itu, tanpa PPN masukan, tanpa utang, dan tanpa akrual.
Input: L1.8.KOMISI_PCT.

**K-42† Promosi.** Dasar promosi × indeks inflasi (dasar 12 juta per bulan). Kena PPN masukan dan masuk utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per pelanggan per bulan, tidak diindeks (di masukan hanya `pemilik barang kontrak`, 8 juta di Februari, misalnya biaya mengikuti tender). Kena PPN masukan dan masuk utang lain-lain, tidak masuk akrual.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman lapis umum (nol) + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (di masukan hanya kendaraan operasional, Januari dan Februari) + beban kerugian piutang (K-90; boleh negatif) + beban penjualan khusus engine (K-13).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-operasi, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini satu departemen (`keuangan dan umum`) dan delapan pos diisi: sewa kantor 15 juta, listrik dan air 4 juta, jasa profesional 25 juta, ATK 2,5 juta, TI 8 juta, telepon dan internet 3 juta, perjalanan 6 juta, perizinan 5 juta. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM (peralatan kantor).
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (40 juta × 25% per bulan). Tidak diindeks, dibayar tunai di bulan yang sama, tidak kena PPN, dan tidak masuk akrual maupun utang.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (regu operasi), TIDAK_LANGSUNG (mekanik dan pengawas), STAF_PABRIK (staf operasi terminal), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus; jumlah khusus kosong di OPS-43, jadi 14, 8, 6, 4, dan 8 orang tetap sepanjang horizon. Pekerja harian dan TKBM tidak dihitung per orang; biayanya mengikuti K-52. Jumlah orang **tidak** mengikuti kebutuhan operator (K-23a).
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (LANGSUNG 10%, TIDAK_LANGSUNG 5%, kelompok lain kosong).
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan upah TKBM.** Hanya untuk kelompok LANGSUNG, di atas gaji bulanannya.
- Upah harian = jam orang tipe yang berbasis upah JAM (K-23a; di masukan hanya `alat bongkar muat`, jadi jam alat terjual × 4,3) × tarif jam harian.
- Upah TKBM = jumlah ton bongkar muat kedua pelanggan (K-23) × upah TKBM per ton. Dihitung apa pun basis upah tipe.
- Upah harian dan TKBM = (upah harian + upah TKBM) × indeks upah × (1 + skenario upah).

Tipe berbasis BULANAN (dermaga dan lapangan) tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan. Tidak ada tipe berbasis BORONG, jadi tarif borongan per satuan waktu kosong. Engine ini tidak punya biaya shift tambahan (K-22a), jadi angka ini sudah angka akhir yang masuk ke biaya SDM.
Input: L2.E5.BASIS_UPAH (juga atribut di `anggota.csv`), L1.9.TARIF_JAM_HARIAN, L3.OPS43.TARIF_TKBM (mengisi L2.E5.TARIF_BORONG_Q untuk bongkar muat; jangan mengisi L2.E5.TARIF_BORONG_Q), L2.E5.TARIF_BORONG (kosong).

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok (dasar upah tanpa lembur). Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54† Bonus.** Sama dengan THR, memakai faktor bonus (2 untuk UMUM, 1 untuk kelompok lain) dan bulan bonus (di masukan: 12). Bulan bonus berada di luar horizon, jadi bonus hanya diakru dan utangnya bertambah setiap bulan tanpa pembayaran.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (JHT, JKK, JKM). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur, upah harian, dan upah TKBM. Di masukan ini batas Kesehatan (12 juta) mengikat untuk kelompok UMUM, dan batas JP (10 juta) mengikat untuk STAF_PABRIK dan UMUM.
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan TKBM bulan itu, hanya LANGSUNG) × hari gaji belum dibayar (4) ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor (12) ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas, tanpa beban. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian dan TKBM (hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah langsung per tipe (K-33), lalu ke beban pokok penjualan bulan itu;
- TIDAK_LANGSUNG ke pool 1 (K-29);
- STAF_PABRIK ke pool 2 (K-29);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60† Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil apa adanya dari register aset (saldo per 31 Des 2026), sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini perlengkapan lapangan baru (tujuan PABRIK, umur 60 bulan, nilai sisa 30 juta) dibelanjakan Januari (400 juta) dan Februari (200 juta) dan siap pakai Februari.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis, dihitung dari bulan perolehan. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (dermaga dan lapangan, alat bongkar muat utama, perlengkapan lapangan baru) ke pool 3 (K-29), lalu ke beban pokok lewat overhead per tipe atau beban kapasitas menganggur;
- JUAL (kendaraan operasional) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan operasional dilepas Maret dengan hasil 150 juta.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini alat angkat sewa (tujuan **PABRIK**) mulai Februari, 12 juta per bulan untuk 24 bulan, diskonto 12% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai untuk seluruh 24 bulan.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka (pembayaran pertama tidak didiskonto). Aset hak guna awal sama besar.
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa. Karena bertujuan PABRIK, penyusutannya masuk pool 3 (K-29).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak, dan berhenti saat saldo pembuka habis. Di masukan ini sisa masa kosong, jadi saldo pembuka 20 juta dibagi 12 bulan; pembayaran Januari 60 juta bermasa 12 bulan menambah 5 juta per bulan.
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

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas, nol). Bila kas itu di bawah kas minimum (1 miliar), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon 2 miliar − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Kas akhir = kas sebelum revolver + penarikan − pelunasan. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu; saldo pembuka 300 juta). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Pada masukan ini revolver lunas di Januari dan tidak ditarik lagi.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL (kosong), L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan jasa diserahkan atau pembayaran di muka diterima. Dasar per pelanggan = (pendapatan neto pelanggan (K-16) − pembayaran di muka yang diperhitungkan bulan itu + pembayaran di muka yang diterima bulan itu (K-18)) × porsi kena PPN pelanggan itu. PPN keluaran = jumlah dasar kedua pelanggan × tarif PPN (11%). Di masukan ini porsi kena PPN 1 untuk keduanya. Uang jaminan, termasuk yang dipotong, hasil pelepasan aset, dan pendapatan lain tidak masuk dasar.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal (K-61).
- Pembelian bahan = jumlah nilai pembelian air bersih dan suku cadang (K-26), yaitu nilai yang **dibeli**, bukan yang dipakai.
- Dasar pembelian non-bahan = 14 pos beban umum tunai (K-45) + biaya operasi tunai engine (K-38) + pengiriman lapis umum (nol) + promosi + listing + beban penjualan khusus engine (K-13).

PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (0,9). Satu porsi berlaku untuk semua jenis pembelian.
Tidak masuk dasar PPN masukan: gaji, upah harian dan TKBM, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi biaya bersama, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset.

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (5 juta per bulan) − rugi fiskal awal tahun (kosong). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh (22%). Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari).
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL (kosong).

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (150 juta per bulan) dan pelunasan PPh 29 (100 juta di Maret) dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer (8, 9,5, 9 juta; saldo pembuka 8 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-43 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per pelanggan = (pendapatan neto pelanggan bulan itu (K-16) − pembayaran di muka yang diperhitungkan bulan itu (K-18)) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. DSO 30 (`pemilik barang kontrak`) dan 14 (`pemilik barang spot`); faktor hari boleh di atas 1. Aset kontrak (K-19a) tidak dikurangkan. Saldo cadangan kerugian per pelanggan = saldo piutang × persen cadangan (1% dan 2,5%). Beban kerugian piutang bulan itu = jumlah saldo cadangan akhir bulan itu − jumlah saldo cadangan akhir bulan lalu (boleh negatif = pemulihan); disajikan di beban penjualan (K-44) dan nonkas. Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per pelanggan.

**K-91† Utang usaha.** Saldo = pembelian bahan bulan itu (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan (30) ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain.** Saldo = dasar pembelian non-bahan (K-81; jadi termasuk pool 4 sampai 10 dan solar) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain (25) ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka lapis umum.** Uang muka pelanggan dan uang muka pemasok lapis umum kosong (nol) di masukan ini. Uang muka pelanggan yang hidup adalah pembayaran di muka engine (K-18).
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK (keduanya kosong).

**K-94† Persediaan di neraca.** Persediaan = jumlah saldo Rp air bersih dan suku cadang (K-27). Tidak ada barang dalam proses, barang jadi, persediaan solar, dan cadangan penurunan nilai.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak, K-19a) + piutang talangan (nol) + uang muka pemasok (nol) + biaya dibayar di muka + PPh final dibayar di muka (nol). Saldo PPN lebih bayar dan PPh badan lebih bayar **tidak** masuk sini (tetap bertanda di K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha + utang lain-lain + uang muka pelanggan lapis umum (nol) + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo bertanda, K-84) + saldo PPN (saldo bertanda, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (pendapatan diterima di muka, K-18, dan uang jaminan pelanggan, K-19).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset tetap (K-63) + uang jaminan pelanggan yang dipotong (K-19) + input lain-lain, dikurangi beban provisi (K-67)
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
  - − laba pelepasan aset tetap (K-63)
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja (pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba)
  - − laba selisih kurs nonkas, − perubahan nilai wajar derivatif di laba rugi + kas derivatif (semuanya nol)

  Karena itu bunga, pajak, PPN atas pembelian (termasuk atas belanja modal), pembayaran di muka dan uang jaminan pelanggan, dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen (dividen 2,5 miliar di Maret). Di bulan mulai sewa bunga nol, jadi seluruh pembayaran adalah pokok.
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

## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang tidak punya isian (misalnya pendapatan kotor kapasitas tipe alat) bernilai nol.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS43.KAPASITAS_TUTUP | Kapasitas tidak siap per tipe (K-20 langkah 4), dalam meter, unit alat, atau m²; **termasuk** jam turun perawatan dan jam henti karena terminal; **tidak** termasuk jam henti karena pelanggan dan hari tutup. |
| L2.E5.KAP_BULAN | Kapasitas per tipe dalam satuan waktu (K-20 langkah 6) = unit tersedia × hari jual × jam operasi per hari; **sudah** dikurangi kapasitas tidak siap dan hari tutup; tidak dibatasi permintaan. |
| L2.E5.TERJUAL | Satuan waktu terjual per tipe × pelanggan (K-21), sesudah pembatasan kapasitas pro rata; **termasuk** m²-hari yang jatuh di hari bebas; **tidak** termasuk permintaan ditolak. |
| L2.E5.DITOLAK | Permintaan ditolak per tipe × pelanggan (K-21) = permintaan − terjual, dalam satuan waktu tipe itu (**bukan** ton). |
| L2.E5.OKUPANSI_TOTAL | Jumlah terjual ketiga tipe ÷ jumlah kapasitas ketiga tipe (K-21); satuan berbeda dijumlah lurus; **bukan** rata-rata okupansi per tipe. |
| L3.OPS43.TARIF_EFEKTIF | Tarif efektif per satuan waktu per tipe × pelanggan (K-10) = tarif dermaga + tarif tumpuk efektif; **sebelum** skenario harga, diskon, dan klaim; nol untuk alat; tanpa PPN. |
| L2.E5.PDPT_KOTOR | Pendapatan kotor kapasitas per tipe × pelanggan (K-10): tambat dan tumpuk; **tidak** termasuk layanan (K-15); **sebelum** potongan dan klaim. |
| L2.E5.DISKON | Potongan per tipe × pelanggan (K-11) = pendapatan kotor kapasitas × persen diskon nota; dasarnya **tidak** termasuk layanan. |
| L2.E5.KLAIM | Klaim susut per tipe × pelanggan (K-12) = (pendapatan kotor kapasitas − potongan) × persen klaim; dasarnya **tidak** termasuk layanan. |
| L2.E5.PDPT_NETO | Pendapatan neto kapasitas per tipe × pelanggan (K-14) = kotor − potongan − klaim; **tidak** termasuk layanan; tanpa PPN. |
| L2.E5.VOL_LAYANAN | Volume layanan per lini × pelanggan (K-23), dalam kunjungan, ton, atau truk; dihitung dari satuan waktu **terjual**; truk = jumlah truk dari alat dan truk dari lapangan. |
| L2.E5.PDPT_LAYANAN | Pendapatan layanan per lini × pelanggan (K-15) = volume layanan × tarif layanan; **tidak** ada potongan, klaim, atau indeks. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto per pelanggan (K-16) = pendapatan neto kapasitas semua tipe + pendapatan layanan semua lini; **tidak** dikurangi komisi dan pembayaran di muka. |
| L2.E5.DIAKUI_MUKA | Pembayaran di muka yang **diperhitungkan** bulan itu per pelanggan (K-18), mulai bulan penerimaan; **bukan** tambahan pendapatan; tidak termasuk saldo pembuka. |
| L2.E5.SALDO_MUKA | **Saldo** pendapatan diterima di muka per pelanggan (K-18) = lalu + diterima − diperhitungkan; **tidak** termasuk uang jaminan. |
| L2.E5.SALDO_DEPOSIT | **Saldo** uang jaminan per pelanggan (K-19) = lalu + diterima − dikembalikan − dipotong; **tidak** termasuk pembayaran di muka. |
| L2.E5.ASET_KONTRAK | **Saldo** aset kontrak per pelanggan (K-19a) = pendapatan neto **kapasitas** × hari belum bernota ÷ hari kalender; **tidak** termasuk layanan; tanpa PPN; tidak menumpuk dari bulan lalu. |
| L3.OPS43.TON_MASUK_LAPANGAN | Ton masuk lapangan per pelanggan = m²-hari lapangan terjual × kepadatan tumpukan ÷ dwell; **tidak** termasuk ton yang ditolak; pos memo, tidak dipakai menghitung truk maupun laporan. |
| L2.E5.JAM_ORANG_T | Jam orang per tipe (K-23a) = terjual tipe × jam orang per satuan waktu; untuk alat **termasuk** jam mekanik; **tidak** termasuk jam TKBM. |
| L2.E5.JAM_MESIN_T | Jam alat per tipe (K-23a) = terjual tipe × jam alat per satuan waktu; nol untuk dermaga dan lapangan; **tidak** termasuk jam turun dan jam henti. |
| L2.E5.UPAH_VARIABEL | Upah harian dan upah TKBM (K-52) = (jam orang tipe berbasis JAM × tarif jam + ton × upah TKBM) × indeks upah; **tidak** termasuk gaji bulanan, lembur, THR, bonus, dan BPJS; engine tanpa biaya shift. |
| L3.OPS43.F_TKBM | **Hanya** bagian upah TKBM dari pos di atas = ton bongkar muat × upah TKBM per ton × indeks upah × (1 + skenario upah); **tidak** termasuk upah harian; sewa alat **tidak** termasuk walaupun labelnya menyebutnya. |
| L2.E5.UPAH_T | Upah langsung per tipe (K-33) = **seluruh** biaya SDM kelompok LANGSUNG × porsi jam orang tipe; **termasuk** gaji, upah harian, TKBM, THR, bonus, BPJS. |
| L2.E5.PAKAI_M | Pemakaian per bahan (K-24) dalam satuan (ton air, satuan suku cadang), **bukan** rupiah. |
| L2.E5.BELI_RP | Nilai pembelian per bahan (K-26) = jumlah dibeli × harga beli bulan itu; tanpa PPN; **bukan** nilai dipakai. |
| L2.E5.HARGA_RATA | Harga rata-rata tertimbang per bahan (K-27) = (saldo Rp lalu + pembelian Rp) ÷ (stok lalu + jumlah dibeli); **bukan** harga beli bulan itu. |
| L2.E5.SALDO_BAHAN | **Saldo** Rp persediaan per bahan (K-27) = lalu + pembelian − pemakaian. |
| L2.E5.ENERGI_T | Biaya solar per tipe (K-28), sesudah indeks inflasi; nol untuk dermaga dan lapangan; **tidak** termasuk listrik fasilitas (pool 4). |
| L2.E5.POOL_LISTRIK_GERAK | Pool listrik, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah jam alat × indeks inflasi; **tidak** termasuk bagian dasar. |
| L2.E5.POOL_AIR_GERAK | Pool air dan utilitas, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah satuan waktu terjual ketiga tipe × indeks inflasi; **tidak** termasuk bagian dasar dan air bersih untuk kapal. |
| L2.E5.POOL_PEML_ALAT_GERAK | Pool pemeliharaan peralatan, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah jam alat × indeks inflasi; **tidak** termasuk bagian dasar dan suku cadang. |
| L2.E5.OVH_GERAK | Bagian mengikuti kegiatan per tipe (K-29a): pool 4 dan 6 menurut jam alat, pool 5 menurut satuan waktu terjual; tanpa faktor serap. |
| L2.E5.FAKTOR_SERAP | Faktor serap (K-31) = okupansi total ÷ okupansi normal, paling besar 1. |
| L2.E5.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap sepuluh pool (bagian dasar) yang tidak terserap; **tidak** termasuk bagian mengikuti kegiatan, upah langsung, dan solar. |
| L2.E5.OVH_T | Overhead per tipe (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, upah langsung, dan solar. |
| L2.E5.HPP_T | Beban pokok per tipe (K-34) = suku cadang + upah langsung + solar + overhead; **tidak** termasuk air bersih dan beban kapasitas menganggur. |
| L2.E5.HPP_Q | Beban pokok per lini layanan (K-34): **hanya** air bersih di jasa kapal; **tidak** termasuk upah TKBM (yang ada di beban pokok tipe). |
| L3.OPS43.F_PERAWATAN | Perawatan dan suku cadang = pool 6 (bagian dasar **dan** bagian mengikuti kegiatan) + nilai suku cadang yang dipakai alat; **sebelum** faktor serap; **tidak** termasuk pool 7; pos memo. |
| L3.OPS43.YIELD_PER_TON | Pendapatan bersih kedua pelanggan (kapasitas **dan** layanan) ÷ ton bongkar muat; pos memo. |
| L3.OPS43.BIAYA_PER_TON | (Beban pokok ketiga tipe + beban pokok ketiga lini layanan) ÷ ton bongkar muat; **tidak** termasuk beban kapasitas menganggur; pos memo. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM operasi, penyusutan, energi langsung, dan pool overhead tunai dicatat di akunnya masing-masing, bukan di akun `HPP`. Akun `HPP` **hanya** memuat nilai bahan yang dipakai (suku cadang alat dan air bersih); jadi saldonya bukan beban pokok penjualan di laporan (K-37). Paket ini satu engine; tidak ada eliminasi.

Hubungan kontrol yang berlaku setiap akhir bulan:
- Jumlah semua akun neraca = nol (`SALDO_LABA` sudah memuat laba tahun berjalan dan dividen).
- Jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari + saldo akun `IDLE`. `IDLE` adalah satu-satunya akun reklasifikasi yang bernilai di paket ini: isinya bagian biaya tetap yang sudah tercatat di akun SDM, penyusutan, dan pool, dicatat sekali lagi tanpa akun lawan.
- Saldo akun `HPP` = saldo pembuka persediaan bahan + nilai pembelian bahan sejak Januari (K-26) − saldo `PERS_BAHAN` akhir bulan itu.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| PENJUALAN | pendapatan kotor kapasitas, semua tipe dan pelanggan (K-10): tambat dan tumpuk, **tanpa** layanan; kredit |
| K5_PDPT_LAYANAN | pendapatan layanan, ketiga lini (K-15); kredit |
| POTONGAN, KLAIM | diskon nota (K-11), klaim susut (K-12); debit |
| ENERGI | solar (K-28) |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29a) |
| K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | pool 7, 8, 9, 10 (K-29) |
| IDLE | beban kapasitas menganggur (K-31); debit. Akun reklasifikasi: isinya sudah ada di akun SDM, penyusutan, dan pool |
| VARIANS | nol |
| JUAL_KHUSUS | beban penjualan khusus engine (K-13) |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | kelima kelompok (K-51, K-53 sampai K-55); GAJI_POKOK memuat gaji bulanan termasuk tunjangan dan lembur |
| UPAH_HARIAN | upah harian dan upah TKBM (K-52) |
| IMBALAN | K-57 |
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90); bisa kredit |
| KIRIM | nol (K-40) |
| KOMISI, PROMOSI, LISTING | K-41, K-42, K-43 |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_IZIN, GA_TI | beban umum tunai yang diisi (K-45); enam akun GA lain nol |
| JASA_MANAJEMEN | alokasi biaya bersama (K-45) |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan aset tetap dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA | K-70, K-71, K-64; BUNGA_BANK **bruto**, sebelum bunga dikapitalisasi |
| PDPT_BUNGA | input bulanan; kredit |
| LAIN_LAIN | input lain-lain **dan** uang jaminan pelanggan yang dipotong (K-19); kredit |
| LABA_JUAL_ASET | laba pelepasan aset tetap (K-63); kredit bila laba |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, semua akun K17_* | nol |
| HPP | nilai bahan yang dipakai (K-24, K-27): biaya bahan tipe alat (suku cadang) + biaya bahan lini jasa kapal (air bersih), masing-masing pemakaian satuan × harga rata-rata tertimbang bulan itu; debit. **Tidak** termasuk upah langsung, energi langsung, overhead, dan beban kapasitas menganggur, yang ada di akun ENERGI, K5_OPS_*, SDM, penyusutan, dan IDLE |
| KAPITALISASI_BUNGA | pengurang beban bunga: bunga pinjaman yang dikapitalisasi ke hak konsesi; bersaldo kredit (negatif) bila ada. Nol di paket ini (K-17) |
| PPN_MASUK, PPH25 | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) dan jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29); debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit): PERS_BAHAN dari K-27, K5_ASET_KONTRAK dari K-19a, K5_JAMINAN dari K-19, UM_JUAL dari K-18 (pendapatan diterima di muka; uang muka lapis umum nol), CKPN dari K-90; UTANG_BANK memuat kedua fasilitas; UM_BELI, PIUTANG_TALANGAN, K5_UTANG_PUNGUT, K5_INSENTIF_TANGGUH, K5_ASET_SEWA_GL, K5_PROP_INV nol |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** tarif neto, pendapatan, biaya, dan margin per satuan waktu (tersedia dan terjual) per tipe; porsi permintaan ditolak; bagian variabel beban pokok; kebutuhan operator dan jam orang tersedia; cek kapasitas, cek jam orang, cek pembayaran di muka, cek uang jaminan, cek mutasi bahan, dan cek alokasi. Margin per tipe tidak memuat pendapatan layanan, jadi margin alat selalu negatif.

**Memo lapis khusus:** kapasitas efektif ton; load factor; satuan waktu terpakai; ton ditolak lapangan; BBM per ton (tanpa indeks inflasi); perawatan per ton; margin per ton; biaya tetap per ton; diskon per ton; klaim per ton; pendapatan per meter-jam dermaga tersedia; dan penjumlah ulang pendapatan tambat, bongkar muat, penumpukan, jasa kapal dan gerbang, pendapatan masih harus ditagih, solar, penyusutan operasi, dan klaim.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: jam tunggu kapal, jam dijadwalkan, GT-etmal menurut lembar waktu, ton menurut tally, m²-hari dan dwell menurut lot, saldo fisik dan saldo sistem lapangan, serta jam dermaga menurut nota.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.OPS43.JAM_TUNGGU_KAPAL, L3.OPS43.JAM_DIJADWALKAN, L3.OPS43.GT_ETMAL_LEMBAR, L3.OPS43.TON_TALLY, L3.OPS43.M2_HARI_LOT, L3.OPS43.DWELL_AKTUAL, L3.OPS43.SALDO_FISIK_LAPANGAN, L3.OPS43.SALDO_SISTEM_LAPANGAN, L3.OPS43.JAM_DERMAGA_NOTA, dan pembanding beban pokok di K-36.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E5` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| tipe `t` | E5 | `dermaga tambat`, `alat bongkar muat`, `lapangan penumpukan`; atribut `L2.E5.BASIS_UPAH` = `BULANAN`, `JAM`, `BULANAN` | K-20 sampai K-34 |
| pelanggan `c` | E5 | `pemilik barang kontrak`, `pemilik barang spot` | "kanal" lapis umum; K-10 sampai K-19a, K-41, K-43, K-80, K-90 |
| lini layanan `q` | E5 | `jasa kapal`, `bongkar muat`, `timbang dan gerbang` | K-15, K-23 |
| bahan `m` | E5 | `air bersih`, `suku cadang alat` | K-24 sampai K-27 |
| energi `j` | E5 | `solar` | K-28 |
| pool `g` | E5 | `SDM tidak langsung`, `staf operasi`, `penyusutan aset operasi`, `listrik fasilitas`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan bangunan`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi operasi` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 sampai K-32 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50; dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `dermaga dan lapangan`, `alat bongkar muat utama`, `perlengkapan lapangan baru` (ketiganya `PABRIK`), `kendaraan operasional` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `alat angkat sewa`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL (lewat `anggota.csv` lingkup E5); L3.OPS43.UNIT_TIPE, L3.OPS43.KANAL, L3.OPS43.LAYANAN, L3.OPS43.BAHAN, L3.OPS43.JENIS_ENERGI (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Nama ketiga tipe, ketiga lini layanan, kedua bahan, dan `solar` dirujuk langsung oleh lapis khusus (K-23, K-23a, K-24, K-28), jadi harus persis. Nama pelanggan tidak dirujuk.
- Urutan pool menentukan isi dan basis alokasinya (K-29).
- Dimensi perjanjian konsesi dan judul konten tidak diberi anggota (K-17).
- Isian teks lain: status `BP`; basis upah; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol). Pada masukan ini semuanya tidak nol: hari jual × jam operasi (K-20), jumlah permintaan dan kapasitas per tipe (K-21), jam per etmal (K-10a), dwell (K-10b, K-23), jam tambat × meter per kapal, ton per truk (K-23), stok lalu + jumlah dibeli (K-27), jumlah jam alat dan jumlah satuan waktu terjual (K-29a), jumlah basis tiap pool (K-32), dan ton bongkar muat (pos per ton di O).

Yang bernilai nol pada masukan ini hanya tarif neto kapasitas tipe alat, pembagi persen margin per tipe. Pos itu memo dan tidak diminta.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan). Pada masukan ini semuanya tidak nol: okupansi normal (0,75; K-31), jumlah jam orang semua tipe (K-33), hari kalender, umur aset, dan masa sewa (K-62, K-64). Pos upah TKBM (O.1) juga dibagi dengan jumlah upah harian dan TKBM, yang tidak nol; hasilnya sama dengan definisi di O.1. Masa pembayaran di muka wajib diisi pada bulan ada penerimaan (K-18).
