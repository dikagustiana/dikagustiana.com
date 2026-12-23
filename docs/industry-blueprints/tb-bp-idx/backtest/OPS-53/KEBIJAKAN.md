# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-53 (jasa manajemen fasilitas terpadu: kontrak bulanan per m² dan pekerjaan tambahan per order)

Paket: lapis 1 umum, engine E8 (jasa berbasis orang: peran, jam tertagih, lini jasa, dan biaya layanan per lini), lapis khusus OPS-53 (luas dilayani dan order tambahan, tarif dari biaya dasar + markup, jam orang dari produktivitas m², potongan KPI dari jam pos kosong, material, subkontraktor, dan jam peralatan per satuan lingkup). Satu engine, tanpa eliminasi antar-engine.
Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N adalah kebijakan lapis umum; yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, jadi jangan menyalin hitungan paket lain untuk nomor itu tanpa membaca ulang. Bagian B sampai E khusus engine E8 dan lapis khusus OPS-53. Angka contoh diambil dari masukan atau dihitung darinya; bila berbeda dari `masukan/`, yang berlaku `masukan/`.

Urutan hitung yang aman: K-10 (tenaga), K-12 sampai K-19 (volume, tarif, pendapatan, dasar tagihan), K-20 sampai K-27 (jam, material, dinas, subkontraktor), H (SDM), I dan J (aset, sewa), D dan E (pengembangan, pool, beban pokok), lalu F, G, dan K sampai N.

Istilah tetap di dokumen ini:
- **lingkup** = lingkup layanan = lini jasa di engine; lima **lingkup kontrak** (kebersihan, keamanan, mekanikal elektrikal, taman, pest control) dan satu lingkup **pekerjaan tambahan**;
- **satuan lingkup** = satuan jual: **m² dilayani selama sebulan** untuk lingkup kontrak, **order** untuk pekerjaan tambahan; "unit terjual" lapis umum berarti satuan lingkup ditagih;
- **lokasi** = lokasi pelanggan = kanal di lapis umum;
- **material** = bahan habis pakai di engine (dua macam);
- **jam alat** = jam pemakaian peralatan dan kendaraan lokasi.

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan jual adalah **satuan lingkup**: m² dilayani selama sebulan untuk lingkup kontrak, order untuk pekerjaan tambahan; jumlah orang, m², order, satuan material, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif per satuan lingkup, harga material, biaya dinas, dan biaya subkontraktor adalah harga **tanpa PPN**.

