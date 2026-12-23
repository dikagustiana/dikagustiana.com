# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-50 (laboratorium pengujian dan kalibrasi: pendapatan per parameter uji)

Paket: lapis 1 umum, engine E8 (jasa berbasis orang: peran, jam tertagih, lini jasa, dan biaya layanan per lini), lapis khusus OPS-50 (volume dari sampel, jam analis dan petugas sampling, porsi QC dan pekerjaan ulang, bahan per injeksi, perjalanan sampling per km). Satu engine, tanpa eliminasi antar-engine.
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N adalah kebijakan lapis umum; yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, jadi jangan menyalin hitungan paket lain untuk nomor itu tanpa membaca ulang. Bagian B sampai E khusus engine E8 dan lapis khusus OPS-50. Angka contoh di dalam kurung diambil dari masukan atau dihitung darinya; bila berbeda dari `masukan/`, yang berlaku `masukan/`. Urutan hitung yang aman: B (tenaga, volume, pendapatan, K-10 sampai K-19 selain K-15), C (jam, bahan, perjalanan; lalu K-15), H (SDM), I dan J (aset, sewa), D dan E (pengembangan, pool, beban pokok), lalu F, G, dan K sampai N.

Istilah tetap di dokumen ini:
- **parameter** = satuan jual (satu jenis pengukuran atas satu sampel); "unit terjual" lapis umum berarti parameter ditagih;
- **jenis pelanggan** = kanal di lapis umum;
- **jam instrumen** = jam alat di engine;
- **perjalanan sampling** = perjalanan dinas di engine;
- **uang muka kontrak** = uang dari pelanggan (K-19); **uang muka dinas** = uang ke petugas sampling (K-26). Keduanya pos yang berbeda.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan jual adalah **parameter uji** (satu jenis pengukuran atas satu sampel); jumlah orang, sampel, parameter, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga per parameter, harga bahan, biaya per km, dan tarif jasa adalah harga **tanpa PPN**.

