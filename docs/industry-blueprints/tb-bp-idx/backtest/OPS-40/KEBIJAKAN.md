# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-40 (pergudangan berpendingin: sewa posisi palet per hari, handling, dan pembekuan cepat)

Paket: lapis 1 umum, engine E5 (penjualan kapasitas per satuan waktu: unit tersedia, okupansi, tarif, layanan tambahan), lapis khusus OPS-40.
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N sama dengan kebijakan lapis umum yang sudah teruji di back test PRD-03; bagian B sampai E khusus engine E5 dan OPS-40.

---

## A. Konvensi umum

**K-01 Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan jual utama adalah palet-hari; satuan layanan adalah palet (handling), kg (blasting), dan satuan (jasa tambahan). Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07 Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead operasi tunai dasar dan tarif pool (K-29, K-29a), dan biaya energi langsung (K-28).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, tarif borongan per tipe, dan tarif borongan per satuan layanan (K-52).
- Tidak diindeks (nilai nominal bulan itu): tarif per palet-hari, sewa area tetap, tarif layanan, harga bahan, ongkos kirim per unit, listing, beban penjualan khusus, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08 Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: permintaan palet-hari (SKEN_VOL); tarif efektif per palet-hari dan tarif layanan (SKEN_HARGA); harga bahan (SKEN_BAHAN); energi langsung dan pool listrik fasilitas, baik bagian dasar maupun bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, tarif borongan per tipe, dan tarif borongan per satuan layanan (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E5.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

---

## B. Penjualan dan pendapatan

**K-10 Pengakuan pendapatan dan pendapatan kotor penyimpanan.** Usaha ini menjual kapasitas gudang berpendingin. Satuan jualnya **palet-hari** (satu posisi palet terpakai satu hari), per tipe posisi × pelanggan. Pendapatan diakui pada bulan kapasitas dipakai atau ditagih minimum, bukan saat kas diterima.
Pendapatan kotor penyimpanan per tipe × pelanggan = palet-hari **ditagih** (K-22) × tarif efektif × (1 + skenario harga).
Tarif efektif per palet-hari **tidak diisi langsung**; ia = tarif per palet-hari + sewa area tetap per posisi per bulan ÷ hari kalender bulan itu (pembaginya hari kalender, bukan hari jual). Tarif tidak diindeks inflasi.
Input: L3.OPS40.TARIF_PALET_HARI, L3.OPS40.SEWA_AREA_BULAN (hasilnya mengisi L2.E5.TARIF; jangan mengisi L2.E5.TARIF).

**K-11 Potongan (diskon kontrak).** Potongan = pendapatan kotor penyimpanan × persen diskon kontrak, per tipe × pelanggan, dipotong di faktur. Mengurangi pendapatan dan dasar PPN.
Input: L3.OPS40.DISKON_KONTRAK (mengisi L2.E5.DISKON_PCT; jangan mengisi L2.E5.DISKON_PCT).

**K-12 Klaim pelanggan.** Persen klaim = persen klaim produk rusak karena suhu + persen klaim kehilangan karton, per tipe × pelanggan. Klaim = (pendapatan kotor penyimpanan − potongan) × persen klaim. Jadi dasarnya pendapatan **setelah** potongan. Klaim mengurangi pendapatan dan dasar PPN pada bulan itu.
Input: L3.OPS40.KLAIM_SUHU_PCT, L3.OPS40.KLAIM_HILANG_PCT (jumlahnya mengisi L2.E5.KLAIM_PCT; jangan mengisi L2.E5.KLAIM_PCT).

**K-13 Retur dan beban penjualan khusus.** Tidak ada retur. Beban penjualan khusus engine diisi sebagai nominal per pelanggan per bulan (tidak diindeks). Ia disajikan di beban penjualan (K-44), kena PPN masukan, dan masuk utang lain-lain.
Input: L2.E5.BEBAN_JUAL_LAIN.

**K-14 Pendapatan neto penyimpanan.** Per tipe × pelanggan = pendapatan kotor − potongan − klaim.

**K-15 Layanan tambahan.** Empat lini layanan: handling masuk (satuan palet), handling keluar (palet), blasting atau pembekuan cepat (kg), dan jasa tambahan (satuan). Volume tiap lini per pelanggan dihitung di K-23 dari palet-hari **terjual**. Pendapatan layanan per lini × pelanggan = volume layanan × tarif layanan lini itu untuk pelanggan itu × (1 + skenario harga). Tidak ada potongan dan klaim atas layanan. Tarif tidak diindeks.
Input: L3.OPS40.TARIF_HANDLING_MASUK, L3.OPS40.TARIF_HANDLING_KELUAR, L3.OPS40.TARIF_BLASTING, L3.OPS40.TARIF_JASA_TAMBAHAN (masing-masing per pelanggan; keempatnya mengisi L2.E5.TARIF_LAYANAN; jangan mengisi L2.E5.TARIF_LAYANAN).

**K-16 Pendapatan neto per pelanggan dan pendapatan total.** Pendapatan neto pelanggan = jumlah pendapatan neto penyimpanan semua tipe (K-14) + jumlah pendapatan layanan semua lini (K-15) − amortisasi insentif kontrak (nol, K-17). Angka inilah dasar komisi (K-41). Dasar tagihan untuk piutang (K-90) dan dasar PPN keluaran (K-80) berangkat dari angka ini dan disesuaikan dengan pembayaran di muka (K-18).
Pendapatan bersih di laporan = jumlah pendapatan neto semua pelanggan. Tidak ada penjualan produk sampingan dan tidak ada pelanggan internal.
Input: L2.E5.PORSI_INTERNAL (kosong).

**K-17 Blok yang tidak dipakai bisnis ini.** Semuanya netral (input kosong, tidak menghasilkan angka):
- pungutan atas nama pihak ketiga;
- pendapatan sewa garis lurus di atas tagihan;
- insentif kontrak yang ditangguhkan;
- properti investasi yang dikelola engine;
- seluruh blok konsesi (konstruksi, hak konsesi, piutang konsesi, bagi hasil, liabilitas konsesi, provisi pemeliharaan besar, kompensasi, denda pelayanan, biaya layanan pembayaran);
- seluruh blok konten tayang.

Dimensi perjanjian konsesi dan judul konten tidak perlu diberi anggota.

Dua aturan blok konsesi berikut juga tidak hidup di paket ini, karena biaya konstruksi, saldo hak konsesi, dan tarif kapitalisasinya kosong:
- saldo utang kontraktor pembangunan konsesi = tagihan bulan itu (biaya konstruksi + PPN masukannya) × hari bayar kontraktor ÷ hari kalender, tetapi paling banyak saldo bulan lalu + tagihan bulan itu;
- bunga pinjaman yang dikapitalisasi ke hak konsesi mengurangi beban keuangan dan dicatat di akun pengurang tersendiri, `KAPITALISASI_BUNGA` (bagian O.2).

Input (semuanya kosong): L2.E5.PUNGUT_PCT, L2.E5.TARIF_SELISIH, L2.E5.INSENTIF_BAYAR, L2.E5.MASA_INSENTIF, L2.E5.CAPEX_PROPERTI, L2.E5.KONSESI, L2.E5.MODE_KONSESI, L2.E5.PORSI_DIJAMIN, L2.E5.BIAYA_KONSTRUKSI, L2.E5.MARGIN_KONSTRUKSI, L2.E5.PORSI_KANAL_KONSTR, L2.E5.HARI_BAYAR_KONTRAKTOR, L2.E5.TARIF_KAPITAL, L2.E5.KEWAJIBAN_KONSESI, L2.E5.PORSI_LALIN, L2.E5.SISA_LALIN, L2.E5.SISA_BULAN, L2.E5.PORSI_GARIS_LURUS, L2.E5.TARIF_EFEKTIF, L2.E5.TERIMA_KETERSEDIAAN, L2.E5.PCT_BAGI, L2.E5.TARIF_AKRESI_LIAB, L2.E5.BAYAR_KONSESI, L2.E5.ESTIMASI_PEML, L2.E5.SIKLUS_BULAN, L2.E5.DISKONTO_PROVISI, L2.E5.PAKAI_PROVISI, L2.E5.KLAIM_KOMPENSASI, L2.E5.PORSI_KANAL_KOMP, L2.E5.TERIMA_KOMPENSASI, L2.E5.HARI_PELANGGARAN, L2.E5.DENDA_HARI, L2.E5.PCT_BIAYA_BAYAR, L2.E5.JUDUL, L2.E5.KAP_KONTEN, L2.E5.TAYANG, L2.E5.SISA_TAYANG, L2.E5.NILAI_PULIH.

**K-18 Pembayaran diterima di muka.** Pelanggan boleh membayar di muka (mis. sewa area dibayar di depan). Kebijakannya:
- Pembayaran dicatat sebagai liabilitas "pendapatan diterima di muka" per pelanggan pada bulan diterima. Kasnya masuk bulan itu.
- Pembayaran ini **tidak menambah pendapatan**. Pendapatan tetap diakui dari pemakaian (K-10 sampai K-16).
- Setiap penerimaan dibagi rata selama masa (bulan) yang berlaku pada bulan penerimaan itu, **mulai bulan penerimaan itu sendiri**. Bagian bulan itu = jumlah (penerimaan ÷ masanya) atas semua penerimaan sejak Januari 2027 yang masanya masih berjalan. Penerimaan bulan j bermasa n ikut dihitung pada bulan j, j+1, sampai j+n−1. Hasilnya disebut **pembayaran di muka yang diperhitungkan** bulan itu.
- Saldo pendapatan diterima di muka = saldo bulan lalu + penerimaan − yang diperhitungkan. **Saldo pembuka tidak ikut diperhitungkan** oleh aturan ini; ia tetap tercatat sebesar saldo pembukanya.
- Yang diperhitungkan bulan itu mengurangi dasar tagihan pelanggan (K-90), karena bagian pendapatan itu sudah dibayar. Ia juga mengurangi dasar PPN keluaran, sedangkan penerimaan bulan itu menambah dasar PPN keluaran (K-80): PPN terutang saat uang muka diterima.
- Saldonya masuk liabilitas modal kerja (K-96).

Masa wajib diisi (lebih dari nol) pada bulan ada penerimaan. Yang diperhitungkan tidak boleh melebihi pendapatan neto pelanggan bulan itu (hanya diperiksa, tidak dibatasi).
Input: L2.E5.TERIMA_MUKA, L2.E5.MASA_MUKA.

**K-19 Uang jaminan pelanggan.** Saldo uang jaminan per pelanggan = saldo bulan lalu + diterima − dikembalikan − dipotong. Semua mutasi tunai pada bulan itu. Jumlah yang dipotong (hangus) diakui sebagai pendapatan lain-lain pada bulan itu (K-100), tanpa PPN. Saldonya masuk liabilitas modal kerja (K-96).
Input: L2.E5.DEPOSIT_TERIMA, L2.E5.DEPOSIT_KEMBALI, L2.E5.DEPOSIT_POTONG.

**K-19a Aset kontrak (pendapatan belum ditagih).** Saldo per pelanggan = pendapatan neto **penyimpanan** pelanggan itu bulan itu (jumlah semua tipe, K-14; tanpa layanan) × hari layanan belum bernota ÷ hari kalender. Saldo dihitung ulang setiap bulan, tanpa PPN, dan **tidak mengurangi** piutang usaha (K-90). Masuk aset modal kerja (K-95).
Input: L2.E5.HARI_BELUM_TAGIH.

---

## C. Kapasitas, permintaan, dan volume

**K-20 Kapasitas per tipe posisi.**
- Posisi tersedia = posisi terpasang − posisi tidak dapat dipakai.
- Hari jual tipe = hari kalender − hari tidak buka tipe itu.
- Kapasitas bulan itu (palet-hari) = posisi tersedia × hari jual × putaran jual per posisi per hari. Putaran diisi 1 karena satuan jual adalah palet-hari.
- Luas tersedia tipe = posisi tersedia × luas per posisi.

Input: L3.OPS40.POSISI_FISIK (mengisi L2.E5.UNIT_FISIK), L3.OPS40.POSISI_TUTUP (mengisi L2.E5.UNIT_TUTUP), L3.OPS40.LUAS_POSISI (mengisi L2.E5.LUAS_UNIT), L2.E5.HARI_TUTUP, L2.E5.PUTARAN. Jangan mengisi L2.E5.UNIT_FISIK, L2.E5.UNIT_TUTUP, dan L2.E5.LUAS_UNIT.

**K-21 Permintaan, terjual, ditolak, okupansi.** Permintaan per tipe × pelanggan = input palet-hari diminta × (1 + skenario volume).
- Bila jumlah permintaan semua pelanggan untuk suatu tipe tidak melebihi kapasitas tipe itu, palet-hari terjual = permintaan.
- Bila melebihi, permintaan dipenuhi **pro rata**: terjual per pelanggan = permintaan pelanggan × kapasitas tipe ÷ jumlah permintaan tipe. Tidak dibulatkan.
- Ditolak = permintaan − terjual.
- Okupansi tipe = jumlah terjual tipe ÷ kapasitas tipe.
- Okupansi total = jumlah terjual semua tipe ÷ jumlah kapasitas semua tipe (palet-hari dijumlah lurus antartipe).

Yang dipakai di sini adalah **terjual**, bukan ditagih. Setiap tipe harus punya kapasitas dan permintaan lebih dari nol setiap bulan (keduanya pembagi).
Input: L3.OPS40.PALET_DIMINTA (mengisi L2.E5.PERMINTAAN; jangan mengisi L2.E5.PERMINTAAN).

**K-22 Minimum ditagih dan palet-hari ditagih.** Minimum ditagih per tipe × pelanggan = minimum charge (palet-hari) + posisi disewa tetap × hari jual tipe itu (K-20). Palet-hari ditagih = yang lebih besar antara terjual dan minimum ditagih. Hanya pendapatan kotor penyimpanan (K-10) yang memakai palet-hari ditagih. Volume layanan, jam orang, jam alat, bahan, energi, okupansi, dan ongkos kirim memakai palet-hari terjual. Jumlah ditagih suatu tipe seharusnya tidak melebihi kapasitasnya (hanya diperiksa).
Input: L3.OPS40.MINIMUM_CHARGE, L3.OPS40.POSISI_SEWA_TETAP (hasilnya mengisi L2.E5.MIN_TAGIH; jangan mengisi L2.E5.MIN_TAGIH).

**K-22a Shift tambahan.** Engine ini tidak punya blok shift cadangan. Tidak ada biaya berjenjang karena shift.

**K-23 Volume layanan tambahan.** Volume layanan per lini × pelanggan = jumlah atas tipe dari (palet-hari terjual tipe × pelanggan × intensitas lini itu pada tipe itu). Volume per lini = jumlah atas pelanggan. Intensitas per palet-hari terjual **tidak diisi langsung**:
- handling masuk (palet per palet-hari) = 1 ÷ lama simpan rata-rata tipe (hari);
- handling keluar = 1 ÷ lama simpan rata-rata tipe;
- blasting (kg per palet-hari) = (1 ÷ lama simpan) × porsi palet masuk yang dibekukan cepat × berat per palet (kg);
- jasa tambahan (satuan per palet-hari) = input langsung per tipe.

Lama simpan wajib lebih dari nol untuk setiap tipe (pembagi).
Input: L3.OPS40.LAMA_SIMPAN, L3.OPS40.PORSI_BLAST, L3.OPS40.KG_PER_PALET, L3.OPS40.JASA_TAMBAHAN_POSISI (semuanya mengisi L2.E5.INTENSITAS; jangan mengisi L2.E5.INTENSITAS).

**K-23a Jam orang dan jam alat.**
- Jam orang per palet-hari = jam orang per palet handling × (palet masuk per palet-hari + palet keluar per palet-hari) = jam orang per palet × 2 ÷ lama simpan. Jam orang tipe = jumlah terjual tipe × jam orang per palet-hari.
- Kilogram per jam blast = kilogram per batch ÷ jam per batch. Jam ruang blast per palet-hari = kg blasting per palet-hari (K-23) ÷ kilogram per jam blast. Jam alat per palet-hari = jam kompresor per palet-hari + jam ruang blast per palet-hari. Jam alat tipe = jumlah terjual tipe × jam alat per palet-hari.

Kilogram per batch dan jam per batch wajib lebih dari nol. Kebutuhan operator (jam orang semua tipe ÷ (jam kerja per orang per hari × hari kerja)) dan jam orang tersedia hanya pembanding kapasitas; tidak memengaruhi laporan. Jam kerja per orang per hari tetap wajib diisi (pembagi).
Input: L3.OPS40.JAM_ORANG_PALET (hasilnya mengisi L2.E5.JAM_ORANG_UNIT), L3.OPS40.JAM_KOMPRESOR, L3.OPS40.KG_BATCH, L3.OPS40.JAM_BATCH (hasilnya mengisi L2.E5.JAM_ALAT_UNIT), L2.E5.JAM_ORANG_HARI, L2.E5.HC_HARIAN. Jangan mengisi L2.E5.JAM_ORANG_UNIT dan L2.E5.JAM_ALAT_UNIT.

---

## D. Bahan dan energi

**K-24 Pemakaian bahan habis pakai.** Dua jalur, dijumlahkan per bahan:
- menurut tipe: jumlah palet-hari terjual tipe × pemakaian bahan per palet-hari;
- menurut layanan: volume layanan lini itu (semua pelanggan, K-23) × pemakaian bahan per satuan layanan.

Di paket ini refrigeran dipakai per palet-hari (per tipe) dan bahan pembungkus dipakai per palet handling masuk. Sel lain boleh diisi langsung atau dikosongkan.
Input: L3.OPS40.REFRIGERAN_POSISI_HARI (per tipe; mengisi L2.E5.RESEP_UNIT untuk bahan refrigeran), L3.OPS40.PEMBUNGKUS_PALET (mengisi L2.E5.RESEP_LAYANAN untuk lini handling masuk dan bahan pembungkus), L2.E5.RESEP_UNIT (hanya sel bahan lain, boleh kosong), L2.E5.RESEP_LAYANAN (hanya sel lain, boleh kosong).

**K-26 Pembelian bahan.** Target stok akhir bahan = pemakaian bahan bulan berikut (K-03) × hari stok bahan ÷ hari kalender **bulan itu**. Pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol. Stok akhir = stok awal + pembelian − pemakaian. Pembelian (Rp) = pembelian satuan × harga bahan.
Harga bahan = (harga rupiah + harga USD × kurs) × (1 + skenario bahan). Harga tanpa PPN dan tidak diindeks inflasi. Tidak ada refaksi.
Input: L2.E5.DIO_BAHAN, L2.E5.HARGA_LOKAL, L2.E5.HARGA_USD (kosong), L1.1.KURS.

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan). Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian. Biaya bahan per tipe dan per layanan = pemakaian jalur itu × harga rata-rata bahan. Setiap bahan harus punya stok awal atau pembelian (pembagi tidak boleh nol).

