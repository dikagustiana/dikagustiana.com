# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-75 (pemegang tiga konsesi jasa: jalan tol, jalur rel, dan bandara)

Paket: lapis 1 umum, engine E5 (penjualan kapasitas per satuan waktu, ditambah blok perjanjian konsesi), lapis khusus OPS-75 (tarif lama dan tarif usulan, potongan langganan, transaksi tak terbayar, sewa komersial dengan minimum kontrak dan bagi hasil omzet, serta seluruh isian konsesi). Satu engine, tanpa eliminasi antar-engine.
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N adalah kebijakan lapis umum; yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, jadi jangan menyalin hitungan paket lain untuk nomor itu tanpa membaca ulang. Bagian B sampai E khusus engine E5 dan lapis khusus OPS-75; perjanjian konsesi ada di E.2 (K-35a sampai K-35m). Urutan hitung yang aman: C (kapasitas dan volume), B (pendapatan dan penerimaan di muka), D (bahan dan energi), H (SDM; butuh jam orang dari C), I dan J (aset, sewa), E.1 (pool dan beban pokok operasi), E.2 (konsesi; bunga dikapitalisasi butuh saldo pinjaman akhir bulan lalu dari K), lalu F, G, dan K sampai N. Putaran K dan E.2 dihitung bulan demi bulan.

Istilah tetap di dokumen ini:
- **tipe** = sumber daya yang dijual: `kapasitas lajur jalan atau rel`, `kapasitas terminal dan landasan`, `ruang komersial`;
- **satuan waktu** = satu transaksi atau satu kereta-km untuk lajur, satu unit layanan aeronautika untuk terminal dan landasan, satu m²-hari untuk ruang komersial;
- **kanal** = `pengguna tunai`, `pengguna uang elektronik`, `maskapai dan operator kereta`, `penyewa komersial`, `pemberi konsesi`, `konstruksi`;
- **perjanjian** = `konsesi jalan tol`, `konsesi jalur rel`, `konsesi bandara`. Tipe dan perjanjian adalah dua pembagian yang **berbeda**: pendapatan dan beban operasi dihitung per tipe dan kanal, sedangkan hak, piutang, dan liabilitas konsesi dihitung per perjanjian. Penghubungnya hanya porsi lalu lintas (K-35e, K-35g);
- **pendapatan neto kanal** = tarif, sewa, dan bagi hasil omzet; **pendapatan bersih kanal** = pendapatan neto kanal + pendapatan konstruksi + kompensasi (K-16). Kedua istilah ini dipakai berbeda di seluruh dokumen;
- **transaksi tak terbayar** = transaksi tanpa bayar dan kartu gagal; di engine disebut klaim (K-12);
- **hak konsesi** = aset takberwujud; **piutang konsesi** = aset keuangan; **piutang kompensasi** = tagihan selisih tarif atau subsidi. Ketiganya saldo yang berbeda.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan layanan adalah omzet penyewa dalam rupiah; material pemeliharaan dan energi dalam satuannya masing-masing. Tidak ada pembulatan di langkah antara: lalu lintas, stok, dan jam boleh pecahan. Hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Semua tarif jual, biaya konstruksi, dan pekerjaan pemeliharaan besar adalah nilai **tanpa** PPN; harga bahan dan energi dibaca apa adanya.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, aset kontrak, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03† Nilai bulan berikut di bulan terakhir.** Target stok bahan (K-26) memakai pemakaian bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Pengecualian: batas upah BPJS yang kosong berarti tanpa batas (K-55), dan sisa masa saldo pembuka biaya dibayar di muka yang kosong berarti sama dengan masa manfaat (K-65). Dua kekosongan lain punya arti: tarif usulan yang kosong berarti tarif lama tetap berlaku (K-10), dan sisa lalu lintas proyeksi yang kosong berarti hak perjanjian itu belum diamortisasi (K-35e). Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral). Isian berperiode menimpa isian `*` untuk bulan itu saja.