**K-02† Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, utang lain-lain, akrual, utang gaji, utang BPJS, aset kontrak, uang muka dinas). Pos yang dihitung ulang dari hari tidak punya saldo bulan lalu selain yang diisi di `saldo_awal.csv`; bila tidak diisi, saldo pembukanya nol.

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05† Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (5, 4, 5), jadi 26, 24, dan 26 hari. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu). Hari kerja dipakai untuk jam orang dan jam instrumen (K-10, K-11); semua saldo berbasis hari (piutang, utang, akrual, stok, aset kontrak) memakai hari **kalender**.
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians biaya layanan dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Di masukan ini indeks inflasi 1,004; 1,010024; 1,01507412 dan indeks upah 1,06 di ketiga bulan. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), pool layanan tunai dasar dan tarif pool (K-29, K-29a), biaya perjalanan sampling (K-26), dan biaya subkontraktor (K-27).
- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam pekerja harian (K-52).
- Tidak diindeks (nilai nominal bulan itu): harga per parameter, harga bahan, biaya langsung lain, beban penjualan khusus engine, uang muka kontrak diterima, listing, biaya bersama, imbalan kerja, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Semua input skenario kosong di masukan ini (faktor 1). Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume dilayani dan ditagih, tidak termasuk volume dikerjakan tanpa tagihan (SKEN_VOL, K-12); harga per parameter (SKEN_HARGA, K-13); harga beli bahan (SKEN_BAHAN, K-24); utilitas operasi, bagian dasar dan bagian bertarif (SKEN_ENERGI, K-29, K-29a); dasar upah bulanan dan upah harian (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu; di OPS-50 tidak ada pembelian valas (K-17). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; di masukan ini seluruhnya kosong, jadi selisih kurs nol.
Input: L1.1.KURS, L2.E8.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Tenaga, volume parameter uji, dan pendapatan

Satuan "layanan" engine di paket ini adalah **parameter uji** (satu jenis pengukuran atas satu sampel). Hitungan volume dan pendapatan per lini jasa (`p`) dan jenis pelanggan (`c`); hitungan jam per peran (`r`); hitungan jam instrumen per instrumen (`s`); bahan per bahan (`m`). Orang, sampel, parameter, dan jam boleh pecahan; tidak ada pembulatan di langkah mana pun.

**K-10 Tenaga langsung per peran dan jam tersedia.** Per peran:
- Orang bulanan peran = jumlah orang kelompok LANGSUNG (K-50; 47 orang) × porsi peran (0,70; 0,18; 0,12). Hasilnya pecahan (32,9; 8,46; 5,64 orang) dan dipakai apa adanya.
- Pekerja harian peran diisi langsung (orang): 2 di analis laboratorium, 2 di petugas sampling, kosong di penyelia mutu.
- Hari hadir per orang = hari kerja bulan itu (K-05) − hari tidak hadir per orang peran itu.
- Jam tersedia reguler = (orang bulanan peran + pekerja harian peran) × jam kerja per orang per hari × hari hadir per orang.
- Jam kapasitas = jam tersedia reguler + jam lembur terencana peran itu. Jam lembur di sini **hanya menambah kapasitas**; biaya lembur dihitung lewat persen lembur di K-51 dan tidak bergantung pada jam ini.
- Jam pekerja harian = pekerja harian peran × jam kerja per orang per hari × hari hadir per orang. Angka ini dasar upah harian (K-52).

Input: L2.E8.PORSI_PERAN, L2.E8.HC_HARIAN_R, L2.E8.JAM_SHIFT, L2.E8.HARI_ABSEN, L2.E8.JAM_LEMBUR, L1.1.HARI_LIBUR.

**K-11 Instrumen.** Per instrumen:
- Jam operasi kotor = jumlah unit × jam operasi per unit per hari × hari kerja bulan itu.
- Porsi waktu henti dan kalibrasi = (jam kalibrasi + jam henti bulan itu) ÷ jam operasi kotor. Kedua jam itu adalah jumlah jam sebulan untuk seluruh unit instrumen itu, bukan per unit.
- Jam instrumen tersedia = jam operasi kotor × (1 − porsi waktu henti dan kalibrasi).

Jam instrumen tersedia **tidak membatasi volume dan tidak menimbulkan biaya**; ia hanya dipakai utilisasi instrumen dan cek kapasitas (memo). Jam instrumen yang dibutuhkan per lini jasa dihitung di K-22 dan menjadi dasar alokasi pool.
Input: L2.E8.UNIT_ALAT, L2.E8.JAM_OPERASI_ALAT, L3.OPS50.JAM_KALIBRASI, L3.OPS50.JAM_HENTI (hasilnya mengisi L2.E8.HENTI_ALAT_PCT; jangan mengisi L2.E8.HENTI_ALAT_PCT).

**K-11a Shift tambahan.** Engine E8 **tidak punya** blok shift: tidak ada shift dasar, shift cadangan, biaya shift, atau pembulatan ke atas. Kapasitas orang hanya dari jam kapasitas (K-10). Jam dibutuhkan yang melebihi kapasitas tidak dibatasi dan tidak menimbulkan biaya tambahan; ia hanya memunculkan cek kapasitas (memo).

**K-12 Volume parameter uji.** Volume dihitung dari sampel. Per lini jasa × jenis pelanggan, berurutan:
1. Sampel masuk antrean uji = sampel dikirim pelanggan × (1 − tingkat tolak sampel lini itu). Yang ditolak di sini adalah sampel yang tidak layak saat diterima.
2. Volume uji (permintaan) = sampel masuk antrean uji × parameter per sampel lini itu.
3. Volume dilayani dan ditagih = volume uji − yang ditolak karena kapasitas. Isian "order ditolak karena kapasitas" **bersatuan parameter**, bukan order dan bukan sampel; ia dikurangkan langsung, tanpa dikali parameter per sampel dan tanpa dikurangi tolak sampel.
4. Volume setelah skenario = volume dilayani dan ditagih × (1 + skenario volume). Inilah "unit terjual" lapis umum (per jenis pelanggan: jumlah atas lini).
5. Volume dikerjakan tanpa tagihan diisi langsung dalam parameter dan tidak terkena skenario volume.

Per lini jasa (jumlah atas jenis pelanggan):
- unit ditagih = jumlah volume setelah skenario (butir 4);
- unit tanpa tagihan = jumlah volume dikerjakan tanpa tagihan (butir 5; di masukan hanya uji air dan lingkungan × kontrak korporasi);
- **unit dikerjakan** = unit ditagih + unit tanpa tagihan.

Pendapatan memakai unit ditagih; jam, bahan, perjalanan sampling, dan subkontraktor memakai unit dikerjakan. Volume tidak dibatasi kapasitas orang atau instrumen. Contoh Januari, uji air dan lingkungan: (250 + 125 + 170) sampel × 0,97 × 8 = 4.229,2 parameter ditagih, + 40 tanpa tagihan = 4.269,2 dikerjakan.
Input: L3.OPS50.SAMPEL_MASUK, L3.OPS50.TOLAK_SAMPEL_PCT, L3.OPS50.PARAM_PER_SAMPEL, L3.OPS50.ORDER_TOLAK (hasilnya mengisi L2.E8.PERMINTAAN dan L2.E8.TOLAK_UNIT; jangan mengisi keduanya), L2.E8.VOL_TAK_TAGIH.

**K-13 Harga dan pendapatan kotor.** Pendapatan diakui pada bulan parameter dikerjakan. Per lini jasa × jenis pelanggan:
- Harga setelah skenario = harga per parameter × (1 + skenario harga).
- Pendapatan kotor = volume setelah skenario (K-12 butir 4) × harga setelah skenario.

Harga tidak diindeks inflasi. Kombinasi lini × pelanggan yang tidak punya sampel dan harga bernilai nol.
Input: L3.OPS50.HARGA_PARAMETER (mengisi L2.E8.HARGA; jangan mengisi L2.E8.HARGA).

**K-14 Diskon kontrak dan potongan SLA.** Per lini jasa × jenis pelanggan:
- Diskon kontrak = pendapatan kotor × persen diskon kontrak.
- Potongan SLA dan KPI = (pendapatan kotor − diskon kontrak) × persen potongan SLA. Potongan ini dihitung **setelah** diskon kontrak. Di masukan hanya dua sel yang berisi: uji air dan lingkungan × instansi pemerintah (2%) dan pemeriksaan klinik rujukan × klinik mitra (1%).

Keduanya mengurangi pendapatan.
Input: L3.OPS50.DISKON_KONTRAK (mengisi L2.E8.DISKON_PCT; jangan mengisi L2.E8.DISKON_PCT), L2.E8.POTONGAN_SLA_PCT (diisi langsung).

**K-15 Pendapatan penagihan ulang biaya perjalanan.** Per lini jasa = biaya perjalanan sampling lini itu (K-26, sudah diindeks) × porsi biaya perjalanan yang ditagihkan ulang (uji air dan lingkungan 50%, kalibrasi alat 30%, lini lain nol) × (unit ditagih ÷ unit dikerjakan lini itu, K-12). Jadi hanya perjalanan untuk parameter yang **ditagih** yang ditagihkan ulang; perjalanan untuk pekerjaan tanpa tagihan tidak. Bila unit dikerjakan nol, pos ini nol. Di masukan ini faktor itu di bawah 1 hanya untuk uji air dan lingkungan (Januari 4.229,2 ÷ 4.269,2).
Diakui pada bulan yang sama dan dianggap **diterima tunai** bulan itu: tidak menimbulkan piutang dan tidak ikut aset kontrak. Seluruhnya kena PPN keluaran (K-80). Bukan dasar komisi (K-41) dan tidak mengurangi biaya perjalanan sampling di beban pokok, yang tetap memuat perjalanan pekerjaan tanpa tagihan.
Input: L2.E8.TAGIH_DINAS_PCT (diisi langsung).

**K-16 Pendapatan neto dan pendapatan bersih di laporan.** Pendapatan neto per lini jasa × jenis pelanggan = pendapatan kotor − diskon kontrak − potongan SLA. Pendapatan neto per jenis pelanggan (jumlah atas lini) adalah dasar komisi lapis umum (K-41), dasar aset kontrak, dan dasar pengakuan dari uang muka (K-19). Pendapatan bersih di laporan = jumlah pendapatan neto semua lini dan jenis pelanggan + jumlah pendapatan penagihan ulang biaya perjalanan semua lini (K-15). Tidak ada penjualan internal (K-17).

**K-17 Blok dan isian yang tidak dipakai.** Semuanya netral bila kosong:
- porsi penjualan ke engine lain (jenis pelanggan internal);
- harga bahan dalam valuta asing.

Input (semuanya kosong): L2.E8.PORSI_INTERNAL, L2.E8.HARGA_USD.

**K-18 Beban penjualan khusus engine.** Nominal rupiah per jenis pelanggan per bulan (di masukan: biaya tender instansi pemerintah, 5 juta di Januari dan 7 juta di Maret), diisi langsung dan tidak diindeks. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L2.E8.BEBAN_JUAL_LAIN.

**K-19 Aset kontrak, uang muka kontrak, dan dasar tagihan.** Per jenis pelanggan, berurutan:
1. **Aset kontrak (pekerjaan selesai belum ditagih)**, saldo akhir bulan = pendapatan neto jenis pelanggan itu bulan itu (K-16) × hari pekerjaan selesai belum ditagih ÷ hari kalender. Saldo dihitung ulang tiap bulan.
2. **Uang muka kontrak diterima** diisi per bulan (nominal). Uang itu diterima tunai pada bulan diisi dan menambah liabilitas kontrak sebesar nominalnya. Isiannya **tanpa PPN**; PPN-nya terutang pada bulan diterima (butir 6) dan ditagih di atas nominal itu.
3. **Pendapatan diakui dari uang muka** bulan itu = yang **lebih kecil** antara (saldo liabilitas kontrak akhir bulan lalu + uang muka kontrak diterima bulan itu) dan pendapatan neto jenis pelanggan itu bulan itu. Saldo pembuka ikut diakui dengan aturan yang sama.
4. **Liabilitas kontrak (pendapatan diterima di muka)**, saldo akhir = saldo akhir bulan lalu + uang muka kontrak diterima − pendapatan diakui dari uang muka.
5. **Dasar tagihan** bulan itu = pendapatan neto jenis pelanggan − (aset kontrak akhir bulan itu − aset kontrak akhir bulan lalu) − pendapatan diakui dari uang muka. Bila aset kontrak turun, dasar tagihan lebih besar. Angka ini tidak dibatasi nol (di masukan ini selalu positif).
6. **Dasar PPN keluaran** bulan itu = dasar tagihan (butir 5) + uang muka kontrak diterima bulan itu (butir 2). Angka ini belum dikali porsi kena PPN (K-80).

Pengakuan dari uang muka **bukan tambahan pendapatan**; ia hanya memindahkan bagian pendapatan yang sudah dibayar keluar dari dasar tagihan. Dasar piutang usaha (K-90) adalah dasar tagihan (butir 5), **tanpa** uang muka diterima, karena uang muka masuk tunai. Dasar PPN keluaran adalah butir 6. PPN atas uang muka dipungut sekali, saat uangnya diterima; saat uang muka itu diakui sebagai pendapatan tidak ada PPN lagi, karena bagian itu sudah dikurangkan dari dasar tagihan.
**Saldo pembuka uang muka kontrak** (120 juta kontrak korporasi, 80 juta instansi pemerintah) dianggap **sudah dipungut PPN-nya sebelum horizon**: ia tidak masuk dasar PPN keluaran di bulan mana pun, juga tidak saat diakui sebagai pendapatan.
Contoh instansi pemerintah: Januari saldo 80 juta + diterima 250 juta = 330 juta, lebih besar daripada pendapatan neto 260.473.334,80, jadi diakui 260.473.334,80 dan sisa 69.526.665,20; Februari sisa itu habis diakui. Kontrak korporasi: saldo pembuka 120 juta habis diakui di Januari, dan 150 juta yang diterima Februari habis diakui di Februari.
Aset kontrak semua jenis pelanggan masuk "aset operasi lain engine" (K-95); liabilitas kontrak semua jenis pelanggan masuk "liabilitas operasi lain engine" (K-96). Uang muka kontrak di sini terpisah dari uang muka pelanggan lapis umum (K-93).
Input: L2.E8.HARI_BELUM_TAGIH, L2.E8.UM_KONTRAK_TERIMA.
Saldo awal: L2.E8.ASET_BELUM_TAGIH dan L2.E8.PDPT_MUKA per jenis pelanggan.

---

## C. Jam kerja dan biaya langsung layanan

Semua biaya di bagian ini memakai **unit dikerjakan** per lini jasa (K-12), dan seluruhnya menjadi beban pokok bulan itu (K-37).

**K-20 Jam orang per parameter dan porsi jam tidak tertagih.** Jam orang per parameter, per lini jasa × peran:
- analis laboratorium = jam preparasi per sampel ÷ parameter per sampel + jam analis saat run per parameter;
- petugas sampling = jam sampling per order ÷ (sampel per order × parameter per sampel);
- penyelia mutu = jam verifikasi per parameter.

Porsi jam tambahan yang tidak tertagih, per lini jasa:
- Porsi pekerjaan ulang = tingkat ulang batch + tingkat hasil diulang saat verifikasi (dijumlah lurus, bukan dikalikan).
- Porsi QC = sampel QC per batch ÷ sampel per batch. Pembaginya sampel pelanggan saja, tidak ditambah sampel QC.
- Porsi tunggu diisi langsung (di masukan hanya kalibrasi alat, 5%).

Ketiga porsi itu dikenakan pada **seluruh** jam orang per parameter dari **ketiga** peran, termasuk jam petugas sampling dan jam verifikasi, bukan hanya jam analis.
Input: L3.OPS50.JAM_PREP_SAMPEL, L3.OPS50.JAM_RUN_ANALIS, L3.OPS50.JAM_SAMPLING_ORDER, L3.OPS50.SAMPEL_PER_ORDER, L3.OPS50.PARAM_PER_SAMPEL, L3.OPS50.JAM_VERIF_PARAM (hasilnya mengisi L2.E8.JAM_UNIT), L3.OPS50.ULANG_BATCH, L3.OPS50.ULANG_HASIL (mengisi L2.E8.ULANG_PCT), L3.OPS50.SAMPEL_QC_BATCH, L3.OPS50.SAMPEL_BATCH (mengisi L2.E8.QC_PCT), L2.E8.TUNGGU_PCT (diisi langsung). Jangan mengisi L2.E8.JAM_UNIT, L2.E8.ULANG_PCT, dan L2.E8.QC_PCT.

**K-21 Jam dibutuhkan per peran, utilisasi, dan porsi kapasitas terserap.** Per peran, dijumlahkan atas lini jasa:
- Jam tertagih = unit ditagih lini × jam orang per parameter (lini × peran).
- Jam pekerjaan tanpa tagihan = unit tanpa tagihan lini × jam orang per parameter.
- Jam pekerjaan ulang = unit dikerjakan lini × jam orang per parameter × porsi pekerjaan ulang lini.
- Jam QC = unit dikerjakan lini × jam orang per parameter × porsi QC lini.
- Jam tunggu = unit dikerjakan lini × jam orang per parameter × porsi tunggu lini.
- **Jam dibutuhkan** peran = jumlah kelima angka di atas.

Lalu:
- Utilisasi total peran = jam dibutuhkan peran ÷ jam tersedia **reguler** peran (K-10, tanpa jam lembur). Nilainya boleh di atas 1 (analis laboratorium di Maret 1,0285).
- **Utilisasi peran penentu** = utilisasi total yang **terbesar** di antara semua peran (di masukan ini selalu analis laboratorium).
- **Porsi kapasitas orang terserap** = min(1; jumlah jam dibutuhkan semua peran ÷ jumlah jam **kapasitas** semua peran (K-10, termasuk jam lembur)).

Jadi ada dua ukuran yang sengaja berbeda: utilisasi peran penentu (per peran, penyebut tanpa lembur) dipakai faktor serap overhead tetap (K-31); porsi kapasitas terserap (semua peran digabung, penyebut dengan lembur) dipakai pembebanan upah langsung (K-33). Jam menganggur per peran dan utilisasi tertagih hanya memo.

**K-22 Jam orang dan jam instrumen per lini jasa (dasar alokasi).** Per lini jasa:
- Jam orang lini = unit dikerjakan × jumlah jam orang per parameter ketiga peran (K-20) × (1 + porsi pekerjaan ulang + porsi QC + porsi tunggu).
- Jam instrumen lini = unit dikerjakan × jumlah jam instrumen run per parameter semua instrumen × (1 + porsi pekerjaan ulang). Porsi QC dan porsi tunggu **tidak** menambah jam instrumen.

Jumlah jam orang semua lini sama dengan jumlah jam dibutuhkan semua peran (K-21). Kalibrasi alat tidak punya jam instrumen, jadi jam instrumennya nol dan ia tidak menerima pool berbasis jam instrumen.
Input: L3.OPS50.JAM_RUN_PARAM (mengisi L2.E8.JAM_ALAT_UNIT; jangan mengisi L2.E8.JAM_ALAT_UNIT).

**K-23 Pemakaian bahan.** Kebutuhan bahan per parameter, per lini jasa:
- reagen kimia = reagen per sampel ÷ parameter per sampel;
- standar acuan = standar acuan per parameter;
- gas instrumen = injeksi per parameter × gas per injeksi;
- kolom dan filter = injeksi per parameter × pemakaian kolom per injeksi.

Lalu:
- Pemakaian rencana per lini jasa × bahan = unit dikerjakan lini × kebutuhan per parameter × (1 + porsi pekerjaan ulang lini) × (1 + persen kedaluwarsa atau rusak bahan itu). Porsi QC tidak menambah bahan.
- Pemakaian per bahan = jumlah pemakaian rencana atas semua lini jasa.

Uji mikrobiologi dan kalibrasi alat tidak punya injeksi, jadi tidak memakai gas dan kolom.
Input: L3.OPS50.REAGEN_PER_SAMPEL, L3.OPS50.STANDAR_PER_PARAM, L3.OPS50.INJEKSI_PER_PARAM, L3.OPS50.GAS_PER_INJEKSI, L3.OPS50.KOLOM_PER_INJEKSI (hasilnya mengisi L2.E8.RESEP), L3.OPS50.KEDALUWARSA_REAGEN (mengisi L2.E8.SELISIH_PAKAI). Jangan mengisi L2.E8.RESEP dan L2.E8.SELISIH_PAKAI.

**K-24 Harga, rencana pembelian, dan stok bahan (satuan).** Per bahan:
- Harga beli setelah skenario = harga beli rupiah × (1 + skenario bahan). Harga tanpa PPN dan **tidak diindeks inflasi**.
- Target stok akhir = pemakaian bahan itu **bulan berikut** (K-03; untuk Maret pemakaian Maret sendiri) × hari stok ÷ hari kalender **bulan itu**.
- Jumlah dibeli = pemakaian + target stok akhir − stok akhir bulan lalu, **minimal nol**.
- Stok akhir = stok akhir bulan lalu + jumlah dibeli − pemakaian.
- Nilai pembelian = jumlah dibeli × harga beli setelah skenario.

Jumlah nilai pembelian keempat bahan adalah "pembelian bahan" lapis umum: dasar PPN masukan (K-81) dan utang usaha (K-91).
Input: L2.E8.HARGA_LOKAL, L2.E8.DIO_BAHAN.
Saldo awal: stok per bahan (L2.E8.STOK_UNIT di `saldo_awal.csv`).

**K-25 Persediaan bahan: rata-rata tertimbang bulanan, dan biaya bahan per lini.** Per bahan:
- Harga rata-rata = (saldo Rp akhir bulan lalu + nilai pembelian) ÷ (stok akhir bulan lalu + jumlah dibeli).
- Nilai bahan dipakai = pemakaian per bahan (K-23) × harga rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − nilai bahan dipakai.

Biaya bahan per lini jasa × bahan = pemakaian rencana lini × bahan (K-23) × harga rata-rata bahan itu. Bagian kedaluwarsa dan pekerjaan ulang sudah ada di pemakaian, jadi tidak ada beban penyusutan stok tersendiri.
Saldo awal: saldo Rp per bahan (L2.E8.SALDO_BAHAN) dan stok per bahan (L2.E8.STOK_UNIT).

**K-26 Biaya perjalanan sampling dan uang muka dinas.**
- Jarak per parameter (km) = jarak perjalanan per order ÷ (sampel per order × parameter per sampel).
- Biaya perjalanan sampling per lini jasa = unit dikerjakan lini × jarak per parameter × biaya per km × indeks inflasi.
- Saldo uang muka dinas = jumlah biaya perjalanan sampling semua lini bulan itu × hari uang muka dinas belum dipertanggungjawabkan (5) ÷ hari kalender. Saldo dihitung ulang tiap bulan, tanpa PPN, dan masuk "aset operasi lain engine" (K-95).

Biaya perjalanan sampling seluruhnya masuk beban pokok lini (bruto; bagian yang ditagihkan ulang diakui sebagai pendapatan, K-15). Upah petugas sampling tidak ada di sini; ia ada di upah langsung (K-33).
Input: L3.OPS50.KM_PER_ORDER, L3.OPS50.SAMPEL_PER_ORDER (hasilnya mengisi L2.E8.DINAS_UNIT), L3.OPS50.BIAYA_KM (mengisi L2.E8.TARIF_DINAS), L2.E8.HARI_UM_DINAS. Jangan mengisi L2.E8.DINAS_UNIT dan L2.E8.TARIF_DINAS.
Saldo awal: L2.E8.UM_DINAS.

**K-27 Subkontraktor dan biaya langsung lain.**
- Biaya subkontraktor per lini jasa = unit dikerjakan lini × biaya subkontraktor per parameter × indeks inflasi (di masukan: uji pangan dan pakan, dan pemeriksaan klinik rujukan).
- Biaya langsung lain per lini jasa diisi nominal per bulan dan tidak diindeks (di masukan: uji profisiensi kalibrasi alat 12 juta di Februari, uji air dan lingkungan 15 juta di Maret).

Input: L2.E8.SUBKON_UNIT, L2.E8.BIAYA_LAIN.

---

## D. Aset pengembangan yang dikelola engine

**K-28 Biaya pengembangan metode uji dikapitalisasi.** Sebagian biaya SDM tidak langsung dan staf penyelia dikapitalisasi sebagai aset pengembangan (PSAK 238).
- Dikapitalisasi bulan itu = (biaya SDM kelompok TIDAK_LANGSUNG + biaya SDM kelompok STAF_PABRIK, K-58) × porsi biaya bersama engine (= 1) × porsi dikapitalisasi (15%, 20%, 10%). Jumlah ini **dikeluarkan** dari pool 1 dan pool 2 (K-29).
- Amortisasi kapitalisasi baru: tiap jumlah yang dikapitalisasi diamortisasi garis lurus sebesar jumlah itu ÷ masa amortisasi (36 bulan), **mulai bulan kapitalisasi itu sendiri**, selama masa amortisasinya. Bagian ini = jumlah cicilan semua kapitalisasi sejak Januari 2027 yang masanya masih berjalan. Bila masa amortisasi dikosongkan, bagian ini nol.
- Amortisasi **saldo pembuka** aset pengembangan 31 Des 2026 (150 juta): saldo pembuka ÷ sisa masa amortisasi saldo pembuka, cicilan tetap mulai Januari 2027, berhenti saat saldo pembuka habis. Isian sisa masa itu **kosong** di masukan ini, dan kosong berarti saldo pembuka **tidak diamortisasi** (bukan memakai masa amortisasi 36 bulan). Jadi bagian ini nol dan 150 juta itu dibawa terus.
- Amortisasi bulan itu = amortisasi kapitalisasi baru + amortisasi saldo pembuka.
- Saldo akhir = saldo akhir bulan lalu + dikapitalisasi − amortisasi.

Penyajian:
- Neraca: saldo aset pengembangan = "aset tetap kelolaan engine", bagian dari jumlah aset (K-102), di luar modal kerja.
- Arus kas: jumlah yang dikapitalisasi disajikan sebagai pengeluaran arus kas investasi (K-103). Gajinya sendiri dibayar seperti biaya SDM lain (K-56).
- PPN: kapitalisasi ini kapitalisasi biaya dalam, **tidak** masuk dasar PPN masukan dan tidak menimbulkan utang.
- Laba rugi: amortisasi masuk beban pokok penjualan **langsung** (K-37), tidak dibagi ke lini jasa, tidak lewat pool, dan tidak terkena faktor serap; ia termasuk penyusutan total (K-101).

Input: L2.E8.PORSI_KAPITAL, L2.E8.MASA_AMORT_PENGEMBANGAN, L2.E8.SISA_MASA_PENGEMBANGAN (kosong).
Saldo awal: L2.E8.SALDO_PENGEMBANGAN.

---

## E. Upah langsung, pool biaya layanan, dan beban pokok

**K-29 Pool biaya layanan.** Sepuluh pool, dengan sifat dan basis alokasi. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti operasi laboratorium.

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | Upah tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × (1 − porsi dikapitalisasi, K-28) | SEMI | jam orang lini |
| 2 | Gaji staf penyelia | Biaya SDM kelompok STAF_PABRIK × (1 − porsi dikapitalisasi) | TETAP | jam orang lini |
| 3 | Penyusutan peralatan layanan | **Seluruh** penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64), termasuk kendaraan operasi dan gedung sewa | TETAP | jam instrumen lini |
| 4 | Pemeliharaan dan kalibrasi peralatan | Bagian dasar: dasar × indeks inflasi | SEMI | jam instrumen lini |
| 5 | Kendaraan operasional | Bagian dasar: dasar × indeks inflasi | SEMI | jam orang lini |
| 6 | Akreditasi dan lisensi layanan | Dasar × indeks inflasi | TETAP | unit dikerjakan lini |
| 7 | Utilitas operasi | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam instrumen lini |
| 8 | Asuransi operasi dan tanggung gugat | Dasar × indeks inflasi | TETAP | jam orang lini |
| 9 | Pelatihan dan sertifikasi personel | Dasar × indeks inflasi | TETAP | jam orang lini |
| 10 | Pemeliharaan fasilitas operasi | Dasar × indeks inflasi | TETAP | luas area lini |

