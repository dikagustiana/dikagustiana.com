# KEBIJAKAN AKUNTANSI DAN KONVENSI MODEL: OPS-63 (perusahaan jasa TI: konsultasi berbasis jam, penjualan kembali perangkat dan lisensi, proyek implementasi, dan layanan terkelola)

Paket: lapis 1 umum, dua engine dalam satu entitas, dan lapis khusus OPS-63.
- **E8 (konsultasi, jam tertagih):** jam konsultasi menurut waktu (T&M) dengan tiga peran konsultan dan tenaga lepas; penjualan kembali perangkat keras dan lisensi dengan pengakuan bruto untuk porsi prinsipal dan selisih harga untuk porsi agen; aset pengembangan internal; pool biaya layanan dengan tarif mengikuti kegiatan; beban tenaga menganggur.
- **E7 (proyek, persentase penyelesaian):** proyek harga tetap per milestone dan layanan terkelola berlangganan; uang muka, termin, retensi, pekerjaan tambah (VO), subkontraktor, sewa kapasitas cloud, lisensi dan cloud proyek; pool lapangan dengan tarif mengikuti kegiatan.
- **Aliran antar-engine:** 10% jam konsultasi dijual ke proyek dan dieliminasi (di proyek dicatat sebagai subkontraktor); biaya SDM operasi dan penyusutan bertujuan PABRIK dibagi 65% konsultasi, 35% proyek; keempat kanal dipakai bersama.

Pembaca: penyusun KUNCI. Dibaca bersama `KONTRAK.md`, `DAFTAR-INPUT.csv`, `POS-LAPORAN.csv`, `POS-RINCI.csv`, dan `POS-SALDO.csv`. Masukan (`masukan/`) sudah ada dan tidak boleh diubah; dokumen ini menjelaskan cara menghitung dari masukan itu.

Dokumen ini menjelaskan cara templat menghitung setiap pos, dalam bahasa akuntansi biasa. Setiap kebijakan diberi nomor (K-nn) dan daftar input penggeraknya (id dari `DAFTAR-INPUT.csv`). Kata "bulan itu" berarti bulan yang sedang dihitung; "bulan lalu" berarti bulan sebelumnya, atau saldo pembuka 31 Des 2026 untuk Januari 2027. Bagian A dan F sampai N adalah kebijakan lapis umum; yang isinya **disesuaikan** untuk paket ini diberi tanda † di nomornya, jadi jangan menyalin hitungan paket lain untuk nomor itu tanpa membaca ulang. Bagian B sampai E khusus kedua engine, dengan subjudul per engine: konsultasi (E8) memakai nomor K-10 sampai K-38, proyek (E7) memakai nomor K-110 sampai K-137, dan aliran antar-engine ada di E.3 (K-140 sampai K-145, termasuk urutan hitung). Angka contoh diambil dari masukan atau dihitung darinya; bila berbeda dari `masukan/`, yang berlaku `masukan/`.

Istilah tetap di dokumen ini:
- **kanal** = salah satu dari empat kanal pendapatan paket (K-140): `jam orang (T&M)` dan `perangkat dan lisensi pihak ketiga` milik engine konsultasi, `proyek harga tetap dan milestone` dan `layanan terkelola berlangganan` milik engine proyek;
- **lini jasa** = lini engine konsultasi: jam konsultasi dan implementasi (satuan jam), perangkat keras pihak ketiga dan lisensi pihak ketiga (satuan unit);
- **kontrak** = kontrak engine proyek: proyek harga tetap per milestone ("proyek") dan layanan terkelola berlangganan ("layanan terkelola");
- **jam lingkungan** = jam pemakaian lingkungan pengembangan dan uji, dihitung terpisah di tiap engine;
- **tenaga lepas** = konsultan dibayar per jam di engine konsultasi (di peran konsultan junior).

---

## A. Konvensi umum

**K-01† Satuan dan pembulatan.** Semua nilai uang dalam rupiah penuh, persen sebagai pecahan. Satuan volume konsultasi: **jam** untuk jam konsultasi, **unit** untuk perangkat keras dan lisensi; satuan item proyek: **hari orang**. Penjumlahan lintas satuan (volume jual per kanal, unit dikerjakan untuk pool 6) menjumlahkan apa adanya. Orang, jam, unit, dan hari orang boleh pecahan. Tidak ada pembulatan di langkah antara; hitung dengan presisi penuh dan bulatkan hanya angka akhir yang ditulis di `kunci.csv`. Tarif jam, harga jual dan beli, nilai kontrak, termin, harga subkontraktor, dan tarif sewa adalah nilai **tanpa PPN**.

**K-02† Bulan pertama dan saldo pembuka.** Setiap rujukan ke "saldo bulan lalu" di Januari 2027 memakai saldo pembuka 31 Des 2026 (`saldo_awal.csv`, selaras dengan `tb_awal.csv`). Neraca pembuka seimbang. Perubahan saldo yang dipakai arus kas Januari dihitung dari neraca pembuka itu, pos per pos, termasuk pos modal kerja yang setiap bulannya dihitung ulang dari hari (piutang, utang usaha, utang lain-lain, akrual, utang gaji, utang BPJS, pekerjaan belum ditagih, uang muka perjalanan). Yang tidak diisi di `saldo_awal.csv` bersaldo pembuka nol.

**K-03 Nilai bulan berikut di bulan terakhir.** Beberapa target stok memakai arus bulan berikutnya. Untuk bulan terakhir horizon (Maret 2027), "bulan berikut" diganti nilai bulan itu sendiri.

**K-04 Kosong berarti nol.** Input yang tidak diisi bernilai nol. Batas upah BPJS yang kosong berarti tanpa batas. Blok yang seluruh inputnya kosong tidak menghasilkan angka apa pun (netral).

**K-05† Kalender.** Hari kalender per bulan diambil dari `periode.csv` (Jan 31, Feb 28, Mar 31). Hari kerja = hari kalender − hari libur (11, 9, 9), jadi 20, 19, dan 22 hari. Hari libur mencakup libur nasional **dan** hari tidak bekerja menurut kebijakan perusahaan. Hari kerja dipakai untuk jam tersedia orang dan lingkungan kerja (K-10, K-11, K-125). Semua saldo berbasis hari (piutang, utang, akrual, stok, pekerjaan belum ditagih) memakai hari **kalender**.
Input: L1.1.HARI_LIBUR.

**K-06† Status bulan.** Semua bulan berstatus BP. Baris aktual tidak dipakai, kecuali register aset tetap untuk saldo pembuka (K-60). Varians kedua engine (K-36, K-136) dan semua pembanding aktual bernilai nol pada bulan BP.
Input: L1.1.STATUS.

**K-07† Indeks inflasi dan indeks upah.** Inflasi dan kenaikan upah adalah **tarif per bulan**, diisi pada bulan terjadinya. Indeks bulan t = hasil kali (1 + tarif) dari Januari 2027 sampai dan **termasuk** bulan t; indeks sebelum Januari = 1. Di masukan ini indeks inflasi 1,003; 1,007012; 1,010033036 dan indeks upah 1,07 di ketiga bulan. Semua input berlabel "dasar" dan tarif yang diindeks diisi pada tingkat harga Desember 2026.
- Diindeks inflasi: beban umum dasar (K-45), promosi dasar (K-42), pool tunai dasar dan tarif pool kedua engine (K-29, K-29a, K-129, K-129a), biaya perjalanan (K-26), dan subkontraktor **konsultasi** (K-27).
- Diindeks upah: gaji pokok + tunjangan (K-51) dan tarif jam tenaga lepas (K-52).
- Tidak diindeks (nilai nominal bulan itu): tarif jam dan harga jual, harga beli perangkat, lisensi, dan cloud; anggaran proyek; harga subkontraktor **proyek**; tarif sewa kapasitas; biaya langsung lain; overhead keterlambatan dan biaya transisi; beban penjualan engine; listing; ongkos kirim; penagihan di muka; biaya bersama; imbalan kerja; sewa; angsuran; dan pos lain yang diisi per bulan.

Input: L1.1.INFLASI, L1.1.NAIK_UPAH.

**K-08† Skenario.** Semua input skenario kosong di masukan ini (faktor 1). Bila diisi, faktor (1 + persen skenario) dikalikan ke: volume ditagih konsultasi, tidak termasuk jam tanpa tagihan (K-12), dan bagian volume terpasang proyek dari porsi penyelesaian, tidak termasuk VO (K-113) (SKEN_VOL); harga pengakuan konsultasi (K-13) (SKEN_HARGA; nilai kontrak proyek yang diisi langsung **tidak** terkena); harga beli perangkat, lisensi, dan cloud (K-24, K-121) (SKEN_BAHAN); pool utilitas kedua engine, bagian dasar dan bagian bertarif (K-29, K-29a, K-129, K-129a) (SKEN_ENERGI); dasar upah bulanan dan upah harian (SKEN_UPAH).
Input: L1.17.SKEN_VOL, L1.17.SKEN_HARGA, L1.17.SKEN_BAHAN, L1.17.SKEN_ENERGI, L1.17.SKEN_UPAH.

**K-09† Valuta asing.** Model berbasis rupiah. Tidak ada pembelian valas di kedua engine (K-17, K-117). Revaluasi pinjaman, sewa, dan kas valas hanya timbul bila porsi valas dan kurs diisi; di masukan ini seluruhnya kosong, jadi selisih kurs nol.
Input (kosong): L1.1.KURS, L1.12.PORSI_VALAS, L1.12.PORSI_VALAS_SEWA, L1.12.PORSI_KAS_VALAS.

---

## B. Volume, harga, dan pendapatan

"Per kanal" di bagian engine berarti keempat kanal; angka untuk pasangan yang isiannya kosong bernilai nol. "Bulan berikut" mengikuti K-03: di Maret dipakai angka Maret sendiri. Jam, unit, orang, dan hari orang boleh pecahan; tidak ada pembulatan di langkah mana pun.

### B.1 Engine konsultasi (E8)

**K-10 Tenaga langsung per peran dan jam tersedia.** Per peran:
- Orang bulanan peran = jumlah orang kelompok LANGSUNG (K-50, 130 orang) × porsi peran (senior 0,13; menengah 0,22; junior 0,30), yaitu 16,9; 28,6; 39 orang. Jumlah porsi peran 0,65, bukan 1: sisanya tim proyek (E7).
- Tenaga lepas peran diisi langsung (3 orang, hanya konsultan junior).
- Hari hadir per orang = hari kerja bulan itu (K-05) − hari tidak hadir per orang peran itu (senior 1,5 hari; menengah dan junior 1 hari). Berlaku juga untuk tenaga lepas.
- Jam tersedia reguler = (orang bulanan peran + tenaga lepas peran) × 8 jam per hari × hari hadir per orang. Januari senior: 16,9 × 8 × 18,5 = 2.501,2 jam; junior: 42 × 8 × 19 = 6.384 jam.
- Jam kapasitas = jam tersedia reguler + jam lembur peran itu (40; 80; 120 jam). Jam lembur di sini **hanya menambah kapasitas**; biaya lembur dihitung lewat persen lembur di K-51 dan tidak bergantung pada jam ini.
- Jam tenaga lepas = tenaga lepas peran × 8 × hari hadir per orang (456; 432; 504 jam). Angka ini dasar upah harian (K-52); ia jam **tersedia**, bukan jam terpakai.

Input: L3.OPS63.PORSI_PERAN_E8 (mengisi L2.E8.PORSI_PERAN), L3.OPS63.HC_HARIAN_E8 (mengisi L2.E8.HC_HARIAN_R), L3.OPS63.JAM_HARI_E8 (mengisi L2.E8.JAM_SHIFT), L3.OPS63.HARI_ABSEN_E8 (mengisi L2.E8.HARI_ABSEN), L3.OPS63.JAM_LEMBUR_E8 (mengisi L2.E8.JAM_LEMBUR), L1.1.HARI_LIBUR.

Di seluruh bagian B sampai E, id L2 yang disebut "mengisi" diisi lewat id L3 di depannya dan tidak punya isian sendiri.

**K-11 Lingkungan kerja internal.** Jam lingkungan tersedia = 4 unit × 22 jam per hari × hari kerja × (1 − waktu henti 5%). Angka ini **tidak membatasi volume dan tidak menimbulkan biaya**; ia hanya dipakai utilisasi alat dan cek kapasitas (memo). Jam lingkungan yang dibutuhkan per lini (K-22) menjadi dasar alokasi pool.
Input: L3.OPS63.UNIT_ALAT_E8 (mengisi L2.E8.UNIT_ALAT), L3.OPS63.JAM_OPERASI_ALAT_E8 (mengisi L2.E8.JAM_OPERASI_ALAT), L3.OPS63.HENTI_ALAT_E8 (mengisi L2.E8.HENTI_ALAT_PCT).

**K-11a Shift tambahan.** Engine konsultasi **tidak punya** blok shift: tidak ada shift cadangan, biaya shift, atau pembulatan ke atas. Jam dibutuhkan yang melebihi kapasitas tidak dibatasi dan tidak menimbulkan biaya tambahan; ia hanya memunculkan cek kapasitas (memo).

**K-12 Volume.** Per lini jasa × kanal, berurutan:
1. Volume dilayani dan ditagih = permintaan − permintaan yang tidak dilayani (di masukan hanya 200 jam konsultasi di Maret: 10.600 − 200 = 10.400).
2. Volume setelah skenario = butir 1 × (1 + skenario volume). Inilah "unit terjual" lapis umum (per kanal: jumlah atas lini; jam, unit perangkat, dan unit lisensi dijumlah apa adanya).
3. Volume dikerjakan tanpa tagihan diisi langsung (jam konsultasi 150; 120; 180) dan tidak terkena skenario volume.

Per lini jasa: unit ditagih = jumlah butir 2; unit tanpa tagihan = jumlah butir 3; **unit dikerjakan** = keduanya dijumlah (jam konsultasi 9.950; 7.120; 10.580).
Pendapatan memakai unit ditagih; jam orang, jam lingkungan, perangkat dan lisensi yang dipakai, perjalanan, dan subkontraktor memakai unit dikerjakan. Volume **tidak** dibatasi kapasitas orang. Volume perangkat dan lisensi di sini memuat porsi prinsipal **dan** porsi agen.
Input: L3.OPS63.PERMINTAAN_E8 (mengisi L2.E8.PERMINTAAN), L3.OPS63.TOLAK_UNIT_E8 (mengisi L2.E8.TOLAK_UNIT), L3.OPS63.VOL_TAK_TAGIH_E8 (mengisi L2.E8.VOL_TAK_TAGIH).

**K-13 Harga pengakuan dan pendapatan kotor.** Pendapatan diakui pada bulan jam dikerjakan atau barang diserahkan. Harga pengakuan per unit, tanpa PPN dan tidak diindeks:
- jam konsultasi (hanya kanal `jam orang (T&M)`): tarif jam 420.000;
- perangkat keras (hanya kanal `perangkat dan lisensi pihak ketiga`): harga jual − (1 − porsi prinsipal) × harga beli bulan itu. Porsi prinsipal 0,8: 80.000.000 − 0,2 × 68.000.000 = 66.400.000 di Januari dan Februari, 66.100.000 di Maret (harga beli 69,5 juta);
- lisensi (kanal yang sama): harga jual − (1 − porsi prinsipal) × harga beli; porsi prinsipal 0,25: 4.000.000 − 0,75 × 3.400.000 = 1.450.000.

Jadi porsi prinsipal diakui bruto sebesar harga jual, dan porsi agen hanya sebesar selisih harga jual dan harga beli; harga beli porsi agen langsung mengurangi pendapatan dan **tidak** muncul di beban pokok, persediaan, pembelian, piutang, atau utang. Harga beli di rumus ini harga isian, tanpa skenario bahan.
Pendapatan kotor = volume setelah skenario (**seluruh** unit, prinsipal dan agen) × harga pengakuan × (1 + skenario harga). Pasangan lini × kanal lain berharga nol.
Input: L3.OPS63.TARIF_JAM_E8, L3.OPS63.HARGA_JUAL_HW, L3.OPS63.HARGA_BELI_HW, L3.OPS63.PRINSIPAL_HW, L3.OPS63.HARGA_JUAL_LIS, L3.OPS63.HARGA_BELI_LIS, L3.OPS63.PRINSIPAL_LIS (hasilnya mengisi L2.E8.HARGA).

**K-14 Diskon dan potongan karena capaian layanan.** Per lini jasa × kanal:
- Diskon = pendapatan kotor × persen diskon (jam konsultasi 5%, perangkat keras 2%, lisensi kosong). Untuk perangkat keras dasarnya pendapatan kotor pada harga pengakuan (K-13), bukan harga jual penuh.
- Potongan capaian layanan = (pendapatan kotor − diskon) × persen potongan (hanya jam konsultasi, 1%).

Keduanya mengurangi pendapatan.
Input: L3.OPS63.DISKON_E8 (mengisi L2.E8.DISKON_PCT), L3.OPS63.SLA_E8 (mengisi L2.E8.POTONGAN_SLA_PCT).