**K-02† Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, utang lain-lain, akrual, utang gaji, utang BPJS, aset kontrak, uang muka dinas). Pos yang dihitung ulang dari hari tidak punya saldo bulan lalu selain yang diisi di `saldo_awal.csv`; bila tidak diisi, saldo pembukanya nol.

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05† Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (5, 4, 5), jadi 26, 24, dan 26 hari. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu). Hari kerja dipakai untuk jam tersedia orang dan alat (K-10, K-11) dan untuk jam orang per m² (K-20); semua saldo berbasis hari (piutang, utang, akrual, stok, aset kontrak) memakai hari **kalender**.
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians biaya layanan dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Di masukan ini indeks inflasi 1,004; 1,010024; 1,01507412 dan indeks upah 1,06 di ketiga bulan. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), pool layanan tunai dasar dan tarif pool (K-29, K-29a), biaya dinas (K-26), dan biaya subkontraktor (K-27).
- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam pekerja harian (K-52).
- Tidak diindeks (nilai nominal bulan itu): tarif per satuan lingkup, potongan per jam pos kosong, harga material, biaya langsung lain, beban penjualan khusus engine, uang muka kontrak diterima, biaya bersama, imbalan kerja, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Semua input skenario kosong di masukan ini (faktor 1). Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume dilayani dan ditagih, tidak termasuk order tanpa tagihan (SKEN_VOL, K-12); tarif per satuan lingkup (SKEN_HARGA, K-13); harga beli material (SKEN_BAHAN, K-24); utilitas operasi, bagian dasar dan bagian bertarif (SKEN_ENERGI, K-29, K-29a); dasar upah bulanan dan upah harian (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga bahan dalam USD dikonversi dengan kurs bulan itu; di OPS-53 tidak ada pembelian valas (K-17). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; di masukan ini seluruhnya kosong, jadi selisih kurs nol.
Input: L1.1.KURS, L2.E8.HARGA_USD, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Tenaga, volume layanan, dan pendapatan

Hitungan volume dan pendapatan per lingkup (`p`) dan lokasi (`c`); hitungan jam per peran (`r`); jam alat per peralatan (`s`); material per bahan (`m`). Orang, m², order, satuan material, dan jam boleh pecahan; tidak ada pembulatan di langkah mana pun.

**K-10 Tenaga langsung per peran dan jam tersedia.** Per peran:
- Orang bulanan peran = jumlah orang kelompok LANGSUNG (K-50; 150 orang) × porsi peran (0,56; 0,19; 0,14; 0,11). Hasilnya 84; 28,5; 21; 16,5 orang dan dipakai apa adanya.
- Pekerja harian peran diisi langsung (orang): 5 di petugas kebersihan, 2 di petugas keamanan, kosong di dua peran lain.
- Hari hadir per orang = hari kerja bulan itu (K-05) − hari tidak hadir per orang peran itu (1,5 hari; teknisi mekanikal elektrikal 1 hari).
- Jam tersedia reguler = (orang bulanan peran + pekerja harian peran) × jam kerja per orang per hari (8; petugas keamanan 12) × hari hadir per orang. Januari petugas kebersihan: 89 × 8 × 24,5 = 17.444 jam.
- Jam kapasitas = jam tersedia reguler + jam lembur peran itu. Jam lembur di sini **hanya menambah kapasitas**; biaya lembur dihitung lewat persen lembur di K-51 dan tidak bergantung pada jam ini.
- Jam pekerja harian = pekerja harian peran × jam kerja per orang per hari × hari hadir per orang. Angka ini dasar upah harian (K-52).

Input: L2.E8.PORSI_PERAN, L2.E8.HC_HARIAN_R, L2.E8.JAM_SHIFT, L2.E8.HARI_ABSEN, L3.OPS53.JAM_LEMBUR_LOKASI (mengisi L2.E8.JAM_LEMBUR; jangan mengisi L2.E8.JAM_LEMBUR), L1.1.HARI_LIBUR.

**K-11 Peralatan.** Per peralatan: jam alat tersedia = jumlah unit × jam operasi per unit per hari × hari kerja bulan itu × (1 − porsi waktu henti). Jam alat tersedia **tidak membatasi volume dan tidak menimbulkan biaya**; ia hanya dipakai utilisasi alat dan cek kapasitas (memo). Jam alat yang dibutuhkan per lingkup dihitung di K-22 dan menjadi dasar alokasi pool.
Input: L2.E8.UNIT_ALAT, L2.E8.JAM_OPERASI_ALAT, L2.E8.HENTI_ALAT_PCT.

**K-11a Shift tambahan.** Engine E8 **tidak punya** blok shift: tidak ada shift cadangan, biaya shift, atau pembulatan ke atas. Jam operasi lokasi 16 atau 24 jam di K-20 hanya memperbesar jam orang per m². Jam dibutuhkan yang melebihi kapasitas tidak dibatasi dan tidak menimbulkan biaya tambahan; ia hanya memunculkan cek kapasitas (memo).

**K-12 Volume layanan.** Per lingkup × lokasi, berurutan:
1. Volume layanan = luas area dilayani (m²) + order pekerjaan tambahan masuk. Luas hanya diisi untuk kelima lingkup kontrak dan order hanya untuk pekerjaan tambahan, jadi pada tiap sel hanya satu yang berisi. Luas adalah luas sebulan; ia **tidak** dikali hari, kunjungan, atau jam operasi.
2. Volume dilayani dan ditagih = volume layanan − yang ditolak karena kapasitas. Di masukan hanya pekerjaan tambahan Maret yang ditolak: 4 order di gedung perkantoran dan 6 order di kawasan komersial.
3. Volume setelah skenario = volume dilayani dan ditagih × (1 + skenario volume). Inilah "unit terjual" lapis umum (per lokasi: jumlah atas lingkup, m² dan order dijumlah lurus).
4. Order tambahan selesai tanpa tagihan diisi langsung dan tidak terkena skenario volume. Order ini **di luar** volume butir 1 sampai 3, bukan bagian darinya.

Per lingkup (jumlah atas lokasi):
- unit ditagih = jumlah volume setelah skenario (butir 3);
- unit tanpa tagihan = jumlah butir 4;
- **unit dikerjakan** = unit ditagih + unit tanpa tagihan. Pekerjaan tambahan: Januari 75 + 3 = 78; Februari 48 + 1 = 49; Maret (102 − 10) + 5 = 97 order.

Pendapatan memakai unit ditagih; jam orang, jam alat, material, dinas, dan subkontraktor memakai unit dikerjakan. Volume tidak dibatasi kapasitas orang atau alat. Jumlah orang tidak mengikuti luas: luas yang turun di Februari tidak mengurangi gaji, hanya menaikkan beban tenaga menganggur (K-33).
Input: L3.OPS53.LUAS_DILAYANI, L3.OPS53.ORDER_TAMBAHAN (hasilnya mengisi L2.E8.PERMINTAAN; jangan mengisi L2.E8.PERMINTAAN), L2.E8.TOLAK_UNIT (diisi langsung), L3.OPS53.ORDER_TAK_TAGIH (mengisi L2.E8.VOL_TAK_TAGIH; jangan mengisi L2.E8.VOL_TAK_TAGIH).

**K-13 Tarif dan pendapatan kotor.** Pendapatan diakui pada bulan layanan diberikan. Per lingkup × lokasi:
- Tarif per satuan lingkup = biaya dasar per satuan × (1 + markup). Contoh kebersihan × gedung perkantoran: 8.600 × 1,30 = 11.180 per m² per bulan; pekerjaan tambahan × kawasan komersial: 1.365.000 × 1,40 = 1.911.000 per order.
- Tarif setelah skenario = tarif × (1 + skenario harga).
- Pendapatan kotor = volume setelah skenario (K-12 butir 3) × tarif setelah skenario.

"Biaya dasar per satuan" di sini adalah angka perhitungan nilai kontrak, **bukan** biaya sebenarnya; ia tidak dibandingkan dengan beban pokok dan tidak masuk beban pokok. Tarif tidak diindeks inflasi atau upah.
Input: L3.OPS53.BIAYA_DASAR_UNIT, L3.OPS53.MARKUP_KONTRAK (hasilnya mengisi L2.E8.HARGA; jangan mengisi L2.E8.HARGA).

**K-14 Potongan KPI dan diskon kontrak.** Per lingkup × lokasi:
- Diskon kontrak = pendapatan kotor × persen diskon kontrak. Kosong di masukan ini, jadi nol.
- Nilai potongan KPI = jam pos kosong × potongan per jam pos kosong, dalam rupiah.
- Persen potongan KPI = nilai potongan KPI ÷ (pendapatan kotor − diskon kontrak). Bila pembaginya nol, persennya nol.
- Potongan KPI yang dibukukan ("potongan SLA" engine) = (pendapatan kotor − diskon kontrak) × persen itu. Hasilnya **sama dengan nilai potongan KPI dalam rupiah**, selama pendapatannya tidak nol; persen hanya perantara.

Potongan KPI mengurangi pendapatan. Di masukan berisi: keamanan × pabrik (24, 36, 12 jam × 150.000 = 3,6; 5,4; 1,8 juta), kebersihan × kawasan komersial (16, 0, 20 jam × 100.000 = 1,6; 0; 2 juta), dan keamanan × gedung perkantoran (hanya Maret, 12 jam × 175.000 = 2,1 juta). Jam pos kosong **hanya** menimbulkan potongan ini: ia tidak mengurangi luas dilayani, jam dibutuhkan (K-21), jam tersedia, atau gaji.
Input: L3.OPS53.JAM_POS_KOSONG, L3.OPS53.POTONGAN_PER_JAM (hasilnya mengisi L2.E8.POTONGAN_SLA_PCT; jangan mengisi L2.E8.POTONGAN_SLA_PCT), L2.E8.DISKON_PCT (kosong).

**K-15 Pendapatan penagihan ulang biaya dinas.** Per lingkup = biaya dinas lingkup itu (K-26, sudah diindeks) × porsi biaya dinas yang ditagihkan ulang (hanya pekerjaan tambahan, 50%) × (unit ditagih ÷ unit dikerjakan lingkup itu, K-12). Jadi hanya biaya dinas atas order yang **ditagih** yang ditagihkan ulang; biaya dinas order tanpa tagihan tetap menjadi beban (K-26) tetapi tidak ditagihkan. Januari: 4.698.720 × 50% × 75 ÷ 78 = 2.259.000. Bila unit dikerjakan nol, hasilnya nol. Diakui pada bulan yang sama dan dianggap **diterima tunai** bulan itu: tidak menimbulkan piutang dan tidak ikut aset kontrak. Seluruhnya kena PPN keluaran (K-80). Bukan dasar komisi (K-41) dan tidak mengurangi biaya dinas di beban pokok.
Input: L2.E8.TAGIH_DINAS_PCT (diisi langsung).

**K-16 Pendapatan neto dan pendapatan bersih di laporan.** Pendapatan neto per lingkup × lokasi = pendapatan kotor − diskon kontrak − potongan KPI. Pendapatan neto per lokasi (jumlah atas lingkup) adalah dasar aset kontrak dan dasar pengakuan dari uang muka (K-19). Pendapatan bersih di laporan = jumlah pendapatan neto semua lingkup dan lokasi (2.347.328.500 di Januari) + jumlah pendapatan penagihan ulang biaya dinas (K-15; 2.259.000 di Januari).

**K-17 Blok dan isian yang tidak dipakai.** Semuanya netral bila kosong: porsi penjualan ke engine lain, harga bahan dalam valuta asing.
Input (semuanya kosong): L2.E8.PORSI_INTERNAL, L2.E8.HARGA_USD.

**K-18 Beban penjualan khusus engine.** Nominal rupiah per lokasi per bulan (di masukan: beban tender pabrik 6 juta di Februari dan kawasan komersial 8 juta di Maret), diisi langsung dan tidak diindeks. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L2.E8.BEBAN_JUAL_LAIN.

**K-19 Aset kontrak, uang muka kontrak, dan dasar tagihan.** Per lokasi, berurutan:
1. **Aset kontrak (pekerjaan selesai belum ditagih)**, saldo akhir bulan = pendapatan neto lokasi itu bulan itu (K-16) × hari pekerjaan selesai belum ditagih (10, 12, 8 hari) ÷ hari kalender. Saldo dihitung ulang tiap bulan.
2. **Uang muka kontrak diterima** diisi per bulan (di masukan: kawasan komersial 300 juta di Januari, pabrik 150 juta di Maret). Uang itu diterima tunai pada bulan diisi dan menambah liabilitas kontrak sebesar nominalnya. Isiannya **tanpa PPN**; PPN-nya terutang pada bulan diterima (butir 6) dan ditagih di atas nominal itu.
3. **Pendapatan diakui dari uang muka** bulan itu = yang **lebih kecil** antara (saldo liabilitas kontrak akhir bulan lalu + uang muka kontrak diterima bulan itu) dan pendapatan neto lokasi itu bulan itu. Saldo pembuka ikut diakui dengan aturan yang sama. Januari: pabrik 100 juta (saldo pembuka), kawasan komersial 50 + 300 = 350 juta; Maret: pabrik 150 juta; selain itu nol.
4. **Liabilitas kontrak (pendapatan diterima di muka)**, saldo akhir = saldo akhir bulan lalu + uang muka kontrak diterima − pendapatan diakui dari uang muka. Di masukan ini nol di akhir setiap bulan, karena seluruh uang muka selalu habis diakui.
5. **Dasar tagihan** bulan itu = pendapatan neto lokasi − (aset kontrak akhir bulan itu − aset kontrak akhir bulan lalu) − pendapatan diakui dari uang muka. Bila aset kontrak turun, dasar tagihan lebih besar. Angka ini tidak dibatasi nol (di masukan ini selalu positif).
6. **Dasar PPN keluaran** bulan itu = dasar tagihan (butir 5) + uang muka kontrak diterima bulan itu (butir 2). Belum dikalikan porsi kena PPN (K-80). Berbeda dari dasar tagihan hanya di kawasan komersial Januari (+300 juta) dan pabrik Maret (+150 juta).

Pengakuan dari uang muka **bukan tambahan pendapatan**; ia hanya memindahkan bagian pendapatan yang sudah dibayar keluar dari dasar tagihan. Dasar tagihan, bukan pendapatan neto dan bukan dasar PPN, yang menjadi dasar piutang usaha (K-90); uang muka tidak menimbulkan piutang karena diterima tunai. PPN atas uang muka dipungut sekali, saat uangnya diterima; pendapatan yang kemudian diakui darinya sudah keluar dari dasar tagihan, jadi tidak kena PPN lagi.

**Saldo pembuka uang muka kontrak** (100 juta pabrik, 50 juta kawasan komersial) dianggap **sudah dipungut PPN-nya sebelum horizon**: ia tidak masuk dasar PPN keluaran di bulan mana pun, juga tidak saat diakui sebagai pendapatan di Januari.

Contoh kawasan komersial Januari: 810.648.500 − (209.199.612,90 − 180.000.000) − 350.000.000 = 431.448.887,10; dasar PPN keluarannya 431.448.887,10 + 300.000.000 = 731.448.887,10.
Aset kontrak semua lokasi masuk "aset operasi lain engine" (K-95); liabilitas kontrak semua lokasi masuk "liabilitas operasi lain engine" (K-96). Uang muka kontrak di sini terpisah dari uang muka pelanggan lapis umum (K-93).
Input: L2.E8.HARI_BELUM_TAGIH, L2.E8.UM_KONTRAK_TERIMA.
Saldo awal: L2.E8.ASET_BELUM_TAGIH dan L2.E8.PDPT_MUKA per lokasi.

---

## C. Jam kerja dan biaya langsung layanan

Semua biaya di bagian ini memakai **unit dikerjakan** per lingkup (K-12), dan seluruhnya menjadi beban pokok bulan itu (K-37).

**K-20 Jam orang per satuan lingkup dan porsi jam tidak tertagih.** Per lingkup × peran, jumlah dua bagian:
- Bagian kontrak = jam operasi lokasi per hari × hari **kerja** bulan itu (K-05) ÷ produktivitas m² per orang per shift. Bila produktivitas kosong atau nol, bagian ini nol.
- Bagian order = jam per order tambahan (diisi hanya untuk pekerjaan tambahan: teknisi 6 jam, petugas kebersihan 4 jam).

Pasangan yang berisi dan nilainya di Januari dan Maret (26 hari kerja), lalu Februari (24 hari kerja):

| Lingkup × peran | Hitungan | Jan, Mar | Feb |
|---|---|---|---|
| kebersihan × petugas kebersihan | 8 × hari kerja ÷ 1.250 | 0,1664 | 0,1536 |
| keamanan × petugas keamanan | 24 × hari kerja ÷ 12.000 | 0,052 | 0,048 |
| mekanikal elektrikal × teknisi mekanikal elektrikal | 16 × hari kerja ÷ 12.000 | 0,0346667 (416 ÷ 12.000) | 0,032 |
| taman × petugas taman dan pest control | 8 × hari kerja ÷ 2.000 | 0,104 | 0,096 |
| pest control × petugas taman dan pest control | 8 × hari kerja ÷ 40.000 | 0,0052 | 0,0048 |
| pekerjaan tambahan × teknisi; × petugas kebersihan | diisi | 6; 4 | 6; 4 |

Pos keamanan yang buka 24 jam juga dihitung dengan hari **kerja**, bukan hari kalender. Jam operasi yang dipakai adalah jam operasi lokasi, bukan jam kerja per orang per hari di K-10.

Porsi jam tambahan yang tidak tertagih diisi langsung per lingkup: porsi pekerjaan ulang (kebersihan 2%, taman 1%, pekerjaan tambahan 5%), porsi mutu dan penyeliaan (kebersihan dan mekanikal elektrikal 3%; keamanan, taman, dan pest control 2%), porsi tunggu dan perjalanan (pekerjaan tambahan 8%). Ketiganya dijumlah lurus dan dikenakan pada jam semua peran lingkup itu.
Input: L3.OPS53.JAM_OPERASI_LOKASI, L3.OPS53.PRODUKTIVITAS_M2, L3.OPS53.JAM_TEKNISI_ORDER (hasilnya mengisi L2.E8.JAM_UNIT; jangan mengisi L2.E8.JAM_UNIT), L2.E8.ULANG_PCT, L2.E8.QC_PCT, L2.E8.TUNGGU_PCT.

**K-21 Jam dibutuhkan per peran, utilisasi, dan porsi kapasitas terserap.** Per peran, dijumlahkan atas lingkup:
- Jam tertagih = unit ditagih lingkup × jam orang per satuan (lingkup × peran).
- Jam pekerjaan tanpa tagihan = unit tanpa tagihan lingkup × jam orang per satuan.
- Jam pekerjaan ulang = unit dikerjakan lingkup × jam orang per satuan × porsi pekerjaan ulang lingkup.
- Jam mutu dan jam tunggu dihitung dengan cara yang sama memakai porsinya masing-masing.
- **Jam dibutuhkan** peran = jumlah kelima angka di atas. Januari petugas kebersihan: 95.000 × 0,1664 × 1,05 + 78 × 4 × 1,13 = 16.950,96 jam.

Lalu:
- Utilisasi total peran = jam dibutuhkan peran ÷ jam tersedia **reguler** peran (K-10, tanpa jam lembur).
- **Utilisasi peran penentu** = utilisasi total yang **terbesar** di antara keempat peran: 0,983884 di Januari dan Maret (petugas taman dan pest control) dan 0,819218 di Februari (petugas kebersihan).
- **Porsi kapasitas orang terserap** = min(1; jumlah jam dibutuhkan semua peran ÷ jumlah jam **kapasitas** semua peran (K-10, termasuk jam lembur)). Hasilnya 0,921809; 0,782489; 0,917163.

Jadi ada dua ukuran yang berbeda: utilisasi peran penentu (per peran, penyebut tanpa lembur) dipakai faktor serap overhead tetap (K-31); porsi kapasitas terserap (semua peran digabung, penyebut dengan lembur) dipakai pembebanan upah langsung (K-33). Jam menganggur per peran dan utilisasi tertagih hanya memo.

**K-22 Jam orang dan jam alat per lingkup (dasar alokasi).** Per lingkup:
- Jam orang lingkup = unit dikerjakan × jumlah jam orang per satuan keempat peran (K-20) × (1 + porsi pekerjaan ulang + porsi mutu + porsi tunggu). Pekerjaan tambahan Januari: 78 × 10 × 1,13 = 881,4 jam.
- Jam alat lingkup = unit dikerjakan × jumlah jam peralatan per satuan ketiga peralatan × (1 + porsi pekerjaan ulang). Porsi mutu dan porsi tunggu **tidak** menambah jam alat. Pekerjaan tambahan Januari: 78 × (2 + 3 + 1,5) × 1,05 = 532,35 jam.

Jumlah jam orang semua lingkup sama dengan jumlah jam dibutuhkan semua peran (K-21).
Input: L3.OPS53.JAM_ALAT_LINGKUP (mengisi L2.E8.JAM_ALAT_UNIT; jangan mengisi L2.E8.JAM_ALAT_UNIT).

**K-23 Pemakaian material.** Pemakaian rencana per lingkup × material = unit dikerjakan lingkup × material per satuan lingkup × (1 + porsi pekerjaan ulang lingkup) × (1 + selisih pemakaian material itu: bahan kimia kebersihan 3%, material dan suku cadang 2%). Porsi mutu dan tunggu tidak menambah material. Contoh kebersihan × bahan kimia Januari: 95.000 × 0,012 × 1,02 × 1,03 = 1.197,684. Pemakaian per material = jumlah atas semua lingkup.
Input: L3.OPS53.MATERIAL_UNIT (mengisi L2.E8.RESEP; jangan mengisi L2.E8.RESEP), L2.E8.SELISIH_PAKAI (diisi langsung).

**K-24 Harga, rencana pembelian, dan stok material (satuan).** Per material:
- Harga beli setelah skenario = harga beli rupiah × (1 + skenario bahan). Harga tanpa PPN dan **tidak diindeks inflasi**.
- Target stok akhir = pemakaian material itu **bulan berikut** (K-03; untuk Maret pemakaian Maret sendiri) × hari stok (20; 45) ÷ hari kalender **bulan itu**. Contoh bahan kimia Januari: 1.361,763 × 20 ÷ 31 = 878,5568.
- Jumlah dibeli = pemakaian + target stok akhir − stok akhir bulan lalu, **minimal nol**.
- Stok akhir = stok akhir bulan lalu + jumlah dibeli − pemakaian.
- Nilai pembelian = jumlah dibeli × harga beli setelah skenario.

Jumlah nilai pembelian kedua material adalah "pembelian bahan" lapis umum: dasar PPN masukan (K-81) dan utang usaha (K-91).
Input: L2.E8.HARGA_LOKAL, L2.E8.DIO_BAHAN.
Saldo awal: stok per material (L2.E8.STOK_UNIT di `saldo_awal.csv`).

**K-25 Persediaan material: rata-rata tertimbang bulanan, dan biaya material per lingkup.** Per material:
- Harga rata-rata = (saldo Rp akhir bulan lalu + nilai pembelian) ÷ (stok akhir bulan lalu + jumlah dibeli).
- Nilai material dipakai = pemakaian per material (K-23) × harga rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − nilai material dipakai.

Biaya material per lingkup × material = pemakaian rencana lingkup × material (K-23) × harga rata-rata material itu. Bagian selisih pemakaian dan pekerjaan ulang sudah ada di pemakaian, jadi tidak ada beban penyusutan stok tersendiri.
Saldo awal: saldo Rp per material (L2.E8.SALDO_BAHAN) dan stok per material (L2.E8.STOK_UNIT).

**K-26 Biaya dinas dan uang muka dinas.**
- Biaya dinas per lingkup = unit dikerjakan lingkup × satuan perjalanan per satuan lingkup × biaya per satuan perjalanan × indeks inflasi. Hanya pekerjaan tambahan yang berisi: 1 perjalanan per order × 60.000. Januari 78 × 60.000 × 1,004 = 4.698.720.
- Saldo uang muka dinas = jumlah biaya dinas semua lingkup bulan itu × hari uang muka dinas belum dipertanggungjawabkan (5) ÷ hari kalender. Saldo dihitung ulang tiap bulan, tanpa PPN, dan masuk "aset operasi lain engine" (K-95).

Biaya dinas seluruhnya masuk beban pokok lingkup (bruto; bagian yang ditagihkan ulang diakui sebagai pendapatan, K-15).
Input: L2.E8.DINAS_UNIT, L2.E8.TARIF_DINAS, L2.E8.HARI_UM_DINAS.
Saldo awal: L2.E8.UM_DINAS.

**K-27 Subkontraktor dan biaya langsung lain.**
- Biaya subkontraktor per lingkup = unit dikerjakan lingkup × biaya subkontraktor per satuan × indeks inflasi (di masukan: pest control 400 per m², mekanikal elektrikal 300 per m²). Biaya ini di samping jam orang lingkup itu, bukan penggantinya.
- Biaya langsung lain per lingkup diisi nominal per bulan dan tidak diindeks (di masukan: mekanikal elektrikal 15 juta di Februari, keamanan 9 juta di Maret).

Input: L3.OPS53.BIAYA_SUBKON_UNIT (mengisi L2.E8.SUBKON_UNIT; jangan mengisi L2.E8.SUBKON_UNIT), L2.E8.BIAYA_LAIN.

---

## D. Aset pengembangan yang dikelola engine

**K-28 Biaya pengembangan prosedur kerja dikapitalisasi.** Sebagian biaya SDM tidak langsung dan staf penyelia dikapitalisasi sebagai aset pengembangan (PSAK 238).
- Dikapitalisasi bulan itu = (biaya SDM kelompok TIDAK_LANGSUNG + biaya SDM kelompok STAF_PABRIK, K-58) × porsi biaya bersama engine (= 1) × porsi dikapitalisasi (5%, 5%, 8%). Jumlah ini **dikeluarkan** dari pool 1 dan pool 2 (K-29).
- Amortisasi **kapitalisasi baru**: tiap jumlah yang dikapitalisasi diamortisasi garis lurus sebesar jumlah itu ÷ masa amortisasi (36 bulan), **mulai bulan kapitalisasi itu sendiri**, selama masa amortisasinya. Bagian ini bulan itu = jumlah cicilan semua kapitalisasi sejak Januari 2027 yang masanya masih berjalan (202.747,49; 405.494,98; 729.890,96). Bila masa amortisasi dikosongkan, bagian ini nol.
- Amortisasi **saldo pembuka** aset pengembangan 31 Des 2026 (60 juta) = saldo pembuka ÷ sisa masa amortisasi saldo pembuka, cicilan tetap mulai Januari 2027, berhenti saat saldo pembuka habis. Isian sisa masa itu **kosong** di masukan ini, dan kosong berarti saldo pembuka **tidak diamortisasi** (bukan memakai masa amortisasi 36 bulan). Jadi bagian ini nol dan 60 juta itu dibawa terus.
- Amortisasi bulan itu = jumlah kedua bagian.
- Saldo akhir = saldo akhir bulan lalu + dikapitalisasi − amortisasi.

Penyajian:
- Neraca: saldo aset pengembangan = "aset tetap kelolaan engine", bagian dari jumlah aset (K-102), di luar modal kerja.
- Arus kas: jumlah yang dikapitalisasi disajikan sebagai pengeluaran arus kas investasi (K-103). Gajinya sendiri dibayar seperti biaya SDM lain (K-56).
- PPN: kapitalisasi ini kapitalisasi biaya dalam, **tidak** masuk dasar PPN masukan dan tidak menimbulkan utang.
- Laba rugi: amortisasi masuk beban pokok penjualan **langsung** (K-37), tidak dibagi ke lingkup, tidak lewat pool, dan tidak terkena faktor serap; ia termasuk penyusutan total (K-101).

Input: L2.E8.PORSI_KAPITAL, L2.E8.MASA_AMORT_PENGEMBANGAN, L2.E8.SISA_MASA_PENGEMBANGAN (kosong).
Saldo awal: L2.E8.SALDO_PENGEMBANGAN.

---

## E. Upah langsung, pool biaya layanan, dan beban pokok

**K-29 Pool biaya layanan.** Sepuluh pool, dengan sifat dan basis alokasi. "Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti operasi layanan di lokasi; jangan dikacaukan dengan `lokasi pabrik`, yang adalah nama satu lokasi pelanggan.

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | Upah tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG (K-58) × (1 − porsi dikapitalisasi, K-28) | SEMI | jam orang lingkup |
| 2 | Gaji staf penyelia | Biaya SDM kelompok STAF_PABRIK × (1 − porsi dikapitalisasi) | TETAP | jam orang lingkup |
| 3 | Penyusutan peralatan layanan | **Seluruh** penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64), termasuk kendaraan operasi dan gudang sewa | TETAP | jam alat lingkup |
| 4 | Pemeliharaan dan kalibrasi peralatan | Bagian dasar: dasar × indeks inflasi | SEMI | jam alat lingkup |
| 5 | Kendaraan operasional | Bagian dasar: dasar × indeks inflasi | SEMI | jam orang lingkup |
| 6 | Akreditasi dan lisensi layanan | Dasar × indeks inflasi | TETAP | unit dikerjakan lingkup |
| 7 | Utilitas operasi | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam alat lingkup |
| 8 | Asuransi operasi dan tanggung gugat | Dasar × indeks inflasi | TETAP | jam orang lingkup |
| 9 | Pelatihan dan sertifikasi personel | Dasar × indeks inflasi | TETAP | jam orang lingkup |
| 10 | Pemeliharaan fasilitas operasi | Dasar × indeks inflasi | TETAP | luas area lingkup |

