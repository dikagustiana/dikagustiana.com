# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-07 (peternakan ruminansia: penggemukan sapi, sapi perah, serta kambing dan domba)

Paket: lapis 1 umum, engine E4 (kohort biologis: kelompok ternak dipelihara, tumbuh, menghasilkan, lalu dipanen), lapis khusus PRD-07.
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N sama dengan kebijakan lapis umum yang sudah teruji di back test PRD-03, dengan penyesuaian pada kalimat yang menyebut apa yang diekspor engine; bagian B sampai E khusus engine E4 dan PRD-07.

---

## A. Konvensi umum

**K-01 Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan produk adalah **kg** (susu diukur dalam liter lalu diubah ke kg); ternak dihitung dalam ekor dan ekor-hari; ransum dalam kg segar; obat dan vaksin dalam satuan belinya. Tidak ada pembulatan di langkah antara (ekor boleh pecahan); hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, harga bakalan, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03 Nilai bulan berikut di bulan terakhir.** Stok target bahan (K-26) memakai pemakaian bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06 Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians biaya kelompok ternak (K-36) dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07 Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dan semua pool overhead peternakan tunai, baik dasar maupun tarif pool (K-29, K-29a).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan upah borongan per ekor-hari (K-52).
- Tidak diindeks (nilai nominal bulan itu): harga jual, harga bahan, harga bakalan, harga jual afkir, harga wajar per kg hidup, tarif kemitraan plasma, ongkos kirim per kg, listing, beban penjualan khusus engine, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08 Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: hasil berulang dalam liter (SKEN_VOL; **bukan** ke ekor dipanen dan bukan langsung ke volume jual); harga jual daftar dan harga jual afkir (SKEN_HARGA); harga bahan, tidak termasuk harga bakalan (SKEN_BAHAN); pool listrik dan air kandang, baik bagian dasar maupun bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan upah borongan per ekor-hari (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09 Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu; di PRD-07 tidak ada pembelian valas (K-17). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E4.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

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

---

## F. Beban penjualan

**K-40 Pengiriman.** Volume jual per kanal (K-10: jumlah kg semua produk di kanal itu; retur tidak mengurangi kg) × ongkos kirim per kg kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.KIRIM_UNIT.

**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44 Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban penjualan khusus engine semua kanal (K-15). Beban penjualan khusus engine kena PPN masukan dan masuk utang lain-lain. Engine ini tidak punya biaya tarik atau musnah retur.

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

**K-50 Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (anak kandang bulanan), TIDAK_LANGSUNG, STAF_PABRIK (staf farm), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-07). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52 Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jumlah jam kurang semua pen (K-23a) × tarif jam harian + jumlah atas pen dari (ekor-hari terisi pen itu, K-23 × upah borongan per ekor-hari pen itu)) × indeks upah × (1 + skenario upah). Engine ini tidak mengenal basis upah per pen: kedua bagian dihitung untuk setiap pen, dan pen tanpa upah borongan dikosongkan tarifnya. Jam yang tertutup anak kandang bulanan tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG. Engine ini tidak punya biaya shift tambahan (K-22a).
Input: L1.9.TARIF_JAM_HARIAN, L3.PRD07.UPAH_EKOR_HARI_TARIF (mengisi L2.E4.TARIF_UPAH_EKOR; jangan mengisi L2.E4.TARIF_UPAH_EKOR).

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
- LANGSUNG ke upah langsung per kelompok ternak (K-33), lalu ke aset biologis atau biaya hasil (K-34);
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
- PABRIK (kandang dan peralatan farm) ke pool penyusutan (pool 3, K-29), lalu lewat overhead per kelompok ke aset biologis atau persediaan hasil, atau ke beban kapasitas menganggur;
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

**K-66 Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead peternakan tunai, yaitu pool 4–9 termasuk bagian bertarif K-29a) bulan itu × hari akrual ÷ hari kalender. Beban penjualan khusus engine, pembelian ternak, dan biaya kemitraan tidak masuk dasar akrual. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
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