Jam orang lini dan jam instrumen lini ada di K-22; unit dikerjakan lini di K-12; luas area per lini jasa diisi langsung. Pool 1, 2, dan 3 dikalikan porsi biaya bersama engine, yang = 1 karena paket hanya berisi satu engine (kosong berarti nol, bukan 1). Porsi dikapitalisasi hanya mengurangi pool 1 dan 2, tidak pool 3.
Input: L2.E8.POOL_PEML_ALAT_DASAR, L2.E8.POOL_KENDARAAN_DASAR, L2.E8.POOL_LISENSI_DASAR, L2.E8.POOL_UTIL_OPS_DASAR, L2.E8.POOL_ASURANSI_OPS_DASAR, L2.E8.POOL_PELATIHAN_DASAR, L2.E8.POOL_PEML_FASILITAS_DASAR, L2.E8.LUAS_JASA, L2.E8.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 7 punya tarif per jam di atas bagian dasarnya, pada harga Desember 2026:
- pool 4 (pemeliharaan dan kalibrasi peralatan): tarif per **jam instrumen**; bagian mengikuti kegiatan = tarif × jumlah jam instrumen semua lini bulan itu (K-22) × indeks inflasi;
- pool 5 (kendaraan operasional): tarif per **jam orang**; bagian mengikuti kegiatan = tarif × jumlah jam orang semua lini bulan itu (K-22) × indeks inflasi. Jam orang di sini jam ketiga peran, bukan hanya petugas sampling;
- pool 7 (utilitas operasi): tarif per **jam instrumen**; bagian mengikuti kegiatan = tarif × jumlah jam instrumen semua lini × indeks inflasi × (1 + skenario energi).

Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool tunai (pool 4–10), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke lini jasa menurut porsi basis pool asalnya (jam instrumen lini terhadap jumlah jam instrumen untuk pool 4 dan 7; jam orang lini terhadap jumlah jam orang untuk pool 5), tanpa faktor serap. Ia menambah overhead per lini (K-32 butir 5).