**K-28 Energi langsung.** Dibebankan langsung sebagai biaya variabel, tidak lewat pool:
- per tipe = jumlah palet-hari terjual tipe × pemakaian energi per palet-hari × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas jenis energi;
- per layanan = volume layanan lini itu × pemakaian energi per satuan layanan × harga energi × indeks inflasi × (1 + skenario energi).

Di paket ini listrik dipakai per palet-hari (per tipe) dan per kilogram blasting. Biaya ini dibayar tunai dengan faktur: masuk dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
Input: L3.OPS40.KWH_POSISI_HARI (per tipe; mengisi L2.E5.ENERGI_UNIT untuk energi listrik), L3.OPS40.KWH_PER_KG_BLAST (mengisi L2.E5.ENERGI_UNIT_Q untuk lini blasting dan energi listrik), L3.OPS40.TARIF_LISTRIK (mengisi L2.E5.HARGA_ENERGI untuk listrik), L2.E5.ENERGI_UNIT, L2.E5.ENERGI_UNIT_Q, L2.E5.HARGA_ENERGI (ketiganya hanya sel lain, boleh kosong).

---

## E. Upah langsung dan overhead operasi

**K-29 Pool overhead operasi.** Sepuluh pool, dengan sifat dan basis alokasi:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | SEMI | jam orang |
| 2 | Staf operasi | Biaya SDM kelompok STAF_PABRIK | TETAP | jam orang |
| 3 | Penyusutan aset operasi | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK | TETAP | jam alat |
| 4 | Listrik dan energi fasilitas | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam alat |
| 5 | Air dan utilitas fasilitas | Bagian dasar: dasar × indeks inflasi | SEMI | palet-hari terjual |
| 6 | Pemeliharaan peralatan | Bagian dasar: dasar × indeks inflasi | SEMI | jam alat |
| 7 | Pemeliharaan bangunan dan area | Dasar × indeks inflasi | TETAP | luas tersedia |
| 8 | Kebersihan dan keamanan | Dasar × indeks inflasi | TETAP | luas tersedia |
| 9 | Keselamatan dan mutu layanan | Dasar × indeks inflasi | TETAP | palet-hari terjual |
| 10 | Asuransi operasi | Dasar × indeks inflasi | TETAP | jam alat |