**K-80 PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (K-13: setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan ekor culling (K-14, seluruhnya kena PPN). PPN keluaran = dasar × tarif PPN.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81 PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan dan ternak + dasar pembelian non-bahan + belanja modal. Pembelian bahan dan ternak = jumlah nilai pembelian semua bahan (K-26) + jumlah pembelian ternak semua kelompok (K-28). Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead peternakan tunai (pool 4–9, bagian dasar dan bagian bertarif K-29a) + pengiriman + promosi + listing + beban penjualan khusus engine (K-15). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya kemitraan plasma, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82 Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Saldo kurang bayar disajikan sebagai liabilitas, dan saldo lebih bayar sebagai aset (pajak dibayar di muka).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84 Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo positif disajikan sebagai utang pajak, saldo negatif sebagai aset (pajak dibayar di muka). Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85 Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo positif disajikan sebagai aset, negatif sebagai liabilitas.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-07 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90 Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu (K-13) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN; penjualan ekor culling (K-14) tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91 Utang usaha bahan dan ternak.** Saldo = pembelian bahan dan ternak bulan itu (K-81: nilai pembelian bahan + pembelian ternak) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94 Persediaan di neraca.** Persediaan = jumlah saldo persediaan bahan semua bahan (K-27) + jumlah saldo persediaan hasil semua produk (K-36b). Tidak ada barang dalam proses dan tidak ada cadangan penurunan nilai. Aset biologis **bukan** bagian persediaan (K-95).

**K-95 Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-07; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset biologis tercatat semua kelompok: biaya akumulasi + penyesuaian nilai wajar, K-35 dan K-35a) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + pajak dibayar di muka (PPN lebih bayar, PPh badan lebih bayar, PPh final dibayar di muka).

**K-96 Liabilitas modal kerja.** Utang usaha bahan + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (bila kurang bayar) + utang PPN (bila kurang bayar) + utang PPh final + provisi + liabilitas operasi lain engine (utang plasma, K-35b).

---

## N. Laporan

**K-100 Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, dikurangi beban provisi, ditambah keuntungan (kerugian) nilai wajar aset biologis semua kelompok (K-35a)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101 Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + amortisasi aset lain engine (nol), yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang masih melekat di aset biologis dan persediaan. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka dan amortisasi aset biologis (K-35) bukan bagian penyusutan.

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

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), pembayaran biaya dibayar di muka, pembelian ternak (termasuk induk), dan pembayaran plasma berada di operasi. Amortisasi aset biologis dan keuntungan (kerugian) nilai wajar tidak punya baris penyesuaian sendiri: keduanya nonkas dan ternetralkan lewat perubahan aset modal kerja (aset biologis dan persediaan hasil).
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

## O. Lapis khusus PRD-07 dan pos engine yang tidak memengaruhi laporan
Analisis per ekor, per kg, dan per ekor-hari di lapis khusus (biaya bakalan per kg hidup masuk, biaya pakan per ekor, biaya ransum per kg bahan kering, biaya pakan per ekor-hari, konversi pakan bahan kering, beban kematian ternak, biaya akumulasi per kg hidup, aset biologis ternak, persediaan pakan dan obat, biaya per liter susu, persediaan susu, berat jual rata-rata, hari pelihara, nilai jual per ekor, biaya akumulasi per ekor, biaya per kg jual, margin per ekor, beban pokok penjualan ternak, pendapatan ternak dan susu, utilisasi pen, upah per ekor-hari, overhead per ekor-hari, upah dan overhead per ekor) adalah memo atau subtotal ulang. Begitu juga di engine: ekor masuk kumulatif, ekor mati dan culling kumulatif, deplesi kumulatif, bobot hidup masuk, pertambahan bobot, hasil berulang kumulatif, utilisasi per pen, kebutuhan anak kandang, pakan dipakai dan konversi pakan, pemisahan aset biologis belum menghasilkan dan menghasilkan, nilai tercatat bagian bernilai wajar, porsi ekor dipanen, harga bersih per kg, bagian variabel beban pokok, overhead variabel per kelompok, dan semua cek (kapasitas pen, mutasi bahan, mutasi persediaan hasil, alokasi habis, bauran menutup biaya, kecukupan operator). Pos-pos ini tidak masuk KUNCI.
Beberapa pos memo adalah rasio yang pembaginya bisa nol (mis. konversi pakan kelompok yang bobotnya tidak bertambah, deplesi kumulatif kelompok tanpa ekor masuk kumulatif, biaya bakalan per kg pada bulan tanpa ekor masuk). Pos seperti itu boleh tidak terhitung; ia tidak dipakai pos laporan mana pun.
Pembanding aktual (pemakaian bahan menurut buku besar, biaya kelompok menurut kartu biaya dan buku besar, aset biologis menurut buku besar, konversi pakan menurut rekap performa, ransum dikirim ke pen, ekor hitung fisik, biaya akumulasi menurut register kelompok) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E4.PAKAI_GL, L2.E4.COGM_KARTU, L2.E4.COGM_GL, L2.E4.BIO_GL, L2.E4.FCR_AKTUAL, L3.PRD07.PAKAN_GUDANG, L3.PRD07.EKOR_FISIK, L3.PRD07.REG_BIO_KELOMPOK.

