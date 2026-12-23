## B. Penjualan dan pendapatan

Istilah: "kelompok" = kelompok ternak (dimensi `h`), "pen" = kandang atau pen (dimensi `s`), "bahan" = pakan, obat, vaksin, dan bahan pemeliharaan (dimensi `m`). Ekor, ekor-hari, liter, dan kg boleh pecahan; tidak ada pembulatan.

**K-10 Volume jual.** Tidak ada input permintaan atau pesanan: keluaran biologis tidak ditentukan penjualan, sehingga yang dijual adalah pasokan di atas stok target. Volume jual per produk (kg) dihitung di K-36b. Volume jual per produk × kanal = volume jual produk × porsi volume kanal itu. Porsi kanal tiap produk harus berjumlah 1. Volume jual per kanal (dipakai K-40) = jumlah kg semua produk di kanal itu.
Input: L2.E4.PORSI_KANAL.

**K-11 Harga jual dan pendapatan kotor.** Pendapatan diakui pada bulan produk dijual. Harga jual daftar per kg, per produk × kanal, **tidak diisi langsung**: ia adalah harga ternak hidup dan karkas per kg **ditambah** (harga susu per liter ÷ berat per liter susu milik kelompok `kelompok induk perah` pada bulan itu). Untuk produk ternak hidup dan karkas, harga susu dikosongkan; untuk produk susu, harga ternak dikosongkan. Pembagi selalu berat per liter kelompok `kelompok induk perah`, juga bila ada kelompok lain yang menghasilkan susu.
- Harga jual = harga daftar × (1 + skenario harga).
- Pendapatan kotor per produk × kanal = volume jual × harga jual.

Input: L3.PRD07.HARGA_KG_TERNAK, L3.PRD07.HARGA_LITER_MUTU, L3.PRD07.BERAT_LITER (hasilnya mengisi L2.E4.HARGA; jangan mengisi L2.E4.HARGA).

**K-12 Potongan, klaim, dan retur.** Per produk × kanal:
- Potongan penjualan = pendapatan kotor × persen potongan dan program dagang.
- Klaim pelanggan = pendapatan kotor × persen klaim. Dasarnya pendapatan **kotor**, bukan setelah potongan.
- Retur penjualan = (pendapatan kotor − potongan) × persen retur. Dasarnya setelah potongan, **tidak** dikurangi klaim.

Ketiganya diakui pada bulan penjualan dan mengurangi pendapatan, dasar piutang, dan dasar PPN. Barang retur dianggap rusak: tidak kembali ke persediaan, tidak ada kg retur, dan beban pokok tidak dikurangi. Tidak ada biaya tarik atau musnah retur di engine ini.
Input: L2.E4.DISKON_PCT, L2.E4.KLAIM_PCT, L2.E4.RETUR_PCT.

**K-13 Pendapatan neto.** Per produk × kanal = pendapatan kotor − potongan − klaim − retur. Pendapatan neto per kanal (jumlah atas produk) adalah dasar piutang (K-90), dasar PPN keluaran (K-80), dan dasar komisi (K-41).

**K-14 Penjualan ekor culling (produk sampingan).** Per kelompok = ekor di-culling bulan itu (K-19) × bobot rata-rata per ekor **akhir bulan itu** (K-21) × porsi ekor culling yang dijual × harga jual afkir per kg hidup × (1 + skenario harga). Porsi kosong berarti ekor culling dimusnahkan (nol). Hasil ini diakui dan diterima tunai pada bulan yang sama, tidak menimbulkan piutang, dan **seluruhnya** kena PPN keluaran (tanpa porsi kena PPN kanal). Biaya ekor culling tetap seluruhnya menjadi beban kematian dan culling (K-35); hasil jualnya tidak mengurangi beban itu.
Input: L2.E4.PORSI_AFKIR_JUAL, L2.E4.HARGA_AFKIR.

**K-15 Beban penjualan khusus engine.** Nominal rupiah per kanal per bulan, diisi langsung (tidak ada pengisi lapis khusus di PRD-07). Tidak diindeks. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L2.E4.BEBAN_JUAL_LAIN.

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal (K-13) + penjualan ekor culling semua kelompok (K-14) − penjualan ke kanal internal (nol, K-17).

