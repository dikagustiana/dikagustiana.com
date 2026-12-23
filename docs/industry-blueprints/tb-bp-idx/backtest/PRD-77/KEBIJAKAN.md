# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-77 (produsen listrik swasta: pembangkitan termal dan perjanjian jual beli tenaga listrik dengan satu pembeli)

Paket: lapis 1 umum, dua engine, dan lapis khusus PRD-77:
- engine E3, pembangkitan: dua unit pembangkit termal, bahan bakar dan bahan kimia, pemakaian sendiri, abu sisa pembakaran sebagai produk ikutan, overhead pembangkit, kekurangan ambil-atau-bayar bahan bakar, penggantian komponen utama, dan provisi pembongkaran. E3 **tidak** punya pendapatan listrik;
- engine E5, penjualan kapasitas per satuan waktu: kapasitas kontrak (MW-jam) dan energi neto (kWh) kepada satu pembeli, ditambah perjanjian jual beli tenaga listrik yang dicatat dengan model konsesi **campuran** (aset keuangan bagian dijamin + hak takberwujud), pendapatan dan beban konstruksi sistem tambahan, bunga dikapitalisasi, dan pendapatan bunga efektif.

Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N adalah kebijakan lapis umum; yang bertanda † diubah untuk paket ini. Bagian B sampai E ditulis per engine: K-10 sampai K-39 untuk E3 (subbagian .1), K-110 sampai K-147 untuk E5 (subbagian .2). Bagian E.3 (K-150 sampai K-156) menjelaskan aliran antar-engine.

