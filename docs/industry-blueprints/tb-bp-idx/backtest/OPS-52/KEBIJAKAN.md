# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-52 (penyedia tenaga alih daya: pendapatan per orang-bulan ditempatkan)

Paket: lapis 1 umum, engine E8 (jasa berbasis orang: peran, jam tertagih, lini jasa, dan biaya layanan per lini), lapis khusus OPS-52 (orang-bulan dari posisi kontrak dan posisi kosong, tarif dari biaya per orang + markup + eskalasi, jam tenaga tetap dan pengganti, rekrutmen, seragam, lembur). Satu engine, tanpa eliminasi antar-engine.
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N adalah kebijakan lapis umum; yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, jadi jangan menyalin hitungan paket lain untuk nomor itu tanpa membaca ulang. Bagian B sampai E khusus engine E8 dan lapis khusus OPS-52. Angka contoh diambil dari masukan atau dihitung darinya; bila berbeda dari `masukan/`, yang berlaku `masukan/`.

Urutan hitung yang aman: K-12 (orang-bulan), K-13 sampai K-19 (tarif, pendapatan, dasar tagihan), K-20 (jam per orang-bulan), K-21 butir 1 (jam dibutuhkan), K-10 (tenaga pengganti dan jam tersedia; tenaga pengganti **dihitung dari** jam dibutuhkan), sisa K-21 dan K-22, K-23 sampai K-27 (seragam, rekrutmen), H (SDM), I dan J (aset, sewa), D dan E (pengembangan, pool, beban pokok), lalu F, G, dan K sampai N.

Istilah tetap di dokumen ini:
- **orang-bulan** = satuan jual (satu orang ditempatkan selama satu bulan penuh); "unit terjual" lapis umum berarti orang-bulan ditagih;
- **lini penempatan** = lini jasa di engine;
- **jenis klien** = kanal di lapis umum;
- **tenaga tetap** = peran `tenaga penempatan tetap`, digaji bulanan (kelompok LANGSUNG); **tenaga pengganti** = peran `tenaga pengganti dan harian`, dibayar per jam;
- **jam alat** = jam pemakaian peralatan pos dan kendaraan.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan jual adalah **orang-bulan ditempatkan**; jumlah orang, orang-bulan, set seragam, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif per orang-bulan, harga seragam, biaya per kandidat, dan tarif jasa adalah harga **tanpa PPN**.