Jam orang lingkup dan jam alat lingkup ada di K-22; unit dikerjakan lingkup di K-12. Basis pool 6 menjumlah m² dan order apa adanya, jadi pekerjaan tambahan hanya menerima 78 ÷ 460.078 bagian di Januari. **Luas area lingkup** di pool 10 adalah luas ruang fasilitas sendiri yang diisi langsung (120, 40, 90, 60, 30, 50 m²), **bukan** luas dilayani di K-12. Pool 1, 2, dan 3 dikalikan porsi biaya bersama engine, yang = 1 karena paket hanya berisi satu engine (kosong berarti nol, bukan 1). Porsi dikapitalisasi hanya mengurangi pool 1 dan 2, tidak pool 3.
Input: L2.E8.POOL_PEML_ALAT_DASAR, L2.E8.POOL_KENDARAAN_DASAR, L2.E8.POOL_LISENSI_DASAR, L2.E8.POOL_UTIL_OPS_DASAR, L2.E8.POOL_ASURANSI_OPS_DASAR, L2.E8.POOL_PELATIHAN_DASAR, L2.E8.POOL_PEML_FASILITAS_DASAR, L2.E8.LUAS_JASA, L2.E8.PORSI_BERSAMA (= 1).

**K-29a Bagian pool yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 7 punya tarif per jam di atas bagian dasarnya, pada harga Desember 2026:
- pool 4 (pemeliharaan dan kalibrasi peralatan): tarif 15.000 per **jam alat**; bagian mengikuti kegiatan = tarif × jumlah jam alat semua lingkup bulan itu (K-22) × indeks inflasi;
- pool 5 (kendaraan operasional): tarif 600 per **jam orang**; bagian mengikuti kegiatan = tarif × jumlah jam orang semua lingkup bulan itu (K-22) × indeks inflasi. Jam orang di sini jam keempat peran, bukan jam kendaraan;
- pool 7 (utilitas operasi): tarif 9.000, 9.000, 9.500 per **jam alat**; bagian mengikuti kegiatan = tarif × jumlah jam alat semua lingkup × indeks inflasi × (1 + skenario energi).

