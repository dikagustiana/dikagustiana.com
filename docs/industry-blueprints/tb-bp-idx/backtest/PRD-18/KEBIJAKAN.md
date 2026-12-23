# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-18 (cat dan kimia formulasi)

Paket: lapis 1 umum, engine E2 (manufaktur pesanan dengan resep, rute stasiun, shift cadangan, dan tarif pool mengikuti kegiatan), lapis khusus PRD-18.
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03; kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, dan untuk yang bertanda itu jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus engine E2 dan PRD-18. Semua bulan uji berstatus BP; angka masukan diambil apa adanya dari `masukan/`.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan produk adalah liter; satuan bahan adalah kg, kecuali kaleng dan kemasan (buah); liter, kg, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga pesanan beli bahan, ongkos angkut, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians produksi dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), semua pool overhead pabrik tunai dasar (K-29), tarif pool mengikuti kegiatan (K-29a), dan harga energi proses (K-28).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian dan tarif borongan (K-52, K-33), dan biaya per shift tambahan (K-22a).
- Tidak diindeks (nilai nominal bulan itu): harga jual, harga pesanan beli dan ongkos angkut bahan (K-26), ongkos kirim per liter, listing, harga bersih afal (K-15), sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume jual, dan lewat itu rencana produksi dan pengiriman (SKEN_VOL); harga jual daftar (SKEN_HARGA); harga bahan sesudah harga landed (SKEN_BAHAN); harga energi proses serta bagian dasar dan bagian mengikuti kegiatan pool listrik pabrik (SKEN_ENERGI); dasar upah bulanan, upah variabel per jam dan borongan, dan biaya shift tambahan (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E2.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS (semuanya kosong di PRD-18).

---

## B. Penjualan dan pendapatan

**K-10 Pengakuan pendapatan.** Pendapatan diakui pada bulan barang dikirim ke pelanggan (kendali beralih saat penyerahan). Tidak ada pendapatan diterima di muka, konsinyasi, atau penjualan internal. Volume jual per produk × kanal (liter) = input volume × (1 + skenario volume). Harga daftar per produk × kanal (Rp per liter, tanpa PPN) × (1 + skenario harga). Pendapatan kotor = volume jual × harga daftar sesudah skenario. Kombinasi produk × kanal yang volumenya kosong tidak menghasilkan pendapatan. Harga jual tidak punya input lapis khusus; diisi langsung di engine.
Input: L2.E2.VOL_JUAL, L2.E2.HARGA.

**K-11 Potongan dagang.** Potongan dagang dipotong di faktur sebagai persen dari pendapatan kotor. Persennya ditetapkan per kanal dan berlaku sama untuk semua produk di kanal itu. Potongan mengurangi pendapatan, dasar piutang, dan dasar PPN.
Input: L3.PRD18.DISKON_KANAL (mengisi persen potongan engine; jangan mengisi L2.E2.DISKON_PCT).

**K-12 Klaim pelanggan.** Klaim = pendapatan kotor × persen klaim produk × kanal itu. Klaim mengurangi pendapatan dan dasar PPN pada bulan penjualan.
Input: L2.E2.KLAIM_PCT.

**K-13 Retur penjualan.** Retur diestimasi pada bulan penjualan sebesar (pendapatan kotor − potongan dagang) × persen retur produk × kanal itu, dan mengurangi pendapatan serta dasar PPN bulan itu. Klaim **tidak** mengurangi dasar retur. Barang retur tidak kembali ke persediaan dan tidak mengurangi beban pokok: beban pokok dihitung dari volume yang dikirim (K-35). Paket ini tidak punya biaya tarik dan musnah retur (K-44).
Input: L3.PRD18.RETUR_KANAL (mengisi L2.E2.RETUR_PCT; jangan mengisi L2.E2.RETUR_PCT).

**K-14 Pendapatan neto.** Pendapatan neto per produk × kanal = kotor − potongan − klaim − retur. Pendapatan neto inilah dasar piutang (K-90), PPN keluaran (K-80), dan komisi (K-41).

**K-15 Penjualan afal (reject terjual).** Unit reject dan susut produk bulan itu = unit input produksi (K-21) − produksi bagus (K-23). Sebagian (porsi afal terjual produk itu) dijual dengan harga bersih afal per liter. Hasilnya diakui sebagai pendapatan "Penjualan produk sampingan dan produk KW" pada bulan yang sama, dianggap tunai (tanpa piutang), dan dikenai PPN keluaran penuh pada tarif umum (porsi kena PPN kanal tidak berlaku). Harga afal tidak diindeks dan tidak terkena skenario. Biaya afal tidak dipisah: seluruh biaya produksi dibebankan ke liter bagus.
Input: L3.PRD18.AFAL_JUAL_PCT (mengisi L2.E2.GRADE2_PCT), L3.PRD18.NRV_AFAL (mengisi L2.E2.NRV_GRADE2).

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal + penjualan afal (K-15). Tidak ada kanal internal, jadi eliminasi nol.
Input: L2.E2.PORSI_INTERNAL (kosong).

**K-17 Blok engine yang netral di paket ini.** Liabilitas rabat dan retur terutang (bruto) beserta tagihan brutonya, aset hak pengembalian barang, garansi, royalti, PPnBM, cukai dan pita, PPN berbasis harga eceran, cadangan nilai bersih terealisasi, cadangan persediaan usang, kapitalisasi dan amortisasi biaya pengembangan, beban penjualan khusus engine, dan tarif borongan per produk: semua inputnya kosong, sehingga semuanya nol dan tidak memengaruhi laporan. Bila salah satu diisi, perlakuannya tidak diuraikan di dokumen ini.
Input: L2.E2.HARI_LIAB_DISKON, L2.E2.HARI_LIAB_RETUR, L2.E2.HAK_KEMBALI_PCT, L2.E2.GARANSI_PCT, L2.E2.GARANSI_UNIT, L2.E2.GARANSI_PAKAI_PCT, L2.E2.ROYALTI_PCT, L2.E2.ROYALTI_MIN, L2.E2.HARI_BAYAR_ROYALTI, L2.E2.PPNBM_TARIF, L2.E2.HARI_SETOR_PPNBM, L2.E2.PUNGUT_TARIF, L2.E2.PUNGUT_PAJAK_PCT, L2.E2.PUNGUT_PORSI_KELUAR, L2.E2.PUNGUT_RUSAK_PCT, L2.E2.PUNGUT_DIO_PITA, L2.E2.PUNGUT_TUNDA_PCT, L2.E2.PUNGUT_HARI_TUNDA, L2.E2.PUNGUT_JAMINAN_PCT, L2.E2.PUNGUT_REFUND_PCT, L2.E2.PPN_HT_HJE, L2.E2.PPN_HT_TARIF, L2.E2.CAD_NRV_UNIT, L2.E2.USANG_BAHAN_PCT, L2.E2.USANG_JADI_PCT, L2.E2.PORSI_KAPITAL, L2.E2.MASA_AMORT_PENGEMBANGAN, L2.E2.SISA_MASA_PENGEMBANGAN_AWAL, L2.E2.BEBAN_JUAL_LAIN, L2.E2.TARIF_BORONG_PRODUK.

---

## C. Kapasitas, rute, dan rencana produksi

**K-20 Jam tersedia.** Jam mesin tersedia per stasiun (shift dasar) = hari kerja × jumlah shift × jam efektif per shift × jumlah lini × (1 − persen henti, K-20a). Kapasitas per jam per lini dan operator per lini hanya dipakai cek kapasitas (memo) dan tidak memengaruhi laporan.
Input: L3.PRD18.LINI_L3 (mengisi L2.E2.LINI), L3.PRD18.SHIFT_L3 (mengisi L2.E2.SHIFT), L3.PRD18.JAM_SHIFT_L3 (mengisi L2.E2.JAM_SHIFT), L3.PRD18.KAP_JAM_L3 (mengisi L2.E2.KAP_JAM), L3.PRD18.ORANG_LINI (mengisi L2.E2.ORANG_PER_LINI). Jangan mengisi sel engine yang diisi lapis khusus.

**K-20a Persen henti.** Persen henti per stasiun = persen henti lain + (jam setup per penggantian × jumlah penggantian per bulan) ÷ jam kerja kotor. Jam kerja kotor = hari kerja × jumlah shift × jam efektif per shift × jumlah lini (tanpa dikurangi henti, supaya tidak berputar). Bila jam kerja kotor nol, persen henti = persen henti lain saja.
Input: L3.PRD18.HENTI_LAIN_PCT, L3.PRD18.SETUP_JAM, L3.PRD18.SETUP_KALI (hasilnya mengisi L2.E2.HENTI_PCT).

**K-21 Rute produk, alur unit antarstasiun, dan reject.** Stasiun diurutkan dari hulu ke hilir menurut urutan anggota (P). Pasangan produk × stasiun yang diberi penanda "tidak lewat" = YA tidak dilewati produk itu; semua pasangan lain dilewati. Persen reject dan susut volume suatu stasiun adalah persen dari liter yang **masuk** stasiun itu; reject yang diisi di stasiun yang tidak dilewati diabaikan.
- Liter masuk stasiun yang dilewati = produksi bagus (K-23) ÷ hasil kali (1 − reject) semua stasiun yang **dilewati** produk itu, mulai dari stasiun ini sampai stasiun terakhir.
- Liter masuk dan liter keluar stasiun yang tidak dilewati = nol.
- Liter keluar stasiun = liter masuk × (1 − reject stasiun itu). Liter keluar stasiun terakhir yang dilewati = produksi bagus.
- **Unit input produksi** produk = produksi bagus ÷ hasil kali (1 − reject) semua stasiun yang dilewati produk itu. (Sama dengan liter masuk stasiun pertama, karena stasiun pertama dilewati semua produk.)

Input: L2.E2.TIDAK_LEWAT, L3.PRD18.REJECT_STASIUN (mengisi L2.E2.REJECT_PCT).

**K-22 Jam mesin, jam orang, utilisasi.**
- Jam mesin per liter masuk di stasiun **dispersi dan penggilingan** = jam giling per batch × (1 + porsi jam giling ulang) ÷ liter teoretis per batch (nol bila liter per batch nol). Ini berlaku apa pun golongan stasiun dispersi.
- Jam mesin per liter masuk di stasiun lain yang bergolongan LAIN = isian jam mesin per unit masuk stasiun lain. Stasiun selain dispersi yang tidak bergolongan LAIN tidak punya jam mesin.
- Jam mesin per stasiun = jumlah atas produk dari liter masuk stasiun (K-21) × jam mesin per liter masuk. Jam orang per stasiun dihitung dengan cara yang sama memakai jam orang per liter masuk. Jam mesin dan jam orang **per produk** = jumlah atas semua stasiun.
- Utilisasi stasiun = jam mesin ÷ jam tersedia shift dasar (K-20); nol bila jam tersedia nol. Shift tambahan (K-22a) **tidak** menambah penyebut ini. Utilisasi penentu = utilisasi tertinggi di antara stasiun.

Input: L3.PRD18.JAM_GILING_BATCH, L3.PRD18.ULANG_GILING_PCT, L3.PRD18.LITER_BATCH (ketiganya mengisi jam mesin dispersi), L3.PRD18.JAM_MESIN_LAIN, L3.PRD18.GRUP_STASIUN (mengisi jam mesin stasiun bergolongan LAIN), L3.PRD18.JAM_ORANG_STD (mengisi L2.E2.JAM_ORANG_UNIT). Jangan mengisi L2.E2.JAM_MESIN_UNIT.

**K-22a Shift tambahan (cadangan).** Stasiun yang punya shift cadangan dapat membuka shift tambahan bila jam mesin melebihi jam tersedia shift dasar.
- Jam per shift tambahan = hari kerja × jam efektif per shift × jumlah lini × (1 − persen henti).
- Kekurangan jam = maks(0; jam mesin − jam tersedia shift dasar).
- Shift dibuka = min(shift cadangan; kekurangan jam ÷ jam per shift, **dibulatkan ke atas** ke bilangan bulat). Nol bila shift cadangan kosong atau jam per shift nol.
- Biaya shift = shift dibuka × biaya per shift tambahan per bulan × indeks upah × (1 + skenario upah).

Biaya shift adalah bagian upah harian kelompok LANGSUNG (K-52), sehingga masuk biaya SDM LANGSUNG, utang gaji, dan upah langsung per produk (K-33). Shift dibuka tidak mengubah utilisasi (K-22) maupun faktor serap (K-31); jam efektif termasuk shift tambahan hanya dipakai cek kapasitas.
Input: L2.E2.SHIFT_CADANGAN, L2.E2.BIAYA_SHIFT_DASAR.

**K-23 Rencana barang jadi.** Target stok akhir barang jadi (liter) = volume jual produk (semua kanal, sesudah skenario) **bulan berikut** (K-03) × hari stok barang jadi ÷ hari kalender **bulan itu**. Liter dihapus (usang atau rusak di gudang) = stok barang jadi awal bulan × persen hapus. Produksi bagus = maks(0; volume jual + target stok akhir + liter dihapus − stok awal). Stok akhir = stok awal + produksi bagus − volume jual − liter dihapus.
Input: L3.PRD18.HARI_FG (mengisi L2.E2.DIO_JADI), L3.PRD18.HAPUS_PCT (mengisi L2.E2.PENGHAPUSAN_PCT).
Saldo awal: L2.E2.STOK_JADI_UNIT.

---

## D. Bahan

**K-24 Resep per liter dari kartu formula.** Satuan bahan adalah kg, kecuali kaleng dan kemasan (buah). Resep per liter menurut kelompok bahan:
- **FORMULA** (titanium dioksida, pigmen dan ekstender, resin dan binder, pelarut dan air, aditif): kg bahan per batch ÷ liter teoretis per batch;
- **AKTIF** (bahan aktif kimia): kg bahan per batch × (1 + kelebihan bahan aktif produk itu) ÷ liter teoretis per batch;
- **TINTER**: tinter per liter diisi langsung per produk;
- **KEMASAN**: kemasan per liter (termasuk sisa) diisi langsung per produk.

Bila liter per batch nol, resep FORMULA dan AKTIF nol. Bahan yang takarannya kosong untuk suatu produk tidak dipakai produk itu.
Input: L3.PRD18.TAKARAN_BATCH, L3.PRD18.LITER_BATCH, L3.PRD18.KELEBIHAN_AKTIF, L3.PRD18.TINTER_L, L3.PRD18.KEMASAN_L, L3.PRD18.KELOMPOK_BAHAN (keempat resep mengisi L2.E2.RESEP; jangan mengisi L2.E2.RESEP).

**K-25 Pemakaian bahan menurut basis pakai.** Setiap bahan punya basis pakai:
- **MASUK** (bahan formula dan bahan aktif): unit input produksi (K-21) × resep × (1 − porsi rework produk). Porsi rework mengurangi **semua** bahan berbasis MASUK, termasuk bahan aktif.
- **PROSES** (tinter): jumlah liter **keluar** stasiun yang bertanda titik pakai bahan proses (let-down dan tinting) × resep. Rework tidak mengurangi bahan proses. Produk yang tidak melewati stasiun titik pakai memakai nol.
- **BAGUS** (kaleng dan kemasan): produksi bagus × resep. Reject dan rework tidak mengubahnya.
- Bahan yang basis pakainya kosong atau selain tiga nilai itu diperlakukan seperti MASUK.

Pemakaian rencana = pemakaian standar di atas × (1 + selisih pemakaian bahan itu). Pemakaian per bahan = jumlah pemakaian rencana semua produk.
Input: L2.E2.BASIS_PAKAI, L2.E2.STASIUN_PROSES, L3.PRD18.REWORK_L3 (mengisi L2.E2.REWORK_PCT), L3.PRD18.SELISIH_PAKAI_STD (mengisi L2.E2.SELISIH_PAKAI).

**K-26 Harga bahan dan pembelian.** Harga landed per kg diterima = (harga pesanan beli × (1 − porsi lot ditolak atau dipotong) + ongkos angkut masuk per kg) ÷ (1 − susut terima). Bila susut terima 100%, harga landed nol. Harga bahan = (harga landed + harga USD × kurs) × (1 + skenario bahan). Harga ini tanpa PPN dan tidak diindeks inflasi; perubahan harga pesanan beli berlaku mulai bulan diisi.
Target stok akhir bahan (kg) = pemakaian bahan **bulan berikut** (K-03) × hari stok bahan ÷ hari kalender bulan itu. Pembelian (kg) = maks(0; pemakaian + target stok akhir − stok awal). Pembelian (Rp) = pembelian kg × harga bahan.
Input: L3.PRD18.HARGA_PO, L3.PRD18.POTONGAN_LOT, L3.PRD18.ONGKOS_ANGKUT, L3.PRD18.SUSUT_TERIMA (keempatnya mengisi L2.E2.HARGA_LOKAL), L2.E2.HARGA_USD (kosong), L1.1.KURS, L3.PRD18.HARI_STOK (mengisi L2.E2.DIO_BAHAN).

**K-27 Metode biaya bahan: rata-rata tertimbang bulanan.** Harga rata-rata bulan itu = (saldo Rp awal + pembelian Rp) ÷ (stok kg awal + pembelian kg); nol bila penyebutnya nol. Pemakaian Rp = pemakaian kg × harga rata-rata. Saldo akhir Rp = saldo awal + pembelian − pemakaian. Stok akhir kg = stok awal + pembelian − pemakaian. Biaya bahan per produk = jumlah atas bahan dari pemakaian rencana produk itu × harga rata-rata bahan.
Saldo awal: L2.E2.STOK_UNIT, L2.E2.SALDO_BAHAN.

**K-28 Energi proses.** Energi dibebankan langsung ke produk sebagai biaya variabel, tidak lewat pool: liter **keluar** stasiun × pemakaian energi per liter keluar × harga energi × indeks inflasi × (1 + skenario energi), dijumlah atas stasiun dan jenis energi (listrik dan uap).
Input: L3.PRD18.ENERGI_STD (mengisi L2.E2.ENERGI_UNIT), L3.PRD18.HARGA_ENERGI_L3 (mengisi L2.E2.HARGA_ENERGI).

---

## E. Upah langsung dan overhead pabrik

**K-29 Pool overhead pabrik.** Ada sepuluh pool, dengan nilai, sifat, dan basis alokasi berikut:

| No | Pool | Nilai pool | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × porsi bersama | SEMI | jam orang |
| 2 | staf pabrik | Biaya SDM kelompok STAF_PABRIK × porsi bersama | TETAP | jam orang |
| 3 | penyusutan pabrik | (Penyusutan aset tetap bertujuan PABRIK + penyusutan aset hak guna bertujuan PABRIK) × porsi bersama | TETAP | jam mesin |
| 4 | listrik pabrik | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam mesin |
| 5 | air dan utilitas | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 6 | pemeliharaan mesin | Bagian dasar: dasar × indeks inflasi | SEMI | jam mesin |
| 7 | pemeliharaan bangunan | Dasar × indeks inflasi | TETAP | luas per produk |
| 8 | rumah tangga pabrik | Dasar × indeks inflasi | TETAP | jam orang |
| 9 | mutu dan sanitasi | Dasar × indeks inflasi | TETAP | produksi bagus (liter) |
| 10 | asuransi pabrik | Dasar × indeks inflasi | TETAP | jam mesin |

Basis per produk: jam orang dan jam mesin per produk (K-22), produksi bagus (K-23), luas area per produk (isian). Porsi biaya bersama **wajib 1** (paket satu engine; kosong berarti nol). Tidak ada kapitalisasi biaya pengembangan (K-17). Pool 4 sampai 10 adalah **pool tunai**: jumlahnya, termasuk bagian mengikuti kegiatan (K-29a), masuk akrual (K-66), dasar PPN masukan (K-81), dan utang lain-lain (K-92).
Input: L2.E2.POOL_LISTRIK_DASAR, L2.E2.POOL_AIR_DASAR, L2.E2.POOL_PEML_MESIN_DASAR, L2.E2.POOL_PEML_BANG_DASAR, L2.E2.POOL_RT_PABRIK_DASAR, L2.E2.POOL_MUTU_DASAR, L2.E2.POOL_ASURANSI_PABRIK_DASAR, L2.E2.LUAS_PRODUK, L2.E2.PORSI_BERSAMA.

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 6 boleh punya tarif per jam mesin pada harga Desember 2026:
- listrik pabrik: tarif × jumlah jam mesin semua produk × indeks inflasi × (1 + skenario energi);
- air dan utilitas, pemeliharaan mesin: tarif × jumlah jam mesin semua produk × indeks inflasi.

Bagian ini seluruhnya variabel. Ia **tidak** masuk nilai pool di K-29, tidak dipecah variabel dan tetap (K-30), tidak terkena faktor serap (K-31), dan tidak pernah menjadi beban kapasitas menganggur. Ia dibagi langsung ke produk menurut porsi jam mesin produk terhadap jumlah jam mesin semua produk (nol bila jumlah jam mesin nol), lalu ditambahkan ke overhead per produk (K-32).
Input: L2.E2.POOL_LISTRIK_TARIF, L2.E2.POOL_AIR_TARIF, L2.E2.POOL_PEML_MESIN_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (K-29) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L3.PRD18.POOL_VAR_L3 (mengisi L2.E2.POOL_VAR_PCT).

**K-31 Kapasitas normal dan beban kapasitas menganggur (PSAK 202).** Faktor serap = min(1; utilisasi penentu (K-22) ÷ utilisasi kapasitas normal). Bagian tetap yang diserap produk = bagian tetap × faktor serap. Bagian tetap yang tidak terserap dibebankan langsung sebagai "Beban kapasitas menganggur" di beban pokok bulan itu, tidak masuk persediaan. Bila utilisasi di atas normal, overhead tetap tidak diserap lebih dari 100%. Selain itu, pool yang jumlah basisnya atas semua produk nol tidak bisa dialokasikan: bagian variabel dan bagian tetap terserapnya ikut dibebankan sebagai beban kapasitas menganggur.
Input: L3.PRD18.UTIL_NORMAL (mengisi L2.E2.KAP_NORMAL).

**K-32 Urutan dan cara alokasi overhead.**
1. Hitung nilai sepuluh pool (K-29).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke produk menurut porsi basis produk itu terhadap jumlah basis semua produk.
5. Tambahkan bagian mengikuti kegiatan per produk (K-29a). Hasilnya **overhead per produk**.

Tidak ada alokasi bertahap antarpool. Energi proses dan upah langsung tidak masuk pool.

**K-33 Upah langsung per produk.** Biaya SDM kelompok LANGSUNG (K-58) × porsi bersama seluruhnya masuk biaya produk dan tidak terkena faktor serap. Pembebanannya ke produk:
- **upah variabel** ditelusuri langsung: (jam orang produk di stasiun berbasis JAM × tarif jam harian + liter keluar produk di stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah). Bila tarif borongan per produk diisi, tarif itu menggantikan tarif stasiun untuk produk tersebut (kosong di paket ini);
- **biaya shift tambahan** (K-22a) per stasiun dibagi ke produk menurut porsi jam mesin produk di stasiun itu terhadap jam mesin stasiun (nol bila jam mesin stasiun nol);
- **sisanya**, yaitu biaya SDM LANGSUNG × porsi bersama − (upah variabel semua produk + biaya shift semua stasiun), yang berisi gaji bulanan, THR, bonus, dan BPJS kelompok LANGSUNG, dialokasikan menurut porsi jam orang produk (semua stasiun) terhadap jumlah jam orang semua produk.

Stasiun berbasis BULANAN tidak menimbulkan upah variabel; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG. Upah staf pabrik dan pekerja tidak langsung masuk pool, bukan upah langsung.
Input: L3.PRD18.BASIS_UPAH_L3 (mengisi L2.E2.BASIS_UPAH), L3.PRD18.TARIF_BORONG_L3 (mengisi L2.E2.TARIF_BORONG), L1.9.TARIF_JAM_HARIAN. L2.E2.HC_HARIAN hanya dipakai cek jumlah operator (memo).

**K-34 Biaya produksi dan barang dalam proses.** Biaya produksi produk bulan itu = biaya bahan (K-27) + upah langsung (K-33) + energi proses (K-28) + overhead per produk (K-32). Upah langsung, energi proses, dan overhead per produk bersama-sama disebut **biaya konversi** (dipakai untuk akun TB `BIAYA_DISERAP`, bagian O). Saldo akhir barang dalam proses (Rp) = biaya produksi bulan itu × hari barang dalam proses produk ÷ hari kalender bulan itu. WIP tidak dilacak dalam liter. Biaya selesai (pindah ke barang jadi) = biaya produksi + WIP awal − WIP akhir − varians produk (nol, K-36).
Input: L3.PRD18.HARI_BDP (mengisi L2.E2.HARI_WIP).
Saldo awal: L2.E2.SALDO_WIP.

**K-35 Barang jadi: rata-rata tertimbang bulanan.** Biaya per liter = (saldo barang jadi awal Rp + biaya selesai) ÷ (stok barang jadi awal liter + produksi bagus); nol bila penyebutnya nol. Beban pokok produk = volume jual (dikirim, semua kanal) × biaya per liter. Barang jadi dihapus = liter dihapus (K-23) × biaya per liter, dibebankan ke "Beban pokok – afkir dan kedaluwarsa". Saldo akhir = saldo awal + biaya selesai − beban pokok − barang dihapus.
Saldo awal: L2.E2.SALDO_JADI.

**K-36 Varians produksi.** Pada bulan BP varians nol. Varians hanya timbul di bulan aktual sebagai biaya produksi menurut GL dikurangi jumlah biaya produksi menurut kartu biaya, dan dibagi ke produk menurut porsi biaya produksi.
Input: L2.E2.COGM_GL, L2.E2.COGM_KARTU, L2.E2.PAKAI_GL (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Jumlah beban pokok semua produk (K-35) + beban kapasitas menganggur (K-31) + barang jadi dihapus (K-35) + varians (nol) + blok netral K-17 (nol). Energi, upah langsung, dan overhead terserap masuk beban pokok hanya lewat biaya per liter, sehingga sebagian tertahan di WIP dan barang jadi.

**K-38 Aliran engine ke lapis umum.** Paket hanya punya satu engine, sehingga tidak ada penjualan internal, biaya bersama antar-engine, atau eliminasi. Yang dikirim engine ke lapis umum: pendapatan neto per kanal dan unit terjual per kanal (piutang, PPN keluaran, komisi, pengiriman); penjualan afal (pendapatan tunai ber-PPN); beban pokok (K-37); pembelian bahan Rp (PPN masukan, utang usaha bahan); saldo persediaan = bahan + WIP + barang jadi (K-94); upah variabel + biaya shift sebagai upah harian kelompok LANGSUNG (K-52); pool tunai + energi proses sebagai overhead tunai (K-66, K-81, K-92). Sebaliknya engine menerima dari lapis umum biaya SDM per kelompok (K-58) dan penyusutan bertujuan PABRIK (K-62, K-64).

---

## F. Beban penjualan

**K-40† Pengiriman.** Volume jual semua produk per kanal (liter dikirim, sesudah skenario, sebelum retur) × ongkos kirim per liter kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban penjualan khusus engine (kosong di paket ini, K-17). Tidak ada biaya tarik dan musnah retur (K-13).

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-pabrik, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Semuanya kena PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM.
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas. Alokasi ini dibayar tunai di bulan yang sama dan tidak kena PPN.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (operator stasiun), TIDAK_LANGSUNG, STAF_PABRIK, JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-18). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52. Jumlah pekerja harian engine (L2.E2.HC_HARIAN) hanya dipakai cek jumlah operator.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jam orang di stasiun berbasis JAM × tarif jam harian + liter keluar stasiun berbasis BORONG × tarif borongan stasiun itu) × indeks upah × (1 + skenario upah), **ditambah biaya shift tambahan semua stasiun (K-22a)**. Stasiun berbasis BULANAN tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG.
Input: L3.PRD18.BASIS_UPAH_L3, L1.9.TARIF_JAM_HARIAN, L3.PRD18.TARIF_BORONG_L3, L2.E2.SHIFT_CADANGAN, L2.E2.BIAYA_SHIFT_DASAR.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas upah harian, borongan, dan biaya shift tambahan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian dan borongan termasuk biaya shift tambahan (K-52, hanya LANGSUNG) bulan itu) × hari gaji belum dibayar ÷ hari kalender. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan termasuk biaya shift (K-52) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah langsung per produk (K-33);
- TIDAK_LANGSUNG ke pool 1 (K-29);
- STAF_PABRIK ke pool 2 (K-29);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62 Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK ke pool penyusutan pabrik (lalu ke persediaan, beban pokok, atau kapasitas menganggur);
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

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi (kosong di PRD-18); cicilan berhenti saat saldo pembuka habis.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead pabrik tunai pool 4–10, termasuk bagian mengikuti kegiatan pool 4–6 (K-29a), + energi proses) bulan itu × hari akrual ÷ hari kalender. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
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

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan afal (K-15, seluruhnya kena PPN). PPN keluaran = dasar × tarif PPN.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan Rp (K-26) + dasar pembelian non-bahan + belanja modal. Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead pabrik tunai (pool 4–10, bagian dasar dan bagian mengikuti kegiatan, K-29a) + energi proses + pengiriman + promosi + listing + beban penjualan khusus engine (kosong, K-17). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-18 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu (K-14, semua produk) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN; penjualan afal (K-15) tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = pembelian bahan Rp bulan itu (K-26, semua bahan) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94 Persediaan di neraca.** Persediaan = saldo bahan + barang dalam proses + barang jadi (semua produk), dikurangi cadangan penurunan nilai (nol).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-18; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (nol: tagihan bruto atas rabat dan retur, aset hak pengembalian, piutang PPnBM, K-17) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (nol: utang cukai, garansi, royalti, liabilitas rabat dan retur, PPnBM, K-17). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100 Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, dikurangi beban provisi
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

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + aset pengembangan engine (nol, K-17) + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, dan biaya dibayar di muka; PPN dan PPh lebih bayar ikut di liabilitas modal kerja, K-96)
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

