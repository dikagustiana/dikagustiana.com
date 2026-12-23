## B. Penjualan dan pendapatan

Istilah: "flok" = kelompok ayam yang dipelihara bersama (dimensi `h`), "kandang" = jenis kandang (dimensi `s`), "bahan" = pakan, obat, vaksin, desinfektan, dan sekam (dimensi `m`; obat, vaksin, dan kimia disingkat OVK). Ekor, ekor-hari, butir, dan kg boleh pecahan; tidak ada pembulatan. Semua produk (telur per grade, ayam hidup broiler, ayam afkir layer) diukur dalam **kg**.

**K-10 Volume jual.** Tidak ada input permintaan atau pesanan: keluaran biologis tidak ditentukan penjualan, sehingga yang dijual adalah pasokan di atas stok target. Volume jual per produk (kg) dihitung di K-36b. Volume jual per produk × kanal = volume jual produk × porsi volume kanal itu. Porsi kanal tiap produk harus berjumlah 1. Volume jual per kanal (dipakai K-40) = jumlah kg semua produk di kanal itu.
Input: L2.E4.PORSI_KANAL.

**K-11 Harga jual dan pendapatan kotor.** Pendapatan diakui pada bulan produk dijual. Harga jual daftar per kg, per produk × kanal, diisi lewat harga per grade per bulan di lapis khusus (rupiah per kg, tanpa PPN, tidak diindeks). Sel produk × kanal yang punya porsi kanal tetapi tanpa harga menghasilkan pendapatan nol, bukan galat.
- Harga jual = harga daftar × (1 + skenario harga).
- Pendapatan kotor per produk × kanal = volume jual (K-10) × harga jual.

Input: L3.PRD06.HARGA_GRADE (mengisi L2.E4.HARGA; jangan mengisi L2.E4.HARGA).

**K-12 Potongan, klaim, dan retur.** Per produk × kanal:
- Potongan penjualan = pendapatan kotor × persen potongan dan program dagang.
- Klaim pelanggan = pendapatan kotor × persen klaim. Dasarnya pendapatan **kotor**, bukan setelah potongan.
- Retur penjualan = (pendapatan kotor − potongan) × persen retur. Dasarnya setelah potongan, **tidak** dikurangi klaim.

Ketiganya diakui pada bulan penjualan dan mengurangi pendapatan, dasar piutang, dan dasar PPN. Barang retur dianggap rusak: tidak kembali ke persediaan, tidak ada kg retur, dan beban pokok tidak dikurangi. Tidak ada biaya tarik atau musnah retur di engine ini.
Input: L2.E4.DISKON_PCT, L2.E4.KLAIM_PCT, L2.E4.RETUR_PCT.

**K-13 Pendapatan neto.** Per produk × kanal = pendapatan kotor − potongan − klaim − retur. Pendapatan neto per kanal (jumlah atas produk) adalah dasar piutang (K-90), dasar PPN keluaran (K-80), dan dasar komisi (K-41).

**K-14 Penjualan ekor culling (produk sampingan).** Per flok = ekor di-culling bulan itu (K-19 butir 5) × bobot rata-rata per ekor **akhir bulan itu** (K-21) × porsi ekor culling yang dijual × harga jual afkir per kg hidup × (1 + skenario harga). Yang dipakai adalah ekor **di-culling**, bukan ekor dipanen atau diafkir (K-19 butir 7); afkir layer terjadwal masuk produk `ayam afkir layer` lewat panen (K-36a), bukan lewat butir ini. Rumus ini berlaku untuk setiap flok yang porsi dan harganya diisi, termasuk flok broiler dan flok pullet. Porsi kosong berarti ekor culling dimusnahkan (nol). Hasil ini diakui dan diterima tunai pada bulan yang sama, tidak menimbulkan piutang, tidak masuk kanal mana pun, dan **seluruhnya** kena PPN keluaran (tanpa porsi kena PPN kanal; lihat K-80). Biaya ekor culling tetap seluruhnya menjadi beban kematian dan culling (K-35); hasil jualnya tidak mengurangi beban itu.
Input: L2.E4.PORSI_AFKIR_JUAL, L2.E4.HARGA_AFKIR.

