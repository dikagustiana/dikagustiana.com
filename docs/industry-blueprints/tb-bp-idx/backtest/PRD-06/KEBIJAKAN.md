# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: PRD-06 (peternakan ayam terpadu: layer, pullet pengganti, broiler mandiri, dan broiler kemitraan)

Paket: lapis 1 umum, engine E4 (kohort biologis: flok dipelihara, tumbuh, bertelur, lalu dipanen atau diafkir), lapis khusus PRD-06.
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan BP-SKEMA §1–§3.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N sama dengan kebijakan lapis umum yang sudah teruji di back test PRD-03 dan PRD-07; kebijakan yang kalimatnya disesuaikan dengan engine E4 atau dicocokkan ulang dengan rumus lapis umum diberi tanda † pada nomornya. Bagian B sampai E khusus engine E4 dan PRD-06; bagian O dan P memuat pos memo, nama anggota dimensi, dan pembagi yang bisa nol.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan produk adalah **kg** (telur dihitung dalam butir lalu diubah ke kg dengan berat per butir); ayam dihitung dalam ekor dan ekor-hari; pakan dalam kg (diisi sebagai gram per ekor per hari); bobot dan pertambahan bobot diisi dalam gram lalu diubah ke kg (1 kg = 1.000 g); OVK dan sekam dalam satuan belinya. Tidak ada pembulatan di langkah antara (ekor dan butir boleh pecahan); hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga jual, harga bahan, harga DOC dan pullet, dan tarif jasa adalah harga **tanpa PPN**.

**K-02 Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, dan seterusnya).

**K-03† Nilai bulan berikut di bulan terakhir.** Stok target bahan (K-26) memakai pemakaian bulan berikutnya; stok target produk (K-36b) tidak. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians biaya flok (K-36) dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dan semua pool overhead peternakan tunai, baik dasar maupun tarif pool (K-29, K-29a).
- Diindeks upah: gaji pokok + tunjangan (K-51), tarif jam pekerja harian, dan upah borongan per ekor-hari (K-52).
- Tidak diindeks (nilai nominal bulan itu): harga jual per grade, harga bahan, harga DOC dan pullet, harga jual afkir, harga wajar per kg hidup, tarif kemitraan plasma, ongkos kirim per kg, listing, beban penjualan khusus engine, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke: produksi telur dalam butir (SKEN_VOL; **bukan** ke ekor dipanen dan bukan langsung ke volume jual); harga jual daftar dan harga jual afkir (SKEN_HARGA); harga bahan, tidak termasuk harga DOC dan pullet (SKEN_BAHAN); pool listrik dan air kandang, baik bagian dasar maupun bagian bertarif (SKEN_ENERGI); dasar upah bulanan, tarif jam harian, dan upah borongan per ekor-hari (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu; di PRD-06 tidak ada pembelian valas (K-17). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L2.E4.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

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

---

## F. Beban penjualan

**K-40† Pengiriman.** Volume jual per kanal (K-10: jumlah kg semua produk di kanal itu; retur tidak mengurangi kg) × ongkos kirim per kg kanal itu. Tidak diindeks. Kena PPN masukan dan masuk utang lain-lain. Penjualan ekor culling (K-14) tidak punya kanal dan tidak menimbulkan ongkos kirim.
Input: L1.8.KIRIM_UNIT.

**K-41 Komisi.** Pendapatan neto kanal × persen komisi kanal itu. Dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman + komisi + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL + beban kerugian piutang (K-90) + beban penjualan khusus engine semua kanal (K-15). Beban penjualan khusus engine kena PPN masukan dan masuk utang lain-lain. Engine ini tidak punya biaya tarik atau musnah retur.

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

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (anak kandang bulanan), TIDAK_LANGSUNG, STAF_PABRIK (staf farm), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di PRD-06). Pekerja harian dan borongan tidak dihitung per orang; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan borongan.** Hanya untuk kelompok LANGSUNG. Jumlahnya = (jumlah jam kurang semua kandang (K-23a) × tarif jam harian + jumlah atas kandang dari (ekor-hari terisi kandang itu, K-23 × upah borongan per ekor-hari kandang itu)) × indeks upah × (1 + skenario upah). Engine ini tidak mengenal basis upah per kandang: kedua bagian dihitung untuk setiap kandang, dan kandang tanpa upah borongan dikosongkan tarifnya. Ekor-hari flok tanpa penempatan kandang (K-18) tidak menimbulkan upah borongan. Jam yang tertutup anak kandang bulanan tidak menimbulkan upah harian; pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG. Engine ini tidak punya biaya shift tambahan (K-22a).
Input: L1.9.TARIF_JAM_HARIAN, L3.PRD06.UPAH_EKOR_HARI_TARIF (mengisi L2.E4.TARIF_UPAH_EKOR; jangan mengisi L2.E4.TARIF_UPAH_EKOR).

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

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian/borongan + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah langsung per flok (K-33), lalu ke aset biologis atau biaya telur (K-34);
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

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (kandang, instalasi, dan peralatan farm) ke pool penyusutan (pool 3, K-29), lalu lewat overhead per flok ke aset biologis atau persediaan hasil, atau ke beban kapasitas menganggur;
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

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead peternakan tunai, yaitu pool 4–9 termasuk bagian bertarif K-29a) bulan itu × hari akrual ÷ hari kalender. Beban penjualan khusus engine, pembelian DOC dan pullet, dan biaya kemitraan tidak masuk dasar akrual. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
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

