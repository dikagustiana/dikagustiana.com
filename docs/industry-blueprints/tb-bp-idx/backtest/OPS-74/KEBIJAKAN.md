# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-74 (perusahaan perangkat lunak: langganan dan lisensi, ditambah jasa implementasi)

Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus OPS-74.
- **E10 (langganan):** paket langganan perusahaan dan usaha kecil, tarif transaksi berjenjang, kompensasi tarif, lisensi perpetual dan pemeliharaan, perangkat bundel, aktivasi, prabayar sebagian, pungutan regulator, kapitalisasi perangkat lunak, dan pool layanan bertarif.
- **E8 (implementasi):** paket implementasi modul dan dukungan berbayar per jam; tiga peran, lingkungan uji, bahan dalam USD, perjalanan dinas ditagih ulang, subkontraktor, uang muka kontrak, dan kapitalisasi aset pengembangan. Sebagian paket implementasi dijual ke E10 (penjualan internal).
Pembaca: penyusun skenario dan KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, `POS-SALDO.csv`, `AKUN-TB.csv`, dan BP-SKEMA §1–§3. Masukan (`masukan/`) sudah ada dan tidak boleh diubah.

Dokumen ini menjelaskan cara templat **dimaksudkan** menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N mengikuti kebijakan lapis umum yang sudah teruji di back test PRD-03. Kebijakan yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya; untuk nomor bertanda itu, jangan menyalin hitungan paket lain tanpa membaca ulang. Bagian B sampai E khusus kedua engine dan OPS-74, dengan subjudul per engine (E8: K-10 sampai K-37; E10: K-210 sampai K-237) dan aliran antar-engine di E.3 (K-240 sampai K-243). Kata "kanal" di lapis umum berarti salah satu dari enam kanal paket (K-240).

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, dan persen ditulis sebagai pecahan. Satuan volume:
- E10: pelanggan, transaksi per pelanggan (pemakaian), lisensi, dan unit perangkat;
- E8: paket implementasi (lini implementasi) dan jam dukungan (lini dukungan); bahan dalam lisensi;
- jam untuk jam orang, jam alat, jam tenaga, dan jam server.

Pelanggan, unit, dan jam boleh pecahan. Tidak ada pembulatan di langkah antara: hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Harga, tarif, harga bahan, dan biaya per satuan adalah harga **tanpa PPN**.

**K-02† Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka harus seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, akrual, utang gaji, aset kontrak E8, uang muka dinas, pendapatan belum ditagih E10, utang pungutan, dan seterusnya). Saldo pembuka pos itu hanya dari `saldo_awal.csv`; yang tidak diisi dianggap nol.

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05 Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan (mis. Minggu).
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan uji berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians biaya layanan E8 (K-36), varians beban pokok E10 (K-236), dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Jadi kenaikan upah yang diisi di Januari sudah berlaku penuh di Januari. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: semua beban umum dasar (K-45), promosi dasar (K-42), dasar pool tunai dan tarif pool E8 (K-29, K-29a), biaya perjalanan dinas dan subkontraktor E8 (K-26, K-27), dasar pool tunai dan tarif pool E10 (K-231, K-232), dan biaya per tiket dukungan E10 (K-229).
- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam pekerja harian (K-52).
- Tidak diindeks (nilai nominal bulan itu):
  - E8: tarif per unit, harga bahan, biaya langsung lain, beban penjualan khusus, dan uang muka kontrak diterima;
  - E10: harga paket, tarif jenjang, kompensasi, harga lisensi, harga perangkat ditagih dan harga jual berdiri sendiri, biaya aktivasi, komisi per pelanggan, harga beli dan biaya pasang perangkat, **harga biaya per pemakaian** (K-229), biaya pasokan per satuan, dan provisi kontrak merugi;
  - ongkos kirim, listing, sewa, angsuran, dan pos lain yang diisi per bulan.
Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Skenario dasar: semua input skenario kosong. Bila diisi, faktor (1 + persen skenario) dikalikan ke:
- SKEN_VOL: unit ditagih E8 (bukan unit tanpa tagihan, K-12), pelanggan baru E10 (K-211), dan lisensi baru E10 (K-215). Volume terdistribusi E10 (K-229a) **tidak** ikut;
- SKEN_HARGA: tarif E8 (K-13), harga paket dan tarif jenjang E10 (K-212, K-213), dan harga lisensi (K-215). Kompensasi, harga perangkat, dan aktivasi tidak ikut;
- SKEN_BAHAN: harga bahan E8 (K-24), harga beli dan biaya pasang perangkat E10 (K-228), dan harga biaya per pemakaian E10 (K-229);
- SKEN_ENERGI: pool utilitas operasi E8 bagian dasar dan bagian bertarif (K-29, K-29a), dan pool pusat data E10 bagian dasar dan bagian bertarif (K-231, K-232);
- SKEN_UPAH: dasar upah bulanan dan upah harian (K-51, K-52).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Harga USD (bahan E8, K-24; perangkat gerbang E10, K-228) dikonversi dengan kurs bulan itu. Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; pada skenario dasar seluruhnya kosong.
Input: L1.1.KURS, L3.OPS74.HARGA_USD_E8 (mengisi L2.E8.HARGA_USD), L3.OPS74.HARGA_USD_E10 (mengisi L2.E10.HARGA_USD), L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Kanal, volume, dan pendapatan

Paket ini memakai dua engine dalam satu entitas perangkat lunak:
- **Engine implementasi (E8)**, jasa berbasis jam orang: paket implementasi modul dan dukungan berbayar per jam. Kanalnya `implementasi dan kustomisasi` dan `dukungan berbayar berbasis jam`. Nomor kebijakannya K-10 sampai K-37.
- **Engine langganan (E10)**, langganan dan lisensi: paket langganan perusahaan, paket langganan usaha kecil dan menengah, dan lisensi perpetual dengan pemeliharaan. Kanalnya `langganan perusahaan`, `langganan usaha kecil dan menengah`, `lisensi perpetual`, dan `pemeliharaan dan dukungan berulang`. Nomor kebijakannya K-210 sampai K-237.

Aliran antar keduanya (penjualan internal, biaya bersama, eliminasi, dan lingkup kanal) ada di K-240 sampai K-243. Lapis umum memakai keenam kanal sekaligus (K-240). Kalimat "per kanal" di bagian engine hanya berlaku untuk kanal milik engine itu; kanal milik engine lain bernilai nol di engine ini walaupun isiannya diisi.

### B.1 Engine implementasi (E8)

Satuan layanan E8 berbeda per lini jasa `p`:
- lini `implementasi dan kustomisasi`: **paket implementasi** (satu paket modul untuk satu pelanggan);
- lini `dukungan berbayar berbasis jam`: **jam dukungan** yang ditagih.

Hitungan volume dan pendapatan per lini jasa `p` dan kanal `c`; hitungan jam per peran `r`; hitungan alat per sumber daya berkapasitas `s` (lingkungan uji). Di masukan ini lini implementasi hanya diisi di kanal `implementasi dan kustomisasi` dan lini dukungan hanya di kanal `dukungan berbayar berbasis jam`. Orang, unit, dan jam boleh pecahan; tidak ada pembulatan.

**K-10 Tenaga langsung per peran dan jam tersedia.** Per peran:
- Orang bulanan peran = jumlah orang kelompok LANGSUNG (K-50) × porsi peran. Di masukan ini porsi ketiga peran berjumlah 0,45. Sisanya (55% orang LANGSUNG) adalah tenaga teknologi E10 dan tidak masuk peran mana pun; selisih ini hanya memunculkan cek (memo) dan **tidak** mengubah hitungan.
- Pekerja harian peran diisi langsung (orang).
- Hari hadir per orang = hari kerja bulan itu (K-05) − hari tidak hadir per orang peran itu.
- Jam tersedia reguler = (orang bulanan peran + pekerja harian peran) × jam kerja per orang per hari × hari hadir per orang.
- Jam kapasitas = jam tersedia reguler + jam lembur terencana peran itu. Jam lembur **hanya menambah kapasitas**; biaya lembur dihitung lewat persen lembur di K-51 dan tidak bergantung pada jam ini.
- Jam pekerja harian = pekerja harian peran × jam kerja per orang per hari × hari hadir per orang. Angka ini dasar upah harian (K-52).

Input: L3.OPS74.PORSI_PERAN_E8 (mengisi L2.E8.PORSI_PERAN), L3.OPS74.HC_HARIAN_R_E8 (mengisi L2.E8.HC_HARIAN_R), L3.OPS74.JAM_SHIFT_E8 (mengisi L2.E8.JAM_SHIFT), L3.OPS74.HARI_ABSEN_E8 (mengisi L2.E8.HARI_ABSEN), L3.OPS74.JAM_LEMBUR_E8 (mengisi L2.E8.JAM_LEMBUR), L1.1.HARI_LIBUR. Jangan mengisi kelima baris L2 itu.

**K-11 Lingkungan uji (sumber daya berkapasitas).** Per sumber daya: jam alat tersedia = jumlah unit × jam operasi per unit per hari × hari kerja bulan itu × (1 − porsi waktu henti). Jam alat tersedia **tidak membatasi volume dan tidak menimbulkan biaya**; ia hanya dipakai utilisasi alat dan cek kapasitas alat (memo). Jam alat yang dibutuhkan per lini jasa dihitung di K-22 dan menjadi dasar alokasi pool.
Input: L3.OPS74.UNIT_ALAT_E8 (mengisi L2.E8.UNIT_ALAT), L3.OPS74.JAM_OPERASI_ALAT_E8 (mengisi L2.E8.JAM_OPERASI_ALAT), L3.OPS74.HENTI_ALAT_PCT_E8 (mengisi L2.E8.HENTI_ALAT_PCT). Jangan mengisi ketiga baris L2 itu.

**K-11a Shift tambahan.** Kedua engine **tidak punya** blok shift: tidak ada shift dasar, shift cadangan, biaya shift, atau pembulatan ke atas. Jam dibutuhkan yang melebihi jam kapasitas tidak dibatasi dan tidak menimbulkan biaya tambahan; ia hanya memunculkan cek kapasitas (memo).

**K-12 Volume.** Per lini jasa × kanal:
1. Permintaan diisi langsung dalam satuan lini (paket atau jam).
2. Volume dilayani dan ditagih = permintaan − permintaan ditolak karena kapasitas.
3. Volume setelah skenario (**unit ditagih**) = butir 2 × (1 + skenario volume). Inilah "unit terjual" lapis umum (per kanal: jumlah atas lini).
4. Volume dikerjakan tanpa tagihan diisi langsung dan **tidak** terkena skenario volume.

Per lini jasa (jumlah atas kanal):
- unit ditagih = jumlah butir 3;
- unit tanpa tagihan = jumlah butir 4;
- **unit dikerjakan** = unit ditagih + unit tanpa tagihan.

Pendapatan memakai unit ditagih. Jam, bahan, perjalanan dinas, dan subkontraktor memakai unit dikerjakan. Volume tidak dibatasi kapasitas orang atau alat.
Input: L3.OPS74.PERMINTAAN_E8 (mengisi L2.E8.PERMINTAAN), L3.OPS74.TOLAK_UNIT_E8 (mengisi L2.E8.TOLAK_UNIT), L3.OPS74.VOL_TAK_TAGIH_E8 (mengisi L2.E8.VOL_TAK_TAGIH). Jangan mengisi ketiga baris L2 itu.

**K-13 Tarif dan pendapatan kotor.** Pendapatan diakui pada bulan pekerjaan dikerjakan. Per lini jasa × kanal:
- Tarif setelah skenario = tarif per unit × (1 + skenario harga). Tidak diindeks.
- Pendapatan kotor = unit ditagih (K-12 butir 3) × tarif setelah skenario.

Input: L3.OPS74.HARGA_E8 (mengisi L2.E8.HARGA; jangan mengisi L2.E8.HARGA).

**K-14 Diskon kontrak dan potongan SLA.** Per lini jasa × kanal:
- Diskon kontrak = pendapatan kotor × persen diskon kontrak.
- Potongan SLA dan KPI = (pendapatan kotor − diskon kontrak) × persen potongan. Potongan ini dihitung **setelah** diskon kontrak.

Keduanya mengurangi pendapatan.
Input: L3.OPS74.DISKON_PCT_E8 (mengisi L2.E8.DISKON_PCT), L3.OPS74.POTONGAN_SLA_PCT_E8 (mengisi L2.E8.POTONGAN_SLA_PCT). Jangan mengisi kedua baris L2 itu.

**K-15 Pendapatan penagihan ulang biaya perjalanan.** Per lini jasa = biaya perjalanan dinas lini itu (K-26, sudah diindeks) × porsi biaya perjalanan yang ditagihkan ulang × (unit ditagih ÷ unit dikerjakan lini itu, K-12). Jadi hanya perjalanan untuk pekerjaan yang **ditagih** yang ditagihkan ulang; perjalanan untuk unit tanpa tagihan tidak. Bila unit dikerjakan nol, pos ini nol. Di masukan ini hanya lini implementasi yang menagih ulang (60%), dan faktor itu di bawah 1 di ketiga bulan (Januari 45 ÷ 47). Ketentuannya:
- diakui pada bulan yang sama dan dianggap **diterima tunai** bulan itu, sehingga tidak menimbulkan piutang dan tidak ikut aset kontrak;
- seluruhnya kena PPN keluaran tanpa porsi kena PPN kanal (K-80);
- bukan bagian pendapatan neto per kanal, bukan dasar komisi lapis umum (K-41), dan tidak ikut penjualan internal (K-242);
- tidak mengurangi biaya perjalanan dinas di beban pokok, yang tetap memuat perjalanan untuk unit tanpa tagihan.

Pendapatan ini masuk pendapatan bersih laporan sebagai pendapatan sampingan (K-242).
Input: L3.OPS74.TAGIH_DINAS_PCT_E8 (mengisi L2.E8.TAGIH_DINAS_PCT; jangan mengisi L2.E8.TAGIH_DINAS_PCT).

**K-16 Pendapatan neto E8.** Pendapatan neto per lini jasa × kanal = pendapatan kotor − diskon kontrak − potongan SLA. Pendapatan neto per kanal (jumlah atas lini) dipakai sebagai:
- dasar komisi lapis umum (K-41);
- dasar penjualan internal (K-242);
- dasar aset kontrak dan pengakuan dari uang muka (K-19).

Pendapatan neto bukan dasar piutang dan bukan dasar PPN: piutang memakai dasar tagihan, dan PPN memakai dasar tagihan ditambah uang muka kontrak diterima (K-19). Pendapatan bersih di laporan dibentuk di K-242.

**K-17 Isian E8 yang tidak dipakai.** Harga beli bahan dalam rupiah kosong; harga bahan seluruhnya dari harga USD (K-24).
Input: L3.OPS74.HARGA_LOKAL_E8 (mengisi L2.E8.HARGA_LOKAL; kosong; jangan mengisi L2.E8.HARGA_LOKAL).

**K-18 Beban penjualan khusus E8.** Nominal rupiah per kanal per bulan, diisi langsung dan tidak diindeks. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L3.OPS74.BEBAN_JUAL_LAIN_E8 (mengisi L2.E8.BEBAN_JUAL_LAIN; jangan mengisi L2.E8.BEBAN_JUAL_LAIN).

**K-19 Aset kontrak, uang muka kontrak, dan dasar tagihan.** Per kanal, berurutan:
1. **Aset kontrak (pekerjaan selesai belum ditagih)**, saldo akhir = pendapatan neto kanal bulan itu (K-16) × hari pekerjaan selesai belum ditagih ÷ hari kalender. Saldo dihitung ulang tiap bulan.
2. **Uang muka kontrak diterima** diisi per bulan (nominal). Uang itu diterima tunai pada bulan diisi dan menambah liabilitas kontrak sebesar nominalnya. Isiannya **tanpa PPN**; PPN-nya terutang pada bulan diterima (butir 6) dan ditagih di atas nominal itu.
3. **Pendapatan diakui dari uang muka** = yang **lebih kecil** antara (saldo liabilitas kontrak akhir bulan lalu + uang muka diterima bulan itu) dan pendapatan neto kanal bulan itu.
4. **Liabilitas kontrak**, saldo akhir = saldo bulan lalu + uang muka diterima − pendapatan diakui dari uang muka.
5. **Dasar tagihan** = pendapatan neto kanal − (aset kontrak akhir − aset kontrak akhir bulan lalu) − pendapatan diakui dari uang muka. Angka ini boleh negatif dan tidak dibatasi nol.
6. **Dasar PPN keluaran** = (dasar tagihan (butir 5) + uang muka kontrak diterima bulan itu (butir 2)) × (1 − porsi penjualan internal kanal itu, K-242). Angka ini belum dikali porsi kena PPN (K-80).
7. **Dasar piutang** = dasar tagihan (butir 5) × (1 − porsi penjualan internal kanal itu), **tanpa** uang muka diterima, karena uang muka masuk tunai (K-90).