Kalimat "dijumlah atas …" dan "per …" menunjuk dimensi di bagian P. Angka contoh di dokumen ini hanya penjelas; yang mengikat adalah cara hitungnya.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan E3: kWh (produk "listrik neto terkirim" dan unit masuk pembangkit dalam kWh bruto), MMBtu untuk bahan bakar, kg untuk bahan kimia dan penolong, m³ untuk air baku pendingin, ton untuk abu, jam mesin dan jam orang. Satuan E5: MW-jam untuk tipe kapasitas kontrak tersedia, kWh untuk tipe energi neto terkirim, satuan untuk perlengkapan baca meter, kWh untuk listrik kantor penagihan. Tidak ada pembulatan di langkah antara, juga untuk kuantitas: hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif kapasitas dan energi, harga bahan, nilai konstruksi, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, utang kontraktor, aset kontrak, dan seterusnya). Engine juga memakai saldo pembuka stok bahan dan abu (satuan dan rupiah), aset tetap engine, provisi pembongkaran, hak perjanjian, dan aset keuangan perjanjian; semuanya ada di `saldo_awal.csv` dengan id di `POS-SALDO.csv`.

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur tidak diisi di paket ini (pembangkit beroperasi 24 jam setiap hari), jadi hari kerja = hari kalender.
Input: L1.1.HARI_LIBUR (kosong).

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi, indeks upah, dan indeks tarif perjanjian.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Februari sudah berlaku penuh di Februari. Semua input berlabel "dasar" diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), pool overhead pembangkit tunai E3 bagian dasar dan bagian bertarif (K-29, K-29a), energi proses E3 (K-28), pool overhead E5 bagian dasar dan bagian bertarif (K-129, K-129a), dan energi langsung E5 (K-128).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam harian, tarif borongan, dan biaya shift tambahan (semuanya nol di paket ini, K-52).
- Diindeks dengan indeks perjanjian sendiri (K-111): tarif kapasitas dan tarif energi.
- Tidak diindeks (nilai nominal bulan itu): harga kontrak bahan, harga abu, minimum ambil-atau-bayar, nilai konstruksi, komponen utama, estimasi pembongkaran, sewa, angsuran, dan pos lain yang diisi per bulan.

Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual E3 (kWh diminta) dan permintaan E5 kedua tipe (SKEN_VOL); tarif kapasitas dan energi E5 serta harga abu (SKEN_HARGA); harga bahan E3 dan E5 (SKEN_BAHAN); energi proses E3, energi langsung E5, dan pool listrik kedua engine, bagian dasar maupun bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, tarif borongan, dan biaya shift (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu; di paket ini harga USD kedua engine kosong. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E3.HARGA_USD, L2.E5.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Kanal, volume, dan pendapatan

### B.1 Engine pembangkitan (E3)

**K-10 Volume dan pendapatan E3.** Satu produk (`listrik neto terkirim`) dan satu kanal (`pembeli tunggal tenaga listrik`). Volume jual E3 per produk × kanal = kWh neto diminta pembeli menurut dispatch × (1 + skenario volume). Harga jual E3 **tidak diisi**, jadi pendapatan kotor, potongan, klaim, retur, dan pendapatan neto E3 semuanya nol. Penjualan tenaga listrik diakui di E5 (K-113). Volume jual E3 tetap dipakai untuk merencanakan produksi (K-23) dan dilaporkan ke lapis umum sebagai volume jual kanal (K-155).
Input: L3.PRD77.KWH_DIMINTA (mengisi L2.E3.VOL_JUAL; jangan mengisi L2.E3.VOL_JUAL). L2.E3.HARGA, L2.E3.DISKON_PCT, L2.E3.KLAIM_PCT, L2.E3.RETUR_PCT, L2.E3.BEBAN_JUAL_LAIN kosong.

**K-15 Penjualan abu sisa pembakaran (produk ikutan).** Abu terbentuk di pembangkit (K-23a) dan dijual dari persediaannya (K-23b). Pendapatannya = ton abu terjual × harga jual abu × (1 + skenario harga), disajikan sebagai "Penjualan produk sampingan", dianggap tunai (tanpa piutang), dan dikenai PPN keluaran penuh pada tarif umum tanpa porsi kena PPN.
Beban olah dan jual abu = pendapatan abu × persen biaya olah dan jual. Beban ini disajikan di beban penjualan sebagai beban penjualan khusus engine (K-44), kena PPN masukan, dan masuk utang lain-lain; ia **tidak** masuk akrual.
Input: L2.E3.HARGA_IKUTAN, L2.E3.BIAYA_IKUTAN_PCT.

**K-16 Pendapatan E3 di laporan.** Pendapatan bersih yang berasal dari E3 = penjualan abu (K-15) saja. Tidak ada penjualan internal E3.
Input: L2.E3.PORSI_INTERNAL (kosong).

**K-17 Blok E3 yang tidak dipakai.** Netral (input kosong): kontrak menurut progres, cukai dan pita, pajak rokok, PPN berbasis harga eceran, cadangan penurunan nilai barang jadi, kemasan beredar dan jaminannya, proses ulang, pemakaian per barang jadi, refaksi, stok barang jadi, barang dalam proses, upah borongan, shift cadangan (K-22a), dan hak ambil-atau-bayar bahan (uang muka). Blok hak ini berbeda dari kekurangan ambil-atau-bayar di K-17a: kekurangan K-17a tetap langsung menjadi beban dan tidak membentuk hak. Bila blok hak kelak diisi: saldo hak = saldo awal + pembayaran − pemakaian − hangus dan disajikan sebagai aset operasi lain engine (K-95); pembayaran masuk dasar PPN masukan (K-81); pemakaian dan bagian hangus masuk beban pokok (K-37) dan bukan penyusutan.
Input (kosong): L2.E3.NILAI_KONTRAK, L2.E3.PCT_SELESAI, L2.E3.PUNGUT_TARIF, L2.E3.PUNGUT_PAJAK_PCT, L2.E3.PUNGUT_PORSI_KELUAR, L2.E3.PUNGUT_RUSAK_PCT, L2.E3.PUNGUT_DIO_PITA, L2.E3.PUNGUT_TUNDA_PCT, L2.E3.PUNGUT_HARI_TUNDA, L2.E3.PUNGUT_JAMINAN_PCT, L2.E3.PUNGUT_REFUND_PCT, L2.E3.PPN_HT_HJE, L2.E3.PPN_HT_TARIF, L2.E3.CAD_NRV_UNIT, L2.E3.KEMASAN, L2.E3.KEM_HARGA, L2.E3.KEM_BELI, L2.E3.KEM_KELUAR, L2.E3.KEM_KEMBALI_PCT, L2.E3.KEM_HILANG_PCT, L2.E3.KEM_PUTARAN, L2.E3.KEM_JAMINAN_UNIT, L2.E3.REWORK_PCT, L2.E3.RESEP_KELUAR, L2.E3.REFAKSI_PCT, L2.E3.DIO_JADI, L2.E3.PENGHAPUSAN_PCT, L2.E3.HARI_WIP, L2.E3.TARIF_BORONG, L2.E3.TARIF_BORONG_PRODUK, L2.E3.TIDAK_LEWAT, L2.E3.IKUTAN, L2.E3.BAYAR_HAK_BAHAN, L2.E3.PAKAI_HAK_BAHAN, L2.E3.HANGUS_HAK_BAHAN.
Saldo awal (nol): L2.E3.SALDO_HAK_BAHAN.

**K-17a Kekurangan ambil-atau-bayar bahan bakar.** Kontrak pasokan bahan bakar mewajibkan pembelian minimum per bulan (MMBtu). Kekurangan bulan itu = max(0; pembelian minimum − pembelian bahan bakar utama bulan itu dalam satuan (K-26)) × harga bahan bakar efektif bulan itu (harga kontrak × (1 − potongan mutu), K-26).
- Kekurangan disajikan di **beban pokok penjualan** bulan itu (akun TB `K3_ROYALTI`); ia tidak masuk persediaan dan tidak menambah stok.
- Utang kekurangan = kekurangan bulan itu × hari antara kekurangan dan pembayaran ÷ hari kalender bulan itu. Utang **dihitung ulang** setiap bulan dari kekurangan bulan itu, bukan saldo bergulir: bila bulan berikut tidak ada kekurangan, utangnya nol (dianggap lunas). Utang ini liabilitas operasi lain engine (K-96).
- Tanpa PPN masukan, tanpa akrual, tanpa utang lain-lain.

Input: L3.PRD77.MIN_BELI_BAHAN_BAKAR (hasilnya mengisi L2.E3.BEBAN_ROYALTI; jangan mengisi L2.E3.BEBAN_ROYALTI), L3.PRD77.HARI_BAYAR_TOP (mengisi L2.E3.HARI_BAYAR_ROYALTI).

**K-17b Komponen utama pembangkit (aset tetap yang dikelola engine).** Penggantian komponen utama dikapitalisasi ke "aset tetap yang dikelola engine", terpisah dari register aset lapis umum.
- Penambahan bulan itu = biaya komponen utama diganti; dibayar tunai bulan itu, tampil di arus kas **investasi** (K-103), masuk dasar PPN masukan (K-81), tanpa utang.
- Deplesi bulan itu = saldo aset tetap engine **akhir bulan lalu** ÷ sisa umur komponen bulan itu + nilai tercatat komponen lama yang dihapus bulan itu (input). Sisa umur diisi per bulan, **termasuk bulan berjalan**, dan berkurang satu tiap bulan: 36 di Januari, 35 di Februari, 34 di Maret. Pakai angka yang diisi untuk bulan itu apa adanya; jangan dikurangi satu lagi. Tanpa penambahan dan penghapusan, cara ini memberi deplesi yang sama tiap bulan (garis lurus atas sisa umur). Komponen yang ditambahkan bulan itu belum disusutkan bulan itu; mulai bulan berikut ia ikut saldo dan dibagi sisa umur yang sama. Penghapusan komponen lama mengurangi saldo yang sama.
- Saldo akhir = saldo awal + penambahan − deplesi.
- Deplesi (termasuk penghapusan) disajikan di **beban pokok penjualan** (akun TB `K3_DEPLESI`) dan ikut penyusutan total untuk EBITDA dan arus kas operasi (K-101).

Input: L3.PRD77.KOMPONEN_UTAMA_DIGANTI (mengisi L2.E3.CAPEX_ASET_LAIN), L3.PRD77.SISA_UMUR_KOMPONEN, L3.PRD77.PENGHAPUSAN_KOMPONEN (keduanya membentuk L2.E3.DEPLESI_ASET_LAIN; jangan mengisi L2.E3.CAPEX_ASET_LAIN dan L2.E3.DEPLESI_ASET_LAIN).

**K-17c Provisi pembongkaran.** Provisi yang dikelola engine:
- penambahan provisi bulan itu = max(0; estimasi biaya pembongkaran dalam nilai kini − saldo provisi **akhir bulan lalu**) ÷ sisa bulan umur pembangkit (nol bila sisa bulan nol). Disajikan di **beban pokok penjualan** (akun TB `K3_BEBAN_PROVISI`), nonkas;
- akresi (pelepasan diskonto) bulan itu = saldo provisi akhir bulan lalu × tingkat diskonto tahunan ÷ 12. Disajikan di **beban keuangan** (K-100; akun TB `K3_AKRESI`), nonkas;
- pembayaran pekerjaan pembongkaran mengurangi provisi dan dibayar tunai bulan itu;
- saldo akhir = saldo awal + penambahan + akresi − pembayaran. Liabilitas operasi lain engine (K-96).

Tanpa PPN. Pembayaran tampil di arus kas operasi lewat perubahan liabilitas modal kerja.
Input: L3.PRD77.ESTIMASI_BONGKAR_NK, L3.PRD77.SISA_BULAN_UMUR_PEMBANGKIT (keduanya membentuk L2.E3.BEBAN_PROVISI), L3.PRD77.DISKONTO_BONGKAR (membentuk L2.E3.AKRESI_LAIN), L3.PRD77.BONGKAR_DIBAYAR (mengisi L2.E3.REALISASI_PROVISI). Jangan mengisi ketiga baris engine itu.

### B.2 Engine perjanjian jual beli tenaga listrik (E5)

**K-110 Dimensi E5.** Dua tipe satuan jual (dimensi t): `kapasitas kontrak tersedia` (satuan MW-jam) dan `energi neto terkirim` (satuan kWh). Satu kanal: `pembeli tunggal tenaga listrik`. Satu perjanjian (dimensi o): `perjanjian jual beli tenaga listrik`, model akuntansi `CAMPURAN` (K-140). Semua hitungan volume, pendapatan, dan biaya dilakukan per tipe (× kanal bila disebut).

**K-111 Indeks dan tarif perjanjian.**
- Indeks tarif bulan t = hasil kali (1 + kenaikan indeks tarif) dari Januari sampai dan termasuk bulan t (seperti K-07, basis 1 sebelum Januari).
- Indeks bahan bakar bulan t dihitung dengan cara yang sama dari kenaikan indeks bahan bakar.
- Indeks energi = (1 − porsi komponen bahan bakar) × indeks tarif + porsi komponen bahan bakar × indeks bahan bakar.
- **Tarif kapasitas bagian pendapatan** per MW-jam = tarif kapasitas dasar × indeks tarif × (1 − porsi dijamin perjanjian). Bagian dijamin (porsi dijamin, mis. 60%) **tidak** menjadi pendapatan; ia diterima sebagai pelunasan aset keuangan (K-142).
- **Tarif energi** per kWh = tarif energi dasar × indeks energi.

Kedua tarif dikalikan (1 + skenario harga) sebelum dipakai (K-113).
Input: L3.PRD77.TARIF_KAPASITAS_DASAR, L3.PRD77.TARIF_ENERGI_DASAR, L3.PRD77.ESKALASI_TARIF, L3.PRD77.ESKALASI_BAHAN_BAKAR, L3.PRD77.PORSI_BAHAN_BAKAR_TARIF, L3.PRD77.PORSI_JAMINAN (hasilnya mengisi L2.E5.TARIF per tipe; jangan mengisi L2.E5.TARIF).

**K-113 Pendapatan kotor.** Per tipe × kanal = satuan **ditagih** (K-122) × tarif (K-111) × (1 + skenario harga). Untuk energi, satuan ditagih memuat kekurangan dari minimum ambil-atau-bayar pembeli, jadi pendapatan kotor energi memuat kompensasi itu.

**K-114 Denda ketersediaan (potongan).** Potongan = pendapatan kotor × persen denda ketersediaan, hanya untuk tipe kapasitas, dipotong di faktur. Mengurangi pendapatan dan dasar PPN. Denda **tidak** mengurangi penerimaan bagian dijamin (K-142).
Input: L3.PRD77.DENDA_KETERSEDIAAN_PCT (mengisi L2.E5.DISKON_PCT tipe kapasitas; jangan mengisi L2.E5.DISKON_PCT).

**K-115 Tagihan disengketakan (klaim).** Klaim = (pendapatan kotor − potongan) × porsi tagihan disengketakan pembeli, per tipe × kanal (di paket ini hanya energi). Mengurangi pendapatan dan dasar PPN bulan itu.
Input: L3.PRD77.SENGKETA_PCT (mengisi L2.E5.KLAIM_PCT; jangan mengisi L2.E5.KLAIM_PCT).

**K-116 Pendapatan neto.** Per tipe × kanal = kotor − potongan − klaim. Pendapatan neto kanal E5 = jumlah atas kedua tipe (tidak ada layanan tambahan dan insentif). Angka inilah pendapatan penjualan tenaga listrik, dasar tagihan untuk piutang (K-90), dan dasar PPN keluaran (K-80). Pendapatan konstruksi (K-141) ditambahkan ke pendapatan kanal di lapis umum tetapi **tidak** masuk dasar tagihan dan dasar PPN keluaran.

**K-117 Aset kontrak (energi dan kapasitas terkirim belum bernota).** Saldo per kanal = pendapatan neto kanal bulan itu (jumlah kedua tipe, K-116; tanpa konstruksi) × hari belum bernota ÷ hari kalender bulan itu. Dihitung ulang setiap bulan, tanpa PPN, dan **tidak mengurangi** piutang usaha (K-90). Aset operasi lain engine (K-95).
Input: L3.PRD77.HARI_BELUM_BERNOTA (mengisi L2.E5.HARI_BELUM_TAGIH; jangan mengisi L2.E5.HARI_BELUM_TAGIH).

**K-118 Blok E5 yang tidak dipakai.** Netral (input kosong): layanan tambahan, pendapatan diterima di muka, uang jaminan, pungutan pihak ketiga, sewa garis lurus, insentif, properti investasi, beban penjualan khusus E5, upah borongan dan pekerja harian E5, kewajiban konsesi dan liabilitasnya, bagi hasil, provisi pemeliharaan besar, kompensasi dan denda hari pelanggaran, biaya layanan pembayaran, dan seluruh blok konten. Dimensi layanan dan judul konten tidak diberi anggota.
Input (kosong): L2.E5.INTENSITAS, L2.E5.TARIF_LAYANAN, L2.E5.TERIMA_MUKA, L2.E5.MASA_MUKA, L2.E5.DEPOSIT_TERIMA, L2.E5.DEPOSIT_KEMBALI, L2.E5.DEPOSIT_POTONG, L2.E5.PUNGUT_PCT, L2.E5.TARIF_SELISIH, L2.E5.INSENTIF_BAYAR, L2.E5.MASA_INSENTIF, L2.E5.CAPEX_PROPERTI, L2.E5.BEBAN_JUAL_LAIN, L2.E5.TARIF_BORONG, L2.E5.TARIF_BORONG_Q, L2.E5.HC_HARIAN, L2.E5.RESEP_LAYANAN, L2.E5.ENERGI_UNIT_Q, L2.E5.KEWAJIBAN_KONSESI, L2.E5.PCT_BAGI, L2.E5.TARIF_AKRESI_LIAB, L2.E5.BAYAR_KONSESI, L2.E5.ESTIMASI_PEML, L2.E5.SIKLUS_BULAN, L2.E5.DISKONTO_PROVISI, L2.E5.PAKAI_PROVISI, L2.E5.KLAIM_KOMPENSASI, L2.E5.PORSI_KANAL_KOMP, L2.E5.TERIMA_KOMPENSASI, L2.E5.HARI_PELANGGARAN, L2.E5.DENDA_HARI, L2.E5.PCT_BIAYA_BAYAR, L2.E5.LAYANAN, L2.E5.JUDUL, L2.E5.KAP_KONTEN, L2.E5.TAYANG, L2.E5.SISA_TAYANG, L2.E5.NILAI_PULIH, L2.E5.PORSI_INTERNAL.

---

## C. Kapasitas dan volume

### C.1 Engine pembangkitan (E3): jam, rendemen, dan rencana produksi

**K-20 Jam tersedia.** Satu tahap (`unit pembangkit`). Jam tersedia = hari kerja × shift per hari × jam per shift × jumlah unit × (1 − porsi henti total).
Porsi henti total = jumlah hari henti overhaul terjadwal bulan itu (dijumlah atas **kedua** tipe E5, K-152) ÷ hari kalender + porsi henti paksa.
Kapasitas masuk per bulan (memo) = jam tersedia × kapasitas masuk per jam per unit.
Input: L3.PRD77.SHIFT_OPS, L3.PRD77.JAM_SHIFT_OPS, L3.PRD77.LINI_UNIT, L3.PRD77.KAP_JAM_UNIT, L3.PRD77.HARI_HENTI_OVERHAUL, L3.PRD77.HENTI_PAKSA_PCT (mengisi L2.E3.SHIFT, L2.E3.JAM_SHIFT, L2.E3.LINI, L2.E3.KAP_JAM, L2.E3.HENTI_PCT; jangan mengisi kelima baris engine itu).

**K-21 Rendemen, unit masuk, susut, dan abu.** Rendemen neto = 1 − porsi pemakaian sendiri terhadap kWh bruto. Unit masuk pembangkit (kWh bruto) = volume produksi neto ÷ rendemen neto. Unit masuk inilah **input produksi**. Abu terbentuk = unit masuk × koefisien abu per kWh bruto. Susut tak terpakai (memo) = unit masuk × (1 − rendemen − koefisien abu).
Input: L3.PRD77.PEMAKAIAN_SENDIRI_PCT (membentuk L2.E3.REND_PCT; jangan mengisi L2.E3.REND_PCT), L2.E3.KOEF_IKUTAN.

**K-22 Jam mesin, jam orang, utilisasi.** Jam mesin = unit masuk × jam mesin per kWh bruto. Jam orang = unit masuk × jam orang per kWh bruto. Utilisasi = jam mesin ÷ jam tersedia (K-20); utilisasi penentu = utilisasi satu-satunya tahap. Kebutuhan operator (memo) = operator per unit per shift × jumlah unit × shift.
Input: L3.PRD77.JAM_MESIN_PER_KWH (mengisi L2.E3.JAM_MESIN_UNIT), L2.E3.JAM_ORANG_UNIT, L3.PRD77.ORANG_PER_UNIT_SHIFT (mengisi L2.E3.ORANG_PER_LINI), L2.E3.HC_HARIAN (kosong, memo).

**K-22a Shift tambahan E3.** Engine E3 punya blok shift tambahan, tetapi shift cadangan dan biaya shift tidak diisi di paket ini, sehingga tidak ada shift yang dibuka, jam tersedia tidak bertambah, dan biaya shift nol. Bila diisi: shift dibuka = min(shift cadangan; kekurangan jam ÷ jam satu shift, dibulatkan ke atas), biayanya = shift dibuka × biaya per shift × indeks upah × (1 + skenario upah) dan menjadi bagian upah harian kelompok LANGSUNG di antarmuka lapis umum (K-52), **bukan** bagian upah harian engine.
Input: L2.E3.SHIFT_CADANGAN, L2.E3.BIAYA_SHIFT_DASAR (keduanya kosong).

**K-23 Rencana produksi.** Tidak ada stok barang jadi (listrik tidak disimpan): target stok akhir nol, tidak ada penghapusan, dan volume produksi neto = volume jual E3 (K-10).

**K-23a Abu terbentuk dan kreditnya.** Nilai realisasi neto (NRV) per ton abu = harga jual abu × (1 + skenario harga) × (1 − persen biaya olah dan jual). Abu dinilai pada NRV saat terbentuk: nilai masuk persediaan abu = ton terbentuk (K-21) × NRV. Jumlah yang sama **mengurangi** biaya produksi listrik (kredit produk ikutan, K-34).

**K-23b Persediaan dan penjualan abu.** Target stok akhir abu (ton) = abu terbentuk bulan berikut (K-03) × hari stok abu ÷ hari kalender **bulan itu**. Ton terjual = max(0; stok awal + terbentuk − target stok akhir). Stok akhir = stok awal + terbentuk − terjual.
Rata-rata tertimbang bulanan: nilai rata-rata per ton = (saldo Rp awal + nilai masuk bulan itu) ÷ (stok awal + terbentuk). Beban pokok abu terjual = ton terjual × nilai rata-rata, disajikan di beban pokok penjualan (K-37). Saldo akhir Rp = saldo awal + nilai masuk − beban pokok abu.
Input: L2.E3.DIO_IKUTAN.

### C.2 Engine perjanjian (E5): kapasitas, permintaan, dan satuan ditagih

**K-120 Kapasitas per tipe.**
- Unit fisik: tipe kapasitas = kapasitas kontrak terbukti (MW); tipe energi = kapasitas neto terpasang (kW).
- Unit tersedia = unit fisik − kapasitas keluar karena overhaul atau derating (per tipe).
- Hari jual = hari kalender − hari henti overhaul tipe itu.
- Kapasitas bulan itu = unit tersedia × hari jual × jam penyerahan per hari. Untuk kapasitas satuannya MW-jam, untuk energi kWh.
- Luas tipe (basis alokasi, K-132) = unit tersedia × luas per unit.

Input: L3.PRD77.KAP_KONTRAK_TERBUKTI, L3.PRD77.KAP_NETO_TERPASANG (mengisi L2.E5.UNIT_FISIK), L3.PRD77.MW_TUTUP_OVERHAUL (mengisi L2.E5.UNIT_TUTUP), L3.PRD77.HARI_HENTI_OVERHAUL (mengisi L2.E5.HARI_TUTUP), L3.PRD77.JAM_PER_HARI (mengisi L2.E5.PUTARAN), L2.E5.LUAS_UNIT. Jangan mengisi L2.E5.UNIT_FISIK, UNIT_TUTUP, HARI_TUTUP, dan PUTARAN.

**K-121 Permintaan, terjual, ditolak, okupansi.**
- Permintaan kapasitas (MW-jam) = kapasitas kontrak terbukti × **hari kalender** × jam per hari × (1 + skenario volume). Permintaan ini **tidak** dikurangi overhaul atau derating; pembeli meminta kapasitas kontrak penuh.
- Permintaan energi (kWh) = kWh neto diminta pembeli (jumlah atas produk E3) × (1 + skenario volume).
- Terjual per tipe × kanal = permintaan × min(1; kapasitas tipe ÷ jumlah permintaan semua kanal tipe itu); nol bila permintaan nol. Jadi bila permintaan melebihi kapasitas, terjual = kapasitas, dibagi pro rata antarkanal.
- Ditolak = permintaan − terjual (memo; kapasitas ditolak bila overhaul atau derating).
- Okupansi tipe = terjual tipe ÷ kapasitas tipe.
- **Okupansi total** = jumlah terjual kedua tipe ÷ jumlah kapasitas kedua tipe. Angka ini **menjumlah MW-jam dan kWh apa adanya**; karena kWh jauh lebih besar, okupansi total hampir sama dengan okupansi energi.

Input: L3.PRD77.KWH_DIMINTA (membentuk L2.E5.PERMINTAAN tipe energi), L3.PRD77.KAP_KONTRAK_TERBUKTI dan L3.PRD77.JAM_PER_HARI (membentuk L2.E5.PERMINTAAN tipe kapasitas). Jangan mengisi L2.E5.PERMINTAAN.

**K-122 Satuan ditagih dan minimum ambil-atau-bayar pembeli.** Satuan ditagih = yang lebih besar antara terjual dan minimum ditagih. Minimum hanya diisi untuk tipe energi (kWh minimum ambil-atau-bayar); untuk kapasitas ditagih = terjual. Selisih ditagih − terjual (memo "kompensasi ambil-atau-bayar") sudah termasuk pendapatan kotor energi (K-113). Hanya pendapatan kotor dan penerimaan bagian dijamin (K-142) yang memakai satuan ditagih; volume, biaya, dan amortisasi memakai **terjual**.
Input: L3.PRD77.TOP_KWH_MINIMUM (mengisi L2.E5.MIN_TAGIH tipe energi; jangan mengisi L2.E5.MIN_TAGIH).

**K-123 Jam orang, jam alat, kebutuhan operator.** Jam orang tipe = terjual tipe × jam orang per satuan. Jam alat tipe = terjual tipe × jam alat per satuan. Kebutuhan operator dan jam orang tersedia hanya memo.
Input: L2.E5.JAM_ORANG_UNIT, L2.E5.JAM_ALAT_UNIT, L2.E5.JAM_ORANG_HARI.

**K-123a Shift E5.** Engine E5 tidak punya blok shift.

---

## D. Bahan dan energi

### D.1 Engine pembangkitan (E3)

**K-24 Pemakaian bahan.** Pemakaian standar = unit masuk (kWh bruto, K-21) × pemakaian per kWh bruto: heat rate untuk bahan bakar utama (MMBtu per kWh bruto), pemakaian bahan kimia dan penolong per kWh bruto. Pemakaian rencana = pemakaian standar × (1 + susut opname bahan itu). Susut opname hanya diisi untuk bahan bakar.
Input: L3.PRD77.HEAT_RATE_BRUTO, L3.PRD77.PAKAI_PENOLONG (mengisi L2.E3.RESEP_MASUK), L3.PRD77.SUSUT_OPNAME_PCT (mengisi L2.E3.SELISIH_PAKAI). Jangan mengisi kedua baris engine itu.

**K-26 Pembelian bahan.** Target stok akhir bahan = pemakaian rencana bulan berikut (K-03) × hari stok bahan ÷ hari kalender **bulan itu**. Pembelian (satuan) = pemakaian + target stok akhir − stok awal, minimal nol. Pembelian (Rp) = pembelian satuan × harga bahan.
Harga bahan = harga kontrak × (1 − potongan harga karena mutu) × (1 + skenario bahan). Harga tanpa PPN dan tidak diindeks. Refaksi tidak diisi.
Input: L3.PRD77.HARGA_KONTRAK_BAHAN, L3.PRD77.POTONGAN_MUTU_PCT (membentuk L2.E3.HARGA_LOKAL), L3.PRD77.HARI_STOK_BAHAN (mengisi L2.E3.DIO_BAHAN). Jangan mengisi L2.E3.HARGA_LOKAL dan L2.E3.DIO_BAHAN.

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok satuan awal + pembelian satuan). Pemakaian Rp = pemakaian satuan × harga rata-rata; biaya bahan produk = pemakaian rencana × harga rata-rata (termasuk susut opname). Saldo akhir Rp = saldo awal + pembelian − pemakaian.

