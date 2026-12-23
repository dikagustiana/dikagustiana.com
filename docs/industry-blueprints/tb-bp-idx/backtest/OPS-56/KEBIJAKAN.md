# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-56 (pusat belanja dengan menara kantor: sewa ruang per m²-bulan, service charge, pemulihan listrik, bagi hasil omzet, parkir, dan area promosi)

Paket: lapis 1 umum, engine E5 (penjualan kapasitas per satuan waktu: unit tersedia, okupansi, tarif, layanan tambahan), lapis khusus OPS-56 (sewa garis lurus setelah bulan bebas sewa, selisih terhadap tagihan, kontribusi fit-out, uang jaminan, sewa di muka, komisi agen atas nilai sewa seluruh masa, bagi hasil omzet, dan properti investasi). Satu engine, tanpa eliminasi antar-engine.
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N adalah kebijakan lapis umum; yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, jadi jangan menyalin hitungan paket lain untuk nomor itu tanpa membaca ulang. Bagian B sampai E khusus engine E5 dan lapis khusus OPS-56. Urutan hitung yang aman: C (luas dan volume; tarif K-10a lebih dulu untuk bagi hasil omzet), B (pendapatan, insentif, sewa di muka, uang jaminan, komisi agen), D (bahan dan energi), H (SDM; butuh jam orang dan jumlah kendaraan dari C), I dan J (aset, sewa), E (pool dan beban pokok), lalu F, G, dan K sampai N.

Istilah tetap di dokumen ini:
- **zona** = tipe ruang yang disewakan: `zona ritel`, `zona kantor`;
- **m²-bulan** = satu m² disewa selama satu bulan (satuan jual engine);
- **kategori penyewa** (atau "kategori") = `penyewa anchor`, `penyewa lini`, `penyewa kantor` ("kanal" di lapis umum). Anchor dan lini hanya di zona ritel; kantor hanya di zona kantor;
- **lini pendukung** = `service charge`, `pemulihan utilitas`, `sewa bagi hasil omzet`, `parkir`, `area promosi`;
- **luas perjanjian baru** = luas perjanjian baru **dan perpanjangan** bulan itu (satu isian, `L3.OPS56.M2_BARU`), dibaca apa adanya. Luas diperpanjang (`L3.OPS56.M2_DIPERPANJANG`) adalah isian lain yang hanya dipakai untuk luas kosong dan jaminan keluar; jangan ditambahkan ke sini;
- **aset sewa garis lurus** = kumulatif pendapatan sewa diakui dikurangi tarif tagih (K-10b); **aset kontrak** = pendapatan yang belum bernota (K-19a). Keduanya pos yang berbeda.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan jual kapasitas adalah m²-bulan; satuan lini pendukung mengikuti K-23; bahan dalam satuan; energi dalam kWh dan m³. Tidak ada pembulatan di langkah antara: luas, kendaraan, hari atrium, dan stok boleh pecahan. Hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif sewa, tarif pendukung, harga bahan, dan harga energi adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, aset kontrak, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03† Nilai bulan berikut di bulan terakhir.** Target stok bahan (K-26) memakai pemakaian bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Pengecualian: batas upah BPJS yang kosong berarti tanpa batas (K-55), dan sisa masa saldo pembuka biaya dibayar di muka yang kosong berarti sama dengan masa manfaat (K-65). Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral). Isian berperiode menimpa isian `*` untuk bulan itu saja.

**K-05† Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (di masukan: 6, 5, 5). Di engine ini hari kerja hanya dipakai pembanding kebutuhan staf (K-23a); kapasitas tidak bergantung pada hari (K-20); luas tertunda, luas kosong (K-21a), dan semua saldo berbasis hari memakai hari kalender.
Input: L1.1.HARI_LIBUR, L1.1.PERIODE.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians beban pokok dan semua pembanding aktual tidak menambah angka apa pun pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya (inflasi 0,4%, 0,3%, 0,5%; kenaikan upah 4% di Februari). Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi indeks upah 1 di Januari, dan 1,04 di Februari dan Maret. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead operasi tunai (pool 4 sampai 10) dan ketiga tarif pool (K-29, K-29a), dan energi langsung listrik dan air penyewa (K-28).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam harian, dan upah juru parkir per kendaraan (K-52).
- Tidak diindeks (nilai nominal bulan itu): semua tarif sewa, tarif kelima lini pendukung, omzet penyewa, harga bahan perawatan, kontribusi fit-out, komisi agen, perolehan properti, listing, biaya bersama, sewa, angsuran, dan pos lain yang diisi per bulan.

Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong (di masukan ini kosong). Bila diisi, faktor (1 + persen skenario) dikalikan ke: permintaan m²-bulan (SKEN_VOL); sewa efektif, selisih sewa, dan tarif pendukung (SKEN_HARGA); harga bahan perawatan (SKEN_BAHAN); energi langsung dan pool listrik fasilitas, bagian dasar dan bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan upah juru parkir (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD (kosong) dikonversi dengan kurs bulan itu. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada masukan ini seluruhnya kosong.
Input: L1.1.KURS, L2.E5.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Pendapatan sewa, pendapatan pendukung, insentif, sewa di muka, dan uang jaminan

**K-10 Pendapatan kotor sewa (garis lurus).** Per zona × kategori penyewa = m²-bulan **disewa** (K-21; sama dengan yang ditagih, K-22) × sewa efektif garis lurus (K-10a) × (1 + skenario harga). Pendapatan diakui merata selama masa sewa, jadi luas yang sedang dalam bulan bebas sewa tetap menghasilkan pendapatan. Ini **bukan** nilai tagihan; tagihan memakai tarif tagih (K-10b).
Input: L2.E5.TARIF (diisi otomatis dari K-10a; jangan diisi).

**K-10a Tarif berlaku dan sewa efektif.** Per zona × kategori:
1. Tarif berlaku = tarif sewa berjalan × (1 − porsi luas bertarif baru) + tarif perjanjian baru × porsi luas bertarif baru.
2. Sewa efektif garis lurus = tarif berlaku × (masa sewa − bulan bebas sewa) ÷ masa sewa. Masa sewa dan bulan bebas per kategori: anchor 120 dan 6, lini 36 dan 2, kantor 36 dan 3.

Perataan bulan bebas dikenakan ke **seluruh** luas kategori itu, termasuk yang bertarif lama. Contoh Januari penyewa lini: 300.000 × 0,85 + 330.000 × 0,15 = 304.500; × 34 ÷ 36 = 287.583,33. Porsi bertarif baru adalah isian tersendiri; ia **tidak** dihitung dari luas perjanjian baru (K-21a). Tarif acuan zona hanya pembanding (O.3).
Input: L3.OPS56.TARIF_LAMA, L3.OPS56.TARIF_BARU, L3.OPS56.PORSI_BARU, L3.OPS56.MASA_SEWA, L3.OPS56.BULAN_BEBAS, L3.OPS56.TARIF_ACUAN.

**K-10b Tarif tagih dan selisih sewa garis lurus.**
- Tarif tagih = tarif berlaku × (1 − porsi luas dalam masa bebas sewa bulan itu). Porsi ini isian per bulan; ia tidak dihitung dari bulan bebas di K-10a.
- Selisih sewa per kategori = jumlah kedua zona dari m²-bulan disewa × (sewa efektif − tarif tagih) × (1 + skenario harga). Potongan sewa (K-11) **tidak** mengurangi selisih ini.
- Positif berarti pendapatan diakui di atas tagihan. Negatif berarti sebaliknya, dan itu terjadi di masukan ini: anchor negatif di ketiga bulan, lini dan kantor negatif di Februari.
- Saldo aset sewa garis lurus per kategori = saldo bulan lalu + selisih sewa bulan itu. Saldonya masuk aset modal kerja (K-95).
- Selisih ini **sudah termasuk** di pendapatan (K-10). Ia dikeluarkan dari dasar tagihan piutang (K-90) dan dasar PPN keluaran (K-80).

Input: L3.OPS56.PORSI_BEBAS_BERJALAN (hasilnya mengisi L2.E5.TARIF_SELISIH; jangan mengisi L2.E5.TARIF_SELISIH).
Saldo awal: L2.E5.SALDO_SEWA_GL per kategori.

**K-11 Potongan sewa.** Potongan = pendapatan kotor sewa × persen potongan sewa, per zona × kategori (lini 2% di Februari saja; kantor 3% setiap bulan; anchor kosong). Mengurangi pendapatan, dasar tagihan, dan dasar PPN. Pendapatan pendukung tidak dipotong.
Input: L3.OPS56.DISKON_SEWA (mengisi L2.E5.DISKON_PCT; jangan mengisi L2.E5.DISKON_PCT).

**K-12 Klaim pelanggan.** Tidak ada klaim di paket ini (nol).
Input: L2.E5.KLAIM_PCT (kosong).

**K-13 Komisi agen sewa (beban penjualan khusus).** Per kategori = persen komisi (anchor 2%, lini 3%, kantor 5%) × masa sewa (bulan) × jumlah kedua zona dari luas perjanjian baru dan perpanjangan bulan itu × sewa efektif bulan itu (K-10a).
- Dasarnya nilai sewa **seluruh masa sewa**, dibebankan **sekaligus** pada bulan perjanjian; tidak ditangguhkan. Contoh Januari penyewa lini: 3% × 36 × 600 × 287.583,33 = 186.354.000.
- Dasarnya sebelum potongan sewa dan tanpa faktor skenario harga.
- Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81), dan masuk utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).