Input: L2.E8.POOL_PEML_ALAT_TARIF, L2.E8.POOL_KENDARAAN_TARIF, L2.E8.POOL_UTIL_OPS_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4, 5, dan 7: bagian dasar saja) × porsi variabel pool itu (pool 1: 20%, pool 4: 40%, pool 5 dan 7: 50%). Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E8.POOL_VAR_PCT.

**K-31 Faktor serap dan beban kapasitas menganggur.**
- Faktor serap = min(1; utilisasi peran penentu (K-21) ÷ utilisasi kapasitas normal (0,85)).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap (jumlah bagian tetap semua pool − jumlah yang diserap) dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak dibagi ke lini jasa. Bagian variabel selalu terserap penuh.

Di masukan ini faktor serap 1 di Januari dan Maret, dan 0,9465 di Februari.
Input: L2.E8.KAP_NORMAL.

**K-32 Urutan dan cara alokasi pool.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4, 5, dan 7 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke lini jasa menurut porsi basis lini itu terhadap jumlah basis semua lini (jam orang, jam instrumen, unit dikerjakan, atau luas area; lihat tabel K-29).
5. Tambahkan bagian mengikuti kegiatan per lini (K-29a). Hasilnya **overhead per lini jasa**.

Tidak ada alokasi bertahap antarpool. Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu masuk beban kapasitas menganggur (tidak terjadi di masukan ini).

**K-33 Upah langsung per lini dan beban tenaga menganggur.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan termasuk lembur, upah harian, THR, bonus, BPJS) × porsi biaya bersama (= 1) dipecah dua:
- Upah langsung terserap = biaya itu × porsi kapasitas orang terserap (K-21). Dibagi ke lini jasa menurut porsi jam orang lini (K-22) terhadap jumlah jam orang semua lini.
- **Beban tenaga menganggur** = biaya itu × (1 − porsi kapasitas orang terserap). Dibebankan langsung ke beban pokok penjualan bulan itu, tidak dibagi ke lini jasa.

Satu tarif rata-rata berlaku untuk ketiga peran: tidak ada upah per peran. Upah langsung tidak terkena faktor serap overhead (K-31). Upah harian sendiri dihitung di K-52.