**K-15 Beban penjualan khusus engine.** Nominal rupiah per kanal per bulan, diisi langsung (tidak ada pengisi lapis khusus di PRD-06). Tidak diindeks. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L2.E4.BEBAN_JUAL_LAIN.

**K-16 Pendapatan total.** Pendapatan bersih di laporan = jumlah pendapatan neto semua produk dan kanal (K-13) + penjualan ekor culling semua flok (K-14) − penjualan ke kanal internal (nol, K-17).

**K-17 Blok yang tidak dipakai bisnis ini.** Netral bila kosong:
- kanal transfer internal antar-engine;
- pembelian bahan dalam valuta asing.

Input (semuanya kosong): L2.E4.PORSI_INTERNAL, L2.E4.HARGA_USD.

---

## C. Populasi, pertumbuhan, produksi telur, dan kapasitas kandang

**K-18 Penempatan flok di kandang.** Setiap flok ditempatkan di satu jenis kandang pada setiap bulan. Penempatan diisi sebagai **teks nama anggota kandang** (ejaan persis seperti di `anggota.csv`), per flok, dan boleh berubah antarbulan (flok pindah kandang); penempatan yang diisi untuk suatu bulan berlaku untuk seluruh ekor-hari flok pada bulan itu.
Flok **tanpa** penempatan (di paket ini `flok broiler kemitraan`, karena dipelihara di kandang plasma yang bukan anggota kandang) dikeluarkan **hanya** dari tiga hitungan per kandang: ekor-hari terisi kandang dan utilisasi (K-23), jam orang dibutuhkan kandang dan jam kurang (K-23a), serta upah borongan per ekor-hari (K-52). Flok itu tetap ikut dalam semua hitungan per flok dan dalam jumlah atas semua flok: pemakaian bahan (K-25), jumlah ekor-hari untuk tarif pool (K-29a), basis alokasi pool (K-32), dan basis alokasi upah langsung (K-33).
Kandang tanpa flok pada suatu bulan (misalnya kandang yang ditinggalkan flok pindah) tetap punya kapasitas dan jam orang tersedia; ekor-hari terisinya nol.
Input: L3.PRD06.KANDANG_FLOK (mengisi L2.E4.KANDANG_H; jangan mengisi L2.E4.KANDANG_H).

**K-19 Mutasi populasi.** Per flok, dalam ekor:
1. Ekor masuk = jumlah DOC atau pullet yang diterima bulan itu (bruto, **termasuk** yang mati saat tiba).
2. Ekor masuk hidup = ekor masuk × (1 − persen mati saat tiba).
3. Ekor tersedia = populasi akhir bulan lalu + ekor masuk hidup.
4. Ekor mati = ekor masuk × persen mati saat tiba + ekor tersedia × persen mortalitas bulanan.
5. Ekor di-culling = ekor tersedia × persen culling bulanan (ekor sakit atau kerdil disingkirkan).
6. Ekor hidup sebelum panen = ekor tersedia × (1 − persen mortalitas − persen culling).
7. Ekor dipanen atau diafkir = ekor hidup sebelum panen × porsi panen atau afkir bulan itu. Porsi kosong berarti tidak ada panen bulan itu.
8. Populasi akhir = populasi akhir bulan lalu + ekor masuk − ekor mati − ekor di-culling − ekor dipanen.

Persen mati saat tiba yang diisi untuk semua bulan hanya berpengaruh pada bulan ada ekor masuk.
Input: L3.PRD06.EKOR_DITERIMA (mengisi L2.E4.MASUK), L3.PRD06.MATI_TIBA (mengisi L2.E4.MATI_TIBA_PCT), L3.PRD06.MORT_BULANAN (mengisi L2.E4.MORT_PCT), L3.PRD06.CULL_BULANAN (mengisi L2.E4.CULL_PCT), L3.PRD06.PORSI_PANEN_AFKIR (mengisi L2.E4.PORSI_PANEN). Jangan mengisi L2.E4.MASUK, L2.E4.MATI_TIBA_PCT, L2.E4.MORT_PCT, L2.E4.CULL_PCT, dan L2.E4.PORSI_PANEN.
Saldo awal: populasi per flok (L2.E4.POP di `saldo_awal.csv`).