**K-02† Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, utang lain-lain, akrual, utang gaji, utang BPJS, aset kontrak). Pos yang dihitung ulang dari hari tidak punya saldo bulan lalu selain yang diisi di `saldo_awal.csv`; bila tidak diisi, saldo pembukanya nol.

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05† Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (5, 4, 5), jadi 26, 24, dan 26 hari. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu). Hari kerja dipakai untuk jam tersedia orang dan jam alat tersedia (K-10, K-11). Posisi kosong (K-12) dan semua saldo berbasis hari (piutang, utang, akrual, stok, aset kontrak) memakai hari **kalender**.
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians biaya layanan dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Di masukan ini indeks inflasi 1,004; 1,010024; 1,01507412 dan indeks upah 1,06 di ketiga bulan. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), serta pool layanan tunai dasar dan tarif pool (K-29, K-29a).
- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam pekerja harian (K-52).
- Diindeks eskalasi kontrak, bukan inflasi atau upah: tarif per orang-bulan (K-13).
- Tidak diindeks (nilai nominal bulan itu): harga seragam, biaya per kandidat, beban penjualan khusus engine, uang muka kontrak diterima, biaya bersama, imbalan kerja, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Semua input skenario kosong di masukan ini (faktor 1). Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume dilayani dan ditagih, tidak termasuk orang-bulan tanpa tagihan (SKEN_VOL, K-12); tarif per orang-bulan (SKEN_HARGA, K-13); harga beli seragam (SKEN_BAHAN, K-24); utilitas operasi, bagian dasar dan bagian bertarif (SKEN_ENERGI, K-29, K-29a); dasar upah bulanan dan upah harian (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu; di OPS-52 tidak ada pembelian valas (K-17). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; di masukan ini seluruhnya kosong, jadi selisih kurs nol.
Input: L1.1.KURS, L2.E8.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Orang-bulan, tarif kontrak, pendapatan, dan tenaga

Satuan "layanan" engine di paket ini adalah **orang-bulan ditempatkan**. Hitungan volume dan pendapatan per lini penempatan (`p`) dan jenis klien (`c`); hitungan jam per peran (`r`); jam alat per peralatan (`s`); perlengkapan per bahan (`m`, hanya seragam dan perlengkapan). Orang, orang-bulan, set, dan jam boleh pecahan; tidak ada pembulatan di langkah mana pun.

**K-10 Tenaga langsung per peran dan jam tersedia.** Per peran:
- Hari hadir per orang = hari kerja bulan itu (K-05) − hari tidak hadir per orang peran itu (tenaga tetap 1,5 hari; tenaga pengganti 0).
- Orang bulanan peran = jumlah orang kelompok LANGSUNG (K-50) × porsi peran. Porsi tenaga tetap 1 dan tenaga pengganti 0, jadi seluruh 484, 484, dan 492 orang adalah tenaga tetap.
- Orang tenaga pengganti **dihitung, bukan diisi** = jam dibutuhkan tenaga pengganti (K-21 butir 1) ÷ (jam kerja per orang per hari × hari hadir per orang tenaga pengganti). Januari 8.537,75 ÷ (8 × 26) = 41,05 orang. Tenaga tetap tidak punya pekerja harian (nol).
- Jam tersedia reguler = (orang bulanan peran + orang pengganti peran itu) × jam kerja per orang per hari × hari hadir per orang. Januari tenaga tetap: 484 × 8 × 24,5 = 94.864 jam.
- Jam kapasitas = jam tersedia reguler + jam lembur dibayar peran itu (hanya tenaga tetap: 1.500, 1.300, 1.700 jam). Jam lembur di sini **hanya menambah kapasitas**; biaya lembur dihitung lewat persen lembur di K-51 dan tidak bergantung pada jam ini.
- Jam pekerja harian = orang tenaga pengganti × jam kerja per orang per hari × hari hadir per orang. Angka ini dasar upah harian (K-52).

Karena orang pengganti diturunkan dari kebutuhannya, jam tersedia dan jam pekerja harian tenaga pengganti selalu sama dengan jam dibutuhkannya. Kapasitas tenaga tetap memakai 8 jam per hari dan hari hadir, **bukan** jam per shift dan shift per bulan lini di K-20.
Input: L2.E8.PORSI_PERAN, L2.E8.JAM_SHIFT, L2.E8.HARI_ABSEN, L3.OPS52.JAM_LEMBUR_DIBAYAR (mengisi L2.E8.JAM_LEMBUR), L1.1.HARI_LIBUR. Orang pengganti mengisi L2.E8.HC_HARIAN_R; jangan mengisi L2.E8.HC_HARIAN_R dan L2.E8.JAM_LEMBUR.

**K-11 Peralatan.** Per peralatan: jam alat tersedia = jumlah unit × jam operasi per unit per hari × hari kerja bulan itu × (1 − porsi waktu henti). Jam alat tersedia **tidak membatasi volume dan tidak menimbulkan biaya**; ia hanya dipakai utilisasi alat dan cek kapasitas (memo). Jam alat yang dibutuhkan per lini dihitung di K-22 dan menjadi dasar alokasi pool.
Input: L2.E8.UNIT_ALAT, L2.E8.JAM_OPERASI_ALAT, L2.E8.HENTI_ALAT_PCT.

**K-11a Shift tambahan.** Engine E8 **tidak punya** blok shift: tidak ada shift cadangan, biaya shift, atau pembulatan ke atas. Jam per shift dan shift per bulan di K-20 hanya mengubah orang-bulan menjadi jam. Jam dibutuhkan yang melebihi kapasitas tidak dibatasi dan tidak menimbulkan biaya tambahan; ia hanya memunculkan cek kapasitas (memo).

**K-12 Orang-bulan ditempatkan.** Per lini penempatan × jenis klien, berurutan:
1. Tingkat terisi = 1 − posisi kosong dalam orang-hari ÷ (posisi kontrak × hari **kalender** bulan itu). Bila posisi kontrak nol, tingkat terisi 1 (tidak terjadi di masukan ini: 24 kombinasi semuanya terisi).
2. Orang-bulan ditempatkan = posisi kontrak × tingkat terisi (sama dengan posisi kontrak − orang-hari kosong ÷ hari kalender). Contoh satpam × klien manufaktur Januari: 60 − 20 ÷ 31 = 59,3548.
3. Volume dilayani dan ditagih = orang-bulan ditempatkan − yang ditolak karena kapasitas (kosong di masukan ini, jadi nol).
4. Volume setelah skenario = volume dilayani dan ditagih × (1 + skenario volume). Inilah "unit terjual" lapis umum (per jenis klien: jumlah atas lini).
5. Orang-bulan tanpa tagihan (satpam cadangan) diisi langsung dan tidak terkena skenario volume: 2 orang-bulan per bulan, hanya satpam × klien manufaktur.

Per lini penempatan (jumlah atas jenis klien):
- unit ditagih = jumlah volume setelah skenario (butir 4);
- unit tanpa tagihan = jumlah butir 5;
- **unit dikerjakan** = unit ditagih + unit tanpa tagihan. Satpam Januari: 152,5806 + 2 = 154,5806.

Pendapatan memakai unit ditagih; jam orang, jam alat, dan seragam memakai unit dikerjakan. Volume **tidak** dibatasi jumlah tenaga tetap atau jam kapasitas, dan jumlah tenaga tetap tidak mengikuti posisi kontrak: posisi promotor yang turun di Februari tidak mengurangi gaji, hanya menaikkan beban tenaga menganggur (K-33).
Input: L3.OPS52.POS_KONTRAK, L3.OPS52.POSISI_KOSONG_HARI (hasilnya mengisi L2.E8.PERMINTAAN; jangan mengisi L2.E8.PERMINTAAN), L2.E8.TOLAK_UNIT (kosong), L2.E8.VOL_TAK_TAGIH.

**K-13 Tarif kontrak dan pendapatan kotor.** Pendapatan diakui pada bulan orang ditempatkan. Per lini penempatan × jenis klien:
- Indeks tarif jenis klien = hasil kali (1 + kenaikan tarif menurut klausul eskalasi) dari Januari 2027 sampai dan **termasuk** bulan itu. Eskalasi 6% berlaku Januari untuk klien manufaktur dan klien jasa keuangan, Februari untuk klien perkantoran, Maret untuk klien ritel; sesudah berlaku ia tetap dipakai bulan-bulan berikutnya. Indeks: manufaktur dan jasa keuangan 1,06 di ketiga bulan; perkantoran 1; 1,06; 1,06; ritel 1; 1; 1,06.
- Tarif per orang-bulan = biaya per orang per bulan menurut kontrak × (1 + markup biaya layanan) × indeks tarif jenis klien. Contoh satpam × klien manufaktur: 7.100.000 × 1,14 × 1,06 = 8.579.640.
- Tarif setelah skenario = tarif per orang-bulan × (1 + skenario harga).
- Pendapatan kotor = volume setelah skenario (K-12 butir 4) × tarif setelah skenario.

"Biaya per orang per bulan" di sini adalah angka penawaran di kontrak, **bukan** biaya sebenarnya; ia tidak dibandingkan dengan gaji dan tidak masuk beban pokok. Tarif tidak diindeks inflasi dan tidak diindeks upah. Potongan karena posisi kosong sudah terjadi lewat orang-bulan (K-12), bukan lewat tarif.
Input: L3.OPS52.BIAYA_ORANG, L3.OPS52.MARKUP_FEE, L3.OPS52.ESKALASI_TARIF (hasilnya mengisi L2.E8.HARGA; jangan mengisi L2.E8.HARGA).

**K-14 Potongan SLA dan diskon kontrak.** Per lini penempatan × jenis klien:
- Diskon kontrak = pendapatan kotor × persen diskon kontrak. Kosong di masukan ini, jadi nol.
- Potongan SLA = (pendapatan kotor − diskon kontrak) × persen potongan SLA. Di masukan berisi: satpam × klien jasa keuangan (2%, 2%, 1%), petugas kebersihan × klien perkantoran (1,5%, 2,5%, 1,5%), tenaga administrasi × klien jasa keuangan (1% tiap bulan), dan promotor penjualan × klien ritel (hanya Februari, 3%).

Keduanya mengurangi pendapatan.
Input: L3.OPS52.POTONGAN_SLA_PCT (mengisi L2.E8.POTONGAN_SLA_PCT; jangan mengisi L2.E8.POTONGAN_SLA_PCT), L2.E8.DISKON_PCT (kosong).

**K-15 Penagihan ulang biaya perjalanan.** Bila diisi, pendapatan ini = biaya perjalanan dinas lini × porsi yang ditagih ulang × (unit ditagih ÷ unit dikerjakan lini, K-12), jadi perjalanan untuk orang-bulan tanpa tagihan tidak ditagih ulang. Biaya perjalanan kosong di masukan ini (K-26), jadi nol.
Input: L2.E8.TAGIH_DINAS_PCT (kosong).

**K-16 Pendapatan neto dan pendapatan bersih di laporan.** Pendapatan neto per lini penempatan × jenis klien = pendapatan kotor − diskon kontrak − potongan SLA. Pendapatan neto per jenis klien (jumlah atas lini) adalah dasar komisi lapis umum (K-41), dasar aset kontrak, dan dasar pengakuan dari uang muka (K-19). Pendapatan bersih di laporan = jumlah pendapatan neto semua lini dan jenis klien (4.074.797.497,07 di Januari) + penagihan ulang biaya perjalanan (nol). **Lembur tertagih tidak menghasilkan pendapatan** di model ini: jam lembur tertagih hanya memo.
Input: L3.OPS52.JAM_LEMBUR_TERTAGIH (memo saja).

**K-17 Blok dan isian yang tidak dipakai.** Semuanya netral bila kosong: porsi penjualan ke engine lain, harga bahan dalam valuta asing.
Input (semuanya kosong): L2.E8.PORSI_INTERNAL, L2.E8.HARGA_USD.

**K-18 Beban penjualan khusus engine.** Nominal rupiah per jenis klien per bulan (di masukan: biaya tender klien jasa keuangan 6 juta di Februari), diisi langsung dan tidak diindeks. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L2.E8.BEBAN_JUAL_LAIN.

**K-19 Aset kontrak, uang muka kontrak, dan dasar tagihan.** Per jenis klien, berurutan:
1. **Aset kontrak (pekerjaan selesai belum ditagih)**, saldo akhir bulan = pendapatan neto jenis klien itu bulan itu (K-16) × hari pekerjaan selesai belum ditagih (5, 3, 5, 3 hari) ÷ hari kalender. Saldo dihitung ulang tiap bulan.
2. **Uang muka kontrak diterima** diisi per bulan (di masukan: klien ritel 120 juta di Maret). Nominal itu di luar PPN, diterima tunai pada bulan diisi, dan menambah liabilitas kontrak sebesar nominalnya. PPN keluarannya terutang pada bulan **diterima** (K-80).
3. **Pendapatan diakui dari uang muka** bulan itu = yang **lebih kecil** antara (saldo liabilitas kontrak akhir bulan lalu + uang muka kontrak diterima bulan itu) dan pendapatan neto jenis klien itu bulan itu. Di Maret klien ritel: min(0 + 120 juta; 851.033.993,55) = 120 juta, jadi uang muka itu habis diakui pada bulan diterimanya.
4. **Liabilitas kontrak (pendapatan diterima di muka)**, saldo akhir = saldo akhir bulan lalu + uang muka kontrak diterima − pendapatan diakui dari uang muka. Di masukan ini nol di akhir setiap bulan, termasuk Maret.
5. **Dasar tagihan** bulan itu = pendapatan neto jenis klien − (aset kontrak akhir bulan itu − aset kontrak akhir bulan lalu) − pendapatan diakui dari uang muka. Bila aset kontrak turun, dasar tagihan lebih besar. Angka ini tidak dibatasi nol (di masukan ini selalu positif).

Pengakuan dari uang muka **bukan tambahan pendapatan**; ia hanya memindahkan bagian pendapatan yang sudah dibayar keluar dari dasar tagihan. Dasar tagihan, bukan pendapatan neto, yang menjadi dasar piutang usaha (K-90). Dasar PPN keluaran = dasar tagihan + uang muka kontrak diterima bulan itu (K-80). Akibatnya uang muka kena PPN sekali, yaitu saat diterima; pendapatan yang kemudian diakui darinya tidak kena PPN lagi dan tidak menimbulkan piutang. **Saldo pembuka uang muka kontrak dianggap sudah dipungut PPN-nya sebelum horizon**, jadi tidak ada PPN atasnya, baik di Januari maupun saat diakui (di masukan ini saldo pembuka itu nol).
Contoh klien ritel Maret: 851.033.993,55 − (137.263.547,35 − 118.840.401,28) − 120.000.000 = 712.610.847,48.
Aset kontrak semua jenis klien masuk "aset operasi lain engine" (K-95); liabilitas kontrak semua jenis klien masuk "liabilitas operasi lain engine" (K-96).
Input: L2.E8.HARI_BELUM_TAGIH, L2.E8.UM_KONTRAK_TERIMA.
Saldo awal: L2.E8.ASET_BELUM_TAGIH dan L2.E8.PDPT_MUKA (nol) per jenis klien.

---

## C. Jam kerja dan biaya langsung penempatan

Semua biaya di bagian ini seluruhnya menjadi beban pokok bulan itu (K-37).

**K-20 Jam per orang-bulan.** Per lini penempatan:
- Jam kerja per orang-bulan = jam kerja per shift × shift per orang per bulan. Contoh Januari: satpam 8 × 26 = 208; pengemudi 9 × 25 = 225; tenaga administrasi 8 × 22 = 176.
- Jam tenaga tetap per orang-bulan = jam kerja per orang-bulan × (1 − porsi jam diisi tenaga pengganti).
- Jam tenaga pengganti per orang-bulan = jam kerja per orang-bulan × porsi jam diisi tenaga pengganti.

Jumlah keduanya selalu sama dengan jam kerja per orang-bulan. Porsi pengganti sudah **termasuk** di dalam jam itu, bukan tambahan. Porsi pekerjaan ulang, porsi mutu, dan porsi tunggu kosong di masukan ini (nol); bila diisi, ketiganya dijumlah dan menambah jam kedua peran.
Input: L3.OPS52.JAM_PER_SHIFT, L3.OPS52.SHIFT_PER_BULAN, L3.OPS52.PORSI_PENGGANTI (hasilnya mengisi L2.E8.JAM_UNIT; jangan mengisi L2.E8.JAM_UNIT), L2.E8.ULANG_PCT, L2.E8.QC_PCT, L2.E8.TUNGGU_PCT (ketiganya kosong).

**K-21 Jam dibutuhkan per peran, utilisasi, dan porsi kapasitas terserap.**
1. **Jam dibutuhkan** peran = jumlah atas lini dari unit dikerjakan lini (K-12, termasuk satpam cadangan tanpa tagihan) × jam peran itu per orang-bulan (K-20). Bagian dari unit ditagih adalah jam tertagih; bagian dari unit tanpa tagihan adalah jam pekerjaan tanpa tagihan (tenaga tetap 382,72 jam dan tenaga pengganti 33,28 jam di Januari). Jam pekerjaan ulang, mutu, dan tunggu nol. Permintaan lembur tidak ditambahkan.
2. Utilisasi total peran = jam dibutuhkan peran ÷ jam tersedia **reguler** peran (K-10, tanpa jam lembur). Tenaga pengganti selalu tepat 1; tenaga tetap 0,9961; 0,9642; 0,9953.
3. **Utilisasi peran penentu** = utilisasi total yang **terbesar** di antara kedua peran; di masukan ini selalu 1 (tenaga pengganti).
4. **Porsi kapasitas orang terserap** = min(1; jumlah jam dibutuhkan kedua peran ÷ jumlah jam **kapasitas** kedua peran (K-10, termasuk jam lembur)). Hasilnya 0,982172; 0,954033; 0,979830.

Jadi ada dua ukuran yang berbeda: utilisasi peran penentu dipakai faktor serap overhead tetap (K-31); porsi kapasitas terserap dipakai pembebanan upah langsung (K-33). Jam menganggur per peran dan utilisasi tertagih hanya memo.

**K-22 Jam orang dan jam alat per lini penempatan (dasar alokasi).** Per lini penempatan:
- Jam orang lini = unit dikerjakan × jam kerja per orang-bulan (kedua peran).
- Jam alat lini = unit dikerjakan × jumlah jam peralatan per orang-bulan ditempatkan **kedua** peralatan. Per orang-bulan: satpam 180 + 4 = 184 jam, pengemudi 20, tenaga produksi dan gudang 8, petugas kebersihan 2; tenaga administrasi dan promotor penjualan nol.

Jumlah jam orang semua lini sama dengan jumlah jam dibutuhkan kedua peran (K-21). Dua lini tanpa jam alat tidak menerima pool berbasis jam alat, termasuk pool penyusutan.
Input: L3.OPS52.JAM_ALAT_PENEMPATAN (mengisi L2.E8.JAM_ALAT_UNIT; jangan mengisi L2.E8.JAM_ALAT_UNIT).

**K-23 Tenaga baru diterima dan pemakaian seragam.** Per lini penempatan:
- Tenaga baru diterima = tenaga keluar atau ditarik + penambahan tenaga untuk kontrak baru (satpam Maret: 5 + 10 = 15).
- Seragam per orang-bulan = tenaga baru diterima × set seragam per orang baru ÷ unit **dikerjakan** lini (K-12). Pembaginya memuat unit tanpa tagihan.
- Pemakaian seragam lini = unit dikerjakan lini × seragam per orang-bulan × (1 + selisih pemakaian 2%). Karena pembagi dan pengalinya sama, hasilnya = tenaga baru diterima × set per orang baru × 1,02; tidak bergantung pada volume. Contoh satpam Januari: 4 × 3 × 1,02 = 12,24 set.
- Pemakaian per bahan = jumlah atas semua lini (47,94; 46,92; 90,78 set).

Tenaga yang sudah bekerja tidak mendapat seragam pengganti.
Input: L3.OPS52.KELUAR_ORANG, L3.OPS52.PENAMBAHAN_ORANG, L3.OPS52.SET_SERAGAM_ORANG (hasilnya mengisi L2.E8.RESEP; jangan mengisi L2.E8.RESEP), L2.E8.SELISIH_PAKAI.

**K-24 Harga, rencana pembelian, dan stok seragam (satuan set).**
- Harga beli setelah skenario = harga beli rupiah × (1 + skenario bahan). Harga tanpa PPN dan **tidak diindeks inflasi** (350.000; 350.000; 365.000).
- Target stok akhir = pemakaian **bulan berikut** (K-03; untuk Maret pemakaian Maret sendiri) × hari stok (60) ÷ hari kalender **bulan itu**. Contoh Januari: 46,92 × 60 ÷ 31 = 90,8129 set.
- Jumlah dibeli = pemakaian + target stok akhir − stok akhir bulan lalu, **minimal nol**.
- Stok akhir = stok akhir bulan lalu + jumlah dibeli − pemakaian.
- Nilai pembelian = jumlah dibeli × harga beli setelah skenario.

Nilai pembelian ini adalah "pembelian bahan" lapis umum: dasar PPN masukan (K-81) dan utang usaha (K-91).
Input: L2.E8.HARGA_LOKAL, L2.E8.DIO_BAHAN.
Saldo awal: stok seragam 120 set (L2.E8.STOK_UNIT di `saldo_awal.csv`).

**K-25 Persediaan seragam: rata-rata tertimbang bulanan, dan biaya seragam per lini.**
- Harga rata-rata = (saldo Rp akhir bulan lalu + nilai pembelian) ÷ (stok akhir bulan lalu + jumlah dibeli).
- Nilai seragam dipakai = pemakaian (K-23) × harga rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − nilai seragam dipakai.

Biaya seragam per lini penempatan = pemakaian seragam lini (K-23, termasuk selisih pemakaian) × harga rata-rata. Seragam dibebankan penuh saat dipakai; tidak ditangguhkan selama masa kontrak.
Saldo awal: saldo Rp seragam 41.400.000 (L2.E8.SALDO_BAHAN) dan stok (L2.E8.STOK_UNIT).

**K-26 Biaya perjalanan dinas dan uang muka dinas.** Tidak dipakai di masukan ini; biaya, uang muka dinas, dan saldo awalnya nol. Kendaraan antar-jemput dan patroli dibebankan lewat pool (K-29), bukan di sini.
Input (kosong): L2.E8.DINAS_UNIT, L2.E8.TARIF_DINAS, L2.E8.HARI_UM_DINAS.
Saldo awal: L2.E8.UM_DINAS (nol).

**K-27 Biaya rekrutmen (biaya langsung lain) dan subkontraktor.** Per lini penempatan:
- Biaya rekrutmen per orang diterima = kandidat diproses × biaya per kandidat ÷ tenaga baru diterima (K-23).
- Biaya rekrutmen = tenaga baru diterima × biaya rekrutmen per orang diterima, jadi sama dengan kandidat diproses × biaya per kandidat selama ada tenaga baru diterima. Bila tidak ada tenaga baru diterima, biayanya **nol** walau ada kandidat diproses (tidak terjadi di masukan ini). Contoh satpam Januari: 30 × 150.000 = 4.500.000.

Biaya rekrutmen inilah "biaya langsung lain" engine; ia tidak diindeks inflasi, masuk overhead tunai engine (K-66), dan dibebankan penuh pada bulan terjadinya (tidak ditangguhkan). Biaya subkontraktor kosong (nol).
Input: L3.OPS52.KANDIDAT_DIPROSES, L3.OPS52.BIAYA_PER_KANDIDAT (hasilnya mengisi L2.E8.BIAYA_LAIN; jangan mengisi L2.E8.BIAYA_LAIN), L2.E8.SUBKON_UNIT (kosong).

---

## D. Aset pengembangan yang dikelola engine

**K-28 Biaya pengembangan sistem absensi dan penggajian dikapitalisasi.** Sebagian biaya SDM tidak langsung dan staf penyelia dikapitalisasi sebagai aset pengembangan (PSAK 238).
- Dikapitalisasi bulan itu = (biaya SDM kelompok TIDAK_LANGSUNG + biaya SDM kelompok STAF_PABRIK, K-58) × porsi biaya bersama engine (= 1) × porsi dikapitalisasi (10%, 10%, 0%). Jumlah ini **dikeluarkan** dari pool 1 dan pool 2 (K-29).
- Amortisasi: tiap jumlah yang dikapitalisasi diamortisasi garis lurus sebesar jumlah itu ÷ masa amortisasi (36 bulan), **mulai bulan kapitalisasi itu sendiri**, selama masa amortisasinya. Amortisasi bulan itu = jumlah cicilan semua kapitalisasi sejak Januari 2027 yang masanya masih berjalan (405.494,98; 810.989,96; 810.989,96). Bila masa amortisasi dikosongkan, amortisasi atas kapitalisasi ini nol.
- **Saldo pembuka** aset pengembangan 31 Des 2026 (60 juta) hanya diamortisasi bila isian sisa masa saldo pembuka diisi: cicilan tetap = saldo pembuka ÷ sisa masa (nilai Januari), mulai Januari, berhenti saat saldo pembuka habis, dan ditambahkan ke amortisasi bulan itu. Di masukan ini sisa masa itu **kosong**, jadi saldo pembuka **tidak diamortisasi** dan hanya dibawa terus. Kosong tidak berarti memakai masa amortisasi 36 bulan.
- Saldo akhir = saldo akhir bulan lalu + dikapitalisasi − amortisasi.

Penyajian:
- Neraca: saldo aset pengembangan = "aset tetap kelolaan engine", bagian dari jumlah aset (K-102), di luar modal kerja.
- Arus kas: jumlah yang dikapitalisasi disajikan sebagai pengeluaran arus kas investasi (K-103). Gajinya sendiri dibayar seperti biaya SDM lain (K-56).
- TB: jumlah yang dikapitalisasi dicatat sebagai pengurang beban di akun KAPITALISASI_BIAYA (O.2), karena akun gaji tetap memuat gaji penuh.
- PPN: kapitalisasi ini kapitalisasi biaya dalam, **tidak** masuk dasar PPN masukan dan tidak menimbulkan utang.
- Laba rugi: amortisasi masuk beban pokok penjualan **langsung** (K-37), tidak dibagi ke lini penempatan, tidak lewat pool, dan tidak terkena faktor serap; ia termasuk penyusutan total (K-101).

Input: L2.E8.PORSI_KAPITAL, L2.E8.MASA_AMORT_PENGEMBANGAN, L2.E8.SISA_MASA_PENGEMBANGAN (kosong).
Saldo awal: L2.E8.SALDO_PENGEMBANGAN.

---

## E. Upah langsung, pool biaya layanan, dan beban pokok

**K-29 Pool biaya layanan.** Sepuluh pool, dengan sifat dan basis alokasi. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti operasi penempatan.

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | Upah tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × (1 − porsi dikapitalisasi, K-28) | SEMI | jam orang lini |
| 2 | Gaji staf penyelia | Biaya SDM kelompok STAF_PABRIK × (1 − porsi dikapitalisasi) | TETAP | jam orang lini |
| 3 | Penyusutan peralatan layanan | **Seluruh** penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64), termasuk kendaraan dan kantor cabang sewa | TETAP | jam alat lini |
| 4 | Pemeliharaan dan kalibrasi peralatan | Bagian dasar: dasar × indeks inflasi | SEMI | jam alat lini |
| 5 | Kendaraan operasional | Bagian dasar: dasar × indeks inflasi | SEMI | jam orang lini |
| 6 | Akreditasi dan lisensi layanan | Dasar × indeks inflasi | TETAP | unit dikerjakan lini |
| 7 | Utilitas operasi | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam alat lini |
| 8 | Asuransi operasi dan tanggung gugat | Dasar × indeks inflasi | TETAP | jam orang lini |
| 9 | Pelatihan dan sertifikasi personel | Dasar × indeks inflasi | TETAP | jam orang lini |
| 10 | Pemeliharaan fasilitas operasi | Dasar × indeks inflasi | TETAP | luas area lini |