**Akun TB `BIAYA_DISERAP` dan hubungan kontrol TB.** Saldo akun laba rugi di TB = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif.
- Gaji, upah, penyusutan, dan overhead peternakan dicatat penuh di akun menurut sifatnya. Bagian yang dibebankan ke kelompok masuk aset biologis atau persediaan hasil, lalu menjadi beban pokok. `BIAYA_DISERAP` adalah pengurang beban yang mencegah biaya itu tercatat dua kali.
- Isi per bulan = jumlah atas **semua** kelompok dari biaya konversi (K-34), yaitu upah langsung per kelompok (K-33) + overhead per kelompok (K-32, termasuk bagian mengikuti kegiatan, K-29a). Yang dipakai adalah biaya konversi **seluruhnya**, baik yang dikapitalisasi ke aset biologis maupun yang langsung menjadi biaya hasil; porsi dikapitalisasi tidak dikalikan di sini.
- Tidak termasuk: pakan, obat, dan bahan pemeliharaan (K-27); pembelian ternak (K-28); biaya kemitraan (K-35b); beban kematian dan amortisasi aset biologis (K-35); penyesuaian nilai wajar (K-35a); beban kapasitas menganggur (K-31).
- Tanda dan saldo: akun ini bersaldo **kredit**, jadi ditulis **negatif**, dan kumulatif sejak Januari. Nilainya mengikuti biaya pemeliharaan bulan itu, bukan penjualan. Selisihnya dengan biaya konversi yang sudah sampai ke beban pokok adalah perubahan biaya konversi di aset biologis dan persediaan hasil.
- Pemeriksaan: isi per bulan juga sama dengan biaya SDM kelompok LANGSUNG + jumlah biaya sembilan pool (K-29, termasuk bagian mengikuti kegiatan) − beban kapasitas menganggur.

Hubungan kontrol TB setiap bulan: jumlah semua akun neraca (aset, liabilitas, ekuitas; saldo laba sudah memuat laba sampai bulan itu) = nol. Jumlah semua akun laba rugi = minus laba bersih kumulatif + saldo akun `IDLE`. `IDLE` (K-31) satu-satunya akun yang masih mencatat ulang biaya tanpa akun lawan: overhead tetap yang tidak terserap sudah tercatat menurut sifat.

---

## P. Anggota dimensi dan syarat skenario