Tarif kosong berarti bagian ini nol.
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool tunai (pool 4–10), dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke lingkup menurut porsi basis pool asalnya (jam alat lingkup terhadap jumlah jam alat untuk pool 4 dan 7; jam orang lingkup terhadap jumlah jam orang untuk pool 5), tanpa faktor serap. Ia menambah overhead per lingkup (K-32 butir 5).

Input: L2.E8.POOL_PEML_ALAT_TARIF, L2.E8.POOL_KENDARAAN_TARIF, L2.E8.POOL_UTIL_OPS_TARIF.

**K-30 Pemisahan variabel dan tetap.** Bagian variabel pool = nilai pool (untuk pool 4, 5, dan 7: bagian dasar saja) × porsi variabel pool itu (pool 1: 20%, pool 4: 40%, pool 5 dan 7: 50%). Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L2.E8.POOL_VAR_PCT.

**K-31 Faktor serap dan beban kapasitas menganggur.**
- Faktor serap = min(1; utilisasi peran penentu (K-21) ÷ utilisasi kapasitas normal (0,90)).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap. Bagian tetap yang tidak terserap (jumlah bagian tetap semua pool − jumlah yang diserap) dibebankan sebagai "Beban kapasitas menganggur" di beban pokok penjualan bulan itu, tidak dibagi ke lingkup. Bagian variabel selalu terserap penuh.

Di masukan ini faktor serap 1 di Januari dan Maret, dan 0,910243 di Februari (beban kapasitas menganggur 25.444.421,59).
Input: L2.E8.KAP_NORMAL.

**K-32 Urutan dan cara alokasi pool.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4, 5, dan 7 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke lingkup menurut porsi basis lingkup itu terhadap jumlah basis semua lingkup (jam orang, jam alat, unit dikerjakan, atau luas area; lihat tabel K-29).
5. Tambahkan bagian mengikuti kegiatan per lingkup (K-29a). Hasilnya **overhead per lingkup**.