## O. Engine dan lapis khusus PRD-18 yang tidak memengaruhi laporan
Pos analisis berikut adalah memo, cek, atau jumlah ulang dan tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`:
- di engine: kapasitas per bulan (jam tersedia × kapasitas per jam, juga versi termasuk shift tambahan), jam efektif, kebutuhan operator per stasiun, jam orang tersedia, stasiun penentu (nama), harga neto per liter, margin per liter dan persennya, bagian variabel beban pokok dan overhead variabel per produk (dipakai analisis titik impas lapis umum), dan semua cek (kapasitas liter, kapasitas jam mesin, jam orang, alokasi habis, upah utuh, mutasi bahan, mutasi barang jadi);
- di lapis khusus: utilisasi per stasiun, penyusutan pabrik per liter dan biaya tunai per liter, harga neto, beban pokok, bahan, upah, energi, overhead, WIP, pigmen, tinter, kemasan, dan jam mesin per liter, margin dan selisih harga dengan bahan per liter, overhead per jam mesin, bauran volume per produk, volume jual dalam liter, selisih pemakaian bahan dalam rupiah, biaya kapasitas menganggur, dan persediaan total.

Analisis titik impas lapis umum (biaya variabel, biaya tetap, margin kontribusi, titik impas, leverage operasi, margin keamanan) juga memo.

Pembanding aktual (kuantitas surat jalan dan diterima, pemakaian aktual per bahan, mutasi barang jadi menurut GL, input, hasil baik, dan reject fisik, penjualan bruto menurut GL, kelompok akun GL untuk overhead pabrik, biaya produksi menurut GL dan kartu biaya, pemakaian bahan menurut GL) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai. Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L3.PRD18.SJ_AKTUAL, L3.PRD18.TERIMA_AKTUAL, L3.PRD18.PAKAI_AKTUAL, L3.PRD18.GL_MUTASI_JADI, L3.PRD18.INPUT_FISIK, L3.PRD18.BAIK_FISIK, L3.PRD18.REJECT_FISIK, L3.PRD18.PDPT_GL, L3.PRD18.KELOMPOK_GL, L2.E2.GARANSI_PAKAI_GL.

**Isi akun TB laba rugi (tambahan revisi 11).** Tanda: debit positif, kredit negatif. Neraca saldo pembuka hanya berisi akun neraca, jadi saldo akun laba rugi = **jumlah kumulatif** Januari sampai bulan itu. Beban dan akun pengurang pendapatan (potongan, klaim, retur) positif; pendapatan dan akun pengurang beban negatif. Biaya pabrik dicatat penuh **menurut sifatnya** di akun gaji, upah, BPJS, penyusutan, overhead, dan energi. Bagian yang bulan itu dibebankan ke produk dikeluarkan lagi dari beban lewat akun pengurang `BIAYA_DISERAP`, karena menjadi persediaan; ia baru menjadi beban lewat HPP (atau AFKIR) saat barangnya terjual atau dihapus. Jadi biaya konversi **tidak** tercatat dua kali. Yang masih tercatat ulang hanya beban kapasitas menganggur: biayanya sudah ada di akun menurut sifat dan muncul sekali lagi di IDLE, akun reklasifikasi yang belum punya akun lawan. Laporan laba rugi tetap dihitung dari kebijakan K-100, bukan dari TB.

| Akun | Isi (per bulan, lalu dikumulatifkan) |
|---|---|
| PENJUALAN | Pendapatan kotor semua produk dan kanal (K-10); kredit |
| POTONGAN, KLAIM, RETUR | K-11, K-12, K-13; debit |
| PDPT_SAMPINGAN | Penjualan afal (K-15); kredit |
| HPP | Beban pokok semua produk (K-35), tanpa beban kapasitas menganggur dan tanpa barang jadi dihapus |
| AFKIR | Barang jadi dihapus (K-35) |
| IDLE | Beban kapasitas menganggur (K-31) |
| BIAYA_DISERAP | Pengurang beban, **kredit**: biaya konversi pabrik yang bulan itu dibebankan ke produk dan masuk barang dalam proses, dijumlah atas semua produk = upah langsung per produk (K-33, seluruhnya, termasuk biaya shift tambahan) + energi proses (K-28) + overhead per produk (K-32: alokasi pool variabel dan tetap terserap + bagian mengikuti kegiatan K-29a). **Tidak** termasuk biaya bahan, beban kapasitas menganggur, dan perubahan barang dalam proses. Menurut **produksi** bulan itu, bukan penjualan. |
| KAPITALISASI_BIAYA | Nol: gaji pabrik yang dikapitalisasi menjadi aset pengembangan; porsi kapitalisasi kosong (K-17). Biaya konversi yang masuk persediaan bukan di akun ini, melainkan di BIAYA_DISERAP. |
| ENERGI | Energi proses semua produk (K-28) |
| OVH_LISTRIK, OVH_AIR, OVH_PEML_MESIN | Pool 4, 5, 6: bagian dasar + bagian mengikuti kegiatan (K-29, K-29a) |
| OVH_PEML_BANG, OVH_RT_PABRIK, OVH_MUTU, OVH_ASURANSI_PABRIK | Pool 7, 8, 9, 10 (K-29) |
| GAJI_POKOK, THR, BONUS | Gaji bulanan termasuk lembur (K-51), THR (K-53), bonus (K-54), lima kelompok |
| UPAH_HARIAN | Upah harian dan borongan kelompok LANGSUNG, **termasuk** biaya shift tambahan (K-52) |
| BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | Iuran BPJS perusahaan per program (K-55), lima kelompok |
| IMBALAN | Beban imbalan kerja (K-57) |
| KIRIM, KOMISI, PROMOSI, LISTING, CKPN_BEBAN | K-40, K-41, K-42, K-43, dan beban kerugian piutang (K-90) |
| GA_SEWA_KANTOR, GA_PROFESIONAL, GA_ATK | Beban umum tunai pos itu (K-45); akun GA_ lain nol |
| PENY, PENY_ROU | Penyusutan semua aset tetap (K-62) dan aset hak guna (K-64), semua tujuan |
| AMORT_PREPAID | Amortisasi biaya dibayar di muka (K-65) |
| BUNGA_BANK, BUNGA_SEWA | Bunga pinjaman berjangka dan revolver (K-70, K-71); bunga sewa (K-64) |
| PDPT_BUNGA, LAIN_LAIN, LABA_JUAL_ASET | Pendapatan bunga, pendapatan lain-lain (K-100), dan laba pelepasan aset (K-63); kredit bila pendapatan atau laba |
| PAJAK_KINI | Beban pajak kini (K-83) |

Akun laba rugi lain (PROVISI_BEBAN, PAJAK_TANGGUHAN, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR, JASA_MANAJEMEN, JUAL_KHUSUS, VARIANS, BEBAN_NRV, semua K18_, K20_, dan K3_ beban) bernilai nol.

**Hubungan kontrol TB**, berlaku setiap akhir bulan:
- Jumlah semua akun neraca = nol (SALDO_LABA sudah memuat laba berjalan).
- Jumlah semua akun laba rugi = −(laba bersih kumulatif sejak Januari) + saldo akun IDLE. Tanpa akun IDLE, jumlahnya tepat minus laba bersih kumulatif. IDLE satu-satunya akun reklasifikasi yang terisi di paket ini.
- Besar BIAYA_DISERAP (tanpa tanda) = biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58) + penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) + ketujuh akun OVH_ + ENERGI − IDLE, semuanya kumulatif.
- HPP + AFKIR = biaya bahan yang dipakai (K-27) + besar BIAYA_DISERAP − kenaikan saldo barang dalam proses dan barang jadi sejak saldo pembuka, semuanya kumulatif. Karena itu BIAYA_DISERAP tidak sama dengan bagian konversi di beban pokok; selisihnya adalah perubahan persediaan.

---

## P. Anggota dimensi, atribut, dan pembagi

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.** Daftar resmi ada di `masukan/anggota.csv`; urutannya bermakna.
- Produk `p` (lingkup `E2`), satuan liter: `cat dekoratif air`, `cat dekoratif solvent`, `cat industri dan coating`, `kimia formulasi`.
- Kanal `c` (lingkup `E2`, dipakai bersama lapis umum untuk piutang, porsi kena PPN, cadangan kerugian, komisi, pengiriman, listing): `distributor dan toko cat`, `kontraktor dan proyek`, `pabrik pengguna`, `ritel modern`, `daring`.
- Stasiun `s` (lingkup `E2`), **urutan dari hulu ke hilir** (K-21): `penimbangan dan premix`, `dispersi dan penggilingan`, `let-down dan tinting`, `blending kimia`, `uji dan pengisian`. Atribut per stasiun (di kolom atribut dan di isian, nilainya sama):
  - golongan stasiun menurut dasar jam mesin (L3.PRD18.GRUP_STASIUN): `GILING` untuk dispersi dan penggilingan, `LAIN` untuk stasiun lain (K-22);
  - basis upah (L3.PRD18.BASIS_UPAH_L3): `BULANAN` (penimbangan, dispersi, blending), `JAM` (let-down dan tinting), `BORONG` (uji dan pengisian) (K-33);
  - titik pakai bahan proses (L2.E2.STASIUN_PROSES, isian): `YA` hanya untuk let-down dan tinting (K-25).
- Rute (L2.E2.TIDAK_LEWAT, isian per produk × stasiun, nilai `YA`): ketiga produk cat tidak melewati blending kimia; kimia formulasi tidak melewati dispersi dan penggilingan serta let-down dan tinting. Pasangan lain dilewati (K-21).
- Bahan `m` (lingkup `E2`): `titanium dioksida`, `pigmen dan ekstender`, `resin dan binder`, `pelarut dan air`, `aditif` (kelompok `FORMULA`, basis pakai `MASUK`); `bahan aktif kimia` (`AKTIF`, `MASUK`); `tinter` (`TINTER`, `PROSES`); `kaleng dan kemasan` (`KEMASAN`, `BAGUS`). Kelompok bahan (L3.PRD18.KELOMPOK_BAHAN) ada di kolom atribut dan di isian; basis pakai (L2.E2.BASIS_PAKAI) hanya di isian (K-24, K-25).
- Jenis energi `j` (lingkup `E2`): `listrik`, `uap`.
- Pool `g` (lingkup `E2`), **wajib sepuluh dan berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf pabrik`, `penyusutan pabrik`, `listrik pabrik`, `air dan utilitas`, `pemeliharaan mesin`, `pemeliharaan bangunan`, `rumah tangga pabrik`, `mutu dan sanitasi`, `asuransi pabrik`. Porsi variabel pool (K-30) diisi menurut nama ini.
- Lapis umum (lingkup `L1`): kelompok SDM `k` = `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (nama wajib persis); tujuan `u` = `PABRIK`, `JUAL`, `UMUM` (wajib persis); departemen `d` = `keuangan dan umum`; aset `a` dengan atribut tujuan (L1.11.TUJUAN): `mesin dispersi dan giling`, `tangki dan mesin pengisian`, `mesin giling baru` (PABRIK), `kendaraan distribusi` (JUAL), `peralatan kantor` (UMUM); sewa `l` = `gudang barang jadi` (tujuan PABRIK, sehingga penyusutan aset hak gunanya masuk pool 3); fasilitas `f` = `kredit investasi` (BERJANGKA), `rekening koran` (REVOLVER).

Anggota lingkup `E2` mengisi dimensi engine dan menggantikan daftar di catatan dimensi lapis khusus.
Input (dimensi): L2.E2.PRODUK, L2.E2.KANAL, L2.E2.STASIUN, L2.E2.BAHAN, L2.E2.JENIS_ENERGI, L2.E2.POOL, L3.PRD18.PRODUK, L3.PRD18.KANAL, L3.PRD18.STASIUN, L3.PRD18.BAHAN, L3.PRD18.JENIS_ENERGI.

**(b) Pembagi yang bisa nol dan perlakuannya.** Pembagi tanpa penjaga membuat mesin memberi **galat** (bukan nol) yang merambat ke laporan. Pada masukan ini tidak ada yang nol:
- utilisasi kapasitas normal (K-31): diisi 85%;
- jumlah jam orang semua produk (K-33, alokasi sisa upah langsung): tidak nol karena semua produk berproduksi setiap bulan;
- produksi bagus per produk (bagian variabel beban pokok, memo titik impas lapis umum): tidak nol di setiap produk dan bulan;
- jumlah biaya produksi semua produk (pembagian varians, K-36): tidak nol.

Pembagi yang dijaga (hasil nol bila penyebut nol, tanpa galat): stok awal + pembelian bahan (K-27), stok jadi awal + produksi (K-35), jumlah basis tiap pool (K-31, K-32: pool tanpa basis menjadi beban kapasitas menganggur), jumlah jam mesin untuk bagian mengikuti kegiatan (K-29a), jam mesin stasiun untuk biaya shift per produk (K-33), jam tersedia (utilisasi, K-22), jam per shift tambahan (K-22a), liter per batch (K-22, K-24), 1 − susut terima (K-26), jam kerja kotor (K-20a), dan produksi bagus di semua rasio per liter lapis khusus (O). Hari kalender tidak pernah nol.