**K-17 Blok yang tidak dipakai bisnis ini.** Netral bila kosong:
- kanal transfer internal antar-engine;
- pembelian bahan dalam valuta asing.

Input (semuanya kosong): L2.E4.PORSI_INTERNAL, L2.E4.HARGA_USD.

---

## C. Populasi, pertumbuhan, hasil, dan kapasitas pen

**K-18 Penempatan kelompok di pen.** Setiap kelompok ditempatkan di satu pen pada setiap bulan. Penempatan diisi sebagai **teks nama anggota pen** (ejaan persis seperti di `anggota.csv`), per kelompok, dan boleh berubah antarbulan (kelompok pindah pen); penempatan yang diisi untuk suatu bulan berlaku untuk seluruh ekor-hari kelompok pada bulan itu. Kelompok tanpa penempatan tidak ikut dalam ekor-hari pen (K-23), jam orang pen (K-23a), dan upah borongan (K-52), jadi **setiap kelompok wajib punya penempatan di setiap bulan**.
Input: L3.PRD07.PEN_KELOMPOK (mengisi L2.E4.KANDANG_H; jangan mengisi L2.E4.KANDANG_H).

**K-19 Mutasi populasi.** Per kelompok, dalam ekor:
1. Ekor masuk = jumlah ekor yang dibeli dan dikirim bulan itu (bruto, **termasuk** yang mati saat tiba).
2. Ekor masuk hidup = ekor masuk × (1 − persen mati saat tiba).
3. Ekor tersedia = populasi akhir bulan lalu + ekor masuk hidup.
4. Ekor mati = ekor masuk × persen mati saat tiba + ekor tersedia × persen mortalitas bulanan.
5. Ekor di-culling = ekor tersedia × persen culling (ekor sakit disingkirkan).
6. Ekor hidup sebelum panen = ekor tersedia × (1 − persen mortalitas − persen culling).
7. Ekor dipanen (dijual, dipotong, atau diafkir) = ekor hidup sebelum panen × porsi ekor dijual atau dipotong bulan itu. Porsi kosong berarti tidak ada panen bulan itu.
8. Populasi akhir = populasi akhir bulan lalu + ekor masuk − ekor mati − ekor di-culling − ekor dipanen.

Input: L3.PRD07.EKOR_MASUK (mengisi L2.E4.MASUK), L2.E4.MATI_TIBA_PCT, L3.PRD07.MORT_BULANAN (mengisi L2.E4.MORT_PCT), L3.PRD07.CULL_SAKIT (mengisi L2.E4.CULL_PCT), L3.PRD07.PORSI_JUAL (mengisi L2.E4.PORSI_PANEN). Jangan mengisi L2.E4.MASUK, L2.E4.MORT_PCT, L2.E4.CULL_PCT, dan L2.E4.PORSI_PANEN.
Saldo awal: populasi per kelompok (L2.E4.POP di `saldo_awal.csv`).

**K-20 Ekor-hari.** Per kelompok:
- Ekor-hari terisi = [populasi akhir bulan lalu + (ekor masuk − ekor mati − ekor di-culling − ekor dipanen) × porsi bulan] × hari kalender bulan itu. Porsi bulan adalah satu angka per kelompok per bulan yang berlaku untuk **seluruh mutasi bersih** bulan itu (masuk dan keluar bersama-sama), bukan angka terpisah per jenis mutasi. Porsi bulan kosong berarti mutasi bulan itu tidak menambah atau mengurangi ekor-hari.
- Ekor-hari produktif = ekor-hari terisi × porsi ekor laktasi.

Input: L2.E4.PORSI_BULAN, L3.PRD07.PORSI_LAKTASI (mengisi L2.E4.PORSI_PRODUKTIF; jangan mengisi L2.E4.PORSI_PRODUKTIF).