Jam orang lini dan jam alat lini ada di K-22; unit dikerjakan lini di K-12; luas area per lini diisi langsung. Pool 1, 2, dan 3 dikalikan porsi biaya bersama engine, yang = 1 karena paket hanya berisi satu engine (kosong berarti nol, bukan 1). Porsi dikapitalisasi hanya mengurangi pool 1 dan 2, tidak pool 3.
Input: L2.E8.POOL_PEML_ALAT_DASAR, L2.E8.POOL_KENDARAAN_DASAR, L2.E8.POOL_LISENSI_DASAR, L2.E8.POOL_UTIL_OPS_DASAR, L2.E8.POOL_ASURANSI_OPS_DASAR, L2.E8.POOL_PELATIHAN_DASAR, L2.E8.POOL_PEML_FASILITAS_DASAR, L2.E8.LUAS_JASA, L2.E8.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 7 punya tarif per jam di atas bagian dasarnya, pada harga Desember 2026:
- pool 4 (pemeliharaan dan kalibrasi peralatan): tarif 500 per **jam alat**; bagian mengikuti kegiatan = tarif × jumlah jam alat semua lini bulan itu (K-22) × indeks inflasi;
- pool 5 (kendaraan operasional): tarif 150 per **jam orang**; bagian mengikuti kegiatan = tarif × jumlah jam orang semua lini bulan itu (K-22) × indeks inflasi. Jam orang di sini jam semua lini dan kedua peran, bukan jam kendaraan;
- pool 7 (utilitas operasi): tarif 300, 300, 320 per **jam alat**; bagian mengikuti kegiatan = tarif × jumlah jam alat semua lini × indeks inflasi × (1 + skenario energi).

Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool tunai (pool 4–10), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke lini penempatan menurut porsi basis pool asalnya (jam alat lini terhadap jumlah jam alat untuk pool 4 dan 7; jam orang lini terhadap jumlah jam orang untuk pool 5), tanpa faktor serap. Ia menambah overhead per lini (K-32 butir 5).