**K-05† Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (di masukan: 6, 5, 5). Di engine ini hari kerja hanya dipakai pembanding kebutuhan staf (K-23a); kapasitas memakai hari jual (K-20) dan semua saldo berbasis hari memakai hari kalender.
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians beban pokok dan semua pembanding aktual tidak menambah angka apa pun pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya (inflasi 0,4%, 0,3%, 0,5%; kenaikan upah 4% di Februari). Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi indeks upah 1 di Januari, dan 1,04 di Februari dan Maret. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead operasi tunai (pool 4 sampai 10) dan ketiga tarif pool (K-29, K-29a), dan energi langsung (K-28).
- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam harian (K-52).
- Tidak diindeks (nilai nominal bulan itu): tarif tol, rel, aeronautika, dan sewa (kenaikan masuk lewat tarif usulan, K-10), omzet penyewa dan persen bagi hasilnya, harga material pemeliharaan, seluruh isian konsesi (E.2), biaya bersama, sewa, angsuran, dan pos lain yang diisi per bulan.

Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong (di masukan ini kosong). Bila diisi, faktor (1 + persen skenario) dikalikan ke: lalu lintas dan ruang diminta (SKEN_VOL; minimum kontrak tidak ikut); tarif yang berlaku dan persen bagi hasil omzet (SKEN_HARGA); harga material pemeliharaan (SKEN_BAHAN); energi langsung dan pool listrik fasilitas, bagian dasar dan bagian bertarif (SKEN_ENERGI); dasar upah bulanan dan tarif jam harian (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD (kosong) dikonversi dengan kurs bulan itu. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada masukan ini seluruhnya kosong.
Input: L1.1.KURS, L2.E5.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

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

## F. Beban penjualan

**K-40† Pengiriman lapis umum.** Satuan waktu terjual per kanal (semua tipe) × ongkos kirim per unit. Di OPS-75 ongkosnya kosong, jadi pos ini **nol**.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Pendapatan bersih kanal (K-16) × persen komisi kanal itu. Di masukan hanya `pengguna uang elektronik` (0,2%), dan kanal itu tidak punya pendapatan konstruksi atau kompensasi, jadi dasarnya sama dengan pendapatan neto kanalnya: sesudah potongan langganan dan transaksi tak terbayar, tanpa PPN, dan tanpa dikurangi penerimaan di muka. Dibayar tunai bulan itu, tanpa PPN masukan, tanpa utang, dan tanpa akrual. Disajikan di beban penjualan. Berbeda dari biaya layanan pembayaran 1% (K-35l) yang ada di beban pokok.
Input: L1.8.KOMISI_PCT.

**K-42† Promosi.** Dasar promosi × indeks inflasi (dasar 300, 200, dan 250 juta). Masuk dasar PPN masukan (K-81) dan utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Kosong (nol) di masukan ini.
Input: L1.8.LISTING (kosong).

**K-44† Isi beban penjualan.** Pengiriman lapis umum (nol) + komisi + promosi + listing (nol) + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (di masukan hanya kendaraan operasional, Januari dan Februari) + beban kerugian piutang (K-90; boleh negatif) + beban penjualan khusus engine (K-13, nol).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-operasi, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini satu departemen (`keuangan dan umum`) dan sembilan pos diisi: listrik dan air 45 juta, telepon dan internet 40 juta, ATK 25 juta, perjalanan 60 juta, jasa profesional 350 juta, perizinan 50 juta, asuransi non-operasi 30 juta, TI 220 juta, administrasi bank 15 juta (jumlah dasar 835 juta). Semuanya masuk dasar PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM (peralatan kantor).
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (600 juta × 25% = 150 juta per bulan). Tidak diindeks, dibayar tunai di bulan yang sama, tidak kena PPN, dan tidak masuk akrual maupun utang.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (petugas gerbang, jalur, dan terminal), TIDAK_LANGSUNG, STAF_PABRIK (staf operasi konsesi), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus; jumlah khusus kosong di OPS-75, jadi 90, 60, 25, 8, dan 30 orang tetap sepanjang horizon. Pekerja harian tidak dihitung per orang; biayanya mengikuti K-52. Jumlah orang **tidak** mengikuti kebutuhan staf (K-23a).
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (LANGSUNG 10%, TIDAK_LANGSUNG 5%, kelompok lain kosong).
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian.** Hanya untuk kelompok LANGSUNG, **di atas** gaji bulanannya. Upah harian = jam orang tipe yang berbasis upah JAM (K-23a; di masukan hanya `kapasitas terminal dan landasan`) × tarif jam harian (30.000) × indeks upah × (1 + skenario upah). Lajur jalan atau rel dan ruang komersial berbasis BULANAN, jadi jam orangnya tidak menimbulkan upah harian. Tidak ada tipe berbasis BORONG dan tidak ada tarif borongan layanan. Engine ini tidak punya biaya shift tambahan (K-22a), jadi angka ini sudah angka akhir yang masuk ke biaya SDM. Contoh Januari: 230.000 × 0,02 × 30.000 = 138.000.000; Februari: 160.000 × 0,02 × 30.000 × 1,04 = 99.840.000.
Input: L2.E5.BASIS_UPAH (juga atribut di `anggota.csv`), L1.9.TARIF_JAM_HARIAN, L2.E5.TARIF_BORONG, L2.E5.TARIF_BORONG_Q (keduanya kosong).

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok (dasar upah tanpa lembur). Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54† Bonus.** Sama dengan THR, memakai faktor bonus (2 untuk UMUM, 1 untuk kelompok lain) dan bulan bonus (di masukan: 12). Bulan bonus berada di luar horizon, jadi bonus hanya diakru dan utangnya bertambah setiap bulan tanpa pembayaran.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (JHT, JKK, JKM). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur dan upah harian. Di masukan ini batas Kesehatan (12 juta) mengikat untuk STAF_PABRIK dan UMUM, dan batas JP (10 juta) mengikat untuk STAF_PABRIK, JUAL, dan UMUM.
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

**K-60† Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil **apa adanya** dari register aset (saldo per 31 Des 2026), sama dengan saldo pembuka neraca untuk aset itu. Untuk `gedung kantor dan gerbang` dan `peralatan tol dan sistem`, akumulasi pembukanya lebih kecil daripada penyusutan bulanan × jumlah bulan sejak perolehan; jangan dihitung ulang. Hak konsesi **bukan** aset register; ia dihitung di K-35d dan K-35e.
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini `peralatan gerbang baru` (tujuan PABRIK, umur 96 bulan, tanpa nilai sisa) dibelanjakan Januari (4 miliar) dan Februari (3 miliar) dan siap pakai Maret: 7 miliar tetap di AdP sampai akhir Februari.
Biaya konstruksi konsesi **tidak** termasuk belanja modal ini (K-35a).
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis, dihitung dari bulan perolehan. Aset dalam penyelesaian tidak disusutkan. Nilai sisa yang kosong berarti nol. Penyusutan per tujuan:
- PABRIK (gedung kantor dan gerbang, peralatan tol dan sistem, peralatan gerbang baru mulai Maret) ke pool 3 (K-29), lalu ke beban pokok lewat overhead per tipe atau beban kapasitas menganggur;
- JUAL (kendaraan operasional) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan operasional dilepas Maret dengan hasil 3,5 miliar; nilai bukunya akhir Februari 3.031.250.000, jadi **laba** 468.750.000.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini kendaraan patroli sewa (tujuan **PABRIK**) mulai Februari, 180 juta per bulan untuk 24 bulan, diskonto 12% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai untuk seluruh 24 bulan.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka (pembayaran pertama tidak didiskonto). Aset hak guna awal sama besar (di masukan ini 3.862.047.803).
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa. Karena bertujuan PABRIK, penyusutannya masuk pool 3 (K-29).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak, dan berhenti saat saldo pembuka habis. Di masukan ini sisa masa kosong, jadi saldo pembuka 300 juta dibagi 12 bulan = 25 juta per bulan; pembayaran Januari 1,8 miliar bermasa 12 bulan menambah 150 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL (kosong).

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, 14 pos K-45 + **biaya operasi tunai engine**, K-38) bulan itu × hari akrual (6) ÷ hari kalender. Akrual tanpa PPN.
Tidak masuk dasar akrual: pembelian bahan, biaya konstruksi, amortisasi hak, bagi hasil, tambahan provisi, pekerjaan pemeliharaan besar, denda, komisi, promosi, listing, beban penjualan khusus engine, biaya bersama, dan semua biaya SDM. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67† Provisi umum.** Terpisah dari provisi pemeliharaan besar konsesi (K-35i). Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70† Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Seluruh bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi, kecuali bagian yang dikapitalisasi ke hak konsesi (K-35c): bagian itu mengurangi beban keuangan (K-100) dan keluar di arus kas investasi sebagai bagian penambahan hak (K-103); pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas, nol). Bila kas itu di bawah kas minimum (40 miliar), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon 150 miliar − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Kas akhir = kas sebelum revolver + penarikan − pelunasan. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu; saldo pembuka nol). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Pada masukan ini revolver tidak bergerak di Januari (kas 60,96 miliar, saldo revolver nol), lalu ditarik di Februari (sekitar 15,63 miliar) dan di Maret (sekitar 13,97 miliar), sehingga kas akhir kedua bulan itu tepat 40 miliar. Penarikan Februari baru berbunga di Maret; penarikan Maret belum berbunga.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Setoran modal dan dividen kosong di masukan ini.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN (keduanya kosong).