**K-21 Umur dan bobot.** Dihitung per kelompok pada akhir bulan, dengan dua keadaan:
- **Bulan tanpa ekor masuk** (ekor masuk nol atau kosong): umur = umur akhir bulan lalu + hari kalender; bobot rata-rata per ekor = bobot akhir bulan lalu + pertambahan bobot harian × hari kalender.
- **Bulan dengan ekor masuk** (berapa pun jumlahnya): umur = umur saat masuk + hari kalender × porsi bulan (K-20); bobot rata-rata per ekor = bobot per ekor saat tiba + pertambahan bobot harian × hari kalender × porsi bulan. Umur dan bobot populasi lama **tidak** dirata-ratakan dengan ekor baru: seluruh kelompok memakai angka ekor masuk.

Bobot per ekor saat tiba **tidak diisi langsung** = bobot hidup per ekor saat dikirim × (1 − persen susut perjalanan).
- Bobot hidup populasi = populasi akhir (K-19) × bobot rata-rata akhir bulan.
- Bobot hidup dipanen = ekor dipanen (K-19) × bobot rata-rata **akhir bulan itu** (angka yang sama, bukan bobot tengah bulan).

Input: L3.PRD07.UMUR_MASUK_HARI (mengisi L2.E4.UMUR_MASUK), L3.PRD07.BOBOT_KIRIM, L3.PRD07.SUSUT_PERJALANAN (hasilnya mengisi L2.E4.BOBOT_MASUK), L3.PRD07.ADG_KG (mengisi L2.E4.ADG). Jangan mengisi L2.E4.UMUR_MASUK, L2.E4.BOBOT_MASUK, dan L2.E4.ADG.
Saldo awal: umur (L2.E4.UMUR) dan bobot rata-rata per ekor (L2.E4.BOBOT) per kelompok; bobot hidup populasi (L2.E4.KG_HIDUP = populasi awal × bobot awal, hanya dipakai pos memo).

**K-22 Hasil berulang (susu) dan keluaran kelompok.** Per kelompok:
- Hasil dalam liter = ekor-hari produktif (K-20) × liter susu per ekor laktasi per hari × (1 + skenario volume).
- Hasil dalam kg = liter × berat per liter susu kelompok itu.
- Keluaran kelompok dalam kg = hasil susu dalam kg + bobot hidup dipanen (K-21). Angka ini basis alokasi pool 8 (K-29).

Kelompok penggemukan tidak punya hasil berulang (porsi laktasi dan liter kosong).
Input: L3.PRD07.LITER_EKOR_LAKTASI (mengisi L2.E4.HASIL_EKOR_HARI), L3.PRD07.BERAT_LITER (mengisi L2.E4.BERAT_HASIL). Jangan mengisi L2.E4.HASIL_EKOR_HARI dan L2.E4.BERAT_HASIL.

**K-22a Shift tambahan.** Engine E4 **tidak punya** blok shift tambahan: tidak ada shift cadangan, tidak ada biaya shift, dan tidak ada pembulatan ke atas. Kekurangan jam anak kandang ditutup pekerja harian per jam (K-23a, K-52), tanpa jenjang.

**K-23 Kapasitas dan utilisasi pen.**
- Kapasitas ekor-hari pen = jumlah pen × kapasitas ekor per pen × (hari kalender − hari pen kosong).
- Ekor-hari terisi pen = jumlah ekor-hari terisi (K-20) semua kelompok yang pada bulan itu ditempatkan di pen itu (K-18).
- Utilisasi rata-rata = jumlah ekor-hari terisi semua pen ÷ jumlah kapasitas ekor-hari semua pen. Ini rasio dua jumlah, **bukan** rata-rata utilisasi per pen dan bukan utilisasi tertinggi. Nilainya boleh di atas 1; kelebihan hanya memunculkan cek kapasitas (memo).

Input: L3.PRD07.JML_PEN (mengisi L2.E4.JML_KANDANG), L3.PRD07.KAP_PEN (mengisi L2.E4.KAP_EKOR), L3.PRD07.HARI_KOSONG_PEN (mengisi L2.E4.HARI_KOSONG). Jangan mengisi L2.E4.JML_KANDANG, L2.E4.KAP_EKOR, dan L2.E4.HARI_KOSONG.