**K-28 Energi proses (air baku pendingin).** Dibebankan langsung ke produk, tidak lewat pool: unit masuk × pemakaian air per kWh bruto × harga air × indeks inflasi × (1 + skenario energi). Biaya ini dibayar dengan faktur: masuk dasar PPN masukan (K-81), akrual (K-66), dan utang lain-lain (K-92).
Input: L2.E3.ENERGI_UNIT, L2.E3.HARGA_ENERGI.

### D.2 Engine perjanjian (E5)

**K-124 Pemakaian perlengkapan baca meter.** Pemakaian = terjual tipe × pemakaian per satuan terjual, dijumlah atas tipe (di paket ini hanya tipe energi).
Input: L2.E5.RESEP_UNIT.

**K-126 Pembelian perlengkapan.** Sama dengan K-26: target stok akhir = pemakaian bulan berikut × hari stok ÷ hari kalender bulan itu; pembelian = max(0; pemakaian + target − stok awal); harga = (harga rupiah + harga USD × kurs) × (1 + skenario bahan), tanpa PPN dan tanpa indeks.
Input: L2.E5.HARGA_LOKAL, L2.E5.DIO_BAHAN, L2.E5.HARGA_USD (kosong).

**K-127 Rata-rata tertimbang perlengkapan.** Sama dengan K-27: harga rata-rata = (saldo Rp awal + pembelian Rp) ÷ (stok awal + pembelian). Pemakaian Rp = pemakaian × harga rata-rata. Biaya bahan per tipe = pemakaian tipe × harga rata-rata.

**K-128 Energi langsung (listrik kantor penagihan).** Per tipe = terjual tipe × pemakaian energi per satuan × harga energi × indeks inflasi × (1 + skenario energi) (di paket ini hanya tipe kapasitas, per MW-jam). Tidak lewat pool. Masuk dasar PPN masukan (K-81), akrual (K-66), dan utang lain-lain (K-92).
Input: L2.E5.ENERGI_UNIT, L2.E5.HARGA_ENERGI.

---

## E. Pool biaya, beban pokok, perjanjian, dan aliran antar-engine

### E.1 Engine pembangkitan (E3): upah langsung, overhead pembangkit, dan beban pokok

**K-29 Pool overhead pembangkit.** Sepuluh pool, berurutan:

| No | Pool | Isi | Basis alokasi |
|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama E3 | jam orang |
| 2 | Staf pembangkit | Biaya SDM kelompok STAF_PABRIK × porsi E3 | jam orang |
| 3 | Penyusutan pembangkit | (Penyusutan aset tetap + aset hak guna bertujuan PABRIK) × porsi E3 | jam mesin |
| 4 | Listrik pembangkit | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi); dasar tidak diisi (nol) | jam mesin |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | jam mesin |
| 6 | Pemeliharaan mesin | Bagian dasar: kontrak pemeliharaan jangka panjang dan rutin × indeks inflasi | jam mesin |
| 7 | Pemeliharaan bangunan | Dasar × indeks inflasi | luas produk |
| 8 | Keamanan dan rumah tangga | Dasar × indeks inflasi | jam orang |
| 9 | Pemantauan emisi dan laboratorium | Dasar × indeks inflasi | volume produksi (kWh neto) |
| 10 | Asuransi pembangkit | Dasar × indeks inflasi | jam mesin |