---

## L. Pajak

**K-80† PPN keluaran.** Dasar per kanal = (pendapatan **neto** kanal (K-16) − penerimaan di muka yang diperhitungkan bulan itu + penerimaan di muka yang diterima bulan itu (K-18)) × porsi kena PPN kanal itu. PPN keluaran = jumlah dasar keenam kanal × tarif PPN (11%). Porsi kena PPN 1 untuk pengguna tunai, uang elektronik, maskapai dan operator kereta, dan penyewa komersial; 0 untuk pemberi konsesi dan konstruksi. Pendapatan konstruksi, kompensasi, bunga efektif, pembayaran ketersediaan, uang jaminan, dan hasil pelepasan aset **tidak** masuk dasar. Contoh Januari: (40.361.310.000 − 500.000.000 + 2.700.000.000) × 11% = 4.681.744.100.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan dan dasar pembelian non-bahan.** PPN masukan = (pembelian bahan + dasar pembelian non-bahan + belanja modal (K-61) + dasar PPN masukan konsesi) × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (di sini 1).
- Pembelian bahan = nilai pembelian material pemeliharaan (K-26), yaitu nilai yang **dibeli**, bukan yang dipakai.
- Dasar pembelian non-bahan (pos laporan, juga dasar utang lain-lain K-92) = 14 pos beban umum tunai (K-45) + biaya operasi tunai engine (K-38, **termasuk** biaya layanan pembayaran) + pengiriman lapis umum (nol) + promosi (K-42) + listing (nol) + beban penjualan khusus engine (nol).
- Dasar PPN masukan konsesi = biaya konstruksi ketiga perjanjian (K-35a, **biaya**, bukan pendapatan konstruksi) + pekerjaan pemeliharaan besar yang dibayar (K-35i). Bagian ini **tidak** masuk pos "pembelian non-bahan" dan tidak menimbulkan utang lain-lain.