Akibatnya:
- PPN atas uang muka dipungut sekali, saat uangnya diterima. Saat uang muka itu diakui sebagai pendapatan tidak ada PPN lagi dan tidak timbul piutang, karena bagian itu sudah dikurangkan dari dasar tagihan;
- porsi internal juga mengurangi uang muka di dasar PPN: di kanal `implementasi dan kustomisasi` hanya 80% uang muka diterima yang masuk dasar PPN, walaupun seluruh uang mukanya diterima tunai dan masuk liabilitas kontrak;
- aset kontrak dan liabilitas kontrak dihitung dari pendapatan neto **sebelum** porsi internal.

**Saldo pembuka uang muka kontrak** (400 juta di kanal `implementasi dan kustomisasi`) dianggap **sudah dipungut PPN-nya sebelum horizon**: ia tidak masuk dasar PPN keluaran di bulan mana pun, juga tidak saat diakui sebagai pendapatan. Di masukan ini uang muka diterima hanya di kanal itu: 600 juta di Januari dan 450 juta di Maret.

Aset kontrak masuk "aset operasi lain engine" (K-95); liabilitas kontrak masuk "liabilitas operasi lain engine" (K-96). Uang muka kontrak di sini terpisah dari uang muka pelanggan lapis umum (K-93).
Input: L3.OPS74.HARI_BELUM_TAGIH_E8 (mengisi L2.E8.HARI_BELUM_TAGIH), L3.OPS74.UM_KONTRAK_TERIMA_E8 (mengisi L2.E8.UM_KONTRAK_TERIMA). Jangan mengisi kedua baris L2 itu.
Saldo awal: L2.E8.ASET_BELUM_TAGIH dan L2.E8.PDPT_MUKA per kanal.

### B.2 Engine langganan (E10)

Objek biaya E10 adalah **paket** `o`; setiap pendapatan dihitung per pasangan paket dan kanal `(o, c)`. Ada tiga paket:
- `paket langganan perusahaan` di kanal `langganan perusahaan`;
- `paket langganan usaha kecil dan menengah` di kanal `langganan usaha kecil dan menengah`;
- `paket lisensi perpetual dengan pemeliharaan` di dua kanal: `lisensi perpetual` (lisensi baru) dan `pemeliharaan dan dukungan berulang` (basis terpasang dan pelanggan pemeliharaan).

Pasangan paket dan kanal yang tidak diisi bernilai nol. Satuan volume E10 adalah **pelanggan**, kecuali pemakaian (transaksi per pelanggan), lisensi, dan perangkat (unit). Pelanggan boleh pecahan. Angka E10 yang diindeks inflasi hanya biaya dukungan (K-229) dan pool tunai (K-231, K-232).

**K-210 Mode tagih per paket.** Porsi prabayar paket menentukan cara tagih pendapatan berulang:
- porsi 1: prabayar penuh, seluruh pendapatan berulang diakui dari saldo diterima di muka (K-220);
- porsi kosong: pascabayar, ditagih sesudah dipakai (K-221);
- porsi di antara 0 dan 1: pendapatan berulang dibagi menurut porsi itu.

Di masukan ini paket perusahaan berporsi 0,4, paket usaha kecil dan menengah 0,5, dan paket lisensi kosong. Pendapatan lisensi, pemeliharaan, perangkat, dan aktivasi **bukan** pendapatan berulang; mode tagih tidak berlaku untuknya (K-222).
Input: L3.OPS74.PORSI_PRABAYAR_E10 (mengisi L2.E10.PORSI_PRABAYAR; jangan mengisi L2.E10.PORSI_PRABAYAR).

**K-211 Pelanggan.** Per paket dan kanal, berurutan:
1. Pelanggan baru setelah skenario = pelanggan baru × (1 + skenario volume).
2. Pelanggan berhenti = pelanggan akhir bulan lalu × tingkat berhenti paket itu. Tingkat berhenti tidak dikenakan pada pelanggan baru bulan itu.
3. Pelanggan akhir = pelanggan akhir bulan lalu + pelanggan baru setelah skenario − pelanggan berhenti.
4. Pelanggan ditagih = pelanggan akhir bulan lalu − pelanggan berhenti + pelanggan baru setelah skenario × porsi bulan pelanggan baru ditagih.
5. Pelanggan ditagih per paket = jumlah butir 4 atas kanal.

Pelanggan ditagih adalah dasar pendapatan paket tetap, pemakaian, kredit SLA, biaya per pemakaian, dukungan, beban kapasitas, dan pool. Pelanggan baru setelah skenario adalah dasar perangkat bundel dan kebutuhan perangkat (K-215a, K-228), aktivasi (K-215b), dan komisi dikapitalisasi (K-223). Pelanggan akhir bulan lalu adalah dasar komisi perpanjangan (K-223).

Paket lisensi punya pelanggan pemeliharaan di kanal `pemeliharaan dan dukungan berulang` (saldo awal, tanpa pelanggan baru). Pelanggan itu **tidak** menghasilkan pendapatan paket tetap (harga paket kosong), tetapi ikut biaya per pemakaian, dukungan, beban kapasitas, dan basis pool. Pendapatan pemeliharaan tidak memakai pelanggan ini (K-215).
Input: L3.OPS74.PEL_BARU_E10 (mengisi L2.E10.PEL_BARU), L3.OPS74.CHURN_PCT_E10 (mengisi L2.E10.CHURN_PCT), L3.OPS74.PORSI_AKTIF_BARU_E10 (mengisi L2.E10.PORSI_AKTIF_BARU). Jangan mengisi ketiga baris L2 itu.
Saldo awal: L2.E10.PEL_AKHIR per paket dan kanal.

**K-212 Pendapatan paket tetap.**
- Harga paket setelah skenario = harga paket per pelanggan per bulan × (1 + skenario harga). Tidak diindeks.
- Pendapatan paket tetap = pelanggan ditagih (K-211 butir 4) × harga paket setelah skenario.

Input: L3.OPS74.ARPU_E10 (mengisi L2.E10.ARPU; jangan mengisi L2.E10.ARPU).
Saldo awal: L2.E10.ARPU_BP (harga paket Desember 2026; hanya dipakai pos memo ARR, bagian O).

**K-213 Pendapatan pemakaian berjenjang (transaksi).** Per paket dan kanal:
1. Untuk setiap jenjang `t`, satuan di jenjang itu = pemakaian per pelanggan, dibatasi batas atas jenjang, dikurangi batas bawah jenjang; bila hasilnya negatif dipakai nol. Batas atas yang kosong berarti tanpa batas, jadi pada jenjang itu dipakai pemakaian per pelanggan penuh sebelum dikurangi batas bawah.
2. Tagihan pemakaian per pelanggan = jumlah atas jenjang dari (satuan di jenjang × tarif jenjang), lalu × (1 + skenario harga). Tidak diindeks.
3. Pendapatan pemakaian = pelanggan ditagih × tagihan pemakaian per pelanggan.
4. Volume tertagih = pelanggan ditagih × pemakaian per pelanggan. Volume ini tidak dibatasi jenjang dan menjadi dasar kompensasi tarif (K-214a) dan pos memo susut (K-229a).

Contoh: pemakaian 1.400 transaksi, jenjang dasar 0–1.000 bertarif 25, dan jenjang tambahan mulai 1.000 tanpa batas atas bertarif 15. Tagihan per pelanggan = 25 × 1.000 + 15 × 400 = 31.000.
Input: L3.OPS74.VOL_PEL_E10 (mengisi L2.E10.VOL_PEL), L3.OPS74.BATAS_BAWAH_E10 (mengisi L2.E10.BATAS_BAWAH), L3.OPS74.BATAS_ATAS_E10 (mengisi L2.E10.BATAS_ATAS), L3.OPS74.TARIF_JENJANG_E10 (mengisi L2.E10.TARIF_JENJANG). Jangan mengisi keempat baris L2 itu.

**K-214 Diskon dan kredit SLA.** Per paket dan kanal:
- Diskon dan promo = (pendapatan paket tetap + pendapatan pemakaian) × persen diskon.
- Kredit SLA = menit henti di atas target × tarif kredit per menit per pelanggan × pelanggan ditagih. Menit henti di atas target = menit henti paket itu − menit target SLA; bila negatif dipakai nol. Di masukan ini kredit hanya timbul di paket perusahaan bulan Februari.

Keduanya mengurangi pendapatan neto dan pendapatan berulang (K-216). Keduanya **tidak** dihitung atas kompensasi, lisensi, pemeliharaan, perangkat, atau aktivasi, dan tidak menimbulkan kas tersendiri.
Input: L3.OPS74.DISKON_PCT_E10 (mengisi L2.E10.DISKON_PCT), L3.OPS74.MENIT_HENTI_E10 (mengisi L2.E10.MENIT_HENTI), L3.OPS74.MENIT_TARGET_E10 (mengisi L2.E10.MENIT_TARGET), L3.OPS74.TARIF_KREDIT_E10 (mengisi L2.E10.TARIF_KREDIT). Jangan mengisi keempat baris L2 itu.

**K-214a Kompensasi tarif (subsidi program digitalisasi).** Kompensasi = volume tertagih (K-213 butir 4) × kompensasi per satuan. Di masukan ini hanya paket usaha kecil dan menengah. Ketentuannya:
- tidak diindeks dan tidak terkena skenario harga;
- masuk pendapatan kotor (K-216), tetapi tidak dikurangi diskon atau kredit SLA dan **bukan** pendapatan berulang;
- seluruhnya diperlakukan sebagai pendapatan **pascabayar** walaupun paketnya sebagian prabayar (K-221).

Input: L3.OPS74.KOMPENSASI_UNIT_E10 (mengisi L2.E10.KOMPENSASI_UNIT; jangan mengisi L2.E10.KOMPENSASI_UNIT).

**K-215 Lisensi perpetual dan pemeliharaan.** Per paket dan kanal:
1. Lisensi diserahkan = lisensi baru × (1 + skenario volume).
2. Harga lisensi setelah skenario = harga lisensi hasil alokasi pasangan paket dan kanal itu × (1 + skenario harga). Tidak diindeks.
3. Pendapatan lisensi = lisensi diserahkan × harga lisensi setelah skenario. Diakui seluruhnya pada bulan penyerahan.
4. Lisensi terpasang akhir = lisensi terpasang akhir bulan lalu + lisensi diserahkan. Lisensi terpasang tidak dikurangi pelanggan berhenti.
5. Pendapatan pemeliharaan = lisensi terpasang akhir **bulan lalu** × harga lisensi setelah skenario × tarif pemeliharaan tahunan ÷ 12.

Semua hitungan memakai pasangan paket dan kanal yang **sama**. Akibatnya:
- Basis terpasang lama ada di kanal `pemeliharaan dan dukungan berulang` dan menghasilkan pemeliharaan di kanal itu.
- Lisensi baru diserahkan di kanal `lisensi perpetual`. Lisensi itu menambah basis terpasang **kanal lisensi** dan menghasilkan pemeliharaan di kanal lisensi mulai bulan berikutnya. Basis itu tidak dipindah ke kanal pemeliharaan.
- Harga lisensi diisi untuk kedua kanal. Di kanal pemeliharaan harga itu hanya dipakai butir 5, karena tidak ada lisensi baru di sana.

Contoh Februari, kanal lisensi: 4 lisensi Januari × 450 jt × 20% ÷ 12 = 30 jt. Pendapatan lisensi dan pemeliharaan bukan pendapatan berulang. Keduanya tidak terkena diskon, kredit SLA, atau mode tagih, sehingga seluruhnya ditagih pada bulan diakui (K-222).
Input: L3.OPS74.LIS_BARU_E10 (mengisi L2.E10.LIS_BARU), L3.OPS74.HARGA_LISENSI_E10 (mengisi L2.E10.HARGA_LISENSI), L3.OPS74.PORSI_PEMELIHARAAN_E10 (mengisi L2.E10.PORSI_PEMELIHARAAN). Jangan mengisi ketiga baris L2 itu.
Saldo awal: L2.E10.LIS_TERPASANG per paket dan kanal.

**K-215a Perangkat bundel dan aset kontrak bundel.** Pelanggan baru mendapat perangkat: paket perusahaan satu perangkat gerbang, paket usaha kecil dan menengah satu perangkat akses. Sebagian perangkat dijual kepada pelanggan sebagai bagian kontrak berlangganan (porsi dijual); sisanya dipasang dan dimiliki perusahaan (K-228). Per paket, kanal, dan jenis perangkat `v`:
1. Perangkat bundel diserahkan = pelanggan baru setelah skenario × perangkat per pelanggan baru × porsi dijual jenis itu.
2. Harga perangkat hasil alokasi, per paket dan jenis = (harga perangkat ditagih ke pelanggan + imbalan layanan berulang selama komitmen paket itu) × harga jual berdiri sendiri perangkat ÷ (harga jual berdiri sendiri perangkat + harga jual berdiri sendiri layanan berulang paket itu). Harga tidak diindeks dan tidak terkena skenario.
3. Pendapatan perangkat = jumlah atas jenis dari (perangkat bundel diserahkan × harga hasil alokasi). Diakui seluruhnya pada bulan penyerahan.
4. Perangkat ditagih = jumlah atas jenis dari (perangkat bundel diserahkan × harga perangkat ditagih).
5. Realisasi aset kontrak bundel = aset kontrak bundel akhir bulan lalu ÷ umur pelanggan paket itu. Realisasi mengurangi pendapatan neto dan pendapatan berulang (K-216).
6. Aset kontrak bundel akhir = saldo bulan lalu + pendapatan perangkat − perangkat ditagih − realisasi. Saldo positif adalah aset operasi lain engine (K-95).

Contoh paket perusahaan, perangkat gerbang: (5 jt + 360 jt) × 15 jt ÷ (15 jt + 384 jt) = 13.721.804,51 per unit; 12 pelanggan baru × 1 × 0,3 = 3,6 unit.

Pembagi di butir 2 dihitung untuk **setiap** pasangan paket dan jenis perangkat, juga pasangan tanpa perangkat. Beban pokok perangkat yang dijual ada di K-228.
Input: L3.OPS74.PERANGKAT_BARU_E10 (mengisi L2.E10.PERANGKAT_BARU), L3.OPS74.PORSI_DIJUAL_E10 (mengisi L2.E10.PORSI_DIJUAL), L3.OPS74.BAYAR_PERANGKAT_E10 (mengisi L2.E10.BAYAR_PERANGKAT), L3.OPS74.SSP_PERANGKAT_E10 (mengisi L2.E10.SSP_PERANGKAT), L3.OPS74.SSP_BERULANG_E10 (mengisi L2.E10.SSP_BERULANG), L3.OPS74.KOMITMEN_KONTRAK_E10 (mengisi L2.E10.KOMITMEN_KONTRAK), L3.OPS74.UMUR_PELANGGAN_E10 (mengisi L2.E10.UMUR_PELANGGAN). Jangan mengisi ketujuh baris L2 itu.
Saldo awal: L2.E10.ASET_BUNDEL per paket dan kanal.

**K-215b Biaya aktivasi ditangguhkan.** Per paket dan kanal:
- Aktivasi ditagih = pelanggan baru setelah skenario × biaya aktivasi per pelanggan baru. Tidak diindeks.
- Pendapatan aktivasi = saldo aktivasi ditangguhkan akhir **bulan lalu** ÷ umur pelanggan paket itu. Aktivasi yang ditagih bulan itu baru diakui mulai bulan berikutnya.
- Saldo aktivasi ditangguhkan akhir = saldo bulan lalu + ditagih − pendapatan. Saldo ini liabilitas operasi lain engine (K-96).

Input: L3.OPS74.BIAYA_AKTIVASI_E10 (mengisi L2.E10.BIAYA_AKTIVASI; jangan mengisi L2.E10.BIAYA_AKTIVASI). Umur pelanggan: K-215a.
Saldo awal: L2.E10.SALDO_AKTIVASI per paket dan kanal.