Porsi biaya bersama E3 diisi lapis khusus (K-153). Pool 4 sampai 10 (termasuk bagian bertarif, K-29a) adalah **overhead pembangkit tunai**: masuk dasar PPN masukan (K-81), akrual (K-66), dan utang lain-lain (K-92).
Input: L3.PRD77.AIR_UTILITAS, L3.PRD77.PEML_MESIN_KONTRAK, L3.PRD77.PEML_BANGUNAN, L3.PRD77.KEAMANAN_PEMBANGKIT, L3.PRD77.PEMANTAUAN_EMISI, L3.PRD77.ASURANSI_PEMBANGKIT (mengisi L2.E3.POOL_AIR_DASAR, L2.E3.POOL_PEML_MESIN_DASAR, L2.E3.POOL_PEML_BANG_DASAR, L2.E3.POOL_RT_PABRIK_DASAR, L2.E3.POOL_MUTU_DASAR, L2.E3.POOL_ASURANSI_PABRIK_DASAR; jangan mengisi baris engine itu), L2.E3.POOL_LISTRIK_DASAR (kosong), L2.E3.LUAS_PRODUK.

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool E3).** Pool 4, 5, dan 6 punya tarif per jam mesin, pada harga awal. Bagian mengikuti kegiatan = tarif × jumlah jam mesin (K-22) × indeks inflasi, dan untuk listrik juga × (1 + skenario energi).
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar (overhead pembangkit tunai, K-29).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke produk menurut porsi jam mesin produk, seluruhnya variabel, tanpa faktor serap; ia menambah overhead produk (K-32 langkah 5) walaupun utilisasi di bawah normal.

Input: L2.E3.POOL_LISTRIK_TARIF, L2.E3.POOL_AIR_TARIF, L2.E3.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (pool 4–6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E3.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur.** Faktor serap = min(1; utilisasi penentu (K-22) ÷ faktor kapasitas normal pembangkit). Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Jumlah bagian tetap yang tidak terserap = "Beban kapasitas menganggur" E3, disajikan di beban pokok penjualan bulan itu.
Input: L3.PRD77.KAP_NORMAL_PEMBANGKIT (mengisi L2.E3.KAP_NORMAL; jangan mengisi L2.E3.KAP_NORMAL).

**K-32 Urutan alokasi overhead E3.**
1. Kumpulkan sepuluh pool (K-29; pool 4–6 bagian dasar saja).
2. Pecah variabel dan tetap (K-30).
3. Faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk (jam orang, jam mesin, luas, atau kWh neto). Pool yang jumlah basisnya nol tidak dialokasikan dan seluruh (variabel + tetap terserap)-nya ikut beban kapasitas menganggur. Di paket ini hanya ada satu produk dan semua basis tidak nol, jadi seluruh (variabel + tetap terserap) masuk produk.
5. Tambahkan bagian mengikuti kegiatan (K-29a). Hasilnya **overhead per produk**.

**K-33 Upah langsung E3.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58) × porsi biaya bersama E3, dibagi ke produk menurut porsi jam orang (satu produk: seluruhnya). Tidak terkena faktor serap. Upah harian engine nol (basis upah BULANAN).
Input: L3.PRD77.BASIS_UPAH_PEMBANGKIT (mengisi L2.E3.BASIS_UPAH; jangan mengisi L2.E3.BASIS_UPAH), L1.9.TARIF_JAM_HARIAN.

**K-34 Biaya produksi.** Biaya konversi bulan itu = upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32); tidak termasuk bahan dan beban kapasitas menganggur. Angka ini juga isi akun TB `BIAYA_DISERAP` (O.2). Biaya produksi bulan itu = biaya bahan (K-27, kedua bahan) + biaya konversi − kredit abu (K-23a). Tidak ada barang dalam proses: biaya selesai = biaya produksi.

**K-35 Beban pokok listrik.** Biaya per kWh neto = (saldo barang jadi awal (nol) + biaya selesai) ÷ (stok awal (nol) + volume produksi). Beban pokok produk = volume jual × biaya per kWh = biaya produksi bulan itu. Tidak ada afkir.

**K-36 Varians produksi.** Pada bulan BP varians nol.
Input: L2.E3.COGM_GL, L2.E3.COGM_KARTU, L2.E3.PAKAI_GL, L2.E3.SUSUT_UKUR (kosong pada bulan BP).

**K-37 Beban pokok E3 di laporan.** Beban pokok listrik (K-35) + beban kapasitas menganggur E3 (K-31) + beban pokok abu terjual (K-23b) + deplesi komponen utama termasuk penghapusan (K-17b) + penambahan provisi pembongkaran (K-17c) + kekurangan ambil-atau-bayar bahan bakar (K-17a) + varians (nol) + blok yang tidak dipakai (nol, K-17). Akresi provisi **tidak** masuk beban pokok (beban keuangan).

**K-38 Padanan istilah lapis umum untuk E3.** "Overhead tunai engine" E3 = pool 4 sampai 10 termasuk bagian bertarif + energi proses. "Pembelian bahan" E3 = pembelian bahan bakar dan bahan kimia (K-26). Kelompok STAF_PABRIK dan tujuan PABRIK berarti staf dan aset pembangkitan yang dipakai bersama dengan penagihan (K-153).

**K-39 Memo dan cek E3.** Kapasitas masuk per bulan, susut tak terpakai, cek massa, jam orang tersedia, kebutuhan operator, bagian variabel beban pokok, margin per kWh (bagi nol karena E3 tanpa pendapatan, K-10; pos memo saja), dan cek pembanding aktual tidak memengaruhi laporan.

### E.2 Engine perjanjian (E5): upah langsung, overhead penagihan, dan beban pokok

**K-129 Pool overhead penagihan dan pengelolaan perjanjian.** Sepuluh pool, berurutan:

| No | Pool | Isi | Basis alokasi |
|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama E5 | jam orang |
| 2 | Staf penagihan | Biaya SDM kelompok STAF_PABRIK × porsi E5 | jam orang |
| 3 | Penyusutan bersama | (Penyusutan aset tetap + aset hak guna bertujuan PABRIK) × porsi E5 | jam alat |
| 4 | Listrik kantor | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | jam alat |
| 5 | Air dan utilitas | Bagian dasar: dasar × indeks inflasi | satuan terjual (MW-jam + kWh) |
| 6 | Pemeliharaan perangkat | Bagian dasar: dasar × indeks inflasi | jam alat |
| 7 | Pemeliharaan ruang | Dasar × indeks inflasi | luas tipe |
| 8 | Kebersihan dan keamanan | Dasar × indeks inflasi | luas tipe |
| 9 | Mutu layanan | Dasar × indeks inflasi | satuan terjual (MW-jam + kWh) |
| 10 | Asuransi operasi | Dasar × indeks inflasi | jam alat |

Pool 4 sampai 10 termasuk bagian bertarif adalah overhead tunai E5: dasar PPN masukan (K-81), akrual (K-66), utang lain-lain (K-92).
Input: L2.E5.POOL_LISTRIK_DASAR, L2.E5.POOL_AIR_DASAR, L2.E5.POOL_PEML_ALAT_DASAR, L2.E5.POOL_PEML_BANG_DASAR, L2.E5.POOL_KEBERSIHAN_DASAR, L2.E5.POOL_MUTU_DASAR, L2.E5.POOL_ASURANSI_DASAR.

**K-129a Bagian pool yang mengikuti kegiatan (tarif pool E5).** Pada harga awal:
- pool 4 (listrik kantor): tarif × jumlah jam alat kedua tipe × indeks inflasi × (1 + skenario energi);
- pool 5 (air dan utilitas): tarif × jumlah satuan terjual kedua tipe (MW-jam + kWh, dijumlah apa adanya) × indeks inflasi;
- pool 6 (pemeliharaan perangkat): tarif × jumlah jam alat × indeks inflasi.

Ketentuannya sama dengan K-29a: jumlah yang dibayar = bagian dasar + bagian bertarif; hanya bagian dasar masuk K-130 sampai K-132; bagian bertarif dibebankan langsung ke tipe menurut porsi jam alat tipe (pool 4 dan 6) atau porsi satuan terjual tipe (pool 5), seluruhnya variabel, tanpa faktor serap.
Input: L2.E5.POOL_LISTRIK_TARIF, L2.E5.POOL_AIR_TARIF, L2.E5.POOL_PEML_ALAT_TARIF.

**K-130 Pemisahan variabel dan tetap E5.** Seperti K-30.
Input: L2.E5.POOL_VAR_PCT.

**K-131 Okupansi normal dan beban kapasitas menganggur E5.** Faktor serap = min(1; okupansi total (K-121) ÷ faktor kapasitas normal perjanjian). Bagian tetap tidak terserap = beban kapasitas menganggur E5, di beban pokok bulan itu.
Input: L3.PRD77.UTIL_NORMAL (mengisi L2.E5.OKUPANSI_NORMAL; jangan mengisi L2.E5.OKUPANSI_NORMAL).

**K-132 Alokasi overhead E5.** Langkah sama dengan K-32: (variabel + tetap terserap) tiap pool dibagi ke kedua tipe menurut porsi basis tipe (jam orang, jam alat, satuan terjual, atau luas tipe, K-120, K-123) terhadap jumlah basis kedua tipe; pool dengan jumlah basis nol ikut beban kapasitas menganggur; lalu tambahkan bagian bertarif per tipe (K-129a). Hasilnya **overhead per tipe**. Basis satuan terjual menjumlah MW-jam dan kWh apa adanya, sehingga hampir seluruh pool 5 dan 9 jatuh ke tipe energi.

**K-133 Upah langsung E5.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58) × porsi biaya bersama E5, dibagi ke tipe menurut porsi jam orang tipe terhadap jumlah jam orang kedua tipe. Tidak terkena faktor serap. Upah harian dan borongan E5 nol (kedua tipe BULANAN).
Input: L2.E5.BASIS_UPAH.

**K-134 Beban pokok per tipe.** Per tipe = biaya perlengkapan (K-127) + upah langsung (K-133) + energi langsung (K-128) + overhead per tipe (K-132). Tidak ada persediaan barang jadi E5. Di TB, biaya perlengkapan masuk akun `HPP`, sedangkan upah, energi, dan overhead E5 tetap di akunnya menurut sifat dan **tidak** masuk `BIAYA_DISERAP` (O.2).

**K-136 Varians E5.** Nol pada bulan BP.
Input: L2.E5.BIAYA_OPS_GL, L2.E5.PAKAI_GL, L2.E5.PDPT_GL (kosong pada bulan BP).

**K-137 Beban pokok E5 di laporan.** Jumlah beban pokok kedua tipe (K-134) + beban kapasitas menganggur E5 (K-131) + beban konstruksi (K-141) + amortisasi hak (K-145) + varians (nol) + blok tidak dipakai (nol, K-118). Bunga efektif aset keuangan **bukan** pengurang beban pokok (K-142).

**K-138 Padanan istilah lapis umum untuk E5.** "Overhead tunai engine" E5 = pool 4 sampai 10 termasuk bagian bertarif + energi langsung. "Pembelian bahan" E5 = pembelian perlengkapan baca meter (K-126). Biaya konstruksi **bukan** overhead tunai dan bukan pembelian bahan; ia punya utang kontraktor sendiri (K-141).

### E.2a Engine perjanjian (E5): model konsesi campuran

**K-140 Model akuntansi perjanjian.** Perjanjian dicatat dengan model `CAMPURAN`: bagian nilai konstruksi yang pembayarannya dijamin pembeli lewat pembayaran kapasitas (porsi dijamin) menjadi **aset keuangan** (dicatat pada biaya diamortisasi dengan bunga efektif); sisanya menjadi **hak** takberwujud yang diamortisasi. Model teks hanya dipakai cek memo; angka mengikuti K-141 sampai K-146 apa pun teksnya.
Input: L3.PRD77.MODE_AKUNTANSI (mengisi L2.E5.MODE_KONSESI), L3.PRD77.PORSI_JAMINAN (mengisi L2.E5.PORSI_DIJAMIN). Jangan mengisi kedua baris engine itu.