Tidak ada alokasi bertahap antarpool. Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu masuk beban kapasitas menganggur (tidak terjadi di masukan ini).

**K-33 Upah langsung per lingkup dan beban tenaga menganggur.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan termasuk lembur, upah harian, THR, bonus, BPJS) × porsi biaya bersama (= 1) dipecah dua:
- Upah langsung terserap = biaya itu × porsi kapasitas orang terserap (K-21). Dibagi ke lingkup menurut porsi jam orang lingkup (K-22) terhadap jumlah jam orang semua lingkup.
- **Beban tenaga menganggur** = biaya itu × (1 − porsi kapasitas orang terserap). Dibebankan langsung ke beban pokok penjualan bulan itu, tidak dibagi ke lingkup.

Satu tarif rata-rata per jam berlaku untuk keempat peran: tidak ada upah per peran. Upah langsung tidak terkena faktor serap overhead (K-31). Upah harian sendiri dihitung di K-52.

**K-36 Varians biaya layanan.** Pada bulan BP varians nol.
Input: L2.E8.BIAYA_GL, L2.E8.BIAYA_KARTU (kosong pada bulan BP).

**K-37 Beban pokok penjualan di laporan.** Beban pokok per lingkup = jumlah biaya material kedua bahan (K-25)
- \+ upah langsung per lingkup (K-33)
- \+ biaya dinas (K-26, bruto)
- \+ biaya subkontraktor dan biaya langsung lain (K-27)
- \+ overhead per lingkup (K-32).

Beban pokok penjualan di laporan = jumlah beban pokok semua lingkup + beban kapasitas menganggur (K-31) + beban tenaga menganggur (K-33) + amortisasi aset pengembangan (K-28) + varians (nol, K-36). Jasa tidak bersediaan: seluruh biaya layanan dibebankan pada bulan terjadinya; yang tersisa di neraca hanya persediaan material (K-25) dan aset pengembangan (K-28). Sebagai kontrol: jumlah overhead semua lingkup + beban kapasitas menganggur = jumlah nilai sepuluh pool + bagian mengikuti kegiatan; jumlah upah langsung semua lingkup + beban tenaga menganggur = biaya SDM kelompok LANGSUNG.

**K-38 Pembagian jam dan biaya ke lokasi (rincian, tidak memengaruhi laporan).** Per lokasi, untuk tiap lingkup dibagi menurut porsi volume setelah skenario lingkup × lokasi terhadap unit **ditagih** lingkup itu (K-12), lalu dijumlah atas lingkup:
- Jam orang rencana per lokasi = jumlah atas lingkup dari jam orang lingkup (K-22) × porsi itu.
- Biaya langsung per lokasi = jumlah atas lingkup dari beban pokok lingkup (K-37, sudah memuat overhead dan biaya order tanpa tagihan) × porsi itu.
- Margin per lokasi = pendapatan neto lokasi (K-16) − biaya langsung lokasi.

Order tanpa tagihan **tidak** ikut porsi: biayanya tersebar ke semua lokasi menurut order ditagih. Beban kapasitas menganggur, beban tenaga menganggur, amortisasi pengembangan, dan pendapatan penagihan ulang biaya dinas tidak dibagi ke lokasi, jadi jumlah margin lokasi berbeda dari laba kotor laporan.

---

## F. Beban penjualan

**K-40† Pengiriman.** Satuan lingkup ditagih (volume setelah skenario, K-12 butir 3) per lokasi × ongkos kirim per unit. Ongkosnya kosong di masukan ini, jadi pos ini **nol**.
Input: L1.8.KIRIM_UNIT (kosong).

**K-41† Komisi.** Pendapatan neto lokasi (K-16) × persen komisi. Persennya kosong di masukan ini, jadi pos ini **nol**.
Input: L1.8.KOMISI_PCT (kosong).

**K-42† Promosi.** Dasar promosi (20 juta) × indeks inflasi. Masuk dasar PPN masukan (K-81) dan utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Kosong di masukan ini (nol).
Input: L1.8.LISTING (kosong).

**K-44† Isi beban penjualan.** Pengiriman (nol) + komisi (nol) + promosi (K-42) + listing (nol) + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (di masukan hanya kendaraan pemasaran, Januari dan Februari) + beban kerugian piutang (K-90; boleh negatif) + beban penjualan khusus engine (K-18, jumlah semua lokasi). Beban penjualan khusus engine masuk dasar PPN masukan dan utang lain-lain.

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

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (tim lokasi: keempat peran K-10), TIDAK_LANGSUNG, STAF_PABRIK (staf penyelia operasi), JUAL, UMUM. Jumlah orang bulanan = jumlah dasar + jumlah khusus; jumlah khusus kosong, jadi 150, 8, 6, 6, dan 10 orang tetap sepanjang horizon. Jumlah orang kelompok LANGSUNG dibagi ke peran dengan porsi peran (K-10). Pekerja harian diisi per peran di K-10, tidak menambah jumlah orang kelompok LANGSUNG, dan biayanya mengikuti K-52. Jumlah orang **tidak** mengikuti luas dilayani atau jam dibutuhkan.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.

**K-51† Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (LANGSUNG 10%, TIDAK_LANGSUNG 5%, kelompok lain kosong) dan tidak terkait dengan jam lembur di K-10. Contoh LANGSUNG: 150 × 5.600.000 × 1,06 × 1,10 = 979.440.000 per bulan.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian dan pengganti.** Hanya untuk kelompok LANGSUNG, **di atas** gaji bulanannya. Upah harian = jumlah jam pekerja harian semua peran (K-10) × tarif jam harian (28.000) × indeks upah × (1 + skenario upah). Tarif jam harian satu angka untuk semua peran. Jam pekerja harian mengikuti hari hadir (K-10), bukan jam yang benar-benar dibutuhkan. Engine ini tidak punya upah borongan dan tidak punya biaya shift (K-11a), jadi angka ini sudah angka akhir yang masuk ke biaya SDM. Contoh Januari: (5 × 8 × 24,5 + 2 × 12 × 24,5) jam = 1.568 jam × 28.000 × 1,06 = 46.538.240.
Input: L2.E8.HC_HARIAN_R, L2.E8.JAM_SHIFT, L2.E8.HARI_ABSEN, L1.9.TARIF_JAM_HARIAN.