Tidak masuk dasar mana pun: gaji, upah harian, BPJS, komisi, bagi hasil, kewajiban dan pembayaran tetap kepada pemberi konsesi, denda, bunga (termasuk yang dikapitalisasi), margin konstruksi, biaya dibayar di muka, sewa PSAK 116, imbalan kerja, alokasi biaya bersama, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldo pembuka 3 miliar disetor di Januari, saldo akhir Januari 1.383.123.494 disetor di Februari, saldo akhir Februari **negatif** (−129.100.248, lebih bayar) sehingga setoran Maret nol dan lebih bayar itu mengurangi saldo Maret.
Saldo awal: L1.13.SALDO_PPN.

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (150 juta per bulan) − rugi fiskal awal tahun (kosong). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh (22%). Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari).
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL (kosong).

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (2,8 miliar per bulan) dan pelunasan PPh 29 (4 miliar di Maret) dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer (210, 230, 240 juta; saldo pembuka 200 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Jadi manfaat 10 juta di Januari, 20 juta di Februari, dan 10 juta di Maret. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Tidak ada penghasilan final di OPS-75 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = (pendapatan **neto** kanal bulan itu (K-16) − penerimaan di muka yang diperhitungkan bulan itu (K-18)) × (1 + porsi kena PPN × tarif PPN; di sini 1,11) × hari piutang (DSO) ÷ hari kalender. DSO 1 (tunai), 2 (uang elektronik), 30 (maskapai dan operator kereta; di Februari 30/28, di atas 1), 15 (penyewa komersial). Kanal pemberi konsesi dan konstruksi tidak pernah punya piutang usaha: piutangnya dihitung di K-35f dan K-35j. Aset kontrak (K-19a) dan biaya layanan pembayaran (K-35l) tidak dikurangkan. Saldo cadangan kerugian per kanal = saldo piutang (termasuk PPN) × persen cadangan (maskapai dan operator kereta 1%, penyewa komersial 2%, kanal lain kosong). Beban kerugian piutang bulan itu = jumlah saldo cadangan akhir bulan itu − jumlah saldo cadangan akhir bulan lalu (negatif = pemulihan, terjadi di Januari dan Februari); disajikan di beban penjualan (K-44) dan nonkas. Penghapusan piutang tidak dimodelkan. Transaksi tak terbayar (K-12) mengurangi pendapatan, bukan lewat cadangan ini.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per kanal.

**K-91† Utang usaha.** Saldo = nilai pembelian material pemeliharaan bulan itu (K-81) × (1 + tarif PPN × porsi PPN masukan; di sini 1,11) × hari utang bahan (30) ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain.** Saldo = dasar pembelian non-bahan (K-81; jadi termasuk pool 4 sampai 10, energi langsung, dan biaya layanan pembayaran) × (1 + tarif PPN × porsi PPN masukan; di sini 1,11) × hari utang lain (30) ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang. Utang kontraktor konstruksi dihitung terpisah (K-35b).
Input: L1.14.DPO_LAIN.

**K-93† Uang muka lapis umum.** Uang muka pelanggan dan uang muka pemasok lapis umum kosong (nol) di masukan ini. Uang muka pelanggan yang hidup adalah penerimaan di muka di engine (K-18).
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK (keduanya kosong).

**K-94† Persediaan di neraca.** Persediaan = saldo Rp material pemeliharaan jalan dan rel (K-27). Tidak ada barang dalam proses, barang jadi, persediaan energi, dan cadangan penurunan nilai.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak, K-19a, + **piutang konsesi**, K-35f, + **piutang kompensasi**, K-35j) + piutang talangan (nol) + uang muka pemasok (nol) + biaya dibayar di muka + PPh final dibayar di muka (nol). Saldo PPN lebih bayar dan PPh badan lebih bayar **tidak** masuk sini (tetap bertanda di K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha + utang lain-lain + uang muka pelanggan lapis umum (nol) + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo bertanda, K-84) + saldo PPN (saldo bertanda, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine: penerimaan di muka (K-18) + uang jaminan (K-19) + utang pungutan (nol) + **utang kontraktor** (K-35b) + **utang bagi hasil** (K-35g) + **liabilitas konsesi** (K-35h) + **provisi pemeliharaan besar** (K-35i).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16; **termasuk** pendapatan konstruksi dan kompensasi)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba (rugi) pelepasan aset tetap (K-63) + bunga efektif piutang konsesi (K-35f) − denda pelayanan (K-35k) + input lain-lain − beban provisi umum (K-67)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman (berjangka dan revolver) + bunga sewa + akresi liabilitas konsesi (K-35h) + akresi provisi pemeliharaan besar (K-35i) − bunga dikapitalisasi (K-35c) − pendapatan bunga (input) − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap di register (semua tujuan) + penyusutan aset hak guna + **amortisasi hak konsesi** (K-35e). Yang dipakai adalah **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang menjadi beban kapasitas menganggur. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap di register + aset dalam penyelesaian + aset hak guna + **saldo hak konsesi ketiga perjanjian** (K-35d) + saldo pajak tangguhan neto (bertanda, K-85).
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

  Karena itu bunga yang dibebankan, pajak, penerimaan di muka, uang jaminan, pembayaran biaya dibayar di muka, bagi hasil, pekerjaan pemeliharaan besar, pembayaran tetap kepada pemberi konsesi, dan semua perubahan piutang konsesi dan piutang kompensasi berada di operasi. Penambahan piutang konsesi dari konstruksi **mengurangi** arus kas operasi lewat kenaikan aset modal kerja.
- **Investasi** = hasil pelepasan aset tetap − belanja modal (tanpa PPN) − **penambahan hak konsesi** (K-35d) seluruhnya, yaitu bagian takberwujud pendapatan konstruksi termasuk marginnya, bunga dikapitalisasi, **dan** kewajiban tetap yang baru diakui walaupun nonkas (lawannya kenaikan liabilitas konsesi, ada di operasi).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen (setoran modal dan dividen nol). Di bulan mulai sewa bunga nol, jadi seluruh pembayaran adalah pokok.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81 (tanpa pembelian bahan, belanja modal, dan dasar PPN masukan konsesi).
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.
- OCI pengukuran kembali = − pengukuran kembali imbalan kerja; OCI lindung nilai nol.

---

## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang tidak punya isian (misalnya ruang komersial × pengguna tunai, atau hak konsesi jalur rel) bernilai nol.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E5.TARIF_BP | Tarif berlaku per tipe × kanal (K-10) × (1 + skenario harga, di sini 0): tarif usulan bila terisi, selain itu tarif lama; **sebelum** potongan; **tidak** termasuk PPN; nol pada sel tanpa tarif. |
| L2.E5.KAP_BULAN | Kapasitas per tipe sebulan dalam satuan waktu (K-20 langkah 4), **sudah** dikurangi lajur yang ditutup di Februari; tidak dibatasi permintaan. |
| L2.E5.TERJUAL | Satuan waktu terjual per tipe × kanal (K-21); **termasuk** transaksi tak terbayar; **tidak** memuat tambahan karena minimum kontrak. |
| L2.E5.TAGIH | Satuan waktu ditagih per tipe × kanal (K-22) = yang lebih besar antara terjual dan minimum kontrak; hanya berbeda dari terjual pada ruang komersial di Februari. |
| L2.E5.OKUPANSI_TOTAL | Jumlah terjual ketiga tipe ÷ jumlah kapasitas ketiga tipe (K-21); **termasuk** ruang komersial; **bukan** rata-rata per tipe. |
| L2.E5.PDPT_KOTOR | Pendapatan kotor tarif dan sewa per tipe × kanal (K-10) = ditagih × tarif berlaku; **sebelum** potongan dan transaksi tak terbayar; **tidak** termasuk bagi hasil omzet, konstruksi, kompensasi, dan PPN. |
| L2.E5.KLAIM | Nilai transaksi tak terbayar per tipe × kanal (K-12) = (kotor − potongan) × persen; angka positif (pengurang pendapatan); **tidak** termasuk potongan dan cadangan kerugian piutang. |
| L2.E5.PDPT_NETO | Pendapatan neto kapasitas per tipe × kanal (K-14) = kotor − potongan − transaksi tak terbayar; **tidak** termasuk bagi hasil omzet; **tidak** dikurangi biaya layanan pembayaran dan komisi. |
| L2.E5.PDPT_LAYANAN | Bagi hasil omzet dari penyewa per lini × kanal (K-15) = ruang **terjual** × omzet × 7%; hanya penyewa komersial; **bukan** bagi hasil kepada pemberi konsesi. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto per kanal (K-16 langkah 1) = pendapatan neto kapasitas + bagi hasil omzet; **tidak** termasuk konstruksi dan kompensasi, jadi nol untuk kanal pemberi konsesi dan konstruksi. |
| L2.E5.IF_PDPT_NETO | Pendapatan **bersih** per kanal (K-16 langkah 2) = pendapatan neto kanal + konstruksi + kompensasi; **tidak** termasuk bunga efektif dan pembayaran ketersediaan; jumlahnya = pendapatan laporan. |
| L2.E5.DIAKUI_MUKA | Penerimaan di muka yang **diperhitungkan** bulan itu per kanal (K-18); **bukan** tambahan pendapatan; **tidak** termasuk saldo pembuka. |
| L2.E5.SALDO_MUKA | **Saldo** penerimaan di muka per kanal (K-18) = lalu + diterima − diperhitungkan; **termasuk** saldo pembuka yang tidak bergerak; **tidak** termasuk uang jaminan dan PPN. |
| L2.E5.ASET_KONTRAK | **Saldo** aset kontrak per kanal (K-19a) = pendapatan neto **kapasitas** × hari belum bernota ÷ hari kalender; **tidak** termasuk bagi hasil omzet dan PPN; tidak menumpuk dari bulan lalu. |
| L2.E5.JAM_ORANG_T | Jam orang per tipe (K-23a) = terjual × jam per satuan waktu; **termasuk** tipe yang upahnya bulanan; **bukan** jam kerja tersedia. |
| L2.E5.UPAH_VARIABEL | Upah harian (K-52) = jam orang **terminal dan landasan saja** × tarif jam × indeks upah; **tidak** termasuk gaji bulanan, lembur, THR, bonus, BPJS; engine tanpa biaya shift. |
| L2.E5.UPAH_T | Upah langsung per tipe (K-33) = **seluruh** biaya SDM kelompok LANGSUNG × porsi jam orang tipe; **termasuk** gaji, upah harian, THR, bonus, BPJS. |
| L2.E5.BELI_RP | Nilai pembelian material (K-26) = jumlah dibeli × harga beli bulan itu, tanpa PPN; **bukan** nilai dipakai; **tidak** termasuk konstruksi dan pekerjaan pemeliharaan besar. |
| L2.E5.ENERGI_T | Energi langsung per tipe (K-28), sesudah indeks inflasi; **tidak** termasuk pool listrik fasilitas. |
| L2.E5.FAKTOR_SERAP | Faktor serap (K-31) = utilisasi total ÷ utilisasi normal, paling besar 1; satu angka untuk ketiga tipe. |
| L2.E5.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap sepuluh pool (bagian dasar) yang tidak terserap; **tidak** termasuk bagian mengikuti kegiatan, upah langsung, dan amortisasi hak. |
| L2.E5.OVH_T | Overhead per tipe (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, upah langsung, dan energi langsung. |
| L2.E5.HPP_T | Beban pokok per tipe (K-34) = material + upah langsung + energi langsung + overhead; **tidak** termasuk beban kapasitas menganggur dan **semua** beban konsesi (konstruksi, amortisasi hak, bagi hasil, provisi, biaya layanan pembayaran). |
| L2.E5.BUNGA_KAPITAL | Bunga dikapitalisasi per perjanjian (K-35c) = saldo hak **bulan lalu** × tingkat ÷ 12, dibatasi bunga pinjaman bulan itu; hanya bandara. |
| L2.E5.TAMBAH_HAK | Penambahan hak per perjanjian (K-35d) = bagian takberwujud pendapatan konstruksi (dengan margin) + bunga dikapitalisasi + kewajiban tetap baru; **tidak** dikurangi amortisasi; **tidak** termasuk bagian dijamin. |
| L2.E5.LALIN_PERIODE | Lalu lintas perjanjian (K-35e langkah 1) = jumlah terjual **ketiga** tipe × porsi lalu lintas perjanjian; **termasuk** m²-hari ruang komersial; dihitung juga untuk rel dan bandara. |
| L2.E5.AMORT_HAK | Amortisasi hak per perjanjian (K-35e); hanya jalan tol yang berisi; dasarnya saldo lalu **+** penambahan bulan itu. |
| L2.E5.SALDO_HAK | **Saldo** hak konsesi per perjanjian (K-35d) = lalu + penambahan − amortisasi; **tidak** termasuk piutang konsesi; **termasuk** hak yang masih dibangun. |
| L2.E5.BUNGA_EFEKTIF | Bunga efektif piutang konsesi per perjanjian (K-35f) = saldo **bulan lalu** × suku bunga ÷ 12; **tidak** memuat bunga atas penambahan bulan itu. |
| L2.E5.SALDO_PIUT_KONS | **Saldo** piutang konsesi per perjanjian (K-35f) = lalu + bagian dijamin + bunga efektif − pembayaran ketersediaan; **tidak** termasuk piutang kompensasi. |
| L2.E5.UTANG_KONTRAKTOR | **Saldo** utang kontraktor per perjanjian (K-35b) = biaya konstruksi bulan itu × 1,11 × 45 ÷ hari kalender, paling banyak saldo perjanjian itu akhir bulan lalu + biaya konstruksi bulan itu × 1,11; **termasuk** PPN; **tidak** termasuk margin; saldo bulan lalu hanya dipakai di batas. |
| L2.E5.BAGI_HASIL | Bagi hasil **kepada** pemberi konsesi bulan itu per perjanjian (K-35g), sebagai beban; **bukan** setorannya; dasarnya pendapatan neto seluruh kanal tanpa konstruksi dan kompensasi. |
| L2.E5.SALDO_LIAB_KONS | **Saldo** liabilitas konsesi per perjanjian (K-35h) = lalu + kewajiban baru + akresi − pembayaran tetap; **tidak** termasuk utang bagi hasil. |
| L2.E5.SALDO_PROVISI | **Saldo** provisi pemeliharaan besar per perjanjian (K-35i) = lalu + tambahan + akresi − pekerjaan dibayar; **tidak** termasuk provisi umum K-67. |
| L2.E5.BIAYA_PEMBAYARAN | Biaya layanan pembayaran per kanal (K-35l) = pendapatan neto kapasitas × 1%; hanya uang elektronik; **tidak** termasuk komisi 0,2% dan PPN. |
| L3.OPS75.LALIN_TOTAL | Lalu lintas total (K-21) = terjual lajur + terjual terminal, semua kanal; **tanpa** ruang komersial; pembagi semua pos "per unit lalu lintas" di bawah; pos memo. |
| L3.OPS75.YIELD_UNIT | Yield per unit lalu lintas = (pendapatan **neto** keenam kanal, K-16 langkah 1, + kompensasi, K-35j, + bunga efektif, K-35f) ÷ lalu lintas total; **tidak** termasuk pendapatan konstruksi; pos memo. |
| L3.OPS75.BIAYA_UNIT | Biaya per unit lalu lintas = (beban pokok penjualan laporan, K-37, − biaya konstruksi, K-35a) ÷ lalu lintas total; **termasuk** amortisasi hak, bagi hasil, tambahan provisi, dan beban kapasitas menganggur; **tidak** termasuk akresi dan denda; pos memo. |
| L3.OPS75.PEML_RUTIN_LAJUR | Pemeliharaan rutin per lajur-km = (biaya material tipe **lajur saja**, K-27, + **seluruh** pool pemeliharaan bangunan + **seluruh** pool pemeliharaan peralatan termasuk bagian mengikuti kegiatan) ÷ lajur-km **tersedia** (148 di Februari); **tidak** termasuk tambahan provisi dan pekerjaan besar; pos memo. |
| L3.OPS75.F_ADP | Aset konsesi dalam pengerjaan = jumlah saldo hak perjanjian yang **sisa lalu lintasnya kosong** bulan itu, yaitu seluruh hak bandara (rel nol); **tidak** termasuk aset dalam penyelesaian register (K-61) dan piutang konsesi; penyajian ulang dari saldo hak, bukan tambahan aset. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM operasi dan penyusutan dicatat di akun SDM dan penyusutan, bukan di akun beban pokok. Material yang dipakai dicatat di akun HPP. Bunga pinjaman dicatat penuh di BUNGA_BANK, dan bagian yang dikapitalisasi dikurangkan lewat akun KAPITALISASI_BUNGA (kredit). Beban kapasitas menganggur dicatat lagi di akun IDLE walau isinya sudah ada di akun sifat, dan belum punya akun lawan. Paket ini satu engine; tidak ada eliminasi.

Hubungan kontrol setiap akhir bulan:
- jumlah semua akun **neraca** (termasuk PPN_MASUK dan PPH25, dan SALDO_LABA yang sudah memuat laba tahun berjalan) = nol;
- jumlah semua akun **laba rugi** = − laba bersih kumulatif sejak Januari (K-100) + saldo akun IDLE. IDLE satu-satunya akun yang mencatat ulang biaya tanpa lawan, jadi selisihnya nol di Januari dan sebesar beban kapasitas menganggur Februari sejak akhir Februari.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| PENJUALAN | pendapatan kotor tarif dan sewa, semua tipe dan kanal (K-10), **tanpa** bagi hasil omzet, konstruksi, kompensasi, dan PPN; kredit |
| K5_PDPT_LAYANAN | bagi hasil omzet dari penyewa (K-15); kredit |
| POTONGAN, KLAIM | potongan langganan (K-11); transaksi tak terbayar (K-12); debit |
| K17_PDPT_KONSTRUKSI | pendapatan konstruksi ketiga perjanjian, **dengan** margin (K-35a); kredit |
| K17_PDPT_KOMPENSASI | klaim kompensasi (K-35j), bukan kas diterima; kredit |
| K17_PDPT_BUNGA_EFEKTIF | bunga efektif (K-35f); kredit |
| K17_BEBAN_KONSTRUKSI | biaya konstruksi tanpa margin dan tanpa PPN (K-35a) |
| K17_BEBAN_AMORT_HAK | amortisasi hak (K-35e) |
| K17_BEBAN_BAGI_HASIL | bagi hasil kepada pemberi konsesi (K-35g), bukan setorannya |
| K17_BEBAN_PEML_PERIODIK | tambahan provisi (K-35i), bukan pekerjaan yang dibayar |
| K17_BEBAN_AKRESI_LIAB, K17_BEBAN_AKRESI_PROVISI | akresi liabilitas konsesi (K-35h); akresi provisi (K-35i) |
| K17_BEBAN_DENDA | denda pelayanan (K-35k) |
| K17_BEBAN_LAYANAN_BAYAR | biaya layanan pembayaran (K-35l) |
| ENERGI | energi langsung ketiga tipe (K-28); listrik fasilitas **tidak** di sini |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29a) |
| K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | pool 7, 8, 9, 10 (K-29) |
| IDLE | beban kapasitas menganggur (K-31); arus hanya di Februari; mencatat ulang biaya yang sudah ada di akun SDM, penyusutan, dan K5_OPS_* |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | beban kelima kelompok (K-51, K-53 sampai K-55), bukan pembayarannya; GAJI_POKOK memuat gaji bulanan termasuk tunjangan dan lembur |
| UPAH_HARIAN | upah harian (K-52) |
| IMBALAN | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90); arus Januari dan Februari kredit |
| KOMISI, PROMOSI | K-41, K-42 |
| GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_IZIN, GA_ASURANSI, GA_TI, GA_BANK | beban umum tunai yang diisi (K-45); lima akun GA lain nol |
| JASA_MANAJEMEN | alokasi biaya bersama (K-45) |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan aset tetap dan aset hak guna, semua tujuan (K-62, K-64); **tanpa** amortisasi hak konsesi |
| BUNGA_BANK, BUNGA_SEWA | bunga kedua fasilitas, **penuh**, sebelum dikurangi bunga dikapitalisasi (K-70, K-71); bunga sewa (K-64) |
| KAPITALISASI_BUNGA | pengurang beban bunga: − bunga dikapitalisasi semua perjanjian (K-35c), sama dengan jumlah pos rinci L2.E5.BUNGA_KAPITAL; hanya bandara yang berisi; **kredit**, ditulis negatif |
| PDPT_BUNGA, LAIN_LAIN | input bulanan (K-100); kredit. Bunga efektif dan denda **tidak** di sini |
| LABA_JUAL_ASET | laba (rugi) pelepasan aset tetap (K-63); laba di Maret, jadi **kredit** |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 (manfaat = kredit) |
| KIRIM, LISTING, JUAL_KHUSUS, VARIANS, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, K17_BEBAN_AMORT_KONTEN, K17_BEBAN_TURUN_KONTEN | nol |
| HPP | **hanya** nilai material pemeliharaan yang dipakai (pemakaian × harga rata-rata, K-24 dan K-27), tipe lajur dan terminal; bagian ruang komersial dan lini bagi hasil omzet nol; debit. Bukan nilai pembelian dan bukan beban pokok laporan: energi, overhead, dan beban konsesi ada di akun ENERGI, K5_OPS_*, dan K17_BEBAN_*, sedangkan upah dan penyusutan ada di akun SDM dan penyusutan |
| PPN_MASUK | akun aset tanpa saldo sendiri: jumlah PPN masukan sejak Januari (K-81); debit, tidak pernah dipindah |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| PPH25 | akun aset tanpa saldo sendiri: jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29); debit |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| UM_JUAL, K5_JAMINAN | − saldo penerimaan di muka (K-18; uang muka lapis umum nol); − saldo uang jaminan (K-19) |
| K5_ASET_KONTRAK, PERS_BAHAN | saldo aset kontrak (K-19a); saldo material (K-27) |
| K17_HAK_KONSESI, K17_PIUT_KONSESI, K17_PIUT_KOMPENSASI | saldo hak (K-35d), piutang konsesi (K-35f), piutang kompensasi (K-35j), ketiga perjanjian; debit |
| K17_UTANG_KONTRAKTOR, K17_UTANG_PEMBERI, K17_LIAB_KONSESI, K17_PROVISI_PEML | − saldo utang kontraktor (K-35b), utang bagi hasil (K-35g), liabilitas konsesi (K-35h), provisi pemeliharaan besar (K-35i) |
| SALDO_LABA | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan |
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit): KAS, PIUTANG (bruto), CKPN (kredit), PREPAID, ASET_TETAP, AKUM (kredit), ADP (aset register saja), ROU, ASET_PAJAK_TANGGUHAN (bertanda), UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI (umum), UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI |
| UM_BELI, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, UTANG_PPH_FINAL, K5_UTANG_PUNGUT, K5_INSENTIF_TANGGUH, K5_ASET_SEWA_GL, K5_PROP_INV, K17_ASET_KONTEN | nol |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** tarif neto, pendapatan, biaya, dan margin per satuan waktu (tersedia dan terjual) per tipe, tanpa beban konsesi dan tanpa bagi hasil omzet; porsi permintaan ditolak; kebutuhan staf dan jam orang tersedia; penanda bulan terakhir masa konsesi; cek kapasitas, jam orang, penerimaan di muka, uang jaminan, mutasi bahan, alokasi, porsi kanal konstruksi dan kompensasi, komisi kanal, bunga dikapitalisasi, hak negatif, provisi, model akuntansi, dan saldo habis di akhir masa.