**K-80† PPN keluaran.** Terutang pada bulan penjualan. Dasar = pendapatan neto per kanal (K-13: setelah potongan, klaim, retur) × porsi kena PPN kanal itu, ditambah penjualan ekor culling semua flok (K-14, **seluruhnya** kena PPN, tanpa porsi kena PPN). PPN keluaran = dasar × tarif PPN. Jadi walaupun porsi kena PPN semua kanal nol (telur dan ayam hidup dibebaskan PPN), PPN keluaran tetap timbul dari penjualan ekor culling.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar = pembelian bahan dan ternak + dasar pembelian non-bahan + belanja modal. Pembelian bahan dan ternak = jumlah nilai pembelian semua bahan (K-26) + jumlah pembelian DOC dan pullet semua flok (K-28). Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead peternakan tunai (pool 4–9, bagian dasar dan bagian bertarif K-29a) + pengiriman + promosi + listing + beban penjualan khusus engine (K-15). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan: gaji, upah, BPJS, komisi, biaya kemitraan plasma, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); saldo lebih bayar tidak dipindah ke aset.

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96); tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi; tidak ada liabilitas pajak tangguhan tersendiri.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di PRD-06 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = pendapatan neto kanal bulan itu (K-13) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Piutang termasuk PPN; penjualan ekor culling (K-14) tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan dan ternak.** Saldo = pembelian bahan dan ternak bulan itu (K-81: nilai pembelian bahan + pembelian DOC dan pullet) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92 Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93 Uang muka.** Uang muka pelanggan (per kanal) dan uang muka pemasok diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Uang muka pelanggan tidak dikenai PPN dalam model.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = jumlah saldo persediaan bahan semua bahan (K-27) + jumlah saldo persediaan hasil semua produk (K-36b). Tidak ada barang dalam proses dan tidak ada cadangan penurunan nilai. Aset biologis **bukan** bagian persediaan (K-95).

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di PRD-06; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset biologis tercatat semua flok: biaya akumulasi + penyesuaian nilai wajar, K-35 dan K-35a) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Utang usaha bahan dan ternak (K-91) + utang lain-lain + uang muka pelanggan + akrual + utang THR + utang gaji + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (utang plasma, K-35b). Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset, input lain-lain, dikurangi beban provisi, ditambah keuntungan (kerugian) nilai wajar aset biologis semua flok (K-35a)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap + penyusutan aset hak guna + amortisasi aset lain engine (nol), yaitu **seluruh** penyusutan yang terjadi bulan itu, termasuk bagian yang masih melekat di aset biologis dan persediaan. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka dan amortisasi aset biologis (K-35) bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap + aset dalam penyelesaian + aset hak guna + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi dan nilai wajar derivatif (nol, K-68). Engine ini tidak punya aset tetap atau investasi sendiri.
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, aset biologis, piutang neto, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), pembayaran biaya dibayar di muka, pembelian DOC dan pullet, dan pembayaran plasma berada di operasi. Amortisasi aset biologis dan keuntungan (kerugian) nilai wajar tidak punya baris penyesuaian sendiri: keduanya nonkas dan ternetralkan lewat perubahan aset modal kerja (aset biologis dan persediaan hasil).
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