**K-216 Pendapatan berulang, kotor, dan neto E10.** Per paket dan kanal:
- Pendapatan berulang = pendapatan paket tetap + pendapatan pemakaian − diskon − kredit SLA − realisasi aset kontrak bundel.
- Pendapatan kotor = pendapatan paket tetap + pendapatan pemakaian + kompensasi tarif + pendapatan lisensi + pendapatan pemeliharaan + pendapatan perangkat + pendapatan aktivasi + **pendapatan saldo prabayar kedaluwarsa** (K-220).
- Pendapatan neto = pendapatan kotor − diskon − kredit SLA − realisasi aset kontrak bundel.

Pendapatan neto E10 per kanal = jumlah atas paket di kanal itu. Angka ini dasar komisi lapis umum (K-41). Ia **bukan** dasar piutang atau dasar PPN (K-222). E10 tidak punya pendapatan sampingan dan, di masukan ini, tidak menjual ke engine lain (porsi penjualan internal E10 kosong, K-242).

---

## C. Dana pelanggan, tagihan, jam kerja, dan biaya langsung

Bagian C.1 membentuk saldo neraca E10 dan tidak mengubah laba kecuali disebut. Bagian C.2 menghitung jam dan biaya langsung E8. Saldo yang dihitung ulang dari hari memakai hari kalender **bulan itu** (K-05).

### C.1 Engine langganan (E10): saldo pelanggan, tagihan, komisi, dan pungutan

**K-220 Saldo prabayar (pendapatan diterima di muka).** Per paket dan kanal, berurutan:
1. Pendapatan diakui dari saldo prabayar = pendapatan berulang (K-216) × porsi prabayar (K-210).
2. Pendapatan kedaluwarsa = saldo prabayar akhir bulan lalu × porsi kedaluwarsa. Masuk pendapatan kotor (K-216).
3. Target saldo = butir 1 × hari cakupan saldo prabayar ÷ hari kalender.
4. Kas diterima di muka = target − saldo bulan lalu + butir 1 + butir 2; bila negatif, nol.
5. Saldo prabayar akhir = saldo bulan lalu + kas diterima − butir 1 − butir 2. Bila kas diterima tidak terpotong batas nol, saldo akhir sama dengan target.

Saldo prabayar adalah liabilitas operasi lain engine (K-96). Kas diterima di muka adalah dasar PPN keluaran (K-222) tetapi tidak menimbulkan piutang.
Input: L3.OPS74.HARI_MUKA_E10 (mengisi L2.E10.HARI_MUKA), L3.OPS74.PORSI_KEDALUWARSA_E10 (mengisi L2.E10.PORSI_KEDALUWARSA). Jangan mengisi kedua baris L2 itu.
Saldo awal: L2.E10.SALDO_MUKA per paket dan kanal.

**K-221 Pendapatan pascabayar dan pendapatan belum ditagih.** Per paket dan kanal:
- Pendapatan pascabayar = pendapatan berulang × (1 − porsi prabayar) + kompensasi tarif (K-214a).
- Saldo pendapatan belum ditagih = pendapatan pascabayar bulan itu × hari pemakaian belum ditagih ÷ hari kalender. Dihitung ulang setiap bulan.

Pendapatan lisensi, pemeliharaan, perangkat, aktivasi, dan kedaluwarsa **tidak** masuk dasar ini. Saldo ini aset operasi lain engine (K-95).
Input: L3.OPS74.HARI_BELUM_TAGIH_E10 (mengisi L2.E10.HARI_BELUM_TAGIH; jangan mengisi L2.E10.HARI_BELUM_TAGIH).
Saldo awal: L2.E10.ASET_BELUM_TAGIH per paket dan kanal.

**K-222 Tagihan terbit, dasar piutang, dan dasar PPN E10.** Per paket dan kanal, tagihan terbit selain prabayar dihitung sebagai:
- pendapatan neto (K-216)
- − pendapatan diakui dari saldo prabayar (K-220 butir 1)
- − pendapatan kedaluwarsa (K-220 butir 2)
- − kenaikan saldo pendapatan belum ditagih (K-221: saldo akhir − saldo akhir bulan lalu)
- \+ kenaikan saldo aktivasi ditangguhkan (K-215b)
- − kenaikan aset kontrak bundel (K-215a).

Penurunan saldo masuk dengan tanda sebaliknya. Dengan cara ini tagihan terbit memuat:
- seluruh lisensi dan pemeliharaan bulan itu;
- aktivasi ditagih dan perangkat ditagih pada bulan penagihan;
- bagian pascabayar yang lewat dari saldo belum ditagih.

Per kanal E10:
- Dasar piutang = jumlah tagihan terbit atas paket × (1 − porsi penjualan internal E10 kanal itu).
- Dasar PPN keluaran = jumlah atas paket dari (tagihan terbit + kas diterima di muka, K-220 butir 4) × (1 − porsi penjualan internal E10 kanal itu).

Pendapatan kedaluwarsa tidak dikenai PPN lagi; kas prabayar sudah dikenai PPN saat diterima.

**K-223 Biaya memperoleh kontrak dan komisi perpanjangan.** Per paket dan kanal:
- Komisi dikapitalisasi = pelanggan baru setelah skenario (K-211) × komisi inkremental per pelanggan baru. Dibayar tunai bulan itu, tanpa PPN, dan tidak lewat laba rugi.
- Amortisasi = saldo aset biaya memperoleh kontrak akhir bulan lalu ÷ umur pelanggan paket itu. Komisi yang dikapitalisasi bulan itu baru diamortisasi mulai bulan berikutnya.
- Saldo aset akhir = saldo bulan lalu + dikapitalisasi − amortisasi. Saldo ini aset operasi lain engine (K-95).
- Komisi perpanjangan = pelanggan akhir **bulan lalu** × porsi pelanggan memasuki perpanjangan × komisi perpanjangan per pelanggan. Dibebankan langsung. Di masukan ini hanya paket perusahaan.

Amortisasi dan komisi perpanjangan masuk beban penjualan (K-44). Komisi perpanjangan masuk dasar PPN masukan dan utang lain-lain (K-81, K-92); amortisasi tidak. Keduanya tidak masuk akrual.
Input: L3.OPS74.KOMISI_UNIT_E10 (mengisi L2.E10.KOMISI_UNIT), L3.OPS74.PORSI_PERPANJANG_E10 (mengisi L2.E10.PORSI_PERPANJANG), L3.OPS74.KOMISI_PERP_UNIT_E10 (mengisi L2.E10.KOMISI_PERP_UNIT). Jangan mengisi ketiga baris L2 itu. Umur pelanggan: K-215a.
Saldo awal: L2.E10.ASET_KOMISI per paket dan kanal.

**K-224 Pungutan regulator.** Per paket dan kanal:
- Pungutan = pendapatan **kotor** (K-216, termasuk kompensasi, perangkat, aktivasi, dan kedaluwarsa; sebelum diskon, kredit SLA, dan realisasi bundel) × persen pungutan kanal. Di masukan ini persen diisi untuk kedua kanal langganan (0,5%), tidak untuk kanal lisensi dan pemeliharaan. Pungutan masuk beban pokok paket (K-237).
- Saldo utang pungutan = jumlah pungutan semua paket dan kanal bulan itu × hari belum disetor ÷ hari kalender. Saldo ini liabilitas operasi lain engine (K-96). Sisanya dianggap dibayar tunai.

Pungutan tidak masuk dasar PPN masukan, akrual, atau utang lain-lain.
Input: L3.OPS74.PUNGUTAN_PCT_E10 (mengisi L2.E10.PUNGUTAN_PCT), L3.OPS74.HARI_BAYAR_PUNGUTAN_E10 (mengisi L2.E10.HARI_BAYAR_PUNGUTAN). Jangan mengisi kedua baris L2 itu.
Saldo awal: L2.E10.SALDO_PUNGUTAN.

### C.2 Engine implementasi (E8): jam kerja dan biaya langsung layanan

Semua biaya di bagian ini memakai **unit dikerjakan** per lini jasa (K-12), dan seluruhnya menjadi beban pokok bulan itu (K-37).

**K-20 Jam orang per unit dan porsi jam tidak tertagih.** Per lini jasa × peran, jam orang per unit diisi langsung: jam per paket implementasi, atau jam per jam dukungan. Per lini jasa diisi tiga porsi:
- porsi pekerjaan ulang (revisi);
- porsi jam mutu dan penyeliaan tidak tertagih;
- porsi jam tunggu dan perjalanan tidak tertagih.

Ketiga porsi dikenakan pada jam orang per unit.
Input: L3.OPS74.JAM_UNIT_E8 (mengisi L2.E8.JAM_UNIT), L3.OPS74.ULANG_PCT_E8 (mengisi L2.E8.ULANG_PCT), L3.OPS74.QC_PCT_E8 (mengisi L2.E8.QC_PCT), L3.OPS74.TUNGGU_PCT_E8 (mengisi L2.E8.TUNGGU_PCT). Jangan mengisi keempat baris L2 itu.

**K-21 Jam dibutuhkan per peran, utilisasi, dan porsi kapasitas terserap.** Per peran, dijumlahkan atas lini jasa:
- Jam tertagih = unit ditagih lini × jam orang per unit (lini × peran).
- Jam pekerjaan tanpa tagihan = unit tanpa tagihan lini × jam orang per unit.
- Jam revisi = unit dikerjakan lini × jam orang per unit × porsi revisi lini.
- Jam mutu dan penyeliaan = unit dikerjakan lini × jam orang per unit × porsi mutu lini.
- Jam tunggu dan perjalanan = unit dikerjakan lini × jam orang per unit × porsi tunggu lini.
- **Jam dibutuhkan** peran = jumlah kelima angka di atas.

Lalu:
- Utilisasi total peran = jam dibutuhkan peran ÷ jam tersedia **reguler** peran (K-10, tanpa jam lembur); nol bila jam tersedia nol. Nilainya boleh di atas 1.
- **Utilisasi peran penentu** = utilisasi total yang **terbesar** di antara semua peran.
- **Porsi kapasitas orang terserap** = yang lebih kecil antara 1 dan (jumlah jam dibutuhkan semua peran ÷ jumlah jam **kapasitas** semua peran, termasuk jam lembur); nol bila jumlah jam kapasitas nol.

Jadi ada dua ukuran yang sengaja berbeda:
- utilisasi peran penentu (per peran, penyebut tanpa lembur) dipakai faktor serap overhead tetap (K-31);
- porsi kapasitas terserap (semua peran digabung, penyebut dengan lembur) dipakai pembebanan upah langsung (K-33).

Jam menganggur per peran dan utilisasi tertagih hanya memo.

**K-22 Jam orang dan jam alat per lini jasa (dasar alokasi).** Per lini jasa:
- Jam orang lini = unit dikerjakan × jumlah jam orang per unit semua peran × (1 + porsi revisi + porsi mutu + porsi tunggu).
- Jam alat lini = unit dikerjakan × jumlah jam lingkungan uji per unit semua sumber daya × (1 + porsi revisi). Porsi mutu dan porsi tunggu tidak menambah jam alat.

Jumlah jam orang semua lini sama dengan jumlah jam dibutuhkan semua peran (K-21).
Input: L3.OPS74.JAM_ALAT_UNIT_E8 (mengisi L2.E8.JAM_ALAT_UNIT; jangan mengisi L2.E8.JAM_ALAT_UNIT).

**K-23 Pemakaian bahan (lisensi alat bantu proyek).**
- Pemakaian rencana per lini jasa × bahan = unit dikerjakan lini × pemakaian standar per unit × (1 + porsi revisi lini) × (1 + persen selisih pemakaian dan kedaluwarsa bahan itu).
- Pemakaian per bahan = jumlah pemakaian rencana atas semua lini jasa.

Input: L3.OPS74.RESEP_E8 (mengisi L2.E8.RESEP), L3.OPS74.SELISIH_PAKAI_E8 (mengisi L2.E8.SELISIH_PAKAI). Jangan mengisi kedua baris L2 itu.

**K-24 Harga, rencana pembelian, dan stok bahan (satuan).** Per bahan:
- Harga beli setelah kurs dan skenario = (harga beli rupiah + harga beli USD × kurs bulan itu) × (1 + skenario bahan). Harga tanpa PPN dan **tidak diindeks inflasi**. Di masukan ini hanya harga USD yang diisi.
- Target stok akhir = pemakaian bahan itu **bulan berikut** (K-03) × hari stok ÷ hari kalender **bulan itu**.
- Jumlah dibeli = pemakaian + target stok akhir − stok akhir bulan lalu; bila negatif, nol.
- Stok akhir = stok akhir bulan lalu + jumlah dibeli − pemakaian.
- Nilai pembelian = jumlah dibeli × harga beli setelah kurs dan skenario.

Jumlah nilai pembelian semua bahan adalah pembelian bahan E8: dasar PPN masukan (K-81) dan utang usaha (K-91).
Input: L3.OPS74.HARGA_USD_E8 (mengisi L2.E8.HARGA_USD), L3.OPS74.DIO_BAHAN_E8 (mengisi L2.E8.DIO_BAHAN), L1.1.KURS. Jangan mengisi kedua baris L2 itu. Harga rupiah: K-17.
Saldo awal: stok per bahan (L2.E8.STOK_UNIT).

**K-25 Persediaan bahan: rata-rata tertimbang bulanan dan biaya bahan per lini.** Per bahan:
- Harga rata-rata = (saldo Rp akhir bulan lalu + nilai pembelian) ÷ (stok akhir bulan lalu + jumlah dibeli); bila penyebutnya nol, nol.
- Nilai bahan dipakai = pemakaian per bahan (K-23) × harga rata-rata.
- Saldo akhir Rp = saldo akhir bulan lalu + nilai pembelian − nilai bahan dipakai.

Biaya bahan per lini jasa × bahan = pemakaian rencana lini × bahan (K-23) × harga rata-rata bahan itu.
Saldo awal: saldo Rp per bahan (L2.E8.SALDO_BAHAN) dan stok per bahan (L2.E8.STOK_UNIT).

**K-26 Biaya perjalanan dinas dan uang muka dinas.**
- Biaya perjalanan dinas per lini jasa = unit dikerjakan lini × satuan perjalanan per unit × biaya perjalanan per satuan × indeks inflasi.
- Saldo uang muka dinas = jumlah biaya perjalanan dinas semua lini bulan itu × hari uang muka dinas belum dipertanggungjawabkan ÷ hari kalender. Saldo dihitung ulang tiap bulan, tanpa PPN, dan masuk "aset operasi lain engine" (K-95).

Biaya perjalanan dinas seluruhnya masuk beban pokok lini secara bruto. Bagian yang ditagihkan ulang diakui sebagai pendapatan (K-15).
Input: L3.OPS74.DINAS_UNIT_E8 (mengisi L2.E8.DINAS_UNIT), L3.OPS74.TARIF_DINAS_E8 (mengisi L2.E8.TARIF_DINAS), L3.OPS74.HARI_UM_DINAS_E8 (mengisi L2.E8.HARI_UM_DINAS). Jangan mengisi ketiga baris L2 itu.
Saldo awal: L2.E8.UM_DINAS.

**K-27 Subkontraktor dan biaya langsung lain.**
- Biaya subkontraktor per lini jasa = unit dikerjakan lini × biaya subkontraktor per unit × indeks inflasi.
- Biaya langsung lain per lini jasa diisi nominal per bulan dan tidak diindeks.

Input: L3.OPS74.SUBKON_UNIT_E8 (mengisi L2.E8.SUBKON_UNIT), L3.OPS74.BIAYA_LAIN_E8 (mengisi L2.E8.BIAYA_LAIN). Jangan mengisi kedua baris L2 itu.

---

## D. Persediaan, aset engine, dan biaya langsung engine langganan

### D.1 Engine langganan (E10)