**K-15 Penagihan ulang biaya perjalanan.** Per lini jasa = biaya perjalanan lini itu (K-26, sudah diindeks) × porsi yang ditagih balik (jam konsultasi 70%, lini lain nol) × (unit ditagih ÷ unit dikerjakan lini itu, K-12). Jadi hanya perjalanan untuk pekerjaan yang ditagih yang ditagih balik; perjalanan untuk jam tanpa tagihan ditanggung sendiri. Bila unit dikerjakan nol, hasilnya nol. Diakui pada bulan yang sama dan dianggap **diterima tunai** bulan itu: tidak menimbulkan piutang dan tidak ikut aset kontrak. Seluruhnya kena PPN keluaran (K-80). Bukan dasar komisi, tidak ikut porsi penjualan internal, dan tidak mengurangi biaya perjalanan di beban pokok. Januari: 149.697.750 × 70% × 9.800 ÷ 9.950 = 103.208.700.
Input: L3.OPS63.TAGIH_DINAS_E8 (mengisi L2.E8.TAGIH_DINAS_PCT).

**K-16 Pendapatan neto konsultasi.** Per lini jasa × kanal = pendapatan kotor − diskon − potongan capaian layanan. Per kanal = jumlah atas lini. Angka per kanal ini **sebelum** eliminasi: penjualan jam ke proyek ikut dengan nilai penuh. Ia dasar komisi (K-41), dasar aset kontrak dan pengakuan dari uang muka (K-19), dan dasar penjualan internal (K-142). Contoh Januari `jam orang (T&M)`: 9.800 × 420.000 × 0,95 × 0,99 = 3.871.098.000.

**K-17 Blok konsultasi yang tidak dipakai.** Netral karena kosong: harga perangkat dan lisensi dalam valuta asing.
Input (kosong): L2.E8.HARGA_USD.

**K-18 Beban penjualan khusus konsultasi.** Nominal per kanal per bulan (5 juta per bulan di kanal `perangkat dan lisensi pihak ketiga`), diisi langsung dan tidak diindeks. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual (K-66).
Input: L2.E8.BEBAN_JUAL_LAIN.

**K-19 Aset kontrak, penagihan di muka, dan dasar tagihan konsultasi.** Per kanal, berurutan:
1. **Pekerjaan belum ditagih**, saldo akhir bulan = pendapatan neto konsultasi kanal itu bulan itu (K-16) × hari belum ditagih (jam orang 12 hari; perangkat dan lisensi 3 hari) ÷ hari kalender. Saldo dihitung ulang tiap bulan.
2. **Penagihan di muka diterima** diisi per bulan (`jam orang (T&M)`: 600 juta di Januari, 400 juta di Maret). Uang itu diterima tunai pada bulan diisi dan menambah liabilitas kontrak sebesar nilai **tanpa PPN**; PPN-nya terutang bulan itu juga (butir 7).
3. **Pendapatan diakui dari uang muka** = yang **lebih kecil** antara (saldo liabilitas kontrak akhir bulan lalu + penagihan di muka diterima bulan itu) dan pendapatan neto kanal itu bulan itu. Januari: min(300 juta + 600 juta; 3.871 juta) = 900 juta; Februari nol; Maret 400 juta.
4. **Liabilitas kontrak**, saldo akhir = saldo bulan lalu + diterima − diakui dari uang muka. Di masukan ini nol di akhir setiap bulan.
5. **Dasar tagihan** = pendapatan neto kanal − (pekerjaan belum ditagih akhir bulan itu − akhir bulan lalu) − pendapatan diakui dari uang muka. Bila pekerjaan belum ditagih turun, dasar tagihan lebih besar. Tidak dibatasi nol.
6. **Dasar piutang** kanal itu = dasar tagihan × (1 − porsi penjualan internal kanal itu; 10% di `jam orang (T&M)`, kanal lain nol). Penagihan di muka tidak masuk, karena diterima tunai.
7. **Dasar PPN keluaran** kanal itu = (dasar tagihan + penagihan di muka diterima bulan itu) × (1 − porsi penjualan internal kanal itu). Porsi internal juga mengurangi penagihan di muka.

Pengakuan dari uang muka **bukan tambahan pendapatan**; ia hanya mengeluarkan bagian pendapatan yang sudah dibayar dari dasar tagihan. Uang muka kena PPN keluaran **sekali**, pada bulan diterima; saat diakui sebagai pendapatan ia tidak kena PPN lagi dan tidak menimbulkan piutang. **Saldo pembuka** uang muka kontrak (300 juta) dianggap sudah dipungut PPN-nya sebelum horizon: ia tidak masuk dasar PPN bulan mana pun.
Contoh Januari `jam orang (T&M)`: pekerjaan belum ditagih 3.871.098.000 × 12 ÷ 31 = 1.498.489.548,39; dasar tagihan 3.871.098.000 − (1.498.489.548,39 − 1.300.000.000) − 900.000.000 = 2.772.608.451,61; dasar piutang = × 0,9 = 2.495.347.606,45; dasar PPN keluaran (2.772.608.451,61 + 600.000.000) × 0,9 = 3.035.347.606,45.
Pekerjaan belum ditagih (penuh, **tanpa** dikurangi porsi internal) masuk "aset operasi lain engine" (K-95); liabilitas kontrak masuk "liabilitas operasi lain engine" (K-96).
Input: L3.OPS63.HARI_WIP_E8 (mengisi L2.E8.HARI_BELUM_TAGIH), L3.OPS63.UM_KLIEN_E8 (mengisi L2.E8.UM_KONTRAK_TERIMA), L3.OPS63.PORSI_INTERNAL_E8 (mengisi L2.E8.PORSI_INTERNAL).
Saldo awal: L2.E8.ASET_BELUM_TAGIH dan L2.E8.PDPT_MUKA per kanal.

### B.2 Engine proyek (E7)

Semua hitungan dilakukan per kontrak (`r`) dan, bila disebut, per item (`i`), per bahan (`m`, hanya lisensi dan layanan cloud proyek), per sumber daya (`s`, hanya lingkungan pengembangan dan uji proyek), atau per kanal (`c`). Satuan item adalah **hari orang** untuk ketiga item. **Setiap input dibaca pada bulan yang sedang dihitung**; satu-satunya angka yang dapat terkunci adalah nilai kontrak yang berasal dari anggaran (K-111), dan itu tidak terjadi di masukan ini.

**K-110 Anggaran biaya kontrak (RAP).**
- Biaya bahan anggaran per satuan item (sama untuk kedua kontrak) = kebutuhan lisensi dan cloud per satuan item × harga anggaran 1.500.000. Kebutuhan: pembangunan dan integrasi 0,1; operasi dan dukungan 0,5; analisis dan desain nol.
- Biaya langsung anggaran per satuan item, per kontrak × item = biaya bahan anggaran + biaya orang anggaran + biaya perangkat kerja anggaran per satuan item. Hasilnya: analisis dan desain 1.600.000; pembangunan dan integrasi (proyek) 2.320.000; operasi dan dukungan 2.350.000.
- Anggaran biaya langsung per kontrak × item = volume anggaran × biaya langsung anggaran per satuan item.
- RAP per kontrak = jumlah anggaran biaya langsung semua item + overhead anggaran (proyek 1 M, layanan terkelola 800 juta). Proyek 11.657.000.000; layanan terkelola 3.748.000.000.

Harga anggaran, biaya orang anggaran, dan biaya perangkat anggaran **hanya** membentuk anggaran dan ukuran progres. Biaya sesungguhnya dihitung di bagian C sampai E. Kebutuhan bahan dipakai dua kali: di sini dan di K-120.
Input: L3.OPS63.VOL_ITEM_E7 (mengisi L2.E7.VOL_RAP), L3.OPS63.KOEF_E7 (mengisi L2.E7.KOEF), L3.OPS63.HARGA_ANGGARAN_E7 (mengisi L2.E7.HARGA_RAP_BAHAN), L3.OPS63.UPAH_ANGGARAN_E7 (mengisi L2.E7.RAP_UPAH_UNIT), L3.OPS63.ALAT_ANGGARAN_E7 (mengisi L2.E7.RAP_ALAT_UNIT), L3.OPS63.OVH_ANGGARAN_E7 (mengisi L2.E7.RAP_OVH).

**K-111 Nilai kontrak awal.** Nilai kontrak awal = harga kontrak yang diisi langsung: proyek 14.000.000.000; layanan terkelola 7.000.000.000 (seluruh masa 20 bulan). Nilai kontrak langsung **mengikuti isian tiap bulan** dan tidak pernah dikunci. Hanya bila harga kontrak kosong, nilai kontrak awal berasal dari anggaran = RAB (RAP ÷ (1 − markup) × (1 + skenario harga)) × (1 − potongan negosiasi), dengan aturan kunci:
- kontrak mulai berlaku pada bulan tanda tangan, atau pada bulan pertama horizon bila buku pesanannya bersaldo pembuka;
- sampai dan termasuk bulan mulai berlaku itu, nilainya dihitung dari anggaran bulan yang bersangkutan;
- sesudahnya nilai itu **terkunci**: kontrak bertanda tangan di horizon pada nilai bulan tanda tangan, kontrak bersaldo pembuka pada nilai bulan pertama horizon (Januari). Perubahan anggaran sesudahnya tidak mengubah harga kontrak.

Kedua kontrak di masukan ini punya harga langsung, jadi aturan kunci tidak mengubah angka apa pun; RAB hanya memo, dan markup serta potongannya kosong.
Input: L3.OPS63.HARGA_KONTRAK_E7 (mengisi L2.E7.NILAI_KONTRAK_LANGSUNG), L2.E7.MARKUP, L2.E7.DISKON_NEGO (keduanya kosong).
Saldo awal: L2.E7.BUKU_PESANAN (hanya penanda kontrak sudah berlaku; angkanya memo).

**K-111a Shift tambahan.** Engine proyek **tidak punya** blok shift tambahan. Shift per hari hanya salah satu faktor jam tersedia (K-125). Jam di atas kapasitas tidak dibatasi dan tidak menimbulkan biaya.

**K-112 Pekerjaan tambah kurang (VO) dan nilai kontrak efektif.** Per kontrak:
- Harga VO yang dipakai per item = harga VO yang diisi (4.000.000 untuk pembangunan dan integrasi di proyek); bila kosong, harga kontrak per satuan item = nilai kontrak awal × biaya langsung anggaran per satuan item ÷ jumlah anggaran biaya langsung semua item (tanpa overhead anggaran).
- Nilai VO bulan itu = jumlah atas item dari (volume VO × harga VO yang dipakai). Nilai VO sah = nilai VO × porsi VO sah tertulis.
- Nilai VO sah kumulatif = kumulatif bulan lalu + nilai VO sah bulan itu. Nilai kontrak efektif = nilai kontrak awal + nilai VO sah kumulatif (termasuk bulan itu).

Di masukan ini satu-satunya VO adalah 60 hari orang pembangunan dan integrasi di proyek pada Maret: 60 × 4.000.000 × 80% = 192.000.000, sehingga nilai efektif proyek 14.192.000.000 di Maret. VO yang belum sah tetap menambah volume, biaya, dan anggaran (K-113).
Input: L2.E7.VOL_VO, L2.E7.HARGA_VO, L2.E7.VO_SAH_PCT.
Saldo awal: L2.E7.VO_SAH_KUM dan L2.E7.VOL_VO_KUM (nol).

**K-113 Volume terpasang dan progres fisik.**
- Volume terpasang bulan itu, per kontrak × item = volume anggaran × porsi penyelesaian bulan itu × (1 + skenario volume) + volume VO bulan itu. Porsi yang tidak diisi berarti nol. Pembangunan dan integrasi di proyek: 396; 252; 468 + 60 = 528 hari orang.
- Nilai terpasang bulan itu menurut anggaran, per kontrak = jumlah atas item dari (volume terpasang × biaya langsung anggaran per satuan item).
- Nilai terpasang kumulatif = kumulatif bulan lalu + nilai terpasang bulan itu.
- Anggaran biaya langsung termasuk VO = jumlah atas item dari ((volume anggaran + volume VO kumulatif) × biaya langsung anggaran per satuan item). VO masuk **seluruhnya**, termasuk bagian yang belum sah.
- Progres fisik kumulatif = nilai terpasang kumulatif ÷ anggaran biaya langsung termasuk VO. Tidak dibatasi 1.

Volume terpasang menggerakkan semua biaya langsung: bahan (K-120), subkontraktor (K-124), jam lingkungan (K-125), dan jam orang (K-127).
Input: L3.OPS63.KURVA_E7 (mengisi L2.E7.KURVA_S_BULAN).
Saldo awal: L2.E7.EV_KUM (proyek 1.137,6 juta). L2.E7.KURVA_S_KUM hanya cek memo.

**K-114 Estimasi biaya sampai selesai (EAC) dan persentase penyelesaian.** Per kontrak:
- Biaya kontrak kumulatif = kumulatif bulan lalu + biaya kontrak bulan itu (K-134). Pos "biaya dari engine lain" kosong (K-117).
- Sisa biaya langsung = (anggaran biaya langsung termasuk VO − nilai terpasang kumulatif) × (1 + perkiraan kelebihan biaya sisa; proyek 3%, layanan terkelola kosong).
- Sisa overhead = overhead anggaran × (1 − progres fisik kumulatif).
- EAC = biaya kontrak kumulatif + sisa biaya langsung + sisa overhead.
- Persentase penyelesaian kumulatif: nol bila EAC nol; selain itu yang lebih kecil antara 1 dan (biaya kontrak kumulatif ÷ EAC).

Beban garansi (K-119b), beban kerugian kontrak (K-119c), beban lisensi tidak terpakai (K-123), dan beban kapasitas menganggur (K-131, termasuk tenaga langsung di bulan tanpa jam orang) **bukan** biaya kontrak dan tidak masuk EAC.
Input: L3.OPS63.OVERRUN_E7 (mengisi L2.E7.OVERRUN_SISA).
Saldo awal: L2.E7.BIAYA_KUM (proyek 1.160,352 juta).

**K-115 Pendapatan menurut progres.** Per kontrak: pendapatan kumulatif = nilai kontrak efektif bulan itu (K-112) × persentase penyelesaian kumulatif (K-114); pendapatan bulan itu = pendapatan kumulatif bulan itu − pendapatan kumulatif bulan lalu (Januari: saldo pembuka). Boleh negatif. **Layanan terkelola memakai cara yang sama**: pendapatannya mengikuti biaya terhadap EAC, bukan 350 juta rata per bulan.
Saldo awal: L2.E7.PDPT_KUM (proyek 1.369.887.293).

**K-116 Pendapatan per kanal.** Proyek dimiliki kanal `proyek harga tetap dan milestone`, layanan terkelola dimiliki kanal `layanan terkelola berlangganan`. Pendapatan neto proyek per kanal = pendapatan bulan itu (K-115) kontrak milik kanal itu; dua kanal lain nol di engine ini. Pendapatan **bukan** dasar piutang dan **bukan** dasar PPN keluaran: keduanya dari termin dan uang muka (K-119). Engine proyek tidak mengirim volume jual atau pendapatan sampingan.
Input: L3.OPS63.PEMILIK_PROYEK, L3.OPS63.PEMILIK_LAYANAN (mengisi L2.E7.PEMILIK; teks persis nama kanal).

**K-117 Blok proyek yang tidak dipakai.** Netral karena kosong:
- porsi penjualan internal engine proyek (proyek tidak menjual ke konsultasi);
- harga lisensi dan cloud dalam valuta asing;
- biaya dari engine lain yang dibebankan ke kontrak. Jam konsultan dari engine konsultasi **tidak** lewat blok ini, tetapi lewat subkontraktor (K-124, K-141);
- kapitalisasi pengembangan di engine proyek (aset dan amortisasinya nol, saldo pembuka nol; aset pengembangan hanya ada di konsultasi, K-28);
- tarif borongan dan jumlah pekerja harian (memo).

Input (semuanya kosong): L3.OPS63.PORSI_INTERNAL_E7 (mengisi L2.E7.PORSI_INTERNAL), L2.E7.HARGA_USD, L2.E7.BIAYA_ENGINE_LAIN, L2.E7.PORSI_KAPITAL, L2.E7.MASA_AMORT_PENGEMBANGAN, L2.E7.TARIF_BORONG, L2.E7.HC_HARIAN.
Saldo awal: L2.E7.SALDO_PENGEMBANGAN (nol).

**K-118 Beban tender dan jaminan (beban penjualan engine proyek).** Per kanal per bulan:
- Nilai tender menang = nilai penawaran dikirim × tingkat menang (proyek 30%, layanan terkelola 40%).
- Beban tender dan jaminan = (nilai penawaran dikirim + nilai tender dilewati) × tarif telaah dokumen (0,0005; 0,0003) + nilai tender menang × tarif jaminan dan mobilisasi awal (0,004; 0,003).

Contoh Februari proyek: 18 M × 0,0005 + 18 M × 30% × 0,004 = 30.600.000. Tidak diindeks. Disajikan di beban penjualan (K-44), masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tetapi tidak masuk akrual. Tender menang tidak menjadi kontrak baru.
Input: L2.E7.NILAI_DITAWAR, L2.E7.NILAI_DILEWATI, L2.E7.WIN_RATE, L2.E7.TARIF_TELAAH, L2.E7.TARIF_AWAL.