**K-36 Varians biaya layanan.** Pada bulan BP varians nol.
Input: L2.E8.BIAYA_GL, L2.E8.BIAYA_KARTU (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Beban pokok per lini jasa = jumlah biaya bahan semua bahan (K-25)
- \+ upah langsung per lini (K-33)
- \+ biaya perjalanan sampling (K-26, bruto)
- \+ biaya subkontraktor dan biaya langsung lain (K-27)
- \+ overhead per lini jasa (K-32).

Beban pokok penjualan di laporan = jumlah beban pokok semua lini jasa + beban kapasitas menganggur (K-31) + beban tenaga menganggur (K-33) + amortisasi aset pengembangan (K-28) + varians (nol, K-36). Jasa tidak bersediaan: seluruh biaya layanan dibebankan pada bulan terjadinya; yang tersisa di neraca hanya persediaan bahan (K-25) dan aset pengembangan (K-28). Sebagai kontrol: jumlah overhead semua lini + beban kapasitas menganggur = jumlah nilai sepuluh pool + bagian mengikuti kegiatan; jumlah upah langsung semua lini + beban tenaga menganggur = biaya SDM kelompok LANGSUNG.

---

## F. Beban penjualan

**K-40† Pengiriman.** Parameter ditagih (volume setelah skenario, K-12 butir 4) per jenis pelanggan × ongkos kirim per parameter. Ongkosnya kosong di masukan ini, jadi pos ini **nol**.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Pendapatan neto jenis pelanggan (K-16, jumlah atas lini jasa; tidak termasuk penagihan ulang biaya perjalanan dan tidak dikurangi bagian yang belum ditagih atau yang dilunasi dari uang muka) × persen komisi jenis pelanggan itu (di masukan hanya `pelanggan per order`, 2%). Dibayar tunai di bulan yang sama, tanpa PPN masukan, tanpa utang, dan tanpa akrual.
Input: L1.8.KOMISI_PCT.

**K-42† Promosi.** Dasar promosi (20 juta) × indeks inflasi. Masuk dasar PPN masukan (K-81) dan utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per jenis pelanggan per bulan, tidak diindeks (di masukan `pelanggan per order` 2,5 juta per bulan). Masuk dasar PPN masukan (K-81) dan utang lain-lain, tidak masuk akrual.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman (nol) + komisi (K-41) + promosi + listing + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (di masukan hanya kendaraan pemasaran, Januari dan Februari) + beban kerugian piutang (K-90; boleh negatif) + beban penjualan khusus engine (K-18, jumlah semua jenis pelanggan). Beban penjualan khusus engine masuk dasar PPN masukan dan utang lain-lain.

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi: sewa kantor jangka pendek, listrik dan air kantor, telepon dan internet, ATK, perjalanan, jasa profesional, perizinan, asuransi non-operasi, TI, pemeliharaan kantor dan kendaraan, representasi, sumbangan, administrasi bank, dan lain-lain. Di masukan ini ada dua departemen dan tujuh pos yang berisi (sewa kantor, listrik dan air, telepon dan internet, ATK, jasa profesional, TI di kedua departemen, administrasi bank); jumlah dasarnya 57,5 juta per bulan. Semuanya masuk dasar PPN masukan, masuk akrual, dan masuk utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM (peralatan kantor).
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (20 juta × 25% = 5 juta per bulan). Tidak diindeks, dibayar tunai di bulan yang sama, tidak kena PPN, dan tidak masuk akrual maupun utang.

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (analis laboratorium, petugas sampling, penyelia mutu), TIDAK_LANGSUNG, STAF_PABRIK (staf penyelia laboratorium), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus; jumlah khusus kosong, jadi 47, 8, 6, 6, dan 10 orang tetap sepanjang horizon. Jumlah orang kelompok LANGSUNG dibagi ke peran dengan porsi peran (K-10). Pekerja harian diisi per peran di K-10, tidak menambah jumlah orang kelompok LANGSUNG, dan biayanya mengikuti K-52. Jumlah orang **tidak** mengikuti jam dibutuhkan.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.

**K-51† Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (LANGSUNG 10%, TIDAK_LANGSUNG 5%, kelompok lain kosong) dan tidak terkait dengan jam lembur terencana di K-10.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan pengganti.** Hanya untuk kelompok LANGSUNG, **di atas** gaji bulanannya. Upah harian = jumlah jam pekerja harian semua peran (K-10) × tarif jam harian (35.000) × indeks upah × (1 + skenario upah). Tarif jam harian satu angka untuk semua peran. Jam pekerja harian mengikuti hari hadir (K-10), bukan jam yang benar-benar dibutuhkan. Engine ini tidak punya upah borongan dan tidak punya biaya shift (K-11a), jadi angka ini sudah angka akhir yang masuk ke biaya SDM. Contoh Januari: (2 × 8 × 24,5 + 2 × 8 × 25) jam = 792 jam × 35.000 × 1,06 = 29.383.200.
Input: L2.E8.HC_HARIAN_R, L2.E8.JAM_SHIFT, L2.E8.HARI_ABSEN, L1.9.TARIF_JAM_HARIAN.

**K-53† THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok (dasar upah tanpa lembur). Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54† Bonus.** Sama dengan THR, memakai faktor bonus (0,5 untuk LANGSUNG dan TIDAK_LANGSUNG, 1 untuk kelompok lain) dan bulan bonus (di masukan: 2). Jadi seluruh utang bonus (saldo pembuka + akrual Januari + akrual Februari) dibayar di Februari, dan di akhir Maret saldonya hanya akrual Maret.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (JHT, JKK, JKM). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur dan upah harian. Di masukan ini batas Kesehatan (12 juta) mengikat untuk kelompok UMUM, dan batas JP (10 juta) mengikat untuk STAF_PABRIK dan UMUM. Iuran bagian karyawan, potongan PPh 21, dan iuran atas pekerja harian tidak dimodelkan.
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian bulan itu, hanya LANGSUNG) × hari gaji belum dibayar (5) ÷ hari kalender, untuk **kelima** kelompok termasuk LANGSUNG. Inilah satu-satunya utang gaji; engine tidak mencatat utang gaji sendiri. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor (10) ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57† Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum dan bersifat nonkas. Pembayaran pesangon (25 juta di Februari) mengurangi liabilitas dan kas, tanpa beban. Pengukuran kembali (positif = liabilitas naik; 12 juta di Maret) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah langsung per lini jasa dan beban tenaga menganggur (K-33), keduanya beban pokok penjualan bulan itu;
- TIDAK_LANGSUNG ke pool 1 (K-29), kecuali bagian yang dikapitalisasi sebagai aset pengembangan (K-28);
- STAF_PABRIK ke pool 2 (K-29), kecuali bagian yang dikapitalisasi (K-28);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60† Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil apa adanya dari register aset (saldo per 31 Des 2026), sama dengan saldo pembuka neraca untuk aset itu; akumulasi tidak dihitung ulang dari tanggal perolehan.
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo aset dalam penyelesaian (AdP) aset itu, termasuk belanja bulan itu, dipindah ke harga perolehan. Di masukan ini peralatan laboratorium baru dibelanjakan Januari (300 juta) dan Februari (150 juta) dan siap pakai Februari: AdP 300 juta di akhir Januari dan nol sesudahnya.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis, dihitung dari bulan perolehan. Aset dalam penyelesaian tidak disusutkan. Nilai sisa yang kosong berarti nol. Penyusutan per tujuan:
- PABRIK (peralatan uji lama, kendaraan operasi, peralatan laboratorium baru mulai Februari) ke pool penyusutan peralatan layanan (pool 3, K-29), lalu ke beban pokok lewat overhead per lini jasa atau beban kapasitas menganggur; tidak ada bagian yang masuk persediaan;
- JUAL (kendaraan pemasaran) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Aset pengembangan kelolaan engine tidak dicatat di register ini (K-28). Jumlah unit instrumen di K-11 diisi tersendiri dan tidak dihitung dari register ini.
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan pemasaran dilepas Maret dengan hasil 150 juta; nilai bukunya akhir Februari 140 juta, jadi **laba** 10 juta.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini gedung laboratorium (tujuan **PABRIK**) mulai Februari, 30 juta per bulan untuk 36 bulan, diskonto 12% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai untuk seluruh 36 bulan.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka (pembayaran pertama tidak didiskonto). Aset hak guna awal sama besar (di masukan ini 912.257.402,63).
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa. Karena bertujuan PABRIK, penyusutannya masuk pool 3 (K-29).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak, dan berhenti saat saldo pembuka habis. Di masukan ini saldo pembuka 9 juta ÷ sisa masa 3 bulan = 3 juta per bulan (habis di Maret), dan pembayaran Januari 36 juta bermasa 12 bulan menambah 3 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, 14 pos K-45 + overhead tunai engine) bulan itu × hari akrual (5) ÷ hari kalender. **Overhead tunai engine** = pool layanan tunai (pool 4–10, bagian dasar dan bagian bertarif, K-29a) + biaya perjalanan sampling (K-26, bruto) + biaya subkontraktor dan biaya langsung lain (K-27), semua lini jasa. Akrual tanpa PPN.
Tidak masuk dasar akrual: pembelian bahan, komisi, promosi, listing, beban penjualan khusus engine, biaya bersama, semua biaya SDM, dan kapitalisasi aset pengembangan. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68† Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas, nol). Bila kas itu di bawah kas minimum (1 miliar), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon 1 miliar − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Kas akhir = kas sebelum revolver + penarikan − pelunasan. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu; saldo pembuka 300 juta). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Pada masukan ini revolver lunas di Januari, tidak bergerak di Februari, dan ditarik di Maret sampai kas tepat 1 miliar.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan penagihan, dan untuk uang muka kontrak pada bulan uang itu **diterima**. Dasar per jenis pelanggan = dasar PPN keluaran di K-19 butir 6 (dasar tagihan + uang muka kontrak diterima bulan itu; bukan pendapatan neto) × porsi kena PPN jenis pelanggan itu. Jumlah semua jenis pelanggan ditambah pendapatan penagihan ulang biaya perjalanan (K-15, seluruhnya kena PPN, tanpa porsi). PPN keluaran = dasar × tarif PPN (11%). Porsi kena PPN 1 untuk semua jenis pelanggan kecuali `klinik mitra` 0,2; porsi itu berlaku untuk seluruh tagihan pelanggan itu, bukan per lini jasa. Di masukan ini uang muka diterima 250 juta di Januari (instansi pemerintah) dan 150 juta di Februari (kontrak korporasi). Pendapatan yang diakui dari uang muka dan saldo pembuka uang muka kontrak **tidak** dikenai PPN keluaran lagi (K-19).
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan dan dasar pembelian non-bahan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. PPN masukan = (pembelian bahan + dasar pembelian non-bahan + belanja modal register aset, K-61) × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (90%). Satu porsi berlaku untuk semua jenis pembelian.
- Pembelian bahan = jumlah nilai pembelian keempat bahan (K-24), yaitu nilai yang **dibeli**, bukan yang dipakai.
- Dasar pembelian non-bahan = 14 pos beban umum tunai (K-45) + overhead tunai engine (K-66: pool 4–10, perjalanan sampling, subkontraktor, biaya langsung lain) + pengiriman (nol) + promosi (K-42) + listing (K-43) + beban penjualan khusus engine (K-18).