**K-228 Perangkat pelanggan: persediaan, pemasangan, dan penyusutan.** Per jenis perangkat `v`:
1. Kebutuhan perangkat = jumlah atas paket dari (pelanggan baru setelah skenario semua kanal paket itu × perangkat per pelanggan baru).
2. Perangkat dijual (bundel) = kebutuhan × porsi dijual. Perangkat dipasang dan dimiliki perusahaan = kebutuhan × (1 − porsi dijual).
3. **Persediaan perangkat untuk dijual:**
   - Harga beli = (harga rupiah + harga USD × kurs bulan itu) × (1 + skenario bahan). Tidak diindeks. Di masukan ini perangkat gerbang memakai harga USD dan perangkat akses memakai harga rupiah.
   - Target stok = perangkat dijual **bulan berikut** (K-03) × hari stok perangkat ÷ hari kalender bulan itu.
   - Pembelian unit = perangkat dijual + target − stok bulan lalu; bila negatif, nol. Pembelian Rp = pembelian unit × harga beli.
   - Harga rata-rata = (saldo Rp bulan lalu + pembelian Rp) ÷ (stok bulan lalu + pembelian unit); bila penyebutnya nol, nol.
   - Beban pokok perangkat bundel = perangkat dijual × harga rata-rata.
   - Stok akhir = stok bulan lalu + pembelian unit − perangkat dijual. Saldo Rp akhir = saldo bulan lalu + pembelian Rp − beban pokok.
4. **Perangkat dipasang.** Pengadaan = perangkat dipasang × biaya perolehan per unit × (1 + skenario bahan). Pengadaan dibeli tunai, keluar di **arus kas investasi** (K-103), dan masuk dasar PPN masukan tanpa utang (K-81). Pengadaan **bukan** dari persediaan perangkat.
5. Penyusutan perangkat dipasang = nilai buku akhir bulan lalu ÷ sisa umur rata-rata (bulan). Pengadaan bulan itu baru disusutkan bulan berikutnya. Nilai buku akhir = nilai buku bulan lalu + pengadaan − penyusutan.

Penyajian:
- Pembelian perangkat Rp masuk pembelian engine (K-81, K-91).
- Beban pokok perangkat bundel dan penyusutan perangkat dipasang masuk beban pokok E10 (K-237). Penyusutan juga masuk penyusutan total (K-101).
- Nilai buku perangkat dipasang adalah aset tetap engine (K-102). Persediaan perangkat masuk persediaan (K-94).

Input: L3.OPS74.HARGA_LOKAL_E10 (mengisi L2.E10.HARGA_LOKAL), L3.OPS74.HARGA_USD_E10 (mengisi L2.E10.HARGA_USD), L3.OPS74.DIO_PERANGKAT_E10 (mengisi L2.E10.DIO_PERANGKAT), L3.OPS74.HARGA_PASANG_E10 (mengisi L2.E10.HARGA_PASANG), L3.OPS74.UMUR_PERANGKAT_E10 (mengisi L2.E10.UMUR_PERANGKAT), L1.1.KURS. Jangan mengisi kelima baris L2 itu.
Saldo awal: L2.E10.STOK_UNIT, L2.E10.SALDO_PERANGKAT, L2.E10.ASET_PERANGKAT per jenis perangkat.

**K-229 Biaya per pemakaian dan dukungan pelanggan.** Per paket:
- Biaya per pemakaian = pelanggan ditagih per paket (K-211 butir 5) × pemakaian biaya per pelanggan jenis itu × harga per satuan jenis itu × (1 + skenario bahan), dijumlah atas jenis biaya (hosting cloud, lisensi pihak ketiga, bagi hasil mitra, konektivitas). **Tidak diindeks inflasi.**
- Biaya dukungan pelanggan = pelanggan ditagih per paket × tiket per pelanggan × biaya per tiket × indeks inflasi.

Keduanya masuk beban pokok paket (K-237) dan overhead tunai E10, yaitu dasar akrual (K-66), dasar PPN masukan (K-81), dan utang lain-lain (K-92).
Input: L3.OPS74.PAKAI_BIAYA_E10 (mengisi L2.E10.PAKAI_BIAYA), L3.OPS74.HARGA_BIAYA_E10 (mengisi L2.E10.HARGA_BIAYA), L3.OPS74.TIKET_PER_PEL_E10 (mengisi L2.E10.TIKET_PER_PEL), L3.OPS74.BIAYA_TIKET_E10 (mengisi L2.E10.BIAYA_TIKET). Jangan mengisi keempat baris L2 itu.

**K-229a Biaya pasokan dari engine implementasi.** Biaya pasokan = volume terdistribusi × biaya pasokan per satuan.
- Di paket ini volume terdistribusi adalah **paket orientasi pelanggan perusahaan** yang dibeli dari engine implementasi, dan biaya per satuan adalah harga per paket. Keduanya diisi lapis khusus.
- Biaya pasokan tidak diindeks dan tidak terkena skenario.
- Biaya pasokan masuk beban pokok E10 (K-237) dan pembelian engine (K-81, K-91), lalu dieliminasi (K-242). Ia **tidak** masuk beban pokok per paket dan tidak masuk overhead tunai.
- Susut jaringan = volume terdistribusi − volume tertagih semua paket (K-213 butir 4); persen susut = susut ÷ volume terdistribusi (nol bila volume nol). Keduanya pos memo yang **tidak bermakna** di paket ini, karena volume paket orientasi dan volume transaksi berbeda satuan (bagian O).

Input: L3.OPS74.VOL_DISTRIBUSI_E10 (mengisi L2.E10.VOL_DISTRIBUSI), L3.OPS74.BIAYA_PASOKAN_UNIT_E10 (mengisi L2.E10.BIAYA_PASOKAN_UNIT). Jangan mengisi kedua baris L2 itu.

**K-229b Tenaga teknologi: biaya per jam, kapitalisasi, dan beban riset.**
1. Biaya SDM tenaga teknologi E10 = biaya SDM kelompok LANGSUNG seluruhnya (K-58, termasuk upah harian yang berasal dari E8, K-52) × porsi biaya bersama E10 (K-241).
2. Biaya per jam = butir 1 ÷ (jam tenaga operasi layanan + jumlah jam tenaga teknologi semua fase). Pembagi ini tidak dijaga.
3. Per fase `h`: biaya dikapitalisasi = jam fase × biaya per jam × porsi kapitalisasi fase itu.
4. Per fase `h`: beban penelitian dan pengembangan = jam fase × biaya per jam × (1 − porsi kapitalisasi). Di masukan ini hanya fase pengembangan berporsi 1; fase riset dan pemeliharaan (porsi kosong) seluruhnya menjadi beban penelitian dan pengembangan.
5. Biaya SDM operasi layanan = butir 1 − jumlah dikapitalisasi − jumlah beban penelitian dan pengembangan, yaitu jam operasi × biaya per jam. Jumlah ini menjadi pool 1 E10 (K-231).

Penyajian:
- Biaya dikapitalisasi menambah perangkat lunak dalam pengembangan (K-229c) dan keluar di **arus kas investasi** (K-103), tanpa PPN.
- Beban penelitian dan pengembangan disajikan di **pendapatan (beban) lain-lain** (K-100), bukan di beban pokok, beban penjualan, atau beban umum.
- Jam produktif per orang hanya dipakai pos memo kebutuhan orang: (jam operasi + jam fase) ÷ jam produktif.

Input: L3.OPS74.JAM_FASE_E10 (mengisi L2.E10.JAM_FASE), L3.OPS74.JAM_OPERASI_E10 (mengisi L2.E10.JAM_OPERASI), L3.OPS74.JAM_PRODUKTIF_E10 (mengisi L2.E10.JAM_PRODUKTIF), L3.OPS74.PORSI_KAPITAL_E10 (mengisi L2.E10.PORSI_KAPITAL). Jangan mengisi keempat baris L2 itu.

**K-229c Perangkat lunak dalam pengembangan, rilis, dan amortisasi.**
- Rilis ke siap pakai = (saldo perangkat lunak dalam pengembangan akhir bulan lalu + biaya dikapitalisasi bulan itu) × porsi rilis bulan itu. Di masukan ini rilis hanya di Maret (60%).
- Saldo perangkat lunak dalam pengembangan akhir = saldo bulan lalu + dikapitalisasi − rilis.
- Amortisasi = saldo perangkat lunak siap pakai **akhir bulan lalu** ÷ umur manfaat (bulan). Nilai yang dirilis bulan itu baru diamortisasi mulai bulan berikutnya.
- Saldo perangkat lunak siap pakai akhir = saldo bulan lalu + rilis − amortisasi.

Amortisasi masuk beban pokok E10 (K-237) dan penyusutan total (K-101). Kedua saldo adalah aset tetap engine di jumlah aset (K-102), bukan register aset lapis umum.
Input: L3.OPS74.PORSI_RILIS_E10 (mengisi L2.E10.PORSI_RILIS), L3.OPS74.UMUR_MANFAAT_E10 (mengisi L2.E10.UMUR_MANFAAT). Jangan mengisi kedua baris L2 itu.
Saldo awal: L2.E10.ASET_PL_DEV, L2.E10.ASET_PL_SIAP.

**K-229d Garansi dan provisi kontrak merugi.**
- **Garansi.**
  - Beban garansi per paket = jumlah atas kanal dari (pendapatan lisensi + pendapatan perangkat) × tingkat klaim paket itu. Beban ini masuk beban pokok paket (K-237).
  - Klaim diselesaikan = saldo provisi garansi akhir bulan lalu × porsi diselesaikan. Kasnya keluar lewat perubahan liabilitas modal kerja.
  - Saldo provisi garansi akhir = saldo bulan lalu + beban semua paket − klaim. Saldo ini liabilitas operasi lain engine (K-96).
- **Provisi kontrak merugi.**
  - Penambahan provisi diisi rupiah pada bulan kontrak diketahui merugi (di masukan ini Februari). Seluruhnya langsung masuk beban pokok E10 (K-237), bukan beban pokok per paket.
  - Pemakaian provisi diisi rupiah (di masukan ini Maret) dan mengurangi saldo; kasnya keluar lewat perubahan liabilitas modal kerja.
  - Saldo provisi akhir = saldo bulan lalu + penambahan − pemakaian. Saldo ini liabilitas operasi lain engine (K-96), bukan provisi umum lapis umum (K-67).

Beban garansi dan penambahan provisi tidak lewat PPN, utang lain-lain, atau akrual.
Input: L3.OPS74.GARANSI_PCT_E10 (mengisi L2.E10.GARANSI_PCT), L3.OPS74.PORSI_SELESAI_GARANSI_E10 (mengisi L2.E10.PORSI_SELESAI_GARANSI), L3.OPS74.BEBAN_RUGI_KONTRAK_E10 (mengisi L2.E10.BEBAN_RUGI_KONTRAK), L3.OPS74.PAKAI_RUGI_KONTRAK_E10 (mengisi L2.E10.PAKAI_RUGI_KONTRAK). Jangan mengisi keempat baris L2 itu.
Saldo awal: L2.E10.SALDO_GARANSI, L2.E10.PROVISI_RUGI.

### D.2 Engine implementasi (E8): aset pengembangan

**K-28 Biaya pengembangan dikapitalisasi (akselerator implementasi).** Sebagian biaya SDM tidak langsung dan staf penyelia bagian E8 dikapitalisasi sebagai aset pengembangan.
- Dikapitalisasi bulan itu = (biaya SDM kelompok TIDAK_LANGSUNG + biaya SDM kelompok STAF_PABRIK, K-58) × porsi biaya bersama E8 (K-241) × porsi dikapitalisasi. Di masukan ini porsi dikapitalisasi 10% di Februari dan Maret dan kosong di Januari. Jumlah ini **dikeluarkan** dari pool 1 dan pool 2 E8 (K-29).
- Amortisasi kapitalisasi baru: tiap jumlah yang dikapitalisasi diamortisasi garis lurus sebesar jumlah itu ÷ masa amortisasi (bulan), **mulai bulan kapitalisasi itu sendiri**, selama masa amortisasinya. Bagian ini = jumlah cicilan semua kapitalisasi sejak Januari 2027 yang masanya masih berjalan. Bila masa amortisasi dikosongkan, bagian ini nol.
- Amortisasi **saldo pembuka** aset pengembangan 31 Des 2026: saldo pembuka ÷ sisa masa amortisasi saldo pembuka, cicilan tetap mulai Januari 2027, berhenti saat saldo pembuka habis. Isian sisa masa yang **kosong** berarti saldo pembuka **tidak diamortisasi** dan hanya dibawa terus (bukan memakai masa amortisasi kapitalisasi baru). Di masukan ini sisa masa kosong dan saldo pembukanya nol, jadi bagian ini nol.
- Amortisasi bulan itu = amortisasi kapitalisasi baru + amortisasi saldo pembuka.
- Saldo akhir = saldo akhir bulan lalu + dikapitalisasi − amortisasi.

Penyajian:
- Neraca: saldo aset pengembangan adalah aset tetap engine di jumlah aset (K-102), di luar modal kerja.
- Arus kas: jumlah yang dikapitalisasi disajikan sebagai pengeluaran arus kas investasi (K-103). Gajinya sendiri dibayar seperti biaya SDM lain (K-56).
- PPN: kapitalisasi biaya dalam ini **tidak** masuk dasar PPN masukan dan tidak menimbulkan utang.
- Laba rugi: amortisasi masuk beban pokok E8 **langsung** (K-37), tidak dibagi ke lini jasa, tidak lewat pool, dan tidak terkena faktor serap. Amortisasi ini termasuk penyusutan total (K-101).

Input: L3.OPS74.PORSI_KAPITAL_E8 (mengisi L2.E8.PORSI_KAPITAL), L3.OPS74.MASA_AMORT_PENGEMBANGAN_E8 (mengisi L2.E8.MASA_AMORT_PENGEMBANGAN); jangan mengisi kedua baris L2 itu. L2.E8.SISA_MASA_PENGEMBANGAN diisi langsung (kosong di masukan ini).
Saldo awal: L2.E8.SALDO_PENGEMBANGAN.

---

## E. Pool biaya, beban pokok, dan aliran antar-engine

### E.1 Engine implementasi (E8): upah langsung, pool biaya layanan, dan beban pokok

**K-29 Pool biaya layanan E8.** Sepuluh pool, **berurutan** menurut nama anggota `g` E8 (bagian P), dengan sifat dan basis alokasi ke lini jasa:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | Upah tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama E8 × (1 − porsi dikapitalisasi, K-28) | SEMI | jam orang lini |
| 2 | Gaji staf penyelia | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama E8 × (1 − porsi dikapitalisasi) | TETAP | jam orang lini |
| 3 | Penyusutan peralatan layanan | (Penyusutan aset tetap + penyusutan aset hak guna bertujuan PABRIK, K-62, K-64) × porsi biaya bersama E8 | TETAP | jam alat lini |
| 4 | Pemeliharaan dan kalibrasi peralatan | Bagian dasar: dasar × indeks inflasi | SEMI | jam alat lini |
| 5 | Kendaraan operasional | Bagian dasar: dasar × indeks inflasi | SEMI | jam orang lini |
| 6 | Akreditasi dan lisensi layanan | Dasar × indeks inflasi | TETAP | unit dikerjakan lini |
| 7 | Utilitas operasi | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam alat lini |
| 8 | Asuransi operasi dan tanggung gugat | Dasar × indeks inflasi | TETAP | jam orang lini |
| 9 | Pelatihan dan sertifikasi personel | Dasar × indeks inflasi | TETAP | jam orang lini |
| 10 | Pemeliharaan fasilitas operasi | Dasar × indeks inflasi | TETAP | luas area lini |

Jam orang lini dan jam alat lini ada di K-22; unit dikerjakan lini di K-12; luas area per lini jasa diisi langsung. Porsi dikapitalisasi hanya mengurangi pool 1 dan 2, tidak pool 3. Pool 4 sampai 10 adalah **pool tunai E8**.
Input: L3.OPS74.POOL_PEML_ALAT_DASAR_E8 (mengisi L2.E8.POOL_PEML_ALAT_DASAR), L3.OPS74.POOL_KENDARAAN_DASAR_E8 (mengisi L2.E8.POOL_KENDARAAN_DASAR), L3.OPS74.POOL_LISENSI_DASAR_E8 (mengisi L2.E8.POOL_LISENSI_DASAR), L3.OPS74.POOL_UTIL_OPS_DASAR_E8 (mengisi L2.E8.POOL_UTIL_OPS_DASAR), L3.OPS74.POOL_ASURANSI_OPS_DASAR_E8 (mengisi L2.E8.POOL_ASURANSI_OPS_DASAR), L3.OPS74.POOL_PELATIHAN_DASAR_E8 (mengisi L2.E8.POOL_PELATIHAN_DASAR), L3.OPS74.POOL_PEML_FASILITAS_DASAR_E8 (mengisi L2.E8.POOL_PEML_FASILITAS_DASAR), L3.OPS74.LUAS_JASA_E8 (mengisi L2.E8.LUAS_JASA). Jangan mengisi kedelapan baris L2 itu. Porsi biaya bersama E8: K-241.