**K-119 Termin, uang muka, dan retensi.** Per kontrak:
- Termin bruto = nilai kontrak efektif bulan itu (K-112) × porsi ditagih bulan itu (proyek nol; 15%; 10%; layanan terkelola 5% tiap bulan). Maret proyek: 14.192.000.000 × 10% = 1.419.200.000.
- Uang muka diterima: **hanya** pada bulan kontrak ditandatangani, sebesar nilai kontrak awal × porsi uang muka. Proyek ditandatangani Oktober 2026, jadi tidak ada penerimaan di horizon; layanan terkelola ditandatangani Januari 2027: 7 M × 15% = 1.050.000.000, diterima tunai di Januari.
- Pelunasan uang muka dari termin = yang lebih kecil antara (saldo uang muka bulan lalu + uang muka diterima bulan itu) dan (termin bruto × porsi uang muka; proyek 10%, layanan terkelola 15%).
- Saldo uang muka = saldo bulan lalu + diterima − pelunasan.
- Retensi ditahan = termin **bruto** × porsi retensi (proyek 5%; layanan terkelola kosong).
- Retensi ditagih: **hanya** pada bulan serah terima akhir (September 2027 dan Agustus 2028, keduanya di luar horizon), jadi nol.
- Saldo piutang retensi = saldo bulan lalu + ditahan − ditagih. Dicatat tanpa PPN.
- Dasar piutang per kontrak = termin bruto − pelunasan uang muka − retensi ditahan + retensi ditagih; per kanal = jumlah kontrak milik kanal itu (K-90).
- Dasar PPN keluaran per kontrak = uang muka diterima + termin bruto − pelunasan uang muka; per kanal = jumlah kontrak milik kanal itu (K-80). Retensi ditahan tidak mengurangi dasar ini.

Seperti di engine konsultasi (K-19), uang muka kena PPN keluaran saat diterima, dan **saldo pembuka** uang muka kontrak dianggap sudah dipungut PPN-nya sebelum horizon: pelunasannya mengurangi dasar PPN termin.
Input: L3.OPS63.TERMIN_E7 (mengisi L2.E7.TERMIN_PCT), L3.OPS63.UM_E7 (mengisi L2.E7.UM_PCT), L3.OPS63.RETENSI_E7 (mengisi L2.E7.RETENSI_PCT), L3.OPS63.BULAN_TTD_E7 (mengisi L2.E7.BULAN_KONTRAK), L3.OPS63.BULAN_SERAH_E7 (mengisi L2.E7.BULAN_FHO).
Saldo awal: L2.E7.UM_SALDO (proyek 1,26 M), L2.E7.RETENSI_SALDO (proyek 70 juta). L2.E7.TERMIN_KUM hanya cek memo.

**K-119a Aset kontrak dan liabilitas kontrak proyek.** Per kontrak: posisi neto = posisi neto bulan lalu + pendapatan bulan itu (K-115) − termin bruto bulan itu (K-119). Bila positif: aset kontrak = posisi neto, liabilitas kontrak nol; bila negatif: liabilitas kontrak = nilai mutlaknya, aset kontrak nol. Pemisahan per kontrak; uang muka dan retensi tidak ikut posisi neto. Posisi pembuka proyek −30.112.707 (liabilitas); di ketiga bulan kedua kontrak berposisi aset.
Saldo awal: L2.E7.NETO_KONTRAK, L2.E7.ASET_KONTRAK, L2.E7.LIAB_KONTRAK.

**K-119b Provisi garansi.** Per kontrak:
- Beban garansi = pendapatan bulan itu (K-115) × porsi garansi (proyek 1%; layanan terkelola kosong).
- Biaya perbaikan (nominal, proyek 15 juta di Maret) **memakai provisi**: mengurangi saldo provisi dan kas, tidak menjadi beban, tanpa PPN masukan dan tanpa utang.
- Saldo provisi = saldo bulan lalu + beban garansi − biaya perbaikan.

Beban garansi masuk beban pokok (K-137), nonkas, dan bukan biaya kontrak.
Input: L3.OPS63.GARANSI_E7 (mengisi L2.E7.GARANSI_PCT), L3.OPS63.BIAYA_PERBAIKAN_E7 (mengisi L2.E7.BIAYA_PERBAIKAN).
Saldo awal: L2.E7.PROVISI_PEML (proyek 13.698.873).

**K-119c Kerugian kontrak.** Per kontrak: kerugian belum terealisasi = (EAC − nilai kontrak efektif, minimal nol) × (1 − persentase penyelesaian kumulatif); beban kerugian = kerugian belum terealisasi bulan itu − saldo provisi kerugian bulan lalu; saldo provisi = kerugian belum terealisasi bulan itu. Masuk beban pokok, nonkas. Di masukan ini EAC kedua kontrak di bawah nilai kontrak efektif, jadi nol.
Saldo awal: L2.E7.RUGI_KONTRAK_SALDO (nol).

---

## C. Jam kerja, kapasitas, bahan, dan biaya langsung

### C.1 Engine konsultasi (E8)

Semua biaya di bagian ini menjadi beban pokok bulan itu (K-37).

**K-20 Jam orang per unit dan porsi jam tidak tertagih.** Jam orang per unit, per lini × peran, diisi langsung: jam konsultasi 0,20 senior + 0,35 menengah + 0,45 junior (jumlah 1); perangkat keras 1 menengah + 3 junior; lisensi 0,5 junior. Porsi jam tambahan per lini:
- perbaikan dan pengerjaan ulang: jam konsultasi 3%, perangkat keras 2%;
- tinjauan mutu internal: jam konsultasi 4%;
- menunggu klien atau lingkungan: jam konsultasi 5%.

Ketiga porsi dijumlah lurus (bukan dikalikan berantai) dan dikenakan pada jam semua peran lini itu.
Input: L3.OPS63.JAM_UNIT_E8 (mengisi L2.E8.JAM_UNIT), L3.OPS63.ULANG_PCT_E8 (mengisi L2.E8.ULANG_PCT), L3.OPS63.QC_PCT_E8 (mengisi L2.E8.QC_PCT), L3.OPS63.TUNGGU_PCT_E8 (mengisi L2.E8.TUNGGU_PCT).

**K-21 Jam dibutuhkan per peran, utilisasi, dan porsi kapasitas terserap.**
1. **Jam dibutuhkan** peran = jumlah atas ketiga lini dari unit dikerjakan lini (K-12, termasuk jam tanpa tagihan) × jam peran itu per unit × (1 + pengerjaan ulang + tinjauan mutu + tunggu lini itu). Januari menengah: 9.950 × 0,35 × 1,12 + 20 × 1 × 1,02 = 3.920,8. Jam tertagih (unit **ditagih** × jam per unit) hanya memo.
2. Utilisasi total peran = jam dibutuhkan ÷ jam tersedia **reguler** peran (K-10, tanpa jam lembur). Boleh di atas 1.
3. **Utilisasi peran penentu** = utilisasi total yang **terbesar** di antara ketiga peran; di masukan ini konsultan menengah (0,9019; 0,6807; 0,8687).
4. **Porsi kapasitas orang terserap** = min(1; jumlah jam dibutuhkan ketiga peran ÷ jumlah jam **kapasitas** ketiga peran (K-10, termasuk jam lembur)): 0,8444; 0,6368; 0,8167.

Butir 3 dipakai faktor serap overhead tetap (K-31); butir 4 dipakai pembebanan upah langsung (K-33). Jam menganggur per peran dan utilisasi tertagih hanya memo.

**K-22 Jam orang dan jam lingkungan per lini jasa (dasar alokasi).** Per lini jasa:
- Jam orang lini = unit dikerjakan × jumlah jam ketiga peran per unit × (1 + pengerjaan ulang + tinjauan mutu + tunggu).
- Jam lingkungan lini = unit dikerjakan × jam lingkungan per unit (jam konsultasi 0,15; perangkat keras 2; lisensi nol) × (1 + pengerjaan ulang). Tinjauan mutu dan tunggu **tidak** menambah jam lingkungan.

Jumlah jam orang semua lini sama dengan jumlah jam dibutuhkan ketiga peran. Lisensi tidak menerima pool berbasis jam lingkungan.
Input: L3.OPS63.JAM_ALAT_UNIT_E8 (mengisi L2.E8.JAM_ALAT_UNIT).

**K-23 Pemakaian perangkat dan lisensi yang dijual kembali.** Hanya porsi prinsipal yang dibeli, disimpan, dan dibebankan:
- perangkat keras per unit terjual = porsi prinsipal perangkat (0,8 unit barang `perangkat keras untuk dijual kembali`);
- lisensi per unit terjual = porsi prinsipal lisensi (0,25 unit `lisensi untuk dijual kembali`).

Pemakaian lini × barang = unit dikerjakan lini × barang per unit × (1 + pengerjaan ulang lini) × (1 + selisih pakai barang; perangkat 1%, lisensi kosong). Januari perangkat: 20 × 0,8 × 1,02 × 1,01 = 16,4832 unit; pengerjaan ulang 2% **ikut** menambah perangkat yang dipakai. Lisensi: 300 × 0,25 = 75 unit. Lini lain tidak memakai barang.
Input: L3.OPS63.PRINSIPAL_HW, L3.OPS63.PRINSIPAL_LIS (hasilnya mengisi L2.E8.RESEP), L3.OPS63.SELISIH_PAKAI_E8 (mengisi L2.E8.SELISIH_PAKAI).

**K-24 Harga, rencana pembelian, dan stok (satuan unit).** Per barang:
- Harga beli setelah skenario = harga beli per unit (K-13) × (1 + skenario bahan). Tanpa PPN, tidak diindeks.
- Target stok akhir = pemakaian **bulan berikut** (K-03) × hari persediaan (perangkat 15, lisensi 5) ÷ hari kalender **bulan itu**.
- Jumlah dibeli = pemakaian + target stok akhir − stok akhir bulan lalu, **minimal nol**.
- Stok akhir = stok akhir bulan lalu + jumlah dibeli − pemakaian.
- Nilai pembelian = jumlah dibeli × harga beli setelah skenario.

Nilai pembelian kedua barang adalah pembelian konsultasi yang dikirim ke lapis umum (K-81, K-91).
Input: L3.OPS63.HARGA_BELI_HW, L3.OPS63.HARGA_BELI_LIS (keduanya mengisi L2.E8.HARGA_LOKAL), L3.OPS63.DIO_BAHAN_E8 (mengisi L2.E8.DIO_BAHAN).
Saldo awal: L2.E8.STOK_UNIT (perangkat 4, lisensi 20 unit).

**K-25 Persediaan: rata-rata tertimbang bulanan, dan biaya barang per lini.** Per barang:
- Harga rata-rata = (saldo Rp akhir bulan lalu + nilai pembelian) ÷ (stok akhir bulan lalu + jumlah dibeli).
- Nilai dipakai = pemakaian × harga rata-rata. Saldo akhir Rp = saldo bulan lalu + nilai pembelian − nilai dipakai.

Biaya barang per lini = pemakaian lini × harga rata-rata.
Saldo awal: L2.E8.SALDO_BAHAN (272 juta dan 68 juta) dan L2.E8.STOK_UNIT.

**K-26 Biaya perjalanan dan uang muka perjalanan.**
- Biaya perjalanan per lini = unit dikerjakan × kuantitas perjalanan per unit (jam konsultasi 0,01; perangkat keras 0,2) × tarif perjalanan (1.500.000; 1.200.000) × indeks inflasi. Januari jam konsultasi: 9.950 × 0,01 × 1.500.000 × 1,003 = 149.697.750.
- Saldo uang muka perjalanan = jumlah biaya perjalanan semua lini × hari uang muka (5) ÷ hari kalender. Dihitung ulang tiap bulan, tanpa PPN, masuk "aset operasi lain engine" (K-95).

Biaya perjalanan masuk beban pokok lini secara bruto; bagian yang ditagih balik diakui sebagai pendapatan (K-15).
Input: L3.OPS63.DINAS_UNIT_E8 (mengisi L2.E8.DINAS_UNIT), L3.OPS63.TARIF_DINAS_E8 (mengisi L2.E8.TARIF_DINAS), L3.OPS63.HARI_UM_DINAS_E8 (mengisi L2.E8.HARI_UM_DINAS).
Saldo awal: L2.E8.UM_DINAS (25 juta).

**K-27 Subkontraktor dan biaya langsung lain konsultasi.**
- Biaya subkontraktor per lini = unit dikerjakan × biaya per unit × indeks inflasi (hanya perangkat keras, 1.500.000 per unit).
- Biaya langsung lain per lini diisi nominal dan tidak diindeks (jam konsultasi 20 juta di Februari).

Biaya perjalanan, subkontraktor, dan biaya langsung lain masuk **overhead tunai** konsultasi (K-38), bukan pembelian; subkontraktor proyek (K-124) sebaliknya masuk pembelian.
Input: L3.OPS63.SUBKON_UNIT_E8 (mengisi L2.E8.SUBKON_UNIT), L2.E8.BIAYA_LAIN.

### C.2 Engine proyek (E7)

**K-120 Pemakaian lisensi dan cloud proyek.** Pemakaian per kontrak × item = volume terpasang (K-113, seluruh volume termasuk bagian subkontraktor) × kebutuhan per satuan item (K-110) × (1 + selisih pakai 2%). Pemakaian total = jumlah atas kontrak dan item (70,992; 56,304; 92,106 satuan).
Input: L3.OPS63.SELISIH_PAKAI_E7 (mengisi L2.E7.SELISIH_PAKAI).

**K-121 Harga, penerimaan, dan stok lisensi dan cloud proyek.** Sama dengan K-24: harga beli 1.550.000; 1.550.000; 1.580.000 × (1 + skenario bahan), tidak diindeks; target stok = pemakaian bulan berikut × 10 hari ÷ hari kalender bulan itu; jumlah diterima = pemakaian + target stok − stok bulan lalu, minimal nol; nilai diterima = jumlah diterima × harga beli.
Input: L3.OPS63.HARGA_LOKAL_E7 (mengisi L2.E7.HARGA_LOKAL), L3.OPS63.DIO_E7 (mengisi L2.E7.DIO_BAHAN).
Saldo awal: L2.E7.STOK_UNIT (30 satuan).

**K-122 Persediaan rata-rata tertimbang dan biaya bahan per kontrak.** Harga rata-rata = (saldo Rp bulan lalu + nilai diterima) ÷ (stok bulan lalu + jumlah diterima); nol bila pembaginya nol. Saldo akhir Rp = saldo lalu + nilai diterima − pemakaian × harga rata-rata. Biaya bahan per kontrak = pemakaian kontrak itu × harga rata-rata.
Saldo awal: L2.E7.SALDO_MATERIAL (45 juta), L2.E7.STOK_UNIT.

**K-123 Cadangan lisensi tidak terpakai.** Cadangan = saldo akhir Rp (K-122) × porsi tidak terpakai (1%). Beban penurunan nilai = cadangan bulan itu − cadangan bulan lalu, boleh negatif. Masuk beban pokok langsung (K-137), nonkas, bukan biaya kontrak. Cadangan mengurangi persediaan di neraca (K-94).
Input: L3.OPS63.USANG_E7 (mengisi L2.E7.USANG_BAHAN_PCT).
Saldo awal: L2.E7.CAD_USANG_BAHAN (450.000).

**K-124 Subkontraktor proyek.** Biaya subkontraktor per kontrak × item = volume terpasang × porsi item dikerjakan subkontraktor × harga subkontraktor per satuan item. Hanya pembangunan dan integrasi di proyek yang berisi: porsi 30%; 35%; 25% dan harga 3.258.500; 3.135.000; 3.112.200 per hari orang (isian). Januari: 396 × 0,3 × 3.258.500 = 387.109.800. Tidak diindeks. Inilah jam konsultan yang dibeli dari engine konsultasi (K-141). Porsi subkontraktor mengurangi jam orang (K-127), **tidak** mengurangi bahan dan jam lingkungan.
Input: L3.OPS63.PORSI_SUBKON_E7 (mengisi L2.E7.PORSI_SUBKON), L3.OPS63.HARGA_SUBKON_E7 (mengisi L2.E7.HARGA_SUBKON).

**K-125 Lingkungan kerja proyek, utilisasi, dan sewa kapasitas.**
- Jam tersedia = hari kerja × 1 shift × 24 jam × 6 unit × (1 − waktu henti 5%). Januari 20 × 24 × 6 × 0,95 = 2.736.
- Jam lingkungan per kontrak = jumlah atas item dari (volume terpasang × jam per satuan item: analisis dan desain 1, pembangunan dan integrasi 6, operasi dan dukungan 4). Termasuk jam yang disewa. Inilah basis "jam lingkungan" di E.2.
- Utilisasi = jumlah jam lingkungan kedua kontrak × (1 − porsi disewa 15%; 15%; 25%) ÷ jam tersedia: 0,8898; 0,6488; 0,9016. Karena hanya satu sumber daya, inilah utilisasi penentu proyek.
- Biaya sewa kapasitas per kontrak = jam lingkungan kontrak × porsi disewa × tarif sewa 60.000 per jam. Tidak diindeks.
- Biaya subkontraktor dan sewa per kontrak = K-124 (jumlah atas item) + biaya sewa.