**K-53† THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok (dasar upah tanpa lembur). Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54† Bonus.** Sama dengan THR, memakai faktor bonus (0,5 untuk LANGSUNG dan TIDAK_LANGSUNG, 1 untuk kelompok lain) dan bulan bonus (di masukan: 2). Jadi seluruh utang bonus (saldo pembuka + akrual Januari + akrual Februari) dibayar di Februari, dan di akhir Maret saldonya hanya akrual Maret.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (JHT, JKK, JKM). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur dan upah harian. Di masukan ini batas Kesehatan (12 juta) mengikat untuk kelompok UMUM, dan batas JP (10 juta) mengikat untuk STAF_PABRIK dan UMUM. Iuran bagian karyawan, potongan PPh 21, dan iuran atas pekerja harian tidak dimodelkan.
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian bulan itu, hanya LANGSUNG) × hari gaji belum dibayar (5) ÷ hari kalender, untuk **kelima** kelompok termasuk LANGSUNG. Inilah **satu-satunya** utang gaji di paket ini; engine tidak mencatat utang gaji sendiri. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor (10) ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57† Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan (9 juta) diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum dan bersifat nonkas. Pembayaran pesangon (25 juta di Februari) mengurangi liabilitas dan kas, tanpa beban. Pengukuran kembali (positif = liabilitas naik; 12 juta di Maret) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tujuannya:
- LANGSUNG ke upah langsung per lingkup dan beban tenaga menganggur (K-33), keduanya beban pokok penjualan bulan itu;
- TIDAK_LANGSUNG ke pool 1 (K-29), kecuali bagian yang dikapitalisasi sebagai aset pengembangan (K-28);
- STAF_PABRIK ke pool 2 (K-29), kecuali bagian yang dikapitalisasi (K-28);
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60† Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil apa adanya dari register aset (saldo per 31 Des 2026), sama dengan saldo pembuka neraca untuk aset itu; akumulasi tidak dihitung ulang dari tanggal perolehan.
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo aset dalam penyelesaian (AdP) aset itu, termasuk belanja bulan itu, dipindah ke harga perolehan. Di masukan ini peralatan layanan baru dibelanjakan Januari (300 juta) dan Februari (150 juta) dan siap pakai Februari: AdP 300 juta di akhir Januari dan nol sesudahnya.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis, dihitung dari bulan perolehan. Aset dalam penyelesaian tidak disusutkan. Nilai sisa yang kosong berarti nol. Penyusutan per tujuan:
- PABRIK (peralatan layanan lama, kendaraan operasi, peralatan layanan baru mulai Februari) ke pool penyusutan peralatan layanan (pool 3, K-29), lalu ke beban pokok lewat overhead per lingkup atau beban kapasitas menganggur; tidak ada bagian yang masuk persediaan;
- JUAL (kendaraan pemasaran) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Aset pengembangan kelolaan engine tidak dicatat di register ini (K-28). Jumlah unit peralatan di K-11 diisi tersendiri dan tidak dihitung dari register ini.
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan pemasaran dilepas Maret dengan hasil 150 juta; nilai bukunya akhir Februari 140 juta, jadi **laba** 10 juta.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini gudang dan mes operasi (tujuan **PABRIK**) mulai Februari, 30 juta per bulan untuk 36 bulan, diskonto 12% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai untuk seluruh 36 bulan.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka (pembayaran pertama tidak didiskonto). Aset hak guna awal sama besar (di masukan ini 912.257.402,63).
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa. Karena bertujuan PABRIK, penyusutannya masuk pool 3 (K-29).
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak, dan berhenti saat saldo pembuka habis. Di masukan ini saldo pembuka 9 juta ÷ sisa masa 3 bulan = 3 juta per bulan (habis di Maret), dan pembayaran Januari 36 juta bermasa 12 bulan menambah 3 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, 14 pos K-45 + overhead tunai engine) bulan itu × hari akrual (5) ÷ hari kalender. **Overhead tunai engine** = pool layanan tunai (pool 4–10, bagian dasar dan bagian bertarif, K-29a) + biaya dinas (K-26, bruto) + biaya subkontraktor dan biaya langsung lain (K-27), semua lingkup. Akrual tanpa PPN.
Tidak masuk dasar akrual: pembelian material, promosi, beban penjualan khusus engine, biaya bersama, semua biaya SDM, dan kapitalisasi aset pengembangan. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68† Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas, nol). Bila kas itu di bawah kas minimum (1 miliar), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon 1 miliar − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Kas akhir = kas sebelum revolver + penarikan − pelunasan. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu; saldo pembuka 300 juta). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Pada masukan ini revolver lunas seluruhnya di Januari (pelunasan 300 juta) dan tidak dipakai lagi: kas sebelum revolver di Februari dan Maret tetap di atas kas minimum, sehingga penarikan dan pelunasannya nol.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan penagihan, dan untuk uang muka kontrak pada bulan uang itu **diterima**. Dasar per lokasi = dasar PPN keluaran di K-19 butir 6 (dasar tagihan + uang muka kontrak diterima bulan itu; bukan pendapatan neto) × porsi kena PPN lokasi itu. Jumlah semua lokasi ditambah pendapatan penagihan ulang biaya dinas (K-15, seluruhnya kena PPN, tanpa porsi). PPN keluaran = dasar × tarif PPN (11%). Porsi kena PPN 1 untuk ketiga lokasi. Pendapatan yang diakui dari uang muka dan saldo pembuka uang muka kontrak **tidak** dikenai PPN keluaran lagi (K-19).
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan dan dasar pembelian non-bahan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. PPN masukan = (pembelian bahan + dasar pembelian non-bahan + belanja modal register aset, K-61) × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (90%). Satu porsi berlaku untuk semua jenis pembelian.
- Pembelian bahan = jumlah nilai pembelian kedua material (K-24), yaitu nilai yang **dibeli**, bukan yang dipakai.
- Dasar pembelian non-bahan = 14 pos beban umum tunai (K-45) + overhead tunai engine (K-66: pool 4–10, biaya dinas, subkontraktor, biaya langsung lain) + pengiriman (nol) + promosi (K-42) + listing (nol) + beban penjualan khusus engine (K-18).