**K-29a Bagian pool E8 yang mengikuti kegiatan (tarif pool).** Pool 4, 5, dan 7 punya tarif per jam pada harga Desember 2026, diisi langsung di engine:
- pool 4 (pemeliharaan dan kalibrasi peralatan): tarif per **jam alat**; bagian mengikuti kegiatan = tarif × jumlah jam alat semua lini bulan itu (K-22) × indeks inflasi;
- pool 5 (kendaraan operasional): tarif per **jam orang**; bagian mengikuti kegiatan = tarif × jumlah jam orang semua lini bulan itu (K-22) × indeks inflasi;
- pool 7 (utilitas operasi): tarif per **jam alat**; bagian mengikuti kegiatan = tarif × jumlah jam alat semua lini × indeks inflasi × (1 + skenario energi).

Tarif kosong berarti bagian ini nol. Ketentuannya:
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool tunai, dasar PPN masukan (K-81), utang lain-lain (K-92), dan akrual (K-66).
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32).
- Bagian mengikuti kegiatan dibebankan **langsung** ke lini jasa menurut porsi basis pool asalnya, tanpa faktor serap: jam alat lini terhadap jumlah jam alat untuk pool 4 dan 7, jam orang lini terhadap jumlah jam orang untuk pool 5. Bila jumlah basisnya nol, bagian itu nol. Ia menambah overhead per lini (K-32 butir 5).

Input: L2.E8.POOL_PEML_ALAT_TARIF, L2.E8.POOL_KENDARAAN_TARIF, L2.E8.POOL_UTIL_OPS_TARIF.

**K-30 Pemisahan variabel dan tetap E8.** Bagian variabel pool = nilai pool (untuk pool 4, 5, dan 7: bagian dasar saja) × porsi variabel pool itu. Sisanya bagian tetap. Pool tanpa porsi variabel seluruhnya tetap.
Input: L3.OPS74.POOL_VAR_PCT_E8 (mengisi L2.E8.POOL_VAR_PCT; jangan mengisi L2.E8.POOL_VAR_PCT).

**K-31 Faktor serap dan beban kapasitas menganggur E8.**
- Faktor serap = yang lebih kecil antara 1 dan (utilisasi peran penentu (K-21) ÷ utilisasi kapasitas normal E8).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap.
- Bagian tetap yang tidak terserap (jumlah bagian tetap semua pool − jumlah yang diserap) dibebankan sebagai beban kapasitas menganggur E8 di beban pokok bulan itu, tidak dibagi ke lini jasa.

Faktor serap E8 terpisah dari faktor serap E10 (K-234).
Input: L3.OPS74.KAP_NORMAL_E8 (mengisi L2.E8.KAP_NORMAL; jangan mengisi L2.E8.KAP_NORMAL; wajib tidak nol).

**K-32 Urutan dan cara alokasi pool E8.**
1. Kumpulkan sepuluh pool (K-29; untuk pool 4, 5, dan 7 bagian dasar saja).
2. Pecah tiap pool menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke lini jasa menurut porsi basis lini itu terhadap jumlah basis semua lini (tabel K-29). Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu ditambahkan ke beban kapasitas menganggur.
5. Tambahkan bagian mengikuti kegiatan per lini (K-29a). Hasilnya **overhead per lini jasa**.

Tidak ada alokasi bertahap antarpool. Kontrol: jumlah overhead semua lini + beban kapasitas menganggur E8 = jumlah nilai sepuluh pool (bagian dasar) + bagian mengikuti kegiatan.

**K-33 Upah langsung per lini dan beban tenaga menganggur.** Biaya SDM kelompok LANGSUNG seluruhnya (K-58: gaji bulanan termasuk lembur, upah harian, THR, bonus, BPJS) × porsi biaya bersama E8 (K-241) dipecah dua:
- Upah langsung terserap = biaya itu × porsi kapasitas orang terserap (K-21). Dibagi ke lini jasa menurut porsi jam orang lini (K-22) terhadap jumlah jam orang semua lini.
- **Beban tenaga menganggur** = biaya itu × (1 − porsi kapasitas orang terserap). Dibebankan langsung ke beban pokok bulan itu, tidak dibagi ke lini jasa.

Upah langsung tidak terkena faktor serap overhead (K-31). Upah harian sendiri dihitung di K-52.

**K-36 Varians biaya layanan E8.** Varians = biaya layanan menurut buku besar − jumlah biaya menurut kartu biaya per lini, **hanya** di bulan berstatus AKTUAL; nol di bulan BP.
Input: L2.E8.BIAYA_GL, L2.E8.BIAYA_KARTU (pembanding aktual; kosong).

**K-37 Beban pokok E8.** Beban pokok per lini jasa terdiri atas:
- jumlah biaya bahan semua bahan (K-25);
- upah langsung per lini (K-33);
- biaya perjalanan dinas (K-26, bruto);
- biaya subkontraktor dan biaya langsung lain (K-27);
- overhead per lini jasa (K-32).

Beban pokok E8 = jumlah beban pokok semua lini jasa + beban kapasitas menganggur E8 (K-31) + beban tenaga menganggur (K-33) + amortisasi aset pengembangan (K-28) + varians (nol, K-36).

Jasa tidak bersediaan: seluruh biaya layanan dibebankan pada bulan terjadinya. Yang tersisa di neraca hanya persediaan bahan (K-25) dan aset pengembangan (K-28). Kontrol: jumlah upah langsung semua lini + beban tenaga menganggur = biaya SDM kelompok LANGSUNG × porsi biaya bersama E8. Beban pokok di laporan dibentuk di K-242.

### E.2 Engine langganan (E10): kapasitas, pool layanan, dan beban pokok

**K-230 Kapasitas segmen dan utilisasi penentu.** Per segmen kapasitas `w` (dua kluster server):
- Beban segmen = jumlah atas paket dari (pelanggan ditagih per paket × beban kapasitas per pelanggan paket × porsi beban paket di segmen itu).
- Utilisasi segmen = beban segmen ÷ kapasitas segmen bulan itu; bila kapasitas kosong, nol.
- Utilisasi penentu E10 = utilisasi segmen **tertinggi**. Segmen penentu (memo) adalah segmen dengan utilisasi itu.
- Cek kapasitas (memo) = kapasitas − beban, bila negatif.

Input: L3.OPS74.MUATAN_PEL_E10 (mengisi L2.E10.MUATAN_PEL), L3.OPS74.PORSI_SEGMEN_E10 (mengisi L2.E10.PORSI_SEGMEN), L3.OPS74.KAP_JARINGAN_E10 (mengisi L2.E10.KAP_JARINGAN). Jangan mengisi ketiga baris L2 itu.

**K-231 Pool biaya layanan E10.** Delapan pool, **berurutan** menurut nama anggota `g` E10 (bagian P):

| No | Pool | Isi | Sifat | Basis alokasi ke paket |
|---|---|---|---|---|
| 1 | Biaya SDM operasi layanan | Jam operasi × biaya per jam (K-229b butir 5) | SEMI | jam tenaga layanan |
| 2 | Upah tidak langsung | Biaya SDM kelompok TIDAK_LANGSUNG × porsi biaya bersama E10 | SEMI | jam tenaga layanan |
| 3 | Gaji staf layanan | Biaya SDM kelompok STAF_PABRIK × porsi biaya bersama E10 | TETAP | jam tenaga layanan |
| 4 | Penyusutan fasilitas layanan | (Penyusutan aset tetap + penyusutan aset hak guna bertujuan PABRIK) × porsi biaya bersama E10 | TETAP | jam server |
| 5 | Pusat data dan kolokasi | Bagian dasar: dasar × indeks inflasi × (1 + skenario energi) | SEMI | jam server |
| 6 | Keamanan siber dan kepatuhan | Dasar × indeks inflasi | TETAP | jam tenaga layanan |
| 7 | Pemeliharaan platform dan jaringan | Bagian dasar: dasar × indeks inflasi | SEMI | pelanggan ditagih |
| 8 | Asuransi layanan dan tanggung gugat | Dasar × indeks inflasi | TETAP | jam server |

Basis per paket:
- jam tenaga layanan per paket (diisi);
- jam server per paket (diisi per bulan);
- pelanggan ditagih per paket (K-211 butir 5).

Luas fasilitas per paket diisi tetapi tidak dipakai pool mana pun. Pool 2 dan 3 E10 tidak dikurangi kapitalisasi E8 (K-28); porsi dikapitalisasi E8 hanya mengurangi pool 1 dan 2 E8. Pool 5 sampai 8 adalah **pool tunai E10**. Jumlahnya (bagian dasar + bagian mengikuti kegiatan, K-232), ditambah biaya per pemakaian dan biaya dukungan (K-229), menjadi overhead tunai E10 (K-66, K-81, K-92).
Input: L3.OPS74.POOL_PUSAT_DATA_DASAR_E10 (mengisi L2.E10.POOL_PUSAT_DATA_DASAR), L3.OPS74.POOL_KEAMANAN_DASAR_E10 (mengisi L2.E10.POOL_KEAMANAN_DASAR), L3.OPS74.POOL_PEML_PLATFORM_DASAR_E10 (mengisi L2.E10.POOL_PEML_PLATFORM_DASAR), L3.OPS74.POOL_ASURANSI_DASAR_E10 (mengisi L2.E10.POOL_ASURANSI_DASAR), L3.OPS74.JAM_ORANG_PLAN_E10 (mengisi L2.E10.JAM_ORANG_PLAN), L3.OPS74.JAM_MESIN_PLAN_E10 (mengisi L2.E10.JAM_MESIN_PLAN), L3.OPS74.LUAS_PLAN_E10 (mengisi L2.E10.LUAS_PLAN). Jangan mengisi ketujuh baris L2 itu. Porsi biaya bersama E10: K-241.

**K-232 Bagian pool E10 yang mengikuti kegiatan (tarif pool).** Pool 5 dan 7 punya tarif pada harga Desember 2026, diisi langsung di engine:
- Pool 5 (pusat data), bagian mengikuti kegiatan = tarif per jam server × jumlah jam server semua paket × indeks inflasi × (1 + skenario energi).
- Pool 7 (pemeliharaan platform), bagian mengikuti kegiatan = tarif per pelanggan × jumlah pelanggan ditagih semua paket × indeks inflasi.

Tarif kosong berarti bagian ini nol. Ketentuannya:
- Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan; jumlah ini yang dibayar.
- **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap, faktor serap, dan alokasi (K-233 sampai K-235).
- Bagian mengikuti kegiatan dibebankan **langsung** ke paket tanpa faktor serap: pool 5 menurut porsi jam server paket, pool 7 menurut porsi pelanggan ditagih paket. Bila jumlah basisnya nol, bagian itu nol.

Input: L2.E10.POOL_PUSAT_DATA_TARIF, L2.E10.POOL_PEML_PLATFORM_TARIF.

**K-233 Pemisahan variabel dan tetap E10.** Bagian variabel pool = nilai pool (pool 5 dan 7: bagian dasar saja) × porsi variabel pool itu; sisanya tetap. Di masukan ini porsi variabel diisi untuk pool 1, 2, 5, dan 7. Pool tanpa porsi variabel seluruhnya tetap.
Input: L3.OPS74.POOL_VAR_PCT_E10 (mengisi L2.E10.POOL_VAR_PCT; jangan mengisi L2.E10.POOL_VAR_PCT).

**K-234 Faktor serap dan beban kapasitas menganggur E10.**
- Faktor serap = yang lebih kecil antara 1 dan (utilisasi penentu E10 (K-230) ÷ utilisasi kapasitas normal E10).
- Bagian tetap yang diserap = bagian tetap tiap pool × faktor serap.
- Bagian tetap yang tidak terserap (jumlah bagian tetap − jumlah yang diserap) menjadi beban kapasitas menganggur E10 di beban pokok bulan itu, tidak dibebankan ke paket.

Faktor serap E10 terpisah dari faktor serap E8. Dasarnya beban kapasitas kluster (pelanggan), bukan jam orang.
Input: L3.OPS74.KAP_NORMAL_E10 (mengisi L2.E10.KAP_NORMAL; jangan mengisi L2.E10.KAP_NORMAL; wajib tidak nol).

**K-235 Alokasi pool E10 ke paket.**
1. Kumpulkan delapan pool (K-231; pool 5 dan 7 bagian dasar saja).
2. Pecah tiap pool (K-233), lalu hitung faktor serap (K-234).
3. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke paket menurut porsi basis paket itu terhadap jumlah basis semua paket. Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu ditambahkan ke beban kapasitas menganggur.
4. Tambahkan bagian mengikuti kegiatan per paket (K-232). Hasilnya adalah **overhead per paket**.

Kontrol: jumlah overhead semua paket + beban kapasitas menganggur E10 = jumlah nilai delapan pool (bagian dasar) + bagian mengikuti kegiatan.

**K-236 Varians beban pokok E10.** Varians = beban pokok menurut buku besar − jumlah beban pokok menurut kartu biaya per paket, **hanya** di bulan berstatus AKTUAL; nol di bulan BP.
Input: L2.E10.BIAYA_GL, L2.E10.BIAYA_KARTU (pembanding aktual; kosong).

**K-237 Beban pokok E10.**
- Beban pokok langsung per paket = biaya per pemakaian + biaya dukungan (K-229) + overhead per paket (K-235) + pungutan regulator (K-224) + beban garansi (K-229d).
- Beban pokok E10 = jumlah beban pokok langsung semua paket
  - \+ beban pokok perangkat bundel (K-228 butir 3)
  - \+ biaya pasokan dari engine implementasi (K-229a)
  - \+ amortisasi perangkat lunak (K-229c)
  - \+ penyusutan perangkat dipasang (K-228 butir 5)
  - \+ beban kapasitas menganggur E10 (K-234)
  - \+ varians (K-236)
  - \+ penambahan provisi kontrak merugi (K-229d).

Beban penelitian dan pengembangan, amortisasi komisi, dan komisi perpanjangan **tidak** masuk beban pokok (K-229b, K-223). Beban pokok di laporan dibentuk di K-242.

### E.3 Aliran antar-engine dan lingkup

**K-240 Lingkup kanal.** Lapis umum memakai keenam kanal dengan urutan `langganan perusahaan`, `langganan usaha kecil dan menengah`, `lisensi perpetual`, `pemeliharaan dan dukungan berulang`, `implementasi dan kustomisasi`, `dukungan berbayar berbasis jam`. Kanal-kanal ini menjadi dasar piutang, cadangan kerugian, hari piutang, porsi kena PPN, komisi lapis umum, pengiriman, listing, dan uang muka pelanggan lapis umum.
- E10 hanya mengisi empat kanal pertama; E8 hanya mengisi dua kanal terakhir. Kedua engine mendaftar keenam kanal, tetapi kanal milik engine lain kosong (cek kepemilikan kanal, memo, nol).
- Angka per kanal yang dibaca lapis umum (pendapatan neto, dasar piutang, dasar PPN, unit terjual untuk pengiriman) = angka E10 kanal itu + angka E8 kanal itu. Dasar piutang dan dasar PPN adalah dua angka yang berbeda di kedua engine (E8: K-19 butir 6 dan 7; E10: K-222).
- "Unit terjual" untuk pengiriman: pelanggan ditagih E10 (K-211 butir 4) atau unit ditagih E8 (K-12 butir 3).

**K-241 Biaya bersama lapis umum.** Biaya berikut dibagi ke kedua engine dengan porsi biaya bersama E10 dan E8 (masukan: 0,55 dan 0,45; jumlahnya harus 1):
- biaya SDM kelompok LANGSUNG, TIDAK_LANGSUNG, dan STAF_PABRIK (K-58);
- penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64).

Bagian masing-masing engine:
- E10: LANGSUNG ke tenaga teknologi (K-229b), lalu ke kapitalisasi, beban penelitian dan pengembangan, dan pool 1; TIDAK_LANGSUNG ke pool 2; STAF_PABRIK ke pool 3; penyusutan PABRIK ke pool 4 (K-231).
- E8: LANGSUNG ke upah langsung per lini dan beban tenaga menganggur (K-33); TIDAK_LANGSUNG dan STAF_PABRIK ke kapitalisasi pengembangan (K-28) dan pool 1 dan 2; penyusutan PABRIK ke pool 3 (K-29).