Porsi biaya bersama engine = 100% karena paket hanya berisi satu engine. Porsi ini dikalikan ke pool 1, 2, 3, dan ke upah langsung (K-33).
Input: L2.E5.POOL_LISTRIK_DASAR, L2.E5.POOL_AIR_DASAR, L2.E5.POOL_PEML_ALAT_DASAR, L2.E5.POOL_PEML_BANG_DASAR, L2.E5.POOL_KEBERSIHAN_DASAR, L2.E5.POOL_MUTU_DASAR, L2.E5.POOL_ASURANSI_DASAR, L2.E5.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 boleh punya tarif per satuan basis alokasinya, pada harga awal. Basisnya **berbeda antarpool**:
- pool 4 (listrik dan energi fasilitas): tarif per jam alat. Bagian mengikuti kegiatan = tarif × jumlah jam alat semua tipe bulan itu (K-23a) × indeks inflasi × (1 + skenario energi);
- pool 5 (air dan utilitas fasilitas): tarif per palet-hari terjual. Bagian mengikuti kegiatan = tarif × jumlah palet-hari terjual semua tipe bulan itu (K-21) × indeks inflasi;
- pool 6 (pemeliharaan peralatan): tarif per jam alat. Bagian mengikuti kegiatan = tarif × jumlah jam alat semua tipe × indeks inflasi.

Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead operasi tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke tipe posisi menurut porsi basis pool asalnya: pool 4 dan pool 6 menurut jam alat tipe terhadap jumlah jam alat semua tipe; pool 5 menurut palet-hari terjual tipe terhadap jumlah palet-hari terjual semua tipe. Seluruhnya variabel, tanpa faktor serap. Ia menambah overhead per tipe (K-32 langkah 5).