**K-23a Jam orang dan kekurangan jam.**
- Jam orang kelompok = ekor-hari terisi kelompok (K-20) × jam orang per ekor-hari kelompok itu.
- Jam orang dibutuhkan pen = jumlah jam orang semua kelompok yang ditempatkan di pen itu.
- Kebutuhan anak kandang pen = jumlah pen × anak kandang per pen. Jam orang tersedia pen = kebutuhan anak kandang × jam kerja per orang per hari × **hari kerja** (K-05).
- Jam kurang pen = jam orang dibutuhkan − jam orang tersedia, **minimal nol**, dihitung per pen (kelebihan jam di satu pen tidak menutup kekurangan pen lain). Jam kurang dibayar dengan tarif jam harian (K-52).

Jumlah pekerja harian dan borongan hanya dipakai cek kecukupan operator (memo).
Input: L3.PRD07.JAM_ORANG_EKOR_HARI_L3 (mengisi L2.E4.JAM_ORANG_EKOR_HARI; jangan mengisi L2.E4.JAM_ORANG_EKOR_HARI), L2.E4.ORANG_PER_KANDANG, L2.E4.JAM_ORANG_HARI, L2.E4.HC_HARIAN.

---

## D. Pakan, obat, bahan pemeliharaan, dan pembelian ternak

**K-24 Pemakaian bahan per ekor-hari dan per ekor masuk.**
- Pemakaian per ekor-hari, per kelompok × bahan, **tidak diisi langsung** = konsumsi bahan kering per ekor per hari kelompok itu × porsi bahan dalam ransum bahan kering × kg segar per kg bahan kering bahan itu, **ditambah** obat dan vitamin per ekor per hari. Ransum dinyatakan dalam kg segar; obat dan vitamin dalam satuan belinya. Untuk bahan ransum, isian obat dikosongkan; untuk obat, vitamin, vaksin, dan alas kandang, porsi ransum dikosongkan.
- Pemakaian sekali per ekor masuk, per kelompok × bahan = obat dan vaksin karantina per ekor.

Input: L3.PRD07.BK_EKOR_HARI, L3.PRD07.PORSI_RANSUM, L3.PRD07.FAKTOR_SEGAR, L3.PRD07.OBAT_EKOR_HARI (hasilnya mengisi L2.E4.KONS_EKOR_HARI), L3.PRD07.DOSIS_KARANTINA (mengisi L2.E4.DOSIS_MASUK). Jangan mengisi L2.E4.KONS_EKOR_HARI dan L2.E4.DOSIS_MASUK.

**K-25 Pemakaian bahan.** Per kelompok × bahan:
- Pemakaian standar = ekor-hari terisi (K-20) × pemakaian per ekor-hari + ekor masuk (K-19 butir 1, bruto, **termasuk** yang mati saat tiba) × pemakaian per ekor masuk.
- Pemakaian rencana = pemakaian standar × (1 + persen selisih pemakaian bahan itu: tumpah dan sisa).

Pemakaian per bahan = jumlah pemakaian rencana semua kelompok. Penanda pakan hanya membentuk rasio konversi pakan (memo) dan tidak menggerakkan uang.
Input: L2.E4.SELISIH_PAKAI, L2.E4.TANDA_PAKAN.

**K-26 Harga, rencana pembelian, dan stok bahan.** Per bahan:
- Harga bahan = harga beli rupiah × (1 + skenario bahan). Tanpa PPN, tidak diindeks inflasi. (Bagian valuta asing kosong, K-17.)
- Stok target akhir = pemakaian bahan **bulan berikut** (K-03) × hari stok bahan ÷ hari kalender **bulan itu**. Hari stok memakai isian bulan itu.
- Unit dibeli = pemakaian bahan bulan itu + stok target akhir − stok akhir bulan lalu, **minimal nol**.
- Stok akhir = stok akhir bulan lalu + unit dibeli − pemakaian bahan.
- Nilai pembelian bahan = unit dibeli × harga bahan.