Kapitalisasi aset pengembangan (K-28) **tidak** masuk dasar. Tidak masuk juga: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi biaya bersama, penyusutan dan amortisasi, dan pajak. PPN yang tidak dapat dikreditkan (10%) tidak ditambahkan ke beban mana pun.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif; saldo pembuka 120 juta disetor Januari); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldonya positif di ketiga bulan.

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (4 juta per bulan) − rugi fiskal awal tahun (50 juta, angka tetap untuk setahun, dikurangkan sekali dari angka kumulatif). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh (22%). Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Koreksi fiskal positif menambah penghasilan kena pajak.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (40 juta per bulan) dan pelunasan PPh 29 (20 juta di Maret) dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer (pembuka 10 juta; lalu 8, 5, dan −2 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu (2, 3, dan 7 juta); nonkas. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi. Saldo negatif di Maret tidak dipindah ke liabilitas.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di OPS-50 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per jenis pelanggan = **dasar tagihan** jenis pelanggan bulan itu (K-19 butir 5, bukan pendapatan neto) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. DSO 45, 14, 60, dan 30 hari; faktor hari boleh di atas 1 (mis. 60 ÷ 31), dan saldo tetap dihitung dari tagihan bulan itu saja. Piutang termasuk PPN dan tidak dikurangi komisi atau beban penjualan; penagihan ulang biaya perjalanan (K-15) tidak menimbulkan piutang; aset kontrak (K-19) tidak dikurangkan lagi. Cadangan kerugian per jenis pelanggan = saldo piutang × persen cadangan. Beban kerugian piutang bulan itu = jumlah cadangan akhir − jumlah cadangan bulan lalu (negatif = pemulihan, terjadi di Januari dan Februari); disajikan di beban penjualan (K-44) dan nonkas. Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per jenis pelanggan.

**K-91† Utang usaha bahan.** Saldo = nilai pembelian keempat bahan bulan itu (K-24, K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan (30) ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain (20) ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal dan kapitalisasi aset pengembangan tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka lapis umum.** Uang muka pemasok diisi sebagai saldo akhir bulan (15, 15, 10 juta; pembuka 12 juta); perubahannya adalah arus kas operasi. Uang muka pelanggan lapis umum kosong (nol); uang muka kontrak dicatat di engine (K-19).
Input: L1.14.UM_PELANGGAN (kosong), L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = jumlah saldo Rp keempat bahan (K-25). Tidak ada barang dalam proses, barang jadi, atau penyisihan penurunan nilai.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak semua jenis pelanggan, K-19, dan uang muka dinas, K-26) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap bertanda di liabilitas modal kerja (K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha bahan (K-91) + utang lain-lain (K-92) + uang muka pelanggan lapis umum (nol) + akrual + utang THR + utang gaji (K-56) + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (liabilitas kontrak semua jenis pelanggan, K-19).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain (3 juta di Februari) − beban provisi (K-67); engine tidak menyumbang pos ini (penagihan ulang biaya perjalanan ada di pendapatan bersih, K-16)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman (berjangka dan revolver) + bunga sewa − pendapatan bunga − laba selisih kurs (nol)
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain (= − pengukuran kembali imbalan kerja, K-57)
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + amortisasi aset pengembangan kelolaan engine (K-28), yaitu **seluruh** penyusutan dan amortisasi yang terjadi bulan itu. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset = kas + aset modal kerja (K-95) + nilai buku aset tetap register + aset dalam penyelesaian + aset hak guna + aset pengembangan kelolaan engine (K-28) + saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset) + kas dibatasi dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset register (K-63; rugi ditambahkan)
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, aset kontrak, uang muka dinas, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk liabilitas kontrak dan saldo PPN)
  - − pengukuran kembali imbalan kerja (12 juta di Maret: pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba, jadi dikurangkan)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), uang muka kontrak diterima beserta PPN-nya, dan pembayaran biaya dibayar di muka berada di operasi. Biaya SDM yang dikapitalisasi tidak ada di laba bersih dan tidak ada di operasi; ia muncul di investasi.
- **Investasi** = hasil pelepasan aset tetap register − belanja modal register (tanpa PPN) − biaya pengembangan yang dikapitalisasi bulan itu (K-28).
- **Pendanaan sebelum revolver** = pencairan pinjaman − angsuran − porsi pokok sewa + setoran modal − dividen.
- **Pendanaan** = pendanaan sebelum revolver + penarikan (pelunasan) revolver.
- **Arus kas bersih** = operasi + investasi + pendanaan.
- **Kas akhir** = kas awal + arus kas bersih (+ efek kurs atas kas, langsung ke kas).

**K-104† Pos memo.**
- PPh badan tahun berjalan = angka kumulatif di K-83.
- Dasar pembelian non-bahan kena PPN = angka di K-81 (tanpa pembelian bahan dan belanja modal).
- Saldo PPN = saldo bertanda di K-82 (positif kurang bayar, negatif lebih bayar).
- Utang PPh = saldo bertanda di K-84.
- OCI pengukuran kembali = − pengukuran kembali imbalan kerja; OCI lindung nilai nol.

---