## O. Lapis khusus PRD-06 dan pos engine yang tidak memengaruhi laporan
Analisis per ekor, per kg, dan per ekor-hari di lapis khusus adalah memo atau subtotal ulang: biaya akumulasi per ekor hidup, kg keluaran per ekor masuk kumulatif (egg mass atau bobot panen setelah deplesi), selisih produksi telur terhadap standar strain dan ceknya, konversi pakan per kg telur, harga jual rata-rata per kg, biaya per kg produk, persediaan telur, beban susut telur, bobot panen, konversi pakan per kg hidup, indeks performa (IP, tanpa pengali skala), beban kemitraan, nilai afkir per ekor, biaya per kg keluaran flok, beban pokok total, nilai afkir per kg telur kumulatif, utilisasi per kandang, upah per ekor-hari, overhead per ekor-hari, upah dan overhead per kg, aset biologis, persediaan pakan dan OVK, pendapatan telur dan ayam, pakan per kg, OVK per kg, DOC per kg, deplesi per flok, dan margin per kg. Begitu juga di engine: ekor masuk kumulatif, ekor mati dan culling kumulatif, deplesi kumulatif, bobot hidup masuk, pertambahan bobot, hasil kumulatif, utilisasi per kandang, kebutuhan anak kandang, pakan dipakai dan konversi pakan, pemisahan aset biologis belum menghasilkan dan menghasilkan, nilai tercatat bagian bernilai wajar, porsi ekor dipanen, harga bersih per kg, bagian variabel beban pokok, overhead variabel per flok, dan semua cek (kapasitas kandang, mutasi bahan, mutasi persediaan hasil, alokasi habis, bauran menutup biaya, kecukupan operator, HDP di bawah standar). Pos-pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.
Beberapa pos memo adalah rasio yang pembaginya nol pada masukan ini (lihat bagian P butir b). Pos seperti itu boleh tidak terhitung; ia tidak dipakai pos laporan mana pun.
Pembanding aktual (pemakaian bahan menurut buku besar, biaya flok menurut kartu biaya dan buku besar, aset biologis menurut buku besar, konversi pakan menurut rekap performa, bobot timbang aktual, populasi hitung fisik, pakan keluar gudang, laporan penutupan flok) kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input memo atau aktual (tidak menggerakkan laporan): L3.PRD06.HDP_STD, L2.E4.PAKAI_GL, L2.E4.COGM_KARTU, L2.E4.COGM_GL, L2.E4.BIO_GL, L2.E4.FCR_AKTUAL, L3.PRD06.BOBOT_AKTUAL_G, L3.PRD06.POP_FISIK_FLOK, L3.PRD06.PAKAN_GUDANG, L3.PRD06.LAP_TUTUP_FLOK.