Input: L2.E8.POOL_PEML_ALAT_TARIF, L2.E8.POOL_KENDARAAN_TARIF, L2.E8.POOL_UTIL_OPS_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4, 5, dan 7: bagian dasar saja) × porsi variabel pool itu (pool 1: 20%, pool 4: 40%, pool 5 dan 7: 50%). Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E8.POOL_VAR_PCT.

**K-31 Faktor serap dan beban kapasitas menganggur.**
- Faktor serap = min(1; utilisasi peran penentu (K-21) ÷ utilisasi kapasitas normal (0,90)).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak dibagi ke lini. Bagian variabel selalu terserap penuh.

Di masukan ini utilisasi peran penentu selalu 1, jadi faktor serap **1** dan beban kapasitas menganggur **nol** di ketiga bulan. Kapasitas menganggur di paket ini hanya tampak sebagai beban tenaga menganggur (K-33).
Input: L2.E8.KAP_NORMAL.

**K-32 Urutan dan cara alokasi pool.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4, 5, dan 7 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke lini penempatan menurut porsi basis lini itu terhadap jumlah basis semua lini (jam orang, jam alat, unit dikerjakan, atau luas area; lihat tabel K-29).
5. Tambahkan bagian mengikuti kegiatan per lini (K-29a). Hasilnya **overhead per lini penempatan**.