**K-20 Ekor-hari.** Per flok:
- Ekor-hari terisi = [populasi akhir bulan lalu + (ekor masuk − ekor mati − ekor di-culling − ekor dipanen) × porsi bulan] × hari kalender bulan itu. Porsi bulan adalah satu angka per flok per bulan yang berlaku untuk **seluruh mutasi bersih** bulan itu (masuk dan keluar bersama-sama), bukan angka terpisah per jenis mutasi. Porsi bulan kosong berarti mutasi bulan itu tidak menambah atau mengurangi ekor-hari.
- Ekor-hari produktif = ekor-hari terisi × porsi ekor dalam fase produksi (bertelur). Kosong untuk broiler dan untuk pullet yang belum bertelur.

Input: L2.E4.PORSI_BULAN, L3.PRD06.FASE_PRODUKSI (mengisi L2.E4.PORSI_PRODUKTIF; jangan mengisi L2.E4.PORSI_PRODUKTIF).

**K-21 Umur dan bobot.** Dihitung per flok pada akhir bulan, dengan dua keadaan:
- **Bulan tanpa ekor masuk** (ekor masuk nol atau kosong): umur = umur akhir bulan lalu + hari kalender; bobot rata-rata per ekor = bobot akhir bulan lalu + pertambahan bobot harian × hari kalender.
- **Bulan dengan ekor masuk** (berapa pun jumlahnya): umur = umur saat masuk + hari kalender × porsi bulan (K-20); bobot rata-rata per ekor = bobot per ekor saat masuk + pertambahan bobot harian × hari kalender × porsi bulan. Umur dan bobot populasi lama **tidak** dirata-ratakan dengan ekor baru: seluruh flok memakai angka ekor masuk. Ini berlaku juga untuk flok yang sudah berisi banyak ekor lama (misalnya flok pullet pengganti pada bulan ada pullet siap bertelur dibeli).

Umur saat masuk diisi dalam hari; untuk DOC dikosongkan (berarti 0 hari). Bobot per ekor saat masuk **tidak diisi langsung** = bobot DOC atau pullet dalam gram ÷ 1.000 (tanpa susut perjalanan). Pertambahan bobot harian per ekor **tidak diisi langsung** = pertambahan dalam gram per hari ÷ 1.000.
- Bobot hidup populasi = populasi akhir (K-19) × bobot rata-rata akhir bulan.
- Bobot hidup dipanen = ekor dipanen (K-19) × bobot rata-rata **akhir bulan itu** (angka yang sama, bukan bobot tengah bulan). Panen broiler yang terjadi sepanjang bulan tetap dinilai pada bobot akhir bulan.

Input: L3.PRD06.UMUR_MASUK_HARI (mengisi L2.E4.UMUR_MASUK), L3.PRD06.BOBOT_DOC_G (÷ 1.000 mengisi L2.E4.BOBOT_MASUK), L3.PRD06.ADG_G (÷ 1.000 mengisi L2.E4.ADG). Jangan mengisi L2.E4.UMUR_MASUK, L2.E4.BOBOT_MASUK, dan L2.E4.ADG.
Saldo awal: umur (L2.E4.UMUR) dan bobot rata-rata per ekor (L2.E4.BOBOT) per flok; bobot hidup populasi (L2.E4.KG_HIDUP = populasi awal × bobot awal, hanya dipakai pos memo).

**K-22 Produksi telur dan keluaran flok.** Per flok:
- Butir telur = ekor-hari produktif (K-20) × produksi harian (HDP, butir per ekor **produktif** per hari) × (1 + skenario volume). HDP dikalikan ke ekor-hari **produktif**, bukan ke ekor-hari terisi; jadi angka HDP yang diisi adalah butir per ekor dalam fase produksi per hari.
- Telur dalam kg = butir × berat telur per butir dalam gram ÷ 1.000.
- Keluaran flok dalam kg = telur dalam kg + bobot hidup dipanen (K-21). Angka ini basis alokasi pool 8 (K-29).

Flok broiler dan flok pullet yang belum bertelur tidak punya produksi telur (fase produksi kosong). Standar HDP strain hanya untuk pos memo (bagian O).
Input: L3.PRD06.HDP (mengisi L2.E4.HASIL_EKOR_HARI), L3.PRD06.BERAT_TELUR_G (÷ 1.000 mengisi L2.E4.BERAT_HASIL), L3.PRD06.HDP_STD (memo). Jangan mengisi L2.E4.HASIL_EKOR_HARI dan L2.E4.BERAT_HASIL.