Kapitalisasi aset pengembangan (K-28) **tidak** masuk dasar. Tidak masuk juga: gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi biaya bersama, penyusutan dan amortisasi, dan pajak. PPN yang tidak dapat dikreditkan (10%) tidak ditambahkan ke beban mana pun.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif; saldo pembuka 120 juta disetor Januari); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldonya positif di ketiga bulan.

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (4 juta per bulan) − rugi fiskal awal tahun (50 juta, angka tetap untuk setahun, dikurangkan sekali dari angka kumulatif). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh (22%). Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Koreksi fiskal positif menambah penghasilan kena pajak. Beban pajak kini boleh **negatif**: rugi Februari menurunkan PPh tahun berjalan dari 48.462.951,25 menjadi 8.105.563,45, jadi beban pajak kini Februari −40.357.387,81.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (40 juta per bulan) dan pelunasan PPh 29 (20 juta di Maret) dibayar tunai sesuai input bulanan. Utang PPh akhir = awal (25 juta) + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldonya positif di Januari dan **negatif** di Februari dan Maret; saldo negatif itu mengurangi liabilitas modal kerja. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer (pembuka 10 juta; lalu 8, 5, dan −2 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu (2, 3, dan 7 juta); nonkas. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi. Saldo negatif di Maret tidak dipindah ke liabilitas.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di OPS-53 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per lokasi = **dasar tagihan** lokasi bulan itu (K-19 butir 5, bukan pendapatan neto) × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. DSO gedung perkantoran 45, pabrik 60, dan kawasan komersial 40 hari; faktor hari boleh di atas 1 (mis. 60 ÷ 28), dan saldo tetap dihitung dari tagihan bulan itu saja. Piutang termasuk PPN dan tidak dikurangi beban penjualan; penagihan ulang biaya dinas (K-15) tidak menimbulkan piutang; aset kontrak (K-19) tidak dikurangkan lagi. Cadangan kerugian per lokasi = saldo piutang × persen cadangan. Beban kerugian piutang bulan itu = jumlah cadangan akhir − jumlah cadangan bulan lalu (negatif = pemulihan, terjadi di Januari); disajikan di beban penjualan (K-44) dan nonkas. Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per lokasi.

**K-91† Utang usaha bahan.** Saldo = nilai pembelian kedua material bulan itu (K-24, K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan (30) ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain (20) ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal dan kapitalisasi aset pengembangan tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka lapis umum.** Uang muka pemasok diisi sebagai saldo akhir bulan (15, 15, 10 juta; pembuka 12 juta); perubahannya adalah arus kas operasi. Uang muka pelanggan lapis umum kosong (nol); uang muka kontrak dicatat di engine (K-19).
Input: L1.14.UM_PELANGGAN (kosong), L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = jumlah saldo Rp kedua material (K-25). Tidak ada barang dalam proses, barang jadi, atau penyisihan penurunan nilai.

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine (aset kontrak semua lokasi, K-19, dan uang muka dinas, K-26) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap bertanda di liabilitas modal kerja (K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha bahan (K-91) + utang lain-lain (K-92) + uang muka pelanggan lapis umum (nol) + akrual + utang THR + utang gaji (K-56) + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain engine (hanya liabilitas kontrak semua lokasi, K-19).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-16)
- − Beban pokok penjualan (K-37)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain (3 juta di Februari) − beban provisi (K-67); engine tidak menyumbang pos ini (penagihan ulang biaya dinas ada di pendapatan bersih, K-16)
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

Setiap pos rincian dihitung per bulan (bukan kumulatif) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang tidak punya isian (misalnya biaya dinas lingkup kebersihan) bernilai nol, bukan kosong.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS53.VOL_LAYANAN | Volume layanan per lingkup × lokasi (K-12 butir 1): m² untuk lingkup kontrak, order masuk untuk pekerjaan tambahan; **sebelum** dikurangi order ditolak; **tidak** termasuk order tanpa tagihan. |
| L3.OPS53.HARGA_UNIT | Tarif per satuan lingkup per lingkup × lokasi (K-13) = biaya dasar × (1 + markup); tanpa PPN; **sebelum** potongan KPI; per m² per bulan atau per order. |
| L3.OPS53.JAM_UNIT_LOKASI | Jam orang per satuan lingkup per lingkup × peran (K-20): bagian kontrak + bagian order; **sebelum** porsi pekerjaan ulang, mutu, dan tunggu; memakai hari **kerja**; nol untuk pasangan yang tidak diisi. |
| L3.OPS53.POTONGAN_KPI_PCT | Persen potongan KPI per lingkup × lokasi (K-14), pecahan; pembagi pendapatan kotor − diskon sel itu, **bukan** pendapatan neto atau pendapatan seluruh lokasi. |
| L3.OPS53.TUGAS_TERJADWAL | Tugas pemeliharaan terjadwal per lingkup × lokasi = jumlah aset dilayani × tugas per aset lingkup itu; memo, tidak memengaruhi jam, biaya, atau laporan. |
| L3.OPS53.JAM_RENCANA_LOKASI | Jam orang rencana per lokasi (K-38); jam semua peran, **termasuk** ulang, mutu, tunggu, dan jam order tanpa tagihan yang tersebar menurut order ditagih; **tidak** dikurangi jam pos kosong. |
| L3.OPS53.BIAYA_LOKASI | Biaya langsung per lokasi (K-38) = bagian lokasi itu atas beban pokok semua lingkup, **termasuk** overhead; **tidak** termasuk beban kapasitas menganggur, beban tenaga menganggur, dan amortisasi pengembangan. |
| L3.OPS53.MARGIN_LOKASI | Margin per lokasi (K-38) = pendapatan neto lokasi − biaya langsung lokasi; **tidak** termasuk penagihan ulang biaya dinas dan beban penjualan. |
| L2.E8.VOL_KERJA_P | Satuan lingkup dikerjakan per lingkup (K-12) = ditagih + tanpa tagihan; **tidak** termasuk order ditolak dan pekerjaan ulang. |
| L2.E8.PDPT_KOTOR | Pendapatan kotor per lingkup × lokasi (K-13), **sebelum** potongan KPI; **tidak** termasuk penagihan ulang biaya dinas dan order tanpa tagihan. |
| L2.E8.POTONGAN_SLA | Potongan KPI per lingkup × lokasi (K-14), rupiah; angka positif (pengurang pendapatan). |
| L2.E8.PDPT_NETO | Pendapatan neto per lingkup × lokasi (K-16) = kotor − diskon (nol) − potongan KPI; **tidak** termasuk penagihan ulang biaya dinas; **tidak** dikurangi uang muka dan bagian yang belum ditagih. |
| L2.E8.PDPT_TAGIH_DINAS | Pendapatan penagihan ulang biaya dinas per lingkup (K-15), tanpa PPN, hanya atas order yang **ditagih**; **tidak** memuat dinas order tanpa tagihan; terpisah dari pendapatan neto, tetapi ikut pendapatan bersih laporan. |
| L2.E8.ASET_BELUM_TAGIH | **Saldo** aset kontrak per lokasi (K-19 butir 1), tanpa PPN; bukan kenaikannya. |
| L2.E8.DIAKUI_DARI_MUKA | Bagian pendapatan bulan itu yang dilunasi dari uang muka, per lokasi (K-19 butir 3); **termasuk** pengakuan saldo pembuka; **bukan** tambahan pendapatan. |
| L2.E8.TAGIHAN | Dasar tagihan per lokasi (K-19 butir 5), **tanpa** PPN; **tidak** termasuk penagihan ulang biaya dinas dan uang muka diterima. |
| L2.E8.IF_DASAR_PPN | Dasar PPN keluaran per lokasi (K-19 butir 6) = dasar tagihan + uang muka kontrak diterima bulan itu; **sebelum** porsi kena PPN dan tarif; **tidak** termasuk saldo pembuka uang muka dan penagihan ulang biaya dinas. |
| L2.E8.JAM_TERSEDIA | Jam tersedia **reguler** per peran (K-10); termasuk pekerja harian; **tidak** termasuk jam lembur. |
| L2.E8.JAM_DIBUTUHKAN | Jam dibutuhkan per peran (K-21): tertagih + tanpa tagihan + ulang + mutu + tunggu; **tidak** termasuk jam menganggur dan **tidak** dibatasi kapasitas. |
| L2.E8.UTIL_PENENTU | Utilisasi total terbesar di antara keempat peran (K-21), penyebut jam reguler **tanpa** lembur; **bukan** utilisasi tertagih. |
| L2.E8.TERSERAP_PCT | Porsi kapasitas orang terserap (K-21), keempat peran digabung, penyebut **dengan** lembur, paling besar 1; dipakai upah, **bukan** faktor serap overhead. |
| L2.E8.JAM_ORANG_P | Jam orang per lingkup (K-22), semua peran, **termasuk** ulang, mutu, tunggu, dan order tanpa tagihan. |
| L2.E8.JAM_ALAT_P | Jam alat per lingkup (K-22), ketiga peralatan dijumlah, termasuk pekerjaan ulang dan order tanpa tagihan; **tidak** termasuk porsi mutu, tunggu, dan waktu henti. |
| L2.E8.PAKAI | Pemakaian per lingkup × material (K-23) dalam satuan, **termasuk** pekerjaan ulang dan selisih pemakaian; **bukan** rupiah. |
| L2.E8.BELI_RP | Nilai pembelian per material (K-24) = jumlah dibeli × harga beli bulan itu, tanpa PPN; **bukan** nilai dipakai. |
| L2.E8.HARGA_RATA | Harga rata-rata tertimbang per material (K-25); **bukan** harga beli bulan itu. |
| L2.E8.SALDO_BAHAN | **Saldo** Rp persediaan per material (K-25). |
| L2.E8.BIAYA_DINAS | Biaya dinas per lingkup (K-26), sesudah indeks inflasi, **bruto** (tidak dikurangi penagihan ulang), **termasuk** dinas order tanpa tagihan; **tidak** termasuk pool kendaraan. |
| L2.E8.BIAYA_SUBKON | Biaya subkontraktor per lingkup (K-27), sesudah indeks inflasi; **tidak** termasuk biaya langsung lain. |
| L2.E8.KAPITAL_PENGEMBANGAN | Biaya SDM TIDAK_LANGSUNG dan STAF_PABRIK yang dikapitalisasi **bulan itu** (K-28); bukan saldo. |
| L2.E8.AMORT_PENGEMBANGAN | Amortisasi bulan itu (K-28) atas kapitalisasi sejak Januari 2027, termasuk kapitalisasi bulan itu; amortisasi saldo pembuka nol karena sisa masanya kosong. |
| L2.E8.SALDO_PENGEMBANGAN | **Saldo** aset pengembangan (K-28), termasuk saldo pembuka 60 juta yang tidak berkurang. |
| L2.E8.UPAH_VARIABEL | Upah harian (K-52); **tidak** termasuk gaji bulanan, lembur, THR, bonus, dan BPJS; engine tanpa biaya shift. |
| L2.E8.OVH_GERAK | Overhead mengikuti kegiatan per lingkup (K-29a), jumlah bagian bertarif pool 4, 5, dan 7; **tidak** termasuk bagian dasar pool. |
| L2.E8.FAKTOR_SERAP | Faktor serap (K-31) = utilisasi peran penentu ÷ 0,90, paling besar 1. |
| L2.E8.IDLE | Beban kapasitas menganggur (K-31) = bagian tetap sepuluh pool (bagian dasar) yang tidak terserap; **tidak** termasuk bagian mengikuti kegiatan dan beban tenaga menganggur. |
| L2.E8.OVH_PRODUK | Overhead per lingkup (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk beban kapasitas menganggur, upah langsung, dan amortisasi pengembangan. |
| L2.E8.UPAH_PRODUK | Upah langsung per lingkup (K-33) = biaya SDM LANGSUNG (gaji, lembur, upah harian, THR, bonus, BPJS) × porsi terserap × porsi jam orang lingkup; **tidak** termasuk beban tenaga menganggur. |
| L2.E8.BENCH | Beban tenaga menganggur (K-33) = biaya SDM LANGSUNG × (1 − porsi terserap); satu angka untuk semua peran. |
| L2.E8.HPP | Beban pokok per lingkup (K-37) = material + upah langsung + biaya dinas + subkontraktor + biaya langsung lain + overhead; **tidak** termasuk beban kapasitas menganggur, beban tenaga menganggur, dan amortisasi pengembangan. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat**: biaya SDM dan penyusutan dicatat di akun SDM dan penyusutan, bukan di akun beban pokok, dan beban kapasitas menganggur serta beban tenaga menganggur dicatat lagi di akunnya sendiri walau isinya sudah ada di akun sifat. Nilai material yang dipakai dicatat di akun K8_HPP, dan biaya SDM yang dikapitalisasi dikurangkan lewat akun KAPITALISASI_BIAYA (akun SDM-nya sendiri tetap penuh). Karena itu jumlah semua akun laba rugi TB = −(laba bersih kumulatif) + saldo akun IDLE + saldo akun K8_BENCH; laba rugi laporan dihitung dari K-100, bukan dari jumlah akun. Paket ini satu engine; tidak ada eliminasi.

| Akun | Isi (arus bulanan yang dijumlah) |
|---|---|
| K8_PDPT_JASA | pendapatan **kotor** semua lingkup dan lokasi (K-13), sebelum potongan KPI; kredit |
| POTONGAN | diskon kontrak (K-14); nol di masukan ini |
| K8_POT_SLA | potongan KPI (K-14); debit |
| K8_PDPT_ULANG | pendapatan penagihan ulang biaya dinas (K-15); kredit |
| JUAL_KHUSUS | beban penjualan khusus engine (K-18), tanpa komisi |
| K8_DINAS, K8_SUBKON, K8_LAIN | biaya dinas bruto (K-26); subkontraktor; biaya langsung lain (K-27) |
| K8_HPP | nilai material yang dipakai saja: biaya material semua lingkup dan kedua material (K-25); **tidak** memuat upah, biaya dinas, overhead, dan unsur beban pokok lain; debit |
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
| CKPN_BEBAN | beban (pemulihan) kerugian piutang (K-90); arus Januari kredit |
| KIRIM, KOMISI, LISTING | nol (K-40, K-41, K-43) |
| PROMOSI | K-42 |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PROFESIONAL, GA_TI, GA_BANK | beban umum tunai yang diisi (K-45), kedua departemen dijumlah; tujuh akun GA lain nol |
| JASA_MANAJEMEN | alokasi biaya bersama (K-45) |
| AMORT_PREPAID | K-65 |
| PENY, PENY_ROU | penyusutan aset tetap dan aset hak guna, semua tujuan (K-62, K-64); tanpa amortisasi pengembangan |
| BUNGA_BANK, BUNGA_SEWA | bunga kedua fasilitas (K-70, K-71); bunga sewa (K-64) |
| PDPT_BUNGA | input bulanan; kredit |
| LAIN_LAIN | input lain-lain (K-100); kredit |
| LABA_JUAL_ASET | laba (rugi) pelepasan aset tetap (K-63); di masukan ini laba di Maret, jadi **kredit** |
| PROVISI_BEBAN | K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | K-83, K-85 (beban = debit); arus pajak kini Februari kredit |
| PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | nol |
| ELIMINASI, MAP | tidak muncul di TB paket ini; beban pokok tersebar di akun K8_HPP, K8_DINAS, K8_SUBKON, K8_LAIN, K8_OVH_*, SDM, dan penyusutan |
| PPN_MASUK | akun aset tanpa saldo sendiri: jumlah PPN masukan sejak Januari (K-81); debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| PPH25 | akun aset tanpa saldo sendiri: jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29); debit |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| K8_ASET_KONTRAK, K8_LIAB_MUKA | saldo aset kontrak semua lokasi (K-19); liabilitas kontrak nol di akhir tiap bulan |
| K8_PERS_HABIS, K8_UM_DINAS | saldo kedua material (K-25); saldo uang muka dinas (K-26) |
| UTANG_GAJI | − utang gaji kelima kelompok, **termasuk** LANGSUNG (K-56) |
| K18_ASET_PENGEMBANGAN | saldo aset pengembangan (K-28) |
| SALDO_LABA | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| akun neraca lain | saldo neraca pos itu (aset debit, liabilitas dan ekuitas kredit): KAS, PIUTANG (bruto), CKPN (kredit), UM_BELI, PREPAID, ASET_TETAP, AKUM (kredit), ADP, ROU, ASET_PAJAK_TANGGUHAN (bertanda; kredit di Maret), UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI, UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI (bertanda; debit di Maret) |
| UM_JUAL, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, UTANG_PPH_FINAL | nol |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo engine:** jam alat tersedia, utilisasi alat, dan cek kapasitas alat; jam menganggur per peran, utilisasi tertagih dan utilisasi total per peran, nama peran penentu, cek kapasitas jam orang, kebutuhan orang per peran, cek pembagian orang per peran; tarif bersih, biaya, upah, dan margin per satuan ditagih, markup atas biaya tenaga, rasio biaya karyawan; bagian variabel beban pokok; cek mutasi persediaan dan cek alokasi.

**Memo lapis khusus:** nilai kontrak bulanan (luas × tarif, tanpa pekerjaan tambahan); nilai potongan KPI dalam rupiah (menjadi persen, lalu dibukukan di potongan KPI engine, K-14); tugas pemeliharaan terjadwal dan kepatuhannya (nol di bulan BP); penyusutan, biaya orang, biaya, pendapatan, dan margin per lokasi (K-38); material per m² (pembilangnya memuat material pekerjaan tambahan, pembaginya hanya luas); biaya order tanpa tagihan; margin per order tambahan; serta penjumlah ulang pendapatan kontrak dan tambahan, beban tim lokasi (tanpa beban tenaga menganggur), beban material, subkontraktor, dan penyusutan peralatan (bagian yang teralokasi), persediaan, dan piutang. Cek jumlah margin lokasi terhadap laba kotor wajar tidak nol (K-38).
Input (memo saja, tidak memengaruhi laporan): L3.OPS53.ASET_DILAYANI, L3.OPS53.TUGAS_PER_ASET.

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai: jam tertagih dan jam dibayar, pendapatan, pemakaian bahan, biaya SDM langsung menurut buku besar, upah per lingkup menurut kartu biaya, jam orang per lokasi, tugas pemeliharaan selesai, order tambahan selesai, dan stok material menurut kartu.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E8.JAM_TERTAGIH_AKTUAL, L2.E8.JAM_DIBAYAR_AKTUAL, L2.E8.PDPT_GL, L2.E8.PAKAI_GL, L2.E8.BIAYA_SDM_GL, L2.E8.UPAH_KARTU, L3.OPS53.JAM_ORANG_AKTUAL, L3.OPS53.PPM_SELESAI_AKTUAL, L3.OPS53.ORDER_SELESAI_AKTUAL, L3.OPS53.STOK_MATERIAL_AKTUAL, dan pembanding biaya layanan di K-36.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E8` mengisi dimensi engine dan menggantikan daftar di catatan baris DIMENSI lapis khusus. Anggota engine tidak punya atribut.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| lingkup `p` | E8 | `kebersihan`, `keamanan`, `mekanikal elektrikal`, `taman`, `pest control`, `pekerjaan tambahan` | K-12 sampai K-38; nama `pekerjaan tambahan` dirujuk rumus, wajib persis |
| lokasi `c` | E8 | `lokasi gedung perkantoran`, `lokasi pabrik`, `lokasi kawasan komersial` | dipakai bersama lapis umum; K-12 sampai K-19, K-38, K-80, K-90 |
| peran `r` | E8 | `petugas kebersihan`, `petugas keamanan`, `teknisi mekanikal elektrikal`, `petugas taman dan pest control` | K-10, K-20, K-21 |
| peralatan `s` | E8 | `mesin poles dan peralatan kebersihan`, `genset portabel dan peralatan teknik`, `kendaraan operasional lokasi` | K-11, K-22 |
| material `m` | E8 | `bahan kimia kebersihan`, `material dan suku cadang` | K-23 sampai K-25 |
| pool `g` | E8 | `upah tidak langsung`, `gaji staf penyelia`, `penyusutan peralatan layanan`, `pemeliharaan dan kalibrasi peralatan`, `kendaraan operasional`, `akreditasi dan lisensi layanan`, `utilitas operasi`, `asuransi operasi dan tanggung gugat`, `pelatihan dan sertifikasi personel`, `pemeliharaan fasilitas operasi` (**wajib sepuluh, berurutan** seperti tabel K-29) | K-29 sampai K-32; nama `penyusutan peralatan layanan` dirujuk rumus |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | K-50; dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan`, `SDM dan umum` | K-45 |
| aset `a` | L1 | `peralatan layanan lama`, `kendaraan operasi`, `peralatan layanan baru` (ketiganya `PABRIK`; yang terakhir belanja Jan dan Feb, siap Februari), `kendaraan pemasaran` (`JUAL`; dilepas Maret), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `gudang dan mes operasi`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E8.JASA, L2.E8.KANAL, L2.E8.PERAN, L2.E8.SUMBER_DAYA, L2.E8.BAHAN, L2.E8.POOL (lewat `anggota.csv` lingkup E8); L3.OPS53.JASA, L3.OPS53.KANAL, L3.OPS53.PERAN, L3.OPS53.PERALATAN, L3.OPS53.BAHAN (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS.

Hal yang berlaku untuk tabel di atas:
- Di `isian.csv`, periode `*` berarti semua bulan; indeks dua dimensi ditulis `p=...|c=...`.
- Kelima belas pasangan lingkup kontrak × lokasi punya luas, dan ketiga lokasi punya order tambahan. Yang kosong (nol): luas pekerjaan tambahan; order kelima lingkup kontrak; jam pos kosong dan potongan per jam di luar tiga pasangan K-14; aset dan tugas untuk kebersihan, taman, dan pekerjaan tambahan; order tanpa tagihan di pabrik; pasangan lingkup × peran, × peralatan, dan × material di luar yang diisi.
- `lokasi pabrik` (lokasi pelanggan) tidak ada hubungannya dengan tujuan `PABRIK` atau kelompok `STAF_PABRIK` (operasi layanan). `kendaraan operasional lokasi` (peralatan `s`), `kendaraan operasional` (pool `g`), dan `kendaraan operasi` (aset `a`) juga tiga hal terpisah.
- Isian teks lain: status `BP`; tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas (`YYYY-MM`); mulai sewa. Tujuan aset, tujuan sewa, dan jenis fasilitas tertulis di `anggota.csv` **dan** `isian.csv` dengan nilai yang sama.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol): produktivitas m² (K-20; kosong untuk pasangan yang tidak relevan dan pekerjaan tambahan, jadi bagian kontraknya nol), pendapatan kotor − diskon per lingkup × lokasi (K-14), jam tersedia reguler per peran dan jumlah jam kapasitas (K-21), stok lalu + jumlah dibeli (K-25), jumlah basis bagian mengikuti kegiatan (K-29a), jumlah basis tiap pool (K-32; bila nol, isi pool masuk beban menganggur), unit ditagih lingkup (K-38), unit dikerjakan lingkup (K-15), sisa masa saldo pembuka aset pengembangan (K-28), dan pembagi semua memo. Pada masukan ini semuanya tidak nol, kecuali produktivitas yang kosong itu, sisa masa yang kosong itu, dan tugas terjadwal (pembagi memo kepatuhan pemeliharaan) untuk kebersihan, taman, dan pekerjaan tambahan.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan): utilisasi kapasitas normal (K-31), jumlah jam orang semua lingkup (K-33), hari kalender, umur aset, masa sewa, dan masa amortisasi aset pengembangan yang diisi nol (K-28). Pada masukan ini semuanya tidak nol.