## O. Pos rincian, akun TB, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang tidak punya isian (misalnya pemeriksaan klinik rujukan × kontrak korporasi) bernilai nol.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS50.SAMPEL_UJI | Sampel masuk antrean uji per lini × pelanggan (K-12 butir 1), sesudah tolak sampel; dalam **sampel**, bukan parameter; **tidak** dikurangi order ditolak karena kapasitas; **tidak** termasuk sampel QC dan pekerjaan tanpa tagihan. |
| L3.OPS50.HENTI_PCT | Porsi waktu henti per instrumen (K-11) = (jam kalibrasi + jam henti) ÷ jam operasi kotor seluruh unit; pecahan; tidak memengaruhi laporan. |
| L3.OPS50.JAM_ANALIS_PARAM | Jam analis per parameter per lini (K-20) = preparasi per sampel ÷ parameter per sampel + jam run; **sebelum** porsi pekerjaan ulang, QC, dan tunggu; **tidak** termasuk jam verifikasi dan jam instrumen. |
| L3.OPS50.JAM_SAMPLING_PARAM | Jam petugas sampling per parameter per lini (K-20) = jam per order ÷ (sampel per order × parameter per sampel); **sebelum** porsi pekerjaan ulang, QC, dan tunggu. |
| L3.OPS50.PORSI_QC | Porsi QC per lini (K-20) = sampel QC ÷ sampel per batch; pembagi **tidak** memuat sampel QC; pecahan. |
| L3.OPS50.KM_PER_PARAM | Jarak perjalanan per parameter per lini (K-26), dalam km; **bukan** rupiah dan belum dikalikan volume. |
| L3.OPS50.GAS_PER_PARAM | Gas instrumen per parameter per lini (K-23) = injeksi × gas per injeksi; **sebelum** pekerjaan ulang dan kedaluwarsa; nol untuk lini tanpa injeksi. |
| L2.E8.JAM_TERSEDIA | Jam tersedia **reguler** per peran (K-10); termasuk pekerja harian; **tidak** termasuk jam lembur terencana. |
| L2.E8.VOL_KERJA_P | Parameter dikerjakan per lini (K-12) = ditagih + tanpa tagihan; **tidak** termasuk parameter ditolak, sampel QC, dan pekerjaan ulang. |
| L2.E8.PDPT_KOTOR | Pendapatan kotor per lini × pelanggan (K-13), **sebelum** diskon kontrak dan potongan SLA; **tidak** termasuk penagihan ulang perjalanan dan pekerjaan tanpa tagihan. |
| L2.E8.POTONGAN_SLA | Potongan SLA per lini × pelanggan (K-14) = persen × (kotor − diskon); **tidak** termasuk diskon kontrak; angka positif (pengurang pendapatan). |
| L2.E8.PDPT_NETO | Pendapatan neto per lini × pelanggan (K-16) = kotor − diskon − potongan SLA; **tidak** termasuk penagihan ulang perjalanan; **tidak** dikurangi komisi, uang muka, dan bagian yang belum ditagih. |
| L2.E8.PDPT_TAGIH_DINAS | Pendapatan penagihan ulang perjalanan per lini (K-15), hanya atas parameter yang ditagih, tanpa PPN; **tidak** termasuk perjalanan pekerjaan tanpa tagihan; terpisah dari pendapatan neto, tetapi ikut pendapatan bersih laporan. |
| L2.E8.ASET_BELUM_TAGIH | **Saldo** aset kontrak per pelanggan (K-19 butir 1), tanpa PPN; bukan kenaikannya. |
| L2.E8.DIAKUI_DARI_MUKA | Bagian pendapatan bulan itu yang dilunasi dari uang muka, per pelanggan (K-19 butir 3); **termasuk** pengakuan saldo pembuka; **bukan** tambahan pendapatan. |
| L2.E8.PDPT_MUKA | **Saldo** liabilitas kontrak per pelanggan (K-19 butir 4); bukan uang muka yang diterima bulan itu. |
| L2.E8.TAGIHAN | Dasar tagihan per pelanggan (K-19 butir 5), **tanpa** PPN; **tidak** termasuk penagihan ulang perjalanan dan uang muka diterima. |
| L2.E8.IF_DASAR_PPN | Dasar PPN keluaran per pelanggan (K-19 butir 6) = dasar tagihan + uang muka kontrak diterima bulan itu; **sebelum** dikali porsi kena PPN (jadi klinik mitra ditulis penuh) dan **bukan** PPN-nya; **tidak** termasuk penagihan ulang perjalanan dan saldo pembuka uang muka. |
| L2.E8.JAM_DIBUTUHKAN | Jam dibutuhkan per peran (K-21): tertagih + tanpa tagihan + ulang + QC + tunggu; **tidak** termasuk jam menganggur dan **tidak** dibatasi kapasitas. |
| L2.E8.UTIL_PENENTU | Utilisasi total terbesar di antara ketiga peran (K-21), penyebut jam reguler **tanpa** lembur; **bukan** utilisasi tertagih dan tidak dibatasi 1. |
| L2.E8.TERSERAP_PCT | Porsi kapasitas orang terserap (K-21), ketiga peran digabung, penyebut **dengan** lembur, paling besar 1; dipakai upah, **bukan** faktor serap overhead. |
| L2.E8.JAM_ORANG_P | Jam orang per lini (K-22), ketiga peran, **termasuk** ulang, QC, tunggu, dan pekerjaan tanpa tagihan. |
| L2.E8.JAM_ALAT_P | Jam instrumen per lini (K-22), semua instrumen, termasuk pekerjaan ulang dan tanpa tagihan; **tidak** termasuk QC, tunggu, kalibrasi, dan waktu henti. |
| L2.E8.PAKAI | Pemakaian per lini × bahan (K-23) dalam satuan, termasuk pekerjaan ulang dan kedaluwarsa; **tidak** termasuk kebutuhan sampel QC; **bukan** rupiah. |
| L2.E8.BELI_RP | Nilai pembelian per bahan (K-24) = jumlah dibeli × harga beli bulan itu, tanpa PPN; **bukan** nilai dipakai. |
| L2.E8.HARGA_RATA | Harga rata-rata tertimbang per bahan (K-25); **bukan** harga beli bulan itu. |
| L2.E8.SALDO_BAHAN | **Saldo** Rp persediaan per bahan (K-25). |
| L2.E8.BIAYA_DINAS | Biaya perjalanan sampling per lini (K-26), sesudah indeks inflasi, **bruto** (tidak dikurangi penagihan ulang) dan termasuk pekerjaan tanpa tagihan; **tidak** termasuk upah petugas sampling dan pool kendaraan. |
| L2.E8.BIAYA_SUBKON | Biaya subkontraktor per lini (K-27), sesudah indeks inflasi; **tidak** termasuk biaya langsung lain. |
| L2.E8.KAPITAL_PENGEMBANGAN | Biaya SDM TIDAK_LANGSUNG dan STAF_PABRIK yang dikapitalisasi **bulan itu** (K-28); bukan saldo. |
| L2.E8.AMORT_PENGEMBANGAN | Amortisasi bulan itu (K-28) atas kapitalisasi sejak Januari 2027, termasuk kapitalisasi bulan itu; amortisasi saldo pembuka nol karena sisa masanya kosong. |
| L2.E8.SALDO_PENGEMBANGAN | **Saldo** aset pengembangan (K-28), termasuk saldo pembuka 150 juta yang tidak berkurang. |
| L2.E8.UPAH_VARIABEL | Upah harian (K-52); **tidak** termasuk gaji bulanan, lembur, THR, bonus, dan BPJS; engine tanpa biaya shift. |
| L2.E8.OVH_GERAK | Overhead mengikuti kegiatan per lini (K-29a), jumlah bagian bertarif pool 4, 5, dan 7; **tidak** termasuk bagian dasar pool. |
| L2.E8.FAKTOR_SERAP | Faktor serap (K-31) = utilisasi peran penentu ÷ 0,85, paling besar 1. |
| L2.E8.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap sepuluh pool (bagian dasar) yang tidak terserap; **tidak** termasuk bagian mengikuti kegiatan dan beban tenaga menganggur. |
| L2.E8.OVH_PRODUK | Overhead per lini (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, upah langsung, dan amortisasi pengembangan. |
| L2.E8.UPAH_PRODUK | Upah langsung per lini (K-33) = biaya SDM LANGSUNG (gaji, lembur, upah harian, THR, bonus, BPJS) × porsi terserap × porsi jam orang lini; **tidak** termasuk beban tenaga menganggur. |
| L2.E8.BENCH | Beban tenaga menganggur (K-33) = biaya SDM LANGSUNG × (1 − porsi terserap); satu angka untuk semua peran. |
| L2.E8.HPP | Beban pokok per lini (K-37) = bahan + upah langsung + perjalanan sampling + subkontraktor + biaya langsung lain + overhead; **tidak** termasuk beban kapasitas menganggur, beban tenaga menganggur, dan amortisasi pengembangan. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM dan penyusutan dicatat di akun SDM dan penyusutan, bukan di akun beban pokok, dan beban kapasitas menganggur serta beban tenaga menganggur dicatat lagi di akunnya sendiri walau isinya sudah ada di akun sifat. Nilai bahan yang dipakai dicatat di akun K8_HPP, dan biaya SDM yang dikapitalisasi dikurangkan lewat akun KAPITALISASI_BIAYA (akun SDM-nya sendiri tetap penuh). Karena itu jumlah semua akun laba rugi TB = −(laba bersih kumulatif) + saldo akun IDLE + saldo akun K8_BENCH; laba rugi laporan dihitung dari K-100, bukan dari jumlah akun. Paket ini satu engine; tidak ada eliminasi.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| K8_PDPT_JASA | pendapatan **kotor** semua lini dan pelanggan (K-13), sebelum diskon dan potongan SLA; kredit |
| POTONGAN | diskon kontrak (K-14); debit |
| K8_POT_SLA | potongan SLA (K-14); debit |
| K8_PDPT_ULANG | pendapatan penagihan ulang perjalanan (K-15); kredit |
| JUAL_KHUSUS | beban penjualan khusus engine (K-18), tanpa komisi |
| K8_HPP | nilai bahan yang dipakai saja: biaya bahan semua lini dan keempat bahan (K-25); **tidak** memuat upah, perjalanan, overhead, dan unsur beban pokok lain; debit |
| K8_DINAS, K8_SUBKON, K8_LAIN | biaya perjalanan sampling bruto (K-26); subkontraktor; biaya langsung lain (K-27) |
| K8_OVH_PEML_ALAT, K8_OVH_KENDARAAN, K8_OVH_UTIL_OPS | pool 4, 5, 7: bagian dasar + bagian mengikuti kegiatan (K-29, K-29a) |
| K8_OVH_LISENSI, K8_OVH_ASURANSI_OPS, K8_OVH_PELATIHAN, K8_OVH_PEML_FASILITAS | pool 6, 8, 9, 10 (K-29) |
| IDLE | beban kapasitas menganggur (K-31); hanya arus Februari yang berisi |
| K8_BENCH | beban tenaga menganggur (K-33) |
| K18_BEBAN_AMORT_PENGEMBANGAN | amortisasi aset pengembangan (K-28) |
| VARIANS | nol |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | beban **kelima** kelompok (K-51, K-53 sampai K-55), bukan pembayarannya dan tanpa dikurangi kapitalisasi; GAJI_POKOK memuat gaji bulanan termasuk tunjangan dan lembur |
| KAPITALISASI_BIAYA | pengurang beban: biaya SDM TIDAK_LANGSUNG dan STAF_PABRIK yang dikapitalisasi (K-28); **kredit** |
| UPAH_HARIAN | upah harian (K-52) |
| IMBALAN | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90); arus Januari dan Februari kredit |
| KIRIM | nol (K-40) |
| KOMISI, PROMOSI, LISTING | K-41, K-42, K-43 |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PROFESIONAL, GA_TI, GA_BANK | beban umum tunai yang diisi (K-45), kedua departemen dijumlah; tujuh akun GA lain nol |
| JASA_MANAJEMEN | alokasi biaya bersama (K-45) |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan aset tetap dan aset hak guna, semua tujuan (K-62, K-64); tanpa amortisasi pengembangan |
| BUNGA_BANK, BUNGA_SEWA | bunga kedua fasilitas (K-70, K-71); bunga sewa (K-64) |
| PDPT_BUNGA | input bulanan; kredit |
| LAIN_LAIN | input lain-lain (K-100); kredit |
| LABA_JUAL_ASET | laba (rugi) pelepasan aset tetap (K-63); di masukan ini laba di Maret, jadi **kredit** |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 (beban = debit) |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | nol |
| ELIMINASI, MAP | tidak muncul di TB paket ini |
| PPN_MASUK | akun aset tanpa saldo sendiri: jumlah PPN masukan sejak Januari (K-81); debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| PPH25 | akun aset tanpa saldo sendiri: jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29); debit |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| K8_ASET_KONTRAK, K8_LIAB_MUKA | saldo aset kontrak; − saldo liabilitas kontrak (K-19), semua pelanggan |
| K8_PERS_HABIS, K8_UM_DINAS | saldo keempat bahan (K-25); saldo uang muka dinas (K-26) |
| UTANG_GAJI | − utang gaji kelima kelompok, **termasuk** LANGSUNG (K-56) |
| K18_ASET_PENGEMBANGAN | saldo aset pengembangan (K-28) |
| SALDO_LABA | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit): KAS, PIUTANG (bruto), CKPN (kredit), UM_BELI, PREPAID, ASET_TETAP, AKUM (kredit), ADP, ROU, ASET_PAJAK_TANGGUHAN (bertanda; kredit di Maret), UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI (bertanda; debit di Maret) |
| UM_JUAL, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, UTANG_PPH_FINAL | nol |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** jam instrumen tersedia, utilisasi instrumen, dan cek kapasitas instrumen; jam menganggur per peran, utilisasi tertagih dan utilisasi total per peran, nama peran penentu, cek kapasitas jam orang, kebutuhan orang per peran, cek pembagian orang per peran; harga bersih, biaya, upah, dan margin per parameter ditagih, markup atas biaya tenaga, rasio biaya karyawan; bagian variabel beban pokok; cek mutasi persediaan bahan dan cek alokasi.

