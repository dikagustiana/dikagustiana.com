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