Karena stok target memakai pemakaian bulan berikut, hitung dahulu populasi, ekor-hari, dan pemakaian ketiga bulan (bagian C dan K-25), baru rencana pembelian.
Input: L2.E4.HARGA_LOKAL, L2.E4.DIO_BAHAN.
Saldo awal: stok unit per bahan (L2.E4.STOK_UNIT).

**K-27 Persediaan bahan: rata-rata tertimbang bulanan.** Per bahan:
- Harga rata-rata = (saldo Rp akhir bulan lalu + nilai pembelian bulan itu) ÷ (stok unit akhir bulan lalu + unit dibeli). Pembagi ini wajib tidak nol untuk **setiap** bahan di daftar, juga bahan yang tidak dipakai.
- Nilai bahan dipakai = pemakaian bahan × harga rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − nilai bahan dipakai.
- Biaya bahan per kelompok × bahan = pemakaian rencana kelompok itu (K-25) × harga rata-rata bahan. Pakan dan obat per kelompok = jumlahnya atas semua bahan.

Saldo awal: saldo Rp per bahan (L2.E4.SALDO_BAHAN) dan stok unit per bahan (L2.E4.STOK_UNIT), dua-duanya diisi.

**K-28 Pembelian ternak (bakalan dan induk).**
- Harga per ekor masuk **tidak diisi langsung** = harga bakalan per kg hidup kirim × bobot hidup per ekor saat **dikirim** (bukan bobot tiba). Susut perjalanan ditanggung pembeli.
- Pembelian ternak per kelompok = ekor masuk (bruto, termasuk yang mati saat tiba) × harga per ekor.

Pembelian ternak tidak diindeks, tidak terkena skenario, dan tanpa PPN di harganya. Nilainya langsung menambah aset biologis (K-35), tidak lewat persediaan. Bersama nilai pembelian bahan (K-26), ia adalah "pembelian bahan dan ternak" yang dipakai PPN masukan (K-81) dan utang usaha (K-91).
Input: L3.PRD07.HARGA_BAKALAN_KG, L3.PRD07.BOBOT_KIRIM (hasil kalinya mengisi L2.E4.HARGA_MASUK; jangan mengisi L2.E4.HARGA_MASUK).

---

## E. Upah langsung, overhead peternakan, aset biologis, persediaan hasil, dan beban pokok

**K-29 Pool biaya peternakan.** Sembilan pool, dengan sifat dan basis alokasi. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti peternakan (farm).

| No | Pool | Isi | Sifat | Basis alokasi ke kelompok |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | SEMI | jam orang kelompok (K-23a) |
| 2 | Staf farm | Biaya SDM kelompok STAF_PABRIK | TETAP | jam orang kelompok |
| 3 | Penyusutan kandang dan peralatan | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK | TETAP | luas pen kelompok |
| 4 | Listrik dan air kandang | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | ekor-hari terisi kelompok (K-20) |
| 5 | Pemeliharaan kandang dan peralatan | Dasar × indeks inflasi | TETAP | luas pen kelompok |
| 6 | Sanitasi, biosekuriti, dan limbah | Bagian dasar: dasar × indeks inflasi | SEMI | ekor-hari terisi kelompok |
| 7 | Rumah tangga dan keamanan farm | Dasar × indeks inflasi | TETAP | jam orang kelompok |
| 8 | Laboratorium dan diagnostik kesehatan hewan | Dasar × indeks inflasi | TETAP | keluaran kelompok dalam kg (K-22) |
| 9 | Asuransi ternak dan kandang | Dasar × indeks inflasi | TETAP | ekor-hari terisi kelompok |