Hal yang perlu diperhatikan:
- Biaya SDM LANGSUNG memuat upah harian yang berasal dari E8 (K-52), jadi 55% upah itu ikut dipikul E10.
- Jumlah orang LANGSUNG dibagi ke peran E8 dengan porsi peran (K-10), bukan dengan porsi biaya bersama.
- Lapis umum tidak membebankan biaya bersama ini di tempat lain. Bila jumlah kedua porsi bukan 1, sebagian biaya hilang dari laba rugi atau terhitung dua kali, dan cek biaya bersama (memo) tidak nol.

Input: L3.OPS74.PORSI_BERSAMA_E10 (mengisi L2.E10.PORSI_BERSAMA), L3.OPS74.PORSI_BERSAMA_E8 (mengisi L2.E8.PORSI_BERSAMA). Jangan mengisi kedua baris L2 itu.

**K-242 Penjualan internal, pendapatan sampingan, dan eliminasi.** Sebagian paket implementasi E8 (20% di kanal `implementasi dan kustomisasi`) adalah orientasi pelanggan perusahaan yang dibeli oleh engine langganan.
- Penjualan internal = jumlah atas kanal dari (pendapatan neto kanal E8 × porsi penjualan internal E8 kanal itu) + jumlah yang sama untuk E10. Porsi E10 kosong di masukan ini.
- Di sisi E10, orientasi itu dicatat sebagai biaya pasokan (K-229a). Di masukan ini biaya pasokan dibuat **sama persis** dengan penjualan internal setiap bulan lewat isian, bukan lewat rumus.

Eliminasi di lapis umum (sekali):
- Pendapatan bersih = jumlah pendapatan neto semua kanal kedua engine + pendapatan sampingan (penagihan ulang biaya perjalanan E8, K-15) − penjualan internal.
- Beban pokok = beban pokok E10 + beban pokok E8 − penjualan internal.
- Dasar piutang dan dasar PPN keluaran setiap kanal (di E8 termasuk uang muka kontrak diterima) sudah dikalikan (1 − porsi penjualan internal kanal itu) di engine pemiliknya (K-19, K-222).
- Pembelian bersih untuk PPN masukan dan utang usaha bahan = pembelian bahan E8 + pembelian perangkat E10 + biaya pasokan E10 − penjualan internal (K-81, K-91).

Karena biaya pasokan sama dengan penjualan internal, pembelian bersih = pembelian bahan E8 + pembelian perangkat E10. Bila keduanya tidak sama, selisihnya ikut menjadi pembelian bersih (boleh negatif) yang dikenai PPN masukan dan utang usaha bahan. Komisi lapis umum (K-41) memakai pendapatan neto kanal **sebelum** eliminasi. Aset kontrak dan liabilitas kontrak E8 (K-19) dihitung dari pendapatan neto sebelum eliminasi.
Input: L3.OPS74.PORSI_INTERNAL_E8 (mengisi L2.E8.PORSI_INTERNAL), L3.OPS74.PORSI_INTERNAL_E10 (mengisi L2.E10.PORSI_INTERNAL; kosong). Jangan mengisi kedua baris L2 itu.

**K-243 Penjumlahan ekspor kedua engine ke lapis umum.** Setiap angka yang dibaca lapis umum dari engine adalah jumlah angka E10 dan E8:

| Angka di lapis umum | E10 | E8 |
|---|---|---|
| Pendapatan neto per kanal | K-216 | K-16 |
| Pendapatan sampingan tunai | nol | penagihan ulang biaya perjalanan (K-15) |
| Penjualan internal (K-242) | nol | kanal `implementasi dan kustomisasi` × 20% |
| Beban pokok | K-237 | K-37 |
| Beban penjualan engine (K-44) | amortisasi komisi + komisi perpanjangan | beban penjualan khusus |
| Bagian beban penjualan engine tanpa PPN dan utang | amortisasi komisi | nol |
| Overhead tunai (K-66, K-81, K-92) | pool 5–8 termasuk bagian mengikuti kegiatan + biaya per pemakaian + biaya dukungan | pool 4–10 termasuk bagian mengikuti kegiatan + perjalanan dinas + subkontraktor + biaya langsung lain |
| Pembelian (K-81, K-91) | pembelian perangkat Rp + biaya pasokan | pembelian bahan Rp |
| Dasar PPN masukan engine tanpa utang (K-81) | pengadaan perangkat dipasang | nol |
| Persediaan (K-94) | perangkat untuk dijual | bahan |
| Aset operasi lain (K-95) | pendapatan belum ditagih + aset kontrak bundel + aset biaya memperoleh kontrak | aset kontrak + uang muka dinas |
| Liabilitas operasi lain (K-96) | saldo prabayar + aktivasi ditangguhkan + utang pungutan + provisi garansi + provisi kontrak merugi | liabilitas kontrak |
| Upah harian kelompok LANGSUNG (K-52) | nol | upah harian |
| Aset tetap engine (K-102) | perangkat lunak dalam pengembangan + siap pakai + perangkat dipasang | aset pengembangan |
| Belanja aset tetap engine (K-103) | biaya dikapitalisasi + pengadaan perangkat dipasang | biaya pengembangan dikapitalisasi |
| Penyusutan engine (K-101) | amortisasi perangkat lunak + penyusutan perangkat dipasang | amortisasi aset pengembangan |
| Pendapatan (beban) lain-lain engine (K-100) | − beban penelitian dan pengembangan | nol |
| Kebutuhan orang dan pekerja harian (memo) | (jam operasi + jam fase) ÷ jam produktif; nol | jam dibutuhkan ÷ jam per orang per peran; pekerja harian |

Pos ekspor lain (beban keuangan engine, investasi, pendapatan investasi, PPh final, koreksi fiskal, kas dibatasi, bunga dikapitalisasi, pelepasan aset engine) nol di kedua engine.

---

## F. Beban penjualan

**K-40† Pengiriman.** "Unit terjual" per kanal (K-240) dikalikan ongkos kirim per unit kanal itu:
- kanal E10: pelanggan ditagih;
- kanal E8: unit ditagih.

Tidak diindeks. Pengiriman kena PPN masukan dan masuk utang lain-lain. Di masukan ini isiannya kosong.
Input: L1.8.KIRIM_UNIT.

**K-41† Komisi.** Pendapatan neto kanal sebelum eliminasi internal (K-16, K-216, K-242) × persen komisi kanal itu. Komisi ini berbeda dari komisi perolehan pelanggan E10 yang dikapitalisasi dan komisi perpanjangan (K-223). Di masukan ini persen komisi kosong. Komisi ini dibayar tunai di bulan yang sama, tanpa PPN masukan dan tanpa utang.
Input: L1.8.KOMISI_PCT.

**K-42 Promosi.** Dasar promosi × indeks inflasi. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.PROMOSI_DASAR.

**K-43 Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan. Kena PPN masukan dan masuk utang lain-lain.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Beban penjualan terdiri atas:
- pengiriman (K-40), komisi (K-41), promosi, dan listing;
- biaya SDM kelompok JUAL dan penyusutan aset tetap dan aset hak guna bertujuan JUAL;
- beban kerugian piutang (K-90);
- beban penjualan engine (K-243): beban penjualan khusus E8 (K-18), amortisasi biaya memperoleh kontrak E10, dan komisi perpanjangan E10 (K-223).

Dari beban penjualan engine, hanya amortisasi komisi E10 yang tidak masuk dasar PPN masukan dan utang lain-lain. Tidak ada biaya retur.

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

**K-50† Kelompok dan jumlah orang.** Lima kelompok:
- LANGSUNG: konsultan implementasi, analis, dan manajer proyek E8 serta tenaga teknologi E10; biayanya dipikul kedua engine (K-241); orangnya dibagi ke peran E8 dengan porsi peran (K-10);
- TIDAK_LANGSUNG: supervisor dan administrasi operasi, dipikul kedua engine;
- STAF_PABRIK: staf layanan, infrastruktur, dan penyelia, dipikul kedua engine;
- JUAL;
- UMUM.

Jumlah orang bulanan = jumlah dasar + jumlah khusus (yang khusus kosong di OPS-74). Pekerja harian E8 diisi per peran (K-10), tidak menambah jumlah orang kelompok LANGSUNG, dan biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS.

**K-51 Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian.** Hanya untuk kelompok LANGSUNG, dan hanya berasal dari E8. E10 tidak punya upah harian.

Upah harian = jumlah jam pekerja harian semua peran E8 (K-10) × tarif jam harian × indeks upah × (1 + skenario upah). Tarif jam harian satu angka untuk semua peran. Jam pekerja harian mengikuti hari hadir (K-10), bukan jam yang benar-benar dibutuhkan. Tidak ada upah borongan dan tidak ada biaya shift (K-11a).

Upah ini masuk biaya SDM LANGSUNG, lalu dibagi ke kedua engine (K-241).
Input: L1.9.TARIF_JAM_HARIAN; jam pekerja harian: K-10.

**K-53 THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok. Pada bulan pembayaran THR (nomor bulan kalender 1–12), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54 Bonus.** Sama dengan THR, memakai faktor bonus dan bulan bonus.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55 BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas. Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur. Iuran bagian karyawan dan potongan PPh 21 tidak dimodelkan terpisah. Iuran atas pekerja harian dan borongan tidak dihitung (lingkup model).
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian (K-52, hanya LANGSUNG) bulan itu) × hari gaji belum dibayar ÷ hari kalender. Ini satu-satunya utang gaji; kedua engine tidak mencatat utang gaji sendiri, dan saldo LANGSUNG memuat tenaga jasa E8 dan tenaga teknologi E10. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57 Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum (tidak dialokasi ke pabrik) dan bersifat nonkas. Pembayaran pesangon mengurangi liabilitas dan kas. Pengukuran kembali (positif = liabilitas naik) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tiga kelompok pertama dibagi ke kedua engine menurut porsi biaya bersama (K-241). Tujuannya:
- LANGSUNG: bagian E8 ke upah langsung per lini dan beban tenaga menganggur (K-33); bagian E10 ke tenaga teknologi (K-229b), yaitu kapitalisasi, beban penelitian dan pengembangan, dan pool 1 E10;
- TIDAK_LANGSUNG: bagian E8 ke kapitalisasi pengembangan (K-28) dan pool 1 E8; bagian E10 ke pool 2 E10;
- STAF_PABRIK: bagian E8 ke kapitalisasi pengembangan dan pool 2 E8; bagian E10 ke pool 3 E10;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60 Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil dari register aset (saldo per 31 Des 2026). Nilai ini sama dengan saldo pembuka neraca untuk aset itu.
Input: L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61 Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo AdP aset itu (termasuk belanja bulan itu) dipindah ke harga perolehan.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis. Aset dalam penyelesaian tidak disusutkan. Penyusutan per tujuan:
- PABRIK (server dan perangkat jaringan, perangkat kerja konsultan, kluster server baru): dibagi ke pool 4 E10 dan pool 3 E8 menurut porsi biaya bersama (K-241), lalu ke beban pokok lewat overhead atau beban kapasitas menganggur. Tidak ada bagian yang masuk persediaan;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

Perangkat lunak dan perangkat dipasang E10 (K-228, K-229c) serta aset pengembangan E8 (K-28) bukan bagian register ini.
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

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka biaya dibayar di muka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ masa manfaat yang diisi, atau ÷ sisa masa saldo awal bila sisa masa itu diisi. Cicilan berhenti saat saldo pembuka habis.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai + overhead tunai engine) bulan itu × hari akrual ÷ hari kalender.

**Overhead tunai engine** terdiri atas:
- E10: pool 5 sampai 8, bagian dasar dan bagian mengikuti kegiatan (K-231, K-232), ditambah biaya per pemakaian dan biaya dukungan (K-229);
- E8: pool 4 sampai 10, bagian dasar dan bagian mengikuti kegiatan (K-29, K-29a), ditambah perjalanan dinas, subkontraktor, dan biaya langsung lain (K-26, K-27).

Yang **tidak** masuk dasar akrual: pembelian bahan dan perangkat, biaya pasokan, pungutan, garansi, provisi kontrak merugi, beban penjualan engine, dan biaya SDM. Akrual tanpa PPN. Lihat juga K-92: hari akrual dan hari utang lain-lain adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68† Derivatif dan kas dibatasi.** Tidak dipakai di skenario dasar. Kedua engine tidak punya kas dibatasi.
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

**K-80† PPN keluaran.** Terutang pada bulan tagihan, atau pada bulan uang diterima untuk kas prabayar E10 dan uang muka kontrak E8. Dasar per kanal:
- kanal E10: jumlah atas paket dari (tagihan terbit + kas diterima di muka) × (1 − porsi penjualan internal E10) (K-222);
- kanal E8: (dasar tagihan + uang muka kontrak diterima bulan itu) × (1 − porsi penjualan internal kanal itu) (K-19 butir 6).

Dasar ini **tidak** sama dengan pendapatan neto: dasar prabayar E10 adalah kas diterima, pendapatan kedaluwarsa tidak dikenai PPN lagi, dan pendapatan E8 yang diakui dari uang muka tidak dikenai PPN lagi. Saldo pembuka uang muka kontrak E8 dianggap sudah dipungut PPN-nya sebelum horizon, jadi tidak pernah masuk dasar ini (K-19).

PPN keluaran = (jumlah atas kanal dari (dasar × porsi kena PPN kanal itu) + penagihan ulang biaya perjalanan E8 (K-15, seluruhnya, tanpa porsi)) × tarif PPN. Dasar yang negatif menghasilkan PPN negatif untuk kanal itu. Hasil pelepasan aset tidak dikenai PPN keluaran.
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. Dasar terdiri atas:
- pembelian engine bersih: pembelian bahan E8 (K-24) + pembelian perangkat E10 (K-228) + biaya pasokan E10 (K-229a) − penjualan internal (K-242). Karena biaya pasokan sama dengan penjualan internal, angka ini = pembelian bahan E8 + pembelian perangkat E10;
- dasar pembelian non-bahan;
- belanja modal register aset (K-61);
- dasar PPN masukan engine tanpa utang: pengadaan perangkat dipasang E10 (K-228).

Dasar pembelian non-bahan = 14 pos beban umum tunai + overhead tunai engine (K-66) + pengiriman (K-40) + promosi + listing + beban penjualan engine kecuali amortisasi komisi E10 (K-44). PPN masukan = dasar × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan. Satu porsi berlaku untuk semua jenis pembelian.

Tidak masuk dasar PPN masukan:
- gaji, upah, BPJS, dan komisi lapis umum;
- pungutan regulator, garansi, penambahan provisi kontrak merugi;
- komisi E10 yang dikapitalisasi dan amortisasinya; biaya tenaga teknologi E10 dan biaya pengembangan E8 yang dikapitalisasi;
- biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi antarperusahaan, penyusutan dan amortisasi, dan pajak.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo bertanda (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96).