Nilai bahan diterima (K-121) + biaya subkontraktor dan sewa kedua kontrak = pembelian proyek yang dikirim ke lapis umum (K-81, K-91), **sebelum** dikurangi penjualan internal.
Input: L3.OPS63.UNIT_SD_E7 (mengisi L2.E7.UNIT_SD), L3.OPS63.SHIFT_E7 (mengisi L2.E7.SHIFT), L3.OPS63.JAM_SHIFT_E7 (mengisi L2.E7.JAM_SHIFT), L3.OPS63.HENTI_E7 (mengisi L2.E7.HENTI_PCT), L3.OPS63.JAM_SD_E7 (mengisi L2.E7.JAM_SD_UNIT), L2.E7.PORSI_SEWA, L2.E7.TARIF_SEWA.

**K-126 Overhead keterlambatan dan biaya transisi.** Per kontrak, diisi nominal pada bulan diakui: overhead tambahan akibat keterlambatan (proyek 30 juta di Maret) dan mobilisasi dan demobilisasi, di sini biaya transisi (layanan terkelola 45 juta di Januari). Keduanya masuk biaya kontrak (K-134) **langsung**, tidak lewat pool, tidak diindeks, dan dianggap dibayar tunai bulan itu: tidak masuk PPN masukan, utang, maupun akrual.
Input: L2.E7.OVH_TUNDA, L2.E7.MOBIL_DEMOB.

**K-127 Jam orang proyek.** Jam orang per kontrak × item = volume terpasang × 8 jam per satuan item × (1 − porsi subkontraktor). Jam orang per kontrak = jumlah atas item. Januari proyek: 200 × 8 + 396 × 8 × 0,7 = 3.817,6. Jam kerja per orang per hari hanya dipakai kebutuhan tenaga (memo) dan **tidak** mengalikan jam orang.
Input: L3.OPS63.JAM_ORANG_E7 (mengisi L2.E7.JAM_ORANG_UNIT); memo: L3.OPS63.JAM_HARI_E7 (mengisi L2.E7.JAM_HARI_ORANG).

**K-128 Basis upah per item.** Ketiga item berbasis `BULANAN`: pekerjanya dibayar lewat gaji bulanan kelompok LANGSUNG, sehingga upah harian dan borongan proyek **nol**. (Item `JAM` akan dibayar per jam orang dan item `BORONG` per volume; tidak ada di masukan ini.)
Input: L2.E7.BASIS_UPAH.

---

## D. Aset pengembangan yang dikelola engine konsultasi

**K-28 Biaya pengembangan internal dikapitalisasi.** Sebagian biaya SDM tidak langsung dan staf dikapitalisasi sebagai aset pengembangan (PSAK 238).
- Dikapitalisasi bulan itu = (biaya SDM kelompok TIDAK_LANGSUNG + biaya SDM kelompok STAF_PABRIK, K-58) × porsi biaya bersama konsultasi (0,65) × porsi dikapitalisasi (15%). Sebesar 52.257.954,06 tiap bulan. Jumlah ini **dikeluarkan** dari pool 1 dan pool 2 konsultasi (K-29); bagian proyek (35%) tidak dikapitalisasi.
- Amortisasi: tiap jumlah yang dikapitalisasi diamortisasi garis lurus sebesar jumlah itu ÷ 36 bulan, **mulai bulan kapitalisasi itu sendiri**. Amortisasi bulan itu = jumlah cicilan semua kapitalisasi sejak Januari 2027 (1.451.609,84; 2.903.219,67; 4.354.829,51).
- **Saldo pembuka** aset pengembangan (400 juta) hanya diamortisasi bila sisa masanya diisi: cicilan tetap = saldo pembuka ÷ sisa masa (bulan), mulai Januari 2027, berhenti saat saldo pembuka habis, dan ditambahkan ke amortisasi bulan itu. Di masukan ini sisa masa **kosong**, jadi saldo pembuka **tidak diamortisasi** dan hanya dibawa terus. Sisa masa kosong tidak diganti masa amortisasi 36 bulan.
- Saldo akhir = saldo akhir bulan lalu + dikapitalisasi − amortisasi.

Penyajian:
- Neraca: "aset tetap kelolaan engine", bagian dari jumlah aset (K-102), di luar modal kerja.
- Arus kas: jumlah yang dikapitalisasi disajikan sebagai pengeluaran arus kas investasi (K-103).
- PPN: **tidak** masuk dasar PPN masukan dan tidak menimbulkan utang.
- Laba rugi: amortisasi masuk beban pokok penjualan **langsung** (K-37), tidak dibagi ke lini, tidak lewat pool, dan tidak terkena faktor serap; ia termasuk penyusutan total (K-101).
- TB: jumlah yang dikapitalisasi dikreditkan ke akun pengurang beban (bagian O.2), karena akun gaji memuat biaya SDM penuh.

Input: L3.OPS63.PORSI_KAPITAL_E8 (mengisi L2.E8.PORSI_KAPITAL), L3.OPS63.MASA_AMORT_E8 (mengisi L2.E8.MASA_AMORT_PENGEMBANGAN), L2.E8.SISA_MASA_PENGEMBANGAN (kosong).
Saldo awal: L2.E8.SALDO_PENGEMBANGAN.

---

## E. Upah langsung, overhead, beban pokok, dan aliran antar-engine

"Tujuan PABRIK" dan kelompok SDM "pabrik" pada lapis umum di paket ini berarti operasi konsultasi dan proyek.

### E.1 Engine konsultasi (E8)

**K-29 Pool biaya layanan konsultasi.** Sepuluh pool, dengan sifat dan basis alokasi ke lini jasa:

| No | Pool | Isi | Sifat | Basis alokasi |
|---|---|---|---|---|
| 1 | upah tidak langsung | Biaya SDM TIDAK_LANGSUNG (K-58) × 0,65 × (1 − porsi dikapitalisasi 15%) | SEMI | jam orang lini |
| 2 | gaji staf penyelia | Biaya SDM STAF_PABRIK × 0,65 × (1 − 15%) | TETAP | jam orang lini |
| 3 | penyusutan peralatan layanan | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK (K-62, K-64) × 0,65 | TETAP | jam lingkungan lini |
| 4 | pemeliharaan perangkat | Bagian dasar: 25 juta × indeks inflasi | SEMI | jam lingkungan lini |
| 5 | kendaraan operasional | Bagian dasar: 12 juta × indeks inflasi | SEMI | jam orang lini |
| 6 | lisensi perangkat lunak alat kerja | 60 juta × indeks inflasi | TETAP | unit dikerjakan lini |
| 7 | utilitas operasi | Bagian dasar: 30 juta × indeks inflasi × (1 + skenario energi) | SEMI | jam lingkungan lini |
| 8 | asuransi tanggung gugat profesi | 15 juta × indeks inflasi | TETAP | jam orang lini |
| 9 | pelatihan dan sertifikasi | 45 juta × indeks inflasi | TETAP | jam orang lini |
| 10 | pemeliharaan fasilitas operasi | 20 juta × indeks inflasi | TETAP | luas area lini (600; 80; 20) |

Jam orang dan jam lingkungan lini ada di K-22; unit dikerjakan di K-12 (jam dan unit dijumlah apa adanya, jadi hampir seluruh pool 6 jatuh ke jam konsultasi). Porsi dikapitalisasi hanya mengurangi pool 1 dan 2.
Input: L3.OPS63.PEML_ALAT_E8 (mengisi L2.E8.POOL_PEML_ALAT_DASAR), L3.OPS63.KENDARAAN_E8 (mengisi L2.E8.POOL_KENDARAAN_DASAR), L3.OPS63.LISENSI_E8 (mengisi L2.E8.POOL_LISENSI_DASAR), L3.OPS63.UTIL_E8 (mengisi L2.E8.POOL_UTIL_OPS_DASAR), L3.OPS63.ASURANSI_E8 (mengisi L2.E8.POOL_ASURANSI_OPS_DASAR), L3.OPS63.PELATIHAN_E8 (mengisi L2.E8.POOL_PELATIHAN_DASAR), L3.OPS63.FASILITAS_E8 (mengisi L2.E8.POOL_PEML_FASILITAS_DASAR), L2.E8.LUAS_JASA, L3.OPS63.PORSI_BERSAMA_E8 (mengisi L2.E8.PORSI_BERSAMA).

**K-29a Bagian pool konsultasi yang mengikuti kegiatan (tarif pool).** Pada harga Desember 2026:
- pool 4: 5.000 × jumlah jam lingkungan semua lini konsultasi × indeks inflasi;
- pool 5: 1.000 × jumlah jam orang semua lini konsultasi × indeks inflasi;
- pool 7: 3.000; 3.000; 3.200 × jumlah jam lingkungan semua lini konsultasi × indeks inflasi × (1 + skenario energi).

Jumlah biaya pool = bagian dasar + bagian mengikuti kegiatan. Jumlah inilah yang dibayar: masuk pool tunai (pool 4–10), dasar PPN masukan, utang lain-lain, dan akrual. **Hanya bagian dasar** yang masuk pemisahan variabel dan tetap (K-30), faktor serap (K-31), dan alokasi pool (K-32). Bagian mengikuti kegiatan dibebankan **langsung** ke lini menurut porsi jam lingkungan lini (pool 4 dan 7) atau jam orang lini (pool 5), tanpa faktor serap.
Input: L2.E8.POOL_PEML_ALAT_TARIF, L2.E8.POOL_KENDARAAN_TARIF, L2.E8.POOL_UTIL_OPS_TARIF.

**K-30 Pemisahan variabel dan tetap konsultasi.** Bagian variabel pool = nilai pool (pool 4, 5, 7: bagian dasar saja) × porsi variabel (pool 1: 20%, pool 4: 40%, pool 5 dan 7: 50%). Sisanya tetap. Pool lain seluruhnya tetap.
Input: L2.E8.POOL_VAR_PCT.

**K-31 Faktor serap dan beban kapasitas menganggur konsultasi.** Faktor serap = min(1; utilisasi peran penentu (K-21) ÷ utilisasi normal 0,75): 1; 0,9076; 1. Bagian tetap yang diserap = bagian tetap × faktor serap. Bagian tetap yang tidak terserap = "Beban kapasitas menganggur" di beban pokok bulan itu, tidak dibagi ke lini (Februari 52.993.673,64). Bagian variabel selalu terserap penuh.
Input: L3.OPS63.KAP_NORMAL_E8 (mengisi L2.E8.KAP_NORMAL).

**K-32 Urutan alokasi pool konsultasi.**
1. Kumpulkan sepuluh pool (K-29; pool 4, 5, 7 bagian dasar saja).
2. Pecah menjadi variabel dan tetap (K-30).
3. Hitung faktor serap dan beban kapasitas menganggur (K-31).
4. Alokasikan (variabel + tetap terserap) tiap pool **langsung** ke lini menurut porsi basis lini itu terhadap jumlah basis semua lini.
5. Tambahkan bagian mengikuti kegiatan per lini (K-29a). Hasilnya **overhead per lini jasa**.

Tidak ada alokasi bertahap antarpool. Bila jumlah basis suatu pool nol, (variabel + tetap terserap) pool itu masuk beban kapasitas menganggur (tidak terjadi).

**K-33 Upah langsung konsultasi dan beban tenaga menganggur.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58: gaji bulanan termasuk lembur, upah harian tenaga lepas, THR, bonus, BPJS) × 0,65 dipecah dua:
- Upah langsung terserap = biaya itu × porsi kapasitas orang terserap (K-21 butir 4). Dibagi ke lini menurut porsi jam orang lini (K-22) terhadap jumlah jam orang semua lini.
- **Beban tenaga menganggur** = biaya itu × (1 − porsi kapasitas orang terserap). Langsung ke beban pokok bulan itu, tidak dibagi ke lini.

Satu tarif rata-rata berlaku untuk ketiga peran. Tidak terkena faktor serap overhead.

**K-36 Varians biaya konsultasi.** Nol pada bulan BP.
Input (kosong): L2.E8.BIAYA_GL, L2.E8.BIAYA_KARTU.

**K-37 Beban pokok konsultasi.** Beban pokok per lini = biaya barang (K-25) + upah langsung (K-33) + biaya perjalanan (K-26, bruto) + subkontraktor dan biaya langsung lain (K-27) + overhead per lini (K-32). Beban pokok konsultasi = jumlah ketiga lini + beban kapasitas menganggur (K-31) + beban tenaga menganggur (K-33) + amortisasi aset pengembangan (K-28) + varians (nol). Angka ini **sebelum** eliminasi (K-142).

**K-38 Overhead tunai konsultasi.** = pool 4 sampai 10 (bagian dasar + bagian mengikuti kegiatan) + biaya perjalanan semua lini (bruto) + subkontraktor konsultasi + biaya langsung lain. Masuk akrual (K-66), dasar PPN masukan (K-81), dan utang lain-lain (K-92).

### E.2 Engine proyek (E7)

**K-129 Pool biaya proyek.** Sepuluh pool dengan sifat dan basis alokasi ke kontrak:

| No | Pool | Isi | Sifat | Basis |
|---|---|---|---|---|
| 1 | sdm tidak langsung proyek | Biaya SDM TIDAK_LANGSUNG (K-58) × 0,35 | SEMI | jam orang |
| 2 | staf manajemen proyek | Biaya SDM STAF_PABRIK × 0,35 | TETAP | jam orang |
| 3 | penyusutan perangkat proyek | Penyusutan aset tetap dan aset hak guna bertujuan PABRIK × 0,35 | TETAP | jam lingkungan |
| 4 | ruang tim proyek | 40 juta × indeks inflasi | TETAP | luas ruang (300; 120) |
| 5 | utilitas dan cloud dasar | Bagian dasar: 25 juta × indeks inflasi × (1 + skenario energi) | SEMI | jam lingkungan |
| 6 | pemeliharaan perangkat proyek | Bagian dasar: 15 juta × indeks inflasi | SEMI | jam lingkungan |
| 7 | keamanan informasi | 20 juta × indeks inflasi | TETAP | jam orang |
| 8 | asuransi proyek | 8 juta × indeks inflasi | TETAP | nilai terpasang |
| 9 | pengamanan akses data | 10 juta × indeks inflasi | TETAP | luas ruang |
| 10 | uji mutu dan pengujian | Bagian dasar: 12 juta × indeks inflasi | SEMI | nilai terpasang |

Basis per kontrak: jam orang (K-127), jam lingkungan termasuk yang disewa (K-125), nilai terpasang bulan itu menurut anggaran (K-113), dan luas ruang. Pool 1 dan 2 tidak dikurangi kapitalisasi (K-117).
Input: L3.OPS63.KANTOR_E7 (mengisi L2.E7.POOL_KANTOR_LAP_DASAR), L3.OPS63.UTIL_E7 (mengisi L2.E7.POOL_UTIL_LAP_DASAR), L3.OPS63.PEML_E7 (mengisi L2.E7.POOL_PEML_ALAT_DASAR), L3.OPS63.KESELAMATAN_E7 (mengisi L2.E7.POOL_KESELAMATAN_DASAR), L3.OPS63.ASURANSI_E7 (mengisi L2.E7.POOL_ASURANSI_CAR_DASAR), L3.OPS63.PENGAMANAN_E7 (mengisi L2.E7.POOL_PENGAMANAN_DASAR), L3.OPS63.UJI_MUTU_E7 (mengisi L2.E7.POOL_UJI_MUTU_DASAR), L2.E7.LUAS_LOKASI, L3.OPS63.PORSI_BERSAMA_E7 (mengisi L2.E7.PORSI_BERSAMA).

**K-129a Bagian pool proyek yang mengikuti kegiatan (tarif pool).** Pada harga Desember 2026:
- pool 5: 8.000 × jumlah jam lingkungan kedua kontrak × indeks inflasi × (1 + skenario energi);
- pool 6: 3.000 × jumlah jam lingkungan kedua kontrak × indeks inflasi;
- pool 10: 0,002; 0,002; 0,0025 per rupiah × jumlah nilai terpasang bulan itu kedua kontrak × indeks inflasi.

Jumlah biaya pool = dasar + bagian mengikuti kegiatan; jumlah itulah yang dibayar (pool tunai proyek, dasar PPN masukan, utang lain-lain, akrual). Hanya bagian dasar yang masuk K-130 sampai K-132. Bagian mengikuti kegiatan dibebankan langsung ke kontrak tanpa faktor serap: pool 5 dan 6 menurut porsi jam lingkungan, pool 10 menurut porsi nilai terpasang.
Input: L2.E7.POOL_UTIL_LAP_TARIF, L2.E7.POOL_PEML_ALAT_TARIF, L2.E7.POOL_UJI_MUTU_TARIF.

**K-130 Pemisahan variabel dan tetap proyek.** Porsi variabel: sdm tidak langsung proyek 20%, utilitas dan cloud dasar 50%, pemeliharaan perangkat proyek 40%, uji mutu dan pengujian 50%; pool lain seluruhnya tetap.
Input: L2.E7.POOL_VAR_PCT.