**K-22a Shift tambahan.** Engine E4 **tidak punya** blok shift tambahan: tidak ada shift cadangan, tidak ada biaya shift, dan tidak ada pembulatan ke atas. Kekurangan jam anak kandang ditutup pekerja harian per jam (K-23a, K-52), tanpa jenjang.

**K-23 Kapasitas dan utilisasi kandang.**
- Kapasitas ekor-hari kandang = jumlah kandang × kapasitas ekor per kandang × (hari kalender − hari kandang kosong).
- Ekor-hari terisi kandang = jumlah ekor-hari terisi (K-20) semua flok yang pada bulan itu ditempatkan di kandang itu (K-18).
- Utilisasi rata-rata = jumlah ekor-hari terisi semua kandang ÷ jumlah kapasitas ekor-hari semua kandang. Ini rasio dua jumlah, **bukan** rata-rata utilisasi per kandang dan bukan utilisasi tertinggi. Flok tanpa penempatan tidak masuk pembilang. Nilainya boleh di atas 1; kelebihan hanya memunculkan cek kapasitas (memo).

Input: L3.PRD06.JML_KANDANG (mengisi L2.E4.JML_KANDANG), L3.PRD06.KAP_KANDANG (mengisi L2.E4.KAP_EKOR), L3.PRD06.HARI_KOSONG_KDG (mengisi L2.E4.HARI_KOSONG). Jangan mengisi L2.E4.JML_KANDANG, L2.E4.KAP_EKOR, dan L2.E4.HARI_KOSONG.

**K-23a Jam orang dan kekurangan jam.**
- Jam orang flok = ekor-hari terisi flok (K-20) × jam orang per ekor-hari flok itu. Dihitung untuk **setiap** flok, juga flok tanpa penempatan.
- Jam orang dibutuhkan kandang = jumlah jam orang semua flok yang ditempatkan di kandang itu.
- Kebutuhan anak kandang = jumlah kandang × anak kandang per kandang. Jam orang tersedia kandang = kebutuhan anak kandang × jam kerja per orang per hari × **hari kerja** (K-05).
- Jam kurang kandang = jam orang dibutuhkan − jam orang tersedia, **minimal nol**, dihitung per kandang (kelebihan jam di satu kandang tidak menutup kekurangan kandang lain). Jam kurang dibayar dengan tarif jam harian (K-52).

Jumlah pekerja harian hanya dipakai cek kecukupan operator (memo).
Input: L3.PRD06.JAM_ORANG_EKOR_HARI_L3 (mengisi L2.E4.JAM_ORANG_EKOR_HARI; jangan mengisi L2.E4.JAM_ORANG_EKOR_HARI), L2.E4.ORANG_PER_KANDANG, L2.E4.JAM_ORANG_HARI, L2.E4.HC_HARIAN.

---

## D. Pakan, OVK, sekam, dan pembelian DOC atau pullet

**K-24 Pemakaian bahan per ekor-hari dan per ekor masuk.**
- Pemakaian per ekor-hari, per flok × bahan, **tidak diisi langsung** = pakan dalam gram per ekor per hari ÷ 1.000 (menjadi kg) **ditambah** OVK per ekor per hari (dalam satuan belinya, tanpa dibagi). Untuk bahan pakan, isian OVK dikosongkan; untuk vaksin, obat dan vitamin, desinfektan, dan sekam, isian pakan dikosongkan. Sekam dan litter diisi lewat isian OVK.
- Pemakaian sekali per ekor masuk, per flok × bahan = dosis vaksin (atau obat) per ekor masuk.

Input: L3.PRD06.PAKAN_G_EKOR_HARI, L3.PRD06.OVK_EKOR_HARI (hasilnya mengisi L2.E4.KONS_EKOR_HARI), L3.PRD06.DOSIS_VAKSIN_MASUK (mengisi L2.E4.DOSIS_MASUK). Jangan mengisi L2.E4.KONS_EKOR_HARI dan L2.E4.DOSIS_MASUK.

**K-25 Pemakaian bahan.** Per flok × bahan:
- Pemakaian standar = ekor-hari terisi (K-20) × pemakaian per ekor-hari + ekor masuk (K-19 butir 1, bruto, **termasuk** yang mati saat tiba) × pemakaian per ekor masuk.
- Pemakaian rencana = pemakaian standar × (1 + persen selisih pemakaian bahan itu: tumpah dan sisa).