Input: L2.E5.POOL_LISTRIK_TARIF, L2.E5.POOL_AIR_TARIF, L2.E5.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E5.POOL_VAR_PCT.

**K-31 Okupansi normal dan beban kapasitas menganggur.** Faktor serap = min(1; okupansi total (K-21) ÷ okupansi normal). Bagian tetap yang diserap ke tipe posisi = bagian tetap tiap pool × faktor serap. Jumlah bagian tetap yang tidak terserap langsung dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak dibebankan ke tipe. Okupansi normal wajib diisi (pembagi).
Input: L2.E5.OKUPANSI_NORMAL.

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke tipe posisi menurut porsi basis tipe itu terhadap jumlah basis semua tipe: jam orang tipe, jam alat tipe (K-23a), palet-hari terjual tipe (K-21), atau luas tersedia tipe (K-20).
5. Tambahkan bagian mengikuti kegiatan per tipe (K-29a). Hasilnya overhead per tipe.

Tidak ada alokasi bertahap antarpool. Lini layanan tidak menerima alokasi pool. Energi langsung dan upah langsung tidak masuk pool.

**K-33 Upah langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan borongan, THR, bonus, BPJS) × porsi biaya bersama dialokasikan ke tipe posisi menurut porsi jam orang tipe terhadap jumlah jam orang semua tipe. Tidak terkena faktor serap. Lini layanan tidak menerima upah langsung; upah borongan layanan (K-52) ikut dialokasikan ke tipe lewat cara ini.
Upah harian dan borongan sendiri dihitung di K-52 dari basis upah tiap tipe.
Input: L2.E5.BASIS_UPAH, L2.E5.TARIF_BORONG, L2.E5.TARIF_BORONG_Q, L1.9.TARIF_JAM_HARIAN.