Ini berbeda dari komisi lapis umum, yang kosong (K-41).
Input: L3.OPS56.KOMISI_PCT, L3.OPS56.M2_BARU, L3.OPS56.MASA_SEWA (hasilnya mengisi L2.E5.BEBAN_JUAL_LAIN; jangan mengisi L2.E5.BEBAN_JUAL_LAIN).

**K-14 Pendapatan neto sewa.** Per zona × kategori = pendapatan kotor sewa − potongan − klaim (nol).

**K-15 Pendapatan pendukung.** Lima lini. Pendapatan per lini × kategori = volume (K-23) × tarif lini itu untuk kategori itu × (1 + skenario harga). Tidak ada potongan, klaim, dan indeks.
- `service charge`: tarif per m² per bulan (anchor 35.000; lini 65.000; kantor 75.000).
- `pemulihan utilitas`: tarif pemulihan listrik per kWh (1.650; 1.900; 1.800). Air penyewa **tidak** dipulihkan.
- `sewa bagi hasil omzet`: tarif = yang lebih besar antara nol dan (omzet penyewa per m² × persen bagi hasil − sewa efektif **zona ritel** kategori itu, K-10a). Jadi yang ditagih hanya kelebihan di atas sewa pokok. Anchor Januari: 1.700.000 × 6% − 91.200 = 10.800. Kantor nol.
- `parkir`: pendapatan per kendaraan (5.000; 5.000; 4.000).
- `area promosi`: tarif per hari (anchor 10 juta; lini 12 juta; kantor kosong).

Input: L3.OPS56.TARIF_SC, L3.OPS56.TARIF_PEMULIHAN, L3.OPS56.OMZET_M2, L3.OPS56.PERSEN_OMZET, L3.OPS56.TARIF_PARKIR, L3.OPS56.TARIF_ATRIUM (semuanya per kategori; hasilnya mengisi L2.E5.TARIF_LAYANAN; jangan mengisi L2.E5.TARIF_LAYANAN).

**K-16 Pendapatan neto per kategori dan pendapatan total.** Pendapatan neto kategori = jumlah pendapatan neto sewa kedua zona (K-14) + jumlah pendapatan kelima lini pendukung (K-15) − amortisasi insentif sewa (K-16a). Uang jaminan yang dipotong (K-19) dan komisi agen (K-13) **tidak** ada di angka ini.
Dasar tagihan untuk piutang (K-90) dan dasar PPN keluaran (K-80) berangkat dari angka ini.
Pendapatan bersih di laporan = jumlah pendapatan neto ketiga kategori. Tidak ada penjualan produk sampingan dan tidak ada pelanggan internal.
Input: L2.E5.PORSI_INTERNAL (kosong).

**K-16a Insentif sewa (kontribusi fit-out).**
- Kontribusi dibayar bulan itu per kategori = kontribusi per m² (anchor 1 juta; lini 300 ribu; kantor 500 ribu) × luas perjanjian baru dan perpanjangan kedua zona bulan itu. Dibayar tunai, tanpa PPN dan tanpa utang.
- Setiap pembayaran ditangguhkan dan dibagi rata selama masa sewa kategori itu (120, 36, 36 bulan), **mulai bulan pembayaran itu sendiri**. Amortisasi bulan itu = jumlah cicilan semua pembayaran sejak Januari 2027. Contoh penyewa lini Februari: 180 juta ÷ 36 + 120 juta ÷ 36 = 8.333.333,33.
- Amortisasi **mengurangi pendapatan** (K-16), jadi juga mengurangi dasar tagihan dan dasar PPN keluaran. Ia bukan beban.
- Saldo per kategori = saldo bulan lalu + dibayar − amortisasi. **Saldo pembuka tidak pernah diamortisasi**; ia menempel di saldo (1,2 miliar anchor, 900 juta lini, 400 juta kantor).
- Saldonya masuk aset modal kerja (K-95), sehingga pembayarannya berada di arus kas operasi.

Input: L3.OPS56.FITOUT_PER_M2, L3.OPS56.M2_BARU, L3.OPS56.MASA_SEWA (hasilnya mengisi L2.E5.INSENTIF_BAYAR dan L2.E5.MASA_INSENTIF; jangan mengisi keduanya).
Saldo awal: L2.E5.SALDO_INSENTIF per kategori.

**K-16b Properti investasi.** Tanah dan bangunan dicatat pada harga perolehan. Saldo = saldo bulan lalu + perolehan bulan itu (2,5 miliar di Maret). **Tidak ada penyusutan** atas saldo ini dan tidak ada penilaian kembali. Perolehan dibayar tunai bulan itu di arus kas investasi (K-103), dikenai PPN masukan (K-81), dan tidak menimbulkan utang. Saldonya masuk jumlah aset (K-102), terpisah dari register aset tetap (K-60).
Input: L3.OPS56.PEROLEHAN_PROPERTI (mengisi L2.E5.CAPEX_PROPERTI; jangan mengisi L2.E5.CAPEX_PROPERTI).
Saldo awal: L2.E5.SALDO_PROPERTI.

**K-17 Blok yang tidak dipakai bisnis ini.** Semuanya netral (input kosong, tidak menghasilkan angka): pungutan atas nama pihak ketiga; seluruh blok konsesi (konstruksi, hak dan piutang konsesi, bagi hasil, liabilitas konsesi, provisi pemeliharaan besar, kompensasi, denda pelayanan, biaya layanan pembayaran); dan seluruh blok konten tayang. Dimensi perjanjian konsesi dan judul konten tidak diberi anggota. Untuk kelengkapan, bila konstruksi konsesi hidup, saldo utang kontraktor akhir bulan = yang lebih kecil antara (a) saldo akhir bulan lalu + biaya konstruksi bulan itu termasuk PPN, dan (b) biaya konstruksi bulan itu termasuk PPN × hari bayar kontraktor ÷ hari kalender; "termasuk PPN" di sini berarti × (1 + tarif PPN × porsi PPN masukan). Bunga pinjaman yang dikapitalisasi ke hak konsesi mengurangi beban keuangan, dan di TB dicatat di akun `KAPITALISASI_BUNGA` (O.2). Di masukan ini keduanya nol.
Input (semuanya kosong): L2.E5.PUNGUT_PCT, L2.E5.KONSESI, L2.E5.MODE_KONSESI, L2.E5.PORSI_DIJAMIN, L2.E5.BIAYA_KONSTRUKSI, L2.E5.MARGIN_KONSTRUKSI, L2.E5.PORSI_KANAL_KONSTR, L2.E5.HARI_BAYAR_KONTRAKTOR, L2.E5.TARIF_KAPITAL, L2.E5.KEWAJIBAN_KONSESI, L2.E5.PORSI_LALIN, L2.E5.SISA_LALIN, L2.E5.SISA_BULAN, L2.E5.PORSI_GARIS_LURUS, L2.E5.TARIF_EFEKTIF, L2.E5.TERIMA_KETERSEDIAAN, L2.E5.PCT_BAGI, L2.E5.TARIF_AKRESI_LIAB, L2.E5.BAYAR_KONSESI, L2.E5.ESTIMASI_PEML, L2.E5.SIKLUS_BULAN, L2.E5.DISKONTO_PROVISI, L2.E5.PAKAI_PROVISI, L2.E5.KLAIM_KOMPENSASI, L2.E5.PORSI_KANAL_KOMP, L2.E5.TERIMA_KOMPENSASI, L2.E5.HARI_PELANGGARAN, L2.E5.DENDA_HARI, L2.E5.PCT_BIAYA_BAYAR, L2.E5.JUDUL, L2.E5.KAP_KONTEN, L2.E5.TAYANG, L2.E5.SISA_TAYANG, L2.E5.NILAI_PULIH.