**Memo lapis khusus:** nilai parameter yang ditolak karena kapasitas; pendapatan, biaya perjalanan, upah, bahan, penyusutan, biaya, dan margin per sampel; margin per parameter; biaya bahan per injeksi; penyusutan per jam instrumen; biaya tenaga langsung per jam tersedia; jam ulang dan QC; umur stok reagen; serta penjumlah ulang pendapatan, beban analis, beban bahan, beban penyusutan instrumen, beban sampling, persediaan, piutang, dan pendapatan diterima di muka.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: jam tertagih dan jam dibayar, pendapatan, pemakaian bahan, biaya SDM langsung menurut buku besar, upah per lini menurut kartu biaya, stok reagen menurut kartu, nilai laporan hasil uji terbit, serta order selesai, terbit, dan tepat waktu.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E8.JAM_TERTAGIH_AKTUAL, L2.E8.JAM_DIBAYAR_AKTUAL, L2.E8.PDPT_GL, L2.E8.PAKAI_GL, L2.E8.BIAYA_SDM_GL, L2.E8.UPAH_KARTU, L3.OPS50.STOK_REAGEN_AKTUAL, L3.OPS50.NILAI_LHU_AKTUAL, L3.OPS50.ORDER_SELESAI_AKTUAL, L3.OPS50.ORDER_TERBIT_AKTUAL, L3.OPS50.ORDER_TEPAT_AKTUAL, dan pembanding biaya layanan di K-36.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E8` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus. Anggota engine tidak punya atribut.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| lini jasa `p` | E8 | `uji air dan lingkungan`, `uji pangan dan pakan`, `uji mikrobiologi`, `kalibrasi alat`, `pemeriksaan klinik rujukan` | K-12 sampai K-37 |
| jenis pelanggan `c` | E8 | `kontrak korporasi`, `pelanggan per order`, `instansi pemerintah`, `klinik mitra` | dipakai bersama lapis umum; K-12 sampai K-19, K-41, K-43, K-80, K-90 |
| peran `r` | E8 | `analis laboratorium`, `petugas sampling`, `penyelia mutu` | K-10, K-20, K-21; nama dirujuk rumus, wajib persis |
| instrumen `s` | E8 | `kromatograf gas`, `kromatograf cair`, `spektrometer serapan atom`, `spektrometer plasma`, `inkubator mikrobiologi` | K-11, K-22 |
| bahan `m` | E8 | `reagen kimia`, `standar acuan`, `gas instrumen`, `kolom dan filter` | K-23 sampai K-25; nama dirujuk rumus, wajib persis |
| pool `g` | E8 | `upah tidak langsung`, `gaji staf penyelia`, `penyusutan peralatan layanan`, `pemeliharaan dan kalibrasi peralatan`, `kendaraan operasional`, `akreditasi dan lisensi layanan`, `utilitas operasi`, `asuransi operasi dan tanggung gugat`, `pelatihan dan sertifikasi personel`, `pemeliharaan fasilitas operasi` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 sampai K-32 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50; dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan`, `SDM dan umum` | K-45 |
| aset `a` | L1 | `peralatan uji lama`, `kendaraan operasi`, `peralatan laboratorium baru` (ketiganya `PABRIK`; yang terakhir belanja Jan dan Feb, siap Februari), `kendaraan pemasaran` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `gedung laboratorium`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E8.JASA, L2.E8.KANAL, L2.E8.PERAN, L2.E8.SUMBER_DAYA, L2.E8.BAHAN, L2.E8.POOL (lewat `anggota.csv` lingkup E8); L3.OPS50.JASA, L3.OPS50.KANAL, L3.OPS50.PERAN, L3.OPS50.INSTRUMEN, L3.OPS50.BAHAN (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Di `isian.csv`, periode `*` berarti semua bulan; indeks dua dimensi ditulis `p=...|c=...`.
- Kombinasi lini × pelanggan tanpa isian: uji air dan lingkungan, uji pangan dan pakan, dan kalibrasi alat × klinik mitra; uji mikrobiologi × instansi pemerintah; pemeriksaan klinik rujukan × kontrak korporasi dan × instansi pemerintah. Semua nilainya nol.
- Isian teks lain: status `BP`; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa. Tujuan aset, tujuan sewa, dan jenis fasilitas tertulis di `anggota.csv` **dan** `isian.csv` dengan nilai yang sama.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol): parameter per sampel (K-20, K-23), sampel per order × parameter per sampel (K-20, K-26), sampel per batch (K-20), jam operasi kotor instrumen (K-11), jam tersedia reguler per peran dan jumlah jam kapasitas (K-21), stok lalu + jumlah dibeli (K-25), jumlah basis bagian mengikuti kegiatan (K-29a), jumlah basis tiap pool (K-32; bila nol, isi pool masuk beban menganggur), unit dikerjakan per lini (K-15), sisa masa saldo pembuka aset pengembangan (K-28; kosong), dan pembagi semua memo. Pada masukan ini semuanya tidak nol, kecuali sisa masa itu dan injeksi uji mikrobiologi dan kalibrasi alat di memo biaya bahan per injeksi (nilainya nol).

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan): utilisasi kapasitas normal (K-31), jumlah jam orang semua lini (K-33), hari kalender, umur aset, masa sewa, dan masa amortisasi aset pengembangan yang diisi nol (K-28). Pada masukan ini semuanya tidak nol.