**K-34 Beban pokok per tipe dan per layanan.**
- Per tipe posisi = biaya bahan tipe (K-27) + upah langsung tipe (K-33) + energi langsung tipe (K-28) + overhead tipe (K-32).
- Per lini layanan = biaya bahan layanan (K-27) + energi langsung layanan (K-28).

Tidak ada barang dalam proses dan barang jadi: seluruh biaya operasi bulan itu menjadi beban pokok bulan itu. Persediaan hanya bahan habis pakai.

**K-36 Varians biaya operasi.** Pada bulan BP varians nol.
Input: L2.E5.BIAYA_OPS_GL, L2.E5.PAKAI_GL, L2.E5.PDPT_GL (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok semua tipe + jumlah beban pokok semua lini layanan + beban kapasitas menganggur (K-31) + varians (nol) + pos blok yang tidak dipakai (nol, K-17).

**K-38 Padanan istilah lapis umum.** Di bagian F sampai N:
- "overhead pabrik tunai (pool 4–10)" berarti pool 4 sampai 10 di K-29, termasuk bagian mengikuti kegiatan pool 4–6 (K-29a);
- "energi proses" berarti energi langsung per tipe dan per layanan (K-28);
- "pembelian bahan" berarti pembelian bahan habis pakai (K-26);
- kelompok STAF_PABRIK dan tujuan PABRIK berarti staf dan aset operasi gudang.

---

## F. Beban penjualan

**K-40 Pengiriman.** Jumlah palet-hari **terjual** pelanggan itu (semua tipe, K-21; bukan yang ditagih dan tanpa volume layanan) × ongkos kirim per unit pelanggan itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44 Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban penjualan khusus engine (K-13). Beban penjualan khusus kena PPN masukan dan masuk utang lain-lain.

---

## G. Beban umum dan administrasi

**K-45 Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-63).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas. Alokasi ini dibayar tunai di bulan yang sama dan tidak kena PPN.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di OPS-40). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52 Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang tipe posisi berbasis JAM (K-23a) × tarif jam harian + palet-hari terjual tipe berbasis BORONG × tarif borongan tipe itu + volume layanan tiap lini (K-23) × tarif borongan per satuan layanan lini itu) × indeks upah × (1 + skenario upah). Borongan layanan dihitung untuk semua lini yang tarifnya diisi, apa pun basis upah tipe. Tipe berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG.
Input: L2.E5.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E5.TARIF_BORONG, L2.E5.TARIF_BORONG_Q.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58 Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah langsung per tipe posisi (K-33);
- TIDAK_LANGSUNG ke pool 1;
- STAF_PABRIK ke pool 2;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62 Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK ke pool penyusutan aset operasi (lalu ke beban pokok tipe posisi atau kapasitas menganggur);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64 Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa, dengan tujuan yang sama seperti K-62.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65 Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi habis selama masa manfaat yang diisi, mulai Januari.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT.