**Akun TB `BIAYA_DISERAP` dan hubungan kontrol TB.** Saldo akun laba rugi di TB = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif.
- Gaji, upah, penyusutan, dan overhead peternakan dicatat penuh di akun menurut sifatnya. Bagian yang dibebankan ke flok masuk aset biologis atau persediaan hasil, lalu menjadi beban pokok. `BIAYA_DISERAP` adalah pengurang beban yang mencegah biaya itu tercatat dua kali.
- Isi per bulan = jumlah atas **semua** flok dari biaya konversi (K-34), yaitu upah langsung per flok (K-33) + overhead per flok (K-32, termasuk bagian mengikuti kegiatan, K-29a). Yang dipakai adalah biaya konversi **seluruhnya**, baik yang dikapitalisasi ke aset biologis maupun yang langsung menjadi biaya telur; porsi dikapitalisasi tidak dikalikan di sini.
- Tidak termasuk: pakan, OVK, dan sekam (K-27); pembelian DOC dan pullet (K-28); biaya kemitraan (K-35b); beban kematian dan amortisasi aset biologis (K-35); penyesuaian nilai wajar (K-35a); beban kapasitas menganggur (K-31).
- Tanda dan saldo: akun ini bersaldo **kredit**, jadi ditulis **negatif**, dan kumulatif sejak Januari. Nilainya mengikuti biaya pemeliharaan bulan itu, bukan penjualan. Selisihnya dengan biaya konversi yang sudah sampai ke beban pokok adalah perubahan biaya konversi di aset biologis dan persediaan hasil.
- Pemeriksaan: isi per bulan juga sama dengan biaya SDM kelompok LANGSUNG + jumlah biaya sembilan pool (K-29, termasuk bagian mengikuti kegiatan) − beban kapasitas menganggur.

Hubungan kontrol TB setiap bulan: jumlah semua akun neraca (aset, liabilitas, ekuitas; saldo laba sudah memuat laba sampai bulan itu) = nol. Jumlah semua akun laba rugi = minus laba bersih kumulatif + saldo akun `IDLE`. `IDLE` (K-31) satu-satunya akun yang masih mencatat ulang biaya tanpa akun lawan: overhead tetap yang tidak terserap sudah tercatat menurut sifat.

---

## P. Anggota dimensi dan pembagi yang bisa nol

**(a) Dimensi, anggota, dan atribut yang dipakai masukan.**

Dimensi engine (lingkup `E4` di `anggota.csv`; daftar ini mengisi L2.E4.KOHORT, L2.E4.KANDANG, L2.E4.PRODUK, L2.E4.KANAL, L2.E4.BAHAN, L2.E4.POOL dan menggantikan daftar di L3.PRD06.KOHORT, L3.PRD06.KANDANG, L3.PRD06.PRODUK, L3.PRD06.KANAL, L3.PRD06.BAHAN). Dimensi engine tidak memakai atribut; penempatan flok di kandang diisi lewat isian teks (K-18), bukan atribut.
- Flok `h`:
  - `flok layer berjalan`: ayam petelur dewasa yang sedang berproduksi; biayanya langsung menjadi biaya telur (porsi dikapitalisasi kosong), aset biologisnya diamortisasi, ekornya diafkir bertahap ke produk `ayam afkir layer`;
  - `flok layer pengganti`: pullet di kandang pullet yang mulai bertelur dan kemudian pindah ke kandang layer; menerima pullet siap bertelur; biayanya dikapitalisasi sebagian menurut fase;
  - `flok broiler mandiri`: broiler di kandang sendiri; DOC masuk tiap bulan, dipanen ke `ayam hidup broiler`; sebagian diukur pada nilai wajar;
  - `flok broiler kemitraan`: broiler di kandang plasma; tanpa penempatan kandang (K-18); perusahaan menanggung DOC, pakan, dan OVK, dan membayar biaya kemitraan per kg hidup (K-35b).
- Kandang `s`: `kandang pullet`, `kandang layer`, `kandang broiler`. Nama ini juga nilai teks isian penempatan (K-18); ejaan harus sama persis.
- Produk `p` (semua dalam kg): `telur grade besar`, `telur grade sedang`, `telur grade kecil`, `telur retak dan reject` (dari bauran grade telur), `ayam hidup broiler` (panen broiler), `ayam afkir layer` (afkir layer). Nama produk telur dan `ayam afkir layer` dirujuk pos memo lapis khusus.
- Kanal `c`: `agen dan pedagang telur`, `ritel modern`, `industri dan horeka`, `pengepul dan rumah potong ayam`.
- Bahan `m`: `pakan pullet`, `pakan layer`, `pakan broiler` (kg; diisi sebagai gram per ekor-hari), `vaksin`, `obat dan vitamin`, `desinfektan dan sanitasi`, `sekam dan litter` (satuan beli masing-masing; diisi per ekor-hari tanpa konversi). Nama bahan pakan dan OVK dirujuk pos memo lapis khusus.
- Pool `g`, **wajib sembilan dan berurutan** seperti tabel K-29: `SDM tidak langsung`, `staf farm`, `penyusutan kandang`, `listrik dan air kandang`, `pemeliharaan kandang`, `sanitasi dan biosekuriti`, `rumah tangga farm`, `laboratorium kesehatan`, `asuransi ternak`. Porsi variabel pool (K-30) diisi menurut nama ini.