Pemakaian per bahan = jumlah pemakaian rencana semua flok. Penanda pakan hanya membentuk rasio konversi pakan (memo) dan tidak menggerakkan uang.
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
- Harga rata-rata = (saldo Rp akhir bulan lalu + nilai pembelian bulan itu) ÷ (stok unit akhir bulan lalu + unit dibeli). Bila pembagi nol, harga rata-rata nol.
- Nilai bahan dipakai = pemakaian bahan × harga rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − nilai bahan dipakai.
- Biaya bahan per flok × bahan = pemakaian rencana flok itu (K-25) × harga rata-rata bahan. Pakan dan OVK per flok = jumlahnya atas semua bahan.

Saldo awal: saldo Rp per bahan (L2.E4.SALDO_BAHAN) dan stok unit per bahan (L2.E4.STOK_UNIT), dua-duanya diisi.

**K-28 Pembelian DOC dan pullet.**
- Harga per ekor masuk diisi langsung per flok per bulan (rupiah per ekor DOC atau pullet, tanpa PPN).
- Pembelian ternak per flok = ekor masuk (bruto, termasuk yang mati saat tiba) × harga per ekor.

Pembelian ternak tidak diindeks, tidak terkena skenario. Nilainya langsung menambah aset biologis (K-35), tidak lewat persediaan. Bersama nilai pembelian bahan (K-26), ia adalah "pembelian bahan dan ternak" yang dipakai PPN masukan (K-81) dan utang usaha (K-91).
Input: L3.PRD06.HARGA_DOC (mengisi L2.E4.HARGA_MASUK; jangan mengisi L2.E4.HARGA_MASUK).

---

## E. Upah langsung, overhead peternakan, aset biologis, persediaan hasil, dan beban pokok

**K-29 Pool biaya peternakan.** Sembilan pool, dengan sifat dan basis alokasi. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti peternakan (farm).

| No | Pool | Isi | Sifat | Basis alokasi ke flok |
|---|---|---|---|---|
| 1 | SDM tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) | SEMI | jam orang flok (K-23a) |
| 2 | Staf farm | Biaya SDM kelompok STAF_PABRIK | TETAP | jam orang flok |
| 3 | Penyusutan kandang dan peralatan | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK | TETAP | luas kandang flok |
| 4 | Listrik dan air kandang | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | ekor-hari terisi flok (K-20) |
| 5 | Pemeliharaan kandang dan peralatan | Dasar × indeks inflasi | TETAP | luas kandang flok |
| 6 | Sanitasi, biosekuriti, dan limbah | Bagian dasar: dasar × indeks inflasi | SEMI | ekor-hari terisi flok |
| 7 | Rumah tangga dan keamanan farm | Dasar × indeks inflasi | TETAP | jam orang flok |
| 8 | Laboratorium dan diagnostik kesehatan hewan | Dasar × indeks inflasi | TETAP | keluaran flok dalam kg (K-22) |
| 9 | Asuransi ternak dan kandang | Dasar × indeks inflasi | TETAP | ekor-hari terisi flok |

Basis jam orang dan ekor-hari dihitung per flok, termasuk flok tanpa penempatan kandang (K-18). Luas kandang diisi per flok (m²); flok tanpa isian luas tidak mendapat bagian pool 3 dan pool 5. Porsi biaya bersama engine = 100% karena paket hanya berisi satu engine; isian ini **wajib 1** (kosong berarti nol, bukan 1).
Input: L2.E4.POOL_LISTRIK_DASAR, L2.E4.POOL_PEML_KDG_DASAR, L2.E4.POOL_SANITASI_DASAR, L2.E4.POOL_RT_FARM_DASAR, L2.E4.POOL_LAB_KESEHATAN_DASAR, L2.E4.POOL_ASURANSI_TERNAK_DASAR, L3.PRD06.LUAS_KANDANG_FLOK (mengisi L2.E4.LUAS_H; jangan mengisi L2.E4.LUAS_H), L2.E4.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4 dan pool 6 boleh punya tarif per **ekor-hari**, pada harga Desember 2026. Bagian mengikuti kegiatan pool itu = tarif × jumlah ekor-hari terisi **semua flok** bulan itu (K-20; jumlah atas flok, termasuk flok tanpa penempatan, bukan jumlah atas kandang) × indeks inflasi, dan untuk pool 4 juga × (1 + skenario energi). Tarif kosong pada suatu bulan berarti bagian ini nol pada bulan itu.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk overhead farm tunai (pool 4–9), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke flok menurut porsi ekor-hari terisi flok terhadap jumlah ekor-hari semua flok, tanpa faktor serap. Ia menambah overhead per flok (K-32 butir 5).