**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10 + energi proses) bulan itu × hari akrual ÷ hari kalender. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di skenario dasar.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71 Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas). Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu). Penarikan dan pelunasan revolver masuk arus kas pendanaan.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80 PPN keluaran.** Terutang pada bulan jasa diserahkan atau pembayaran di muka diterima. Dasar per pelanggan = (pendapatan neto pelanggan (K-16) − pembayaran di muka yang diperhitungkan bulan itu + pembayaran di muka yang diterima bulan itu (K-18)) × porsi kena PPN pelanggan itu. Uang jaminan, termasuk yang dipotong, tidak masuk dasar. Tidak ada penjualan produk sampingan. PPN keluaran = jumlah dasar semua pelanggan × tarif PPN.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81 PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10) + energi proses + pengiriman + promosi + listing + beban penjualan khusus engine (K-13). Overhead pabrik tunai mencakup bagian dasar dan bagian bertarif pool 4–6 (K-29a); padanan istilah ada di K-38. PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82 Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Saldo kurang bayar disajikan sebagai liabilitas, dan saldo lebih bayar sebagai aset (pajak dibayar di muka).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84 Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo positif disajikan sebagai utang pajak, saldo negatif sebagai aset (pajak dibayar di muka). Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85 Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo positif disajikan sebagai aset, negatif sebagai liabilitas.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di OPS-40 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90 Piutang usaha dan cadangan kerugian.** Saldo piutang per pelanggan = (pendapatan neto pelanggan bulan itu (K-16) − pembayaran di muka yang diperhitungkan bulan itu (K-18)) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91 Utang usaha bahan.** Saldo = pembelian bahan bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94 Persediaan di neraca.** Persediaan = saldo bahan habis pakai semua bahan (K-27). Tidak ada barang dalam proses, barang jadi, dan cadangan penurunan nilai.