**K-18 Sewa diterima di muka.**
- Diterima bulan itu per kategori = porsi sewa dibayar di muka (anchor 50%, lini 10%, kantor 30%) × jumlah pendapatan **kotor** sewa kedua zona kategori itu bulan itu (K-10; garis lurus, sebelum potongan, tanpa pendapatan pendukung).
- Penerimaan menambah kas dan liabilitas. Ia **tidak menambah pendapatan**.
- Setiap penerimaan dibagi rata selama bulan sewa dibayar di muka (anchor 6, lini 3, kantor 3), **mulai bulan penerimaan itu sendiri**. Jumlah bagian semua penerimaan sejak Januari 2027 yang masanya masih berjalan disebut **sewa di muka yang diperhitungkan** bulan itu. Penyewa lini: Januari ⅓ penerimaan Januari; Februari ⅓ dari dua penerimaan; Maret ⅓ dari ketiga penerimaan.
- Saldo = saldo bulan lalu + diterima − diperhitungkan. **Saldo pembuka tidak pernah ikut diperhitungkan** (1,5 miliar anchor, 400 juta kantor).
- Yang diperhitungkan mengurangi dasar tagihan (K-90) dan dasar PPN keluaran, sedangkan yang diterima menambah dasar PPN keluaran (K-80). Saldonya masuk liabilitas modal kerja (K-96).

Input: L3.OPS56.PORSI_MUKA (hasilnya mengisi L2.E5.TERIMA_MUKA), L3.OPS56.BULAN_MUKA (mengisi L2.E5.MASA_MUKA). Jangan mengisi L2.E5.TERIMA_MUKA dan L2.E5.MASA_MUKA.
Saldo awal: L2.E5.SALDO_MUKA per kategori.

**K-19 Uang jaminan penyewa.** Per kategori, dengan sewa efektif bulan itu (K-10a) dan deposit 3 bulan sewa untuk ketiga kategori:
1. Diterima = bulan deposit × jumlah kedua zona dari luas perjanjian baru dan perpanjangan × sewa efektif.
2. Jaminan atas unit yang diserahkan kembali = bulan deposit × jumlah kedua zona dari (luas habis sewa − luas diperpanjang) × sewa efektif.
3. Dipotong karena kerusakan = angka langkah 2 × porsi dipotong (anchor 2%, lini 10%, kantor 5%). Dikembalikan tunai = sisanya.
4. Saldo = saldo bulan lalu + diterima − dikembalikan − dipotong.

Yang dipotong menjadi **pendapatan lain-lain** bulan itu (K-100), bukan pendapatan bersih, tanpa PPN dan tanpa kas baru. Bila habis = diperpanjang, tidak ada jaminan yang keluar. Saldonya masuk liabilitas modal kerja (K-96).
Input: L3.OPS56.DEPOSIT_BULAN, L3.OPS56.POTONG_PCT, L3.OPS56.M2_BARU, L3.OPS56.M2_HABIS, L3.OPS56.M2_DIPERPANJANG (hasilnya mengisi L2.E5.DEPOSIT_TERIMA, L2.E5.DEPOSIT_KEMBALI, L2.E5.DEPOSIT_POTONG; jangan mengisi ketiganya).
Saldo awal: L2.E5.SALDO_DEPOSIT per kategori.

**K-19a Aset kontrak (pendapatan masih harus ditagih).** Saldo per kategori = pendapatan neto **sewa** kategori itu bulan itu (jumlah kedua zona, K-14; **tanpa** pendapatan pendukung dan tanpa amortisasi insentif) × hari belum bernota (hanya kantor, 5 hari) ÷ hari kalender. Dihitung ulang setiap bulan, tanpa PPN, dan **tidak mengurangi** piutang usaha (K-90). Masuk aset modal kerja (K-95). Aset ini terpisah dari aset sewa garis lurus (K-10b).
Input: L2.E5.HARI_BELUM_TAGIH.
Saldo awal: L2.E5.ASET_KONTRAK per kategori.

---

## C. Luas, permintaan, dan volume

**K-20 Luas tersedia dan kapasitas per zona.**
1. Luas tersedia = luas sewa bersih (20.000 ritel; 8.000 kantor) − luas tidak dapat disewakan (ritel 500 di Februari dan Maret).
2. Kapasitas bulan itu (m²-bulan) = luas tersedia × hari jual × (1 ÷ hari jual) = luas tersedia. Jumlah hari dalam bulan **tidak** berpengaruh. Hari jual = hari kalender − hari tutup (kosong).
3. Luas untuk alokasi pool = luas tersedia × 1.

Input: L3.OPS56.NLA (mengisi L2.E5.UNIT_FISIK), L3.OPS56.M2_TIDAK_DISEWA (mengisi L2.E5.UNIT_TUTUP), L2.E5.PUTARAN (diisi otomatis 1 ÷ hari jual), L2.E5.HARI_TUTUP (kosong), L2.E5.LUAS_UNIT. Jangan mengisi L2.E5.UNIT_FISIK, L2.E5.UNIT_TUTUP, dan L2.E5.PUTARAN.

**K-21a Luas disewa menurut rencana (permintaan).** Per zona × kategori = luas diminta − luas tertunda − luas kosong, dengan:
- luas tertunda = luas perjanjian baru dan perpanjangan × hari serah terima terlambat (anchor 10, lini 15, kantor 20) ÷ hari kalender;
- luas kosong = (luas habis sewa − luas diperpanjang) × hari kosong sampai penyewa baru (90, 45, 60) ÷ hari kalender.

Hari kosong boleh melebihi satu bulan, jadi luas kosong boleh melebihi luas yang habis; seluruhnya dibebankan ke bulan habis sewa dan **tidak** terbawa ke bulan berikut. Luas diminta diisi tersendiri setiap bulan; ia tidak bergulir dari perjanjian baru dan habis sewa. Contoh Januari penyewa lini: 12.900 − 600 × 15 ÷ 31 − 300 × 45 ÷ 31 = 12.174,19.
Input: L3.OPS56.M2_DIMINTA, L3.OPS56.M2_BARU, L3.OPS56.HARI_TERLAMBAT, L3.OPS56.M2_HABIS, L3.OPS56.M2_DIPERPANJANG, L3.OPS56.HARI_KOSONG (hasilnya mengisi L2.E5.PERMINTAAN; jangan mengisi L2.E5.PERMINTAAN).

**K-21 Disewa, ditolak, okupansi.** Permintaan (K-21a) × (1 + skenario volume), lalu:
- Bila jumlah permintaan ketiga kategori di suatu zona tidak melebihi kapasitas zona itu, disewa = permintaan.
- Bila melebihi, dipenuhi **pro rata**: disewa per kategori = permintaan kategori × kapasitas zona ÷ jumlah permintaan zona. Tidak dibulatkan. Terjadi pada zona ritel di Januari (20.174,19 diminta, 20.000 disewa, 174,19 ditolak).
- Ditolak = permintaan − disewa.
- Okupansi zona = jumlah disewa zona ÷ kapasitas zona.
- Okupansi total = jumlah disewa kedua zona ÷ jumlah kapasitas kedua zona (sekitar 94,7%, 75,7%, 91,4%).

"Disewa" adalah istilah dokumen ini untuk "terjual" di engine.

**K-22 Luas ditagih.** Ditagih = yang lebih besar antara disewa dan minimum tagihan. Minimum kosong, jadi selalu sama dengan disewa.
Input: L2.E5.MIN_TAGIH (kosong).

**K-22a Shift tambahan.** Engine ini tidak punya blok shift cadangan. Tidak ada biaya berjenjang karena shift.

**K-23 Volume pendapatan pendukung.** Volume per lini × kategori = jumlah kedua zona dari m²-bulan **disewa** × volume per m²:

| Lini | Zona ritel | Zona kantor | Satuan volume |
|---|---|---|---|
| `service charge` | porsi luas kena service charge 0,7 | 1 | m²-bulan |
| `pemulihan utilitas` | pemakaian listrik penyewa 45 | 25 | kWh |
| `sewa bagi hasil omzet` | porsi luas dengan bagi hasil 0,5 | tidak ada | m²-bulan |
| `parkir` | 4 kendaraan per m² | 1,5 | kendaraan |
| `area promosi` | hari atrium terjual ÷ jumlah m²-bulan disewa zona ritel | tidak ada | hari |

Untuk area promosi, hasilnya sama dengan membagi hari atrium terjual (24, 18, 26) ke anchor dan lini menurut porsi luas disewa di zona ritel, lalu tiap bagian memakai tarif kategorinya. Volume lini = jumlah ketiga kategori.
Input: L3.OPS56.PORSI_SC, L3.OPS56.PEMAKAIAN_LISTRIK, L3.OPS56.PORSI_TOR, L3.OPS56.KENDARAAN_M2, L3.OPS56.ATRIUM_TERJUAL (hasilnya mengisi L2.E5.INTENSITAS; jangan mengisi L2.E5.INTENSITAS).