Tidak ada alokasi bertahap antarpool. Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu masuk beban kapasitas menganggur (tidak terjadi di masukan ini).

**K-33 Upah langsung per lini dan beban tenaga menganggur.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan termasuk lembur, upah harian tenaga pengganti, THR, BPJS; bonus nol) × porsi biaya bersama (= 1) dipecah dua:
- Upah langsung terserap = biaya itu × porsi kapasitas orang terserap (K-21). Dibagi ke lini penempatan menurut porsi jam orang lini (K-22) terhadap jumlah jam orang semua lini.
- **Beban tenaga menganggur** = biaya itu × (1 − porsi kapasitas orang terserap). Dibebankan langsung ke beban pokok penjualan bulan itu, tidak dibagi ke lini.

Upah harian tenaga pengganti ikut dikalikan porsi terserap, walau jamnya sendiri terpakai penuh. Satu tarif rata-rata per jam berlaku untuk semua lini dan kedua peran. Upah langsung tidak terkena faktor serap overhead (K-31).

**K-36 Varians biaya layanan.** Pada bulan BP varians nol.
Input: L2.E8.BIAYA_GL, L2.E8.BIAYA_KARTU (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Beban pokok per lini penempatan = biaya seragam (K-25)
- \+ upah langsung per lini (K-33)
- \+ biaya perjalanan dinas (nol, K-26)
- \+ biaya subkontraktor (nol) dan biaya rekrutmen (K-27)
- \+ overhead per lini (K-32).

Beban pokok penjualan di laporan = jumlah beban pokok semua lini + beban kapasitas menganggur (nol, K-31) + beban tenaga menganggur (K-33) + amortisasi aset pengembangan (K-28) + varians (nol, K-36). Jasa tidak bersediaan: seluruh biaya layanan dibebankan pada bulan terjadinya; yang tersisa di neraca hanya persediaan seragam (K-25) dan aset pengembangan (K-28). Sebagai kontrol: jumlah overhead semua lini + beban kapasitas menganggur = jumlah nilai sepuluh pool + bagian mengikuti kegiatan; jumlah upah langsung semua lini + beban tenaga menganggur = biaya SDM kelompok LANGSUNG.

---

## F. Beban penjualan

**K-40† Pengiriman.** Orang-bulan ditagih (volume setelah skenario, K-12 butir 4) per jenis klien × ongkos kirim per unit. Ongkosnya kosong di masukan ini, jadi pos ini **nol**.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Pendapatan neto jenis klien (K-16, jumlah atas lini; tidak dikurangi bagian yang belum ditagih atau yang dilunasi dari uang muka) × persen komisi jenis klien itu (di masukan hanya `klien ritel`, 1%). Dibayar tunai di bulan yang sama, tanpa PPN masukan, tanpa utang, dan tanpa akrual.
Input: L1.8.KOMISI_PCT.

**K-42† Promosi.** Dasar promosi (8 juta) × indeks inflasi. Masuk dasar PPN masukan (K-81) dan utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Kosong di masukan ini (nol).
Input: L1.8.LISTING (kosong).

**K-44† Isi beban penjualan.** Pengiriman (nol) + komisi (K-41) + promosi (K-42) + listing (nol) + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (di masukan hanya kendaraan pemasaran, Januari dan Februari) + beban kerugian piutang (K-90; boleh negatif) + beban penjualan khusus engine (K-18, jumlah semua jenis klien). Beban penjualan khusus engine masuk dasar PPN masukan dan utang lain-lain.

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

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (tenaga tetap di daftar gaji), TIDAK_LANGSUNG, STAF_PABRIK (staf penyelia operasi), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus; jumlah khusus kosong. LANGSUNG 484, 484, 492 orang; kelompok lain 8, 6, 6, dan 10 orang tetap sepanjang horizon. Jumlah orang LANGSUNG **diisi**, tidak mengikuti posisi kontrak, tenaga keluar, atau penambahan tenaga di lapis khusus. Tenaga pengganti dihitung di K-10, tidak menambah jumlah orang kelompok LANGSUNG, dan biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.

**K-51† Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (LANGSUNG dan TIDAK_LANGSUNG 5%, kelompok lain kosong) dan tidak terkait dengan jam lembur dibayar di K-10. Contoh LANGSUNG Januari: 484 × 4.700.000 × 1,06 × 1,05 = 2.531.852.400.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian tenaga pengganti.** Hanya untuk kelompok LANGSUNG, **di atas** gaji bulanannya. Upah harian = jumlah jam pekerja harian (K-10; hanya tenaga pengganti, sama dengan jam dibutuhkannya, **termasuk** jam untuk orang-bulan tanpa tagihan) × tarif jam harian (30.000) × indeks upah × (1 + skenario upah). Engine ini tidak punya upah borongan dan tidak punya biaya shift (K-11a), jadi angka ini sudah angka akhir yang masuk ke biaya SDM. Contoh Januari: 8.537,7464516 jam × 30.000 × 1,06 = 271.500.337,16.
Input: L1.9.TARIF_JAM_HARIAN; jamnya dari K-10.

**K-53† THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok (dasar upah tanpa lembur). Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54† Bonus.** Sama dengan THR, memakai faktor bonus (**nol untuk LANGSUNG**, 0,5 untuk TIDAK_LANGSUNG, 1 untuk kelompok lain) dan bulan bonus (di masukan: 2). Jadi seluruh utang bonus (saldo pembuka + akrual Januari + akrual Februari) dibayar di Februari, dan di akhir Maret saldonya hanya akrual Maret.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (JHT, JKK, JKM). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur dan upah harian. Di masukan ini batas Kesehatan (12 juta) mengikat untuk kelompok UMUM, dan batas JP (10 juta) mengikat untuk STAF_PABRIK dan UMUM. Iuran bagian karyawan, potongan PPh 21, dan iuran atas pekerja harian tidak dimodelkan.
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian bulan itu, hanya LANGSUNG) × hari gaji belum dibayar (5) ÷ hari kalender, untuk **kelima** kelompok termasuk LANGSUNG. Ini **satu-satunya** utang gaji di model; engine tidak mencatat utang gaji tenaga langsung tersendiri. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor (10) ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57† Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan (22 juta) diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum dan bersifat nonkas. Pembayaran pesangon (35 juta di Februari) mengurangi liabilitas dan kas, tanpa beban. Pengukuran kembali (positif = liabilitas naik; 12 juta di Maret) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah langsung per lini penempatan dan beban tenaga menganggur (K-33), keduanya beban pokok penjualan bulan itu;
- TIDAK_LANGSUNG ke pool 1 (K-29), kecuali bagian yang dikapitalisasi sebagai aset pengembangan (K-28);
- STAF_PABRIK ke pool 2 (K-29), kecuali bagian yang dikapitalisasi (K-28);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60† Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil apa adanya dari register aset (saldo per 31 Des 2026), sama dengan saldo pembuka neraca untuk aset itu; akumulasi tidak dihitung ulang dari tanggal perolehan.
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo aset dalam penyelesaian (AdP) aset itu, termasuk belanja bulan itu, dipindah ke harga perolehan. Di masukan ini kendaraan patroli baru dibelanjakan Januari (280 juta) dan Februari (140 juta) dan siap pakai Februari: AdP 280 juta di akhir Januari dan nol sesudahnya.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis, dihitung dari bulan perolehan. Aset dalam penyelesaian tidak disusutkan. Nilai sisa yang kosong berarti nol. Penyusutan per tujuan:
- PABRIK (peralatan pos dan komunikasi, kendaraan antar-jemput, kendaraan patroli baru mulai Februari) ke pool penyusutan peralatan layanan (pool 3, K-29), lalu ke beban pokok lewat overhead per lini; tidak ada bagian yang masuk persediaan;
- JUAL (kendaraan pemasaran) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Aset pengembangan kelolaan engine tidak dicatat di register ini (K-28). Jumlah unit peralatan di K-11 diisi tersendiri dan tidak dihitung dari register ini.
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan pemasaran dilepas Maret dengan hasil 150 juta; nilai bukunya akhir Februari 140 juta, jadi **laba** 10 juta.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini kantor cabang dan mes (tujuan **PABRIK**) mulai Februari, 30 juta per bulan untuk 36 bulan, diskonto 12% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai untuk seluruh 36 bulan.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka (pembayaran pertama tidak didiskonto). Aset hak guna awal sama besar (di masukan ini 912.257.402,63).
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa. Karena bertujuan PABRIK, penyusutannya masuk pool 3 (K-29).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak, dan berhenti saat saldo pembuka habis. Di masukan ini saldo pembuka 9 juta ÷ sisa masa 3 bulan = 3 juta per bulan (habis di Maret), dan pembayaran Januari 36 juta bermasa 12 bulan menambah 3 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, 14 pos K-45 + overhead tunai engine) bulan itu × hari akrual (5) ÷ hari kalender. **Overhead tunai engine** = pool layanan tunai (pool 4–10, bagian dasar dan bagian bertarif, K-29a) + biaya rekrutmen semua lini (K-27) + biaya perjalanan dinas dan subkontraktor (nol). Akrual tanpa PPN.
Tidak masuk dasar akrual: pembelian seragam, komisi, promosi, beban penjualan khusus engine, biaya bersama, semua biaya SDM, dan kapitalisasi aset pengembangan. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68† Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas, nol). Bila kas itu di bawah kas minimum (1 miliar), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon 3,5 miliar − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Kas akhir = kas sebelum revolver + penarikan − pelunasan. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu; saldo pembuka 400 juta). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Pada masukan ini revolver dilunasi sebagian di Januari, ditarik di Februari, dan ditarik besar di Maret (THR dan dividen; kas sebelum revolver negatif), sehingga kas akhir **tepat 1 miliar di ketiga bulan**.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan penagihan, dan untuk uang muka kontrak pada bulan **diterima**. Dasar = (**dasar tagihan** per jenis klien (K-19 butir 5, bukan pendapatan neto) + **uang muka kontrak diterima** bulan itu (K-19 butir 2)) × porsi kena PPN jenis klien itu (1 untuk keempatnya). PPN keluaran = dasar × tarif PPN (11%), atas **seluruh** tagihan, bukan hanya atas markup atau imbalan jasa. Pendapatan yang diakui dari uang muka tidak dikenai PPN lagi, karena sudah keluar dari dasar tagihan. **Saldo pembuka uang muka kontrak dianggap sudah dipungut PPN-nya sebelum horizon.** Contoh klien ritel Maret: (712.610.847,48 + 120.000.000) × 11%. PPN atas uang muka diterima tunai pada bulan yang sama (tidak masuk piutang) dan disetor bulan berikutnya (K-82). Penagihan ulang biaya perjalanan (K-15), bila ada, seluruhnya ditambahkan ke dasar tanpa porsi; di masukan ini nol.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan dan dasar pembelian non-bahan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. PPN masukan = (pembelian bahan + dasar pembelian non-bahan + belanja modal register aset, K-61) × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (90%). Satu porsi berlaku untuk semua jenis pembelian.
- Pembelian bahan = nilai pembelian seragam (K-24), yaitu nilai yang **dibeli**, bukan yang dipakai.
- Dasar pembelian non-bahan = 14 pos beban umum tunai (K-45) + overhead tunai engine (K-66: pool 4–10 dan biaya rekrutmen) + pengiriman (nol) + promosi (K-42) + listing (nol) + beban penjualan khusus engine (K-18).