**K-95 Aset modal kerja.** (Piutang dana talangan tidak dipakai di OPS-40; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan + aset operasi lain engine (aset kontrak, K-19a; pos lain nol, K-17) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + pajak dibayar di muka (PPN lebih bayar, PPh badan lebih bayar, PPh final dibayar di muka).

**K-96 Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (bila kurang bayar) + utang PPN (bila kurang bayar) + utang PPh final + provisi + liabilitas operasi lain engine (pendapatan diterima di muka, K-18, dan uang jaminan pelanggan, K-19; pos lain nol, K-17).

---

## N. Laporan

**K-100 Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, uang jaminan pelanggan yang dipotong (K-19), dikurangi beban provisi
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101 Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + amortisasi aset lain engine (nol), yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang masih melekat di persediaan. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102 Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + aset pajak tangguhan (bila positif).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa + liabilitas pajak tangguhan (bila negatif).
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103 Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, biaya dibayar di muka, pajak dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81.
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.

---

---

## O. Pos memo lapis khusus dan isi akun TB

### O.1 Lapis khusus OPS-40 yang tidak memengaruhi laporan

Analisis per palet-hari (margin, pendapatan, biaya, biaya tetap, klaim), okupansi posisi per tipe, palet-hari ditolak, pendapatan hilang karena penuh, porsi permintaan ditolak, dan baris penyajian (pendapatan jasa penyimpanan, pendapatan handling dan blasting, beban pokok listrik, tenaga kerja gudang, perbaikan mesin pendingin, penyusutan, pendapatan diterima di muka, piutang usaha) adalah memo atau penjumlah ulang. Semua pembanding aktual (palet-hari menurut sistem gudang, tarif rata-rata menurut tagihan, kWh menurut meter dan menurut tagihan pemasok, selisih karton menurut hitung fisik dan menurut sistem) hanya dipakai cek di bulan aktual. Cek kapasitas, cek jam orang, cek pembayaran di muka, dan cek uang jaminan juga hanya memo. Pos-pos ini tidak masuk KUNCI.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.OPS40.PALET_HARI_WMS, L3.OPS40.TARIF_RATA_TAGIH, L3.OPS40.KWH_METER, L3.OPS40.KWH_PEMASOK_LISTRIK, L3.OPS40.KARTON_SELISIH_FISIK, L3.OPS40.KARTON_SELISIH_SISTEM.

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM operasi, penyusutan, energi langsung, dan pool overhead tunai dicatat di akunnya masing-masing, bukan di akun `HPP`. Akun `HPP` **hanya** memuat nilai bahan yang dipakai (refrigeran dan bahan pembungkus); jadi saldonya bukan beban pokok penjualan di laporan (K-37). Paket ini satu engine; tidak ada eliminasi.

Hubungan kontrol yang berlaku setiap akhir bulan:
- Jumlah semua akun neraca = nol (`SALDO_LABA` sudah memuat laba tahun berjalan dan dividen).
- Jumlah semua akun laba rugi = − laba bersih kumulatif sejak Januari + saldo akun `IDLE`. `IDLE` adalah satu-satunya akun reklasifikasi yang bernilai di paket ini: isinya bagian biaya tetap yang sudah tercatat di akun SDM, penyusutan, dan pool, dicatat sekali lagi tanpa akun lawan.
- Saldo akun `HPP` = saldo pembuka persediaan bahan + nilai pembelian bahan sejak Januari (K-26) − saldo `PERS_BAHAN` akhir bulan itu.

| Akun laba rugi | Isi (arus bulanan yang dijumlah) |
|---|---|
| HPP | nilai bahan habis pakai yang dipakai (K-24, K-27): biaya bahan semua tipe posisi (refrigeran) + biaya bahan semua lini layanan (bahan pembungkus di handling masuk), masing-masing pemakaian satuan × harga rata-rata tertimbang bulan itu; debit. **Tidak** termasuk upah langsung, energi langsung, overhead, dan beban kapasitas menganggur |
| IDLE | beban kapasitas menganggur (K-31); debit. Akun reklasifikasi: isinya sudah ada di akun SDM, penyusutan, dan pool |
| KAPITALISASI_BUNGA | pengurang beban bunga: bunga pinjaman yang dikapitalisasi ke hak konsesi; bersaldo kredit (negatif) bila ada. Nol di paket ini (K-17) |
| PENJUALAN | pendapatan kotor penyimpanan, semua tipe dan pelanggan (K-10), **tanpa** layanan; kredit |
| K5_PDPT_LAYANAN | pendapatan keempat lini layanan (K-15); kredit |
| POTONGAN, KLAIM | diskon kontrak (K-11); klaim pelanggan (K-12); debit |
| ENERGI | energi langsung per tipe + per lini layanan (K-28) |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29a) |
| K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | pool 7, 8, 9, 10 (K-29) |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | beban kelima kelompok (K-51, K-53 sampai K-55), bukan pembayarannya; GAJI_POKOK memuat gaji bulanan termasuk tunjangan dan lembur |
| UPAH_HARIAN | upah harian dan borongan, termasuk borongan layanan (K-52) |
| IMBALAN | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| PENY, PENY_ROU | penyusutan aset tetap dan aset hak guna, **semua** tujuan |
| KIRIM, KOMISI, PROMOSI, LISTING, JUAL_KHUSUS | K-40, K-41, K-42, K-43, K-13 |
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90); bisa kredit |
| semua akun GA_* | beban umum tunai per pos (K-45) |
| AMORT_PREPAID, JASA_MANAJEMEN | amortisasi biaya dibayar di muka; alokasi biaya bersama (K-45) |
| BUNGA_BANK, BUNGA_SEWA | bunga semua fasilitas pinjaman (K-70, K-71), **bruto** sebelum bunga dikapitalisasi; bunga sewa |
| PDPT_BUNGA, LABA_JUAL_ASET | pendapatan bunga; laba pelepasan aset tetap; kredit |
| LAIN_LAIN | input lain-lain **dan** uang jaminan pelanggan yang dipotong (K-19, K-100); kredit |
| PROVISI_BEBAN | beban provisi |
| PAJAK_KINI, PAJAK_TANGGUHAN | beban pajak kini dan beban (manfaat) pajak tangguhan |
| VARIANS, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, semua akun K17_* | nol |