**K-23a Jam orang dan jam alat.**
- Jam orang zona = jumlah disewa zona × jam orang per m² (0,08 ritel; 0,05 kantor).
- Jam alat zona = jumlah disewa zona × jam alat per m² (0,03 ritel; 0,02 kantor).

Kebutuhan staf (jam orang kedua zona ÷ (jam kerja per orang per hari × hari kerja)) dan jam orang tersedia hanya pembanding; tidak memengaruhi laporan.
Input: L2.E5.JAM_ORANG_UNIT, L2.E5.JAM_ALAT_UNIT, L2.E5.JAM_ORANG_HARI, L2.E5.HC_HARIAN (kosong).

---

## D. Bahan dan energi

**K-24 Pemakaian bahan.** Satu bahan, `bahan perawatan gedung`: jumlah kedua zona dari m²-bulan disewa × bahan per m² (0,05 ritel; 0,03 kantor). Lini pendukung tidak memakai bahan.
Input: L3.OPS56.PERAWATAN_PER_M2 (mengisi L2.E5.RESEP_UNIT; jangan mengisi L2.E5.RESEP_UNIT), L2.E5.RESEP_LAYANAN (kosong).

**K-26 Pembelian bahan.**
- Target stok akhir = pemakaian bulan berikut (K-03) × hari stok bahan (30) ÷ hari kalender **bulan itu**.
- Pembelian (satuan) = pemakaian bulan itu + target stok akhir − stok bulan lalu, minimal nol.
- Stok akhir = stok bulan lalu + pembelian − pemakaian.
- Pembelian (Rp) = pembelian satuan × harga bahan bulan itu.

Harga bahan = (harga rupiah + harga USD × kurs) × (1 + skenario bahan). Tanpa PPN dan tidak diindeks inflasi (150.000; 155.000 di Maret).
Input: L2.E5.DIO_BAHAN, L3.OPS56.HARGA_PERAWATAN (mengisi L2.E5.HARGA_LOKAL; jangan mengisi L2.E5.HARGA_LOKAL), L2.E5.HARGA_USD (kosong).
Saldo awal: L2.E5.STOK_UNIT per bahan.

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp bulan lalu + pembelian Rp) ÷ (stok bulan lalu + pembelian satuan). Pemakaian Rp = pemakaian satuan × harga rata-rata. Saldo akhir Rp = saldo bulan lalu + pembelian Rp − pemakaian Rp. Pemakaian Rp per zona = pemakaian satuan zona itu × harga rata-rata, dan menjadi biaya bahan zona itu.
Saldo awal: L2.E5.SALDO_BAHAN per bahan.

**K-28 Energi langsung (listrik dan air penyewa).** Dibebankan langsung ke zona, tidak lewat pool dan tidak lewat persediaan. Per zona = jumlah disewa zona × (listrik per m² × tarif listrik pemasok + air per m² × tarif air pemasok) × indeks inflasi × (1 + skenario energi). Pemakaian: ritel 45 kWh dan 0,3 m³ per m²; kantor 25 kWh dan 0,15 m³. Tarif pemasok 1.450 per kWh dan 12.000 per m³. Pemakaian listrik ini **angka yang sama** dengan yang ditagih ke penyewa di K-23, tetapi tarif pemulihannya tidak diindeks. Lini pendukung tidak punya energi langsung. Biaya ini masuk dasar akrual (K-66), dasar PPN masukan (K-81), dan utang lain-lain (K-92). Listrik dan air area bersama ada di pool 4 dan 5 (K-29).
Input: L3.OPS56.PEMAKAIAN_LISTRIK, L3.OPS56.PEMAKAIAN_AIR (mengisi L2.E5.ENERGI_UNIT), L3.OPS56.HARGA_PEMASOK_LISTRIK, L3.OPS56.HARGA_AIR (mengisi L2.E5.HARGA_ENERGI), L2.E5.ENERGI_UNIT_Q (kosong). Jangan mengisi L2.E5.ENERGI_UNIT dan L2.E5.HARGA_ENERGI.

---

## E. Upah langsung, overhead operasi, dan beban pokok

**K-29 Pool overhead operasi.** Sepuluh pool, dengan sifat dan basis alokasi:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | SEMI | jam orang |
| 2 | Staf operasi | Biaya SDM kelompok STAF_PABRIK | TETAP | jam orang |
| 3 | Penyusutan aset operasi | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK; **tanpa** properti investasi | TETAP | jam alat |
| 4 | Listrik fasilitas | Bagian dasar: listrik area bersama bulanan × indeks inflasi × (1 + skenario energi) | SEMI | jam alat |
| 5 | Air dan utilitas | Bagian dasar: air area bersama bulanan × indeks inflasi | SEMI | m²-bulan disewa |
| 6 | Pemeliharaan peralatan | Bagian dasar: perawatan mekanikal dan elektrikal bulanan × indeks inflasi | SEMI | jam alat |
| 7 | Pemeliharaan bangunan | Perawatan bangunan bulanan × indeks inflasi | TETAP | luas tersedia |
| 8 | Kebersihan dan keamanan | Kontrak kebersihan dan keamanan bulanan × indeks inflasi | TETAP | luas tersedia |
| 9 | Keselamatan dan mutu | Dasar × indeks inflasi | TETAP | m²-bulan disewa |
| 10 | Asuransi operasi | Asuransi gedung bulanan × indeks inflasi | TETAP | jam alat |

Porsi biaya bersama engine = 1 karena paket hanya berisi satu engine. Porsi ini dikalikan ke pool 1, 2, 3, dan ke upah langsung (K-33). Listrik dan air penyewa (K-28) serta bahan perawatan (K-24) **tidak** masuk pool.
Input: L3.OPS56.LISTRIK_GEDUNG (mengisi L2.E5.POOL_LISTRIK_DASAR), L3.OPS56.AIR_GEDUNG (mengisi L2.E5.POOL_AIR_DASAR), L3.OPS56.PERAWATAN_ME (mengisi L2.E5.POOL_PEML_ALAT_DASAR), L3.OPS56.PERAWATAN_BANGUNAN (mengisi L2.E5.POOL_PEML_BANG_DASAR), L3.OPS56.KEBERSIHAN_KEAMANAN (mengisi L2.E5.POOL_KEBERSIHAN_DASAR), L3.OPS56.ASURANSI_GEDUNG (mengisi L2.E5.POOL_ASURANSI_DASAR), L2.E5.POOL_MUTU_DASAR, L2.E5.PORSI_BERSAMA. Jangan mengisi keenam baris dasar yang diisi lapis khusus.

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 punya tarif per satuan basis alokasinya, pada harga awal. Basisnya **berbeda antarpool**:
- pool 4 (listrik fasilitas): 150.000 × jumlah jam alat kedua zona (K-23a) × indeks inflasi × (1 + skenario energi);
- pool 5 (air dan utilitas): 1.000 × jumlah m²-bulan disewa kedua zona (K-21) × indeks inflasi;
- pool 6 (pemeliharaan peralatan): 60.000 × jumlah jam alat kedua zona × indeks inflasi.

Perlakuannya:
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk dasar akrual (K-66), dasar PPN masukan (K-81), dan utang lain-lain (K-92).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke zona menurut porsi basis pool asalnya: pool 4 dan 6 menurut jam alat zona, pool 5 menurut m²-bulan disewa zona. Tanpa faktor serap. Ia menambah overhead per zona (K-32 langkah 5).

Input: L2.E5.POOL_LISTRIK_TARIF, L2.E5.POOL_AIR_TARIF, L2.E5.POOL_PEML_ALAT_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4–6: bagian dasar saja) × porsi variabel pool itu (pool 1: 10%, pool 4: 40%, pool 5: 30%, pool 6: 20%). Sisanya bagian tetap. Pool lain tidak punya porsi variabel, jadi seluruhnya tetap.
Input: L2.E5.POOL_VAR_PCT.

**K-31 Okupansi normal dan beban kapasitas menganggur.** Faktor serap = okupansi total (K-21) ÷ okupansi normal (0,9), paling besar 1. Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Jumlah bagian tetap yang tidak terserap langsung menjadi "beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak dibebankan ke zona. Di masukan ini faktor serap 1 di Januari dan Maret (menganggur nol) dan sekitar 0,841 di Februari (menganggur sekitar 422,8 juta). Bila suatu pool tidak punya basis sama sekali, bagian variabel dan bagian terserapnya juga masuk beban ini; tidak terjadi di masukan ini.
Input: L2.E5.OKUPANSI_NORMAL.

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4–6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke zona menurut porsi basis zona itu terhadap jumlah basis kedua zona: jam orang atau jam alat (K-23a), m²-bulan disewa (K-21), atau luas tersedia (K-20).
5. Tambahkan bagian mengikuti kegiatan per zona (K-29a). Hasilnya overhead per zona.