**K-131 Faktor serap dan beban kapasitas menganggur proyek.** Faktor serap proyek = min(1; utilisasi (K-125) ÷ utilisasi normal 0,85): 1; 0,7633; 1. Bagian tetap tidak terserap = beban kapasitas menganggur proyek (Februari 81.902.220,85), langsung ke beban pokok, tidak ke kontrak, sehingga tidak masuk biaya kontrak kumulatif. Faktor ini terpisah dari faktor konsultasi (K-31).
Dua tambahan, keduanya nol di masukan ini:
- pool proyek yang jumlah basisnya nol di bulan itu: (variabel + tetap terserap) pool itu ikut beban kapasitas menganggur proyek;
- tenaga langsung di bulan tanpa jam orang: bila jam orang kedua kontrak (K-127) berjumlah nol, **seluruh** biaya SDM kelompok LANGSUNG (K-58) × 0,35 ikut beban kapasitas menganggur proyek bulan itu. Bila jumlahnya tidak nol, berapa pun kecilnya, tambahan ini nol dan seluruh 35% itu dibagi ke kontrak (K-133).

Input: L3.OPS63.KAP_NORMAL_E7 (mengisi L2.E7.KAP_NORMAL).

**K-132 Urutan alokasi pool proyek.** Sama dengan K-32, memakai basis per kontrak (tabel K-129), lalu ditambah bagian mengikuti kegiatan (K-129a). Hasilnya **overhead proyek per kontrak**.

**K-133 Upah langsung per kontrak.** **Seluruh** biaya SDM kelompok LANGSUNG (K-58, termasuk upah harian tenaga lepas konsultasi) × 0,35 dialokasikan ke kontrak menurut porsi jam orang kontrak (K-127) terhadap jam orang kedua kontrak. Tidak ada pemisahan waktu tenaga yang tidak terpakai dan tidak ada faktor serap di engine ini: selama ada jam orang, seluruh 35% terbebani ke kontrak. Bila jam orang kedua kontrak berjumlah nol, upah langsung nol dan 35% itu masuk beban kapasitas menganggur proyek (K-131); tidak terjadi di masukan ini.

**K-134 Biaya kontrak per kontrak.** = biaya bahan (K-122) + upah langsung (K-133) + biaya subkontraktor dan sewa (K-125) + overhead proyek (K-132) + overhead keterlambatan + biaya transisi (K-126). Ini dasar biaya kumulatif, EAC, dan persentase penyelesaian (K-114).

**K-136 Varians biaya proyek.** Nol pada bulan BP.
Input (pembanding aktual, kosong): L2.E7.BIAYA_GL_BAHAN, L2.E7.BIAYA_GL_UPAH, L2.E7.BIAYA_GL_SUBKON, L2.E7.BIAYA_GL_SEWA, L2.E7.BIAYA_GL_MOBIL, L2.E7.BIAYA_GL_TUNDA, L2.E7.BIAYA_KARTU.

**K-137 Beban pokok proyek.** = jumlah atas kontrak dari (biaya kontrak + beban garansi + beban kerugian kontrak) + beban kapasitas menganggur proyek (K-131, termasuk tenaga langsung di bulan tanpa jam orang) + varians (nol) + beban lisensi tidak terpakai (K-123). Angka ini **sebelum** eliminasi (K-142).

### E.3 Aliran antar-engine dan lingkup

**K-140 Lingkup kanal.** Lapis umum memakai empat kanal: `jam orang (T&M)`, `perangkat dan lisensi pihak ketiga`, `proyek harga tetap dan milestone`, `layanan terkelola berlangganan`. Daftar kanal kedua engine sama. Angka per kanal di lapis umum (pendapatan neto, dasar piutang, dasar PPN, volume jual) = angka engine konsultasi + angka engine proyek; di masukan ini dua kanal pertama hanya berisi konsultasi dan dua kanal terakhir hanya berisi proyek.

**K-141 Jam konsultan ke proyek.**
- **Sisi penjual:** 10% pendapatan neto kanal `jam orang (T&M)` (K-16) adalah penjualan ke engine proyek. Ia sudah termasuk di volume, tarif, dan pendapatan neto; tidak ada volume tambahan.
- **Sisi pembeli:** subkontraktor pembangunan dan integrasi di proyek (K-124), dari porsi dan harga **isian**. Pakai harga isian apa adanya; di masukan ini hasilnya persis sama dengan penjualan internal, jadi eliminasi bersih. Tidak ada aturan yang menyamakan keduanya: bila berbeda, penjualan internal tetap dari K-142 dan biaya proyek tetap dari K-124.

**K-142 Penjualan internal dan eliminasi.** Penjualan internal = pendapatan neto kanal `jam orang (T&M)` × 10% = 387.109.800; 276.507.000; 410.810.400. Dasarnya pendapatan neto, bukan dasar tagihan, dan tidak memuat penagihan ulang perjalanan.
- **Pendapatan bersih** = jumlah pendapatan neto keempat kanal kedua engine (K-16, K-116) + penagihan ulang biaya perjalanan (K-15) − penjualan internal.
- **Beban pokok penjualan** = beban pokok konsultasi (K-37) + beban pokok proyek (K-137) − penjualan internal. Yang dikurangkan **nilai penjualan** internal, bukan biaya jamnya. Biaya proyek kumulatif, EAC, dan persentase penyelesaian tetap memakai subkontraktor penuh.
- **Dasar piutang** kanal `jam orang (T&M)` = dasar tagihan × 0,9 (K-19 butir 6); **dasar PPN keluaran** kanal itu = (dasar tagihan + penagihan di muka diterima) × 0,9 (K-19 butir 7).
- **Pembelian bersih** untuk PPN masukan dan utang usaha = pembelian barang konsultasi (K-24) + pembelian proyek (K-125) − penjualan internal.
- **Tidak dieliminasi:** komisi kanal `jam orang (T&M)` (dari pendapatan neto penuh, K-41), pekerjaan belum ditagih (K-19 butir 1), pengakuan dari uang muka (K-19 butir 3).

**K-143 Biaya bersama lapis umum.** Dibagi 0,65 konsultasi dan 0,35 proyek (jumlahnya 1):
- biaya SDM kelompok LANGSUNG: konsultasi lewat K-33, proyek lewat K-133. Porsi ini berlaku atas **seluruh** biaya kelompok, termasuk upah harian tenaga lepas: 35% upah tenaga lepas konsultasi dipikul proyek;
- biaya SDM kelompok TIDAK_LANGSUNG dan STAF_PABRIK: pool 1 dan 2 kedua engine (konsultasi sesudah kapitalisasi, K-28);
- penyusutan aset tetap dan aset hak guna bertujuan PABRIK: pool 3 kedua engine.

**K-144 Penjumlahan angka kedua engine di lapis umum.**

| Angka di lapis umum | Konsultasi (E8) | Proyek (E7) |
|---|---|---|
| Pendapatan neto per kanal | K-16 | K-116 |
| Dasar piutang per kanal | K-19 butir 6 | dasar piutang K-119 |
| Dasar PPN keluaran per kanal | K-19 butir 7 | uang muka diterima + termin bruto − pelunasan (K-119) |
| Pendapatan sampingan (tunai, kena PPN) | penagihan ulang perjalanan (K-15) | nol |
| Volume jual per kanal | K-12 butir 2 | nol |
| Penjualan internal | K-142 | nol |
| Beban pokok | K-37 | K-137 |
| Beban penjualan engine | K-18 | K-118 |
| Overhead tunai | K-38 | pool 4–10 + bagian mengikuti kegiatan (K-129, K-129a) |
| Pembelian | K-24 | bahan diterima + subkontraktor + sewa (K-125) |
| Persediaan | saldo perangkat dan lisensi (K-25) | saldo lisensi dan cloud − cadangan (K-122, K-123) |
| Aset operasi lain | pekerjaan belum ditagih + uang muka perjalanan | aset kontrak + piutang retensi |
| Liabilitas operasi lain | liabilitas kontrak (K-19) | liabilitas kontrak + uang muka + provisi garansi + provisi kerugian |
| Upah harian kelompok LANGSUNG | K-52 | nol (K-128) |
| Aset tetap kelolaan engine, kapitalisasi, amortisasi | K-28 | nol |

**K-145 Urutan hitung tiap bulan.**
1. Volume, jam, dan kapasitas kedua engine (K-10 sampai K-12, K-20 sampai K-22, K-113, K-125, K-127).
2. Penyusutan dan sewa (I, J), upah harian (K-52), lalu biaya SDM (K-58).
3. Konsultasi: harga dan pendapatan (K-13 sampai K-19), barang dan biaya langsung (K-23 sampai K-27), pengembangan (K-28), pool dan beban pokok (E.1).
4. Proyek: anggaran dan nilai kontrak (K-110 sampai K-112), bahan dan subkontraktor (C.2), pool dan biaya kontrak (E.2), lalu EAC, pendapatan, termin, dan saldo kontrak (K-114 sampai K-119c).
5. Eliminasi (K-142), lalu lapis umum (F sampai N).

---

## F. Beban penjualan

**K-40† Pengiriman.** Volume jual kanal (K-12 butir 2, jumlah atas lini) × ongkos kirim per unit kanal itu. Hanya kanal `perangkat dan lisensi pihak ketiga` yang berisi (75.000 per unit), dan volumenya menjumlahkan unit perangkat **dan** unit lisensi: (20 + 300) × 75.000 = 24.000.000 di Januari. Volume memuat porsi agen. Tidak diindeks; masuk dasar PPN masukan (K-81) dan utang lain-lain (K-92), tidak masuk akrual.
Input: L1.8.KIRIM_UNIT.

**K-41† Komisi.** Pendapatan neto kanal **sebelum** eliminasi internal (K-16) × persen komisi kanal itu: `jam orang (T&M)` 1%, `perangkat dan lisensi pihak ketiga` 2%, kanal proyek kosong. Komisi jam orang karena itu juga dihitung atas 10% penjualan ke proyek; penagihan ulang perjalanan bukan dasarnya. Dibayar tunai di bulan yang sama, tanpa PPN masukan, tanpa utang, dan tanpa akrual.
Input: L1.8.KOMISI_PCT.

**K-42† Promosi.** Dasar promosi (40 juta) × indeks inflasi. Masuk dasar PPN masukan (K-81) dan utang lain-lain, tidak masuk akrual.
Input: L1.8.PROMOSI_DASAR.

**K-43† Listing dan program dagang tidak dipotong di faktur.** Nominal per kanal per bulan (4 juta di `perangkat dan lisensi pihak ketiga`), tidak diindeks. Masuk dasar PPN masukan dan utang lain-lain, tidak masuk akrual.
Input: L1.8.LISTING.

**K-44† Isi beban penjualan.** Pengiriman (K-40) + komisi (K-41) + promosi (K-42) + listing (K-43) + biaya SDM kelompok JUAL + penyusutan aset tetap dan aset hak guna bertujuan JUAL (hanya kendaraan pemasaran, Januari dan Februari) + beban kerugian piutang (K-90; boleh negatif) + beban penjualan engine (K-18 konsultasi + K-118 proyek). Beban penjualan engine masuk dasar PPN masukan dan utang lain-lain, tidak masuk akrual.

---

## G. Beban umum dan administrasi

**K-45† Isi beban umum.**
- 14 pos beban umum tunai per departemen, masing-masing dasar × indeks inflasi. Di masukan ini ada dua departemen dan tujuh pos yang berisi: sewa kantor 60 juta, listrik dan air 15 juta, telepon dan internet 20 juta, ATK 5 juta, jasa profesional 35 juta, TI 25 + 10 juta, administrasi bank 3 juta; jumlah dasarnya 173 juta per bulan. Semuanya masuk dasar PPN masukan, akrual, dan utang lain-lain (K-92).
- Biaya SDM kelompok UMUM.
- Penyusutan aset tetap dan aset hak guna bertujuan UMUM (peralatan kantor).
- Beban imbalan kerja pascakerja seluruhnya (K-57).
- Amortisasi biaya dibayar di muka (K-65).
- Alokasi biaya bersama dari entitas lain = biaya bersama × porsi entitas (20 juta × 25% = 5 juta per bulan). Tidak diindeks, dibayar tunai di bulan yang sama, tidak kena PPN, dan tidak masuk akrual maupun utang. Ini berbeda dari pembagian biaya bersama kedua engine (K-143).

Input: L1.10.SEWA_KANTOR_DASAR, L1.10.UTIL_KANTOR_DASAR, L1.10.KOMUNIKASI_DASAR, L1.10.ATK_DASAR, L1.10.PERJALANAN_DASAR, L1.10.PROFESIONAL_DASAR, L1.10.IZIN_DASAR, L1.10.ASURANSI_DASAR, L1.10.TI_DASAR, L1.10.PEML_KANTOR_DASAR, L1.10.REPRESENTASI_DASAR, L1.10.SUMBANGAN_DASAR, L1.10.BANK_DASAR, L1.10.LAIN_UMUM_DASAR (semuanya per departemen), L1.18.BIAYA_BERSAMA, L1.18.PORSI_ENTITAS.

---

## H. Sumber daya manusia

**K-50† Kelompok dan jumlah orang.** Lima kelompok: LANGSUNG (konsultan dan tim proyek, 130 orang), TIDAK_LANGSUNG (14), STAF_PABRIK (staf operasi konsultasi dan proyek, 12), JUAL (8), UMUM (16); tetap sepanjang horizon. Jumlah orang bulanan = jumlah dasar + jumlah khusus (kosong). Jumlah orang LANGSUNG **diisi**, tidak mengikuti jam dibutuhkan kedua engine. Tenaga lepas (K-10) tidak menambah jumlah orang kelompok LANGSUNG; biayanya mengikuti K-52.
Input: L1.9.HC_DASAR, L1.9.HC_KHUSUS (kosong), L1.9.KELOMPOK.

**K-51† Gaji bulanan.** Dasar upah per orang = (gaji pokok + tunjangan tetap) × indeks upah × (1 + skenario upah). Gaji bulan itu = jumlah orang × dasar upah × (1 + persen lembur). Lembur adalah persen dari dasar upah (LANGSUNG dan TIDAK_LANGSUNG 5%, kelompok lain kosong) dan tidak terkait dengan jam lembur di K-10. Contoh LANGSUNG: 130 × 16.000.000 × 1,07 × 1,05 = 2.336.880.000.
Input: L1.9.GAJI_POKOK, L1.9.TUNJANGAN, L1.9.LEMBUR_PCT.

**K-52† Upah harian tenaga lepas.** Hanya untuk kelompok LANGSUNG, **di atas** gaji bulanannya. Upah harian = jumlah jam tenaga lepas engine konsultasi (K-10, jam **tersedia**) × tarif jam harian (120.000) × indeks upah × (1 + skenario upah). Engine proyek menyumbang nol (K-128). Tidak ada upah borongan dan tidak ada biaya shift (K-11a, K-111a), jadi angka ini sudah angka akhir yang masuk ke biaya SDM. Januari: 456 × 120.000 × 1,07 = 58.550.400.
Input: L1.9.TARIF_JAM_HARIAN; jamnya dari K-10.

**K-53† THR.** THR diakru setiap bulan sebesar jumlah orang × dasar upah × faktor THR ÷ 12, per kelompok (dasar upah tanpa lembur). Pada bulan pembayaran THR (nomor bulan kalender 1–12; di masukan: 3), seluruh saldo utang THR awal bulan ditambah akrual bulan itu dibayar tunai, sehingga saldo akhirnya nol. Di luar bulan itu tidak ada pembayaran.
Input: L1.9.FAKTOR_THR, L1.9.BULAN_THR.

**K-54† Bonus.** Sama dengan THR, memakai faktor bonus (0,5 untuk kelima kelompok) dan bulan bonus (di masukan: 2). Jadi seluruh utang bonus (saldo pembuka + akrual Januari + akrual Februari) dibayar di Februari, dan di akhir Maret saldonya hanya akrual Maret.
Input: L1.9.FAKTOR_BONUS, L1.9.BULAN_BONUS.

**K-55† BPJS bagian perusahaan.** Per kelompok dan per program (Kesehatan, JHT, JKK, JKM, JP): jumlah orang × min(dasar upah; batas upah program) × tarif program. Batas kosong berarti tanpa batas (JHT, JKK, JKM). Satu tarif per program berlaku untuk semua kelompok. Dasar iuran tidak termasuk lembur dan upah harian. Di masukan ini batas Kesehatan (12 juta) dan batas JP (10 juta) mengikat untuk semua kelompok **kecuali** TIDAK_LANGSUNG (dasar upah 8,56 juta). Iuran bagian karyawan, potongan PPh 21, dan iuran atas tenaga lepas tidak dimodelkan.
Input: L1.9.TARIF_KES, L1.9.BATAS_KES, L1.9.TARIF_JHT, L1.9.BATAS_JHT, L1.9.TARIF_JKK, L1.9.BATAS_JKK, L1.9.TARIF_JKM, L1.9.BATAS_JKM, L1.9.TARIF_JP, L1.9.BATAS_JP.