Dimensi lapis umum (lingkup `L1`):
- kelompok SDM `k`: `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` (wajib persis; dirujuk rumus engine);
- tujuan `u`: `PABRIK`, `JUAL`, `UMUM` (wajib persis);
- departemen `d`: `keuangan dan umum` (beban umum tunai, K-45);
- aset tetap `a` dengan atribut `L1.11.TUJUAN` (tujuan penyusutan, K-62): `kandang dan instalasi farm` dan `mesin grading telur baru` (PABRIK, masuk pool 3), `kendaraan angkut lama` (JUAL), `peralatan kantor` (UMUM);
- sewa `l` dengan atribut `L1.12.TUJUAN_SEWA`: `lahan kandang sewaan` (PABRIK, penyusutan aset hak gunanya masuk pool 3);
- fasilitas `f` dengan atribut `L1.12.JENIS`: `kredit investasi` (BERJANGKA, K-70), `rekening koran` (REVOLVER, K-71).

**(b) Pembagi yang bisa nol pada masukan ini dan perlakuannya.**

Pembagi yang **dijaga** (bila nol, hasilnya nol; tidak ada galat):
- harga rata-rata bahan (K-27), biaya akumulasi per ekor (K-35), biaya rata-rata per kg produk (K-36b), porsi amortisasi (K-35), bagian mengikuti kegiatan per flok (K-29a), utilisasi per kandang (K-23), dan alokasi pool (K-32: pool tanpa basis masuk beban kapasitas menganggur). Pada masukan ini pembagi K-27, K-35, dan K-36b semuanya tidak nol: setiap bahan punya stok awal, setiap flok punya populasi awal, dan setiap produk mendapat produksi di setiap bulan (produk ayam tanpa stok awal tetap mendapat panen setiap bulan). Kandang pullet di Maret tidak berisi flok (flok pengganti pindah ke kandang layer): ekor-hari terisinya nol, tetapi kapasitasnya tetap ikut pembagi utilisasi rata-rata.
- Pool 8 (keluaran kg) pada Januari: `flok layer pengganti` belum bertelur dan tidak dipanen, sehingga basisnya nol dan tidak mendapat bagian pool 8; jumlah basis atas semua flok tetap tidak nol.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat; pada masukan ini tidak nol):
- utilisasi kandang normal (K-31);
- jumlah jam orang semua flok (K-33);
- jumlah biaya flok bulan itu semua flok (varians dibagi menurut biaya flok; varians nol di bulan BP, K-36, tetapi pembagian tetap dilakukan).

Pembagi memo yang **nol** pada masukan ini (pos memo bernilai nol atau tidak terhitung; tidak masuk KUNCI): konversi pakan per kg telur dan nilai afkir per kg telur kumulatif untuk flok broiler di setiap bulan dan `flok layer pengganti` di Januari (tanpa telur); konversi pakan per kg hidup dan IP untuk `flok layer berjalan` di Februari dan Maret (pertambahan bobot dipotong nol karena bobot yang keluar lewat kematian dan culling melebihi pertumbuhan); biaya, upah dan overhead, pakan, OVK, dan DOC per kg keluaran untuk `flok layer pengganti` di Januari (keluaran nol).

Saldo awal kuantitas yang dirujuk bulan lalu (L2.E4.UMUR, L2.E4.BOBOT, L2.E4.KG_HIDUP, L2.E4.MASUK_KUM, L2.E4.KELUAR_KUM, L2.E4.HASIL_KG_KUM) sudah diisi; selain umur dan bobot, nilainya hanya memengaruhi pos memo.