Porsi biaya bersama engine = 100% karena paket hanya berisi satu engine; isian ini **wajib 1** (kosong berarti nol, bukan 1). Luas pen diisi per kelompok.
Input: L2.E4.POOL_LISTRIK_DASAR, L2.E4.POOL_PEML_KDG_DASAR, L2.E4.POOL_SANITASI_DASAR, L2.E4.POOL_RT_FARM_DASAR, L2.E4.POOL_LAB_KESEHATAN_DASAR, L2.E4.POOL_ASURANSI_TERNAK_DASAR, L3.PRD07.LUAS_PEN_KELOMPOK (mengisi L2.E4.LUAS_H; jangan mengisi L2.E4.LUAS_H), L2.E4.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4 dan pool 6 boleh punya tarif per **ekor-hari**, pada harga Desember 2026. Bagian mengikuti kegiatan pool itu = tarif × jumlah ekor-hari terisi **semua kelompok** bulan itu (K-20; jumlah atas kelompok, bukan atas pen) × indeks inflasi, dan untuk pool 4 juga × (1 + skenario energi). Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead farm tunai (pool 4–9), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke kelompok menurut porsi ekor-hari terisi kelompok terhadap jumlah ekor-hari semua kelompok, tanpa faktor serap. Ia menambah overhead per kelompok (K-32 butir 5).

Input: L2.E4.POOL_LISTRIK_TARIF, L2.E4.POOL_SANITASI_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4 dan 6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E4.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur.** Faktor serap = min(1; utilisasi rata-rata pen (K-23) ÷ utilisasi kandang normal). Bagian tetap yang diserap kelompok = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap (jumlah bagian tetap semua pool − jumlah yang diserap) dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu; tidak masuk aset biologis atau persediaan.
Input: L2.E4.KAP_NORMAL (wajib tidak nol).

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sembilan pool (K-29; untuk pool 4 dan 6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke kelompok menurut porsi basis kelompok itu terhadap jumlah basis semua kelompok (lihat tabel K-29). Kelompok tanpa keluaran pada suatu bulan tidak mendapat bagian pool 8 bulan itu.
5. Tambahkan bagian mengikuti kegiatan per kelompok (K-29a). Hasilnya **overhead per kelompok**.

Tidak ada alokasi bertahap antarpool. Jumlah basis tiap pool atas semua kelompok wajib tidak nol.

**K-33 Upah langsung per kelompok.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan borongan, THR, bonus, BPJS) × porsi biaya bersama (= 1) dialokasikan ke kelompok menurut porsi jam orang kelompok (K-23a) terhadap jumlah jam orang semua kelompok. Tidak terkena faktor serap.

**K-34 Biaya kelompok bulan itu dan kapitalisasi.** Per kelompok:
- Biaya kelompok bulan itu = pakan dan obat (K-27) + upah langsung (K-33) + overhead (K-32). Pembelian ternak (K-28) dan biaya kemitraan (K-35b) **tidak** termasuk di sini. Upah langsung dan overhead bersama-sama disebut **biaya konversi** (dipakai untuk akun TB `BIAYA_DISERAP`, bagian O).
- Biaya dikapitalisasi ke aset biologis = biaya kelompok × porsi biaya dikapitalisasi menurut fase.
- Biaya langsung menjadi biaya hasil = biaya kelompok × (1 − porsi dikapitalisasi); diteruskan ke persediaan hasil pada bulan itu (K-36a).

Porsi dikapitalisasi diisi 1 pada kelompok penggemukan dan kosong (atau di bawah 1) pada kelompok induk yang sedang menghasilkan.
Input: L3.PRD07.PORSI_KAPITAL_FASE (mengisi L2.E4.PORSI_KAPITAL; jangan mengisi L2.E4.PORSI_KAPITAL).