**Memo lapis khusus** (dibagi lalu lintas total K-21 bila "per unit"): kenaikan tarif usulan terhadap tarif lama; utilisasi lajur dan terminal (tanpa ruang komersial); komposisi lalu lintas per kanal; okupansi ruang komersial; tarif rata-rata tertimbang; pendapatan komersial, kompensasi, bunga efektif, amortisasi, dan operasi per unit; laba kotor per unit (yield − biaya); provisi setahun (tambahan bulanan × 12); bagi hasil ÷ pendapatan neto keenam kanal; margin konstruksi; akresi liabilitas dan provisi; biaya konstruksi ÷ (lajur-km + unit terminal **terpasang**); sisa masa konsesi; dan penjumlah ulang per pos laporan (pendapatan tarif, aeronautika, komersial, kompensasi, konstruksi; hak di luar yang dalam pengerjaan; aset keuangan; piutang kompensasi; piutang penerbit uang elektronik; pemeliharaan rutin dan periodik; denda; bagi hasil; liabilitas; gaji, energi, dan operasi; bunga efektif; biaya layanan pembayaran; provisi; akresi). Penjumlah ulang ini tidak menambah angka laporan dan tidak menyambung penuh ke beban pokok laporan.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek serta rasio yang merujuknya tidak dinilai (rasio kebocoran menjadi nol).
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.OPS75.TAK_BAYAR_AKTUAL, L3.OPS75.PDPT_TARIF_GL, L3.OPS75.SETTLEMENT_PENERBIT, L3.OPS75.LALIN_PENCACAH, L3.OPS75.AMORT_GL, L3.OPS75.PIUT_PEMBERI, L3.OPS75.RENT_ROLL, L3.OPS75.PROVISI_TEKNIK, dan pembanding beban pokok di K-36.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E5` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| tipe `t` | E5 | `kapasitas lajur jalan atau rel`, `kapasitas terminal dan landasan`, `ruang komersial`; atribut `L2.E5.BASIS_UPAH` = `BULANAN`, `JAM`, `BULANAN` | K-20 sampai K-34 |
| kanal `c` | E5 | `pengguna tunai`, `pengguna uang elektronik`, `maskapai dan operator kereta`, `penyewa komersial`, `pemberi konsesi`, `konstruksi` | dipakai bersama lapis umum; K-10 sampai K-19a, K-41, K-80, K-90 |
| lini layanan `q` | E5 | `bagi hasil omzet penyewa` | K-15, K-23 |
| bahan `m` | E5 | `material pemeliharaan jalan dan rel` | K-24 sampai K-27 |
| energi `j` | E5 | `listrik dan bahan bakar operasi` | K-28 |
| perjanjian `o` | E5 | `konsesi jalan tol`, `konsesi jalur rel`, `konsesi bandara`; atribut `L2.E5.MODE_KONSESI` = `ASET_TAKBERWUJUD`, `ASET_KEUANGAN`, `CAMPURAN` | K-35a sampai K-35m |
| pool `g` | E5 | `SDM tidak langsung`, `staf operasi`, `penyusutan aset operasi`, `listrik fasilitas`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan bangunan`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi operasi` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 sampai K-32 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50; dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `gedung kantor dan gerbang`, `peralatan tol dan sistem`, `peralatan gerbang baru` (ketiganya `PABRIK`; yang terakhir belanja Jan dan Feb, siap Maret), `kendaraan operasional` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `kendaraan patroli sewa`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.KONSESI, L2.E5.POOL (lewat `anggota.csv` lingkup E5); L3.OPS75.UNIT_TIPE, L3.OPS75.KANAL, L3.OPS75.LAYANAN, L3.OPS75.BAHAN, L3.OPS75.JENIS_ENERGI, L3.OPS75.KONSESI (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Nama ketiga tipe, lini `bagi hasil omzet penyewa`, serta kanal `pengguna uang elektronik` dan `penyewa komersial` dirujuk langsung oleh lapis khusus, jadi harus persis.
- Urutan pool menentukan isi dan basis alokasinya (K-29).
- Isian teks lain: status `BP`; basis upah; model akuntansi konsesi; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa. Basis upah, model akuntansi, tujuan aset, tujuan sewa, dan jenis fasilitas tertulis di `anggota.csv` **dan** `isian.csv` dengan nilai yang sama.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol atau kosong, hasilnya nol): jumlah permintaan dan kapasitas per tipe (K-21), stok lalu + jumlah dibeli (K-27), jumlah jam alat serta jumlah terjual ketiga tipe (K-29a), jumlah basis tiap pool (K-32), sisa lalu lintas proyeksi yang **kosong** (K-35e), panjang siklus yang **kosong** (K-35i), lalu lintas total dan pembagi memo lain. Yang kosong pada masukan ini: sisa lalu lintas rel dan bandara (amortisasi nol) dan panjang siklus rel (tambahan provisi nol). Permintaan untuk kombinasi tipe × kanal tanpa isian nol, tetapi jumlah per tipenya tidak nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan): utilisasi normal (K-31), jumlah jam orang ketiga tipe (K-33), hari kalender, umur aset, dan masa sewa (K-62, K-64); juga sisa lalu lintas dan panjang siklus bila diisi **angka nol** alih-alih dikosongkan. Pada masukan ini semuanya tidak nol. Masa pengakuan wajib diisi pada kanal dan bulan yang ada penerimaan di muka (K-18); kanal lain masanya kosong tetapi penerimaannya nol, sehingga bagian yang diperhitungkan nol.