**K-83 PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif − rugi fiskal awal tahun (dikompensasikan). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh. Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Jadi beban bulanan bisa negatif bila laba kumulatif turun. Koreksi fiskal positif menambah penghasilan kena pajak. Rugi fiskal awal adalah angka tetap untuk setahun.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL.

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 dan pelunasan PPh 29 dibayar tunai sesuai input bulanan. Utang PPh akhir = awal + beban pajak kini − PPh 25 − PPh 29. Saldo bertanda (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer. Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu; nonkas. Saldo bertanda masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di OPS-74 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = dasar tagihan engine kanal itu bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Dasar tagihan per kanal **bukan** pendapatan neto:
- kanal E10: jumlah tagihan terbit atas paket (K-222) × (1 − porsi penjualan internal E10). Bagian prabayar dan pendapatan yang belum ditagih tidak menimbulkan piutang; lisensi dan pemeliharaan seluruhnya ditagih bulan itu;
- kanal E8: dasar tagihan (K-19 butir 5) × (1 − porsi penjualan internal kanal itu), boleh negatif.

Penagihan ulang biaya perjalanan E8 (K-15) tidak menimbulkan piutang. Cadangan kerugian kanal = saldo piutang kanal × persen cadangan. Beban kerugian piutang = jumlah cadangan akhir − jumlah cadangan bulan lalu (disajikan di beban penjualan). Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.

**K-91† Utang usaha bahan.** Saldo = pembelian engine bersih (K-81: pembelian bahan E8 + pembelian perangkat E10 + biaya pasokan E10 − penjualan internal) bulan itu × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal, pengadaan perangkat dipasang E10, dan kapitalisasi biaya dalam kedua engine tidak menimbulkan utang. Amortisasi komisi E10 tidak masuk dasar ini.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka.** Uang muka pelanggan lapis umum (per kanal) dan uang muka pemasok lapis umum diisi sebagai saldo akhir bulan; perubahannya adalah arus kas operasi. Keduanya **menambah**, bukan menggantikan, saldo prabayar E10 (K-220) dan liabilitas kontrak E8 (K-19). Di masukan ini keduanya kosong.
Input: L1.14.UM_PELANGGAN, L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo bahan E8 (K-25) + persediaan perangkat untuk dijual E10 (K-228). Tidak ada barang dalam proses, barang jadi, atau penyisihan penurunan nilai.

**K-95† Aset modal kerja.** (Piutang dana talangan tidak dipakai di OPS-74; input L1.14.TALANGAN dan L1.14.HARI_TAGIH_TALANGAN kosong.) Aset modal kerja = piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain engine + piutang talangan (nol) + uang muka pemasok lapis umum + biaya dibayar di muka + PPh final dibayar di muka (nol).

**Aset operasi lain engine** (K-243):
- E10: pendapatan belum ditagih (K-221), aset kontrak bundel (K-215a), dan aset biaya memperoleh kontrak (K-223);
- E8: aset kontrak (K-19) dan uang muka dinas (K-26).

**PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap di liabilitas modal kerja sebagai angka negatif (K-96).

**K-96† Liabilitas modal kerja.** Liabilitas modal kerja = utang usaha bahan (K-91) + utang lain-lain + uang muka pelanggan lapis umum + akrual + utang THR + utang gaji (K-56) + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi umum + liabilitas operasi lain engine.

**Liabilitas operasi lain engine** (K-243):
- E10: saldo prabayar (K-220), aktivasi ditangguhkan (K-215b), utang pungutan regulator (K-224), provisi garansi, dan provisi kontrak merugi (K-229d);
- E8: liabilitas kontrak (K-19).

Saldo PPN atau PPh yang lebih bayar masuk sebagai angka negatif dan mengurangi pos ini.

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-242: jumlah pendapatan neto kedua engine + penagihan ulang biaya perjalanan E8 − penjualan internal)
- − Beban pokok penjualan (K-242: beban pokok E10 + beban pokok E8 − penjualan internal)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain − beban provisi umum − **beban penelitian dan pengembangan E10** (K-229b)
- = Laba usaha
- − Beban keuangan bersih: bunga pinjaman + bunga sewa − pendapatan bunga − laba selisih kurs
- = Laba sebelum pajak
- − Pajak (K-87)
- = Laba bersih
- \+ Penghasilan komprehensif lain
- = Laba komprehensif

Pendapatan bunga dan lain-lain diterima atau dibayar tunai di bulan yang sama.
Input: L1.15.LAIN_LAIN, L1.15.PDPT_BUNGA.

**K-101† Penyusutan total dan EBITDA.** Penyusutan total = penyusutan semua aset tetap register + penyusutan aset hak guna + amortisasi perangkat lunak E10 (K-229c) + penyusutan perangkat dipasang E10 (K-228) + amortisasi aset pengembangan E8 (K-28). Jumlah ini adalah **seluruh** penyusutan yang terjadi bulan itu, termasuk yang dibebankan lewat pool dan beban kapasitas menganggur. EBITDA = laba usaha + penyusutan total. Amortisasi biaya dibayar di muka bukan bagian penyusutan.

**K-102† Neraca.**
- Jumlah aset terdiri atas:
  - kas dan aset modal kerja (K-95);
  - nilai buku aset tetap register, aset dalam penyelesaian, dan aset hak guna;
  - aset tetap engine: perangkat lunak dalam pengembangan dan siap pakai E10 (K-229c) + nilai buku perangkat dipasang E10 (K-228) + aset pengembangan E8 (K-28);
  - saldo pajak tangguhan neto (**bertanda**, K-85; saldo negatif mengurangi jumlah aset);
  - kas dibatasi dan nilai wajar derivatif (nol, K-68).
- Jumlah liabilitas = liabilitas modal kerja (K-96) + pinjaman (berjangka dan revolver) + liabilitas sewa. Liabilitas pajak tangguhan tidak disajikan tersendiri.
- Ekuitas = modal disetor + saldo laba + akumulasi penghasilan komprehensif lain.

Aset harus sama dengan liabilitas + ekuitas setiap bulan.

**K-103† Arus kas metode tidak langsung.**
- **Operasi** = laba bersih
  - \+ penyusutan total (K-101)
  - \+ beban pajak tangguhan
  - − laba pelepasan aset
  - − kenaikan aset modal kerja (K-95, termasuk persediaan, piutang neto, pendapatan belum ditagih, aset kontrak bundel, aset komisi, aset kontrak E8, uang muka dinas, dan biaya dibayar di muka)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - \+ penyesuaian pengukuran kembali imbalan kerja (pos nonkas yang ikut mengubah liabilitas imbalan kerja)
  - − laba selisih kurs nonkas
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif

  Karena itu pos-pos berikut berada di arus kas operasi:
  - bunga pinjaman, bunga sewa, dan pajak;
  - PPN atas pembelian, termasuk PPN atas belanja modal dan perangkat dipasang;
  - kas prabayar dan aktivasi E10, uang muka kontrak E8 beserta PPN-nya;
  - komisi E10 yang dikapitalisasi;
  - klaim garansi, pemakaian provisi kontrak merugi, dan setoran pungutan;
  - pembayaran biaya dibayar di muka.

  Biaya SDM yang dikapitalisasi (E10 dan E8) tidak ada di laba bersih dan tidak ada di operasi; ia muncul di investasi.
- **Investasi** = hasil pelepasan aset tetap register − belanja modal register (tanpa PPN) − biaya tenaga teknologi dikapitalisasi E10 (K-229b) − pengadaan perangkat dipasang E10 (K-228) − biaya pengembangan dikapitalisasi E8 (K-28).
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

## O. Pos rincian, akun TB laba rugi, dan pos memo

### O.1 Definisi pos rincian (`POS-RINCI.csv`)

Setiap pos rincian dihitung per bulan menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L2.E8.JAM_TERSEDIA | Jam tersedia reguler per peran (K-10) = (orang bulanan peran + pekerja harian) × jam kerja per hari × (hari kerja − hari tidak hadir); **tidak** termasuk jam lembur terencana. |
| L2.E8.VOL_KERJA_P | Unit dikerjakan per lini jasa (K-12) = unit ditagih setelah skenario + unit tanpa tagihan; **tidak** termasuk permintaan yang ditolak. |
| L2.E8.PDPT_NETO | Pendapatan neto E8 per lini dan kanal (K-16) = kotor − diskon kontrak − potongan SLA; **tidak** termasuk penagihan ulang biaya perjalanan dan **tidak** dikurangi penjualan internal. |
| L2.E8.PDPT_TAGIH_DINAS | Penagihan ulang biaya perjalanan per lini (K-15) = biaya perjalanan dinas lini × porsi ditagih ulang × (unit ditagih ÷ unit dikerjakan), tanpa PPN; **tidak** termasuk perjalanan untuk unit tanpa tagihan dan **tidak** masuk pendapatan neto per kanal. |
| L2.E8.ASET_BELUM_TAGIH | Saldo aset kontrak E8 per kanal (K-19 butir 1) = pendapatan neto kanal × hari belum ditagih ÷ hari kalender; **tidak** dikurangi porsi internal. |
| L2.E8.DIAKUI_DARI_MUKA | Pendapatan diakui dari uang muka kontrak per kanal (K-19 butir 3), paling besar pendapatan neto kanal bulan itu; **tidak** termasuk uang muka yang masih tersisa sebagai liabilitas. |
| L2.E8.TAGIHAN | Dasar tagihan E8 per kanal (K-19 butir 5) sebelum porsi internal dan sebelum PPN, boleh negatif; **tidak** termasuk penagihan ulang biaya perjalanan dan uang muka kontrak diterima. |
| L2.E8.JAM_DIBUTUHKAN | Jam dibutuhkan per peran (K-21): tertagih + tanpa tagihan + revisi + mutu + tunggu; **tidak** dibatasi jam kapasitas. |
| L2.E8.UTIL_PENENTU | Utilisasi total terbesar di antara peran E8 (K-21), penyebut jam tersedia reguler; **tidak** memakai jam lembur. |
| L2.E8.TERSERAP_PCT | Porsi kapasitas orang terserap (K-21) = min(1; jam dibutuhkan semua peran ÷ jam kapasitas semua peran termasuk lembur); **tidak** sama dengan utilisasi peran penentu. |
| L2.E8.HARGA_RATA | Harga rata-rata tertimbang bahan per satuan (K-25) dari saldo awal bulan dan pembelian bulan itu; **tidak** sama dengan harga beli bulan itu bila stok awal berharga lain. |
| L2.E8.KAPITAL_PENGEMBANGAN | Biaya pengembangan dikapitalisasi E8 (K-28) = (SDM TIDAK_LANGSUNG + STAF_PABRIK) × porsi bersama E8 × porsi dikapitalisasi; **tidak** termasuk kapitalisasi perangkat lunak E10. |
| L2.E8.AMORT_PENGEMBANGAN | Amortisasi aset pengembangan E8 (K-28), cicilan mulai bulan kapitalisasi; **tidak** termasuk amortisasi perangkat lunak E10; amortisasi saldo pembuka nol karena sisa masanya kosong. |
| L2.E8.UPAH_VARIABEL | Upah harian E8 (K-52) = jam pekerja harian semua peran × tarif jam harian × indeks upah × (1 + skenario upah); **tidak** termasuk gaji bulanan, lembur, BPJS, dan biaya shift (tidak ada shift). |
| L2.E8.OVH_GERAK | Bagian pool mengikuti kegiatan per lini (K-29a) dari pool 4, 5, 7; **tidak** termasuk bagian dasar pool itu dan tidak terkena faktor serap. |
| L2.E8.IDLE | Beban kapasitas menganggur E8 (K-31, K-32); **tidak** termasuk beban tenaga menganggur (K-33) dan beban menganggur E10. |
| L2.E8.UPAH_PRODUK | Upah langsung per lini (K-33) = SDM LANGSUNG × porsi bersama E8 × porsi terserap × porsi jam orang lini; **tidak** termasuk beban tenaga menganggur dan bagian E10. |
| L2.E8.BENCH | Beban tenaga menganggur (K-33) = SDM LANGSUNG × porsi bersama E8 × (1 − porsi terserap); **tidak** termasuk beban kapasitas menganggur overhead. |
| L2.E8.IF_DASAR_PPN | Dasar PPN keluaran E8 per kanal (K-19 butir 6) = (dasar tagihan + uang muka kontrak diterima bulan itu) × (1 − porsi internal); **sebelum** porsi kena PPN dan **bukan** PPN-nya; **tidak** termasuk penagihan ulang biaya perjalanan, saldo pembuka uang muka, dan dasar PPN E10 (kanal milik E10 nol). |
| L2.E8.HPP | Beban pokok per lini jasa E8 (K-37): bahan + upah langsung + perjalanan dinas + subkontraktor + biaya lain + overhead; **tidak** termasuk beban menganggur, tenaga menganggur, dan amortisasi pengembangan. |
| L2.E8.IF_PDPT_INTERNAL | Penjualan internal E8 (K-242) = pendapatan neto kanal implementasi × porsi internal; **tidak** termasuk penagihan ulang biaya perjalanan. |
| L2.E10.PEL_TAGIH | Pelanggan ditagih per paket dan kanal (K-211 butir 4); **tidak** sama dengan pelanggan akhir (pelanggan baru hanya sebesar porsi bulan ditagih). |
| L2.E10.PDPT_PAKAI | Pendapatan pemakaian berjenjang (K-213) = pelanggan ditagih × tagihan per pelanggan; **tidak** termasuk paket tetap, kompensasi, dan diskon. |
| L2.E10.PDPT_KOMPENSASI | Kompensasi tarif (K-214a) = volume tertagih × kompensasi per transaksi; **tidak** dikurangi diskon atau kredit SLA. |
| L2.E10.PDPT_PEMELIHARAAN | Pendapatan pemeliharaan per paket dan kanal (K-215 butir 5) dari lisensi terpasang bulan lalu **kanal yang sama**; **tidak** memakai pelanggan pemeliharaan. |
| L2.E10.PDPT_PERANGKAT | Pendapatan perangkat bundel pada penyerahan (K-215a butir 3) = unit bundel × harga hasil alokasi; **tidak** sama dengan perangkat ditagih dan tidak dikurangi realisasi. |
| L2.E10.ASET_BUNDEL | Saldo aset kontrak bundel akhir (K-215a butir 6); **tidak** termasuk pendapatan belum ditagih. |
| L2.E10.PDPT_AKTIVASI | Pendapatan aktivasi (K-215b) = saldo ditangguhkan bulan lalu ÷ umur pelanggan; **tidak** termasuk aktivasi ditagih bulan itu. |
| L2.E10.PDPT_NETO | Pendapatan neto E10 per paket dan kanal (K-216): kotor (termasuk kompensasi, lisensi, pemeliharaan, perangkat, aktivasi, kedaluwarsa) − diskon − kredit SLA − realisasi bundel; **tidak** dikurangi pungutan regulator. |
| L2.E10.SALDO_MUKA | Saldo prabayar akhir (K-220); **tidak** termasuk aktivasi ditangguhkan. |
| L2.E10.TAGIH | Tagihan terbit selain prabayar (K-222), sebelum PPN dan porsi internal; **tidak** termasuk kas prabayar diterima. |
| L2.E10.ASET_KOMISI | Saldo aset biaya memperoleh kontrak (K-223); **tidak** termasuk komisi lapis umum (K-41) dan komisi perpanjangan. |
| L2.E10.PUNGUTAN | Pungutan regulator per paket dan kanal (K-224) = pendapatan kotor × persen kanal; **tidak** dihitung dari pendapatan neto. |
| L2.E10.HPP_PERANGKAT | Beban pokok perangkat bundel terjual per jenis (K-228 butir 3) = unit dijual × harga rata-rata; **tidak** termasuk pengadaan perangkat dipasang. |
| L2.E10.ASET_PERANGKAT | Nilai buku perangkat dipasang akhir per jenis (K-228 butir 5); **tidak** termasuk persediaan perangkat untuk dijual. |
| L2.E10.KAPITAL_TOTAL | Biaya tenaga teknologi dikapitalisasi E10 (K-229b butir 3), semua fase; **tidak** termasuk kapitalisasi E8. |
| L2.E10.RD_TOTAL | Beban penelitian dan pengembangan E10 (K-229b butir 4), semua fase; **tidak** termasuk jam operasi layanan. |
| L2.E10.ASET_PL_SIAP | Saldo perangkat lunak siap pakai akhir (K-229c) = awal + rilis − amortisasi; **tidak** termasuk perangkat lunak dalam pengembangan. |
| L2.E10.OVH_PLAN | Overhead per paket E10 (K-235): alokasi delapan pool + bagian mengikuti kegiatan; **tidak** termasuk biaya per pemakaian, dukungan, pungutan, garansi, dan beban menganggur. |
| L2.E10.IDLE | Beban kapasitas menganggur E10 (K-234, K-235); **tidak** termasuk beban menganggur E8. |

### O.2 Isi akun TB laba rugi