**K-35 Aset biologis menurut biaya akumulasi.** Per kelompok, berurutan:
1. Biaya tersedia = saldo biaya akumulasi akhir bulan lalu + pembelian ternak bulan itu (K-28) + biaya dikapitalisasi bulan itu (K-34).
2. Biaya akumulasi per ekor = biaya tersedia ÷ (populasi akhir bulan lalu + ekor masuk bruto). Pembagi ini wajib tidak nol untuk setiap kelompok di setiap bulan.
3. Beban kematian dan culling = (ekor mati + ekor di-culling, K-19) × biaya per ekor. Langsung ke beban pokok penjualan bulan itu (K-37).
4. Biaya akumulasi ternak dipanen = ekor dipanen × biaya per ekor.
5. Sisa hari produksi = umur afkir kelompok − umur akhir bulan itu (K-21) + hari kalender bulan itu, **paling sedikit** hari kalender bulan itu.
6. Porsi amortisasi bulan itu = porsi ekor laktasi (K-20) × hari kalender ÷ sisa hari produksi. Kelompok tanpa ekor laktasi tidak diamortisasi.
7. Amortisasi = (biaya tersedia − beban kematian dan culling − biaya ternak dipanen) × porsi amortisasi. Amortisasi menjadi biaya hasil (K-36a), bukan beban langsung dan bukan penyusutan (K-101).
8. Saldo biaya akumulasi akhir = biaya tersedia − beban kematian dan culling − biaya ternak dipanen − amortisasi.

Input: L3.PRD07.UMUR_AFKIR_INDUK (mengisi L2.E4.UMUR_AFKIR; jangan mengisi L2.E4.UMUR_AFKIR).
Saldo awal: L2.E4.BIO_BIAYA per kelompok.

**K-35a Pengukuran nilai wajar.** Tiap kelompok punya porsi yang diukur dengan nilai wajar (pilihan kebijakan; kosong berarti seluruhnya memakai biaya akumulasi dan blok ini nol untuk kelompok itu).
- Nilai wajar dikurangi biaya menjual = bobot hidup populasi akhir bulan (K-21) × harga wajar per kg hidup × (1 − persen biaya untuk menjual), untuk seluruh kelompok.
- Saldo penyesuaian nilai wajar akhir bulan = porsi nilai wajar × (nilai wajar dikurangi biaya menjual − saldo biaya akumulasi **akhir** bulan itu, K-35 butir 8). Boleh negatif.
- Penyesuaian dilepas saat panen = porsi nilai wajar × [bobot hidup dipanen (K-21) × harga wajar per kg × (1 − persen biaya menjual) − biaya akumulasi ternak dipanen (K-35 butir 4)]. Jumlah ini pindah ke persediaan hasil (K-36a), sehingga ternak dipanen masuk persediaan pada nilai wajarnya untuk porsi itu.
- Keuntungan (kerugian) nilai wajar bulan itu = saldo penyesuaian akhir − saldo penyesuaian akhir bulan lalu + penyesuaian dilepas saat panen. Disajikan di pendapatan (beban) lain-lain (K-100) dan nonkas.
- Aset biologis tercatat per kelompok = saldo biaya akumulasi + saldo penyesuaian nilai wajar. Jumlahnya atas semua kelompok adalah "aset operasi lain engine" (K-95).

Harga wajar dan persen biaya menjual tidak diindeks dan tidak terkena skenario.
Input: L2.E4.HARGA_WAJAR, L2.E4.BIAYA_JUAL_NW, L2.E4.PORSI_NW.
Saldo awal: L2.E4.ADJ_NW per kelompok.

**K-35b Kemitraan plasma.** Biaya kemitraan per kelompok = bobot hidup dipanen (K-21) × tarif kemitraan per kg hidup. Diisi hanya pada kelompok kemitraan; tidak diindeks. Biaya ini masuk persediaan hasil bersama ternak dipanen (K-36a) dan menjadi beban pokok saat produk terjual. Saldo utang plasma = jumlah biaya kemitraan semua kelompok **bulan itu** × hari pembayaran plasma ÷ hari kalender; sisanya dianggap dibayar tunai bulan itu. Tanpa PPN, tidak masuk utang usaha atau utang lain-lain. Utang plasma adalah "liabilitas operasi lain engine" (K-96).
Input: L2.E4.TARIF_PLASMA, L2.E4.HARI_BAYAR_PLASMA.
Saldo awal: L2.E4.UTANG_PLASMA.

**K-36 Varians biaya kelompok.** Pada bulan BP varians nol, sehingga biaya kelompok bulan itu (K-34) tidak dikurangi apa pun.
Input: L2.E4.COGM_KARTU, L2.E4.COGM_GL (kosong pada bulan BP).