Input: L2.E4.POOL_LISTRIK_TARIF, L2.E4.POOL_SANITASI_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4 dan 6: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E4.POOL_VAR_PCT.

**K-31 Kapasitas normal dan beban kapasitas menganggur.** Faktor serap = min(1; utilisasi rata-rata kandang (K-23) ÷ utilisasi kandang normal). Bagian tetap yang diserap flok = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap (jumlah bagian tetap semua pool − jumlah yang diserap) dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu; tidak masuk aset biologis atau persediaan.
Input: L2.E4.KAP_NORMAL.

**K-32 Urutan dan cara alokasi overhead.**
1. Kumpulkan sembilan pool (K-29; untuk pool 4 dan 6 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke flok menurut porsi basis flok itu terhadap jumlah basis semua flok (lihat tabel K-29). Flok tanpa keluaran pada suatu bulan (misalnya pullet yang belum bertelur dan tidak dipanen) tidak mendapat bagian pool 8 bulan itu. Bila jumlah basis suatu pool atas semua flok nol pada suatu bulan, seluruh (variabel + tetap terserap) pool itu ikut dibebankan ke beban kapasitas menganggur bulan itu.
5. Tambahkan bagian mengikuti kegiatan per flok (K-29a). Hasilnya **overhead per flok**.

Tidak ada alokasi bertahap antarpool.

**K-33 Upah langsung per flok.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan, upah harian dan borongan, THR, bonus, BPJS) × porsi biaya bersama (= 1) dialokasikan ke flok menurut porsi jam orang flok (K-23a) terhadap jumlah jam orang semua flok, termasuk flok tanpa penempatan kandang. Tidak terkena faktor serap.

**K-34 Biaya flok bulan itu dan kapitalisasi.** Per flok:
- Biaya flok bulan itu = pakan dan OVK (K-27) + upah langsung (K-33) + overhead (K-32). Pembelian DOC atau pullet (K-28) dan biaya kemitraan (K-35b) **tidak** termasuk di sini. Upah langsung dan overhead bersama-sama disebut **biaya konversi** (dipakai untuk akun TB `BIAYA_DISERAP`, bagian O).
- Biaya dikapitalisasi ke aset biologis = biaya flok × porsi biaya dikapitalisasi menurut fase.
- Biaya langsung menjadi biaya telur = biaya flok × (1 − porsi dikapitalisasi); diteruskan ke persediaan hasil pada bulan itu (K-36a).

Porsi dikapitalisasi diisi 1 pada flok broiler dan pullet yang belum bertelur, di antara 0 dan 1 pada pullet yang mulai bertelur, dan kosong (berarti 0) pada layer yang berproduksi penuh.
Input: L3.PRD06.PORSI_KAPITAL_FASE (mengisi L2.E4.PORSI_KAPITAL; jangan mengisi L2.E4.PORSI_KAPITAL).

**K-35 Aset biologis menurut biaya akumulasi.** Per flok, berurutan:
1. Biaya tersedia = saldo biaya akumulasi akhir bulan lalu + pembelian DOC atau pullet bulan itu (K-28) + biaya dikapitalisasi bulan itu (K-34).
2. Biaya akumulasi per ekor = biaya tersedia ÷ (populasi akhir bulan lalu + ekor masuk bruto). Bila pembagi nol, biaya per ekor nol.
3. Beban kematian dan culling = (ekor mati + ekor di-culling, K-19) × biaya per ekor. Langsung ke beban pokok penjualan bulan itu (K-37).
4. Biaya akumulasi ayam dipanen atau diafkir = ekor dipanen × biaya per ekor.
5. Sisa hari produksi = umur afkir flok − umur akhir bulan itu (K-21) + hari kalender bulan itu, **paling sedikit** hari kalender bulan itu.
6. Porsi amortisasi bulan itu = porsi ekor dalam fase produksi (K-20) × hari kalender ÷ sisa hari produksi. Flok tanpa fase produksi (broiler, pullet belum bertelur) tidak diamortisasi.
7. Amortisasi = (biaya tersedia − beban kematian dan culling − biaya ayam dipanen) × porsi amortisasi. Amortisasi menjadi biaya telur (K-36a), bukan beban langsung dan bukan penyusutan (K-101).
8. Saldo biaya akumulasi akhir = biaya tersedia − beban kematian dan culling − biaya ayam dipanen − amortisasi.