**K-141 Konstruksi sistem tambahan.**
- Beban konstruksi bulan itu = biaya konstruksi menurut sertifikat kemajuan kontraktor (input). Disajikan di beban pokok penjualan E5 (K-137).
- Pendapatan konstruksi = beban konstruksi × (1 + margin konstruksi). Pendapatan ini **nonkas**: tidak ditagih, tidak menimbulkan piutang, dan tidak masuk dasar PPN keluaran. Ia ditambahkan ke pendapatan kanal di lapis umum menurut porsi pendapatan konstruksi per kanal (di paket ini 100% ke kanal pembeli; K-155).
- Utang kontraktor (saldo akhir) = beban konstruksi bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang kontraktor ÷ hari kalender bulan itu, tetapi **paling besar** saldo utang kontraktor akhir bulan lalu + beban konstruksi bulan itu × (1 + tarif PPN × porsi PPN masukan). Batas ini mencegah pembayaran negatif bila hari utang lebih panjang daripada bulan itu; di masukan ini batasnya tidak mengikat di ketiga bulan. Selain batas itu, utang dihitung ulang setiap bulan dari biaya bulan itu (bukan saldo bergulir). Liabilitas operasi lain engine (K-96); pembayaran kontraktor tampil di arus kas operasi lewat perubahan utang ini.
- Beban konstruksi masuk **dasar PPN masukan** (K-81) tanpa masuk utang lain-lain dan akrual.

Input: L3.PRD77.BIAYA_KONSTRUKSI_EPC (mengisi L2.E5.BIAYA_KONSTRUKSI), L3.PRD77.MARGIN_KONSTRUKSI (mengisi L2.E5.MARGIN_KONSTRUKSI), L3.PRD77.PORSI_KANAL_KONSTRUKSI (mengisi L2.E5.PORSI_KANAL_KONSTR), L3.PRD77.HARI_UTANG_KONTRAKTOR (mengisi L2.E5.HARI_BAYAR_KONTRAKTOR). Jangan mengisi keempat baris engine itu.
Saldo awal: L2.E5.UTANG_KONTRAKTOR.

**K-142 Aset keuangan perjanjian (bagian dijamin).** Per perjanjian:
- penambahan dari konstruksi = pendapatan konstruksi (K-141, **termasuk** margin) × porsi dijamin;
- pendapatan bunga efektif = saldo aset keuangan **akhir bulan lalu** × suku bunga implisit tahunan ÷ 12. Penambahan bulan itu belum berbunga bulan itu. Bunga efektif disajikan di **pendapatan (beban) lain-lain** (K-100), bukan di pendapatan usaha dan bukan di beban keuangan; ia nonkas dan tanpa PPN;
- **penerimaan kapasitas bagian dijamin** = porsi dijamin × tarif kapasitas dasar × indeks tarif × satuan kapasitas **ditagih** (K-122), dijumlah atas kanal. Penerimaan ini tidak dikurangi denda ketersediaan (K-114) dan tidak dikalikan skenario harga. Ia dianggap diterima tunai bulan itu, tidak masuk pendapatan, piutang, maupun dasar PPN;
- saldo akhir = saldo awal + penambahan + bunga efektif − penerimaan bagian dijamin. Aset operasi lain engine (K-95), sehingga perubahannya tampil di arus kas operasi.

Input: L3.PRD77.SUKU_BUNGA_IMPLISIT (mengisi L2.E5.TARIF_EFEKTIF; jangan mengisi). Penerimaan dibentuk lapis khusus dan mengisi L2.E5.TERIMA_KETERSEDIAAN (jangan mengisi).

**K-143 Hak perjanjian (bagian tidak dijamin).** Per perjanjian:
- penambahan hak bulan itu = pendapatan konstruksi × (1 − porsi dijamin) + bunga dikapitalisasi bulan itu (K-144). Kewajiban konsesi kosong;
- saldo hak akhir = saldo awal + penambahan − amortisasi (K-145).

Hak disajikan sebagai aset tetap yang dikelola engine (K-102). Seluruh penambahan hak, **termasuk** margin konstruksi dan bunga dikapitalisasi yang nonkas, tampil sebagai pengeluaran di arus kas **investasi** (K-103). Penambahan hak tidak dikenai PPN masukan (PPN konstruksi sudah di K-141).

**K-144 Bunga dikapitalisasi ke hak.** Bunga dikapitalisasi = min(saldo hak **akhir bulan lalu** × tingkat kapitalisasi bunga tahunan ÷ 12; jumlah bunga semua pinjaman bulan itu (K-70, K-71; tanpa bunga sewa)). Jumlah ini menambah hak (K-143) dan **mengurangi** beban keuangan (K-100). Bunga pinjaman tetap dibayar tunai penuh (K-70). Di TB, akun `BUNGA_BANK` tetap bruto dan bunga dikapitalisasi dicatat sebagai pengurang di akun `KAPITALISASI_BUNGA` (O.2).
Input: L3.PRD77.TARIF_BUNGA_KAPITAL (mengisi L2.E5.TARIF_KAPITAL; jangan mengisi).

**K-145 Amortisasi hak.** Amortisasi bulan itu = (saldo hak akhir bulan lalu + penambahan bulan itu) × [porsi garis lurus × (1 ÷ sisa bulan masa perjanjian termasuk bulan itu) + (1 − porsi garis lurus) × min(1; lalu lintas bulan itu ÷ sisa lalu lintas proyeksi termasuk bulan itu)].
- Lalu lintas bulan itu = jumlah satuan **terjual** kedua tipe E5 (MW-jam kapasitas + kWh energi, dijumlah apa adanya) × porsi energi milik perjanjian. Jadi MW-jam ikut dijumlah dengan kWh.
- Sisa bulan kosong berarti bagian garis lurus nol; sisa lalu lintas kosong berarti bagian lalu lintas nol.
- Amortisasi disajikan di beban pokok penjualan E5 (K-137, akun TB `K17_BEBAN_AMORT_HAK`) dan ikut penyusutan total (K-101).

Input: L3.PRD77.PORSI_GARIS_LURUS_HAK, L3.PRD77.SISA_BULAN_PERJANJIAN, L3.PRD77.SISA_ENERGI_PROYEKSI, L3.PRD77.PORSI_ENERGI_PERJANJIAN (mengisi L2.E5.PORSI_GARIS_LURUS, L2.E5.SISA_BULAN, L2.E5.SISA_LALIN, L2.E5.PORSI_LALIN; jangan mengisi baris engine itu).

**K-146 Ringkasan penyajian perjanjian.**
- Pendapatan bersih: pendapatan konstruksi (K-141).
- Beban pokok: beban konstruksi (K-141) + amortisasi hak (K-145).
- Pendapatan (beban) lain-lain: bunga efektif (K-142).
- Beban keuangan: dikurangi bunga dikapitalisasi (K-144).
- Aset modal kerja: aset keuangan (K-142). Aset tetap engine: hak (K-143). Liabilitas modal kerja: utang kontraktor (K-141).
- Arus kas investasi: penambahan hak (K-143). Arus kas operasi: perubahan aset keuangan dan utang kontraktor, ditambah amortisasi hak lewat penyusutan total.

**K-147 Memo perjanjian.** Kerugian kredit ekspektasian = persen ECL × saldo aset keuangan (memo; **tidak** dibukukan, tidak mengurangi aset keuangan dan tidak menjadi beban). Pendapatan usaha, tarif rata-rata, pendapatan per kWh, laba kotor per kWh, dan biaya per kWh lapis khusus adalah memo (K-156).
Input: L3.PRD77.ECL_PCT.

### E.3 Aliran antar-engine dan lingkup

**K-150 Lingkup dimensi.** Kanal lapis umum hanya satu, `pembeli tunggal tenaga listrik`, dipakai bersama kedua engine (E3 dan E5 masing-masing punya anggota kanal bernama sama, dijumlah ke satu kanal lapis umum). Input lapis umum per kanal (DSO, persen cadangan, porsi kena PPN, ongkos kirim, komisi, listing) berlaku untuk kanal itu. Produk, tahap, bahan E3, abu, energi proses, dan pool E3 adalah dimensi E3; tipe, bahan E5, energi E5, pool E5, dan perjanjian adalah dimensi E5.

**K-151 Volume: satu dispatch untuk dua engine.** kWh neto diminta pembeli diisi sekali di lapis khusus dan dipakai dua kali: sebagai volume jual dan produksi E3 (K-10, K-23) dan sebagai permintaan energi E5 (K-121). Jadi kWh dibangkitkan E3 = kWh terjual E5 selama permintaan energi tidak melebihi kapasitas energi E5. Pembangkitan E3 tidak dibatasi kapasitas E5 dan sebaliknya; tidak ada pemeriksaan otomatis selain cek memo.

**K-152 Hari henti overhaul.** Hari henti overhaul per tipe E5 diisi sekali di lapis khusus: mengurangi hari jual tipe itu di E5 (K-120) dan, dijumlah atas kedua tipe, menambah porsi henti total pembangkit E3 (K-20). Kapasitas keluar (MW) hanya mengurangi unit tersedia E5, tidak jam tersedia E3.

**K-153 Biaya bersama lapis umum.** Biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58) serta penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) dihitung **sekali** di lapis umum, lalu dibagi:
- E3 memikul porsi E3: LANGSUNG menjadi upah langsung (K-33), TIDAK_LANGSUNG pool 1, STAF_PABRIK pool 2, penyusutan PABRIK pool 3 (K-29);
- E5 memikul porsi E5: LANGSUNG menjadi upah langsung tipe (K-133), TIDAK_LANGSUNG pool 1, STAF_PABRIK pool 2, penyusutan PABRIK pool 3 (K-129).

Kedua porsi diisi terpisah; jumlahnya diperiksa (cek memo) tetapi tidak dipaksa 1. Bila jumlahnya bukan 1, sebagian biaya bersama hilang dari (atau dihitung ganda di) beban pokok.
Input: L3.PRD77.PORSI_BERSAMA_E3 (mengisi L2.E3.PORSI_BERSAMA), L3.PRD77.PORSI_BERSAMA_E5 (mengisi L2.E5.PORSI_BERSAMA). Jangan mengisi kedua baris engine itu.

**K-154 Penjualan internal dan eliminasi.** Tidak ada penjualan antar-engine: E3 tidak menjual listrik ke E5 (pendapatan E3 nol, K-10), dan porsi internal kedua engine kosong. Pendapatan internal = 0, jadi tidak ada eliminasi di pendapatan, beban pokok, dasar PPN masukan, dan utang bahan. Biaya pembangkitan E3 dan biaya penagihan E5 dijumlah langsung di beban pokok lapis umum; pendapatan seluruhnya dari E5 (dan abu E3).

**K-155 Penjumlahan ekspor engine ke lapis umum.** Lapis umum memakai jumlah E3 + E5:

| Pos lapis umum | E3 | E5 |
|---|---|---|
| Pendapatan per kanal | nol (K-10) | pendapatan neto kanal (K-116) + pendapatan konstruksi × porsi kanal (K-141) |
| Dasar tagihan dan dasar PPN keluaran per kanal | nol | pendapatan neto kanal (K-116), tanpa konstruksi |
| Pendapatan produk sampingan (tunai, kena PPN penuh) | penjualan abu (K-15) | nol |
| Volume jual per kanal (dasar ongkos kirim) | kWh jual (K-10) | jumlah satuan terjual kedua tipe (K-121) |
| Beban pokok | K-37 | K-137 |
| Pembelian bahan | K-26 | K-126 |
| Persediaan | bahan (K-27) + abu (K-23b) | perlengkapan (K-127) |
| Aset operasi lain | hak ambil-atau-bayar bahan (nol, K-17) | aset kontrak (K-117) + aset keuangan (K-142) |
| Liabilitas operasi lain | provisi pembongkaran (K-17c) + utang ambil-atau-bayar (K-17a) | utang kontraktor (K-141) |
| Pendapatan (beban) lain-lain | nol | bunga efektif (K-142) |
| Overhead tunai | pool 4–10 + bertarif + energi proses | pool 4–10 + bertarif + energi langsung |
| Beban penjualan khusus engine | beban olah dan jual abu (K-15) | nol |
| Beban keuangan engine | akresi provisi (K-17c) | nol |
| Bunga dikapitalisasi | nol | K-144 |
| Aset tetap engine dan pengeluarannya | komponen utama (K-17b) | hak dan penambahannya (K-143) |
| Deplesi dan amortisasi engine | deplesi komponen termasuk penghapusan (K-17b) | amortisasi hak (K-145) |
| Dasar PPN masukan engine (tanpa utang lain-lain) | komponen utama (K-17b) + pembayaran hak ambil-atau-bayar bahan (nol, K-17) | beban konstruksi (K-141) |
| Upah harian dan borongan, biaya shift | nol | nol |
| Pendapatan internal | nol | nol |

**K-156 Pemeriksaan antar-engine (memo).** Energi diminta tidak melebihi kapasitas energi E5; E3 tanpa pendapatan; jumlah porsi biaya bersama = 1; biaya bersama diserap kedua engine = biaya bersama lapis umum. Cek ini tidak mengubah angka laporan.

---

## F. Beban penjualan

**K-40† Pengiriman.** Volume jual kanal (K-155: kWh jual E3 + satuan terjual E5) × ongkos kirim per unit kanal. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain. Ongkos kirim tidak diisi di paket ini (nol).
Input: L1.8.KIRIM_UNIT.

**K-41† Komisi.** Pendapatan kanal (K-155, termasuk pendapatan konstruksi) × persen komisi kanal. Dibayar tunai, tanpa PPN masukan dan tanpa utang. Persen komisi tidak diisi (nol).
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain. Tidak diisi (nol).
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain. Tidak diisi (nol).
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban penjualan khusus engine (beban olah dan jual abu E3, K-15). Beban penjualan khusus engine kena PPN masukan dan masuk utang lain-lain.

---

## G. Beban umum dan administrasi

**K-45 Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas. Alokasi ini dibayar tunai di bulan yang sama dan tidak kena PPN.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG, TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-77). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian, borongan, dan biaya shift.** Hanya untuk kelompok LANGSUNG. Jumlahnya = upah harian dan borongan E3 (jam orang tahap berbasis JAM × tarif jam harian + kWh keluar tahap berbasis BORONG × (tarif borongan tahap + selisih tarif borongan per produk)) × indeks upah × (1 + skenario upah) + biaya shift tambahan E3 (K-22a) + upah harian dan borongan E5 (jam orang tipe berbasis JAM × tarif jam harian + satuan terjual tipe berbasis BORONG × tarif borongan tipe) × indeks upah × (1 + skenario upah). Di paket ini tahap pembangkit dan kedua tipe E5 berbasis BULANAN, tarif borongan kosong, dan tidak ada shift tambahan, jadi seluruhnya nol; pekerja langsung dibayar lewat gaji bulanan kelompok LANGSUNG.
Input: L2.E3.BASIS_UPAH, L2.E5.BASIS_UPAH, L1.9.TARIF_JAM_HARIAN, L2.E3.TARIF_BORONG, L2.E3.TARIF_BORONG_PRODUK, L2.E5.TARIF_BORONG (tarif borongan kosong).

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56 Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan bulan itu) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke engine) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan/biaya shift + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG: porsi E3 ke upah langsung pembangkit (K-33), porsi E5 ke upah langsung tipe (K-133);
- TIDAK_LANGSUNG: porsi E3 ke pool 1 E3, porsi E5 ke pool 1 E5;
- STAF_PABRIK: porsi E3 ke pool 2 E3, porsi E5 ke pool 2 E5;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu. Komponen utama pembangkit (K-17b) dan hak perjanjian (K-143) bukan bagian register.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK dibagi dua engine (K-153): porsi E3 ke pool penyusutan pembangkit, porsi E5 ke pool penyusutan bersama (lalu ke beban pokok atau beban kapasitas menganggur);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63 Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi, kas dibatasi

**K-64 Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa.
- Liabilitas sewa awal = nilai kini dari pembayaran bulan mulai sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka. Aset hak guna awal sama besar.
- Pada bulan mulai: aset hak guna dan liabilitas bertambah sebesar nilai itu, pembayaran pertama langsung mengurangi liabilitas, dan bunga bulan itu nol.
- Bulan berikutnya: bunga = saldo liabilitas akhir bulan lalu × tarif ÷ 12; liabilitas akhir = awal + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai kini yang dihitung dari pembayaran **bulan itu** ÷ masa sewa, mulai bulan mulai sewa selama masa sewa (pembayaran di paket ini tetap, jadi sama dengan nilai awal ÷ masa), dengan tujuan yang sama seperti K-62 (di paket ini PABRIK, jadi dibagi dua engine lewat K-153).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini. Bunga sewa tidak ikut batas bunga dikapitalisasi (K-144).
Input: L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran sejak Januari yang masa manfaatnya masih berjalan. Saldo pembuka diamortisasi tersendiri: cicilan = saldo pembuka ÷ masa manfaat (sisa masa saldo pembuka kosong, jadi dipakai masa manfaat), mulai Januari, paling banyak sebesar sisa saldo pembuka yang belum diamortisasi. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL (kosong).

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai kedua engine (K-38, K-138)) bulan itu × hari akrual ÷ hari kalender. Akrual tanpa PPN. Beban olah dan jual abu, beban konstruksi, komponen utama, kekurangan ambil-atau-bayar, dan pembelian bahan tidak masuk akrual. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian. Provisi ini terpisah dari provisi pembongkaran engine (K-17c).
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68† Kas dibatasi dan derivatif.** Kas dibatasi lain (rekening cadangan pembayaran utang) diisi sebagai saldo akhir bulan. Saldonya disajikan di jumlah aset (K-102), terpisah dari kas. Kenaikan saldo bulan itu dibandingkan bulan lalu adalah **pengeluaran arus kas investasi** (penurunan = penerimaan) (K-103). Derivatif tidak dipakai.
Input: L1.12.KAS_DIBATASI_LAIN, L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG (tiga terakhir kosong).

---

## K. Pendanaan

**K-70† Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai penuh bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan. Sebagian bunga dikapitalisasi ke hak perjanjian (K-144) dan tidak menjadi beban keuangan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71 Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas). Bila kas itu di bawah kas minimum, revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu). Penarikan dan pelunasan revolver masuk arus kas pendanaan.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** PPN keluaran = (dasar PPN kanal × porsi kena PPN kanal + penjualan abu (K-15)) × tarif PPN. Dasar PPN kanal = pendapatan neto kanal E5 (K-116: kapasitas dan energi sesudah denda dan sengketa) × (1 − porsi internal, kosong). Pendapatan konstruksi, bunga efektif, penerimaan bagian dijamin, dan hasil pelepasan aset **tidak** masuk dasar.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan kedua engine (K-26, K-126) − pendapatan internal (nol) + dasar pembelian non-bahan + belanja modal register (K-61) + dasar PPN masukan engine (komponen utama E3, K-17b; pembayaran hak ambil-atau-bayar bahan E3, nol, K-17; beban konstruksi E5, K-141). Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai kedua engine (K-38, K-138) + pengiriman + promosi + listing + beban penjualan khusus engine (beban olah dan jual abu). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, kekurangan ambil-atau-bayar, provisi dan akresi pembongkaran, deplesi, amortisasi hak, bunga, biaya dibayar di muka, sewa PSAK 116, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun. Engine tidak menambah koreksi fiskal.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi (di paket ini saldonya negatif, jadi mengurangi jumlah aset).
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di PRD-77; beban, setoran, dan saldo PPh final nol.

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = dasar tagihan kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Dasar tagihan = pendapatan neto kanal E5 (K-116), tanpa pendapatan konstruksi dan tanpa penerimaan bagian dijamin. Penjualan abu tidak menimbulkan piutang. Aset kontrak E5 (K-117) **tidak** mengurangi piutang. Cadangan kerugian kanal = saldo piutang × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = (pembelian bahan E3 + pembelian bahan E5 − pendapatan internal (nol)) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal register, komponen utama, dan beban konstruksi (punya utang kontraktor sendiri, K-141) tidak menimbulkan utang lain-lain.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Di PRD-77 keduanya kosong.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = bahan bakar dan bahan kimia E3 (K-27) + abu (K-23b) + perlengkapan baca meter E5 (K-127). Tidak ada barang dalam proses, barang jadi, dan cadangan penurunan nilai.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak E5, K-117; aset keuangan perjanjian, K-142; hak ambil-atau-bayar bahan E3, nol, K-17) + piutang talangan (nol) + uang muka pemasok (nol) + biaya dibayar di muka + PPh final dibayar di muka (nol). PPN lebih bayar dan PPh badan lebih bayar **tidak** masuk pos ini; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96). Kas dibatasi tidak termasuk (K-68).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (kosong).

**K-96† Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi umum (K-67) + liabilitas operasi lain engine: provisi pembongkaran (K-17c), utang ambil-atau-bayar bahan bakar (K-17a), dan utang kontraktor (K-141).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih = pendapatan neto kanal E5 (K-116) + pendapatan konstruksi (K-141) + penjualan abu (K-15) − pendapatan internal (nol)
- − Beban pokok penjualan = beban pokok E3 (K-37) + beban pokok E5 (K-137) − pendapatan internal (nol)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset + input lain-lain − beban provisi umum + bunga efektif aset keuangan perjanjian (K-142)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa + akresi provisi pembongkaran (K-17c) − bunga dikapitalisasi (K-144) − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + deplesi komponen utama E3 termasuk penghapusan komponen lama (K-17b) + amortisasi hak perjanjian E5 (K-145), yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian di beban kapasitas menganggur. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + aset tetap yang dikelola engine (komponen utama E3, K-17b; hak perjanjian E5, K-143) + saldo pajak tangguhan neto (**bertanda**, K-85) + kas dibatasi lain (K-68) + investasi dan derivatif (nol).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, aset kontrak, aset keuangan perjanjian, biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk provisi pembongkaran, utang ambil-atau-bayar, utang kontraktor)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman (termasuk yang dikapitalisasi), bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal, komponen utama, dan konstruksi), pembayaran kontraktor, pembayaran pembongkaran, dan penerimaan bagian dijamin berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal register (tanpa PPN) − penambahan komponen utama E3 (K-17b) − penambahan hak perjanjian E5 (K-143, termasuk bagian nonkas) − kenaikan kas dibatasi lain (K-68).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104† Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81 (tanpa pembelian bahan, belanja modal, dan dasar PPN masukan engine).
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.
- Beban dan saldo PPh final = nol (K-86).

---

## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos dihitung per bulan menurut kebijakan yang dirujuk. Label registry E3 memakai kata pabrik ("unit" = kWh, "bahan" = bahan bakar dan bahan kimia, "produk ikutan" = abu); label registry E5 memakai kata konsesi ("piutang konsesi" = aset keuangan perjanjian, "hak konsesi" = hak perjanjian, "unit-waktu" = MW-jam atau kWh). Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.PRD77.HENTI_TOTAL_PCT | Porsi henti total pembangkit (K-20) = hari henti overhaul kedua tipe E5 ÷ hari kalender + henti paksa; **tidak** memperhitungkan kapasitas keluar karena derating (MW). |
| L2.E3.JAM_TERSEDIA | Jam mesin tersedia shift dasar (K-20), sesudah henti total; **tidak** termasuk shift tambahan (nol). |
| L2.E3.INPUT_UNIT | kWh bruto masuk pembangkit (K-21) = kWh neto ÷ (1 − pemakaian sendiri); **tidak** dikurangi abu dan susut. |
| L2.E3.FAKTOR_SERAP | Faktor serap overhead tetap E3 (K-31) = min(1; jam mesin ÷ jam tersedia ÷ kapasitas normal); **tidak** terkait faktor serap E5. |
| L2.E3.PAKAI_M | Pemakaian rencana per bahan (K-24) = kWh bruto × pemakaian per kWh × (1 + susut opname); **termasuk** susut opname; **tidak** termasuk stok. |
| L2.E3.BELI_UNIT | Pembelian per bahan dalam satuan (K-26); **tidak** termasuk kekurangan ambil-atau-bayar (yang tidak dibeli). |
| L2.E3.HARGA_RATA | Harga rata-rata tertimbang bulanan per bahan (K-27), dari saldo awal dan pembelian bulan itu; **tidak** sama dengan harga kontrak bulan itu bila ada stok lama. |
| L2.E3.SALDO_BAHAN | Saldo persediaan per bahan akhir bulan dalam rupiah (K-27); **tidak** termasuk abu. |
| L2.E3.ENERGI | Biaya air baku pendingin (K-28), dibebankan langsung; **tidak** termasuk pool air dan utilitas. |
| L2.E3.UPAH_PRODUK | Upah langsung pembangkit (K-33) = biaya SDM LANGSUNG seluruhnya × porsi E3; **tidak** termasuk bagian E5, dan tidak memuat biaya shift (nol). |
| L2.E3.OVH_PRODUK | Overhead produk (K-32): alokasi sepuluh pool (variabel + tetap terserap) + bagian bertarif; **tidak** termasuk beban kapasitas menganggur, energi proses, dan upah langsung. |
| L2.E3.IDLE | Beban kapasitas menganggur E3 (K-31); **tidak** termasuk bagian E5. |
| L2.E3.KREDIT_IKUTAN | Kredit abu = ton abu terbentuk × NRV (K-23a); **tidak** sama dengan penjualan abu bulan itu. |
| L2.E3.BIAYA_PROD | Biaya produksi listrik (K-34) = bahan + upah + energi + overhead − kredit abu; **tidak** termasuk beban kapasitas menganggur, deplesi komponen, provisi pembongkaran, dan kekurangan ambil-atau-bayar. |
| L2.E3.HPP_IKUTAN | Beban pokok abu terjual (K-23b) = ton terjual × nilai rata-rata; **tidak** termasuk beban olah dan jual abu (beban penjualan). |
| L3.PRD77.TOP_BAHAN_BAKAR | Kekurangan ambil-atau-bayar bahan bakar bulan itu (K-17a) dalam rupiah; **tidak** termasuk utangnya dan tidak masuk persediaan. |
| L3.PRD77.DEPLESI_KOMPONEN | Deplesi komponen utama bulan itu (K-17b) = saldo akhir bulan lalu ÷ sisa umur bulan itu (36, 35, 34; termasuk bulan berjalan) + penghapusan komponen lama; **termasuk** penghapusan; **tidak** termasuk penyusutan register aset. |
| L3.PRD77.PROVISI_BONGKAR_BULAN | Penambahan provisi pembongkaran ke beban pokok (K-17c); **tidak** termasuk akresi (beban keuangan). |
| L2.E3.SALDO_PROVISI_LAIN | Saldo provisi pembongkaran akhir (K-17c) = awal + penambahan + akresi − pembayaran; **tidak** termasuk provisi umum lapis umum. |
| L2.E5.KAP_BULAN | Kapasitas per tipe (K-120) dalam MW-jam (kapasitas) atau kWh (energi), sesudah overhaul dan derating; **tidak** sama dengan permintaan kapasitas. |
| L2.E5.TERJUAL | Satuan terjual per tipe × kanal (K-121); **tidak** termasuk tambahan dari minimum ambil-atau-bayar. |
| L2.E5.TAGIH | Satuan ditagih per tipe × kanal (K-122) = max(terjual; minimum); **termasuk** kekurangan minimum energi; **tidak** dibatasi kapasitas. |
| L3.PRD77.TARIF_ENERGI_EFEKTIF | Tarif energi per kWh (K-111) = tarif dasar × indeks energi; **tidak** dikurangi sengketa dan tidak dikalikan skenario harga. |
| L2.E5.PDPT_NETO | Pendapatan neto per tipe × kanal (K-116) = kotor − denda − sengketa; **tidak** termasuk pendapatan konstruksi, bunga efektif, dan penerimaan bagian dijamin. |
| L2.E5.ASET_KONTRAK | Aset kontrak belum bernota (K-117); **tidak** mengurangi piutang dan tanpa PPN. |
| L2.E5.OKUPANSI_TOTAL | Okupansi total E5 (K-121) = terjual kedua tipe ÷ kapasitas kedua tipe, MW-jam dan kWh dijumlah apa adanya; **tidak** sama dengan okupansi energi saja. |
| L2.E5.UPAH_T | Upah langsung per tipe (K-133) = SDM LANGSUNG × porsi E5 × porsi jam orang tipe; **tidak** termasuk bagian E3. |
| L2.E5.OVH_T | Overhead per tipe (K-132) = alokasi sepuluh pool + bagian bertarif; **tidak** termasuk beban kapasitas menganggur, energi langsung, dan upah. |
| L2.E5.HPP_T | Beban pokok per tipe (K-134) = perlengkapan + upah + energi langsung + overhead; **tidak** termasuk beban konstruksi, amortisasi hak, dan beban kapasitas menganggur. |
| L2.E5.IDLE | Beban kapasitas menganggur E5 (K-131); **tidak** termasuk bagian E3. |
| L2.E5.PDPT_KONSTRUKSI | Pendapatan konstruksi nonkas (K-141) = biaya konstruksi × (1 + margin); **tidak** masuk dasar tagihan dan dasar PPN. |
| L2.E5.UTANG_KONTRAKTOR | Utang kontraktor akhir (K-141), termasuk PPN, dari biaya konstruksi bulan itu, paling besar saldo awal + tagihan bulan itu termasuk PPN (tidak mengikat di masukan ini); **tidak** saldo bergulir dan tidak termasuk utang lain-lain. |
| L2.E5.BUNGA_KAPITAL | Bunga dikapitalisasi ke hak (K-144); **tidak** termasuk bunga sewa; dibatasi jumlah bunga pinjaman bulan itu. |
| L2.E5.AMORT_HAK | Amortisasi hak (K-145), gabungan garis lurus dan lalu lintas; **tidak** termasuk deplesi komponen E3. |
| L2.E5.SALDO_HAK | Saldo hak akhir (K-143) = awal + penambahan (konstruksi tidak dijamin + bunga dikapitalisasi) − amortisasi; **tidak** termasuk aset keuangan. |
| L2.E5.BUNGA_EFEKTIF | Pendapatan bunga efektif aset keuangan (K-142) dari saldo akhir bulan lalu; disajikan di pendapatan (beban) lain-lain; **tidak** termasuk pendapatan bunga lapis umum. |
| L3.PRD77.PENERIMAAN_KAPASITAS_DIJAMIN | Penerimaan bagian dijamin (K-142) = porsi dijamin × tarif dasar × indeks tarif × MW-jam ditagih; **tidak** dikurangi denda ketersediaan. |
| L2.E5.SALDO_PIUT_KONS | Saldo aset keuangan perjanjian akhir (K-142) = awal + penambahan dari konstruksi + bunga efektif − penerimaan dijamin; **tidak** dikurangi kerugian kredit ekspektasian (memo). |
| L2.IF.HPP | Beban pokok total kedua engine (K-37 + K-137) sebelum eliminasi (nol); **termasuk** beban konstruksi, amortisasi hak, deplesi komponen, provisi pembongkaran, dan ambil-atau-bayar; **tidak** termasuk akresi provisi. |

### O.2 Isi akun TB

Saldo TB akun laba rugi = jumlah arus Januari sampai bulan itu (tidak ada saldo pembuka laba rugi). Tanda mengikuti `KONTRAK.md`: debit positif, kredit negatif; pendapatan bersaldo kredit, kecuali akun potongan dan klaim (debit). Tidak ada eliminasi internal (K-154).
- Biaya SDM, penyusutan, pool overhead, dan energi kedua engine dicatat di akunnya menurut sifat.
- **E3:** bagian yang dibebankan ke listrik dikeluarkan lagi dari beban lewat akun pengurang `BIAYA_DISERAP` (saldo kredit), lalu masuk beban pokok listrik di akun `HPP`. Jadi biaya konversi **tidak** lagi tercatat dua kali.
- **E5:** upah, energi, dan overhead per tipe **tidak** dipindah; hanya pemakaian perlengkapan yang masuk `HPP`. Beban pokok per tipe E5 tidak punya akun sendiri.
- Hubungan kontrol: jumlah semua akun neraca nol. Jumlah semua akun laba rugi = minus laba bersih kumulatif sejak Januari (K-100; penghasilan komprehensif lain tidak ikut) + saldo akun `IDLE`. `IDLE` adalah satu-satunya akun reklasifikasi tanpa lawan di paket ini: isinya overhead tetap yang sudah tercatat menurut sifat dan tidak ikut `BIAYA_DISERAP`.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| PENJUALAN | E5 (+ E3, nol) | pendapatan kotor kedua tipe E5 (K-113), termasuk kompensasi minimum energi; **tidak** termasuk pendapatan konstruksi |
| POTONGAN | E5 | denda ketersediaan (K-114) |
| KLAIM | E5 | tagihan disengketakan (K-115) |
| K17_PDPT_KONSTRUKSI | E5 | pendapatan konstruksi (K-141) |
| PDPT_SAMPINGAN | E3 | penjualan abu (K-15) |
| HPP | E3 + E5 | beban pokok listrik (K-35) + pemakaian perlengkapan baca meter E5, kedua tipe (K-127); **tidak** termasuk upah, energi, dan overhead E5 |
| BIAYA_DISERAP | E3 | pengurang beban, **saldo kredit (ditulis negatif)** = −(upah langsung E3 (K-33) + energi proses E3 (K-28) + overhead per produk E3 (K-32)), yaitu biaya konversi K-34. **Tidak** termasuk bahan, beban kapasitas menganggur, deplesi komponen, provisi, ambil-atau-bayar, dan biaya E5; **tidak** dikurangi kredit abu |
| HPP_IKUTAN | E3 | beban pokok abu terjual (K-23b) |
| IDLE | E3 + E5 | beban kapasitas menganggur kedua engine (K-31, K-131); mencatat ulang biaya yang sudah ada menurut sifat, tanpa akun lawan |
| K3_ROYALTI | E3 | kekurangan ambil-atau-bayar bahan bakar (K-17a) |
| K3_DEPLESI | E3 | deplesi komponen utama termasuk penghapusan (K-17b) |
| K3_BEBAN_PROVISI | E3 | penambahan provisi pembongkaran (K-17c) |
| K3_AKRESI | E3 | akresi provisi pembongkaran (K-17c) |
| K17_BEBAN_KONSTRUKSI | E5 | beban konstruksi (K-141) |
| K17_BEBAN_AMORT_HAK | E5 | amortisasi hak (K-145) |
| K17_PDPT_BUNGA_EFEKTIF | E5 | bunga efektif aset keuangan (K-142); walaupun namanya "pendapatan keuangan", di laporan bunga ini masuk pendapatan (beban) lain-lain |
| ENERGI | E3 + E5 | energi proses E3 (K-28) + energi langsung E5 (K-128), menurut sifat |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | E3 | pool 4, 5, 6 E3: bagian dasar + bagian bertarif |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | E3 | pool 7 (pemeliharaan bangunan), 8 (keamanan dan rumah tangga), 9 (pemantauan emisi), 10 (asuransi) E3 |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT | E5 | pool 4, 5, 6 E5: bagian dasar + bagian bertarif |
| K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | E5 | pool 7 sampai 10 E5 |
| JUAL_KHUSUS | E3 (+ E5, nol) | beban olah dan jual abu (K-15) |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine (K-51 sampai K-55) |
| IMBALAN, AMORT_PREPAID, JASA_MANAJEMEN, CKPN_BEBAN | lapis umum | K-57, K-65, K-45 (alokasi biaya bersama), K-90 |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_IZIN, GA_ASURANSI, GA_TI, GA_BANK | lapis umum | pos beban umum tunai (K-45); pos lain kosong |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64); **tidak** termasuk deplesi komponen dan amortisasi hak |
| BUNGA_BANK | lapis umum | bunga semua pinjaman **bruto** (K-70, K-71), **sebelum** dikurangi bunga dikapitalisasi |
| KAPITALISASI_BUNGA | E5 | pengurang beban bunga, **saldo kredit (ditulis negatif)** = −bunga dikapitalisasi ke hak (K-144) |
| BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-64, K-100 |
| LABA_JUAL_ASET | lapis umum | laba (rugi) pelepasan (K-63); rugi bersaldo debit |
| LAIN_LAIN, PROVISI_BEBAN | lapis umum | input lain-lain (K-100; pendapatan bersaldo kredit), beban provisi umum (K-67) |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 |
| KIRIM, KOMISI, PROMOSI, LISTING, UPAH_HARIAN, VARIANS, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, K3_BEBAN_HAK_BAHAN (hak ambil-atau-bayar bahan, K-17), akun K3_, K5_, dan K17_ lain | — | nol pada masukan ini |