**K-36a Produk jadi dan biaya yang masuk persediaan hasil.** Per kelompok:
- Biaya hasil berulang = biaya langsung menjadi biaya hasil (K-34) + amortisasi (K-35 butir 7).
- Biaya ternak dipanen yang pindah ke persediaan = biaya akumulasi ternak dipanen (K-35 butir 4) + penyesuaian dilepas saat panen (K-35a) + biaya kemitraan (K-35b).

Per kelompok × produk:
- Produk jadi (kg) = (hasil susu dalam kg (K-22) × bauran mutu produk itu + bobot hidup dipanen (K-21) × bauran jual produk itu) × (1 − persen susut pengolahan produk itu).
- Biaya masuk persediaan = biaya hasil berulang × bauran mutu produk itu + biaya ternak dipanen yang pindah × bauran jual produk itu. Susut pengolahan mengurangi kg, **bukan** biaya; biaya gabungan dibagi menurut bauran (porsi bobot), bukan menurut nilai jual.

Produk jadi per produk dan biaya masuk per produk = jumlah atas semua kelompok.
- Bauran mutu tiap kelompok yang punya biaya hasil berulang harus berjumlah 1 atas produk; bauran jual tiap kelompok yang punya panen harus berjumlah 1 atas produk. Bila tidak, sebagian biaya hilang dari persediaan.
- Persen susut pengolahan produk `karkas dan daging` **tidak diisi langsung** = 1 − persentase karkas. Untuk produk lain susut pengolahan diisi langsung; di skenario ini dikosongkan.

Input: L3.PRD07.BAURAN_MUTU (mengisi L2.E4.BAURAN_HASIL), L3.PRD07.BAURAN_JUAL (mengisi L2.E4.BAURAN_PANEN), L3.PRD07.PERSEN_KARKAS (hasilnya mengisi L2.E4.SUSUT_PROSES produk `karkas dan daging`), L2.E4.SUSUT_PROSES (produk lain; kosong). Jangan mengisi L2.E4.BAURAN_HASIL dan L2.E4.BAURAN_PANEN.

**K-36b Persediaan hasil: stok, volume jual, dan rata-rata tertimbang bulanan.** Per produk, dalam kg:
- Stok target akhir = produk jadi **bulan itu** (K-36a) × hari stok produk ÷ hari kalender. (Bukan produksi bulan berikut.)
- Susut persediaan (kg) = stok akhir bulan lalu × persen susut persediaan.
- Volume jual = stok akhir bulan lalu + produk jadi − stok target akhir − susut persediaan, **minimal nol**.
- Stok akhir = stok akhir bulan lalu + produk jadi − volume jual − susut persediaan.
- Biaya rata-rata per kg = (saldo Rp akhir bulan lalu + biaya masuk persediaan bulan itu) ÷ (stok kg akhir bulan lalu + produk jadi bulan itu). Pembagi ini wajib tidak nol untuk setiap produk di setiap bulan.
- Beban pokok produk terjual = volume jual × biaya rata-rata.
- Beban susut persediaan = susut persediaan (kg) × biaya rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + biaya masuk persediaan − beban pokok produk terjual − beban susut persediaan.

Input: L2.E4.DIO_STOK, L2.E4.SUSUT_PCT.
Saldo awal: stok kg per produk (L2.E4.STOK_KG) dan saldo Rp per produk (L2.E4.SALDO_HASIL), dua-duanya diisi.

**K-37 Beban pokok penjualan di laporan.** Jumlah atas semua produk dari beban pokok produk terjual (K-36b)
- \+ beban kapasitas menganggur (K-31)
- \+ beban kematian dan culling semua kelompok (K-35 butir 3)
- \+ beban susut persediaan semua produk (K-36b)
- \+ varians (nol, K-36).

Pakan, upah, overhead, pembelian ternak, amortisasi aset biologis, dan biaya kemitraan **tidak** muncul sendiri di beban pokok; pengaruhnya lewat aset biologis dan persediaan hasil. Keuntungan (kerugian) nilai wajar ada di pendapatan (beban) lain-lain, bukan beban pokok.