Input: L3.PRD06.UMUR_AFKIR_HARI (mengisi L2.E4.UMUR_AFKIR; jangan mengisi L2.E4.UMUR_AFKIR).
Saldo awal: L2.E4.BIO_BIAYA per flok.

**K-35a Pengukuran nilai wajar.** Tiap flok punya porsi yang diukur dengan nilai wajar (pilihan kebijakan; kosong berarti seluruhnya memakai biaya akumulasi dan blok ini nol untuk flok itu).
- Nilai wajar dikurangi biaya menjual = bobot hidup populasi akhir bulan (K-21) × harga wajar per kg hidup × (1 − persen biaya untuk menjual), untuk seluruh flok.
- Saldo penyesuaian nilai wajar akhir bulan = porsi nilai wajar × (nilai wajar dikurangi biaya menjual − saldo biaya akumulasi **akhir** bulan itu, K-35 butir 8). Boleh negatif.
- Penyesuaian dilepas saat panen = porsi nilai wajar × [bobot hidup dipanen (K-21) × harga wajar per kg × (1 − persen biaya menjual) − biaya akumulasi ayam dipanen (K-35 butir 4)]. Jumlah ini pindah ke persediaan hasil (K-36a), sehingga ayam dipanen masuk persediaan pada nilai wajarnya untuk porsi itu.
- Keuntungan (kerugian) nilai wajar bulan itu = saldo penyesuaian akhir − saldo penyesuaian akhir bulan lalu + penyesuaian dilepas saat panen. Disajikan di pendapatan (beban) lain-lain (K-100) dan nonkas.
- Aset biologis tercatat per flok = saldo biaya akumulasi + saldo penyesuaian nilai wajar. Jumlahnya atas semua flok adalah "aset operasi lain engine" (K-95).

Harga wajar dan persen biaya menjual tidak diindeks dan tidak terkena skenario.
Input: L2.E4.HARGA_WAJAR, L2.E4.BIAYA_JUAL_NW, L2.E4.PORSI_NW.
Saldo awal: L2.E4.ADJ_NW per flok.

**K-35b Kemitraan plasma.** Biaya kemitraan per flok = bobot hidup dipanen (K-21) × tarif kemitraan per kg hidup. Diisi hanya pada flok kemitraan; tidak diindeks. DOC, pakan, dan OVK flok kemitraan tetap ditanggung perusahaan lewat K-25 sampai K-28. Biaya kemitraan masuk persediaan hasil bersama ayam dipanen (K-36a) dan menjadi beban pokok saat produk terjual. Saldo utang plasma = jumlah biaya kemitraan semua flok **bulan itu** × hari pembayaran plasma ÷ hari kalender; sisanya dianggap dibayar tunai bulan itu. Tanpa PPN, tidak masuk utang usaha atau utang lain-lain. Utang plasma adalah "liabilitas operasi lain engine" (K-96).
Input: L3.PRD06.TARIF_PLASMA_KG (mengisi L2.E4.TARIF_PLASMA), L3.PRD06.HARI_BAYAR_PLASMA (mengisi L2.E4.HARI_BAYAR_PLASMA). Jangan mengisi L2.E4.TARIF_PLASMA dan L2.E4.HARI_BAYAR_PLASMA.
Saldo awal: L2.E4.UTANG_PLASMA.

**K-36 Varians biaya flok.** Pada bulan BP varians nol, sehingga biaya flok bulan itu (K-34) tidak dikurangi apa pun.
Input: L2.E4.COGM_KARTU, L2.E4.COGM_GL (kosong pada bulan BP).