Tidak ada alokasi bertahap antarpool. Lini pendukung tidak menerima alokasi pool.

**K-33 Upah langsung.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan upah juru parkir, THR, bonus, BPJS) × porsi biaya bersama dialokasikan ke zona menurut porsi jam orang zona terhadap jumlah jam orang kedua zona. Tidak terkena faktor serap. Lini pendukung tidak menerima upah langsung; upah juru parkir pun jatuh ke kedua zona lewat cara ini.

**K-34 Beban pokok per zona dan per lini.**
- Per zona = biaya bahan zona (K-27) + upah langsung zona (K-33) + energi langsung zona (K-28) + overhead zona (K-32).
- Per lini pendukung = nol (tanpa bahan dan tanpa energi).

Seluruh biaya operasi bulan itu menjadi beban pokok bulan itu. Persediaan hanya bahan perawatan.

**K-36 Varians biaya operasi.** Pada bulan BP varians nol.
Input: L2.E5.BIAYA_OPS_GL, L2.E5.PAKAI_GL, L2.E5.PDPT_GL (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok kedua zona + beban pokok lini pendukung (nol) + beban kapasitas menganggur (K-31) + varians (nol) + pos blok yang tidak dipakai (nol, K-17). Komisi agen (K-13) dan amortisasi insentif sewa (K-16a) **tidak** termasuk.

**K-38 Biaya operasi tunai engine.** Istilah ini dipakai di K-66, K-81, dan K-92. Isinya: pool 4 sampai 10, **termasuk** bagian mengikuti kegiatan pool 4–6 (K-29a), + energi langsung kedua zona (K-28). **Tidak** termasuk pool 1 sampai 3 (SDM dan penyusutan), upah langsung, pembelian bahan, dan komisi agen.

---

## F. Beban penjualan

**K-40† Pengiriman lapis umum.** m²-bulan disewa per kategori (kedua zona) × ongkos kirim per unit. Di OPS-56 ongkosnya kosong, jadi pos ini **nol**.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi lapis umum.** Pendapatan neto kategori (K-16) × persen komisi. Persennya sengaja kosong di OPS-56, jadi pos ini **nol**; komisi agen sewa dihitung dari nilai perjanjian di K-13. Mengisi keduanya membuat komisi terhitung dua kali.
Input: L1.8.KOMISI_PCT (kosong).

**K-42† Promosi.** Dasar promosi × indeks inflasi (dasar 120, 90, dan 140 juta). Kena PPN masukan dan masuk utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per kategori per bulan, tidak diindeks (di masukan hanya `penyewa kantor`, 8 juta di Februari). Kena PPN masukan dan masuk utang lain-lain, tidak masuk akrual.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman lapis umum (nol) + komisi lapis umum (nol) + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (di masukan hanya kendaraan operasional, Januari dan Februari) + beban kerugian piutang (K-90; boleh negatif) + komisi agen sewa ketiga kategori (K-13).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-operasi, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini satu departemen (`keuangan dan umum`) dan tujuh pos diisi: listrik dan air 6 juta, jasa profesional 45 juta, ATK 4 juta, TI 20 juta, telepon dan internet 5 juta, perjalanan 6 juta, perizinan 10 juta (jumlah dasar 96 juta). Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM (peralatan kantor).
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (60 juta × 25% = 15 juta per bulan). Tidak diindeks, dibayar tunai di bulan yang sama, tidak kena PPN, dan tidak masuk akrual maupun utang.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (petugas operasi gedung), TIDAK_LANGSUNG (teknisi dan pengawas), STAF_PABRIK (staf pengelola gedung), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus; jumlah khusus kosong di OPS-56, jadi 14, 20, 10, 8, dan 12 orang tetap sepanjang horizon. Pekerja harian dan juru parkir tidak dihitung per orang; biayanya mengikuti K-52. Jumlah orang **tidak** mengikuti kebutuhan staf (K-23a).
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (LANGSUNG 10%, TIDAK_LANGSUNG 5%, kelompok lain kosong).
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan upah juru parkir.** Hanya untuk kelompok LANGSUNG, di atas gaji bulanannya.
- Upah harian = jam orang zona yang berbasis upah JAM (K-23a; di masukan hanya `zona ritel`) × tarif jam harian (25.000).
- Upah juru parkir = jumlah kendaraan **ketiga** kategori, termasuk kendaraan penyewa kantor (volume parkir, K-23) × 250 per kendaraan. Dihitung apa pun basis upah zonanya.
- Jumlahnya × indeks upah × (1 + skenario upah).

Zona kantor berbasis BULANAN, jadi jam orangnya tidak menimbulkan upah harian. Tidak ada zona berbasis BORONG, jadi tarif borongan per m²-bulan kosong. Engine ini tidak punya biaya shift tambahan (K-22a), jadi angka ini sudah angka akhir yang masuk ke biaya SDM. Contoh Januari: 1.600 × 25.000 + 89.769,35 × 250 = 62.442.339.
Input: L2.E5.BASIS_UPAH (juga atribut di `anggota.csv`), L1.9.TARIF_JAM_HARIAN, L2.E5.TARIF_BORONG_Q (hanya parkir), L2.E5.TARIF_BORONG (kosong).

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok (dasar upah tanpa lembur). Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54† Bonus.** Sama dengan THR, memakai faktor bonus (2 untuk UMUM, 1 untuk kelompok lain) dan bulan bonus (di masukan: 12). Bulan bonus berada di luar horizon, jadi bonus hanya diakru dan utangnya bertambah setiap bulan tanpa pembayaran.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (JHT, JKK, JKM). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur, upah harian, dan upah juru parkir. Di masukan ini batas Kesehatan (12 juta) mengikat untuk STAF_PABRIK dan UMUM di semua bulan dan untuk JUAL mulai Februari; batas JP (10 juta) mengikat untuk STAF_PABRIK, JUAL, dan UMUM.
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan upah juru parkir bulan itu, hanya LANGSUNG) × hari gaji belum dibayar (4) ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor (12) ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas, tanpa beban. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian dan upah juru parkir (hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah langsung per zona (K-33), lalu ke beban pokok penjualan bulan itu;
- TIDAK_LANGSUNG ke pool 1 (K-29);
- STAF_PABRIK ke pool 2 (K-29);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60† Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil apa adanya dari register aset (saldo per 31 Des 2026), sama dengan saldo pembuka neraca untuk aset itu. Register ini berisi sarana gedung, kendaraan, dan peralatan; tanah dan bangunan **tidak** ada di sini, melainkan di properti investasi (K-16b).
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan. Di masukan ini chiller baru (tujuan PABRIK, umur 120 bulan, tanpa nilai sisa) dibelanjakan Januari (1,5 miliar) dan Februari (2 miliar) dan siap pakai Maret. Perolehan properti investasi (K-16b) **tidak** lewat jalur ini.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis, dihitung dari bulan perolehan. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (mekanikal elektrikal gedung, eskalator dan lift, chiller baru mulai Maret) ke pool 3 (K-29), lalu ke beban pokok lewat overhead per zona atau beban kapasitas menganggur;
- JUAL (kendaraan operasional) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan operasional dilepas Maret dengan hasil 230 juta; nilai bukunya akhir Februari 232,5 juta, jadi **rugi** 2,5 juta.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini genset sewa (tujuan **PABRIK**) mulai Februari, 35 juta per bulan untuk 24 bulan, diskonto 12% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai untuk seluruh 24 bulan.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka (pembayaran pertama tidak didiskonto). Aset hak guna awal sama besar (di masukan ini 750.953.739).
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa. Karena bertujuan PABRIK, penyusutannya masuk pool 3 (K-29).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak, dan berhenti saat saldo pembuka habis. Di masukan ini sisa masa kosong, jadi saldo pembuka 60 juta dibagi 12 bulan = 5 juta per bulan; pembayaran Januari 180 juta bermasa 12 bulan menambah 15 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL (kosong).

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, 14 pos K-45 + **biaya operasi tunai engine**, K-38) bulan itu × hari akrual (6) ÷ hari kalender. Akrual tanpa PPN.
Tidak masuk dasar akrual: pembelian bahan, komisi, promosi, listing, komisi agen sewa, kontribusi fit-out, perolehan properti, biaya bersama, dan semua biaya SDM. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68 Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas, nol). Bila kas itu di bawah kas minimum (5 miliar), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon 10 miliar − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Kas akhir = kas sebelum revolver + penarikan − pelunasan. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu; saldo pembuka nol). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Pada masukan ini kas selalu di atas kas minimum, jadi revolver tidak pernah ditarik dan bunganya nol.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL (kosong), L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan jasa ditagih atau sewa di muka diterima. Dasar per kategori = (pendapatan neto kategori (K-16) − sewa di muka yang diperhitungkan bulan itu (K-18) − selisih sewa garis lurus bulan itu (K-10b, bertanda) + sewa di muka yang diterima bulan itu (K-18)) × porsi kena PPN kategori itu. PPN keluaran = jumlah dasar ketiga kategori × tarif PPN (11%). Di masukan ini porsi kena PPN 1 untuk ketiganya. Selisih sewa yang negatif **menambah** dasar. Amortisasi insentif ikut mengurangi dasar karena sudah dikurangkan di K-16. Uang jaminan, termasuk yang dipotong, hasil pelepasan aset, dan pendapatan lain tidak masuk dasar.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan + dasar pembelian non-bahan + belanja modal (K-61) + perolehan properti investasi (K-16b).
- Pembelian bahan = jumlah nilai pembelian bahan perawatan gedung (K-26), yaitu nilai yang **dibeli**, bukan yang dipakai.
- Dasar pembelian non-bahan = 14 pos beban umum tunai (K-45) + biaya operasi tunai engine (K-38) + pengiriman lapis umum (nol) + promosi + listing + komisi agen sewa (K-13).

PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (0,95). Satu porsi berlaku untuk semua jenis pembelian.
Tidak masuk dasar PPN masukan: gaji, upah harian dan upah juru parkir, BPJS, kontribusi fit-out (K-16a), biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi biaya bersama, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset.

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (10 juta per bulan) − rugi fiskal awal tahun (kosong). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh (22%). Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari).
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL (kosong).

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (300 juta per bulan) dan pelunasan PPh 29 (300 juta di Maret) dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer (15, 16, 17 juta; saldo pembuka 14 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Jadi manfaat 1 juta setiap bulan. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86† PPh final.** Nol di OPS-56. Seluruh laba, termasuk dari sewa ruang, dikenai PPh badan tarif umum (K-83).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kategori = (pendapatan neto kategori bulan itu (K-16) − sewa di muka yang diperhitungkan bulan itu (K-18) − selisih sewa garis lurus bulan itu (K-10b, bertanda)) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. DSO 30 (anchor), 15 (lini), 20 (kantor); di Februari faktor hari anchor 30/28, di atas 1. Selisih sewa yang negatif **menambah** piutang. Sewa di muka yang **diterima** bulan itu tidak masuk piutang. Aset kontrak (K-19a) tidak dikurangkan. Saldo cadangan kerugian per kategori = saldo piutang × persen cadangan (0,2%, 1%, 0,5%). Beban kerugian piutang bulan itu = jumlah saldo cadangan akhir bulan itu − jumlah saldo cadangan akhir bulan lalu (negatif = pemulihan, terjadi di Februari); disajikan di beban penjualan (K-44) dan nonkas. Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per kategori.

**K-91† Utang usaha.** Saldo = pembelian bahan bulan itu (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan (30) ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain.** Saldo = dasar pembelian non-bahan (K-81; jadi termasuk pool 4 sampai 10, energi langsung, dan komisi agen sewa) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain (30) ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal, perolehan properti, dan kontribusi fit-out tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka lapis umum.** Uang muka pelanggan dan uang muka pemasok lapis umum kosong (nol) di masukan ini. Uang muka pelanggan yang hidup adalah sewa diterima di muka di engine (K-18).
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK (keduanya kosong).

**K-94† Persediaan di neraca.** Persediaan = saldo Rp bahan perawatan gedung (K-27). Tidak ada barang dalam proses, barang jadi, persediaan energi, dan cadangan penurunan nilai.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak, K-19a, + insentif sewa ditangguhkan, K-16a, + aset sewa garis lurus, K-10b) + piutang talangan (nol) + uang muka pemasok (nol) + biaya dibayar di muka + PPh final dibayar di muka (nol). Saldo PPN lebih bayar dan PPh badan lebih bayar **tidak** masuk sini (tetap bertanda di K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha + utang lain-lain + uang muka pelanggan lapis umum (nol) + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo bertanda, K-84) + saldo PPN (saldo bertanda, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (sewa diterima di muka, K-18, + uang jaminan penyewa, K-19).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba (rugi) pelepasan aset tetap (K-63) + uang jaminan penyewa yang dipotong (K-19) + input lain-lain, dikurangi beban provisi (K-67)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman (berjangka dan revolver) + bunga sewa − pendapatan bunga − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap di register (semua tujuan) + penyusutan aset hak guna. Properti investasi tidak disusutkan (K-16b). Amortisasi insentif sewa mengurangi pendapatan dan **tidak** ditambahkan kembali. Yang dipakai adalah **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang menjadi beban kapasitas menganggur. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap di register + aset dalam penyelesaian + aset hak guna + properti investasi (K-16b) + saldo pajak tangguhan neto (bertanda, K-85).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset tetap (K-63; rugi berarti ditambahkan)
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja (pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba)
  - − laba selisih kurs nonkas, − perubahan nilai wajar derivatif di laba rugi + kas derivatif (semuanya nol)

  Karena itu bunga, pajak, PPN atas pembelian (termasuk atas belanja modal dan perolehan properti), sewa di muka, uang jaminan penyewa, kontribusi fit-out, selisih sewa garis lurus (nonkas, lewat kenaikan aset modal kerja), dan pembayaran biaya dibayar di muka berada di operasi.
- **Investasi** = hasil pelepasan aset tetap − belanja modal − perolehan properti investasi (keduanya tanpa PPN).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen (dividen 2,5 miliar di Maret). Di bulan mulai sewa bunga nol, jadi seluruh pembayaran adalah pokok.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104 Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81 (tanpa pembelian bahan, belanja modal, dan perolehan properti).
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.
- OCI pengukuran kembali = − pengukuran kembali imbalan kerja; OCI lindung nilai nol.

---

## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel zona × kategori yang tidak punya isian (ritel × kantor, kantor × anchor, kantor × lini) bernilai nol.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS56.SEWA_EFEKTIF | Sewa efektif garis lurus per m² per bulan, per zona × kategori (K-10a) = tarif berlaku × (masa sewa − bulan bebas) ÷ masa sewa; **sebelum** potongan sewa; **bukan** tarif tagih. |
| L3.OPS56.TARIF_TAGIH | Tarif ditagih per m² per bulan (K-10b) = tarif berlaku × (1 − porsi luas dalam masa bebas sewa bulan itu); **tidak** diratakan dan **sebelum** potongan sewa. |
| L3.OPS56.TOR_TARIF | Tarif sewa bagi hasil omzet per kategori (K-15) = omzet × persen − sewa efektif zona ritel, minimal nol; hanya **kelebihan** di atas sewa pokok; belum dikali porsi luas bagi hasil. |
| L3.OPS56.M2_PERMINTAAN | Luas disewa menurut rencana per zona × kategori (K-21a) = diminta − tertunda − kosong; **sebelum** pembatasan kapasitas. |
| L2.E5.KAP_BULAN | Kapasitas per zona dalam m²-bulan (K-20) = luas sewa bersih − luas tidak dapat disewakan; **tidak** dikali jumlah hari. |
| L2.E5.TERJUAL | m²-bulan disewa per zona × kategori (K-21), sesudah pembatasan pro rata; **termasuk** luas dalam masa bebas sewa; **tidak** termasuk yang ditolak. |
| L2.E5.DITOLAK | Luas ditolak per zona × kategori (K-21) = permintaan − disewa; **tidak** termasuk luas tertunda dan kosong. |
| L2.E5.OKUPANSI_TOTAL | Jumlah disewa kedua zona ÷ jumlah kapasitas kedua zona (K-21); **bukan** rata-rata okupansi per zona. |
| L2.E5.PDPT_KOTOR | Pendapatan kotor sewa garis lurus per zona × kategori (K-10); **sebelum** potongan; **tidak** termasuk pendapatan pendukung; **bukan** nilai tagihan. |
| L2.E5.DISKON | Potongan sewa per zona × kategori (K-11); angka positif (pengurang pendapatan); **tidak** termasuk bulan bebas sewa dan amortisasi insentif. |
| L2.E5.PDPT_NETO | Pendapatan neto sewa per zona × kategori (K-14) = kotor − potongan; **tidak** termasuk pendapatan pendukung dan **tidak** dikurangi amortisasi insentif. |
| L2.E5.VOL_LAYANAN | Volume pendapatan pendukung per lini × kategori (K-23) dalam satuan lininya (m²-bulan, kWh, kendaraan, hari); dihitung dari luas **disewa**. |
| L2.E5.PDPT_LAYANAN | Pendapatan pendukung per lini × kategori (K-15) = volume × tarif; **tanpa** potongan, indeks, dan PPN. |
| L2.E5.PDPT_NETO_KANAL | Pendapatan neto per kategori (K-16) = sewa neto kedua zona + kelima lini pendukung − **amortisasi insentif**; **termasuk** selisih sewa garis lurus; **tidak** dikurangi komisi agen dan sewa di muka. |
| L2.E5.SELISIH_SEWA | Selisih sewa bulan itu per kategori (K-10b) = luas disewa × (sewa efektif − tarif tagih); bertanda, boleh negatif; **tidak** dikurangi potongan; sudah termasuk di pendapatan. |
| L2.E5.SALDO_SEWA_GL | **Saldo** aset sewa garis lurus per kategori (K-10b) = lalu + selisih bulan itu; **termasuk** saldo pembuka; **bukan** aset kontrak (K-19a). |
| L2.E5.INSENTIF_AMORT | Amortisasi kontribusi fit-out bulan itu per kategori (K-16a), mulai bulan pembayaran; mengurangi pendapatan; **tidak** termasuk saldo pembuka. |
| L2.E5.SALDO_INSENTIF | **Saldo** insentif sewa ditangguhkan per kategori (K-16a) = lalu + dibayar − amortisasi; **termasuk** saldo pembuka yang tidak bergerak. |
| L3.OPS56.MUKA_SEWA | Sewa **diterima** di muka bulan itu per kategori (K-18) = porsi × pendapatan **kotor** sewa garis lurus; **tidak** termasuk pendapatan pendukung; **tidak** dikurangi potongan; tanpa PPN. |
| L2.E5.DIAKUI_MUKA | Sewa di muka yang **diperhitungkan** bulan itu per kategori (K-18), mulai bulan penerimaan; **bukan** tambahan pendapatan; **tidak** termasuk saldo pembuka. |
| L2.E5.SALDO_MUKA | **Saldo** sewa diterima di muka per kategori (K-18) = lalu + diterima − diperhitungkan; **termasuk** saldo pembuka yang tidak bergerak; **tidak** termasuk uang jaminan. |
| L3.OPS56.DEPOSIT_MASUK | Uang jaminan **diterima** bulan itu per kategori (K-19 langkah 1); dasarnya **termasuk** luas perpanjangan. |
| L3.OPS56.DEPOSIT_KELUAR | Uang jaminan atas unit yang diserahkan kembali (K-19 langkah 2), **sebelum** dipecah menjadi dikembalikan dan dipotong; **tidak** termasuk unit yang diperpanjang. |
| L2.E5.SALDO_DEPOSIT | **Saldo** uang jaminan per kategori (K-19) = lalu + diterima − dikembalikan − dipotong; **tidak** termasuk sewa di muka. |
| L2.E5.SALDO_PROPERTI | **Saldo** properti investasi pada harga perolehan (K-16b) = lalu + perolehan; **tidak** disusutkan; **tidak** termasuk aset tetap di register. |
| L2.E5.ASET_KONTRAK | **Saldo** aset kontrak per kategori (K-19a) = pendapatan neto **sewa** × hari belum bernota ÷ hari kalender; **tidak** termasuk pendapatan pendukung dan PPN; tidak menumpuk dari bulan lalu. |
| L3.OPS56.KOMISI_AGEN | Komisi agen sewa per kategori (K-13) = persen × masa sewa × luas baru dan perpanjangan × sewa efektif; nilai **seluruh masa sewa**, dibebankan sekaligus; **bukan** komisi lapis umum. |
| L2.E5.UPAH_VARIABEL | Upah harian dan upah juru parkir (K-52) = (jam orang **zona ritel saja** × tarif jam + jumlah kendaraan × 250) × indeks upah; **tidak** termasuk gaji bulanan, lembur, THR, bonus, BPJS, dan jam orang zona kantor; engine tanpa biaya shift. |
| L2.E5.UPAH_T | Upah langsung per zona (K-33) = **seluruh** biaya SDM kelompok LANGSUNG × porsi jam orang zona; **termasuk** gaji, upah harian, juru parkir, THR, bonus, BPJS. |
| L2.E5.PAKAI_M | Pemakaian bahan perawatan (K-24) dalam satuan, **bukan** rupiah. |
| L2.E5.HARGA_RATA | Harga rata-rata tertimbang bahan (K-27) = (saldo Rp lalu + pembelian Rp) ÷ (stok lalu + jumlah dibeli); **bukan** harga beli bulan itu. |
| L2.E5.SALDO_BAHAN | **Saldo** Rp persediaan bahan (K-27) = lalu + pembelian − pemakaian. |
| L2.E5.ENERGI_T | Listrik dan air **penyewa** per zona (K-28), sesudah indeks inflasi; **tidak** termasuk listrik dan air area bersama (pool 4 dan 5). |
| L2.E5.POOL_AIR_GERAK | Pool air dan utilitas, **hanya** bagian mengikuti kegiatan (K-29a) = tarif × jumlah m²-bulan disewa kedua zona × indeks inflasi; **tidak** termasuk bagian dasar dan air penyewa. |
| L2.E5.FAKTOR_SERAP | Faktor serap (K-31) = okupansi total ÷ okupansi normal, paling besar 1; satu angka untuk kedua zona. |
| L2.E5.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap sepuluh pool (bagian dasar) yang tidak terserap; **tidak** termasuk bagian mengikuti kegiatan, upah langsung, dan energi langsung. |
| L2.E5.OVH_T | Overhead per zona (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, upah langsung, dan energi langsung. |
| L2.E5.HPP_T | Beban pokok per zona (K-34) = bahan perawatan + upah langsung + energi langsung + overhead; **tidak** termasuk beban kapasitas menganggur dan komisi agen. |
| L3.OPS56.BIAYA_OPS_GEDUNG | Biaya operasi gedung = pool 4 sampai 8 penuh (bagian dasar **dan** bagian mengikuti kegiatan, sebelum faktor serap) + energi langsung kedua zona + pemakaian Rp bahan perawatan; **tidak** termasuk pool 9 (mutu), pool 10 (asuransi), semua SDM, upah juru parkir, dan penyusutan; pos memo. |
| L3.OPS56.NOI_BULAN | NOI bulanan = pendapatan neto ketiga kategori (K-16) − biaya operasi gedung (pos di atas); jadi **belum** dikurangi SDM, asuransi, mutu, komisi agen, dan penyusutan; pos memo. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM operasi dan penyusutan dicatat di akun SDM dan penyusutan, bukan di akun beban pokok. Satu-satunya biaya yang lewat akun HPP adalah nilai bahan yang dipakai (K-27); nilai yang sama mengurangi akun persediaan. Beban kapasitas menganggur dicatat lagi di akunnya sendiri (IDLE) walau isinya sudah ada di akun sifat, tanpa akun lawan. Paket ini satu engine; tidak ada eliminasi.

Hubungan yang berlaku di TB setiap akhir bulan:
- jumlah semua akun neraca = nol (SALDO_LABA sudah memuat laba tahun berjalan);
- jumlah semua akun laba rugi, termasuk akun pajak = − laba bersih kumulatif sejak Januari (K-100) + saldo akun IDLE. IDLE adalah satu-satunya akun reklasifikasi di paket ini: ia mencatat ulang biaya yang sudah ada di akun sifat.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| PENJUALAN | pendapatan kotor sewa garis lurus, kedua zona dan ketiga kategori (K-10), **tanpa** pendapatan pendukung; **termasuk** selisih sewa garis lurus; kredit |
| K5_PDPT_LAYANAN | pendapatan kelima lini pendukung (K-15); kredit |
| POTONGAN, KLAIM | POTONGAN = potongan sewa (K-11) **+ amortisasi insentif sewa** (K-16a), debit; KLAIM nol |
| ENERGI | listrik dan air **penyewa** kedua zona (K-28); listrik dan air area bersama **tidak** di sini |
| K5_OPS_LISTRIK, K5_OPS_AIR, K5_OPS_PEML_ALAT | pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29a) |
| K5_OPS_PEML_BANG, K5_OPS_KEBERSIHAN, K5_OPS_MUTU, K5_OPS_ASURANSI | pool 7, 8, 9, 10 (K-29) |
| IDLE | beban kapasitas menganggur (K-31); hanya Februari yang berisi |
| VARIANS | nol |
| JUAL_KHUSUS | komisi agen sewa ketiga kategori (K-13) |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | kelima kelompok (K-51, K-53 sampai K-55); GAJI_POKOK memuat gaji bulanan termasuk tunjangan dan lembur |
| UPAH_HARIAN | upah harian dan upah juru parkir (K-52) |
| IMBALAN | K-57 |
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90); bisa kredit |
| KIRIM | nol (K-40) |
| KOMISI, PROMOSI, LISTING | KOMISI nol (K-41); K-42; K-43 |
| GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PERJALANAN, GA_PROFESIONAL, GA_IZIN, GA_TI | beban umum tunai yang diisi (K-45); tujuh akun GA lain nol |
| JASA_MANAJEMEN | alokasi biaya bersama (K-45) |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan aset tetap dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA | bunga kredit investasi (K-70; revolver nol); bunga sewa (K-64) |
| PDPT_BUNGA | input bulanan; kredit |
| LAIN_LAIN | input lain-lain **dan** uang jaminan penyewa yang dipotong (K-19); kredit |
| LABA_JUAL_ASET | laba (rugi) pelepasan aset tetap (K-63); di masukan ini rugi, jadi **debit** 2,5 juta di Maret |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 (manfaat = kredit) |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, semua akun K17_* | nol |
| HPP | nilai pemakaian bahan perawatan gedung kedua zona pada harga rata-rata (K-24, K-27); debit. Sama dengan pembelian bahan (K-26) dikurangi kenaikan saldo persediaan bahan. **Tidak** memuat upah, energi, overhead, dan beban kapasitas menganggur, jadi **bukan** beban pokok penjualan laporan (K-37); biaya itu ada di akun ENERGI, K5_OPS_*, SDM, dan penyusutan |
| KAPITALISASI_BUNGA | pengurang beban bunga: bunga pinjaman yang dikapitalisasi ke hak konsesi (K-17); bila berisi, kredit (ditulis negatif). **Nol** di paket ini, jadi BUNGA_BANK adalah seluruh bunga pinjaman |
| PPN_MASUK, PPH25 | akun aset tanpa saldo sendiri: jumlah PPN masukan (K-81) dan jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29); debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| K5_ASET_SEWA_GL, K5_INSENTIF_TANGGUH, K5_PROP_INV | saldo aset sewa garis lurus (K-10b), saldo insentif sewa ditangguhkan (K-16a), saldo properti investasi (K-16b); debit |
| UM_JUAL, K5_JAMINAN | − saldo sewa diterima di muka (K-18; uang muka lapis umum nol); − saldo uang jaminan penyewa (K-19) |
| SALDO_LABA | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit): KAS, PIUTANG (bruto), CKPN (kredit), PERS_BAHAN (K-27), K5_ASET_KONTRAK (K-19a), PREPAID, ASET_TETAP, AKUM (kredit), ADP, ROU, ASET_PAJAK_TANGGUHAN (bertanda), UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_GAJI, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI |
| UM_BELI, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, UTANG_PPH_FINAL, K5_UTANG_PUNGUT | nol |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** tarif neto, pendapatan, biaya, dan margin per m²-bulan (tersedia dan disewa) per zona; porsi permintaan ditolak; bagian variabel beban pokok; kebutuhan staf dan jam orang tersedia; cek kapasitas, jam orang, sewa di muka, uang jaminan, mutasi bahan, dan alokasi. Margin per zona tidak memuat pendapatan pendukung.