Akun neraca: saldo akhir pos yang bersangkutan (aset debit, liabilitas dan ekuitas kredit). Catatan khusus:
- `PERS_BAHAN` = bahan E3 + perlengkapan E5; `PERS_IKUTAN` = abu; `K3_ASET_ENGINE` = komponen utama; `K3_HAK_BAHAN` = hak ambil-atau-bayar bahan (nol); `K3_PROVISI_ENGINE` = provisi pembongkaran; `K3_UTANG_ROYALTI` = utang ambil-atau-bayar; `K5_ASET_KONTRAK` = aset kontrak; `K17_HAK_KONSESI` = hak; `K17_PIUT_KONSESI` = aset keuangan; `K17_UTANG_KONTRAKTOR` = utang kontraktor; `KAS_DIBATASI_LAIN` = kas dibatasi; `UTANG_USAHA` = utang usaha bahan; `UTANG_BANK` = pinjaman berjangka + revolver.
- `UTANG_PPN` = −(saldo PPN bertanda + PPN masukan kumulatif sejak Januari), dan `PPN_MASUK` = PPN masukan kumulatif (debit). `UTANG_PPH` = −(utang PPh bertanda + PPh 25 kumulatif), dan `PPH25` = PPh 25 kumulatif (debit). Jadi kedua akun utang pajak dicatat bruto, berlawanan dengan akun pembayaran di mukanya.
- `ASET_PAJAK_TANGGUHAN` = saldo bertanda (negatif di paket ini). `AKUM_OCI` = −akumulasi penghasilan komprehensif lain.

### O.3 Pos memo yang tidak memengaruhi laporan

Pos analisis berikut adalah memo, rasio, cek, atau penjumlah ulang. Pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.
- **E3:** kapasitas masuk per bulan, susut tak terpakai, utilisasi per tahap, jam orang tersedia dan efektif, kebutuhan operator, harga neto dan margin per kWh dan margin persen (pembagi nol karena E3 tanpa pendapatan), bagian variabel beban pokok, cek massa, cek susut, cek pemakaian, kebutuhan pita (kuantitas saja, tanpa rupiah).
- **E5:** okupansi per tipe, satuan ditolak dan porsi ditolak, tarif neto, pendapatan per satuan tersedia, margin per tipe, biaya per satuan tersedia dan terjual, kebutuhan operator dan jam orang tersedia, bagian variabel beban pokok, penambahan aset keuangan (sebagai langkah K-142), penambahan hak (sebagai langkah K-143), lalu lintas periode (sebagai langkah K-145), dan semua cek engine.
- **Lapis khusus:** indeks tarif dan indeks energi (sebagai langkah K-111), kWh jual, pendapatan usaha energi dan kapasitas (pendapatan neto kanal tanpa konstruksi), laba kotor per kWh dan biaya per kWh (memakai beban pokok kedua engine **termasuk** beban konstruksi, padahal pendapatan usahanya tanpa konstruksi), tarif rata-rata, pendapatan energi, kapasitas, dan bunga efektif per kWh, faktor kapasitas, bahan bakar dan susut per kWh, penyusutan, pemeliharaan, dan penghapusan per kWh, ketersediaan unit, penyesuaian tarif karena indeks, denda ketersediaan, kompensasi ambil-atau-bayar pembeli, kerugian kredit ekspektasian (K-147), dan penjumlah ulang FSLI (persediaan bahan bakar, aset kontrak, piutang, kas cadangan, aset dalam penyelesaian, bunga dikapitalisasi, aset keuangan, hak, provisi dan akresi pembongkaran, aset pembangkit, penyusutan).

Pembanding aktual dan cek yang merujuknya kosong pada bulan BP dan tidak dinilai: kWh menurut meter titik serah, pemakaian bahan bakar menurut kartu stok, stok menurut opname, pendapatan menurut buku besar, aset keuangan menurut buku besar, bunga kredit proyek menurut rekening koran, rekening cadangan menurut rekening koran, cadangan kerugian menurut buku besar.
Input (kosong pada bulan BP): L3.PRD77.KWH_METER, L3.PRD77.PAKAI_BAHAN_KARTU, L3.PRD77.STOK_OPNAME, L3.PRD77.PDPT_LISTRIK_GL, L3.PRD77.PIUT_KONSESI_GL, L3.PRD77.BUNGA_KREDIT_PROYEK, L3.PRD77.REKENING_CADANGAN, L3.PRD77.CKPN_PEMBELI. Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**P-a Dimensi, anggota, dan atribut yang dipakai `masukan/anggota.csv`.**
- Lapis umum, kanal `c`: `pembeli tunggal tenaga listrik` (satu-satunya; dipakai bersama kedua engine, K-150).
- E3, produk `p`: `listrik neto terkirim`. Tahap `s`: `unit pembangkit`, beratribut basis upah `BULANAN`. Kanal `c`: `pembeli tunggal tenaga listrik`.
- E3, bahan `m`: `bahan bakar utama` (MMBtu), `bahan kimia dan penolong` (kg). Energi `j`: `air baku pendingin` (m³). Produk ikutan `b`: `abu sisa pembakaran` (ton).
- E3, pool `g`, sepuluh dan **berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pembangkit`, `penyusutan pembangkit`, `listrik pembangkit`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `keamanan dan rumah tangga`, `pemantauan emisi dan laboratorium`, `asuransi pembangkit`. Urutan menentukan isi pool; porsi variabel diisi per nama.
- E5, tipe `t`: `kapasitas kontrak tersedia` (MW-jam) dan `energi neto terkirim` (kWh), keduanya beratribut basis upah `BULANAN`. Kanal `c`: `pembeli tunggal tenaga listrik`.
- E5, bahan `m`: `perlengkapan baca meter dan dokumen tagihan`. Energi `j`: `listrik kantor penagihan` (kWh).
- E5, perjanjian `o`: `perjanjian jual beli tenaga listrik`, beratribut model `CAMPURAN` (juga diisi lewat L3.PRD77.MODE_AKUNTANSI).
- E5, pool `g`, sepuluh dan **berurutan** seperti tabel K-129: `SDM tidak langsung`, `staf penagihan`, `penyusutan bersama`, `listrik kantor`, `air dan utilitas`, `pemeliharaan perangkat`, `pemeliharaan ruang`, `kebersihan dan keamanan`, `mutu layanan`, `asuransi operasi`.
- E5, layanan `q` dan judul konten `w` tidak diberi anggota (tidak ada sel).
- Lapis umum: kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`; tujuan `u`: `PABRIK`, `JUAL`, `UMUM`; departemen `d`: `keuangan dan umum`; aset `a` beratribut tujuan (`fasilitas pendukung dan jaringan interkoneksi`, `peralatan bengkel dan laboratorium`, `sistem pemantauan emisi baru` PABRIK; `kendaraan operasional` JUAL; `peralatan kantor` UMUM); sewa `l`: `alat angkat sewa` (PABRIK); fasilitas `f`: `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Baris daftar anggota (tidak diisi angka): L2.E3.PRODUK, L2.E3.STASIUN, L2.E3.KANAL, L2.E3.BAHAN, L2.E3.JENIS_ENERGI, L2.E3.POOL, L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL, L2.E5.KONSESI, L3.PRD77.UNIT_TIPE, L3.PRD77.KANAL_E5, L3.PRD77.KANAL_E3, L3.PRD77.KONSESI, L3.PRD77.PRODUK, L3.PRD77.STASIUN, L3.PRD77.BAHAN.

**P-b Pembagi yang bisa nol pada masukan ini dan perlakuannya.**
- E3: rendemen neto, jam tersedia, faktor kapasitas normal, dan volume produksi tidak nol (pembagi rendemen dan kapasitas normal tidak dijaga; jam tersedia dijaga, utilisasi nol bila nol). Stok bahan dan abu awal + pembelian/terbentuk tidak nol (dijaga, harga rata-rata nol bila nol). Sisa umur komponen dan sisa bulan umur pembangkit tidak nol (dijaga, nol bila nol). Semua basis pool E3 tidak nol.
- E3 pos memo margin per kWh: pendapatan nol, pembagi tanpa penjaga di pos memo (galat memo, tidak memengaruhi laporan).
- E5: kapasitas dan permintaan per tipe tidak nol (dijaga). Satuan ditagih energi tidak nol. Jumlah jam orang, jam alat, satuan terjual, dan luas kedua tipe tidak nol. Faktor kapasitas normal perjanjian tidak nol (tidak dijaga). Sisa bulan perjanjian dan sisa lalu lintas proyeksi terisi (bila kosong, bagian amortisasi itu nol; nilai nol yang diisi tidak dijaga).
- Lapis umum: masa manfaat biaya dibayar di muka 12 bulan; masa sewa 24 bulan dan diskonto tidak nol; hari kalender tidak nol.
- Lapis khusus memo per kWh: kWh jual tidak nol (dijaga).