Kapitalisasi aset pengembangan (K-28) **tidak** masuk dasar. Tidak masuk juga: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi biaya bersama, penyusutan dan amortisasi, dan pajak. PPN yang tidak dapat dikreditkan (10%) tidak ditambahkan ke beban mana pun.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif; saldo pembuka 330 juta disetor Januari); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldonya positif di ketiga bulan.

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (4 juta per bulan) − rugi fiskal awal tahun (50 juta, angka tetap untuk setahun, dikurangkan sekali dari angka kumulatif). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh (22%). Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Koreksi fiskal positif menambah penghasilan kena pajak.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (40 juta per bulan) dan pelunasan PPh 29 (20 juta di Maret) dibayar tunai sesuai input bulanan. Utang PPh akhir = awal (25 juta) + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldonya positif di Januari dan **negatif** di Februari dan Maret; saldo negatif itu mengurangi liabilitas modal kerja. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer (pembuka 10 juta; lalu 8, 5, dan −2 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu (2, 3, dan 7 juta); nonkas. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi. Saldo negatif di Maret tidak dipindah ke liabilitas.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di OPS-52 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per jenis klien = **dasar tagihan** jenis klien bulan itu (K-19 butir 5, bukan pendapatan neto; uang muka kontrak diterima **tidak** termasuk karena diterima tunai) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. DSO klien manufaktur 45, perkantoran 30, ritel 60, dan jasa keuangan 30 hari; faktor hari boleh di atas 1 (mis. 60 ÷ 31), dan saldo tetap dihitung dari tagihan bulan itu saja. Piutang termasuk PPN dan tidak dikurangi komisi atau beban penjualan; aset kontrak (K-19) tidak dikurangkan lagi. Cadangan kerugian per jenis klien = saldo piutang × persen cadangan. Beban kerugian piutang bulan itu = jumlah cadangan akhir − jumlah cadangan bulan lalu (negatif = pemulihan, terjadi di Maret); disajikan di beban penjualan (K-44) dan nonkas. Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per jenis klien.

**K-91† Utang usaha bahan.** Saldo = nilai pembelian seragam bulan itu (K-24, K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan (30) ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain (20) ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal dan kapitalisasi aset pengembangan tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka lapis umum.** Uang muka pemasok diisi sebagai saldo akhir bulan (15, 15, 10 juta; pembuka 12 juta); perubahannya adalah arus kas operasi. Uang muka pelanggan lapis umum kosong (nol); uang muka kontrak dicatat di engine (K-19).
Input: L1.14.UM_PELANGGAN (kosong), L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo Rp seragam dan perlengkapan (K-25). Tidak ada barang dalam proses, barang jadi, atau penyisihan penurunan nilai.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak semua jenis klien, K-19; uang muka dinas nol, K-26) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap bertanda di liabilitas modal kerja (K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha bahan (K-91) + utang lain-lain (K-92) + uang muka pelanggan lapis umum (nol) + akrual + utang THR + utang gaji (K-56) + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (**hanya** liabilitas kontrak semua jenis klien, K-19; nol di akhir tiap bulan pada masukan ini).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain (3 juta di Februari) − beban provisi (K-67); engine tidak menyumbang pos ini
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
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, aset kontrak, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96, termasuk liabilitas kontrak)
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

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang tidak punya isian bernilai nol, bukan kosong.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS52.FILL_RATE | Tingkat terisi per lini × klien (K-12 butir 1), pecahan; pembagi posisi kontrak × hari **kalender**; tanpa isian posisi kosong nilainya 1; **tidak** memperhitungkan tenaga cadangan. |
| L3.OPS52.ORANG_BULAN | Orang-bulan ditempatkan per lini × klien (K-12 butir 2), sesudah posisi kosong; **tidak** termasuk orang-bulan tanpa tagihan. |
| L3.OPS52.IDX_TARIF | Indeks tarif kumulatif per klien (K-13), termasuk eskalasi bulan itu; **bukan** indeks upah atau inflasi. |
| L3.OPS52.HARGA_KONTRAK | Tarif per orang-bulan per lini × klien (K-13) = biaya kontrak × (1 + markup) × indeks tarif; tanpa PPN; **sebelum** potongan SLA. |
| L3.OPS52.JAM_TETAP_UNIT | Jam tenaga tetap per orang-bulan per lini (K-20), sesudah dikurangi porsi pengganti; **tidak** termasuk lembur. |
| L3.OPS52.JAM_GANTI_UNIT | Jam tenaga pengganti per orang-bulan per lini (K-20) = jam per orang-bulan × porsi pengganti. |
| L3.OPS52.HC_PENGGANTI | Orang tenaga pengganti (K-10) = jam dibutuhkannya ÷ (8 jam × hari hadir); satu angka semua lini, pecahan; **termasuk** kebutuhan untuk satpam cadangan tanpa tagihan. |
| L3.OPS52.DITERIMA_ORANG | Tenaga baru diterima per lini (K-23) = keluar + penambahan; **bukan** kandidat diproses dan tidak mengubah jumlah orang yang digaji. |
| L3.OPS52.BIAYA_REKRUT | Biaya rekrutmen per lini (K-27), rupiah, tanpa indeks inflasi; **tidak** termasuk seragam dan pelatihan. |
| L3.OPS52.SERAGAM_UNIT | Set seragam per orang-bulan **dikerjakan** per lini (K-23), **sebelum** selisih pemakaian 2%. |
| L3.OPS52.SELISIH_HARI_KAS | Selisih hari per klien = hari piutang klien itu (K-90) − hari gaji belum dibayar lapis umum (K-56, 5 hari); dalam hari; **tidak** termasuk hari pekerjaan belum ditagih; tidak memengaruhi laporan. |
| L3.OPS52.UTANG_GAJI_BPJS | **Saldo** utang gaji + utang BPJS kelompok LANGSUNG saja (K-56), termasuk upah harian tenaga pengganti; **tidak** termasuk utang THR, bonus, dan kelompok lain. |
| L2.E8.VOL_KERJA_P | Orang-bulan dikerjakan per lini (K-12) = ditagih + tanpa tagihan. |
| L2.E8.PDPT_KOTOR | Pendapatan kotor per lini × klien (K-13), **sebelum** potongan SLA; **tidak** termasuk orang-bulan tanpa tagihan dan lembur tertagih. |
| L2.E8.POTONGAN_SLA | Potongan SLA per lini × klien (K-14), rupiah; angka positif (pengurang pendapatan). |
| L2.E8.PDPT_NETO | Pendapatan neto per lini × klien (K-16) = kotor − diskon (nol) − potongan SLA; **tidak** dikurangi komisi, uang muka, dan bagian yang belum ditagih. |
| L2.E8.ASET_BELUM_TAGIH | **Saldo** aset kontrak per klien (K-19 butir 1), tanpa PPN; bukan kenaikannya. |
| L2.E8.DIAKUI_DARI_MUKA | Bagian pendapatan bulan itu yang dilunasi dari uang muka, per klien (K-19 butir 3); hanya klien ritel Maret yang berisi; **bukan** tambahan pendapatan. |
| L2.E8.TAGIHAN | Dasar tagihan per klien (K-19 butir 5), **tanpa** PPN; **tidak** termasuk uang muka diterima, jadi pada bulan uang muka diterima ia lebih kecil daripada dasar PPN keluaran (K-80). |
| L2.E8.JAM_TERSEDIA | Jam tersedia **reguler** per peran (K-10); untuk tenaga pengganti dari orang yang dihitung; **tidak** termasuk jam lembur. |
| L2.E8.JAM_DIBUTUHKAN | Jam dibutuhkan per peran (K-21 butir 1), **termasuk** jam tanpa tagihan; **tidak** termasuk jam menganggur dan lembur. |
| L2.E8.UTIL_TOTAL | Utilisasi total per peran (K-21 butir 2), penyebut jam reguler **tanpa** lembur; tidak dibatasi 1. |
| L2.E8.TERSERAP_PCT | Porsi kapasitas orang terserap (K-21 butir 4), kedua peran digabung, penyebut **dengan** lembur, paling besar 1; dipakai upah, **bukan** faktor serap overhead. |
| L2.E8.JAM_ORANG_P | Jam orang per lini (K-22), kedua peran, **termasuk** pekerjaan tanpa tagihan. |
| L2.E8.JAM_ALAT_P | Jam alat per lini (K-22), kedua peralatan dijumlah, termasuk pekerjaan tanpa tagihan; **bukan** jam alat tersedia. |
| L2.E8.PAKAI | Pemakaian seragam per lini × bahan (K-23) dalam set, **termasuk** selisih pemakaian; **bukan** rupiah. |
| L2.E8.BELI_RP | Nilai pembelian seragam (K-24), tanpa PPN; **bukan** nilai dipakai. |
| L2.E8.HARGA_RATA | Harga rata-rata tertimbang seragam (K-25); **bukan** harga beli bulan itu. |
| L2.E8.SALDO_BAHAN | **Saldo** Rp persediaan seragam (K-25). |
| L2.E8.BIAYA_BAHAN | Biaya seragam per lini (K-25) = pemakaian lini × harga rata-rata; **tidak** termasuk biaya rekrutmen. |
| L2.E8.KAPITAL_PENGEMBANGAN | Biaya SDM TIDAK_LANGSUNG dan STAF_PABRIK yang dikapitalisasi **bulan itu** (K-28); bukan saldo; nol di Maret. |
| L2.E8.AMORT_PENGEMBANGAN | Amortisasi bulan itu (K-28) atas kapitalisasi sejak Januari 2027, termasuk kapitalisasi bulan itu; **tidak** ada amortisasi atas saldo pembuka karena sisa masanya kosong. |
| L2.E8.SALDO_PENGEMBANGAN | **Saldo** aset pengembangan (K-28), termasuk saldo pembuka 60 juta yang tidak berkurang. |
| L2.E8.UPAH_VARIABEL | Upah harian tenaga pengganti (K-52); **tidak** termasuk gaji bulanan, lembur, THR, bonus, dan BPJS; engine tanpa biaya shift. |
| L2.E8.OVH_GERAK | Overhead mengikuti kegiatan per lini (K-29a), jumlah bagian bertarif pool 4, 5, dan 7; **tidak** termasuk bagian dasar pool. |
| L2.E8.FAKTOR_SERAP | Faktor serap (K-31) = utilisasi peran penentu ÷ 0,90, paling besar 1; di masukan ini 1. |
| L2.E8.OVH_PRODUK | Overhead per lini (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk upah langsung, biaya rekrutmen, dan amortisasi pengembangan. |
| L2.E8.UPAH_PRODUK | Upah langsung per lini (K-33) = biaya SDM LANGSUNG (gaji, lembur, upah harian, THR, BPJS) × porsi terserap × porsi jam orang lini; **tidak** termasuk beban tenaga menganggur. |
| L2.E8.BENCH | Beban tenaga menganggur (K-33) = biaya SDM LANGSUNG × (1 − porsi terserap); satu angka untuk kedua peran. |
| L2.E8.HPP | Beban pokok per lini (K-37) = seragam + upah langsung + rekrutmen + overhead; **tidak** termasuk beban kapasitas menganggur, beban tenaga menganggur, dan amortisasi pengembangan. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM dan penyusutan dicatat di akun SDM dan penyusutan, bukan di akun beban pokok, dan beban tenaga menganggur dicatat lagi di akunnya sendiri walau isinya sudah ada di akun sifat. Nilai seragam yang dipakai dicatat di K8_HPP. Biaya yang dikapitalisasi tetap ada penuh di akun SDM dan dikurangkan lewat KAPITALISASI_BIAYA. Karena beban tenaga menganggur tercatat dua kali, jumlah akun laba rugi TB tidak sama dengan laba rugi laporan (K-100): laba laporan lebih besar tepat sebesar saldo K8_BENCH (ditambah IDLE, yang nol di masukan ini). Paket ini satu engine; tidak ada eliminasi.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| K8_PDPT_JASA | pendapatan **kotor** semua lini dan klien (K-13), sebelum potongan SLA; kredit |
| POTONGAN | diskon kontrak (K-14); nol di masukan ini |
| K8_POT_SLA | potongan SLA (K-14); debit |
| K8_PDPT_ULANG, K8_DINAS, K8_SUBKON | nol di masukan ini (K-15, K-26, K-27) |
| K8_HPP | nilai seragam dipakai semua lini (K-25: pemakaian × harga rata-rata, termasuk selisih pemakaian); debit; **bukan** seluruh beban pokok dan **bukan** nilai pembelian |
| KAPITALISASI_BIAYA | − biaya SDM yang dikapitalisasi (K-28), TIDAK_LANGSUNG dan STAF_PABRIK dijumlah; kredit; tanpa arus di Maret |
| K8_LAIN | biaya rekrutmen semua lini (K-27); debit |
| JUAL_KHUSUS | beban penjualan khusus engine (K-18), tanpa komisi |
| K8_OVH_PEML_ALAT, K8_OVH_KENDARAAN, K8_OVH_UTIL_OPS | pool 4, 5, 7: bagian dasar + bagian mengikuti kegiatan (K-29, K-29a) |
| K8_OVH_LISENSI, K8_OVH_ASURANSI_OPS, K8_OVH_PELATIHAN, K8_OVH_PEML_FASILITAS | pool 6, 8, 9, 10 (K-29) |
| IDLE | beban kapasitas menganggur (K-31); nol di masukan ini |
| K8_BENCH | beban tenaga menganggur (K-33) |
| K18_BEBAN_AMORT_PENGEMBANGAN | amortisasi aset pengembangan (K-28) |
| VARIANS | nol |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | beban **kelima** kelompok (K-51, K-53 sampai K-55), bukan pembayarannya dan tanpa dikurangi kapitalisasi; GAJI_POKOK memuat gaji bulanan termasuk tunjangan dan lembur; BONUS tidak memuat LANGSUNG (faktornya nol) |
| UPAH_HARIAN | upah harian tenaga pengganti (K-52) |
| IMBALAN | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90); arus Maret kredit |
| KIRIM, LISTING | nol (K-40, K-43) |
| KOMISI, PROMOSI | K-41, K-42 |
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
| ELIMINASI, MAP | tidak muncul di TB paket ini. Beban pokok laporan tersebar di akun K8_HPP (seragam saja), K8_LAIN, K8_OVH_*, SDM, KAPITALISASI_BIAYA, penyusutan, dan amortisasi pengembangan |
| PPN_MASUK | akun aset tanpa saldo sendiri: jumlah PPN masukan sejak Januari (K-81); debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| PPH25 | akun aset tanpa saldo sendiri: jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29); debit |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| K8_ASET_KONTRAK, K8_LIAB_MUKA | saldo aset kontrak semua klien (K-19); liabilitas kontrak nol di akhir tiap bulan |
| K8_PERS_HABIS, K8_UM_DINAS | saldo seragam (K-25); uang muka dinas nol |
| UTANG_GAJI | − utang gaji kelima kelompok, termasuk LANGSUNG dan upah harian (K-56); satu-satunya akun utang gaji |
| K18_ASET_PENGEMBANGAN | saldo aset pengembangan (K-28) |
| SALDO_LABA | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit): KAS, PIUTANG (bruto), CKPN (kredit), UM_BELI, PREPAID, ASET_TETAP, AKUM (kredit), ADP, ROU, ASET_PAJAK_TANGGUHAN (bertanda; kredit di Maret), UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI (bertanda; debit di Maret) |
| UM_JUAL, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, UTANG_PPH_FINAL | nol |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** jam alat tersedia, utilisasi alat, dan cek kapasitas alat; jam menganggur per peran, utilisasi tertagih per peran, nama peran penentu, cek kapasitas jam orang, kebutuhan orang per peran, cek pembagian orang per peran; tarif bersih, biaya, upah, dan margin per orang-bulan ditagih, markup atas biaya tenaga, rasio biaya karyawan; bagian variabel beban pokok; cek mutasi persediaan dan cek alokasi; amortisasi dan sisa saldo pembuka aset pengembangan (keduanya tercantum di `POS-SALDO.csv` sebagai memo tanpa saldo pembuka; amortisasinya nol, sisanya tetap 60 juta).