Akun neraca memuat saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit). `K17_UTANG_KONTRAKTOR` nol (K-17).

---

## P. Anggota dimensi dan syarat skenario

**Nama anggota yang wajib persis** (dirujuk lapis khusus atau engine; ditulis di `anggota.csv`, dimensi engine dengan lingkup `E5`):
- lini layanan `q`, tepat empat: `handling masuk`, `handling keluar`, `blasting`, `jasa tambahan`;
- bahan `m`: `bahan pembungkus`, `refrigeran`;
- energi `j`: `listrik` (cukup satu anggota);
- pool `g`, tepat sepuluh dan **berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf operasi`, `penyusutan aset operasi`, `listrik fasilitas`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan bangunan`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi operasi`. Nama pool boleh lain, urutannya tidak;
- kelompok SDM `k` (lingkup `L1`): `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`;
- tujuan beban `u` (lingkup `L1`): `PABRIK`, `JUAL`, `UMUM`.

Tipe posisi `t` dan pelanggan `c` bebas (nama generik, tanpa merek), mis. tipe `posisi palet dingin`, `posisi palet beku`, `area dedicated` dan pelanggan `pelanggan kontrak`, `pelanggan spot`. Basis upah tiap tipe (`JAM`, `BORONG`, atau `BULANAN`) ditulis sebagai atribut anggota tipe (`L2.E5.BASIS_UPAH=...`). Dimensi perjanjian konsesi `o` dan judul konten `w` tidak diberi anggota. Dimensi lapis umum lain mengikuti pola `PRD-03/masukan/anggota.csv`.
Baris daftar anggota (tidak diisi angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL, L3.OPS40.UNIT_TIPE, L3.OPS40.KANAL, L3.OPS40.LAYANAN, L3.OPS40.BAHAN, L3.OPS40.JENIS_ENERGI.

**Syarat skenario** (supaya kunci menguji semua kebijakan di atas):
1. Tiga bulan, Januari sampai Maret 2027, semua berstatus BP. Paling sedikit dua tipe posisi dan dua pelanggan; keempat lini layanan dan kedua bahan dipakai.
2. Pada paling sedikit satu tipe di paling sedikit satu bulan, jumlah permintaan melebihi kapasitas (terjual pro rata, ada yang ditolak). Pada tipe atau bulan lain permintaan di bawah kapasitas.
3. Pada paling sedikit satu tipe × pelanggan, minimum ditagih (sewa posisi tetap atau minimum charge) melebihi palet-hari terjual. Jumlah ditagih tiap tipe tidak melebihi kapasitasnya. Sewa area tetap per bulan diisi untuk paling sedikit satu tipe × pelanggan.
4. Hari tidak buka dan posisi tidak dapat dipakai tidak nol pada paling sedikit satu tipe di paling sedikit satu bulan (bukan di ketiga bulan).
5. Tarif pool diisi untuk listrik fasilitas (pool 4) dan air dan utilitas (pool 5); tarif pemeliharaan peralatan (pool 6) dikosongkan.
6. Okupansi total di bawah okupansi normal di paling sedikit satu bulan, sehingga beban kapasitas menganggur tidak nol.
7. Basis upah: paling sedikit satu tipe `JAM` dan satu tipe `BORONG` (dan satu `BULANAN` bila tipenya tiga atau lebih). Tarif borongan layanan diisi untuk paling sedikit satu lini.
8. Diskon kontrak, klaim suhu, klaim kehilangan, porsi blast, jasa tambahan per palet-hari, hari stok bahan, porsi variabel pool SEMI, beban penjualan khusus, hari layanan belum bernota, inflasi, dan kenaikan upah tidak nol.
9. Pembayaran di muka diterima di paling sedikit satu bulan dengan masa paling sedikit dua bulan, dan yang diperhitungkan tidak melebihi pendapatan neto pelanggan itu. Uang jaminan: ada penerimaan, pengembalian, dan pemotongan.
10. Pembagi tidak boleh nol: kapasitas dan permintaan tiap tipe, lama simpan tiap tipe, kilogram dan jam per batch, jam kerja per orang per hari, okupansi normal, jumlah jam orang, jam alat, dan luas semua tipe, serta stok awal atau pembelian tiap bahan. Putaran = 1 dan porsi biaya bersama = 1.
11. Semua input skenario (L1.17) kosong. Semua blok K-17 kosong. Neraca pembuka seimbang, termasuk saldo pembuka persediaan bahan (satuan dan rupiah), aset kontrak, pendapatan diterima di muka, dan uang jaminan.
