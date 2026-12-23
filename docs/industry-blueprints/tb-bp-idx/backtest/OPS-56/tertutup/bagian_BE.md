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