**Anggota dimensi engine** (ditulis di `anggota.csv` dengan lingkup `E4`; daftar ini mengisi L2.E4.KOHORT, L2.E4.KANDANG, L2.E4.PRODUK, L2.E4.KANAL, L2.E4.BAHAN, L2.E4.POOL dan menggantikan daftar di L3.PRD07.KOHORT, L3.PRD07.KANDANG, L3.PRD07.PRODUK, L3.PRD07.KANAL, L3.PRD07.BAHAN). Nama berikut **wajib persis** kecuali kanal:
- kelompok `h`, berurutan: `kelompok penggemukan sapi`, `kelompok induk perah`, `kelompok kambing dan domba`. Nama `kelompok induk perah` dirujuk rumus harga jual (K-11);
- pen `s`: `pen penggemukan`, `kandang induk perah`, `kandang kambing dan domba`. Nama ini juga nilai teks isian penempatan (K-18);
- produk `p`: `ternak hidup jual`, `karkas dan daging`, `susu segar mutu baik`, `susu segar mutu standar`. Nama `karkas dan daging` dirujuk rumus susut pengolahan (K-36a);
- bahan `m`: `hijauan`, `konsentrat`, `silase`, `mineral dan premiks`, `obat dan vitamin`, `vaksin`, `alas kandang`;
- kanal `c` (nama bebas, generik; anjuran): `pedagang ternak dan jagal`, `rumah potong dan pengolah daging`, `pengolah susu dan koperasi`, `ritel dan horeka`;
- pool `g`, **wajib sembilan dan berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf farm`, `penyusutan kandang`, `listrik dan air kandang`, `pemeliharaan kandang`, `sanitasi dan biosekuriti`, `rumah tangga farm`, `laboratorium kesehatan`, `asuransi ternak`. Porsi variabel pool (K-30) diisi menurut nama ini.

**Nama yang wajib persis di lapis umum** (dirujuk rumus engine; lingkup `L1`):
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM`;
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM`.

Dimensi lapis umum lain mengikuti pola `PRD-03/masukan/anggota.csv`.

**Pembagi yang wajib tidak nol** (bila nol, mesin memberi galat, bukan nol):
- berat per liter susu `kelompok induk perah` di setiap bulan (K-11);
- kapasitas ekor-hari tiap pen: jumlah pen dan kapasitas per pen tidak nol, hari kosong di bawah hari kalender (K-23);
- stok awal + unit dibeli tiap bahan di setiap bulan, juga bahan yang tidak dipakai (K-27);
- utilisasi kandang normal (K-31);
- jumlah atas semua kelompok dari: jam orang, ekor-hari terisi, luas pen, dan keluaran dalam kg, di setiap bulan (K-32, K-33); jadi harus ada susu atau panen di setiap bulan;
- populasi akhir bulan lalu + ekor masuk tiap kelompok di setiap bulan (K-35): tidak ada kelompok yang kosong, dan tidak ada kelompok yang dipanen habis sebelum bulan terakhir;
- stok kg akhir bulan lalu + produk jadi tiap produk di setiap bulan (K-36b): setiap produk mendapat produksi di setiap bulan.

Saldo awal ekor masuk kumulatif per kelompok (L2.E4.MASUK_KUM) diisi tidak nol supaya pos memo deplesi terhitung; nilainya tidak memengaruhi laporan.

**Syarat skenario** (supaya kunci menguji semua kebijakan di atas):
1. Tiga bulan, Januari sampai Maret 2027, semua berstatus BP. Tiga kelompok, tiga pen, empat produk, paling sedikit dua kanal (anjuran empat), tujuh bahan, sembilan pool.
2. Semua kelompok punya populasi awal, umur awal, bobot awal, dan saldo biaya akumulasi awal. Mortalitas bulanan dan culling tidak nol di semua kelompok.
3. `kelompok penggemukan sapi` menerima ekor masuk di **satu atau dua** bulan (tidak di ketiga bulan), dengan persen mati saat tiba, susut perjalanan, dosis karantina, harga bakalan, dan pertambahan bobot harian tidak nol, serta porsi bulan di antara 0 dan 1 (bukan 0 dan bukan 1). `kelompok induk perah` **tidak** menerima ekor masuk sepanjang horizon. Dengan begitu kedua keadaan K-21 teruji.
4. Panen: porsi ekor dijual selalu di bawah 1; berbeda antarbulan; paling sedikit satu kelompok tidak panen di paling sedikit satu bulan; di setiap bulan kedua produk ternak (`ternak hidup jual` dan `karkas dan daging`) mendapat produksi. `kelompok induk perah` punya afkir (porsi dijual kecil) di paling sedikit satu bulan. Persentase karkas di bawah 1.
5. Susu: `kelompok induk perah` punya porsi laktasi di antara 0 dan 1, liter per ekor per hari, berat per liter **tidak sama dengan 1**, bauran mutu ke dua produk susu berjumlah 1, porsi biaya dikapitalisasi kosong, dan umur afkir yang membuat sisa hari produksi lebih panjang daripada satu bulan. `kelompok kambing dan domba` punya porsi biaya dikapitalisasi **di antara 0 dan 1**, hasil susu (porsi laktasi dan liter tidak nol), bauran mutu berjumlah 1, dan umur afkir. `kelompok penggemukan sapi`: porsi dikapitalisasi 1, tanpa susu.
6. Penempatan pen diisi untuk setiap kelompok di setiap bulan, dan paling sedikit satu kelompok pindah pen pada satu bulan. Faktor serap di bawah 1 di paling sedikit satu bulan (beban kapasitas menganggur tidak nol) dan terpotong menjadi 1 di paling sedikit satu bulan lain (utilisasi kandang normal boleh berbeda antarbulan).
7. Jam orang: hari libur tidak nol; jam orang per ekor-hari berbeda antarkelompok; jam kurang positif di paling sedikit satu pen pada satu bulan dan nol di paling sedikit satu pen pada bulan yang sama. Tarif jam harian tidak nol; upah borongan per ekor-hari tidak nol di paling sedikit satu pen dan kosong di paling sedikit satu pen.
8. Bahan: setiap kelompok punya ransum (konsumsi bahan kering, porsi ransum berjumlah 1, kg segar per kg bahan kering tidak sama dengan 1 untuk paling sedikit dua bahan) dan pemakaian obat per ekor-hari. Selisih pemakaian tidak nol di paling sedikit dua bahan. Hari stok tidak nol. Pemakaian berbeda antarbulan (supaya "bulan berikut" berbeda dari "bulan itu"). Paling sedikit satu bahan punya stok awal yang cukup besar sehingga unit dibeli Januari nol; bahan lain dibeli setiap bulan.
9. Pool: semua dasar tidak nol. Tarif pool 4 (listrik dan air kandang) diisi di ketiga bulan; tarif pool 6 (sanitasi) diisi di sebagian bulan saja dan kosong di paling sedikit satu bulan. Porsi variabel diisi untuk pool 1, 4, dan 6 dan kosong untuk pool lain. Luas pen berbeda antarkelompok.
10. Nilai wajar: paling sedikit satu kelompok yang punya panen memakai porsi nilai wajar tidak nol, dengan harga wajar dan persen biaya menjual tidak nol dan saldo awal penyesuaian tidak nol; `kelompok induk perah` porsi nilai wajar kosong.
11. Kemitraan: tarif kemitraan tidak nol pada satu kelompok yang punya panen; hari pembayaran plasma dan saldo awal utang plasma tidak nol.
12. Persediaan hasil: hari stok tidak nol untuk semua produk; persen susut persediaan tidak nol di paling sedikit satu produk yang punya stok awal; stok kg awal dan saldo Rp awal tidak nol di paling sedikit dua produk dan konsisten (biaya per kg awal wajar). Volume jual positif untuk setiap produk di setiap bulan.
13. Penjualan: porsi kanal tiap produk berjumlah 1; potongan, klaim, dan retur tidak nol, dan ketiganya tidak nol bersama di paling sedikit satu sel produk × kanal. Porsi ekor culling dijual dan harga afkir tidak nol di paling sedikit satu kelompok.
14. Beban penjualan: ongkos kirim per kg, komisi, dan beban penjualan khusus engine masing-masing tidak nol di paling sedikit satu kanal.
15. Inflasi dan kenaikan upah tidak nol di paling sedikit satu bulan (K-07), supaya pos yang diindeks berbeda dari yang tidak.
16. Engine ini tidak punya shift tambahan (K-22a); tidak ada syarat shift.
17. Porsi biaya bersama engine = 1. Blok K-17 kosong. Semua input skenario (L1.17) kosong. Jumlah orang khusus (L1.9.HC_KHUSUS) kosong.
18. Neraca pembuka seimbang, termasuk aset biologis (biaya akumulasi dan penyesuaian nilai wajar), persediaan bahan, persediaan hasil, dan utang plasma; saldo awal Rp dan unit persediaan konsisten.