**K-56† Utang gaji dan utang BPJS.** Saldo utang gaji per kelompok = (gaji bulanan + upah harian bulan itu, hanya LANGSUNG) × hari gaji belum dibayar (5) ÷ hari kalender, untuk **kelima** kelompok termasuk LANGSUNG. Inilah satu-satunya utang gaji di model; kedua engine tidak mencatat utang gaji sendiri. Saldo utang BPJS per kelompok = iuran perusahaan bulan itu × hari BPJS belum disetor (10) ÷ hari kalender. Sisa beban dianggap dibayar tunai bulan itu.
Input: L1.9.HARI_BAYAR_GAJI, L1.9.HARI_BAYAR_BPJS.

**K-57† Imbalan kerja pascakerja (PSAK 219).** Beban imbalan kerja bulanan (25 juta) diambil dari laporan aktuaria dibagi per bulan. Seluruhnya disajikan di beban umum dan bersifat nonkas. Pembayaran pesangon (40 juta di Februari) mengurangi liabilitas dan kas, tanpa beban. Pengukuran kembali (positif = liabilitas naik; 15 juta di Maret) dicatat ke penghasilan komprehensif lain dengan tanda berlawanan, tanpa melalui laba rugi. Liabilitas akhir = awal + beban − pembayaran + pengukuran kembali.
Input: L1.9.IMBALAN_KERJA, L1.9.BAYAR_PESANGON, L1.9.UKUR_ULANG.

**K-58† Biaya SDM per kelompok dan tujuannya.** Biaya SDM kelompok = gaji bulanan + upah harian (K-52, hanya LANGSUNG) + THR + bonus + iuran BPJS (lima program). Imbalan kerja pascakerja tidak termasuk. Tiga kelompok pertama dibagi 0,65 konsultasi dan 0,35 proyek (K-143). Tujuannya:
- LANGSUNG: 65% ke upah langsung per lini jasa dan beban tenaga menganggur (K-33); 35% ke upah langsung per kontrak (K-133);
- TIDAK_LANGSUNG: ke pool 1 kedua engine (K-29, K-129), kecuali bagian konsultasi yang dikapitalisasi (K-28);
- STAF_PABRIK: ke pool 2 kedua engine, kecuali bagian konsultasi yang dikapitalisasi;
- JUAL ke beban penjualan;
- UMUM ke beban umum.

---

## I. Aset tetap

**K-60† Register dan saldo pembuka.** Setiap aset punya tujuan (PABRIK, JUAL, UMUM), umur manfaat dalam bulan, dan nilai sisa. Harga perolehan dan akumulasi penyusutan pembuka diambil apa adanya dari register aset (saldo per 31 Des 2026), sama dengan saldo pembuka neraca untuk aset itu; akumulasi tidak dihitung ulang dari tanggal perolehan.
Input: L1.11.ASET, L1.11.TUJUAN, L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.HARGA_AWAL, L1.11.AKUM_AWAL.

**K-61† Belanja modal dan aset dalam penyelesaian.** Belanja modal dibayar tunai pada bulan diisi (tanpa utang capex), dicatat ke aset dalam penyelesaian, dan dikenai PPN masukan (K-81). Pada bulan siap pakai, seluruh saldo aset dalam penyelesaian (AdP) aset itu, termasuk belanja bulan itu, dipindah ke harga perolehan. Di masukan ini perangkat lab pengujian baru dibelanjakan Januari (400 juta) dan Februari (200 juta) dan siap pakai Februari: AdP 400 juta di akhir Januari dan nol sesudahnya.
Input: L1.11.CAPEX, L1.11.BULAN_SIAP.

**K-62† Penyusutan.** Metode garis lurus: penyusutan bulanan = (harga perolehan − nilai sisa) ÷ umur (bulan). Penyusutan penuh satu bulan mulai bulan siap pakai (aset baru) atau bulan perolehan (aset lama, dari tanggal register). Penyusutan berhenti setelah umur habis, dihitung dari bulan perolehan. Aset dalam penyelesaian tidak disusutkan. Nilai sisa yang kosong berarti nol. Penyusutan per tujuan:
- PABRIK (server dan perangkat jaringan, laptop konsultan, perangkat lab pengujian baru mulai Februari): dibagi ke pool 3 konsultasi (65%) dan pool 3 proyek (35%) (K-143);
- JUAL (kendaraan pemasaran) ke beban penjualan;
- UMUM (peralatan kantor) ke beban umum.

Aset pengembangan kelolaan engine tidak dicatat di register ini (K-28). Jumlah unit lingkungan kerja di K-11 dan K-125 tidak dihitung dari register ini.
Input: L1.11.UMUR, L1.11.NILAI_SISA, L1.11.TGL, L1.11.BULAN_SIAP, L1.11.TUJUAN. (L1.11.PENY_GL hanya pembanding bulan aktual.)

**K-63† Pelepasan aset tetap.** Pada bulan pelepasan, harga perolehan dan akumulasi penyusutan **per akhir bulan lalu** dihapus, dan aset tidak disusutkan pada bulan itu. Laba (rugi) pelepasan = hasil penjualan − (harga perolehan − akumulasi) dan disajikan di pendapatan (beban) lain-lain. Hasil kas masuk arus kas investasi. Pelepasan tidak dikenai PPN keluaran. Di masukan ini kendaraan pemasaran dilepas Maret dengan hasil 260 juta; nilai bukunya akhir Februari 233.333.333,33, jadi **laba** 26.666.666,67.
Input: L1.11.BULAN_LEPAS, L1.11.HASIL_JUAL.

---

## J. Sewa, biaya dibayar di muka, akrual, provisi

**K-64† Sewa (PSAK 116).** Pembayaran sewa tetap setiap bulan, dibayar **di muka** setiap awal bulan mulai bulan mulai sewa. Di masukan ini ruang kantor proyek (tujuan **PABRIK**) mulai Februari, 45 juta per bulan untuk 24 bulan, diskonto 11% setahun; pembayaran diisi untuk Februari dan Maret saja, dan nilai kini memakai pembayaran bulan mulai untuk seluruh 24 bulan.
- Liabilitas sewa awal = nilai kini dari sejumlah pembayaran sepanjang masa sewa (bulan), dengan tarif diskonto tahunan ÷ 12, sebagai anuitas di muka (pembayaran pertama tidak didiskonto). Aset hak guna awal sama besar (di masukan ini 974.353.279,56).
- Bunga bulan itu = saldo liabilitas akhir bulan lalu × tarif ÷ 12 (di bulan mulai saldo bulan lalu nol, jadi bunga nol). Liabilitas akhir = awal + tambahan bulan mulai + bunga − pembayaran.
- Aset hak guna disusutkan garis lurus: nilai awal ÷ masa sewa, mulai bulan mulai sewa. Karena bertujuan PABRIK, penyusutannya dibagi ke pool 3 **kedua** engine (65% dan 35%), walau namanya ruang proyek.
- Arus kas: porsi pokok (pembayaran − bunga) di pendanaan; bunga di operasi.

Pembayaran sewa PSAK 116 tidak masuk dasar PPN masukan dalam model ini.
Input: L1.12.SEWA, L1.12.TUJUAN_SEWA, L1.12.MULAI_SEWA, L1.12.MASA_SEWA, L1.12.BAYAR_SEWA, L1.12.DISKONTO.

**K-65† Biaya dibayar di muka.** Setiap pembayaran dibayar tunai tanpa PPN, lalu diamortisasi garis lurus selama masa manfaat (bulan), mulai bulan pembayaran: amortisasi bulan itu adalah jumlah cicilan semua pembayaran yang masa manfaatnya masih berjalan. Amortisasi masuk beban umum. Saldo akhir = awal + pembayaran − amortisasi. Saldo pembuka diamortisasi garis lurus mulai Januari: saldo pembuka ÷ sisa masa saldo awal bila diisi, atau ÷ masa manfaat bila tidak, dan berhenti saat saldo pembuka habis. Di masukan ini saldo pembuka 24 juta ÷ sisa masa 3 bulan = 8 juta per bulan (habis di Maret), dan pembayaran Januari 120 juta bermasa 12 bulan menambah 10 juta per bulan.
Input: L1.12.PREPAID_BAYAR, L1.12.MASA_MANFAAT, L1.12.SISA_MASA_AWAL.

**K-66† Akrual beban.** Akrual (beban sudah terjadi, faktur belum diterima) = (beban umum tunai, 14 pos K-45 + overhead tunai **kedua** engine) bulan itu × hari akrual (5) ÷ hari kalender. Overhead tunai konsultasi = K-38 (pool 4–10 + biaya perjalanan + subkontraktor konsultasi + biaya langsung lain); overhead tunai proyek = pool 4–10 (bagian dasar + bagian mengikuti kegiatan, K-129, K-129a). Akrual tanpa PPN.
Tidak masuk dasar akrual: pembelian perangkat, lisensi, dan cloud; subkontraktor dan sewa proyek; overhead keterlambatan dan biaya transisi; pengiriman; komisi; promosi; listing; beban penjualan engine; biaya bersama; semua biaya SDM; kapitalisasi pengembangan. Hari akrual dan hari utang lain-lain (K-92) adalah dua periode berurutan, bukan dua pengukuran untuk hari yang sama.
Input: L1.12.HARI_AKRUAL.

**K-67 Provisi umum.** Beban provisi disajikan di pendapatan (beban) lain-lain sebagai pengurang dan bersifat nonkas. Pemakaian provisi mengurangi saldo provisi dan kas. Saldo = awal + beban − pemakaian.
Input: L1.12.PROVISI_BEBAN, L1.12.PROVISI_PAKAI.

**K-68† Derivatif dan kas dibatasi.** Tidak dipakai di masukan ini.
Input: L1.12.DERIVATIF_NW, L1.12.DERIVATIF_KAS, L1.12.PORSI_LINDUNG, L1.12.KAS_DIBATASI_LAIN.

---

## K. Pendanaan

**K-70 Pinjaman berjangka.** Pencairan menambah dan angsuran pokok (sesuai jadwal) mengurangi saldo pinjaman. Bunga bulan itu = saldo pinjaman **akhir bulan lalu** × suku bunga tahunan ÷ 12. Pencairan atau penarikan bulan itu belum berbunga. Bunga dibayar tunai bulan itu (tanpa utang bunga) dan disajikan di arus kas operasi; pencairan dan angsuran di pendanaan.
Input: L1.12.FASILITAS, L1.12.JENIS (= BERJANGKA), L1.12.CAIR, L1.12.ANGSURAN, L1.12.BUNGA_PCT.

**K-71† Rekening koran (revolver) dan kas minimum.** Ada satu fasilitas revolver. Kas sebelum revolver = kas akhir bulan lalu + arus kas operasi + arus kas investasi + arus kas pendanaan sebelum revolver (+ efek kurs atas kas, nol). Bila kas itu di bawah kas minimum (2 miliar), revolver ditarik sebesar kekurangannya, paling banyak sampai sisa plafon (plafon 3 miliar − saldo revolver akhir bulan lalu). Bila kas itu di atas kas minimum, kelebihannya dipakai melunasi revolver, paling banyak sebesar saldo revolver akhir bulan lalu. Kas akhir = kas sebelum revolver + penarikan − pelunasan. Bunga revolver mengikuti K-70 (dari saldo akhir bulan lalu; saldo pembuka nol). Penarikan dan pelunasan revolver masuk arus kas pendanaan. Pada masukan ini saldo revolver nol di Januari dan Februari (kas di atas minimum, tidak ada yang dilunasi); di Maret kas sebelum revolver **negatif** sekitar 99 juta (THR dan dividen), sehingga revolver ditarik dan kas akhir **tepat 2 miliar**. Penarikan Maret belum berbunga.
Input: L1.12.JENIS (= REVOLVER), L1.12.PLAFON, L1.12.BUNGA_PCT, L1.12.KAS_MIN.

**K-72 Ekuitas.** Setoran modal menambah modal disetor dan kas (pendanaan). Dividen mengurangi saldo laba dan dibayar tunai di bulan yang sama (pendanaan), tanpa utang dividen. Saldo laba akhir = awal + laba bersih − dividen. Akumulasi penghasilan komprehensif lain = awal + penghasilan komprehensif lain bulan itu.
Input: L1.13.SETOR_MODAL, L1.13.DIVIDEN.

---

## L. Pajak

**K-80† PPN keluaran.** Terutang pada bulan penagihan. Dasar per kanal:
- konsultasi: (dasar tagihan + penagihan di muka diterima bulan itu) × (1 − porsi penjualan internal) (K-19 butir 7). Pendapatan yang diakui dari uang muka tidak dikenai PPN lagi;
- proyek: uang muka diterima + termin bruto − pelunasan uang muka (K-119). Uang muka proyek **dikenai** PPN saat diterima, dan retensi ditahan tidak mengurangi dasar.

Saldo pembuka uang muka kontrak kedua engine dianggap sudah dipungut PPN-nya sebelum horizon.

PPN keluaran = (jumlah atas kanal dari dasar kanal × porsi kena PPN kanal itu (1 untuk keempatnya) + penagihan ulang biaya perjalanan (K-15), seluruhnya) × tarif PPN (11%).
Input: L1.13.TARIF_PPN, L1.13.PORSI_KENA_PPN.

**K-81† PPN masukan dan dasar pembelian non-bahan.** Dapat dikreditkan pada bulan pembelian atau beban terjadi. PPN masukan = (pembelian bersih + dasar pembelian non-bahan + belanja modal register aset, K-61) × tarif PPN × porsi pembelian yang membawa PPN dapat dikreditkan (90%). Satu porsi berlaku untuk semua jenis pembelian.
- **Pembelian bersih** = nilai pembelian perangkat dan lisensi (K-24) + pembelian proyek (nilai cloud diterima + subkontraktor + sewa, K-125) − penjualan internal (K-142). Yang dihitung yang **dibeli**, bukan yang dipakai.
- **Dasar pembelian non-bahan** = 14 pos beban umum tunai (K-45) + overhead tunai kedua engine (K-66) + pengiriman (K-40) + promosi (K-42) + listing (K-43) + beban penjualan kedua engine (K-18, K-118).

Tidak masuk dasar: kapitalisasi aset pengembangan (K-28); overhead keterlambatan dan biaya transisi (K-126); biaya perbaikan garansi (K-119b); gaji, upah, BPJS, komisi, biaya dibayar di muka, sewa PSAK 116, bunga, imbalan kerja, alokasi biaya bersama, penyusutan dan amortisasi, dan pajak. PPN yang tidak dapat dikreditkan (10%) tidak ditambahkan ke beban mana pun.
Input: L1.13.TARIF_PPN, L1.13.PORSI_PPN_MASUKAN.