**Memo lapis khusus:** retensi (luas diperpanjang ÷ luas habis sewa); reversi sewa (tarif baru ÷ tarif lama − 1; pasangan zona × kategori yang tidak ada menghasilkan −100% dan tidak bermakna); sewa efektif dibanding tarif acuan (bukan cek yang harus nol); okupansi atrium; biaya operasi, NOI, dan pendapatan pendukung (parkir + area promosi) per m² luas tersedia; pendapatan per m² disewa; rasio pemulihan biaya ((service charge + pemulihan utilitas) ÷ biaya operasi gedung); tingkat kapitalisasi tersirat (NOI bulanan × 12 ÷ saldo properti investasi); penyusutan operasi (pool 3); dan penjumlah ulang pendapatan sewa, service charge, pemulihan utilitas, bagi hasil omzet, parkir dan area promosi, beban gedung, uang jaminan, sewa di muka, dan piutang bruto. Penjumlah ulang yang berlabel insentif sewa ditangguhkan memuat saldo properti investasi **dan** saldo insentif. Penjumlah ulang pendapatan sewa tidak dikurangi amortisasi insentif.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: luas menurut daftar unit, okupansi akhir bulan, batas minimum sewa zona, kWh menurut meter unit dan menurut tagihan pemasok, dan luas penyewa menunggak.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.OPS56.NLA_DAFTAR, L3.OPS56.OKUPANSI_AKHIR, L3.OPS56.BATAS_ZONA, L3.OPS56.KWH_METER, L3.OPS56.KWH_PEMASOK_LISTRIK, L3.OPS56.M2_MENUNGGAK, dan pembanding beban pokok di K-36.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E5` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| zona `t` | E5 | `zona ritel`, `zona kantor`; atribut `L2.E5.BASIS_UPAH` = `JAM`, `BULANAN` | "tipe" di engine; K-20 sampai K-34 |
| kategori penyewa `c` | E5 | `penyewa anchor`, `penyewa lini`, `penyewa kantor` | "kanal" di lapis umum; K-10 sampai K-21, K-43, K-80, K-90 |
| lini pendukung `q` | E5 | `service charge`, `pemulihan utilitas`, `sewa bagi hasil omzet`, `parkir`, `area promosi` | K-15, K-23 |
| bahan `m` | E5 | `bahan perawatan gedung` | K-24 sampai K-27 |
| energi `j` | E5 | `listrik`, `air` | K-28 |
| pool `g` | E5 | `SDM tidak langsung`, `staf operasi`, `penyusutan aset operasi`, `listrik fasilitas`, `air dan utilitas`, `pemeliharaan peralatan`, `pemeliharaan bangunan`, `kebersihan dan keamanan`, `keselamatan dan mutu`, `asuransi operasi` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 sampai K-32 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50; dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | `mekanikal elektrikal gedung`, `eskalator dan lift`, `chiller baru` (ketiganya `PABRIK`; yang terakhir belanja Jan dan Feb, siap Maret), `kendaraan operasional` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `genset sewa`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 (sebagai **penyewa**, bukan pemberi sewa) |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E5.UNIT_TIPE, L2.E5.KANAL, L2.E5.LAYANAN, L2.E5.BAHAN, L2.E5.JENIS_ENERGI, L2.E5.POOL (lewat `anggota.csv` lingkup E5); L3.OPS56.UNIT_TIPE, L3.OPS56.KANAL, L3.OPS56.LAYANAN, L3.OPS56.BAHAN, L3.OPS56.JENIS_ENERGI (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Nama kedua zona, kelima lini pendukung, `bahan perawatan gedung`, `listrik`, dan `air` dirujuk langsung oleh lapis khusus (K-15, K-23, K-24, K-28), jadi harus persis. Nama kategori penyewa tidak dirujuk.
- Urutan pool menentukan isi dan basis alokasinya (K-29).
- Tidak semua pasangan zona × kategori hidup: hanya ritel × anchor, ritel × lini, dan kantor × kantor. Pasangan lain tidak punya isian luas dan tarif, jadi semua angkanya nol.
- Dimensi perjanjian konsesi dan judul konten tidak diberi anggota (K-17).
- Isian teks lain: status `BP`; basis upah; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol): hari jual (K-20), jumlah permintaan dan kapasitas per zona (K-21), jumlah m²-bulan disewa zona ritel (area promosi, K-23), stok lalu + jumlah dibeli (K-27), jumlah jam alat serta jumlah disewa kedua zona (K-29a), jumlah basis tiap pool (K-32), dan pembagi semua memo. Pada masukan ini semuanya tidak nol, kecuali tarif lama pada pasangan zona × kategori yang tidak hidup (hanya memo reversi sewa, O.3).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan): masa sewa penyewa per kategori (K-10a), okupansi normal (K-31), jumlah jam orang kedua zona (K-33), hari kalender, umur aset, dan masa sewa genset (K-62, K-64). Pada masukan ini semuanya tidak nol. Masa insentif (= masa sewa) dan bulan sewa dibayar di muka wajib diisi pada bulan ada pembayaran atau penerimaan (K-16a, K-18); ketiga kategori terisi.