**K-36a Produk jadi dan biaya yang masuk persediaan hasil.** Per flok:
- Biaya telur = biaya langsung menjadi biaya telur (K-34) + amortisasi (K-35 butir 7).
- Biaya ayam dipanen yang pindah ke persediaan = biaya akumulasi ayam dipanen (K-35 butir 4) + penyesuaian dilepas saat panen (K-35a) + biaya kemitraan (K-35b).

Per flok × produk:
- Produk jadi (kg) = (telur dalam kg (K-22) × bauran grade produk itu + bobot hidup dipanen (K-21) × bauran produk panen itu) × (1 − persen susut pengolahan produk itu).
- Biaya masuk persediaan = biaya telur × bauran grade produk itu + biaya ayam dipanen yang pindah × bauran produk panen itu. Susut pengolahan mengurangi kg, **bukan** biaya; biaya gabungan dibagi menurut bauran (porsi bobot), bukan menurut nilai jual. Jadi semua grade telur satu flok, termasuk telur retak dan reject, mendapat biaya per kg yang sama.

Produk jadi per produk dan biaya masuk per produk = jumlah atas semua flok.
- Bauran grade tiap flok yang punya biaya telur harus berjumlah 1 atas produk (termasuk porsi telur retak dan reject); bauran produk panen tiap flok yang punya panen harus berjumlah 1 atas produk. Bila tidak, sebagian biaya hilang dari persediaan.
- Persen susut pengolahan diisi langsung di engine per produk (tidak ada pengisi lapis khusus); di paket ini dikosongkan (nol).

Input: L3.PRD06.BAURAN_GRADE (mengisi L2.E4.BAURAN_HASIL), L3.PRD06.BAURAN_PANEN_PRODUK (mengisi L2.E4.BAURAN_PANEN), L2.E4.SUSUT_PROSES (kosong). Jangan mengisi L2.E4.BAURAN_HASIL dan L2.E4.BAURAN_PANEN.

**K-36b Persediaan hasil: stok, volume jual, dan rata-rata tertimbang bulanan.** Per produk, dalam kg:
- Stok target akhir = produk jadi **bulan itu** (K-36a) × hari stok produk ÷ hari kalender. (Bukan produksi bulan berikut.) Produk tanpa hari stok (ayam hidup dan ayam afkir) tidak distok: seluruh pasokan terjual bulan itu.
- Susut persediaan (kg) = stok akhir bulan lalu × persen susut persediaan.
- Volume jual = stok akhir bulan lalu + produk jadi − stok target akhir − susut persediaan, **minimal nol**.
- Stok akhir = stok akhir bulan lalu + produk jadi − volume jual − susut persediaan.
- Biaya rata-rata per kg = (saldo Rp akhir bulan lalu + biaya masuk persediaan bulan itu) ÷ (stok kg akhir bulan lalu + produk jadi bulan itu). Bila pembagi nol, biaya per kg nol.
- Beban pokok produk terjual = volume jual × biaya rata-rata.
- Beban susut persediaan = susut persediaan (kg) × biaya rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + biaya masuk persediaan − beban pokok produk terjual − beban susut persediaan.

Input: L3.PRD06.UMUR_STOK_HARI (mengisi L2.E4.DIO_STOK), L3.PRD06.SUSUT_STOK_PCT (mengisi L2.E4.SUSUT_PCT). Jangan mengisi L2.E4.DIO_STOK dan L2.E4.SUSUT_PCT.
Saldo awal: stok kg per produk (L2.E4.STOK_KG) dan saldo Rp per produk (L2.E4.SALDO_HASIL), dua-duanya diisi.

**K-37 Beban pokok penjualan di laporan.** Jumlah atas semua produk dari beban pokok produk terjual (K-36b)
- \+ beban kapasitas menganggur (K-31, termasuk pool tanpa basis menurut K-32 butir 4)
- \+ beban kematian dan culling semua flok (K-35 butir 3)
- \+ beban susut persediaan semua produk (K-36b)
- \+ varians (nol, K-36).

Pakan, OVK, upah, overhead, pembelian DOC dan pullet, amortisasi aset biologis, dan biaya kemitraan **tidak** muncul sendiri di beban pokok; pengaruhnya lewat aset biologis dan persediaan hasil. Keuntungan (kerugian) nilai wajar ada di pendapatan (beban) lain-lain, bukan beban pokok.