**K-82† Setoran dan saldo PPN.** Saldo PPN akhir = saldo awal + PPN keluaran − PPN masukan − setoran. Setoran bulan itu = saldo PPN kurang bayar akhir bulan lalu (bila positif; saldo pembuka 350 juta disetor Januari); seluruh kurang bayar bulan lalu disetor bulan ini. Saldo lebih bayar tidak disetor dan dikompensasikan ke bulan berikut (tanpa restitusi). Di pos laporan saldo PPN tidak dipecah: saldo **bertanda** (positif kurang bayar, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldonya positif di ketiga bulan.

**K-83† PPh badan (metode tahun berjalan).** Penghasilan kena pajak tahun berjalan = laba sebelum pajak kumulatif Januari s.d. bulan itu + koreksi fiskal kumulatif (10 juta per bulan) − rugi fiskal awal tahun (kosong, nol). PPh tahun berjalan = max(0; penghasilan kena pajak) × tarif PPh (22%). Beban pajak kini bulan itu = PPh tahun berjalan bulan itu − PPh tahun berjalan bulan lalu (di Januari: seluruh PPh tahun berjalan Januari). Februari rugi, jadi beban pajak kininya **negatif** (−58.926.657,98). Koreksi fiskal positif menambah penghasilan kena pajak.
Input: L1.13.TARIF_PPH, L1.13.KOREKSI, L1.13.RUGI_FISKAL_AWAL (kosong).

**K-84† Pembayaran PPh dan utang PPh.** Angsuran PPh 25 (230 juta per bulan) dan pelunasan PPh 29 (150 juta di Maret) dibayar tunai sesuai input bulanan. Utang PPh akhir = awal (300 juta) + beban pajak kini − PPh 25 − PPh 29. Saldo **bertanda** (positif utang, negatif lebih bayar) seluruhnya berada di liabilitas modal kerja (K-96) dan tidak dipindah ke aset. Di masukan ini saldonya positif di Januari dan Februari dan **negatif** di Maret; saldo negatif itu mengurangi liabilitas modal kerja. Pembayaran pajak masuk arus kas operasi.
Input: L1.13.PPH25, L1.13.BAYAR_PPH29.

**K-85† Pajak tangguhan.** Saldo aset (liabilitas) pajak tangguhan neto per akhir bulan diisi dari rekonsiliasi beda temporer (pembuka 38 juta; lalu 40, 42, dan 45 juta). Beban (manfaat) pajak tangguhan = saldo bulan lalu − saldo bulan itu (−2, −2, dan −3 juta: manfaat); nonkas. Saldo **bertanda** masuk jumlah aset (K-102): positif menambah, negatif mengurangi.
Input: L1.13.PAJAK_TANGGUHAN_SALDO.

**K-86 PPh final.** Tidak ada penghasilan final di OPS-63 (nol).

**K-87 Laba bersih.** Laba bersih = laba sebelum pajak − beban pajak kini − beban pajak tangguhan − beban PPh final.

---

## M. Modal kerja

**K-90† Piutang usaha dan cadangan kerugian.** Saldo piutang per kanal = dasar piutang kanal bulan itu × (1 + porsi kena PPN × tarif PPN) × hari piutang (DSO) ÷ hari kalender. Dasar piutang: K-19 butir 6 untuk dua kanal konsultasi (sesudah pekerjaan belum ditagih, uang muka, dan porsi internal), K-119 untuk dua kanal proyek (termin sesudah uang muka dan retensi). Keduanya **bukan** pendapatan. DSO 40 (`jam orang (T&M)`), 30 (perangkat dan lisensi), 45 (proyek), 30 (layanan terkelola); faktor hari boleh di atas 1, dan saldo tetap dihitung dari tagihan bulan itu saja. Kanal proyek nol di Januari karena tidak ada termin, walau saldo pembukanya 1,4 M. Cadangan kerugian per kanal = saldo piutang × persen cadangan. Beban kerugian piutang bulan itu = jumlah cadangan akhir − jumlah cadangan bulan lalu (negatif = pemulihan, terjadi di Januari); disajikan di beban penjualan (K-44) dan nonkas. Penghapusan piutang tidak dimodelkan.
Input: L1.14.DSO, L1.14.CKPN_PCT.
Saldo awal: L1.14.PIUTANG dan L1.14.CKPN_SALDO per kanal.

**K-91† Utang usaha.** Saldo = pembelian bersih bulan itu (K-81, sudah dikurangi penjualan internal; termasuk subkontraktor dan sewa proyek) × (1 + tarif PPN × porsi PPN masukan) × hari utang bahan (30) ÷ hari kalender.
Input: L1.14.DPO_BAHAN.

**K-92† Utang lain-lain (opex).** Saldo = dasar pembelian non-bahan (K-81) × (1 + tarif PPN × porsi PPN masukan) × hari utang lain (20) ÷ hari kalender. Hari utang lain-lain adalah hari sesudah faktur, sedangkan hari akrual (K-66) adalah hari sebelum faktur. Belanja modal dan kapitalisasi aset pengembangan tidak menimbulkan utang.
Input: L1.14.DPO_LAIN.

**K-93† Uang muka lapis umum.** Uang muka pemasok diisi sebagai saldo akhir bulan (20, 20, 15 juta; pembuka 15 juta); perubahannya adalah arus kas operasi. Uang muka pelanggan lapis umum kosong (nol); uang muka pelanggan dicatat di engine (K-19, K-119).
Input: L1.14.UM_PELANGGAN (kosong), L1.14.UM_PEMASOK.

**K-94† Persediaan di neraca.** Persediaan = saldo Rp perangkat dan lisensi untuk dijual kembali (K-25) + saldo Rp lisensi dan cloud proyek (K-122) − cadangan lisensi tidak terpakai (K-123).

**K-95† Aset modal kerja.** Piutang usaha bruto − cadangan kerugian piutang + persediaan (K-94) + aset operasi lain kedua engine (konsultasi: pekerjaan belum ditagih semua kanal, K-19, dan uang muka perjalanan, K-26; proyek: aset kontrak, K-119a, dan piutang retensi, K-119) + piutang talangan (nol) + uang muka pemasok + biaya dibayar di muka + PPh final dibayar di muka (nol). **PPN lebih bayar dan PPh badan lebih bayar tidak masuk pos ini**; keduanya tetap bertanda di liabilitas modal kerja (K-96).
Input: L1.14.TALANGAN, L1.14.HARI_TAGIH_TALANGAN (keduanya kosong).

**K-96† Liabilitas modal kerja.** Utang usaha (K-91) + utang lain-lain (K-92) + uang muka pelanggan lapis umum (nol) + akrual + utang THR + utang gaji (K-56) + utang BPJS + utang bonus + liabilitas imbalan kerja + utang PPh badan (saldo **bertanda**, K-84) + saldo PPN (saldo **bertanda**, K-82) + utang PPh final (nol) + provisi + liabilitas operasi lain kedua engine (konsultasi: liabilitas kontrak, K-19; proyek: liabilitas kontrak, K-119a, saldo uang muka, K-119, provisi garansi, K-119b, dan provisi kerugian kontrak, K-119c).

---

## N. Laporan

**K-100† Laba rugi.** Urutan penyajian:
- Pendapatan bersih (K-142)
- − Beban pokok penjualan (K-142)
- = Laba kotor
- − Beban penjualan (K-44)
- − Beban umum (K-45)
- \+ Pendapatan (beban) lain-lain: laba pelepasan aset register (K-63) + input lain-lain (5 juta di Februari) − beban provisi (K-67); kedua engine tidak menyumbang pos ini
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
  - − laba pelepasan aset register (K-63)
  - − kenaikan aset modal kerja (K-95)
  - \+ kenaikan liabilitas modal kerja (K-96)
  - − pengukuran kembali imbalan kerja (15 juta di Maret: pos nonkas yang menaikkan liabilitas imbalan kerja tanpa lewat laba, jadi dikurangkan)
  - − laba selisih kurs nonkas (nol)
  - − perubahan nilai wajar derivatif di laba rugi + kas derivatif (nol)

  Karena itu bunga pinjaman, bunga sewa, pajak, PPN atas pembelian (termasuk PPN atas belanja modal), uang muka pelanggan kedua engine, biaya perbaikan garansi, dan pembayaran biaya dibayar di muka berada di operasi. Biaya SDM yang dikapitalisasi tidak ada di laba bersih dan tidak ada di operasi; ia muncul di investasi.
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

Setiap pos rincian dihitung per bulan (bukan kumulatif, kecuali yang namanya kumulatif atau saldo) menurut kebijakan yang dirujuk. Kalimat "tidak termasuk" menyebut hal yang paling mudah keliru dimasukkan. Sel yang tidak punya isian bernilai nol, bukan kosong.

| Pos | Definisi: termasuk dan tidak termasuk |
|---|---|
| L3.OPS63.HARGA_EFEKTIF_HW | Harga pengakuan perangkat keras per unit (K-13) = harga jual − (1 − porsi prinsipal) × harga beli; **sebelum** diskon 2%; tanpa skenario harga; satu angka untuk semua unit, prinsipal dan agen. |
| L3.OPS63.HARGA_EFEKTIF_LIS | Harga pengakuan lisensi per unit (K-13), cara yang sama dengan porsi prinsipal 0,25; **bukan** harga jual 4 juta. |
| L3.OPS63.FSLI_5 | Biaya subkontraktor kedua engine: subkontraktor konsultasi (K-27) + subkontraktor **dan sewa kapasitas** proyek (K-125); **termasuk** jam konsultan internal, jadi **sebelum** eliminasi. |
| L3.OPS63.FSLI_10 | Aset kontrak proyek kedua kontrak (K-119a) + pekerjaan belum ditagih konsultasi semua kanal (K-19 butir 1); **tidak** termasuk piutang retensi dan uang muka perjalanan. |
| L3.OPS63.FSLI_11 | Liabilitas kontrak kedua kontrak (K-119a) + saldo uang muka **proyek harga tetap** (K-119) + liabilitas kontrak konsultasi (K-19 butir 4); **tidak** termasuk saldo uang muka layanan terkelola dan provisi. |
| L2.E8.VOL_KERJA_P | Unit dikerjakan per lini jasa (K-12) = ditagih + tanpa tagihan; **tidak** termasuk pengerjaan ulang dan permintaan yang tidak dilayani. |
| L2.E8.PDPT_NETO | Pendapatan neto konsultasi per lini × kanal (K-16) = kotor − diskon − potongan capaian layanan; **termasuk** penjualan internal; **tidak** termasuk penagihan ulang perjalanan. |
| L2.E8.IF_PDPT_INTERNAL | Penjualan internal konsultasi (K-142) = 10% pendapatan neto kanal `jam orang (T&M)`; **bukan** 10% dasar tagihan dan bukan biaya jamnya. |
| L2.E8.ASET_BELUM_TAGIH | **Saldo** pekerjaan belum ditagih per kanal (K-19 butir 1), tanpa PPN, **tanpa** dikurangi porsi internal; bukan kenaikannya. |
| L2.E8.DIAKUI_DARI_MUKA | Bagian pendapatan bulan itu yang dilunasi dari uang muka, per kanal (K-19 butir 3), **termasuk** saldo pembuka 300 juta di Januari; **bukan** tambahan pendapatan. |
| L2.E8.TAGIHAN | Dasar tagihan konsultasi per kanal (K-19 butir 5), tanpa PPN; **sebelum** dikali (1 − porsi internal), jadi **bukan** dasar piutang; tidak termasuk penagihan di muka. |
| L2.E8.IF_DASAR_PPN | Dasar PPN keluaran konsultasi per kanal (K-19 butir 7) = (dasar tagihan + penagihan di muka diterima bulan itu) × (1 − porsi internal); **tidak** termasuk penagihan ulang perjalanan, saldo pembuka uang muka, dan dasar PPN proyek; rupiah dasar, bukan PPN-nya. |
| L2.E8.JAM_TERSEDIA | Jam tersedia **reguler** per peran (K-10), termasuk tenaga lepas di junior; **tidak** termasuk jam lembur. |
| L2.E8.JAM_DIBUTUHKAN | Jam dibutuhkan per peran (K-21 butir 1), **termasuk** jam tanpa tagihan, pengerjaan ulang, tinjauan mutu, dan tunggu; **tidak** termasuk jam menganggur. |
| L2.E8.TERSERAP_PCT | Porsi kapasitas orang terserap (K-21 butir 4), ketiga peran digabung, penyebut **dengan** lembur, paling besar 1; **bukan** faktor serap overhead. |
| L2.E8.JAM_ORANG_P | Jam orang per lini jasa (K-22), ketiga peran, termasuk jam tidak tertagih. |
| L2.E8.PAKAI | Pemakaian per lini × barang (K-23) dalam **unit**, hanya porsi prinsipal, **termasuk** pengerjaan ulang dan selisih pakai; bukan rupiah. |
| L2.E8.BELI_RP | Nilai pembelian perangkat dan lisensi per barang (K-24), tanpa PPN; **tidak** termasuk porsi agen, cloud proyek, dan subkontraktor. |
| L2.E8.SALDO_BAHAN | **Saldo** Rp persediaan per barang (K-25), porsi prinsipal saja. |
| L2.E8.BIAYA_DINAS | Biaya perjalanan per lini (K-26), bruto, sudah diindeks; **tidak** dikurangi bagian yang ditagih balik. |
| L2.E8.AMORT_PENGEMBANGAN | Amortisasi bulan itu (K-28) atas kapitalisasi sejak Januari 2027, termasuk kapitalisasi bulan itu; **tidak** ada amortisasi atas saldo pembuka 400 juta karena sisa masanya kosong. |
| L2.E8.UPAH_VARIABEL | Upah harian tenaga lepas (K-52), penuh 100%; **tidak** termasuk gaji bulanan, lembur, THR, bonus, BPJS, dan subkontraktor; engine tanpa biaya shift. |
| L2.E8.FAKTOR_SERAP | Faktor serap konsultasi (K-31) = utilisasi peran penentu ÷ 0,75, paling besar 1; **bukan** faktor proyek. |
| L2.E8.OVH_PRODUK | Overhead per lini jasa (K-32) = alokasi (variabel + tetap terserap) sepuluh pool + bagian mengikuti kegiatan; **tidak** termasuk upah langsung, biaya perjalanan, subkontraktor, dan amortisasi pengembangan. |
| L2.E8.UPAH_PRODUK | Upah langsung per lini jasa (K-33) = biaya SDM LANGSUNG × 0,65 × porsi terserap × porsi jam orang lini; **tidak** termasuk beban tenaga menganggur. |
| L2.E8.BENCH | Beban tenaga menganggur (K-33) = biaya SDM LANGSUNG × 0,65 × (1 − porsi terserap); **tidak** termasuk beban kapasitas menganggur. |
| L2.E8.HPP | Beban pokok per lini jasa (K-37) = barang + upah langsung + perjalanan + subkontraktor + biaya langsung lain + overhead; **tidak** termasuk beban kapasitas menganggur, beban tenaga menganggur, dan amortisasi pengembangan; sebelum eliminasi. |
| L2.E7.NILAI_EFEKTIF | Nilai kontrak efektif per kontrak (K-112) = nilai kontrak awal + VO **sah** kumulatif; **tidak** termasuk 20% VO yang belum sah. |
| L2.E7.EV_BULAN | Nilai terpasang bulan itu per kontrak menurut **anggaran** (K-113), termasuk seluruh volume VO; bukan biaya sebenarnya dan bukan kumulatif. |
| L2.E7.PROGRES_KUM | Progres fisik kumulatif per kontrak (K-113), pembagi termasuk VO; **bukan** persentase penyelesaian berbasis biaya. |
| L2.E7.EAC | Estimasi biaya sampai selesai per kontrak (K-114); **tidak** termasuk beban garansi, kerugian kontrak, lisensi tidak terpakai, dan beban kapasitas menganggur. |
| L2.E7.POC_KUM | Persentase penyelesaian kumulatif per kontrak (K-114) = min(1; biaya kontrak kumulatif ÷ EAC). |
| L2.E7.PDPT_POC | Pendapatan bulan itu per kontrak (K-115); **bukan** termin dan bukan kumulatif. |
| L2.E7.TAGIH_PIUTANG | Dasar piutang per kontrak (K-119) = termin bruto − pelunasan uang muka − retensi ditahan + retensi ditagih; **tanpa** PPN dan **tidak** termasuk uang muka diterima. |
| L2.E7.BELI_RP | Nilai lisensi dan cloud proyek diterima (K-121), tanpa PPN; **tidak** termasuk subkontraktor dan sewa. |
| L2.E7.BIAYA_SUBKON_SEWA | Biaya subkontraktor dan sewa kapasitas per kontrak (K-125), **termasuk** jam konsultan internal; **tidak** termasuk subkontraktor konsultasi. |
| L2.E7.UPAH_PROYEK | Upah langsung per kontrak (K-133) = biaya SDM LANGSUNG × 0,35 × porsi jam orang kontrak; **termasuk** 35% upah tenaga lepas konsultasi. |
| L2.E7.IDLE | Beban kapasitas menganggur proyek (K-131) = bagian tetap pool proyek yang tidak terserap + isi pool yang basisnya nol + biaya tenaga langsung × 0,35 di bulan tanpa jam orang (dua yang terakhir nol di masukan ini); **tidak** termasuk beban kapasitas menganggur konsultasi (K-31) dan bukan biaya kontrak. |
| L2.E7.OVH_PROYEK | Overhead per kontrak (K-132) = alokasi sepuluh pool proyek + bagian mengikuti kegiatan; **tidak** termasuk overhead keterlambatan dan biaya transisi. |
| L2.E7.BIAYA_KONTRAK | Biaya kontrak bulan itu per kontrak (K-134) = bahan + upah langsung + subkontraktor dan sewa + overhead + overhead keterlambatan + biaya transisi; **tidak** termasuk beban garansi, lisensi tidak terpakai, dan beban kapasitas menganggur; sebelum eliminasi. |

### O.2 Isi akun TB

Neraca saldo pembuka hanya berisi akun neraca, jadi akun laba rugi mulai dari nol. Saldo akun laba rugi akhir bulan = jumlah arus Januari sampai bulan itu; debit positif, kredit negatif. TB dicatat **menurut sifat** dan **sebelum eliminasi**: penjualan internal ada di K8_PDPT_JASA, pasangannya ada di HPP_SUBKON_KONTRAK, dan tidak ada akun eliminasi yang terisi. Biaya SDM dan penyusutan dicatat di akunnya sendiri, dan beban tenaga menganggur dicatat lagi walau isinya sudah ada di akun sifat. Beban kapasitas menganggur juga dicatat lagi di IDLE. Karena itu jumlah akun laba rugi TB tidak sama dengan laba bersih laporan (K-100): bebannya lebih besar sebesar K8_BENCH + IDLE. Selain dua akun itu keduanya sama; jumlah semua akun neraca nol.

| Akun | Engine atau lapis | Isi (arus bulanan yang dijumlah) |
|---|---|---|
| K8_PDPT_JASA | konsultasi | pendapatan **kotor** semua lini dan kanal (K-13), termasuk penjualan internal; kredit |
| POTONGAN, K8_POT_SLA | konsultasi | diskon; potongan capaian layanan (K-14); debit |
| K8_PDPT_ULANG | konsultasi | penagihan ulang biaya perjalanan, hanya bagian pekerjaan yang ditagih (K-15); kredit |
| K8_HPP | konsultasi | biaya perangkat dan lisensi yang **dipakai**, semua lini (K-25); hanya porsi prinsipal; **bukan** seluruh beban pokok konsultasi dan bukan pembelian; debit |
| K8_DINAS, K8_SUBKON, K8_LAIN | konsultasi | K-26 (bruto); subkontraktor konsultasi dan biaya langsung lain (K-27) |
| K8_OVH_PEML_ALAT, K8_OVH_KENDARAAN, K8_OVH_UTIL_OPS | konsultasi | pool 4, 5, 7: bagian dasar + bagian mengikuti kegiatan (K-29, K-29a) |
| K8_OVH_LISENSI, K8_OVH_ASURANSI_OPS, K8_OVH_PELATIHAN, K8_OVH_PEML_FASILITAS | konsultasi | pool 6, 8, 9, 10 (K-29) |
| K8_BENCH | konsultasi | beban tenaga menganggur (K-33) |
| K18_BEBAN_AMORT_PENGEMBANGAN | konsultasi | amortisasi aset pengembangan (K-28) |
| KAPITALISASI_BIAYA | konsultasi + proyek | pengurang beban: biaya SDM TIDAK_LANGSUNG dan STAF_PABRIK yang dikapitalisasi bulan itu (K-28); **kredit**; bagian proyek nol (K-117) |
| PDPT_KONSTRUKSI | proyek | pendapatan menurut progres **kedua** kontrak, termasuk layanan terkelola (K-115); kredit |
| HPP_BAHAN_KONTRAK | proyek | biaya bahan kedua kontrak (K-122) |
| HPP_SUBKON_KONTRAK, HPP_SEWA_ALAT_KONTRAK | proyek | subkontraktor (K-124), termasuk jam konsultan internal; sewa kapasitas (K-125) |
| K7_HPP_MOBIL_DEMOB, HPP_OVH_TUNDA | proyek | biaya transisi; overhead keterlambatan (K-126) |
| HPP_PEMELIHARAAN | proyek | beban garansi (K-119b) |
| HPP_RUGI_KONTRAK | proyek | nol (K-119c) |
| BEBAN_NRV | proyek | beban lisensi tidak terpakai (K-123); arus boleh kredit |
| OVH_LAP_UTIL_LAP, OVH_LAP_PEML_ALAT, OVH_LAP_UJI_MUTU | proyek | pool 5, 6, 10: bagian dasar + bagian mengikuti kegiatan (K-129, K-129a) |
| OVH_LAP_KANTOR_LAP, OVH_LAP_KESELAMATAN, OVH_LAP_ASURANSI_CAR, OVH_LAP_PENGAMANAN | proyek | pool 4, 7, 8, 9 (K-129) |
| IDLE | konsultasi + proyek | beban kapasitas menganggur kedua engine (K-31 + K-131); bagian proyek ikut memuat tenaga langsung di bulan tanpa jam orang (nol di masukan ini); debit |
| JUAL_KHUSUS | konsultasi + proyek | K-18 + beban tender dan jaminan K-118 |
| GAJI_POKOK, THR, BONUS, BPJS_KES, BPJS_JHT, BPJS_JKK, BPJS_JKM, BPJS_JP | lapis umum | beban **kelima** kelompok (K-51, K-53 sampai K-55), bukan pembayarannya, sebelum dibagi ke engine dan tanpa dikurangi kapitalisasi (pengurangnya di KAPITALISASI_BIAYA); GAJI_POKOK memuat tunjangan dan lembur |
| UPAH_HARIAN | lapis umum, dari konsultasi | upah tenaga lepas (K-52); proyek nol |
| IMBALAN | lapis umum | beban imbalan kerja (K-57), tanpa pengukuran kembali |
| KIRIM, KOMISI, PROMOSI, LISTING, CKPN_BEBAN | lapis umum | K-40, K-41, K-42, K-43, K-90; arus CKPN_BEBAN Januari kredit |
| GA_SEWA_KANTOR, GA_UTIL_KANTOR, GA_KOMUNIKASI, GA_ATK, GA_PROFESIONAL, GA_TI, GA_BANK | lapis umum | beban umum tunai yang diisi (K-45), kedua departemen dijumlah; tujuh akun GA lain nol |
| JASA_MANAJEMEN, AMORT_PREPAID | lapis umum | alokasi biaya bersama entitas lain (K-45); K-65 |
| PENY, PENY_ROU | lapis umum | penyusutan aset tetap dan aset hak guna, semua tujuan, sebelum dibagi ke engine; tanpa amortisasi pengembangan |
| BUNGA_BANK, BUNGA_SEWA, PDPT_BUNGA | lapis umum | bunga kedua fasilitas (K-70, K-71); K-64; input bulanan (kredit) |
| LAIN_LAIN, LABA_JUAL_ASET, PROVISI_BEBAN | lapis umum | K-100 (kredit, Februari); K-63 (laba: kredit, Maret); K-67 |
| PAJAK_KINI, PAJAK_TANGGUHAN | lapis umum | K-83 (arus Februari kredit), K-85 (manfaat: kredit) |
| VARIANS, VARIANS_KONTRAK, K20_BEBAN_AMORT_LUAR_HPP, PPH_FINAL, SELISIH_KURS, DERIVATIF_LR | semua | nol |

| Akun neraca | Isi (saldo akhir bulan; aset debit, liabilitas dan ekuitas kredit) |
|---|---|
| PPN_MASUK | akun aset tanpa saldo sendiri: jumlah PPN masukan sejak Januari (K-81); debit |
| UTANG_PPN | − (saldo PPN bertanda K-82 + saldo akun PPN_MASUK) |
| PPH25 | akun aset tanpa saldo sendiri: jumlah PPh 25 dibayar sejak Januari (tanpa PPh 29); debit |
| UTANG_PPH | − (utang PPh bertanda K-84 + saldo akun PPH25) |
| K8_ASET_KONTRAK, K8_LIAB_MUKA | konsultasi: pekerjaan belum ditagih semua kanal; liabilitas kontrak (nol tiap akhir bulan) (K-19) |
| K8_PERS_HABIS, K8_UM_DINAS | konsultasi: saldo perangkat dan lisensi (K-25); uang muka perjalanan (K-26) |
| K18_ASET_PENGEMBANGAN | konsultasi: saldo aset pengembangan (K-28) |
| ASET_KONTRAK, LIAB_KONTRAK | proyek: K-119a, jumlah kedua kontrak |
| UM_KONTRAK, PIUTANG_RETENSI | proyek: saldo uang muka **kedua** kontrak; piutang retensi (K-119) |
| PROVISI_PEMELIHARAAN, PROVISI_RUGI_KONTRAK | proyek: saldo provisi garansi **sesudah** biaya perbaikan (K-119b); biaya perbaikan tidak punya akun lain; nol (K-119c) |
| PERS_MATERIAL, PENYISIHAN_PERS | proyek: saldo lisensi dan cloud sebelum cadangan (K-122); cadangan (K-123, kredit) |
| UTANG_GAJI | utang gaji kelima kelompok, **termasuk** LANGSUNG (K-56); satu-satunya akun utang gaji |
| SALDO_LABA | − saldo laba akhir bulan (K-72); **sudah memuat** laba tahun berjalan dan dividen |
| akun neraca lain | saldo neraca pos itu: KAS, PIUTANG (bruto), CKPN (kredit), UM_BELI, PREPAID, ASET_TETAP, AKUM (kredit), ADP, ROU, ASET_PAJAK_TANGGUHAN, UTANG_USAHA, UTANG_LAIN, AKRUAL, UTANG_BPJS, UTANG_THR, UTANG_BONUS, LIAB_IMBALAN, PROVISI (hanya provisi umum K-67), UTANG_BANK (kedua fasilitas), LIAB_SEWA, MODAL, AKUM_OCI (bertanda; debit di Maret) |
| UM_JUAL, PIUTANG_TALANGAN, KAS_DIBATASI_LAIN, DERIVATIF, UTANG_PPH_FINAL | nol |

Akun HPP_JASA, PENJUALAN, PERS_BAHAN, ELIMINASI, dan MAP tidak muncul di TB paket ini.

### O.3 Pos memo yang tidak memengaruhi laporan

Pos berikut adalah memo, rasio, cek, atau penjumlah ulang. Tidak masuk KUNCI, kecuali yang tercantum di `POS-RINCI.csv`.

**Memo konsultasi:** jam lingkungan tersedia, utilisasi alat, dan cek kapasitas alat; jam tertagih, jam menganggur, dan utilisasi tertagih per peran; nama peran penentu; kebutuhan orang per peran; cek pembagian orang per peran (−45,5 orang, karena porsi peran berjumlah 0,65; abaikan); tarif bersih, biaya, upah, dan margin per unit ditagih; markup atas biaya tenaga; rasio biaya SDM; bagian variabel beban pokok; cek mutasi persediaan dan cek alokasi.

**Memo proyek:** RAB dan margin rencana; harga kontrak per item; buku pesanan dan kontrak baru; porsi penyelesaian kumulatif dan ceknya; kebutuhan tenaga dan cek jam orang; biaya per item; margin per kontrak; termin kumulatif dan ceknya; selisih harga beli terhadap harga anggaran; bagian variabel beban pokok; cek alokasi dan cek mutasi bahan.

**Memo lapis khusus:** jumlah pendapatan, beban pokok, dan laba kotor semua kanal; pendapatan per jenis; biaya orang; beban tenaga menganggur; penjumlah ulang per pos laporan keuangan. Semuanya **sebelum** eliminasi antar-engine dan tanpa penagihan ulang perjalanan, jadi tidak sama dengan K-142. Uang muka layanan terkelola disajikan di pos peta "pendapatan diterima di muka".

**Memo lapis umum:** analisis kontribusi; cek jumlah orang; cek biaya bersama (nol karena 0,65 + 0,35 = 1).

**Pembanding aktual** berikut kosong pada bulan BP, dan cek yang merujuknya tidak dinilai.
Peta GL dan saldo GL aktual (L1.16.POSISI, L1.16.AKTUAL_GL, L1.16.MAP_GL) hanya dipakai di bulan aktual.
Input (kosong pada bulan BP): L2.E8.JAM_TERTAGIH_AKTUAL, L2.E8.JAM_DIBAYAR_AKTUAL, L2.E8.PDPT_GL, L2.E8.PAKAI_GL, L2.E8.BIAYA_SDM_GL, L2.E8.UPAH_KARTU, L2.E7.ASET_KONTRAK_GL, L2.E7.LIAB_KONTRAK_GL, L2.E7.PDPT_GL, L2.E7.PAKAI_GL, L3.OPS63.JAM_FAKTUR_AKT, L3.OPS63.PDPT_GL, L3.OPS63.SUBKON_FAKTUR_AKT, L3.OPS63.POSISI_KONTRAK_GL, L3.OPS63.MUKA_GL, L3.OPS63.PDPT_PERANGKAT_FAKTUR, L3.OPS63.BELI_VENDOR_AKT.
Saldo awal memo: L2.E7.BUKU_PESANAN, L2.E7.TERMIN_KUM, L2.E7.KURVA_S_KUM.

---

## P. Dimensi, anggota, atribut, dan pembagi pada masukan ini

**(a) Dimensi, anggota, dan atribut yang dipakai masukan** (`masukan/anggota.csv`; urutan baris di sana adalah urutan anggota). Lingkup `E8` dan `E7` mengisi dimensi engine itu dan menggantikan daftar di catatan baris DIMENSI lapis khusus.

| Dimensi | Lingkup | Anggota | Arti |
|---|---|---|---|
| kanal `c` | L1, E8, E7 (sama) | `jam orang (T&M)`, `perangkat dan lisensi pihak ketiga`, `proyek harga tetap dan milestone`, `layanan terkelola berlangganan` | K-140 |
| lini jasa `p` | E8 | `jam konsultasi dan implementasi`, `perangkat keras pihak ketiga`, `lisensi pihak ketiga` | K-12 sampai K-37; nama dirujuk rumus, wajib persis |
| peran `r` | E8 | `konsultan senior`, `konsultan menengah`, `konsultan junior` | K-10, K-20, K-21 |
| lingkungan `s` | E8 | `lingkungan pengembangan dan uji internal` | K-11, K-22 |
| barang `m` | E8 | `perangkat keras untuk dijual kembali`, `lisensi untuk dijual kembali` | K-23 sampai K-25; nama wajib persis |
| pool `g` | E8 | sepuluh, **berurutan** seperti tabel K-29 | K-29 sampai K-32 |
| kontrak `r` | E7 | `proyek harga tetap per milestone`, `layanan terkelola berlangganan` | B.2; nama wajib persis |
| item `i` | E7 | `analisis dan desain`, `pembangunan dan integrasi`, `operasi dan dukungan`; atribut `L2.E7.BASIS_UPAH=BULANAN` | K-110, K-128 |
| bahan `m` | E7 | `lisensi dan layanan cloud proyek` | K-120 sampai K-123 |
| sumber daya `s` | E7 | `lingkungan pengembangan dan uji proyek` | K-125 |
| pool `g` | E7 | sepuluh, **berurutan** seperti tabel K-129 | K-129 sampai K-132 |
| kelompok `k` | L1 | `LANGSUNG`, `TIDAK_LANGSUNG`, `STAF_PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| tujuan `u` | L1 | `PABRIK`, `JUAL`, `UMUM` | dirujuk rumus, nama wajib persis |
| departemen `d` | L1 | `keuangan`, `SDM dan umum` | K-45 |
| aset `a` | L1 | `server dan perangkat jaringan`, `laptop konsultan`, `perangkat lab pengujian baru` (ketiganya `PABRIK`), `kendaraan pemasaran` (`JUAL`), `peralatan kantor` (`UMUM`); atribut `L1.11.TUJUAN` | K-60 sampai K-63 |
| sewa `l` | L1 | `ruang kantor proyek`, atribut `L1.12.TUJUAN_SEWA=PABRIK` | K-64 |
| fasilitas `f` | L1 | `kredit investasi` (`L1.12.JENIS=BERJANGKA`), `rekening koran` (`L1.12.JENIS=REVOLVER`) | K-70, K-71 |

Input (daftar anggota, bukan angka): L2.E8.PERAN, L2.E8.JASA, L2.E8.KANAL, L2.E8.BAHAN, L2.E8.SUMBER_DAYA, L2.E8.POOL, L2.E7.PROYEK, L2.E7.ITEM, L2.E7.KANAL, L2.E7.BAHAN, L2.E7.SUMBER, L2.E7.POOL (lewat `anggota.csv` lingkup engine); L3.OPS63.PERAN_E8, L3.OPS63.JASA_E8, L3.OPS63.KANAL_E8, L3.OPS63.BAHAN_E8, L3.OPS63.SUMBER_DAYA_E8, L3.OPS63.KONTRAK_E7, L3.OPS63.ITEM_E7, L3.OPS63.KANAL_E7, L3.OPS63.BAHAN_E7, L3.OPS63.SUMBER_E7 (catatannya diganti `anggota.csv`).
Input (daftar anggota lapis umum): L1.1.PERIODE, L1.10.DEPT, L1.10.TUJUAN, L1.18.ENTITAS (kosong).

Hal yang berlaku untuk tabel di atas:
- Di `isian.csv`, periode `*` berarti semua bulan; isian berperiode menimpa `*` untuk bulan itu saja; indeks dua dimensi ditulis `p=...|c=...`.
- Huruf `r`, `m`, `s`, dan `g` dipakai kedua engine dengan daftar terpisah. `layanan terkelola berlangganan` dipakai dua kali: sebagai kanal `c` dan sebagai kontrak `r`.
- Isian teks lain: status `BP`; bulan tanda tangan dan serah terima akhir (`2026-10`, `2027-09`; `2027-01`, `2028-08`); tujuan aset, tanggal perolehan, bulan siap, dan bulan lepas; mulai sewa.

**(b) Pembagi.**

Pembagi yang **dijaga** (bila nol, hasilnya nol): unit dikerjakan lini di penagihan ulang perjalanan (K-15), sisa masa saldo pembuka aset pengembangan (K-28; kosong di masukan ini, jadi cicilannya nol), jam tersedia reguler per peran dan jumlah jam kapasitas (K-21), stok lalu + jumlah dibeli kedua engine (K-25, K-122), jam tersedia lingkungan proyek (K-125), jumlah basis bagian mengikuti kegiatan dan jumlah basis tiap pool kedua engine (bila basis pool nol, isinya masuk beban menganggur; K-32, K-132), jumlah jam orang proyek (K-133; bila nol, biaya tenaganya masuk beban menganggur, K-131), EAC (K-114), dan pembagi semua memo. Pada masukan ini semuanya tidak nol, kecuali sisa masa itu.

Pembagi yang **tidak dijaga** (bila nol, mesin memberi galat yang merambat ke laporan): utilisasi normal kedua engine (K-31, K-131), jumlah jam orang semua lini konsultasi (K-33), jumlah anggaran biaya langsung per kontrak (K-112) dan anggaran termasuk VO (K-113), hari kalender, umur aset, masa sewa, dan masa amortisasi aset pengembangan yang diisi nol (K-28). Pada masukan ini semuanya tidak nol.