**Memo lapis khusus:** tingkat pergantian tenaga; biaya rekrutmen per orang diterima; jam lembur tertagih dan tidak tertagih serta ceknya; rasio jam tertagih; potongan SLA per orang-bulan; tarif efektif, upah, biaya, margin, dan markup aktual per orang-bulan; akrual THR per orang; penjumlah ulang pendapatan, beban gaji dan BPJS, beban THR, beban seragam, piutang, dan liabilitas imbalan kerja jangka pendek. Pembanding markup kontrak terhadap markup aktual memakai dua dasar yang berbeda, jadi wajar tidak nol.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: jam tertagih dan jam dibayar, pendapatan, pemakaian bahan, biaya SDM langsung menurut buku besar, upah per lini menurut kartu biaya, orang-bulan digaji per klien, dan utang THR menurut daftar akrual.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E8.JAM_TERTAGIH_AKTUAL, L2.E8.JAM_DIBAYAR_AKTUAL, L2.E8.PDPT_GL, L2.E8.PAKAI_GL, L2.E8.BIAYA_SDM_GL, L2.E8.UPAH_KARTU, L3.OPS52.ORANG_BULAN_GAJI_AKTUAL, L3.OPS52.UTANG_THR_AKTUAL, dan pembanding biaya layanan di K-36. L3.OPS52.UTANG_THR_AKTUAL juga tercantum di `POS-SALDO.csv`, tetapi tidak punya saldo pembuka dan tidak dipakai; utang THR neraca berasal dari K-53.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E8` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus. Anggota engine tidak punya atribut.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| lini penempatan `p` | E8 | `satpam`, `petugas kebersihan`, `pengemudi`, `tenaga administrasi`, `tenaga produksi dan gudang`, `promotor penjualan` | K-12 sampai K-37 |
| jenis klien `c` | E8 | `klien manufaktur`, `klien perkantoran`, `klien ritel`, `klien jasa keuangan` | dipakai bersama lapis umum; K-12 sampai K-19, K-41, K-80, K-90 |
| peran `r` | E8 | `tenaga penempatan tetap`, `tenaga pengganti dan harian` | K-10, K-20, K-21; nama dirujuk rumus, wajib persis |
| peralatan `s` | E8 | `peralatan pos dan komunikasi`, `kendaraan antar-jemput dan patroli` | K-11, K-22 |
| bahan `m` | E8 | `seragam dan perlengkapan` | K-23 sampai K-25; nama dirujuk rumus, wajib persis |
| pool `g` | E8 | `upah tidak langsung`, `gaji staf penyelia`, `penyusutan peralatan layanan`, `pemeliharaan dan kalibrasi peralatan`, `kendaraan operasional`, `akreditasi dan lisensi layanan`, `utilitas operasi`, `asuransi operasi dan tanggung gugat`, `pelatihan dan sertifikasi personel`, `pemeliharaan fasilitas operasi` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 sampai K-32 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50; dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan`, `SDM dan umum` | K-45 |
| aset `a` | L1 | `peralatan pos dan komunikasi`, `kendaraan antar-jemput`, `kendaraan patroli baru` (ketiganya `PABRIK`; yang terakhir belanja Jan dan Feb, siap Februari), `kendaraan pemasaran` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `kantor cabang dan mes`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Nama `peralatan pos dan komunikasi` dipakai di dua dimensi yang terpisah: peralatan `s` (jam alat) dan aset `a` (penyusutan). Keduanya tidak terhubung.
Input (daftar anggota, bukan angka): L2.E8.JASA, L2.E8.KANAL, L2.E8.PERAN, L2.E8.SUMBER_DAYA, L2.E8.BAHAN, L2.E8.POOL (lewat `anggota.csv` lingkup E8); L3.OPS52.JASA, L3.OPS52.KANAL, L3.OPS52.PERAN, L3.OPS52.PERALATAN, L3.OPS52.BAHAN (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Di `isian.csv`, periode `*` berarti semua bulan; indeks dua dimensi ditulis `p=...|c=...`.
- Kedua puluh empat kombinasi lini × klien punya posisi kontrak, biaya per orang, dan markup. Posisi kosong tidak diisi untuk sepuluh kombinasi (nol): pengemudi × manufaktur dan ritel; tenaga administrasi × manufaktur, perkantoran, dan ritel; tenaga produksi dan gudang × perkantoran dan jasa keuangan; promotor penjualan × manufaktur, perkantoran, dan jasa keuangan.
- Isian teks lain: status `BP`; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa. Tujuan aset, tujuan sewa, dan jenis fasilitas tertulis di `anggota.csv` **dan** `isian.csv` dengan nilai yang sama.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol): jam kerja × hari hadir tenaga pengganti (K-10), posisi kontrak × hari kalender (K-12), unit dikerjakan lini (K-15, K-23), sisa masa saldo pembuka aset pengembangan (K-28), tenaga baru diterima (K-27), jam tersedia reguler per peran dan jumlah jam kapasitas (K-21), stok lalu + jumlah dibeli (K-25), jumlah basis bagian mengikuti kegiatan (K-29a), jumlah basis tiap pool (K-32; bila nol, isi pool masuk beban menganggur), dan pembagi semua memo. Pada masukan ini semuanya tidak nol, kecuali sisa masa saldo pembuka aset pengembangan yang kosong.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan): utilisasi kapasitas normal (K-31), jumlah jam orang semua lini (K-33), hari kalender, umur aset, masa sewa, dan masa amortisasi aset pengembangan yang diisi nol (K-28). Pada masukan ini semuanya tidak nol.