Saldo TB akun laba rugi = jumlah arus Januari sampai bulan itu (tidak ada saldo pembuka laba rugi). Tanda mengikuti `KONTRAK.md`: debit positif, kredit negatif; pendapatan bersaldo kredit, akun potongan bersaldo debit. TB **tidak** memuat eliminasi penjualan internal: pendapatan jasa E8 dan biaya pasokan E10 dicatat sebelum eliminasi (K-242). TB juga disusun menurut sifat: biaya SDM, penyusutan, dan overhead tunai dicatat di akun sifatnya walaupun angka yang sama sudah masuk beban pokok per lini atau per paket atau beban riset. Biaya SDM yang dikapitalisasi kedua engine dikurangkan lewat akun KAPITALISASI_BIAYA; akun SDM-nya sendiri tetap penuh. Beban kapasitas menganggur, beban tenaga menganggur, dan beban penelitian dan pengembangan dicatat lagi di akunnya sendiri walaupun isinya sudah ada di akun sifat. Karena itu jumlah semua akun laba rugi TB = −(laba bersih kumulatif) + saldo akun IDLE + saldo akun K8_BENCH + saldo akun K14_BEBAN_RD; laba rugi laporan dihitung dari K-100, bukan dari jumlah akun.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| K8_PDPT_JASA | E8 | pendapatan **kotor** semua lini dan kanal (K-13), termasuk bagian internal |
| POTONGAN | E8 | diskon kontrak (K-14) |
| K8_POT_SLA | E8 | potongan SLA (K-14) |
| K8_PDPT_ULANG | E8 | penagihan ulang biaya perjalanan (K-15) |
| K8_DINAS, K8_SUBKON, K8_LAIN | E8 | perjalanan dinas, subkontraktor, biaya langsung lain (K-26, K-27) |
| K8_BENCH | E8 | beban tenaga menganggur (K-33) |
| K8_HPP | E8 | nilai bahan yang dipakai saja, semua lini (K-25), debit; **tidak** memuat upah, perjalanan, overhead, dan unsur beban pokok lain |
| K8_OVH_PEML_ALAT, K8_OVH_KENDARAAN, K8_OVH_UTIL_OPS | E8 | pool 4, 5, 7: bagian dasar + bagian mengikuti kegiatan |
| K8_OVH_LISENSI, K8_OVH_ASURANSI_OPS, K8_OVH_PELATIHAN, K8_OVH_PEML_FASILITAS | E8 | pool 6, 8, 9, 10 |
| K18_BEBAN_AMORT_PENGEMBANGAN | E8 | amortisasi aset pengembangan (K-28) |
| KAPITALISASI_BIAYA | E10 + E8 | pengurang beban, **kredit**: biaya tenaga teknologi dikapitalisasi E10 (K-229b butir 3) + biaya pengembangan dikapitalisasi E8 (K-28); **tidak** termasuk komisi E10 yang dikapitalisasi dan pengadaan perangkat |
| JUAL_KHUSUS | E8 | beban penjualan khusus (K-18) |
| IDLE | E10 + E8 | beban kapasitas menganggur E10 (K-234) + E8 (K-31) |
| VARIANS | E10 + E8 | nol di bulan BP |
| K14_PDPT_LANGGANAN, K14_PDPT_PEMAKAIAN | E10 | pendapatan paket tetap (K-212) dan pemakaian (K-213) |
| K14_PDPT_KOMPENSASI | E10 | kompensasi tarif (K-214a) |
| K14_PDPT_LISENSI, K14_PDPT_PEMELIHARAAN | E10 | lisensi dan pemeliharaan, kedua kanal (K-215) |
| K14_PDPT_PERANGKAT, K14_POT_BUNDEL | E10 | pendapatan perangkat dan realisasi aset kontrak bundel (K-215a) |
| K14_PDPT_AKTIVASI | E10 | pendapatan aktivasi (K-215b) |
| K14_PDPT_KEDALUWARSA | E10 | pendapatan saldo prabayar kedaluwarsa (K-220) |
| K14_POT_DISKON, K14_POT_SLA | E10 | diskon dan kredit SLA (K-214) |
| K14_HPP_PEMAKAIAN, K14_HPP_DUKUNGAN | E10 | biaya per pemakaian dan dukungan (K-229) |
| K14_HPP_PASOKAN | E10 | biaya pasokan dari E8 (K-229a), **sebelum** eliminasi |
| K14_HPP_PERANGKAT, K14_PENY_PERANGKAT | E10 | beban pokok perangkat dijual dan penyusutan perangkat dipasang (K-228) |
| K14_AMORT_PL | E10 | amortisasi perangkat lunak (K-229c) |
| K14_BEBAN_GARANSI, K14_HPP_PUNGUTAN, K14_HPP_RUGI | E10 | beban garansi, pungutan regulator, penambahan provisi kontrak merugi (K-229d, K-224) |
| K14_HPP_KARTU | E10 | nol (hanya pembanding aktual) |
| K14_BEBAN_RD | E10 | beban penelitian dan pengembangan (K-229b) |
| K14_KOMISI_AMORT, K14_KOMISI_PERP | E10 | amortisasi komisi dan komisi perpanjangan (K-223) |
| K14_OVH_PUSAT_DATA, K14_OVH_PEML_PLATFORM | E10 | pool 5 dan 7: bagian dasar + bagian mengikuti kegiatan |
| K14_OVH_KEAMANAN, K14_OVH_ASURANSI | E10 | pool 6 dan 8 |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | kelima kelompok, sebelum dibagi ke engine dan sebelum kapitalisasi (K-51 sampai K-55) |
| UPAH_HARIAN | lapis umum, dari E8 | upah harian E8 (K-52) |
| IMBALAN, PROMOSI, CKPN_BEBAN, AMORT_PREPAID, JASA_MANAJEMEN | lapis umum | K-57, K-42, K-90, K-65, K-45 |
| GA_SEWA_KANTOR sampai GA_LAIN_UMUM | lapis umum | 14 pos beban umum tunai (K-45) |
| PENY, PENY_ROU | lapis umum | penyusutan register dan aset hak guna, semua tujuan (K-62, K-64) |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | K-70, K-71, K-64, K-100 |
| LABA_JUAL_ASET, LAIN_LAIN, PROVISI_BEBAN | lapis umum | K-63, K-100, K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83, K-85 |
| KIRIM, KOMISI, LISTING, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | lapis umum | nol di masukan ini |

### O.3 Pos memo yang tidak memengaruhi laporan

Pos analisis berikut adalah memo, rasio, cek, atau penjumlah ulang. Pos ini tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo di E8:** jam alat tersedia, utilisasi alat, dan cek kapasitas alat; jam menganggur, utilisasi tertagih, dan utilisasi total per peran; nama peran penentu; cek kapasitas jam orang; kebutuhan orang per peran; cek pembagian orang ke peran (tidak nol di masukan ini, K-10); tarif bersih, biaya, upah, dan margin per unit ditagih; markup atas biaya tenaga; rasio biaya SDM langsung terhadap pendapatan; bagian variabel beban pokok; cek mutasi bahan dan cek alokasi.

**Memo di E10:**
- ARR = pelanggan akhir × harga paket setelah skenario × 12. ARR awal = pelanggan akhir bulan lalu × harga paket bulan lalu × 12; untuk Januari harga bulan lalu dibaca dari saldo awal. ARR hilang = pelanggan berhenti × harga bulan lalu × 12. Ekspansi = (pelanggan bulan lalu − berhenti) × (harga bulan itu − harga bulan lalu) × 12. Retensi pendapatan neto per paket = (ARR awal − ARR hilang + ekspansi) ÷ ARR awal; untuk paket lisensi ARR awal nol, sehingga retensinya nol (pembagi dijaga; lihat P(b)).
- Pendapatan berulang (K-216) dan pendapatan pascabayar (K-221) sebagai angka tersendiri.
- Laba kotor langsung per pelanggan; bagian variabel beban pokok dan overhead variabel per paket.
- Utilisasi dan segmen penentu (K-230); volume tertagih total; susut dan persen susut (K-229a, tidak bermakna).
- Kebutuhan orang tenaga teknologi (K-229b).
- Cek: kapasitas segmen, kapitalisasi tidak melebihi biaya SDM, alokasi habis, mutasi perangkat.

**Memo di lapis khusus:** pendapatan langganan (paket tetap + pemakaian + kompensasi), lisensi, pemeliharaan, implementasi; kredit SLA kedua engine (kredit SLA E10 + potongan SLA E8); pendapatan neto kedua engine dan beban pokok kedua engine **sebelum** eliminasi internal (tidak sama dengan pendapatan bersih dan beban pokok laporan); ARR, retensi, ARR hilang, nilai perpanjangan; utilisasi konsultan; aset kontrak dan liabilitas kontrak total; piutang, hari piutang, cadangan kerugian; saldo dan amortisasi perangkat lunak, beban riset, rasio kapitalisasi; biaya hosting, dukungan, implementasi; aset dan beban komisi; provisi kontrak merugi, provisi dan beban garansi; memo di luar laba kotor; laba kotor per pelanggan; margin pemeliharaan; tagihan total dan tagihan dibayar di muka; cek porsi biaya bersama (porsi E10 + porsi E8 − 1, nol) dan cek kepemilikan kanal (nol).

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai:
- E8: jam tertagih, jam dibayar, pendapatan, pemakaian bahan, biaya layanan, dan biaya SDM langsung menurut buku besar atau rekap; upah per lini menurut kartu biaya.
- E10: pelanggan dan pendapatan menurut sistem billing; saldo diterima di muka, persediaan perangkat, amortisasi, dan aset komisi menurut buku besar; susut menurut meter.
- Lapis khusus: liabilitas kontrak menurut billing, aset kontrak menurut tonggak, tagihan cloud, perangkat lunak menurut buku besar, konfirmasi piutang, pendapatan menurut timesheet.

Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E8.JAM_TERTAGIH_AKTUAL, L2.E8.JAM_DIBAYAR_AKTUAL, L2.E8.PDPT_GL, L2.E8.PAKAI_GL, L2.E8.BIAYA_SDM_GL, L2.E8.UPAH_KARTU, L2.E10.PEL_BILLING, L2.E10.PDPT_BILLING, L2.E10.SALDO_MUKA_GL, L2.E10.PERSEDIAAN_GL, L2.E10.AMORT_GL, L2.E10.ASET_KOMISI_GL, L2.E10.SUSUT_METER, L3.OPS74.LIAB_KONTRAK_TAGIHAN, L3.OPS74.ASET_KONTRAK_TONGGAK, L3.OPS74.TAGIHAN_CLOUD, L3.OPS74.PL_DEV_GL, L3.OPS74.PL_SIAP_GL, L3.OPS74.PIUTANG_KONFIRMASI, L3.OPS74.PDPT_TIMESHEET.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`). Lingkup `E10` dan `E8` mengisi dimensi engine itu; isinya menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1, E10, E8 | `langganan perusahaan`, `langganan usaha kecil dan menengah`, `lisensi perpetual`, `pemeliharaan dan dukungan berulang`, `implementasi dan kustomisasi`, `dukungan berbayar berbasis jam` (urutan ini, sama di ketiga lingkup) | K-240; tiap engine hanya mengisi kanal miliknya |
| paket `o` | E10 | `paket langganan perusahaan`, `paket langganan usaha kecil dan menengah`, `paket lisensi perpetual dengan pemeliharaan` | K-210 |
| jenjang `t` | E10 | `jenjang dasar`, `jenjang tambahan` | urut dari volume rendah ke tinggi (K-213) |
| perangkat `v` | E10 | `perangkat gerbang pelanggan`, `perangkat akses pelanggan` | K-215a, K-228 |
| segmen `w` | E10 | `kluster server utama`, `kluster penyewa bersama` | K-230 |
| jenis biaya `y` | E10 | `hosting cloud per penyewa`, `lisensi pihak ketiga per pengguna`, `bagi hasil mitra`, `konektivitas dan interkoneksi` | K-229; `hosting cloud per penyewa` dirujuk memo lapis khusus, nama wajib persis |
| fase `h` | E10 | `riset`, `pengembangan`, `pemeliharaan` | K-229b |
| pool `g` | E10 | `biaya SDM operasi layanan`, `upah tidak langsung`, `gaji staf layanan`, `penyusutan fasilitas layanan`, `pusat data dan kolokasi`, `keamanan siber dan kepatuhan`, `pemeliharaan platform dan jaringan`, `asuransi layanan dan tanggung gugat` | delapan pool K-231, **berurutan** |
| peran `r` | E8 | `konsultan implementasi`, `analis bisnis`, `manajer proyek` | K-10 |
| lini jasa `p` | E8 | `implementasi dan kustomisasi`, `dukungan berbayar berbasis jam` | K-12 |
| bahan `m` | E8 | `lisensi alat bantu proyek` | K-23 |
| sumber daya `s` | E8 | `lingkungan uji dan staging` | K-11 |
| pool `g` | E8 | `upah tidak langsung`, `gaji staf penyelia`, `penyusutan peralatan layanan`, `pemeliharaan dan kalibrasi peralatan`, `kendaraan operasional`, `akreditasi dan lisensi layanan`, `utilitas operasi`, `asuransi operasi dan tanggung gugat`, `pelatihan dan sertifikasi personel`, `pemeliharaan fasilitas operasi` | sepuluh pool K-29, **berurutan** |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan dan umum` | K-45 |
| aset `a` | L1 | lima aset; atribut `L1.11.TUJUAN` = PABRIK untuk server dan perangkat jaringan, perangkat kerja konsultan, dan kluster server baru; JUAL untuk kendaraan operasional; UMUM untuk peralatan kantor | K-60 sampai K-63 |
| sewa `l` | L1 | `kantor operasi sewa`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E10.PAKET, L2.E10.KANAL, L2.E10.JENJANG, L2.E10.PERANGKAT, L2.E10.SEGMEN, L2.E10.JENIS_BIAYA, L2.E10.FASE, L2.E10.POOL, L2.E8.PERAN, L2.E8.JASA, L2.E8.KANAL, L2.E8.BAHAN, L2.E8.SUMBER_DAYA, L2.E8.POOL (diisi lewat `anggota.csv` lingkup engine); L3.OPS74.PAKET_E10, L3.OPS74.KANAL_E10, L3.OPS74.JENJANG_E10, L3.OPS74.PERANGKAT_E10, L3.OPS74.SEGMEN_E10, L3.OPS74.JENIS_BIAYA_E10, L3.OPS74.FASE_E10, L3.OPS74.POOL_E10, L3.OPS74.PERAN_E8, L3.OPS74.JASA_E8, L3.OPS74.KANAL_E8, L3.OPS74.BAHAN_E8, L3.OPS74.SUMBER_DAYA_E8 (catatannya diganti `anggota.csv`).

Hal yang berlaku untuk tabel di atas:
- Nama pool yang sama di kedua engine (`upah tidak langsung`) adalah pool yang berbeda; porsi variabel diisi per engine menurut nama.
- Isian berdimensi `o,c` hanya bermakna pada pasangan paket dan kanal yang sesuai (B.2). Harga lisensi diisi untuk kanal `lisensi perpetual` **dan** `pemeliharaan dan dukungan berulang` (K-215).
- Engine tidak punya atribut teks pada anggotanya.

**(b) Pembagi yang bisa nol pada masukan ini.**

Pembagi yang **dijaga** (bila nol, hasilnya nol):
- harga rata-rata perangkat dan bahan (stok + pembelian nol); di masukan ini tidak nol;
- alokasi pool bila jumlah basis nol (K-32, K-235); utilisasi segmen bila kapasitas kosong; utilisasi peran bila jam tersedia nol; porsi kapasitas terserap bila jumlah jam kapasitas nol (K-21); penagihan ulang perjalanan bila unit dikerjakan lini nol (K-15); amortisasi saldo pembuka aset pengembangan bila sisa masanya kosong (K-28; kosong di masukan ini); rasio memo lapis khusus dan engine.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat). Pada masukan ini semuanya tidak nol:
- E10: umur pelanggan di **setiap** paket (K-215a, K-215b, K-223), termasuk paket lisensi; harga jual berdiri sendiri perangkat + layanan berulang untuk **setiap** pasangan paket dan perangkat (paket lisensi: harga perangkat saja); sisa umur perangkat dipasang; umur manfaat perangkat lunak; jam operasi + jumlah jam fase; utilisasi kapasitas normal E10.
- E8: jumlah jam orang semua lini (K-33); utilisasi kapasitas normal E8 (K-31); masa amortisasi pengembangan (diisi 36).
- Lapis umum: hari kalender (`periode.csv`).

Satu pembagi memo bernilai nol pada masukan ini: retensi pendapatan neto paket lisensi (ARR awal nol). Pembagi itu dijaga, jadi nilainya nol; catatan paket menyebut workbook menampilkan 0/0 di sel itu. Pos itu tidak masuk laporan.

Cabang rumus yang tidak teruji oleh masukan ini didaftar di `tertutup/CATATAN-PENULIS.md`.
